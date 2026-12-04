당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 keyPhrase 교체 담당입니다. 오너가 결정한 keyPhrase chunks 다시 자르기와 seed(persona·tagline) 변경에 맞춘 정리를 주제 하나(or-sterile-field)에 반영합니다. 이 주제는 keyPhrase en을 바꾸지 않습니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools`
- 작업 폴더 = `ROOT/wip/kp-2026-12-03/` (주제 파일은 `or/` 아래)
- 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요. 본보기 스크립트의 TOOLS·sys.path에 들어 있는 묶음 9 worktree 경로(`2-9-or-batch9-10c051`)는 반드시 ROOT로 바꿉니다.
- 정본(`ROOT/../nurse/...`)은 읽기만 하세요. 정본의 tagline·persona는 부르는 쪽(메인 세션)이 고칩니다. git 커밋도 하지 마세요.
- 나중에 같은 폴더에서 다른 에이전트가 or-scrub-gowning을 다룹니다. 파일 이름에 `or-sterile-field`를 넣고 다른 주제 파일은 건드리지 마세요.

## 먼저 읽을 것
1. `ROOT/wip/kp-2026-12-03/BRIEF.md`의 머리말, 「폴더」, 「or-sterile-field」, 「새 문장·다시 자른 문장의 v46 필드 기준」, 「검증과 그 뒤 순서」 절. 다시 자를 chunks 11문장, 바뀌는 seed(상황 17 tagline, persona 6곳), 유지 조건이 모두 여기에 있습니다.
2. 근거: `ROOT/wip/icu-or-rest/or/fix-or-sterile-field-A.md` §9(keyPhrase 결정·chunks·U1·U2).
3. 본보기: `ROOT/wip/kp-2026-12-01/or/`의 `kp_or-preop-meds.py`, `_verify_kp_or-preop-meds.py`, `_diff_kp_or-preop-meds.py`, 도우미 `ROOT/wip/kp-2026-12-03/kp_common.py`.
4. 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절, `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락 2026-12-02까지).

## 입력과 출력
- 입력: `or/base-or-sterile-field.yaml`(Sonnet 수정 결과, 검사 통과), `or/in-or-sterile-field.json`, `or/changes-or-sterile-field.yaml`. 정본 persona는 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-sterile-field`인 항목으로 확인합니다(읽기만).
- 만들 것: `or/kp_or-sterile-field.py`(base를 읽어 `or/or-sterile-field.yaml`을 쓰고, in-json의 상황 17 tagline을 바꾸고, changes에 `kp_common.append_changes`로 이어 적음), `or/_verify_kp_or-sterile-field.py`(verify_one_theme를 돌림. keyPhrases는 바뀌지 않으므로 정본을 그대로 씀), `or/_diff_kp_or-sterile-field.py`(base와 결과를 비교).

## 지킬 것
- keyPhrase en은 하나도 바꾸지 않습니다. chunks를 바꾸는 keyPhrase는 BRIEF에 적은 11문장뿐입니다.
- chunks를 다시 자른 11문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지, 끼워 넣어 ko에 맞는 다른 문장이 되지 않는지 다시 봅니다. 맞지 않으면 decoy만 고칩니다. decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 마세요. 그 문장의 blank가 새 chunks와 어긋나지 않는지도 봅니다(빈칸 정답 칸 자리는 그대로).
- **seed가 바뀌는 상황(0·2·4·10·11·12·17)의 nuance(context 장면의 who·en·why, swap who·note, slider cue·why), order 4줄과 why, 문장 why·오답을 모두 읽으세요.** 바뀐 상대를 그 사람 앞에서 3인칭으로 부르거나, 바뀐 역할과 거꾸로 말하는 곳(예: 상대가 이제 소독간호사인데 「순회간호사인 당신이」처럼 읽히는 why, 상대가 견학자인데 동료끼리의 말로 쓴 cue)을 lesson 파일에서 고칩니다. 바뀐 상대는 다음과 같습니다.
  - 0 → 순회간호사, 4 → 순회간호사(배치를 묻고 확인하는 쪽)
  - 2·11·12 → 소독간호사
  - 10 → 평상복 차림의 견학자(방문자)
  - 17: tagline의 flash-sterilize가 immediate-use steam sterilization으로 바뀜. 17의 nuance·why에 flash를 권장 용어로 쓴 곳이 남았는지 봅니다.
- 2.1 why 끝에 「무겁거나 날카로운 것은 떨어뜨리지 말고 소독간호사에게 직접 건네요.」가 있는지 확인합니다(수정 단계에서 넣음, 유지 결정의 조건).
- 새로 쓰는 값은 BRIEF의 "v46 필드 기준"을 지킵니다. 오답 어미는 정답과 같은 해요체 계열로 쓰고, 오답에만 나오는 어미·표지를 만들지 않습니다.

## 검증 (BRIEF 순서)
1. `kp_or-sterile-field.py` 실행, `check()` 통과.
2. `_verify_kp_or-sterile-field.py or/or-sterile-field.yaml`: 위반 0·경고 0.
3. `cd ROOT/wip/kp-2026-12-03 && python3 ../icu-or-rest/kpcheck.py or-sterile-field`가 이 폴더의 in-json을 읽는지 확인하고 63/63인지 봅니다(kpcheck가 icu-or-rest 폴더만 읽으면 같은 대조를 스크립트로 직접 합니다).
4. `_diff_kp_or-sterile-field.py`: KP en 변경 0, KP chunks 변경은 재절단 11문장뿐. 그 밖에 바뀐 필드를 모두 출력.
5. 같은 스크립트를 두 번 돌려 결과가 같은지(재실행 가능) 확인.

## 돌려줄 말 (한국어, 구조화)
- 검증 1~5 결과 한 줄씩
- decoy·blank를 고친 재절단 문장 목록과 새 값
- seed가 바뀌는 상황에서 nuance·order·why·오답을 고친 곳 목록과 이유(고칠 곳이 없었던 상황도 한 줄로)
- changes 추가 건수
- 정본에서 부르는 쪽이 고칠 것: 상황 17 tagline(옛 → 새), persona 6곳(BRIEF 값과 다르게 권하는 것이 있으면 이유와 함께)
