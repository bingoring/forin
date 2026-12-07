"""독립 리뷰(Fable, REVIEW-fable-or-position-injury-1.md·-2.md) 반영 — kp_or-position-injury.py 결과 위에 돌린다(다시 돌려도 같음).
kp 스크립트는 처음 in-json에서만 다시 돌릴 수 있으니(seed 단계 assert), 반영은 이 스크립트만 다시 돌린다.

리뷰어 1(상황 0~10) — 받아들인 값(리뷰어 제안 그대로):
  MEDIUM 3.0 ko·오답 둘(keyPhrase ko — 학습자가 직접 눈을 보호했다는 말로 읽힘 → 상태 보고, 예문 단어 넷 exKo), 0.3 decoy(`on the draw sheet` 조립이
         지운 사실 오류를 되살림), 0.3 오답②(한쪽 손바닥 — 다른 팔 보호가 빠짐), 10.0 오답②(정답과 뜻이 겹침)
  LOW    3.2 decoy(재절단으로 확인 부위 눈 → 귀 조립이 새로 생김), 0.0 오답①(참인 목적이 아님), 3.3 오답①·6.3 오답②·0.2 오답①(사실이 아님),
         9.0 오답①(발꿈치 띄우기와 어긋남), slider 1 cue(새 tagline·1.1과 어긋남), 8.3·3.4·3.0·0.3 빈칸
  NIT    8.1 오답①(「시각」이 눈 장면에서 視覺으로 읽힘)
메인 세션이 쓴 값(리뷰어 제안과 다르거나 리뷰어가 값을 주지 않은 곳 → Opus 재확인):
  order 4 줄 2·3 ko와 why(en은 리뷰어 값 — 신규 순회간호사가 삽관 환자 머리를 받치지 않고 마취과에 들어 달라고 함, swap 4와 맞춤)
  order 3 줄 3 ko(en은 리뷰어 값 recheck), order 7 줄 2 en·ko(리뷰어 값 「줄 2 끝에 under them」을 문장에 맞춤)
그대로 둔 것:
  tagline 9(NIT, `for a long one`) — 오너가 승인한 seed. 장면(천골·발꿈치 욕창 위험)에 긴 수술 전제가 무리하지 않음
  order 1 줄 3 `Then`·줄 2 `please see it too`(NIT) — 줄 3은 `that side`로 이미 줄 2에 묶임
  8.2·2.0·7.0·10.2 빈칸, persona 5 시제, tagline 6·10 앞 절(NIT)
  확인 부위를 바꾸는 decoy·빈칸(2.1·9.0·9.3·9.4·0.2·7.4, 3.2·4.1·8.1·8.4·0.1·9.x)과 범위를 넓힌 오답 다섯 칸 — 리뷰어도 통과(검토 B 값, 조립이 ko와 다름)
오너 확인으로 넘김: keyPhrase 1.0 `The fibular head can compress the peroneal nerve.`(해부로는 신경이 비골두에 대어 눌림), 6.2·10.1 `lower`·`bring … down`
  (받침대를 매트 아래로 내린다는 말로도 읽힘). 정답만 표지 없는 행동문인 틀(행동문 37개 중 26개)은 기존 값 — 일괄 정비로.

리뷰어 2(상황 11~20) — 받아들인 값(리뷰어 제안 그대로):
  MEDIUM 주제 단위 「~면」 오답 줄이기 — 리뷰어가 값을 준 7칸만(11.3②·13.2②·14.2①·17.4②, 12.0②·14.1①·19.1②는 항목 제안으로), 18 → 11칸, 남은 11칸은 일괄 정비, 11.0①②, 11.3 빈칸(thin으로 옮김), 12.2①, 12.4①,
         order 13 줄 2 en·ko, 13.3②, 14.1①, 17.0①②, 18.2①·빈칸, 19.0①, 19.1②
  LOW    11.2(gown 유지 — drape는 주제 빈칸 오답 4회째)·11.4·12.3·12.4·13.0·13.1·13.4(circulation으로 옮김)·14.1·14.2·15.4·17.2·17.3(swollen으로 옮김)·
         17.4·18.1·18.2·19.0·19.3(skin으로 옮김)·20.2 빈칸, 13.1·17.2·18.1·20.2 decoy, 12.0①②, 12.1②, 13.4①, 14.0②·ko(swap 14 ko·w-offload exKo도),
         swap 14 오답(3인칭 → you), order 14 줄 2 en, 뉘앙스 13 「안전대」→「보호대」·slider 13 cue, 15.4①, order 15 줄 2, 17.3①, slider 17 exKo,
         18.0①, 18.3①, 18.4①, order 19 줄 3(Then 뺌), 19.4①, slider 20 cue, swap 20 who, 20.1②
  NIT    order 18 줄 2 en, 13.1 icon
메인 세션이 쓴 값(Opus 재확인): 14.0①(리뷰어 값은 「~기 전에」를 늘림), 14.3②(리뷰어 값은 「~려고」를 늘림), order 13 why, order 14 줄 2 ko,
  order 15 줄 2 en(리뷰어 값)·ko, order 19 줄 3 ko
그대로 둔 것: 17.4①(리뷰어 값은 「~려고」를 늘림 — 위기 호출 문장이라 사실문 둘을 둠), 15.2 빈칸(제안 co-sign·witness는 장면에서 정답이 될 수 있음),
  20.4②(리뷰어 값은 「~기 전에」를 늘림, 정답 ko에는 없음), context 14 why의 「'압력점 덜기'」(용어를 따옴표로 든 해설)

재확인(Opus, RECHECK-opus-b12.md, 조건부 통과): 통과 — order 4 줄 2 ko·why, order 3 줄 3 ko, order 7 줄 2, 14.0①, order 13 why, order 15·19 줄 ko,
  17.4①·20.4② 그대로, tagline 9. 고친 것 — MEDIUM 14.3②(메인 값은 「다시 확인」이 빠짐 → 「천천히 …압력점을 다시 확인할게요」), LOW order 4 줄 3 ko
  (주어 없는 「들고 있는 동안」), LOW 15.2 빈칸(transcribe·dictate·upload), NIT order 14 줄 2 ko(「자리를 옮기다」), NIT order 1 줄 2·3 en(ko 그대로),
  범위 밖 메모 0.2①(리뷰어 값이 「오답 하나는 정답 길이 이하」를 어김 → 메인 값으로 줄임)
"""
import io, json, os, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump

