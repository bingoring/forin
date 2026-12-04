"""base-or-latex-allergy.yaml과 or-latex-allergy.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고,
keyPhrase en 변경이 정확히 4건(K1~K4)인지, keyPhrase chunks 변경이 그 4문장과 재절단 19문장뿐인지 확인한다.
keyPhrase가 아닌 문장은 메인 세션 덧붙임 18.4(en·chunks·why·decoy)만 바뀐다. 단어 은행은 id로 묶어 비교한다
(w-worsen만 빠지고, 바뀐 문장을 예문으로 쓰던 단어만 예문이 바뀜 — w-remove는 15.2로 옮김).
문장 밖(nuance·order)은 4(context why)·14(order 줄 4 note·why)·16(order 줄 3·why)·19(swap·order 줄 4·why)만 바뀐다.
빈칸 정답 칸 자리는 어느 문장에서도 그대로."""
import io, json, os, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools'
T = 'or-latex-allergy'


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

KP4 = {'10.1', '19.1', '19.2', '16.1'}
EXTRA = {'18.4'}  # 메인 세션 덧붙임(비KP) — en·chunks·why·decoy
RECUT19 = {'0.4', '1.0', '1.3', '2.0', '3.1', '5.2', '6.2', '12.2', '13.0', '13.2', '16.0', '16.2', '17.1', '18.1', '20.2',
           '4.0', '15.0', '17.2', '5.1'}
RECUT_DECOY = {'2.0', '6.2', '13.0', '13.2', '16.0', '16.2', '18.1', '5.1', '17.2'}  # decoy를 새 조각 모양으로 맞춘 9문장
RECUT_WHY = {'15.0'}  # 새 tagline 15에 맞춘 why
assert len(KP4) == 4 and len(RECUT19) == 19 and not KP4 & RECUT19 and not EXTRA & (KP4 | RECUT19)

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
assert set(wa) - set(wb) == {'w-worsen'} and not set(wb) - set(wa)
assert [w for w in (x['id'] for x in A['words']) if w != 'w-worsen'] == [w['id'] for w in B['words']], '은행 순서가 바뀜'
olds = {A['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]['en'] for k in KP4 | EXTRA}
expect_words = {w['id'] for w in A['words'] if w.get('example') in olds} - {'w-worsen'}
assert expect_words == {'w-remove', 'w-increase', 'w-oxygen', 'w-percent', 'w-stand', 'w-hold', 'w-investigate', 'w-bolus'}, expect_words
# w-bolus는 ko가 그대로라 exKo가 같음 — example만 바뀜
assert word_changed == {w: (['example'] if w == 'w-bolus' else ['exKo', 'example']) for w in expect_words}, word_changed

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
assert KP4 <= kp_idx and RECUT19 <= kp_idx and not EXTRA & kp_idx
print('\nen 바뀐 문장:', en_changed)
print('chunks 바뀐 문장:', chunk_changed)
print('en·chunks 밖에 바뀐 문장 필드:')
for k, v in other.items():
    print(f'   {k}: {v}')
print('문장 밖(nuance·order)이 바뀐 상황:', nuance_order)
kp_en = [k for k in en_changed if k in kp_idx]
kp_chunks = [k for k in chunk_changed if k in kp_idx]
assert set(kp_en) == KP4 and len(kp_en) == 4, set(kp_en) ^ KP4               # KP en 변경은 정확히 4
assert set(en_changed) == KP4 | EXTRA, en_changed                            # KP가 아닌 문장의 en은 18.4만
assert set(kp_chunks) == KP4 | RECUT19, set(kp_chunks) ^ (KP4 | RECUT19)     # KP chunks 변경은 4 + 재절단 19
assert set(chunk_changed) == KP4 | RECUT19 | EXTRA
for k, v in other.items():
    if k in KP4:
        assert set(v) <= {'ko', 'words', 'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank'}, (k, v)
    elif k in EXTRA:
        assert v == ['decoy', 'why'], (k, v)  # ko·words·distractorsKo·blank 그대로
    elif k in RECUT_WHY:
        assert v == ['why'], (k, v)
    else:
        assert k in RECUT_DECOY and v == ['decoy'], (k, v)  # 재절단 문장은 chunks 밖에는 decoy만
assert set(other) == KP4 | EXTRA | RECUT_DECOY | RECUT_WHY, set(other) ^ (KP4 | EXTRA | RECUT_DECOY | RECUT_WHY)
assert nuance_order == {4: ['nuance'], 14: ['order'], 16: ['order'], 19: ['nuance', 'order']}, nuance_order
# order — 바뀐 줄 자리
for si, lines in [(14, [3]), (16, [2]), (19, [3])]:
    oa, ob = A['situations'][si]['order'], B['situations'][si]['order']
    assert [i for i in range(4) if oa['lines'][i] != ob['lines'][i]] == lines, si
    assert oa['why'] != ob['why'], si
    assert {k for k in oa if oa[k] != ob[k]} == {'lines', 'why'}, si
la, lb = A['situations'][14]['order']['lines'][3], B['situations'][14]['order']['lines'][3]
assert {k for k in la if la[k] != lb[k]} == {'note'}  # 14 줄 4는 note만
# nuance — 바뀐 항목 자리
for si, idx in [(4, [1]), (19, [2])]:
    na, nb = A['situations'][si]['nuance'], B['situations'][si]['nuance']
    assert [i for i in range(len(na)) if na[i] != nb[i]] == idx, si
c4a, c4b = A['situations'][4]['nuance'][1], B['situations'][4]['nuance'][1]
assert {k for k in c4a if c4a[k] != c4b[k]} == {'why'}
s19a, s19b = A['situations'][19]['nuance'][2], B['situations'][19]['nuance'][2]
assert {k for k in s19a if s19a[k] != s19b[k]} == {'options', 'answer', 'notes', 'words', 'ko', 'why'}
assert s19a['options'][1:] == s19b['options'][1:] and s19a['before'] == s19b['before']  # 오답 둘·before 그대로
new_kps = {k for s in json.load(io.open(os.path.join(HERE, f'in-{T}.json'), encoding='utf-8'))['situations']
           for k in s['keyPhrases']}
assert len(new_kps) == 63
for k in sorted(new_kps):
    assert any(se['en'] == k for s in B['situations'] for se in s['sentences']), k
print(f'==> KP en 변경 {len(kp_en)}건(K1~K4) · KP chunks 변경 {len(kp_chunks)}건(4 + 재절단 19) · 비KP 문장 변경 18.4만(메인 세션 덧붙임) '
      f'· 재절단 decoy 변경 {len(RECUT_DECOY)}건 · 15.0 why · 문장 밖 변경 상황 {sorted(nuance_order)} · 단어: w-worsen 지움, 예문 {len(word_changed)}개 '
      '— 빈칸 정답 칸 자리 그대로, 상황 제목 그대로')
