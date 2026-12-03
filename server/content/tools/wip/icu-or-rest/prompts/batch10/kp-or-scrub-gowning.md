당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 keyPhrase 교체 담당입니다. 오너가 결정한 keyPhrase 교체 7문장, keyPhrase chunks 다시 자르기 12문장, seed(persona·tagline·brief·goals) 변경에 맞춘 정리를 주제 하나(or-scrub-gowning)에 반영합니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools`
- 작업 폴더 = `ROOT/wip/kp-2026-12-03/` (주제 파일은 `or/` 아래)
- 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요. 본보기 스크립트의 TOOLS·sys.path에 들어 있는 묶음 9 worktree 경로(`2-9-or-batch9-10c051`)는 반드시 ROOT로 바꿉니다.
- 정본(`ROOT/../nurse/...`)은 읽기만 하세요. 정본의 keyPhrases·persona·tagline·brief·goals는 부르는 쪽(메인 세션)이 고칩니다. git 커밋도 하지 마세요.
- 같은 폴더에 or-sterile-field 파일이 이미 있습니다(끝난 작업). 파일 이름에 `or-scrub-gowning`을 넣고, 다른 주제 파일과 `kp_common.py`, `BRIEF.md`는 고치지 마세요.

## 먼저 읽을 것
1. `ROOT/wip/kp-2026-12-03/BRIEF.md`의 머리말, 「폴더」, 「or-scrub-gowning」, 「새 문장·다시 자른 문장의 v46 필드 기준」, 「검증과 그 뒤 순서」 절. 바꿀 7문장의 새 en·chunks·words·ko와 연쇄, 다시 자를 12문장의 chunks, 손대지 않을 목록, seed 목록이 모두 여기에 있습니다.
2. 근거와 seed 값: `ROOT/wip/icu-or-rest/or/fix-or-scrub-gowning-A.md` §9-1(seed 표와 새 값), §9-2(K1~K8), §9-3(chunks), §10.
3. 본보기: `ROOT/wip/kp-2026-12-01/or/`의 `kp_or-preop-meds.py`, `_verify_kp_or-preop-meds.py`, `_diff_kp_or-preop-meds.py`(keyPhrase en을 바꾼 주제), 같은 폴더의 `ROOT/wip/kp-2026-12-03/or/kp_or-sterile-field.py`(이번 묶음의 seed 맞춤 예), 도우미 `ROOT/wip/kp-2026-12-03/kp_common.py`.
4. 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절, `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락 2026-12-02까지).

## 입력과 출력
- 입력: `or/base-or-scrub-gowning.yaml`(Sonnet 수정 결과, 검사 통과), `or/in-or-scrub-gowning.json`, `or/changes-or-scrub-gowning.yaml`. 정본 값은 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-scrub-gowning`인 항목으로 확인합니다(읽기만).
- 수정 단계에서 문장·order·nuance·words가 이미 바뀌었습니다(예: 17.4는 이미 `Let's wash it with soap and water and page occupational health now.`). **검토 A가 적은 옛 값이 아니라 지금 base의 값**을 기준으로 바꾸세요.
- 만들 것
  - `or/kp_or-scrub-gowning.py`: base를 읽어 `or/or-scrub-gowning.yaml`을 쓰고, in-json의 keyPhrases 7줄과 seed(아래)를 바꾸고, changes에 `kp_common.append_changes`로 이어 적습니다.
  - `or/_verify_kp_or-scrub-gowning.py`: 정본 keyPhrases 7줄을 메모리에서 바꿔 끼워 verify_one_theme를 돌립니다.
  - `or/_diff_kp_or-scrub-gowning.py`: base와 결과를 비교합니다.
  - `or/seed-or-scrub-gowning.yaml`: 메인 세션이 정본에 적용할 seed 변경 목록입니다. 항목마다 `situation`(0부터), `field`(`tagline`·`brief`·`goals`·`persona.sub`·`persona.mood`·`persona.personality`·`persona.speakingStyle`), `old`(지금 정본 값 그대로), `new`를 적습니다. goals는 목록 전체를 old·new로 적습니다. 정본에서 읽은 old가 정확한지 스크립트로 대조하세요.

