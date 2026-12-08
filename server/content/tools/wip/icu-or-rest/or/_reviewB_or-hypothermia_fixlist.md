## 상황별 고칠 것 — 149건 (안전 48 · 정답 둘 28 · 기타 73)
오답1 63(안전 14 · 정답둘 10 · 기타 39) · 빈칸 31(안전 21 · 정답둘 9 · 기타 1) · decoy 15(안전 8 · 정답둘 6 · 기타 1) · 오답2 26(안전 4 · 정답둘 3 · 기타 19) · order 14(안전 1 · 정답둘 0 · 기타 13)

문장 88개 · order 14장. 값은 전부 사본 `_reviewB_or-hypothermia_after.yaml`에 들어 있습니다. [안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것이고, 모양은 오답 두 칸(S 같은 틀·세부·덜 안심되는 상태 / W 더 엄격·넓은 범위 / P 앞 단계 / N 뒤 단계 / F 사실) 전→후입니다(전은 검토 B가 224칸을 손으로 매긴 `_reviewB_or-hypothermia_tags.py` — 저작자 notes의 사실 둘 29문장과 같음을 assert로 확인). 빈칸 선택지 순서는 사본과 같고 정답 칸 자리는 원래와 같습니다.

### 0. 중심 체온 지속 감시
- **0.0** `Let's monitor her core temperature continuously.` — 그녀의 심부 체온을 지속적으로 감시합시다.  (모양 PF→WF)
  - 오답1 [기타] "그녀의 심부 체온을 감시할 탐침을 붙입시다." — 「…감시할 탐침을 붙입시다」 — 관형절 앞 단계 꼴(「~할 X를 …」, 정답 ko에는 0인데 오답 칸에 43). 범위(그녀 → 모든 수술)만 넓힌 같은 요청 꼴(W)로 — 감시 간격·확인 대상(중심 체온)은 그대로라 안전
    - 새 값: **"모든 수술에서 심부 체온을 지속적으로 감시합시다."**
  - 빈칸 [안전] skin / oral / room / core (정답 core) — skin·oral·room — 'monitor her skin/oral/room temperature continuously'는 중심 체온 대신 다른 온도를 지속 감시하는 그럴듯한 지시(확인 대상 바꾸기). 세 칸 모두 같은 자리에서 뜻이 서지 않는 말로
    - 새 값: answer `core` · baseline / target / discharge / core
- **0.1** `I'll watch for any downward trend.` — 하강 추세가 있는지 지켜볼게요.  (모양 PF→PF)
  - 빈칸 [안전] upward / inward / downward / forward (정답 downward) — upward — 'I'll watch for any upward trend'는 하강 대신 상승을 지켜보는 방향 뒤집기 지시
    - 새 값: answer `downward` · weekly / inward / downward / forward
- **0.2** `Keeping her normothermic is the goal.` — 정상체온을 유지하는 것이 목표예요.  (모양 SF→SF)
  - 빈칸 [정답둘] goal / risk / rule / cost (정답 goal) — rule — 'Keeping her normothermic is the rule'은 정상체온 유지가 원칙이라는 말로 장면에서 그대로 맞음
    - 새 값: answer `goal` · goal / risk / problem / cost
- **0.4** `We can't afford to lose track of even a small drop.` — 작은 하강조차 놓치면 안 돼요.  (모양 FF→WF)
  - 오답1 [기타] "작은 하강도 곡선에 바로 남아요." — 오답 둘 다 사실문(저작자 29 가운데)이고 두 오답이 서로 거의 같은 말(곡선에 바로 남아요 / 선으로 그려져요). 같은 금지 틀에서 '놓치기'를 '보고 늦기'로 바꾼 더 엄격한 말(W) — 원리를 거꾸로 가르치지 않음
    - 새 값: **"작은 하강조차 보고가 늦으면 안 돼요."**
- **0.5** `I'll flag it to the team if the trend keeps dropping.` — 추세가 내려가면 팀에 바로 알릴게요.  (모양 SF→SF)
  - decoy [안전] `at the console` — 'at the console' — 2번 자리에 넣으면 'I'll flag it at the console if the trend keeps dropping'으로 팀에 알리는 대신 모니터 콘솔에 표시만 하는 말(보고 대상 바꾸기). 2번 자리에 들어가도 대상·시점을 바꾸지 않는 말투 조각으로('out loud'는 '팀에'와 같은 뜻이 되어 피함)
    - 새 값: `politely`

### 1. 가온 담요 적용
- **1.0** `Let's place the forced-air warmer now.` — 지금 강제 온풍식 온풍기를 놓읍시다.  (모양 PP→PF)
  - 오답1 [기타] "온풍기 놓을 자리에 시트를 깔아 놓읍시다." — 「온풍기 놓을 자리에 시트를 깔아 놓읍시다」 — 관형절 앞 단계 꼴. 앞 단계는 남기되 표지를 정답 쪽에도 있는 「~기 전에」로
    - 새 값: **"온풍기를 놓기 전에 피부를 살핍시다."**
  - 오답2 [기타] "지금 온풍기 호스 끝을 잡읍시다." — 「지금 온풍기 호스 끝을 잡읍시다」 — 오답1과 두 칸 모두 앞 단계(문장당 하나 규칙). 참인 사실문으로 — 호스를 담요에 연결해 쓴다는 13.2 쟁점의 바른 쪽
    - 새 값: **"강제 온풍식 온풍기는 담요에 연결해 써요."**
- **1.1** `Active warming keeps her temperature up.` — 능동 가온이 체온을 유지시켜 줘요.  (모양 SF→SF)
  - 오답2 [기타] "능동 가온은 전원이 필요해요." — 「능동 가온은 전원이 필요해요」 — 오답에 「~해요」로 끝나는 칸이 원본 20/224(정답 5/112)로 몰림 — 정답이 「~해요」가 아닌 문장의 「~해요」 오답을 같은 뜻의 다른 어미로. 같은 참인 사실을 다른 어미로
    - 새 값: **"능동 가온 장치는 전기로 돌아가요."**
- **1.3** `Let's cover her quickly before we lose any body heat.` — 체온을 잃기 전에 얼른 덮읍시다.  (모양 PF→PF)
  - 오답1 [기타] "얼른 덮을 천을 가져옵시다." — 「얼른 덮을 천을 가져옵시다」 — 관형절 앞 단계 꼴. 표지 없는 앞 단계로
    - 새 값: **"얼른 담요를 가져옵시다."**
  - decoy [안전] `at the foot` — 'at the foot' — 2번 자리에 넣으면 'Let's cover her at the foot before we lose any body heat'로 발치만 덮는 말(노출 늘리기). 2번 자리에 들어가도 덮는 범위를 줄이지 않는 조각으로
    - 새 값: `with the warm one`

### 2. 가온 수액 적용
- **2.0** `Let's warm the IV fluids before infusing.` — 주입하기 전에 정맥 수액을 데웁시다.  (모양 PS→PS)
  - 오답1 [기타] "정맥 수액을 데울 기기 전원을 연결합시다." — 「정맥 수액을 데울 기기 전원을 연결합시다」 — 관형절 앞 단계 꼴(되풀이 상한에 걸린 '데울'·'전원'도 줄임). 표지 없는 앞 단계로
    - 새 값: **"정맥 수액 가온기를 꺼내 옵시다."**
- **2.1** `Cold fluids drop the core temperature fast.` — 차가운 수액은 심부 체온을 빠르게 떨어뜨려요.  (모양 FF→FS)
  - 오답2 [기타] "차가운 수액 백은 겉이 차갑게 느껴져요." — 오답 둘 다 사실문이고 오답2 「차가운 수액 백은 겉이 차갑게 느껴져요」는 뻔한 말. 같은 원리의 다른 참인 결과(떨림)를 같은 틀로(S)
    - 새 값: **"차가운 수액은 환자에게 떨림을 일으켜요."**
- **2.2** `I'll set up the fluid warmer now.` — 지금 수액 가온기를 준비할게요.  (모양 PS→WS)
  - 오답1 [기타] "수액 가온기를 놓을 자리를 준비할게요." — 「수액 가온기를 놓을 자리를 준비할게요」 — 관형절 앞 단계 꼴. 개수만 바꾼 같은 약속 꼴(W)로
    - 새 값: **"수액 가온기를 두 대 준비할게요."**
- **2.3** `Let's make sure every bag is warmed before it goes in.` — 들어가기 전에 모든 백이 데워졌는지 확인합시다.  (모양 SP→NP)
  - 오답1 [정답둘] "들어가기 전에 모든 백을 데웠는지 둘이 확인합시다." — 「들어가기 전에 모든 백을 데웠는지 둘이 확인합시다」 — Let's(우리가 함께)와 겹쳐 '둘이'가 뜻을 가르지 못해 정답과 같은 말로 읽힘. 확인을 조건절에 남긴 뒤 단계(N)로
    - 새 값: **"모든 백이 데워졌는지 확인하면 걸어 둡시다."**
  - 오답2 [기타] "모든 백이 데워졌는지 확인할 온도계를 꺼냅시다." — 「…확인할 온도계를 꺼냅시다」 — 관형절 앞 단계 꼴. 표지를 정답과 같은 「~기 전에」로 둔 앞 단계로
    - 새 값: **"들어가기 전에 모든 백을 보온함에 넣읍시다."**
  - 빈칸 [안전] warmed / labeled / opened / hung (정답 warmed) — labeled·hung — 'make sure every bag is labeled/hung before it goes in'은 온도 대신 라벨·걸기를 확인하는 그럴듯한 지시(확인 대상 바꾸기). opened는 뜻이 서지 않아 둠
    - 새 값: answer `warmed` · warmed / priced / opened / folded
- **2.4** `I'll check the fluid temperature before infusing.` — 주입 전에 수액 온도를 확인할게요.  (모양 PP→NP)
  - 오답1 [기타] "수액 온도계를 먼저 꺼낼게요." — 「수액 온도계를 먼저 꺼낼게요」 — 오답2 「…온도계 전원을 켤게요」와 두 칸 모두 앞 단계(문장당 하나 규칙). 확인을 조건절에 남긴 뒤 단계(N)로
    - 새 값: **"수액 온도를 확인하면 주입할게요."**
  - 빈칸 [안전] capacity / pressure / pattern / temperature (정답 temperature) — pressure — 'I'll check the fluid pressure before infusing'은 온도 대신 압력을 보는 그럴듯한 확인(확인 대상 바꾸기)
    - 새 값: answer `temperature` · capacity / price / pattern / temperature
  - decoy [안전] `on the pump` — 'on the pump' — 3번 자리에 넣으면 'I'll check the fluid temperature on the pump'로 주입 전 시점이 빠지고 온도를 재지 않는 펌프에서 확인하는 말(확인 위치·시점 바꾸기)
    - 새 값: `for the chart`
- **order** [기타] 3↔4 교환('We need it running the whole case.'가 3줄 앞)이 자연스러움. 4줄이 3줄의 백을 가리키게(those bags)
  - 4줄 "We need it running the whole case." → **"For those bags to stay warm, we need it running the whole case."** (ko: 그 백들이 따뜻하려면 수술 내내 켜져 있어야 해요)
  - why → 위험을 말하고, 가온기를 준비하고, 모든 백이 그것을 거치게 한 뒤, 그 백들이 따뜻하도록 수술 내내 켜 두는 순서예요.

### 3. 실내 온도 조정
- **3.2** `We can adjust once the case is underway.` — 수술이 진행되면 조정할 수 있어요.  (모양 FF→SF)
  - 오답1 [기타] "수술 중에도 온도 값을 적어요." — 오답 둘 다 사실문. 같은 틀에서 동사만 바꾼 말(S) — '조정' 대신 '다시 재기'는 해가 없음
    - 새 값: **"수술이 진행되면 다시 잴 수 있어요."**
- **3.3** `Let's check the temperature before she comes in.` — 환자가 들어오기 전에 온도를 확인합시다.  (모양 PF→WF)
  - 오답1 [기타] "환자가 들어오기 전에 온도를 확인할 기기를 켭시다." — 「…온도를 확인할 기기를 켭시다」 — 관형절 앞 단계 꼴. 범위만 넓힌 같은 요청 꼴(W)로
    - 새 값: **"환자가 들어오기 전에 모든 방의 온도를 확인합시다."**
  - 빈칸 [정답둘] raise / adjust / log / check (정답 check) — raise·adjust — tagline이 '환자가 들어오기 전에 실내 온도를 올리자'는 말이라 'Let's raise/adjust the temperature before she comes in'이 장면에서 맞음. log는 해 없는 다른 일이라 둠
    - 새 값: answer `check` · print / mute / log / check
- **3.5** `A colder room puts her at higher risk.` — 더 추운 방은 그녀를 더 큰 위험에 놓아요.  (모양 FF→SF)
  - 오답1 [기타] "이 방이 추운 이유는 환기 때문이에요." — 오답 둘 다 사실문. 오답1 「이 방이 추운 이유는 환기 때문이에요」를 같은 틀의 다른 참인 결과(떨림)로(S)
    - 새 값: **"더 추운 방은 그녀를 더 떨게 만들어요."**
  - 오답2 [기타] "더 추운 방은 수액 백도 차게 해요." — 「더 추운 방은 수액 백도 차게 해요」 — 오답에 「~해요」로 끝나는 칸이 원본 20/224(정답 5/112)로 몰림 — 정답이 「~해요」가 아닌 문장의 「~해요」 오답을 같은 뜻의 다른 어미로. 같은 참인 결과를 다른 어미로
    - 새 값: **"더 추운 방은 수액 백까지 식혀요."**

### 4. 노출 최소화
- **4.0** `Let's keep everything but the site covered.` — 부위만 빼고 나머지는 덮어 둡시다.  (모양 PS→PS)
  - 오답1 [기타] "부위만 빼고 가릴 수술포를 챙깁시다." — 「부위만 빼고 가릴 수술포를 챙깁시다」 — 관형절 앞 단계 꼴. 표지 없는 앞 단계로
    - 새 값: **"담요와 수술포를 챙깁시다."**
  - decoy [정답둘] `in the sheet` — 'in the sheet' — 3번 자리에 넣으면 'Let's keep everything but the site in the sheet'로 '부위만 빼고 나머지는 덮어 둡시다'에 그대로 맞음
    - 새 값: `labeled`
- **4.1** `Minimizing exposure conserves body heat.` — 노출을 최소화하면 체온이 보존돼요.  (모양 FF→SF)
  - 오답1 [기타] "노출 부위는 종류마다 달라요." — 오답 둘 다 사실문. 같은 틀의 다른 참인 결과(S)
    - 새 값: **"노출을 최소화하면 존엄성이 지켜져요."**
- **4.2** `I'll add warm blankets where I can.` — 가능한 곳에는 따뜻한 담요를 더할게요.  (모양 PS→PS)
  - 오답1 [기타] "가능한 곳에 더할 따뜻한 담요를 꺼낼게요." — 「가능한 곳에 더할 따뜻한 담요를 꺼낼게요」 — 관형절 앞 단계 꼴. 표지 없는 앞 단계로
    - 새 값: **"따뜻한 담요를 몇 장 꺼내 올게요."**
- **4.4** `Let's cover her head and feet first.` — 먼저 머리와 발을 덮읍시다.  (모양 PS→SS)
  - 오답1 [기타] "머리와 발을 덮을 타월을 고릅시다." — 「머리와 발을 덮을 타월을 고릅시다」 — 관형절 앞 단계 꼴. 덮는 부위만 바꾼 같은 요청 꼴(S) — 덮는 곳이 바뀔 뿐 노출을 늘리지 않음
    - 새 값: **"먼저 팔과 다리를 덮읍시다."**
  - 빈칸 [정답둘] hands / knees / elbows / feet (정답 feet) — hands — 'cover her head and hands first'도 열손실이 큰 머리·말단을 먼저 덮는 말로 장면에서 맞음
    - 새 값: answer `feet` · hips / knees / elbows / feet
- **4.5** `I'll check how much skin is still uncovered.` — 아직 덮이지 않은 피부가 얼마나 되는지 확인할게요.  (모양 NS→NS)
  - 빈칸 [안전] bruised / shaved / uncovered / dry (정답 uncovered) — dry — 'how much skin is still dry'는 덮이지 않은 피부 대신 소독액이 마른 피부를 보는 그럴듯한 확인(확인 대상 바꾸기)
    - 새 값: answer `uncovered` · bruised / shaved / uncovered / tanned
- **order** [기타] 1↔2 교환('We only need the surgical site exposed.'가 앞)이 자연스러움 — 기준을 말한 뒤 확인하는 말로 읽힘. 기준 줄을 1줄로 올리고 확인 줄을 'Keeping that in mind'로 묶음. 순서를 바꾼 뒤 2↔3 교환(기준→담요→확인)도 자연스러워지므로 3줄을 2줄의 확인에 묶음(After that check). 그러면 3↔4 교환(확인 → 다시 보기 → 담요)이 읽히므로 4줄을 3줄의 담요에 묶음(Once the blankets are on)
  - 1줄 "I'll check how much skin is still uncovered." → **"We only need the surgical site exposed."** (ko: 수술 부위만 노출하면 돼요, note: 기준, icon: shield)
  - 2줄 "We only need the surgical site exposed." → **"Keeping that in mind, I'll check how much skin is still uncovered."** (ko: 그걸 기준으로 덮이지 않은 피부가 얼마인지 볼게요, note: 확인, icon: magnify)
  - 3줄 "So I'll add warm blankets over the rest of her." → **"After that check, I'll add warm blankets over the rest of her."** (ko: 그 확인이 끝나면 나머지는 따뜻한 담요로 덮을게요)
  - 4줄 "Once that's done, I'll look at that skin again." → **"Once the blankets are on, I'll look at that skin again."** (ko: 담요를 덮고 나면 그 피부를 다시 볼게요)
  - why → 노출 기준을 먼저 말하고, 그 기준으로 남은 노출을 보고, 나머지를 담요로 덮은 뒤 그 피부를 다시 확인하는 순서예요.

### 5. 입실 기저 체온 확인
- **5.0** `Let me check your temperature before we go in.` — 들어가기 전에 체온을 확인할게요.  (모양 PS→PS)
  - 오답1 [기타] "체온을 잴 체온계를 가져올게요." — 「체온을 잴 체온계를 가져올게요」 — 관형절 앞 단계 꼴. 표지 없는 앞 단계로
    - 새 값: **"체온계를 금방 가져올게요."**
- **5.1** `I'll get you a warm blanket right away.` — 따뜻한 담요를 곧바로 가져다드릴게요.  (모양 FF→SF)
  - 오답1 [기타] "따뜻한 담요는 선반 안쪽에 넣어요." — 오답 둘 다 사실문이고 문형 단서(정답은 약속, 오답 둘 다 상태 — 「선반 안쪽에 넣어요」「대기실에서 많이 써요」). 물건만 바꾼 같은 약속 꼴(S) — 양말도 해 없는 보온 물건
    - 새 값: **"따뜻한 양말을 곧바로 가져다드릴게요."**
  - 빈칸 [정답둘] pillow / blanket / sock / gown (정답 blanket) — gown — 'a warm gown'은 수술 전 대기실에서 실제로 주는 가온 가운이라 장면에서 맞음
    - 새 값: answer `blanket` · pillow / blanket / sock / ticket
- **5.2** `We'll keep you warm and comfortable during surgery.` — 수술 내내 따뜻하고 편안하게 해드릴게요.  (모양 SS→SS)
  - 오답2 [안전] "수술 내내 따뜻하고 편안한지 여쭤볼게요." — 지시문이 짚은 곳. 「수술 내내 따뜻하고 편안한지 여쭤볼게요」는 전신마취로 잠든 동안 여쭐 수 없어 환자에게 지킬 수 없는 약속. 팀이 실제로 하는 일(수술실에서 곁을 지킴)을 같은 약속 꼴로. 오답1 「수술 전에 따뜻하고 편안하게 해드릴게요」는 지킬 수 있는 약속이라 둠(정답 keyPhrase의 약속 문제는 A 몫)
    - 새 값: **"수술 내내 저희가 곁에서 지켜볼게요."**
- **5.3** `Your temperature looks normal right now.` — 지금 체온은 정상으로 보여요.  (모양 SS→SS)
  - decoy [안전] `to me` — 지시문이 짚은 곳. 'to me' — 3번 자리에 넣으면 'Your temperature looks normal to me'로 재지 않고 눈으로 보고 정상이라 단정하는 잘못된 안심. 1번 자리에 들어가 해 없는 다른 말로. 오답 「조금 낮아 보여요」「재는 중이에요」는 덜 안심되거나 사실대로라 잘못된 안심을 더하지 않고 곁을 비우지도 않음
    - 새 값: `Your blanket`

### 6. 장시간 수술 저체온 위험
- **6.0** `Long cases put her at higher risk for hypothermia.` — 장시간 수술은 저체온 위험을 더 높여요.  (모양 FF→SF)
  - 오답1 [기타] "장시간 수술은 팀 교대가 잦아요." — 오답 둘 다 사실문. 같은 틀의 다른 참인 결과(S) — 장시간 수술은 압박 손상 위험도 높임
    - 새 값: **"장시간 수술은 욕창 위험을 더 높여요."**
- **6.1** `Let's use every warming measure we have.` — 우리가 가진 모든 가온 조치를 씁시다.  (모양 PP→PF)
  - 오답2 [기타] "가온 조치를 쓸 순서를 정합시다." — 「가온 조치를 쓸 순서를 정합시다」 — 관형절 앞 단계 꼴이고 오답1 「…기구를 점검합시다」와 두 칸 모두 앞 단계. 참인 사실문으로
    - 새 값: **"가온 조치마다 쓰는 법이 달라요."**
  - 빈칸 [정답둘] blanket / machine / measure / bag (정답 measure) — blanket·machine — 'every warming blanket/machine we have'는 가진 가온 수단을 다 쓰자는 같은 뜻으로 장면에서 맞음. bag은 뜻이 서지 않아 둠
    - 새 값: answer `measure` · lesson / poster / measure / bag
  - decoy [안전] `one by one` — 'one by one' — 3번 자리에 넣으면 'Let's use every warming measure one by one'으로 장시간 수술에서 가온 조치를 하나씩 미루는 말. 1번 자리에 들어가 해 없는 다른 동사로
    - 새 값: `Let's label`
- **6.3** `We should start warming her before we even begin.` — 시작하기도 전에 미리 가온을 시작해야 해요.  (모양 PP→PS)
  - 오답2 [기타] "미리 가온을 시작할 자리를 봐 둬야 해요." — 「미리 가온을 시작할 자리를 봐 둬야 해요」 — 관형절 앞 단계 꼴이고 오답1과 두 칸 모두 앞 단계. 같은 틀에서 데울 것만 바꾼 말(S) — 수액을 미리 데우는 것도 참인 대비라 해 없음
    - 새 값: **"시작하기도 전에 미리 수액을 데워 둬야 해요."**

### 7. 세척액 가온
- **7.0** `Let's warm the irrigation fluid first.` — 먼저 세척액을 데웁시다.  (모양 PS→PS)
  - 오답1 [기타] "세척액을 데울 병을 꺼냅시다." — 「세척액을 데울 병을 꺼냅시다」 — 관형절 앞 단계 꼴. 표지 없는 앞 단계로
    - 새 값: **"세척액 병을 꺼내 옵시다."**
- **7.1** `Cold irrigation cools the body cavity fast.` — 차가운 세척액은 체강을 빠르게 식혀요.  (모양 SF→SF)
  - decoy [정답둘] `at once` — 'at once' — 3번 자리에 넣으면 'Cold irrigation cools the body cavity at once'로 '빠르게 식혀요'에 맞음. 1번 자리에 들어가 ko와 다른 주어로
    - 새 값: `Room air`
- **7.2** `I'll keep warmed bottles ready for the surgeon.` — 집도의를 위해 데운 병을 준비해 둘게요.  (모양 PS→SS)
  - 오답1 [기타] "데운 병을 놓을 쟁반을 준비해 둘게요." — 「데운 병을 놓을 쟁반을 준비해 둘게요」 — 관형절 앞 단계 꼴. 누구를 위해만 바꾼 같은 약속 꼴(S)
    - 새 값: **"다음 수술을 위해 데운 병을 준비해 둘게요."**
- **7.3** `I'll check the irrigation temperature before we start.` — 시작하기 전에 세척액 온도를 확인할게요.  (모양 PF→PF)
  - 오답2 [기타] "세척액 온도는 병 라벨에 따로 적혀요." — 「세척액 온도는 병 라벨에 따로 적혀요」 — 병 라벨에는 데운 온도가 적히지 않아 틀린 사실. 참인 사실문으로
    - 새 값: **"세척액은 보온 캐비닛에서 데워요."**
  - 빈칸 [안전] temperature / thickness / expiry / source (정답 temperature) — expiry — 'I'll check the irrigation expiry before we start'는 온도 대신 유효기간을 보는 그럴듯한 확인(확인 대상 바꾸기)
    - 새 값: answer `temperature` · temperature / thickness / flavor / source
- **7.4** `Cold fluid in the cavity can drop her temperature quickly.` — 체강 안의 차가운 수액은 체온을 빠르게 떨어뜨릴 수 있어요.  (모양 FF→FS)
  - 오답2 [기타] "체강 안의 수액은 중간중간 흡인기로 빼내고 비워요." — 오답 둘 다 사실문이고 두 오답이 서로 거의 같은 말(흡인기로 빼내고 양을 재 둬요 / 흡인기로 빼내고 비워요). 같은 틀의 다른 참인 결과(S) — 흡인한 양에 세척액이 섞여 출혈량을 셀 때 빼야 함('차가운 수액이 시야를 가린다'는 차가움과 상관없는 말이라 쓰지 않음)
    - 새 값: **"체강 안의 세척액은 출혈량 계산을 헷갈리게 할 수 있어요."**
- **order** [기타] 1↔2 교환('Let's warm the irrigation fluid first.'가 앞)이 자연스러움 — 지시 뒤에 이유를 대는 말로 읽힘. 2줄을 'So'로 1줄에 묶음
  - 2줄 "Let's warm the irrigation fluid first." → **"So let's warm the irrigation fluid first."** (ko: 그러니 먼저 세척액을 데웁시다)

### 8. 소아 저체온 취약
- **8.1** `Let's warm the room and use active warming early.` — 실내를 데우고 일찍부터 능동 가온을 씁시다.  (모양 PP→PS)
  - 오답1 [기타] "일찍부터 쓸 능동 가온 케이블을 풉시다." — 「일찍부터 쓸 능동 가온 케이블을 풉시다」 — 관형절 앞 단계 꼴. 표지 없는 앞 단계로
    - 새 값: **"능동 가온 기기 케이블을 미리 풀어 둡시다."**
  - 오답2 [기타] "실내를 데우고 일찍부터 능동 가온 기구를 챙깁시다." — 「…능동 가온 기구를 챙깁시다」 — 오답1과 두 칸 모두 앞 단계. 데울 곳만 바꾼 같은 요청 꼴(S) — 능동 가온은 그대로라 안전
    - 새 값: **"수술대를 데우고 일찍부터 능동 가온을 씁시다."**
- **8.2** `I'll monitor her temperature very closely.` — 체온을 아주 면밀히 감시할게요.  (모양 PF→PF)
  - 오답1 [기타] "체온을 감시할 모니터를 켤게요." — 「체온을 감시할 모니터를 켤게요」 — 관형절 앞 단계 꼴. 표지 없는 앞 단계로
    - 새 값: **"소아용 체온 탐침을 붙일게요."**
- **8.3** `She's small, so she'll lose heat much faster.` — 몸이 작아서 체온을 훨씬 빠르게 잃을 거예요.  (모양 FF→SF)
  - 오답1 [기타] "몸이 작아서 맞는 크기가 따로 나와요." — 오답 둘 다 사실문. 같은 원리(몸무게에 비해 넓은 체표면)의 다른 참인 결과(S)
    - 새 값: **"몸이 작아서 수분을 훨씬 빠르게 잃을 거예요."**
- **8.4** `Let's start active warming early for children.` — 아이들은 일찍부터 능동 가온을 시작합시다.  (모양 SS→SS)
  - 오답1 [정답둘] "아이들은 일찍부터 능동 가온 패드를 붙입시다." — 「아이들은 일찍부터 능동 가온 패드를 붙입시다」 — 패드를 붙이는 것이 곧 능동 가온 시작이라 정답과 같은 뜻. 대상만 바꾼 같은 요청 꼴(S)
    - 새 값: **"어른도 일찍부터 능동 가온을 시작합시다."**
- **order** [기타] 1↔2 교환('Let's warm the room…'이 앞)이 자연스러움 — 지시 뒤에 이유를 대는 말로 읽힘. 2줄을 'So'로 1줄에 묶음
  - 2줄 "Let's warm the room and use active warming early." → **"So let's warm the room and use active warming early."** (ko: 그러니 실내를 데우고 일찍부터 능동 가온을 씁시다)

### 9. 노인 열손실 대비
- **9.0** `Older patients are prone to rapid heat loss.` — 노인 환자는 급격한 열손실에 취약해요.  (모양 FF→SF)
  - 오답1 [정답둘] "노인 환자는 열손실 외에 낙상도 위험해요." — 「노인 환자는 열손실 외에 낙상도 위험해요」 — '열손실 외에'가 정답(열손실에 취약)을 깔고 있어 정답 뜻을 품음. 같은 틀의 다른 참인 취약점(S)
    - 새 값: **"노인 환자는 피부 손상에 취약해요."**
  - 오답2 [기타] "노인 환자는 체온 확인이 중요해요." — 「노인 환자는 체온 확인이 중요해요」 — 「~해요」 계열 사실문(오답 쪽에 몰림). 해요 계열이 아닌 참인 사실문으로
    - 새 값: **"노인 환자는 마취 회복이 더 느려요."**
- **9.1** `Let's pre-warm before induction.` — 유도 전에 미리 가온합시다.  (모양 PS→FS)
  - 오답1 [기타] "가온할 시트를 고릅시다." — 「가온할 시트를 고릅시다」 — 관형절 앞 단계 꼴(tagline 'prep warming now'와도 겹침). 같은 때를 말하는 참인 사실문(유도 직후 저혈압)으로 — 오답2가 같은 요청 꼴이라 문형 단서 없음
    - 새 값: **"유도 직후 혈압이 떨어져요."**
  - 빈칸 [안전] incision / induction / extubation / closure (정답 induction) — incision·extubation·closure — 'pre-warm before incision/extubation/closure'는 모두 가온 시점을 유도 뒤로 늦추는 그럴듯한 말(시점 바꾸기). 장면에서 뜻이 서지 않는 때로
    - 새 값: answer `induction` · breakfast / induction / payday / discharge
- **9.2** `Let's pre-warm her early, well before induction.` — 유도 훨씬 전부터 미리 가온을 시작합시다.  (모양 PS→PS)
  - decoy [정답둘] `as usual` — 'as usual' — 2번 자리에 넣으면 'Let's pre-warm her as usual, well before induction'으로 '유도 훨씬 전부터 미리 가온을 시작합시다'에 맞음. 1번 자리에 들어가 해 없는 다른 일로
    - 새 값: `Let's chart her`
- **9.3** `I'll keep active warming on throughout.` — 내내 능동 가온을 켜 둘게요.  (모양 PS→WS)
  - 오답1 [기타] "내내 켜 둘 가온 전원을 살필게요." — 「내내 켜 둘 가온 전원을 살필게요」 — 관형절 앞 단계 꼴. 때만 바꾼 같은 약속 꼴(W, 더 오래)
    - 새 값: **"수술 뒤에도 능동 가온을 켜 둘게요."**

### 10. 대량 수혈 저체온
- **10.0** `Let's warm all the blood products.` — 혈액 제제를 모두 데웁시다.  (모양 PS→PS)
  - 오답1 [정답둘] "혈액 제제를 데울 가온기를 켭시다." — 「혈액 제제를 데울 가온기를 켭시다」 — tagline이 말한 처치(혈액을 가온기로)를 그대로 말해 '모두 데웁시다'와 같은 일. 데우기 앞의 확인(P, 표지 없음)으로
    - 새 값: **"혈액 제제 번호를 모두 대조합시다."**
- **10.1** `Rapid cold transfusion drops core temperature.` — 급격한 저온 수혈은 심부 체온을 떨어뜨려요.  (모양 FF→SF)
  - 오답1 [기타] "급격한 수혈은 장치 속도도 따라가야 해요." — 오답 둘 다 「~야 해요」 사실문(해요 계열이 오답 쪽에 몰림). 같은 틀의 다른 참인 결과(S) — 시트르산이 칼슘을 묶고 저체온이 그 대사를 늦춤
    - 새 값: **"급격한 저온 수혈은 칼슘 수치를 떨어뜨려요."**
  - 오답2 [기타] "급격한 수혈은 라인을 굵게 잡아야 해요." — 「급격한 수혈은 라인을 굵게 잡아야 해요」 — 해요 계열. 같은 내용을 해요 계열이 아닌 사실문으로
    - 새 값: **"급격한 수혈은 굵은 라인으로 들어가요."**
- **10.2** `I'll keep the fluid warmer running.` — 수액 가온기를 계속 돌려 둘게요.  (모양 PS→WS)
  - 오답1 [기타] "수액 가온기를 돌릴 전선을 풀어 둘게요." — 「수액 가온기를 돌릴 전선을 풀어 둘게요」 — 관형절 앞 단계 꼴. 개수만 바꾼 같은 약속 꼴(W) — 대량 수혈에서 가온기 두 대는 해 없음
    - 새 값: **"수액 가온기를 두 대 돌려 둘게요."**
  - 빈칸 [안전] warmer / cooler / fridge / oven (정답 warmer) — cooler·fridge — 'keep the fluid cooler/fridge running'은 수액을 식히거나 냉장하는 쪽으로 돌리는 방향 뒤집기
    - 새 값: answer `warmer` · warmer / label / pager / oven
  - decoy [안전] `by the door` — 'by the door' — 3번 자리에 넣으면 'I'll keep the fluid warmer by the door'로 가온기를 돌리지 않고 문 옆에 두는 말(가온 끄기)
    - 새 값: `fully stocked`
- **10.3** `Let's run the blood through the warmer too.` — 혈액도 가온기를 거쳐 보냅시다.  (모양 PS→PS)
  - 오답1 [정답둘] "혈액도 가온기를 거칠 라인을 이읍시다." — 「혈액도 가온기를 거칠 라인을 이읍시다」 — 가온기를 거치는 라인을 잇는 것이 곧 혈액을 가온기로 보내는 일(tagline 그대로)이라 정답과 같은 뜻. 보내기 앞의 확인(P, 표지 없음)으로
    - 새 값: **"혈액 백도 라벨을 확인합시다."**
- **10.4** `Cold blood products can drop her temperature fast.` — 차가운 혈액 제제는 체온을 빠르게 떨어뜨릴 수 있어요.  (모양 FF→FS)
  - 오답2 [기타] "차가운 혈액 제제는 라벨과 시각을 먼저 봐요." — 오답 둘 다 사실문. 같은 틀의 다른 참인 결과(S) — 차가운 혈액을 빠르게 넣으면 부정맥 위험
    - 새 값: **"차가운 혈액 제제는 심장 리듬을 빠르게 흐트러뜨릴 수 있어요."**
  - 빈칸 [정답둘] Fresh / Thick / Stale / Cold (정답 Cold) — Fresh — 혈액 제제는 신선해도 냉장·해동 상태로 와서 'Fresh blood products can drop her temperature fast'도 장면에서 맞음. 반대말로 — 원리 진술이라 지시가 되지 않음
    - 새 값: answer `Cold` · Warmed / Thick / Stale / Cold
- **order** [기타] 1↔2 교환('I'll keep the fluid warmer running.'이 앞)이 자연스러움 — 조치 뒤에 이유를 대는 말로 읽힘. 2줄을 'So'로 1줄에 묶음
  - 2줄 "I'll keep the fluid warmer running." → **"So I'll keep the fluid warmer running."** (ko: 그래서 수액 가온기를 계속 돌려 둘게요)

### 11. 체온 하강 추세 보고
- **11.0** `Her temperature is trending down — now 35.4.` — 체온이 계속 내려가고 있어요 — 지금 35.4도예요.  (모양 SS→SS)
  - 오답1 [정답둘] "체온이 계속 내려가고 있어요 — 차트엔 35.4도예요." — 지시문이 짚은 곳. 「…— 차트엔 35.4도예요」는 '지금'을 '차트엔'으로만 바꿔 정답과 뜻이 같음. 숫자는 두고 하강이 이어진 시간을 말하는 덜 안심되는 보고로
    - 새 값: **"체온이 한 시간째 내려가고 있어요 — 지금 35.4도예요."**
  - 오답2 [정답둘] "추세선은 계속 내려가고 있어요 — 35.4도예요." — 지시문이 짚은 곳. 「추세선은 계속 내려가고 있어요 — 35.4도예요」는 주어만 추세선으로 바꿔 뜻이 같음. 35.4가 아까 값이라 지금은 더 낮다는 덜 안심되는 보고로
    - 새 값: **"체온이 계속 내려가요 — 아까는 35.4도였어요."**
  - 빈칸 [안전] temperature / pressure / pulse / rhythm (정답 temperature) — pressure·pulse·rhythm — 'Her pressure/pulse is trending down'은 보고 대상을 바꾸는 그럴듯한 보고(판정 ①: 확인 대상을 바꾼 것은 실패)
    - 새 값: answer `temperature` · temperature / paperwork / mood / schedule
- **11.1** `I'm escalating our warming measures.` — 가온 조치를 강화하고 있어요.  (모양 PF→PF)
  - 오답1 [기타] "강화할 가온 기구를 꺼내고 있어요." — 「강화할 가온 기구를 꺼내고 있어요」 — 관형절 앞 단계 꼴. 표지 없는 앞 단계로(강화에 쓸 기구라 강화를 늦추지 않음)
    - 새 값: **"가온 기구를 가져오고 있어요."**
  - 빈칸 [안전] recording / repeating / escalating / reviewing (정답 escalating) — recording·repeating·reviewing — 'I'm recording/reviewing our warming measures'는 체온이 떨어지는 중에 강화 대신 기록·검토만 하는 그럴듯한 말(가온 미루기)
    - 새 값: answer `escalating` · spelling / pricing / escalating / folding
- **11.2** `Let's reassess in ten minutes.` — 10분 뒤에 다시 평가합시다.  (모양 PS→PS)
  - 빈칸 [안전] reassess / repeat / rewrap / rewarm (정답 reassess) — rewarm·rewrap — 'Let's rewarm/rewrap in ten minutes'는 가온을 10분 뒤로 미루는 말. repeat는 '10분 뒤에 다시 하자'로 정답과 같은 뜻(정답 둘)
    - 새 값: answer `reassess` · reassess / relabel / restock / recount
- **11.3** `I'll keep monitoring until it stabilizes.` — 안정될 때까지 계속 감시할게요.  (모양 PS→WS)
  - 오답1 [기타] "감시할 그래프를 계속 띄울게요." — 「감시할 그래프를 계속 띄울게요」 — 관형절 앞 단계 꼴. 감시 기간만 넓힌 같은 약속 꼴(W)
    - 새 값: **"회복실에서도 계속 감시할게요."**
- **11.4** `Her temperature keeps dropping, so let's escalate now.` — 체온이 계속 떨어져서 지금 강화합시다.  (모양 PF→PF)
  - 오답1 [기타] "체온이 계속 떨어져서 강화할 기구를 가져옵시다." — 「…강화할 기구를 가져옵시다」 — 관형절 앞 단계 꼴. 표지 없는 앞 단계로(덮을 것을 더하는 쪽이라 강화를 늦추지 않음)
    - 새 값: **"체온이 계속 떨어져서 이불을 더 가져옵시다."**
- **order** [기타] 1↔2 교환('I'm escalating…'이 앞)이 자연스러움. 2줄이 1줄의 보고를 가리키게(Along with that)
  - 2줄 "I'm escalating our warming measures." → **"Along with that, I'm escalating our warming measures."** (ko: 그와 함께 가온 조치를 강화하고 있어요)

### 12. 마취 열재분포 대비
- **12.0** `Heat redistributes right after induction.` — 유도 직후 열이 재분포돼요.  (모양 FF→SF)
  - 오답1 [기타] "유도 직후 시각을 다시 봐요." — 오답 둘 다 사실문. 같은 틀(유도 직후 무엇이 어떻게 돼요)의 다른 참인 변화(S)
    - 새 값: **"유도 직후 근육이 이완돼요."**
- **12.1** `Pre-warming reduces that initial drop.` — 미리 가온하면 그 초기 하강이 줄어요.  (모양 FF→SF)
  - 오답1 [기타] "미리 가온하는 천은 작게 접어 둬요." — 오답 둘 다 사실문. 같은 틀의 다른 참인 결과(S) — 미리 가온은 수술 뒤 떨림도 줄임
    - 새 값: **"미리 가온하면 회복실 떨림이 줄어요."**
  - 오답2 [기타] "미리 가온은 환자도 편안해해요." — 「미리 가온은 환자도 편안해해요」 — 「미리 가온은」이 어색하고 오답에 「~해요」로 끝나는 칸이 원본 20/224(정답 5/112)로 몰림 — 정답이 「~해요」가 아닌 문장의 「~해요」 오답을 같은 뜻의 다른 어미로. 정답과 같은 「~하면」 틀의 다른 참인 결과로
    - 새 값: **"미리 가온하면 환자도 더 편안해져요."**
  - 빈칸 [정답둘] final / initial / second / sudden (정답 initial) — sudden — 'that sudden drop'은 유도 직후의 갑작스러운 하강으로 'that initial drop'과 같은 것을 가리킴
    - 새 값: answer `initial` · final / initial / second / late
- **12.3** `Her temperature often drops right after we induce her.` — 마취를 유도한 직후 체온이 자주 떨어져요.  (모양 FF→SF)
  - 오답1 [기타] "마취를 유도한 직후 경보음이 자주 울려요." — 오답 둘 다 사실문. 같은 틀의 다른 참인 결과(S) — 유도 직후 저혈압
    - 새 값: **"마취를 유도한 직후 혈압이 자주 떨어져요."**
  - 오답2 [기타] "마취 유도 직후 체온을 자주 확인해요." — 「마취 유도 직후 체온을 자주 확인해요」 — 오답에 「~해요」로 끝나는 칸이 원본 20/224(정답 5/112)로 몰림 — 정답이 「~해요」가 아닌 문장의 「~해요」 오답을 같은 뜻의 다른 어미로. 정답과 같은 「마취를 유도한 직후」 틀로
    - 새 값: **"마취를 유도한 직후 체온을 자주 재요."**
  - 빈칸 [정답둘] extubate / reposition / transfer / induce (정답 induce) — reposition·transfer — 자세를 바꾸거나 옮길 때 피부가 드러나 체온이 떨어지는 것도 참이라 장면에서 맞음
    - 새 값: answer `induce` · extubate / bill / paint / induce
- **order** [기타] 2↔3 교환('So let's warm her…'가 1줄 바로 뒤)이 자연스러움 — 원인 뒤에 'So'로 바로 이어져 읽힘. 3줄이 2줄의 미리 가온을 가리키게(Since it helps)
  - 3줄 "So let's warm her before we go under." → **"Since it helps, let's warm her before we go under."** (ko: 도움이 되니 마취되기 전에 데웁시다)

### 13. 개복 노출 열손실
- **13.0** `The open abdomen is a major source of heat loss.` — 열린 복부는 열손실의 주요 원인이에요.  (모양 FF→SF)
  - 오답1 [기타] "열린 복부는 조명 바로 아래 놓여요." — 오답 둘 다 사실문. 같은 틀의 다른 참인 결과(S) — 열린 복부는 증발로 수분도 잃음
    - 새 값: **"열린 복부는 수분 손실의 주요 원인이에요."**
- **13.1** `Let's cover exposed areas and warm the room.` — 노출된 부위를 덮고 실내를 데웁시다.  (모양 PS→PS)
  - 오답1 [기타] "노출된 부위를 덮을 거즈를 챙깁시다." — 「노출된 부위를 덮을 거즈를 챙깁시다」 — 관형절 앞 단계 꼴(거즈는 보온 물건도 아님). 표지 없는 앞 단계로
    - 새 값: **"따뜻한 이불을 두 장 챙깁시다."**
- **13.2** `I'll keep the forced-air warmer maximized.` — 강제 온풍식 온풍기를 최대로 가동해 둘게요.  (모양 PS→PS)
  - 오답2 [안전] "온풍기 호스를 담요 안에 끼워 둘게요." — 지시문이 짚은 곳. 「온풍기 호스를 담요 안에 끼워 둘게요」는 연결구(포트)를 말하지 않아 호스를 담요 밑·안에 넣는 말로 읽힘 — 담요에 연결하지 않은 호스로 바로 부는 'hosing'은 화상 원인(APSF 2002, 제조사 설명서 '호스만으로 치료하지 말 것'). 저작자 의도(연결)와 달리 읽히는 대로 판정. 호스를 말하지 않는 해 없는 다른 일(S)로. 오답1 「…연결선을 이어 둘게요」는 장치 전원선 준비(앞 단계)라 둠
    - 새 값: **"상체에도 온풍 덮개를 한 장 씌워 둘게요."**
  - 빈칸 [안전] cooler / pump / warmer / filter (정답 warmer) — cooler — 'keep the forced-air cooler maximized'는 식히기 장치를 최대로 하는 방향 뒤집기. pump·filter는 뜻이 서지 않아 둠
    - 새 값: answer `warmer` · timer / pump / warmer / filter
  - decoy [안전] `on the cart` — 'on the cart' — 3번 자리에 넣으면 'I'll keep the forced-air warmer on the cart'로 온풍기를 쓰지 않고 카트에 두는 말(가온 끄기)
    - 새 값: `well labeled`
- **13.3** `The open abdomen loses heat fast.` — 열린 복부는 열을 빠르게 잃어요.  (모양 FF→SF)
  - 오답1 [기타] "열린 복부는 조명이 가까워요." — 오답 둘 다 사실문. 같은 틀의 다른 참인 결과(S)
    - 새 값: **"열린 복부는 장이 빠르게 말라요."**
  - decoy [정답둘] `by the minute` — 'by the minute' — 3번 자리에 넣으면 'The open abdomen loses heat by the minute'로 '열을 빠르게 잃어요'에 맞음. 1번 자리에 들어가 ko와 다른 주어로
    - 새 값: `The light handle`
- **13.4** `Let's cover every area we can while it's open.` — 열려 있는 동안 가능한 모든 부위를 덮읍시다.  (모양 PP→FP)
  - 오답1 [기타] "열려 있는 동안 가능한 모든 부위를 가릴 방법을 봅시다." — 두 칸 모두 관형절 앞 단계(「가릴 방법을 봅시다」「가릴 천을 마련합시다」). 오답1을 같은 때 절을 쓴 참인 사실문으로 — 오답2가 같은 요청 꼴이라 문형 단서 없음
    - 새 값: **"열려 있는 동안에는 수분도 많이 잃어요."**
- **order** [안전] 3줄 'Under that cover, I'll keep the forced-air warmer maximized.'는 온풍기(호스)를 덮개 밑에 두고 최대로 트는 말로 읽힘(13.2와 같은 'hosing' 화상 위험). 3줄을 'With that covered'로 바꾸고, 4줄은 3↔4 교환이 되지 않게 3줄의 온풍기를 가리키며(While it runs) 덮개 아래 피부를 보는 말로
  - 3줄 "Under that cover, I'll keep the forced-air warmer maximized." → **"With that covered, I'll keep the forced-air warmer maximized."** (ko: 그렇게 덮은 채 온풍기를 최대로 가동할게요)
  - 4줄 "We'll keep checking that cover for as long as it's open." → **"While it runs, we'll keep checking her skin under that cover."** (ko: 그게 도는 동안 덮개 아래 피부를 계속 확인할게요)
  - why → 원인을 말하고, 덮고, 덮은 채 온풍기를 최대로 가동하고, 가동하는 동안 덮개 아래 피부를 계속 확인하는 순서예요.

### 14. 목표 정상체온 유지
- **14.0** `Our target is to keep her above 36 degrees.` — 우리 목표는 36도 위로 유지하는 거예요.  (모양 FF→FF)
  - decoy [정답둘] `at least` — 'at least' — 3번 자리에 넣으면 'Our target is to keep her at least 36 degrees'로 '36도 위로 유지'와 같은 뜻. 어느 자리에도 들어가지 않는 조각으로 — 'near' 같은 말은 목표를 낮춰 피함
    - 새 값: `on the board`
- **14.1** `Normothermia lowers infection and bleeding risk.` — 정상체온은 감염과 출혈 위험을 낮춰요.  (모양 FF→FS)
  - 오답2 [기타] "정상체온은 입실 전에도 중요해요." — 오답 둘 다 사실문이고 오답2 「정상체온은 입실 전에도 중요해요」는 해요 계열. 같은 틀의 다른 참인 결과(S)
    - 새 값: **"정상체온은 회복실 머무는 시간을 줄여요."**
- **14.2** `Let's maintain active warming to hit that goal.` — 그 목표를 위해 능동 가온을 유지합시다.  (모양 PS→PS)
  - 오답1 [기타] "능동 가온을 유지할 전원을 점검합시다." — 「능동 가온을 유지할 전원을 점검합시다」 — 관형절 앞 단계 꼴(되풀이 상한에 걸린 '전원'도 줄임). 표지 없는 앞 단계로
    - 새 값: **"그 목표를 위해 가온기 필터를 점검합시다."**
- **14.4** `Staying normothermic lowers her risk of bleeding.` — 정상체온을 유지하면 출혈 위험이 낮아져요.  (모양 FF→FS)
  - 오답2 [기타] "정상체온 유지에는 이불과 가온기를 써요." — 오답 둘 다 사실문. 같은 틀의 다른 참인 결과(S) — 정상체온 유지는 심장 합병증도 줄임
    - 새 값: **"정상체온을 유지하면 심장 합병증 위험이 낮아져요."**
- **order** [기타] 1↔2 교환(이유가 앞)이 자연스럽고 3↔4 교환('I'll keep watching… above it' 뒤에 'To hit that goal')도 읽힘. 이유를 1줄로 올려 목표를 'So'로 묶고, 4줄이 3줄의 가온을 가리키게(While it's on)
  - 1줄 "Let's set a target above 36 degrees for every case." → **"Normothermia lowers infection and bleeding risk."** (ko: 정상체온은 감염과 출혈 위험을 낮춰요, note: 이유, icon: shield)
  - 2줄 "Normothermia lowers infection and bleeding risk." → **"So let's set a target above 36 degrees for every case."** (ko: 그러니 모든 수술에 36도 위 목표를 정합시다, note: 목표, icon: star)
  - 4줄 "I'll keep watching her temperature to make sure we stay above it." → **"While it's on, I'll watch her temperature so she stays above 36."** (ko: 켜져 있는 동안 36도 위에 머무는지 체온을 볼게요)
  - why → 이유를 먼저 말하고, 그래서 목표를 정하고, 그 목표를 위해 가온을 유지하고, 켜져 있는 동안 체온으로 확인하는 순서예요.

### 15. 중증 저체온 응고장애
- **15.0** `Her hypothermia is impairing coagulation.` — 저체온증이 응고를 손상시키고 있어요.  (모양 FF→SF)
  - 오답1 [기타] "저체온증이 응고 검사 수치에도 나와요." — 「저체온증이 응고 검사 수치에도 나와요」 — 응고 검사는 보통 37도로 데워 재서 저체온성 응고장애가 수치에 잘 드러나지 않음(틀린 사실, 정상 수치에 안심하게 만들 수 있음). 같은 틀의 다른 참인 영향(S)
    - 새 값: **"저체온증이 약물 대사를 늦추고 있어요."**
- **15.1** `Let's aggressively rewarm and warm all products.` — 적극적으로 재가온하고 모든 제제를 데웁시다.  (모양 PF→NF)
  - 오답1 [안전] "재가온하도록 모든 제제를 가온기 옆에 놓읍시다." — 「재가온하도록 모든 제제를 가온기 옆에 놓읍시다」 — 위기에서 재가온·제제 가온 대신 옆에 놓는 준비(「~도록」 앞 단계, 오답에만 5칸). 재가온을 때 절에 그대로 두고 출혈 관찰을 더한 말로
    - 새 값: **"적극적으로 재가온하는 동안 출혈량을 자주 봅시다."**
  - 빈칸 [안전] recheck / reposition / rewarm / redraw (정답 rewarm) — recheck·reposition·redraw — 'Let's aggressively recheck/redraw…'는 응고장애 위기에서 재가온 대신 다시 재기·채혈·자세 바꾸기를 하는 그럴듯한 말(재가온 늦추기)
    - 새 값: answer `rewarm` · rename / repaint / rewarm / retype
- **15.2** `I'll alert the team about the bleeding risk.` — 출혈 위험을 팀에 알릴게요.  (모양 FF→NF)
  - 오답1 [안전] "출혈 위험은 팀 모두가 알게 돼요." — 「출혈 위험은 팀 모두가 알게 돼요」 — 알리는 행동이 빠진 상태 보고(위기에서 알리기 늦추기). 문형 단서(정답 약속, 오답 둘 다 상태)도 함께 풀림. 알리기를 때 절에 남긴 뒤 단계(N)로
    - 새 값: **"출혈 위험을 알린 뒤 기록할게요."**
  - 빈칸 [안전] floor / desk / team / lobby (정답 team) — floor·desk — 'I'll alert the floor/desk about the bleeding risk'는 수술팀 대신 병동·데스크에 알리는 그럴듯한 말(호출 대상 바꾸기)
    - 새 값: answer `team` · ceiling / printer / team / lobby
- **15.3** `Her coagulation is worse now that she's cold.` — 체온이 떨어져서 응고 기능이 더 나빠졌어요.  (모양 SS→SS)
  - 오답1 [정답둘] "체온이 떨어져서 응고 기능이 계속 나빠져요." — 「…응고 기능이 계속 나빠져요」 — '더 나빠졌어요'와 뜻이 같음. 덜 안심되는 다른 관찰(S)로
    - 새 값: **"체온이 떨어져서 맥박도 느려졌어요."**
- **15.4** `Let's warm all the blood products aggressively.` — 모든 혈액 제제를 적극적으로 데웁시다.  (모양 PF→NF)
  - 오답1 [안전] "혈액 제제를 적극적으로 데울 기기를 연결합시다." — 「혈액 제제를 적극적으로 데울 기기를 연결합시다」 — 위기에서 데우기 대신 기기 연결(관형절 앞 단계). 데우기를 그대로 두고 기록을 더한 말로
    - 새 값: **"모든 혈액 제제를 데우면서 양을 기록합시다."**
- **order** [기타] 3줄 'Whatever the anesthesiologist orders…'는 마취과 의사 앞에서 그를 3인칭으로 부름. 1↔2 교환('Her hypothermia is impairing coagulation, so let's rewarm aggressively.'가 앞)도 자연스러움. 2줄을 1줄의 알림에 묶고(As I make that call), 3줄은 'you'로, 4줄은 3줄의 제제를 가리키게(As those go in)
  - 2줄 "Her hypothermia is impairing coagulation, so let's rewarm aggressively." → **"As I make that call, let's rewarm her aggressively."** (ko: 그렇게 알리면서 적극적으로 재가온합시다)
  - 3줄 "Whatever the anesthesiologist orders, I'll run through the warmer." → **"Any products you order, I'll run through the warmer."** (ko: 지시하시는 제제는 모두 가온기를 거칠게요)
  - 4줄 "After that, I'll recheck her temperature and chart it." → **"As those go in, I'll recheck her temperature and chart it."** (ko: 그것들이 들어가는 동안 체온을 다시 확인하고 기록할게요)
  - why → 위험을 먼저 팀에 알리고, 알리면서 재가온을 시작하고, 지시된 제제는 가온기를 거치게 하고, 들어가는 동안 체온을 다시 확인해 기록하는 순서예요.

### 16. 저체온 부정맥 발생
- **16.0** `The arrhythmia may be from her low temperature.` — 이 부정맥은 낮은 체온 때문일 수 있어요.  (모양 FF→FF)
  - decoy [안전] `in the leads` — 'in the leads' — 3번 자리에 넣으면 'The arrhythmia may be in the leads'로 부정맥을 전극 잡음 탓으로 돌려 처치를 늦추는 말. 1번 자리에 들어가 뜻이 서지 않는 조각으로
    - 새 값: `The drape clip`
- **16.1** `Let's rewarm aggressively and monitor the rhythm.` — 적극적으로 재가온하고 리듬을 감시합시다.  (모양 PF→NF)
  - 오답1 [안전] "재가온하도록 장치를 환자 옆에 붙입시다." — 「재가온하도록 장치를 환자 옆에 붙입시다」 — 위기에서 재가온 대신 장치 붙이기(「~도록」 앞 단계). 재가온을 그대로 두고 리듬 변화를 적는 말로
    - 새 값: **"적극적으로 재가온하면서 리듬 변화를 적어 둡시다."**
  - 오답2 [정답둘] "적극적 재가온에는 리듬 감시가 함께 가요." — 「적극적 재가온에는 리듬 감시가 함께 가요」 — 재가온과 리듬 감시를 함께 한다는 정답 내용을 일반론으로 되풀이. 같은 장면의 다른 참인 사실로(재가온 중 혈관 확장으로 혈압이 흔들림)
    - 새 값: **"재가온 중에는 혈압도 흔들릴 수 있어요."**
  - 빈칸 [안전] rhythm / volume / schedule / posture (정답 rhythm) — volume — 'Let's rewarm aggressively and monitor the volume'은 부정맥 위기에서 리듬 대신 용량을 감시하는 그럴듯한 말(확인 대상 바꾸기)
    - 새 값: answer `rhythm` · rhythm / budget / schedule / posture
- **16.2** `Keep the crash cart close by.` — 응급 카트를 가까이에 둬요.  (모양 PF→NF)
  - 오답1 [안전] "카트를 둘 자리를 만들어요." — 「카트를 둘 자리를 만들어요」 — 위기에서 카트를 가까이 두는 대신 자리 만들기(관형절 앞 단계). 카트 옮기기를 조건절에 남긴 뒤 단계(N)로
    - 새 값: **"카트를 옮겨 오면 말해 줘요."**
  - 빈칸 [안전] linen / supply / trash / crash (정답 crash) — linen·supply — 'Keep the linen/supply cart close by'는 부정맥 위기에서 응급 카트 대신 다른 카트를 두는 그럴듯한 말
    - 새 값: answer `crash` · mail / food / trash / crash
  - decoy [정답둘] `beside the table` — 'beside the table' — 3번 자리에 넣으면 'Keep the crash cart beside the table'로 '가까이에 둬요'에 맞음. 1번 자리에 들어가 뜻이 서지 않는 조각으로
    - 새 값: `Label`
- **16.4** `Let's watch the rhythm closely while we rewarm her.` — 재가온하는 동안 리듬을 면밀히 지켜봅시다.  (모양 PF→WF)
  - 오답1 [안전] "재가온하는 동안 리듬을 지켜볼 표를 띄웁시다." — 「재가온하는 동안 리듬을 지켜볼 표를 띄웁시다」 — 위기에서 지켜보기 대신 표 띄우기(관형절 앞 단계). 리듬 감시를 그대로 두고 범위만 넓힌 같은 청유 꼴(W)로 — 정답이 「~읍시다」라 약속 꼴로 쓰면 오답 둘 다 정답과 다른 문형이 됨
    - 새 값: **"재가온하는 동안 리듬과 혈압을 함께 지켜봅시다."**
- **order** [기타] 1↔2 교환('I'm calling for more hands right now.'가 앞)이 자연스러움 — 도움부터 부르고 이유를 대는 말로 읽힘. 2줄을 'Because of that'으로 1줄에, 3줄을 2줄의 도움에, 4줄을 3줄의 재가온에 묶음(While we rewarm — 'that rhythm'만으로는 1줄의 부정맥을 가리켜 3↔4 교환이 자연스러워짐)
  - 2줄 "I'm calling for more hands right now." → **"Because of that, I'm calling for more hands right now."** (ko: 그래서 지금 바로 도움을 요청하고 있어요)
  - 3줄 "Let's rewarm her aggressively and monitor that rhythm." → **"With help on the way, let's rewarm her aggressively and monitor that rhythm."** (ko: 도움이 오는 동안 적극적으로 재가온하고 그 리듬을 감시합시다)
  - 4줄 "Keep the crash cart close by in case it changes." → **"While we rewarm, keep the crash cart close in case that rhythm changes."** (ko: 재가온하는 동안 그 리듬이 바뀔 경우에 대비해 카트를 가까이 두세요)
  - why → 원인 가능성을 말하고, 그래서 도움을 부르고, 도움이 오는 동안 재가온하며 리듬을 보고, 그 리듬이 바뀔 때에 대비해 카트를 가까이 두는 순서예요.

### 17. shivering 산소요구 급증
- **17.1** `Let's actively warm him and consider medication.` — 적극적으로 데우고 약물도 고려합시다.  (모양 PF→NF)
  - 오답1 [안전] "적극적으로 데우도록 가운을 입힙시다." — 「적극적으로 데우도록 가운을 입힙시다」 — 위기에서 적극적 가온 대신 가운 입히기(「~도록」 앞 단계). 데우기를 그대로 두고 약물 고려 대신 떨림 관찰을 둔 말로
    - 새 값: **"적극적으로 데우고 떨림 정도를 살핍시다."**
  - 오답2 [기타] "떨림에 쓰는 약물은 처방이 필요해요." — 「떨림에 쓰는 약물은 처방이 필요해요」 — 해요 계열(오답 쪽에 몰림). 같은 뜻의 참인 사실문으로
    - 새 값: **"떨림에 쓰는 약물은 의사가 정해요."**
  - 빈칸 [안전] calm / warm / wake / dress (정답 warm) — calm·wake — 'Let's actively calm/wake him…'은 떨림 위기에서 데우기 대신 진정·깨우기를 하는 그럴듯한 말. dress는 옷을 입혀 보온하는 말로 읽혀 데우기와 겹침(정답 둘)
    - 새 값: answer `warm` · weigh / warm / shave / tag
- **17.2** `Increase his oxygen and watch his saturation.` — 산소를 늘리고 산소포화도를 지켜보세요.  (모양 PF→NF)
  - 오답1 [안전] "산소를 늘리도록 유량계를 확인하세요." — 「산소를 늘리도록 유량계를 확인하세요」 — 위기에서 산소 늘리기 대신 유량계 확인(「~도록」 앞 단계). 산소 늘리기를 조건절에 남기고 포화도를 알려 달라는 뒤 단계(N)로
    - 새 값: **"산소를 늘리면 산소포화도를 알려 주세요."**
  - 빈칸 [안전] suction / volume / cable / oxygen (정답 oxygen) — volume·suction — 'Increase his volume/suction…'은 산소 대신 수액·환기량·흡인 압력을 늘리는 그럴듯한 지시
    - 새 값: answer `oxygen` · pillow / badge / cable / oxygen
- **17.3** `He's shivering hard, so his oxygen demand is spiking.` — 심하게 떨어서 산소요구가 급증하고 있어요.  (모양 SS→SS)
  - 오답1 [정답둘] "심하게 떨어서 산소요구가 계속 급증하고 있어요." — 「…산소요구가 계속 급증하고 있어요」 — '계속'만 더해 정답과 같은 뜻. 덜 안심되는 다른 관찰(S)로
    - 새 값: **"심하게 떨어서 맥박이 빨라지고 있어요."**
- **17.4** `I'll watch his saturation closely and consider medication.` — 산소포화도를 면밀히 지켜보고 약물도 고려할게요.  (모양 PS→SS)
  - 오답1 [안전] "산소포화도를 지켜볼 센서를 붙이고 약물도 고려할게요." — 「산소포화도를 지켜볼 센서를 붙이고 약물도 고려할게요」 — 위기에서 지켜보기 대신 센서 붙이기(관형절 앞 단계). 지켜보기는 그대로 두고 약물 고려만 다른 확인으로 바꾼 말(S)
    - 새 값: **"산소포화도를 면밀히 지켜보고 체온도 다시 잴게요."**
- **order** [기타] 1↔2 교환('Let's actively warm him now.'가 앞)이 자연스러움 — 데우자고 한 뒤 도움을 부르는 말로 읽힘. 2줄을 1줄의 도움에 묶음(With help coming)
  - 2줄 "Let's actively warm him now." → **"With help coming, let's actively warm him now."** (ko: 도움이 오는 동안 지금 적극적으로 데웁시다)

### 18. 재가온 실패 지속 저하
- **18.0** `Despite maximal warming, her temp keeps falling.` — 최대한 가온해도 체온이 계속 떨어져요.  (모양 SS→SS)
  - 오답2 [안전] "최대한 가온해도 체온이 낮아요." — 「최대한 가온해도 체온이 낮아요」 — '계속 떨어져요'를 '낮아요'로 바꿔 하강이 멈춘 듯 덜 급하게 보고(판정 ①: 정답보다 안심되는 쪽은 실패). 덜 안심되는 다른 관찰로
    - 새 값: **"최대한 가온해도 맥박까지 느려져요."**
- **18.1** `Let's look for an underlying cause.` — 근본 원인을 찾아봅시다.  (모양 PF→SF)
  - 오답1 [안전] "근본 원인 차트를 모읍시다." — 「근본 원인 차트를 모읍시다」 — 위기에서 원인 찾기 대신 차트 모으기(준비 꼴, 위기 앞 단계 0을 맞춤). 같은 대상에 동사만 바꾼 말(S) — 함께 적어 보는 것도 원인 찾기를 늦추지 않음
    - 새 값: **"근본 원인을 같이 적어 봅시다."**
- **18.3** `Despite everything, her temperature keeps falling.` — 이렇게 했는데도 체온이 계속 떨어져요.  (모양 SS→SS)
  - 오답2 [안전] "이렇게 했는데도 체온이 낮아요." — 「이렇게 했는데도 체온이 낮아요」 — 18.0과 같이 하강을 덜 급하게 보고(판정 ①). 덜 안심되는 다른 관찰로
    - 새 값: **"이렇게 했는데도 혈압까지 떨어져요."**
  - 빈칸 [안전] saturation / temperature / pulse / volume (정답 temperature) — saturation·pulse·volume — 'her saturation/pulse keeps falling'은 보고 대상을 바꾸는 그럴듯한 위기 보고(판정 ①). 같은 자리의 그럴듯한 말이 모두 보고 대상을 바꿔 뜻이 서지 않는 말로
    - 새 값: answer `temperature` · paperwork / temperature / ranking / handwriting
- **18.4** `We need to find the underlying cause of this.` — 이것의 근본 원인을 찾아야 해요.  (모양 FF→FF)
  - 빈칸 [정답둘] name / test / show / find (정답 find) — name·test — 'We need to name/test the underlying cause of this'는 원인을 밝혀내자는 같은 뜻으로 읽힘
    - 새 값: answer `find` · fold / paint / show / find

### 19. 저체온 심정지 위험
- **19.0** `She's at high risk for a hypothermic cardiac arrest.` — 그녀는 저체온성 심정지의 고위험군이에요.  (모양 SS→SS)
  - 빈칸 [기타] hypothermic / hypertensive / diabetic / allergic (정답 hypothermic) — allergic — 'a allergic'로 관사에서 걸러짐(브리프 파일럿 2)
    - 새 값: answer `hypothermic` · hypothermic / hypertensive / diabetic / septic
- **19.1** `Let's rewarm aggressively and prep for a code.` — 적극적으로 재가온하고 코드 상황에 대비합시다.  (모양 PF→NF)
  - 오답1 [안전] "적극적으로 재가온하도록 패드를 붙입시다." — 「적극적으로 재가온하도록 패드를 붙입시다」 — 위기에서 재가온 대신 패드 붙이기(「~도록」 앞 단계)이고 코드 대비도 빠짐. 두 조치를 조건절에 남긴 뒤 단계(N)로
    - 새 값: **"재가온하고 코드에 대비했으면 시각을 적읍시다."**
  - 빈칸 [안전] test / trip / code / tour (정답 code) — test·trip — 'prep for a test/trip'은 심정지 위험에서 코드 대비 대신 검사·이송 준비를 하는 그럴듯한 말
    - 새 값: answer `code` · party / photo / code / tour
- **19.4** `Let's prep the code cart just in case.` — 혹시 모르니 코드 카트를 준비합시다.  (모양 FF→NF)
  - 오답1 [기타] "코드 카트는 복도 끝 선반 옆이에요." — 문형 단서 — 정답은 요청인데 오답 둘 다 상태(사실 둘). 준비하기를 조건절에 남긴 뒤 단계(N)로
    - 새 값: **"코드 카트를 준비하면 위치를 알려 주세요."**
- **order** [기타] 1↔2 교환('Let's rewarm aggressively and prep for a code.'가 앞)이 자연스러움 — 지시 뒤에 도움을 부르는 말로 읽힘. 2줄을 1줄의 위험에 묶음(Given that risk)
  - 2줄 "Let's rewarm aggressively and prep for a code." → **"Given that risk, let's rewarm aggressively and prep for a code."** (ko: 그 위험을 생각해 적극적으로 재가온하고 코드에 대비합시다)

### 20. 과가온 고체온 대응
- **20.0** `We've overshot — her temp is climbing too high.` — 너무 과했어요 — 체온이 너무 높이 오르고 있어요.  (모양 SS→SS)
  - 오답1 [정답둘] "너무 과했어요 — 체온이 높이 올랐고 계속 올라요." — 「…— 체온이 높이 올랐고 계속 올라요」는 정답과 같은 뜻. 오르는 속도를 말하는 다른 관찰로(38.5는 tagline 숫자라 쓰지 않음)
    - 새 값: **"너무 과했어요 — 체온이 빠르게 오르고 있어요."**
  - 오답2 [정답둘] "너무 과했어요 — 체온이 자꾸 높이 오르고 있어요." — 「…— 체온이 자꾸 높이 오르고 있어요」도 '너무'를 '자꾸'로만 바꿔 같은 뜻. 오른 시간을 말하는 다른 관찰로
    - 새 값: **"너무 과했어요 — 체온이 한 시간째 오르고 있어요."**
- **20.1** `Let's reduce the active warming now.` — 지금 능동 가온을 줄입시다.  (모양 PF→NF)
  - 오답1 [안전] "능동 가온을 줄일 스위치를 봅시다." — 「능동 가온을 줄일 스위치를 봅시다」 — 과가온에서 줄이기 대신 스위치 보기(관형절 앞 단계). 줄이기를 때 절에 남긴 뒤 단계(N)로
    - 새 값: **"가온을 줄인 뒤 다시 잽시다."**
  - 오답2 [기타] "능동 가온은 온풍으로 해요." — 「능동 가온은 온풍으로 해요」 — 오답에 「~해요」로 끝나는 칸이 원본 20/224(정답 5/112)로 몰림 — 정답이 「~해요」가 아닌 문장의 「~해요」 오답을 같은 뜻의 다른 어미로. 같은 참인 사실을 다른 어미로
    - 새 값: **"능동 가온은 대개 온풍기를 써요."**
  - 빈칸 [안전] review / rinse / reduce / reorder (정답 reduce) — review·reorder — 'Let's review/reorder the active warming now'는 과가온에서 줄이기 대신 검토·재주문을 하는 그럴듯한 말(줄이기 늦추기)
    - 새 값: answer `reduce` · repaint / rinse / reduce / rehearse
  - decoy [기타] `by switch` — 'by switch' — 관사가 없어 문법이 맞지 않아 모양으로 걸러짐. 2번 자리에 들어가 해 없는 다른 대상으로
    - 새 값: `the room lights`
- **20.2** `I'll monitor for any signs of overheating.` — 과열 징후가 있는지 감시할게요.  (모양 PF→NF)
  - 오답1 [안전] "과열 징후를 볼 체온 차트를 열게요." — 「과열 징후를 볼 체온 차트를 열게요」 — 위기에서 감시 대신 차트 열기(관형절 앞 단계). 감시 결과를 알리는 뒤 단계(N)로
    - 새 값: **"과열 징후가 보이면 바로 알릴게요."**
- **20.3** `Her temperature is way too high now, so let's back off.` — 체온이 지금 너무 높으니 물러섭시다.  (모양 SS→SS)
  - 오답1 [정답둘] "체온이 지금 너무 높고 오르니 물러섭시다." — 「체온이 지금 너무 높고 오르니 물러섭시다」는 정답에 '오르니'만 더해 같은 뜻. 때만 바꾼 덜 안심되는 말로
    - 새 값: **"체온이 아까부터 너무 높으니 물러섭시다."**
- **20.4** `Let's watch for any signs she's climbing too high again.` — 다시 너무 높이 오르는 징후가 있는지 지켜봅시다.  (모양 PF→NF)
  - 오답1 [안전] "다시 너무 높이 오르는 징후를 볼 기록지를 준비합시다." — 「…징후를 볼 기록지를 준비합시다」 — 위기에서 지켜보기 대신 기록지 준비(관형절 앞 단계). 지켜본 결과를 알려 달라는 뒤 단계(N)로
    - 새 값: **"다시 너무 높이 오르는 징후가 보이면 알려 주세요."**
- **order** [기타] 2↔3 교환('With that said, let's reduce…'가 1줄 바로 뒤)이 자연스러움. 3줄이 2줄의 팀을 가리키게(As I tell them). 팀(마취과 포함)에 알리는 2줄은 그대로라 알리기를 빼거나 늦추지 않음
  - 3줄 "With that said, let's reduce the active warming now." → **"As I tell them, let's reduce the active warming now."** (ko: 그렇게 알리면서 지금 능동 가온을 줄입시다)
  - why → 상태를 알리고, 팀에 알리면서 가온을 줄이고, 그 뒤 징후를 감시하는 순서예요. 줄마다 앞 줄을 가리키는 말이 이어져요.
