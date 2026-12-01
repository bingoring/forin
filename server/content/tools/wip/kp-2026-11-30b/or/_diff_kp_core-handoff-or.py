"""base-core-handoff-or.yaml과 core-handoff-or.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고,
keyPhrase en 변경이 결정한 1문장뿐인지, chunks 변경이 그 1문장과 재절단 15문장뿐인지 확인한다.
단어 은행은 id로 묶어 비교한다(지운 단어 뒤 인덱스가 밀려 전부 '바뀜'으로 찍히지 않게)."""
import io, json, os, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
T = 'core-handoff-or'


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
for wid in sorted(set(wa) & set(wb)):
    a, b = dict(flat(wa[wid])), dict(flat(wb[wid]))
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            print(f'{wid}.{k}\n   - {a.get(k)!r}\n   + {b.get(k)!r}')
assert [w['id'] for w in A['words'] if w['id'] in wb] == [w['id'] for w in B['words']], '은행 순서가 바뀜'

# 상황 — 인덱스로(상황·문장 수는 그대로)
print('\n--- 상황 ---')
assert [s['title'] for s in A['situations']] == [s['title'] for s in B['situations']]
for si, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    a, b = dict(flat(sa, f'[{si}]')), dict(flat(sb, f'[{si}]'))
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            print(f'{k}\n   - {a.get(k)!r}\n   + {b.get(k)!r}')
assert A['theme'] == B['theme']

# keyPhrase 대조(고친 in-json 기준)
kps = {k for s in json.load(io.open(os.path.join(HERE, f'in-{T}.json'), encoding='utf-8'))['situations'] for k in s['keyPhrases']}
en_changed, chunk_changed, other = [], [], {}
for si, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    assert sa['title'] == sb['title'] and len(sa['sentences']) == len(sb['sentences'])
    for i, (x, y) in enumerate(zip(sa['sentences'], sb['sentences'])):
        if x['en'] != y['en']:
            en_changed.append(f'{si}.{i}')
        if x['chunks'] != y['chunks']:
            chunk_changed.append(f'{si}.{i}')
        for k in sorted(set(x) | set(y)):
            if k not in ('en', 'chunks') and x.get(k) != y.get(k):
                other.setdefault(f'{si}.{i}', []).append(k)
    for k in sorted(set(sa) | set(sb)):
        if k not in ('sentences',) and sa.get(k) != sb.get(k):
            other.setdefault(f'{si}', []).append(k)
KP1 = {'20.1'}
RECUT = {'0.1', '4.1', '4.2', '7.2', '9.0', '9.1', '9.2', '10.2', '14.0', '14.2', '17.1', '19.2', '7.0', '10.1', '20.2'}
assert len(RECUT) == 15
print('\nen 바뀐 문장:', en_changed)
print('chunks 바뀐 문장:', chunk_changed)
print('en·chunks 밖에 바뀐 필드:')
for k, v in other.items():
    print(f'   {k}: {v}')
assert set(en_changed) == KP1, en_changed
assert set(chunk_changed) == KP1 | RECUT, set(chunk_changed) ^ (KP1 | RECUT)
for k in en_changed:
    si, i = map(int, k.split('.'))
    assert B['situations'][si]['sentences'][i]['en'] in kps, k
# 재절단 문장은 chunks 밖에 decoy만 바뀔 수 있다
for k in RECUT:
    assert set(other.get(k, [])) <= {'decoy'}, (k, other.get(k))
print(f'==> KP en 변경 {len(en_changed)}건(결정 1) · chunks 변경 {len(chunk_changed)}건(결정 1 + 재절단 15) — 그 밖에 en·chunks 변경 없음')