## 지킬 것
- en을 바꾸는 keyPhrase는 정확히 7개입니다(K1 17.1, K2 6.2, K3 13.2, K4 12.2, K5 17.3, K6 15.2, K7 19.3). BRIEF의 손대지 않을 목록과 그 밖의 keyPhrase en은 건드리지 않습니다. 지금 tagline과 같은 문자열인 X.0 문장도 학습자의 말이므로 그대로 둡니다.
- 새 7문장은 v46 필드(tag·icon·why·decoy·distractorsKo·blank)를 모두 새 문장에 맞춰 다시 씁니다. 수정 단계는 이 7문장에 B 사본 값을 그대로 넣었습니다. 특히 17.1 why에 짜내기 설명이 남아 있으니 새로 씁니다. 빈칸 정답 칸은 base 자리 그대로 둡니다(본보기의 `blank_at`). 주제의 빈칸 정답 칸 분포(26·27·26·26)와 swap·context 정답 칸 분포를 지킵니다.
- chunks를 다시 자른 12문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지, 끼워 넣어 ko에 맞는 다른 문장이 되지 않는지 다시 봅니다. 맞지 않으면 decoy만 고칩니다. decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 마세요. 그 문장의 blank가 새 chunks와 어긋나지 않는지도 봅니다.
- 단어: 옛 문장을 example로 쓰던 단어는 새 문장이나 같은 상황의 다른 문장으로 옮기고(BRIEF의 연쇄 목록: w-reglove → 6.3, w-may·w-sit, w-page·w-occupational·w-health, w-wound, w-blade 등), 어느 문장에도 남지 않으면 은행에서 지웁니다(changes에 word-remove). w-bleed는 K1 뒤 어느 문장에도 남지 않을 것으로 보이니 확인하고 지우세요. w-under·w-closed·w-cover·w-pull·w-lab도 남는 문장이 있는지 직접 셉니다(검토 A는 남는다고 적었지만 수정 단계 뒤 다시 셉니다). 새 words에 넣을 id(w-someone·w-wash·w-soap·w-water·w-cut 등)가 은행에 없으면 빼고, V2·V3(상황마다 서로 다른 단어 8개)을 확인합니다.
- 상황 17은 새 17.1(비누와 물로 씻기)과 17.3(산업보건팀 호출), 기존 17.4(두 가지를 함께)가 내용이 겹칩니다. 17.4의 en은 그대로 두되, 17.1·17.3·17.4의 blank 정답·decoy·오답이 같은 연습으로 되풀이되지 않는지 보고, 겹치면 17.1·17.3 쪽 값을 바꿉니다.
- order 연쇄: 6 줄 2(K2), 13 줄 3(K3), 15 줄 2·3과 why(K6), 17 줄 1(K1)·줄 3과 why(K5), 19 줄 3과 why(K7). 값은 BRIEF에 있습니다. 12 줄·why는 새 12.2와 어긋나지 않는지 봅니다.

## seed (in-json만 고치고, 정본은 메인 세션이 고침)
- in-json의 keyPhrases 7줄과 함께 seed를 §9-1 값으로 바꿉니다. 대상은 (가) 1·2·3·5·12, (나) 0·4·6·7·11·15·16·17·19·20, 9 brief·goals, 17 goals 2(K5), 14 tagline(새 14.0과 같은 문자열)입니다. 6·15는 X.0이 수정 단계에서 바뀌었지만 tagline은 (나)의 새 값을 씁니다.
- **상황 제목(title)은 하나도 바꾸지 마세요.** 상황 5 제목은 중재자에게 물어 둔 상태라, 바꾸게 되면 메인 세션이 따로 합니다.
- §9-1이 sub만 적고 personality·speakingStyle·mood를 적지 않은 상황이 있습니다(예: 1의 personality 「동작을 미리 안내」, 3의 speakingStyle, 5의 personality, 12의 personality 「안전 규정을 설명」). 지금 값이 옛 역할(학습자 쪽)을 묘사하면 새 역할에 맞는 짧은 값을 제안해 seed 파일에 넣고, 돌려줄 말에 「§9-1에 없던 제안 값」으로 따로 적으세요. name·ageRange·gender는 그대로 둡니다.
- **seed가 바뀌는 15상황(0·1·2·3·4·5·6·7·11·12·15·16·17·19·20)과 9·14의 nuance(context 장면의 who·en·why, swap who·note, slider cue·why), order 4줄과 why, 문장 why·오답을 모두 읽으세요.** 새 역할과 거꾸로 말하는 곳(예: 상황 5에서 학습자가 이제 장갑을 받는 쪽인데 why가 「끼워 주는 사람으로서」라고 함, 상황 2·3에서 학습자가 이제 안내하는 쪽인데 why가 「안내를 받으며」라고 함)이나, 바뀐 상대를 그 사람 앞에서 3인칭으로 부르는 곳을 lesson 파일에서 고칩니다. check()는 옛 문자열만 잡으므로 직접 읽어야 합니다. 상황 10·11의 sterile-field 예처럼 장면마다 화자가 섞인 context는 새 역할과 모순되지 않으면 둡니다.
- 바뀐 상대(새 persona)
  - 1 → 가운을 입는 스크럽테크(학습자는 순회간호사로 돕는 쪽)
  - 2·3 → 신규 스크럽테크(학습자가 안내)
  - 5 → 이미 가운·장갑을 낀 스크럽테크(학습자가 장갑을 받는 쪽)
  - 12 → 손에 상처가 있는 스크럽테크(학습자는 규정과 담당자 판단으로 연결하는 쪽)
  - 6·15·16·17·19 → 순회간호사, 7 → 서두르는 동료
  - 0·4·11·20은 persona 그대로, tagline만 상대의 말로 바뀜

