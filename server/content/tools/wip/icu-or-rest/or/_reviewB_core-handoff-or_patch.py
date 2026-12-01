# 새 값(prop1~3)을 사본에 얹고 기계 확인 → _reviewB_core-handoff-or_after.yaml
import yaml,re,copy,os,importlib.util,sys
HERE=os.path.dirname(os.path.abspath(__file__))
src=os.path.join(HERE,'core-handoff-or.yaml')
d=yaml.safe_load(open(src)); orig=copy.deepcopy(d)
FIX=[];ORDER={}
for n in (1,2,3):
    p=os.path.join(HERE,f'_reviewB_core-handoff-or_prop{n}.py')
    s=importlib.util.spec_from_file_location(f'pp{n}',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
    FIX+=m.FIX; ORDER.update(m.ORDER)
def ln(t): return len(re.sub(r'\s','',t))
def v20(ko,o): a,b=ln(ko),ln(o); return not (max(a,b)/min(a,b)>1.25 and abs(a-b)>3)
err=[]
seen=set()
for (k,fld,c,why,new,shape) in FIX:
    if (k,fld) in seen: err.append(f'dup {k} {fld}')
    seen.add((k,fld))
    si,j=map(int,k.split('.')); x=d['situations'][si]['sentences'][j]
    if fld in ('D1','D2'):
        i=0 if fld=='D1' else 1
        x['distractorsKo'][i]=new
        if not v20(x['ko'],new): err.append(f'V20 {k} {fld} {ln(x["ko"])} vs {ln(new)} {new}')
        if new==x['ko']: err.append(f'same as ko {k}')
    elif fld=='blank':
        oi=[o['en'] for o in x['blank']['options']].index(x['blank']['answer'])
        ni=new['options'].index(new['answer'])
        if oi!=ni: err.append(f'blank pos {k} {oi}->{ni}')
        if len(set(new['options']))!=4: err.append(f'blank dup {k}')
        if len(re.findall(r'(?<![A-Za-z])'+re.escape(new['answer'])+r'(?![A-Za-z])',x['en']))!=1: err.append(f'blank answer not once {k} {new["answer"]}')
        x['blank']={'answer':new['answer'],'options':[{'en':o} for o in new['options']]}
    elif fld=='decoy':
        if new.lower() in x['en'].lower(): err.append(f'decoy in en {k}')
        if new in x['chunks']: err.append(f'decoy is chunk {k}')
        x['decoy']=new
    elif fld=='why':
        x['why']=new
    elif fld=='tag':
        x['tag']=new
    if len(set(x['distractorsKo']))!=2 or x['ko'] in x['distractorsKo']: err.append(f'dk dup {k}')
for si,(c,why,ch) in ORDER.items():
    o=d['situations'][si]['order']
    for i,l in ch['lines'].items():
        if len(l['en'].split())>15: err.append(f'order {si} line {i+1} >15 words')
        o['lines'][i]={'en':l['en'],'icon':l['icon'],'ko':l['ko'],'note':l['note']}
    o['why']=ch['why']
    if len({l['en'] for l in o['lines']})!=4: err.append(f'order {si} dup lines')
# B 필드만 바뀌었는지
B={'tag','icon','why','decoy','distractorsKo','blank'}
assert d['words']==orig['words']
for si,(a,b) in enumerate(zip(d['situations'],orig['situations'])):
    assert a.get('nuance')==b.get('nuance') and a['title']==b['title']
    for x,y in zip(a['sentences'],b['sentences']):
        for kk in set(x)|set(y):
            if kk not in B: assert x.get(kk)==y.get(kk),(si,kk)
out=os.path.join(HERE,'_reviewB_core-handoff-or_after.yaml')
yaml.safe_dump(d,open(out,'w'),allow_unicode=True,sort_keys=False,width=1000)
print('errors:',len(err)); [print('  ',e) for e in err]
print('wrote',out)
