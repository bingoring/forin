# kp-2026-12-07 — OR 묶음 12 keyPhrase·seed 교체

2026-12-07 오너 결정: 요청서 `../icu-or-rest/prompts/batch12/owner-decisions.md`(bf02282b)의 결정 1~6 권고 전부 **「권고대로」**(중재자 경유).
근거와 대안 원문: `../icu-or-rest/or/fix-or-position-injury-A.md` §5-1·§9·§10, `../icu-or-rest/or/fix-or-positioning-A.md` §9·§10.
seed 기준: DECISIONS 2026-12-03(tagline이 학습자 대사와 겹치면 keyPhrase는 두고 seed를 고친다)·2026-12-04(persona만 바꾸는 상황도 tagline을 새 상대가 할 수 있는 말로, 학습자가 이어서 묻거나 확인할 내용을 상대가 먼저 말하지 않게).

## 폴더
- `kp_common.py`: kp-2026-12-04 사본이다. 머리말과 MARK만 묶음 12로 바꿨다.
- `_apply_canon.py`: kp-2026-12-04 사본이다. THEMES와 머리말만 묶음 12로 바꿨다. 메인 세션이 정본에 keyPhrase(`kp`)와 seed(`seed`)를 적용할 때 쓴다. 정본 persona는 한 줄 인라인 꼴(`persona: { name: …, sub: 순회간호사, … }`)이다.
- `or/base-<주제>.yaml`, `or/in-<주제>.json`, `or/changes-<주제>.yaml`: `wip/icu-or-rest/or/`의 Sonnet 수정 결과(position-injury a0a0aac5, positioning ee905d5e)를 복사했다.
- 만들 것:
  - `or/kp_<주제>.py`: base를 읽어 `or/<주제>.yaml`을 쓰는 스크립트
  - `or/_verify_kp_<주제>.py`: 정본 keyPhrases를 메모리에서 바꿔 끼워 verify_one_theme를 돌리는 스크립트
  - `or/_diff_kp_<주제>.py`: base와 결과를 비교하는 스크립트
  - `or/seed-<주제>.yaml`: 메인 세션이 정본에 적용할 seed 변경 목록(situation·field·old·new)
  - `merge/<주제>.yaml`: 정본에 합칠 결과(메인 세션이 둔다)
- 본보기는 `../kp-2026-12-04/or/`의 `kp_or-latex-allergy.py`·`_verify_kp_or-latex-allergy.py`·`_diff_kp_or-latex-allergy.py`·`seed-or-latex-allergy.yaml`(keyPhrase en과 seed를 함께 바꾼 주제)과 `kp_or-surgical-fire.py`(persona.sub를 여러 상황에서 바꾼 주제)다. **TOOLS와 sys.path는 이 worktree의 tools 경로(`/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools`)로 바꾼다.** 본보기에는 묶음 11 worktree 경로(`2-9-or-batch11-506e72`)가 들어 있다.
- 정본 `server/content/nurse/topics/or.yaml`의 keyPhrases·persona·tagline·brief·goals는 메인 세션이 고친다. 에이전트는 lesson 파일(`or/<주제>.yaml`)과 `or/in-<주제>.json`만 고치고, 정본에 바꿀 목록(seed 파일)을 돌려준다.
- 수정 단계에서 문장·order·nuance·words가 이미 바뀌었다(예: position-injury 0.3 `I'll keep both palms turned up on the arm boards.`, 7.4 `…at the next pause.`, positioning 9.4 `Let's make sure his arms are secured at his sides before we tilt.`, 15.4 `Let's tell the surgeon…`, 16.5 `Once you give the okay, we'll lower his legs together.`, 17.5 `…on your call.`, 20.3·20.5 `on the count`). **검토 A가 적은 옛 값이 아니라 지금 base의 값을 기준으로** 바꾼다.

## or-position-injury

