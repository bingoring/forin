# OR 묶음 13 — 오너 결정 요청 (2026-12-08)

근거 원문은 검토 A 결과에 있다: `../../or/fix-or-esu-grounding-A.md` §0(원문 대조 표)·§9, `../../or/fix-or-hypothermia-A.md` §0·§9. 사실 판정마다 조회일·출처 URL·확인 수준이 §0에 적혀 있다.
결정끼리는 서로 독립이다. 같은 상황의 keyPhrase 대안과 seed 제안은 함께 받는다고 보고 썼지만, 한쪽만 받아도 대화가 이어지게 썼다.
K 대안이 쓰는 단어는 모두 그 주제에 이미 있는 단어다. 새 단어 카드는 생기지 않고, 문장에 붙는 단어 태그만 바뀐다(esu 9.0 `w-fit`, 17.1 `w-anesthesia`, 17.2 `w-grab`, 19.1 `w-therapy`가 더 붙는다).

## 결정 1 — or-esu-grounding keyPhrase en (fix-or-esu-grounding-A.md §9-2)

| # | 문장 | 지금 en | 대안 en | 근거와 확인 수준 | 권고 |
|---|---|---|---|---|---|
| K1 | 8.1 | Bump up the suction so we capture the plume. | I'll bump up the suction so we capture the plume. | [범위] 상대가 스크럽테크다. 흡입력은 비멸균 본체에서 맞추므로 손을 씻은 테크가 할 수 없고, 학습자(순회간호사)의 일이다 | 바꾸기(중) |
| K2 | 9.0 | An adult pad on a child concentrates the current. | An adult pad that doesn't fit a child can concentrate the current. | 체중에 맞춰 고른다는 것은 원문 확인(Medtronic·CONMED·FDA). 성인 패드가 전류를 「몰리게 한다」는 기전은 **확인하지 못했다**. 범용 패드는 영아에게도 쓰이고 많은 아동이 성인 패드 체중 범위 안에 들어, 단정형이 과하다. 오류로 단정하지는 않는다. 유지해도 slider 9 why와 context 9의 기전 문구는 결정 없이 고친다 | 바꾸기(약) |
| K3 | 16.1 | Switch to bipolar or use short bursts. | Can we switch to bipolar or use short bursts? | [범위] 상대가 마취과 의사인데 학습자가 처치를 지시한다. 내용(양극, 짧게 끊어 쓰기)은 ASA/HRS 원문과 맞고, 방법은 마취과·CIED 팀이 정한다. 묶음 11 latex 16.1·19.1, 묶음 12 positioning 16.2와 같은 질문 꼴 | 바꾸기(중) |
| K4 | 17.1 | Turn down the oxygen and remove the fuel source. | I'll ask anesthesia to turn down the oxygen — remove the fuel source. | [범위] 상대가 스크럽테크인데 산소는 마취과 몫이다(원문 확인). 선례 core-safety-or 「ask anesthesia to lower the oxygen」. 인화물 치우기는 스크럽테크도 한다. 유지하면 같은 상황 slider 17·swap 17 why(「산소 조절은 마취과가」)와 어긋난다 | 바꾸기(중) |
| K5 | 17.2 | Get the fire extinguisher and saline ready. | Have saline ready — I'll grab the fire extinguisher. | [범위] 상대가 스크럽테크다. 손을 씻은 테크는 멸균 영역 밖의 소화기를 가지러 갈 수 없고, 식염수는 필드에 있다 | 바꾸기(약~중) |
| K6 | 19.1 | We should suspend the ICD with a magnet or programming. | Should we suspend ICD therapy with a magnet or programming? | [범위] 상대가 마취과 의사인데 ICD 정지 방법을 학습자가 단정한다. CIED 팀이 처방하고 마취과가 정한다(원문 확인). 유지하면 같은 상황 slider 19가 바로 이런 단정을 틀렸다고 가르치는 것과 정면으로 어긋난다 | 바꾸기(중) |

