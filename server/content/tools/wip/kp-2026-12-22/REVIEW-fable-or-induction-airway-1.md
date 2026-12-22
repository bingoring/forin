# or-induction-airway — Fable 독립 리뷰 (상황 0~10)

- 대상: `merge/or-induction-airway.yaml`의 상황 0~10, `REVIEW-input-or-induction-airway-1.md`, `B-facts-or-induction-airway.md`(범위 안 항목).
- 콘텐츠 파일은 고치지 않았고 커밋하지 않았다.
- 기계 확인(검사기의 `length_tell`·`_ko_stems`를 그대로 불러 씀): 상황 0~10의 V20 위반 0, 「오답 둘 다 정답보다 김」 0, order 줄 15단어 초과 0. 주제 전체에서 오답 전용 어간이 상한(5)에 닿은 것은 드릴·마스·카트·환자·거의·아직·나와·중이·낮아·혈압이다. 아래 제안 값은 이 어간을 늘리지 않는다(제안 넷의 새 어간: 기록 3, 삽관 2, 자리 2, NIT 22의 올라 2·딸려 1 — 모두 V20 통과).
- 심각도별 건수: CRITICAL 0 · HIGH 0 · MEDIUM 5 · LOW 14 · NIT 4.

## 1. 고칠 것 (심각도 순)

### MEDIUM

1. **[MEDIUM] order 10 — 새 tagline 때문에 1↔2 교환이 자연스러워졌다.**
   - 새 tagline은 `Watch his pressure after induction — if it drops, …`이다. 줄 2 `Since then, I'm cycling the blood pressure every minute.`의 `then`이 tagline의 「유도 뒤」를 가리킬 수 있어, 「매분 재고 있다 → 유도 직후 떨어졌다 → 수액 → 페닐레프린」 순서가 그대로 읽힌다. 옛 tagline(혈압이 이미 떨어졌다)에서는 생기지 않던 문제다.
   - 제안: 줄 2 `Since that drop, I'm cycling the blood pressure every minute.` · ko 「떨어진 뒤로 혈압을 매분 주기적으로 재고 있어요」. 앞 줄의 drop을 가리켜 1↔2가 막힌다.

2. **[MEDIUM] order 5 — 1↔2 교환이 자연스럽다.**
   - 줄 2 `I see a good end-tidal CO2 waveform.`에 앞 줄을 가리키는 말이 없다. 「파형이 보인다 → 양쪽을 들어 보겠다 → 호흡음이 같다 → 고정할까요」가 지금 정답 순서보다 오히려 매끄럽고, tagline의 순서(EtCO2 → 호흡음)와도 맞는다. 줄 1을 옛 「다른 말 하기 전에 위치부터」에서 5.4로 바꾸며 생겼다.
   - 제안(4줄, tagline 순서에 맞춤):
     1. `I see a good end-tidal CO2 waveform.` · 「이산화탄소 파형이 좋게 나오고 있어요」
     2. `Along with it, I'll listen to both sides to help confirm placement.` · 「그것과 함께 위치 확인을 도우려고 양쪽을 들어 볼게요」
     3. `Those breath sounds are equal on both sides.` · 「그 호흡음이 양쪽 다 동일해요」
     4. `With both checked, do you want the tube secured at this depth?` · 「둘 다 확인했으니 이 깊이에서 튜브를 고정할까요?」
   - 줄 4 `With that confirmed, …`(BRIEF가 정한 값)의 판정: **통과이지만 약함.** `that`은 앞 두 줄의 소견을 가리키고 곧바로 고정 여부를 묻기 때문에 위치를 확정하는 선언으로 보지는 않는다. 다만 5.4의 why가 「판정하는 사람은 마취과」라고 가르치는 것과 나란히 놓으면 간호사가 「확인됐다」고 말하는 꼴로 읽힐 여지가 있다. 위 제안의 `With both checked`는 이 여지를 없앤다.
   - why도 「파형을 먼저 알리고, 양쪽을 들어 본 뒤, 호흡음을 보고하고, 고정할지 묻는다」로 맞춘다. 줄 4를 BRIEF 값 그대로 두려면 줄 2만 `Before I do, I see a good end-tidal CO2 waveform.`로 바꿔도 1↔2는 막힌다.