en을 바꾸는 keyPhrase는 정확히 4개다(검토 A §9-2). 대안 chunks는 검토자가 V5·V8·V9 함수로 확인했다.
- K1 0.0 `Keep the forearms supinated to protect the ulnar nerve.` → `On arm boards, keep the forearms supinated to protect the ulnar nerve.`
  - chunks `["On arm boards,", "keep the forearms supinated", "to protect", "the ulnar nerve", "."]` · words `[w-board, w-forearm, w-supinate, w-protect, w-ulnar, w-nerve]`(은행에 없는 id는 빼고 V2·V3 확인) · ko `팔 받침대 위에서는 척골신경을 보호하도록 아래팔을 뒤침 자세로 두세요.`
  - 연쇄: w-protect·w-ulnar·w-nerve의 example이 0.0이면 exKo를 새 ko로. W15: w-forearm example `Keep the forearm supinated.`·w-supinate example `Supinate the forearm to protect the nerve.`를 새 0.0과 그 ko로.
- K2 15.1 `Some positioning-related numbness can happen and often improves.` → `I can't say yet what's causing the numbness.`
  - chunks `["I can't say yet", "what's causing", "the numbness", "."]` · words `[w-numbness]` · ko `아직은 저림의 원인을 말씀드릴 수 없어요.`
  - 연쇄: w-numbness exKo. **W7: w-improve를 word-remove하고 swap 15 `words`에서도 뺀다.** 지금 15.1 오답1(「…의사가 살펴볼 거예요」 꼴)은 새 정답과 뜻이 겹치니 새 문장에 맞춰 다시 쓴다. 15.2 `I'll document this and have the team evaluate it.`로 이어지는지 본다. 오답이 원인·호전을 단정하는 말이면 swap 15가 오답으로 가르치는 말과 같아지니 쓰지 않는다(환자에게 하는 잘못된 안심).
- K3 18.2 `Let's send a CK and notify the team.` → `Let's notify the team and ask whether to send a CK.`
  - chunks `["Let's notify", "the team", "and ask whether", "to send a CK", "."]` · words `[w-notify, w-team, w-send, w-ck]` · ko `팀에 알리고 CK 검사를 보낼지 물어볼게요.`
  - 연쇄: w-send·w-ck·w-notify의 example이 18.2이면 exKo. seed 18 goals 2(아래). 오답이 「혼자 보낸다」 「교대까지 미룬다」 꼴이면 swap 18의 오답과 같은 기준이 되므로 그 꼴은 오답으로 써도 되지만, 보고를 늦추는 말은 쓰지 않는다. order 18 줄 3 `We'll follow his orders for labs and fluids.`은 그대로 맞는다.
- K4 19.1 `After eight hours we check every pressure point.` → `After a long case like this, we check every pressure point.`
  - chunks `["After a long case", "like this,", "we check", "every pressure point", "."]` · words `[w-check, w-pressure, w-point]` · ko `이렇게 긴 수술 뒤에는 압력점을 전부 확인해요.`
  - 연쇄: w-eight는 수정 단계에서 이미 지웠다. KO3는 할 일이 없다.

keyPhrase chunks만 다시 자르는 문장(검토 A §9-3, 10문장과 (약) 2문장). 먼저 지금 base의 en과 join_chunks가 같은지 본다.
- 0.2 `["Make sure", "the arm", "isn't pressing", "against the rail", "."]`
- 2.1 `["Heels, elbows,", "sacrum,", "and back of the head", "."]`
- 3.2 `["Nothing", "should rest", "against the eyes", "."]`
- 4.0 `["Let me", "make sure", "the ear", "isn't folded under", "."]`
- 4.2 `["Nothing", "on the face", "is being pinched", "."]`
- 11.0 `["This patient is thin,", "so bony prominences", "are", "at higher risk", "."]`
- 12.0 `["She's diabetic", "with", "compromised circulation", "."]`
- 17.1 `["Pain", "is out of proportion", "to the exam", "."]`
- 18.0 `["The urine", "is dark,", "tea-colored", "."]`
- 19.2 `["Document findings", "before", "we hand off", "."]`
- (약) 13.2 `["I'll recheck", "perfusion", "periodically", "."]`
- (약) 17.2 `["We need", "to escalate this", "immediately", "."]`