T = 'or-position-injury'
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


def line(oi, li, old_en, new, later=()):
    """later: 뒤 단계(_owner_or-position-injury.py)가 다시 바꾼 최종 en — 다시 돌릴 때 그대로 둔다."""
    l = S[oi]['order']['lines'][li]
    if l['en'] in later:
        return
    if l['en'] == new.get('en', old_en) and all(l.get(k) == v for k, v in new.items()):
        return
    assert l['en'] in (old_en, new.get('en', old_en)), (oi, li, l['en'])
    l.update(new)


def owhy(oi, old, new):
    o = S[oi]['order']
    if o['why'] == new:
        return
    assert o['why'] == old, (oi, o['why'])
    o['why'] = new


CH_ENT = []

# ======== 리뷰어 1(상황 0~10)
# ---- MEDIUM
# 3.0 ko(keyPhrase) — 새 상대(신규 순회간호사)가 「눈에 할 일이 있나요?」 하고 물으니 상태 보고로. order 3 줄 1 ko와 같은 꼴
x = s(3, 0, 'The eyes are lubricated')
OLD30 = '눈에 윤활제를 바르고 테이프로 감았어요.'
NEW30 = '눈에 윤활제가 발라져 있고 테이프로 감겨 있어요.'
setv(x, 'ko', OLD30, NEW30)
dk(x, 0, '윤활제는 발랐는데 테이프는 아직이에요.', '윤활제는 발라져 있는데 테이프는 아직이에요.')
dk(x, 1, '눈에 윤활제를 바르고 테이프로 반만 감았어요.', '눈에 윤활제가 발라져 있고 테이프로 반만 감겨 있어요.')
for wid in ('w-eye', 'w-lubricate', 'w-tape', 'w-shut'):
    assert W[wid]['example'] == x['en']
    setv(W[wid], 'exKo', OLD30, NEW30)
