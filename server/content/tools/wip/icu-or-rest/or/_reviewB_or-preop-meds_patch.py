# or-preop-meds B 검토 — 새 값 적용 → _reviewB_or-preop-meds_after.yaml
import yaml,re,copy,json,sys,os,importlib
sys.path.insert(0,'.')
P={};ORD={}
for m in ['_reviewB_or-preop-meds_prop1','_reviewB_or-preop-meds_prop2','_reviewB_or-preop-meds_prop3']:
    if os.path.exists(m+'.py'):
        mod=importlib.import_module(m); P.update(mod.P); ORD.update(mod.ORD)
src=yaml.safe_load(open('or-preop-meds.yaml'))
d=copy.deepcopy(src)
def ln(s): return len(re.sub(r'\s','',s))
errs=[]
FIELDS=('d0','d1','blank','decoy','tag','icon','why')
for k,v in P.items():
    si,j=map(int,k.split('.')); x=d['situations'][si]['sentences'][j]
    for f in v.get('c',{}):
        assert f in FIELDS,(k,f); assert f in v,(k,'classified but no value',f)
    for f in FIELDS:
        if f in v: assert f in v['c'],(k,'value without reason',f)
    dk=list(x['distractorsKo'])
    if 'd0' in v: assert v['d0']!=dk[0],(k,'d0 same'); dk[0]=v['d0']
    if 'd1' in v: assert v['d1']!=dk[1],(k,'d1 same'); dk[1]=v['d1']
    x['distractorsKo']=dk
    if 'blank' in v:
        a,ops=v['blank']
        old=[o['en'] for o in x['blank']['options']]
        if old.index(x['blank']['answer'])!=ops.index(a): errs.append((k,'blank answer slot moved',old.index(x['blank']['answer']),ops.index(a)))
        x['blank']={'answer':a,'options':[{'en':o} for o in ops]}
    for f in ('decoy','tag','icon','why'):
        if f in v: x[f]=v[f]
for k,v in ORD.items():
    o=d['situations'][int(k)]['order']
    for i,ch in v.get('lines',{}).items(): o['lines'][i].update(ch)
    for f in ('why','ko'):
        if f in v: o[f]=v[f]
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
        if len(x['tag'])>10: errs.append((k,'tag long'))
    for l in s['order']['lines']:
        if len(l['en'].split())>15: errs.append((si,'order >15 words',l['en']))
    if len(set(l['en'] for l in s['order']['lines']))!=4: errs.append((si,'order dup'))
for si,(a,b) in enumerate(zip(src['situations'],d['situations'])):
    assert a['title']==b['title'] and a['nuance']==b['nuance']
    for x,y in zip(a['sentences'],b['sentences']):
        for f in ('en','ko','chunks','words','goal'): assert x[f]==y[f]
    assert set(a['order'])==set(b['order'])
assert src['words']==d['words'] and src['theme']==d['theme']
print('errors',len(errs))
for e in errs: print('  ',e)
yaml.safe_dump(d,open('_reviewB_or-preop-meds_after.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
json.dump({'P':P,'ORD':ORD},open('_reviewB_or-preop-meds_proposal.json','w'),ensure_ascii=False,indent=1,default=str)
print('changed sentences',len(P),'orders',len(ORD))
