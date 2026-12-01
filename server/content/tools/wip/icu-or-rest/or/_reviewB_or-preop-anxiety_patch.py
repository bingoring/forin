# B 검토 제안값(prop*.py)을 사본에 얹고 기계 조건을 assert로 확인한다. 대상 파일은 읽기만 한다.
import yaml, copy, re, glob, sys, subprocess
sys.path.insert(0,'/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools')
from verify_lesson_content import length_tell
SRC='or-preop-anxiety.yaml'; OUT='_reviewB_or-preop-anxiety_after.yaml'
d=yaml.safe_load(open(SRC)); a=copy.deepcopy(d)
NS={'P':{}, 'O':{}, 'SH':{}}
for f in sorted(glob.glob('_reviewB_or-preop-anxiety_prop*.py')):
    exec(open(f).read(), NS)
P,O,SH=NS['P'],NS['O'],NS['SH']
def L(t): return len(re.sub(r'\s','',t))
errs=[]
for key,it in P.items():
    si,j=map(int,key.split('.'))
    x=a['situations'][si]['sentences'][j]; o=d['situations'][si]['sentences'][j]
    for k,v in it.items():
        if k=='shape': continue
        if k=='d1': x['distractorsKo'][0]=v['new']
        elif k=='d2': x['distractorsKo'][1]=v['new']
        elif k=='decoy': x['decoy']=v['new']
        elif k in ('tag','why','icon'): x[k]=v['new']
        elif k=='blank':
            ans=v.get('answer',o['blank']['answer'])
            x['blank']={'answer':ans,'options':[{'en':e} for e in v['new']]}
        else: errs.append(f'{key}: unknown field {k}')
for si,it in O.items():
    od=a['situations'][si]['order']
    for idx,ln in it.get('lines',{}).items():
        od['lines'][idx].update(ln)
    if 'why_new' in it: od['why']=it['why_new']
    if 'ko_new' in it: od['ko']=it['ko_new']
# 검사
for si,s in enumerate(a['situations']):
    so=d['situations'][si]
    assert s.get('nuance')==so.get('nuance'), f'nuance changed S{si}'
    for j,x in enumerate(s['sentences']):
        o=so['sentences'][j]; key=f'{si}.{j}'
        for k in ('en','ko','chunks','words','goal'):
            assert x[k]==o[k], f'{key} {k} changed'
        ko=x['ko']; dk=x['distractorsKo']
        assert len(dk)==2 and dk[0]!=dk[1] and ko not in dk, key
        for t in dk:
            if length_tell(ko,t): errs.append(f'{key}: V20 {t}')
        if key in P and ('d1' in P[key] or 'd2' in P[key]) and min(L(t) for t in dk)>L(ko):
            errs.append(f'{key}: 두 오답 모두 정답보다 김')
        b=x['blank']; ans=b['answer']; opts=[q['en'] for q in b['options']]
        if len(re.findall(r'(?<![A-Za-z])'+re.escape(ans)+r'(?![A-Za-z])',x['en']))!=1: errs.append(f'{key}: blank answer boundary')
        if len(set(opts))!=4 or ans not in opts: errs.append(f'{key}: blank options')
        oo=[q['en'] for q in o['blank']['options']]
        if opts.index(ans)!=oo.index(o['blank']['answer']): errs.append(f'{key}: 정답 칸 자리 바뀜 {oo.index(o["blank"]["answer"])+1}->{opts.index(ans)+1}')
        dc=x['decoy']
        if dc.lower() in x['en'].lower() or dc in x['chunks']: errs.append(f'{key}: decoy in en')
        if key not in SH: errs.append(f'{key}: SH 없음')
    ls=s['order']['lines']
    assert len(ls)==4
    for l in ls:
        if len(l['en'].split())>15: errs.append(f'S{si} order >15w: {l["en"]}')
        assert l.get('icon')
assert a['words']==d['words'] and a['theme']==d['theme']
print('\n'.join(errs) if errs else 'assert OK')
yaml.safe_dump(a,open(OUT,'w'),allow_unicode=True,sort_keys=False,width=1000)
r=subprocess.run(['python3','/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools/verify_one_theme.py','or',OUT],capture_output=True,text=True)
print((r.stdout+r.stderr).strip()[-1500:])