손대지 않는 것: 위 4문장 말고 keyPhrase en 전부(7.0·3.0·2.2·5.0~5.2·6.0·10.0·13.0·13.1·14.0~14.2·16.0~16.2·17.0·18.0·18.1 포함).

seed(메인 세션이 정본에서 고침, 값은 검토 A §9-1 표). **선택 A: 상대를 같은 직군의 신규 간호사로 좁힌다.** name·ageRange·gender·mood는 그대로 둔다.
- 0~14: persona.sub `순회간호사` → `신규 순회간호사`, personality `성실하지만 경험이 적음`, speakingStyle은 표의 상황별 값, tagline은 표의 값.
- 17~20: persona.sub `회복실간호사` → `신규 회복실간호사`(정본에 없던 새 값), personality·speakingStyle·tagline은 표의 값(17·18 mood `anxious`, 19·20 `neutral` 그대로).
- 0: tagline `I'm putting the arms out on the boards now — anything I should watch for?`(팔 받침대 장면, 수정 단계의 0.3과 같은 장면).
- 3(약): brief `각막 손상을 막도록 눈 보호 상태를 확인하세요.` · goals `['각막 보호 조치를 확인한다', '안구 압박을 예방한다']`(지금 goals 개수와 같은지 확인).
- 18: goals 2 `검사와 보고를 신속히 진행한다` → `소견을 신속히 보고하고 검사 여부를 확인한다`(K3 연쇄).
- 19: tagline은 K4를 받은 쪽 값 `He just came out of that long case — where do we start?`.
- 그대로: 15(환자), 16(환자, tagline도 그대로 — 검토 A ✓).
- 14는 집도의로 바꾸지 않는다(14.1 `I'll clear it with the surgeon first.`가 집도의를 3인칭으로 부름).
- 에이전트 확인: seed가 바뀌는 19상황(0~14·17~20)의 nuance(context 장면의 who·en·why, swap who·note, slider cue·why), order 4줄과 why, 문장 why·오답을 **모두 읽고**, 새 상대(경험이 적어 묻는 동료)와 거꾸로 말하는 곳을 고친다(lesson 파일만). 예: 상대를 경험 많은 동료로 전제하는 말, 상대가 이미 말한 것을 학습자가 되묻는 꼴, 새 tagline의 질문에 order 첫 줄이 응답으로 이어지지 않는 곳.

## or-positioning

en을 바꾸는 keyPhrase는 정확히 6개다(검토 A §9-2).
- K1 2.1 `Palm up, so the arm is in a neutral position.` → `Palm up, with the arm in neutral alignment.`
  - chunks `["Palm up,", "with the arm", "in neutral alignment", "."]` · words `[w-palm, w-arm, w-neutral, w-alignment]` · ko `손바닥은 위로, 팔은 중립 정렬로 두세요.`
  - 연쇄: w-palm example·exKo → 새 2.1(지금 example이 2.1일 때). 2.1에서 w-position이 빠지고 w-alignment가 들어간다(둘 다 다른 문장에 있음, V3 확인). order 2 줄 2 → `Keep it palm up, with the arm in neutral alignment.` · ko `손바닥은 위로, 팔은 중립 정렬로 두세요`. seed 2 goals[1](아래).
- K2 9.2 `Watch his shoulders — no pressure on the braces.` → `Watch his shoulders — he shouldn't slide toward the head.`
  - chunks `["Watch his shoulders", "—", "he shouldn't slide", "toward the head", "."]` · words `[w-watch, w-shoulder, w-slide]` · ko `어깨를 살피세요 — 머리 쪽으로 미끄러지면 안 돼요.`
  - 연쇄: **w-brace가 어느 문장(문장 en·order·nuance)에도 남지 않으면 word-remove**(W19, 수정 단계에서 9.4·slider 9·context 9·swap 9의 지지대는 이미 뺌). W9(w-frame·w-brace 같은 ko)는 이것으로 풀린다. order 9 줄 3 → `As we tilt, watch his shoulders — he shouldn't slide toward the head.` · ko `기울이는 동안 어깨를 살피세요 — 머리 쪽으로 미끄러지면 안 돼요`. slider 9 why 끝 문장(어깨 지지대는 권장되지 않는다)은 이제 keyPhrase와 맞으니 둔다. 9.2 오답에 지지대 문장이 남았으면 새로 쓴다.
