당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 keyPhrase 교체 담당입니다. 주제 하나(or-positioning)에 오너가 결정한 세 가지를 반영합니다. 첫째는 keyPhrase 6문장 교체, 둘째는 keyPhrase chunks 14문장 다시 자르기, 셋째는 seed(tagline 21개·말투·brief·goals) 변경에 맞춘 정리입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools`
- 작업 폴더 = `ROOT/wip/kp-2026-12-07/` (주제 파일은 `or/` 아래)
- 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요. 본보기 스크립트의 TOOLS·sys.path에 들어 있는 묶음 11 worktree 경로(`2-9-or-batch11-506e72`)는 반드시 ROOT로 바꿉니다.
- 정본(`ROOT/../nurse/...`)은 읽기만 하세요. 정본의 keyPhrases·persona·tagline·brief·goals는 부르는 쪽(메인 세션)이 고칩니다. git 커밋도 하지 마세요.
- 같은 폴더에서 or-position-injury 담당이 동시에 일합니다. 새 파일 이름에는 반드시 `or-positioning`을 넣으세요. 이름이 비슷한 `or-position-injury` 파일은 다른 주제입니다. 다른 주제 파일과 `kp_common.py`, `_apply_canon.py`, `BRIEF.md`는 고치지 마세요.

## 먼저 읽을 것
1. `ROOT/wip/kp-2026-12-07/BRIEF.md`의 머리말, 「폴더」, 「or-positioning」, 「새 문장·다시 자른 문장의 v46 필드 기준」, 「검증과 그 뒤 순서」 절. 바꿀 6문장의 새 en·chunks·words·ko와 연쇄, 다시 자를 14문장의 chunks, 손대지 않을 목록, seed 목록이 모두 여기에 있습니다.
2. 근거와 seed 값: `ROOT/wip/icu-or-rest/or/fix-or-positioning-A.md` §9-1(seed 판정 표와 상황별 제안 값 표), §9-2(K1~K6), §9-3(chunks), §10. 오너는 결정 4~6에서 권고안을 모두 받았습니다(`ROOT/wip/icu-or-rest/prompts/batch12/owner-decisions.md`).
3. 수정 단계에서 넘긴 것: `ROOT/wip/icu-or-rest/or/fix-or-positioning-A.md` §3의 W9·W19(w-brace·w-anesthesia), §4·§5의 K 연쇄 항목. 수정 단계가 무엇을 이미 했는지는 `ROOT/wip/icu-or-rest/or/_fixcheck_or-positioning.txt`와 `changes-or-positioning.yaml`에서 확인합니다.
4. 본보기: `ROOT/wip/kp-2026-12-04/or/`의 `kp_or-latex-allergy.py`·`_verify_kp_or-latex-allergy.py`·`_diff_kp_or-latex-allergy.py`(keyPhrase en과 seed를 함께 바꾼 주제), `kp_or-surgical-fire.py`(tagline을 거의 모든 상황에서 바꾼 주제), `seed-or-latex-allergy.yaml`(seed 파일 꼴). 도우미는 `ROOT/wip/kp-2026-12-07/kp_common.py`를 씁니다(MARK가 이번 묶음 값).
5. 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절, `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락까지).

## 입력과 출력
- 입력: `or/base-or-positioning.yaml`(Sonnet 수정 결과, 검사 통과), `or/in-or-positioning.json`, `or/changes-or-positioning.yaml`. 정본 값은 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-positioning`인 항목으로 확인합니다(읽기만). 정본 persona는 한 줄 인라인 꼴(`  persona: { name: …, sub: 순회간호사, … }`)입니다.
- in-json에는 persona가 없습니다(title·tagline·room·brief·role·skills·keyPhrases·goals). in-json에서는 keyPhrases·tagline·brief·goals를 고치고, persona 변경은 seed 파일에만 적습니다. `role`은 바꾸지 않습니다.
- 수정 단계에서 문장·order·nuance·words가 이미 바뀌었습니다(예: 9.4 `Let's make sure his arms are secured at his sides before we tilt.`, 15.4 `Let's tell the surgeon…`, 16.5 `Once you give the okay, we'll lower his legs together.`, 17.5 `…on your call.`, 20.3·20.5 `on the count`, slider 9·context 9·swap 9에서 어깨 지지대를 뺌). 메인 세션이 9.4·15.4의 오답 하나씩과 5.2·7.5·9.0·12.4의 오답을 고쳤습니다. **검토 A가 적은 옛 값이 아니라 지금 base의 값**을 기준으로 바꾸세요.
- 만들 것
  - `or/kp_or-positioning.py`: base를 읽어 `or/or-positioning.yaml`을 씁니다. in-json의 keyPhrases 6줄과 seed(아래)를 바꾸고, changes에는 `kp_common.append_changes`로 이어 적습니다.
  - `or/_verify_kp_or-positioning.py`: 정본 keyPhrases 6줄을 메모리에서 바꿔 끼워 verify_one_theme를 돌립니다.
  - `or/_diff_kp_or-positioning.py`: base와 결과를 비교합니다.
  - `or/seed-or-positioning.yaml`: 메인 세션이 정본에 적용할 seed 변경 목록입니다. 항목마다 `situation`(0부터), `field`(`tagline`·`brief`·`goals`·`persona.personality`·`persona.speakingStyle`), `old`(지금 정본 값 그대로), `new`를 적습니다. goals는 목록 전체를 old·new로 적고, 개수를 바꾸지 않습니다. 정본에서 읽은 old가 정확한지 스크립트로 대조하세요. 메인 세션의 `_apply_canon.py seed`가 이 꼴만 읽습니다.

