당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 keyPhrase 교체 담당입니다. 오너가 결정한 keyPhrase 교체와 keyPhrase chunks 다시 자르기를 주제 하나(or-preop-special-age)에 반영합니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools`
- 작업 폴더 = `ROOT/wip/kp-2026-12-01/` (주제 파일은 `or/` 아래)
- 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요. 본보기 스크립트의 TOOLS·sys.path에 들어 있는 묶음 8 worktree 경로(`charming-maxwell-cf577d`)는 반드시 ROOT로 바꿉니다.
- 정본(`ROOT/../nurse/...`)은 읽기만 하세요. 정본 keyPhrases는 부르는 쪽(메인 세션)이 고칩니다. git 커밋도 하지 마세요.
- 같은 폴더에서 다른 에이전트가 or-preop-meds를 다룹니다. 파일 이름에 `or-preop-special-age`를 넣고 다른 주제 파일은 건드리지 마세요.

## 먼저 읽을 것
1. `ROOT/wip/kp-2026-12-01/BRIEF.md` 전부. 결정 내용(바꿀 문장의 새 en·chunks·words·ko, 다시 자를 문장의 chunks, 유지 목록, v46 필드 기준, 검증 순서)이 모두 여기에 있습니다.
2. 근거: `ROOT/wip/icu-or-rest/or/fix-or-preop-special-age-A.md` §9(연쇄 영향).
3. 본보기: `ROOT/wip/kp-2026-11-30b/or/`의 `kp_or-preop-anxiety.py`, `_verify_kp_or-preop-anxiety.py`, `_diff_kp_or-preop-anxiety.py`, 도우미 `ROOT/wip/kp-2026-12-01/kp_common.py`.
4. 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절, `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락 2026-11-24까지).

## 입력과 출력
- 입력: `or/base-or-preop-special-age.yaml`(Sonnet 수정과 메인 손질을 거친 결과, 검사 통과), `or/in-or-preop-special-age.json`, `or/changes-or-preop-special-age.yaml`.
- 만들 것: `or/kp_or-preop-special-age.py`(base를 읽어 `or/or-preop-special-age.yaml`을 쓰고, in-json의 keyPhrases 2줄을 바꾸고, changes에 `kp_common.append_changes`로 이어 적음), `or/_verify_kp_or-preop-special-age.py`(정본 keyPhrases를 메모리에서 바꿔 끼워 verify_one_theme를 돌림), `or/_diff_kp_or-preop-special-age.py`(base와 결과를 비교).
- 수정 단계에서 이미 문장·order·nuance·words가 바뀌었습니다. 검토 A가 적은 옛 값이 아니라 **지금 base의 값**을 기준으로 바꾸세요.

## 지킬 것
- en을 바꾸는 keyPhrase는 정확히 2개입니다(16.0, 17.2). 유지 목록의 en은 건드리지 않습니다.
- 새 문장은 v46 필드(tag·icon·why·decoy·distractorsKo·blank)를 모두 새 문장에 맞춰 다시 쓰고, BRIEF의 "v46 필드 기준"을 지킵니다. 빈칸 정답 칸은 base 자리 그대로 둡니다(본보기의 `blank_at`).
- chunks를 다시 자른 19문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지, 끼워 넣어 ko에 맞는 다른 문장이 되지 않는지 다시 봅니다. 맞지 않으면 decoy만 고칩니다. decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 마세요. 그 문장의 blank가 새 chunks와 어긋나지 않는지도 봅니다.
- 옛 문장을 example로 쓰던 단어는 새 문장으로 옮기거나, 고아가 되면 은행에서 지웁니다(changes에 word-remove). 상황마다 서로 다른 단어 8개(V3)를 확인합니다.
- 바뀌는 상황(16·17)의 nuance(slider·context·swap의 보기·example·why·cue)와 order 4줄을 전부 읽고, 옛 문장이나 옛 뜻이 남지 않게 맞춥니다.
- 상황 16·17의 대화 상대는 마취과 의사입니다. 새 16.0은 간호사가 기도 처치를 돕겠다는 말이지, 스스로 적용하는 말이 아닙니다. nuance·order·why에 '간호사가 양압 환기를 적용한다'는 뜻이 남지 않게 하세요. 16.1 `Succinylcholine is drawn up and ready.`는 en을 유지합니다(chunks만 다시 자름).
- w-apply가 14.2에만 남으면 ko를 `적용되다`로 되돌립니다(검토 A W18).
- 대화 상대를 3인칭으로 부르지 않고, 간호사가 의사·마취과 몫을 하거나 결과를 보장하는 정답·오답을 새로 만들지 않습니다.

## 검증 (BRIEF 순서)
1. `kp_or-preop-special-age.py` 실행, `check()` 통과.
2. `_verify_kp_or-preop-special-age.py or/or-preop-special-age.yaml`: 위반 0·경고 0, 바꿔 끼운 keyPhrase 2/2.
3. `cd ROOT/wip/kp-2026-12-01 && python3 ../icu-or-rest/kpcheck.py or-preop-special-age`: 63/63.
4. `_diff_kp_or-preop-special-age.py`: KP en 변경 정확히 2, KP chunks 변경은 그 2과 재절단 19문장뿐. 그 밖에 바뀐 필드를 모두 출력.
5. 같은 스크립트를 두 번 돌려 결과가 같은지(재실행 가능) 확인.

## 돌려줄 말 (한국어, 구조화)
- 검증 1~5 결과 한 줄씩
- 새 2문장의 `en | ko | 오답1 | 오답2 | decoy | blank(정답과 선택지)`
- decoy를 고친 재절단 문장 목록과 새 decoy
- nuance·order·why에서 고친 곳 목록과 이유
- 지운 단어, changes 추가 건수
- 정본에서 부르는 쪽이 고칠 것: keyPhrases 2줄(옛 → 새)
