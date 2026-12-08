# -*- coding: utf-8 -*-
"""독립 리뷰(Fable, REVIEW-fable-or-hypothermia-1.md·-2.md) 반영 — kp_or-hypothermia.py·_main_kp_or-hypothermia.py 다음에 돌린다(다시 돌려도 같음).

리뷰어 1(상황 0~10) — 받아들인 값(리뷰어 제안 그대로):
  MEDIUM 5.3 빈칸 high → borderline(「reads high, but let's still get you warm」은 양보로 말이 되어 고열 환자를 데우는 문장이 됨), 5.3 오답①(「낮지만 그래도 데운다」는 논리로 걸러짐),
         6.2 오답①(차트 열기 = 추이 보기, 정답 둘), slider 7 cue·scale·why·example·exKo(데운 병을 가져오는 사람은 학습자), 10.3 decoy(「…right now」는 ko와 사실상 같음),
         2.4 오답①(확인한 뒤 주입을 조건절로만 바꿈, 정답 둘), 0.0 오답①(정답 전체에 「수술마다」만 덧붙임)
  LOW    2.1·0.5·0.2·1.3·5.1 decoy, 9.2 빈칸 loudly → twice, 5.2 오답①(「도」), 5.2 빈칸 busy → awake, 9.5 오답②(「이불」 어간 상한·가온 준비의 예),
         order 5 줄 3 ko·줄 4 en·ko(3↔4 교환), 0.1·3.1 빈칸(소리만 닮음)
  NIT    order 1 줄 1 `more heat`, swap 1 why 용어(「강제 온풍식 가온기」로 통일)
리뷰어 2(상황 11~20) — 받아들인 값(리뷰어 제안 그대로):
  HIGH   slider 19·swap 19 — 이미 곁에서 묻는 마취과 의사에게 「와 달라」(scale·cue·why 첫 문장·example·exKo, swap answer·notes·ko)
  MEDIUM slider 18 scale[2]·cue·exKo(`I need you here` → 다음 방법을 정해 달라), order 20 줄 2(`about that`), 20.3 오답①(메인 값 「아까부터」는 뜻이 갈리지 않음),
         20.3 빈칸을 high로(later·soon은 문법으로, today는 정답 둘), slider 20 scale[2](「가온 끄기」를 오답 칸에서 뺌)과 why, 19.0 오답①(메인 값 「부정맥」은 참이고 경고를 낮춤),
         19.0·14.1 decoy, 17.4 오답 둘(「~도」가 오답에만), order 15 줄 1(새 tagline에 답하게)·줄 3(B 값으로 — `Whatever`가 약까지 포함),
         order 16 줄 1(`this arrhythmia`를 아무도 말한 적 없음), slider 16 scale[1](칸 0과 칸 1이 둘 다 cue에 맞음), order 17 줄 4·why(3↔4 교환)
  LOW    17.4 빈칸, order 18 줄 1, swap 18 notes·ko, order 19 줄 1, 11.3 decoy, 15.3 en `seems worse`(간호사가 의사에게 하는 응고 단정을 낮춤 — 비keyPhrase),
         slider 20 cue(원인 단정 「가온이 지나쳐」를 뺌), slider 20 why 끝 문장(「계속 오르면」보다 먼저 알림)
  NIT    slider 15 why 「와 달라는」 → 「봐 달라는」, order 13 줄 3 note 「온풍」 → 「가온」
메인 세션이 쓴 값(리뷰어 제안과 다름 → Opus 재확인):
  20.1 오답① — 리뷰어가 값을 내지 못함(후보 「…멈춥시다」는 이 장면에서 바른 행동이라 정답 둘). 리뷰어가 마지막으로 든 길(「~뒤」 없는 사실문, ②와 다른 말)로
         「체온은 서서히 내려가요.」
  slider 18 why 둘째 문장 — 리뷰어는 「본 것과 함께 다음 방법을 정해 달라는 요청까지 말해야…」까지만 줌 → 끝을 「마취과가 바로 판단할 수 있어요」로
  order 16 줄 1 ko — 리뷰어 값에 en의 `this arrhythmia`가 빠짐 → 「…낮은 체온이 이 부정맥의 원인일 수 있어요」
  order 19 줄 1 ko — 리뷰어가 en만 줌 → 「맥박이 느려서 도움을 부르고 있어요 — 심정지 위험이 높아요」
  6.2 오답①·2.4 오답① — 리뷰어 값을 넣으면 오답 둘 다 정답보다 길어 「오답 하나는 정답 길이 이하」를 어김 → 「15분마다 알림을 맞출게요.」(「울리게」를 뺌),
         「수액 온도는 가온기 화면에 나와요.」(표시창 → 화면)
  order 18 why 첫 구절 — 줄 1이 「도움을 요청」에서 「도움이 필요하다」로 바뀐 데 맞춰 「도움을 부르고」 → 「도움을 청하고」
Opus 재확인(RECHECK-opus-b13.md) 반영: 20.1①(MEDIUM, 위 메인 값을 바꿈) 「마취 중 고체온은 위험해요.」, 15.2①(LOW) 「출혈 위험은 수술 종류마다 달라요.」
그대로 둔 것:
  0.3 오답②(LOW, B 통과 값) — 리뷰어 값 「지금 바로 체온 화면을 켤게요」는 지금 값을 보는 길이라 차트(적힌 값)보다 정답에 더 가까움
  17.4 오답①의 같은 모양 — 리뷰어도 조건만 적고 값을 내지 못함(「~도」만 뺌, 재확인 통과). 15.2①은 재확인에서 사실문으로 바꿈(위)
  goals 20[0] 「마취과에 알린다」를 가르치는 문장 낱장이 없음, 12.0·12.1·16.2·order 19 줄 4의 말하는 방향 — 오너 확인(검토 요약 「정할 것」)
  20.0 `We've overshot`(오너가 유지를 고름), order 19 줄 3 `next to the bed`(B 값), 19.2 오답②(NIT), 11.2 빈칸(NIT)
"""
import io, os, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump

