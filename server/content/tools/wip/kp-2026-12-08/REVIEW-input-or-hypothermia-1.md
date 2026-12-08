# or-hypothermia — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 112개, 뉘앙스 63문항, order 21장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].

(이 파일은 상황 0~10만 담은 나눔본이다.)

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