- 나머지 57문장은 유지를 권한다. 그중 5.1·12.1·16.2·19.2는 유지(약)다.
  - 16.2 `Anesthesia, …`는 상대를 부르는 호격이라 3인칭이 아니다.
  - 15.x·20.2는 tagline을 고쳐 시점을 맞춘다(결정 2).
- 1.0 `What settings do you want for cut and coag?`·1.1 `I'll set it and read it back to you.`는 집도의에게 하는 말이라 결정 2의 상황 1로 맞춘다.

## 결정 2 — or-esu-grounding seed(persona·tagline·brief·goals) (§9-1)

- **사실:** 21상황 모두 tagline이 학습자의 말을 먼저 한다. 7상황(1·5·9·11·12·13·17)은 tagline이 학습자 문장 X.3과 같은 문자열이다. persona 말투가 학습자를 묘사하는 곳이 17상황이다(`설정을 복창한다` `습관을 상기시킨다` `짧고 강하게 외친다` 등).
  - 16: 상대 마취과 의사의 tagline이 `…let's alert anesthesia now.`로 자기 직군을 3인칭으로 부른다.
  - 11 [범위]: brief·goals가 학습자에게 단극·양극을 「선택」하게 한다. 모드는 집도의가 정한다. 같은 상황 slider 11은 「집도의 결정을 그대로 전하라」를 정답으로 두어 서로 반대로 가르친다.
  - 0: 상대가 「배우려는 태도」의 신규 순회간호사인데 tagline이 학습자에게 위치를 지시한다.
- **권고: persona.sub·name·gender·mood는 그대로 두고(선택 B), tagline 21개와 말투를 상대의 말로 바꾼다.** 뉘앙스 카드의 청자가 21상황 모두 지금 sub와 같아서, 묶음 11의 선택 A(sub를 뉘앙스 청자로)와 결과가 같다. 상대가 상황을 알리거나 묻고, 학습자의 첫 keyPhrase가 그 응답이 되게 썼다(예: 0 `I've got the grounding pad — where should I put it?` → 0.0, 16 `Induction went smoothly — anything you need before they start?` → 16.0, 19 `She's under and stable — what do you need from me before the surgeon starts?` → 19.0).
  - speakingStyle 17곳, personality 3곳(1·4·8), brief 11, goals 11의 goals[0], (약) 15·17의 goals[1]을 함께 고친다. 11은 「집도의가 정한 모드를 확인하고 준비한다」로, 17 goals[1]은 「마취과에 산소 조절을 요청하고 인화물을 치운다」로 바꾼다.
  - 생체의공 담당자(3·12)는 그대로 두고, tagline을 학습자가 부른 담당자가 와서 묻는 말로 바꾼다(`You called about the ESU tone sounding off?`). sub를 순회간호사로 바꾸는 안은 뉘앙스 문자열 12곳과 slider 12를 다시 써야 해서 권하지 않는다.
- **상황 1 — 선택 C를 따로 묻는다(권고 C, 중).**
  - **선택 C:** persona.sub를 `순회간호사` → `집도의`로 바꾼다(정본에 이미 24번 있는 값). personality `바쁨`, speakingStyle `값을 짧게 말한다`, tagline `I'm ready to start — is the cautery set up?`. KP 1.0·1.1이 집도의에게 하는 말이라 keyPhrase를 그대로 둔 채 대화가 맞는다.
  - **C의 비용:** 뉘앙스 1(slider cue·swap who·context 맞는 장면)의 청자가 `순회간호사`로 남아 persona와 달라진다(묶음 11 선택 A의 반대 방향). 비KP 1.3이 집도의를 3인칭으로 부르게 되어 결정 없이 고친다(S2). KP 1.2 `Lowest effective setting keeps the patient safer.`와 비KP 1.4는 간호사가 집도의에게 원칙을 일러 주는 말이 되는데, order 1에서 집도의 값 복창 뒤에 두어 「값을 정한 뒤의 확인」으로 읽히게 한다(약).
  - **선택 B:** sub는 두고 tagline `The surgeon's gowned and at the table — want to grab his settings?`, speakingStyle `집도의 쪽을 챙긴다`. 1.0·1.1을 동료 순회간호사에게 하는 꼴이 남는다(화자 문제가 남음).
