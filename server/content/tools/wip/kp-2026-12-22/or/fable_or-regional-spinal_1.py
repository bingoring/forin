# -*- coding: utf-8 -*-
"""독립 리뷰(REVIEW-fable-or-regional-spinal-1.md, 상황 0~10) 반영. kp_or-regional-spinal.py 다음에 돌린다(다시 돌려도 같음).
리뷰어 제안 그대로: 9.4①(HIGH), order 7 줄 3·4와 why, swap 7 who, order 3 줄 3, 3.0①, 8.2①, 10.1 decoy(MEDIUM), 2.4①, 7.1①, 7.4 빈칸·why, 7.2②, 1.4 빈칸, 6.1 decoy, slider 3 why(LOW)
메인 세션 값(→ Opus 재확인): order 2 줄 1 ko(리뷰어가 en만 줌)
그대로 둠: 10.3 빈칸(몸 감각 낱말로 바꾸면 정답 둘), 단어 카드 w-right·w-area(카드 안에서 정답이 하나), 2.2②·w-draw·w-block(NIT, 리뷰어도 그대로 두기를 권함)
오너 확인: 9.0 en, 0.0↔tagline 0, 5.0↔tagline 5
"""
from _fable_lib import Doc
D = Doc('or-regional-spinal')
D.dk('9.4', 0, '가만히 계세요 — 또 느껴지면 바로 말씀해 주세요.', '말씀 잘하셨어요 — 지금 바로 마취과에 알리고 있어요.')
D.line(7, 3, "Besides the ephedrine, I'll grab atropine in case the rate keeps dropping.",
       en="Whatever you decide on those, I'll grab atropine in case the rate keeps dropping.", ko='어느 쪽으로 정하시든, 맥박수가 계속 떨어질 때를 대비해 아트로핀을 챙길게요')
D.line(7, 4, "With both drugs ready, I'll watch the numbers and call out any change.",
       en="With the atropine in reach, I'll watch the numbers and call out any change.", ko='아트로핀을 손 닿는 곳에 두고 수치를 지켜보며 변화가 있으면 말씀드릴게요')
D.why(7, '에페드린에 더해 아트로핀을 챙기겠다고 한 뒤, 두 약을 준비해 둔 채 수치 변화를 알리겠다고 말하는', '어느 쪽으로 정하든 아트로핀을 챙기겠다고 한 뒤, 그것을 곁에 두고 수치 변화를 알리겠다고 말하는')
D.nf(7, 'swap', 'who', '간호사 → 마취과 의사 · 저혈압을 보고한 뒤', '간호사 → 마취과 의사 · 준비해 두라는 답을 들은 뒤')
D.line(3, 3, "I'm watching your blood pressure and heart rate closely.",
       en="Those numbers are your blood pressure and heart rate, and I'm watching them closely.", ko='그 수치는 혈압과 심박수이고, 제가 자세히 지켜보고 있어요')
D.dk('3.0', 0, '그 삐 소리는 모니터가 맥박을 세는 소리예요 — 확인해 볼게요.', '그 삐 소리는 혈압계가 수치를 재는 소리예요 — 확인해 볼게요.')
D.dk('8.2', 0, '마취 범위를 살필 수 있게 마취과에 알릴게요.', '통증을 살필 수 있게 마취과에 알릴게요.')
D.f('10.1', 'decoy', 'a quick press', 'a quick note')
D.dk('2.4', 0, '마취가 아직 고르지 않아 양쪽을 확인하고 있어요.', '마취가 고르게 됐는지 보려고 위쪽부터 확인하고 있어요.')
D.dk('7.1', 0, '수액 속도를 올릴까요, 에페드린도 준비해 둘까요?', '수액을 쓸까요, 에페드린 유효기간도 볼까요?')
D.blank('7.4', {'clamping': 'taping'})
D.f('7.4', 'why', 'keeping ... ready는 약을 쓰자는 말이 아니라 준비해 둔 상태를 알리는 말이에요. 쓸지는 마취과가 정해요.',
    'keeping ... ready는 약을 쓰자는 말이 아니라, 준비해 두라는 답을 들은 뒤 준비 상태를 알리는 말이에요. 쓸지는 마취과가 정해요.')
D.dk('7.2', 1, '맥박수는 모니터 오른쪽 아래 숫자로 나와요.', '맥박수는 모니터에 숫자로 계속 나오고 있어요.')
D.blank('1.4', {'feel': 'pinch', 'see': 'stitch', 'smell': 'scrub', 'taste': 'clamp'})
D.f('6.1', 'decoy', 'a quick look', 'a soft pillow')
D.nf(3, 'slider', 'why', "왜 울리는지 확인하기 전에 '아무것도 아니에요'라고 하면 진짜 경보를 놓칠 수 있어요. 먼저 수치를 보고, 그다음 소리가 무슨 뜻인지 설명해요.",
     "왜 울리는지 확인하기 전에 '아무것도 아니에요'라고 하면 진짜 경보를 놓칠 수 있어요. 소리가 모니터에서 난다고 알려 주더라도, 괜찮은지는 수치를 본 뒤에 말해요.")
D.line(2, 1, "I'll touch you with something cold, starting low and moving up.",
       en="I'll touch you with something cold, starting at your legs.", ko='차가운 것을 다리부터 대 볼게요')
D.save()
