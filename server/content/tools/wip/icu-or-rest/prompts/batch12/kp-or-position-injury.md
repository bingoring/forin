당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 keyPhrase 교체 담당입니다. 주제 하나(or-position-injury)에 오너가 결정한 세 가지를 반영합니다. 첫째는 keyPhrase 4문장 교체, 둘째는 keyPhrase chunks 12문장 다시 자르기, 셋째는 seed(persona·tagline·brief·goals) 변경에 맞춘 정리입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools`
- 작업 폴더 = `ROOT/wip/kp-2026-12-07/` (주제 파일은 `or/` 아래)
- 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요. 본보기 스크립트의 TOOLS·sys.path에 들어 있는 묶음 11 worktree 경로(`2-9-or-batch11-506e72`)는 반드시 ROOT로 바꿉니다.
- 정본(`ROOT/../nurse/...`)은 읽기만 하세요. 정본의 keyPhrases·persona·tagline·brief·goals는 부르는 쪽(메인 세션)이 고칩니다. git 커밋도 하지 마세요.
- 같은 폴더에서 or-positioning 담당이 동시에 일합니다. 새 파일 이름에는 반드시 `or-position-injury`를 넣으세요. 이름이 비슷한 `or-positioning` 파일은 다른 주제입니다. 다른 주제 파일과 `kp_common.py`, `_apply_canon.py`, `BRIEF.md`는 고치지 마세요.

## 먼저 읽을 것
1. `ROOT/wip/kp-2026-12-07/BRIEF.md`의 머리말, 「폴더」, 「or-position-injury」, 「새 문장·다시 자른 문장의 v46 필드 기준」, 「검증과 그 뒤 순서」 절. 바꿀 4문장의 새 en·chunks·words·ko와 연쇄, 다시 자를 12문장의 chunks, 손대지 않을 목록, seed 목록이 모두 여기에 있습니다.
2. 근거와 seed 값: `ROOT/wip/icu-or-rest/or/fix-or-position-injury-A.md` §9-1(seed 판정 표와 상황별 제안 값 표), §9-2(K1~K4), §9-3(chunks), §10. 오너는 결정 1~3에서 권고안을 모두 받았습니다(`ROOT/wip/icu-or-rest/prompts/batch12/owner-decisions.md`).
3. 수정 단계에서 넘긴 것: `ROOT/wip/icu-or-rest/or/fix-or-position-injury-A.md` §3의 W7(w-improve)·W15(w-forearm·w-supinate 예문), §4의 N2·N3, §5-2의 KO3. N2·N3·KO3은 K2·K3·K4를 **유지할 때만** 하는 일이라, 오너가 교체를 골랐으니 하지 않습니다. 대신 새 문장에 맞춰 같은 자리를 다시 봅니다.
4. 본보기: `ROOT/wip/kp-2026-12-04/or/`의 `kp_or-surgical-fire.py`(persona.sub를 여러 상황에서 바꾼 주제), `kp_or-latex-allergy.py`·`_verify_kp_or-latex-allergy.py`·`_diff_kp_or-latex-allergy.py`(keyPhrase en과 seed를 함께 바꾼 주제), `seed-or-latex-allergy.yaml`(seed 파일 꼴). 도우미는 `ROOT/wip/kp-2026-12-07/kp_common.py`를 씁니다(MARK가 이번 묶음 값).
5. 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절, `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락까지).

## 입력과 출력
- 입력: `or/base-or-position-injury.yaml`(Sonnet 수정 결과, 검사 통과), `or/in-or-position-injury.json`, `or/changes-or-position-injury.yaml`. 정본 값은 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-position-injury`인 항목으로 확인합니다(읽기만). 정본 persona는 한 줄 인라인 꼴(`  persona: { name: …, sub: 순회간호사, … }`)입니다.
- in-json에는 persona가 없습니다(title·tagline·room·brief·role·skills·keyPhrases·goals). in-json에서는 keyPhrases·tagline·brief·goals를 고치고, persona 변경은 seed 파일에만 적습니다. `role`은 바꾸지 않습니다.
- 수정 단계에서 문장·order·nuance·words가 이미 바뀌었습니다(예: 0.3 `I'll keep both palms turned up on the arm boards.`, 7.4, 13.0·14.0의 ko, order 3 줄 1, w-eight·w-tuck 삭제). **검토 A가 적은 옛 값이 아니라 지금 base의 값**을 기준으로 바꾸세요.
- 만들 것
  - `or/kp_or-position-injury.py`: base를 읽어 `or/or-position-injury.yaml`을 씁니다. in-json의 keyPhrases 4줄과 seed(아래)를 바꾸고, changes에는 `kp_common.append_changes`로 이어 적습니다.
  - `or/_verify_kp_or-position-injury.py`: 정본 keyPhrases 4줄을 메모리에서 바꿔 끼워 verify_one_theme를 돌립니다.
  - `or/_diff_kp_or-position-injury.py`: base와 결과를 비교합니다.
  - `or/seed-or-position-injury.yaml`: 메인 세션이 정본에 적용할 seed 변경 목록입니다. 항목마다 `situation`(0부터), `field`(`tagline`·`brief`·`goals`·`persona.sub`·`persona.personality`·`persona.speakingStyle`), `old`(지금 정본 값 그대로), `new`를 적습니다. goals는 목록 전체를 old·new로 적고, 개수를 바꾸지 않습니다. 정본에서 읽은 old가 정확한지 스크립트로 대조하세요. 메인 세션의 `_apply_canon.py seed`가 이 꼴만 읽습니다.

