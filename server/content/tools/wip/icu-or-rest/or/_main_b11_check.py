"""묶음 11 메인 점검: 문장 원문 변경, 정답 위치, ~려고 쏠림, 오답 표를 뽑는다. python3 _main_b11_check.py <주제>"""
import sys,yaml,collections,re
t=sys.argv[1]
b=yaml.safe_load(open(f'base-{t}.yaml')); y=yaml.safe_load(open(f'{t}.yaml'))
ch=0
for sb,sy in zip(b['situations'],y['situations']):
    for xb,xy in zip(sb['sentences'],sy['sentences']):
        for f in ('en','ko','chunks','goal'):
            if xb.get(f)!=xy.get(f): ch+=1; print('CHANGED',f,xb['en'])
print('sentence en/ko/chunks/goal changes:',ch)
pos=collections.Counter(); ryeo_ans=ryeo_d=0; rows=[]
for i,s in enumerate(y['situations']):
    for j,x in enumerate(s['sentences']):
        bl=x.get('blank') or {}
        opts=[o['en'] if isinstance(o,dict) else o for o in bl.get('options',[])]
        if bl.get('answer') in opts: pos[opts.index(bl['answer'])]+=1
        ryeo_ans+=len(re.findall('려고',x['ko']))
        ryeo_d+=sum(len(re.findall('려고',d)) for d in x.get('distractorsKo',[]))
        rows.append(f"{i}.{j}\t{x['ko']}\t|| {' || '.join(x.get('distractorsKo',[]))}")
print('blank answer pos:',dict(sorted(pos.items())))
print('~려고 정답 ko:',ryeo_ans,' 오답:',ryeo_d)
nz=collections.Counter()
for s in y['situations']:
    for n in s.get('nuance',[]):
        k=n.get('kind') or n.get('type'); nz[k]+=1
print('nuance kinds:',dict(nz))
open(f'_main_b11_{t}_dist.tsv','w').write('\n'.join(rows)+'\n')
print('wrote',f'_main_b11_{t}_dist.tsv',len(rows))
