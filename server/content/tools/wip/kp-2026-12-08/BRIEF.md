# kp-2026-12-08 — OR 묶음 13 keyPhrase·seed 교체

2026-12-08 오너 결정: 요청서 `../icu-or-rest/prompts/batch13/owner-decisions.md`(e8cf6a84)의 결정 1~6 권고 전부 **「권고대로」**(중재자 경유).
근거와 대안 원문: `../icu-or-rest/or/fix-or-esu-grounding-A.md` §9·§10, `../icu-or-rest/or/fix-or-hypothermia-A.md` §9·§10.
seed 기준: DECISIONS 2026-12-03(tagline이 학습자 대사와 겹치면 keyPhrase는 두고 seed를 고친다)·2026-12-04(persona만 바꾸는 상황도 tagline을 새 상대가 할 수 있는 말로, 학습자가 이어서 묻거나 확인할 내용을 상대가 먼저 말하지 않게).

## 폴더
- `kp_common.py`: kp-2026-12-07 사본이다. 머리말과 MARK만 묶음 13으로 바꿨다.
- `_apply_canon.py`: kp-2026-12-07 사본이다. THEMES와 머리말만 묶음 13으로 바꿨다. 메인 세션이 정본에 keyPhrase(`kp`)와 seed(`seed`)를 적용할 때 쓴다. 정본 persona는 한 줄 인라인 꼴(`persona: { name: …, sub: 순회간호사, … }`)이고, `persona.sub`도 field로 받는다.
- `_review_input.py`·`_b_authored.py`: kp-2026-12-07 사본(머리말만 바꿈). 독립 리뷰 입력과 검토 B가 쓴 사실문 오답 목록을 만든다.
- `or/base-<주제>.yaml`, `or/in-<주제>.json`, `or/changes-<주제>.yaml`: `wip/icu-or-rest/or/`의 Sonnet 수정 결과를 복사한다(메인 세션이 둔다).
- 만들 것:
  - `or/kp_<주제>.py`: base를 읽어 `or/<주제>.yaml`을 쓰는 스크립트
  - `or/_verify_kp_<주제>.py`: 정본 keyPhrases를 메모리에서 바꿔 끼워 verify_one_theme를 돌리는 스크립트
  - `or/_diff_kp_<주제>.py`: base와 결과를 비교하는 스크립트
  - `or/seed-<주제>.yaml`: 메인 세션이 정본에 적용할 seed 변경 목록(situation·field·old·new)
  - `merge/<주제>.yaml`: 정본에 합칠 결과(메인 세션이 둔다)
- 본보기는 `../kp-2026-12-07/or/`의 `kp_or-positioning.py`·`_verify_kp_or-positioning.py`·`_diff_kp_or-positioning.py`·`seed-or-positioning.yaml`(keyPhrase en과 tagline 21개를 함께 바꾼 주제)과 `../kp-2026-12-04/or/kp_or-surgical-fire.py`(persona.sub를 바꾼 주제)다. **TOOLS와 sys.path는 이 worktree의 tools 경로(`/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content/tools`)로 바꾼다.** 본보기에는 묶음 11·12 worktree 경로(`2-9-or-batch11-506e72`, `2-9-or-batch12-bf1f2b`)가 들어 있다.
- 정본 `server/content/nurse/topics/or.yaml`의 keyPhrases·persona·tagline·brief·goals는 메인 세션이 고친다. 에이전트는 lesson 파일(`or/<주제>.yaml`)과 `or/in-<주제>.json`만 고치고, 정본에 바꿀 목록(seed 파일)을 돌려준다.
- 수정 단계에서 문장·order·nuance·words가 이미 바뀌었다(검토 A·B 목록 반영). **검토 A가 적은 옛 값이 아니라 지금 base의 값을 기준으로** 바꾼다.

## or-esu-grounding

