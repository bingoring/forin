# 검토 B(or-anaphylaxis): 목록 md ↔ 사본 yaml 양방향 대조
#  (1) md의 새 값이 모두 사본에 같은 값으로 있는가 (2) 원본과 달라진 사본의 B 필드가 모두 md에 있는가 (3) B 밖 필드는 그대로인가
import yaml,re,sys,os,json
W=os.path.dirname(os.path.abspath(__file__)); T='or-anaphylaxis'
md=open(os.path.join(W,f'fix-{T}-B.md')).read().splitlines()
O=yaml.safe_load(open(os.path.join(W,f'{T}.yaml'))); A=yaml.safe_load(open(os.path.join(W,f'_reviewB_{T}_after.yaml')))
import importlib; sys.path.insert(0,W); AB=importlib.import_module(f'_reviewB_{T}_abase'); BASE=AB.build()[1]
got={}; words={}; sit=None; key=None; pend=None; insec=False
for ln in md:
    if ln.startswith('## 상황별 고칠 것'): insec=True; continue
    if insec and ln.startswith('## '): insec=False
    if not insec: continue
    m=re.match(r'^### (\d+)\. ',ln)
    if m: sit=int(m.group(1)); key=None; continue
    m=re.match(r'^- \*\*(\d+\.\d+)\*\* ',ln)
    if m: key=m.group(1); continue
    if ln.startswith('- **order**'): key=f'{sit}.order'; continue
    m=re.match(r'^- \*\*단어\*\* `(.*?)` → (.*)$',ln)
    if m: words[m.group(1)]=None if m.group(2)=='삭제' else json.loads(m.group(2)); continue
    m=re.match(r'^  - (?:검토 A 값|코디네이터 값) → (\{.*\})$',ln)
    if m:
        for f,v in json.loads(m.group(1)).items(): got[(key,f)]=v
        continue
    m=re.match(r'^  - (오답1|오답2|빈칸|decoy|why|icon|tag) \[',ln)
    if m: pend=m.group(1); continue
    m=re.match(r'^    - 새 값: (.*)$',ln)
    if m and pend:
        v=m.group(1)
        if pend in ('오답1','오답2'): got[(key,pend)]=re.fullmatch(r'\*\*"(.*)"\*\*',v).group(1)
        elif pend=='빈칸':
            mm=re.fullmatch(r'answer `(.*?)` · (.*)',v); got[(key,'빈칸')]=(mm.group(1),mm.group(2).split(' / '))
        else: got[(key,pend)]=re.fullmatch(r'`(.*)`',v).group(1)
        pend=None; continue
    m=re.match(r'^  - (\d)줄 ".*" → 새 값 (\{.*\})$',ln)
    if m and key and key.endswith('order'): got[(key,f'line{m.group(1)}')]=json.loads(m.group(2)); continue
    m=re.match(r'^  - (ko|why) → (.*)$',ln)
    if m and key and key.endswith('order'): got[(key,m.group(1))]=m.group(2); continue
bad=[]
for (k,f),v in got.items():
    s=A['situations'][int(k.split('.')[0])]
    if k.endswith('order'):
        if f in ('ko','why'): cur=s['order'][f]
        else: l=s['order']['lines'][int(f[4:])-1]; cur={kk:l.get(kk) for kk in v}
    else:
        x=s['sentences'][int(k.split('.')[1])]
        cur=x[f] if f in ('en','chunks','words','ko','why') else {'오답1':lambda:x['distractorsKo'][0],'오답2':lambda:x['distractorsKo'][1],
             '빈칸':lambda:(x['blank']['answer'],[o['en'] for o in x['blank']['options']]),'decoy':lambda:x['decoy'],
             'icon':lambda:x['icon'],'tag':lambda:x['tag']}[f]()
    if cur!=v: bad.append(('md≠사본',k,f,v,cur))
nchg=0
for si,(so,sa) in enumerate(zip(O['situations'],A['situations'])):
    for kk in so:
        if kk not in ('sentences','order') and so[kk]!=sa[kk]: bad.append(('상황 필드 바뀜',si,kk))
    for j,(xo,xa) in enumerate(zip(so['sentences'],sa['sentences'])):
        k=f'{si}.{j}'
        for kk in xo:
            if kk not in ('distractorsKo','blank','decoy','why','icon','tag') and xo[kk]!=xa[kk]:
                nchg+=1
                if xa[kk]!=BASE['situations'][si]['sentences'][j][kk]: bad.append(('검토 A 값과 다름',k,kk))
                if got.get((k,kk))!=xa[kk]: bad.append(('사본 변경이 md에 없음',k,kk))
        for i,f in enumerate(('오답1','오답2')):
            if xo['distractorsKo'][i]!=xa['distractorsKo'][i]:
                nchg+=1
                if got.get((k,f))!=xa['distractorsKo'][i]: bad.append(('사본 변경이 md에 없음',k,f))
        bo=(xo['blank']['answer'],[o['en'] for o in xo['blank']['options']]); ba=(xa['blank']['answer'],[o['en'] for o in xa['blank']['options']])
        if bo!=ba:
            nchg+=1
            if got.get((k,'빈칸'))!=ba: bad.append(('사본 변경이 md에 없음',k,'빈칸'))
        for f in ('decoy','why','icon','tag'):
            if xo[f]!=xa[f]:
                nchg+=1
                if got.get((k,f))!=xa[f]: bad.append(('사본 변경이 md에 없음',k,f))
    oo,oa=so['order'],sa['order']; k=f'{si}.order'
    for kk in oo:
        if kk not in ('lines','why','ko') and oo[kk]!=oa[kk]: bad.append(('order 다른 필드 바뀜',k,kk))
    for f in ('ko','why'):
        if oo[f]!=oa[f]:
            nchg+=1
            if got.get((k,f))!=oa[f]: bad.append(('사본 변경이 md에 없음',k,f))
    for li,(lo,la) in enumerate(zip(oo['lines'],oa['lines'])):
        for f in la:
            if la[f]!=lo.get(f):
                nchg+=1; v=got.get((k,f'line{li+1}'))
                if not v or v.get(f)!=la[f]: bad.append(('사본 변경이 md에 없음',k,li+1,f))
aw={w['id']:w for w in A['words']}; ow={w['id']:w for w in O['words']}
diff={i:(None if i not in aw else {f:aw[i][f] for f in aw[i] if aw[i][f]!=ow[i].get(f)}) for i in ow if i not in aw or aw[i]!=ow[i]}
if diff!=words or set(aw)-set(ow): bad.append(('단어 카드 어긋남',set(diff)^set(words)))
if [{k:v for k,v in s.items() if k not in('sentences','order')} for s in A['situations']]!=[{k:v for k,v in s.items() if k not in('sentences','order')} for s in O['situations']]: bad.append(('상황 필드',))
print(f'단어 카드 {len(words)}개')
print(f'md 새 값 {len(got)}개 · 사본 변경 {nchg}개 · 불일치 {len(bad)}')
for b in bad: print('  ',b)
sys.exit(1 if bad else 0)
