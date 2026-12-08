"""메인 세션 판정(2026-12-08): kp 교체 결과 or-hypothermia.yaml에서 한 칸을 고친다.
- 19.0 오답1 「저체온성 심정지 위험이 매우 높아요.」: 정답 「…위험이 높아요.」와 뜻이 같고 en에 very가 없어
  바꾼 자리가 들리지 않는다(정답 둘). 같은 틀에서 위험 대상만 바꾼다(cardiac arrest ≠ 부정맥).
kp_or-hypothermia.py 뒤에 실행한다. 다시 실행해도 결과가 같다.
"""
import os
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, 'or-hypothermia.yaml')
src = open(P, encoding='utf-8').read()
d = yaml.safe_load(src)

EN = "She's at high risk for a hypothermic cardiac arrest."
OLD = '    - 저체온성 심정지 위험이 매우 높아요.\n'
NEW = '    - 저체온성 부정맥 위험이 높아요.\n'
assert d['situations'][19]['sentences'][0]['en'] == EN

key = '\n  - en: ' + EN + '\n'
assert src.count(key) == 1
i = src.index(key) + 1
j = src.index('\n  - en:', i) + 1
seg = src[i:j]
if NEW not in seg:
    assert seg.count(OLD) == 1, seg
    src = src[:i] + seg.replace(OLD, NEW) + src[j:]
open(P, 'w', encoding='utf-8').write(src)

d2 = yaml.safe_load(open(P, encoding='utf-8'))
assert d2['situations'][19]['sentences'][0]['distractorsKo'] == ['저체온성 부정맥 위험이 높아요.', '저체온성 서맥도 같이 보여요.']
print('ok')
