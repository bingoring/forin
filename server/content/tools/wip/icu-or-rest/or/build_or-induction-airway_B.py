import yaml, glob, collections, json, re, sys
T = 'or-induction-airway'
out = yaml.safe_load(open(f'base-{T}.yaml', encoding='utf-8'))
data = {}
for f in sorted(glob.glob(f'add_{T}_B_*.yaml')):
    for e in yaml.safe_load(open(f, encoding='utf-8')):
        assert e['sit'] not in data, e['sit']
        data[e['sit']] = e
fixes = {}
for f_ in sorted(glob.glob(f'fix_{T}_B_*.yaml')):
    fixes.update(yaml.safe_load(open(f_, encoding='utf-8')))
idx = 0; pos_tally = collections.Counter(); kinds = {}
for i, sit in enumerate(out['situations']):
    d = data[i]
    assert len(d['rows']) == len(sit['sentences']) == 6, i
    for j, (s, r) in enumerate(zip(sit['sentences'], d['rows'])):
        assert len(r) == 12, (i, j, len(r))
        tag, icon, why, decoy, dk1, dk2, kd, ans, w1, w2, w3, reason = [str(x).strip() for x in r]
        for k, v in fixes.pop(f'{i}.{j}', {}).items():
            if k == 'dk': dk1, dk2 = v
            elif k == 'ans': ans = v
            elif k == 'decoy': decoy = v
            elif k == 'wr': w1, w2, w3 = v
            elif k == 'tag': tag = v
            elif k == 'icon': icon = v
            elif k == 'why': why = v
            else: raise KeyError(k)
        pos = idx % 4; idx += 1
        opts = [w1, w2, w3][:pos] + [ans] + [w1, w2, w3][pos:]
        assert len(set(opts)) == 4, (i, j, opts)
        pos_tally[pos] += 1
        s.update(tag=tag, icon=icon, why=why, decoy=decoy, distractorsKo=[dk1, dk2],
                 blank={'answer': ans, 'options': [{'en': o} for o in opts]})
        kinds[f'{i}.{j}'] = [kd, reason]
    o = d['order']; assert len(d['lines']) == 4, i
    sit['order'] = {'tag': '대화 흐름', 'icon': 'compass', 'ko': o['ko'], 'why': o['why'],
                    'lines': [{'en': l[0], 'icon': l[1], 'ko': l[2], 'note': l[3]} for l in d['lines']]}
assert not fixes, list(fixes)
assert len(data) == 21, len(data)
yaml.safe_dump(out, open(f'{T}.B.yaml', 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)
json.dump(kinds, open(f'_kinds_{T}_B.json', 'w'), ensure_ascii=False)
print('built', len(data), idx, dict(pos_tally))