en을 바꾸는 keyPhrase는 정확히 6개다(검토 A §9-2). 새 en·chunks·words·ko는 아래 값 그대로 쓴다(검토 A가 V5·V8·V9·word_appears를 확인함). 새로 붙는 단어는 모두 주제 은행에 이미 있다.
- K1 8.1 `Bump up the suction so we capture the plume.` → `I'll bump up the suction so we capture the plume.`
  - chunks `["I'll bump up", "the suction", "so we capture", "the plume", "."]` · words 그대로 `[w-bump, w-suction, w-capture, w-plume]` · ko `연기를 잡도록 흡입력을 올릴게요.`
  - 연쇄: w-bump·w-suction·w-capture example·exKo(지금 example이 8.1일 때). order 8 줄 4 → `With the nozzle there, I'll bump up the suction to capture the rest.`
- K2 9.0 `An adult pad on a child concentrates the current.` → `An adult pad that doesn't fit a child can concentrate the current.`
  - chunks `["An adult pad", "that doesn't fit", "a child", "can concentrate", "the current", "."]` · words `[w-adult, w-pad, w-fit, w-child, w-concentrate, w-current]`(w-fit 추가) · ko `아이에게 맞지 않는 성인용 패드는 전류를 한곳에 모을 수 있습니다.`
  - 연쇄: w-adult·w-child example·exKo. slider 9 why·context 9의 기전 문구는 수정 단계가 이미 고쳤는지 base에서 확인한다(검토 A N7·C2).
- K3 16.1 `Switch to bipolar or use short bursts.` → `Can we switch to bipolar or use short bursts?`
  - chunks `["Can we switch", "to bipolar", "or use", "short bursts", "?"]` · words 그대로 `[w-switch, w-bipolar, w-short, w-burst]` · ko `양극으로 바꾸거나 짧게 끊어 쓸 수 있을까요?`
  - 연쇄: w-short·w-burst example·exKo. order 16 줄 4 → `Until then, can we switch to bipolar or use short bursts?`(수정 단계가 order 16을 이미 바꿨으면 그 값 위에서).
- K4 17.1 `Turn down the oxygen and remove the fuel source.` → `I'll ask anesthesia to turn down the oxygen — remove the fuel source.`
  - chunks `["I'll ask anesthesia", "to turn down", "the oxygen", "— remove", "the fuel source", "."]` · words `[w-anesthesia, w-turn, w-oxygen, w-remove, w-fuel, w-source]`(w-anesthesia 추가) · ko `마취과에 산소를 줄여 달라고 할게요 — 인화물을 치워 주세요.`
  - 연쇄: w-oxygen·w-remove·w-fuel example·exKo. order 17 줄 2. 상대는 스크럽테크라 `anesthesia` 3인칭이 맞다.
- K5 17.2 `Get the fire extinguisher and saline ready.` → `Have saline ready — I'll grab the fire extinguisher.`
  - chunks `["Have saline ready", "—", "I'll grab", "the fire extinguisher", "."]` · words `[w-saline, w-ready, w-grab, w-fire, w-extinguisher]`(w-grab 추가) · ko `식염수를 준비해 두세요 — 소화기는 제가 가져올게요.`
  - 연쇄: w-extinguisher·w-saline example·exKo. order 17 줄 3 → `In case it ignites anyway, have saline ready — I'll grab the fire extinguisher.`
- K6 19.1 `We should suspend the ICD with a magnet or programming.` → `Should we suspend ICD therapy with a magnet or programming?`
  - chunks `["Should we suspend", "ICD therapy", "with a magnet", "or programming", "?"]` · words `[w-suspend, w-icd, w-therapy, w-magnet, w-programming]`(w-therapy 추가) · ko `자석이나 프로그래밍으로 ICD 치료 기능을 정지할까요?`
  - 연쇄: w-suspend·w-programming example·exKo. order 19 줄 2. slider 19 [2](`…therapy must be off before cautery.`)와 why는 이제 keyPhrase와 맞으니 둔다.
- 새 단어를 문장에 더하면 상황마다 서로 다른 단어 8개(V3)와 단어별 쓰임 수를 다시 확인한다.

