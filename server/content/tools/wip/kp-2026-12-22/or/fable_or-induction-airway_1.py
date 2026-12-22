# -*- coding: utf-8 -*-
"""독립 리뷰(REVIEW-fable-or-induction-airway-1.md, 상황 0~10) 반영. kp_or-induction-airway.py 다음에 돌린다(다시 돌려도 같음).
리뷰어 제안 그대로: order 10 줄 2, order 5 네 줄, 5.4①, 1.3 decoy·빈칸(MEDIUM), 10.3①, 9.1·3.5·2.5·8.3 decoy, order 8 줄 1, order 2 en 네 줄, 9.3②, 7.3 why, 8.1 tag, 8.5①(LOW·NIT)
메인 세션 값(→ Opus 재확인): order 1 줄 3(리뷰어의 `With your oxygen built up`은 아직 채우는 중이라 앞선 말 → 때를 말하는 절로), order 2 줄 1~3 ko와 why, order 5 why, order 8 why·줄 1 note, 1.3·9.5 why
그대로 둠: 빈칸 보기 되풀이(LOW 15·16, OR 일괄 정비 때 어근으로 세기), order 7 줄 3·4 겹침(NIT)
오너 확인: 5.3 en(`Tube's in`을 되풀이함), 10.0이 10.3보다 앞에 오는 keyPhrase 순서
"""
from _fable_lib import Doc
D = Doc('or-induction-airway')
D.line(10, 2, 'Since then, I\'m cycling the blood pressure every minute.', en="Since that drop, I'm cycling the blood pressure every minute.", ko='떨어진 뒤로 혈압을 매분 주기적으로 재고 있어요')
L = D.S[5]['order']['lines']
if L[0]['en'].startswith("I'll listen"):
    L[0], L[1] = L[1], L[0]; D.n += 1
D.line(5, 2, "I'll listen to both sides to help confirm placement.", en="Along with it, I'll listen to both sides to help confirm placement.", ko='그것과 함께 위치 확인을 도우려고 양쪽을 들어 볼게요')
D.line(5, 3, 'Along with it, breath sounds are equal on both sides.', en='Those breath sounds are equal on both sides.', ko='그 호흡음이 양쪽 다 동일해요')
D.line(5, 4, 'With that confirmed, do you want the tube secured at this depth?', en='With both checked, do you want the tube secured at this depth?', ko='둘 다 확인했으니 이 깊이에서 튜브를 고정할까요?')
D.why(5, '위치 확인을 돕겠다고 알리고, 파형과 함께 양쪽 호흡음을 보고한 뒤, 확인이 끝났으니 이 깊이에서 고정할지 물어요.',
      '파형을 먼저 알리고, 위치 확인을 도우려고 양쪽을 들어 보겠다고 한 뒤, 호흡음을 보고하고, 이 깊이에서 고정할지 물어요.')
D.dk('5.4', 0, '위치 확인을 도우려고 양쪽을 살펴볼게요.', '기록을 도우려고 양쪽을 들어 볼게요.')
D.f('1.3', 'decoy', 'wears off', 'is labeled')
D.blank('1.3', {'cold': 'thirsty'})
D.f('1.3', 'why', '시간 약속 대신 once the medicine goes in으로 약이 들어간 때를 기준으로 말해 지킬 수 있는 안내가 돼요.',
    'once the medicine goes in처럼 기준이 되는 때를 말하면, 몇 분 뒤라고 약속하지 않고도 언제 졸릴지 알려 줄 수 있어요.')
D.dk('10.3', 0, '유도 직후 혈압이 많이 떨어졌어요.', '삽관 직후 혈압이 떨어졌어요.')
D.f('9.1', 'decoy', 'for the last attempt', 'for the next case')
D.f('3.5', 'decoy', 'a short case', 'for a short case')
D.f('2.5', 'decoy', 'twice', 'you need it twice')
D.f('8.3', 'decoy', 'with the strap', 'with the drape')
D.line(8, 1, "Let me help with the seal — tell me if you still have trouble ventilating.", en='On it — tell me if you still have trouble ventilating.', ko='바로 할게요 — 그래도 환기가 잘 안 되면 말씀해 주세요', note='응답')
D.why(8, '밀착을 돕겠다며 그래도 안 되면 말해 달라고 하고', '바로 하겠다며 그래도 안 되면 말해 달라고 하고')
D.line(1, 3, "You'll start to feel sleepy once the medicine goes in.", en="Once it's built up, the medicine goes in and you'll start to feel sleepy.", ko='산소가 채워지면 약이 들어가고, 졸린 느낌이 시작될 거예요')
L = D.S[2]['order']['lines']
if L[0]['en'].startswith('The laryngoscope'):
    L[0], L[1] = L[1], L[0]; D.n += 1
D.line(2, 1, 'Which size and blade would you like for that tube?', en='Which tube size and blade would you like?', ko='튜브 사이즈와 블레이드는 어떤 걸로 하시겠어요?')
D.line(2, 2, 'The laryngoscope and tube are ready and checked.', en='For that size, the laryngoscope and tube are ready and checked.', ko='그 사이즈로 후두경과 튜브가 준비되고 확인됐어요')
D.line(2, 3, "I'll set the stylet inside the tube for that size now.", en="With those checked, I'll set the stylet inside the tube now.", ko='그것들을 확인했으니 지금 튜브 안에 스타일렛을 넣어 둘게요')
D.why(2, '점검된 기구를 보고한 뒤 그 튜브의 크기를 묻고, 고른 크기에 맞춰 스타일렛을 넣고, 그렇게 마친 뒤 다 펼쳐 놓았다고 알려요.',
      '튜브 크기와 블레이드를 먼저 묻고, 그 크기로 점검된 기구를 보고한 뒤, 튜브에 스타일렛을 넣고, 그렇게 마친 뒤 다 펼쳐 놓았다고 알려요.')
D.dk('9.3', 1, '알겠습니다 — 다음 시도가 더 잘되게 장갑을 바꿀게요.', '알겠습니다 — 다음 시도가 더 잘되게 자리를 바꿀게요.')
D.f('9.5', 'why', "Let's take a breath로 함께 숨을 고르고 I'll reset으로 내 몫을 맡아, 시간이 얼마나 있는지는 단정하지 않아요.",
    "Let's take a breath로 함께 숨을 고르고, I'll reset으로 다시 준비하는 일은 내가 맡겠다고 바로 밝혀요.")
D.f('7.3', 'why', "He's not empty로 위험 요인을 먼저 알리고 will you로 물어, 마스크 환기를 건너뛸지는 마취과가 정하게 해요.",
    "He's not empty로 위험 요인을 짚고 will you로 물어, 마스크 환기를 건너뛸지는 마취과가 정하게 해요.")
D.f('8.1', 'tag', '턱 들기', '턱 밀어 올리기')
D.dk('8.5', 0, '턱을 들어 올리면 혀가 앞으로 나와요.', '턱을 들어 올리면 혀가 앞으로 딸려 올라가요.')
D.save()
