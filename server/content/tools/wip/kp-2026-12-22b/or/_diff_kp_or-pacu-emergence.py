"""base-or-pacu-emergence.yaml과 or-pacu-emergence.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고,
keyPhrase en 변경이 정확히 9자리인지, keyPhrase chunks 변경이 그 9와 재절단 11자리뿐인지 확인한다.
자리 목록은 지시문(BRIEF.md 「or-pacu-emergence」)에서 따로 옮겨 적었다(kp 스크립트의 표를 가져오지 않는다)."""
import io, json, os
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch15-b578c0/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-22b', 'or'), HERE
T = 'or-pacu-emergence'
KP9 = set('2.2 6.2 8.2 9.2 11.2 16.0 18.0 18.1 20.1'.split())
RECUT11 = set('1.2 2.1 4.2 5.0 5.1 7.1 8.1 9.0 14.2 15.2 16.2'.split())
RECUT_DECOY = {'8.1'}
SEED_FIX = {}                                             # 새 tagline·상대에 맞춰 고친 문장 → 필드
ORDER = {}                                                # 상황 → 바뀐 줄
SWAP = {18: {'words'}}
EXAMPLES = set('w-fine w-naloxone w-ready w-worsen w-medication w-settle w-oral w-need w-improve w-laryngospasm w-apply w-positive w-opioid w-bag w-fluid'.split())
assert len(KP9) == 9 and len(RECUT11) == 11 and not KP9 & RECUT11 and len(EXAMPLES) == 15


def flat(x, p=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flat(v, f'{p}.{k}' if p else str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from flat(v, f'{p}[{i}]')
        yield p + '.len', len(x)
    else:
        yield p, x


def show(a, b, p):
    a, b = dict(flat(a, p)), dict(flat(b, p))
    ks = [k for k in list(a) + [k for k in b if k not in a] if a.get(k) != b.get(k)]
    for k in ks:
        print(f'{k}\n   - {a.get(k)!r}\n   + {b.get(k)!r}')
    return ks


def load(name):
    return yaml.safe_load(io.open(os.path.join(HERE, name), encoding='utf-8'))


A, B = load(f'base-{T}.yaml'), load(f'{T}.yaml')
CANON = [s for s in yaml.safe_load(io.open(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml'), encoding='utf-8')) if s.get('theme') == T]
OLD_KPS = {k for s in CANON for k in s['keyPhrases']}
assert len(OLD_KPS) == 63 and set(A) == set(B) and A['theme'] == B['theme'] == T
assert {k for k in A if A[k] != B[k]} == {'words', 'situations'}
print('--- 단어 은행 ---')
assert [w['id'] for w in A['words']] == [w['id'] for w in B['words']]
word_changed = set()
for wa, wb in zip(A['words'], B['words']):
    if wa != wb:
        word_changed.add(wa['id'])
        assert {k for k in wa if wa[k] != wb[k]} == {'example', 'exKo'}, wa['id']
        show(wa, wb, wa['id'])
assert word_changed == EXAMPLES, word_changed ^ EXAMPLES

print('\n--- 상황 ---')
kp_idx, en_ch, chunk_ch, other, out = set(), set(), set(), {}, {}
for si, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    show(sa, sb, f'[{si}]')
    assert len(sa['sentences']) == len(sb['sentences']) and set(sa) == set(sb)
    for i, (x, y) in enumerate(zip(sa['sentences'], sb['sentences'])):
        ref = f'{si}.{i}'
        assert set(x) == set(y), ref
        if x['en'] in OLD_KPS:
            kp_idx.add(ref)
        if x['en'] != y['en']:
            en_ch.add(ref)
        if x['chunks'] != y['chunks']:
            chunk_ch.add(ref)
        o = [k for k in x if k not in ('en', 'chunks') and x[k] != y[k]]
        if o:
            other[ref] = o
        ix, iy = ([o['en'] for o in z['blank']['options']].index(z['blank']['answer']) for z in (x, y))
        assert ix == iy, ref                                                # 빈칸 정답 칸 그대로
        assert x['goal'] == y['goal'], ref
    for k in ('title', 'nuance', 'order'):
        if sa[k] != sb[k]:
            out.setdefault(k, []).append(si)
order_of = lambda r: tuple(map(int, r.split('.')))
assert len(A['situations']) == len(B['situations']) == 21 and len(kp_idx) == 63
print('\nen이 바뀐 문장:', sorted(en_ch, key=order_of))
print('chunks가 바뀐 문장:', sorted(chunk_ch, key=order_of))
print('en·chunks 밖에 바뀐 문장 필드:')
for k, v in other.items():
    print(f'   {k}: {v}')
print('문장 밖이 바뀐 상황:', out)
assert en_ch == KP9 and en_ch <= kp_idx                                     # KP en 변경은 정확히 9(KP가 아닌 문장의 en은 그대로)
assert chunk_ch == KP9 | RECUT11 and chunk_ch <= kp_idx                     # KP chunks 변경은 9 + 11뿐
assert {k for k in other if k not in KP9} == RECUT_DECOY | set(SEED_FIX), other
for k in RECUT_DECOY | set(SEED_FIX):
    assert set(other[k]) == ({'decoy'} if k in RECUT_DECOY else set()) | SEED_FIX.get(k, set()), (k, other[k])
want = {'title': [17], 'nuance': sorted(SWAP), 'order': sorted(ORDER)}
assert out == {k: v for k, v in want.items() if v}, out
for si, lis in ORDER.items():
    oa, ob = A['situations'][si]['order'], B['situations'][si]['order']
    assert [i for i in range(4) if oa['lines'][i] != ob['lines'][i]] == lis, si
for si, keys in SWAP.items():
    for na, nb in zip(A['situations'][si]['nuance'], B['situations'][si]['nuance']):
        assert {k for k in na if na[k] != nb[k]} == (keys if na['kind'] == 'swap' else set()), si

J = json.load(io.open(os.path.join(HERE, f'in-{T}.json'), encoding='utf-8'))['situations']
J0 = json.load(io.open(os.path.join(TOOLS, 'wip', 'icu-or-rest', 'or', f'in-{T}.json'), encoding='utf-8'))['situations']
SEED = [x for x in load(f'seed-{T}.yaml') if not x['field'].startswith('persona.')]
print('\n--- in-json(이름만) ---')
got = {(i, k) for i, (a, b) in enumerate(zip(J0, J)) for k in a if a[k] != b[k]}
print(sorted(got))
assert {g for g in got if g[1] != 'keyPhrases'} == {(x['situation'], x['field']) for x in SEED if x['field'] in J0[0]}
assert all(J[x['situation']][x['field']] == x['new'] for x in SEED if x['field'] in J0[0])
assert {i for i, k in got if k == 'keyPhrases'} == {int(r.split('.')[0]) for r in KP9}
assert J[17]['title'] == B['situations'][17]['title'] == '재삽관 대비'
new_kps = [k for s in J for k in s['keyPhrases']]
ens = [se['en'] for s in B['situations'] for se in s['sentences']]
assert len(new_kps) == 63 and all(ens.count(k) == 1 for k in new_kps)
print(f'==> KP en 변경 {len(en_ch)}건 · KP chunks 변경 {len(chunk_ch)}건(9 + 재절단 {len(chunk_ch - en_ch)}) · 재절단 decoy {len(RECUT_DECOY)}건 · '
      f'seed에 맞춘 문장 {len(SEED_FIX)}건 · 제목 1 · order {len(ORDER)}상황 · swap {len(SWAP)} · 단어 예문 {len(word_changed)}개 — 그 밖의 변경 없음')
