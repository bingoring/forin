# -*- coding: utf-8 -*-
"""결과 검토 오너 결정 반영(2026-12-08, 오너 「추천대로·묶음 14 시작」, 중재자 경유) — _fable_or-esu-grounding.py 다음에 돌린다(다시 돌려도 같음).

정할 것 3-(a)(추천대로, 이 PR에서 반영):
  상황 17(소작기 오작동 화재 위험)의 상대는 스크럽테크(Tom Riley)다. 발생기 전원은 멸균 영역 밖의 순회간호사(학습자) 몫이므로
  「소작기를 끄세요·차단하세요」를 keyPhrase 17.0 ko(「소작기 사용을 멈추세요」) 쪽으로 맞춘다. en(17.0 keyPhrase, 17.3·17.4)은 그대로.
  - 17.3 ko·17.4 ko(changes 항목 fields: ko), 같은 모양의 오답 17.3①·17.4②, 정답 ko가 길어져 V20에 걸린 사실문 오답 17.3②·17.4①(낱말만 더함)
  - 17.0·17.4 tag(「차단」 → 「멈춤」), order 17 줄 1 ko·note, order 17 why 첫 구절
  - 예문 ko(exKo) 연쇄: w-smell·w-ignite(예문 17.3), w-worse(예문 17.4) — exKo는 v44 키가 아니라 changes 항목이 없다
  - goals 17[0]·[1]은 seed r2(`seed-or-esu-grounding-r2.yaml`, `_apply_canon.py seed r2`)로 정본에만 적용 — lesson yaml에는 goals가 없다.
  brief 17 「소작기 오작동과 발화 위험을 즉시 차단하세요.」의 「차단」은 위험을 막는다는 뜻이라 그대로 둔다(결정 범위 밖).
정할 것 2·4: 그대로(이 스크립트와 무관).
"""
import io, os, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump

T = 'or-esu-grounding'
P = os.path.join(HERE, f'{T}.yaml')
d = load(P)
S = d['situations']
W = {w['id']: w for w in d['words']}
CH_ENT = []
S17 = S[17]
assert S17['title'] == '소작기 오작동 화재 위험'


def sent(j, en):
    x = S17['sentences'][j]
    assert x['en'] == en, (j, x['en'])
    return x


def setv(x, key, old, new):
    if x[key] == new:
        return
    assert x[key] == old, (key, x[key])
    x[key] = new


def dk(x, k, old, new):
    if x['distractorsKo'][k] == new:
        return
    assert x['distractorsKo'][k] == old, (x['en'], k, x['distractorsKo'][k])
    x['distractorsKo'][k] = new


OLD173 = '연기 냄새가 나고 산소가 고여 있으니 발화 전에 소작기를 끄세요.'
NEW173 = '연기 냄새가 나고 산소가 고여 있으니 발화 전에 소작기 사용을 멈추세요.'
OLD174 = '위험이 더 커지기 전에 지금 차단하세요.'
NEW174 = '위험이 더 커지기 전에 지금 사용을 멈추세요.'

x = sent(0, 'Deactivate the ESU, we have an ignition risk.')  # keyPhrase — ko·en 그대로, tag만
assert x['ko'] == '소작기 사용을 멈추세요, 발화 위험이 있습니다.'
setv(x, 'tag', '즉시 차단', '즉시 멈춤')

x = sent(3, "I smell smoke and there's oxygen pooling, kill the ESU before this ignites.")
setv(x, 'ko', OLD173, NEW173)
dk(x, 0, '연기가 짙어지고 산소가 고여 있으니 발화 전에 소작기를 끄세요.', '연기가 짙어지고 산소가 고여 있으니 발화 전에 소작기 사용을 멈추세요.')
# V20 — 정답 ko가 30자로 길어져 사실문 오답②(23자)가 길이로 걸림 → 뜻은 그대로 두고 「고인」을 「고여 있는」으로(25자)
dk(x, 1, '산소가 고인 곳에서는 작은 불꽃에도 금방 불이 붙어요.', '산소가 고여 있는 곳에서는 작은 불꽃에도 금방 불이 붙어요.')
CH_ENT.append({'kind': 'sentence', 'situation': S17['title'], 'index': 3, 'fields': ['ko'],
               'why': '상대가 스크럽테크라 「소작기를 끄세요」는 발생기를 끄라는 말로 읽힘 → keyPhrase 17.0 ko처럼 「소작기 사용을 멈추세요」(en 그대로)'})