## 지킬 것
- en을 바꾸는 keyPhrase는 정확히 4개입니다(K1 0.0, K2 15.1, K3 18.2, K4 19.1). BRIEF의 손대지 않을 목록과 그 밖의 keyPhrase en은 건드리지 않습니다.
- 새 4문장은 v46 필드(tag·icon·why·decoy·distractorsKo·blank)를 모두 새 문장에 맞춰 다시 씁니다. 수정 단계는 keyPhrase 문장의 en을 건드리지 않았으니 지금 값은 옛 문장 기준입니다. 빈칸 정답 칸은 base 자리 그대로 둡니다(본보기의 `blank_at`). 주제의 빈칸 정답 칸 분포(26·26·26·27)와 swap·context·slider 정답 칸 분포(7·7·7)를 base보다 몰리게 하지 마세요.
- 새 문장마다 주의할 점
  - K1 0.0(팔 받침대 위 뒤침): 오답이 방향을 뒤집거나(엎침, 손바닥 아래), 보호 신경을 바꾸거나(요골·정중신경), 받침대 장면을 몸에 붙인 팔 장면으로 바꾸면 안 됩니다. 수정 단계의 0.3 `I'll keep both palms turned up on the arm boards.`와 정답이 둘로 읽히지 않게 합니다.
  - K2 15.1(환자에게 「아직 원인을 말할 수 없다」): 지금 15.1 오답1은 새 정답과 뜻이 겹치니 반드시 다시 씁니다. 오답이 원인이나 호전을 단정하면(「체위 때문이에요」 「곧 나아져요」) swap 15가 오답으로 가르치는 잘못된 안심과 같아지므로 쓰지 않습니다. 15.2 `I'll document this and have the team evaluate it.`로 이어지는지 봅니다.
  - K3 18.2(팀에 알리고 CK 검사를 보낼지 묻기): 오답 하나는 같은 모양(묻는 꼴)을 목표로 합니다. 오답이 간호사가 검사를 혼자 정하는 말이 되거나, 보고를 늦추거나, 보고 대상을 바꾸는 말이 되면 안 됩니다. 18.0·18.1과 order 18 줄 3 `We'll follow his orders for labs and fluids.`가 새 18.2와 맞는지 봅니다.
  - K4 19.1(긴 수술 뒤 압력점 전부 확인): 오답이 확인 범위를 좁히거나(일부 압력점), 확인 시점을 미루면 안 됩니다. `eight`나 새 수치를 넣지 않습니다.
- chunks를 다시 자른 12문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지, 끼워 넣어 ko에 맞는 다른 문장이 되지 않는지 다시 봅니다. 맞지 않으면 decoy만 고칩니다. decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 마세요. 그 문장의 blank가 새 chunks와 어긋나지 않는지도 봅니다. 먼저 지금 base의 en과 BRIEF의 새 chunks를 이은 값(join_chunks)이 같은지 스크립트로 확인합니다.
- 단어
  - K1: w-protect·w-ulnar·w-nerve의 example이 0.0이면 exKo를 새 ko로 맞춥니다. W15: w-forearm·w-supinate의 example과 exKo를 새 0.0과 그 ko로 옮깁니다. 새 words의 `w-board`가 은행에 없으면 빼고 V2·V3을 확인합니다.
  - K2: w-numbness exKo를 맞춥니다. W7: **w-improve를 은행에서 지우고(changes에 word-remove) swap 15의 `words`에서도 뺍니다.** 지우기 전에 w-improve가 어느 문장(문장 en·order·nuance)에도 남지 않는지 셉니다.
  - K3: w-send·w-ck·w-notify·w-team 가운데 example이 18.2인 단어는 exKo를 맞춥니다.
  - K4: w-check·w-pressure·w-point의 example이 19.1이면 exKo를 맞춥니다.
  - 은행에 없는 id는 words에서 빼고, 상황마다 서로 다른 단어 8개(V3)와 뉘앙스 word가 문장에 있는지(V15)를 확인합니다.