keyPhrase chunks만 다시 자르는 문장(검토 A §9-3, 6문장과 (약) 7문장). 위 6문장은 새 chunks를 쓰므로 여기에 없다.
- 0.0 `["Pick a spot", "with good muscle,", "like", "the thigh", "."]`
- 9.2 `["Confirm", "full skin contact", "on smaller anatomy", "."]`
- 12.1 `["Check", "for a lifted edge", "or", "a loose cable", "."]`
- 15.2 `["We need", "photos,", "wound care,", "and an incident report", "."]`
- 19.0 `["Cautery", "could trigger", "an inappropriate ICD shock", "."]`
- 19.2 `["Keep", "external defib pads", "on and ready", "."]`
- (약) 1.1 `["I'll set it", "and", "read it back", "to you", "."]`
- (약) 3.2 `["Everything", "reads normal,", "we're good to go", "."]`
- (약) 5.2 `["Surgical smoke", "is", "a real inhalation hazard", "."]`
- (약) 7.0 `["Place the pad", "so", "current avoids", "the implant", "."]`
- (약) 7.1 `["Metal", "can concentrate", "the current", "and burn tissue", "."]`
- (약) 8.0 `["The evacuator nozzle", "needs", "to be", "right at the tip", "."]`
- (약) 14.2 `["If it shifted,", "we replace it,", "not", "press it back", "."]`

손대지 않는 것: 위 6문장 말고 keyPhrase en 전부.

seed(메인 세션이 정본에서 고침, 값은 검토 A §9-1 표의 「제안 값」 열).
- **상황 1은 선택 C:** persona.sub `순회간호사` → `집도의`, personality `바쁨`, speakingStyle `값을 짧게 말한다`, tagline `I'm ready to start — is the cautery set up?`. name·ageRange·gender·mood는 그대로. 뉘앙스 1(slider cue·swap who·context 맞는 장면)의 청자 `순회간호사`는 오너가 받은 권고대로 **그대로 둔다**. 상황 1의 문장·오답·order 줄에서 집도의를 그 사람 앞에서 3인칭으로 부르는 말(`the surgeon`, 「집도의와」 「집도의가」)이 남았으면 고친다(수정 단계가 1.3을 S2로 바꿈). order 1은 1.2·1.4가 집도의 값 복창 뒤에 오는지 본다.
- **나머지 20상황은 sub·name·ageRange·gender·mood를 그대로 둔다.** tagline 20개를 표의 제안 값으로 바꾼다(상황 9는 `get`이 들어간 값 `I'm about to get a grounding pad for her — anything I should know?`).
- speakingStyle: 표가 바꾸라고 적은 곳 전부(0·12는 그대로 둔다. 3은 `요청을 받아 함께 확인한다`). personality: 1(선택 C 값)·4 `손이 빠름`·8 `수술 보조에 집중함`.
- brief 11 → `집도의가 정한 mono·bipolar 모드를 확인하고 준비하세요.`, goals 11[0] → `집도의가 고른 모드를 확인하고 준비한다`, goals 15[1] → `상처 처치를 요청하고 사건을 보고한다`, goals 17[1] → `마취과에 산소 조절을 요청하고 인화물을 치운다`. 나머지 goals·brief는 그대로.
- 4·6·18은 상대가 틀린 쪽(수술포 위에 두기, 엉덩뼈 위에 붙이기, 출력 올리기)을 제안하는 tagline이다. 학습자의 첫 keyPhrase와 order 첫 줄이 그것을 바로잡는 말로 이어지는지 본다. 같은 상황 swap 오답(상대 제안에 따르는 말)은 계속 오답이다.
- 16은 상대 마취과 의사의 3인칭 `alert anesthesia`가 빠진다. 16·19에서 학습자 말·오답·order 줄이 마취과 의사를 3인칭으로 부르지 않는지 본다(16.2 `Anesthesia, …`는 호격이라 그대로).
- 3·12는 학습자가 부른 생체의공 담당자가 와서 묻는 장면이 된다. 3.0·3.1·12.1이 「무엇을 봐 달라」는 요청으로, 3.2·12.0이 학습자가 본 결과·알람 표시를 전하는 말로 읽히는지 본다.

## or-hypothermia

