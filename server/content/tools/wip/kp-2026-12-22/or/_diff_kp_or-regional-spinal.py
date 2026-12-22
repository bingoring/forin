"""base-or-regional-spinal.yaml과 or-regional-spinal.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고,
keyPhrase en 변경이 정확히 18자리인지, keyPhrase chunks 변경이 그 18과 재절단 8자리뿐인지 확인한다.
자리 목록은 지시문에서 따로 옮겨 적었다(kp 스크립트의 표를 가져오지 않는다)."""
import io, json, os
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-22', 'or'), HERE
T = 'or-regional-spinal'
KP18 = set('0.0 1.0 1.2 2.2 3.0 4.1 7.1 12.2 14.1 14.2 15.2 16.2 17.1 17.2 19.1 19.2 20.1 20.2'.split())
RECUT8 = set('5.1 6.1 8.1 9.1 10.1 13.1 14.0 15.1'.split())
RECUT_DECOY = set('5.1 8.1 10.1 13.1 14.0 15.1'.split())
BLANK = set('15.1 20.0'.split())                          # 옛 tagline에 기댄 빈칸 오답
ORDER = {0: [1], 1: [0, 1], 2: [0], 7: [1], 9: [2], 12: [], 14: [1], 17: [1]}   # 상황 → 바뀐 줄(12는 ko의 제목만)
SWAP = {7: {'words'}, 20: {'options', 'before', 'notes'}}
assert len(KP18) == 18 and len(RECUT8) == 8 and not KP18 & RECUT8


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


A = yaml.safe_load(io.open(os.path.join(HERE, f'base-{T}.yaml'), encoding='utf-8'))
B = yaml.safe_load(io.open(os.path.join(HERE, f'{T}.yaml'), encoding='utf-8'))
CANON = [s for s in yaml.safe_load(io.open(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml'), encoding='utf-8')) if s.get('theme') == T]
OLD_KPS = {k for s in CANON for k in s['keyPhrases']}
assert len(OLD_KPS) == 63 and set(A) == set(B) and A['theme'] == B['theme'] == T
print('--- 단어 은행 ---')
assert [w['id'] for w in A['words']] == [w['id'] for w in B['words']]
word_changed = set()
for wa, wb in zip(A['words'], B['words']):
    if wa != wb:
        word_changed.add(wa['id'])
        assert {k for k in wa if wa[k] != wb[k]} in ({'example', 'exKo'}, {'example'}), wa['id']  # exKo만 같은 것은 1.2(ko 그대로)
        show(wa, wb, wa['id'])
olds = {A['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]['en'] for k in KP18}
assert word_changed == {w['id'] for w in A['words'] if w['example'] in olds}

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
assert len(A['situations']) == len(B['situations']) == 21 and len(kp_idx) == 63
print('\nen이 바뀐 문장:', sorted(en_ch, key=lambda r: tuple(map(int, r.split('.')))))
print('chunks가 바뀐 문장:', sorted(chunk_ch, key=lambda r: tuple(map(int, r.split('.')))))
print('en·chunks 밖에 바뀐 문장 필드:')
for k, v in other.items():
    print(f'   {k}: {v}')
print('문장 밖이 바뀐 상황:', out)
assert en_ch == KP18 and en_ch <= kp_idx                                    # KP en 변경은 정확히 18(KP가 아닌 문장의 en은 그대로)
assert chunk_ch == KP18 | RECUT8 and chunk_ch <= kp_idx                     # KP chunks 변경은 18 + 8뿐
assert {k for k in other if k not in KP18} == RECUT_DECOY | BLANK
for k in RECUT_DECOY | BLANK:
    assert set(other[k]) == ({'decoy'} if k in RECUT_DECOY else set()) | ({'blank'} if k in BLANK else set()), (k, other[k])
    si, i = map(int, k.split('.'))
    assert A['situations'][si]['sentences'][i]['blank']['answer'] == B['situations'][si]['sentences'][i]['blank']['answer'], k
assert out == {'title': [12], 'nuance': sorted(SWAP), 'order': sorted(ORDER)}, out
for si, lis in ORDER.items():
    oa, ob = A['situations'][si]['order'], B['situations'][si]['order']
    assert [i for i in range(4) if oa['lines'][i] != ob['lines'][i]] == lis, si
for si, keys in SWAP.items():
    for na, nb in zip(A['situations'][si]['nuance'], B['situations'][si]['nuance']):
        assert {k for k in na if na[k] != nb[k]} == (keys if na['kind'] == 'swap' else set()), si
new_kps = [k for s in json.load(io.open(os.path.join(HERE, f'in-{T}.json'), encoding='utf-8'))['situations'] for k in s['keyPhrases']]
ens = [se['en'] for s in B['situations'] for se in s['sentences']]
assert len(new_kps) == 63 and all(ens.count(k) == 1 for k in new_kps)
print(f'==> KP en 변경 {len(en_ch)}건 · KP chunks 변경 {len(chunk_ch)}건(18 + 재절단 {len(chunk_ch - en_ch)}) · 재절단 decoy {len(RECUT_DECOY)}건 · tagline에 맞춘 빈칸 오답 {len(BLANK)}건 · '
      f'제목 1 · order {len(ORDER)}상황(줄 {sum(map(len, ORDER.values()))}개) · swap 2 · 단어 예문 {len(word_changed)}개 — 그 밖의 변경 없음')
