import yaml, copy, glob
T='or-pacu-emergence'
base=yaml.safe_load(open(f'base-{T}.yaml'))
doc=copy.deepcopy(base)
# -- decision 11 cleanup
REMOVE={'w-go':'공통 쉬운 단어(go)','w-hand':'공통 쉬운 단어(hand)','w-head':'공통 쉬운 단어(head)','w-minute':'공통 쉬운 단어(minute)',
 'w-zero':'공통 쉬운 단어(zero)','w-ten':'공통 쉬운 단어(ten)','w-bad':'공통 쉬운 단어(bad)','w-afternoon':'공통 쉬운 단어(afternoon)',
 'w-eye':'간호사가 이미 아는 말','w-thursday':'간호사가 이미 아는 말','w-together':'간호사가 이미 아는 말','w-side':'간호사가 이미 아는 말'}
UNTAG={(1,2):['w-open'],(16,2):['w-open'],(16,0):['w-pressure'],(16,3):['w-pressure'],(10,4):['w-close']}
ADD_TAG={(4,3):['w-point']}
changes=[]
for i,s in enumerate(doc['situations']):
    for j,x in enumerate(s['sentences']):
        old=list(x.get('words') or [])
        new=[w for w in old if w not in REMOVE and w not in UNTAG.get((i,j),[])]+ADD_TAG.get((i,j),[])
        if new!=old:
            x['words']=new
            diff=[f'-{w}' for w in old if w not in new]+[f'+{w}' for w in new if w not in old]
            changes.append({'kind':'sentence','situation':s['title'],'index':j,'fields':['words'],'why':'태그 정리 '+' '.join(diff)})
doc['words']=[w for w in doc['words'] if w['id'] not in REMOVE]
for k,v in REMOVE.items():
    changes.append({'kind':'word-remove','id':k,'why':v+' — 어느 문장도 태그하지 않음'})
W={w['id']:w for w in doc['words']}
def edit(wid,why,**kw):
    W[wid].update(kw)
    changes.append({'kind':'word','id':wid,'fields':list(kw),'why':why})
edit('w-close','문장이 부사 closely — 헤드워드를 부사로',en='closely',ipa='/ˈkloʊsli/')
edit('w-immediate','문장이 부사 immediately — 헤드워드를 부사로',en='immediately',ipa='/ɪˈmiːdiətli/',ko='즉시')
edit('w-partial','문장이 부사 partially — 헤드워드를 부사로',en='partially',ipa='/ˈpɑːrʃəli/',ko='부분적으로')
edit('w-collapse','문장은 동사 collapsing',ko='허탈에 빠지다')
edit('w-breathe','예문에 헤드워드 breathe가 없었음',example="I'm giving you some oxygen to help you breathe easier.")
edit('w-confirm','w-check(확인하다)와 ko가 같아 정답이 둘이 됨',ko='확실히 확인하다')
edit('w-medication','w-medicine(약)과 ko가 같음',ko='처방 약')
edit('w-prep','w-prepare(준비하다)와 ko가 같음',ko='미리 채비하다')
edit('w-done','w-over(끝난)와 ko가 같음',ko='다 마친')
W['w-point']={'id':'w-point','en':'point','ipa':'/pɔɪnt/','ko':'(손가락으로) 짚다','icon':'board','example':'Can you point to where it hurts most?'}
doc['words'].insert([w['id'] for w in doc['words']].index('w-hurt')+1,W['w-point'])
changes.append({'kind':'word-add','id':'w-point','why':'w-zero·w-ten·w-bad 태그를 빼서 모자란 단어 — 문장 4.3에 이미 있음'})
# -- v45 word fields
rows={}
for f in sorted(glob.glob(f'add_{T}_A_words_*.yaml')):
    for k,v in yaml.safe_load(open(f)).items():
        assert k not in rows,k; rows[k]=v
ko_of={x['en']:x['ko'] for s in doc['situations'] for x in s['sentences']}
assert set(rows)==set(W),(set(W)-set(rows),set(rows)-set(W))
for w in doc['words']:
    cue,tag,den,dko,chips,decoy=rows[w['id']].split('|')
    w.update(exKo=ko_of[w['example']],cue=cue,tag=tag,distractorsEn=den.split(';'),distractorsKo=dko.split(';'),
             chips=[p.split('/') for p in chips.split(' ')],decoyChips=decoy.split(' '))
# -- nuance
N={}
for f in sorted(glob.glob(f'add_{T}_A_nuance_*.yaml')):
    for e in yaml.safe_load(open(f)):
        assert e['t'] not in N; N[e['t']]=e
assert set(N)=={s['title'] for s in doc['situations']}
for s in doc['situations']:
    e=N[s['title']]; out=[]
    if 'sl' in e:
        ws,cue,scale,at,why,ex,exko=e['sl']
        out.append(dict(kind='slider',words=ws,cue=cue,scale=scale,answerAt=at,why=why,example=ex,exKo=exko))
    else:
        ws,pairs,dec,why=e['pr']
        out.append(dict(kind='pair',words=ws,pairs=pairs,decoys=dec,why=why))
    ws,word,ko,scs,why=e['cx']
    scenes=[]
    for sc in scs:
        d=dict(who=sc[0],icon=sc[1],en=sc[2],ok=sc[3])
        if not sc[3]: d['fix']=sc[4]
        scenes.append(d)
    out.append(dict(kind='context',words=ws,word=word,ko=ko,scenes=scenes,why=why))
    ws,who,icon,before,opts,ai,notes,ko,why=e['sw']
    out.append(dict(kind='swap',words=ws,who=who,icon=icon,before=before,options=opts,answer=opts[ai],
                    notes=dict(zip(opts,notes)),ko=ko,why=why))
    s['nuance']=out
yaml.safe_dump(doc,open(f'{T}.A.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
yaml.safe_dump({'theme':T,'changes':changes},open(f'changes-{T}.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
