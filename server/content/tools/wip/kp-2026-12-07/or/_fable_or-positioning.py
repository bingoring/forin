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
dk(x, 1, '기울어진 테이블에서는 몸이 머리 쪽으로 쏠려요.', '양팔을 몸 옆에 붙이면 팔 받침대는 치워 둬요.')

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
dk(x, 1, '무거운 분용 침대는 폭이 넓어요.', '체구가 큰 분을 위한 테이블은 폭이 넓어요.')

# ======== 리뷰어 2(상황 11~20) — 결과가 오면 이어 쓴다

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