3. **[MEDIUM] 5.4 오답① 「위치 확인을 도우려고 양쪽을 살펴볼게요.」 — 확인 방식을 바꾼다.**
   - tagline이 호흡음(청진)을 요청했는데 오답은 청진을 시진으로 바꾼다. TASK 실패 목록 1번(확인 대상만 옆 것으로 바꿈)과 검토 B 판정 기준의 「확인 대상 바꾸기」에 해당한다. 같은 상황 5.5(가슴 오름)가 실제로 하는 일이라 장면에서 맞는 말이기도 하다.
   - 제안: 「기록을 도우려고 양쪽을 들어 볼게요.」 청진은 그대로 두고 목적(`to help confirm placement`, 들리는 자리)만 바꾼다. 길이 16자(정답 18자).

4. **[MEDIUM] 1.3 decoy `wears off` — 넣어 읽으면 사실을 뒤집은 문장이 된다.**
   - decoy@3 `You'll start to feel sleepy once the medicine wears off.`가 매끄럽게 읽히고, 환자에게 하는 안내의 방향이 거꾸로다. 브리프의 「decoy를 반대말로 만들기」와 검토 B 기준의 방향 뒤집기에 해당한다.
   - 제안: `is labeled`. 조립하면 `…once the medicine is labeled.`로 문법은 맞지만 해가 없고 ko와 다르다. en·chunks에 없는 말이고 주제 안 사용은 1회다.

5. **[MEDIUM] 1.3 빈칸 보기 `cold` — 문장이 바뀌며 장면에서 맞는 말이 됐다.**
   - 옛 문장(`…feel sleepy in just a minute`)에서는 틀린 말이었다. 새 문장에서는 `You'll start to feel cold once the medicine goes in.`이 정맥 주사 때 환자에게 실제로 하는 안내다(약이 들어갈 때 팔이 차갑게 느껴짐 — 기억에 기댄 판정이고 원문은 확인하지 않았다). ko 없이 정답이 하나여야 한다는 기준에 걸린다.
   - 제안: `cold` → `thirsty`(주제 안 사용 0회). `numb`도 경계에 있지만 전신마취 유도 안내로는 틀린 말이라 둔다.
   - 같은 문장 오답② 「약이 들어가면 찬 느낌이 시작될 거예요.」는 듣기 문제라 en의 sleepy로 갈리므로 통과로 본다.

### LOW

7. **[LOW] 10.3 오답① 「유도 직후 혈압이 많이 떨어졌어요.」 — 정답에 「많이」만 더한 말이다.**
   - 안전은 검토 B 판정 기준 ①(덜 안심되는 상태 보고는 통과)에 들어 문제가 없다. 걸리는 것은 distractorsKo ③④다. 정답 「유도 직후 혈압이 떨어졌어요」와 뜻이 갈리지 않고(브리프의 「반만 다르고 뜻은 같은 말」), 「많이」는 en에서 들리지 않는다. 검토 B 값이라 MEDIUM이 아니라 LOW로 둔다.
   - 오답② 「유도 직후 맥박도 떨어졌어요.」는 바뀐 자리(`pressure`)가 들리고 뜻이 갈리므로 통과로 본다.
   - 제안: 「삽관 직후 혈압이 떨어졌어요.」 `induction` 자리가 들리고 13자로 정답과 같다. why가 말하는 「유도 직후라는 원인 단서」와 다른 시점을 말하지만, 오답이 정답과 달라야 하는 바로 그 자리이고 보고 자체를 빼거나 미루지 않는다.

7-1. **[LOW] 9.1 decoy `for the last attempt`** — decoy@2 `Here's the video laryngoscope for the last attempt.`가 매끄럽게 읽힌다. next↔last 한 낱말 차이의 반대말 꼴이고, 「마지막 시도」로 읽으면 간호사가 시도 횟수(기도 계획)를 정하는 말이 된다. 제안: `for the next case`(`…for the next case.` — 해 없고 ko와 다름).

