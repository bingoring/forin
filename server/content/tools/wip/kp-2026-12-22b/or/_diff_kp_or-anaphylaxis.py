"""base-or-anaphylaxis.yaml과 or-anaphylaxis.yaml을 필드 단위로 비교해 바뀐 것을 전부 찍고,
keyPhrase en 변경이 정확히 19자리인지, keyPhrase chunks 변경이 그 19와 재절단 12자리뿐인지 확인한다.
자리 목록은 지시문에서 따로 옮겨 적었다(kp 스크립트의 표를 가져오지 않는다)."""
import io, json, os
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch15-b578c0/server/content/tools'
assert HERE == os.path.join(TOOLS, 'wip', 'kp-2026-12-22b', 'or'), HERE
T = 'or-anaphylaxis'
EN19 = set('1.1 5.0 6.1 8.1 9.1 9.2 12.1 13.2 15.0 15.1 16.0 16.1 16.2 17.2 18.2 19.0 19.1 19.2 20.1'.split())
RECUT12 = set('2.0 2.2 3.2 4.1 5.1 6.0 7.0 7.1 8.0 14.2 17.1 18.0'.split())
OTHER = {'6.0': {'decoy'}, '7.0': {'decoy'}, '18.0': {'decoy'}, '4.1': {'distractorsKo'},
         '8.0': {'why', 'distractorsKo'}, '8.3': {'why'}}          # 19문장 밖에서 en·chunks 말고 바뀐 필드
ORDER = {8: ({1}, True), 13: ({1}, False)}                          # 상황 → (바뀐 줄, why가 바뀜)
CUE = {'w-squeeze'}
assert len(EN19) == 19 and len(RECUT12) == 12 and not EN19 & RECUT12
L = lambda p: yaml.safe_load(io.open(p, encoding='utf-8'))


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
    for k in [k for k in list(a) + [k for k in b if k not in a] if a.get(k) != b.get(k)]:
        print(f'{k}\n   - {a.get(k)!r}\n   + {b.get(k)!r}')


A, B = L(os.path.join(HERE, f'base-{T}.yaml')), L(os.path.join(HERE, f'{T}.yaml'))
CANON = [s for s in L(os.path.join(TOOLS, '..', 'nurse', 'topics', 'or.yaml')) if s.get('theme') == T]
KD = {k['sentence']: k for k in L(os.path.join(HERE, f'kpdata-{T}.yaml'))}
assert {r for r, k in KD.items() if k['kind'] == 'en'} == EN19 and {r for r, k in KD.items() if k['kind'] == 'chunks'} == RECUT12
OLD_KPS = {k for s in CANON for k in s['keyPhrases']}
assert len(OLD_KPS) == 63 and set(A) == set(B) and A['theme'] == B['theme'] == T
at = lambda d, r: d['situations'][int(r.split('.')[0])]['sentences'][int(r.split('.')[1])]

print('--- 단어 은행 ---')
assert [w['id'] for w in A['words']] == [w['id'] for w in B['words']]
word_changed = set()
for wa, wb in zip(A['words'], B['words']):
    if wa != wb:
        word_changed.add(wa['id'])
        assert {k for k in wa if wa[k] != wb[k]} == {'example', 'exKo'} | ({'cue'} if wa['id'] in CUE else set()), wa['id']
        show(wa, wb, wa['id'])
assert word_changed == {w['id'] for w in A['words'] if w['example'] in {at(A, r)['en'] for r in EN19}}

print('\n--- 상황 ---')
kp_idx, en_ch, chunk_ch, goal_ch, other, out = set(), set(), set(), set(), {}, {}
for si, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    show(sa, sb, f'[{si}]')
    assert len(sa['sentences']) == len(sb['sentences']) and set(sa) == set(sb) and sa['title'] == sb['title']
    assert sa['nuance'] == sb['nuance'], si
    for i, (x, y) in enumerate(zip(sa['sentences'], sb['sentences'])):
        ref = f'{si}.{i}'
        assert set(x) == set(y), ref
        if x['en'] in OLD_KPS:
            kp_idx.add(ref)
        if x['en'] != y['en']:
            en_ch.add(ref)
        if x['chunks'] != y['chunks']:
            chunk_ch.add(ref)
        if x['goal'] != y['goal']:
            goal_ch.add(ref)
        o = {k for k in x if k not in ('en', 'chunks') and x[k] != y[k]}
        if o and ref not in EN19:
            other[ref] = o
        ix, iy = ([o['en'] for o in z['blank']['options']].index(z['blank']['answer']) for z in (x, y))
        assert ix == iy, ref                                                # 빈칸 정답 칸 그대로
        if ref in KD:
            assert y['en'] == (KD[ref].get('en') or x['en']) and y['chunks'] == KD[ref]['chunks'], ref  # kpdata 글자 그대로
        if ref in EN19:
            assert y['ko'] == KD[ref]['ko'], ref
    if sa['order'] != sb['order']:
        out[si] = ({i for i in range(4) if sa['order']['lines'][i] != sb['order']['lines'][i]}, sa['order']['why'] != sb['order']['why'])
srt = lambda s: sorted(s, key=lambda r: tuple(map(int, r.split('.'))))
print('\nen이 바뀐 문장:', srt(en_ch))
print('chunks가 바뀐 문장:', srt(chunk_ch))
print('19문장 밖에서 바뀐 문장 필드:', {k: sorted(v) for k, v in other.items()})
print('goal이 바뀐 문장:', goal_ch, '· order가 바뀐 상황(줄 번호는 0부터, why):', out)
assert len(kp_idx) == 63 and en_ch == EN19 and en_ch <= kp_idx               # KP en 변경은 정확히 19
assert chunk_ch == EN19 | RECUT12 and chunk_ch <= kp_idx                     # KP chunks 변경은 19 + 12뿐
assert other == OTHER, other
assert goal_ch == {'16.2'} and at(B, '16.2')['goal'] == 1
assert out == ORDER, out
new_kps = [k for s in json.load(io.open(os.path.join(HERE, f'in-{T}.json'), encoding='utf-8'))['situations'] for k in s['keyPhrases']]
ens = [se['en'] for s in B['situations'] for se in s['sentences']]
assert len(new_kps) == 63 and all(ens.count(k) == 1 for k in new_kps)
print(f'==> KP en 변경 {len(en_ch)}건 · KP chunks 변경 {len(chunk_ch)}건(19 + 재절단 {len(chunk_ch - en_ch)}) · 재절단 decoy 3 · '
      f'그 밖의 문장 필드 {srt(set(other) - {"6.0", "7.0", "18.0"})} · order {sorted(out)} · 단어 예문 {len(word_changed)}개(cue 1) · goal 1 · 뉘앙스 0 — 그 밖의 변경 없음')
