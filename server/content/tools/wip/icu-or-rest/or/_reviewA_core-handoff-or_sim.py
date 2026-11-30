import yaml, itertools, copy
d = yaml.safe_load(open('core-handoff-or.yaml'))
d = copy.deepcopy(d)
S = d['situations']
# S1..S5 words
S[0]['sentences'][4]['words'] = ['w-confirm', 'w-chart']
S[6]['sentences'][3]['words'] = ['w-before']
S[6]['sentences'][4]['words'] = ['w-note', 'w-plan', 'w-record', 'w-match']
S[15]['sentences'][4]['words'] = ['w-confirm', 'w-critical', 'w-drip', 'w-rest']
S[16]['sentences'][3]['words'] = ['w-titrate', 'w-pressor', 'w-order']
d['words'] = [w for w in d['words'] if w['id'] != 'w-skip']
ids = {w['id'] for w in d['words']}
used = set()
for si, s in enumerate(S):
    sw = set(t for x in s['sentences'] for t in x['words'])
    used |= sw
    bad = [t for t in sw if t not in ids]
    nu = set(t for n in s['nuance'] for t in n['words'])
    v15 = nu - sw
    print(si, 'distinct', len(sw), 'missing-id', bad, 'V15', sorted(v15))
print('orphans', sorted(ids - used))
# offensive scan of chip combos
bad_words = {'pot','prat','bar','fat','keg','ape','hung','ass','arse','tit','cum','fag','gay','sex','pee','poo','poop','piss','shit','fuck','damn','hell','dick','cock','slut','whore','nazi','kill','die','dead','gun','beer','wine','rum','gin','booze','drunk','weed','dope','crack','meth','coke','high','nig','jap','chink','spic','kike','homo','lush','bitch','bastard','crap','rape','porn','nude','tits','boob','butt','anal','penis','vag','turd','sin','devil','hang','gut','bum','sod','twat','prick','fart','pussy','crack','smack','junk','pills','stab','shoot','bomb','idiot','moron','retard','fool','dumb','loser'}
for w in yaml.safe_load(open('core-handoff-or.yaml'))['words']:
    pieces = [c for wd in w['chips'] for c in wd] + list(w.get('decoyChips', []))
    if len(w['chips']) == 1 and len(w['chips'][0]) == 1:
        shown = False
    else:
        shown = True
    hits = set()
    for r in (1, 2, 3):
        for combo in itertools.permutations(pieces, r):
            s = ''.join(combo).lower().replace('-', '')
            if s in bad_words:
                hits.add(s)
    if hits:
        print(w['id'], 'shown' if shown else 'NOT-shown(single chip)', sorted(hits), pieces)