8. **[LOW] 3.5 decoy `a short case`** — chunks를 `Everything's / set / for a smooth induction`으로 다시 자른 뒤 어느 자리에 넣어도 문법이 깨져 모양으로 걸러진다(옛 조각 `a smooth induction`과는 모양이 같았다). 제안: `for a short case`(조립 `Everything's set for a short case.` — 해 없고 ko와 다름). 7.2는 같은 까닭으로 이미 `for a fast lunch`로 고쳐져 있다.

8-1. **[LOW] 2.5 decoy `twice`** — 3.5와 같은 문제다. chunks가 `Everything's / laid out / in case / you need it fast`로 바뀌어, 옛 조각 `fast` 자리에 들어가던 `twice`가 이제 어느 자리에도 맞지 않는다. 제안: `you need it twice`(조립 `Everything's laid out in case you need it twice.` — 해 없고 ko와 다름, en에 없는 말).

9. **[LOW] 8.3 decoy `with the strap`과 빈칸 보기 `strap`** — 조립과 빈칸이 모두 `Let me help with the strap — tell me if you still have trouble ventilating.`이 된다. 마스크 고정 끈은 실제 장비라 그럴듯한 다른 제안으로 읽히고, 같은 틀린 낱말이 한 문장의 두 유형과 8.0 빈칸에 되풀이된다. 제안: decoy만 `with the drape`로 바꾼다. 빈칸 strap·tape·pad는 정답이 둘이 되지는 않으므로 둔다.

10. **[LOW] order 8 줄 1(8.3) — 직접 지시에 「도와드릴게요」로 답한다.** tagline이 `give me a two-handed mask seal`이라고 시켰는데 첫 줄이 제안 꼴(`Let me help with the seal`)이고 `trouble ventilating`도 되받는다. 상황 서술을 되풀이한 것은 아니라 공통 선 1에는 걸리지 않는다. 제안(order 줄만): `On it — tell me if you still have trouble ventilating.` · 「바로 할게요 — 그래도 환기가 잘 안 되면 말씀해 주세요」.

11. **[LOW] 5.3 `Tube's in — let's keep our voices down now.`** — tagline의 첫마디 `Tube's in`을 그대로 되풀이하고, 위치를 확인하는 중에 간호사가 「튜브 들어갔어요」라고 말한다. 첫 문장도 order 줄도 아니라 공통 선 1의 글자에는 걸리지 않고 검토 A·B가 둔 문장이다. 고치려면 en이 바뀌므로 「정할 것」으로 올린다. 제안: `Let's keep our voices down while you confirm placement.`

12. **[LOW] order 1 — 2↔3 교환이 약하게만 막힌다.** 줄 3 `You'll start to feel sleepy once the medicine goes in.`에 앞 줄을 가리키는 말이 없다. 바꿔 읽으면 `Breathing like that`이 한 줄 건너를 가리키고 `As you drift off`가 sleepy에서 떨어져 어색해지므로 결함으로 단정하지는 않는다. 묶으려면 줄 3을 `With your oxygen built up, you'll feel sleepy once the medicine goes in.`로 쓴다.

13. **[LOW] order 2 — 임상 흐름.** 줄 1에서 튜브가 「준비되고 확인됐다」고 한 뒤 줄 2에서 그 튜브의 크기를 묻는다(`…for that tube`). 크기를 모르고 커프까지 확인했다는 말이 된다. 검토 B 값 그대로다. 제안: `Which tube size and blade would you like?` → `For that size, the laryngoscope and tube are ready and checked.` → `With those checked, I'll set the stylet inside the tube now.` → `With that done, everything's laid out in case you need it fast.`

14. **[LOW] 9.3 오답② 「…장갑을 바꿀게요.」** — 장면에서 동떨어져 듣지 않고 걸러진다. 안전 문제는 없다. 제안: 「알겠습니다 — 다음 시도가 더 잘되게 자리를 바꿀게요.」 ①「조명을 바꿀게요」는 장면 안의 말이라 둔다.

