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
  - 저작 에이전트 id: A anaphylaxis `a8d5d20cc356c6501` · B anaphylaxis `aa690fa8866286593` · A pacu-emergence `a002891ec664aac9a` · B pacu-emergence `a1c457046be276dd0`. 끝나면 `python3 ROOT/combine_halves.py ROOT/wip/icu-or-rest/or <주제>` → `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/<주제>.yaml` → kpcheck → 사실문 둘·표지·길이 세기 → 커밋 → 검토 A(2단계)·B.
- 2026-12-22 20:26 검토 A를 두 단계로 나눔(지시문 `gen_reviewA.py` → `reviewA-<주제>.md`). 1단계는 base와 seed만으로 §0(원문 대조)·§9(keyPhrase·seed 결정)를 쓰고, 2단계는 combine 뒤 같은 에이전트에 나머지를 이어 맡김. 저작과 나란히 돌려 결정 요청을 앞당기려는 것이고, 검토 A의 범위는 줄이지 않음. 1단계 id: anaphylaxis `aa5c43fd31186d247` · pacu-emergence `a93487f758776597c`(Opus, 결과 `or/fix-<주제>-A.md`).
  - 1단계가 끝나면: 두 주제의 선이 같은지 대조 → `owner-decisions.md`(본보기 batch12·batch14) → 중재자에게 `[2-9 질문]`.
- 2026-12-22 20:38 저작 A pacu-emergence 끝(`or/or-pacu-emergence.A.yaml`, 단어 149·뉘앙스 63, verify 통과). 저작 B 모양은 `_stats_b.py <파일>`로 센다. 검토 B 지시문은 `gen_reviewB.py`(STATS는 저작 B가 끝난 뒤 채우고 다시 돌림).
- 2026-12-22 20:40 저작 A anaphylaxis 끝(`or/or-anaphylaxis.A.yaml`, 단어 187·뉘앙스 63, verify 통과). 검토 A 2단계에서 볼 것: slider 8·11·14의 축(구체성·진행 정도)이 하나로 읽히는지, 태그를 뺀 door·small·arm.
- 2026-12-22 20:50 검토 A 1단계 pacu-emergence 끝(`or/fix-or-pacu-emergence-A.md` §0·§5-2·§9). 결정 요청서의 결정 4~6.
- 2026-12-22 20:52 검토 A 1단계 anaphylaxis 끝. `owner-decisions.md`(f6d17353)를 21:00에 중재자에게 `[2-9 질문]`으로 보냄. **답이 오면** 요청서 머리와 진행 기록에 결정자(22:00 전이면 「중재자(자동)」)와 함께 적는다.
- 2026-12-22 21:00 저작 B 둘 끝, combine·verify 통과, kpcheck 63/63 ×2(76e964ca). 이 다음에는 저작자 산출물을 다시 만들지 않는다(`build_*`·저작자 `run.sh`를 돌리면 옛 데이터로 덮어쓴다).
- 2026-12-22 21:05 검토 넷 시작(권고 값 기준, 지시문 `reviewA-stage2.md`·`reviewB-<주제>.md`): A 2단계 anaphylaxis `aa5c43fd31186d247` · pacu `a93487f758776597c`, B anaphylaxis `a17065f902f76e119` · pacu `a64643773e452cc9c`. 결과는 `or/fix-<주제>-A.md`·`-B.md`와 `or/_reviewB_<주제>_after.yaml`.
  - 끝나면: 결정 답과 다른 값이 있는지 대조 → 수정 지시문(본보기 `../batch14/fix.md`) → Sonnet 수정 둘. en이 바뀌는 keyPhrase 28문장은 수정에서 건드리지 않고 교체 단계가 새로 쓴다.
- 2026-12-22 21:0x 결정 답: 모두 권고 값(중재자(자동)). 요청서 머리에 적음. 독립 리뷰 지시문에 anaphylaxis 17.0·4.2·15.2 별도 판정을 넣을 것. 21:50이 되면 체크포인트 커밋·push 후 보고하고 멈춤.

