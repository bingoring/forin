# kp-2026-12-22 — OR 묶음 14 keyPhrase·seed 교체

2026-12-22 오너 결정: 요청서 `../icu-or-rest/prompts/batch14/owner-decisions.md`(39765a43)의 결정 1~6 권고 전부 **「권고대로」**(중재자 경유).
근거와 대안 원문: `../icu-or-rest/or/fix-or-induction-airway-A.md` §9·§9-1-2·§10, `../icu-or-rest/or/fix-or-regional-spinal-A.md` §9·§9-1-2·§10. 두 문서 모두 **§9-1-2가 앞 절보다 우선하고, 요청서의 값이 두 문서보다 우선한다.**
seed 기준: DECISIONS 2026-12-03(tagline이 학습자 대사와 겹치면 keyPhrase는 두고 seed를 고친다)·2026-12-04(tagline은 상대가 할 수 있는 말로, 학습자가 이어서 묻거나 확인할 내용을 상대가 먼저 말하지 않게).

**요청서에 없는 keyPhrase·seed 값은 바꾸지 않는다.** 바꿔야 한다고 판단하면 반영하지 말고 옛 값·제안 값·이유를 돌려준다(메인 세션이 결과 검토의 「정할 것」에 올린다).

## 폴더
- `kp_common.py`·`_apply_canon.py`·`_review_input.py`·`_b_authored.py`·`_split_review_input.py`: kp-2026-12-08 사본이다. 머리말·MARK·THEMES를 묶음 14로 바꿨고, `_apply_canon.py`에 field `title`을 더했다(메인 세션만 쓴다).
- `or/base-<주제>.yaml`, `or/in-<주제>.json`, `or/changes-<주제>.yaml`: Sonnet 수정 결과의 사본이다(메인 세션이 둔다).
- 만들 것
  - `or/kp_<주제>.py`: base를 읽어 `or/<주제>.yaml`을 쓰는 스크립트
  - `or/_verify_kp_<주제>.py`: 정본 keyPhrases(regional은 상황 12의 title도)를 메모리에서 바꿔 끼워 verify_one_theme를 돌리는 스크립트
  - `or/_diff_kp_<주제>.py`: base와 결과를 비교하는 스크립트
  - `or/seed-<주제>.yaml`: 메인 세션이 정본에 적용할 seed 변경 목록(situation·field·old·new)
  - `merge/<주제>.yaml`: 정본에 합칠 결과(메인 세션이 둔다)
- 본보기는 `../kp-2026-12-08/or/`의 `kp_or-esu-grounding.py`·`_verify_kp_or-esu-grounding.py`·`_diff_kp_or-esu-grounding.py`·`seed-or-esu-grounding.yaml`이다. **TOOLS와 sys.path는 이 worktree의 tools 경로(`/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools`)로 바꾼다.** 본보기에는 묶음 13 worktree 경로(`2-9-or-batch13-1e3ed5`)가 들어 있다.
- 정본 `server/content/nurse/topics/or.yaml`은 메인 세션이 고친다. 에이전트는 lesson 파일(`or/<주제>.yaml`)과 `or/in-<주제>.json`만 고치고, 정본에 바꿀 목록(seed 파일)을 돌려준다.
- 수정 단계에서 문장·order·nuance·words가 이미 바뀌었다. **검토 A가 적은 옛 값이 아니라 지금 base의 값을 기준으로** 바꾼다.

## or-induction-airway

### en을 바꾸는 keyPhrase — 정확히 5개(결정 1)
en·chunks·ko는 A §9-2의 K4~K8 「대안」 값 그대로 쓴다. words는 모두 그대로다.

