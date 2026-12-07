"""독립 리뷰(Fable, REVIEW-fable-or-positioning-1.md·-2.md) 반영 — kp_or-positioning.py 다음에 돌린다(다시 돌려도 같음).

리뷰어 1(상황 0~10) — 받아들인 값(리뷰어 제안 그대로):
  MEDIUM 10.3 ko·오답 둘(「손과 맞는 지지대」가 일손을 지지대로 읽게 함), 9.4 오답①(메인 세션 값 「…고정됐으면 바로 기울여요」 — 간호사가 기울일 때를
         정하고 9.1 오답①과 겹침), slider 9 cue(정답 보기와 범위가 어긋남), 4.5 오답②(4.0 오답②·정답과 같은 말), 2.1 빈칸(`in folded alignment`처럼
         결합으로 걸러짐), slider 2 cue(새 tagline과 묻는 방향이 거꾸로)
  LOW    slider 8 cue·exKo(「어깨 밑」 → 8.0의 「어깨보다 발 쪽」), swap 9 note(어깨 쪽 → 머리 쪽), 9.2 빈칸(발 부위만 셋), 6.2 decoy(복와위에서 맞는 지시),
         5.4 오답②(비문), 5.4·3.3 빈칸(shiver·sew), 1.3 오답②(두 오답이 같은 꼴), order 2 줄 2(it과 the arm 겹침), 6.1 오답②(일반 원칙이 아님)
  NIT    9.2 오답①(정답에 없는 주어 「몸이」)
메인 세션이 쓴 값(리뷰어 제안과 다름 → Opus 재확인):
  slider 9 why 끝 문장 — 리뷰어는 「잇거나 뺀다」. 어깨 지지대 문장을 빼고 정답 보기(세 가지를 한꺼번에 짚음)와 잇는 문장으로
  9.4 오답② — 리뷰어 값 「몸 옆에 붙여 둔 팔은 받침대보다 덜 밀려요」는 사실이 불확실 → 「양팔을 몸 옆에 붙이면 팔 받침대는 치워 둬요.」
  9.4 오답①·1.3 오답② — 리뷰어 값의 낱말만 바꿈(패드 → 수건, 시트 → 담요): 오답 전용 어간 W19(패드 6·시트 7회)
  2.1 why 끝 문장(NIT, ko 되풀이) → 손바닥 위가 척골신경을 덜 누른다는 이유로
  10.0 오답②(NIT, 「무거운 분용 침대」 어색·bed → table) → 「체구가 큰 분을 위한 테이블은 폭이 넓어요.」(「환자」는 W19 6회)
그대로 둔 것:
  8.0 오답① — 리뷰어도 감수해도 된다고 함. 제안 값(「…뺀 다음에 놓으세요」)은 이 주제에 많은 때 절 표지를 하나 늘림
  8.5 오답① — 리뷰어 값 「…누르지 않는지 손을 넣어 볼게요」는 확인하는 방법이라 정답과 같은 뜻(정답 둘). 지금 값(피부 자국)은 en과 갈리고 위험하지 않음
  9.2 decoy `on the pad` — 리뷰어도 안전하다고 함. 제안 `toward the door`는 장면과 동떨어진 말(BRIEF: decoy 기준을 넓히지 않음)
  9.5 오답①(NIT, B-facts) — 시트 주름 표현은 장면에서 읽힘

리뷰어 2(상황 11~20) — 받아들인 값(리뷰어 제안 그대로):
  HIGH   15.2 빈칸(tape → sponges, 새 tagline에서 정답 둘), 13.1 오답①(「꺾이면」이 over-extended에 더 가까움)과 keyPhrase ko 「젖혀지면」·w-extend exKo
  MEDIUM 15.2 오답①, 16.2 빈칸(legs로 옮김), 16.5 오답 둘(②는 혈관 → 신경), order 17 줄 3 en·ko·note, 12.3 오답②, 14.1 오답①, 14.2 오답②, 14.5 오답②, 20.0 오답②
  LOW    12.0·13.2·14.0·16.4·16.5·17.5·18.1·18.5·20.3·20.5 decoy, order 14 줄 3 en, 15.1 오답①(리뷰어 둘째 값), slider 15 why, order 15 줄 3 en,
         15.4 빈칸, 17.3·order 17 줄 1 `I need help` → `we need help`(en·chunks), 17.4 오답②, 19.2 오답②
  NIT    19.4 ko·오답①·w-notice exKo
메인 세션이 쓴 값(Opus 재확인): order 14 줄 3 ko(리뷰어 값 「바로 바로잡아요」는 겹말), order 15 줄 3 ko(리뷰어 값은 두 문장), order 17 why
그대로 둔 것: tagline 12(오너 확인 — 스크럽 전 테크의 말로 둘지), persona 16 speakingStyle(NIT, 오너가 승인한 seed), 12.0 오답①(선택 제안),
  20.3 why 덧붙임(NIT), 주제 단위 「다음 단계」 꼴 오답 17칸(이번 교체로 늘지 않음 — 일괄 정비로)

재확인(Opus, RECHECK-opus-b12.md, 조건부 통과): 통과 — slider 9 why, 9.4①·1.3②, 2.1 why, order 14·15 줄 3 ko, order 17 why, 그대로 둔 값 전부.
  고친 것 — LOW 9.4②(메인 값이 「~면」을 늘리고 「받침」이 어간 상한 → 「몸 옆에 붙인 팔은 손바닥이 몸 쪽을 향해요.」), LOW 10.0②(→ 리뷰어 값),
  범위 밖 메모 17.3 why의 옛 en, 4.5①·14.1①·14.2②(리뷰어 값이 「오답 하나는 정답 길이 이하」를 어김 → 메인 값으로 줄임)
"""
import io, os, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump

