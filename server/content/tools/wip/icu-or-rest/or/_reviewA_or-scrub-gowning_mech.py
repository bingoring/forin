import yaml, json, itertools, re
W='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools/wip/icu-or-rest/or'
d=yaml.safe_load(open(f'{W}/or-scrub-gowning.yaml'))
inn=json.load(open(f'{W}/in-or-scrub-gowning.json'))
print('== swap concat')
for si,s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind']=='swap':
            b=n['before']
            print(si, repr(b[0]), repr(b[2]), b[1] in n['options'], '| ko:', n['ko'])
print('== length checks (no-space chars) words')
L=lambda x: len(x.replace(' ',''))
for w in d['words']:
    for k in ['distractorsEn','distractorsKo']:
        ref=w['en'] if k=='distractorsEn' else w['ko']
        for x in w[k]:
            a,b=L(ref),L(x)
            if not (max(a,b)<=1.25*min(a,b) or abs(a-b)<=3): print('LEN',w['id'],k,ref,x)
print('== decoyChips + chips listing')
bad=set('ass anal anus bum butt cum dick cock fag gay hell piss poo poop sex shit slut tit twat whore wank fuck crap damn nig rape kill gun drug beer wine gin rum vodka lush bar pub booze weed pot meth coke crack pill dope sexy nude porn bitch bra hoe jizz pee boob kkk nazi die dead corpse coffin grave slave'.split())
for w in d['words']:
    parts=[p for wd in w['chips'] for p in wd]+list(w['decoyChips'])
    hits=[p for p in w['decoyChips'] if p.lower() in bad]
    combos=set()
    for r in (2,3):
        for c in itertools.permutations(parts,r):
            s=''.join(c).lower()
            for b in bad:
                if s==b: combos.add(s)
    # alt paths to answer
    ans=w['en'].replace(' ','').lower()
    alts=set()
    for r in range(1,5):
        for c in itertools.permutations(parts,r):
            if ''.join(c).lower()==ans and not all(p in [q for wd in w['chips'] for q in wd] for p in c): alts.add('+'.join(c))
    if hits or combos or alts: print(w['id'], w['decoyChips'], hits, sorted(combos), alts)