- K3 15.2 `I'll grab fluids and let anesthesia know.` → `Do you want me to grab some fluids?`
  - chunks `["Do you want me", "to grab", "some fluids", "?"]` · words `[w-grab, w-fluid]` · ko `제가 수액을 가져올까요?`
  - 연쇄: w-grab·w-fluid example·exKo → 새 15.2(지금 example이 15.2일 때). **w-anesthesia가 어느 문장에도 남지 않으면 word-remove**(W19, swap 15 words에서는 수정 단계가 이미 뺌). why의 「말투 연습으로만」 단서를 지운다.
- K4 16.2 `I'm concerned about compartment syndrome — let's lower the legs.` → `I'm concerned about compartment syndrome — can we lower the legs?`
  - chunks `["I'm concerned", "about compartment syndrome", "— can we lower", "the legs", "?"]` · words 그대로 `[w-concern, w-compartment, w-syndrome, w-lower, w-leg]` · ko `구획증후군이 걱정돼요 — 다리를 낮춰도 될까요?`
  - 연쇄: w-concern·w-compartment·w-syndrome·w-lower의 example이 16.2이면 exKo. 수정 단계의 16.5 `Once you give the okay, we'll lower his legs together.`가 이 질문의 답을 받은 뒤의 말로 이어지는지 본다.
- K5 17.2 `Be ready to turn him supine if we lose the airway.` → `Should we get ready to turn him supine if we lose the airway?`
  - chunks `["Should we get ready", "to turn him supine", "if we lose", "the airway", "?"]` · words 그대로 `[w-ready, w-turn, w-supine, w-lose, w-airway]` · ko `기도를 잃으면 앙와위로 돌릴 준비를 할까요?`
  - 연쇄: w-lose example이 17.2이면 exKo. why의 「말투 연습으로만」 단서를 지운다. 17.5 `…on your call.`과 겹치지 않는지 본다.
- K6 20.2 `Move only on my count.` → `Move only on the count.`
  - chunks `["Move", "only", "on the count", "."]` · words `[w-move, w-count]` · ko `구령에 맞춰서만 움직이세요.`
  - 연쇄: order 20 줄 3 → `Everyone ready? Move only on the count.` · ko `다들 준비됐나요? 구령에 맞춰서만 움직이세요`. 20.3·20.5는 수정 단계에서 이미 `on the count`다.

keyPhrase chunks만 다시 자르는 문장(검토 A §9-3, 12문장과 (약) 2문장. K1·K3을 유지할 때만 쓰는 2.1·15.2는 쓰지 않는다).
- 0.0 `["Let's make sure", "his spine", "is in", "neutral alignment", "."]`
- 1.0 `["The safety strap", "goes", "about two inches", "above the knees", "."]`
- 4.2 `["Everyone ready", "before", "we roll", "?"]`
- 6.1 `["We need", "enough hands", "before", "we flip him prone", "."]`
- 9.1 `["Confirm", "he's secured", "before", "we tilt the table down", "."]`
- 12.0 `["Let's", "pad", "every bony prominence", "."]`
- 13.0 `["Keep", "the joints", "in a natural, neutral range", "."]`
- 13.2 `["Support", "the limb", "so it doesn't hang", "."]`
- 14.0 `["It's been a while", "—", "let's reassess", "the pressure points", "."]`
- 14.2 `["I'll", "document", "the position check", "."]`
- 18.1 `["Don't move", "until", "we all have", "a firm hold", "."]`
- 18.2 `["Lock the bed", "and the table", "before", "we transfer", "."]`
- (약) 6.2 `["Protect", "the face and eyes", "with proper padding", "."]`
- (약) 17.0 `["The airway", "looks displaced", "and his sats", "are falling", "."]`

