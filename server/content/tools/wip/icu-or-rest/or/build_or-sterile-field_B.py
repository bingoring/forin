import yaml, glob, collections, json
T = 'or-sterile-field'
base = yaml.safe_load(open(f'base-{T}.yaml', encoding='utf-8'))
data = {}
for f in sorted(glob.glob(f'add_{T}_B_*.yaml')):
    for e in yaml.safe_load(open(f, encoding='utf-8')):
        assert e['sit'] not in data, e['sit']
        data[e['sit']] = e
fixes = {}
for f in sorted(glob.glob(f'fix_{T}_B_*.yaml')):
    fixes.update(yaml.safe_load(open(f, encoding='utf-8')))
out = yaml.safe_load(open(f'base-{T}.yaml', encoding='utf-8'))
idx = 0
kinds = {}
pos_tally = collections.Counter()
for i, sit in enumerate(out['situations']):
    if i not in data:
        continue
    d = data[i]
    assert len(d['rows']) == len(sit['sentences']), (i, len(d['rows']))
    for j, (s, r) in enumerate(zip(sit['sentences'], d['rows'])):
        assert len(r) == 13, (i, j, len(r))
        en, tag, icon, why, decoy, dk1, dk2, kd, ans, w1, w2, w3, reason = [x.strip() for x in r]
        assert en == s['en'], (i, j, en, s['en'])
        assert len(kd) == 2 and set(kd) <= set('spf'), (i, j, kd)
        fx = fixes.pop(f'{i}.{j}', {})
        if 'dk' in fx: dk1, dk2 = fx['dk']
        if 'kd' in fx: kd = fx['kd']; reason = fx.get('reason', '')
        if 'ans' in fx: ans = fx['ans']
        if 'decoy' in fx: decoy = fx['decoy']
        wr = list(fx.get('wr', [w1, w2, w3]))
        pos = idx % 4
        idx += 1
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
# 아직 안 쓴 상황은 뺀다(중간 점검용). 전부 쓰면 그대로 전체.
out['situations'] = [s for i, s in enumerate(out['situations']) if i in data]
yaml.safe_dump(out, open(f'{T}.B.yaml', 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)
json.dump(kinds, open(f'_kinds_{T}_B.json', 'w'), ensure_ascii=False)
print('built sits', len(data), 'sentences', idx, 'pos', dict(pos_tally))