T = 'or-positioning'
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


CH_ENT = []

# ======== 리뷰어 1(상황 0~10)
# ---- MEDIUM
# 10.3 ko — extra hands는 일손. 「손과 맞는 지지대」는 손에 맞는 지지대로 읽힘(수정 단계에서 생긴 퇴행)
x = s(10, 3, "He's a larger patient")
setv(x, 'ko', '체구가 큰 환자분이니 자세를 잡기 전에 손과 맞는 지지대를 더 챙겨요.',
     '체구가 큰 환자분이니 자세를 잡기 전에 일손과 알맞은 지지대를 더 챙겨요.')
dk(x, 0, '체구가 큰 환자분이니 자세를 잡기 전에 손과 맞는 가운을 더 챙겨요.',
   '체구가 큰 환자분이니 자세를 잡기 전에 일손과 알맞은 가운을 더 챙겨요.')
dk(x, 1, '체구가 큰 환자는 자세 하나 바꾸는 데도 힘이 많이 들어요.',
   '체구가 큰 환자분은 자세 하나 바꾸는 데도 힘이 많이 들어요.')
CH_ENT.append({'kind': 'sentence', 'situation': S[10]['title'], 'index': 3, 'fields': ['ko'],
               'why': '「손과 맞는 지지대」가 extra hands(일손)를 손에 맞는 지지대로 읽게 함 → 「일손과 알맞은 지지대」(독립 리뷰 MEDIUM)'})

# 9.4 오답① — 메인 세션 값이 간호사가 기울일 때를 정하는 말이고 9.1 오답①과 겹침 → 리뷰어 값
x = s(9, 4, "Let's make sure his arms are secured")
dk(x, 0, '양팔이 몸 옆에 고정됐으면 바로 테이블을 기울여요.', '양팔을 몸 옆에 고정하기 전에 손목 밑에 수건을 받쳐요.')  # 리뷰어 값의 「패드를 대요」는 W19(패드 6회) → 수건
# 9.4 오답② — 9.1·9.2·9.3과 같은 사실문(기울이면 쏠림) 되풀이 → 메인 값(리뷰어 값은 사실 불확실)
dk(x, 1, ('기울어진 테이블에서는 몸이 머리 쪽으로 쏠려요.', '몸 옆에 붙인 팔은 손바닥이 몸 쪽을 향해요.'), '양팔을 몸 옆에 붙이면 팔 받침대는 치워 둬요.')

