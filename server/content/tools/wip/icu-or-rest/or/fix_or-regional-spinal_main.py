"""메인 세션 보정(2026-12-22) — fix_or-regional-spinal.py 뒤에 돌린다. 검토 B를 거치지 않은 새 오답 가운데 정답이 둘로 읽히는 네 문장과 why 문법 하나."""
import io, os, yaml
H = os.path.dirname(os.path.abspath(__file__)); p = os.path.join(H, 'or-regional-spinal.yaml')
raw = io.open(p, encoding='utf-8').read(); d = yaml.safe_load(raw)
FIX = {
    # 정답을 그대로 품고 「두 번」만 더함 → 검토 B가 통과시킨 값으로 되돌림(오답2는 길이 규칙 때문에 Sonnet 값 그대로)
    (2, 4): ["마취가 아직 고르지 않아 양쪽을 확인하고 있어요.", None],
    # 알린 뒤에 말하겠다는 말은 「지금 알리고 있다」를 품는다 → 같은 틀의 다른 부탁
    (9, 4): ["가만히 계세요 — 또 느껴지면 바로 말씀해 주세요.", None],
    # 정답에 「여러 번」만 더함 → 느낌만 바꿈
    (10, 3): ["척추마취 후의 어지러운 느낌은 확인해 봐야 해요.", None],
    # 머리에 팔을 더함 → 해 없는 다른 행동
    (19, 3): ["경련하는 동안 바로 곁을 지키고 있어요.", None],
}
for (i, j), new in FIX.items():
    o = d['situations'][i]['sentences'][j]['distractorsKo']
    for k, v in enumerate(new):
        if v: o[k] = v
n = d['situations'][12]['nuance'][1]
n['why'] = n['why'].replace("보고하라'이라고", "보고하라'라고")
out = yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=100)
io.open(p, 'w', encoding='utf-8').write(out)
