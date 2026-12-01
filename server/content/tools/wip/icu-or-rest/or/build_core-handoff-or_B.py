import yaml, glob, random
T='core-handoff-or'
data={}
for f in sorted(glob.glob(f'add_{T}_B_*.txt')):
    cur=None
    for ln in open(f,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        if ln.startswith('## '):
            cur=int(ln[3:]); data[cur]={'S':[],'O':None,'L':[]}; continue
        p=ln.split('|'); k=p[0]
        if k=='S': data[cur]['S'].append(p[1:])
        elif k=='O': data[cur]['O']=p[1:]
        elif k=='L': data[cur]['L'].append(p[1:])
out=yaml.safe_load(open(f'base-{T}.yaml',encoding='utf-8'))
n=sum(len(s['sentences']) for s in out['situations'])
pos=[i%4 for i in range(n)]
random.Random(11).shuffle(pos)
k=0
for i,sit in enumerate(out['situations']):
    d=data[i]
    assert len(d['S'])==len(sit['sentences']),(i,len(d['S']))
    for s,v in zip(sit['sentences'],d['S']):
        assert len(v)==7,(i,v)
        tag,icon,why,decoy,dk1,dk2,opts=[x.strip() for x in v]
        ans,*wr=opts.split(';'); assert len(wr)==3,(i,v)
        lst=wr[:]; lst.insert(pos[k],ans); k+=1
        s['tag']=tag;s['icon']=icon;s['why']=why;s['decoy']=decoy
        s['distractorsKo']=[dk1,dk2]
        s['blank']={'answer':ans,'options':[{'en':x} for x in lst]}
    assert len(d['L'])==4,i
    sit['order']={'tag':'대화 흐름','icon':'compass','ko':d['O'][0],'why':d['O'][1],
      'lines':[{'en':l[0],'icon':l[1],'ko':l[2],'note':l[3]} for l in d['L']]}
yaml.safe_dump(out,open(f'{T}.B.yaml','w',encoding='utf-8'),allow_unicode=True,sort_keys=False,width=1000)
print('built',len(data),n)
