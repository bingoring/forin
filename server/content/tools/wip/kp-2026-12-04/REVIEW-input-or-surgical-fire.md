# or-surgical-fire — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 101개, 뉘앙스 60문항, order 20장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].


## 0. 화재 삼각 요소 인지 — seed 바뀜, 전부 실음
- persona: Sarah Klein (Scrub Tech / Female) · mood neutral · 꼼꼼하고 안전 지향적 · 시작 전에 묻는다 · role colleague
- tagline: Before we start, anything we should cover on fire safety for this case?
- brief: 산소 발화원 연료의 화재 삼각 요소를 팀과 함께 인지하세요.
- goals: ['화재 삼각의 세 요소를 인지한다', '팀과 위험 요소를 공유한다']
- keyPhrases: ["Let's identify our oxidizer, ignition source, and fuel.", 'High oxygen plus the Bovie is our main fire risk here.', 'Everyone should know where those three elements are.']
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Female · neutral · 꼼꼼하고 안전 지향적 · 차분히 브리핑한다
  - 옛 tagline: Before we start, let's make sure we're all aware of the oxygen, the Bovie, and the drapes as our fire triangle.

### 0.0 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's identify our oxidizer, ignition source, and fuel.
  ko: 산화제, 발화원, 가연물을 하나씩 짚어 봅시다.
  chunks: Let's identify / our oxidizer / , ignition source / , and fuel / .
  goal: 1 · tag: 삼각 요소 · icon: fire
  why: Let's...로 팀 전체의 일로 묶고, 세 요소를 나란히 불러 하나라도 빠지면 불이 나지 않는다는 화재 삼각의 틀을 줘요.
  distractorsKo: ['산화제, 발화원, 가연물을 하나씩 떼어 놓읍시다.', '이 세 가지가 함께 화재 삼각을 이룹니다.']
  blank: oxidizer ← ['oxidizer', 'extinguisher', 'sterilizer', 'irrigation']
  decoy: our coat hooks
    decoy@0: our coat hooks our oxidizer, ignition source, and fuel.
    decoy@1: Let's identify our coat hooks, ignition source, and fuel.
    decoy@2: Let's identify our oxidizer our coat hooks, and fuel.
    decoy@3: Let's identify our oxidizer, ignition source our coat hooks.
검토 B가 본 옛 값:
  en: Let's identify our oxidizer, ignition source, and fuel.
  ko: 산화제, 발화원, 그리고 가연물을 확인합시다.
  chunks: Let's identify / our oxidizer / , ignition source / , and fuel / .
  goal: 1 · tag: 삼각 요소 · icon: fire
  why: Let's...로 팀 전체의 일로 묶고, 세 요소를 나란히 불러 하나라도 빠지면 불이 나지 않는다는 화재 삼각의 틀을 줘요.
  distractorsKo: ['산화제, 발화원, 그리고 가연물을 서로 떼어 놓읍시다.', '이 세 가지가 함께 화재 삼각을 이룹니다.']
  blank: oxidizer ← ['oxidizer', 'extinguisher', 'sterilizer', 'irrigation']
  decoy: our coat hooks

### 0.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: High oxygen plus the Bovie is our main fire risk here.
  ko: 고농도 산소와 보비(전기소작기)가 이 자리의 주된 화재 위험입니다.
  chunks: High oxygen / plus the Bovie / is our main fire risk / here / .
  goal: 1 · tag: 위험 지목 · icon: siren
  why: plus로 두 요소를 더해 보여 줘서, 산소와 소작기가 만나는 지점이 위험임을 한 문장에 담아요.
  distractorsKo: ['보비는 전기로 조직을 지지고 자르는 데 쓰는 기구입니다.', '고농도 산소, 보비, 알코올 소독제가 이 자리의 주된 화재 위험입니다.']
  blank: Bovie ← ['suction', 'Bovie', 'retractor', 'stapler']
  decoy: plus the lights
    decoy@0: plus the lights plus the Bovie is our main fire risk here.
    decoy@1: High oxygen plus the lights is our main fire risk here.
    decoy@2: High oxygen plus the Bovie plus the lights here.
    decoy@3: High oxygen plus the Bovie is our main fire risk plus the lights.

### 0.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Everyone should know where those three elements are.
  ko: 이 세 요소가 어디 있는지 모두 알아야 합니다.
  chunks: Everyone should know / where those three elements / are / .
  goal: 2 · tag: 위치 공유 · icon: pushpin
  why: should로 단정 대신 팀의 기대를 말하고, where로 이름뿐 아니라 위치까지 알아야 한다고 요구해요.
  distractorsKo: ['이 세 요소가 어디 있는지 모두 들어야 합니다.', '이 세 요소는 항상 함께 있을 때 위험합니다.']
  blank: elements ← ['exits', 'alarms', 'elements', 'switches']
  decoy: Everyone should sign
    decoy@0: Everyone should sign where those three elements are.
    decoy@1: Everyone should know Everyone should sign are.
    decoy@2: Everyone should know where those three elements Everyone should sign.

### 0.3 — B와 다른 필드: chunks
지금:
  en: Let's stay aware of the fire triangle throughout the case.
  ko: 케이스 내내 화재 삼각을 계속 인지합시다.
  chunks: Let's / stay aware / of the fire triangle / throughout the case / .
  goal: 1 · tag: 계속 인지 · icon: bulb
  why: throughout the case로 시작할 때 한 번이 아니라 수술이 끝날 때까지라는 기간을 못 박아요.
  distractorsKo: ['케이스 내내 화재 삼각을 서로 짚어 줍시다.', '화재 삼각은 케이스 도중에도 바뀔 수 있습니다.']
  blank: throughout ← ['before', 'after', 'outside', 'throughout']
  decoy: of our lockers
    decoy@0: of our lockers stay aware of the fire triangle throughout the case.
    decoy@1: Let's of our lockers of the fire triangle throughout the case.
    decoy@2: Let's stay aware of our lockers throughout the case.
    decoy@3: Let's stay aware of the fire triangle of our lockers.
검토 B가 본 옛 값:
  en: Let's stay aware of the fire triangle throughout the case.
  ko: 케이스 내내 화재 삼각을 계속 인지합시다.
  chunks: Let's stay aware / of the fire triangle / throughout / the case / .
  goal: 1 · tag: 계속 인지 · icon: bulb
  why: throughout the case로 시작할 때 한 번이 아니라 수술이 끝날 때까지라는 기간을 못 박아요.
  distractorsKo: ['케이스 내내 화재 삼각을 서로 짚어 줍시다.', '화재 삼각은 케이스 도중에도 바뀔 수 있습니다.']
  blank: throughout ← ['before', 'after', 'outside', 'throughout']
  decoy: of our lockers

### 0.4 — B와 다른 필드: 없음
지금:
  en: I'll point out the oxidizer, the ignition source, and the fuel.
  ko: 산화제, 발화원, 가연물을 짚어 드릴게요.
  chunks: I'll point out / the oxidizer / , the ignition source / , and the fuel / .
  goal: 2 · tag: 직접 짚기 · icon: pushpin
  why: I'll point out은 말로만이 아니라 손으로 가리켜 위치를 보여 주겠다는 약속이라, 듣는 쪽이 눈으로 확인할 수 있어요.
  distractorsKo: ['산화제, 발화원, 가연물을 칠판에 적어 드릴게요.', '산화제, 발화원, 가연물을 그려 드릴게요.']
  blank: ignition source ← ['ignition source', 'fire blanket', 'suction tubing', 'light handle']
  decoy: the anesthesia cart
    decoy@0: the anesthesia cart the oxidizer, the ignition source, and the fuel.
    decoy@1: I'll point out the anesthesia cart, the ignition source, and the fuel.
    decoy@2: I'll point out the oxidizer the anesthesia cart, and the fuel.
    decoy@3: I'll point out the oxidizer, the ignition source the anesthesia cart.

### 뉘앙스 0·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-oxygen
    - w-bovie
    - w-fire
    cue: '순회간호사 → 수술팀: 시작 전에 화재 위험이 어디서 오는지 팀이 같은 그림을 보게 하려고, 요소를 이름으로 짚어 말한다.'
    scale:
    - Let's stay careful with fire today.
    - Let's watch the oxygen and the Bovie.
    - Let's name oxygen, Bovie, and drapes.
    answerAt: 2
    why: 화재는 산화제(산소)·발화원(소작기)·가연물(드레이프 등)이 한곳에 모일 때 난다는 틀이 화재 삼각이에요. 막연히 조심하자는 말보다 세 요소를 이름으로 짚어야 팀이 무엇을 떼어 놓아야 하는지 알아요.
    example: Let's name oxygen, Bovie, and drapes before we start.
    exKo: 시작 전에 산소, 보비, 드레이프를 하나씩 짚어 봅시다.

### 뉘앙스 0·1 context — B와 같음
지금:
    kind: context
    words:
    - w-fire
    - w-risk
    word: fire risk
    ko: 화재 위험
    scenes:
    - who: 순회간호사 → 수술팀
      icon: me
      en: High oxygen plus the Bovie raises our fire risk here.
      ok: true
    - who: 수술 기록
      icon: board
      en: Fire risk reviewed with the team before the first incision.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: 'Your fire risk is elevated: oxidizer, ignition source, and fuel are all present.'
      ok: false
      fix: Because you'll get extra oxygen, we take extra care to keep sparks away.
    why: 의료진끼리는 화재 위험의 세 요소를 그대로 말해도 돼요. 하지만 환자에게 같은 말을 풀이 없이 쓰면 겁만 주고 무슨 뜻인지 남지 않아요. 환자에게는 우리가 무엇을 조심하는지를 쉬운 말로 알려 줘요.

### 뉘앙스 0·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-identify
    - w-oxidizer
    - w-ignition
    - w-source
    - w-fuel
    who: 순회간호사 → 수술팀 · 시작 전 화재 삼각 확인
    icon: me
    before:
    - ''
    - Don't forget the fire triangle — you all know it.
    - ''
    options:
    - Don't forget the fire triangle — you all know it.
    - Let's identify our oxidizer, ignition source, and fuel.
    - Fire's unlikely, so we can skip the triangle.
    answer: Let's identify our oxidizer, ignition source, and fuel.
    notes:
      Don't forget the fire triangle — you all know it.: 알고 있다고 넘겨 버려서 실제로 무엇이 이 방의 요소인지 짚지 않는다.
      Let's identify our oxidizer, ignition source, and fuel.: 함께 하자고 청하면서 세 요소를 이름으로 짚는다. 팀이 같은 목록을 보게 된다.
      Fire's unlikely, so we can skip the triangle.: 확률을 낮게 보고 점검을 건너뛰게 한다. 위험을 줄이는 말이 아니라 점검을 빼는 말이다.
    why: 같은 수술팀에게는 '우리 함께'로 시작해 요소를 이름으로 짚는 말이 부담도 적고 점검도 남아요.
    ko: 산화제, 발화원, 가연물을 같이 짚어 봅시다
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-identify
    - w-oxidizer
    - w-ignition
    - w-source
    - w-fuel
    who: 순회간호사 → 수술팀 · 시작 전 화재 삼각 확인
    icon: me
    before:
    - ''
    - Don't forget the fire triangle — you all know it.
    - ''
    options:
    - Don't forget the fire triangle — you all know it.
    - Let's identify our oxidizer, ignition source, and fuel.
    - Fire's unlikely, so we can skip the triangle.
    answer: Let's identify our oxidizer, ignition source, and fuel.
    notes:
      Don't forget the fire triangle — you all know it.: 알고 있다고 넘겨 버려서 실제로 무엇이 이 방의 요소인지 짚지 않는다.
      Let's identify our oxidizer, ignition source, and fuel.: 함께 하자고 청하면서 세 요소를 이름으로 짚는다. 팀이 같은 목록을 보게 된다.
      Fire's unlikely, so we can skip the triangle.: 확률을 낮게 보고 점검을 건너뛰게 한다. 위험을 줄이는 말이 아니라 점검을 빼는 말이다.
    why: 같은 수술팀에게는 '우리 함께'로 시작해 요소를 이름으로 짚는 말이 부담도 적고 점검도 남아요.
    ko: 산화제, 발화원, 가연물이 어디 있는지 같이 확인합시다

### order 0 — B와 같음
지금:
  ko 화재 삼각 공유 4문장 순서 · why 세 요소를 먼저 이름 붙이고, 그중 가장 큰 위험을 짚은 뒤, 위치를 모두가 알게 하고, 마지막에 케이스 내내 인지하자고 닫아요.
  - Let's identify our oxidizer, ignition source, and fuel. | 산화제, 발화원, 가연물부터 확인합시다 | 요소
  - Of those, high oxygen plus the Bovie is our main risk. | 그중 고농도 산소와 보비가 가장 큰 위험이에요 | 위험
  - So everyone should know where both of them are. | 그러니 둘 다 어디 있는지 모두 알아야 해요 | 위치
  - Knowing where they are, let's stay aware of them all case long. | 어디 있는지 알았으니 케이스 내내 계속 인지합시다 | 지속

## 1. 산소 농도 확인 — seed 바뀜, 전부 실음
- persona: Anthony Russo (Anesthesiologist / Male) · mood neutral · 신중하고 협조적 · 명료하게 확인한다 · role colleague
- tagline: We're almost ready to start — anything you need from me before the surgeon cuts?
- brief: 수술 시작 전 고농도 산소 여부를 확인하세요.
- goals: ['현재 산소 농도를 확인한다', '고농도 산소의 위험을 인지한다']
- keyPhrases: ["What's the current oxygen concentration?", "Can we lower the FiO2 if it's clinically safe?", "Let's document the oxygen level before we begin."]
- 바뀐 seed 필드: tagline
  - 옛 persona: Anesthesiologist / Male · neutral · 신중하고 협조적 · 명료하게 확인한다
  - 옛 tagline: Can we confirm what FiO2 the patient's running at before the surgeon starts cutting?

### 1.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: What's the current oxygen concentration?
  ko: 현재 산소 농도가 어떻게 되나요?
  chunks: What's / the current / oxygen concentration / ?
  goal: 1 · tag: 농도 질문 · icon: monitor
  why: What's로 수치를 직접 묻는 열린 질문이라 '예·아니오'가 아니라 숫자가 대답으로 돌아와요.
  distractorsKo: ['현재 산소 농도가 어디에 적혀 있나요?', '산소 농도는 언제 바꾸셨나요?']
  blank: current ← ['previous', 'current', 'average', 'maximum']
  decoy: the alarm
    decoy@0: the alarm the current oxygen concentration?
    decoy@1: What's the alarm oxygen concentration?
    decoy@2: What's the current the alarm?

### 1.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Can we lower the FiO2 if it's clinically safe?
  ko: 임상적으로 안전하다면 FiO2를 낮출 수 있을까요?
  chunks: Can we lower / the FiO2 / if it's / clinically safe / ?
  goal: 2 · tag: 조정 요청 · icon: gear
  why: Can we...?로 마취과의 판단을 존중하는 공동 요청 꼴이고, if it's clinically safe가 환자 산소화가 먼저라는 단서예요.
  distractorsKo: ['FiO2를 낮추기 전에 산소포화도를 같이 볼까요?', 'FiO2가 높으면 수술 부위 화재 위험이 커져요.']
  blank: clinically ← ['visibly', 'technically', 'clinically', 'cosmetically']
  decoy: the elevators
    decoy@0: the elevators the FiO2 if it's clinically safe?
    decoy@1: Can we lower the elevators if it's clinically safe?
    decoy@2: Can we lower the FiO2 the elevators clinically safe?
    decoy@3: Can we lower the FiO2 if it's the elevators?

### 1.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's document the oxygen level before we begin.
  ko: 시작 전에 산소 농도를 기록해 둡시다.
  chunks: Let's document / the oxygen level / before we begin / .
  goal: 1 · tag: 수치 기록 · icon: pencil
  why: before we begin이 기록 시점을 시작 전으로 고정해서, 나중에 비교할 기준값을 남겨요.
  distractorsKo: ['시작 전에 산소 농도를 크게 읽읍시다.', '시작 전에 산소 농도 알람을 설정해 둡시다.']
  blank: document ← ['calibrate', 'replace', 'guess', 'document']
  decoy: at the wall outlet
    decoy@0: at the wall outlet the oxygen level before we begin.
    decoy@1: Let's document at the wall outlet before we begin.
    decoy@2: Let's document the oxygen level at the wall outlet.

### 1.3 — B와 다른 필드: ko, distractorsKo
지금:
  en: I'll check the monitor and confirm the number.
  ko: 모니터를 살펴보고 수치를 확인할게요.
  chunks: I'll check / the monitor / and confirm / the number / .
  goal: 1 · tag: 수치 확인 · icon: monitor
  why: check와 confirm을 이어 붙여, 화면을 보는 일과 읽은 값을 맞춰 보는 일을 두 단계로 말해요.
  distractorsKo: ['모니터를 살펴보고 수치를 소리 내어 읽을게요.', '모니터를 켜고 수치를 확인할게요.']
  blank: number ← ['number', 'label', 'valve', 'tubing']
  decoy: on the cart
    decoy@0: on the cart the monitor and confirm the number.
    decoy@1: I'll check on the cart and confirm the number.
    decoy@2: I'll check the monitor on the cart the number.
    decoy@3: I'll check the monitor and confirm on the cart.
검토 B가 본 옛 값:
  en: I'll check the monitor and confirm the number.
  ko: 모니터를 확인하고 수치를 확인할게요.
  chunks: I'll check / the monitor / and confirm / the number / .
  goal: 1 · tag: 수치 확인 · icon: monitor
  why: check와 confirm을 이어 붙여, 화면을 보는 일과 읽은 값을 맞춰 보는 일을 두 단계로 말해요.
  distractorsKo: ['모니터를 확인하고 수치를 소리 내어 읽을게요.', '모니터를 켜고 수치를 확인할게요.']
  blank: number ← ['number', 'label', 'valve', 'tubing']
  decoy: on the cart

### 1.4 — B와 다른 필드: chunks
지금:
  en: We should confirm this before the surgeon starts cutting.
  ko: 집도의가 절개를 시작하기 전에 이걸 확인해야 합니다.
  chunks: We should confirm / this / before / the surgeon starts cutting / .
  goal: 2 · tag: 시점 못박기 · icon: bell
  why: before the surgeon starts cutting으로 확인이 끝나야 하는 시점을 사건 기준으로 말해요.
  distractorsKo: ['집도의가 절개를 시작하기 전에 이걸 소리 내어 읽어야 합니다.', '절개를 시작하면 곧이어 소작기를 쓰게 됩니다.']
  blank: cutting ← ['draping', 'cutting', 'scrubbing', 'charting']
  decoy: the ceiling tiles
    decoy@0: the ceiling tiles this before the surgeon starts cutting.
    decoy@1: We should confirm the ceiling tiles before the surgeon starts cutting.
    decoy@2: We should confirm this the ceiling tiles the surgeon starts cutting.
    decoy@3: We should confirm this before the ceiling tiles.
검토 B가 본 옛 값:
  en: We should confirm this before the surgeon starts cutting.
  ko: 집도의가 절개를 시작하기 전에 이걸 확인해야 합니다.
  chunks: We should confirm / this / before the surgeon / starts cutting / .
  goal: 2 · tag: 시점 못박기 · icon: bell
  why: before the surgeon starts cutting으로 확인이 끝나야 하는 시점을 사건 기준으로 말해요.
  distractorsKo: ['집도의가 절개를 시작하기 전에 이걸 소리 내어 읽어야 합니다.', '절개를 시작하면 곧이어 소작기를 쓰게 됩니다.']
  blank: cutting ← ['draping', 'cutting', 'scrubbing', 'charting']
  decoy: the ceiling tiles

### 뉘앙스 1·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-oxygen
    - w-number
    cue: '순회간호사 → 마취과 의사: 마취과 의사가 한창 산소를 맞추는 중이라 바빠 보인다. 부담 주지 않고 지금 수치만 가볍게 묻는다.'
    scale:
    - Mind sharing the oxygen number?
    - I need the oxygen number now.
    - Tell me the oxygen number right now.
    answerAt: 0
    why: 수치는 마취과 의사가 가장 정확히 알고 있어요. 바쁜 사람에게는 '괜찮으면 알려 주실래요?' 같은 가벼운 부탁이 가장 자연스럽고, 똑같은 질문이라도 몰아세우듯 하면 서로 불편해져요.
    example: Mind sharing the oxygen number when you get a second?
    exKo: 잠깐 여유 되실 때 산소 수치를 알려 주실래요?

### 뉘앙스 1·1 context — B와 같음
지금:
    kind: context
    words:
    - w-oxygen
    - w-level
    word: oxygen level
    ko: 산소 농도
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: Your FiO2 and oxygen level are set per protocol before we begin.
      ok: false
      fix: Before we start, we make sure you're getting the right amount of oxygen.
    - who: 순회간호사 → 마취과 의사
      icon: me
      en: What's the oxygen level on your monitor right now?
      ok: true
    - who: 수술 기록
      icon: board
      en: Oxygen level documented before the case began.
      ok: true
    why: FiO2는 마취과 의사와 나누는 말이에요. 환자에게 같은 정보를 전할 때는 약어와 설정값 대신 '산소를 알맞게 드리고 있다'는 쉬운 말이 맞아요.

### 뉘앙스 1·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-current
    - w-oxygen
    - w-concentration
    who: 순회간호사 → 마취과 의사 · 시작 전 수치 확인
    icon: me
    before:
    - ''
    - Tell me the oxygen concentration right now.
    - ''
    options:
    - What's the current oxygen concentration?
    - Is the oxygen okay or not?
    - Tell me the oxygen concentration right now.
    answer: What's the current oxygen concentration?
    notes:
      What's the current oxygen concentration?: 무엇을 알고 싶은지 분명한 질문이라 마취과 의사가 수치 하나로 바로 답할 수 있다.
      Is the oxygen okay or not?: 묻는 것이 흐려서 수치가 아니라 기분을 답하게 된다. 기록할 수치가 남지 않는다.
      Tell me the oxygen concentration right now.: 뜻은 같지만 명령조라 바쁜 동료에게 거칠게 들린다.
    why: 수치를 묻는 말은 '지금 얼마인가'를 그대로 물을 때 가장 정확해요. 정중하게 묻되 무엇을 묻는지는 분명하게.
    ko: 지금 산소 농도가 어떻게 되나요?

### order 1 — B와 같음
지금:
  ko 산소 농도 확인 4문장 순서 · why 수치를 먼저 묻고, 모니터로 확인한 뒤, 낮출 수 있는지 마취과와 상의하고, 마지막으로 시작 전 값을 기록으로 남겨요.
  - What's the current oxygen concentration? | 현재 산소 농도가 어떻게 되나요? | 질문
  - I'll check the monitor and confirm that number. | 모니터를 확인하고 그 수치를 확인할게요 | 확인
  - With that number, can we lower the FiO2 if it's clinically safe? | 그 수치를 보고 임상적으로 안전하면 FiO2를 낮출 수 있을까요? | 조정
  - Let's document where it ends up before we begin. | 시작 전에 최종 수치를 기록해 둡시다 | 기록

