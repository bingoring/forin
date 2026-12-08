"""메인 세션 판정(2026-12-08): Sonnet 수정 결과 or-hypothermia.yaml에서 두 칸을 고친다.
- 20.3 오답1: 「가온을 더 올립시다」는 38.5도 장면에서 방향을 뒤집은 위험한 지시다.
  검토 B의 같은 모양(덜 안심되는 상태 보고 「아까부터」)을 새 ko 틀에 맞춰 쓴다.
- 9.2 빈칸: 정답 early에 보기 gently를 넣으면 「pre-warm him gently」도 말이 되어 정답이 둘이다.
  정답은 이 문장이 가르치는 w-early 그대로 두고, gently만 hourly(미리 한 번 데우는 장면과 맞지 않는 때 부사)로 바꾼다.
fix_or-hypothermia.py 뒤에 실행한다. 다시 실행해도 결과가 같다.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, TOOLS)
import yaml

P = os.path.join(HERE, 'or-hypothermia.yaml')
src = open(P, encoding='utf-8').read()
d = yaml.safe_load(src)
S = d['situations']

s = S[20]['sentences'][3]
assert s['en'] == "Her temperature is way too high now, so let's back off.", s['en']
OLD1 = '체온이 지금 너무 높으니 가온을 더 올립시다.'
NEW1 = '체온이 아까부터 너무 높으니 가온을 늦춥시다.'
assert s['distractorsKo'][0] in (OLD1, NEW1), s['distractorsKo']

s9 = S[9]['sentences'][2]
assert s9['en'] == "Let's pre-warm him early, while he's still awake.", s9['en']
OLD_B = {'answer': 'early', 'options': [{'en': 'gently'}, {'en': 'loudly'}, {'en': 'quietly'}, {'en': 'early'}]}
NEW_B = {'answer': 'early', 'options': [{'en': 'hourly'}, {'en': 'loudly'}, {'en': 'quietly'}, {'en': 'early'}]}
assert s9['blank'] in (OLD_B, NEW_B), s9['blank']

# 문자열 치환으로 고쳐 나머지 서식(따옴표·순서)을 그대로 둔다.
n = src.count(OLD1)
assert n in (0, 1), n
src = src.replace(OLD1, NEW1)

i = src.index("Let's pre-warm him early, while he's still awake.")
j = src.index('\n  - en:', i)
seg = src[i:j]
if s9['blank'] == OLD_B:
    assert seg.count('      - en: gently\n') == 1
    seg = seg.replace('      - en: gently\n', '      - en: hourly\n')
    src = src[:i] + seg + src[j:]

open(P, 'w', encoding='utf-8').write(src)
d2 = yaml.safe_load(open(P, encoding='utf-8'))
assert d2['situations'][20]['sentences'][3]['distractorsKo'][0] == NEW1
assert d2['situations'][9]['sentences'][2]['blank'] == NEW_B, d2['situations'][9]['sentences'][2]['blank']
assert d2['situations'][9]['sentences'][2]['en'] == "Let's pre-warm him early, while he's still awake."
print('ok')