# slider 9 — cue가 scale[1] 범위를 가리키는데 정답은 세 가지를 늘어놓은 scale[2]. why 끝 문장(어깨 지지대)은 보기와 끊김
n = nu(9, 'slider')
setv(n, 'cue', '순회간호사와: 테이블을 기울이기 전에, 환자가 미끄러지지 않게 고정되었는지 확인한다.',
     '순회간호사와: 테이블을 기울이기 직전, 고정·팔·패드를 한꺼번에 짚고 기울여도 되는지 묻는다.')
setv(n, 'why',
     '가파른 트렌델렌버그에서는 환자가 머리 쪽으로 미끄러질 수 있어서, 기울이기 전에 고정·팔·미끄럼 방지 패드를 함께 확인해요. 어깨 지지대는 어깨 신경을 누를 수 있어 권장되지 않아요.',
     '가파른 트렌델렌버그에서는 환자가 머리 쪽으로 미끄러질 수 있어서, 기울이기 전에 고정·팔·미끄럼 방지 패드를 함께 확인해요. 이 장면은 기울이기 직전에 그 세 가지를 한꺼번에 짚는 상황이라 항목을 늘어놓은 마지막 문장이 맞고, 앞의 말들은 막연하거나 고정 하나만 물어요.')

# 4.5 오답② — 「구령 덕에 모두 같은 순간에 움직여요」는 정답·4.0 오답②와 같은 말
x = s(4, 5, "I'll count to three")
dk(x, 1, '구령 덕에 모두 같은 순간에 움직여요.', '돌린 직후에는 라인이 당겨졌는지 봐요.')

# 2.1 빈칸 — 옛 en(`in a neutral position`)용 선택지라 `in folded alignment`처럼 결합으로 걸러짐
x = s(2, 1, 'Palm up, with the arm')
blank(x, {'folded': 'vertical', 'crossed': 'diagonal', 'raised': 'parallel'})
# 2.1 why 끝 문장(NIT, ko 되풀이) → 이유로(메인 값)
setv(x, 'why',
     'Palm up처럼 동사 없이 방향부터 짧게 말하고, with the arm in neutral alignment로 팔의 상태를 덧붙여요. 손바닥 방향과 팔의 중립 정렬을 함께 맞추라는 말이에요.',
     'Palm up처럼 동사 없이 방향부터 짧게 말하고, with the arm in neutral alignment로 팔의 상태를 덧붙여요. 손바닥을 위로 두면 팔꿈치 안쪽의 척골신경이 덜 눌려요.')

# slider 2 cue — 새 tagline(상대가 how do they look to you? 하고 물음)과 묻는 방향이 거꾸로
n = nu(2, 'slider')
setv(n, 'cue', '순회간호사와: 팔 받침대를 펼친 정도가 기관 기준 안에 있는지 확인해 달라고 청한다.',
     '순회간호사와: 동료가 펼쳐 둔 팔 받침대를 보며, 벌린 정도를 기관 기준에 맞췄는지 되묻는다.')

# ---- LOW
# slider 8 cue·exKo — 8.0에서 고친 「어깨보다 발 쪽」에 맞춤
n = nu(8, 'slider')
setv(n, 'cue', '순회간호사와: 측와위 자세를 잡으며, 겨드랑이 롤이 아래쪽 어깨 밑에 제대로 있는지 확인한다.',
     '순회간호사와: 측와위 자세를 잡으며, 겨드랑이 롤이 아래쪽 어깨보다 발 쪽에 제대로 있는지 확인한다.')
setv(n, 'exKo', '겨드랑이 롤이 아래쪽 어깨 밑에 있나요?', '겨드랑이 롤이 아래쪽 어깨보다 발 쪽에 있나요?')

# swap 9 note — 트렌델렌버그에서 미끄러지는 쪽은 머리 쪽
n = nu(9, 'swap')
k = "He's strapped in, so we can tilt him as far as we like."
setv(n['notes'], k, '띠만 믿고 임의로 기울인다. 기울이는 정도는 집도의와 정할 일이고, 어깨 쪽으로 미끄러질 수 있다.',
     '띠만 믿고 임의로 기울인다. 기울이는 정도는 집도의와 정할 일이고, 머리 쪽으로 미끄러질 수 있다.')