CH_ENT.append({'kind': 'sentence', 'situation': S[3]['title'], 'index': 0, 'fields': ['ko'],
               'why': '주어 없는 능동 「바르고 감았어요」가 학습자가 직접 눈을 보호했다는 말로 읽힘 → 상태 보고(새 seed의 확인하는 학습자, order 3 줄 1과 같은 꼴; 독립 리뷰 MEDIUM)'})
for wid in ('w-eye', 'w-lubricate', 'w-tape', 'w-shut'):
    CH_ENT.append({'kind': 'word', 'id': wid, 'fields': ['exKo'], 'why': '예문 3.0의 ko를 고친 것에 맞춤'})

# 0.3 decoy·오답②·빈칸
x = s(0, 3, "I'll keep both palms turned up")
setv(x, 'decoy', 'on the draw sheet', 'on the gel pads')
dk(x, 1, '팔 받침대 위에서 한쪽 손바닥이 위를 향하게 둘게요.', '팔 받침대 위에서 양쪽 팔이 가운데에 오게 둘게요.')
blank(x, {'fingers': 'elbows'})

# 10.0 오답② — 「90도를 한참 넘어 보여요」는 정답과 같은 판단(정답 둘)
x = s(10, 0, 'That abduction looks')
dk(x, 1, '외전 각도가 90도를 한참 넘어 보여요.', '외전 각도는 어깨에서 재는 각도예요.')

# order 4 줄 2·3 — 신규 순회간호사에게 삽관 환자 머리를 받치게 하지 않음(swap 4: 머리 위치는 마취팀과). en 리뷰어 값, ko·why 메인 값
line(4, 1, 'This ear is folded under the headrest, so please support his head.',
     {'en': "This ear is folded under the headrest, so let's ask anesthesia to lift his head.",
      'ko': '이쪽 귀가 머리받침대 아래에서 접혔으니 마취과에 머리를 들어 달라고 할게요'})
line(4, 2, 'While you support it, I\'ll ease the ear flat.',
     {'en': "While they hold it up, I'll ease the ear flat.",
      'ko': '머리를 들고 있는 동안 귀를 조심히 펴 둘게요'})
owhy(4, '귀와 코를 먼저 보고, 접힌 귀를 찾으면 동료에게 머리를 받쳐 달라고 한 뒤, 받치는 동안 귀를 펴고, 펴지면 코와 얼굴을 다시 확인하는 순서예요.',
     '귀와 코를 먼저 보고, 접힌 귀를 찾으면 마취과에 머리를 들어 달라고 한 뒤, 드는 동안 귀를 펴고, 펴지면 코와 얼굴을 다시 확인하는 순서예요.')

# ---- LOW
x = s(3, 2, 'Nothing should rest')
setv(x, 'decoy', 'against the ears', 'against the tape')

x = s(0, 0, 'On arm boards')
dk(x, 0, '팔 받침대 위에서는 팔이 편하도록 아래팔을 뒤침 자세로 두세요.', '팔 받침대 위에서는 척골신경을 보호하도록 팔꿈치가 굽지 않게 두세요.')

line(3, 2, 'Still, that only works if the tape holds, so I\'ll check it before we drape.',
     {'en': "Still, that only works if the tape holds, so I'll recheck it before we drape.",
      'ko': '다만 테이프가 버텨야 그렇게 돼서 덮기 전에 다시 확인할게요'})

x = s(3, 3, "Let's double-check the tape")
dk(x, 0, '테이프가 한 번 풀리면 수술포가 눈꺼풀 위로 내려앉아요.', '테이프가 풀리면 눈꺼풀이 열려 각막이 수술포에 쓸려요.')

