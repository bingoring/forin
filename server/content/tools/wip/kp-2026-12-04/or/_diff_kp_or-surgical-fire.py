"""base-or-surgical-fire.yaml과 or-surgical-fire.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고,
keyPhrase en 변경이 정확히 5건(K1~K5)인지, keyPhrase chunks 변경이 그 5문장과 재절단 9문장뿐인지 확인한다.
en·chunks 밖의 문장 필드는 정해 둔 것만 바뀐다 — 새 5문장(ko·words·tag·icon·why·decoy·distractorsKo·blank·goal), 재절단 5문장 decoy,
2.1 빈칸 오답(FIX blank2_1), 16.3·16.4 goal(FIX goal16), 메인 세션 덧붙임 3.3·18.1·18.3 distractorsKo.
단어 은행은 id로 묶어 비교한다(w-flood만 빠지고, 옛 5문장을 예문으로 쓰던 단어만 예문이 바뀜).
문장 밖(nuance·order)은 order 16·18·20(연쇄), order 2·8·19와 nuance 14(seed 변경에 따른 FIX)만 바뀐다. 빈칸 정답 칸 자리는 어느 문장에서도 그대로."""
import io, json, os, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools'
T = 'or-surgical-fire'
# kp_or-surgical-fire.py의 FIX와 같게(메인 세션이 '그대로 두기'를 고르면 두 파일에서 함께 False로)
FIX = {'goal16': True, 'order2_l2': True, 'order8_l4': True, 'order19_l1': True, 'swap14': True, 'blank2_1': True}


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

KP5 = {'16.0', '16.1', '16.2', '18.0', '20.2'}
RECUT9 = {'2.1', '5.0', '5.1', '6.0', '9.1', '9.2', '12.0', '13.0', '17.2'}
RECUT_DECOY = {'5.0', '5.1', '6.0', '9.2', '12.0'}  # decoy를 새 조각 모양으로 맞춘 5문장(2.1·9.1·13.0·17.2는 decoy 그대로)
DKO_ADD = {'3.3', '18.1', '18.3'}                   # 메인 세션 덧붙임 — distractorsKo 하나씩
assert len(KP5) == 5 and len(RECUT9) == 9 and not KP5 & RECUT9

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
assert set(wa) - set(wb) == {'w-flood'} and not set(wb) - set(wa)
assert [w for w in (x['id'] for x in A['words']) if w != 'w-flood'] == [w['id'] for w in B['words']], '은행 순서가 바뀜'
old5 = {A['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]['en'] for k in KP5}
expect_words = {w['id'] for w in A['words'] if w.get('example') in old5} - {'w-flood'}
assert word_changed == {w: ['exKo', 'example'] for w in expect_words}, (word_changed, expect_words)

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
assert KP5 <= kp_idx and RECUT9 <= kp_idx
print('\nen 바뀐 문장:', en_changed)
print('chunks 바뀐 문장:', chunk_changed)
print('en·chunks 밖에 바뀐 문장 필드:')
for k, v in other.items():
    print(f'   {k}{" (KP)" if k in kp_idx else ""}: {v}')
print('문장 밖(nuance·order)이 바뀐 상황:', nuance_order)
kp_en = [k for k in en_changed if k in kp_idx]
kp_chunks = [k for k in chunk_changed if k in kp_idx]
assert set(kp_en) == KP5 and len(kp_en) == 5, set(kp_en) ^ KP5         # KP en 변경은 정확히 5
assert set(en_changed) == KP5, en_changed                              # KP가 아닌 문장의 en은 그대로
assert set(kp_chunks) == KP5 | RECUT9, set(kp_chunks) ^ (KP5 | RECUT9)  # KP chunks 변경은 5 + 재절단 9
assert set(chunk_changed) == KP5 | RECUT9
expect_other = {k: ['decoy'] for k in RECUT_DECOY}
for k in DKO_ADD:
    expect_other[k] = ['distractorsKo']
if FIX['blank2_1']:
    expect_other['2.1'] = ['blank']
if FIX['goal16']:
    expect_other.update({'16.3': ['goal'], '16.4': ['goal']})
for k, v in other.items():
    if k in KP5:
        allowed = {'ko', 'words', 'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank'} | ({'goal'} if FIX['goal16'] and k.startswith('16.') else set())
        assert set(v) <= allowed, (k, v)
    else:
        assert v == expect_other.get(k), (k, v, expect_other.get(k))
assert set(other) - KP5 == set(expect_other), set(other) ^ (KP5 | set(expect_other))
expect_no = {16: ['order'], 18: ['order'], 20: ['order']}
if FIX['order2_l2']:
    expect_no[2] = ['order']
if FIX['order8_l4']:
    expect_no[8] = ['order']
if FIX['order19_l1']:
    expect_no[19] = ['order']
if FIX['swap14']:
    expect_no[14] = ['nuance']
assert nuance_order == expect_no, (nuance_order, expect_no)
# order — 바뀐 줄 자리(why가 바뀌는지도)
for si, lines, why in [(16, [0, 1], True), (18, [0], True), (20, [2], True),
                       (2, [1], False), (8, [3], False), (19, [0], False)]:
    if si not in expect_no:
        continue
    oa, ob = A['situations'][si]['order'], B['situations'][si]['order']
    assert [i for i in range(4) if oa['lines'][i] != ob['lines'][i]] == lines, si
    assert (oa['why'] != ob['why']) == why, si
# nuance — 바뀐 항목 자리
if FIX['swap14']:
    na, nb = A['situations'][14]['nuance'], B['situations'][14]['nuance']
    assert [n['kind'] for i, n in enumerate(na) if na[i] != nb[i]] == ['swap']
new_kps = {k for s in json.load(io.open(os.path.join(HERE, f'in-{T}.json'), encoding='utf-8'))['situations'] for k in s['keyPhrases']}
assert len(new_kps) == 63
for k in sorted(new_kps):
    assert any(se['en'] == k for s in B['situations'] for se in s['sentences']), k
print(f'==> KP en 변경 {len(kp_en)}건(K1~K5) · KP chunks 변경 {len(kp_chunks)}건(5 + 재절단 9) · 비KP 문장 en·chunks 변경 0 '
      f'· 재절단 decoy 변경 {len(RECUT_DECOY)}건 · 그 밖 문장 필드 {sorted(set(expect_other) - RECUT_DECOY)} '
      f'· 문장 밖 변경 상황 {sorted(nuance_order)} · 단어: w-flood 지움, 예문 {len(word_changed)}개 '
      '— 빈칸 정답 칸 자리 그대로, 상황 제목 그대로')