15. **[LOW] 다시 고른 빈칸 보기의 되풀이(구조 관찰).** 2.0·2.2·3.0·4.0·4.2·4.3·7.0·7.3·9.3·9.5·10.1·10.3·10.4·10.5의 새 보기는 BRIEF 기준(수술실 낱말이면서 그 자리에서 분명히 틀림, 그럴듯한 다른 지시가 아님)을 지켜 안전·정답 둘 문제는 없다. 다만 한 묶음에서 돌려 썼다. 낱말 꼴로는 모두 3회(W18 상한)이지만 어근으로 세면 inflate·inflated 6회, suture·sutured 6회, splint·splinted 4회, intubated 3, autoclave 2, staple 2다. 「inflate·suture·splint가 보이면 오답」이라는 요령이 생길 수 있다. 이번에 고칠 것으로 올리지는 않고, decoy처럼 OR 일괄 정비 때 어근 기준으로 세기를 권한다.

16. **[LOW] 7.3·9.3·9.5 빈칸의 staple·autoclave·weigh·bandage·drain.** 넣어 읽으면 우스운 말이라 읽기만으로 걸러진다(브리프 파일럿 2번). 그 자리의 그럴듯한 동사(use·hold·check·clean)는 모두 기도 계획이나 처치를 바꾸므로 안전 쪽으로는 지금 값이 맞다. 통과로 두고 적어만 둔다.

17. **[LOW] tagline 10과 keyPhrase 순서.** 새 tagline은 「떨어지면 수액을 열라」는 조건부 지시인데 첫 keyPhrase 10.0이 `Fluids are running wide open now.`다. 혈압이 떨어졌다는 말(10.3) 없이 이것부터 말하면 조건 전에 수액을 연 것으로 읽힌다. order는 10.3으로 시작해 문제가 없다. keyPhrase와 seed는 오너 결정이라 고칠 것으로 올리지 않는다.

18. **[LOW] 7.3 `He's not empty — …`** — tagline의 `He's a full stomach`을 학습자가 다시 말하고, tagline이 이미 RSI를 정했는데 방법을 묻는다. 수정된 RSI(가벼운 마스크 환기)가 있으니 질문 자체는 성립한다. why의 「위험 요인을 먼저 알리고」는 상대가 방금 한 말이라 「위험 요인을 짚고」가 맞다.

### NIT

19. **[NIT] 1.3·9.5 why** — 「시간 약속 대신」·「시간이 얼마나 있는지는 단정하지 않아요」는 옛 문장과 견준 설명이라, 옛 문장을 본 적 없는 학습자에게는 문장에 없는 것을 말하는 why다. 1.3은 「once the medicine goes in으로 졸음이 오는 때를 약이 들어간 뒤로 알려요」 정도면 된다.
20. **[NIT] 8.1 tag 「턱 들기」** — ko와 order note는 「턱 밀어 올리기」로 바뀌었는데 tag만 남았다. 「턱 밀어 올리기」는 7자라 들어간다.
21. **[NIT] order 7 줄 3·4** — 「신호 주시면 준비 됐다」와 「말씀하시는 순간 누르겠다」가 같은 내용을 두 번 말한다. 순서는 하나로 정해진다.
22. **[NIT] 8.5 오답① 「턱을 들어 올리면 혀가 앞으로 나와요.」** — 사실은 맞지만 「혀를 내민다」로 읽힐 수 있다. 「나와」 어간이 상한에 닿아 있으니 고친다면 「혀가 앞으로 딸려 올라가요」.

## 2. 메인 세션이 표시한 값의 판정 (범위 안)

