# or-esu-grounding — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 126개, 뉘앙스 63문항, order 21장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].

(이 파일은 상황 11~20만 담은 나눔본이다.)

## 11. 단극·양극 선택 — seed 바뀜, 전부 실음
- persona: Amanda Hughes (스크럽테크) · mood neutral · 평소 방식대로 함 · 준비 상황을 알린다 · role colleague
- tagline: I've got the monopolar pencil set up like usual — anything else?
- brief: 집도의가 정한 mono·bipolar 모드를 확인하고 준비하세요.
- goals: ['집도의가 고른 모드를 확인하고 준비한다', '각 모드의 접지 요건을 이해한다']
- keyPhrases: ['Bipolar keeps the current between the tips.', "Monopolar needs a return pad, bipolar doesn't.", 'Near a pacemaker, bipolar is safer.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline, brief, goals
  - 옛 persona: 스크럽테크 · neutral · 기술적 이해가 깊음 · 차이를 설명한다
  - 옛 tagline: For this delicate tissue, let's set up bipolar instead of monopolar.
  - 옛 brief: 조직과 상황에 맞게 mono·bipolar를 선택하세요.
  - 옛 goals: ['조직과 위험도에 맞는 모드를 선택한다', '각 모드의 접지 요건을 이해한다']

### 11.0 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Bipolar keeps the current between the tips.
  ko: 양극은 전류를 양 끝 사이에만 유지합니다.
  chunks: Bipolar keeps / the current / between the tips / .
  goal: 2 · tag: 양극 원리 · icon: gear
  why: keeps ... between the tips는 전류가 새지 않고 두 끝 사이에 머문다는 뜻이에요.
  distractorsKo: ['양극은 집은 조직만 응고시킵니다.', '양극은 주로 섬세한 조직에 쓰는 편입니다.']
  blank: tips ← ['handles', 'hands', 'tips', 'cables']
  decoy: between the lights
    decoy@0: between the lights the current between the tips.
    decoy@1: Bipolar keeps between the lights between the tips.
    decoy@2: Bipolar keeps the current between the lights.
검토 B가 본 옛 값:
  en: Bipolar keeps the current between the tips.
  ko: 양극은 전류를 양 끝 사이에만 유지합니다.
  chunks: Bipolar keeps / the current / between the tips / .
  goal: 2 · tag: 양극 원리 · icon: gear
  why: keeps ... between the tips는 전류가 새지 않고 두 끝 사이에 머문다는 뜻이에요.
  distractorsKo: ['양극은 집은 조직만 응고시킵니다.', '양극은 주로 섬세한 조직에 쓰는 편입니다.']
  blank: tips ← ['walls', 'hands', 'tips', 'rooms']
  decoy: between the lights

### 11.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Monopolar needs a return pad, bipolar doesn't.
  ko: 단극은 접지 패드가 필요하지만 양극은 필요 없습니다.
  chunks: Monopolar needs / a return pad, / bipolar doesn't / .
  goal: 2 · tag: 패드 필요 · icon: check
  why: needs와 doesn't를 쉼표로 맞세워 단극과 양극의 차이를 한 문장에 나란히 놓아요.
  distractorsKo: ['단극은 전류가 몸을 거쳐 패드로 돌아옵니다.', '단극은 펜슬을 쓰지만 양극은 집게를 씁니다.']
  blank: return ← ['heat', 'foam', 'paper', 'return']
  decoy: a heat pad,
    decoy@0: a heat pad, a return pad, bipolar doesn't.
    decoy@1: Monopolar needs a heat pad, bipolar doesn't.
    decoy@2: Monopolar needs a return pad, a heat pad,.

### 11.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Near a pacemaker, bipolar is safer.
  ko: 심박동기 근처에서는 양극이 더 안전합니다.
  chunks: Near a pacemaker, / bipolar / is safer / .
  goal: 1 · tag: 심박동기 · icon: shield
  why: Near a pacemaker가 조건을 문장 앞에 먼저 놓아 어떤 상황의 판단인지 밝히고, safer는 단극보다 낫다는 비교예요.
  distractorsKo: ['심박동기 보유자는 장치 종류가 중요합니다.', 'ICD 근처에서도 양극이 더 안전합니다.']
  blank: safer ← ['safer', 'faster', 'louder', 'slower']
  decoy: is quieter
    decoy@0: is quieter bipolar is safer.
    decoy@1: Near a pacemaker, is quieter is safer.
    decoy@2: Near a pacemaker, bipolar is quieter.

### 11.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: For this delicate tissue, the surgeon wants bipolar set up instead of monopolar.
  ko: 섬세한 조직이라 집도의가 단극 대신 양극을 준비해 달래요.
  chunks: For this delicate tissue, / the surgeon wants / bipolar set up / instead of monopolar / .
  goal: 1 · tag: 모드 선택 · icon: gear
  why: For this delicate tissue가 이유를 앞에서 주고, the surgeon wants가 모드를 정하는 사람이 집도의라는 점을 밝혀요. instead of로 고르지 않을 쪽을 함께 말해, 단극 대신 양극이라는 결정을 한 문장에 담아요.
  distractorsKo: ['신경 가까이라 집도의가 단극 대신 양극을 준비해 달래요.', '섬세한 조직이라 집도의가 단극 대신 양극을 미리 시험해 달래요.']
  blank: delicate ← ['thick', 'delicate', 'dense', 'scarred']
  decoy: instead of suction
    decoy@0: instead of suction the surgeon wants bipolar set up instead of monopolar.
    decoy@1: For this delicate tissue, instead of suction bipolar set up instead of monopolar.
    decoy@2: For this delicate tissue, the surgeon wants instead of suction instead of monopolar.
    decoy@3: For this delicate tissue, the surgeon wants bipolar set up instead of suction.
검토 B가 본 옛 값:
  en: For this delicate tissue, let's set up bipolar instead of monopolar.
  ko: 섬세한 조직이니 단극 대신 양극을 준비합시다.
  chunks: For this delicate tissue, / let's set up / bipolar / instead of monopolar / .
  goal: 1 · tag: 모드 선택 · icon: gear
  why: instead of로 고르지 않을 쪽을 함께 밝혀 단극 대신 양극이라는 선택을 한 문장에 담고, For this delicate tissue가 이유를 앞에서 줘요.
  distractorsKo: ['신경 가까이라 단극 대신 양극을 준비합시다.', '양극을 준비할 자리를 메이요 위에 비웁시다.']
  blank: delicate ← ['thick', 'delicate', 'dense', 'scarred']
  decoy: instead of suction

### 11.4 — B와 다른 필드: 없음
지금:
  en: Bipolar doesn't need a return pad at all.
  ko: 양극은 접지 패드가 아예 필요 없습니다.
  chunks: Bipolar doesn't need / a return pad / at all / .
  goal: 2 · tag: 패드 불필요 · icon: check
  why: at all은 조금도라는 강조예요. 양극은 전류가 집게 끝 사이에서 돌아와서 접지 패드가 필요 없어요.
  distractorsKo: ['양극은 집게 끝 사이로 전류가 흐릅니다.', '양극은 접지 패드 경보도 울리지 않습니다.']
  blank: need ← ['touch', 'hold', 'need', 'wear']
  decoy: a fresh pad
    decoy@0: a fresh pad a return pad at all.
    decoy@1: Bipolar doesn't need a fresh pad at all.
    decoy@2: Bipolar doesn't need a return pad a fresh pad.

### 11.5 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Let's ask the surgeon to choose the mode that fits this tissue.
  ko: 이 조직에 맞는 모드를 집도의에게 골라 달라고 합시다.
  chunks: Let's ask / the surgeon / to choose the mode / that fits this tissue / .
  goal: 1 · tag: 모드 고르기 · icon: gear
  why: Let's ask the surgeon to ...는 모드를 정하는 일을 집도의에게 맡기고 팀이 함께 부탁하자는 제안이에요. that fits this tissue가 mode를 꾸며 기준을 줘요. 어떤 모드인지는 말하지 않고 기준만 말해요.
  distractorsKo: ['이 조직에 맞는 모드를 집도의에게 적어 달라고 합시다.', '단극과 양극 모드는 장비마다 이름이 다릅니다.']
  blank: fits ← ['heals', 'hurts', 'stains', 'fits']
  decoy: this cable
    decoy@0: this cable the surgeon to choose the mode that fits this tissue.
    decoy@1: Let's ask this cable to choose the mode that fits this tissue.
    decoy@2: Let's ask the surgeon this cable that fits this tissue.
    decoy@3: Let's ask the surgeon to choose the mode this cable.
검토 B가 본 옛 값:
  en: Let's choose the mode that fits this tissue.
  ko: 이 조직에 맞는 모드를 고릅시다.
  chunks: Let's choose / the mode / that fits / this tissue / .
  goal: 1 · tag: 모드 고르기 · icon: gear
  why: Let's choose는 같이 정하자는 제안이고, that fits this tissue가 mode를 꾸며 기준을 줘요. 어떤 모드인지는 말하지 않고 기준만 말해요.
  distractorsKo: ['이 조직에 맞는 모드를 적읍시다.', '단극과 양극 모드는 장비마다 다릅니다.']
  blank: fits ← ['heals', 'hurts', 'stains', 'fits']
  decoy: this cable

### 뉘앙스 11·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-bipolar
    - w-monopolar
    - w-delicate
    - w-set
    cue: '순회간호사 → 스크럽테크: 집도의가 양극만 쓰겠다고 방금 말했다. 그 말을 스크럽테크에게 그대로 전한다.'
    scale:
    - Do we have the bipolar forceps ready on the field?
    - Let's set up bipolar for this delicate tissue first.
    - The surgeon wants bipolar only, so no monopolar out.
    answerAt: 2
    why: 양극을 쓸지 단극을 쓸지는 집도의가 정해요. 집도의가 이미 말했다면 '집도의가 이렇게 원한다'는 사실 그대로를 전해야 스크럽테크가 기구를 맞게 준비해요. 준비가 됐는지 묻거나 혼자 제안하는 말은 이미 정해진 결정을 전하는 말이 아니에요.
    example: The surgeon wants bipolar only, so no monopolar out.
    exKo: 집도의가 양극만 원하시니 단극은 꺼내지 마세요.

### 뉘앙스 11·1 context — B와 다름
지금:
    kind: context
    words:
    - w-bipolar
    - w-monopolar
    word: bipolar
    ko: 양극
    scenes:
    - who: 순회간호사 → 스크럽테크
      icon: me
      en: The surgeon wants bipolar set up for this tissue.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: We're using bipolar instead of monopolar, so no return electrode is needed.
      fix: We'll use a tool that keeps the electricity to the small area being treated.
      ok: false
    - who: 수술 기록
      icon: board
      en: Bipolar used for delicate tissue; return pad not required.
      ok: true
    why: 동료끼리는 bipolar, return electrode가 바로 통해요. 환자에게 풀이 없이 말하면 무슨 뜻인지 남지 않아요. 환자에게는 전기를 어디에 쓰는지를 쉬운 말로 전해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-bipolar
    - w-monopolar
    word: bipolar
    ko: 양극
    scenes:
    - who: 순회간호사 → 스크럽테크
      icon: me
      en: Could we set up bipolar for this tissue?
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: We're using bipolar instead of monopolar, so no return electrode is needed.
      fix: We'll use a tool that keeps the electricity to the small area being treated.
      ok: false
    - who: 수술 기록
      icon: board
      en: Bipolar used for delicate tissue; return pad not required.
      ok: true
    why: 동료끼리는 bipolar, return electrode가 바로 통해요. 환자에게 풀이 없이 말하면 무슨 뜻인지 남지 않아요. 환자에게는 전기를 어디에 쓰는지를 쉬운 말로 전해요.

### 뉘앙스 11·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-bipolar
    - w-monopolar
    - w-delicate
    - w-set
    who: 순회간호사 → 스크럽테크 · 양극 준비
    icon: me
    before:
    - ''
    - Monopolar and bipolar are the same, so use whichever is closer.
    - ''
    options:
    - The surgeon wants bipolar set up for this delicate tissue.
    - Monopolar and bipolar are the same, so use whichever is closer.
    - I'll switch the surgeon over to bipolar myself.
    answer: The surgeon wants bipolar set up for this delicate tissue.
    notes:
      The surgeon wants bipolar set up for this delicate tissue.: 집도의가 정한 모드를 스크럽테크에게 그대로 전한다.
      Monopolar and bipolar are the same, so use whichever is closer.: 단극은 접지 패드가 필요하고 전류 경로가 달라 둘은 같지 않다.
      I'll switch the surgeon over to bipolar myself.: 어떤 방식을 쓸지는 집도의가 정한다. 간호사가 대신 바꾸는 것은 역할 밖이다.
    why: 어떤 모드를 쓸지는 집도의가 정해요. 간호사는 그 결정을 그대로 전하고, 스크럽테크는 그에 맞춰 준비해요. 둘이 같다고 하거나 간호사가 대신 바꾸는 것은 맞지 않아요.
    ko: 집도의가 섬세한 조직이라 양극을 준비해 달래요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-bipolar
    - w-monopolar
    - w-delicate
    - w-set
    who: 순회간호사 → 스크럽테크 · 양극 준비
    icon: me
    before:
    - ''
    - Monopolar and bipolar are the same, so use whichever is closer.
    - ''
    options:
    - Could we set up bipolar for this delicate tissue?
    - Monopolar and bipolar are the same, so use whichever is closer.
    - I'll switch the surgeon over to bipolar myself.
    answer: Could we set up bipolar for this delicate tissue?
    notes:
      Could we set up bipolar for this delicate tissue?: 스크럽테크에게 조직에 맞는 양극을 준비하자고 제안한다.
      Monopolar and bipolar are the same, so use whichever is closer.: 단극은 접지 패드가 필요하고 전류 경로가 달라 둘은 같지 않다.
      I'll switch the surgeon over to bipolar myself.: 어떤 방식을 쓸지는 집도의가 정한다. 간호사가 대신 바꾸는 것은 역할 밖이다.
    why: 단극과 양극은 전류가 가는 길이 달라서 상황에 맞게 골라야 해요. 고르는 것은 집도의이고, 간호사와 스크럽은 그에 맞춰 준비해요.
    ko: 섬세한 조직이니 양극을 준비해 주실래요?

### order 11 — B와 다름
지금:
  ko 단극·양극 선택 4문장 순서 · why 조직에 맞는 모드는 집도의에게 골라 달라고 먼저 말하고, 섬세한 조직이라 집도의가 양극을 원한다고 전하고, 양극은 접지 패드가 필요 없다는 점을 알리고, 집도의가 단극으로 바꾸면 패드가 다시 필요하다고 짚어 닫아요.
  - Let's ask the surgeon to choose the mode that fits this tissue. | 이 조직에 맞는 모드를 집도의에게 골라 달라고 합시다 | 선택
  - For this delicate tissue, the surgeon wants bipolar set up instead of monopolar. | 섬세한 조직이라 집도의가 단극 대신 양극을 준비해 달래요 | 결정
  - Bipolar doesn't need a return pad at all. | 양극은 접지 패드가 아예 필요 없습니다 | 이유
  - If the surgeon switches to monopolar, we'd still need a pad. | 집도의가 단극으로 바꾸면 그때는 패드가 필요해요 | 단서
검토 B가 본 옛 order:
  ko 단극·양극 선택 4문장 순서 · why 조직에 맞는 모드를 고르자고 먼저 말하고, 섬세한 조직이라 양극을 정하고, 양극은 접지 패드가 필요 없다는 점을 알리고, 단극으로 바꾸면 패드가 다시 필요하다고 짚어 닫아요.
  - Let's choose the mode that fits this tissue. | 이 조직에 맞는 모드를 고릅시다 | 선택
  - For this delicate tissue, let's set up bipolar instead of monopolar. | 섬세한 조직이니 단극 대신 양극을 준비합시다 | 결정
  - Bipolar doesn't need a return pad at all. | 양극은 접지 패드가 아예 필요 없습니다 | 이유
  - If we switch to monopolar, we'd still need a pad. | 단극으로 바꾸면 그때는 패드가 필요해요 | 단서

## 12. 오류 알람 대응 — seed 바뀜, 전부 실음
- persona: Derek Hall (생체의공 담당자) · mood neutral · 침착하게 원인 추적 · 단계적으로 점검한다 · role colleague
- tagline: Got your page about a pad alarm — what's the unit doing?
- brief: 소작기 오류 알람을 확인하고 원인을 찾으세요.
- goals: ['알람의 의미를 확인한다', '원인을 찾아 해결한 뒤 사용을 재개한다']
- keyPhrases: ['That alarm means the pad contact is poor.', 'Check for a lifted edge or a loose cable.', "Don't reactivate until we clear the fault."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 생체의공 담당자 · neutral · 침착하게 원인 추적 · 단계적으로 점검한다
  - 옛 tagline: The unit's throwing a pad contact alarm, let's find the fault.

### 12.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: That alarm means the pad contact is poor.
  ko: 그 알람은 패드 접촉이 좋지 않다는 뜻입니다.
  chunks: That alarm means / the pad contact / is poor / .
  goal: 1 · tag: 알람 뜻 · icon: bell
  why: That alarm means ...는 소리의 뜻을 풀어 주는 설명 틀이고, poor는 접촉이 부족하다는 상태를 말해요.
  distractorsKo: ['그 알람은 케이블이 빠졌을 수도 있다는 뜻입니다.', '패드 접촉 알람은 장비가 스스로 감지합니다.']
  blank: poor ← ['poor', 'strong', 'wet', 'slow']
  decoy: the drape
    decoy@0: the drape the pad contact is poor.
    decoy@1: That alarm means the drape is poor.
    decoy@2: That alarm means the pad contact the drape.

### 12.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Check for a lifted edge or a loose cable.
  ko: 들뜬 가장자리나 헐거운 케이블이 있는지 확인하세요.
  chunks: Check / for a lifted edge / or / a loose cable / .
  goal: 2 · tag: 원인 찾기 · icon: magnify
  why: Check for a ... or a ...는 확인할 후보를 or로 나열해 하나만 보지 말고 둘 다 보라는 뜻이에요.
  distractorsKo: ['들뜬 가장자리나 헐거운 케이블 쪽으로 불빛을 비추세요.', '알람과 함께 뜨는 메시지를 끝까지 읽으세요.']
  blank: lifted ← ['dirty', 'lifted', 'flat', 'small']
  decoy: a spare cable
    decoy@0: a spare cable for a lifted edge or a loose cable.
    decoy@1: Check a spare cable or a loose cable.
    decoy@2: Check for a lifted edge a spare cable a loose cable.
    decoy@3: Check for a lifted edge or a spare cable.
검토 B가 본 옛 값:
  en: Check for a lifted edge or a loose cable.
  ko: 들뜬 가장자리나 헐거운 케이블이 있는지 확인하세요.
  chunks: Check / for a lifted / edge / or a loose cable / .
  goal: 2 · tag: 원인 찾기 · icon: magnify
  why: Check for a ... or a ...는 확인할 후보를 or로 나열해 하나만 보지 말고 둘 다 보라는 뜻이에요.
  distractorsKo: ['들뜬 가장자리나 헐거운 케이블 쪽으로 불빛을 비추세요.', '알람과 함께 뜨는 메시지를 끝까지 읽으세요.']
  blank: lifted ← ['dirty', 'lifted', 'flat', 'small']
  decoy: or a spare cable

### 12.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Don't reactivate until we clear the fault.
  ko: 결함을 해결할 때까지 재작동하지 마세요.
  chunks: Don't reactivate / until we clear / the fault / .
  goal: 2 · tag: 재작동 금지 · icon: siren
  why: Don't ... until은 할 때까지 하지 마라는 틀로, 조건이 풀리기 전의 금지를 말해요. fault를 해결해야 금지가 풀려요.
  distractorsKo: ['결함을 찾으며 소리를 줄이지 마세요.', '결함을 해결할 때까지 알람 메시지를 지우지 마세요.']
  blank: reactivate ← ['unplug', 'reset', 'reactivate', 'replace']
  decoy: the tray
    decoy@0: the tray until we clear the fault.
    decoy@1: Don't reactivate the tray the fault.
    decoy@2: Don't reactivate until we clear the tray.

### 12.3 — B와 다른 필드: 없음
지금:
  en: The unit's throwing a pad contact alarm, let's find the fault.
  ko: 기기가 패드 접촉 알람을 울리니 결함을 찾읍시다.
  chunks: The unit's throwing / a pad contact alarm, / let's find / the fault / .
  goal: 1 · tag: 결함 찾기 · icon: magnify
  why: throwing은 알람을 던지듯 울린다는 구어 표현이고, let's find the fault가 곧바로 할 일을 같이 하자고 말해요.
  distractorsKo: ['알람을 울리니 결함이 뜬 메시지를 읽읍시다.', '패드 접촉 알람은 소리와 불빛으로 알립니다.']
  blank: throwing ← ['pulling', 'hiding', 'filling', 'throwing']
  decoy: the stool
    decoy@0: the stool a pad contact alarm, let's find the fault.
    decoy@1: The unit's throwing the stool let's find the fault.
    decoy@2: The unit's throwing a pad contact alarm, the stool the fault.
    decoy@3: The unit's throwing a pad contact alarm, let's find the stool.

### 12.4 — B와 다른 필드: 없음
지금:
  en: Once we fix it, we can reactivate safely.
  ko: 고치고 나면 안전하게 다시 작동시킬 수 있습니다.
  chunks: Once we fix it, / we can reactivate / safely / .
  goal: 2 · tag: 재작동 조건 · icon: check
  why: Once we fix it가 조건이 풀리는 순간을 말하고, we can reactivate safely가 그때 허락되는 일이에요. safely가 허락의 이유예요.
  distractorsKo: ['고치고 나면 메시지를 닫을 수 있습니다.', '고치고 나면 원인을 차트에 남길 수 있습니다.']
  blank: safely ← ['safely', 'quickly', 'quietly', 'twice']
  decoy: we can restock
    decoy@0: we can restock we can reactivate safely.
    decoy@1: Once we fix it, we can restock safely.
    decoy@2: Once we fix it, we can reactivate we can restock.

### 12.5 — B와 다른 필드: 없음
지금:
  en: Let's check the cable connection first.
  ko: 먼저 케이블 연결을 확인합시다.
  chunks: Let's check / the cable connection / first / .
  goal: 1 · tag: 케이블 점검 · icon: gear
  why: first가 여러 원인 중 손쉬운 것부터 순서를 정해요. Let's check는 같이 보자는 제안이에요.
  distractorsKo: ['먼저 케이블 연결을 풀어 둡시다.', '케이블은 전용 소켓에만 맞습니다.']
  blank: connection ← ['length', 'connection', 'position', 'color']
  decoy: the cable holder
    decoy@0: the cable holder the cable connection first.
    decoy@1: Let's check the cable holder first.
    decoy@2: Let's check the cable connection the cable holder.

### 뉘앙스 12·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-check
    - w-unit
    - w-alarm
    - w-pad
    cue: '순회간호사 → 생체의공 담당자: 패드 접촉 경보가 울려 소작은 이미 멈춘 상태라 급한 위험은 없다. 담당자에게 시간이 될 때 와서 봐 달라고 청한다.'
    scale:
    - Could you check the unit when you can?
    - The pad alarm is on, can you check it?
    - Alarm's on, cautery held, need you now!
    answerAt: 0
    why: 소작이 이미 멈춰서 위급하지 않을 때는 '시간 되실 때 봐 주시겠어요?'가 담당자에게 맞는 부탁이에요. 급할 때만 '지금 와 주세요'라고 해요. 기기 점검과 수리는 담당자가 하고, 다시 쓸지는 점검 결과와 집도의 판단, 기관 정책에 따라요.
    example: Could you check the unit when you can?
    exKo: 시간 되실 때 기기를 봐 주시겠어요?

### 뉘앙스 12·1 context — B와 같음
지금:
    kind: context
    words:
    - w-fault
    - w-cable
    word: fault
    ko: 결함
    scenes:
    - who: 순회간호사 → 생체의공 담당자
      icon: me
      en: Let's find the fault before we reactivate.
      ok: true
    - who: 수술 기록
      icon: board
      en: Fault traced to loose cable connection; corrected before restart.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: A fault in the return electrode circuit triggered the contact alarm.
      fix: A safety alarm went off, so we paused to fix a connection.
      ok: false
    why: 동료끼리는 fault, circuit 같은 말이 정확해요. 환자에게 풀이 없이 하면 기계가 고장 났다는 말로만 들려 겁이 나요. 환자에게는 무엇을 하는지를 쉬운 말로 전해요.

### 뉘앙스 12·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-fault
    - w-reactivate
    - w-unit
    - w-alarm
    who: 순회간호사 → 생체의공 담당자 · 경보 대응
    icon: me
    before:
    - ''
    - I'll just silence the alarm and carry on.
    - ''
    options:
    - I'll just silence the alarm and carry on.
    - Can you help us find the fault before we reactivate?
    - I'll swap in a spare unit and start right away.
    answer: Can you help us find the fault before we reactivate?
    notes:
      I'll just silence the alarm and carry on.: 경보를 끄면 접촉이 나빠도 알 수 없어 화상 위험이 남는다.
      Can you help us find the fault before we reactivate?: 결함을 찾은 뒤에 다시 쓰자고 해서 경보의 원인을 확인한다.
      I'll swap in a spare unit and start right away.: 기기를 바꿔 바로 시작하겠다는 말이라, 원인이 패드나 케이블이면 그대로 남는다.
    why: 접촉 경보는 패드나 케이블에 문제가 있다는 신호예요. 소리만 끄거나 기기만 바꾸면 원인이 그대로 남아요. 원인을 찾고 해결한 뒤 다시 쓰는 것이 맞아요.
    ko: 다시 쓰기 전에 결함을 같이 찾아 주실래요?

### order 12 — B와 다름
지금:
  ko 오류 알람 대응 4문장 순서 · why 알람이 아직 울린다고 알리고, 결함을 풀기 전에는 다시 켜지 않기로 하고, 원인을 찾은 뒤, 고쳐야 안전하게 다시 켜요.
  - It's still throwing the pad contact alarm. | 아직도 패드 접촉 알람이 울리고 있어요 | 알람
  - Don't reactivate until we clear the fault. | 결함을 해결할 때까지 재작동하지 마세요 | 금지
  - Check for a lifted edge or a loose cable to find it. | 그걸 찾으려면 들뜬 가장자리나 헐거운 케이블을 확인하세요 | 원인
  - Once we fix it, we can reactivate safely. | 고치고 나면 안전하게 다시 작동시킬 수 있어요 | 재개
검토 B가 본 옛 order:
  ko 오류 알람 대응 4문장 순서 · why 알람을 알리고, 결함을 풀기 전에는 다시 켜지 않기로 하고, 원인을 찾은 뒤, 고쳐야 안전하게 다시 켜요.
  - The unit's throwing a pad contact alarm. | 기기가 패드 접촉 알람을 울리고 있어요 | 알람
  - Don't reactivate until we clear the fault. | 결함을 해결할 때까지 재작동하지 마세요 | 금지
  - Check for a lifted edge or a loose cable to find it. | 그걸 찾으려면 들뜬 가장자리나 헐거운 케이블을 확인하세요 | 원인
  - Once we fix it, we can reactivate safely. | 고치고 나면 안전하게 다시 작동시킬 수 있어요 | 재개

## 13. 부착면 피부 준비 — seed 바뀜, 전부 실음
- persona: Nicole Barnes (순회간호사) · mood neutral · 준비를 철저히 함 · 방법을 묻는다 · role colleague
- tagline: There's a lot of hair where the pad goes — how do you want to handle it?
- brief: 체모 제거와 피부 준비로 접지면을 마련하세요.
- goals: ['체모를 제거하고 피부를 청결히 준비한다', '밀착이 잘 되도록 부착면을 마련한다']
- keyPhrases: ["Clip, don't shave, to avoid nicks.", 'Wipe off lotion or moisture first.', 'Good prep means good contact and no burns.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 준비를 철저히 함 · 순서대로 안내한다
  - 옛 tagline: Let's clip the hair and wipe the site so the pad seats well.

### 13.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Clip, don't shave, to avoid nicks.
  ko: 상처를 피하려면 면도가 아니라 클리핑하세요.
  chunks: Clip, / don't shave, / to avoid nicks / .
  goal: 1 · tag: 털 정리 · icon: check
  why: Clip, don't shave는 할 것과 하지 말 것을 쉼표로 나란히 놓아 대비를 만들고, to avoid nicks가 이유예요.
  distractorsKo: ['상처가 없게 클리퍼 날을 갈아 두세요.', '클리퍼는 날이 피부에 바로 닿지 않게 돼 있어요.']
  blank: shave ← ['scrub', 'pluck', 'shave', 'scratch']
  decoy: don't rub,
    decoy@0: don't rub, don't shave, to avoid nicks.
    decoy@1: Clip, don't rub, to avoid nicks.
    decoy@2: Clip, don't shave, don't rub,.

### 13.1 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Wipe off lotion or moisture first.
  ko: 먼저 로션이나 습기를 닦아 내세요.
  chunks: Wipe off / lotion or moisture / first / .
  goal: 1 · tag: 닦아 내기 · icon: check
  why: Wipe off는 표면에 붙은 것을 닦아 떼어 내는 구동사이고, lotion or moisture는 두 가지를 or로 나열해요. first가 순서예요.
  distractorsKo: ['로션이나 습기를 닦을 거즈를 접으세요.', '로션은 접착을 잘 방해해요.']
  blank: moisture ← ['sound', 'metal', 'jewelry', 'moisture']
  decoy: gloves or gowns
    decoy@0: gloves or gowns lotion or moisture first.
    decoy@1: Wipe off gloves or gowns first.
    decoy@2: Wipe off lotion or moisture gloves or gowns.
검토 B가 본 옛 값:
  en: Wipe off lotion or moisture first.
  ko: 먼저 로션이나 습기를 닦아 내세요.
  chunks: Wipe off / lotion or moisture / first / .
  goal: 1 · tag: 닦아 내기 · icon: check
  why: Wipe off는 표면에 붙은 것을 닦아 떼어 내는 구동사이고, lotion or moisture는 두 가지를 or로 나열해요. first가 순서예요.
  distractorsKo: ['로션이나 습기를 닦을 거즈를 접으세요.', '로션은 접착을 잘 방해해요.']
  blank: moisture ← ['sound', 'sugar', 'jewelry', 'moisture']
  decoy: gloves or gowns

### 13.2 (keyPhrase) — B와 다른 필드: ko, distractorsKo, blank
지금:
  en: Good prep means good contact and no burns.
  ko: 피부 준비를 잘하면 접촉이 좋아지고 화상이 없습니다.
  chunks: Good prep / means / good contact / and no burns / .
  goal: 2 · tag: 준비의 결과 · icon: bulb
  why: Good prep means good contact...는 준비가 결과로 이어진다는 등식 꼴이고, good이 두 번 반복돼 준비와 접촉을 짝지어요.
  distractorsKo: ['피부 준비를 잘하면 접촉이 좋아지고 시작이 빠릅니다.', '피부 준비를 잘하면 접촉이 좋아지고 소음이 적습니다.']
  blank: burns ← ['burns', 'gloves', 'leaks', 'noise']
  decoy: and no leaks
    decoy@0: and no leaks means good contact and no burns.
    decoy@1: Good prep and no leaks good contact and no burns.
    decoy@2: Good prep means and no leaks and no burns.
    decoy@3: Good prep means good contact and no leaks.
검토 B가 본 옛 값:
  en: Good prep means good contact and no burns.
  ko: 좋은 소독 준비는 좋은 접촉과 화상 없음을 뜻합니다.
  chunks: Good prep / means / good contact / and no burns / .
  goal: 2 · tag: 준비의 결과 · icon: bulb
  why: Good prep means good contact...는 준비가 결과로 이어진다는 등식 꼴이고, good이 두 번 반복돼 준비와 접촉을 짝지어요.
  distractorsKo: ['좋은 소독 준비는 좋은 접촉과 빠른 시작을 뜻합니다.', '좋은 소독 준비는 좋은 접촉과 적은 소음을 뜻합니다.']
  blank: burns ← ['burns', 'delays', 'leaks', 'noise']
  decoy: and no leaks

### 13.3 — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's clip the hair and wipe the site so the pad seats well.
  ko: 패드가 잘 안착하도록 체모를 짧게 자르고 부위를 닦읍시다.
  chunks: Let's clip the hair / and wipe the site / so the pad / seats well / .
  goal: 1 · tag: 털·피부 준비 · icon: check
  why: clip과 wipe 두 동작을 and로 이어 순서대로 하자고 하고, so the pad seats well이 둘을 하는 목적이에요.
  distractorsKo: ['패드가 잘 안착하도록 체모를 자를 곳을 정합시다.', '체모를 자르고 부위를 닦을 클리퍼와 거즈를 챙깁시다.']
  blank: wipe ← ['scrub', 'wipe', 'name', 'wrap']
  decoy: and count the site
    decoy@0: and count the site and wipe the site so the pad seats well.
    decoy@1: Let's clip the hair and count the site so the pad seats well.
    decoy@2: Let's clip the hair and wipe the site and count the site seats well.
    decoy@3: Let's clip the hair and wipe the site so the pad and count the site.
검토 B가 본 옛 값:
  en: Let's clip the hair and wipe the site so the pad seats well.
  ko: 패드가 잘 안착하도록 체모를 깎고 부위를 닦읍시다.
  chunks: Let's clip the hair / and wipe the site / so the pad / seats well / .
  goal: 1 · tag: 털·피부 준비 · icon: check
  why: clip과 wipe 두 동작을 and로 이어 순서대로 하자고 하고, so the pad seats well이 둘을 하는 목적이에요.
  distractorsKo: ['패드가 잘 안착하도록 체모를 깎을 곳을 정합시다.', '체모를 깎고 부위를 닦을 클리퍼와 거즈를 챙깁시다.']
  blank: wipe ← ['scrub', 'wipe', 'name', 'wrap']
  decoy: and count the site

### 13.4 — B와 다른 필드: chunks, decoy
지금:
  en: A clean, dry site helps the pad seat evenly.
  ko: 깨끗하고 마른 부위는 패드가 고르게 안착하도록 돕습니다.
  chunks: A clean, dry site / helps / the pad / seat evenly / .
  goal: 2 · tag: 깨끗·건조 · icon: check
  why: A clean, dry site가 주어이고 helps the pad seat evenly가 도움이 되는 결과예요. helps라서 이것이 유일한 조건은 아니에요.
  distractorsKo: ['깨끗하고 마른 부위는 패드가 오래 붙어 있도록 돕습니다.', '깨끗하고 마른 부위는 소음이 덜 나도록 돕습니다.']
  blank: dry ← ['warm', 'soft', 'dry', 'pale']
  decoy: the hand
    decoy@0: the hand helps the pad seat evenly.
    decoy@1: A clean, dry site the hand the pad seat evenly.
    decoy@2: A clean, dry site helps the hand seat evenly.
    decoy@3: A clean, dry site helps the pad the hand.
검토 B가 본 옛 값:
  en: A clean, dry site helps the pad seat evenly.
  ko: 깨끗하고 마른 부위는 패드가 고르게 안착하도록 돕습니다.
  chunks: A clean, dry / site / helps the pad / seat evenly / .
  goal: 2 · tag: 깨끗·건조 · icon: check
  why: A clean, dry site가 주어이고 helps the pad seat evenly가 도움이 되는 결과예요. helps라서 이것이 유일한 조건은 아니에요.
  distractorsKo: ['깨끗하고 마른 부위는 패드가 오래 붙어 있도록 돕습니다.', '깨끗하고 마른 부위는 소음이 덜 나도록 돕습니다.']
  blank: dry ← ['warm', 'soft', 'dry', 'pale']
  decoy: hand

### 13.5 — B와 다른 필드: chunks, decoy, distractorsKo
지금:
  en: Let's check the skin is ready before we apply it.
  ko: 부착하기 전에 피부가 준비됐는지 확인합시다.
  chunks: Let's check / the skin is ready / before / we apply it / .
  goal: 2 · tag: 붙이기 전 확인 · icon: check
  why: before we apply it가 확인을 마쳐야 하는 때를 못 박고, skin is ready는 준비가 끝난 상태를 말해요.
  distractorsKo: ['피부 준비는 붙이기 전에 미리 끝냅니다.', '붙일 쪽 피부에 미리 표시를 해 둡시다.']
  blank: ready ← ['red', 'tight', 'new', 'ready']
  decoy: we clean it
    decoy@0: we clean it the skin is ready before we apply it.
    decoy@1: Let's check we clean it before we apply it.
    decoy@2: Let's check the skin is ready we clean it we apply it.
    decoy@3: Let's check the skin is ready before we clean it.
검토 B가 본 옛 값:
  en: Let's check the skin is ready before we apply it.
  ko: 부착하기 전에 피부가 준비됐는지 확인합시다.
  chunks: Let's check / the skin is ready / before we apply / it / .
  goal: 2 · tag: 붙이기 전 확인 · icon: check
  why: before we apply it가 확인을 마쳐야 하는 때를 못 박고, skin is ready는 준비가 끝난 상태를 말해요.
  distractorsKo: ['피부 준비는 붙이기 전에 미리 끝냅니다.', '준비가 끝난 피부에 한 번에 부착합시다.']
  blank: ready ← ['red', 'tight', 'new', 'ready']
  decoy: before we clean it

### 뉘앙스 13·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-clip
    - w-hair
    - w-wipe
    - w-shave
    cue: '순회간호사 → 순회간호사: 패드를 붙일 자리에 털이 있다. 동료에게 털을 어떻게 처리할지 방법을 제안한다.'
    scale:
    - Should we trim the hair first?
    - Let's clip the hair and wipe the site.
    - Shave it down and we're done with it.
    answerAt: 1
    why: 패드 자리의 털은 밀착을 방해해서 처리하되, 면도날은 피부에 작은 상처를 낼 수 있어 클리퍼로 깎는 것이 일반적인 방법이에요. 방법(clip)과 다음 단계(닦기)까지 짚는 말이 가장 도움이 돼요. 실제 방법은 기관 정책을 따라요.
    example: Let's clip the hair and wipe the site.
    exKo: 털을 깎고 부위를 닦아요.

### 뉘앙스 13·1 context — B와 같음
지금:
    kind: context
    words:
    - w-hair
    - w-clip
    word: hair
    ko: 체모
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: We'll remove hair at the return electrode site so the adhesive achieves full skin contact.
      fix: We'll trim a little hair where the pad goes so it sticks well.
      ok: false
    - who: 순회간호사 → 순회간호사
      icon: me
      en: Let's clip the hair and wipe the site first.
      ok: true
    - who: 수술 기록
      icon: board
      en: Hair clipped at pad site; skin cleaned and dry.
      ok: true
    why: 동료끼리는 정확한 임상어가 빨라요. 환자에게 풀이 없이 하면 무슨 뜻인지 남지 않아요. 환자에게는 무엇을 하고 왜 하는지만 쉬운 말로 전해요.

### 뉘앙스 13·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-clip
    - w-hair
    - w-wipe
    - w-seat
    - w-shave
    who: 순회간호사 → 순회간호사 · 부착면 준비
    icon: me
    before:
    - ''
    - Shave it down with a razor, the closer the better.
    - ''
    options:
    - Shave it down with a razor, the closer the better.
    - Put lotion on first so the pad slides into place.
    - Let's clip the hair and wipe the site so the pad seats well.
    answer: Let's clip the hair and wipe the site so the pad seats well.
    notes:
      Shave it down with a razor, the closer the better.: 면도날은 피부에 작은 상처를 낼 수 있어서 일반적으로 클리퍼로 짧게 자른다.
      Put lotion on first so the pad slides into place.: 로션이나 습기는 패드의 밀착을 방해한다.
      Let's clip the hair and wipe the site so the pad seats well.: 클리퍼로 짧게 자르고 닦아서 패드가 안착하게 하자는 방법이다.
    why: 털은 클리퍼로 짧게 자르고 부위를 닦아 마른 피부에 패드를 붙여요. 면도날로 상처를 내거나 로션을 바르면 접촉이 나빠져요. 방법은 기관 정책을 따라요.
    ko: 털을 짧게 자르고 부위를 닦아서 패드가 잘 붙게 해요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-clip
    - w-hair
    - w-wipe
    - w-seat
    - w-shave
    who: 순회간호사 → 순회간호사 · 부착면 준비
    icon: me
    before:
    - ''
    - Shave it down with a razor, the closer the better.
    - ''
    options:
    - Shave it down with a razor, the closer the better.
    - Put lotion on first so the pad slides into place.
    - Let's clip the hair and wipe the site so the pad seats well.
    answer: Let's clip the hair and wipe the site so the pad seats well.
    notes:
      Shave it down with a razor, the closer the better.: 면도날은 피부에 작은 상처를 낼 수 있어서 일반적으로 클리퍼로 깎는다.
      Put lotion on first so the pad slides into place.: 로션이나 습기는 패드의 밀착을 방해한다.
      Let's clip the hair and wipe the site so the pad seats well.: 클리퍼로 깎고 닦아서 패드가 안착하게 하자는 방법이다.
    why: 털은 클리퍼로 깎고 부위를 닦아 마른 피부에 패드를 붙여요. 면도날로 상처를 내거나 로션을 바르면 접촉이 나빠져요. 방법은 기관 정책을 따라요.
    ko: 털을 깎고 부위를 닦아서 패드가 잘 붙게 해요

### order 13 — B와 다름
지금:
  ko 부착면 피부 준비 4문장 순서 · why 털을 먼저 깎고, 로션과 습기를 닦아 낸 뒤, 피부가 준비됐는지 확인하고, 좋은 준비가 좋은 접촉으로 이어진다고 닫아요.
  - Clip, don't shave, to avoid nicks. | 상처를 피하려면 면도 말고 클리핑하세요 | 털
  - After that, wipe off lotion or moisture. | 그다음 로션이나 습기를 닦아 내세요 | 닦기
  - Check that the skin is clean and dry before we apply the pad. | 패드를 붙이기 전에 피부가 깨끗하고 마른지 확인하세요 | 확인
  - Good prep means good contact and no burns. | 피부 준비를 잘하면 접촉이 좋아지고 화상이 없어요 | 결과
검토 B가 본 옛 order:
  ko 부착면 피부 준비 4문장 순서 · why 털을 먼저 깎고, 로션과 습기를 닦아 낸 뒤, 피부가 준비됐는지 확인하고, 좋은 준비가 좋은 접촉으로 이어진다고 닫아요.
  - Clip, don't shave, to avoid nicks. | 상처를 피하려면 면도 말고 클리핑하세요 | 털
  - After that, wipe off lotion or moisture. | 그다음 로션이나 습기를 닦아 내세요 | 닦기
  - Check that the skin is clean and dry before we apply the pad. | 패드를 붙이기 전에 피부가 깨끗하고 마른지 확인하세요 | 확인
  - Good prep means good contact and no burns. | 좋은 준비는 좋은 접촉과 화상 없음을 뜻해요 | 결과

## 14. 이동 후 접촉 재확인 — seed 바뀜, 전부 실음
- persona: Patrick Owens (순회간호사) · mood neutral · 진행을 서두름 · 진행을 묻는다 · role colleague
- tagline: He's turned and secured — what do you want to do next?
- brief: 환자 이동 후 접지 패드 접촉을 재확인하세요.
- goals: ['체위 변경 후 패드 접촉을 다시 확인한다', '들뜬 경우 눌러 붙이지 않고 교체한다']
- keyPhrases: ['After repositioning, always recheck the pad.', 'Feel for any edge that lifted during the move.', 'If it shifted, we replace it, not press it back.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 빠짐없이 확인함 · 체크리스트처럼 말한다
  - 옛 tagline: We repositioned him, so let's re-check the pad hasn't shifted or lifted.

### 14.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: After repositioning, always recheck the pad.
  ko: 체위를 바꾼 뒤에는 항상 패드를 다시 확인하세요.
  chunks: After repositioning, / always recheck / the pad / .
  goal: 1 · tag: 체위 후 확인 · icon: redo
  why: After repositioning이 때를 앞에 놓은 부사구이고 always가 예외 없이를 강조해요. re-가 이미 한 번 한 것을 다시라는 뜻이에요.
  distractorsKo: ['체위를 바꿀 때 패드가 눌리지 않게 받쳐 주세요.', '체위를 바꾼 뒤에는 패드가 자주 밀려요.']
  blank: recheck ← ['recheck', 'relabel', 'resize', 'restock']
  decoy: the light
    decoy@0: the light always recheck the pad.
    decoy@1: After repositioning, the light the pad.
    decoy@2: After repositioning, always recheck the light.

### 14.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Feel for any edge that lifted during the move.
  ko: 옮기는 동안 들뜬 가장자리가 없는지 느껴 보세요.
  chunks: Feel / for any edge / that lifted / during the move / .
  goal: 1 · tag: 들뜸 확인 · icon: magnify
  why: Feel for는 손으로 더듬어 찾는 감각 동사이고, that lifted during the move가 어떤 가장자리인지 때와 함께 좁혀요.
  distractorsKo: ['느껴 볼 가장자리 위의 담요를 먼저 걷으세요.', '옮기는 동안 선이 당겨지니 조심하세요.']
  blank: lifted ← ['cooled', 'lifted', 'faded', 'shrank']
  decoy: during the prep
    decoy@0: during the prep for any edge that lifted during the move.
    decoy@1: Feel during the prep that lifted during the move.
    decoy@2: Feel for any edge during the prep during the move.
    decoy@3: Feel for any edge that lifted during the prep.

### 14.2 (keyPhrase) — B와 다른 필드: ko, chunks, distractorsKo
지금:
  en: If it shifted, we replace it, not press it back.
  ko: 밀렸다면 눌러 붙이지 말고 교체하세요.
  chunks: If it shifted, / we replace it, / not / press it back / .
  goal: 2 · tag: 교체 원칙 · icon: redo
  why: If it shifted로 조건을 먼저 말하고, replace it과 not press it back을 나란히 놓아 할 일과 하지 말 일을 대비해요.
  distractorsKo: ['밀렸다면 당기지 말고 교체하세요.', '들뜬 부분은 접착력이 이미 약해요.']
  blank: replace ← ['weigh', 'count', 'replace', 'name']
  decoy: If it's sealed,
    decoy@0: If it's sealed, we replace it, not press it back.
    decoy@1: If it shifted, If it's sealed, not press it back.
    decoy@2: If it shifted, we replace it, If it's sealed, press it back.
    decoy@3: If it shifted, we replace it, not If it's sealed,.
검토 B가 본 옛 값:
  en: If it shifted, we replace it, not press it back.
  ko: 들떴다면 눌러 붙이지 말고 교체하세요.
  chunks: If it shifted, / we replace it, / not press it / back / .
  goal: 2 · tag: 교체 원칙 · icon: redo
  why: If it shifted로 조건을 먼저 말하고, replace it과 not press it back을 나란히 놓아 할 일과 하지 말 일을 대비해요.
  distractorsKo: ['들떴다면 당기지 말고 교체하세요.', '들뜬 부분은 접착력이 이미 약해요.']
  blank: replace ← ['weigh', 'count', 'replace', 'name']
  decoy: If it's sealed,

### 14.3 — B와 다른 필드: 없음
지금:
  en: We repositioned him, so let's recheck the pad hasn't shifted.
  ko: 체위를 바꿨으니 패드가 밀리지 않았는지 다시 확인합시다.
  chunks: We repositioned him, / so let's recheck / the pad / hasn't shifted / .
  goal: 1 · tag: 이동 후 점검 · icon: redo
  why: We repositioned him이 이유가 되는 사실이고 so let's recheck가 그 결과로 할 일이에요. hasn't shifted는 지금까지 이어지는 상태를 확인하는 현재완료예요.
  distractorsKo: ['체위를 바꿨으니 패드가 밀렸는지 볼 조명을 켭시다.', '체위를 바꾼 몸은 전선이 밑에 깔리기 쉽습니다.']
  blank: shifted ← ['dried', 'expired', 'faded', 'shifted']
  decoy: the bed rail
    decoy@0: the bed rail so let's recheck the pad hasn't shifted.
    decoy@1: We repositioned him, the bed rail the pad hasn't shifted.
    decoy@2: We repositioned him, so let's recheck the bed rail hasn't shifted.
    decoy@3: We repositioned him, so let's recheck the pad the bed rail.

### 14.4 — B와 다른 필드: distractorsKo, blank
지금:
  en: Don't press a lifted pad back down, replace it.
  ko: 들뜬 패드를 눌러 붙이지 말고 교체하세요.
  chunks: Don't press / a lifted pad / back down, / replace it / .
  goal: 2 · tag: 눌러 붙임 금지 · icon: cross
  why: 쉼표 뒤 replace it이 하지 말 일을 대신할 올바른 행동이고, press back down은 이미 들뜬 패드를 다시 눌러 붙이는 동작이에요.
  distractorsKo: ['패드 접착면에는 젤이 발라져 있습니다.', '들뜬 패드를 떼고 살갗 상태를 보세요.']
  blank: lifted ← ['lifted', 'square', 'dark', 'plastic']
  decoy: the drape
    decoy@0: the drape a lifted pad back down, replace it.
    decoy@1: Don't press the drape back down, replace it.
    decoy@2: Don't press a lifted pad the drape replace it.
    decoy@3: Don't press a lifted pad back down, the drape.
검토 B가 본 옛 값:
  en: Don't press a lifted pad back down, replace it.
  ko: 들뜬 패드를 눌러 붙이지 말고 교체하세요.
  chunks: Don't press / a lifted pad / back down, / replace it / .
  goal: 2 · tag: 눌러 붙임 금지 · icon: cross
  why: 쉼표 뒤 replace it이 하지 말 일을 대신할 올바른 행동이고, press back down은 이미 들뜬 패드를 다시 눌러 붙이는 동작이에요.
  distractorsKo: ['새로 붙인 패드는 가장자리까지 쓸어 주세요.', '들뜬 패드를 떼고 살갗 상태를 보세요.']
  blank: lifted ← ['lifted', 'heavy', 'dark', 'round']
  decoy: the drape

### 14.5 — B와 다른 필드: distractorsKo
지금:
  en: Let's recheck contact after every move.
  ko: 옮길 때마다 접촉을 다시 확인합시다.
  chunks: Let's recheck / contact / after every move / .
  goal: 1 · tag: 매번 재확인 · icon: redo
  why: after every move가 기준 시점을 매번으로 정해요. recheck의 re-가 이미 한 번 본 것을 또 본다는 뜻이에요.
  distractorsKo: ['다시 확인할 자리 가까이로 조명을 옮깁시다.', '옮기고 나면 접촉이 달라집니다.']
  blank: after ← ['despite', 'after', 'beneath', 'beyond']
  decoy: the count
    decoy@0: the count contact after every move.
    decoy@1: Let's recheck the count after every move.
    decoy@2: Let's recheck contact the count.
검토 B가 본 옛 값:
  en: Let's recheck contact after every move.
  ko: 옮길 때마다 접촉을 다시 확인합시다.
  chunks: Let's recheck / contact / after every move / .
  goal: 1 · tag: 매번 재확인 · icon: redo
  why: after every move가 기준 시점을 매번으로 정해요. recheck의 re-가 이미 한 번 본 것을 또 본다는 뜻이에요.
  distractorsKo: ['옮길 때마다 다시 확인한 시각을 적읍시다.', '옮기고 나면 접촉이 달라집니다.']
  blank: after ← ['despite', 'after', 'beneath', 'beyond']
  decoy: the count

### 뉘앙스 14·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-reposition
    - w-recheck
    - w-pad
    - w-move
    cue: '순회간호사 → 순회간호사: 체위를 바꾼 직후라 팀이 바로 다음 단계로 넘어가려 한다. 패드가 밀렸을 수 있으니 넘어가기 전에 다시 확인하자고 분명히 말한다.'
    scale:
    - Did the pad stay put after that move?
    - Maybe recheck the pad if there's time?
    - Hold on, recheck the pad before we go on.
    answerAt: 2
    why: 체위를 바꾸면 패드가 밀리거나 들뜰 수 있어요. 팀이 이미 다음으로 넘어가려 할 때는 궁금해하는 말보다 '넘어가기 전에 확인하자'가 분명해요. 확인을 일의 순서 안에 넣어 말하는 거예요.
    example: Hold on, recheck the pad before we go on.
    exKo: 잠깐만요, 넘어가기 전에 패드를 다시 확인해요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-reposition
    - w-recheck
    - w-pad
    - w-move
    cue: '순회간호사 → 순회간호사: 체위를 바꾼 직후라 팀이 바로 다음 단계로 넘어가려 한다. 패드가 밀렸을 수 있으니 넘어가기 전에 다시 확인하자고 분명히 말한다.'
    scale:
    - Did the pad stay put after that move?
    - Let's recheck the pad after that move.
    - Hold on, recheck the pad before we go on.
    answerAt: 2
    why: 체위를 바꾸면 패드가 밀리거나 들뜰 수 있어요. 팀이 이미 다음으로 넘어가려 할 때는 궁금해하는 말보다 '넘어가기 전에 확인하자'가 분명해요. 확인을 일의 순서 안에 넣어 말하는 거예요.
    example: Hold on, recheck the pad before we go on.
    exKo: 잠깐만요, 넘어가기 전에 패드를 다시 확인해요.

### 뉘앙스 14·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pad
    - w-recheck
    word: pad
    ko: 패드
    scenes:
    - who: 순회간호사 → 순회간호사
      icon: me
      en: Let's recheck the pad after we reposition him.
      ok: true
    - who: 수술 중 집도의에게
      icon: me
      en: Excuse me, in light of the recent repositioning, might it be worthwhile to consider whether the pad has possibly shifted?
      fix: We moved him. I'm rechecking the pad before you continue.
      ok: false
    - who: 수술 기록
      icon: board
      en: Return pad rechecked after repositioning; contact intact.
      ok: true
    why: 집도의에게 지금 필요한 것은 무엇을 하고 있는지와 계속해도 되는지예요. 돌려서 길게 말하면 집도의가 어떻게 해야 할지 알기 어려워요.

### 뉘앙스 14·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-shift
    - w-lift
    - w-press
    - w-replace
    - w-pad
    who: 순회간호사 → 순회간호사 · 체위 변경 뒤
    icon: me
    before:
    - ''
    - If it lifted, just press it back down and keep going.
    - ''
    options:
    - If it lifted, let's replace it, not press it back.
    - If it lifted, just press it back down and keep going.
    - The pad was fine before, so it can't have shifted.
    answer: If it lifted, let's replace it, not press it back.
    notes:
      If it lifted, let's replace it, not press it back.: 들뜬 패드는 접착력이 약해져서 교체하는 것이 맞다.
      If it lifted, just press it back down and keep going.: 한 번 들뜬 패드를 눌러 붙이면 접착이 약해 다시 들뜨기 쉽다.
      The pad was fine before, so it can't have shifted.: 이전에 괜찮았다는 것은 지금의 접촉을 보장하지 않는다.
    why: 체위를 바꾼 뒤에는 이전 상태가 아니라 지금의 접촉을 확인해요. 들떴다면 눌러 붙이지 말고 교체해요. 교체 방법은 제조사 설명과 기관 지침을 따라요.
    ko: 들떴다면 눌러 붙이지 말고 교체해요

### order 14 — B와 다름
지금:
  ko 이동 후 접촉 재확인 4문장 순서 · why 체위를 바꿨으니 다시 확인하자고 하고, 들뜬 가장자리를 손으로 찾고, 들떴으면 교체하고, 옮길 때마다 되풀이하자고 닫아요.
  - Now that he's turned, let's recheck the pad hasn't shifted. | 돌려 눕혔으니 패드가 밀리지 않았는지 다시 확인합시다 | 재확인
  - Feel for any edge that lifted during the move. | 옮기는 동안 들뜬 가장자리가 없는지 느껴 보세요 | 촉감
  - If you find one, we replace the pad, not press it back. | 그런 곳이 있으면 패드를 눌러 붙이지 말고 교체하세요 | 교체
  - Let's recheck contact again after every move. | 옮길 때마다 접촉을 또 확인합시다 | 반복
검토 B가 본 옛 order:
  ko 이동 후 접촉 재확인 4문장 순서 · why 체위를 바꿨으니 다시 확인하자고 하고, 들뜬 가장자리를 손으로 찾고, 들떴으면 교체하고, 옮길 때마다 되풀이하자고 닫아요.
  - We repositioned him, so let's recheck the pad hasn't shifted. | 체위를 바꿨으니 패드가 밀리지 않았는지 다시 확인합시다 | 재확인
  - Feel for any edge that lifted during the move. | 옮기는 동안 들뜬 가장자리가 없는지 느껴 보세요 | 촉감
  - If you find one, we replace the pad, not press it back. | 그런 곳이 있으면 패드를 눌러 붙이지 말고 교체하세요 | 교체
  - Let's recheck contact again after every move. | 옮길 때마다 접촉을 또 확인합시다 | 반복

## 15. 접지 부위 화상 발견 — seed 바뀜, 전부 실음
- persona: Karen Wells (선임 순회간호사) · mood worried · 책임감 강함 · 확인을 부탁한다 · role colleague
- tagline: I pulled the old pad off so we can put a new one on — can you take a look?
- brief: 접지 부위 화상을 발견하면 즉시 대응하세요.
- goals: ['화상을 확인하고 소작을 중단한다', '상처 처치를 요청하고 사건을 보고한다']
- keyPhrases: ['I see a burn where the pad was seated.', 'Stop cautery and notify the surgeon and anesthesia.', 'We need photos, wound care, and an incident report.']
- 바뀐 seed 필드: persona.speakingStyle, tagline, goals
  - 옛 persona: 선임 순회간호사 · worried · 책임감 강함 · 상황을 명확히 보고한다
  - 옛 tagline: There's a burn under the grounding pad, stop and let's get this documented.
  - 옛 goals: ['화상을 확인하고 소작을 중단한다', '상처를 관리하고 사건을 보고한다']

### 15.0 (keyPhrase) — B와 다른 필드: blank
지금:
  en: I see a burn where the pad was seated.
  ko: 패드가 있던 자리에 화상이 보입니다.
  chunks: I see / a burn / where the pad / was seated / .
  goal: 1 · tag: 화상 발견 · icon: siren
  why: I see a burn에서 see가 눈으로 확인한 사실을 말하고, where the pad was seated가 어디인지 장소를 붙여요. 보이는 대로 사실만 말하는 보고예요.
  distractorsKo: ['패드 가장자리에 화상이 보입니다.', '패드가 있던 자리에 물집이 보입니다.']
  blank: burn ← ['wire', 'gel', 'burn', 'tab']
  decoy: where the pad was torn
    decoy@0: where the pad was torn a burn where the pad was seated.
    decoy@1: I see where the pad was torn where the pad was seated.
    decoy@2: I see a burn where the pad was torn was seated.
    decoy@3: I see a burn where the pad where the pad was torn.
검토 B가 본 옛 값:
  en: I see a burn where the pad was seated.
  ko: 패드가 있던 자리에 화상이 보입니다.
  chunks: I see / a burn / where the pad / was seated / .
  goal: 1 · tag: 화상 발견 · icon: siren
  why: I see a burn에서 see가 눈으로 확인한 사실을 말하고, where the pad was seated가 어디인지 장소를 붙여요. 보이는 대로 사실만 말하는 보고예요.
  distractorsKo: ['패드 가장자리에 화상이 보입니다.', '패드가 있던 자리에 물집이 보입니다.']
  blank: burn ← ['logo', 'spoon', 'burn', 'ticket']
  decoy: where the pad was torn

### 15.1 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Stop cautery and notify the surgeon and anesthesia.
  ko: 소작을 멈추고 집도의와 마취과에 알리세요.
  chunks: Stop cautery / and notify / the surgeon / and anesthesia / .
  goal: 1 · tag: 멈추고 알리기 · icon: siren
  why: Stop과 notify 두 동사를 and로 이어, 먼저 멈추고 바로 알리는 순서를 한 문장에 담아요. 알릴 대상은 둘이라 and로 나란히 말해요.
  distractorsKo: ['화상은 붙였던 곳에서 가장 잘 생깁니다.', '멈추고 알렸으면 쓰던 기기는 따로 빼 놓으세요.']
  blank: Stop ← ['Wrap', 'Fold', 'Sort', 'Stop']
  decoy: the whole team
    decoy@0: the whole team and notify the surgeon and anesthesia.
    decoy@1: Stop cautery the whole team the surgeon and anesthesia.
    decoy@2: Stop cautery and notify the whole team and anesthesia.
    decoy@3: Stop cautery and notify the surgeon the whole team.
검토 B가 본 옛 값:
  en: Stop cautery and notify the surgeon and anesthesia.
  ko: 소작을 멈추고 집도의와 마취과에 알리세요.
  chunks: Stop cautery / and notify / the surgeon / and anesthesia / .
  goal: 1 · tag: 멈추고 알리기 · icon: siren
  why: Stop과 notify 두 동사를 and로 이어, 먼저 멈추고 바로 알리는 순서를 한 문장에 담아요. 알릴 대상은 둘이라 and로 나란히 말해요.
  distractorsKo: ['화상은 붙였던 곳에서 가장 잘 생깁니다.', '멈추고 알렸으면 쓰던 기기는 따로 빼 놓으세요.']
  blank: Stop ← ['Greet', 'Weigh', 'Name', 'Stop']
  decoy: the whole team

### 15.2 (keyPhrase) — B와 다른 필드: chunks, decoy, blank
지금:
  en: We need photos, wound care, and an incident report.
  ko: 사진, 상처 관리, 사건 보고서가 필요합니다.
  chunks: We need / photos, / wound care, / and an incident report / .
  goal: 2 · tag: 사후 필요 · icon: pencil
  why: We need 뒤에 세 가지를 나열해 곧 필요한 일을 한꺼번에 알려요. 처치는 의사의 판단을 따르고 사진·기록은 기관 절차를 따라요.
  distractorsKo: ['화상 사진은 기관 절차에 따라 찍습니다.', '사건 보고서에 적은 장비는 점검을 받습니다.']
  blank: photos ← ['photos', 'pagers', 'bands', 'badges']
  decoy: and an incident invoice
    decoy@0: and an incident invoice photos, wound care, and an incident report.
    decoy@1: We need and an incident invoice wound care, and an incident report.
    decoy@2: We need photos, and an incident invoice and an incident report.
    decoy@3: We need photos, wound care, and an incident invoice.
검토 B가 본 옛 값:
  en: We need photos, wound care, and an incident report.
  ko: 사진, 상처 관리, 사건 보고서가 필요합니다.
  chunks: We need photos, / wound care, / and an incident / report / .
  goal: 2 · tag: 사후 필요 · icon: pencil
  why: We need 뒤에 세 가지를 나열해 곧 필요한 일을 한꺼번에 알려요. 처치는 의사의 판단을 따르고 사진·기록은 기관 절차를 따라요.
  distractorsKo: ['화상 사진은 기관 절차에 따라 찍습니다.', '사건 보고서에 적은 장비는 점검을 받습니다.']
  blank: photos ← ['photos', 'pagers', 'stamps', 'badges']
  decoy: invoice

### 15.3 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: There's a burn at the pad site, let's stop right now.
  ko: 패드 자리에 화상이 있으니 지금 바로 멈춥시다.
  chunks: There's a burn / at the pad site, / let's stop / right now / .
  goal: 1 · tag: 즉시 중단 · icon: siren
  why: There's a burn at the pad site로 패드를 뗀 자리에서 본 사실을 먼저 말하고 let's stop right now로 곧바로 멈추자고 해요. right now가 지연 없이 바로라는 뜻이에요.
  distractorsKo: ['패드 자리에 화상이 넓으니 지금 바로 멈춥시다.', '전기 화상은 겉보다 속이 깊을 수 있습니다.']
  blank: burn ← ['leak', 'burn', 'spill', 'tear']
  decoy: at the drape edge,
    decoy@0: at the drape edge, at the pad site, let's stop right now.
    decoy@1: There's a burn at the drape edge, let's stop right now.
    decoy@2: There's a burn at the pad site, at the drape edge, right now.
    decoy@3: There's a burn at the pad site, let's stop at the drape edge,.
검토 B가 본 옛 값:
  en: There's a burn under the grounding pad, let's stop right now.
  ko: 접지 패드 아래 화상이 있으니 지금 바로 멈춥시다.
  chunks: There's a burn / under the grounding pad, / let's stop / right now / .
  goal: 1 · tag: 즉시 중단 · icon: siren
  why: There's a burn으로 지금 보이는 사실을 먼저 말하고 let's stop right now로 곧바로 멈추자고 해요. right now가 지연 없이 바로라는 뜻이에요.
  distractorsKo: ['접지 패드 위 화상이 있으니 지금 바로 멈춥시다.', '접지 패드 아래 화상이 넓으니 지금 바로 멈춥시다.']
  blank: burn ← ['leak', 'burn', 'spill', 'tear']
  decoy: on the drape,

### 15.4 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: Let's document this and ask the surgeon about wound care.
  ko: 이걸 기록하고 상처 처치는 집도의에게 물어봅시다.
  chunks: Let's document this / and ask / the surgeon / about wound care / .
  goal: 2 · tag: 기록·처치 · icon: pencil
  why: document this는 방금 발견한 일을 글로 남기자는 말이고, ask the surgeon about wound care가 처치는 집도의에게 물어서 정하자는 말이에요. 처치 내용은 의사의 판단을 따라요.
  distractorsKo: ['이걸 기록하고 상처 사진은 집도의에게 물어봅시다.', '이걸 기록하고 상처 처치 물품은 집도의에게 물어봅시다.']
  blank: document ← ['label', 'repeat', 'document', 'rehearse']
  decoy: about the table
    decoy@0: about the table and ask the surgeon about wound care.
    decoy@1: Let's document this about the table the surgeon about wound care.
    decoy@2: Let's document this and ask about the table about wound care.
    decoy@3: Let's document this and ask the surgeon about the table.
검토 B가 본 옛 값:
  en: Let's document this and start wound care.
  ko: 이걸 기록하고 상처 관리를 시작합시다.
  chunks: Let's document this / and start / wound care / .
  goal: 2 · tag: 기록·처치 · icon: pencil
  why: document this는 방금 발견한 일을 글로 남기자는 말이고, start wound care가 이어서 처치를 시작하자는 말이에요. 처치 내용은 의사의 판단을 따라요.
  distractorsKo: ['기록한 화상 부위는 계속 지켜봅시다.', '화상 상처 관리는 의사의 지시를 따릅니다.']
  blank: document ← ['label', 'repeat', 'document', 'rehearse']
  decoy: and finish

### 15.5 — B와 다른 필드: 없음
지금:
  en: I'll file the incident report and notify the team.
  ko: 사건 보고서를 제출하고 팀에 알릴게요.
  chunks: I'll file / the incident report / and notify / the team / .
  goal: 2 · tag: 보고 약속 · icon: pencil
  why: I'll file ... and notify ...는 내가 하겠다는 약속이고, 보고서 제출과 팀 알림을 and로 이어요. 사건 보고서는 기관 절차에 따라 내는 문서예요.
  distractorsKo: ['제출한 보고서는 팀과 함께 되짚을게요.', '사건 보고서는 기관 절차에 따라 제출합니다.']
  blank: file ← ['sign', 'print', 'read', 'file']
  decoy: the lamp
    decoy@0: the lamp the incident report and notify the team.
    decoy@1: I'll file the lamp and notify the team.
    decoy@2: I'll file the incident report the lamp the team.
    decoy@3: I'll file the incident report and notify the lamp.

### 뉘앙스 15·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-burn
    - w-pad
    - w-seat
    - w-stop
    - w-cautery
    cue: '순회간호사 → 선임 순회간호사: 패드를 뗐더니 그 자리에 화상이 보인다. 침착하지만 사실과 함께 소작을 멈추자는 제안까지 선임에게 전한다.'
    scale:
    - Hm, the skin there looks a bit off.
    - A burn at the pad site, let's hold cautery.
    - Burn! Everyone stop, call for help now!
    answerAt: 1
    why: 화상을 발견하면 본 것을 사실대로 말하고, 소작을 멈추자는 제안까지 하는 것이 필요해요. 흐리게 말하면 무엇을 봤는지와 멈추는 행동이 빠지고, 모두 멈추고 도움을 부르라고 소리치면 상황 판단이 앞서 팀이 혼란스러워요. 이후 처치와 협진은 의사가 정하고, 간호사는 알리고 기록해요.
    example: A burn at the pad site, let's hold cautery.
    exKo: 패드 자리에 화상이 있어요, 소작을 멈춰요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-burn
    - w-pad
    - w-seat
    - w-stop
    - w-cautery
    cue: '순회간호사 → 선임 순회간호사: 패드를 뗐더니 그 자리에 화상이 보인다. 침착하지만 사실과 함께 소작을 멈추자는 제안까지 선임에게 전한다.'
    scale:
    - I see a burn where the pad was.
    - A burn at the pad site, let's hold cautery.
    - Burn! Everyone stop, call for help now!
    answerAt: 1
    why: 화상을 발견하면 본 것을 사실대로 말하고, 소작을 멈추자는 제안까지 하는 것이 필요해요. 사실만 말하면 멈추는 행동이 빠지고, 모두 멈추고 도움을 부르라고 소리치면 상황 판단이 앞서 팀이 혼란스러워요. 이후 처치와 협진은 의사가 정하고, 간호사는 알리고 기록해요.
    example: A burn at the pad site, let's hold cautery.
    exKo: 패드 자리에 화상이 있어요, 소작을 멈춰요.

### 뉘앙스 15·1 context — B와 같음
지금:
    kind: context
    words:
    - w-burn
    - w-pad
    word: burn
    ko: 화상
    scenes:
    - who: 순회간호사 → 선임 순회간호사
      icon: me
      en: There's a burn where the pad was; let's hold cautery.
      ok: true
    - who: 수술 기록
      icon: board
      en: Burn noted at return pad site; surgeon and anesthesia notified.
      ok: true
    - who: 수술 중 집도의에게
      icon: me
      en: I regret to report that there may be what looks like a burn, possibly from the pad, though I'm not certain.
      fix: Burn at the pad site. Please hold cautery.
      ok: false
    why: 집도의에게는 무엇을 봤고 무엇을 해야 하는지를 짧게 말해요. 완곡하게 길게 말하면 소작이 계속돼 상처가 커질 수 있어요.

### 뉘앙스 15·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-stop
    - w-cautery
    - w-notify
    - w-surgeon
    - w-anesthesia
    who: 순회간호사 → 선임 순회간호사 · 화상 발견
    icon: me
    before:
    - ''
    - It's probably just redness; let's keep going and watch it.
    - ''
    options:
    - It's probably just redness; let's keep going and watch it.
    - Let's stop cautery and let the surgeon and anesthesia know.
    - I'll start treating the burn myself and tell them later.
    answer: Let's stop cautery and let the surgeon and anesthesia know.
    notes:
      It's probably just redness; let's keep going and watch it.: 화상일 수 있는 것을 짐작으로 넘기고 소작을 계속하면 손상이 커질 수 있다.
      Let's stop cautery and let the surgeon and anesthesia know.: 소작을 멈추고 의사들에게 알리자는 말이라 수술팀 누구나 할 수 있는 조치다.
      I'll start treating the burn myself and tell them later.: 화상 처치는 의사가 정하는 일이라 간호사가 먼저 시작하고 나중에 알리는 것은 맞지 않다.
    why: 화상이 의심되면 소작을 멈추고 집도의와 마취과에 알려요. 짐작으로 넘기거나 혼자 처치하고 나중에 알리는 것은 맞지 않아요. 처치와 협진은 의사가 정하고, 간호사는 기록과 보고를 해요.
    ko: 소작을 멈추고 집도의와 마취과에 알려요

### order 15 — B와 다름
지금:
  ko 접지 부위 화상 대응 4문장 순서 · why 화상을 보면 먼저 소작을 멈추고, 바로 집도의와 마취과에 알린 뒤, 기록하고 상처 처치는 집도의에게 묻고, 마지막에 사건 보고를 해요.
  - There's a burn at the pad site, let's stop right now. | 패드 자리에 화상이 있으니 지금 바로 멈춥시다 | 중단
  - Notify the surgeon and anesthesia. | 집도의와 마취과에 알리세요 | 알림
  - Let's document this and ask the surgeon about wound care. | 이걸 기록하고 상처 처치는 집도의에게 물어봅시다 | 기록
  - After all of that, I'll file the incident report. | 그 모든 걸 마치면 사건 보고서를 제출할게요 | 보고
검토 B가 본 옛 order:
  ko 접지 부위 화상 대응 4문장 순서 · why 화상을 보면 먼저 소작을 멈추고, 바로 집도의와 마취과에 알린 뒤, 기록하고 처치를 시작하고, 마지막에 사건 보고를 해요.
  - There's a burn under the grounding pad, let's stop right now. | 접지 패드 아래 화상이 있으니 지금 바로 멈춥시다 | 중단
  - Notify the surgeon and anesthesia. | 집도의와 마취과에 알리세요 | 알림
  - Let's document this and start wound care. | 이걸 기록하고 상처 관리를 시작합시다 | 기록
  - After all of that, I'll file the incident report. | 그 모든 걸 마치면 사건 보고서를 제출할게요 | 보고

## 16. 심박동기 소작 간섭 — seed 바뀜, 전부 실음
- persona: James Porter (마취과 의사) · mood neutral · 신중하고 결단력 있음 · 지시를 명확히 한다 · role colleague
- tagline: Induction went smoothly — anything you need before they start?
- brief: pacemaker 환자에서 소작 간섭 위기에 대응하세요.
- goals: ['소작이 심박동기에 미치는 간섭을 인지한다', '모드 전환과 대비책을 팀과 조율한다']
- keyPhrases: ['Monopolar EMI can disrupt his pacemaker.', 'Can we switch to bipolar or use short bursts?', 'Anesthesia, do we need the magnet ready?']
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 마취과 의사 · neutral · 신중하고 결단력 있음 · 지시를 명확히 한다
  - 옛 tagline: He has a pacemaker, so monopolar could interfere, let's alert anesthesia now.
  - 옛 keyPhrases: ['Monopolar EMI can disrupt his pacemaker.', 'Switch to bipolar or use short bursts.', 'Anesthesia, do we need the magnet ready?']

### 16.0 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Monopolar EMI can disrupt his pacemaker.
  ko: 단극에서 나오는 전자기 간섭이 심박동기를 방해할 수 있습니다.
  chunks: Monopolar EMI / can disrupt / his pacemaker / .
  goal: 1 · tag: 간섭 위험 · icon: siren
  why: Monopolar EMI can disrupt ...는 위험 원인과 대상을 한 문장에 담고 can이 가능성을 말해요. EMI는 전자기 간섭의 약어예요.
  distractorsKo: ['단극에서 나오는 전자기 간섭이 심박수를 바꿀 수 있습니다.', '단극에서 나오는 전자기 간섭이 모니터 신호를 흐릴 수 있습니다.']
  blank: disrupt ← ['disrupt', 'charge', 'replace', 'update']
  decoy: his monitor
    decoy@0: his monitor can disrupt his pacemaker.
    decoy@1: Monopolar EMI his monitor his pacemaker.
    decoy@2: Monopolar EMI can disrupt his monitor.
검토 B가 본 옛 값:
  en: Monopolar EMI can disrupt his pacemaker.
  ko: 단극에서 나오는 전자기 간섭이 심박동기를 방해할 수 있습니다.
  chunks: Monopolar EMI / can disrupt / his pacemaker / .
  goal: 1 · tag: 간섭 위험 · icon: siren
  why: Monopolar EMI can disrupt ...는 위험 원인과 대상을 한 문장에 담고 can이 가능성을 말해요. EMI는 전자기 간섭의 약어예요.
  distractorsKo: ['단극에서 나오는 전자기 간섭이 심박수를 바꿀 수 있습니다.', '단극에서 나오는 전자기 간섭이 모니터 신호를 흐릴 수 있습니다.']
  blank: disrupt ← ['disrupt', 'charge', 'replace', 'polish']
  decoy: his monitor

### 16.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo
지금:
  en: Can we switch to bipolar or use short bursts?
  ko: 양극으로 바꾸거나 짧게 끊어 쓸 수 있을까요?
  chunks: Can we switch / to bipolar / or use / short bursts / ?
  goal: 2 · tag: 양극 전환 묻기 · icon: speech
  why: Can we …?로 양극 전환이나 짧게 끊어 쓰기를 정하지 않고 제안하며 물어요. 모드와 출력은 집도의와 장치 담당 팀이 정해요.
  distractorsKo: ['양극으로 바꾸거나 출력을 낮춰 쓸 수 있을까요?', '양극은 전류가 집게 끝 사이를 흘러요.']
  blank: bipolar ← ['manual', 'bipolar', 'backup', 'battery']
  decoy: to standby
    decoy@0: to standby to bipolar or use short bursts?
    decoy@1: Can we switch to standby or use short bursts?
    decoy@2: Can we switch to bipolar to standby short bursts?
    decoy@3: Can we switch to bipolar or use to standby?
검토 B가 본 옛 값:
  en: Switch to bipolar or use short bursts.
  ko: 양극으로 바꾸거나 짧게 끊어 쏘세요.
  chunks: Switch to bipolar / or use / short bursts / .
  goal: 2 · tag: 양극 전환 · icon: gear
  why: Switch to A or B는 대안을 or로 이어 두 선택지를 한 번에 줘요. 모드와 출력은 집도의와 장치 담당 팀이 정해요.
  distractorsKo: ['양극으로 바꿔도 리듬은 계속 지켜보세요.', '양극 집게는 전용 소켓에 꽂아요.']
  blank: bipolar ← ['manual', 'bipolar', 'backup', 'battery']
  decoy: the lamp

### 16.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Anesthesia, do we need the magnet ready?
  ko: 마취과, 자석을 준비해 둘 필요가 있을까요?
  chunks: Anesthesia, / do we need / the magnet / ready / ?
  goal: 2 · tag: 자석 질문 · icon: speech
  why: Anesthesia,로 부르는 말을 앞에 두어 누구에게 묻는지 밝혀요. do we need ...?는 필요 여부를 같이 따져 보자는 열린 질문이에요.
  distractorsKo: ['마취과, 자석을 준비할지 알려 주시겠어요?', '마취과, 자석이 필요한지 판단해 주시겠어요?']
  blank: magnet ← ['charger', 'camera', 'magnet', 'remote']
  decoy: the cart
    decoy@0: the cart do we need the magnet ready?
    decoy@1: Anesthesia, the cart the magnet ready?
    decoy@2: Anesthesia, do we need the cart ready?
    decoy@3: Anesthesia, do we need the magnet the cart?

### 16.3 — B와 다른 필드: 없음
지금:
  en: He has a pacemaker, so monopolar could interfere.
  ko: 심박동기가 있으니 단극이 간섭할 수 있습니다.
  chunks: He has a pacemaker, / so monopolar / could interfere / .
  goal: 1 · tag: 단극 주의 · icon: siren
  why: He has a pacemaker가 이유이고 so monopolar could interfere가 그 결과로 걱정되는 일이에요. could는 확실하지 않지만 일어날 수 있다는 뜻이에요.
  distractorsKo: ['심박동기 의존 환자라 단극이 간섭할 수 있습니다.', '심박동기가 있으니 맥박을 계속 지켜봅니다.']
  blank: interfere ← ['overheat', 'beep', 'stall', 'interfere']
  decoy: could beep
    decoy@0: could beep so monopolar could interfere.
    decoy@1: He has a pacemaker, could beep could interfere.
    decoy@2: He has a pacemaker, so monopolar could beep.

### 16.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo, blank
지금:
  en: Let's alert the surgeon now, before we start.
  ko: 시작 전에 지금 집도의에게 알립시다.
  chunks: Let's alert / the surgeon / now, / before we start / .
  goal: 2 · tag: 먼저 알리기 · icon: bell
  why: Let's alert는 같이 알리자는 제안이고, the surgeon이 알릴 대상이에요. now와 before we start가 지금 바로·시작 전이라는 두 시점을 겹쳐 말해요.
  distractorsKo: ['알린 내용은 차트에 함께 적읍시다.', '단극은 시작하자마자 간섭할 수 있습니다.']
  blank: start ← ['start', 'spark', 'hum', 'glow']
  decoy: quietly,
    decoy@0: quietly, the surgeon now, before we start.
    decoy@1: Let's alert quietly, now, before we start.
    decoy@2: Let's alert the surgeon quietly, before we start.
    decoy@3: Let's alert the surgeon now, quietly,.
검토 B가 본 옛 값:
  en: Let's alert anesthesia now, before we start.
  ko: 시작 전에 지금 마취과에 알립시다.
  chunks: Let's alert anesthesia / now, / before we start / .
  goal: 2 · tag: 먼저 알리기 · icon: bell
  why: Let's alert는 같이 알리자는 제안이고, now와 before we start가 지금 바로·시작 전이라는 두 시점을 겹쳐 말해요.
  distractorsKo: ['알린 내용은 차트에 함께 적읍시다.', '알렸으면 시작 전에 집도의와 상의합시다.']
  blank: start ← ['start', 'print', 'dim', 'spell']
  decoy: quietly,

### 16.5 — B와 다른 필드: 없음
지금:
  en: Interference from monopolar can disrupt the rhythm.
  ko: 단극에서 오는 간섭은 심장 리듬을 방해할 수 있습니다.
  chunks: Interference from monopolar / can disrupt / the rhythm / .
  goal: 1 · tag: 리듬 방해 · icon: siren
  why: Interference from monopolar가 주어이고 can disrupt the rhythm이 그 결과예요. 앞 문장의 EMI를 간섭이라는 낱말로 다시 말해요.
  distractorsKo: ['단극에서 오는 간섭은 심박수를 흔들 수 있습니다.', '단극에서 오는 간섭은 맥박 신호를 흐릴 수 있습니다.']
  blank: rhythm ← ['screen', 'rhythm', 'alarm', 'battery']
  decoy: the display
    decoy@0: the display can disrupt the rhythm.
    decoy@1: Interference from monopolar the display the rhythm.
    decoy@2: Interference from monopolar can disrupt the display.

### 뉘앙스 16·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-pacemaker
    - w-monopolar
    cue: '순회간호사 → 마취과 의사: 심박동기가 있는 환자에게 단극 소작을 쓸 예정이다. 장치를 어떻게 다룰지는 마취과가 정하므로, 사실을 알려 그 판단을 청한다.'
    scale:
    - He has a pacemaker.
    - He has a pacemaker, and monopolar is planned.
    - He has a pacemaker, monopolar is planned, and I'm worried.
    answerAt: 1
    why: 심박동기 환자의 장치 관리(자석, 재프로그래밍)는 마취과와 장치 담당 팀이 정해요. 간호사는 단극을 쓸 예정이라는 정보까지 정확히 알려서 판단할 재료를 줘요. 사실만 말하면 단극 사용 계획이 빠지고, 걱정을 덧붙이는 말은 필요한 정보가 아니에요.
    example: He has a pacemaker, and monopolar is planned.
    exKo: 심박동기가 있고, 단극을 쓸 예정입니다.

### 뉘앙스 16·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pacemaker
    - w-monopolar
    word: pacemaker
    ko: 심박동기
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: Your pacemaker may undergo electromagnetic interference and oversensing from the monopolar cautery.
      fix: Your heart device can be affected by the electricity we use, so the anesthesia team will plan for it.
      ok: false
    - who: 순회간호사 → 마취과 의사
      icon: me
      en: He has a pacemaker, and we plan monopolar cautery.
      ok: true
    - who: 수술 기록
      icon: board
      en: Pacemaker noted; anesthesia aware before start.
      ok: true
    why: 의료진끼리는 정확한 임상어가 빨라요. 환자에게 풀이 없이 하면 무슨 뜻인지 알 수 없고 겁이 나요. 환자에게는 무엇이 영향을 받고 누가 준비하는지를 쉬운 말로 전해요.

### 뉘앙스 16·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-pacemaker
    - w-monopolar
    who: 순회간호사 → 마취과 의사 · 심박동기
    icon: me
    before:
    - ''
    - I'll put the magnet on his chest to stop any problems.
    - ''
    options:
    - I'll put the magnet on his chest to stop any problems.
    - The pacemaker will be fine, so no plan is needed.
    - He has a pacemaker. How would you like to handle the cautery?
    answer: He has a pacemaker. How would you like to handle the cautery?
    notes:
      I'll put the magnet on his chest to stop any problems.: 자석 사용은 마취과와 장치 팀이 정하는 일이라 간호사가 혼자 하면 안 된다.
      The pacemaker will be fine, so no plan is needed.: 괜찮을 것이라는 장담이고, 계획을 세울 기회를 없앤다.
      He has a pacemaker. How would you like to handle the cautery?: 장치 관리는 마취과의 판단이라 사실을 알리고 방법을 묻는다.
    why: 심박동기와 단극 소작의 관계는 마취과와 장치 담당 팀이 판단해요. 간호사는 환자에게 장치가 있다는 사실과 소작 계획을 알리고 방법을 물어요. 혼자 자석을 쓰거나 괜찮다고 장담하는 것은 맞지 않아요.
    ko: 심박동기가 있어요. 소작은 어떻게 할까요?

### order 16 — B와 다름
지금:
  ko 심박동기 소작 간섭 4문장 순서 · why 심박동기가 있어 단극이 간섭할 수 있다고 말하고, 시작 전에 지금 집도의에게 알리고, 마취과 의사에게 자석이 필요한지 묻고, 어느 쪽이든 양극으로 바꾸거나 짧게 끊어 쓸 수 있는지 물어요.
  - He has a pacemaker, so monopolar could interfere. | 심박동기가 있으니 단극이 간섭할 수 있습니다 | 위험
  - Let's alert the surgeon now, before we start. | 시작 전에 지금 집도의에게 알립시다 | 알림
  - Anesthesia, do we need the magnet ready? | 마취과, 자석을 준비해 둘 필요가 있을까요? | 질문
  - Either way, can we switch to bipolar or use short bursts? | 어느 쪽이든 양극으로 바꾸거나 짧게 끊어 쓸 수 있을까요? | 대안
검토 B가 본 옛 order:
  ko 심박동기 소작 간섭 4문장 순서 · why 심박동기가 있어 단극이 간섭할 수 있다고 말하고, 시작 전에 마취과 의사에게 바로 알리고, 자석이 필요한지 묻고, 어느 쪽이든 집도의에게 양극이나 짧게 끊어 쓰기를 권해요.
  - He has a pacemaker, so monopolar could interfere. | 심박동기가 있으니 단극이 간섭할 수 있습니다 | 위험
  - I'm flagging that with you now, before we start. | 시작 전에 지금 그 점을 말씀드려요 | 알림
  - Anesthesia, do we need the magnet ready? | 마취과, 자석을 준비해 둘 필요가 있을까요? | 질문
  - Either way, let's suggest bipolar or short bursts to the surgeon. | 어느 쪽이든 집도의에게 양극이나 짧게 끊어 쓰기를 권합시다 | 대안

## 17. 소작기 오작동 화재 위험 — seed 바뀜, 전부 실음
- persona: Tom Riley (스크럽테크) · mood anxious · 위험에 기민함 · 놀라서 묻는다 · role colleague
- tagline: Something smells off over here — is that the pencil?
- brief: 소작기 오작동과 발화 위험을 즉시 차단하세요.
- goals: ['소작기를 즉시 차단해 발화를 막는다', '마취과에 산소 조절을 요청하고 인화물을 치운다']
- keyPhrases: ['Deactivate the ESU, we have an ignition risk.', "I'll ask anesthesia to turn down the oxygen — remove the fuel source.", "Have saline ready — I'll grab the fire extinguisher."]
- 바뀐 seed 필드: persona.speakingStyle, tagline, goals, keyPhrases
  - 옛 persona: 스크럽테크 · anxious · 위험에 기민함 · 짧고 강하게 외친다
  - 옛 tagline: I smell smoke and there's oxygen pooling, kill the ESU before this ignites.
  - 옛 goals: ['소작기를 즉시 차단해 발화를 막는다', '산소와 인화물을 통제한다']
  - 옛 keyPhrases: ['Deactivate the ESU, we have an ignition risk.', 'Turn down the oxygen and remove the fuel source.', 'Get the fire extinguisher and saline ready.']

### 17.0 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Deactivate the ESU, we have an ignition risk.
  ko: 소작기 사용을 멈추세요, 발화 위험이 있습니다.
  chunks: Deactivate the ESU, / we have / an ignition risk / .
  goal: 1 · tag: 즉시 차단 · icon: siren
  why: Deactivate는 명령형이라 이유보다 행동이 먼저 나오고, 쉼표 뒤 we have an ignition risk가 그 이유예요. 급할 때는 행동을 먼저 말해요.
  distractorsKo: ['소작기 사용을 멈추세요, 불꽃이 이미 보입니다.', '발화 위험은 산소가 고인 곳에서 커집니다.']
  blank: ignition ← ['infection', 'allergy', 'ignition', 'inhalation']
  decoy: a power surge
    decoy@0: a power surge we have an ignition risk.
    decoy@1: Deactivate the ESU, a power surge an ignition risk.
    decoy@2: Deactivate the ESU, we have a power surge.
검토 B가 본 옛 값:
  en: Deactivate the ESU, we have an ignition risk.
  ko: 소작기를 차단하세요, 발화 위험이 있습니다.
  chunks: Deactivate the ESU, / we have / an ignition risk / .
  goal: 1 · tag: 즉시 차단 · icon: siren
  why: Deactivate는 명령형이라 이유보다 행동이 먼저 나오고, 쉼표 뒤 we have an ignition risk가 그 이유예요. 급할 때는 행동을 먼저 말해요.
  distractorsKo: ['소작기를 차단하세요, 불꽃이 이미 보입니다.', '발화 위험은 산소가 고인 곳에서 커집니다.']
  blank: ignition ← ['infection', 'allergy', 'ignition', 'inhalation']
  decoy: a power surge

### 17.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo, blank
지금:
  en: I'll ask anesthesia to turn down the oxygen — remove the fuel source.
  ko: 마취과에 산소를 줄여 달라고 할게요 — 인화물을 치워 주세요.
  chunks: I'll ask anesthesia / to turn down / the oxygen / — remove / the fuel source / .
  goal: 2 · tag: 산소 요청·치우기 · icon: fire
  why: I'll ask anesthesia to…로 산소 조절은 마취과에 요청한다는 것을 밝히고, 대시 뒤 remove the fuel source로 상대가 할 일을 바로 말해요. 위기에서는 역할을 나눠 한 번에 말해요.
  distractorsKo: ['산소는 스스로 타지 않고 다른 물질의 연소를 도와요.', '인화물에는 수술포와 알코올 소독제도 들어가요.']
  blank: oxygen ← ['music', 'light', 'radio', 'oxygen']
  decoy: the fuel gauge
    decoy@0: the fuel gauge to turn down the oxygen — remove the fuel source.
    decoy@1: I'll ask anesthesia the fuel gauge the oxygen — remove the fuel source.
    decoy@2: I'll ask anesthesia to turn down the fuel gauge — remove the fuel source.
    decoy@3: I'll ask anesthesia to turn down the oxygen the fuel gauge the fuel source.
    decoy@4: I'll ask anesthesia to turn down the oxygen — remove the fuel gauge.
검토 B가 본 옛 값:
  en: Turn down the oxygen and remove the fuel source.
  ko: 산소를 줄이고 인화물 발생원을 제거하세요.
  chunks: Turn down / the oxygen / and remove / the fuel source / .
  goal: 2 · tag: 산소·연료 · icon: fire
  why: Turn down과 remove 두 동작을 and로 이어, 산소는 낮추고 불붙을 것은 치우라고 해요. 산소 조절은 마취과의 몫이라 간호사는 알리고 돕는 쪽이에요.
  distractorsKo: ['치운 인화물은 수술대에서 멀리 옮기세요.', '인화물에는 알코올 소독제 같은 물질이 속합니다.']
  blank: oxygen ← ['volume', 'light', 'radio', 'oxygen']
  decoy: the fuel gauge

### 17.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Have saline ready — I'll grab the fire extinguisher.
  ko: 식염수를 준비해 두세요 — 소화기는 제가 가져올게요.
  chunks: Have saline ready / — / I'll grab / the fire extinguisher / .
  goal: 2 · tag: 소화 준비 · icon: fire
  why: Have saline ready로 필드 위의 식염수를 준비하게 하고, 대시 뒤 I'll grab으로 필드 밖 소화기는 내가 가져온다고 역할을 나눠요. grab은 얼른 집어 온다는 구어예요.
  distractorsKo: ['식염수를 준비해 두세요 — 소화기는 안전핀을 뽑고 써요.', '멸균 식염수는 필드 위의 작은 불을 끄는 데 써요.']
  blank: extinguisher ← ['extinguisher', 'poster', 'inspector', 'drill']
  decoy: the step stool
    decoy@0: the step stool — I'll grab the fire extinguisher.
    decoy@1: Have saline ready the step stool I'll grab the fire extinguisher.
    decoy@2: Have saline ready — the step stool the fire extinguisher.
    decoy@3: Have saline ready — I'll grab the step stool.
검토 B가 본 옛 값:
  en: Get the fire extinguisher and saline ready.
  ko: 소화기와 생리식염수를 준비하세요.
  chunks: Get the fire extinguisher / and saline / ready / .
  goal: 2 · tag: 소화 준비 · icon: fire
  why: Get ... ready는 무엇을 준비된 상태로 만들다라는 틀이에요. 소화기와 식염수를 and로 묶어 한 번에 챙기라고 해요.
  distractorsKo: ['생리식염수로 작은 불을 끌 수 있어요.', '준비한 생리식염수는 뚜껑을 미리 여세요.']
  blank: extinguisher ← ['extinguisher', 'poster', 'suppressor', 'drill']
  decoy: and the stool

### 17.3 — B와 다른 필드: 없음
지금:
  en: I smell smoke and there's oxygen pooling, kill the ESU before this ignites.
  ko: 연기 냄새가 나고 산소가 고여 있으니 발화 전에 소작기를 끄세요.
  chunks: I smell smoke / and there's oxygen pooling, / kill the ESU / before this ignites / .
  goal: 1 · tag: 발화 임박 · icon: fire
  why: 두 가지 관찰을 and로 이어 근거를 대고, kill the ESU before this ignites가 곧바로 할 행동이에요. before this ignites가 불붙기 전이라는 시한이에요.
  distractorsKo: ['연기가 짙어지고 산소가 고여 있으니 발화 전에 소작기를 끄세요.', '산소가 고인 곳에서는 작은 불꽃에도 금방 불이 붙어요.']
  blank: ignites ← ['melts', 'ignites', 'spills', 'jams']
  decoy: and there's water pooling,
    decoy@0: and there's water pooling, and there's oxygen pooling, kill the ESU before this ignites.
    decoy@1: I smell smoke and there's water pooling, kill the ESU before this ignites.
    decoy@2: I smell smoke and there's oxygen pooling, and there's water pooling, before this ignites.
    decoy@3: I smell smoke and there's oxygen pooling, kill the ESU and there's water pooling,.

### 17.4 — B와 다른 필드: 없음
지금:
  en: Deactivate it now, before the risk gets worse.
  ko: 위험이 더 커지기 전에 지금 차단하세요.
  chunks: Deactivate it now, / before the risk / gets worse / .
  goal: 1 · tag: 지금 차단 · icon: siren
  why: now가 미루지 말라는 신호이고, before the risk gets worse가 지금 해야 하는 이유예요. gets worse는 점점 나빠진다는 뜻이에요.
  distractorsKo: ['위험은 시간이 갈수록 커집니다.', '차단한 소작기는 다시 켜지 마세요.']
  blank: worse ← ['louder', 'wider', 'worse', 'longer']
  decoy: gets louder
    decoy@0: gets louder before the risk gets worse.
    decoy@1: Deactivate it now, gets louder gets worse.
    decoy@2: Deactivate it now, before the risk gets louder.

### 17.5 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Keep saline within reach; I'll keep the extinguisher close.
  ko: 식염수는 손 닿는 곳에 두세요. 소화기는 제가 가까이 둘게요.
  chunks: Keep saline / within reach; / I'll keep / the extinguisher close / .
  goal: 2 · tag: 손 닿는 곳 · icon: pushpin
  why: Keep은 지시이고 within reach는 손이 닿는 거리 안을 한 덩어리로 말해요. 세미콜론 뒤 I'll keep ...은 소화기는 내가 맡는다는 역할 나누기예요.
  distractorsKo: ['식염수는 손 닿는 곳에 두세요. 소화기는 제가 한 개 더 둘게요.', '식염수는 손 닿는 곳에 두세요. 소화기에는 압력 게이지가 달렸어요.']
  blank: reach ← ['tray', 'earshot', 'limit', 'reach']
  decoy: the cable clip close
    decoy@0: the cable clip close within reach; I'll keep the extinguisher close.
    decoy@1: Keep saline the cable clip close I'll keep the extinguisher close.
    decoy@2: Keep saline within reach; the cable clip close the extinguisher close.
    decoy@3: Keep saline within reach; I'll keep the cable clip close.
검토 B가 본 옛 값:
  en: Keep the saline and extinguisher within reach.
  ko: 생리식염수와 소화기를 손 닿는 곳에 두세요.
  chunks: Keep / the saline and extinguisher / within reach / .
  goal: 2 · tag: 손 닿는 곳 · icon: pushpin
  why: within reach는 손이 닿는 거리 안을 한 덩어리로 말하고, Keep은 한 번 놓고 끝이 아니라 계속 그 자리에 두라는 뜻이에요.
  distractorsKo: ['손 닿는 곳에 둔 소화기는 안전핀을 확인하세요.', '생리식염수는 멸균된 것을 써야 해요.']
  blank: reach ← ['budget', 'earshot', 'limit', 'reach']
  decoy: the cable clip

### 뉘앙스 17·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-deactivate
    - w-ignition
    - w-risk
    - w-smoke
    - w-smell
    cue: '순회간호사 → 스크럽테크: 연기 냄새가 나고 산소가 고여 있어 발화 위험이 있다. 스크럽테크에게 바로 소작기를 멈추라고 말해야 하는 순간이다.'
    scale:
    - Could you please stop using cautery for a moment?
    - Please stop cautery, I smell something burning.
    - Stop cautery now! I smell smoke, fire risk!
    answerAt: 2
    why: 불이 날 수 있는 순간에는 부탁하는 말투로 시간을 쓰면 안 돼요. 짧고 분명하게 지금 멈추라고 하고 이유를 한마디로 말해요. 소작을 멈추자고 말하는 것은 수술팀 누구나 할 수 있고, 산소 조절은 마취과가, 이후 대응은 팀의 절차가 정해요.
    example: Stop cautery now! I smell smoke, fire risk!
    exKo: 지금 소작을 멈춰요! 연기 냄새가 나요, 화재 위험이에요!

### 뉘앙스 17·1 context — B와 같음
지금:
    kind: context
    words:
    - w-fire
    - w-risk
    word: fire
    ko: 화재
    scenes:
    - who: 순회간호사 → 스크럽테크
      icon: me
      en: Deactivate the ESU; we have a fire risk.
      ok: true
    - who: 위기 순간, 스크럽테크에게
      icon: me
      en: Excuse me, I smell what may be smoke, and since oxygen can accelerate combustion, it might be wise to consider whether a fire could potentially occur.
      fix: Stop cautery now! Fire risk!
      ok: false
    - who: 수술 기록
      icon: board
      en: Fire risk identified; ESU deactivated; anesthesia notified.
      ok: true
    why: 불이 날 수 있는 순간에는 이유를 길게 풀어 말하는 사이 소작이 계속돼요. 같은 뜻이라도 위기에서는 해야 할 일을 먼저 짧게 말해요.

### 뉘앙스 17·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-deactivate
    - w-ignition
    - w-risk
    who: 순회간호사 → 스크럽테크 · 발화 위험
    icon: me
    before:
    - ''
    - It's probably nothing; finish this cut first.
    - ''
    options:
    - Please deactivate the ESU now, there's an ignition risk.
    - It's probably nothing; finish this cut first.
    - Pour saline on the drapes first, then stop cautery.
    answer: Please deactivate the ESU now, there's an ignition risk.
    notes:
      Please deactivate the ESU now, there's an ignition risk.: 발화 위험을 말하고 소작기를 지금 멈추라고 해서 불이 나기 전에 막는다.
      It's probably nothing; finish this cut first.: 짐작으로 넘기고 소작을 끝내면 발화 위험이 그대로 남는다.
      Pour saline on the drapes first, then stop cautery.: 식염수를 붓는 것이 먼저가 되면 소작이 계속돼 위험이 길어진다.
    why: 연기 냄새와 고인 산소는 발화 위험이에요. 먼저 소작을 멈추게 하고, 그다음 팀의 절차와 마취과의 산소 조절, 소화 준비가 이어져요. 짐작으로 넘기거나 순서를 바꾸면 위험이 길어져요.
    ko: 발화 위험이 있으니 지금 소작기를 멈춰 주세요

### order 17 — B와 다름
지금:
  ko 소작기 오작동 화재 위험 4문장 순서 · why 먼저 소작기를 끄게 하고, 마취과에 산소를 줄여 달라고 하며 인화물을 치우게 하고, 그래도 불이 붙을 때를 대비해 식염수를 준비시키고 소화기를 가져와, 끝날 때까지 가까이 둬요.
  - I smell smoke and there's oxygen pooling, kill the ESU before this ignites. | 연기 냄새가 나고 산소가 고여 있으니 발화 전에 소작기를 끄세요 | 차단
  - I'll ask anesthesia to turn down the oxygen — remove the fuel source. | 마취과에 산소를 줄여 달라고 할게요 — 인화물을 치워 주세요 | 제거
  - In case it ignites anyway, have saline ready — I'll grab the fire extinguisher. | 그래도 불붙을 때를 대비해 식염수를 준비해 두세요 — 소화기는 제가 가져올게요 | 대비
  - I'll keep the extinguisher close until this is over. | 상황이 끝날 때까지 소화기를 가까이 둘게요 | 배치
검토 B가 본 옛 order:
  ko 소작기 오작동 화재 위험 4문장 순서 · why 먼저 소작기를 끄고, 산소를 낮추고 연료를 치우고, 그래도 불이 붙을 때를 대비해 소화 물품을 준비하고, 손 닿는 곳에 둬요.
  - I smell smoke and there's oxygen pooling, kill the ESU before this ignites. | 연기 냄새가 나고 산소가 고여 있으니 발화 전에 소작기를 끄세요 | 차단
  - Turn down the oxygen and remove the fuel source. | 산소를 줄이고 인화물 발생원을 제거하세요 | 제거
  - In case it ignites anyway, get the fire extinguisher and saline ready. | 그래도 불붙을 때를 대비해 소화기와 생리식염수를 준비하세요 | 대비
  - Keep them within reach until this is over. | 상황이 끝날 때까지 손 닿는 곳에 두세요 | 배치

## 18. 접지 실패 응급 대응 — seed 바뀜, 전부 실음
- persona: Angela Cruz (순회간호사) · mood anxious · 문제 해결에 집중함 · 급하게 해결하려 한다 · role colleague
- tagline: The surgeon says the cautery isn't working — should I turn the power up?
- brief: 접지 실패 시 대체 접지를 확보하도록 대응하세요.
- goals: ['접지 실패를 확인하고 소작을 중단한다', '대체 접지를 확보하고 접촉을 검증한다']
- keyPhrases: ["The return electrode isn't reading, hold cautery.", "Let's place a new pad on fresh muscle.", 'Verify contact before we reactivate.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · anxious · 문제 해결에 집중함 · 대안을 빠르게 제시한다
  - 옛 tagline: The return pad failed mid-case, let's secure an alternate path before we cauterize again.

### 18.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The return electrode isn't reading, hold cautery.
  ko: 접지 전극이 수치를 읽지 못하니 소작을 멈추세요.
  chunks: The return electrode / isn't reading, / hold cautery / .
  goal: 1 · tag: 소작 중단 · icon: siren
  why: isn't reading은 장비가 값을 못 읽는 상태이고, 쉼표 뒤 hold cautery가 그때 할 행동이에요. hold는 멈추고 기다린다는 뜻이에요.
  distractorsKo: ['접지 전극이 뜨거우니 소작을 멈추세요.', '접지 전극은 케이블로 본체에 연결됩니다.']
  blank: reading ← ['reading', 'charging', 'heating', 'humming']
  decoy: isn't charging,
    decoy@0: isn't charging, isn't reading, hold cautery.
    decoy@1: The return electrode isn't charging, hold cautery.
    decoy@2: The return electrode isn't reading, isn't charging,.

### 18.1 (keyPhrase) — B와 다른 필드: ko, distractorsKo, blank
지금:
  en: Let's place a new pad on fresh muscle.
  ko: 아직 쓰지 않은 근육 부위에 새 패드를 붙입시다.
  chunks: Let's place / a new pad / on fresh muscle / .
  goal: 2 · tag: 새 패드 · icon: pushpin
  why: a new pad on fresh muscle이 새 패드와 새 자리, 두 가지가 모두 새것이라는 점을 짚어요. fresh는 아직 쓰지 않은 자리라는 뜻이에요.
  distractorsKo: ['새로 붙인 패드의 선을 본체에 꽂읍시다.', '쓰던 패드는 접착력이 약해져 다시 쓰지 않습니다.']
  blank: fresh ← ['cold', 'fresh', 'tired', 'sore']
  decoy: on a clean sheet
    decoy@0: on a clean sheet a new pad on fresh muscle.
    decoy@1: Let's place on a clean sheet on fresh muscle.
    decoy@2: Let's place a new pad on a clean sheet.
검토 B가 본 옛 값:
  en: Let's place a new pad on fresh muscle.
  ko: 새 근육 위에 새 패드를 붙입시다.
  chunks: Let's place / a new pad / on fresh muscle / .
  goal: 2 · tag: 새 패드 · icon: pushpin
  why: a new pad on fresh muscle이 새 패드와 새 자리, 두 가지가 모두 새것이라는 점을 짚어요. fresh는 아직 쓰지 않은 자리라는 뜻이에요.
  distractorsKo: ['새로 붙인 패드의 선을 본체에 꽂읍시다.', '쓰던 패드는 다시 쓰지 않습니다.']
  blank: fresh ← ['polite', 'fresh', 'tired', 'sore']
  decoy: on a clean sheet

### 18.2 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Verify contact before we reactivate.
  ko: 재작동 전에 접촉을 검증하세요.
  chunks: Verify / contact / before we reactivate / .
  goal: 2 · tag: 재작동 전 · icon: check
  why: Verify는 맞는지 확실히 확인하다라는 뜻이라 눈으로 한 번 보는 것보다 단단한 동사이고, before we reactivate가 확인을 끝내야 하는 시점이에요.
  distractorsKo: ['재작동 전에 검증한 값을 알려 주세요.', '검증을 마친 선은 몸에서 떼세요.']
  blank: Verify ← ['Rinse', 'Tilt', 'Verify', 'Pack']
  decoy: before we restock
    decoy@0: before we restock contact before we reactivate.
    decoy@1: Verify before we restock before we reactivate.
    decoy@2: Verify contact before we restock.
검토 B가 본 옛 값:
  en: Verify contact before we reactivate.
  ko: 재작동 전에 접촉을 검증하세요.
  chunks: Verify / contact / before we reactivate / .
  goal: 2 · tag: 재작동 전 · icon: check
  why: Verify는 맞는지 확실히 확인하다라는 뜻이라 눈으로 한 번 보는 것보다 단단한 동사이고, before we reactivate가 확인을 끝내야 하는 시점이에요.
  distractorsKo: ['재작동 전에 검증한 값을 알려 주세요.', '검증을 마친 선은 몸에서 떼세요.']
  blank: Verify ← ['Bless', 'Paint', 'Verify', 'Spell']
  decoy: before we restock

### 18.3 — B와 다른 필드: 없음
지금:
  en: The return pad failed mid-case, so let's hold cautery.
  ko: 수술 도중 접지 패드가 고장 났으니 소작을 멈춥시다.
  chunks: The return pad failed / mid-case, / so let's hold / cautery / .
  goal: 1 · tag: 고장 대응 · icon: siren
  why: The return pad failed mid-case가 일어난 일이고 so let's hold cautery가 그 결과로 할 행동이에요. mid-case는 수술 한가운데라는 뜻이에요.
  distractorsKo: ['수술 도중 접지 패드에서 연기가 나니 소작을 멈춥시다.', '접지 패드 고장은 본체에 오류 문구로 뜹니다.']
  blank: mid-case ← ['pre-case', 'post-case', 'off-case', 'mid-case']
  decoy: the line
    decoy@0: the line mid-case, so let's hold cautery.
    decoy@1: The return pad failed the line so let's hold cautery.
    decoy@2: The return pad failed mid-case, the line cautery.
    decoy@3: The return pad failed mid-case, so let's hold the line.

### 18.4 — B와 다른 필드: blank
지금:
  en: Let's secure an alternate path before we cauterize again.
  ko: 다시 소작하기 전에 대체 경로를 확보합시다.
  chunks: Let's secure / an alternate path / before we cauterize / again / .
  goal: 2 · tag: 대체 경로 · icon: compass
  why: secure는 확실하게 마련해 두다라는 뜻이라 구해 오기만이 아니라 제대로 갖추는 데까지를 말해요. before we cauterize again이 다시 소작하기 전에 끝내야 한다는 시점이에요.
  distractorsKo: ['다시 소작하기 전에 확보한 경로를 알립시다.', '대체 경로는 다른 근육에 붙여서 만듭니다.']
  blank: alternate ← ['alternate', 'ordinary', 'empty', 'idle']
  decoy: an alternate room
    decoy@0: an alternate room an alternate path before we cauterize again.
    decoy@1: Let's secure an alternate room before we cauterize again.
    decoy@2: Let's secure an alternate path an alternate room again.
    decoy@3: Let's secure an alternate path before we cauterize an alternate room.
검토 B가 본 옛 값:
  en: Let's secure an alternate path before we cauterize again.
  ko: 다시 소작하기 전에 대체 경로를 확보합시다.
  chunks: Let's secure / an alternate path / before we cauterize / again / .
  goal: 2 · tag: 대체 경로 · icon: compass
  why: secure는 확실하게 마련해 두다라는 뜻이라 구해 오기만이 아니라 제대로 갖추는 데까지를 말해요. before we cauterize again이 다시 소작하기 전에 끝내야 한다는 시점이에요.
  distractorsKo: ['다시 소작하기 전에 확보한 경로를 알립시다.', '대체 경로는 다른 근육에 붙여서 만듭니다.']
  blank: alternate ← ['alternate', 'imaginary', 'elegant', 'orange']
  decoy: an alternate room

### 18.5 — B와 다른 필드: 없음
지금:
  en: Check the electrode reading before we reactivate.
  ko: 재작동 전에 전극 수치를 확인하세요.
  chunks: Check / the electrode reading / before we reactivate / .
  goal: 1 · tag: 수치 확인 · icon: monitor
  why: 18.2와 같은 틀로, 다시 켜기 전에 확인해야 한다는 순서를 못 박아요. reading은 기기가 보여 주는 값을 뜻해요.
  distractorsKo: ['재작동 전에 수치가 보이게 모니터를 돌리세요.', '수치는 연결이 나빠서 안 보입니다.']
  blank: reading ← ['color', 'reading', 'shape', 'brand']
  decoy: the electrode tray
    decoy@0: the electrode tray the electrode reading before we reactivate.
    decoy@1: Check the electrode tray before we reactivate.
    decoy@2: Check the electrode reading the electrode tray.

### 뉘앙스 18·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-return
    - w-pad
    - w-read
    - w-hold
    - w-cautery
    cue: '순회간호사 → 순회간호사: 접지 패드 수치가 읽히지 않는다. 원인은 아직 모른다. 일단 소작을 멈추게만 하고 다음 확인은 이어서 정한다.'
    scale:
    - The pad isn't reading, so hold cautery.
    - The pad isn't reading, so hold cautery and recheck contact.
    - The pad isn't reading, so hold cautery, recheck contact, and replace it.
    answerAt: 0
    why: 원인을 모르는 채 교체까지 말하면 순서를 앞서가요. 수치가 읽히지 않으면 먼저 소작을 멈추게 하고, 그다음 접촉과 케이블을 확인해서 원인에 맞게 정해요. 쓰던 패드를 계속 쓸지, 교체할지, 재개할지는 점검 결과와 집도의 판단, 기관 정책을 따라요.
    example: The pad isn't reading, so hold cautery.
    exKo: 패드 수치가 읽히지 않으니 소작을 멈춰요.

### 뉘앙스 18·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pad
    - w-return
    word: pad
    ko: 패드
    scenes:
    - who: 순회간호사 → 순회간호사
      icon: me
      en: The return pad isn't reading; hold cautery.
      ok: true
    - who: 수술 기록
      icon: board
      en: Return pad failed mid-case; cautery held; new pad applied.
      ok: true
    - who: 수술 중 집도의에게
      icon: me
      en: Doctor, I wanted to let you know that the return pad may possibly not be reading properly, if that's all right.
      fix: Pad isn't reading. Hold cautery.
      ok: false
    why: 집도의에게는 문제와 해야 할 일을 짧게 말해요. 양해를 구하며 에둘러 말하면 소작이 계속돼 패드가 없는 상태로 전류가 흐를 수 있어요.

### 뉘앙스 18·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-verify
    - w-reactivate
    - w-hold
    - w-cautery
    who: 순회간호사 → 순회간호사 · 패드 고장
    icon: me
    before:
    - ''
    - Just turn the output up so it works through the pad.
    - ''
    options:
    - Just turn the output up so it works through the pad.
    - Let's hold cautery and verify contact before we reactivate.
    - I'll tell the surgeon it's fixed once I tape the pad down.
    answer: Let's hold cautery and verify contact before we reactivate.
    notes:
      Just turn the output up so it works through the pad.: 출력을 올리는 것은 집도의의 결정이고, 접촉이 나쁜 패드에서는 열 손상 위험이 커진다.
      Let's hold cautery and verify contact before we reactivate.: 소작을 멈추고 접촉을 확인한 뒤 다시 켜자는 순서가 안전하다.
      I'll tell the surgeon it's fixed once I tape the pad down.: 테이프로 눌러 놓은 것은 확인이 아니고, 해결됐다고 알리기 전에 접촉을 확인해야 한다.
    why: 패드가 읽히지 않으면 출력을 올려서 해결하려 하지 않고 소작을 멈춰요. 접촉을 확인하고 필요하면 교체한 뒤에 다시 시작하자고 말해요. 출력과 재개는 집도의가 정해요.
    ko: 소작을 멈추고 접촉을 확인한 뒤에 다시 켜요

### order 18 — B와 다름
지금:
  ko 접지 실패 응급 대응 4문장 순서 · why 패드 이상을 알고 먼저 소작을 멈추고, 새 패드를 붙이고, 수치가 나오는지 보고, 접촉을 검증한 뒤에야 다시 켜요.
  - The return pad failed mid-case, so let's hold cautery. | 수술 도중 접지 패드가 고장 났으니 소작을 멈춥시다 | 중단
  - Let's place a new pad on fresh muscle. | 아직 쓰지 않은 근육 부위에 새 패드를 붙입시다 | 교체
  - Check the electrode reading on it. | 그 패드에서 전극 수치를 확인하세요 | 수치
  - Once it reads, verify contact before we reactivate. | 수치가 나오면 재작동 전에 접촉을 검증하세요 | 검증
검토 B가 본 옛 order:
  ko 접지 실패 응급 대응 4문장 순서 · why 패드 이상을 알고 먼저 소작을 멈추고, 새 패드를 붙이고, 수치가 나오는지 보고, 접촉을 검증한 뒤에야 다시 켜요.
  - The return pad failed mid-case, so let's hold cautery. | 수술 도중 접지 패드가 고장 났으니 소작을 멈춥시다 | 중단
  - Let's place a new pad on fresh muscle. | 새 근육 위에 새 패드를 붙입시다 | 교체
  - Check the electrode reading on it. | 그 패드에서 전극 수치를 확인하세요 | 수치
  - Once it reads, verify contact before we reactivate. | 수치가 나오면 재작동 전에 접촉을 검증하세요 | 검증

## 19. ICD 방전 위험 — seed 바뀜, 전부 실음
- persona: Robert Chen (마취과 의사) · mood neutral · 위험 관리에 철저함 · 대비책을 지시한다 · role colleague
- tagline: She's under and stable — what do you need from me before the surgeon starts?
- brief: 제세동기 방전 위험에 대비해 소작 전에 대응하세요.
- goals: ['소작으로 인한 ICD 오작동 위험을 인지한다', 'ICD 정지와 외부 제세동 대비를 조율한다']
- keyPhrases: ['Cautery could trigger an inappropriate ICD shock.', 'Should we suspend ICD therapy with a magnet or programming?', 'Keep external defib pads on and ready.']
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 마취과 의사 · neutral · 위험 관리에 철저함 · 대비책을 지시한다
  - 옛 tagline: She has an ICD, so let's disable therapy before we use cautery to avoid a shock.
  - 옛 keyPhrases: ['Cautery could trigger an inappropriate ICD shock.', 'We should suspend the ICD with a magnet or programming.', 'Keep external defib pads on and ready.']

### 19.0 (keyPhrase) — B와 다른 필드: chunks, decoy, blank
지금:
  en: Cautery could trigger an inappropriate ICD shock.
  ko: 소작이 부적절한 ICD 방전을 유발할 수 있습니다.
  chunks: Cautery / could trigger / an inappropriate ICD shock / .
  goal: 1 · tag: 방전 위험 · icon: siren
  why: Cautery could trigger는 could로 확실하지는 않지만 일어날 수 있는 위험을 말하고, inappropriate는 필요하지 않은데도 걸리는 방전이라는 뜻이에요.
  distractorsKo: ['소작이 삽입 기구에 잡음을 일으킬 수 있습니다.', '소작이 ICD 설정에 영향을 줄 수 있습니다.']
  blank: inappropriate ← ['intermittent', 'audible', 'inappropriate', 'oval']
  decoy: an inappropriate ICD alarm
    decoy@0: an inappropriate ICD alarm could trigger an inappropriate ICD shock.
    decoy@1: Cautery an inappropriate ICD alarm an inappropriate ICD shock.
    decoy@2: Cautery could trigger an inappropriate ICD alarm.
검토 B가 본 옛 값:
  en: Cautery could trigger an inappropriate ICD shock.
  ko: 소작이 부적절한 ICD 방전을 유발할 수 있습니다.
  chunks: Cautery could trigger / an inappropriate / ICD shock / .
  goal: 1 · tag: 방전 위험 · icon: siren
  why: Cautery could trigger는 could로 확실하지는 않지만 일어날 수 있는 위험을 말하고, inappropriate는 필요하지 않은데도 걸리는 방전이라는 뜻이에요.
  distractorsKo: ['소작이 삽입 기구에 잡음을 일으킬 수 있습니다.', '소작이 ICD 설정에 영향을 줄 수 있습니다.']
  blank: inappropriate ← ['ornamental', 'educational', 'inappropriate', 'agricultural']
  decoy: ICD alarm

### 19.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo
지금:
  en: Should we suspend ICD therapy with a magnet or programming?
  ko: 자석이나 프로그래밍으로 ICD 치료 기능을 정지할까요?
  chunks: Should we suspend / ICD therapy / with a magnet / or programming / ?
  goal: 2 · tag: ICD 정지 묻기 · icon: speech
  why: Should we …?로 ICD 치료 기능을 정지할지 물어 결정은 상대에게 남기고, with a magnet or programming이 방법 두 가지를 or로 보여 줘요. 정지할지와 방법은 마취과와 장치 담당 팀이 정해요.
  distractorsKo: ['자석이나 프로그래밍으로 ICD 치료 기능 정지는 누가 할까요?', 'ICD 치료 기능은 빠른 리듬에 전기 충격을 줘요.']
  blank: magnet ← ['battery', 'pager', 'cable', 'magnet']
  decoy: or a battery
    decoy@0: or a battery ICD therapy with a magnet or programming?
    decoy@1: Should we suspend or a battery with a magnet or programming?
    decoy@2: Should we suspend ICD therapy or a battery or programming?
    decoy@3: Should we suspend ICD therapy with a magnet or a battery?
검토 B가 본 옛 값:
  en: We should suspend the ICD with a magnet or programming.
  ko: 자석이나 프로그래밍으로 ICD를 정지시켜야 합니다.
  chunks: We should suspend / the ICD / with a magnet / or programming / .
  goal: 2 · tag: ICD 정지 · icon: gear
  why: should가 의무에 가까운 권고이고, with a magnet or programming이 방법 두 가지를 or로 보여 줘요. 실제 방법은 마취과와 장치 담당 팀이 정해요.
  distractorsKo: ['정지시킨 ICD는 수술을 마친 뒤 다시 켜야 합니다.', 'ICD 설정은 장치 담당 팀이 직접 따로 봅니다.']
  blank: magnet ← ['battery', 'pager', 'cable', 'magnet']
  decoy: or a battery

### 19.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Keep external defib pads on and ready.
  ko: 외부 제세동 패드를 붙여 두고 준비하세요.
  chunks: Keep / external defib pads / on and ready / .
  goal: 2 · tag: 제세동 대기 · icon: shield
  why: Keep ... on and ready는 붙여 둔 상태와 쓸 수 있는 상태를 and로 함께 유지하라는 뜻이에요. 외부 패드는 소작 접지 패드와 다른 물건이에요.
  distractorsKo: ['제세동 패드가 접지 패드와 먼지 살피세요.', '제세동 패드는 접지 패드와 다른 물건입니다.']
  blank: ready ← ['ready', 'dry', 'loud', 'empty']
  decoy: on and clean
    decoy@0: on and clean external defib pads on and ready.
    decoy@1: Keep on and clean on and ready.
    decoy@2: Keep external defib pads on and clean.
검토 B가 본 옛 값:
  en: Keep external defib pads on and ready.
  ko: 외부 제세동 패드를 붙여 두고 준비하세요.
  chunks: Keep external / defib pads / on and ready / .
  goal: 2 · tag: 제세동 대기 · icon: shield
  why: Keep ... on and ready는 붙여 둔 상태와 쓸 수 있는 상태를 and로 함께 유지하라는 뜻이에요. 외부 패드는 소작 접지 패드와 다른 물건이에요.
  distractorsKo: ['제세동 패드가 접지 패드와 먼지 살피세요.', '제세동 패드는 접지 패드와 다른 물건입니다.']
  blank: ready ← ['ready', 'dry', 'loud', 'empty']
  decoy: on and clean

### 19.3 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: She has an ICD — should we disable therapy before we use cautery?
  ko: ICD가 있는데, 소작 전에 치료 기능을 꺼야 할까요?
  chunks: She has an ICD / — should we disable / therapy / before we use / cautery / ?
  goal: 1 · tag: 치료 해제 · icon: gear
  why: She has an ICD가 이유이고 — should we disable therapy ...?는 하자고 정하지 않고 묻는 말이에요. before we use cautery가 소작을 쓰기 전이라는 시점이에요. 치료 기능을 끌지는 마취과와 장치 팀이 정해요.
  distractorsKo: ['ICD가 있는데, 소작 전에 치료 기능 정지가 차트에 적혀 있나요?', 'ICD는 소작 전기를 심장 신호로 잘못 읽곤 해요.']
  blank: disable ← ['rinse', 'disable', 'fold', 'charge']
  decoy: suction
    decoy@0: suction — should we disable therapy before we use cautery?
    decoy@1: She has an ICD suction therapy before we use cautery?
    decoy@2: She has an ICD — should we disable suction before we use cautery?
    decoy@3: She has an ICD — should we disable therapy suction cautery?
    decoy@4: She has an ICD — should we disable therapy before we use suction?
검토 B가 본 옛 값:
  en: She has an ICD, so let's disable therapy before we use cautery.
  ko: ICD가 있으니 소작 전에 치료 기능을 비활성화합시다.
  chunks: She has an ICD, / so let's disable therapy / before we use / cautery / .
  goal: 1 · tag: 치료 해제 · icon: gear
  why: She has an ICD가 이유이고 so let's disable therapy가 그 결과로 하자는 제안이에요. before we use cautery가 소작을 쓰기 전이라는 시점이에요.
  distractorsKo: ['ICD 방전 이력이 있으니 소작 전에 치료 기능을 비활성화합시다.', '비활성화한 시각을 마취 기록에 함께 남깁시다.']
  blank: disable ← ['frame', 'disable', 'salt', 'charge']
  decoy: before we use suction

### 19.4 — B와 다른 필드: 없음
지금:
  en: Let's avoid a shock by planning ahead.
  ko: 미리 계획해서 방전을 피합시다.
  chunks: Let's avoid / a shock / by planning ahead / .
  goal: 1 · tag: 미리 계획 · icon: calendar
  why: by planning ahead가 방법을 by + -ing로 말하고, Let's avoid a shock이 같이 피하자는 제안이에요.
  distractorsKo: ['미리 계획해서 지연을 피합시다.', '미리 계획해서 혼선을 피합시다.']
  blank: ahead ← ['sideways', 'twice', 'ahead', 'aloud']
  decoy: by working faster
    decoy@0: by working faster a shock by planning ahead.
    decoy@1: Let's avoid by working faster by planning ahead.
    decoy@2: Let's avoid a shock by working faster.

### 19.5 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: I'll keep the magnet ready in case you need it.
  ko: 필요하실 때를 대비해 자석을 준비해 둘게요.
  chunks: I'll keep / the magnet / ready / in case you need it / .
  goal: 2 · tag: 자석 대기 · icon: pushpin
  why: in case you need it은 필요할 때를 대비해라는 관용구로, 지금 쓰는 게 아니라 만약을 위한 준비예요. I'll keep ... ready는 내가 준비된 상태로 둔다는 약속이에요.
  distractorsKo: ['필요하실 때를 대비해 자석 위치를 말씀드릴게요.', '자석은 ICD의 감지 기능을 잠시 멈춥니다.']
  blank: need ← ['lose', 'break', 'drop', 'need']
  decoy: in case you lose it
    decoy@0: in case you lose it the magnet ready in case you need it.
    decoy@1: I'll keep in case you lose it ready in case you need it.
    decoy@2: I'll keep the magnet in case you lose it in case you need it.
    decoy@3: I'll keep the magnet ready in case you lose it.
검토 B가 본 옛 값:
  en: Keep the magnet ready in case we need it.
  ko: 필요할 경우를 대비해 자석을 준비해 두세요.
  chunks: Keep the magnet / ready / in case we need / it / .
  goal: 2 · tag: 자석 대기 · icon: pushpin
  why: in case we need it은 필요할 때를 대비해라는 관용구로, 지금 쓰는 게 아니라 만약을 위한 준비예요. Keep ... ready가 준비된 상태를 유지하라는 뜻이에요.
  distractorsKo: ['필요할 경우를 대비해 자석 위치를 말하세요.', '준비한 자석은 가슴 가까이 두지 마세요.']
  blank: need ← ['lose', 'break', 'drop', 'need']
  decoy: in case we lose

### 뉘앙스 19·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-icd
    - w-cautery
    - w-therapy
    - w-disable
    cue: '순회간호사 → 마취과 의사: ICD가 있는 환자에게 소작을 쓸 예정이다. 장치 치료 기능을 어떻게 할지는 마취과가 정하므로, 사실을 알리고 계획을 묻는다.'
    scale:
    - She has an ICD and cautery is planned today.
    - She has an ICD; what's your plan for it during cautery?
    - She has an ICD, so therapy must be off before cautery.
    answerAt: 1
    why: ICD 환자의 치료 기능(자석, 프로그래밍으로 정지)은 마취과와 장치 담당 팀이 정해요. 간호사는 장치가 있다는 사실과 소작 계획을 알려서 마취과가 계획을 말하게 해요. 사실만 말하면 요청이 빠지고, '꺼야 한다'고 단정하면 의사의 결정을 대신하게 돼요.
    example: She has an ICD; what's your plan for it during cautery?
    exKo: ICD가 있는데, 소작하는 동안 어떻게 하실 계획인가요?

### 뉘앙스 19·1 context — B와 같음
지금:
    kind: context
    words:
    - w-icd
    - w-shock
    word: ICD
    ko: 삽입형 제세동기
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: Your ICD may deliver an inappropriate shock from EMI, so tachytherapies will be suspended.
      fix: Your heart device could give an unneeded shock from the electricity, so the team will plan for it first.
      ok: false
    - who: 순회간호사 → 마취과 의사
      icon: me
      en: She has an ICD; what's your plan during cautery?
      ok: true
    - who: 수술 기록
      icon: board
      en: ICD noted; plan for therapy confirmed with anesthesia before start.
      ok: true
    why: 의료진끼리는 ICD, EMI 같은 정확한 말이 빨라요. 환자에게 풀이 없이 하면 무슨 뜻인지 모르고 충격이라는 말에 겁이 나요. 환자에게는 기기에 어떤 일이 생길 수 있고 팀이 미리 준비한다는 것을 쉬운 말로 전해요.

### 뉘앙스 19·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-icd
    - w-cautery
    - w-therapy
    - w-magnet
    who: 순회간호사 → 마취과 의사 · ICD 환자
    icon: me
    before:
    - ''
    - I'll put the magnet on her chest to stop the shocks.
    - ''
    options:
    - I'll put the magnet on her chest to stop the shocks.
    - The ICD only matters if she's awake, so no plan is needed.
    - She has an ICD. How would you like to handle therapy during cautery?
    answer: She has an ICD. How would you like to handle therapy during cautery?
    notes:
      I'll put the magnet on her chest to stop the shocks.: 자석의 효과와 사용은 장치와 계획에 따라 달라서 마취과와 장치 팀이 정한다.
      The ICD only matters if she's awake, so no plan is needed.: 마취 중에도 ICD는 작동할 수 있어서 계획이 필요 없다는 말은 사실이 아니다.
      She has an ICD. How would you like to handle therapy during cautery?: 장치 치료 기능은 마취과가 정하므로 사실을 알리고 방법을 묻는다.
    why: ICD의 치료 기능을 어떻게 할지는 마취과와 장치 담당 팀이 정해요. 간호사는 장치가 있다는 것을 알리고 계획을 물어요. 혼자 자석을 쓰거나 계획이 필요 없다고 하는 것은 맞지 않아요.
    ko: ICD가 있어요. 소작하는 동안 치료 기능은 어떻게 할까요?

### order 19 — B와 다름
지금:
  ko ICD 방전 위험 4문장 순서 · why ICD가 있으니 미리 계획하자고 하고, 자석이나 프로그래밍으로 치료 기능을 정지할지 묻고, 외부 제세동 패드를 대기시키고, 필요할 때를 대비해 자석도 함께 준비해 둬요.
  - She has an ICD, so let's plan ahead before we use cautery. | ICD가 있으니 소작 전에 미리 계획합시다 | 계획
  - Should we suspend ICD therapy with a magnet or programming? | 자석이나 프로그래밍으로 ICD 치료 기능을 정지할까요? | 정지
  - Keep external defib pads on and ready. | 외부 제세동 패드를 붙여 두고 준비하세요 | 대기
  - Along with them, I'll keep the magnet ready in case you need it. | 그와 함께 필요하실 때를 대비해 자석을 준비해 둘게요 | 자석
검토 B가 본 옛 order:
  ko ICD 방전 위험 4문장 순서 · why ICD가 있으니 미리 계획하자고 하고, 자석이나 프로그래밍으로 정지하자고 하고, 외부 제세동 패드를 대기시키고, 자석도 함께 준비해 둬요.
  - She has an ICD, so let's plan ahead before we use cautery. | ICD가 있으니 소작 전에 미리 계획합시다 | 계획
  - We should suspend the ICD with a magnet or programming. | 자석이나 프로그래밍으로 ICD를 정지시켜야 합니다 | 정지
  - Keep external defib pads on and ready. | 외부 제세동 패드를 붙여 두고 준비하세요 | 대기
  - Along with them, keep the magnet ready in case we need it. | 그와 함께 필요할 경우를 대비해 자석을 준비해 두세요 | 자석

## 20. 전기 손상 광범위 발견 — seed 바뀜, 전부 실음
- persona: Diane Foster (선임 순회간호사) · mood worried · 관찰력이 뛰어남 · 차분히 부탁한다 · role colleague
- tagline: The pad's off — can you check her skin there before we move her?
- brief: 광범위한 전기 손상을 발견하고 평가하세요.
- goals: ['전기 손상의 범위를 평가한다', '소견을 보고하고 후속 조치를 조율한다']
- keyPhrases: ['This burn extends beyond the pad site.', "Let's map the full area of injury.", 'Notify the surgeon, we may need a consult.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 선임 순회간호사 · worried · 관찰력이 뛰어남 · 소견을 체계적으로 전달한다
  - 옛 tagline: There's more tissue damage than expected, let's assess the full extent of this electrical injury.

### 20.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: This burn extends beyond the pad site.
  ko: 이 화상은 패드 부위를 넘어서 번져 있습니다.
  chunks: This burn extends / beyond / the pad site / .
  goal: 1 · tag: 범위 확인 · icon: siren
  why: This burn extends beyond ...는 상태 보고이고 beyond가 선을 넘어선 느낌을 줘요. 패드 자리 안에 머물지 않는다는 점이 핵심이에요.
  distractorsKo: ['이 화상은 패드 부위에서 물집까지 잡혀 있습니다.', '화상 범위는 사진과 함께 기록합니다.']
  blank: beyond ← ['beyond', 'until', 'during', 'despite']
  decoy: the drape edge
    decoy@0: the drape edge beyond the pad site.
    decoy@1: This burn extends the drape edge the pad site.
    decoy@2: This burn extends beyond the drape edge.

### 20.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's map the full area of injury.
  ko: 손상 범위 전체를 그려 봅시다.
  chunks: Let's map / the full area / of injury / .
  goal: 1 · tag: 범위 그리기 · icon: pencil
  why: Let's map은 같이 그려서 확인하자는 제안이고, the full area가 일부가 아니라 전체 범위를 뜻해요. map은 지도를 그리듯 범위를 표시한다는 동사예요.
  distractorsKo: ['손상 범위를 찍어 둡시다.', '그린 범위는 사진으로도 남깁시다.']
  blank: map ← ['cover', 'map', 'clean', 'wrap']
  decoy: of the incision
    decoy@0: of the incision the full area of injury.
    decoy@1: Let's map of the incision of injury.
    decoy@2: Let's map the full area of the incision.

### 20.2 (keyPhrase) — B와 다른 필드: ko, distractorsKo, blank
지금:
  en: Notify the surgeon, we may need a consult.
  ko: 집도의에게 알리세요, 협진이 필요할 수 있습니다.
  chunks: Notify the surgeon, / we may need / a consult / .
  goal: 2 · tag: 집도의 보고 · icon: bell
  why: Notify the surgeon으로 바로 알릴 대상을 먼저 말하고, we may need a consult로 이유와 가능성을 말해요. may는 확정이 아니고 협진 여부는 의사가 정해요.
  distractorsKo: ['집도의에게 알리세요, 사진이 필요할 수 있습니다.', '집도의에게 알리세요, 추가 처치가 필요할 수 있습니다.']
  blank: consult ← ['recount', 'refill', 'consult', 'reprint']
  decoy: a refill
    decoy@0: a refill we may need a consult.
    decoy@1: Notify the surgeon, a refill a consult.
    decoy@2: Notify the surgeon, we may need a refill.
검토 B가 본 옛 값:
  en: Notify the surgeon, we may need a consult.
  ko: 집도의에게 알리고 협진이 필요할 수 있습니다.
  chunks: Notify the surgeon, / we may need / a consult / .
  goal: 2 · tag: 집도의 보고 · icon: bell
  why: Notify the surgeon으로 바로 알릴 대상을 먼저 말하고, we may need a consult로 이유와 가능성을 말해요. may는 확정이 아니고 협진 여부는 의사가 정해요.
  distractorsKo: ['집도의에게 알리고 사진이 필요할 수 있습니다.', '집도의에게 알리고 추가 처치가 필요할 수 있습니다.']
  blank: consult ← ['recount', 'refill', 'consult', 'monitor']
  decoy: a refill

### 20.3 — B와 다른 필드: 없음
지금:
  en: There's more tissue damage than we expected.
  ko: 예상보다 조직 손상이 더 큽니다.
  chunks: There's more / tissue damage / than we expected / .
  goal: 1 · tag: 손상 보고 · icon: siren
  why: There's more ... than we expected는 더 크다는 비교를 than we expected로 기준에 맞대어 말해요. 예상을 넘었다는 점 자체가 알릴 이유예요.
  distractorsKo: ['예상보다 조직 손상이 더 깊습니다.', '예상보다 손상이 빨리 번집니다.']
  blank: expected ← ['counted', 'measured', 'charted', 'expected']
  decoy: than we counted
    decoy@0: than we counted tissue damage than we expected.
    decoy@1: There's more than we counted than we expected.
    decoy@2: There's more tissue damage than we counted.

### 20.4 — B와 다른 필드: chunks, decoy
지금:
  en: Let's assess the full extent of this electrical injury.
  ko: 이 전기 손상의 전체 범위를 평가합시다.
  chunks: Let's / assess / the full extent / of this electrical injury / .
  goal: 1 · tag: 전체 평가 · icon: magnify
  why: Let's assess는 같이 평가하자는 제안이고, the full extent of ...가 평가할 대상을 범위 전체로 못 박아요.
  distractorsKo: ['손상 범위를 평가하며 조명을 켭시다.', '손상 범위를 평가하게 장갑을 낍시다.']
  blank: extent ← ['extent', 'cause', 'source', 'history']
  decoy: of this routine injury
    decoy@0: of this routine injury assess the full extent of this electrical injury.
    decoy@1: Let's of this routine injury the full extent of this electrical injury.
    decoy@2: Let's assess of this routine injury of this electrical injury.
    decoy@3: Let's assess the full extent of this routine injury.
검토 B가 본 옛 값:
  en: Let's assess the full extent of this electrical injury.
  ko: 이 전기 손상의 전체 범위를 평가합시다.
  chunks: Let's assess / the full extent / of this electrical / injury / .
  goal: 1 · tag: 전체 평가 · icon: magnify
  why: Let's assess는 같이 평가하자는 제안이고, the full extent of ...가 평가할 대상을 범위 전체로 못 박아요.
  distractorsKo: ['손상 범위를 평가하며 조명을 켭시다.', '손상 범위를 평가하게 장갑을 낍시다.']
  blank: extent ← ['extent', 'cause', 'source', 'history']
  decoy: this routine

### 20.5 — B와 다른 필드: 없음
지금:
  en: I'll document the injury and notify the team.
  ko: 손상을 기록하고 팀에 알릴게요.
  chunks: I'll document / the injury / and notify / the team / .
  goal: 2 · tag: 기록·보고 · icon: pencil
  why: I'll document ... and notify ...는 내가 하겠다는 약속이고 기록과 보고를 and로 이어요. 기록이 먼저 나오지만 알리는 일을 미루라는 뜻은 아니에요.
  distractorsKo: ['손상을 찍고 팀에 알릴게요.', '손상 기록은 기관 절차에 따라 남깁니다.']
  blank: document ← ['measure', 'document', 'repeat', 'review']
  decoy: the schedule
    decoy@0: the schedule the injury and notify the team.
    decoy@1: I'll document the schedule and notify the team.
    decoy@2: I'll document the injury the schedule the team.
    decoy@3: I'll document the injury and notify the schedule.

### 뉘앙스 20·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-burn
    - w-extend
    - w-notify
    - w-surgeon
    cue: '순회간호사 → 선임 순회간호사: 화상이 패드 자리를 넘어 번져 있다. 침착하지만 지금 바로 집도의에게 알려야 하는 상황이라, 선임에게 분명히 말한다.'
    scale:
    - The burn looks bigger than the pad site.
    - The burn goes past the pad site; should we tell the surgeon?
    - The burn goes past the pad site; tell the surgeon now.
    answerAt: 2
    why: 화상이 패드 자리를 넘어 번졌다면 알릴지 묻는 것이 아니라 알려야 해요. 크기만 말하면 보고라는 행동이 빠지고, 알릴지 묻는 것은 시간을 쓰게 해요. 협진이 필요한지는 의사가 정하고, 간호사는 알리고 기록해요.
    example: The burn goes past the pad site; tell the surgeon now.
    exKo: 화상이 패드 자리를 넘었어요, 지금 집도의에게 알려요.

### 뉘앙스 20·1 context — B와 같음
지금:
    kind: context
    words:
    - w-injury
    - w-extend
    word: injury
    ko: 손상
    scenes:
    - who: 순회간호사 → 선임 순회간호사
      icon: me
      en: This injury goes beyond the pad site.
      ok: true
    - who: 위기 순간, 선임에게
      icon: me
      en: I wonder whether, in your experience, this injury might possibly be somewhat larger than the pad site, though I could be mistaken.
      fix: This injury goes past the pad site. Let's tell the surgeon.
      ok: false
    - who: 수술 기록
      icon: board
      en: Electrical injury extends beyond pad site; surgeon notified.
      ok: true
    why: 위기에서는 선임에게도 무엇을 봤고 무엇을 할지 짧게 말해요. 조심스럽게 길게 돌려 말하면 알려야 할 시간이 늦어져요.

### 뉘앙스 20·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-notify
    - w-surgeon
    - w-extend
    - w-injury
    who: 순회간호사 → 선임 순회간호사 · 손상 범위
    icon: me
    before:
    - ''
    - It's probably surface-level; I'll treat it after the case.
    - ''
    options:
    - Let's tell the surgeon now and note how far it extends.
    - It's probably surface-level; I'll treat it after the case.
    - I'll order the consult and tell the surgeon afterward.
    answer: Let's tell the surgeon now and note how far it extends.
    notes:
      Let's tell the surgeon now and note how far it extends.: 집도의에게 알리고 번진 범위를 기록하자는 말이라 간호사의 역할 안이다.
      It's probably surface-level; I'll treat it after the case.: 깊이를 모른 채 짐작으로 미루면 처치가 늦어지고, 처치는 의사가 정한다.
      I'll order the consult and tell the surgeon afterward.: 협진을 정하는 것은 의사이고, 먼저 알리지 않고 나중에 말하는 순서도 맞지 않다.
    why: 전기 손상이 번졌다면 먼저 집도의에게 알리고 범위를 기록해요. 협진이 필요한지와 처치는 의사가 정해요. 짐작으로 미루거나 먼저 정한 뒤 알리는 것은 맞지 않아요.
    ko: 집도의에게 지금 알리고 번진 범위를 기록해요

### order 20 — B와 같음
지금:
  ko 전기 손상 광범위 발견 4문장 순서 · why 화상이 패드 부위를 넘었다고 먼저 알리고, 집도의에게 바로 알리고, 범위를 그려 확인한 뒤, 기록과 팀 알림으로 닫아요.
  - This burn extends beyond the pad site. | 이 화상은 패드 부위를 넘어서 번져 있습니다 | 발견
  - Notify the surgeon, we may need a consult. | 집도의에게 알리세요, 협진이 필요할 수 있습니다 | 알림
  - Let's map the full area of injury. | 손상 범위 전체를 그려 봅시다 | 범위
  - I'll document it all and notify the team. | 전부 기록하고 팀에 알릴게요 | 기록

