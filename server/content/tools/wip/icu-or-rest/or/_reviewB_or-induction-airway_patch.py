# 새 값 적용 → _reviewB_or-induction-airway_after.yaml (+ _proposal.json). 대상 or-induction-airway.yaml은 읽기만 한다.
# 문장: d0 d1 blank decoy why icon tag (c에 사유, shape에 고친 뒤 모양). order: lines{i:{en,ko,note,icon}} why ko (c에 사유).
import yaml,re,copy,json,sys,os,importlib,glob
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W)
T='or-induction-airway'
P={};ORD={}
for m in sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(W,f'_reviewB_{T}_prop*.py'))):
    mod=importlib.import_module(m)
    for k in mod.P: assert k not in P,k
    P.update(mod.P); ORD.update(getattr(mod,'ORD',{}))
src=yaml.safe_load(open(f'{T}.yaml'))
d=copy.deepcopy(src)
def ln(s): return len(re.sub(r'\s','',s))
errs=[]
F=('d0','d1','blank','decoy','why','icon','tag')
for k,v in P.items():
    si,j=map(int,k.split('.')); x=d['situations'][si]['sentences'][j]
    for f in v['c']: assert f in F and f in v,(k,'reason without value',f)
    for f in F:
        if f in v: assert f in v['c'],(k,'value without reason',f)
    if any(f in v for f in ('d0','d1')): assert 'shape' in v and re.fullmatch(r'[SPNFW]{2}',v['shape']),(k,'shape')
    dk=list(x['distractorsKo'])
    if 'd0' in v: assert v['d0']!=dk[0],k; dk[0]=v['d0']
    if 'd1' in v: assert v['d1']!=dk[1],k; dk[1]=v['d1']
    x['distractorsKo']=dk
    if 'blank' in v:
        a,ops=v['blank']; old=[o['en'] for o in x['blank']['options']]
        if a!=x['blank']['answer']: errs.append((k,'answer changed'))
        if old.index(x['blank']['answer'])!=ops.index(a): errs.append((k,'answer slot moved',old.index(x['blank']['answer']),ops.index(a)))
        x['blank']={'answer':a,'options':[{'en':o} for o in ops]}
    for f in ('decoy','why','icon','tag'):
        if f in v: assert v[f]!=x[f],(k,f); x[f]=v[f]
for k,v in ORD.items():
    o=d['situations'][int(k)]['order']
    assert 'c' in v
    for i,ch in v.get('lines',{}).items():
        for f,val in ch.items(): assert val!=o['lines'][i].get(f),(k,i,f)
        o['lines'][i].update(ch)
    for f in ('why','ko'):
        if f in v: o[f]=v[f]
sys.path.insert(0,os.path.abspath(os.path.join(W,'../../..')))
from verify_lesson_content import NB_ICONS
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
        if x['icon'] not in NB_ICONS: errs.append((k,'icon',x['icon']))
        if len(x['tag'])>10: errs.append((k,'tag len'))
    for l in s['order']['lines']:
        if len(l['en'].split())>15: errs.append((si,'order >15 words',l['en']))
        if l['icon'] not in NB_ICONS: errs.append((si,'order icon',l['icon']))
    if len({l['en'] for l in s['order']['lines']})!=4: errs.append((si,'order dup'))
for si,(a,b) in enumerate(zip(src['situations'],d['situations'])):
    assert a['title']==b['title'] and a['nuance']==b['nuance']
    for x,y in zip(a['sentences'],b['sentences']):
        for f in ('en','ko','chunks','words','goal'): assert x[f]==y[f],(si,f)
    assert set(a['order'])==set(b['order'])
assert src['words']==d['words'] and src['theme']==d['theme']
print('errors',len(errs))
for e in errs: print('  ',e)
yaml.safe_dump(d,open(f'_reviewB_{T}_after.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
json.dump({'P':P,'ORD':{k:{**{kk:vv for kk,vv in v.items() if kk!='lines'},'lines':{str(i):c for i,c in v.get('lines',{}).items()}} for k,v in ORD.items()}},open(f'_reviewB_{T}_proposal.json','w'),ensure_ascii=False,indent=1)
print('changed sentences',len(P),'orders',len(ORD))
TG=importlib.import_module(f'_reviewB_{T}_tags')
ff,pc,crisis,two,cells=TG.summary(TG.after(P))
print(f'모양 후: FF {len(ff)} {ff}')
print(f'모양 후: P칸 {len(pc)} · 위기 P칸 {len(crisis)} · PP {two} · cells {dict(cells)}')