- 2026-12-22 21:1x 교체 단계 준비물 `../../../kp-2026-12-22b/`: BRIEF, `_make_kp.py`→`or/kpdata-<주제>.yaml`(en 28·chunks 23, 검사 통과), `_make_seed.py`→`or/seed-<주제>.yaml`(135건, 정본 옛 값과 일치), `_apply_canon.py` 사본에 시험 적용함. 새 상대 값 `마취 테크`는 코드에 값 목록이 없어 그대로 받아들임(`persona.sub`는 자유 문자열, 대화 화면·인계에 그대로 표시).

- 2026-12-22 21:24 검토 A 2단계 pacu 끝(165e8232, 101건·HIGH 7). 검토 B pacu에 새 문장 18개와 ko 기준으로 v46 값을 맞춰 달라고 전달함. 수정 지시문은 `gen_fix.py`(pacu `fix-or-pacu-emergence.md` 만듦, anaphylaxis는 SPEC을 채워야 함). 「정할 것」 후보: pacu seed 13 goals 1, seed 7 goals 2(A §10).
- 2026-12-22 21:39 검토 A 2단계 anaphylaxis 끝(edc9b901, 117건·CRITICAL 2·HIGH 18). 두 검토 B에 A의 새 문장·ko·order 문제를 전달해 v46 값을 새 문장 기준으로 다시 쓰게 함. 수정 지시문 둘은 `gen_fix.py`로 만듦.
- **작업 세션이 정한 값(독립 리뷰 대상):** anaphylaxis 17.3 en `Start chest compressions if systolic is under 50, even with a pulse.`(A의 제안은 `Don't wait for the pulse to disappear to start chest compressions.`. 요청서가 기준을 17.3 문장에도 넣기로 했음), `w-disappear` 카드 삭제.
- **「정할 것」 후보:** pacu seed 13 goals 1, seed 7 goals 2(A §10) · anaphylaxis 8.1 `IV tubing`의 근거가 요청서에 적은 것보다 약함(NAP6 권고 20은 콜로이드 한정) · 17.0·4.2·15.2의 독립 리뷰 판정과 대안 문장.
- **2026-12-22 21:49 멈춤 지점(중재자 지시: 21:50 체크포인트, 22:00 정지).** 검토 A 둘은 끝났고, 검토 B 둘은 새 문장 기준의 값을 거의 다 쓴 상태에서 마지막 대조를 하던 중이다. 지금 커밋한 `_reviewB_<주제>_after.yaml`·`fix-<주제>-B.md`는 **중간본**이다(정본 변경 목록을 합치지 않아 verify_one_theme에서 V16만 걸린다). 이 줄 아래에 「검토 B 끝」이 없으면, 이어받을 때 두 검토자의 최종 보고가 있는지부터 보고 없으면 새 Opus 검토자에게 마지막 대조(목록과 사본의 값, 세기, order 이웃 줄 바꿔 읽기)를 맡긴다.
- **이어받는 순서:** ① 검토 B 결과를 읽고 `gen_fix.py`의 SPEC에 B 쪽 유의점을 더해 `python3 gen_fix.py` → ② Sonnet 수정 둘(`fix-<주제>.md`) → ③ 결과를 `wip/kp-2026-12-22b/or/base-*·in-*·changes-*`로 복사하고 Opus 교체 둘(BRIEF.md, 지시문은 `../batch14/kp-*.md`를 본떠 새로 씀) → ④ 정본 합침·검사 → ⑤ 독립 리뷰(Fable) → ⑥ 재확인(Opus)·재리뷰 → README·검토 요약 → 결과 검토 요청. 22:00 뒤의 질문과 결과 검토는 오너에게 간다.
- **검토 B 끝: or-anaphylaxis**(198건, 안전 111·정답 둘 16. 원본 결함은 167건). 최종 파일은 `or/fix-or-anaphylaxis-B.md`와 `or/_reviewB_or-anaphylaxis_after.yaml`(7c5be030의 중간본을 대신함). 수정 지시문(`gen_fix.py`의 SPEC)에 더할 것:
  - 사본 검사는 `or/_reviewB_or-anaphylaxis_verify.sh`로 한다. 변경 목록은 `_reviewB_or-anaphylaxis_changes-merged.yaml`(원래 36 + 43건)을 쓰고, 수정 단계가 43건을 `changes-or-anaphylaxis.yaml`에 더한다.
  - 사본에는 A의 문장 값(13문장 en, 17문장 ko, 4.2·15.2·17.0 why)과 단어 카드 47개(예문·`w-disappear` 삭제)가 들어 있다. A의 나머지 why, 단어 §3, 뉘앙스 §4는 사본에 없으니 A 문서에서 넣는다.
  - order 14의 넷째 줄은 B가 `any of those three`로 다듬었다(3·4줄을 바꿔 읽는 문제). B 값을 쓴다.
  - 교체 단계: 옛 keyPhrase 10문장(15.0·15.1·16.0·16.1·16.2·17.2·18.2·19.1·19.2·20.1)의 오답에 위험한 앞 단계 말이 남아 있어 옮기면 안 된다. 어간 14개가 상한 5회에 닿아 있다. chunks를 다시 자르는 6.0·7.0·18.0은 decoy도 바꾼다(값은 B 문서).
  - 독립 리뷰: 출처를 확인하지 못한 사실문 오답(14.0, 13.1, order 8, 17.x 등)은 B 문서 끝의 표에 있다.