# 9.2 빈칸 — 오답 셋이 모두 발 부위 → 섞음(리뷰어 값), 9.2 오답①(NIT) 주어 「몸이」 빼기
x = s(9, 2, 'Watch his shoulders')
blank(x, {'toes': 'elbows', 'ankles': 'knees'})
dk(x, 0, '어깨를 살피세요 — 몸이 옆으로 미끄러지면 안 돼요.', '어깨를 살피세요 — 옆쪽으로 미끄러지면 안 돼요.')

# 6.2 decoy — `the knees and feet`는 복와위에서 맞는 지시 → 복와위에서는 눌리지 않는 자리
x = s(6, 2, 'Protect the face and eyes')
setv(x, 'decoy', 'the knees and feet', 'the heels and sacrum')

# 5.4 오답②(비문)·빈칸(shiver)
x = s(5, 4, 'His muscles relax')
dk(x, 1, '풀린 근육은 환자가 자세를 못 바꿔요.', '근육이 풀린 환자는 자세를 스스로 못 바꿔요.')
blank(x, {'shiver': 'cramp'})

# 3.3 빈칸(sew — 장면과 동떨어짐)
x = s(3, 3, "I'll pad under his calves")
blank(x, {'sew': 'check'})

# 1.3 오답② — 두 오답이 같은 「… 좀 건네 주시겠어요?」
x = s(1, 3, "I'll place the safety strap")
dk(x, 1, '무릎 위에 안전대를 채울게요 — 장갑 좀 건네 주시겠어요?', '무릎 위에 안전대를 채울게요 — 담요 좀 덮어 주시겠어요?')  # 리뷰어 값의 「시트」는 W19(7회) → 담요

# order 2 줄 2 — it과 the arm이 겹침
line(2, 1, 'Keep it palm up, with the arm in neutral alignment.', {'en': 'Keep it palm up and in neutral alignment.'})

# 6.1 오답② — 복와위에서 얼굴을 한쪽으로 돌려 두는 것은 일반 원칙이 아님
x = s(6, 1, 'We need enough hands')
dk(x, 1, '복와위에서는 얼굴을 한쪽으로 돌려 둬요.', '복와위에서는 얼굴을 받침 위에 얹어 둬요.')

# 10.0 오답②(NIT) — 「무거운 분용 침대」 어색, bed → table과 어긋남(메인 값)
x = s(10, 0, "Let's get extra staff")
dk(x, 1, ('무거운 분용 침대는 폭이 넓어요.', '고체중용 이송 침대는 폭이 넓어요.'), '체구가 큰 분을 위한 테이블은 폭이 넓어요.')

# ======== 리뷰어 2(상황 11~20)
W = {w['id']: w for w in d['words']}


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


def owhy(oi, old, new):
    o = S[oi]['order']
    if o['why'] == new:
        return
    assert o['why'] == old, (oi, o['why'])
    o['why'] = new


# ---- HIGH
# 15.2 빈칸 `tape` — 새 tagline에서 상대가 튜브를 다시 고정하는 중이라 「grab some tape」도 정답
blank(s(15, 2, 'Do you want me to grab'), {'tape': 'sponges'})
# 13.1 오답① 「꺾이면」 — over-extended(과신전)에 정답 ko 「늘어나면」보다 가까움(정답 둘). keyPhrase ko도 「젖혀지면」으로(리뷰어 권고)
x = s(13, 1, 'The neck and shoulder')
OLD131 = '목과 어깨가 과하게 늘어나면 안 돼요.'
NEW131 = '목과 어깨가 과하게 젖혀지면 안 돼요.'
setv(x, 'ko', OLD131, NEW131)
dk(x, 0, '목과 어깨가 과하게 꺾이면 안 돼요.', '목과 어깨가 과하게 눌리면 안 돼요.')
assert W['w-extend']['example'] == x['en']
setv(W['w-extend'], 'exKo', OLD131, NEW131)
CH_ENT.append({'kind': 'sentence', 'situation': S[13]['title'], 'index': 1, 'fields': ['ko'],
               'why': 'over-extended(과신전)를 「과하게 늘어나면」으로 옮겨 오답 「꺾이면」이 원뜻에 더 가까웠음 → 「젖혀지면」(why·order 13 ko와 같은 말, 독립 리뷰 HIGH)'})