- **상대가 틀린 쪽을 제안하는 tagline 셋(4·6·18) — 따로 확인을 받는다.** 묶음 12 positioning 7·18에서 같은 꼴을 승인한 전례가 있다. 학습자의 첫 keyPhrase가 그 말을 바로잡는 응답이 된다.
  - 4 스크럽테크 `He's done with the pencil for now — I'll just set it down on the drapes.` → 4.0 `Always holster the pencil when it's idle.`
  - 6 선임 순회간호사 `Let's put the pad right over his hip bone — it's closest to the site.` → 6.0. 같은 상황 slider 6 cue(「선임이 패드 자리를 뼈가 튀어나온 쪽으로 잡았다」)가 이미 이 장면이다. 선임이 기본을 틀리는 꼴이 마음에 걸리면 `Where do you want the pad on him — the site's right by his hip.`(중립)도 된다.
  - 18 순회간호사 `The surgeon says the cautery isn't working — should I turn the power up?` → 18.0 `The return electrode isn't reading, hold cautery.`
  - 같은 상황 swap 오답(4 `It's fine on the drapes…`, 18 `Just turn the output up…`)과 방향이 같지만, 상대의 틀린 제안을 학습자가 따르는 말이라 오답은 그대로 오답이다.
- **권고:** 상황 1은 선택 C, 나머지는 제안대로(4·6·18 포함). 상황마다 새 값은 §9-1 표에 있다.

## 결정 3 — or-esu-grounding keyPhrase chunks 다시 자르기 (§9-3)

- 6문장과 (약) 7문장이 구 경계를 끊었다(예: 9.2 `on smaller / anatomy`, 19.0 `an inappropriate / ICD shock`, 0.0 `, like`처럼 쉼표가 다음 덩어리 머리에 붙음). 대안 chunks는 모두 V5·V8·V9 함수로 확인했다. 결정 1에서 바꾸는 문장은 대안 en의 chunks를 쓴다.
- **권고:** 목록대로 모두 다시 자르기.

## 결정 4 — or-hypothermia keyPhrase en (fix-or-hypothermia-A.md §9-2)

| # | 문장 | 지금 en | 대안 en | 근거와 확인 수준 | 권고 |
|---|---|---|---|---|---|
| K1 | 5.2 | We'll keep you warm and comfortable during surgery. | We'll work to keep you warm and comfortable during surgery. | 수술 전 환자에게 지킬 수 없는 결과를 약속한다. 사전 가온을 해도 유도 직후 재분포로 중심 체온이 떨어진다(원문 확인). 같은 상황 slider 5 why가 「간호사가 지킬 수 없는 약속」을 틀렸다고 가르쳐 이 KP와 부딪힌다. 반대 근거: 수술 전 흔히 하는 안심의 말이고, 간호사가 실제로 할 일(가온)을 말한다 | 바꾸기(중) |
| K2 | 12.2 | Let's warm her before we go under. | (고를 때) Let's warm her before she goes under. | 마취되는 사람은 환자인데 주어가 `we`다. 뜻은 분명하고 내용(사전 가온)은 맞아 어색하기만 하다. 유지하면 ko만 고친다 | 유지(약) |
| K3 | 15.0 | Her hypothermia is impairing coagulation. | Her hypothermia may be impairing coagulation. | [범위] 상대가 마취과 의사인데 출혈 원인을 간호사가 단정한다. 같은 상황 slider 15 why(「원인을 단정하지 않고 본 것을 말하면 돼요」)와 부딪힌다. 저체온이 응고를 떨어뜨린다는 것은 사실이라(2차 자료) 조건만 붙인다. 16.0 `…may be from her low temperature.`가 같은 꼴이다. 결정 5의 새 tagline 15가 상대의 원인 단정을 빼므로, 유지하면 15.0이 대화의 첫 원인 단정이 된다 | 바꾸기(중) |
| K4 | 19.2 | Handle her gently — cold hearts are irritable. | I'll handle her gently — cold hearts are irritable. | 코드를 지휘하는 마취과 의사(`단호히 지시한다`)가 팀에게 할 말을 학습자가 그 사람에게 한다(상대의 목소리). 같은 상황 context 19는 그 의사에게 이 원리를 풀어 말하는 것을 틀렸다고 가르친다. 내용은 우발적 저체온 자료와 맞다(2차) | 바꾸기(중) |