x = s(6, 3, "Let's check the arm angle")
dk(x, 1, '팔 각도는 받침대 높이에 좌우돼요.', '팔 각도는 받침대 방향에 좌우돼요.')

x = s(0, 2, 'Make sure the arm')
dk(x, 0, ('난간은 팔 높이에 끼워서 고정해 써요.', '난간은 수술대 옆에 달린 쇠막대예요.'), '난간은 수술대 옆에 길게 달린 쇠막대예요.')

x = s(9, 0, 'The sacrum and heels')
dk(x, 0, '엉치뼈와 발꿈치는 패딩을 더 대야 하는 부위예요.', '엉치뼈와 발꿈치는 수술 뒤에 꼭 다시 보는 부위예요.')

n = nu(1, 'slider')
setv(n, 'cue', '순회간호사 → 동료 간호사: 다리를 거치대에 올리는 중이다. 동료가 이미 패딩을 하고 있어서, 흐름을 끊지 않고 무릎 바깥쪽을 같이 보자고 가볍게 청한다.',
     '순회간호사 → 동료 간호사: 다리를 거치대에 올리는 중이다. 동료가 다리를 받쳐 올리는 데 집중하고 있어서, 흐름을 끊지 않고 무릎 바깥쪽을 같이 보자고 가볍게 청한다.')

# order 7 줄 2 — 줄 1↔2를 바꿔 읽어도 자연스러움 → 줄 1의 패드를 가리키게(리뷰어 값 「under them」, ko 메인)
line(7, 1, 'Before we change anything, I\'ll tell the team what I see.',
     {'en': "Before we change anything, I'll tell the team what I see under them.",
      'ko': '바꾸기 전에 그 아래 보이는 것을 팀에 알릴게요'})

blank(s(8, 3, 'His face looks'), {'flushed': 'sunken'})
blank(s(3, 4, "I'll make sure nothing heavy"), {'wet': 'soft', 'cold': 'flat', 'hot': 'thin'})
blank(s(3, 0, 'The eyes are lubricated'), {'dried': 'dilated'})

# ---- NIT
x = s(8, 1, 'Confirm the eyes')
dk(x, 0, '눈을 본 다음 시각을 적으세요.', '눈을 본 다음 시간을 적으세요.')

# ======== 리뷰어 2(상황 11~20)


def bmove(x, new_answer, opts):
    """빈칸 정답을 다른 낱말로 옮긴다 — 정답 칸 자리(번호)는 그대로."""
    b = x['blank']
    if b['answer'] == new_answer and [o['en'] for o in b['options']] == opts:
        return
    k = [o['en'] for o in b['options']].index(b['answer'])
    assert opts.index(new_answer) == k, (x['en'], k, opts)
    assert new_answer in x['en']
    b['answer'] = new_answer
    b['options'] = [{'en': o} for o in opts]


def walk_replace(v, a, b):
    if isinstance(v, str):
        return v.replace(a, b)
    if isinstance(v, list):
        return [walk_replace(e, a, b) for e in v]
    if isinstance(v, dict):
        return {k: walk_replace(e, a, b) for k, e in v.items()}  # 키(en 보기)는 건드리지 않음
    return v


# ---- 주제 단위(MEDIUM) — 오답에만 있는 「~면」 조건절 줄이기(리뷰어 값)
dk(s(11, 3, "I'll check his bony points"), 1, '마른 체형이면 누웠을 때 뼈 부분이 먼저 눌려요.', '마른 체형은 누웠을 때 뼈 부분부터 눌려요.')
dk(s(13, 2, "I'll recheck perfusion"), 1, '발끝이 차면 관류가 떨어졌을지 몰라요.', '찬 발끝은 관류가 떨어진 신호일지 몰라요.')
dk(s(14, 2, 'Even small shifts'), 0, '압박이 오래 이어지면 조직이 손상돼요.', '오래 이어진 압박은 조직을 상하게 해요.')
dk(s(17, 4, "Let's call the surgeon"), 1, '압력이 계속 오르면 조직이 망가져요.', '계속 오르는 압력은 조직을 망가뜨려요.')

