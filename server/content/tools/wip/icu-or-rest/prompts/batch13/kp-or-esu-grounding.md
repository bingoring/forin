당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 keyPhrase 교체 담당입니다. 주제 하나(or-esu-grounding)에 오너가 결정한 세 가지를 반영합니다. 첫째는 keyPhrase 6문장 교체, 둘째는 keyPhrase chunks 13문장 다시 자르기, 셋째는 seed(tagline 21개·말투·상황 1의 상대·brief·goals) 변경에 맞춘 정리입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content/tools`
- 작업 폴더 = `ROOT/wip/kp-2026-12-08/` (주제 파일은 `or/` 아래)
- 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요. 본보기 스크립트의 TOOLS·sys.path에 들어 있는 묶음 11·12 worktree 경로(`2-9-or-batch11-506e72`, `2-9-or-batch12-bf1f2b`)는 반드시 ROOT로 바꿉니다.
- 정본(`ROOT/../nurse/...`)은 읽기만 하세요. 정본의 keyPhrases·persona·tagline·brief·goals는 부르는 쪽(메인 세션)이 고칩니다. git 커밋도 하지 마세요.
- 같은 폴더에서 or-hypothermia 담당이 동시에 일합니다. 새 파일 이름에는 반드시 `or-esu-grounding`을 넣으세요. 다른 주제 파일과 `kp_common.py`, `_apply_canon.py`, `_review_input.py`, `_b_authored.py`, `BRIEF.md`는 고치지 마세요.

## 먼저 읽을 것
1. `ROOT/wip/kp-2026-12-08/BRIEF.md`의 머리말, 「폴더」, 「or-esu-grounding」, 「두 주제 공통」, 「새 문장·다시 자른 문장의 v46 필드 기준」, 「검증과 그 뒤 순서」 절. 바꿀 6문장의 새 en·chunks·words·ko와 연쇄, 다시 자를 13문장의 chunks, 손대지 않을 목록, seed 범위가 모두 여기에 있습니다.
2. 근거와 seed 값: `ROOT/wip/icu-or-rest/or/fix-or-esu-grounding-A.md` §9-1(seed 판정 표와 상황별 제안 값 표), §9-2(K1~K6), §9-3(chunks), §10. 오너는 결정 1~3에서 권고안을 모두 받았습니다(`ROOT/wip/icu-or-rest/prompts/batch13/owner-decisions.md`).
3. 수정 단계가 한 일: `ROOT/wip/icu-or-rest/or/_fixcheck_or-esu-grounding.txt`와 `changes-or-esu-grounding.yaml`. 수정 단계는 keyPhrase 문장의 en·chunks와 K에 딸린 order 줄을 넘겼습니다.
4. 본보기: `ROOT/wip/kp-2026-12-07/or/`의 `kp_or-positioning.py`·`_verify_kp_or-positioning.py`·`_diff_kp_or-positioning.py`·`seed-or-positioning.yaml`, persona.sub를 바꾼 `ROOT/wip/kp-2026-12-04/or/kp_or-surgical-fire.py`·`seed-or-surgical-fire.yaml`. 도우미는 `ROOT/wip/kp-2026-12-08/kp_common.py`를 씁니다(MARK가 이번 묶음 값).
5. 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절, `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락까지).

