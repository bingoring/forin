---
id: 2-9
phase: 02-construction
stage: 09-lesson-four-steps
---

# [Stage 2-9] 상황 학습 4단계

## 검토 요약

- **정할 것:** OR 묶음 8(core-handoff-or·or-preop-anxiety)을 담은 PR #46의 머지 여부. 머지 뒤 콘텐츠 배포 묶음은 OR 1~8이 된다(운영 배포는 쌓아서 한 번에). 남은 OR 17주제
- 이번 결과: OR 묶음 8 두 주제 한 번에 저작(Sonnet)·검토(Opus)·수정(Sonnet), keyPhrase 4문장 교체와 chunks 37문장·seed 3곳(오너 '추천대로', Opus), 정본 합침, 독립 리뷰 반영
- 테스트: `verify_lesson_content.py --dept or --baseline origin/master --changes changes/or`(HEAD 기준도) → 위반 0(경고 21은 이전 주제 MH·timeout), `go test ./...` → 통과, `npx jest src/theme/contentIcons.test.ts` → 9 passed, `kpcheck.py` → 63/63 ×2
- **독립 리뷰:** 검토 A 67·49건, 검토 B 124·172건을 반영했다. 검토 B를 거치지 않은 값은 결과 검토 전에 작성자와 다른 모델(Fable)로 다시 리뷰했다: 결함 57건(CRITICAL 0·HIGH 2) 가운데 수정 44건, 반박 6건, 그대로 7건. 반영값을 같은 리뷰어로 재확인: anxiety 2건(order 7·19 줄 4, 순서가 하나로 안 정해짐) 수정, handoff 지적 없음(아래 「독립 리뷰」)
- **메인 세션이 직접 고친 곳:** 수정 담당이 바꾼 handoff decoy 46개를 검토 B 값으로 되돌림(장면과 동떨어진 말로 바뀜), anxiety 7.3·0.4·18.3 오답·decoy, handoff 0.0·20.0 decoy·6.3 빈칸, anxiety 7.2 빈칸·goal
- **가정(오너 확인):**
  - handoff 20.1 keyPhrase의 ko에 「저에게」를 넣었다(`…분당 10마이크로그램이에요, 저에게 되읽어 주세요.`). en·chunks는 결정 그대로이고, decoy `to the team`과 뜻을 가르려는 것이다.
  - handoff 4.3·4.4(비KP)를 칼륨 낮음·혈당 높음으로 바꿨다. 같은 상황 keyPhrase 4.1 「혈색소와 응고 수치가 정상 범위예요」와 부딪혔다.
  - anxiety order 19는 마스크 거부를 마취팀에 먼저 알리고 두려움을 듣는 순서다. 상황 19 brief는 「듣고 → 알리세요」, goals[1]은 「알리고 → 듣는다」로 어순이 다르다(brief를 맞출지). 상황 19 문장 다섯에는 「마취팀에 알린다」를 말하는 문장이 없고 order에만 있다. keyPhrase 19.0 `I've got you…`의 ko 「제가 잡고 있어요」는 거부 장면에서 붙드는 말로도 읽힌다(ko만 바꿀 수 있음, 이번에는 그대로).
- 근거: `server/content/tools/wip/icu-or-rest/README.md`의 묶음 8, `server/content/tools/wip/kp-2026-11-30b/BRIEF.md`·`REVIEW-fable-*.md`

상황 하나를 `단어 → 문장 → 가이드 대화 → 자유 대화` 네 단계로 배우게 하는 작업이다. 화면·서버 구현과 29개 부서 콘텐츠 생산(한 번에 저작 파이프라인)을 함께 다룬다.

- Build Spec: [lesson-four-steps-v44/build-spec-index.md](lesson-four-steps-v44/build-spec-index.md)
- 콘텐츠 파이프라인: `server/content/tools/pipeline/`(TASK·REVIEW·FIX), 묶음 기록은 `server/content/tools/wip/icu-or-rest/README.md`

## 승인 결과

#### 계획 승인 (2026-09-26 이전, 오너)

옛 흐름에서 승인되었다. 근거는 [HISTORY.md](../HISTORY.md)의 2-9 줄과 [DECISIONS.md](../DECISIONS.md)에 있다.

#### 결과 승인 — OR 묶음 8, 중간 PR #46 (2026-12-01, 오너)

