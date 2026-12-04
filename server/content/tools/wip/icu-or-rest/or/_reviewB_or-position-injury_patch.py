# 새 값 적용 → _reviewB_or-position-injury_after.yaml (+ _proposal.json). 대상 파일은 읽기만 한다.
import yaml,re,copy,json,sys,os,importlib,glob,collections
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W)
ROOT=os.path.abspath(os.path.join(W,'../../..')); sys.path.insert(0,ROOT)
import verify_lesson_content as V
P={};ORD={}
for m in sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(W,'_reviewB_or-position-injury_prop*.py'))):
    mod=importlib.import_module(m)
    for k in mod.P: assert k not in P,k
    P.update(mod.P); ORD.update(mod.ORD)
src=yaml.safe_load(open('or-position-injury.yaml'))
NF=json.load(open('_nf_or-position-injury_B.json'))
d=copy.deepcopy(src)
def ln(s): return len(re.sub(r'\s','',s))
errs=[]
F=('d0','d1','blank','decoy','tag','why')
for k,v in P.items():
    si,j=map(int,k.split('.')); x=d['situations'][si]['sentences'][j]
    for f in v['c']: assert f in F and f in v,(k,'reason without value',f)
    for f in F:
        if f in v: assert f in v['c'],(k,'value without reason',f)
    if 'd0' in v or 'd1' in v: assert 'nf' in v and v['nf'] in (0,1,2),(k,'nf required when distractorsKo changes')
    dk=list(x['distractorsKo'])
    if 'd0' in v: assert v['d0']!=dk[0],k; dk[0]=v['d0']
    if 'd1' in v: assert v['d1']!=dk[1],k; dk[1]=v['d1']
    x['distractorsKo']=dk
    if 'blank' in v:
        a,ops=v['blank']
        old=[o['en'] for o in x['blank']['options']]
        if old.index(x['blank']['answer'])!=ops.index(a): errs.append((k,'answer slot moved',old.index(x['blank']['answer']),ops.index(a)))
        x['blank']={'answer':a,'options':[{'en':o} for o in ops]}
    if 'decoy' in v: x['decoy']=v['decoy']
    if 'tag' in v: x['tag']=v['tag']
    if 'why' in v: x['why']=v['why']
for k,v in ORD.items():
    o=d['situations'][int(k)]['order']
    for i,ch in v['lines'].items(): o['lines'][i].update(ch)
    if 'why' in v: o['why']=v['why']
stem=collections.Counter(); where=collections.defaultdict(list)
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        k=f'{si}.{j}'; ko=x['ko']; dk=x['distractorsKo']
        if len(set(dk))!=2 or ko in dk: errs.append((k,'dk dup'))
        for t in dk:
            a,b=ln(ko),ln(t)
            if abs(a-b)>3 and (max(a,b)>1.25*min(a,b)): errs.append((k,'V20',t,a,b))
        if min(ln(t) for t in dk)>ln(ko): errs.append((k,'both longer',dk))
        a=x['blank']['answer']; ops=[o['en'] for o in x['blank']['options']]
        if a not in ops or len(set(ops))!=4: errs.append((k,'blank ops'))
        if len(re.findall(r'(?<![A-Za-z])'+re.escape(a)+r'(?![A-Za-z])',x['en']))!=1: errs.append((k,'blank answer occurrences'))
        dc=x['decoy']
        if dc in x['chunks'] or dc.lower() in x['en'].lower(): errs.append((k,'decoy in en',dc))
        mine=V._ko_stems(ko)
        for i,t in enumerate(dk):
            for st in V._ko_stems(t)-mine: stem[st]+=1; where[st].append(f'{k}/{i}')
    for l in s['order']['lines']:
        if len(l['en'].split())>15: errs.append((si,'order >15 words',l['en']))
for st,c in stem.items():
    if c>(7 if V._KO_QUESTION_OR_NUMBER.match(st) else 5): errs.append(('W19',st,c,where[st]))
for si,(a,b) in enumerate(zip(src['situations'],d['situations'])):
    assert a['title']==b['title'] and a['nuance']==b['nuance']
    for x,y in zip(a['sentences'],b['sentences']):
        for f in ('en','ko','chunks','words','goal'): assert x[f]==y[f]
    assert set(a['order'])==set(b['order'])
assert src['words']==d['words'] and src['theme']==d['theme']
print('errors',len(errs))
for e in errs: print('  ',e)
yaml.safe_dump(d,open('_reviewB_or-position-injury_after.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
json.dump({'P':P,'ORD':{k:{'lines':{str(i):c for i,c in v['lines'].items()},**{kk:vv for kk,vv in v.items() if kk!='lines'}} for k,v in ORD.items()}},open('_reviewB_or-position-injury_proposal.json','w'),ensure_ascii=False,indent=1)
nfa=dict(NF)
for k,v in P.items():
    if 'nf' in v: nfa[k]=v['nf']
print('changed sentences',len(P),'orders',len(ORD),'| FF before',sum(1 for v in NF.values() if v==2),'after',sum(1 for v in nfa.values() if v==2))
