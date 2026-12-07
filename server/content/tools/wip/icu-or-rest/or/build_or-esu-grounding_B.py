import yaml, glob, collections, json
T = 'or-esu-grounding'
data = {}
for f in sorted(glob.glob(f'add_{T}_B_*.yaml')):
    for e in yaml.safe_load(open(f, encoding='utf-8')):
        assert e['sit'] not in data, e['sit']
        data[e['sit']] = e
out = yaml.safe_load(open(f'base-{T}.yaml', encoding='utf-8'))
assert len(data) == len(out['situations'])
fixes = {}
for f in sorted(glob.glob(f'fix_{T}_B_*.yaml')):
    for k, v in yaml.safe_load(open(f, encoding='utf-8')).items():
        fixes.setdefault(k, {}).update(v)
idx = 0
pos_tally = collections.Counter()
kinds = {}
for i, sit in enumerate(out['situations']):
    d = data[i]
    assert len(d['rows']) == len(sit['sentences']), (i, len(d['rows']))
    for j, (s, r) in enumerate(zip(sit['sentences'], d['rows'])):
        assert r['en'] == s['en'], (i, j)
        fx = fixes.pop(f'{i}.{j}', {})
        r = {**r, **fx}
        wr = list(r['wr'])
        assert len(wr) == 3 and len(r['dk']) == 2
        pos = r.get('pos', idx % 4)
        idx += 1
        opts = wr[:pos] + [r['ans']] + wr[pos:]
        assert len(set(opts)) == 4, (i, j, opts)
        pos_tally[pos] += 1
        s['tag'] = r['tag']; s['icon'] = r['icon']; s['why'] = r['why']; s['decoy'] = r['decoy']
        s['distractorsKo'] = list(r['dk'])
        s['blank'] = {'answer': r['ans'], 'options': [{'en': o} for o in opts]}
        kinds[f'{i}.{j}'] = [r['kd'], r.get('reason', '')]
    assert len(d['lines']) == 4, i
    o = d['order']
    sit['order'] = {'tag': '대화 흐름', 'icon': 'compass', 'ko': o['ko'], 'why': o['why'],
                    'lines': [{'en': l[0], 'icon': l[1], 'ko': l[2], 'note': l[3]} for l in d['lines']]}
assert not fixes, list(fixes)
yaml.safe_dump(out, open(f'{T}.B.yaml', 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)
json.dump(kinds, open(f'_kinds_{T}_B.json', 'w'), ensure_ascii=False)
print('built', idx, dict(pos_tally))