손대지 않는 것: 위 6문장 말고 keyPhrase en 전부(4.0·8.0·11.0·15.1 유지(약), 1.0~1.2·3.0~3.2·6.2·13.0~13.2·17.1·19.1·20.1 포함).

seed(메인 세션이 정본에서 고침, 값은 검토 A §9-1 표). **persona.sub·name·ageRange·gender·mood는 21상황 모두 그대로 둔다.**
- tagline 21개 모두 표의 제안 값으로 바꾼다.
- speakingStyle 13곳(4·5·8·9·10·11·12·13·14·16·18·19·20), personality 2곳(4 `협조적`, 16 `수술에 몰두함`)을 표의 값으로.
- goals: 2[1] `손바닥을 위로 두고 팔과 손목을 곧게 맞춰 신경을 보호한다`(K1 연쇄), 9[1] `팔을 몸 옆에 고정하고 머리 쪽으로 밀리지 않는지 살핀다`, 16[1] `다리를 낮출지 집도의와 정하고 팀에 알린다`.
- brief(약): 3 `발꿈치의 압력을 완화하도록 패딩하세요.` → `발꿈치를 띄워 압력을 없애세요.`
- 7·18은 상대가 틀린 쪽(한 다리씩, 그냥 옮기기)을 제안하는 tagline이다. 학습자의 첫 keyPhrase가 그것을 바로잡는 말로 이어지는지 본다.
- 에이전트 확인: tagline이 바뀌는 21상황 전부의 nuance(context 장면의 who·en·why, swap who·note, slider cue·why), order 4줄과 why, 문장 why·오답을 **모두 읽고**, 새 tagline과 거꾸로 말하거나 새 tagline이 이미 말한 것을 학습자가 되풀이하는 곳, 대화 상대를 그 사람 앞에서 3인칭으로 부르는 곳(마취과 의사 6·13·15·17·19 앞에서 「마취과」, 외과 의사 16 앞에서 「집도의」, 정형외과 의사 20, 이송 담당 18)을 고친다(lesson 파일만). 수정 단계의 15.4 `Let's tell the surgeon…`은 상대가 마취과 의사라 맞다.

## 새 문장·다시 자른 문장의 v46 필드 기준(검토 B를 거치지 않으므로 메인 세션과 독립 리뷰가 다시 판정한다)
- blank: ko 없이도 정답이 하나여야 하고, 정답 칸은 base 자리에 둔다(주제의 빈칸 정답 칸 분포를 지킨다: position-injury 26·26·26·27, positioning 31·31·31·31). 빈칸 오답은 같은 분야에서 틀린 말로(동떨어진 말·관사로 걸러지는 말 ✕), 넣어 읽으면 위험한 지시가 되지 않게.
- decoy: chunks와 en에 없어야 하고, 새 chunks의 어느 자리에 끼워도 ko에 맞는 다른 문장이 되면 안 된다. 위기 장면에서 처치를 대신하는 조립이 되어도 안 된다. chunks를 다시 자른 문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지 다시 본다. decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 않는다.
- distractorsKo
  - V20 길이 규칙을 지키고, 하나는 정답 길이 이하로 쓴다.
  - 확인·위기 문장은 「안전 우선, 하나는 같은 모양」을 따른다. 오답 어미는 정답과 같은 격식(해요체·합쇼체)으로 쓰고, 오답에만 나오는 어미·표지(합쇼체, `~답니다`·`~랍니다`)를 만들지 않는다.
  - **단계 표지를 늘리지 않는다.** position-injury는 「~려고」 「~기 전에」 같은 단계 표지가 오답에만 약 40칸, positioning은 「~았/었으면」 「~고 나면」 「~뒤에」 조건·때 절 표지가 오답에 26칸 있다. 「~할 X부터 모을·부를·챙길」 꼴(positioning 검토 B가 62칸에서 3칸으로 줄임)과 「~는지 물어볼게요」로 확인을 남에게 넘기는 꼴(확인 주체 바꾸기)은 쓰지 않는다.
  - 질문 꼴 새 keyPhrase(positioning K3·K4·K5, position-injury K3)는 오답이 질문을 지시·통보로 바꾸거나(간호사가 수액·다리 내리기·체위 전환·검사를 정함), 결정 대상을 다른 사람으로 바꾸는 말이 되지 않게 한다. 오답 하나는 정답과 같은 모양(질문 꼴)을 목표로 한다.
  - position-injury: 확인 대상(신경 부위·압력점·눈·귀·코·맥박·피부 온도)·방향(팔 받침대 위 뒤침 ↔ 몸에 붙인 팔)을 바꾸는 오답, 환자(15)에게 원인·호전을 단정하는 오답, 16~18의 보고·호출을 늦추는 오답, 간호사가 검사를 혼자 보내는 오답을 쓰지 않는다.
  - positioning: 어깨 지지대를 쓰게 하는 오답, 방향을 뒤집는 오답(외전 90도 미만 ↔ 넘게, 손바닥 위 ↔ 아래), 구령을 두 사람이 맡게 하는 오답, 위기(15~20)에서 호출·처치·중립 복귀를 늦추는 오답을 쓰지 않는다.
  - 호출·보고 대상, 확인 대상을 바꾸는 오답은 쓰지 않는다. 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않는다(새 persona 기준).
