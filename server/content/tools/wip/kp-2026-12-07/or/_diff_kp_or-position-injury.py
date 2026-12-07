"""base-or-position-injury.yaml과 or-position-injury.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고,
keyPhrase en 변경이 정확히 4건(K1 0.0·K2 15.1·K3 18.2·K4 19.1)인지, keyPhrase chunks 변경이 그 4문장과 재절단 12문장뿐인지 확인한다.
재절단 문장은 chunks 밖에는 decoy만 바뀔 수 있고(0.2·2.1·3.2·4.0·17.2), 단어 은행은 id로 묶어 비교한다
(w-improve만 빠지고, 바뀐 문장을 예문으로 쓰던 단어와 새 0.0으로 옮긴 w-forearm·w-supinate만 예문이 바뀜).
문장 밖(nuance·order)은 15(swap words에서 w-improve 뺌)만 바뀐다. 빈칸 정답 칸 자리와 상황 제목은 그대로.
    python3 or/_diff_kp_or-position-injury.py"""
import io, json, os, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools'
T = 'or-position-injury'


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

KP4 = {'0.0', '15.1', '18.2', '19.1'}
RECUT12 = {'0.2', '2.1', '3.2', '4.0', '4.2', '11.0', '12.0', '17.1', '18.0', '19.2', '13.2', '17.2'}
RECUT_DECOY = {'0.2', '2.1', '3.2', '4.0', '17.2'}  # decoy를 새 조각 모양으로 맞춘 5문장
assert len(KP4) == 4 and len(RECUT12) == 12 and not KP4 & RECUT12 and RECUT_DECOY <= RECUT12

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
assert set(wa) - set(wb) == {'w-improve'} and not set(wb) - set(wa)
assert [w for w in (x['id'] for x in A['words']) if w != 'w-improve'] == [w['id'] for w in B['words']], '은행 순서가 바뀜'
olds = {A['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]['en'] for k in KP4}
expect_words = ({w['id'] for w in A['words'] if w.get('example') in olds} - {'w-improve'}) | {'w-forearm', 'w-supinate'}
assert expect_words == {'w-protect', 'w-ulnar', 'w-nerve', 'w-forearm', 'w-supinate', 'w-numbness', 'w-send', 'w-ck', 'w-notify'}, expect_words
assert set(word_changed) == expect_words, set(word_changed) ^ expect_words
for wid, ks in word_changed.items():
    assert set(ks) <= {'example', 'exKo'} and 'example' in ks, (wid, ks)  # 예문(과 그 번역)만
newen = {se['en'] for s in B['situations'] for se in s['sentences']}
for wid in expect_words:
    assert wb[wid]['example'] in newen, (wid, '새 예문이 lesson 문장이 아님')

# 상황 — 인덱스로(상황·문장 수는 그대로)
print('\n--- 상황 ---')
assert [s['title'] for s in A['situations']] == [s['title'] for s in B['situations']]  # 상황 제목은 하나도 바뀌지 않음
for si, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    a, b = dict(flat(sa, f'[{si}]')), dict(flat(sb, f'[{si}]'))
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            print(f'{k}\n   - {a.get(k)!r}\n   + {b.get(k)!r}')
assert A['theme'] == B['theme'] and set(A) == set(B)
for k in A:
    if k not in ('situations', 'words'):
        assert A[k] == B[k], ('최상위 필드가 바뀜', k)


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
assert KP4 <= kp_idx and RECUT12 <= kp_idx
print('\nen 바뀐 문장:', en_changed)
print('chunks 바뀐 문장:', chunk_changed)
print('en·chunks 밖에 바뀐 문장 필드:')
for k, v in other.items():
    print(f'   {k}: {v}')
print('문장 밖(nuance·order)이 바뀐 상황:', nuance_order)
kp_en = [k for k in en_changed if k in kp_idx]
kp_chunks = [k for k in chunk_changed if k in kp_idx]
assert set(kp_en) == KP4 and len(kp_en) == 4, set(kp_en) ^ KP4               # KP en 변경은 정확히 4
assert set(en_changed) == KP4, en_changed                                    # KP가 아닌 문장의 en은 그대로
assert set(kp_chunks) == KP4 | RECUT12, set(kp_chunks) ^ (KP4 | RECUT12)     # KP chunks 변경은 4 + 재절단 12
assert set(chunk_changed) == KP4 | RECUT12, chunk_changed                    # KP가 아닌 문장의 chunks는 그대로
for k, v in other.items():
    if k in KP4:
        assert set(v) <= {'ko', 'words', 'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank'}, (k, v)
    else:
        assert k in RECUT_DECOY and v == ['decoy'], (k, v)  # 재절단 문장은 chunks 밖에는 decoy만
assert set(other) == KP4 | RECUT_DECOY, set(other) ^ (KP4 | RECUT_DECOY)
assert nuance_order == {15: ['nuance']}, nuance_order
na, nb = A['situations'][15]['nuance'], B['situations'][15]['nuance']
idx = [i for i in range(len(na)) if na[i] != nb[i]]
assert len(idx) == 1 and na[idx[0]].get('type', na[idx[0]].get('kind')) in ('swap', None), (idx, na[idx[0]].keys())
xa, xb = na[idx[0]], nb[idx[0]]
assert {k for k in set(xa) | set(xb) if xa.get(k) != xb.get(k)} == {'words'}, xa.keys()
assert [w for w in xa['words'] if w != 'w-improve'] == xb['words'] and 'w-improve' in xa['words']
# 은행 밖 단어 참조가 없는지
ids = set(wb)
for s in B['situations']:
    for se in s['sentences']:
        assert set(se['words']) <= ids, (se['en'], set(se['words']) - ids)
    for n in s['nuance']:
        assert set(n.get('words', [])) <= ids, (s['title'], set(n.get('words', [])) - ids)
new_kps = {k for s in json.load(io.open(os.path.join(HERE, f'in-{T}.json'), encoding='utf-8'))['situations']
           for k in s['keyPhrases']}
assert len(new_kps) == 63
for k in sorted(new_kps):
    assert any(se['en'] == k for s in B['situations'] for se in s['sentences']), k
print(f'==> KP en 변경 {len(kp_en)}건(K1~K4) · KP chunks 변경 {len(kp_chunks)}건(4 + 재절단 12) · 비KP 문장 변경 0 '
      f'· 재절단 decoy 변경 {len(RECUT_DECOY)}건 · 문장 밖 변경 상황 {sorted(nuance_order)}(swap words) · 단어: w-improve 지움, 예문 {len(word_changed)}개 '
      '— 빈칸 정답 칸 자리 그대로, 상황 제목 그대로')
