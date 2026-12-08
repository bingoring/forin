"""메인 세션 판정(2026-12-08): Sonnet 수정 결과 or-esu-grounding.yaml에서 세 칸을 고친다.
- 1.3 오답2 「…설정 숫자를 같이 확인하시죠」: settings와 「설정 숫자」는 en에서 구별되지 않아 정답과 뜻이 같다.
  바꾼 자리가 en에서 들리게 동사를 바꾼다(confirm ≠ 바꾸다).
- 13.2 빈칸 보기 delays: 「good contact and no delays」도 장면에서 말이 된다 → gloves(넣으면 말이 안 되는 수술실 물건).
- 20.2 빈칸 보기 monitor: 전기 손상 장면에서 「we may need a monitor」(심전도 감시)는 맞는 말이라 정답 둘 → reprint.
fix_or-esu-grounding.py 뒤에 실행한다. 다시 실행해도 결과가 같다.
"""
import os
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, 'or-esu-grounding.yaml')
src = open(P, encoding='utf-8').read()
d = yaml.safe_load(src)
S = d['situations']


def sent(si, j, en):
    s = S[si]['sentences'][j]
    assert s['en'] == en, (si, j, s['en'])
    return s


def seg_of(en):
    key = '\n  - en: ' + en + '\n'
    assert src.count(key) == 1, (en, src.count(key))
    i = src.index(key) + 1
    j = src.index('\n  - en:', i) + 1  # 마지막 줄의 줄바꿈까지 구간에 넣는다
    return i, j


EDITS = [
    # (si, j, en, old, new, kind)
    (1, 3, "Let's confirm your cut and coag settings before we start.",
     '시작 전에 선생님 절개·응고 설정 숫자를 같이 확인하시죠.',
     '시작 전에 선생님 절개·응고 설정을 같이 바꾸시죠.', 'ko'),
    (13, 2, 'Good prep means good contact and no burns.',
     '      - en: delays\n', '      - en: gloves\n', 'opt'),
    (20, 2, 'Notify the surgeon, we may need a consult.',
     '      - en: monitor\n', '      - en: reprint\n', 'opt'),
]

for si, j, en, old, new, kind in EDITS:
    sent(si, j, en)
    i, k = seg_of(en)
    seg = src[i:k]
    if new in seg:
        continue
    assert seg.count(old) == 1, (si, j, old, seg.count(old))
    src = src[:i] + seg.replace(old, new) + src[k:]

open(P, 'w', encoding='utf-8').write(src)
d2 = yaml.safe_load(open(P, encoding='utf-8'))
S2 = d2['situations']
assert S2[1]['sentences'][3]['distractorsKo'][1] == '시작 전에 선생님 절개·응고 설정을 같이 바꾸시죠.'
assert [o['en'] for o in S2[13]['sentences'][2]['blank']['options']] == ['burns', 'gloves', 'leaks', 'noise']
assert [o['en'] for o in S2[20]['sentences'][2]['blank']['options']] == ['recount', 'refill', 'consult', 'reprint']
print('ok')
