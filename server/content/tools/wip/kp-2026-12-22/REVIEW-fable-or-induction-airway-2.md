# or-induction-airway — Fable 독립 리뷰 (상황 11~20)

- 검토일 2026-12-22. 대상: `REVIEW-input-or-induction-airway-2.md`, `merge/or-induction-airway.yaml`(상황 11~20 전부 읽음), `B-facts-or-induction-airway.md`.
- 기준: `lesson_author_brief.md` v46 절, `pipeline/TASK.md` 「B — 덧붙여 지킬 것」과 실패 목록, `pipeline/REVIEW.md` v46 보강 검토 1~6·8, `fix-or-induction-airway-B.md` 「판정 기준」, `BRIEF.md` 「두 주제 공통」 네 줄.
- 기계 확인(merge yaml 전체를 `verify_lesson_content.py`의 `length_tell`·`_ko_stems`로 셈): V20 위반 0, 오답 둘 다 정답보다 긴 문장 0, W18(빈칸 오답·decoy 4회 이상) 0, W19(오답 전용 어간 6회 이상) 0. 상한 5에 닿아 있는 어간은 드릴·마스·카트·환자·거의·아직·나와·중이·낮아·혈압이다. 아래 제안 값 가운데 distractorsKo 9칸(14.2①·15.4②·16.1②·16.3①·17.4①·18.3①②·18.5②·20.4①), 빈칸 4곳(11.1·15.4·16.5·20.1), decoy 2개(18.5·20.4)를 모두 넣어 다시 세어도 V20 0·W18 0·W19 0이고, 오답 하나는 정답 길이 이하다. 제안 뒤 「손짓」이 5가 된다. 다른 리뷰어의 제안과 합칠 때 다시 세어야 한다. order 제안 줄은 낱말 수(15 이하)만 손으로 셌다.
- 결함 수: CRITICAL 0 · HIGH 0 · MEDIUM 8 · LOW 12 · NIT 7.

## 1. 고칠 것

### MEDIUM

1. **[MEDIUM] 15.4 빈칸 `Second ← Third·Fourth·Fifth` — ko 없이는 정답이 하나가 아니다.**
   - `Third attempt failed — are we moving to plan B?`는 장면에서 그대로 맞는 문장이다. tagline 15는 시도 횟수를 말하지 않고, 지침도 삽관을 3회까지 허용한다(DAS 2015, 검토 A F5). 세 번째 실패 뒤 계획 B로 가는 흐름이 오히려 더 전형적이다. `Fourth`·`Fifth`도 문법으로는 걸러지지 않는다.
   - 옛 문장에서도 같은 보기였지만, 문장이 질문 꼴로 바뀌어 이번 검토 범위다.
   - 제안: 빈칸을 `failed`로 옮긴다. `failed ← ['healed', 'clotted', 'failed', 'drained']`(정답 칸은 지금처럼 셋째). 넣어 읽으면 모두 뜻이 서지 않고, 주제에서 한 번씩만 쓰인다.

2. **[MEDIUM] 16.3 오답① 「기도로 넘어간 걸 빼내려고 지금 고개를 옆으로 돌리고 있어요.」 — 같은 상황 16.1의 정답 행동이다.**
   - TASK 실패 목록(묶음 6·7)의 「같은 상황 다른 문장의 정답(참인 다른 처치)을 오답으로 쓰면 정답 둘」에 그대로 걸린다. tagline 16이 `turn him to the side`를 요청했고, swap 16 정답도 두 일을 함께 말한다. 처치 동사(흡인)를 다른 처치로 바꾼 오답이기도 하다.
   - 제안: 「기도로 넘어간 걸 빼내려고 지금 깊이 흡인하는데 양이 많아요.」(처치 동사는 그대로 두고 덜 안심되는 보고로, 26자. ②가 21자라 길이 조건 충족). 시각만 바꾼 「아까부터 … 흡인하고 있어요」는 뜻이 정답과 갈리지 않아 버렸다.

3. **[MEDIUM] 16.1 오답② 「옆으로 돌리면 분비물이 입 밖으로 흘러요.」 — 새 ko와 뜻이 겹친다.**
   - ko가 「기도가 비워지도록 고개를 옆으로 돌리고 있어요」로 바뀌면서, 이 사실문이 정답의 방향(`to the side`)과 목적(`to clear it`)을 그대로 풀어 쓴 말이 됐다. 옛 ko 「없애 볼게요」일 때보다 가깝다. 「참인 사실은 정답 둘」(브리프 25주제 검토 항목)에 걸린다.
   - 사실 자체는 틀리지 않다(§3).
   - 제안: 「고개를 옆으로 돌렸는데도 계속 고여요.」(덜 안심되는 상태 보고, 17자. 정답 21자).

