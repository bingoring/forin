"""base-or-positioning.yaml과 or-positioning.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고,
keyPhrase en 변경이 정확히 6건(K1~K6)인지, keyPhrase chunks 변경이 그 6문장과 재절단 14문장뿐인지 확인한다.
keyPhrase가 아닌 문장은 하나도 바뀌지 않는다. 단어 은행은 id로 묶어 비교한다
(w-brace·w-anesthesia만 빠지고, 바뀐 문장을 예문으로 쓰던 단어만 예문이 바뀜).
문장 밖(nuance·order)은 order 2(줄 2)·9(줄 3)·20(줄 3) — BRIEF 연쇄 — 와 10(줄 1, 새 tagline을 되풀이하던 말)만 바뀐다.
빈칸 정답 칸 자리는 어느 문장에서도 그대로."""
import io, json, os, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-07', 'or'), HERE
T = 'or-positioning'


def flat(x, p=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flat(v, f'{p}.{k}' if p else str(k))
    elif isinstance(x, list):
        if not x:
            yield p, []
        for i, v in enumerate(x):
            yield from flat(v, f'{p}[{i}]')
    else:
        yield p, x


A = yaml.safe_load(io.open(os.path.join(HERE, f'base-{T}.yaml'), encoding='utf-8'))
B = yaml.safe_load(io.open(os.path.join(HERE, f'{T}.yaml'), encoding='utf-8'))
CANON = [s for s in yaml.safe_load(io.open(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml'), encoding='utf-8'))
         if s.get('theme') == T]  # 정본 — 옛 keyPhrases(읽기만)
OLD_KPS = {k for s in CANON for k in s['keyPhrases']}
assert len(OLD_KPS) == 63
print('=====', T)

KP6 = {'2.1', '9.2', '15.2', '16.2', '17.2', '20.2'}
RECUT14 = {'0.0', '1.0', '4.2', '6.1', '9.1', '12.0', '13.0', '13.2', '14.0', '14.2', '18.1', '18.2', '6.2', '17.0'}
RECUT_DECOY = {'4.2', '6.1', '9.1', '13.0', '13.2', '14.2', '18.2', '14.0', '18.1', '6.2'}  # decoy를 새 조각 모양으로 맞춘 10문장
assert len(KP6) == 6 and len(RECUT14) == 14 and not KP6 & RECUT14 and RECUT_DECOY <= RECUT14

# 단어 은행 — id로
wa, wb = {w['id']: w for w in A['words']}, {w['id']: w for w in B['words']}
print('\n--- 단어 은행 ---')
for wid in sorted(set(wa) - set(wb)):
    print(f'지움 {wid}')
for wid in sorted(set(wb) - set(wa)):
    print(f'더함 {wid}')
word_changed = {}
for wid in sorted(set(wa) & set(wb)):
    a, b = dict(flat(wa[wid])), dict(flat(wb[wid]))
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            word_changed.setdefault(wid, []).append(k)
            print(f'{wid}.{k}\n   - {a.get(k)!r}\n   + {b.get(k)!r}')
GONE = {'w-brace', 'w-anesthesia'}
assert set(wa) - set(wb) == GONE and not set(wb) - set(wa)
assert [w for w in (x['id'] for x in A['words']) if w not in GONE] == [w['id'] for w in B['words']], '은행 순서가 바뀜'
olds = {A['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]['en'] for k in KP6}
expect_words = {w['id'] for w in A['words'] if w.get('example') in olds} - GONE
assert expect_words == {'w-palm', 'w-grab', 'w-fluid', 'w-concern', 'w-compartment', 'w-syndrome', 'w-lower', 'w-lose'}, expect_words
assert word_changed == {w: ['exKo', 'example'] for w in expect_words}, word_changed

# 상황 — 인덱스로(상황·문장 수는 그대로)
print('\n--- 상황 ---')
assert [s['title'] for s in A['situations']] == [s['title'] for s in B['situations']]  # 상황 제목은 하나도 바뀌지 않음
for si, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    a, b = dict(flat(sa, f'[{si}]')), dict(flat(sb, f'[{si}]'))
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            print(f'{k}\n   - {a.get(k)!r}\n   + {b.get(k)!r}')
assert A['theme'] == B['theme']


def bpos(s):
    return [o['en'] for o in s['blank']['options']].index(s['blank']['answer'])


en_changed, chunk_changed, other, nuance_order = [], [], {}, {}
kp_idx = set()
for si, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    assert sa['title'] == sb['title'] and len(sa['sentences']) == len(sb['sentences'])
    for i, (x, y) in enumerate(zip(sa['sentences'], sb['sentences'])):
        assert bpos(x) == bpos(y), ('빈칸 정답 칸이 바뀜', si, i, bpos(x), bpos(y))
        if x['en'] in OLD_KPS:
            kp_idx.add(f'{si}.{i}')
        if x['en'] != y['en']:
            en_changed.append(f'{si}.{i}')
        if x['chunks'] != y['chunks']:
            chunk_changed.append(f'{si}.{i}')
        for k in sorted(set(x) | set(y)):
            if k not in ('en', 'chunks') and x.get(k) != y.get(k):
                other.setdefault(f'{si}.{i}', []).append(k)
    for k in sorted(set(sa) | set(sb)):
        if k != 'sentences' and sa.get(k) != sb.get(k):
            nuance_order.setdefault(si, []).append(k)
assert len(kp_idx) == 63, len(kp_idx)
assert KP6 <= kp_idx and RECUT14 <= kp_idx
print('\nen 바뀐 문장:', en_changed)
print('chunks 바뀐 문장:', chunk_changed)
print('en·chunks 밖에 바뀐 문장 필드:')
for k, v in other.items():
    print(f'   {k}: {v}')
print('문장 밖(nuance·order)이 바뀐 상황:', nuance_order)
kp_en = [k for k in en_changed if k in kp_idx]
kp_chunks = [k for k in chunk_changed if k in kp_idx]
assert set(kp_en) == KP6 and len(kp_en) == 6, set(kp_en) ^ KP6               # KP en 변경은 정확히 6
assert set(en_changed) == KP6, en_changed                                    # KP가 아닌 문장의 en은 그대로
assert set(kp_chunks) == KP6 | RECUT14, set(kp_chunks) ^ (KP6 | RECUT14)     # KP chunks 변경은 6 + 재절단 14
assert set(chunk_changed) == KP6 | RECUT14
for k, v in other.items():
    if k in KP6:
        assert set(v) <= {'ko', 'words', 'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank'}, (k, v)
    else:
        assert k in RECUT_DECOY and v == ['decoy'], (k, v)  # 재절단 문장은 chunks 밖에는 decoy만
assert set(other) == KP6 | RECUT_DECOY, set(other) ^ (KP6 | RECUT_DECOY)
assert nuance_order == {2: ['order'], 9: ['order'], 10: ['order'], 20: ['order']}, nuance_order
# order — 바뀐 줄 자리(en·ko만), why·tag·icon·ko(카드)는 그대로
for si, li in [(2, 1), (9, 2), (10, 0), (20, 2)]:
    oa, ob = A['situations'][si]['order'], B['situations'][si]['order']
    assert [i for i in range(4) if oa['lines'][i] != ob['lines'][i]] == [li], si
    assert {k for k in oa if oa[k] != ob[k]} == {'lines'}, si
    la, lb = oa['lines'][li], ob['lines'][li]
    assert {k for k in la if la[k] != lb[k]} == {'en', 'ko'}, (si, li)
new_kps = {k for s in json.load(io.open(os.path.join(HERE, f'in-{T}.json'), encoding='utf-8'))['situations']
           for k in s['keyPhrases']}
assert len(new_kps) == 63
for k in sorted(new_kps):
    assert any(se['en'] == k for s in B['situations'] for se in s['sentences']), k
print(f'==> KP en 변경 {len(kp_en)}건(K1~K6) · KP chunks 변경 {len(kp_chunks)}건(6 + 재절단 14) · 비KP 문장 변경 0 '
      f'· 재절단 decoy 변경 {len(RECUT_DECOY)}건 · 문장 밖 변경 상황 {sorted(nuance_order)}(order 줄 하나씩) · '
      f'단어: w-brace·w-anesthesia 지움, 예문 {len(word_changed)}개 — 빈칸 정답 칸 자리 그대로, 상황 제목 그대로')
