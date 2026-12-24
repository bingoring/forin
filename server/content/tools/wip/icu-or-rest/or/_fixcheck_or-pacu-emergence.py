"""Read-only: field diff pre-fix -> fixed, with provenance, plus acceptance checks."""
import ast, collections, json, os, re, yaml
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T = 'or-pacu-emergence'
L = lambda f: yaml.safe_load(open(f, encoding='utf-8'))
a, f, b = L(f'{T}.pre-fix.yaml'), L(f'{T}.yaml'), L(f'_reviewB2_{T}_after.yaml')
d2 = L(f'fix_{T}_data_2.yaml')


def flat(o, p=''):
    out = {}
    if isinstance(o, dict):
        for k, v in o.items():
            out.update(flat(v, f'{p}.{k}' if p else str(k)))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            out.update(flat(v, f'{p}[{i}]'))
    else:
        out[p] = o
    return out


def keyed(d):
    d = dict(d)
    d['words'] = {w['id']: w for w in d['words']}
    return flat(d)


A, F, B = keyed(a), keyed(f), keyed(b)
diff = [k for k in sorted(set(A) | set(F)) if A.get(k) != F.get(k)]
src = collections.Counter()
print('== 바뀐 필드 (경로 | 출처 | 전 -> 후)')
for k in diff:
    s = 'B2사본(A문장값·why·exKo 포함)' if F.get(k) == B.get(k) else 'A 나머지/작업세션(data_2)'
    src[s] += 1
    print(k, '|', s, '|', repr(A.get(k)), '->', repr(F.get(k)))
print('합계', len(diff), dict(src))
print('\n== B2 사본과 다른 값 가운데 사본이 원본을 바꾼 자리(덮어쓴 곳):')
for k in sorted(set(B) | set(F)):
    if B.get(k) != F.get(k) and A.get(k) != B.get(k):
        print(' ', k, repr(B.get(k)), '->', repr(F.get(k)))