T = 'or-hypothermia'
P = os.path.join(HERE, f'{T}.yaml')
d = load(P)
S = d['situations']


def s(i, j, en_head):
    x = S[i]['sentences'][j]
    assert x['en'].startswith(en_head), (i, j, x['en'])
    return x


def setv(x, key, old, new):
    if x[key] == new:
        return
    assert x[key] in (old if isinstance(old, tuple) else (old,)), (key, x[key])
    x[key] = new


def dk(x, k, old, new):
    if x['distractorsKo'][k] == new:
        return
    assert x['distractorsKo'][k] in (old if isinstance(old, tuple) else (old,)), (x['en'], k, x['distractorsKo'][k])
    x['distractorsKo'][k] = new


def blank(x, swap):
    """빈칸 오답만 제자리에서 바꾼다(정답 자리는 그대로)."""
    opts = x['blank']['options']
    for o in opts:
        if o['en'] in swap:
            o['en'] = swap[o['en']]
    got = [o['en'] for o in opts]
    assert x['blank']['answer'] in got and set(swap.values()) <= set(got) and not set(swap) & set(got), (x['en'], got)


def nu(i, kind):
    n = [n for n in S[i]['nuance'] if n['kind'] == kind]
    assert len(n) == 1, (i, kind)
    return n[0]


def line(oi, li, old_en, new):
    l = S[oi]['order']['lines'][li]
    if l['en'] == new.get('en', old_en) and all(l.get(k) == v for k, v in new.items()):
        return
    assert l['en'] in (old_en, new.get('en', old_en)), (oi, li, l['en'])
    l.update(new)


def scale(n, k, old, new):
    if n['scale'][k] == new:
        return
    assert n['scale'][k] == old, (n['cue'], k, n['scale'][k])
    n['scale'][k] = new


