"""base-or-hypothermia.yaml과 or-hypothermia.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고,
keyPhrase en 변경이 정확히 3건(K1·K3·K4)인지, keyPhrase chunks 변경이 그 3문장과 재절단 15문장뿐인지 확인한다.
keyPhrase가 아닌 문장의 en·chunks는 하나도 바뀌지 않는다. 단어 은행은 id로 묶어 비교한다(바뀐 문장을 예문으로 쓰던 9단어만 예문이 바뀜).
그 밖에 바뀌는 것(허용 목록): 재절단 문장의 decoy, 새 tagline 뒤 정답이 둘로 읽히던 오답 3칸(2.3·4.3·7.0)과 빈칸 보기 2칸(10.0·11.2),
order 5(줄 3)·19(줄 4) — BRIEF 연쇄 — 와 nuance 1(context 장면 1)·2·7·18·19(slider cue).
빈칸 정답 칸 자리는 어느 문장에서도 그대로. 상황 제목 그대로."""
import io, json, os, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-08', 'or'), HERE
T = 'or-hypothermia'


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

KP3 = {'5.2', '15.0', '19.2'}
RECUT15 = {'0.1', '1.2', '2.1', '3.1', '5.0', '11.1', '12.2', '14.0', '18.1', '18.2', '19.0', '10.0', '12.0', '14.1', '0.2'}
RECUT_DECOY = {'0.1', '1.2', '3.1', '5.0', '11.1', '12.2', '18.1', '18.2', '19.0', '10.0', '14.1', '0.2'}  # decoy를 새 조각 모양으로 맞춘 12문장
FIX_DKO = {'2.3', '4.3', '7.0'}      # 새 tagline 뒤 정답이 둘로 읽히던 오답(각 1칸)
FIX_BLANK = {'10.0', '11.2'}         # 새 tagline 뒤 ko 없이 맞는 말이 되던 빈칸 보기(각 1칸)
assert len(KP3) == 3 and len(RECUT15) == 15 and not KP3 & RECUT15 and RECUT_DECOY <= RECUT15

# 단어 은행 — id로
wa, wb = {w['id']: w for w in A['words']}, {w['id']: w for w in B['words']}
print('\n--- 단어 은행 ---')
assert set(wa) == set(wb) and [w['id'] for w in A['words']] == [w['id'] for w in B['words']], '은행이 바뀜'
word_changed = {}
for wid in sorted(wa):
    a, b = dict(flat(wa[wid])), dict(flat(wb[wid]))
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            word_changed.setdefault(wid, []).append(k)
            print(f'{wid}.{k}\n   - {a.get(k)!r}\n   + {b.get(k)!r}')
