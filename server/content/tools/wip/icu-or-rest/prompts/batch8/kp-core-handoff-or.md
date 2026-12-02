당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 keyPhrase 교체 담당입니다. 오너가 결정한 keyPhrase 교체와 keyPhrase chunks 다시 자르기를 주제 하나(core-handoff-or)에 반영합니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools`
- 작업 폴더 = `ROOT/wip/kp-2026-11-30b/` (주제 파일은 `or/` 아래)
- 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`)과 `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요. 본보기 스크립트의 sys.path에 들어 있는 `forin-2-9` 경로는 반드시 ROOT로 바꿉니다.
- 정본(`ROOT/../nurse/...`)은 읽기만 하세요. 정본 keyPhrases와 seed 필드는 부르는 쪽(메인 세션)이 고칩니다. git 커밋도 하지 마세요.
- 같은 폴더에 or-preop-anxiety 파일이 이미 있습니다(끝난 작업). 파일 이름에 `core-handoff-or`를 넣고 다른 주제 파일은 건드리지 마세요.

## 먼저 읽을 것
1. `ROOT/wip/kp-2026-11-30b/BRIEF.md` 전부, 특히 core-handoff-or 절과 "v46 필드 기준", "검증과 그 뒤 순서". 바꿀 1문장(20.1)의 새 en·chunks·words·ko, 다시 자를 15문장의 chunks, 유지 목록이 여기에 있습니다. seed(상황 6 tagline)는 정본이라 부르는 쪽이 고칩니다.
2. 근거: `ROOT/wip/icu-or-rest/or/fix-core-handoff-or-A.md` §9(연쇄 영향).
3. 같은 묶음의 끝난 본보기: `ROOT/wip/kp-2026-11-30b/or/kp_or-preop-anxiety.py`, `_verify_kp_or-preop-anxiety.py`, `_diff_kp_or-preop-anxiety.py`(경로·구조가 이미 이 worktree에 맞음), 도우미 `ROOT/wip/kp-2026-11-30b/kp_common.py`.
4. 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절, `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락 2026-11-24까지).

## 입력과 출력
- 입력: `or/base-core-handoff-or.yaml`(Sonnet 수정과 메인 손질을 거친 결과, 검사 통과), `or/in-core-handoff-or.json`, `or/changes-core-handoff-or.yaml`.
- 만들 것: `or/kp_core-handoff-or.py`(base를 읽어 `or/core-handoff-or.yaml`을 쓰고, in-json의 keyPhrases 1줄을 바꾸고, changes에 `kp_common.append_changes`로 이어 적음), `or/_verify_kp_core-handoff-or.py`, `or/_diff_kp_core-handoff-or.py`.
- 수정 단계에서 문장·order·nuance가 많이 바뀌었습니다(4.3·4.4 새 문장, swap ko 21개 등). 검토 A가 적은 옛 값이 아니라 **지금 base의 값**을 기준으로 바꾸세요.

## 지킬 것
- en을 바꾸는 keyPhrase는 정확히 1개입니다: 20.1 `Epi drip at ten, read that back to me.` → `Epi drip at ten micrograms a minute, read that back to me.` 유지 목록의 en은 건드리지 않습니다.
- 20.1은 v46 필드(tag·icon·why·decoy·distractorsKo·blank)를 새 문장에 맞춰 다시 씁니다. 이 문장은 위기 폐쇄 루프의 용량 복창이라 안전이 가장 중요합니다.
  - 오답·빈칸·decoy가 약 이름, 용량 숫자, **단위**, 속도를 바꾸거나 빠뜨리면 실패입니다. 되읽기를 다른 동작으로 바꾸는 것도 실패입니다. 안전하게 바꿀 세부가 없으면 오답 둘 다 참인 사실문으로 써도 됩니다(2026-11-24 결정의 예외).
  - decoy는 각 청크 자리에 넣어 읽어 ko에 맞는 다른 문장이 되거나 용량·단위가 빠지는 위험한 문장이 되면 안 됩니다. 지금 base의 decoy(`at the pump`)도 새 chunks에 넣어 읽고 판정하세요.
  - 빈칸 정답 칸은 base 자리 그대로 둡니다(본보기의 `blank_at`).
- chunks를 다시 자른 15문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지, 끼워 넣어 ko에 맞는 다른 문장이 되지 않는지 다시 봅니다. 맞지 않으면 decoy만 고칩니다. decoy는 장면과 동떨어진 말(billing·parking·visitor 같은 말)로 고치지 말고, 정답 청크 하나와 같은 자리·같은 모양의 틀린 구로 씁니다. 같은 낱말을 주제에서 여러 번 돌려 쓰지 마세요. 빈칸이 새 chunks와 어긋나지 않는지도 봅니다.
- 옛 20.1을 example로 쓰던 단어(w-epi 등)는 새 문장으로 옮깁니다. 상황 20의 nuance(slider·context·swap의 보기·example·fix·why)와 order 4줄을 전부 읽고, 옛 문장(`Epi drip at ten, read that back to me.`)이 남은 곳은 새 문장으로 맞춥니다. 상황 6의 nuance·order·why가 새 tagline("…so we're on the same page.")과 어긋나지 않는지도 봅니다.
- 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다(상황 persona는 정본 or.yaml의 persona, 읽기만).

## 검증 (BRIEF 순서)
1. `kp_core-handoff-or.py` 실행, `check()` 통과.
2. `_verify_kp_core-handoff-or.py or/core-handoff-or.yaml`: 위반 0·경고 0, 바꿔 끼운 keyPhrase 1/1. 패치 없이 돌리면 V4가 나는지도 확인.
3. `cd ROOT/wip/kp-2026-11-30b && python3 ../icu-or-rest/kpcheck.py core-handoff-or`: 63/63.
4. `_diff_kp_core-handoff-or.py`: KP en 변경 정확히 1, KP chunks 변경은 그 1과 재절단 15문장뿐. 그 밖에 바뀐 필드를 모두 출력.
5. 같은 스크립트를 두 번 돌려 결과가 같은지(재실행 가능) 확인. 원본 changes·in-json은 백업해 두고 마지막에 처음부터 다시 돌려 보세요.

## 돌려줄 말 (한국어, 구조화)
- 검증 1~5 결과 한 줄씩
- 새 20.1의 `en | ko | 오답1 | 오답2 | decoy | blank(정답과 선택지)`, tag·icon·why
- decoy를 고친 재절단 문장 목록(옛 값 → 새 값, 이유)
- nuance·order·why에서 고친 곳 목록과 이유
- changes 추가 건수
- 정본에서 부르는 쪽이 고칠 것: keyPhrases 1줄(옛 → 새), seed(상황 6 tagline)
