---
id: 2-9
phase: 02-construction
stage: 09-lesson-four-steps
---

# [Stage 2-9] 상황 학습 4단계

## 검토 요약

- **정할 것:** OR 묶음 7(or-minimally-invasive·core-safety-or)을 담은 PR #45의 머지 여부. 머지 뒤 콘텐츠 배포 묶음은 OR 1~7이 된다(운영 배포는 쌓아서 한 번에)
- **한 일:** Sonnet 저작 → Opus 검토 A·B → Sonnet 수정 → keyPhrase 8문장 교체(오너 '추천대로', Opus) → 정본 합침. OR 위반 0(master 기준도), 두 주제 모두 keyPhrase 63/63, Go 테스트·아이콘 테스트·CI 통과
- **독립 리뷰:** 검토 A 49·51건, 검토 B 171·192건을 반영했다. keyPhrase 교체분은 결과 검토 전에 작성자와 다른 모델(Fable)로 다시 리뷰했다: 결함 20건(CRITICAL·HIGH 0) 가운데 수정 14건, 반박 6건
- **메인 세션이 직접 고친 곳:** Sonnet 수정의 16.4 오답·9.4 빈칸, keyPhrase 교체의 새 필드 6곳(minimally 15.0 ko·13.1 오답·20.2 오답, core 16.1 decoy·20.2 오답·order 16 줄 2)
- **가정(오너 확인):**
  - core-safety 20.2 `Let's take a moment to do it right.`는 태그 단어가 없다(w-moment 카드 뜻이 '순간'이라 뺌).
  - core-safety order 16 줄 2는 재계수 결과에 조건을 걸되, 미루는 일은 방 전체 수색과 엑스레이 요청뿐이다(필드 수색은 바로).
  - minimally 15.0은 마취과 지시의 복창(tagline)이고, order 15는 간호사가 스스로 의심하는 흐름이다.
  - 승인하신 core-safety 10.1 `Let's ask anesthesia to lower the oxygen and let the prep dry.`는 소독액 말리기까지 마취과에 부탁하는 뜻으로도 읽힌다(리뷰 지적, en은 오너 결정이라 그대로 둠).
- 근거: `server/content/tools/wip/icu-or-rest/README.md`의 묶음 7, `server/content/tools/wip/kp-2026-11-30/BRIEF.md`

상황 하나를 `단어 → 문장 → 가이드 대화 → 자유 대화` 네 단계로 배우게 하는 작업이다. 화면·서버 구현과 29개 부서 콘텐츠 생산(한 번에 저작 파이프라인)을 함께 다룬다.

- Build Spec: [lesson-four-steps-v44/build-spec-index.md](lesson-four-steps-v44/build-spec-index.md)
- 콘텐츠 파이프라인: `server/content/tools/pipeline/`(TASK·REVIEW·FIX), 묶음 기록은 `server/content/tools/wip/icu-or-rest/README.md`

## 승인 결과

#### 계획 승인 (2026-09-26 이전, 오너)

옛 흐름에서 승인되었다. 근거는 [HISTORY.md](../HISTORY.md)의 2-9 줄과 [DECISIONS.md](../DECISIONS.md)에 있다.

## 진행 기록