4. **[MEDIUM] 17.4 오답① 「혈압이 낮아요 — 아나필락시스로 대응할게요.」 — 간호사가 자기 관찰로 진단을 정하는 말이 된다.**
   - `Understood`(상대의 판단을 받았다는 표시)를 관찰로 바꾸고 정답 행동은 그대로 남겼다. 그래서 「혈압이 낮으니 아나필락시스로 대응한다」로 읽힌다. 지시문의 금지 목록 「간호사가 진단을 혼자 정하기」이고, 이 문장의 why가 가르치는 것(판단은 받아서 복창)과 반대다. 「혈압」 어간도 상한 5에 닿아 있다.
   - 제안: 「알겠습니다 — 아나필락시스라고 팀에 알릴게요.」(복창 틀 유지, `we're treating this as` 자리만 바꿈, 21자). 17.2(도움·카트 호출)와는 다른 말이다.

5. **[MEDIUM] 18.3 오답② 「백을 짜고 있어요 — 기도 경련이 풀리면 말씀해 주세요.」 — 같은 상황 18.0의 정답 행동(양압)이다.**
   - tagline 18이 양압을 요청했고 18.0이 「양압을 가하고 있어요」다. 백을 짜는 것이 그 양압이라 장면에서 참인 다른 처치다(같은 규칙, 정답 둘).
   - 제안: 「꽉 밀착시켜도 새고 있어요 — 기도 경련이 풀리면 말씀해 주세요.」(덜 안심되는 보고, 27자. 정답 25자).

6. **[MEDIUM] 18.3 오답① 「꽉 밀착시키고 있어요 — 산소포화도가 내리면 말씀해 주세요.」 — 알려 달라는 대상을 다른 지표로 바꿨다.**
   - TASK 실패 1번(확인·감시 대상만 다른 지표로 바꾼 오답)이다. 「산소포화도가 내리면」도 어색해서 표현만으로 걸러진다.
   - 제안: 「꽉 밀착시키고 있어요 — 기도 경련이 풀리면 손짓해 주세요.」(전달 방식만 바꿈, 25자). ②의 제안과 함께 쓰면 오답 하나가 정답 길이 이하다.

7. **[MEDIUM] 18.5 오답② 「약이 듣기 시작하면 산소포화도와 호흡음을 지켜볼게요.」 — 감시 항목 하나를 옆 항목으로 바꿨다.**
   - TASK 실패 1번(나열 항목 하나만 옆 항목으로)이다. 이 문장의 why가 일부러 넣었다고 설명하는 `heart rate`(석시닐콜린 뒤 서맥, §3)를 빼는 오답이다. 「호흡음을 지켜보다」도 맞지 않는 결합이다.
   - 제안: 「약이 듣기 시작하면 산소포화도와 심박수가 바뀔 수 있어요.」(감시 대상 둘을 그대로 둔 참인 사실문, 25자. ①이 23자이고 같은 행동 모양이라 길이·모양 조건 충족). 「소리 내어 읽을게요」처럼 동사만 바꾼 값은 지켜보는 일을 품어 정답 둘이 되므로 버렸다. 서맥 근거는 §3.

8. **[MEDIUM] order 14 줄 3·4와 14.4의 개수가 어긋난다.**
   - 14.4는 `two backup sizes`(예비 둘)이고 오답①이 「예비 세 사이즈」라 개수가 바로 그 문장의 시험 자리다. 그런데 order 줄 3은 `a second size`(예비 하나), 줄 4는 `either one`(모두 둘)이다. 같은 상황에서 예비가 둘이라고 배우고 순서 카드에서는 하나라고 읽는다.
   - 제안(14.4는 그대로 두고 order를 맞춤):
     - 줄 3 `Besides that one, I've got two backup sizes here just in case.` · 「그것 말고도 만약을 대비해 예비 두 사이즈를 여기 뒀어요」
     - 줄 4 `I'll have whichever one you call for in your hand right away.` · 「부르시는 것을 바로 손에 쥐어 드릴게요」
     - why의 「만약을 대비한 한 사이즈를 더 알리고」 → 「만약을 대비한 예비 두 사이즈를 알리고」
   - 인접 교환은 그대로 막힌다(줄 3 `that one`은 줄 2, 줄 4 `whichever one`은 줄 3을 가리킨다).

