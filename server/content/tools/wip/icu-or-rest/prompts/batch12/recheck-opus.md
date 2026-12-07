# 묶음 12 재확인(Opus) — 메인 세션이 쓴 값과 그대로 둔 값

이 지시문은 OR 묶음 12(주제 or-positioning, or-position-injury)의 Fable 독립 리뷰를 반영한 뒤에 쓴다. 리뷰어가 낸 값은 그대로 받았으므로 다시 보지 않는다. 메인 세션이 리뷰어 제안과 다르게 쓴 값과, 리뷰어가 고치자고 했지만 그대로 둔 값만 독립적으로 다시 판정한다.

## 읽을 것

경로는 모두 `server/content/tools/` 기준이다.

- 대상 파일(반영 뒤 결과): `wip/kp-2026-12-07/or/or-positioning.yaml`, `wip/kp-2026-12-07/or/or-position-injury.yaml`
- 반영 스크립트: `wip/kp-2026-12-07/or/_fable_or-positioning.py`, `wip/kp-2026-12-07/or/_fable_or-position-injury.py`. 맨 위 docstring에 「메인 세션이 쓴 값」과 「그대로 둔 것」이 범위별로 적혀 있고, 본문 주석에 항목마다 옛 값과 새 값이 있다.
- 리뷰 결과: `wip/kp-2026-12-07/REVIEW-fable-or-positioning-1.md`, `-2.md`, `REVIEW-fable-or-position-injury-1.md`, `-2.md`. 리뷰어가 왜 고치자고 했는지와 제안 값이 여기에 있다.
- 기준: `lesson_author_brief.md`의 v46 절, `pipeline/TASK.md`의 B 절과 실패 목록, `wip/kp-2026-12-07/BRIEF.md`
- 검사 도구: `verify_lesson_content.py`의 `length_tell`(V20), `_ko_stems`(W19, 오답 전용 어간 5회 상한, 의문사·숫자 7회), `check_theme_repetition`(W18~W21)

## 판정할 항목

### or-position-injury

메인 세션이 쓴 값:
1. order 4 줄 2·3의 ko와 order 4 why(en은 리뷰어 값)
2. order 3 줄 3 ko(en은 리뷰어 값)
3. order 7 줄 2 en·ko(리뷰어 값 「줄 끝에 under them」을 문장에 맞춤)
4. 14.0 오답① 「압력점에 실린 압박을 덜도록 패드를 한 겹 더 댈게요.」(리뷰어 값은 「~기 전에」 표지를 늘려서 쓰지 않음)
5. 14.3 오답② 「살짝 자세를 바꾸고 마취과에 알릴게요.」(리뷰어 값은 「~려고」 표지를 늘려서 쓰지 않음)
6. order 13 why, order 14 줄 2 ko, order 15 줄 2 ko, order 19 줄 3 ko

그대로 둔 값:
7. 17.4 오답①(위기 호출 문장이라 사실문 오답 둘을 둠), 15.2 빈칸(제안 `co-sign`·`witness`는 장면에서 정답이 될 수 있다고 봄), 20.4 오답②(제안 값이 「~기 전에」를 늘림)
8. tagline 9(오너가 승인한 seed), order 1 줄 2·3(NIT)

### or-positioning

메인 세션이 쓴 값:
1. slider 9 why 끝 문장
2. 9.4 오답② 「양팔을 몸 옆에 붙이면 팔 받침대는 치워 둬요.」(리뷰어 값은 사실이 불확실하다고 봄)
3. 9.4 오답①과 1.3 오답②: 리뷰어 값에서 낱말만 바꿈(패드 → 수건, 시트 → 담요, W19 때문)
4. 2.1 why 끝 문장, 10.0 오답②
5. order 14 줄 3 ko, order 15 줄 3 ko, order 17 why

그대로 둔 값:
6. 8.0 오답①, 8.5 오답①(리뷰어 값은 확인하는 방법이라 정답 둘이라고 봄), 9.2 decoy `on the pad`, 9.5 오답①
7. persona 16 speakingStyle(NIT, 오너가 승인한 seed), 20.3 why 덧붙임(NIT), 「다음 단계」 꼴 오답 17칸(주제 단위 MEDIUM, 일괄 정비로 넘김)

### 오너 확인으로 넘길 항목(의견만)

다음은 오너가 정할 일이다. 고칠지 말지는 판정하지 말고, 오너가 정하는 데 필요한 사실과 선택지만 짧게 적는다.
- position-injury keyPhrase 1.0 `The fibular head can compress the peroneal nerve.`(해부로는 신경이 비골두에 대어 눌린다)
- position-injury 6.2·10.1의 `lower`·`bring … down`(받침대를 매트 아래로 내린다는 말로도 읽힘)
- positioning tagline 12(수술포를 덮겠다는 테크는 이미 스크럽한 상태일 가능성이 높은데, order 12가 그 테크에게 비멸균 부위 패딩 확인을 시킴)

## 판정 기준

- 오답은 안전이 먼저다. 그대로 믿어도 해가 없어야 하고, 하나는 정답과 같은 모양이어야 한다.
- 확인 대상 바꾸기, 방향 뒤집기, 반의어 뒤집기(규칙 ⑤)는 새로 만들지 않는다.
- 정답 행동에 하나를 더한 말이나 범위만 넓힌 말은 정답 둘로 본다.
- 모양으로 걸러지는 표지를 새로 늘리지 않는다. position-injury는 「~려고」·「~기 전에」 단계 표지, positioning은 「~면」 조건·때 절이다.
- order는 인접한 두 줄을 바꿔 읽었을 때 자연스러우면 결함이다. 순서가 하나로만 읽혀야 한다.
- 대화 상대를 학습자의 말에서 3인칭으로 부르지 않는다.
- 장면과 동떨어진 decoy를 고치자는 제안은 일괄 정비로 넘긴다. decoy 기준을 넓히지 않는다.

## 쓸 것

- 결과는 `wip/kp-2026-12-07/RECHECK-opus-b12.md` 한 파일에만 쓴다. 다른 파일은 읽기만 하고, 커밋하지 않는다.
- 항목마다 「통과」 또는 「고칠 것: [심각도]」를 머리에 적고, 근거를 쓴다. 고칠 것에는 바로 넣을 수 있는 값을 준다.
- 제안 값은 대상 yaml을 scratchpad 사본으로 복사한 뒤 그 사본에 넣어서 V20·W18~W21·오답 전용 어간 상한을 다시 센다. 넘는 것이 있으면 다른 값을 찾는다.
- 맨 끝에 종합 판정을 한 단락으로 쓴다(고칠 것의 수와 심각도, 그대로 내보내도 되는지).
- 사용자에게 보이는 글은 한국어로 쓴다.
