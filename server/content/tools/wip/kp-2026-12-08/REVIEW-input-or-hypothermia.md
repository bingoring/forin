# or-hypothermia — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 112개, 뉘앙스 63문항, order 21장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].


## 0. 중심 체온 지속 감시 — seed 바뀜, 전부 실음
- persona: Hannah Cole (Circulating RN / Female) · mood neutral · 협조적 · 다음 할 일을 묻는다 · role colleague
- tagline: We're almost ready to start — anything you want set up before we prep?
- brief: 수술 내내 중심 체온을 지속적으로 감시하세요.
- goals: ['중심 체온을 지속적으로 감시한다', '체온 변화를 조기에 파악한다']
- keyPhrases: ["Let's monitor her core temperature continuously.", "I'll watch for any downward trend.", 'Keeping her normothermic is the goal.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Female · neutral · 꼼꼼하고 감시에 충실 · 수치를 확인하며 말한다
  - 옛 tagline: Let's keep a continuous core temp reading on her throughout the case.

### 0.0 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's monitor her core temperature continuously.
  ko: 심부 체온을 지속적으로 감시합시다.
  chunks: Let's monitor / her core temperature / continuously / .
  goal: 1 · tag: 지속 감시 · icon: monitor
  why: Let's는 함께 하자는 제안이라 팀이 같이 맡는 일로 들려요. continuously가 한 번 재고 끝내는 일이 아님을 알려요. 감시를 누가 맡는지는 기관 정책을 따라요.
  distractorsKo: ['수술마다 심부 체온을 지속적으로 감시합시다.', '심부 체온 수치가 기록지에 남아요.']
  blank: core ← ['baseline', 'target', 'discharge', 'core']
  decoy: on the monitor
    decoy@0: on the monitor her core temperature continuously.
    decoy@1: Let's monitor on the monitor continuously.
    decoy@2: Let's monitor her core temperature on the monitor.
검토 B가 본 옛 값:
  en: Let's monitor her core temperature continuously.
  ko: 그녀의 심부 체온을 지속적으로 감시합시다.
  chunks: Let's monitor / her core temperature / continuously / .
  goal: 1 · tag: 지속 감시 · icon: monitor
  why: Let's는 함께 하자는 제안이라 팀이 같이 맡는 일로 들려요. continuously가 한 번 재고 끝내는 일이 아님을 알려요. 감시를 누가 맡는지는 기관 정책을 따라요.
  distractorsKo: ['모든 수술에서 심부 체온을 지속적으로 감시합시다.', '그녀의 심부 체온 수치가 기록지에 남아요.']
  blank: core ← ['baseline', 'target', 'discharge', 'core']
  decoy: on the monitor

### 0.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: I'll watch for any downward trend.
  ko: 하강 추세가 있는지 지켜볼게요.
  chunks: I'll watch / for / any downward trend / .
  goal: 2 · tag: 추세 감시 · icon: chartup
  why: I'll watch는 내가 맡겠다고 알리는 틀이에요. for any는 작은 변화도 놓치지 않겠다는 범위를 넓혀 줘요.
  distractorsKo: ['하강 추세 그래프를 크게 띄울게요.', '하강 추세 옆에 시각이 찍혀요.']
  blank: downward ← ['weekly', 'inward', 'downward', 'forward']
  decoy: any weekly trend
    decoy@0: any weekly trend for any downward trend.
    decoy@1: I'll watch any weekly trend any downward trend.
    decoy@2: I'll watch for any weekly trend.
검토 B가 본 옛 값:
  en: I'll watch for any downward trend.
  ko: 하강 추세가 있는지 지켜볼게요.
  chunks: I'll watch / for any / downward trend / .
  goal: 2 · tag: 추세 감시 · icon: chartup
  why: I'll watch는 내가 맡겠다고 알리는 틀이에요. for any는 작은 변화도 놓치지 않겠다는 범위를 넓혀 줘요.
  distractorsKo: ['하강 추세 그래프를 크게 띄울게요.', '하강 추세 옆에 시각이 찍혀요.']
  blank: downward ← ['weekly', 'inward', 'downward', 'forward']
  decoy: over time

### 0.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Keeping her normothermic is the goal.
  ko: 정상체온을 유지하는 것이 목표예요.
  chunks: Keeping her normothermic / is / the goal / .
  goal: 1 · tag: 목표 공유 · icon: star
  why: 동명사 주어(Keeping…)로 목표를 한 덩어리로 말해요. is the goal은 팀이 같은 방향을 보게 하는 말이에요.
  distractorsKo: ['정상체온 유지는 두 번째 목표예요.', '정상체온을 유지하는 도구가 마련됐어요.']
  blank: goal ← ['goal', 'risk', 'problem', 'cost']
  decoy: the risk
    decoy@0: the risk is the goal.
    decoy@1: Keeping her normothermic the risk the goal.
    decoy@2: Keeping her normothermic is the risk.
검토 B가 본 옛 값:
  en: Keeping her normothermic is the goal.
  ko: 정상체온을 유지하는 것이 목표예요.
  chunks: Keeping her / normothermic / is the goal / .
  goal: 1 · tag: 목표 공유 · icon: star
  why: 동명사 주어(Keeping…)로 목표를 한 덩어리로 말해요. is the goal은 팀이 같은 방향을 보게 하는 말이에요.
  distractorsKo: ['정상체온 유지는 두 번째 목표예요.', '정상체온을 유지하는 도구가 마련됐어요.']
  blank: goal ← ['goal', 'risk', 'problem', 'cost']
  decoy: risk

### 0.3 — B와 다른 필드: 없음
지금:
  en: Let me check her temperature right now.
  ko: 지금 바로 체온을 확인할게요.
  chunks: Let me check / her temperature / right now / .
  goal: 1 · tag: 즉시 확인 · icon: magnify
  why: Let me는 내가 직접 하겠다고 허락을 구하듯 알리는 틀이에요. right now가 지체 없음을 강조해요.
  distractorsKo: ['체온을 확인할 체온계를 꺼내 올게요.', '지금 바로 체온 차트를 열게요.']
  blank: check ← ['raise', 'check', 'weigh', 'steady']
  decoy: by the monitor
    decoy@0: by the monitor her temperature right now.
    decoy@1: Let me check by the monitor right now.
    decoy@2: Let me check her temperature by the monitor.

### 0.4 — B와 다른 필드: 없음
지금:
  en: We can't afford to lose track of even a small drop.
  ko: 작은 하강조차 놓치면 안 돼요.
  chunks: We can't afford / to lose track / of even / a small drop / .
  goal: 2 · tag: 놓치지 않기 · icon: magnify
  why: can't afford는 여유가 없다는 완곡한 강조예요. lose track은 계속 따라가던 흐름을 놓친다는 관용 표현이에요.
  distractorsKo: ['작은 하강조차 보고가 늦으면 안 돼요.', '작은 하강도 선으로 그려져요.']
  blank: track ← ['track', 'speed', 'power', 'grip']
  decoy: of the whole case
    decoy@0: of the whole case to lose track of even a small drop.
    decoy@1: We can't afford of the whole case of even a small drop.
    decoy@2: We can't afford to lose track of the whole case a small drop.
    decoy@3: We can't afford to lose track of even of the whole case.

### 0.5 — B와 다른 필드: chunks
지금:
  en: I'll flag it to the team if the trend keeps dropping.
  ko: 추세가 내려가면 팀에 바로 알릴게요.
  chunks: I'll flag it / to the team / if / the trend keeps dropping / .
  goal: 2 · tag: 팀에 알림 · icon: bell
  why: flag it은 눈에 띄게 알린다는 뜻이에요. 조건을 뒤에 붙여 언제 알리는지 분명히 해요.
  distractorsKo: ['추세 선을 팀 쪽으로도 돌릴게요.', '내려가는 추세는 선이 꺾여 그려져요.']
  blank: team ← ['printer', 'monitor', 'cart', 'team']
  decoy: politely
    decoy@0: politely to the team if the trend keeps dropping.
    decoy@1: I'll flag it politely if the trend keeps dropping.
    decoy@2: I'll flag it to the team politely the trend keeps dropping.
    decoy@3: I'll flag it to the team if politely.
검토 B가 본 옛 값:
  en: I'll flag it to the team if the trend keeps dropping.
  ko: 추세가 내려가면 팀에 바로 알릴게요.
  chunks: I'll flag it / to the team / if the trend / keeps dropping / .
  goal: 2 · tag: 팀에 알림 · icon: bell
  why: flag it은 눈에 띄게 알린다는 뜻이에요. 조건을 뒤에 붙여 언제 알리는지 분명히 해요.
  distractorsKo: ['추세 선을 팀 쪽으로도 돌릴게요.', '내려가는 추세는 선이 꺾여 그려져요.']
  blank: team ← ['printer', 'monitor', 'cart', 'team']
  decoy: politely

### 뉘앙스 0·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-monitor
    - w-core
    - w-temperature
    - w-continuously
    cue: '간호사 → 순회간호사: 수술 시작 전, 중심 체온 화면을 처음부터 끝까지 띄워 두자고 가볍게 제안한다.'
    scale:
    - Can we keep an eye on her temperature?
    - Let's keep her core temperature on continuous watch.
    - Nobody leaves that temperature screen unwatched.
    answerAt: 1
    why: 중심 체온은 한 번 재고 끝내는 값이 아니라 흐름을 봐야 해요. 막연히 '한번 봐 줘요'는 언제 볼지 남지 않고, 아무도 화면을 못 떠난다는 말은 다른 일을 막아요. 감시 방법과 위치는 기관 정책을 따라요.
    example: Let's keep her core temperature on continuous watch.
    exKo: 심부 체온을 계속 지켜봅시다.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-monitor
    - w-core
    - w-temperature
    - w-continuously
    cue: '간호사 → 순회간호사: 수술 시작 전, 중심 체온 화면을 처음부터 끝까지 띄워 두자고 가볍게 제안한다.'
    scale:
    - Can we keep an eye on her temperature?
    - Let's keep her core temperature on continuous watch.
    - Nobody leaves that temperature screen unwatched.
    answerAt: 1
    why: 중심 체온은 한 번 재고 끝내는 값이 아니라 흐름을 봐야 해요. 막연히 '한번 봐 줘요'는 언제 볼지 남지 않고, 아무도 화면을 못 떠난다는 말은 다른 일을 막아요. 감시 방법과 위치는 기관 정책을 따라요.
    example: Let's keep her core temperature on continuous watch.
    exKo: 그녀의 심부 체온을 계속 지켜봅시다.

### 뉘앙스 0·1 context — B와 다름
지금:
    kind: context
    words:
    - w-core
    - w-temperature
    word: core temperature
    ko: 심부 체온
    scenes:
    - who: 간호사 → 순회간호사
      icon: me
      en: Let's keep her core temperature on the monitor the whole case.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Your core temperature will be tracked continuously by a probe, so we can catch any downward trend.
      ok: false
      fix: We'll keep checking your temperature during surgery to make sure you stay warm.
    - who: 마취 기록
      icon: board
      en: Core temperature probe in place; reading charted continuously.
      ok: true
    why: 의료진끼리는 정확한 임상어가 빠르고 분명해요. 같은 말을 환자에게 풀이 없이 하면 무엇을 하는지 남지 않고 낯설기만 해요. 환자에게는 무엇을 왜 하는지를 쉬운 말로 전해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-core
    - w-temperature
    word: core temperature
    ko: 심부 체온
    scenes:
    - who: 간호사 → 순회간호사
      icon: me
      en: Let's keep her core temperature on the monitor all case.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Your core temperature will be tracked continuously by a probe, so we can catch any downward trend.
      ok: false
      fix: We'll keep checking your temperature during surgery to make sure you stay warm.
    - who: 마취 기록
      icon: board
      en: Core temperature probe in place; reading charted continuously.
      ok: true
    why: 의료진끼리는 정확한 임상어가 빠르고 분명해요. 같은 말을 환자에게 풀이 없이 하면 무엇을 하는지 남지 않고 낯설기만 해요. 환자에게는 무엇을 왜 하는지를 쉬운 말로 전해요.

### 뉘앙스 0·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-monitor
    - w-core
    - w-temperature
    - w-continuously
    who: 간호사 → 순회간호사 · 체온 감시
    icon: me
    before:
    - ''
    - I'll check her temperature once the case is over.
    - ''
    options:
    - Let's keep the core temperature on the monitor the whole case.
    - I'll check her temperature once the case is over.
    - I'll move the temperature probe wherever I like.
    answer: Let's keep the core temperature on the monitor the whole case.
    notes:
      Let's keep the core temperature on the monitor the whole case.: 수술 내내 화면에 띄워 두자고 해서 하강 추세를 늦지 않게 본다.
      I'll check her temperature once the case is over.: 끝난 뒤에 재면 수술 중에 생긴 하강을 아무도 보지 못한다.
      I'll move the temperature probe wherever I like.: 탐침 위치와 방법은 기관 정책과 제조사 사용 설명을 따르는 일이라 마음대로 정하지 않는다.
    why: 저체온은 수술 중에 서서히 쌓이니 끝난 뒤에 확인하면 늦어요. 감시는 수술 내내 이어지고, 탐침은 정해진 방식대로 써요.
    ko: 수술 내내 심부 체온을 화면에 띄워 둬요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-monitor
    - w-core
    - w-temperature
    - w-continuously
    who: 간호사 → 순회간호사 · 체온 감시
    icon: me
    before:
    - ''
    - I'll check her temperature once the case is over.
    - ''
    options:
    - Let's keep the core temperature on the monitor all case.
    - I'll check her temperature once the case is over.
    - I'll move the temperature probe wherever I like.
    answer: Let's keep the core temperature on the monitor all case.
    notes:
      Let's keep the core temperature on the monitor all case.: 수술 내내 화면에 띄워 두자고 해서 하강 추세를 늦지 않게 본다.
      I'll check her temperature once the case is over.: 끝난 뒤에 재면 수술 중에 생긴 하강을 아무도 보지 못한다.
      I'll move the temperature probe wherever I like.: 탐침 위치와 방법은 기관 정책과 제조사 사용 설명을 따르는 일이라 마음대로 정하지 않는다.
    why: 저체온은 수술 중에 서서히 쌓이니 끝난 뒤에 확인하면 늦어요. 감시는 수술 내내 이어지고, 탐침은 정해진 방식대로 써요.
    ko: 수술 내내 심부 체온을 화면에 띄워 둬요

### order 0 — B와 같음
지금:
  ko 체온 감시 흐름 4문장 순서 · why 목표를 먼저 말하고, 그 방법을 정하고, 지금 값을 확인한 뒤, 내려가면 알리는 순서예요. 줄마다 앞 줄을 가리키는 말(it)이 이어져요.
  - Our goal is to keep her normothermic. | 목표는 정상체온 유지예요 | 목표
  - To get there, let's monitor her core temperature continuously. | 그러려면 심부 체온을 지속 감시합시다 | 방법
  - Let me check where it stands right now. | 지금 어디쯤인지 확인할게요 | 확인
  - If it keeps trending down, I'll flag it to the team. | 계속 내려가면 팀에 알릴게요 | 보고

## 1. 가온 담요 적용 — seed 바뀜, 전부 실음
- persona: Eric Sanders (Circulating RN / Male) · mood neutral · 실행이 빠르고 준비성이 좋음 · 도울 일을 묻는다 · role colleague
- tagline: She's on the table and uncovered right now — what do you want on her?
- brief: forced-air 가온 담요를 적용해 체온을 유지하세요.
- goals: ['가온 담요를 적용한다', '능동 가온으로 체온을 유지한다']
- keyPhrases: ["Let's place the forced-air warmer now.", 'Active warming keeps her temperature up.', "I'll set it to the appropriate temperature."]
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Male · neutral · 실행이 빠르고 준비성이 좋음 · 간결히 행동을 알린다
  - 옛 tagline: Let's get the forced-air warming blanket on before we lose any body heat.

### 1.0 (keyPhrase) — B와 다른 필드: ko, tag, why, distractorsKo
지금:
  en: Let's place the forced-air warmer now.
  ko: 지금 강제 온풍식 가온기를 적용합시다.
  chunks: Let's place / the forced-air warmer / now / .
  goal: 1 · tag: 가온기 적용 · icon: bulb
  why: Let's place는 함께 적용하자는 제안이에요. forced-air warmer는 담요에 온풍을 불어 넣는 장비의 이름이에요.
  distractorsKo: ['가온기 적용 전에 피부를 살핍시다.', '강제 온풍식 가온기는 담요에 연결해 써요.']
  blank: place ← ['test', 'plug', 'place', 'dust']
  decoy: beside the bed
    decoy@0: beside the bed the forced-air warmer now.
    decoy@1: Let's place beside the bed now.
    decoy@2: Let's place the forced-air warmer beside the bed.
검토 B가 본 옛 값:
  en: Let's place the forced-air warmer now.
  ko: 지금 강제 온풍식 온풍기를 놓읍시다.
  chunks: Let's place / the forced-air warmer / now / .
  goal: 1 · tag: 온풍기 놓기 · icon: bulb
  why: Let's place는 함께 놓자는 제안이에요. forced-air warmer는 담요에 온풍을 불어 넣는 장비의 이름이에요.
  distractorsKo: ['온풍기를 놓기 전에 피부를 살핍시다.', '강제 온풍식 온풍기는 담요에 연결해 써요.']
  blank: place ← ['test', 'plug', 'place', 'dust']
  decoy: beside the bed

### 1.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Active warming keeps her temperature up.
  ko: 능동 가온이 체온을 유지시켜 줘요.
  chunks: Active warming / keeps her temperature / up / .
  goal: 2 · tag: 능동 가온 · icon: bulb
  why: Active warming은 열을 더해 주는 방식이라는 뜻이에요. 주어를 방법으로 세워 효과를 바로 말해요.
  distractorsKo: ['능동 가온이 공기를 데워 줘요.', '능동 가온 장치는 전기로 돌아가요.']
  blank: temperature ← ['pressure', 'temperature', 'rhythm', 'oxygen']
  decoy: over time
    decoy@0: over time keeps her temperature up.
    decoy@1: Active warming over time up.
    decoy@2: Active warming keeps her temperature over time.

### 1.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: I'll set it to the appropriate temperature.
  ko: 적절한 온도로 설정할게요.
  chunks: I'll set it / to / the appropriate temperature / .
  goal: 2 · tag: 온도 설정 · icon: gear
  why: I'll set it은 내가 직접 맞추겠다는 말이에요. appropriate는 제조사 사용 설명과 기관 정책에 맞는다는 뜻이에요.
  distractorsKo: ['적절한 온도 설정 방법을 읽을게요.', '적절한 온도 눈금을 볼게요.']
  blank: appropriate ← ['previous', 'average', 'different', 'appropriate']
  decoy: the previous temperature
    decoy@0: the previous temperature to the appropriate temperature.
    decoy@1: I'll set it the previous temperature the appropriate temperature.
    decoy@2: I'll set it to the previous temperature.
검토 B가 본 옛 값:
  en: I'll set it to the appropriate temperature.
  ko: 적절한 온도로 설정할게요.
  chunks: I'll set it / to the appropriate / temperature / .
  goal: 2 · tag: 온도 설정 · icon: gear
  why: I'll set it은 내가 직접 맞추겠다는 말이에요. appropriate는 제조사 사용 설명과 기관 정책에 맞는다는 뜻이에요.
  distractorsKo: ['적절한 온도 설정 방법을 읽을게요.', '적절한 온도 눈금을 볼게요.']
  blank: appropriate ← ['previous', 'average', 'different', 'appropriate']
  decoy: on the display

### 1.3 — B와 다른 필드: 없음
지금:
  en: Let's cover her quickly before we lose any body heat.
  ko: 체온을 잃기 전에 얼른 덮읍시다.
  chunks: Let's cover her / quickly / before we lose / any body heat / .
  goal: 1 · tag: 서둘러 덮기 · icon: bandage
  why: before 절은 열을 잃기 전이 덮을 때라는 기준을 줘요. quickly는 덮는 속도를 강조해요.
  distractorsKo: ['얼른 담요를 가져옵시다.', '체온 손실은 노출된 피부로 커요.']
  blank: body ← ['body', 'room', 'ward', 'bed']
  decoy: with the warm one
    decoy@0: with the warm one quickly before we lose any body heat.
    decoy@1: Let's cover her with the warm one before we lose any body heat.
    decoy@2: Let's cover her quickly with the warm one any body heat.
    decoy@3: Let's cover her quickly before we lose with the warm one.

### 1.4 — B와 다른 필드: distractorsKo
지금:
  en: This blanket should keep her much warmer.
  ko: 이 담요가 체온을 훨씬 더 따뜻하게 지켜줄 거예요.
  chunks: This blanket / should keep her / much warmer / .
  goal: 1 · tag: 담요 효과 · icon: bandage
  why: should는 기대되는 효과를 부드럽게 말해요. much warmer로 담요의 쓰임을 구체화해요.
  distractorsKo: ['이 담요가 체온을 조금만 더 따뜻하게 지켜줄 거예요.', '이 담요에 가온기 호스가 잘 연결됐어요.']
  blank: warmer ← ['heavier', 'warmer', 'lighter', 'cleaner']
  decoy: for a while
    decoy@0: for a while should keep her much warmer.
    decoy@1: This blanket for a while much warmer.
    decoy@2: This blanket should keep her for a while.
검토 B가 본 옛 값:
  en: This blanket should keep her much warmer.
  ko: 이 담요가 체온을 훨씬 더 따뜻하게 지켜줄 거예요.
  chunks: This blanket / should keep her / much warmer / .
  goal: 1 · tag: 담요 효과 · icon: bandage
  why: should는 기대되는 효과를 부드럽게 말해요. much warmer로 담요의 쓰임을 구체화해요.
  distractorsKo: ['이 담요가 체온을 조금만 더 따뜻하게 지켜줄 거예요.', '이 담요에 온풍기 호스가 잘 연결됐어요.']
  blank: warmer ← ['heavier', 'warmer', 'lighter', 'cleaner']
  decoy: for a while

### 1.5 — B와 다른 필드: 없음
지금:
  en: I'll check the setting once it's on.
  ko: 장치를 켠 뒤 설정을 확인할게요.
  chunks: I'll check / the setting / once it's on / .
  goal: 2 · tag: 설정 확인 · icon: check
  why: once it's on은 켠 시점을 기준으로 삼는 틀이에요. 켜는 것에서 끝내지 않고 설정까지 본다는 뜻이에요.
  distractorsKo: ['장치를 켜기 전에 설명서를 펼게요.', '설정은 장치 옆 다이얼로 바꿔요.']
  blank: on ← ['off', 'full', 'on', 'loose']
  decoy: by hand
    decoy@0: by hand the setting once it's on.
    decoy@1: I'll check by hand once it's on.
    decoy@2: I'll check the setting by hand.

### 뉘앙스 1·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-place
    - w-forcedair
    - w-warmer
    cue: '간호사 → 순회간호사: 환자가 막 노출됐고 열이 빠지는 중이다. 담요를 지체 없이 씌워 달라고 청한다.'
    scale:
    - Could someone place the warmer when free?
    - Let's place the forced-air warmer soon.
    - Let's place the forced-air warmer now, please.
    answerAt: 2
    why: 노출된 동안에는 열이 계속 빠져나가요. 준비가 끝났는데 '여유 될 때', '곧'이라고 하면 시작이 미뤄지니, 이럴 때는 '지금'과 정중한 요청이 함께 가야 해요. 설정은 제조사 사용 설명과 기관 정책을 따라요.
    example: Let's place the forced-air warmer now, please.
    exKo: 지금 강제 온풍식 가온기를 적용해 주세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-place
    - w-forcedair
    - w-warmer
    cue: '간호사 → 순회간호사: 환자가 막 노출됐고 열이 빠지는 중이다. 담요를 지체 없이 씌워 달라고 청한다.'
    scale:
    - Could someone place the warmer when free?
    - Let's place the forced-air warmer soon.
    - Let's place the forced-air warmer now, please.
    answerAt: 2
    why: 노출된 동안에는 열이 계속 빠져나가요. 준비가 끝났는데 '여유 될 때', '곧'이라고 하면 시작이 미뤄지니, 이럴 때는 '지금'과 정중한 요청이 함께 가야 해요. 설정은 제조사 사용 설명과 기관 정책을 따라요.
    example: Let's place the forced-air warmer now, please.
    exKo: 지금 강제 온풍식 온풍기를 놓아 주세요.

### 뉘앙스 1·1 context — B와 다름
지금:
    kind: context
    words:
    - w-blanket
    - w-keep
    word: blanket
    ko: 담요
    scenes:
    - who: 간호사 → 순회간호사
      icon: me
      en: Let's get the blanket on her now.
      ok: true
    - who: 마취 기록
      icon: board
      en: Forced-air blanket applied; setting checked after start.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: This blanket delivers forced-air convective warming at a regulated temperature.
      ok: false
      fix: This warm blanket blows gentle warm air around you so you stay comfortable.
    why: 동료에게는 장비의 방식을 정확히 말해도 돼요. 환자에게 같은 말을 풀이 없이 하면 알아듣지 못해요. 환자에게는 무엇이 어떻게 느껴지는지를 쉬운 말로 알려요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-blanket
    - w-keep
    word: blanket
    ko: 담요
    scenes:
    - who: 간호사 → 순회간호사
      icon: me
      en: Let's get the blanket on before we uncover her.
      ok: true
    - who: 마취 기록
      icon: board
      en: Forced-air blanket applied; setting checked after start.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: This blanket delivers forced-air convective warming at a regulated temperature.
      ok: false
      fix: This warm blanket blows gentle warm air around you so you stay comfortable.
    why: 동료에게는 장비의 방식을 정확히 말해도 돼요. 환자에게 같은 말을 풀이 없이 하면 알아듣지 못해요. 환자에게는 무엇이 어떻게 느껴지는지를 쉬운 말로 알려요.

### 뉘앙스 1·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-place
    - w-forcedair
    - w-warmer
    - w-blanket
    who: 간호사 → 순회간호사 · 가온 담요
    icon: me
    before:
    - ''
    - Let's blow the warmer hose straight onto her chest.
    - ''
    options:
    - I'll leave the warmer off until she's visibly cold.
    - Let's connect the hose to the blanket and place it now.
    - Let's blow the warmer hose straight onto her chest.
    answer: Let's connect the hose to the blanket and place it now.
    notes:
      I'll leave the warmer off until she's visibly cold.: 추워 보일 때까지 기다리면 이미 열이 많이 빠진 뒤다.
      Let's connect the hose to the blanket and place it now.: 호스는 담요에 연결해 쓰는 것이 제조사 사용 설명의 방식이다.
      Let's blow the warmer hose straight onto her chest.: 호스를 담요 없이 몸에 바로 대면 제조사 사용 설명에 어긋나고 피부 손상 위험이 있다.
    why: 강제공기 가온기는 호스를 전용 담요에 연결해 써요. 호스로 바로 불지 않고, 차가워질 때까지 기다리지도 않아요.
    ko: 호스를 담요에 연결해서 지금 씌워요

### order 1 — B와 다름
지금:
  ko 온풍 담요 4문장 순서 · why 덮고, 담요에 가온기를 연결하고, 온도를 맞춘 뒤 다시 확인하는 순서예요. 줄마다 앞 줄의 것을 가리키는 말이 이어져요.
  - Let's get the blanket over her before she loses heat. | 열을 잃기 전에 담요를 덮읍시다 | 덮기
  - I'll attach the warmer hose to it. | 그 담요에 가온기 호스를 연결할게요 | 연결
  - Once it's connected, I'll set the temperature. | 연결되면 온도를 설정할게요 | 설정
  - When it's running, I'll check that setting again. | 작동하면 그 설정을 다시 확인할게요 | 재확인
검토 B가 본 옛 order:
  ko 온풍 담요 4문장 순서 · why 덮고, 담요에 온풍기를 연결하고, 온도를 맞춘 뒤 다시 확인하는 순서예요. 줄마다 앞 줄의 것을 가리키는 말이 이어져요.
  - Let's get the blanket over her before she loses heat. | 열을 잃기 전에 담요를 덮읍시다 | 덮기
  - I'll attach the warmer hose to it. | 그 담요에 온풍기 호스를 연결할게요 | 연결
  - Once it's connected, I'll set the temperature. | 연결되면 온도를 설정할게요 | 설정
  - When it's running, I'll check that setting again. | 작동하면 그 설정을 다시 확인할게요 | 재확인

## 2. 가온 수액 적용 — seed 바뀜, 전부 실음
- persona: Megan Ford (Circulating RN / Female) · mood neutral · 성실하고 손이 빠름 · 준비 상황을 알린다 · role colleague
- tagline: I've got her IV bags spiked and ready to hang.
- brief: 수액을 가온하여 투여해 열손실을 예방하세요.
- goals: ['수액을 가온하여 투여한다', '수액으로 인한 열손실을 예방한다']
- keyPhrases: ["Let's warm the IV fluids before infusing.", 'Cold fluids drop the core temperature fast.', "I'll set up the fluid warmer now."]
- 바뀐 seed 필드: persona.speakingStyle, persona.personality, tagline
  - 옛 persona: Circulating RN / Female · neutral · 성실하고 세심함 · 조치를 차분히 알린다
  - 옛 tagline: Let's run her IV fluids through the fluid warmer to prevent heat loss.

### 2.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's warm the IV fluids before infusing.
  ko: 주입하기 전에 정맥 수액을 데웁시다.
  chunks: Let's warm / the IV fluids / before infusing / .
  goal: 1 · tag: 수액 가온 · icon: bulb
  why: Let's warm은 함께 데우자는 제안이에요. before infusing은 데우는 때를 주입 이전으로 못 박아요.
  distractorsKo: ['정맥 수액 가온기를 꺼내 옵시다.', '정맥 수액 걸이를 정리합시다.']
  blank: warm ← ['label', 'weigh', 'warm', 'sort']
  decoy: with the pump
    decoy@0: with the pump the IV fluids before infusing.
    decoy@1: Let's warm with the pump before infusing.
    decoy@2: Let's warm the IV fluids with the pump.

### 2.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Cold fluids drop the core temperature fast.
  ko: 차가운 수액은 심부 체온을 빠르게 떨어뜨려요.
  chunks: Cold fluids / drop / the core temperature / fast / .
  goal: 2 · tag: 위험 설명 · icon: faceWorried
  why: Cold fluids를 주어로 세워 위험의 원인을 먼저 말해요. fast가 결과의 속도를 강조해요.
  distractorsKo: ['차가운 수액은 냉장 선반에 보관돼요.', '차가운 수액은 환자에게 떨림을 일으켜요.']
  blank: fast ← ['slowly', 'fast', 'rarely', 'gently']
  decoy: over time
    decoy@0: over time drop the core temperature fast.
    decoy@1: Cold fluids over time the core temperature fast.
    decoy@2: Cold fluids drop over time fast.
    decoy@3: Cold fluids drop the core temperature over time.
검토 B가 본 옛 값:
  en: Cold fluids drop the core temperature fast.
  ko: 차가운 수액은 심부 체온을 빠르게 떨어뜨려요.
  chunks: Cold fluids / drop the core / temperature fast / .
  goal: 2 · tag: 위험 설명 · icon: faceWorried
  why: Cold fluids를 주어로 세워 위험의 원인을 먼저 말해요. fast가 결과의 속도를 강조해요.
  distractorsKo: ['차가운 수액은 냉장 선반에 보관돼요.', '차가운 수액은 환자에게 떨림을 일으켜요.']
  blank: fast ← ['slowly', 'fast', 'rarely', 'gently']
  decoy: over time

### 2.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll set up the fluid warmer now.
  ko: 지금 수액 가온기를 준비할게요.
  chunks: I'll set up / the fluid warmer / now / .
  goal: 2 · tag: 가온기 준비 · icon: gear
  why: set up은 쓸 수 있게 준비한다는 구동사예요. 내가 직접 하겠다고 알리는 I'll 틀이에요.
  distractorsKo: ['수액 가온기를 두 대 준비할게요.', '지금 수액 가온기 선을 풀게요.']
  blank: fluid ← ['towel', 'bottle', 'monitor', 'fluid']
  decoy: behind the cart
    decoy@0: behind the cart the fluid warmer now.
    decoy@1: I'll set up behind the cart now.
    decoy@2: I'll set up the fluid warmer behind the cart.

### 2.3 — B와 다른 필드: distractorsKo
지금:
  en: Let's make sure every bag is warmed before it goes in.
  ko: 들어가기 전에 모든 백이 데워졌는지 확인합시다.
  chunks: Let's make sure / every bag / is warmed / before it goes in / .
  goal: 1 · tag: 백 확인 · icon: check
  why: Let's make sure는 함께 확인하자는 틀이에요. every는 하나도 빠뜨리지 않는다는 범위를 정해요.
  distractorsKo: ['수액 가온기는 수액을 체온 가까이 데워요.', '들어가기 전에 모든 백을 보온함에 넣읍시다.']
  blank: warmed ← ['warmed', 'priced', 'opened', 'folded']
  decoy: and clamped
    decoy@0: and clamped every bag is warmed before it goes in.
    decoy@1: Let's make sure and clamped is warmed before it goes in.
    decoy@2: Let's make sure every bag and clamped before it goes in.
    decoy@3: Let's make sure every bag is warmed and clamped.
검토 B가 본 옛 값:
  en: Let's make sure every bag is warmed before it goes in.
  ko: 들어가기 전에 모든 백이 데워졌는지 확인합시다.
  chunks: Let's make sure / every bag / is warmed / before it goes in / .
  goal: 1 · tag: 백 확인 · icon: check
  why: Let's make sure는 함께 확인하자는 틀이에요. every는 하나도 빠뜨리지 않는다는 범위를 정해요.
  distractorsKo: ['모든 백이 데워졌는지 확인하면 걸어 둡시다.', '들어가기 전에 모든 백을 보온함에 넣읍시다.']
  blank: warmed ← ['warmed', 'priced', 'opened', 'folded']
  decoy: and clamped

### 2.4 — B와 다른 필드: 없음
지금:
  en: I'll check the fluid temperature before infusing.
  ko: 주입 전에 수액 온도를 확인할게요.
  chunks: I'll check / the fluid temperature / before infusing / .
  goal: 1 · tag: 온도 확인 · icon: magnify
  why: I'll check는 내가 직접 보겠다는 말이에요. 확인할 대상을 fluid temperature로 정확히 짚어요.
  distractorsKo: ['수액 온도를 확인하면 주입할게요.', '주입 전에 수액 온도계 전원을 켤게요.']
  blank: temperature ← ['capacity', 'price', 'pattern', 'temperature']
  decoy: for the chart
    decoy@0: for the chart the fluid temperature before infusing.
    decoy@1: I'll check for the chart before infusing.
    decoy@2: I'll check the fluid temperature for the chart.

### 2.5 — B와 다른 필드: 없음
지금:
  en: We need the warmer running the whole case.
  ko: 가온기는 수술 내내 켜져 있어야 해요.
  chunks: We need / the warmer running / the whole case / .
  goal: 2 · tag: 가온 유지 · icon: gear
  why: We need는 필요를 팀 전체의 일로 말해요. the whole case는 수술이 끝날 때까지라는 범위예요.
  distractorsKo: ['가온기는 수술 내내 같은 줄에 꽂혀 있어야 해요.', '가온기는 수술대 옆에 놓아 두었어요.']
  blank: running ← ['running', 'empty', 'closed', 'loaded']
  decoy: at the head
    decoy@0: at the head the warmer running the whole case.
    decoy@1: We need at the head the whole case.
    decoy@2: We need the warmer running at the head.

### 뉘앙스 2·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-fluid
    - w-warm
    - w-infuse
    cue: '간호사 → 순회간호사: 동료가 수액 백을 바로 걸려는 참이고 바쁘다. 흐름을 끊지 않으면서 가온기를 거치게 해 달라고 가볍게 청한다.'
    scale:
    - Can we warm this bag before it goes in?
    - This bag has to go through the warmer first.
    - Hold this bag until it's through the warmer.
    answerAt: 0
    why: 동료가 이미 일하는 중이면 '할 수 있을까요?' 같은 가벼운 청이 협조를 받기 쉬워요. 이 백은 꼭 먼저 거쳐야 한다고 못박으면 바쁜 동료에게 지시처럼 들리고, 처음부터 '멈춰요'라고 하면 불필요하게 다급해 보여요. 가온기 사용은 제조사 사용 설명과 기관 정책을 따라요.
    example: Can we warm this bag before it goes in?
    exKo: 이 백을 데운 다음에 넣을 수 있을까요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-fluid
    - w-warm
    - w-infuse
    cue: '간호사 → 순회간호사: 수액 백이 이미 걸려 있고 동료가 바쁘다. 흐름을 끊지 않으면서 가온기를 거치게 해 달라고 가볍게 청한다.'
    scale:
    - Can we warm this bag before it goes in?
    - Let's warm every bag before it goes in.
    - Hold this bag until it's through the warmer.
    answerAt: 0
    why: 동료가 이미 일하는 중이면 '할 수 있을까요?' 같은 가벼운 청이 협조를 받기 쉬워요. 처음부터 '멈춰요'라고 하면 불필요하게 다급해 보여요. 가온기 사용은 제조사 사용 설명과 기관 정책을 따라요.
    example: Can we warm this bag before it goes in?
    exKo: 이 백을 데운 다음에 넣을 수 있을까요?

### 뉘앙스 2·1 context — B와 같음
지금:
    kind: context
    words:
    - w-fluid
    - w-warm
    - w-infuse
    word: IV fluids
    ko: 정맥 수액
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: Your IV fluids are warmed to prevent core cooling during infusion.
      ok: false
      fix: The fluid going into your arm is warmed so it won't chill you.
    - who: 간호사 → 순회간호사
      icon: me
      en: Let's run the IV fluids through the warmer first.
      ok: true
    - who: 마취 기록
      icon: board
      en: IV fluids warmed prior to infusion.
      ok: true
    why: 의료진끼리는 목적을 한 줄로 정확히 말해요. 환자에게 같은 말을 풀이 없이 하면 낯설고 어렵게만 들려요. 환자에게는 몸에 무슨 일이 일어나는지를 쉬운 말로 전해요.

### 뉘앙스 2·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-fluid
    - w-warm
    - w-infuse
    - w-setup
    who: 간호사 → 순회간호사 · 수액 가온
    icon: me
    before:
    - ''
    - The fluids are fine at room temperature, so just hang them.
    - ''
    options:
    - The fluids are fine at room temperature, so just hang them.
    - I'll set the fluid warmer to whatever setting I like.
    - Let's run these through the fluid warmer before they go in.
    answer: Let's run these through the fluid warmer before they go in.
    notes:
      The fluids are fine at room temperature, so just hang them.: 차가운 수액이 그대로 들어가면 체온이 떨어질 수 있는데 그 점을 건너뛴다.
      I'll set the fluid warmer to whatever setting I like.: 설정은 제조사 사용 설명과 기관 정책을 따라야지 마음대로 정하지 않는다.
      Let's run these through the fluid warmer before they go in.: 가온기를 거쳐 들어가게 해서 차가운 수액이 체온을 끌어내리는 것을 막는다.
    why: 수액을 가온하는 것은 간호사가 제조사 사용 설명과 기관 정책대로 하는 일이에요. 방 온도 그대로 걸지도, 임의 설정으로 쓰지도 않아요.
    ko: 이 수액들은 가온기를 거쳐서 넣어요

### order 2 — B와 같음
지금:
  ko 수액 가온 4문장 순서 · why 위험을 말하고, 가온기를 준비하고, 모든 백이 그것을 거치게 한 뒤, 그 백들이 따뜻하도록 수술 내내 켜 두는 순서예요.
  - Cold fluids drop the core temperature fast. | 차가운 수액은 심부 체온을 떨어뜨려요 | 위험
  - So I'll set up the fluid warmer now. | 그래서 수액 가온기를 준비할게요 | 준비
  - Let's make sure every bag goes through it first. | 모든 백이 먼저 그것을 거치게 합시다 | 확인
  - For those bags to stay warm, we need it running the whole case. | 그 백들이 따뜻하려면 수술 내내 켜져 있어야 해요 | 유지

## 3. 실내 온도 조정 — seed 바뀜, 전부 실음
- persona: Justin Reed (Circulating RN / Male) · mood neutral · 일정을 챙김 · 진행 상황을 알린다 · role colleague
- tagline: Room's set up — I'm heading out to bring her back now.
- brief: 수술실 온도를 조정해 환자의 열손실을 줄이세요.
- goals: ['수술실 온도를 조정한다', '환경적 열손실을 줄인다']
- keyPhrases: ["Let's raise the room temperature a bit.", "A warmer room reduces the patient's heat loss.", 'We can adjust once the case is underway.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Male · neutral · 환경 관리에 신경 씀 · 팀에 제안한다
  - 옛 tagline: Can we bump the room temperature up a couple degrees before we bring the patient in?

### 3.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's raise the room temperature a bit.
  ko: 실내 온도를 조금 올립시다.
  chunks: Let's raise / the room temperature / a bit / .
  goal: 1 · tag: 실온 올리기 · icon: gear
  why: Let's raise는 함께 올리자는 제안이에요. a bit이 크게 바꾸지 않고 조금만이라는 정도를 말해요.
  distractorsKo: ['실내 온도 조절기를 찾읍시다.', '실내 문을 조금 닫읍시다.']
  blank: raise ← ['check', 'plan', 'raise', 'map']
  decoy: by the door
    decoy@0: by the door the room temperature a bit.
    decoy@1: Let's raise by the door a bit.
    decoy@2: Let's raise the room temperature by the door.

### 3.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: A warmer room reduces the patient's heat loss.
  ko: 더 따뜻한 방은 환자의 열손실을 줄여줘요.
  chunks: A warmer room / reduces / the patient's heat loss / .
  goal: 2 · tag: 열손실 설명 · icon: fire
  why: A warmer room을 주어로 세워 환경이 원인이라는 점을 말해요. reduces로 효과의 방향을 짧게 알려요.
  distractorsKo: ['더 따뜻한 방은 환자의 불안을 줄여줘요.', '더 따뜻한 방은 스태프에게 덥게 느껴져요.']
  blank: heat ← ['hearing', 'heat', 'sleep', 'speech']
  decoy: the staff's heat loss
    decoy@0: the staff's heat loss reduces the patient's heat loss.
    decoy@1: A warmer room the staff's heat loss the patient's heat loss.
    decoy@2: A warmer room reduces the staff's heat loss.
검토 B가 본 옛 값:
  en: A warmer room reduces the patient's heat loss.
  ko: 더 따뜻한 방은 환자의 열손실을 줄여줘요.
  chunks: A warmer room / reduces the patient's / heat loss / .
  goal: 2 · tag: 열손실 설명 · icon: fire
  why: A warmer room을 주어로 세워 환경이 원인이라는 점을 말해요. reduces로 효과의 방향을 짧게 알려요.
  distractorsKo: ['더 따뜻한 방은 환자의 불안을 줄여줘요.', '더 따뜻한 방은 스태프에게 덥게 느껴져요.']
  blank: heat ← ['hearing', 'heat', 'sleep', 'speech']
  decoy: for the staff

### 3.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: We can adjust once the case is underway.
  ko: 수술이 진행되면 조정할 수 있어요.
  chunks: We can adjust / once the case / is underway / .
  goal: 1 · tag: 조정 가능 · icon: gear
  why: We can adjust는 정해 두지 않고 열어 두는 말이에요. once 절이 조정할 수 있는 때를 알려요.
  distractorsKo: ['수술이 진행되면 다시 잴 수 있어요.', '수술이 진행되는 동안 문이 자주 열려요.']
  blank: adjust ← ['measure', 'adjust', 'decide', 'settle']
  decoy: step by step
    decoy@0: step by step once the case is underway.
    decoy@1: We can adjust step by step is underway.
    decoy@2: We can adjust once the case step by step.

### 3.3 — B와 다른 필드: 없음
지금:
  en: Let's check the temperature before she comes in.
  ko: 환자가 들어오기 전에 온도를 확인합시다.
  chunks: Let's check / the temperature / before she comes in / .
  goal: 1 · tag: 사전 확인 · icon: check
  why: Let's check는 함께 확인하자는 제안이에요. before she comes in은 환자가 오기 전이 확인할 때라는 뜻이에요.
  distractorsKo: ['환자가 들어오기 전에 모든 방의 온도를 확인합시다.', '환자가 들어오는 문은 복도 쪽이에요.']
  blank: check ← ['print', 'mute', 'log', 'check']
  decoy: on the chart
    decoy@0: on the chart the temperature before she comes in.
    decoy@1: Let's check on the chart before she comes in.
    decoy@2: Let's check the temperature on the chart.

### 3.4 — B와 다른 필드: 없음
지금:
  en: I'll set the thermostat a couple degrees higher.
  ko: 온도조절기를 몇 도 더 높게 설정할게요.
  chunks: I'll set / the thermostat / a couple degrees higher / .
  goal: 1 · tag: 조절기 설정 · icon: gear
  why: I'll set은 내가 직접 맞추겠다는 말이에요. a couple degrees는 정확한 수치를 말하지 않는 구어 표현이에요.
  distractorsKo: ['온도조절기 설정 설명서를 찾을게요.', '온도조절기 설정은 몇 도씩 바뀌어요.']
  blank: thermostat ← ['ventilator', 'switch', 'thermostat', 'lamp']
  decoy: behind the door
    decoy@0: behind the door the thermostat a couple degrees higher.
    decoy@1: I'll set behind the door a couple degrees higher.
    decoy@2: I'll set the thermostat behind the door.

### 3.5 — B와 다른 필드: ko, distractorsKo
지금:
  en: A colder room puts her at higher risk.
  ko: 방이 추울수록 위험이 더 커져요.
  chunks: A colder room / puts her / at higher risk / .
  goal: 2 · tag: 위험 설명 · icon: faceWorried
  why: A colder room을 주어로 세워 환경이 위험을 키운다고 말해요. puts her at는 위험한 상태에 놓인다는 관용 틀이에요.
  distractorsKo: ['방이 추울수록 더 떨게 돼요.', '방이 추울수록 수액 백도 더 식어요.']
  blank: colder ← ['colder', 'brighter', 'louder', 'darker']
  decoy: by far
    decoy@0: by far puts her at higher risk.
    decoy@1: A colder room by far at higher risk.
    decoy@2: A colder room puts her by far.
검토 B가 본 옛 값:
  en: A colder room puts her at higher risk.
  ko: 더 추운 방은 그녀를 더 큰 위험에 놓아요.
  chunks: A colder room / puts her / at higher risk / .
  goal: 2 · tag: 위험 설명 · icon: faceWorried
  why: A colder room을 주어로 세워 환경이 위험을 키운다고 말해요. puts her at는 위험한 상태에 놓인다는 관용 틀이에요.
  distractorsKo: ['더 추운 방은 그녀를 더 떨게 만들어요.', '더 추운 방은 수액 백까지 식혀요.']
  blank: colder ← ['colder', 'brighter', 'louder', 'darker']
  decoy: by far

### 뉘앙스 3·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-raise
    - w-temperature
    - w-bit
    cue: '간호사 → 순회간호사: 환자가 들어오기 전, 실내 온도를 조금 올리자고 동료에게 가볍게 청한다.'
    scale:
    - Could we raise the room temperature a bit?
    - Let's crank the heat way up for her.
    - Turn the thermostat all the way up and leave it.
    answerAt: 0
    why: 환자가 들어오기 전에 조금 올리자고 가볍게 청하면 동료가 바로 도와요. 확 올리자거나 끝까지 올리고 두자는 말은 너무 더워질 수 있고 확인을 빼먹어요. 실내 온도 조절은 기관 정책에 맞춰 해요.
    example: Could we raise the room temperature a bit?
    exKo: 실내 온도를 조금 올릴 수 있을까요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-raise
    - w-temperature
    - w-bit
    cue: '간호사 → 순회간호사: 환자가 곧 들어온다. 서둘러야 해서 입실 전에 실내 온도를 올려 달라고 분명히 말한다.'
    scale:
    - Is it okay to nudge the temperature up?
    - Could we raise the room temperature a bit?
    - Raise the room temperature before she's wheeled in.
    answerAt: 2
    why: 입실이 코앞이면 올릴지 묻는 말은 때를 놓쳐요. 올려야 할 시점을 분명히 말해야 입실 전에 끝나요. 실내 온도 조절은 기관 정책에 맞춰 해요.
    example: Raise the room temperature before she's wheeled in.
    exKo: 그녀가 들어오기 전에 실내 온도를 올려 주세요.

### 뉘앙스 3·1 context — B와 같음
지금:
    kind: context
    words:
    - w-temperature
    - w-raise
    word: room temperature
    ko: 실내 온도
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: The room temperature is raised to minimize convective heat loss from your exposed skin.
      ok: false
      fix: We're warming the room a little so you don't get chilled.
    - who: 간호사 → 순회간호사
      icon: me
      en: Can we raise the room temperature before she comes in?
      ok: true
    - who: 수술 기록
      icon: board
      en: Room temperature raised before patient entry.
      ok: true
    why: 동료에게는 이유까지 한 줄로 말해도 알아들어요. 환자에게 같은 말을 풀이 없이 하면 무슨 뜻인지 남지 않아요. 환자에게는 왜 방이 따뜻한지를 쉬운 말로 알려요.

### 뉘앙스 3·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-raise
    - w-temperature
    - w-bit
    who: 간호사 → 순회간호사 · 실내 온도
    icon: me
    before:
    - ''
    - The room feels fine to us, so I'll leave it as is.
    - ''
    options:
    - I'll turn the thermostat way up and walk away.
    - Let's raise the room temperature a bit before she comes in.
    - The room feels fine to us, so I'll leave it as is.
    answer: Let's raise the room temperature a bit before she comes in.
    notes:
      I'll turn the thermostat way up and walk away.: 온도를 확인하지 않고 올리기만 하면 너무 올라갈 수 있다.
      Let's raise the room temperature a bit before she comes in.: 직원이 괜찮아도 노출된 환자는 열을 잃으니 입실 전에 올린다.
      The room feels fine to us, so I'll leave it as is.: 직원의 느낌을 기준으로 삼아서 노출될 환자의 열손실을 놓친다.
    why: 수술복을 입은 직원이 느끼는 온도와 노출될 환자가 잃는 열은 달라요. 올린 뒤에는 확인도 하고, 정책에 맞춰 조절해요.
    ko: 환자가 들어오기 전에 실내 온도를 조금 올려요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-raise
    - w-temperature
    - w-bit
    who: 간호사 → 순회간호사 · 실내 온도
    icon: me
    before:
    - ''
    - The room feels fine to us, so I'll leave it as is.
    - ''
    options:
    - I'll turn the thermostat way up and walk away.
    - Let's warm the room before she comes in, even if we feel fine.
    - The room feels fine to us, so I'll leave it as is.
    answer: Let's warm the room before she comes in, even if we feel fine.
    notes:
      I'll turn the thermostat way up and walk away.: 온도를 확인하지 않고 올리기만 하면 너무 올라갈 수 있다.
      Let's warm the room before she comes in, even if we feel fine.: 직원이 괜찮아도 노출된 환자는 열을 잃으니 입실 전에 올린다.
      The room feels fine to us, so I'll leave it as is.: 직원의 느낌을 기준으로 삼아서 노출될 환자의 열손실을 놓친다.
    why: 수술복을 입은 직원이 느끼는 온도와 노출될 환자가 잃는 열은 달라요. 올린 뒤에는 확인도 하고, 정책에 맞춰 조절해요.
    ko: 우리가 괜찮아도 환자가 오기 전에 방을 데워요

### order 3 — B와 같음
지금:
  ko 실내 온도 4문장 순서 · why 위험을 말하고, 올리자고 제안하고, 조절기를 맞추고, 수술 중에 조정하는 순서예요.
  - A colder room puts her at higher risk. | 더 추운 방은 위험이 더 커요 | 위험
  - So let's raise the room temperature a bit. | 그러니 실내 온도를 조금 올립시다 | 제안
  - To do that, I'll set the thermostat a couple degrees higher. | 그러려고 온도조절기를 몇 도 높일게요 | 설정
  - Once she's in, we can adjust it as the case goes on. | 환자가 들어오면 수술 중에 조정할 수 있어요 | 조정

## 4. 노출 최소화 — seed 바뀜, 전부 실음
- persona: Amanda Hughes (Scrub Tech / Female) · mood neutral · 세심하고 배려심 있음 · 준비 상황을 묻는다 · role colleague
- tagline: My table's almost ready — are we close to prepping her?
- brief: 환자의 노출을 최소화해 체온 손실을 줄이세요.
- goals: ['환자 노출을 최소화한다', '체온 손실을 줄인다']
- keyPhrases: ["Let's keep everything but the site covered.", 'Minimizing exposure conserves body heat.', "I'll add warm blankets where I can."]
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: Scrub Tech / Female · neutral · 세심하고 배려심 있음 · 부드럽게 상기시킨다
  - 옛 tagline: Let's keep her covered as much as we can and only expose the surgical site.

### 4.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's keep everything but the site covered.
  ko: 부위만 빼고 나머지는 덮어 둡시다.
  chunks: Let's keep / everything but the site / covered / .
  goal: 1 · tag: 노출 최소 · icon: shield
  why: Let's keep…covered는 상태를 유지하자는 틀이에요. everything but the site로 예외를 한 군데로 좁혀요.
  distractorsKo: ['담요와 수술포를 챙깁시다.', '덮은 곳의 주름을 먼저 맞춥시다.']
  blank: covered ← ['marked', 'cleaned', 'covered', 'counted']
  decoy: labeled
    decoy@0: labeled everything but the site covered.
    decoy@1: Let's keep labeled covered.
    decoy@2: Let's keep everything but the site labeled.

### 4.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Minimizing exposure conserves body heat.
  ko: 노출을 최소화하면 체온이 보존돼요.
  chunks: Minimizing exposure / conserves / body heat / .
  goal: 1 · tag: 열 보존 · icon: shield
  why: 동명사 주어로 원칙을 말해요. conserves는 아껴 둔다는 뜻이라 열을 지키는 효과가 분명해져요.
  distractorsKo: ['노출을 최소화하면 존엄성이 지켜져요.', '노출을 줄이는 도구는 덮개예요.']
  blank: exposure ← ['exposure', 'noise', 'speech', 'light']
  decoy: for the team
    decoy@0: for the team conserves body heat.
    decoy@1: Minimizing exposure for the team body heat.
    decoy@2: Minimizing exposure conserves for the team.

### 4.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll add warm blankets where I can.
  ko: 가능한 곳에는 따뜻한 담요를 더할게요.
  chunks: I'll add / warm blankets / where I can / .
  goal: 2 · tag: 담요 더하기 · icon: bandage
  why: I'll add는 내가 더하겠다는 말이에요. where I can이 할 수 있는 범위까지라는 한계를 솔직히 말해요.
  distractorsKo: ['따뜻한 담요를 몇 장 꺼내 올게요.', '가능한 곳에는 담요 끝을 접어 둘게요.']
  blank: blankets ← ['gloves', 'blankets', 'trays', 'signs']
  decoy: to the chart
    decoy@0: to the chart warm blankets where I can.
    decoy@1: I'll add to the chart where I can.
    decoy@2: I'll add warm blankets to the chart.

### 4.3 — B와 다른 필드: distractorsKo
지금:
  en: We only need the surgical site exposed.
  ko: 수술 부위만 노출하면 돼요.
  chunks: We only need / the surgical site / exposed / .
  goal: 1 · tag: 최소 노출 · icon: shield
  why: only는 범위를 좁혀요. 노출할 곳이 수술 부위 하나뿐이라는 기준이에요.
  distractorsKo: ['수술 부위만 표시하면 돼요.', '수술 부위만 다시 볼게요.']
  blank: exposed ← ['marked', 'tagged', 'photographed', 'exposed']
  decoy: at once
    decoy@0: at once the surgical site exposed.
    decoy@1: We only need at once exposed.
    decoy@2: We only need the surgical site at once.
검토 B가 본 옛 값:
  en: We only need the surgical site exposed.
  ko: 수술 부위만 노출하면 돼요.
  chunks: We only need / the surgical site / exposed / .
  goal: 1 · tag: 최소 노출 · icon: shield
  why: only는 범위를 좁혀요. 노출할 곳이 수술 부위 하나뿐이라는 기준이에요.
  distractorsKo: ['수술 부위만 소독하면 돼요.', '수술 부위만 다시 볼게요.']
  blank: exposed ← ['marked', 'tagged', 'photographed', 'exposed']
  decoy: at once

### 4.4 — B와 다른 필드: 없음
지금:
  en: Let's cover her head and feet first.
  ko: 먼저 머리와 발을 덮읍시다.
  chunks: Let's cover / her head and feet / first / .
  goal: 1 · tag: 우선 덮기 · icon: bandage
  why: Let's cover는 함께 덮자는 제안이에요. first가 머리와 발부터 시작한다는 순서를 알려요.
  distractorsKo: ['먼저 팔과 다리를 덮읍시다.', '먼저 머리와 발을 살핍시다.']
  blank: feet ← ['hips', 'knees', 'elbows', 'feet']
  decoy: one by one
    decoy@0: one by one her head and feet first.
    decoy@1: Let's cover one by one first.
    decoy@2: Let's cover her head and feet one by one.

### 4.5 — B와 다른 필드: 없음
지금:
  en: I'll check how much skin is still uncovered.
  ko: 아직 덮이지 않은 피부가 얼마나 되는지 확인할게요.
  chunks: I'll check / how much skin / is still uncovered / .
  goal: 2 · tag: 노출 확인 · icon: magnify
  why: I'll check는 내가 직접 보겠다는 말이에요. how much…still는 아직 남은 양을 따져 보는 틀이에요.
  distractorsKo: ['아직 덮이지 않은 피부를 덮을 수건을 가져올게요.', '아직 덮이지 않은 피부는 주로 팔 쪽이에요.']
  blank: uncovered ← ['bruised', 'shaved', 'uncovered', 'tanned']
  decoy: on her back
    decoy@0: on her back how much skin is still uncovered.
    decoy@1: I'll check on her back is still uncovered.
    decoy@2: I'll check how much skin on her back.

### 뉘앙스 4·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-cover
    - w-site
    - w-minimize
    - w-exposure
    cue: '간호사 → 스크럽테크: 멸균 준비가 한창이다. 덮을 범위를 짚으면서도 수술 부위는 건드리지 않는다.'
    scale:
    - Can we cover her a little more?
    - Let's cover everything except the surgical site.
    - Nothing stays uncovered but the site itself.
    answerAt: 1
    why: 덮을 범위를 '수술 부위만 빼고'처럼 짚어 주면 같은 곳을 보고 일해요. 막연히 '조금 더'는 어디까지인지 남지 않아요. 수술 부위의 소독과 드레이프는 수술팀 절차를 따라요.
    example: Let's cover everything except the surgical site.
    exKo: 수술 부위만 빼고 모두 덮읍시다.

### 뉘앙스 4·1 context — B와 같음
지금:
    kind: context
    words:
    - w-cover
    - w-site
    word: covered
    ko: 덮여 있는
    scenes:
    - who: 간호사 → 스크럽테크
      icon: me
      en: Let's keep her covered except for the site.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Your torso will remain covered except the prep site to limit evaporative and convective loss.
      ok: false
      fix: We'll keep you covered with warm blankets except where the surgeon works.
    - who: 수술 기록
      icon: board
      en: Patient covered except surgical site; warm blankets added.
      ok: true
    why: 동료와는 장비와 부위를 짧게 말해도 돼요. 환자에게 같은 말을 풀이 없이 하면 어렵고 부담스럽게 들려요. 환자에게는 무엇으로 덮는지를 쉬운 말로 전해요.

### 뉘앙스 4·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-cover
    - w-site
    - w-exposure
    who: 간호사 → 스크럽테크 · 노출 줄이기
    icon: me
    before:
    - ''
    - She'll be fine uncovered until the surgeon is ready.
    - ''
    options:
    - She'll be fine uncovered until the surgeon is ready.
    - I'll drape the surgical site myself to keep her warm.
    - Let's keep her covered until the surgeon actually needs the site.
    answer: Let's keep her covered until the surgeon actually needs the site.
    notes:
      She'll be fine uncovered until the surgeon is ready.: 집도 시작 전 대기 시간에 열이 빠지는 것을 놓친다.
      I'll drape the surgical site myself to keep her warm.: 수술 부위의 드레이프는 수술팀의 멸균 절차를 따르는 일이다.
      Let's keep her covered until the surgeon actually needs the site.: 필요할 때까지 덮어 두어 노출 시간을 줄인다.
    why: 노출된 시간이 길수록 열이 많이 빠져요. 필요할 때까지 덮어 두되, 수술 부위의 멸균 처리는 수술팀 절차대로 해요.
    ko: 집도의가 부위를 필요로 할 때까지 덮어 둬요

### order 4 — B와 같음
지금:
  ko 노출 줄이기 4문장 순서 · why 노출 기준을 먼저 말하고, 그 기준으로 남은 노출을 보고, 나머지를 담요로 덮은 뒤 그 피부를 다시 확인하는 순서예요.
  - We only need the surgical site exposed. | 수술 부위만 노출하면 돼요 | 기준
  - Keeping that in mind, I'll check how much skin is still uncovered. | 그걸 기준으로 덮이지 않은 피부가 얼마인지 볼게요 | 확인
  - After that check, I'll add warm blankets over the rest of her. | 그 확인이 끝나면 나머지는 따뜻한 담요로 덮을게요 | 담요
  - Once the blankets are on, I'll look at that skin again. | 담요를 덮고 나면 그 피부를 다시 볼게요 | 재확인

## 5. 입실 기저 체온 확인 — seed 바뀜, 전부 실음
- persona: Carol Hudson (65y / Female) · mood worried · 추위를 많이 타고 예민함 · 떨며 불편을 호소한다 · role patient
- tagline: I've been freezing in this waiting room — is my temperature okay?
- brief: 입실 시 기저 체온을 확인하고 환자와 소통하세요.
- goals: ['입실 시 기저 체온을 확인한다', '환자를 따뜻하게 유지하며 안심시킨다']
- keyPhrases: ['Let me check your temperature before we go in.', "I'll get you a warm blanket right away.", "We'll work to keep you warm and comfortable during surgery."]
- 바뀐 seed 필드: keyPhrases
  - 옛 persona: 65y / Female · worried · 추위를 많이 타고 예민함 · 떨며 불편을 호소한다
  - 옛 keyPhrases: ['Let me check your temperature before we go in.', "I'll get you a warm blanket right away.", "We'll keep you warm and comfortable during surgery."]

### 5.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Let me check your temperature before we go in.
  ko: 들어가기 전에 체온을 확인할게요.
  chunks: Let me check / your temperature / before / we go in / .
  goal: 1 · tag: 체온 확인 · icon: stetho
  why: Let me check은 내가 직접 하겠다고 허락을 구하듯 알리는 틀이에요. before we go in으로 수술실에 들어가기 전이라는 때를 말해요.
  distractorsKo: ['체온계를 금방 가져올게요.', '들어가기 전에 체온계를 닦아 둘게요.']
  blank: temperature ← ['temperature', 'weight', 'height', 'bracelet']
  decoy: we start your IV
    decoy@0: we start your IV your temperature before we go in.
    decoy@1: Let me check we start your IV before we go in.
    decoy@2: Let me check your temperature we start your IV we go in.
    decoy@3: Let me check your temperature before we start your IV.
검토 B가 본 옛 값:
  en: Let me check your temperature before we go in.
  ko: 들어가기 전에 체온을 확인할게요.
  chunks: Let me check / your temperature / before we / go in / .
  goal: 1 · tag: 체온 확인 · icon: stetho
  why: Let me check은 내가 직접 하겠다고 허락을 구하듯 알리는 틀이에요. before we go in으로 수술실에 들어가기 전이라는 때를 말해요.
  distractorsKo: ['체온계를 금방 가져올게요.', '들어가기 전에 체온계를 닦아 둘게요.']
  blank: temperature ← ['temperature', 'weight', 'height', 'bracelet']
  decoy: with me

### 5.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll get you a warm blanket right away.
  ko: 따뜻한 담요를 곧바로 가져다드릴게요.
  chunks: I'll get you / a warm blanket / right away / .
  goal: 2 · tag: 담요 제공 · icon: bandage
  why: I'll get you는 환자에게 바로 가져다주겠다는 말이에요. right away가 지체 없음을 알려 불편을 덜어 줘요.
  distractorsKo: ['따뜻한 양말을 곧바로 가져다드릴게요.', '따뜻한 담요는 대기실에서 많이 써요.']
  blank: blanket ← ['pillow', 'blanket', 'sock', 'ticket']
  decoy: from the cart
    decoy@0: from the cart a warm blanket right away.
    decoy@1: I'll get you from the cart right away.
    decoy@2: I'll get you a warm blanket from the cart.

### 5.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo
지금:
  en: We'll work to keep you warm and comfortable during surgery.
  ko: 수술 동안 따뜻하고 편안하시도록 힘쓸게요.
  chunks: We'll work to / keep you / warm and comfortable / during surgery / .
  goal: 2 · tag: 힘쓰겠다는 말 · icon: shield
  why: We'll work to는 결과를 장담하지 않고, 팀이 그렇게 되도록 애쓰겠다는 말이에요. warm and comfortable로 환자가 가장 바라는 두 가지를 짚어요.
  distractorsKo: ['수술 동안 보호자분도 편안하시도록 힘쓸게요.', '수술실은 대기실보다 조금 서늘해요.']
  blank: comfortable ← ['comfortable', 'confident', 'quiet', 'busy']
  decoy: in the unit
    decoy@0: in the unit keep you warm and comfortable during surgery.
    decoy@1: We'll work to in the unit warm and comfortable during surgery.
    decoy@2: We'll work to keep you in the unit during surgery.
    decoy@3: We'll work to keep you warm and comfortable in the unit.
검토 B가 본 옛 값:
  en: We'll keep you warm and comfortable during surgery.
  ko: 수술 내내 따뜻하고 편안하게 해드릴게요.
  chunks: We'll keep you / warm and comfortable / during surgery / .
  goal: 2 · tag: 안심 말 · icon: shield
  why: We'll은 팀이 함께 한다는 말이에요. warm and comfortable로 환자가 가장 바라는 두 가지를 짚어요.
  distractorsKo: ['수술 전에 따뜻하고 편안하게 해드릴게요.', '수술 내내 저희가 곁에서 지켜볼게요.']
  blank: comfortable ← ['comfortable', 'confident', 'quiet', 'busy']
  decoy: in the unit

### 5.3 — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo
지금:
  en: Your temperature reads normal, but let's still get you warm.
  ko: 재 보니 체온은 정상이지만, 그래도 따뜻하게 해 드릴게요.
  chunks: Your temperature / reads normal, / but let's still / get you warm / .
  goal: 1 · tag: 잰 값 안내 · icon: check
  why: reads normal은 재 본 값이 정상이라고 알려 주는 말이에요. 잰 뒤에 하는 말이고, but let's still이 춥다는 느낌을 받아들여 그래도 데우겠다는 뜻을 이어 줘요.
  distractorsKo: ['재 보니 체온은 조금 낮지만, 그래도 따뜻하게 해 드릴게요.', '재 보니 체온은 정상이지만, 그래도 다시 한 번 재 볼게요.']
  blank: normal ← ['low', 'normal', 'high', 'cold']
  decoy: Your blanket
    decoy@0: Your blanket reads normal, but let's still get you warm.
    decoy@1: Your temperature Your blanket but let's still get you warm.
    decoy@2: Your temperature reads normal, Your blanket get you warm.
    decoy@3: Your temperature reads normal, but let's still Your blanket.
검토 B가 본 옛 값:
  en: Your temperature looks normal right now.
  ko: 지금 체온은 정상으로 보여요.
  chunks: Your temperature / looks normal / right now / .
  goal: 1 · tag: 상태 알림 · icon: check
  why: Your temperature looks…는 눈에 보이는 결과를 알려 주는 틀이에요. right now가 지금 값이라는 점을 짚어요.
  distractorsKo: ['지금 체온은 조금 낮아 보여요.', '지금 체온은 재는 중이에요.']
  blank: normal ← ['low', 'normal', 'high', 'cold']
  decoy: Your blanket

### 5.4 — B와 다른 필드: 없음
지금:
  en: I'll come check on you again soon.
  ko: 곧 다시 와서 확인할게요.
  chunks: I'll come / check on you / again soon / .
  goal: 2 · tag: 재방문 · icon: check
  why: I'll come는 내가 다시 오겠다는 말이에요. again soon으로 한 번으로 끝나지 않음을 환자에게 알려요.
  distractorsKo: ['곧 다시 와서 도울게요.', '곧 다시 와서 담요를 확인할게요.']
  blank: soon ← ['often', 'rarely', 'soon', 'politely']
  decoy: with the doctor
    decoy@0: with the doctor check on you again soon.
    decoy@1: I'll come with the doctor again soon.
    decoy@2: I'll come check on you with the doctor.

### 5.5 — B와 다른 필드: 없음
지금:
  en: I'll stay close and keep you comfortable.
  ko: 가까이 있으면서 편안하게 해드릴게요.
  chunks: I'll stay close / and keep you / comfortable / .
  goal: 2 · tag: 곁에 있기 · icon: handshake2
  why: stay close는 곁에 머문다는 말이에요. keep you comfortable로 환자가 홀로 있지 않다는 안정감을 줘요.
  distractorsKo: ['가까이 있으면서 이야기할게요.', '가까이 있으면서 베개를 정리해드릴게요.']
  blank: close ← ['quiet', 'still', 'calm', 'close']
  decoy: and keep notes
    decoy@0: and keep notes and keep you comfortable.
    decoy@1: I'll stay close and keep notes comfortable.
    decoy@2: I'll stay close and keep you and keep notes.

### 뉘앙스 5·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-check
    - w-temperature
    - w-warm
    - w-blanket
    cue: '환자: "I''ve been freezing in this waiting room — is my temperature okay?" 간호사가 재 보기 전이라 결과를 단정하지 않고, 해 줄 일을 쉬운 말로 알려 준다.'
    scale:
    - Let me check your temperature, then warm you up.
    - Your temperature is fine, so you'll stay warm all day.
    - I promise you won't feel cold again today.
    answerAt: 0
    why: 재기 전에는 괜찮다고 말하지 말고, 지금 무엇을 할지를 쉬운 말로 알려요. 하루 종일 따뜻할 거라거나 다시는 춥지 않을 거라는 말은 간호사가 지킬 수 없는 약속이에요.
    example: Let me check your temperature, then warm you up.
    exKo: 체온을 재 보고 따뜻하게 해 드릴게요.

### 뉘앙스 5·1 context — B와 같음
지금:
    kind: context
    words:
    - w-temperature
    - w-check
    word: temperature
    ko: 체온
    scenes:
    - who: 간호사 → 수술 전 환자
      icon: me
      en: Let me check your temperature before we go in.
      ok: true
    - who: 수술 전 기록
      icon: board
      en: Temperature checked on arrival to pre-op; warm blanket given.
      ok: true
    - who: 간호사 → 수술 전 환자
      icon: me
      en: Your core temperature is below the normothermic range, so active warming is indicated.
      ok: false
      fix: You're a little chilly, so we'll warm you up before surgery.
    why: 환자에게 '정상체온 범위', '능동 가온'처럼 풀지 않은 임상어를 쓰면 춥다는 걱정에 답이 되지 않아요. 환자에게는 지금 몸이 어떻고 무엇을 해 주는지를 쉬운 말로 알려요.

### 뉘앙스 5·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-warm
    - w-blanket
    - w-stay
    - w-close
    who: 간호사 → 수술 전 환자 · 추위 호소
    icon: me
    before:
    - ''
    - Honey, don't worry, you'll be warm as toast.
    - ''
    options:
    - I'll bring you a warm blanket and stay close.
    - Your temperature is normal, so you shouldn't feel cold.
    - Honey, don't worry, you'll be warm as toast.
    answer: I'll bring you a warm blanket and stay close.
    notes:
      I'll bring you a warm blanket and stay close.: 쉬운 말로 해 줄 일을 알리고 곁에 있겠다고 해서 존중하며 안심시킨다.
      Your temperature is normal, so you shouldn't feel cold.: 아직 재지 않았는데 정상이라 말하고, 환자가 춥다는 느낌을 부정한다.
      Honey, don't worry, you'll be warm as toast.: 성인 환자를 아이처럼 부르고 보장할 수 없는 결과를 약속한다.
    why: 환자가 춥다고 하면 느낌을 받아들이고 해 줄 일을 알려요. 노인이나 성인을 아이처럼 부르거나, 재기 전에 정상이라고 말하거나, 결과를 보장하지 않아요.
    ko: 따뜻한 담요를 가져다드리고 곁에 있을게요

### order 5 — B와 다름
지금:
  ko 입실 전 환자 4문장 순서 · why 체온을 먼저 재고, 담요를 가져오고, 수술 중 계획을 설명한 뒤 다시 오겠다고 알리는 순서예요.
  - Let me check your temperature first. | 먼저 체온을 확인할게요 | 체온
  - Whatever it says, I'll get you a warm blanket right away. | 수치와 상관없이 따뜻한 담요를 곧 가져다드릴게요 | 담요
  - With that on, we'll work to keep you warm and comfortable during surgery. | 그걸 덮고, 수술 동안 따뜻하게 해 드리려고 힘쓸게요 | 설명
  - I'll come check on you again soon. | 곧 다시 와서 확인할게요 | 재확인
검토 B가 본 옛 order:
  ko 입실 전 환자 4문장 순서 · why 체온을 먼저 재고, 담요를 가져오고, 수술 중 계획을 설명한 뒤 다시 오겠다고 알리는 순서예요.
  - Let me check your temperature first. | 먼저 체온을 확인할게요 | 체온
  - Whatever it says, I'll get you a warm blanket right away. | 수치와 상관없이 따뜻한 담요를 곧 가져다드릴게요 | 담요
  - With that on, we'll keep you warm and comfortable during surgery. | 그걸 덮으면 수술 내내 따뜻하게 해드릴게요 | 설명
  - I'll come check on you again soon. | 곧 다시 와서 확인할게요 | 재확인

## 6. 장시간 수술 저체온 위험 — seed 바뀜, 전부 실음
- persona: Nicole Barrett (Circulating RN / Female) · mood neutral · 소식을 빨리 전함 · 일정을 알린다 · role colleague
- tagline: Heads up — the surgeon says this one could go most of the day.
- brief: 장시간 수술에서 저체온 위험을 선제적으로 관리하세요.
- goals: ['장시간 수술의 저체온 위험을 인지한다', '선제적으로 가온을 강화한다']
- keyPhrases: ['Long cases put her at higher risk for hypothermia.', "Let's use every warming measure we have.", "I'll trend her temperature every fifteen minutes."]
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Female · neutral · 계획적이고 선제적 · 전략을 짚어 말한다
  - 옛 tagline: This case is going to run long — let's stay ahead of hypothermia from the start.

### 6.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Long cases put her at higher risk for hypothermia.
  ko: 장시간 수술은 저체온 위험을 더 높여요.
  chunks: Long cases / put her / at higher risk / for hypothermia / .
  goal: 1 · tag: 위험 설명 · icon: faceWorried
  why: Long cases를 주어로 세워 위험의 원인을 먼저 말해요. put her at higher risk는 위험이 커지는 상태에 놓인다는 관용 틀이에요.
  distractorsKo: ['장시간 수술은 욕창 위험을 더 높여요.', '장시간 수술은 준비물이 더 많이 들어요.']
  blank: Long ← ['Long', 'Short', 'Quick', 'Small']
  decoy: for the team
    decoy@0: for the team put her at higher risk for hypothermia.
    decoy@1: Long cases for the team at higher risk for hypothermia.
    decoy@2: Long cases put her for the team for hypothermia.
    decoy@3: Long cases put her at higher risk for the team.

### 6.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's use every warming measure we have.
  ko: 우리가 가진 모든 가온 조치를 씁시다.
  chunks: Let's use / every warming measure / we have / .
  goal: 2 · tag: 총동원 · icon: fire
  why: Let's use는 함께 쓰자는 제안이에요. every…we have로 가진 것을 빠짐없이 쓰겠다는 범위를 말해요.
  distractorsKo: ['우리가 가진 모든 가온 기구를 점검합시다.', '가온 조치마다 쓰는 법이 달라요.']
  blank: measure ← ['lesson', 'poster', 'measure', 'bag']
  decoy: Let's label
    decoy@0: Let's label every warming measure we have.
    decoy@1: Let's use Let's label we have.
    decoy@2: Let's use every warming measure Let's label.

### 6.2 (keyPhrase) — B와 다른 필드: ko, tag, why, distractorsKo
지금:
  en: I'll trend her temperature every fifteen minutes.
  ko: 15분마다 체온 추이를 볼게요.
  chunks: I'll trend / her temperature / every fifteen minutes / .
  goal: 2 · tag: 추이 보기 · icon: chartup
  why: trend가 동사로 쓰여 값을 시간 순으로 이어 본다는 뜻이에요. every…minutes로 간격을 말해요. 간격은 기관 정책을 따라요.
  distractorsKo: ['15분마다 체온 차트를 열게요.', '체온 추이는 그래프에 따로 나와요.']
  blank: temperature ← ['mood', 'temperature', 'schedule', 'appetite']
  decoy: from the cart
    decoy@0: from the cart her temperature every fifteen minutes.
    decoy@1: I'll trend from the cart every fifteen minutes.
    decoy@2: I'll trend her temperature from the cart.
검토 B가 본 옛 값:
  en: I'll trend her temperature every fifteen minutes.
  ko: 15분마다 체온 추이를 기록할게요.
  chunks: I'll trend / her temperature / every fifteen minutes / .
  goal: 2 · tag: 추이 기록 · icon: chartup
  why: trend가 동사로 쓰여 값을 시간 순으로 이어 본다는 뜻이에요. every…minutes로 간격을 말해요.
  distractorsKo: ['15분마다 체온 기록표를 열게요.', '체온 추이는 그래프에 따로 나와요.']
  blank: temperature ← ['mood', 'temperature', 'schedule', 'appetite']
  decoy: from the cart

### 6.3 — B와 다른 필드: chunks
지금:
  en: We should start warming her before we even begin.
  ko: 시작하기도 전에 미리 가온을 시작해야 해요.
  chunks: We should start / warming her / before / we even begin / .
  goal: 2 · tag: 사전 가온 · icon: bulb
  why: should는 권하는 정도의 어조예요. before we even begin의 even이 시작보다 한참 앞서라는 느낌을 더해요.
  distractorsKo: ['시작하기도 전에 미리 가온을 시작할 준비를 해야 해요.', '시작하기도 전에 미리 수액을 데워 둬야 해요.']
  blank: warming ← ['draping', 'prepping', 'clipping', 'warming']
  decoy: as a team
    decoy@0: as a team warming her before we even begin.
    decoy@1: We should start as a team before we even begin.
    decoy@2: We should start warming her as a team we even begin.
    decoy@3: We should start warming her before as a team.
검토 B가 본 옛 값:
  en: We should start warming her before we even begin.
  ko: 시작하기도 전에 미리 가온을 시작해야 해요.
  chunks: We should start / warming her / before we / even begin / .
  goal: 2 · tag: 사전 가온 · icon: bulb
  why: should는 권하는 정도의 어조예요. before we even begin의 even이 시작보다 한참 앞서라는 느낌을 더해요.
  distractorsKo: ['시작하기도 전에 미리 가온을 시작할 준비를 해야 해요.', '시작하기도 전에 미리 수액을 데워 둬야 해요.']
  blank: warming ← ['draping', 'prepping', 'clipping', 'warming']
  decoy: as a team

### 6.4 — B와 다른 필드: 없음
지금:
  en: Let's stay ahead of hypothermia from the start.
  ko: 처음부터 저체온보다 앞서 갑시다.
  chunks: Let's stay ahead / of hypothermia / from the start / .
  goal: 1 · tag: 선제 대응 · icon: run
  why: stay ahead of는 앞서 간다는 관용 표현이에요. from the start가 처음부터라는 시점을 정해요.
  distractorsKo: ['처음부터 저체온 위험을 팀과 나눕시다.', '처음부터 저체온을 같이 봅시다.']
  blank: hypothermia ← ['hypothermia', 'infection', 'delay', 'pain']
  decoy: in the room
    decoy@0: in the room of hypothermia from the start.
    decoy@1: Let's stay ahead in the room from the start.
    decoy@2: Let's stay ahead of hypothermia in the room.

### 뉘앙스 6·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-trendv
    - w-temperature
    - w-every
    cue: '간호사 → 순회간호사: 긴 수술이 예상된다. 시작 전에 체온을 정해진 일정으로 재서 추세를 보자고 제안한다.'
    scale:
    - Let's keep an eye on her temperature at times.
    - Let's keep track of her temperature through the case.
    - Let's trend her temperature on a regular schedule.
    answerAt: 2
    why: 수술이 길어질수록 열손실이 쌓여요. '가끔'이나 '수술 중에'는 언제 재는지가 남지 않고, 정해진 일정으로 재면 추세가 보여요. 간격은 기관 정책을 따라요.
    example: Let's trend her temperature on a regular schedule.
    exKo: 정해진 일정으로 체온 추이를 봅시다.

### 뉘앙스 6·1 context — B와 같음
지금:
    kind: context
    words:
    - w-hypothermia
    word: hypothermia
    ko: 저체온증
    scenes:
    - who: 간호사 → 순회간호사
      icon: me
      en: Long case today, so let's stay ahead of hypothermia.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Given the case length, you are at increased risk for perioperative hypothermia.
      ok: false
      fix: Surgery can make you lose body heat, so we'll work to keep you warm throughout.
    - who: 수술 기록
      icon: board
      en: Patient at risk for hypothermia; warming measures in place.
      ok: true
    why: 의료진끼리는 정확한 진단명이 빠르고 분명해요. 환자에게 풀이 없이 쓰면 겁만 나고 무엇을 해 주는지는 남지 않아요. 환자에게는 이유와 해 줄 일을 쉬운 말로 전해요.

### 뉘앙스 6·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-trendv
    - w-temperature
    - w-every
    who: 간호사 → 순회간호사 · 체온 추이
    icon: me
    before:
    - ''
    - I'll check her temperature once at the start and see.
    - ''
    options:
    - I'll check her temperature once at the start and see.
    - I'll check her temperature when she starts shivering.
    - I'll trend her temperature on a regular schedule.
    answer: I'll trend her temperature on a regular schedule.
    notes:
      I'll check her temperature once at the start and see.: 한 번만 재면 수술이 길어질수록 변하는 값을 놓친다.
      I'll check her temperature when she starts shivering.: 마취 중에는 떨림이 나타나지 않을 수 있어서 떨릴 때까지 기다리면 늦다.
      I'll trend her temperature on a regular schedule.: 정해진 일정으로 재서 하강 추세를 빨리 알아챈다.
    why: 저체온은 정해진 일정으로 재야 추세가 보여요. 처음에 한 번만 재거나, 마취된 환자가 떨기 시작할 때를 기다리지 않아요.
    ko: 정해진 일정으로 체온 추이를 볼게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-trendv
    - w-temperature
    - w-every
    who: 간호사 → 순회간호사 · 체온 추이
    icon: me
    before:
    - ''
    - I'll check her temperature once at the start and see.
    - ''
    options:
    - I'll check her temperature once at the start and see.
    - I'll check her temperature when she starts shivering.
    - I'll trend her temperature on a regular schedule.
    answer: I'll trend her temperature on a regular schedule.
    notes:
      I'll check her temperature once at the start and see.: 한 번만 재면 수술이 길어질수록 변하는 값을 놓친다.
      I'll check her temperature when she starts shivering.: 마취 중에는 떨림이 나타나지 않을 수 있어서 떨릴 때까지 기다리면 늦다.
      I'll trend her temperature on a regular schedule.: 정해진 일정으로 재서 하강 추세를 빨리 알아챈다.
    why: 저체온은 정해진 일정으로 재야 추세가 보여요. 처음에 한 번만 재거나, 마취된 환자가 떨기 시작할 때를 기다리지 않아요.
    ko: 정해진 일정으로 체온 추이를 봐요

### order 6 — B와 다름
지금:
  ko 장시간 수술 4문장 순서 · why 위험을 말하고, 시작 전 가온을 제안하고, 모든 조치를 이어 가며 체온 추이로 확인하는 순서예요.
  - Long cases put her at higher risk for hypothermia. | 장시간 수술은 저체온 위험이 커요 | 위험
  - So we should start warming her before we even begin. | 그러니 시작 전에 가온을 시작해야 해요 | 사전 가온
  - After that, let's keep every warming measure we have going. | 그 뒤로도 모든 가온 조치를 이어 갑시다 | 유지
  - To see if it's working, I'll trend her temperature every fifteen minutes. | 효과를 보려고 15분마다 추이를 볼게요 | 확인
검토 B가 본 옛 order:
  ko 장시간 수술 4문장 순서 · why 위험을 말하고, 시작 전 가온을 제안하고, 모든 조치를 이어 가며 체온 추이로 확인하는 순서예요.
  - Long cases put her at higher risk for hypothermia. | 장시간 수술은 저체온 위험이 커요 | 위험
  - So we should start warming her before we even begin. | 그러니 시작 전에 가온을 시작해야 해요 | 사전 가온
  - After that, let's keep every warming measure we have going. | 그 뒤로도 모든 가온 조치를 이어 갑시다 | 유지
  - To see if it's working, I'll trend her temperature every fifteen minutes. | 효과를 보려고 15분마다 추이를 기록할게요 | 확인

## 7. 세척액 가온 — seed 바뀜, 전부 실음
- persona: David Cho (Scrub Tech / Male) · mood neutral · 준비성 있고 협조적 · 필요한 물품을 요청한다 · role colleague
- tagline: I'm going to need irrigation soon — can you open some bottles for me?
- brief: 세척액을 가온하여 사용해 체온 손실을 막으세요.
- goals: ['세척액을 가온하여 사용한다', '세척으로 인한 열손실을 예방한다']
- keyPhrases: ["Let's warm the irrigation fluid first.", 'Cold irrigation cools the body cavity fast.', "I'll keep warmed bottles ready for the surgeon."]
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: Scrub Tech / Male · neutral · 준비성 있고 협조적 · 물품 상태를 알린다
  - 옛 tagline: Let's make sure the irrigation fluid is warmed before the surgeon uses it.

### 7.0 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Let's warm the irrigation fluid first.
  ko: 먼저 세척액을 데웁시다.
  chunks: Let's warm / the irrigation fluid / first / .
  goal: 1 · tag: 세척액 가온 · icon: bulb
  why: Let's warm은 함께 데우자는 제안이에요. first가 다른 일보다 앞서 한다는 우선순위를 알려요.
  distractorsKo: ['먼저 세척액을 섞읍시다.', '세척액 병을 닦읍시다.']
  blank: warm ← ['stir', 'shake', 'shelve', 'warm']
  decoy: from the shelf
    decoy@0: from the shelf the irrigation fluid first.
    decoy@1: Let's warm from the shelf first.
    decoy@2: Let's warm the irrigation fluid from the shelf.
검토 B가 본 옛 값:
  en: Let's warm the irrigation fluid first.
  ko: 먼저 세척액을 데웁시다.
  chunks: Let's warm / the irrigation fluid / first / .
  goal: 1 · tag: 세척액 가온 · icon: bulb
  why: Let's warm은 함께 데우자는 제안이에요. first가 다른 일보다 앞서 한다는 우선순위를 알려요.
  distractorsKo: ['세척액 병을 꺼내 옵시다.', '세척액 병을 닦읍시다.']
  blank: warm ← ['stir', 'shake', 'shelve', 'warm']
  decoy: from the shelf

### 7.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Cold irrigation cools the body cavity fast.
  ko: 차가운 세척액은 체강을 빠르게 식혀요.
  chunks: Cold irrigation / cools the body cavity / fast / .
  goal: 2 · tag: 위험 설명 · icon: faceWorried
  why: Cold irrigation을 주어로 세워 위험의 원인을 먼저 말해요. cools가 체강이 식는 방향을 알려 줘요.
  distractorsKo: ['차가운 세척액은 체강을 빠르게 적셔요.', '차가운 세척액은 병에 담아 두어요.']
  blank: cavity ← ['tray', 'chair', 'cavity', 'floor']
  decoy: Room air
    decoy@0: Room air cools the body cavity fast.
    decoy@1: Cold irrigation Room air fast.
    decoy@2: Cold irrigation cools the body cavity Room air.

### 7.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll keep warmed bottles ready for the surgeon.
  ko: 집도의를 위해 데운 병을 준비해 둘게요.
  chunks: I'll keep / warmed bottles ready / for the surgeon / .
  goal: 1 · tag: 병 준비 · icon: bulb
  why: keep…ready는 쓸 수 있는 상태로 둔다는 틀이에요. for the surgeon이 누가 쓰는지를 알려요.
  distractorsKo: ['다음 수술을 위해 데운 병을 준비해 둘게요.', '집도의를 위해 데운 병을 닦아 둘게요.']
  blank: ready ← ['stacked', 'ready', 'numbered', 'boxed']
  decoy: on the cart
    decoy@0: on the cart warmed bottles ready for the surgeon.
    decoy@1: I'll keep on the cart for the surgeon.
    decoy@2: I'll keep warmed bottles ready on the cart.

### 7.3 — B와 다른 필드: 없음
지금:
  en: I'll check the irrigation temperature before we start.
  ko: 시작하기 전에 세척액 온도를 확인할게요.
  chunks: I'll check / the irrigation temperature / before we start / .
  goal: 1 · tag: 온도 확인 · icon: magnify
  why: I'll check는 내가 직접 보겠다는 말이에요. 확인할 대상을 irrigation temperature로 짚고 before we start로 때를 정해요.
  distractorsKo: ['시작하기 전에 세척액 온도계를 꺼낼게요.', '세척액은 보온 캐비닛에서 데워요.']
  blank: temperature ← ['temperature', 'thickness', 'flavor', 'source']
  decoy: with the nurse
    decoy@0: with the nurse the irrigation temperature before we start.
    decoy@1: I'll check with the nurse before we start.
    decoy@2: I'll check the irrigation temperature with the nurse.

### 7.4 — B와 다른 필드: 없음
지금:
  en: Cold fluid in the cavity can drop her temperature quickly.
  ko: 체강 안의 차가운 수액은 체온을 빠르게 떨어뜨릴 수 있어요.
  chunks: Cold fluid / in the cavity / can drop her temperature / quickly / .
  goal: 2 · tag: 위험 설명 · icon: faceWorried
  why: in the cavity가 차가운 수액이 어디에 있는지 좁혀 줘요. can은 가능성을 말해 단정하지 않아요.
  distractorsKo: ['체강 안의 수액은 흡인기로 빼내고 양을 재 둬요.', '체강 안의 세척액은 출혈량 계산을 헷갈리게 할 수 있어요.']
  blank: quickly ← ['slowly', 'quickly', 'barely', 'gently']
  decoy: all day
    decoy@0: all day in the cavity can drop her temperature quickly.
    decoy@1: Cold fluid all day can drop her temperature quickly.
    decoy@2: Cold fluid in the cavity all day quickly.
    decoy@3: Cold fluid in the cavity can drop her temperature all day.

### 뉘앙스 7·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-irrigation
    - w-warm
    - w-bottle
    - w-first
    cue: '간호사 → 스크럽테크: 스크럽테크가 세척액 병을 더 열어 달라고 한다. 필드에 먼저 올라간 병도 데운 것인지 흐름을 끊지 않고 가볍게 묻는다.'
    scale:
    - Are the irrigation bottles warmed already?
    - Please warm the irrigation bottles before use.
    - Warm every bottle before it touches the field.
    answerAt: 0
    why: 상대가 이미 병을 다루는 중이면 '이미 데웠나요?'가 부담이 적고 확인도 남아요. 처음부터 지시하듯 말하면 하던 일을 끊어요. 가온 방법은 기관 정책과 제조사 사용 설명을 따라요.
    example: Are the irrigation bottles warmed already?
    exKo: 세척액 병은 이미 데워졌나요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-irrigation
    - w-warm
    - w-bottle
    - w-first
    cue: '간호사 → 스크럽테크: 스크럽테크가 세척액 병을 들고 있다. 이미 데웠는지 흐름을 끊지 않고 가볍게 묻는다.'
    scale:
    - Are the irrigation bottles warmed already?
    - Please warm the irrigation bottles before use.
    - Warm every bottle before it touches the field.
    answerAt: 0
    why: 상대가 이미 병을 다루는 중이면 '이미 데웠나요?'가 부담이 적고 확인도 남아요. 처음부터 지시하듯 말하면 하던 일을 끊어요. 가온 방법은 기관 정책과 제조사 사용 설명을 따라요.
    example: Are the irrigation bottles warmed already?
    exKo: 세척액 병은 이미 데워졌나요?

### 뉘앙스 7·1 context — B와 같음
지금:
    kind: context
    words:
    - w-irrigation
    - w-warm
    word: irrigation
    ko: 세척액
    scenes:
    - who: 간호사 → 스크럽테크
      icon: me
      en: Let's warm the irrigation before the surgeon asks for it.
      ok: true
    - who: 수술 기록
      icon: board
      en: Irrigation fluid warmed before use.
      ok: true
    - who: 보호자에게
      icon: me
      en: Warmed irrigation is used to prevent intracavitary cooling.
      ok: false
      fix: We rinse the area with fluid that's been warmed, so it won't chill her.
    why: 동료와는 장비와 목적을 짧게 말해도 돼요. 보호자에게 같은 말을 풀이 없이 하면 무슨 뜻인지 남지 않아요. 보호자에게는 무엇을 왜 하는지를 쉬운 말로 전해요.

### 뉘앙스 7·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-irrigation
    - w-warm
    - w-bottle
    - w-ready
    who: 간호사 → 스크럽테크 · 세척액 가온
    icon: me
    before:
    - ''
    - Irrigation bottles are fine straight from storage.
    - ''
    options:
    - Let's warm the irrigation bottles before the surgeon needs them.
    - I'll heat the bottles as hot as the warmer allows.
    - Irrigation bottles are fine straight from storage.
    answer: Let's warm the irrigation bottles before the surgeon needs them.
    notes:
      Let's warm the irrigation bottles before the surgeon needs them.: 쓰기 전에 데워 두어 차가운 세척액이 체강을 식히는 것을 막는다.
      I'll heat the bottles as hot as the warmer allows.: 가온 온도는 기관 정책과 제조사 사용 설명을 따르고 무조건 높게 하지 않는다.
      Irrigation bottles are fine straight from storage.: 차가운 세척액이 체강에 닿아 체온을 떨어뜨릴 수 있다.
    why: 세척액을 데워 두는 것은 쓰기 전에 하는 준비예요. 차가운 채로 쓰지 않고, 온도도 정책과 사용 설명대로 해요.
    ko: 집도의가 쓰기 전에 세척액 병을 데워요

### order 7 — B와 같음
지금:
  ko 세척액 가온 4문장 순서 · why 위험을 말하고, 데우기로 하고, 병을 준비해 둔 뒤 건네기 전에 온도를 확인하는 순서예요. 줄마다 앞 줄을 가리키는 말이 이어져요.
  - Cold irrigation cools the body cavity fast. | 차가운 세척액은 체강을 빠르게 식혀요 | 위험
  - So let's warm the irrigation fluid first. | 그러니 먼저 세척액을 데웁시다 | 가온
  - I'll keep the warmed bottles ready for the surgeon. | 데운 병을 집도의를 위해 준비해 둘게요 | 준비
  - Before they go to the surgeon, I'll check how warm they are. | 건네기 전에 얼마나 따뜻한지 확인할게요 | 확인

## 8. 소아 저체온 취약 — seed 바뀜, 전부 실음
- persona: Karen Bishop (Pediatric RN / Female) · mood neutral · 소아 간호에 능숙 · 아이를 달래며 묻는다 · role colleague
- tagline: She's all settled with me — anything you need before we bring her in?
- brief: 소아 환자는 저체온에 취약하므로 적극적으로 체온을 관리하세요.
- goals: ['소아의 저체온 취약성을 인지한다', '적극적으로 체온을 관리한다']
- keyPhrases: ['Children lose body heat much faster than adults.', "Let's warm the room and use active warming early.", "I'll monitor her temperature very closely."]
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: Pediatric RN / Female · neutral · 소아 간호에 능숙 · 주의 깊게 상기시킨다
  - 옛 tagline: She's so small — kids lose heat fast, so let's be aggressive with warming.

### 8.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Children lose body heat much faster than adults.
  ko: 아이들은 어른보다 체온을 훨씬 빠르게 잃어요.
  chunks: Children lose / body heat / much faster than adults / .
  goal: 1 · tag: 소아 위험 · icon: baby
  why: Children을 주어로 세워 대상의 특성을 먼저 말해요. much faster than adults가 어른과의 차이를 비교로 보여 줘요.
  distractorsKo: ['아이들은 어른보다 체온을 훨씬 빠르게 재요.', '아이들은 어른보다 체온계도 작은 것을 써요.']
  blank: body ← ['blood', 'water', 'sleep', 'body']
  decoy: in the ward
    decoy@0: in the ward body heat much faster than adults.
    decoy@1: Children lose in the ward much faster than adults.
    decoy@2: Children lose body heat in the ward.

### 8.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's warm the room and use active warming early.
  ko: 실내를 데우고 일찍부터 능동 가온을 씁시다.
  chunks: Let's warm the room / and use / active warming / early / .
  goal: 2 · tag: 일찍 가온 · icon: bulb
  why: warm the room과 active warming을 and로 묶어 두 조치를 한 번에 말해요. early가 시작 시점을 앞당겨요.
  distractorsKo: ['능동 가온 기기 케이블을 미리 풀어 둡시다.', '수술대를 데우고 일찍부터 능동 가온을 씁시다.']
  blank: active ← ['gentle', 'cheap', 'active', 'noisy']
  decoy: by the bed
    decoy@0: by the bed and use active warming early.
    decoy@1: Let's warm the room by the bed active warming early.
    decoy@2: Let's warm the room and use by the bed early.
    decoy@3: Let's warm the room and use active warming by the bed.

### 8.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll monitor her temperature very closely.
  ko: 체온을 아주 면밀히 감시할게요.
  chunks: I'll monitor / her temperature / very closely / .
  goal: 2 · tag: 면밀 감시 · icon: monitor
  why: I'll monitor는 내가 맡겠다는 말이에요. very closely가 감시의 강도를 높여요.
  distractorsKo: ['소아용 체온 탐침을 붙일게요.', '체온 수치는 숫자로 나와요.']
  blank: closely ← ['loudly', 'closely', 'politely', 'quietly']
  decoy: on the screen
    decoy@0: on the screen her temperature very closely.
    decoy@1: I'll monitor on the screen very closely.
    decoy@2: I'll monitor her temperature on the screen.

### 8.3 — B와 다른 필드: 없음
지금:
  en: She's small, so she'll lose heat much faster.
  ko: 몸이 작아서 체온을 훨씬 빠르게 잃을 거예요.
  chunks: She's small / , so she'll lose heat / much faster / .
  goal: 1 · tag: 이유 설명 · icon: baby
  why: so가 앞 말을 이유로 이어 줘요. small이 체온을 빨리 잃는 까닭을 한 단어로 설명해요.
  distractorsKo: ['몸이 작아서 수분을 훨씬 빠르게 잃을 거예요.', '몸이 작아서 모니터 전극도 더 작아요.']
  blank: small ← ['tired', 'cheerful', 'awake', 'small']
  decoy: at night
    decoy@0: at night, so she'll lose heat much faster.
    decoy@1: She's small at night much faster.
    decoy@2: She's small, so she'll lose heat at night.

### 8.4 — B와 다른 필드: 없음
지금:
  en: Let's start active warming early for children.
  ko: 아이들은 일찍부터 능동 가온을 시작합시다.
  chunks: Let's start / active warming / early for children / .
  goal: 2 · tag: 소아 가온 · icon: bulb
  why: Let's start는 함께 시작하자는 제안이에요. for children이 이 지침이 누구에게 해당하는지 좁혀요.
  distractorsKo: ['어른도 일찍부터 능동 가온을 시작합시다.', '아이들 이름표를 일찍부터 확인합시다.']
  blank: start ← ['plan', 'order', 'start', 'draft']
  decoy: by the head
    decoy@0: by the head active warming early for children.
    decoy@1: Let's start by the head early for children.
    decoy@2: Let's start active warming by the head.

### 뉘앙스 8·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-warm
    - w-early
    - w-child
    cue: '간호사 → 소아 간호사: 소아 간호사가 아이를 안심시키고 있다. 환자가 작아 열을 빨리 잃으니 시작 전부터 가온하자고 제안한다.'
    scale:
    - Maybe we could warm the room a little?
    - Let's start warming her early, before we begin.
    - We have to start warming her this very second.
    answerAt: 1
    why: 아이는 열을 빨리 잃으니 일찍 시작하자고 때를 짚으면 좋아요. 막연히 '해 볼까요'는 시작 시점이 남지 않고, '당장'은 안심시키는 중인 상대에게 부담을 줘요.
    example: Let's start warming her early, before we begin.
    exKo: 시작하기 전부터 일찍 가온을 시작합시다.

### 뉘앙스 8·1 context — B와 같음
지금:
    kind: context
    words:
    - w-warm
    - w-child
    word: warm
    ko: 따뜻하게 하다
    scenes:
    - who: 아이에게
      icon: me
      en: Your core will lose heat fast, so we'll warm you with forced air.
      ok: false
      fix: We'll tuck you in a warm blanket so you stay cozy.
    - who: 간호사 → 소아 간호사
      icon: me
      en: Let's warm the room before she comes in, since she's small.
      ok: true
    - who: 수술 기록
      icon: board
      en: Room and blankets warm before arrival; active warming ready.
      ok: true
    why: 동료와는 이유를 짧게 말해도 통해요. 아이에게 '심부'나 '강제 공기' 같은 말을 쓰면 알아듣지 못해요. 아이에게는 무슨 일이 일어나는지를 쉽고 부드러운 말로 해요.

### 뉘앙스 8·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-warm
    - w-early
    - w-child
    - w-use
    who: 간호사 → 소아 간호사 · 소아 가온
    icon: me
    before:
    - ''
    - She'll warm up on her own once surgery starts.
    - ''
    options:
    - She'll warm up on her own once surgery starts.
    - Let's warm the room and start active warming early.
    - I'll use the adult-size warmer cover for her.
    answer: Let's warm the room and start active warming early.
    notes:
      She'll warm up on her own once surgery starts.: 수술이 시작되면 열은 더 빠져서 저절로 따뜻해지지 않는다.
      Let's warm the room and start active warming early.: 작은 아이는 열을 빨리 잃으니 일찍부터 장비로 데운다.
      I'll use the adult-size warmer cover for her.: 가온 담요는 제조사 사용 설명에 맞는 크기를 써야 한다.
    why: 아이는 몸이 작아 열을 빨리 잃어요. 일찍부터 장비로 가온하고, 장비는 아이에게 맞는 크기를 써요.
    ko: 방을 데우고 일찍부터 능동 가온을 시작해요

### order 8 — B와 같음
지금:
  ko 소아 가온 4문장 순서 · why 이유를 먼저 말하고, 일찍 가온하자고 하고, 감시를 맡겠다고 하고, 떨어지면 알리는 순서예요.
  - She's small, so she'll lose heat much faster. | 몸이 작아서 체온을 더 빨리 잃을 거예요 | 이유
  - So let's warm the room and use active warming early. | 그러니 실내를 데우고 일찍부터 능동 가온을 씁시다 | 가온
  - Once it's running, I'll monitor her temperature very closely. | 작동하면 체온을 면밀히 감시할게요 | 감시
  - If it starts to drop, I'll flag it and we'll add more warming. | 떨어지면 알리고 가온을 더할게요 | 보고

## 9. 노인 열손실 대비 — seed 바뀜, 전부 실음
- persona: Frank Doyle (Circulating RN / Male) · mood neutral · 협조적 · 환자 소식을 전한다 · role colleague
- tagline: Our next patient is on his way back now — he's elderly and pretty thin.
- brief: 노인 환자의 열손실에 대비해 미리 가온을 준비하세요.
- goals: ['노인의 열손실 위험을 인지한다', '선제적으로 가온을 준비한다']
- keyPhrases: ['Older patients are prone to rapid heat loss.', "Let's pre-warm before induction.", "I'll keep active warming on throughout."]
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Male · neutral · 노인 위험 관리에 밝음 · 위험 요인을 짚는다
  - 옛 tagline: He's elderly with low muscle mass — he'll lose heat quickly, so let's prep warming now.

### 9.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Older patients are prone to rapid heat loss.
  ko: 노인 환자는 급격한 열손실에 취약해요.
  chunks: Older patients / are prone / to rapid heat loss / .
  goal: 1 · tag: 노인 위험 · icon: faceWorried
  why: Older patients가 대상을 먼저 정해요. prone to는 어떤 일이 잘 생기는 경향이 있다는 틀이에요.
  distractorsKo: ['노인 환자는 피부 손상에 취약해요.', '노인 환자는 마취 회복이 더 느려요.']
  blank: Older ← ['Older', 'Healthy', 'Athletic', 'Active']
  decoy: on the bed
    decoy@0: on the bed are prone to rapid heat loss.
    decoy@1: Older patients on the bed to rapid heat loss.
    decoy@2: Older patients are prone on the bed.

### 9.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's pre-warm before induction.
  ko: 유도 전에 미리 가온합시다.
  chunks: Let's / pre-warm / before induction / .
  goal: 2 · tag: 유도 전 가온 · icon: bulb
  why: pre-warm은 미리 데운다는 한 낱말이에요. before induction이 마취 유도 전이라는 때를 못 박아요.
  distractorsKo: ['유도 직후 혈압이 떨어져요.', '유도 전에 서류를 모읍시다.']
  blank: induction ← ['breakfast', 'induction', 'payday', 'discharge']
  decoy: in the hall
    decoy@0: in the hall pre-warm before induction.
    decoy@1: Let's in the hall before induction.
    decoy@2: Let's pre-warm in the hall.

### 9.2 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Let's pre-warm him early, while he's still awake.
  ko: 아직 깨어 있을 때 일찍 미리 가온합시다.
  chunks: Let's pre-warm him / early, / while he's still awake / .
  goal: 2 · tag: 깨어 있을 때 · icon: bulb
  why: Let's pre-warm him은 함께 미리 데우자는 제안이에요. while he's still awake가 마취 유도 전, 깨어 있는 동안이라는 때를 정해요.
  distractorsKo: ['아직 깨어 있을 때 일찍 말을 걸어 봅시다.', '아직 깨어 있을 때 일찍 이름표를 확인합시다.']
  blank: early ← ['hourly', 'loudly', 'quietly', 'early']
  decoy: Let's chart him
    decoy@0: Let's chart him early, while he's still awake.
    decoy@1: Let's pre-warm him Let's chart him while he's still awake.
    decoy@2: Let's pre-warm him early, Let's chart him.
검토 B가 본 옛 값:
  en: Let's pre-warm her early, well before induction.
  ko: 유도 훨씬 전부터 미리 가온을 시작합시다.
  chunks: Let's pre-warm her / early / , well before induction / .
  goal: 2 · tag: 훨씬 전부터 · icon: bulb
  why: well before의 well이 시간 간격을 더 벌려 줘요. early와 함께 쓰면 일찍 시작한다는 뜻이 겹쳐 강조돼요.
  distractorsKo: ['유도 훨씬 전부터 쓸 가온 스위치를 찾읍시다.', '유도 훨씬 전부터 의자를 정리합시다.']
  blank: early ← ['gently', 'slowly', 'quietly', 'early']
  decoy: Let's chart her

### 9.3 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll keep active warming on throughout.
  ko: 내내 능동 가온을 켜 둘게요.
  chunks: I'll keep / active warming on / throughout / .
  goal: 2 · tag: 가온 유지 · icon: bulb
  why: keep…on은 켠 채로 둔다는 틀이에요. throughout이 처음부터 끝까지라는 기간을 말해요.
  distractorsKo: ['수술 뒤에도 능동 가온을 켜 둘게요.', '내내 전선을 살필게요.']
  blank: active ← ['passive', 'manual', 'active', 'silent']
  decoy: in the corner
    decoy@0: in the corner active warming on throughout.
    decoy@1: I'll keep in the corner throughout.
    decoy@2: I'll keep active warming on in the corner.

### 9.4 — B와 다른 필드: 없음
지금:
  en: Older patients lose heat faster, so let's start early.
  ko: 노인 환자는 체온을 더 빨리 잃으니 일찍 시작합시다.
  chunks: Older patients / lose heat faster / , so let's start / early / .
  goal: 1 · tag: 일찍 시작 · icon: run
  why: so 앞에 이유를, 뒤에 제안을 두어 말해요. lose heat faster는 비교로 위험을 보여 줘요.
  distractorsKo: ['노인 환자는 체온을 더 빨리 잃으니 일찍 이불을 챙깁시다.', '노인 환자는 체온을 더 빨리 잃어서 위험해요.']
  blank: start ← ['start', 'rest', 'talk', 'eat']
  decoy: for him
    decoy@0: for him lose heat faster, so let's start early.
    decoy@1: Older patients for him, so let's start early.
    decoy@2: Older patients lose heat faster for him early.
    decoy@3: Older patients lose heat faster, so let's start for him.

### 9.5 — B와 다른 필드: ko, distractorsKo
지금:
  en: I'll make sure the warming is ready before he arrives.
  ko: 환자가 도착하기 전에 가온이 준비됐는지 확인할게요.
  chunks: I'll make sure / the warming / is ready / before he arrives / .
  goal: 2 · tag: 준비 확인 · icon: check
  why: make sure는 확실히 해 두겠다는 틀이에요. before he arrives가 환자가 오기 전이 확인할 때라는 뜻이에요.
  distractorsKo: ['환자가 도착하는 시각은 오늘 일정표에 적혀요.', '환자가 도착하기 전에 가온용 이불을 입구 옆에 놓아 둘게요.']
  blank: ready ← ['ordered', 'ready', 'labeled', 'cleaned']
  decoy: on the table
    decoy@0: on the table the warming is ready before he arrives.
    decoy@1: I'll make sure on the table is ready before he arrives.
    decoy@2: I'll make sure the warming on the table before he arrives.
    decoy@3: I'll make sure the warming is ready on the table.
검토 B가 본 옛 값:
  en: I'll make sure the warming is ready before he arrives.
  ko: 그가 도착하기 전에 가온이 준비됐는지 확인할게요.
  chunks: I'll make sure / the warming / is ready / before he arrives / .
  goal: 2 · tag: 준비 확인 · icon: check
  why: make sure는 확실히 해 두겠다는 틀이에요. before he arrives가 환자가 오기 전이 확인할 때라는 뜻이에요.
  distractorsKo: ['그가 도착하는 시각은 오늘 일정표에 적혀요.', '그가 도착하기 전에 가온용 이불을 입구 옆에 놓아 둘게요.']
  blank: ready ← ['ordered', 'ready', 'labeled', 'cleaned']
  decoy: on the table

### 뉘앙스 9·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-warm
    - w-induction
    - w-early
    cue: '간호사 → 순회간호사: 노인 환자의 마취 유도가 곧 시작되는데 아직 가온이 시작되지 않았다. 지금 바로 시작하겠다고 말한다.'
    scale:
    - Maybe we can pre-warm him if there's time?
    - Let's plan on pre-warming him before induction.
    - I'm starting to pre-warm him now, before induction.
    answerAt: 2
    why: 유도가 코앞이면 '시간이 되면'이나 '계획하자'는 이미 늦어요. 지금 시작한다고 분명히 말하고 바로 해야 해요. 가온은 노인 환자에게 일찍 시작하는 것이 원칙이에요.
    example: I'm starting to pre-warm him now, before induction.
    exKo: 유도 전에 지금 바로 미리 가온을 시작할게요.

### 뉘앙스 9·1 context — B와 같음
지금:
    kind: context
    words:
    - w-warm
    - w-induction
    word: pre-warm
    ko: 미리 가온하다
    scenes:
    - who: 간호사 → 순회간호사
      icon: me
      en: Let's pre-warm him before we start induction.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: We'll pre-warm you to blunt redistribution hypothermia.
      ok: false
      fix: We'll warm you with a blanket first so you stay comfortable once you're asleep.
    - who: 마취 기록
      icon: board
      en: Pre-warm started on arrival to the room.
      ok: true
    why: 동료에게는 목적이 담긴 짧은 말이 빠르고 분명해요. 환자에게 같은 말을 풀이 없이 하면 알아듣지 못해요. 환자에게는 무엇을 해 주는지를 쉬운 말로 알려요.

### 뉘앙스 9·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-warm
    - w-keep
    - w-active
    - w-throughout
    who: 간호사 → 순회간호사 · 노인 가온
    icon: me
    before:
    - ''
    - I'll stop the warming once he's asleep.
    - ''
    options:
    - He's under blankets already, so no warming is needed.
    - I'll stop the warming once he's asleep.
    - I'll keep active warming on throughout, starting before induction.
    answer: I'll keep active warming on throughout, starting before induction.
    notes:
      He's under blankets already, so no warming is needed.: 담요만으로는 능동 가온이 필요한지 판단할 수 없다.
      I'll stop the warming once he's asleep.: 마취된 뒤에도 열은 계속 빠지는데 가온을 끊는다.
      I'll keep active warming on throughout, starting before induction.: 유도 전에 시작해 수술 내내 켜 둬서 가온이 끊기지 않는다.
    why: 노인 환자는 열을 빨리 잃어요. 가온은 일찍 시작해서 끊지 않고 이어 가요.
    ko: 유도 전부터 시작해 내내 능동 가온을 켜 둘게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-warm
    - w-keep
    - w-active
    - w-throughout
    who: 간호사 → 순회간호사 · 노인 가온
    icon: me
    before:
    - ''
    - I'll stop the warming once he's asleep.
    - ''
    options:
    - He's under blankets already, so no warming is needed.
    - I'll stop the warming once he's asleep.
    - I'll keep active warming on throughout, starting before induction.
    answer: I'll keep active warming on throughout, starting before induction.
    notes:
      He's under blankets already, so no warming is needed.: 담요만으로는 능동 가온이 필요한지 판단할 수 없다.
      I'll stop the warming once he's asleep.: 마취된 뒤에도 열은 계속 빠지는데 가온을 끊는다.
      I'll keep active warming on throughout, starting before induction.: 유도 전에 시작해 수술 내내 켜 둬서 가온이 끊기지 않는다.
    why: 노인 환자는 열을 빨리 잃어요. 가온은 일찍 시작해서 끊지 않고 이어 가요.
    ko: 유도 전부터 시작해 내내 능동 가온을 켜 둬요

### order 9 — B와 다름
지금:
  ko 노인 환자 4문장 순서 · why 위험을 말하고, 도착 전에 준비를 확인하고, 유도 전에 가온하고, 유도 뒤에도 켜 두는 순서예요.
  - Older patients are prone to rapid heat loss. | 노인 환자는 열손실이 빨라요 | 위험
  - So I'll make sure the warming is ready before he arrives. | 그래서 환자가 오기 전에 가온을 준비해 둘게요 | 준비
  - Once he's here, let's pre-warm before induction. | 환자가 오면 유도 전에 미리 가온합시다 | 사전 가온
  - After induction, I'll keep active warming on throughout. | 유도 뒤에도 능동 가온을 내내 켜 둘게요 | 유지
검토 B가 본 옛 order:
  ko 노인 환자 4문장 순서 · why 위험을 말하고, 도착 전에 준비를 확인하고, 유도 전에 가온하고, 유도 뒤에도 켜 두는 순서예요.
  - Older patients are prone to rapid heat loss. | 노인 환자는 열손실이 빨라요 | 위험
  - So I'll make sure the warming is ready before he arrives. | 그래서 그가 오기 전에 가온을 준비해 둘게요 | 준비
  - Once he's here, let's pre-warm before induction. | 그가 오면 유도 전에 미리 가온합시다 | 사전 가온
  - After induction, I'll keep active warming on throughout. | 유도 뒤에도 능동 가온을 내내 켜 둘게요 | 유지

## 10. 대량 수혈 저체온 — seed 바뀜, 전부 실음
- persona: Sophia Lin (Anesthesiologist / Female) · mood neutral · 신중하고 협조적 · 상태를 공유하며 조율한다 · role colleague
- tagline: We'll be giving a lot of blood, and fast — I've called for more units.
- brief: 대량 수혈 시 혈액을 가온해 저체온을 예방하세요.
- goals: ['수혈 혈액을 가온한다', '대량 수혈로 인한 저체온을 예방한다']
- keyPhrases: ["Let's warm all the blood products.", 'Rapid cold transfusion drops core temperature.', "I'll keep the fluid warmer running."]
- 바뀐 seed 필드: tagline
  - 옛 persona: Anesthesiologist / Female · neutral · 신중하고 협조적 · 상태를 공유하며 조율한다
  - 옛 tagline: We're transfusing a lot of units — let's run them through the warmer to avoid dropping her temp.

### 10.0 (keyPhrase) — B와 다른 필드: chunks, decoy, blank
지금:
  en: Let's warm all the blood products.
  ko: 혈액 제제를 모두 데웁시다.
  chunks: Let's / warm / all the blood products / .
  goal: 1 · tag: 혈액 가온 · icon: bulb
  why: Let's warm all은 빠짐없이 데우자는 제안이에요. blood products는 수혈하는 혈액 제제를 통틀어 말해요.
  distractorsKo: ['혈액 제제 번호를 모두 대조합시다.', '혈액 제제 백을 모두 셉시다.']
  blank: warm ← ['count', 'stack', 'warm', 'spin']
  decoy: all the instruments
    decoy@0: all the instruments warm all the blood products.
    decoy@1: Let's all the instruments all the blood products.
    decoy@2: Let's warm all the instruments.
검토 B가 본 옛 값:
  en: Let's warm all the blood products.
  ko: 혈액 제제를 모두 데웁시다.
  chunks: Let's warm / all / the blood products / .
  goal: 1 · tag: 혈액 가온 · icon: bulb
  why: Let's warm all은 빠짐없이 데우자는 제안이에요. blood products는 수혈하는 혈액 제제를 통틀어 말해요.
  distractorsKo: ['혈액 제제 번호를 모두 대조합시다.', '혈액 제제 백을 모두 셉시다.']
  blank: warm ← ['count', 'stack', 'warm', 'hang']
  decoy: for the case

### 10.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Rapid cold transfusion drops core temperature.
  ko: 급격한 저온 수혈은 심부 체온을 떨어뜨려요.
  chunks: Rapid cold transfusion / drops / core temperature / .
  goal: 2 · tag: 위험 설명 · icon: faceWorried
  why: Rapid cold transfusion이 위험의 원인을 한 덩어리로 말해요. drops로 결과의 방향을 알려요.
  distractorsKo: ['급격한 저온 수혈은 칼슘 수치를 떨어뜨려요.', '급격한 수혈은 굵은 라인으로 들어가요.']
  blank: Rapid ← ['Slow', 'Brief', 'Mild', 'Rapid']
  decoy: in time
    decoy@0: in time drops core temperature.
    decoy@1: Rapid cold transfusion in time core temperature.
    decoy@2: Rapid cold transfusion drops in time.

### 10.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll keep the fluid warmer running.
  ko: 수액 가온기를 계속 돌려 둘게요.
  chunks: I'll keep / the fluid warmer / running / .
  goal: 2 · tag: 가온기 유지 · icon: gear
  why: keep…running은 계속 돌아가게 둔다는 틀이에요. 내가 맡겠다는 I'll로 말해요.
  distractorsKo: ['수액 가온기를 두 대 돌려 둘게요.', '가온기 옆을 정리해 둘게요.']
  blank: warmer ← ['warmer', 'label', 'pager', 'oven']
  decoy: fully stocked
    decoy@0: fully stocked the fluid warmer running.
    decoy@1: I'll keep fully stocked running.
    decoy@2: I'll keep the fluid warmer fully stocked.

### 10.3 — B와 다른 필드: 없음
지금:
  en: Let's run the blood through the warmer too.
  ko: 혈액도 가온기를 거쳐 보냅시다.
  chunks: Let's run the blood / through the warmer / too / .
  goal: 1 · tag: 혈액도 가온 · icon: bulb
  why: Let's run은 함께 거치게 하자는 제안이에요. through the warmer too의 too가 수액에 이어 혈액도 포함시켜요.
  distractorsKo: ['혈액 백도 라벨을 확인합시다.', '혈액도 가온기 라인을 봅시다.']
  blank: blood ← ['oxygen', 'blood', 'suction', 'cable']
  decoy: right now
    decoy@0: right now through the warmer too.
    decoy@1: Let's run the blood right now too.
    decoy@2: Let's run the blood through the warmer right now.

### 10.4 — B와 다른 필드: 없음
지금:
  en: Cold blood products can drop her temperature fast.
  ko: 차가운 혈액 제제는 체온을 빠르게 떨어뜨릴 수 있어요.
  chunks: Cold blood products / can drop her temperature / fast / .
  goal: 2 · tag: 위험 설명 · icon: faceWorried
  why: Cold blood products를 주어로 세워 원인을 말해요. can이 가능성이라는 어조를 줘요.
  distractorsKo: ['차가운 혈액 제제는 냉장 보관 칸에 따로 있어요.', '차가운 혈액 제제는 심장 리듬을 빠르게 흐트러뜨릴 수 있어요.']
  blank: Cold ← ['Warmed', 'Thick', 'Stale', 'Cold']
  decoy: on arrival
    decoy@0: on arrival can drop her temperature fast.
    decoy@1: Cold blood products on arrival fast.
    decoy@2: Cold blood products can drop her temperature on arrival.

### 뉘앙스 10·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-blood
    - w-warmer
    - w-run
    cue: '간호사 → 마취과 의사: 대량 수혈이 시작되는 순간이다. 가온기를 거치게 하는 일은 간호사가 맡으니, 하고 있다고 알린다.'
    scale:
    - Should we maybe warm the blood at some point?
    - I'm running the blood through the warmer now.
    - Nobody hangs a unit unless I've warmed it myself.
    answerAt: 1
    why: 수혈이 시작될 때 간호사가 맡은 가온을 하고 있다고 짧게 알리면 마취과는 다른 일에 집중할 수 있어요. 언젠가 데우자는 말은 막연해 차가운 혈액이 그대로 들어갈 수 있고, 내가 데우지 않으면 아무도 걸지 말라는 말은 마취과의 수혈 지시까지 막아요. 혈액제제를 쓸지와 속도는 마취과가 정해요.
    example: I'm running the blood through the warmer now.
    exKo: 지금 혈액을 가온기에 거치고 있어요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-blood
    - w-warmer
    - w-run
    cue: '간호사 → 마취과 의사: 대량 수혈이 시작되는 순간이다. 가온기를 거치게 하는지 질문으로 확인한다.'
    scale:
    - Are we running the blood through the warmer?
    - I'm running the blood through the warmer now.
    - I'm running every unit through the warmer, no exceptions.
    answerAt: 0
    why: 수혈이 시작될 때 마취과와 같은 것을 확인해 두면 빠뜨리지 않아요. 혈액제제를 쓸지와 속도는 마취과가 정하고, 간호사는 가온기를 거치게 하는 일을 제조사 사용 설명과 기관 정책대로 해요.
    example: Are we running the blood through the warmer?
    exKo: 혈액을 가온기에 거치고 있나요?

### 뉘앙스 10·1 context — B와 같음
지금:
    kind: context
    words:
    - w-blood
    - w-warmer
    word: blood
    ko: 혈액
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: I'll run the blood through the warmer before it goes in.
      ok: true
    - who: 마취 기록
      icon: board
      en: Blood warmed via blood warmer; units logged.
      ok: true
    - who: 보호자에게
      icon: me
      en: The blood is warmed to prevent transfusion-associated hypothermia.
      ok: false
      fix: We warm the blood first so it doesn't chill her.
    why: 의료진끼리는 목적을 정확히 한 줄로 말해요. 보호자에게 같은 말을 풀이 없이 하면 무슨 뜻인지 남지 않아요. 보호자에게는 왜 하는지를 쉬운 말로 전해요.

### 뉘앙스 10·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-blood
    - w-warmer
    - w-run
    - w-keep
    who: 간호사 → 마취과 의사 · 수혈 가온
    icon: me
    before:
    - ''
    - I'll hang the units straight from the cooler to save time.
    - ''
    options:
    - I'll run each unit through the blood warmer before it goes in.
    - I'll hang the units straight from the cooler to save time.
    - I'll order more units and hang them as they come.
    answer: I'll run each unit through the blood warmer before it goes in.
    notes:
      I'll run each unit through the blood warmer before it goes in.: 가온기를 거쳐 차가운 혈액이 체온을 끌어내리는 것을 막는다.
      I'll hang the units straight from the cooler to save time.: 시간을 아끼려고 차가운 혈액을 그대로 넣어 체온이 떨어질 수 있다.
      I'll order more units and hang them as they come.: 혈액제제를 요청하고 쓸지 정하는 것은 마취과와 의사의 결정이다.
    why: 가온기를 거치게 하는 것은 간호사의 일이에요. 혈액제제를 더 쓸지는 마취과가 정하니 간호사가 임의로 하지 않아요.
    ko: 혈액은 한 단위씩 가온기를 거쳐 넣을게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-blood
    - w-warmer
    - w-run
    - w-keep
    who: 간호사 → 마취과 의사 · 수혈 가온
    icon: me
    before:
    - ''
    - I'll hang the units straight from the cooler to save time.
    - ''
    options:
    - I'll run each unit through the blood warmer before it goes in.
    - I'll hang the units straight from the cooler to save time.
    - I'll order more units and hang them as they come.
    answer: I'll run each unit through the blood warmer before it goes in.
    notes:
      I'll run each unit through the blood warmer before it goes in.: 가온기를 거쳐 차가운 혈액이 체온을 끌어내리는 것을 막는다.
      I'll hang the units straight from the cooler to save time.: 시간을 아끼려고 차가운 혈액을 그대로 넣어 체온이 떨어질 수 있다.
      I'll order more units and hang them as they come.: 혈액제제를 요청하고 쓸지 정하는 것은 마취과와 의사의 결정이다.
    why: 가온기를 거치게 하는 것은 간호사의 일이에요. 혈액제제를 더 쓸지는 마취과가 정하니 간호사가 임의로 하지 않아요.
    ko: 혈액은 가온기를 거친 뒤에 넣어요

### order 10 — B와 같음
지금:
  ko 대량 수혈 4문장 순서 · why 위험을 말하고, 수액 가온기를 켜 두고, 혈액도 거치게 하고, 모두 데워진 채 들어간다고 정리하는 순서예요.
  - Rapid cold transfusion drops core temperature. | 급격한 저온 수혈은 심부 체온을 떨어뜨려요 | 위험
  - So I'll keep the fluid warmer running. | 그래서 수액 가온기를 계속 돌려 둘게요 | 가온기
  - Let's run the blood through it too. | 혈액도 그것을 거쳐 보냅시다 | 혈액
  - That way, all the blood products will be warm before they go in. | 그러면 모든 혈액 제제가 데워진 채 들어가요 | 정리

## 11. 체온 하강 추세 보고 — seed 바뀜, 전부 실음
- persona: Grace Palmer (Circulating RN / Female) · mood neutral · 다른 일에 바쁨 · 바쁜 중에 묻는다 · role colleague
- tagline: I've been tied up with the count — how's her temp looking?
- brief: 체온 하강 추세를 감지하고 팀에 보고하세요.
- goals: ['체온 하강 추세를 감지한다', '팀에 보고하고 중재를 강화한다']
- keyPhrases: ['Her temperature is trending down — now 35.4.', "I'm escalating our warming measures.", "Let's reassess in ten minutes."]
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, persona.mood, tagline
  - 옛 persona: Circulating RN / Female · worried · 변화에 민감하고 적극적 · 수치를 명확히 보고한다
  - 옛 tagline: Her core temp's dropped to 35.4 and still trending down — I'm flagging it to the team.

### 11.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Her temperature is trending down — now 35.4.
  ko: 체온이 계속 내려가고 있어요 — 지금 35.4도예요.
  chunks: Her temperature / is trending down / — now 35.4 / .
  goal: 1 · tag: 상태 보고 · icon: chartup
  why: is trending down은 지금 진행 중인 하강을 말해요. now와 수치를 붙여 지금 값이 얼마인지 알려요.
  distractorsKo: ['체온이 한 시간째 내려가고 있어요 — 지금 35.4도예요.', '체온이 계속 내려가요 — 아까는 35.4도였어요.']
  blank: temperature ← ['temperature', 'paperwork', 'mood', 'schedule']
  decoy: by the hour
    decoy@0: by the hour is trending down — now 35.4.
    decoy@1: Her temperature by the hour — now 35.4.
    decoy@2: Her temperature is trending down by the hour.

### 11.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: I'm escalating our warming measures.
  ko: 가온 조치를 강화하고 있어요.
  chunks: I'm / escalating / our warming measures / .
  goal: 2 · tag: 가온 강화 · icon: fire
  why: I'm escalating은 지금 하고 있다는 진행형이에요. warming measures가 강화하는 대상이에요.
  distractorsKo: ['가온 기구를 가져오고 있어요.', '가온 조치는 팀 공통이에요.']
  blank: escalating ← ['spelling', 'pricing', 'escalating', 'folding']
  decoy: our documentation
    decoy@0: our documentation escalating our warming measures.
    decoy@1: I'm our documentation our warming measures.
    decoy@2: I'm escalating our documentation.
검토 B가 본 옛 값:
  en: I'm escalating our warming measures.
  ko: 가온 조치를 강화하고 있어요.
  chunks: I'm escalating / our / warming measures / .
  goal: 2 · tag: 가온 강화 · icon: fire
  why: I'm escalating은 지금 하고 있다는 진행형이에요. warming measures가 강화하는 대상이에요.
  distractorsKo: ['가온 기구를 가져오고 있어요.', '가온 조치는 팀 공통이에요.']
  blank: escalating ← ['spelling', 'pricing', 'escalating', 'folding']
  decoy: for now

### 11.2 (keyPhrase) — B와 다른 필드: why, blank
지금:
  en: Let's reassess in ten minutes.
  ko: 10분 뒤에 다시 평가합시다.
  chunks: Let's / reassess / in ten minutes / .
  goal: 2 · tag: 재평가 · icon: check
  why: Let's reassess는 함께 다시 보자는 제안이에요. in ten minutes가 다시 볼 때를 정해요. 간격은 기관 정책을 따라요.
  distractorsKo: ['10분 뒤 알람을 맞춥시다.', '10분 뒤에 다시 모입시다.']
  blank: reassess ← ['reassess', 'relabel', 'restock', 'reprint']
  decoy: at the desk
    decoy@0: at the desk reassess in ten minutes.
    decoy@1: Let's at the desk in ten minutes.
    decoy@2: Let's reassess at the desk.
검토 B가 본 옛 값:
  en: Let's reassess in ten minutes.
  ko: 10분 뒤에 다시 평가합시다.
  chunks: Let's / reassess / in ten minutes / .
  goal: 2 · tag: 재평가 · icon: check
  why: Let's reassess는 함께 다시 보자는 제안이에요. in ten minutes가 다시 볼 때를 정해요.
  distractorsKo: ['10분 뒤 알람을 맞춥시다.', '10분 뒤에 다시 모입시다.']
  blank: reassess ← ['reassess', 'relabel', 'restock', 'recount']
  decoy: at the desk

### 11.3 — B와 다른 필드: chunks
지금:
  en: I'll keep monitoring until it stabilizes.
  ko: 안정될 때까지 계속 감시할게요.
  chunks: I'll keep monitoring / until / it stabilizes / .
  goal: 2 · tag: 감시 지속 · icon: monitor
  why: keep monitoring은 계속 본다는 틀이에요. until 절이 멈출 때를 안정된 때로 정해요.
  distractorsKo: ['회복실에서도 계속 감시할게요.', '계속 체온 값을 적을게요.']
  blank: monitoring ← ['calling', 'monitoring', 'printing', 'opening']
  decoy: on the wall
    decoy@0: on the wall until it stabilizes.
    decoy@1: I'll keep monitoring on the wall it stabilizes.
    decoy@2: I'll keep monitoring until on the wall.
검토 B가 본 옛 값:
  en: I'll keep monitoring until it stabilizes.
  ko: 안정될 때까지 계속 감시할게요.
  chunks: I'll keep monitoring / until it / stabilizes / .
  goal: 2 · tag: 감시 지속 · icon: monitor
  why: keep monitoring은 계속 본다는 틀이에요. until 절이 멈출 때를 안정된 때로 정해요.
  distractorsKo: ['회복실에서도 계속 감시할게요.', '계속 체온 값을 적을게요.']
  blank: monitoring ← ['calling', 'monitoring', 'printing', 'opening']
  decoy: on the wall

### 11.4 — B와 다른 필드: 없음
지금:
  en: Her temperature keeps dropping, so let's escalate now.
  ko: 체온이 계속 떨어져서 지금 강화합시다.
  chunks: Her temperature / keeps dropping / , so let's escalate now / .
  goal: 1 · tag: 즉시 강화 · icon: fire
  why: so 앞에 상황을, 뒤에 제안을 두어 말해요. now가 지금 바로라는 속도를 강조해요.
  distractorsKo: ['체온이 계속 떨어져서 이불을 더 가져옵시다.', '체온은 곡선에서 계속 떨어져요.']
  blank: escalate ← ['resume', 'reorder', 'escalate', 'rest']
  decoy: on the cart
    decoy@0: on the cart keeps dropping, so let's escalate now.
    decoy@1: Her temperature on the cart, so let's escalate now.
    decoy@2: Her temperature keeps dropping on the cart.

### 뉘앙스 11·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-temperature
    - w-trend
    - w-down
    - w-escalate
    cue: '간호사 → 순회간호사: 체온이 내려가는 추세다. 수치를 알리고 가온을 강화하는 중이라고 짧게 말한다.'
    scale:
    - Her temp is a little low, just FYI.
    - Her temp is trending down — I'm escalating warming.
    - Her temp is crashing, drop everything now!
    answerAt: 1
    why: 추세와 취한 조치를 함께 말하면 짧아도 상대가 무엇을 도울지 알아요. '조금 낮아요'는 추세가 빠지고, '떨어지고 있다, 다 멈춰요'는 필요 이상으로 놀라게 해요.
    example: Her temp is trending down — I'm escalating warming.
    exKo: 체온이 내려가는 추세예요 — 가온을 강화하고 있어요.

### 뉘앙스 11·1 context — B와 같음
지금:
    kind: context
    words:
    - w-trend
    - w-temperature
    - w-down
    word: trending
    ko: 추세를 보이는
    scenes:
    - who: 보호자에게
      icon: me
      en: Her core temperature is trending downward and we are escalating thermal support.
      ok: false
      fix: Her temperature is dropping a little, so we're adding more warming.
    - who: 간호사 → 순회간호사
      icon: me
      en: Her temp is trending down — I'm adding warming.
      ok: true
    - who: 마취 기록
      icon: board
      en: Temp trending down; warming measures escalated.
      ok: true
    why: 동료와는 '추세'처럼 짧은 임상어가 빠르고 정확해요. 보호자에게 같은 말을 풀이 없이 하면 차갑고 어렵게 들려요. 보호자에게는 무슨 일이고 무엇을 하는지를 쉬운 말로 전해요.

### 뉘앙스 11·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-temperature
    - w-escalate
    - w-reassess
    - w-stabilize
    who: 간호사 → 순회간호사 · 하강 추세
    icon: me
    before:
    - ''
    - I'll let it ride and recheck at the end of the case.
    - ''
    options:
    - I'll turn the warmer off so it can settle.
    - Let's escalate warming and reassess soon.
    - I'll let it ride and recheck at the end of the case.
    answer: Let's escalate warming and reassess soon.
    notes:
      I'll turn the warmer off so it can settle.: 하강 추세에 가온을 끄면 체온이 더 내려간다.
      Let's escalate warming and reassess soon.: 내려가는 추세에 가온을 강화하고 곧 다시 평가하는 순서다.
      I'll let it ride and recheck at the end of the case.: 수술이 끝날 때까지 두면 하강이 이어져도 아무도 대응하지 않는다.
    why: 내려가는 추세는 두고 보지 않고 가온을 강화하며 다시 평가해요. 가온을 끄거나 수술이 끝날 때까지 미루지 않아요.
    ko: 가온을 강화하고 곧 다시 평가해요

### order 11 — B와 같음
지금:
  ko 하강 추세 4문장 순서 · why 추세를 알리고, 가온을 강화하고, 다시 평가하고, 안정될 때까지 감시하는 순서예요.
  - Her temperature keeps dropping, so I'm flagging it to the team. | 체온이 계속 떨어져서 팀에 알려요 | 보고
  - Along with that, I'm escalating our warming measures. | 그와 함께 가온 조치를 강화하고 있어요 | 강화
  - Let's reassess in ten minutes to see if it worked. | 효과가 있는지 10분 뒤에 다시 평가합시다 | 재평가
  - Either way, I'll keep monitoring it until it stabilizes. | 어느 쪽이든 안정될 때까지 계속 감시할게요 | 감시

## 12. 마취 열재분포 대비 — seed 바뀜, 전부 실음
- persona: Alan Pierce (Anesthesiologist / Male) · mood neutral · 일정을 서두름 · 진행 일정을 알린다 · role colleague
- tagline: We'll be inducing in a few minutes, once the surgeon's here.
- brief: 마취 유도 후 열재분포에 대비해 사전 가온하세요.
- goals: ['마취 후 열재분포를 예상한다', '사전 가온으로 체온 저하를 완화한다']
- keyPhrases: ['Heat redistributes right after induction.', 'Pre-warming reduces that initial drop.', "Let's warm her before we go under."]
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Anesthesiologist / Male · neutral · 생리를 잘 아는 전문가 · 원리를 짚어 설명한다
  - 옛 tagline: Right after induction her temp will drop from redistribution — let's pre-warm to blunt it.

### 12.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Heat redistributes right after induction.
  ko: 유도 직후 열이 재분포돼요.
  chunks: Heat / redistributes / right after induction / .
  goal: 1 · tag: 열 재분포 · icon: fire
  why: Heat redistributes는 열이 몸 안에서 옮겨 간다는 말이에요. right after induction이 일어나는 때를 정해요.
  distractorsKo: ['유도 직후 근육이 이완돼요.', '유도 직후 체온을 같이 봐요.']
  blank: redistributes ← ['returns', 'stabilizes', 'multiplies', 'redistributes']
  decoy: at the bedside
    decoy@0: at the bedside redistributes right after induction.
    decoy@1: Heat at the bedside right after induction.
    decoy@2: Heat redistributes at the bedside.
검토 B가 본 옛 값:
  en: Heat redistributes right after induction.
  ko: 유도 직후 열이 재분포돼요.
  chunks: Heat redistributes / right after / induction / .
  goal: 1 · tag: 열 재분포 · icon: fire
  why: Heat redistributes는 열이 몸 안에서 옮겨 간다는 말이에요. right after induction이 일어나는 때를 정해요.
  distractorsKo: ['유도 직후 근육이 이완돼요.', '유도 직후 체온을 같이 봐요.']
  blank: redistributes ← ['returns', 'stabilizes', 'multiplies', 'redistributes']
  decoy: at the bedside

### 12.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Pre-warming reduces that initial drop.
  ko: 미리 가온하면 그 초기 하강이 줄어요.
  chunks: Pre-warming / reduces / that initial drop / .
  goal: 2 · tag: 사전 가온 효과 · icon: bulb
  why: Pre-warming이 주어로 쓰인 설명문이에요. that initial drop의 that이 앞에서 말한 하강을 가리켜요.
  distractorsKo: ['미리 가온하면 회복실 떨림이 줄어요.', '미리 가온하면 환자도 더 편안해져요.']
  blank: initial ← ['final', 'initial', 'second', 'late']
  decoy: in time
    decoy@0: in time reduces that initial drop.
    decoy@1: Pre-warming in time that initial drop.
    decoy@2: Pre-warming reduces in time.

### 12.2 (keyPhrase) — B와 다른 필드: ko, chunks, decoy, distractorsKo
지금:
  en: Let's warm her before we go under.
  ko: 마취되기 전에 환자를 데웁시다.
  chunks: Let's warm her / before / we go under / .
  goal: 2 · tag: 마취 전 가온 · icon: bulb
  why: Let's warm은 함께 데우자는 제안이에요. before we go under가 마취로 들어가기 전이라는 때를 정해요.
  distractorsKo: ['환자를 데울 준비를 시작합시다.', '마취되기 전에 환자를 눕힙시다.']
  blank: warm ← ['move', 'wheel', 'warm', 'lift']
  decoy: we start charting
    decoy@0: we start charting before we go under.
    decoy@1: Let's warm her we start charting we go under.
    decoy@2: Let's warm her before we start charting.
검토 B가 본 옛 값:
  en: Let's warm her before we go under.
  ko: 마취되기 전에 그녀를 데웁시다.
  chunks: Let's warm her / before we / go under / .
  goal: 2 · tag: 마취 전 가온 · icon: bulb
  why: Let's warm은 함께 데우자는 제안이에요. before we go under가 마취로 들어가기 전이라는 때를 정해요.
  distractorsKo: ['그녀를 데울 준비를 시작합시다.', '마취되기 전에 그녀를 눕힙시다.']
  blank: warm ← ['move', 'wheel', 'warm', 'lift']
  decoy: near the head

### 12.3 — B와 다른 필드: 없음
지금:
  en: Her temperature often drops right after we induce her.
  ko: 마취를 유도한 직후 체온이 자주 떨어져요.
  chunks: Her temperature / often drops / right after / we induce her / .
  goal: 1 · tag: 열 하강 · icon: chartup
  why: often이 자주 생기는 일임을 알려요. right after we induce her가 때를 말해요.
  distractorsKo: ['마취를 유도한 직후 혈압이 자주 떨어져요.', '마취를 유도한 직후 체온을 자주 재요.']
  blank: induce ← ['extubate', 'bill', 'paint', 'induce']
  decoy: at once
    decoy@0: at once often drops right after we induce her.
    decoy@1: Her temperature at once right after we induce her.
    decoy@2: Her temperature often drops at once we induce her.
    decoy@3: Her temperature often drops right after at once.

### 12.4 — B와 다른 필드: 없음
지금:
  en: Let's pre-warm early to reduce that initial drop.
  ko: 그 초기 하강을 줄이려면 일찍부터 미리 가온합시다.
  chunks: Let's pre-warm / early / to reduce / that initial drop / .
  goal: 2 · tag: 목적 설명 · icon: bulb
  why: to reduce는 하는 목적을 밝히는 구예요. early가 일찍 시작해야 효과가 있다는 점을 알려요.
  distractorsKo: ['그 초기 하강을 보려면 일찍부터 측정을 시작합시다.', '그 초기 하강을 줄이려면 일찍부터 쓸 가온 이불을 펴 둡시다.']
  blank: reduce ← ['reduce', 'measure', 'predict', 'time']
  decoy: in the case
    decoy@0: in the case early to reduce that initial drop.
    decoy@1: Let's pre-warm in the case to reduce that initial drop.
    decoy@2: Let's pre-warm early in the case that initial drop.
    decoy@3: Let's pre-warm early to reduce in the case.

### 뉘앙스 12·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-warm
    - w-induction
    - w-redistribute
    cue: '간호사 → 마취과 의사: 마취 유도가 곧 시작된다. 사전 가온은 간호사가 맡은 일이니, 지금 시작한다고 알린다.'
    scale:
    - Would it be okay to warm her before induction?
    - Can we hold a moment and pre-warm her first?
    - I'm starting her pre-warming now, before induction.
    answerAt: 2
    why: 사전 가온은 가온 장비를 다루는 간호사의 일이니 시작한다고 알리면 돼요. 유도 시점을 정하거나 멈추는 것은 마취과의 판단이라 간호사가 청하는 말보다 하겠다는 말로 알려요.
    example: I'm starting her pre-warming now, before induction.
    exKo: 유도 전에 지금 사전 가온을 시작할게요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-warm
    - w-induction
    - w-redistribute
    cue: '간호사 → 마취과 의사: 마취 유도가 곧 시작된다. 사전 가온은 간호사가 맡은 일이니, 지금 시작한다고 알린다.'
    scale:
    - Would it be okay to warm her before induction?
    - Can we hold a moment and pre-warm her first?
    - I'm starting her pre-warming now, before induction.
    answerAt: 2
    why: 사전 가온은 가온 장비를 다루는 간호사의 일이니 시작한다고 알리면 돼요. 유도 시점을 정하거나 멈추는 것은 마취과의 판단이라 간호사가 청하는 말보다 하겠다는 말로 알려요.
    example: I'm starting her pre-warming now, before induction.
    exKo: 유도 전에 지금 그녀의 사전 가온을 시작할게요.

### 뉘앙스 12·1 context — B와 다름
지금:
    kind: context
    words:
    - w-induction
    - w-warm
    word: induction
    ko: 마취 유도
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: I'll have her pre-warmed before induction.
      ok: true
    - who: 마취 기록
      icon: board
      en: Pre-warming completed prior to induction.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Heat redistributes after induction, so we pre-warm to blunt the initial drop.
      ok: false
      fix: We'll warm you first, because the medicine that puts you to sleep can make your body lose heat.
    why: 마취과와는 '유도' 같은 임상어로 짧게 말해도 정확해요. 환자에게 같은 말을 풀이 없이 하면 열이 어떻게 재분포되는지 알 수 없어요. 환자에게는 몸이 어떻게 느끼는지를 쉬운 말로 전해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-induction
    - w-warm
    word: induction
    ko: 마취 유도
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: I'll have her pre-warmed before induction.
      ok: true
    - who: 마취 기록
      icon: board
      en: Pre-warming completed prior to induction.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Heat redistributes after induction, so we pre-warm to blunt the initial drop.
      ok: false
      fix: We'll warm you first, because getting sleepy can make you feel chilled.
    why: 마취과와는 '유도' 같은 임상어로 짧게 말해도 정확해요. 환자에게 같은 말을 풀이 없이 하면 열이 어떻게 재분포되는지 알 수 없어요. 환자에게는 몸이 어떻게 느끼는지를 쉬운 말로 전해요.

### 뉘앙스 12·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-warm
    - w-induction
    - w-redistribute
    - w-initial
    who: 간호사 → 마취과 의사 · 사전 가온
    icon: me
    before:
    - ''
    - We can warm her after induction once she's asleep.
    - ''
    options:
    - I'll start warming her now, before induction.
    - We can warm her after induction once she's asleep.
    - I'll warm her only if the monitor shows a drop.
    answer: I'll start warming her now, before induction.
    notes:
      I'll start warming her now, before induction.: 유도 전에 시작해 유도 직후의 열 재분포로 생기는 하강을 줄인다.
      We can warm her after induction once she's asleep.: 유도 직후에 열이 재분포되어 떨어지는데 그 전에 준비하지 못한다.
      I'll warm her only if the monitor shows a drop.: 하강이 보인 뒤에는 이미 열이 빠졌으니 시작이 늦다.
    why: 유도 직후에는 몸속 열이 바깥쪽으로 옮겨 가요. 그래서 가온을 유도 전부터 시작해 두면 처음의 하강이 줄어요.
    ko: 유도 전에 지금 가온을 시작할게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-warm
    - w-induction
    - w-redistribute
    - w-initial
    who: 간호사 → 마취과 의사 · 사전 가온
    icon: me
    before:
    - ''
    - We can warm her after induction once she's asleep.
    - ''
    options:
    - I'll start warming her now, before induction.
    - We can warm her after induction once she's asleep.
    - I'll warm her only if the monitor shows a drop.
    answer: I'll start warming her now, before induction.
    notes:
      I'll start warming her now, before induction.: 유도 전에 시작해 유도 직후의 열 재분포로 생기는 하강을 줄인다.
      We can warm her after induction once she's asleep.: 유도 직후에 열이 재분포되어 떨어지는데 그 전에 준비하지 못한다.
      I'll warm her only if the monitor shows a drop.: 하강이 보인 뒤에는 이미 열이 빠졌으니 시작이 늦다.
    why: 유도 직후에는 몸속 열이 바깥쪽으로 옮겨 가요. 그래서 가온을 유도 전부터 시작해 두면 처음의 하강이 줄어요.
    ko: 유도 전에 지금 그녀를 데우기 시작해요

### order 12 — B와 같음
지금:
  ko 열 재분포 4문장 순서 · why 원인을 말하고, 효과를 말하고, 마취 전 가온을 제안하고, 마취 뒤 다시 확인하는 순서예요. 줄마다 앞 줄을 가리키는 말이 이어져요.
  - Heat redistributes right after induction. | 유도 직후 열이 재분포돼요 | 원인
  - Pre-warming reduces that initial drop. | 미리 가온하면 그 초기 하강이 줄어요 | 효과
  - Since it helps, let's warm her before we go under. | 도움이 되니 마취되기 전에 데웁시다 | 가온
  - Once she's under, I'll check her temperature again. | 마취되면 체온을 다시 확인할게요 | 재확인

## 13. 개복 노출 열손실 — seed 바뀜, 전부 실음
- persona: Rebecca Stone (Circulating RN / Female) · mood neutral · 상황 인지가 빠름 · 진행 상황을 전한다 · role colleague
- tagline: Sounds like they'll have the abdomen open for a while yet.
- brief: 개복으로 인한 열손실을 줄이도록 노출을 관리하세요.
- goals: ['개복으로 인한 열손실을 인지한다', '노출을 관리해 체온을 보존한다']
- keyPhrases: ['The open abdomen is a major source of heat loss.', "Let's cover exposed areas and warm the room.", "I'll keep the forced-air warmer maximized."]
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Female · neutral · 상황 인지가 빠름 · 대책을 제안한다
  - 옛 tagline: With the abdomen open this long, she's losing a lot of heat — let's cover and warm what we can.

### 13.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The open abdomen is a major source of heat loss.
  ko: 열린 복부는 열손실의 주요 원인이에요.
  chunks: The open abdomen / is / a major source / of heat loss / .
  goal: 1 · tag: 열손실 원인 · icon: faceWorried
  why: The open abdomen이 주어로 원인을 짚어요. a major source는 큰 원인이라는 뜻의 명사구예요.
  distractorsKo: ['열린 복부는 수분 손실의 주요 원인이에요.', '열린 복부는 드레이프로 둘러싸여요.']
  blank: major ← ['minor', 'major', 'slight', 'trivial']
  decoy: in the case
    decoy@0: in the case is a major source of heat loss.
    decoy@1: The open abdomen in the case a major source of heat loss.
    decoy@2: The open abdomen is in the case of heat loss.
    decoy@3: The open abdomen is a major source in the case.

### 13.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's cover exposed areas and warm the room.
  ko: 노출된 부위를 덮고 실내를 데웁시다.
  chunks: Let's cover exposed areas / and warm / the room / .
  goal: 2 · tag: 덮고 데우기 · icon: bandage
  why: cover와 warm을 and로 묶어 두 조치를 한 번에 말해요. exposed가 덮을 대상을 좁혀요.
  distractorsKo: ['따뜻한 이불을 두 장 챙깁시다.', '노출된 부위를 덮고 실내 문을 닫읍시다.']
  blank: cover ← ['cover', 'mark', 'clean', 'tag']
  decoy: from above
    decoy@0: from above and warm the room.
    decoy@1: Let's cover exposed areas from above the room.
    decoy@2: Let's cover exposed areas and warm from above.

### 13.2 (keyPhrase) — B와 다른 필드: ko, tag, distractorsKo
지금:
  en: I'll keep the forced-air warmer maximized.
  ko: 강제 온풍식 가온기를 최대로 가동해 둘게요.
  chunks: I'll keep / the forced-air warmer / maximized / .
  goal: 2 · tag: 가온기 최대 · icon: gear
  why: keep…maximized는 최대 상태로 둔다는 틀이에요. 세부 설정은 제조사 사용 설명과 기관 정책을 따라요.
  distractorsKo: ['가온기를 최대로 가동할 연결선을 이어 둘게요.', '상체에도 온풍 덮개를 한 장 씌워 둘게요.']
  blank: warmer ← ['timer', 'pump', 'warmer', 'filter']
  decoy: well labeled
    decoy@0: well labeled the forced-air warmer maximized.
    decoy@1: I'll keep well labeled maximized.
    decoy@2: I'll keep the forced-air warmer well labeled.
검토 B가 본 옛 값:
  en: I'll keep the forced-air warmer maximized.
  ko: 강제 온풍식 온풍기를 최대로 가동해 둘게요.
  chunks: I'll keep / the forced-air warmer / maximized / .
  goal: 2 · tag: 온풍기 최대 · icon: gear
  why: keep…maximized는 최대 상태로 둔다는 틀이에요. 세부 설정은 제조사 사용 설명과 기관 정책을 따라요.
  distractorsKo: ['온풍기를 최대로 가동할 연결선을 이어 둘게요.', '상체에도 온풍 덮개를 한 장 씌워 둘게요.']
  blank: warmer ← ['timer', 'pump', 'warmer', 'filter']
  decoy: well labeled

### 13.3 — B와 다른 필드: 없음
지금:
  en: The open abdomen loses heat fast.
  ko: 열린 복부는 열을 빠르게 잃어요.
  chunks: The open abdomen / loses heat / fast / .
  goal: 1 · tag: 열손실 설명 · icon: faceWorried
  why: loses heat fast가 결과를 짧게 말해요. 앞 문장과 달리 원인 명사구 없이 상태를 보고해요.
  distractorsKo: ['열린 복부는 장이 빠르게 말라요.', '열린 복부는 침대 위쪽이에요.']
  blank: abdomen ← ['leg', 'arm', 'hand', 'abdomen']
  decoy: The light handle
    decoy@0: The light handle loses heat fast.
    decoy@1: The open abdomen The light handle fast.
    decoy@2: The open abdomen loses heat The light handle.

### 13.4 — B와 다른 필드: 없음
지금:
  en: Let's cover every area we can while it's open.
  ko: 열려 있는 동안 가능한 모든 부위를 덮읍시다.
  chunks: Let's cover / every area / we can / while it's open / .
  goal: 2 · tag: 가능한 한 덮기 · icon: bandage
  why: every area we can이 할 수 있는 범위를 모두 쓰자는 말이에요. while it's open이 기간을 정해요.
  distractorsKo: ['열려 있는 동안에는 수분도 많이 잃어요.', '가능한 모든 부위를 가릴 천을 마련합시다.']
  blank: open ← ['closed', 'clean', 'empty', 'open']
  decoy: at the table
    decoy@0: at the table every area we can while it's open.
    decoy@1: Let's cover at the table we can while it's open.
    decoy@2: Let's cover every area at the table while it's open.
    decoy@3: Let's cover every area we can at the table.

### 뉘앙스 13·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-cover
    - w-exposed
    - w-area
    cue: '간호사 → 순회간호사: 복부가 열려 있는 동안이다. 수술팀이 일하는 중이라 흐름을 끊지 않고 덮을 수 있는 곳을 가볍게 제안한다.'
    scale:
    - Can we cover what's not needed?
    - We need to cover her up right now.
    - Cover everything now or she'll keep losing heat.
    answerAt: 0
    why: 수술팀이 일하는 중에는 '필요 없는 곳을 덮을 수 있을까요?'가 흐름을 끊지 않아요. 열린 복부는 열이 빠지는 주된 곳이라, 수술에 필요하지 않은 곳은 덮어 둬요. 지금 당장 덮어야 한다고 몰아붙이면 수술팀의 흐름을 끊어요.
    example: Can we cover what's not needed?
    exKo: 필요 없는 곳은 덮을 수 있을까요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-cover
    - w-exposed
    - w-area
    cue: '간호사 → 순회간호사: 복부가 열려 있는 동안이다. 수술팀이 일하는 중이라 흐름을 끊지 않고 덮을 수 있는 곳을 가볍게 제안한다.'
    scale:
    - Can we cover what's not needed?
    - Let's cover every area we can, right now.
    - Cover everything now or she'll keep losing heat.
    answerAt: 0
    why: 수술팀이 일하는 중에는 '필요 없는 곳을 덮을 수 있을까요?'가 흐름을 끊지 않아요. 열린 복부는 열이 빠지는 주된 곳이라, 수술에 필요하지 않은 곳은 덮어 둬요.
    example: Can we cover what's not needed?
    exKo: 필요 없는 곳은 덮을 수 있을까요?

### 뉘앙스 13·1 context — B와 같음
지금:
    kind: context
    words:
    - w-exposed
    - w-cover
    word: exposed
    ko: 노출된
    scenes:
    - who: 간호사 → 순회간호사
      icon: me
      en: Let's cover the exposed areas we can.
      ok: true
    - who: 보호자에게
      icon: me
      en: Her exposed abdominal contents drive evaporative and convective heat loss.
      ok: false
      fix: Her belly is open for the surgery, so we're covering and warming her to keep her from getting cold.
    - who: 수술 기록
      icon: board
      en: Exposed areas covered; forced-air warmer on.
      ok: true
    why: 동료와는 부위를 정확히 짚어 말해도 돼요. 보호자에게 같은 말을 풀이 없이 하면 무섭게만 들려요. 보호자에게는 왜 덮고 데우는지를 쉬운 말로 전해요.

### 뉘앙스 13·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-cover
    - w-abdomen
    - w-area
    - w-maximize
    who: 간호사 → 순회간호사 · 개복 열손실
    icon: me
    before:
    - ''
    - The abdomen is open, so there's nothing left to cover.
    - ''
    options:
    - I'll set the warmer as high as it goes and leave it.
    - The abdomen is open, so there's nothing left to cover.
    - Let's cover every area we can and keep the warmer on.
    answer: Let's cover every area we can and keep the warmer on.
    notes:
      I'll set the warmer as high as it goes and leave it.: 설정은 제조사 사용 설명과 기관 정책을 따라야 하고 설정 뒤에도 확인한다.
      The abdomen is open, so there's nothing left to cover.: 복부 말고도 덮을 곳이 있는데 이미 끝났다고 여긴다.
      Let's cover every area we can and keep the warmer on.: 덮을 수 있는 곳을 덮고 가온도 이어 열손실을 줄인다.
    why: 열린 복부로는 열이 많이 빠져요. 복부 밖에서 덮을 수 있는 곳은 덮고, 가온기는 사용 설명대로 설정하고 확인해요.
    ko: 덮을 수 있는 곳을 모두 덮고 가온기를 켜 둬요

### order 13 — B와 다름
지금:
  ko 개복 열손실 4문장 순서 · why 원인을 말하고, 덮고, 덮은 채 가온기를 최대로 가동하고, 가동하는 동안 덮개 아래 피부를 계속 확인하는 순서예요.
  - The open abdomen is a major source of heat loss. | 열린 복부는 열손실의 큰 원인이에요 | 원인
  - Let's cover every area we can while it's open. | 열려 있는 동안 가능한 모든 부위를 덮읍시다 | 덮기
  - With that covered, I'll keep the forced-air warmer maximized. | 그렇게 덮은 채 가온기를 최대로 가동할게요 | 온풍
  - While it runs, we'll keep checking her skin under that cover. | 그게 도는 동안 덮개 아래 피부를 계속 확인할게요 | 확인
검토 B가 본 옛 order:
  ko 개복 열손실 4문장 순서 · why 원인을 말하고, 덮고, 덮은 채 온풍기를 최대로 가동하고, 가동하는 동안 덮개 아래 피부를 계속 확인하는 순서예요.
  - The open abdomen is a major source of heat loss. | 열린 복부는 열손실의 큰 원인이에요 | 원인
  - Let's cover every area we can while it's open. | 열려 있는 동안 가능한 모든 부위를 덮읍시다 | 덮기
  - With that covered, I'll keep the forced-air warmer maximized. | 그렇게 덮은 채 온풍기를 최대로 가동할게요 | 온풍
  - While it runs, we'll keep checking her skin under that cover. | 그게 도는 동안 덮개 아래 피부를 계속 확인할게요 | 확인

## 14. 목표 정상체온 유지 — seed 바뀜, 전부 실음
- persona: Michelle Ward (Circulating RN / Female) · mood neutral · 꼼꼼히 확인함 · 확인을 청한다 · role colleague
- tagline: Before we start — what's our temp target for her today?
- brief: 목표 정상체온을 설정하고 수술 내내 유지하세요.
- goals: ['정상체온 목표를 설정한다', '수술 내내 목표 체온을 유지한다']
- keyPhrases: ['Our target is to keep her above 36 degrees.', 'Normothermia lowers infection and bleeding risk.', "Let's maintain active warming to hit that goal."]
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Female · neutral · 목표 지향적 · 기준을 명확히 말한다
  - 옛 tagline: Let's keep her above 36 degrees the whole case — that's our normothermia target.

### 14.0 (keyPhrase) — B와 다른 필드: chunks, why
지금:
  en: Our target is to keep her above 36 degrees.
  ko: 우리 목표는 36도 위로 유지하는 거예요.
  chunks: Our target / is / to keep her / above 36 degrees / .
  goal: 1 · tag: 목표 체온 · icon: star
  why: Our target is to…로 팀의 목표를 한 문장으로 말해요. above가 아래로 내려가지 않게 하는 하한선이에요. 36도는 섭씨 기준이에요.
  distractorsKo: ['우리 목표 36도는 보드에 적어 둬요.', '우리 목표 36도는 환자마다 같아요.']
  blank: target ← ['score', 'bill', 'target', 'ticket']
  decoy: on the board
    decoy@0: on the board is to keep her above 36 degrees.
    decoy@1: Our target on the board to keep her above 36 degrees.
    decoy@2: Our target is on the board above 36 degrees.
    decoy@3: Our target is to keep her on the board.
검토 B가 본 옛 값:
  en: Our target is to keep her above 36 degrees.
  ko: 우리 목표는 36도 위로 유지하는 거예요.
  chunks: Our target / is to keep her / above / 36 degrees / .
  goal: 1 · tag: 목표 체온 · icon: star
  why: Our target is to…로 팀의 목표를 한 문장으로 말해요. above가 아래로 내려가지 않게 하는 하한선이에요.
  distractorsKo: ['우리 목표 36도는 보드에 적어 둬요.', '우리 목표 36도는 환자마다 같아요.']
  blank: target ← ['score', 'bill', 'target', 'ticket']
  decoy: on the board

### 14.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Normothermia lowers infection and bleeding risk.
  ko: 정상체온은 감염과 출혈 위험을 낮춰요.
  chunks: Normothermia / lowers / infection and bleeding risk / .
  goal: 2 · tag: 효과 설명 · icon: shield
  why: Normothermia가 주어라 정상체온의 이점을 말해요. infection and bleeding risk로 두 가지 위험을 묶어요.
  distractorsKo: ['정상체온은 보통 마취 서류에 적어요.', '정상체온은 회복실 머무는 시간을 줄여요.']
  blank: infection ← ['allergy', 'infection', 'anxiety', 'stroke']
  decoy: infection for adults
    decoy@0: infection for adults lowers infection and bleeding risk.
    decoy@1: Normothermia infection for adults infection and bleeding risk.
    decoy@2: Normothermia lowers infection for adults.
검토 B가 본 옛 값:
  en: Normothermia lowers infection and bleeding risk.
  ko: 정상체온은 감염과 출혈 위험을 낮춰요.
  chunks: Normothermia lowers / infection / and bleeding risk / .
  goal: 2 · tag: 효과 설명 · icon: shield
  why: Normothermia가 주어라 정상체온의 이점을 말해요. infection and bleeding risk로 두 가지 위험을 묶어요.
  distractorsKo: ['정상체온은 보통 마취 서류에 적어요.', '정상체온은 회복실 머무는 시간을 줄여요.']
  blank: infection ← ['allergy', 'infection', 'anxiety', 'stroke']
  decoy: for adults

### 14.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's maintain active warming to hit that goal.
  ko: 그 목표를 위해 능동 가온을 유지합시다.
  chunks: Let's maintain / active warming / to hit that goal / .
  goal: 2 · tag: 가온 유지 · icon: gear
  why: Let's maintain은 함께 이어 가자는 제안이에요. to hit that goal이 목적을 밝혀요.
  distractorsKo: ['그 목표를 위해 가온기 필터를 점검합시다.', '그 목표를 위해 가온 스위치를 살핍시다.']
  blank: goal ← ['goal', 'price', 'deadline', 'reward']
  decoy: as planned
    decoy@0: as planned active warming to hit that goal.
    decoy@1: Let's maintain as planned to hit that goal.
    decoy@2: Let's maintain active warming as planned.

### 14.3 — B와 다른 필드: 없음
지금:
  en: Let's set a target above 36 degrees for every case.
  ko: 모든 수술마다 36도 위로 목표를 설정합시다.
  chunks: Let's set / a target / above 36 degrees / for every case / .
  goal: 1 · tag: 모든 수술 · icon: star
  why: Let's set은 함께 정하자는 제안이에요. for every case가 예외 없이 적용된다는 범위예요.
  distractorsKo: ['모든 수술마다 36도 위로 목표를 써 둡시다.', '36도 위로 목표를 칠판에 적읍시다.']
  blank: set ← ['print', 'post', 'file', 'set']
  decoy: in advance
    decoy@0: in advance a target above 36 degrees for every case.
    decoy@1: Let's set in advance above 36 degrees for every case.
    decoy@2: Let's set a target in advance for every case.
    decoy@3: Let's set a target above 36 degrees in advance.

### 14.4 — B와 다른 필드: 없음
지금:
  en: Staying normothermic lowers her risk of bleeding.
  ko: 정상체온을 유지하면 출혈 위험이 낮아져요.
  chunks: Staying normothermic / lowers her risk / of bleeding / .
  goal: 2 · tag: 출혈 위험 · icon: shield
  why: Staying normothermic이 동명사 주어로 유지 자체를 말해요. lowers her risk로 효과를 알려요.
  distractorsKo: ['정상체온 유지는 입실 전부터 시작돼요.', '정상체온을 유지하면 심장 합병증 위험이 낮아져요.']
  blank: bleeding ← ['bleeding', 'dehydration', 'fatigue', 'pain']
  decoy: for her
    decoy@0: for her lowers her risk of bleeding.
    decoy@1: Staying normothermic for her of bleeding.
    decoy@2: Staying normothermic lowers her risk for her.

### 뉘앙스 14·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-target
    - w-keep
    - w-normothermia
    cue: '간호사 → 순회간호사: 수술 시작 전, 팀과 체온 목표를 공유한다. 목표를 분명히 말하되 팀을 몰아붙이지 않는다.'
    scale:
    - Maybe we should try to keep her warm?
    - Let's aim to keep her normothermic the whole case.
    - Any dip below target gets fixed on the spot.
    answerAt: 1
    why: 목표를 '정상체온을 수술 내내'처럼 분명히 말하면 팀이 같은 기준을 봐요. '따뜻하게 해 볼까요'는 기준이 남지 않고, 벗어나는 즉시 처리한다는 말은 팀을 몰아붙여요. 목표 값은 기관 정책을 따라요.
    example: Let's aim to keep her normothermic the whole case.
    exKo: 수술 내내 정상체온을 유지하는 걸 목표로 합시다.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-target
    - w-keep
    - w-normothermia
    cue: '간호사 → 순회간호사: 수술 시작 전, 팀과 체온 목표를 공유한다. 목표를 분명히 말하되 팀을 몰아붙이지 않는다.'
    scale:
    - Maybe we should try to keep her warm?
    - Let's aim to keep her normothermic all case.
    - Any dip below target gets fixed on the spot.
    answerAt: 1
    why: 목표를 '정상체온을 수술 내내'처럼 분명히 말하면 팀이 같은 기준을 봐요. '따뜻하게 해 볼까요'는 기준이 남지 않고, 벗어나는 즉시 처리한다는 말은 팀을 몰아붙여요. 목표 값은 기관 정책을 따라요.
    example: Let's aim to keep her normothermic all case.
    exKo: 수술 내내 정상체온을 유지하는 걸 목표로 합시다.

### 뉘앙스 14·1 context — B와 같음
지금:
    kind: context
    words:
    - w-target
    word: target
    ko: 목표치
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: Your temperature target is to remain above the hypothermia threshold throughout.
      ok: false
      fix: We'll work to keep you warm throughout surgery.
    - who: 간호사 → 순회간호사
      icon: me
      en: Our temperature target is the same for every case.
      ok: true
    - who: 마취 기록
      icon: board
      en: Temperature target set; normothermia maintained.
      ok: true
    why: 동료와는 '목표치'를 한 줄로 말해도 통해요. 환자에게 같은 말을 풀이 없이 하면 기준이 무엇인지 알 수 없어요. 환자에게는 우리가 무엇을 하려는지를 쉬운 말로 알려요.

### 뉘앙스 14·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-target
    - w-keep
    - w-normothermia
    - w-hit
    who: 간호사 → 순회간호사 · 체온 목표
    icon: me
    before:
    - ''
    - A little drop is fine; we'll aim for normal later.
    - ''
    options:
    - A little drop is fine; we'll aim for normal later.
    - Let's set the target now and keep warming the whole case.
    - I'll pick a target on my own and chart it.
    answer: Let's set the target now and keep warming the whole case.
    notes:
      A little drop is fine; we'll aim for normal later.: 내려가도 괜찮다고 하면 하강을 일찍 알아채는 일이 늦어진다.
      Let's set the target now and keep warming the whole case.: 목표를 먼저 정하고 가온을 끊지 않아 수술 내내 같은 기준을 본다.
      I'll pick a target on my own and chart it.: 목표는 팀과 기관 정책에 맞춰 정하지 혼자 정하지 않는다.
    why: 목표는 시작 전에 팀이 함께 정해야 같은 기준을 봐요. 조금 떨어져도 된다고 두지 않고, 가온은 수술 내내 이어 가요.
    ko: 지금 목표를 정하고 수술 내내 가온해요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-target
    - w-keep
    - w-normothermia
    - w-hit
    who: 간호사 → 순회간호사 · 체온 목표
    icon: me
    before:
    - ''
    - A little drop is fine; we'll aim for normal later.
    - ''
    options:
    - A little drop is fine; we'll aim for normal later.
    - Let's set the target now and keep warming all case.
    - I'll pick a target on my own and chart it.
    answer: Let's set the target now and keep warming all case.
    notes:
      A little drop is fine; we'll aim for normal later.: 내려가도 괜찮다고 하면 하강을 일찍 알아채는 일이 늦어진다.
      Let's set the target now and keep warming all case.: 목표를 먼저 정하고 가온을 끊지 않아 수술 내내 같은 기준을 본다.
      I'll pick a target on my own and chart it.: 목표는 팀과 기관 정책에 맞춰 정하지 혼자 정하지 않는다.
    why: 목표는 시작 전에 팀이 함께 정해야 같은 기준을 봐요. 조금 떨어져도 된다고 두지 않고, 가온은 수술 내내 이어 가요.
    ko: 지금 목표를 정하고 수술 내내 가온해요

### order 14 — B와 같음
지금:
  ko 목표 체온 4문장 순서 · why 이유를 먼저 말하고, 그래서 목표를 정하고, 그 목표를 위해 가온을 유지하고, 켜져 있는 동안 체온으로 확인하는 순서예요.
  - Normothermia lowers infection and bleeding risk. | 정상체온은 감염과 출혈 위험을 낮춰요 | 이유
  - So let's set a target above 36 degrees for every case. | 그러니 모든 수술에 36도 위 목표를 정합시다 | 목표
  - To hit that goal, let's maintain active warming. | 그 목표를 위해 능동 가온을 유지합시다 | 가온
  - While it's on, I'll watch her temperature so she stays above 36. | 켜져 있는 동안 36도 위에 머무는지 체온을 볼게요 | 확인

## 15. 중증 저체온 응고장애 — seed 바뀜, 전부 실음
- persona: Jason Webb (Anesthesiologist / Male) · mood worried · 위기 인지가 빠름 · 긴박하게 상황을 공유한다 · role colleague
- tagline: Her temp's down to 33 on my monitor — how's the field looking?
- brief: 중증 저체온으로 인한 응고장애를 인지하고 재가온을 강화하세요.
- goals: ['저체온성 응고장애를 인지한다', '적극적 재가온으로 응고 기능을 회복시킨다']
- keyPhrases: ['Her hypothermia may be impairing coagulation.', "Let's aggressively rewarm and warm all products.", "I'll alert the team about the bleeding risk."]
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: Anesthesiologist / Male · worried · 위기 인지가 빠름 · 긴박하게 상황을 공유한다
  - 옛 tagline: She's at 33 degrees and starting to ooze everywhere — hypothermia's hitting her coagulation.
  - 옛 keyPhrases: ['Her hypothermia is impairing coagulation.', "Let's aggressively rewarm and warm all products.", "I'll alert the team about the bleeding risk."]

### 15.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: Her hypothermia may be impairing coagulation.
  ko: 저체온 때문에 응고가 잘 안 되는 것일 수 있어요.
  chunks: Her hypothermia / may be impairing / coagulation / .
  goal: 1 · tag: 원인 가능성 · icon: faceWorried
  why: Her hypothermia를 주어로 의심되는 원인을 먼저 짚되, may be impairing으로 단정하지 않고 가능성으로 말해요. 출혈의 원인 판단은 의사가 해요.
  distractorsKo: ['저체온 때문에 약 대사가 늦어지는 것일 수 있어요.', '저체온은 상처가 아무는 속도도 늦춰요.']
  blank: coagulation ← ['digestion', 'coagulation', 'vision', 'hearing']
  decoy: the suction
    decoy@0: the suction may be impairing coagulation.
    decoy@1: Her hypothermia the suction coagulation.
    decoy@2: Her hypothermia may be impairing the suction.
검토 B가 본 옛 값:
  en: Her hypothermia is impairing coagulation.
  ko: 저체온증이 응고를 손상시키고 있어요.
  chunks: Her hypothermia / is impairing / coagulation / .
  goal: 1 · tag: 원인 설명 · icon: faceWorried
  why: Her hypothermia를 주어로 세워 원인을 먼저 짚어요. is impairing이 지금 진행 중인 손상이라는 진행형이에요. 응고장애의 원인 단정은 의사 판단이 앞서요.
  distractorsKo: ['저체온증이 약물 대사를 늦추고 있어요.', '저체온증이 작업 시간에 영향을 줘요.']
  blank: coagulation ← ['digestion', 'coagulation', 'vision', 'hearing']
  decoy: in the field

### 15.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's aggressively rewarm and warm all products.
  ko: 적극적으로 재가온하고 모든 제제를 데웁시다.
  chunks: Let's aggressively rewarm / and warm / all products / .
  goal: 2 · tag: 재가온 · icon: fire
  why: aggressively가 재가온의 강도를 높여요. 장비 적용과 조절은 제조사 사용 설명과 기관 정책을 따르고, 혈액제제는 의사의 판단을 따라요.
  distractorsKo: ['적극적으로 재가온하는 동안 출혈량을 자주 봅시다.', '적극적 재가온에는 장치가 여러 대 필요해요.']
  blank: rewarm ← ['rename', 'repaint', 'rewarm', 'retype']
  decoy: in parallel
    decoy@0: in parallel and warm all products.
    decoy@1: Let's aggressively rewarm in parallel all products.
    decoy@2: Let's aggressively rewarm and warm in parallel.

### 15.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll alert the team about the bleeding risk.
  ko: 출혈 위험을 팀에 알릴게요.
  chunks: I'll alert / the team / about the bleeding risk / .
  goal: 2 · tag: 즉시 알림 · icon: bell
  why: I'll alert는 내가 알리겠다는 말이에요. about 뒤에 무엇을 알리는지를 붙여 팀이 위험을 바로 알게 해요.
  distractorsKo: ['출혈 위험을 알린 뒤 기록할게요.', '출혈 위험이 올라갔어요.']
  blank: team ← ['ceiling', 'printer', 'team', 'lobby']
  decoy: in the room
    decoy@0: in the room the team about the bleeding risk.
    decoy@1: I'll alert in the room about the bleeding risk.
    decoy@2: I'll alert the team in the room.

### 15.3 — B와 다른 필드: 없음
지금:
  en: Her coagulation is worse now that she's cold.
  ko: 체온이 떨어져서 응고 기능이 더 나빠졌어요.
  chunks: Her coagulation / is worse / now that she's cold / .
  goal: 1 · tag: 상태 보고 · icon: faceWorried
  why: now that 절이 변화의 이유를 짧게 붙여요. worse가 지금 상태가 나빠졌다는 결과를 알려요.
  distractorsKo: ['체온이 떨어져서 맥박도 느려졌어요.', '체온이 떨어져서 출혈이 더 늘었어요.']
  blank: cold ← ['tired', 'cold', 'dry', 'asleep']
  decoy: since noon
    decoy@0: since noon is worse now that she's cold.
    decoy@1: Her coagulation since noon now that she's cold.
    decoy@2: Her coagulation is worse since noon.

### 15.4 — B와 다른 필드: 없음
지금:
  en: Let's warm all the blood products aggressively.
  ko: 모든 혈액 제제를 적극적으로 데웁시다.
  chunks: Let's warm all / the blood products / aggressively / .
  goal: 2 · tag: 혈액 가온 · icon: fire
  why: Let's warm all은 빠짐없이 데우자는 제안이에요. aggressively를 문장 끝에 붙여 강도를 강조해요.
  distractorsKo: ['모든 혈액 제제를 데우면서 양을 기록합시다.', '모든 혈액 제제는 라벨이 붙어요.']
  blank: blood ← ['tubing', 'glove', 'syringe', 'blood']
  decoy: by itself
    decoy@0: by itself the blood products aggressively.
    decoy@1: Let's warm all by itself aggressively.
    decoy@2: Let's warm all the blood products by itself.

### 뉘앙스 15·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-bleed
    - w-coagulation
    - w-alert
    cue: '간호사 → 마취과 의사: 체온이 낮은 환자에게서 출혈이 번지고 있다. 마취과 의사에게 바로 알린다.'
    scale:
    - Her bleeding might be getting a bit worse.
    - Her bleeding seems to be getting worse.
    - She's bleeding more and she's cold — please look now.
    answerAt: 2
    why: 출혈이 번지는 것을 마취과 의사에게 알릴 때는 막연한 '조금'보다 보인 사실과 함께 와 달라는 요청이 분명해요. 원인을 단정하지 않고 본 것을 말하면 돼요. 혈액제제와 약은 마취과가 정해요.
    example: She's bleeding more and she's cold — please look now.
    exKo: 출혈이 늘고 있고 체온도 낮아요 — 지금 봐 주세요.

### 뉘앙스 15·1 context — B와 같음
지금:
    kind: context
    words:
    - w-cold
    - w-coagulation
    word: cold
    ko: 차가운
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: She's cold and still oozing — I'm warming everything.
      ok: true
    - who: 마취 기록
      icon: board
      en: Patient cold with diffuse oozing; warming escalated, anesthesia notified.
      ok: true
    - who: 보호자에게
      icon: me
      en: She's cold, and hypothermic coagulopathy is causing diffuse oozing.
      ok: false
      fix: She got cold, and that makes bleeding harder to stop, so we're warming her up.
    why: 의료진끼리는 정확한 임상어가 빠르고 분명해요. 보호자에게 같은 말을 풀이 없이 하면 차갑고 무섭게 들려요. 보호자에게는 무슨 일이고 무엇을 하는지를 쉬운 말로 전해요.

### 뉘앙스 15·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-cold
    - w-alert
    - w-coagulation
    - w-bleed
    who: 간호사 → 마취과 의사 · 출혈
    icon: me
    before:
    - ''
    - She's oozing a bit, but I'm sure it will stop on its own.
    - ''
    options:
    - I'll give her something to stop the bleeding.
    - She's cold and oozing — I'm warming everything and telling you now.
    - She's oozing a bit, but I'm sure it will stop on its own.
    answer: She's cold and oozing — I'm warming everything and telling you now.
    notes:
      I'll give her something to stop the bleeding.: 지혈을 위한 약을 쓰는 것은 마취과와 의사의 결정이다.
      She's cold and oozing — I'm warming everything and telling you now.: 본 것을 사실대로 알리고 간호사가 할 수 있는 가온을 이어서 한다.
      She's oozing a bit, but I'm sure it will stop on its own.: 멎을 거라고 장담하고 알리지 않아 마취과의 판단이 늦어진다.
    why: 저체온은 응고를 방해해 출혈을 키울 수 있어요. 간호사는 본 것을 마취과에 바로 알리고 가온을 이어 가요. 약이나 혈액제제는 마취과가 정해요.
    ko: 체온이 낮고 피가 스며 나와요 — 다 데우는 중이고 지금 알려 드려요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-cold
    - w-alert
    - w-coagulation
    - w-bleed
    who: 간호사 → 마취과 의사 · 출혈
    icon: me
    before:
    - ''
    - She's oozing a bit, but I'm sure it will stop on its own.
    - ''
    options:
    - I'll give her something to stop the bleeding.
    - She's cold and oozing — I'm warming everything and telling you now.
    - She's oozing a bit, but I'm sure it will stop on its own.
    answer: She's cold and oozing — I'm warming everything and telling you now.
    notes:
      I'll give her something to stop the bleeding.: 지혈을 위한 약을 쓰는 것은 마취과와 의사의 결정이다.
      She's cold and oozing — I'm warming everything and telling you now.: 본 것을 사실대로 알리고 간호사가 할 수 있는 가온을 이어서 한다.
      She's oozing a bit, but I'm sure it will stop on its own.: 멎을 거라고 장담하고 알리지 않아 마취과의 판단이 늦어진다.
    why: 저체온은 응고를 방해해 출혈을 키울 수 있어요. 간호사는 본 것을 마취과에 바로 알리고 가온을 이어 가요. 약이나 혈액제제는 마취과가 정해요.
    ko: 체온이 낮고 스며 나와요 — 모든 것을 데우는 중이고 지금 알려요

### order 15 — B와 다름
지금:
  ko 저체온 출혈 4문장 순서 · why 위험을 먼저 팀에 알리고, 알리면서 재가온을 시작하고, 지시된 제제는 가온기를 거치게 하고, 들어가는 동안 체온을 다시 확인해 기록하는 순서예요.
  - I'll alert the team about the bleeding risk. | 출혈 위험을 팀에 알릴게요 | 알림
  - As I make that call, let's rewarm her aggressively. | 그렇게 알리면서 적극적으로 재가온합시다 | 재가온
  - Whatever you order, I'll run it through the warmer. | 지시하시는 건 모두 가온기를 거치게 할게요 | 제제
  - As those go in, I'll recheck her temperature and chart it. | 그것들이 들어가는 동안 체온을 다시 확인하고 기록할게요 | 재확인
검토 B가 본 옛 order:
  ko 저체온 출혈 4문장 순서 · why 위험을 먼저 팀에 알리고, 알리면서 재가온을 시작하고, 지시된 제제는 가온기를 거치게 하고, 들어가는 동안 체온을 다시 확인해 기록하는 순서예요.
  - I'll alert the team about the bleeding risk. | 출혈 위험을 팀에 알릴게요 | 알림
  - As I make that call, let's rewarm her aggressively. | 그렇게 알리면서 적극적으로 재가온합시다 | 재가온
  - Any products you order, I'll run through the warmer. | 지시하시는 제제는 모두 가온기를 거칠게요 | 제제
  - As those go in, I'll recheck her temperature and chart it. | 그것들이 들어가는 동안 체온을 다시 확인하고 기록할게요 | 재확인

## 16. 저체온 부정맥 발생 — seed 바뀜, 전부 실음
- persona: Laura Bennett (Anesthesiologist / Female) · mood neutral · 침착함 · 다른 일에 집중하다 확인을 부탁한다 · role colleague
- tagline: I'm charting for a second — let me know if anything changes on your end.
- brief: 저체온으로 인한 부정맥을 인지하고 즉시 재가온하세요.
- goals: ['저체온성 부정맥을 인지한다', '즉시 재가온하며 심전도를 감시한다']
- keyPhrases: ['The arrhythmia may be from her low temperature.', "Let's rewarm aggressively and monitor the rhythm.", 'Keep the crash cart close by.']
- 바뀐 seed 필드: persona.speakingStyle, persona.mood, persona.personality, tagline
  - 옛 persona: Anesthesiologist / Female · worried · 침착하지만 긴장 · 리듬 변화를 짚는다
  - 옛 tagline: Her rhythm's getting irregular as she cools — this could be hypothermia-driven, let's rewarm fast.

### 16.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The arrhythmia may be from her low temperature.
  ko: 이 부정맥은 낮은 체온 때문일 수 있어요.
  chunks: The arrhythmia / may be / from her low temperature / .
  goal: 1 · tag: 원인 가능성 · icon: faceWorried
  why: may be from은 확정하지 않고 가능성으로 말해요. 원인 판단은 의사가 하니 학습자는 단정하지 않는 말투를 익혀요.
  distractorsKo: ['이 부정맥은 파형이 불규칙하게 나와요.', '이 부정맥은 아까부터 계속됐어요.']
  blank: arrhythmia ← ['arrhythmia', 'vibration', 'smell', 'glare']
  decoy: The drape clip
    decoy@0: The drape clip may be from her low temperature.
    decoy@1: The arrhythmia The drape clip from her low temperature.
    decoy@2: The arrhythmia may be The drape clip.

### 16.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's rewarm aggressively and monitor the rhythm.
  ko: 적극적으로 재가온하고 리듬을 감시합시다.
  chunks: Let's rewarm aggressively / and monitor / the rhythm / .
  goal: 2 · tag: 재가온 감시 · icon: monitor
  why: rewarm aggressively와 monitor를 and로 묶어 두 조치를 한 번에 말해요. 처치 방향은 의사의 판단을 따라요.
  distractorsKo: ['적극적으로 재가온하면서 리듬 변화를 적어 둡시다.', '재가온 중에는 혈압도 흔들릴 수 있어요.']
  blank: rhythm ← ['rhythm', 'budget', 'schedule', 'posture']
  decoy: by the screen
    decoy@0: by the screen and monitor the rhythm.
    decoy@1: Let's rewarm aggressively by the screen the rhythm.
    decoy@2: Let's rewarm aggressively and monitor by the screen.

### 16.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Keep the crash cart close by.
  ko: 응급 카트를 가까이에 둬요.
  chunks: Keep / the crash cart / close by / .
  goal: 2 · tag: 카트 준비 · icon: siren
  why: Keep은 지시를 짧은 명령형으로 말해요. close by는 바로 손이 닿는 가까운 곳이라는 뜻이에요.
  distractorsKo: ['카트를 옮겨 오면 말해 줘요.', '응급 카트는 복도 쪽이에요.']
  blank: crash ← ['mail', 'food', 'trash', 'crash']
  decoy: Label
    decoy@0: Label the crash cart close by.
    decoy@1: Keep Label close by.
    decoy@2: Keep the crash cart Label.

### 16.3 — B와 다른 필드: 없음
지금:
  en: Her low temperature could be causing this arrhythmia.
  ko: 낮은 체온이 이 부정맥을 일으키고 있을 수 있어요.
  chunks: Her low temperature / could be causing / this arrhythmia / .
  goal: 1 · tag: 원인 가능성 · icon: faceWorried
  why: could be causing은 아직 단정하지 않는 가능성의 틀이에요. 낮은 체온과 부정맥을 원인과 결과로 이어 말해요.
  distractorsKo: ['낮은 체온에서는 심전도 파형이 달라질 수 있어요.', '이 부정맥은 낮은 체온과 함께 나타났어요.']
  blank: causing ← ['treating', 'hiding', 'causing', 'ending']
  decoy: again
    decoy@0: again could be causing this arrhythmia.
    decoy@1: Her low temperature again this arrhythmia.
    decoy@2: Her low temperature could be causing again.

### 16.4 — B와 다른 필드: 없음
지금:
  en: Let's watch the rhythm closely while we rewarm her.
  ko: 재가온하는 동안 리듬을 면밀히 지켜봅시다.
  chunks: Let's watch / the rhythm / closely / while we rewarm her / .
  goal: 2 · tag: 재가온 중 감시 · icon: monitor
  why: while 절이 재가온하는 동안이라는 때를 붙여요. closely가 지켜보는 강도를 높여요.
  distractorsKo: ['재가온하는 동안 리듬과 혈압을 함께 지켜봅시다.', '재가온하는 동안에도 리듬은 계속 변해요.']
  blank: watch ← ['print', 'watch', 'mark', 'save']
  decoy: on the strip
    decoy@0: on the strip the rhythm closely while we rewarm her.
    decoy@1: Let's watch on the strip closely while we rewarm her.
    decoy@2: Let's watch the rhythm on the strip while we rewarm her.
    decoy@3: Let's watch the rhythm closely on the strip.

### 뉘앙스 16·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-arrhythmia
    - w-rhythm
    - w-low
    - w-temperature
    cue: '간호사 → 마취과 의사: 리듬이 불규칙해졌고 체온이 낮아지는 중이다. 본 두 가지를 원인으로 단정하지 않고 함께 알린다.'
    scale:
    - Her rhythm changed as her temp dropped.
    - Her rhythm is irregular and she's cooling.
    - Her rhythm is bad — it's the cold, fix it!
    answerAt: 0
    why: 리듬이 변한 것과 체온이 내려간 것을 보인 대로 함께 말하면 원인을 단정하지 않고도 마취과가 판단할 재료를 줘요. 원인을 정해서 처치를 지시하는 말은 간호사의 몫이 아니에요.
    example: Her rhythm changed as her temp dropped.
    exKo: 체온이 내려가면서 리듬이 바뀌었어요.

### 뉘앙스 16·1 context — B와 같음
지금:
    kind: context
    words:
    - w-rhythm
    - w-arrhythmia
    word: rhythm
    ko: 리듬
    scenes:
    - who: 보호자에게
      icon: me
      en: Her rhythm is showing a hypothermia-associated arrhythmia.
      ok: false
      fix: Her heartbeat got a little uneven, and we're warming her up and watching it closely.
    - who: 간호사 → 마취과 의사
      icon: me
      en: I'm watching the rhythm while we rewarm her.
      ok: true
    - who: 마취 기록
      icon: board
      en: Rhythm irregular as temp fell; anesthesia aware, rewarming started.
      ok: true
    why: 마취과와는 '리듬'처럼 짧은 임상어로 말해도 정확해요. 보호자에게 같은 말을 풀이 없이 하면 무슨 뜻인지 알 수 없어요. 보호자에게는 무엇을 보고 무엇을 하는지를 쉬운 말로 전해요.

### 뉘앙스 16·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-arrhythmia
    - w-rhythm
    - w-rewarm
    - w-monitor
    who: 간호사 → 마취과 의사 · 리듬 변화
    icon: me
    before:
    - ''
    - It's probably just artifact, so I'll keep going.
    - ''
    options:
    - It's probably just artifact, so I'll keep going.
    - I'll start the antiarrhythmic drip now.
    - Her rhythm changed as she got colder — I'm rewarming and watching it.
    answer: Her rhythm changed as she got colder — I'm rewarming and watching it.
    notes:
      It's probably just artifact, so I'll keep going.: 확인 없이 잡음이라 넘겨서 체온 저하와 겹친 리듬 변화를 놓친다.
      I'll start the antiarrhythmic drip now.: 항부정맥제 투여는 처방과 마취과의 판단이 필요하다.
      Her rhythm changed as she got colder — I'm rewarming and watching it.: 본 것을 알리고 가온과 감시를 함께 해서 마취과가 볼 수 있게 한다.
    why: 리듬 변화가 보이면 잡음이라 넘기지 말고 마취과에 알려요. 약은 처방이 필요해서 간호사가 임의로 시작하지 않아요.
    ko: 더 차가워지면서 리듬이 바뀌었어요 — 재가온하며 지켜보고 있어요

### order 16 — B와 다름
지금:
  ko 저체온 부정맥 4문장 순서 · why 원인 가능성을 말하고, 그래서 도움을 부르고, 도움이 오는 동안 재가온하며 리듬을 보고, 그 리듬이 바뀔 때에 대비해 카트를 가까이 두는 순서예요.
  - Her low temperature could be causing this arrhythmia. | 낮은 체온이 이 부정맥의 원인일 수 있어요 | 원인
  - Because of that, I'm calling for more hands right now. | 그래서 지금 바로 도움을 요청하고 있어요 | 도움
  - With help on the way, let's rewarm her aggressively and monitor that rhythm. | 도움이 오는 동안 적극적으로 재가온하고 그 리듬을 감시합시다 | 재가온
  - While we rewarm, I'll keep the crash cart close in case that rhythm changes. | 재가온하는 동안 그 리듬이 바뀔 경우에 대비해 카트를 가까이 둘게요 | 카트
검토 B가 본 옛 order:
  ko 저체온 부정맥 4문장 순서 · why 원인 가능성을 말하고, 그래서 도움을 부르고, 도움이 오는 동안 재가온하며 리듬을 보고, 그 리듬이 바뀔 때에 대비해 카트를 가까이 두는 순서예요.
  - Her low temperature could be causing this arrhythmia. | 낮은 체온이 이 부정맥의 원인일 수 있어요 | 원인
  - Because of that, I'm calling for more hands right now. | 그래서 지금 바로 도움을 요청하고 있어요 | 도움
  - With help on the way, let's rewarm her aggressively and monitor that rhythm. | 도움이 오는 동안 적극적으로 재가온하고 그 리듬을 감시합시다 | 재가온
  - While we rewarm, keep the crash cart close in case that rhythm changes. | 재가온하는 동안 그 리듬이 바뀔 경우에 대비해 카트를 가까이 두세요 | 카트

## 17. shivering 산소요구 급증 — seed 바뀜, 전부 실음
- persona: Kevin Doyle (PACU RN / Male) · mood worried · 신속 대응형 · 도움을 청한다 · role colleague
- tagline: He just came in from the OR — can you take a look at him with me?
- brief: shivering으로 산소요구가 급증한 환자를 즉시 중재하세요.
- goals: ['shivering으로 인한 산소요구 급증을 인지한다', '적극 가온과 중재로 산소요구를 낮춘다']
- keyPhrases: ['Shivering is driving his oxygen demand way up.', "Let's actively warm him and consider medication.", 'Increase his oxygen and watch his saturation.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: PACU RN / Male · worried · 신속 대응형 · 다급히 조치를 알린다
  - 옛 tagline: He's shivering hard now and his oxygen demand is spiking — we need to control this fast.

### 17.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Shivering is driving his oxygen demand way up.
  ko: 떨림 때문에 산소요구가 급격히 올라가고 있어요.
  chunks: Shivering is driving / his oxygen demand / way up / .
  goal: 1 · tag: 산소 요구 · icon: faceWorried
  why: Shivering이 주어로 원인을 먼저 말해요. driving…way up이 산소요구가 크게 오르는 정도를 알려요.
  distractorsKo: ['떨림 때문에 산소포화도 파형이 흔들려요.', '떨림 때문에 환자가 많이 힘들어하는 것 같아요.']
  blank: Shivering ← ['Snoring', 'Yawning', 'Shivering', 'Blinking']
  decoy: again
    decoy@0: again his oxygen demand way up.
    decoy@1: Shivering is driving again way up.
    decoy@2: Shivering is driving his oxygen demand again.

### 17.1 (keyPhrase) — B와 다른 필드: why
지금:
  en: Let's actively warm him and consider medication.
  ko: 적극적으로 데우고 약물도 고려합시다.
  chunks: Let's actively warm him / and consider / medication / .
  goal: 2 · tag: 가온 약물 · icon: bulb
  why: actively warm이 적극적으로 데운다는 뜻이에요. consider medication은 약을 정하는 의사의 판단에 맡기겠다는 말투이고, 약은 처방을 요청해서 써요.
  distractorsKo: ['적극적으로 데우고 떨림 정도를 살핍시다.', '떨림에 쓰는 약물은 의사가 정해요.']
  blank: warm ← ['weigh', 'warm', 'shave', 'tag']
  decoy: with care
    decoy@0: with care and consider medication.
    decoy@1: Let's actively warm him with care medication.
    decoy@2: Let's actively warm him and consider with care.
검토 B가 본 옛 값:
  en: Let's actively warm him and consider medication.
  ko: 적극적으로 데우고 약물도 고려합시다.
  chunks: Let's actively warm him / and consider / medication / .
  goal: 2 · tag: 가온 약물 · icon: bulb
  why: actively warm이 적극적으로 데운다는 뜻이에요. consider medication은 약을 정하는 의사의 판단에 맡기겠다는 말투예요.
  distractorsKo: ['적극적으로 데우고 떨림 정도를 살핍시다.', '떨림에 쓰는 약물은 의사가 정해요.']
  blank: warm ← ['weigh', 'warm', 'shave', 'tag']
  decoy: with care

### 17.2 (keyPhrase) — B와 다른 필드: why
지금:
  en: Increase his oxygen and watch his saturation.
  ko: 산소를 늘리고 산소포화도를 지켜보세요.
  chunks: Increase his oxygen / and watch / his saturation / .
  goal: 2 · tag: 산소 지시 · icon: monitor
  why: Increase와 watch를 and로 이어 두 행동을 한 번에 말해요. 산소 조절은 기관 프로토콜과 처방에 따라요.
  distractorsKo: ['산소를 늘리면 산소포화도를 알려 주세요.', '산소포화도는 손가락 센서로 재요.']
  blank: oxygen ← ['pillow', 'badge', 'cable', 'oxygen']
  decoy: on the mask
    decoy@0: on the mask and watch his saturation.
    decoy@1: Increase his oxygen on the mask his saturation.
    decoy@2: Increase his oxygen and watch on the mask.
검토 B가 본 옛 값:
  en: Increase his oxygen and watch his saturation.
  ko: 산소를 늘리고 산소포화도를 지켜보세요.
  chunks: Increase his oxygen / and watch / his saturation / .
  goal: 2 · tag: 산소 지시 · icon: monitor
  why: Increase와 watch를 and로 이어 두 행동을 한 번에 말해요. 산소 조절은 처방과 기관 정책을 따라요.
  distractorsKo: ['산소를 늘리면 산소포화도를 알려 주세요.', '산소포화도는 손가락 센서로 재요.']
  blank: oxygen ← ['pillow', 'badge', 'cable', 'oxygen']
  decoy: on the mask

### 17.3 — B와 다른 필드: 없음
지금:
  en: He's shivering hard, so his oxygen demand is spiking.
  ko: 심하게 떨어서 산소요구가 급증하고 있어요.
  chunks: He's shivering / hard / , so his oxygen demand / is spiking / .
  goal: 1 · tag: 상태 보고 · icon: faceWorried
  why: so가 앞 말을 원인으로 이어 줘요. spiking이 가파르게 치솟는 모양을 그려요.
  distractorsKo: ['심하게 떨어서 맥박이 빨라지고 있어요.', '심하게 떨어서 산소포화도가 흔들려요.']
  blank: demand ← ['demand', 'tank', 'mask', 'valve']
  decoy: all over
    decoy@0: all over hard, so his oxygen demand is spiking.
    decoy@1: He's shivering all over, so his oxygen demand is spiking.
    decoy@2: He's shivering hard all over is spiking.
    decoy@3: He's shivering hard, so his oxygen demand all over.

### 17.4 — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo
지금:
  en: I'll watch his saturation closely and ask about medication.
  ko: 산소포화도를 면밀히 지켜보고 약물에 대해 물어볼게요.
  chunks: I'll watch / his saturation closely / and ask / about medication / .
  goal: 2 · tag: 감시 약물 문의 · icon: monitor
  why: closely가 감시의 강도를 높여요. ask about medication은 약을 정하는 일은 의사에게 맡기고 간호사는 물어본다는 말투예요.
  distractorsKo: ['산소포화도를 면밀히 지켜보고 체온도 다시 잴게요.', '산소포화도를 면밀히 지켜보고 센서 위치도 확인할게요.']
  blank: medication ← ['samples', 'photos', 'reports', 'medication']
  decoy: at the monitor
    decoy@0: at the monitor his saturation closely and ask about medication.
    decoy@1: I'll watch at the monitor and ask about medication.
    decoy@2: I'll watch his saturation closely at the monitor about medication.
    decoy@3: I'll watch his saturation closely and ask at the monitor.
검토 B가 본 옛 값:
  en: I'll watch his saturation closely and consider medication.
  ko: 산소포화도를 면밀히 지켜보고 약물도 고려할게요.
  chunks: I'll watch / his saturation closely / and consider medication / .
  goal: 2 · tag: 감시 약물 · icon: monitor
  why: closely가 감시의 강도를 높여요. 약물은 처방이 있어야 하니 consider로 열어 두어요.
  distractorsKo: ['산소포화도를 면밀히 지켜보고 체온도 다시 잴게요.', '산소포화도 센서 위치를 면밀히 확인할게요.']
  blank: medication ← ['samples', 'photos', 'reports', 'medication']
  decoy: at the monitor

### 뉘앙스 17·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-shiver
    - w-oxygen
    - w-demand
    - w-actively
    cue: '간호사 → 회복실 간호사: 환자가 심하게 떨고 산소요구가 오르는 중이다. 가온을 하면서 처방을 요청하겠다고 말한다.'
    scale:
    - He's shivering a bit; let's keep watching him.
    - He's shivering hard; let's warm him and ask for orders.
    - He's shivering like crazy; give him meds right now!
    answerAt: 1
    why: 심한 떨림은 산소요구를 올려요. 지켜보기만 하면 늦고, 약을 바로 주자는 말은 처방 없이 할 수 없는 일이에요. 가온을 하면서 처방을 요청하는 것이 간호사가 할 일이에요.
    example: He's shivering hard; let's warm him and ask for orders.
    exKo: 심하게 떨어요. 데우면서 처방을 요청합시다.

### 뉘앙스 17·1 context — B와 같음
지금:
    kind: context
    words:
    - w-shiver
    word: shivering
    ko: 떨림
    scenes:
    - who: 간호사 → 회복실 간호사
      icon: me
      en: He's shivering hard, so I'm warming him and watching his sats.
      ok: true
    - who: 회복 중인 환자에게
      icon: me
      en: Your shivering reflects post-anesthetic thermoregulatory dysfunction.
      ok: false
      fix: You're shivering because you got cold during surgery, and we're warming you up.
    - who: 회복실 기록
      icon: board
      en: Patient shivering; warming started, anesthesia notified.
      ok: true
    why: 동료와는 짧은 임상어가 빠르고 분명해요. 회복 중인 환자에게 같은 말을 풀이 없이 하면 걱정만 커져요. 환자에게는 왜 떨리고 무엇을 해 주는지를 쉬운 말로 전해요.

### 뉘앙스 17·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-shiver
    - w-oxygen
    - w-demand
    - w-saturation
    who: 간호사 → 회복실 간호사 · 떨림
    icon: me
    before:
    - ''
    - He's just shivering; it'll pass on its own.
    - ''
    options:
    - He's shivering hard — I'm warming him and watching his saturation.
    - I'll give him a muscle relaxant right now.
    - He's just shivering; it'll pass on its own.
    answer: He's shivering hard — I'm warming him and watching his saturation.
    notes:
      He's shivering hard — I'm warming him and watching his saturation.: 가온하며 산소포화도를 보는 것은 간호사가 바로 할 수 있다.
      I'll give him a muscle relaxant right now.: 근이완제는 처방과 의사의 결정이 필요한 약이다.
      He's just shivering; it'll pass on its own.: 심한 떨림은 산소요구를 키우는데 저절로 지나간다고 넘긴다.
    why: 심한 떨림은 산소를 더 많이 쓰게 해요. 가온하고 산소포화도를 보며 알리고, 약은 처방을 받아서 써요.
    ko: 심하게 떨어요 — 데우면서 산소포화도를 보고 있어요

### order 17 — B와 다름
지금:
  ko 떨림 4문장 순서 · why 도움을 부르고, 데우고, 산소와 포화도를 보고, 지시가 나오면 다시 평가하는 순서예요. 줄마다 앞 줄을 가리키는 말이 이어져요.
  - I'm calling for help — he's shivering hard and his oxygen demand is spiking. | 도움을 부르고 있어요 — 심하게 떨고 산소요구가 치솟아요 | 도움
  - With help coming, let's actively warm him now. | 도움이 오는 동안 지금 적극적으로 데웁시다 | 가온
  - Let's increase his oxygen and watch his saturation as he warms. | 데우는 동안 산소를 늘리고 포화도를 봅시다 | 산소
  - Once the orders are in, I'll reassess his shivering and chart it. | 지시가 나오면 떨림을 다시 평가하고 기록할게요 | 재평가
검토 B가 본 옛 order:
  ko 떨림 4문장 순서 · why 도움을 부르고, 데우고, 산소와 포화도를 보고, 지시가 나오면 다시 평가하는 순서예요. 줄마다 앞 줄을 가리키는 말이 이어져요.
  - I'm calling for help — he's shivering hard and his oxygen demand is spiking. | 도움을 부르고 있어요 — 심하게 떨고 산소요구가 치솟아요 | 도움
  - With help coming, let's actively warm him now. | 도움이 오는 동안 지금 적극적으로 데웁시다 | 가온
  - Increase his oxygen and watch his saturation as he warms. | 데우는 동안 산소를 늘리고 포화도를 보세요 | 산소
  - Once the orders are in, I'll reassess his shivering and chart it. | 지시가 나오면 떨림을 다시 평가하고 기록할게요 | 재평가

## 18. 재가온 실패 지속 저하 — seed 바뀜, 전부 실음
- persona: Steven Price (Anesthesiologist / Male) · mood worried · 문제 해결 지향적 · 원인을 따져 묻는다 · role colleague
- tagline: I just got back in the room — where are we with her temp?
- brief: 재가온에 실패하고 체온이 지속 저하하는 상황에 대응하세요.
- goals: ['재가온 실패를 인지한다', '마취과에 알려 원인 탐색과 상급 재가온을 함께 정한다']
- keyPhrases: ['Despite maximal warming, her temp keeps falling.', "Let's look for an underlying cause.", 'We may need advanced rewarming methods.']
- 바뀐 seed 필드: tagline, goals
  - 옛 persona: Anesthesiologist / Male · worried · 문제 해결 지향적 · 원인을 따져 묻는다
  - 옛 tagline: We've maxed out warming and her temp still won't come up — she keeps dropping.
  - 옛 goals: ['재가온 실패를 인지한다', '원인을 탐색하고 상급 재가온을 고려한다']

### 18.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Despite maximal warming, her temp keeps falling.
  ko: 최대한 가온해도 체온이 계속 떨어져요.
  chunks: Despite maximal warming / , her temp / keeps falling / .
  goal: 1 · tag: 상태 보고 · icon: faceWorried
  why: Despite가 앞의 노력에도 결과가 달라지지 않음을 알려요. keeps falling이 지금도 계속되는 하강이에요.
  distractorsKo: ['최대한 가온해도 체온이 오히려 빨리 떨어져요.', '최대한 가온해도 맥박까지 느려져요.']
  blank: maximal ← ['minimal', 'maximal', 'partial', 'gentle']
  decoy: all night
    decoy@0: all night, her temp keeps falling.
    decoy@1: Despite maximal warming all night keeps falling.
    decoy@2: Despite maximal warming, her temp all night.

### 18.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Let's look for an underlying cause.
  ko: 근본 원인을 찾아봅시다.
  chunks: Let's look / for / an underlying cause / .
  goal: 2 · tag: 원인 찾기 · icon: magnify
  why: underlying은 겉으로 드러난 것 밑에 있다는 뜻이에요. 원인 감별은 의사가 하고 간호사는 정보를 모아 도와요.
  distractorsKo: ['근본 원인을 같이 적어 봅시다.', '근본 원인은 아직 몰라요.']
  blank: cause ← ['drape', 'supply', 'cause', 'shift']
  decoy: an easy answer
    decoy@0: an easy answer for an underlying cause.
    decoy@1: Let's look an easy answer an underlying cause.
    decoy@2: Let's look for an easy answer.
검토 B가 본 옛 값:
  en: Let's look for an underlying cause.
  ko: 근본 원인을 찾아봅시다.
  chunks: Let's look / for an underlying / cause / .
  goal: 2 · tag: 원인 찾기 · icon: magnify
  why: underlying은 겉으로 드러난 것 밑에 있다는 뜻이에요. 원인 감별은 의사가 하고 간호사는 정보를 모아 도와요.
  distractorsKo: ['근본 원인을 같이 적어 봅시다.', '근본 원인은 아직 몰라요.']
  blank: cause ← ['drape', 'supply', 'cause', 'shift']
  decoy: on the left

### 18.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: We may need advanced rewarming methods.
  ko: 상급 재가온 방법이 필요할 수 있어요.
  chunks: We / may need / advanced rewarming methods / .
  goal: 2 · tag: 상급 재가온 · icon: fire
  why: We may need는 필요성을 가능성으로 말해요. advanced rewarming 방법의 선택은 의사가 정해요.
  distractorsKo: ['상급 재가온 기구는 별도 카트에 넣어요.', '상급 재가온에는 시간이 오래 걸려요.']
  blank: advanced ← ['advanced', 'basic', 'simple', 'routine']
  decoy: extra supply carts
    decoy@0: extra supply carts may need advanced rewarming methods.
    decoy@1: We extra supply carts advanced rewarming methods.
    decoy@2: We may need extra supply carts.
검토 B가 본 옛 값:
  en: We may need advanced rewarming methods.
  ko: 상급 재가온 방법이 필요할 수 있어요.
  chunks: We may need / advanced rewarming / methods / .
  goal: 2 · tag: 상급 재가온 · icon: fire
  why: We may need는 필요성을 가능성으로 말해요. advanced rewarming 방법의 선택은 의사가 정해요.
  distractorsKo: ['상급 재가온 기구는 별도 카트에 넣어요.', '상급 재가온에는 시간이 오래 걸려요.']
  blank: advanced ← ['advanced', 'basic', 'simple', 'routine']
  decoy: from supply

### 18.3 — B와 다른 필드: 없음
지금:
  en: Despite everything, her temperature keeps falling.
  ko: 이렇게 했는데도 체온이 계속 떨어져요.
  chunks: Despite everything / , her temperature / keeps falling / .
  goal: 1 · tag: 상태 보고 · icon: faceWorried
  why: Despite everything이 지금까지 한 모든 일에도라는 뜻이에요. 앞 문장과 같은 상태를 다른 표현으로 알려요.
  distractorsKo: ['이렇게 했는데도 체온이 오히려 빨리 떨어져요.', '이렇게 했는데도 혈압까지 떨어져요.']
  blank: temperature ← ['paperwork', 'temperature', 'ranking', 'handwriting']
  decoy: by now
    decoy@0: by now, her temperature keeps falling.
    decoy@1: Despite everything by now keeps falling.
    decoy@2: Despite everything, her temperature by now.

### 18.4 — B와 다른 필드: 없음
지금:
  en: We need to find the underlying cause of this.
  ko: 이것의 근본 원인을 찾아야 해요.
  chunks: We need / to find / the underlying cause / of this / .
  goal: 2 · tag: 원인 찾기 · icon: magnify
  why: We need to는 해야 할 일을 팀 전체의 일로 말해요. of this가 지금 상황을 가리켜요.
  distractorsKo: ['이것의 근본 원인을 아직 몰라요.', '이것의 원인은 여러 가지예요.']
  blank: find ← ['fold', 'paint', 'show', 'find']
  decoy: with all
    decoy@0: with all to find the underlying cause of this.
    decoy@1: We need with all the underlying cause of this.
    decoy@2: We need to find with all of this.
    decoy@3: We need to find the underlying cause with all.

### 뉘앙스 18·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-despite
    - w-temp
    - w-fall
    - w-keep
    cue: '간호사 → 마취과 의사: 최대한 가온하는데도 체온이 계속 떨어진다. 방금 돌아온 마취과 의사에게 침상 곁으로 와서 봐 달라고 요청한다.'
    scale:
    - Her temp is drifting down a little.
    - Her temp keeps dropping despite warming.
    - Her temp keeps dropping despite everything — I need you here.
    answerAt: 2
    why: 가온을 할 수 있는 만큼 하는데도 떨어지면 원인과 다음 방법은 마취과가 정해요. 본 것과 함께 와 달라는 요청까지 말해야 마취과가 원인을 찾고 다음 방법을 정해요.
    example: Her temp keeps dropping despite everything — I need you here.
    exKo: 할 수 있는 건 다 하는데 체온이 계속 떨어져요 — 와 주세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-despite
    - w-temp
    - w-fall
    - w-keep
    cue: '간호사 → 마취과 의사: 최대한 가온하는데도 체온이 계속 떨어진다. 마취과 의사에게 와서 봐 달라고 요청한다.'
    scale:
    - Her temp is drifting down a little.
    - Her temp keeps dropping despite warming.
    - Her temp keeps dropping despite everything — I need you here.
    answerAt: 2
    why: 가온을 할 수 있는 만큼 하는데도 떨어지면 원인과 다음 방법은 마취과가 정해요. 본 것과 함께 와 달라는 요청까지 말해야 마취과가 원인을 찾고 다음 방법을 정해요.
    example: Her temp keeps dropping despite everything — I need you here.
    exKo: 할 수 있는 건 다 하는데 체온이 계속 떨어져요 — 와 주세요.

### 뉘앙스 18·1 context — B와 같음
지금:
    kind: context
    words:
    - w-temp
    - w-fall
    word: temp
    ko: 체온
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: Her temp keeps falling even with maximal warming.
      ok: true
    - who: 마취 기록
      icon: board
      en: Temp continues to fall despite warming measures.
      ok: true
    - who: 보호자에게
      icon: me
      en: Her temp is refractory to all passive and active rewarming.
      ok: false
      fix: She's still getting colder even with everything we're doing, and we're looking into why.
    why: 마취과와는 줄임말 '체온'처럼 짧게 말해도 정확해요. 보호자에게 같은 말을 풀이 없이 하면 알 수 없고 차갑게 들려요. 보호자에게는 지금 어떻고 무엇을 하는지를 쉬운 말로 전해요.

### 뉘앙스 18·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-temp
    - w-fall
    - w-despite
    - w-advanced
    who: 간호사 → 마취과 의사 · 재가온 실패
    icon: me
    before:
    - ''
    - I'll keep waiting; it should turn around soon.
    - ''
    options:
    - I'll keep waiting; it should turn around soon.
    - I'll start an advanced rewarming method myself.
    - Her temp keeps dropping despite warming — I need you to look at her.
    answer: Her temp keeps dropping despite warming — I need you to look at her.
    notes:
      I'll keep waiting; it should turn around soon.: 곧 나아질 거라고 장담하고 기다려서 마취과의 대응이 늦어진다.
      I'll start an advanced rewarming method myself.: 상급 재가온 방법과 원인 감별은 마취과와 의사의 결정이다.
      Her temp keeps dropping despite warming — I need you to look at her.: 한 일과 본 것을 알리고 와 달라고 요청한다.
    why: 가온에도 계속 떨어지면 마취과에 알려서 원인을 찾고 다음 방법을 정해요. 간호사가 상급 재가온을 임의로 시작하지도, 좋아질 거라 장담하며 기다리지도 않아요.
    ko: 가온해도 체온이 계속 떨어져요 — 와서 봐 주세요

### order 18 — B와 같음
지금:
  ko 재가온 실패 4문장 순서 · why 도움을 부르고, 원인을 찾아야 한다고 말하고, 상급 방법의 가능성을 말하고, 가온을 이어 가며 체온을 확인하는 순서예요.
  - Despite maximal warming, her temp keeps falling, so I'm calling for help. | 최대한 가온해도 떨어져서 도움을 요청해요 | 도움
  - We need to find the underlying cause of this. | 이것의 근본 원인을 찾아야 해요 | 원인
  - Whatever we find, we may need advanced rewarming methods. | 무엇이 나오든 상급 재가온이 필요할 수 있어요 | 상급
  - Either way, I'll keep every warming measure running and recheck her temperature. | 어느 쪽이든 가온을 이어 가며 체온을 다시 볼게요 | 유지

## 19. 저체온 심정지 위험 — seed 바뀜, 전부 실음
- persona: Robert Vaughn (Anesthesiologist / Male) · mood worried · 위기 지휘형 · 단호히 지시한다 · role colleague
- tagline: Her temp's reading 30 on my screen — what are you seeing down there?
- brief: 저체온으로 인한 심정지 위험에 대비해 즉시 대응하세요.
- goals: ['저체온성 심정지 위험을 인지한다', '적극 재가온하며 심정지에 대비한다']
- keyPhrases: ["She's at high risk for a hypothermic cardiac arrest.", "Let's rewarm aggressively and prep for a code.", "I'll handle her gently — cold hearts are irritable."]
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: Anesthesiologist / Male · worried · 위기 지휘형 · 단호히 지시한다
  - 옛 tagline: She's down to 30 degrees and bradycardic — we're on the edge of a hypothermic arrest.
  - 옛 keyPhrases: ["She's at high risk for a hypothermic cardiac arrest.", "Let's rewarm aggressively and prep for a code.", 'Handle her gently — cold hearts are irritable.']

### 19.0 (keyPhrase) — B와 다른 필드: ko, chunks, decoy, distractorsKo
지금:
  en: She's at high risk for a hypothermic cardiac arrest.
  ko: 저체온성 심정지 위험이 높아요.
  chunks: She's / at high risk / for / a hypothermic cardiac arrest / .
  goal: 1 · tag: 위험 알림 · icon: siren
  why: at high risk for가 위험이 높은 상태라는 틀이에요. 짧은 한 문장으로 팀에 상황의 무게를 알려요.
  distractorsKo: ['저체온성 부정맥 위험이 높아요.', '저체온성 서맥도 같이 보여요.']
  blank: hypothermic ← ['hypothermic', 'hypertensive', 'diabetic', 'septic']
  decoy: a minor rash
    decoy@0: a minor rash at high risk for a hypothermic cardiac arrest.
    decoy@1: She's a minor rash for a hypothermic cardiac arrest.
    decoy@2: She's at high risk a minor rash a hypothermic cardiac arrest.
    decoy@3: She's at high risk for a minor rash.
검토 B가 본 옛 값:
  en: She's at high risk for a hypothermic cardiac arrest.
  ko: 그녀는 저체온성 심정지의 고위험군이에요.
  chunks: She's / at high risk / for a hypothermic / cardiac arrest / .
  goal: 1 · tag: 위험 알림 · icon: siren
  why: at high risk for가 위험이 높은 상태라는 틀이에요. 짧은 한 문장으로 팀에 상황의 무게를 알려요.
  distractorsKo: ['그녀는 저체온성 심정지의 초고위험군이에요.', '그녀는 저체온성 서맥도 같이 보여요.']
  blank: hypothermic ← ['hypothermic', 'hypertensive', 'diabetic', 'septic']
  decoy: for a while

### 19.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's rewarm aggressively and prep for a code.
  ko: 적극적으로 재가온하고 코드 상황에 대비합시다.
  chunks: Let's rewarm aggressively / and prep / for a code / .
  goal: 2 · tag: 코드 대비 · icon: siren
  why: prep for a code는 코드 상황에 대비한다는 구어 표현이에요. 처치 방향은 의사의 판단을 따라요.
  distractorsKo: ['재가온하고 코드에 대비했으면 시각을 적읍시다.', '코드 상황에는 응급 카트와 제세동기가 필요해요.']
  blank: code ← ['party', 'photo', 'code', 'tour']
  decoy: in the lab
    decoy@0: in the lab and prep for a code.
    decoy@1: Let's rewarm aggressively in the lab for a code.
    decoy@2: Let's rewarm aggressively and prep in the lab.

### 19.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: I'll handle her gently — cold hearts are irritable.
  ko: 부드럽게 다룰게요 — 차가운 심장은 과민하니까요.
  chunks: I'll handle her / gently / — cold hearts are irritable / .
  goal: 2 · tag: 조심 취급 · icon: shield
  why: I'll handle her gently로 지시 대신 내가 할 행동을 알리고, 대시 뒤에 그 이유를 붙여요. 차가운 심장은 거칠게 움직이면 부정맥이 생기기 쉬워요.
  distractorsKo: ['부드럽게 다룰게요 — 차가운 피부는 약하니까요.', '부드럽게 다룰게요 — 차가운 손은 감각이 둔하니까요.']
  blank: cold ← ['warm', 'young', 'cold', 'strong']
  decoy: with both hands
    decoy@0: with both hands gently — cold hearts are irritable.
    decoy@1: I'll handle her with both hands — cold hearts are irritable.
    decoy@2: I'll handle her gently with both hands.
검토 B가 본 옛 값:
  en: Handle her gently — cold hearts are irritable.
  ko: 부드럽게 다뤄주세요 — 차가운 심장은 과민해요.
  chunks: Handle her / gently / — cold hearts are irritable / .
  goal: 2 · tag: 조심 취급 · icon: shield
  why: Handle…gently는 부드럽게 다뤄 달라는 요청이에요. 대시 뒤가 그렇게 해야 하는 이유예요.
  distractorsKo: ['부드럽게 다뤄주세요 — 차가운 피부는 약해요.', '부드럽게 다뤄주세요 — 차가운 손은 감각이 둔해요.']
  blank: cold ← ['warm', 'young', 'cold', 'strong']
  decoy: with both hands

### 19.3 — B와 다른 필드: 없음
지금:
  en: Cold hearts can go into arrest more easily.
  ko: 차가운 심장은 더 쉽게 정지될 수 있어요.
  chunks: Cold hearts / can go into arrest / more easily / .
  goal: 1 · tag: 위험 설명 · icon: faceWorried
  why: Cold hearts를 주어로 세워 원인을 먼저 말해요. more easily가 정도를 비교로 보여 줘요.
  distractorsKo: ['차가운 심장은 박동이 느려질 수 있어요.', '차가운 심장은 약물에 반응이 느려요.']
  blank: hearts ← ['hands', 'hearts', 'feet', 'ears']
  decoy: than before
    decoy@0: than before can go into arrest more easily.
    decoy@1: Cold hearts than before more easily.
    decoy@2: Cold hearts can go into arrest than before.

### 19.4 — B와 다른 필드: 없음
지금:
  en: Let's prep the code cart just in case.
  ko: 혹시 모르니 코드 카트를 준비합시다.
  chunks: Let's prep / the code cart / just in case / .
  goal: 2 · tag: 코드 카트 · icon: siren
  why: Let's prep은 함께 준비하자는 제안이에요. just in case가 일어나지 않을 수도 있지만 대비한다는 어조예요.
  distractorsKo: ['코드 카트를 준비하면 위치를 알려 주세요.', '코드 카트에는 제세동기도 들어가요.']
  blank: cart ← ['cart', 'bed', 'desk', 'door']
  decoy: with supplies
    decoy@0: with supplies the code cart just in case.
    decoy@1: Let's prep with supplies just in case.
    decoy@2: Let's prep the code cart with supplies.

### 뉘앙스 19·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-cold
    - w-heart
    - w-prep
    - w-code
    cue: '간호사 → 마취과 의사: 환자의 체온이 아주 낮고 심박이 느려졌다. 머리 쪽에서 모니터를 보던 마취과 의사에게 위급함을 알리고 바로 환자 곁으로 와 달라고 한다.'
    scale:
    - Heads up — she's cold and her heart rate is slow.
    - Come now — she's very cold and her heart rate is slow.
    - Emergency — she's arresting, start the code right now!
    answerAt: 1
    why: 심한 저체온에서 심박이 느리면 마취과를 바로 불러야 해요. '참고로'는 급함이 안 전해지고, 정지라고 단정해 코드를 시작하라고 하는 것은 보인 사실을 넘고 지휘를 가져가는 말이에요. 간호사는 보고하고 카트를 준비해요.
    example: Come now — she's very cold and her heart rate is slow.
    exKo: 지금 와 주세요 — 체온이 아주 낮고 심박이 느려요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-cold
    - w-heart
    - w-prep
    - w-code
    cue: '간호사 → 마취과 의사: 환자의 체온이 아주 낮고 심박이 느려졌다. 위급함을 알리고 응급 카트를 가까이 둔다.'
    scale:
    - Heads up — she's cold and her heart rate is slow.
    - Come now — she's very cold and her heart rate is slow.
    - Emergency — she's arresting, start the code right now!
    answerAt: 1
    why: 심한 저체온에서 심박이 느리면 마취과를 바로 불러야 해요. '참고로'는 급함이 안 전해지고, 정지라고 단정해 코드를 시작하라고 하는 것은 보인 사실을 넘고 지휘를 가져가는 말이에요. 간호사는 보고하고 카트를 준비해요.
    example: Come now — she's very cold and her heart rate is slow.
    exKo: 지금 와 주세요 — 체온이 아주 낮고 심박이 느려요.

### 뉘앙스 19·1 context — B와 다름
지금:
    kind: context
    words:
    - w-cold
    - w-heart
    word: cold
    ko: 차가운
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: She's very cold and her heart is slow — I'm getting the cart.
      ok: true
    - who: 보호자에게
      icon: me
      en: She's hypothermic and bradycardic, and her cold heart is irritable and prone to arrest.
      ok: false
      fix: She got very cold and her heartbeat slowed down, so the team is right with her, warming her up.
    - who: 마취 기록
      icon: board
      en: Patient cold and bradycardic; anesthesia at bedside, crash cart at bedside.
      ok: true
    why: 마취과 의사에게는 임상어로 짧게 말해야 정확해요. 보호자에게 같은 말을 풀이 없이 하면 알아듣지 못하고 놀라요. 보호자에게는 무슨 일이 있고 팀이 무엇을 하는지를 쉬운 말로 전해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-cold
    - w-heart
    word: cold
    ko: 차가운
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: She's very cold and her heart is slow — I'm getting the cart.
      ok: true
    - who: 간호사 → 마취과 의사 (위급 순간)
      icon: me
      en: As you know, cold hearts are irritable, and cold patients can progress to arrest, so I wanted to explain why this matters.
      ok: false
      fix: She's very cold and bradycardic — I need you here now.
    - who: 마취 기록
      icon: board
      en: Patient cold and bradycardic; anesthesia at bedside, crash cart at bedside.
      ok: true
    why: 위급한 순간에 마취과 의사에게 이미 아는 원리를 풀어 설명하면 필요한 말이 늦어져요. 보인 것과 와 달라는 요청을 짧게 말해야 해요.

### 뉘앙스 19·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-cold
    - w-heart
    - w-arrest
    who: 간호사 → 마취과 의사 · 서맥
    icon: me
    before:
    - ''
    - She's a little cold, so I'll keep warming and see how she does.
    - ''
    options:
    - She's very cold and her heart rate is slow — please come now.
    - I'll give her atropine myself to speed up her heart rate.
    - She's a little cold, so I'll keep warming and see how she does.
    answer: She's very cold and her heart rate is slow — please come now.
    notes:
      She's very cold and her heart rate is slow — please come now.: 보인 두 가지를 짧게 알리고 바로 와 달라고 해서 마취과가 지휘를 맡는다.
      I'll give her atropine myself to speed up her heart rate.: 심박을 올리는 약은 처방과 마취과의 판단이 필요하다.
      She's a little cold, so I'll keep warming and see how she does.: 상황을 작게 말해서 위급함이 안 전해지고 마취과의 대응이 늦어진다.
    why: 심한 저체온과 서맥은 바로 마취과에 알릴 일이에요. 간호사는 본 것을 알리고 카트를 준비해요. 약과 코드 지휘는 마취과가 해요.
    ko: 체온이 아주 낮고 심박이 느려요 — 지금 와 주세요

### order 19 — B와 다름
지금:
  ko 저체온 심정지 위험 4문장 순서 · why 도움을 부르고, 재가온과 코드 대비를 하고, 카트를 침상 옆에 두고, 다루는 동안 조심하는 순서예요.
  - I'm calling for help now — she's at high risk for a hypothermic arrest. | 지금 도움을 부르고 있어요 — 저체온성 심정지 위험이 높아요 | 도움
  - Given that risk, let's rewarm aggressively and prep for a code. | 그 위험을 생각해 적극적으로 재가온하고 코드에 대비합시다 | 대비
  - To prep, let's bring the code cart next to the bed. | 대비하려고 코드 카트를 침상 옆에 둡시다 | 카트
  - As we do all that, I'll handle her gently — cold hearts are irritable. | 그동안 부드럽게 다룰게요 — 차가운 심장은 과민하니까요 | 조심
검토 B가 본 옛 order:
  ko 저체온 심정지 위험 4문장 순서 · why 도움을 부르고, 재가온과 코드 대비를 하고, 카트를 침상 옆에 두고, 다루는 동안 조심하는 순서예요.
  - I'm calling for help now — she's at high risk for a hypothermic arrest. | 지금 도움을 부르고 있어요 — 저체온성 심정지 위험이 높아요 | 도움
  - Given that risk, let's rewarm aggressively and prep for a code. | 그 위험을 생각해 적극적으로 재가온하고 코드에 대비합시다 | 대비
  - To prep, let's bring the code cart next to the bed. | 대비하려고 코드 카트를 침상 옆에 둡시다 | 카트
  - As we do all that, handle her gently — cold hearts are irritable. | 그동안 부드럽게 다뤄주세요 — 차가운 심장은 과민해요 | 조심

## 20. 과가온 고체온 대응 — seed 바뀜, 전부 실음
- persona: Julie Nash (Circulating RN / Female) · mood neutral · 균형을 중시 · 확인을 부탁한다 · role colleague
- tagline: Her temp just read 38.5 — can you take a look at her with me?
- brief: 가온 중 체온이 높이 오르는 것을 인지하고, 마취과에 알리며 가온을 조정하세요.
- goals: ['가온 중 체온 상승을 인지하고 마취과에 알린다', '가온을 조정해 체온을 정상화한다']
- keyPhrases: ["We've overshot — her temp is climbing too high.", "Let's reduce the active warming now.", "I'll monitor for any signs of overheating."]
- 바뀐 seed 필드: persona.speakingStyle, persona.mood, tagline, brief, goals
  - 옛 persona: Circulating RN / Female · worried · 균형을 중시 · 조정을 제안한다
  - 옛 tagline: We overdid the warming — she's up to 38.5 now, so let's back off and cool her down.
  - 옛 brief: 과도한 가온으로 인한 고체온을 인지하고 조정하세요.
  - 옛 goals: ['과가온으로 인한 고체온을 인지한다', '가온을 조정해 체온을 정상화한다']

### 20.0 (keyPhrase) — B와 다른 필드: why
지금:
  en: We've overshot — her temp is climbing too high.
  ko: 너무 과했어요 — 체온이 너무 높이 오르고 있어요.
  chunks: We've overshot / — her temp / is climbing / too high / .
  goal: 1 · tag: 과가온 보고 · icon: faceWorried
  why: overshot은 목표를 지나쳤다는 뜻이에요. 대시 뒤에 지금 상태를 붙여 무슨 일인지 알려요. 체온이 오르는 원인은 과가온만이 아닐 수 있어 마취과와 함께 봐요.
  distractorsKo: ['너무 과했어요 — 체온이 빠르게 오르고 있어요.', '너무 과했어요 — 체온이 한 시간째 오르고 있어요.']
  blank: overshot ← ['undershot', 'overheard', 'overbooked', 'overshot']
  decoy: again
    decoy@0: again — her temp is climbing too high.
    decoy@1: We've overshot again is climbing too high.
    decoy@2: We've overshot — her temp again too high.
    decoy@3: We've overshot — her temp is climbing again.
검토 B가 본 옛 값:
  en: We've overshot — her temp is climbing too high.
  ko: 너무 과했어요 — 체온이 너무 높이 오르고 있어요.
  chunks: We've overshot / — her temp / is climbing / too high / .
  goal: 1 · tag: 과가온 보고 · icon: faceWorried
  why: overshot은 목표를 지나쳤다는 뜻이에요. 대시 뒤에 지금 상태를 붙여 무슨 일인지 알려요.
  distractorsKo: ['너무 과했어요 — 체온이 빠르게 오르고 있어요.', '너무 과했어요 — 체온이 한 시간째 오르고 있어요.']
  blank: overshot ← ['undershot', 'overheard', 'overbooked', 'overshot']
  decoy: again

### 20.1 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Let's reduce the active warming now.
  ko: 지금 능동 가온을 줄입시다.
  chunks: Let's reduce / the active warming / now / .
  goal: 2 · tag: 가온 줄이기 · icon: gear
  why: Let's reduce는 함께 줄이자는 제안이에요. 가온을 더하는 장면과 반대로 이번에는 줄이는 쪽이에요.
  distractorsKo: ['가온을 줄인 뒤 다시 잽시다.', '능동 가온은 대개 가온기를 써요.']
  blank: reduce ← ['repaint', 'rinse', 'reduce', 'rehearse']
  decoy: the room lights
    decoy@0: the room lights the active warming now.
    decoy@1: Let's reduce the room lights now.
    decoy@2: Let's reduce the active warming the room lights.
검토 B가 본 옛 값:
  en: Let's reduce the active warming now.
  ko: 지금 능동 가온을 줄입시다.
  chunks: Let's reduce / the active warming / now / .
  goal: 2 · tag: 가온 줄이기 · icon: gear
  why: Let's reduce는 함께 줄이자는 제안이에요. 가온을 더하는 장면과 반대로 이번에는 줄이는 쪽이에요.
  distractorsKo: ['가온을 줄인 뒤 다시 잽시다.', '능동 가온은 대개 온풍기를 써요.']
  blank: reduce ← ['repaint', 'rinse', 'reduce', 'rehearse']
  decoy: the room lights

### 20.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll monitor for any signs of overheating.
  ko: 과열 징후가 있는지 감시할게요.
  chunks: I'll monitor / for any signs / of overheating / .
  goal: 2 · tag: 과열 감시 · icon: monitor
  why: monitor for any signs of는 징후가 있는지 지켜본다는 틀이에요. overheating이 지켜볼 대상이에요.
  distractorsKo: ['과열 징후가 보이면 바로 알릴게요.', '과열 징후는 화면에 보여요.']
  blank: signs ← ['sounds', 'smells', 'sizes', 'signs']
  decoy: from here
    decoy@0: from here for any signs of overheating.
    decoy@1: I'll monitor from here of overheating.
    decoy@2: I'll monitor for any signs from here.

### 20.3 — B와 다른 필드: ko, why, distractorsKo
지금:
  en: Her temperature is way too high now, so let's back off.
  ko: 체온이 지금 너무 높으니 가온을 늦춥시다.
  chunks: Her temperature / is way too high / now / , so let's back off / .
  goal: 1 · tag: 상태 보고 · icon: faceWorried
  why: way too high가 너무 높음을 강하게 말해요. so let's back off는 그래서 하던 가온을 한 단계 늦추자는 뜻이에요.
  distractorsKo: ['체온이 아까부터 너무 높으니 가온을 늦춥시다.', '체온이 지금 차트에서 너무 높아요.']
  blank: now ← ['later', 'now', 'soon', 'today']
  decoy: for sure
    decoy@0: for sure is way too high now, so let's back off.
    decoy@1: Her temperature for sure now, so let's back off.
    decoy@2: Her temperature is way too high for sure, so let's back off.
    decoy@3: Her temperature is way too high now for sure.
검토 B가 본 옛 값:
  en: Her temperature is way too high now, so let's back off.
  ko: 체온이 지금 너무 높으니 물러섭시다.
  chunks: Her temperature / is way too high / now / , so let's back off / .
  goal: 1 · tag: 상태 보고 · icon: faceWorried
  why: way too high가 너무 높음을 강하게 말해요. so let's back off로 그래서 물러서자고 이어요.
  distractorsKo: ['체온이 아까부터 너무 높으니 물러섭시다.', '체온이 지금 차트에서 너무 높아요.']
  blank: now ← ['later', 'now', 'soon', 'today']
  decoy: for sure

### 20.4 — B와 다른 필드: 없음
지금:
  en: Let's watch for any signs she's climbing too high again.
  ko: 다시 너무 높이 오르는 징후가 있는지 지켜봅시다.
  chunks: Let's watch / for any signs / she's climbing too high / again / .
  goal: 2 · tag: 재상승 감시 · icon: monitor
  why: Let's watch for는 함께 지켜보자는 제안이에요. again이 다시 일어날 수 있다는 점을 알려요.
  distractorsKo: ['다시 너무 높이 오르는 징후가 보이면 알려 주세요.', '다시 너무 높이 오르는 징후는 피부에도 나타나요.']
  blank: again ← ['again', 'once', 'twice', 'soon']
  decoy: at hand
    decoy@0: at hand for any signs she's climbing too high again.
    decoy@1: Let's watch at hand she's climbing too high again.
    decoy@2: Let's watch for any signs at hand again.
    decoy@3: Let's watch for any signs she's climbing too high at hand.

### 뉘앙스 20·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-reduce
    - w-active
    - w-warm
    - w-high
    cue: '간호사 → 순회간호사: 가온이 지나쳐 체온이 높게 오르고 있다. 가온을 줄이자고 가볍게 말하고 계속 지켜본다.'
    scale:
    - Let's turn the warming down a bit.
    - Who left the warming on this high? Turn it down.
    - Stop all warming and uncover her completely!
    answerAt: 0
    why: 높게 오르는 체온에는 가온을 줄이거나 끄고 계속 지켜보는 것이 간호사가 할 수 있는 대응이에요. 누가 그랬냐고 따지면 팀이 위축되고, 모두 벗기면 노출된 채 체온이 반대로 떨어질 수 있어요. 마취 중에 체온이 계속 오르면 마취과에도 수치와 추세를 알려요.
    example: Let's turn the warming down a bit.
    exKo: 가온을 조금 줄입시다.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-reduce
    - w-active
    - w-warm
    - w-high
    cue: '간호사 → 순회간호사: 가온이 지나쳐 체온이 높게 오르고 있다. 가온을 줄이자고 가볍게 말하고 계속 지켜본다.'
    scale:
    - Let's turn the warming down a bit.
    - Turn the warming off right now.
    - Stop all warming and uncover her completely!
    answerAt: 0
    why: 높게 오르는 체온에는 가온을 줄이고 계속 지켜보는 것이 간호사가 할 수 있는 대응이에요. 갑자기 다 끄고 모두 벗기면 체온이 반대로 떨어질 수 있어요. 마취 중에 체온이 계속 오르면 마취과에도 수치와 추세를 알려요.
    example: Let's turn the warming down a bit.
    exKo: 가온을 조금 줄입시다.

### 뉘앙스 20·1 context — B와 다름
지금:
    kind: context
    words:
    - w-warm
    - w-active
    word: warming
    ko: 가온
    scenes:
    - who: 보호자에게
      icon: me
      en: Iatrogenic hyperthermia from excessive active warming is being managed.
      ok: false
      fix: Her temperature went up a little high, so we're turning the warming down and watching her closely.
    - who: 간호사 → 순회간호사
      icon: me
      en: Let's turn the warming down; her temp keeps climbing.
      ok: true
    - who: 마취 기록
      icon: board
      en: Warming reduced after temp rose above target; anesthesia aware.
      ok: true
    why: 동료와는 짧은 임상어가 정확해요. 보호자에게 같은 말을 풀이 없이 하면 알아듣지 못하고 놀라요. 보호자에게는 무슨 일이고 무엇을 하는지를 쉬운 말로 전해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-warm
    - w-active
    word: warming
    ko: 가온
    scenes:
    - who: 보호자에게
      icon: me
      en: Iatrogenic hyperthermia from excessive active warming is being managed.
      ok: false
      fix: We warmed her a bit too much, so we're turning the warming down and watching her closely.
    - who: 간호사 → 순회간호사
      icon: me
      en: Let's turn the warming down; her temp keeps climbing.
      ok: true
    - who: 마취 기록
      icon: board
      en: Warming reduced after temp rose above target; anesthesia aware.
      ok: true
    why: 동료와는 짧은 임상어가 정확해요. 보호자에게 같은 말을 풀이 없이 하면 알아듣지 못하고 놀라요. 보호자에게는 무슨 일이고 무엇을 하는지를 쉬운 말로 전해요.

### 뉘앙스 20·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-reduce
    - w-active
    - w-warm
    - w-sign
    who: 간호사 → 순회간호사 · 과가온
    icon: me
    before:
    - ''
    - The temp will come down by itself, so I'll leave it.
    - ''
    options:
    - The temp will come down by itself, so I'll leave it.
    - Let's reduce the warming and keep watching her temp.
    - I'll uncover her completely to cool her down fast.
    answer: Let's reduce the warming and keep watching her temp.
    notes:
      The temp will come down by itself, so I'll leave it.: 저절로 내려간다고 보고 두어서 계속 오르는 것을 놓친다.
      Let's reduce the warming and keep watching her temp.: 가온을 줄이고 계속 지켜봐서 높아지는 것을 막는다.
      I'll uncover her completely to cool her down fast.: 한꺼번에 모두 벗기면 오히려 다시 열이 빠지고 환자를 노출시킨다.
    why: 체온이 높게 오르면 가온을 줄이고 지켜보며, 마취 중이면 마취과에도 바로 알려요. 두고 보지도, 모두 벗겨 급히 식히지도 않아요.
    ko: 가온을 줄이고 체온을 계속 지켜봐요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-reduce
    - w-active
    - w-warm
    - w-sign
    who: 간호사 → 순회간호사 · 과가온
    icon: me
    before:
    - ''
    - The temp will come down by itself, so I'll leave it.
    - ''
    options:
    - The temp will come down by itself, so I'll leave it.
    - Let's reduce the warming and keep watching her temp.
    - I'll uncover her completely to cool her down fast.
    answer: Let's reduce the warming and keep watching her temp.
    notes:
      The temp will come down by itself, so I'll leave it.: 저절로 내려간다고 보고 두어서 계속 오르는 것을 놓친다.
      Let's reduce the warming and keep watching her temp.: 가온을 줄이고 계속 지켜봐서 높아지는 것을 막는다.
      I'll uncover her completely to cool her down fast.: 한꺼번에 모두 벗기면 오히려 다시 열이 빠지고 환자를 노출시킨다.
    why: 체온이 높게 오르면 가온을 줄이고 지켜봐요. 두고 보지도, 모두 벗겨 급히 식히지도 않아요.
    ko: 가온을 줄이고 체온을 계속 지켜봐요

### order 20 — B와 다름
지금:
  ko 과가온 4문장 순서 · why 상태를 알리고, 마취과에 알리면서 가온을 줄이고, 그 뒤 징후를 감시하는 순서예요. 줄마다 앞 줄을 가리키는 말이 이어져요.
  - We've overshot — her temp is climbing too high. | 너무 과했어요 — 체온이 너무 높이 올라요 | 보고
  - I'm letting anesthesia know right now. | 지금 바로 마취과에 알리고 있어요 | 알림
  - As I tell them, let's reduce the active warming now. | 그렇게 알리면서 지금 능동 가온을 줄입시다 | 줄이기
  - After that, I'll monitor for any signs of overheating and chart it. | 그 뒤 과열 징후를 감시하고 기록할게요 | 감시
검토 B가 본 옛 order:
  ko 과가온 4문장 순서 · why 상태를 알리고, 팀에 알리면서 가온을 줄이고, 그 뒤 징후를 감시하는 순서예요. 줄마다 앞 줄을 가리키는 말이 이어져요.
  - We've overshot — her temp is climbing too high. | 너무 과했어요 — 체온이 너무 높이 올라요 | 보고
  - I'm flagging it to the team right now. | 지금 바로 팀에 알리고 있어요 | 알림
  - As I tell them, let's reduce the active warming now. | 그렇게 알리면서 지금 능동 가온을 줄입시다 | 줄이기
  - After that, I'll monitor for any signs of overheating and chart it. | 그 뒤 과열 징후를 감시하고 기록할게요 | 감시