| 값 | 판정 |
|---|---|
| order 7 줄 1 `Suction is on and right at my hand.`와 줄 2~4 | 통과. 1↔2는 `With that in place`가, 2↔3은 `With those ready`(복수)와 `That means`가 막는다. tagline의 `keep suction ready`에 답하는 첫 줄로 자연스럽다. 줄 3·4의 겹침은 NIT 21 |
| 4.2 빈칸 suture·splint·drape | 통과(분명히 틀림, 정답 둘 없음). 되풀이는 LOW 15 |
| 8.3 빈칸 strap·tape·pad, decoy `with the strap` | 빈칸 통과, decoy는 LOW 9 |
| 5.4 decoy `to both nurses` | 통과. `I'll listen to both nurses to help confirm placement.`는 읽히지만 임상 확인으로 그럴듯하지 않고 해가 없다 |
| 9.5 decoy `— I'll label` | 통과. `…— I'll label everything for the next try.`는 읽히지만 위기 구간(15~20)이 아니고 해가 없다 |
| 10.4 decoy `the blade` | 통과. 조립 문장은 문법만 맞고 뜻이 서지 않는다 |
| 7.4 decoy `the family` | 통과. decoy@3 `…the second you call the family.`가 읽히지만 압박 신호로 받아들일 말이 아니다. 검토 B가 일부러 둔 장면 밖 조각이다 |
| 9.3 오답 「조명」·「장갑」, 빈칸 autoclave·sign·weigh | 「조명」 통과, 「장갑」 LOW 14, 빈칸 통과(LOW 16) |
| 9.5 빈칸 bandage·inflate·drain, 7.3 빈칸 inflate·staple·autoclave | 통과(LOW 16). 7.3의 `inflate the mask`는 반쯤 읽히지만 다른 지시로 그럴듯하지는 않다 |
| 5.2 빈칸 depth·dose·speed·volume, decoy `the cable` | 통과. 오답 둘 다 묻는 꼴이고 결정 주체가 그대로다 |
| 8.2 오답①「몇 호로 할까요?」 ②「마스크가 새면 …넣을까요?」, 빈칸 folded·wet·cold, decoy `an extra pillow` | 통과. ①은 기도기를 쓴다고 전제하지만 고르는 사람은 여전히 상대다. decoy@1 `Do you want an extra pillow if it's still tight?`는 읽히지만 질문이고 해가 없다 |
| 9.2 오답①「머리 자세를 잡으면서 백으로 산소를 채울까요?」 ②「얼마나 채울까요?」, decoy `before you chart again` | 통과. ①은 order 9 줄 3이 실제로 하는 일이라 장면에서는 맞는 말이지만, 때를 말하는 절(`before you try again`, 들림)만 바꾼 꼴이고 검토 B가 2.4 등에서 통과시킨 틀과 같다. 환기를 빼거나 미루지 않는다 |
| order 8 줄 4 | 통과. 3↔4 교환 불가, 결정은 상대에게 남는다 |
| order 9 줄 2 | 통과. 2↔3은 「백 환기하시는 동안」이 질문보다 앞서 어색하고, 1↔2는 `Got it`이 첫 줄을 잡는다 |
| 2.2 decoy `are within the cabinet` | 통과. `Stylet and backup are within the cabinet.`는 덜 안심되는 상태 보고이고 ko와 다르다. 영어로는 `in the cabinet`이 자연스럽다 |
| 3.0 `is brand new`·4.0 `is white` | 통과. `Suction is brand new and tested.`·`Propofol is white and labeled.` 모두 해가 없고 ko와 다르다 |
| 7.0 `is loud` | 통과. `Suction is loud and right at my hand.` |
| 9.1 `for the last attempt` | LOW 7-1 |
| 1.2 `very slowly` | 통과. `You're breathing very slowly — keep it steady.`가 읽히지만 ko와 다르고 실패 목록에 들지 않는다 |
| 3.1 `from the wall`(다시 자른 조각에 옛 decoy) | 통과. 어느 자리에도 딱 맞지 않지만 옛 조각에서도 그랬고(검토 B 값), `The Yankauer is right here from the wall.`은 뜻이 서지 않아 해가 없다 |
| 7.2 `for a fast lunch` | 통과. `Tube and backup are prepped for a fast lunch.`는 새 조각과 모양이 같고 뜻이 서지 않는 장면 밖 조각이다(검토 B가 일부러 둔 틀) |
| 4.5 `in the hallway`(다시 자른 조각에 옛 decoy) | 통과. 끝자리에서 `I won't say anything about him in the hallway.`가 매끄럽게 읽히지만 ko(마취가 들어가면)와 다르고 실패 목록에 들지 않는다(기준 ③) |
| 2.5 `twice` | LOW 8-1 |
| 10.1 `in the fridge` | 통과. `Phenylephrine is drawn up in the fridge.`는 어색하고 해가 없다(검토 B가 일괄 정비로 넘긴 장면 밖 조각) |
| 1.0이 질문에 답하지 않고 지시로 시작 | 어색하지 않다고 본다. order 줄 1이 `It really helps —`로 답하고 1.1이 이유를 댄다. 롤플레이에서는 1.1을 먼저 말해도 된다 |
| 3.2 빈칸 beneath·despite·against | 통과. 때를 말하는 전치사(before·after·until)로 바꾸면 준비 시점이 바뀌어 안전 실패가 되므로 지금 값이 맞다 |

