"""독립 리뷰(Fable, REVIEW-fable-or-preop-meds.md) 반영 — kp_or-preop-meds.py 다음에 돌린다.
받아들인 값: MEDIUM 10.4·15.2 decoy, LOW 18.3 오답①·8.3 오답②·order 14 줄 4·5.3 decoy·4.0 ko(오답①·order 4 줄 1·예문 exKo 함께), NIT 5.2·19.2 why.
리뷰어 제안 값 그대로이고, 19.2 why 문장만 리뷰어가 앞부분만 준 것을 이어 씀(재확인 대상).
그대로: 19.2 오답①(제안 값 없음·해 없음), 4.0 decoy 새 조립(NIT), nuance 14·19 듣는 사람(범위 밖 — README 남은 작은 일)."""
import io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump

P = os.path.join(HERE, 'or-preop-meds.yaml')
d = load(P)
S = d['situations']


def s(i, j, en_head):
    x = S[i]['sentences'][j]
    assert x['en'].startswith(en_head), (i, j, x['en'])
    return x


def setv(x, key, old, new):
    if x[key] == new:
        return
    assert x[key] == old, (x['en'], key, x[key])
    x[key] = new


def dk(x, k, old, new):
    if x['distractorsKo'][k] == new:
        return
    assert x['distractorsKo'][k] == old, (x['en'], k, x['distractorsKo'][k])
    x['distractorsKo'][k] = new


setv(s(10, 4, 'If you need a stress dose'), 'decoy', 'at home', 'a test dose')
setv(s(15, 2, "I'll draw a stat coag panel"), 'decoy', 'a stat CBC', "I'll print")
dk(s(18, 3, 'Let me confirm exactly when'), 0, '스텐트를 정확히 언제 넣었는지 확인한 건 적을게요.', '스텐트를 언제 넣었는지 확인하려고 기록을 열게요.')  # 리뷰어 제안의 '~기 전에'는 W19('전에' 6회) — 재확인 대상
dk(s(8, 3, 'Contrast dye can be hard'), 1, '조영제는 엑스선 검사 영상을 더 선명하게 보이게 해 줘요.', '조영제가 들어갈 때 몸이 잠깐 따뜻해질 수 있어요.')
setv(s(5, 3, 'This is just a quick finger stick'), 'decoy', 'a quick blood draw', 'you go home')
l4 = S[14]['order']['lines'][3]
if l4['en'] != "After flagging it to you, I'll let the surgeon know too.":
    assert l4['en'] == "Right after telling you, I'll let the surgeon know too.", l4['en']
    l4['en'] = "After flagging it to you, I'll let the surgeon know too."
    l4['ko'] = '선생님께 알렸으니 바로 집도의께도 알릴게요'
# 4.0 ko — '다른 피'로 먼저 읽힘. 문장 ko·오답①·order 4 줄 1 ko·예문 exKo를 함께 맞춘다.
OLD_KO, NEW_KO = '아스피린이나 다른 피를 묽게 하는 약을 드시나요?', '아스피린이나 피를 묽게 하는 다른 약을 드시나요?'
x = s(4, 0, 'Do you take aspirin')
setv(x, 'ko', OLD_KO, NEW_KO)
dk(x, 0, '약 목록에 아스피린이나 다른 피를 묽게 하는 것이 있나요?', '약 목록에 아스피린이나 피를 묽게 하는 다른 약도 있나요?')  # 리뷰어 제안의 '약이'는 W19(오답 전용 어간 6회) — 재확인 대상
o1 = S[4]['order']['lines'][0]
if o1.get('ko') == OLD_KO:
    o1['ko'] = NEW_KO
for w in d['words']:
    if w.get('example') == x['en'] and w.get('exKo') == OLD_KO:
        w['exKo'] = NEW_KO
for sit in S:
    for n in sit.get('nuance') or []:
        if n.get('example') == x['en'] and n.get('exKo') == OLD_KO:
            n['exKo'] = NEW_KO
x = s(5, 2, 'Your number looks good')
x['why'] = x['why'].replace('let me tell you은', 'let me tell you는')
x = s(19, 2, "I'm reporting this to anesthesia")
x['why'] = x['why'].replace('as well은 지금 말씀드리는 집도의께 더해 마취팀에도 알린다는 뜻이라, 상대를 3인칭으로 부르지 않고도 두 곳 모두에 보고한다는 걸 밝혀요.',
                            'as well은 지금 듣고 있는 집도의께 더해 마취팀에도 알린다는 뜻이에요.')
dump(d, P)
raw = io.open(P, encoding='utf-8').read()
assert OLD_KO not in raw, '4.0 옛 ko가 남음'
print('ok')
