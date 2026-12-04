import yaml, json, re, itertools
from collections import Counter
D=yaml.safe_load(open('or-latex-allergy.yaml'))
IN=json.load(open('in-or-latex-allergy.json'))
KP=set(k for s in IN['situations'] for k in s['keyPhrases'])
print("## swap concat")
for i,s in enumerate(D['situations']):
    for n in s['nuance']:
        if n['kind']=='swap':
            b=n['before']
            ok = b[1] in n['options']
            print(i, repr(b[0]), repr(b[2]), 'b1_in_opts' if ok else 'B1 NOT IN OPTS', 'ans_idx', n['options'].index(n['answer']))
print("## context word in scenes")
pos=Counter()
for i,s in enumerate(D['situations']):
    for n in s['nuance']:
        if n['kind']=='context':
            w=n['word'].lower()
            hits=[w in sc['en'].lower() for sc in n['scenes']]
            bad=[k for k,sc in enumerate(n['scenes']) if not sc['ok']][0]; pos[bad]+=1
            print(i, n['word'], hits, 'bad@',bad, 'fix has word:', w in n['scenes'][bad]['fix'].lower(), 'whos', [sc['who'] for sc in n['scenes']])
print('ctx bad pos', pos)
print("## slider")
ap=Counter(); 
for i,s in enumerate(D['situations']):
    for n in s['nuance']:
        if n['kind']=='slider':
            L=[len(x) for x in n['scale']]; a=n['answerAt']; ap[a]+=1
            rank='longest' if L[a]==max(L) and L.count(max(L))==1 else ('shortest' if L[a]==min(L) and L.count(min(L))==1 else 'mid/tie')
            print(i, 'ans',a, L, rank)
print('slider pos', ap)
print("## chunks suspicious")
END_BAD=re.compile(r"\b(the|a|an|of|and|or|to|with|for|in|on|at|by|from|your|her|my|this|that|is|are|be|we|I|you|she|can|could|will|would|as|if|while|before|after)$", re.I)
for i,s in enumerate(D['situations']):
    for j,t in enumerate(s['sentences']):
        ch=t['chunks']; flags=[]
        for c in ch[:-1]:
            if END_BAD.search(c.strip()): flags.append(c)
        if flags:
            print(f"{i}.{j} {'KP' if t['en'] in KP else '  '} {' / '.join(ch)}  <- {flags}")
