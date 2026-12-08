import yaml, glob
T='or-regional-spinal'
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
k=0
for i,sit in enumerate(out['situations']):
    d=data.get(i)
    if d is None:
        k+=len(sit['sentences']); continue
    assert len(d['S'])==len(sit['sentences']),(i,len(d['S']))
    for s,v in zip(sit['sentences'],d['S']):
        assert len(v)==10,(i,v)
        tag,icon,why,decoy,dk1,dk2,ans,w1,w2,w3=[x.strip() for x in v]
        s['tag']=tag;s['icon']=icon;s['why']=why;s['decoy']=decoy
        s['distractorsKo']=[dk1,dk2]
        pos=(k*3+k//4)%4
        opts=[w1,w2,w3]; opts.insert(pos,ans)
        s['blank']={'answer':ans,'options':[{'en':x} for x in opts]}
        k+=1
    assert len(d['L'])==4,i
    sit['order']={'tag':'대화 흐름','icon':'compass','ko':d['O'][0],'why':d['O'][1],
      'lines':[{'en':l[0],'icon':l[1],'ko':l[2],'note':l[3]} for l in d['L']]}
# 수정 파일(add_..._fix_*.txt) — 한 줄씩 덮어쓴다: D|i.j|dk1|dk2, B|i.j|정답|오답1|오답2|오답3, C|i.j|decoy, Y|i.j|why, T|i.j|tag|icon, OL|i|k|en|icon|ko|note, OW|i|why
for f in sorted(glob.glob(f'add_{T}_B_fix_*.txt')):
    for ln in open(f,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln.strip() or ln.startswith('#'): continue
        p=ln.split('|'); k=p[0]
        if k in('D','B','C','Y','T'):
            i,j=map(int,p[1].split('.')); s=out['situations'][i]['sentences'][j]
            if k=='D': s['distractorsKo']=[p[2].strip(),p[3].strip()]
            elif k=='C': s['decoy']=p[2].strip()
            elif k=='Y': s['why']=p[2].strip()
            elif k=='T': s['tag']=p[2].strip(); s['icon']=p[3].strip()
            else:
                idx=sum(len(x['sentences']) for x in out['situations'][:i])+j
                pos=(idx*3+idx//4)%4
                opts=[w.strip() for w in p[3:6]]; opts.insert(pos,p[2].strip())
                s['blank']={'answer':p[2].strip(),'options':[{'en':x} for x in opts]}
        elif k=='OL':
            i,kk=int(p[1]),int(p[2]); l=out['situations'][i]['order']['lines'][kk]
            l.update(en=p[3],icon=p[4],ko=p[5],note=p[6])
        elif k=='OW':
            out['situations'][int(p[1])]['order']['why']=p[2]
yaml.safe_dump(out,open(f'{T}.B.yaml','w',encoding='utf-8'),allow_unicode=True,sort_keys=False,width=1000)
print('built',len(data),'situations')