- **검토 B 중단: or-pacu-emergence**(2026-12-22 21:57, 22:00 정지 지시로 멈춤. 최종 보고 없음). `or/fix-or-pacu-emergence-B.md`에는 21상황의 목록(276건: 안전 146·정답 둘 25·기타 73·새 문장 32), 세기, 새 사실문 표까지 다 있고, 값을 넣은 사본 `or/_reviewB_or-pacu-emergence_after.yaml`도 있다. 멈출 때 하던 일은 새로 쓴 오답을 그 문장의 정답과 견줘 다시 읽는 마지막 점검이다(고칠 곳 셋을 찾았다고 했으나 어디인지 파일에 남지 않았다).
- **다시 시작할 때 첫 할 일:** 새 Opus 검토자에게 pacu-emergence B의 마지막 점검만 맡긴다. ① 새로 쓴 오답을 같은 문장의 새 정답과 견줘 정답 둘·안전을 다시 읽기 ② order 21장의 이웃 줄 바꿔 읽기와 A의 HIGH(12·15·17)가 풀렸는지 ③ 목록과 사본의 값 대조, 세기 다시 하기. 사본 검사는 `or/_reviewB_or-pacu-emergence_verify/`(변경 목록을 합친 폴더)에서 한다. 이 점검과 나란히 or-anaphylaxis의 Sonnet 수정은 시작해도 된다(지시문에 위 「검토 B 끝: or-anaphylaxis」의 유의점을 먼저 더할 것).