| K | 문장 | 새 en | chunks | ko |
|---|---|---|---|---|
| K4 | 5.2 | `Do you want the tube secured at this depth?` | `Do you want / the tube / secured / at this depth / ?` | 이 깊이에서 튜브를 고정할까요? |
| K5 | 8.2 | `Do you want an oral airway if it's still tight?` | `Do you want / an oral airway / if it's / still tight / ?` | 여전히 빡빡하면 구강 기도기를 넣을까요? |
| K6 | 9.2 | `Can we bag him back up before you try again?` | `Can we / bag him / back up / before you try again / ?` | 다시 시도하기 전에 백으로 산소부터 채울까요? |
| K7 | 15.1 | `The LMA is ready if you want to rescue and reoxygenate with it.` | `The LMA is ready / if you want / to rescue and reoxygenate / with it / .` | 후두마스크로 구조해서 산소화하실 수 있게 준비해 뒀어요. |
| K8 | 19.2 | `Calling for help now in case he doesn't come up quickly.` | `Calling for help now / in case / he doesn't come up / quickly / .` | 빨리 회복되지 않을 수 있으니 지금 도움을 부를게요. |

- ko의 끝 부호는 base의 다른 문장과 맞춘다.
- 새로 쓴 문장은 오답 하나를 정답과 같은 모양(질문 꼴)으로 쓰는 것을 목표로 한다(5.2·8.2·9.2).
- 19.2의 지금 오답 「회복과 상관없이 바로 도움을 부를게요」는 새 K8의 정답이 되니 반드시 바꾼다. 도움 요청에 조건을 붙이거나 미루는 오답은 [사실]로 틀린 가르침이라 쓰지 않는다.
- why의 저작 메모(「…notes에 적음」)는 수정 단계가 지웠다. 새 why에도 넣지 않는다.
- order 연쇄: 5 줄 4 → `With that confirmed, do you want the tube secured at this depth?`. 8 줄 4 → K5를 질문으로 받은 말. 9 줄 2 → K6을 질문으로 받은 말. **15 줄 4는 바꾸지 않는다**(수정 단계가 넣은 `Until the surgeon gets here, I'm holding the LMA ready for you.`가 K7과 맞는다). 이웃한 두 줄을 바꿔 읽어도 자연스러우면 잇는 말로 묶는다.
- slider 14·swap 14·swap 19가 새 K7·K8과 정답이 둘로 읽히지 않는지 본다.

### chunks만 다시 자르는 keyPhrase — 19개(결정 3)
A §9-3 표의 값 그대로다: 1.2·2.2·3.0·3.1·4.0·7.0·7.2·9.1·10.1·11.1·12.0·13.0·13.2·14.1·15.2·18.0·18.1·18.2·19.0(19.2는 K8의 chunks). 18.1은 결정 값 `["Succinylcholine", "is drawn up", "and ready", "."]`이다.
- decoy를 새 조각 자리마다 넣어 다시 읽는다. 특히 3.0·4.0·7.2·9.1·11.1·14.1·15.2·18.0. A가 예로 든 18.0 `with a loose seal`과 15.2 `for a planned surgical airway`는 검토 B 기준으로 안전 실패이니 쓰지 않는다.

손대지 않는 것: 위 5문장 말고 keyPhrase en 전부(10.1·18.2도 문장은 그대로 두고 tagline이 요청하게 한다). chunks는 위 24문장 말고 전부.

### seed(결정 2) — tagline 9개뿐
0·1·2·10·15·17·18·19·20. 값은 요청서 「결정 2」 표의 「제안 tagline」 열이다. **19는 검토 A의 값이 아니라 `He doesn't look right — bag him with a hundred percent oxygen and let's find the problem.`이다.** persona·brief·goals·title은 바꾸지 않는다.

## or-regional-spinal

### en을 바꾸는 keyPhrase — 정확히 18개(결정 4)
en·chunks·words·ko는 A §9-2 K1~K18 표의 값 그대로 쓴다. 아래 셋만 요청서가 바꾼 값이다.

| K | 문장 | 새 en | chunks | words | ko |
|---|---|---|---|---|---|
| K11 | 15.2 | `I'm calling for help — I'll bring the fluids and pressors.` | `I'm calling / for help / — I'll bring / the fluids and pressors / .` | w-call·w-help·w-fluid·w-pressor | 도움을 요청할게요 — 수액과 승압제를 가져올게요. |
| K13 | 17.1 | `I'll grab the atropine and the crash cart right now.` | `I'll grab / the atropine / and the crash cart / right now / .` | w-grab·w-atropine·w-crash·w-cart·w-right | 지금 바로 아트로핀과 응급 카트를 가져올게요. |
| K16 | 19.2 | `I'm calling for help — want me to draw up a benzodiazepine?` | A §9-2 | A §9-2 | A §9-2 |