S = lambda d, k: d['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]
# ---- review A tables as data (literals only; the review script is not executed)
V = {}
for n in ast.parse(open(f'_reviewA_{T}_s2.py', encoding='utf-8').read()).body:
    if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') in ('NK', 'KPKO', 'KO', 'WHY', 'WC', 'NU', 'SCENE', 'WORDS_ONLY', 'REMOVE', 'KP'):
        V[n.targets[0].id] = ast.literal_eval(n.value)
kp9 = list(V['KP'])
bad = []
for k, v in V['NK'].items():
    for name, val in zip(('en', 'ko', 'chunks', 'words', 'goal', 'why'), v[1:7]):
        if S(f, k)[name] != val:
            bad.append((k, name, S(f, k)[name]))
for k, v in {**V['KPKO'], **V['KO']}.items():
    if S(f, k)['ko'] != v:
        bad.append((k, 'ko'))
for k, v in V['WHY'].items():
    if k not in kp9 and S(f, k)['why'] != v:
        bad.append((k, 'why', S(f, k)['why']))
W = {w['id']: w for w in f['words']}
for i, v in V['WC'].items():
    for name, val in v.items():
        if W[i][name] != val:
            bad.append((i, name, W[i][name]))
for (i, kind), v in V['NU'].items():
    n = [x for x in f['situations'][i]['nuance'] if x['kind'] == kind][0]
    for name, val in v.items():
        if n[name] != val:
            bad.append((i, kind, name, n[name]))
for (i, j), v in V['SCENE'].items():
    n = [x for x in f['situations'][i]['nuance'] if x['kind'] == 'context'][0]
    for name, val in v.items():
        if n['scenes'][j][name] != val:
            bad.append((i, 'context', j, name))
for k in ('6.0', '18.3'):
    if S(f, k)['words'] != V['WORDS_ONLY'][k]:
        bad.append((k, 'words'))
print('\nA 값(요청서 전용 KP·KPCH·order 제외)과 다른 곳:', bad)

# ---- acceptance
inp = json.load(open(f'in-{T}.json'))
kps = [k if isinstance(k, str) else k['en'] for s in inp['situations'] for k in s['keyPhrases']]
n_kp, changed = 0, []
for i, (x, y) in enumerate(zip(a['situations'], f['situations'])):
    for j, (p, q) in enumerate(zip(x['sentences'], y['sentences'])):
        if p['en'] in kps:
            n_kp += 1
            if (p['en'], p['chunks']) != (q['en'], q['chunks']):
                changed.append(f'{i}.{j}')
print(f'keyPhrase {n_kp}문장, en·chunks 변경:', len(changed), changed)
print('교체 대상 9문장이 B2 사본과 다른 곳:', [k for k in kp9 if S(f, k) != S(b, k)])
kp9_en = {S(a, k)['en'] for k in kp9}
aw = {w['id']: w for w in a['words']}
touched = [w['id'] for w in f['words'] if aw[w['id']]['example'] in kp9_en and (w['example'], w['exKo']) != (aw[w['id']]['example'], aw[w['id']]['exKo'])]
print('9문장을 예문으로 쓰던 카드의 example/exKo 변경(w-arrest만 18.3 이동):', touched)
ko_of = {s['en']: s['ko'] for x in f['situations'] for s in x['sentences']}
print('예문이 문장에 없는 카드:', [w['id'] for w in f['words'] if w['example'] not in ko_of])
print('예문=문장인데 exKo != ko:', [w['id'] for w in f['words'] if w['example'] in ko_of and w['exKo'] != ko_of[w['example']]])
used = {w for x in f['situations'] for s in x['sentences'] for w in s['words']}
print('쓰임 0 단어:', [w['id'] for w in f['words'] if w['id'] not in used])
print('상황당 단어 수 최소:', min(len({w for s in x['sentences'] for w in s['words']}) for x in f['situations']))
boolish = [k for k, v in F.items() if not k.endswith('.ok') and (isinstance(v, bool) or v is None or v in ('True', 'False', 'None'))]
print('불리언·True/False/None:', boolish)
TERMS = ('마취팀', '마취 팀', '코드 카트', '크래시', 'draw up')
print('용어 잔여:', [(k, v) for k, v in F.items() if isinstance(v, str) and any(t in v for t in TERMS)])
print('en에 anesthesia가 있는데 ko에 마취 없음:', [k for k, v in F.items() if k.endswith('.en') and isinstance(v, str) and re.search(r'\banesthesia\b', v, re.I) and k[:-2] + 'ko' in F and '마취' not in F[k[:-2] + 'ko']])
pos = lambda d: sorted(collections.Counter([o['en'] for o in s['blank']['options']].index(s['blank']['answer']) + 1 for x in d['situations'] for s in x['sentences']).items())
print('빈칸 정답 칸 전/후:', pos(a), pos(f))


def npos(d):
    out = []
    for x in d['situations']:
        for n in x['nuance']:
            if n['kind'] == 'slider':
                out.append(n['answerAt'])
            elif n['kind'] == 'swap':
                out.append(n['options'].index(n['answer']))
            elif n['kind'] == 'context':
                out.append([s['ok'] for s in n['scenes']].index(False))
    return out


print('뉘앙스 정답 위치 변경 수:', sum(p != q for p, q in zip(npos(a), npos(f))))
ln = lambda s: len(re.sub(r'\s', '', s))
viol = []
for x in f['situations']:
    for s in x['sentences']:
        for d in s['distractorsKo']:
            p, q = ln(s['ko']), ln(d)
            if abs(p - q) > 3 and max(p, q) > 1.25 * min(p, q):
                viol.append((s['en'], d))
        if min(map(ln, s['distractorsKo'])) > ln(s['ko']):
            viol.append((s['en'], 'both longer'))
print('길이 규칙 위반:', len(viol), viol)