- 나머지 60문장은 유지를 권한다. 유지(약)인 것과 유지할 때 결정 없이 고칠 것:
  - 6.2 `…every fifteen minutes.`·11.2 `…in ten minutes.`: 지침보다 잦은 쪽이라 해롭지 않다. why에 「간격은 기관 정책을 따라요」를 넣는다.
  - 13.2 `I'll keep the forced-air warmer maximized.`: 처음 높게 두고 목표에 이르면 조절한다(원문 확인). ko만 고친다.
  - 15.1·16.1·19.1: `Let's`로 함께 하자는 제안이고 제제 가온·리듬 감시·카트 준비는 간호사 몫이다.
  - 16.2 `Keep the crash cart close by.`: 위기에 누구나 하는 대비 말이다. order 16 줄을 `I'll keep the crash cart close by…`로 고친다.
  - 17.1 `Let's actively warm him and consider medication.`: 함께 검토하자는 말로 읽힌다. why에 「약은 처방을 요청한다」를 넣고, 혼자 정하는 비KP 17.4는 고친다.
  - 17.2 `Increase his oxygen and watch his saturation.`: 회복실에서 산소를 늘리는 것은 보통 프로토콜·처방 안의 간호사 일이다(원문 확인 못 함). why에 「프로토콜·처방에 따라」를 넣고, order 17 줄을 `Let's increase…`로 고친다.
  - 18.1·18.2: 함께 찾자는 제안과 `may need`의 가능성이다. seed 18 goals만 고친다(결정 5).
  - 20.0·20.1·20.2: 과가온에서 가온을 줄이는 것은 맞다(3M 사용 설명서·AAGBI QRH 원문). 빠진 「마취과에 알리기」는 결정 5의 seed 20과 order 20 줄 2(`I'm letting anesthesia know right now.`), swap·context 20으로 채운다. why에 「다른 원인도 있을 수 있어 마취과와 함께 봐요」를 넣는다.

## 결정 5 — or-hypothermia seed (§9-1)

- **사실:** 20상황(5 환자 제외)에서 tagline이 학습자의 말을 먼저 하고, persona 말투가 학습자를 묘사하는 곳이 16상황이다(`수치를 명확히 보고한다` `원리를 짚어 설명한다` `조정을 제안한다` 등). keyPhrase가 상대의 목소리인 곳((가))은 19 하나다(결정 4 K4).
  - 4·7: 손을 씻은 수술 테크가 환자를 덮자고 이끌거나 가온 캐비닛 일을 말한다(멸균 영역 밖의 일).
  - 18 [범위]: goals[1] `원인을 탐색하고 상급 재가온을 고려한다`가 간호사가 상급 재가온을 정하는 꼴이다.
  - 20(중~강): tagline이 원인을 단정하고(`We overdid the warming`) `cool her down`까지 말하며, 아무도 마취과에 알리지 않는다. 가온 중 체온이 오르면 마취과에 알리고 다른 원인을 함께 봐야 한다(AAGBI QRH 원문).