def swap_answer(n, old, new, note, ko):
    if n['answer'] != new:
        assert n['answer'] == old and old in n['options'] and old in n['notes'], n['answer']
        n['options'] = [new if o == old else o for o in n['options']]
        n['notes'] = {(new if k == old else k): v for k, v in n['notes'].items()}
        n['answer'] = new
    n['notes'][new] = note
    n['ko'] = ko


CH_ENT = []

# ======== 리뷰어 1(상황 0~10)
# ---- MEDIUM
x = s(5, 3, 'Your temperature reads normal')
blank(x, {'high': 'borderline'})
dk(x, 0, '재 보니 체온은 조금 낮지만, 그래도 따뜻하게 해 드릴게요.', '재 보니 체온은 정상이지만, 그래도 의사 선생님께 알려 둘게요.')

dk(s(6, 2, "I'll trend her temperature"), 0, ('15분마다 체온 차트를 열게요.', '15분마다 울리게 알림을 맞출게요.'), '15분마다 알림을 맞출게요.')  # 리뷰어 값은 오답 둘 다 정답보다 김 → 「울리게」를 뺌(메인)

n = nu(7, 'slider')
setv(n, 'cue', '간호사 → 스크럽테크: 스크럽테크가 세척액 병을 더 열어 달라고 한다. 필드에 먼저 올라간 병도 데운 것인지 흐름을 끊지 않고 가볍게 묻는다.',
     '간호사 → 스크럽테크: 스크럽테크가 세척액 병을 열어 달라고 한다. 데운 병으로 가져오겠다고 흐름을 끊지 않게 가볍게 알린다.')
scale(n, 0, 'Are the irrigation bottles warmed already?', 'Let me get you warmed bottles first.')
scale(n, 1, 'Please warm the irrigation bottles before use.', 'Hold on, I have to get warmed ones.')
scale(n, 2, 'Warm every bottle before it touches the field.', 'Nothing gets opened until I say so.')
setv(n, 'why', "상대가 이미 병을 다루는 중이면 '이미 데웠나요?'가 부담이 적고 확인도 남아요. 처음부터 지시하듯 말하면 하던 일을 끊어요. 가온 방법은 기관 정책과 제조사 사용 설명을 따라요.",
     '셋 다 데운 병을 쓰겠다는 뜻은 같고 말의 세기만 달라요. 부탁받은 병을 데운 것으로 가져오겠다고 가볍게 알리면 상대의 흐름이 끊기지 않아요. 퉁명스럽게 기다리라고 하거나 내 허락 없이는 못 연다고 하면 협조가 깨져요. 가온 방법은 기관 정책과 제조사 사용 설명을 따라요.')
setv(n, 'example', 'Are the irrigation bottles warmed already?', 'Let me get you warmed bottles first.')
setv(n, 'exKo', '세척액 병은 이미 데워졌나요?', '먼저 데운 병으로 가져다드릴게요.')

setv(s(10, 3, "Let's run the blood"), 'decoy', 'right now', "Let's run the saline")
dk(s(2, 4, "I'll check the fluid temperature"), 0, ('수액 온도를 확인하면 주입할게요.', '수액 온도는 가온기 표시창에 나와요.'), '수액 온도는 가온기 화면에 나와요.')  # 리뷰어 값은 오답 둘 다 정답보다 김 → 표시창을 화면으로(메인)
dk(s(0, 0, "Let's monitor her core"), 0, '수술마다 심부 체온을 지속적으로 감시합시다.', '심부 체온 탐침을 먼저 연결합시다.')

