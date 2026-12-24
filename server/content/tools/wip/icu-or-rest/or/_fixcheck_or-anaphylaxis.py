"""Read-only: field diff pre-fix -> fixed, with provenance, plus acceptance checks."""
import ast, collections, os, re, yaml
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T = 'or-anaphylaxis'
L = lambda f: yaml.safe_load(open(f, encoding='utf-8'))
a, f, b = L(f'{T}.pre-fix.yaml'), L(f'{T}.yaml'), L(f'_reviewB_{T}_after.yaml')
seed = L(f'fix_{T}_data_2.yaml')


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
    s = 'B사본(A문장값 포함)' if F.get(k) == B.get(k) else 'A(data_2)'
    src[s] += 1
    print(k, '|', s, '|', repr(A.get(k)), '->', repr(F.get(k)))
print('합계', len(diff), dict(src))
overridden = [k for k in set(B) | set(F) if B.get(k) != F.get(k) and A.get(k) != B.get(k)]
print('B 사본 값을 A가 덮은 필드:', sorted(overridden))

# ---- review A values vs result
V = {n.targets[0].id: ast.literal_eval(n.value) for n in ast.parse(open(f'_reviewA_{T}_vals.py').read()).body if isinstance(n, ast.Assign)}
S = lambda k: f['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]
bad = []
for k, v in V['SENT'].items():
    if k == '17.3':
        continue
    for name, val in zip(('en', 'chunks', 'words', 'ko', 'why'), v[1:6]):
        if S(k)[name] != val:
            bad.append((k, name))
for k, v in {**V['KO'], **V['KPKO']}.items():
    if S(k)['ko'] != v:
        bad.append((k, 'ko'))
for k, v in V['WHY'].items():
    if v[1] == 'fix' and S(k)['why'] != v[2]:
        bad.append((k, 'why'))
for i, (sev, ko, why, lines) in V['ORDER'].items():
    o = f['situations'][i]['order']
    if (o['ko'], o['why']) != (ko, why):
        bad.append((i, 'order ko/why'))
    for n, (en, lko, note) in enumerate(lines):
        l = o['lines'][n]
        for name, val in (('en', en), ('ko', lko), ('note', note)):
            if l.get(name) != val:
                bad.append((i, n + 1, 'order', name, l.get(name)))
print('A 값과 다른 곳(17.3 제외, order 4/14/15/17 완결값 대조):', bad)

# ---- acceptance
swap = '1.1 5.0 6.1 8.1 9.1 9.2 12.1 13.2 15.0 15.1 16.0 16.1 16.2 17.2 18.2 19.0 19.1 19.2 20.1'.split()
inp = __import__('json').load(open(f'in-{T}.json'))
kps = [k if isinstance(k, str) else k['en'] for s in inp['situations'] for k in s['keyPhrases']]
kp_changed = []
n_kp = 0
for i, (x, y) in enumerate(zip(a['situations'], f['situations'])):
    for j, (p, q) in enumerate(zip(x['sentences'], y['sentences'])):
        if p['en'] in kps:
            n_kp += 1
            if (p['en'], p['chunks']) != (q['en'], q['chunks']):
                kp_changed.append(f'{i}.{j}')
print(f'keyPhrase {n_kp}문장, en·chunks 변경:', len(kp_changed), kp_changed)
print('교체 대상 19문장이 B 사본과 다른 곳:', [k for k in swap if S(k) != b['situations'][int(k.split(".")[0])]['sentences'][int(k.split(".")[1])]])
swap_en = {S(k)['en'] for k in swap}
aw = {w['id']: w for w in a['words']}
print('19문장을 예문으로 쓰는 카드의 example/exKo 변경:', [w['id'] for w in f['words'] if aw[w['id']]['example'] in swap_en and (w['example'], w['exKo']) != (aw[w['id']]['example'], aw[w['id']]['exKo'])])
ko_of = {s['en']: s['ko'] for x in f['situations'] for s in x['sentences']}
old_en = {s['en'] for x in a['situations'] for s in x['sentences']} - set(ko_of)
print('사라진 옛 en을 예문으로 둔 카드:', [w['id'] for w in f['words'] if w['example'] in old_en])
print('예문=문장인데 exKo != ko:', [w['id'] for w in f['words'] if w['example'] in ko_of and w['exKo'] != ko_of[w['example']]])
used = {w for x in f['situations'] for s in x['sentences'] for w in s['words']}
print('쓰임 0 단어:', [w['id'] for w in f['words'] if w['id'] not in used])
print('goal 변경:', [(i, j) for i, (x, y) in enumerate(zip(a['situations'], f['situations'])) for j, (p, q) in enumerate(zip(x['sentences'], y['sentences'])) if p['goal'] != q['goal']])
boolish = [k for k, v in F.items() if not k.endswith('.ok') and (isinstance(v, bool) or v is None or v in ('True', 'False', 'None'))]
print('불리언·True/False/None:', boolish)
raw = open(f'{T}.yaml', encoding='utf-8').read()
print('용어 잔여:', {t: raw.count(t) for t in ('마취팀', '코드 카트', '크래시', '마취(과)')})
print('en에 anesthesia가 있는데 ko에 마취과 없음:', [k for k, v in F.items() if k.endswith('.en') and isinstance(v, str) and re.search(r'\banesthesia\b', v, re.I) and k[:-2] + 'ko' in F and '마취과' not in F[k[:-2] + 'ko']])
pos = lambda d: collections.Counter([o['en'] for o in s['blank']['options']].index(s['blank']['answer']) + 1 for x in d['situations'] for s in x['sentences'])
print('빈칸 정답 칸 분포 전/후:', sorted(pos(a).items()), sorted(pos(f).items()))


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

# ---- literal values fixed by the work instruction
x = S('17.3')
lit = dict(en='Start chest compressions if systolic is under 50, even with a pulse.',
    chunks=['Start', 'chest compressions', 'if systolic is under 50', ', even with a pulse', '.'],
    words=['w-chest', 'w-compression', 'w-pulse'], ko='수축기 혈압이 50 아래면, 맥박이 있어도 흉부 압박을 시작하세요.', goal=1,
    why='맥박이 없을 때만이 아니라, 맥박이 있어도 수축기 혈압이 50 아래면 바로 압박을 시작해요. 마취과가 부르면 바로 움직여요.')
w = {w['id']: w for w in f['words']}
checks = {
    '17.3': all(x[k] == v for k, v in lit.items()),
    'w-chest': (w['w-chest']['example'], w['w-chest']['exKo']) == (lit['en'], lit['ko']),
    'order15-1': (f['situations'][15]['order']['lines'][0]['en'], f['situations'][15]['order']['lines'][0]['ko']) == (
        "Anesthesia says it's anaphylactic shock — please call for help right now.", '마취과가 아나필락시스 쇼크래요. 지금 도움을 불러 주세요.'),
    'order14-4': 'any of those three' in f['situations'][14]['order']['lines'][3]['en'],
    'w-disappear': 'w-disappear' not in w and any(c['kind'] == 'word-remove' and c.get('id') == 'w-disappear' for c in L(f'changes-{T}.yaml')['changes']),
}
print('지시문 고정값:', checks)

# ---- every non-B diff must equal a value in data_2
expect = {}
for i, v in seed['words'].items():
    expect.update(flat(v, f'words.{i}'))
for k, v in seed['sentence_why'].items():
    i, j = k.split('.'); expect[f'situations[{i}].sentences[{j}].why'] = v
for n in seed['nuance']:
    i = n['situation']
    at = [m for m, z in enumerate(f['situations'][i]['nuance']) if z['kind'] == n['kind']][0]
    expect.update(flat(n['set'], f'situations[{i}].nuance[{at}]'))
for c in seed['context']:
    i = c['situation']
    at = [m for m, z in enumerate(a['situations'][i]['nuance']) if z['kind'] == 'context'][0]
    sc = [m for m, z in enumerate(a['situations'][i]['nuance'][at]['scenes']) if z['who'] == c['who']][0]
    expect.update(flat(c['set'], f'situations[{i}].nuance[{at}].scenes[{sc}]'))
for k, v in seed['word_tags_add'].items():
    i, j = map(int, k.split('.'))
    for t in v:
        at = f['situations'][i]['sentences'][j]['words'].index(t)
        expect[f'situations[{i}].sentences[{j}].words[{at}]'] = t
unknown = [k for k in diff if F.get(k) != B.get(k) and F.get(k) != expect.get(k)]
print('출처 없는 diff:', len(unknown), unknown)

# ---- item counts
C = collections.Counter()
for x0, y in zip(a['situations'], f['situations']):
    for p0, q in zip(x0['sentences'], y['sentences']):
        for n in (0, 1):
            C[f'distractorsKo[{n}]'] += p0['distractorsKo'][n] != q['distractorsKo'][n]
        for k in ('blank', 'decoy', 'icon', 'tag', 'en', 'ko', 'why'):
            C[k] += p0[k] != q[k]
    C['order'] += x0['order'] != y['order']
print('바뀐 문장·order 수:', dict(C))
print('A 항목 데이터:', {'word': len(V['WORD']), 'slider·swap': len(V['NU']) + 2, 'en(17.3 포함)': len(V['SENT']), 'ko만': len(V['KO']),
    'KP ko': len(V['KPKO']), 'why 수정 단계': sum(v[1] == 'fix' for v in V['WHY'].values()), 'why 다음 단계': [k for k, v in V['WHY'].items() if v[1] != 'fix']})
print('distractorsKo가 B 사본과 다른 문장:', sum(p0['distractorsKo'] != q['distractorsKo'] for x0, y in zip(f['situations'], b['situations']) for p0, q in zip(x0['sentences'], y['sentences'])))
