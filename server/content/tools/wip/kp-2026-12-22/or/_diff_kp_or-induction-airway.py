"""base-or-induction-airway.yaml과 or-induction-airway.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고, 범위를 확인한다.
- keyPhrase en 변경은 정확히 5(K4~K8), keyPhrase chunks 변경은 그 5문장과 재절단 19문장뿐
- 재절단 문장은 chunks 밖에는 decoy만(맞춘 11문장), keyPhrase가 아닌 문장은 하나도 안 바뀜
- 문장 밖은 order 1(줄 1·2, 새 tagline)·5(줄 4)·8(줄 4)·9(줄 2, keyPhrase 연쇄)와 그 why만. 뉘앙스 그대로
- 단어는 예문(example·exKo) 8개만. 빈칸 정답 칸 자리는 어느 문장에서도 그대로
- in-json은 keyPhrases 5줄과 tagline 9개만, seed 파일은 그 9개와 같음"""
import io, json, os, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-22', 'or'), HERE
T = 'or-induction-airway'
Y = lambda p: yaml.safe_load(io.open(p, encoding='utf-8'))
J = lambda p: json.load(io.open(p, encoding='utf-8'))


def flat(x, p=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flat(v, f'{p}.{k}' if p else str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from flat(v, f'{p}[{i}]')
    else:
        yield p, x


def show(a, b):
    a, b = dict(flat(a)), dict(flat(b))
    for k in list(dict.fromkeys([*a, *b])):
        if a.get(k) != b.get(k):
            print(f'    {k}\n      - {a.get(k)!r}\n      + {b.get(k)!r}')


A, B = Y(os.path.join(HERE, f'base-{T}.yaml')), Y(os.path.join(HERE, f'{T}.yaml'))
JA = J(os.path.join(TOOLS, 'wip', 'icu-or-rest', 'or', f'in-{T}.json'))  # 옛 입력
JB = J(os.path.join(HERE, f'in-{T}.json'))
OLD_KPS = {k for s in JA['situations'] for k in s['keyPhrases']}
KP5 = {'5.2', '8.2', '9.2', '15.1', '19.2'}
RECUT19 = {'1.2', '2.2', '3.0', '3.1', '4.0', '7.0', '7.2', '9.1', '10.1', '11.1', '12.0', '13.0', '13.2', '14.1', '15.2', '18.0', '18.1', '18.2', '19.0'}
RECUT_DECOY = {'2.2', '3.0', '4.0', '7.0', '7.2', '9.1', '12.0', '15.2', '18.0', '18.2', '19.0'}
ORDER = {1: [0, 1], 5: [3], 8: [3], 9: [1]}
assert len(RECUT19) == 19 and not RECUT19 & KP5 and RECUT_DECOY <= RECUT19

print('--- 단어 ---')
wa, wb = {w['id']: w for w in A['words']}, {w['id']: w for w in B['words']}
assert list(wa) == list(wb)
words = {}
for i in wa:
    if wa[i] != wb[i]:
        words[i] = sorted(k for k in set(wa[i]) | set(wb[i]) if wa[i].get(k) != wb[i].get(k))
        print(' ', i)
        show(wa[i], wb[i])
print('--- 문장·order·뉘앙스 ---')
en, chunks, other, outside, kp_idx = [], [], {}, {}, set()
bpos = lambda s: [o['en'] for o in s['blank']['options']].index(s['blank']['answer'])
assert [s['title'] for s in A['situations']] == [s['title'] for s in B['situations']]
for si, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    assert len(sa['sentences']) == len(sb['sentences'])
    for i, (x, y) in enumerate(zip(sa['sentences'], sb['sentences'])):
        at = f'{si}.{i}'
        assert bpos(x) == bpos(y), at
        if x['en'] in OLD_KPS:
            kp_idx.add(at)
        if x == y:
            continue
        print(f'  {at}')
        show(x, y)
        if x['en'] != y['en']:
            en.append(at)
        if x['chunks'] != y['chunks']:
            chunks.append(at)
        other[at] = sorted(k for k in set(x) | set(y) if k not in ('en', 'chunks') and x.get(k) != y.get(k))
    for k in sorted(set(sa) | set(sb)):
        if k != 'sentences' and sa.get(k) != sb.get(k):
            outside.setdefault(si, []).append(k)
            print(f'  상황 {si} {k}')
            show(sa[k], sb[k])
assert len(kp_idx) == 63
assert set(en) == KP5 and len(en) == 5, en
assert set(chunks) == KP5 | RECUT19 and len(chunks) == 24, set(chunks) ^ (KP5 | RECUT19)
assert set(chunks) <= kp_idx
assert set(other) == KP5 | RECUT19
for at, ks in other.items():
    if at in KP5:
        assert set(ks) <= {'ko', 'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank'}, (at, ks)
    else:
        assert ks == (['decoy'] if at in RECUT_DECOY else []), (at, ks)
assert outside == {si: ['order'] for si in ORDER}, outside
for si, lis in ORDER.items():
    a, b = A['situations'][si]['order'], B['situations'][si]['order']
    assert [i for i in range(4) if a['lines'][i] != b['lines'][i]] == lis, si
    assert {k for k in set(a) | set(b) if a.get(k) != b.get(k)} == {'lines', 'why'}, si
assert len(words) == 8 and all(v == ['exKo', 'example'] for v in words.values()), words
assert {k: v for k, v in A.items() if k not in ('words', 'situations')} == {k: v for k, v in B.items() if k not in ('words', 'situations')}
print('--- in-json·seed ---')
SEED = Y(os.path.join(HERE, f'seed-{T}.yaml'))
nk = tl = 0
for si, (a, b) in enumerate(zip(JA['situations'], JB['situations'])):
    if a != b:
        print(f'  상황 {si}')
        show(a, b)
    diff = {k for k in set(a) | set(b) if a.get(k) != b.get(k)}
    assert diff <= {'keyPhrases', 'tagline'}, (si, diff)
    nk += sum(x != y for x, y in zip(a['keyPhrases'], b['keyPhrases']))
    if 'tagline' in diff:
        tl += 1
        assert [(e['old'], e['new']) for e in SEED if e['situation'] == si] == [(a['tagline'], b['tagline'])], si
assert nk == 5 and tl == 9 == len(SEED) and all(e['field'] == 'tagline' for e in SEED)
CANON = [s for s in Y(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml')) if s.get('theme') == T]  # 정본 — 읽기만
same = sum(CANON[e['situation']]['tagline'] == e['old'] for e in SEED)
print(f'==> KP en 변경 {len(en)} · KP chunks 변경 {len(chunks)}(5 + 재절단 19) · 재절단 decoy 변경 {len(RECUT_DECOY)} · 비KP 문장 변경 0 · '
      f'order 상황 {sorted(ORDER)} · 뉘앙스 변경 0 · 단어 예문 {len(words)} · in-json keyPhrases {nk}·tagline {tl} · seed old = 정본 {same}/{len(SEED)}')
