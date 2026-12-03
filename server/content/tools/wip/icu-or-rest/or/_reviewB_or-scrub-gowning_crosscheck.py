# fix-or-scrub-gowning-B.md 의 '새 값'을 글자로 읽어 사본(_after.yaml)과 대조하고, 원본→사본의 모든 차이가 md에 있는지 확인
import yaml,re,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
md=open('fix-or-scrub-gowning-B.md').read()
src=yaml.safe_load(open('or-scrub-gowning.yaml')); aft=yaml.safe_load(open('_reviewB_or-scrub-gowning_after.yaml'))
cur=None; field=None; got={}; ordg={}; cursit=None
for line in md.splitlines():
    m=re.match(r'^### (\d+)\. ',line)
    if m: cursit=int(m.group(1)); cur=None; continue
    m=re.match(r'^- \*\*(\d+\.\d+)\*\* ',line)
    if m: cur=m.group(1); continue
    if line.startswith('- **order**'): cur=('O',cursit); continue
    m=re.match(r'^  - (오답1|오답2|빈칸|decoy|tag|icon|why) \[',line)
    if m and isinstance(cur,str): field=m.group(1); continue
    m=re.match(r'^    - 새 값: (.*)$',line)
    if m and isinstance(cur,str):
        v=m.group(1)
        if field in('오답1','오답2'): v=re.match(r'^\*\*"(.*)"\*\*$',v).group(1)
        elif field=='빈칸':
            mm=re.match(r'^answer `(.*)` · (.*)$',v); v=(mm.group(1),mm.group(2).split(' / '))
        else: v=re.match(r'^`(.*)`$',v).group(1)
        got[(cur,field)]=v; continue
    m=re.match(r'^  - (\d)줄 ".*" → \*\*"(.*)"\*\* \(ko: (.*?)(, note: (.*?))?(, icon: (.*?))?\)$',line)
    if m and isinstance(cur,tuple):
        ordg[(cur[1],int(m.group(1))-1)]=dict(en=m.group(2),ko=m.group(3),note=m.group(5),icon=m.group(7)); continue
    m=re.match(r'^  - why → (.*)$',line)
    if m and isinstance(cur,tuple): ordg[(cur[1],'why')]=m.group(1)
bad=[]
# 1) md 값 = 사본 값
for (k,f),v in got.items():
    si,j=map(int,k.split('.')); y=aft['situations'][si]['sentences'][j]
    if f=='오답1': ok=y['distractorsKo'][0]==v
    elif f=='오답2': ok=y['distractorsKo'][1]==v
    elif f=='빈칸': ok=(y['blank']['answer']==v[0] and [o['en'] for o in y['blank']['options']]==v[1])
    else: ok=y[f]==v
    if not ok: bad.append(('md≠사본',k,f,v))
for k,v in ordg.items():
    si,i=k; o=aft['situations'][si]['order']
    if i=='why':
        if o['why']!=v: bad.append(('order why',si))
    else:
        l=o['lines'][i]
        if l['en']!=v['en'] or l.get('ko')!=v['ko']: bad.append(('order line',si,i))
        if v['note'] and l.get('note')!=v['note']: bad.append(('order note',si,i))
        if v['icon'] and l.get('icon')!=v['icon']: bad.append(('order icon',si,i))
# 2) 원본→사본의 모든 차이가 md에 있음
FM={'distractorsKo':None,'blank':'빈칸','decoy':'decoy','tag':'tag','icon':'icon','why':'why'}
ndiff=0
for si,(a,b) in enumerate(zip(src['situations'],aft['situations'])):
    for j,(x,y) in enumerate(zip(a['sentences'],b['sentences'])):
        k=f'{si}.{j}'
        for f in x:
            if x[f]==y[f]: continue
            ndiff+=1
            if f=='distractorsKo':
                for i,fn in enumerate(('오답1','오답2')):
                    if x[f][i]!=y[f][i] and (k,fn) not in got: bad.append(('diff not in md',k,fn))
            elif (k,FM.get(f,f)) not in got: bad.append(('diff not in md',k,f))
    oa,ob=a['order'],b['order']
    for f in oa:
        if f=='lines':
            for i,(la,lb) in enumerate(zip(oa['lines'],ob['lines'])):
                if la!=lb:
                    ndiff+=1
                    if (si,i) not in ordg: bad.append(('order diff not in md',si,i))
                    else:
                        for ff in ('note','icon'):
                            if la.get(ff)!=lb.get(ff) and not ordg[(si,i)][ff]: bad.append(('order field diff not in md',si,i,ff))
        elif oa[f]!=ob[f]:
            ndiff+=1
            if f=='why' and (si,'why') not in ordg: bad.append(('order why not in md',si))
            elif f!='why': bad.append(('order field',si,f))
print('md 새 값',len(got),'· order 값',len(ordg),'· 원본→사본 차이',ndiff,'· 불일치',len(bad))
for b in bad: print('  ',b)
sys.exit(1 if bad else 0)
