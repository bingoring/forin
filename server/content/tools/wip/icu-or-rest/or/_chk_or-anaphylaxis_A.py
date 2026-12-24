import yaml, collections, re, itertools
d = yaml.safe_load(open('or-anaphylaxis.A.yaml'))
kp = {k for s in yaml.safe_load(open('in-or-anaphylaxis.json'))['situations'] for k in s['keyPhrases']}
sw, cx, sl = collections.Counter(), collections.Counter(), collections.Counter()
longest = 0
norm = lambda t: re.sub(r'[^a-z0-9 ]', '', t.lower())
for i, s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind'] == 'swap':
            sw[n['options'].index(n['answer'])] += 1
            b = n['before']
            for o in [b[1]] + n['options']:
                pass
            print(i, ' / '.join(('*' if o == n['answer'] else '') + b[0] + o + b[2] for o in n['options']), '| orig=', b[1])
        elif n['kind'] == 'context':
            cx[[x['ok'] for x in n['scenes']].index(False)] += 1
        else:
            sl[n['answerAt']] += 1
            longest += len(n['scale'][n['answerAt']]) == max(map(len, n['scale']))
        blob = yaml.safe_dump(n, allow_unicode=True, width=1000)
        for k in kp:
            if norm(k) in norm(blob): print('KEYPHRASE in nuance', i, k)
        txt = ' '.join(str(v) for key, v in n.items() if key not in ('words', 'answerAt'))
        if re.search(r'(?<![A-Za-z])\d', txt): print('digit', i, n['kind'], re.findall(r'.{0,10}(?<![A-Za-z])\d.{0,10}', txt))
odd=collections.Counter((x['who']) for s in d['situations'] for n in s['nuance'] if n['kind']=='context' for x in n['scenes'] if not x['ok'])
print(odd)
print('swap', sorted(sw.items()), 'context', sorted(cx.items()), 'slider', sorted(sl.items()), 'longest', longest)
for w in d['words']:
    real = [f for p in w['chips'] for f in p]
    if len(w['chips']) == 1 and len(real) > 1:
        pool = real + w['decoyChips']
        for r in range(1, len(pool) + 1):
            for c in itertools.permutations(range(len(pool)), r):
                t = [pool[x] for x in c]
                if ''.join(t) == w['en'] and t != real: print('alt', w['en'], t)
for w in d['words']:
    if w['ko'] in w['distractorsKo']: print('ko dup', w['id'])