en을 바꾸는 keyPhrase는 정확히 3개다(검토 A §9-2). 12.2(K2)는 오너가 유지를 골랐다(ko는 수정 단계가 KO4로 고쳤다). 대안은 모두 지금 words를 그대로 쓴다.
- K1 5.2 `We'll keep you warm and comfortable during surgery.` → `We'll work to keep you warm and comfortable during surgery.`
  - chunks `["We'll work to", "keep you", "warm and comfortable", "during surgery", "."]` · words 그대로 `[w-keep, w-warm, w-comfortable, w-during, w-surgery]` · ko `수술 동안 따뜻하고 편안하시도록 힘쓸게요.`
  - 연쇄: order 5 줄 3 → `With that on, we'll work to keep you warm and comfortable during surgery.` · ko `그걸 덮고, 수술 동안 따뜻하게 해 드리려고 힘쓸게요`. w-comfortable·w-during·w-surgery example·exKo(지금 example이 5.2일 때). 상대는 환자(65세 여성)이니 오답에 결과 보장·지킬 수 없는 약속·노인을 아이 대하듯 하는 말을 쓰지 않는다.
- K3 15.0 `Her hypothermia is impairing coagulation.` → `Her hypothermia may be impairing coagulation.`
  - chunks `["Her hypothermia", "may be impairing", "coagulation", "."]` · words 그대로 `[w-hypothermia, w-impair, w-coagulation]` · ko `저체온 때문에 응고가 잘 안 되는 것일 수 있어요.`
  - 연쇄: order 15 줄 2 → `Her hypothermia may be impairing coagulation, so let's rewarm aggressively.` · ko `저체온 때문에 응고가 잘 안 될 수 있으니 적극적으로 재가온합시다`. w-impair·w-coagulation example·exKo. 오답이 원인을 단정하는 말이 되면 그 오답이 정답처럼 읽히는지 본다.
- K4 19.2 `Handle her gently — cold hearts are irritable.` → `I'll handle her gently — cold hearts are irritable.`
  - chunks `["I'll handle her", "gently", "— cold hearts are irritable", "."]` · words 그대로 `[w-handle, w-gentle, w-cold, w-heart, w-irritable]` · ko `부드럽게 다룰게요 — 차가운 심장은 과민하니까요.`
  - 연쇄: order 19 줄 4 → `As we do all that, I'll handle her gently — cold hearts are irritable.` · ko `그동안 부드럽게 다룰게요 — 차가운 심장은 과민하니까요`. w-handle·w-gentle·w-heart·w-irritable example·exKo. context 19(C1)는 수정 단계가 이미 고쳤다.

keyPhrase chunks만 다시 자르는 문장(검토 A §9-3, 11문장과 (약) 4문장. 12.2는 유지라 쓴다).
- 0.1 `["I'll watch", "for", "any downward trend", "."]`
- 1.2 `["I'll set it", "to", "the appropriate temperature", "."]`
- 2.1 `["Cold fluids", "drop", "the core temperature", "fast", "."]`
- 3.1 `["A warmer room", "reduces", "the patient's heat loss", "."]`
- 5.0 `["Let me check", "your temperature", "before", "we go in", "."]`
- 11.1 `["I'm", "escalating", "our warming measures", "."]`
- 12.2 `["Let's warm her", "before", "we go under", "."]`
- 14.0 `["Our target", "is", "to keep her", "above 36 degrees", "."]`
- 18.1 `["Let's look", "for", "an underlying cause", "."]`
- 18.2 `["We", "may need", "advanced rewarming methods", "."]`
- 19.0 `["She's", "at high risk", "for", "a hypothermic cardiac arrest", "."]`
- (약) 10.0 `["Let's", "warm", "all the blood products", "."]`
- (약) 12.0 `["Heat", "redistributes", "right after induction", "."]`
- (약) 14.1 `["Normothermia", "lowers", "infection and bleeding risk", "."]`
- (약) 0.2 `["Keeping her normothermic", "is", "the goal", "."]`

손대지 않는 것: 위 3문장 말고 keyPhrase en 전부(12.2 포함).

