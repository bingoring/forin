# fix-…-B.md의 새 값과 검토 B 사본을 대조한다(스스로 읽는 해석기). 거꾸로 원본↔사본에서 달라진 칸이 목록에 모두 있는지도 본다.
import yaml,re,json,copy
from pathlib import Path
H=Path(__file__).parent; T='or-pacu-emergence'
o=yaml.safe_load(open(H/f'{T}.yaml')); b=yaml.safe_load(open(H/f'_reviewB_{T}_after.yaml')); md=(H/f'fix-{T}-B.md').read_text().split('\n')
start=next(i for i,l in enumerate(md) if l.startswith('### 0. ')); sit=sen=None; cur=None; seen=set(); bad=[]; n=0; cnt={}
S=lambda i,j:b['situations'][i]['sentences'][j]
def ck(key,want,got):
    global n; n+=1; seen.add(key); cnt[key.split(':')[1]]=cnt.get(key.split(':')[1],0)+1
    if want!=got: bad.append((key,want,got))
for l in md[start:]:
    m=re.match(r'### (\d+)\. ',l)
    if m: sit=int(m[1]); sen=None; cur=None; continue
    if l.startswith('### '): sit=None; continue
    if sit is None: continue
    m=re.match(r'- \*\*(\d+)\.(\d+)\*\*',l)
    if m: sen=int(m[2]); cur=None; continue
    if l.startswith('- **order**'): sen='order'; continue
    k=f'{sit}.{sen}'
    if sen=='order':
        m=re.match(r'\s+- (\d)줄 .*→ 새 값 (\{.*\})',l)
        if m:
            L=b['situations'][sit]['order']['lines'][int(m[1])-1]
            for a,v in json.loads(m[2]).items(): ck(f'{k}:줄{m[1]}.{a}',v,L.get(a))
        m=re.match(r'\s+- why → (.*)',l)
        if m: ck(f'{k}:order-why',m[1].strip().strip('`'),b['situations'][sit]['order']['why'])
        continue
    m=re.match(r'\s+- 문장 .*?새 값: (\{.*\})',l)
    if m:
        for a,v in json.loads(m[1]).items(): ck(f'{k}:{a}',v,S(sit,sen)[a])
        cur=None; continue
    m=re.match(r'  - (오답1|오답2|빈칸|decoy|why|icon|tag)\b',l)
    if m: cur=m[1]
    m=re.search(r'새 값: (.*)$',l)
    if m and cur and l.startswith('    '):
        v=m[1]; x=S(sit,sen)
        if cur in('오답1','오답2'): ck(f'{k}:{cur}',re.search(r'\*\*"(.*)"\*\*',v)[1],x['distractorsKo'][int(cur[-1])-1])
        elif cur=='빈칸':
            q=re.match(r'answer `(.*?)` · (.*)$',v); ck(f'{k}:빈칸',(q[1],q[2].split(' / ')),(x['blank']['answer'],[z['en'] for z in x['blank']['options']]))
        else: ck(f'{k}:{cur}',re.search(r'`(.*)`',v)[1],x[cur])
        cur=None
print('목록의 새 값',n,'불일치',len(bad),bad[:5]); print({a:c for a,c in cnt.items() if not a.startswith('줄')})
# 거꾸로
miss=[]; ch={}
for i,(p,q) in enumerate(zip(o['situations'],b['situations'])):
    for j,(x,y) in enumerate(zip(p['sentences'],q['sentences'])):
        for a in set(x)|set(y):
            if a=='distractorsKo':
                for z in(0,1):
                    if x[a][z]!=y[a][z]: ch['오답']=ch.get('오답',0)+1; (f'{i}.{j}:오답{z+1}' in seen) or miss.append(f'{i}.{j}:오답{z+1}')
            elif x.get(a)!=y.get(a):
                t='빈칸' if a=='blank' else a; ch[t]=ch.get(t,0)+1; (f'{i}.{j}:{t}' in seen) or miss.append(f'{i}.{j}:{t}')
    e=0
    for z,(x,y) in enumerate(zip(p['order']['lines'],q['order']['lines'])):
        for a in set(x)|set(y):
            if x.get(a)!=y.get(a): e=1; (f'{i}.order:줄{z+1}.{a}' in seen) or miss.append(f'{i}.order:줄{z+1}.{a}')
    if p['order']['why']!=q['order']['why']: e=1; (f'{i}.order:order-why' in seen) or miss.append(f'{i}.order:why')
    ch['order']=ch.get('order',0)+e
    rest=[a for a in p if a not in('sentences','order') and p[a]!=q[a]]
    if rest: miss.append((i,rest))
print('원본→사본에서 바뀐 칸',ch,'목록에 없는 것',len(miss),miss[:10])
w=[(x['id'],a) for x,y in zip(o['words'],b['words']) for a in x if x[a]!=y.get(a)]; print('단어 바뀐 값',len(w),set(a for _,a in w))
