당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 keyPhrase 교체 담당입니다. 주제 하나(or-induction-airway)에 오너가 결정한 세 가지를 반영합니다. 첫째는 keyPhrase 5문장 교체, 둘째는 keyPhrase chunks 19문장 다시 자르기, 셋째는 seed(tagline 9개) 변경에 맞춘 정리입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools`
- 작업 폴더 = `ROOT/wip/kp-2026-12-22/` (주제 파일은 `or/` 아래)
- 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`)과 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더)에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요. 본보기 스크립트의 TOOLS·sys.path에 들어 있는 묶음 13 worktree 경로(`2-9-or-batch13-1e3ed5`)는 반드시 ROOT로 바꿉니다.
- 정본(`ROOT/../nurse/...`)은 읽기만 하세요. 정본의 keyPhrases·persona·tagline·brief·goals·title은 부르는 쪽(메인 세션)이 고칩니다. git 커밋도 하지 마세요.
- 같은 폴더에서 or-regional-spinal 담당이 동시에 일합니다. 새 파일 이름에는 반드시 `or-induction-airway`를 넣으세요. 다른 주제 파일과 `kp_common.py`, `_apply_canon.py`, `_review_input.py`, `_b_authored.py`, `_split_review_input.py`, `BRIEF.md`는 고치지 마세요.

## 먼저 읽을 것
1. `ROOT/wip/kp-2026-12-22/BRIEF.md`의 머리말, 「폴더」, 「or-induction-airway」, 「두 주제 공통」, 「새 문장·다시 자른 문장의 v46 필드 기준」, 「검증과 그 뒤 순서」 절. 바꿀 값, 연쇄, 손대지 않을 목록, seed 범위가 모두 여기에 있습니다.
2. 근거와 값: `ROOT/wip/icu-or-rest/or/fix-or-induction-airway-A.md` §9-1, §9-1-2(앞 절보다 우선), §9-2, §9-3, §10. 오너가 받은 요청서는 `ROOT/wip/icu-or-rest/prompts/batch14/owner-decisions.md`(결정 1~3)이고, 값이 다르면 요청서가 우선합니다.
3. 오답·빈칸·decoy의 판정 기준: `ROOT/wip/icu-or-rest/or/fix-or-induction-airway-B.md`의 「판정 기준」 절. 새로 쓰는 값은 검토 B를 거치지 않으므로 이 기준으로 스스로 판정하세요.
4. 수정 단계가 한 일: `ROOT/wip/icu-or-rest/or/_fixcheck_or-induction-airway.txt`와 `changes-or-induction-airway.yaml`. 그 뒤 메인 세션이 `fix_or-induction-airway_main.py`로 몇 값을 더 고쳤습니다. base는 그 결과입니다.
5. 본보기: `ROOT/wip/kp-2026-12-08/or/`의 `kp_or-esu-grounding.py`·`_verify_kp_or-esu-grounding.py`·`_diff_kp_or-esu-grounding.py`·`seed-or-esu-grounding.yaml`. 도우미는 `ROOT/wip/kp-2026-12-22/kp_common.py`를 씁니다(MARK가 이번 묶음 값).
6. 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절, `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락까지).

## 입력과 출력
- 입력: `or/base-or-induction-airway.yaml`(Sonnet 수정 결과, 검사 통과), `or/in-or-induction-airway.json`, `or/changes-or-induction-airway.yaml`. 정본 값은 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-induction-airway`인 항목으로 확인합니다(읽기만). 정본 persona는 한 줄 인라인 꼴입니다.
- in-json에는 persona가 없습니다. in-json에서는 keyPhrases·tagline를 고치고, persona 변경은 seed 파일에만 적습니다. `role`과 `skills`는 바꾸지 않습니다.
- **검토 A가 적은 옛 값이 아니라 지금 base의 값**을 기준으로 바꾸세요.
- 만들 것
  - `or/kp_or-induction-airway.py`: base를 읽어 `or/or-induction-airway.yaml`을 씁니다. in-json도 바꾸고, changes에는 `kp_common.append_changes`로 이어 적습니다.
  - `or/_verify_kp_or-induction-airway.py`, `or/_diff_kp_or-induction-airway.py`
  - `or/seed-or-induction-airway.yaml`: 항목마다 `situation`(0부터), `field`(`tagline`), `old`(지금 정본 값 그대로), `new`를 적습니다. goals는 목록 전체를 적고 개수를 바꾸지 않습니다. 정본에서 읽은 old가 정확한지 스크립트로 대조하세요.

## 지킬 것
- en을 바꾸는 keyPhrase는 정확히 5개(5.2·8.2·9.2·15.1·19.2)입니다. 그 밖의 keyPhrase en은 건드리지 않습니다.
- **BRIEF와 요청서에 없는 keyPhrase·seed 값은 바꾸지 마세요.** 바꿔야 한다고 보면 반영하지 말고 옛 값·제안 값·이유를 돌려줄 말의 「정할 것」에 적습니다.
- 새 5문장은 v46 필드(tag·icon·why·decoy·distractorsKo·blank)를 모두 새 문장에 맞춰 다시 씁니다. 빈칸 정답 칸은 base 자리 그대로 둡니다.
- 새 문장마다 주의할 점
  - 5.2(마취과 의사에게 「이 깊이에서 튜브를 고정할까요?」): 간호사가 깊이를 정하거나 바꾸는 말, 확인 전에 고정하는 말은 정답처럼 읽히지 않게 합니다. 5.0·5.1(위치 확인)과 정답이 둘로 읽히지 않게 합니다.
  - 8.2(「여전히 빡빡하면 구강 기도기를 넣을까요?」): 간호사가 기구를 정해 넣겠다는 통보, 환기를 멈추는 말은 쓰지 않습니다.
  - 9.2(「다시 시도하기 전에 백으로 산소부터 채울까요?」): 산소를 채우지 않고 바로 다시 넣자는 말은 위험한 오답입니다.
  - 15.1(「후두마스크로 구조해서 산소화하실 수 있게 준비해 뒀어요」): 위기 문장입니다. 준비를 늦추거나 다시 삽관을 권하는 말은 쓰지 않습니다.
  - 19.2(「빨리 회복되지 않을 수 있으니 지금 도움을 부를게요」): 지금 오답 「회복과 상관없이 바로 도움을 부를게요」는 정답이 둘이 되니 바꿉니다. 호출을 미루거나 조건을 붙이는 오답은 쓰지 않습니다.