### LOW

9. **[LOW] 15.4 오답② 「두 번째 시도도 실패했어요 — 산소포화도가 떨어지고 있어요.」**
   - 뒤 절이 같은 상황 15.3의 정답 앞 절과 같은 말이고, 질문을 서술로 바꿨다. 안전 문제는 없고 ①이 질문 꼴이라 모양 조건은 채운다.
   - 제안: 「두 번째 시도도 실패했어요 — 계획 B는 후두마스크인가요?」(질문 꼴 유지, 25자).

10. **[LOW] order 20 줄 4 `And the surgeon is here now, at the head of the bed.` — `And`로 시작하고 3↔4 교환이 자연스럽다.**
    - 줄 2(도움 호출) 뒤에 줄 4가 와도, 그 뒤에 줄 3 `While they come, …`이 와도 읽힌다. 검토 B가 쓴 줄이지만, 지시문이 범위 안 order의 인접 교환 전부를 보라고 해 적는다.
    - 제안: 줄 4 `The surgeon is here now, at the head of the bed by that kit.` · 「외과의가 지금 그 키트 옆, 침대 머리맡에 와 있어요」(14단어, `that kit`이 줄 3을 가리킴).

11. **[LOW] order 13 줄 2 `With his mom there, …` — 줄 1 질문의 답을 「예」로 전제한다.**
    - 브리프의 「앞 질문의 답을 '예'로 전제한 order 줄」이다. 보호자 동석은 거절될 수 있는 물음이다(검토 A F10: 최종 결정은 마취과 의사, 기관마다 다름).
    - 같은 꼴인 order 12 줄 2 `With that confirmed`는 tagline이 이미 22를 말했고 「확인됐다」는 조건을 줄이 스스로 밝히므로 통과로 봤다. order 14 줄 2 `The size you asked for`는 어떤 답이 와도 맞는 전제라 통과다.
    - 제안: 줄 2 `Either way, I'll help you keep the mask gentle on his face.` · 「어느 쪽이든 마스크를 부드럽게 대도록 도와드릴게요」. `Either way`가 줄 1의 물음을 가리켜 1↔2가 막히고, 줄 3 `To help with that`도 그대로 이어진다.

12. **[LOW] order 16 줄 2↔3 교환이 읽힌다.**
    - 줄 2 `While I suction, …`과 줄 3 `Once it's clear, …`이 둘 다 줄 1만 가리킨다. 줄 1 → 줄 3 → 줄 2 → 줄 4도 자연스럽다. 줄 2~4는 검토 B가 본 값 그대로다.
    - 제안: 줄 3 `With both going, I'm ready to help you secure the airway once it's clear.` · 「둘 다 하고 있으니, 깨끗해지면 기도 고정을 도울 준비 됐어요」(14단어, `both`가 줄 1의 흡인과 줄 2의 고개 돌리기를 가리킴).

13. **[LOW] order 17 줄 3↔4 교환이 약하게 읽힌다.**
    - 줄 4 `Here's the epinephrine you asked for.`에 앞 줄을 가리키는 말이 없어, 줄 2 뒤에 와도 읽힌다.
    - 제안: 줄 4 `Out of those, here's the epinephrine you asked for.` · 「그중에서 요청하신 에피네프린 여기 있어요」.

14. **[LOW] 18.5 decoy `stay on the screen` — 새 chunks의 어느 자리와도 모양이 다르다.**
    - 옛 문장(`Sats should / come back up / …`)의 동사구 자리에 맞춘 조각이다. 새 chunks는 명사구·부사절뿐이라 모양만 보고 걸러진다(TASK 실패 7번).
    - 제안: `and name band`(`and heart rate` 자리, 넣어 읽으면 뜻이 서지 않음, 주제에서 처음 쓰는 조각).

15. **[LOW] 20.4 decoy `at the desk` — 넣어 읽으면 자연스러운 다른 문장이다.**
    - `Understood — surgical airway now, I'll clear space at the desk.` 수술실에는 순회간호사 책상이 실제로 있어, 위기에서 머리맡을 떠나 다른 일을 하는 말로 읽힌다(검토 B 판정 기준 ③의 실패 목록). 의심 정도는 중간이다.
    - 제안: `at the ankle`(같은 자리·같은 모양, 뜻이 서지 않음).