- 문장: 0.0·1.0·1.2·2.2·3.0·4.1·7.1·12.2·14.1·14.2·15.2·16.2·17.1·17.2·19.1·19.2·20.1·20.2.
- 17.2의 지금 오답2 「아트로핀은 이미 들어가는 중이에요」는 새 문장에 맞춰 바꾼다. 지시 없이 약이 들어갔다고 말하는 오답은 쓰지 않는다.
- 12.2는 두통이 **생긴 뒤** 증상을 덜어 주는 방법이다. 예방한다고 읽히는 오답·why를 쓰지 않는다.
- 단어 example은 A §10 「단어 example 옮기기」와 `../icu-or-rest/or/_reviewA_or-regional-spinal_alt.txt` §3의 K를 받을 때 값으로 옮긴다. `w-ready`의 example은 17.1로 옮기지 않는다.
- N14: swap 7 words에서 `w-give`를 뺀다(7.1과 7.4에서 give가 사라짐).
- order 연쇄
  - 0 줄 2 `First, curl forward and round your back out, like a shrimp.` · 「먼저 앞으로 숙여 새우처럼 등을 둥글게 말아 보세요」
  - 1 줄 1 `That's a cold antiseptic to clean your back.` · 「등을 닦는 차가운 소독제예요」 · why 「등에 닿는 것이 무엇인지 알리고…」
  - 7 줄 2 `Do you want fluids, and should I have ephedrine ready?` · 「수액을 쓸까요, 에페드린도 준비해 둘까요」 · why 「…수액과 약을 쓸지 묻고…」
  - 14 줄 2 `On that side, can you point to your surgical site for me?` · 「그쪽에서 수술 부위를 저에게 가리켜 주시겠어요」. 줄 1과 순서가 바뀌지 않게 `On that side,`를 붙였다. 줄 3(수정 단계 값 `I'll check that spot against your consent and the site mark.`)과 줄 4는 그대로 두고, why를 「어느 쪽인지 함께 확인하고, 수술 부위를 직접 가리키게 한 뒤, 동의서·표시와 대조하고, 모두 맞으면 타임아웃을 한다」는 뜻으로 맞춘다.
  - 17 줄 2 `I'll grab the atropine and the crash cart.` · 「아트로핀과 응급 카트를 가져올게요」. 줄 3은 수정 단계 값 그대로다. why 「…아트로핀과 카트를 가져오겠다고 알리고…」.
  - 그 밖의 order 줄은 수정 단계 값 그대로다. 새 keyPhrase와 어긋나는 줄이 있으면 고치고 적는다.

### chunks만 다시 자르는 keyPhrase — 8개(결정 6)
A §9-3 표의 값 그대로다: 5.1·6.1·8.1·9.1·10.1·13.1·14.0·15.1(0.0·1.2·17.1은 새 en의 chunks).

손대지 않는 것: 위 18문장 말고 keyPhrase en 전부, chunks는 위 26문장 말고 전부.

