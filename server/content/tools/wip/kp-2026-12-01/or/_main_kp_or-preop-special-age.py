"""메인 세션 손질 — kp_or-preop-special-age.py 다음에 돌린다.
16.0 오답1 「…도우러 곁으로 갈게요」는 정답 「도울 준비가 됐어요」와 뜻이 거의 같아(정답 둘에 가까움) 위기 문장의 참인 사실문으로 바꾼다."""
import io, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'or-preop-special-age.yaml')
A = '양압 환기와 턱 밀어올리기를 도우러 곁으로 갈게요.'
B = '양압 환기는 후두경련을 풀 때 먼저 쓰는 방법이에요.'
s = io.open(P, encoding='utf-8').read()
if s.count(B) == 0:
    assert s.count(A) == 1, s.count(A)
    s = s.replace(A, B)
    io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