16. **[LOW] 14.2 오답① 「윤활제는 삽입 직전에 발라 둬요.」 — 사실은 맞지만 14.1과 어긋난다.**
    - 14.1 정답은 예비 후두마스크에 윤활제를 이미 발랐다는 보고다. 같은 상황에서 「삽입 직전에 바른다」는 사실문을 읽으면 14.1이 틀린 관행으로 보인다. 「직전에 발라 둬요」도 말이 맞지 않는다.
    - 제안: 「윤활제는 물에 녹는 젤로 골라 써요.」(수용성 윤활제, §3 Merck Manual. 15자).

17. **[LOW] 20.1 빈칸 `head ← foot·stylet·corner` — `foot`이 ko 없이는 맞는 문장이다.**
    - `The surgeon is at the foot of the bed now.`는 문법과 뜻이 모두 선다. 이번에 바뀐 보기는 `stylet`뿐이고 `foot`은 검토 B가 둔 값이다. B 기준(빈칸에 넣어 그럴듯한 다른 보고가 되면 실패)으로도 걸린다. 의심 정도는 중간이다.
    - 제안: `foot` → `cuff`(`at the cuff of the bed`는 뜻이 서지 않음).

18. **[LOW] 16.5 빈칸 `clear ← dry·short·sterile` — `dry`가 흡인 뒤 장면에서 그럴듯하다.**
    - `The airway looks dry now — it's your call when to secure it.` 의심 정도는 낮다(B가 옛 문장에서 통과시킨 보기).
    - 제안: `dry` → `sutured`는 W18 상한(3회)에 닿아 있어 안 된다. `stapled`를 쓴다.

19. **[LOW] context 18 어색한 장면의 fix가 「잘 되는지 모르겠다」는 정보를 지운다.**
    - 어색한 장면 `…but I'm honestly not sure it's working yet.`의 fix가 `Tight seal — positive pressure on.`이다. 말이 긴 것이 문제인 장면인데, 고친 말은 밀착이 됐다고 단정한다. 환기가 안 들어간다는 것은 그 순간 알려야 할 관찰이다.
    - 제안: 어색한 장면의 뒤 절을 `…, and I'll keep holding it just as tight as I possibly can.`으로 바꿔 정보 없이 길기만 한 말로 만든다. fix는 그대로 둔다.

20. **[LOW] 11.1 빈칸 `level ← above·below·behind` — 오답 셋이 모두 문법으로 걸러진다(범위 경계).**
    - `His ear is now above with the sternal notch.`처럼 `with` 때문에 셋 다 틀린 영어다. 이번에 바뀐 것은 chunks뿐이고 빈칸은 검토 B 값이다.
    - 제안: 빈칸을 `ear`로 옮긴다. `ear ← ['knee', 'heel', 'elbow', 'ear']`(정답 칸은 지금처럼 넷째). `knee`·`elbow`는 주제 빈칸 오답으로 2회씩, `heel`은 1회 쓰여 W18 상한(3회) 안이다.

### NIT

21. **[NIT] 18.5 why 「회복을 장담하는 대신 …」** — 옛 문장(`Sats should come back up`)을 아는 사람만 이해하는 표현이다. 「I'll watch로 내가 지켜볼 것을 말하고, heart rate까지 넣어 약 뒤의 변화를 놓치지 않아요.」로 줄이면 된다.
22. **[NIT] 20.4 오답① 「목 주변을 밝힐게요.」** — 「밝히다」가 조명 뜻으로 바로 읽히지 않는다. 「목 주변을 비출게요.」(글자 수 같음).
23. **[NIT] 장면과 먼 빈칸 보기:** 14.3 `bedpan`, 17.3 `rehab`, 19.1 `tibia·fracture·patella`, 12.3 `coughs`. 모두 넣어 읽으면 틀린 말이라 정답은 하나다. 다만 병동·정형외과 낱말이라 읽기만 해도 걸러진다.
24. **[NIT] 12.3 오답② 「테이프가 입술 기준 22예요 — 맞나요?」** — 뜻이 서지 않아 듣지 않고도 걸러진다. 깊이 기준·숫자를 바꾸지 않으면서 쓸 안전한 대안을 찾지 못해 값은 제안하지 않는다.
25. **[NIT] 18.4 오답② 「석시닐콜린은 근이완제예요.」와 18.1 오답② 「석시닐콜린은 근육을 이완시키는 약이에요.」** — 같은 상황에서 같은 사실을 두 번 쓴다.
26. **[NIT] 18.4 빈칸 `Give ← Show·Tell·Hand`** — 새 문장 끝에 `in your hand`가 생겨, 보기 `Hand`가 문장 안 낱말과 겹친다(`Hand me a second and … in your hand`). 겹침만으로 걸러진다. `Hand` → `Lend`.
27. **[NIT] 13.4 빈칸 `inside`** — `stay right inside him`은 틀린 말이지만 읽기에 거북하다. `across`(문법으로 걸러짐)보다는 낫다고 보아 값은 제안하지 않는다.

