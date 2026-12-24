#!/usr/bin/env python3
"""Apply review A/B fixes to or-anaphylaxis. Reads *.pre-fix.yaml + data files, so reruns give the same result."""
import copy, os, yaml

os.chdir(os.path.dirname(os.path.abspath(__file__)))
T = 'or-anaphylaxis'


def load(f):
    with open(f, encoding='utf-8') as fh:
        return yaml.safe_load(fh)


def save(d, f, width):
    with open(f, 'w', encoding='utf-8') as fh:
        fh.write(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=width))


doc = load(f'{T}.pre-fix.yaml')
chg = load(f'changes-{T}.pre-fix.yaml')
d1 = load(f'fix_{T}_data_1.yaml')
d2 = load(f'fix_{T}_data_2.yaml')
sits = doc['situations']


def sent(key):
    i, j = map(int, key.split('.'))
    return sits[i]['sentences'][j]


# review B copy
for k, v in d1['sentences'].items():
    sent(k).update(copy.deepcopy(v))
for i, v in d1['order'].items():
    sits[i]['order'] = v
doc['words'] = [w for w in doc['words'] if w['id'] not in d1['word_remove']]
words = {w['id']: w for w in doc['words']}
for i, v in d1['words'].items():
    words[i].update(v)

# review A
for i, v in d2['words'].items():
    words[i].update(v)
for k, v in d2['sentence_why'].items():
    sent(k)['why'] = v
for k, v in d2['word_tags_add'].items():
    for w in v:
        assert w not in sent(k)['words'], (k, w)
        sent(k)['words'].append(w)
for n in d2['nuance']:
    hit = [x for x in sits[n['situation']]['nuance'] if x['kind'] == n['kind']]
    assert len(hit) == 1, n
    for f, v in n['set'].items():
        assert f in hit[0], (n['situation'], f)
        hit[0][f] = v
# resolve every scene by its old `who` before renaming any of them
found = []
for c in d2['context']:
    ctx = [x for x in sits[c['situation']]['nuance'] if x['kind'] == 'context']
    assert len(ctx) == 1, c
    sc = [s for s in ctx[0]['scenes'] if s['who'] == c['who']]
    assert len(sc) == 1, c
    found.append((sc[0], c['set']))
for scene, v in found:
    assert set(v) <= set(scene), v
    scene.update(v)


# changes: one entry per (kind, situation, index or id)
def key(e):
    return (e['kind'], e.get('situation'), e.get('index'), e.get('id'))


out = []
index = {}
for e in chg['changes'] + d1['changes'] + d2['changes']:
    k = key(e)
    if k not in index:
        index[k] = copy.deepcopy(e)
        out.append(index[k])
        continue
    old = index[k]
    for f in e.get('fields', []):
        if f not in old['fields']:
            old['fields'].append(f)
    if e['why'] not in old['why']:
        old['why'] = f"{old['why']} / {e['why']}"
chg['changes'] = out

save(doc, f'{T}.yaml', 100)
save(chg, f'changes-{T}.yaml', 80)
print('changes', len(out))