## 3. seed가 바뀐 상황별 판정

### 상황 0 — 유도 전 모니터 부착(환자)
- tagline·persona: 그대로. 환자가 할 수 있는 첫마디이고 0.0과 order 줄 1이 앞 질문에, 0.2가 뒤 질문에 답한다. 학습자가 할 말을 먼저 하지 않는다.
- 문장·뉘앙스·order: 역할 맞음, 고칠 곳 없음. 쉬운 말이고 결과를 장담하는 문장이 없다. order의 세 교환 모두 어색하다. swap 0의 오답(`you don't need to know`)이 새 tagline의 질문과 잘 맞는다.

### 상황 1 — 사전 산소화 보조(환자)
- tagline·persona: 그대로.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳은 1.3 decoy(MEDIUM 4)·1.3 빈칸 cold(MEDIUM 5)·order 1 줄 3(LOW 12)·1.3 why(NIT 19). swap 1의 새 정답(`…even after you're asleep`)은 1.5와 어긋나지 않고 결과를 장담하지 않는다. 1.4 `When you wake up, it will all be over.`는 흔한 안심 말로 보고 문제 삼지 않았다.

### 상황 2 — 삽관 기구 준비
- tagline·persona: 그대로. 크기 질문을 뺀 덕에 2.1이 되묻는 말이 아니게 됐다.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳은 order 2의 흐름(LOW 13)·2.5 decoy(LOW 8-1). 2.2의 새 ko·오답·조각은 통과다.

### 상황 5 — 삽관 후 위치 확인
- tagline·persona: 그대로(바뀐 것은 keyPhrase뿐).
- 문장·뉘앙스·order: 새 keyPhrase 5.2 통과. 고칠 곳은 order 5(MEDIUM 2)·5.4 오답①(MEDIUM 3)·5.3(LOW 11). slider 5·swap 5는 본 것을 알리고 판단을 상대에게 남겨 5.2와 정답이 둘로 읽히지 않는다.

### 상황 8 — 마스크 환기 보조
- tagline·persona: 그대로.
- 문장·뉘앙스·order: 새 keyPhrase 8.2 통과, 단어 예문(w-tight)도 새 문장으로 옮겨졌다. 고칠 곳은 8.3 decoy(LOW 9)·order 8 줄 1(LOW 10)·8.1 tag(NIT 20). context 8의 새 어색한 장면(돌려 묻는 긴 말)과 swap 8의 why는 맞다.

### 상황 9 — 삽관 재시도 준비
- tagline·persona: 그대로. 실패 선언은 상대의 말로 남았고 학습자 문장(9.3)이 더는 되풀이하지 않는다.
- 문장·뉘앙스·order: 새 keyPhrase 9.2 통과. 고칠 곳은 9.1 decoy(LOW 7-1)·9.3 오답②(LOW 14)·9.5 why(NIT 19). 9.5 오답 둘은 정답과 어미가 같아(「제가 다 다시 …할게요」) 모양 단서가 없다.

### 상황 10 — 유도 중 저혈압 대응
- tagline·persona: 그대로. 페닐레프린을 요청하므로 10.1이 공통 선 3에 맞고, 상대를 3인칭으로 부르는 값이 없다. 첫 keyPhrase와의 이음은 LOW 17.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳은 order 10 줄 2(MEDIUM 1)·10.3 오답①(LOW 7). 10.4의 새 문장·오답(둘 다 묻는 꼴)·빈칸은 통과다. 10.5 `Let's give a fluid bolus…`는 새 tagline이 수액을 미리 지시해 범위 문제가 없다.

