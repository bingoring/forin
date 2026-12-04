import yaml, glob, random
T = 'or-position-injury'
base = yaml.safe_load(open(f'base-{T}.yaml', encoding='utf-8'))
data = {}
for f in sorted(glob.glob(f'add_{T}_B_*.txt')):
    cur = None
    for ln in open(f, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip():
            continue
        if ln.startswith('## '):
            cur = int(ln[3:]); data[cur] = {'S': [], 'O': None, 'L': []}; continue
        p = ln.split('|'); k = p[0]
        if k == 'S': data[cur]['S'].append(p[1:])
        elif k == 'O': data[cur]['O'] = p[1:]
        elif k == 'L': data[cur]['L'].append(p[1:])
rng = random.Random(20261204)
poss = []
while len(poss) < 105:
    b = [0, 1, 2, 3]; rng.shuffle(b); poss += b
from ovr_or_position_injury_B import DK
out = base
n = 0
NF = {}
for i, sit in enumerate(out['situations']):
    d = data[i]
    assert len(d['S']) == len(sit['sentences']), (i, len(d['S']))
    for s, v in zip(sit['sentences'], d['S']):
        assert len(v) == 11, (i, v)
        tag, icon, why, decoy, dk1, dk2, ans, w1, w2, w3, nf = [x.strip() for x in v]
        s['tag'] = tag; s['icon'] = icon; s['why'] = why; s['decoy'] = decoy
        s['distractorsKo'] = [dk1, dk2]
        NF[(i, sit['sentences'].index(s))] = int(nf)
        opts = [w1, w2, w3]; opts.insert(poss[n], ans); n += 1
        s['blank'] = {'answer': ans, 'options': [{'en': x} for x in opts]}
    assert len(d['L']) == 4, i
    sit['order'] = {'tag': '대화 흐름', 'icon': 'compass', 'ko': d['O'][0], 'why': d['O'][1],
                    'lines': [{'en': l[0], 'icon': l[1], 'ko': l[2], 'note': l[3]} for l in d['L']]}
for (si, j), (a, b, nf) in DK.items():
    cur = out['situations'][si]['sentences'][j]['distractorsKo']
    out['situations'][si]['sentences'][j]['distractorsKo'] = [a or cur[0], b or cur[1]]
    if (si, j) not in NF or nf: NF[(si, j)] = nf if nf else NF.get((si, j), 0)
from ovr_or_position_injury_B import BLW
for (si, j), ws in BLW.items():
    b = out['situations'][si]['sentences'][j]['blank']; it = iter(ws)
    b['options'] = [o if o['en'] == b['answer'] else {'en': next(it)} for o in b['options']]
from ovr_or_position_injury_B import DEC
for (si, j), dc in DEC.items(): out['situations'][si]['sentences'][j]['decoy'] = dc
import json; json.dump({f'{k[0]}.{k[1]}': v for k, v in NF.items()}, open('_nf_or-position-injury_B.json', 'w'))
yaml.safe_dump(out, open(f'{T}.B.yaml', 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)
print('built', n)
