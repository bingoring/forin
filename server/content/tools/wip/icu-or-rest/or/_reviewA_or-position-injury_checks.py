import sys, yaml, json, re, itertools
from collections import Counter
ROOT='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools'
sys.path.insert(0, ROOT)
import verify_lesson_content as v
D=yaml.safe_load(open('or-position-injury.yaml'))
IN=json.load(open('in-or-position-injury.json'))
KP=set(k for s in IN['situations'] for k in s['keyPhrases'])
bank={w['id']:w for w in D['words']}
print("## swap concat")
pos=Counter()
for i,s in enumerate(D['situations']):
    for n in s['nuance']:
        if n['kind']=='swap':
            b=n['before']; ai=n['options'].index(n['answer']); pos[ai]+=1
            print(i, repr(b[0]), repr(b[2]), 'b1_in_opts' if b[1] in n['options'] else 'B1 NOT IN OPTS', 'ans_idx', ai, 'b1==ans' if b[1]==n['answer'] else '')
            for o in n['options']: print('    ', b[0]+o+b[2])
print('swap ans pos', pos)
print("## context")
pos=Counter()
for i,s in enumerate(D['situations']):
    for n in s['nuance']:
        if n['kind']=='context':
            w=n['word'].lower()
            hits=[w in sc['en'].lower() for sc in n['scenes']]
            bad=[k for k,sc in enumerate(n['scenes']) if not sc['ok']]; pos[bad[0]]+=1
            print(i, n['word'], hits, 'bad@',bad, 'fix has word:', w in n['scenes'][bad[0]]['fix'].lower(), [sc['who'] for sc in n['scenes']])
print('ctx bad pos', pos)
print("## slider")
ap=Counter()
for i,s in enumerate(D['situations']):
    for n in s['nuance']:
        if n['kind']=='slider':
            L=[len(x) for x in n['scale']]; a=n['answerAt']; ap[a]+=1
            rank='longest' if L[a]==max(L) and L.count(max(L))==1 else ('shortest' if L[a]==min(L) and L.count(min(L))==1 else 'mid/tie')
            print(i, 'ans',a, L, rank)
print('slider pos', ap)
print("## nuance words in situation sentences (V15)")
for i,s in enumerate(D['situations']):
    used=set(w for t in s['sentences'] for w in t['words'])
    for n in s['nuance']:
        miss=[w for w in n['words'] if w not in used]
        if miss: print('  V15?', i, n['kind'], miss)
print("## chunk suspicious endings")
END_BAD=re.compile(r"\b(the|a|an|of|and|or|to|with|for|in|on|at|by|from|your|her|his|my|this|that|is|are|be|we|I|you|she|he|can|could|will|would|as|if|while|before|after|any|no|nothing|let me|let's|it)$", re.I)
for i,s in enumerate(D['situations']):
    for j,t in enumerate(s['sentences']):
        ch=t['chunks']; flags=[c for c in ch[:-1] if END_BAD.search(c.strip())]
        print(f"{i}.{j} {'KP' if t['en'] in KP else '  '} {' / '.join(ch)}" + (f"  <- {flags}" if flags else ''))
print("## distinct words per situation")
for i,s in enumerate(D['situations']):
    print(i, len(set(w for t in s['sentences'] for w in t['words'])))
print("## word usage count (sentences)")
use=Counter(w for s in D['situations'] for t in s['sentences'] for w in t['words'])
for wid in bank:
    if use[wid]<=1: print('  ', wid, use[wid], [ (i,j) for i,s in enumerate(D['situations']) for j,t in enumerate(s['sentences']) if wid in t['words']])
print("## example sentence exists?")
allsent={t['en'] for s in D['situations'] for t in s['sentences']}
for w in D['words']:
    if w['example'] not in allsent: print('  ex not a sentence:', w['id'], w['example'])
