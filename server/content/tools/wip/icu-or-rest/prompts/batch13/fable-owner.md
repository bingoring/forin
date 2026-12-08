# 묶음 13 결과 검토 오너 결정 반영 — 바뀐 값 독립 리뷰(Fable)

OR 묶음 13의 결과 검토에서 오너가 「추천대로」 답한 정할 것 3을 메인 세션(Opus)이 반영했다. 바뀐 값만 작성자와 다른 모델로 리뷰한다. 바뀌지 않은 값은 이미 독립 리뷰와 재확인을 거쳤으므로 보지 않는다. 다만 바뀐 값 때문에 옆 값과 어긋나게 된 곳은 지적한다.

## 오너 결정(중재자 경유, 2026-12-08)

or-esu-grounding 상황 17(소작기 오작동 화재 위험, 상대는 스크럽테크 Tom Riley)에서:
- 17.3 ko, 17.4 ko, order 17 줄 1 ko를 keyPhrase 17.0 ko처럼 「소작기 사용을 멈추세요」 쪽으로 맞춘다. 「소작기를 끄세요·차단하세요」는 멸균 영역의 스크럽테크에게 발생기를 끄라는 말로 읽히는데, 발생기 전원은 멸균 영역 밖의 순회간호사(학습자) 몫이기 때문이다.
- goals 17[0]을 「소작기 사용을 즉시 멈춰 발화를 막는다」로 바꾸고, goals 17[1]에 「소화 준비」를 더한다(식염수·소화기 문장 17.2·17.5가 goal 2 아래에 있다).
- ko를 바꾼 문장의 changes 항목, 예문 ko(exKo) 연쇄, 같은 모양의 오답을 함께 맞춘다. keyPhrase(17.0 포함)와 17.3·17.4의 en은 바꾸지 않는다.

## 읽을 것

경로는 `server/content/tools/` 기준이다. git worktree `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5`에서 일한다.

- 바뀐 값: `git diff ee43b29d e7fc2b77 -- server/content/tools/wip/kp-2026-12-08/or/or-esu-grounding.yaml server/content/nurse/topics/or.yaml`(정본 diff에서는 or-esu-grounding 상황 17과 단어 w-smell·w-ignite·w-worse만 보면 된다)
- 반영 스크립트: `wip/kp-2026-12-08/or/_owner_or-esu-grounding.py`(docstring에 결정과 이유), `wip/kp-2026-12-08/or/seed-or-esu-grounding-r2.yaml`
- 결정의 근거: `wip/kp-2026-12-08/RECHECK-opus-b13.md`의 「오너 확인 항목」, `docs/waypoint/02-construction/09-lesson-four-steps.md` 맨 위 검토 요약의 정할 것 3
- 기준: `lesson_author_brief.md`의 v46 절, `pipeline/TASK.md`의 B 절과 실패 목록, `wip/kp-2026-12-08/BRIEF.md`
- 검사 도구: `verify_lesson_content.py`의 `length_tell`(V20), `_ko_stems`(W19), `check_theme_repetition`(W18~W21), 바뀐 문장 점검 `wip/kp-2026-12-08/or/_fable_check.py or-esu-grounding`

## 볼 것

- 번역: 새 17.3 ko 「연기 냄새가 나고 산소가 고여 있으니 발화 전에 소작기 사용을 멈추세요.」가 en `I smell smoke and there's oxygen pooling, kill the ESU before this ignites.`를, 새 17.4 ko 「위험이 더 커지기 전에 지금 사용을 멈추세요.」가 en `Deactivate it now, before the risk gets worse.`를 빠짐없이 옮기는가. 「사용을 멈추세요」가 스크럽테크에게 하는 말로 자연스러운가(스크럽테크가 실제로 할 수 있는 일인가).
- 정답이 하나인가: 새 오답 17.3① 「…소작기 사용을 멈추세요」(연기가 짙어짐), 17.4② 「사용을 멈춘 소작기는 다시 켜지 마세요.」가 en과 갈리고, 정답 행동을 품거나 범위만 넓히지 않는가. 메인 세션이 V20 때문에 낱말만 더한 사실문 오답 17.3② 「산소가 고여 있는 곳에서는…」·17.4① 「이런 위험은 시간이 갈수록 더 커져요.」가 뜻을 바꾸지 않았는가.
- 오답 기준: 그대로 믿어도 해가 없어야 하고, 하나는 정답과 같은 모양이어야 한다. 확인 대상 바꾸기, 방향 뒤집기, 반의어 뒤집기를 새로 만들지 않는다. 모양 단서(「~기 전에」·「~면」·「~ㄹ수록」·「~ㄹ + 명사」)를 새로 늘리지 않는다. 오답 하나는 정답 길이 이하여야 한다(공백 뺀 글자 수).
- 연쇄: tag(17.0 「즉시 멈춤」, 17.4 「지금 멈춤」), order 17 줄 1 note 「멈춤」·why 첫 구절, 단어 셋의 exKo가 새 ko와 맞는가. 상황 17에 「끄세요·차단」이 남았는가(17.2② 「…작은 불을 끄는 데 써요」는 소화 이야기라 대상이 아니다).
- order 17: 인접한 두 줄을 바꿔 읽어도 자연스러우면 결함이다.
- goals: 새 goals 17[0]·[1]이 문장의 goal 번호(17.0·17.3·17.4 → 1, 17.1·17.2·17.5 → 2)와 맞는가. brief 17 「소작기 오작동과 발화 위험을 즉시 차단하세요.」는 위험을 막는다는 뜻이라 그대로 두었는데, 새 goals와 어긋나는가.
- 장면과 동떨어진 decoy를 고치자는 제안은 하지 않는다(일괄 정비로 넘김).

## 쓸 것

- 결과는 `wip/kp-2026-12-08/REVIEW-fable-owner-b13.md` 한 파일에만 쓴다. 다른 파일은 읽기만 하고, 커밋하지 않는다.
- 항목마다 심각도(CRITICAL·HIGH·MEDIUM·LOW·NIT)와 근거, 바로 넣을 수 있는 제안 값을 적는다. 제안 값은 yaml 사본(`/private/tmp/claude-501/s/856081015938/scratchpad/fable-owner-b13/` 아래)에 넣어 V20·W18~W21·오답 전용 어간 상한을 다시 센다.
- 결정의 범위를 넘는 판단(keyPhrase나 en을 바꿔야 한다, 결정 자체가 틀렸다 등)이 필요하면 따로 「범위 밖」 절에 적는다.
- 맨 끝에 종합 판정을 한 단락으로 쓴다.
- 사용자에게 보이는 글은 한국어로 쓴다.