# ---- LOW
setv(s(2, 1, 'Cold fluids drop'), 'decoy', 'over time', 'the room temperature')
setv(s(0, 5, "I'll flag it to the team"), 'decoy', 'politely', 'the reading keeps jumping')
setv(s(0, 2, 'Keeping her normothermic'), 'decoy', 'the risk', 'the hard part')
setv(s(1, 3, "Let's cover her quickly"), 'decoy', 'with the warm one', 'any paperwork')
setv(s(5, 1, "I'll get you a warm blanket"), 'decoy', 'from the cart', 'a warm towel')
blank(s(9, 2, "Let's pre-warm him early"), {'loudly': 'twice'})
x = s(5, 2, "We'll work to keep you warm")
dk(x, 0, '수술 동안 보호자분도 편안하시도록 힘쓸게요.', '수술 동안 보호자분이 편안하시도록 힘쓸게요.')
blank(x, {'busy': 'awake'})
dk(s(9, 5, "I'll make sure the warming"), 1, '환자가 도착하기 전에 가온용 이불을 입구 옆에 놓아 둘게요.', '환자가 도착하기 전에 이송 침대 자리를 비워 둘게요.')
line(5, 2, "With that on, we'll work to keep you warm and comfortable during surgery.", {'ko': '그걸 덮으신 채로, 수술 동안에도 따뜻하시도록 힘쓸게요'})
line(5, 3, "I'll come check on you again soon.", {'en': "Before then, I'll come check on you again.", 'ko': '그 전에 다시 와서 확인할게요'})
blank(s(0, 1, "I'll watch for any downward"), {'inward': 'stable', 'forward': 'flat'})
blank(s(3, 1, 'A warmer room reduces'), {'hearing': 'fluid', 'speech': 'weight'})

# ---- NIT
line(1, 0, "Let's get the blanket over her before she loses heat.", {'en': "Let's get the blanket over her before she loses more heat."})
n = nu(1, 'swap')
setv(n, 'why', '강제공기 가온기는 호스를 전용 담요에 연결해 써요. 호스로 바로 불지 않고, 차가워질 때까지 기다리지도 않아요.',
     '강제 온풍식 가온기는 호스를 전용 담요에 연결해 써요. 호스로 바로 불지 않고, 차가워질 때까지 기다리지도 않아요.')

# ======== 리뷰어 2(상황 11~20)
# ---- HIGH 19 — tagline에서 마취과 의사가 이미 머리 쪽(환자 곁)에서 묻는다
n = nu(19, 'slider')
setv(n, 'cue', '간호사 → 마취과 의사: 환자의 체온이 아주 낮고 심박이 느려졌다. 머리 쪽에서 모니터를 보던 마취과 의사에게 위급함을 알리고 바로 환자 곁으로 와 달라고 한다.',
     '간호사 → 마취과 의사: 머리 쪽에서 30도를 본 마취과 의사가 환자 쪽에서 무엇이 보이는지 묻는다. 본 것을 알리고 위급하다는 것을 분명히 전한다.')
scale(n, 1, "Come now — she's very cold and her heart rate is slow.", "She's very cold and her heart rate is slow — this can't wait.")
W19A = '심한 저체온에서 심박이 느리면 마취과를 바로 불러야 해요. '
W19B = '심한 저체온에서 심박이 느리면 본 것과 위급함을 바로 분명히 전해야 해요. '
if n['why'].startswith(W19A):
    n['why'] = W19B + n['why'][len(W19A):]
assert n['why'].startswith(W19B), n['why']
setv(n, 'example', "Come now — she's very cold and her heart rate is slow.", "She's very cold and her heart rate is slow — this can't wait.")
setv(n, 'exKo', '지금 와 주세요 — 체온이 아주 낮고 심박이 느려요.', '체온이 아주 낮고 심박이 느려요 — 지체할 수 없어요.')
swap_answer(nu(19, 'swap'), "She's very cold and her heart rate is slow — please come now.",
            "She's very cold and her heart rate is slow — tell me what you need.",
            '보인 두 가지를 짧게 알리고 지시를 청해서 마취과가 지휘를 맡는다.',
            '체온이 아주 낮고 심박이 느려요 — 필요한 것을 말씀해 주세요')