- nuance·order 연쇄: 지금 base의 swap 15·slider 15·context 15와 order 15가 새 15.1(원인을 단정하지 않음)과 어긋나지 않는지 봅니다. order 18 줄들과 why가 「소견 보고 → 팀에 알리고 검사 여부 묻기 → 지시 따르기」 흐름과 맞는지, order 19 줄들이 새 19.1과 맞는지 확인합니다.

## seed (in-json만 고치고, 정본은 메인 세션이 고침)
- in-json의 keyPhrases 4줄과 함께 seed를 §9-1 제안 값 표대로 바꿉니다. **선택 A: 상대를 같은 직군의 신규 간호사로 좁힙니다.** name·ageRange·gender·mood는 그대로 둡니다.
  - 0~14: persona.sub `순회간호사` → `신규 순회간호사`, personality `성실하지만 경험이 적음`, speakingStyle은 표의 상황별 값, tagline은 표의 값.
  - 17~20: persona.sub `회복실간호사` → `신규 회복실간호사`(정본에 없던 새 값). personality·speakingStyle·tagline은 표의 상황별 값으로 바꿉니다. 17·18은 `경험이 적어 확신이 없음`, 19는 `성실하지만 경험이 적음`, 20은 `정직하지만 절차에 익숙하지 않음`입니다.
  - 0: tagline `I'm putting the arms out on the boards now — anything I should watch for?`(팔 받침대 장면).
  - 3(약): brief `각막 손상을 막도록 눈 보호 상태를 확인하세요.`, goals `['각막 보호 조치를 확인한다', '안구 압박을 예방한다']`.
  - 18: goals 둘째 줄 `검사와 보고를 신속히 진행한다` → `소견을 신속히 보고하고 검사 여부를 확인한다`(K3 연쇄, 나머지 goals는 그대로).
  - 19: tagline은 K4를 받는 쪽 값 `He just came out of that long case — where do we start?`.
  - 그대로 두는 상황: 15(환자), 16(환자, tagline도 그대로).
  - 14는 집도의로 바꾸지 않습니다. 14.1 `I'll clear it with the surgeon first.`가 집도의를 3인칭으로 부르기 때문입니다.
- **상황 제목(title)은 하나도 바꾸지 마세요.**
- 표가 적지 않은 persona 필드가 옛 역할(학습자 쪽)을 묘사하면, 새 역할에 맞는 짧은 값을 제안해 seed 파일에 넣으세요. 그리고 돌려줄 말에 「§9-1에 없던 제안 값」으로 따로 적으세요.
- **seed가 바뀌는 19상황(0~14·17~20)의 nuance(context 장면의 who·en·why, swap who·note, slider cue·why), order 4줄과 why, 문장 why·오답을 모두 읽으세요.** 새 상대와 거꾸로 말하는 곳을 lesson 파일에서 고칩니다. 대상은 말로 하는 부분(문장 en·ko, 오답, order 줄, nuance 보기·정답)입니다. why·note는 학습자에게 주는 설명이라 3인칭이 괜찮지만, 역할을 거꾸로 적은 why는 고칩니다. check()는 옛 문자열만 잡으므로 직접 읽어야 합니다. 장면마다 화자가 섞인 context는 새 역할과 모순되지 않으면 둡니다.
- 바뀐 상대(새 persona)
  - 0~14 → 경험이 적어 묻는 신규 순회간호사입니다. 학습자는 볼 것을 짚어 주고, 지시하고, 확인해 주는 쪽입니다. 상대를 경험 많은 동료로 전제하는 말(「말씀하신 대로」 「선배가 확인한 대로」 같은)이나, 새 tagline의 질문에 학습자의 첫 keyPhrase와 order 첫 줄이 응답으로 이어지지 않는 곳을 찾습니다.
  - 17·18 → 확신 없이 봐 달라고 하는 신규 회복실간호사입니다. 학습자는 징후를 확인하고 보고·호출하는 쪽입니다. 상대가 진단명(구획증후군, 횡문근융해)을 먼저 말하지 않으니, 학습자 쪽 문장이 「말씀하신 구획증후군」처럼 상대가 진단을 말했다고 전제하면 고칩니다.
  - 19·20 → 순서와 할 일을 묻는 신규 회복실간호사입니다. 학습자는 재평가·기록·보고를 이끄는 쪽입니다.
  - 15·16은 환자 그대로입니다.