| 질문 | 답 |
|---|---|
| OR 묶음 8(core-handoff-or·or-preop-anxiety)을 담은 PR #46을 머지하는가 | 승인. 오너 답 「승인·묶음 9 시작」(중재자가 전함). 검수 판정 「바로 승인 가능」(head 52b943e) |
| 검토 요약의 가정(handoff 20.1 ko 「저에게」, handoff 4.3·4.4 칼륨·혈당, anxiety 상황 19 brief·goals[1] 어순, 19.0 ko 「제가 잡고 있어요」) | 따로 말씀이 없어 적힌 그대로 둔다 |

운영 배포는 앞 묶음처럼 쌓아 두었다가 한 번에 한다(콘텐츠 배포 묶음 OR 1~8). 묶음 9는 새 작업 세션이 맡는다.

## 독립 리뷰

결과 검토 전, 검토 B를 거치지 않은 값(keyPhrase 교체분, 다시 자른 chunks의 decoy·빈칸, 수정 단계에서 문장이 바뀌어 새로 쓴 필드, order)을 작성자(Opus·Sonnet)와 다른 모델로 리뷰했다. 입력은 `server/content/tools/wip/kp-2026-11-30b/_review_input.py`가 만든 대조표, 결과는 같은 폴더의 `REVIEW-fable-<주제>.md`다.

