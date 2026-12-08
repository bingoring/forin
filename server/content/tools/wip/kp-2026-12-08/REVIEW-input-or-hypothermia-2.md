# or-hypothermia — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 112개, 뉘앙스 63문항, order 21장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].

(이 파일은 상황 11~20만 담은 나눔본이다.)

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