# ---- 11
x = s(11, 0, 'This patient is thin')
dk(x, 0, '이 환자는 마른 체형이라 뼈 돌출부의 압박 위험이 아주 높아요.', '이 환자는 마른 체형이라 뼈 돌출부가 매트에 바로 닿아요.')  # MEDIUM 정답과 반만 다름
dk(x, 1, '이 환자는 마른 체형이라 뼈 위 피부가 얇은 편이에요.', '이 환자는 마른 체형이라 뼈 돌출부를 덮는 살이 적어요.')  # MEDIUM 사실 아님
blank(s(11, 2, "We'll tailor the padding"), {'light': 'mattress', 'schedule': 'suction'})  # drape는 주제 빈칸 오답 4회째라 gown 유지
bmove(s(11, 3, "I'll check his bony points"), 'thin', ['thin', 'tall', 'young', 'stable'])  # MEDIUM more gently·slowly 정답 둘
blank(s(11, 4, "We'll assess his body habitus"), {'gait': 'image'})

# ---- 12
x = s(12, 0, "She's diabetic")
dk(x, 0, '당뇨는 순환을 떨어뜨리기 쉬워요.', '당뇨가 있고 발 감각이 저하된 환자예요.')
dk(x, 1, '순환이 나쁘면 압박 자국이 늦게 사라져요.', '당뇨는 순환을 떨어뜨리기 쉬워요.')
dk(s(12, 1, "Let's minimize any pressure"), 1, '몸 전체의 압박을 최소화할게요.', '사지를 누르는 줄부터 정리할게요.')
dk(s(12, 2, "We'll check distal perfusion"), 0, '사지 전체 관류를 더 자주 확인할게요.', '말초 관류를 확인할 간격을 정할게요.')  # MEDIUM
blank(s(12, 3, "She's at higher risk"), {'anemia': 'migraine', 'asthma': 'reflux', 'allergy': 'cataracts'})
x = s(12, 4, "I'll check her fingers and toes")
dk(x, 0, '손가락과 발가락 색을 확인하고서 적을게요.', '손가락과 발가락 색을 볼 손전등을 꺼낼게요.')  # MEDIUM 정답에 하나 더함
blank(x, {'size': 'nail'})

# ---- 13
blank(s(13, 0, 'Let me check distal pulses'), {'thickness': 'turgor', 'graft': 'prep', 'tags': 'markings'})
x = s(13, 1, 'Circulation below the strap')
blank(x, {'knee': 'tourniquet', 'wrap': 'dressing'})
setv(x, 'decoy', 'looks poor', 'looks secure')
setv(x, 'icon', 'faceWorried', 'magnify')
dk(s(13, 3, "I'll compare both feet"), 1, '양쪽 손발 색과 온기를 비교할게요.', '양쪽 발 덮개부터 살짝 들출게요.')  # MEDIUM
x = s(13, 4, "Let's watch for any early signs")
dk(x, 0, '어떤 이상이든 초기 징후를 살펴볼게요.', '초기 징후를 살펴볼 발부터 내놓을게요.')
bmove(x, 'circulation', ['ventilation', 'circulation', 'hydration', 'nutrition'])
# order 13 줄 2 — 일반론이라 1↔2가 바뀌고 줄 3 `that leg`의 선행사가 없음(MEDIUM). en·ko 리뷰어 값, why 메인 값
line(13, 1, "A cold foot can mean poor flow, so I'll tell the team what I find.",
     {'en': "The left one is weak and that foot is cold, so I'm telling the team.",
      'ko': '왼쪽 맥박이 약하고 그 발이 차서 팀에 알릴게요'})
owhy(13, '맥박을 확인하고, 이상 징후를 알리고, 압박을 풀어 준 뒤 다시 확인하는 순서예요.',
     '양쪽 맥박을 확인하고, 한쪽이 약하고 차서 팀에 알리고, 의견을 들어 압박을 풀어 준 뒤 다시 확인하는 순서예요.')
