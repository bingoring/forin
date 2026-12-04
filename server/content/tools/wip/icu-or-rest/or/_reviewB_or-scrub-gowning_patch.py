# or-scrub-gowning B 검토 — 새 값 적용 → _reviewB_or-scrub-gowning_after.yaml (+ _proposal.json)
# 검사: 필드마다 사유 있음, 같은 값으로 바꾸지 않음, 문장 키가 prop 파일끼리 겹치지 않음,
#       V20(1.25배·3자), 두 오답 중 하나는 정답 길이 이하, 빈칸 경계·정답 칸 자리 그대로, decoy가 en·청크에 없음,
#       order 줄 15단어 이하·4줄 서로 다름, B 필드 말고는 원본과 같음.
import yaml,re,copy,json,sys,os,importlib
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
P={};ORD={}
for m in ['_reviewB_or-scrub-gowning_prop1','_reviewB_or-scrub-gowning_prop2','_reviewB_or-scrub-gowning_prop3']:
    if os.path.exists(os.path.join(W,m+'.py')):
        mod=importlib.import_module(m)
        dup=set(P)&set(mod.P); assert not dup,('duplicate sentence keys',m,dup)
        dupo=set(ORD)&set(mod.ORD); assert not dupo,('duplicate order keys',m,dupo)
        P.update(mod.P); ORD.update(mod.ORD)
T=importlib.import_module('_reviewB_or-scrub-gowning_tags')
src=yaml.safe_load(open(os.path.join(W,'or-scrub-gowning.yaml')))
d=copy.deepcopy(src)
def ln(s): return len(re.sub(r'\s','',s))
errs=[]
FIELDS=('d0','d1','blank','decoy','tag','icon','why')
AFTER=dict(T.BEFORE)
for k,v in P.items():
    si,j=map(int,k.split('.')); x=d['situations'][si]['sentences'][j]
    for f in v.get('c',{}):
        assert f in FIELDS,(k,f); assert f in v,(k,'classified but no value',f)
    for f in FIELDS:
        if f in v: assert f in v['c'],(k,'value without reason',f)
    if 'sh' in v: AFTER[k]=v['sh']
    elif 'd0' in v or 'd1' in v: errs.append((k,'dk changed but no sh'))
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
        if f in v:
            assert v[f]!=x[f],(k,f,'same'); x[f]=v[f]
for k,v in ORD.items():
    o=d['situations'][int(k)]['order']
    assert 'c' in v,(k,'order without reason')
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
yaml.safe_dump(d,open(os.path.join(W,'_reviewB_or-scrub-gowning_after.yaml'),'w'),allow_unicode=True,sort_keys=False,width=1000)
json.dump({'P':P,'ORD':ORD,'AFTER':AFTER},open(os.path.join(W,'_reviewB_or-scrub-gowning_proposal.json'),'w'),ensure_ascii=False,indent=1,default=str)
print('changed sentences',len(P),'orders',len(ORD))