## 지킬 것 — 오답과 안전
- BRIEF의 "v46 필드 기준"을 지킵니다. 오답 어미는 정답과 같은 해요체 계열로 쓰고, 오답에만 나오는 어미·표지(`~답니다`·`~려고`·`~한 뒤`·`먼저`)를 만들지 않습니다. 오답에만 나오는 어간은 5회 이하, W18·W19에 걸리지 않게 합니다.
- 확인·위기 문장의 오답은 「안전 우선, 하나는 같은 모양」을 따릅니다.
- 이 주제의 안전 기준: 노출 처치(16·17)에서 씻기를 늦추거나 다른 처치로 바꾸는 오답(「세척할 물을 찾고」 같은 앞 단계 포함), 짜내기를 정답처럼 읽히게 하는 오답, 장갑 손상·소매 오염을 넘기거나 바꾸기를 미루는 오답, 멸균 아닌 사람이 장갑을 끼워 주는 오답, 물러서기·금지를 빼는 오답, 보고·호출 대상을 바꾸는 오답, 간호사가 노출원 검사를 정하거나 결과를 꺼내는 오답, 장갑 크기·두께·길이만 바꾸는 오답은 쓰지 않습니다.
- 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다(새 persona 기준). 역할어를 넣지 않는 것이 가장 안전합니다.

## 검증 (BRIEF 순서)
1. `kp_or-scrub-gowning.py` 실행, `check()` 통과(W18·오답 전용 어간 5회 상한·빈칸 정답 칸 분포도 assert로 넣으세요).
2. `_verify_kp_or-scrub-gowning.py or/or-scrub-gowning.yaml`: 위반 0·경고 0, 바꿔 끼운 keyPhrase 7/7.
3. `cd ROOT/wip/kp-2026-12-03 && python3 ../icu-or-rest/kpcheck.py or-scrub-gowning`: 고친 in-json 기준 63/63.
4. `_diff_kp_or-scrub-gowning.py`: KP en 변경 정확히 7, KP chunks 변경은 그 7과 재절단 12문장뿐. 그 밖에 바뀐 필드를 모두 출력합니다.
5. 같은 스크립트를 두 번 돌려 결과 yaml·in-json·changes·seed 파일이 같은지(재실행 가능) 확인합니다.
6. seed 파일의 old가 정본 값과 모두 같은지 확인합니다.

## 돌려줄 말 (한국어, 구조화)
- 검증 1~6 결과 한 줄씩
- 새 7문장의 `en | ko | 오답1 | 오답2 | decoy | blank(정답과 선택지) | tag·icon`
- decoy·blank를 고친 재절단 문장 목록과 새 값(그대로 둔 문장은 맞는 새 조각과 틀린 조립문을 한 줄씩)
- seed가 바뀌는 상황에서 nuance·order·why·오답을 고친 곳 목록과 이유(고칠 곳이 없던 상황도 한 줄씩)
- 지운 단어, 옮긴 예문, changes 추가 건수
- seed 파일 요약(상황별로 바뀌는 필드), 「§9-1에 없던 제안 값」 목록과 이유
- 정본에서 부르는 쪽이 고칠 것: keyPhrases 7줄(옛 → 새)