x = sent(4, 'Deactivate it now, before the risk gets worse.')
setv(x, 'ko', OLD174, NEW174)
setv(x, 'tag', '지금 차단', '지금 멈춤')
dk(x, 1, '차단한 소작기는 다시 켜지 마세요.', '사용을 멈춘 소작기는 다시 켜지 마세요.')
# V20 — 정답 ko가 19자로 길어져 사실문 오답①(14자)이 길이로 걸림 → 「이런」만 더함(16자, 재확인이 짚은 「~ㄹ수록」은 늘지 않음)
dk(x, 0, '위험은 시간이 갈수록 더 커져요.', '이런 위험은 시간이 갈수록 더 커져요.')
CH_ENT.append({'kind': 'sentence', 'situation': S17['title'], 'index': 4, 'fields': ['ko'],
               'why': '「지금 차단하세요」는 스크럽테크에게 발생기를 끄라는 말로 읽힘 → 17.0 ko처럼 「지금 사용을 멈추세요」(en 그대로)'})

for wid, ex, old, new in (('w-smell', S17['sentences'][3]['en'], OLD173, NEW173),
                          ('w-ignite', S17['sentences'][3]['en'], OLD173, NEW173),
                          ('w-worse', S17['sentences'][4]['en'], OLD174, NEW174)):
    w = W[wid]
    assert w['example'] == ex, (wid, w['example'])
    setv(w, 'exKo', old, new)

o = S17['order']
l0 = o['lines'][0]
assert l0['en'] == "I smell smoke and there's oxygen pooling, kill the ESU before this ignites."
setv(l0, 'ko', OLD173.rstrip('.'), NEW173.rstrip('.'))
setv(l0, 'note', '차단', '멈춤')
OW = o['why']
if OW.startswith('먼저 소작기를 끄게 하고, '):
    o['why'] = '먼저 소작기 사용을 멈추게 하고, ' + OW[len('먼저 소작기를 끄게 하고, '):]
assert o['why'].startswith('먼저 소작기 사용을 멈추게 하고, '), o['why']

dump(d, P)

# 상황 17에 「끄세요·차단」이 남지 않았는지(17.2② 「…작은 불을 끄는 데 써요」는 소화 이야기라 그대로)
def walk(v, path):
    if isinstance(v, dict):
        for k, u in v.items():
            yield from walk(u, path + [k])
    elif isinstance(v, list):
        for i, u in enumerate(v):
            yield from walk(u, path + [i])
    elif isinstance(v, str):
        yield path, v
left = [(p, s) for p, s in walk(load(P)['situations'][17], []) if any(t in s for t in ('차단', '끄세요', '끄게', '를 끄'))]
assert left == [], left
for wid in ('w-smell', 'w-ignite', 'w-worse'):
    assert '차단' not in W[wid]['exKo'] and '끄세요' not in W[wid]['exKo']

TAG = '오너 결정 반영(2026-12-08, 묶음 13 결과 검토)'
CH = os.path.join(HERE, f'changes-{T}.yaml')
raw = io.open(CH, encoding='utf-8').read()
if TAG in raw:
    lines = raw.split('\n')
    k = next(i for i, l in enumerate(lines) if TAG in l)
    while not lines[k].startswith('- '):
        k -= 1
    raw = '\n'.join(lines[:k]) + '\n'
for c in CH_ENT:
    c['why'] = f"{TAG}: {c['why']}"
if not raw.endswith('\n'):
    raw += '\n'
io.open(CH, 'w', encoding='utf-8').write(raw + yaml.safe_dump(CH_ENT, allow_unicode=True, sort_keys=False, width=10000))
print('changes', len(CH_ENT))
print('ok')