- 이전 기록은 [HISTORY.md](../HISTORY.md)에 있다.
- 2026-11-27 OR 묶음 1~6 master 반영(#39). 묶음 7(or-minimally-invasive·core-safety-or)은 검토 A 끝, 검토 B 중지 / 다음: B 검토 파일 완결 확인 → 수정 → keyPhrase 결정
- 2026-11-27 묶음 7 검토 B 완결 확인(브랜치 `content/2-9-or-batch7`). core-safety-or는 목록과 사본이 맞음(192건). minimally-invasive는 검토자가 마지막 점검(빈칸 27건 되돌림 등)을 사본에 반영한 뒤 목록을 다시 만들기 전에 멈춰서, 사본 기준으로 목록을 다시 조립함(198 → 171건) (1c2cf3f) / 다음: Sonnet 수정 → keyPhrase 결정 → 정본 합침
- 2026-11-27 묶음 7 Sonnet 수정. core-safety-or는 A 51·B 192 반영, changes 94, 사실문 둘 24 → 14 (226d573). or-minimally-invasive는 A 49·B 171 반영, changes 105, 사실문 둘 75 → 33. 메인 세션이 16.4 오답(위기 호출 대신 기구 가져오기)과 9.4 빈칸 fogging(정답 둘)을 고침 (f59f4ba). 둘 다 검사 통과·keyPhrase 63/63 / 다음: keyPhrase 결정(후보 8문장) → order 16(core-safety) 3줄·3.1 오답 손질 → 정본 합침
- 2026-11-30 keyPhrase 결정: 오너 '추천대로'. minimally-invasive 바꿈 4(K1 7.1 질문 꼴·K2 13.1 질문 꼴·K3 15.0 복창·K4 20.2 질문 꼴)·유지 8·chunks 7, core-safety-or 바꿈 4(K1 ask for an X-ray·K2 shouldn't close … or the X-ray is clear·K3 ask anesthesia·K6 take a moment)·유지 3·chunks 13. 작업 폴더 `wip/kp-2026-11-30/` 준비, 결정 내용과 지시 요점은 BRIEF.md. 교체 에이전트는 재부팅으로 파일을 쓰기 전에 멈춤 (256c03b) / 다음: BRIEF.md대로 Opus 교체 다시 실행 → 새 8문장 v46 필드 판정 → 정본 keyPhrases·seed 교체 → 정본 합침
- 2026-11-30 묶음 7 keyPhrase 교체(minimally 84edecd, core-safety ea1499c)와 정본 합침(7d69e2f). 메인 세션이 새 필드 5곳을 다시 판정해 고침. OR 위반 0·keyPhrase 63/63·Go 테스트·아이콘 테스트 통과 / 다음: 오너 결과 검토(PR #45 머지) → 남은 OR 19주제(묶음 8)
- 2026-11-30 결과 검토 전 독립 리뷰(Fable): 결함 20건(CRITICAL·HIGH 0, MEDIUM 8) 가운데 수정 14건(decoy 4·오답 3·order 7·why 3·빈칸 1·15.0 ko·w-ask 태그 2), 반박 6건(order 16 everywhere 유지, 15 틀, B 통과 decoy 2, 오너 승인 en, persona tagline). minimally 13.1·20.2 오답도 B 기준으로 다시 판정(6b94de8). 정본 다시 합침, OR 위반 0·master 기준 V16 통과 (de1538a) / 다음: 오너 결과 검토(PR #45 머지) → 남은 OR 19주제(묶음 8)
- 2026-11-30 리뷰어 재확인: order 7 첫 수정안(first/Then)이 '환기 조정 전에 먼저 지켜보자'로 읽히고 금지 묶음말을 써서, 줄 2를 환기 질문에·줄 3을 줄 2의 watch에 묶음. 정본 다시 합침, OR 위반 0(브랜치·master 기준) / 다음: 오너 결과 검토(PR #45 머지)
- 2026-11-30 PR #45 오너 머지(묶음 7 결과 승인). OR 정본 16주제, 남은 OR 19주제 / 다음: 묶음 8 주제 고르기
- 2026-11-30 묶음 8 주제는 core-handoff-or·or-preop-anxiety. 기준은 여정 순서(`nurse/themes.yaml`의 order)다. core-handoff-or(30)는 남은 하나뿐인 OR 부서 코어라 OR 트랙 앞쪽에서 학습자가 먼저 만나고, 이것으로 OR 코어 4주제가 모두 채워진다. or-preop-anxiety(130)는 남은 심화 주제 가운데 여정에서 가장 앞이다(이미 합친 preop-verification·assessment·checklist 다음). 다음 후보는 or-preop-special-age(140)·or-preop-meds(150). 작업 브랜치 `content/2-9-or-batch8`(앱이 만든 worktree 브랜치 이름을 바꿈) / 다음: Sonnet 저작 A‖B
- 2026-11-30 묶음 8 Sonnet 저작 A‖B와 합침. 두 주제 모두 검사 통과(위반·경고 0)·keyPhrase 63/63, 정답 위치(swap·context·slider·빈칸)를 고르게 나눔. core-handoff-or 단어 196 → 179·changes 49, or-preop-anxiety 단어 210 → 195·changes 64. 오답 둘 다 사실문인 문장은 저작 단계에서 handoff 7·anxiety 8 (c67ac6c·aa6f760·d665796) / 다음: Opus 검토 A‖B → Sonnet 수정
- 2026-11-30 묶음 8 Opus 검토 A. or-preop-anxiety 67건(안전·범위·사실·약속 14, 유도 중 거부를 꺾는 19.3 "just let it happen" 포함)·KP 결정 14, core-handoff-or 49건(swap ko 21개가 정답이 아닌 바꿀 대상 문장을 옮김 — SentSwap 화면과 대조해 확인)·KP 결정 6. or-preop-anxiety 검토 B 124건(안전 11·정답 둘 34) (a56fc1f·1cb297c·8e8abdd) / 다음: Sonnet 수정, handoff 검토 B
- 2026-11-30 keyPhrase 결정: 오너 '추천대로'(중재자 경유). anxiety 바꿈 3(7.1 마취팀이 설명, 7.2 ensure 빼기, 4.2 Once you're settled)·handoff 바꿈 1(20.1 ten micrograms a minute)·유지 16, seed 3곳(anxiety 상황 7 brief·goals·skills '마취팀 연결', 상황 19 brief·goals[1] 거부 의사를 마취팀에, handoff 상황 6 tagline "on the same page"), KP chunks 다시 자르기 37문장(anxiety 22·handoff 15, 7.1은 K1로 해소). 작업 폴더 `wip/kp-2026-11-30b/`, 결정 요점은 BRIEF.md / 다음: Sonnet 수정 끝나면 Opus keyPhrase 교체
- 2026-11-30 or-preop-anxiety Sonnet 수정(A 67·B 124 반영, changes 104, 검사 통과·keyPhrase 63/63). 메인 세션이 수정 담당의 새 값 3곳을 고침: 7.3 decoy·오답(약사로 부를 사람 바꾸기), 0.4 오답(곁에 있는 사람만 아내로), 18.3 오답(같은 모양 하나) (c61deaf). keyPhrase 교체 입력 복사 (b660524) / 다음: Opus keyPhrase 교체(anxiety)
- 2026-11-30 core-handoff-or 검토 B 172건(안전 64·정답 둘 42) (dfb32bf). 검토 B가 묶음 7과 다르게 본 세 판정을 맞춤: 상태 보고 항목 바꾸기는 7.0·7.3·11.1 통과·3.0(부위 표시 확인)은 실패, decoy는 끼워 읽은 문장이 그 장면의 다른 정답 행동이 되면 정답 둘, 기록 항목 바꾸기는 안전. A가 놓친 4.3·4.4(KP 4.1 '정상 범위'와 모순)·12.3 ko도 수정에 넣음 / 다음: Sonnet 수정(handoff)
- 2026-11-30 or-preop-anxiety keyPhrase 교체(Opus, 3문장·chunks 22·order 4·7·19·goal 3)와 정본 합침. 메인 세션이 7.2 빈칸(asked·told는 넣어도 말이 됨 → late·afraid)·goal 2 → 1을 교체 스크립트에 넣음. 정본 keyPhrases 3줄·seed 상황 7(brief·goals·skills)·19(brief·goals[1]). OR 위반 0(HEAD·origin/master 기준, 경고 21은 MH·timeout), Go 테스트·아이콘 테스트 9/9 통과 (8968086) / 다음: handoff keyPhrase 교체, 독립 리뷰
- 2026-11-30 core-handoff-or Sonnet 수정(A 48·B 172·부르는 쪽 추가 4 반영, swap ko 21, 4.3 칼륨·4.4 혈당으로 모순 해소, changes 80). 수정 담당이 decoy 48개를 장면과 동떨어진 말(billing·pharmacy·visitor 몰림)로 바꿔, 메인 세션이 46개를 검토 B 값으로 되돌리고 0.0(ko와 같은 뜻)·20.0(확인이 빠짐)만 새로 고름. 부르는 쪽 2번 지시(다른 정답 행동이면 정답 둘)가 넓게 읽힌 탓 — decoy 기준은 brief대로 "ko에 맞는 다른 문장이 되는가"로 둠. 6.3 빈칸 team → elevator (1d20da0) / 다음: handoff keyPhrase 교체(Opus)
- 2026-11-30 독립 리뷰 입력: `wip/kp-2026-11-30b/_review_input.py`가 검토 B 사본과 최종을 대조해 검토 B를 거치지 않은 값만 뽑음(anxiety 문장 46·order 10). anxiety Fable 리뷰 시작
- 2026-11-30 anxiety 독립 리뷰(Fable) 26건(HIGH 1·MEDIUM 10·LOW 9·NIT 6) 가운데 수정 21, 반박 2, 그대로 3 — `_fable_or-preop-anxiety.py`(교체 스크립트 다음에 돌림). core-handoff-or keyPhrase 교체(Opus, 20.1 단위·chunks 15·decoy 9·상황 20 context·order)와 정본 keyPhrases 1줄·상황 6 tagline. 두 주제 정본 다시 합침, OR 위반 0(HEAD·origin/master), Go 테스트·아이콘 테스트 9/9·keyPhrase 63/63 (7ed7623). README 묶음 8 기록, 남은 OR 17주제 (0ca0e4f) / 다음: handoff 독립 리뷰(Fable) 반영 → 검토 요약 → 결과 검토