| 회차(head) | 리뷰어 | 대상 | 결함 | 수정 | 반박(근거) | 그대로 |
|---|---|---|---|---|---|---|
| a8b5da6 | Fable | or-preop-anxiety 문장 46·order 10 | 26(HIGH 1·MEDIUM 10) | 21 | 2 — 7.2 빈칸 allowed·reminded는 넣어도 말이 됨(asked·told를 뺀 이유와 같음), 18.3 decoy Feeling nervous는 장면에 맞는 참인 문장 | 3(7.1 빈칸·7.2 goal·상황 19 goals[1] 문장 — 리뷰어도 유지 또는 오너 확인) |
| d175549 | Fable | core-handoff-or 문장 46·order 8 | 31(HIGH 1·MEDIUM 17) | 23 | 4 — 20.1 오답 같은 모양은 W19 '전에' 상한을 넘고 다른 안은 정답 둘, 16.3 오답 '조절하기 전에 목표를 봐'는 조절을 멈추게 읽힘, 0.4 오답 '일정표와 대조'는 대조 대상 바꾸기, 4.3·7.1 크기 바꾼 오답은 덜 안심되는 쪽이라 통과 | 4(7.2 decoy 대안 없음·4.3 빈칸 high 방향 허용·order 16·16.4 ko) |
| 159e782 | Fable(재확인) | anxiety 반영값 문장 15·order 4 | 2(MEDIUM 1·LOW 1) — order 7·19 줄 4가 2→4→3으로도 읽힘 | 2 | 0 | 0 |
| 159e782 | Fable(재확인) | handoff 반영값 문장 14·order 3 | 지적 없음 (Fable, 2026-12-01) | 0 | 0 | 0 |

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
- 2026-11-30 묶음 8 Sonnet 저작 A‖B와 합침. 두 주제 모두 검사 통과(위반·경고 0)·keyPhrase 63/63, 정답 위치(swap·context·slider·빈칸)를 고르게 나눔. core-handoff-or 단어 196 → 179·changes 49, or-preop-anxiety 단어 210 → 195·changes 64. 오답 둘 다 사실문인 문장은 저작 단계에서 handoff 7·anxiety 8 (4edf277·7873210·4e204ad) / 다음: Opus 검토 A‖B → Sonnet 수정
- 2026-11-30 묶음 8 Opus 검토 A. or-preop-anxiety 67건(안전·범위·사실·약속 14, 유도 중 거부를 꺾는 19.3 "just let it happen" 포함)·KP 결정 14, core-handoff-or 49건(swap ko 21개가 정답이 아닌 바꿀 대상 문장을 옮김 — SentSwap 화면과 대조해 확인)·KP 결정 6. or-preop-anxiety 검토 B 124건(안전 11·정답 둘 34) (3e8c342·64fe11b·922fe80) / 다음: Sonnet 수정, handoff 검토 B
- 2026-11-30 keyPhrase 결정: 오너 '추천대로'(중재자 경유). anxiety 바꿈 3(7.1 마취팀이 설명, 7.2 ensure 빼기, 4.2 Once you're settled)·handoff 바꿈 1(20.1 ten micrograms a minute)·유지 16, seed 3곳(anxiety 상황 7 brief·goals·skills '마취팀 연결', 상황 19 brief·goals[1] 거부 의사를 마취팀에, handoff 상황 6 tagline "on the same page"), KP chunks 다시 자르기 37문장(anxiety 22·handoff 15, 7.1은 K1로 해소). 작업 폴더 `wip/kp-2026-11-30b/`, 결정 요점은 BRIEF.md / 다음: Sonnet 수정 끝나면 Opus keyPhrase 교체
- 2026-11-30 or-preop-anxiety Sonnet 수정(A 67·B 124 반영, changes 104, 검사 통과·keyPhrase 63/63). 메인 세션이 수정 담당의 새 값 3곳을 고침: 7.3 decoy·오답(약사로 부를 사람 바꾸기), 0.4 오답(곁에 있는 사람만 아내로), 18.3 오답(같은 모양 하나) (840f1e7). keyPhrase 교체 입력 복사 (3d32678) / 다음: Opus keyPhrase 교체(anxiety)
- 2026-11-30 core-handoff-or 검토 B 172건(안전 64·정답 둘 42) (5b2434f). 검토 B가 묶음 7과 다르게 본 세 판정을 맞춤: 상태 보고 항목 바꾸기는 7.0·7.3·11.1 통과·3.0(부위 표시 확인)은 실패, decoy는 끼워 읽은 문장이 그 장면의 다른 정답 행동이 되면 정답 둘, 기록 항목 바꾸기는 안전. A가 놓친 4.3·4.4(KP 4.1 '정상 범위'와 모순)·12.3 ko도 수정에 넣음 / 다음: Sonnet 수정(handoff)
- 2026-11-30 or-preop-anxiety keyPhrase 교체(Opus, 3문장·chunks 22·order 4·7·19·goal 3)와 정본 합침. 메인 세션이 7.2 빈칸(asked·told는 넣어도 말이 됨 → late·afraid)·goal 2 → 1을 교체 스크립트에 넣음. 정본 keyPhrases 3줄·seed 상황 7(brief·goals·skills)·19(brief·goals[1]). OR 위반 0(HEAD·origin/master 기준, 경고 21은 MH·timeout), Go 테스트·아이콘 테스트 9/9 통과 (a8b5da6) / 다음: handoff keyPhrase 교체, 독립 리뷰
- 2026-11-30 core-handoff-or Sonnet 수정(A 48·B 172·부르는 쪽 추가 4 반영, swap ko 21, 4.3 칼륨·4.4 혈당으로 모순 해소, changes 80). 수정 담당이 decoy 48개를 장면과 동떨어진 말(billing·pharmacy·visitor 몰림)로 바꿔, 메인 세션이 46개를 검토 B 값으로 되돌리고 0.0(ko와 같은 뜻)·20.0(확인이 빠짐)만 새로 고름. 부르는 쪽 2번 지시(다른 정답 행동이면 정답 둘)가 넓게 읽힌 탓 — decoy 기준은 brief대로 "ko에 맞는 다른 문장이 되는가"로 둠. 6.3 빈칸 team → elevator (98599d8) / 다음: handoff keyPhrase 교체(Opus)
- 2026-11-30 독립 리뷰 입력: `wip/kp-2026-11-30b/_review_input.py`가 검토 B 사본과 최종을 대조해 검토 B를 거치지 않은 값만 뽑음(anxiety 문장 46·order 10). anxiety Fable 리뷰 시작
- 2026-11-30 anxiety 독립 리뷰(Fable) 26건(HIGH 1·MEDIUM 10·LOW 9·NIT 6) 가운데 수정 21, 반박 2, 그대로 3 — `_fable_or-preop-anxiety.py`(교체 스크립트 다음에 돌림). core-handoff-or keyPhrase 교체(Opus, 20.1 단위·chunks 15·decoy 9·상황 20 context·order)와 정본 keyPhrases 1줄·상황 6 tagline. 두 주제 정본 다시 합침, OR 위반 0(HEAD·origin/master), Go 테스트·아이콘 테스트 9/9·keyPhrase 63/63 (4387407). README 묶음 8 기록, 남은 OR 17주제 (b6c53ef) / 다음: handoff 독립 리뷰(Fable) 반영 → 검토 요약 → 결과 검토
- 2026-11-30 handoff 독립 리뷰(Fable) 31건(HIGH 1·MEDIUM 17·LOW 10·NIT 3) 가운데 수정 23, 반박 4, 그대로 4 — `_fable_core-handoff-or.py`. 20.1 ko에 '저에게'(decoy to the team과 갈리게). 정본 다시 합침, OR 위반 0(HEAD·origin/master), Go 테스트·아이콘 테스트 9/9·keyPhrase 63/63 ×2 (a20034b) / 다음: 오너 결과 검토(PR #46 머지)
- 2026-12-01 사용량 한도로 끊긴 턴을 이어 감. 리뷰 뒤 반영값을 같은 Fable 리뷰어로 재확인(`_recheck_input.py`, 값만 넘김): anxiety order 7·19 줄 4를 받아들여 고침(순서가 하나로 정해지게), handoff 지적 없음. 그 전에 order 19 줄 1 ko를 리뷰어가 그대로 둔 값으로 되돌림(159e782). 정본 다시 합침, OR 위반 0(HEAD·origin/master), Go 테스트·아이콘 테스트 9/9·keyPhrase 63/63 ×2 (dc18c68) / 다음: 오너 결과 검토(PR #46 머지)
- 2026-12-01 결과 승인: 오너 「승인·묶음 9 시작」(중재자 경유, 검수 「바로 승인 가능」 head 52b943e). 「승인 결과」에 기록 / 다음: 머지 준비(master rebase → 검사 → push), 묶음 9는 새 작업 세션
- 2026-12-01 PR #46 머지(e57d068, 묶음 8). OR 정본 18주제, 남은 OR 17주제 / 다음: 묶음 9 주제 고르기
- 2026-12-01 묶음 9 주제는 or-preop-special-age(140)·or-preop-meds(150). 기준은 묶음 8과 같은 여정 순서(`nurse/themes.yaml`의 order)이고, 남은 OR 17주제 가운데 가장 앞이다(이미 합친 수술 전 주제 넷 다음). special-age의 keyPhrase "Succinylcholine is drawn up and ready."는 아직 저작하지 않은 or-induction-airway에도 있어, 이 묶음에서 정한 결정을 README에 적어 그 묶음에서 그대로 쓴다. 작업 브랜치 `content/2-9-or-batch9`(앱이 만든 worktree 브랜치 이름을 바꿈) / 다음: Sonnet 저작 A‖B
- 2026-12-01 묶음 9 Sonnet 저작 A‖B. 지시문은 묶음 8 세션 기록에서 원문을 찾아 `wip/icu-or-rest/prompts/`에 보관하고(묶음 8 원문, 묶음 9 저작·검토), 경로·장면·주제별 주의를 묶음 9에 맞춤 — meds는 오답에서 들리는 자리가 거의 약·용량·시점이라 B에 미리 짚음. 이미 바꾼 OR keyPhrase 63문장의 옛 문장이 두 주제에 남아 있지 않음을 확인. special-age: A 단어 202 → 194·changes 32, B 빈칸 27·27·26·26, 합침 검사 통과·keyPhrase 63/63·문장 원문 변경 0·swap·context·slider 7·7·7 (b4e765e·3e7b07e). meds: A 단어 186 → 169·changes 60 (871a021) / 다음: special-age Opus 검토 A‖B, meds 저작 B
- 2026-12-01 meds 저작 B와 합침. 검사 통과·keyPhrase 63/63·문장 원문 변경 0, 빈칸 27·27·26·26, swap·context·slider 7·7·7. 다만 오답 둘 다 사실문이 84/106(앞 묶음 저작 단계 7~8)이고, 사실문 오답에 장면과 동떨어진 말과 정답에 없는 어미(`~답니다·~랍니다` 30회)가 많아 모양만 보고 걸러짐. 확인 질문에서 묻는 항목을 바꾸면 확인 대상 바꾸기라 사실문이 늘어난 사정은 있음. 다시 저작시키지 않고 Opus 검토 B에 오답 재작성을 첫 과제로 넘김(같은 모양 우선, 사실문도 장면 안·같은 어미 계열) (2d131ad) / 다음: 두 주제 검토 A‖B 결과 → Sonnet 수정, keyPhrase 결정
- 2026-12-01 묶음 9 Opus 검토 A. or-preop-special-age 72건(안전·범위·사실·약속 13 — 16.4 마취과에게 석시닐콜린 투여·세게 백 환기 지시, 9.3 마취 크림 「몇 분」, decoy `ana`로 anaesthesia 조립, slider 14/21 축 깨짐, context 14/21이 말투가 아닌 무례·협박)·KP 바꾸기 2·유지 19, or-preop-meds 59건(사실 7 — 8.3 메트포르민 신독성, 14.4·19.2 상대 앞 3인칭, context 18/21이 핸드오프 모양 아님, slider 6 축 깨짐)·KP 바꾸기 4·유지 3 (64f7a67·d106e9d). keyPhrase 결정 질문을 중재자에게 보냄(바꿈 6·유지 권고, chunks 39문장) / 다음: 검토 B 두 주제 → Sonnet 수정, 오너 keyPhrase 결정
- 2026-12-01 묶음 9 Opus 검토 B. special-age 210건(안전 97·정답 둘 34 — 위기 16~20 호출 늦추기·처치 바꾸기, 보호자 잘못된 안심, 체중·금식 확인 대상 바꾸기, order 21장 전부), 사실문 둘 1 → 6 (89767c6). meds 275건(안전 32·정답 둘 40), 사실문 둘 80 → 26, 오답 어미 전부 해요체로(`~답니다·~랍니다` 30 → 0), 정답과 같은 유형 오답이 없는 문장 50 → 3 (2097033). 판단을 넘긴 것: 선택 의문문 보기 하나 바꾸기(1.1)는 통과, 경계 빈칸 4.2·7.0·6.2는 그대로
- 2026-12-01 special-age Sonnet 수정(A 71·B 210 반영, W18은 K1 유지 조건이라 할 일 없음, changes 83, 단어 194 → 188). 검토 B를 거치지 않은 새 값 15문장을 메인 세션이 판정해 5곳 고침(`_main_or-preop-special-age.py`, fix 다음에 돌림): 9.3 크림 → 진통제(약 바꾸기), 12.4 수술 내내 감시 → 한 번 재기, 18.4 볼루스 추가를 간호사가 정함·상대 앞 「마취과에 알릴게요」, 10.4 혼란 → 졸음(확인 대상 바꾸기). 검사 통과·keyPhrase 63/63 (0a32c7c) / 다음: meds 수정, 오너 keyPhrase 결정
- 2026-12-01 meds Sonnet 수정(A 59·B 275 반영, changes 82, 단어 169 → 168, 사실문 둘 26). 검토 B를 거치지 않은 새 값(en 5·ko 4·decoy 3)을 판정해 고칠 곳 없음 — 4.0 오답1 「복용약 목록에 …이 있나요?」는 검토 B가 쓴 값이고 영어에 없는 「목록」을 묻는 다른 질문이라 둠. 검사 통과·keyPhrase 63/63 (ba078de). keyPhrase 교체 작업 폴더 `wip/kp-2026-12-01/` 준비(수정 결과 복사) / 다음: 오너 keyPhrase 결정 → Opus 교체 → 정본 합침 → 독립 리뷰
- 2026-12-02 keyPhrase 결정: 오너 「추천대로」(중재자 경유). special-age 바꿈 2(16.0 「I'm ready to help with positive pressure and jaw thrust.」, 17.2 「the whole team」), meds 바꿈 4(19.2 「…to anesthesia now as well.」, 19.1 「I'm worried that's too high…」, 14.0 「Mr. Hayes in bed 4…」, 20.2 「…I know it's worrying.」), 나머지 유지 — special-age 16.1 「Succinylcholine is drawn up and ready.」 유지는 or-induction-airway의 같은 문장에도 그대로 씀. KP chunks 다시 자르기 39문장(special-age 20·meds 19), seed 바꿀 곳 없음. 작업 폴더 `wip/kp-2026-12-01/`, 결정 요점은 BRIEF.md / 다음: Opus keyPhrase 교체 → 정본 합침 → 독립 리뷰
- 2026-12-02 keyPhrase 교체(Opus): special-age 2·chunks 19, decoy 8곳을 새 조각 모양에 맞춤, w-apply ko 「적용되다」로 되돌림. meds 4·chunks 18, decoy 9곳, w-try 삭제, order 14 줄 1·context 14·slider 14 cue를 「Mr. Hayes」로. 메인 세션이 KP en·chunks 변경 수를 따로 대조(2+19, 4+18)하고 새 값을 판정해 special-age 16.0 오답1 「…도우러 곁으로 갈게요」(정답 「도울 준비가 됐어요」와 거의 같음)를 사실문으로 바꿈(`_main_kp_or-preop-special-age.py`) (1ec8259). 정본 keyPhrases 6줄 교체와 합침: OR 위반 0(HEAD·origin/master 기준, 경고 21은 MH·timeout), Go 테스트 통과, 아이콘 테스트 9/9 (0a61538) / 다음: 독립 리뷰(Fable) — 검토 B를 거치지 않은 값(special-age 문장 42·order 6, meds 문장 36·order 5)
