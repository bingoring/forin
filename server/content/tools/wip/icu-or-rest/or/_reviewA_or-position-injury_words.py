import sys, yaml, itertools, re
ROOT='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools'
sys.path.insert(0, ROOT)
import verify_lesson_content as v
D=yaml.safe_load(open('or-position-injury.yaml'))
W=D['words']
kos={}
for w in W: kos.setdefault(w['ko'],[]).append(w['id'])
print('## decoyChips alternate paths (all permutations of subsets of fragments+decoys, per word-token)')
alt=0
for w in W:
    frags=[f for word in w['chips'] for f in word]
    pool=frags+list(w['decoyChips'])
    target=w['en'].replace(' ','').lower()
    found=set()
    for r in range(1,len(pool)+1):
        for perm in itertools.permutations(range(len(pool)),r):
            s=''.join(pool[i] for i in perm).lower()
            if s==target:
                seq=tuple(pool[i] for i in perm)
                if list(seq)!=frags: found.add(seq)
    if found:
        alt+=1; print(w['id'], w['en'], frags, w['decoyChips'], '->', found)
print('alt paths:', alt)
print('## all decoys (for offensive read)')
print(sorted(set(d for w in W for d in w['decoyChips'])))
print('## all distractorsEn (for offensive read)')
print(sorted(set(d for w in W for d in w['distractorsEn'])))
print('## dKo equal to another bank word ko')
for w in W:
    for d in w['distractorsKo']:
        if d in kos and w['id'] not in kos[d]: print(w['id'], w['ko'], 'dKo', d, '= ko of', kos[d])
print('## duplicate ko in bank')
for k,ids in kos.items():
    if len(ids)>1: print(k, ids)
print('## length tells (should be 0)')
for w in W:
    for k,a in (('distractorsEn',w['en']),('distractorsKo',w['ko'])):
        for o in w[k]:
            if v.length_tell(a,o): print(w['id'],k,o)
print('## v45 check issues')
for w in W:
    for r in v.check_word_v45(w): print(r)
