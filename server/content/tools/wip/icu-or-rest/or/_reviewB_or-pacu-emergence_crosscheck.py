# 검토 B(or-pacu-emergence): 목록 md ↔ 사본 yaml 양방향 대조
#  (1) md의 새 값이 모두 사본에 같은 값으로 있는가 (2) 원본과 달라진 사본의 모든 필드(문장·order·단어)가 md에 있는가 (3) 그 밖은 그대로인가 (4) A 문서·kpdata의 값과 같은가
import yaml,re,sys,os,json,importlib
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); T='or-pacu-emergence'
S=importlib.import_module(f'_reviewB_{T}_seed')
md=open(f'{W}/fix-{T}-B.md').read().splitlines(); O=yaml.safe_load(open(f'{W}/{T}.yaml')); A=yaml.safe_load(open(f'{W}/_reviewB_{T}_after.yaml'))
got={}; sit=key=pend=None; insec=False
def put(k,v): assert k not in got,('md에 두 번',k); got[k]=v
for ln in md:
    if ln.startswith('## '): insec=ln.startswith('## 상황별 고칠 것'); continue
    if not insec: continue
    if (m:=re.match(r'^### (\d+)\. ',ln)): sit=int(m[1]); key=None; continue
    if ln.startswith('### 단어 exKo'): sit=key=None; continue
    if (m:=re.match(r'^- \*\*(\d+\.\d+)\*\* ',ln)): key=m[1]; continue
    if ln.startswith('- **order**'): key=f'{sit}.order'; continue
    if (m:=re.match(r'^- `(w-[^`]+)` 예문 .* → 새 값 「(.*)」$',ln)): put((m[1],'exKo'),m[2]); continue
    if (m:=re.match(r'^  - 문장 \[A .*?\] 새 값: (\{.*\})$',ln)):
        for f,v in json.loads(m[1]).items(): put((key,f),v)
        continue
    if (m:=re.match(r'^  - (오답1|오답2|빈칸|decoy|why|icon|tag) \[',ln)): pend=m[1]; continue
    if (m:=re.match(r'^    - 새 값: (.*)$',ln)) and pend:
        v=m[1]
        if pend in ('오답1','오답2'): put((key,pend),re.fullmatch(r'\*\*"(.*)"\*\*',v)[1])
        elif pend=='빈칸': mm=re.fullmatch(r'answer `(.*?)` · (.*)',v); put((key,'빈칸'),(mm[1],mm[2].split(' / ')))
        else: put((key,pend),re.fullmatch(r'`(.*)`',v)[1])
        pend=None; continue
    if (m:=re.match(r'^  - (\d)줄 ".*" → 새 값 (\{.*\})$',ln)): 
        for f,v in json.loads(m[2]).items(): put((key,f'line{m[1]}.{f}'),v)
        continue
    if (m:=re.match(r'^  - (ko|why) → (.*)$',ln)) and key.endswith('order'): put((key,m[1]),m[2]); continue
def flat(D):
    r={}
    for i,s in enumerate(D['situations']):
        for j,x in enumerate(s['sentences']):
            k=f'{i}.{j}'
            for f in x:
                if f=='distractorsKo': r[(k,'오답1')],r[(k,'오답2')]=x[f]
                elif f=='blank': r[(k,'빈칸')]=(x[f]['answer'],[o['en'] for o in x[f]['options']])
                else: r[(k,f)]=x[f]
        for f,v in s['order'].items():
            if f=='lines':
                for n,l in enumerate(v): r.update({(f'{i}.order',f'line{n+1}.{q}'):w for q,w in l.items()})
            else: r[(f'{i}.order',f)]=v
        for f in s:
            if f not in ('sentences','order'): r[(f'{i}',f)]=s[f]
    for w in D['words']: r.update({(w['id'],f):v for f,v in w.items()})
    r[('theme','')]=D['theme']; return r
o,a=flat(O),flat(A); bad=[]
for k,v in got.items():
    if a.get(k)!=v: bad.append(('md≠사본',k,v,a.get(k)))
diff={k for k in set(o)|set(a) if o.get(k)!=a.get(k)}
bad+=[('사본에만',k) for k in sorted(diff-set(got),key=str)]+[('md에만(원본과 같음)',k) for k in sorted(set(got)-diff,key=str)]
for k,v in S.NEW.items():
    for f in ('en','ko','chunks','words','why'):
        if a[(k,f)]!=v[f]: bad.append(('A §5-1과 다름',k,f))
for k,v in list(S.KO.items()): 
    if a[(k,'ko')]!=v: bad.append(('A ko와 다름',k))
for k,v in S.WHY.items():
    if a[(k,'why')]!=v and (k,'why') not in got: bad.append(('A §5-4와 다름',k))
for k in S.FROZEN:
    if any((k,f) in diff for f in ('en','ko','chunks','words','오답1','오답2','빈칸','decoy','why','icon','tag')): bad.append(('고정 KP가 바뀜',k))
print('md 새 값',len(got),'· 원본과 다른 사본 필드',len(diff),'· 불일치',len(bad)); [print('  ',b) for b in bad]; sys.exit(bool(bad))