# 뉘앙스 13 — 같은 물건(strap)을 문장·단어 은행은 「보호대」, 뉘앙스는 「안전대」로 부름 → 「보호대」로
raw13 = json.dumps(S[13]['nuance'], ensure_ascii=False)
assert raw13.count('안전대') in (0, 6), raw13.count('안전대')
S[13]['nuance'] = walk_replace(S[13]['nuance'], '안전대', '보호대')
n = nu(13, 'slider')
setv(n, 'cue', '순회간호사 → 동료 간호사: 보호대 아래 맥박이 약한지 확신이 없다. 단정하지 않고 느낀 대로 말하고 같이 짚어 달라고 한다.',
     '순회간호사 → 동료 간호사: 보호대 아래 맥박이 약하게 느껴진다. 단정하지 않고 느낀 대로 말하고, 신규 간호사에게도 짚어 보게 한다.')

# ---- 14
x = s(14, 0, "Let's micro-reposition")
OLD140 = '압력점을 덜어 주도록 살짝씩 재배치할게요.'
NEW140 = '압력점에 실린 압박을 덜도록 살짝씩 재배치할게요.'
setv(x, 'ko', OLD140, NEW140)
# ① 리뷰어 값 「재배치하기 전에 …」는 「~기 전에」 표지를 늘림 → 메인 값(같은 틀, 해 없는 다른 조치)
dk(x, 0, '압력점을 덜어낼 부위를 먼저 표시할게요.', '압력점에 실린 압박을 덜도록 패드를 한 겹 더 댈게요.')
dk(x, 1, '압력점은 환자마다 위치가 조금씩 어긋나요.', '압력점은 환자마다 위치가 조금씩 달라요.')
CH_ENT.append({'kind': 'sentence', 'situation': S[14]['title'], 'index': 0, 'fields': ['ko'],
               'why': '「압력점을 덜어 주도록」은 번역투(덜어 주는 것은 압박) → 「압력점에 실린 압박을 덜도록」(독립 리뷰 LOW, swap 14 ko·w-offload exKo도 같은 꼴로)'})
setv(W['w-offload'], 'exKo', '압력점을 덜어 줍시다.', '압력점에 실린 압박을 덜어 줍시다.')
CH_ENT.append({'kind': 'word', 'id': 'w-offload', 'fields': ['exKo'], 'why': '14.0 ko와 같은 꼴로(덜어 주는 것은 압박)'})
x = s(14, 1, "I'll clear it with the surgeon")
dk(x, 0, '외과의가 괜찮다고 하면 옮길게요.', '먼저 외과의 손이 멈출 때를 볼게요.')  # MEDIUM 정답을 품음
blank(x, {'file': 'chart', 'print': 'count', 'label': 'prep'})
blank(s(14, 2, 'Even small shifts'), {'measure': 'detect', 'photograph': 'document', 'describe': 'map'})
# 14.3② 리뷰어 값 「바꾸려고 …」는 「~려고」를 늘림 → 메인 값(같은 틀, 다시 확인 대신 알림)
dk(s(14, 3, "Let's do a small reposition"), 1, ('살짝 자세를 바꾸고 온몸을 다시 확인할게요.', '천천히 자세를 바꾸고 압력점을 다시 확인할게요.'), '살짝 자세를 바꾸고 마취과에 알릴게요.')
n = nu(14, 'swap')
OLDW = "Let's just wait until the surgeon tells us that it's okay to move him."
NEWW = "I'll just wait until you tell us that it's okay to move him."
if OLDW in n['options']:
    n['options'] = [NEWW if o == OLDW else o for o in n['options']]
    n['notes'] = {(NEWW if k == OLDW else k): v for k, v in n['notes'].items()}
    n['before'] = [NEWW if o == OLDW else o for o in n['before']]
