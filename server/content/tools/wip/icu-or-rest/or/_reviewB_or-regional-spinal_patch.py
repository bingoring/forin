# 새 값 적용 → _reviewB_or-regional-spinal_after.yaml (+ _proposal.json). 대상 파일 or-regional-spinal.yaml은 읽기만 한다.
import yaml,re,copy,json,sys,os,importlib,glob
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W)
T='or-regional-spinal'
P={};ORD={}
for m in sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(W,f'_reviewB_{T}_prop*.py'))):
    mod=importlib.import_module(m)
    for k in mod.P: assert k not in P or m.endswith('prop5'),k
    for k in getattr(mod,'ORD',{}): assert k not in ORD,k
    P.update(mod.P); ORD.update(getattr(mod,'ORD',{}))
src=yaml.safe_load(open(f'{T}.yaml'))
d=copy.deepcopy(src)
def ln(s): return len(re.sub(r'\s','',s))
def fam(t):
    t=t.strip()
    if re.search(r'니다[.!?]?$',t): return '합쇼'
    if re.search(r'시다(?![가-힣])',t): return '청유'
    return '해요'
errs=[]
F=('d0','d1','blank','decoy','why')
for k,v in P.items():
    si,j=map(int,k.split('.')); x=d['situations'][si]['sentences'][j]
    for f in v['c']: assert f in F and f in v,(k,'reason without value',f)
    for f in F:
        if f in v: assert f in v['c'],(k,'value without reason',f)
    assert 'shape' in v and re.fullmatch(r'[SPNFWG]{2}',v['shape']),(k,'shape')
    dk=list(x['distractorsKo'])
    if 'd0' in v: assert v['d0']!=dk[0],k; dk[0]=v['d0']
    if 'd1' in v: assert v['d1']!=dk[1],k; dk[1]=v['d1']
    x['distractorsKo']=dk
    if 'blank' in v:
        a,ops=v['blank']
        old=[o['en'] for o in x['blank']['options']]
        if a!=x['blank']['answer']: errs.append((k,'answer changed'))
        if old.index(x['blank']['answer'])!=ops.index(a): errs.append((k,'answer slot moved',old.index(x['blank']['answer']),ops.index(a)))
        assert ops!=old,(k,'blank unchanged')
        x['blank']={**x['blank'],'answer':a,'options':[{'en':o} for o in ops]}
    if 'decoy' in v: assert v['decoy']!=x['decoy'],k; x['decoy']=v['decoy']
    if 'why' in v: assert v['why']!=x['why'],k; x['why']=v['why']
for k,v in ORD.items():
    o=d['situations'][int(k)]['order']
    for i,ch in v['lines'].items():
        assert set(ch)<={'en','ko','note','icon'},(k,i)
        assert ('note' in ch)==('icon' in ch),(k,i,'note/icon both or neither')
        o['lines'][i].update(ch)
    if 'why' in v: o['why']=v['why']
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        k=f'{si}.{j}'; ko=x['ko']; dk=x['distractorsKo']
        if len(set(dk))!=2 or ko in dk: errs.append((k,'dk dup'))
        for t in dk:
            a,b=ln(ko),ln(t)
            if abs(a-b)>3 and (max(a,b)>1.25*min(a,b)): errs.append((k,'V20',t,a,b))
            if fam(t)!=fam(ko): errs.append((k,'어미 계열',fam(ko),fam(t),t))
        if min(ln(t) for t in dk)>ln(ko): errs.append((k,'both longer',dk))
        a=x['blank']['answer']; ops=[o['en'] for o in x['blank']['options']]
        if a not in ops or len(set(ops))!=4: errs.append((k,'blank ops'))
        if len(re.findall(r'(?<![A-Za-z])'+re.escape(a)+r'(?![A-Za-z])',x['en']))!=1: errs.append((k,'blank answer occurrences'))
        dc=x['decoy']
        if dc in x['chunks'] or dc.lower() in x['en'].lower(): errs.append((k,'decoy in en',dc))
    for l in s['order']['lines']:
        if len(l['en'].split())>15: errs.append((si,'order >15 words',l['en']))
for si,(a,b) in enumerate(zip(src['situations'],d['situations'])):
    assert a['title']==b['title'] and a['nuance']==b['nuance']
    for j,(x,y) in enumerate(zip(a['sentences'],b['sentences'])):
        for f in ('en','ko','chunks','words','goal','tag','icon'): assert x[f]==y[f],(si,f)
        if x['why']!=y['why']: assert 'why' in P.get(f'{si}.{j}',{}),(si,j,'why')
    assert set(a['order'])==set(b['order'])
assert src['words']==d['words'] and src['theme']==d['theme']
print('errors',len(errs))
for e in errs: print('  ',e)
yaml.safe_dump(d,open(f'_reviewB_{T}_after.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
json.dump({'P':{k:{kk:vv for kk,vv in v.items()} for k,v in P.items()},'ORD':{k:{'lines':{str(i):c for i,c in v['lines'].items()},**{kk:vv for kk,vv in v.items() if kk!='lines'}} for k,v in ORD.items()}},open(f'_reviewB_{T}_proposal.json','w'),ensure_ascii=False,indent=1)
print('changed sentences',len(P),'orders',len(ORD))
Tg=importlib.import_module(f'_reviewB_{T}_tags')
A=Tg.after(P)
print('모양 전:',Tg.summary(Tg.BEFORE))
print('모양 후:',Tg.summary(A))
