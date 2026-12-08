"""base-or-esu-grounding.yaml과 or-esu-grounding.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고,
keyPhrase en 변경이 정확히 6건(K1~K6)인지, keyPhrase chunks 변경이 그 6문장과 재절단 13문장뿐인지 확인한다.
keyPhrase가 아닌 문장은 9.5 빈칸 보기(새 tagline 9와 겹친 오답 order → store)와 15.3(새 tagline 15와 어긋난 'under the grounding pad'
→ 'at the pad site', 메인 세션 판정) 말고 하나도 바뀌지 않는다.
단어 은행은 id로 묶어 비교한다(지우거나 더한 단어 없음, 바뀐 문장을 예문으로 쓰던 단어 14개만 예문이 바뀜).
문장 밖(nuance·order)은 order만 — 8(줄 4)·16(줄 4)·17(줄 2·3)·19(줄 2) BRIEF 연쇄와 12·14·15(줄 1, 새 tagline과 되풀이·어긋남) —
바뀌고 nuance는 그대로다. 빈칸 정답 칸 자리는 어느 문장에서도 그대로."""
import io, json, os, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-08', 'or'), HERE
T = 'or-esu-grounding'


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

KP6 = {'8.1', '9.0', '16.1', '17.1', '17.2', '19.1'}
RECUT13 = {'0.0', '9.2', '12.1', '15.2', '19.0', '19.2', '1.1', '3.2', '5.2', '7.0', '7.1', '8.0', '14.2'}
RECUT_DECOY = {'0.0', '12.1', '15.2', '19.0', '1.1', '5.2', '7.1', '8.0'}  # decoy를 새 조각 모양으로 맞춘 8문장
TAG_BLANK = {'9.5'}  # 새 tagline 9와 겹친 빈칸 오답 하나(order → store)
NONKP = {'15.3'}  # 새 tagline 15와 어긋난 비KP 문장(메인 세션 판정 — 패드 아래 → 패드 자리)
assert len(KP6) == 6 and len(RECUT13) == 13 and not KP6 & RECUT13 and RECUT_DECOY <= RECUT13 and not NONKP & (KP6 | RECUT13)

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
GONE = set()
assert set(wa) == set(wb)
assert [x['id'] for x in A['words']] == [w['id'] for w in B['words']], '은행 순서가 바뀜'
olds = {A['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]['en'] for k in KP6}
expect_words = {w['id'] for w in A['words'] if w.get('example') in olds}
assert expect_words == {'w-bump', 'w-suction', 'w-capture', 'w-adult', 'w-child', 'w-short', 'w-burst', 'w-oxygen', 'w-remove',
                        'w-fuel', 'w-extinguisher', 'w-saline', 'w-suspend', 'w-programming'}, expect_words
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
assert KP6 <= kp_idx and RECUT13 <= kp_idx and not NONKP & kp_idx
print('\nen 바뀐 문장:', en_changed)
print('chunks 바뀐 문장:', chunk_changed)
print('en·chunks 밖에 바뀐 문장 필드:')
for k, v in other.items():
    print(f'   {k}: {v}')
print('문장 밖(nuance·order)이 바뀐 상황:', nuance_order)
kp_en = [k for k in en_changed if k in kp_idx]
kp_chunks = [k for k in chunk_changed if k in kp_idx]
assert set(kp_en) == KP6 and len(kp_en) == 6, set(kp_en) ^ KP6               # KP en 변경은 정확히 6
assert set(en_changed) == KP6 | NONKP, en_changed                            # KP가 아닌 문장의 en은 15.3 말고 그대로
assert set(kp_chunks) == KP6 | RECUT13, set(kp_chunks) ^ (KP6 | RECUT13)     # KP chunks 변경은 6 + 재절단 14
assert set(chunk_changed) == KP6 | RECUT13 | NONKP
for k, v in other.items():
    if k in KP6 or k in NONKP:
        assert set(v) <= {'ko', 'words', 'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank'}, (k, v)
    elif k in TAG_BLANK:
        assert v == ['blank'], (k, v)  # 9.5 빈칸 보기만
    else:
        assert k in RECUT_DECOY and v == ['decoy'], (k, v)  # 재절단 문장은 chunks 밖에는 decoy만
assert set(other) == KP6 | RECUT_DECOY | TAG_BLANK | NONKP, set(other) ^ (KP6 | RECUT_DECOY | TAG_BLANK | NONKP)
s153a, s153b = (X['situations'][15]['sentences'][3] for X in (A, B))
assert s153a['en'] == "There's a burn under the grounding pad, let's stop right now."
assert s153b['en'] == "There's a burn at the pad site, let's stop right now."
assert B['situations'][15]['order']['lines'][0]['en'] == s153b['en']  # order 첫 줄 = 새 15.3
assert s153a['blank']['answer'] == s153b['blank']['answer'] == 'burn' and s153a['blank'] == s153b['blank']  # 빈칸 그대로
assert (s153a['tag'], s153a['icon']) == (s153b['tag'], s153b['icon'])
b95a, b95b = (X['situations'][9]['sentences'][5]['blank'] for X in (A, B))
assert b95a['answer'] == b95b['answer'] == 'grab'
assert [o['en'] for o in b95a['options']] == ['stack', 'hang', 'order', 'grab'] and [o['en'] for o in b95b['options']] == ['stack', 'hang', 'store', 'grab']
ORDER = {8: ([3], True), 12: ([0], True), 14: ([0], False), 15: ([0], False), 16: ([3], True), 17: ([1, 2], True), 19: ([1], True)}
assert nuance_order == {si: ['order'] for si in ORDER}, nuance_order  # nuance는 21상황 모두 그대로
# order — 바뀐 줄 자리(en·ko만), why는 연쇄로 고친 상황만
for si, (lis, why) in ORDER.items():
    oa, ob = A['situations'][si]['order'], B['situations'][si]['order']
    assert [i for i in range(4) if oa['lines'][i] != ob['lines'][i]] == lis, si
    assert {k for k in oa if oa[k] != ob[k]} == ({'lines', 'why'} if why else {'lines'}), si
    for li in lis:
        la, lb = oa['lines'][li], ob['lines'][li]
        assert {k for k in la if la[k] != lb[k]} == {'en', 'ko'}, (si, li)
new_kps = {k for s in json.load(io.open(os.path.join(HERE, f'in-{T}.json'), encoding='utf-8'))['situations']
           for k in s['keyPhrases']}
assert len(new_kps) == 63
for k in sorted(new_kps):
    assert any(se['en'] == k for s in B['situations'] for se in s['sentences']), k
print(f'==> KP en 변경 {len(kp_en)}건(K1~K6) · KP chunks 변경 {len(kp_chunks)}건(6 + 재절단 13) · 비KP 문장 변경 9.5 빈칸 보기 하나·15.3(en·ko·chunks·words·why·decoy·오답) '
      f'· 재절단 decoy 변경 {len(RECUT_DECOY)}건 · 문장 밖 변경 상황 {sorted(nuance_order)}(order 줄 {sum(len(v[0]) for v in ORDER.values())}개, '
      f'why {sum(1 for v in ORDER.values() if v[1])}개) · nuance 그대로 · 단어: 지우거나 더한 것 없음, 예문 {len(word_changed)}개 — '
      f'빈칸 정답 칸 자리 그대로, 상황 제목 그대로')
