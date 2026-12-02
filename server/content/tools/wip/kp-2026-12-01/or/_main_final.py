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
ADD = ' 이 말은 서류로 대리인 자격을 확인한 뒤에 하고, 환자가 스스로 결정할 수 없는지는 의사가 판단해요.'
if ADD.strip() not in x['why']:
    x['why'] = x['why'].rstrip() + ADD
dump(d, P)

P = os.path.join(HERE, 'or-preop-meds.yaml'); d = load(P)
x = d['situations'][13]['sentences'][1]
assert x['en'] == 'Can you list everything you take, including vitamins and teas?'
OLD = ['크림과 연고를 포함해서 쓰시는 걸 전부 말씀해 주시겠어요?', '비타민과 간식을 포함해서 드시는 걸 전부 말씀해 주시겠어요?']
NEW = ['비타민과 차를 포함해서 드시는 걸 전부 적어 주시겠어요?', '은행잎이나 인삼 같은 보조제도 출혈을 늘릴 수 있어요.']
if x['distractorsKo'] != NEW:
    assert x['distractorsKo'] == OLD, x['distractorsKo']
    x['distractorsKo'] = NEW
dump(d, P)
print('ok')