assert NEWW in n['options'] and NEWW in n['notes']
setv(n, 'ko', '압력점을 덜도록 살짝 옮겨도 괜찮을까요?', '압력점에 실린 압박을 덜도록 살짝 옮겨도 괜찮을까요?')
line(14, 1, 'Before we move anything, I\'ll ask the surgeon.',
     {'en': 'Before we shift anything there, I\'ll ask the surgeon.',
      'ko': '그 자리를 옮기기 전에 외과의에게 물을게요'})

# ---- 15
x = s(15, 4, "We'll keep checking your hand")
dk(x, 0, '손 상태를 계속 확인하고 의사 선생님께도 알려 드릴게요.', '손 상태를 계속 확인하고 의사 선생님께 알려 드릴게요.')
blank(x, {'warming': 'drying'})
line(15, 1, "Numbness after surgery matters, so I'm telling the doctor now.",
     {'en': "That grip is weak, so I'm telling the doctor now.",
      'ko': '쥐는 힘이 약해서 지금 의사에게 알릴게요'})

# ---- 17
x = s(17, 0, 'The compartment feels')
dk(x, 0, '구획이 돌처럼 딱딱하게 느껴져요.', '구획이 팽팽하고 뜨겁게 느껴져요.')  # MEDIUM 정답과 거의 같은 말
dk(x, 1, '구획이 팽팽하고 딱딱해 보여요.', '구획은 근막으로 둘러싸인 칸이에요.')
x = s(17, 2, 'We need to escalate')
setv(x, 'decoy', 'to escalate the dressing', 'to escalate the paperwork')
blank(x, {'photograph': 'rename'})
x = s(17, 3, 'The calf looks swollen')
dk(x, 0, '종아리가 부어 보이고 피부가 팽팽해 보여요.', '종아리가 부어 보이고 피부가 뜨겁게 느껴져요.')
bmove(x, 'swollen', ['shaved', 'bandaged', 'swollen', 'prepped'])
blank(s(17, 4, "Let's call the surgeon"), {'loud': 'busy'})
n = nu(17, 'slider')
setv(n, 'exKo', '종아리가 땅기고 단단하게 느껴져요.', '종아리가 팽팽하고 단단하게 느껴져요.')

# ---- 18
dk(s(18, 0, 'The urine is dark'), 0, '소변이 탁한 찻빛이에요.', '소변이 진한 귤빛이에요.')
x = s(18, 1, 'After prolonged pressure')
setv(x, 'decoy', 'a long case', 'After heavy bleeding')
blank(x, {'light': 'uneven'})
x = s(18, 2, "Let's notify the team")
dk(x, 0, '팀에 알리고 CK 검사를 미룰지 물어볼게요.', '팀에 알리고 CK 검사 오더를 기다릴게요.')  # MEDIUM 반의어 뒤집기
blank(x, {'thank': 'relieve', 'teach': 'assign', 'greet': 'orient'})  # MEDIUM
dk(s(18, 3, 'His urine output'), 0, '장시간 수술 이후로 소변량이 점점 줄어요.', '장시간 수술 이후로 소변량이 들쭉날쭉해요.')
dk(s(18, 4, "I'll notify the surgeon and document"), 0, '외과의는 소견을 보고 검사를 정해요.', '외과의에게 알리고 지금 소변량을 기록할게요.')
line(18, 1, "That worries me for muscle injury, so I'm notifying the surgeon now.",
     {'en': "That makes me worry about muscle injury, so I'm notifying the surgeon now."})

# ---- 19
x = s(19, 0, "Let's do a full skin")
dk(x, 0, '전신 재평가를 마치고 결과를 남길게요.', '전신 재평가에 쓸 조명부터 밝힐게요.')  # MEDIUM
blank(x, {'dental': 'bowel', 'hearing': 'cardiac'})
dk(s(19, 1, 'After a long case'), 1, '수술이 길면 압력점이 눌린 시간도 길어요.', '이렇게 긴 수술 뒤에는 옆으로 돌려서 봐요.')  # MEDIUM
bmove(s(19, 3, "I'll compare today's skin"), 'skin', ['lab', 'X-ray', 'ECG', 'skin'])
dk(s(19, 4, "Let's write it all down"), 0, '인계받기 전에 적어둘 내용을 전부 모아 둘게요.', '다음 간호사가 인계받기 전에 적을 내용을 전부 모아 둘게요.')
line(19, 2, "Then we'll follow whatever he orders for it.",
     {'en': "We'll follow whatever he orders for it.", 'ko': '외과의가 지시하는 대로 따를게요'})

