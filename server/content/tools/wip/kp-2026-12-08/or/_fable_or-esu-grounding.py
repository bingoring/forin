# -*- coding: utf-8 -*-
"""독립 리뷰(Fable, REVIEW-fable-or-esu-grounding-1.md·-2.md) 반영 — kp_or-esu-grounding.py 다음에 돌린다(다시 돌려도 같음).

리뷰어 1(상황 0~10) — 받아들인 값(리뷰어 제안 그대로):
  MEDIUM 1.3 오답②(메인 값 「…같이 바꾸시죠」는 확인을 빼고 출력 변경을 제안 → 사실문), 3.5 빈칸 failed → delayed(새 tagline에서 정답 둘),
         slider 3 scale[2]·why(이상이 의심되는 기기를 쓰지 않는 것은 지나친 말이 아님), 5.4 오답①(정답 + 시점, 정답 둘), 6.1 빈칸 joint·tooth → nerve·gland,
         10.4 빈칸을 drape로 옮김(wide·clean·quiet는 time과 붙지 않음), 「동사+ㄹ+명사」 앞 단계 꼴 넷(2.3①·4.5①·9.2①·10.2①),
         정답이 해요체인데 사실문 오답만 합쇼체(6.2②·7.0②·7.2①·8.5②·10.1②·5.1②는 리뷰어 값, 6.1①은 어미만)
  LOW    order 5 줄 2·order 1 줄 4·why, slider 1 `he` → `she`, 1.4②, decoy 1.2·9.0·3.4, 9.2②, 1.0①, 10.0②, 5.2②, 4.4 en `make them catch fire`와 order 4 줄 1
         (불이 붙는 것은 수술포 — 단어 w-catch·w-fire 예문 연쇄), order 9 줄 2(1↔2 교환)
  NIT    1.1 decoy `hand it back`
리뷰어 2(상황 11~20) — 받아들인 값(리뷰어 제안 그대로):
  MEDIUM 19.5②(「감지 기능」 → 빈맥 감지, 해요체), 15.3①(정답 + 「넓다」), 15.4②(처치와 처치 물품이 갈리지 않음), 16.2 오답 둘(같은 질문의 말 바꾸기),
         order 11 줄 1·why(「아직 안 고름」과 줄 2의 「이미 고름」이 부딪힘)
  LOW    해요체 9칸(14.4①·15.1①·15.5②·17.4①·18.0②·18.5②·19.2②·20.5②, 19.5②는 위), order 20 줄 3, 19.3 en `has therapy been disabled?`와 v46 필드 전부
         (19.1과 같은 질문 되풀이 — 단어 w-disable·w-therapy 예문 연쇄), 13.5①·20.4②·20.1②, 18.5 why(내부 문장 번호), 빈칸 17.5·15.0·11.5·16.4·17.1·15.2·13.2(메인 값 gloves)·
         20.2(메인 값 reprint), decoy 11.5·15.2·18.3
  NIT    19.1① 어순, 19.0 빈칸 oval → elective
  오너 확인으로 적었지만 keyPhrase en·seed가 아니어서 받아들인 것: order 17 줄 3 `While the oxygen comes down, …`(2↔3 교환), order 17 why
메인 세션이 쓴 값(리뷰어 제안과 다름 → Opus 재확인):
  18.2② — 리뷰어 값 「접촉이 좁으면 열이 한곳에 몰려요.」는 오답 전용 「~면」을 늘리고 오답 둘 다 정답보다 김 → 「접촉이 좁을수록 열이 몰려요.」
  13.3② — 리뷰어 값 「체모가 많으면 …」은 「~면」을 늘리고, 「가장자리」는 어간 「가장」을 6회로 만듦 → 「체모가 많은 피부에는 패드가 들뜨기 쉽습니다.」
  17.1 decoy — 리뷰어 2의 `the foot pedal`은 리뷰어 1이 3.4에 낸 값과 겹치고, 화재 장면에서 발판을 치우는 말은 그럴듯해 보임 → `the suction canister`
  7.1 decoy — 리뷰어 1이 안전한 값을 내지 못함(반대말만 피하라고 함) → `and trip the alarm`
  7.1② — 리뷰어 1이 참인 사실문으로 다시 쓰라고 함 → 「금속 이식물의 위치는 환자 기록으로 확인합니다.」
  14.4① 어미 — 「발라져 있어요」는 어간 「있어」가 상한을 넘김 → 「패드 접착면에는 젤이 발려 나와요.」
  6.2② — 리뷰어 값 「붙이는 접지 패드는…」은 오답 둘 다 정답보다 김 → 「붙이는 패드는 한 번 쓰고 버려요.」
  16.2② — 리뷰어 값의 「설정돼 있어요」는 7.0②와 합쳐 어간 「있어」가 6회 → 「자석 반응은 장치마다 다르게 설정돼요.」
  19.3② — 새 정답(19자)보다 오답 둘 다 길어짐 → 지금 값에서 「잘못」을 뺀 「ICD는 소작 전기를 심장 신호로 읽곤 해요.」
Opus 재확인(RECHECK-opus-b13.md) 반영: 18.2②(LOW, 위 메인 값의 「~ㄹ수록」도 오답 전용) 「좁은 접촉면에는 열이 몰려요.」, 「~ㄹ + 명사」 다섯 칸(LOW) 5.1①·6.2①·7.5①·8.3①·10.5②
  범위 밖 메모: 4.3① 「팁에 묻은 찌꺼기를 자주 닦으세요.」(오답 둘 다 정답보다 길던 것, 오답 전용 「~기 전에」도 뺌, 메인 값)
그대로 둔 것:
  17.0②(LOW) — 리뷰어 값 「…알코올이 마르기 전에 커집니다」는 오답 전용 「~기 전에」를 늘림. 지금 값은 사실이고 17.3②와 겹치는 정도
  (5.1·6.2①·7.5·8.3·10.5의 「~ㄹ + 명사」 앞 단계 꼴은 리뷰어가 대안을 내지 못해 두었다가 재확인 값으로 바꿈(위). 범위 밖 12회는 일괄 정비)
  15.3 빈칸을 site로 옮기기(NIT), 13.1 빈칸(NIT), w-grab ko(NIT), 3.2·9.2 decoy(NIT), seed 4·5 brief의 영어(NIT — 독립 리뷰 뒤 seed는 바꾸지 않음, 후속)
  오너 확인(검토 요약 「정할 것」): 17.3·17.4·goals 17[0]의 「끄세요·차단하세요」를 스크럽테크에게 하는 말, 12.0~12.2·19.2의 말하는 방향, goal 번호 17.2·17.5, tagline 20과 20.3의 전제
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


def newblank(x, old, new):
    assert x['blank'] in (old, new), (x['en'], x['blank'])
    x['blank'] = new


def B(answer, opts):
    return {'answer': answer, 'options': [{'en': o} for o in opts]}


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


CH_ENT = []

# ======== 리뷰어 1(상황 0~10)
# ---- MEDIUM
dk(s(1, 3, "Let's confirm your cut"), 1, '시작 전에 선생님 절개·응고 설정을 같이 바꾸시죠.', '절개·응고 설정은 본체 화면에 숫자로 나와요.')
blank(s(3, 5, "I'll document that the unit"), {'failed': 'delayed'})

n = nu(3, 'slider')
scale(n, 2, "Nobody is to use this unit until it's been tested.", 'You need to test this unit before anything else.')
W3A = "'지금 당장'은 급하지 않은 점검에 재촉이 되고, '아무도 쓰지 말라'는 담당자에게 명령하는 말이에요. 쓸지 말지는 기관 지침과 담당자 판단을 따라요."
W3B = "'지금 당장'은 급하지 않은 점검에 재촉이 되고, '다른 일보다 먼저 하라'는 담당자의 일 순서까지 정하는 말이에요. 이상이 의심되는 기기는 점검이 끝날 때까지 쓰지 않고, 기관 지침대로 표시해 둬요."
if W3A in n['why']:
    n['why'] = n['why'].replace(W3A, W3B)
assert n['why'].endswith(W3B), n['why']

dk(s(5, 4, 'The nozzle should sit'), 0, '흡인구는 연기가 올라오기 전부터 그 자리에 있어야 해요.', '흡인구는 집도의 손이 닿는 바로 그 자리에 있어야 해요.')
blank(s(6, 1, 'Avoid bone'), {'joint': 'nerve', 'tooth': 'gland'})
newblank(s(10, 4, 'Give the prep enough time'), B('enough', ['enough', 'wide', 'clean', 'quiet']), B('drape', ['drape', 'gown', 'scrub', 'chart']))

# 「동사+ㄹ+명사」 앞 단계 꼴(오답에만 16칸) 가운데 리뷰어가 값을 낸 넷
dk(s(2, 3, 'Run your hand around'), 0, '들뜸을 확인할 가장자리 주변을 정리하세요.', '패드 가장자리 주변을 깨끗이 정리해 두세요.')
dk(s(4, 5, "Let's holster it"), 0, '홀스터에 넣을 선을 매번 정리합시다.', '홀스터 옆의 선을 매번 정리합시다.')
dk(s(9, 2, 'Confirm full skin contact'), 0, '밀착을 확인할 작은 부위에 조명을 맞추세요.', '작은 부위가 다 보이게 조명을 맞추세요.')
dk(s(10, 2, 'Let the alcohol prep'), 0, '말릴 소독제 옆의 거즈를 치우세요.', '소독제 옆의 젖은 거즈를 치우세요.')

# 정답이 해요체인데 사실문 오답만 합쇼체
dk(s(6, 2, 'Keep it as close'), 1, ('접지 패드는 한 번 쓰고 버립니다.', '붙이는 접지 패드는 한 번 쓰고 버려요.'), '붙이는 패드는 한 번 쓰고 버려요.')  # 리뷰어 값은 오답 둘 다 정답보다 김 → 「접지」를 뺌(메인)
dk(s(7, 0, 'Place the pad so current'), 1, '이식물은 수술 부위 근처에 있을 수 있습니다.', '이식물은 수술 부위 근처에 있을 수 있어요.')
dk(s(7, 2, 'Keep the return path'), 0, '돌아오는 전류는 패드를 통해 기계로 들어갑니다.', '돌아오는 전류는 패드를 통해 기계로 들어가요.')
dk(s(8, 5, 'Move the nozzle closer'), 1, '수술 연기에는 눈에 보이지 않는 입자도 들어 있습니다.', '수술 연기에는 눈에 보이지 않는 작은 입자도 섞여 나와요.')
dk(s(10, 1, 'Wick away'), 1, '드레이프 아래의 소독제는 잘 마르지 않습니다.', '드레이프 아래에서는 소독제가 잘 마르지 않아요.')
dk(s(5, 1, 'Keep the nozzle close'), 1, '흡인구는 연기를 빨아들입니다.', '흡인구는 연기를 빨아들여요.')
dk(s(6, 1, 'Avoid bone'), 0, '뼈 위는 평평한 면이 드물어 붙기 어렵습니다.', '뼈 위는 평평한 면이 드물어 붙기 어려워요.')

# ---- LOW
line(5, 1, 'The nozzle should sit right where the smoke rises.',
     {'en': "Once it's on, the nozzle should sit right where the smoke rises.", 'ko': '켜고 나면 흡인구는 연기가 올라오는 바로 그 자리에 있어야 해요'})
line(1, 3, 'With that confirmed, the lowest setting that still works is the safest.',
     {'en': "With that confirmed, we'll stay at the lowest setting that still works.", 'ko': '확인됐으니 효과가 나는 가장 낮은 설정으로 유지할게요'})
o = S[1]['order']
setv(o, 'why', '설정을 먼저 묻고, 설정한 값을 복창하고, 맞게 들었는지 확인받은 뒤, 효과가 나는 가장 낮은 설정이 가장 안전하다고 짚어요.',
     '설정을 먼저 묻고, 설정한 값을 복창하고, 맞게 들었는지 확인받은 뒤, 효과가 나는 가장 낮은 설정을 유지하겠다고 닫아요.')
scale(nu(1, 'slider'), 2, 'You did set it exactly how he said, right?', 'You did set it exactly how she said, right?')
dk(s(1, 4, 'The lowest setting that still works'), 1, '효과가 나는 가장 낮은 설정이 열이 가장 적게 납니다.', '효과가 나는 가장 낮은 설정이 열이 적게 납니다.')
setv(s(1, 2, 'Lowest effective setting'), 'decoy', 'the tray', 'the team')
setv(s(9, 0, 'An adult pad'), 'decoy', 'a cart', 'a thigh')
setv(s(3, 4, "We're good to go once"), 'decoy', 'the cart', 'the foot pedal')
dk(s(9, 2, 'Confirm full skin contact'), 1, '작은 부위일수록 크기가 작아야 해요.', '작은 부위일수록 가장자리가 쉽게 들떠요.')
dk(s(1, 0, 'What settings do you want'), 0, '절개와 응고 설정값을 적어 주시겠어요?', '절개와 응고 설정값을 평소대로 맞출까요?')
dk(s(10, 0, 'Wet skin under the pad'), 1, '패드 아래 젖은 피부는 밀착을 떨어뜨립니다.', '패드 아래 젖은 피부는 짓무름을 일으킬 수 있습니다.')
dk(s(5, 2, 'Surgical smoke is'), 1, '수술 연기는 마스크를 써도 흡입 위험 요소입니다.', '수술 연기는 실제 눈 자극 요소입니다.')
x = s(7, 1, 'Metal can concentrate')
setv(x, 'decoy', 'and cool tissue', 'and trip the alarm')  # 메인 값(재확인)
dk(x, 1, '금속 장신구도 전류를 모아 조직을 태울 수 있습니다.', '금속 이식물의 위치는 환자 기록으로 확인합니다.')  # 메인 값(재확인)
line(9, 1, 'Check her weight range before you grab a pad.',
     {'en': 'So check her weight range before you grab one.', 'ko': '그러니 패드를 집기 전에 체중 범위를 확인하세요'})

# 4.4 — 불이 붙는 것은 전극봉이 아니라 수술포(비keyPhrase, 단어 w-catch·w-fire 예문)
x = s(4, 4, 'A loose pencil on the drapes')
OLD44, NEW44 = 'A loose pencil on the drapes can catch fire.', 'A loose pencil on the drapes can make them catch fire.'
OLD44K, NEW44K = '수술포 위의 헐거운 전극봉은 불이 붙을 수 있어요.', '수술포 위의 헐거운 전극봉은 수술포에 불을 붙일 수 있어요.'
setv(x, 'en', OLD44, NEW44)
setv(x, 'ko', OLD44K, NEW44K)
OLD44C = ['A loose pencil', 'on the drapes', 'can catch', 'fire', '.']
NEW44C = ['A loose pencil', 'on the drapes', 'can make them', 'catch fire', '.']
assert x['chunks'] in (OLD44C, NEW44C), x['chunks']
x['chunks'] = NEW44C
setv(x, 'why', 'A loose pencil on the drapes가 위험이 생기는 조건이고 can catch fire가 결과예요. can은 반드시가 아니라 가능성을 말해요.',
     'A loose pencil on the drapes가 위험이 생기는 조건이고 can make them catch fire가 결과예요. them은 수술포를 가리키고, can은 반드시가 아니라 가능성을 말해요.')
for wid in ('w-catch', 'w-fire'):
    setv(W[wid], 'example', OLD44, NEW44)
    setv(W[wid], 'exKo', OLD44K, NEW44K)
    CH_ENT.append({'kind': 'word', 'id': wid, 'fields': ['example', 'exKo'], 'why': '예문 4.4의 en·ko를 고친 것에 맞춤'})
CH_ENT.append({'kind': 'sentence', 'situation': S[4]['title'], 'index': 4, 'fields': ['en', 'ko', 'chunks'],
               'why': '불이 붙는 것은 전극봉이 아니라 수술포 → can catch fire를 can make them catch fire로(독립 리뷰 LOW)'})
line(4, 0, 'A loose active pencil on the drapes can catch fire.',
     {'en': 'A loose active pencil on the drapes can make them catch fire.', 'ko': '수술포 위의 헐거운 활성 전극봉은 수술포에 불을 붙일 수 있어요'})

# ---- NIT
setv(s(1, 1, "I'll set it and read"), 'decoy', 'show it back', 'hand it back')

# ======== 리뷰어 2(상황 11~20)
# ---- MEDIUM
x = s(18, 2, 'Verify contact')
dk(x, 1, ('검증을 마친 선은 몸에서 떼세요.', '접촉이 좁을수록 열이 몰려요.'), '좁은 접촉면에는 열이 몰려요.')  # 리뷰어 값은 「~면」을 늘리고 길이 기준을 어김 → 메인 값의 「~ㄹ수록」도 오답 전용이라 Opus 재확인(LOW) 값
dk(s(19, 5, "I'll keep the magnet ready"), 1, '자석은 ICD의 감지 기능을 잠시 멈춥니다.', '자석은 대개 ICD의 빈맥 감지를 멈춰요.')
dk(s(15, 3, "There's a burn at the pad site"), 0, '패드 자리에 화상이 넓으니 지금 바로 멈춥시다.', '패드 자리가 뜨거우니 지금 바로 멈춥시다.')
dk(s(15, 4, "Let's document this and ask"), 1, '이걸 기록하고 상처 처치 물품은 집도의에게 물어봅시다.', '이걸 기록하고 수술 재개는 집도의에게 물어봅시다.')
x = s(16, 2, 'Anesthesia, do we need the magnet')
dk(x, 0, '마취과, 자석을 준비할지 알려 주시겠어요?', '마취과, 자석이 이 방에 준비되어 있을까요?')
dk(x, 1, ('마취과, 자석이 필요한지 판단해 주시겠어요?', '자석 반응은 장치마다 다르게 설정돼 있어요.'), '자석 반응은 장치마다 다르게 설정돼요.')  # 리뷰어 값의 「있어요」는 어간 「있어」 상한(7.0②와 합쳐 6) → 「설정돼요」(메인)
line(11, 0, "Let's ask the surgeon to choose the mode that fits this tissue.",
     {'en': "Hold the monopolar for a second — the mode is the surgeon's call.", 'ko': '단극은 잠깐만요 — 모드는 집도의가 정해요', 'note': '멈춤'})
o = S[11]['order']
O11A = '조직에 맞는 모드는 집도의에게 골라 달라고 먼저 말하고, '
O11B = '단극 준비를 잠깐 멈추고 모드는 집도의가 정한다고 말한 뒤, '
if o['why'].startswith(O11A):
    o['why'] = O11B + o['why'][len(O11A):]
assert o['why'].startswith(O11B), o['why']

# ---- LOW 해요체
dk(s(14, 4, "Don't press a lifted pad"), 0, '패드 접착면에는 젤이 발라져 있습니다.', '패드 접착면에는 젤이 발려 나와요.')  # 메인 값(「있어」 어간 상한)
dk(s(15, 1, 'Stop cautery and notify'), 0, '화상은 붙였던 곳에서 가장 잘 생깁니다.', '화상은 붙였던 곳에서 가장 잘 생겨요.')
dk(s(15, 5, "I'll file the incident report"), 1, '사건 보고서는 기관 절차에 따라 제출합니다.', '사건 보고서는 기관 절차에 따라 제출해요.')
if s(17, 4, 'Deactivate it now')['distractorsKo'][0] != '이런 위험은 시간이 갈수록 더 커져요.':  # 오너 결정 반영(_owner_or-esu-grounding.py)이 V20 때문에 「이런」을 더한 최종 값은 그대로
    dk(s(17, 4, 'Deactivate it now'), 0, '위험은 시간이 갈수록 커집니다.', '위험은 시간이 갈수록 더 커져요.')
dk(s(18, 0, 'The return electrode'), 1, '접지 전극은 케이블로 본체에 연결됩니다.', '접지 전극은 케이블로 본체에 연결돼요.')
dk(s(18, 5, 'Check the electrode reading'), 1, '수치는 연결이 나빠서 안 보입니다.', '수치는 연결이 나빠서 안 보여요.')
dk(s(19, 2, 'Keep external defib pads'), 1, '제세동 패드는 접지 패드와 다른 물건입니다.', '제세동 패드는 접지 패드와 다른 물건이에요.')
dk(s(20, 5, "I'll document the injury"), 1, '손상 기록은 기관 절차에 따라 남깁니다.', '손상 기록은 기관 절차에 따라 남겨요.')

# ---- LOW
line(20, 2, "Let's map the full area of injury.",
     {'en': "While we wait for the surgeon, let's map the full area of injury.", 'ko': '집도의를 기다리는 동안 손상 범위 전체를 그려 봅시다'})

# 19.3 — 19.1(정지할지·방법)과 같은 질문 되풀이 → 상태 확인으로(비keyPhrase, 단어 w-disable·w-therapy 예문)
x = s(19, 3, 'She has an ICD — ')
OLD193, NEW193 = 'She has an ICD — should we disable therapy before we use cautery?', 'She has an ICD — has therapy been disabled?'
OLD193K, NEW193K = 'ICD가 있는데, 소작 전에 치료 기능을 꺼야 할까요?', 'ICD가 있는데, 치료 기능은 꺼져 있나요?'
setv(x, 'en', OLD193, NEW193)
setv(x, 'ko', OLD193K, NEW193K)
NEW193C = ['She has an ICD', '— has therapy', 'been disabled', '?']
assert x['chunks'] in (['She has an ICD', '— should we disable', 'therapy', 'before we use', 'cautery', '?'], NEW193C), x['chunks']
x['chunks'] = NEW193C
assert x['words'] in (['w-icd', 'w-disable', 'w-therapy', 'w-cautery'], ['w-icd', 'w-disable', 'w-therapy'])
x['words'] = ['w-icd', 'w-disable', 'w-therapy']
setv(x, 'tag', '치료 해제', '해제 확인')
setv(x, 'why', 'She has an ICD가 이유이고 — should we disable therapy ...?는 하자고 정하지 않고 묻는 말이에요. before we use cautery가 소작을 쓰기 전이라는 시점이에요. 치료 기능을 끌지는 마취과와 장치 팀이 정해요.',
     'She has an ICD가 이유이고, has therapy been disabled?는 이미 꺼 두었는지 상태를 묻는 말이에요. 끌지와 방법은 마취과와 장치 팀이 정하니 간호사는 됐는지를 확인해요.')
dk(x, 0, 'ICD가 있는데, 소작 전에 치료 기능 정지가 차트에 적혀 있나요?', 'ICD가 있는데, 치료 기능을 끈 기록이 있나요?')
dk(x, 1, 'ICD는 소작 전기를 심장 신호로 잘못 읽곤 해요.', 'ICD는 소작 전기를 심장 신호로 읽곤 해요.')  # 새 정답(19자)보다 오답 둘 다 길어짐 → 「잘못」을 뺌(메인)
newblank(x, B('disable', ['rinse', 'disable', 'fold', 'charge']), B('disabled', ['recharged', 'disabled', 'upgraded', 'recalled']))
setv(x, 'decoy', 'suction', 'been charted')
for wid in ('w-disable', 'w-therapy'):
    setv(W[wid], 'example', OLD193, NEW193)
    setv(W[wid], 'exKo', OLD193K, NEW193K)
    CH_ENT.append({'kind': 'word', 'id': wid, 'fields': ['example', 'exKo'], 'why': '예문 19.3의 en·ko를 고친 것에 맞춤'})
CH_ENT.append({'kind': 'sentence', 'situation': S[19]['title'], 'index': 3, 'fields': ['en', 'ko', 'chunks', 'words'],
               'why': '19.1(정지할지·방법)과 같은 결정을 두 번 물음 → 이미 꺼 두었는지 묻는 has therapy been disabled?로, w-cautery는 19.0에 남음(독립 리뷰 LOW)'})

x = s(13, 3, "Let's clip the hair")
dk(x, 1, ('체모를 자르고 부위를 닦을 클리퍼와 거즈를 챙깁시다.', '체모가 많은 피부에서는 패드 가장자리가 들뜨기 쉽습니다.'), '체모가 많은 피부에는 패드가 들뜨기 쉽습니다.')  # 메인 값(재확인) — 리뷰어 값은 「~면」을 늘림, 「가장자리」는 어간 「가장」 상한
dk(s(13, 5, "Let's check the skin is ready"), 0, '피부 준비는 붙이기 전에 미리 끝냅니다.', '털이 남은 피부는 접촉이 고르지 않습니다.')
dk(s(20, 4, "Let's assess the full extent"), 1, '손상 범위를 평가하게 장갑을 낍시다.', '전기 손상은 보이는 범위보다 넓게 퍼지곤 합니다.')
dk(s(20, 1, "Let's map the full area"), 1, '그린 범위는 사진으로도 남깁시다.', '손상 범위 전체를 재어 봅시다.')
x = s(18, 5, 'Check the electrode reading')
setv(x, 'why', '18.2와 같은 틀로, 다시 켜기 전에 확인해야 한다는 순서를 못 박아요. reading은 기기가 보여 주는 값을 뜻해요.',
     'Verify contact before we reactivate.와 같은 틀로, 다시 켜기 전에 확인해야 한다는 순서를 못 박아요. reading은 기기가 보여 주는 값을 뜻해요.')
blank(s(17, 5, 'Keep saline within reach'), {'tray': 'bounds', 'limit': 'limits'})
blank(s(15, 0, 'I see a burn where'), {'gel': 'clip'})
x = s(11, 5, "Let's ask the surgeon to choose")
blank(x, {'heals': 'cools', 'hurts': 'numbs', 'stains': 'lifts'})
setv(x, 'decoy', 'this cable', 'to chart the mode')
blank(s(16, 4, "Let's alert the surgeon now"), {'spark': 'close', 'hum': 'transfer', 'glow': 'finish'})
x = s(17, 1, "I'll ask anesthesia to turn down")
blank(x, {'radio': 'warmer'})
setv(x, 'decoy', 'the fuel gauge', 'the suction canister')  # 메인 값(재확인) — 리뷰어 값 the foot pedal은 3.4와 겹침
x = s(15, 2, 'We need photos')
setv(x, 'decoy', 'and an incident invoice', 'and an inventory report')
blank(x, {'pagers': 'x-rays', 'bands': 'swabs', 'badges': 'splints'})
blank(s(13, 2, 'Good prep means'), {'gloves': 'bruises'})
blank(s(20, 2, 'Notify the surgeon, we may need'), {'reprint': 'retractor'})
setv(s(18, 3, 'The return pad failed'), 'decoy', 'the line', 'the clamp')

# ---- NIT
dk(s(19, 1, 'Should we suspend ICD therapy'), 0, '자석이나 프로그래밍으로 ICD 치료 기능 정지는 누가 할까요?', 'ICD 치료 기능 정지는 자석이나 프로그래밍으로 누가 할까요?')
blank(s(19, 0, 'Cautery could trigger'), {'oval': 'elective'})

# ---- 오너 확인으로 적었지만 받아들인 것: order 17 줄 3(2↔3 교환)
line(17, 2, "In case it ignites anyway, have saline ready — I'll grab the fire extinguisher.",
     {'en': "While the oxygen comes down, have saline ready — I'll grab the fire extinguisher.",
      'ko': '산소가 내려가는 동안 식염수를 준비해 두세요 — 소화기는 제가 가져올게요'})
o = S[17]['order']
if not o['why'].startswith('먼저 소작기 사용을 멈추게 하고, '):  # 오너 결정 반영(_owner_or-esu-grounding.py)이 첫 구절을 다시 바꾼 최종 값은 그대로 둔다
    setv(o, 'why', '먼저 소작기를 끄게 하고, 마취과에 산소를 줄여 달라고 하며 인화물을 치우게 하고, 그래도 불이 붙을 때를 대비해 식염수를 준비시키고 소화기를 가져와, 끝날 때까지 가까이 둬요.',
         '먼저 소작기를 끄게 하고, 마취과에 산소를 줄여 달라고 하며 인화물을 치우게 하고, 산소가 내려가는 동안 식염수를 준비시키고 소화기를 가져와, 끝날 때까지 가까이 둬요.')

# ======== Opus 재확인(RECHECK-opus-b13.md) LOW — 그대로 두었던 「~ㄹ + 명사」 앞 단계 꼴 다섯 칸을 표지 없는 앞 단계·곁일로
dk(s(5, 1, 'Keep the nozzle close'), 0, '가까이 둘 흡인구를 호스에 연결하세요.', '흡인구를 호스에 연결하세요.')
dk(s(6, 2, 'Keep it as close'), 0, '가까이 붙일 곳의 피부를 살피세요.', '부위 가까이의 피부를 살피세요.')
dk(s(7, 5, "Let's place it far enough"), 0, '충분히 먼 곳에 붙일 자리를 잡읍시다.', '인공 삽입물에서 먼 쪽 피부를 닦읍시다.')  # 지금 값은 정답과 거의 같은 행동
dk(s(8, 3, "Let's tighten up smoke capture"), 0, '연기 포집을 더 확실하게 할 호스를 고릅시다.', '발생원에서 연기 포집 상태를 봅시다.')
dk(s(10, 5, 'Check that the drapes are dry'), 1, '말랐는지 확인할 드레이프를 꺼내 오세요.', '마른 드레이프를 한 장 더 꺼내 오세요.')
# 재확인 범위 밖 메모 — 4.3은 반영 전부터 오답 둘 다 정답(18자)보다 김(21·21). 두 주제 전체를 세어 어긴 문장은 이것 하나 → ①을 줄이고 오답 전용 「~기 전에」를 뺌(메인 값)
dk(s(4, 3, "When it's not in use"), 0, ('홀스터에 넣기 전에 팁에 묻은 찌꺼기를 닦으세요.', '홀스터에 넣기 전에 팁을 닦으세요.'), '팁에 묻은 찌꺼기를 자주 닦으세요.')  # 오답 전용 「~기 전에」도 뺌

dump(d, P)
raw = io.open(P, encoding='utf-8').read()
for gone in ('should we disable therapy', 'can catch fire.', 'incident invoice', 'show it back', '같이 바꾸시죠', '들어갑니다', '감지 기능을 잠시', 'how he said'):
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