## 2. seed가 바뀐 상황별 판정

### 15. 삽관 실패 저산소
- tagline·persona: **그대로.** 마취과 의사가 할 말이고, 15.0(카트·지원 호출)이 두 요청의 답이다. 산소포화도 서술이 빠져 15.3·order 줄 1이 되풀이가 아니다. persona는 상대를 묘사한다.
- 문장·뉘앙스·order 역할: **맞음. 고칠 곳은 15.4 빈칸(1번)과 오답②(9번).** 15.4 `Second attempt failed`는 tagline이 실패를 먼저 말한 뒤라 공통 선 4에 걸리지 않는다. 15.1은 14.0·order 15 줄 4와 말이 다르고(준비 보고에 `if you want`로 결정을 넘김), swap·slider와 정답이 둘로 읽히지 않는다. 3인칭 호칭 없음. order 인접 교환 셋 모두 막힘.

### 17. 유도 중 아나필락시스
- tagline·persona: **그대로.** 진단과 요청 둘(에피네프린, 약제 중단)이 상대의 말로 남았고 17.0·17.1·17.5가 요청의 답이다.
- 문장·뉘앙스·order 역할: **맞음. 고칠 곳은 17.4 오답①(4번), order 줄 4(13번).** swap 17 새 값은 정답이 요청받은 일(중단)과 용량 질문이고 notes가 맞다. context 17의 `Could this be anaphylaxis?`는 질문 꼴이고 장면 카드라 새 tagline과 부딪히지 않는다. order가 tagline의 첫 요청인 약제 중단을 다루지 않는 점은 결함으로 보지 않았다.

### 18. 후두경련 발생
- tagline·persona: **그대로.** 지시 넷이 길지만 18.0(양압)·18.1(석시닐콜린)·18.2(산소 100%)·order 줄 2(턱 밀어 올리기)가 모두 「요청받은 일의 보고」로 읽힌다. 진단은 상대가 말하고 slider 18이 그 선을 가르친다.
- 문장·뉘앙스·order 역할: **맞음. 고칠 곳은 18.3 오답 둘(5·6번), 18.5 오답②(7번)·decoy(14번), context 18(19번).** order 줄 2 ko 「…더하고 있어요」는 en 진행형과 맞다. 줄 3 `drawn up and ready` 뒤에 줄 4 `Give me a second`가 오는 것은 조금 어긋나지만(준비됐는데 잠깐 기다리라는 말) 손에 건네기까지의 시간으로 읽혀 결함으로 올리지 않았다. 한 사람이 밀착·턱 밀어 올리기·약 뽑기를 다 하는 것은 현실과 멀지만 검토 A·오너 결정 범위다.

### 19. 산소포화도 급강하
- tagline·persona: **그대로.** `He doesn't look right`는 상대가 할 수 있는 말이고, 학습자의 19.3(산소가 떨어지는데 이유를 모름)이 관찰을 보태는 말로 이어진다. 19.0·19.1이 두 요청의 답이다.
- 문장·뉘앙스·order 역할: **맞음. 고칠 곳 없음.** 19.2 오답 둘은 「지금 부른다」를 그대로 두고 이유만 바꿔, 조건을 붙이거나 미루지 않는다. 정답과 같은 「~수 있으니」 꼴이라 모양 단서도 없다. swap 19·15.0·15.3과는 같은 연습(지금 부른다)이고 서로 부딪히지 않는다. order 19에 도움 요청 줄이 없는 것은 어긋남이 아니다.