CH_ENT.append({'kind': 'word', 'id': 'w-extend', 'fields': ['exKo'], 'why': '예문 13.1의 ko를 고친 것에 맞춤'})

# ---- MEDIUM
dk(s(15, 2, 'Do you want me to grab'), 0, '제가 담요를 가져올까요?', '제가 수액을 연결할까요?')  # 처치 물품 바꿔치기 → 동사만 바꿈
bmove(s(16, 2, "I'm concerned about compartment"), 'legs', ['drapes', 'rails', 'legs', 'screens'])  # 감정 뒤집기 빈칸 → legs로 옮김
x = s(16, 5, 'Once you give the okay')
dk(x, 0, '장시간 올려 둔 다리는 근육이 부어올라요.', '선생님이 괜찮다고 하시면 다리를 천천히 낮출게요.')  # 같은 모양(together에서 갈림)
dk(x, 1, '구획증후군은 다리 근육과 혈관에 손상을 줘요.', '구획증후군은 다리 근육과 신경에 손상을 줘요.')  # 사실 고침
line(17, 2, 'Please look at the airway — we\'re holding his head steady.',
     {'en': "We've got his head steady, so the airway is all yours.",
      'ko': '머리는 저희가 잡고 있으니 기도를 맡아 주세요', 'note': '인계'})  # 새 tagline: 상대가 먼저 봐 달라고 했음
owhy(17, '튜브가 밀렸다고 알리며 도움을 청하고, 머리 고정을 도와 달라고 하고, 기도 평가를 청한 뒤, 앙와위 전환은 마취 쪽 판단에 맞춰 준비해요.',
     '튜브가 밀렸다고 알리며 도움을 청하고, 머리 고정을 도와 달라고 하고, 머리를 잡은 채 기도를 맡긴 뒤, 앙와위 전환은 마취 쪽 판단에 맞춰 준비해요.')
dk(s(12, 3, "Let's pad the elbows"), 1, '수술포를 덮기 전에 패딩을 끝내 두면 나중에 다시 손볼 일이 없어요.',
   '수술포가 덮인 팔꿈치와 발꿈치는 수술 중에 눈으로 살피기가 어려워요.')  # 틀린 안심
dk(s(14, 1, 'Any redness or shifting'), 0, ('바로잡을 발적이나 밀림을 보셨어요?', '바로잡을 발적이나 밀림을 적으셨어요?'), '바로잡아야 할 발적이나 밀림을 적어 두셨어요?')
dk(s(14, 2, "I'll document the position check"), 1, ('자세 확인은 기록에 남아요.', '자세는 정해진 간격으로 봐요.'), '자세 확인은 정해진 간격으로 해요.')  # 정답을 사실문으로 되풀이
dk(s(14, 5, "I'll record what we corrected"), 1, '교정 내용과 확인한 사람은 기록에 남아요.', '교정한 자리는 수술이 끝날 때 다시 살펴봐요.')
dk(s(20, 0, "We'll log-roll him"), 1, '척추 손상이 의심되면 머리와 몸통을 함께 돌려요.', '척추 손상이 의심되면 목 보호대를 채운 채로 둬요.')

# ---- LOW
setv(s(12, 0, "Let's pad every bony"), 'decoy', 'every pillow', 'every table edge')
setv(s(13, 2, 'Support the limb'), 'decoy', "so it doesn't beep", "so it doesn't get wet")
# order 14 줄 3 — `what we find`가 줄 1에도 붙어 2↔3이 바뀜. en 리뷰어 값, ko 메인 값(「바로 바로잡아요」 겹말 피함)
line(14, 2, "Let's fix what we find right away.",
     {'en': "If there is any, let's fix it right away.", 'ko': '있으면 그 자리에서 바로잡아요'})
