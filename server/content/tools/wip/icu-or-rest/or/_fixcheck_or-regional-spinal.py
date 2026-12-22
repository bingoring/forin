# pre-fix 와 결과를 필드 단위로 비교해 _fixcheck_or-regional-spinal.txt 에 쓰고, 끝에 점검·통계를 붙인다
import yaml, os, re, collections, sys, json
H = os.path.dirname(os.path.abspath(__file__)); T = 'or-regional-spinal'
load = lambda n: yaml.safe_load(open(os.path.join(H, n)))
a = load(f'{T}.pre-fix.yaml'); b = load(f'{T}.yaml'); B = load(f'_reviewB_{T}_after.yaml')
out = []
def walk(x, y, path, o):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in list(x) + [k for k in y if k not in x]:
            if k not in y: o.append(f'{path}.{k}: 삭제 {x[k]!r}')
            elif k not in x: o.append(f'{path}.{k}: 추가 {y[k]!r}')
            else: walk(x[k], y[k], f'{path}.{k}', o)
    elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y) and any(isinstance(i, (dict, list)) for i in x):
        for i, (p, q) in enumerate(zip(x, y)): walk(p, q, f'{path}[{i}]', o)
    elif x != y: o.append(f'{path}: {x!r} -> {y!r}')
def diff(a, b):
    o = []
    assert [w['id'] for w in a['words']] == [w['id'] for w in b['words']]
    for p, q in zip(a['words'], b['words']): walk(p, q, f'word {p["id"]}', o)
    for si, (s, t) in enumerate(zip(a['situations'], b['situations'])):
        walk(s['title'], t['title'], f'S{si}.title', o)
        for j, (x, y) in enumerate(zip(s['sentences'], t['sentences'])): walk(x, y, f'S{si}.{j}', o)
        for j, (x, y) in enumerate(zip(s['nuance'], t['nuance'])): walk(x, y, f'S{si}.nuance[{j}:{x["kind"]}]', o)
        walk(s['order'], t['order'], f'S{si}.order', o)
    return o
out.append('=== 1. pre-fix → 결과 ==='); out += diff(a, b)
out.append('=== 2. 검토 B 사본 → 결과(B와 다르게 넣은 값) ==='); out += diff(B, b)

out.append('=== 3. 점검 ===')
inp = json.load(open(os.path.join(H, f'in-{T}.json')))
kps = {k if isinstance(k, str) else k['en'] for s in inp['situations'] for k in s['keyPhrases']}
n = sum(1 for s, t in zip(a['situations'], b['situations']) for x, y in zip(s['sentences'], t['sentences'])
        if x['en'] in kps and (x['en'], x['chunks']) != (y['en'], y['chunks']))
cnt = sum(1 for s in a['situations'] for x in s['sentences'] if x['en'] in kps)
out.append(f'keyPhrase {cnt}문장 중 en·chunks 변경: {n}')
bad = []
def scan(v, path):
    if isinstance(v, dict):
        for k, x in v.items():
            if k != 'ok':
                scan(k, path + '.key'); scan(x, f'{path}.{k}')
    elif isinstance(v, list):
        for i, x in enumerate(v): scan(x, f'{path}[{i}]')
    elif v is None or isinstance(v, bool) or v in ('True', 'False', 'None'):
        bad.append(f'{path}={v!r}')
scan(b, '')
out.append(f'불리언·빈 값(ok 제외): {len(bad)} {bad[:10]}')
males = [i for i, s in enumerate(b['situations']) if any(m in s['title'] for m in ())]
male_sit = [1, 3, 6, 9, 13, 14, 19, 20]
hits = []
for i in male_sit:
    s = b['situations'][i]
    blob = yaml.safe_dump(s, allow_unicode=True, width=1000)
    hits += [f'S{i}: {l.strip()}' for l in blob.splitlines() if re.search(r'\b(she|her|hers)\b', l, re.I)]
out.append(f'남자 환자 상황 {male_sit}의 she/her: {len(hits)}'); out += hits
sl = ''.join(str(next(n for n in s['nuance'] if n['kind'] == 'slider')['answerAt']) for s in b['situations'])
sw = cx = ''
for s in b['situations']:
    n = next(n for n in s['nuance'] if n['kind'] == 'swap'); sw += str(n['options'].index(n['answer']))
    c = next(n for n in s['nuance'] if n['kind'] == 'context'); cx += str([x['ok'] for x in c['scenes']].index(False))
out.append(f'정답 칸 slider {sl} {dict(collections.Counter(sl))}')
out.append(f'정답 칸 swap {sw} {dict(collections.Counter(sw))}')
out.append(f'어색한 장면 칸 context {cx} {dict(collections.Counter(cx))}')
assert sl == '001002201201102121221' and sw == '220121010120012002112' and cx == '010110122012021220102'
pos = collections.Counter(); dec = collections.Counter(); bw = collections.Counter()
for s in b['situations']:
    for x in s['sentences']:
        o = [v['en'] for v in x['blank']['options']]; pos[o.index(x['blank']['answer'])] += 1
        dec[x['decoy'].lower()] += 1; bw.update(v.lower() for v in o if v != x['blank']['answer'])
p = [pos[i] for i in range(4)]; out.append(f'빈칸 정답 칸 {p}'); assert p == [26, 27, 27, 26]
out.append(f'빈칸 오답 최다 {bw.most_common(3)[0][1]} · decoy 최다 {dec.most_common(1)[0][1]}')
open(os.path.join(H, f'_fixcheck_{T}.txt'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out[out.index('=== 3. 점검 ==='):]))
