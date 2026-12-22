# ICU·OR 나머지 66주제 — 한 번에 저작 작업 공간 (2026-10-16 중단, 다른 세션에서 이어 감)

공정은 `../../pipeline/README.md` "한 번에 저작"(파일럿 `../icu-or-pilot/REPORT.md`):
Sonnet 저작 A(단어·뉘앙스) ‖ B(문장 낱장·order) → `combine_halves.py` → `verify_one_theme.py` → Opus 검토 A ‖ B
(+ 부서마다 1주제 Fable 판정) → Sonnet 수정 → 검사 → **정본 합치기는 사람(메인 세션)이** `merge_dept_lessons.py <부서> <디렉터리> --replace`.

## 상태 (2026-10-16 Workflow 중단 시점)

| 상태 | 주제 |
|---|---|
| **정본 합침(2026-10-25 묶음 1)** | icu-ards-proning · icu-arrhythmia · icu-cardiogenic |
| **정본 합침(2026-10-26 묶음 2)** | icu-hemodynamics · icu-mech-ventilation · icu-resp-support · icu-sedation · icu-shock |
| A만 끝남 → **B 저작부터** | icu-airway · icu-delirium |
| 저작 중 끊김 → **처음부터** | icu-infection-prevention · icu-pain-nonverbal · icu-post-arrest(Fable 표본) · icu-sepsis |
| 미착수 | ICU 나머지 19 + OR 33 전부(or-massive-transfusion = Fable 표본) |

- 끊긴 반쪽의 중간 파일은 `partial-killed/`로 옮겨 두었다(읽지 말 것 — 다시 저작하면 새로 만든다. 다 끝나면 지워도 됨).
- ICU 옛 v45 저작 8주제(`../icu-v45b/`)는 쓰지 않고 다시 저작한다(사용자 결정 '제안대로').

## 이어 가는 법 (다른 세션)
1. 이 폴더의 `workflow.js`와 `args.json`을 쓴다. 저작 단계는 `haveA`/`haveB`가 true인 반쪽을 건너뛴다(args.json에 위 상태가 이미 반영됨).
   Workflow 도구에 `script`로 workflow.js 내용을, `args`로 args.json 내용을 넘긴다(Workflow는 사용자가 opt-in해야 함 — 2026-10-16 "workflow로 돌려줘"로 허락받음, 새 세션에서는 다시 확인).
2. 주의: Workflow는 파이프라인이라 멈추라는 말을 받으면 **TaskStop 말고는 새 에이전트를 막을 방법이 없고, 멈추면 돌던 것도 끊긴다.**
   한 번에 다 돌리기 싫으면 args의 topics를 10~15개씩 잘라 넘길 것.
3. 끝나면: 주제별 `verifyPass` 확인 → `merge-<부서>/`에 `<주제>.yaml`만 모아 `merge_dept_lessons.py <부서> merge-<부서> --replace`
   → `changes-<주제>.yaml`을 `../../changes/<부서>/`로 복사 → `go run ./cmd/gencontent` →
   `verify_lesson_content.py --dept <부서> --baseline HEAD --changes changes/<부서>` 위반 0 → `go test ./...` → 시뮬레이터 표본 → PR.
4. 검토(fix-*.md)·판정(judge-*.md)의 **keyPhrase 결정 필요** 항목을 모아 사용자에게 묻는다(파일럿 9건 패턴: 단정 위로, 기증 제안, 의사 판단을 간호사 1인칭으로 등).

## 묶음 진행 기록 (2026-10-25~, Workflow 없이 메인 세션이 서브에이전트로 같은 단계를 돌림)

- 이 기기에는 PyYAML이 없어 세션 venv의 python을 썼다. workflow.js의 ROOT(`/Users/ywyeom/private/forin`)는 다른 기기 경로라 프롬프트에서 바꿔 넘겼다.
- **묶음 1 (ICU 3주제)**: combine·verify 통과 → Opus 검토 A‖B → Sonnet 수정 → 메인 세션이 verify 재실행 + keyPhrase en 원문 대조(63/63) → `merge-icu/`로 합침.
  | 주제 | 검토 A(안전) | 검토 B(안전) | changes | 단어 |
  |---|---|---|---|---|
  | icu-ards-proning | 142(8) | 77(38) | 120 | 262→251 |
  | icu-arrhythmia | 158(6) | 80(56) | 121 | 267→264 |
  | icu-cardiogenic | 80(3) | 55(24) | 94 | 264→255 |
  fix_*.py는 수정 전 원본을 세션 scratchpad 백업에서 읽는다(재실행 불가 — 결과 yaml이 정본).
- keyPhrase 결정 대기(en·chunks 미변경): ards S19.1(RT 역할)·S16.0/16.2(앙와위 전 압박)·S10.2(good lung) · arrhythmia 12.1(won't→shouldn't feel)·13.1(most likely)·11.1(safe margin)·12.0(DOAC) · cardiogenic 급성 출혈 "Hold the heparin…"(why에 오더·프로토콜 명시로 임시 대응).
- **묶음 2 (ICU 5주제, 2026-10-26)**: 같은 공정. 수정 지시에 고치기 전 원본 `<주제>.pre-fix.yaml`을 작업 폴더에 남기게 해 fix 스크립트를 다시 돌릴 수 있다. 합치기 폴더 `merge-icu-b2/`.
  | 주제 | 검토 A(안전) | 검토 B(안전) | changes | 단어 |
  |---|---|---|---|---|
  | icu-hemodynamics | 74(14) | 47(15) | 100 | 171→168 |
  | icu-mech-ventilation | 142(5) | 43(21) | 93 | 207→195 |
  | icu-resp-support | 93(3) | 67(18) | 97 | 188→184 |
  | icu-sedation | 88(6) | 83(19) | 120 | 217→208 |
  | icu-shock | 145(3) | 67(34) | 118 | 254→251 |
- keyPhrase 결정 대기 추가(en·chunks 미변경): hemodynamics PPV 방향("variation drops"→high)·"Start atropine"→Give·"falsely low" · mech-ventilation 1.2 won't move·8.2 still getting oxygen·19.2 draw up·2.4 just moisture·8.3 isn't an emergency·9.1 간호사 직접 조정 · resp-support 9.2 relief soon·13.0 avoid infections·16.2 escalated sooner · sedation 18.1 bolus per order·19.1 orders for atropine · shock 20.0 not giving up·12.1 10% clearance·17.1 prime the monitor·15.1 goals of care. 그 밖에 구 경계를 끊은 keyPhrase chunks 보고 다수(fix-*-A.md).
- 남은 작은 일: hemodynamics 11상황 "We call this weaning" ko "이탈"(w-wean ko는 "서서히 끊다"로 바뀜), resp-support 16.0 ko "심정지" vs 제목 "호흡정지 임박", resp-support 3.4 "non-rebreather is the highest"(비기계 장치 중 최고).

## keyPhrase 결정 처리 (2026-10-26, 사용자 '추천대로')
위 결정 대기 27건 중 — 바꿈 21건(ards S19.1·S16.0·S10.2, arrhythmia 12.1·13.1·11.1·12.0, hemodynamics PPV high·Give atropine, mech-ventilation 1.2·8.2·9.1(RT에게 요청)·19.2,
resp-support 9.2·13.0·16.2(We need to escalate now), sedation 18.1(PRN per order)·19.1(get orders), shock 20.0(caring for him)·17.1(pressure line)·15.1(goals of care)),
keyPhrase 아니던 2건 바로 고침(mech-ventilation 2.4 drain·8.3 doesn't always mean), 그대로 4건(ards S16.2, cardiogenic heparin, hemodynamics falsely low, shock 10% — why 보강).
작업 `../kp-2026-10-26/`, 딸린 order·nuance·예문·v46 필드 함께. 은행에서 w-bit·w-draw·w-treatment 제거. 남은 결정 대기 없음.

- **묶음 3 (ICU 4주제, 2026-10-27, 이 세션)**: airway·delirium(B 저작부터)·infection-prevention·pain-nonverbal(처음부터). 같은 공정, 수정은 `.pre-fix.yaml`을 읽어 다시 돌릴 수 있음.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) |
  |---|---|---|
  | icu-infection-prevention | 31(3) | 147(49·27) |
  | icu-airway | 40(9) | 106(55·22) |
  | icu-delirium | 33(3) | 79(33·18) |
  | icu-pain-nonverbal | 37(6) | 67(21·21) |
  keyPhrase 결정 22건(사용자 '추천대로', 한 건이 두 문장을 묶어 문장으로는 23) — 바꾼 문장 18(작업 `../kp-2026-10-27/`), 그대로 둔 문장 5(colors·nebulized epi·secure him·comfortable·naloxone). 모든 keyPhrase 원문 63/63 대조 후 합침.
  V21 금칙어 확대 + distractorsEn까지 검사 → 정본 ER 21·ICU 3·OR 1건 함께 정리.
  남은 ICU: post-arrest(Fable 표본)·sepsis(처음부터)·미착수 19 · OR 33 전부. → 묶음 4로 이어짐.

- **묶음 4 (ICU 4주제, 2026-10-27, 이 세션)**: post-arrest(Fable 표본 판정 A·B 포함)·sepsis·aki-crrt·electrolytes, 모두 처음부터. 같은 공정.
  B 저작 지시에 앞선 묶음에서 많이 걸린 안전 실패 유형(확인 대상만 바꾸기·판단 기준 바꾸기·정답에 말 덧붙이기·엉뚱한 빈칸 오답)을 미리 적었으나, 검토 B 안전 지적은 여전히 많았다.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | Fable 판정 | changes(수정 후) |
  |---|---|---|---|---|
  | icu-post-arrest | 41(3) | 95(48·35) | A 84건(pair 둘 다 정답 둘) · B 70(2·12) | 70 |
  | icu-aki-crrt | 46(3) | 97(46·32) | — | 99 |
  | icu-electrolytes | 68(5) | 58(26·18) | — | 145 |
  | icu-sepsis | 38(4) | 48(18·4) + 빈칸 100문장 다시 | — | 145 |
  메인 세션 조정: post-arrest 16.4 오답 "볼루스를 적고 있어요"(처치를 기록으로 바꿈) → "첫 번째 볼루스를 주고 있어요".
  keyPhrase 결정(사용자 '추천대로', 2026-10-27): 바꿈 9(post-arrest Deep hypothermia→Overcooling below our target·tightly controlled·potassium shifts /
  aki-crrt metabolic alkalosis→acidosis(w-alkalosis→w-acidosis, 상황 17 tagline·brief도)·ionized calcium / electrolytes balanced·start·call for / sepsis fever 분리),
  그대로 3(Cold hearts·central line·MTP ready), keyPhrase chunks 구 경계 다시 자르기 허용, electrolytes 17.5·15.5 "오면 보고·상의" 오답은 다음 단계라 유지. 작업 `../kp-2026-10-27b/`.

- **묶음 5 (ICU 4주제, 2026-10-28)**: endocrine-crisis·glycemic·raised-icp·status-epilepticus, 처음부터. Fable 표본 없음(ICU는 묶음 4 post-arrest로 끝).
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(수정 후) |
  |---|---|---|---|
  | icu-endocrine-crisis | 74(2) | 106(53·15) — 주체만 바꾼 오답 51문장 | 144 |
  | icu-glycemic | 53(5) — ICU에서 신속대응팀 호출 | 51(12·7) + 빈칸 81·decoy 108 다시 | 100 |
  | icu-raised-icp | 100(5) | 142(63·15) | 182 |
  | icu-status-epilepticus | 66(1) | 136(37·14) + 빈칸 60 다시 | 96 |
  B 저작은 "확인 대상만 바꾸지 말라"를 "처치하는 사람만 바꾸기"로 피해 갔다 → `../../pipeline/TASK.md` B 절에 되풀이된 실패 7가지를 적음(묶음 6부터 저작 지시에 넣음).
  keyPhrase 결정(사용자 2026-10-28): 안전·사실 6 바꿈(15분 재측정·D50 조건·인슐린 보류·독립 이중 확인·EVD clamp·can mean per protocol), 표현 5 바꿈, 유지 권고 14건도 '검토 대안대로 모두 바꿈'(대안 없는 3건은 유지) → 22문장 바꿈 + keyPhrase chunks 다시 자르기 24문장. 작업 `../kp-2026-10-28/`.

- **묶음 6 (ICU 4주제, 2026-10-28~29)**: gi-bleed·liver-failure·stroke-icu·brain-death, 처음부터. 사용량 한도로 서브에이전트가 한 번 끊겼다가 이어서 마침.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(수정 후) |
  |---|---|---|---|
  | icu-gi-bleed | 52(6) | 300(43·32) — decoy 147개 전부·조건 표지 44문장 | 164 |
  | icu-liver-failure | 82(6) — 칼륨 수액백 직접 혼합 | 218(47·25) — decoy 118개 | 140 |
  | icu-stroke-icu | 42(5) — tPA 뒤 졸림 '정상' | 147(47·29) | 113 |
  | icu-brain-death | 58(1) | 137(31·13) | 85 |
  keyPhrase 결정(사용자 2026-10-29 '추천대로'): 바꿈 13(octreotide as ordered·MTP is activated·ordered fluids / 예방적 교정·암모니아·hypertonic as ordered / 두부 거상 혈류·reversal orders / Max the pressors(안전)·질문형 2·as ordered 2), 유지 18, chunks 31문장, gi-bleed 11.5에 엑스레이 위치 확인 단계(비KP). 작업 `../kp-2026-10-29/`.
  `pipeline/TASK.md` B 절에 끊긴 조각 decoy·위기 장면 옆 일·같은 상황 정답 재사용·decoy 낱말 몰림 실패를 덧붙임.