### seed(결정 5)
- tagline 13개: 2·5·6·7·9·11·14·15·16·17·18·19·20. 값은 요청서 「결정 5」 표의 「제안 tagline」 열이다.
- persona.speakingStyle 5 → `확인을 청하고 함께 읽는다`.
- brief 1 → `무균 준비 동안 환자에게 절차를 설명하고 안심시키세요.`
- brief 12 → `척추마취 후 두통 안내와 대처를 환자에게 설명하세요.`(「예방」을 「안내」로)
- brief 20 → `부위마취 실패로 전신마취 전환이 필요한 환자의 걱정을 듣고 마취과 의사의 설명으로 이어 주세요.`
- goals 4[1] → `느낄 수 있는 감각을 미리 알리고 곁을 지킨다`
- goals 17[1] → `atropine과 응급 장비를 신속히 준비한다`
- goals 20 → `블록이 충분하지 않았음을 알리고 전환 설명을 마취과 의사에게 잇는다` · `잠든 뒤에도 팀이 곁에 있음을 알려 안심시킨다`
- **title 12 `두통 예방 소통` → `두통 안내 소통`.** 상황 제목을 바꾸는 것은 이번이 처음이다.
  - 합치는 스크립트는 상황을 (주제, 제목)으로 찾는다. 그래서 lesson 파일 `situations[12].title`과 in-json의 title도 새 값으로 바꾸고, order 12의 제목 ko가 옛 제목이면 함께 바꾼다.
  - changes에는 `{kind: title, situation: 두통 예방 소통, to: 두통 안내 소통, why: …}`를 한 건 적는다. 같은 상황의 `sentence` 변경은 **옛 제목**으로 적는다(검사기 V16이 옛 제목에서 새 제목을 찾아간다).
  - `_verify_kp_or-regional-spinal.py`는 정본의 title도 메모리에서 바꿔 끼워야 한다(verify_one_theme도 제목으로 찾음).
- 상황 12의 skills에도 `예방 안내`가 있다. 요청서에 없던 값이라 바꾸지 않는다(메인 세션이 「정할 것」에 올린다).
- persona.sub·name·gender·mood·ageRange는 바꾸지 않는다.

## 두 주제 공통 — 새 tagline과 지금 오답을 다시 대조한다
새 tagline 22개를 **지금 base의** 같은 상황 distractorsKo·빈칸 보기·decoy·swap·slider·context 보기, order 첫 줄과 나란히 놓고 다시 본다. 새 tagline이 이미 말한 처치·물건·상황을 오답이 말해 정답이 둘이 되거나, 학습자의 첫 줄이 되풀이하면 lesson 파일의 그 값을 고친다. 다음 네 줄은 두 주제에 함께 쓰는 선이다.
1. 학습자의 첫 문장과 order 첫 줄은 tagline의 상황 서술을 되풀이하지 않는다.
2. 요청에 「하고 있다·준비됐다」로 답하는 것은 되풀이가 아니다.
3. 마취과의 약·처치를 「준비됐다」고 하는 말은 요청이 있을 때만 둔다. 후두마스크 같은 기구 준비는 간호사의 일이다.
4. 진단이나 실패 선언은 상대의 말이다. 학습자 문장이 그것을 먼저 말하면 학습자 문장을 고친다. keyPhrase라면 고치지 말고 적어 돌려준다.

## 새 문장·다시 자른 문장의 v46 필드 기준(검토 B를 거치지 않으므로 메인 세션과 독립 리뷰가 다시 판정한다)
- **판정 기준은 두 주제의 검토 B 목록(`../icu-or-rest/or/fix-<주제>-B.md`)의 「판정 기준」 절이다.** 먼저 읽고 같은 기준으로 쓴다.
- blank: ko 없이도 정답이 하나여야 하고, 정답 칸은 base 자리에 둔다. 오답은 수술실에서 쓰는 낱말이지만 그 자리에서는 분명히 틀린 말로 쓴다(동떨어진 말·관사로 걸러지는 말 ✕). 넣어 읽으면 그럴듯한 다른 지시·보고·확인 대상이 되는 낱말도 ✕.
- decoy: chunks와 en에 없어야 하고, 새 chunks의 어느 자리에 끼워도 ko에 맞는 다른 문장이나 위험한 지시가 되면 안 된다. 새 조각 모양과 같은 자리·같은 모양인지 본다. 장면과 동떨어진 decoy는 OR 전 주제 일괄 정비로 넘기니 이번에 새로 쓰는 것만 장면에 맞춘다.
- distractorsKo
  - V20 길이 규칙을 지키고, 하나는 정답 길이 이하로 쓴다. 오답 어미는 정답과 같은 격식으로 쓴다.
  - 확인·위기 문장은 「안전 우선, 하나는 같은 모양」을 따른다.
  - 모양 단서 표지(「~려고」 「~도록·~게」 「~수 있어요」, 관형절 「~할 X를」, 「먼저」, 「~기 전에」)를 base보다 늘리지 않는다.
  - 질문 꼴 새 keyPhrase(induction K4~K6, regional K7·K9·K16)의 오답이 질문을 지시·통보로 바꾸거나 결정 대상을 다른 사람으로 바꾸지 않게 한다. 오답 하나는 질문 꼴을 목표로 한다.
  - 쓰면 안 되는 것
    - induction: 흡인기·장비 확인을 빼거나 미루는 말, 약 이름·산소 농도·튜브 깊이·방향을 바꾸는 말, 위기(15~20)에서 도움·카트·키트를 늦추는 말, 간호사가 약·기도 계획·산소 설정·진단을 혼자 정하는 말
    - regional: 증상 알리기를 빼거나 다시 재 보기로 바꾸는 말, 부위·좌우·확인 방식을 바꾸는 말, 위기(15~19)에서 처치·도움·장비를 늦추는 말, 간호사가 블록 레벨·승압제·아트로핀·지질 유제·항경련제·전신마취 전환을 혼자 정하는 말, 환자에게 확인 전 안심이나 지킬 수 없는 약속을 하는 말
    - 공통: 대화 상대를 그 사람 앞에서 3인칭으로 부르는 말, 출처를 모르는 새 임상 사실·수치
