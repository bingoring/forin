# 새 값 적용 → _reviewB_or-esu-grounding_after.yaml (+ _proposal.json). 대상 파일은 읽기만 한다.
import yaml,re,copy,json,sys,os,importlib,glob,subprocess,hashlib
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W)
ROOT=os.path.abspath(os.path.join(W,'../../..'))
T='or-esu-grounding'
TARGET=f'{T}.yaml'; AFTER=f'_reviewB_{T}_after.yaml'
md5=lambda p: hashlib.md5(open(p,'rb').read()).hexdigest()
m0=md5(TARGET)
P={};ORD={}
for p in sorted(glob.glob(os.path.join(W,f'_reviewB_{T}_prop*.py'))):
    mod=importlib.import_module(os.path.splitext(os.path.basename(p))[0])
    for k in mod.P: assert k not in P,('dup',k)
    P.update(mod.P)
    for k in getattr(mod,'ORD',{}): assert k not in ORD,('dup ord',k)
    ORD.update(getattr(mod,'ORD',{}))
src=yaml.safe_load(open(TARGET))
d=copy.deepcopy(src)
def ln(s): return len(re.sub(r'\s','',s))
errs=[]
F=('d0','d1','blank','decoy','tag','icon','why')
for k,v in P.items():
    si,j=map(int,k.split('.')); x=d['situations'][si]['sentences'][j]
    for f in v['c']: assert f in F and f in v,(k,'reason without value',f)
    for f in F:
        if f in v: assert f in v['c'],(k,'value without reason',f)
    assert 'shape' in v and re.fullmatch(r'[SPNFW]{2}',v['shape']),(k,'shape')
    dk=list(x['distractorsKo'])
    if 'd0' in v: assert v['d0']!=dk[0],k; dk[0]=v['d0']
    if 'd1' in v: assert v['d1']!=dk[1],k; dk[1]=v['d1']
    x['distractorsKo']=dk
    if 'blank' in v:
        a,ops=v['blank']
        old=[o['en'] for o in x['blank']['options']]
        if old.index(x['blank']['answer'])!=ops.index(a): errs.append((k,'answer slot moved',old.index(x['blank']['answer']),ops.index(a)))
        x['blank']={'answer':a,'options':[{'en':o} for o in ops]}
    for f in ('decoy','tag','icon','why'):
        if f in v: x[f]=v[f]
for k,v in ORD.items():
    o=d['situations'][int(k)]['order']
    for i,ch in v['lines'].items(): o['lines'][int(i)].update(ch)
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
        hk='holster' in ko
        for t in dk:
            if ('홀스터' in t and hk) or ('holster' in t and '홀스터' in ko): errs.append((k,'holster 표기',t))
    for l in s['order']['lines']:
        if len(l['en'].split())>15: errs.append((si,'order >15 words',l['en']))
for si,(a,b) in enumerate(zip(src['situations'],d['situations'])):
    assert a['title']==b['title'] and a['nuance']==b['nuance']
    for x,y in zip(a['sentences'],b['sentences']):
        for f in ('en','ko','chunks','words','goal'): assert x[f]==y[f],(si,f)
    assert set(a['order'])==set(b['order']) and len(a['order']['lines'])==len(b['order']['lines'])
assert src['words']==d['words'] and src['theme']==d['theme']
print('errors',len(errs))
for e in errs: print('  ',e)
yaml.safe_dump(d,open(AFTER,'w'),allow_unicode=True,sort_keys=False,width=1000)
json.dump({'P':P,'ORD':{k:{'lines':{str(i):c for i,c in v['lines'].items()},**{kk:vv for kk,vv in v.items() if kk!='lines'}} for k,v in ORD.items()}},open(f'_reviewB_{T}_proposal.json','w'),ensure_ascii=False,indent=1)
print('changed sentences',len(P),'orders',len(ORD))
assert md5(TARGET)==m0
print('target md5',m0,'(unchanged)')
r=subprocess.run([sys.executable,os.path.join(ROOT,'verify_one_theme.py'),'or',os.path.join(W,AFTER)],capture_output=True,text=True)
print('\n'.join(l for l in r.stdout.splitlines() if l.strip())[-1500:])