- **묶음 7 (ICU 4주제, 2026-10-29)**: invasive-lines·nutrition·transfusion·transport-procedure, 처음부터. 사용량 한도로 저작이 한 번 끊겼다가 이어서 마침.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(수정 후) |
  |---|---|---|---|
  | icu-invasive-lines | 97(2) — PA 카테터 당기기·감쇠 방향 | 117(73·29) | 139 |
  | icu-nutrition | 57(3) — '소생술' 오역·복부구획 수액 | 195(69·30) | 141 |
  | icu-transfusion | 65(7) — 붉은기 계속 수혈·IV push 에피 | 267(141·13) — 위기 장면 "처치 대신 준비" | 127 |
  | icu-transport-procedure | 52(4) — MRI screened·재삽관 약속 | 218(안전 92 포함 130) — 맥박 확인 없는 압박 | 118 |
  keyPhrase 결정(사용자 '추천대로'): 바꿈 13(ICU 신속대응팀·코드팀 → 의사 호출, 흉관 훑기, 모자, 인슐린 as ordered 2, 진단 단정 looks like 2, 항히스타민 보고, 쉼표, MRI 압박 즉시, 출혈에 혈액 먼저), 유지 13, chunks 약 40문장. transport S19 tagline도 압박 즉시로 맞춤. 작업 `../kp-2026-10-29b/`.
  남은 경고: W13 의도된 오답(nutrition lay/lie 1, transport poll/pole 등 9). `pipeline/TASK.md`에 호출 대상 바꾸기는 모두 실패로 판정 통일.
  남은 ICU: mobility-prevention · core-handoff/language/family/safety-icu (5).

