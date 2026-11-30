"""base-core-safety-or.yaml과 core-safety-or.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고,
keyPhrase en 변경이 결정한 4문장뿐인지, chunks 변경이 그 4문장과 재절단 13문장뿐인지 확인한다."""
import io, json, os, yaml
HERE = os.path.dirname(os.path.abspath(__file__))
T = 'core-safety-or'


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
a, b = dict(flat(A)), dict(flat(B))
print('=====', T)
for k in sorted(set(a) | set(b), key=lambda k: (k.split('.')[0], k)):
    if a.get(k) != b.get(k):
        print(f'{k}\n   - {a.get(k)!r}\n   + {b.get(k)!r}')

# keyPhrase 대조(고친 in-json 기준)
kps = {k for s in json.load(io.open(os.path.join(HERE, f'in-{T}.json'), encoding='utf-8'))['situations'] for k in s['keyPhrases']}
en_changed, chunk_changed = [], []
for si, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    assert sa['title'] == sb['title'] and len(sa['sentences']) == len(sb['sentences'])
    for i, (x, y) in enumerate(zip(sa['sentences'], sb['sentences'])):
        if x['en'] != y['en']:
            en_changed.append(f'{si}.{i}')
        if x['chunks'] != y['chunks']:
            chunk_changed.append(f'{si}.{i}')
KP4 = {'16.2', '16.1', '10.1', '20.2'}
RECUT = {'1.0', '3.2', '5.1', '9.0', '10.0', '11.0', '12.2', '18.0', '20.0', '17.0', '2.1', '2.2', '14.1'}
print('\nen 바뀐 문장:', en_changed)
print('chunks 바뀐 문장:', chunk_changed)
assert set(en_changed) == KP4, en_changed
assert set(chunk_changed) == KP4 | RECUT, set(chunk_changed) ^ (KP4 | RECUT)
for k in en_changed:
    si, i = map(int, k.split('.'))
    assert B['situations'][si]['sentences'][i]['en'] in kps, k
print(f'==> KP en 변경 {len(en_changed)}건(결정 4) · chunks 변경 {len(chunk_changed)}건(결정 4 + 재절단 13) — 그 밖에 en·chunks 변경 없음')