- chunks를 다시 자른 19문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지, 끼워 넣어 ko에 맞는 다른 문장이나 위험한 지시가 되지 않는지 다시 봅니다. 맞지 않으면 decoy만 고칩니다. blank가 새 chunks와 어긋나지 않는지도 봅니다. 먼저 지금 base의 en과 새 chunks를 이은 값(join_chunks)이 같은지 스크립트로 확인합니다.
- 단어: V3(상황마다 서로 다른 단어 8개), V15, 고아 단어 0을 확인합니다. 바뀐 문장을 example로 쓰던 단어는 example·exKo를 새 문장이나 같은 단어가 있는 다른 문장으로 맞춥니다.
- order 연쇄는 BRIEF 값대로 합니다. 수정 단계가 그 상황 order의 다른 줄을 이미 바꿨으니 그 값 위에서 고칩니다. **이웃한 두 줄을 바꿔 읽어도 자연스러우면** 그 줄에 잇는 말을 넣어 순서를 묶습니다. why와 note가 새 줄과 맞는지 봅니다.

## seed에 맞춘 정리 (in-json과 lesson 파일만 고침)
- **seed가 바뀌는 상황 모두의 문장 오답·빈칸·decoy·why, order 4줄, nuance(slider cue·why, swap who·note, context)를 읽으세요.** 다음 네 가지를 lesson 파일에서 고칩니다.
  - 새 tagline과 거꾸로 말하거나 옛 tagline에 기댄 곳
  - 새 tagline이 이미 말한 상황을 학습자의 첫 문장이나 order 첫 줄이 되풀이하는 곳(keyPhrase면 고치지 말고 「정할 것」으로)
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르는 곳
  - 새 tagline이 이미 말한 처치·물건을 같은 상황의 오답·빈칸·decoy가 말해 정답이 둘이 되는 곳
- keyPhrase가 바뀌는 상황의 slider·swap·context도 읽어, 새 keyPhrase를 오답으로 가르치거나 새 keyPhrase와 정답이 둘로 읽히는 카드를 고칩니다.
- 10은 새 tagline이 혈압 측정과 페닐레프린 준비를 요청합니다. 10.1·10.2가 그 요청에 답하는 말로 읽히는지, swap 10 오답(승압제를 직접 시작)이 계속 틀린지 봅니다.
- 19 tagline은 `He doesn't look right — …`입니다. 19.3이 산소포화도 하락의 첫 보고가 되는지 봅니다.
- 0·1은 상대가 환자의 말로 바뀝니다. 첫 keyPhrase와 order 첫 줄이 환자의 질문에 답이 되는지 봅니다.

## 검증 (BRIEF 순서)
1. `kp_or-induction-airway.py`를 실행해 `check()`가 통과해야 합니다. W18, 오답 전용 어간 5회 상한, 빈칸 정답 칸 분포가 base와 같음, 모양 단서 표지 수(base보다 늘지 않음), 목록 필드의 불리언·문자열 `True` 없음도 assert로 넣으세요.
2. `_verify_kp_or-induction-airway.py or/or-induction-airway.yaml`: 위반 0·경고 0이고, 바꿔 끼운 keyPhrase가 5/5이어야 합니다.
3. `cd ROOT/wip/kp-2026-12-22 && python3 ../icu-or-rest/kpcheck.py or-induction-airway`: 고친 in-json 기준 63/63이어야 합니다(이 폴더의 in-json을 읽는지 확인하세요).
4. `_diff_kp_or-induction-airway.py`: KP en 변경이 정확히 5이고, KP chunks 변경은 그 5과 재절단 19문장뿐이어야 합니다. 그 밖에 바뀐 필드도 모두 출력합니다.
5. 같은 스크립트를 두 번 돌려 결과 yaml·in-json·changes·seed 파일이 같은지 확인합니다.
6. seed 파일의 old가 정본 값과 모두 같은지 확인합니다.

## 돌려줄 말 (한국어, 구조화)
- 검증 1~6 결과 한 줄씩
- 새 5문장의 `en | ko | 오답1 | 오답2 | decoy | blank(정답과 선택지) | tag·icon`
- decoy·blank를 고친 재절단 문장 목록과 새 값, 그대로 둔 문장은 한 줄로
- seed가 바뀐 상황에서 nuance·order·why·오답을 고친 곳 목록(옛 값 → 새 값, 이유), 고칠 곳이 없던 상황도 한 줄씩
- 옮긴 예문, changes 추가 건수
- seed 파일 요약(상황별로 바뀌는 필드)
- **「정할 것」**: 요청서에 없지만 바꿔야 한다고 본 keyPhrase·seed 값(옛 값·제안 값·이유). 없으면 없다고 적으세요.
- 확신이 낮은 값
- 정본에서 부르는 쪽이 고칠 것: keyPhrases 5줄(옛 → 새)
