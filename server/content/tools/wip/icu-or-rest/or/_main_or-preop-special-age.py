"""메인 세션 손질 — fix_or-preop-special-age.py 다음에 돌린다(검토 B를 거치지 않은 새 v46 값 판정).
9.3 오답2 약 바꾸기(크림→진통제), 12.4 오답1 감시를 한 번 재기로 줄임, 18.4 오답1 볼루스 추가를 간호사가 정함·
오답2 대화 상대(마취과 의사) 앞 3인칭, 10.4 오답2 확인 대상 바꾸기(혼란→졸음)."""
import io, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'or-preop-special-age.yaml')
REPL = [
    ('진통제가 듣기까지 시간이 좀 걸려요.', '크림을 바른 자리는 비닐로 덮어 둬요.'),
    ('지금 체온을 한 번 재 두고 시작할게요.', '수술실은 보통 서늘하게 유지돼요.'),
    ('볼루스가 다 들어가면 아이 반응을 보고 더 줄지 정해요.', '볼루스는 아이 체중에 맞춰 계산해서 정한 양이에요.'),
    ('볼루스가 다 들어가면 바로 활력징후를 마취과에 알릴게요.', '탈수가 심한 아이는 혈압보다 맥박이 먼저 빨라지곤 해요.'),
    ('갑작스러운 졸음이 보이면 가족분들이 알려 주시는 것도 도움이 돼요.', '갑작스러운 혼란은 낮보다 밤에 더 심해지기도 한다고 알려져 있어요.'),
]
s = io.open(P, encoding='utf-8').read()
for a, b in REPL:
    n = s.count(a)
    if n == 0 and s.count(b) == 1:
        continue  # 이미 반영됨
    assert n == 1, (a, n)
    s = s.replace(a, b)
io.open(P, 'w', encoding='utf-8').write(s)
print('ok', len(REPL))
