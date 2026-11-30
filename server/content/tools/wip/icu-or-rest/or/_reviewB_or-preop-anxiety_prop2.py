# S3~S5 — 원래 모양(SH)과 제안값(P·O)
SH.update({f'{s}.{j}':'SS' for s,n in ((3,6),(4,5),(5,5)) for j in range(n)})
P.update({
'3.1': {'d2': dict(new='이제 촛불을 끄듯이 길게 숨을 내쉬어 봐요.', cat='기타',
        why="'촛불을 끄듯이 … 들이마셔 봐요' — 촛불을 끄면서 들이마실 수는 없어 논리로 걸러짐. 들리는 자리(gently)를 다른 방법으로")},
'3.2': {'blank': dict(new=['more','other','hard','odd'], cat='정답둘',
        why="last·final — 'let's do that a few final/last times'(마지막으로 몇 번 더)는 이 장면에서 같은 뜻으로 통함. late는 비문. 문법은 맞고 뜻이 틀린 말로")},
'4.0': {'blank': dict(new=['travel','work','scrub','stay'], cat='기타',
        why="sleep — 'Your husband can sleep with you'는 성적인 뜻으로 읽힘(V21 취지). sing은 우스운 말. 장면에서 틀린 말로(eat는 금식 환자에게 먹어도 된다는 말로 읽혀 피함)")},
'4.1': {'blank': dict(new=['cafeteria','clinic','lounge','pharmacy'], cat='기타',
        why="garage — 'family garage'는 우스운 말이라 걸러짐. 같은 분야(병원 안 장소)의 틀린 명사로")},
'4.3': {'d2': dict(new='가족분들은 1층 대기실에서 계속 기다리실 수 있어요.', cat='기타',
        why="'잠시만' — '계속'의 반대말로 뒤집은 오답(⑤). 들리는 자리(same)를 장소로")},
'5.2': {'d2': dict(new='상태가 안정되고 깨어나시면 창가로 옮겨 드릴게요.', cat='기타',
        why="두 오답(25·23자)이 모두 정답(22자)보다 김. 또 '깨어나시면 수술실로'는 논리로 걸러짐. 들리는 자리(your room)를 해 없는 장소로")},
})
O.update({
3: dict(cat='기타', why="3↔4 교환이 자연스러움('숨 쉴 때마다 몸이 편안해질 거예요 → 잘하고 계세요, 몇 번 더 해 봐요'). 4줄이 3줄의 '몇 번 더'를 가리키게",
   lines={3:{'en':"Each of those extra breaths will help your body relax a little more.",'ko':'그렇게 더 쉬는 숨마다 몸이 조금씩 더 편안해질 거예요'}},
   why_new="코로 들이쉬는 것부터 시작하고, 이어서 내쉬는 방법을 안내하고, 한 바퀴를 마친 환자를 격려하며 반복을 청한 뒤, 그 반복이 주는 효과를 알려요."),
})