- **권고: persona.sub·name·gender는 그대로 두고(선택 B), tagline 20개와 말투를 상대의 말로 바꾼다.** 같은 직군 10상황(0·1·2·3·6·9·11·13·14·20)도 뉘앙스 청자가 이미 `순회간호사`라 선택 A와 결과가 같다. 상대가 상황을 알리거나 묻고, 학습자의 첫 keyPhrase가 그 응답이 되게 썼다(예: 11 `I've been tied up with the count — how's her temp looking?` → 11.0, 12 `We'll be inducing in a few minutes, once the surgeon's here.` → 12.0, 20 `Her temp just read 38.5 — can you take a look at her with me?` → 20.0).
  - speakingStyle 16곳, personality 7곳(0·3·6·9·11·12·14), mood 2곳(11·20 `worried` → `neutral`)을 함께 고친다.
  - 18 goals[1] → `마취과에 알려 원인 탐색과 상급 재가온을 함께 정한다`.
  - 20 brief → `가온 중 체온이 높이 오르는 것을 인지하고, 마취과에 알리며 가온을 조정하세요.`, goals[0] → `가온 중 체온 상승을 인지하고 마취과에 알린다`.
  - 새 tagline에는 새 수치·새 임상 사실이 없다(33·30·38.5는 같은 상황에 이미 있는 값).
  - 5(환자)는 그대로 둔다.
- **14만 따로(선택):** 상대가 목표 체온을 묻는 장면이라 sub를 `신규 순회간호사`(정본에 이미 18번 있는 값)로 좁히면 더 자연스럽다. 이때 뉘앙스 14의 청자 세 곳도 함께 바꾼다. 권고는 그대로 두기다.
- **상대가 틀린 쪽을 꺼내는 tagline 둘(2·7):** 2 `I've got her IV bags spiked and ready to hang.`(데우지 않은 수액을 걸 참), 7 `I'm going to need irrigation soon — can you open some bottles for me?`(데우지 않은 병). 학습자의 2.0·7.0(데우자)이 바로잡는 응답이 된다. 결정 2와 같은 꼴이다.
- **권고:** 모두 제안대로. 상황마다 새 값은 §9-1 표에 있다.

## 결정 6 — or-hypothermia keyPhrase chunks 다시 자르기 (§9-3)

- 11문장과 (약) 4문장이 구 경계를 끊었다(예: 0.1 `for any / downward trend`, 19.0 `for a hypothermic / cardiac arrest`). 12.2는 K2를 유지할 때만 쓴다. 대안 chunks는 모두 V5·V8·V9 함수로 확인했다.
- **권고:** 목록대로 모두 다시 자르기.

## 영향

- 학습 카드: 바꾸는 keyPhrase 문장의 chunks·ko·v46 필드, 그 문장을 예문으로 쓰는 단어, 뉘앙스·order 줄이 따라 바뀐다. Opus가 교체하고, 결과 검토 전에 다른 모델(Fable)이 독립 리뷰로 확인한다.
- 정본 seed: gencontent가 롤플레이 시나리오(`scenarios/gen-or.yaml`)의 persona·tagline을 다시 만든다. 결정 2의 선택 C는 상황 1의 sub를 `집도의`로 바꾼다(정본에 이미 있는 값). 새 sub 값은 들이지 않는다.
- **tagline 대조의 범위:** 두 검토 A는 제안 tagline을 **검토 B 전의** 오답·빈칸·decoy와 대조했다(정답이 둘이 되는 곳 0, esu 9의 처음 안 `open`만 `get`으로 바꿈). 검토 B와 수정 단계가 오답을 많이 바꾸므로, 교체 단계에서 새 tagline을 고친 뒤의 오답·빈칸·decoy와 다시 대조한다.
- 결정과 상관없이 하는 것: 비KP 문장 수정(esu 1.4·5.4·11.3·11.5·15.4·16.4·17.5·19.3·19.5, hypothermia 0.5·6.3·11.3·17.4 등), keyPhrase ko만 고치기(결정 11 범위), 단어·뉘앙스 수정(esu 오답 조각 `True` 두 곳, 불쾌한 오답 조각, slider 축, hypothermia slider 20 「가온 끄기」를 오답으로 둔 것 등).
