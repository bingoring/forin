import yaml, glob
T='or-preop-meds'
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
import random
rnd=random.Random(46)
seq=[]
while len(seq)<200:
    b=[0,1,2,3]; rnd.shuffle(b); seq+=b
k_=0
fix={}
for f in sorted(glob.glob(f'dk_{T}_B_fix*.txt')):
    for ln in open(f,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        k,a,b=ln.split('|'); fix[k]=(a.strip(),b.strip())
out=yaml.safe_load(open(f'base-{T}.yaml',encoding='utf-8'))
for i,sit in enumerate(out['situations']):
    d=data[i]
    assert len(d['S'])==len(sit['sentences']),(i,len(d['S']))
    for s,v in zip(sit['sentences'],d['S']):
        assert len(v)==12,(i,v)
        tag,icon,why,decoy,dk1,dk2,ans,o1,o2,o3,o4,flag=[x.strip() for x in v]
        opts=[o1,o2,o3,o4]
        rest=[o for o in opts if o!=ans]; assert len(rest)==3,(i,v)
        t=seq[k_]; k_+=1; rest.insert(t,ans); opts=rest
        assert ans in opts and len(set(opts))==4,(i,v)
        s['tag']=tag;s['icon']=icon;s['why']=why;s['decoy']=decoy
        s['distractorsKo']=[dk1,dk2]
        s['blank']={'answer':ans,'options':[{'en':x} for x in opts]}
        s['_flag']=flag
        if f'{i}.{len(sit["sentences"])and sit["sentences"].index(s)}' in fix:
            s['distractorsKo']=list(fix[f'{i}.{sit["sentences"].index(s)}'])
    assert len(d['L'])==4,i
    sit['order']={'tag':'대화 흐름','icon':'compass','ko':d['O'][0],'why':d['O'][1],
      'lines':[{'en':l[0],'icon':l[1],'ko':l[2],'note':l[3]} for l in d['L']]}
flags=[]
for sit in out['situations']:
    for s in sit['sentences']: flags.append(s.pop('_flag'))
import json; json.dump(flags,open(f'_flags_{T}_B.json','w'))
yaml.safe_dump(out,open(f'{T}.B.yaml','w',encoding='utf-8'),allow_unicode=True,sort_keys=False,width=1000)
print('built',len(data))
