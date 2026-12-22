# or-regional-spinal — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 99개, 뉘앙스 60문항, order 18장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 9, 11, 12, 14, 15, 16, 17, 18, 19, 20].

(이 파일은 상황 11~20만 담은 나눔본이다.)

## 11. 항응고 척추혈종 위험 — seed 바뀜, 전부 실음
- persona: Dr. Sofia Marin (마취과 의사) · mood neutral · 안전 지침에 철저함 · 근거를 확인한다 · role colleague
- tagline: I'm about to start her spinal — can you go over her meds with me?
- brief: 항응고 환자의 척추혈종 위험을 선별하고 팀과 확인하세요.
- goals: ['항응고제 마지막 투여 시각을 확인한다', '척추혈종 위험을 선별해 팀과 안전 간격을 확인한다']
- keyPhrases: ['When did she last take her anticoagulant?', 'Neuraxial anesthesia raises the risk of spinal hematoma.', "Let's confirm the safe interval before proceeding."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 마취과 의사 · neutral · 안전 지침에 철저함 · 근거를 확인한다
  - 옛 tagline: She's on a DOAC — before any neuraxial block, we need to confirm the timing for hematoma risk.

### 11.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: When did she last take her anticoagulant?
  ko: 마지막으로 항응고제를 언제 복용했나요?
  chunks: When did she / last take / her anticoagulant / ?
  goal: 1 · tag: 복용 시각 질문 · icon: calendar
  why: When did she last...?는 마지막이 언제인지 시각을 묻는 틀이에요. last를 take 앞에 두면 처음이 아니라 가장 최근 복용을 묻는다는 점이 분명해요.
  distractorsKo: ['마지막 복용 시각이 차트에 있나요?', '마지막 복용 시각을 보호자께도 물어볼까요?']
  blank: anticoagulant ← ['photograph', 'appointment', 'anticoagulant', 'elevator']
  decoy: When did you
    decoy@0: When did you last take her anticoagulant?
    decoy@1: When did she When did you her anticoagulant?
    decoy@2: When did she last take When did you?

### 11.1 (keyPhrase) — B와 다른 필드: ko, why, distractorsKo
지금:
  en: Neuraxial anesthesia raises the risk of spinal hematoma.
  ko: 신경축 마취는 척추혈종 위험을 높여요.
  chunks: Neuraxial anesthesia raises / the risk / of spinal hematoma / .
  goal: 2 · tag: 위험 설명 · icon: lab
  why: raises the risk of처럼 위험이 커지는 방향을 동사 하나로 말해요. 블록 전에 마취과 의사에게 걱정의 근거를 대는 말이에요.
  distractorsKo: ['신경축 마취는 저혈압 위험을 높여요.', '신경축 마취는 두통 위험을 높일 수 있어요.']
  blank: spinal ← ['dental', 'spinal', 'ankle', 'scalp']
  decoy: of knee pain
    decoy@0: of knee pain the risk of spinal hematoma.
    decoy@1: Neuraxial anesthesia raises of knee pain of spinal hematoma.
    decoy@2: Neuraxial anesthesia raises the risk of knee pain.
검토 B가 본 옛 값:
  en: Neuraxial anesthesia raises the risk of spinal hematoma.
  ko: 신경축 마취는 척추혈종 위험을 높입니다.
  chunks: Neuraxial anesthesia raises / the risk / of spinal hematoma / .
  goal: 2 · tag: 위험 설명 · icon: lab
  why: raises the risk of처럼 위험이 커지는 방향을 동사 하나로 말해요. 동료끼리 원리를 확인하는 문장은 장면에 따라 쓰는 사람이 달라서 이 문장은 상황을 보고 써요.
  distractorsKo: ['신경축 마취는 저혈압 위험을 높입니다.', '신경축 마취는 두통 위험을 높일 수 있습니다.']
  blank: spinal ← ['dental', 'spinal', 'ankle', 'scalp']
  decoy: of knee pain

### 11.2 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Let's confirm the safe interval before proceeding.
  ko: 진행하기 전에 안전한 간격을 확인합시다.
  chunks: Let's confirm / the safe interval / before proceeding / .
  goal: 2 · tag: 함께 확인 · icon: check
  why: Let's confirm에 before proceeding을 붙여 진행 전에 확인할 일이라는 순서를 짚어요. the safe interval은 확인할 대상을 이름으로 말해요.
  distractorsKo: ['안전한 간격이 나온 기록을 찾읍시다.', '진행하기 전에 안전한 간격을 두 사람이 확인합시다.']
  blank: safe ← ['safe', 'blunt', 'supine', 'swollen']
  decoy: the waiting room
    decoy@0: the waiting room the safe interval before proceeding.
    decoy@1: Let's confirm the waiting room before proceeding.
    decoy@2: Let's confirm the safe interval the waiting room.
검토 B가 본 옛 값:
  en: Let's confirm the safe interval before proceeding.
  ko: 진행하기 전에 안전한 간격을 확인합시다.
  chunks: Let's confirm / the safe interval / before proceeding / .
  goal: 2 · tag: 함께 확인 · icon: check
  why: Let's confirm에 before proceeding을 붙여 진행 전에 확인할 일이라는 순서를 짚어요. the safe interval은 확인할 대상을 이름으로 말해요.
  distractorsKo: ['안전한 간격이 나온 기록을 찾읍시다.', '진행하기 전에 안전한 간격을 두 사람이 확인합시다.']
  blank: safe ← ['safe', 'loud', 'cheap', 'funny']
  decoy: the waiting room

### 11.3 — B와 다른 필드: ko, distractorsKo
지금:
  en: The risk of hematoma is higher with anticoagulants.
  ko: 항응고제를 쓰면 혈종 위험이 더 높아져요.
  chunks: The risk / of hematoma / is higher with anticoagulants / .
  goal: 2 · tag: 위험 설명 · icon: lab
  why: is higher with 뒤에 원인을 붙이면 무엇 때문에 위험이 커지는지 말해져요. 동료끼리는 위험의 방향과 원인을 짧게 주고받아요.
  distractorsKo: ['항응고제를 쓰면 혈종 위험 때문에 간격을 둬요.', '항응고제는 마취 전에 꼭 확인해요.']
  blank: anticoagulants ← ['antihistamines', 'antacids', 'laxatives', 'anticoagulants']
  decoy: is higher with caffeine
    decoy@0: is higher with caffeine of hematoma is higher with anticoagulants.
    decoy@1: The risk is higher with caffeine is higher with anticoagulants.
    decoy@2: The risk of hematoma is higher with caffeine.
검토 B가 본 옛 값:
  en: The risk of hematoma is higher with anticoagulants.
  ko: 항응고제를 쓰면 혈종 위험이 더 높아집니다.
  chunks: The risk / of hematoma / is higher with anticoagulants / .
  goal: 2 · tag: 위험 설명 · icon: lab
  why: is higher with 뒤에 원인을 붙이면 무엇 때문에 위험이 커지는지 말해져요. 동료끼리는 위험의 방향과 원인을 짧게 주고받아요.
  distractorsKo: ['항응고제를 쓰면 혈종 위험 때문에 간격을 둡니다.', '항응고제는 마취 전에 꼭 확인합니다.']
  blank: anticoagulants ← ['antihistamines', 'antacids', 'laxatives', 'anticoagulants']
  decoy: is higher with caffeine

### 11.4 — B와 다른 필드: 없음
지금:
  en: Let's confirm when the anticoagulant was last given.
  ko: 항응고제가 마지막으로 언제 투여됐는지 확인합시다.
  chunks: Let's confirm / when the anticoagulant / was last given / .
  goal: 1 · tag: 함께 확인 · icon: calendar
  why: when 절을 확인 대상으로 삼아 언제였는지를 한 번에 짚어요. was last given은 마지막 투여라는 수동 표현이라 누가 줬는지보다 시점이 먼저 들려요.
  distractorsKo: ['항응고제 마지막 투여 시각을 크게 적읍시다.', '항응고제 마지막 투여 시각을 함께 찾읍시다.']
  blank: last ← ['loudly', 'ever', 'only', 'last']
  decoy: her wristband
    decoy@0: her wristband when the anticoagulant was last given.
    decoy@1: Let's confirm her wristband was last given.
    decoy@2: Let's confirm when the anticoagulant her wristband.

### 뉘앙스 11·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-anticoagulant
    - w-last
    - w-safe
    - w-interval
    cue: The anesthesiologist asks about the patient before a neuraxial block. Her chart lists an anticoagulant.
    scale:
    - She's on some kind of blood thinner, but I'm not sure which one.
    - Her anticoagulant is charted; I'll read you the last dose time.
    - Her last anticoagulant dose was long enough ago, so it's safe.
    answerAt: 1
    why: 마지막 투여 시각을 정확히 알려 주는 건 간호사의 몫이에요. 간격이 안전한지 판단해 블록 진행 여부를 정하는 건 마취과 의사의 몫이에요(ASRA 지침과 기관 정책). '대충 먹는 것 같아요'는 너무 흐리고, '안전해요'는 판단을 대신해요.
    example: Let's confirm when the anticoagulant was last given.
    exKo: 항응고제가 마지막으로 언제 투여됐는지 확인합시다.

### 뉘앙스 11·1 context — B와 다름
지금:
    kind: context
    words:
    - w-anticoagulant
    word: anticoagulant
    ko: 항응고제
    scenes:
    - who: 환자에게
      icon: me
      en: When did you last take your anticoagulant — the blood thinner?
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She takes an anticoagulant, and her last dose is in the chart.
      ok: true
    - who: 환자에게
      icon: me
      en: Your anticoagulant half-life affects neuraxial hematoma risk.
      ok: false
      fix: Your anticoagulant — the blood thinner — matters here, so we check when you last took it.
    why: 뜻은 셋 다 '피를 묽게 하는 약'이에요. 마취과 의사에게는 약 이름과 반감기 같은 말이 통하지만, 환자에게 '반감기가 척추 혈종 위험에 영향'이라고 하면 무슨 말인지 몰라 대답하기 어려워요. 혈액이 잘 굳지 않게 하는 약이라고 풀어 마지막 복용 시각을 물어요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-anticoagulant
    word: anticoagulant
    ko: 항응고제
    scenes:
    - who: 환자에게 (전문어)
      icon: me
      en: Your anticoagulant half-life affects neuraxial hematoma risk.
      ok: false
      fix: Your anticoagulant — the blood thinner — matters here, so we check when you last took it.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She takes an anticoagulant, and her last dose is in the chart.
      ok: true
    - who: 환자에게
      icon: me
      en: When did you last take your anticoagulant — the blood thinner?
      ok: true
    why: 뜻은 셋 다 '피를 묽게 하는 약'이에요. 마취과 의사에게는 약 이름과 반감기 같은 말이 통하지만, 환자에게 '반감기가 척추 혈종 위험에 영향'이라고 하면 무슨 말인지 몰라 대답하기 어려워요. 혈액이 잘 굳지 않게 하는 약이라고 풀어 마지막 복용 시각을 물어요.

### 뉘앙스 11·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-anticoagulant
    - w-last
    - w-give
    who: 간호사 → 마취과 의사 · 항응고제를 확인할 때
    icon: speech
    before:
    - ''
    - She's fine, her last dose was a good while ago, I believe.
    - ''
    options:
    - Her last anticoagulant dose is charted — want me to read it?
    - The hematoma risk is high, so I don't think we can proceed.
    - She's fine, her last dose was a good while ago, I believe.
    answer: Her last anticoagulant dose is charted — want me to read it?
    notes:
      She's fine, her last dose was a good while ago, I believe.: 얼마나 오래전인지 구체적이지 않고, 안전하다는 판단을 간호사가 내린다.
      The hematoma risk is high, so I don't think we can proceed.: 진행 여부는 마취과 의사가 정하는데 간호사가 중단을 선언하는 말이다.
      Her last anticoagulant dose is charted — want me to read it?: 기록된 마지막 투여를 알리고 읽어 주겠다고 한다. 판단은 마취과 의사에게 남긴다.
    why: 간호사는 마지막 투여 시각을 정확히 전하고, 안전한 간격인지와 진행 여부는 마취과 의사가 정해요.
    ko: 기록에 마지막 항응고제 투여가 있어요, 읽어 드릴까요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-anticoagulant
    - w-last
    - w-give
    who: 간호사 → 마취과 의사 · 항응고제를 확인할 때
    icon: speech
    before:
    - ''
    - She's fine, her last dose was a good while ago, I believe.
    - ''
    options:
    - She's fine, her last dose was a good while ago, I believe.
    - The hematoma risk is high, so I don't think we can proceed.
    - Her last anticoagulant dose is charted — want me to read it?
    answer: Her last anticoagulant dose is charted — want me to read it?
    notes:
      She's fine, her last dose was a good while ago, I believe.: 얼마나 오래전인지 구체적이지 않고, 안전하다는 판단을 간호사가 내린다.
      The hematoma risk is high, so I don't think we can proceed.: 진행 여부는 마취과 의사가 정하는데 간호사가 중단을 선언하는 말이다.
      Her last anticoagulant dose is charted — want me to read it?: 기록된 마지막 투여를 알리고 읽어 주겠다고 한다. 판단은 마취과 의사에게 남긴다.
    why: 간호사는 마지막 투여 시각을 정확히 전하고, 안전한 간격인지와 진행 여부는 마취과 의사가 정해요.
    ko: 기록에 마지막 항응고제 투여가 있어요, 읽어 드릴까요

### order 11 — B와 같음
지금:
  ko 항응고 척추혈종 위험 4문장 순서 · why 마지막 복용 시각을 확인하고, 환자 말과 차트가 맞는지 대조하고, 맞는 그 시각을 넘겨 안전한 간격을 확인하시게 한 뒤, 확인될 때까지 블록 준비를 미루는 순서예요.
  - Let me check when she last took her anticoagulant. | 마지막으로 항응고제를 언제 복용했는지 확인할게요 | 시각 확인
  - The time she gave me matches the chart. | 환자분이 알려 준 시각이 차트와 일치해요 | 대조
  - Since they match, here's the time so you can check the safe interval. | 둘이 일치하니 안전한 간격을 확인하실 수 있게 그 시각을 드릴게요 | 전달
  - Until you've checked that interval, I'll hold off on setting up the block. | 그 간격을 확인하실 때까지 블록 준비를 미뤄 둘게요 | 보류

## 12. 두통 안내 소통 — seed 바뀜, 전부 실음
- persona: Tara Nguyen (32y / Female) · mood worried · 정보를 찾아보고 걱정함 · 사례를 들며 묻는다 · role patient
- tagline: My friend got a terrible headache after her spinal — will that happen to me?
- brief: 척추마취 후 두통 안내와 대처를 환자에게 설명하세요.
- goals: ['PDPH 가능성과 특징을 환자에게 설명한다', '증상 발생 시 알리도록 안내한다']
- keyPhrases: ['Post-spinal headaches are uncommon but can happen.', "Tell us if you get a headache that's worse when you sit up.", 'If a headache starts, lying down and staying hydrated can ease it.']
- 바뀐 seed 필드: title, brief, keyPhrases
  - 옛 persona: 32y / Female · worried · 정보를 찾아보고 걱정함 · 사례를 들며 묻는다
  - 옛 brief: 척추마취 후 두통 예방과 대처를 환자에게 설명하세요.
  - 옛 keyPhrases: ['Post-spinal headaches are uncommon but can happen.', "Tell us if you get a headache that's worse when you sit up.", 'Staying hydrated and resting can help.']

### 12.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Post-spinal headaches are uncommon but can happen.
  ko: 척추마취 후 두통은 흔치 않지만 생길 수 있어요.
  chunks: Post-spinal headaches / are uncommon / but can happen / .
  goal: 1 · tag: 환자 안심 · icon: faceWorried
  why: are uncommon but can happen처럼 but으로 낮은 가능성과 그래도 생길 수 있다는 점을 함께 말해요. 겁주지 않으면서 사실을 숨기지 않는 방식이에요.
  distractorsKo: ['척추마취 후 어지러움은 흔치 않지만 생길 수 있어요.', '척추마취 후 요통은 흔치 않지만 생길 수 있어요.']
  blank: headaches ← ['rashes', 'fevers', 'headaches', 'chills']
  decoy: Post-spinal backaches
    decoy@0: Post-spinal backaches are uncommon but can happen.
    decoy@1: Post-spinal headaches Post-spinal backaches but can happen.
    decoy@2: Post-spinal headaches are uncommon Post-spinal backaches.

### 12.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Tell us if you get a headache that's worse when you sit up.
  ko: 앉으면 더 심해지는 두통이 생기면 알려 주세요.
  chunks: Tell us / if you get a headache / that's worse / when you sit up / .
  goal: 2 · tag: 이상 알림 요청 · icon: bell
  why: Tell us if you get 뒤에 알릴 증상을 붙이고 that's worse when으로 알릴 특징을 말해요. 앉을 때 심해지는 두통이라는 구체적인 단서를 주어요.
  distractorsKo: ['앉으면 더 심해지는 두통이 있는지 물어볼게요.', '앉으면 더 심해지는 두통이 생기면 벨을 눌러 주세요.']
  blank: headache ← ['backache', 'headache', 'stomachache', 'toothache']
  decoy: when you cough
    decoy@0: when you cough if you get a headache that's worse when you sit up.
    decoy@1: Tell us when you cough that's worse when you sit up.
    decoy@2: Tell us if you get a headache when you cough when you sit up.
    decoy@3: Tell us if you get a headache that's worse when you cough.

### 12.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: If a headache starts, lying down and staying hydrated can ease it.
  ko: 두통이 생기면 누워 있고 수분을 잘 유지하는 게 덜어 줄 수 있어요.
  chunks: If a headache starts / , lying down / and staying hydrated / can ease it / .
  goal: 1 · tag: 완화 안내 · icon: coffee
  why: If a headache starts로 두통이 생긴 뒤의 이야기라고 먼저 밝혀요. can ease it은 없애 준다는 약속이 아니라 덜어 줄 수 있다는 말이에요.
  distractorsKo: ['두통이 생기면 누워 있고 저희에게 알리는 게 좋아요.', '두통이 생기면 누워 계시고 물을 손 닿는 곳에 두세요.']
  blank: hydrated ← ['hydrated', 'sore', 'feverish', 'anxious']
  decoy: and staying warm
    decoy@0: and staying warm, lying down and staying hydrated can ease it.
    decoy@1: If a headache starts and staying warm and staying hydrated can ease it.
    decoy@2: If a headache starts, lying down and staying warm can ease it.
    decoy@3: If a headache starts, lying down and staying hydrated and staying warm.
검토 B가 본 옛 값:
  en: Staying hydrated and resting can help.
  ko: 수분을 충분히 섭취하고 쉬는 게 도움이 돼요.
  chunks: Staying hydrated / and resting / can help / .
  goal: 1 · tag: 일반 안내 · icon: coffee
  why: Staying hydrated and resting처럼 동명사 둘을 and로 이어 주어로 삼아요. 두통 예방 효과가 확실한지는 장면에 따라 달라서 이 문장은 상황을 보고 써요.
  distractorsKo: ['수분을 충분히 섭취하고 천천히 일어나는 게 좋아요.', '따뜻하게 지내고 쉬는 게 도움이 돼요.']
  blank: resting ← ['resting', 'smiling', 'bending', 'reading']
  decoy: and eating

### 12.3 — B와 다른 필드: chunks
지금:
  en: It's uncommon, but let us know if it happens.
  ko: 흔치는 않지만, 생기면 저희에게 알려 주세요.
  chunks: It's uncommon / , but / let us know / if it happens / .
  goal: 2 · tag: 이상 알림 요청 · icon: bell
  why: It's uncommon, but으로 가능성을 낮춰 말한 뒤 let us know로 알려 달라고 이어요. if it happens의 it이 앞서 말한 두통을 가리켜요.
  distractorsKo: ['흔치는 않지만, 생기면 저희에게 적어 주세요.', '흔치는 않지만, 생기면 대개 하루 이틀 뒤에 시작돼요.']
  blank: know ← ['know', 'rest', 'guess', 'doubt']
  decoy: if it itches
    decoy@0: if it itches, but let us know if it happens.
    decoy@1: It's uncommon if it itches let us know if it happens.
    decoy@2: It's uncommon, but if it itches if it happens.
    decoy@3: It's uncommon, but let us know if it itches.
검토 B가 본 옛 값:
  en: It's uncommon, but let us know if it happens.
  ko: 흔치는 않지만, 생기면 저희에게 알려 주세요.
  chunks: It's uncommon / , but let us / know / if it happens / .
  goal: 2 · tag: 이상 알림 요청 · icon: bell
  why: It's uncommon, but으로 가능성을 낮춰 말한 뒤 let us know로 알려 달라고 이어요. if it happens의 it이 앞서 말한 두통을 가리켜요.
  distractorsKo: ['흔치는 않지만, 생기면 저희에게 적어 주세요.', '흔치는 않지만, 생기면 대개 하루 이틀 뒤에 시작돼요.']
  blank: know ← ['know', 'rest', 'guess', 'doubt']
  decoy: if it itches

### 12.4 — B와 다른 필드: 없음
지금:
  en: Sitting up can make the headache worse.
  ko: 앉아 있으면 두통이 더 심해질 수 있어요.
  chunks: Sitting up / can make / the headache worse / .
  goal: 2 · tag: 증상 설명 · icon: stetho
  why: Sitting up처럼 자세를 주어로 쓰면 어떤 행동이 두통을 심하게 하는지 말해져요. can make ... worse로 가능성을 부드럽게 알려요.
  distractorsKo: ['그런 두통은 대개 며칠 안에 나아져요.', '앉아 있으면 어지러움이 더 심해질 수 있어요.']
  blank: headache ← ['cramp', 'itch', 'rash', 'headache']
  decoy: the cramp worse
    decoy@0: the cramp worse can make the headache worse.
    decoy@1: Sitting up the cramp worse the headache worse.
    decoy@2: Sitting up can make the cramp worse.

### 뉘앙스 12·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-headache
    - w-happen
    - w-worse
    - w-sit
    cue: 'Patient: "My friend got a terrible headache after her spinal — will that happen to me?"'
    scale:
    - I can't really say anything about headaches.
    - It can happen, so tell us if sitting up makes it worse.
    - You definitely won't get a headache, I promise.
    answerAt: 1
    why: '''절대 안 생겨요''는 지킬 수 없는 약속이고, ''말씀드릴 수 없어요''는 걱정을 그대로 두는 말이에요. 드물어도 생길 수 있다는 사실과, 앉으면 심해질 때 알려 달라는 구체적인 행동을 알려 줘요.'
    example: It's uncommon, but let us know if it happens.
    exKo: 흔치는 않지만, 생기면 저희에게 알려 주세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-headache
    - w-happen
    - w-worse
    - w-sit
    cue: 'Patient: "My friend got a terrible headache after her spinal — will that happen to me?"'
    scale:
    - You definitely won't get a headache, I promise.
    - It's rare, so you probably won't have any trouble at all.
    - It can happen, so tell us if sitting up makes it worse.
    answerAt: 2
    why: '''절대 안 생겨요''는 지킬 수 없는 약속이에요. 드물어도 생길 수 있다는 사실과, 앉으면 심해질 때 알려 달라는 구체적인 행동을 알려 줘요.'
    example: It's uncommon, but let us know if it happens.
    exKo: 흔치는 않지만, 생기면 저희에게 알려 주세요.

### 뉘앙스 12·1 context — B와 다름
지금:
    kind: context
    words:
    - w-headache
    word: headache
    ko: 두통
    scenes:
    - who: 환자에게
      icon: me
      en: Post-dural puncture headache is rare; please report any.
      ok: false
      fix: A headache after a spinal is uncommon, but tell us if you get one.
    - who: 환자에게
      icon: me
      en: Tell us if you get a headache that's worse when you sit up.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She's worried about getting a headache after the spinal, doctor.
      ok: true
    why: 뜻은 셋 다 '두통'이에요. 마취과 의사에게는 걱정을 짧게 전하지만, 걱정하는 환자에게 '경막 천자 후 두통은 드물다, 있으면 보고하라'라고 하면 무슨 말인지 몰라 더 불안해요. 쉬운 말로 드물지만 생기면 알려 달라고 해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-headache
    word: headache
    ko: 두통
    scenes:
    - who: 환자에게
      icon: me
      en: Tell us if you get a headache that's worse when you sit up.
      ok: true
    - who: 같은 환자에게 (전문어)
      icon: me
      en: Post-dural puncture headache is rare; please report any.
      ok: false
      fix: A headache after a spinal is uncommon, but tell us if you get one.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She's worried about getting a headache after the spinal, doctor.
      ok: true
    why: 뜻은 셋 다 '두통'이에요. 마취과 의사에게는 걱정을 짧게 전하지만, 걱정하는 환자에게 '경막 천자 후 두통 발생률, 기립성 두통'이라고 하면 무슨 말인지 몰라 더 불안해요. 쉬운 말로 드물지만 생기면 알려 달라고 해요.

### 뉘앙스 12·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-headache
    - w-uncommon
    - w-let
    - w-happen
    who: 간호사 → 환자 · 두통을 걱정할 때
    icon: me
    before:
    - ''
    - You definitely won't get a headache after a spinal.
    - ''
    options:
    - A headache is uncommon, but tell us if you get one.
    - You definitely won't get a headache after a spinal.
    - Headaches only happen to people who don't drink much.
    answer: A headache is uncommon, but tell us if you get one.
    notes:
      A headache is uncommon, but tell us if you get one.: 드물다는 사실과 생기면 알려 달라는 행동을 함께 전한다. 지킬 수 없는 약속이 없다.
      You definitely won't get a headache after a spinal.: 결과를 장담하는 말이라 두통이 오면 신뢰가 깨진다.
      Headaches only happen to people who don't drink much.: 근거 없이 원인을 단정해 환자 탓으로 들린다.
    why: 두통을 걱정하는 환자에게는 생기지 않을 거라고 장담하지 말고, 드물지만 생길 수 있다는 사실과 알릴 일을 말해 줘요.
    ko: 두통은 흔치 않지만, 생기면 알려 주세요

### order 12 — B와 다름
지금:
  ko 두통 안내 소통 4문장 순서 · why 걱정을 짚고, 그런 두통은 드물지만 생길 수 있다고 알리고, 생기면 앉을 때 심해질 수 있다고 설명한 뒤, 그러니 그럴 때 알려 달라고 하는 순서예요.
  - Many people worry about a headache after a spinal. | 척추마취 후 두통을 걱정하는 분이 많아요 | 공감
  - That kind of headache is uncommon but can happen. | 그런 두통은 흔치 않지만 생길 수 있어요 | 설명
  - When it does, sitting up can make it worse. | 생기면 앉아 있을 때 더 심해질 수 있어요 | 특징
  - So tell us if you get a headache that's worse when you sit up. | 그러니 앉으면 더 심해지는 두통이 생기면 알려 주세요 | 요청
검토 B가 본 옛 order:
  ko 두통 예방 소통 4문장 순서 · why 걱정을 짚고, 그런 두통은 드물지만 생길 수 있다고 알리고, 생기면 앉을 때 심해질 수 있다고 설명한 뒤, 그러니 그럴 때 알려 달라고 하는 순서예요.
  - Many people worry about a headache after a spinal. | 척추마취 후 두통을 걱정하는 분이 많아요 | 공감
  - That kind of headache is uncommon but can happen. | 그런 두통은 흔치 않지만 생길 수 있어요 | 설명
  - When it does, sitting up can make it worse. | 생기면 앉아 있을 때 더 심해질 수 있어요 | 특징
  - So tell us if you get a headache that's worse when you sit up. | 그러니 앉으면 더 심해지는 두통이 생기면 알려 주세요 | 요청

## 13. 진정 병용 감시
- persona: Louis Barrett (56y / Male) · mood neutral · 나른하고 편안함 · 느릿하게 말한다 · role patient
- tagline: I feel really drowsy now... is it okay if I just drift off a little?
- brief: 진정을 병용한 환자의 의식과 호흡을 감시하세요.
- goals: ['진정 중 의식 수준과 호흡을 감시한다', '환자를 안심시키며 반응을 확인한다']
- keyPhrases: ["It's okay to feel sleepy — I'm watching your breathing.", 'Take a nice deep breath for me now and then.', "I'll wake you gently if I need you."]

### 13.0 (keyPhrase) — B와 다른 필드: blank
지금:
  en: It's okay to feel sleepy — I'm watching your breathing.
  ko: 졸린 건 괜찮아요 — 호흡을 지켜보고 있어요.
  chunks: It's okay / to feel sleepy / — I'm watching / your breathing / .
  goal: 1 · tag: 공감 · icon: faceWorried
  why: It's okay to...로 졸린 것이 괜찮다고 먼저 인정해 줘요. 뒤의 I'm watching이 안전하게 지켜본다는 이유를 바로 붙여요.
  distractorsKo: ['눈 감으셔도 돼요 — 호흡을 지켜보고 있어요.', '졸린 건 괜찮아요 — 모니터를 지켜보고 있어요.']
  blank: breathing ← ['armrest', 'clipboard', 'breathing', 'wristband']
  decoy: to feel relaxed
    decoy@0: to feel relaxed to feel sleepy — I'm watching your breathing.
    decoy@1: It's okay to feel relaxed — I'm watching your breathing.
    decoy@2: It's okay to feel sleepy to feel relaxed your breathing.
    decoy@3: It's okay to feel sleepy — I'm watching to feel relaxed.
검토 B가 본 옛 값:
  en: It's okay to feel sleepy — I'm watching your breathing.
  ko: 졸린 건 괜찮아요 — 호흡을 지켜보고 있어요.
  chunks: It's okay / to feel sleepy / — I'm watching / your breathing / .
  goal: 1 · tag: 공감 · icon: faceWorried
  why: It's okay to...로 졸린 것이 괜찮다고 먼저 인정해 줘요. 뒤의 I'm watching이 안전하게 지켜본다는 이유를 바로 붙여요.
  distractorsKo: ['눈 감으셔도 돼요 — 호흡을 지켜보고 있어요.', '졸린 건 괜찮아요 — 모니터를 지켜보고 있어요.']
  blank: breathing ← ['paperwork', 'slippers', 'breathing', 'visitors']
  decoy: to feel relaxed

### 13.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Take a nice deep breath for me now and then.
  ko: 가끔씩 편하고 깊게 숨을 쉬어 보세요.
  chunks: Take / a nice deep breath / for me / now and then / .
  goal: 1 · tag: 행동 요청 · icon: stetho
  why: Take a nice deep breath for me 에서 for me가 지시를 부탁으로 바꿔 줘요. now and then이 가끔씩이라는 뜻이라 계속하라는 말이 아니에요.
  distractorsKo: ['가끔씩 눈을 떠서 저를 봐 주세요.', '가끔씩 편하게 손가락을 움직여 보세요.']
  blank: breath ← ['stretch', 'breath', 'look', 'bite']
  decoy: a nice long look
    decoy@0: a nice long look a nice deep breath for me now and then.
    decoy@1: Take a nice long look for me now and then.
    decoy@2: Take a nice deep breath a nice long look now and then.
    decoy@3: Take a nice deep breath for me a nice long look.
검토 B가 본 옛 값:
  en: Take a nice deep breath for me now and then.
  ko: 가끔씩 편하고 깊게 숨을 쉬어 보세요.
  chunks: Take a nice deep breath / for me / now / and then / .
  goal: 1 · tag: 행동 요청 · icon: stetho
  why: Take a nice deep breath for me 에서 for me가 지시를 부탁으로 바꿔 줘요. now and then이 가끔씩이라는 뜻이라 계속하라는 말이 아니에요.
  distractorsKo: ['가끔씩 눈을 떠서 저를 봐 주세요.', '가끔씩 편하게 손가락을 움직여 보세요.']
  blank: breath ← ['stretch', 'breath', 'look', 'bite']
  decoy: Wiggle your toes

### 13.4 — B와 다른 필드: blank
지금:
  en: I'm watching your breathing closely while you rest.
  ko: 쉬시는 동안 호흡을 자세히 지켜보고 있어요.
  chunks: I'm watching / your breathing closely / while you rest / .
  goal: 1 · tag: 감시 안내 · icon: magnify
  why: 진행형 I'm watching에 closely를 붙여 지켜보는 정도를 말해요. while you rest가 쉬는 동안에도 계속된다는 범위를 알려요.
  distractorsKo: ['쉬시는 동안 조명을 낮춰 두고 있어요.', '쉬시는 동안 필요한 건 없는지 살피고 있어요.']
  blank: closely ← ['surgically', 'anteriorly', 'numbly', 'closely']
  decoy: the clock closely
    decoy@0: the clock closely your breathing closely while you rest.
    decoy@1: I'm watching the clock closely while you rest.
    decoy@2: I'm watching your breathing closely the clock closely.
검토 B가 본 옛 값:
  en: I'm watching your breathing closely while you rest.
  ko: 쉬시는 동안 호흡을 자세히 지켜보고 있어요.
  chunks: I'm watching / your breathing closely / while you rest / .
  goal: 1 · tag: 감시 안내 · icon: magnify
  why: 진행형 I'm watching에 closely를 붙여 지켜보는 정도를 말해요. while you rest가 쉬는 동안에도 계속된다는 범위를 알려요.
  distractorsKo: ['쉬시는 동안 조명을 낮춰 두고 있어요.', '쉬시는 동안 필요한 건 없는지 살피고 있어요.']
  blank: closely ← ['sideways', 'musically', 'backwards', 'closely']
  decoy: the clock closely

### 뉘앙스 13·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-wake
    - w-gently
    - w-deep
    - w-breath
    cue: 'Patient (sedated): "I feel really drowsy now... may I just drift off?" You want to check he is responsive and breathing well.'
    scale:
    - Can you take a nice, deep breath for me?
    - Wake up! Take a deep breath right now, come on!
    - Open your eyes, now! I said open them right now!
    answerAt: 0
    why: 진정 중인 환자는 조용하고 부드럽게 말을 걸어 반응과 호흡을 확인해요. 큰 소리로 다그치면 놀라게 해요. 진정이 얼마나 깊은지 판단하고 조절하는 건 마취과의 몫이어서 이상하면 알려요.
    example: I'll wake you gently if I need you.
    exKo: 필요하면 부드럽게 깨워 드릴게요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-wake
    - w-gently
    - w-deep
    - w-breath
    cue: 'Patient (sedated): "I feel really drowsy now... may I just drift off?" You want to check she is responsive and breathing well.'
    scale:
    - Can you take a nice, deep breath for me?
    - Wake up! Take a deep breath right now, come on!
    - Open your eyes, now! I said open them right now!
    answerAt: 0
    why: 진정 중인 환자는 조용하고 부드럽게 말을 걸어 반응과 호흡을 확인해요. 큰 소리로 다그치면 놀라게 해요. 진정이 얼마나 깊은지 판단하고 조절하는 건 마취과의 몫이어서 이상하면 알려요.
    example: I'll wake you gently if I need you.
    exKo: 필요하면 부드럽게 깨워 드릴게요.

### 뉘앙스 13·1 context — B와 다름
지금:
    kind: context
    words:
    - w-sleepy
    word: sleepy
    ko: 졸린
    scenes:
    - who: 환자에게
      icon: me
      en: Feeling sleepy is expected with the sedation, and I'm right here.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: He's sleepy but wakes when I say his name, and his breathing looks steady.
      ok: true
    - who: 환자에게
      icon: me
      en: Sedation-related somnolence noted; patient sleepy, LOC reduced.
      ok: false
      fix: It's okay to feel sleepy — I'm watching your breathing.
    why: 뜻은 셋 다 '졸리다'예요. 마취과 의사에게는 의식 상태를 짧게 보고하지만, 졸린 환자에게 '진정 관련 기면 확인, 의식 수준 저하'라고 하면 무슨 일인지 몰라 놀라요. 졸린 게 괜찮다고 하고 호흡을 지켜본다고 알려요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-sleepy
    word: sleepy
    ko: 졸린
    scenes:
    - who: 환자에게
      icon: me
      en: Feeling sleepy is expected with the sedation, and I'm right here.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She's sleepy but wakes when I say her name, and her breathing looks steady.
      ok: true
    - who: 같은 환자에게 (차트 말투)
      icon: me
      en: Sedation-related somnolence noted; patient sleepy, LOC reduced.
      ok: false
      fix: It's okay to feel sleepy — I'm watching your breathing.
    why: 뜻은 셋 다 '졸리다'예요. 마취과 의사에게는 의식 상태를 짧게 보고하지만, 졸린 환자에게 '진정 관련 기면 확인, 의식 수준 저하'라고 하면 무슨 일인지 몰라 놀라요. 졸린 게 괜찮다고 하고 호흡을 지켜본다고 알려요.

## 14. 말초신경블록 부위 확인 — seed 바뀜, 전부 실음
- persona: George Pratt (64y / Male) · mood worried · 정확성을 중시함 · 확인차 되묻는다 · role patient
- tagline: Is this where you double-check everything before the block?
- brief: 말초신경블록 시행 전 시술 부위를 환자와 확인하세요.
- goals: ['블록 시행 부위를 환자와 함께 확인한다', '수술 부위와 일치하는지 팀과 재확인한다']
- keyPhrases: ["Let's confirm together — which side are we blocking?", 'Can you point to your surgical site for me?', "We'll check the mark and verify it with the team."]
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 64y / Male · worried · 정확성을 중시함 · 확인차 되묻는다
  - 옛 tagline: You're numbing my right shoulder for the surgery, correct?
  - 옛 keyPhrases: ["Let's confirm together — which side are we blocking?", 'The right shoulder, matching your surgical site?', "I'll mark it and verify with the team."]

### 14.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Let's confirm together — which side are we blocking?
  ko: 다 같이 확인합시다 — 어느 쪽을 블록하나요?
  chunks: Let's confirm together / — which side / are we blocking / ?
  goal: 1 · tag: 부위 확인 · icon: compass
  why: Let's confirm together로 함께 확인하자고 제안한 뒤 which side로 쪽을 물어요. 부위 확인은 한 사람의 말이 아니라 함께 대조한다는 점을 보여 줘요.
  distractorsKo: ['다 같이 확인합시다 — 동의서에 적힌 쪽이 어디죠?', '다 같이 확인합시다 — 어느 쪽에 표시했나요?']
  blank: side ← ['drug', 'day', 'side', 'room']
  decoy: — which day
    decoy@0: — which day — which side are we blocking?
    decoy@1: Let's confirm together — which day are we blocking?
    decoy@2: Let's confirm together — which side — which day?
검토 B가 본 옛 값:
  en: Let's confirm together — which side are we blocking?
  ko: 다 같이 확인합시다 — 어느 쪽을 블록하나요?
  chunks: Let's confirm together / — which side / are we / blocking / ?
  goal: 1 · tag: 부위 확인 · icon: compass
  why: Let's confirm together로 함께 확인하자고 제안한 뒤 which side로 쪽을 물어요. 부위 확인은 한 사람의 말이 아니라 함께 대조한다는 점을 보여 줘요.
  distractorsKo: ['다 같이 확인합시다 — 동의서에 적힌 쪽이 어디죠?', '다 같이 확인합시다 — 어느 쪽에 표시했나요?']
  blank: side ← ['drug', 'day', 'side', 'room']
  decoy: which day

### 14.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Can you point to your surgical site for me?
  ko: 수술 부위를 저에게 가리켜 주시겠어요?
  chunks: Can you point / to / your surgical site / for me / ?
  goal: 1 · tag: 부위 확인 · icon: compass
  why: Can you point to로 환자가 수술 부위를 직접 가리키게 해요. 부위 이름을 먼저 말하지 않아야 환자가 맞다고만 답하는 일을 피할 수 있어요.
  distractorsKo: ['수술 부위를 말로 알려 주시겠어요?', '수술 부위에 표시된 걸 저에게 보여 주시겠어요?']
  blank: site ← ['date', 'history', 'site', 'schedule']
  decoy: your surgical gown
    decoy@0: your surgical gown to your surgical site for me?
    decoy@1: Can you point your surgical gown your surgical site for me?
    decoy@2: Can you point to your surgical gown for me?
    decoy@3: Can you point to your surgical site your surgical gown?
검토 B가 본 옛 값:
  en: The right shoulder, matching your surgical site?
  ko: 오른쪽 어깨, 수술 부위와 일치하나요?
  chunks: The right shoulder / , matching your / surgical site / ?
  goal: 1 · tag: 부위 확인 · icon: compass
  why: 쪽과 부위를 먼저 말하고 matching your surgical site?로 일치하는지 되물어요. 부위를 묻는 방식과 표시는 장면에 따라 달라서 이 문장은 상황을 보고 써요.
  distractorsKo: ['오른쪽 어깨, 동의서와 일치하나요?', '오른쪽 어깨, 지난 수술 부위와 일치하나요?']
  blank: site ← ['date', 'team', 'site', 'bed']
  decoy: your wristband

### 14.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, icon, why, distractorsKo, blank
지금:
  en: We'll check the mark and verify it with the team.
  ko: 표시를 확인하고 팀과 함께 대조할게요.
  chunks: We'll check / the mark / and verify it / with the team / .
  goal: 2 · tag: 표시와 대조 · icon: check
  why: We'll check the mark는 이미 되어 있는 표시를 확인한다는 말이에요. 표시는 시술하는 사람이 하고, 간호사는 팀과 함께 그 표시를 대조해요.
  distractorsKo: ['표시를 확인하고 동의서와 함께 대조할게요.', '표시가 안 보이면 팀에 바로 말할게요.']
  blank: team ← ['pillow', 'team', 'blanket', 'drape']
  decoy: with the curtain
    decoy@0: with the curtain the mark and verify it with the team.
    decoy@1: We'll check with the curtain and verify it with the team.
    decoy@2: We'll check the mark with the curtain with the team.
    decoy@3: We'll check the mark and verify it with the curtain.
검토 B가 본 옛 값:
  en: I'll mark it and verify with the team.
  ko: 표시하고 팀과 함께 대조할게요.
  chunks: I'll mark it / and verify / with the team / .
  goal: 2 · tag: 표시와 대조 · icon: pencil
  why: I'll mark it and verify with the team은 표시와 대조를 한 문장에 이어요. 표시를 누가 하는지는 장면에 따라 달라서 이 문장은 상황을 보고 써요.
  distractorsKo: ['표시하고 팀과 두 번 대조할게요.', '표시가 마르면 팀과 대조할게요.']
  blank: mark ← ['move', 'mark', 'wash', 'lift']
  decoy: with the curtain

### 14.3 — B와 다른 필드: 없음
지금:
  en: Let's verify the surgical site matches the mark.
  ko: 수술 부위가 표시와 일치하는지 대조합시다.
  chunks: Let's verify / the surgical site / matches the mark / .
  goal: 2 · tag: 표시와 대조 · icon: pencil
  why: Let's verify는 함께 대조하자는 청유예요. matches the mark가 수술 부위와 표시를 맞춰 본다는 뜻을 분명히 해요.
  distractorsKo: ['수술 부위가 동의서와 일치하는지 봅시다.', '수술 부위가 표시와 일치하면 서명합시다.']
  blank: mark ← ['mark', 'date', 'color', 'shape']
  decoy: matches the date
    decoy@0: matches the date the surgical site matches the mark.
    decoy@1: Let's verify matches the date matches the mark.
    decoy@2: Let's verify the surgical site matches the date.

### 14.4 — B와 다른 필드: 없음
지금:
  en: Which side and site are we confirming together?
  ko: 어느 쪽과 부위를 함께 확인할까요?
  chunks: Which side / and site / are we confirming together / ?
  goal: 1 · tag: 부위 확인 · icon: compass
  why: Which side and site처럼 쪽과 부위를 한 질문에 묶으면 빠뜨리지 않아요. are we confirming together가 확인이 함께 이루어진다는 점을 다시 알려요.
  distractorsKo: ['어느 쪽과 부위인지 동의서 볼까요?', '어느 쪽과 부위를 표시에서 찾아볼까요?']
  blank: site ← ['time', 'room', 'team', 'site']
  decoy: Which room
    decoy@0: Which room and site are we confirming together?
    decoy@1: Which side Which room are we confirming together?
    decoy@2: Which side and site Which room?

### 뉘앙스 14·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-confirm
    - w-together
    - w-mark
    - w-verify
    - w-site
    cue: 'Patient: "You''re numbing my right shoulder for the surgery, correct?"'
    scale:
    - Yes, the right shoulder — that's what I have in my notes too.
    - I'll look at your chart on my own in a bit.
    - Let's check that together against your chart and the mark.
    answerAt: 2
    why: 환자가 말한 부위에 그냥 동의하거나 나중에 혼자 차트만 보는 건 확인이 아니에요. 환자·동의서·수술 부위 표시를 팀과 함께 맞춰 보는 게 Universal Protocol의 취지예요. 표시는 시술하는 사람이 해요.
    example: Let's verify the surgical site matches the mark.
    exKo: 수술 부위가 표시와 일치하는지 대조합시다.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-confirm
    - w-together
    - w-mark
    - w-verify
    - w-site
    cue: 'Patient: "You''re numbing my right shoulder for the surgery, correct?"'
    scale:
    - Yes, the right shoulder — that's what I have in my notes too.
    - Let's check that together against your chart and the mark.
    - Don't worry, the team has already checked it without you.
    answerAt: 1
    why: 환자가 말한 부위에 그냥 동의하는 건 확인이 아니에요. 환자·동의서·수술 부위 표시를 팀과 함께 맞춰 보는 게 Universal Protocol의 취지예요. 표시는 시술하는 사람이 해요.
    example: Let's verify the surgical site matches the mark.
    exKo: 수술 부위가 표시와 일치하는지 대조합시다.

### 뉘앙스 14·1 context — B와 다름
지금:
    kind: context
    words:
    - w-site
    word: site
    ko: 부위
    scenes:
    - who: 간호사 → 마취과 의사
      icon: speech
      en: The surgical site matches the mark and the signed consent form on the chart.
      ok: true
    - who: 환자에게
      icon: me
      en: Universal Protocol requires verifying the operative site laterality.
      ok: false
      fix: We check your surgical site with you and the team before we start.
    - who: 차트 기록
      icon: board
      en: Surgical site verified with the patient, the consent, and the mark.
      ok: true
    why: 뜻은 셋 다 '수술 부위'예요. 팀과 차트에서는 확인 결과를 짧게 쓰지만, 환자에게 '수술 부위 좌우 확인이 요구된다'고 하면 무슨 말인지 몰라요. 환자와 팀이 함께 확인한다고 쉽게 알려요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-site
    word: site
    ko: 부위
    scenes:
    - who: 환자에게 (전문어)
      icon: me
      en: Universal Protocol requires verifying the operative site laterality.
      ok: false
      fix: We check your surgical site with you and the team before we start.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: The surgical site matches the mark and the signed consent form on the chart.
      ok: true
    - who: 차트 기록
      icon: board
      en: Surgical site verified with the patient, the consent, and the mark.
      ok: true
    why: 뜻은 셋 다 '수술 부위'예요. 팀과 차트에서는 확인 결과를 짧게 쓰지만, 환자에게 '수술 부위 좌우 구분의 독립적 검증이 요구된다'고 하면 무슨 말인지 몰라요. 환자와 팀이 함께 확인한다고 쉽게 알려요.

### 뉘앙스 14·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-verify
    - w-mark
    - w-site
    who: 간호사 → 환자 · 부위를 말했을 때
    icon: me
    before:
    - ''
    - Yes, that's right, so there's no need to check it again.
    - ''
    options:
    - Yes, that's right, so there's no need to check it again.
    - Surgical site laterality is verified per Universal Protocol.
    - Thanks — let's check it together against the chart and mark.
    answer: Thanks — let's check it together against the chart and mark.
    notes:
      Yes, that's right, so there's no need to check it again.: 환자 말만 믿고 확인을 건너뛰어 부위 오류를 막지 못한다.
      Surgical site laterality is verified per Universal Protocol.: 환자에게 전문어를 써서 알아듣지 못하고, 환자 참여도 없다.
      Thanks — let's check it together against the chart and mark.: 환자가 말한 부위를 차트와 표시와 함께 대조하겠다고 알린다.
    why: 환자가 부위를 말해도 동의만 하지 않고 차트와 표시, 팀과 함께 확인해요.
    ko: 고마워요, 차트와 표시를 함께 대조해 봐요

### order 14 — B와 다름
지금:
  ko 말초신경블록 부위 확인 4문장 순서 · why 어느 쪽인지 함께 확인하고, 수술 부위를 직접 가리키게 한 뒤, 그 자리를 동의서와 부위 표시에 대조하고, 셋이 맞으면 블록 전 타임아웃을 하는 순서예요.
  - Let's confirm together — which side are we blocking? | 다 같이 확인합시다 — 어느 쪽을 블록하나요 | 확인
  - On that side, can you point to your surgical site for me? | 그쪽에서 수술 부위를 저에게 가리켜 주시겠어요 | 부위
  - I'll check that spot against your consent and the site mark. | 그 자리를 동의서와 부위 표시에 대조해 볼게요 | 대조
  - Once all three match, we'll do a time-out before the block. | 셋이 모두 맞으면 블록 전에 타임아웃을 할게요 | 타임아웃
검토 B가 본 옛 order:
  ko 말초신경블록 부위 확인 4문장 순서 · why 함께 확인하자며 쪽을 묻고, 그 쪽이 수술 부위와 맞는지 되묻고, 그 어깨를 동의서와 부위 표시에 대조한 뒤, 셋이 맞으면 블록 전 타임아웃을 하는 순서예요.
  - Let's confirm together — which side are we blocking? | 다 같이 확인합시다 — 어느 쪽을 블록하나요 | 확인
  - The right shoulder, matching your surgical site? | 오른쪽 어깨, 수술 부위와 일치하나요 | 부위
  - I'll check that shoulder against your consent and the site mark. | 그 어깨를 동의서와 부위 표시에 대조해 볼게요 | 대조
  - Once all three match, we'll do a time-out before the block. | 셋이 모두 맞으면 블록 전에 타임아웃을 할게요 | 타임아웃

## 15. 전척수마취 호흡마비 — seed 바뀜, 전부 실음
- persona: Dr. Tom Rhodes (마취과 의사) · mood panic · 위기 대응에 능함 · 급하지만 명확히 지시한다 · role colleague
- tagline: She says her arms feel weak now — what are you seeing?
- brief: 전척수마취로 호흡마비가 온 환자에게 응급 대응하세요.
- goals: ['전척수마취에 따른 호흡마비를 인지한다', '기도·호흡 지원과 순환 유지를 협조한다']
- keyPhrases: ["The block level is too high — she's struggling to breathe.", "Let's support her airway and get ready to bag her.", "I'm calling for help — I'll bring the fluids and pressors."]
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 마취과 의사 · panic · 위기 대응에 능함 · 급하지만 명확히 지시한다
  - 옛 tagline: The block's gone way too high — she can't breathe well and her pressure's crashing.
  - 옛 keyPhrases: ["The block level is too high — she's struggling to breathe.", "Let's support her airway and get ready to bag her.", "Push fluids and pressors — I'll call for help."]

### 15.0 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: The block level is too high — she's struggling to breathe.
  ko: 블록 레벨이 너무 높아요 — 호흡하기 힘들어하고 있어요.
  chunks: The block level / is too high / — she's struggling / to breathe / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: The block level is too high에서 too가 이미 한계를 넘었다는 뜻이에요. 대시 뒤에 she's struggling to breathe로 결과를 이어 상황이 급하다는 점을 전해요.
  distractorsKo: ['블록 레벨이 너무 높아요 — 말하기도 힘들어하고 있어요.', '블록 레벨이 너무 높아요 — 혈압도 떨어지고 있어요.']
  blank: breathe ← ['read', 'smile', 'sleep', 'breathe']
  decoy: to the window
    decoy@0: to the window is too high — she's struggling to breathe.
    decoy@1: The block level to the window — she's struggling to breathe.
    decoy@2: The block level is too high to the window to breathe.
    decoy@3: The block level is too high — she's struggling to the window.
검토 B가 본 옛 값:
  en: The block level is too high — she's struggling to breathe.
  ko: 블록 레벨이 너무 높아요 — 호흡하기 힘들어하고 있어요.
  chunks: The block level / is too high / — she's struggling / to breathe / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: The block level is too high에서 too가 이미 한계를 넘었다는 뜻이에요. 대시 뒤에 she's struggling to breathe로 결과를 이어 상황이 급하다는 점을 전해요.
  distractorsKo: ['블록 레벨이 너무 높아요 — 말하기도 힘들어하고 있어요.', '블록 레벨이 너무 높아요 — 팔에 힘이 빠지고 있어요.']
  blank: breathe ← ['read', 'smile', 'sleep', 'breathe']
  decoy: to the window

### 15.1 (keyPhrase) — B와 다른 필드: chunks, decoy, blank
지금:
  en: Let's support her airway and get ready to bag her.
  ko: 기도를 지지하고 백 마스크 준비를 합시다.
  chunks: Let's support / her airway / and get ready / to bag her / .
  goal: 2 · tag: 대응 제안 · icon: siren
  why: Let's로 시작해 함께 하자고 제안하고 support와 get ready로 동시에 할 일을 나눠요. 위기 장면에서는 짧은 동사구를 이어 말해요.
  distractorsKo: ['기도를 지지하고 백 마스크에 산소를 연결합시다.', '환기를 시작하면 혈압과 맥박을 잽시다.']
  blank: airway ← ['knee', 'leg', 'airway', 'foot']
  decoy: to pour it
    decoy@0: to pour it her airway and get ready to bag her.
    decoy@1: Let's support to pour it and get ready to bag her.
    decoy@2: Let's support her airway to pour it to bag her.
    decoy@3: Let's support her airway and get ready to pour it.
검토 B가 본 옛 값:
  en: Let's support her airway and get ready to bag her.
  ko: 기도를 지지하고 백 마스크 준비를 합시다.
  chunks: Let's support her airway / and get ready / to bag / her / .
  goal: 2 · tag: 대응 제안 · icon: siren
  why: Let's로 시작해 함께 하자고 제안하고 support와 get ready로 동시에 할 일을 나눠요. 위기 장면에서는 짧은 동사구를 이어 말해요.
  distractorsKo: ['기도를 지지하고 백 마스크에 산소를 연결합시다.', '환기를 시작하면 혈압과 맥박을 잽시다.']
  blank: airway ← ['arm', 'leg', 'airway', 'foot']
  decoy: of the window

### 15.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: I'm calling for help — I'll bring the fluids and pressors.
  ko: 도움을 요청할게요 — 수액과 승압제를 가져올게요.
  chunks: I'm calling / for help / — I'll bring / the fluids and pressors / .
  goal: 2 · tag: 대응 보고 · icon: siren
  why: I'm calling for help로 도움 요청을 먼저 알리고 I'll bring으로 내가 가져올 것을 말해요. 승압제를 쓸지와 용량은 마취과가 정해요.
  distractorsKo: ['도움을 요청할게요 — 수액과 기도 카트를 가져올게요.', '도움을 요청할게요 — 승압제 용량을 복창할게요.']
  blank: pressors ← ['scrubs', 'pressors', 'clipboards', 'gowns']
  decoy: the fluids and numbness
    decoy@0: the fluids and numbness for help — I'll bring the fluids and pressors.
    decoy@1: I'm calling the fluids and numbness — I'll bring the fluids and pressors.
    decoy@2: I'm calling for help the fluids and numbness the fluids and pressors.
    decoy@3: I'm calling for help — I'll bring the fluids and numbness.
검토 B가 본 옛 값:
  en: Push fluids and pressors — I'll call for help.
  ko: 수액과 승압제를 투여하고 — 도움을 요청할게요.
  chunks: Push fluids / and pressors / — I'll call / for help / .
  goal: 2 · tag: 대응 보고 · icon: siren
  why: Push fluids and pressors — I'll call for help처럼 지시와 자기 행동을 대시로 이어요. 약과 투여 판단은 마취과를 따르고 이 문장은 상황을 보고 써요.
  distractorsKo: ['수액과 승압제는 이미 라인에 연결됐어요.', '수액과 산소를 투여하고 — 도움을 요청할게요.']
  blank: pressors ← ['lines', 'pressors', 'bags', 'pads']
  decoy: and the cuff

### 15.3 — B와 다른 필드: 없음
지금:
  en: Her breathing is struggling — the block went too high.
  ko: 호흡이 힘겨워요 — 블록이 너무 높이 올라갔어요.
  chunks: Her breathing / is struggling / — the block went / too high / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: is struggling과 the block went too high로 증상과 원인을 대시로 이어 말해요. went는 이미 올라갔다는 과거 표현이에요.
  distractorsKo: ['호흡이 힘겨워요 — 블록이 가슴 위까지 올라갔어요.', '호흡이 힘겨워요 — 혈압도 너무 낮아졌어요.']
  blank: block ← ['block', 'pump', 'line', 'cuff']
  decoy: the monitor went
    decoy@0: the monitor went is struggling — the block went too high.
    decoy@1: Her breathing the monitor went — the block went too high.
    decoy@2: Her breathing is struggling the monitor went too high.
    decoy@3: Her breathing is struggling — the block went the monitor went.

### 15.4 — B와 다른 필드: why, blank
지금:
  en: Let's support her airway while we push fluids.
  ko: 수액을 투여하는 동안 기도를 지지합시다.
  chunks: Let's support her airway / while we / push fluids / .
  goal: 2 · tag: 대응 제안 · icon: siren
  why: while we로 두 일을 동시에 하자는 뜻을 말해요. support her airway가 먼저 오고 push fluids가 뒤에 붙어요. 수액 속도는 마취과 지시를 따라요.
  distractorsKo: ['승압제를 넣는 동안 기도를 지지합시다.', '수액을 넣는 동안 두 손으로 기도를 지지합시다.']
  blank: push ← ['push', 'drape', 'shave', 'suture']
  decoy: of the towel
    decoy@0: of the towel while we push fluids.
    decoy@1: Let's support her airway of the towel push fluids.
    decoy@2: Let's support her airway while we of the towel.
검토 B가 본 옛 값:
  en: Let's support her airway while we push fluids.
  ko: 수액을 투여하는 동안 기도를 지지합시다.
  chunks: Let's support her airway / while we / push fluids / .
  goal: 2 · tag: 대응 제안 · icon: siren
  why: while we로 두 일을 동시에 하자는 뜻을 말해요. support her airway가 먼저 오고 push fluids가 뒤에 붙어 두 일이 겹친다는 걸 보여 줘요.
  distractorsKo: ['승압제를 넣는 동안 기도를 지지합시다.', '수액을 넣는 동안 두 손으로 기도를 지지합시다.']
  blank: push ← ['push', 'spill', 'paint', 'smell']
  decoy: of the towel

### 뉘앙스 15·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-airway
    - w-bag
    - w-call
    - w-help
    - w-ready
    cue: The anesthesiologist is managing a very high block. The patient can barely breathe.
    scale:
    - I'll keep watching and wait until you tell me what to do.
    - I'm calling for help and bringing the airway cart.
    - I'll take over her airway myself until help arrives.
    answerAt: 1
    why: 블록이 너무 올라가 호흡이 힘들면 기도와 호흡은 마취과 의사가 관리해요. 간호사는 지시만 기다리지 않고 도움을 부르고 기도 장비를 곁에 가져다 둬요. 기도를 혼자 맡거나 승압제를 쓸지 정하는 건 마취과 몫이에요.
    example: Let's support her airway and get ready to bag her.
    exKo: 기도를 지지하고 백 마스크 준비를 합시다.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-airway
    - w-bag
    - w-call
    - w-help
    - w-ready
    cue: The anesthesiologist is managing a very high block. The patient can barely breathe.
    scale:
    - I'm watching her breathing and her pressure closely.
    - I'll keep watching and wait until you tell me what to do.
    - I'm calling for help and bringing the airway cart.
    answerAt: 2
    why: 블록이 너무 올라가 호흡이 힘들면 기도와 호흡은 마취과 의사가 관리해요. 간호사는 계속 지켜보고, 도움을 부르고, 기도 장비를 곁에 가져다 두어요. 약 투여와 기도 확보 결정은 마취과의 몫이에요.

### 뉘앙스 15·1 context — B와 다름
지금:
    kind: context
    words:
    - w-help
    word: help
    ko: 도움
    scenes:
    - who: 간호사 → 마취과 의사
      icon: speech
      en: I'm calling for help right now — what else do you need from me?
      ok: true
    - who: 차트 기록
      icon: board
      en: Help called when the block rose too high; airway support is in progress now.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: Doctor, it might perhaps be helpful if some help were called, if needed.
      ok: false
      fix: I'm calling for help now — what do you need?
    why: 뜻은 셋 다 '도움'이에요. 차트에는 사실로 짧게 남기지만, 위기 순간 마취과 의사에게 '괜찮으시다면 도움을 요청하는 것도 좋을 수 있겠습니다'처럼 돌려 말하면 시간을 잃고 무엇을 하는지도 흐려요. 하는 일과 필요한 것을 짧고 분명하게 말해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-help
    word: help
    ko: 도움
    scenes:
    - who: 간호사 → 마취과 의사
      icon: speech
      en: I'm calling for help right now — what else do you need from me?
      ok: true
    - who: 간호사 → 마취과 의사 (돌려 말함)
      icon: speech
      en: Doctor, it might perhaps be helpful if some help were called, if needed.
      ok: false
      fix: I'm calling for help now — what do you need?
    - who: 차트 기록
      icon: board
      en: Help called when the block rose too high; airway support is in progress now.
      ok: true
    why: 뜻은 셋 다 '도움'이에요. 차트에는 사실로 짧게 남기지만, 위기 순간 마취과 의사에게 '괜찮으시다면 도움을 요청하는 것도 좋을 수 있겠습니다'처럼 돌려 말하면 시간을 잃고 무엇을 하는지도 흐려요. 하는 일과 필요한 것을 짧고 분명하게 말해요.

### 뉘앙스 15·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-call
    - w-help
    - w-ready
    - w-bag
    who: 간호사 → 마취과 의사 · 호흡이 힘들어질 때
    icon: speech
    before:
    - ''
    - Let's push the pressors and start bagging her right now.
    - ''
    options:
    - I'm calling for help and getting suction and the bag ready.
    - Let's push the pressors and start bagging her right now.
    - I'll step out for a moment to go and find her family now.
    answer: I'm calling for help and getting suction and the bag ready.
    notes:
      I'm calling for help and getting suction and the bag ready.: 도움을 부르고 장비를 준비하는 간호사의 역할이다. 처치 결정은 마취과 의사에게 남는다.
      Let's push the pressors and start bagging her right now.: 승압제 투여와 환기 시작은 마취과 의사가 정하는데 간호사가 하자고 정하는 말이다.
      I'll step out for a moment to go and find her family now.: 위기 순간에 현장을 떠나 도움이 필요한 일을 비운다.
    why: 호흡이 위험할 때 간호사는 현장에서 도움을 부르고 장비를 준비해요. 약과 기도 처치는 마취과 의사가 결정해요.
    ko: 도움을 부르고 흡인기와 백을 준비하고 있어요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-call
    - w-help
    - w-ready
    - w-bag
    who: 간호사 → 마취과 의사 · 호흡이 힘들어질 때
    icon: speech
    before:
    - ''
    - Let's push the pressors and start bagging her right now.
    - ''
    options:
    - I'm calling for help and getting suction and the bag ready.
    - Let's push the pressors and start bagging her right now.
    - I'll step out for a moment to go and find her family now.
    answer: I'm calling for help and getting suction and the bag ready.
    notes:
      I'm calling for help and getting suction and the bag ready.: 도움을 부르고 장비를 준비하는 간호사의 역할이다. 처치 결정은 마취과 의사에게 남는다.
      Let's push the pressors and start bagging her right now.: 승압제 투여와 환기 시작은 마취과 의사가 정하는데 간호사가 하자고 정하는 말이다.
      I'll step out for a moment to go and find her family now.: 위기 순간에 현장을 떠나 도움이 필요한 일을 비운다.
    why: 호흡이 위험할 때 간호사는 현장에서 도움을 부르고 장비를 준비해요. 약과 기도 처치는 마취과 의사가 결정해요.
    ko: 도움을 부르고 석션과 백을 준비하고 있어요

### order 15 — B와 같음
지금:
  ko 전척수마취 호흡마비 4문장 순서 · why 상황을 보고하고, 바로 도움을 요청하고, 도움이 오는 동안 기도를 지지하며 백 마스크를 준비하고, 환기하는 동안 혈압과 맥박수를 알리는 순서예요.
  - The block level is too high — she's struggling to breathe. | 블록 레벨이 너무 높아요 — 호흡하기 힘들어하고 있어요 | 보고
  - I'm calling for help right now. | 지금 바로 도움을 요청하고 있어요 | 도움 요청
  - While help comes, let's support her airway and get ready to bag her. | 도움이 오는 동안 기도를 지지하고 백 마스크 준비를 합시다 | 준비
  - While we bag her, I'll call out her pressure and rate. | 백 마스크로 환기하는 동안 혈압과 맥박수를 말씀드릴게요 | 재평가

## 16. 국소마취제 전신독성 — seed 바뀜, 전부 실음
- persona: Dr. Angela Storm (마취과 의사) · mood neutral · 위기에 단호함 · 프로토콜을 지시한다 · role colleague
- tagline: I'm still injecting — how's she doing on your side?
- brief: 국소마취제 전신독성(LAST)을 인지하고 응급 대응하세요.
- goals: ['LAST의 초기 징후를 신속히 인지한다', '주입 중단과 lipid emulsion 준비를 협조한다']
- keyPhrases: ["She has tinnitus and muscle twitching — I'm worried about LAST.", "Let's stop the injection and get the lipid emulsion.", "I'm calling for help — let's prepare for possible seizures."]
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 마취과 의사 · neutral · 위기에 단호함 · 프로토콜을 지시한다
  - 옛 tagline: She's got ringing in her ears and twitching — I think this is local anesthetic toxicity.
  - 옛 keyPhrases: ["She has tinnitus and muscle twitching — I'm worried about LAST.", "Let's stop the injection and get the lipid emulsion.", 'Call for help and prepare for possible seizures.']

### 16.0 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: She has tinnitus and muscle twitching — I'm worried about LAST.
  ko: 이명과 근육 떨림이 있어요 — LAST가 걱정돼요.
  chunks: She has tinnitus / and muscle twitching / — I'm worried / about LAST / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: She has 뒤에 증상 둘을 and로 이어 근거를 먼저 말하고 대시 뒤에 걱정을 붙여요. 의심되는 진단 이름 LAST를 약어 그대로 말하면 동료끼리 빠르게 통해요.
  distractorsKo: ['이명과 근육 떨림이 심해요 — LAST가 걱정돼요.', '이명과 근육 떨림이 있어요 — 경련이 걱정돼요.']
  blank: worried ← ['sure', 'calm', 'glad', 'worried']
  decoy: and the paperwork
    decoy@0: and the paperwork and muscle twitching — I'm worried about LAST.
    decoy@1: She has tinnitus and the paperwork — I'm worried about LAST.
    decoy@2: She has tinnitus and muscle twitching and the paperwork about LAST.
    decoy@3: She has tinnitus and muscle twitching — I'm worried and the paperwork.
검토 B가 본 옛 값:
  en: She has tinnitus and muscle twitching — I'm worried about LAST.
  ko: 이명과 근육 씰룩거림이 있어요 — LAST가 걱정돼요.
  chunks: She has tinnitus / and muscle twitching / — I'm worried / about LAST / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: She has 뒤에 증상 둘을 and로 이어 근거를 먼저 말하고 대시 뒤에 걱정을 붙여요. 의심되는 진단 이름 LAST를 약어 그대로 말하면 동료끼리 빠르게 통해요.
  distractorsKo: ['이명과 근육 씰룩거림이 심해요 — LAST가 걱정돼요.', '이명과 근육 씰룩거림이 있어요 — 경련이 걱정돼요.']
  blank: worried ← ['sure', 'calm', 'glad', 'worried']
  decoy: and the paperwork

### 16.1 (keyPhrase) — B와 다른 필드: why
지금:
  en: Let's stop the injection and get the lipid emulsion.
  ko: 주입을 멈추고 지질 유제를 가져옵시다.
  chunks: Let's stop / the injection / and get / the lipid emulsion / .
  goal: 2 · tag: 대응 제안 · icon: siren
  why: Let's stop에 and get을 이어 멈추는 일과 가져오는 일을 함께 말해요. 주입을 멈추자는 말과 지질 유제를 가져오는 일은 누구나 할 수 있고, 쓸지는 마취과가 정해요.
  distractorsKo: ['주입을 멈추고 지질 유제와 산소를 가져옵시다.', '지질 유제가 오면 용량을 계산합시다.']
  blank: get ← ['wrap', 'weigh', 'get', 'wash']
  decoy: the paper cups
    decoy@0: the paper cups the injection and get the lipid emulsion.
    decoy@1: Let's stop the paper cups and get the lipid emulsion.
    decoy@2: Let's stop the injection the paper cups the lipid emulsion.
    decoy@3: Let's stop the injection and get the paper cups.
검토 B가 본 옛 값:
  en: Let's stop the injection and get the lipid emulsion.
  ko: 주입을 멈추고 지질 유제를 가져옵시다.
  chunks: Let's stop / the injection / and get / the lipid emulsion / .
  goal: 2 · tag: 대응 제안 · icon: siren
  why: Let's stop에 and get을 이어 멈추는 일과 가져오는 일을 함께 말해요. 약과 투여 판단은 마취과를 따르고 이 문장은 상황을 보고 써요.
  distractorsKo: ['주입을 멈추고 지질 유제와 산소를 가져옵시다.', '지질 유제가 오면 용량을 계산합시다.']
  blank: get ← ['wrap', 'weigh', 'get', 'wash']
  decoy: the paper cups

### 16.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: I'm calling for help — let's prepare for possible seizures.
  ko: 도움을 요청할게요 — 경련 가능성에 대비합시다.
  chunks: I'm calling / for help / — let's prepare / for possible seizures / .
  goal: 2 · tag: 대응 제안 · icon: siren
  why: I'm calling for help로 내가 하는 일을 먼저 말하고 let's prepare로 함께 대비하자고 제안해요. for possible seizures는 아직 일어나지 않은 일에 대비한다는 뜻이에요.
  distractorsKo: ['도움을 요청할게요 — 심정지 가능성에도 대비합시다.', '도움을 요청할게요 — 흡인기와 산소를 챙깁시다.']
  blank: seizures ← ['stitches', 'seizures', 'checkups', 'visitors']
  decoy: for possible pillows
    decoy@0: for possible pillows for help — let's prepare for possible seizures.
    decoy@1: I'm calling for possible pillows — let's prepare for possible seizures.
    decoy@2: I'm calling for help for possible pillows for possible seizures.
    decoy@3: I'm calling for help — let's prepare for possible pillows.
검토 B가 본 옛 값:
  en: Call for help and prepare for possible seizures.
  ko: 도움을 요청하고 경련에 대비합시다.
  chunks: Call for help / and prepare / for possible seizures / .
  goal: 2 · tag: 대응 제안 · icon: siren
  why: Call for help and prepare처럼 명령형 동사 둘을 and로 이어 말해요. for possible seizures는 아직 일어나지 않은 일에 대비한다는 뜻이에요.
  distractorsKo: ['도움을 요청하고 호흡에 대비합시다.', '도움을 요청하고 산소 준비를 합시다.']
  blank: seizures ← ['parades', 'seizures', 'picnics', 'visitors']
  decoy: possible swelling

### 16.3 — B와 다른 필드: 없음
지금:
  en: I'm worried this could be LAST from the local.
  ko: 국소마취제 때문에 LAST일 수도 있어 걱정돼요.
  chunks: I'm worried / this could be / LAST / from the local / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: I'm worried this could be LAST는 확신하지 않고 의심하는 말투예요. could be가 가능성이라는 점을 알려 주고 from the local이 원인으로 짚어요.
  distractorsKo: ['국소마취제 때문에 LAST일 가능성이 높아 걱정돼요.', '국소마취제 때문에 경련이 올까 걱정돼요.']
  blank: local ← ['saline', 'local', 'oxygen', 'mask']
  decoy: from the sedation
    decoy@0: from the sedation this could be LAST from the local.
    decoy@1: I'm worried from the sedation LAST from the local.
    decoy@2: I'm worried this could be from the sedation from the local.
    decoy@3: I'm worried this could be LAST from the sedation.

### 16.4 — B와 다른 필드: why, blank
지금:
  en: Let's stop and prepare the lipid emulsion now.
  ko: 지금 멈추고 지질 유제를 준비합시다.
  chunks: Let's stop / and prepare / the lipid emulsion / now / .
  goal: 2 · tag: 대응 제안 · icon: siren
  why: Let's stop and prepare에서 stop과 prepare를 and로 이어 순서를 말해요. 주입을 멈추자는 말과 지질 유제를 가져오는 일은 누구나 할 수 있고, 쓸지는 마취과가 정해요.
  distractorsKo: ['지금 멈추고 지질 유제와 흡인기를 준비합시다.', '멈춘 뒤 지질 유제를 펌프에 겁시다.']
  blank: prepare ← ['prepare', 'cauterize', 'ventilate', 'sedate']
  decoy: and gently
    decoy@0: and gently and prepare the lipid emulsion now.
    decoy@1: Let's stop and gently the lipid emulsion now.
    decoy@2: Let's stop and prepare and gently now.
    decoy@3: Let's stop and prepare the lipid emulsion and gently.
검토 B가 본 옛 값:
  en: Let's stop and prepare the lipid emulsion now.
  ko: 지금 멈추고 지질 유제를 준비합시다.
  chunks: Let's stop / and prepare / the lipid emulsion / now / .
  goal: 2 · tag: 대응 제안 · icon: siren
  why: Let's stop and prepare에서 stop과 prepare를 and로 이어 순서를 말해요. 끝의 now가 지금 바로 한다는 점을 강조해요.
  distractorsKo: ['지금 멈추고 지질 유제와 흡인기를 준비합시다.', '멈춘 뒤 지질 유제를 펌프에 겁시다.']
  blank: prepare ← ['prepare', 'freeze', 'wrap', 'paint']
  decoy: and gently

### 뉘앙스 16·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-tinnitus
    - w-muscle
    - w-twitch
    - w-stop
    - w-lipid
    cue: You are the nurse. The patient says her ears are ringing, and you see her muscles twitch. The anesthesiologist is beside you.
    scale:
    - She seems a bit uneasy, but it's probably nothing serious.
    - She mentioned her ears feel a little funny right now.
    - Ringing ears and twitching — I'm worried this is LAST.
    answerAt: 2
    why: 이명과 근육 떨림은 국소마취제 독성의 초기 징후일 수 있어요. 흐리게 말하거나 '별일 아닐 거예요'라고 줄이지 말고, 본 징후와 걱정을 분명히 말해요. 주입을 멈추자는 말과 도움 요청은 누구나 할 수 있고, 지질 유제를 쓸지는 마취과가 정해요. 정확한 절차는 기관 정책을 따라요.
    example: She has tinnitus and muscle twitching — I'm worried about LAST.
    exKo: 이명과 근육 떨림이 있어요 — LAST가 걱정돼요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-tinnitus
    - w-muscle
    - w-twitch
    - w-stop
    - w-lipid
    cue: You are the nurse. The patient says her ears are ringing, and you see her muscles twitch. The anesthesiologist is beside you.
    scale:
    - She says her ears are ringing and she's twitching.
    - Her ears are ringing, so we should stop the injection now.
    - Stop the injection now and give her the lipid emulsion.
    answerAt: 0
    why: 본 징후를 본 대로 정확히 보고하는 게 간호사의 첫 역할이고, 걱정되면 독성이 의심된다는 말도 함께 해요. 주입을 멈출지, 지질 유제를 쓸지 정하는 건 마취과예요. 간호사는 이어서 도움을 부르고 지질 유제를 가져와요(기관 정책).

### 뉘앙스 16·1 context — B와 다름
지금:
    kind: context
    words:
    - w-lipid
    word: lipid
    ko: 지질
    scenes:
    - who: 간호사 → 마취과 의사
      icon: speech
      en: The lipid emulsion is here — tell me when you want it.
      ok: true
    - who: 차트 기록
      icon: board
      en: Lipid emulsion brought to bedside per local anesthetic toxicity protocol.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: Lipid is a kind of fat, doctor — it goes in the vein for this.
      ok: false
      fix: The lipid emulsion is at the bedside — say when.
    why: 뜻은 셋 다 '지질'이에요. 차트에는 사실만 적지만, 위기 순간 마취과 의사에게 '지질은 지방의 한 종류예요'라고 설명하면 가르치는 말투라 어색하고 시간도 걸려요. 어디에 있고 언제 쓸지 말하라고 짧게 알려요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-lipid
    word: lipid
    ko: 지질
    scenes:
    - who: 간호사 → 마취과 의사
      icon: speech
      en: The lipid emulsion is here — tell me when you want it.
      ok: true
    - who: 차트 기록
      icon: board
      en: Lipid emulsion brought to bedside per local anesthetic toxicity protocol.
      ok: true
    - who: 간호사 → 마취과 의사 (가르치듯)
      icon: speech
      en: Lipid is a kind of fat, doctor — it goes in the vein for this, okay?
      ok: false
      fix: The lipid emulsion is at the bedside — say when.
    why: 뜻은 셋 다 '지질'이에요. 차트에는 사실만 적지만, 위기 순간 마취과 의사에게 '지질은 지방의 한 종류예요, 알겠죠?'라고 설명하면 가르치는 말투라 어색하고 시간도 걸려요. 어디에 있고 언제 쓸지 말하라고 짧게 알려요.

### 뉘앙스 16·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-lipid
    - w-emulsion
    - w-call
    - w-help
    who: 간호사 → 마취과 의사 · 이명과 떨림을 본 뒤
    icon: speech
    before:
    - ''
    - I think she's just anxious, so let's keep going.
    - ''
    options:
    - I'll get the lipid emulsion and call for help.
    - I think she's just anxious, so let's keep going.
    - I'll push the lipid emulsion myself right now.
    answer: I'll get the lipid emulsion and call for help.
    notes:
      I think she's just anxious, so let's keep going.: 초기 징후를 불안으로 돌려 위험 신호를 놓친다.
      I'll get the lipid emulsion and call for help.: 지질 유제를 가져오고 도움을 부르는 간호사의 몫이다. 쓸지는 마취과 의사가 정한다.
      I'll push the lipid emulsion myself right now.: 지질 유제를 쓸지는 마취과 의사가 정하는데 간호사가 혼자 주겠다는 말이다.
    why: 국소마취제 독성이 의심되면 간호사는 도움을 부르고 지질 유제를 가져와요. 쓸지 정하는 건 마취과 의사예요.
    ko: 지질 유제를 가져오고 도움을 부를게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-lipid
    - w-emulsion
    - w-call
    - w-help
    who: 간호사 → 마취과 의사 · 이명과 떨림을 본 뒤
    icon: speech
    before:
    - ''
    - I think she's just anxious, so let's keep going.
    - ''
    options:
    - I think she's just anxious, so let's keep going.
    - I'll get the lipid emulsion and call for help.
    - Let's stop the injection and give the lipid emulsion.
    answer: I'll get the lipid emulsion and call for help.
    notes:
      I think she's just anxious, so let's keep going.: 초기 징후를 불안으로 돌려 위험 신호를 놓친다.
      I'll get the lipid emulsion and call for help.: 지질 유제를 가져오고 도움을 부르는 간호사의 몫이다. 쓸지는 마취과 의사가 정한다.
      Let's stop the injection and give the lipid emulsion.: 주입 중단과 지질 유제 투여는 마취과 의사가 결정하는데 간호사가 하자고 정하는 말이다.
    why: 국소마취제 독성이 의심되면 간호사는 도움을 부르고 지질 유제를 가져와요. 쓸지 정하는 건 마취과 의사예요.
    ko: 지질 유제를 가져오고 도움을 부를게요

### order 16 — B와 다름
지금:
  ko 국소마취제 전신독성 4문장 순서 · why 증상과 걱정을 보고하고, 주입을 멈추며 도움을 요청하고, 도움이 오는 동안 간호사가 지질 유제를 가져오며 경련에 대비하고, 그걸 준비해 둔 채 변화를 계속 알리는 순서예요.
  - She has tinnitus and muscle twitching — I'm worried about LAST. | 이명과 근육 떨림이 있어요 — LAST가 걱정돼요 | 보고
  - Let's stop the injection and call for help. | 주입을 멈추고 도움을 요청합시다 | 멈춤
  - While help comes, I'll get the lipid emulsion and prepare for seizures. | 도움이 오는 동안 지질 유제를 가져오고 경련에 대비할게요 | 준비
  - With the lipid ready, I'll keep calling out her heart rate and twitching. | 지질 유제를 준비해 둔 채 심박수와 떨림을 계속 말씀드릴게요 | 감시
검토 B가 본 옛 order:
  ko 국소마취제 전신독성 4문장 순서 · why 증상과 걱정을 보고하고, 주입을 멈추며 도움을 요청하고, 도움이 오는 동안 간호사가 지질 유제를 가져오며 경련에 대비하고, 그걸 준비해 둔 채 변화를 계속 알리는 순서예요.
  - She has tinnitus and muscle twitching — I'm worried about LAST. | 이명과 근육 씰룩거림이 있어요 — LAST가 걱정돼요 | 보고
  - Let's stop the injection and call for help. | 주입을 멈추고 도움을 요청합시다 | 멈춤
  - While help comes, I'll get the lipid emulsion and prepare for seizures. | 도움이 오는 동안 지질 유제를 가져오고 경련에 대비할게요 | 준비
  - With the lipid ready, I'll keep calling out her heart rate and twitching. | 지질 유제를 준비해 둔 채 심박수와 씰룩거림을 계속 말씀드릴게요 | 감시

## 17. 급성 서맥 심정지 위험 — seed 바뀜, 전부 실음
- persona: Dr. Brian Alcott (마취과 의사) · mood panic · 신속하고 결단력 있음 · 짧게 지시한다 · role colleague
- tagline: The spinal's in — how's her heart rate doing?
- brief: 급성 서맥으로 심정지 위험이 있는 환자에게 대응하세요.
- goals: ['급성 서맥을 심정지 위험으로 인지한다', 'atropine과 응급 장비를 신속히 준비한다']
- keyPhrases: ['Her heart rate is in the 30s and dropping.', "I'll grab the atropine and the crash cart right now.", "I'll set up for pacing if the atropine doesn't work."]
- 바뀐 seed 필드: tagline, goals, keyPhrases
  - 옛 persona: 마취과 의사 · panic · 신속하고 결단력 있음 · 짧게 지시한다
  - 옛 tagline: Her heart rate just dropped into the 30s — grab atropine, we can't let this stall.
  - 옛 goals: ['급성 서맥을 심정지 위험으로 인지한다', 'atropine 투여와 응급 장비를 신속히 준비한다']
  - 옛 keyPhrases: ['Her heart rate is in the 30s and dropping.', "Let's give atropine now and get the crash cart.", "Be ready for pacing if she doesn't respond."]

### 17.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Her heart rate is in the 30s and dropping.
  ko: 심박수가 30대로 떨어지고 있어요.
  chunks: Her heart rate / is in / the 30s / and dropping / .
  goal: 1 · tag: 상태 보고 · icon: chartup
  why: Her heart rate is in the 30s로 수치 범위를 먼저 말하고 and dropping으로 방향을 이어요. 구체적인 범위로 보고하면 얼마나 급한지 바로 전해져요.
  distractorsKo: ['심박수가 30대이고 맥이 약해요.', '심박수가 30대로 떨어지고 안색이 창백해요.']
  blank: heart ← ['lung', 'blood', 'brain', 'heart']
  decoy: and irregular
    decoy@0: and irregular is in the 30s and dropping.
    decoy@1: Her heart rate and irregular the 30s and dropping.
    decoy@2: Her heart rate is in and irregular and dropping.
    decoy@3: Her heart rate is in the 30s and irregular.

### 17.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: I'll grab the atropine and the crash cart right now.
  ko: 지금 바로 아트로핀과 응급 카트를 가져올게요.
  chunks: I'll grab / the atropine / and the crash cart / right now / .
  goal: 2 · tag: 대응 보고 · icon: pill
  why: I'll grab은 내가 바로 움직이겠다는 짧은 말이에요. right now가 지금 곧바로 가져온다는 뜻을 더해요. 아트로핀을 쓸지는 마취과가 정해요.
  distractorsKo: ['지금 바로 아트로핀과 응급 카트, 패드를 가져올게요.', '응급 카트를 침대 바로 옆에 붙여 둘게요.']
  blank: crash ← ['linen', 'laundry', 'crash', 'lab']
  decoy: and the meal cart
    decoy@0: and the meal cart the atropine and the crash cart right now.
    decoy@1: I'll grab and the meal cart and the crash cart right now.
    decoy@2: I'll grab the atropine and the meal cart right now.
    decoy@3: I'll grab the atropine and the crash cart and the meal cart.
검토 B가 본 옛 값:
  en: Let's give atropine now and get the crash cart.
  ko: 지금 아트로핀을 주고 크래시 카트를 가져옵시다.
  chunks: Let's give atropine / now and / get the crash / cart / .
  goal: 2 · tag: 대응 제안 · icon: pill
  why: Let's give atropine now and get the crash cart처럼 지금 할 일 둘을 and로 이어요. 약을 쓸지 정하는 일은 마취과의 판단을 따라요.
  distractorsKo: ['지금 아트로핀을 주고 크래시 카트와 패드를 가져옵시다.', '아트로핀을 주면 맥박수를 다시 잽시다.']
  blank: crash ← ['linen', 'laundry', 'crash', 'lab']
  decoy: the ultrasound

### 17.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo
지금:
  en: I'll set up for pacing if the atropine doesn't work.
  ko: 아트로핀이 듣지 않으면 페이싱을 준비할게요.
  chunks: I'll set up / for pacing / if the atropine / doesn't work / .
  goal: 2 · tag: 대비 보고 · icon: monitor
  why: if the atropine doesn't work로 다음 단계로 가는 조건을 붙여요. set up은 준비한다는 말이고, 페이싱을 시작할지는 마취과가 정해요.
  distractorsKo: ['아트로핀이 듣지 않으면 페이싱과 CPR을 준비할게요.', '페이싱 패드가 피부에 잘 붙는지 눌러 볼게요.']
  blank: pacing ← ['singing', 'sneezing', 'pacing', 'sleeping']
  decoy: for questions
    decoy@0: for questions for pacing if the atropine doesn't work.
    decoy@1: I'll set up for questions if the atropine doesn't work.
    decoy@2: I'll set up for pacing for questions doesn't work.
    decoy@3: I'll set up for pacing if the atropine for questions.
검토 B가 본 옛 값:
  en: Be ready for pacing if she doesn't respond.
  ko: 반응이 없으면 페이싱에 대비해 두세요.
  chunks: Be ready / for pacing / if she doesn't respond / .
  goal: 2 · tag: 대비 요청 · icon: pill
  why: Be ready for처럼 명령형 형용사로 준비하라고 말해요. if she doesn't respond가 다음 단계를 쓰는 조건이에요. 상대 의사의 지시로 읽힐 수 있어 이 문장은 상황을 보고 써요.
  distractorsKo: ['반응이 없으면 페이싱과 CPR에 대비해 두세요.', '아트로핀은 이미 들어가는 중이에요.']
  blank: pacing ← ['singing', 'sneezing', 'pacing', 'sleeping']
  decoy: for questions

### 17.3 — B와 다른 필드: 없음
지금:
  en: Her rate keeps dropping into the 30s.
  ko: 맥박수가 계속 30대로 떨어지고 있어요.
  chunks: Her rate keeps / dropping / into the 30s / .
  goal: 1 · tag: 상태 보고 · icon: chartup
  why: keeps dropping은 한 번이 아니라 계속 떨어진다는 뜻이에요. into the 30s로 어느 범위까지 내려갔는지 알려요.
  distractorsKo: ['맥박이 약해지며 30대로 떨어져요.', '맥박수가 30대로 떨어지고 환자가 처져 보여요.']
  blank: rate ← ['appetite', 'rate', 'pain', 'sodium']
  decoy: bouncing
    decoy@0: bouncing dropping into the 30s.
    decoy@1: Her rate keeps bouncing into the 30s.
    decoy@2: Her rate keeps dropping bouncing.

### 17.4 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: The crash cart is here in case she doesn't respond.
  ko: 반응이 없을 경우를 대비해 응급 카트가 여기 있어요.
  chunks: The crash cart / is here / in case / she doesn't respond / .
  goal: 2 · tag: 대비 알림 · icon: pill
  why: The crash cart is here는 지시가 아니라 장비가 곁에 있다고 알리는 말이에요. in case로 어떤 때를 대비하는지 붙여요.
  distractorsKo: ['혈압이 더 떨어질 경우를 대비해 응급 카트가 여기 있어요.', '반응이 없을 경우를 대비해 응급 카트를 열어 뒀어요.']
  blank: respond ← ['respond', 'vomit', 'cough', 'relax']
  decoy: by the way
    decoy@0: by the way is here in case she doesn't respond.
    decoy@1: The crash cart by the way in case she doesn't respond.
    decoy@2: The crash cart is here by the way she doesn't respond.
    decoy@3: The crash cart is here in case by the way.
검토 B가 본 옛 값:
  en: Get the crash cart ready in case she doesn't respond.
  ko: 반응이 없을 경우를 대비해 크래시 카트를 준비해 두세요.
  chunks: Get the crash cart / ready / in case / she doesn't respond / .
  goal: 2 · tag: 대비 요청 · icon: pill
  why: Get ... ready를 먼저 말하고 in case로 이유를 붙여요. she doesn't respond가 카트를 쓸 상황을 가리켜요.
  distractorsKo: ['반응이 없을 경우를 대비해 크래시 카트 바퀴를 풀어 두세요.', '반응이 없을 경우를 대비해 크래시 카트를 열어 두세요.']
  blank: respond ← ['respond', 'vomit', 'cough', 'relax']
  decoy: she vomits

### 뉘앙스 17·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-heart
    - w-rate
    - w-drop
    - w-crash
    - w-cart
    cue: You are at the bedside with the anesthesiologist. Her heart rate keeps dropping.
    scale:
    - Her heart rate seems a little slow, but I think it's probably fine.
    - Her heart rate keeps dropping — I'm bringing the crash cart.
    - Her heart rate is low, so start pacing her right now.
    answerAt: 1
    why: 서맥이 계속 떨어질 때는 본 것을 분명히 말하고 응급 카트를 가져오는 식으로 곁에서 돕는 게 간호사의 역할이에요. 아트로핀 투여와 페이싱 시작은 마취과 의사가 정해요. '괜찮을 거예요'로 줄이면 위기를 놓쳐요.
    example: Her rate keeps dropping into the 30s.
    exKo: 맥박수가 계속 30대로 떨어지고 있어요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-heart
    - w-rate
    - w-drop
    - w-crash
    - w-cart
    cue: You are at the bedside with the anesthesiologist. Her heart rate keeps dropping.
    scale:
    - Her heart rate seems a little slow, but I think it's probably fine.
    - Her heart rate keeps dropping — I'm bringing the crash cart.
    - Her heart rate is low, so start pacing her right now.
    answerAt: 1
    why: 서맥이 계속 떨어질 때는 본 것을 분명히 말하고 응급 카트를 가져오는 식으로 곁에서 돕는 게 간호사의 역할이에요. 아트로핀 투여와 페이싱 시작은 마취과 의사가 정해요. '괜찮을 거예요'로 줄이면 위기를 놓쳐요.

### 뉘앙스 17·1 context — B와 다름
지금:
    kind: context
    words:
    - w-rate
    word: rate
    ko: 맥박수
    scenes:
    - who: 간호사 → 마취과 의사
      icon: speech
      en: Doctor, the rate may be trending slightly down, if you agree.
      ok: false
      fix: Her rate keeps dropping.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: Her rate keeps dropping — I'm getting the crash cart right now.
      ok: true
    - who: 차트 기록
      icon: board
      en: Heart rate dropped; anesthesia at the bedside, crash cart brought.
      ok: true
    why: 뜻은 셋 다 '맥박수'예요. 차트에는 경과를 짧게 쓰지만, 위기 순간 마취과 의사에게 '약간 내려가는 추세일 수도 있는데, 동의하신다면요'처럼 돌려 말하면 위급함이 전해지지 않아요. 지금 떨어지고 있다고 짧게 말해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-rate
    word: rate
    ko: 맥박수
    scenes:
    - who: 간호사 → 마취과 의사 (돌려 말함)
      icon: speech
      en: Doctor, the rate may be trending slightly down, if you agree.
      ok: false
      fix: Her rate keeps dropping.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: Her rate keeps dropping — I'm getting the crash cart right now.
      ok: true
    - who: 차트 기록
      icon: board
      en: Heart rate dropped; anesthesia at the bedside, crash cart brought.
      ok: true
    why: 뜻은 셋 다 '맥박수'예요. 차트에는 경과를 짧게 쓰지만, 위기 순간 마취과 의사에게 '약간 내려가는 추세일 수도 있는데, 동의하신다면요'처럼 돌려 말하면 위급함이 전해지지 않아요. 지금 떨어지고 있다고 짧게 말해요.

### 뉘앙스 17·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-rate
    - w-drop
    - w-keep
    - w-crash
    - w-cart
    who: 간호사 → 마취과 의사 · 맥박이 떨어질 때
    icon: speech
    before:
    - ''
    - I'm sure her rate will come back up on its own in a little while.
    - ''
    options:
    - I'm sure her rate will come back up on its own in a little while.
    - Let's give atropine now and get ready to start pacing.
    - Her rate is still dropping — I'm bringing the crash cart.
    answer: Her rate is still dropping — I'm bringing the crash cart.
    notes:
      I'm sure her rate will come back up on its own in a little while.: 확인되지 않은 낙관으로 위기를 줄여 말한다.
      Let's give atropine now and get ready to start pacing.: 아트로핀과 페이싱은 마취과 의사가 정하는데 간호사가 하자고 정하는 말이다.
      Her rate is still dropping — I'm bringing the crash cart.: 본 것을 분명히 말하고 응급 카트를 가져오는 간호사의 몫이다.
    why: 서맥이 계속되면 간호사는 상황을 분명히 알리고 응급 장비를 가져와요. 아트로핀과 페이싱은 마취과 의사가 정해요.
    ko: 맥박수가 계속 떨어지고 있어요, 지금 응급 카트를 가져올게요

### order 17 — B와 다름
지금:
  ko 급성 서맥 심정지 위험 4문장 순서 · why 심박수 상태를 보고하고, 아트로핀과 카트를 가져오겠다고 알리고, 아트로핀에 반응이 없을 때를 대비해 간호사가 페이싱 패드를 붙인 뒤, 패드를 붙여 둔 채 맥박수를 계속 알리는 순서예요.
  - Her heart rate is in the 30s and dropping. | 심박수가 30대로 떨어지고 있어요 | 보고
  - I'll grab the atropine and the crash cart. | 아트로핀과 응급 카트를 가져올게요 | 대응
  - I'll put pacing pads on in case she doesn't respond to the atropine. | 아트로핀에 반응이 없을 때를 대비해 페이싱 패드를 붙여 둘게요 | 대비
  - With the pads on, I'll keep calling out her rate. | 패드를 붙여 둔 채 맥박수를 계속 말씀드릴게요 | 재평가
검토 B가 본 옛 order:
  ko 급성 서맥 심정지 위험 4문장 순서 · why 심박수 상태를 보고하고, 아트로핀과 카트를 준비하자고 말하고, 그것에 반응이 없을 때를 대비해 간호사가 페이싱 패드를 붙인 뒤, 패드를 붙여 둔 채 맥박수를 계속 알리는 순서예요.
  - Her heart rate is in the 30s and dropping. | 심박수가 30대로 떨어지고 있어요 | 보고
  - Let's give atropine now and get the crash cart. | 지금 아트로핀을 주고 크래시 카트를 가져옵시다 | 대응
  - I'll put pacing pads on in case she doesn't respond to it. | 그것에 반응이 없을 때를 대비해 페이싱 패드를 붙여 둘게요 | 대비
  - With the pads on, I'll keep calling out her rate. | 패드를 붙여 둔 채 맥박수를 계속 말씀드릴게요 | 재평가

## 18. 척추혈종 신경 악화 — seed 바뀜, 전부 실음
- persona: Susan Blythe (53y / Female) · mood panic · 두려움에 다급함 · 증상 악화를 호소한다 · role patient
- tagline: My legs feel weak, and now my back really hurts.
- brief: 척추혈종이 의심되는 신경 악화 환자를 사정하고 긴급 보고하세요.
- goals: ['진행하는 신경 악화와 등 통증을 사정한다', '척추혈종을 의심해 즉시 팀에 보고한다']
- keyPhrases: ['Tell me if the weakness is getting worse or spreading.', 'Can you still move your toes and feel me touch here?', "I'm calling anesthesia right now — this needs quick attention."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 53y / Female · panic · 두려움에 다급함 · 증상 악화를 호소한다
  - 옛 tagline: The numbness in my legs is getting worse and my back is really hurting now.

### 18.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Tell me if the weakness is getting worse or spreading.
  ko: 힘 빠짐이 심해지거나 퍼지면 말씀해 주세요.
  chunks: Tell me / if the weakness / is getting worse / or spreading / .
  goal: 1 · tag: 이상 알림 요청 · icon: bell
  why: Tell me if로 알려 달라는 때를 정하고 getting worse or spreading으로 알릴 변화를 말해요. 힘 빠짐이 심해지거나 퍼지는 것이 가장 중요한 단서예요.
  distractorsKo: ['힘 빠짐이 조금이라도 달라지면 말씀해 주세요.', '힘 빠짐은 척수 신경 쪽 문제와 관련돼요.']
  blank: weakness ← ['hunger', 'thirst', 'boredom', 'weakness']
  decoy: or turning cold
    decoy@0: or turning cold if the weakness is getting worse or spreading.
    decoy@1: Tell me or turning cold is getting worse or spreading.
    decoy@2: Tell me if the weakness or turning cold or spreading.
    decoy@3: Tell me if the weakness is getting worse or turning cold.

### 18.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Can you still move your toes and feel me touch here?
  ko: 아직 발가락을 움직이고 여기 만지는 걸 느끼실 수 있나요?
  chunks: Can you still move / your toes / and feel me / touch here / ?
  goal: 1 · tag: 증상 확인 · icon: magnify
  why: Can you still move와 feel me touch here를 and로 이어 움직임과 감각을 한 질문으로 물어요. still이 앞서 있던 기능이 지금도 남았는지를 묻는 말이에요.
  distractorsKo: ['아직 발가락이 움직이는지 여기를 천천히 만져 봐요.', '아직 발가락을 움직이고 여기 누르는 걸 느끼실 수 있나요?']
  blank: toes ← ['ears', 'lips', 'eyes', 'toes']
  decoy: very loudly
    decoy@0: very loudly your toes and feel me touch here?
    decoy@1: Can you still move very loudly and feel me touch here?
    decoy@2: Can you still move your toes very loudly touch here?
    decoy@3: Can you still move your toes and feel me very loudly?

### 18.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm calling anesthesia right now — this needs quick attention.
  ko: 지금 바로 마취과에 알리고 있어요 — 빠른 조치가 필요해요.
  chunks: I'm calling anesthesia / right now / — this needs / quick attention / .
  goal: 2 · tag: 알림 보고 · icon: siren
  why: I'm calling anesthesia right now와 this needs quick attention을 대시로 이어 알리는 일과 이유를 함께 말해요. 급한 상황이라는 걸 환자에게도 솔직하게 전해요.
  distractorsKo: ['지금 바로 마취과에 알리고 있어요 — 신경 쪽이 걱정돼요.', '지금 바로 마취과에 알리고 있어요 — 마취 상태를 다시 봐야 해요.']
  blank: quick ← ['slow', 'patient', 'quick', 'formal']
  decoy: your glasses
    decoy@0: your glasses right now — this needs quick attention.
    decoy@1: I'm calling anesthesia your glasses — this needs quick attention.
    decoy@2: I'm calling anesthesia right now your glasses quick attention.
    decoy@3: I'm calling anesthesia right now — this needs your glasses.

### 18.3 — B와 다른 필드: 없음
지금:
  en: Tell me if you can still feel your toes.
  ko: 발가락을 아직 느끼실 수 있는지 말씀해 주세요.
  chunks: Tell me / if you can / still feel / your toes / .
  goal: 1 · tag: 증상 확인 · icon: magnify
  why: Tell me if you can still feel처럼 if 절 안에 can still을 넣어 여전히 느끼는지를 묻는 틀이에요. 감각이 남아 있는지는 척추 부위 문제를 가려내는 중요한 단서예요.
  distractorsKo: ['발가락을 아직 느끼실 수 있는지 눈을 감고 말씀해 주세요.', '발가락을 아직 느끼시는지 만져서 확인할게요.']
  blank: toes ← ['lips', 'toes', 'ears', 'nose']
  decoy: your ticket
    decoy@0: your ticket if you can still feel your toes.
    decoy@1: Tell me your ticket still feel your toes.
    decoy@2: Tell me if you can your ticket your toes.
    decoy@3: Tell me if you can still feel your ticket.

### 18.4 — B와 다른 필드: 없음
지금:
  en: This needs quick attention — I'm calling anesthesia now.
  ko: 빠른 조치가 필요해요 — 지금 마취과에 알리고 있어요.
  chunks: This needs quick attention / — I'm calling / anesthesia / now / .
  goal: 2 · tag: 알림 보고 · icon: siren
  why: This needs quick attention을 앞에 두면 왜 알리는지가 먼저 들려요. I'm calling이 진행형이라 지금 하고 있는 일이라는 점을 분명히 해요.
  distractorsKo: ['빠른 확인이 필요해요 — 지금 마취과에 알리고 있어요.', '다리 상태가 걱정돼요 — 지금 마취과에 알리고 있어요.']
  blank: calling ← ['calling', 'thanking', 'charting', 'greeting']
  decoy: a clean sheet
    decoy@0: a clean sheet — I'm calling anesthesia now.
    decoy@1: This needs quick attention a clean sheet anesthesia now.
    decoy@2: This needs quick attention — I'm calling a clean sheet now.
    decoy@3: This needs quick attention — I'm calling anesthesia a clean sheet.

### 뉘앙스 18·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-call
    - w-anesthesia
    - w-worse
    - w-move
    - w-toe
    cue: 'Patient (PACU): "The numbness in my legs is getting worse and my back is really hurting now."'
    scale:
    - It may be the spinal wearing off — let's wait and see.
    - Let me recheck your legs in a little while.
    - I'm calling anesthesia now and staying here with you.
    answerAt: 2
    why: 다리 감각이 나빠지고 등 통증이 심해지는 건 척추혈종 같은 응급 가능성이 있어 지켜보며 기다릴 일이 아니에요. 곁을 지키며 신경 상태를 사정하고 바로 알려요. 평가와 처치 결정은 마취과·의사의 몫이에요.
    example: Can you still move your toes and feel me touch here?
    exKo: 아직 발가락을 움직이고 여기 만지는 걸 느끼실 수 있나요?

### 뉘앙스 18·1 context — B와 다름
지금:
    kind: context
    words:
    - w-weakness
    word: weakness
    ko: 힘 빠짐
    scenes:
    - who: 환자에게
      icon: me
      en: Do you notice any weakness in your legs, and is it spreading?
      ok: true
    - who: 환자에게
      icon: me
      en: Lower extremity motor weakness with ascending sensory level noted.
      ok: false
      fix: I hear the weakness and numbness in your legs are getting worse — I'm calling anesthesia now.
    - who: 간호사 → 마취과 의사 (전화)
      icon: speech
      en: She reports new leg weakness and worsening back pain — please come see her now.
      ok: true
    why: 뜻은 셋 다 '힘이 빠진다'예요. 마취과 의사에게는 새 증상과 악화를 짧게 보고하지만, 다리에 힘이 빠져 겁먹은 환자에게 '하지 운동 약화, 상행 감각 수준'이라고 하면 무슨 말인지 몰라요. 들은 증상을 쉬운 말로 되짚고 바로 알린다고 해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-weakness
    word: weakness
    ko: 힘 빠짐
    scenes:
    - who: 환자에게
      icon: me
      en: Do you notice any weakness in your legs, and is it spreading?
      ok: true
    - who: 같은 환자에게 (전문어)
      icon: me
      en: Lower extremity motor weakness with ascending sensory level noted.
      ok: false
      fix: I hear the weakness and numbness in your legs are getting worse — I'm calling anesthesia now.
    - who: 간호사 → 마취과 의사 (전화)
      icon: speech
      en: She reports new leg weakness and worsening back pain — please come see her now.
      ok: true
    why: 뜻은 셋 다 '힘이 빠진다'예요. 마취과 의사에게는 새 증상과 악화를 짧게 보고하지만, 다리에 힘이 빠져 겁먹은 환자에게 '하지 운동 약화, 상행 감각 수준, 에스컬레이션'이라고 하면 무슨 말인지 몰라요. 들은 증상을 쉬운 말로 되짚고 바로 알린다고 해요.

### 뉘앙스 18·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-call
    - w-anesthesia
    - w-right
    - w-toe
    who: 간호사 → 환자 · 회복실에서 다리가 나빠질 때
    icon: me
    before:
    - ''
    - That's probably just the spinal wearing off, nothing serious.
    - ''
    options:
    - That's probably just the spinal wearing off, nothing serious.
    - I'm checking your legs and calling anesthesia right now.
    - Try to rest now, and I'll check on you again in the morning.
    answer: I'm checking your legs and calling anesthesia right now.
    notes:
      I'm checking your legs and calling anesthesia right now.: 다리 상태를 사정하며 바로 마취과에 알린다. 환자 곁에서 하는 일이다.
      That's probably just the spinal wearing off, nothing serious.: 확인하기 전에 마취가 풀리는 중이라고 단정해 척추혈종 신호를 놓친다.
      Try to rest now, and I'll check on you again in the morning.: 악화되는 증상을 말한 환자를 쉬게 하고 확인을 미뤄 위험하다.
    why: 다리 감각이 나빠지는 환자에게는 안심시키기 전에 사정하고 바로 알려요. 기다리거나 아침으로 미루지 않아요.
    ko: 다리를 확인하고 지금 바로 마취과에 알릴게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-call
    - w-anesthesia
    - w-right
    - w-toe
    who: 간호사 → 환자 · 회복실에서 다리가 나빠질 때
    icon: me
    before:
    - ''
    - That's probably just the spinal wearing off, nothing serious.
    - ''
    options:
    - I'm checking your legs and calling anesthesia right now.
    - That's probably just the spinal wearing off, nothing serious.
    - Try to rest now, and I'll check on you again in the morning.
    answer: I'm checking your legs and calling anesthesia right now.
    notes:
      I'm checking your legs and calling anesthesia right now.: 다리 상태를 사정하며 바로 마취과에 알린다. 환자 곁에서 하는 일이다.
      That's probably just the spinal wearing off, nothing serious.: 확인하기 전에 마취가 풀리는 중이라고 단정해 척추혈종 신호를 놓친다.
      Try to rest now, and I'll check on you again in the morning.: 악화되는 증상을 말한 환자를 쉬게 하고 확인을 미뤄 위험하다.
    why: 다리 감각이 나빠지는 환자에게는 안심시키기 전에 사정하고 바로 알려요. 기다리거나 아침으로 미루지 않아요.
    ko: 다리를 확인하고 지금 바로 마취과에 알릴게요

### order 18 — B와 같음
지금:
  ko 척추혈종 신경 악화 4문장 순서 · why 움직임과 감각을 확인하고, 그 결과로 급하다며 바로 알리고, 연락하는 동안 힘 빠짐이 심해지거나 퍼지면 말해 달라고 한 뒤, 곁에서 그걸 지켜보겠다고 하는 순서예요.
  - Can you still move your toes and feel me touch here? | 아직 발가락을 움직이고 여기 만지는 걸 느끼실 수 있나요 | 확인
  - That tells me this needs quick attention — I'm calling anesthesia now. | 그걸 보니 빠른 조치가 필요해요 — 지금 마취과에 알리고 있어요 | 알리기
  - While I call, tell me if the weakness gets worse or spreads. | 제가 연락하는 동안 힘 빠짐이 심해지거나 퍼지면 말씀해 주세요 | 다시 확인
  - I'm right beside you, watching your legs for that. | 바로 곁에서 그걸 살피며 다리를 지켜보고 있어요 | 곁에 있기

## 19. 경련 발생 대응 — seed 바뀜, 전부 실음
- persona: Dr. Nina Patel (마취과 의사) · mood panic · 집중력 강함 · 지시가 명확하다 · role colleague
- tagline: Something's wrong — he just stopped answering me!
- brief: 경련이 발생한 환자에게 응급 처치를 시행하세요.
- goals: ['경련 발생을 즉시 인지하고 기도를 보호한다', '항경련제 준비와 응급 협조를 시행한다']
- keyPhrases: ["He's seizing — let's protect his head and airway.", "I'm getting suction and oxygen ready.", "I'm calling for help — want me to draw up a benzodiazepine?"]
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 마취과 의사 · panic · 집중력 강함 · 지시가 명확하다
  - 옛 tagline: He's seizing — protect his head and get suction and airway ready now.
  - 옛 keyPhrases: ["He's seizing — let's protect his head and airway.", 'Get suction and oxygen ready.', "I'll draw up a benzodiazepine — call for help."]

### 19.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: He's seizing — let's protect his head and airway.
  ko: 경련이 왔어요 — 머리와 기도를 보호합시다.
  chunks: He's seizing / — let's protect / his head / and airway / .
  goal: 1 · tag: 대응 제안 · icon: siren
  why: He's seizing으로 지금 벌어지는 일을 먼저 말하고 let's protect로 함께 할 일을 이어요. 머리와 기도를 하나로 묶어 가장 중요한 두 곳을 알려요.
  distractorsKo: ['경련이 왔어요 — 머리와 기도를 지키고 시간을 잽시다.', '또 경련이에요 — 머리와 기도를 보호합시다.']
  blank: seizing ← ['seizing', 'singing', 'dancing', 'laughing']
  decoy: and the calendar
    decoy@0: and the calendar — let's protect his head and airway.
    decoy@1: He's seizing and the calendar his head and airway.
    decoy@2: He's seizing — let's protect and the calendar and airway.
    decoy@3: He's seizing — let's protect his head and the calendar.

### 19.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: I'm getting suction and oxygen ready.
  ko: 흡인기와 산소를 준비할게요.
  chunks: I'm getting / suction and oxygen / ready / .
  goal: 2 · tag: 준비 보고 · icon: siren
  why: I'm getting ... ready는 부탁이 아니라 내가 지금 준비한다고 알리는 말이에요. 장비 이름 둘을 and로 이어 빠르게 전해요.
  distractorsKo: ['흡인기와 백 마스크를 준비할게요.', '흡인기를 켜서 바로 건넬게요.']
  blank: suction ← ['scissors', 'tape', 'linen', 'suction']
  decoy: suction and gently
    decoy@0: suction and gently suction and oxygen ready.
    decoy@1: I'm getting suction and gently ready.
    decoy@2: I'm getting suction and oxygen suction and gently.
검토 B가 본 옛 값:
  en: Get suction and oxygen ready.
  ko: 흡인기와 산소를 준비해 주세요.
  chunks: Get suction / and oxygen / ready / .
  goal: 2 · tag: 준비 요청 · icon: siren
  why: Get ... ready는 지금 준비하라는 짧은 명령형이에요. 장비 이름 둘을 and로 이어 빠르게 말해요.
  distractorsKo: ['흡인기와 산소가 오면 켜 주세요.', '흡인기와 산소는 침대 머리맡에 둬요.']
  blank: suction ← ['scissors', 'tape', 'linen', 'suction']
  decoy: the stretcher

### 19.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo, blank
지금:
  en: I'm calling for help — want me to draw up a benzodiazepine?
  ko: 도움을 요청할게요 — 벤조디아제핀을 준비할까요?
  chunks: I'm calling / for help / — want me / to draw up / a benzodiazepine / ?
  goal: 2 · tag: 대응 질문 · icon: siren
  why: I'm calling for help로 도움 요청을 먼저 알리고 want me to로 약을 준비할지 물어요. 항경련제를 쓸지는 마취과가 정해서 간호사는 묻고 준비해요.
  distractorsKo: ['도움을 요청할게요 — 벤조디아제핀을 가져올까요?', '도움을 요청할게요 — 벤조디아제핀 용량을 복창할까요?']
  blank: draw ← ['fold', 'wrap', 'draw', 'tie']
  decoy: a bath towel
    decoy@0: a bath towel for help — want me to draw up a benzodiazepine?
    decoy@1: I'm calling a bath towel — want me to draw up a benzodiazepine?
    decoy@2: I'm calling for help a bath towel to draw up a benzodiazepine?
    decoy@3: I'm calling for help — want me a bath towel a benzodiazepine?
    decoy@4: I'm calling for help — want me to draw up a bath towel?
검토 B가 본 옛 값:
  en: I'll draw up a benzodiazepine — call for help.
  ko: 벤조디아제핀을 준비할게요 — 도움을 요청해 주세요.
  chunks: I'll draw up / a benzodiazepine / — call / for help / .
  goal: 2 · tag: 대응 보고 · icon: siren
  why: I'll draw up과 call for help를 대시로 이어 약 준비와 도움 요청을 함께 말해요. 약을 쓸지와 도움 요청을 누가 하는지는 상황에 따라 달라서 이 문장은 상황을 보고 써요.
  distractorsKo: ['벤조디아제핀을 가져올게요 — 도움을 요청해 주세요.', '벤조디아제핀 준비를 도울게요 — 도움을 요청해 주세요.']
  blank: draw ← ['hide', 'drop', 'draw', 'lock']
  decoy: a bath towel

### 19.3 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: I'm protecting his head while he's seizing.
  ko: 경련하는 동안 머리를 보호하고 있어요.
  chunks: I'm protecting / his head / while / he's seizing / .
  goal: 1 · tag: 대응 보고 · icon: siren
  why: I'm protecting으로 지금 내가 하는 일을 알려요. while he's seizing이 언제의 일인지 붙여요.
  distractorsKo: ['경련하는 동안 바로 곁을 지키고 있어요.', '경련하는 동안 팔다리가 떨리고 있어요.']
  blank: seizing ← ['sleeping', 'seizing', 'coughing', 'vomiting']
  decoy: of the sheet
    decoy@0: of the sheet his head while he's seizing.
    decoy@1: I'm protecting of the sheet while he's seizing.
    decoy@2: I'm protecting his head of the sheet he's seizing.
    decoy@3: I'm protecting his head while of the sheet.
검토 B가 본 옛 값:
  en: Protect his head while he's seizing.
  ko: 경련이 있는 동안 머리를 보호하세요.
  chunks: Protect his head / while he's / seizing / .
  goal: 1 · tag: 대응 요청 · icon: siren
  why: Protect his head while he's seizing처럼 while 절로 언제까지 하는지 말해요. 짧은 명령형이라 급할 때 쓰기 좋아요.
  distractorsKo: ['경련이 있는 동안 머리와 팔을 보호하세요.', '경련이 있는 동안 팔다리가 떨려요.']
  blank: seizing ← ['sleeping', 'seizing', 'coughing', 'vomiting']
  decoy: his sheet

### 19.4 — B와 다른 필드: 없음
지금:
  en: Let's get oxygen and suction ready right away.
  ko: 산소와 흡인기를 바로 준비합시다.
  chunks: Let's get oxygen / and suction ready / right away / .
  goal: 2 · tag: 준비 제안 · icon: siren
  why: Let's get ... ready right away에서 right away가 지금 바로 한다는 뜻을 더해요. 장비 이름 둘을 먼저 말해서 무엇을 챙길지 분명해요.
  distractorsKo: ['산소와 흡인기가 오면 연결합시다.', '산소와 흡인기를 침대 왼쪽에 준비합시다.']
  blank: oxygen ← ['gloves', 'oxygen', 'tape', 'forms']
  decoy: and a vase ready
    decoy@0: and a vase ready and suction ready right away.
    decoy@1: Let's get oxygen and a vase ready right away.
    decoy@2: Let's get oxygen and suction ready and a vase ready.

### 뉘앙스 19·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-suction
    - w-oxygen
    - w-ready
    - w-benzodiazepine
    cue: The patient has a seizure on the table. The anesthesiologist is managing him, and you are beside them.
    scale:
    - Um, should I go and find someone?
    - He's shaking a lot — is there anything I can do?
    - Suction and oxygen are ready — what do you need?
    answerAt: 2
    why: 경련이 오면 간호사는 곁에서 다치지 않게 보호하고, 흡인기와 산소를 준비하고, 도움을 불러요. 자리를 뜨거나 막연히 묻기만 하지 않아요. 항경련제는 마취과 의사가 정하니 준비한 것을 말하고 '무엇이 필요하세요?'라고 물어요.
    example: Let's get oxygen and suction ready right away.
    exKo: 산소와 흡인기를 바로 준비합시다.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-suction
    - w-oxygen
    - w-ready
    - w-benzodiazepine
    cue: The patient has a seizure on the table. The anesthesiologist is managing him, and you are beside them.
    scale:
    - Suction and oxygen are ready — what do you need?
    - I'll draw up a benzodiazepine now without waiting.
    - Give him a benzodiazepine now before it gets worse.
    answerAt: 0
    why: 경련이 오면 간호사는 다치지 않게 보호하고, 흡인기와 산소를 준비하고, 도움을 불러요. 항경련제는 마취과 의사가 결정하니 간호사는 '무엇이 필요하세요?'라고 묻고 요청이 오면 준비해요.

### 뉘앙스 19·1 context — B와 다름
지금:
    kind: context
    words:
    - w-suction
    word: suction
    ko: 흡인
    scenes:
    - who: 간호사 → 마취과 의사
      icon: speech
      en: Suction, the machine that pulls fluid from the mouth, is here.
      ok: false
      fix: Suction and oxygen are ready — what else do you need?
    - who: 차트 기록
      icon: board
      en: Seizure noted; suction and oxygen set up at the bedside, airway protected.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: I have suction and oxygen at the bedside, ready to use.
      ok: true
    why: 뜻은 셋 다 '흡인'이에요. 차트에는 사실로 짧게 적지만, 경련이 난 순간 마취과 의사에게 '흡인은 입에서 액체를 빼는 기계예요'라고 설명하면 가르치는 말투라 어색하고 시간을 써요. 무엇이 준비됐는지와 더 필요한 것을 짧게 말해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-suction
    word: suction
    ko: 흡인
    scenes:
    - who: 간호사 → 마취과 의사
      icon: speech
      en: I have suction and oxygen at the bedside, ready to use.
      ok: true
    - who: 차트 기록
      icon: board
      en: Seizure noted; suction and oxygen set up at the bedside, airway protected.
      ok: true
    - who: 간호사 → 마취과 의사 (가르치듯)
      icon: speech
      en: Suction, the machine that pulls fluid from the mouth, is here, okay?
      ok: false
      fix: Suction and oxygen are ready — what else do you need?
    why: 뜻은 셋 다 '흡인'이에요. 차트에는 사실로 짧게 적지만, 경련이 난 순간 마취과 의사에게 '흡인은 입에서 액체를 빼는 기계예요, 알겠죠?'라고 설명하면 가르치는 말투라 어색하고 시간을 써요. 무엇이 준비됐는지와 더 필요한 것을 짧게 말해요.

### 뉘앙스 19·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-protect
    - w-seize
    - w-call
    - w-help
    who: 간호사 → 마취과 의사 · 경련이 시작됐을 때
    icon: speech
    before:
    - ''
    - I'll step back for now and wait until it stops on its own.
    - ''
    options:
    - I'll step back for now and wait until it stops on its own.
    - I'm protecting his head and I'm calling for help now.
    - Hold him down firmly so that he can't move at all.
    answer: I'm protecting his head and I'm calling for help now.
    notes:
      I'll step back for now and wait until it stops on its own.: 경련 중인 환자 곁을 떠나 보호와 도움 요청을 놓친다.
      I'm protecting his head and I'm calling for help now.: 머리를 보호하고 도움을 부르는, 경련 중 간호사가 하는 일이다.
      Hold him down firmly so that he can't move at all.: 경련 중에 몸을 눌러 붙잡으면 다칠 수 있어 하지 않는다.
    why: 경련 중에는 환자를 다치지 않게 보호하고 도움을 불러요. 몸을 누르거나 곁을 떠나지 않아요.
    ko: 머리를 보호하고 도움을 부르고 있어요

### order 19 — B와 같음
지금:
  ko 경련 발생 대응 4문장 순서 · why 경련을 알리며 머리와 기도를 보호하자고 하고, 상대가 머리를 잡는 동안 간호사가 도움을 요청하고, 도움이 오는 동안 흡인기와 산소를 준비한 뒤, 준비되면 지시에 따라 약을 준비하는 순서예요.
  - He's seizing — let's protect his head and airway. | 경련이 왔어요 — 머리와 기도를 보호합시다 | 알림
  - While you hold his head, I'm calling for help now. | 머리를 잡아 주시는 동안 지금 도움을 요청할게요 | 도움 요청
  - While help comes, I'll get suction and oxygen ready. | 도움이 오는 동안 흡인기와 산소를 준비할게요 | 장비
  - With those ready, I'll draw up a benzodiazepine on your order. | 그게 준비되면 지시하시는 대로 벤조디아제핀을 준비할게요 | 약 준비

## 20. 블록 실패 전신마취 전환 — seed 바뀜, 전부 실음
- persona: Kevin Ashford (41y / Male) · mood anxious · 갑작스러운 변화에 당황함 · 상황을 확인하려 한다 · role patient
- tagline: I can still feel my legs — does that mean you'll put me all the way to sleep now?
- brief: 부위마취 실패로 전신마취 전환이 필요한 환자의 걱정을 듣고 마취과 의사의 설명으로 이어 주세요.
- goals: ['블록이 충분하지 않았음을 알리고 전환 설명을 마취과 의사에게 잇는다', '잠든 뒤에도 팀이 곁에 있음을 알려 안심시킨다']
- keyPhrases: ["The spinal didn't give us enough coverage.", "The anesthesiologist will explain the switch — it's for your comfort and safety.", "You'll be fully asleep, and the team will watch you closely."]
- 바뀐 seed 필드: tagline, brief, goals, keyPhrases
  - 옛 persona: 41y / Male · anxious · 갑작스러운 변화에 당황함 · 상황을 확인하려 한다
  - 옛 tagline: So the spinal isn't working — does that mean you'll put me all the way to sleep now?
  - 옛 brief: 부위마취 실패로 전신마취 전환이 필요한 환자에게 설명하세요.
  - 옛 goals: ['부위마취 실패와 전신마취 전환의 이유를 설명한다', '환자를 안심시키고 전환에 동의를 확인한다']
  - 옛 keyPhrases: ["The spinal didn't give us enough coverage.", "For your comfort and safety, we'll switch to general anesthesia.", "You'll be fully asleep and won't feel anything."]

### 20.0 (keyPhrase) — B와 다른 필드: blank
지금:
  en: The spinal didn't give us enough coverage.
  ko: 척추마취로는 충분한 범위를 주지 못했어요.
  chunks: The spinal didn't give us / enough / coverage / .
  goal: 1 · tag: 상황 설명 · icon: faceWorried
  why: The spinal didn't give us enough coverage처럼 we를 쓰면 환자 탓이 아니라 우리 쪽 결과라는 느낌이 들어요. enough는 부족했다는 정도를 알려요.
  distractorsKo: ['척추마취로는 충분한 시간을 주지 못했어요.', '척추마취로는 충분한 이완을 주지 못했어요.']
  blank: spinal ← ['spinal', 'monitor', 'sedative', 'catheter']
  decoy: relaxation
    decoy@0: relaxation enough coverage.
    decoy@1: The spinal didn't give us relaxation coverage.
    decoy@2: The spinal didn't give us enough relaxation.
검토 B가 본 옛 값:
  en: The spinal didn't give us enough coverage.
  ko: 척추마취로는 충분한 범위를 주지 못했어요.
  chunks: The spinal didn't give us / enough / coverage / .
  goal: 1 · tag: 상황 설명 · icon: faceWorried
  why: The spinal didn't give us enough coverage처럼 we를 쓰면 환자 탓이 아니라 우리 쪽 결과라는 느낌이 들어요. enough는 부족했다는 정도를 알려요.
  distractorsKo: ['척추마취로는 충분한 시간을 주지 못했어요.', '척추마취로는 충분한 이완을 주지 못했어요.']
  blank: spinal ← ['spinal', 'epidural', 'sedative', 'catheter']
  decoy: relaxation

### 20.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: The anesthesiologist will explain the switch — it's for your comfort and safety.
  ko: 전환은 마취과 의사가 설명해 드릴 거예요 — 편안함과 안전을 위한 거예요.
  chunks: The anesthesiologist / will explain / the switch / — it's for your comfort and safety / .
  goal: 1 · tag: 전환 안내 · icon: shield
  why: The anesthesiologist will explain으로 전환을 설명할 사람을 먼저 알려요. it's for your comfort and safety는 결과를 약속하지 않고 왜 바꾸는지를 말해요.
  distractorsKo: ['전환은 마취과 의사가 설명해 드릴 거예요 — 궁금한 점을 모두 물어보세요.', '전환은 마취과 의사가 결정해요 — 저는 곁에서 손을 잡고 있을게요.']
  blank: safety ← ['gauze', 'wristband', 'tubing', 'safety']
  decoy: the stretcher
    decoy@0: the stretcher will explain the switch — it's for your comfort and safety.
    decoy@1: The anesthesiologist the stretcher the switch — it's for your comfort and safety.
    decoy@2: The anesthesiologist will explain the stretcher — it's for your comfort and safety.
    decoy@3: The anesthesiologist will explain the switch the stretcher.
검토 B가 본 옛 값:
  en: For your comfort and safety, we'll switch to general anesthesia.
  ko: 편안함과 안전을 위해 전신마취로 전환하겠습니다.
  chunks: For your comfort / and safety / , we'll switch / to general anesthesia / .
  goal: 1 · tag: 전환 설명 · icon: shield
  why: For your comfort and safety처럼 이유를 먼저 말하면 환자가 결정을 받아들이기 쉬워요. 전환을 정하고 설명하는 일은 마취과가 해서 이 문장은 상황을 보고 써요.
  distractorsKo: ['수술 진행을 위해 전신마취로 전환하겠습니다.', '편안함과 안전을 위해 다음 주로 수술을 미루겠습니다.']
  blank: general ← ['local', 'regional', 'topical', 'general']
  decoy: to light sedation

### 20.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo
지금:
  en: You'll be fully asleep, and the team will watch you closely.
  ko: 완전히 잠드시고, 팀이 곁에서 자세히 지켜볼 거예요.
  chunks: You'll be / fully asleep / , and the team / will watch you closely / .
  goal: 2 · tag: 감시 안내 · icon: magnify
  why: You'll be fully asleep으로 어떤 상태가 되는지 말하고 the team will watch you closely로 잠든 뒤에도 팀이 지켜본다고 알려요. 느낌을 약속하지 않고 팀이 하는 일을 말해요.
  distractorsKo: ['완전히 잠드시고, 팀이 곁에서 호흡을 지켜볼 거예요.', '잠드시기까지 팀이 곁에서 말을 걸어 드릴 거예요.']
  blank: fully ← ['bravely', 'loudly', 'fully', 'proudly']
  decoy: will call you shortly
    decoy@0: will call you shortly fully asleep, and the team will watch you closely.
    decoy@1: You'll be will call you shortly, and the team will watch you closely.
    decoy@2: You'll be fully asleep will call you shortly will watch you closely.
    decoy@3: You'll be fully asleep, and the team will call you shortly.
검토 B가 본 옛 값:
  en: You'll be fully asleep and won't feel anything.
  ko: 완전히 잠드셔서 아무것도 느끼지 않으실 거예요.
  chunks: You'll be fully asleep / and won't feel / anything / .
  goal: 2 · tag: 감각 안내 · icon: faceWorried
  why: You'll be fully asleep과 won't feel anything을 and로 이어 결과를 말해요. 약속처럼 들리는 말은 장면에 따라 달라서 이 문장은 상황을 보고 써요.
  distractorsKo: ['완전히 잠드실 때까지 옆에서 손을 잡을게요.', '완전히 잠드셔서 편안히 수술을 받으실 거예요.']
  blank: fully ← ['bravely', 'loudly', 'fully', 'proudly']
  decoy: and won't hear

### 20.3 — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo, blank
지금:
  en: The anesthesiologist will talk with you about general anesthesia.
  ko: 전신마취에 대해서는 마취과 의사가 말씀드릴 거예요.
  chunks: The anesthesiologist / will talk with you / about / general anesthesia / .
  goal: 1 · tag: 설명 연결 · icon: speech
  why: The anesthesiologist will로 누가 설명할지 밝혀요. 간호사가 전환을 알리거나 정하지 않고 이어 주는 말이에요.
  distractorsKo: ['회복실에 대해서는 마취과 의사가 말씀드릴 거예요.', '전신마취 동의서는 마취과 의사가 가져올 거예요.']
  blank: anesthesiologist ← ['gastroenterologist', 'dermatologist', 'anesthesiologist', 'rheumatologist']
  decoy: for the surgeon
    decoy@0: for the surgeon will talk with you about general anesthesia.
    decoy@1: The anesthesiologist for the surgeon about general anesthesia.
    decoy@2: The anesthesiologist will talk with you for the surgeon general anesthesia.
    decoy@3: The anesthesiologist will talk with you about for the surgeon.
검토 B가 본 옛 값:
  en: We'll switch to general anesthesia for your safety.
  ko: 안전을 위해 전신마취로 전환하겠습니다.
  chunks: We'll switch / to general anesthesia / for your safety / .
  goal: 1 · tag: 전환 설명 · icon: shield
  why: We'll switch to를 쓰면 방향이 바뀐다는 뜻이 분명히 들려요. for your safety로 이유를 끝에 붙여요.
  distractorsKo: ['편안함을 위해 전신마취로 전환하겠습니다.', '안전을 위해 전신마취 준비를 하겠습니다.']
  blank: safety ← ['speed', 'schedule', 'safety', 'convenience']
  decoy: for the surgeon

### 20.4 — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo
지금:
  en: Once you're fully asleep, the anesthesiologist stays with you.
  ko: 완전히 잠드시면 마취과 의사가 계속 곁에 있어요.
  chunks: Once / you're fully asleep / , the anesthesiologist / stays with you / .
  goal: 2 · tag: 안심 · icon: handshake2
  why: Once로 때를 먼저 말하고 누가 곁에 있는지 알려요. 아무것도 못 느낀다고 장담하지 않고 누가 함께하는지를 말해요.
  distractorsKo: ['완전히 잠드시면 순회 간호사가 계속 곁에 있어요.', '완전히 잠드시면 마취과 의사가 호흡을 살펴요.']
  blank: asleep ← ['afraid', 'asleep', 'anxious', 'alone']
  decoy: with the mask
    decoy@0: with the mask you're fully asleep, the anesthesiologist stays with you.
    decoy@1: Once with the mask, the anesthesiologist stays with you.
    decoy@2: Once you're fully asleep with the mask stays with you.
    decoy@3: Once you're fully asleep, the anesthesiologist with the mask.
검토 B가 본 옛 값:
  en: You won't feel anything once you're fully asleep.
  ko: 완전히 잠드시면 아무것도 느끼지 않으실 거예요.
  chunks: You won't feel anything / once / you're fully asleep / .
  goal: 2 · tag: 감각 안내 · icon: faceWorried
  why: Once you're fully asleep으로 시점을 말한 뒤 You won't feel anything을 붙여요. 약속처럼 들리는 말은 장면에 따라 달라서 이 문장은 상황을 보고 써요.
  distractorsKo: ['완전히 잠드시면 수술이 시작될 거예요.', '완전히 잠드시면 마취과 선생님이 지켜보실 거예요.']
  blank: asleep ← ['afraid', 'asleep', 'anxious', 'alone']
  decoy: with the mask

### 뉘앙스 20·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-general
    - w-anesthesia
    - w-switch
    - w-coverage
    cue: 'Patient: "I can still feel my legs — does that mean you''ll put me all the way to sleep now?"'
    scale:
    - I'm not sure — you'll have to ask someone else.
    - The anesthesiologist will explain the switch and your options.
    - I'll explain the whole general anesthesia plan to you myself.
    answerAt: 1
    why: 전신마취로 바꿀지는 마취과 의사가 결정하고 설명하고 동의를 받아요. 간호사는 환자의 질문을 듣고 곁에서 지지하며 마취과 의사가 설명하도록 이어 줘요. '잘 모르니 다른 사람에게 물어보세요'처럼 넘기거나 간호사가 직접 설명하는 것은 모두 맞지 않아요.
    example: The spinal didn't give us enough coverage.
    exKo: 척추마취로는 충분한 범위를 주지 못했어요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-general
    - w-anesthesia
    - w-switch
    - w-coverage
    cue: 'Patient: "So the spinal isn''t working — does that mean you''ll put me all the way to sleep now?"'
    scale:
    - It's already decided, so there's nothing to discuss.
    - The anesthesiologist will explain the plan and your options.
    - I'll explain the whole general anesthesia plan to you myself.
    answerAt: 1
    why: 전신마취로 바꿀지는 마취과 의사가 결정하고 설명하고 동의를 받아요. 간호사는 환자의 질문을 듣고 곁에서 지지하며 마취과 의사가 설명하도록 이어 줘요. '이미 정해졌어요'나 간호사가 직접 설명하는 것은 모두 맞지 않아요.

### 뉘앙스 20·1 context — B와 다름
지금:
    kind: context
    words:
    - w-general
    word: general
    ko: 전신의
    scenes:
    - who: 간호사 → 마취과 의사
      icon: speech
      en: He's asking about general anesthesia, so he'd like to hear the plan from you.
      ok: true
    - who: 환자에게
      icon: me
      en: The anesthesiologist will talk with you about general anesthesia, and I'll be right here.
      ok: true
    - who: 환자에게
      icon: me
      en: Neuraxial block failure requires conversion to general endotracheal anesthesia.
      ok: false
      fix: If the spinal isn't enough, the anesthesiologist will talk with you about general anesthesia.
    why: 뜻은 셋 다 '전신마취'예요. 마취과 의사와는 짧게 주고받아도 되지만, 불안한 환자에게 '신경축 차단 실패로 기관내 삽관 전신마취 전환이 필요하다'고 하면 무슨 말인지 몰라 더 놀라요. 쉬운 말로 마취과 의사가 설명하고 곁에 있겠다고 알려요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-general
    word: general
    ko: 전신의
    scenes:
    - who: 환자에게 (전문어)
      icon: me
      en: Neuraxial block failure requires conversion to general endotracheal anesthesia.
      ok: false
      fix: If the spinal isn't enough, the anesthesiologist will talk with you about general anesthesia.
    - who: 환자에게
      icon: me
      en: The anesthesiologist will talk with you about general anesthesia, and I'll be right here.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She's asking about general anesthesia, so she'd like to hear the plan from you.
      ok: true
    why: 뜻은 셋 다 '전신마취'예요. 마취과 의사와는 짧게 주고받아도 되지만, 불안한 환자에게 '신경축 차단 실패로 기관내 삽관 전신마취 전환이 필요하다'고 하면 무슨 말인지 몰라 더 놀라요. 쉬운 말로 마취과 의사가 설명하고 곁에 있겠다고 알려요.

### 뉘앙스 20·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-general
    - w-anesthesia
    - w-switch
    who: 간호사 → 환자 · 전신마취를 물을 때
    icon: me
    before:
    - ''
    - Yes, we're switching you over now, and you won't feel a single thing.
    - ''
    options:
    - Yes, we're switching you over now, and you won't feel a single thing.
    - I can't discuss that with you, because it isn't part of my job here.
    - I hear you — the anesthesiologist will explain the switch, and I'm right here.
    answer: I hear you — the anesthesiologist will explain the switch, and I'm right here.
    notes:
      Yes, we're switching you over now, and you won't feel a single thing.: 전환 결정과 결과 장담을 간호사가 하는 말이라 지킬 수 없는 약속이 된다.
      I can't discuss that with you, because it isn't part of my job here.: 질문을 거부해 환자가 무시당한다고 느끼고 마취과 의사와의 연결도 끊긴다.
      I hear you — the anesthesiologist will explain the switch, and I'm right here.: 걱정을 들었다고 하고 설명은 마취과 의사가 한다고 연결하며 곁에 있다고 알린다.
    why: 전신마취 전환은 마취과 의사가 설명해요. 간호사는 걱정을 듣고 연결하며 곁에 있어요.
    ko: 걱정되시죠, 전환은 마취과 의사가 설명해 드릴 거고 저는 바로 곁에 있어요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-general
    - w-anesthesia
    - w-switch
    who: 간호사 → 환자 · 전신마취를 물을 때
    icon: me
    before:
    - ''
    - Yes, you'll be completely asleep, and you won't feel a single thing.
    - ''
    options:
    - Yes, you'll be completely asleep, and you won't feel a single thing.
    - I can't discuss that with you, because it isn't part of my job here.
    - I hear you — the anesthesiologist will explain, and I'm right here.
    answer: I hear you — the anesthesiologist will explain, and I'm right here.
    notes:
      Yes, you'll be completely asleep, and you won't feel a single thing.: 전환 결정과 결과 장담을 간호사가 하는 말이라 지킬 수 없는 약속이 된다.
      I can't discuss that with you, because it isn't part of my job here.: 질문을 거부해 환자가 무시당한다고 느끼고 마취과 의사와의 연결도 끊긴다.
      I hear you — the anesthesiologist will explain, and I'm right here.: 걱정을 들었다고 하고 설명은 마취과 의사가 한다고 연결하며 곁에 있다고 알린다.
    why: 전신마취 전환은 마취과 의사가 설명해요. 간호사는 걱정을 듣고 연결하며 곁에 있어요.
    ko: 걱정되시죠, 마취과 의사가 설명해 드릴 거고 저는 바로 곁에 있어요

### order 20 — B와 같음
지금:
  ko 블록 실패 전신마취 전환 4문장 순서 · why 부족했다는 상황을 설명하고, 그래서 마취과 선생님이 전신마취를 설명할 거라고 알리고, 그 전에 궁금한 점을 묻고, 그 질문을 꼭 전하겠다고 하는 순서예요.
  - The spinal didn't give us enough coverage. | 척추마취로는 충분한 범위를 주지 못했어요 | 설명
  - So the anesthesiologist will talk with you about general anesthesia. | 그래서 마취과 선생님이 전신마취에 대해 말씀드릴 거예요 | 전환
  - Before they do, what questions do you have about it? | 선생님이 말씀하시기 전에 그것에 대해 궁금한 점이 있으세요 | 질문
  - I'll make sure they hear every one of them. | 그 질문 하나하나를 선생님이 꼭 듣게 할게요 | 전달

