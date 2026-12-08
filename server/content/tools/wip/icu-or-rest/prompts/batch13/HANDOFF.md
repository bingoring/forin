# 묶음 13 이어받기 메모 (메인 세션 compact 대비)

- 브랜치 `content/2-9-or-batch13`, PR #51(초안, Refs #42), 스테이지 이슈 #42. 중재자 세션 id: local_9a67c4b2-3783-4a93-86f5-32b4c5a54a8b(보고는 SendMessage, 첫 줄 `[2-9 <상태>] … | 기다림: … | PR: …`).
- 주제: or-esu-grounding(250, 126문장, 전부 동료) · or-hypothermia(290, 112문장, 환자 1상황 = 5).
- 순서(결정 14): Sonnet 저작 A‖B(2026-12-07 시작) → combine_halves.py → verify_one_theme.py → Opus 검토 A‖B(tagline·persona·keyPhrase 대조, 새 tagline이 말한 처치가 오답·빈칸에 있으면 정답 둘) → Sonnet 수정 → keyPhrase·seed 결정(오너, 중재자 경유, 턴 종료) → Opus 교체(kp 폴더 `../kp-<날짜>/`) → 정본 합침(merge_dept_lessons.py or … --replace, changes 복사, gencontent, verify_lesson_content.py --dept or --baseline HEAD·origin/master --changes changes/or, go test ./..., npx jest src/theme/contentIcons.test.ts, kpcheck.py 63/63) → 독립 리뷰(Fable, 작성자와 다른 모델, waypoint:review-gate; 대상: 검토 B를 거치지 않은 값·바꾼 keyPhrase·seed가 바뀐 상황 전부·검토 B가 쓴 사실문 오답; 상황 0~10·11~20 나눔) → 리뷰어와 다르게 넣은 값은 Opus 재확인 → README 묶음 13·남은 OR 7주제·검토 요약 → AI_PROPOSED 보고.
- 본보기: `prompts/batch12/`(reviewA·reviewB·fix·kp·fable·gen_fable.py·recheck-opus·owner-decisions), `../kp-2026-12-07/`(BRIEF·_review_input.py·_b_authored.py·RECHECK).
- 검토 A 범위에 넣을 의심 후보는 저작 지시문 「지킬 것」의 목록과 진행 기록 2026-12-07 항목에 있다. hypothermia 20(38.5)은 마취과 알림·감별 필요 여부를 원문으로 판정(조회일·URL·확인 수준 기록).
- 커밋에 공동작업 트레일러를 넣지 않는다. 체크포인트마다 커밋·push. STATUS·DECISIONS는 고치지 않는다.
- (지난 상태) 저작 A‖B 네 개(Sonnet, 백그라운드) 실행 중. 검토 A 지시문 둘(`reviewA-*.md`)은 써 둠(changes 건수만 저작 뒤 채우면 됨). 검토 B 지시문은 저작 B 결과(세기·개별 문제)를 보고 `batch12/reviewB-or-positioning.md` 본보기로 쓸 것 — 첫 일은 저작 B가 돌려준 모양 단서·사실문 둘·길이 규칙 위반을 줄이는 것.
- 저작이 끝나면: `python3 ROOT/combine_halves.py ROOT/wip/icu-or-rest/or <주제>` → `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/<주제>.yaml` → 커밋 → 검토 A‖B(Opus) 네 개.
- 2026-12-07 저작 A‖B·합침 끝(두 주제 검사 통과·63/63, 사실문 둘 hypothermia 29·esu 31), 검토 B 지시문 둘(f9300333·42cf8f1c), Opus 검토 A‖B 네 개 실행 중. 결과 파일: `or/fix-<주제>-A.md`·`or/fix-<주제>-B.md`·`or/_reviewB_<주제>_after.yaml`. 다음: Sonnet 수정(본보기 `prompts/batch12/fix-*.md`) → 오너 결정 요청서(`prompts/batch12/owner-decisions.md` 본보기)
- 2026-12-08 사용량 한도로 멈춘 검토 네 건을 같은 에이전트로 재개(85286c5c). 검토 A 둘 끝(esu db58b554, hypothermia ae4b146c). 결정 요청서 `owner-decisions.md`(결정 1~6) → 중재자 질문. 검토 B 둘 실행 중.
- 수정 지시문에 넣을 것: (1) YAML에 on/off/yes/no를 따옴표로 쓰고 끝나면 목록 필드의 불리언·문자열 `True`/`False`를 다시 찾기(esu W1 두 곳). (2) hypothermia 20은 검토 A N5가 이김 — 가온을 끄거나 치우는 말이 원문의 바른 행동이므로, 검토 B 사본의 20.x 오답·빈칸·order에 「가온 끄기」가 오답으로 남았으면 정답 둘로 보고 고친다. (3) 검토 A가 「B에게 넘길 것」으로 적은 문장 목록.
- 교체 단계(kp 지시문)에 넣을 것: 새 tagline을 **수정 뒤의** 오답·빈칸·decoy와 다시 대조(검토 A는 검토 B 전 값과 대조함).

- 2026-12-08 오너 답 「권고대로」(5d5e5f8e). 검토 B 둘 커밋(22cfbae1·bf522ca1), 수정 지시문 둘(2a7e7723·20f6996e), 교체 폴더 `../../kp-2026-12-08/`(fe8c3c87), 교체 지시문 `kp-<주제>.md` 둘(37d4234c), Fable 생성 스크립트 뼈대 `gen_fable.py`(3508b731, 주제별 값·FOCUS는 교체 결과를 본 뒤 채움). hypothermia Sonnet 수정 끝·메인 판정 2칸(aee6e84e) → `kp-2026-12-08/or/`에 base·in·changes 복사 → Opus 교체(hypothermia) 실행 중. esu Sonnet 수정 실행 중 — 끝나면 같은 검증(verify_one_theme·kpcheck·불리언·keyPhrase en/chunks 변경 0·새 v46 값 판정) → 커밋 → 복사 → Opus 교체(esu).
- Fable FOCUS에 넣을 hypothermia 값: 5.3·9.2·17.4 새 v46 필드, 5.3 빈칸 보기 high(넣으면 고열인데 데우자는 말), 20.3 빈칸 보기 today(넣어도 말이 됨), 메인 값 20.3 오답①(「아까부터」)·9.2 빈칸 hourly.
- 2026-12-08 esu Sonnet 수정 끝·메인 판정 3칸(56b87e31) → `kp-2026-12-08/or/`에 복사 → Opus 교체(esu) 실행 중. 두 교체 담당이 끝나면: 새 K 문장 blank·decoy·distractorsKo 직접 판정 → `_review_input.py`·`_b_authored.py`로 리뷰 입력(정본 바꾸기 전) → `_apply_canon.py kp`·`seed` → merge/ → 합침·검사 → gen_fable.py 채워 Fable 넷.
- Fable FOCUS에 넣을 esu 값: 검토 A로 바뀐 10문장(1.3·1.4·5.4·11.3·11.5·15.4·16.4·17.5·19.3·19.5)과 ko만 바뀐 문장의 v46 필드, 9.2 빈칸 warm·오답②, 관형절을 사실문·앞 단계로 바꾼 20칸(때 절 오답 4→12), 메인 값 1.3 오답②·13.2 gloves·20.2 reprint, 19.3과 새 K6 19.1 겹침.