- 되풀이 상한: 오답에만 나오는 어간은 5회 이하(W19), 빈칸 낱말은 3회 이하(W18).
- YAML에 `on`·`off`·`yes`·`no` 같은 낱말은 따옴표로 쓴다. 끝나면 목록 필드에 불리언·문자열 `True`가 없는지 찾는다.
- 바뀌는 상황의 nuance와 order는 전부 읽는다. check()는 옛 문자열만 잡는다.

## 검증과 그 뒤 순서
1. kp 스크립트를 실행한다. check()가 통과해야 한다.
2. _verify_kp를 실행한다. 위반 0·경고 0이어야 하고, 바꿔 끼운 KP가 induction 5/5·regional 18/18 잡혀야 한다.
3. kpcheck를 돌린다. 고친 in-json 기준으로 63/63이어야 한다.
4. base와 결과를 비교한다. KP en 변경은 정확히 5·18이어야 하고, KP chunks 변경은 그 문장들과 재절단 문장(19·8)뿐이어야 한다.
5. 메인 세션이 새 23문장의 blank·decoy·distractorsKo와 재절단 문장의 decoy를 직접 판정한다.
6. **독립 리뷰 입력을 먼저 만든다**(정본을 바꾸기 전 값과 seed 파일을 읽는다). 그다음 정본 or.yaml에 `_apply_canon.py kp`와 `_apply_canon.py seed`를 적용한다.
7. 결과를 `merge/`에 둔다. 그다음 worktree의 tools에서 차례로 돌린다(메인 체크아웃 경로 금지).
   - `merge_dept_lessons.py or wip/kp-2026-12-22/merge --replace`(title이 먼저 적용돼 있어야 한다)
   - changes를 `changes/or/`로 복사한다. kp-2026-12-22 산출물을 쓰고, icu-or-rest 사본은 쓰지 않는다.
   - `go run ./cmd/gencontent`(`scenarios/gen-or.yaml`의 제목·tagline도 다시 만들어짐 — diff로 확인)
   - `verify_lesson_content.py --dept or --baseline HEAD --changes changes/or`와 `--baseline origin/master`: 둘 다 위반 0이어야 한다.
   - `go test ./...`, 아이콘 테스트
8. 작성자와 다른 모델(Fable)로 독립 리뷰한다(상황 0~10·11~20 나눔). 범위는 검토 B를 거치지 않은 값, 바뀐 keyPhrase, seed가 바뀐 상황의 문장·order 전부, 검토 B가 새로 쓴 사실 오답, 작업 세션이 정한 값과 메인 세션 값(HANDOFF), 출처를 확인하지 않은 사실문 오답 13개다. 그다음 README 묶음 14 기록(남은 OR 5주제)을 남기고 PR #52를 결과 검토로 넘긴다.
