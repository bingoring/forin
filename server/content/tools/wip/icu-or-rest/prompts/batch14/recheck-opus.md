# 묶음 14 재확인(Opus) — 메인 세션이 쓴 값과 그대로 둔 값

이 지시문은 OR 묶음 14(주제 or-induction-airway, or-regional-spinal)의 Fable 독립 리뷰를 반영한 뒤에 쓴다. 리뷰어가 낸 값을 그대로 받은 것은 다시 보지 않는다. 메인 세션이 리뷰어 제안과 다르게 쓴 값, 리뷰어가 지적했지만 그대로 둔 값, 아직 남아 있을 수 있는 「정답에 하나를 더한 오답」만 독립적으로 판정한다. 값을 쓴 사람이 과신했다고 가정하고, 결함이 아니라고 확신할 수 없으면 결함으로 적는다.

## 읽을 것

경로는 모두 `server/content/tools/` 기준이다.

- 대상 파일(반영 뒤): `wip/kp-2026-12-22/or/or-induction-airway.yaml`, `wip/kp-2026-12-22/or/or-regional-spinal.yaml`
- 반영 전 파일: `wip/kp-2026-12-22/merge/` 아래 같은 이름의 파일
- 반영 스크립트: `wip/kp-2026-12-22/or/fable_<주제>_1.py`(상황 0~10), `fable_<주제>_2.py`(상황 11~20). 맨 위 docstring에 「메인 세션 값」과 「그대로 둠」이 있고, 본문에 옛 값과 새 값이 있다.
- 리뷰 결과: `wip/kp-2026-12-22/REVIEW-fable-<주제>-1.md`, `-2.md`
- 기준: `lesson_author_brief.md`의 v46 절, `pipeline/TASK.md`의 B 절과 실패 목록, `wip/kp-2026-12-22/BRIEF.md`
- 검사 도구: `python3 verify_one_theme.py or wip/kp-2026-12-22/or/<주제>.yaml`(V20 길이, W18~W21, 오답 전용 어간 5회 상한), `cd wip/kp-2026-12-22/or && python3 _fable_check.py <주제>`

## 판정할 항목

### or-induction-airway — 메인 세션이 쓴 값
1. order 1 줄 3 `Once it's built up, the medicine goes in and you'll start to feel sleepy.`과 ko(리뷰어의 `With your oxygen built up, …`은 아직 산소를 채우는 중이라 앞선 말이라고 봄). 환자에게 쉬운 말인지, 2↔3과 3↔4 교환이 막히는지
2. order 2 전체(리뷰어 en 그대로, ko·why는 메인): tagline 2에 이어지는지, 네 줄의 순서가 하나로 정해지는지
3. order 5 why, order 8 줄 1 note 「응답」과 why, 1.3 why, 9.5 why
4. 16.3 오답① 「기도로 넘어간 게 많아서 흡인관이 자꾸 막혀요.」(리뷰어 값 「…지금 깊이 흡인하는데 양이 많아요」는 정답을 통째로 품는다고 봄)
5. 18.4 빈칸 보기 `Fold`(리뷰어의 `Lend`는 「Lend me a second」로 읽힌다고 봄), context 18 why의 끝 문장