## 4. 사실문 오답의 출처 확인 (조회일 2026-12-22)

지시문이 꼽은 항목 가운데 범위(0~10)에 드는 것은 넷이다. 14.2·15.1·16.1·17.4·18.1·18.4는 다른 리뷰어의 범위라 보지 않았다.

| 항목 | 문장 | 출처 | 확인 수준 | 판정 |
|---|---|---|---|---|
| 6.0 | 윤상연골 압박은 신속 유도 때 함께 해요. | StatPearls 「Sellick Maneuver」 https://www.statpearls.com/point-of-care/58673 | 검색 요약(원문은 statpearls.com 403, NCBI·PMC 봇 확인에 막혀 읽지 못함) | 사실로 통과. 요약은 「신속 유도의 일부가 된 기법」이라고 적는다. 일상적 사용에는 논란이 있다는 점은 같은 상황 swap 6의 why가 이미 말한다 |
| 8.5 | 턱을 들어 올리면 혀가 앞으로 나와요. | Merck Manual Professional 「How To Do Head Tilt–Chin Lift and Jaw-Thrust Maneuvers」 https://www.merckmanuals.com/professional/critical-care-medicine/how-to-do-basic-airway-procedures/how-to-do-head-tilt-chin-lift-and-jaw-thrust-maneuvers | 원문 읽음(도구가 옮긴 해당 문장: 턱을 들면 혀가 함께 들려 상기도 폐쇄가 풀린다) | 사실로 통과. 표현은 NIT 22 |
| 10.1 | 페닐레프린은 승압제로 쓰는 약이에요. | DailyMed 페닐레프린 주사 라벨 https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=e1a7ab4b-0afe-4463-a039-5be0323cf2f7 | 원문 읽음(적응증: 마취 중 혈관 확장으로 생긴 저혈압에서 혈압을 올림) | 사실로 통과 |
| 7.3 | (사실문 없음) | — | — | 지금 오답 둘은 모두 질문 꼴(「기도기 없이 …가실 건가요?」·「위가 비었는지 모르는데 …」)이다. 옛 7.4의 사실문(「윤상연골은 갑상연골 아래에서 만져져요」)도 없어졌다. 확인할 사실문이 남지 않았다 |

B-facts 가운데 범위 안 항목(사실·안전만 봄):

| 항목 | 문장 | 판정 |
|---|---|---|
| 1.0 | 마스크는 코와 입을 함께 덮어요. | 사실, 안전(기억에 기댐) |
| 1.1 | 산소를 채우기 전에 마스크를 얼굴에 맞춰요. | 안전한 앞 단계(기억에 기댐) |
| 6.1 | 놓으라고 하시면 그때 손을 천천히 떼고 알려 드릴게요. | 사실문이 아니라 뒤 단계다. 해제를 상대에게 맡겨 안전 |
| 6.1 | 윤상연골은 갑상연골 바로 아래쪽에 있는 고리예요.(B-facts 목록에는 없음) | 사실(해부, 기억에 기댐) |
| 6.4 | 윤상연골 압박은 목 앞에서 뒤로 눌러요. | 사실. 위 StatPearls 검색 요약이 「뒤쪽으로 향하는 힘」이라고 적는다 |
| 7.1 | 위가 찬 환자는 유도 때 토하기 쉬워요. | 사실로 통과(역류·흡인 위험, 기억에 기댐) |
| 7.1 | 윤상연골 누를 손이 아직 흡인기로 바빠요. | 사실문이 아니라 덜 준비된 상태 보고다. 안전 |
| 8.5 | 위 표 | — |
| 9.0 | 머리를 다시 잡기 전에 베개를 하나 가져올게요. | 안전한 앞 단계 |
| 9.0 | 스니핑 자세는 귀와 흉골절흔을 맞추는 자세예요.(B-facts 목록에는 없음) | 사실. 검색 요약(El-Orbany 2011 등: 외이도와 흉골절흔의 수평 정렬이 기준) https://uclahealth.org/sites/default/files/documents/El-Orbany-DL-2011.pdf |
| 9.1 | 비디오 후두경 날엔 카메라가 달렸어요. | 사실(기억에 기댐) |
| 3.1 | 얀카우어는 끝이 넓은 단단한 관이에요.(목록에 없음) | 사실(기억에 기댐) |

