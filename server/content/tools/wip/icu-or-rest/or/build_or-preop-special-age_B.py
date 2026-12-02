import yaml, glob, random
T='or-preop-special-age'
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
# balanced answer positions: each block of 4 sentences gets a permutation
import importlib.util
sp=importlib.util.spec_from_file_location('ovr','ovr_or-preop-special-age_B.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);OVR=m.O
rng=random.Random(7)
n=sum(len(s['sentences']) for s in out['situations'])
pos=[]
while len(pos)<n:
    b=[0,1,2,3]; rng.shuffle(b); pos+=b
pos=pos[:n]; gi=0
for i,sit in enumerate(out['situations']):
    d=data[i]
    assert len(d['S'])==len(sit['sentences']),(i,len(d['S']))
    for si,(s,v) in enumerate(zip(sit['sentences'],d['S'])):
        assert len(v)==7,(i,v)
        tag,icon,why,decoy,dk1,dk2,opts=[x.strip() for x in v]
        ov=OVR.get((i,si),{})
        decoy=ov.get('decoy',decoy);dk1=ov.get('dk1',dk1);dk2=ov.get('dk2',dk2);opts=ov.get('opts',opts)
        o=[x.strip() for x in opts.split(';')]
        assert len(o)==4 and len(set(o))==4,(i,opts)
        ans=o[0]; rest=o[1:]
        p=pos[gi]; gi+=1
        seq=rest[:]; seq.insert(p,ans)
        s['tag']=tag;s['icon']=icon;s['why']=why;s['decoy']=decoy
        s['distractorsKo']=[dk1,dk2]
        s['blank']={'answer':ans,'options':[{'en':x} for x in seq]}
    assert len(d['L'])==4,i
    sit['order']={'tag':'대화 흐름','icon':'compass','ko':d['O'][0],'why':d['O'][1],
      'lines':[{'en':l[0],'icon':l[1],'ko':l[2],'note':l[3]} for l in d['L']]}
yaml.safe_dump(out,open(f'{T}.B.yaml','w',encoding='utf-8'),allow_unicode=True,sort_keys=False,width=1000)
print('built',len(data))
