import yaml, glob, random, json, sys
T='or-positioning'
base=yaml.safe_load(open(f'base-{T}.yaml',encoding='utf-8'))
data={}
for f in sorted(glob.glob(f'add_{T}_B_*.yaml')):
    for e in yaml.safe_load(open(f,encoding='utf-8')):
        assert e['sit'] not in data, ('dup',e['sit'])
        data[e['sit']]=e
n=sum(len(s['sentences']) for s in base['situations'])
pos=[0,1,2,3]*(n//4)+[0,1,2,3][:n%4]
random.Random(2026).shuffle(pos)
kinds={}
k=0
for si,s in enumerate(base['situations']):
    if si not in data: continue
    d=data[si]
    assert len(d['s'])==len(s['sentences']),(si,len(d['s']))
    for j,(x,a) in enumerate(zip(s['sentences'],d['s'])):
        assert x['en'].startswith(a['en']),(si,j,a['en'])
        assert len(a['dk'])==2 and len(a['kk'])==2 and len(a['wr'])==3,(si,j)
        opts=list(a['wr']); p=pos[k]; k+=1
        opts.insert(p,a['ans'])
        x['tag']=a['tag']; x['icon']=a['icon']; x['why']=a['why']; x['decoy']=a['decoy']
        x['distractorsKo']=list(a['dk'])
        x['blank']={'answer':a['ans'],'options':[{'en':o} for o in opts]}
        kinds[f'{si}.{j}']=a['kk']
    o=d['order']
    assert len(o['lines'])==4
    s['order']=o
json.dump(kinds,open(f'_kinds_{T}_B.json','w'),ensure_ascii=False)
yaml.safe_dump(base,open(f'{T}.B.yaml','w',encoding='utf-8'),allow_unicode=True,sort_keys=False,width=1000)
print('built',len(data),'situations')
