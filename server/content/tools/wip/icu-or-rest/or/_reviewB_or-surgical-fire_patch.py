# 새 값 적용 → _reviewB_or-surgical-fire_after.yaml (+ _proposal.json). 대상 파일은 읽기만 한다.
import yaml,re,copy,json,sys,os,importlib
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W)
P={};ORD={}
for m in ['_reviewB_or-surgical-fire_prop1','_reviewB_or-surgical-fire_prop2','_reviewB_or-surgical-fire_prop3','_reviewB_or-surgical-fire_prop4']:
    if not os.path.exists(m+'.py'): continue
    mod=importlib.import_module(m)
    for k in mod.P: assert k not in P,k
    P.update(mod.P); ORD.update(mod.ORD)
# decoy 일괄 점검(prop5): 있는 항목에 덧붙이고, 없으면 오답 모양을 저작자 표 그대로 둔 항목을 만든다
if os.path.exists('_reviewB_or-surgical-fire_prop5.py'):
    _K=json.load(open('_kinds_or-surgical-fire_B.json')); _M={'s':'S','v':'S','e':'S','p':'P','f':'F','n':'N'}
    for k,(dc,cl,why) in importlib.import_module('_reviewB_or-surgical-fire_prop5').DEC.items():
        e=P.setdefault(k,{'c':{},'shape':''.join(_M[c] for c in _K[k][0])})
        assert 'decoy' not in e,(k,'decoy twice')
        e['decoy']=dc; e['c']['decoy']=(cl,why)
src=yaml.safe_load(open('or-surgical-fire.yaml'))
d=copy.deepcopy(src)
def ln(s): return len(re.sub(r'\s','',s))
errs=[]
F=('d0','d1','blank','decoy','tag','why')
for k,v in P.items():
    si,j=map(int,k.split('.')); x=d['situations'][si]['sentences'][j]
    for f in v['c']: assert f in F and f in v,(k,'reason without value',f)
    for f in F:
        if f in v: assert f in v['c'],(k,'value without reason',f)
    assert 'shape' in v and re.fullmatch(r'[SPNF]{2}',v['shape']),(k,'shape')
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
    for l in s['order']['lines']:
        if len(l['en'].split())>15: errs.append((si,'order >15 words',l['en']))
for si,(a,b) in enumerate(zip(src['situations'],d['situations'])):
    assert a['title']==b['title'] and a['nuance']==b['nuance']
    for x,y in zip(a['sentences'],b['sentences']):
        for f in ('en','ko','chunks','words','goal'): assert x[f]==y[f]
    assert set(a['order'])==set(b['order'])
assert src['words']==d['words'] and src['theme']==d['theme']
print('errors',len(errs))
for e in errs: print('  ',e)
yaml.safe_dump(d,open('_reviewB_or-surgical-fire_after.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
json.dump({'P':P,'ORD':{k:{'lines':{str(i):c for i,c in v['lines'].items()},**{kk:vv for kk,vv in v.items() if kk!='lines'}} for k,v in ORD.items()}},open('_reviewB_or-surgical-fire_proposal.json','w'),ensure_ascii=False,indent=1)
print('changed sentences',len(P),'orders',len(ORD))