setv(s(14, 0, "It's been a while"), 'decoy', "It's only been a short while", "It's been a quiet shift")  # 정답 조각 뒤집기
dk(s(15, 1, "Let's bring the table back"), 0, '중립으로 되돌렸으면 말씀드려요.', '테이블을 되돌리려고 리모컨을 잡을게요.')  # 리뷰어 둘째 값(「~면」 줄임)
n = nu(15, 'slider')
setv(n, 'why', '자세를 바꾼 직후라는 때를 함께 알리면 마취과 의사가 원인을 바로 짐작해요. 수액을 시작하겠다거나 눕히고 수액을 빨리 넣겠다고 하면 마취과가 정할 처치를 간호사가 먼저 정하는 말이 돼요.',
     '자세를 바꾼 직후라는 때를 함께 알리면 마취과 의사가 원인을 바로 짐작해요. 수액을 시작하겠다거나 급속으로 넣겠다고 통보하면 마취과 의사가 정할 처치를 간호사가 먼저 정하는 말이 돼요. 테이블을 되돌리는 것은 함께 하자고 제안해요.')
# order 15 줄 3 — 2↔3이 바뀜. en 리뷰어 값, ko 메인 값(두 문장으로 끊지 않음)
line(15, 2, "I'll bring whatever fluids you ask for.",
     {'en': "With the table level, I'll bring whatever fluids you ask for.", 'ko': '테이블이 수평이 됐으니 요청하시는 수액은 제가 가져올게요'})
blank(s(15, 4, "Let's tell the surgeon"), {'voice': 'temperature', 'gown': 'sugar', 'chart': 'output'})
setv(s(16, 5, 'Once you give the okay'), 'decoy', 'and move the bed', 'to the floor')
setv(s(16, 4, "Let's watch for any swelling"), 'decoy', 'before the next check', 'the next check')  # chunks 재절단 뒤 어느 자리에도 안 맞음
# 17.3·order 17 줄 1 `I need help now` — 새 seed에서 기도를 맡아 도움이 필요한 쪽은 상대(en만, ko는 주어 없음)
OLD173 = "The tube shifted while he's prone — his sats are dropping, I need help now."
NEW173 = "The tube shifted while he's prone — his sats are dropping, we need help now."
x = s(17, 3, 'The tube shifted')
if x['en'] == OLD173:
    x['en'] = NEW173
    x['chunks'] = ['we need help now' if c == 'I need help now' else c for c in x['chunks']]
assert x['en'] == NEW173 and 'we need help now' in x['chunks']
assert not [w for w in d['words'] if w['example'] == OLD173]
CH_ENT.append({'kind': 'sentence', 'situation': S[17]['title'], 'index': 3, 'fields': ['en', 'chunks'],
               'why': '옛 tagline(마취과 의사의 말)을 옮긴 `I need help` — 새 장면에서 도움이 필요한 쪽은 기도를 맡은 상대 → `we need help`(독립 리뷰 LOW, ko는 주어 없음)'})
line(17, 0, OLD173, {'en': NEW173})
dk(s(17, 4, "Let's stabilize his head"), 1, '머리를 고정하면 튜브도 함께 안정돼요.', '머리가 움직이면 튜브가 더 밀릴 수 있어요.')  # 틀린 안심
setv(s(17, 5, 'If we lose the airway'), 'decoy', 'if we lose the signal,', 'the signal,')
setv(s(18, 1, "Don't move until"), 'decoy', 'the lights on', 'a clear path')
setv(s(18, 5, 'Everybody needs a firm hold'), 'decoy', 'before the break', 'we weigh him')
dk(s(19, 2, "We'll document this"), 1, '시각을 적고 신경 징후를 살펴볼게요.', '이걸 보고하고 신경 징후를 살펴볼게요.')  # 정답과 뜻이 겹침
setv(s(20, 3, "He's got a possible spine"), 'decoy', 'the backboard', 'onto the backboard')
setv(s(20, 5, 'We move only on the count'), 'decoy', 'to keep his gown in place', 'to keep his gown')