## 입력과 출력
- 입력: `or/base-or-esu-grounding.yaml`(Sonnet 수정 결과, 검사 통과), `or/in-or-esu-grounding.json`, `or/changes-or-esu-grounding.yaml`. 정본 값은 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-esu-grounding`인 항목으로 확인합니다(읽기만). 정본 persona는 한 줄 인라인 꼴입니다.
- in-json에는 persona가 없습니다(title·tagline·room·brief·role·skills·keyPhrases·goals). in-json에서는 keyPhrases·tagline·brief·goals를 고치고, persona 변경은 seed 파일에만 적습니다. `role`은 바꾸지 않습니다.
- **검토 A가 적은 옛 값이 아니라 지금 base의 값**을 기준으로 바꾸세요.
- 만들 것
  - `or/kp_or-esu-grounding.py`: base를 읽어 `or/or-esu-grounding.yaml`을 씁니다. in-json의 keyPhrases 6줄과 seed(아래)를 바꾸고, changes에는 `kp_common.append_changes`로 이어 적습니다.
  - `or/_verify_kp_or-esu-grounding.py`: 정본 keyPhrases 6줄을 메모리에서 바꿔 끼워 verify_one_theme를 돌립니다.
  - `or/_diff_kp_or-esu-grounding.py`: base와 결과를 비교합니다.
  - `or/seed-or-esu-grounding.yaml`: 메인 세션이 정본에 적용할 seed 변경 목록입니다. 항목마다 `situation`(0부터), `field`(`tagline`·`brief`·`goals`·`persona.sub`·`persona.personality`·`persona.speakingStyle`), `old`(지금 정본 값 그대로), `new`를 적습니다. goals는 목록 전체를 old·new로 적고, 개수를 바꾸지 않습니다. 정본에서 읽은 old가 정확한지 스크립트로 대조하세요.

## 지킬 것
- en을 바꾸는 keyPhrase는 정확히 6개입니다(K1 8.1, K2 9.0, K3 16.1, K4 17.1, K5 17.2, K6 19.1). BRIEF의 손대지 않을 목록과 그 밖의 keyPhrase en은 건드리지 않습니다.
- 새 6문장은 v46 필드(tag·icon·why·decoy·distractorsKo·blank)를 모두 새 문장에 맞춰 다시 씁니다. 빈칸 정답 칸은 base 자리 그대로 둡니다(본보기의 `blank_at`). 주제의 빈칸 정답 칸 분포와 swap·context·slider 정답 칸 분포를 base보다 몰리게 하지 마세요.
- 새 문장마다 주의할 점
  - K1 8.1(학습자가 흡입력을 올림, 상대 스크럽테크): 오답이 흡입력을 낮추거나 흡인구를 멀리 두는 말, 스크럽테크에게 비멸균 본체를 맡기는 말이 되면 안 됩니다. 8.0(흡인구 위치)과 정답이 둘로 읽히지 않게 합니다.
  - K2 9.0(맞지 않는 성인 패드가 전류를 모을 수 있음): 소아에게 성인 패드를 써도 된다고 읽히는 오답, 체중 기준을 바꾸는 오답은 쓰지 않습니다. 9.1(체중·나이 기준)과 정답이 둘로 읽히지 않게 합니다. why에 확인하지 못한 기전을 단정하지 마세요(「제조사 체중 범위에 맞춰 고른다」 쪽으로).
  - K3 16.1(마취과 의사에게 「양극으로 바꾸거나 짧게 끊어 쓸 수 있을까요?」): 질문을 통보로 바꾸는 오답(간호사가 정함), 단극을 길게 쓰자는 오답, 알리기를 미루는 오답은 쓰지 않습니다. 오답 하나는 같은 모양(묻는 꼴)을 목표로 하되, 「~는지 물어볼게요」처럼 질문을 남에게 넘기는 꼴은 쓰지 않습니다.
  - K4 17.1(발화 위험에서 「마취과에 산소를 줄여 달라고 할게요 — 인화물을 치워 주세요」, 상대 스크럽테크): 산소를 그대로 두거나 늘리는 말, 알리기를 미루는 말, 스크럽테크에게 산소를 맡기는 말, 소작을 계속하는 말은 오답으로도 정답처럼 읽히지 않게 합니다. 위기 문장이라 지연이 해입니다.
  - K5 17.2(「식염수를 준비해 두세요 — 소화기는 제가 가져올게요」): 스크럽테크에게 필드 밖 소화기를 가지러 가게 하는 말, 준비를 늦추는 말은 쓰지 않습니다.
  - K6 19.1(마취과 의사에게 「자석이나 프로그래밍으로 ICD 치료 기능을 정지할까요?」): 간호사가 ICD 정지를 정하는 통보, 알리지 않고 소작을 시작하는 말은 오답으로 쓰되 정답처럼 읽히지 않게 합니다. slider 19 [2]와 why는 이제 keyPhrase와 맞으니 둡니다.
- chunks를 다시 자른 13문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지, 끼워 넣어 ko에 맞는 다른 문장이 되지 않는지 다시 봅니다. 맞지 않으면 decoy만 고칩니다. 그 문장의 blank가 새 chunks와 어긋나지 않는지도 봅니다. 먼저 지금 base의 en과 BRIEF의 새 chunks를 이은 값(join_chunks)이 같은지 스크립트로 확인합니다.
- 단어: 새로 붙는 w-fit(9.0)·w-anesthesia(17.1)·w-grab(17.2)·w-therapy(19.1)는 은행에 있는지 확인하고 V3(상황마다 서로 다른 단어 8개)와 V15를 확인합니다. example이 바뀌는 6문장인 단어는 example·exKo를 새 문장으로 맞춥니다. 은행에 없는 id는 words에서 빼지 마세요(넣기 전에 확인).
- order 연쇄(값은 BRIEF): order 8 줄 4(K1), 16 줄 4(K3), 17 줄 2·3(K4·K5), 19 줄 2(K6). 수정 단계가 그 상황 order의 다른 줄을 이미 바꿨으면 그 값 위에서 고칩니다. order why가 새 질문 꼴 keyPhrase와 맞는지(학습자가 묻고, 상대가 정하고, 학습자가 따르는 흐름) 봅니다.

## seed (in-json만 고치고, 정본은 메인 세션이 고침)
- BRIEF 「or-esu-grounding」 절의 seed 목록대로 바꿉니다. 상황 1은 persona.sub를 `집도의`로 바꾸는 선택 C이고, 나머지 20상황은 sub·name·ageRange·gender·mood를 그대로 둡니다.
- **상황 제목(title)은 하나도 바꾸지 마세요.**
- 표가 적지 않은 persona 필드가 새 tagline과 맞지 않으면(예: 지금 personality가 학습자 쪽을 묘사함), 새 역할에 맞는 짧은 값을 제안해 seed 파일에 넣으세요. 그리고 돌려줄 말에 「§9-1에 없던 제안 값」으로 따로 적으세요.
- **tagline이 바뀌는 21상황 모두의 nuance(context 장면의 who·en·why, swap who·note, slider cue·why), order 4줄과 why, 문장 why·오답을 모두 읽으세요.** 다음 네 가지를 lesson 파일에서 고칩니다.
  - 새 tagline과 거꾸로 말하는 곳
  - 새 tagline이 이미 말한 것을 학습자가 되풀이하는 곳
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르는 곳(상황 1의 새 상대 집도의 앞에서 「집도의」·`the surgeon`, 마취과 의사 16·19 앞에서 「마취과」·`anesthesia`, 생체의공 담당자 3·12, 스크럽테크 4·8·11·17)
  - **새 tagline이 이미 말한 처치·물건을 같은 상황의 오답·빈칸 보기·decoy가 말해 정답이 둘이 되는 곳**(BRIEF 「두 주제 공통」). 검토 A는 검토 B 전의 오답과만 대조했습니다.
- 대상은 말로 하는 부분(문장 en·ko, 오답, order 줄, nuance 보기·정답)입니다. why·note는 학습자에게 주는 설명이라 3인칭이 괜찮지만, 역할을 거꾸로 적은 why는 고칩니다. check()는 옛 문자열만 잡으므로 직접 읽어야 합니다. 뉘앙스 1의 청자 `순회간호사`는 오너 결정대로 그대로 둡니다.
- 새 tagline의 흐름
  - 4·6·18은 상대가 틀린 쪽(수술포 위에 두기, 엉덩뼈 위에 붙이기, 출력 올리기)을 제안하는 tagline입니다. 학습자의 첫 keyPhrase와 order 첫 줄이 그것을 바로잡는 말로 이어지는지 봅니다. 같은 상황 swap 오답(상대 제안에 따르는 말)은 계속 오답입니다.
  - 1은 상대가 집도의이고 학습자가 설정값을 묻고 복창하는 장면입니다. order 1에서 1.2·1.4가 복창 뒤에 오는지 봅니다.
  - 3·12는 학습자가 부른 생체의공 담당자가 와서 묻는 장면입니다.
  - 15는 상대가 새 패드를 붙이려고 옛 패드를 뗀 장면이라, 15.0 `…was seated`·15.1 `Stop cautery`와 시점이 맞는지 봅니다.
- 위기에서 이름 대신 직함으로 부르는 호격(`Doctor,`·`Anesthesia,`)은 둬도 됩니다.

## 지킬 것 — 오답과 안전
- BRIEF의 "v46 필드 기준"을 지킵니다. 오답 어미는 정답과 같은 격식으로 쓰고(이 주제는 해요체와 합쇼체가 섞여 있으니 문장마다 정답 어미에 맞춤), 오답에만 나오는 어미·표지를 만들지 않습니다. 수정 단계가 줄인 표지(「~도록」 「~려고」, 뒤 단계 관형절 꼴, 조건·때 절)를 새 오답에서 다시 늘리지 마세요. 오답에만 나오는 어간은 5회 이하, W18·W19에 걸리지 않게 합니다.
- 확인·위기 문장의 오답은 「안전 우선, 하나는 같은 모양」을 따릅니다. 검토 B가 오답 둘 다 사실문으로 남긴 문장은 그대로 둡니다. 새 6문장은 다시 씁니다.
- YAML에 `on`·`off`·`yes`·`no` 같은 낱말은 따옴표로 씁니다.

## 검증 (BRIEF 순서)
1. `kp_or-esu-grounding.py`를 실행해 `check()`가 통과해야 합니다. W18, 오답 전용 어간 5회 상한, 빈칸 정답 칸 분포, 모양 단서 표지 수(base보다 늘지 않음), 목록 필드의 불리언·문자열 `True` 없음도 assert로 넣으세요.
2. `_verify_kp_or-esu-grounding.py or/or-esu-grounding.yaml`: 위반 0·경고 0이고, 바꿔 끼운 keyPhrase가 6/6이어야 합니다.
3. `cd ROOT/wip/kp-2026-12-08 && python3 ../icu-or-rest/kpcheck.py or-esu-grounding`: 고친 in-json 기준 63/63이어야 합니다(kpcheck가 in-json을 어디서 읽는지 먼저 확인하고, 이 폴더의 in-json을 읽게 합니다).
4. `_diff_kp_or-esu-grounding.py`: KP en 변경이 정확히 6이고, KP chunks 변경은 그 6과 재절단 13문장뿐이어야 합니다. 그 밖에 바뀐 필드도 모두 출력합니다.
5. 같은 스크립트를 두 번 돌려 결과 yaml·in-json·changes·seed 파일이 같은지(재실행 가능) 확인합니다.
6. seed 파일의 old가 정본 값과 모두 같은지 확인합니다.

## 돌려줄 말 (한국어, 구조화)
- 검증 1~6 결과 한 줄씩
- 새 6문장의 `en | ko | 오답1 | 오답2 | decoy | blank(정답과 선택지) | tag·icon`
- decoy·blank를 고친 재절단 문장 목록과 새 값(그대로 둔 문장은 맞는 새 조각과 틀린 조립문을 한 줄씩)
- tagline이 바뀌는 상황에서 nuance·order·why·오답을 고친 곳 목록과 이유(고칠 곳이 없던 상황도 한 줄씩), 새 tagline과 지금 오답을 다시 대조한 결과
- 옮긴 예문, changes 추가 건수
- seed 파일 요약(상황별로 바뀌는 필드), 「§9-1에 없던 제안 값」 목록과 이유
- 정본에서 부르는 쪽이 고칠 것: keyPhrases 6줄(옛 → 새)