# ---- MEDIUM
n = nu(18, 'slider')
scale(n, 2, 'Her temp keeps dropping despite everything — I need you here.', 'Her temp keeps dropping despite everything — I need your call on next steps.')
setv(n, 'cue', '간호사 → 마취과 의사: 최대한 가온하는데도 체온이 계속 떨어진다. 방금 돌아온 마취과 의사에게 침상 곁으로 와서 봐 달라고 요청한다.',
     '간호사 → 마취과 의사: 최대한 가온하는데도 체온이 계속 떨어진다. 방금 돌아온 마취과 의사가 체온을 묻는다. 본 것을 알리고 다음 방법을 정해 달라고 분명히 요청한다.')
setv(n, 'why', '가온을 할 수 있는 만큼 하는데도 떨어지면 원인과 다음 방법은 마취과가 정해요. 본 것과 함께 와 달라는 요청까지 말해야 마취과가 원인을 찾고 다음 방법을 정해요.',
     '가온을 할 수 있는 만큼 하는데도 떨어지면 원인과 다음 방법은 마취과가 정해요. 본 것과 함께 다음 방법을 정해 달라는 요청까지 말해야 마취과가 바로 판단할 수 있어요.')
setv(n, 'example', 'Her temp keeps dropping despite everything — I need you here.', 'Her temp keeps dropping despite everything — I need your call on next steps.')
setv(n, 'exKo', '할 수 있는 건 다 하는데 체온이 계속 떨어져요 — 와 주세요.', '할 수 있는 건 다 하는데 체온이 계속 떨어져요 — 다음 방법을 정해 주세요.')

line(20, 1, "I'm letting anesthesia know right now.", {'en': "I'm letting anesthesia know about that right now.", 'ko': '그걸 지금 바로 마취과에 알리고 있어요'})

x = s(20, 1, "Let's reduce the active warming")
dk(x, 0, ('가온을 줄인 뒤 다시 잽시다.', '체온은 서서히 내려가요.'), '마취 중 고체온은 위험해요.')  # Opus 재확인 MEDIUM — 메인 값 「체온은 서서히 내려가요」는 오르는 장면에서 방향을 뒤집고 안심시킴
# Opus 재확인 LOW — 15.2①은 정답에 한 단계를 더한 말(「~ㄴ 뒤」 표지). 위기 알림이라 같은 모양을 찾지 못해 사실문으로
dk(s(15, 2, "I'll alert the team about the bleeding risk"), 0, '출혈 위험을 알린 뒤 기록할게요.', '출혈 위험은 수술 종류마다 달라요.')

x = s(20, 3, 'Her temperature is way too high')
dk(x, 0, '체온이 아까부터 너무 높으니 가온을 늦춥시다.', '체온이 지금 빠르게 오르니 가온을 늦춥시다.')
NEW_B203 = {'answer': 'high', 'options': [{'en': 'steady'}, {'en': 'high'}, {'en': 'normal'}, {'en': 'stable'}]}
assert x['blank'] in ({'answer': 'now', 'options': [{'en': 'later'}, {'en': 'now'}, {'en': 'soon'}, {'en': 'today'}]}, NEW_B203), x['blank']
x['blank'] = NEW_B203

n = nu(20, 'slider')
scale(n, 2, 'Stop all warming and uncover her completely!', 'Rip all the covers off and pack her in ice right now!')
setv(n, 'why', '높게 오르는 체온에는 가온을 줄이거나 끄고 계속 지켜보는 것이 간호사가 할 수 있는 대응이에요. 누가 그랬냐고 따지면 팀이 위축되고, 모두 벗기면 노출된 채 체온이 반대로 떨어질 수 있어요. 마취 중에 체온이 계속 오르면 마취과에도 수치와 추세를 알려요.',
     '높게 오르는 체온에는 가온을 줄이거나 끄고 계속 지켜보는 것이 간호사가 할 수 있는 대응이에요. 누가 그랬냐고 따지면 팀이 위축돼요. 얼음으로 급히 식히는 것은 마취과가 정할 일이고, 모두 벗기면 환자가 노출돼요. 마취 중에는 마취과에도 수치와 추세를 바로 알려요.')