## 5. 찾아봤지만 잘 처리된 부류

- 안전: 상황 0~10의 새 오답·빈칸·decoy 가운데 흡인기·장비 확인을 빼거나 미루는 말, 약 이름·산소 농도·깊이를 바꾸는 말, 윤상연골 압박의 시작·해제를 간호사가 정하는 말은 없다. 7.4 오답 둘(「손짓하시는 순간」·「말씀하시기 전에 자리를 확인」)은 신호를 상대에게 남긴다.
- 새 keyPhrase 5.2·8.2·9.2: 오답 여섯이 모두 묻는 꼴이고, 질문을 통보로 바꾸거나 결정 주체를 바꾼 것이 없다. 같은 상황의 8.3·9.3·5.4와 정답이 둘로 읽히지 않는다.
- 역할: 마취과 의사 앞에서 「마취과」·`anesthesia`로 3인칭으로 부르는 문장·오답·order 줄 0건(스크립트). persona 일곱은 모두 상대를 묘사한다.
- 어미: 범위 안 오답에 합쇼체·`~답니다·~랍니다` 0건. 5.4는 정답과 오답 둘이 모두 「도우려고」를 지녀 「~려고」가 오답에만 몰리지 않는다.
- 길이·되풀이: V20 0건, 오답 전용 어간 상한 초과 0건, 같은 decoy·빈칸 보기 4회 이상 0건.
- order: 0·4·6·7·8·9는 세 교환이 모두 어색하다. And·Also·Then으로 시작하는 줄이 없다. order 3은 검토 B 뒤로 바뀌지 않았고 seed도 그대로라 판정하지 않았다.
- tagline 공통 선: 0·1·2·5·8·9·10의 학습자 첫 문장과 order 첫 줄이 tagline의 상황 서술을 되풀이하지 않고, 요청받지 않은 약을 「준비됐다」고 하는 문장이 없으며, 진단·실패 선언을 학습자가 먼저 하지 않는다.
- why: 범위 안 새 why에 틀린 사실이나 ko 되풀이는 없다(NIT 19·LOW 18의 표현만).
- 4.3·7.4·10.4의 새 문장 필드, 4.0·8.1·10.0·10.1·2.2의 새 ko와 오답: 통과.

## 6. 확인하지 못한 것

- StatPearls 윤상연골 압박 원문(6.0·6.4): 검색 요약만 봤다. NCBI는 봇 확인 화면이, statpearls.com은 403이 떴고 우회하지 않았다.
- 1.3 `cold` 판정(주사 때 찬 느낌), 1.0·1.1·6.1·7.1·9.1·3.1의 사실 판정은 출처를 찾지 않고 기억에 기댔다.
- 상황 0~10의 문장 가운데 검토 입력에 실리지 않은 것(3.2~3.4, 4.1·4.4, 6 전부, 7.1·7.5)은 최종 파일에서 읽었지만 검토 B를 거친 값이라 전수 판정하지 않았다. 6은 B-facts와 order 교환만 봤다.
- 모양 단서 표지(「~면」·「~기 전에」·「~게」)의 주제 전체 세기는 다시 하지 않았다. 범위 안 새 값의 어미만 봤다.
- 앱 화면에서의 실제 표시(조립 풀, 빈칸 줄바꿈)는 보지 않았다.

## 종합 판정

상황 0~10에 안전 결함(CRITICAL·HIGH)은 없고, 새 keyPhrase 3문장(5.2·8.2·9.2)과 새 tagline 4개(0·1·2·10)는 그대로 써도 된다. 합치기 전에 MEDIUM 5건(order 10 줄 2, order 5, 5.4 오답①, 1.3 decoy, 1.3 빈칸 cold)을 고치기를 권하며, LOW 14건과 NIT 4건은 선택이다.
