"""독립 리뷰(Fable, REVIEW-fable-or-preop-special-age.md) 반영 — kp_or-preop-special-age.py, _main_kp_or-preop-special-age.py 다음에 돌린다.
받아들인 값은 모두 리뷰어 제안 그대로다. 반박: 20.0 ko 「수술실」(상황 20 room이 OR 4). 그대로: NIT 길이·9.3 오답2, 대안 없는 동떨어진 decoy(16.2·18.2·18.4·20.4)."""
import io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump

P = os.path.join(HERE, 'or-preop-special-age.yaml')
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


# HIGH 16.0 decoy — 반대말(음압)
setv(s(16, 0, "I'm ready to help"), 'decoy', 'with negative pressure', 'with the mask seal')
# MEDIUM 16.4 — 오답①(기록 대상 바꾸기), decoy(hold = 투여 보류), 빈칸(우스운 오답)
x = s(16, 4, "Here's the succinylcholine")
dk(x, 0, '석시닐콜린 여기 있어요 — 투여하시는 용량을 기록할게요.', '석시닐콜린 여기 있어요 — 투여하시기 전에 라벨을 읽어 드릴게요.')
setv(x, 'decoy', 'you hold it', 'you draw it')
if x['blank']['answer'] != 'push':
    assert x['blank']['answer'] == 'note' and [o['en'] for o in x['blank']['options']] == ['note', 'guess', 'drop', 'hide']
    x['blank'] = {'answer': 'push', 'options': [{'en': w} for w in ['push', 'hang', 'mix', 'flush']]}
# MEDIUM 10.4 오답①(알리기 → 기록), LOW 오답②(전해 들은 말 어미), goal 1 → 2
x = s(10, 4, 'It also helps')
dk(x, 0, '갑작스러운 혼란이 보이면 가족분들이 기록해 주시는 것도 도움이 돼요.', '갑작스러운 혼란이 보이면 간병인이 알려 주시는 것도 도움이 돼요.')
dk(x, 1, '갑작스러운 혼란은 낮보다 밤에 더 심해지기도 한다고 알려져 있어요.', '갑작스러운 혼란은 낮보다 저녁이나 밤에 더 심해지는 경우가 많아요.')
setv(x, 'goal', 1, 2)
# MEDIUM 11.4 decoy — 다시 자른 청크에 맞는 자리 없음
setv(s(11, 4, "I'll let"), 'decoy', 'I found', 'what I found')
# MEDIUM order 12 줄 4 — 3↔4 교환이 자연스러움
o = S[12]['order']['lines'][3]
if not o['en'].startswith('Since you lose heat'):
    assert o['en'] == 'Because of that, we\'ll keep checking your temperature throughout your surgery.', o['en']
    o['en'] = 'Since you lose heat that fast, we\'ll keep checking your temperature throughout your surgery.'
    o['ko'] = '그렇게 열을 빨리 잃으니 수술 내내 체온을 계속 확인할 거예요'
# LOW decoy
setv(s(0, 5, "I'll write it down"), 'decoy', 'if you prefer', "that's quicker")
setv(s(2, 3, 'Your skin looks'), 'decoy', 'than the arm', 'a little drier')
setv(s(1, 3, "You'll wear"), 'decoy', 'in the hallway', 'a gown and gloves')
setv(s(7, 2, "Let's make this"), 'decoy', 'a loud, rough game', 'a fun, silly game')
setv(s(20, 0, "I'm raising"), 'decoy', 'the room and warmer humidity', 'the room and hallway temperature')
setv(s(3, 4, 'Most of his doses'), 'decoy', 'not his room', 'not his height')
setv(s(20, 1, "Let's wrap her"), 'decoy', 'and sing', 'warmed blankets and gases')
setv(s(13, 0, 'The sleepy medicine'), 'decoy', 'like a magic hat', 'a magic hat')
# LOW 15.4 빈칸(우스운 오답), goal 2 → 1
x = s(15, 4, "I'll stay with you")
if [o['en'] for o in x['blank']['options']] != ['explains', 'signs', 'schedules', 'files']:
    assert x['blank']['answer'] == 'explains' and [o['en'] for o in x['blank']['options']][0] == 'explains'
    x['blank']['options'] = [{'en': w} for w in ['explains', 'signs', 'schedules', 'files']]
setv(x, 'goal', 2, 1)
# LOW 3.4 오답②(en이 his doses로 바뀌어 '어른'이 안 들림)
dk(s(3, 4, 'Most of his doses'), 1, '어른 약 용량은 대부분 나이가 아니라 체중으로 계산해요.', '아이 약 용량은 대부분 성별이 아니라 체중으로 계산해요.')
# LOW 오답 둘 다 사실문 → 하나는 같은 모양(12.4·18.4·20.4)
dk(s(12, 4, "We'll keep checking"), 0, '수술실은 보통 서늘하게 유지돼요.', '체온을 재기 전에 체온계부터 붙여 둘 거예요.')  # 리뷰어 제안은 V20(길이)에 걸려 줄임 — 재확인 대상
dk(s(18, 4, 'Once the bolus is in'), 0, '볼루스는 아이 체중에 맞춰 계산해서 정한 양이에요.', '활력징후를 다시 확인하기 전에 볼루스가 다 들어갔는지 볼게요.')
dk(s(20, 4, "I'll grab"), 0, '인큐베이터 문이 열리면 따뜻한 공기가 빠져나가요.', '여분의 모자를 가져오고 인큐베이터 문을 닫을게요.')
# NIT order 17 줄 3 ko·why
o17 = S[17]['order']
l3 = o17['lines'][2]
if l3['ko'] != '그러니 마취유도 전에 외과의를 호출해 재평가를 부탁하죠':
    assert l3['ko'] == '그러니 마취유도 전에 외과의를 호출해 재평가하죠', l3['ko']
    l3['ko'] = '그러니 마취유도 전에 외과의를 호출해 재평가를 부탁하죠'
o17['why'] = o17['why'].replace('그 근거가 서류보다 나쁜 수치라고 대고', '그 근거가 차트 요약보다 나쁜 수치라고 대고')
dump(d, P)
# goal을 바꾼 두 문장을 변경 목록에 적는다(V16). kp 스크립트의 MARK 꼬리와 섞이지 않게 따로 표시하고, 이미 있으면 건너뛴다.
CH = os.path.join(HERE, 'changes-or-preop-special-age.yaml')
TAG = '독립 리뷰 반영(2026-12-02, 묶음 9)'
raw = io.open(CH, encoding='utf-8').read()
if TAG not in raw:
    raw = raw if raw.endswith('\n') else raw + '\n'
    raw += (f"- kind: sentence\n  situation: 노인 섬망 위험 선별\n  index: 4\n  fields:\n  - goal\n"
            f"  why: '{TAG}: goal 1 → 2 — 가족이 알려 주는 것도 돕는다는 말이라 goals[1] ''섬망 예방 조치를 환자에게 설명한다''에 맞음'\n"
            f"- kind: sentence\n  situation: 노인 응급 인지저하 동의\n  index: 4\n  fields:\n  - goal\n"
            f"  why: '{TAG}: goal 2 → 1 — 외과의 설명에 곁을 지키는 말이라 goals[0] ''대리 동의권자를 확인하고 동의를 확보한다''에 맞음'\n")
    io.open(CH, 'w', encoding='utf-8').write(raw)
print('ok')