### 20. 외과적 기도 준비
- tagline·persona: **그대로.** `get the surgeon here now`가 20.1(외과의 도착 보고)의 요청이 된다.
- 문장·뉘앙스·order 역할: **맞음. 고칠 곳은 order 줄 4(10번), 20.4 decoy(15번), 20.1 빈칸(17번).** 20.3은 tagline의 실패 선언을 그대로 담지만 「팀에 전하겠다」는 말이라 학습자의 선언이 아니다. order 줄 2 `As I tell them`은 동시를 말해 도움 요청을 늦추는 말로 읽히지 않는다.
- 오너 확인(결함 아님): order 줄 1(=20.3)이 tagline 앞 절을 낱말 그대로 되풀이한다. 오너가 승인한 값이라 판정에서 뺐다.

## 3. 출처 확인 — 사실문 오답

WebFetch는 본문을 작은 모델이 읽고 인용해 돌려준다. 「원문 읽음」은 그 인용을 받았다는 뜻이다(16.1의 PDF는 직접 읽었다). NCBI(StatPearls·PubMed) 본문은 자동 조회가 막혀 열지 못했다.

| 문장 | 오답 | 출처 | 확인 수준 | 판정 |
|---|---|---|---|---|
| 14.2① | 윤활제는 삽입 직전에 발라 둬요. | Teleflex LMA Protector Quick Reference(`teleflex.com/…/AM_SUP_LMA-Protector-Quick-Reference_DS_MC-001718.pdf`): 「just prior to insertion」 · Merck Manual 「How To Insert a Laryngeal Mask Airway」(https://www.merckmanuals.com/professional/critical-care-medicine/how-to-do-other-airway-procedures/how-to-insert-a-laryngeal-mask-airway) | Teleflex Protector 문구는 검색 요약 / Merck는 원문 읽음(시점은 「삽입 전」까지만) / Teleflex LMA Supreme User Guide PDF는 직접 읽음(「Generously lubricate the posterior surface of the cuff and airway tube」, 시점 문구 없음) | 사실로 봄. 14.1과 어긋남(16번, LOW) |
| 14.1② (B-facts) | 윤활제는 커프 뒷면에 발라요. | Merck Manual 같은 글: 「lubricant to the posterior surface of the distal mask and cuff」 | 원문 읽음 | 사실 |
| 15.1② | 후두마스크는 성대 위쪽에 놓여서 산소를 넣어 줘요. | Merck Manual 같은 글: 「the mask will overlie the laryngeal opening」 · Wikipedia 「Laryngeal mask airway」(https://en.wikipedia.org/wiki/Laryngeal_mask_airway): 성문 위에서 밀봉 · StatPearls NBK482184 | Merck·Wikipedia 원문 읽음 / StatPearls 검색 요약 | 사실. 안전 문제 없음 |
| 16.1② | 옆으로 돌리면 분비물이 입 밖으로 흘러요. | NHS Scotland 「Management of Regurgitation and Suspected Aspiration」(https://rightdecisions.scot.nhs.uk/media/1969/regurgitation-and-suspected-aspiration-of-gastric-contents-december-2020.pdf): 「head down position with left lateral tilt」, 「Suction any material from the oropharynx」 | 원문 읽음(산과 지침, 몸을 기울이는 체위). **고개만 돌려 배액한다고 쓴 1차 출처는 확인 못 함** | 방향은 맞고 해 없음. 정답과 뜻이 겹침(3번) |
| 17.4② | 아나필락시스는 혈압을 크게 낮춰요. | NAP6, Harper 외 BJA 2018(https://eprints.whiterose.ac.uk/id/eprint/132989/): 처음 나타난 징후로 저혈압 46%, 「All patients were hypotensive during the episode」 | 초록 읽음 | 사실 |
| 18.1②·18.4② | 석시닐콜린은 근육을 이완시키는 약이에요. / 근이완제예요. | DailyMed ANECTINE 라벨(https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0b990f84-9515-44bd-a97d-a97bbead065c): 「short-acting depolarizing neuromuscular blocker」, 적응증 「skeletal muscle relaxation」 | 원문 읽음 | 사실. 18.4는 새 문장에도 사실문 ②가 남아 있음(25번 NIT) |
| 18.5 why | heart rate(약 뒤 서맥) | 같은 라벨 5.6항: 소아에서 서맥이 더 흔함 | 원문 읽음 | 사실 |
| 15.3②·15.5②·19.0② (B-facts) | 청색증 / 응급 카트 내용물 / 백 환기 방법 | 찾지 않음 | **확인 못 함(기억에 기댐)** | 일반 지식으로 사실, 해 없음 |
| 19.2② | 심박수도 느려질 수 있으니 … | 검색 결과 요약만 봄: 마취 참고서가 서맥을 저산소의 늦은 징후로 들고, 소아 마취 연구(https://pubmed.ncbi.nlm.nih.gov/27290971/)가 「bradycardia is a late manifestation of hypoxemia」로 결론 | 검색 요약(본문 열지 않음) | 사실로 봄. 도움 요청은 그대로라 안전 |
| 14.5②·15.2① (B-facts) | 포장을 미리 뜯어 둘게요 / 답이 늦어요 | — | 사실문이 아니라 행동·상태 보고 | 안전 문제 없음 |

- 6.0·8.5·7.3·10.1은 상황 0~10이라 이 리뷰 범위 밖이다.

## 4. 찾아봤지만 잘 처리된 부류

- **다시 자른 chunks의 decoy(11.1·12.0·13.0·13.2·14.1·15.2·18.0·18.1·18.2·19.0):** 자리마다 넣어 읽었다. ko에 맞는 다른 문장이나 위험한 지시가 되는 조립은 없다. 13.0 `and wave to him`·13.2 `as he sits`·18.1 `and counted`는 자연스럽게 읽히는 자리가 있지만 ko와 다르고 해가 없다. 18.0 `with a tight knot`·18.2 `to one hundred degrees`는 정답 조각과 낱말이 겹쳐도 뜻이 서지 않아 농도·밀착을 바꾸는 지시가 되지 않는다. 19.0 `with a lighter bag`은 2번 자리에서 산소 구절을 대신하지만 실제 처치로 읽히지 않는다.
- **메인 세션이 표시한 decoy:** 12.3 `The drape`, 15.4 `— are we draping`, 17.4 `on the screen`, 18.3 `when the drape`, 20.3 `the whole tray`는 뜻이 서지 않는 조립뿐이다. 16.3 `from the left side`와 17.5 `you labeled`는 자연스러운 문장이 되지만 ko와 다르고 실패 목록에 걸리지 않는다. 18.4 `on your tray`는 「트레이에 있을 거예요」라는 학습자 자신의 말이라 다른 지시로 읽히지 않는다(오답①과 같은 내용, 해 없음). 걸린 것은 18.5·20.4뿐이다.
- **새 keyPhrase 15.1:** 오답① 「시간을 버실 수 있게」는 들리는 자리(`reoxygenate`)의 참인 다른 목적이라 허용 틀이고 정답 둘이 아니다. ②는 사실이다(§3). 빈칸 cauterize·irrigate·sterilize는 넣어 읽으면 모두 틀린 말이다. decoy `with the tape`는 1번 자리에서 문법은 서지만 ko에 없는 내용이 붙는다.
- **en이 바뀐 문장의 오답 ①~⑥(위에 올리지 않은 것):** 12.3①(묻는 말만 바꿈)·13.4 둘(사람·자리)·14.3 둘(색깔·후두경: 장면에서 그럴듯한 확인 대상이 아니라 통과)·14.4 둘(개수·둔 곳)·16.3②(「입에 고인 걸」)·16.5 둘(깊이·입 안: 정하는 사람은 그대로)·17.5 둘(①은 「혈압용」이 어색하지만 약 이름·건넴은 그대로, ②는 참인 사실문)·19.4 둘·20.3 둘(검토 B가 통과시킨 옛 오답의 틀 그대로)·20.4②(침대 주변)는 틀 유지·길이·들리는 자리·뜻 다름·뒤집기 아님·안전을 모두 채운다.
- **18.4 오답① 「잠깐만요, 석시닐콜린을 곧 트레이에 놓아 드릴게요.」:** 통과. 건네는 자리(`in your hand`)만 바꿨고 들리는 자리다. 약 이름·시점은 그대로이고, 약을 늦추거나 간호사가 투여하는 말이 아니다. 「손에 건넴」과 뜻이 분명히 다르다.
- **16.5 decoy `The monitor`:** 0번 자리에 넣으면 `The monitor looks clear now — it's your call when to secure it.`가 되어 문법은 선다. 다만 뒤 절의 `it`이 가리킬 말이 없어지고 ko(기도)와 다르다. 검토 B가 고른 값이고 통과로 봤다.
- **새 keyPhrase 19.2:** 오답 둘·decoy `quietly`(넣을 자리는 끝 하나뿐이고 뜻이 서지 않음)·why·tag 통과.
- **빈칸(ko 없이 틀린 말인지):** 12.1·12.2·12.4(scalpel·stylet·gauze)·12.5·13.1·14.0·15.1·16.0·16.3·17.5·18.1·18.3·18.5·19.4·20.0·20.3·20.4는 넣어 읽으면 모두 틀린 말이고 관사·문법 단서가 없다. 17.4(dehydration·pneumonia·infection)는 문장만 보면 넷 다 문법이 서지만, 상황 제목과 tagline이 진단을 말해 장면에서는 하나로 정해진다. 걸린 것은 15.4(1번)이고, 20.1·16.5·11.1은 LOW로 적었다.
- **질문 꼴 문장의 오답(12.3·13.4·14.3·15.4·16.5):** 질문을 통보로 바꾸거나 결정하는 사람을 바꾼 오답은 없다. 13.4·14.3은 오답 둘 다 질문 꼴이다.
- **모양 단서:** 19.4는 오답①이 「~니 회로를 확인해요」 청유를 그대로 둬서 정답만 청유로 남지 않는다. 범위 안 오답에 합쇼체·`~답니다`는 없다. 「~려고」는 16.3 정답과 오답 둘에 똑같이 있다.
- **why:** 범위 안 새 why는 사실이고 ko를 되풀이하지 않는다. 걸린 것은 18.5(21번 NIT)뿐이다.
- **3인칭·역할:** 학습자 대사·order·swap 보기 가운데 마취과 의사나 CRNA를 그 앞에서 3인칭으로 부르는 말은 없다. why·notes의 「마취과」는 해설이다. 13은 상대가 마취과 의사이고 13.4·order가 그에게 묻는 말로 맞다.
- **order 12·14·15·18·19:** 인접 교환이 모두 막힌다. 12 줄 2·14 줄 2의 전제는 11번에 적은 이유로 통과다.
- **slider 12·16·18, swap 16·17, context 20:** 정답이 하나이고 notes가 보기와 맞다. swap 16은 tagline이 요청한 두 일을 하는 보고라 새 tagline·keyPhrase와 반대로 가르치지 않는다.
- **tagline 공통 선 네 줄(15·17·18·19·20):** 학습자의 첫 keyPhrase가 상황 서술을 되풀이하는 곳 없음, 요청 없는 약·처치를 「준비됐다」고 하는 곳 없음(17.1의 수액은 간호사 준비물로 봄), 진단·실패 선언을 학습자가 먼저 하는 곳 없음.

## 5. 확인하지 못한 것

- StatPearls·PubMed 본문(자동 조회 차단). 15.1②는 Merck·Wikipedia로, 17.4②는 eprints 초록으로 대신했다.
- Teleflex 「삽입 직전」(just prior to insertion) 문구는 검색 요약만 봤다. 직접 읽은 LMA Supreme User Guide에는 바르는 면만 있고 시점 문구가 없다.
- 고개만 옆으로 돌리는 것의 배액 효과를 쓴 1차 출처.
- 15.3②·15.5②·19.0②는 출처를 찾지 않고 기억으로 판정했다. 19.2②는 검색 요약만 봤다.
- DAS 2025 본문은 열지 않았다. 15.4의 「3회까지」는 검토 A가 읽은 DAS 2015 기준이다.
- 제안 값은 V20·W18·W19만 스크립트로 셌다. `verify_one_theme`·kpcheck는 돌리지 않았다(파일을 고치지 않음).
- 상황 0~10의 값과 단어 은행은 보지 않았다.

## 종합 판정

**조건부 통과** — 안전을 직접 해치는 값(CRITICAL·HIGH)은 없고, seed 5상황의 tagline·persona는 모두 그대로 둘 수 있다. 다만 MEDIUM 8건(15.4 빈칸, 16.1②, 16.3①, 17.4①, 18.3 오답 둘, 18.5②, order 14 개수)은 정답 둘·감시 대상 바꾸기·역할 경계 기준에 걸리므로 반영한 뒤 내보내는 것이 맞다.