setv(n, 'cue', '간호사 → 순회간호사: 가온이 지나쳐 체온이 높게 오르고 있다. 가온을 줄이자고 가볍게 말하고 계속 지켜본다.',
     '간호사 → 순회간호사: 가온 중 체온이 높게 오르고 있다. 가온을 줄이자고 가볍게 말하고 계속 지켜본다.')

x = s(19, 0, "She's at high risk")
dk(x, 0, '저체온성 부정맥 위험이 높아요.', '저산소성 심정지 위험이 높아요.')
setv(x, 'decoy', 'a minor rash', 'a pressure injury')
setv(s(14, 1, 'Normothermia lowers'), 'decoy', 'infection for adults', 'the room temperature')

x = s(17, 4, "I'll watch his saturation")
dk(x, 0, '산소포화도를 면밀히 지켜보고 체온도 다시 잴게요.', '산소포화도를 면밀히 지켜보고 체온을 다시 잴게요.')
dk(x, 1, '산소포화도를 면밀히 지켜보고 센서 위치도 확인할게요.', '산소포화도를 면밀히 지켜보고 센서 위치를 확인할게요.')
blank(x, {'samples': 'visitors', 'photos': 'transport', 'reports': 'discharge'})

line(15, 2, "Whatever you order, I'll run it through the warmer.", {'en': "Any products you order, I'll run through the warmer.", 'ko': '지시하시는 제제는 모두 가온기를 거치게 할게요'})
line(15, 0, "I'll alert the team about the bleeding risk.", {'en': "She's oozing more, so I'll alert the team about the bleeding risk.", 'ko': '피가 더 스며 나와서 출혈 위험을 팀에 알릴게요'})
line(16, 0, 'Her low temperature could be causing this arrhythmia.',
     {'en': 'Her rhythm just changed — her low temperature could be causing this arrhythmia.', 'ko': '리듬이 방금 바뀌었어요 — 낮은 체온이 이 부정맥의 원인일 수 있어요'})
scale(nu(16, 'slider'), 1, "Her rhythm is irregular and she's cooling.", "Her rhythm is irregular — I think it's the cold.")
line(17, 3, "Once the orders are in, I'll reassess his shivering and chart it.",
     {'en': "With all of that going, I'll ask for orders and reassess his shivering.", 'ko': '그렇게 하면서 처방을 요청하고 떨림을 다시 평가할게요'})
o = S[17]['order']
setv(o, 'why', '도움을 부르고, 데우고, 산소와 포화도를 보고, 지시가 나오면 다시 평가하는 순서예요. 줄마다 앞 줄을 가리키는 말이 이어져요.',
     '도움을 부르고, 데우고, 산소와 포화도를 보고, 처방을 요청하며 다시 평가하는 순서예요. 줄마다 앞 줄을 가리키는 말이 이어져요.')

# ---- LOW
line(18, 0, "Despite maximal warming, her temp keeps falling, so I'm calling for help.",
     {'en': 'Despite maximal warming, her temp keeps falling, so I need your help.', 'ko': '최대한 가온해도 떨어져서 도움이 필요해요'})
o = S[18]['order']
setv(o, 'why', '도움을 부르고, 원인을 찾아야 한다고 말하고, 상급 방법의 가능성을 말하고, 가온을 이어 가며 체온을 확인하는 순서예요.',
     '도움을 청하고, 원인을 찾아야 한다고 말하고, 상급 방법의 가능성을 말하고, 가온을 이어 가며 체온을 확인하는 순서예요.')