## 지킬 것
- en을 바꾸는 keyPhrase는 정확히 6개입니다(K1 2.1, K2 9.2, K3 15.2, K4 16.2, K5 17.2, K6 20.2). 4.0·8.0·11.0·15.1은 유지이고, BRIEF의 손대지 않을 목록과 그 밖의 keyPhrase en은 건드리지 않습니다.
- 새 6문장은 v46 필드(tag·icon·why·decoy·distractorsKo·blank)를 모두 새 문장에 맞춰 다시 씁니다. 수정 단계는 keyPhrase 문장의 en을 건드리지 않았으니 지금 값은 옛 문장 기준입니다. 빈칸 정답 칸은 base 자리 그대로 둡니다(본보기의 `blank_at`). 주제의 빈칸 정답 칸 분포(31·31·31·31)와 swap·context·slider 정답 칸 분포를 base보다 몰리게 하지 마세요.
- 새 문장마다 주의할 점
  - K1 2.1(손바닥 위, 팔은 중립 정렬): 오답이 방향을 뒤집거나(손바닥 아래), 외전 각도를 90도 넘게 하는 말이 되면 안 됩니다. 2.0(90도 규칙)과 정답이 둘로 읽히지 않게 합니다.
  - K2 9.2(어깨를 살피고 머리 쪽으로 미끄러지지 않게): 어깨 지지대를 쓰게 하는 오답, 미끄러짐 확인을 빼거나 기울인 뒤로 미루는 오답은 쓰지 않습니다. 9.4(팔 고정)와 정답이 둘이 되지 않게 합니다.
  - K3 15.2(마취과 의사에게 「수액을 가져올까요?」): 질문을 통보로 바꾸는 오답(간호사가 수액을 정해 가져감), 결정 대상을 다른 사람으로 바꾸는 오답, 혈압 저하를 지켜보자며 미루는 오답은 쓰지 않습니다. 오답 하나는 같은 모양(묻는 꼴)을 목표로 하되, 「~는지 물어볼게요」처럼 질문을 남에게 넘기는 꼴은 쓰지 않습니다. why의 「말투 연습으로만」 단서를 지웁니다.
  - K4 16.2(외과 의사에게 「구획증후군이 걱정돼요 — 다리를 낮춰도 될까요?」): 간호사가 다리를 혼자 낮추는 통보, 우려를 말하지 않고 지켜보자는 말, 수술이 끝날 때까지 미루는 말은 오답으로 쓰되 정답처럼 읽히지 않게 합니다. 16.5 `Once you give the okay, we'll lower his legs together.`와 이어지는지 봅니다.
  - K5 17.2(마취과 의사에게 「기도를 잃으면 앙와위로 돌릴 준비를 할까요?」): 준비를 늦추는 오답, 간호사가 체위 전환을 정하는 통보, 17.5 `…on your call.`과 정답이 둘로 읽히는 오답은 쓰지 않습니다. why의 「말투 연습으로만」 단서를 지웁니다.
  - K6 20.2(「구령에 맞춰서만 움직이세요」): 구령을 두 사람이 맡게 하는 오답, 구령 없이 각자 움직이게 하는 말을 정답처럼 읽히게 하지 않습니다. 4.0은 `on my count`로 유지되니 그 차이를 why에 적지 않아도 됩니다.
