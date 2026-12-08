import yaml, re, collections, sys
d = yaml.safe_load(open('or-regional-spinal.A.yaml', encoding='utf-8'))
W = {w['id']: w for w in d['words']}
# 1 decoy rebuild
for w in d['words']:
    real = [f.lower() for word in w['chips'] for f in word]
    pool = set(real) | {x.lower() for x in w['decoyChips']}
    en = w['en'].lower().replace(' ', '')
    # segmentations using pool with at least one decoy
    dec = {x.lower() for x in w['decoyChips']} - set(real)
    from functools import lru_cache
    @lru_cache(None)
    def seg(i, used):
        if i == len(en): return used
        for p in pool:
            if en.startswith(p, i):
                if seg(i+len(p), used or p in dec): return True
        return False
    if seg(0, False): print('DECOY REBUILD', w['id'], w['en'], w['chips'], w['decoyChips'])
# 2 positions
sw = collections.Counter(); cx = collections.Counter(); sl = collections.Counter(); longest = 0; ns = 0
for s in d['situations']:
    for n in s['nuance']:
        if n['kind'] == 'swap': sw[n['options'].index(n['answer'])] += 1
        if n['kind'] == 'context': cx[[sc['ok'] for sc in n['scenes']].index(False)] += 1
        if n['kind'] == 'slider':
            sl[n['answerAt']] += 1; ns += 1
            L = [len(x) for x in n['scale']]
            if L[n['answerAt']] == max(L): longest += 1
print('swap', sorted(sw.items()), 'context', sorted(cx.items()), 'slider', sorted(sl.items()), 'answer longest', longest, '/', ns)
# 3 digits
raw = open('add_or-regional-spinal_A_nuance_1.yaml').read()+open('add_or-regional-spinal_A_nuance_2.yaml').read()+open('add_or-regional-spinal_A_nuance_3.yaml').read()
print('digits', re.findall(r'\d+', raw))
# 4 swap readings
for s in d['situations']:
    for n in s['nuance']:
        if n['kind'] == 'swap':
            print(s['title'], '|', n['before'][1] in n['options'], n['answer'] != n['before'][1])
# 8 distractors colliding with bank
kos = collections.defaultdict(list)
for w in d['words']: kos[w['ko']].append(w['id'])
print('dup ko', {k: v for k, v in kos.items() if len(v) > 1})
ens = {w['en'].lower() for w in d['words']}
for w in d['words']:
    for x in w['distractorsEn']:
        if x.lower() in ens: print('En distractor is bank word', w['id'], x)
    for x in w['distractorsKo']:
        if x in kos: print('Ko distractor equals bank ko', w['id'], x, kos[x])
# tags
print(collections.Counter(w['tag'] for w in d['words']))
