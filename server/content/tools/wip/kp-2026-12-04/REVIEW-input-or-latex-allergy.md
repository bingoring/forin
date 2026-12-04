# or-latex-allergy — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 104개, 뉘앙스 49문항, order 15장. seed 바뀐 상황: [0, 1, 4, 6, 7, 9, 10, 11, 12, 14, 15, 16, 17, 19, 20].


## 0. 라텍스 알레르기 문진 — seed 바뀜, 전부 실음
- persona: Sandra Pruitt (45y / Female) · mood neutral · 솔직하고 협조적 · 자기 증상을 자세히 말한다 · role patient
- tagline: Rubber gloves sometimes bother my skin — does that count as a latex allergy?
- brief: 환자의 라텍스 알레르기 여부를 문진으로 확인하고 반응 양상을 파악하세요.
- goals: ['라텍스 알레르기 여부와 반응을 확인한다', '알레르기를 차트에 기록한다']
- keyPhrases: ['Tell me what happens when you touch latex.', "That definitely counts, and it's important we know.", "I'll flag your chart as a latex allergy."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 45y / Female · neutral · 솔직하고 협조적 · 자기 증상을 자세히 말한다
  - 옛 tagline: I break out in hives whenever I touch rubber gloves — does that count as an allergy?

### 0.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Tell me what happens when you touch latex.
  ko: 라텍스를 만지면 어떻게 되는지 말씀해 주세요.
  chunks: Tell me / what happens / when you touch / latex / .
  goal: 1 · tag: 증상 묻기 · icon: speech
  why: Tell me로 시작하는 열린 질문이라 환자가 반응을 자기 말로 길게 설명할 수 있어요.
  distractorsKo: ['라텍스를 만지면 어떻게 되는지 종이에 적어 주세요.', '라텍스는 장갑과 풍선에도 흔히 쓰여요.']
  blank: latex ← ['latex', 'nitrile', 'silicone', 'vinyl']
  decoy: when you wash
    decoy@0: when you wash what happens when you touch latex.
    decoy@1: Tell me when you wash when you touch latex.
    decoy@2: Tell me what happens when you wash latex.
    decoy@3: Tell me what happens when you touch when you wash.

### 0.1 — B와 다른 필드: 없음
지금:
  en: Do your hands turn red or itchy in rubber gloves?
  ko: 고무장갑을 끼면 손이 빨개지거나 가려우세요?
  chunks: Do / your hands / turn red or itchy / in rubber gloves / ?
  goal: 1 · tag: 증상 확인 · icon: magnify
  why: turn red or itchy로 피부 증상을 구체적으로 짚어 물어서 예·아니오로 답하기 쉬워요.
  distractorsKo: ['고무장갑을 끼면 손이 빨개지거나 가려운 걸 적어 두셨어요?', '고무장갑은 라텍스로 만든 것이 많아요.']
  blank: itchy ← ['sweaty', 'itchy', 'numb', 'cold']
  decoy: your arms
    decoy@0: your arms your hands turn red or itchy in rubber gloves?
    decoy@1: Do your arms turn red or itchy in rubber gloves?
    decoy@2: Do your hands your arms in rubber gloves?
    decoy@3: Do your hands turn red or itchy your arms?

### 0.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: That definitely counts, and it's important we know.
  ko: 그건 확실히 해당돼요, 저희가 아는 게 중요해요.
  chunks: That definitely counts, / and it's important / we know / .
  goal: 1 · tag: 알레르기 인정 · icon: check
  why: definitely와 it's important we know로 증상을 말해 준 것이 도움이 된다는 걸 분명히 해요.
  distractorsKo: ['그건 확실히 해당돼요, 저희가 묻는 게 중요해요.', '그건 확실히 해당돼요, 의사 선생님이 아는 게 중요해요.']
  blank: important ← ['lucky', 'normal', 'important', 'rare']
  decoy: and it's lucky
    decoy@0: and it's lucky and it's important we know.
    decoy@1: That definitely counts, and it's lucky we know.
    decoy@2: That definitely counts, and it's important and it's lucky.

### 0.3 — B와 다른 필드: chunks
지금:
  en: Hives after touching latex are a real allergy sign.
  ko: 라텍스를 만진 뒤 두드러기는 진짜 알레르기 징후예요.
  chunks: Hives / after touching latex / are / a real allergy sign / .
  goal: 1 · tag: 징후 설명 · icon: siren
  why: a real allergy sign에서 real이 '가벼운 피부 자극이 아니라'는 점을 강조해요.
  distractorsKo: ['두드러기는 피부에 붉게 도드라져 올라와요.', '땅콩을 먹은 뒤 두드러기는 진짜 알레르기 징후예요.']
  blank: allergy ← ['infection', 'bleeding', 'fever', 'allergy']
  decoy: after eating nuts
    decoy@0: after eating nuts after touching latex are a real allergy sign.
    decoy@1: Hives after eating nuts are a real allergy sign.
    decoy@2: Hives after touching latex after eating nuts a real allergy sign.
    decoy@3: Hives after touching latex are after eating nuts.
검토 B가 본 옛 값:
  en: Hives after touching latex are a real allergy sign.
  ko: 라텍스를 만진 뒤 두드러기는 진짜 알레르기 징후예요.
  chunks: Hives / after touching latex / are a real / allergy sign / .
  goal: 1 · tag: 징후 설명 · icon: siren
  why: a real allergy sign에서 real이 '가벼운 피부 자극이 아니라'는 점을 강조해요.
  distractorsKo: ['두드러기는 피부에 붉게 도드라져 올라와요.', '땅콩을 먹은 뒤 두드러기는 진짜 알레르기 징후예요.']
  blank: allergy ← ['infection', 'bleeding', 'fever', 'allergy']
  decoy: after eating nuts

### 0.4 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: I'll flag your chart as a latex allergy.
  ko: 차트에 라텍스 알레르기로 표시할게요.
  chunks: I'll flag / your chart / as a latex allergy / .
  goal: 2 · tag: 차트 표시 · icon: pushpin
  why: I'll flag로 지금 하려는 행동을 먼저 말해 환자가 표시 작업을 알고 안심해요.
  distractorsKo: ['손목 밴드에 라텍스 알레르기로 표시할게요.', '차트 알레르기 항목은 맨 위에 올라와요.']
  blank: latex ← ['latex', 'nut', 'drug', 'food']
  decoy: your bracelet
    decoy@0: your bracelet your chart as a latex allergy.
    decoy@1: I'll flag your bracelet as a latex allergy.
    decoy@2: I'll flag your chart your bracelet.
검토 B가 본 옛 값:
  en: I'll flag your chart as a latex allergy.
  ko: 차트에 라텍스 알레르기로 표시할게요.
  chunks: I'll flag / your chart / as a latex / allergy / .
  goal: 2 · tag: 차트 표시 · icon: pushpin
  why: I'll flag로 지금 하려는 행동을 먼저 말해 환자가 표시 작업을 알고 안심해요.
  distractorsKo: ['손목 밴드에 라텍스 알레르기로 표시할게요.', '차트 알레르기 항목은 맨 위에 올라와요.']
  blank: latex ← ['latex', 'nut', 'drug', 'food']
  decoy: your bracelet

### 0.5 — B와 다른 필드: 없음
지금:
  en: I'm noting the hives in your record too.
  ko: 두드러기도 기록에 함께 남길게요.
  chunks: I'm noting / the hives / in your record / too / .
  goal: 2 · tag: 기록 안내 · icon: pencil
  why: too를 끝에 붙여 이미 말한 알레르기 표시에 증상도 더한다는 뜻을 전해요.
  distractorsKo: ['복용 중인 약도 기록에 함께 남길게요.', '기록하기 전에 부위를 여쭤볼게요.']
  blank: hives ← ['cough', 'hives', 'nausea', 'dizziness']
  decoy: in your file
    decoy@0: in your file the hives in your record too.
    decoy@1: I'm noting in your file in your record too.
    decoy@2: I'm noting the hives in your file too.
    decoy@3: I'm noting the hives in your record in your file.

### 뉘앙스 0·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-red
    - w-itchy
    - w-hive
    cue: '환자: "라텍스 장갑을 만진 뒤에 손이 붉어지고 가렵고, 두드러기까지 올라와요." 이 중 가장 눈에 띄는 증상을 그대로 받아 적는다면?'
    scale:
    - My hands turn red and feel warm.
    - My hands get itchy and a bit sore.
    - I break out in hives.
    answerAt: 2
    why: 붉어지는 것, 가려운 것, 두드러기는 알레르기 반응으로서 점점 눈에 띄는 쪽이에요. 환자가 말한 증상 중 가장 눈에 띄는 것까지 빠뜨리지 않고 받아 적어야 차트가 정확해요.
    example: Do your hands turn red or itchy in rubber gloves?
    exKo: 고무장갑을 끼면 손이 빨개지거나 가려우세요?

### 뉘앙스 0·1 context — B와 같음
지금:
    kind: context
    words:
    - w-allergy
    word: allergy
    ko: 알레르기
    scenes:
    - who: 간호사 → 환자
      icon: me
      en: Let's treat it as a latex allergy and flag your chart.
      ok: true
    - who: 간호사 → 환자
      icon: me
      en: Your presentation is consistent with an IgE-mediated latex allergy.
      ok: false
      fix: Getting hives from latex can mean you have an allergy, so I'll note it in your chart.
    - who: 수술 기록
      icon: board
      en: 'Latex allergy: hives after glove contact.'
      ok: true
    why: 뜻은 셋 다 '알레르기'예요. 차트에는 짧은 임상 표현이 맞지만, 환자에게 'IgE-mediated' 같은 전문어를 풀이 없이 쓰면 못 알아듣고 겁먹어요. 환자에게는 일어난 일과 우리가 할 일을 쉬운 말로 말해요.

### 뉘앙스 0·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-note
    - w-hive
    - w-record
    who: 간호사 → 환자 · 두드러기 얘기를 기록에 남기며
    icon: me
    before:
    - ''
    - Hives noted in the record.
    - ''
    options:
    - That's a minor thing, but I'll write it down.
    - Hives noted in the record.
    - Your hives matter, so I'm adding them to your record too.
    answer: Your hives matter, so I'm adding them to your record too.
    notes:
      That's a minor thing, but I'll write it down.: '''minor''라고 깎아내려 환자가 다음에 증상을 말하지 않게 만든다.'
      Hives noted in the record.: 의료진끼리 쓰는 차트 문체라 환자에게는 차갑고, 왜 적는지 설명이 없다.
      Your hives matter, so I'm adding them to your record too.: 증상이 중요하다는 것과 기록에 남긴다는 행동을 쉬운 말로 함께 말해 준다.
    why: 환자가 말한 증상은 가볍게 넘기지 말고 왜 기록하는지 쉬운 말로 알려 주면, 환자가 다음에도 편하게 말해 줘요.
    ko: 두드러기도 중요하니 기록에 함께 남길게요

### order 0 — B와 같음
지금:
  ko 라텍스 알레르기 문진 4문장 순서 · why 먼저 만졌을 때의 반응을 묻고, 증상을 구체적으로 확인한 뒤, 그 말이 중요하다고 알려 주고, 마지막으로 차트에 표시한다고 알려요.
  - Tell me what happens when you touch latex. | 라텍스를 만지면 어떻게 되는지 말씀해 주세요 | 질문
  - When that happens, do your hands turn red or itchy? | 그럴 때 손이 빨개지거나 가려우세요? | 확인
  - That definitely counts, and it's important we know. | 그건 확실히 해당돼요, 저희가 아는 게 중요해요 | 인정
  - So I'll flag your chart as a latex allergy. | 그러니 차트에 라텍스 알레르기로 표시할게요 | 표시

## 1. 라텍스 프리 환경 준비 — seed 바뀜, 전부 실음
- persona: Tom Ellison (동료 간호사) · mood neutral · 체계적이고 꼼꼼함 · 절차를 점검하며 말한다 · role colleague
- tagline: I'm setting up this room for the next case — anything special I should know?
- brief: 라텍스 알레르기 환자를 위해 수술방을 latex-free 환경으로 준비하세요.
- goals: ['수술방을 latex-free로 세팅한다', '팀에 라텍스 프리 준비를 공유한다']
- keyPhrases: ["Let's stock only latex-free supplies in here.", "I'll double-check the cart before we start.", "Everyone entering needs to know it's a latex case."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 동료 간호사 · neutral · 체계적이고 꼼꼼함 · 절차를 점검하며 말한다
  - 옛 tagline: This one's a latex allergy — let's set up the room latex-free before anything comes in.

### 1.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Let's stock only latex-free supplies in here.
  ko: 여기는 라텍스 프리 물품만 비치합시다.
  chunks: Let's stock / only latex-free supplies / in here / .
  goal: 1 · tag: 물품 비치 · icon: board
  why: Let's...로 '우리'가 함께 하는 일로 말해 지시보다 협조 요청으로 들려요.
  distractorsKo: ['이 층엔 라텍스 프리 물품만 비치합시다.', '여기는 라텍스 프리 물품만 비치됐는지 봅시다.']
  blank: latex-free ← ['single-use', 'boxed', 'latex-free', 'reusable']
  decoy: Let's count
    decoy@0: Let's count only latex-free supplies in here.
    decoy@1: Let's stock Let's count in here.
    decoy@2: Let's stock only latex-free supplies Let's count.
검토 B가 본 옛 값:
  en: Let's stock only latex-free supplies in here.
  ko: 여기는 라텍스 프리 물품만 비치합시다.
  chunks: Let's stock / only latex-free / supplies / in here / .
  goal: 1 · tag: 물품 비치 · icon: board
  why: Let's...로 '우리'가 함께 하는 일로 말해 지시보다 협조 요청으로 들려요.
  distractorsKo: ['이 층엔 라텍스 프리 물품만 비치합시다.', '여기는 라텍스 프리 물품만 비치됐는지 봅시다.']
  blank: latex-free ← ['single-use', 'boxed', 'latex-free', 'reusable']
  decoy: Let's count

### 1.1 — B와 다른 필드: 없음
지금:
  en: Every glove box in this room needs to be latex-free.
  ko: 이 방 안의 장갑 상자는 전부 라텍스 프리여야 해요.
  chunks: Every glove box / in this room / needs to be / latex-free / .
  goal: 1 · tag: 범위 확인 · icon: board
  why: Every ...가 주어라 예외 없이 전부라는 점이 분명하고, needs to be로 요구 조건을 말해요.
  distractorsKo: ['이 구역 안의 장갑 상자는 전부 라텍스 프리여야 해요.', '이 방 장갑 상자가 전부 라텍스 프리인지 볼게요.']
  blank: latex-free ← ['opened', 'full', 'stacked', 'latex-free']
  decoy: of sterile gloves
    decoy@0: of sterile gloves in this room needs to be latex-free.
    decoy@1: Every glove box of sterile gloves needs to be latex-free.
    decoy@2: Every glove box in this room of sterile gloves latex-free.
    decoy@3: Every glove box in this room needs to be of sterile gloves.

### 1.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll double-check the cart before we start.
  ko: 시작하기 전에 카트를 다시 확인할게요.
  chunks: I'll double-check / the cart / before we start / .
  goal: 1 · tag: 사전 확인 · icon: check
  why: before we start로 확인이 시작보다 앞선다는 순서를 밝히고, double-check은 한 번 더 본다는 뜻이에요.
  distractorsKo: ['시작하기 전에 방 전체를 다시 확인할게요.', '오늘 쓸 물품은 아래 선반에 나왔어요.']
  blank: cart ← ['cart', 'lights', 'clock', 'thermostat']
  decoy: for the vendor
    decoy@0: for the vendor the cart before we start.
    decoy@1: I'll double-check for the vendor before we start.
    decoy@2: I'll double-check the cart for the vendor.

### 1.3 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Everyone entering needs to know it's a latex case.
  ko: 들어오는 사람마다 라텍스 케이스라는 걸 알아야 해요.
  chunks: Everyone entering / needs to know / it's / a latex case / .
  goal: 2 · tag: 팀 공지 · icon: bell
  why: Everyone entering이 주어라 들어오는 모든 사람에게 해당된다는 범위가 분명해요.
  distractorsKo: ['들어오는 사람마다 라텍스 케이스라는 걸 복창해야 해요.', '들어오는 사람마다 입구에서 신발 덮개를 써야 해요.']
  blank: latex ← ['trauma', 'latex', 'cardiac', 'pediatric']
  decoy: needs to wear
    decoy@0: needs to wear needs to know it's a latex case.
    decoy@1: Everyone entering needs to wear it's a latex case.
    decoy@2: Everyone entering needs to know needs to wear a latex case.
    decoy@3: Everyone entering needs to know it's needs to wear.
검토 B가 본 옛 값:
  en: Everyone entering needs to know it's a latex case.
  ko: 들어오는 사람마다 라텍스 케이스라는 걸 알아야 해요.
  chunks: Everyone entering / needs to know / it's a latex / case / .
  goal: 2 · tag: 팀 공지 · icon: bell
  why: Everyone entering이 주어라 들어오는 모든 사람에게 해당된다는 범위가 분명해요.
  distractorsKo: ['들어오는 사람마다 라텍스 케이스라는 걸 복창해야 해요.', '들어오는 사람마다 입구에서 신발 덮개를 써야 해요.']
  blank: latex ← ['trauma', 'latex', 'cardiac', 'pediatric']
  decoy: needs to wear

### 1.4 — B와 다른 필드: 없음
지금:
  en: This case is latex-free from now on.
  ko: 이 케이스는 지금부터 라텍스 프리예요.
  chunks: This case / is latex-free / from now on / .
  goal: 1 · tag: 환경 선언 · icon: lock
  why: from now on으로 이 시점부터 계속 유지된다는 뜻을 분명히 해요.
  distractorsKo: ['이 케이스는 지금부터 오전 첫 케이스예요.', '라텍스 프리 방은 문에 표지를 붙여요.']
  blank: latex-free ← ['closed', 'delayed', 'latex-free', 'paused']
  decoy: since this morning
    decoy@0: since this morning is latex-free from now on.
    decoy@1: This case since this morning from now on.
    decoy@2: This case is latex-free since this morning.

### 1.5 — B와 다른 필드: 없음
지금:
  en: I'll let the next team know before they come in.
  ko: 다음 팀에게도 들어오기 전에 알려 줄게요.
  chunks: I'll let / the next team / know / before they come in / .
  goal: 2 · tag: 다음 팀 공유 · icon: handshake2
  why: before they come in으로 알림이 입장보다 앞서야 한다는 순서를 밝혀요.
  distractorsKo: ['다음 팀에게도 알리기 전에 케이스 순서부터 볼게요.', '다음 팀은 이 방을 오후에 쓸 예정이에요.']
  blank: team ← ['patient', 'doctor', 'family', 'team']
  decoy: by phone
    decoy@0: by phone the next team know before they come in.
    decoy@1: I'll let by phone know before they come in.
    decoy@2: I'll let the next team by phone before they come in.
    decoy@3: I'll let the next team know by phone.

### 뉘앙스 1·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-doublecheck
    - w-cart
    - w-start
    cue: 동료가 카트 준비가 어디까지 됐는지 물었는데, 나는 확인을 아직 시작도 못 했을 때.
    scale:
    - I haven't started on the cart yet.
    - I checked part of the cart.
    - I double-checked the whole cart.
    answerAt: 0
    why: double-check는 이미 한 번 확인한 것을 다시 보는 일이라, 아직 시작도 안 했다면 쓰면 안 돼요. 보고는 실제로 한 만큼만 말해야 동료가 그 카트를 믿고 쓸 수 있어요.
    example: I'll double-check the cart before we start.
    exKo: 시작하기 전에 카트를 다시 확인할게요.

### 뉘앙스 1·1 context — B와 같음
지금:
    kind: context
    words:
    - w-latex
    word: latex
    ko: 라텍스
    scenes:
    - who: 간호사 → 동료
      icon: me
      en: Pursuant to our latex precautions policy, all latex-containing devices must be removed prior to case commencement.
      ok: false
      fix: This is a latex allergy case, so let's pull anything with latex before we start.
    - who: 간호사 → 동료
      icon: me
      en: Heads up — latex allergy case, so everything in here has to be latex-free.
      ok: true
    - who: 수술 기록
      icon: board
      en: 'Latex allergy case: room and cart set up latex-free.'
      ok: true
    why: 뜻은 셋 다 '라텍스'예요. 세팅하는 중에 동료에게는 짧게 상황과 할 일을 말해야 바로 움직여요. 정책 문구를 읽듯이 말하면 길고 늦어요.

### 뉘앙스 1·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-team
    - w-case
    who: 간호사 → 동료 · 다음 팀에게 알리겠다고
    icon: me
    before:
    - ''
    - Somebody should probably tell the next team.
    - ''
    options:
    - Everyone knows already, so there's no need to tell the next team.
    - I'll tell the next team about the latex case before they come in.
    - Somebody should probably tell the next team.
    answer: I'll tell the next team about the latex case before they come in.
    notes:
      Everyone knows already, so there's no need to tell the next team.: 다 안다고 가정하면 바로 다음에 들어올 팀이 모른 채 들어올 수 있다.
      I'll tell the next team about the latex case before they come in.: 누가 언제 알릴지 분명해서 다음 팀이 들어오기 전에 정보가 닿는다.
      Somebody should probably tell the next team.: 누가 할지 정하지 않아 아무도 알리지 않을 수 있다.
    why: 라텍스 케이스라는 정보는 다음 팀이 들어오기 전에 닿아야 해요. 내가 맡겠다고 분명히 말해야 빠지지 않아요.
    ko: 다음 팀에게 들어오기 전에 라텍스 케이스라고 알릴게요

### order 1 — B와 같음
지금:
  ko 라텍스 프리 준비 4문장 순서 · why 알레르기를 알리며 방을 라텍스 프리로 정하고, 그 기준을 장갑 상자에 적용한 뒤, 시작 전에 점검하고, 준비가 끝나면 다음 팀에도 알려요.
  - This one's a latex allergy, so let's stock only latex-free supplies in here. | 라텍스 알레르기라서 여기는 라텍스 프리 물품만 비치합시다 | 기준
  - That means every glove box in this room needs to be latex-free. | 그건 이 방 안의 장갑 상자가 전부 라텍스 프리여야 한다는 뜻이에요 | 적용
  - Before we start, I'll double-check the cart for all of that. | 시작하기 전에 그 모든 걸 카트에서 다시 확인할게요 | 점검
  - Once the cart is checked, I'll let the next team know before they come in. | 카트 확인이 끝나면 다음 팀에게 들어오기 전에 알려 줄게요 | 공유

## 2. 라텍스 프리 장갑 사용
- persona: Grace Han (동료 간호사) · mood neutral · 실용적이고 명료함 · 간단히 지시한다 · role colleague
- tagline: Grab the nitrile gloves for this case — no latex on the field at all.
- brief: 라텍스 프리 대체 장갑을 준비해 수술팀 전체가 사용하도록 확인하세요.
- goals: ['라텍스 프리 대체 장갑을 준비한다', '수술팀 전원의 사용을 확인한다']
- keyPhrases: ['These are nitrile, latex-free gloves.', 'Make sure every glove box in here is latex-free.', "I'll pull any latex gloves off the field."]

### 2.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: These are nitrile, latex-free gloves.
  ko: 이건 니트릴 재질의 라텍스 프리 장갑이에요.
  chunks: These are / nitrile, / latex-free gloves / .
  goal: 1 · tag: 재질 안내 · icon: bandage
  why: nitrile, latex-free로 재질과 라텍스 여부를 함께 말해 상대가 바로 안전한 장갑임을 알아요.
  distractorsKo: ['이건 니트릴 재질의 라텍스 프리 중간 사이즈예요.', '이건 오늘 들어온 라텍스 프리 장갑이에요.']
  blank: gloves ← ['gloves', 'drapes', 'gowns', 'covers']
  decoy: sterile gloves
    decoy@0: sterile gloves nitrile, latex-free gloves.
    decoy@1: These are sterile gloves latex-free gloves.
    decoy@2: These are nitrile, sterile gloves.
검토 B가 본 옛 값:
  en: These are nitrile, latex-free gloves.
  ko: 이건 니트릴 재질의 라텍스 프리 장갑이에요.
  chunks: These are nitrile, / latex-free / gloves / .
  goal: 1 · tag: 재질 안내 · icon: bandage
  why: nitrile, latex-free로 재질과 라텍스 여부를 함께 말해 상대가 바로 안전한 장갑임을 알아요.
  distractorsKo: ['이건 니트릴 재질의 라텍스 프리 중간 사이즈예요.', '이건 오늘 들어온 라텍스 프리 장갑이에요.']
  blank: gloves ← ['gloves', 'drapes', 'gowns', 'covers']
  decoy: for sterile use

## 3. 라텍스 함유 물품 파악
- persona: Nathan Reed (동료 간호사) · mood neutral · 신중하고 철저함 · 하나씩 확인하며 말한다 · role colleague
- tagline: Let's go through the tray — I want to know which of these still have latex in them.
- brief: 수술에 쓰일 물품 중 라텍스 함유 여부를 하나씩 확인해 걸러내세요.
- goals: ['라텍스 함유 물품을 식별한다', '대체 가능한 물품으로 교체한다']
- keyPhrases: ['Check the packaging for latex content.', "This tourniquet is latex — let's swap it out.", "I'll set aside anything we're unsure about."]

### 3.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: This tourniquet is latex — let's swap it out.
  ko: 이 지혈대는 라텍스예요 — 교체합시다.
  chunks: This tourniquet / is latex / — let's swap it out / .
  goal: 2 · tag: 교체 제안 · icon: redo
  why: Let's...로 같이 하자는 제안 꼴이라 지시보다 부드럽고, swap it out은 새것으로 바꿔 끼운다는 뜻이에요.
  distractorsKo: ['이 지혈대는 라텍스예요 — 교체품부터 찾읍시다.', '이 지혈대는 팔 위쪽에 감아서 써요.']
  blank: tourniquet ← ['clamp', 'retractor', 'scalpel', 'tourniquet']
  decoy: is reusable
    decoy@0: is reusable is latex — let's swap it out.
    decoy@1: This tourniquet is reusable — let's swap it out.
    decoy@2: This tourniquet is latex is reusable.
검토 B가 본 옛 값:
  en: This tourniquet is latex — let's swap it out.
  ko: 이 지혈대는 라텍스예요 — 교체합시다.
  chunks: This tourniquet / is latex / — let's swap / it out / .
  goal: 2 · tag: 교체 제안 · icon: redo
  why: Let's...로 같이 하자는 제안 꼴이라 지시보다 부드럽고, swap it out은 새것으로 바꿔 끼운다는 뜻이에요.
  distractorsKo: ['이 지혈대는 라텍스예요 — 교체품부터 찾읍시다.', '이 지혈대는 팔 위쪽에 감아서 써요.']
  blank: tourniquet ← ['clamp', 'retractor', 'scalpel', 'tourniquet']
  decoy: is reusable

### 뉘앙스 3·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-set
    - w-unsure
    who: 간호사 → 동료 · 확신 없는 물품을 두고
    icon: me
    before:
    - ''
    - I'll just use anything we're unsure about.
    - ''
    options:
    - I'll just use anything we're unsure about.
    - I'll set aside anything we're unsure about.
    - I'll put anything we're unsure about back on the shelf.
    answer: I'll set aside anything we're unsure about.
    notes:
      I'll just use anything we're unsure about.: 확신 없는 물품을 쓰면 라텍스 알레르기 환자에게 위험하다.
      I'll set aside anything we're unsure about.: 따로 빼 두어 쓰지 않고, 나중에 확인할 수 있다.
      I'll put anything we're unsure about back on the shelf.: 선반에 되돌리면 다음에 누가 확인 없이 다시 집어 올 수 있다.
    why: 확신이 없는 물품은 쓰지도 되돌려 놓지도 말고 따로 빼 두어요. 그래야 확인이 끝날 때까지 아무도 쓰지 않아요.
    ko: 확신 없는 건 전부 따로 빼 둘게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-set
    - w-aside
    - w-unsure
    who: 간호사 → 동료 · 확신 없는 물품을 두고
    icon: me
    before:
    - ''
    - I'll just use anything we're unsure about.
    - ''
    options:
    - I'll just use anything we're unsure about.
    - I'll set aside anything we're unsure about.
    - I'll put anything we're unsure about back on the shelf.
    answer: I'll set aside anything we're unsure about.
    notes:
      I'll just use anything we're unsure about.: 확신 없는 물품을 쓰면 라텍스 알레르기 환자에게 위험하다.
      I'll set aside anything we're unsure about.: 따로 빼 두어 쓰지 않고, 나중에 확인할 수 있다.
      I'll put anything we're unsure about back on the shelf.: 선반에 되돌리면 다음에 누가 확인 없이 다시 집어 올 수 있다.
    why: 확신이 없는 물품은 쓰지도 되돌려 놓지도 말고 따로 빼 두어요. 그래야 확인이 끝날 때까지 아무도 쓰지 않아요.
    ko: 확신 없는 건 전부 따로 빼 둘게요

## 4. 알레르기 경고 표지 — seed 바뀜, 전부 실음
- persona: Olivia Frost (동료 간호사) · mood neutral · 성실하고 규정 준수적 · 확인하며 실행한다 · role colleague
- tagline: Should we put anything up for the latex-allergy patient?
- brief: 라텍스 알레르기 경고 표지를 부착해 팀 전체가 인지하도록 하세요.
- goals: ['라텍스 경고 표지를 부착한다', '팀 전체가 알레르기를 인지하게 한다']
- keyPhrases: ['The latex allergy sign goes on the door.', 'This alerts anyone coming in to the room.', "I'll also note it on the whiteboard."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 동료 간호사 · neutral · 성실하고 규정 준수적 · 확인하며 실행한다
  - 옛 tagline: Let's post the latex allergy sign on the door so nobody brings latex in by mistake.

### 4.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: The latex allergy sign goes on the door.
  ko: 라텍스 알레르기 표지는 문에 붙여요.
  chunks: The latex allergy sign / goes / on the door / .
  goal: 1 · tag: 표지 위치 · icon: pushpin
  why: goes on the door로 표지의 고정된 자리를 말해 누가 봐도 어디 붙일지 분명해요.
  distractorsKo: ['접촉 격리 안내 표지는 문에 붙여요.', '라텍스 알레르기 표지는 빨간 글씨예요.']
  blank: allergy ← ['allergy', 'fire', 'exit', 'visitor']
  decoy: in the hall
    decoy@0: in the hall goes on the door.
    decoy@1: The latex allergy sign in the hall on the door.
    decoy@2: The latex allergy sign goes in the hall.
검토 B가 본 옛 값:
  en: The latex allergy sign goes on the door.
  ko: 라텍스 알레르기 표지는 문에 붙여요.
  chunks: The latex allergy sign / goes on / the door / .
  goal: 1 · tag: 표지 위치 · icon: pushpin
  why: goes on the door로 표지의 고정된 자리를 말해 누가 봐도 어디 붙일지 분명해요.
  distractorsKo: ['접촉 격리 안내 표지는 문에 붙여요.', '라텍스 알레르기 표지는 빨간 글씨예요.']
  blank: allergy ← ['allergy', 'fire', 'exit', 'visitor']
  decoy: in the hall

### 4.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: This alerts anyone coming in to the room.
  ko: 이건 방에 들어오는 누구에게든 알려 줘요.
  chunks: This alerts / anyone coming in / to the room / .
  goal: 2 · tag: 표지 기능 · icon: bell
  why: alerts anyone으로 표지가 사람을 향해 하는 일을 한 동사로 설명해요.
  distractorsKo: ['이건 방에 들어오는 누구에게든 시간을 알려 줘요.', '이건 복도를 지나는 누구에게든 알려 줘요.']
  blank: alerts ← ['greets', 'alerts', 'blocks', 'hides']
  decoy: This delays
    decoy@0: This delays anyone coming in to the room.
    decoy@1: This alerts This delays to the room.
    decoy@2: This alerts anyone coming in This delays.

### 4.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll also note it on the whiteboard.
  ko: 화이트보드에도 함께 적어 둘게요.
  chunks: I'll also / note it / on the whiteboard / .
  goal: 2 · tag: 추가 표시 · icon: pencil
  why: also로 이미 하는 일에 하나를 더한다는 뜻을 밝히고, note it은 간단히 적어 둔다는 가벼운 말이에요.
  distractorsKo: ['게시판에도 함께 적어 둘게요.', '화이트보드는 입구 옆 벽에 걸려요.']
  blank: note ← ['read', 'move', 'note', 'find']
  decoy: on a sticky note
    decoy@0: on a sticky note note it on the whiteboard.
    decoy@1: I'll also on a sticky note on the whiteboard.
    decoy@2: I'll also note it on a sticky note.

### 4.3 — B와 다른 필드: 없음
지금:
  en: Please read the sign before you come in.
  ko: 들어오기 전에 표지를 읽어 주세요.
  chunks: Please read / the sign / before you come in / .
  goal: 2 · tag: 읽기 요청 · icon: board
  why: Please read ... before ...로 요청과 시점을 한 문장에 담아 정중하게 말해요.
  distractorsKo: ['표지를 읽고 나서 손 소독을 해 주세요.', '표지는 문 바깥쪽에 붙어요.']
  blank: read ← ['wipe', 'move', 'copy', 'read']
  decoy: to the nurse
    decoy@0: to the nurse the sign before you come in.
    decoy@1: Please read to the nurse before you come in.
    decoy@2: Please read the sign to the nurse.

### 4.4 — B와 다른 필드: 없음
지금:
  en: I'm putting the sign on the door right now.
  ko: 지금 바로 문에 표지를 붙일게요.
  chunks: I'm putting / the sign / on the door / right now / .
  goal: 1 · tag: 진행 알림 · icon: play
  why: I'm putting처럼 진행형을 쓰면 지금 하는 중이라는 점이 곁의 사람에게 바로 전달돼요.
  distractorsKo: ['문에 붙인 표지는 케이스 끝까지 둘게요.', '지금 바로 벽에 표지를 붙일게요.']
  blank: putting ← ['putting', 'printing', 'painting', 'reading']
  decoy: on the wall
    decoy@0: on the wall the sign on the door right now.
    decoy@1: I'm putting on the wall on the door right now.
    decoy@2: I'm putting the sign on the wall right now.
    decoy@3: I'm putting the sign on the door on the wall.

### 4.5 — B와 다른 필드: 없음
지금:
  en: The whiteboard also shows today's latex case.
  ko: 화이트보드에도 오늘의 라텍스 케이스가 표시돼요.
  chunks: The whiteboard / also shows / today's latex case / .
  goal: 1 · tag: 상태 안내 · icon: board
  why: also로 표지 말고도 한 곳이 더 있다는 걸 알려 주고, today's는 오늘 한정이라는 뜻이에요.
  distractorsKo: ['화이트보드에도 오늘의 첫 케이스가 표시돼요.', '화이트보드에도 오늘의 청소 일정이 표시돼요.']
  blank: latex ← ['spine', 'latex', 'eye', 'hand']
  decoy: tomorrow's
    decoy@0: tomorrow's also shows today's latex case.
    decoy@1: The whiteboard tomorrow's today's latex case.
    decoy@2: The whiteboard also shows tomorrow's.

### 뉘앙스 4·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-anyone
    - w-alert
    - w-door
    cue: 동료가 "표지는 왜 문에 붙여요?" 하고 물어요. 표지의 목적을 말하려면?
    scale:
    - Tell the nurse standing beside you right now.
    - Tell the team who is working in the room.
    - Post it where anyone entering sees it.
    answerAt: 2
    why: 표지는 문밖에서도 읽혀서 들어오는 사람 누구에게든 알릴 수 있어요. 한 사람이나 방 안의 팀에게만 알리면 새로 들어오는 사람을 놓쳐요.
    example: This alerts anyone coming in to the room.
    exKo: 이건 방에 들어오는 누구에게든 알려 줘요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-anyone
    - w-alert
    - w-door
    cue: 문에 붙이는 표지는 방 안 사람들뿐 아니라 들어오려는 누구에게든 닿아야 해요. 이 목적을 가장 잘 말한 것은?
    scale:
    - Tell the nurse standing beside you right now.
    - Tell the team who is working in the room.
    - Post it where anyone entering sees it.
    answerAt: 2
    why: 표지는 문밖에서도 읽혀서 들어오는 사람 누구에게든 알릴 수 있어요. 한 사람이나 방 안의 팀에게만 알리면 새로 들어오는 사람을 놓쳐요.
    example: This alerts anyone coming in to the room.
    exKo: 이건 방에 들어오는 누구에게든 알려 줘요.

### 뉘앙스 4·1 context — B와 다름
지금:
    kind: context
    words:
    - w-door
    word: door
    ko: 문
    scenes:
    - who: 간호사 → 동료
      icon: me
      en: The sign's on the door, so everyone entering will see it.
      ok: true
    - who: 간호사 → 동료
      icon: me
      en: Per policy, signage shall be affixed to the door of the operating room whenever a latex allergy case is scheduled.
      ok: false
      fix: I'm putting the sign on the door right now.
    - who: 수술 기록
      icon: board
      en: Latex allergy sign placed on the door.
      ok: true
    why: 뜻은 셋 다 '문'이에요. 표지를 붙이면서 동료에게는 지금 하는 일만 짧게 말해요. 규정 문장을 읽듯이 말하면 길기만 해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-door
    word: door
    ko: 문
    scenes:
    - who: 간호사 → 동료
      icon: me
      en: The sign's on the door, so everyone entering will see it.
      ok: true
    - who: 간호사 → 동료
      icon: me
      en: Per policy, signage shall be affixed to the door of the operating room whenever a latex allergy case is scheduled.
      ok: false
      fix: I'm putting the sign on the door right now.
    - who: 수술 기록
      icon: board
      en: Latex allergy sign placed on the door.
      ok: true
    why: 뜻은 셋 다 '문'이에요. 지금 표지를 붙이는 동료에게는 하는 일만 짧게 말해요. 규정 문장을 읽듯이 말하면 길기만 해요.

### 뉘앙스 4·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-read
    who: 간호사 → 동료 · 표지를 읽고 들어오라고
    icon: me
    before:
    - ''
    - Read the sign, or don't come in.
    - ''
    options:
    - Please read the sign before you come in.
    - Read the sign, or don't come in.
    - You should have read the sign already.
    answer: Please read the sign before you come in.
    notes:
      Please read the sign before you come in.: 정중하게 해야 할 일 하나만 말해서 동료가 기분 상하지 않고 따른다.
      Read the sign, or don't come in.: 조건을 거는 말투라 같은 팀 동료에게 거칠게 들린다.
      You should have read the sign already.: 탓하는 말이라 지금 무엇을 해야 하는지 알려 주지 않는다.
    why: 같은 팀에게는 분명하게 말하되 정중한 부탁의 형태로 하면 서로 불편하지 않고 행동도 바로 따라와요.
    ko: 들어오기 전에 표지를 읽어 주세요

### order 4 — B와 같음
지금:
  ko 경고 표지 4문장 순서 · why 표지를 문에 붙이고, 그 표지가 들어오는 사람에게 알린다고 설명한 뒤, 이미 안에 있는 사람을 위해 화이트보드에도 적고, 둘 다 있으면 실수로 라텍스를 들이는 일이 없다고 정리해요.
  - I'm putting the latex allergy sign on the door right now. | 지금 바로 문에 라텍스 알레르기 표지를 붙일게요 | 부착
  - That alerts anyone coming in to the room. | 그건 방에 들어오는 누구에게든 알려 줘요 | 설명
  - For anyone already inside, I'll note it on the whiteboard too. | 이미 안에 있는 사람을 위해 화이트보드에도 적어 둘게요 | 기록
  - With both in place, no one should bring latex in by mistake. | 둘 다 있으면 누구도 실수로 라텍스를 들이지 않아요 | 목적

## 5. 아침 첫 케이스 배정
- persona: Gary Lund (54y / Male) · mood neutral · 궁금해하고 협조적 · 이유를 묻는다 · role patient
- tagline: They told me I'm scheduled first thing in the morning — is that because of my latex allergy?
- brief: 라텍스 알레르기 환자를 아침 첫 수술로 배정하는 이유를 환자에게 설명하세요.
- goals: ['첫 케이스 배정의 이유를 설명한다', '환자를 안심시키고 신뢰를 얻는다']
- keyPhrases: ['Being first lowers latex particles in the air.', 'The room is cleanest at the start of the day.', 'This is an extra step to keep you safe.']

### 5.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: The room is cleanest at the start of the day.
  ko: 방은 하루가 시작될 때 가장 깨끗해요.
  chunks: The room / is / cleanest / at the start of the day / .
  goal: 1 · tag: 이유 설명 · icon: bulb
  why: 최상급 cleanest와 at the start로 어느 시점이 가장 좋은지 비교해서 알려요.
  distractorsKo: ['방은 하루가 시작될 때 가장 조용해요.', '방은 하루가 시작될 때 가장 서늘해요.']
  blank: cleanest ← ['quietest', 'coldest', 'brightest', 'cleanest']
  decoy: at the start of the week
    decoy@0: at the start of the week is cleanest at the start of the day.
    decoy@1: The room at the start of the week cleanest at the start of the day.
    decoy@2: The room is at the start of the week at the start of the day.
    decoy@3: The room is cleanest at the start of the week.
검토 B가 본 옛 값:
  en: The room is cleanest at the start of the day.
  ko: 방은 하루가 시작될 때 가장 깨끗해요.
  chunks: The room / is cleanest / at the start / of the day / .
  goal: 1 · tag: 이유 설명 · icon: bulb
  why: 최상급 cleanest와 at the start로 어느 시점이 가장 좋은지 비교해서 알려요.
  distractorsKo: ['방은 하루가 시작될 때 가장 조용해요.', '방은 하루가 시작될 때 가장 서늘해요.']
  blank: cleanest ← ['quietest', 'coldest', 'brightest', 'cleanest']
  decoy: of the week

### 5.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: This is an extra step to keep you safe.
  ko: 이건 환자분을 안전하게 지키기 위한 추가 단계예요.
  chunks: This / is / an extra step / to keep you safe / .
  goal: 2 · tag: 안심 안내 · icon: shield
  why: extra step으로 번거롭지만 환자를 위한 일이라는 점을 먼저 인정해서 이해를 구해요.
  distractorsKo: ['이건 환자분을 편안하게 모시기 위한 추가 단계예요.', '이건 환자분을 안전하게 지키기 위한 추가 서류예요.']
  blank: safe ← ['safe', 'warm', 'calm', 'busy']
  decoy: for the surgeon
    decoy@0: for the surgeon is an extra step to keep you safe.
    decoy@1: This for the surgeon an extra step to keep you safe.
    decoy@2: This is for the surgeon to keep you safe.
    decoy@3: This is an extra step for the surgeon.
검토 B가 본 옛 값:
  en: This is an extra step to keep you safe.
  ko: 이건 환자분을 안전하게 지키기 위한 추가 단계예요.
  chunks: This is / an extra step / to keep you / safe / .
  goal: 2 · tag: 안심 안내 · icon: shield
  why: extra step으로 번거롭지만 환자를 위한 일이라는 점을 먼저 인정해서 이해를 구해요.
  distractorsKo: ['이건 환자분을 편안하게 모시기 위한 추가 단계예요.', '이건 환자분을 안전하게 지키기 위한 추가 서류예요.']
  blank: safe ← ['safe', 'warm', 'calm', 'busy']
  decoy: for the surgeon

### 5.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Latex dust settles overnight, so there's less in the air in the morning.
  ko: 라텍스 먼지는 밤새 가라앉아서 아침에는 공기 중에 적어요.
  chunks: Latex dust settles overnight, / so there's less / in the air / in the morning / .
  goal: 2 · tag: 이유 설명 · icon: bulb
  why: dust가 밤새 가라앉는다는 사실을 앞에 두고, so there's less in the air로 아침에 입자가 적은 이유를 설명해요. 가장 안전하다고 단정하지 않고 적다고만 말해요.
  distractorsKo: ['라텍스 먼지는 밤새 가라앉아서 아침에는 방이 한가해요.', '라텍스 먼지는 밤새 가라앉아서 아침에는 방이 조용해요.']
  blank: settles ← ['rises', 'floats', 'settles', 'spreads']
  decoy: for them
    decoy@0: for them so there's less in the air in the morning.
    decoy@1: Latex dust settles overnight, for them in the air in the morning.
    decoy@2: Latex dust settles overnight, so there's less for them in the morning.
    decoy@3: Latex dust settles overnight, so there's less in the air for them.
검토 B가 본 옛 값:
  en: Latex dust settles overnight, so morning is safest for you.
  ko: 라텍스 먼지는 밤새 가라앉아서 아침이 가장 안전해요.
  chunks: Latex dust settles overnight, / so morning / is safest / for you / .
  goal: 2 · tag: 이유 설명 · icon: bulb
  why: so로 앞의 이유와 뒤의 결론을 이어 먼지가 가라앉는다는 근거가 왜 아침 일정으로 이어지는지 보여 줘요.
  distractorsKo: ['라텍스 먼지는 밤새 가라앉아서 아침이 가장 조용해요.', '라텍스 먼지는 밤새 가라앉아서 아침이 가장 한가해요.']
  blank: settles ← ['rises', 'floats', 'settles', 'spreads']
  decoy: for them

### 5.5 — B와 다른 필드: chunks
지금:
  en: Thank you for trusting us with this extra step.
  ko: 이 추가 단계를 믿고 따라 주셔서 감사해요.
  chunks: Thank you / for trusting us / with / this extra step / .
  goal: 2 · tag: 감사 · icon: star
  why: Thank you for -ing us는 상대가 해 준 행동을 짚어 감사하는 꼴이라 협조에 대한 인사로 자연스러워요.
  distractorsKo: ['이 추가 단계를 기다려 주셔서 감사해요.', '이 추가 서류를 작성해 주셔서 감사해요.']
  blank: extra ← ['quick', 'long', 'big', 'extra']
  decoy: for waiting
    decoy@0: for waiting for trusting us with this extra step.
    decoy@1: Thank you for waiting with this extra step.
    decoy@2: Thank you for trusting us for waiting this extra step.
    decoy@3: Thank you for trusting us with for waiting.
검토 B가 본 옛 값:
  en: Thank you for trusting us with this extra step.
  ko: 이 추가 단계를 믿고 따라 주셔서 감사해요.
  chunks: Thank you / for trusting us / with this extra / step / .
  goal: 2 · tag: 감사 · icon: star
  why: Thank you for -ing us는 상대가 해 준 행동을 짚어 감사하는 꼴이라 협조에 대한 인사로 자연스러워요.
  distractorsKo: ['이 추가 단계를 기다려 주셔서 감사해요.', '이 추가 서류를 작성해 주셔서 감사해요.']
  blank: extra ← ['quick', 'long', 'big', 'extra']
  decoy: for waiting

## 6. 과일 교차반응 식품력 — seed 바뀜, 전부 실음
- persona: Beth Callahan (42y / Female) · mood worried · 관찰력 있고 솔직함 · 증상을 떠올리며 말한다 · role patient
- tagline: Bananas and avocado make my mouth itch — could that be related to my latex allergy?
- brief: 라텍스-과일 교차반응 가능성을 식품력으로 사정해 알레르기 위험을 평가하세요.
- goals: ['교차반응 식품력을 사정한다', '라텍스 알레르기 위험을 평가해 기록한다']
- keyPhrases: ['Banana and avocado can cross-react with latex.', 'Tell me about any other foods that bother you.', 'This helps us gauge your latex allergy risk.']
- 바뀐 seed 필드: tagline
  - 옛 persona: 42y / Female · worried · 관찰력 있고 솔직함 · 증상을 떠올리며 말한다
  - 옛 tagline: Now that you mention it, bananas and avocado make my mouth itch — is that related?

### 6.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Banana and avocado can cross-react with latex.
  ko: 바나나와 아보카도는 라텍스와 교차반응할 수 있어요.
  chunks: Banana and avocado / can cross-react / with latex / .
  goal: 1 · tag: 교차반응 · icon: lab
  why: can cross-react처럼 can을 써서 반드시 그런 건 아니지만 가능성이 있다는 정도로 말해요.
  distractorsKo: ['키위와 밤은 라텍스와 교차반응할 수 있어요.', '바나나와 아보카도는 열대 지방에서 많이 길러요.']
  blank: latex ← ['latex', 'plastic', 'water', 'soap']
  decoy: can ripen
    decoy@0: can ripen can cross-react with latex.
    decoy@1: Banana and avocado can ripen with latex.
    decoy@2: Banana and avocado can cross-react can ripen.

### 6.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Tell me about any other foods that bother you.
  ko: 불편하게 만드는 다른 음식이 있으면 말씀해 주세요.
  chunks: Tell me / about / any other foods / that bother you / .
  goal: 1 · tag: 식품력 묻기 · icon: magnify
  why: Tell me about any other ...로 열린 요청을 해서 환자가 떠오르는 것을 자유롭게 말하게 해요.
  distractorsKo: ['불편하게 만드는 다른 음식이 있으면 적어 주세요.', '불편하게 만드는 다른 음식이 있으면 표시해 주세요.']
  blank: foods ← ['drinks', 'foods', 'pets', 'smells']
  decoy: about any other pets
    decoy@0: about any other pets about any other foods that bother you.
    decoy@1: Tell me about any other pets any other foods that bother you.
    decoy@2: Tell me about about any other pets that bother you.
    decoy@3: Tell me about any other foods about any other pets.

### 6.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: This helps us gauge your latex allergy risk.
  ko: 이건 라텍스 알레르기 위험을 가늠하는 데 도움이 돼요.
  chunks: This helps us / gauge / your latex allergy risk / .
  goal: 2 · tag: 목적 설명 · icon: bulb
  why: This helps us...로 질문의 목적을 밝히면 환자가 캐묻는다고 느끼지 않고 협조하기 쉬워요.
  distractorsKo: ['이건 라텍스 장갑 사이즈를 고르는 데 도움이 돼요.', '이건 수술 시작 시간을 미리 정하는 데 도움이 돼요.']
  blank: latex ← ['nut', 'dust', 'latex', 'pollen']
  decoy: your pain risk
    decoy@0: your pain risk gauge your latex allergy risk.
    decoy@1: This helps us your pain risk your latex allergy risk.
    decoy@2: This helps us gauge your pain risk.
검토 B가 본 옛 값:
  en: This helps us gauge your latex allergy risk.
  ko: 이건 라텍스 알레르기 위험을 가늠하는 데 도움이 돼요.
  chunks: This helps us / gauge your latex allergy / risk / .
  goal: 2 · tag: 목적 설명 · icon: bulb
  why: This helps us...로 질문의 목적을 밝히면 환자가 캐묻는다고 느끼지 않고 협조하기 쉬워요.
  distractorsKo: ['이건 라텍스 장갑 사이즈를 고르는 데 도움이 돼요.', '이건 수술 시작 시간을 미리 정하는 데 도움이 돼요.']
  blank: latex ← ['nut', 'dust', 'latex', 'pollen']
  decoy: gauge your pain

### 6.3 — B와 다른 필드: chunks
지금:
  en: Do kiwi or chestnuts ever bother your mouth too?
  ko: 키위나 밤도 입을 불편하게 한 적 있나요?
  chunks: Do / kiwi or chestnuts / ever bother / your mouth too / ?
  goal: 1 · tag: 식품력 묻기 · icon: magnify
  why: Do ... ever ...?로 경험이 한 번이라도 있었는지 가볍게 물어 부담 없이 답하게 해요.
  distractorsKo: ['키위나 밤도 입이 불편했다고 접수지에 쓰셨나요?', '이런 반응은 보통 먹은 직후에 나타나요.']
  blank: chestnuts ← ['cabbage', 'pretzels', 'noodles', 'chestnuts']
  decoy: or peanuts
    decoy@0: or peanuts kiwi or chestnuts ever bother your mouth too?
    decoy@1: Do or peanuts ever bother your mouth too?
    decoy@2: Do kiwi or chestnuts or peanuts your mouth too?
    decoy@3: Do kiwi or chestnuts ever bother or peanuts?
검토 B가 본 옛 값:
  en: Do kiwi or chestnuts ever bother your mouth too?
  ko: 키위나 밤도 입을 불편하게 한 적 있나요?
  chunks: Do kiwi / or chestnuts / ever bother / your mouth too / ?
  goal: 1 · tag: 식품력 묻기 · icon: magnify
  why: Do ... ever ...?로 경험이 한 번이라도 있었는지 가볍게 물어 부담 없이 답하게 해요.
  distractorsKo: ['키위나 밤도 입이 불편했다고 접수지에 쓰셨나요?', '이런 반응은 보통 먹은 직후에 나타나요.']
  blank: chestnuts ← ['cabbage', 'pretzels', 'noodles', 'chestnuts']
  decoy: or peanuts

### 6.4 — B와 다른 필드: chunks
지금:
  en: Reacting to these foods raises your latex allergy risk.
  ko: 이 음식들에 반응하면 라텍스 알레르기 위험이 높아져요.
  chunks: Reacting / to these foods / raises / your latex allergy risk / .
  goal: 2 · tag: 위험 설명 · icon: chartup
  why: raises your risk처럼 결과를 위험의 증가로 말해 단정하지 않고도 중요성을 전달해요.
  distractorsKo: ['이 음식들에 반응하면 라텍스 알레르기 기록이 남아요.', '이 음식들에 반응하면 마취과에 라텍스 알레르기를 알려야 해요.']
  blank: foods ← ['foods', 'drinks', 'soaps', 'plants']
  decoy: to these pets
    decoy@0: to these pets to these foods raises your latex allergy risk.
    decoy@1: Reacting to these pets raises your latex allergy risk.
    decoy@2: Reacting to these foods to these pets your latex allergy risk.
    decoy@3: Reacting to these foods raises to these pets.
검토 B가 본 옛 값:
  en: Reacting to these foods raises your latex allergy risk.
  ko: 이 음식들에 반응하면 라텍스 알레르기 위험이 높아져요.
  chunks: Reacting / to these foods / raises your latex allergy / risk / .
  goal: 2 · tag: 위험 설명 · icon: chartup
  why: raises your risk처럼 결과를 위험의 증가로 말해 단정하지 않고도 중요성을 전달해요.
  distractorsKo: ['이 음식들에 반응하면 라텍스 알레르기 기록이 남아요.', '이 음식들에 반응하면 마취과에 라텍스 알레르기를 알려야 해요.']
  blank: foods ← ['foods', 'drinks', 'soaps', 'plants']
  decoy: to these pets

### 6.5 — B와 다른 필드: 없음
지금:
  en: I'm recording this food history in your chart.
  ko: 이 식품력을 차트에 기록할게요.
  chunks: I'm recording / this food history / in your chart / .
  goal: 2 · tag: 기록 안내 · icon: pencil
  why: I'm recording처럼 진행형으로 지금 적는다고 말해 환자가 자기 정보가 어떻게 쓰이는지 알게 해요.
  distractorsKo: ['기록하기 전에 한 번 읽어 드릴게요.', '이 식품력은 의사도 함께 봐요.']
  blank: food ← ['drug', 'food', 'family', 'travel']
  decoy: on your wristband
    decoy@0: on your wristband this food history in your chart.
    decoy@1: I'm recording on your wristband in your chart.
    decoy@2: I'm recording this food history on your wristband.

### 뉘앙스 6·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-bother
    - w-react
    - w-kiwi
    cue: '환자: "키위를 먹으면 입이 조금 불편한 정도예요." 이 말에 가장 가까운 한 줄은?'
    scale:
    - It bothers my mouth a little.
    - My mouth reacts every time.
    - I react to it all over.
    answerAt: 0
    why: 환자가 '조금 불편한 정도'라고 했다면 가장 약한 'bother' 쪽이에요. 반응이라고 키워 적지도, 그냥 넘기지도 말고 환자가 말한 세기만큼 받아 적어요.
    example: Do kiwi or chestnuts ever bother your mouth too?
    exKo: 키위나 밤도 입을 불편하게 한 적 있나요?

### 뉘앙스 6·1 context — B와 같음
지금:
    kind: context
    words:
    - w-food
    word: food
    ko: 음식
    scenes:
    - who: 간호사 → 환자
      icon: me
      en: Dietary antigens that cross-react with latex proteins include certain foods.
      ok: false
      fix: Some foods, like banana and avocado, can set off the same kind of reaction as latex.
    - who: 간호사 → 환자
      icon: me
      en: Tell me about any foods that bother your mouth too.
      ok: true
    - who: 수술 기록
      icon: board
      en: 'Food history: mouth irritation after banana and avocado.'
      ok: true
    why: 뜻은 셋 다 '음식'이에요. 환자에게 'cross-react' 같은 전문어를 풀이 없이 쓰면 못 알아들어요. 먹어 본 경험을 쉽게 묻고, 쉬운 말로 설명해요.

### 뉘앙스 6·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-kiwi
    - w-chestnut
    - w-bother
    who: 간호사 → 환자 · 키위와 밤을 물으며
    icon: me
    before:
    - ''
    - Any kiwi or chestnut cross-reactivity on your part?
    - ''
    options:
    - You don't have trouble with kiwi or chestnuts, do you?
    - Do kiwi or chestnuts ever bother your mouth too?
    - Any kiwi or chestnut cross-reactivity on your part?
    answer: Do kiwi or chestnuts ever bother your mouth too?
    notes:
      You don't have trouble with kiwi or chestnuts, do you?: '''아니죠?''로 끝나서 환자가 있었다고 말하기 어렵다. 있었던 증상을 못 듣게 된다.'
      Do kiwi or chestnuts ever bother your mouth too?: '''아니죠?''처럼 답을 정해 두지 않아 환자가 실제 경험을 편하게 말할 수 있다.'
      Any kiwi or chestnut cross-reactivity on your part?: 전문어라 환자가 무슨 뜻인지 모른다.
    why: 식품력은 답을 정해 두지 않고 있는 그대로 말하도록 묻고, 전문어는 풀어서 써요.
    ko: 키위나 밤도 입을 불편하게 한 적 있나요?
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-kiwi
    - w-chestnut
    - w-bother
    who: 간호사 → 환자 · 키위와 밤을 물으며
    icon: me
    before:
    - ''
    - Any kiwi or chestnut cross-reactivity on your part?
    - ''
    options:
    - You don't have trouble with kiwi or chestnuts, do you?
    - Do kiwi or chestnuts ever bother your mouth too?
    - Any kiwi or chestnut cross-reactivity on your part?
    answer: Do kiwi or chestnuts ever bother your mouth too?
    notes:
      You don't have trouble with kiwi or chestnuts, do you?: '''아니죠?''로 끝나서 환자가 있었다고 말하기 어렵다. 있었던 증상을 못 듣게 된다.'
      Do kiwi or chestnuts ever bother your mouth too?: 열린 질문이라 환자가 실제 경험을 편하게 말할 수 있다.
      Any kiwi or chestnut cross-reactivity on your part?: 전문어라 환자가 무슨 뜻인지 모른다.
    why: 식품력은 환자가 있는 그대로 말하도록 열린 질문으로 묻고, 전문어는 풀어서 써요.
    ko: 키위나 밤도 입을 불편하게 한 적 있나요?

### order 6 — B와 같음
지금:
  ko 과일 교차반응 식품력 4문장 순서 · why 교차반응을 설명하고, 다른 음식을 열린 질문으로 묻고, 떠올리기 쉽게 키위·밤을 예로 다시 묻고, 들은 내용을 차트에 기록한다고 알려요.
  - Banana and avocado can cross-react with latex. | 바나나와 아보카도는 라텍스와 교차반응할 수 있어요 | 설명
  - Tell me about any other foods that bother you. | 불편하게 만드는 다른 음식이 있으면 말씀해 주세요 | 질문
  - To help you remember, do kiwi or chestnuts ever bother your mouth? | 떠올리기 쉽게 여쭤보면, 키위나 밤이 입을 불편하게 한 적 있나요? | 예시
  - I'll record all of that in your chart. | 그 모든 걸 차트에 기록할게요 | 기록

## 7. 라텍스 함유 기구 대체 — seed 바뀜, 전부 실음
- persona: Derek Yoon (동료 간호사) · mood neutral · 성실하지만 서두름 · 물품을 꺼내며 확인을 구한다 · role colleague
- tagline: I'm opening the drain pack for this case — is everything in here okay to use?
- brief: 라텍스 함유 기구를 확인하고 대체 물품을 확보해 수술 준비를 완료하세요.
- goals: ['라텍스 함유 기구를 대체 물품으로 교체한다', '수술 필드의 라텍스 프리를 최종 확인한다']
- keyPhrases: ["This drain contains latex, so we can't use it.", "I've got a silicone alternative ready.", 'Let me confirm every item on the field is latex-free.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 동료 간호사 · neutral · 대비가 철저함 · 준비 상황을 보고한다
  - 옛 tagline: The catheter and drain in this pack are latex — I'm pulling latex-free replacements now.

### 7.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: This drain contains latex, so we can't use it.
  ko: 이 배액관은 라텍스를 함유해서 쓸 수 없어요.
  chunks: This drain / contains latex, / so we can't / use it / .
  goal: 1 · tag: 사용 불가 · icon: lock
  why: so we can't use it으로 이유(라텍스 함유)와 결론(사용 불가)을 한 문장에 묶어 지시하지 않고도 설득해요.
  distractorsKo: ['이 배액관은 포장이 뜯겨서 쓸 수 없어요.', '이 배액관은 유통기한이 지나서 쓸 수 없어요.']
  blank: latex ← ['silver', 'copper', 'latex', 'lead']
  decoy: is damaged,
    decoy@0: is damaged, contains latex, so we can't use it.
    decoy@1: This drain is damaged, so we can't use it.
    decoy@2: This drain contains latex, is damaged, use it.
    decoy@3: This drain contains latex, so we can't is damaged,.

### 7.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I've got a silicone alternative ready.
  ko: 실리콘 대체품을 준비해 뒀어요.
  chunks: I've got / a silicone alternative / ready / .
  goal: 1 · tag: 대체품 준비 · icon: gear
  why: I've got ... ready의 현재완료 꼴이 이미 준비를 마쳤다는 점을 강조해요.
  distractorsKo: ['실리콘 대체품을 주문해 뒀어요.', '실리콘 대체품은 창고에 요청했어요.']
  blank: silicone ← ['steel', 'glass', 'ceramic', 'silicone']
  decoy: in the drawer
    decoy@0: in the drawer a silicone alternative ready.
    decoy@1: I've got in the drawer ready.
    decoy@2: I've got a silicone alternative in the drawer.

### 7.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let me confirm every item on the field is latex-free.
  ko: 필드 위 물품이 전부 라텍스 프리인지 확인할게요.
  chunks: Let me confirm / every item / on the field / is latex-free / .
  goal: 2 · tag: 전수 확인 · icon: check
  why: Let me로 '제가 하겠다'고 먼저 말한 뒤 every item으로 하나도 빼지 않는 범위를 밝혀요.
  distractorsKo: ['오늘 쓸 물품이 전부 라텍스 프리인지 확인할게요.', '필드 위 물품은 소독한 뒤 차례차례 놓여요.']
  blank: latex-free ← ['latex-free', 'wrapped', 'open', 'dry']
  decoy: for the case
    decoy@0: for the case every item on the field is latex-free.
    decoy@1: Let me confirm for the case on the field is latex-free.
    decoy@2: Let me confirm every item for the case is latex-free.
    decoy@3: Let me confirm every item on the field for the case.

### 7.3 — B와 다른 필드: 없음
지금:
  en: The catheter in this pack is latex, so I'm swapping it.
  ko: 이 포장의 카테터는 라텍스라서 교체할게요.
  chunks: The catheter / in this pack / is latex, / so I'm swapping it / .
  goal: 1 · tag: 교체 알림 · icon: redo
  why: so로 앞의 이유(라텍스)와 뒤의 행동(교체)을 이어 왜 바꾸는지 곁의 사람이 바로 알게 해요.
  distractorsKo: ['이 포장의 카테터는 라텍스라서 폐기함에 넣을게요.', '이 포장의 카테터는 짧아서 교체할게요.']
  blank: swapping ← ['packing', 'swapping', 'taping', 'stacking']
  decoy: is expired,
    decoy@0: is expired, in this pack is latex, so I'm swapping it.
    decoy@1: The catheter is expired, is latex, so I'm swapping it.
    decoy@2: The catheter in this pack is expired, so I'm swapping it.
    decoy@3: The catheter in this pack is latex, is expired,.

### 7.4 — B와 다른 필드: 없음
지금:
  en: I found a latex-free replacement for the drain.
  ko: 배액관 대체용으로 라텍스 프리 제품을 찾았어요.
  chunks: I found / a latex-free replacement / for the drain / .
  goal: 1 · tag: 상태 보고 · icon: check
  why: I found a ... replacement처럼 과거형으로 이미 구했다는 사실만 짧게 전해요.
  distractorsKo: ['배액관 대체용으로 라텍스 프리 제품을 아직 찾는 중이에요.', '배액관 대체용 라텍스 프리 제품을 요청했어요.']
  blank: replacement ← ['receipt', 'reminder', 'replacement', 'report']
  decoy: from the vendor
    decoy@0: from the vendor a latex-free replacement for the drain.
    decoy@1: I found from the vendor for the drain.
    decoy@2: I found a latex-free replacement from the vendor.

### 7.5 — B와 다른 필드: 없음
지금:
  en: Every item is confirmed latex-free and ready for the case.
  ko: 모든 물품이 라텍스 프리로 확인됐고 케이스 준비가 됐어요.
  chunks: Every item / is confirmed / latex-free / and ready / for the case / .
  goal: 2 · tag: 준비 완료 · icon: check
  why: is confirmed ... and ready처럼 수동태와 and로 확인과 준비 완료를 한 번에 알려요.
  distractorsKo: ['모든 물품이 라텍스 프리로 표시됐고 케이스 준비가 됐어요.', '모든 물품이 라텍스 프리로 확인됐고 케이스 준비는 거의 됐어요.']
  blank: confirmed ← ['ordered', 'delivered', 'signed', 'confirmed']
  decoy: but not ready
    decoy@0: but not ready is confirmed latex-free and ready for the case.
    decoy@1: Every item but not ready latex-free and ready for the case.
    decoy@2: Every item is confirmed but not ready and ready for the case.
    decoy@3: Every item is confirmed latex-free but not ready for the case.
    decoy@4: Every item is confirmed latex-free and ready but not ready.

### 뉘앙스 7·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-find
    - w-replacement
    - w-ready
    - w-confirm
    cue: 라텍스 프리 교체품을 막 찾았을 뿐, 아직 가져오지는 않았어요.
    scale:
    - I've found a replacement.
    - The replacement is ready.
    - Every item is confirmed latex-free.
    answerAt: 0
    why: '''found''는 찾았다는 사실뿐이고, ''ready''는 손에 쥐고 바로 쓸 수 있다는 뜻이며, ''confirmed''는 라텍스 프리인지 확인까지 끝났다는 뜻이에요. 보고는 실제 단계만큼만 말해요.'
    example: I found a latex-free replacement for the drain.
    exKo: 배액관 대체용으로 라텍스 프리 제품을 찾았어요.

### 뉘앙스 7·1 context — B와 같음
지금:
    kind: context
    words:
    - w-alternative
    word: alternative
    ko: 대체품
    scenes:
    - who: 간호사 → 동료
      icon: me
      en: I've got a silicone alternative ready for the drain.
      ok: true
    - who: 수술 기록
      icon: board
      en: Latex drain replaced with silicone alternative.
      ok: true
    - who: 간호사 → 동료
      icon: me
      en: An alternative modality devoid of natural rubber latex constituents has been procured.
      ok: false
      fix: I've got a silicone alternative ready.
    why: 뜻은 셋 다 '대체품'이에요. 교체하는 중에 동료에게는 짧게 무엇이 준비됐는지만 말해요. 어려운 말로 늘어놓으면 알아듣기 힘들어요.

### 뉘앙스 7·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-catheter
    - w-pack
    - w-swap
    - w-latex
    who: 간호사 → 동료 · 카테터를 교체하며
    icon: me
    before:
    - ''
    - This catheter is probably fine, so I'm leaving it.
    - ''
    options:
    - The catheter in this pack is latex, so I'm swapping it.
    - This catheter is probably fine, so I'm leaving it.
    - The catheter in this pack is latex, so someone should swap it.
    answer: The catheter in this pack is latex, so I'm swapping it.
    notes:
      The catheter in this pack is latex, so I'm swapping it.: 교체한다는 행동과 이유를 분명히 말한다.
      This catheter is probably fine, so I'm leaving it.: 라텍스를 확인하지 않고 쓰겠다는 말이라 알레르기 환자에게 위험하다.
      The catheter in this pack is latex, so someone should swap it.: 사실은 같지만 누가 바꿀지 정하지 않아 교체가 미뤄진다.
    why: 라텍스인 물품을 찾았다면 이유와 함께 내가 바꾸겠다고 분명히 말해야 교체가 빠지지 않아요.
    ko: 이 포장의 카테터는 라텍스라서 교체할게요

### order 7 — B와 같음
지금:
  ko 라텍스 기구 대체 4문장 순서 · why 쓸 수 없는 물품을 알리고, 대체품이 준비됐다고 말하고, 교체 뒤 필드 전체를 확인하고, 준비가 끝났다고 알려요.
  - This drain contains latex, so we can't use it. | 이 배액관은 라텍스를 함유해서 쓸 수 없어요 | 알림
  - I've got a silicone alternative ready for it. | 그걸 대신할 실리콘 대체품을 준비해 뒀어요 | 대체
  - After that swap, let me confirm every item on the field is latex-free. | 교체한 뒤 필드 위 물품이 전부 라텍스 프리인지 확인할게요 | 확인
  - Every item is confirmed latex-free and ready for the case. | 모든 물품이 라텍스 프리로 확인됐고 케이스 준비가 됐어요 | 완료

## 8. 이전 라텍스 반응 병력
- persona: Monica Steele (51y / Female) · mood anxious · 조심스럽고 경계함 · 과거 경험을 상세히 말한다 · role patient
- tagline: Last time in the hospital I had a scary reaction — my throat felt tight after they examined me.
- brief: 환자의 이전 라텍스 반응 병력을 상세히 사정해 중증도를 파악하세요.
- goals: ['이전 라텍스 반응의 중증도를 사정한다', '병력을 정확히 기록하고 팀에 알린다']
- keyPhrases: ['Tell me exactly what happened last time.', 'Did you need any emergency treatment for that?', "A throat reaction is serious — we'll take extra care."]

### 8.4 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: Were they wearing latex gloves when they examined you?
  ko: 진찰할 때 라텍스 장갑을 끼고 있었나요?
  chunks: Were they wearing / latex gloves / when / they examined you / ?
  goal: 1 · tag: 접촉 묻기 · icon: magnify
  why: Were they wearing ...?로 진찰한 사람이 낀 장갑을 묻고, when they examined you로 어느 때인지 짚어 라텍스 접촉이 있었는지 알아봐요.
  distractorsKo: ['진찰할 때 라텍스 장갑을 보셨나요?', '진찰할 때는 보통 설압자와 불빛을 써요.']
  blank: examined ← ['examined', 'covered', 'cleaned', 'measured']
  decoy: your throat
    decoy@0: your throat latex gloves when they examined you?
    decoy@1: Were they wearing your throat when they examined you?
    decoy@2: Were they wearing latex gloves your throat they examined you?
    decoy@3: Were they wearing latex gloves when your throat?
검토 B가 본 옛 값:
  en: Was your throat examined right after the reaction started?
  ko: 반응이 시작된 직후에 목을 진찰받으셨나요?
  chunks: Was your throat / examined / right after / the reaction started / ?
  goal: 1 · tag: 진찰 묻기 · icon: magnify
  why: right after로 시점을 붙여 반응 직후에 어떤 대응이 있었는지 정확히 물어요.
  distractorsKo: ['반응이 시작된 직후 목 진찰 결과지가 있나요?', '목 진찰은 보통 설압자와 불빛으로 해요.']
  blank: examined ← ['examined', 'covered', 'cleaned', 'measured']
  decoy: before the reaction started

## 9. 팀 라텍스 프리 공지 — seed 바뀜, 전부 실음
- persona: Steve Barron (스크럽 간호사) · mood neutral · 바쁘고 실무적 · 시작 전에 확인할 것을 묻는다 · role colleague
- tagline: The team's almost all here — anything before we get started?
- brief: 수술팀 전원에게 라텍스 프리 케이스임을 명확히 공지하고 확인을 받으세요.
- goals: ['팀 전원에게 라텍스 프리 케이스를 공지한다', '각자 물품 확인을 하도록 확인받는다']
- keyPhrases: ['This is a latex-free case for everyone in the room.', 'Please check your gloves and supplies before entering.', 'Speak up if you spot anything with latex.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회 간호사 · neutral · 리더십 있고 명료함 · 팀 앞에서 브리핑한다
  - 옛 tagline: Before we bring the patient in, everyone needs to hear this is a strict latex-free case.

### 9.0 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: This is a latex-free case for everyone in the room.
  ko: 이건 방 안 모두가 지켜야 하는 라텍스 프리 케이스예요.
  chunks: This is / a latex-free case / for everyone / in the room / .
  goal: 1 · tag: 케이스 선언 · icon: bell
  why: for everyone in the room으로 대상을 방 안 모두로 잡아 한 사람의 일이 아니라 팀 전체의 약속임을 밝혀요.
  distractorsKo: ['이건 복도까지 모두가 지켜야 하는 라텍스 프리 케이스예요.', '이건 방 안 모두가 지켜야 하는 격리 케이스예요.']
  blank: case ← ['shift', 'floor', 'case', 'break']
  decoy: a teaching case
    decoy@0: a teaching case a latex-free case for everyone in the room.
    decoy@1: This is a teaching case for everyone in the room.
    decoy@2: This is a latex-free case a teaching case in the room.
    decoy@3: This is a latex-free case for everyone a teaching case.
검토 B가 본 옛 값:
  en: This is a latex-free case for everyone in the room.
  ko: 이건 방 안 모두를 위한 라텍스 프리 케이스예요.
  chunks: This is / a latex-free case / for everyone / in the room / .
  goal: 1 · tag: 케이스 선언 · icon: bell
  why: for everyone in the room으로 대상을 방 안 모두로 잡아 한 사람의 일이 아니라 팀 전체의 약속임을 밝혀요.
  distractorsKo: ['이건 복도까지 모두를 위한 라텍스 프리 케이스예요.', '이건 방 안 모두를 위한 격리 케이스예요.']
  blank: case ← ['shift', 'floor', 'case', 'break']
  decoy: a teaching case

### 9.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Please check your gloves and supplies before entering.
  ko: 들어오기 전에 장갑과 물품을 확인해 주세요.
  chunks: Please check / your gloves and supplies / before entering / .
  goal: 1 · tag: 확인 요청 · icon: check
  why: Please check ... before entering처럼 요청과 시점을 짧게 붙여 들어오기 전에 할 일을 분명히 해요.
  distractorsKo: ['장갑과 물품을 확인하기 전에 문 옆에 모아 주세요.', '장갑과 물품은 늘 입구 옆 선반에 둬요.']
  blank: supplies ← ['schedule', 'badge', 'coat', 'supplies']
  decoy: your badge and mask
    decoy@0: your badge and mask your gloves and supplies before entering.
    decoy@1: Please check your badge and mask before entering.
    decoy@2: Please check your gloves and supplies your badge and mask.

### 9.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Speak up if you spot anything with latex.
  ko: 라텍스가 있는 걸 발견하면 소리 내 말해 주세요.
  chunks: Speak up / if you spot / anything with latex / .
  goal: 2 · tag: 발언 요청 · icon: mic
  why: Speak up은 눈치 보지 말고 소리 내 말하라는 뜻이라 문제를 숨기지 않게 북돋워요.
  distractorsKo: ['라텍스가 있는 걸 발견하도록 눈을 크게 떠 주세요.', '라텍스는 고무로 된 작은 부품에도 쓰여요.']
  blank: latex ← ['latex', 'nitrile', 'cotton', 'vinyl']
  decoy: if you drop
    decoy@0: if you drop if you spot anything with latex.
    decoy@1: Speak up if you drop anything with latex.
    decoy@2: Speak up if you spot if you drop.

### 9.3 — B와 다른 필드: 없음
지금:
  en: Before we bring the patient in, everyone needs to hear this.
  ko: 환자분을 모시기 전에 다들 이걸 들어야 해요.
  chunks: Before we bring / the patient in, / everyone needs / to hear this / .
  goal: 1 · tag: 공지 요청 · icon: bell
  why: Before we bring ... in으로 환자가 오기 전이라는 시점을 앞세워 공지가 먼저라는 순서를 밝혀요.
  distractorsKo: ['환자분을 모시기 전에 다들 이걸 읽어야 해요.', '환자분을 모시기 전에 다들 마스크를 써야 해요.']
  blank: hear ← ['wear', 'hear', 'sign', 'carry']
  decoy: to sign this
    decoy@0: to sign this the patient in, everyone needs to hear this.
    decoy@1: Before we bring to sign this everyone needs to hear this.
    decoy@2: Before we bring the patient in, to sign this to hear this.
    decoy@3: Before we bring the patient in, everyone needs to sign this.

### 9.4 — B와 다른 필드: 없음
지금:
  en: This is a strict latex-free case, so please double-check everything.
  ko: 이건 엄격한 라텍스 프리 케이스니 전부 다시 확인해 주세요.
  chunks: This is / a strict latex-free case, / so please / double-check everything / .
  goal: 1 · tag: 엄격 안내 · icon: lock
  why: strict로 예외가 없다는 점을 먼저 말하고, so please로 그에 따른 행동을 부드럽게 요청해요.
  distractorsKo: ['이건 엄격한 라텍스 프리 케이스라 오늘 첫 순서예요.', '이건 엄격한 라텍스 프리 케이스니 전부 확인했는지 알려 주세요.']
  blank: strict ← ['small', 'short', 'strict', 'late']
  decoy: wait outside
    decoy@0: wait outside a strict latex-free case, so please double-check everything.
    decoy@1: This is wait outside so please double-check everything.
    decoy@2: This is a strict latex-free case, wait outside double-check everything.
    decoy@3: This is a strict latex-free case, so please wait outside.

### 9.5 — B와 다른 필드: chunks
지금:
  en: Thank you all for speaking up about the latex case.
  ko: 라텍스 케이스에 대해 말해 주셔서 다들 감사해요.
  chunks: Thank you all / for speaking up / about / the latex case / .
  goal: 2 · tag: 감사 · icon: star
  why: Thank you all for -ing로 고마운 행동을 짚어 말하면 다음에도 말하기 쉬운 분위기가 돼요.
  distractorsKo: ['라텍스 케이스에 대해 기다려 주셔서 다들 감사해요.', '라텍스 케이스에 대해 들어 주셔서 다들 감사해요.']
  blank: speaking ← ['waiting', 'staying', 'working', 'speaking']
  decoy: for staying late
    decoy@0: for staying late for speaking up about the latex case.
    decoy@1: Thank you all for staying late about the latex case.
    decoy@2: Thank you all for speaking up for staying late the latex case.
    decoy@3: Thank you all for speaking up about for staying late.
검토 B가 본 옛 값:
  en: Thank you all for speaking up about the latex case.
  ko: 라텍스 케이스에 대해 말해 주셔서 다들 감사해요.
  chunks: Thank you all / for speaking up / about the latex / case / .
  goal: 2 · tag: 감사 · icon: star
  why: Thank you all for -ing로 고마운 행동을 짚어 말하면 다음에도 말하기 쉬운 분위기가 돼요.
  distractorsKo: ['라텍스 케이스에 대해 기다려 주셔서 다들 감사해요.', '라텍스 케이스에 대해 들어 주셔서 다들 감사해요.']
  blank: speaking ← ['waiting', 'staying', 'working', 'speaking']
  decoy: for staying late

### 뉘앙스 9·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-strict
    - w-doublecheck
    - w-case
    cue: 아침 회의에서 오늘 케이스 가운데 하나가 라텍스 프리라는 것만 먼저 알려 둘 때예요.
    scale:
    - This is a latex-free case.
    - Please double-check for latex.
    - This is a strict latex-free case, double-check all.
    answerAt: 0
    why: 공지의 세기는 상황의 무게에 맞춰요. 사실만 전하는 말, 확인을 부탁하는 말, 엄격한 케이스라며 전부 다시 확인하라는 말은 점점 세져요.
    example: This is a strict latex-free case, so please double-check everything.
    exKo: 이건 엄격한 라텍스 프리 케이스니 전부 다시 확인해 주세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-strict
    - w-doublecheck
    - w-case
    cue: 팀에 알려야 하는데, 지금은 라텍스 프리 케이스라는 사실만 짧게 전하면 되는 때예요.
    scale:
    - This is a latex-free case.
    - Please double-check for latex.
    - This is a strict latex-free case, double-check all.
    answerAt: 0
    why: 공지의 세기는 상황의 무게에 맞춰요. 사실만 전하는 말, 확인을 부탁하는 말, 엄격한 케이스라며 전부 다시 확인하라는 말은 점점 세져요.
    example: This is a strict latex-free case, so please double-check everything.
    exKo: 이건 엄격한 라텍스 프리 케이스니 전부 다시 확인해 주세요.

### 뉘앙스 9·1 context — B와 같음
지금:
    kind: context
    words:
    - w-everyone
    word: everyone
    ko: 모두
    scenes:
    - who: 간호사 → 팀
      icon: me
      en: 'Heads up, everyone: latex-free case, so check before you touch anything.'
      ok: true
    - who: 간호사 → 팀
      icon: me
      en: Hi everyone! Just a gentle little reminder that this is a latex-free case, so if you wouldn't mind checking your gloves, that would be lovely.
      ok: false
      fix: Everyone, this is a latex-free case — please check your gloves and supplies.
    - who: 수술 기록
      icon: board
      en: 'Team briefed: everyone aware of the latex-free case.'
      ok: true
    why: 뜻은 셋 다 '모두'예요. 안전에 관한 공지는 모두에게 분명하게 해야 해요. 돌려 말하거나 눈치를 보면 꼭 하지 않아도 되는 일처럼 들려요.

### 뉘앙스 9·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-speak
    - w-spot
    - w-anything
    who: 간호사 → 팀 · 라텍스가 보이면 알려 달라고
    icon: me
    before:
    - ''
    - Fix it yourself quietly if you spot anything with latex.
    - ''
    options:
    - Speak up if you spot anything with latex.
    - Fix it yourself quietly if you spot anything with latex.
    - If anything has latex, I'm sure someone will notice.
    answer: Speak up if you spot anything with latex.
    notes:
      Speak up if you spot anything with latex.: 발견하는 즉시 밖으로 알려 달라는 분명한 요청이다.
      Fix it yourself quietly if you spot anything with latex.: 혼자 조용히 처리하면 팀이 같은 물품을 다시 쓰거나 다른 물품을 확인하지 못한다.
      If anything has latex, I'm sure someone will notice.: 누군가 알아차리겠지 하는 기대라 요청이 아니다.
    why: 라텍스가 보이면 팀 모두가 알아야 하니, 소리 내어 말해 달라고 분명히 요청해요.
    ko: 라텍스가 있는 걸 발견하면 소리 내 말해 주세요

### order 9 — B와 다름
지금:
  ko 팀 라텍스 프리 공지 4문장 순서 · why 환자가 오기 전에 주의를 모으고, 라텍스 프리 케이스라고 알린 뒤, 그걸 염두에 두고 장갑과 물품을 확인해 달라고 하고, 그 안에서 라텍스를 발견하면 바로 말해 달라고 해요.
  - Before we bring the patient in, everyone needs to hear this. | 환자분을 모시기 전에 다들 이걸 들어야 해요 | 집중
  - This is a latex-free case for everyone in the room. | 이건 방 안 모두가 지켜야 하는 라텍스 프리 케이스예요 | 공지
  - With that in mind, please check your gloves and supplies before entering. | 그걸 염두에 두고 들어오기 전에 장갑과 물품을 확인해 주세요 | 요청
  - Speak up as soon as you spot anything with latex in them. | 그 안에서 라텍스가 있는 걸 발견하면 바로 말해 주세요 | 발언
검토 B가 본 옛 order:
  ko 팀 라텍스 프리 공지 4문장 순서 · why 환자가 오기 전에 주의를 모으고, 라텍스 프리 케이스라고 알린 뒤, 그걸 염두에 두고 장갑과 물품을 확인해 달라고 하고, 그 안에서 라텍스를 발견하면 바로 말해 달라고 해요.
  - Before we bring the patient in, everyone needs to hear this. | 환자분을 모시기 전에 다들 이걸 들어야 해요 | 집중
  - This is a latex-free case for everyone in the room. | 이건 방 안 모두를 위한 라텍스 프리 케이스예요 | 공지
  - With that in mind, please check your gloves and supplies before entering. | 그걸 염두에 두고 들어오기 전에 장갑과 물품을 확인해 주세요 | 요청
  - Speak up as soon as you spot anything with latex in them. | 그 안에서 라텍스가 있는 걸 발견하면 바로 말해 주세요 | 발언

## 10. 약병 고무마개 위험 — seed 바뀜, 전부 실음
- persona: Angela Ford (동료 간호사) · mood worried · 세심하고 주의 깊음 · 확신이 없을 때 묻는다 · role colleague
- tagline: Before I draw this up — is this vial's stopper okay for our latex patient?
- brief: 약병 고무마개의 라텍스 위험을 인지하고 안전한 약물 준비 방법을 확인하세요.
- goals: ['약병 고무마개의 라텍스 위험을 인지한다', '안전한 약물 준비 방법을 적용한다']
- keyPhrases: ["That stopper contains latex — don't spike it.", "Let's use a latex-free vial or remove the stopper.", "I'll double-check every medication we draw up."]
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 동료 간호사 · worried · 세심하고 주의 깊음 · 위험을 짚어 알린다
  - 옛 tagline: Watch that vial — the rubber stopper has latex, so let's draw up differently for this patient.

### 10.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: That stopper contains latex — don't spike it.
  ko: 그 마개는 라텍스를 함유하니 꽂지 마세요.
  chunks: That stopper / contains latex / — don't spike it / .
  goal: 1 · tag: 사용 금지 · icon: lock
  why: don't spike it의 부정 명령으로 금지할 행동을 분명히 하고, 대시 앞에 이유를 먼저 밝혀요.
  distractorsKo: ['그 마개는 오염돼 있으니 꽂지 마세요.', '그 마개는 이미 열려 있으니 꽂지 마세요.']
  blank: stopper ← ['stopper', 'syringe', 'needle', 'sponge']
  decoy: That tubing
    decoy@0: That tubing contains latex — don't spike it.
    decoy@1: That stopper That tubing — don't spike it.
    decoy@2: That stopper contains latex That tubing.

### 10.1 — B와 다른 필드: en, ko, chunks, why, distractorsKo, blank
지금:
  en: Let's use a latex-free vial or check with pharmacy.
  ko: 라텍스 프리 약병을 쓰거나 약제부에 확인합시다.
  chunks: Let's use / a latex-free vial / or check / with pharmacy / .
  goal: 1 · tag: 대안 제시 · icon: handshake2
  why: Let's use ... or check with pharmacy로 바로 쓸 수 있는 길과 물어볼 곳을 함께 제시해요. 라텍스 프리 약병이 없거나 성분이 분명하지 않으면 마개를 벗기지 말고 약제부에 확인해요.
  distractorsKo: ['라텍스 프리 약병을 쓰거나 약제부에 반납합시다.', '라텍스 프리 약병을 쓰기 전에 마개를 닦읍시다.']
  blank: vial ← ['glove', 'vial', 'drape', 'catheter']
  decoy: Let's warm
    decoy@0: Let's warm a latex-free vial or check with pharmacy.
    decoy@1: Let's use Let's warm or check with pharmacy.
    decoy@2: Let's use a latex-free vial Let's warm with pharmacy.
    decoy@3: Let's use a latex-free vial or check Let's warm.
검토 B가 본 옛 값:
  en: Let's use a latex-free vial or remove the stopper.
  ko: 라텍스 프리 약병을 쓰거나 마개를 제거합시다.
  chunks: Let's use / a latex-free vial / or remove / the stopper / .
  goal: 1 · tag: 대안 제시 · icon: handshake2
  why: Let's use ... or ...로 선택지를 둘 제시해 상대가 따를 수 있는 길을 열어 줘요.
  distractorsKo: ['라텍스 프리 약병을 쓰거나 새 약병을 요청합시다.', '라텍스 프리 약병을 쓰기 전에 마개를 닦읍시다.']
  blank: vial ← ['tray', 'vial', 'bag', 'glove']
  decoy: Let's warm

### 10.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll double-check every medication we draw up.
  ko: 뽑아 올리는 약물마다 다시 확인할게요.
  chunks: I'll double-check / every medication / we draw up / .
  goal: 2 · tag: 확인 알림 · icon: check
  why: every medication we draw up에서 we draw up이 앞말을 꾸며 어떤 약물인지 한정해요.
  distractorsKo: ['약장 안의 약물마다 다시 확인할게요.', '뽑아 올리는 약물은 케이스 뒤 정리돼요.']
  blank: medication ← ['schedule', 'drawer', 'medication', 'shift']
  decoy: every needle
    decoy@0: every needle every medication we draw up.
    decoy@1: I'll double-check every needle we draw up.
    decoy@2: I'll double-check every medication every needle.

### 10.3 — B와 다른 필드: 없음
지금:
  en: Watch that vial — the rubber stopper has latex.
  ko: 그 약병을 조심하세요 — 고무마개에 라텍스가 있어요.
  chunks: Watch / that vial / — the rubber stopper / has latex / .
  goal: 1 · tag: 주의 환기 · icon: siren
  why: Watch는 눈여겨보라는 짧은 명령이라 급할 때 쓰기 좋고, 대시 뒤에 이유를 붙여요.
  distractorsKo: ['그 약병을 조심하세요 — 유리 입구가 깨져 있어요.', '그 약병은 뚜껑 색이 다른 약이라 눈에 띄어요.']
  blank: latex ← ['glue', 'dust', 'ink', 'latex']
  decoy: is cracked
    decoy@0: is cracked that vial — the rubber stopper has latex.
    decoy@1: Watch is cracked — the rubber stopper has latex.
    decoy@2: Watch that vial is cracked has latex.
    decoy@3: Watch that vial — the rubber stopper is cracked.

### 10.4 — B와 다른 필드: chunks
지금:
  en: We need a latex-free vial for this medication.
  ko: 이 약물에는 라텍스 프리 약병이 필요해요.
  chunks: We need / a latex-free vial / for this medication / .
  goal: 1 · tag: 필요 안내 · icon: board
  why: We need a ... for this ...로 필요한 물품과 그 용도를 한 문장에 짝지어 알려요.
  distractorsKo: ['이 약물은 냉장고에서 꺼내 쓰는 약이에요.', '이 약물은 마취과에서 가져온 거예요.']
  blank: latex-free ← ['latex-free', 'reusable', 'refillable', 'disposable']
  decoy: for the record
    decoy@0: for the record a latex-free vial for this medication.
    decoy@1: We need for the record for this medication.
    decoy@2: We need a latex-free vial for the record.
검토 B가 본 옛 값:
  en: We need a latex-free vial for this medication.
  ko: 이 약물에는 라텍스 프리 약병이 필요해요.
  chunks: We need / a latex-free / vial / for this medication / .
  goal: 1 · tag: 필요 안내 · icon: board
  why: We need a ... for this ...로 필요한 물품과 그 용도를 한 문장에 짝지어 알려요.
  distractorsKo: ['이 약물은 냉장고에서 꺼내 쓰는 약이에요.', '이 약물은 마취과에서 가져온 거예요.']
  blank: latex-free ← ['latex-free', 'reusable', 'refillable', 'disposable']
  decoy: for the record

### 10.5 — B와 다른 필드: en, ko, chunks, icon, why, decoy, distractorsKo, blank
지금:
  en: This vial is latex-free, so I'll add it to the bag.
  ko: 이 약병은 라텍스 프리라서 수액백에 섞을게요.
  chunks: This vial / is latex-free, / so I'll add it / to the bag / .
  goal: 2 · tag: 진행 알림 · icon: pill
  why: This vial is latex-free를 먼저 말해 근거를 밝히고, so I'll add it으로 그래서 쓰겠다고 이어요. 라텍스 프리가 확인된 약병만 수액백에 넣어요.
  distractorsKo: ['이 약병은 라텍스 프리라서 따로 정리할게요.', '수액백 입구는 약을 넣는 곳과 꽂는 곳이 따로 있어요.']
  blank: vial ← ['bracelet', 'vial', 'tape', 'clamp']
  decoy: while we wait
    decoy@0: while we wait is latex-free, so I'll add it to the bag.
    decoy@1: This vial while we wait so I'll add it to the bag.
    decoy@2: This vial is latex-free, while we wait to the bag.
    decoy@3: This vial is latex-free, so I'll add it while we wait.
검토 B가 본 옛 값:
  en: I'll remove the stopper before I spike the bag.
  ko: 수액백에 꽂기 전에 마개를 제거할게요.
  chunks: I'll remove / the stopper / before I spike / the bag / .
  goal: 2 · tag: 진행 알림 · icon: pencil
  why: before I ...로 두 동작의 순서를 밝혀 마개 제거가 꽂기보다 먼저임을 알려요.
  distractorsKo: ['주사기로 뽑기 전에 마개를 제거할게요.', '마개를 뗀 약병은 따로 모아 둘게요.']
  blank: stopper ← ['bracelet', 'stopper', 'tape', 'clamp']
  decoy: before I hang

### 뉘앙스 10·0 pair — B와 다름
지금:
    kind: pair
    words:
    - w-draw
    - w-spike
    - w-medication
    - w-bag
    pairs:
    - - draw up
      - the medication
    - - spike
      - the bag
    decoys:
    - the tourniquet
    why: draw up은 약병의 약을 주사기로 '뽑아 올리는' 일이라 the medication과, spike는 수액백 입구에 연결구를 '꽂는' 일이라 the bag과 짝이에요.
검토 B가 본 옛 값:
    kind: pair
    words:
    - w-draw
    - w-spike
    - w-medication
    - w-bag
    pairs:
    - - draw up
      - the medication
    - - spike
      - the bag
    decoys:
    - the sign
    why: draw up은 약병의 약을 주사기로 '뽑아 올리는' 일이라 the medication과, spike는 수액백 입구에 연결구를 '꽂는' 일이라 the bag과 짝이에요.

### 뉘앙스 10·1 context — B와 같음
지금:
    kind: context
    words:
    - w-vial
    word: vial
    ko: 약병
    scenes:
    - who: 간호사 → 동료
      icon: me
      en: A vial of this medication has a stopper made with natural rubber latex, which can cause reactions in people with a latex allergy, so please keep that in mind when you draw up.
      ok: false
      fix: Watch that vial — the stopper has latex.
    - who: 간호사 → 동료
      icon: me
      en: Is this vial latex-free? I don't see a label.
      ok: true
    - who: 수술 기록
      icon: board
      en: Vial stopper contains latex; latex-free vial requested.
      ok: true
    why: 뜻은 셋 다 '약병'이에요. 약을 준비하는 중에 동료에게는 짧게 위험 하나만 말해요. 라텍스 마개의 배경 설명을 길게 늘어놓으면 그만큼 준비가 늦어져요.

### 뉘앙스 10·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-need
    - w-vial
    - w-medication
    - w-free
    who: 간호사 → 동료 · 약병을 바꿔 달라고
    icon: me
    before:
    - ''
    - Any vial will do for this medication, I think.
    - ''
    options:
    - Any vial will do for this medication, I think.
    - We need a latex-free vial for this medication.
    - Somebody should look into a different vial for this medication.
    answer: We need a latex-free vial for this medication.
    notes:
      Any vial will do for this medication, I think.: 라텍스 알레르기 환자에게 아무 약병이나 쓰면 안 된다.
      We need a latex-free vial for this medication.: 필요한 조건(라텍스 프리)을 분명히 말한다.
      Somebody should look into a different vial for this medication.: 누가 찾을지 정하지 않아 준비가 미뤄진다.
    why: 필요한 조건을 분명한 말로 말해야 동료가 바로 맞는 약병을 찾아요.
    ko: 이 약물에는 라텍스 프리 약병이 필요해요

### order 10 — B와 같음
지금:
  ko 약병 고무마개 4문장 순서 · why 마개에 라텍스가 있다고 경고하고, 꽂지 말고 라텍스 프리 약병을 쓰자고 하고, 쓰는 약물을 다시 확인하고, 케이스 뒤에 기록해요.
  - Watch that vial — the rubber stopper has latex. | 그 약병을 조심하세요 — 고무마개에 라텍스가 있어요 | 경고
  - Don't spike it — let's use a latex-free vial for this medication. | 꽂지 마세요 — 이 약물에는 라텍스 프리 약병을 씁시다 | 대안
  - I'll double-check every medication we draw up from it. | 거기서 뽑아 올리는 약물마다 다시 확인할게요 | 확인
  - After the case, I'll chart which vial had the latex stopper. | 케이스가 끝나면 어느 약병 마개에 라텍스가 있었는지 기록할게요 | 기록

## 11. 지혈대·튜브 라텍스 확인 — seed 바뀜, 전부 실음
- persona: Paul Kensington (동료 간호사) · mood neutral · 꼼꼼하고 실무적 · 항목별로 확인한다 · role colleague
- tagline: I've got the tourniquet and IV tubing out for this case — are these okay to use?
- brief: 지혈대와 튜브 등 부속품의 라텍스 함유 여부를 확인해 교체하세요.
- goals: ['지혈대·튜브 부속품의 라텍스를 확인한다', '라텍스 부속품을 대체품으로 교체한다']
- keyPhrases: ['This tourniquet is latex — swap it for silicone.', 'Check the injection ports on the tubing too.', "I'll verify each accessory is latex-free."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 동료 간호사 · neutral · 꼼꼼하고 실무적 · 항목별로 확인한다
  - 옛 tagline: Check the tourniquet and the IV tubing ports — some of these still have latex in them.

### 11.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: This tourniquet is latex — swap it for silicone.
  ko: 이 지혈대는 라텍스예요 — 실리콘으로 교체하세요.
  chunks: This tourniquet / is latex / — swap it / for silicone / .
  goal: 1 · tag: 교체 지시 · icon: redo
  why: swap it for로 무엇을 무엇으로 바꾸는지 짧게 지시해서 대체품이 실리콘임을 분명히 해요.
  distractorsKo: ['이 지혈대는 라텍스예요 — 공급실로 돌려보내세요.', '이 지혈대는 낡았어요 — 실리콘으로 교체하세요.']
  blank: silicone ← ['steel', 'paper', 'silicone', 'wool']
  decoy: is too short
    decoy@0: is too short is latex — swap it for silicone.
    decoy@1: This tourniquet is too short — swap it for silicone.
    decoy@2: This tourniquet is latex is too short for silicone.
    decoy@3: This tourniquet is latex — swap it is too short.

### 11.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Check the injection ports on the tubing too.
  ko: 튜브의 주입 포트도 확인해 주세요.
  chunks: Check / the injection ports / on the tubing / too / .
  goal: 1 · tag: 확인 지시 · icon: magnify
  why: Check ... too의 too가 앞의 확인에 이어 같은 확인을 이쪽에도 하라는 뜻이에요.
  distractorsKo: ['수액 세트 전체도 확인해 주세요.', '일부 주입 포트는 고무 격막으로 만들어요.']
  blank: ports ← ['clamps', 'labels', 'bags', 'ports']
  decoy: on the pump
    decoy@0: on the pump the injection ports on the tubing too.
    decoy@1: Check on the pump on the tubing too.
    decoy@2: Check the injection ports on the pump too.
    decoy@3: Check the injection ports on the tubing on the pump.

### 11.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll verify each accessory is latex-free.
  ko: 각 부속품이 라텍스 프리인지 검증할게요.
  chunks: I'll verify / each accessory / is latex-free / .
  goal: 2 · tag: 검증 알림 · icon: check
  why: each accessory가 단수라서 부속품 하나하나를 따로 본다는 뜻이 살아나요.
  distractorsKo: ['검증한 부속품은 카트 위쪽에 올려 둘게요.', '부속품이 라텍스 프리인지 검증할 목록을 봐요.']
  blank: latex-free ← ['latex-free', 'packed', 'charged', 'clean']
  decoy: is sterile
    decoy@0: is sterile each accessory is latex-free.
    decoy@1: I'll verify is sterile is latex-free.
    decoy@2: I'll verify each accessory is sterile.

### 11.3 — B와 다른 필드: 없음
지금:
  en: Check the tourniquet and the tubing ports — some still have latex.
  ko: 지혈대와 튜브 포트를 확인하세요 — 아직 라텍스가 있는 게 있어요.
  chunks: Check the tourniquet / and the tubing ports / — some still have / latex / .
  goal: 1 · tag: 주의 환기 · icon: siren
  why: some still have에서 still이 이미 바꿨어도 남아 있는 것이 있을 수 있다는 점을 일깨워요.
  distractorsKo: ['지혈대와 튜브 포트를 확인하세요 — 아직 쓰지 않은 게 있어요.', '지혈대와 튜브 포트를 확인하세요 — 아직 못 찾은 게 있어요.']
  blank: latex ← ['dust', 'latex', 'tape', 'glue']
  decoy: a tear
    decoy@0: a tear and the tubing ports — some still have latex.
    decoy@1: Check the tourniquet a tear — some still have latex.
    decoy@2: Check the tourniquet and the tubing ports a tear latex.
    decoy@3: Check the tourniquet and the tubing ports — some still have a tear.

### 11.4 — B와 다른 필드: 없음
지금:
  en: This port is latex-free, so we're good to use it.
  ko: 이 포트는 라텍스 프리라서 사용해도 괜찮아요.
  chunks: This port / is latex-free, / so we're good / to use it / .
  goal: 2 · tag: 사용 판정 · icon: check
  why: so we're good to use it에서 앞 절의 근거가 있어야 사용해도 된다는 뜻이 성립해요.
  distractorsKo: ['이 포트는 라텍스 프리인지 아직 확인 중이에요.', '이 포트는 라텍스 프리 표시가 흐려서 한 번 볼게요.']
  blank: use ← ['toss', 'label', 'use', 'wrap']
  decoy: to move it
    decoy@0: to move it is latex-free, so we're good to use it.
    decoy@1: This port to move it so we're good to use it.
    decoy@2: This port is latex-free, to move it to use it.
    decoy@3: This port is latex-free, so we're good to move it.

### 11.5 — B와 다른 필드: 없음
지금:
  en: I verified every accessory before we started the case.
  ko: 케이스를 시작하기 전에 모든 부속품을 검증했어요.
  chunks: I verified / every accessory / before we started / the case / .
  goal: 2 · tag: 완료 보고 · icon: check
  why: before we started로 확인이 시작 전에 끝났다는 순서를 과거형으로 전해요.
  distractorsKo: ['케이스를 시작하기 전에 부속품을 절반 검증했어요.', '케이스를 시작하기 전에 모든 부속품을 목록에 올렸어요.']
  blank: verified ← ['counted', 'listed', 'packed', 'verified']
  decoy: before we finished
    decoy@0: before we finished every accessory before we started the case.
    decoy@1: I verified before we finished before we started the case.
    decoy@2: I verified every accessory before we finished the case.
    decoy@3: I verified every accessory before we started before we finished.

### 뉘앙스 11·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-check
    - w-tubing
    - w-port
    - w-verify
    cue: 지혈대와 튜브 포트는 확인했는데, 나머지 부속품은 아직이에요. 한 만큼만 보고하려면?
    scale:
    - I glanced at the tourniquet.
    - I checked the tourniquet and tubing ports.
    - I verified every accessory is latex-free.
    answerAt: 1
    why: 지혈대와 튜브 포트를 확인한 것과, 모든 부속품이 라텍스 프리인지 검증한 것은 달라요. 한 만큼만 정확히 보고해야 나머지 부속품을 누가 볼지 정해져요.
    example: Check the tourniquet and the tubing ports — some still have latex.
    exKo: 지혈대와 튜브 포트를 확인하세요 — 아직 라텍스가 있는 게 있어요.

### 뉘앙스 11·1 context — B와 같음
지금:
    kind: context
    words:
    - w-tourniquet
    word: tourniquet
    ko: 지혈대
    scenes:
    - who: 간호사 → 동료
      icon: me
      en: Check that tourniquet — some are still latex.
      ok: true
    - who: 수술 기록
      icon: board
      en: Tourniquet checked; latex one replaced with silicone.
      ok: true
    - who: 간호사 → 동료
      icon: me
      en: This tourniquet, being fabricated from natural rubber latex, ought to be exchanged for a silicone alternative prior to venous access.
      ok: false
      fix: This tourniquet is latex — swap it for silicone.
    why: 뜻은 셋 다 '지혈대'예요. 동료에게는 짧게 결론과 할 일을 말해요. 재질 설명을 길게 하면 교체가 늦어져요.

### 뉘앙스 11·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-verify
    - w-accessory
    - w-case
    who: 간호사 → 동료 · 부속품 점검을 보고하며
    icon: me
    before:
    - ''
    - Every accessory looked fine to me.
    - ''
    options:
    - I think every accessory is probably latex-free.
    - Every accessory looked fine to me.
    - I verified every accessory before we started the case.
    answer: I verified every accessory before we started the case.
    notes:
      I think every accessory is probably latex-free.: 짐작이라 확인한 것처럼 믿게 만든다.
      Every accessory looked fine to me.: 눈으로 본 것만 말하고 라텍스 여부를 확인했다는 뜻은 아니다.
      I verified every accessory before we started the case.: 무엇을 했는지(검증)와 언제 했는지(시작 전)를 함께 말한다.
    why: 보고는 짐작이나 인상이 아니라 실제로 한 확인과 그 시점을 말해야 믿을 수 있어요.
    ko: 케이스를 시작하기 전에 모든 부속품을 검증했어요

### order 11 — B와 같음
지금:
  ko 지혈대·튜브 라텍스 확인 4문장 순서 · why 라텍스 지혈대를 바꾸라고 하고, 튜브 포트도 같은 문제가 있는지 보라고 하고, 바꾼 뒤 부속품을 검증하고, 시작해도 된다고 알려요.
  - This tourniquet is latex — swap it for silicone. | 이 지혈대는 라텍스예요 — 실리콘으로 교체하세요 | 교체
  - Check the injection ports on the tubing for that same problem. | 튜브의 주입 포트도 같은 문제가 있는지 확인해 주세요 | 확인
  - Once they're swapped, I'll verify each accessory is latex-free. | 다 바꾸면 각 부속품이 라텍스 프리인지 검증할게요 | 검증
  - Everything is verified, so we're good to start the case. | 전부 검증됐으니 케이스를 시작해도 좋아요 | 시작

## 12. 라텍스 분진 공기 노출 — seed 바뀜, 전부 실음
- persona: Renee Talbot (동료 간호사) · mood worried · 신중함 · 걱정되는 점을 묻는다 · role colleague
- tagline: Our latex-allergy patient is next in this room — is there anything we need to do first?
- brief: 공기 중 라텍스 분진 노출을 줄이기 위한 환기와 시간 조치를 확인하세요.
- goals: ['공기 중 라텍스 분진 노출을 인지한다', '환기로 노출을 저감하고 예방한다']
- keyPhrases: ['Airborne latex particles can trigger a reaction.', "Let's let the room ventilate before we start.", 'No powdered latex gloves anywhere near this case.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 동료 간호사 · worried · 예방적이고 신중함 · 위험을 미리 알린다
  - 옛 tagline: Powdered latex gloves were just used next door — let's air the room out before the patient comes in.

### 12.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Airborne latex particles can trigger a reaction.
  ko: 공기 중 라텍스 입자가 반응을 유발할 수 있어요.
  chunks: Airborne latex particles / can trigger / a reaction / .
  goal: 1 · tag: 위험 설명 · icon: siren
  why: can trigger처럼 can을 써서 반드시 그렇다는 단정이 아니라 일어날 수 있는 위험으로 말해요.
  distractorsKo: ['공기 중 라텍스 입자는 환기구를 통해 퍼질 수 있어요.', '공기 중 입자는 장갑을 벗을 때 퍼질 수 있어요.']
  blank: reaction ← ['reaction', 'fire', 'flood', 'delay']
  decoy: an alarm
    decoy@0: an alarm can trigger a reaction.
    decoy@1: Airborne latex particles an alarm a reaction.
    decoy@2: Airborne latex particles can trigger an alarm.

### 12.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's let the room ventilate before we start.
  ko: 시작하기 전에 방을 환기시킵시다.
  chunks: Let's let / the room ventilate / before we start / .
  goal: 1 · tag: 환기 제안 · icon: play
  why: Let's let ... ventilate처럼 let이 겹쳐 '우리가 방이 하게 두자'는 뜻이라 기다리는 시간을 부드럽게 제안해요.
  distractorsKo: ['방을 환기시키기 전에 문을 엽시다.', '시작하기 전에 방 청소는 끝났어요.']
  blank: ventilate ← ['evacuate', 'ventilate', 'illuminate', 'calibrate']
  decoy: the floor dry
    decoy@0: the floor dry the room ventilate before we start.
    decoy@1: Let's let the floor dry before we start.
    decoy@2: Let's let the room ventilate the floor dry.

### 12.2 (keyPhrase) — B와 다른 필드: ko, chunks, distractorsKo
지금:
  en: No powdered latex gloves anywhere near this case.
  ko: 이 케이스 근처 어디에도 파우더 묻은 라텍스 장갑은 안 돼요.
  chunks: No powdered latex gloves / anywhere near / this case / .
  goal: 2 · tag: 금지 선언 · icon: lock
  why: No ... anywhere near로 장소 범위를 넓게 잡아 예외 없는 금지임을 분명히 해요.
  distractorsKo: ['이 케이스 근처 장갑 상자는 모두 니트릴이에요.', '파우더 장갑은 벗을 때 파우더가 많이 날릴 수 있어요.']
  blank: powdered ← ['folded', 'loose', 'powdered', 'torn']
  decoy: the cart
    decoy@0: the cart anywhere near this case.
    decoy@1: No powdered latex gloves the cart this case.
    decoy@2: No powdered latex gloves anywhere near the cart.
검토 B가 본 옛 값:
  en: No powdered latex gloves anywhere near this case.
  ko: 이 케이스 근처 어디에도 가루 라텍스 장갑은 안 돼요.
  chunks: No powdered / latex gloves / anywhere near / this case / .
  goal: 2 · tag: 금지 선언 · icon: lock
  why: No ... anywhere near로 장소 범위를 넓게 잡아 예외 없는 금지임을 분명히 해요.
  distractorsKo: ['이 케이스 근처 장갑 상자는 모두 니트릴이에요.', '가루 장갑은 벗을 때 가루가 많이 날릴 수 있어요.']
  blank: powdered ← ['folded', 'loose', 'powdered', 'torn']
  decoy: the cart

### 12.3 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: Latex gloves were used in this room for the last case.
  ko: 지난 케이스 때 이 방에서 라텍스 장갑을 썼어요.
  chunks: Latex gloves / were used / in this room / for the last case / .
  goal: 2 · tag: 상황 보고 · icon: bell
  why: were used in this room으로 이 방에서 라텍스 장갑을 이미 썼다는 사실을 수동태로 짧게 알려요. for the last case로 어느 케이스였는지 밝혀 환기할 이유를 만들어요.
  distractorsKo: ['이번 케이스 때 이 방에서 라텍스 장갑을 썼어요.', '지난 케이스 때 이 방에서 라텍스 장갑을 버렸어요.']
  blank: used ← ['moved', 'opened', 'dropped', 'used']
  decoy: all morning
    decoy@0: all morning were used in this room for the last case.
    decoy@1: Latex gloves all morning in this room for the last case.
    decoy@2: Latex gloves were used all morning for the last case.
    decoy@3: Latex gloves were used in this room all morning.
검토 B가 본 옛 값:
  en: Powdered latex gloves were just used next door.
  ko: 옆방에서 방금 가루 라텍스 장갑을 사용했어요.
  chunks: Powdered latex gloves / were just used / next door / .
  goal: 2 · tag: 상황 보고 · icon: bell
  why: were just used로 방금이라는 시점을 말해 아직 입자가 남았을 수 있다는 걱정을 알려요.
  distractorsKo: ['여기서 방금 가루 라텍스 장갑을 사용했어요.', '옆방에서 방금 가루 라텍스 장갑을 버렸어요.']
  blank: used ← ['moved', 'opened', 'dropped', 'used']
  decoy: were just ordered

### 12.4 — B와 다른 필드: chunks
지금:
  en: Let's air the room out before the patient comes in.
  ko: 환자분이 오기 전에 방을 환기해 둡시다.
  chunks: Let's air / the room out / before / the patient comes in / .
  goal: 1 · tag: 환기 제안 · icon: play
  why: air the room out의 out이 안의 공기를 밖으로 내보낸다는 뜻이라 환기를 한 구절로 말해요.
  distractorsKo: ['환자분이 오기 전에 구역 전체를 환기해 둡시다.', '방 공기는 한 시간에 스무 번쯤 바뀌어요.']
  blank: air ← ['air', 'wipe', 'lock', 'cool']
  decoy: before the doctor
    decoy@0: before the doctor the room out before the patient comes in.
    decoy@1: Let's air before the doctor before the patient comes in.
    decoy@2: Let's air the room out before the doctor the patient comes in.
    decoy@3: Let's air the room out before before the doctor.
검토 B가 본 옛 값:
  en: Let's air the room out before the patient comes in.
  ko: 환자분이 오기 전에 방을 환기해 둡시다.
  chunks: Let's air / the room out / before the patient / comes in / .
  goal: 1 · tag: 환기 제안 · icon: play
  why: air the room out의 out이 안의 공기를 밖으로 내보낸다는 뜻이라 환기를 한 구절로 말해요.
  distractorsKo: ['환자분이 오기 전에 구역 전체를 환기해 둡시다.', '방 공기는 한 시간에 스무 번쯤 바뀌어요.']
  blank: air ← ['air', 'wipe', 'lock', 'cool']
  decoy: before the doctor

### 12.5 — B와 다른 필드: 없음
지금:
  en: We'll ventilate a bit longer to lower the particle count.
  ko: 입자 수를 낮추려고 조금 더 환기할게요.
  chunks: We'll ventilate / a bit longer / to lower / the particle count / .
  goal: 1 · tag: 환기 연장 · icon: play
  why: a bit longer로 이미 환기했지만 조금 더 한다는 뜻을 밝히고, to lower로 목적을 붙여요.
  distractorsKo: ['냄새를 줄이려고 조금 더 환기할게요.', '입자 수를 확인하려고 조금 더 환기할게요.']
  blank: lower ← ['weigh', 'lower', 'track', 'read']
  decoy: to cool the room
    decoy@0: to cool the room a bit longer to lower the particle count.
    decoy@1: We'll ventilate to cool the room to lower the particle count.
    decoy@2: We'll ventilate a bit longer to cool the room the particle count.
    decoy@3: We'll ventilate a bit longer to lower to cool the room.

### 뉘앙스 12·0 pair — B와 같음
지금:
    kind: pair
    words:
    - w-ventilate
    - w-trigger
    - w-reaction
    pairs:
    - - ventilate
      - the room
    - - trigger
      - a reaction
    decoys:
    - the glove
    why: ventilate는 방 공기를 바꿔 주는 일이라 the room과, trigger는 반응을 '일으키는' 일이라 a reaction과 짝이에요.

### 뉘앙스 12·1 context — B와 같음
지금:
    kind: context
    words:
    - w-particle
    word: particle
    ko: 입자
    scenes:
    - who: 간호사 → 동료
      icon: me
      en: Latex particles can float in the air, so let's ventilate before we start.
      ok: true
    - who: 수술 기록
      icon: board
      en: Room ventilated for latex particles before the case.
      ok: true
    - who: 간호사 → 동료
      icon: me
      en: Aerosolized latex allergen particles can remain suspended, so the room should be ventilated prior to case commencement.
      ok: false
      fix: Latex particles can stay in the air, so let's ventilate first.
    why: 뜻은 셋 다 '입자'예요. 방을 준비하는 동료에게는 짧게 이유와 할 일을 말해요. 기전을 설명하는 말투는 논문처럼 들려서 지금 할 일이 흐려져요.

### 뉘앙스 12·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-ventilate
    - w-start
    who: 간호사 → 동료 · 환기를 먼저 하자고
    icon: me
    before:
    - ''
    - We can ventilate later, once the case is underway.
    - ''
    options:
    - Let's let the room ventilate before we start.
    - We can ventilate later, once the case is underway.
    - I guess the room is probably fine to start in.
    answer: Let's let the room ventilate before we start.
    notes:
      Let's let the room ventilate before we start.: 환기를 시작 전에 하자고 시점까지 분명히 말한다.
      We can ventilate later, once the case is underway.: 케이스가 시작된 뒤에는 환자가 이미 노출될 수 있다.
      I guess the room is probably fine to start in.: 짐작이라 확인 없이 시작하게 만든다.
    why: 공기 중 입자가 걱정되면 환기는 시작 전에 해요. 시작한 뒤로 미루거나 짐작으로 넘어가지 않아요.
    ko: 시작하기 전에 방을 환기시킵시다

### order 12 — B와 다름
지금:
  ko 라텍스 분진 노출 4문장 순서 · why 지난 케이스에 이 방에서 라텍스 장갑을 썼다는 사실을 알리고, 입자의 위험을 설명하고, 환자가 오기 전에 환기하고, 더 환기해 입자를 줄여요.
  - Latex gloves were used in this room for the last case. | 지난 케이스 때 이 방에서 라텍스 장갑을 썼어요 | 보고
  - Airborne latex particles from that can trigger a reaction. | 거기서 나온 공기 중 라텍스 입자는 반응을 유발할 수 있어요 | 위험
  - So let's air the room out before the patient comes in. | 그러니 환자분이 오기 전에 방을 환기해 둡시다 | 환기
  - We'll ventilate a bit longer to lower the particle count. | 입자 수를 낮추려고 조금 더 환기할게요 | 연장
검토 B가 본 옛 order:
  ko 라텍스 분진 노출 4문장 순서 · why 방금 가루 장갑을 썼다는 사실을 알리고, 입자의 위험을 설명하고, 환자가 오기 전에 환기하고, 더 환기해 입자를 줄여요.
  - Powdered latex gloves were just used next door. | 옆방에서 방금 가루 라텍스 장갑을 사용했어요 | 보고
  - Airborne latex particles from that can trigger a reaction. | 거기서 나온 공기 중 라텍스 입자는 반응을 유발할 수 있어요 | 위험
  - So let's air the room out before the patient comes in. | 그러니 환자분이 오기 전에 방을 환기해 둡시다 | 환기
  - We'll ventilate a bit longer to lower the particle count. | 입자 수를 낮추려고 조금 더 환기할게요 | 연장

## 13. 척수이분증 고위험 선별
- persona: Christine Vaughn (소아 환자 어머니) · mood worried · 정보에 밝고 적극적 · 근거를 들어 확인한다 · role family
- tagline: My daughter has spina bifida — I read that puts her at high risk for a latex allergy. Is that true?
- brief: 척수이분증 소아의 라텍스 알레르기 고위험을 선별하고 보호자에게 설명하세요.
- goals: ['척수이분증 소아의 라텍스 고위험을 선별한다', '예방 조치를 보호자에게 설명한다']
- keyPhrases: ['Yes, spina bifida raises her latex allergy risk.', "We'll treat her as high risk and go latex-free.", "We're taking every precaution to keep her safe."]

### 13.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Yes, spina bifida raises her latex allergy risk.
  ko: 네, 척수이분증은 라텍스 알레르기 위험을 높여요.
  chunks: Yes, / spina bifida / raises / her latex allergy risk / .
  goal: 1 · tag: 위험 확인 · icon: check
  why: Yes로 먼저 어머니의 질문에 긍정으로 답하고, raises로 위험이 높아진다는 방향을 분명히 말해요.
  distractorsKo: ['네, 척수이분증은 따님의 진단명으로 차트에 나와요.', '네, 척수이분증은 척추뼈가 덜 닫힌 상태예요.']
  blank: risk ← ['pain', 'fever', 'risk', 'mood']
  decoy: her fall risk
    decoy@0: her fall risk spina bifida raises her latex allergy risk.
    decoy@1: Yes, her fall risk raises her latex allergy risk.
    decoy@2: Yes, spina bifida her fall risk her latex allergy risk.
    decoy@3: Yes, spina bifida raises her fall risk.
검토 B가 본 옛 값:
  en: Yes, spina bifida raises her latex allergy risk.
  ko: 네, 척수이분증은 라텍스 알레르기 위험을 높여요.
  chunks: Yes, / spina bifida raises / her latex allergy / risk / .
  goal: 1 · tag: 위험 확인 · icon: check
  why: Yes로 먼저 어머니의 질문에 긍정으로 답하고, raises로 위험이 높아진다는 방향을 분명히 말해요.
  distractorsKo: ['네, 척수이분증은 따님의 진단명으로 차트에 나와요.', '네, 척수이분증은 척추뼈가 덜 닫힌 상태예요.']
  blank: risk ← ['pain', 'fever', 'risk', 'mood']
  decoy: her fall

### 13.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: We're taking every precaution to keep her safe.
  ko: 안전하게 지키기 위해 모든 예방조치를 취할게요.
  chunks: We're taking / every precaution / to keep her safe / .
  goal: 2 · tag: 안심 안내 · icon: shield
  why: every precaution으로 가능한 조치를 빠짐없이 한다는 뜻을 전하고, to keep her safe로 목적을 밝혀요.
  distractorsKo: ['편안하게 모시기 위해 모든 예방조치를 취할게요.', '안전하게 지키기 위해 모든 팀이 예방조치를 알아요.']
  blank: precaution ← ['precaution', 'medication', 'vitamin', 'appointment']
  decoy: to keep her comfortable
    decoy@0: to keep her comfortable every precaution to keep her safe.
    decoy@1: We're taking to keep her comfortable to keep her safe.
    decoy@2: We're taking every precaution to keep her comfortable.
검토 B가 본 옛 값:
  en: We're taking every precaution to keep her safe.
  ko: 안전하게 지키기 위해 모든 예방조치를 취할게요.
  chunks: We're taking / every precaution / to keep her / safe / .
  goal: 2 · tag: 안심 안내 · icon: shield
  why: every precaution으로 가능한 조치를 빠짐없이 한다는 뜻을 전하고, to keep her safe로 목적을 밝혀요.
  distractorsKo: ['편안하게 모시기 위해 모든 예방조치를 취할게요.', '안전하게 지키기 위해 모든 팀이 예방조치를 알아요.']
  blank: precaution ← ['precaution', 'medication', 'vitamin', 'appointment']
  decoy: comfortable

### 13.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Yes, that's true — spina bifida puts her at high risk.
  ko: 네, 맞아요 — 척수이분증이 있으면 고위험이에요.
  chunks: Yes, that's true — / spina bifida / puts her / at high risk / .
  goal: 1 · tag: 위험 확인 · icon: check
  why: Yes, that's true —로 보호자의 확인 질문에 먼저 답하고, puts her at high risk로 위험을 사실대로 말해요. 아이가 이미 알레르기라고 단정하지는 않아요.
  distractorsKo: ['네, 맞아요 — 척수이분증은 선천성 질환이에요.', '네, 맞아요 — 그래서 저희가 미리 여쭤봐요.']
  blank: true ← ['new', 'true', 'fine', 'odd']
  decoy: is a spinal
    decoy@0: is a spinal spina bifida puts her at high risk.
    decoy@1: Yes, that's true — is a spinal puts her at high risk.
    decoy@2: Yes, that's true — spina bifida is a spinal at high risk.
    decoy@3: Yes, that's true — spina bifida puts her is a spinal.
검토 B가 본 옛 값:
  en: Yes, that's true, and spina bifida is a high risk.
  ko: 네, 사실이에요, 척수이분증은 고위험이에요.
  chunks: Yes, that's true, / and spina bifida / is a high / risk / .
  goal: 1 · tag: 위험 확인 · icon: check
  why: Yes, that's true로 보호자가 한 말을 먼저 인정해 대화가 어긋나지 않게 해요.
  distractorsKo: ['네, 사실이에요, 척수이분증은 선천성 질환이에요.', '네, 사실이에요, 그래서 저희가 미리 여쭤봐요.']
  blank: true ← ['new', 'true', 'fine', 'odd']
  decoy: is a spinal

### 뉘앙스 13·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-high
    - w-risk
    - w-daughter
    cue: 어머니가 "고위험이 맞나요?" 하고 확인해요. 사실대로 답하되, 아이가 알레르기라고 단정하지는 않으려면?
    scale:
    - Your daughter is at some risk.
    - Your daughter is at high risk.
    - Your daughter will be allergic.
    answerAt: 1
    why: '''고위험''은 가능성이 높다는 뜻이지, 이미 알레르기가 있다는 단정이 아니에요. 보호자에게는 위험 정도를 사실대로 말하되 확정하지는 않아요.'
    example: Yes, that's true — spina bifida puts her at high risk.
    exKo: 네, 맞아요 — 척수이분증이 있으면 고위험이에요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-high
    - w-risk
    - w-daughter
    cue: 어머니가 "고위험이 맞나요?" 하고 확인해요. 사실대로 답하되, 아이가 알레르기라고 단정하지는 않으려면?
    scale:
    - Your daughter is at some risk.
    - Your daughter is at high risk.
    - Your daughter will be allergic.
    answerAt: 1
    why: '''고위험''은 가능성이 높다는 뜻이지, 이미 알레르기가 있다는 단정이 아니에요. 보호자에게는 위험 정도를 사실대로 말하되 확정하지는 않아요.'
    example: Yes, that's true, and spina bifida is a high risk.
    exKo: 네, 사실이에요, 척수이분증은 고위험이에요.

## 14. 노출 초기 증상 감시 — seed 바뀜, 전부 실음
- persona: Jason Poole (신규 순회간호사) · mood worried · 성실하지만 경험이 적음 · 무엇을 볼지 묻는다 · role colleague
- tagline: This is my first latex-allergy case — what should I be watching for?
- brief: 라텍스 노출이 의심되는 환자를 함께 보는 신규 동료에게 초기 반응 징후를 짚어 주고, 변화가 보이면 바로 알리게 하세요.
- goals: ['라텍스 노출 초기 징후를 짚어 준다', '변화가 보이면 바로 보고하게 한다']
- keyPhrases: ['Watch for flushing, hives, or wheezing.', 'Any drop in pressure could be an early reaction.', 'Tell me immediately if you see any change.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, brief, goals
  - 옛 persona: 마취과 의사 · worried · 경계심 높고 침착함 · 관찰 포인트를 짚어 준다
  - 옛 tagline: Keep an eye on her skin and airway — if she was exposed, the first signs can show up fast.
  - 옛 brief: 라텍스 노출 후 초기 증상을 면밀히 감시해 조기에 반응을 포착하세요.
  - 옛 goals: ['라텍스 노출 초기 증상을 감시한다', '반응 징후를 조기에 인지해 알린다']

### 14.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Watch for flushing, hives, or wheezing.
  ko: 홍조나 두드러기, 쌕쌕거림을 지켜보세요.
  chunks: Watch for flushing, / hives, / or wheezing / .
  goal: 1 · tag: 증상 감시 · icon: magnify
  why: Watch for 뒤에 세 가지를 or로 이어 나열해 무엇을 눈여겨볼지 한 번에 짚어 줘요.
  distractorsKo: ['두드러기는 드레이프에 가려질 수 있어요.', '쌕쌕거림은 청진기를 대면 더 일찍 들려요.']
  blank: hives ← ['hives', 'burns', 'cramps', 'sprains']
  decoy: for me
    decoy@0: for me hives, or wheezing.
    decoy@1: Watch for flushing, for me or wheezing.
    decoy@2: Watch for flushing, hives, for me.

### 14.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Any drop in pressure could be an early reaction.
  ko: 혈압이 떨어지는 건 이른 반응일 수 있어요.
  chunks: Any drop / in pressure / could be / an early reaction / .
  goal: 1 · tag: 이른 징후 · icon: chartup
  why: could be로 확정이 아닌 가능성으로 말해 혈압 저하를 놓치지 말라는 경고가 돼요.
  distractorsKo: ['혈압이 떨어지면 알람이 먼저 울려요.', '혈압은 팔에 감은 커프로 자동으로 재요.']
  blank: pressure ← ['weight', 'pressure', 'volume', 'sound']
  decoy: every minute
    decoy@0: every minute in pressure could be an early reaction.
    decoy@1: Any drop every minute could be an early reaction.
    decoy@2: Any drop in pressure every minute an early reaction.
    decoy@3: Any drop in pressure could be every minute.

### 14.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Tell me immediately if you see any change.
  ko: 변화가 보이면 바로 말해 주세요.
  chunks: Tell me / immediately / if you see / any change / .
  goal: 2 · tag: 보고 요청 · icon: bell
  why: immediately로 보고를 미루지 말라는 뜻을 분명히 하고, any change로 아무리 작은 변화도 포함시켜요.
  distractorsKo: ['변화는 몇 분 안에도 생겨요.', '변화는 모니터와 피부에서 보여요.']
  blank: immediately ← ['quietly', 'politely', 'immediately', 'briefly']
  decoy: if you hear any alarm
    decoy@0: if you hear any alarm immediately if you see any change.
    decoy@1: Tell me if you hear any alarm if you see any change.
    decoy@2: Tell me immediately if you hear any alarm any change.
    decoy@3: Tell me immediately if you see if you hear any alarm.

### 14.3 — B와 다른 필드: chunks
지금:
  en: Keep an eye on her skin and airway.
  ko: 피부와 기도를 계속 지켜봐 주세요.
  chunks: Keep an eye / on her skin / and airway / .
  goal: 1 · tag: 지속 감시 · icon: magnify
  why: Keep an eye on은 눈을 떼지 않고 계속 본다는 관용 표현이라 감시를 이어 가라는 뜻이에요.
  distractorsKo: ['피부 변화는 조명이 밝아야 잘 보여요.', '기도가 부으면 숨소리가 거칠어요.']
  blank: airway ← ['hair', 'nails', 'jewelry', 'airway']
  decoy: from here
    decoy@0: from here on her skin and airway.
    decoy@1: Keep an eye from here and airway.
    decoy@2: Keep an eye on her skin from here.
검토 B가 본 옛 값:
  en: Keep an eye on her skin and airway.
  ko: 피부와 기도를 계속 지켜봐 주세요.
  chunks: Keep / an eye / on her skin / and airway / .
  goal: 1 · tag: 지속 감시 · icon: magnify
  why: Keep an eye on은 눈을 떼지 않고 계속 본다는 관용 표현이라 감시를 이어 가라는 뜻이에요.
  distractorsKo: ['피부 변화는 조명이 밝아야 잘 보여요.', '기도가 부으면 숨소리가 거칠어요.']
  blank: airway ← ['hair', 'nails', 'jewelry', 'airway']
  decoy: from here

### 14.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: If she was exposed, the first signs can show up fast.
  ko: 노출됐다면 첫 징후가 빠르게 나타날 수 있어요.
  chunks: If she was exposed, / the first signs / can show up / fast / .
  goal: 1 · tag: 이른 징후 · icon: chartup
  why: can show up fast로 빠르게 나타날 수도 있다고 가능성으로 말하고, 서둘러 봐야 하는 이유를 알려요. 언제나 빠르다고 단정하지 않아요.
  distractorsKo: ['노출됐다면 첫 징후가 피부에 나타날 수 있어요.', '노출됐다면 첫 징후가 모니터에 보일 수 있어요.']
  blank: exposed ← ['exposed', 'tested', 'scheduled', 'positioned']
  decoy: the last signs
    decoy@0: the last signs the first signs can show up fast.
    decoy@1: If she was exposed, the last signs can show up fast.
    decoy@2: If she was exposed, the first signs the last signs fast.
    decoy@3: If she was exposed, the first signs can show up the last signs.
검토 B가 본 옛 값:
  en: If she was exposed, the first signs show up fast.
  ko: 노출됐다면 첫 징후가 빠르게 나타나요.
  chunks: If she was exposed, / the first signs / show up / fast / .
  goal: 1 · tag: 이른 징후 · icon: chartup
  why: the first signs show up fast의 fast로 노출 직후 빨리 올 수 있어 서둘러 봐야 한다는 점을 알려요.
  distractorsKo: ['노출됐다면 첫 징후는 보통 피부에 나타나요.', '노출됐다면 첫 징후는 모니터에 보여요.']
  blank: exposed ← ['exposed', 'tested', 'scheduled', 'positioned']
  decoy: the last signs

### 14.5 — B와 다른 필드: 없음
지금:
  en: I'm watching her pressure and skin closely right now.
  ko: 지금 혈압과 피부를 가까이서 지켜보고 있어요.
  chunks: I'm watching / her pressure and skin / closely / right now / .
  goal: 2 · tag: 감시 보고 · icon: monitor
  why: I'm watching처럼 진행형과 right now를 함께 써 지금 감시 중이라는 걸 바로 알려요.
  distractorsKo: ['지금 혈압과 피부를 가끔씩 보고 있어요.', '혈압과 피부 상태가 차트에 올라왔어요.']
  blank: closely ← ['quietly', 'closely', 'loudly', 'gently']
  decoy: for the team
    decoy@0: for the team her pressure and skin closely right now.
    decoy@1: I'm watching for the team closely right now.
    decoy@2: I'm watching her pressure and skin for the team right now.
    decoy@3: I'm watching her pressure and skin closely for the team.

### 뉘앙스 14·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-flush
    - w-wheeze
    - w-pressure
    - w-drop
    cue: 아직 홍조만 약간 보이고 쌕쌕거림이나 혈압 변화는 없어요. 마취과 의사에게 지금 보이는 것만 알리는 한 줄은?
    scale:
    - She's a little flushed.
    - She's flushed and wheezing.
    - She's wheezing, flushed, and her pressure's dropping.
    answerAt: 0
    why: 지금 보이는 것만 부풀리지도 줄이지도 않고 정확히 알려요. 홍조뿐이면 홍조만 말하고, 다른 증상이 생기면 그때 바로 덧붙여요. 처치는 마취과 의사가 정하고, 간호사는 본 것을 정확히 말해요.
    example: Any drop in pressure could be an early reaction.
    exKo: 혈압이 떨어지는 건 이른 반응일 수 있어요.

### 뉘앙스 14·1 context — B와 같음
지금:
    kind: context
    words:
    - w-closely
    word: closely
    ko: 가까이서
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: I'm watching her skin and airway closely, and I'll tell you right away if anything changes.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: me
      en: In accordance with the latex exposure monitoring policy, I am closely observing the patient's integumentary and respiratory status.
      ok: false
      fix: I'm watching her skin and airway closely.
    - who: 수술 기록
      icon: board
      en: Skin, airway, and pressure monitored closely after possible latex exposure.
      ok: true
    why: 뜻은 셋 다 '가까이서'예요. 위기 순간에 마취과 의사에게는 지금 무엇을 보고 있는지만 짧게 말해요. 정책 문장처럼 길게 말하면 중요한 말이 늦게 닿아요.

### 뉘앙스 14·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-watch
    - w-pressure
    - w-skin
    - w-closely
    who: 간호사 → 마취과 의사 · 지금 보고 있는 것을 알리며
    icon: me
    before:
    - ''
    - I'm sure she's fine so far.
    - ''
    options:
    - I'm sure she's fine so far.
    - Everything looks okay from here, I think.
    - I'm watching her pressure and skin closely right now.
    answer: I'm watching her pressure and skin closely right now.
    notes:
      I'm sure she's fine so far.: 확인되지 않은 안심이라 마취과 의사가 잘못 판단할 수 있다.
      Everything looks okay from here, I think.: '''I think''라 불확실한 짐작이고 무엇을 보고 있는지도 없다.'
      I'm watching her pressure and skin closely right now.: 무엇(혈압·피부)을 어떻게(가까이서) 보고 있는지 구체적으로 알린다.
    why: 마취과 의사가 판단하려면 안심시키는 말이 아니라 내가 지금 무엇을 보고 있는지가 필요해요.
    ko: 지금 혈압과 피부를 가까이서 지켜보고 있어요

### order 14 — B와 다름
지금:
  ko 노출 초기 증상 감시 4문장 순서 · why 무엇을 지켜볼지 먼저 말하고, 혈압 저하도 그런 이른 징후일 수 있다고 덧붙인 뒤, 그 저하를 포함해 무엇이든 보이면 바로 말해 달라고 하고, 나도 지금 가까이서 지켜보고 있다고 알려요.
  - Watch for flushing, hives, or wheezing. | 홍조나 두드러기, 쌕쌕거림을 지켜보세요 | 감시
  - A drop in pressure could be one of those early signs. | 혈압 저하도 그런 이른 징후 중 하나일 수 있어요 | 징후
  - If you see any of them, including that drop, tell me immediately. | 그 저하를 포함해 그중 하나라도 보이면 바로 말해 주세요 | 요청
  - I'm watching her pressure and skin closely right now. | 지금 혈압과 피부를 가까이서 지켜보고 있어요 | 보고
검토 B가 본 옛 order:
  ko 노출 초기 증상 감시 4문장 순서 · why 무엇을 지켜볼지 먼저 말하고, 혈압 저하도 그런 이른 징후일 수 있다고 덧붙인 뒤, 그 저하를 포함해 무엇이든 보이면 바로 말해 달라고 하고, 지금 지켜보고 있다고 답해요.
  - Watch for flushing, hives, or wheezing. | 홍조나 두드러기, 쌕쌕거림을 지켜보세요 | 감시
  - A drop in pressure could be one of those early signs. | 혈압 저하도 그런 이른 징후 중 하나일 수 있어요 | 징후
  - If you see any of them, including that drop, tell me immediately. | 그 저하를 포함해 그중 하나라도 보이면 바로 말해 주세요 | 요청
  - I'm watching her pressure and skin closely right now. | 지금 혈압과 피부를 가까이서 지켜보고 있어요 | 응답

## 15. 라텍스 아나필락시스 — seed 바뀜, 전부 실음
- persona: Rebecca Lyons (마취과 의사) · mood panic · 신속하고 단호함 · 긴박하게 지시한다 · role colleague
- tagline: Her pressure's tanking — get me epinephrine and open the fluids wide!
- brief: 라텍스로 인한 아나필락시스를 즉시 인지하고 응급 처치를 지원하세요.
- goals: ['라텍스 아나필락시스를 즉시 인지한다', 'epinephrine와 응급 처치를 신속히 지원한다']
- keyPhrases: ['Epinephrine is drawn up and ready.', "I'm opening fluids wide and calling for help.", 'Removing all latex from the field now.']
- 바뀐 seed 필드: tagline
  - 옛 persona: 마취과 의사 · panic · 신속하고 단호함 · 긴박하게 지시한다
  - 옛 tagline: She's flushed, wheezing, and her pressure's tanking — this is anaphylaxis, get me epinephrine.

### 15.0 (keyPhrase) — B와 다른 필드: chunks, why
지금:
  en: Epinephrine is drawn up and ready.
  ko: 에피네프린을 뽑아 올려 준비했어요.
  chunks: Epinephrine / is drawn up / and ready / .
  goal: 2 · tag: 준비 보고 · icon: pill
  why: is drawn up and ready로 뽑아 올림과 준비 완료를 한 번에 알려, 요청한 약을 마취과 의사가 바로 쓸 수 있게 해요.
  distractorsKo: ['에피네프린을 뽑기 전에 약병을 열었어요.', '에피네프린은 기관지를 넓혀 줘요.']
  blank: ready ← ['sealed', 'stored', 'ready', 'cold']
  decoy: and expired
    decoy@0: and expired is drawn up and ready.
    decoy@1: Epinephrine and expired and ready.
    decoy@2: Epinephrine is drawn up and expired.
검토 B가 본 옛 값:
  en: Epinephrine is drawn up and ready.
  ko: 에피네프린을 뽑아 올려 준비했어요.
  chunks: Epinephrine is / drawn up / and ready / .
  goal: 2 · tag: 준비 보고 · icon: pill
  why: is drawn up and ready로 뽑아 올림과 준비 완료를 한 번에 알려 마취과 의사가 바로 요청할 수 있게 해요.
  distractorsKo: ['에피네프린을 뽑기 전에 약병을 열었어요.', '에피네프린은 기관지를 넓혀 줘요.']
  blank: ready ← ['sealed', 'stored', 'ready', 'cold']
  decoy: and expired

### 15.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm opening fluids wide and calling for help.
  ko: 수액을 활짝 열고 도움을 부르고 있어요.
  chunks: I'm opening / fluids wide / and calling / for help / .
  goal: 2 · tag: 동시 진행 · icon: siren
  why: opening ... and calling처럼 두 동작을 진행형으로 이어 지금 동시에 하고 있음을 알려요.
  distractorsKo: ['수액은 대구경 라인에 연결돼요.', '응급 물품은 복도 끝 수납장에 보관돼요.']
  blank: fluids ← ['doors', 'drapes', 'lights', 'fluids']
  decoy: the IV pump
    decoy@0: the IV pump fluids wide and calling for help.
    decoy@1: I'm opening the IV pump and calling for help.
    decoy@2: I'm opening fluids wide the IV pump for help.
    decoy@3: I'm opening fluids wide and calling the IV pump.

### 15.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Removing all latex from the field now.
  ko: 지금 필드에서 라텍스를 전부 제거하고 있어요.
  chunks: Removing all latex / from the field / now / .
  goal: 2 · tag: 노출원 제거 · icon: run
  why: Removing all latex처럼 주어 없이 진행형만 써서 급박한 순간에 동작만 짧게 알려요.
  distractorsKo: ['지금 필드에서 라텍스 튜브만 제거했어요.', '필드 위 물품은 전부 멸균 포장으로 나와요.']
  blank: latex ← ['latex', 'tape', 'smoke', 'trash']
  decoy: Still finding latex
    decoy@0: Still finding latex from the field now.
    decoy@1: Removing all latex Still finding latex now.
    decoy@2: Removing all latex from the field Still finding latex.

### 15.3 — B와 다른 필드: 없음
지금:
  en: She's flushed and wheezing — this looks like anaphylaxis.
  ko: 홍조에 쌕쌕거려요 — 아나필락시스 같아요.
  chunks: She's flushed / and wheezing / — this looks like / anaphylaxis / .
  goal: 1 · tag: 상황 알림 · icon: siren
  why: this looks like로 확정이 아닌 판단을 말해 마취과 의사에게 빠르게 상황을 공유해요.
  distractorsKo: ['홍조가 얼굴에서 가슴까지 번졌어요.', '쌕쌕거림이 양쪽 폐에서 다 들리기 시작했어요.']
  blank: anaphylaxis ← ['pneumonia', 'anaphylaxis', 'appendicitis', 'hernia']
  decoy: and quiet
    decoy@0: and quiet and wheezing — this looks like anaphylaxis.
    decoy@1: She's flushed and quiet — this looks like anaphylaxis.
    decoy@2: She's flushed and wheezing and quiet anaphylaxis.
    decoy@3: She's flushed and wheezing — this looks like and quiet.

### 15.4 — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo
지금:
  en: Her pressure is still tanking — should I get more epinephrine?
  ko: 혈압이 계속 급격히 떨어져요 — 에피네프린을 더 가져올까요?
  chunks: Her pressure / is still tanking / — should I get / more epinephrine / ?
  goal: 1 · tag: 알리고 묻기 · icon: pill
  why: 혈압이 계속 떨어진다는 사실을 먼저 알리고, should I get ...?로 약을 가져올지 묻기만 해요. 쓸지 정하는 일은 마취과 의사 몫이에요.
  distractorsKo: ['맥박이 계속 급격히 빨라져요 — 에피네프린을 더 가져올까요?', '호흡이 계속 급격히 거칠어져요 — 에피네프린을 더 가져올까요?']
  blank: pressure ← ['temperature', 'sugar', 'pressure', 'potassium']
  decoy: The room is cold,
    decoy@0: The room is cold, is still tanking — should I get more epinephrine?
    decoy@1: Her pressure The room is cold, — should I get more epinephrine?
    decoy@2: Her pressure is still tanking The room is cold, more epinephrine?
    decoy@3: Her pressure is still tanking — should I get The room is cold,?
검토 B가 본 옛 값:
  en: Her pressure is tanking, so get me epinephrine now.
  ko: 혈압이 급격히 떨어지니 에피네프린을 가져다주세요.
  chunks: Her pressure is tanking, / so get me / epinephrine / now / .
  goal: 1 · tag: 요청 받기 · icon: pill
  why: get me는 직접 가져다 달라는 짧은 명령이고, so로 앞의 상황이 이유임을 밝혀요.
  distractorsKo: ['맥박이 너무 빨라지니 에피네프린을 가져다주세요.', '혈압은 화면 맨 위 숫자로 나오고 있어서 바로 보여요.']
  blank: pressure ← ['temperature', 'sugar', 'pressure', 'potassium']
  decoy: The room is cold,

### 15.5 — B와 다른 필드: 없음
지금:
  en: We're calling for help and opening the fluids wide.
  ko: 도움을 부르고 수액을 활짝 열고 있어요.
  chunks: We're calling / for help / and opening / the fluids wide / .
  goal: 2 · tag: 동시 진행 · icon: siren
  why: We're calling ... and opening처럼 We're로 여럿이 함께 하는 일임을 알리고 두 동작을 나열해요.
  distractorsKo: ['수액백은 걸이대 위쪽에 걸려요.', '응급 호출 번호는 벽 전화기 옆에 붙어요.']
  blank: fluids ← ['curtains', 'shelves', 'windows', 'fluids']
  decoy: too slowly
    decoy@0: too slowly for help and opening the fluids wide.
    decoy@1: We're calling too slowly and opening the fluids wide.
    decoy@2: We're calling for help too slowly the fluids wide.
    decoy@3: We're calling for help and opening too slowly.

### 뉘앙스 15·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-remove
    - w-call
    - w-help
    - w-field
    cue: 증상이 뚜렷해졌어요. 내가 맡은 노출원 제거와 도움 요청을 함께 하고 있다고 마취과 의사에게 알리는 한 줄은?
    scale:
    - I'm watching her closely and checking the monitor.
    - I'm removing the latex from the field.
    - I'm removing the latex and calling for help.
    answerAt: 2
    why: 내가 맡은 일은 노출원을 치우고 도움을 부르는 일이에요. 지켜보는 것만 말하면 부족해요. 약과 수액 같은 처치는 마취과 의사가 정해서 말해요.
    example: Removing all latex from the field now.
    exKo: 지금 필드에서 라텍스를 전부 제거하고 있어요.

### 뉘앙스 15·1 context — B와 같음
지금:
    kind: context
    words:
    - w-help
    word: help
    ko: 도움
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: No need to panic — I'm calling for help now, so just stay calm.
      ok: false
      fix: I'm calling for help right now.
    - who: 간호사 → 마취과 의사
      icon: me
      en: I'm calling for help now, and the latex is coming off the field.
      ok: true
    - who: 수술 기록
      icon: board
      en: Help called; latex removed from the field.
      ok: true
    why: 뜻은 셋 다 '도움'이에요. 마취과 의사에게 '당황하지 마세요' 하고 달래는 말투는 환자·보호자에게나 맞아요. 의료진끼리는 부르고 있다고 짧고 분명하게 알려요.

### 뉘앙스 15·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-remove
    - w-field
    - w-latex
    who: 간호사 → 마취과 의사 · 노출원을 치우며
    icon: me
    before:
    - ''
    - I'll remove the latex whenever things settle down.
    - ''
    options:
    - I'll remove the latex whenever things settle down.
    - I'll look into where the latex might be in a moment.
    - Removing all latex from the field now.
    answer: Removing all latex from the field now.
    notes:
      I'll remove the latex whenever things settle down.: 노출원 제거를 나중으로 미루면 노출이 이어진다.
      I'll look into where the latex might be in a moment.: 찾아보겠다는 말은 지금 치우고 있다는 보고가 아니다.
      Removing all latex from the field now.: 지금 하고 있는 행동을 짧게 보고한다.
    why: 노출이 의심되면 노출원 제거는 미루지 않아요. 지금 하고 있다는 사실을 짧게 알려야 마취과 의사가 처치에 집중해요.
    ko: 지금 필드에서 라텍스를 전부 제거하고 있어요

### order 15 — B와 같음
지금:
  ko 라텍스 아나필락시스 4문장 순서 · why 증상을 보고 아나필락시스 같다고 알리고, 그래서 도움을 부르며 노출원을 제거한 뒤, 마취과 지시에 맞춰 에피네프린을 준비해 두고, 계속 지켜봐요.
  - She's flushed and wheezing — this looks like anaphylaxis. | 홍조에 쌕쌕거려요 — 아나필락시스 같아요 | 알림
  - So I'm calling for help and removing all latex from the field now. | 그래서 지금 도움을 부르고 필드에서 라텍스를 전부 제거하고 있어요 | 조치
  - Epinephrine is drawn up and ready for your order. | 에피네프린은 뽑아 올려 두었고 지시를 기다려요 | 준비
  - I'll keep her pressure and skin in view and chart everything after this. | 혈압과 피부를 계속 보고 이후 전부 기록할게요 | 감시

## 16. 원인 미상 술중 반응 — seed 바뀜, 전부 실음
- persona: Alan Petrov (마취과 의사) · mood worried · 분석적이고 침착함 · 감별 과정을 짚어 말한다 · role colleague
- tagline: This rash came out of nowhere — my first guess is one of the drugs.
- brief: 원인 미상의 술중 반응에서 라텍스를 감별해 노출원을 배제하세요.
- goals: ['술중 반응의 원인으로 라텍스를 감별한다', '라텍스 노출원을 배제하고 제거한다']
- keyPhrases: ["Let's check what latex she may have contacted.", 'Hold any new medications while we investigate.', "I'll pull all latex items off the field."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 마취과 의사 · worried · 분석적이고 침착함 · 감별 과정을 짚어 말한다
  - 옛 tagline: She's reacting and I don't know why — let's rule out latex before we blame the drugs.

### 16.0 (keyPhrase) — B와 다른 필드: ko, chunks, decoy, distractorsKo
지금:
  en: Let's check what latex she may have contacted.
  ko: 환자가 어떤 라텍스에 닿았을 수 있는지 확인합시다.
  chunks: Let's check / what latex / she may have contacted / .
  goal: 1 · tag: 원인 확인 · icon: magnify
  why: Let's check로 함께 알아보자는 제안 꼴이고, what latex she may have contacted에서 may have로 확정하지 않은 추측을 담아요.
  distractorsKo: ['환자가 닿았을 라텍스를 찾으면 바로 빼냅시다.', '라텍스는 카테터나 지혈대, 튜브에도 쓰여요.']
  blank: latex ← ['latex', 'metal', 'soap', 'lotion']
  decoy: she may have swallowed
    decoy@0: she may have swallowed what latex she may have contacted.
    decoy@1: Let's check she may have swallowed she may have contacted.
    decoy@2: Let's check what latex she may have swallowed.
검토 B가 본 옛 값:
  en: Let's check what latex she may have contacted.
  ko: 그녀가 접촉했을 라텍스가 뭔지 확인합시다.
  chunks: Let's check / what latex / she may have / contacted / .
  goal: 1 · tag: 원인 확인 · icon: magnify
  why: Let's check로 함께 알아보자는 제안 꼴이고, what latex she may have contacted에서 may have로 확정하지 않은 추측을 담아요.
  distractorsKo: ['접촉한 라텍스를 찾으면 바로 빼냅시다.', '라텍스는 카테터나 지혈대에도 쓰여요.']
  blank: latex ← ['latex', 'metal', 'soap', 'lotion']
  decoy: swallowed

### 16.1 — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo, blank
지금:
  en: Should we hold any new medications while we investigate?
  ko: 조사하는 동안 새 약물은 보류할까요?
  chunks: Should we hold / any new medications / while / we investigate / ?
  goal: 1 · tag: 보류 묻기 · icon: pill
  why: Should we hold…?로 새 약을 멈출지 묻는 꼴이라 결정은 마취과 의사에게 남겨요. while we investigate로 원인을 찾는 동안만이라는 기간을 붙여요.
  distractorsKo: ['케이스가 끝날 때까지 새 약물은 보류할까요?', '흔한 원인은 근이완제와 항생제예요.']
  blank: hold ← ['sort', 'hold', 'stack', 'count']
  decoy: any new tubing
    decoy@0: any new tubing any new medications while we investigate?
    decoy@1: Should we hold any new tubing while we investigate?
    decoy@2: Should we hold any new medications any new tubing we investigate?
    decoy@3: Should we hold any new medications while any new tubing?
검토 B가 본 옛 값:
  en: Hold any new medications while we investigate.
  ko: 조사하는 동안 새 약물은 보류해 주세요.
  chunks: Hold any new medications / while we / investigate / .
  goal: 1 · tag: 약물 보류 · icon: pill
  why: Hold any new medications처럼 any로 새 약물은 무엇이든 멈추라는 뜻을 담고, while we investigate로 기간을 정해요.
  distractorsKo: ['근이완제와 항생제가 흔한 원인이에요.', '새 약물은 처방 순서대로 준비돼요.']
  blank: Hold ← ['Sort', 'Hold', 'Stack', 'Count']
  decoy: any new tubing

### 16.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: I'll pull all latex items off the field.
  ko: 라텍스 물품은 전부 필드에서 빼낼게요.
  chunks: I'll pull / all latex items / off the field / .
  goal: 2 · tag: 노출원 제거 · icon: run
  why: all latex items로 하나도 남기지 않는 범위를 밝히고, off the field로 빼낼 곳을 분명히 해요.
  distractorsKo: ['빼낸 라텍스 물품은 밖으로 내보낼게요.', '라텍스 물품은 포장에 경고가 찍혀요.']
  blank: latex ← ['sterile', 'spare', 'latex', 'paper']
  decoy: all nitrile items
    decoy@0: all nitrile items all latex items off the field.
    decoy@1: I'll pull all nitrile items off the field.
    decoy@2: I'll pull all latex items all nitrile items.
검토 B가 본 옛 값:
  en: I'll pull all latex items off the field.
  ko: 라텍스 물품은 전부 필드에서 빼낼게요.
  chunks: I'll pull / all latex / items / off the field / .
  goal: 2 · tag: 노출원 제거 · icon: run
  why: all latex items로 하나도 남기지 않는 범위를 밝히고, off the field로 빼낼 곳을 분명히 해요.
  distractorsKo: ['빼낸 라텍스 물품은 밖으로 내보낼게요.', '라텍스 물품은 포장에 경고가 찍혀요.']
  blank: latex ← ['sterile', 'spare', 'latex', 'paper']
  decoy: were found

### 16.3 — B와 다른 필드: 없음
지금:
  en: She's reacting, and we need to rule out latex first.
  ko: 반응하고 있으니 먼저 라텍스를 배제해야 해요.
  chunks: She's reacting, / and we need / to rule out latex / first / .
  goal: 1 · tag: 우선순위 · icon: siren
  why: rule out은 가능성을 하나씩 지워 간다는 뜻이고, first로 라텍스가 가장 먼저라는 순서를 정해요.
  distractorsKo: ['열이 나고 있으니 먼저 라텍스를 배제해야 해요.', '라텍스는 수술 중 반응의 원인 중 하나예요.']
  blank: reacting ← ['resting', 'working', 'waiting', 'reacting']
  decoy: to stay calm
    decoy@0: to stay calm and we need to rule out latex first.
    decoy@1: She's reacting, to stay calm to rule out latex first.
    decoy@2: She's reacting, and we need to stay calm first.
    decoy@3: She's reacting, and we need to rule out latex to stay calm.

### 16.4 — B와 다른 필드: 없음
지금:
  en: Let's not blame the drugs until we check the latex.
  ko: 라텍스를 확인할 때까지 약물 탓을 하지 맙시다.
  chunks: Let's not blame / the drugs / until we check / the latex / .
  goal: 1 · tag: 원인 확인 · icon: bulb
  why: until로 라텍스를 확인하기 전에는 약물 탓을 미루자는 시점을 정하고, Let's not은 부드러운 금지예요.
  distractorsKo: ['라텍스를 확인할 때까지 약병 라벨을 정리합시다.', '라텍스를 확인할 때까지 화면을 계속 봅시다.']
  blank: blame ← ['blame', 'chart', 'count', 'stock']
  decoy: is to blame
    decoy@0: is to blame the drugs until we check the latex.
    decoy@1: Let's not blame is to blame until we check the latex.
    decoy@2: Let's not blame the drugs is to blame the latex.
    decoy@3: Let's not blame the drugs until we check is to blame.

### 16.5 — B와 다른 필드: 없음
지금:
  en: I'm holding the medications while we investigate the reaction.
  ko: 반응을 조사하는 동안 약물을 보류하고 있어요.
  chunks: I'm holding / the medications / while we investigate / the reaction / .
  goal: 2 · tag: 약물 보류 · icon: pill
  why: I'm holding처럼 진행형으로 지금 약물을 멈추고 있다는 걸 알리고, 조사하는 동안이라는 기간을 밝혀요.
  distractorsKo: ['조사하는 동안 약물 일부만 보류하고 있어요.', '반응을 조사하는 동안 약물 이름을 적어 두고 있어요.']
  blank: holding ← ['counting', 'holding', 'labeling', 'charting']
  decoy: the room
    decoy@0: the room the medications while we investigate the reaction.
    decoy@1: I'm holding the room while we investigate the reaction.
    decoy@2: I'm holding the medications the room the reaction.
    decoy@3: I'm holding the medications while we investigate the room.

### 뉘앙스 16·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-react
    - w-ruleout
    cue: 이미 반응이 나타나고 있는데 원인은 모르는 상황이에요. 마취과 의사에게 사실만 알리는 한 줄은?
    scale:
    - She might be reacting.
    - She's reacting, and we don't know why.
    - She's reacting to the latex.
    answerAt: 1
    why: 반응이 이미 나타났으면 'might be'로 흐리지 말고 'reacting'이라고 분명히 말하되 원인은 모른다고 말해요. 'to the latex'라고 원인까지 정하면 아직 모르는 것을 아는 것처럼 말하게 돼요.
    example: She's reacting, and we need to rule out latex first.
    exKo: 반응하고 있으니 먼저 라텍스를 배제해야 해요.

### 뉘앙스 16·1 context — B와 같음
지금:
    kind: context
    words:
    - w-item
    word: item
    ko: 물품
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: Pulling every latex item off the field now.
      ok: true
    - who: 수술 기록
      icon: board
      en: Latex items removed from the field; cause of reaction still under review.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: me
      en: Let's gently take the latex items off the field, nice and easy, okay?
      ok: false
      fix: I'll pull all latex items off the field.
    why: 뜻은 셋 다 '물품'이에요. '천천히, 부드럽게, 괜찮죠?' 하는 달래는 말투는 환자에게나 맞아요. 급할 때 동료에게는 무엇을 지금 치우는지 짧고 분명하게 말해요.

### 뉘앙스 16·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-pull
    - w-latex
    - w-item
    - w-off
    - w-field
    who: 간호사 → 마취과 의사 · 원인을 모를 때 노출원부터
    icon: me
    before:
    - ''
    - I'll leave the latex items on the field for now.
    - ''
    options:
    - I'll leave the latex items on the field for now.
    - I'll pull all latex items off the field.
    - I'll ask someone to look at the latex items later.
    answer: I'll pull all latex items off the field.
    notes:
      I'll leave the latex items on the field for now.: 라텍스 물품을 필드에 두면 노출이 이어질 수 있다.
      I'll pull all latex items off the field.: 내가 지금 할 수 있는 노출원 제거를 분명히 말한다.
      I'll ask someone to look at the latex items later.: 남에게 넘기고 나중으로 미뤄 지금 치우지 않는다.
    why: 원인을 모르는 반응에서도 노출원일 수 있는 라텍스 물품을 필드에서 치우는 것은 간호사가 바로 할 수 있는 일이에요. 미루지 않고 내가 한다고 말해요.
    ko: 라텍스 물품은 전부 필드에서 빼낼게요

### order 16 — B와 다름
지금:
  ko 원인 미상 술중 반응 4문장 순서 · why 반응이 있다고 알리며 라텍스 확인이 먼저임을 말하고, 라텍스 물품을 필드에서 빼내고, 그것들을 빼는 동안 새 약물은 보류할지 묻고, 다 빠지면 접촉한 라텍스가 무엇인지 확인해요.
  - She's reacting, and we need to rule out latex first. | 반응하고 있으니 먼저 라텍스를 배제해야 해요 | 알림
  - I'll pull all latex items off the field right now. | 라텍스 물품은 지금 바로 전부 필드에서 빼낼게요 | 제거
  - While they're coming off, should we hold any new medications? | 그것들을 빼는 동안 새 약물은 보류할까요? | 보류
  - Once those are out, let's check what latex she may have contacted. | 그것들이 나가면 환자가 어떤 라텍스에 닿았을 수 있는지 확인합시다 | 확인
검토 B가 본 옛 order:
  ko 원인 미상 술중 반응 4문장 순서 · why 반응이 있다고 알리며 라텍스 확인이 먼저임을 말하고, 라텍스 물품을 필드에서 빼내고, 그것들을 빼는 동안 새 약물은 보류하고, 다 빠지면 접촉한 라텍스가 무엇인지 확인해요.
  - She's reacting, and we need to rule out latex first. | 반응하고 있으니 먼저 라텍스를 배제해야 해요 | 알림
  - I'll pull all latex items off the field right now. | 라텍스 물품은 지금 바로 전부 필드에서 빼낼게요 | 제거
  - While they're coming off, hold any new medications. | 그것들을 빼는 동안 새 약물은 보류해 주세요 | 보류
  - Once those are out, let's check what latex she may have contacted. | 그것들이 나가면 그녀가 접촉했을 라텍스가 뭔지 확인합시다 | 확인

## 17. 노출원 즉시 제거 — seed 바뀜, 전부 실음
- persona: Teresa Nolan (스크럽 간호사) · mood panic · 당황했지만 빨리 움직인다 · 본 것을 다급하게 알리고 지시를 구한다 · role colleague
- tagline: She's starting to flush — what do you need from us on the field?
- brief: 라텍스 반응의 노출원을 즉시 찾아 제거하고 필드를 정화하세요.
- goals: ['라텍스 노출원을 즉시 식별해 제거한다', '수술 필드를 라텍스 프리로 정화한다']
- keyPhrases: ['Remove every latex item from the field now.', 'Everyone re-glove with latex-free gloves.', 'Wipe down anything that touched latex.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회 간호사 · panic · 결단력 있고 빠름 · 명령조로 지시한다
  - 옛 tagline: Latex gloves are still on the field — strip them off and reglove everyone right now.

### 17.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Remove every latex item from the field now.
  ko: 지금 필드의 라텍스 물품을 전부 제거하세요.
  chunks: Remove / every latex item / from the field / now / .
  goal: 1 · tag: 제거 지시 · icon: run
  why: Remove every latex item처럼 every로 하나도 남기지 않는 범위를 밝히고, now로 지금 하라는 시점을 분명히 해요.
  distractorsKo: ['제거한 라텍스 물품은 봉투에 담아 주세요.', '필드 위 물품은 전부 멸균포 위에 놓여요.']
  blank: latex ← ['metal', 'paper', 'latex', 'steel']
  decoy: every plastic item
    decoy@0: every plastic item every latex item from the field now.
    decoy@1: Remove every plastic item from the field now.
    decoy@2: Remove every latex item every plastic item now.
    decoy@3: Remove every latex item from the field every plastic item.

### 17.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Everyone re-glove with latex-free gloves.
  ko: 모두 라텍스 프리 장갑으로 다시 끼세요.
  chunks: Everyone / re-glove / with latex-free gloves / .
  goal: 1 · tag: 장갑 교체 · icon: bandage
  why: re-glove는 장갑을 다시 낀다는 한 단어이고, with latex-free gloves로 무엇으로 끼는지 못 박아요.
  distractorsKo: ['모두 라텍스 프리 장갑을 받아 가세요.', '라텍스 프리 장갑은 위쪽 칸에 놓여요.']
  blank: re-glove ← ['re-gown', 're-scrub', 're-drape', 're-glove']
  decoy: at the sink
    decoy@0: at the sink re-glove with latex-free gloves.
    decoy@1: Everyone at the sink with latex-free gloves.
    decoy@2: Everyone re-glove at the sink.
검토 B가 본 옛 값:
  en: Everyone re-glove with latex-free gloves.
  ko: 모두 라텍스 프리 장갑으로 다시 끼세요.
  chunks: Everyone re-glove / with latex-free / gloves / .
  goal: 1 · tag: 장갑 교체 · icon: bandage
  why: re-glove는 장갑을 다시 낀다는 한 단어이고, with latex-free gloves로 무엇으로 끼는지 못 박아요.
  distractorsKo: ['모두 라텍스 프리 장갑을 받아 가세요.', '라텍스 프리 장갑은 위쪽 칸에 놓여요.']
  blank: re-glove ← ['re-gown', 're-scrub', 're-drape', 're-glove']
  decoy: at the sink

### 17.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Wipe down anything that touched latex.
  ko: 라텍스가 닿은 건 전부 닦아 주세요.
  chunks: Wipe down / anything / that touched latex / .
  goal: 2 · tag: 닦기 지시 · icon: gear
  why: anything that touched latex에서 that절이 어떤 물건인지 한정해 닦을 범위를 정해요.
  distractorsKo: ['닿은 건 보통 장갑이나 지혈대예요.', '라텍스 단백질은 물에 녹아요.']
  blank: latex ← ['latex', 'blood', 'saline', 'water']
  decoy: that touched the floor
    decoy@0: that touched the floor anything that touched latex.
    decoy@1: Wipe down that touched the floor that touched latex.
    decoy@2: Wipe down anything that touched the floor.
검토 B가 본 옛 값:
  en: Wipe down anything that touched latex.
  ko: 라텍스가 닿은 건 전부 닦아 주세요.
  chunks: Wipe down / anything that touched / latex / .
  goal: 2 · tag: 닦기 지시 · icon: gear
  why: anything that touched latex에서 that절이 어떤 물건인지 한정해 닦을 범위를 정해요.
  distractorsKo: ['닿은 건 보통 장갑이나 지혈대예요.', '라텍스 단백질은 물에 녹아요.']
  blank: latex ← ['latex', 'blood', 'saline', 'water']
  decoy: the floor

### 17.3 — B와 다른 필드: 없음
지금:
  en: Latex gloves are still on the field — strip them off.
  ko: 라텍스 장갑이 아직 필드에 있어요 — 벗겨 내세요.
  chunks: Latex gloves / are still / on the field / — strip them off / .
  goal: 1 · tag: 제거 지시 · icon: run
  why: still로 이미 알려 줬는데도 남아 있다는 급박함을 담고, strip them off는 거칠게 벗겨 내는 말이에요.
  distractorsKo: ['라텍스 장갑이 또 필드에 있어요 — 벗겨 내세요.', '벗긴 장갑은 필드 밖 봉투에 바로 버려요.']
  blank: Latex ← ['Nitrile', 'Latex', 'Vinyl', 'Cotton']
  decoy: — they're torn
    decoy@0: — they're torn are still on the field — strip them off.
    decoy@1: Latex gloves — they're torn on the field — strip them off.
    decoy@2: Latex gloves are still — they're torn — strip them off.
    decoy@3: Latex gloves are still on the field — they're torn.

### 17.4 — B와 다른 필드: 없음
지금:
  en: Everyone needs to re-glove right now.
  ko: 다들 지금 바로 다시 장갑을 껴야 해요.
  chunks: Everyone needs / to re-glove / right now / .
  goal: 2 · tag: 장갑 교체 · icon: bandage
  why: needs to ... right now로 필요와 시점을 한 문장에 담아 급한 지시를 부드럽게 전해요.
  distractorsKo: ['다들 다시 낀 장갑이 니트릴인지 봐요.', '장갑을 바꾸면 노출이 바로 줄어요.']
  blank: re-glove ← ['re-gown', 're-scrub', 're-glove', 're-drape']
  decoy: at the door
    decoy@0: at the door to re-glove right now.
    decoy@1: Everyone needs at the door right now.
    decoy@2: Everyone needs to re-glove at the door.

### 17.5 — B와 다른 필드: 없음
지금:
  en: I'm wiping down everything that touched the latex items.
  ko: 라텍스 물품에 닿은 걸 전부 닦고 있어요.
  chunks: I'm wiping down / everything / that touched / the latex items / .
  goal: 2 · tag: 진행 알림 · icon: gear
  why: I'm wiping down처럼 진행형으로 지금 하고 있다는 걸 알리고, everything that으로 범위를 크게 잡아요.
  distractorsKo: ['라텍스 물품에 닿은 걸 다 못 닦았어요.', '닦은 물품은 다 마르면 다시 써요.']
  blank: wiping ← ['writing', 'counting', 'taking', 'wiping']
  decoy: the drapes
    decoy@0: the drapes everything that touched the latex items.
    decoy@1: I'm wiping down the drapes that touched the latex items.
    decoy@2: I'm wiping down everything the drapes the latex items.
    decoy@3: I'm wiping down everything that touched the drapes.

### 뉘앙스 17·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-everyone
    - w-reglove
    - w-glove
    cue: 필드에 라텍스 장갑이 남아 있었고, 누가 무엇을 만졌는지 알 수 없어요. 다시 장갑을 끼라고 할 때는?
    scale:
    - Whoever touched latex, re-glove.
    - The scrub team, re-glove.
    - Everyone re-glove right now.
    answerAt: 2
    why: 범위가 점점 넓어지는 지시예요. 필드에 라텍스 장갑이 있었다면 방 안 모두가 같은 기준으로 바꿔야 해서 'Everyone'이 맞아요.
    example: Everyone needs to re-glove right now.
    exKo: 다들 지금 바로 다시 장갑을 껴야 해요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-everyone
    - w-reglove
    - w-glove
    cue: 필드에 라텍스 장갑이 남아 있었어요. 방 안의 모두가 지금 바꿔 끼워야 하는 상황에서, 가장 넓게 지시하는 말은?
    scale:
    - Whoever touched latex, re-glove.
    - The scrub team, re-glove.
    - Everyone re-glove right now.
    answerAt: 2
    why: 범위가 점점 넓어지는 지시예요. 필드에 라텍스 장갑이 있었다면 방 안 모두가 같은 기준으로 바꿔야 해서 'Everyone'이 맞아요.
    example: Everyone needs to re-glove right now.
    exKo: 다들 지금 바로 다시 장갑을 껴야 해요.

### 뉘앙스 17·1 context — B와 같음
지금:
    kind: context
    words:
    - w-remove
    word: remove
    ko: 제거하다
    scenes:
    - who: 간호사 → 동료
      icon: me
      en: Latex gloves are still on the field — remove them now.
      ok: true
    - who: 간호사 → 동료
      icon: me
      en: Let's calmly remove all the latex items from the field when we get a chance, okay?
      ok: false
      fix: Remove every latex item from the field now.
    - who: 수술 기록
      icon: board
      en: Latex items removed from the field; team re-gloved.
      ok: true
    why: 뜻은 셋 다 '제거하다'예요. '여유 될 때 차분히, 괜찮죠?' 하는 느긋한 말투는 급한 지시에 맞지 않아요. 위기에서는 무엇을 지금 하라고 분명히 말해요.

### 뉘앙스 17·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-wipe
    - w-touch
    - w-latex
    who: 간호사 → 동료 · 닿은 물건을 닦으라고
    icon: me
    before:
    - ''
    - Just leave anything that touched latex, it's probably fine.
    - ''
    options:
    - Wipe down anything that touched latex.
    - Wipe down only what looks dirty.
    - Just leave anything that touched latex, it's probably fine.
    answer: Wipe down anything that touched latex.
    notes:
      Wipe down anything that touched latex.: 범위(라텍스가 닿은 모든 것)를 분명히 말한다.
      Wipe down only what looks dirty.: 눈에 보이는 것만 닦으면 라텍스가 묻은 곳을 놓친다.
      Just leave anything that touched latex, it's probably fine.: 그대로 두면 라텍스가 남아 반응이 이어질 수 있다.
    why: 노출원이 닿은 물건은 눈에 보이든 아니든 모두 닦도록, 범위를 분명하게 말해요.
    ko: 라텍스가 닿은 건 전부 닦아 주세요

### order 17 — B와 같음
지금:
  ko 노출원 즉시 제거 4문장 순서 · why 필드의 라텍스 물품을 먼저 제거하라고 지시하고, 아직 남은 장갑을 벗기고, 그 장갑을 벗으면 모두 라텍스 프리 장갑으로 다시 끼고, 그 뒤 닿은 것을 닦아요.
  - First, remove every latex item from the field now. | 먼저 지금 필드의 라텍스 물품을 전부 제거하세요 | 제거
  - Latex gloves are still on the field — strip them off. | 라텍스 장갑이 아직 필드에 있어요 — 벗겨 내세요 | 추가
  - Once those gloves are off, everyone needs to re-glove with latex-free ones. | 그 장갑을 벗으면 모두 라텍스 프리 장갑으로 다시 껴야 해요 | 교체
  - After that, wipe down anything that touched latex. | 그 뒤 라텍스가 닿은 건 전부 닦아 주세요 | 청소

## 18. 순환 허탈 epinephrine
- persona: Vincent Ma (마취과 의사) · mood panic · 신속하고 집중적 · 짧게 지시한다 · role colleague
- tagline: Her pressure's bottoming out — I need epinephrine and a fluid bolus wide open, now.
- brief: 라텍스 반응으로 인한 순환 허탈에 epinephrine 투여를 신속히 지원하세요.
- goals: ['순환 허탈을 인지하고 epinephrine를 준비한다', '수액 소생과 활력징후 감시를 지원한다']
- keyPhrases: ['Epinephrine is ready — tell me the dose.', 'Fluids are wide open through the large-bore line.', "I'm cycling the blood pressure every minute."]

### 18.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Fluids are wide open through the large-bore line.
  ko: 대구경 라인으로 수액이 활짝 열려 있어요.
  chunks: Fluids / are wide open / through the large-bore line / .
  goal: 1 · tag: 수액 보고 · icon: gear
  why: wide open through처럼 열린 정도와 통로를 함께 말해 수액이 얼마나 빨리 들어가는지 그림이 그려져요.
  distractorsKo: ['대구경 라인으로 수액이 천천히 들어가요.', '수액 걸이대는 침대 머리맡에 세워요.']
  blank: line ← ['bag', 'line', 'pole', 'tray']
  decoy: are running slow
    decoy@0: are running slow are wide open through the large-bore line.
    decoy@1: Fluids are running slow through the large-bore line.
    decoy@2: Fluids are wide open are running slow.
검토 B가 본 옛 값:
  en: Fluids are wide open through the large-bore line.
  ko: 대구경 라인으로 수액이 활짝 열려 있어요.
  chunks: Fluids are / wide open / through the large-bore / line / .
  goal: 1 · tag: 수액 보고 · icon: gear
  why: wide open through처럼 열린 정도와 통로를 함께 말해 수액이 얼마나 빨리 들어가는지 그림이 그려져요.
  distractorsKo: ['대구경 라인으로 수액이 천천히 들어가요.', '수액 걸이대는 침대 머리맡에 세워요.']
  blank: line ← ['bag', 'line', 'pole', 'tray']
  decoy: running slow

### 18.3 — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo
지금:
  en: Her pressure's bottoming out — I'm calling for help now.
  ko: 혈압이 바닥을 치고 있어요 — 지금 도움을 부르고 있어요.
  chunks: Her pressure's bottoming out / — I'm calling / for help / now / .
  goal: 1 · tag: 상황 알림 · icon: siren
  why: 상황을 먼저 알린 뒤 — I'm calling for help now로 지금 하는 행동을 이어 말해요. 진행형이라 도움이 이미 움직이고 있음이 분명해요.
  distractorsKo: ['혈압이 바닥을 치고 있어요 — 알람이 계속 울려요.', '혈압이 바닥을 치고 있어요 — 맥박도 계속 빨라져요.']
  blank: Her ← ['His', 'My', 'Your', 'Her']
  decoy: The cuff is loose
    decoy@0: The cuff is loose — I'm calling for help now.
    decoy@1: Her pressure's bottoming out The cuff is loose for help now.
    decoy@2: Her pressure's bottoming out — I'm calling The cuff is loose now.
    decoy@3: Her pressure's bottoming out — I'm calling for help The cuff is loose.
검토 B가 본 옛 값:
  en: Her pressure's bottoming out — I need epinephrine now.
  ko: 혈압이 바닥을 치고 있어요 — 에피네프린이 필요해요.
  chunks: Her pressure's bottoming out / — I need / epinephrine / now / .
  goal: 1 · tag: 요청 받기 · icon: pill
  why: I need는 필요한 것을 직접 말하는 꼴이라 마취과 의사가 급할 때 짧게 요구하는 표현이에요.
  distractorsKo: ['혈압이 바닥을 치고 있어요 — 알람이 계속 울려요.', '혈압이 바닥을 치고 있어요 — 맥박도 빨라요.']
  blank: Her ← ['His', 'My', 'Your', 'Her']
  decoy: The cuff is loose

### 18.4 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: The fluid bolus is running wide open through the large-bore line.
  ko: 대구경 라인으로 수액 볼루스가 활짝 들어가고 있어요.
  chunks: The fluid bolus / is running wide open / through / the large-bore line / .
  goal: 1 · tag: 수액 보고 · icon: gear
  why: is running wide open으로 수액이 지금 활짝 들어가고 있다는 상태를 보고하고, through the large-bore line으로 어느 통로인지 밝혀요.
  distractorsKo: ['대구경 라인으로 수액 볼루스가 천천히 들어가고 있어요.', '대구경 라인은 보통 팔이나 손등에 잡아 두어요.']
  blank: bolus ← ['bolus', 'pole', 'cart', 'chart']
  decoy: the warmer
    decoy@0: the warmer is running wide open through the large-bore line.
    decoy@1: The fluid bolus the warmer through the large-bore line.
    decoy@2: The fluid bolus is running wide open the warmer the large-bore line.
    decoy@3: The fluid bolus is running wide open through the warmer.
검토 B가 본 옛 값:
  en: Open the fluid bolus wide through the large-bore line.
  ko: 대구경 라인으로 수액 볼루스를 활짝 여세요.
  chunks: Open / the fluid bolus wide / through the large-bore / line / .
  goal: 1 · tag: 수액 지시 · icon: gear
  why: wide ... through the large-bore line에서 wide가 열림 정도를, 뒤 구절이 쓸 통로를 정해요.
  distractorsKo: ['볼루스는 압력 백으로 더 빨리 들어가요.', '대구경 라인은 팔이나 손등에 잡아요.']
  blank: bolus ← ['bolus', 'pole', 'cart', 'chart']
  decoy: from the warmer

### 18.5 — B와 다른 필드: ko, chunks, distractorsKo
지금:
  en: I'll cycle her blood pressure every single minute.
  ko: 매분 환자 혈압을 반복 측정할게요.
  chunks: I'll cycle / her blood pressure / every single minute / .
  goal: 2 · tag: 감시 보고 · icon: monitor
  why: every single minute에서 single이 매분 하나도 빠지지 않는다는 뜻을 더 강하게 만들어요.
  distractorsKo: ['환자 혈압은 화면 맨 위에 떠요.', '환자 혈압은 커프로 팔에서 재요.']
  blank: her ← ['his', 'her', 'my', 'your']
  decoy: on the screen
    decoy@0: on the screen her blood pressure every single minute.
    decoy@1: I'll cycle on the screen every single minute.
    decoy@2: I'll cycle her blood pressure on the screen.
검토 B가 본 옛 값:
  en: I'll cycle her blood pressure every single minute.
  ko: 매분 그녀의 혈압을 반복 측정할게요.
  chunks: I'll cycle / her blood pressure / every single / minute / .
  goal: 2 · tag: 감시 보고 · icon: monitor
  why: every single minute에서 single이 매분 하나도 빠지지 않는다는 뜻을 더 강하게 만들어요.
  distractorsKo: ['그녀의 혈압은 화면 맨 위에 떠요.', '그녀의 혈압은 커프로 팔에서 재요.']
  blank: her ← ['his', 'her', 'my', 'your']
  decoy: on the screen

### 뉘앙스 18·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-epinephrine
    - w-ready
    - w-dose
    - w-tell
    cue: 에피네프린이 카트에 있는 것만 확인했고, 아직 꺼내 뽑아 올리지는 않았어요.
    scale:
    - Epinephrine is on the cart.
    - Epinephrine is drawn up.
    - Epinephrine is ready — tell me the dose.
    answerAt: 0
    why: 카트에 있는 것, 뽑아 올린 것, 쓸 준비가 끝나 용량을 기다리는 것은 단계가 달라요. 단계를 정확히 말해야 마취과 의사가 지금 쓸 수 있는지 알아요.
    example: Epinephrine is ready — tell me the dose.
    exKo: 에피네프린 준비됐어요 — 용량을 말해 주세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-epinephrine
    - w-ready
    - w-dose
    - w-tell
    cue: 에피네프린을 카트에서 막 꺼냈을 뿐, 아직 뽑아 올리지는 않았어요.
    scale:
    - Epinephrine is on the cart.
    - Epinephrine is drawn up.
    - Epinephrine is ready — tell me the dose.
    answerAt: 0
    why: 카트에 있는 것, 뽑아 올린 것, 쓸 준비가 끝나 용량을 기다리는 것은 단계가 달라요. 단계를 정확히 말해야 마취과 의사가 지금 쓸 수 있는지 알아요.
    example: Epinephrine is ready — tell me the dose.
    exKo: 에피네프린 준비됐어요 — 용량을 말해 주세요.

### 뉘앙스 18·1 context — B와 다름
지금:
    kind: context
    words:
    - w-dose
    word: dose
    ko: 용량
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: Epinephrine is ready — tell me the dose.
      ok: true
    - who: 수술 기록
      icon: board
      en: Epinephrine prepared; dose confirmed with anesthesia.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: me
      en: Sorry to bother you — whenever you're ready, could you perhaps tell me the dose?
      ok: false
      fix: Epinephrine's ready — what's the dose?
    why: 뜻은 셋 다 '용량'이에요. 위기에서 '죄송한데 괜찮으실 때' 하고 조심스럽게 물으면 답이 늦어져요. 의료진끼리는 필요한 것(용량)만 짧고 분명하게 물어요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-dose
    word: dose
    ko: 용량
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: Epinephrine is ready — tell me the dose.
      ok: true
    - who: 수술 기록
      icon: board
      en: Epinephrine prepared; dose confirmed before drawing up.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: me
      en: Sorry to bother you — whenever you're ready, could you perhaps tell me the dose?
      ok: false
      fix: Epinephrine's ready — what's the dose?
    why: 뜻은 셋 다 '용량'이에요. 위기에서 '죄송한데 괜찮으실 때' 하고 조심스럽게 물으면 답이 늦어져요. 의료진끼리는 필요한 것(용량)만 짧고 분명하게 물어요.

## 19. 기관지 경련 대응 — seed 바뀜, 전부 실음
- persona: Hannah Reyes (마취과 의사) · mood panic · 침착하나 다급함 · 긴박하게 요청한다 · role colleague
- tagline: She's tight and I can barely ventilate — bronchospasm from the latex, get me a bronchodilator.
- brief: 라텍스 반응으로 인한 기관지 경련을 인지하고 기도 처치를 지원하세요.
- goals: ['기관지 경련을 인지하고 기도 처치를 지원한다', '기관지 확장제를 준비하고 산소는 마취과와 확인한다']
- keyPhrases: ["I'll get the bronchodilator ready now.", 'Increasing oxygen to one hundred percent.', 'Epinephrine is standing by if she worsens.']
- 바뀐 seed 필드: goals
  - 옛 persona: 마취과 의사 · panic · 침착하나 다급함 · 긴박하게 요청한다
  - 옛 goals: ['기관지 경련을 인지하고 기도 처치를 지원한다', '기관지 확장제와 산소를 신속히 준비한다']

### 19.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll get the bronchodilator ready now.
  ko: 기관지 확장제를 지금 준비할게요.
  chunks: I'll get / the bronchodilator / ready now / .
  goal: 2 · tag: 준비 알림 · icon: pill
  why: I'll get ... ready처럼 I'll로 바로 하겠다는 결심을 알리고, now로 지금 준비한다는 점을 덧붙여요.
  distractorsKo: ['기관지 확장제는 준비되면 바로 드릴게요.', '확장제는 호흡이 힘들 때 써요.']
  blank: ready ← ['sealed', 'labeled', 'ready', 'stored']
  decoy: the bed up
    decoy@0: the bed up the bronchodilator ready now.
    decoy@1: I'll get the bed up ready now.
    decoy@2: I'll get the bronchodilator the bed up.

### 19.1 — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo
지금:
  en: Should we increase oxygen to one hundred percent?
  ko: 산소를 백 퍼센트로 올릴까요?
  chunks: Should we increase / oxygen / to one hundred percent / ?
  goal: 2 · tag: 산소 묻기 · icon: speech
  why: Should we...?로 산소를 올릴지 묻는 꼴이라 결정을 마취과 의사에게 남겨요. 마취기의 산소는 마취과 의사가 조절해요.
  distractorsKo: ['산소는 언제 백 퍼센트로 올릴까요?', '산소는 벽 공급관에 연결돼요.']
  blank: oxygen ← ['humidity', 'volume', 'brightness', 'oxygen']
  decoy: the room lights
    decoy@0: the room lights oxygen to one hundred percent?
    decoy@1: Should we increase the room lights to one hundred percent?
    decoy@2: Should we increase oxygen the room lights?
검토 B가 본 옛 값:
  en: Increasing oxygen to one hundred percent.
  ko: 산소를 백 퍼센트로 늘리고 있어요.
  chunks: Increasing oxygen / to one hundred / percent / .
  goal: 2 · tag: 산소 조치 · icon: gear
  why: Increasing처럼 주어 없이 진행형만 써서 위급한 순간 동작만 짧게 알려요.
  distractorsKo: ['산소는 벽 공급관에 연결돼요.', '산소 센서는 환자 손가락에 붙어요.']
  blank: oxygen ← ['humidity', 'volume', 'brightness', 'oxygen']
  decoy: at the wall

### 19.2 — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo, blank
지금:
  en: Epinephrine is standing by — do you want it now?
  ko: 에피네프린 대기시켜 뒀어요 — 지금 쓰시겠어요?
  chunks: Epinephrine / is standing by / — do you want it / now / ?
  goal: 2 · tag: 대기 알리고 묻기 · icon: pill
  why: is standing by로 바로 쓸 수 있게 준비해 둔 상태를 알리고, do you want it now?로 지금 쓸지 물어요. 아나필락시스의 기관지 경련에는 에피네프린이 1차 약이라 기다리지 않고 바로 물어요.
  distractorsKo: ['에피네프린 대기시켜 뒀어요 — 용량은 어떻게 하시겠어요?', '아나필락시스에는 에피네프린이 1차 약이에요.']
  blank: by ← ['by', 'down', 'out', 'up']
  decoy: is moved
    decoy@0: is moved is standing by — do you want it now?
    decoy@1: Epinephrine is moved — do you want it now?
    decoy@2: Epinephrine is standing by is moved now?
    decoy@3: Epinephrine is standing by — do you want it is moved?
검토 B가 본 옛 값:
  en: Epinephrine is standing by if she worsens.
  ko: 악화되면 쓰도록 에피네프린을 대기시켜 뒀어요.
  chunks: Epinephrine is standing by / if she / worsens / .
  goal: 2 · tag: 대기 알림 · icon: pill
  why: standing by는 곧바로 쓸 수 있게 옆에 두었다는 뜻이고, if she worsens로 쓸 때를 밝혀요.
  distractorsKo: ['악화되면 보도록 알람 소리를 켜 뒀어요.', '악화되면 쓰도록 에피네프린을 약장에 넣어 뒀어요.']
  blank: worsens ← ['worsens', 'sleeps', 'leaves', 'calls']
  decoy: is moved

### 19.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: You can barely ventilate her — I'm calling for help.
  ko: 환기가 겨우 되고 있네요 — 도움을 부를게요.
  chunks: You can barely / ventilate her / — I'm calling / for help / .
  goal: 1 · tag: 상황 알림 · icon: siren
  why: You can barely ventilate her로 지금 환기가 거의 안 되는 상태를 짚고, — I'm calling for help로 내가 하는 행동을 붙여요. barely가 심각함을 전해요.
  distractorsKo: ['맥박이 겨우 잡히네요 — 도움을 부를게요.', '환기가 겨우 되고 있네요 — 가슴이 얕게 오르내려요.']
  blank: ventilate ← ['examine', 'ventilate', 'transport', 'reposition']
  decoy: see her
    decoy@0: see her ventilate her — I'm calling for help.
    decoy@1: You can barely see her — I'm calling for help.
    decoy@2: You can barely ventilate her see her for help.
    decoy@3: You can barely ventilate her — I'm calling see her.
검토 B가 본 옛 값:
  en: She's tight and I can barely ventilate her.
  ko: 조여서 겨우 환기시킬 수 있어요.
  chunks: She's tight / and I / can barely / ventilate her / .
  goal: 1 · tag: 상황 알림 · icon: siren
  why: can barely처럼 barely가 거의 안 된다는 심각함을 전하고, tight로 기도가 조인 상태를 말해요.
  distractorsKo: ['기관지가 갑자기 좁아지는 거예요.', '부어서 겨우 환기시킬 수 있어요.']
  blank: ventilate ← ['examine', 'ventilate', 'transport', 'reposition']
  decoy: see her

### 19.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo, blank
지금:
  en: Bronchospasm from the latex — I'll pull every latex item.
  ko: 라텍스로 인한 기관지 경련이네요 — 라텍스 물품은 전부 치울게요.
  chunks: Bronchospasm / from the latex / — I'll pull / every latex item / .
  goal: 1 · tag: 상황 판단 · icon: siren
  why: Bronchospasm from the latex로 병명과 원인을 명사구로 짧게 말하고, — I'll pull ...로 곧바로 노출원을 치우겠다고 이어요.
  distractorsKo: ['라텍스로 인한 기관지 경련이네요 — 기도 압력도 계속 높아져요.', '라텍스로 인한 기관지 경련이네요 — 노출원이 아직 필드에 남았어요.']
  blank: Bronchospasm ← ['Pneumonia', 'Appendicitis', 'Bronchospasm', 'Hernia']
  decoy: in the lungs
    decoy@0: in the lungs from the latex — I'll pull every latex item.
    decoy@1: Bronchospasm in the lungs — I'll pull every latex item.
    decoy@2: Bronchospasm from the latex in the lungs every latex item.
    decoy@3: Bronchospasm from the latex — I'll pull in the lungs.
검토 B가 본 옛 값:
  en: This looks like bronchospasm from the latex.
  ko: 라텍스로 인한 기관지 경련 같아요.
  chunks: This looks like / bronchospasm / from the latex / .
  goal: 1 · tag: 상황 판단 · icon: siren
  why: looks like로 확정이 아닌 판단을 말하고, from the latex로 원인을 짚어 라텍스 노출원 제거로 이어져요.
  distractorsKo: ['기도 압력이 계속 높아져요.', '노출원이 아직 필드에 남았어요.']
  blank: bronchospasm ← ['pneumonia', 'appendicitis', 'bronchospasm', 'hernia']
  decoy: in the lungs

### 19.5 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: Here's the bronchodilator, and help is on the way.
  ko: 기관지 확장제 여기 있어요, 도움도 오고 있어요.
  chunks: Here's / the bronchodilator, / and help / is on the way / .
  goal: 2 · tag: 건네며 알림 · icon: pill
  why: Here's ...로 준비한 약을 건네고, and help is on the way로 도움이 오고 있음을 덧붙여요. 쓸지, 얼마나 쓸지는 건네받는 쪽이 정해요.
  distractorsKo: ['기관지 확장제는 기관 튜브로 뿌려 넣어요.', '기관지 확장제는 보통 호흡 회로로 들어가요.']
  blank: bronchodilator ← ['thermometer', 'clipboard', 'pillow', 'bronchodilator']
  decoy: is out of date
    decoy@0: is out of date the bronchodilator, and help is on the way.
    decoy@1: Here's is out of date and help is on the way.
    decoy@2: Here's the bronchodilator, is out of date is on the way.
    decoy@3: Here's the bronchodilator, and help is out of date.
검토 B가 본 옛 값:
  en: Get me a bronchodilator and increase her oxygen now.
  ko: 기관지 확장제를 주고 산소를 지금 늘려 주세요.
  chunks: Get me / a bronchodilator / and increase / her oxygen now / .
  goal: 2 · tag: 요청 받기 · icon: pill
  why: Get me ... and increase처럼 명령 두 개를 and로 이어 한 번에 두 가지를 요청해요.
  distractorsKo: ['산소 유량은 벽에 달린 유량계에서 조절해요.', '기관지 확장제는 기관 튜브로 뿌려 넣어요.']
  blank: bronchodilator ← ['thermometer', 'clipboard', 'pillow', 'bronchodilator']
  decoy: is ready

### 뉘앙스 19·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-bronchodilator
    - w-ready
    - w-get
    cue: 기관지 확장제를 이미 준비해 두어서 지금 바로 쓸 수 있어요.
    scale:
    - I'll look for the bronchodilator.
    - I'll get the bronchodilator ready.
    - The bronchodilator is ready.
    answerAt: 2
    why: 찾는 중, 준비하는 중, 준비가 끝난 상태는 달라요. 마취과 의사가 바로 쓸 수 있는지 알도록 지금 단계를 정확히 말해요. 쓸지 말지는 마취과 의사가 정해요.
    example: I'll get the bronchodilator ready now.
    exKo: 기관지 확장제를 지금 준비할게요.

### 뉘앙스 19·1 context — B와 같음
지금:
    kind: context
    words:
    - w-bronchodilator
    word: bronchodilator
    ko: 기관지 확장제
    scenes:
    - who: 간호사 → 마취과 의사
      icon: me
      en: I'll get the bronchodilator ready now.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: me
      en: A bronchodilator is a medication that relaxes the smooth muscle around the airways, so I'm going to get one.
      ok: false
      fix: Getting the bronchodilator now.
    - who: 수술 기록
      icon: board
      en: Bronchodilator prepared for bronchospasm.
      ok: true
    why: 뜻은 셋 다 '기관지 확장제'예요. 마취과 의사는 이 약을 이미 잘 알아요. 위기에 약의 작용을 설명하면 시간이 가요. 무엇을 가져오는지만 말해요.

### 뉘앙스 19·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-epinephrine
    - w-stand
    who: 간호사 → 마취과 의사 · 에피네프린을 대기시켜 두고
    icon: me
    before:
    - ''
    - I'll give epinephrine if she worsens.
    - ''
    options:
    - Epinephrine is standing by — do you want it now?
    - I'll give epinephrine if she worsens.
    - Epinephrine is somewhere in the room if you need it.
    answer: Epinephrine is standing by — do you want it now?
    notes:
      Epinephrine is standing by — do you want it now?: 준비됐다는 사실과 함께 지금 쓸지 물어, 결정은 마취과 의사에게 남긴다.
      I'll give epinephrine if she worsens.: 투여를 간호사가 결정하겠다는 말이라 마취과 의사의 몫을 가져간다.
      Epinephrine is somewhere in the room if you need it.: 어디 있는지 모호해서 필요할 때 바로 쓸 수 없다.
    why: 투여할지, 언제 쓸지는 마취과 의사가 정해요. 간호사는 바로 쓸 수 있게 준비해 두고 지금 쓸지 물어요.
    ko: 에피네프린 대기시켜 뒀어요 — 지금 쓰시겠어요?
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-epinephrine
    - w-stand
    - w-worsen
    who: 간호사 → 마취과 의사 · 에피네프린을 대기시켜 두고
    icon: me
    before:
    - ''
    - I'll give epinephrine if she worsens.
    - ''
    options:
    - Epinephrine is standing by if she worsens.
    - I'll give epinephrine if she worsens.
    - Epinephrine is somewhere in the room if you need it.
    answer: Epinephrine is standing by if she worsens.
    notes:
      Epinephrine is standing by if she worsens.: 준비하고 기다리고 있다는 사실만 알린다. 쓰는 결정은 마취과 의사가 한다.
      I'll give epinephrine if she worsens.: 투여를 간호사가 결정하겠다는 말이라 마취과 의사의 몫을 가져간다.
      Epinephrine is somewhere in the room if you need it.: 어디 있는지 모호해서 필요할 때 바로 쓸 수 없다.
    why: 투여할지 말지는 마취과 의사가 정해요. 간호사는 바로 쓸 수 있게 준비해 두었다고 알려요.
    ko: 악화되면 쓰도록 에피네프린을 대기시켜 뒀어요

### order 19 — B와 다름
지금:
  ko 기관지 경련 대응 4문장 순서 · why 라텍스로 인한 기관지 경련이라 알리며 라텍스 물품을 치우겠다고 하고, 그래서 도움을 부르고, 도움이 오는 동안 기관지 확장제를 준비하고, 에피네프린도 준비됐다며 지금 쓸지 물어요.
  - Bronchospasm from the latex — I'll pull every latex item. | 라텍스로 인한 기관지 경련이네요 — 라텍스 물품은 전부 치울게요 | 알림
  - So I'm calling for help now. | 그래서 지금 도움을 부르고 있어요 | 조치
  - While help comes, I'll get the bronchodilator ready for your order. | 도움이 오는 동안 지시에 맞춰 기관지 확장제를 준비할게요 | 준비
  - Epinephrine is standing by too — do you want it now? | 에피네프린도 대기시켜 뒀어요 — 지금 쓰시겠어요? | 대기
검토 B가 본 옛 order:
  ko 기관지 경련 대응 4문장 순서 · why 기관지 경련으로 보인다고 알리고, 그래서 도움을 부르며 노출원을 치우고, 도움이 오는 동안 기관지 확장제를 준비하고, 그걸로 나아지지 않을 때에 대비해 에피네프린을 대기시켜요.
  - This looks like bronchospasm from the latex. | 라텍스로 인한 기관지 경련 같아요 | 알림
  - So I'm calling for help and removing the latex source now. | 그래서 지금 도움을 부르고 라텍스 노출원을 제거하고 있어요 | 조치
  - While help comes, I'll get the bronchodilator ready for your order. | 도움이 오는 동안 지시에 맞춰 기관지 확장제를 준비할게요 | 준비
  - If that doesn't ease her breathing, epinephrine is standing by. | 그걸로 숨이 편해지지 않으면 쓰도록 에피네프린을 대기시켜 뒀어요 | 대기

## 20. 반복 노출 재발 방지 — seed 바뀜, 전부 실음
- persona: Gregory Sims (마취과 의사) · mood worried · 신중하고 철저함 · 다음 할 일을 묻는다 · role colleague
- tagline: She's stable again — what do we change for the rest of this case?
- brief: 라텍스 반응 후 재노출을 차단해 반응 재발을 방지하세요.
- goals: ['라텍스 재노출을 완전히 차단한다', '반응 재발을 감시하고 기록한다']
- keyPhrases: ['Every item from here on must be latex-free.', "Let's document her reaction in the record.", 'Keep watching her for any recurrence.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 마취과 의사 · worried · 신중하고 철저함 · 재발 방지를 강조한다
  - 옛 tagline: She reacted once already — let's make sure nothing latex touches her for the rest of this case.

### 20.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Every item from here on must be latex-free.
  ko: 지금부터 모든 물품은 라텍스 프리여야 해요.
  chunks: Every item / from here on / must be / latex-free / .
  goal: 1 · tag: 재노출 방지 · icon: lock
  why: from here on으로 이 시점부터 계속이라는 기간을 분명히 하고, must be로 의무임을 알려요.
  distractorsKo: ['회복실에도 라텍스 알레르기를 알릴게요.', '라텍스 프리 물품은 전용 카트에 모아 뒀어요.']
  blank: latex-free ← ['latex-free', 'labeled', 'counted', 'boxed']
  decoy: in this room
    decoy@0: in this room from here on must be latex-free.
    decoy@1: Every item in this room must be latex-free.
    decoy@2: Every item from here on in this room latex-free.
    decoy@3: Every item from here on must be in this room.

### 20.1 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's document her reaction in the record.
  ko: 환자의 반응을 기록에 남깁시다.
  chunks: Let's document / her reaction / in the record / .
  goal: 2 · tag: 기록 제안 · icon: pencil
  why: Let's document로 함께 남기자는 제안 꼴이고, in the record로 어디에 남길지 밝혀요.
  distractorsKo: ['환자의 반응을 인계 때 전합시다.', '환자의 반응을 시간 순서로 정리합시다.']
  blank: reaction ← ['schedule', 'reaction', 'height', 'weight']
  decoy: in the lobby
    decoy@0: in the lobby her reaction in the record.
    decoy@1: Let's document in the lobby in the record.
    decoy@2: Let's document her reaction in the lobby.
검토 B가 본 옛 값:
  en: Let's document her reaction in the record.
  ko: 그녀의 반응을 기록에 남깁시다.
  chunks: Let's document / her reaction / in the record / .
  goal: 2 · tag: 기록 제안 · icon: pencil
  why: Let's document로 함께 남기자는 제안 꼴이고, in the record로 어디에 남길지 밝혀요.
  distractorsKo: ['그녀의 반응을 인계 때 전합시다.', '그녀의 반응을 시간 순서로 정리합시다.']
  blank: reaction ← ['schedule', 'reaction', 'height', 'weight']
  decoy: in the lobby

### 20.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Keep watching her for any recurrence.
  ko: 재발이 있는지 계속 지켜봐 주세요.
  chunks: Keep watching her / for / any recurrence / .
  goal: 2 · tag: 재발 감시 · icon: magnify
  why: Keep watching은 지켜보는 일을 멈추지 말라는 뜻이고, for any recurrence로 무엇을 볼지 밝혀요.
  distractorsKo: ['재발이 보이면 즉시 알려 주세요.', '재발은 반응 뒤에 다시 올 수 있어요.']
  blank: watching ← ['asking', 'calling', 'watching', 'paging']
  decoy: Keep asking her
    decoy@0: Keep asking her for any recurrence.
    decoy@1: Keep watching her Keep asking her any recurrence.
    decoy@2: Keep watching her for Keep asking her.
검토 B가 본 옛 값:
  en: Keep watching her for any recurrence.
  ko: 재발이 있는지 계속 지켜봐 주세요.
  chunks: Keep watching her / for any / recurrence / .
  goal: 2 · tag: 재발 감시 · icon: magnify
  why: Keep watching은 지켜보는 일을 멈추지 말라는 뜻이고, for any recurrence로 무엇을 볼지 밝혀요.
  distractorsKo: ['재발이 보이면 즉시 알려 주세요.', '재발은 반응 뒤에 다시 올 수 있어요.']
  blank: watching ← ['asking', 'calling', 'watching', 'paging']
  decoy: Keep asking her

### 20.3 — B와 다른 필드: 없음
지금:
  en: She reacted once already, so let's stay careful.
  ko: 이미 한 번 반응했으니 계속 조심합시다.
  chunks: She reacted once already, / so let's stay / careful / .
  goal: 1 · tag: 주의 유지 · icon: shield
  why: so로 이미 한 번 반응했다는 이유와 계속 조심하자는 결론을 이어 말해요.
  distractorsKo: ['이미 두 번 반응했으니 계속 조심합시다.', '이미 한 번 반응한 사실이 차트에 올라왔어요.']
  blank: careful ← ['late', 'quiet', 'busy', 'careful']
  decoy: calm
    decoy@0: calm so let's stay careful.
    decoy@1: She reacted once already, calm careful.
    decoy@2: She reacted once already, so let's stay calm.

### 20.4 — B와 다른 필드: 없음
지금:
  en: Let's make sure nothing latex touches her again.
  ko: 라텍스가 다시 닿지 않도록 확실히 합시다.
  chunks: Let's make sure / nothing latex / touches her again / .
  goal: 1 · tag: 재노출 방지 · icon: lock
  why: nothing latex touches her again에서 nothing이 어떤 라텍스도 예외 없다는 뜻이고, again이 재노출을 짚어요.
  distractorsKo: ['라텍스는 다시 닿으면 더 위험해요.', '라텍스가 퇴원 때까지 닿지 않도록 확실히 합시다.']
  blank: latex ← ['latex', 'sharp', 'wet', 'cold']
  decoy: wakes her again
    decoy@0: wakes her again nothing latex touches her again.
    decoy@1: Let's make sure wakes her again touches her again.
    decoy@2: Let's make sure nothing latex wakes her again.

### 20.5 — B와 다른 필드: chunks
지금:
  en: I'll watch her for the rest of this case.
  ko: 이 케이스가 끝날 때까지 계속 지켜볼게요.
  chunks: I'll / watch her / for the rest / of this case / .
  goal: 2 · tag: 감시 약속 · icon: magnify
  why: for the rest of this case로 케이스가 끝날 때까지라는 기간을 밝혀 감시를 끝까지 하겠다는 약속이에요.
  distractorsKo: ['케이스가 끝나면 회복실에 인계할게요.', '모니터 알람은 낮은 혈압에 맞춰 뒀어요.']
  blank: her ← ['him', 'her', 'them', 'it']
  decoy: is stable
    decoy@0: is stable watch her for the rest of this case.
    decoy@1: I'll is stable for the rest of this case.
    decoy@2: I'll watch her is stable of this case.
    decoy@3: I'll watch her for the rest is stable.
검토 B가 본 옛 값:
  en: I'll watch her for the rest of this case.
  ko: 이 케이스가 끝날 때까지 계속 지켜볼게요.
  chunks: I'll watch / her / for the rest / of this case / .
  goal: 2 · tag: 감시 약속 · icon: magnify
  why: for the rest of this case로 케이스가 끝날 때까지라는 기간을 밝혀 감시를 끝까지 하겠다는 약속이에요.
  distractorsKo: ['케이스가 끝나면 회복실에 인계할게요.', '모니터 알람은 낮은 혈압에 맞춰 뒀어요.']
  blank: her ← ['him', 'her', 'them', 'it']
  decoy: is stable

### 뉘앙스 20·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-item
    - w-must
    - w-free
    cue: 한 번 반응이 있었고 케이스가 아직 한참 남았어요. 앞으로의 물품 규칙을 팀에 말할 때는?
    scale:
    - I'll check the next item before I hand it over.
    - I'll check every item I hand over.
    - Every item from here on must be latex-free.
    answerAt: 2
    why: 점점 넓어지는 범위예요. 다음 물품 하나, 내가 건네는 물품, 지금부터 케이스가 끝날 때까지 모든 물품은 다음 노출을 막는 정도가 달라요.
    example: Every item from here on must be latex-free.
    exKo: 지금부터 모든 물품은 라텍스 프리여야 해요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-item
    - w-must
    - w-free
    cue: 남은 케이스 동안 모든 물품에 적용되는 가장 넓은 규칙을 말할 때예요.
    scale:
    - I'll check the next item before I hand it over.
    - I'll check every item I hand over.
    - Every item from here on must be latex-free.
    answerAt: 2
    why: 점점 넓어지는 범위예요. 다음 물품 하나, 내가 건네는 물품, 지금부터 케이스가 끝날 때까지 모든 물품은 다음 노출을 막는 정도가 달라요.
    example: Every item from here on must be latex-free.
    exKo: 지금부터 모든 물품은 라텍스 프리여야 해요.

### 뉘앙스 20·1 context — B와 같음
지금:
    kind: context
    words:
    - w-careful
    word: careful
    ko: 조심스러운
    scenes:
    - who: 간호사 → 팀
      icon: me
      en: Let's all try to be careful, everyone — nice and gentle with all the supplies, okay?
      ok: false
      fix: Let's stay careful with every item for the rest of this case.
    - who: 간호사 → 팀
      icon: me
      en: She reacted once already, so let's stay careful.
      ok: true
    - who: 수술 기록
      icon: board
      en: 'Reaction earlier in the case: staff staying careful with all supplies.'
      ok: true
    why: 뜻은 셋 다 '조심스러운'이에요. 같은 팀에게는 무엇에 대해 조심하자는지 분명히 말해요. 얼버무리면 지켜야 할 일이 되지 않아요.

### 뉘앙스 20·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-sure
    - w-nothing
    - w-latex
    - w-touch
    who: 간호사 → 팀 · 재노출을 막겠다고
    icon: me
    before:
    - ''
    - I'll check for latex when I remember.
    - ''
    options:
    - I'll check for latex when I remember.
    - Latex shouldn't be a problem again, so we can relax.
    - Let's make sure nothing latex touches her again.
    answer: Let's make sure nothing latex touches her again.
    notes:
      I'll check for latex when I remember.: 기억나면 확인한다는 말은 확인 체계가 아니다.
      Latex shouldn't be a problem again, so we can relax.: 다시 문제가 없다고 안심하는 말은 지킬 수 없고 경계를 늦춘다.
      Let's make sure nothing latex touches her again.: 다시 닿지 않게 확실히 하자는 분명한 목표를 말한다.
    why: 한 번 반응이 있었다면 경계를 늦추지 말고, 다시 닿지 않게 하자는 목표를 팀에 분명히 말해요.
    ko: 라텍스가 다시 닿지 않도록 확실히 합시다

### order 20 — B와 다름
지금:
  ko 반복 노출 재발 방지 4문장 순서 · why 이미 한 번 반응했다는 이유로 계속 조심하자고 하고, 그래서 모든 물품을 라텍스 프리로 하고, 그렇게 해 둬도 재발을 계속 지켜보고, 케이스가 끝나면 반응을 기록해요.
  - She reacted once already, so let's stay careful. | 이미 한 번 반응했으니 계속 조심합시다 | 이유
  - Because of that, every item from here on must be latex-free. | 그래서 지금부터 모든 물품은 라텍스 프리여야 해요 | 방지
  - Even with that in place, keep watching her for any recurrence. | 그렇게 해 둬도 재발이 있는지 계속 지켜봐 주세요 | 감시
  - After the case, let's document her reaction in the record. | 케이스가 끝나면 환자의 반응을 기록에 남깁시다 | 기록
검토 B가 본 옛 order:
  ko 반복 노출 재발 방지 4문장 순서 · why 이미 한 번 반응했다는 이유로 계속 조심하자고 하고, 그래서 모든 물품을 라텍스 프리로 하고, 그렇게 해 둬도 재발을 계속 지켜보고, 케이스가 끝나면 반응을 기록해요.
  - She reacted once already, so let's stay careful. | 이미 한 번 반응했으니 계속 조심합시다 | 이유
  - Because of that, every item from here on must be latex-free. | 그래서 지금부터 모든 물품은 라텍스 프리여야 해요 | 방지
  - Even with that in place, keep watching her for any recurrence. | 그렇게 해 둬도 재발이 있는지 계속 지켜봐 주세요 | 감시
  - After the case, let's document her reaction in the record. | 케이스가 끝나면 그녀의 반응을 기록에 남깁시다 | 기록

