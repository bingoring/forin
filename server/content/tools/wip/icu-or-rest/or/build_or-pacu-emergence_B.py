import glob, os, random, yaml
H = os.path.dirname(os.path.abspath(__file__))
T = 'or-pacu-emergence'
base = yaml.safe_load(open(f'{H}/base-{T}.yaml', encoding='utf-8'))
add = {}
for p in sorted(glob.glob(f'{H}/add_{T}_B_v46_*.yaml')):
    for s in yaml.safe_load(open(p, encoding='utf-8')):
        add[s['title']] = s
assert set(add) == {s['title'] for s in base['situations']}
n = sum(len(s['sentences']) for s in base['situations'])
slots = [i % 4 for i in range(n)]
random.Random(15).shuffle(slots)
k = 0
for sit in base['situations']:
    a = add[sit['title']]
    assert len(a['s']) == len(sit['sentences']), sit['title']
    for sent, row in zip(sit['sentences'], a['s']):
        tag, icon, why, decoy, d1, _f1, d2, _f2, ans, wrong = row
        opts = list(wrong)
        opts.insert(slots[k], ans)
        # alternate which distractor comes first so form does not correlate with position
        ds = [d1, d2] if k % 2 == 0 else [d2, d1]
        sent.update(tag=tag, icon=icon, why=why, decoy=decoy, distractorsKo=ds,
                    blank={'answer': ans, 'options': [{'en': o} for o in opts]})
        k += 1
    o = a['order']
    sit['order'] = {'ko': o['ko'], 'why': o['why'],
                    'lines': [{'en': e, 'icon': i, 'ko': ko, 'note': nt} for e, i, ko, nt in o['lines']]}
with open(f'{H}/{T}.B.yaml', 'w', encoding='utf-8') as f:
    yaml.safe_dump(base, f, allow_unicode=True, sort_keys=False, width=1000)
