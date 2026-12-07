# 묶음 12 결과 검토 오너 결정 반영 — 바뀐 값 독립 리뷰(Fable)

OR 묶음 12의 결과 검토에서 오너가 「추천대로」 답한 세 건을 메인 세션(Opus)이 반영했다. 바뀐 값만 작성자와 다른 모델로 리뷰한다. 바뀌지 않은 값은 이미 독립 리뷰와 재확인을 거쳤으므로 보지 않는다. 다만 바뀐 값 때문에 옆 값과 어긋나게 된 곳은 지적한다.

## 오너 결정(중재자 경유, 2026-12-07)

1. position-injury keyPhrase 1.0을 `The fibular head can compress the peroneal nerve.`에서 `The peroneal nerve can get compressed at the fibular head.`로 바꾼다. 뼈가 신경을 누른다는 말은 해부로 거꾸로이기 때문이다(신경은 등자 가장자리 같은 바깥 물체에 눌려 비골두에 대어 눌린다). 1.0의 chunks·빈칸·오답·why, 낱말 셋의 예문, order 1 줄 2를 맞춘다.
2. position-injury keyPhrase 6.2(`…a bit lower`)·10.1(`…down a notch`)을 각도 말(`Let's bring the arm board in a little.` 꼴)로 바꾼다. `lower`·「낮추다」가 받침대 높이로 읽히면, 받침대를 매트보다 낮춰 어깨가 젖혀지고 상완신경총이 당겨지는 쪽을 가르치기 때문이다. 6.4·10.4와 오답·decoy·order 6·10의 문자열을 함께 고친다.
3. positioning tagline 12를 `He's positioned — should I start draping?`에서 `He's positioned — should I go scrub in?`으로 바꾼다(seed만, 상대 sub 「수술 테크」는 그대로). 이미 스크럽한 테크에게 비멸균 부위(팔꿈치·발꿈치·엉치뼈) 패딩 확인을 시키는 장면이 되었기 때문이다.

## 읽을 것

경로는 `server/content/tools/` 기준이다. git worktree `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b`에서 일한다.

- 바뀐 값: `git diff 4a21fb34 ba9651d0 -- server/content/tools/wip/kp-2026-12-07/or/or-position-injury.yaml server/content/nurse/topics/or.yaml`(정본 diff에서는 position-injury의 상황 1·6·10과 positioning 상황 12만 보면 된다)
- 반영 스크립트: `wip/kp-2026-12-07/or/_owner_or-position-injury.py`(docstring에 결정과 이유), `wip/kp-2026-12-07/or/seed-or-positioning-r2.yaml`
- 결정의 근거: `wip/kp-2026-12-07/RECHECK-opus-b12.md`의 「오너 확인 항목」
- 기준: `lesson_author_brief.md`의 v46 절, `pipeline/TASK.md`의 B 절과 실패 목록, `wip/kp-2026-12-07/BRIEF.md`
- 검사 도구: `verify_lesson_content.py`의 `length_tell`(V20), `_ko_stems`(W19), `check_theme_repetition`(W18~W21)

## 볼 것

- 사실: 새 1.0과 order 1 줄 2가 해부로 맞는가. 새 6.4②(받침대는 매트와 같은 높이)·10.4②(매트보다 낮으면 어깨가 뒤로 젖혀짐)·6.2②(각도는 잠금을 풀고 조절)가 사실인가. 기억에 기대면 「기억」이라고 적는다.
- 각도 말: `bring the board in`·`closer in`·`in a notch`, 「몸 쪽으로 모으다」가 외전 각도를 줄이는 말로 자연스럽게 읽히는가. 높이로 읽히는 말이 상황 6·10에 남았는가.
- 정답이 하나인가: 새 문장의 오답·빈칸·decoy를 조립했을 때 ko와 같은 문장이나 장면에서 맞는 다른 문장이 되지 않는가. 오답이 정답 행동을 품거나 범위만 넓히지 않는가.
- 오답 기준: 그대로 믿어도 해가 없어야 하고, 하나는 정답과 같은 모양이어야 한다. 확인 대상 바꾸기, 방향 뒤집기, 반의어 뒤집기를 새로 만들지 않는다. 모양 단서(「~려고」·「~기 전에」·「~기에 앞서」·「~면」)를 새로 늘리지 않는다. 오답 하나는 정답 길이 이하여야 한다(공백 뺀 글자 수).
- order 6·10·1: 인접한 두 줄을 바꿔 읽어도 자연스러우면 결함이다.
- 뉘앙스 6·10: slider 보기의 세기 순서와 정답 위치, swap 보기·notes·ko·why가 서로 맞는가.
- tagline 12: 새 tagline 뒤에 12.0과 order 12 줄 1이 자연스럽게 이어지는가. 상대가 학습자의 keyPhrase를 먼저 말하지 않는가. persona(speakingStyle 「다음 단계를 묻는다」)와 맞는가.
- 장면과 동떨어진 decoy를 고치자는 제안은 하지 않는다(일괄 정비로 넘김).

## 쓸 것

- 결과는 `wip/kp-2026-12-07/REVIEW-fable-owner-b12.md` 한 파일에만 쓴다. 다른 파일은 읽기만 하고, 커밋하지 않는다.
- 항목마다 심각도(CRITICAL·HIGH·MEDIUM·LOW·NIT)와 근거, 바로 넣을 수 있는 제안 값을 적는다. 제안 값은 yaml 사본(`/private/tmp/claude-501/s/078067594189/scratchpad/` 아래)에 넣어 V20·W18~W21·오답 전용 어간 상한을 다시 센다.
- 세 결정의 범위를 넘는 판단(다른 keyPhrase를 바꿔야 한다, 결정 자체가 틀렸다 등)이 필요하면 따로 「범위 밖」 절에 적는다.
- 맨 끝에 종합 판정을 한 단락으로 쓴다.
- 사용자에게 보이는 글은 한국어로 쓴다.
