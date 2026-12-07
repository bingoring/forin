import sys, yaml, copy
ROOT='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools'
sys.path.insert(0, ROOT)
import verify_lesson_content as v
D0=yaml.safe_load(open('or-position-injury.yaml'))
K={ (0,0):("On arm boards, keep the forearms supinated to protect the ulnar nerve.",['w-board','w-forearm','w-supinate','w-protect','w-ulnar','w-nerve']),
    (15,1):("I can't say yet what's causing the numbness.",['w-numbness']),
    (18,2):("Let's notify the team and ask whether to send a CK.",['w-notify','w-team','w-send','w-ck']),
    (19,1):("After a long case like this, we check every pressure point.",['w-check','w-pressure','w-point'])}
S={ (0,3):("I'll keep both palms turned up on the arm boards.",['w-palm','w-board']),
    (7,4):("Let's note the time and reassess again at the next pause.",['w-note','w-reassess'])}
def run(label, withK):
    D=copy.deepcopy(D0)
    for (i,j),(en,w) in S.items(): D['situations'][i]['sentences'][j].update(en=en,words=w)
    if withK:
        for (i,j),(en,w) in K.items(): D['situations'][i]['sentences'][j].update(en=en,words=w)
        for n in D['situations'][15]['nuance']:
            if n['kind']=='swap': n['words']=[x for x in n['words'] if x!='w-improve']
    else:
        t=D['situations'][19]['sentences'][1]; t['words']=[x for x in t['words'] if x!='w-eight']
    bank={w['id']:w for w in D['words']}
    used=set(); probs=[]
    for i,s in enumerate(D['situations']):
        su=set()
        for j,t in enumerate(s['sentences']):
            for wid in t['words']:
                if not v.word_appears(t['en'], bank[wid]['en']): probs.append(f'V2 {i}.{j} {wid}')
            su|=set(t['words'])
        used|=su
        if len(su)<8: probs.append(f'V3 sit {i} distinct={len(su)}')
        for n in s['nuance']:
            for wid in n.get('words',[]):
                if wid not in su: probs.append(f'V15 sit {i} {n["kind"]} {wid}')
    orph=[w for w in bank if w not in used]
    mins=min(len(set(w for t in s['sentences'] for w in t['words'])) for s in D['situations'])
    print(label, '| problems:', probs or 'none', '| orphans:', orph, '| min distinct:', mins)
run('K 모두 받음 + S1·S2 + 15 swap w-improve 빼기', True)
run('K 하나도 안 받음 + S1·S2 + 19.1 w-eight 빼기', False)
