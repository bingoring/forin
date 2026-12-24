# or-anaphylaxis — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 105개, 뉘앙스 63문항, order 21장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].

(이 파일은 상황 14~20만 담은 나눔본이다.)

## 14. 이상성 반응 감시 — seed 바뀜, 전부 실음
- persona: Karen Diaz (신규 회복실간호사) · mood neutral · 환자가 좋아져 마음을 놓음 · 다음 단계로 가도 되는지 묻는다 · role colleague
- tagline: She looks great now — can I start her discharge paperwork?
- brief: 회복 후 이상성(biphasic) 반응을 감시하세요.
- goals: ['이상성 반응 가능성을 인지한다', '충분한 감시 시간을 확보한다']
- keyPhrases: ['A second wave can hit hours later.', "Keep her monitored and don't rush the discharge.", 'Have epi and fluids stay at the bedside.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, persona.mood, tagline
  - 옛 persona: PACU 간호사 · worried · 재발을 경계함 · 주의사항을 강조한다
  - 옛 tagline: She looks better now, but let's watch closely for a biphasic rebound.

### 14.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: A second wave can hit hours later.
  ko: 반응이 몇 시간 뒤에 다시 올 수 있어요.
  chunks: A second wave / can hit / hours later / .
  goal: 1 · tag: 재발 경고 · icon: bell
  why: can hit으로 반드시는 아니지만 대비해야 한다는 뜻을 전해요.
  distractorsKo: ['지금은 약 덕분에 좋아 보일 수 있어요.', '처음 반응이 심할수록 더 오래 지켜봐요.']
  blank: wave ← ['bandage', 'shift', 'visitor', 'wave']
  decoy: A second mattress
    decoy@0: A second mattress can hit hours later.
    decoy@1: A second wave A second mattress hours later.
    decoy@2: A second wave can hit A second mattress.

### 14.1 (keyPhrase) — B와 다른 필드: why
지금:
  en: Keep her monitored and don't rush the discharge.
  ko: 계속 감시하고 퇴실을 서두르지 마세요.
  chunks: Keep her monitored / and don't rush / the discharge / .
  goal: 2 · tag: 퇴실 신중 · icon: lock
  why: don't rush를 붙여 좋아 보여도 서둘러 보내지 말자고 해요. 얼마나 볼지는 병원 기준과 마취과 지시를 따라요.
  distractorsKo: ['감시 중에는 침상 난간을 올리세요.', '계속 감시한 값은 시간순으로 남기세요.']
  blank: discharge ← ['curtains', 'cleaning', 'discharge', 'dressing']
  decoy: the cleaning
    decoy@0: the cleaning and don't rush the discharge.
    decoy@1: Keep her monitored the cleaning the discharge.
    decoy@2: Keep her monitored and don't rush the cleaning.
검토 B가 본 옛 값:
  en: Keep her monitored and don't rush the discharge.
  ko: 계속 감시하고 퇴실을 서두르지 마세요.
  chunks: Keep her monitored / and don't rush / the discharge / .
  goal: 2 · tag: 퇴실 신중 · icon: lock
  why: don't rush를 뒤에 붙여 좋아 보여도 서둘러 보내지 말자고 해요.
  distractorsKo: ['감시 중에는 침상 난간을 올리세요.', '계속 감시한 값은 시간순으로 남기세요.']
  blank: discharge ← ['curtains', 'cleaning', 'discharge', 'dressing']
  decoy: the cleaning

### 14.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Have epi and fluids stay at the bedside.
  ko: 에피와 수액을 침상 곁에 계속 두세요.
  chunks: Have / epi and fluids / stay / at the bedside / .
  goal: 2 · tag: 곁에 두기 · icon: pushpin
  why: at the bedside로 어디에 둘지까지 말해 찾는 시간을 없애요.
  distractorsKo: ['곁에 둔 수액의 유효 기간을 보세요.', '곁에 두는 에피 농도를 읽으세요.']
  blank: fluids ← ['linens', 'slippers', 'fluids', 'forms']
  decoy: in silence
    decoy@0: in silence epi and fluids stay at the bedside.
    decoy@1: Have in silence stay at the bedside.
    decoy@2: Have epi and fluids in silence at the bedside.
    decoy@3: Have epi and fluids stay in silence.
검토 B가 본 옛 값:
  en: Have epi and fluids stay at the bedside.
  ko: 에피와 수액을 침상 곁에 계속 두세요.
  chunks: Have epi / and fluids stay / at the bedside / .
  goal: 2 · tag: 곁에 두기 · icon: pushpin
  why: at the bedside로 어디에 둘지까지 말해 찾는 시간을 없애요.
  distractorsKo: ['곁에 둔 수액의 유효 기간을 보세요.', '곁에 두는 에피 농도를 읽으세요.']
  blank: fluids ← ['linens', 'slippers', 'fluids', 'forms']
  decoy: in silence

### 14.3 — B와 다른 필드: 없음
지금:
  en: Biphasic reactions can happen even after she looks fine.
  ko: 이상성(두 단계) 반응은 좋아 보인 뒤에도 일어날 수 있어요.
  chunks: Biphasic reactions / can happen / even after / she looks fine / .
  goal: 1 · tag: 호전 뒤 주의 · icon: faceWorried
  why: even after she looks fine으로 겉모습만 보고 안심하지 말자고 해요.
  distractorsKo: ['이상성(두 단계) 반응은 첫 반응과 다른 모습일 수도 있어요.', '아직도 목이 조이는 느낌이 조금 남아 있을 수 있어요.']
  blank: Biphasic ← ['Dental', 'Biphasic', 'Motion', 'Sunburn']
  decoy: Biopsy results
    decoy@0: Biopsy results can happen even after she looks fine.
    decoy@1: Biphasic reactions Biopsy results even after she looks fine.
    decoy@2: Biphasic reactions can happen Biopsy results she looks fine.
    decoy@3: Biphasic reactions can happen even after Biopsy results.

### 14.4 — B와 다른 필드: why
지금:
  en: Let's keep monitoring her for several more hours.
  ko: 몇 시간 더 계속 감시합시다.
  chunks: Let's keep monitoring her / for several / more hours / .
  goal: 2 · tag: 감시 연장 · icon: monitor
  why: several more hours로 지금까지에 더해 이어 가자는 뜻을 분명히 해요. 언제까지일지는 병원 기준과 마취과 지시를 따라요.
  distractorsKo: ['감시용 알람을 켭시다.', '감시할 간격을 정합시다.']
  blank: monitoring ← ['monitoring', 'weighing', 'bathing', 'feeding']
  decoy: Let's keep shaving her
    decoy@0: Let's keep shaving her for several more hours.
    decoy@1: Let's keep monitoring her Let's keep shaving her more hours.
    decoy@2: Let's keep monitoring her for several Let's keep shaving her.
검토 B가 본 옛 값:
  en: Let's keep monitoring her for several more hours.
  ko: 몇 시간 더 계속 감시합시다.
  chunks: Let's keep monitoring her / for several / more hours / .
  goal: 2 · tag: 감시 연장 · icon: monitor
  why: several more hours로 지금까지에 더해 이어 가자는 뜻을 분명히 해요.
  distractorsKo: ['감시용 알람을 켭시다.', '감시할 간격을 정합시다.']
  blank: monitoring ← ['monitoring', 'weighing', 'bathing', 'feeding']
  decoy: Let's keep shaving her

### 뉘앙스 14·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-reaction
    cue: '순회간호사 → 신규 회복실간호사: 환자는 지금 좋아 보여요. 수술실에서 있었던 일을 얼마나 구체적으로 넘길까요?'
    scale:
    - Something went on in there.
    - She had some kind of reaction.
    - She had anaphylaxis; here are the times.
    answerAt: 2
    why: 지금 좋아 보여도 증상이 다시 올 수 있어요. 사건의 이름과 시각을 넘겨야 받는 쪽이 언제까지 무엇을 볼지 정할 수 있어요.
    example: She had anaphylaxis; here are the times.
    exKo: 아나필락시스가 있었어요. 시각을 알려 드릴게요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-reaction
    cue: '순회간호사 → PACU 간호사: 환자는 지금 좋아 보여요. 수술실에서 있었던 일을 얼마나 구체적으로 넘길까요?'
    scale:
    - Something went on in there.
    - She had some kind of reaction.
    - She had anaphylaxis; here are the times.
    answerAt: 2
    why: 지금 좋아 보여도 증상이 다시 올 수 있어요. 사건의 이름과 시각을 넘겨야 받는 쪽이 언제까지 무엇을 볼지 정할 수 있어요.
    example: She had anaphylaxis; here are the times.
    exKo: 아나필락시스가 있었어요. 시각을 알려 드릴게요.

### 뉘앙스 14·1 context — B와 다름
지금:
    kind: context
    words:
    - w-biphasic
    word: biphasic
    ko: 이상성의
    scenes:
    - who: 신규 회복실간호사에게
      icon: speech
      en: I'm flagging a biphasic risk in my handoff.
      ok: true
    - who: 보호자에게
      icon: me
      en: She's under observation for a biphasic reaction.
      ok: false
      fix: Symptoms can come back later, so we're keeping a close eye on her.
    - who: 인계 기록
      icon: board
      en: Monitoring continued due to biphasic risk.
      ok: true
    why: biphasic은 보호자에게 뜻이 전해지지 않아요. 증상이 나중에 다시 올 수 있다고 풀어요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-biphasic
    word: biphasic
    ko: 이상성의
    scenes:
    - who: PACU 간호사에게
      icon: speech
      en: I'm flagging a biphasic risk in my handoff.
      ok: true
    - who: 보호자에게
      icon: me
      en: She's under observation for a biphasic reaction.
      ok: false
      fix: Symptoms can come back later, so we're keeping a close eye on her.
    - who: 인계 기록
      icon: board
      en: Monitoring continued due to biphasic risk.
      ok: true
    why: biphasic은 보호자에게 뜻이 전해지지 않아요. 증상이 나중에 다시 올 수 있다고 풀어요.

### 뉘앙스 14·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-discharge
    who: 신규 회복실간호사에게 · 퇴실 시점
    icon: speech
    before:
    - 'Discharge waits until '
    - she feels like leaving
    - .
    options:
    - she feels like leaving
    - anesthesia clears her
    - the paperwork is done
    answer: anesthesia clears her
    notes:
      she feels like leaving: 지금 괜찮은 느낌만으로는 다시 올 수 있는 반응을 막지 못해요.
      anesthesia clears her: 누가 정하는지가 분명해서 신규 간호사가 혼자 앞서가지 않아요.
      the paperwork is done: 서류가 끝난 것과 환자가 안전한 것은 달라요.
    why: 좋아 보여도 퇴실 시점은 환자의 느낌이나 서류가 아니라 병원 기준과 마취과 지시로 정해요.
    ko: 마취과가 괜찮다고 해야 퇴실할 수 있어요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-reaction
    who: PACU 간호사에게 · 수술실 일 인계
    icon: speech
    before:
    - 'She '
    - had a reaction
    - ' in the OR, so this needs follow-up.'
    options:
    - had a reaction
    - had anaphylaxis
    - felt unwell
    answer: had anaphylaxis
    notes:
      had a reaction: 어떤 반응이었는지, 얼마나 심했는지 알 수 없어요.
      had anaphylaxis: 사건의 이름을 그대로 넘겨 받는 쪽이 무엇을 볼지 알 수 있어요.
      felt unwell: 가벼운 불편처럼 들려 감시가 느슨해져요.
    why: 인계에서는 사건의 이름을 그대로 넘겨요.
    ko: 수술실에서 아나필락시스가 있었으니 이어서 봐야 해요.

### order 14 — B와 같음
지금:
  ko 재발 살피는 회복실 순서 · why 좋아 보여도 퇴실 준비로 넘어가지 않고 감시부터 이어 둬요. 알릴 증상을 환자에게 말해 두고, 퇴실 시점은 병원 기준과 마취과 지시를 따라요.
  - Not yet — keep her on the monitor, because it can come back. | 아직이요, 반응이 다시 올 수 있으니 모니터를 계속 달아 두세요. | 유지
  - While she's on it, tell her which symptoms to report. | 달아 둔 동안 알려야 할 증상을 환자에게 말해 주세요. | 교육
  - Those include itching, tight breathing, or feeling faint again. | 가려움, 숨 답답함, 다시 어지러움 같은 거예요. | 증상
  - If she mentions any of those three, call anesthesia right away. | 그 셋 중 하나라도 말하면 바로 마취과에 연락하세요. | 연락

## 15. 아나필락시스 쇼크 — seed 바뀜, 전부 실음
- persona: Steven Marsh (동료 간호사) · mood worried · 침착하게 손을 보탬 · 상황을 짧게 묻고 바로 움직인다 · role colleague
- tagline: I'm here for your break — what's going on in here?
- brief: 아나필락시스 쇼크 상황에 즉시 대응하세요.
- goals: ['마취과가 선언한 아나필락시스 쇼크를 동료에게 알리고 알고리즘을 시작하게 한다', '원인 중단과 산소·응급약을 동시에 진행한다']
- keyPhrases: ["Anesthesia says it's anaphylactic shock — get the epi drawn.", 'Stop all triggers while anesthesia goes to 100 percent oxygen.', 'Call for help and start the algorithm.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, persona.mood, tagline, goals, keyPhrases
  - 옛 persona: 마취과 의사 · panic · 위기에서 지휘함 · 짧고 강하게 지시한다
  - 옛 tagline: She's in anaphylactic shock, call it, we're running the algorithm now.
  - 옛 goals: ['아나필락시스 쇼크를 선언하고 알고리즘을 시작한다', '원인 중단과 산소·응급약을 동시에 진행한다']
  - 옛 keyPhrases: ['This is anaphylactic shock, get the epi drawn.', 'Stop all triggers and go 100 percent oxygen.', 'Call for help and start the algorithm.']

### 15.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Anesthesia says it's anaphylactic shock — get the epi drawn.
  ko: 마취과에서 아나필락시스 쇼크라고 해요. 에피를 뽑아 두세요.
  chunks: Anesthesia says / it's anaphylactic shock / — get / the epi drawn / .
  goal: 1 · tag: 쇼크 전달 · icon: siren
  why: Anesthesia says로 쇼크라는 판단이 마취과에서 나왔다고 밝혀요. get the epi drawn은 짧아서 할 일이 바로 들리고, 언제 얼마나 넣을지는 마취과가 정해요.
  distractorsKo: ['마취과에서 아나필락시스 쇼크라고 해요. 뽑은 용량을 되읽으세요.', '마취과가 쇼크라고 해요. 들어간 에피를 하나씩 세어 두세요.']
  blank: shock ← ['label', 'carpet', 'survey', 'shock']
  decoy: it's an allergy poster
    decoy@0: it's an allergy poster it's anaphylactic shock — get the epi drawn.
    decoy@1: Anesthesia says it's an allergy poster — get the epi drawn.
    decoy@2: Anesthesia says it's anaphylactic shock it's an allergy poster the epi drawn.
    decoy@3: Anesthesia says it's anaphylactic shock — get it's an allergy poster.
검토 B가 본 옛 값:
  en: This is anaphylactic shock, get the epi drawn.
  ko: 이건 아나필락시스 쇼크예요, 에피를 뽑아 두세요.
  chunks: This is / anaphylactic shock / , get the epi drawn / .
  goal: 1 · tag: 쇼크 선언 · icon: siren
  why: 진단명을 먼저 분명히 말하면 방 안의 모두가 같은 상황으로 움직여요.
  distractorsKo: ['에피를 뽑는 주사기와 라벨을 꺼내 두세요.', '뽑아 둔 에피에는 이름과 농도를 표시해 두세요.']
  blank: shock ← ['label', 'poster', 'survey', 'shock']
  decoy: an allergy poster

### 15.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: Stop all triggers while anesthesia goes to 100 percent oxygen.
  ko: 마취과가 100퍼센트 산소로 올리는 동안 유발 요인을 모두 중단하세요.
  chunks: Stop / all triggers / while anesthesia goes / to 100 percent oxygen / .
  goal: 2 · tag: 유발 중단 · icon: cross
  why: while로 두 일이 동시에 간다고 말해요. 산소는 마취과가 올리고, 유발 요인을 끊는 일은 이쪽이 맡아요.
  distractorsKo: ['마취과가 100퍼센트 산소로 올리는 동안 중단한 약의 이름을 부르세요.', '유발 요인을 모두 중단했다고 마취과에 또렷한 소리로 알리세요.']
  blank: oxygen ← ['cotton', 'silk', 'wool', 'oxygen']
  decoy: to 100 percent cotton
    decoy@0: to 100 percent cotton all triggers while anesthesia goes to 100 percent oxygen.
    decoy@1: Stop to 100 percent cotton while anesthesia goes to 100 percent oxygen.
    decoy@2: Stop all triggers to 100 percent cotton to 100 percent oxygen.
    decoy@3: Stop all triggers while anesthesia goes to 100 percent cotton.
검토 B가 본 옛 값:
  en: Stop all triggers and go 100 percent oxygen.
  ko: 모든 유발 요인을 중단하고 100퍼센트 산소로 가세요.
  chunks: Stop all triggers / and go / 100 percent oxygen / .
  goal: 2 · tag: 유발 중단 · icon: cross
  why: Stop을 앞에 두어 원인을 끊는 일과 산소를 한 흐름으로 말해요.
  distractorsKo: ['중단하기 쉽도록 달린 주입을 하나씩 손으로 따라가세요.', '산소로 가면서 회로에 빠진 데가 없는지 살펴 주세요.']
  blank: oxygen ← ['cotton', 'silk', 'wool', 'oxygen']
  decoy: 100 percent cotton

### 15.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Call for help and start the algorithm.
  ko: 도움을 요청하고 알고리즘을 시작하세요.
  chunks: Call for help / and start / the algorithm / .
  goal: 1 · tag: 지원 요청 · icon: pager
  why: Call for help를 맨 앞에 두어 사람부터 부르게 해요. 도움은 쇼크라는 말을 들은 순간 부르고, 알고리즘은 마취과의 지휘에 맞춰 따라가요.
  distractorsKo: ['지침 카드를 도착한 사람에게 건네세요.', '도우러 온 사람에게 지금 상황을 말하세요.']
  blank: algorithm ← ['inventory', 'lecture', 'algorithm', 'brochure']
  decoy: the slideshow
    decoy@0: the slideshow and start the algorithm.
    decoy@1: Call for help the slideshow the algorithm.
    decoy@2: Call for help and start the slideshow.

### 15.3 — B와 다른 필드: 없음
지금:
  en: Everyone needs to move fast right now.
  ko: 모두 지금 빠르게 움직여야 해요.
  chunks: Everyone needs / to move fast / right now / .
  goal: 2 · tag: 속도 요청 · icon: run
  why: Everyone과 right now로 누가 언제인지를 한꺼번에 말해요.
  distractorsKo: ['모두 지금 서로의 역할을 알아야 해요.', '약은 한 사람이 적어야 해요.']
  blank: Everyone ← ['Furniture', 'Everyone', 'Paperwork', 'Linen']
  decoy: to park fast
    decoy@0: to park fast to move fast right now.
    decoy@1: Everyone needs to park fast right now.
    decoy@2: Everyone needs to move fast to park fast.

### 15.4 — B와 다른 필드: 없음
지금:
  en: Let's follow the shock algorithm step by step.
  ko: 쇼크 알고리즘을 단계별로 따라갑시다.
  chunks: Let's follow / the shock algorithm / step by step / .
  goal: 1 · tag: 단계 준수 · icon: board
  why: step by step은 빠르게 하되 건너뛰지 말자는 뜻이에요.
  distractorsKo: ['끝낸 단계는 서로 바로 알립시다.', '단계가 빠지면 누구든 바로 말합시다.']
  blank: follow ← ['follow', 'paint', 'mail', 'frame']
  decoy: in pencil
    decoy@0: in pencil the shock algorithm step by step.
    decoy@1: Let's follow in pencil step by step.
    decoy@2: Let's follow the shock algorithm in pencil.

### 뉘앙스 15·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-help
    - w-call
    cue: '순회간호사 → 방 밖 동료: 아나필락시스 쇼크가 선언됐고 손이 더 필요해요. 얼마나 급하게 부를까요?'
    scale:
    - Someone might want to stop by here.
    - I need more help in here right now!
    - Every single person in the building, come!
    answerAt: 1
    why: 누가 무엇이 필요한지 짧고 크게 말해야 사람이 와요. 지나치게 약하거나 과장된 말은 둘 다 움직임을 흐려요.
    example: I need more help in here right now!
    exKo: 지금 여기 도움이 더 필요해요!
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-help
    - w-call
    cue: '순회간호사 → 방 밖 동료: 아나필락시스 쇼크가 선언됐고 손이 더 필요해요.'
    scale:
    - Someone might want to stop by here.
    - I need more help in here right now!
    - Every single person in the building, come!
    answerAt: 1
    why: 누가 무엇이 필요한지 짧고 크게 말해야 사람이 와요. 지나치게 약하거나 과장된 말은 둘 다 움직임을 흐려요.
    example: I need more help in here right now!
    exKo: 지금 여기 도움이 더 필요해요!

### 뉘앙스 15·1 context — B와 다름
지금:
    kind: context
    words:
    - w-algorithm
    word: algorithm
    ko: 알고리즘
    scenes:
    - who: 팀에게
      icon: speech
      en: The anaphylaxis algorithm is up on the screen.
      ok: true
    - who: 수술 기록
      icon: board
      en: Anaphylaxis algorithm started; time recorded.
      ok: true
    - who: 동료 간호사에게
      icon: handshake2
      en: Grab the algorithm card, the step-by-step chart that tells us what comes next.
      ok: false
      fix: Grab the algorithm card!
    why: 동료는 algorithm이 무엇인지 알아요. 위기 중에 뜻을 풀어 말하면 요청이 묻혀요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-algorithm
    word: algorithm
    ko: 알고리즘
    scenes:
    - who: 팀에게
      icon: speech
      en: The anaphylaxis algorithm is up on the screen.
      ok: true
    - who: 수술 기록
      icon: board
      en: Anaphylaxis algorithm started; time recorded.
      ok: true
    - who: 쇼크 대응 중 동료 간호사에게
      icon: handshake2
      en: Grab the algorithm card, the step-by-step chart that tells us what comes next.
      ok: false
      fix: Grab the algorithm card!
    why: 동료는 algorithm이 무엇인지 알아요. 위기 중에 뜻을 풀어 말하면 요청이 묻혀요.

### 뉘앙스 15·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-help
    - w-call
    who: 동료에게 · 호출 맡기기
    icon: speech
    before:
    - ''
    - Somebody
    - ', call for more help, please!'
    options:
    - Somebody
    - Steven
    - Anybody
    answer: Steven
    notes:
      Somebody: 서로 다른 사람이 하겠거니 하고 빠질 수 있어요.
      Steven: 이름을 불러 맡기면 그 사람이 자기 일로 받아요.
      Anybody: 누구에게 하는 말인지 없어요.
    why: 위기에는 한 사람을 지목해 맡겨야 일이 빠지지 않아요.
    ko: Steven 선생님, 도움을 더 불러 주세요!
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-help
    - w-call
    who: 동료에게 · 호출 맡기기
    icon: speech
    before:
    - ''
    - Somebody
    - ', call for more help, please!'
    options:
    - Somebody
    - Jenny
    - Anybody
    answer: Jenny
    notes:
      Somebody: 서로 다른 사람이 하겠거니 하고 빠질 수 있어요.
      Jenny: 이름을 불러 맡기면 그 사람이 자기 일로 받아요.
      Anybody: 누구에게 하는 말인지 없어요.
    why: 위기에는 한 사람을 지목해 맡겨야 일이 빠지지 않아요.
    ko: Jenny 선생님, 도움을 더 불러 주세요!

### order 15 — B와 같음
지금:
  ko 쇼크를 알리고 움직이기 · why 사람을 부르는 일이 맨 먼저예요. 도움을 기다리지 않고 카트와 에피를 마취과에 잇고, 들어가는 동안 다음 단계를 읽어요.
  - Anesthesia says it's anaphylactic shock — please call for help right now. | 마취과가 아나필락시스 쇼크래요. 지금 도움을 불러 주세요. | 호출
  - With help on the way, bring the code cart to anesthesia. | 도움이 오는 동안 응급 카트를 마취과 쪽으로 가져와 주세요. | 준비
  - Cart's here, so hand anesthesia the epi they're asking for. | 카트가 왔으니 마취과가 찾는 에피를 건네주세요. | 전달
  - While they give it, read us the next step on the algorithm. | 넣는 동안 알고리즘의 다음 단계를 읽어 주세요. | 진행

## 16. epinephrine 투여 — seed 바뀜, 전부 실음
- persona: Angela Ford (마취간호사) · mood anxious · 정확성을 지킴 · 투여할 때마다 짧게 알린다 · role colleague
- tagline: I've got the epi, and I need someone to keep track for me.
- brief: epinephrine 투여를 복창하고 기록하며, 반복 투여 여부를 확인하세요.
- goals: ['투여 용량과 시각을 복창하고 기록한다', '반응이 없으면 반복 투여할지 묻는다']
- keyPhrases: ["Tell me when you push epi, and I'll note the dose and time.", "Do you want to repeat it every few minutes if she doesn't respond?", "I'll read the dose back so we're closed-loop."]
- 바뀐 seed 필드: tagline, persona.speakingStyle, brief, goals, skills, keyPhrases
  - 옛 persona: 마취간호사 · anxious · 정확성을 지킴 · 용량을 복창한다
  - 옛 tagline: Give epinephrine now and let's titrate to her response.
  - 옛 brief: epinephrine를 투여하고 반응에 맞춰 조정하세요.
  - 옛 goals: ['epinephrine를 정확한 용량과 경로로 투여한다', '반응에 따라 반복 투여를 조정한다']
  - 옛 keyPhrases: ['Push epi and note the dose and time.', "Repeat every few minutes if she doesn't respond.", "Read the dose back so we're closed-loop."]

### 16.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: Tell me when you push epi, and I'll note the dose and time.
  ko: 에피를 넣을 때 말해 주세요. 용량과 시각을 기록할게요.
  chunks: Tell me / when you push epi / , and I'll note / the dose and time / .
  goal: 1 · tag: 투여·기록 · icon: pill
  why: Tell me when으로 넣는 순간을 알려 달라고 하고, I'll note로 적는 일은 내가 맡아요. 넣는 사람과 적는 사람을 나누면 기록이 빠질 일이 줄어요.
  distractorsKo: ['에피를 넣을 때 말해 주세요. 모두에게 다시 전할게요.', '용량과 시각은 적었어요. 맥박 변화를 이어서 부를게요.']
  blank: dose ← ['dose', 'gown', 'bed', 'chair']
  decoy: the chair and time
    decoy@0: the chair and time when you push epi, and I'll note the dose and time.
    decoy@1: Tell me the chair and time, and I'll note the dose and time.
    decoy@2: Tell me when you push epi the chair and time the dose and time.
    decoy@3: Tell me when you push epi, and I'll note the chair and time.
검토 B가 본 옛 값:
  en: Push epi and note the dose and time.
  ko: 에피를 급속 투여하고 용량과 시각을 기록하세요.
  chunks: Push epi / and note / the dose and time / .
  goal: 1 · tag: 투여·기록 · icon: pill
  why: note the dose and time은 용량과 시각을 남긴다는 뜻의 굳은 표현이에요.
  distractorsKo: ['급속 투여하는 에피의 라벨을 소리 내어 읽으세요.', '투여한 에피의 빈 주사기는 따로 모으세요.']
  blank: dose ← ['dose', 'gown', 'bed', 'chair']
  decoy: the ward and time

### 16.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: Do you want to repeat it every few minutes if she doesn't respond?
  ko: 반응이 없으면 몇 분마다 반복하는 걸로 할까요?
  chunks: Do you want / to repeat it / every few minutes / if she doesn't respond / ?
  goal: 2 · tag: 반복 질문 · icon: redo
  why: if she doesn't respond로 반응이 없을 때라는 조건을 붙이고, Do you want…?로 반복할지는 에피를 넣는 사람에게 물어요.
  distractorsKo: ['반응이 없어 반복한다고 크게 말할까요?', '몇 번 반복했는지 제가 함께 세어 볼까요?']
  blank: respond ← ['sneeze', 'smile', 'snore', 'respond']
  decoy: if the printer jams
    decoy@0: if the printer jams to repeat it every few minutes if she doesn't respond?
    decoy@1: Do you want if the printer jams every few minutes if she doesn't respond?
    decoy@2: Do you want to repeat it if the printer jams if she doesn't respond?
    decoy@3: Do you want to repeat it every few minutes if the printer jams?
검토 B가 본 옛 값:
  en: Repeat every few minutes if she doesn't respond.
  ko: 반응이 없으면 몇 분마다 반복하세요.
  chunks: Repeat every few minutes / if she / doesn't respond / .
  goal: 2 · tag: 반복 조건 · icon: redo
  why: if she doesn't respond는 반응이 없는 경우라는 조건을 나타내요.
  distractorsKo: ['반복에 쓰는 다음 주사기를 챙기세요.', '반복한 때마다 들어간 시각을 부르세요.']
  blank: respond ← ['sneeze', 'smile', 'snore', 'respond']
  decoy: if the printer

### 16.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, goal, why, decoy, distractorsKo, blank
지금:
  en: I'll read the dose back so we're closed-loop.
  ko: 폐쇄루프가 되도록 제가 용량을 되읽을게요.
  chunks: I'll read / the dose back / so we're closed-loop / .
  goal: 1 · tag: 복창 확인 · icon: speech
  why: read back은 들은 말을 그대로 되말해 맞춰 보는 일이에요. 되읽은 용량에 맞다는 답까지 들어야 closed-loop가 돼요.
  distractorsKo: ['제가 되읽는 사이 주변을 조용히 시킬게요.', '폐쇄루프가 되도록 제 목소리를 키울게요.']
  blank: back ← ['sideways', 'upstairs', 'back', 'east']
  decoy: so we're double-gloved
    decoy@0: so we're double-gloved the dose back so we're closed-loop.
    decoy@1: I'll read so we're double-gloved so we're closed-loop.
    decoy@2: I'll read the dose back so we're double-gloved.
검토 B가 본 옛 값:
  en: Read the dose back so we're closed-loop.
  ko: 폐쇄루프가 되도록 용량을 되짚어 읽으세요.
  chunks: Read the dose back / so we're / closed-loop / .
  goal: 2 · tag: 복창 확인 · icon: speech
  why: closed-loop는 말한 것을 되짚어 맞다는 답까지 받는 방식을 가리켜요.
  distractorsKo: ['읽을 약 이름표를 손으로 꼭 짚으세요.', '되짚어 읽은 용량은 종이에도 옮겨 적으세요.']
  blank: back ← ['aside', 'ahead', 'back', 'alone']
  decoy: double-gloved

### 16.3 — B와 다른 필드: 없음
지금:
  en: She's still reacting after that last dose.
  ko: 방금 용량이 들어간 뒤에도 아직 반응 중이에요.
  chunks: She's still / reacting / after that last dose / .
  goal: 2 · tag: 반응 지속 · icon: bell
  why: 본 것을 그대로 알려 다음 용량을 정할 근거를 줘요. 더 줄지는 투여하는 마취과가 정해요.
  distractorsKo: ['방금 용량이 들어간 주사기는 따로 뒀어요.', '혈압이 방금 잰 값보다 또 떨어졌어요.']
  blank: reacting ← ['laminated', 'reacting', 'polished', 'embroidered']
  decoy: near the lamp
    decoy@0: near the lamp reacting after that last dose.
    decoy@1: She's still near the lamp after that last dose.
    decoy@2: She's still reacting near the lamp.

### 16.4 — B와 다른 필드: 없음
지금:
  en: I'll confirm the route with you before every dose.
  ko: 투여할 때마다 경로를 함께 확인할게요.
  chunks: I'll confirm / the route / with you / before every dose / .
  goal: 1 · tag: 경로 확인 · icon: check
  why: with you로 혼자 보는 확인이 아니라 함께 맞추는 확인이라고 말해요. before every dose는 처음만이 아니라 매번이라는 뜻이에요.
  distractorsKo: ['확인한 경로는 투여 기록에 남길게요.', '투여할 때마다 남은 수량을 세어 둘게요.']
  blank: route ← ['ribbon', 'route', 'poster', 'carpet']
  decoy: the weather
    decoy@0: the weather the route with you before every dose.
    decoy@1: I'll confirm the weather with you before every dose.
    decoy@2: I'll confirm the route the weather before every dose.
    decoy@3: I'll confirm the route with you the weather.

### 뉘앙스 16·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-epi
    - w-note
    cue: '순회간호사 → 마취간호사: 마지막 에피가 언제 들어갔는지 물어요. 기록을 맡은 사람으로서 어떻게 답할까요?'
    scale:
    - It was a little while ago.
    - I think it was just now.
    - It's on the record — reading it now.
    answerAt: 2
    why: 반복 투여를 따지는 시각은 기억이나 짐작이 아니라 기록에서 읽어 줘요.
    example: It's on the record — reading it now.
    exKo: 기록에 있어요. 지금 읽어 드릴게요.

### 뉘앙스 16·1 context — B와 다름
지금:
    kind: context
    words:
    - w-closedloop
    word: closed-loop
    ko: 폐쇄루프의
    scenes:
    - who: 마취간호사에게
      icon: speech
      en: Let's be closed-loop, which means I say your order back and you confirm it.
      ok: false
      fix: 'Closed-loop: say the dose and I''ll repeat it.'
    - who: 팀에게
      icon: pushpin
      en: Let's keep it closed-loop today.
      ok: true
    - who: 신규 간호사에게
      icon: handshake2
      en: Closed-loop means you repeat the order back.
      ok: true
    why: 뜻풀이는 신규 교육에는 맞지만, 투여 순간 함께 일하는 사람에게는 되말할 내용만 짧게 말해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-closedloop
    word: closed-loop
    ko: 폐쇄루프의
    scenes:
    - who: 투여 순간 마취간호사에게
      icon: speech
      en: Let's be closed-loop, which means I say your order back and you confirm it.
      ok: false
      fix: 'Closed-loop: I heard epi.'
    - who: 시작 전 팀에게
      icon: pushpin
      en: Let's keep it closed-loop today.
      ok: true
    - who: 신규 간호사 교육
      icon: handshake2
      en: Closed-loop means you repeat the order back.
      ok: true
    why: 뜻풀이는 신규 교육에는 맞지만, 투여 순간 함께 일하는 사람에게는 되말할 내용만 짧게 말해요.

### 뉘앙스 16·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-epi
    who: 에피가 들어갔다는 말을 받아 · 기록 담당
    icon: speech
    before:
    - ''
    - Okay, sure.
    - ''
    options:
    - Okay, sure.
    - I think something just went in.
    - Copy, epi is in — I'm timing it.
    answer: Copy, epi is in — I'm timing it.
    notes:
      Okay, sure.: 무엇을 들었는지 확인되지 않아요.
      I think something just went in.: 무엇이 들어갔는지 모른다는 말이라 바로 되물어 확인해야 해요.
      Copy, epi is in — I'm timing it.: 들은 내용과 내가 할 일을 함께 되말해요.
    why: 들은 약 이름을 되말하고 시각을 잡아야 틀린 점이 바로 드러나요.
    ko: 알겠어요, 에피 들어갔고 시각 재고 있어요.

### order 16 — B와 같음
지금:
  ko 에피 지시를 복창하기 · why 기록을 맡겠다고 답하며 용량을 묻고, 되읽어 맞춘 뒤, 들어간 시각을 적고, 그 뒤의 혈압을 알려요.
  - I'll keep track — tell me the dose before you push it. | 제가 기록할게요. 넣기 전에 용량을 말씀해 주세요. | 응답
  - Copy, reading that dose back — it matches your syringe label. | 알겠어요. 그 용량을 되읽을게요. 주사기 라벨과 맞아요. | 복창
  - It's in, so I'm marking the time on the record. | 들어갔으니 기록지에 시각을 적을게요. | 기록
  - Since that mark, her pressure hasn't come up yet. | 그 시각 이후로 혈압이 아직 안 올라왔어요. | 반응

## 17. 순환 허탈 CPR 준비 — seed 바뀜, 전부 실음
- persona: Brian Kelly (동료 간호사) · mood panic · 행동이 빠름 · 맡을 일을 묻는다 · role colleague
- tagline: The code cart's here — where do you want me?
- brief: 순환 허탈에 대비해 CPR을 준비하세요.
- goals: ['순환 허탈에 대비해 CPR을 준비한다', '역할을 분담해 즉시 시작할 수 있게 한다']
- keyPhrases: ['Pulse is fading, prep for compressions.', 'Get the defibrillator pads on now.', "Let's assign roles — anesthesia owns the airway."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, keyPhrases
  - 옛 persona: 마취과 의사 · panic · 결단이 빠름 · 역할을 지정한다
  - 옛 tagline: She's losing her pulse, get the code cart and be ready to start compressions.
  - 옛 keyPhrases: ['Pulse is fading, prep for compressions.', 'Get the defibrillator pads on now.', 'Assign roles, someone owns the airway.']

### 17.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Pulse is fading, prep for compressions.
  ko: 맥박이 약해지고 있어요, 흉부 압박을 준비하세요.
  chunks: Pulse / is fading / , prep for compressions / .
  goal: 1 · tag: 압박 대비 · icon: siren
  why: 소견을 먼저 말하고 할 일을 붙여 왜 준비하는지 바로 들려요. 맥박이 없거나, 맥박이 있어도 수축기 혈압이 50 아래면 준비에서 멈추지 말고 바로 압박을 시작해요.
  distractorsKo: ['맥박이 약해지고 있다고 모두에게 크게 알리세요.', '압박을 시작하면 지치기 전에 교대하세요.']
  blank: compressions ← ['compressions', 'drawings', 'dressings', 'photos']
  decoy: Battery
    decoy@0: Battery is fading, prep for compressions.
    decoy@1: Pulse Battery, prep for compressions.
    decoy@2: Pulse is fading Battery.

### 17.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Get the defibrillator pads on now.
  ko: 지금 제세동기 패드를 붙이세요.
  chunks: Get / the defibrillator pads / on now / .
  goal: 1 · tag: 패드 부착 · icon: bandage
  why: now를 끝에 두어 다른 일보다 앞선다는 걸 알려요.
  distractorsKo: ['패드가 붙으면 화면의 리듬을 보세요.', '붙인 패드는 손으로 꾹 누르세요.']
  blank: pads ← ['gowns', 'caps', 'boots', 'pads']
  decoy: the window blinds
    decoy@0: the window blinds the defibrillator pads on now.
    decoy@1: Get the window blinds on now.
    decoy@2: Get the defibrillator pads the window blinds.
검토 B가 본 옛 값:
  en: Get the defibrillator pads on now.
  ko: 지금 제세동기 패드를 붙이세요.
  chunks: Get the defibrillator pads / on / now / .
  goal: 1 · tag: 패드 부착 · icon: bandage
  why: now를 끝에 두어 다른 일보다 앞선다는 걸 알려요.
  distractorsKo: ['패드가 붙으면 화면의 리듬을 보세요.', '붙인 패드는 손으로 꾹 누르세요.']
  blank: pads ← ['gowns', 'caps', 'boots', 'pads']
  decoy: the window blinds

### 17.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Let's assign roles — anesthesia owns the airway.
  ko: 역할을 나눕시다. 기도는 마취과가 맡아요.
  chunks: Let's assign roles / — anesthesia / owns the airway / .
  goal: 2 · tag: 역할 배정 · icon: me
  why: anesthesia owns the airway로 맡을 일과 맡는 쪽을 함께 정해 줘요. 역할을 나누는 중이라도 압박할 때가 되면 바로 시작해요.
  distractorsKo: ['역할을 다 나눴어요. 기록하는 사람이 시간을 재요.', '맡은 대로 움직입시다. 약은 마취과가 줘요.']
  blank: airway ← ['calendar', 'hallway', 'airway', 'wallpaper']
  decoy: owns the elevator
    decoy@0: owns the elevator — anesthesia owns the airway.
    decoy@1: Let's assign roles owns the elevator owns the airway.
    decoy@2: Let's assign roles — anesthesia owns the elevator.
검토 B가 본 옛 값:
  en: Assign roles, someone owns the airway.
  ko: 역할을 배정하세요, 누군가는 기도를 맡아야 해요.
  chunks: Assign roles / , someone owns / the airway / .
  goal: 2 · tag: 역할 배정 · icon: me
  why: someone owns로 기도에 주인이 한 사람 있어야 한다는 뜻을 전해요.
  distractorsKo: ['역할을 배정하기 앞서 들어온 사람을 불러야 해요.', '배정받은 역할은 각자 소리 내어 되말해야 해요.']
  blank: airway ← ['linen', 'trash', 'airway', 'inventory']
  decoy: the door

### 17.3 — B와 다른 필드: 없음
지금:
  en: Start chest compressions if systolic is under 50, even with a pulse.
  ko: 수축기 혈압이 50 아래면, 맥박이 있어도 흉부 압박을 시작하세요.
  chunks: Start / chest compressions / if systolic is under 50 / , even with a pulse / .
  goal: 1 · tag: 압박 조건 · icon: run
  why: 맥박이 없을 때만이 아니라, 맥박이 있어도 수축기 혈압이 50 아래면 바로 압박을 시작해요. 마취과가 부르면 바로 움직여요.
  distractorsKo: ['흉부 압박을 하는 동안에는 깊이와 속도를 그대로 유지하세요.', '압박할 때마다 가슴이 다 올라오는지 눈으로 지켜보세요.']
  blank: pulse ← ['melody', 'sofa', 'pulse', 'ticket']
  decoy: the dishwasher
    decoy@0: the dishwasher chest compressions if systolic is under 50, even with a pulse.
    decoy@1: Start the dishwasher if systolic is under 50, even with a pulse.
    decoy@2: Start chest compressions the dishwasher, even with a pulse.
    decoy@3: Start chest compressions if systolic is under 50 the dishwasher.

### 17.4 — B와 다른 필드: 없음
지금:
  en: Call the code and get the cart ready.
  ko: 코드를 요청하고 카트를 준비하세요.
  chunks: Call the code / and get / the cart ready / .
  goal: 2 · tag: 코드 호출 · icon: pager
  why: Call과 get을 이어 사람과 장비를 함께 챙기게 해요.
  distractorsKo: ['코드 팀이 오면 투여한 약을 말하세요.', '카트에서 쓴 약은 곧바로 외치세요.']
  blank: cart ← ['linen', 'cart', 'closet', 'poster']
  decoy: a library card
    decoy@0: a library card and get the cart ready.
    decoy@1: Call the code a library card the cart ready.
    decoy@2: Call the code and get a library card.

### 뉘앙스 17·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-pulse
    cue: '순회간호사 → 마취과 의사: 손끝에 맥이 약하게 잡히는 것 같아요. 느낀 만큼 말하려면?'
    scale:
    - The pulse feels very weak to me.
    - I can't feel any pulse here now.
    - She has had no pulse for a while.
    answerAt: 0
    why: 느낀 그대로 바로 말해야 마취과가 혈압과 함께 판단해요. 맥이 약하게 남아 있어도 마취과가 부르면 바로 압박을 시작해요.
    example: The pulse feels very weak to me.
    exKo: 맥이 아주 약하게 느껴져요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-pulse
    cue: '순회간호사 → 마취과 의사: 손끝에 맥이 약하게 잡히는 것 같아요. 느낀 만큼 말하려면?'
    scale:
    - The pulse feels very weak to me.
    - I can't feel any pulse here now.
    - She has had no pulse for a while.
    answerAt: 0
    why: 약하게 잡히는 것과 안 잡히는 것은 대응이 달라져요. 느낀 그대로 말하고 계속 확인해요.
    example: The pulse feels very weak to me.
    exKo: 맥이 아주 약하게 느껴져요.

### 뉘앙스 17·1 context — B와 다름
지금:
    kind: context
    words:
    - w-compression
    word: compressions
    ko: 흉부 압박
    scenes:
    - who: 동료 간호사에게
      icon: handshake2
      en: You're second on compressions.
      ok: true
    - who: 마취과 의사에게
      icon: speech
      en: I'm ready for compressions, meaning I'll push on her chest to move the blood.
      ok: false
      fix: I've got compressions.
    - who: 수술 기록
      icon: board
      en: Staff member assigned to compressions.
      ok: true
    why: 의사에게 흉부 압박이 무엇인지 설명할 필요가 없어요. 맡았다는 말만 짧게 해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-compression
    word: compressions
    ko: 흉부 압박
    scenes:
    - who: 동료 간호사에게
      icon: handshake2
      en: You're second on compressions.
      ok: true
    - who: 압박 직전 마취과 의사에게
      icon: speech
      en: I'm ready for compressions, meaning I'll push on her chest to move the blood.
      ok: false
      fix: I've got compressions.
    - who: 수술 기록
      icon: board
      en: Staff member assigned to compressions.
      ok: true
    why: 의사에게 흉부 압박이 무엇인지 설명할 필요가 없어요. 맡았다는 말만 짧게 해요.

### 뉘앙스 17·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-defibrillator
    - w-pad
    who: 마취과 의사에게 · 패드 상태 알리기
    icon: speech
    before:
    - 'The defibrillator pads are '
    - somewhere on her
    - .
    options:
    - on and connected
    - somewhere on her
    - ready in the cart
    answer: on and connected
    notes:
      on and connected: 붙였고 연결까지 됐으니 바로 쓸 수 있어요.
      somewhere on her: 제대로 붙고 연결됐는지 알 수 없어요.
      ready in the cart: 아직 붙이지 않았다는 뜻이에요.
    why: 제세동기는 바로 쓸 수 있는 상태인지가 중요해요.
    ko: 제세동기 패드를 붙이고 연결했어요.

### order 17 — B와 같음
지금:
  ko 맥박 약화에 움직이기 · why 코드를 부르는 일이 맨 앞이에요. 맥박이 남아 있어도 마취과가 낮은 혈압을 알리면 바로 압박으로 넘어가요. 그 말이 더 일찍 나오면 패드나 발판보다 압박이 먼저예요.
  - Right here — call the code while I open the pads. | 여기요, 제가 패드를 여는 동안 코드를 불러 주세요. | 호출
  - Pads are open, so help me get them on her chest. | 패드를 열었으니 가슴에 붙이는 걸 도와주세요. | 부착
  - With the pads on, get up on the step stool beside her. | 패드를 붙였으니 옆 발판에 올라서 주세요. | 배치
  - You're up, and anesthesia says her pressure's under fifty, so start compressions now. | 올라섰고 마취과가 혈압이 50 아래라고 하니, 지금 압박을 시작하세요. | 압박

## 18. 기도 부종 폐쇄 — seed 바뀜, 전부 실음
- persona: Diana Cole (마취 테크) · mood anxious · 장비를 빨리 찾아옴 · 상황을 묻고 가져올 것을 받아 적는다 · role colleague
- tagline: I can grab whatever you need — what's going on with her?
- brief: 기도 부종으로 인한 폐쇄에 대응하세요.
- goals: ['기도 부종에 의한 폐쇄를 인지한다', '기도 확보 장비와 대안을 준비한다']
- keyPhrases: ['The airway is edematous and closing.', 'Get the difficult airway cart and a smaller tube.', "Be ready for a surgical airway in case we can't intubate."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, persona.mood, tagline, keyPhrases
  - 옛 persona: 마취과 의사 · panic · 기도 위기에 숙련됨 · 필요한 장비를 지시한다
  - 옛 tagline: Her airway is swelling shut, we need to secure it before we lose it.
  - 옛 keyPhrases: ['The airway is edematous and closing.', 'Get the difficult airway cart and a smaller tube.', "Be ready for a surgical airway if we can't intubate."]

### 18.0 (keyPhrase) — B와 다른 필드: chunks, why, decoy
지금:
  en: The airway is edematous and closing.
  ko: 기도가 부어서 닫히고 있어요.
  chunks: The airway / is edematous / and closing / .
  goal: 1 · tag: 부종 보고 · icon: faceWorried
  why: 마취과가 본 소견을 전하는 말이에요. edematous는 부었다는 임상어라 의료진끼리 짧게 통해요.
  distractorsKo: ['목에서 거친 소리가 나고 있어요.', '부종은 목소리도 바꿔요.']
  blank: closing ← ['closing', 'singing', 'printing', 'drying']
  decoy: is sterile
    decoy@0: is sterile is edematous and closing.
    decoy@1: The airway is sterile and closing.
    decoy@2: The airway is edematous is sterile.
검토 B가 본 옛 값:
  en: The airway is edematous and closing.
  ko: 기도가 부어서 닫히고 있어요.
  chunks: The airway is / edematous / and closing / .
  goal: 1 · tag: 부종 보고 · icon: faceWorried
  why: edematous는 부었다는 임상어라 의료진끼리 짧고 정확하게 통해요.
  distractorsKo: ['목에서 거친 소리가 나고 있어요.', '부종은 목소리도 바꿔요.']
  blank: closing ← ['closing', 'singing', 'printing', 'drying']
  decoy: sterile

### 18.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Get the difficult airway cart and a smaller tube.
  ko: 어려운 기도 카트와 더 작은 튜브를 가져오세요.
  chunks: Get / the difficult airway cart / and / a smaller tube / .
  goal: 2 · tag: 장비 요청 · icon: gear
  why: a smaller tube까지 말해 부은 기도에 맞는 것을 함께 챙기게 해요.
  distractorsKo: ['가져온 어려운 기도 카트는 머리맡에 대 주세요.', '가져오는 작은 튜브의 크기를 소리 내어 말해 주세요.']
  blank: smaller ← ['louder', 'warmer', 'older', 'smaller']
  decoy: a nicer view
    decoy@0: a nicer view the difficult airway cart and a smaller tube.
    decoy@1: Get a nicer view and a smaller tube.
    decoy@2: Get the difficult airway cart a nicer view a smaller tube.
    decoy@3: Get the difficult airway cart and a nicer view.

### 18.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Be ready for a surgical airway in case we can't intubate.
  ko: 삽관이 안 될 때를 대비해 외과적 기도 확보를 준비하세요.
  chunks: Be ready / for a surgical airway / in case / we can't intubate / .
  goal: 2 · tag: 대비 요청 · icon: scalpel
  why: in case we can't intubate로 삽관이 안 된 뒤가 아니라 지금 갖춰 두라는 뜻을 전해요. 외과적 기도를 쓸지는 의사들이 정해요.
  distractorsKo: ['준비한 외과적 기도 세트를 마취과 쪽으로 옮기세요.', '삽관 실패에 대비한 준비가 끝났다고 마취과에 알리세요.']
  blank: surgical ← ['musical', 'visual', 'verbal', 'surgical']
  decoy: we can't park
    decoy@0: we can't park for a surgical airway in case we can't intubate.
    decoy@1: Be ready we can't park in case we can't intubate.
    decoy@2: Be ready for a surgical airway we can't park we can't intubate.
    decoy@3: Be ready for a surgical airway in case we can't park.
검토 B가 본 옛 값:
  en: Be ready for a surgical airway if we can't intubate.
  ko: 삽관이 안 되면 외과적 기도 확보를 준비하세요.
  chunks: Be ready / for a surgical airway / if we can't / intubate / .
  goal: 2 · tag: 대비 요청 · icon: scalpel
  why: if we can't intubate로 언제 쓰게 될 대비인지 조건을 밝혀요.
  distractorsKo: ['외과적 기도 준비에 앞서 목 주변을 비우세요.', '외과적 기도를 여는 목에 조명을 맞추세요.']
  blank: surgical ← ['dental', 'visual', 'verbal', 'surgical']
  decoy: for a surgical count

### 18.3 — B와 다른 필드: 없음
지금:
  en: This airway looks harder to secure now.
  ko: 이 기도는 이제 확보하기가 더 어려워 보여요.
  chunks: This airway looks harder / to secure / now / .
  goal: 1 · tag: 난이도 보고 · icon: monitor
  why: looks harder … now로 조금 전과 달라졌다는 변화를 알려요.
  distractorsKo: ['부은 기도에는 평소보다 가는 튜브도 쓰여요.', '이 기도는 안쪽에 분비물이 꽤 많아 보여요.']
  blank: harder ← ['quieter', 'cheaper', 'harder', 'neater']
  decoy: to photograph
    decoy@0: to photograph to secure now.
    decoy@1: This airway looks harder to photograph now.
    decoy@2: This airway looks harder to secure to photograph.

### 18.4 — B와 다른 필드: 없음
지금:
  en: Have the backup plan ready before the first attempt.
  ko: 첫 시도 전에 대안 계획을 준비해 두세요.
  chunks: Have / the backup plan / ready / before the first attempt / .
  goal: 2 · tag: 대안 준비 · icon: compass
  why: before the first attempt로 안 된 뒤가 아니라 시작 전에 챙기자고 해요. 어떤 방법을 쓸지는 마취과가 정해요.
  distractorsKo: ['시도하는 동안 흡인기를 들고 계세요.', '대안 계획을 세웠으면 팀 모두와 맞추세요.']
  blank: backup ← ['seating', 'backup', 'holiday', 'parking']
  decoy: the parking plan
    decoy@0: the parking plan the backup plan ready before the first attempt.
    decoy@1: Have the parking plan ready before the first attempt.
    decoy@2: Have the backup plan the parking plan before the first attempt.
    decoy@3: Have the backup plan ready the parking plan.

### 뉘앙스 18·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-airway
    - w-close
    cue: '순회간호사 → 마취과 의사: 입술과 혀가 빠르게 붓고 목소리가 거의 안 나와요. 얼마나 급하게 알릴까요?'
    scale:
    - Her lips may look slightly puffy.
    - Her lips do seem more swollen now.
    - Her airway's closing — voice almost gone.
    answerAt: 2
    why: 기도가 막혀 가는 소견은 가장 급한 말로 알려야 해요. 본 것(목소리가 사라짐)을 붙이면 더 분명해요.
    example: Her airway's closing — voice almost gone.
    exKo: 기도가 닫히고 있어요. 목소리가 거의 안 나와요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-airway
    - w-close
    cue: '순회간호사 → 마취과 의사: 입술과 혀가 빠르게 붓고 목소리가 거의 안 나와요.'
    scale:
    - Her lips may look slightly puffy.
    - Her lips do seem more swollen now.
    - Her airway's closing — voice almost gone.
    answerAt: 2
    why: 기도가 막혀 가는 소견은 가장 급한 말로 알려야 해요. 본 것(목소리가 사라짐)을 붙이면 더 분명해요.
    example: Her airway's closing — voice almost gone.
    exKo: 기도가 닫히고 있어요. 목소리가 거의 안 나와요.

### 뉘앙스 18·1 context — B와 다름
지금:
    kind: context
    words:
    - w-edematous
    word: edematous
    ko: 부어오른
    scenes:
    - who: 마취 테크에게
      icon: handshake2
      en: Tongue's edematous — bring the airway cart.
      ok: true
    - who: 마취과 의사에게
      icon: speech
      en: Her tongue is edematous, which means fluid is making it puffy.
      ok: false
      fix: Tongue's edematous and getting worse.
    - who: 수술 기록
      icon: board
      en: Tongue edematous; cart brought to the room.
      ok: true
    why: edematous는 의료진끼리 바로 통하는 말이에요. 급할 때 뜻을 덧붙이면 정작 알릴 내용이 늦어져요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-edematous
    word: edematous
    ko: 부어오른
    scenes:
    - who: 동료 간호사에게
      icon: handshake2
      en: Tongue's edematous — bring the airway cart.
      ok: true
    - who: 기도 응급 중 마취과 의사에게
      icon: speech
      en: Her tongue is edematous, which means fluid is making it puffy.
      ok: false
      fix: Tongue's edematous and getting worse.
    - who: 수술 기록
      icon: board
      en: Tongue edematous; cart brought to the room.
      ok: true
    why: edematous는 의료진끼리 바로 통하는 말이에요. 급할 때 뜻을 덧붙이면 정작 알릴 내용이 늦어져요.

### 뉘앙스 18·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-difficult
    - w-airway
    - w-cart
    who: 마취과 의사에게 · 장비 상태 알리기
    icon: speech
    before:
    - 'The difficult airway cart is '
    - coming sometime
    - .
    options:
    - coming sometime
    - probably coming
    - here at the door
    answer: here at the door
    notes:
      coming sometime: 언제 올지 몰라 계획을 세울 수 없어요.
      probably coming: 요청이 된 것인지조차 확실하지 않아요.
      here at the door: 지금 쓸 수 있는 위치를 알려요.
    why: 기도 장비는 어디까지 왔는지가 다음 결정에 영향을 줘요.
    ko: 어려운 기도 카트가 문 앞에 와 있어요.

### order 18 — B와 같음
지금:
  ko 기도 부종에 대비하기 · why 무슨 일인지 답하며 카트를 부탁하고, 머리맡에 두게 한 뒤, 튜브를 건네게 하고, 산소 포화도를 불러요.
  - Her airway's swelling shut — please grab the difficult airway cart. | 기도가 부어서 막히고 있어요. 어려운 기도 카트를 가져다주세요. | 상황
  - Good, park it at her head and open the tube drawer. | 좋아요, 머리맡에 대고 튜브 서랍을 열어 주세요. | 배치
  - From that drawer, hand anesthesia whatever size they ask for. | 그 서랍에서 마취과가 말하는 크기를 건네주세요. | 전달
  - While they try that size, I'll call out her saturation. | 그 크기를 시도하는 동안 제가 산소 포화도를 부를게요. | 감시

## 19. 난치성 쇼크 승압 — seed 바뀜, 전부 실음
- persona: Richard Nolan (마취과 의사) · mood anxious · 끈질기게 대응함 · 다음 준비를 맡긴다 · role colleague
- tagline: I'm still pushing epi — help me get the next step ready.
- brief: 난치성(refractory) 쇼크에 쓸 승압제를 확인하고 준비를 도우세요.
- goals: ['난치성 쇼크를 인지하고 어떤 승압제를 지속 투여할지 묻는다', '병용 약물이 필요한지 묻고 수액을 이어 간다']
- keyPhrases: ["If she's refractory, do you want an epi or norepi drip?", "Should we consider glucagon if she's on beta blockers?", "I'll keep the fluids running alongside the pressor."]
- 바뀐 seed 필드: tagline, persona.speakingStyle, brief, goals, keyPhrases
  - 옛 persona: 마취과 의사 · anxious · 끈질기게 대응함 · 다음 수를 지시한다
  - 옛 tagline: She's not responding to epi, let's start a vasopressor infusion.
  - 옛 brief: 난치성(refractory) 쇼크에 승압제로 대응하세요.
  - 옛 goals: ['난치성 쇼크를 인지하고 승압제 지속 투여를 시작한다', '병용 약물과 수액을 함께 조율한다']
  - 옛 keyPhrases: ["She's refractory, we need an epi or norepi drip.", "Consider glucagon if she's on beta blockers.", 'Keep the fluids running alongside the pressor.']

### 19.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: If she's refractory, do you want an epi or norepi drip?
  ko: 난치성이면 에피와 노르에피 중 어느 것을 지속 점적할까요?
  chunks: If she's refractory / , do you want / an epi / or norepi drip / ?
  goal: 1 · tag: 승압제 질문 · icon: chartup
  why: refractory는 앞선 치료에 잘 반응하지 않는다는 뜻을 한 낱말로 전해요. 두 약을 나란히 대고 어느 것을 쓸지는 의사에게 물어요.
  distractorsKo: ['점적을 시작했다고 집도의에게도 제가 전할까요?', '난치성이라 점적을 고르셨다고 차트에 적을까요?']
  blank: refractory ← ['refractory', 'portable', 'alphabetical', 'varnished']
  decoy: If she's hungry
    decoy@0: If she's hungry, do you want an epi or norepi drip?
    decoy@1: If she's refractory If she's hungry an epi or norepi drip?
    decoy@2: If she's refractory, do you want If she's hungry or norepi drip?
    decoy@3: If she's refractory, do you want an epi If she's hungry?
검토 B가 본 옛 값:
  en: She's refractory, we need an epi or norepi drip.
  ko: 난치성이에요, 에피나 노르에피 지속 점적이 필요해요.
  chunks: She's / refractory / , we need an epi / or norepi drip / .
  goal: 1 · tag: 난치 보고 · icon: chartup
  why: refractory는 앞선 치료에 반응이 부족하다는 뜻을 한 낱말로 전해요.
  distractorsKo: ['지속 점적은 주입 펌프로 속도를 맞춰 넣는 방식이에요.', '아나필락시스에서는 혈관이 넓어져 혈압이 낮아져요.']
  blank: refractory ← ['refractory', 'stable', 'sterile', 'fasting']
  decoy: hungry

### 19.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Should we consider glucagon if she's on beta blockers?
  ko: 베타차단제를 쓰고 있다면 글루카곤을 고려할까요?
  chunks: Should we / consider / glucagon / if she's on beta blockers / ?
  goal: 2 · tag: 고려 질문 · icon: bulb
  why: if she's on beta blockers로 왜 이 약을 떠올렸는지 까닭을 함께 말해요. 쓸지는 의사가 정하니 Should we…?로 물어요.
  distractorsKo: ['베타차단제 때문에 글루카곤을 썼다고 중환자실에 전할까요?', '넣으신 글루카곤의 용량을 그대로 되읽을까요?']
  blank: beta ← ['beta', 'sun', 'road', 'door']
  decoy: if she's on vacation
    decoy@0: if she's on vacation consider glucagon if she's on beta blockers?
    decoy@1: Should we if she's on vacation glucagon if she's on beta blockers?
    decoy@2: Should we consider if she's on vacation if she's on beta blockers?
    decoy@3: Should we consider glucagon if she's on vacation?
검토 B가 본 옛 값:
  en: Consider glucagon if she's on beta blockers.
  ko: 베타차단제를 쓰고 있다면 글루카곤을 고려하세요.
  chunks: Consider glucagon / if she's / on beta blockers / .
  goal: 2 · tag: 고려 제안 · icon: bulb
  why: Consider는 결정을 받는 사람에게 남겨 두는 동사예요.
  distractorsKo: ['글루카곤을 고려하기 앞서 복용 목록을 여세요.', '글루카곤은 구토를 부를 수 있으니 흡인기를 두세요.']
  blank: beta ← ['beta', 'nerve', 'sun', 'road']
  decoy: on the stretcher

### 19.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: I'll keep the fluids running alongside the pressor.
  ko: 승압제를 쓰는 동안 수액은 제가 계속 흘려보낼게요.
  chunks: I'll keep / the fluids running / alongside the pressor / .
  goal: 2 · tag: 병행 유지 · icon: run
  why: alongside로 하나를 다른 것으로 바꾸는 게 아니라 함께 간다는 뜻을 전해요. I'll keep으로 수액은 내가 맡아 이어 간다고 알려요.
  distractorsKo: ['승압제를 쓰는 사이 들어간 수액량을 제가 셀게요.', '승압제를 쓰는 사이 맥박과 산소 포화도를 부를게요.']
  blank: pressor ← ['brochure', 'melody', 'stairwell', 'pressor']
  decoy: alongside the parade
    decoy@0: alongside the parade the fluids running alongside the pressor.
    decoy@1: I'll keep alongside the parade alongside the pressor.
    decoy@2: I'll keep the fluids running alongside the parade.
검토 B가 본 옛 값:
  en: Keep the fluids running alongside the pressor.
  ko: 승압제와 함께 수액도 계속 흘려보내세요.
  chunks: Keep the fluids running / alongside / the pressor / .
  goal: 2 · tag: 병행 유지 · icon: run
  why: alongside로 하나를 다른 것으로 바꾸는 게 아니라 함께 간다는 뜻을 전해요.
  distractorsKo: ['계속 흘려보낼 다음 수액 백을 걸어 두세요.', '수액을 흘려보내는 팔의 삽입 부위도 살피세요.']
  blank: pressor ← ['laxative', 'antacid', 'vitamin', 'pressor']
  decoy: underneath

### 19.3 — B와 다른 필드: 없음
지금:
  en: Copy, norepi drip at a low dose — what rate?
  ko: 네, 노르에피 지속 점적을 낮은 용량으로요. 속도는 얼마로 할까요?
  chunks: Copy / , norepi drip / at a low dose / — what rate / ?
  goal: 1 · tag: 복창·질문 · icon: speech
  why: Copy로 들은 지시를 되말하고, 빠진 속도를 물어 맞춰요. 약과 용량은 마취과가 정해요.
  distractorsKo: ['네, 노르에피 점적을 걸었어요. 혈압은 얼마마다 부를까요?', '네, 펌프에 노르에피 라벨을 붙였어요. 라인에도 붙일까요?']
  blank: drip ← ['mask', 'drape', 'drip', 'splint']
  decoy: at a low table
    decoy@0: at a low table, norepi drip at a low dose — what rate?
    decoy@1: Copy at a low table at a low dose — what rate?
    decoy@2: Copy, norepi drip at a low table — what rate?
    decoy@3: Copy, norepi drip at a low dose at a low table?

### 19.4 — B와 다른 필드: 없음
지금:
  en: She's not responding — do you want a second pressor?
  ko: 반응이 없어요, 두 번째 승압제를 쓸까요?
  chunks: She's / not responding / — do you want / a second pressor / ?
  goal: 1 · tag: 추가 질문 · icon: siren
  why: 본 것을 먼저 말하고, 약을 더할지는 do you want로 물어요. 결정은 마취과에 남겨 둬요.
  distractorsKo: ['승압제를 걸었어요, 속도를 적을까요?', '맥이 약해요, 승압제 넣는 팔을 다시 볼까요?']
  blank: responding ← ['juggling', 'responding', 'whistling', 'camping']
  decoy: a second clipboard
    decoy@0: a second clipboard not responding — do you want a second pressor?
    decoy@1: She's a second clipboard — do you want a second pressor?
    decoy@2: She's not responding a second clipboard a second pressor?
    decoy@3: She's not responding — do you want a second clipboard?

### 뉘앙스 19·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-epi
    cue: '순회간호사 → 마취과 의사: 에피가 여러 번 들어갔는데 혈압이 여전히 낮아요. 내가 본 것을 말하려면?'
    scale:
    - She's doing somewhat better now.
    - Her pressure's still low after the epi.
    - Her pressure is completely gone now.
    answerAt: 1
    why: 본 것보다 좋게도 나쁘게도 말하지 않아요. 무엇이 그대로인지를 말하면 다음 약은 의사가 정해요.
    example: Her pressure's still low after the epi.
    exKo: 에피 후에도 혈압이 아직 낮아요.

### 뉘앙스 19·1 context — B와 다름
지금:
    kind: context
    words:
    - w-refractory
    word: refractory
    ko: 난치성의
    scenes:
    - who: 동료 간호사에게
      icon: handshake2
      en: The doctor said it's refractory, meaning the usual medicine isn't making her better.
      ok: false
      fix: The doctor said it's refractory — get the drip supplies.
    - who: 중환자실 간호사에게
      icon: hospital
      en: Her hypotension was refractory to epi.
      ok: true
    - who: 인계 기록
      icon: board
      en: Refractory shock per the physician; drip started.
      ok: true
    why: 동료 간호사에게는 refractory 한 마디면 돼요. 위기 중의 뜻풀이는 다음 행동을 늦춰요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-refractory
    word: refractory
    ko: 난치성의
    scenes:
    - who: 쇼크 대응 중 동료 간호사에게
      icon: handshake2
      en: The doctor said it's refractory, meaning the usual medicine isn't making her better.
      ok: false
      fix: The doctor said it's refractory — get the drip supplies.
    - who: 중환자실 간호사에게
      icon: hospital
      en: Her hypotension was refractory to epi.
      ok: true
    - who: 인계 기록
      icon: board
      en: Refractory shock per the physician; drip started.
      ok: true
    why: 동료 간호사에게는 refractory 한 마디면 돼요. 위기 중의 뜻풀이는 다음 행동을 늦춰요.

### 뉘앙스 19·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-epi
    who: 마취과 의사에게 · 에피 뒤 상태
    icon: speech
    before:
    - 'She''s '
    - stable enough
    - ' after the epi.'
    options:
    - still hypotensive
    - stable enough
    - in septic shock
    answer: still hypotensive
    notes:
      still hypotensive: 무엇이 나아지지 않았는지 분명해요.
      stable enough: 회복된 것처럼 들려 사실과 다르게 안심시켜요.
      in septic shock: 확인되지 않은 다른 진단을 말해요.
    why: 에피 뒤의 상태는 어떤 지표가 그대로인지로 말해요.
    ko: 에피 후에도 아직 저혈압이에요.

### order 19 — B와 같음
지금:
  ko 다음 단계 준비 돕기 · why 어떤 약을 준비할지 묻고, 정해 준 약의 라인을 채운 뒤, 속도를 되읽고, 수액도 이어 가요. 약과 속도는 의사가 정해요.
  - Do you want an epi or norepi drip set up next? | 다음으로 에피와 노르에피 중 어느 점적을 준비할까요? | 질문
  - Copy, I'm getting a pump and priming that drip now. | 알겠어요, 펌프를 가져와 그 점적 라인을 채울게요. | 준비
  - It's primed — tell me the rate and I'll read it back. | 라인을 채웠어요. 속도를 말씀하시면 되읽을게요. | 복창
  - With the drip running, I'll keep her fluids going alongside. | 점적이 들어가는 동안 수액도 같이 흘려보낼게요. | 수액

## 20. 위기 후 중환자 이송 — seed 바뀜, 전부 실음
- persona: Susan Blake (동료 간호사) · mood worried · 이송을 꼼꼼히 챙김 · 다음 할 일을 묻는다 · role colleague
- tagline: Her pressure's been holding — should I call PACU for a spot?
- brief: 위기 후 중환자실 이송을 안전하게 준비하세요.
- goals: ['안정화 후 중환자실 이송을 준비한다', '이송 중 감시와 응급약을 유지한다']
- keyPhrases: ['She needs ICU-level monitoring after this.', 'Keep the drips running while anesthesia keeps the airway secured.', 'Bring epi and the transport monitor for the trip.']
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline, keyPhrases
  - 옛 persona: 마취간호사 · worried · 이송을 꼼꼼히 챙김 · 준비물을 확인한다
  - 옛 tagline: She's stabilized but fragile, let's set up a safe transfer to the ICU.
  - 옛 keyPhrases: ['She needs ICU-level monitoring after this.', 'Keep the drips running and the airway secured.', 'Bring epi and the transport monitor for the trip.']

### 20.0 (keyPhrase) — B와 다른 필드: why
지금:
  en: She needs ICU-level monitoring after this.
  ko: 이후 중환자실 수준의 감시가 필요해요.
  chunks: She needs / ICU-level monitoring / after this / .
  goal: 1 · tag: 이송 필요 · icon: hospital
  why: 정해진 계획을 동료에게 전하는 말이에요. ICU-level monitoring으로 필요한 감시 수준이 바로 들려요.
  distractorsKo: ['이후 중환자실에도 알레르기를 전해야 해요.', '지금 혈압은 승압제로 버티는 중이에요.']
  blank: monitoring ← ['parking', 'monitoring', 'feeding', 'laundry']
  decoy: ICU-level billing
    decoy@0: ICU-level billing ICU-level monitoring after this.
    decoy@1: She needs ICU-level billing after this.
    decoy@2: She needs ICU-level monitoring ICU-level billing.
검토 B가 본 옛 값:
  en: She needs ICU-level monitoring after this.
  ko: 이후 중환자실 수준의 감시가 필요해요.
  chunks: She needs / ICU-level monitoring / after this / .
  goal: 1 · tag: 이송 필요 · icon: hospital
  why: ICU-level monitoring처럼 필요한 수준을 말해 어디로 가야 하는지 드러내요.
  distractorsKo: ['이후 중환자실에도 알레르기를 전해야 해요.', '지금 혈압은 승압제로 버티는 중이에요.']
  blank: monitoring ← ['parking', 'monitoring', 'feeding', 'laundry']
  decoy: ICU-level billing

### 20.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Keep the drips running while anesthesia keeps the airway secured.
  ko: 마취과가 기도를 지키는 동안 지속 점적을 유지하세요.
  chunks: Keep / the drips running / while anesthesia / keeps the airway secured / .
  goal: 2 · tag: 유지 당부 · icon: lock
  why: while로 두 일이 나란히 이어진다고 말해요. 기도는 마취과가 지키고, 동료는 점적이 끊기지 않게 봐요.
  distractorsKo: ['마취과가 기도를 지키는 사이 점적 펌프의 속도를 읽으세요.', '지속 점적이 걸린 폴대를 침상에 고정하세요.']
  blank: running ← ['running', 'knitted', 'upholstered', 'alphabetized']
  decoy: sings a lullaby
    decoy@0: sings a lullaby the drips running while anesthesia keeps the airway secured.
    decoy@1: Keep sings a lullaby while anesthesia keeps the airway secured.
    decoy@2: Keep the drips running sings a lullaby keeps the airway secured.
    decoy@3: Keep the drips running while anesthesia sings a lullaby.
검토 B가 본 옛 값:
  en: Keep the drips running and the airway secured.
  ko: 지속 점적을 유지하고 기도를 확보한 채로 두세요.
  chunks: Keep the drips running / and the airway / secured / .
  goal: 2 · tag: 유지 당부 · icon: lock
  why: Keep … secured로 옮기는 동안에도 지금 상태가 이어져야 한다고 말해요.
  distractorsKo: ['유지하는 지속 점적의 남은 양을 봐 두세요.', '확보한 기도 튜브의 고정 상태를 봐 두세요.']
  blank: airway ← ['airway', 'locker', 'window', 'curtain']
  decoy: and the blinds

### 20.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Bring epi and the transport monitor for the trip.
  ko: 이송할 때 쓸 에피와 이송용 모니터를 챙겨 오세요.
  chunks: Bring / epi / and the transport monitor / for the trip / .
  goal: 2 · tag: 이송 장비 · icon: stetho
  why: for the trip으로 도착해서가 아니라 가는 길에 쓸 것임을 밝혀요.
  distractorsKo: ['모니터는 떠나기 전에 환자에게 연결하세요.', '이송하는 동안 쓴 약은 그때그때 제게 부르세요.']
  blank: transport ← ['weighing', 'teaching', 'imaging', 'transport']
  decoy: for the locker
    decoy@0: for the locker epi and the transport monitor for the trip.
    decoy@1: Bring for the locker and the transport monitor for the trip.
    decoy@2: Bring epi for the locker for the trip.
    decoy@3: Bring epi and the transport monitor for the locker.

### 20.3 — B와 다른 필드: 없음
지금:
  en: Let's give a full report before we leave.
  ko: 떠나기 전에 상세히 보고합시다.
  chunks: Let's give / a full report / before we leave / .
  goal: 1 · tag: 인계 제안 · icon: speech
  why: before we leave로 보고를 마치는 시점을 출발 전으로 잡아요.
  distractorsKo: ['도착하면 활력을 다시 잽시다.', '떠난 뒤엔 화면을 계속 봅시다.']
  blank: report ← ['tour', 'bill', 'report', 'lecture']
  decoy: a full tour
    decoy@0: a full tour a full report before we leave.
    decoy@1: Let's give a full tour before we leave.
    decoy@2: Let's give a full report a full tour.

### 20.4 — B와 다른 필드: 없음
지금:
  en: Make sure the epi is ready for transport.
  ko: 이송을 위해 에피가 준비됐는지 확인하세요.
  chunks: Make sure / the epi is ready / for transport / .
  goal: 2 · tag: 출발 확인 · icon: check
  why: Make sure … is ready는 챙겼는지만이 아니라 바로 쓸 수 있는지를 봐 달라는 말이에요.
  distractorsKo: ['이송하면서 에피를 쓰면 저를 바로 부르세요.', '남은 에피 개수를 중환자실에 전하세요.']
  blank: transport ← ['painting', 'carpentry', 'transport', 'homework']
  decoy: for the audit
    decoy@0: for the audit the epi is ready for transport.
    decoy@1: Make sure for the audit for transport.
    decoy@2: Make sure the epi is ready for the audit.

### 뉘앙스 20·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-transport
    - w-ready
    cue: '순회간호사 → 마취간호사: 이송 모니터 배터리를 아직 확인하지 못했어요. 준비 상태를 맞게 말하려면?'
    scale:
    - We're still getting set up to go.
    - We're just about all set to go.
    - We're fully ready, let's roll.
    answerAt: 0
    why: 확인이 끝나지 않았으면 아직 준비 중이라고 말해요. 앞당겨 말하면 빠진 채로 출발할 수 있어요.
    example: We're still getting set up to go.
    exKo: 아직 출발 준비를 하는 중이에요.

### 뉘앙스 20·1 context — B와 다름
지금:
    kind: context
    words:
    - w-transport
    word: transport
    ko: 이송
    scenes:
    - who: 보호자에게
      icon: me
      en: We're getting her ready for transport to the ICU.
      ok: true
    - who: 마취간호사에게
      icon: speech
      en: The transport monitor is on.
      ok: true
    - who: 동료 간호사에게
      icon: handshake2
      en: Grab the transport monitor, the small portable screen we use while moving people.
      ok: false
      fix: Grab the transport monitor, please.
    why: transport는 보호자에게도 쓸 수 있어요. 다만 동료에게 이송용 모니터가 무엇인지 풀어 말할 필요는 없어요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-transport
    word: transport
    ko: 이송
    scenes:
    - who: 보호자에게
      icon: me
      en: We're getting her ready for transport to the ICU.
      ok: true
    - who: 마취간호사에게
      icon: speech
      en: The transport monitor is on.
      ok: true
    - who: 이송 직전 동료 간호사에게
      icon: handshake2
      en: Grab the transport monitor, the small portable screen we use while moving people.
      ok: false
      fix: Grab the transport monitor, please.
    why: transport는 보호자에게도 쓸 수 있어요. 다만 동료에게 이송용 모니터가 무엇인지 풀어 말할 필요는 없어요.

### 뉘앙스 20·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-icu
    - w-monitor
    who: 동료 간호사에게 · 이송 준비
    icon: speech
    before:
    - 'In the ICU she''ll '
    - be out of danger
    - .
    options:
    - be out of danger
    - need close monitoring
    - need routine checks
    answer: need close monitoring
    notes:
      be out of danger: 결과를 보장하는 말이에요.
      need close monitoring: 필요한 감시 수준이 분명히 전해져요.
      need routine checks: 평소 수준이면 된다는 뜻이라 감시가 낮게 전해져요.
    why: 어디서 얼마나 지켜봐야 하는지 분명히 말해야 자리와 장비가 맞게 준비돼요.
    ko: 중환자실에서 면밀한 감시가 필요해요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-icu
    - w-monitor
    who: 마취간호사에게 · 이송 전 확인
    icon: speech
    before:
    - 'In the ICU she''ll '
    - be out of danger
    - .
    options:
    - be out of danger
    - need close monitoring
    - need routine checks
    answer: need close monitoring
    notes:
      be out of danger: 결과를 보장하는 말이에요.
      need close monitoring: 필요한 감시 수준이 분명히 전해져요.
      need routine checks: 평소 수준이면 된다는 뜻이라 감시가 낮게 전해져요.
    why: 이송 계획에서는 필요한 감시 수준을 분명하고 정중한 말로 해요.
    ko: 중환자실에서 면밀한 감시가 필요해요.

### order 20 — B와 같음
지금:
  ko 중환자실 이송 준비 순서 · why 회복실이 아니라 중환자실이라고 답하며 연락을 맡기고, 장비를 챙긴 뒤, 침상을 확인하고, 인계하고 떠나요.
  - Anesthesia wants ICU, not PACU — can you call their charge nurse? | 마취과는 회복실이 아니라 중환자실을 원해요. 책임간호사에게 전화해 주시겠어요? | 답
  - While you call, I'll pack the epi and the transport monitor. | 전화하시는 동안 에피와 이송용 모니터를 챙길게요. | 준비
  - Those are packed — did the ICU say the bed's ready? | 그건 다 챙겼어요. 중환자실에서 침상이 준비됐대요? | 확인
  - Good, then give them a full report before we leave. | 좋아요, 그럼 떠나기 전에 상세히 인계해 주세요. | 인계