## 재개 (2026-12-24)
- 오너가 「재개」라고 답함(중재자가 전함). **이제 자동 결정은 없다.** 새 keyPhrase·seed 변경이 필요하면 오너에게 `[2-9 질문]`으로 보고하고, 막지 않는 것은 결과 검토의 「정할 것」에 모은다. 척추마취 5.1·5.4의 ko(「뽑다」)는 오너 답 전이라 regional-spinal 정본을 고치지 않는다.
- 15:36 origin/master(073d48af)로 rebase하고 push(0fefc5b9). CI가 `ci.yml` 하나로 바뀜: 결과 검토 요청 전에 `ci-ok` 통과가 필요하고, 정본 합침 뒤와 머지 준비 때 worktree에서 `scripts/check`도 돌린다(기존 전체 검사는 그대로).
- 15:37 검토 B 마지막 점검 pacu(새 Opus, 지시문 `reviewB2-or-pacu-emergence.md`, 결과 `or/fix-or-pacu-emergence-B2.md`·`or/_reviewB2_or-pacu-emergence_after.yaml`)와 anaphylaxis Sonnet 수정(지시문 `fix-or-anaphylaxis.md`, 스크립트 `or/fix_or-anaphylaxis.py`)을 나란히 시작.
- **결과 검토의 「정할 것」에 넣을 것(중재자 확인 목록):** 8.1의 약해진 근거 · anaphylaxis 17.0·4.2·15.2의 안전 판정 · pacu 상황 13 목표에 산소·통증 확인 · 상황 7 목표의 「마취팀」→「마취과」 · 작업 세션이 정한 17.3 문장 · 새 상대 `마취 테크` · 마취과가 상대인 상황의 감소(20→8, 1→0).
- 15:50 anaphylaxis Sonnet 수정 끝(226715e7, 검사 통과·63/63). 교체 입력을 `kp-2026-12-22b/or/`에 두고 Opus 교체 시작(지시문 `kp-or-anaphylaxis.md`).
- 16:0x pacu 검토 B 마지막 점검 끝(`or/fix-or-pacu-emergence-B2.md`, 새 결함 56: 안전 24·정답 둘 20·기타 12. order HIGH 셋은 풀림). 작업 세션이 네 곳(17.1①·17.4①·19.1②·19.3 빈칸)을 따로 정해 수정 지시문에 넣음 → pacu Sonnet 수정 시작. **이 네 값과 B2가 새로 쓴 오답은 독립 리뷰에서 모두 본다.** `_review_input.py`·`_b_authored.py`는 pacu의 비교 기준을 `_reviewB2_…_after.yaml`로 바꿔 돌릴 것.
- 16:18 pacu Sonnet 수정 끝(검사 통과·63/63). 19.3 빈칸은 W18 때문에 `sterile` 대신 `folded`. 교체 입력을 `kp-2026-12-22b/or/`에 두고 pacu Opus 교체 시작(지시문 `kp-or-pacu-emergence.md`). anaphylaxis 교체는 진행 중.
- 16:3x anaphylaxis Opus 교체 끝(en 19·chunks 12, 위반 0·63/63). 작업 세션이 고친 것 둘: 16.1 ko 「…몇 분마다 반복하는 걸로 할까요?」(옛 ko가 간격을 묻는 말로도 읽힘)와 오답 둘, 18.2 why 「쓸지는 의사들이 정해요」. 독립 리뷰의 FOCUS에 넣을 것: 8.0 오답①(8.3과 겹침), 2.3 오답①(order 2 줄 3과 겹침), 16.0 오답①, 4.1 오답②, 단어 카드 ko 차이 넷(w-back·w-alongside·w-assign·w-secure).
- 16:4x anaphylaxis 독립 리뷰(Fable) 셋 시작: `fable-or-anaphylaxis-{1,2,3}.md` → `kp-2026-12-22b/REVIEW-fable-or-anaphylaxis-{1,2,3}.md`. pacu는 교체가 끝나면 gen_fable.py의 KP_PACU·FOCUS를 채우고 `_review_input.py`(비교 기준은 B2 전의 `_reviewB_…_after.yaml` 그대로 — B2가 쓴 56곳도 리뷰에 실리게)·`_split`·`_b_authored`를 돌린다.
- 2026-12-24 중재자 지시: 요청서 값과 달라진 keyPhrase ko·상대·첫 대사는 모두 `pending-decisions.md` A에 모은다(16.1부터). 세는 스크립트 `kp-2026-12-22b/_vs_request.py`. 영어 keyPhrase나 상대를 새로 바꿔야 하면 `[2-9 질문]`.
- 16:5x pacu Opus 교체 끝(en 9·chunks 11, 위반 0·63/63, 요청서와 다른 곳 0). pacu 독립 리뷰(Fable) 둘 시작.
- **리뷰 반영 때 함께 할 것(anaphylaxis):** order 줄 ko 84개의 끝 마침표를 뺀다(정본 30주제의 관례는 끝 마침표 없음, 물음표는 둔다). 줄 가운데 문장이 나뉜 곳은 정본 꼴(쉼표)로.

## 멈춤 (2026-12-24, 오너 「잠시 중단」을 중재자가 전함)
- **끝난 곳:** 두 주제의 Sonnet 수정과 Opus 교체(anaphylaxis 27c1e1eb, pacu ea03419b, 검사 통과·63/63 ×2). 정본은 바꾸지 않음.
- **중간에 멈춘 것:** Fable 독립 리뷰 다섯(anaphylaxis 셋, pacu 둘). `kp-2026-12-22b/REVIEW-fable-*.md`는 중간본, 검사 전(끝까지 쓴 것이 아님. 파일이 없으면 결과가 남지 않은 것).
- **다시 시작할 때 첫 할 일:** 남은 REVIEW-fable 파일이 어느 상황까지 썼는지 보고, `fable-<주제>-<n>.md` 지시문으로 못 본 범위만 다시 리뷰한다. 그다음 반영(anaphylaxis order ko 끝 마침표 빼기 포함) → 재확인 → 정본 합침.