# ---- 20
n = nu(20, 'slider')
setv(n, 'cue', '회복실 간호사 → 동료 간호사: 체위와 관련된 손상을 발견했다. 객관적인 사실만 차트에 쓰고 사건 보고까지 마친다고 분명하게 말한다.',
     '회복실 간호사 → 동료 간호사: 동료가 수술 뒤 환자에게서 손상을 발견해 알려 왔다. 객관적인 사실만 차트에 쓰고 사건 보고까지 마친다고 분명하게 말한다.')
setv(nu(20, 'swap'), 'who', '회복실 간호사 → 동료 간호사 · 체위 손상 기록', '회복실 간호사 → 동료 간호사 · 손상 기록')
dk(s(20, 1, 'This needs an incident report'), 1, '사건 보고서는 병원 절차에 따라 작성해요.', '이건 사건 보고서에 쓸 발견 시각이 필요해요.')
x = s(20, 2, 'Accurate records')
setv(x, 'decoy', 'the bed and the room', 'the surgeon and the hospital')
blank(x, {'replace': 'identify', 'remove': 'schedule', 'delay': 'bill'})

# ======== 재확인(Opus, RECHECK-opus-b12.md) — 고칠 것 반영
# LOW order 4 줄 3 ko — 주어 없는 「들고 있는 동안」이 학습자가 머리를 드는 말로 읽힘
line(4, 2, "While they hold it up, I'll ease the ear flat.", {'ko': '머리를 들어 주는 동안 귀를 조심히 펴 둘게요'})
# MEDIUM 14.3② — 메인 값은 「다시 확인」이 빠지고 옮긴 뒤에 알리는 순서 → 같은 틀(small에서 갈림)
dk(s(14, 3, "Let's do a small reposition"), 1, ('살짝 자세를 바꾸고 온몸을 다시 확인할게요.', '살짝 자세를 바꾸고 마취과에 알릴게요.'),
   '천천히 자세를 바꾸고 압력점을 다시 확인할게요.')
# NIT order 14 줄 2 ko — 「자리를 옮기다」는 다른 데로 간다는 익은 말
line(14, 1, "Before we shift anything there, I'll ask the surgeon.", {'ko': '거기서 뭐든 옮기기 전에 외과의에게 물을게요'})
# LOW 15.2 빈칸 — 장면과 동떨어진 replace·relocate·restock → 기록 쪽의 틀린 말(정답 칸 그대로)
blank(s(15, 2, "I'll document this"), {'replace': 'transcribe', 'relocate': 'dictate', 'restock': 'upload'})
# NIT order 1 줄 2·3 en(ko 그대로) — see it too의 it이 흐림, 줄 3 Then 표지
line(1, 1, 'The outer side presses on the nerve, so please see it too.',
     {'en': 'The outer side presses on the nerve, so please take a look too.'},
     later=('The nerve runs along the outer side, so please take a look too.',))  # 오너 결정 1.0 연쇄(_owner)
line(1, 2, "Then we'll pad that side together before we begin.", {'en': "We'll pad that side together before we begin."})
# 범위 밖 메모 — 「오답 하나는 정답 길이 이하」(리뷰어 값 0.2①, 메인 값으로 줄임)
dk(s(0, 2, 'Make sure the arm'), 0, '난간은 수술대 옆에 길게 달린 쇠막대예요.', '난간은 수술대 옆에 달린 쇠막대예요.')

dump(d, P)
raw = io.open(P, encoding='utf-8').read()
assert 'on the draw sheet' not in raw and '바르고 테이프로 감았어요' not in raw and 'please support his head' not in raw

TAG = '독립 리뷰 반영(2026-12-07, 묶음 12)'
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