seed(메인 세션이 정본에서 고침, 값은 검토 A §9-1 표의 「제안 값」 열, 선택 B).
- **persona.sub·name·ageRange·gender는 21상황 모두 그대로 둔다**(14도 그대로). 5(환자)는 아무것도 바꾸지 않는다.
- tagline 20개(5 제외)를 표의 제안 값으로 바꾼다.
- speakingStyle 16곳(0·1·2·3·4·6·7·8·9·11·12·13·14·16·17·20), personality 7곳(0·3·6·9·11·12·14), mood 2곳(11·20 `worried` → `neutral`)을 표의 값으로.
- goals 18[1] → `마취과에 알려 원인 탐색과 상급 재가온을 함께 정한다`. brief 20 → `가온 중 체온이 높이 오르는 것을 인지하고, 마취과에 알리며 가온을 조정하세요.`, goals 20[0] → `가온 중 체온 상승을 인지하고 마취과에 알린다`(goals 20[1]은 그대로).
- 2·7은 상대가 데우지 않은 수액·세척액을 꺼내는 tagline이다. 학습자의 2.0·7.0(데우자)이 바로잡는 응답으로 이어지는지 본다. swap 2·7 오답(데우지 않고 쓰자)은 계속 오답이다.
- 20은 상대(순회간호사)의 원인 단정 `We overdid the warming`과 `cool her down`이 빠지고, 학습자가 마취과에 알리는 줄(order 20 줄 2 `I'm letting anesthesia know right now.`)이 들어간다. 20의 오답이 가온 끄기·치우기를 틀렸다고 가르치면 정답이 둘이다(검토 A N5, 수정 단계가 고쳤는지 확인).
- 상대가 마취과 의사인 10·12·15·16·18·19에서 학습자 말·오답·order 줄이 「마취과에」 `anesthesia`를 3인칭으로 쓰지 않는지 본다.

## 두 주제 공통 — tagline을 고친 뒤의 오답과 다시 대조한다
두 검토 A는 제안 tagline을 **검토 B 전의** 오답·빈칸·decoy와 대조했다. 검토 B와 수정 단계가 오답을 많이 바꿨으므로, 새 tagline 41개(esu 21·hypothermia 20)를 **지금 base의** 같은 상황 distractorsKo·빈칸 보기·decoy·swap·slider 보기와 나란히 놓고 다시 본다. 새 tagline이 이미 말한 처치·물건을 오답이나 빈칸이 말해 정답이 둘이 되면 그 오답·빈칸을 고친다(묶음 11 latex 15.4, 묶음 12 positioning 15.2 전례).

## 새 문장·다시 자른 문장의 v46 필드 기준(검토 B를 거치지 않으므로 메인 세션과 독립 리뷰가 다시 판정한다)
- blank: ko 없이도 정답이 하나여야 하고, 정답 칸은 base 자리에 둔다(주제의 빈칸 정답 칸 분포를 base보다 몰리게 하지 않는다). 빈칸 오답은 같은 분야에서 틀린 말로(동떨어진 말·관사로 걸러지는 말 ✕), 넣어 읽으면 위험한 지시가 되지 않게.
- decoy: chunks와 en에 없어야 하고, 새 chunks의 어느 자리에 끼워도 ko에 맞는 다른 문장이 되면 안 된다. 위기 장면에서 처치를 대신하는 조립이 되어도 안 된다. chunks를 다시 자른 문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지 다시 본다. decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 않는다.
- distractorsKo
  - V20 길이 규칙을 지키고, 하나는 정답 길이 이하로 쓴다.
  - 확인·위기 문장은 「안전 우선, 하나는 같은 모양」을 따른다. 오답 어미는 정답과 같은 격식(해요체·합쇼체)으로 쓰고, 오답에만 나오는 어미·표지(`~답니다`·`~랍니다`, 정답과 다른 문체)를 만들지 않는다.
  - **모양 단서 표지를 늘리지 않는다.** 조건·때 절(「~면」 「~ㄹ 때」), 「다음 단계」 꼴(「~았/었으면」 「~고 나서」), 「~기에 앞서」, 관형절 + 「부터」, 뒤 단계 관형절 꼴(「켜진 X의…」 「준비한 X는…」), 「~도록」, 「~려고」를 새 오답에서 base보다 늘리지 않는다. 「~는지 물어볼게요」로 확인을 남에게 넘기는 꼴(확인 주체 바꾸기)도 쓰지 않는다.
  - 질문 꼴 새 keyPhrase(esu K3·K6)는 오답이 질문을 지시·통보로 바꾸거나(간호사가 양극 전환·ICD 정지를 정함), 결정 대상을 다른 사람으로 바꾸는 말이 되지 않게 한다. 오답 하나는 정답과 같은 모양(질문 꼴)을 목표로 한다.
  - esu: 패드를 뼈·흉터·털·이식물 위나 먼 곳으로 옮기는 오답, 피부를 젖은 채 두는 오답, 들뜬 패드를 눌러 붙이는 오답, 경보를 끄거나 원인을 찾기 전에 다시 작동하는 오답, 효과가 약하다고 출력을 올리는 오답, 발화 위험(17)에서 소작을 계속하는 오답, 위기(15~20)에서 멈추기·알리기·도움 요청을 늦추거나 준비·확인·기록으로 바꾸는 오답, 간호사가 자석·재프로그래밍·산소를 혼자 정하는 오답을 쓰지 않는다.
  - hypothermia: 확인 대상(중심 체온, 수액·세척액·혈액 온도, 덮이지 않은 피부)·방향(내려감 ↔ 올라감, 유도 전 ↔ 유도 뒤)을 바꾸는 오답, 예방 장면에서 가온을 끄거나 미루는 오답, 강제공기 가온기를 담요 없이 호스로 부는 오답, 위기(15~19)에서 알리기·재가온을 늦추는 오답, 간호사가 떨림 약·혈액제제·상급 재가온·코드 결정을 혼자 정하는 오답, 환자(5)에게 잘못된 안심이나 지킬 수 없는 약속을 주는 오답을 쓰지 않는다. 20은 가온을 줄이거나 끄는 것이 바른 행동이다.
  - 호출·보고 대상, 확인 대상을 바꾸는 오답은 쓰지 않는다. 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않는다(새 persona 기준).