n = nu(18, 'swap')
A18 = 'Her temp keeps dropping despite warming — I need you to look at her.'
setv(n['notes'], A18, '한 일과 본 것을 알리고 와 달라고 요청한다.', '한 일과 본 것을 알리고 직접 봐 달라고 요청한다.')
setv(n, 'ko', '가온해도 체온이 계속 떨어져요 — 와서 봐 주세요', '가온해도 체온이 계속 떨어져요 — 직접 봐 주세요')
line(19, 0, "I'm calling for help now — she's at high risk for a hypothermic arrest.",
     {'en': "Her pulse is slow, so I'm calling for help — she's at high risk for arrest.", 'ko': '맥박이 느려서 도움을 부르고 있어요 — 심정지 위험이 높아요'})
setv(s(11, 3, "I'll keep monitoring until"), 'decoy', 'on the wall', 'the case ends')

# 15.3 — 15.0을 `may be`로 낮춘 뒤 마취과 의사에게 하는 유일한 단정(비keyPhrase)
x = s(15, 3, 'Her coagulation ')
setv(x, 'en', "Her coagulation is worse now that she's cold.", "Her coagulation seems worse now that she's cold.")
OLD_CH = ['Her coagulation', 'is worse', "now that she's cold", '.']
NEW_CH = ['Her coagulation', 'seems worse', "now that she's cold", '.']
assert x['chunks'] in (OLD_CH, NEW_CH), x['chunks']
x['chunks'] = NEW_CH
setv(x, 'ko', '체온이 떨어져서 응고 기능이 더 나빠졌어요.', '체온이 떨어져서 응고 기능이 더 나빠진 것 같아요.')
dk(x, 0, '체온이 떨어져서 맥박도 느려졌어요.', '체온이 떨어져서 맥박도 느려진 것 같아요.')
dk(x, 1, '체온이 떨어져서 출혈이 더 늘었어요.', '체온이 떨어져서 출혈이 더 는 것 같아요.')
setv(x, 'why', 'now that 절이 변화의 이유를 짧게 붙여요. worse가 지금 상태가 나빠졌다는 결과를 알려요.',
     'now that 절이 변화의 이유를 짧게 붙여요. seems worse로 단정하지 않고 나빠진 것 같다고 알려요.')
CH_ENT.append({'kind': 'sentence', 'situation': S[15]['title'], 'index': 3, 'fields': ['en', 'ko', 'chunks'],
               'why': '15.0을 may be로 낮춘 뒤 간호사가 마취과 의사에게 하는 유일한 응고 단정 → is worse를 seems worse로(독립 리뷰 LOW)'})

n = nu(20, 'slider')  # 위에서 고친 cue 말고 더 바꿀 것 없음
# ---- NIT
n = nu(15, 'slider')
if '와 달라는 요청' in n['why']:
    n['why'] = n['why'].replace('와 달라는 요청', '봐 달라는 요청')
assert '봐 달라는 요청' in n['why'] and '와 달라는' not in n['why']
l = S[13]['order']['lines'][2]
assert l['en'] == "With that covered, I'll keep the forced-air warmer maximized."
setv(l, 'note', '온풍', '가온')

dump(d, P)
raw = io.open(P, encoding='utf-8').read()
for gone in ('I need you here', 'Come now — ', 'please come now.', 'Stop all warming', '가온을 줄인 뒤', '아까부터 너무', 'a minor rash', 'infection for adults',
             'Whatever you order', '체온 차트를 열게요.\n'):
    if gone == '체온 차트를 열게요.\n':
        continue  # 0.3②는 그대로 둔다
    assert gone not in raw, gone

# changes(V16) — kp 스크립트의 append_changes는 MARK 꼬리를 떼므로 따로 표시해 이어 붙인다.
TAG = '독립 리뷰 반영(2026-12-08, 묶음 13)'
CH = os.path.join(HERE, f'changes-{T}.yaml')
raw = io.open(CH, encoding='utf-8').read()
if TAG in raw:  # 지난번 반영 꼬리(맨 끝에 붙임)를 떼고 다시 적는다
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