- chunks를 다시 자른 14문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지, 끼워 넣어 ko에 맞는 다른 문장이 되지 않는지 다시 봅니다. 맞지 않으면 decoy만 고칩니다. decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 마세요. 그 문장의 blank가 새 chunks와 어긋나지 않는지도 봅니다. 먼저 지금 base의 en과 BRIEF의 새 chunks를 이은 값(join_chunks)이 같은지 스크립트로 확인합니다.
- 단어
  - K1: w-palm example·exKo를 새 2.1로 맞춥니다(지금 example이 2.1일 때). 2.1에서 w-position이 빠지고 w-alignment가 들어갑니다. 두 단어가 다른 문장에도 있는지 세고 V3을 확인합니다.
  - K2: **w-brace가 어느 문장(문장 en·order·nuance)에도 남지 않으면 은행에서 지웁니다**(changes에 word-remove). W9(w-frame·w-brace 같은 ko)는 이것으로 풀립니다. 9.2 오답에 지지대 문장이 남아 있으면 새로 씁니다.
  - K3: w-grab·w-fluid의 example·exKo를 새 15.2에 맞춥니다(지금 example이 15.2일 때). **w-anesthesia가 어느 문장에도 남지 않으면 은행에서 지웁니다.**
  - K4·K5·K6: example이 16.2·17.2·20.2인 단어는 exKo를 새 ko로 맞춥니다.
  - 은행에 없는 id는 words에서 빼고, 상황마다 서로 다른 단어 8개(V3)와 뉘앙스 word가 문장에 있는지(V15)를 확인합니다.
- nuance·order 연쇄(값은 BRIEF): order 2 줄 2(K1), order 9 줄 3(K2), order 20 줄 3(K6). order 15·16·17 줄들과 why가 새 질문 꼴 keyPhrase와 맞는지 봅니다(예: 학습자가 묻고, 상대가 정하고, 학습자가 따르는 흐름). slider 9 why 끝 문장(어깨 지지대는 권장되지 않는다)은 이제 keyPhrase와 맞으니 둡니다.

## seed (in-json만 고치고, 정본은 메인 세션이 고침)
- in-json의 keyPhrases 6줄과 함께 seed를 §9-1 제안 값 표대로 바꿉니다. **persona.sub·name·ageRange·gender·mood는 21상황 모두 그대로 둡니다.**
  - tagline 21개를 모두 표의 제안 값으로 바꿉니다.
  - speakingStyle 13곳(4·5·8·9·10·11·12·13·14·16·18·19·20)과 personality 2곳(4 `협조적`, 16 `수술에 몰두함`)을 표의 값으로 바꿉니다.
  - goals: 2의 둘째 줄 `손바닥을 위로 두고 팔과 손목을 곧게 맞춰 신경을 보호한다`(K1 연쇄), 9의 둘째 줄 `팔을 몸 옆에 고정하고 머리 쪽으로 밀리지 않는지 살핀다`, 16의 둘째 줄 `다리를 낮출지 집도의와 정하고 팀에 알린다`. 나머지 goals는 그대로 둡니다.
  - brief(약): 3 `발꿈치의 압력을 완화하도록 패딩하세요.` → `발꿈치를 띄워 압력을 없애세요.`
- **상황 제목(title)은 하나도 바꾸지 마세요.**
- 표가 적지 않은 persona 필드가 새 tagline과 맞지 않으면(예: 지금 personality가 학습자 쪽을 묘사함), 새 역할에 맞는 짧은 값을 제안해 seed 파일에 넣으세요. 그리고 돌려줄 말에 「§9-1에 없던 제안 값」으로 따로 적으세요.
- **tagline이 바뀌는 21상황 모두의 nuance(context 장면의 who·en·why, swap who·note, slider cue·why), order 4줄과 why, 문장 why·오답을 모두 읽으세요.** 다음 세 가지를 lesson 파일에서 고칩니다.
  - 새 tagline과 거꾸로 말하는 곳
  - 새 tagline이 이미 말한 것을 학습자가 되풀이하는 곳
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르는 곳(마취과 의사 6·13·15·17·19 앞에서 「마취과」·`anesthesia`, 외과 의사 16 앞에서 「집도의」·`the surgeon`, 정형외과 의사 20, 이송 담당 18)
- 대상은 말로 하는 부분(문장 en·ko, 오답, order 줄, nuance 보기·정답)입니다. why·note는 학습자에게 주는 설명이라 3인칭이 괜찮지만, 역할을 거꾸로 적은 why는 고칩니다. check()는 옛 문자열만 잡으므로 직접 읽어야 합니다. 장면마다 화자가 섞인 context는 새 tagline과 모순되지 않으면 둡니다. 수정 단계의 15.4 `Let's tell the surgeon…`은 상대가 마취과 의사라 맞습니다.
- 새 tagline의 흐름
  - 7·18은 상대가 틀린 쪽(한 다리씩 올리기, 그냥 옮기기)을 제안하는 tagline입니다. 학습자의 첫 keyPhrase와 order 첫 줄이 그것을 바로잡는 말로 이어지는지 봅니다. swap 7·18의 오답(상대 제안에 따르는 말)은 계속 오답입니다.
  - 5는 상대가 재확인을 건너뛰고 진행하자는 tagline이고, swap 5 오답 `We checked before induction, so we can skip it.`은 계속 오답입니다.
  - 9는 상대가 집도의 요청을 전하는 순회간호사입니다. 학습자 문장의 `the surgeon`은 3인칭이어도 됩니다.
  - 16은 상대가 수술에 몰두한 외과 의사이고, 학습자가 우려를 말하고 다리를 낮춰도 되는지 묻는 장면입니다.
