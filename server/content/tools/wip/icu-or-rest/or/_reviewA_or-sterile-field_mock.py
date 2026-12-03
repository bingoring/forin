import yaml, copy
d=yaml.safe_load(open('or-sterile-field.yaml'))
S=d['situations']
def sent(s,j): return S[s]['sentences'][j]
def drop(s,j,w): sent(s,j)['words'].remove(w)
# 문장 바뀜
sent(17,3)['en']="Immediate-use sterilization works, but it's not our first choice."; sent(17,3)['words']=['w-immediate','w-work','w-first','w-choice']
sent(16,4)['en']="We'll pull a verified set right away."; sent(16,4)['words']=['w-pull','w-verify']
# 태그 빼기
drop(12,1,'w-cover'); drop(15,1,'w-hold'); drop(13,1,'w-back'); drop(9,3,'w-risk'); drop(19,2,'w-risk')
drop(3,2,'w-break'); drop(19,4,'w-slow'); drop(19,4,'w-safe'); drop(10,3,'w-clothes')
for n in S[13]['nuance']:
    if n['kind']=='swap': n['words'].remove('w-back')
for n in S[9]['nuance']:
    if n['kind']=='swap': n['words'].remove('w-risk')
d['words']=[w for w in d['words'] if w['id']!='w-clothes']
# KP 대안(11.1)을 받아들인 경우도 함께 본다
alt=copy.deepcopy(S[11]['sentences'][1]['words'])
used=set(); bad=[]
for si,s in enumerate(S):
    ws=set(w for t in s['sentences'] for w in t['words']); used|=ws
    v15=[(n['kind'],w) for n in s['nuance'] for w in n.get('words',[]) if w not in ws]
    print(si, 'V3 distinct=',len(ws), 'OK' if len(ws)>=8 else 'FAIL', 'V15', v15 or 'ok')
orph=[w['id'] for w in d['words'] if w['id'] not in used]
print('orphans',orph, 'words',len(d['words']))
# 11.1 대안
S[11]['sentences'][1]['words']=['w-front','w-chest','w-table','w-level','w-stay','w-sterile']
ws=set(w for t in S[11]['sentences'] for w in t['words'])
print('11.1alt V3',len(ws),'V15',[(n['kind'],w) for n in S[11]['nuance'] for w in n.get('words',[]) if w not in ws])
used2=set(w for s in S for t in s['sentences'] for w in t['words'])
print('11.1alt orphans',[w['id'] for w in d['words'] if w['id'] not in used2])
# 어디에 example로 쓰였는지
ex={}
for w in d['words']: ex.setdefault(w['example'],[]).append(w['id'])
for s,j in [(17,3),(16,4),(12,1),(15,1),(13,1),(9,3),(19,2),(3,2),(19,4),(10,3),(0,4),(2,2),(15,0),(17,0),(19,1),(15,3),(20,3),(10,4),(3,4),(7,2),(13,2),(11,4),(2,0),(2,3),(18,1),(11,1),(2,1),(10,1),(14,2)]:
    pass
import yaml as y
orig=y.safe_load(open('or-sterile-field.yaml'))
for s,j in [(17,3),(16,4),(12,1),(15,1),(13,1),(9,3),(19,2),(3,2),(19,4),(10,3),(0,4),(2,2),(15,0),(17,0),(19,1),(15,3),(20,3),(10,4),(3,4),(7,2),(13,2),(11,4),(2,0),(2,3),(18,1),(18,4),(11,1),(2,1),(10,1),(14,2),(14,4),(7,3),(1,4),(19,4)]:
    en=orig['situations'][s]['sentences'][j]['en']
    print(f"{s}.{j} example of:", [w['id'] for w in orig['words'] if w['example']==en])
