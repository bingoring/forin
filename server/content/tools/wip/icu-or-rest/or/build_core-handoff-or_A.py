import yaml, glob, io, copy, re
D='/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools/wip/icu-or-rest/or/'
base=yaml.safe_load(open(D+'base-core-handoff-or.yaml',encoding='utf-8'))
REMOVE={'w-'+x for x in 'name know today now go patient nurse time have get thing another else only ago thirty minute'.split()}
# 단어 ko 정리
KO={'w-chart':'차트(기록하다)','w-line':'라인(줄)','w-pass':'(정보를) 넘기다','w-tell':'알려 주다','w-item':'사항'}
# w-line 은 "말을 맞추다"와 "통역사 연결" 문장에서 태그를 뺀다
UNTAG=[(6,3,'w-line'),(12,0,'w-line')]
adds={}
for f in sorted(glob.glob(D+'add_core-handoff-or_A_words_*.yaml')):
    for x in yaml.safe_load(open(f,encoding='utf-8')): adds[x['id']]=x
exko={}
for s in base['situations']:
    for x in s['sentences']: exko[x['en']]=x['ko']
words=[]
for w in base['words']:
    if w['id'] in REMOVE: continue
    a=adds[w['id']]; w=dict(w)
    if w['id'] in KO: w['ko']=KO[w['id']]
    w['cue']=a['cue']; w['tag']=a['tag']
    w['distractorsEn']=[str(v) for v in a['dEn']]; w['distractorsKo']=[str(v) for v in a['dKo']]
    w['chips']=[[str(p) for p in word] for word in a['chips']]
    w['decoyChips']=[str(v) for v in a['dec']]
    w['exKo']=exko[w['example']]
    words.append(w)
base['words']=words
for si,s in enumerate(base['situations']):
    for xi,x in enumerate(s['sentences']):
        x['words']=[w for w in x['words'] if w not in REMOVE and not (si,xi,w) in UNTAG]
nu={}
for f in sorted(glob.glob(D+'add_core-handoff-or_A_nuance_*.yaml')):
    for x in yaml.safe_load(open(f,encoding='utf-8')): nu[x['s']]=x
def put(lst,item,at):
    lst=list(lst); lst.insert(at,item); return lst
for si,s in enumerate(base['situations']):
    n=nu[si]; out=[]
    sl=n['slider']; out.append({'kind':'slider','words':sl['words'],'cue':sl['cue'],'scale':sl['scale'],'answerAt':sl['answerAt'],'why':sl['why'],'example':sl['example'],'exKo':sl['exKo']})
    c=n['context']
    bad=c['bad']; scenes=[dict(who=o['who'],icon=o['icon'],en=o['en'],ok=True) for o in c['ok']]
    scenes=put(scenes,dict(who=bad['who'],icon=bad['icon'],en=bad['en'],ok=False,fix=bad['fix']),c['at'])
    out.append({'kind':'context','words':c['words'],'word':c['word'],'ko':c['ko'],'scenes':scenes,'why':c['why']})
    w=n['swap']
    opts=put([w['orig'],w['other']],w['answer'],w['at'])
    notes={w['orig']:w['notes']['orig'],w['answer']:w['notes']['answer'],w['other']:w['notes']['other']}
    out.append({'kind':'swap','words':w['words'],'who':w['who'],'icon':w['icon'],'before':['',w['orig'],''],'options':opts,'answer':w['answer'],'notes':notes,'why':w['why'],'ko':w['ko']})
    s['nuance']=out
yaml.safe_dump(base,open(D+'core-handoff-or.A.yaml','w',encoding='utf-8'),allow_unicode=True,sort_keys=False,width=200)
ch=[]
for k,v in KO.items():
    ch.append({'kind':'word','id':k,'fields':['ko'],'why':{'w-chart':'명사(차트)와 동사(기록하다) 용법이 섞여 있어 둘 다 담는다','w-line':'문장 대부분이 정맥 라인·연결선 뜻이라 ko를 맞추고, 뜻이 다른 두 문장의 태그를 뺀다','w-pass':'give와 ko(전달하다)가 같아 듣고 뜻 고르기에서 정답이 둘이 된다','w-tell':'say와 ko(말하다)가 같아 정답이 둘이 된다','w-item':'section과 ko(항목)가 같아 정답이 둘이 된다'}[k]})
sit_idx={}
for si,s in enumerate(base['situations']):
    orig=yaml.safe_load(open(D+'base-core-handoff-or.yaml',encoding='utf-8'))['situations'][si]
    for xi,(a,b) in enumerate(zip(orig['sentences'],s['sentences'])):
        if a['words']!=b['words']:
            why='쉬운 단어 태그를 뺀다' if not any((si,xi)==(u[0],u[1]) for u in UNTAG) else 'w-line 태그를 뺀다(이 문장의 line은 다른 뜻) 및 쉬운 단어 태그를 뺀다'
            ch.append({'kind':'sentence','situation':s['title'],'index':xi,'fields':['words'],'why':why})
for r in sorted(REMOVE):
    ch.append({'kind':'word-remove','id':r,'why':'너무 쉬운 단어 — 어느 문장도 태그하지 않게 됐다'})
yaml.safe_dump({'theme':base['theme'],'changes':ch},open(D+'changes-core-handoff-or.yaml','w',encoding='utf-8'),allow_unicode=True,sort_keys=False,width=200)
print('ok',len(words))