- 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다(새 persona 기준). 역할어를 넣지 않는 것이 가장 안전합니다. 위기에서 이름 대신 직함으로 부르는 호격(`Doctor,`)은 둬도 됩니다.

## 지킬 것 — 오답과 안전
- BRIEF의 "v46 필드 기준"을 지킵니다. 오답 어미는 정답과 같은 해요체 계열로 쓰고, 오답에만 나오는 어미·표지(합쇼체, `~답니다`·`~랍니다`)를 만들지 않습니다. 이 주제는 「~았/었으면」 「~고 나면」 「~뒤에」 조건·때 절 표지가 이미 오답에 26칸(정답 2칸) 있으니 **새 오답에서 더 늘리지 마세요.** 「~할 X부터 모을·부를·챙길」 앞 단계 꼴(검토 B가 62칸에서 3칸으로 줄임)과 「~는지 물어볼게요」로 확인을 남에게 넘기는 꼴(확인 주체 바꾸기)도 쓰지 않습니다. 오답에만 나오는 어간은 5회 이하, W18·W19에 걸리지 않게 합니다.
- 확인·위기 문장의 오답은 「안전 우선, 하나는 같은 모양」을 따릅니다. 검토 B가 오답 둘 다 사실문으로 남긴 문장은 그대로 둡니다. 새 6문장은 다시 씁니다.
- 이 주제의 안전 기준: 어깨 지지대를 쓰게 하는 오답, 방향을 뒤집는 오답(외전 90도 미만 ↔ 넘게, 손바닥 위 ↔ 아래, 발꿈치 띄우기 ↔ 받치기), 구령을 두 사람이 맡게 하는 오답, 위기(15~20)에서 호출·처치·중립 복귀를 늦추는 오답, 호출·보고 대상이나 확인 대상을 바꾸는 오답은 쓰지 않습니다.

## 검증 (BRIEF 순서)
1. `kp_or-positioning.py`를 실행해 `check()`가 통과해야 합니다. W18, 오답 전용 어간 5회 상한, 빈칸 정답 칸 분포, 오답의 조건·때 절 표지 수(base보다 늘지 않음)도 assert로 넣으세요.
2. `_verify_kp_or-positioning.py or/or-positioning.yaml`: 위반 0·경고 0이고, 바꿔 끼운 keyPhrase가 6/6이어야 합니다.
3. `cd ROOT/wip/kp-2026-12-07 && python3 ../icu-or-rest/kpcheck.py or-positioning`: 고친 in-json 기준 63/63이어야 합니다(kpcheck가 in-json을 어디서 읽는지 먼저 확인하고, 이 폴더의 in-json을 읽게 합니다).
4. `_diff_kp_or-positioning.py`: KP en 변경이 정확히 6이고, KP chunks 변경은 그 6과 재절단 14문장뿐이어야 합니다. 그 밖에 바뀐 필드도 모두 출력합니다.
5. 같은 스크립트를 두 번 돌려 결과 yaml·in-json·changes·seed 파일이 같은지(재실행 가능) 확인합니다.
6. seed 파일의 old가 정본 값과 모두 같은지 확인합니다.

## 돌려줄 말 (한국어, 구조화)
- 검증 1~6 결과 한 줄씩
- 새 6문장의 `en | ko | 오답1 | 오답2 | decoy | blank(정답과 선택지) | tag·icon`
- decoy·blank를 고친 재절단 문장 목록과 새 값(그대로 둔 문장은 맞는 새 조각과 틀린 조립문을 한 줄씩)
- tagline이 바뀌는 상황에서 nuance·order·why·오답을 고친 곳 목록과 이유(고칠 곳이 없던 상황도 한 줄씩)
- 지운 단어, 옮긴 예문, changes 추가 건수
- seed 파일 요약(상황별로 바뀌는 필드), 「§9-1에 없던 제안 값」 목록과 이유
- 정본에서 부르는 쪽이 고칠 것: keyPhrases 6줄(옛 → 새)