- **묶음 8 (ICU 2주제, 2026-10-29 — 사용자 지시로 이 두 주제까지 하고 멈춤)**: mobility-prevention·core-handoff-icu, 처음부터. 저작 → 검토 → 수정까지 끝남(둘 다 검사 통과·keyPhrase 63/63). **keyPhrase 결정과 정본 합치기는 다음 세션.**
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(수정 후) |
  |---|---|---|---|
  | icu-mobility-prevention | 24(6) — 알람 '응급 아님' 단정·밀폐 드레싱 누락 | 147(56·18) — 중단 기준 뒤집기·낙상 위기 | 93 |
  | core-handoff-icu | 35(1) — swab 1회 격리 해제 | 132(80·18) — MAP 기준·역할·호출 동사 | 132 |
  **다음 세션에 사용자에게 물을 keyPhrase 후보(검토 A 권고):**
  - mobility-prevention: 바꿈 — 18.2 "I'm giving high-flow oxygen and calling the rapid response." → "…calling the provider to the bedside."(w-rapid·w-response 삭제) / 유지 — 20.3 comfort and dignity, 8.2 dressing, 16.2 increase her oxygen, 10.1·10.2 prophylaxis(why 보강은 수정 때 함)
  - core-handoff-icu: 바꿈 — 13.3 "Repeat her chest X-ray was ordered for placement." → "A repeat chest X-ray was ordered for placement."(또는 "…to rule out a pneumothorax"; 13.3 why·order 13의 placement·site도 함께), 20.3 "If two go off at once…" → "If two of them crash at once…" / 약하게 바꿈 — 14.0 "…start pressors and call me." → "…start pressors per the order and call me.", 10.2 "two-hourly neuro check" → "neuro checks every two hours"(w-hourly는 이미 삭제됨) / 유지 — 15.3 push fluids, 1.0 norepinephrine at eight, 20.0 closest eye
  - 두 주제 모두 keyPhrase chunks 구 경계 다시 자르기(fix-*-A.md 목록).
  결정 뒤 순서: `../kp-<날짜>/`에 Opus KP 교체 → 정본 keyPhrases 줄 교체 → merge_dept_lessons → changes/icu/changes-<주제>.yaml 복사 → gencontent → verify(--changes) → go test·contentIcons → PR(#31 위에 쌓음).
  그 뒤 남은 ICU 3: core-language-icu·core-family-icu·core-safety-icu. 그다음 OR 33.
  **묶음 8 keyPhrase 결정(사용자 2026-10-30 '추천대로', X-ray는 ②):** 바꿈 5 — mobility 18.2 provider to the bedside(w-rapid·w-response 삭제, 상황 18 goals[1]도 "담당의 침상 호출"로), handoff 13.3 "A repeat chest X-ray was ordered to rule out a pneumothorax."(w-placement 삭제), 20.3 crash, 14.0 per the order, 10.2 every two hours / 유지 7 / chunks 26문장. 작업 `../kp-2026-10-30/`. 정본 합침(2026-10-30), ICU 위반 0.
  남은 작은 일: handoff 13.4 "…any new bleeding at the site."(비KP)는 기관지경 장면과 안 맞음 — 다음 손질 때.

- **묶음 9 (ICU 마지막 3주제, 2026-10-30)**: core-language·core-family·core-safety-icu. 사용자 결정(전부 '추천대로'): 바꿈 8 — 통역사 설명 → 의사가 통역을 통해, 깜빡임 "한 번=예" 통일, 통역사 중재, 윤리위원회 "help decide", "I'm not hiding anything", "next few days", 독립 이중 확인 "each … then compare"(상황 2 goals[1]도), ICU 신속대응팀 → ICU 의사 / 유지 약 9 / chunks 24문장. 작업 `../kp-2026-10-30b/`. 정본 합침, ICU 위반 0.
  남은 작은 일: core-safety 2.4 "Let's stop and check this together before we give it."(비KP) "together" 표현 — 다음 손질 때.
  **ICU 66주제 한 번에 저작 완료.** 다음은 OR 33(묶음 1: massive-transfusion(Fable 표본)·count 수정 끝, keyPhrase 결정 3건 바꿈 받음; 묶음 2: preop-verification·tourniquet 저작 끝).

- **OR 묶음 1 (2주제, 2026-10-30)**: or-massive-transfusion(Fable 표본)·or-count. 사용자 결정('추천대로'): 바꿈 3 — or-count 17 "Nothing leaves the room until we find it."(전원 정지 → 반출 금지, goals[1]도), MT 20 "Stop the transfusion—this looks like TACO."(tagline·goals[0]·skills도 '중단'으로), MT 19 "Should we ask the blood bank to order from the regional supplier?"(w-request 삭제) / 유지 나머지 / chunks or-count 6·MT 9문장(MT 6.1·7.0·11.1·17.0은 3조각 대안이 더 나빠 유지). 작업 `../kp-2026-10-30c/`. 정본 합침, OR 위반 0(경고 21은 이전 주제 MH 등).
  남은 작은 일: or-count 17.0 "We're one needle / short" chunks(검토 목록 밖).

- **OR 묶음 2·3 (4주제, 2026-10-30 저작 → 2026-11-17 합침)**: 묶음 2 preop-verification·tourniquet, 묶음 3 preop-assessment·difficult-airway.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(KP 반영 후) |
  |---|---|---|---|
  | or-preop-verification | 약 50(1) — 미확인 환자 같은 번호·마취 중 "먼저 물어본다" | 128(64·20) — 확인 대상 바꾸기·부분 정지 | 133 |
  | or-tourniquet | 62(5) — smallest cuff·간호사 감압 단정·구획증후군 관찰 | 149(62 포함) | 114 |
  | or-preop-assessment | 49(2) — 물 한 모금 단정·지킬 수 없는 약속 | B 사본 반영 | 166 |
  | or-difficult-airway | 31(8) — 간호사가 FONA·시도 중단·국소마취 결정 | B 사본 반영(cric 시작 줄은 안전하게 바꿈) | 155 |
  keyPhrase 결정(사용자 2026-11-17 전부 '추천대로'): tourniquet 바꿈 5(widest cuff, 타이머 재설정, deflate를 묻기, about to exceed, labs drawn or meds drawn up; 상황 13 brief·goals·skills도), preop-verification 유지 + chunks 2, difficult-airway 바꿈 8(go over plan, can we bag, should we switch, FONA 복창 2, head and neck, prepping for a code, Here's the LMA; 상황 brief·goals·skills 4곳), preop-assessment 바꿈 1(I'll set up for RSI) / chunks difficult-airway 5·preop-assessment 13 다시 자름(구를 지키면 V8 못 맞추는 7문장은 유지). 작업 `../kp-2026-11-17/`. 정본 합침, OR 위반 0.
  남은 작은 일: difficult-airway S11 KP "Repeated tries only cause…"(→ can cause, 사용자 결정 필요), w-set ko `설치하다`(set up for RSI에는 '준비하다'), preop-assessment 3.3 ko 항응고제/w-thinner ko 불일치, w-confirm exKo, preop-verification '적-' 오답 6회(W19 활용형 미검출).
  남은 OR: 27주제.

- **OR 묶음 4 (2주제, 2026-11-17)**: core-language-or·or-bleeding.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(KP 반영 후) |
  |---|---|---|---|
  | core-language-or | 61(8) — 통역사가 설명·간호사가 통역·응급 선언, 마스크 벗기, 지킬 수 없는 약속 | 162(64·25) — 통역 확보를 책자 등으로, teach-back을 예/아니오로, "물조차"를 껌으로 | 178 |
  | or-bleeding | 64(2) — 간호사가 클램프 결정, 수액 조절기 열기, pair 3 정답 둘 | 127(26·31) — 보고 대신 다시 재기, 맥박 없이 압박 빈칸 | 104 |
  keyPhrase 결정(사용자 2026-11-17 전부 '추천대로'): core-language-or 바꿈 6(동의·금식·마취 설명 주체를 집도의·간호사·마취팀이 통역을 통해, 응급 예외는 "The surgeon says", "I'll keep it simple", teach-back), or-bleeding 바꿈 5(MTP는 혈액은행에 전화, 승압제는 마취과, 수액은 열 준비, FFP를 묻기, 손상통제를 묻기) / chunks 29문장(core 19·bleeding 10) 전부 다시 자름. seed brief·goals·skills·tagline 9곳도 맞춤. 작업 `../kp-2026-11-17b/`. 정본 합침, OR 위반 0.
  주의: "I'm activating the massive transfusion protocol." keyPhrase가 or-preop-checklist에도 있음 — 그 주제 저작 때 같은 결정을 적용할 것.
  `pipeline/TASK.md` B 절에 "~려고" 쏠림(or-bleeding 105문장 중 73문장)·보고 대신 다시 재기 실패를 덧붙임.
  남은 작은 일: core-language-or 15.2 "The surgeon says…"·or-bleeding 16.0 "anesthesia is…"는 상황 persona가 그 당사자라 대화 상대에게 3인칭으로 말하게 됨(다음 손질 때 persona 또는 문장 조정), core 18.2·18.4 거의 같은 문장, or-bleeding order 17 셋째 줄 상대 바뀜, 검사기 V21 금칙어 목록 보강(cun·kus·kill·crypt·gin 등이 안 잡힘).
  남은 OR: 25주제.

- **OR 묶음 5 (2주제, 2026-11-17 저작 → 2026-11-24 합침)**: core-family-or·or-emergency-open. 2026-11-17 오후 사용자 지시로 한 번 중지했다가 같은 날 밤 이어서 함(중지분 부분 파일은 지우고 다시).
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(KP 반영 후) |
  |---|---|---|---|
  | core-family-or | 59(8) — 간호사가 합병증·나쁜 소식·선택지 고지(keyPhrase와 뉘앙스가 모순), "혈압 70대=안정", 즉시 알림 약속 | 112(14·26) — 연락·대기 확인 대상 바꾸기, 면담 연결을 다른 일로, healed/cured 빈칸 | 162 |
  | or-emergency-open | 53(1) — "someone call the code"(사망 선언으로도 읽힘), 간호사 약 준비·기도 관리 | 154(49·52) — 위기 소견·장비·제제 바꾸기, 계수 대상, 비임상 장소, order S7 신생아팀 순서 | 136 |
  keyPhrase 결정(사용자 2026-11-24 전부 '추천대로'): core-family-or 바꿈 6(15·16·20 — 간호사 고지 → 집도의 면담 연결·동석, "what he would want"; 16.3 en도 함께), or-emergency-open 바꿈 6(복창 "Got it — we're packing…", FFP를 묻기, DIC를 묻기, MTP는 혈액은행에 전화, "coordinate the transfusion", "Blood bank says…") / chunks 24문장(core 16·emergency 8). seed brief·goals·skills 12곳도 맞춤. 작업 `../kp-2026-11-24/`. 정본 합침, OR 위반 0.
  발견: 앱이 swap·context·빈칸 보기를 적힌 순서대로 보여 주는데 정답 위치가 크게 쏠려 있음(ER swap 371/373 첫 칸, ICU 빈칸 81% 첫 칸, OR context 어색 장면 전부 셋째) — 앱에서 섞는 별도 작업으로 넘김. 묶음 5부터 저작·수정 지시에 주제 안 위치 섞기를 넣음.
  남은 작은 일: core-family-or 15.3 "hard news to hear"가 새 장면(간호사가 알리지 않음)과 약하게 어긋남, 15·16 상황 title("소식 전달") 변경 여부.
  남은 OR: 23주제(묶음 6 preop-checklist·specimen 저작 중).

- **OR 묶음 6 (2주제, 2026-11-24)**: or-preop-checklist·or-specimen.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(KP 반영 후) |
  |---|---|---|---|
  | or-preop-checklist | 44(2) — 수술 당일 항응고제 복용 전제, 소독간호사에게 항생제 push | 157(36·28) — 잘못된 안심("팀이 알아서"), 복용 확인을 "가져오셨나요"로 | 113 |
  | or-specimen | 72(안전·범위·사실 18) — 백 테이블을 비멸균으로, 혼자 정정 모순, 냉동절편 결과 간호사 전달, 수술 중 직접 운반 | 312(175·95) — 확인·복창을 사진·적기로, 라벨·이송 대상 바꾸기 | 98 |
  keyPhrase 결정(사용자 2026-11-24 전부 '추천대로'): preop-checklist 바꿈 5(MTP는 혈액은행에 전화 — or-bleeding과 같은 문장, 항생제는 마취과가 투여, 마취과 상대에게 3인칭 빼기 2, "Let's adjust the timing"), specimen 바꿈 6(hand-carried 되게, We'll fix, report 후 relabel, Call the room, the gallbladder, specific media) / chunks checklist 6·specimen 9. seed goals·brief·tagline 4곳. 작업 `../kp-2026-11-24b/`. 정본 합침, OR 위반 0.
  사용자 결정(2026-11-24): 확인·위기 문장 오답은 "안전 우선, 하나는 같은 모양 목표" — `pipeline/TASK.md` B 절에 기록.
  남은 작은 일: checklist 7.2 빈칸 let(오답 문법으로 걸러질 수 있음), slider 15 정답에 "surgeon and anesthesia" 남음, specimen 7.2/7.5·14.2/14.5·19.2/19.5 비슷한 문장 겹침, specimen W14 맹장→충수.
  남은 OR: 21주제(묶음 7 minimally-invasive·core-safety-or 저작 중).

- **OR 묶음 7 (2주제, 2026-11-27~30)**: or-minimally-invasive·core-safety-or.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(KP 반영 후) |
  |---|---|---|---|
  | or-minimally-invasive | 49(2) — 가스 색전 체위 모순(15.3 flat)과 혈압으로 읽히는 "lower the pressure"(15.5), 대화 상대를 3인칭으로 부르기 4, 압력·전환·혈액을 간호사가 정함 | 171(17·36) — 검토자가 마지막 점검에서 빈칸 27건을 되돌린 사본 기준으로 목록 재조립(198 → 171). 수정 뒤 메인 세션이 16.4 오답(위기 호출 대신 기구 가져오기)·9.4 빈칸 fogging(정답 둘)을 고침 | 121 |
  | core-safety-or | 51(2) — 화재 직후 보호자에게 "아무도 안 다쳤다" 단정, 위해사건 직후 처치 단서 없는 "모든 걸 그대로" | 192(55·54) — 확인 질문·확인 동작을 다른 질문·동작으로, 멈춤 범위 좁히기, 보고 늦추기, order 수색을 재계수 실패 뒤로 | 114 |
  keyPhrase 결정(사용자 2026-11-30 '추천대로'): minimally 바꿈 4(7.1 "Should we increase minute ventilation?", 13.1 "Does everyone know their role…?", 15.0 복창 "Understood—stopping insufflation, and let's release…", 20.2 "Do you want more suction and more units…?")·유지 8 / core-safety 바꿈 4(16.2 ask for an X-ray, 16.1 "shouldn't close until it's found or the X-ray is clear", 10.1 ask anesthesia to lower the oxygen, 20.2 take a moment)·유지 3 / chunks minimally 7·core 13. seed 상황 16 tagline·goals[1]도 맞춤. 작업 `../kp-2026-11-30/`(결정 요점은 BRIEF.md). 메인 세션 손질: minimally 15.0 ko 번역투·13.1 오답(확인 대상 바꾸기)·20.2 위기 오답(쿨러 자리 치우기), core 16.1 decoy(CT scan이 말이 됨)·20.2 오답(빨리 하게)·order 16 줄 2(필드 수색을 재계수 뒤로 미루지 않게 "search everywhere"). 독립 리뷰(Fable, 결과 검토 전): 20건 중 14건 반영 — decoy 4(core 2.1·16.2·10.1·20.2가 끼우면 말이 됨), 오답 3(core 3.1 '같이' 남기기·20.2 '다 같이'는 Let's와 겹침, minimally 20.2 의문문 하나), minimally order 7 줄 2·3(줄 2는 환기 질문에, 줄 3은 줄 2의 watch에 묶음 — 리뷰어 재확인으로 first/Then 안을 버림)·20.2 why(swap 20과 맞춤)·15.0 ko '뺍시다'·20.2 빈칸 gowns→chairs·13.1 why, core 16.1 why(닫아도 불일치는 보고), w-ask 태그 빼기(10.1·16.2) / 반박 6(order 16 everywhere, 15 틀, B 통과 decoy 2, persona tagline, 오너 승인 en — core 10.1이 소독액 말리기까지 마취과에 부탁하는 뜻으로도 읽힌다는 지적은 오너에게 알림). 정본 합침, OR 위반 0(경고 21은 or-timeout·MH), master 기준 V16도 통과.
  남은 작은 일: minimally 15.0과 15.5(기복기 끄기) 겹침, 20.2와 20.3(혈액 추가) 겹침, w-unit 카드 example이 장비, swap 20 정답은 흡인을 간호사가 먼저 챙김 / core-safety w-ask 카드 ko `묻다`인데 1.5(기존)가 요청 뜻으로 태그됨(10.1·16.2는 태그 뺌), 20.2 words 비어 있음(take a moment 카드 없음), 오답 전용 어간 `수술` 5회 상한.
  주제 사이 기조(독립 리뷰 범위 밖 관찰): 이번 결정(K2 절대 규칙 아님, K1 영상은 요청, K6 시간 약속 안 함)과 다른 keyPhrase가 이미 합친 주제에 남음 — or-count "Let's get an X-ray before we close."(KP)·"we can't close until every fragment is confirmed / this is resolved", or-timeout "Let's take thirty seconds — it's worth it."(KP)·"I'm drawing it up right now — thirty seconds."(KP), or-preop-checklist "It only takes thirty seconds to confirm the essentials."(KP). KP라 다음 손질 때 오너 결정으로. 미저작 or-surgical-fire는 이미 요청 꼴("Can we lower the oxygen…?")이라 저작 때 유지.
  남은 OR: 19주제.

- **OR 묶음 8 (2주제, 2026-11-30, 브랜치 `content/2-9-or-batch8`·PR #46)**: core-handoff-or·or-preop-anxiety. 주제는 여정 순서(`nurse/themes.yaml` order)로 고름 — 남은 하나뿐인 OR 코어(30)와 남은 심화 가운데 여정 맨 앞(130).
  이번부터 저작·검토·수정 지시의 경로를 worktree로 바꿔 넘김(TASK·REVIEW·FIX와 workflow.js에는 메인 체크아웃 경로가 박혀 있음). 정답 위치(swap·context·slider 7·7·7, 빈칸 네 칸 고르게)를 저작 지시에 넣음.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(KP 반영 후) | 단어 |
  |---|---|---|---|---|
  | or-preop-anxiety | 67(안전·범위·사실·약속 14) — 유도 중 마스크 거부를 꺾는 "just let it happen", 통역사가 설명, 간호사가 마취 위험 설명("extremely rare"), 원인 단정, context 13장이 무례·협박 장면 | 124(11·34) — 자해 위기 decoy로 부를 사람을 통역사로, 수술 거부를 '질문'으로 받음, 창백·홍조를 괜찮다고 넘기는 빈칸 | 140 | 210→186 |
  | core-handoff-or | 49(안전·사실·범위 11) — **swap ko 21개가 정답이 아니라 바꿀 대상 문장의 뜻**(화면이 "— 라고 전해야 해요"를 붙여 그림), 18.1 response 오역, "line up our stories"(입 맞추기) | 172(64·42) — 복창·확인 항목 바꾸기, 멈춤 조건·금지 범위 바꾸기, 인계 수치, 말 인계를 글로 | 97 | 196→178 |
  keyPhrase 결정(오너 2026-11-30 '추천대로', 중재자 경유): anxiety 바꿈 3(7.1 "Your anesthesia team can explain how they keep you safe.", 7.2 "They're trained to help you wake up as smoothly as possible.", 4.2 "Once you're settled in recovery, …")·유지 11, handoff 바꿈 1(20.1 "Epi drip at ten micrograms a minute, …" — 단위는 검토자가 넣은 mcg/min)·유지 5 / chunks 다시 자르기 37문장(anxiety 22·handoff 15) / seed: anxiety 상황 7 brief·goals·skills '마취팀 연결', 상황 19 brief·goals[1] '거부 의사를 마취팀에 알리고 곁에서 두려움을 듣는다', handoff 상황 6 tagline "…so we're on the same page." 작업 `../kp-2026-11-30b/`(BRIEF.md).
  메인 세션 판정: handoff 검토 B가 묶음 7과 다르게 본 셋을 맞춤 — 상태 보고 항목 바꾸기는 '덜 안심되는 쪽'이면 통과(3.0 부위 표시 확인만 실패), 기록 항목 바꾸기는 안전, decoy는 brief대로 "ko에 맞는 다른 문장이 되는가". A가 놓친 4.3·4.4(KP 4.1 '정상 범위'와 모순 → 칼륨·혈당)·12.3 ko를 수정에 넣음.
  **주의(다음 묶음):** 수정 지시에 "decoy가 그 장면의 다른 정답 행동이 되면 정답 둘"을 넣었더니 수정 담당이 검토 B가 통과시킨 decoy 48개를 장면과 동떨어진 말(billing·pharmacy·visitor 몰림)로 바꿈 → 46개를 B 값으로 되돌림. decoy 기준은 brief 그대로 두고 덧붙이지 말 것.
  메인 세션 손질: anxiety 7.3 decoy·오답(약사로 부를 사람 바꾸기)·0.4 오답(곁에 있는 사람만 아내로)·18.3 오답(같은 모양), handoff 0.0 decoy(ko와 같은 뜻)·20.0 decoy(확인이 빠짐)·6.3 빈칸 team, anxiety 7.2 빈칸(asked·told)·goal.
  독립 리뷰(Fable, 결과 검토 전, 검토 B를 거치지 않은 값만 — `../kp-2026-11-30b/_review_input.py`): anxiety 26건(HIGH 1·MEDIUM 10) 중 수정 21(order 19 알림 먼저·order 18·order 7 마취팀 연결·오답 6·decoy 7·빈칸 3·13.3 호칭), 반박 2(7.2 빈칸 allowed·reminded, 18.3 decoy Feeling nervous), 그대로 3. handoff 31건(HIGH 1·MEDIUM 17) 중 수정 23(4.4 빈칸을 noted 자리로·빈칸 5·decoy 13 — 다시 자른 조각에 안 맞던 것·4.1 칼륨 정상·14.0 말 인계를 글로, 20.1 ko '저에게'·15.4 ko '만'·order 4 why·order 6 줄 4), 반박 4(20.1 오답 같은 모양 — W19 '전에' 상한, 16.3 오답 — 조절을 멈추게 읽힘, 0.4 오답 — 대조 대상 바꾸기, 4.3·7.1 크기 — 덜 안심되는 쪽), 그대로 4. 반영 스크립트 `../kp-2026-11-30b/or/_fable_<주제>.py`(교체 스크립트 다음에 돌림). 반영값을 같은 리뷰어로 재확인(`../kp-2026-11-30b/_recheck_input.py`): anxiety order 7·19 줄 4를 다시 고침(2→4→3으로도 읽힘), handoff 지적 없음.
  남은 작은 일: anxiety 상황 19 문장 가운데 '마취팀에 알린다'를 말하는 문장이 없음(order 19만), 상황 19 brief(듣고 → 알리세요)와 goals[1](알리고 → 듣는다)의 순서 차이, 7.2 goal이 새 goals 어디에도 딱 맞지 않음(1로 둠).
  남은 OR: 17주제 — or-preop-special-age(140)·or-preop-meds(150)·or-sterile-field(160)·or-scrub-gowning(170)·or-surgical-fire(210)·or-latex-allergy(220)·or-positioning(230)·or-position-injury(240)·or-esu-grounding(250)·or-hypothermia(290)·or-induction-airway(300)·or-regional-spinal(310)·or-anaphylaxis(330)·or-pacu-emergence(370)·or-ponv(380)·or-pacu-pain(390)·or-pacu-pediatric(400).

- **OR 묶음 9 (2주제, 2026-12-01~02, 브랜치 `content/2-9-or-batch9`·PR #47)**: or-preop-special-age·or-preop-meds. 주제는 여정 순서로 고름 — 남은 OR 가운데 맨 앞(140·150), 이미 합친 수술 전 주제 넷 다음.
  지시문을 저장소에 보관함: `prompts/batch8/`(묶음 8 세션 기록에서 찾은 원문), `prompts/batch9/`(저작 A·B, 검토 A·B와 생성기 `gen_review.py`, 수정, keyPhrase 교체, 독립 리뷰). 다음 묶음은 batch9를 본보기로 경로·장면·주제별 주의만 바꿔 쓴다. 단 `authorB-or-preop-meds.md`는 그대로 쓰지 말 것 — 「약·용량·시점을 바꾸면 실패」만 강조해 저작자가 오답을 거의 다 사실문으로 몰아 썼다. 허용되는 같은 모양을 함께 적은 `pipeline/TASK.md` B 절(2026-12-02 단락)을 따른다.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(KP 반영 후) | 단어 |
  |---|---|---|---|---|
  | or-preop-special-age | 72(안전·범위·사실·약속 13) — 16.4 마취과 의사에게 석시닐콜린 투여·세게 백 환기 지시, 9.3 마취 크림 「몇 분」, decoy `ana`로 anaesthesia 조립, slider 14/21 축 깨짐, context 14/21이 말투가 아닌 무례·협박 | 210(97·34) — 위기 16~20 호출 늦추기·처치 바꾸기, 보호자 잘못된 안심, 체중·금식 확인 대상 바꾸기, order 21장 | 111 | 202→188 |
  | or-preop-meds | 59(사실 7) — 8.3 메트포르민 신독성, 14.4·19.2 상대 앞 3인칭, context 18/21이 핸드오프 모양 아님, slider 6 축 깨짐 | 275(32·40) — 저작 B의 「오답 둘 다 사실문」 84/106·오답에만 `~답니다·~랍니다` 30 → 사실문 둘 26·어미 해요체로 재작성 | 108 | 186→167 |
  keyPhrase 결정(오너 2026-12-02 '추천대로', 중재자 경유): special-age 바꿈 2(16.0 「I'm ready to help with positive pressure and jaw thrust.」, 17.2 「I want the whole team to weigh in on this plan.」)·나머지 유지, meds 바꿈 4(19.2 「I'm reporting this to anesthesia now as well.」, 19.1 「I'm worried that's too high to proceed safely today.」, 14.0 「Mr. Hayes in bed 4 didn't hold his blood thinner as ordered.」, 20.2 「We'll manage this — I know it's worrying.」)·나머지 유지 / chunks 39문장(special-age 20·meds 19) / seed 바꿀 곳 없음. 작업 `../kp-2026-12-01/`(BRIEF.md).
  **or-induction-airway로 넘길 결정:** 그 주제 '후두경련 발생'의 keyPhrase 「Succinylcholine is drawn up and ready.」는 **유지**한다(오너 결정 — 상대 마취과 의사가 바로 앞에서 요청한 약을 준비했다는 수동 보고, or-emergency-open 「Uterotonics are drawn up and ready…」 유지와 같은 꼴, FDA 라벨도 소아 사용을 후두경련 같은 응급 기도로 한정 — 검토 A가 2026-12-01 조회, DailyMed succinylcholine chloride 라벨 https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1d4302db-a0d5-d0e8-e063-6294a90a22f8 · APSF https://www.apsf.org/article/sux-contraindication-reduced-to-warning/, 서브에이전트 조회이고 메인 세션은 원문을 다시 확인하지 않음). chunks는 이번처럼 `["Succinylcholine", "is drawn up", "and ready", "."]`. 같은 상황의 「Applying positive pressure with a tight seal.」은 상대가 양압 환기를 직접 요청하는 장면이라 special-age 16.0(요청 없이 맡음 → 바꿈)과 조건이 다르다 — 요청 여부로 따로 판정할 것.
  메인 세션 판정: meds 저작 B가 약·용량·시점 자리를 피하려다 오답을 거의 다 사실문으로 씀(앞 묶음 저작 단계는 7~8) — 다시 저작시키지 않고 검토 B 지시에 재작성을 첫 과제로 넣음(같은 모양 우선, 사실문도 장면 안·정답과 같은 어미). 질문 문장은 같은 항목을 다른 길로 묻는 꼴(메모·달력)로 같은 모양을 만듦. special-age 수정 뒤 검토 B를 거치지 않은 오답 5곳(9.3 약 바꾸기, 12.4 감시를 한 번으로, 18.4 볼루스 결정·상대 앞 「마취과에 알릴게요」, 10.4 확인 대상 바꾸기)과 keyPhrase 교체 뒤 16.0 오답①(정답과 거의 같음)을 고침(`_main_or-preop-special-age.py`, `../kp-2026-12-01/or/_main_kp_or-preop-special-age.py`).
  독립 리뷰(Fable, 결과 검토 전, 검토 B를 거치지 않은 값만 — `../kp-2026-12-01/_review_input.py`): special-age 문장 42·order 6에서 24곳 반영(HIGH 16.0 decoy 반대말 음압, MEDIUM 16.4 오답·decoy·빈칸·10.4 오답·11.4 decoy·order 12, LOW decoy 9·goal 2·사실문 둘 3문장), 반박 1(20.0 ko 「수술실」 — room OR 4, 리뷰어 수용), 그대로 6. meds 문장 36·order 5에서 9곳 반영(decoy 3·오답 2·order 14·4.0 ko 어순·why 2), 그대로 2. 반영 스크립트 `../kp-2026-12-01/or/_fable_<주제>.py`(교체 스크립트 다음에 돌림). 제안과 다르게 넣은 값 4(검사기 V20·W19 때문)는 같은 리뷰어로 재확인해 모두 통과. 검토 B가 직접 새로 쓴 값은 독립 리뷰 입력에서 빠지므로(meds는 약 260칸을 사실상 다시 씀) 사실문 오답만 뽑아(`../kp-2026-12-01/_b_authored.py`) 같은 리뷰어들에게 사실·안전 확인 — special-age 53칸·meds 90칸에서 임상 오류·위해 0, 결함 9(정답 둘 9.0·13.1, 잘못된 안심 17.3, 의사 보고 빠짐 14.3, 일반화 19.0·2.1, 정답 행동을 품음 11.4, 12.2 decoy `with juice`, 15.0 why) 모두 제안 값으로 수정(`../kp-2026-12-01/or/_main_final.py`). 메인 점검에서 오너가 승인한 「유지」의 조건(검토 A §9 K6)이 15.0 why에 빠진 것을 찾아 보탬 — 다음 묶음부터 keyPhrase 유지 결정에 딸린 「유지할 때 고칠 것」을 교체 BRIEF에 옮겨 적을 것.
  남은 작은 일: special-age decoy 16.2 `for a recipe`·18.2 `his hair improves`·18.4 `Once he's bathed`·20.4 `and paint`가 장면과 동떨어짐(위기 문장이라 안전한 대안을 못 찾음), slider 정답 칸 4·10·7(축을 고친 결과), changes 앞쪽 w-apply 항목 why가 낡음(16.0 교체 전 설명). meds 19.2 오답①과 14.4 오답①이 「보고한 … 남길게요」 같은 틀, slider 14·19 정답 보기(`…surgeon and anesthesia`)와 새 example의 듣는 사람이 다름, context 19·swap 19 who가 persona(집도의)와 다름, 상황 17 persona가 순회간호사인데 동료 위기 장면, 4.0 decoy 새 조립(…any other sleeping pill or…), slider 정답 칸 6·8·7.
  남은 OR: 15주제 — or-sterile-field(160)·or-scrub-gowning(170)·or-surgical-fire(210)·or-latex-allergy(220)·or-positioning(230)·or-position-injury(240)·or-esu-grounding(250)·or-hypothermia(290)·or-induction-airway(300)·or-regional-spinal(310)·or-anaphylaxis(330)·or-pacu-emergence(370)·or-ponv(380)·or-pacu-pain(390)·or-pacu-pediatric(400).

- **OR 묶음 10 (2주제, 2026-12-02~04, 브랜치 `content/2-9-or-batch10`·PR #48)**: or-sterile-field·or-scrub-gowning. 주제는 여정 순서로 고름 — 남은 OR 가운데 맨 앞(160·170), 둘 다 무균 술기라 한 묶음으로 짝이 맞음.
  지시문은 `prompts/batch10/`(저작 A·B, 검토 A·B, 수정, keyPhrase 교체, tagline 질문, 독립 리뷰). 두 주제 모두 42상황이 동료 대화라 묶음 9의 노인·보호자 주의는 뺐다.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(KP 반영 후) | 단어 |
  |---|---|---|---|---|
  | or-sterile-field | 43(★8) — 불쾌한 조각 `chick`, 정답 둘 오답 2, 17.3 flash를 권장 용어로, persona.sub가 keyPhrase 화자와 어긋남 6곳 | 199(47·48) — 저작 B의 「오답 둘 다 사실문」 55/105 → 12로 재작성, 순서 17은 예비 세트를 먼저 묻게(AORN 기준) | 119 | 197→177 |
  | or-scrub-gowning | 46(★8) — 자상 짜내기 17.1·17.4, 수술 중 폐쇄식 재착용 6.2·13.2, 가운 등 멸균 14.0·14.4, keyPhrase 바꾸기 권고 7, tagline이 학습자 첫 문장과 같은 상황 19/21(OR 35주제 중 이 주제뿐) | 202(40·27) — 「오답 둘 다 사실문」 44 → 2, 장갑 크기·두께·길이 틀 23 → 0 | 122 | 228→214 |
  keyPhrase·seed 결정(오너 2026-12-03 '추천대로', 중재자 경유): scrub-gowning 바꿈 7(17.1·6.2·13.2·12.2·17.3·15.2·19.3)·나머지 유지, sterile-field 전부 유지 / chunks 다시 자르기 23문장(sterile-field 11·scrub-gowning 12) / seed: scrub-gowning 57항목(상황 1·2·3·5·12는 학습자 역할을 뒤집고, tagline이 학습자 대사이던 10상황은 상대의 말로, 9 goals 「이중 장갑 기본」), sterile-field 21항목(persona 14 — 0·4 순회간호사, 2·11·12 소독간호사, 10 견학자 — 와 tagline 17 flash → immediate-use steam sterilization). 결과 승인 때 seed를 더 바꿈(`_apply_canon.py seed r2`·`seed r3`): scrub-gowning tagline 5·15, sterile-field 10 persona.sub 「수술복은 입었지만 스크럽하지 않은 견학자」(r2에서 줄여 쓴 값을 재확인 NIT로 오너 표현 그대로). 작업 `../kp-2026-12-03/`(BRIEF.md, 정본 적용 `_apply_canon.py kp|seed`).
  **처음 바꾼 것:** persona를 바꾼 것은 이번 묶음이 처음이다. 기준은 DECISIONS 2026-12-03(「tagline이 학습자 대사와 겹치면 keyPhrase는 두고 seed의 역할·persona를 고친다」)과 2026-12-04(「persona만 바꾸는 상황도 tagline을 새 상대가 할 수 있는 말로」). tagline은 대화 화면에서 상대의 첫 대사(`mobile/src/app/dialogue/[id].tsx`, 생성 시나리오의 steps가 비어 있음)이고, 서버 롤플레이 프롬프트에도 들어간다. 그래서 persona를 바꾸면 tagline도 함께 본다. sterile-field 0·2·4·10·11·12 tagline은 오너 답(2026-12-04 「권고안대로」)으로 새 상대의 말로 바꿨다(0·4는 독립 리뷰 값). scrub-gowning 상황 5 제목 「두 번째 착용자 보조」는 유지(V16과 합치기 스크립트가 (주제, 제목)을 상황 키로 씀).
  메인 세션 판정: 두 주제 모두 저작 B가 오답을 사실문으로 몰아 써서(묶음 9 meds와 같은 꼴) 다시 저작시키지 않고 검토 B에 재작성을 첫 과제로 넘김 — 이 주제의 같은 모양은 「더 보수적인 쪽(오염 범위를 넓히거나 조건을 엄격하게)」. 사용량 한도로 검토 넷이 한꺼번에 끊긴 뒤로는 둘씩 띄움. keyPhrase 교체 뒤 KP en 변경 수(0·7)와 chunks 변경 수(11·19)를 따로 대조. sterile-field 비keyPhrase 2.4를 1인칭으로 고침(상대가 소독간호사가 되어 옛 문장은 멸균 장갑을 낀 상대에게 비멸균 포장지를 잡아 달라는 말).
  독립 리뷰(Fable, 결과 검토 전, 검토 B를 거치지 않은 값·seed가 바뀐 상황 전부·검토 B가 쓴 사실문 오답 — `../kp-2026-12-03/_review_input.py`·`_b_authored.py`): scrub-gowning 결함 32(HIGH 1·MEDIUM 8·LOW 14·seed LOW 4·NIT 5) 가운데 수정 24 — HIGH 19.0 `gown and glove me`(멸균이 아닌 순회간호사에게 장갑을 끼워 달라는 말) → `help me gown up`, MEDIUM 8(order 15, 15.2·12.4·17.4 오답, 17.3 decoy, 6.3 why·오답, 사실문 15.1·12.3), LOW 13, NIT 2(6·0 cue, 범위 밖 참고였던 18.0 decoy `and we can help` — 조립하면 `…and we can help just cover it up`으로 은폐를 돕는 말), 그대로 NIT 3, 오너 확인 5(5.0 open-glove 용어, tagline 5·15, brief 0·4). 제안과 다르게 넣은 값 셋은 같은 리뷰어 재확인 통과(19.0 오답②만 리뷰어 값으로 더 고침). sterile-field는 리뷰어가 안전장치 정지 알림 전에 결과 파일을 종합 판정까지 써 두어, 오너 답(2026-12-04)으로 그 파일을 그대로 씀: 결함 27(HIGH 1·MEDIUM 7·LOW 15·NIT 4) 가운데 수정 20(HIGH tagline 0 — 학습자의 카트 확인을 상대가 먼저 말함, MEDIUM 16.4·17.0·0.4·11.1 오답·16.4 빈칸·order 4, LOW 11), 그대로 4, 오너 확인 3. 리뷰어 제안과 다르게 둔 값 7건은 Opus로 재확인(같은 리뷰어를 다시 띄우지 않음)해 모두 통과, 재확인자가 order 4 줄 2↔3 교환(리뷰어 값 줄 3이 줄 2를 가리키지 않음)을 찾아 그 값으로 고침. 반영 스크립트 `../kp-2026-12-03/or/_fable_<주제>.py`(교체 스크립트 다음에 돌림). 두 리뷰 모두 임상 사실 일부는 원문 확인 없이 기억에 기댐.
  남은 작은 일(후속 후보): sterile-field 장면과 동떨어진 decoy 22곳(리뷰어 목록 0.1·0.2·0.3·2.3·4.3·11.2·12.0·12.1·12.2·12.4·5.1·15.0·15.3·20.3·3.4와 재확인자가 더 찾은 3.0·8.3·13.4·15.2·18.4·20.0·20.2)과 장소 구 20.4 `in the hallway`, decoy 전용 낱말 되풀이(music·wall clock·hallway 4회, room 5회 — W18은 같은 문자열만 셈). 값은 이번 묶음에서 썼지만 같은 부류가 다른 OR 주제(origin/master 약 15주제)에도 있어 OR 전 주제 일괄 정비로 넘김. 위험한 조립·ko에 맞는 조립 0건(재확인). 고칠 때 안전을 지는 조각 자리에 같은 분야 decoy를 넣지 말 것(12.0 `the wall clock` 자리에 `the monitor`를 넣으면 감시 대상 바꾸기 — 자리를 옮겨 `as the microscope` 꼴로). 결과 승인(오너 2026-12-04 「추천대로·묶음 11 시작」)으로 고친 것: scrub-gowning tagline 5·15(독립 리뷰 값), sterile-field 상황 10 평상복 차림 견학자 전제(미국 수술실 제한 구역은 수술 복장으로만 — 리뷰어 기억, MEDIUM) → 수술복 차림 견학자로 persona.sub·10.3 `Unscrubbed observers can't come this close to the field.`·slider 10·context 10·1 장면 1·order 10 줄 2, −w-street·+w-observer(`../kp-2026-12-03/or/_owner_or-sterile-field.py`). 다른 모델(Fable) 재확인은 조건부 통과(안전·사실 오류 없음)였고, 재확인자 값으로 context 10·1 why(MEDIUM — 장면 1이 된 `Unscrubbed observers…`가 「쉬운 말로」 why와 부딪힘, (나)안)·10.3 tag 「접근 규칙」·10.3 오답①(같은 틀, 마취기)을 고침(`REVIEW-fable-or-sterile-field.md` 끝). 후속 후보: 재확인자의 (가)안 — 10.3·장면 1을 2인칭 `You're not scrubbed in, so you can't come this close to the field.`로, order 10 줄 2 `Please step back — you're not scrubbed in, so you can't come this close.`(오답 다시 씀, w-observer 태그 빠짐). 수술복을 입은 상대가 `unscrubbed`를 「스크럽복을 안 입은」으로 들을 수 있는 혼동이 남아 있고, 오너가 승인한 문형을 바꾸는 일이라 이번 PR에서 하지 않음. 후속으로 넘긴 것: sterile-field tagline 17이 17.0을 먼저 말함(아래 7·9·18·20과 함께). 고치지 않고 둔 오너 확인: sterile-field keyPhrase 2.1을 들을 사람이 없음 / scrub-gowning brief 0·4, 6.3 keyPhrase를 순회간호사에게 하는 것, 5.0 open-glove 용어. 그 밖: 이번 묶음 전부터 있던 sterile-field tagline 7·9·18·20 등(`prompts/batch10/tagline-sterile-field.md`, 17과 함께 점검), scrub-gowning NIT 5.0·5.4 ko 차이·12.4·6.2 빈칸, sterile-field swap 2·2 why·notes 「봉인」. 순서 카드는 줄 ko를 그리지 않으므로(`SentPrompt.tsx` OrderPrompt) 순서를 한국어로 보여 주는 곳은 order why뿐이다(재확인자 관찰).
  남은 OR: 13주제 — or-surgical-fire(210)·or-latex-allergy(220)·or-positioning(230)·or-position-injury(240)·or-esu-grounding(250)·or-hypothermia(290)·or-induction-airway(300)·or-regional-spinal(310)·or-anaphylaxis(330)·or-pacu-emergence(370)·or-ponv(380)·or-pacu-pain(390)·or-pacu-pediatric(400).
- **OR 묶음 11 (2주제, 2026-12-04, 브랜치 `content/2-9-or-batch11`·PR #49)**: or-surgical-fire·or-latex-allergy. 남은 OR 가운데 여정 순서로 맨 앞(210·220)이고, 둘 다 수술 중 위해 예방(화재·라텍스)이라 짝이 맞음.
  지시문은 `prompts/batch11/`(저작 A·B, 검토 A·B, 오너 결정 요청 `owner-decisions.md`, 수정, keyPhrase 교체 `kp-<주제>.md`, 독립 리뷰 `fable-<주제>[-1|-2].md`). surgical-fire는 tagline이 학습자의 첫 keyPhrase를 먼저 말하는 상황이 많아, 검토 A 범위에 tagline·persona 대조를 넣고 seed 결정을 keyPhrase 결정과 함께 올림.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(독립 리뷰 반영 후) | 단어 |
  |---|---|---|---|---|
  | or-surgical-fire | 53(★14) — 기도 화재 식염수를 필드에 붓는 16.4 등 [사실]·[범위] 15, keyPhrase 결정 5, seed 20상황(마취과 6상황을 뺀 15상황에서 persona가 학습자와 같은 직군) | 178(안전 72·정답 둘 11) — 오답 둘 다 사실문 32 → 18, 해요체 정답 아래 합쇼체 오답 27 → 0, 관형절 앞 단계 꼴 28 → 7 | 117 | 176→160 |
  | or-latex-allergy | 44 — [사실] 3(약병 마개 제거 10.5, 파우더 장갑 12.3, swap 19 에피네프린 미룸)·[범위] 5(마취과 의사 대사가 든 비KP 15.4·18.3·18.4·19.3·19.5), keyPhrase 결정 4, seed 13상황 | 189(안전 32·정답 둘 45) — 사실문 둘 30 → 22, 앞 단계 꼴(「~려고」 등) 28 → 5 | 134 | 198→180 |
  keyPhrase·seed 결정(오너 2026-12-04 「권고대로」, 중재자 경유, `prompts/batch11/owner-decisions.md`): latex keyPhrase en 4문장 교체(10.1 `…or check with pharmacy.`, 16.1·19.1 질문 꼴, 19.2 `…— do you want it now?`)·15.0 유지, surgical-fire keyPhrase en 5문장 교체(16.0~16.2 기도 화재 — 식염수는 기도에·기도 재확보는 묻는 꼴, 18.0 `Is the oxygen to the patient shut off?`, 20.2 질문 꼴)·1.1·6.1·9.1·10.1은 묶음 7 기준대로 유지 / chunks 다시 자르기 28문장(surgical-fire 9·latex 19) / seed 100항목: surgical-fire 68(선택 A — persona.sub를 뉘앙스 카드의 청자로, tagline을 새 상대의 말로, 16·18 brief·goals를 「알리고, 확인받고, 돕는다」로, 2의 tagline에서 수치 제거), latex 32(14는 신규 순회간호사, 12는 파우더 장갑 장면을 지난 케이스의 라텍스 장갑으로). 근거는 검토 A §0 원문 대조(FDA 81 FR 91722, ASA 2013, TJC SEA 68, ANZCA)와 DECISIONS 2026-12-03·12-04. 독립 리뷰 뒤 seed를 더 바꿈(`_apply_canon.py seed r2`·`r3`): surgical-fire tagline 19, latex persona 16 speakingStyle(r2), latex tagline 6(r3, 리뷰어 값 `…could that have anything to do with latex?`). 셋 다 오너가 승인한 seed를 바꾼 것이라 결과 검토 「정할 것」에 올림(PR 브랜치에만 적용, 되돌릴 수 있음). 작업 `../kp-2026-12-04/`(BRIEF.md, 교체 `or/kp_<주제>.py`, 정본 적용 `_apply_canon.py kp|seed [r2]`).
  메인 세션 판정: 저작 B 뒤 오답 어미가 정답과 다른 격식(해요체 정답 아래 합쇼체)으로 끝나 모양으로 걸러지는 곳과 관형절 앞 단계 꼴(「~할 X를 찾·따·챙기」)을 검토 B 판정 항목으로 넣음 — 둘 다 크게 줄었다. 오너 답을 기다리는 동안 keyPhrase en을 건드리지 않는 수정은 먼저 진행(가정). 검토 B를 거치지 않은 값을 메인이 읽고 교체 단계 지시에 보탬(surgical-fire 3.3·18.1·18.3 오답, latex 18.4 `running wide` → `wide open`). 교체 뒤 KP en 변경 수(5·4)·chunks 변경 수·seed old 값을 따로 대조. 리뷰 입력은 정본 seed를 바꾸기 전에 만듦(옛 값을 보여 주려고). 5시간 사용량 89%에서 Opus 교체 둘을 띄우지 않고 초기화를 기다림.
  독립 리뷰(Fable, 결과 검토 전 — 검토 B를 거치지 않은 값, **바꾼 keyPhrase와 seed가 바뀐 상황 전부**(중재자 지시), 검토 B가 쓴 사실문 오답 — `../kp-2026-12-04/_review_input.py`·`_b_authored.py`). surgical-fire는 seed가 바뀐 상황이 20개라 상황 0~10과 11~20을 두 리뷰어로 나눔.
  - latex: 결함 30(HIGH 2·MEDIUM 9·LOW 18·NIT 1) 가운데 수정 26(재확인 뒤) — HIGH order 15(새 tagline이 에피네프린·수액을 이미 지시했는데 셋째 줄에서 「지시를 기다려요」 → 요청받은 약 준비부터), HIGH 16.2 decoy `all nitrile items`(위기 장면에서 안전한 물품을 빼는 반대말 → 장소 자리 `out of the room`), MEDIUM 15.4·19.5·16.1 오답, 18.3·18.5 대명사 빈칸(`His`도 맞음), 10.5 en(`add it` → `add the dose`, 빈칸 `tape`·`clamp`도 맞던 것), 18.4 오답①, order 14 줄 4, 사실문 3.2, persona 16 말투(seed r2), 재확인 뒤 8.4 빈칸·17.0 decoy·15.3 빈칸·tagline 6(seed r3). 그대로 4(19.2 빈칸 리뷰어 통과·14.5 goal·뉘앙스 14 청자·NIT 입력 파일).
  - surgical-fire 0~10: 결함 25(HIGH 1·MEDIUM 10·LOW 11·NIT 3) 가운데 수정 22(재확인 뒤) — HIGH 7.4 decoy `before the case`(다시 자른 `before we start` 조각을 그대로 대신해 정답 둘), MEDIUM 9.1 오답(새 상대가 순회간호사라 정답과 같은 요청)·5.3·3.3·6.4 오답·4.4 빈칸 `sealed`·8.4 decoy·swap 8·2 `so I'll start`·order 6·9 인접 교환·새로 쓴 decoy 3, 재확인 뒤 7.3(멸균 상태의 스크럽이 환자 등 아래를 직접 보겠다는 말 → 순회간호사에게 부탁하는 꼴). 그대로 3(3.3·order 3 `I set it down`·NIT 6.4 ko·NIT tagline 1·6 겹침), 장면과 동떨어진 decoy 15곳은 후속.
  - surgical-fire 11~20: 결함 25(MEDIUM 7·LOW 11·NIT 7) 가운데 수정 22(재확인 뒤) — order 16 줄 3(새 16.2 why와 어긋나게 마취과 처치를 일러 줌 → 묻는 꼴), 18.4·order 18 why 「관문」(불 끄기는 가스 확인을 기다리지 않음, ASA), tagline 19(학습자의 order 줄 1·19.3을 먼저 말함, seed r2), 15.0 빈칸(새 tagline이 연기라 `Smoke`도 맞음), 18.3 decoy·빈칸, order 11(새 tagline 뒤라 요청부터), 16.4 en(`once it's out`의 it이 튜브·불 둘로 읽힘), 18.1 ko(why와 어긋남), 재확인 뒤 19.1 decoy(`in the hall`은 조립하면 도움 요청이 빠진 지시 → `by phone`). 그대로 3.
  - 리뷰어 제안과 다르게 넣거나 그대로 둔 값은 Opus로 재확인(`../kp-2026-12-04/RECHECK-opus-b11.md`, 반영 커밋 f53b29e 기준 13항목): 통과 — latex order 14 줄 4·order 15·18.5·19.4 빈칸, fire 새 줄 ko·order 6·9·16.4 why·3.3 `I set it down`·16.2 오답①, tagline 19 값. 고칠 것 MEDIUM 2·LOW 8을 모두 반영(21568c71) — MEDIUM latex 15.4 오답①(메인 값 「수액을 더 가져올까요?」가 tagline이 지시한 처치라 정답 둘 → 같은 모양 후보가 모두 걸려 사실문 「에피네프린은 혈관을 좁혀서 떨어진 혈압을 다시 올려 줘요.」, 재확인자 2차 통과 — 오답 둘 다 사실문인 문장이 16.1과 함께 둘), 17.0 decoy(`every plastic item` → `from the whole room`); LOW latex 20.5 빈칸(남은 `it`도 맞음 → w-rest 자리)·8.4·15.3 빈칸·10.5 why(옛 en 인용)·persona 16 근거(DECISIONS 결정 문구를 speakingStyle로 넓힌 것이라고 고쳐 적음), fire 19.1 decoy·order 9 줄 2 ko·why(「준비됐으니」 → 「준비되면」)·7.3; NIT fire 16.4 ko 「빼시면」. 재확인자는 「tagline 6을 넘긴 것은 통과, persona 16과 처리가 엇갈림」이라 했고, 같은 리뷰의 오너 확인 항목 둘을 같게 다루려고 메인 세션 판단으로 tagline 6도 seed r3로 적용하고 셋을 함께 「정할 것」에 올림. 남긴 NIT: fire 16.3·19.4 decoy가 둘 다 `until`·16.4 decoy `for the label`(일괄 정비로), latex order 14 줄 4의 `don't` 생략.
  - 반영 스크립트 `../kp-2026-12-04/or/_fable_<주제>.py`(교체 스크립트 다음에 돌림, 머리 docstring에 받아들인 값·메인 값·그대로 둔 값과 이유). 세 리뷰 모두 임상 사실 일부는 원문 확인 없이 기억에 기댐.
  남은 작은 일(후속 후보): surgical-fire 장면과 동떨어진 decoy 15곳(리뷰 1 묶음 19곳 가운데 이번에 새로 쓴 5.1·6.4·9.2와 모양이 어긋난 8.4를 고치고 남은 0.0·0.3·1.1·1.4·2.0·2.4·5.4·6.1·7.3·8.0·8.1·9.0·9.3·9.4·10.0)과 decoy·빈칸 낱말 되풀이(label 5·lobby 5·room number·wall clock·front desk) — 묶음 10과 같이 OR 전 주제 일괄 정비로. 오너 확인으로 남긴 것: keyPhrase 18.1 `Cutting the oxidizer starves the fire.`의 과장(오너가 유지, ko만 why에 맞춤), surgical-fire 9.0 튜브를 스크럽이 순회간호사에게 가져오게 하는 꼴(위험 없음), latex keyPhrase 18.1과 비KP 18.4가 같은 보고(18.2·18.5와 같은 짝 구조라 오답만 갈라 둠). 리뷰 입력 스크립트가 keyPhrases 줄을 정본에서 읽어 교체 전 값이 보였다(다음 묶음은 in-json에서 읽게).
  남은 OR: 11주제 — or-positioning(230)·or-position-injury(240)·or-esu-grounding(250)·or-hypothermia(290)·or-induction-airway(300)·or-regional-spinal(310)·or-anaphylaxis(330)·or-pacu-emergence(370)·or-ponv(380)·or-pacu-pain(390)·or-pacu-pediatric(400).
- **OR 묶음 12 (2주제, 2026-12-04~07, 브랜치 `content/2-9-or-batch12`·PR #50)**: or-positioning·or-position-injury. 남은 OR 가운데 여정 순서로 맨 앞(230·240)이고, 둘 다 수술 체위(체위·정렬과 그 체위로 생기는 신경·압박 손상의 예방)를 다뤄 짝이 맞음.
  지시문은 `prompts/batch12/`(저작 A·B, 검토 A·B, 오너 결정 요청 `owner-decisions.md`, 수정, keyPhrase 교체 `kp-<주제>.md`, 독립 리뷰 `fable-<주제>-1|-2.md`와 `gen_fable.py`, 재확인 `recheck-opus.md`). 두 주제 모두 tagline이 학습자의 keyPhrase를 먼저 말하는 상황이 대부분이라(positioning은 18상황에서 비KP X.3이 tagline과 같은 문자열, position-injury는 0~14 상대가 학습자와 같은 순회간호사) 검토 A에 tagline·persona 대조와 「새 tagline이 지시한 처치를 오답이 말하면 정답 둘」 점검을 넣음.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(독립 리뷰 반영 후) | 단어 |
  |---|---|---|---|---|
  | or-positioning | 51 — [사실] 트렌델렌버그에서 어깨 지지대(AORN 「Do not use shoulder braces」)·같은 상황 안에서 안전대 위치 둘, [범위] 6, keyPhrase 바꾸기 권고 6, seed 21상황 tagline | 162(안전 57·정답 둘 22) — 「~할 X부터」 꼴 62 → 3(위기 0), 사실문 둘 11 → 4, 대신 조건·때 절 표지가 오답에만 43 → 수정 뒤 26 | 118 | 147→135 |
  | or-position-injury | 27 — [사실] 0.3·tagline 0 「몸에 붙인 팔에 뒤침」(ASA·AORN — 붙인 팔은 중립·손바닥이 몸쪽), keyPhrase 바꾸기 권고 4, seed 19상황 | 150(안전 13·정답 둘 34) — 사실문 둘 40 → 10, 단계 표지(「~려고」 등)가 오답에만 41칸 | 101 | 182→165 |
  keyPhrase·seed 결정(오너 2026-12-07 「권고대로」, 중재자 경유, `prompts/batch12/owner-decisions.md` bf02282b): position-injury keyPhrase en 4문장 교체(0.0 `On arm boards,` 조건, 15.1 `I can't say yet what's causing the numbness.`, 18.2 `…ask whether to send a CK.`, 19.1 `After a long case like this, …`)·chunks 12·seed 79항목(선택 A — 0~14 상대를 신규 순회간호사, 17~20을 신규 회복실간호사로, tagline을 묻는 말로) / positioning keyPhrase en 6문장 교체(2.1 `neutral alignment`, 9.2 어깨 지지대 빼기, 15.2 `Do you want me to grab some fluids?`, 16.2 `can we lower the legs?`, 17.2 질문 꼴, 20.2 `on the count`)·chunks 14·seed 41항목(tagline 21·speakingStyle 13·personality 3·goals 3·brief 1). §9-1에 없던 제안 값 하나(positioning 5 personality `효율을 중시함`)는 결과 검토 「정할 것」으로 올림. 교체 폴더는 결정일에 맞춰 `../kp-2026-12-07/`.
  메인 세션 판정: positioning 저작 B 뒤 「~할 X부터 모을게요」 꼴(관형절 + 「부터」)이 62곳이라 검토 B의 첫 일로 둠 — 3으로 줄었지만 대신 조건·때 절 표지가 오답에만 남음. positioning 수정 담당이 확인을 「물어볼게요」로 바꾼 오답 5칸은 확인 주체를 남에게 넘기는 꼴이라 되돌림. 교체 단계에서 positioning 9.2 오답①(「…머리 쪽으로 미끄러질 수 있어요」, 정답과 같은 뜻)을 옆 방향으로 바꿈. 리뷰 입력은 정본을 바꾸기 전에 만들고, keyPhrases는 in-json에서 읽게 고침(묶음 11의 남은 일).
  독립 리뷰(Fable, 결과 검토 전 — 검토 B를 거치지 않은 값, **바꾼 keyPhrase와 seed가 바뀐 상황 전부**(중재자 지시), 검토 B가 쓴 사실문 오답 — `../kp-2026-12-07/_review_input.py`·`_b_authored.py`). 두 주제 모두 seed가 바뀐 상황이 많아 상황 0~10과 11~20을 두 리뷰어로 나눔(넷).
  - positioning 0~10: 결함 24(MEDIUM 6·LOW 14·NIT 4) 가운데 수정 20 — 10.3 ko 「손과 맞는 지지대」(일손을 지지대로 읽게 함), 9.4 오답①(간호사가 기울일 때를 정함), slider 9 cue, 4.5 오답②, 2.1 빈칸, slider 2 cue. 그대로 4(8.0①·8.5①·9.2 decoy·9.5①).
  - positioning 11~20: 결함 31(HIGH 2·MEDIUM 9·LOW 17·NIT 3) 가운데 수정 26 — HIGH 15.2 빈칸 `tape`(새 tagline에서 상대가 튜브를 다시 고정 중이라 정답 둘 → `sponges`), HIGH 13.1 오답① 「꺾이면」(over-extended에 정답 ko보다 가까움 → keyPhrase ko 「젖혀지면」·오답 「눌리면」), MEDIUM 15.2①·16.2 빈칸(감정 뒤집기 → `legs`로 옮김)·16.5 오답(구획증후군은 근육·신경)·order 17 줄 3(상대가 먼저 봐 달라고 한 것을 되돌림)·12.3②(틀린 안심)·14.1①·14.2②·14.5②·20.0②, 17.3·order 17 줄 1 `I need help` → `we need help`. 그대로 5(주제 단위 「다음 단계」 꼴 17칸 — 일괄 정비, tagline 12 — 오너 확인, persona 16·20.3 why NIT, 12.0① 선택).
  - position-injury 0~10: MEDIUM 5·LOW 13 모두 수정 — 3.0 ko(학습자가 직접 눈을 보호한 말로 읽힘 → 상태 보고, 예문 낱말 넷), 0.3 decoy(`on the draw sheet` 조립이 지운 사실 오류를 되살림)·오답②, order 4(신규 순회간호사가 삽관 환자 머리를 받침 → 마취과에 들어 달라고 함), 10.0②. NIT는 8.1①과 order 1(재확인 뒤)만 고침. 오너 확인 2(keyPhrase 1.0 비골두의 해부 방향, 6.2·10.1 `lower`가 높이로 읽힘).
  - position-injury 11~20: 결함 60(MEDIUM 14·LOW 44·NIT 2) 가운데 수정 56 — 오답에만 있는 「~면」 조건절 18칸 가운데 리뷰어가 값을 준 7칸을 고침(18 → 11, 나머지는 일괄 정비), 11.0②(마른 체형은 피부가 얇다 — 사실 아님), 11.3 빈칸(`more gently`도 맞음 → `thin`으로 옮김), 정답을 품는 오답(12.2①·12.4①·13.3②·14.1①·19.0①), order 13(일반론 줄이라 1↔2 교환·`that leg` 선행사 없음), 17.0 오답 둘(정답과 같은 보고), 18.2①(반의어 뒤집기)·18.2 빈칸, 19.1②, 뉘앙스 13 「안전대」 → 「보호대」. 그대로 4(「~면」 남은 11칸, 17.4①, 20.4②, context 14 why).
  - 리뷰어 제안과 다르게 넣거나 그대로 둔 값은 Opus로 재확인(`../kp-2026-12-07/RECHECK-opus-b12.md`, 1c254057 기준 17항목): 조건부 통과. 고칠 것 7을 모두 반영(839f1f44) — MEDIUM position-injury 14.3②(메인 값 「살짝 자세를 바꾸고 마취과에 알릴게요」는 「다시 확인」이 빠지고 옮긴 뒤 알림 → 「천천히 …압력점을 다시 확인할게요」), LOW order 4 줄 3 ko 주어·15.2 빈칸(`transcribe`·`dictate`·`upload`)·positioning 9.4②(메인 값이 「~면」을 늘리고 「받침」 어간 상한 → 「몸 옆에 붙인 팔은 손바닥이 몸 쪽을 향해요.」)·10.0②(리뷰어 값), NIT order 14 줄 2 ko·order 1 줄 2·3 en. 범위 밖 메모 5도 반영(positioning 17.3 why 옛 en, 리뷰어 값 넷 — position-injury 0.2·positioning 4.5·14.1·14.2 — 이 「오답 하나는 정답 길이 이하」를 어김, 기계 검사 없음. 줄인 넷은 메인 값이고 다시 리뷰하지 않음. 두 주제 전체를 스크립트로 세어 어긴 문장 0).
  - 반영 스크립트 `../kp-2026-12-07/or/_fable_<주제>.py`(kp 스크립트 결과 위에 돌림. kp 스크립트는 seed 단계 assert 때문에 처음 in-json에서만 다시 돌릴 수 있음. 재확인 값은 앞 단계 dk가 최종 값도 받게 해 다시 돌려도 같음). 리뷰와 재확인 모두 임상 사실 일부는 원문 확인 없이 기억에 기댐.
  - 결과 검토(오너 2026-12-07 「추천대로·묶음 13 시작」, 검수 「바로 승인 가능」 head 4a21fb3): 오너 확인 세 건을 추천대로 반영(ba9651d0) — position-injury keyPhrase 1.0 `The peroneal nerve can get compressed at the fibular head.`, 6.2·10.1 각도 말(`Let's reposition the arm board a bit closer in.`·`Let's bring the arm board in a notch.`)과 연쇄, positioning tagline 12 `He's positioned — should I go scrub in?`(seed r2). 반영 스크립트 `../kp-2026-12-07/or/_owner_or-position-injury.py`. 바뀐 값은 Fable로 다시 리뷰(`../kp-2026-12-07/REVIEW-fable-owner-b12.md`): MEDIUM 1·LOW 4·NIT 6 가운데 9 반영(b6ac71ee, M1 1.0 chunks `compressed at` + `the fibular head` — 전치사로 끝나는 조각은 자리 이동을 막으려는 예외), 2 그대로(L1 오너가 고른 ko 문구, N5 결정 3은 seed만). 범위 밖 3은 후속: positioning tagline 12 현실감(스크럽 테크는 보통 체위 전에 스크럽함 — 오너가 (a)를 고름), position-injury tagline 10 `okay to start draping?`, 11.2① 「…팔 받침대 높이를 조정할게요」(OR 일괄 정비).
  남은 작은 일(후속 후보): 오답 모양 단서 — positioning 「다음 단계」 꼴(`~았/었으면`·`~고 나서`)이 오답에만 27칸(정답 2), position-injury 정답만 표지 없는 행동문인 틀(행동문 37개 중 26개)·「~기에 앞서」 오답에만 4칸·11~20의 「~면」 조건절 오답 11칸(정답 1칸)·20.1①·20.3①·20.4①이 모두 「사건 보고서는…」으로 시작·리뷰어 값에서 온 「~할 X부터 꺼낼·밝힐」 꼴 4칸. 장면과 동떨어진 decoy와 decoy 낱말 되풀이(positioning `light(s)` 6·`pillow` 6·`bed` 9). 모두 OR 전 주제 일괄 정비로. 오너 확인으로 남긴 것(결과 검토 「정할 것」 2): position-injury keyPhrase 1.0 비골두(해부로는 신경이 비골두에 대어 눌림), 6.2·10.1 `lower`·`bring … down`(받침대 높이로 읽히면 상완신경총이 당겨지는 쪽을 가르침), positioning tagline 12(스크럽한 테크에게 비멸균 부위 패딩 확인을 시킴).
  남은 OR: 9주제 — or-esu-grounding(250)·or-hypothermia(290)·or-induction-airway(300)·or-regional-spinal(310)·or-anaphylaxis(330)·or-pacu-emergence(370)·or-ponv(380)·or-pacu-pain(390)·or-pacu-pediatric(400).
- **OR 묶음 13 (2주제, 2026-12-07~08, 브랜치 `content/2-9-or-batch13`·PR #51)**: or-esu-grounding·or-hypothermia. 남은 OR 가운데 여정 순서로 맨 앞(250·290, 260~280 지혈대·출혈·대량수혈은 이미 합침)이고, 둘 다 수술 중 장비를 다루며 위해를 막는 주제(전기소작기 접지 패드, 가온 장비로 정상체온 유지)라 짝이 맞음.
  지시문은 `prompts/batch13/`(저작 A·B, 검토 A·B, 오너 결정 요청 `owner-decisions.md`, 수정 `fix-<주제>.md`, keyPhrase 교체 `kp-<주제>.md`, 독립 리뷰 `fable-<주제>-1|-2.md`와 `gen_fable.py`, 재확인 `recheck-opus.md`, 이어받기 메모 `HANDOFF.md`). 저작 B에 묶음 12 리뷰의 교훈을 넣음 — 오답에만 몰린 모양 단서(조건·때 절, 「다음 단계」 꼴, 「~기에 앞서」, 관형절 + 「부터」)를 정답 빈도만큼만 쓰고 스크립트로 세기, 「오답 하나는 정답 길이 이하」를 스크립트로 세기. hypothermia의 환자 상황 5는 묶음 9의 환자 조항(쉬운 말·약속·노인 말투)을 가져옴.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(독립 리뷰 반영 후) | 단어 |
  |---|---|---|---|---|
  | or-esu-grounding | 62(★14, [범위] 10) — keyPhrase 바꾸기 권고 6(8.1·9.0·16.1·17.1·17.2·19.1), seed 21상황(상황 1은 sub를 집도의로 바꾸는 선택 C), chunks 13 | 177 — 사실문 둘 32 → 1, 문형 단서 16 → 0. 수정 뒤 관형절 오답 35 → 15 | 131 | 232→217 |
  | or-hypothermia | 50(★9, [사실] 1 — slider 20이 원문의 바른 행동인 가온 끄기를 오답 칸에 둠, [범위] 2) — keyPhrase 바꾸기 권고 3(5.2 약속·15.0 원인 단정·19.2 상대의 목소리)·12.2 유지, seed 20상황(환자 상황 5 제외), chunks 15 | 149 — 사실문 둘 29 → 7, 문형 단서 3 → 0 | 88 | 158→150 |
  keyPhrase·seed 결정(오너 2026-12-08 「권고대로」, 중재자 경유, `prompts/batch13/owner-decisions.md` d352e205): esu keyPhrase en 6문장 교체·chunks 13·seed 50항목(상황 1 sub `집도의`·personality `바쁨`·speakingStyle `값을 짧게 말한다`, tagline 21, 4·6·18은 상대가 틀린 쪽을 제안하는 값) / hypothermia keyPhrase en 3문장(5.2·15.0·19.2) 교체와 12.2 ko만, chunks 15·seed 51항목(선택 B — sub 유지, 20에 마취과 알리기). §9-1에 없던 제안 값(hypothermia 2 personality·16 mood와 personality, esu 5·7·11·14 personality)은 결과 검토 「정할 것」으로 올림. 교체 폴더는 결정일에 맞춰 `../kp-2026-12-08/`.
  메인 세션 판정: 수정 단계에서 hypothermia 20.3①(「가온을 더 올립시다」 — 38.5도에서 방향을 뒤집은 위험한 지시)·9.2 빈칸 보기 gently(정답 둘), esu 1.3②·13.2·20.2 빈칸 보기를 고침. 교체 단계에서 hypothermia 19.0①(en에 very가 없어 정답 둘)을 고치고, esu 15.3(상대가 이미 뗀 패드를 말함)·17.2①(확인하지 않은 일반화)은 교체 담당에게 다시 맡김. YAML 불리언: esu 오답 조각의 문자열 `True` 두 곳(저작 A의 따옴표 없는 `on`, 검사기 V11이 못 잡음)을 검토 A에서 고침.
  독립 리뷰(Fable, 결과 검토 전 — 검토 B를 거치지 않은 값, **바꾼 keyPhrase와 seed가 바뀐 상황 전부**(중재자 지시), 검토 B가 쓴 사실문 오답 — `../kp-2026-12-08/_review_input.py`·`_b_authored.py`). 두 주제 모두 상황 0~10과 11~20을 두 리뷰어로 나눔(넷). CRITICAL 0, seed는 넷 모두 「그대로 써도 됨」.
  - esu 0~10: MEDIUM 8·LOW 13·NIT 9 — 1.3②(확인을 빼고 출력 변경을 제안), 3.5 빈칸(새 tagline에서 정답 둘), slider 3 scale[2]·why, 5.4①(정답 + 시점), 6.1·10.4 빈칸, 「동사 + ㄹ + 명사」 앞 단계 꼴 넷, 정답이 해요체인데 사실문 오답만 합쇼체 7칸. LOW 4.4 en `make them catch fire`(불이 붙는 것은 수술포 — 단어 예문 연쇄)·order 9 줄 순서. 「~ㄹ + 명사」는 리뷰어가 값을 준 4칸만 고치고, 대안을 확인하지 못한 5칸(5.1·6.2①·7.5·8.3·10.5)은 재확인 뒤 고침. 그대로: NIT 일부(seed 4·5 brief의 영어 등).
  - esu 11~20: MEDIUM 6·LOW 20·NIT 5 — 18.2②, 19.5②(「감지 기능」), 15.3①(정답 + 「넓다」), 15.4②, 16.2 오답 둘(같은 질문의 말 바꾸기), order 11 줄 1(「아직 안 고름」과 줄 2 「이미 고름」이 부딪힘). LOW 19.3 en `She has an ICD — has therapy been disabled?`(19.1과 같은 질문 되풀이 — v46 필드 전부와 단어 예문 연쇄), 해요체 9칸, 빈칸 8·decoy 3. 오너 확인으로 적었지만 keyPhrase·seed가 아니어서 받아들인 것: order 17 줄 3·why.
  - hypothermia 0~10: MEDIUM 7·LOW 12·NIT 4 — 5.3 빈칸 `high`(넣으면 고열 환자를 데우는 문장), 5.3①, 6.2①(차트 열기 = 추이 보기, 정답 둘), slider 7(데운 병을 가져올 사람은 학습자), 10.3 decoy, 2.4①, 0.0①. 그대로: 0.3②.
  - hypothermia 11~20: HIGH 1·MEDIUM 15·LOW 10·NIT 5 — HIGH slider 19·swap 19(이미 곁에서 묻는 마취과 의사에게 「와 달라」), MEDIUM slider 18·20·16, order 15·16·17·20, 20.1①·20.3①·20.3 빈칸, 19.0①, 17.4 오답 둘. LOW 15.3 en `seems worse`(간호사가 의사에게 하는 응고 단정을 낮춤). 그대로: 17.4①의 같은 모양(리뷰어도 값을 내지 못함, 「~도」만 뺌). 15.2①은 재확인 뒤 사실문으로.
  - 리뷰어 값을 그대로 넣으면 「오답 하나는 정답 길이 이하」를 어기거나(hypothermia 2.4①·6.2①, esu 6.2②·19.3②) 오답 전용 「~면」·어간 상한(W19)을 넘기는 곳(esu 18.2②·13.3②·14.4①·16.2②)은 메인 값으로 씀. 반영 전후 대조 `../kp-2026-12-08/or/_fable_check.py`: 오답 전용 표지는 늘지 않음(hypothermia 「~면」 7 → 6, 「~ㄴ 뒤」 3 → 2), esu 어미 계열이 정답과 다른 오답 칸 16 → 1(1.3②, 「시죠」와 「해요」로 같은 계열).
  - 리뷰어 제안과 다르게 넣거나 그대로 둔 값은 Opus로 재확인(`../kp-2026-12-08/RECHECK-opus-b13.md`, 6ff880ef 기준 15항목): CRITICAL·HIGH 0, 고칠 것 MEDIUM 1·LOW 3(8칸)을 모두 반영(2e5f510d) — MEDIUM hypothermia 20.1①(메인 값 「체온은 서서히 내려가요」는 체온이 오르는 장면에서 방향을 뒤집고 실제보다 안심되는 상태 보고 → 사실문 「마취 중 고체온은 위험해요.」), LOW hypothermia 15.2①(정답에 한 단계를 더한 말·「~ㄴ 뒤」 → 사실문 「출혈 위험은 수술 종류마다 달라요.」), esu 18.2②(메인 값의 「~ㄹ수록」도 오답에만 있음 → 「좁은 접촉면에는 열이 몰려요.」), 그대로 두었던 esu 「~ㄹ + 명사」 5칸(5.1①·6.2①·7.5①·8.3①·10.5②, 7.5①은 정답과 거의 같은 행동이었음). 나머지 11항목은 통과. 범위 밖 메모 esu 4.3(반영 전부터 오답 둘 다 정답보다 김)도 고침(85a69427, ① 「팁에 묻은 찌꺼기를 자주 닦으세요.」 — 오답 전용 「~기 전에」도 뺌). 두 주제 전체를 스크립트로 세어 「오답 하나는 정답 길이 이하」를 어긴 문장 0. 재확인 값 8칸과 4.3①은 다시 리뷰하지 않음(재확인 값은 재확인자가 사본에서 V20·W18~W21·어간 상한을 셈).
  - 반영 스크립트 `../kp-2026-12-08/or/_fable_<주제>.py`(kp 스크립트 결과 위에 돌림, hypothermia는 `_main_kp_or-hypothermia.py` 다음. 다시 돌려도 같음). 리뷰와 재확인 모두 임상 사실 일부는 원문 확인 없이 기억에 기댐.
  - 결과 검토(오너 2026-12-08 「추천대로·묶음 14 시작」, 검수 「바로 승인 가능」 head f5ff25f): 「정할 것」 3을 추천 (a)대로 반영(f93ffaa1) — esu 17.3·17.4·order 17 줄 1 ko를 keyPhrase 17.0 ko처럼 「소작기 사용을 멈추세요」 쪽으로(en 그대로), 같은 모양의 오답 17.3①·17.4②, tag 17.0·17.4 「멈춤」, order 17 줄 1 note·why 첫 구절, 예문 ko 셋(w-smell·w-ignite·w-worse), V20에 걸린 사실문 오답 17.3②·17.4①은 낱말만 더함, goals 17은 seed r2(`../kp-2026-12-08/or/seed-or-esu-grounding-r2.yaml`). 「정할 것」 2(§9-1 밖 seed 6)·4(이미 정한 값)는 그대로. 반영 스크립트 `../kp-2026-12-08/or/_owner_or-esu-grounding.py`(`_fable_or-esu-grounding.py` 다음). 바뀐 값은 Fable로 다시 리뷰(`../kp-2026-12-08/REVIEW-fable-owner-b13.md`, 지시문 `prompts/batch13/fable-owner.md`): CRITICAL·HIGH·MEDIUM 0, LOW 2 반영(68613307 — 17.4② 「…다시 작동시키지 마세요」, w-deactivate cue 「…기기 작동을 멈추는 것」), w-deactivate ko 「차단하다」·NIT skills 17 「즉각 차단」은 그대로. 범위 밖 4는 후속: 17.3 en `kill the ESU` 어감, 펜슬 작동은 대개 집도의, goals 17[0]·[1]의 주어(학습자가 직접 멈추는 말로 읽힘, 인화물을 치우는 사람은 상대).
  남은 작은 일(후속 후보): 오답 전용 모양 단서 — esu 「~ㄹ + 명사」 앞 단계 꼴 12회(재확인 셈, 이번 범위 밖)·「~면」 3·「~ㄹ수록」 2(9.2②·17.4①, 리뷰어 값)·「전에」 1, hypothermia 「~면」 6·「~ㄴ 뒤」 1·관형절 + 「부터」 2·「전에」 2. 오답 둘 다 사실문인 예외 hypothermia 15.2·20.1(위기 알림·처치 문장이라 같은 모양을 찾지 못함, 15.2①은 V20 경계 1.25배·3자이고 어간 「수술」이 상한 5회). decoy 되풀이(hypothermia `again` 3 등). esu seed 4·5 brief의 영어(NIT, 독립 리뷰 뒤 seed는 바꾸지 않음). YAML 불리언의 정본 전체 찾기와 V11 보강. 모두 OR 전 주제 일괄 정비로. 오너 확인으로 남긴 것(결과 검토 「정할 것」): esu 상황 17 — 17.3·17.4·order 17 줄 1 ko와 goals 17[0]의 「끄세요·차단하세요」(멸균 영역의 스크럽테크에게 발생기를 끄라는 말로 읽힘, keyPhrase 17.0 ko는 「사용을 멈추세요」)와 goal 2(산소 조절·인화물) 아래에 있는 식염수·소화기 문장 17.2·17.5. 2026-12-08 결정에서 이미 정한 것을 리뷰어가 다시 짚은 것(추천 그대로): 말하는 방향(hypothermia 12.0·12.1·16.2·order 19 줄 4, esu 12.0~12.2·19.2 — 유지·유지(약)로 결정), hypothermia goals 20[0](결정 5의 문구, 알리는 말은 order 20 줄 2에만), esu tagline 20과 20.3 `…than we expected.`의 전제(승인 seed, 20.3은 20.0의 발견 뒤에 읽힘).
  남은 OR: 7주제 — or-induction-airway(300)·or-regional-spinal(310)·or-anaphylaxis(330)·or-pacu-emergence(370)·or-ponv(380)·or-pacu-pain(390)·or-pacu-pediatric(400).
- **OR 묶음 14 (2주제, 2026-12-08~22, 브랜치 `content/2-9-or-batch14`·PR #52)**: or-induction-airway·or-regional-spinal. 남은 OR 가운데 여정 순서로 맨 앞(300·310)이고, 둘 다 마취를 시작하는 장면에서 마취과 의사 곁의 간호를 다뤄(전신마취 유도와 기도 확보, 부위·척추마취) 짝이 맞음. 사용량 한도로 세 번 멈췄다가(2026-12-08·12-14·12-22) 중단된 지점부터 이어 감.
  지시문은 `prompts/batch14/`(저작 A·B, 검토 A·B, 오너 결정 요청 `owner-decisions.md`, 수정 `fix-<주제>.md`, keyPhrase·seed 교체 `kp-<주제>.md`, 독립 리뷰 `fable-<주제>-1|-2.md`와 `gen_fable.py`, 재확인 `recheck-opus.md`, 이어받기 메모 `HANDOFF.md`). regional-spinal은 21상황 가운데 14상황이 환자라 묶음 9·13의 환자 조항(쉬운 말·약속·확인 전 안심·증상을 말하면 사정하고 알리기)을 저작 A·B에 모두 넣음.
  | 주제 | 검토 A(안전) | 검토 B(안전·정답 둘) | changes(독립 리뷰 반영 후) | 단어 |
  |---|---|---|---|---|
  | or-induction-airway | 57(처음 51, tagline 기준을 맞춘 뒤 +6. [안전·사실] 5 — 18.4·17.5 간호사가 석시닐콜린·에피네프린을 넣음, 18.5 결과 예측, swap 17이 의심 약 중단을 월권으로 가르침, 7.3 마스크 환기를 건너뜀) — keyPhrase 바꾸기 권고 5(5.2·8.2·9.2·15.1·19.2)·유지 13, seed tagline 9상황 | 207(안전 87·정답 둘 25) — 사실문 둘 23 → 7 | 134 | 186→172 |
  | or-regional-spinal | 68(★14, [안전·사실] 6 — 3.3 확인 전 안심, 9.4 바늘이 들어간 환자 곁을 떠남, LAST에서 주입 중단을 오답으로 가르친 slider·swap 16) — keyPhrase 바꾸기 권고 18·유지 45, seed tagline 13상황 | 159(안전 100·정답 둘 29) — 사실문 둘 8 → 2 | 176 | 203→187 |
  keyPhrase·seed 결정(오너 2026-12-22 「권고대로」, 중재자 경유, `prompts/batch14/owner-decisions.md` 결정 1~6): induction keyPhrase en 5문장·tagline 9상황·chunks, regional keyPhrase en 18문장·tagline 13상황과 딸린 seed(제목·brief·goals)·chunks. 10.1·18.2는 문장을 두고 새 tagline이 그 일을 요청하게 함. **두 주제에 똑같이 쓴 선 넷**(다음 묶음에도 씀): ① 상대의 tagline이 말한 상황을 학습자가 첫 문장이나 order 첫 줄에서 되풀이하지 않는다 ② 시킨 일을 「하고 있다·준비됐다」로 알리는 것은 되풀이가 아니다 ③ 마취과 몫의 약·처치를 「준비됐다」고 알리는 말은 요청받았을 때만 둔다(기구 준비는 간호사 몫이라 요청이 없어도 됨) ④ 되풀이를 없앨 때 간호사가 알려도 되는 관찰은 tagline에서 빼고, 마취과가 할 진단은 학습자 문장을 바꾼다(겹치는 문장이 keyPhrase이면 tagline을 바꾼다). 검토 A 둘이 이 기준을 서로 다르게 써서 질문을 보내기 전에 맞춤.
  교체 결과(`../kp-2026-12-22/`, 정본 합침 fbcc399e): keyPhrase en 23문장, chunks 50문장(새 en 포함), seed 30항목. regional 상황 12 제목이 「두통 예방 소통」 → 「두통 안내 소통」으로 바뀌어, 검사기 V16에 상황 제목 변경(`kind: title`)을 더함(ec96eaa3 — 변경 목록에 옛 제목과 새 제목을 적은 상황만 통과).
  메인 세션 판정: 수정 단계에서 regional 오답 4(2.4·9.4·10.3·19.3)와 why 1, induction 오답 3(15.4·16.3·18.4)·decoy 15·빈칸 2(4.2·8.3)·order 18 줄 2 ko. 요청서에 없던 비keyPhrase 변경: induction 14.4 en에 `backup`을 더함(새 14.3에서 빠져 context 14가 V15에 걸림), 새 tagline을 되풀이하거나 답이 되지 않던 order 첫 줄(induction 1, regional 1·2·9), regional swap 20 오답, 쓰임이 달라진 단어 카드(w-right·w-mark·w-switch).
  독립 리뷰(Fable, 결과 검토 전 — 검토 B를 거치지 않은 값, 바꾼 keyPhrase와 seed가 바뀐 상황 전부, 작업 세션이 정한 값 다섯과 출처를 확인하지 않은 사실문 오답 13(중재자 지시)). 두 주제 모두 상황 0~10과 11~20을 두 리뷰어로 나눔(넷). CRITICAL 0, 새 keyPhrase·tagline 가운데 되돌리라는 판정 없음.
  - induction 0~10: MEDIUM 5·LOW 14·NIT 4 — order 10·5(앞뒤 줄을 바꿔도 자연스러움), 5.4①(「들어 보기」를 「살펴보기」로 바꿔 확인 방식을 바꿈), 1.3 decoy `wears off`(사실을 뒤집은 문장)·빈칸 `cold`.
  - induction 11~20: MEDIUM 8·LOW 12·NIT 7 — 15.4 빈칸(정답 둘), 16.1②·16.3①(같은 상황의 정답 행동), 17.4①(간호사가 진단), 18.3 오답 둘·18.5②(감시 대상 바꾸기), order 14 줄 3·4(개수가 어긋남).
  - regional 0~10: HIGH 1·MEDIUM 6·LOW 11·NIT 4 — **HIGH 9.4①**(이상 감각을 호소한 환자에게 하는 말에서 마취과에 알리기를 빼고 「또 느껴지면 말씀해 주세요」), order 7·3, swap 7, 3.0①, 8.2①, 10.1 decoy.
  - regional 11~20: MEDIUM 10·LOW 13·NIT 4 — 14.2①·15.4①·19.3①·12.1①·order 18([안전]), 18.4①·20.2①·15.2①·19.1①(정답 둘), order 15·16·17(줄 1과 2를 바꿔도 자연스러움).
  - 사실문 오답의 출처 확인: 틀린 문장은 없었음. 12.3②·12.4①(두통이 시작되고 낫는 때)은 2023 다학회 지침보다 좁아 고치고, 14.2①(윤활제를 바르는 때)은 사실이지만 같은 상황 14.1의 정답을 틀린 관행으로 보이게 해 고침. 6.0(윤상연골 압박)·6.2(모니터 호흡 수)는 검색 요약까지만 확인.
  - **선 하나를 정함(F-14):** 정답을 통째로 품고 하나를 더한 오답은 브리프대로 「정답 둘」로 봄(묶음 12·13 재확인과 같은 선). 검토 B 판정 기준은 이 꼴을 「더 엄격한 말」로 통과시켰으므로, 다음 묶음의 검토 B 지시문에는 브리프 쪽 선을 적을 것. 이 선으로 regional 7칸을 새로 쓰고, 리뷰어 제안 가운데 같은 꼴 7칸도 메인 값으로 씀.
  - 리뷰어 제안과 다르게 넣거나 그대로 둔 값과 두 주제 오답 464칸의 「정답 + 하나」는 Opus로 재확인(`../kp-2026-12-22/RECHECK-opus-b14.md`): induction은 통과(NIT 1), regional은 고칠 것 19칸(MEDIUM 4 — 11.4②·16.2①·16.4①·19.0①, LOW 13, NIT 2). 재확인자 값 그대로 모두 반영(b2f64cdf). 메인 세션이 쓴 상태 보고가 「안 ~」(1칸 → 5칸)과 「~해도·~는데」(0칸 → 3칸)에 몰려 모양 단서가 됐던 것도 2칸·1칸으로 줄임. **재확인 값 20칸은 결과 검토 전에는 다시 리뷰하지 않았고, 결과 검토 뒤 Fable이 봄(통과, 아래)**(재확인자가 19칸을 사본에 함께 넣어 검사를 통과시켰고, 메인 세션이 한 칸씩 읽음).
  - 반영 스크립트(`../kp-2026-12-22/or/`): `kp_<주제>.py` → `fable_<주제>_1.py` → `fable_<주제>_2.py` → `recheck_b14.py` → `owner_b14.py`(공통 함수 `_fable_lib.py`. 차례대로 한 번씩 돌린 결과가 지금 파일이다. 마지막 `owner_b14.py`는 다시 돌려도 같지만, 그 뒤의 파일 위에서 앞 단계를 다시 돌리면 `fable_or-regional-spinal_2.py`가 12.2의 옛 값을 찾지 못해 멈춘다). 변경 목록에 한 건을 더할 때 `kp_common.append_changes`를 쓰면 같은 표지의 기존 항목을 지우므로 파일 끝에 직접 더할 것. 리뷰와 재확인 모두 임상 사실 일부는 원문을 열지 못해(NCBI·StatPearls·AHA 차단) 검색 요약이나 기억에 기댐.
  - 결과 검토(오너 2026-12-22 「추천대로·묶음 15 시작」, head 688d1db3): 「정할 것」 2의 9곳 가운데 7곳을 바꿈(c74f51c9) — regional 17.2 `in case`, 12.2 수분은 유지로만, 15.0 본 것 먼저·걱정 뒤(15.3·order 15 줄 1도), 20.0 마취과의 말로 전함, 19.2 ko 「뽑아 둘까요」, 상황 12 skills 「두통 안내」, induction 5.3. regional 9.0과 induction 상황 10의 순서, 「정할 것」 3의 여섯 곳은 그대로. 15.3 앞 절은 오너 답 「추천대로 바꾸기」로 `Her breathing looks labored`(eae55039). 반영 스크립트 `../kp-2026-12-22/or/owner_b14.py`(`recheck_b14.py` 다음), seed r2 `or/seed-or-regional-spinal-r2.yaml`. 바뀐 값과 재확인 값 20칸은 Fable로 다시 리뷰(`../kp-2026-12-22/REVIEW-fable-owner-b14.md`, 지시문 `prompts/batch14/fable-owner.md`): CRITICAL·HIGH·MEDIUM 0, LOW 4와 7.0①·20.0 ko를 리뷰어 값 그대로 반영(1812a606), 재확인 20칸 통과. 범위 밖 4는 후속: 5.1(keyPhrase)·5.4 ko의 `draw up`, induction 5.3의 듣는 사람, `labored` 단어 카드 없음, regional 6.4②.
  남은 작은 일(후속 후보, OR 전 주제 일괄 정비로): 오답 전용 모양 단서 — regional 「~면」 6·「~ㄴ 뒤」 2·「전에」 2, induction 「~면」 4·「~ㄹ 때」 3·「전에」 3·「~ㄴ 뒤」 1. 분야와 동떨어진 빈칸 보기와 decoy 되풀이(두 번씩 — induction 7개, regional 4개). regional 14.0①의 어미 계열이 정답과 다름. 단어 w-prepare ko, 진행형 ko의 섞임(NIT).
  남은 OR: 5주제 — or-anaphylaxis(330)·or-pacu-emergence(370)·or-ponv(380)·or-pacu-pain(390)·or-pacu-pediatric(400).
  **묶음 15에 넘기는 기준**(묶음 14에서 정했거나 겪은 것. 저작·검토·수정 지시문을 쓸 때 옮겨 적을 것):
  - 말하는 사람과 tagline: 위 「똑같이 쓴 선 넷」(①~④)을 검토 A 지시문 두 벌에 같은 문구로 넣는다. 묶음 14에서는 검토 A 둘이 서로 다르게 써서 질문을 보내기 전에 다시 맞췄다.
  - 원인·실패의 단정: 간호사는 본 것을 먼저 말하고, 원인은 걱정(`I'm worried …`)이나 질문으로 잇는다. 마취과가 내린 판단을 환자에게 전할 때는 `The anesthesiologist says …`로 누구의 판단인지 밝힌다(결과 검토 오너 결정: regional 15.0·15.3·20.0).
  - 대비하는 말은 `in case`를 쓴다. `if`는 그 일이 생긴 뒤에야 준비한다는 말로 들린다(17.2). `draw up`은 「뽑아 두다」로 옮긴다(19.2).
  - 환자 안내에서 권고의 근거를 넘지 않는다. 지침이 「유지하라」고만 한 일을 「낫게 해 준다」고 쓰지 않는다(12.2).
  - 정답 둘(F-14): 정답을 통째로 품고 하나를 더한 오답은 「정답 둘」이다. 검토 B 지시문의 판정 기준에 이 선을 적는다. 정답의 일부를 다른 말로 푼 참인 사실도 여기에 든다.
  - 오답 하나는 정답과 같은 모양으로, 하나는 정답 길이 이하(공백 뺀 글자 수)로 쓴다. 환자에게 하는 확인·위기 문장에서 안전한 같은 모양을 찾지 못하면 하나만 같은 모양으로 둔다.
  - 모양 단서: 오답에만 「~면」·「~기 전에」·「~ㄴ 뒤」·「~ㄹ 때」·「안 ~」·「~는데」가 몰리지 않게, 고친 뒤 `_fable_check.py`로 반영 전후를 센다. 여러 칸을 한 사람이 새로 쓰면 같은 어미로 몰리기 쉽다.
  - order: 앞뒤 줄을 바꿔 읽어도 자연스러우면 결함이다. 뒤 줄에 앞 줄을 가리키는 말(`With those ready,`, `So they'll …`)을 넣는다. 한 줄은 영어 15낱말 이하다.
  - 값을 고친 사람이 스스로 통과시키지 않는다. 재확인자가 쓴 값도 결과 검토 전에 다른 모델이 본다(묶음 14는 이 단계가 빠져 결과 검토 뒤에 20칸을 다시 봤다).
  - 문장 en을 바꾸면 함께 볼 곳: 그 문장의 why·decoy·오답·빈칸·words, order 줄, slider example, 단어 카드 예문, `in-<주제>.json`의 keyPhrase, 변경 목록(예문을 처음 바꾸는 단어 카드는 `kind: word`, `fields: [example]` 항목이 따로 필요하다).
  - 도구: 변경 목록에 한 건을 더할 때 `kp_common.append_changes`를 쓰지 않는다(위 참고). `_apply_canon.py`는 묶음마다 `THEMES`를 바꿔 쓰고, 이제 `skills`도 고친다. `verify_lesson_content.py`는 한 번에 85초쯤 걸리므로 기준 둘(HEAD, origin/master)·`go test ./...`·아이콘 테스트를 나란히 돌린다.
  - CI: PR에는 검사 3개(build-test·check·drift)가 있다. `gh pr checks <번호>`로 확인한다. PR을 검토 준비로 바꾼 직후에는 앱의 상태 조회가 0개로 나올 수 있다.
