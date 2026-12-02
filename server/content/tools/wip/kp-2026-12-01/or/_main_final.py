"""메인 세션 손질(결과 검토 전, 2026-12-02) — _fable_<주제>.py 다음에 돌린다.
special-age 15.0 why: 오너가 K6 유지를 받아들인 조건(검토 A §9 '대리인 자격은 서류로, 결정 능력은 의사가 판단')이 why에 빠져 있어 보탬.
meds 13.1 오답 둘: 검토 B 값이 예시(비타민·차)를 크림·연고/간식으로 바꿔 끌어낼 정보 자체를 바꿈(한약·보조제 출혈 상황) — 하나는 전달 방식만 바꾼 같은 틀, 하나는 참인 사실문으로."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from kp_common import load, dump

P = os.path.join(HERE, 'or-preop-special-age.yaml'); d = load(P)
x = d['situations'][15]['sentences'][0]
assert x['en'] == 'As his proxy, you can consent on his behalf.'
OLD_ADD = ' 이 말은 서류로 대리인 자격을 확인한 뒤에 하고, 환자가 스스로 결정할 수 없는지는 의사가 판단해요.'
ADD = ' 이 말은 병원 절차에 따라 대리인 자격을 확인한 뒤에 하고, 환자가 스스로 결정할 수 없는지는 의사가 판단해요.'  # 사실 확인(Fable) NIT 반영 — '서류로'는 좁음
x['why'] = x['why'].replace(OLD_ADD, '')
if ADD.strip() not in x['why']:
    x['why'] = x['why'].rstrip() + ADD
# 검토 B가 쓴 사실문 오답의 사실 확인(Fable, REVIEW-fable-facts-or-preop-special-age.md) — 리뷰어 값 그대로
FACT = [((9, 0), '크림이 충분히 들면 그때 IV를 넣을게요.', '마취 크림은 바른 자리 피부를 무디게 해요.'),   # MEDIUM 정답 둘(순서만 뒤집음)
        ((14, 3), '뜻이 바뀌었다면 오늘 기록을 새로 고칠게요.', '뜻이 바뀌었다면 담당 의사께 바로 알릴게요.'),  # LOW 의사 몫·보고 빠짐
        ((19, 0), '노인은 증상이 늦게 보여요.', '노인은 증상이 뚜렷하지 않기도 해요.')]          # LOW 과한 일반화
for (i, j), old, new in FACT:
    dk = d['situations'][i]['sentences'][j]['distractorsKo']
    if new in dk:
        continue
    assert old in dk, (i, j, dk)
    dk[dk.index(old)] = new
dump(d, P)

P = os.path.join(HERE, 'or-preop-meds.yaml'); d = load(P)
x = d['situations'][13]['sentences'][1]
assert x['en'] == 'Can you list everything you take, including vitamins and teas?'
OLD = ['크림과 연고를 포함해서 쓰시는 걸 전부 말씀해 주시겠어요?', '비타민과 간식을 포함해서 드시는 걸 전부 말씀해 주시겠어요?']
MID = ['비타민과 차를 포함해서 드시는 걸 전부 적어 주시겠어요?', '은행잎이나 인삼 같은 보조제도 출혈을 늘릴 수 있어요.']
NEW = ['비타민과 차를 포함해서 드시는 걸 전부 가져오셨어요?', '은행잎이나 인삼 같은 보조제도 출혈을 늘릴 수 있어요.']  # 사실 확인(Fable) MEDIUM — list는 '적다'로도 옮겨져 정답 둘
if x['distractorsKo'] != NEW:
    assert x['distractorsKo'] in (OLD, MID), x['distractorsKo']
    x['distractorsKo'] = NEW
# 검토 B가 쓴 사실문 오답의 사실 확인(Fable, REVIEW-fable-facts-or-preop-meds.md) — 리뷰어 값 그대로
FACT = [((17, 3), '저혈당은 대개 교정하면 곧 깨요.', '저혈당이 오래가면 뇌가 다칠 수 있어요.'),          # LOW 잘못된 안심·과장
        ((2, 1), '당뇨약을 거르는 건 저혈당을 막기 위해서예요.', '당뇨약을 거르는 건 주로 저혈당을 막기 위해서예요.'),  # LOW 과한 일반화
        ((11, 4), '집도의 답을 듣고 다시 말씀드릴게요.', '집도의께 여쭐 내용을 먼저 정리할게요.')]       # LOW 정답 행동을 품음
for (i, j), old, new in FACT:
    dk = d['situations'][i]['sentences'][j]['distractorsKo']
    if new in dk:
        continue
    assert old in dk, (i, j, dk)
    dk[dk.index(old)] = new
x = d['situations'][12]['sentences'][2]
if x['decoy'] != 'with a bandage':
    assert x['decoy'] == 'with juice', x['decoy']   # LOW 금식 환자에게 '주스로 처치' 조립
    x['decoy'] = 'with a bandage'
dump(d, P)
print('ok')