- 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다(새 persona 기준). 역할어를 넣지 않는 것이 가장 안전합니다.

## 지킬 것 — 오답과 안전
- BRIEF의 "v46 필드 기준"을 지킵니다. 오답 어미는 정답과 같은 해요체 계열로 쓰고, 오답에만 나오는 어미·표지(합쇼체, `~답니다`·`~랍니다`)를 만들지 않습니다. 이 주제는 「~려고」 「~기 전에」 같은 단계 표지가 이미 오답에만 약 40칸 있으니 **새 오답에서 더 늘리지 마세요.** 「~는지 물어볼게요」로 확인을 남에게 넘기는 꼴(확인 주체 바꾸기)도 쓰지 않습니다. 단, K3 18.2 정답 자체가 「물어볼게요」이므로, 18.2의 같은 모양 오답은 묻는 대상이나 내용을 틀리게 해서 만들고(검사를 미루자고 묻기 등) 보고 자체를 남에게 넘기는 말로 만들지 않습니다. 오답에만 나오는 어간은 5회 이하, W18·W19에 걸리지 않게 합니다.
- 확인·위기 문장의 오답은 「안전 우선, 하나는 같은 모양」을 따릅니다. 검토 B가 오답 둘 다 사실문으로 남긴 문장(2.1·12.0·17.2·17.4·18.1·18.4·20.1·20.2·20.4 등)은 그대로 둡니다. 18.2는 새 문장이니 다시 씁니다.
- 이 주제의 안전 기준: 확인 대상(신경 부위·압력점·눈·귀·코·맥박·피부 온도)·호출 대상·시점을 바꾸는 오답, 방향을 뒤집는 오답(외전 90도 미만 ↔ 넘게, 뒤침 ↔ 엎침, 발꿈치 띄우기 ↔ 받치기), 재평가·눈 확인을 빼거나 미루는 오답, 환자(15·16)에게 하는 잘못된 안심·원인 단정, 16~18의 보고·호출을 늦추는 오답, 간호사가 검사를 혼자 보내는 오답, 기록(19·20)에서 객관적 소견을 추측으로 바꾸거나 사건 보고를 빼는 오답은 쓰지 않습니다.

## 검증 (BRIEF 순서)
1. `kp_or-position-injury.py`를 실행해 `check()`가 통과해야 합니다. W18, 오답 전용 어간 5회 상한, 빈칸 정답 칸 분포도 assert로 넣으세요.
2. `_verify_kp_or-position-injury.py or/or-position-injury.yaml`: 위반 0·경고 0이고, 바꿔 끼운 keyPhrase가 4/4여야 합니다.
3. `cd ROOT/wip/kp-2026-12-07 && python3 ../icu-or-rest/kpcheck.py or-position-injury`: 고친 in-json 기준 63/63이어야 합니다(kpcheck가 in-json을 어디서 읽는지 먼저 확인하고, 이 폴더의 in-json을 읽게 합니다).
4. `_diff_kp_or-position-injury.py`: KP en 변경이 정확히 4이고, KP chunks 변경은 그 4와 재절단 12문장뿐이어야 합니다. 그 밖에 바뀐 필드도 모두 출력합니다.
5. 같은 스크립트를 두 번 돌려 결과 yaml·in-json·changes·seed 파일이 같은지(재실행 가능) 확인합니다.
6. seed 파일의 old가 정본 값과 모두 같은지 확인합니다.

## 돌려줄 말 (한국어, 구조화)
- 검증 1~6 결과 한 줄씩
- 새 4문장의 `en | ko | 오답1 | 오답2 | decoy | blank(정답과 선택지) | tag·icon`
- decoy·blank를 고친 재절단 문장 목록과 새 값(그대로 둔 문장은 맞는 새 조각과 틀린 조립문을 한 줄씩)
- seed가 바뀌는 상황에서 nuance·order·why·오답을 고친 곳 목록과 이유(고칠 곳이 없던 상황도 한 줄씩)
- 지운 단어, 옮긴 예문, changes 추가 건수
- seed 파일 요약(상황별로 바뀌는 필드), 「§9-1에 없던 제안 값」 목록과 이유
- 정본에서 부르는 쪽이 고칠 것: keyPhrases 4줄(옛 → 새)