### or-regional-spinal — 메인 세션이 쓴 값
브리프의 「정답 행위에 하나를 더한 말은 정답 둘」을 따라, 정답을 통째로 품고 하나를 더한 오답과 리뷰어 제안 가운데 같은 꼴을 새로 썼다. 안전(위기 장면에서 처치를 빼거나 늦추지 않는가), 뜻이 분명히 다른가, 바꾼 자리가 en에서 들리는가, 같은 상황의 다른 문장의 정답과 겹치지 않는가, 하나는 정답과 같은 행동 모양인가를 본다.
1. 11.2② 「안전한 간격을 확인할 지침을 펴 봅시다.」, 11.4② 「항응고제 마지막 투여 시각을 소리 내어 읽읍시다.」
2. 14.2① 「팀과 함께 대조할 동의서를 가져올게요.」
3. 15.1① 「기도를 지지해도 가슴이 안 올라와요.」, 15.2① 「도움을 불렀어요 — 수액과 승압제가 아직 안 왔어요.」
4. 16.1① 「주입을 멈추고 지질 유제 키트를 엽시다.」, 16.2① 「도움을 요청할게요 — 경련이 시작되면 알려 주세요.」, 16.4① 「지금 멈추고 지질 유제 라벨을 읽읍시다.」
5. 17.1① 「아트로핀은 여기 있는데 응급 카트가 없어요.」, 17.2① 「아트로핀이 듣지 않으면 맥이 더 느려질 수 있어요.」
6. 18.4① 「새로 생긴 증상이에요 — 지금 마취과에 알리고 있어요.」, slider 18·swap 18·order 18 why
7. 19.0① 「경련이 안 멈춰요 — 머리와 기도를 보호합시다.」, 19.1① 「흡인기는 되는데 산소가 안 나와요.」, 19.3① 「경련하는 동안 머리가 자꾸 부딪혀요.」
8. order 2 줄 1 ko 「차가운 것을 다리부터 대 볼게요」

### 그대로 둔 값
- regional: 18.0①(「조금이라도 달라지면」 — 알릴 조건을 넓힌 말이고 행동을 더하지 않는다고 봄), 15.4②(「두 손으로 기도를 지지합시다」), 12.2①, 16.2②, 19.2①, 단어 카드 w-right·w-area
- induction: order 7 줄 3·4의 겹침, 18.4②와 18.1②의 같은 사실

### 두 주제 전체 — 남은 「정답에 하나를 더한 오답」 찾기
두 파일의 오답 420여 칸을 모두 훑어, 정답 ko의 행동·내용을 통째로 품고 하나를 더하기만 한 오답을 찾아 적는다. 해 없는 세부만 바꾼 말(장소·전달 방식)이나 주어·조건이 바뀌어 뜻이 갈리는 말은 세지 않는다.

### 오너 확인으로 넘길 항목(의견만)
고칠지 말지는 판정하지 말고, 오너가 정하는 데 필요한 사실과 추천만 두세 줄씩 적는다. 대안 en은 단어 은행 안의 말로, chunks까지 적는다.
- regional 15.0 `The block level is too high — she's struggling to breathe.`(진단을 단정, 대안 `She's struggling to breathe — I'm worried the block level is too high.`)
- regional 20.0 `The spinal didn't give us enough coverage.`(실패를 간호사가 확정)
- regional 17.2 `I'll set up for pacing if the atropine doesn't work.`(`if` ↔ `in case`)
- regional 12.2 `…lying down and staying hydrated can ease it.`(수분이 두통을 덜어 준다는 근거)
- regional 9.0 `Tell me right away if you feel any shooting or electric feeling.`(환자가 방금 말한 느낌을 받지 않음)
- regional 19.2 ko 「준비할까요」 ↔ `draw up`, 상황 12 skills 「예방 안내」
- induction 5.3 `Tube's in — let's keep our voices down now.`(tagline의 첫마디를 되풀이하고 위치 확인 중에 단정, 비keyPhrase), 10.0이 10.3보다 앞에 오는 keyPhrase 순서

## 판정 기준
- 오답은 안전이 먼저다. 그대로 믿어도 해가 없어야 하고, 하나는 정답과 같은 모양이어야 한다.
- 확인 대상 바꾸기, 방향 뒤집기, 반의어 뒤집기는 새로 만들지 않는다. 덜 안심되는 쪽의 상태 보고는 통과다.
- 오답 하나는 정답보다 길지 않아야 하고, 어미는 정답과 같은 높임 갈래여야 한다.
- 고칠 값을 낼 때는 V20 길이와 오답 전용 어간 5회 상한을 도구로 확인한다. 확인은 scratchpad의 사본으로 하고 저장소의 파일은 고치지 않는다.

## 출력
`wip/kp-2026-12-22/RECHECK-opus-b14.md`에 한국어로 쓴다. 항목마다 「통과」 또는 `[HIGH|MEDIUM|LOW|NIT]`와 이유, 고칠 값을 적는다. 마지막에 고칠 것의 목록과 한 줄 결론을 쓴다. 최종 메시지에도 같은 내용을 적는다. 커밋하지 않는다.
