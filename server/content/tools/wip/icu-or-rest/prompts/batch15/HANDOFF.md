# 묶음 15 이어받기 메모 (메인 세션 compact·22:00 멈춤 대비)

- 브랜치 `content/2-9-or-batch15`(worktree `2-9-or-batch15-b578c0`), PR #54(초안, Refs #42), 스테이지 이슈 #42. 중재자 세션 id: local_9a67c4b2-3783-4a93-86f5-32b4c5a54a8b(보고는 SendMessage, 첫 줄 `[2-9 <상태>] … | 기다림: … | PR: …`).
- 주제: or-anaphylaxis(330, 105문장, 21상황 모두 동료 — 마취간호사 0~6·8·12·13·16·20, 마취과 의사 7·9~11·15·17~19, PACU 간호사 14) · or-pacu-emergence(370, 105문장, 환자 0·2·4·5·8·13, PACU 간호사 14상황, 마취과 의사 17).
- 결정 주체: 2026-12-22 22:00(KST) 전의 keyPhrase·seed 결정은 중재자(자동)가 권고 값으로 답한다(DECISIONS 2026-12-22 두 항목). 그 뒤의 질문과 결과 검토는 오너. 스테이지 문서에 결정자를 구분해 적는다.
- 순서(결정 14): Sonnet 저작 A‖B → combine_halves.py → verify_one_theme.py·kpcheck.py → Opus 검토 A‖B → keyPhrase·seed 결정 요청(`owner-decisions.md`) → Sonnet 수정 → Opus 교체(`../../../kp-2026-12-22b/` 또는 그날 날짜) → 정본 합침 → 독립 리뷰(Fable) → 재확인(Opus, 재확인 값도 다시 리뷰) → README·검토 요약 → AI_PROPOSED.
- 기준: `../../README.md`의 「묶음 15에 넘기는 기준」. 본보기: `../batch14/`, 역할 뒤집기는 `../batch12/`(선택 A)·`../batch10/`.
- or-anaphylaxis는 keyPhrase의 절반 가까이가 상대에게 내리는 지시라 seed나 en이 많이 바뀔 수 있다. 그러면 검토 B를 거치지 않은 값이 주제 대부분이 되므로 독립 리뷰를 셋 이상으로 나눈다.
- 용어: `draw up` 「뽑아 두다」, `code cart`·`crash cart` 「응급 카트」.
- 저작 지시문은 `gen_author.py`가 만든다(고칠 때는 스크립트를 고치고 다시 돌린다).
- 커밋에 공동작업 트레일러를 넣지 않는다. 체크포인트마다 커밋·push. STATUS·DECISIONS는 고치지 않는다.

## 진행
- 2026-12-22 20:25 저작 지시문 넷을 씀. Sonnet 저작 A‖B 넷을 백그라운드로 시작(id는 아래).
