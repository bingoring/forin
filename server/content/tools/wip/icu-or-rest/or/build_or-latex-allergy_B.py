import yaml, glob, collections, json
T = 'or-latex-allergy'
base = yaml.safe_load(open(f'base-{T}.yaml', encoding='utf-8'))
data = {}
for f in sorted(glob.glob(f'add_{T}_B_*.yaml')):
    for e in yaml.safe_load(open(f, encoding='utf-8')):
        assert e['sit'] not in data, e['sit']
        data[e['sit']] = e
out = yaml.safe_load(open(f'base-{T}.yaml', encoding='utf-8'))
fixes = {}
for f in sorted(glob.glob(f'fix_{T}_B_*.yaml')):
    fixes.update(yaml.safe_load(open(f, encoding='utf-8')))
idx = 0
kinds = {}
pos_tally = collections.Counter()
for i, sit in enumerate(out['situations']):
    d = data[i]
    assert len(d['rows']) == len(sit['sentences']) == 6, (i, len(d['rows']))
    for j, (s, r) in enumerate(zip(sit['sentences'], d['rows'])):
        assert len(r) == 12, (i, j, len(r))
        tag, icon, why, decoy, dk1, dk2, kd, ans, w1, w2, w3, reason = [x.strip() for x in r]
        fx = fixes.pop(f'{i}.{j}', {})
        for k, v in fx.items():
            if k == 'dk': dk1, dk2 = v
            elif k == 'kd': kd = v
            elif k == 'ans': ans = v
            elif k == 'decoy': decoy = v
            elif k == 'wr': w1, w2, w3 = v
            elif k == 'tag': tag = v
            elif k == 'icon': icon = v
            elif k == 'why': why = v
            elif k == 'reason': reason = v
            else: raise KeyError(k)
        pos = idx % 4
        idx += 1
        wr = [w1, w2, w3]
        opts = wr[:pos] + [ans] + wr[pos:]
        assert len(set(opts)) == 4, (i, j, opts)
        pos_tally[pos] += 1
        s['tag'] = tag; s['icon'] = icon; s['why'] = why; s['decoy'] = decoy
        s['distractorsKo'] = [dk1, dk2]
        s['blank'] = {'answer': ans, 'options': [{'en': o} for o in opts]}
        kinds[f'{i}.{j}'] = [kd, reason]
    o = d['order']
    assert len(d['lines']) == 4, i
    sit['order'] = {'tag': '대화 흐름', 'icon': 'compass', 'ko': o['ko'], 'why': o['why'],
                    'lines': [{'en': l[0], 'icon': l[1], 'ko': l[2], 'note': l[3]} for l in d['lines']]}
assert not fixes, list(fixes)
yaml.safe_dump(out, open(f'{T}.B.yaml', 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)
json.dump(kinds, open(f'_kinds_{T}_B.json', 'w'), ensure_ascii=False)
print('built sits', len(data), 'sentences', idx, 'pos', dict(pos_tally))