# ---- NIT
# 19.4 ko — 「방금」이 「눌린」에 걸리는 것으로도 읽힘
x = s(19, 4, 'I just noticed')
OLD194 = '방금 팔이 눌린 걸 발견했어요.'
NEW194 = '팔이 눌린 걸 방금 발견했어요.'
setv(x, 'ko', OLD194, NEW194)
dk(x, 0, '한참 팔이 눌려 있던 걸 발견했어요.', '팔이 눌린 걸 한참 뒤에 발견했어요.')
assert W['w-notice']['example'] == x['en']
setv(W['w-notice'], 'exKo', OLD194, NEW194)
CH_ENT.append({'kind': 'sentence', 'situation': S[19]['title'], 'index': 4, 'fields': ['ko'],
               'why': '「방금」이 「눌린」에 걸리는 것으로도 읽힘 → 「팔이 눌린 걸 방금 발견했어요」(독립 리뷰 NIT)'})
CH_ENT.append({'kind': 'word', 'id': 'w-notice', 'fields': ['exKo'], 'why': '예문 19.4의 ko를 고친 것에 맞춤'})

# ======== 재확인(Opus, RECHECK-opus-b12.md) — 고칠 것 반영
# LOW 9.4② — 메인 값이 「~면」 표지를 늘리고 「받침」이 어간 상한에 닿음 → 재확인자 값(ASA 2018: 몸 옆 팔은 손바닥이 몸 쪽)
dk(s(9, 4, "Let's make sure his arms are secured"), 1, '양팔을 몸 옆에 붙이면 팔 받침대는 치워 둬요.', '몸 옆에 붙인 팔은 손바닥이 몸 쪽을 향해요.')
# LOW 10.0② — 오답 둘 다 정답보다 길고 10.4②와 뜻이 겹침 → 리뷰어 값
dk(s(10, 0, "Let's get extra staff"), 1, '체구가 큰 분을 위한 테이블은 폭이 넓어요.', '고체중용 이송 침대는 폭이 넓어요.')
# 범위 밖 메모 — 17.3 why에 옛 en `I need help now`
x = s(17, 3, 'The tube shifted')
if 'I need help now' in x['why']:
    x['why'] = x['why'].replace('I need help now', 'we need help now')
assert 'we need help now' in x['why']
# 범위 밖 메모 — 「오답 하나는 정답 길이 이하」(리뷰어 값 4.5·14.1·14.2, 메인 값으로 줄임)
dk(s(4, 5, "I'll count to three"), 0, '제가 다섯까지 세면 그때 같이 돌릴게요.', '제가 넷까지 세면 그때 같이 돌릴게요.')
dk(s(14, 1, 'Any redness or shifting'), 0, '바로잡아야 할 발적이나 밀림을 적어 두셨어요?', '바로잡을 발적이나 밀림을 적으셨어요?')
dk(s(14, 2, "I'll document the position check"), 1, '자세 확인은 정해진 간격으로 해요.', '자세는 정해진 간격으로 봐요.')

dump(d, P)
raw = io.open(P, encoding='utf-8').read()
assert '손과 맞는' not in raw and '어깨 지지대는 어깨 신경을' not in raw and '무거운 분용' not in raw

# changes(V16) — kp 스크립트의 append_changes는 MARK 꼬리를 떼므로 따로 표시해 이어 붙인다.
TAG = '독립 리뷰 반영(2026-12-07, 묶음 12)'
CH = os.path.join(HERE, f'changes-{T}.yaml')
raw = io.open(CH, encoding='utf-8').read()
if TAG in raw:  # 지난번 반영 꼬리(맨 끝에 붙임)를 떼고 다시 적는다 — 범위 2 몫이 나중에 더해져도 같은 결과
    lines = raw.split('\n')
    k = next(i for i, l in enumerate(lines) if TAG in l)
    while not lines[k].startswith('- '):
        k -= 1
    raw = '\n'.join(lines[:k]) + '\n'
if True:
    for c in CH_ENT:
        c['why'] = f"{TAG}: {c['why']}"
    if not raw.endswith('\n'):
        raw += '\n'
    io.open(CH, 'w', encoding='utf-8').write(raw + yaml.safe_dump(CH_ENT, allow_unicode=True, sort_keys=False, width=10000))
    print('changes', len(CH_ENT))
print('ok')