- 되풀이 상한: 오답에만 나오는 어간은 5회 이하. W18·W19에도 걸리지 않게 한다.
- 바뀌는 상황의 nuance와 order는 전부 읽는다. check()는 옛 문자열만 잡는다.

## 검증과 그 뒤 순서
1. kp 스크립트를 실행한다. check()가 통과해야 한다.
2. _verify_kp를 실행한다. 위반 0·경고 0이어야 하고, 바꿔 끼운 KP가 position-injury 4/4·positioning 6/6 잡혀야 한다.
3. kpcheck를 돌린다. 고친 in-json 기준으로 63/63이어야 한다.
4. base와 결과를 비교한다. KP en 변경은 정확히 position-injury 4·positioning 6이어야 하고, KP chunks 변경은 그 문장들과 재절단 문장(position-injury 12·positioning 14)뿐이어야 한다.
5. 메인 세션이 새 10문장의 blank·decoy·distractorsKo와 재절단 문장의 decoy를 직접 판정한다.
6. **독립 리뷰 입력을 먼저 만든다**(keyPhrases는 in-json에서, seed는 정본을 바꾸기 전 값과 seed 파일에서 읽는다 — 묶음 11 인계). 그다음 정본 or.yaml에 `_apply_canon.py kp`와 `_apply_canon.py seed`를 적용한다.
7. 결과를 `merge/`에 둔다. 그다음 worktree의 tools에서 차례로 돌린다(메인 체크아웃 경로 금지).
   - `merge_dept_lessons.py or wip/kp-2026-12-07/merge --replace`
   - changes를 `changes/or/`로 복사한다. **kp-2026-12-07 산출물을 쓰고, icu-or-rest 사본은 쓰지 않는다.**
   - `go run ./cmd/gencontent`(롤플레이 시나리오 `scenarios/gen-or.yaml`의 persona·tagline도 다시 만들어짐 — diff로 확인)
   - `verify_lesson_content.py --dept or --baseline HEAD --changes changes/or`(정본 커밋 전)와 `--baseline origin/master`: 둘 다 위반 0이어야 한다.
   - `go test ./...`, 아이콘 테스트
8. README 묶음 12 기록(표 형식, 남은 OR 9주제)을 남긴다. 검토 B를 거치지 않은 값, **바뀐 keyPhrase와 seed(tagline·persona)가 바뀐 상황의 문장·order 전부**, 검토 B가 새로 쓴 사실 오답을 작성자와 다른 모델(Fable)로 독립 리뷰한 뒤 PR #50을 결과 검토로 넘긴다.