- 되풀이 상한: 오답에만 나오는 어간은 5회 이하. W18·W19에도 걸리지 않게 한다.
- YAML에 `on`·`off`·`yes`·`no` 같은 낱말은 따옴표로 쓴다. 끝나면 목록 필드에 불리언·문자열 `True`가 없는지 찾는다.
- 바뀌는 상황의 nuance와 order는 전부 읽는다. check()는 옛 문자열만 잡는다.

## 검증과 그 뒤 순서
1. kp 스크립트를 실행한다. check()가 통과해야 한다.
2. _verify_kp를 실행한다. 위반 0·경고 0이어야 하고, 바꿔 끼운 KP가 esu 6/6·hypothermia 3/3 잡혀야 한다.
3. kpcheck를 돌린다. 고친 in-json 기준으로 63/63이어야 한다.
4. base와 결과를 비교한다. KP en 변경은 정확히 esu 6·hypothermia 3이어야 하고, KP chunks 변경은 그 문장들과 재절단 문장(esu 13·hypothermia 15)뿐이어야 한다.
5. 메인 세션이 새 9문장의 blank·decoy·distractorsKo와 재절단 문장의 decoy를 직접 판정한다.
6. **독립 리뷰 입력을 먼저 만든다**(keyPhrases는 in-json에서, seed는 정본을 바꾸기 전 값과 seed 파일에서 읽는다). 그다음 정본 or.yaml에 `_apply_canon.py kp`와 `_apply_canon.py seed`를 적용한다.
7. 결과를 `merge/`에 둔다. 그다음 worktree의 tools에서 차례로 돌린다(메인 체크아웃 경로 금지).
   - `merge_dept_lessons.py or wip/kp-2026-12-08/merge --replace`
   - changes를 `changes/or/`로 복사한다. **kp-2026-12-08 산출물을 쓰고, icu-or-rest 사본은 쓰지 않는다.**
   - `go run ./cmd/gencontent`(롤플레이 시나리오 `scenarios/gen-or.yaml`의 persona·tagline도 다시 만들어짐 — diff로 확인)
   - `verify_lesson_content.py --dept or --baseline HEAD --changes changes/or`(정본 커밋 전)와 `--baseline origin/master`: 둘 다 위반 0이어야 한다.
   - `go test ./...`, 아이콘 테스트
8. 검토 B를 거치지 않은 값, **바뀐 keyPhrase와 seed가 바뀐 상황의 문장·order 전부**(두 주제 모두 거의 전 상황), 검토 B가 새로 쓴 사실 오답을 작성자와 다른 모델(Fable)로 독립 리뷰한다(상황 0~10·11~20 나눔). README 묶음 13 기록(남은 OR 7주제)을 남기고 PR #51을 결과 검토로 넘긴다.
