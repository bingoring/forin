"""base-or-sterile-field.yaml과 or-sterile-field.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고,
keyPhrase en 변경이 0건인지, keyPhrase chunks 변경이 재절단 11문장뿐인지 확인한다.
keyPhrase가 아닌 문장의 변경은 2.4(상대 persona가 소독간호사로 바뀌어 고친 문장)만 허용한다.
단어 은행은 id로 묶어 비교한다. 빈칸 정답 칸 자리는 어느 문장에서도 바뀌지 않았는지 본다."""
import io, json, os, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
T = 'or-sterile-field'
FIX_24 = True  # kp_or-sterile-field.py의 같은 이름과 같게(2.4 고침을 그대로 두기로 하면 둘 다 False)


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
print('=====', T)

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
assert [w['id'] for w in A['words']] == [w['id'] for w in B['words']], '은행이 바뀜(지움·더함·순서)'
assert word_changed == ({w: ['exKo', 'example'] for w in ('w-content', 'w-steady', 'w-wrapper')} if FIX_24 else {}), word_changed

# 상황 — 인덱스로(상황·문장 수는 그대로)
print('\n--- 상황 ---')
assert [s['title'] for s in A['situations']] == [s['title'] for s in B['situations']]
for si, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    a, b = dict(flat(sa, f'[{si}]')), dict(flat(sb, f'[{si}]'))
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            print(f'{k}\n   - {a.get(k)!r}\n   + {b.get(k)!r}')
assert A['theme'] == B['theme']

# keyPhrase 대조(in-json 기준 — 이 주제는 keyPhrase en을 바꾸지 않아 base·결과 모두 같은 63문장)
kps = {k for s in json.load(io.open(os.path.join(HERE, f'in-{T}.json'), encoding='utf-8'))['situations'] for k in s['keyPhrases']}
assert len(kps) == 63
en_changed, chunk_changed, other, nuance_order = [], [], {}, {}
kp_idx = set()


def bpos(s):
    return [o['en'] for o in s['blank']['options']].index(s['blank']['answer'])


for si, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    assert sa['title'] == sb['title'] and len(sa['sentences']) == len(sb['sentences'])
    for i, (x, y) in enumerate(zip(sa['sentences'], sb['sentences'])):
        assert bpos(x) == bpos(y), ('빈칸 정답 칸이 바뀜', si, i, bpos(x), bpos(y))
        if x['en'] in kps:
            kp_idx.add(f'{si}.{i}')
        if x['en'] != y['en']:
            en_changed.append(f'{si}.{i}')
        if x['chunks'] != y['chunks']:
            chunk_changed.append(f'{si}.{i}')
        for k in sorted(set(x) | set(y)):
            if k not in ('en', 'chunks') and x.get(k) != y.get(k):
                other.setdefault(f'{si}.{i}', []).append(k)
    for k in sorted(set(sa) | set(sb)):
        if k not in ('sentences',) and sa.get(k) != sb.get(k):
            nuance_order.setdefault(f'{si}', []).append(k)
assert len(kp_idx) == 63, len(kp_idx)
RECUT = {'6.0', '10.0', '13.1', '15.0', '17.0', '19.1', '19.2', '2.0', '5.1', '5.0', '18.1'}
NONKP = {'2.4'} if FIX_24 else set()  # 상대가 소독간호사로 바뀌어 고친 비KP 문장
assert len(RECUT) == 11 and RECUT <= kp_idx and not NONKP & kp_idx
print('\nen 바뀐 문장:', en_changed)
print('chunks 바뀐 문장:', chunk_changed)
print('en·chunks 밖에 바뀐 문장 필드:')
for k, v in other.items():
    print(f'   {k}: {v}')
print('문장 밖(nuance·order)이 바뀐 상황:', nuance_order)
kp_en = [k for k in en_changed if k in kp_idx]
kp_chunks = [k for k in chunk_changed if k in kp_idx]
assert not kp_en, kp_en                                   # KP en 변경 0
assert set(kp_chunks) == RECUT, set(kp_chunks) ^ RECUT    # KP chunks 변경은 재절단 11문장뿐
assert set(en_changed) == NONKP, en_changed
assert set(chunk_changed) == RECUT | NONKP, set(chunk_changed) ^ (RECUT | NONKP)
# 재절단 문장은 chunks 밖에는 decoy만 바뀔 수 있다
for k, v in other.items():
    if k in RECUT:
        assert v == ['decoy'], (k, v)
    else:
        assert k in NONKP and v == ['distractorsKo', 'icon', 'ko', 'tag', 'why'], (k, v)
assert nuance_order == ({'2': ['order']} if FIX_24 else {}), nuance_order
if FIX_24:
    o2a, o2b = A['situations'][2]['order'], B['situations'][2]['order']
    assert [k for k in o2a if o2a[k] != o2b[k]] == ['why', 'lines']
    assert [i for i in range(4) if o2a['lines'][i] != o2b['lines'][i]] == [2]
for k in sorted(kps):
    assert any(se['en'] == k for s in B['situations'] for se in s['sentences']), k
print(f'==> KP en 변경 {len(kp_en)}건 · KP chunks 변경 {len(kp_chunks)}건(재절단 11) · 비KP 변경 {sorted(NONKP)}(en·ko·chunks·tag·icon·why·distractorsKo) '
      f'· decoy 변경 {sorted(k for k, v in other.items() if k in RECUT)} · order 바뀐 상황 2(줄 3·why) · 단어 예문 3 — 빈칸 정답 칸 자리 그대로')