olds = {A['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]['en'] for k in KP3}
expect_words = {w['id'] for w in A['words'] if w.get('example') in olds}
assert expect_words == {'w-comfortable', 'w-during', 'w-surgery', 'w-impair', 'w-coagulation',
                        'w-handle', 'w-gentle', 'w-heart', 'w-irritable'}, expect_words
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
assert KP3 <= kp_idx and RECUT15 <= kp_idx
print('\nen 바뀐 문장:', en_changed)
print('chunks 바뀐 문장:', chunk_changed)
print('en·chunks 밖에 바뀐 문장 필드:')
for k, v in other.items():
    print(f'   {k}: {v}')
print('문장 밖(nuance·order)이 바뀐 상황:', nuance_order)
kp_en = [k for k in en_changed if k in kp_idx]
kp_chunks = [k for k in chunk_changed if k in kp_idx]
assert set(kp_en) == KP3 and len(kp_en) == 3, set(kp_en) ^ KP3               # KP en 변경은 정확히 3
assert set(en_changed) == KP3, en_changed                                    # KP가 아닌 문장의 en은 그대로
assert set(kp_chunks) == KP3 | RECUT15, set(kp_chunks) ^ (KP3 | RECUT15)     # KP chunks 변경은 3 + 재절단 15
assert set(chunk_changed) == KP3 | RECUT15
for k, v in other.items():
    if k in KP3:
        assert set(v) <= {'ko', 'words', 'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank'}, (k, v)
        continue
    allowed = set()
    if k in RECUT_DECOY:
        allowed.add('decoy')
    if k in FIX_DKO:
        allowed.add('distractorsKo')
    if k in FIX_BLANK:
        allowed.add('blank')
    assert set(v) == allowed, (k, v, allowed)
assert set(other) == KP3 | RECUT_DECOY | FIX_DKO | FIX_BLANK, set(other) ^ (KP3 | RECUT_DECOY | FIX_DKO | FIX_BLANK)
# 오답·빈칸 고친 칸은 한 칸씩(나머지 오답·보기·정답은 그대로)
for k in FIX_DKO:
    si, i = map(int, k.split('.'))
    x, y = A['situations'][si]['sentences'][i], B['situations'][si]['sentences'][i]
    assert [j for j in range(2) if x['distractorsKo'][j] != y['distractorsKo'][j]] == [0], k
for k in FIX_BLANK:
    si, i = map(int, k.split('.'))
    x, y = A['situations'][si]['sentences'][i]['blank'], B['situations'][si]['sentences'][i]['blank']
    assert x['answer'] == y['answer'] and sum(1 for p, q in zip(x['options'], y['options']) if p != q) == 1, k
assert nuance_order == {1: ['nuance'], 2: ['nuance'], 5: ['order'], 7: ['nuance'], 18: ['nuance'], 19: ['nuance', 'order']}, nuance_order
# order — 바뀐 줄 자리(en·ko만), why는 그대로
for si, li in [(5, 2), (19, 3)]:
    oa, ob = A['situations'][si]['order'], B['situations'][si]['order']
    assert [i for i in range(4) if oa['lines'][i] != ob['lines'][i]] == [li], si
    assert {k for k in oa if oa[k] != ob[k]} == {'lines'}, si
    la, lb = oa['lines'][li], ob['lines'][li]
    assert {k for k in la if la[k] != lb[k]} == {'en', 'ko'}, (si, li)
# nuance — 1은 context 장면 1의 en만, 2·7·18·19는 slider cue만
NU_EXPECT = {1: ('context', ['scenes[0].en']), 2: ('slider', ['cue']), 7: ('slider', ['cue']), 18: ('slider', ['cue']), 19: ('slider', ['cue'])}
for si, (kind, keys) in NU_EXPECT.items():
    na, nb = A['situations'][si]['nuance'], B['situations'][si]['nuance']
    assert len(na) == len(nb)
    ch = [(a['kind'], [k for k in sorted(set(dict(flat(a))) | set(dict(flat(b)))) if dict(flat(a)).get(k) != dict(flat(b)).get(k)])
          for a, b in zip(na, nb) if a != b]
    assert ch == [(kind, keys)], (si, ch)
new_kps = {k for s in json.load(io.open(os.path.join(HERE, f'in-{T}.json'), encoding='utf-8'))['situations']
           for k in s['keyPhrases']}
assert len(new_kps) == 63
for k in sorted(new_kps):
    assert any(se['en'] == k for s in B['situations'] for se in s['sentences']), k
print(f'==> KP en 변경 {len(kp_en)}건(K1·K3·K4) · KP chunks 변경 {len(kp_chunks)}건(3 + 재절단 15) · 비KP 문장 en·chunks 변경 0 '
      f'· 재절단 decoy 변경 {len(RECUT_DECOY)}건 · tagline 뒤 오답 {len(FIX_DKO)}칸·빈칸 보기 {len(FIX_BLANK)}칸 · '
      f'문장 밖 변경 상황 {sorted(nuance_order)}(order 5·19 줄 하나씩, nuance 1·2·7·18·19 한 필드씩) · '
      f'단어: 예문 {len(word_changed)}개 — 빈칸 정답 칸 자리 그대로, 상황 제목 그대로')