## 2. 소독제 건조 대기 — seed 바뀜, 전부 실음
- persona: Jessica Lane (집도의) · mood neutral · 일을 빨리 진행하려 함 · 바로 다음 단계로 넘어간다 · role colleague
- tagline: Prep's on — let's get the drapes up.
- brief: 알코올 소독제가 완전히 건조되도록 대기 시간을 확보하세요.
- goals: ['소독제 건조 시간을 확보한다', '인화성 증기 위험을 인지한다']
- keyPhrases: ['The prep needs to be fully dry before draping.', "Let's wait the full dry time the manufacturer recommends.", 'Flammable vapors linger if we rush this step.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Scrub Tech / Female · neutral · 성실하고 절차에 충실 · 또박또박 확인한다
  - 옛 tagline: Let's give the alcohol prep the full three minutes to dry before we drape.

### 2.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The prep needs to be fully dry before draping.
  ko: 소독제는 드레이프를 덮기 전에 완전히 말라야 합니다.
  chunks: The prep / needs to be / fully dry / before draping / .
  goal: 1 · tag: 건조 기준 · icon: check
  why: needs to be는 권장이 아니라 필수 조건이고, fully가 거의 마른 상태로는 안 된다는 선을 그어 줘요.
  distractorsKo: ['드레이프를 덮기 전에 건조 시간을 확인해야 합니다.', '소독제는 제조사 사용 설명서를 따라 발라야 합니다.']
  blank: draping ← ['testing', 'counting', 'draping', 'closing']
  decoy: in the cafeteria
    decoy@0: in the cafeteria needs to be fully dry before draping.
    decoy@1: The prep in the cafeteria fully dry before draping.
    decoy@2: The prep needs to be in the cafeteria before draping.
    decoy@3: The prep needs to be fully dry in the cafeteria.

### 2.1 (keyPhrase) — B와 다른 필드: chunks, blank
지금:
  en: Let's wait the full dry time the manufacturer recommends.
  ko: 제조사가 권장하는 건조 시간을 온전히 기다립시다.
  chunks: Let's / wait / the full dry time / the manufacturer recommends / .
  goal: 1 · tag: 건조 대기 · icon: calendar
  why: the full dry time에서 full은 중간에 끊지 말라는 뜻이고, 시간 길이는 제품마다 달라 제조사 사용 설명(IFU)을 따라요.
  distractorsKo: ['제조사가 권장하는 건조 시간을 사용 설명서에서 찾아봅시다.', '제조사마다 소독제의 건조 시간이 다릅니다.']
  blank: manufacturer ← ['supervisor', 'pharmacist', 'resident', 'manufacturer']
  decoy: the full prep kit
    decoy@0: the full prep kit wait the full dry time the manufacturer recommends.
    decoy@1: Let's the full prep kit the full dry time the manufacturer recommends.
    decoy@2: Let's wait the full prep kit the manufacturer recommends.
    decoy@3: Let's wait the full dry time the full prep kit.
검토 B가 본 옛 값:
  en: Let's wait the full dry time the manufacturer recommends.
  ko: 제조사가 권장하는 건조 시간을 온전히 기다립시다.
  chunks: Let's wait / the full dry time / the manufacturer / recommends / .
  goal: 1 · tag: 건조 대기 · icon: calendar
  why: the full dry time에서 full은 중간에 끊지 말라는 뜻이고, 시간 길이는 제품마다 달라 제조사 사용 설명(IFU)을 따라요.
  distractorsKo: ['제조사가 권장하는 건조 시간을 사용 설명서에서 찾아봅시다.', '제조사마다 소독제의 건조 시간이 다릅니다.']
  blank: manufacturer ← ['surgeon', 'pharmacist', 'resident', 'manufacturer']
  decoy: the full prep kit

### 2.2 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Flammable vapors linger if we rush this step.
  ko: 이 단계를 서두르면 인화성 증기가 남습니다.
  chunks: Flammable vapors / linger if we rush / this step / .
  goal: 2 · tag: 이유 설명 · icon: fire
  why: if we rush로 서두르는 경우만 조건으로 걸어, 기다리면 증기가 사라진다는 반대편도 알려 줘요.
  distractorsKo: ['이 단계를 서두르면 소독제 얼룩이 남습니다.', '이 단계를 서두르면 피부 자극이 남습니다.']
  blank: linger ← ['linger', 'vanish', 'spill', 'freeze']
  decoy: the prep pad
    decoy@0: the prep pad linger if we rush this step.
    decoy@1: Flammable vapors the prep pad this step.
    decoy@2: Flammable vapors linger if we rush the prep pad.
검토 B가 본 옛 값:
  en: Flammable vapors linger if we rush this step.
  ko: 서두르면 인화성 증기가 남아 있습니다.
  chunks: Flammable vapors / linger if we rush / this step / .
  goal: 2 · tag: 이유 설명 · icon: fire
  why: if we rush로 서두르는 경우만 조건으로 걸어, 기다리면 증기가 사라진다는 반대편도 알려 줘요.
  distractorsKo: ['서두르면 소독제 얼룩이 남아 있습니다.', '서두르면 피부 자극이 남아 있습니다.']
  blank: linger ← ['linger', 'vanish', 'spill', 'freeze']
  decoy: the prep pad

### 2.3 — B와 다른 필드: 없음
지금:
  en: A few more minutes now can prevent a fire later.
  ko: 지금 몇 분 더 기다리면 나중에 화재를 막을 수 있습니다.
  chunks: A few more minutes / now / can prevent / a fire later / .
  goal: 1 · tag: 기다림 이득 · icon: bulb
  why: A few more minutes now로 지금 드는 작은 비용을 먼저 말하고 later로 큰 이익을 맞세워 설득해요.
  distractorsKo: ['지금 몇 분 더 기다리면 나중에 감염 위험을 줄일 수 있습니다.', '소독제를 바른 자리는 만지지 않고 그대로 둡니다.']
  blank: prevent ← ['cause', 'prevent', 'report', 'detect']
  decoy: a few more drops
    decoy@0: a few more drops now can prevent a fire later.
    decoy@1: A few more minutes a few more drops can prevent a fire later.
    decoy@2: A few more minutes now a few more drops a fire later.
    decoy@3: A few more minutes now can prevent a few more drops.

### 2.4 — B와 다른 필드: 없음
지금:
  en: Let's check for any pooling before we drape.
  ko: 드레이프를 덮기 전에 고인 곳이 없는지 확인합시다.
  chunks: Let's check / for any pooling / before we drape / .
  goal: 2 · tag: 고임 점검 · icon: magnify
  why: for any pooling의 any가 하나도 없어야 한다는 전수 점검의 뉘앙스를 줘요.
  distractorsKo: ['드레이프를 덮기 전에 고인 곳을 닦을 거즈를 챙깁시다.', '고인 소독제는 거즈로 흡수시켜 제거합니다.']
  blank: pooling ← ['static', 'sparks', 'pooling', 'heat']
  decoy: for the room number
    decoy@0: for the room number for any pooling before we drape.
    decoy@1: Let's check for the room number before we drape.
    decoy@2: Let's check for any pooling for the room number.

### 뉘앙스 2·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-prep
    - w-dry
    - w-drape
    cue: '스크럽 → 집도의: 집도의가 곧 드레이프를 덮으려는데 소독제가 아직 덜 말랐다. 지금은 기다려 달라고 분명히 말한다.'
    scale:
    - Go ahead and drape whenever you like.
    - Let's hold off — the prep isn't dry yet.
    - Nobody drapes until I say the prep is dry.
    answerAt: 1
    why: 알코올이 든 소독제는 덜 마른 채로 덮으면 증기가 남아 발화원과 만날 수 있어요. 막 덮으려는 순간에는 이유와 함께 '지금은 기다리자'고 말하는 것이 분명하고도 팀답게 들려요.
    example: Let's hold off — the prep isn't dry yet.
    exKo: 잠깐 기다립시다 — 소독제가 아직 안 말랐어요.

### 뉘앙스 2·1 context — B와 같음
지금:
    kind: context
    words:
    - w-dry
    - w-prep
    word: dry
    ko: 마른
    scenes:
    - who: 스크럽 → 집도의
      icon: me
      en: Let's wait until the prep is completely dry before draping.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: The prep film is not yet dry per the label, so the ignition risk persists.
      ok: false
      fix: We're letting the cleaner dry fully first — it keeps your surgery safe.
    - who: 수술 기록
      icon: board
      en: Prep dry before draping, per the manufacturer's instructions.
      ok: true
    why: 의료진끼리는 '라벨 기준으로 마르지 않았다'처럼 정확한 말이 맞지만, 환자에게는 겁을 주고 이해되지도 않아요. 환자에게는 왜 기다리는지를 쉬운 말로 알려 줘요.

### 뉘앙스 2·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-prep
    - w-wait
    - w-dry
    - w-drape
    who: 스크럽 → 집도의 · 소독제가 아직 안 말랐을 때
    icon: me
    before:
    - ''
    - Wait. Don't drape.
    - ''
    options:
    - Wait. Don't drape.
    - It's probably dry by now, so go ahead.
    - Let's wait until the prep is fully dry before draping.
    answer: Let's wait until the prep is fully dry before draping.
    notes:
      Wait. Don't drape.: 멈추라는 말만 있고 이유가 없어 퉁명스럽다. 왜 기다리는지 알 수 없다.
      It's probably dry by now, so go ahead.: 마르기를 확인하지 않고 괜찮다고 가정한다. 덜 마른 채 덮으면 위험하다.
      Let's wait until the prep is fully dry before draping.: 이유를 함께 말하는 부탁이라 집도의가 이유를 알고 기다린다.
    why: 멈춰 달라고 할 때는 이유를 한 마디 붙이면 같은 팀원이 기분 상하지 않고 바로 따라요.
    ko: 소독제가 완전히 마를 때까지 기다린 뒤에 덮읍시다

### order 2 — B와 다름
지금:
  ko 소독제 건조 4문장 순서 · why 고인 곳부터 확인하고, 닦아 낸 뒤 제조사 건조 시간을 기다리고, 다 말랐는지 묻고, 그다음에야 덮을 수 있어요.
  - Let's check for any pooling before we do anything else. | 다른 걸 하기 전에 고인 곳이 없는지 확인합시다 | 점검
  - Let's blot any of that up, then wait the full dry time. | 고인 건 닦아 내고, 건조 시간을 온전히 기다립시다 | 대기
  - Is the prep fully dry now? | 이제 소독제가 완전히 말랐나요? | 확인
  - If you can confirm it is, we can drape safely. | 그렇다고 확인되면 안전하게 덮을 수 있어요 | 진행
검토 B가 본 옛 order:
  ko 소독제 건조 4문장 순서 · why 고인 곳부터 확인하고, 닦아 낸 뒤 제조사 건조 시간을 기다리고, 다 말랐는지 묻고, 그다음에야 덮을 수 있어요.
  - Let's check for any pooling before we do anything else. | 다른 걸 하기 전에 고인 곳이 없는지 확인합시다 | 점검
  - Blot any of that up, then wait the full dry time. | 고인 건 닦아 내고, 건조 시간을 온전히 기다립시다 | 대기
  - Is the prep fully dry now? | 이제 소독제가 완전히 말랐나요? | 확인
  - If you can confirm it is, we can drape safely. | 그렇다고 확인되면 안전하게 덮을 수 있어요 | 진행

## 3. 소작기 안전 보관 — seed 바뀜, 전부 실음
- persona: Mark Delgado (집도의) · mood neutral · 손이 빠름 · 편한 대로 한다 · role colleague
- tagline: I'll just set the Bovie down on the drape for a sec.
- brief: 사용하지 않는 소작기를 holster에 안전하게 보관하세요.
- goals: ['소작기를 holster에 보관하는 습관을 지킨다', '활성 팁의 화재 위험을 인지한다']
- keyPhrases: ["Let's return the cautery to its holster between uses.", 'An active tip on the drapes is a fire risk.', 'Keeping it holstered protects the whole field.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Surgical Tech / Male · neutral · 침착하고 안전 의식이 높음 · 간결하게 상기시킨다
  - 옛 tagline: When the Bovie's not in use, let's keep it in the holster, not on the drapes.

### 3.0 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's return the cautery to its holster between uses.
  ko: 쓰는 사이사이에는 소작기를 홀스터에 돌려놓읍시다.
  chunks: Let's return / the cautery / to its holster / between uses / .
  goal: 1 · tag: 홀스터 보관 · icon: shield
  why: between uses가 쓰는 순간만이 아니라 쉬는 틈마다 제자리로 돌린다는 습관을 짚어요.
  distractorsKo: ['쓰는 사이사이에는 소작기 팁을 닦아 놓읍시다.', '소작기 펜은 한 번 쓰면 팁이 한동안 뜨겁습니다.']
  blank: cautery ← ['retractor', 'scalpel', 'needle', 'cautery']
  decoy: to its box
    decoy@0: to its box the cautery to its holster between uses.
    decoy@1: Let's return to its box to its holster between uses.
    decoy@2: Let's return the cautery to its box between uses.
    decoy@3: Let's return the cautery to its holster to its box.
검토 B가 본 옛 값:
  en: Let's return the cautery to its holster between uses.
  ko: 쓰지 않을 때는 소작기를 드레이프가 아니라 holster에 돌려놓읍시다.
  chunks: Let's return / the cautery / to its holster / between uses / .
  goal: 1 · tag: 홀스터 보관 · icon: shield
  why: between uses가 쓰는 순간만이 아니라 쉬는 틈마다 제자리로 돌린다는 습관을 짚어요.
  distractorsKo: ['쓰지 않을 때 소작기를 돌려놓을 holster를 점검합시다.', '소작기 홀스터는 수술 부위 가까이에 고정해 두고 쓰는 것이 편합니다.']
  blank: cautery ← ['retractor', 'scalpel', 'needle', 'cautery']
  decoy: to its box

### 3.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: An active tip on the drapes is a fire risk.
  ko: 드레이프 위의 활성 팁은 화재 위험입니다.
  chunks: An active tip / on the drapes / is / a fire risk / .
  goal: 2 · tag: 위험 판정 · icon: siren
  why: on the drapes로 위치를, active로 상태를 짚어 위험이 두 조건이 겹칠 때 생김을 보여 줘요.
  distractorsKo: ['드레이프 위의 젖은 거즈는 감염 위험입니다.', '드레이프 위의 칼날은 찔림 위험입니다.']
  blank: active ← ['active', 'angled', 'aged', 'oversized']
  decoy: on the floor
    decoy@0: on the floor on the drapes is a fire risk.
    decoy@1: An active tip on the floor is a fire risk.
    decoy@2: An active tip on the drapes on the floor a fire risk.
    decoy@3: An active tip on the drapes is on the floor.

### 3.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Keeping it holstered protects the whole field.
  ko: 홀스터에 넣어 두면 수술 부위 전체를 보호합니다.
  chunks: Keeping it holstered / protects / the whole field / .
  goal: 1 · tag: 보관 효과 · icon: shield
  why: protects의 주어를 '넣어 두는 일'로 잡아, 습관의 이익을 한 문장으로 설명해요.
  distractorsKo: ['홀스터에 넣어 두면 수술 부위가 한눈에 정리됩니다.', '홀스터에 넣어 두면 전선이 덜 엉킵니다.']
  blank: protects ← ['blocks', 'protects', 'covers', 'hides']
  decoy: the back table
    decoy@0: the back table protects the whole field.
    decoy@1: Keeping it holstered the back table the whole field.
    decoy@2: Keeping it holstered protects the back table.

### 3.3 — B와 다른 필드: ko, distractorsKo
지금:
  en: I'll holster the Bovie every time I set it down.
  ko: 내려놓을 때마다 보비를 홀스터에 넣을게요.
  chunks: I'll holster / the Bovie / every time / I set it down / .
  goal: 1 · tag: 습관 약속 · icon: handshake2
  why: every time으로 예외 없이를, set it down으로 그 행동이 일어나는 순간을 짚어 반복 조건을 분명히 해요.
  distractorsKo: ['집어 들 때마다 보비를 홀스터에서 꺼낼게요.', '보비 출력은 말씀하시는 대로 맞출게요.']
  blank: holster ← ['polish', 'tape', 'holster', 'bag']
  decoy: at my station
    decoy@0: at my station the Bovie every time I set it down.
    decoy@1: I'll holster at my station every time I set it down.
    decoy@2: I'll holster the Bovie at my station I set it down.
    decoy@3: I'll holster the Bovie every time at my station.
검토 B가 본 옛 값:
  en: I'll holster the Bovie every time I set it down.
  ko: 내려놓을 때마다 보비를 holster에 넣을게요.
  chunks: I'll holster / the Bovie / every time / I set it down / .
  goal: 1 · tag: 습관 약속 · icon: handshake2
  why: every time으로 예외 없이를, set it down으로 그 행동이 일어나는 순간을 짚어 반복 조건을 분명히 해요.
  distractorsKo: ['집어 들 때마다 보비를 holster에서 꺼낼게요.', '보비 출력은 집도의가 말하는 대로 맞출게요.']
  blank: holster ← ['polish', 'tape', 'holster', 'bag']
  decoy: at my station

### 3.4 — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's remind each other to holster the cautery.
  ko: 소작기를 홀스터에 넣자고 서로 상기시킵시다.
  chunks: Let's remind each other / to holster / the cautery / .
  goal: 2 · tag: 서로 상기 · icon: speech
  why: Let's remind each other는 한 사람의 책임이 아니라 팀이 서로를 챙기는 상호 규칙으로 말해요.
  distractorsKo: ['소작기를 홀스터에 넣자고 타임아웃 때 미리 정합시다.', '드레이프 위에 둔 소작기는 실수로 눌려 켜질 수 있습니다.']
  blank: holster ← ['label', 'charge', 'count', 'holster']
  decoy: of the count
    decoy@0: of the count to holster the cautery.
    decoy@1: Let's remind each other of the count the cautery.
    decoy@2: Let's remind each other to holster of the count.
검토 B가 본 옛 값:
  en: Let's remind each other to holster the cautery.
  ko: 소작기를 holster에 넣자고 서로 상기시킵시다.
  chunks: Let's remind each other / to holster / the cautery / .
  goal: 2 · tag: 서로 상기 · icon: speech
  why: Let's remind each other는 한 사람의 책임이 아니라 팀이 서로를 챙기는 상호 규칙으로 말해요.
  distractorsKo: ['소작기를 holster에 넣자고 타임아웃 때 미리 정합시다.', '드레이프 위에 둔 소작기는 실수로 눌려 켜질 수 있습니다.']
  blank: holster ← ['label', 'charge', 'count', 'holster']
  decoy: of the count

### 뉘앙스 3·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-cautery
    - w-holster
    cue: '스크럽 → 집도의: 집도의가 소작기를 막 내려놓으려 한다. 급할 것 없이 가볍게 상기시킨다.'
    scale:
    - Cautery back in the holster, please.
    - Cautery goes in the holster right now.
    - Holster the cautery — it's active on the drape!
    answerAt: 0
    why: 소작기는 쓰지 않을 때 holster에 넣어 두는 것이 수술실의 기본 관행이에요. 평소 상기는 부드럽게, 활성 팁이 드레이프 위에 있을 때만 급하게 외쳐요.
    example: Cautery back in the holster, please.
    exKo: 소작기는 holster에 넣어 주세요.

### 뉘앙스 3·1 context — B와 같음
지금:
    kind: context
    words:
    - w-holster
    word: holster
    ko: 홀스터
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: We holster the Bovie whenever it's idle, so no active tip sits near your drapes.
      ok: false
      fix: We keep the cautery pen in a safe holder whenever it's not in use.
    - who: 스크럽 → 집도의
      icon: me
      en: Let's holster the cautery between uses.
      ok: true
    - who: 수술 기록
      icon: board
      en: Cautery holstered between uses; no active tip on the drapes.
      ok: true
    why: holster와 Bovie는 수술팀이 쓰는 말이에요. 환자에게 풀이 없이 쓰면 무슨 얘기인지 몰라요. 환자에게는 '쓰지 않을 땐 안전하게 보관한다'고 쉬운 말로.

### 뉘앙스 3·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-return
    - w-cautery
    - w-holster
    who: 스크럽 → 집도의 · 소작기를 드레이프에 놓았을 때
    icon: me
    before:
    - ''
    - You laid it on the drapes again — put it away.
    - ''
    options:
    - It's fine on the drapes if the tip is cool.
    - You laid it on the drapes again — put it away.
    - Let's return the cautery to its holster between uses.
    answer: Let's return the cautery to its holster between uses.
    notes:
      It's fine on the drapes if the tip is cool.: 팁이 식었는지 확신할 수 없고, 드레이프 위에 두는 것 자체가 화재 위험이다.
      You laid it on the drapes again — put it away.: '''또''라는 말이 책망으로 들린다. 같은 팀에게는 행동만 짚는 편이 낫다.'
      Let's return the cautery to its holster between uses.: 함께 하자는 말로 부탁해서 기분을 상하게 하지 않고 같은 행동을 요청한다.
    why: 책망 없이 '다 같이 이렇게 하자'로 말하면 습관 이야기가 되어 팀이 쉽게 받아들여요.
    ko: 쓰는 사이사이에는 소작기를 홀스터에 돌려놓읍시다
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-return
    - w-cautery
    - w-holster
    who: 스크럽 → 집도의 · 소작기를 드레이프에 놓았을 때
    icon: me
    before:
    - ''
    - You laid it on the drapes again — put it away.
    - ''
    options:
    - It's fine on the drapes if the tip is cool.
    - You laid it on the drapes again — put it away.
    - Let's return the cautery to its holster between uses.
    answer: Let's return the cautery to its holster between uses.
    notes:
      It's fine on the drapes if the tip is cool.: 팁이 식었는지 확신할 수 없고, 드레이프 위에 두는 것 자체가 화재 위험이다.
      You laid it on the drapes again — put it away.: '''또''라는 말이 책망으로 들린다. 같은 팀에게는 행동만 짚는 편이 낫다.'
      Let's return the cautery to its holster between uses.: 함께 하자는 말로 부탁해서 기분을 상하게 하지 않고 같은 행동을 요청한다.
    why: 책망 없이 '다 같이 이렇게 하자'로 말하면 습관 이야기가 되어 팀이 쉽게 받아들여요.
    ko: 쓰지 않을 때는 소작기를 holster에 돌려놓읍시다

### order 3 — B와 같음
지금:
  ko 소작기 보관 4문장 순서 · why 위험을 먼저 말하고, 보관 규칙을 정한 뒤, 내가 지키겠다고 약속하고, 서로 상기시키자고 팀 습관으로 닫아요.
  - An active tip on the drapes is a fire risk. | 드레이프 위의 활성 팁은 화재 위험입니다 | 위험
  - So let's return the cautery to its holster between uses. | 그러니 쓰지 않을 때는 소작기를 holster에 돌려놓읍시다 | 규칙
  - I'll do that every time I set it down. | 내려놓을 때마다 저부터 그렇게 할게요 | 약속
  - Let's remind each other when one of us forgets. | 누가 깜빡하면 서로 상기시킵시다 | 상기

## 4. 드레이프 산소 고임 방지 — seed 바뀜, 전부 실음
- persona: Rachel Kim (Scrub Tech / Female) · mood neutral · 협조적이고 세심함 · 배치를 묻는다 · role colleague
- tagline: How do you want the drapes set up around the patient's face?
- brief: 드레이프 아래 산소가 고이지 않도록 배치를 조정하세요.
- goals: ['드레이프 아래 산소 축적을 방지한다', '환기를 통해 위험을 낮춘다']
- keyPhrases: ["Let's tent the drapes to prevent oxygen pooling.", 'Trapped oxygen under the drapes raises the fire risk.', 'Good airflow keeps the concentration down.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Female · neutral · 예방 지향적 · 팀에 제안하듯 말한다
  - 옛 tagline: Let's tent the drapes so oxygen doesn't build up around the surgical site.

### 4.0 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's tent the drapes to prevent oxygen pooling.
  ko: 산소가 고이지 않도록 드레이프를 텐트처럼 세웁시다.
  chunks: Let's tent the drapes / to prevent / oxygen pooling / .
  goal: 1 · tag: 텐트 세우기 · icon: shield
  why: to prevent로 목적을 뒤에 붙여 왜 세우는지를 한 문장에 담고, 산소가 고이는 곳이 드레이프 아래임을 전제해요.
  distractorsKo: ['열이 고이지 않도록 드레이프를 텐트처럼 세웁시다.', '산소는 공기보다 조금 무거워서 덮인 곳 아래에 고입니다.']
  blank: tent ← ['tent', 'fold', 'trim', 'warm']
  decoy: oxygen leaking
    decoy@0: oxygen leaking to prevent oxygen pooling.
    decoy@1: Let's tent the drapes oxygen leaking oxygen pooling.
    decoy@2: Let's tent the drapes to prevent oxygen leaking.
검토 B가 본 옛 값:
  en: Let's tent the drapes to prevent oxygen pooling.
  ko: 산소가 수술 부위 주변에 고이지 않도록 드레이프를 텐트처럼 세웁시다.
  chunks: Let's tent the drapes / to prevent / oxygen pooling / .
  goal: 1 · tag: 텐트 세우기 · icon: shield
  why: to prevent로 목적을 뒤에 붙여 왜 세우는지를 한 문장에 담고, 산소가 고이는 곳이 드레이프 아래임을 전제해요.
  distractorsKo: ['드레이프를 텐트처럼 세우기 전에 산소 튜브 위치를 봅시다.', '산소는 공기보다 조금 무거워서 덮인 곳 아래에 고입니다.']
  blank: tent ← ['tent', 'fold', 'trim', 'warm']
  decoy: oxygen leaking

### 4.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Trapped oxygen under the drapes raises the fire risk.
  ko: 드레이프 아래 갇힌 산소는 화재 위험을 높입니다.
  chunks: Trapped oxygen / under the drapes / raises / the fire risk / .
  goal: 1 · tag: 위험 판정 · icon: siren
  why: Trapped oxygen을 주어로 세워, 위험을 만드는 것이 산소가 갇힌 상태라는 점을 짚어요.
  distractorsKo: ['드레이프 아래 갇힌 열은 화상 위험을 높입니다.', '드레이프 아래 갇힌 습기는 피부 손상 위험을 높입니다.']
  blank: under ← ['beside', 'under', 'beyond', 'outside']
  decoy: on the table
    decoy@0: on the table under the drapes raises the fire risk.
    decoy@1: Trapped oxygen on the table raises the fire risk.
    decoy@2: Trapped oxygen under the drapes on the table the fire risk.
    decoy@3: Trapped oxygen under the drapes raises on the table.

### 4.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Good airflow keeps the concentration down.
  ko: 공기 흐름이 좋으면 농도가 낮게 유지됩니다.
  chunks: Good airflow / keeps / the concentration down / .
  goal: 2 · tag: 환기 효과 · icon: chartup
  why: Good airflow를 주어로 세워 사람이 아니라 조건이 농도를 좌우함을 보여 주고, keeps...down은 낮은 채로 붙든다는 뜻이에요.
  distractorsKo: ['공기 흐름이 좋으면 온도가 낮게 유지됩니다.', '공기 흐름이 좋으면 습도가 낮게 유지됩니다.']
  blank: airflow ← ['lighting', 'humidity', 'airflow', 'padding']
  decoy: the volume down
    decoy@0: the volume down keeps the concentration down.
    decoy@1: Good airflow the volume down the concentration down.
    decoy@2: Good airflow keeps the volume down.

### 4.3 — B와 다른 필드: chunks
지금:
  en: Let's leave a small gap so oxygen can vent.
  ko: 산소가 배출되도록 작은 틈을 남겨 둡시다.
  chunks: Let's leave / a small gap / so / oxygen can vent / .
  goal: 2 · tag: 틈 남기기 · icon: compass
  why: so oxygen can vent로 틈을 남기는 목적을 붙여, 틈이 빈틈이 아니라 배출 통로임을 설명해요.
  distractorsKo: ['열이 빠져나가도록 작은 틈을 남겨 둡시다.', '틈으로 빠진 산소는 방 공기와 섞입니다.']
  blank: gap ← ['seam', 'fold', 'pocket', 'gap']
  decoy: a small towel
    decoy@0: a small towel a small gap so oxygen can vent.
    decoy@1: Let's leave a small towel so oxygen can vent.
    decoy@2: Let's leave a small gap a small towel oxygen can vent.
    decoy@3: Let's leave a small gap so a small towel.
검토 B가 본 옛 값:
  en: Let's leave a small gap so oxygen can vent.
  ko: 산소가 배출되도록 작은 틈을 남겨 둡시다.
  chunks: Let's leave / a small gap / so oxygen / can vent / .
  goal: 2 · tag: 틈 남기기 · icon: compass
  why: so oxygen can vent로 틈을 남기는 목적을 붙여, 틈이 빈틈이 아니라 배출 통로임을 설명해요.
  distractorsKo: ['열이 빠져나가도록 작은 틈을 남겨 둡시다.', '틈으로 빠진 산소는 방 공기와 섞입니다.']
  blank: gap ← ['seam', 'fold', 'pocket', 'gap']
  decoy: a small towel

### 4.4 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: I'll check that the drapes are tented before we start.
  ko: 시작 전에 드레이프가 텐트처럼 세워졌는지 확인할게요.
  chunks: I'll check / that the drapes / are tented / before we start / .
  goal: 1 · tag: 사전 점검 · icon: magnify
  why: that절에 확인할 내용을 통째로 담고, before we start로 확인의 시점을 시작 전으로 잡아요. tented는 드레이프를 텐트처럼 띄워 둔 상태예요.
  distractorsKo: ['시작 전에 드레이프가 텐트처럼 세워졌는지 기록해 둘게요.', '시작 전에 드레이프가 텐트처럼 세워졌는지 물을게요.']
  blank: tented ← ['tented', 'flattened', 'sealed', 'soaked']
  decoy: on the back table
    decoy@0: on the back table that the drapes are tented before we start.
    decoy@1: I'll check on the back table are tented before we start.
    decoy@2: I'll check that the drapes on the back table before we start.
    decoy@3: I'll check that the drapes are tented on the back table.
검토 B가 본 옛 값:
  en: I'll check the drapes for any tenting before we start.
  ko: 시작 전에 드레이프가 텐트 모양인지 확인할게요.
  chunks: I'll check / the drapes / for any tenting / before we start / .
  goal: 1 · tag: 사전 점검 · icon: magnify
  why: for any tenting으로 점검 대상을, before we start로 시점을 한 번에 말해 줘요.
  distractorsKo: ['시작 전에 드레이프가 텐트 모양인지 기록해 둘게요.', '시작 전에 드레이프가 텐트 모양인지 물을게요.']
  blank: tenting ← ['tenting', 'charring', 'heating', 'static']
  decoy: for the badge reader

### 뉘앙스 4·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-drape
    - w-gap
    cue: '순회간호사 → 스크럽: 드레이프가 얼굴 쪽에 바짝 덮여 산소가 갇힐 수 있다. 시작 전에 틈을 남기자고 부탁한다.'
    scale:
    - The drapes look fine to me for now.
    - Let's leave a gap under the drapes.
    - Strip the drapes off and start over.
    answerAt: 1
    why: 드레이프 아래에 갇힌 산소는 화재 위험을 높여요. 문제를 알아챘다면 상황을 평가만 하는 말이나 전부 다시 하라는 과한 말보다, 틈을 남기자는 구체적인 부탁이 팀이 바로 움직이게 해요.
    example: Let's leave a gap under the drapes.
    exKo: 드레이프 아래에 틈을 남겨 둡시다.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-drape
    - w-gap
    cue: '순회간호사 → 스크럽: 드레이프가 텐트처럼 올라와 산소가 갇힐 수 있다. 시작 전에 틈을 남기자고 부탁한다.'
    scale:
    - The drapes look fine to me for now.
    - Let's leave a gap under the drapes.
    - Strip the drapes off and start over.
    answerAt: 1
    why: 드레이프 아래에 갇힌 산소는 화재 위험을 높여요. 문제를 알아챘다면 상황을 평가만 하는 말이나 전부 다시 하라는 과한 말보다, 틈을 남기자는 구체적인 부탁이 팀이 바로 움직이게 해요.
    example: Let's leave a gap under the drapes.
    exKo: 드레이프 아래에 틈을 남겨 둡시다.

### 뉘앙스 4·1 context — B와 같음
지금:
    kind: context
    words:
    - w-oxygen
    word: oxygen
    ko: 산소
    scenes:
    - who: 순회간호사 → 스크럽
      icon: me
      en: Let's leave a small gap so the oxygen can vent.
      ok: true
    - who: 수술 기록
      icon: board
      en: Drapes tented; no oxygen pooling noted.
      ok: true
    - who: 국소마취 중인 환자에게
      icon: me
      en: Supplemental oxygen pools beneath the drape, which raises the combustion risk.
      ok: false
      fix: The air under the cloth can get stuffy, so we're leaving an opening for it.
    why: 산소가 갇히면 위험하다는 말은 수술팀이 서로 쓰는 정확한 말이에요. 깨어 있는 환자에게 '연소 위험'이라고 하면 겁만 주니, 환자 시점의 쉬운 말로 바꿔요.

### 뉘앙스 4·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-leave
    - w-gap
    - w-oxygen
    - w-vent
    who: 순회간호사 → 스크럽 · 드레이프 아래 산소가 갇힐 때
    icon: me
    before:
    - ''
    - Fix the drapes — oxygen's building up.
    - ''
    options:
    - Fix the drapes — oxygen's building up.
    - Let's leave a small gap so oxygen can vent.
    - The oxygen will find its own way out.
    answer: Let's leave a small gap so oxygen can vent.
    notes:
      Fix the drapes — oxygen's building up.: '''고쳐라''만 있고 어떻게 고칠지 없어 스크럽이 짐작해야 한다.'
      Let's leave a small gap so oxygen can vent.: 무엇을 하면 되는지 구체적이라 스크럽이 바로 손을 쓸 수 있다.
      The oxygen will find its own way out.: 갇힌 산소가 알아서 빠진다고 가정한다. 길을 만들어 주지 않으면 계속 고인다.
    why: 같은 수술 부위를 보는 동료에게는 '무엇을 어떻게'가 들어 있는 부탁이 가장 빨리 통해요.
    ko: 산소가 빠질 수 있게 작은 틈을 남겨 둡시다

### order 4 — B와 같음
지금:
  ko 산소 고임 방지 4문장 순서 · why 갇힌 산소가 위험이라는 이유를 먼저 말하고, 텐트와 틈으로 해결하고, 공기 흐름의 효과를 설명한 뒤, 시작 전 점검으로 닫아요.
  - Trapped oxygen under the drapes raises the fire risk. | 드레이프 아래 갇힌 산소는 화재 위험을 높입니다 | 이유
  - So let's tent the drapes and leave a small gap so oxygen can vent. | 그러니 드레이프를 세우고 작은 틈을 남겨 둡시다 | 해결
  - With that gap, good airflow keeps the concentration down. | 그 틈 덕에 공기 흐름이 농도를 낮게 유지합니다 | 효과
  - Since it all depends on that airflow, I'll check it before we start. | 모두 그 공기 흐름에 달렸으니 시작 전에 제가 확인할게요 | 점검

## 5. 소화 도구 위치 확인 — seed 바뀜, 전부 실음
- persona: Steven Pierce (Scrub Tech / Male) · mood neutral · 준비성이 좋음 · 시작 전에 확인을 구한다 · role colleague
- tagline: We're all set up in here — anything to check before the patient comes in?
- brief: 화재 대응 도구의 위치를 팀과 함께 확인하세요.
- goals: ['소화 도구의 위치를 확인한다', '팀의 대응 태세를 점검한다']
- keyPhrases: ["Let's confirm where the saline and extinguisher are.", 'Everyone should know our fire response plan.', 'Knowing the location saves seconds in an emergency.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Charge Nurse / Male · neutral · 리더십 있고 준비성이 철저 · 팀에게 확인 질문을 던진다
  - 옛 tagline: Does everyone know where the saline and the fire extinguisher are before we start?

### 5.0 (keyPhrase) — B와 다른 필드: chunks, decoy, distractorsKo
지금:
  en: Let's confirm where the saline and extinguisher are.
  ko: 생리식염수와 소화기가 어디 있는지 확인합시다.
  chunks: Let's confirm / where the saline and extinguisher / are / .
  goal: 1 · tag: 도구 위치 · icon: pushpin
  why: where절로 '있는지'가 아니라 '어디 있는지'를 확인 대상으로 삼아서, 불이 났을 때 찾는 시간이 줄어요.
  distractorsKo: ['생리식염수와 소화기가 어디 있는지 서로 물어봅시다.', '소화기는 쓰기 전에 안전핀부터 뽑습니다.']
  blank: saline ← ['gauze', 'saline', 'tape', 'scissors']
  decoy: where the stairs and extinguisher
    decoy@0: where the stairs and extinguisher where the saline and extinguisher are.
    decoy@1: Let's confirm where the stairs and extinguisher are.
    decoy@2: Let's confirm where the saline and extinguisher where the stairs and extinguisher.
검토 B가 본 옛 값:
  en: Let's confirm where the saline and extinguisher are.
  ko: 생리식염수와 소화기가 어디 있는지 확인합시다.
  chunks: Let's confirm / where the saline / and extinguisher are / .
  goal: 1 · tag: 도구 위치 · icon: pushpin
  why: where절로 '있는지'가 아니라 '어디 있는지'를 확인 대상으로 삼아서, 불이 났을 때 찾는 시간이 줄어요.
  distractorsKo: ['생리식염수와 소화기가 어디 있는지 서로 물어봅시다.', '소화기는 압력 게이지가 초록색일 때 씁니다.']
  blank: saline ← ['gauze', 'saline', 'tape', 'scissors']
  decoy: where the stairs

### 5.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Everyone should know our fire response plan.
  ko: 모두가 우리 화재 대응 계획을 알아야 합니다.
  chunks: Everyone / should know / our fire response plan / .
  goal: 2 · tag: 계획 숙지 · icon: board
  why: Everyone이 특정 역할이 아니라 방 안의 모두에게 해당함을 못 박고, our로 계획이 팀 공동의 것임을 보여 줘요.
  distractorsKo: ['모두가 우리 소방 훈련 일정을 알아야 합니다.', '모두가 우리 비상 연락망을 알아야 합니다.']
  blank: know ← ['write', 'copy', 'know', 'sign']
  decoy: The wall clock
    decoy@0: The wall clock should know our fire response plan.
    decoy@1: Everyone The wall clock our fire response plan.
    decoy@2: Everyone should know The wall clock.
검토 B가 본 옛 값:
  en: Everyone should know our fire response plan.
  ko: 모두가 우리 화재 대응 계획을 알아야 합니다.
  chunks: Everyone should know / our fire response / plan / .
  goal: 2 · tag: 계획 숙지 · icon: board
  why: Everyone이 특정 역할이 아니라 방 안의 모두에게 해당함을 못 박고, our로 계획이 팀 공동의 것임을 보여 줘요.
  distractorsKo: ['모두가 우리 소방 훈련 일정을 알아야 합니다.', '모두가 우리 비상 연락망을 알아야 합니다.']
  blank: know ← ['write', 'copy', 'know', 'sign']
  decoy: The wall clock knows

### 5.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Knowing the location saves seconds in an emergency.
  ko: 위치를 알면 응급 상황에서 몇 초를 아낍니다.
  chunks: Knowing the location / saves seconds / in an emergency / .
  goal: 1 · tag: 아는 이점 · icon: bulb
  why: Knowing...을 주어로 '아는 것'의 효과를 말하고, seconds로 응급 때 시간 단위가 얼마나 잘게 중요한지 실감시켜요.
  distractorsKo: ['위치를 알면 응급 상황에서 몇 걸음을 아낍니다.', '위치를 알면 응급 상황에서 몇 분을 아낍니다.']
  blank: location ← ['shape', 'weight', 'color', 'location']
  decoy: in the hallway
    decoy@0: in the hallway saves seconds in an emergency.
    decoy@1: Knowing the location in the hallway in an emergency.
    decoy@2: Knowing the location saves seconds in the hallway.

### 5.3 — B와 다른 필드: chunks
지금:
  en: I'll point out the extinguisher on my way in.
  ko: 들어오면서 소화기 위치를 짚어 드릴게요.
  chunks: I'll / point out / the extinguisher / on my way in / .
  goal: 1 · tag: 직접 안내 · icon: pushpin
  why: on my way in으로 안내를 따로 시간을 내는 일이 아니라 이동 중에 하는 일로 만들어요.
  distractorsKo: ['들어오면서 소화기 위치를 팀에 전할게요.', '들어오면서 소화기 위치를 크게 말해 드릴게요.']
  blank: extinguisher ← ['extinguisher', 'crash cart', 'scrub sink', 'supply room']
  decoy: on my own
    decoy@0: on my own point out the extinguisher on my way in.
    decoy@1: I'll on my own the extinguisher on my way in.
    decoy@2: I'll point out on my own on my way in.
    decoy@3: I'll point out the extinguisher on my own.
검토 B가 본 옛 값:
  en: I'll point out the extinguisher on my way in.
  ko: 들어오면서 소화기 위치를 짚어 드릴게요.
  chunks: I'll point out / the extinguisher / on my way / in / .
  goal: 1 · tag: 직접 안내 · icon: pushpin
  why: on my way in으로 안내를 따로 시간을 내는 일이 아니라 이동 중에 하는 일로 만들어요.
  distractorsKo: ['들어오면서 소화기 위치를 팀에 전할게요.', '들어오면서 소화기 위치를 크게 말해 드릴게요.']
  blank: extinguisher ← ['extinguisher', 'crash cart', 'scrub sink', 'supply room']
  decoy: on my own

### 5.4 — B와 다른 필드: 없음
지금:
  en: Let's make sure the saline is within reach.
  ko: 생리식염수가 손 닿는 곳에 있는지 확인합시다.
  chunks: Let's make sure / the saline / is within reach / .
  goal: 2 · tag: 접근성 확인 · icon: check
  why: within reach는 위치가 있다는 것을 넘어 필요한 순간 팔만 뻗으면 닿는다는 접근성까지 말해요.
  distractorsKo: ['생리식염수가 손 닿는 곳에 있는지 물어봅시다.', '생리식염수는 멸균 상태로 보관합니다.']
  blank: reach ← ['limits', 'reach', 'earshot', 'hours']
  decoy: the room number
    decoy@0: the room number the saline is within reach.
    decoy@1: Let's make sure the room number is within reach.
    decoy@2: Let's make sure the saline the room number.

### 뉘앙스 5·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-saline
    - w-extinguisher
    - w-everyone
    cue: '책임 간호사 → 팀: 시작 전에 소화 도구 위치를 모두가 실제로 알고 있는지 분명히 확인하려 한다.'
    scale:
    - Is there saline somewhere close by?
    - Does anyone know where the extinguisher is?
    - Everyone, show me the saline and extinguisher.
    answerAt: 2
    why: 불이 났을 때 소화기와 생리식염수를 찾느라 몇 초가 걸리면 그만큼 늦어져요. '아는 사람 있나요?'보다 모두가 위치를 가리키게 하면 정말 아는지 확인돼요.
    example: Everyone, show me the saline and extinguisher.
    exKo: 모두 생리식염수와 소화기가 어디 있는지 가리켜 보세요.

### 뉘앙스 5·1 context — B와 같음
지금:
    kind: context
    words:
    - w-extinguisher
    word: extinguisher
    ko: 소화기
    scenes:
    - who: 책임 간호사 → 수술팀
      icon: me
      en: Let's confirm where the saline and extinguisher are.
      ok: true
    - who: 불이 난 순간, 동료에게
      icon: siren
      en: For your reference, the extinguisher is mounted by the door, and I'll walk you through how it works.
      ok: false
      fix: Extinguisher by the door — grab it!
    - who: 수술 기록
      icon: board
      en: Extinguisher and saline locations confirmed with the team.
      ok: true
    why: 시작 전 점검 때는 천천히 위치를 알려 줘도 되지만, 불이 난 순간에는 설명이 길어질수록 대응이 늦어요. 위기 때는 짧게 위치와 할 일만.

### 뉘앙스 5·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-confirm
    - w-saline
    - w-extinguisher
    who: 책임 간호사 → 수술팀 · 시작 전 소화 도구 확인
    icon: me
    before:
    - ''
    - You should all know where the extinguisher is already.
    - ''
    options:
    - Let's confirm where the saline and extinguisher are.
    - I assume somebody checked where the extinguisher is.
    - You should all know where the extinguisher is already.
    answer: Let's confirm where the saline and extinguisher are.
    notes:
      Let's confirm where the saline and extinguisher are.: 함께 확인하자는 말이라 모르는 사람도 부담 없이 알려 달라고 할 수 있다.
      I assume somebody checked where the extinguisher is.: 누가 확인했는지 모른 채 넘어간다. 확인되지 않은 채로 남을 수 있다.
      You should all know where the extinguisher is already.: 아는 것을 당연시하며 나무라는 말투라 모르는 사람이 말하기 어렵다.
    why: 소화 도구 위치는 모두가 아는 것이 중요하므로, 모르는 사람이 편하게 말할 수 있는 분위기가 안전해요.
    ko: 생리식염수와 소화기가 어디 있는지 확인합시다

### order 5 — B와 같음
지금:
  ko 소화 도구 위치 4문장 순서 · why 대응 계획을 모두 알아야 한다는 원칙을 먼저 말하고, 계획이 정한 도구 순서(식염수 → 소화기)를 짚은 뒤, 그 둘의 위치를 확인하고, 지금 확인해 두는 이점으로 닫아요.
  - Everyone should know our fire response plan. | 모두가 우리 화재 대응 계획을 알아야 합니다 | 원칙
  - It says saline comes first, then the extinguisher if needed. | 계획에는 식염수가 먼저, 필요하면 소화기라고 되어 있어요 | 도구
  - So let's confirm where both of them are. | 그러니 둘 다 어디 있는지 확인합시다 | 확인
  - Doing that now saves seconds in an emergency. | 지금 해 두면 응급 때 몇 초를 아낍니다 | 이점

## 6. 기도 수술 산소 저감 — seed 바뀜, 전부 실음
- persona: Nathan Brooks (Anesthesiologist / Male) · mood neutral · 협조적이나 신중함 · 위험을 짚으며 조율한다 · role colleague
- tagline: It's an airway case today, and he'll need some oxygen — anything on your mind before we start?
- brief: 기도 수술 시 화재 위험을 줄이기 위해 산소를 저감하세요.
- goals: ['기도 수술의 화재 위험을 인지한다', '산소 저감을 팀과 조율한다']
- keyPhrases: ['Airway cases carry a high fire risk with oxygen.', 'Can we titrate the FiO2 down before cautery?', "Let's coordinate the oxygen level with the surgeon."]
- 바뀐 seed 필드: tagline
  - 옛 persona: Anesthesiologist / Male · neutral · 협조적이나 신중함 · 위험을 짚으며 조율한다
  - 옛 tagline: For this airway case, can we bring the oxygen down before the surgeon uses cautery?

### 6.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Airway cases carry a high fire risk with oxygen.
  ko: 기도 수술은 산소로 인한 화재 위험이 높습니다.
  chunks: Airway cases / carry / a high fire risk / with oxygen / .
  goal: 1 · tag: 위험 판정 · icon: siren
  why: Airway cases를 주어로 그 종류의 수술 전체에 해당하는 일반 규칙임을 말하고, with oxygen이 위험의 원인을 붙여요.
  distractorsKo: ['기도 수술은 레이저로 인한 화재 위험이 높습니다.', '기도 수술은 출혈로 인한 호흡 위험이 높습니다.']
  blank: oxygen ← ['gauze', 'tape', 'oxygen', 'gloves']
  decoy: a long fire risk
    decoy@0: a long fire risk carry a high fire risk with oxygen.
    decoy@1: Airway cases a long fire risk a high fire risk with oxygen.
    decoy@2: Airway cases carry a long fire risk with oxygen.
    decoy@3: Airway cases carry a high fire risk a long fire risk.
검토 B가 본 옛 값:
  en: Airway cases carry a high fire risk with oxygen.
  ko: 기도 수술은 산소로 인한 화재 위험이 높습니다.
  chunks: Airway cases / carry a high / fire risk / with oxygen / .
  goal: 1 · tag: 위험 판정 · icon: siren
  why: Airway cases를 주어로 그 종류의 수술 전체에 해당하는 일반 규칙임을 말하고, with oxygen이 위험의 원인을 붙여요.
  distractorsKo: ['기도 수술은 레이저로 인한 화재 위험이 높습니다.', '기도 수술은 출혈로 인한 호흡 위험이 높습니다.']
  blank: oxygen ← ['gauze', 'tape', 'oxygen', 'gloves']
  decoy: carry a long

### 6.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Can we titrate the FiO2 down before cautery?
  ko: 소작 전에 FiO2를 낮출 수 있을까요?
  chunks: Can we titrate / the FiO2 down / before cautery / ?
  goal: 2 · tag: 농도 조정 · icon: gear
  why: Can we titrate는 낮추는 속도와 정도를 마취과의 판단에 맡기는 말이고, down으로 방향을, before cautery로 시한을 정해요.
  distractorsKo: ['FiO2를 낮추면 얼마나 기다릴까요?', 'FiO2는 환자 상태에 따라 달라져요.']
  blank: cautery ← ['positioning', 'draping', 'prepping', 'cautery']
  decoy: the gift shop down
    decoy@0: the gift shop down the FiO2 down before cautery?
    decoy@1: Can we titrate the gift shop down before cautery?
    decoy@2: Can we titrate the FiO2 down the gift shop down?

### 6.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's coordinate the oxygen level with the surgeon.
  ko: 집도의와 산소 농도를 조율합시다.
  chunks: Let's coordinate / the oxygen level / with the surgeon / .
  goal: 2 · tag: 공동 조율 · icon: handshake2
  why: Let's coordinate ... with로 산소 농도는 한 사람이 정하는 일이 아니라 마취과와 집도의가 맞춰 가는 일임을 말해요.
  distractorsKo: ['집도의와 산소 농도를 기록합시다.', '집도의는 시작 전에 미리 말해 줍니다.']
  blank: oxygen ← ['oxygen', 'lighting', 'noise', 'curtain']
  decoy: with the vendor
    decoy@0: with the vendor the oxygen level with the surgeon.
    decoy@1: Let's coordinate with the vendor with the surgeon.
    decoy@2: Let's coordinate the oxygen level with the vendor.

### 6.3 — B와 다른 필드: chunks
지금:
  en: This is an airway case, so let's be extra careful.
  ko: 이건 기도 수술이니 각별히 조심합시다.
  chunks: This is / an airway case / , so / let's be extra careful / .
  goal: 1 · tag: 각별 주의 · icon: bell
  why: so로 앞의 사실과 뒤의 행동을 원인과 결과로 묶어서, 조심해야 하는 이유를 함께 말해요.
  distractorsKo: ['이건 기도 수술이니 조명을 맞춥시다.', '이건 기도 수술이니 흡인기를 가까이 둡시다.']
  blank: airway ← ['ankle', 'airway', 'elbow', 'abdominal']
  decoy: extra quiet
    decoy@0: extra quiet an airway case, so let's be extra careful.
    decoy@1: This is extra quiet, so let's be extra careful.
    decoy@2: This is an airway case extra quiet let's be extra careful.
    decoy@3: This is an airway case, so extra quiet.
검토 B가 본 옛 값:
  en: This is an airway case, so let's be extra careful.
  ko: 이건 기도 수술이니 각별히 조심합시다.
  chunks: This is / an airway case / , so let's be / extra careful / .
  goal: 1 · tag: 각별 주의 · icon: bell
  why: so로 앞의 사실과 뒤의 행동을 원인과 결과로 묶어서, 조심해야 하는 이유를 함께 말해요.
  distractorsKo: ['이건 기도 수술이니 조명을 맞춥시다.', '이건 기도 수술이니 흡인기를 가까이 둡시다.']
  blank: airway ← ['ankle', 'airway', 'elbow', 'abdominal']
  decoy: extra quiet

### 6.4 — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: Let's share the plan with the surgeon before cautery.
  ko: 소작 전에 이 계획을 집도의와 함께 나눕시다.
  chunks: Let's share / the plan / with the surgeon / before cautery / .
  goal: 2 · tag: 계획 공유 · icon: speech
  why: Let's로 계획을 한 사람이 정하는 일이 아니라 함께 나누는 일로 묶고, before cautery로 공유를 끝내야 하는 시점을 정해요.
  distractorsKo: ['소작 전에 이 계획을 집도의와 함께 점검합시다.', '소작 전에 이 결과를 집도의와 함께 나눕시다.']
  blank: surgeon ← ['vendor', 'pharmacist', 'surgeon', 'patient']
  decoy: for the invoice
    decoy@0: for the invoice the plan with the surgeon before cautery.
    decoy@1: Let's share for the invoice with the surgeon before cautery.
    decoy@2: Let's share the plan for the invoice before cautery.
    decoy@3: Let's share the plan with the surgeon for the invoice.
검토 B가 본 옛 값:
  en: I'll let anesthesia know before the surgeon starts.
  ko: 집도의가 시작하기 전에 마취과에 알릴게요.
  chunks: I'll let anesthesia know / before the surgeon / starts / .
  goal: 2 · tag: 미리 알림 · icon: pager
  why: I'll let ... know는 허락을 구하지 않고 미리 알리겠다는 통보형이고, before the surgeon starts가 알림의 마감이에요.
  distractorsKo: ['집도의가 시작하기 전에 보비 위치를 말씀드릴게요.', '시작하기 전에 소작 출력을 말씀드릴게요.']
  blank: know ← ['wait', 'help', 'know', 'guess']
  decoy: before the circulator

### 뉘앙스 6·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-fio2
    - w-airway
    - w-case
    cue: '순회간호사 → 마취과 의사: 기도 수술이라 소작 전에 산소를 어떻게 할지 궁금하다. 마취과 의사가 기도에 집중하고 있으니 부담 주지 않고 의견만 묻는다.'
    scale:
    - Any thoughts on the oxygen for cautery?
    - We need the oxygen down before cautery.
    - We must settle the oxygen before cautery.
    answerAt: 0
    why: 기도 수술에서는 산소 농도를 어떻게 할지가 화재 위험과 환자 산소화 사이의 균형이라 마취과 의사가 판단해요. 간호사는 먼저 가볍게 의견을 묻고, 그 판단을 존중하는 것이 맞아요.
    example: Any thoughts on the oxygen for cautery?
    exKo: 소작 전 산소는 어떻게 생각하세요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-fio2
    - w-airway
    - w-case
    cue: '순회간호사 → 마취과 의사: 기도 수술이라 소작 전에 산소를 어떻게 할지 궁금하다. 마취과 의사가 기도에 집중하고 있으니 부담 주지 않고 의견만 묻는다.'
    scale:
    - Any thoughts on the oxygen for cautery?
    - Can we plan the oxygen before cautery?
    - We must settle the oxygen before cautery.
    answerAt: 0
    why: 기도 수술에서는 산소 농도를 어떻게 할지가 화재 위험과 환자 산소화 사이의 균형이라 마취과 의사가 판단해요. 간호사는 먼저 가볍게 의견을 묻고, 그 판단을 존중하는 것이 맞아요.
    example: Any thoughts on the oxygen for cautery?
    exKo: 소작 전 산소는 어떻게 생각하세요?

### 뉘앙스 6·1 context — B와 같음
지금:
    kind: context
    words:
    - w-airway
    - w-case
    word: airway case
    ko: 기도 수술
    scenes:
    - who: 순회간호사 → 마취과 의사
      icon: me
      en: This is an airway case, so let's plan the oxygen with care.
      ok: true
    - who: 보호자 대기실에서 보호자에게
      icon: me
      en: This is an airway case with high ignition risk, so the FiO2 will be titrated.
      ok: false
      fix: Because the surgery is near your husband's breathing tube, we take extra fire-safety steps.
    - who: 수술 기록
      icon: board
      en: 'Airway case: fire risk reviewed with anesthesia and the surgeon.'
      ok: true
    why: airway case와 FiO2는 의료진끼리 쓰는 말이에요. 보호자에게 풀이 없이 전하면 무슨 뜻인지, 무엇이 걱정인지 알기 어려워요. 보호자에게는 어디가 수술 부위이고 무엇을 더 조심하는지 쉽게.

### 뉘앙스 6·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-cautery
    - w-oxygen
    - w-plan
    who: 순회간호사 → 마취과 의사 · 소작 전 산소 계획
    icon: me
    before:
    - ''
    - Turn the oxygen down before the surgeon starts.
    - ''
    options:
    - Turn the oxygen down before the surgeon starts.
    - Before cautery, what's your plan for the oxygen?
    - I'll turn the oxygen down myself before cautery.
    answer: Before cautery, what's your plan for the oxygen?
    notes:
      Turn the oxygen down before the surgeon starts.: 산소를 내리라는 지시다. 환자 산소화와 균형을 보는 마취과 의사의 판단을 간호사가 대신하는 꼴이다.
      Before cautery, what's your plan for the oxygen?: 산소를 어떻게 할지는 마취과 의사가 정하므로, 계획을 묻는 질문이 간호사의 몫에 맞는다.
      I'll turn the oxygen down myself before cautery.: 간호사가 혼자 산소를 조절하겠다는 말이다. 산소는 마취과 의사의 몫이라 맞지 않다.
    why: 산소 농도는 화재 위험과 환자 산소화를 함께 보며 마취과 의사가 정해요. 간호사는 계획을 묻고 확인해요.
    ko: 소작 전에 산소를 어떻게 하실 계획이세요?
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-fio2
    - w-titrate
    - w-surgeon
    who: 순회간호사 → 마취과 의사 · 소작 전 산소 계획
    icon: me
    before:
    - ''
    - Turn the oxygen down before the surgeon starts.
    - ''
    options:
    - Turn the oxygen down before the surgeon starts.
    - Before cautery, what's your plan for the oxygen?
    - I'll turn the oxygen down myself before cautery.
    answer: Before cautery, what's your plan for the oxygen?
    notes:
      Turn the oxygen down before the surgeon starts.: 산소를 내리라는 지시다. 환자 산소화와 균형을 보는 마취과 의사의 판단을 간호사가 대신하는 꼴이다.
      Before cautery, what's your plan for the oxygen?: 산소를 어떻게 할지는 마취과 의사가 정하므로, 계획을 묻는 질문이 간호사의 몫에 맞는다.
      I'll turn the oxygen down myself before cautery.: 간호사가 혼자 산소를 조절하겠다는 말이다. 산소는 마취과 의사의 몫이라 맞지 않다.
    why: 산소 농도는 화재 위험과 환자 산소화를 함께 보며 마취과 의사가 정해요. 간호사는 계획을 묻고 확인해요.
    ko: 소작 전에 산소를 어떻게 하실 계획이세요?

### order 6 — B와 같음
지금:
  ko 기도 수술 산소 4문장 순서 · why 위험을 먼저 밝히고, 산소를 낮출 수 있는지 묻고, 집도의에게 정해진 값을 알린 뒤, 그에 맞춰 소작에 각별히 조심해요.
  - Airway cases carry a high fire risk with oxygen. | 기도 수술은 산소로 인한 화재 위험이 높습니다 | 위험
  - Can we titrate the FiO2 down before cautery? | 소작 전에 FiO2를 낮출 수 있을까요? | 요청
  - I'll tell the surgeon whatever level you set before they start. | 정해 주신 농도가 얼마든 시작 전에 집도의에게 알릴게요 | 전달
  - With that settled, let's be extra careful with every cautery use. | 그렇게 정해졌으니 소작할 때마다 각별히 조심합시다 | 주의

## 7. 소독제 고임 제거 — seed 바뀜, 전부 실음
- persona: Emily Ross (Circulating RN / Female) · mood neutral · 진행을 챙김 · 다음 단계를 묻는다 · role colleague
- tagline: Prep's done on my end — are you set to drape?
- brief: 환자 아래 고인 소독제를 제거해 화재 위험을 낮추세요.
- goals: ['고인 소독제를 제거한다', '인화성 고임의 위험을 인지한다']
- keyPhrases: ["There's prep pooling under the patient.", "Let's blot it out before we drape.", 'Pooled solution can ignite with cautery.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Scrub Tech / Female · neutral · 관찰력이 좋고 세심함 · 즉시 알린다
  - 옛 tagline: There's some prep solution pooling under the patient's back — let's wick it out.

### 7.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: There's prep pooling under the patient.
  ko: 환자 아래 소독제가 고여 있습니다.
  chunks: There's / prep pooling / under the patient / .
  goal: 2 · tag: 상태 보고 · icon: siren
  why: There's ...는 새로 발견한 것을 알리는 구문이고, under the patient가 눈에 잘 안 띄는 위치를 짚어요.
  distractorsKo: ['환자 아래와 옆에 소독제가 고여 있습니다.', '환자 아래 접지 패드가 붙습니다.']
  blank: under ← ['above', 'beside', 'behind', 'under']
  decoy: behind the monitor
    decoy@0: behind the monitor prep pooling under the patient.
    decoy@1: There's behind the monitor under the patient.
    decoy@2: There's prep pooling behind the monitor.

### 7.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's blot it out before we drape.
  ko: 드레이프를 덮기 전에 흡수시켜 제거합시다.
  chunks: Let's blot / it out / before we drape / .
  goal: 1 · tag: 고임 제거 · icon: check
  why: blot it out은 문질러 퍼뜨리지 않고 눌러서 흡수시키는 동작이고, before we drape가 덮기 전이 마감임을 알려요.
  distractorsKo: ['흡수시키기 전에 고인 곳을 모두 찾읍시다.', '흡수 패드는 젖으면 새것으로 갈아 줍니다.']
  blank: blot ← ['blot', 'spell', 'stretch', 'mark']
  decoy: before we scrub
    decoy@0: before we scrub it out before we drape.
    decoy@1: Let's blot before we scrub before we drape.
    decoy@2: Let's blot it out before we scrub.

### 7.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Pooled solution can ignite with cautery.
  ko: 고인 용액은 소작기와 만나 발화할 수 있습니다.
  chunks: Pooled solution / can ignite / with cautery / .
  goal: 2 · tag: 이유 설명 · icon: fire
  why: can은 항상이 아니라 조건이 갖춰지면 일어날 수 있다는 가능성이라, 위험을 과장하지 않고 정확히 전해요.
  distractorsKo: ['고인 용액은 드레이프와 만나 스며들 수 있습니다.', '고인 용액은 피부와 만나 자극을 줄 수 있습니다.']
  blank: ignite ← ['fade', 'ignite', 'dissolve', 'stain']
  decoy: with the gown
    decoy@0: with the gown can ignite with cautery.
    decoy@1: Pooled solution with the gown with cautery.
    decoy@2: Pooled solution can ignite with the gown.

### 7.3 — B와 다른 필드: chunks
지금:
  en: I'll check under the patient's back for any pooling.
  ko: 환자 등 아래 고인 곳이 없는지 확인할게요.
  chunks: I'll / check / under the patient's back / for any pooling / .
  goal: 1 · tag: 점검 약속 · icon: magnify
  why: I'll check ... for any pooling으로 하는 행동과 찾는 대상을 한 번에 말해서, 놓치기 쉬운 곳을 맡겠다는 말이에요.
  distractorsKo: ['환자 등 아래 고인 곳을 닦을 수건을 챙길게요.', '환자 등 아래 고인 곳은 눈에 잘 안 띄어요.']
  blank: back ← ['head', 'knee', 'back', 'arm']
  decoy: under the vending machine
    decoy@0: under the vending machine check under the patient's back for any pooling.
    decoy@1: I'll under the vending machine under the patient's back for any pooling.
    decoy@2: I'll check under the vending machine for any pooling.
    decoy@3: I'll check under the patient's back under the vending machine.
검토 B가 본 옛 값:
  en: I'll check under the patient's back for any pooling.
  ko: 환자 등 아래 고인 곳이 없는지 확인할게요.
  chunks: I'll check / under the patient's back / for any / pooling / .
  goal: 1 · tag: 점검 약속 · icon: magnify
  why: I'll check ... for any pooling으로 하는 행동과 찾는 대상을 한 번에 말해서, 놓치기 쉬운 곳을 맡겠다는 말이에요.
  distractorsKo: ['환자 등 아래 고인 곳을 닦을 수건을 챙길게요.', '환자 등 아래 고인 곳은 눈에 잘 안 띄어요.']
  blank: back ← ['head', 'knee', 'back', 'arm']
  decoy: under the vending machine

### 7.4 — B와 다른 필드: chunks
지금:
  en: Let's make sure nothing is wet before we start.
  ko: 시작 전에 젖은 곳이 없는지 확인합시다.
  chunks: Let's / make sure / nothing is wet / before we start / .
  goal: 1 · tag: 전체 점검 · icon: magnify
  why: nothing is wet처럼 부정 주어를 쓰면 하나라도 젖었는지가 아니라 전부 마른 상태를 목표로 말하는 꼴이에요.
  distractorsKo: ['젖은 곳이 없으면 타임아웃을 합시다.', '젖은 드레이프는 새것으로 바꿉니다.']
  blank: wet ← ['loose', 'folded', 'tilted', 'wet']
  decoy: before the case
    decoy@0: before the case make sure nothing is wet before we start.
    decoy@1: Let's before the case nothing is wet before we start.
    decoy@2: Let's make sure before the case before we start.
    decoy@3: Let's make sure nothing is wet before the case.
검토 B가 본 옛 값:
  en: Let's make sure nothing is wet before we start.
  ko: 시작 전에 젖은 곳이 없는지 확인합시다.
  chunks: Let's make sure / nothing is wet / before we / start / .
  goal: 1 · tag: 전체 점검 · icon: magnify
  why: nothing is wet처럼 부정 주어를 쓰면 하나라도 젖었는지가 아니라 전부 마른 상태를 목표로 말하는 꼴이에요.
  distractorsKo: ['젖은 곳이 없으면 타임아웃을 합시다.', '젖은 드레이프는 새것으로 바꿉니다.']
  blank: wet ← ['loose', 'folded', 'tilted', 'wet']
  decoy: before the case

### 뉘앙스 7·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-prep
    - w-pool
    - w-blot
    cue: '스크럽 → 순회간호사: 환자 아래 소독제가 고여 있는 것을 봤다. 드레이프를 덮기 전에 닦아 달라고 부탁한다.'
    scale:
    - There might be some prep down there.
    - There's prep pooling under her — please blot it.
    - Get all that prep out of there right now!
    answerAt: 1
    why: 고인 소독제는 소작기와 만나면 발화할 수 있어서 덮기 전에 닦아 내야 해요. 짐작만 말하는 것보다 무엇이 어디에 있고 무엇을 해 달라는지 말해야 순회간호사가 바로 움직여요. 급한 위기가 아니니 소리칠 일은 아니에요.
    example: There's prep pooling under her — please blot it.
    exKo: 환자 아래 소독제가 고여 있어요 — 닦아 주세요.

### 뉘앙스 7·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pool
    - w-prep
    word: pooling
    ko: 고이는
    scenes:
    - who: 국소마취 중인 환자에게
      icon: me
      en: Prep solution is pooling beneath you and could ignite with cautery.
      ok: false
      fix: A little of the cleaner ran under you, so we're drying it up before we start.
    - who: 스크럽 → 순회간호사
      icon: me
      en: There's prep pooling under the patient — let's blot it.
      ok: true
    - who: 수술 기록
      icon: board
      en: Pooled prep removed before draping.
      ok: true
    why: 발화한다는 말은 팀끼리는 위험을 정확히 알리지만, 깨어 있는 환자에게는 겁을 줘요. 환자에게는 무엇을 하는지만 가볍고 쉬운 말로.

### 뉘앙스 7·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-prep
    - w-pool
    - w-blot
    who: 스크럽 → 순회간호사 · 환자 아래 소독제가 고였을 때
    icon: me
    before:
    - ''
    - Somebody left prep all over the table.
    - ''
    options:
    - A little prep under there won't matter.
    - Somebody left prep all over the table.
    - There's prep pooling under the patient — let's blot it.
    answer: There's prep pooling under the patient — let's blot it.
    notes:
      A little prep under there won't matter.: 고인 소독제를 가볍게 본다. 고인 용액은 소작기와 만나면 발화할 수 있다.
      Somebody left prep all over the table.: 누군가를 탓하는 말투이고 어디를 어떻게 하라는 내용이 없다.
      There's prep pooling under the patient — let's blot it.: 무엇이 어디에 있는지와 할 일을 함께 말해서 바로 행동할 수 있다.
    why: 같은 팀 동료에게는 탓하지 않고 상태와 할 일을 함께 말하는 편이 더 빨리 해결돼요.
    ko: 환자 아래 소독제가 고여 있어요 — 닦아 냅시다

### order 7 — B와 같음
지금:
  ko 고인 소독제 4문장 순서 · why 발견한 고임을 먼저 알리고, 왜 위험한지 설명하고, 흡수시켜 제거하자고 하고, 남은 곳이 없는지 확인하며 닫아요.
  - There's prep pooling under the patient. | 환자 아래 소독제가 고여 있습니다 | 발견
  - That pooled solution can ignite with cautery. | 그 고인 용액은 소작기와 만나 발화할 수 있습니다 | 이유
  - So let's blot it out before we drape. | 그러니 드레이프를 덮기 전에 흡수시켜 제거합시다 | 제거
  - Let's make sure nothing else is wet before we start. | 시작 전에 다른 젖은 곳이 없는지 확인합시다 | 확인

## 8. 소작 전 산소 조정 요청 — seed 바뀜, 전부 실음
- persona: Laura Whitfield (Scrub Tech / Female) · mood neutral · 적극적이고 소통 지향적 · 준비됐다고 알린다 · role colleague
- tagline: Surgeon's ready to start cautery — are we good to go?
- brief: 소작 전 산소 농도 조정 여부를 팀과 소통하세요.
- goals: ['소작 전 산소 조정을 요청한다', '팀 간 산소 상태를 명확히 소통한다']
- keyPhrases: ["Before cautery, let's confirm the oxygen level.", 'Can anesthesia adjust the FiO2 now?', "Let's verbalize when the oxygen is safe."]
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Female · neutral · 적극적이고 소통 지향적 · 팀에 명확히 요청한다
  - 옛 tagline: Doctor's about to cauterize — can we confirm the oxygen's been adjusted first?

### 8.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Before cautery, let's confirm the oxygen level.
  ko: 소작 전에 산소 농도를 확인합시다.
  chunks: Before cautery / , let's confirm / the oxygen level / .
  goal: 1 · tag: 사전 확인 · icon: monitor
  why: Before cautery를 문장 맨 앞에 둬서 시점을 먼저 박고, let's confirm으로 혼자가 아닌 함께 하는 확인으로 묶어요.
  distractorsKo: ['소작 전에 산소 농도를 기록합시다.', '소작 전에 산소 농도를 팀에 알립시다.']
  blank: cautery ← ['cautery', 'draping', 'positioning', 'prepping']
  decoy: the ice machine
    decoy@0: the ice machine, let's confirm the oxygen level.
    decoy@1: Before cautery the ice machine the oxygen level.
    decoy@2: Before cautery, let's confirm the ice machine.

### 8.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Can anesthesia adjust the FiO2 now?
  ko: 마취과에서 지금 FiO2를 조정할 수 있을까요?
  chunks: Can anesthesia / adjust the FiO2 / now / ?
  goal: 1 · tag: 조정 요청 · icon: pager
  why: Can anesthesia adjust는 직접 조작하는 대신 조정 권한이 있는 쪽에 요청하는 꼴이고, now가 요청의 긴급성을 짚어요.
  distractorsKo: ['마취과에서 지금 FiO2 수치를 알려 줄 수 있을까요?', 'FiO2는 들이마시는 산소의 비율이에요.']
  blank: adjust ← ['unplug', 'adjust', 'replace', 'repair']
  decoy: the hallway lights
    decoy@0: the hallway lights adjust the FiO2 now?
    decoy@1: Can anesthesia the hallway lights now?
    decoy@2: Can anesthesia adjust the FiO2 the hallway lights?

### 8.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's verbalize when the oxygen is safe.
  ko: 산소가 안전할 때 말로 알립시다.
  chunks: Let's verbalize / when the oxygen / is safe / .
  goal: 2 · tag: 말로 알리기 · icon: speech
  why: verbalize는 속으로 확인하고 끝내지 않고 소리 내어 말해 모두가 듣게 하는 동사예요.
  distractorsKo: ['산소 농도가 바뀔 때 말로 알립시다.', '산소는 마취과에서 맞춥니다.']
  blank: verbalize ← ['memorize', 'summarize', 'verbalize', 'visualize']
  decoy: when the alarm
    decoy@0: when the alarm when the oxygen is safe.
    decoy@1: Let's verbalize when the alarm is safe.
    decoy@2: Let's verbalize when the oxygen when the alarm.

### 8.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Let's wait to hear it's safe before cautery starts.
  ko: 소작을 시작하기 전에 안전하다는 말을 들을 때까지 기다립시다.
  chunks: Let's wait / to hear / it's safe / before cautery starts / .
  goal: 2 · tag: 확인 후 시작 · icon: check
  why: Let's wait to hear로 안전하다는 말을 들은 뒤에 움직이자고 순서를 제안하고, before cautery starts가 그 시점을 박아요.
  distractorsKo: ['절개를 시작하기 전에 안전하다는 말을 들을 때까지 기다립시다.', '모니터 화면에는 농도 수치가 숫자로 계속 표시됩니다.']
  blank: wait ← ['hope', 'try', 'refuse', 'wait']
  decoy: before I scrub
    decoy@0: before I scrub to hear it's safe before cautery starts.
    decoy@1: Let's wait before I scrub it's safe before cautery starts.
    decoy@2: Let's wait to hear before I scrub before cautery starts.
    decoy@3: Let's wait to hear it's safe before I scrub.
검토 B가 본 옛 값:
  en: I'll wait to hear it's safe before I start.
  ko: 안전하다는 말을 듣고서 시작할게요.
  chunks: I'll wait / to hear / it's safe / before I start / .
  goal: 2 · tag: 확인 후 시작 · icon: check
  why: I'll wait to hear로 승인을 받은 뒤 움직이겠다는 순서를 약속하고, before I start가 그 시점을 박아요.
  distractorsKo: ['안전하다는 말을 듣고서 전할게요.', '안전하다는 말을 듣고서 장갑을 낄게요.']
  blank: wait ← ['hope', 'try', 'refuse', 'wait']
  decoy: before I scrub

### 8.4 — B와 다른 필드: chunks
지금:
  en: Let's speak up so the whole team hears.
  ko: 팀 전체가 듣도록 소리 내어 말합시다.
  chunks: Let's speak up / so / the whole team hears / .
  goal: 2 · tag: 큰 소리로 · icon: mic
  why: speak up은 목소리를 키우라는 뜻이고, so ... hears가 소리를 내는 이유를 팀 전체로 넓혀요.
  distractorsKo: ['팀 전체가 듣도록 음악을 줄입시다.', '팀 전체가 듣도록 문을 닫읍시다.']
  blank: speak up ← ['speak up', 'step back', 'hold on', 'stand by']
  decoy: so the front desk
    decoy@0: so the front desk so the whole team hears.
    decoy@1: Let's speak up so the front desk the whole team hears.
    decoy@2: Let's speak up so so the front desk.
검토 B가 본 옛 값:
  en: Let's speak up so the whole team hears.
  ko: 팀 전체가 듣도록 소리 내어 말합시다.
  chunks: Let's speak up / so the whole team / hears / .
  goal: 2 · tag: 큰 소리로 · icon: mic
  why: speak up은 목소리를 키우라는 뜻이고, so ... hears가 소리를 내는 이유를 팀 전체로 넓혀요.
  distractorsKo: ['팀 전체가 듣도록 음악을 줄입시다.', '팀 전체가 듣도록 문을 닫읍시다.']
  blank: speak up ← ['speak up', 'step back', 'hold on', 'stand by']
  decoy: so the front desk

### 뉘앙스 8·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-safe
    - w-start
    - w-wait
    cue: '순회간호사 → 수술팀: 소작을 시작하기 전에 산소가 안전하다는 말을 먼저 듣고 시작하자고 분명히 한다.'
    scale:
    - Go ahead and start whenever you're ready.
    - Please tell us when the oxygen's okay.
    - Let's wait to hear it's safe, then start.
    answerAt: 2
    why: 소작은 산소가 안전하다는 말을 팀이 함께 들은 뒤에 시작해야 해요. 바로 시작하라고 하거나 알려 달라고만 하면 확인이 빠질 수 있어요. 들을 때까지 기다리자고 해야 확인이 남아요.
    example: Let's wait to hear it's safe, then start.
    exKo: 안전하다는 말을 듣고 나서 시작해요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-safe
    - w-start
    - w-wait
    cue: '순회간호사 → 수술팀: 소작을 시작하기 전에 산소가 안전하다는 말을 먼저 들을 때까지 시작하지 않겠다고 분명히 한다.'
    scale:
    - I'm ready to start whenever you are.
    - Please tell me when the oxygen's okay.
    - I'll hold off until I hear it's safe.
    answerAt: 2
    why: 소작을 시작하는 사람이 안전하다는 말을 직접 듣고 시작하는 것이 팀 확인의 핵심이에요. '준비됐다'나 '알려 달라'보다, 말을 들을 때까지 기다리겠다고 해야 확인이 빠지지 않아요.
    example: I'll hold off until I hear it's safe.
    exKo: 안전하다는 말을 들을 때까지 시작하지 않을게요.

### 뉘앙스 8·1 context — B와 같음
지금:
    kind: context
    words:
    - w-safe
    word: safe
    ko: 안전한
    scenes:
    - who: 순회간호사 → 수술팀
      icon: me
      en: Let's say it out loud when the oxygen is safe.
      ok: true
    - who: 수술 기록
      icon: board
      en: Oxygen level verbalized as safe before cautery.
      ok: true
    - who: 국소마취 중인 환자에게
      icon: me
      en: The FiO2 is safe for ignition source use now, so cautery is starting.
      ok: false
      fix: Everything's ready — you may hear a small buzz as we begin.
    why: FiO2나 발화원은 팀이 서로 쓰는 말이에요. 깨어 있는 환자에게는 같은 안전 확인을 쉬운 말로 풀어 주고, 무엇을 듣고 느끼게 될지 미리 알려 줘요.

### 뉘앙스 8·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-verbalize
    - w-oxygen
    - w-safe
    who: 순회간호사 → 수술팀 · 소작 시작 전
    icon: me
    before:
    - ''
    - Nobody's said anything, so I guess we're fine.
    - ''
    options:
    - Let's verbalize when the oxygen is safe.
    - Nobody's said anything, so I guess we're fine.
    - The monitor looked fine earlier, so I'll start.
    answer: Let's verbalize when the oxygen is safe.
    notes:
      Let's verbalize when the oxygen is safe.: 말로 확인하자고 요청해서 확인이 빠지지 않는다.
      Nobody's said anything, so I guess we're fine.: 조용함을 안전하다는 뜻으로 읽는다. 확인한 사람이 아무도 없을 수 있다.
      The monitor looked fine earlier, so I'll start.: 지난번에 본 수치로 판단한다. 지금 상태는 달라졌을 수 있다.
    why: 침묵은 안전 확인이 아니에요. 말로 확인하자고 하면 팀 모두가 같은 정보를 가져요.
    ko: 산소가 안전할 때 말로 알립시다

### order 8 — B와 다름
지금:
  ko 소작 전 산소 확인 4문장 순서 · why 소작 전에 산소 농도를 확인하고, 조정을 요청하고, 안전해지면 말로 알리고, 그 말을 들은 뒤에야 시작해요.
  - Before cautery, let's confirm the oxygen level. | 소작 전에 산소 농도를 확인합시다 | 확인
  - If it's high, can anesthesia adjust the FiO2 now? | 높다면 마취과에서 지금 FiO2를 조정할 수 있을까요? | 요청
  - Let's verbalize when it's safe. | 안전해지면 말로 알립시다 | 알림
  - We'll wait to hear that before cautery starts. | 소작을 시작하기 전에 그 말을 들을 때까지 기다릴게요 | 시작
검토 B가 본 옛 order:
  ko 소작 전 산소 확인 4문장 순서 · why 소작 전에 산소 농도를 확인하고, 조정을 요청하고, 안전해지면 말로 알리고, 그 말을 들은 뒤에야 시작해요.
  - Before cautery, let's confirm the oxygen level. | 소작 전에 산소 농도를 확인합시다 | 확인
  - If it's high, can anesthesia adjust the FiO2 now? | 높다면 마취과에서 지금 FiO2를 조정할 수 있을까요? | 요청
  - Let's verbalize when it's safe. | 안전해지면 말로 알립시다 | 알림
  - I'll wait to hear that before I start. | 그 말을 듣고서 시작할게요 | 시작

## 9. 레이저 사용 화재 예방 — seed 바뀜, 전부 실음
- persona: Gregory Shaw (Circulating RN / Male) · mood neutral · 전문적이고 절차에 철저 · 필요한 것을 묻는다 · role colleague
- tagline: Surgeon wants the laser next — what do you need me to bring in?
- brief: 레이저 사용 시 안전 물품과 산소 관리로 화재를 예방하세요.
- goals: ['레이저 안전 물품을 준비한다', '산소 관리로 레이저 화재를 예방한다']
- keyPhrases: ["Let's use laser-safe drapes and an appropriate tube.", 'Can we lower the oxygen before the laser fires?', 'Everyone should wear the right eye protection.']
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline
  - 옛 persona: Surgical Tech / Male · neutral · 전문적이고 절차에 철저 · 항목별로 확인한다
  - 옛 tagline: We're using the laser next — let's switch to laser-safe supplies and lower the oxygen.

### 9.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's use laser-safe drapes and an appropriate tube.
  ko: 레이저 안전 드레이프와 적절한 튜브를 씁시다.
  chunks: Let's use / laser-safe drapes / and an appropriate tube / .
  goal: 1 · tag: 레이저 물품 · icon: shield
  why: laser-safe라는 합성 형용사로 레이저 열에 견디게 만든 물품임을 한 번에 말하고, appropriate로 튜브도 레이저에 맞아야 한다는 조건을 더해요.
  distractorsKo: ['레이저 안전 드레이프와 적절한 튜브를 챙깁시다.', '레이저마다 안전하게 쓰는 튜브가 다릅니다.']
  blank: laser-safe ← ['lead-lined', 'laser-safe', 'patterned', 'oversized']
  decoy: and a parking pass
    decoy@0: and a parking pass laser-safe drapes and an appropriate tube.
    decoy@1: Let's use and a parking pass and an appropriate tube.
    decoy@2: Let's use laser-safe drapes and a parking pass.

### 9.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Can we lower the oxygen before the laser fires?
  ko: 레이저를 쏘기 전에 산소를 낮출 수 있을까요?
  chunks: Can we lower / the oxygen / before / the laser fires / ?
  goal: 2 · tag: 농도 요청 · icon: gear
  why: Can we...?로 낮추는 일을 함께 의논하는 요청 꼴이고, before the laser fires로 레이저가 켜지기 전이라는 시한을 박아요.
  distractorsKo: ['레이저는 쏘는 순간 아주 강한 열을 내요.', '레이저 전에 산소를 낮춰 달라고 마취과에 말할까요?']
  blank: fires ← ['arrives', 'breaks', 'fires', 'cools']
  decoy: the music
    decoy@0: the music the oxygen before the laser fires?
    decoy@1: Can we lower the music before the laser fires?
    decoy@2: Can we lower the oxygen the music the laser fires?
    decoy@3: Can we lower the oxygen before the music?
검토 B가 본 옛 값:
  en: Can we lower the oxygen before the laser fires?
  ko: 레이저를 쏘기 전에 산소를 낮출 수 있을까요?
  chunks: Can we lower / the oxygen / before the laser / fires / ?
  goal: 2 · tag: 농도 요청 · icon: gear
  why: Can we...?로 낮추는 일을 함께 의논하는 요청 꼴이고, before the laser fires로 레이저가 켜지기 전이라는 시한을 박아요.
  distractorsKo: ['레이저는 쏘는 순간 아주 강한 열을 내요.', '레이저 전에 산소를 낮춰 달라고 마취과에 말할까요?']
  blank: fires ← ['arrives', 'breaks', 'fires', 'cools']
  decoy: the music

### 9.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Everyone should wear the right eye protection.
  ko: 모두 알맞은 눈 보호 장비를 착용해야 합니다.
  chunks: Everyone / should wear / the right eye protection / .
  goal: 1 · tag: 보호 장비 · icon: shield
  why: Everyone이 보는 사람뿐 아니라 방 안 모두에게 해당함을 말하고, the right으로 아무 안경이나 되는 것은 아니라는 조건을 더해요.
  distractorsKo: ['모두 착용할 눈 보호 장비를 알맞게 챙겨야 합니다.', '눈 보호 장비는 레이저마다 다릅니다.']
  blank: right ← ['spare', 'new', 'cheap', 'right']
  decoy: the right room number
    decoy@0: the right room number should wear the right eye protection.
    decoy@1: Everyone the right room number the right eye protection.
    decoy@2: Everyone should wear the right room number.
검토 B가 본 옛 값:
  en: Everyone should wear the right eye protection.
  ko: 모두 알맞은 눈 보호 장비를 착용해야 합니다.
  chunks: Everyone should wear / the right / eye protection / .
  goal: 1 · tag: 보호 장비 · icon: shield
  why: Everyone이 보는 사람뿐 아니라 방 안 모두에게 해당함을 말하고, the right으로 아무 안경이나 되는 것은 아니라는 조건을 더해요.
  distractorsKo: ['모두 착용할 눈 보호 장비를 알맞게 챙겨야 합니다.', '눈 보호 장비는 레이저마다 다릅니다.']
  blank: right ← ['spare', 'new', 'cheap', 'right']
  decoy: room number

### 9.3 — B와 다른 필드: 없음
지금:
  en: I'll switch to laser-safe supplies before we start.
  ko: 시작 전에 레이저 안전 물품으로 바꿀게요.
  chunks: I'll switch / to laser-safe supplies / before we start / .
  goal: 1 · tag: 물품 교체 · icon: redo
  why: I'll switch to는 쓰던 것에서 안전한 것으로 갈아탄다는 뜻이고, before we start가 교체의 마감이에요.
  distractorsKo: ['시작 전에 레이저 안전 물품을 미리 꺼낼게요.', '레이저 안전 물품은 포장에 따로 적혀요.']
  blank: laser-safe ← ['laser-safe', 'single-use', 'colorful', 'plain']
  decoy: for the wall clock
    decoy@0: for the wall clock to laser-safe supplies before we start.
    decoy@1: I'll switch for the wall clock before we start.
    decoy@2: I'll switch to laser-safe supplies for the wall clock.

### 9.4 — B와 다른 필드: chunks
지금:
  en: Let's put on eye protection before the laser fires.
  ko: 레이저를 쏘기 전에 눈 보호 장비를 착용합시다.
  chunks: Let's put on / eye protection / before / the laser fires / .
  goal: 2 · tag: 착용 시점 · icon: shield
  why: put on은 착용하는 동작 그 자체이고, before the laser fires가 늦어도 레이저가 켜지기 전이라는 시한이에요.
  distractorsKo: ['레이저를 쏘기 전에 눈 보호 장비를 보관함에서 꺼냅시다.', '레이저는 눈에 닿으면 손상을 줍니다.']
  blank: eye ← ['ear', 'eye', 'foot', 'head']
  decoy: the mop bucket
    decoy@0: the mop bucket eye protection before the laser fires.
    decoy@1: Let's put on the mop bucket before the laser fires.
    decoy@2: Let's put on eye protection the mop bucket the laser fires.
    decoy@3: Let's put on eye protection before the mop bucket.
검토 B가 본 옛 값:
  en: Let's put on eye protection before the laser fires.
  ko: 레이저를 쏘기 전에 눈 보호 장비를 착용합시다.
  chunks: Let's put on / eye protection / before the laser / fires / .
  goal: 2 · tag: 착용 시점 · icon: shield
  why: put on은 착용하는 동작 그 자체이고, before the laser fires가 늦어도 레이저가 켜지기 전이라는 시한이에요.
  distractorsKo: ['레이저를 쏘기 전에 눈 보호 장비를 보관함에서 꺼냅시다.', '레이저는 눈에 닿으면 손상을 줍니다.']
  blank: eye ← ['ear', 'eye', 'foot', 'head']
  decoy: the mop bucket

### 뉘앙스 9·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-lasersafe
    - w-supply
    - w-laser
    cue: '스크럽 → 순회간호사: 레이저를 쓰기 전에 필요한 물품이 아직 준비되지 않았다. 급한 일은 아니라 가볍게 부탁한다.'
    scale:
    - Could you grab laser-safe supplies?
    - We need laser-safe supplies now.
    - Nothing starts without laser-safe supplies.
    answerAt: 0
    why: 레이저를 쓸 때는 레이저에 맞는 안전한 드레이프와 튜브가 필요해요. 급하지 않을 때의 부탁은 가볍고 정중하게 하고, 단호한 말은 정말 시작을 막아야 할 때 남겨 둬요.
    example: Could you grab laser-safe supplies?
    exKo: 레이저 안전 물품 좀 가져다주실래요?

### 뉘앙스 9·1 context — B와 같음
지금:
    kind: context
    words:
    - w-protection
    - w-laser
    word: eye protection
    ko: 눈 보호 장비
    scenes:
    - who: 스크럽 → 수술팀
      icon: me
      en: Everyone should wear the right eye protection.
      ok: true
    - who: 수술 기록
      icon: board
      en: Eye protection worn by all staff; laser-safe supplies in use.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: We'll place eye protection because specular laser reflection can cause retinal injury.
      ok: false
      fix: We'll cover your eyes with protective pads so the laser light can't reach them.
    why: 레이저 반사와 망막 손상 같은 말은 팀끼리의 정확한 설명이에요. 환자에게는 겁을 주고 알아듣기도 어려워서 눈을 가려 보호한다는 쉬운 말이 맞아요.

### 뉘앙스 9·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-lasersafe
    - w-drape
    - w-appropriate
    - w-tube
    who: 스크럽 → 순회간호사 · 레이저를 쓰기 전
    icon: me
    before:
    - ''
    - The laser's ready, so just grab whatever's closest.
    - ''
    options:
    - Let's use laser-safe drapes and an appropriate tube.
    - Regular drapes will do for a quick pass.
    - The laser's ready, so just grab whatever's closest.
    answer: Let's use laser-safe drapes and an appropriate tube.
    notes:
      Let's use laser-safe drapes and an appropriate tube.: 무엇을 써야 하는지 구체적으로 말해서 팀이 같은 물품을 준비한다.
      Regular drapes will do for a quick pass.: 짧게 쓰는 거라고 보통 드레이프로 충분하다고 가정한다. 레이저에는 맞는 물품이 필요하다.
      The laser's ready, so just grab whatever's closest.: 가까운 것을 쓰자고 한다. 레이저에 맞지 않는 물품이 쓰일 수 있다.
    why: 레이저는 쓰는 순간 발화원이 돼요. 물품을 구체적으로 말해서 팀이 같은 안전 물품을 준비하게 해요.
    ko: 레이저 안전 드레이프와 알맞은 튜브를 씁시다

### order 9 — B와 같음
지금:
  ko 레이저 화재 예방 4문장 순서 · why 레이저 안전 물품을 먼저 정하고, 산소를 낮출 수 있는지 묻고, 켜지기 전에 보호 장비를 착용한 뒤, 모두 착용했는지 확인하고 시작해요.
  - Let's use laser-safe drapes and an appropriate tube. | 레이저 안전 드레이프와 적절한 튜브를 씁시다 | 물품
  - Now can we lower the oxygen before the laser fires? | 이제 레이저를 쏘기 전에 산소를 낮출 수 있을까요? | 산소
  - With that done, let's put on eye protection before it fires. | 그다음 쏘기 전에 눈 보호 장비를 착용합시다 | 착용
  - Let's check that everyone's eye protection is on before we start. | 시작 전에 모두 눈 보호 장비를 썼는지 확인합시다 | 확인

## 10. 두경부 수술 산소 관리
- persona: Diane Foster (Anesthesiologist / Female) · mood neutral · 세심하고 위험 관리에 집중 · 조심스럽게 조율한다 · role colleague
- tagline: This is a head and neck case near the oxygen source — let's manage the FiO2 carefully.
- brief: 두경부 수술에서 얼굴 주변 산소를 세심하게 관리하세요.
- goals: ['얼굴 주변 산소 위험을 인지한다', '산소 농도를 안전하게 관리한다']
- keyPhrases: ['Oxygen near the face raises the fire risk here.', 'Can we scavenge or lower the supplemental oxygen?', "Let's keep the concentration as low as safely possible."]

### 10.4 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: I'll watch the field carefully while you manage the FiO2.
  ko: 선생님이 FiO2를 관리하시는 동안 저는 수술 필드를 잘 지켜볼게요.
  chunks: I'll watch / the field carefully / while / you manage the FiO2 / .
  goal: 2 · tag: 역할 분담 · icon: handshake2
  why: while로 두 사람이 동시에 각자 맡은 일을 한다는 분업을 말하고, you manage the FiO2로 산소 농도를 정하는 일은 상대의 몫임을 분명히 해요.
  distractorsKo: ['선생님이 FiO2를 관리하시는 동안 저는 수술 필드를 잘 닦을게요.', '선생님이 FiO2를 기록하시는 동안 저는 수술 필드를 잘 지켜볼게요.']
  blank: FiO2 ← ['specimen', 'incision', 'FiO2', 'tray']
  decoy: the supply cart
    decoy@0: the supply cart the field carefully while you manage the FiO2.
    decoy@1: I'll watch the supply cart while you manage the FiO2.
    decoy@2: I'll watch the field carefully the supply cart you manage the FiO2.
    decoy@3: I'll watch the field carefully while the supply cart.
검토 B가 본 옛 값:
  en: I'll manage the FiO2 carefully during this case.
  ko: 이 케이스 동안 FiO2를 조심스럽게 관리할게요.
  chunks: I'll manage / the FiO2 carefully / during this case / .
  goal: 2 · tag: 관리 약속 · icon: handshake2
  why: during this case로 관리하는 기간을 수술 전체로 잡고, carefully가 조심스러운 태도를 덧붙여요.
  distractorsKo: ['이 케이스 동안 FiO2 수치를 틈틈이 소리 내어 알릴게요.', '이 케이스 동안 FiO2 기록을 꼼꼼히 남길게요.']
  blank: carefully ← ['loudly', 'slowly', 'carefully', 'quietly']
  decoy: during this lunch

## 11. 드레이프 아래 산소 환기 — seed 바뀜, 전부 실음
- persona: Paul Jennings (Scrub Tech / Male) · mood neutral · 침착하고 협조적 · 진행 상황을 알린다 · role colleague
- tagline: Drapes are all up — the surgeon's reaching for the Bovie.
- brief: 드레이프 아래 고인 산소를 배출해 환기하세요.
- goals: ['드레이프 아래 산소를 배출한다', '환기로 화재 위험을 낮춘다']
- keyPhrases: ["Let's ventilate under the drapes before we start.", 'Trapped oxygen needs a path to escape.', 'A minute of airflow lowers the concentration.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Male · neutral · 예방 지향적이고 침착 · 팀에 차분히 제안한다
  - 옛 tagline: Let's open up the drapes a bit so trapped oxygen can escape before cautery.

### 11.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's ventilate under the drapes before we start.
  ko: 시작 전에 드레이프 아래를 환기시킵시다.
  chunks: Let's ventilate / under the drapes / before we start / .
  goal: 1 · tag: 환기 시행 · icon: compass
  why: ventilate under the drapes는 갇힌 산소가 흩어지도록 공기를 통하게 하는 일이고, before we start가 시작 전이라는 시점이에요.
  distractorsKo: ['시작 전에 드레이프 아래 환기시킬 방법을 정합시다.', '갇힌 산소는 작은 불씨도 크게 키웁니다.']
  blank: ventilate ← ['isolate', 'anchor', 'insulate', 'ventilate']
  decoy: behind the drapes
    decoy@0: behind the drapes under the drapes before we start.
    decoy@1: Let's ventilate behind the drapes before we start.
    decoy@2: Let's ventilate under the drapes behind the drapes.

### 11.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Trapped oxygen needs a path to escape.
  ko: 갇힌 산소는 빠져나갈 경로가 필요합니다.
  chunks: Trapped oxygen / needs a path / to escape / .
  goal: 1 · tag: 원리 설명 · icon: bulb
  why: needs a path to escape로 문제를 산소가 있다가 아니라 나갈 곳이 없다로 다시 정의해요.
  distractorsKo: ['갇힌 습기는 빠져나갈 경로가 필요합니다.', '갇힌 열은 빠져나갈 경로가 필요합니다.']
  blank: escape ← ['escape', 'enter', 'hide', 'freeze']
  decoy: to store
    decoy@0: to store needs a path to escape.
    decoy@1: Trapped oxygen to store to escape.
    decoy@2: Trapped oxygen needs a path to store.

### 11.2 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: A minute of airflow lowers the concentration.
  ko: 1분 동안 공기가 통하면 농도가 낮아집니다.
  chunks: A minute of airflow / lowers / the concentration / .
  goal: 2 · tag: 환기 효과 · icon: chartup
  why: airflow를 주어로 효과를 말하는 문장이에요. 시간은 기관 정책과 상황에 따라 달라서 문장의 수치를 기준으로 외우지는 않아요.
  distractorsKo: ['1분 동안 공기가 통하면 온도가 낮아집니다.', '1분 동안 공기가 통하면 습도가 낮아집니다.']
  blank: airflow ← ['silence', 'airflow', 'padding', 'lighting']
  decoy: A moment of calm
    decoy@0: A moment of calm lowers the concentration.
    decoy@1: A minute of airflow A moment of calm the concentration.
    decoy@2: A minute of airflow lowers A moment of calm.
검토 B가 본 옛 값:
  en: A minute of airflow lowers the concentration.
  ko: 1분의 공기 흐름이 농도를 낮춥니다.
  chunks: A minute of airflow / lowers / the concentration / .
  goal: 2 · tag: 환기 효과 · icon: chartup
  why: airflow를 주어로 효과를 말하는 문장이에요. 시간은 기관 정책과 상황에 따라 달라서 문장의 수치를 기준으로 외우지는 않아요.
  distractorsKo: ['1분의 공기 흐름이 온도를 낮춥니다.', '1분의 공기 흐름이 습도를 낮춥니다.']
  blank: airflow ← ['silence', 'airflow', 'padding', 'lighting']
  decoy: A moment of calm

### 11.3 — B와 다른 필드: 없음
지금:
  en: Let's open up the drapes a bit before cautery.
  ko: 소작 전에 드레이프를 조금 열어 둡시다.
  chunks: Let's open up / the drapes / a bit / before cautery / .
  goal: 1 · tag: 드레이프 열기 · icon: chevronUp
  why: open up과 a bit으로 완전히 걷어 내는 게 아니라 틈만 만드는 정도를 말해요.
  distractorsKo: ['드레이프를 열기 전에 집도의에게 물어봅시다.', '조금만 열어도 갇힌 기체가 빠집니다.']
  blank: drapes ← ['gowns', 'pockets', 'drapes', 'tubes']
  decoy: before the elevators
    decoy@0: before the elevators the drapes a bit before cautery.
    decoy@1: Let's open up before the elevators a bit before cautery.
    decoy@2: Let's open up the drapes before the elevators before cautery.
    decoy@3: Let's open up the drapes a bit before the elevators.

### 11.4 — B와 다른 필드: 없음
지금:
  en: I'll check the airflow before we begin.
  ko: 시작 전에 공기 흐름을 확인할게요.
  chunks: I'll check / the airflow / before we begin / .
  goal: 2 · tag: 흐름 점검 · icon: magnify
  why: check the airflow로 확인 대상이 공기의 흐름이고, before we begin이 점검의 시점이에요.
  distractorsKo: ['시작 전에 공기가 나가는 틈부터 찾을게요.', '공기 흐름은 틈에서 손으로 느껴요.']
  blank: check ← ['warm', 'filter', 'cool', 'check']
  decoy: before the huddle
    decoy@0: before the huddle the airflow before we begin.
    decoy@1: I'll check before the huddle before we begin.
    decoy@2: I'll check the airflow before the huddle.

### 뉘앙스 11·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-ventilate
    - w-drape
    - w-open
    cue: '순회간호사 → 스크럽: 소작을 하기 전에 드레이프 아래 공기를 빼 주자고 분명하게 요청한다.'
    scale:
    - Maybe the drapes could breathe a bit.
    - Could we open the drapes a little?
    - Let's ventilate under the drapes first.
    answerAt: 2
    why: 드레이프 아래에 갇힌 산소는 길을 만들어 줘야 빠져나가요. 막연한 바람이나 '조금 열어 볼까요?'보다 '환기합시다' 하고 무엇을 하자는지 분명히 말해야 팀이 빠뜨리지 않아요.
    example: Let's ventilate under the drapes first.
    exKo: 먼저 드레이프 아래를 환기합시다.

### 뉘앙스 11·1 context — B와 같음
지금:
    kind: context
    words:
    - w-ventilate
    - w-drape
    word: ventilate
    ko: 환기하다
    scenes:
    - who: 깨어 있는 환자에게
      icon: me
      en: We're going to ventilate under the drapes before we start.
      ok: false
      fix: We're letting a little fresh air under the cloth so you don't feel stuffy.
    - who: 순회간호사 → 스크럽
      icon: me
      en: Let's ventilate under the drapes before we start.
      ok: true
    - who: 수술 기록
      icon: board
      en: Space under the drapes ventilated before cautery.
      ok: true
    why: ventilate는 수술팀 안에서는 드레이프 아래 공기를 바꾼다는 뜻이지만, 환자는 인공호흡을 한다는 말로 들을 수 있어요. 환자에게는 신선한 공기를 넣는다고 쉽게 말해요.

### 뉘앙스 11·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-open
    - w-drape
    who: 순회간호사 → 스크럽 · 소작 전 드레이프 아래
    icon: me
    before:
    - ''
    - The drapes are stuffy — do something.
    - ''
    options:
    - Oxygen under there will clear up by itself.
    - Let's open up the drapes a bit before cautery.
    - The drapes are stuffy — do something.
    answer: Let's open up the drapes a bit before cautery.
    notes:
      Oxygen under there will clear up by itself.: 갇힌 산소가 저절로 빠진다고 가정한다. 길을 만들지 않으면 그대로 고인다.
      Let's open up the drapes a bit before cautery.: 무엇을 할지 분명히 말해서 스크럽이 바로 손을 쓴다.
      The drapes are stuffy — do something.: '''뭐라도 하라''는 말이라 무엇을 해야 할지 알 수 없다.'
    why: 구체적인 한 마디가 같은 수술 부위를 보는 동료에게 가장 빨리 전달돼요.
    ko: 소작 전에 드레이프를 조금 열어 둡시다

### order 11 — B와 같음
지금:
  ko 드레이프 아래 환기 4문장 순서 · why 갇힌 산소가 문제라는 원리를 먼저 말하고, 환기하자고 정하고, 드레이프를 조금 열고, 그 공기 흐름을 확인해요.
  - Trapped oxygen needs a path to escape. | 갇힌 산소는 빠져나갈 경로가 필요합니다 | 원리
  - So let's ventilate under the drapes before we start. | 그러니 시작 전에 드레이프 아래를 환기시킵시다 | 결정
  - To do that, let's open up the drapes a bit for airflow. | 그러려면 공기가 통하도록 드레이프를 조금 열어 둡시다 | 방법
  - I'll check that airflow before we begin. | 시작 전에 그 공기 흐름을 확인할게요 | 점검

## 12. 발화원 사용 팀 경고 — seed 바뀜, 전부 실음
- persona: Karen Mills (집도의) · mood neutral · 집중하면 말이 짧음 · 필요한 것만 말한다 · role colleague
- tagline: Bovie, please — I'm ready to start.
- brief: 발화원 사용 전 팀에게 명확히 고지하세요.
- goals: ['발화원 사용 전 팀에 고지한다', '팀의 경계를 높인다']
- keyPhrases: ['Announcing: cautery is going active now.', 'Everyone, be aware the ignition source is in use.', "Let's keep oxygen and fuel clear of the tip."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Scrub Tech / Female · neutral · 목소리 크고 소통 명확 · 팀에 크게 알린다
  - 옛 tagline: Heads up, everyone — surgeon's activating the Bovie now, so watch the field.

### 12.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Announcing: cautery is going active now.
  ko: 알립니다: 소작기가 지금 활성화됩니다.
  chunks: Announcing: / cautery / is going active now / .
  goal: 1 · tag: 작동 고지 · icon: speaker
  why: Announcing:으로 문장 앞에서 알리는 행위를 이름 붙여, 듣는 사람이 곧 일어날 일에 대비하게 해요.
  distractorsKo: ['알립니다: 소작기가 곧 활성화됩니다.', '소작기를 켜면 팁이 뜨거워집니다.']
  blank: active ← ['active', 'cold', 'dull', 'slow']
  decoy: is going to the lobby
    decoy@0: is going to the lobby cautery is going active now.
    decoy@1: Announcing: is going to the lobby is going active now.
    decoy@2: Announcing: cautery is going to the lobby.
검토 B가 본 옛 값:
  en: Announcing: cautery is going active now.
  ko: 알립니다: 소작기가 지금 활성화됩니다.
  chunks: Announcing: / cautery is going / active now / .
  goal: 1 · tag: 작동 고지 · icon: speaker
  why: Announcing:으로 문장 앞에서 알리는 행위를 이름 붙여, 듣는 사람이 곧 일어날 일에 대비하게 해요.
  distractorsKo: ['알립니다: 소작기가 곧 활성화됩니다.', '소작기를 켜면 팁이 뜨거워집니다.']
  blank: active ← ['active', 'cold', 'dull', 'slow']
  decoy: to the lobby

### 12.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Everyone, be aware the ignition source is in use.
  ko: 모두, 발화원이 사용 중임을 인지하세요.
  chunks: Everyone / , be aware / the ignition source / is in use / .
  goal: 2 · tag: 인지 요청 · icon: bell
  why: Everyone을 먼저 부르고 be aware로 명령형을 써서, 하던 일을 멈추고 듣게 해요.
  distractorsKo: ['발화원에는 보비와 레이저가 해당돼요.', '모두, 발화원이 사용 중이니 물러서세요.']
  blank: ignition ← ['water', 'ignition', 'sound', 'traffic']
  decoy: be seated
    decoy@0: be seated, be aware the ignition source is in use.
    decoy@1: Everyone be seated the ignition source is in use.
    decoy@2: Everyone, be aware be seated is in use.
    decoy@3: Everyone, be aware the ignition source be seated.

### 12.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's keep oxygen and fuel clear of the tip.
  ko: 산소와 가연물을 팁에서 멀리 둡시다.
  chunks: Let's keep / oxygen and fuel / clear / of the tip / .
  goal: 2 · tag: 거리 두기 · icon: shield
  why: keep ... clear of는 치우는 게 아니라 일정한 거리를 유지한다는 뜻이고, 산소와 가연물을 묶어 두 요소를 한 번에 짚어요.
  distractorsKo: ['산소와 가연물을 치우고 팁을 켭시다.', '소작기 팁은 쓰고 나서도 한동안 뜨겁습니다.']
  blank: tip ← ['table', 'door', 'tip', 'chart']
  decoy: of the lunch menu
    decoy@0: of the lunch menu oxygen and fuel clear of the tip.
    decoy@1: Let's keep of the lunch menu clear of the tip.
    decoy@2: Let's keep oxygen and fuel of the lunch menu of the tip.
    decoy@3: Let's keep oxygen and fuel clear of the lunch menu.

### 12.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: I'll call it out every time before you activate it.
  ko: 선생님이 켜시기 전에 매번 소리 내어 알릴게요.
  chunks: I'll call it out / every time / before / you activate it / .
  goal: 1 · tag: 고지 습관 · icon: speaker
  why: every time ... before로 예외 없이 켜기 직전에 알린다는 규칙을 못 박고, you로 켜는 사람은 상대임을 분명히 해요.
  distractorsKo: ['선생님이 켜시기 전에 매번 팁 주변을 살필게요.', '선생님이 켜시기 전에 매번 출력을 소리 내어 읽을게요.']
  blank: activate ← ['clean', 'drop', 'reset', 'activate']
  decoy: every payday
    decoy@0: every payday every time before you activate it.
    decoy@1: I'll call it out every payday before you activate it.
    decoy@2: I'll call it out every time every payday you activate it.
    decoy@3: I'll call it out every time before every payday.
검토 B가 본 옛 값:
  en: I'll call it out every time before I activate it.
  ko: 작동시킬 때마다 매번 소리 내어 알릴게요.
  chunks: I'll call it out / every time / before I / activate it / .
  goal: 1 · tag: 고지 습관 · icon: speaker
  why: every time ... before로 예외 없이 켜기 직전에 알린다는 규칙을 못 박아요.
  distractorsKo: ['매번 알린 뒤에 팁 주변도 살필게요.', '출력은 집도의가 요청한 값에 맞춰요.']
  blank: activate ← ['clean', 'drop', 'reset', 'activate']
  decoy: every payday

### 12.4 — B와 다른 필드: 없음
지금:
  en: Let's make sure the field is clear before cautery.
  ko: 소작 전에 수술 부위가 비어 있는지 확인합시다.
  chunks: Let's make sure / the field / is clear / before cautery / .
  goal: 2 · tag: 부위 비우기 · icon: check
  why: make sure ... is clear는 눈으로 확인한 결과를 요구하고, before cautery가 켜기 전이라는 시점을 박아요.
  distractorsKo: ['소작 전에 수술 부위를 비울 사람을 고릅시다.', '비워 둔 수술 부위에서 소작기를 안전하게 씁니다.']
  blank: field ← ['field', 'tray', 'floor', 'hallway']
  decoy: before the stairwell
    decoy@0: before the stairwell the field is clear before cautery.
    decoy@1: Let's make sure before the stairwell is clear before cautery.
    decoy@2: Let's make sure the field before the stairwell before cautery.
    decoy@3: Let's make sure the field is clear before the stairwell.

### 뉘앙스 12·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-cautery
    - w-active
    cue: '스크럽 → 수술팀: 소작기를 막 켜기 직전의 평상시 한 마디다. 이상한 일은 없고 짧게 알린다.'
    scale:
    - Cautery going active now.
    - Cautery going active — everyone stop what you're doing.
    - Everyone freeze — cautery's going active!
    answerAt: 0
    why: 발화원을 쓰기 전에 알리는 일은 매번 하는 습관이에요. 평상시에는 짧고 분명하면 충분하고, 말이 길어질수록 팀이 듣는 데 시간이 걸려요.
    example: Cautery going active now.
    exKo: 지금 소작기를 켭니다.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-cautery
    - w-active
    cue: '스크럽 → 수술팀: 소작기를 막 켜기 직전의 평상시 한 마디다. 이상한 일은 없고 짧게 알린다.'
    scale:
    - Cautery going active now.
    - Cautery going active — keep clear, team.
    - Cautery active — everyone eyes on the field.
    answerAt: 0
    why: 발화원을 쓰기 전에 알리는 일은 매번 하는 습관이에요. 평상시에는 짧고 분명하면 충분하고, 말이 길어질수록 팀이 듣는 데 시간이 걸려요.
    example: Cautery going active now.
    exKo: 지금 소작기를 켭니다.

### 뉘앙스 12·1 context — B와 다름
지금:
    kind: context
    words:
    - w-cautery
    word: cautery
    ko: 소작기
    scenes:
    - who: 스크럽 → 수술팀
      icon: me
      en: 'Announcing: cautery is going active now.'
      ok: true
    - who: 수술 기록
      icon: board
      en: Cautery used with a team announcement each time.
      ok: true
    - who: 국소마취 중인 환자에게
      icon: me
      en: The cautery is going live at coag setting now.
      ok: false
      fix: The surgeon is going to use a small heated tool — you may smell something, which is normal.
    why: cautery와 설정 이름은 수술팀 안에서 쓰는 말이에요. 깨어 있는 환자에게는 풀지 않은 약어가 불안만 줘서, 무슨 일이 일어나고 무엇을 느낄지 쉽게 알려 줘요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-cautery
    word: cautery
    ko: 소작기
    scenes:
    - who: 스크럽 → 수술팀
      icon: me
      en: 'Announcing: cautery is going active now.'
      ok: true
    - who: 수술 기록
      icon: board
      en: Cautery used with a team announcement each time.
      ok: true
    - who: 국소마취 중인 환자에게
      icon: me
      en: The cautery is going live at coag setting now.
      ok: false
      fix: I'm going to use a small heated tool — you may smell something, which is normal.
    why: cautery와 설정 이름은 수술팀 안에서 쓰는 말이에요. 깨어 있는 환자에게는 풀지 않은 약어가 불안만 줘서, 무슨 일이 일어나고 무엇을 느낄지 쉽게 알려 줘요.

### 뉘앙스 12·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-cautery
    - w-active
    who: 스크럽 → 수술팀 · 소작기를 켜기 전
    icon: me
    before:
    - ''
    - Heads up!
    - ''
    options:
    - 'Announcing: cautery is going active now.'
    - Heads up!
    - It's going active — tell me if there's a problem.
    answer: 'Announcing: cautery is going active now.'
    notes:
      'Announcing: cautery is going active now.': 무엇이 켜지는지 분명히 말해서 팀이 위험을 알고 대비한다.
      Heads up!: 무엇이 일어나는지 말하지 않아서 팀이 대비할 수 없다.
      It's going active — tell me if there's a problem.: 문제가 있으면 알려 달라고 미룬다. 켜기 전에 팀이 대비하도록 먼저 알리는 말이 아니다.
    why: 누가 무엇을 켜는지 분명한 한 문장이면 팀이 같은 순간에 같은 위험을 의식해요.
    ko: 알립니다, 소작기를 지금 켭니다

### order 12 — B와 같음
지금:
  ko 발화원 사용 4문장 순서 · why 산소와 가연물을 팁에서 떨어뜨리고, 수술 부위가 비었는지 확인한 뒤, 켜기 직전에 알리고, 사용 중임을 모두에게 인지시켜요.
  - Let's keep oxygen and fuel clear of the tip. | 산소와 가연물을 팁에서 멀리 둡시다 | 거리
  - With that done, is the field clear before cautery? | 그렇게 했다면 소작 전에 수술 부위가 비었나요? | 확인
  - Announcing: cautery is going active now. | 알립니다: 소작기가 지금 활성화됩니다 | 고지
  - Everyone, be aware the ignition source is in use. | 모두, 발화원이 사용 중임을 인지하세요 | 인지

## 13. 상체 고위험 부위 확인 — seed 바뀜, 전부 실음
- persona: Brian Foster (Scrub Tech / Male) · mood neutral · 배우려는 자세가 있음 · 궁금한 것을 묻는다 · role colleague
- tagline: This one's a neck incision — anything special we should watch for?
- brief: 상체 수술의 화재 고위험 부위를 팀과 확인하세요.
- goals: ['상체 화재 고위험 부위를 인지한다', '위험을 팀과 공유한다']
- keyPhrases: ['Surgery above the chest is higher fire risk.', 'Oxygen tends to collect near the head and neck.', "Let's stay extra cautious with ignition here."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Male · neutral · 위험 감지에 민감 · 위험을 짚어 알린다
  - 옛 tagline: This incision's above the xiphoid, so we're in a high-risk zone for fire — let's be careful.

### 13.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Surgery above the chest is higher fire risk.
  ko: 가슴 위쪽 수술은 화재 위험이 더 높습니다.
  chunks: Surgery / above the chest / is higher fire risk / .
  goal: 1 · tag: 고위험 부위 · icon: siren
  why: above the chest로 위험이 높아지는 기준선을 몸의 위치로 정하고, higher로 비교급을 써서 다른 부위와의 상대 비교를 해요.
  distractorsKo: ['가슴 위쪽 수술은 머리맡에서 환자를 지켜봅니다.', '가슴 위쪽 수술은 팔을 몸 옆에 둡니다.']
  blank: fire ← ['bleeding', 'fire', 'infection', 'fall']
  decoy: above the door
    decoy@0: above the door above the chest is higher fire risk.
    decoy@1: Surgery above the door is higher fire risk.
    decoy@2: Surgery above the chest above the door.
검토 B가 본 옛 값:
  en: Surgery above the chest is higher fire risk.
  ko: 가슴 위쪽 수술은 화재 위험이 더 높습니다.
  chunks: Surgery above the chest / is higher / fire risk / .
  goal: 1 · tag: 고위험 부위 · icon: siren
  why: above the chest로 위험이 높아지는 기준선을 몸의 위치로 정하고, higher로 비교급을 써서 다른 부위와의 상대 비교를 해요.
  distractorsKo: ['가슴 위쪽 수술은 머리맡에서 환자를 지켜봅니다.', '가슴 위쪽 수술은 팔을 몸 옆에 둡니다.']
  blank: fire ← ['bleeding', 'fire', 'infection', 'fall']
  decoy: above the door

### 13.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Oxygen tends to collect near the head and neck.
  ko: 산소는 머리와 목 근처에 모이는 경향이 있습니다.
  chunks: Oxygen tends / to collect / near the head / and neck / .
  goal: 1 · tag: 산소 특성 · icon: bulb
  why: tends to로 항상은 아니지만 흔히 그렇다는 경향을 말하고, collect near가 머리와 목 쪽에 고이는 위치를 짚어요.
  distractorsKo: ['습기는 머리와 목 근처에 모이는 경향이 있습니다.', '땀은 등과 엉덩이 아래에 모이는 경향이 있습니다.']
  blank: collect ← ['drain', 'sink', 'collect', 'dissolve']
  decoy: near the lobby
    decoy@0: near the lobby to collect near the head and neck.
    decoy@1: Oxygen tends near the lobby near the head and neck.
    decoy@2: Oxygen tends to collect near the lobby and neck.
    decoy@3: Oxygen tends to collect near the head near the lobby.

### 13.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's stay extra cautious with ignition here.
  ko: 여기서는 발화원에 각별히 조심합시다.
  chunks: Let's stay extra cautious / with ignition / here / .
  goal: 1 · tag: 각별 조심 · icon: shield
  why: extra cautious는 평소 주의에 한 겹을 더하라는 뜻이고, with ignition으로 조심할 대상을 발화원으로 좁혀요.
  distractorsKo: ['발화원을 쓸 때마다 복창합시다.', '발화원은 소작기와 레이저가 대표적입니다.']
  blank: ignition ← ['paperwork', 'charting', 'scheduling', 'ignition']
  decoy: with the parking lot
    decoy@0: with the parking lot with ignition here.
    decoy@1: Let's stay extra cautious with the parking lot here.
    decoy@2: Let's stay extra cautious with ignition with the parking lot.

### 13.3 — B와 다른 필드: 없음
지금:
  en: This incision's above the xiphoid, so we're in a high-risk zone.
  ko: 이 절개 부위는 검상돌기보다 위라 고위험 구역입니다.
  chunks: This incision's / above the xiphoid / , so we're in / a high-risk zone / .
  goal: 1 · tag: 구역 판정 · icon: pushpin
  why: above the xiphoid로 해부학적 기준선을 대고, so로 그 위치에서 곧바로 고위험이라는 결론을 이끌어 근거와 판정을 한 문장에 묶어요.
  distractorsKo: ['검상돌기는 가슴뼈 맨 아래에 있는 작은 뼈입니다.', '고위험 구역에서는 산소와 소작기를 함께 쓰는 일이 많습니다.']
  blank: xiphoid ← ['xiphoid', 'navel', 'pelvis', 'groin']
  decoy: a blue zone
    decoy@0: a blue zone above the xiphoid, so we're in a high-risk zone.
    decoy@1: This incision's a blue zone, so we're in a high-risk zone.
    decoy@2: This incision's above the xiphoid a blue zone a high-risk zone.
    decoy@3: This incision's above the xiphoid, so we're in a blue zone.

### 13.4 — B와 다른 필드: chunks
지금:
  en: Let's share this risk with the whole team.
  ko: 이 위험을 팀 전체와 공유합시다.
  chunks: Let's share / this risk / with the whole team / .
  goal: 2 · tag: 위험 공유 · icon: speech
  why: share this risk with the whole team으로 혼자 알고 있지 않고 모두와 나눈다는 뜻이고, whole로 빠지는 사람이 없어야 한다는 범위를 밝혀요.
  distractorsKo: ['이 위험을 팀 전체와 점검합시다.', '이 위험을 팀 전체에 문자로 보냅시다.']
  blank: share ← ['log', 'share', 'rank', 'count']
  decoy: with the front
    decoy@0: with the front this risk with the whole team.
    decoy@1: Let's share with the front with the whole team.
    decoy@2: Let's share this risk with the front.
검토 B가 본 옛 값:
  en: Let's share this risk with the whole team.
  ko: 이 위험을 팀 전체와 공유합시다.
  chunks: Let's share / this risk / with the whole / team / .
  goal: 2 · tag: 위험 공유 · icon: speech
  why: share this risk with the whole team으로 혼자 알고 있지 않고 모두와 나눈다는 뜻이고, whole로 빠지는 사람이 없어야 한다는 범위를 밝혀요.
  distractorsKo: ['이 위험을 팀 전체와 점검합시다.', '이 위험을 팀 전체에 문자로 보냅시다.']
  blank: share ← ['log', 'share', 'rank', 'count']
  decoy: with the front

### 뉘앙스 13·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-highrisk
    - w-share
    - w-team
    cue: '순회간호사 → 수술팀: 이 절개가 화재 위험이 높은 구역이라는 걸 혼자 알고 있지 않고 팀 전체가 듣게 짚어 준다.'
    scale:
    - Noting that this is a high-risk zone.
    - Let's flag this high-risk zone to everyone.
    - Nobody activates until we've shared this risk.
    answerAt: 1
    why: 고위험 구역이라는 사실은 팀 모두가 알 때 의미가 있어요. 혼잣말처럼 적어 두거나 시작을 막는 선언보다, 함께 알리자는 말이 팀이 같은 위험을 알게 해요.
    example: Let's flag this high-risk zone to everyone.
    exKo: 이 고위험 구역을 모두에게 알립시다.

### 뉘앙스 13·1 context — B와 같음
지금:
    kind: context
    words:
    - w-highrisk
    word: high-risk
    ko: 고위험의
    scenes:
    - who: 깨어 있는 환자에게
      icon: me
      en: Your incision lands in a high-risk zone above the xiphoid for ignition.
      ok: false
      fix: We take extra safety steps for surgery near the chest and face.
    - who: 순회간호사 → 수술팀
      icon: me
      en: This incision's above the xiphoid, so we're in a high-risk zone.
      ok: true
    - who: 수술 기록
      icon: board
      en: 'High-risk site for fire: incision above the xiphoid; team informed.'
      ok: true
    why: 검상돌기 위쪽이라는 구역 설명은 팀끼리의 정확한 위험 표현이에요. 환자에게는 풀이 없는 해부학 용어와 위험 표현이 겁만 줘요.

### 뉘앙스 13·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-share
    - w-risk
    - w-team
    who: 순회간호사 → 수술팀 · 고위험 구역을 알릴 때
    icon: me
    before:
    - ''
    - This is a high-risk zone, in case anyone cares.
    - ''
    options:
    - I told the surgeon already, so we're set.
    - This is a high-risk zone, in case anyone cares.
    - Let's share this risk with the whole team.
    answer: Let's share this risk with the whole team.
    notes:
      I told the surgeon already, so we're set.: 한 사람에게만 알려 놓고 끝낸다. 팀 전체가 같은 위험을 알지 못한다.
      This is a high-risk zone, in case anyone cares.: 듣든 말든 상관없다는 말투라 팀이 위험을 가볍게 들을 수 있다.
      Let's share this risk with the whole team.: 함께 알리자는 말이라 모두가 위험을 같이 갖는다.
    why: 위험은 팀 전체가 같이 알아야 줄어요. '모두에게'를 분명히 말하는 것이 핵심이에요.
    ko: 이 위험을 팀 전체와 공유합시다

### order 13 — B와 같음
지금:
  ko 상체 고위험 4문장 순서 · why 위치로 고위험 구역임을 먼저 판정하고, 이 구역의 산소 특성을 설명하고, 발화원에 조심하자고 하고, 팀 전체와 공유해요.
  - This incision's above the xiphoid, so we're in a high-risk zone. | 이 절개 부위는 검상돌기보다 위라 고위험 구역입니다 | 판정
  - In this zone, oxygen tends to collect near the head and neck. | 이 구역에서는 산소가 머리와 목 근처에 모이는 경향이 있습니다 | 특성
  - So let's stay extra cautious with ignition here. | 그러니 여기서는 발화원에 각별히 조심합시다 | 주의
  - Let's share that caution with the whole team. | 그 주의를 팀 전체와 공유합시다 | 공유

## 14. 화재 위험 사전 평가 — seed 바뀜, 전부 실음
- persona: Olivia Barnes (집도의) · mood neutral · 빨리 시작하고 싶어 함 · 서둘러 넘어가려 한다 · role colleague
- tagline: Patient, site, and procedure are confirmed — anything else before we begin?
- brief: 수술 전 time-out에서 화재 위험을 사전 평가하세요.
- goals: ['화재 위험을 사전에 평가한다', '예방 계획을 팀과 합의한다']
- keyPhrases: ["Let's run our fire risk assessment now.", "We have oxygen, an ignition source, and fuel — that's high risk.", "Let's agree on our precautions before starting."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Charge Nurse / Female · neutral · 체계적이고 예방 중심 · 체크리스트를 짚는다
  - 옛 tagline: During time-out, let's score this case's fire risk before we begin.

### 14.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's run our fire risk assessment now.
  ko: 지금 화재 위험 평가를 실행합시다.
  chunks: Let's run / our fire risk assessment / now / .
  goal: 1 · tag: 평가 실행 · icon: check
  why: run은 항목을 하나씩 돌려 보며 실제로 수행한다는 뜻이고, now가 지금 이 자리에서 한다는 시점이에요.
  distractorsKo: ['먼저 점수표부터 꺼냅시다.', '화재 위험 평가에는 점수표를 씁니다.']
  blank: assessment ← ['alarm', 'poster', 'assessment', 'equipment']
  decoy: our umbrella stand
    decoy@0: our umbrella stand our fire risk assessment now.
    decoy@1: Let's run our umbrella stand now.
    decoy@2: Let's run our fire risk assessment our umbrella stand.

### 14.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: We have oxygen, an ignition source, and fuel — that's high risk.
  ko: 산소, 발화원, 가연물이 다 있으니 고위험입니다.
  chunks: We have oxygen / , an ignition source / , and fuel / — that's high risk / .
  goal: 1 · tag: 위험 결론 · icon: siren
  why: 세 요소가 모였다는 사실을 먼저 나열하고, 대시 뒤에 판정을 붙여 결론을 한 호흡에 줘요.
  distractorsKo: ['위험이 낮아 보여도 평가는 시작 전에 마칩니다.', '고위험 케이스는 팀 전체에 미리 알립니다.']
  blank: fuel ← ['saline', 'suction', 'irrigation', 'fuel']
  decoy: , and light
    decoy@0: , and light, an ignition source, and fuel — that's high risk.
    decoy@1: We have oxygen, and light, and fuel — that's high risk.
    decoy@2: We have oxygen, an ignition source, and light — that's high risk.
    decoy@3: We have oxygen, an ignition source, and fuel, and light.

### 14.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's agree on our precautions before starting.
  ko: 시작 전에 예방 조치에 합의합시다.
  chunks: Let's agree / on our precautions / before starting / .
  goal: 2 · tag: 조치 합의 · icon: handshake2
  why: agree on은 각자 알아서가 아니라 같은 조치를 하기로 말로 맞춘다는 뜻이고, before starting이 합의의 마감이에요.
  distractorsKo: ['시작 전에 예방 조치를 기록합시다.', '시작 전에 예방 조치를 복창합시다.']
  blank: precautions ← ['precautions', 'schedules', 'breaks', 'rotations']
  decoy: on the cafeteria menu
    decoy@0: on the cafeteria menu on our precautions before starting.
    decoy@1: Let's agree on the cafeteria menu before starting.
    decoy@2: Let's agree on our precautions on the cafeteria menu.

### 14.3 — B와 다른 필드: chunks
지금:
  en: During time-out, let's score this case's fire risk.
  ko: 타임아웃 중에 이 케이스의 화재 위험을 평가합시다.
  chunks: During time-out / , let's score / this case's fire risk / .
  goal: 1 · tag: 타임아웃 평가 · icon: board
  why: During time-out으로 이미 정해진 회의 안에 평가를 끼워 넣어 따로 시간을 내지 않아도 되게 해요.
  distractorsKo: ['타임아웃 중에 화재 위험을 평가할 시간을 정합시다.', '타임아웃은 시작 직전에 팀 전체가 모여서 합니다.']
  blank: time-out ← ['positioning', 'time-out', 'transport', 'cleanup']
  decoy: the parking garage's
    decoy@0: the parking garage's, let's score this case's fire risk.
    decoy@1: During time-out the parking garage's this case's fire risk.
    decoy@2: During time-out, let's score the parking garage's.
검토 B가 본 옛 값:
  en: During time-out, let's score this case's fire risk.
  ko: 타임아웃 중에 이 케이스의 화재 위험을 평가합시다.
  chunks: During time-out / , let's score / this case's / fire risk / .
  goal: 1 · tag: 타임아웃 평가 · icon: board
  why: During time-out으로 이미 정해진 회의 안에 평가를 끼워 넣어 따로 시간을 내지 않아도 되게 해요.
  distractorsKo: ['타임아웃 중에 화재 위험을 평가할 시간을 정합시다.', '타임아웃은 시작 직전에 팀 전체가 모여서 합니다.']
  blank: time-out ← ['positioning', 'time-out', 'transport', 'cleanup']
  decoy: the parking garage's

### 14.4 — B와 다른 필드: 없음
지금:
  en: I'll confirm our precautions with the whole team.
  ko: 팀 전체와 예방 조치를 확인할게요.
  chunks: I'll confirm / our precautions / with the whole team / .
  goal: 2 · tag: 조치 확인 · icon: check
  why: I'll confirm ... with the whole team으로 내가 먼저 나서서 모두와 맞춰 보겠다는 약속이고, whole로 빠지는 사람이 없게 하겠다는 범위예요.
  distractorsKo: ['먼저 팀 전체를 한자리에 모을게요.', '팀 전체와 조치를 나눠 맡을게요.']
  blank: precautions ← ['allergies', 'supplies', 'precautions', 'schedules']
  decoy: with the front desk
    decoy@0: with the front desk our precautions with the whole team.
    decoy@1: I'll confirm with the front desk with the whole team.
    decoy@2: I'll confirm our precautions with the front desk.

### 뉘앙스 14·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-run
    - w-fire
    - w-risk
    - w-assessment
    cue: '책임 간호사 → 팀: 타임아웃에서 화재 위험 평가를 건너뛰지 않고 점수까지 매기자고 분명히 말한다.'
    scale:
    - Does anyone have a fire-risk worry?
    - Let's glance at the fire risk now.
    - Let's score the fire risk before we start.
    answerAt: 2
    why: 타임아웃은 시작 전에 팀이 함께 확인하는 자리예요. '걱정 있나요?'나 '훑어보자'로는 평가가 빠지기 쉽고, 점수를 매기자고 해야 위험을 같은 기준으로 말하게 돼요.
    example: Let's score the fire risk before we start.
    exKo: 시작 전에 화재 위험 점수를 매깁시다.

### 뉘앙스 14·1 context — B와 같음
지금:
    kind: context
    words:
    - w-precaution
    word: precautions
    ko: 예방 조치
    scenes:
    - who: 책임 간호사 → 수술팀
      icon: me
      en: Let's agree on our precautions before starting.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: For the fire risk, our precautions include FiO2 titration and tenting the drapes.
      ok: false
      fix: We've gone over how we keep sparks and extra oxygen apart during your surgery.
    - who: 수술 기록
      icon: board
      en: Fire precautions agreed with the team at time-out.
      ok: true
    why: 예방 조치의 구체적인 항목은 팀끼리 정확하게 말해도 돼요. 환자에게는 약어와 전문 절차를 풀지 않고 말하면 이해가 안 되니, 환자가 알아들을 수 있는 쉬운 설명이 맞아요.

### 뉘앙스 14·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-agree
    - w-precaution
    - w-start
    who: 책임 간호사 → 수술팀 · 타임아웃
    icon: me
    before:
    - ''
    - Fire risk — we're fine, right? Okay, moving on.
    - ''
    options:
    - Fire risk — we're fine, right? Okay, moving on.
    - Let's agree on our precautions before starting.
    - I'll confirm the precautions with anesthesia later.
    answer: Let's agree on our precautions before starting.
    notes:
      Fire risk — we're fine, right? Okay, moving on.: 대답을 기다리지 않고 넘어간다. 의견이 있는 사람이 말할 틈이 없다.
      Let's agree on our precautions before starting.: 함께 정하자는 말이라 팀이 같은 예방 조치를 갖는다.
      I'll confirm the precautions with anesthesia later.: 한 사람과 나중에 확인하겠다고 미룬다. 팀 전체가 시작 전에 정하지 못한다.
    why: 타임아웃은 팀 모두가 같은 계획에 동의하는 자리라서, 대답할 틈을 주는 말이 맞아요.
    ko: 시작 전에 예방 조치에 합의합시다
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-agree
    - w-precaution
    - w-start
    who: 책임 간호사 → 수술팀 · 타임아웃
    icon: me
    before:
    - ''
    - Fire risk — we're fine, right? Okay, moving on.
    - ''
    options:
    - Fire risk — we're fine, right? Okay, moving on.
    - Let's agree on our precautions before starting.
    - I'll confirm the precautions with the surgeon later.
    answer: Let's agree on our precautions before starting.
    notes:
      Fire risk — we're fine, right? Okay, moving on.: 대답을 기다리지 않고 넘어간다. 의견이 있는 사람이 말할 틈이 없다.
      Let's agree on our precautions before starting.: 함께 정하자는 말이라 팀이 같은 예방 조치를 갖는다.
      I'll confirm the precautions with the surgeon later.: 한 사람과 나중에 확인하겠다고 미룬다. 팀 전체가 시작 전에 정하지 못한다.
    why: 타임아웃은 팀 모두가 같은 계획에 동의하는 자리라서, 대답할 틈을 주는 말이 맞아요.
    ko: 시작 전에 예방 조치에 합의합시다

### order 14 — B와 같음
지금:
  ko 화재 위험 평가 4문장 순서 · why 평가를 시작하고, 세 요소가 다 있어 고위험이라는 결과를 말하고, 예방 조치에 합의한 뒤, 팀 전체와 확인해요.
  - Let's run our fire risk assessment now. | 지금 화재 위험 평가를 실행합시다 | 평가
  - Based on that, we have oxygen, an ignition source, and fuel — that's high risk. | 그 결과 산소, 발화원, 가연물이 다 있으니 고위험입니다 | 결과
  - So let's agree on our precautions before starting. | 그러니 시작 전에 예방 조치에 합의합시다 | 합의
  - I'll confirm those precautions with the whole team. | 그 예방 조치를 팀 전체와 확인할게요 | 확인

## 15. 드레이프 발화 초기 대응 — seed 바뀜, 전부 실음
- persona: Tyler Grant (Circulating RN / Male) · mood worried · 확신이 없으면 머뭇거림 · 머뭇거리며 묻는다 · role colleague
- tagline: Is that smoke coming off the drape?!
- brief: 드레이프에 불이 붙은 초기에 즉시 소화하세요.
- goals: ['드레이프 화재를 즉시 소화한다', '팀과 신속히 협력해 확산을 막는다']
- keyPhrases: ['Fire on the drapes — pour saline now!', 'Smother it and pull the burning drape away.', 'Call it out so the whole team responds.']
- 바뀐 seed 필드: persona.sub, persona.mood, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Scrub Tech / Male · panic · 위기에 빠르게 반응 · 다급하게 지시한다
  - 옛 tagline: The drape just caught — grab the saline, I'm smothering it now!

### 15.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Fire on the drapes — pour saline now!
  ko: 드레이프에 불이 붙었습니다 — 지금 생리식염수를 부으세요!
  chunks: Fire on the drapes / — pour saline / now / !
  goal: 1 · tag: 진화 지시 · icon: fire
  why: Fire on the drapes로 상황을 먼저 외쳐 알리고, 대시 뒤 pour saline now로 곧바로 할 일을 명령형으로 붙여요. 알림과 지시가 한 문장이에요.
  distractorsKo: ['환자 머리카락에 불이 붙었습니다 — 지금 생리식염수를 부으세요!', '드레이프에 불이 붙었습니다 — 생리식염수는 불길을 식혀요.']
  blank: Fire ← ['Smoke', 'Steam', 'Sparks', 'Fire']
  decoy: Smoke near the drapes
    decoy@0: Smoke near the drapes — pour saline now!
    decoy@1: Fire on the drapes Smoke near the drapes now!
    decoy@2: Fire on the drapes — pour saline Smoke near the drapes!

### 15.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Smother it and pull the burning drape away.
  ko: 덮어 끄고 타는 드레이프를 떼어 내세요.
  chunks: Smother it / and pull / the burning drape away / .
  goal: 1 · tag: 덮기·제거 · icon: fire
  why: Smother it과 pull ... away를 and로 이어 두 동작을 한 지시로 묶어서, 불을 덮는 일과 타는 것을 떼는 일이 함께 일어나게 해요.
  distractorsKo: ['덮어 끌 때는 젖은 수건을 주로 써요.', '타는 드레이프는 연기가 짙게 나요.']
  blank: burning ← ['burning', 'wet', 'torn', 'old']
  decoy: and tape
    decoy@0: and tape and pull the burning drape away.
    decoy@1: Smother it and tape the burning drape away.
    decoy@2: Smother it and pull and tape.

### 15.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Call it out so the whole team responds.
  ko: 소리 내어 알려서 팀 전체가 대응하게 합시다.
  chunks: Call it out / so the whole team / responds / .
  goal: 2 · tag: 큰 소리 알림 · icon: speaker
  why: Call it out으로 불을 본 사람이 소리 내어 알린다는 동작을 명령하고, so ... responds로 알리는 이유를 팀 전체의 대응으로 이어요.
  distractorsKo: ['소리 내어 알린 뒤 바로 불을 덮읍시다.', '소방 훈련에서도 소리 내어 알리는 것부터 연습합니다.']
  blank: whole ← ['other', 'whole', 'next', 'new']
  decoy: so the vending machine
    decoy@0: so the vending machine so the whole team responds.
    decoy@1: Call it out so the vending machine responds.
    decoy@2: Call it out so the whole team so the vending machine.

### 15.3 — B와 다른 필드: 없음
지금:
  en: The drape just caught — grab the saline, I'm smothering it now!
  ko: 드레이프에 방금 불이 붙었어요 — 생리식염수 주세요, 지금 덮어 끄고 있습니다!
  chunks: The drape just caught / — grab the saline / , I'm smothering it / now / !
  goal: 1 · tag: 진화 보고 · icon: fire
  why: The drape just caught로 방금 일어난 일임을 just로 짚고, grab the saline과 I'm smothering it now로 요청과 현재 행동을 한 문장에 나눠 맡겨요.
  distractorsKo: ['가운에 방금 불이 붙었어요 — 생리식염수 주세요, 지금 덮어 끄고 있습니다!', '드레이프에 방금 불이 붙었어요 — 불붙은 드레이프는 연기가 짙게 납니다.']
  blank: caught ← ['slipped', 'tore', 'caught', 'fell']
  decoy: — the door code
    decoy@0: — the door code — grab the saline, I'm smothering it now!
    decoy@1: The drape just caught — the door code, I'm smothering it now!
    decoy@2: The drape just caught — grab the saline — the door code now!
    decoy@3: The drape just caught — grab the saline, I'm smothering it — the door code!

### 15.4 — B와 다른 필드: 없음
지금:
  en: Let's pull the burning drape off the field.
  ko: 타는 드레이프를 수술 부위에서 떼어 냅시다.
  chunks: Let's pull / the burning drape / off the field / .
  goal: 2 · tag: 제거 제안 · icon: fire
  why: Let's pull ... off the field는 공동 제안 꼴이지만 급박한 상황이라 지시처럼 들리고, off the field가 떼어 낼 곳을 알려요.
  distractorsKo: ['타는 드레이프는 아주 빠르게 번집니다.', '타는 드레이프에서는 불똥이 아래로 떨어집니다.']
  blank: burning ← ['folded', 'clean', 'torn', 'burning']
  decoy: off the coat hooks
    decoy@0: off the coat hooks the burning drape off the field.
    decoy@1: Let's pull off the coat hooks off the field.
    decoy@2: Let's pull the burning drape off the coat hooks.

### 뉘앙스 15·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-fire
    - w-drape
    - w-saline
    cue: '스크럽 → 팀: 드레이프에서 불이 난 첫 순간이다. 알리면서 바로 끄게 한다.'
    scale:
    - Um, is the drape smoking a bit?
    - Fire on the drape — pour saline on it!
    - Fire! Everyone out of the room now!
    answerAt: 1
    why: 불이 난 첫 순간에는 무엇이 어디서 났는지와 할 일을 함께 짧게 외쳐요. 머뭇거리며 물으면 몇 초를 잃고, 처음부터 모두 나가라고 하면 끌 수 있는 불을 두고 떠나게 돼요. 대피는 처음 시도로 꺼지지 않고 번질 때 해요.
    example: Fire on the drape — pour saline on it!
    exKo: 드레이프에 불이야 — 식염수 부어요!
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-fire
    - w-drape
    - w-saline
    cue: '스크럽 → 팀: 드레이프에서 불이 난 첫 순간이다. 무엇보다 팀 전체가 일단 알아듣게 한다.'
    scale:
    - Fire on the drape — team, hear me!
    - Fire on the drape — saline, please!
    - Fire on the drape — saline and smother!
    answerAt: 0
    why: 불이 난 첫 순간에는 모두가 알아듣는 것이 먼저예요. 요청이나 행동을 한꺼번에 담으면 말이 길어지고 중요한 첫 신호가 묻혀요.
    example: Fire on the drape — team, hear me!
    exKo: 드레이프에 불이야 — 모두 들어요!

### 뉘앙스 15·1 context — B와 같음
지금:
    kind: context
    words:
    - w-fire
    - w-drape
    word: fire on the drape
    ko: 드레이프에 난 불
    scenes:
    - who: 불이 난 순간, 스크럽 → 팀
      icon: siren
      en: Fire on the drapes — pour saline now!
      ok: true
    - who: 수술 기록
      icon: board
      en: Fire on the drape smothered with saline; team notified.
      ok: true
    - who: 불이 난 순간, 동료에게
      icon: siren
      en: I'd like to let everyone know there's a fire on the drape, and I'd ask that we respond calmly in sequence.
      ok: false
      fix: Fire on the drape — saline now!
    why: 불이 난 순간에 동료에게 정중하게 풀어서 말하면 대응이 늦어요. 위기에는 무엇이 어디서 났는지와 할 일을 짧게 외쳐요.

### 뉘앙스 15·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-fire
    - w-drape
    - w-pour
    - w-saline
    who: 스크럽 → 팀 · 드레이프에 불이 붙은 순간
    icon: siren
    before:
    - ''
    - Hmm, something's burning on the drape?
    - ''
    options:
    - Wait for the surgeon to look before we do anything.
    - Fire on the drapes — pour saline now!
    - Hmm, something's burning on the drape?
    answer: Fire on the drapes — pour saline now!
    notes:
      Wait for the surgeon to look before we do anything.: 집도의가 볼 때까지 기다리자고 한다. 불은 기다려 주지 않는다.
      Fire on the drapes — pour saline now!: 불이 난 사실과 할 일을 한 문장에 담아 팀이 바로 움직인다.
      Hmm, something's burning on the drape?: 의문형으로 머뭇거려서 팀이 위급함을 느끼지 못한다.
    why: 위기의 첫 말은 확신 있게 짧아야 해요. 머뭇거리는 말은 몇 초를 잃게 해요.
    ko: 드레이프에 불이 붙었어요 — 지금 생리식염수를 부으세요

### order 15 — B와 같음
지금:
  ko 드레이프 발화 4문장 순서 · why 불을 알려 팀이 움직이게 하고, 식염수와 덮기로 끄기 시작해, 타는 것을 떼어 낸 뒤, 불이 꺼지면 피부를 확인해요.
  - Fire on the drapes — call it out so the whole team responds! | 드레이프에 불이 붙었습니다 — 소리 내어 알려 팀 전체가 대응하게 하세요 | 알림
  - Pour saline on it now and start smothering it! | 지금 식염수를 붓고 덮어 끄기 시작하세요 | 진화
  - Keep smothering and pull the burning drape away. | 계속 덮어 끄고 타는 드레이프를 떼어 내세요 | 제거
  - Once it's out, check the patient's skin under it. | 불이 꺼지면 그 아래 환자 피부를 확인하세요 | 확인

## 16. 기도 화재 발생 — seed 바뀜, 전부 실음
- persona: Victor Hale (Anesthesiologist / Male) · mood worried · 위기에 집중력 발휘 · 명령을 빠르게 내린다 · role colleague
- tagline: Did you hear that pop near the airway?!
- brief: 기도 화재를 보면 즉시 알리고, 마취과 의사가 처치하는 동안 생리식염수를 준비해 도우세요.
- goals: ['기도 화재를 즉시 알린다', '생리식염수를 준비하고 마취과 의사의 기도 처치를 돕는다']
- keyPhrases: ['Airway fire — stop the gas and disconnect the circuit!', 'Remove the tube and flood the field with saline.', "Re-establish the airway once it's out."]
- 바뀐 seed 필드: persona.mood, tagline, brief, goals
  - 옛 persona: Anesthesiologist / Male · panic · 위기에 집중력 발휘 · 명령을 빠르게 내린다
  - 옛 tagline: Airway fire — stop ventilation, disconnect the circuit, we need to act right now!
  - 옛 brief: 기도 화재 발생 시 환기 중단과 회로 분리로 즉시 대응하세요.
  - 옛 goals: ['기도 화재에 즉시 대응한다', '환기 중단과 회로 분리를 수행한다']

### 16.0 — B와 다른 필드: en, ko, chunks, goal, tag, why, decoy, distractorsKo, blank
지금:
  en: Airway fire — there are flames in the tube!
  ko: 기도 화재예요 — 튜브 안에 불꽃이 있어요!
  chunks: Airway fire / — there are flames / in the tube / !
  goal: 1 · tag: 화재 알림 · icon: fire
  why: Airway fire로 무슨 일인지 먼저 외치고, there are flames in the tube로 불이 어디에 있는지 덧붙여요. 무엇이 어디서 났는지 들으면 마취과 의사가 바로 처치로 넘어가요.
  distractorsKo: ['기도 화재예요 — 튜브 안에 연기가 있어요!', '튜브가 타면 열이 기도 안쪽까지 닿아요.']
  blank: Airway ← ['Airway', 'Drape', 'Gown', 'Hair']
  decoy: in the circuit
    decoy@0: in the circuit — there are flames in the tube!
    decoy@1: Airway fire in the circuit in the tube!
    decoy@2: Airway fire — there are flames in the circuit!
검토 B가 본 옛 값:
  en: Airway fire — stop the gas and disconnect the circuit!
  ko: 기도 화재입니다 — 가스를 멈추고 회로를 분리하세요!
  chunks: Airway fire / — stop the gas / and disconnect / the circuit / !
  goal: 2 · tag: 기도 화재 · icon: fire
  why: Airway fire로 상황을 먼저 외치고 대시 뒤에 명령형 둘을 and로 이어요. 가스와 회로를 다루는 일은 마취과의 몫이라, 이 문장은 요청의 짜임을 익히는 용도로 봐요.
  distractorsKo: ['회로 화재입니다 — 가스를 멈추고 회로를 분리하세요!', '기도 화재는 기관 튜브 안에서 불이 붙는 거예요.']
  blank: Airway ← ['Airway', 'Smoke', 'Spark', 'Skin']
  decoy: the door sign

### 16.1 — B와 다른 필드: en, ko, chunks, goal, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: Saline's ready for the airway once you remove the tube.
  ko: 튜브를 빼시면 바로 기도에 부을 생리식염수 준비됐어요.
  chunks: Saline's ready / for the airway / once / you remove the tube / .
  goal: 2 · tag: 식염수 준비 · icon: handshake2
  why: Saline's ready로 준비가 끝났다는 사실을 먼저 알리고, once you remove the tube로 튜브를 빼는 일은 마취과 의사의 몫으로 남겨요. 기도 화재에서 생리식염수는 수술 필드가 아니라 기도에 부어요.
  distractorsKo: ['생리식염수는 기도에 남은 불씨를 끄고 열을 식혀요.', '불붙은 튜브를 빼면 기도 안의 불길도 약해져요.']
  blank: remove ← ['label', 'remove', 'trim', 'mark']
  decoy: Saline's warm
    decoy@0: Saline's warm for the airway once you remove the tube.
    decoy@1: Saline's ready Saline's warm once you remove the tube.
    decoy@2: Saline's ready for the airway Saline's warm you remove the tube.
    decoy@3: Saline's ready for the airway once Saline's warm.
검토 B가 본 옛 값:
  en: Remove the tube and flood the field with saline.
  ko: 관을 빼고 생리식염수로 부위를 흘려 씻으세요.
  chunks: Remove the tube / and flood / the field / with saline / .
  goal: 1 · tag: 관 제거·세척 · icon: siren
  why: Remove ... and flood ...를 and로 이어 두 동작을 순서대로 말해요. 관 제거와 식염수 세척은 직접 처치하는 쪽의 일이라 이 문장은 말의 짜임만 익혀요.
  distractorsKo: ['관 안의 불은 공급이 끊기면 약해져요.', '생리식염수는 달궈진 부위를 식혀요.']
  blank: saline ← ['gauze', 'saline', 'gel', 'glue']
  decoy: with a basin

### 16.2 — B와 다른 필드: en, ko, chunks, goal, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: What do you need to re-establish the airway?
  ko: 기도를 다시 확보하는 데 무엇이 필요하세요?
  chunks: What / do you need / to re-establish the airway / ?
  goal: 2 · tag: 필요 묻기 · icon: speech
  why: What do you need…?로 열린 질문을 해서 무엇이 필요한지는 마취과 의사가 말하게 해요. 기도를 어떻게 다시 확보할지는 마취과 의사가 정하고, 간호사는 필요한 것을 묻고 도와요.
  distractorsKo: ['기도를 다시 확보하는 데 누가 필요하세요?', '기도를 다시 확보하면 흡입 손상도 살펴봐요.']
  blank: airway ← ['valve', 'kit', 'airway', 'incision']
  decoy: did you use
    decoy@0: did you use do you need to re-establish the airway?
    decoy@1: What did you use to re-establish the airway?
    decoy@2: What do you need did you use?
검토 B가 본 옛 값:
  en: Re-establish the airway once it's out.
  ko: 불이 꺼지면 기도를 다시 확보하세요.
  chunks: Re-establish / the airway / once it's out / .
  goal: 1 · tag: 기도 재확보 · icon: gear
  why: once it's out으로 불이 꺼진 뒤라는 시점 조건을 달아 순서를 알려요. 기도 재확보는 마취과 의사가 하는 처치예요.
  distractorsKo: ['기도를 다시 확보하면 흡입 손상을 살피세요.', '꺼진 뒤에도 기도가 부을 때가 많아요.']
  blank: airway ← ['circuit', 'field', 'airway', 'valve']
  decoy: with the mailroom

### 16.3 — B와 다른 필드: en, ko, chunks, goal, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: I'll call for help while you stop ventilation and disconnect the circuit!
  ko: 선생님이 환기를 멈추고 회로를 분리하시는 동안 제가 도움을 부를게요!
  chunks: I'll call for help / while / you stop ventilation / and disconnect the circuit / !
  goal: 1 · tag: 도움 요청 · icon: siren
  why: while을 가운데 두어 한 사람은 사람을 부르고 다른 사람은 환기와 회로를 맡는 동시 분업을 말해요. 불이 난 기도의 처치는 마취과 의사가 하고, 간호사는 도움을 부르는 일을 맡아요.
  distractorsKo: ['환기를 멈추고 회로를 분리하면 기도로 가던 가스가 끊겨요.', '회로를 분리하면 호흡 기계 쪽 관과 튜브가 서로 완전히 떨어져요.']
  blank: circuit ← ['pager', 'chart', 'drain', 'circuit']
  decoy: the front desk
    decoy@0: the front desk while you stop ventilation and disconnect the circuit!
    decoy@1: I'll call for help the front desk you stop ventilation and disconnect the circuit!
    decoy@2: I'll call for help while the front desk and disconnect the circuit!
    decoy@3: I'll call for help while you stop ventilation the front desk!
검토 B가 본 옛 값:
  en: Airway fire — stop ventilation, disconnect the circuit, we need to act right now!
  ko: 기도 화재입니다 — 환기를 멈추고 회로를 분리하세요, 지금 바로 행동해야 합니다!
  chunks: Airway fire / — stop ventilation / , disconnect the circuit / , we need to act / right now / !
  goal: 2 · tag: 기도 화재 · icon: fire
  why: Airway fire로 상황을 먼저 알리고, 명령형 둘을 쉼표로 잇고, we need to act right now로 긴급함을 덧붙여요. 환기 중단과 회로 분리는 마취과의 몫이에요.
  distractorsKo: ['기도 화재입니다 — 환기를 멈추고 회로를 분리하세요, 모두 도와야 합니다!', '기도 화재입니다 — 환기를 멈추면 회로로 가는 공기 흐름이 끊깁니다.']
  blank: Airway ← ['Drape', 'Gown', 'Chest', 'Airway']
  decoy: right here

### 16.4 — B와 다른 필드: en, ko, chunks, goal, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: Let's check the tube for any missing pieces once it's out.
  ko: 튜브를 빼면 빠진 조각이 없는지 같이 확인해요.
  chunks: Let's check the tube / for any missing pieces / once / it's out / .
  goal: 2 · tag: 조각 점검 · icon: magnify
  why: once it's out으로 튜브가 빠진 뒤라는 시점을 걸고, for any missing pieces로 찾을 대상을 정해요. 불이 꺼진 뒤 튜브에 조각이 남았는지 보는 것은 기도 화재 뒤 점검에 들어 있어요.
  distractorsKo: ['튜브가 타면 작은 조각이 기도 쪽에 남기도 해요.', '기관 튜브는 대부분 플라스틱 소재로 만들어져요.']
  blank: pieces ← ['pieces', 'sponges', 'labels', 'pages']
  decoy: for the label
    decoy@0: for the label for any missing pieces once it's out.
    decoy@1: Let's check the tube for the label once it's out.
    decoy@2: Let's check the tube for any missing pieces for the label it's out.
    decoy@3: Let's check the tube for any missing pieces once for the label.
검토 B가 본 옛 값:
  en: Let's flood the field with saline right away.
  ko: 생리식염수로 부위를 바로 흘려 씻읍시다.
  chunks: Let's flood / the field / with saline / right away / .
  goal: 1 · tag: 세척 제안 · icon: fire
  why: Let's ... right away가 함께 쓰여 공동 제안이면서도 지체 없이라는 긴급함을 줘요.
  distractorsKo: ['물로 수술 부위를 바로 흘려 씻읍시다.', '생리식염수로 흘려 씻으면 열이 식습니다.']
  blank: field ← ['field', 'hall', 'floor', 'room']
  decoy: with a basin

### 뉘앙스 16·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-airway
    - w-fire
    cue: '순회간호사 → 마취과 의사와 팀: 기도에서 불이 난 것을 봤다. 크고 분명하게 팀 전체가 듣도록 알린다. 처치는 마취과 의사와 집도의가 한다.'
    scale:
    - I think something's burning!
    - There's a fire in the airway!
    - Airway fire — everyone, hear me now!
    answerAt: 2
    why: 기도 화재를 처음 본 사람의 일은 팀이 모두 듣게 알리는 것이에요. 확신이 없는 말이나 사실만 말하는 것보다 '기도 화재'라고 이름 붙여 외쳐야 마취과 의사와 집도의가 바로 처치로 넘어가요.
    example: Airway fire — everyone, hear me now!
    exKo: 기도 화재예요 — 모두 지금 들으세요!

### 뉘앙스 16·1 context — B와 다름
지금:
    kind: context
    words:
    - w-airway
    - w-fire
    word: airway fire
    ko: 기도 화재
    scenes:
    - who: 불이 난 순간, 순회간호사 → 마취과 의사
      icon: siren
      en: Airway fire — I need you right now!
      ok: true
    - who: 사고 뒤 가족에게
      icon: me
      en: There was an airway fire when the ET tube ignited during ventilation.
      ok: false
      fix: There was a fire near your wife's breathing tube during surgery. Her doctors will talk with you about what happened and what comes next.
    - who: 수술 기록
      icon: board
      en: Airway fire occurred; the team responded per the fire plan.
      ok: true
    why: 의료진끼리는 기도 화재를 그대로 말해도 되지만, 가족에게 ET tube와 ventilation을 풀지 않고 쓰면 알아듣지 못해요. 가족에게는 무슨 일이 있었는지만 쉬운 말로 하고, 자세한 경과는 의사가 설명해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-airway
    - w-fire
    word: airway fire
    ko: 기도 화재
    scenes:
    - who: 불이 난 순간, 순회간호사 → 마취과 의사
      icon: siren
      en: Airway fire — I need you right now!
      ok: true
    - who: 사고 뒤 가족에게
      icon: me
      en: There was an airway fire when the ET tube ignited during ventilation.
      ok: false
      fix: There was a fire in your wife's breathing tube during surgery. We want to tell you what happened and what comes next.
    - who: 수술 기록
      icon: board
      en: Airway fire occurred; the team responded per the fire plan.
      ok: true
    why: 의료진끼리는 기도 화재를 그대로 말해도 되지만, 가족에게 ET tube와 ventilation을 풀지 않고 쓰면 알아듣지 못해요. 가족에게는 무슨 일이 있었고 다음에 무엇이 오는지를 쉬운 말로.

### 뉘앙스 16·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-airway
    - w-fire
    who: 순회간호사 → 마취과 의사 · 기도에서 불이 난 순간
    icon: siren
    before:
    - ''
    - Please remove the tube and flood the airway with saline.
    - ''
    options:
    - Airway fire — I need you right now!
    - Please remove the tube and flood the airway with saline.
    - Airway fire — I'll fix the tube myself.
    answer: Airway fire — I need you right now!
    notes:
      Airway fire — I need you right now!: 무슨 일이 났는지 알리고 부르는 말이라 처치하는 사람이 바로 움직인다.
      Please remove the tube and flood the airway with saline.: 기도 처치를 간호사가 지시하는 모양이다. 관을 빼고 기도를 다루는 일은 마취과 의사와 집도의의 몫이다.
      Airway fire — I'll fix the tube myself.: 간호사가 기도 관을 직접 다루겠다는 말이다. 기도 확보의 책임이 흐려진다.
    why: 기도에서 불이 났을 때 간호사는 알리고 부르며 필요한 것을 돕는 쪽이에요. 기도 처치의 순서와 결정은 마취과 의사와 집도의가 맡아요.
    ko: 기도 화재예요 — 지금 바로 도와주세요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-airway
    - w-fire
    who: 순회간호사 → 마취과 의사 · 기도에서 불이 난 순간
    icon: siren
    before:
    - ''
    - Please remove the tube and flood the airway with saline.
    - ''
    options:
    - Airway fire — I need you right now!
    - Please remove the tube and flood the airway with saline.
    - Airway fire — I'll fix the tube myself.
    answer: Airway fire — I need you right now!
    notes:
      Airway fire — I need you right now!: 무슨 일이 났는지 알리고 부르는 말이라 처치하는 사람이 바로 움직인다.
      Please remove the tube and flood the airway with saline.: 기도 처치를 간호사가 지시하는 모양이다. 관을 빼고 기도를 다루는 일은 마취과 의사와 집도의의 몫이다.
      Airway fire — I'll fix the tube myself.: 간호사가 기도 관을 직접 다루겠다는 말이다. 기도 확보의 책임이 흐려진다.
    why: 기도에서 불이 났을 때 간호사는 알리고 부르며 필요한 것을 돕는 쪽이에요. 기도 처치의 순서와 결정은 마취과 의사와 집도의가 맡아요.
    ko: 기도 화재예요 — 지금 바로 오세요

### order 16 — B와 다름
지금:
  ko 기도 화재 4문장 순서 · why 튜브 안의 불을 먼저 알리고, 그 튜브를 빼시면 바로 기도에 부을 식염수가 준비됐다고 말하며, 불이 꺼진 뒤 기도 재확보, 그다음 흡입 손상 평가로 닫아요.
  - Airway fire — there are flames in the tube! | 기도 화재예요 — 튜브 안에 불꽃이 있어요 | 알림
  - Saline's ready for the airway once you remove that tube. | 그 튜브를 빼시면 바로 기도에 부을 생리식염수 준비됐어요 | 준비
  - Once the fire is out, the airway has to be re-established. | 불이 꺼지면 기도를 다시 확보해야 합니다 | 재확보
  - With the airway secured, we assess for inhalation injury. | 기도가 확보되면 흡입 손상을 평가합니다 | 평가
검토 B가 본 옛 order:
  ko 기도 화재 4문장 순서 · why 불을 알리고 가스를 멈추는 일이 먼저고, 가스가 멈춘 뒤 회로 분리와 식염수 세척이 이어지며, 불이 꺼진 뒤 기도 재확보, 그다음 흡입 손상 평가로 닫아요.
  - Airway fire! Anesthesia, stop the gas and disconnect the circuit! | 기도 화재예요! 마취과 선생님, 가스를 멈추고 회로를 분리해 주세요 | 알림
  - Meanwhile, pour saline into the airway as the tube comes out. | 그동안 관이 빠지는 대로 기도에 생리식염수를 부으세요 | 세척
  - Once the fire is out, the airway has to be re-established. | 불이 꺼지면 기도를 다시 확보해야 합니다 | 재확보
  - With the airway secured, we assess for inhalation injury. | 기도가 확보되면 흡입 손상을 평가합니다 | 평가

## 17. 환자 화상 화재 진화 — seed 바뀜, 전부 실음
- persona: Andrea Lopez (Scrub Tech / Female) · mood panic · 당황하면 지시를 구함 · 놀라 외친다 · role colleague
- tagline: Wait — her gown's smoking!
- brief: 환자에게 붙은 불을 진화하고 화원에서 분리하세요.
- goals: ['환자에게 붙은 불을 즉시 진화한다', '화원에서 환자를 분리한다']
- keyPhrases: ['Smother the flames on the patient immediately.', 'Pull the burning material away from the skin.', "Cool the area with saline once the fire's out."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Circulating RN / Female · panic · 급박한 상황에 단호 · 큰 소리로 지시한다
  - 옛 tagline: The patient's gown is burning — smother it, get the flames off the skin now!

### 17.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Smother the flames on the patient immediately.
  ko: 환자에게 붙은 불꽃을 즉시 덮어 끄세요.
  chunks: Smother the flames / on the patient / immediately / .
  goal: 1 · tag: 불꽃 진화 · icon: fire
  why: Smother ... immediately는 동사를 문장 맨 앞에 두는 명령형이고, immediately가 한 박자도 늦추지 말라는 뜻이에요.
  distractorsKo: ['덮으면 불꽃에 공기가 닿지 않아요.', '환자에게 붙은 불꽃은 빨리 번져요.']
  blank: patient ← ['floor', 'patient', 'cart', 'shelf']
  decoy: on the visiting hours
    decoy@0: on the visiting hours on the patient immediately.
    decoy@1: Smother the flames on the visiting hours immediately.
    decoy@2: Smother the flames on the patient on the visiting hours.

### 17.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Pull the burning material away from the skin.
  ko: 타는 물질을 피부에서 떼어 내세요.
  chunks: Pull / the burning material / away / from the skin / .
  goal: 2 · tag: 물질 제거 · icon: fire
  why: Pull ... away from으로 떼어 내는 방향을 말하고, burning material이 가운·드레이프처럼 타는 것 전부를 가리켜요.
  distractorsKo: ['타는 물질에는 가운도 들어가요.', '타는 물질은 피부에 화상을 입혀요.']
  blank: skin ← ['bed', 'cart', 'skin', 'wall']
  decoy: from the elevators
    decoy@0: from the elevators the burning material away from the skin.
    decoy@1: Pull from the elevators away from the skin.
    decoy@2: Pull the burning material from the elevators from the skin.
    decoy@3: Pull the burning material away from the elevators.

### 17.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Cool the area with saline once the fire's out.
  ko: 불이 꺼지면 생리식염수로 부위를 식히세요.
  chunks: Cool the area / with saline / once / the fire's out / .
  goal: 1 · tag: 식히기 · icon: shield
  why: once the fire's out으로 불이 꺼진 뒤라는 순서를 못 박고, Cool the area가 화상 부위를 식히는 처치예요.
  distractorsKo: ['부위를 식힌 뒤에 화상 정도를 살피세요.', '빨리 식힐수록 화상이 덜 깊게 남아요.']
  blank: Cool ← ['Dry', 'Mark', 'Weigh', 'Cool']
  decoy: with a label
    decoy@0: with a label with saline once the fire's out.
    decoy@1: Cool the area with a label once the fire's out.
    decoy@2: Cool the area with saline with a label the fire's out.
    decoy@3: Cool the area with saline once with a label.
검토 B가 본 옛 값:
  en: Cool the area with saline once the fire's out.
  ko: 불이 꺼지면 생리식염수로 부위를 식히세요.
  chunks: Cool the area / with saline / once the fire's / out / .
  goal: 1 · tag: 식히기 · icon: shield
  why: once the fire's out으로 불이 꺼진 뒤라는 순서를 못 박고, Cool the area가 화상 부위를 식히는 처치예요.
  distractorsKo: ['부위를 식힌 뒤에 화상 정도를 살피세요.', '빨리 식힐수록 화상이 덜 깊게 남아요.']
  blank: Cool ← ['Dry', 'Mark', 'Weigh', 'Cool']
  decoy: with a label

### 17.3 — B와 다른 필드: ko, distractorsKo
지금:
  en: The patient's gown is burning — smother it, get the flames off the skin now!
  ko: 환자 가운에 불이 붙었어요 — 덮어 끄고, 피부에 붙은 불을 지금 떼어 내세요!
  chunks: The patient's gown / is burning / — smother it / , get the flames / off the skin now / !
  goal: 2 · tag: 가운 화재 · icon: fire
  why: The patient's gown is burning으로 먼저 상황을 알리고, 대시 뒤에 두 동작을 쉼표로 이어요. smother it은 불을 끄는 일, get the flames off는 피부에서 떼는 일이에요.
  distractorsKo: ['환자 얼굴에 불이 붙었어요 — 덮어 끄고, 피부에 붙은 불을 지금 떼어 내세요!', '환자 가운에 불이 붙었어요 — 가운은 얇고 열에 약해서 빨리 타요.']
  blank: burning ← ['burning', 'wet', 'torn', 'stained']
  decoy: off the badge reader now
    decoy@0: off the badge reader now is burning — smother it, get the flames off the skin now!
    decoy@1: The patient's gown off the badge reader now — smother it, get the flames off the skin now!
    decoy@2: The patient's gown is burning off the badge reader now, get the flames off the skin now!
    decoy@3: The patient's gown is burning — smother it off the badge reader now off the skin now!
    decoy@4: The patient's gown is burning — smother it, get the flames off the badge reader now!
검토 B가 본 옛 값:
  en: The patient's gown is burning — smother it, get the flames off the skin now!
  ko: 환자 가운에 불이 붙었어요 — 덮어 끄고, 피부에서 불꽃을 지금 떼어 내세요!
  chunks: The patient's gown / is burning / — smother it / , get the flames / off the skin now / !
  goal: 2 · tag: 가운 화재 · icon: fire
  why: The patient's gown is burning으로 먼저 상황을 알리고, 대시 뒤에 두 동작을 쉼표로 이어요. smother it은 불을 끄는 일, get the flames off는 피부에서 떼는 일이에요.
  distractorsKo: ['환자 얼굴에 불이 붙었어요 — 덮어 끄고, 피부에서 불꽃을 지금 떼어 내세요!', '환자 가운에 불이 붙었어요 — 가운은 얇고 열에 약해서 빨리 타요.']
  blank: burning ← ['burning', 'wet', 'torn', 'stained']
  decoy: off the badge reader now

### 17.4 — B와 다른 필드: 없음
지금:
  en: Let's cool her skin with saline right away.
  ko: 생리식염수로 환자 피부를 바로 식힙시다.
  chunks: Let's cool / her skin / with saline right away / .
  goal: 1 · tag: 식히기 제안 · icon: shield
  why: Let's ... right away로 함께하자는 제안이면서 긴급함을 담고, her skin으로 식힐 부위를 환자 피부로 좁혀요.
  distractorsKo: ['물로 환자 피부를 지금 바로 식힙시다.', '생리식염수로 식히면 피부 열이 빠집니다.']
  blank: skin ← ['gown', 'skin', 'bed', 'sheet']
  decoy: with a label
    decoy@0: with a label her skin with saline right away.
    decoy@1: Let's cool with a label with saline right away.
    decoy@2: Let's cool her skin with a label.

### 뉘앙스 17·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-gown
    - w-burn
    - w-smother
    cue: '순회간호사 → 스크럽: 환자 가운에 불이 붙은 것을 봤다. 알리면서 바로 꺼 달라고 말한다.'
    scale:
    - The gown looks like it's burning!
    - The gown's burning — smother it now!
    - The gown's burning — everybody out now!
    answerAt: 1
    why: 환자 몸에 붙은 불은 즉시 덮어 꺼야 해요. 상황만 말하면 누가 무엇을 할지 모르고, 끄기도 전에 모두 나가라고 하면 환자 곁의 불을 그대로 두게 돼요.
    example: The gown's burning — smother it now!
    exKo: 가운에 불이 붙었어요 — 지금 덮어 끄세요!
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-gown
    - w-burn
    - w-smother
    cue: '순회간호사 → 스크럽: 환자 가운에 불이 붙은 것을 봤다. 알리면서 바로 꺼 달라고 말한다.'
    scale:
    - The gown looks like it's burning!
    - The gown's burning — smother it now!
    - The gown's burning — smother it, call everyone!
    answerAt: 1
    why: 환자 몸에 붙은 불은 즉시 덮어 꺼야 해요. 상황만 말하는 것보다 무엇을 하라는지 함께 말해야 바로 움직이고, 한꺼번에 많은 것을 덧붙이면 첫 행동이 늦어져요.
    example: The gown's burning — smother it now!
    exKo: 가운에 불이 붙었어요 — 지금 덮어 끄세요!

### 뉘앙스 17·1 context — B와 다름
지금:
    kind: context
    words:
    - w-smother
    word: smother
    ko: 덮어 끄다
    scenes:
    - who: 사고 뒤 가족에게
      icon: me
      en: A fire ignited her gown, we smothered it, and then we cooled the dermal injury.
      ok: false
      fix: Her gown caught fire during surgery. It was put out, and her surgeon will talk with you about it.
    - who: 순회간호사 → 스크럽
      icon: siren
      en: Smother it — get the flames off the skin now!
      ok: true
    - who: 수술 기록
      icon: board
      en: Gown fire smothered; area cooled with saline.
      ok: true
    why: 덮어 끄다, 피부 손상 같은 정확한 표현은 팀끼리 기록과 대화에 알맞아요. 가족에게는 전문 표현보다 무슨 일이 있었는지만 쉬운 말로 하고, 자세한 경과는 의사가 설명해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-smother
    word: smother
    ko: 덮어 끄다
    scenes:
    - who: 사고 뒤 가족에게
      icon: me
      en: A fire ignited her gown, we smothered it, and then we cooled the dermal injury.
      ok: false
      fix: Her gown caught fire during surgery. We put it out and are checking her skin carefully.
    - who: 순회간호사 → 스크럽
      icon: siren
      en: Smother it — get the flames off the skin now!
      ok: true
    - who: 수술 기록
      icon: board
      en: Gown fire smothered; area cooled with saline.
      ok: true
    why: 덮어 끄다, 피부 손상 같은 정확한 표현은 팀끼리 기록과 대화에 알맞아요. 가족에게는 전문 표현보다 무슨 일이 있었고 지금 어떻게 살피는지를 쉽게.

### 뉘앙스 17·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-gown
    - w-burn
    - w-smother
    who: 순회간호사 → 스크럽 · 환자 가운에 불이 붙은 순간
    icon: siren
    before:
    - ''
    - Oh no, her gown is on fire, what do we do?!
    - ''
    options:
    - Let's cool her skin first, then deal with the flames.
    - Oh no, her gown is on fire, what do we do?!
    - The gown's burning — smother it now!
    answer: The gown's burning — smother it now!
    notes:
      Let's cool her skin first, then deal with the flames.: 불을 끄기 전에 식히자고 한다. 순서가 거꾸로다.
      Oh no, her gown is on fire, what do we do?!: 당황을 드러내고 질문을 던진다. 대응이 늦어진다.
      The gown's burning — smother it now!: 상황과 할 일을 함께 말해서 스크럽이 바로 움직인다.
    why: 위기에서는 놀람을 말로 풀지 말고 할 일을 먼저 말해요. 환자 몸에 붙은 불은 끄는 것이 먼저고 식히는 것은 그다음이에요.
    ko: 가운에 불이 붙었어요 — 지금 덮어 끄세요

### order 17 — B와 같음
지금:
  ko 환자 가운 화재 4문장 순서 · why 불꽃을 먼저 덮어 끄고, 남은 타는 물질을 피부에서 떼어 낸 뒤, 불이 꺼지면 식히고, 식힌 다음 화상을 확인해요.
  - Smother the flames on the patient immediately. | 환자에게 붙은 불꽃을 즉시 덮어 끄세요 | 진화
  - Pull the rest of the burning material away from the skin. | 남은 타는 물질을 피부에서 떼어 내세요 | 제거
  - Once the fire's out, cool the area with saline. | 불이 꺼지면 생리식염수로 부위를 식히세요 | 식히기
  - After cooling, we check her skin for burns. | 식힌 뒤 피부에 화상이 있는지 확인합니다 | 확인

## 18. 산소 공급 즉시 차단 — seed 바뀜, 전부 실음
- persona: Ryan Mitchell (Anesthesiologist / Male) · mood panic · 위기에 신속 판단 · 짧고 단호하게 외친다 · role colleague
- tagline: Flames under the drapes near the patient's face!
- brief: 화재 때 환자에게 가는 산소가 차단됐는지 즉시 확인하고, 타는 드레이프를 치워 확산을 막으세요.
- goals: ['산소 차단 여부를 즉시 확인받는다', '타는 드레이프를 치워 확산을 막는다']
- keyPhrases: ['Shut off the oxygen at the source immediately.', 'Cutting the oxidizer starves the fire.', 'Confirm the gas is off out loud.']
- 바뀐 seed 필드: tagline, brief, goals
  - 옛 persona: Anesthesiologist / Male · panic · 위기에 신속 판단 · 짧고 단호하게 외친다
  - 옛 tagline: Cut the oxygen — shut off the source now before this spreads!
  - 옛 brief: 화재 시 산소 공급을 즉시 차단해 확산을 막으세요.
  - 옛 goals: ['산소 공급을 즉시 차단한다', '화재 확산을 막는다']

### 18.0 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Is the oxygen to the patient shut off?
  ko: 환자에게 가는 산소가 차단됐나요?
  chunks: Is the oxygen / to the patient / shut off / ?
  goal: 1 · tag: 산소 차단 확인 · icon: siren
  why: Is … shut off?로 상태를 묻는 질문이라, 산소를 끊는 일은 마취과 의사가 하고 간호사는 확인받는 쪽이 돼요. to the patient로 먼저 끊을 것이 방의 가스 공급이 아니라 환자에게 가는 흐름임을 짚어요.
  distractorsKo: ['환자에게 가는 산소를 차단해 주실래요?', '산소는 끊어도 잠시 남아 있어요.']
  blank: oxygen ← ['monitor', 'pager', 'oxygen', 'phone']
  decoy: to the back table
    decoy@0: to the back table to the patient shut off?
    decoy@1: Is the oxygen to the back table shut off?
    decoy@2: Is the oxygen to the patient to the back table?
검토 B가 본 옛 값:
  en: Shut off the oxygen at the source immediately.
  ko: 즉시 근원에서 산소를 차단하세요.
  chunks: Shut off the oxygen / at the source / immediately / .
  goal: 1 · tag: 산소 차단 · icon: siren
  why: Shut off ... at the source로 어디서 끊는지를 말하고 immediately로 지체 없이를 더해요. 산소를 조절하고 차단하는 일은 마취과의 몫이에요.
  distractorsKo: ['즉시 근원에서 모든 가스를 차단하세요.', '산소는 마취기 유량계에서 꺼요.']
  blank: source ← ['sink', 'door', 'source', 'window']
  decoy: at the sink

### 18.1 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Cutting the oxidizer starves the fire.
  ko: 산화제를 끊으면 불에 가는 산소가 끊겨 불길이 약해집니다.
  chunks: Cutting the oxidizer / starves / the fire / .
  goal: 2 · tag: 원리 설명 · icon: fire
  why: Cutting을 주어로 하는 동명사 문장이라 산소 공급을 끊는 일을 원인으로, starves the fire를 결과로 한 줄에 담아요. 끊으면 불이 더 커지지 못하지만 공기 중 산소는 남아서, 불을 끄는 처치는 따로 이어 가요.
  distractorsKo: ['산화제는 불이 붙는 데 필요한 세 요소 가운데 하나입니다.', '산화제에는 산소 말고 아산화질소 같은 가스도 있습니다.']
  blank: oxidizer ← ['tray', 'gown', 'monitor', 'oxidizer']
  decoy: starves the field
    decoy@0: starves the field starves the fire.
    decoy@1: Cutting the oxidizer starves the field the fire.
    decoy@2: Cutting the oxidizer starves starves the field.
검토 B가 본 옛 값:
  en: Cutting the oxidizer starves the fire.
  ko: 산화제를 끊으면 화재가 굶주려 꺼집니다.
  chunks: Cutting the oxidizer / starves / the fire / .
  goal: 2 · tag: 원리 설명 · icon: fire
  why: Cutting을 주어로 하는 동명사 문장이라 산소 공급을 끊는 일을 원인으로, starves the fire를 결과로 한 줄에 담아요. 끊으면 불이 더 커지지 못하지만 공기 중 산소는 남아서, 불을 끄는 처치는 따로 이어 가요.
  distractorsKo: ['산소는 불이 타는 데 필요한 공기 성분입니다.', '산화제에는 아산화질소도 있습니다.']
  blank: oxidizer ← ['tray', 'gown', 'monitor', 'oxidizer']
  decoy: starves the field

### 18.2 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Confirm the gas is off out loud.
  ko: 가스가 꺼졌다고 소리 내어 확인하세요.
  chunks: Confirm the gas / is off / out loud / .
  goal: 1 · tag: 소리 내 확인 · icon: speaker
  why: out loud를 붙여 속으로만이 아니라 소리 내어 확인을 알려서, 듣는 모두가 가스가 꺼졌음을 알게 해요.
  distractorsKo: ['가스는 유량계를 거쳐 호흡 회로로 흘러가요.', '꺼진 뒤에도 회로에 가스가 조금 남을 때가 있어요.']
  blank: gas ← ['gas', 'light', 'fan', 'heater']
  decoy: out of order
    decoy@0: out of order is off out loud.
    decoy@1: Confirm the gas out of order out loud.
    decoy@2: Confirm the gas is off out of order.
검토 B가 본 옛 값:
  en: Confirm the gas is off out loud.
  ko: 가스가 꺼졌다고 소리 내어 확인하세요.
  chunks: Confirm the gas / is off / out loud / .
  goal: 1 · tag: 소리 내 확인 · icon: speaker
  why: out loud를 붙여 속으로만이 아니라 소리 내어 확인을 알려서, 듣는 모두가 가스가 꺼졌음을 알게 해요.
  distractorsKo: ['가스 밸브는 수술실 밖 복도에도 있어요.', '꺼진 뒤에도 회로에 가스가 조금 남을 때가 있어요.']
  blank: gas ← ['gas', 'light', 'fan', 'heater']
  decoy: out of order

### 18.3 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: While you shut off the gas, I'll pull the burning drapes away!
  ko: 선생님이 가스를 차단하시는 동안 제가 타는 드레이프를 치울게요!
  chunks: While / you shut off the gas / , I'll pull / the burning drapes away / !
  goal: 2 · tag: 동시 대응 · icon: siren
  why: While로 두 동작이 한꺼번에 일어난다고 묶어, 가스를 끊는 일과 타는 것을 치우는 일이 서로 기다리지 않는다는 것을 보여 줘요. 가스는 마취과 의사가 끊고, 간호사는 타는 것을 치워요.
  distractorsKo: ['가스를 차단하면 환자 쪽으로 가던 가스 흐름이 끊겨요.', '불길은 산소가 짙게 모여 있는 쪽으로 훨씬 더 빨리 번져요.']
  blank: burning ← ['dry', 'burning', 'folded', 'sterile']
  decoy: the supply boxes away
    decoy@0: the supply boxes away you shut off the gas, I'll pull the burning drapes away!
    decoy@1: While the supply boxes away, I'll pull the burning drapes away!
    decoy@2: While you shut off the gas the supply boxes away the burning drapes away!
    decoy@3: While you shut off the gas, I'll pull the supply boxes away!
검토 B가 본 옛 값:
  en: Cut the oxygen — shut off the source now before this spreads!
  ko: 산소를 끊으세요 — 번지기 전에 지금 근원을 차단하세요!
  chunks: Cut the oxygen / — shut off / the source / now before this spreads / !
  goal: 2 · tag: 산소 차단 · icon: siren
  why: Cut the oxygen과 shut off the source를 대시로 이어 같은 요구를 두 번 말하고, before this spreads로 서둘러야 하는 이유를 붙여요. 산소를 끊는 일은 마취과의 몫이에요.
  distractorsKo: ['산소를 끊으세요 — 번지기 전에 지금 도움을 부르세요!', '불길은 산소가 많은 쪽으로 훨씬 더 빨리 번져요.']
  blank: Cut ← ['Pass', 'Cut', 'Count', 'Name']
  decoy: the coffee cup

### 18.4 — B와 다른 필드: 없음
지금:
  en: Let's make sure the gas is off before we go further.
  ko: 더 나아가기 전에 가스가 꺼졌는지 확인합시다.
  chunks: Let's make sure / the gas / is off / before we go further / .
  goal: 1 · tag: 차단 확인 · icon: check
  why: make sure ... is off로 끝났다고 믿지 않고 확인한 결과를 요구하고, before we go further로 다음 단계로 넘어가기 전의 관문을 세워요.
  distractorsKo: ['가스가 새면 불길이 다시 커질 수 있습니다.', '가스가 꺼졌는지는 유량계 눈금으로 봅니다.']
  blank: further ← ['outside', 'upstairs', 'further', 'home']
  decoy: for now
    decoy@0: for now the gas is off before we go further.
    decoy@1: Let's make sure for now is off before we go further.
    decoy@2: Let's make sure the gas for now before we go further.
    decoy@3: Let's make sure the gas is off for now.

### 뉘앙스 18·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-gas
    - w-off
    - w-loud
    cue: '순회간호사 → 마취과 의사: 드레이프 아래에서 불길이 보인다. 가스가 꺼졌는지 확인을 구하고, 팀이 듣게 답해 달라고 한다.'
    scale:
    - Is the gas off? Please say it out loud.
    - Turn the gas off and say so — now!
    - Turn it off now, or I'm calling it in!
    answerAt: 0
    why: 가스를 끊는 일은 마취과 의사가 해요. 간호사는 꺼졌는지 묻고, 팀이 모두 듣게 소리 내어 답해 달라고 해요. 명령하거나 보고하겠다고 압박하면 역할을 넘고 팀이 흔들려요.
    example: Is the gas off? Please say it out loud.
    exKo: 가스 꺼졌나요? 소리 내어 말해 주세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-gas
    - w-off
    - w-confirm
    cue: '순회간호사 → 마취과 의사: 불이 난 것 같지만 아직 확실하지 않다. 먼저 짧게 가스가 아직 나오는지 확인을 구한다.'
    scale:
    - Is the gas still on at the machine?
    - Say out loud — is the gas off now?
    - 'Tell me right now: is the gas off?!'
    answerAt: 0
    why: 가스를 끊는 것은 마취과 의사가 하는 일이고, 간호사는 상태를 묻고 확인받아요. 확실하지 않을 때는 먼저 짧게 물어 상황을 정확히 파악하는 것이 시작이에요.
    example: Is the gas still on at the machine?
    exKo: 마취기에서 가스가 아직 나오고 있나요?

### 뉘앙스 18·1 context — B와 다름
지금:
    kind: context
    words:
    - w-shut
    - w-off
    word: shut off
    ko: 차단하다
    scenes:
    - who: 불이 난 순간, 순회간호사 → 마취과 의사
      icon: siren
      en: Is the oxygen to the patient shut off?
      ok: true
    - who: 불이 난 순간, 동료에게
      icon: siren
      en: I'd like to confirm whether the oxygen supply to the patient has been shut off, since that is how we stop the fire from being fed.
      ok: false
      fix: Is the oxygen shut off?
    - who: 수술 기록
      icon: board
      en: Oxygen to the patient shut off; gas confirmed off.
      ok: true
    why: 산소를 차단했는지 확인하는 일은 위기에서 짧게 물어야 해요. 이유까지 풀어 설명하면 답이 늦어져요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-shut
    - w-off
    word: shut off
    ko: 차단하다
    scenes:
    - who: 불이 난 순간, 순회간호사 → 마취과 의사
      icon: siren
      en: Is the oxygen shut off at the source?
      ok: true
    - who: 불이 난 순간, 동료에게
      icon: siren
      en: I'd like to confirm whether the oxygen supply has been shut off at its source, since that is how we stop the fire from being fed.
      ok: false
      fix: Is the oxygen shut off?
    - who: 수술 기록
      icon: board
      en: Oxygen shut off at the source; gas confirmed off.
      ok: true
    why: 산소를 차단했는지 확인하는 일은 위기에서 짧게 물어야 해요. 이유까지 풀어 설명하면 답이 늦어져요.

### 뉘앙스 18·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-gas
    - w-off
    - w-confirm
    - w-loud
    who: 순회간호사 → 마취과 의사 · 불이 난 뒤
    icon: siren
    before:
    - ''
    - Shut off the oxygen at the source immediately.
    - ''
    options:
    - Is the gas off? Say it out loud.
    - Shut off the oxygen at the source immediately.
    - The gas is probably off by now.
    answer: Is the gas off? Say it out loud.
    notes:
      Is the gas off? Say it out loud.: 확인을 구하고 소리로 답하게 해서 팀이 모두 같은 상태를 안다.
      Shut off the oxygen at the source immediately.: 마취과 의사에게 명령하는 모양이다. 간호사는 상태를 묻고 확인받는 쪽이 맞다.
      The gas is probably off by now.: 확인하지 않고 꺼졌다고 짐작한다. 불이 났을 때 짐작은 위험하다.
    why: 소리 내어 확인받으면 모든 팀원이 가스 상태를 같이 알게 돼요. 짐작이나 명령 대신 확인으로.
    ko: 가스가 꺼졌나요? 소리 내어 말해 주세요

### order 18 — B와 다름
지금:
  ko 산소 차단 4문장 순서 · why 환자에게 가는 산소가 차단됐는지 먼저 묻고, 닫혔으면 가스가 꺼졌다고 소리 내어 확인받고, 그 말을 들은 뒤에야 화재가 산화제를 잃었다고 보고, 그 상태가 유지되는지 보며 다음 단계로 가요.
  - Is the oxygen to the patient shut off? | 환자에게 가는 산소가 차단됐나요? | 차단
  - Once it's shut, confirm the gas is off out loud. | 닫았으면 가스가 꺼졌다고 소리 내어 확인하세요 | 확인
  - Once we hear that, we know the fire has lost its extra oxygen. | 그 말을 들으면 불이 여분의 산소를 잃었다는 걸 알 수 있어요 | 원리
  - Let's make sure it stays off before we go further. | 더 나아가기 전에 계속 꺼져 있는지 확인합시다 | 유지
검토 B가 본 옛 order:
  ko 산소 차단 4문장 순서 · why 산소를 끊는 일이 먼저고, 끊었으면 소리 내어 확인하고, 확인된 뒤에야 화재가 산화제를 잃었다고 보고, 그 상태가 유지되는지 보며 다음 단계로 가요.
  - Anesthesia, cut the oxygen — shut off the source now! | 마취과 선생님, 산소를 끊어 주세요 — 지금 근원을 차단해 주세요 | 차단
  - Once it's shut, confirm the gas is off out loud. | 닫았으면 가스가 꺼졌다고 소리 내어 확인하세요 | 확인
  - Once we hear that, we know the fire has lost its extra oxygen. | 그 말을 들으면 불이 여분의 산소를 잃었다는 걸 알 수 있어요 | 원리
  - Let's make sure it stays off before we go further. | 더 나아가기 전에 계속 꺼져 있는지 확인합시다 | 유지

## 19. 화재 확산 대피 판단 — seed 바뀜, 전부 실음
- persona: Denise Park (Scrub Tech / Female) · mood panic · 당황했지만 지시를 따름 · 다급하게 묻는다 · role colleague
- tagline: It's spreading past the field — what do we do?!
- brief: 화재 확산 상황에서 대피와 소화를 판단하세요.
- goals: ['확산 상황에서 대피 여부를 판단한다', '소화와 대피를 결정하고 지휘한다']
- keyPhrases: ["If we can't control it, we evacuate the patient.", 'Pull the alarm and call for help now.', "Let's decide: contain it or clear the room."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: Charge Nurse / Female · panic · 위기 지휘에 강함 · 결단력 있게 지시한다
  - 옛 tagline: This is spreading past the field — do we evacuate the room or can we knock it down?

### 19.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: If we can't control it, we evacuate the patient.
  ko: 통제할 수 없다면 환자를 대피시킵니다.
  chunks: If we can't / control it / , we evacuate / the patient / .
  goal: 1 · tag: 대피 기준 · icon: run
  why: If ..., we ...는 조건과 결과를 한 문장에 묶은 규칙 꼴이고, we로 개인이 아닌 팀이 함께 한다는 점을 보여 줘요.
  distractorsKo: ['대피 경로는 문 밖 복도로 이어집니다.', '대피 방법은 병원 화재 대응 계획을 따릅니다.']
  blank: control ← ['report', 'predict', 'describe', 'control']
  decoy: the umbrella stand
    decoy@0: the umbrella stand control it, we evacuate the patient.
    decoy@1: If we can't the umbrella stand, we evacuate the patient.
    decoy@2: If we can't control it the umbrella stand the patient.
    decoy@3: If we can't control it, we evacuate the umbrella stand.

### 19.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Pull the alarm and call for help now.
  ko: 경보를 울리고 지금 도움을 요청하세요.
  chunks: Pull the alarm / and call for help / now / .
  goal: 2 · tag: 경보·도움 · icon: siren
  why: Pull the alarm과 call for help를 and로 이어 두 일을 한 번에 시키고, now가 둘 다 지금 하라는 뜻이에요.
  distractorsKo: ['화재 경보는 대개 출입문 옆 벽에 붙어요.', '경보를 울리면 병원 전체에 화재가 알려져요.']
  blank: alarm ← ['alarm', 'drawer', 'curtain', 'plug']
  decoy: in the hall
    decoy@0: in the hall and call for help now.
    decoy@1: Pull the alarm in the hall now.
    decoy@2: Pull the alarm and call for help in the hall.

### 19.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's decide: contain it or clear the room.
  ko: 결정합시다: 진압할지 방을 비울지.
  chunks: Let's decide: / contain it / or clear the room / .
  goal: 2 · tag: 진압·대피 · icon: run
  why: Let's decide: 뒤에 contain it or clear the room을 or로 나란히 놓아 선택지가 둘뿐임을 보여 줘요.
  distractorsKo: ['진압할지는 번지는 정도로 봅니다.', '방을 비울 때는 문을 닫고 나옵니다.']
  blank: room ← ['hall', 'room', 'wing', 'lobby']
  decoy: or paint the hallway
    decoy@0: or paint the hallway contain it or clear the room.
    decoy@1: Let's decide: or paint the hallway or clear the room.
    decoy@2: Let's decide: contain it or paint the hallway.

### 19.3 — B와 다른 필드: 없음
지금:
  en: This is spreading past the field — do we evacuate the room or can we knock it down?
  ko: 이건 수술 부위를 넘어 번지고 있어요 — 방을 비울까요, 아니면 진압할 수 있을까요?
  chunks: This is spreading / past the field / — do we evacuate the room / or can we knock it down / ?
  goal: 1 · tag: 대피 질문 · icon: run
  why: do we evacuate ... or can we knock it down?의 or로 두 선택지를 나란히 놓고, 번질 때는 진압 가능 여부와 대피를 함께 따져야 한다는 판단 구조를 보여 줘요.
  distractorsKo: ['불이 수술 부위를 넘어 번지면 이 방 안의 모두가 위험해질 수 있어요.', '불이 번지면 연기가 수술실 전체로 금방 퍼져 숨쉬기 어려워질 수 있어요.']
  blank: field ← ['table', 'bed', 'field', 'wall']
  decoy: and can we knock
    decoy@0: and can we knock past the field — do we evacuate the room or can we knock it down?
    decoy@1: This is spreading and can we knock — do we evacuate the room or can we knock it down?
    decoy@2: This is spreading past the field and can we knock or can we knock it down?
    decoy@3: This is spreading past the field — do we evacuate the room and can we knock?

### 19.4 — B와 다른 필드: chunks
지금:
  en: I'll call for help while you pull the alarm.
  ko: 경보를 울리는 동안 도움을 요청할게요.
  chunks: I'll / call for help / while / you pull the alarm / .
  goal: 2 · tag: 역할 나누기 · icon: handshake2
  why: while로 두 사람이 동시에 각자 일을 한다는 분업을 말하고, I'll과 you로 누가 무엇을 맡는지 나눠요.
  distractorsKo: ['도움 요청 번호는 벽 전화기 옆에 있어요.', '병원 비상 번호는 전화기에 붙어 있어요.']
  blank: alarm ← ['drawer', 'curtain', 'plug', 'alarm']
  decoy: while you mop
    decoy@0: while you mop call for help while you pull the alarm.
    decoy@1: I'll while you mop while you pull the alarm.
    decoy@2: I'll call for help while you mop you pull the alarm.
    decoy@3: I'll call for help while while you mop.
검토 B가 본 옛 값:
  en: I'll call for help while you pull the alarm.
  ko: 경보를 울리는 동안 도움을 요청할게요.
  chunks: I'll call / for help / while you pull / the alarm / .
  goal: 2 · tag: 역할 나누기 · icon: handshake2
  why: while로 두 사람이 동시에 각자 일을 한다는 분업을 말하고, I'll과 you로 누가 무엇을 맡는지 나눠요.
  distractorsKo: ['도움 요청 번호는 벽 전화기 옆에 있어요.', '병원 비상 번호는 전화기에 붙어 있어요.']
  blank: alarm ← ['drawer', 'curtain', 'plug', 'alarm']
  decoy: while you mop

### 뉘앙스 19·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-pull
    - w-alarm
    - w-help
    - w-call
    cue: '책임 간호사 → 팀: 불이 수술 부위를 넘어 번지고 있다. 곧바로 경보를 울리고 도움을 부르라고 지시한다.'
    scale:
    - Someone should probably tell the desk.
    - Let's get some help in here soon.
    - Pull the alarm and call for help now.
    answerAt: 2
    why: 불이 번질 때는 경보와 도움 요청을 지금 하라고 분명히 말해야 해요. 누군가 하겠지 하는 말이나 곧 하자는 말은 아무도 하지 않는 일이 될 수 있어요.
    example: Pull the alarm and call for help now.
    exKo: 경보를 울리고 지금 도움을 요청하세요.

### 뉘앙스 19·1 context — B와 같음
지금:
    kind: context
    words:
    - w-evacuate
    word: evacuate
    ko: 대피시키다
    scenes:
    - who: 책임 간호사 → 수술팀
      icon: siren
      en: If we can't control it, we evacuate the patient.
      ok: true
    - who: 수술 기록
      icon: board
      en: Fire not controlled; the team evacuated the patient per the fire plan.
      ok: true
    - who: 국소마취 중인 환자에게
      icon: me
      en: We must evacuate the operating room per fire protocol; please remain calm.
      ok: false
      fix: We're going to move you out now, and we'll stay with you.
    why: evacuate와 fire protocol은 팀이 쓰는 정확한 말이에요. 깨어 있는 환자에게는 어디로 어떻게 가는지와 곁에 있겠다는 말이 먼저예요.

### 뉘앙스 19·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-decide
    - w-contain
    - w-clear
    who: 책임 간호사 → 팀 · 불이 번질 때
    icon: siren
    before:
    - ''
    - It's probably fine, let's just wait and see.
    - ''
    options:
    - I'll evacuate the patient by myself right now.
    - It's probably fine, let's just wait and see.
    - 'Let''s decide: contain it or clear the room.'
    answer: 'Let''s decide: contain it or clear the room.'
    notes:
      I'll evacuate the patient by myself right now.: 혼자 대피시키겠다는 말이다. 팀과 정하지 않아 혼란이 생긴다.
      It's probably fine, let's just wait and see.: 번지는 불 앞에서 기다리자고 한다. 대응을 늦춘다.
      'Let''s decide: contain it or clear the room.': 두 갈래를 분명히 내놓아 팀이 지금 바로 정하게 한다.
    why: 번지는 불에서는 진압할지 대피할지를 팀이 함께 빨리 정해야 해요. 시설의 화재 대응 계획이 그 기준이에요.
    ko: 결정합시다 — 진압할지 방을 비울지

### order 19 — B와 다름
지금:
  ko 화재 확산 대피 4문장 순서 · why 번지는 상황을 먼저 알리고, 경보와 도움 요청을 바로 하고, 진압할지 비울지 판단한 뒤, 통제할 수 없으면 환자를 대피시켜요.
  - Everyone, this is spreading past the field! | 모두 들으세요, 이건 수술 부위를 넘어 번지고 있어요 | 상황
  - So pull the alarm and call for help now. | 그러니 경보를 울리고 지금 도움을 요청하세요 | 경보
  - With help on the way, let's decide: contain it or clear the room. | 도움이 오는 중이니 진압할지 방을 비울지 결정합시다 | 판단
  - If we can't control it, we evacuate the patient. | 통제할 수 없다면 환자를 대피시킵니다 | 대피
검토 B가 본 옛 order:
  ko 화재 확산 대피 4문장 순서 · why 번지는 상황을 먼저 알리고, 경보와 도움 요청을 바로 하고, 진압할지 비울지 판단한 뒤, 통제할 수 없으면 환자를 대피시켜요.
  - This is spreading past the field! | 이건 수술 부위를 넘어 번지고 있어요 | 상황
  - So pull the alarm and call for help now. | 그러니 경보를 울리고 지금 도움을 요청하세요 | 경보
  - With help on the way, let's decide: contain it or clear the room. | 도움이 오는 중이니 진압할지 방을 비울지 결정합시다 | 판단
  - If we can't control it, we evacuate the patient. | 통제할 수 없다면 환자를 대피시킵니다 | 대피

## 20. 화재 후 기도 손상 평가 — seed 바뀜, 전부 실음
- persona: Marcus Webb (Anesthesiologist / Male) · mood worried · 신중하고 후속 관리에 집중 · 상태를 짚으며 계획한다 · role colleague
- tagline: Okay, it's out — the drapes are off now.
- brief: 화재 후 흡입 손상 여부를 평가하고 상급팀에 연계하세요.
- goals: ['화재 후 흡입 손상을 평가한다', '기도 상태를 감시하고 상급팀에 연계한다']
- keyPhrases: ["Let's assess for airway burns and inhalation injury.", 'Watch for soot, stridor, or facial swelling.', 'We may need early intubation and ICU transfer.']
- 바뀐 seed 필드: tagline
  - 옛 persona: Anesthesiologist / Male · worried · 신중하고 후속 관리에 집중 · 상태를 짚으며 계획한다
  - 옛 tagline: The fire's out — now we need to assess her airway for inhalation injury before transport.

### 20.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's assess for airway burns and inhalation injury.
  ko: 기도 화상과 흡입 손상을 평가합시다.
  chunks: Let's assess / for airway burns / and inhalation injury / .
  goal: 1 · tag: 손상 평가 · icon: stetho
  why: Let's assess for ... and ...에서 for 뒤에 찾을 손상을 and로 나열해 평가 대상을 두 가지로 분명히 해요.
  distractorsKo: ['평가한 뒤 결과를 차트에 남깁시다.', '흡입 손상은 점점 심해질 때가 많습니다.']
  blank: burns ← ['burns', 'bruises', 'scars', 'stains']
  decoy: for lunch orders
    decoy@0: for lunch orders for airway burns and inhalation injury.
    decoy@1: Let's assess for lunch orders and inhalation injury.
    decoy@2: Let's assess for airway burns for lunch orders.

### 20.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Watch for soot, stridor, or facial swelling.
  ko: 그을음, 협착음, 얼굴 부종을 지켜보세요.
  chunks: Watch for soot / , stridor / , or facial swelling / .
  goal: 2 · tag: 징후 관찰 · icon: stetho
  why: Watch for 뒤에 세 징후를 쉼표와 or로 나열해, 하나라도 보이면 알려야 하는 목록임을 보여 줘요.
  distractorsKo: ['그을음은 콧구멍이나 입 주변에 남을 때가 있어요.', '협착음은 들이쉴 때 나는 높은 소리예요.']
  blank: facial ← ['ankle', 'facial', 'wrist', 'knee']
  decoy: or a fire drill
    decoy@0: or a fire drill, stridor, or facial swelling.
    decoy@1: Watch for soot or a fire drill, or facial swelling.
    decoy@2: Watch for soot, stridor or a fire drill.

### 20.2 — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo
지금:
  en: Do we need early intubation and ICU transfer?
  ko: 조기 삽관과 중환자실 이송이 필요할까요?
  chunks: Do we need / early intubation / and ICU transfer / ?
  goal: 2 · tag: 조치 질문 · icon: hospital
  why: Do we need…?로 묻는 꼴이라 조기 삽관과 중환자실 이송은 평가를 본 마취과 의사가 정하게 남겨요. early는 기도가 붓기 전에 판단해야 한다는 시점을 짚어요.
  distractorsKo: ['조기 삽관과 중환자실 협진이 필요할까요?', '삽관 여부는 기도 상태를 보고 정해요.']
  blank: ICU ← ['lab', 'clinic', 'ICU', 'lobby']
  decoy: and clinic visit
    decoy@0: and clinic visit early intubation and ICU transfer?
    decoy@1: Do we need and clinic visit and ICU transfer?
    decoy@2: Do we need early intubation and clinic visit?
검토 B가 본 옛 값:
  en: We may need early intubation and ICU transfer.
  ko: 조기 삽관과 중환자실 이송이 필요할 수 있습니다.
  chunks: We may need / early intubation / and ICU transfer / .
  goal: 2 · tag: 조치 전망 · icon: hospital
  why: may need는 확정이 아니라 가능성이라 평가 결과에 따라 달라질 여지를 남겨요. 실제 삽관과 이송 여부는 평가를 본 의료진이 정해요.
  distractorsKo: ['중환자실 이송에는 이동 중 감시 장비가 필요합니다.', '삽관 여부는 기도 상태를 보고 결정합니다.']
  blank: ICU ← ['lab', 'clinic', 'ICU', 'lobby']
  decoy: and clinic visit

### 20.3 — B와 다른 필드: 없음
지금:
  en: The fire's out — now we need to assess her airway for inhalation injury before transport.
  ko: 불은 꺼졌습니다 — 이송 전에 기도의 흡입 손상을 평가해야 합니다.
  chunks: The fire's out / — now we need / to assess her airway / for inhalation injury / before transport / .
  goal: 1 · tag: 이송 전 평가 · icon: stetho
  why: The fire's out으로 불 끄는 단계가 끝났음을 먼저 짚고, now we need to로 다음 일로 넘어가며, before transport가 평가의 마감이에요.
  distractorsKo: ['불은 꺼졌습니다 — 평가 결과는 이송할 팀에 넘겨야 합니다.', '불은 꺼졌습니다 — 흡입 손상은 몇 시간 뒤에 나타날 수 있습니다.']
  blank: assess ← ['bandage', 'cool', 'splint', 'assess']
  decoy: before the gift shop
    decoy@0: before the gift shop — now we need to assess her airway for inhalation injury before transport.
    decoy@1: The fire's out before the gift shop to assess her airway for inhalation injury before transport.
    decoy@2: The fire's out — now we need before the gift shop for inhalation injury before transport.
    decoy@3: The fire's out — now we need to assess her airway before the gift shop before transport.
    decoy@4: The fire's out — now we need to assess her airway for inhalation injury before the gift shop.

### 20.4 — B와 다른 필드: chunks
지금:
  en: Let's watch closely for any signs of swelling.
  ko: 부종의 징후가 있는지 계속 지켜봅시다.
  chunks: Let's watch / closely / for any signs of swelling / .
  goal: 2 · tag: 경과 관찰 · icon: stetho
  why: closely로 한 번 보고 끝나지 않고 가까이서 계속 본다는 뜻이고, any signs로 작은 징후도 놓치지 않겠다는 범위를 줘요.
  distractorsKo: ['부종은 시간이 갈수록 심해집니다.', '부종과 쉰 목소리의 징후를 계속 지켜봅시다.']
  blank: swelling ← ['swelling', 'bruising', 'itching', 'fever']
  decoy: of the lobby
    decoy@0: of the lobby closely for any signs of swelling.
    decoy@1: Let's watch of the lobby for any signs of swelling.
    decoy@2: Let's watch closely of the lobby.
검토 B가 본 옛 값:
  en: Let's watch closely for any signs of swelling.
  ko: 부종의 징후가 있는지 계속 지켜봅시다.
  chunks: Let's watch closely / for any signs / of swelling / .
  goal: 2 · tag: 경과 관찰 · icon: stetho
  why: closely로 한 번 보고 끝나지 않고 가까이서 계속 본다는 뜻이고, any signs로 작은 징후도 놓치지 않겠다는 범위를 줘요.
  distractorsKo: ['부종은 시간이 갈수록 심해집니다.', '부종과 쉰 목소리의 징후를 계속 지켜봅시다.']
  blank: swelling ← ['swelling', 'bruising', 'itching', 'fever']
  decoy: of the lobby

### 뉘앙스 20·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-assess
    - w-airway
    - w-injury
    cue: '순회간호사 → 마취과 의사: 불이 꺼진 뒤 기도 손상이 걱정된다. 평가를 해 달라고 정중하지만 분명하게 청한다.'
    scale:
    - Might her airway need a look later on?
    - Could we assess her airway for injury now?
    - Her airway needs assessing this very second.
    answerAt: 1
    why: 불이 꺼진 뒤에도 흡입 손상은 늦게 나타날 수 있어서 기도 평가가 필요해요. 평가 여부와 처치는 마취과 의사가 판단하니, 간호사는 지금 평가하자고 정중하게 청해요.
    example: Could we assess her airway for injury now?
    exKo: 지금 기도 손상이 있는지 평가해 볼 수 있을까요?

### 뉘앙스 20·1 context — B와 같음
지금:
    kind: context
    words:
    - w-inhalation
    - w-injury
    word: inhalation injury
    ko: 흡입 손상
    scenes:
    - who: 사고 뒤 가족에게
      icon: me
      en: She may have an inhalation injury with airway edema.
      ok: false
      fix: She may have breathed in smoke or heat, so we're watching her breathing closely.
    - who: 순회간호사 → 마취과 의사
      icon: me
      en: Let's assess for airway burns and inhalation injury.
      ok: true
    - who: 수술 기록
      icon: board
      en: Post-fire assessment for inhalation injury in progress.
      ok: true
    why: 흡입 손상과 기도 부종은 팀끼리 쓰는 정확한 진단 용어예요. 가족에게는 무엇이 걱정되고 지금 무엇을 지켜보는지를 쉬운 말로.

### 뉘앙스 20·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-watch
    - w-swelling
    who: 순회간호사 → 마취과 의사 · 불이 꺼진 뒤
    icon: monitor
    before:
    - ''
    - We're intubating her now and sending her to the ICU.
    - ''
    options:
    - We're intubating her now and sending her to the ICU.
    - Let's watch closely for any signs of swelling.
    - She looks fine, so let's skip the airway check.
    answer: Let's watch closely for any signs of swelling.
    notes:
      We're intubating her now and sending her to the ICU.: 삽관과 이송을 간호사가 정해서 통보하는 말이다. 이것은 마취과 의사와 의사의 판단이다.
      Let's watch closely for any signs of swelling.: 지켜볼 것을 말해서 팀이 같은 징후를 본다. 삽관과 이송은 마취과 의사와 의사가 정한다.
      She looks fine, so let's skip the airway check.: 겉모습만 보고 기도 확인을 건너뛴다. 흡입 손상은 겉으로 안 보일 수 있다.
    why: 간호사는 징후를 지켜보고 알려요. 삽관과 이송은 마취과 의사와 의사가 정해요.
    ko: 부종의 징후가 있는지 계속 지켜봅시다

### order 20 — B와 다름
지금:
  ko 화재 후 기도 손상 4문장 순서 · why 평가를 시작하고, 볼 징후를 정하고, 징후가 있으면 삽관과 이송이 필요한지 묻고, 어느 경우든 부종을 계속 지켜봐요.
  - The fire's out — now let's assess for airway burns and inhalation injury. | 불은 꺼졌습니다 — 이제 기도 화상과 흡입 손상을 평가합시다 | 평가
  - For that, watch for soot, stridor, or facial swelling. | 그러려면 그을음, 협착음, 얼굴 부종을 지켜보세요 | 징후
  - If you see those, do we need early intubation and ICU transfer? | 그런 게 보이면 조기 삽관과 중환자실 이송이 필요할까요? | 질문
  - Either way, let's watch closely for any signs of swelling. | 어느 쪽이든 부종의 징후를 계속 지켜봅시다 | 관찰
검토 B가 본 옛 order:
  ko 화재 후 기도 손상 4문장 순서 · why 평가를 시작하고, 볼 징후를 정하고, 징후가 있으면 삽관과 이송 가능성을 짚고, 어느 경우든 부종을 계속 지켜봐요.
  - The fire's out — now let's assess for airway burns and inhalation injury. | 불은 꺼졌습니다 — 이제 기도 화상과 흡입 손상을 평가합시다 | 평가
  - For that, watch for soot, stridor, or facial swelling. | 그러려면 그을음, 협착음, 얼굴 부종을 지켜보세요 | 징후
  - If you see those, we may need early intubation and ICU transfer. | 그런 게 보이면 조기 삽관과 중환자실 이송이 필요할 수 있습니다 | 전망
  - Either way, let's watch closely for any signs of swelling. | 어느 쪽이든 부종의 징후를 계속 지켜봅시다 | 관찰

