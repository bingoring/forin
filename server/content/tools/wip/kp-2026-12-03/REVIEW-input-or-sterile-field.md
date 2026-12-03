# or-sterile-field — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 52개, 뉘앙스 30문항, order 9장. seed 바뀐 상황: [0, 2, 4, 10, 11, 12, 17].


## 0. 멸균 필드 설정 — seed 바뀜, 전부 실음
- persona: Rachel Kim (순회간호사) · mood neutral · 꼼꼼하고 침착함 · 절차를 또박또박 확인한다 · role colleague
- tagline: The case cart's complete — are you ready to open the sterile drapes?
- brief: 멸균 포를 순서대로 펼쳐 무균 필드를 설정하세요.
- goals: ['멸균 포를 무균 원칙에 맞게 펼친다', '필드 설정을 동료와 확인한다']
- keyPhrases: ["I'm opening the sterile drapes now.", 'The field is set up and ready for the count.', 'Please keep clear of the sterile side of the table.']
- 바뀐 seed 필드: persona.sub, tagline (제안 — 오너 답 대기)
  - 옛 persona: 소독간호사 · neutral · 꼼꼼하고 침착함 · 절차를 또박또박 확인한다
  - 옛 tagline: I'm about to open the sterile drapes — can you confirm the case cart is complete first?

### 0.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm opening the sterile drapes now.
  ko: 지금 멸균 포를 펼치고 있어요.
  chunks: I'm opening / the sterile drapes / now / .
  goal: 1 · tag: 진행 알림 · icon: speech
  why: 진행형 I'm opening으로 지금 하는 일을 소리 내어 알리면 곁의 팀이 거리를 지켜 줄 수 있어요.
  distractorsKo: ['지금 멸균 가운을 펴고 있어요.', '지금 멸균 타월을 펼치고 있어요.']
  blank: drapes ← ['drapes', 'gowns', 'towels', 'gloves']
  decoy: on the back table
    decoy@0: on the back table the sterile drapes now.
    decoy@1: I'm opening on the back table now.
    decoy@2: I'm opening the sterile drapes on the back table.

### 0.1 — B와 다른 필드: 없음
지금:
  en: Can you confirm the case cart is complete first?
  ko: 먼저 케이스 카트가 다 갖춰졌는지 확인해 줄래요?
  chunks: Can you confirm / the case cart / is complete / first / ?
  goal: 2 · tag: 확인 요청 · icon: check
  why: Can you...?로 부탁을 질문 꼴로 건네고, first로 포를 펼치기 전에 확인이 먼저임을 밝혀요.
  distractorsKo: ['카트가 다 갖춰졌는지 확인할 목록을 주실래요?', '케이스 카트는 공급실에서 미리 채워 올려 줘요.']
  blank: complete ← ['empty', 'complete', 'broken', 'stuck']
  decoy: the room temperature
    decoy@0: the room temperature the case cart is complete first?
    decoy@1: Can you confirm the room temperature is complete first?
    decoy@2: Can you confirm the case cart the room temperature first?
    decoy@3: Can you confirm the case cart is complete the room temperature?

### 0.2 — B와 다른 필드: 없음
지금:
  en: Let's keep everyone clear while I open these.
  ko: 제가 이걸 펼치는 동안 다들 비켜 주세요.
  chunks: Let's keep / everyone clear / while I open these / .
  goal: 1 · tag: 거리 요청 · icon: shield
  why: Let's...는 '우리'로 묶어 지시보다 협조 요청으로 들리고, clear가 비켜 달라는 뜻이에요.
  distractorsKo: ['제가 이걸 접는 동안 다들 비켜 주세요.', '멸균 포는 펼칠 때 몸에서 떨어뜨려 들어요.']
  blank: clear ← ['quiet', 'busy', 'clear', 'seated']
  decoy: while I sit down
    decoy@0: while I sit down everyone clear while I open these.
    decoy@1: Let's keep while I sit down while I open these.
    decoy@2: Let's keep everyone clear while I sit down.

### 0.3 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The field is set up and ready for the count.
  ko: 필드가 다 설정됐고 카운트할 준비가 됐어요.
  chunks: The field / is set up / and ready / for the count / .
  goal: 2 · tag: 상태 보고 · icon: check
  why: set up과 ready를 나란히 놓아 설치가 끝난 뒤 카운트 단계로 넘어간다는 순서를 알려 줘요.
  distractorsKo: ['필드는 설정됐고 카운트할 사람을 기다려요.', '필드가 거의 설정됐고 카운트할 준비가 됐어요.']
  blank: ready ← ['wet', 'closed', 'used', 'ready']
  decoy: for the music
    decoy@0: for the music is set up and ready for the count.
    decoy@1: The field for the music and ready for the count.
    decoy@2: The field is set up for the music for the count.
    decoy@3: The field is set up and ready for the music.

### 0.4 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Please keep clear of the sterile side of the table.
  ko: 테이블의 멸균된 쪽에서 떨어져 있어 주세요.
  chunks: Please / keep clear / of the sterile side / of the table / .
  goal: 2 · tag: 접근 금지 · icon: lock
  why: keep clear of는 가까이 가지 말라는 완곡한 금지이고, sterile side로 피해야 할 범위를 정확히 짚어 줘요.
  distractorsKo: ['테이블과 침대의 멸균된 쪽에서 떨어져 있어 주세요.', '세팅된 멸균 테이블은 비워 두지 않아요.']
  blank: table ← ['table', 'sink', 'cabinet', 'hallway']
  decoy: of the door
    decoy@0: of the door keep clear of the sterile side of the table.
    decoy@1: Please of the door of the sterile side of the table.
    decoy@2: Please keep clear of the door of the table.
    decoy@3: Please keep clear of the sterile side of the door.
검토 B가 본 옛 값:
  en: Please keep clear of the sterile side of the table.
  ko: 멸균된 테이블 쪽에서 떨어져 있어 주세요.
  chunks: Please / keep clear / of the sterile side / of the table / .
  goal: 2 · tag: 접근 금지 · icon: lock
  why: keep clear of는 가까이 가지 말라는 완곡한 금지이고, sterile side로 피해야 할 범위를 정확히 짚어 줘요.
  distractorsKo: ['멸균된 테이블과 환자 침대에서 떨어져 있어 주세요.', '세팅된 멸균 테이블은 비워 두지 않아요.']
  blank: table ← ['table', 'sink', 'cabinet', 'hallway']
  decoy: of the door

### 뉘앙스 0·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-field
    - w-ready
    - w-count
    cue: '스크럽 → 순회간호사: 멸균포를 다 펼치고 테이블도 정리했어요. 이제 카운트를 시작해도 된다고 알립니다.'
    scale:
    - The drapes are open.
    - The table is set up.
    - The field is ready for the count.
    answerAt: 2
    why: 멸균포를 펼친 것, 테이블을 정리한 것은 준비 과정이에요. 카운트를 시작해도 된다는 신호는 '필드가 준비됐다'고 분명하게 말해야 순회간호사가 시작할 수 있어요.
    example: The field is set up and ready for the count.
    exKo: 필드가 다 설정됐고 카운트할 준비가 됐어요.

### 뉘앙스 0·1 context — B와 다름
지금:
    kind: context
    words:
    - w-sterile
    word: sterile
    ko: 멸균된
    scenes:
    - who: 스크럽 → 순회간호사
      icon: me
      en: I'm opening the sterile drapes now.
      ok: true
    - who: 스크럽 → 처음 온 학생
      icon: me
      en: Sterile drapes are open, so maintain clearance from the field.
      ok: false
      fix: These drapes are sterile, which means germ-free, so please stay back from the table.
    - who: 수술 기록
      icon: board
      en: Sterile drapes opened, field set up for the count.
      ok: true
    why: 뜻은 셋 다 '멸균된'이에요. 같은 팀 동료에게는 짧게 알리면 되지만, 처음 온 학생에게 'maintain clearance'나 'field' 같은 말만 하면 어디까지 물러서야 하는지 몰라요. 학생에게는 멸균이 무슨 뜻이고 어떻게 하면 되는지 쉬운 말로 알려 줘요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-sterile
    word: sterile
    ko: 멸균된
    scenes:
    - who: 스크럽 → 순회간호사
      icon: me
      en: I'm opening the sterile drapes now.
      ok: true
    - who: 스크럽 → 순회간호사
      icon: me
      en: Sterile means free of every living microorganism, so please do not approach the sterile drapes.
      ok: false
      fix: Please keep clear of the sterile side of the table.
    - who: 수술 기록
      icon: board
      en: Sterile drapes opened, field set up for the count.
      ok: true
    why: 뜻은 셋 다 '멸균된'이에요. 같은 팀 동료는 이미 아는 말이라, 필드를 설정하는 중에 정의부터 읽어 주면 길기만 하고 해야 할 행동이 늦게 나와요. 동료에게는 짧게 상황과 부탁만 말해요.

### 뉘앙스 0·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-keep
    - w-clear
    - w-side
    - w-sterile
    who: 스크럽 → 순회간호사 · 멸균 쪽에서 떨어져 달라고
    icon: me
    before:
    - ''
    - Get away from the sterile side of the table.
    - ''
    options:
    - Please keep clear of the sterile side of the table.
    - Get away from the sterile side of the table.
    - You can't be anywhere near the sterile side of the table.
    answer: Please keep clear of the sterile side of the table.
    notes:
      Please keep clear of the sterile side of the table.: 무엇을 하지 말아야 하는지 분명하고 정중해서 동료가 바로 따를 수 있다.
      Get away from the sterile side of the table.: 뜻은 같지만 명령조라 같은 팀 동료에게 거칠게 들린다.
      You can't be anywhere near the sterile side of the table.: 금지만 말하고 어디서 어떻게 하면 되는지 알려 주지 않아 부탁이 흐려진다.
    why: 같은 수술팀이니 분명하게 말하되 정중한 부탁 형태로 하면 서로 불편하지 않고 행동도 빨라요.
    ko: 테이블의 멸균된 쪽에서 떨어져 있어 주세요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-keep
    - w-clear
    - w-side
    - w-sterile
    who: 스크럽 → 순회간호사 · 멸균 쪽에서 떨어져 달라고
    icon: me
    before:
    - ''
    - Get away from the sterile side of the table.
    - ''
    options:
    - Please keep clear of the sterile side of the table.
    - Get away from the sterile side of the table.
    - You can't be anywhere near the sterile side of the table.
    answer: Please keep clear of the sterile side of the table.
    notes:
      Please keep clear of the sterile side of the table.: 무엇을 하지 말아야 하는지 분명하고 정중해서 동료가 바로 따를 수 있다.
      Get away from the sterile side of the table.: 뜻은 같지만 명령조라 같은 팀 동료에게 거칠게 들린다.
      You can't be anywhere near the sterile side of the table.: 금지만 말하고 어디서 어떻게 하면 되는지 알려 주지 않아 부탁이 흐려진다.
    why: 같은 수술팀이니 분명하게 말하되 정중한 부탁 형태로 하면 서로 불편하지 않고 행동도 빨라요.
    ko: 멸균된 테이블 쪽에서 떨어져 있어 주세요

### order 0 — B와 다름
지금:
  ko 필드 준비 4문장 순서 · why 카트가 다 갖춰졌는지 먼저 확인하고, 포를 펼치는 일을 알린 뒤, 그동안 거리를 부탁하고, 마지막으로 준비 완료를 알려요.
  - Can you confirm the case cart is complete first? | 먼저 카트가 다 갖춰졌는지 확인해 줄래요? | 확인
  - Okay, I'm opening the sterile drapes now. | 좋아요, 지금 멸균 포를 펼치고 있어요 | 알림
  - Please keep clear of the sterile side while I do it. | 제가 그 일을 하는 동안 테이블의 멸균된 쪽에서 떨어져 주세요 | 거리
  - The field is set up and ready for the count. | 필드가 설정됐고 카운트할 준비가 됐어요 | 완료
검토 B가 본 옛 order:
  ko 필드 준비 4문장 순서 · why 카트가 다 갖춰졌는지 먼저 확인하고, 포를 펼치는 일을 알린 뒤, 그동안 거리를 부탁하고, 마지막으로 준비 완료를 알려요.
  - Can you confirm the case cart is complete first? | 먼저 카트가 다 갖춰졌는지 확인해 줄래요? | 확인
  - Okay, I'm opening the sterile drapes now. | 좋아요, 지금 멸균 포를 펼치고 있어요 | 알림
  - Please keep clear of the sterile side while I do it. | 제가 그 일을 하는 동안 멸균 쪽에서 떨어져 주세요 | 거리
  - The field is set up and ready for the count. | 필드가 설정됐고 카운트할 준비가 됐어요 | 완료

## 1. 멸균 경계 인식
- persona: Marcus Lee (소독간호사) · mood neutral · 원칙적이고 꼼꼼함 · 차분히 지침을 준다 · role colleague
- tagline: Everything below table level is non-sterile — let's keep our hands above the field.
- brief: 멸균과 비멸균 경계를 구분하여 필드를 유지하세요.
- goals: ['멸균·비멸균 경계를 명확히 구분한다', '동료에게 경계를 안내한다']
- keyPhrases: ['Anything below the tabletop is considered non-sterile.', 'Keep your hands above waist level and in view.', 'That edge of the drape is no longer sterile.']

### 1.4 — B와 다른 필드: chunks
지금:
  en: The edge of the table marks the sterile boundary.
  ko: 테이블 가장자리가 멸균 경계를 표시해요.
  chunks: The edge / of the table / marks / the sterile boundary / .
  goal: 1 · tag: 경계 규칙 · icon: lock
  why: marks 한 동사로 '가장자리 = 경계'라는 기준을 짧게 말해 줘요.
  distractorsKo: ['멸균 테이블은 환자 가까이에 세워 뒀어요.', '그 테이블은 멸균 포로 완전히 덮였어요.']
  blank: marks ← ['hides', 'marks', 'moves', 'blocks']
  decoy: of the door
    decoy@0: of the door of the table marks the sterile boundary.
    decoy@1: The edge of the door marks the sterile boundary.
    decoy@2: The edge of the table of the door the sterile boundary.
    decoy@3: The edge of the table marks of the door.
검토 B가 본 옛 값:
  en: The edge of the table marks the sterile boundary.
  ko: 테이블 가장자리가 멸균 경계를 표시해요.
  chunks: The edge / of the table / marks the sterile / boundary / .
  goal: 1 · tag: 경계 규칙 · icon: lock
  why: marks 한 동사로 '가장자리 = 경계'라는 기준을 짧게 말해 줘요.
  distractorsKo: ['멸균 테이블은 환자 가까이에 세워 뒀어요.', '그 테이블은 멸균 포로 완전히 덮였어요.']
  blank: marks ← ['hides', 'marks', 'moves', 'blocks']
  decoy: of the door

## 2. 무균 물품 개봉 — seed 바뀜, 전부 실음
- persona: Diane Foster (소독간호사) · mood neutral · 손이 빠르고 정확함 · 짧게 확인하며 받는다 · role colleague
- tagline: I need a suture pack on the field — can you open one for me?
- brief: 무균 방식으로 물품을 개봉해 필드에 올리세요.
- goals: ['무균 방식으로 물품을 개봉한다', '필드 오염 없이 물품을 전달한다']
- keyPhrases: ["I'll peel the pack open away from the field.", 'Drop it onto the sterile field without touching the edge.', 'Let me flip it in so my gloves stay clear.']
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline (제안 — 오너 답 대기)
  - 옛 persona: 순회간호사 · neutral · 손이 빠르고 정확함 · 짧게 확인하며 전달한다
  - 옛 tagline: I'll open these onto the field with an aseptic technique — peel the pack away from me, right?

### 2.0 (keyPhrase) — B와 다른 필드: ko, chunks, distractorsKo
지금:
  en: I'll peel the pack open away from the field.
  ko: 필드에서 멀리 떨어져서 멸균 팩을 벗겨 열게요.
  chunks: I'll peel / the pack open / away / from the field / .
  goal: 1 · tag: 개봉 방식 · icon: gear
  why: away from으로 방향을 밝혀 말하면 상대가 필드 쪽으로 몸을 숙이지 않는다는 걸 알 수 있어요.
  distractorsKo: ['필드에서 떨어져서 벗겨 열 팩을 고를게요.', '벗겨 여는 쪽은 팩에 화살표로 표시돼요.']
  blank: peel ← ['twist', 'fold', 'peel', 'drag']
  decoy: the lid
    decoy@0: the lid the pack open away from the field.
    decoy@1: I'll peel the lid away from the field.
    decoy@2: I'll peel the pack open the lid from the field.
    decoy@3: I'll peel the pack open away the lid.
검토 B가 본 옛 값:
  en: I'll peel the pack open away from the field.
  ko: 필드에서 멀리 떨어져서 포장을 벗겨 열게요.
  chunks: I'll peel / the pack open / away from / the field / .
  goal: 1 · tag: 개봉 방식 · icon: gear
  why: away from으로 방향을 밝혀 말하면 상대가 필드 쪽으로 몸을 숙이지 않는다는 걸 알 수 있어요.
  distractorsKo: ['필드에서 떨어져서 벗겨 열 포장을 고를게요.', '벗겨 여는 쪽은 포장에 화살표로 표시돼요.']
  blank: peel ← ['twist', 'fold', 'peel', 'drag']
  decoy: the lid

### 2.1 (keyPhrase) — B와 다른 필드: why
지금:
  en: Drop it onto the sterile field without touching the edge.
  ko: 가장자리를 건드리지 않고 멸균 필드 위로 떨어뜨려 주세요.
  chunks: Drop it / onto the sterile field / without touching / the edge / .
  goal: 2 · tag: 투입 지시 · icon: play
  why: without touching으로 하지 말아야 할 접촉을 명확히 짚고, drop은 손이 필드 위로 들어가지 않게 하는 동작이에요. 무겁거나 날카로운 것은 떨어뜨리지 말고 소독간호사에게 직접 건네요.
  distractorsKo: ['내용물 방향을 맞춘 뒤 멸균 필드 위로 떨어뜨려 주세요.', '내용물을 쥔 손은 허리보다 위, 눈에 보이는 곳에 둬요.']
  blank: field ← ['cart', 'bin', 'counter', 'field']
  decoy: into the waste bin
    decoy@0: into the waste bin onto the sterile field without touching the edge.
    decoy@1: Drop it into the waste bin without touching the edge.
    decoy@2: Drop it onto the sterile field into the waste bin the edge.
    decoy@3: Drop it onto the sterile field without touching into the waste bin.
검토 B가 본 옛 값:
  en: Drop it onto the sterile field without touching the edge.
  ko: 가장자리를 건드리지 않고 멸균 필드 위로 떨어뜨려 주세요.
  chunks: Drop it / onto the sterile field / without touching / the edge / .
  goal: 2 · tag: 투입 지시 · icon: play
  why: without touching으로 하지 말아야 할 접촉을 명확히 짚고, drop은 손이 필드 위로 들어가지 않게 하는 동작이에요.
  distractorsKo: ['내용물 방향을 맞춘 뒤 멸균 필드 위로 떨어뜨려 주세요.', '내용물을 쥔 손은 허리보다 위, 눈에 보이는 곳에 둬요.']
  blank: field ← ['cart', 'bin', 'counter', 'field']
  decoy: into the waste bin

### 2.2 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Let me flip it in so my gloves stay clear.
  ko: 제 장갑이 필드에 닿지 않게 뒤집어서 넣을게요.
  chunks: Let me / flip it in / so my gloves / stay clear / .
  goal: 2 · tag: 방법 설명 · icon: gear
  why: so 절로 동작의 이유를 붙여 상대가 왜 이 방식인지 바로 알게 해 줘요.
  distractorsKo: ['제 소매가 필드에 닿지 않게 뒤집어서 넣을게요.', '제 장갑이 젖지 않게 뒤집어서 넣을게요.']
  blank: flip ← ['flip', 'drag', 'spin', 'press']
  decoy: so my sleeves
    decoy@0: so my sleeves flip it in so my gloves stay clear.
    decoy@1: Let me so my sleeves so my gloves stay clear.
    decoy@2: Let me flip it in so my sleeves stay clear.
    decoy@3: Let me flip it in so my gloves so my sleeves.
검토 B가 본 옛 값:
  en: Let me flip it in so my gloves stay clear.
  ko: 제 장갑이 깨끗하게 유지되도록 뒤집어서 넣을게요.
  chunks: Let me / flip it in / so my gloves / stay clear / .
  goal: 2 · tag: 방법 설명 · icon: gear
  why: so 절로 동작의 이유를 붙여 상대가 왜 이 방식인지 바로 알게 해 줘요.
  distractorsKo: ['제 소매가 깨끗하게 유지되도록 뒤집어서 넣을게요.', '제 장갑이 젖지 않도록 뒤집어서 넣을게요.']
  blank: flip ← ['flip', 'drag', 'spin', 'press']
  decoy: so my sleeves

### 2.3 — B와 다른 필드: ko, chunks
지금:
  en: I'll check the seal before I peel it open.
  ko: 벗겨 열기 전에 밀봉 상태를 점검할게요.
  chunks: I'll check / the seal / before / I peel it open / .
  goal: 1 · tag: 사전 확인 · icon: check
  why: before I peel로 확인이 개봉보다 앞선다는 순서를 밝혀 줘요.
  distractorsKo: ['밀봉 상태가 보이게 겉면을 뒤집어 볼게요.', '밀봉은 가장자리를 따라 이어졌어요.']
  blank: seal ← ['price', 'seal', 'brand', 'receipt']
  decoy: the hallway
    decoy@0: the hallway the seal before I peel it open.
    decoy@1: I'll check the hallway before I peel it open.
    decoy@2: I'll check the seal the hallway I peel it open.
    decoy@3: I'll check the seal before the hallway.
검토 B가 본 옛 값:
  en: I'll check the seal before I peel it open.
  ko: 벗겨 열기 전에 밀봉 상태를 확인할게요.
  chunks: I'll check / the seal / before I peel / it open / .
  goal: 1 · tag: 사전 확인 · icon: check
  why: before I peel로 확인이 개봉보다 앞선다는 순서를 밝혀 줘요.
  distractorsKo: ['밀봉 상태가 보이게 겉면을 뒤집어 볼게요.', '밀봉은 가장자리를 따라 이어졌어요.']
  blank: seal ← ['price', 'seal', 'brand', 'receipt']
  decoy: the hallway

### 2.4 — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo
지금:
  en: I'll hold the wrapper steady while I drop the contents.
  ko: 제가 내용물을 떨어뜨리는 동안 포장지를 안정되게 잡고 있을게요.
  chunks: I'll hold the wrapper / steady / while I drop / the contents / .
  goal: 2 · tag: 투입 방식 · icon: play
  why: I'll hold로 포장지를 잡는 일도 여는 사람이 맡는다고 알려, 멸균 장갑을 낀 상대가 비멸균인 포장지 바깥 면에 손대지 않게 해요. while 절은 두 동작이 한꺼번에 일어난다는 뜻이에요.
  distractorsKo: ['제가 내용물을 떨어뜨리는 동안 상자를 안정되게 잡고 있을게요.', '제가 내용물을 세는 동안 포장지를 안정되게 잡고 있을게요.']
  blank: wrapper ← ['lid', 'gown', 'wrapper', 'stand']
  decoy: while I count
    decoy@0: while I count steady while I drop the contents.
    decoy@1: I'll hold the wrapper while I count while I drop the contents.
    decoy@2: I'll hold the wrapper steady while I count the contents.
    decoy@3: I'll hold the wrapper steady while I drop while I count.
검토 B가 본 옛 값:
  en: Hold the wrapper steady while I drop the contents.
  ko: 제가 내용물을 떨어뜨리는 동안 포장지를 안정되게 잡아 주세요.
  chunks: Hold the wrapper / steady / while I drop / the contents / .
  goal: 2 · tag: 협조 요청 · icon: handshake2
  why: while 절로 두 사람의 동작이 동시에 일어난다는 걸 알려, 포장지를 언제까지 잡을지 분명해져요.
  distractorsKo: ['제가 내용물을 떨어뜨리는 동안 상자를 안정되게 잡아 주세요.', '제가 내용물을 다 떨어뜨린 뒤에 포장지를 치워 주세요.']
  blank: wrapper ← ['lid', 'gown', 'wrapper', 'stand']
  decoy: while I count

### 뉘앙스 2·0 pair — B와 같음
지금:
    kind: pair
    words:
    - w-peel
    - w-drop
    - w-onto
    pairs:
    - - peel
      - the pack open
    - - drop
      - the contents onto the field
    decoys:
    - the gloves on
    why: peel은 겹쳐 붙은 포장을 '벗겨서 여는' 동작이라 the pack open과, drop은 내용물을 필드 위로 '떨어뜨리는' 동작이라 onto the field와 짝이에요.

### 뉘앙스 2·1 context — B와 다름
지금:
    kind: context
    words:
    - w-peel
    word: peel
    ko: 벗겨 열다
    scenes:
    - who: 순회간호사 → 처음 온 학생
      icon: me
      en: Peeling and dropping now — stay off the edge.
      ok: false
      fix: I'm going to open this pack away from the field so nothing touches the sterile area. Please stay back.
    - who: 순회간호사 → 스크럽
      icon: me
      en: I'll peel the pack open away from the field.
      ok: true
    - who: 수술 기록
      icon: board
      en: Pack peeled open and contents dropped onto the field.
      ok: true
    why: 뜻은 셋 다 '포장을 벗겨 열다'예요. 동료끼리는 동작만 짧게 말해도 통하지만, 처음 들어온 학생에게는 왜 떨어져 있어야 하는지까지 풀어 줘야 해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-peel
    word: peel
    ko: 벗겨 열다
    scenes:
    - who: 순회간호사 → 처음 온 학생
      icon: me
      en: Peel it, drop it, don't touch the edge, then you stand back.
      ok: false
      fix: I'm going to open this pack away from the field so nothing touches the sterile area. Please stay back.
    - who: 순회간호사 → 스크럽
      icon: me
      en: I'll peel the pack open away from the field.
      ok: true
    - who: 수술 기록
      icon: board
      en: Pack peeled open and contents dropped onto the field.
      ok: true
    why: 뜻은 셋 다 '포장을 벗겨 열다'예요. 동료끼리는 동작만 짧게 말해도 통하지만, 처음 들어온 학생에게는 왜 떨어져 있어야 하는지까지 풀어 줘야 해요.

### 뉘앙스 2·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-check
    - w-seal
    - w-peel
    - w-open
    who: 순회간호사 → 스크럽 · 열기 전에
    icon: me
    before:
    - 'I''ll '
    - glance at
    - ' the seal before I peel it open.'
    options:
    - glance at
    - skip
    - check
    answer: check
    notes:
      check: 봉인이 닫혀 있는지 직접 확인하겠다는 말로, 열기 전의 점검 단계를 분명히 한다.
      glance at: 슬쩍 훑는다는 뜻이라 점검했다고 보기 어렵다.
      skip: 확인하지 않고 넘어가겠다는 말이라 무균 물품에서는 맞지 않는다.
    why: 무균 물품은 열기 전에 봉인을 직접 확인해요. 훑어본다는 말로는 확인했다는 뜻이 전해지지 않아요.
    ko: 벗겨 열기 전에 밀봉 상태를 확인할게요

### order 2 — B와 다름
지금:
  ko 무균 개봉 4문장 순서 · why 밀봉을 먼저 확인하고, 필드에서 떨어져 벗겨 연 다음, 포장지를 직접 잡은 채 내용물을 떨어뜨리고, 내용물이 필드에 놓였다고 알려요.
  - I'll check the seal before I peel it open. | 벗겨 열기 전에 밀봉을 확인할게요 | 확인
  - Then I'll peel the pack open away from the field. | 그다음 필드에서 멀리 떨어져 벗겨 열게요 | 개봉
  - Once it's open, I'll hold the wrapper steady and drop the contents. | 열리면 포장지를 잡은 채 내용물을 떨어뜨릴게요 | 투입
  - Now the contents are on the sterile field. | 이제 내용물이 멸균 필드 위에 있어요 | 완료
검토 B가 본 옛 order:
  ko 무균 개봉 4문장 순서 · why 밀봉을 먼저 확인하고, 필드에서 떨어져 벗겨 열고, 포장지를 잡아 달라고 한 뒤, 내용물이 필드에 놓였다고 알려요.
  - I'll check the seal before I peel it open. | 벗겨 열기 전에 밀봉을 확인할게요 | 확인
  - Then I'll peel the pack open away from the field. | 그다음 필드에서 멀리 떨어져 벗겨 열게요 | 개봉
  - Hold the wrapper steady while I drop the contents. | 내용물을 떨어뜨리는 동안 포장지를 잡아 주세요 | 요청
  - Now the contents are on the sterile field. | 이제 내용물이 멸균 필드 위에 있어요 | 완료

## 3. 멸균 포장 무결성 확인
- persona: Priya Nair (순회간호사) · mood neutral · 신중하고 세심함 · 확인 질문을 자주 한다 · role colleague
- tagline: Before I open this, let's check the package — I want to make sure the seal isn't compromised.
- brief: 포장 손상 여부를 확인한 뒤 물품을 사용하세요.
- goals: ['포장 무결성을 개봉 전 확인한다', '손상 시 사용을 보류한다']
- keyPhrases: ['Let me check the seal and expiration before we open it.', 'The package looks intact and dry.', "If the seal is broken, we can't use it."]

### 3.4 — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's grab a replacement if anything looks damaged.
  ko: 손상돼 보이는 게 있으면 교체품을 챙겨 옵시다.
  chunks: Let's grab a replacement / if anything / looks damaged / .
  goal: 2 · tag: 교체 요청 · icon: redo
  why: Let's로 권하는 말투지만 grab은 지금 바로 가져오라는 뜻이라, 손상이 보이면 쓰지 않고 바꾸는 흐름을 알려 줘요.
  distractorsKo: ['손상돼 보이는 게 있으면 처리실에 보냅시다.', '손상돼 보이는 게 있으면 교체품 개수를 셉시다.']
  blank: damaged ← ['shiny', 'bright', 'new', 'damaged']
  decoy: Let's dim the lights
    decoy@0: Let's dim the lights if anything looks damaged.
    decoy@1: Let's grab a replacement Let's dim the lights looks damaged.
    decoy@2: Let's grab a replacement if anything Let's dim the lights.
검토 B가 본 옛 값:
  en: Let's grab a replacement if anything looks damaged.
  ko: 손상돼 보이는 게 있으면 교체품을 집어 오세요.
  chunks: Let's grab a replacement / if anything / looks damaged / .
  goal: 2 · tag: 교체 요청 · icon: redo
  why: Let's로 권하는 말투지만 grab은 지금 바로 가져오라는 뜻이라, 손상이 보이면 쓰지 않고 바꾸는 흐름을 알려 줘요.
  distractorsKo: ['손상돼 보이는 게 있으면 처리실에 보내세요.', '손상돼 보이는 게 있으면 집어 오기 전에 알려 주세요.']
  blank: damaged ← ['shiny', 'bright', 'new', 'damaged']
  decoy: Let's dim the lights

## 4. 멸균 테이블 정돈 — seed 바뀜, 전부 실음
- persona: Thomas Reyes (순회간호사) · mood neutral · 꼼꼼히 확인한다 · 배치를 묻고 확인한다 · role colleague
- tagline: The surgeon's on the way — how's the back table looking?
- brief: 필드 위 물품을 사용 순서대로 정리하세요.
- goals: ['필드 위 물품을 사용 순서로 정리한다', '배치를 팀과 공유한다']
- keyPhrases: ["I'll arrange the instruments in order of use.", 'The Mayo stand is set and within reach.', 'Everything on the field is accounted for.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline (제안 — 오너 답 대기)
  - 옛 persona: 소독간호사 · neutral · 정리 정돈에 능함 · 차분하게 배치를 설명한다
  - 옛 tagline: Let me organize the back table so everything's within reach before we start.

### 4.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll arrange the instruments in order of use.
  ko: 사용 순서대로 기구를 배열할게요.
  chunks: I'll arrange / the instruments / in order of use / .
  goal: 1 · tag: 정리 예고 · icon: board
  why: I'll...로 하려는 일을 먼저 알리고, in order of use가 정리의 기준을 밝혀 줘요.
  distractorsKo: ['크기 순서대로 기구를 배열할게요.', '사용 순서대로 가위를 배열할게요.']
  blank: arrange ← ['arrange', 'wash', 'carry', 'polish']
  decoy: in a straight line
    decoy@0: in a straight line the instruments in order of use.
    decoy@1: I'll arrange in a straight line in order of use.
    decoy@2: I'll arrange the instruments in a straight line.

### 4.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The Mayo stand is set and within reach.
  ko: 메이요 스탠드가 정리됐고 손 닿는 거리에 있어요.
  chunks: The Mayo stand / is set / and within reach / .
  goal: 1 · tag: 상태 보고 · icon: check
  why: is set과 within reach 두 상태를 이어 말해 정리와 위치가 모두 끝났음을 알려 줘요.
  distractorsKo: ['메이요 스탠드가 정리됐고 곧 손 닿는 곳으로 옮길게요.', '메이요 스탠드가 정리됐고 덮개를 씌워 뒀어요.']
  blank: Mayo ← ['IV', 'Mayo', 'lamp', 'X-ray']
  decoy: and fully draped
    decoy@0: and fully draped is set and within reach.
    decoy@1: The Mayo stand and fully draped and within reach.
    decoy@2: The Mayo stand is set and fully draped.

### 4.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Everything on the field is accounted for.
  ko: 필드 위 물품이 전부 파악됐어요.
  chunks: Everything / on the field / is accounted for / .
  goal: 2 · tag: 완료 보고 · icon: check
  why: accounted for는 하나하나 셈해 빠진 게 없다는 뜻이라, 단순히 '있다'보다 강한 확인 보고예요.
  distractorsKo: ['필드 위 물품이 거의 다 파악됐어요.', '필드 위 물품 수가 안 맞아요.']
  blank: field ← ['wall', 'ceiling', 'field', 'shelf']
  decoy: on the cart
    decoy@0: on the cart on the field is accounted for.
    decoy@1: Everything on the cart is accounted for.
    decoy@2: Everything on the field on the cart.

### 4.3 — B와 다른 필드: 없음
지금:
  en: I'll share the layout with the team before we start.
  ko: 시작 전에 배치를 팀과 공유할게요.
  chunks: I'll share / the layout / with the team / before we start / .
  goal: 2 · tag: 공유 예고 · icon: speech
  why: before we start로 공유 시점을 못 박아, 시작한 뒤 헷갈리지 않게 해 줘요.
  distractorsKo: ['공유한 배치는 끝까지 그대로 둘게요.', '시작 전에 기구 수를 팀에 알릴게요.']
  blank: layout ← ['lockers', 'gloves', 'badges', 'layout']
  decoy: I'll erase
    decoy@0: I'll erase the layout with the team before we start.
    decoy@1: I'll share I'll erase with the team before we start.
    decoy@2: I'll share the layout I'll erase before we start.
    decoy@3: I'll share the layout with the team I'll erase.

### 4.4 — B와 다른 필드: 없음
지금:
  en: Everything you need should be within easy reach.
  ko: 필요한 건 전부 쉽게 닿는 곳에 있어야 해요.
  chunks: Everything you need / should be / within easy reach / .
  goal: 1 · tag: 배치 기준 · icon: board
  why: should be로 지시가 아니라 정리의 목표를 말해, 무엇이 기준인지 알려 줘요.
  distractorsKo: ['자주 쓰는 건 전부 쉽게 닿는 곳에 있어야 해요.', '필요한 건 전부 잘 보이는 곳에 있어야 해요.']
  blank: reach ← ['reach', 'sight', 'call', 'steps']
  decoy: in the next room
    decoy@0: in the next room should be within easy reach.
    decoy@1: Everything you need in the next room within easy reach.
    decoy@2: Everything you need should be in the next room.

### 뉘앙스 4·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-arrange
    - w-instrument
    - w-order
    cue: '스크럽 → 순회간호사: 방금 기구를 쓸 순서대로 줄 세웠어요. 아직 수는 세지 않았어요.'
    scale:
    - I've started on the instruments.
    - The instruments are arranged.
    - Everything is accounted for.
    answerAt: 1
    why: 방금 끝낸 일만 정확히 말해요. 막 시작했다고만 하면 정리가 끝났는지 모르고, 아직 세지 않았는데 '모두 파악됐다'고 하면 동료가 확인까지 끝난 줄 알아요.
    example: I'll arrange the instruments in order of use.
    exKo: 사용 순서대로 기구를 배열할게요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-arrange
    - w-instrument
    - w-order
    cue: '스크럽 → 순회간호사: 방금 기구를 쓸 순서대로 줄 세웠어요. 아직 수는 세지 않았어요.'
    scale:
    - The instruments are arranged.
    - The Mayo stand is set.
    - Everything is accounted for.
    answerAt: 0
    why: 지금 한 일만 정확히 말해요. 아직 세지 않았는데 '모두 파악됐다'고 하면 동료가 확인이 끝난 줄 알아요.
    example: I'll arrange the instruments in order of use.
    exKo: 사용 순서대로 기구를 배열할게요.

### 뉘앙스 4·1 context — B와 같음
지금:
    kind: context
    words:
    - w-reach
    word: reach
    ko: 손이 닿는 거리
    scenes:
    - who: 스크럽 → 순회간호사
      icon: me
      en: The Mayo stand is set and within reach.
      ok: true
    - who: 수술 기록
      icon: board
      en: Mayo and back table set, instruments within reach.
      ok: true
    - who: 스크럽 → 순회간호사
      icon: me
      en: Everything you could possibly need has been arranged within the distance my arm can reach without moving my feet, as is standard.
      ok: false
      fix: Everything you need should be within easy reach.
    why: 뜻은 셋 다 '손이 닿는 거리'예요. 시작 전에 동료에게는 짧게 상태만 알리면 되고, 표준이라는 설명까지 붙이면 길어져요.

### 뉘앙스 4·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-field
    - w-account
    who: 스크럽 → 순회간호사 · 시작 전 확인
    icon: me
    before:
    - 'Everything on the field is '
    - there
    - .
    options:
    - there
    - accounted for
    - probably here
    answer: accounted for
    notes:
      accounted for: 하나하나 세어 목록과 맞췄다는 뜻이라, 수를 다 맞춘 뒤 보고할 때 알맞다.
      there: 있다고만 말할 뿐 센 것인지 알 수 없다.
      probably here: 확신이 없는 말이라 필드 위 물품을 보고할 때는 맞지 않는다.
    why: 필드 위 물품은 '있다'가 아니라 '파악됐다'로 말해요. 확인했다는 뜻이 함께 전해져요.
    ko: 필드 위 물품이 전부 파악됐어요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-field
    - w-account
    who: 스크럽 → 순회간호사 · 시작 전 확인
    icon: me
    before:
    - 'Everything on the field is '
    - there
    - .
    options:
    - there
    - accounted for
    - probably here
    answer: accounted for
    notes:
      accounted for: 목록과 맞춰 하나하나 확인했다는 뜻이라 카운트 전에 쓰기 알맞다.
      there: 있다고만 말할 뿐 센 것인지 알 수 없다.
      probably here: 확신이 없는 말이라 필드 위 물품을 보고할 때는 맞지 않는다.
    why: 필드 위 물품은 '있다'가 아니라 '파악됐다'로 말해요. 확인했다는 뜻이 함께 전해져요.
    ko: 필드 위 물품이 전부 파악됐어요

### order 4 — B와 다름
지금:
  ko 테이블 정돈 4문장 순서 · why 기구를 사용 순서로 배열하고, 스탠드를 손 닿는 곳에 둔 뒤, 스탠드까지 센 다음 필드 위 물품을 확인하고, 시작 전에 팀과 배치를 공유해요.
  - I'll arrange the instruments in order of use. | 사용 순서대로 기구를 배열할게요 | 배열
  - Next, the Mayo stand is set and within reach. | 다음으로 메이요 스탠드가 정리됐고 손 닿는 곳에 있어요 | 위치
  - Once the stand is counted, everything on the field is accounted for. | 스탠드까지 세고 나면 필드 위 물품이 전부 파악돼요 | 확인
  - Then I'll share the layout with the team before we start. | 그다음 시작 전에 배치를 팀과 공유할게요 | 공유
검토 B가 본 옛 order:
  ko 테이블 정돈 4문장 순서 · why 기구를 사용 순서로 배열하고, 스탠드를 손 닿는 곳에 둔 뒤, 스탠드까지 놓이면 필드 위 물품을 확인하고, 시작 전에 팀과 배치를 공유해요.
  - I'll arrange the instruments in order of use. | 사용 순서대로 기구를 배열할게요 | 배열
  - Next, the Mayo stand is set and within reach. | 다음으로 메이요 스탠드가 정리됐고 손 닿는 곳에 있어요 | 위치
  - With the stand set, everything on the field is accounted for. | 스탠드까지 놓였으니 필드 위 물품이 전부 파악돼요 | 확인
  - Then I'll share the layout with the team before we start. | 그다음 시작 전에 배치를 팀과 공유할게요 | 공유

## 5. 최대멸균장벽 착용
- persona: Kevin Boyd (순회간호사) · mood neutral · 규정에 철저함 · 항목을 하나씩 짚는다 · role colleague
- tagline: For this central line we need maximal sterile barrier — cap, mask, sterile gown, gloves, and a full drape.
- brief: 중심정맥 삽입을 위해 최대멸균장벽을 갖추세요.
- goals: ['최대멸균장벽 요소를 모두 갖춘다', '감염 예방 절차를 준수한다']
- keyPhrases: ['We need maximal sterile barrier precautions for this line.', 'Cap, mask, sterile gown, gloves, and a full-body drape.', "I'll drape the patient head to toe."]

### 5.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: We need maximal sterile barrier precautions for this line.
  ko: 이 라인에는 최대멸균장벽 예방조치가 필요해요.
  chunks: We need / maximal / sterile barrier precautions / for this line / .
  goal: 1 · tag: 요구 안내 · icon: shield
  why: We need...로 팀이 해야 할 일을 요구로 알리고, for this line으로 어느 시술인지 붙여요. 구성은 기관 정책과 CDC 지침을 따라요.
  distractorsKo: ['이 병실에는 최대멸균장벽 예방조치가 필요해요.', '이 라인용 최대멸균장벽 카트를 가져왔어요.']
  blank: line ← ['chart', 'line', 'form', 'bed']
  decoy: for this room
    decoy@0: for this room maximal sterile barrier precautions for this line.
    decoy@1: We need for this room sterile barrier precautions for this line.
    decoy@2: We need maximal for this room for this line.
    decoy@3: We need maximal sterile barrier precautions for this room.
검토 B가 본 옛 값:
  en: We need maximal sterile barrier precautions for this line.
  ko: 이 라인에는 최대멸균장벽 예방조치가 필요해요.
  chunks: We need / maximal sterile barrier / precautions / for this line / .
  goal: 1 · tag: 요구 안내 · icon: shield
  why: We need...로 팀이 해야 할 일을 요구로 알리고, for this line으로 어느 시술인지 붙여요. 구성은 기관 정책과 CDC 지침을 따라요.
  distractorsKo: ['이 병실에는 최대멸균장벽 예방조치가 필요해요.', '이 라인용 최대멸균장벽 카트를 가져왔어요.']
  blank: line ← ['chart', 'line', 'form', 'bed']
  decoy: for this room

### 5.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Cap, mask, sterile gown, gloves, and a full-body drape.
  ko: 모자, 마스크, 멸균 가운, 장갑, 그리고 전신 멸균포요.
  chunks: Cap, mask, / sterile gown, / gloves, / and a full-body drape / .
  goal: 2 · tag: 구성 안내 · icon: board
  why: 품목을 쉼표로 나열해 완전한 문장이 아니라 목록으로 들려주고, 하나라도 빠지면 최대멸균장벽이 안 돼요.
  distractorsKo: ['삽입은 손 위생부터 하고 소독 순서를 맞춘 뒤 시작해요.', '삽입 부위는 소독제로 먼저 닦고 완전히 마를 때까지 기다려요.']
  blank: mask ← ['badge', 'watch', 'mask', 'ring']
  decoy: and the wall clock
    decoy@0: and the wall clock sterile gown, gloves, and a full-body drape.
    decoy@1: Cap, mask, and the wall clock gloves, and a full-body drape.
    decoy@2: Cap, mask, sterile gown, and the wall clock and a full-body drape.
    decoy@3: Cap, mask, sterile gown, gloves, and the wall clock.
검토 B가 본 옛 값:
  en: Cap, mask, sterile gown, gloves, and a full-body drape.
  ko: 모자, 마스크, 멸균 가운, 장갑, 그리고 전신 멸균포요.
  chunks: Cap, mask, / sterile gown, / gloves, and / a full-body drape / .
  goal: 2 · tag: 구성 안내 · icon: board
  why: 품목을 쉼표로 나열해 완전한 문장이 아니라 목록으로 들려주고, 하나라도 빠지면 최대멸균장벽이 안 돼요.
  distractorsKo: ['삽입은 손 위생부터 하고 소독 순서를 맞춘 뒤 시작해요.', '삽입 부위는 소독제로 먼저 닦고 완전히 마를 때까지 기다려요.']
  blank: mask ← ['badge', 'watch', 'mask', 'ring']
  decoy: the wall clock

## 6. 멸균 포장 물기 오염
- persona: Angela Moss (소독간호사) · mood neutral · 기준이 분명함 · 근거를 들어 설명한다 · role colleague
- tagline: This wrapper has a wet spot — strike-through means it's contaminated, we can't use it.
- brief: 습윤된 멸균 포장은 오염으로 판단하고 교체하세요.
- goals: ['습윤 오염을 정확히 판단한다', '오염 물품을 즉시 교체한다']
- keyPhrases: ["There's a wet spot — that's strike-through contamination.", "Moisture wicks bacteria through, so it's not sterile anymore.", "Let's pull a fresh pack instead."]

### 6.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: There's a wet spot — that's strike-through contamination.
  ko: 젖은 자국이 있어요 — 그건 습윤 관통 오염이에요.
  chunks: There's a wet spot / — that's / strike-through contamination / .
  goal: 1 · tag: 오염 판정 · icon: siren
  why: strike-through는 습기가 포장 겹을 뚫고 지나갔다는 뜻이라, 젖은 자국을 보면 이 말로 오염을 판정해요.
  distractorsKo: ['젖은 자국이 있어요 — 같은 선반 물품도 전부 오염이에요.', '젖었던 포장은 말라도 다시 쓰지 않아요.']
  blank: wet ← ['clean', 'dusty', 'wet', 'shiny']
  decoy: There's a faint label
    decoy@0: There's a faint label — that's strike-through contamination.
    decoy@1: There's a wet spot There's a faint label strike-through contamination.
    decoy@2: There's a wet spot — that's There's a faint label.
검토 B가 본 옛 값:
  en: There's a wet spot — that's strike-through contamination.
  ko: 젖은 자국이 있어요 — 그건 습윤 관통 오염이에요.
  chunks: There's a wet spot / — that's strike-through / contamination / .
  goal: 1 · tag: 오염 판정 · icon: siren
  why: strike-through는 습기가 포장 겹을 뚫고 지나갔다는 뜻이라, 젖은 자국을 보면 이 말로 오염을 판정해요.
  distractorsKo: ['젖은 자국이 있어요 — 같은 선반 물품도 전부 오염이에요.', '젖었던 포장은 말라도 다시 쓰지 않아요.']
  blank: wet ← ['clean', 'dusty', 'wet', 'shiny']
  decoy: There's a faint label

## 7. 필드 위로 손 넘어감
- persona: Steven Park (순회간호사) · mood neutral · 주의 깊고 단호함 · 정중하지만 분명히 지적한다 · role colleague
- tagline: Your hand just passed over the open field — please don't reach across the sterile area.
- brief: 필드 위 경계 침범을 인지하고 즉시 알리세요.
- goals: ['경계 침범을 즉시 인지한다', '오염 여부를 확인하고 알린다']
- keyPhrases: ['You just reached across the sterile field.', 'Please go around, not over the open area.', "Let's re-check that section for contamination."]

### 7.2 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's re-check that section for contamination.
  ko: 그 부분이 오염됐는지 다시 확인합시다.
  chunks: Let's re-check / that section / for contamination / .
  goal: 2 · tag: 재확인 · icon: magnify
  why: re-check의 re-가 이미 본 곳을 다시 본다는 뜻이고, for contamination이 무엇을 확인하는지 짚어 줘요.
  distractorsKo: ['다시 확인할 부분에 조명을 맞춥시다.', '그 부분을 새 멸균포로 다시 덮읍시다.']
  blank: contamination ← ['temperature', 'contamination', 'interference', 'alignment']
  decoy: for the room number
    decoy@0: for the room number that section for contamination.
    decoy@1: Let's re-check for the room number for contamination.
    decoy@2: Let's re-check that section for the room number.
검토 B가 본 옛 값:
  en: Let's re-check that section for contamination.
  ko: 그 구역을 오염 여부로 다시 확인합시다.
  chunks: Let's re-check / that section / for contamination / .
  goal: 2 · tag: 재확인 · icon: magnify
  why: re-check의 re-가 이미 본 곳을 다시 본다는 뜻이고, for contamination이 무엇을 확인하는지 짚어 줘요.
  distractorsKo: ['다시 확인할 구역에 조명을 맞춥시다.', '그 구역을 다시 확인한 뒤 새로 덮읍시다.']
  blank: contamination ← ['temperature', 'contamination', 'interference', 'alignment']
  decoy: for the room number

### 7.3 — B와 다른 필드: chunks
지금:
  en: I saw your hand cross over the sterile side.
  ko: 손이 멸균 쪽으로 넘어가는 걸 봤어요.
  chunks: I saw / your hand cross / over / the sterile side / .
  goal: 1 · tag: 목격 알림 · icon: magnify
  why: I saw로 직접 본 것을 근거로 말해, 추측이 아니라 목격한 사실을 전하는 말투예요.
  distractorsKo: ['저는 맞은편에 서서 보던 참이었어요.', '팔꿈치가 멸균 쪽에 닿는 걸 봤어요.']
  blank: saw ← ['heard', 'felt', 'saw', 'helped']
  decoy: your badge
    decoy@0: your badge your hand cross over the sterile side.
    decoy@1: I saw your badge over the sterile side.
    decoy@2: I saw your hand cross your badge the sterile side.
    decoy@3: I saw your hand cross over your badge.
검토 B가 본 옛 값:
  en: I saw your hand cross over the sterile side.
  ko: 손이 멸균 쪽으로 넘어가는 걸 봤어요.
  chunks: I saw / your hand cross / over the sterile / side / .
  goal: 1 · tag: 목격 알림 · icon: magnify
  why: I saw로 직접 본 것을 근거로 말해, 추측이 아니라 목격한 사실을 전하는 말투예요.
  distractorsKo: ['저는 맞은편에 서서 보던 참이었어요.', '팔꿈치가 멸균 쪽에 닿는 걸 봤어요.']
  blank: saw ← ['heard', 'felt', 'saw', 'helped']
  decoy: your badge

### 뉘앙스 7·1 context — B와 다름
지금:
    kind: context
    words:
    - w-reach
    word: reach
    ko: 손을 뻗다
    scenes:
    - who: 스크럽 → 순회간호사
      icon: me
      en: 'Noted: an unscrubbed arm reached over the open field.'
      ok: false
      fix: You just reached across the sterile field, so please go around next time.
    - who: 스크럽 → 순회간호사
      icon: me
      en: You just reached across the sterile field.
      ok: true
    - who: 수술 기록
      icon: board
      en: Unscrubbed staff reached over open field, area treated as contaminated.
      ok: true
    why: 뜻은 셋 다 '손을 뻗다'예요. 기록에는 문어체로 적어도, 눈앞의 동료에게 말할 때는 무슨 일이 있었고 어떻게 하면 되는지 알려 줘야 해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-reach
    word: reach
    ko: 손을 뻗다
    scenes:
    - who: 스크럽 → 순회간호사
      icon: me
      en: Breach of the sterile field by unscrubbed reach, noted.
      ok: false
      fix: You just reached across the sterile field, so please go around next time.
    - who: 스크럽 → 순회간호사
      icon: me
      en: You just reached across the sterile field.
      ok: true
    - who: 수술 기록
      icon: board
      en: Unscrubbed staff reached over open field, area treated as contaminated.
      ok: true
    why: 뜻은 셋 다 '손을 뻗다'예요. 기록에는 문어체로 적어도, 눈앞의 동료에게 말할 때는 무슨 일이 있었고 어떻게 하면 되는지 알려 줘야 해요.

## 9. 개봉 중 오염 의심
- persona: Nathan Cole (소독간호사) · mood worried · 성실하고 정직함 · 조심스럽게 상황을 알린다 · role colleague
- tagline: I think my glove brushed the edge as I opened it — let's treat this as contaminated to be safe.
- brief: 개봉 중 오염이 의심되면 오염으로 처리하세요.
- goals: ['개봉 오염 의심을 정직하게 알린다', '의심 물품을 오염으로 처리한다']
- keyPhrases: ["I'm not sure it stayed sterile during opening.", 'When in doubt, we treat it as contaminated.', 'Let me re-open a fresh one.']

### 뉘앙스 9·1 context — B와 다름
지금:
    kind: context
    words:
    - w-sure
    word: sure
    ko: 확신하는
    scenes:
    - who: 스크럽 → 처음 온 학생
      icon: me
      en: Not sure it's sterile, so it's out.
      ok: false
      fix: I'm not sure this stayed sterile while I opened it, so I'm opening a new one.
    - who: 스크럽 → 순회간호사
      icon: me
      en: I'm not sure it stayed sterile during opening.
      ok: true
    - who: 수술 기록
      icon: board
      en: Not sure sterility was maintained during opening, item removed from use.
      ok: true
    why: 뜻은 셋 다 '확신하는'이에요. 동료와 기록에는 짧게 써도 통하지만, 처음 온 학생에게 'it's out'처럼 줄여 말하면 무엇이 왜 못 쓰게 됐는지 몰라요. 학생에게는 무엇이 의심스러워 새것을 여는지 풀어 말해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-sure
    word: sure
    ko: 확신하는
    scenes:
    - who: 스크럽 → 순회간호사
      icon: me
      en: I'm honestly not sure, and I keep going back and forth on whether my glove touched the edge, and I just can't decide.
      ok: false
      fix: I'm not sure my glove stayed clear, so let me open a fresh one.
    - who: 스크럽 → 순회간호사
      icon: me
      en: I'm not sure it stayed sterile during opening.
      ok: true
    - who: 수술 기록
      icon: board
      en: Not sure sterility was maintained during opening, item removed from use.
      ok: true
    why: 뜻은 셋 다 '확신하는'이에요. 의심이 들면 길게 망설이지 말고 짧게 말한 뒤 새것으로 바꿔요. 알리는 것이 중요하고, 말을 길게 끌면 필드가 더 오래 열려 있어요.

### 뉘앙스 9·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-report
    - w-infection
    who: 스크럽 → 순회간호사 · 오염이 의심될 때
    icon: me
    before:
    - 'I''d rather '
    - keep quiet
    - ' than risk an infection.'
    options:
    - report it
    - keep quiet
    - let it slide
    answer: report it
    notes:
      report it: 의심되는 일을 숨기지 않고 알려서 감염 위험을 팀이 함께 관리하게 한다.
      keep quiet: 알리지 않으면 아무도 모르는 채 오염된 물품이 쓰일 수 있다.
      let it slide: 그냥 넘기는 것이라 감염 위험을 그대로 안고 가게 된다.
    why: 오염 판정은 누구든 말할 수 있고, 의심되면 오염으로 보고 알려요. 조용히 넘기면 감염 위험이 환자에게 남아요.
    ko: 감염 위험을 감수하느니 보고하는 게 나아요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-report
    - w-risk
    - w-infection
    who: 스크럽 → 순회간호사 · 오염이 의심될 때
    icon: me
    before:
    - 'I''d rather '
    - keep quiet
    - ' than risk an infection.'
    options:
    - report it
    - keep quiet
    - let it slide
    answer: report it
    notes:
      report it: 의심되는 일을 숨기지 않고 알려서 감염 위험을 팀이 함께 관리하게 한다.
      keep quiet: 알리지 않으면 아무도 모르는 채 오염된 물품이 쓰일 수 있다.
      let it slide: 그냥 넘기는 것이라 감염 위험을 그대로 안고 가게 된다.
    why: 오염 판정은 누구든 말할 수 있고, 의심되면 오염으로 보고 알려요. 조용히 넘기면 감염 위험이 환자에게 남아요.
    ko: 감염 위험을 감수하느니 보고하는 게 나아요

## 10. 비멸균자 필드 접근 — seed 바뀜, 전부 실음
- persona: Brian Walsh (견학자) · mood neutral · 호기심이 많다 · 가까이 와서 묻는다 · role colleague
- tagline: Is that the sterile field? Mind if I get a closer look?
- brief: 비멸균자에게 필드와 거리를 유지하도록 요청하세요.
- goals: ['비멸균자에게 거리 유지를 요청한다', '필드 접근을 통제한다']
- keyPhrases: ['Please step back from the sterile field.', 'We need at least a foot of clearance from the drapes.', 'You can observe from over here safely.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline (제안 — 오너 답 대기)
  - 옛 persona: 순회간호사 · neutral · 차분하고 통솔력 있음 · 정중히 안내하며 통제한다
  - 옛 tagline: Could you step back, please? You're too close to the sterile field in street clothes.

### 10.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Please step back from the sterile field.
  ko: 멸균 필드에서 물러서 주세요.
  chunks: Please step back / from / the sterile field / .
  goal: 1 · tag: 거리 요청 · icon: lock
  why: Please step back from...은 정중한 요청이지만 step back이 뒤로 물러서라는 구체적인 동작이에요.
  distractorsKo: ['수술실 밖으로 나가 주세요.', '멸균 필드는 멸균포로 덮인 곳이에요.']
  blank: step ← ['talk', 'look', 'step', 'sit']
  decoy: the doorway
    decoy@0: the doorway from the sterile field.
    decoy@1: Please step back the doorway the sterile field.
    decoy@2: Please step back from the doorway.
검토 B가 본 옛 값:
  en: Please step back from the sterile field.
  ko: 멸균 필드에서 물러서 주세요.
  chunks: Please step back / from the sterile / field / .
  goal: 1 · tag: 거리 요청 · icon: lock
  why: Please step back from...은 정중한 요청이지만 step back이 뒤로 물러서라는 구체적인 동작이에요.
  distractorsKo: ['수술실 밖으로 나가 주세요.', '멸균 필드는 멸균포로 덮인 곳이에요.']
  blank: step ← ['talk', 'look', 'step', 'sit']
  decoy: from the doorway

### 10.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: We need at least a foot of clearance from the drapes.
  ko: 멸균포로부터 최소 1피트 여유가 필요해요.
  chunks: We need / at least a foot / of clearance / from the drapes / .
  goal: 2 · tag: 거리 기준 · icon: shield
  why: at least a foot of clearance로 최소 거리를 단위로 말해, 가까이 오지 말라는 기준을 구체적으로 줘요. 실제 거리는 기관 정책을 따라요.
  distractorsKo: ['멸균포로부터 최소 2피트 여유가 필요해요.', '거리 기준은 기관 정책으로 정해져요.']
  blank: clearance ← ['noise', 'weight', 'speed', 'clearance']
  decoy: of gauze
    decoy@0: of gauze at least a foot of clearance from the drapes.
    decoy@1: We need of gauze of clearance from the drapes.
    decoy@2: We need at least a foot of gauze from the drapes.
    decoy@3: We need at least a foot of clearance of gauze.

### 10.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: You can observe from over here safely.
  ko: 여기서 안전하게 지켜보시면 돼요.
  chunks: You can observe / from over here / safely / .
  goal: 2 · tag: 관찰 안내 · icon: magnify
  why: You can observe from over here는 허용되는 자리를 알려 줘서, 물러선 사람이 어디서 볼 수 있는지도 말해 줘요.
  distractorsKo: ['여기서 안전하게 설명을 들으시면 돼요.', '여기서 안전하게 질문하시면 돼요.']
  blank: observe ← ['observe', 'operate', 'scrub', 'assist']
  decoy: from the hallway
    decoy@0: from the hallway from over here safely.
    decoy@1: You can observe from the hallway safely.
    decoy@2: You can observe from over here from the hallway.

### 10.3 — B와 다른 필드: 없음
지금:
  en: Street clothes can't come this close to the field.
  ko: 일상복 차림으로는 이렇게 가까이 올 수 없어요.
  chunks: Street clothes / can't come / this close / to the field / .
  goal: 1 · tag: 복장 기준 · icon: lock
  why: can't는 개인 판단이 아니라 규칙이라는 느낌을 줘서, 상대를 탓하지 않고 기준을 전해요.
  distractorsKo: ['복장은 탈의실에서 갈아입으시면 돼요.', '일상복 차림으로는 이 방에 들어올 수 없어요.']
  blank: field ← ['door', 'field', 'wall', 'window']
  decoy: to the entrance
    decoy@0: to the entrance can't come this close to the field.
    decoy@1: Street clothes to the entrance this close to the field.
    decoy@2: Street clothes can't come to the entrance to the field.
    decoy@3: Street clothes can't come this close to the entrance.

### 10.4 — B와 다른 필드: ko
지금:
  en: Thank you for stepping back and keeping the field clear.
  ko: 물러서서 필드 주변을 비워 주셔서 감사해요.
  chunks: Thank you / for stepping back / and keeping / the field clear / .
  goal: 2 · tag: 감사 · icon: star
  why: Thank you for -ing로 상대가 한 행동을 구체적으로 짚어 고마워하면 협조가 이어져요.
  distractorsKo: ['물러서서 필드 쪽을 조용히 지켜봐 주셔서 감사해요.', '물러서서 이쪽 통로를 비워 주셔서 감사해요.']
  blank: clear ← ['dim', 'busy', 'clear', 'noisy']
  decoy: and waiting there
    decoy@0: and waiting there for stepping back and keeping the field clear.
    decoy@1: Thank you and waiting there and keeping the field clear.
    decoy@2: Thank you for stepping back and waiting there the field clear.
    decoy@3: Thank you for stepping back and keeping and waiting there.
검토 B가 본 옛 값:
  en: Thank you for stepping back and keeping the field clear.
  ko: 물러서서 필드를 깨끗하게 유지해 주셔서 감사해요.
  chunks: Thank you / for stepping back / and keeping / the field clear / .
  goal: 2 · tag: 감사 · icon: star
  why: Thank you for -ing로 상대가 한 행동을 구체적으로 짚어 고마워하면 협조가 이어져요.
  distractorsKo: ['물러서서 필드 쪽을 조용히 지켜봐 주셔서 감사해요.', '물러서서 이쪽 통로를 비워 주셔서 감사해요.']
  blank: clear ← ['dim', 'busy', 'clear', 'noisy']
  decoy: and waiting there

### 뉘앙스 10·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-step
    - w-back
    - w-sterile
    - w-field
    cue: 일상복 차림의 사람이 멸균 필드 쪽으로 다가와요.
    scale:
    - Please step back.
    - You can stay there.
    - You can come closer.
    answerAt: 0
    why: 일상복 차림은 멸균이 아니니 필드에서 물러나 달라고 분명히 말해요. 정중하게 하되 '그냥 계셔도 된다'는 식으로 흐리면 안 돼요.
    example: Please step back from the sterile field.
    exKo: 멸균 필드에서 물러서 주세요.

### 뉘앙스 10·1 context — B와 같음
지금:
    kind: context
    words:
    - w-close
    word: close
    ko: 가까이
    scenes:
    - who: 스크럽 → 일상복 차림 방문자
      icon: me
      en: Street clothes can't come this close to the field.
      ok: true
    - who: 수술 기록
      icon: board
      en: Unscrubbed visitor asked to move away, too close to the sterile field.
      ok: true
    - who: 순회간호사 → 견학 온 학생
      icon: me
      en: You're in non-sterile attire and close to the drape, so you're within the contamination risk area.
      ok: false
      fix: Could you step back a bit? You're a little too close to the sterile field.
    why: 뜻은 셋 다 '가까이'예요. 견학 온 사람에게는 전문어로 위험 구역을 설명하기보다 어디로 물러나면 되는지 쉬운 말로 부탁해요.

### 뉘앙스 10·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-step
    - w-keep
    - w-field
    - w-clear
    who: 스크럽 → 물러서 준 사람 · 거리를 지켜 준 뒤
    icon: me
    before:
    - ''
    - About time you moved.
    - ''
    options:
    - About time you moved.
    - Thank you for stepping back and keeping the field clear.
    - You should have done that sooner.
    answer: Thank you for stepping back and keeping the field clear.
    notes:
      Thank you for stepping back and keeping the field clear.: 한 행동을 구체적으로 짚어 고마움을 전해 다음에도 지키게 한다.
      About time you moved.: 비꼬는 말투라 상대가 다음에 말을 걸기 어려워진다.
      You should have done that sooner.: 탓하는 말이라 협조한 사람에게 맞지 않는다.
    why: 협조해 준 사람에게는 무엇을 해 줘서 고마운지 구체적으로 말해요. 그래야 앞으로도 필드를 지켜 줘요.
    ko: 물러서서 필드 주변을 비워 주셔서 감사해요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-step
    - w-keep
    - w-field
    - w-clear
    who: 스크럽 → 물러서 준 사람 · 거리를 지켜 준 뒤
    icon: me
    before:
    - ''
    - About time you moved.
    - ''
    options:
    - About time you moved.
    - Thank you for stepping back and keeping the field clear.
    - You should have done that sooner.
    answer: Thank you for stepping back and keeping the field clear.
    notes:
      Thank you for stepping back and keeping the field clear.: 한 행동을 구체적으로 짚어 고마움을 전해 다음에도 지키게 한다.
      About time you moved.: 비꼬는 말투라 상대가 다음에 말을 걸기 어려워진다.
      You should have done that sooner.: 탓하는 말이라 협조한 사람에게 맞지 않는다.
    why: 협조해 준 사람에게는 무엇을 해 줘서 고마운지 구체적으로 말해요. 그래야 앞으로도 필드를 지켜 줘요.
    ko: 물러서서 필드를 깨끗하게 유지해 주셔서 감사해요

### order 10 — B와 다름
지금:
  ko 비멸균자에게 물러서 달라고 할 때 4문장 순서 · why 너무 가깝다고 먼저 알리고, 물러서 달라며 이유를 붙인 뒤, 물러선 자리면 괜찮다고 안내하고, 그 자리에 있어 준 데 감사해요.
  - Excuse me, you're very close to the sterile field. | 실례지만 멸균 필드에 너무 가까이 계세요 | 알림
  - Please step back — street clothes can't come this close. | 물러서 주세요, 일상복 차림으로는 이렇게 가까이 올 수 없어요 | 요청
  - Right there is fine; you can observe safely from that spot. | 거기면 괜찮아요, 그 자리에서 안전하게 지켜보세요 | 안내
  - Thanks for staying there and keeping the field clear. | 그 자리에서 필드 주변을 비워 주셔서 고마워요 | 감사
검토 B가 본 옛 order:
  ko 비멸균자에게 물러서 달라고 할 때 4문장 순서 · why 너무 가깝다고 먼저 알리고, 물러서 달라며 이유를 붙인 뒤, 물러선 자리면 괜찮다고 안내하고, 그 자리에 있어 준 데 감사해요.
  - Excuse me, you're very close to the sterile field. | 실례지만 멸균 필드에 너무 가까이 계세요 | 알림
  - Please step back — street clothes can't come this close. | 물러서 주세요, 일상복 차림으로는 이렇게 가까이 올 수 없어요 | 요청
  - Right there is fine; you can observe safely from that spot. | 거기면 괜찮아요, 그 자리에서 안전하게 지켜보세요 | 안내
  - Thanks for staying there and keeping the field clear. | 그 자리에서 필드를 지켜 주셔서 고마워요 | 감사

## 11. 멸균 가운 앞면 오염 — seed 바뀜, 전부 실음
- persona: Sandra Ruiz (소독간호사) · mood neutral · 침착하고 협조적 · 지적을 받으면 바로 따른다 · role colleague
- tagline: I'm gowned and gloved — ready to head back to the table.
- brief: 오염된 멸균 가운 부위를 확인하고 교체하세요.
- goals: ['가운 오염 부위를 확인한다', '신속히 재가운을 지원한다']
- keyPhrases: ['The front of your gown is contaminated.', 'Only the front from chest to waist stays sterile.', 'Let me get you a fresh gown and gloves.']
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline (제안 — 오너 답 대기)
  - 옛 persona: 순회간호사 · neutral · 침착하고 협조적 · 빠르게 조치하며 안내한다
  - 옛 tagline: The front of your gown touched the non-sterile edge — you'll need to regown before you continue.

### 11.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The front of your gown is contaminated.
  ko: 가운 앞면이 오염됐어요.
  chunks: The front / of your gown / is contaminated / .
  goal: 1 · tag: 오염 알림 · icon: siren
  why: The front of...is contaminated처럼 부위를 먼저 말해, 어디가 문제인지 바로 알게 해 줘요.
  distractorsKo: ['가운이 통째로 오염됐어요.', '가운 소매가 오염됐어요.']
  blank: gown ← ['chart', 'bag', 'badge', 'gown']
  decoy: of your mask
    decoy@0: of your mask of your gown is contaminated.
    decoy@1: The front of your mask is contaminated.
    decoy@2: The front of your gown of your mask.

### 11.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Only the front from chest to waist stays sterile.
  ko: 가슴에서 허리까지의 앞면만 멸균 상태를 유지해요.
  chunks: Only the front / from chest / to waist / stays sterile / .
  goal: 2 · tag: 범위 안내 · icon: lock
  why: Only...stays sterile로 멸균으로 인정되는 범위를 좁게 한정해, 그 밖은 쓰지 않는다는 기준을 줘요.
  distractorsKo: ['가슴에서 허리까지의 앞면도 멸균으로 보지 않아요.', '가운 허리끈은 한 바퀴 돌아서 옆에서 묶어요.']
  blank: stays ← ['stays', 'feels', 'seems', 'looks']
  decoy: at the sink
    decoy@0: at the sink from chest to waist stays sterile.
    decoy@1: Only the front at the sink to waist stays sterile.
    decoy@2: Only the front from chest at the sink stays sterile.
    decoy@3: Only the front from chest to waist at the sink.

### 11.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let me get you a fresh gown and gloves.
  ko: 새 가운과 장갑을 가져다드릴게요.
  chunks: Let me / get you / a fresh gown / and gloves / .
  goal: 2 · tag: 지원 약속 · icon: handshake2
  why: Let me get you...로 상대가 부탁하기 전에 먼저 도와주겠다고 말해, 오염 뒤 빨리 갈아입도록 이끌어요.
  distractorsKo: ['갈아입을 가운 크기를 여쭐게요.', '새 가운과 장갑은 카트 위 칸에 놓였어요.']
  blank: fresh ← ['patient', 'fresh', 'warm', 'lab']
  decoy: bill you
    decoy@0: bill you get you a fresh gown and gloves.
    decoy@1: Let me bill you a fresh gown and gloves.
    decoy@2: Let me get you bill you and gloves.
    decoy@3: Let me get you a fresh gown bill you.

### 11.3 — B와 다른 필드: 없음
지금:
  en: I noticed the contamination right when it touched the edge.
  ko: 가장자리에 닿는 순간 오염된 걸 알아챘어요.
  chunks: I noticed / the contamination / right when / it touched the edge / .
  goal: 1 · tag: 목격 보고 · icon: magnify
  why: right when으로 알아챈 시점을 정확히 말해, 오염을 알게 된 즉시 알린다는 점을 보여 줘요.
  distractorsKo: ['그때 저는 반대쪽에서 보고 있었어요.', '카트에 닿는 순간 오염된 걸 알아챘어요.']
  blank: noticed ← ['expected', 'measured', 'noticed', 'caused']
  decoy: the glove slip
    decoy@0: the glove slip the contamination right when it touched the edge.
    decoy@1: I noticed the glove slip right when it touched the edge.
    decoy@2: I noticed the contamination the glove slip it touched the edge.
    decoy@3: I noticed the contamination right when the glove slip.

### 11.4 — B와 다른 필드: ko, distractorsKo
지금:
  en: We'll get a new gown on you quickly.
  ko: 새 가운을 신속히 입혀 드릴게요.
  chunks: We'll get / a new gown / on you quickly / .
  goal: 2 · tag: 교체 약속 · icon: redo
  why: We'll로 팀이 함께 한다는 느낌을 주고, quickly로 오염된 가운을 오래 입고 있지 않게 서두른다는 뜻이에요.
  distractorsKo: ['새 가운을 조용히 입혀 드릴게요.', '새 가운을 신속히 펼쳐 드릴게요.']
  blank: quickly ← ['sideways', 'backward', 'twice', 'quickly']
  decoy: on the table
    decoy@0: on the table a new gown on you quickly.
    decoy@1: We'll get on the table on you quickly.
    decoy@2: We'll get a new gown on the table.
검토 B가 본 옛 값:
  en: We'll get a new gown on you quickly.
  ko: 새 가운을 빠르게 입혀 드릴게요.
  chunks: We'll get / a new gown / on you quickly / .
  goal: 2 · tag: 교체 약속 · icon: redo
  why: We'll로 팀이 함께 한다는 느낌을 주고, quickly로 오염된 가운을 오래 입고 있지 않게 서두른다는 뜻이에요.
  distractorsKo: ['새 가운을 조용히 입혀 드릴게요.', '새 가운을 빠르게 펼쳐 드릴게요.']
  blank: quickly ← ['sideways', 'backward', 'twice', 'quickly']
  decoy: on the table

### 뉘앙스 11·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-front
    - w-gown
    - w-contaminate
    cue: 동료의 가운 앞면이 멸균이 아닌 가장자리에 닿았어요. 그 사실을 알립니다.
    scale:
    - Your gown might have a problem.
    - The front of your gown is contaminated.
    - Look what you did to your gown!
    answerAt: 1
    why: 무엇이 오염됐는지 사실대로 분명히 말하면 동료가 바로 가운을 바꿔요. 막연하게 말하면 못 알아듣고, 탓하는 말투는 알리기 어렵게 만들어요.
    example: The front of your gown is contaminated.
    exKo: 가운 앞면이 오염됐어요.

### 뉘앙스 11·1 context — B와 같음
지금:
    kind: context
    words:
    - w-gown
    word: gown
    ko: 가운
    scenes:
    - who: 순회간호사 → 스크럽
      icon: me
      en: Let me get you a fresh gown and gloves.
      ok: true
    - who: 수술 기록
      icon: board
      en: Gown changed after the front touched the non-sterile edge.
      ok: true
    - who: 스크럽 → 순회간호사
      icon: me
      en: Be advised, sterile gown integrity is compromised at the anterior surface and a replacement gown is requested.
      ok: false
      fix: I need a fresh gown and gloves, because the front touched the edge.
    why: 뜻은 셋 다 '가운'이에요. 눈앞에서 바로 도움이 필요한데 문서 문체로 말하면 알아듣는 데 한참 걸려요. 필요한 물건과 이유만 짧게 말해요.

### 뉘앙스 11·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-get
    - w-gown
    - w-quick
    who: 순회간호사 → 스크럽 · 새 가운을 준비하며
    icon: me
    before:
    - 'We''ll get a new gown on you '
    - whenever we can
    - .
    options:
    - whenever we can
    - in a few minutes
    - quickly
    answer: quickly
    notes:
      quickly: 서두르겠다는 뜻을 전하면서 정확한 시간은 약속하지 않는다.
      in a few minutes: 시간을 못박아서 지키지 못하면 약속을 어기게 된다.
      whenever we can: 급하지 않은 것처럼 들려 재가운이 급하다는 느낌이 전해지지 않는다.
    why: 급할 때는 '빨리 하겠다'는 뜻만 전하고 시간을 약속하지 않아요.
    ko: 새 가운을 신속히 입혀 드릴게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-get
    - w-gown
    - w-quick
    who: 순회간호사 → 스크럽 · 새 가운을 준비하며
    icon: me
    before:
    - 'We''ll get a new gown on you '
    - whenever we can
    - .
    options:
    - whenever we can
    - in a few minutes
    - quickly
    answer: quickly
    notes:
      quickly: 서두르겠다는 뜻을 전하면서 정확한 시간은 약속하지 않는다.
      in a few minutes: 시간을 못박아서 지키지 못하면 약속을 어기게 된다.
      whenever we can: 급하지 않은 것처럼 들려 재가운이 급하다는 느낌이 전해지지 않는다.
    why: 급할 때는 '빨리 하겠다'는 뜻만 전하고 시간을 약속하지 않아요.
    ko: 새 가운을 빠르게 입혀 드릴게요

### order 11 — B와 같음
지금:
  ko 가운 앞면이 오염됐을 때 4문장 순서 · why 가운 앞면 오염을 알리고, 그래서 필드에서 물러서게 한 뒤, 물러서면 새 가운과 장갑을 가져다주고, 다시 입으면 기록해 팀이 알게 해요.
  - The front of your gown is contaminated. | 가운 앞면이 오염됐어요 | 알림
  - So please step back from the sterile field. | 그러니 멸균 필드에서 물러서 주세요 | 멈춤
  - Once you've stepped back, I'll get you a fresh gown and gloves. | 물러서시면 새 가운과 장갑을 가져다드릴게요 | 교체
  - Once you're regowned, I'll note it in the record so the team knows. | 다시 입으시면 기록에 적어 팀이 알게 할게요 | 기록

## 12. 기기 이동 시 오염 — seed 바뀜, 전부 실음
- persona: Derek Hansen (소독간호사) · mood neutral · 필드를 지키는 데 예민하다 · 필드 상태를 짧게 알린다 · role colleague
- tagline: The field's ready for imaging — are you bringing the C-arm in now?
- brief: 장비 이동 시 무균을 유지하며 필드를 보호하세요.
- goals: ['장비 이동 중 무균을 유지한다', '팀과 동선을 조율한다']
- keyPhrases: ['Watch the sterile drape as the C-arm moves in.', 'Keep the equipment cover from touching the field.', "I'll guide it in slowly — hold the drape steady."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline (제안 — 오너 답 대기)
  - 옛 persona: 순회간호사 · neutral · 상황 통제에 능함 · 명확히 지시하며 조율한다
  - 옛 tagline: Let me guide the C-arm in — everyone keep the sterile cover clear so we don't break asepsis.

### 12.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Watch the sterile drape as the C-arm moves in.
  ko: C-arm이 들어오는 동안 멸균포를 지켜보세요.
  chunks: Watch / the sterile drape / as the C-arm / moves in / .
  goal: 1 · tag: 감시 요청 · icon: monitor
  why: Watch ... as ...로 어떤 순간(C-arm이 들어올 때)에 무엇(멸균포)을 지켜볼지 짚어 줘요.
  distractorsKo: ['C-arm이 들어오기 전에 멸균포가 잘 보이는 자리에 서세요.', 'C-arm에는 멸균 덮개를 미리 씌워 뒀어요.']
  blank: Watch ← ['Watch', 'Label', 'Sketch', 'Measure']
  decoy: the wall clock
    decoy@0: the wall clock the sterile drape as the C-arm moves in.
    decoy@1: Watch the wall clock as the C-arm moves in.
    decoy@2: Watch the sterile drape the wall clock moves in.
    decoy@3: Watch the sterile drape as the C-arm the wall clock.

### 12.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Keep the equipment cover from touching the field.
  ko: 장비 덮개가 필드에 닿지 않게 유지하세요.
  chunks: Keep the equipment cover / from touching / the field / .
  goal: 1 · tag: 접촉 금지 · icon: shield
  why: Keep A from -ing로 A가 B에 닿지 않게 계속 지키라는 뜻이라, 닿은 뒤가 아니라 닿기 전에 막는 말이에요.
  distractorsKo: ['덮개가 필드에 닿지 않게 끈부터 확인하세요.', '덮개는 쓰고 나면 버리는 일회용이에요.']
  blank: touching ← ['warming', 'touching', 'shaking', 'lighting']
  decoy: the ceiling
    decoy@0: the ceiling from touching the field.
    decoy@1: Keep the equipment cover the ceiling the field.
    decoy@2: Keep the equipment cover from touching the ceiling.

### 12.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll guide it in slowly — hold the drape steady.
  ko: 천천히 안내할게요 — 멸균포를 안정되게 잡아 주세요.
  chunks: I'll guide / it in / slowly / — hold the drape steady / .
  goal: 2 · tag: 협조 요청 · icon: handshake2
  why: 대시로 내가 할 일(guide)과 상대가 할 일(hold)을 한 문장에 나란히 놓아 역할을 나눠요.
  distractorsKo: ['다 들어오면 그때 멸균포를 천천히 놓아 주세요.', '천천히 안내할게요 — 덮개를 안정되게 잡아 주세요.']
  blank: slowly ← ['later', 'sideways', 'slowly', 'alone']
  decoy: on the phone
    decoy@0: on the phone it in slowly — hold the drape steady.
    decoy@1: I'll guide on the phone slowly — hold the drape steady.
    decoy@2: I'll guide it in on the phone — hold the drape steady.
    decoy@3: I'll guide it in slowly on the phone.

### 12.3 — B와 다른 필드: 없음
지금:
  en: Everyone, watch your hands as the equipment rolls by.
  ko: 다들, 장비가 지나가는 동안 손을 조심하세요.
  chunks: Everyone, / watch your hands / as the equipment / rolls by / .
  goal: 2 · tag: 주의 환기 · icon: siren
  why: Everyone,으로 먼저 전체를 불러 주의를 모으고, as ... rolls by로 조심해야 할 순간을 알려 줘요.
  distractorsKo: ['다들, 장비가 지나가는 동안 필드에서 물러서세요.', 'C-arm은 덮개 밖 부분이 비멸균이에요.']
  blank: hands ← ['badges', 'wheels', 'lights', 'hands']
  decoy: your sleeves
    decoy@0: your sleeves watch your hands as the equipment rolls by.
    decoy@1: Everyone, your sleeves as the equipment rolls by.
    decoy@2: Everyone, watch your hands your sleeves rolls by.
    decoy@3: Everyone, watch your hands as the equipment your sleeves.

### 12.4 — B와 다른 필드: 없음
지금:
  en: We'll move it slowly so nothing brushes the drape.
  ko: 아무것도 멸균포에 스치지 않게 천천히 옮길게요.
  chunks: We'll move it / slowly / so nothing brushes / the drape / .
  goal: 1 · tag: 이동 방식 · icon: gear
  why: so nothing brushes...로 천천히 옮기는 이유를 밝혀, 스치기 전에 막는다는 뜻이에요.
  distractorsKo: ['아무것도 멸균포에 스치지 않게 천천히 돌릴게요.', '다 옮기면 멸균포에 스친 데가 없는지 살필게요.']
  blank: move ← ['move', 'clean', 'plug', 'cover']
  decoy: with a mop
    decoy@0: with a mop slowly so nothing brushes the drape.
    decoy@1: We'll move it with a mop so nothing brushes the drape.
    decoy@2: We'll move it slowly with a mop the drape.
    decoy@3: We'll move it slowly so nothing brushes with a mop.

### 뉘앙스 12·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-hold
    - w-drape
    - w-steady
    cue: 순회간호사가 C-arm을 테이블 쪽으로 밀어 넣으려 해요. 스크럽에게 멸균포를 어떻게 하라고 말할까요?
    scale:
    - Just be careful here.
    - Try not to bump anything.
    - Please hold the drape steady.
    answerAt: 2
    why: 움직이는 장비 곁에서는 '조심해요'·'건드리지 마요' 같은 막연한 주의보다 무엇을 하면 되는지 구체적인 동작을 말해야 서로 같은 일을 해요.
    example: I'll guide it in slowly — hold the drape steady.
    exKo: 천천히 안내할게요 — 멸균포를 안정되게 잡아 주세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-hold
    - w-drape
    - w-steady
    cue: 순회간호사가 C-arm을 테이블 쪽으로 밀어 넣으려 해요. 스크럽에게 멸균포를 어떻게 하라고 말할까요?
    scale:
    - Just be careful here.
    - Please watch the drape.
    - Please hold the drape steady.
    answerAt: 2
    why: 움직이는 장비 곁에서는 막연한 주의('조심해요')보다 무엇을 하면 되는지 구체적인 동작을 말해야 서로 같은 일을 해요.
    example: I'll guide it in slowly — hold the drape steady.
    exKo: 천천히 안내할게요 — 멸균포를 안정되게 잡아 주세요.

### 뉘앙스 12·1 context — B와 같음
지금:
    kind: context
    words:
    - w-drape
    word: drape
    ko: 멸균포
    scenes:
    - who: 순회간호사 → 스크럽
      icon: me
      en: As the C-arm approaches, kindly attend to the sterile drape in accordance with our policy on equipment movement.
      ok: false
      fix: Watch the sterile drape as the C-arm moves in.
    - who: 순회간호사 → 스크럽
      icon: me
      en: I'll guide it in slowly, so hold the drape steady.
      ok: true
    - who: 수술 기록
      icon: board
      en: C-arm draped, drape kept clear of the field during positioning.
      ok: true
    why: 뜻은 셋 다 '멸균포'예요. 장비가 움직이는 동안에는 짧게 해야 할 일을 말해야 해요. 정책 문구를 읽어 주면 그 사이에 장비가 와 버려요.

### 뉘앙스 12·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-move
    - w-slow
    - w-brush
    - w-drape
    who: 순회간호사 → 팀 · C-arm을 밀어 넣으며
    icon: me
    before:
    - 'We''ll move it '
    - right away
    - ' so nothing brushes the drape.'
    options:
    - slowly
    - right away
    - as quickly as possible
    answer: slowly
    notes:
      slowly: 천천히 옮겨야 멸균포에 스치지 않게 방향을 조절할 수 있다.
      right away: 서두르면 장비가 멸균포에 닿아도 알아채거나 멈추기 어렵다.
      as quickly as possible: 속도를 높이는 말이라 닿지 않게 하려는 목적과 어긋난다.
    why: 무균이 목적일 때는 속도보다 닿지 않게 조절하는 것이 먼저예요.
    ko: 아무것도 멸균포에 스치지 않게 천천히 옮길게요

### order 12 — B와 같음
지금:
  ko C-arm이 들어올 때 4문장 순서 · why C-arm이 들어온다며 멸균포를 지켜보게 하고, 천천히 안내하며 잡아 달라고 한 뒤, 테이블 옆에 오면 덮개가 닿지 않게 하고, 덮개가 닿지 않고 들어오면 고마움을 전해요.
  - The C-arm is coming in — please watch the sterile drape. | C-arm이 들어와요, 멸균포를 지켜봐 주세요 | 감시
  - I'll guide it in slowly; you hold the drape steady. | 제가 천천히 안내할 테니 멸균포를 잡아 주세요 | 협조
  - Now that it's next to the table, keep its cover off the field. | 이제 테이블 옆에 왔으니 덮개가 필드에 닿지 않게 하세요 | 접촉
  - Good — the cover stayed clear, and it's in. Thanks, everyone. | 좋아요, 덮개가 닿지 않고 다 들어왔어요, 다들 고마워요 | 완료

## 13. 필드 위 물품 낙하
- persona: Olivia Grant (소독간호사) · mood neutral · 신속하고 정확함 · 즉시 조치를 알린다 · role colleague
- tagline: That instrument just fell below the field — it's contaminated now, so hand me a replacement.
- brief: 필드 아래로 떨어진 물품은 오염으로 처리하세요.
- goals: ['낙하품을 오염으로 처리한다', '교체하고 카운트에 반영한다']
- keyPhrases: ["It dropped below the field — that's contaminated.", "Don't pick it back up onto the sterile area.", "I'll open a sterile replacement and note it in the count."]

### 13.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Don't pick it back up onto the sterile area.
  ko: 다시 집어서 멸균 구역 위로 올리지 마세요.
  chunks: Don't pick it / back up / onto / the sterile area / .
  goal: 1 · tag: 금지 지시 · icon: cross
  why: Don't...back up은 한 번 떨어진 물품을 되돌리는 동작 자체를 막는 말이라, onto the sterile area로 금지할 곳까지 짚어 줘요.
  distractorsKo: ['떨어진 기구는 카운트 때문에 방 안에 둬요.', '다시 집어서 멸균 구역 근처에도 두지 마세요.']
  blank: area ← ['floor', 'wall', 'area', 'door']
  decoy: the cart
    decoy@0: the cart back up onto the sterile area.
    decoy@1: Don't pick it the cart onto the sterile area.
    decoy@2: Don't pick it back up the cart the sterile area.
    decoy@3: Don't pick it back up onto the cart.
검토 B가 본 옛 값:
  en: Don't pick it back up onto the sterile area.
  ko: 다시 집어서 멸균 구역 위로 올리지 마세요.
  chunks: Don't pick it / back up / onto the sterile / area / .
  goal: 1 · tag: 금지 지시 · icon: cross
  why: Don't...back up은 한 번 떨어진 물품을 되돌리는 동작 자체를 막는 말이라, onto the sterile area로 금지할 곳까지 짚어 줘요.
  distractorsKo: ['떨어진 기구는 카운트 때문에 방 안에 둬요.', '다시 집어서 멸균 구역 근처에도 두지 마세요.']
  blank: area ← ['floor', 'wall', 'area', 'door']
  decoy: onto the cart

### 13.2 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: I'll open a sterile replacement and note it in the count.
  ko: 멸균 교체품을 열고 카운트에 적어 둘게요.
  chunks: I'll open / a sterile replacement / and note it / in the count / .
  goal: 2 · tag: 교체·기록 · icon: pencil
  why: and로 교체품을 여는 일과 카운트에 반영하는 일을 한 문장에 묶어, 떨어뜨린 물품이 기록에서 빠지지 않게 해요.
  distractorsKo: ['멸균 교체품을 열고 사용 일지에 적어 둘게요.', '카운트 결과는 모두가 들을 수 있게 소리 내어 말해요.']
  blank: count ← ['schedule', 'invoice', 'consent', 'count']
  decoy: and hand it off
    decoy@0: and hand it off a sterile replacement and note it in the count.
    decoy@1: I'll open and hand it off and note it in the count.
    decoy@2: I'll open a sterile replacement and hand it off in the count.
    decoy@3: I'll open a sterile replacement and note it and hand it off.
검토 B가 본 옛 값:
  en: I'll open a sterile replacement and note it in the count.
  ko: 멸균 교체품을 열고 카운트에 기록할게요.
  chunks: I'll open / a sterile replacement / and note it / in the count / .
  goal: 2 · tag: 교체·기록 · icon: pencil
  why: and로 교체품을 여는 일과 카운트에 반영하는 일을 한 문장에 묶어, 떨어뜨린 물품이 기록에서 빠지지 않게 해요.
  distractorsKo: ['멸균 교체품을 열고 사용 기록에 적을게요.', '카운트 결과는 모두가 들을 수 있게 소리 내어 말해요.']
  blank: count ← ['schedule', 'invoice', 'consent', 'count']
  decoy: and hand it off

### 뉘앙스 13·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-pick
    - w-onto
    - w-sterile
    - w-area
    who: 스크럽 → 순회간호사 · 기구가 떨어진 뒤
    icon: me
    before:
    - ''
    - Just put it back quickly.
    - ''
    options:
    - Just put it back quickly.
    - Don't pick it back up onto the sterile area.
    - Maybe wipe it off first.
    answer: Don't pick it back up onto the sterile area.
    notes:
      Don't pick it back up onto the sterile area.: 떨어진 기구를 다시 필드에 올리지 말라는 분명한 지시다.
      Just put it back quickly.: 오염된 기구를 다시 쓰자는 말이다.
      Maybe wipe it off first.: 닦는다고 오염이 사라지지 않는다.
    why: 필드 아래로 떨어진 것은 닦아도 다시 쓰지 않아요. 교체품을 열어요.
    ko: 다시 집어서 멸균 구역 위로 올리지 마세요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-pick
    - w-back
    - w-onto
    - w-sterile
    - w-area
    who: 스크럽 → 순회간호사 · 기구가 떨어진 뒤
    icon: me
    before:
    - ''
    - Just put it back quickly.
    - ''
    options:
    - Just put it back quickly.
    - Don't pick it back up onto the sterile area.
    - Maybe wipe it off first.
    answer: Don't pick it back up onto the sterile area.
    notes:
      Don't pick it back up onto the sterile area.: 떨어진 기구를 다시 필드에 올리지 말라는 분명한 지시다.
      Just put it back quickly.: 오염된 기구를 다시 쓰자는 말이다.
      Maybe wipe it off first.: 닦는다고 오염이 사라지지 않는다.
    why: 필드 아래로 떨어진 것은 닦아도 다시 쓰지 않아요. 교체품을 열어요.
    ko: 다시 집어서 멸균 구역 위로 올리지 마세요

## 15. 수술 중 대규모 필드 오염
- persona: Michelle Adams (순회간호사) · mood anxious · 위기에 단호함 · 큰 소리로 명확히 지시한다 · role colleague
- tagline: We have a major field contamination — stop, we need to re-drape and re-gown the whole team now.
- brief: 수술 중 필드 오염을 즉시 알리고 대응하세요.
- goals: ['대규모 필드 오염을 즉시 선언한다', '재드레이프와 재가운을 주도한다']
- keyPhrases: ['We have a major break in the sterile field.', 'Hold the case — we need to re-drape and re-gown.', 'Everyone step back until the field is re-established.']

### 15.0 (keyPhrase) — B와 다른 필드: ko, chunks, distractorsKo
지금:
  en: We have a major break in the sterile field.
  ko: 멸균 필드의 무균 상태가 크게 깨졌어요.
  chunks: We have / a major break / in / the sterile field / .
  goal: 1 · tag: 상황 선언 · icon: siren
  why: We have a major break는 사건을 큰 소리로 선언하는 말이라, 팀 전체가 하던 일을 멈추고 주목하게 해요.
  distractorsKo: ['멸균 필드에 큰 물기가 번졌어요.', '무균이 깨진 곳 위의 물품은 오염으로 봐요.']
  blank: break ← ['delay', 'change', 'shift', 'break']
  decoy: a fire drill
    decoy@0: a fire drill a major break in the sterile field.
    decoy@1: We have a fire drill in the sterile field.
    decoy@2: We have a major break a fire drill the sterile field.
    decoy@3: We have a major break in a fire drill.
검토 B가 본 옛 값:
  en: We have a major break in the sterile field.
  ko: 멸균 필드에 큰 붕괴가 생겼어요.
  chunks: We have / a major break / in the sterile / field / .
  goal: 1 · tag: 상황 선언 · icon: siren
  why: We have a major break는 사건을 큰 소리로 선언하는 말이라, 팀 전체가 하던 일을 멈추고 주목하게 해요.
  distractorsKo: ['멸균 필드에 큰 물기가 번졌어요.', '깨진 필드 위 물품은 오염으로 봐요.']
  blank: break ← ['delay', 'change', 'shift', 'break']
  decoy: a fire drill

### 15.3 — B와 다른 필드: ko, why
지금:
  en: This is a major break, so we stop right now.
  ko: 무균이 크게 깨졌으니 지금 바로 멈춥니다.
  chunks: This is / a major break, / so we stop / right now / .
  goal: 1 · tag: 중단 근거 · icon: siren
  why: so we stop right now로 이유(무균이 크게 깨짐)에서 결론(즉시 중단)으로 곧장 이어, 망설임 없이 멈춘다는 기준을 보여 줘요.
  distractorsKo: ['멈추는 동안에도 마취는 유지됩니다.', '이런 일은 팀 전체가 나눠서 대응합니다.']
  blank: break ← ['delay', 'rush', 'break', 'change']
  decoy: so we smile
    decoy@0: so we smile a major break, so we stop right now.
    decoy@1: This is so we smile so we stop right now.
    decoy@2: This is a major break, so we smile right now.
    decoy@3: This is a major break, so we stop so we smile.
검토 B가 본 옛 값:
  en: This is a major break, so we stop right now.
  ko: 이건 큰 붕괴라서 지금 바로 멈춥니다.
  chunks: This is / a major break, / so we stop / right now / .
  goal: 1 · tag: 중단 근거 · icon: siren
  why: so we stop right now로 이유(큰 붕괴)에서 결론(즉시 중단)으로 곧장 이어, 망설임 없이 멈춘다는 기준을 보여 줘요.
  distractorsKo: ['멈추는 동안에도 마취는 유지됩니다.', '이런 일은 팀 전체가 나눠서 대응합니다.']
  blank: break ← ['delay', 'rush', 'break', 'change']
  decoy: so we smile

### 뉘앙스 15·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-major
    - w-break
    - w-sterile
    - w-field
    cue: 수술 중에 멸균되지 않은 물건이 필드 전체를 쓸고 지나갔어요.
    scale:
    - Looks like a small thing.
    - We may have a break.
    - We have a major break.
    answerAt: 2
    why: 필드가 크게 뚫렸다면 작은 일처럼 말하거나 '있을지도 모른다'고 흐리지 말고 분명히 선언해요. 오염 판정은 수술팀 누구든 말할 수 있어요.
    example: We have a major break in the sterile field.
    exKo: 멸균 필드의 무균 상태가 크게 깨졌어요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-major
    - w-break
    - w-sterile
    - w-field
    cue: 수술 중에 멸균되지 않은 물건이 필드 전체를 쓸고 지나갔어요.
    scale:
    - Looks like a small thing.
    - We may have a break.
    - We have a major break.
    answerAt: 2
    why: 필드가 크게 뚫렸다면 작은 일처럼 말하거나 '있을지도 모른다'고 흐리지 말고 분명히 선언해요. 오염 판정은 수술팀 누구든 말할 수 있어요.
    example: We have a major break in the sterile field.
    exKo: 멸균 필드에 큰 붕괴가 생겼어요.

### order 15 — B와 다름
지금:
  ko 필드 대규모 오염 4문장 순서 · why 무균이 크게 깨졌다고 선언하고, 그래서 케이스를 멈추게 한 뒤, 다시 드레이프하는 동안 모두 물러서게 하고, 물러서면 재가운을 이끌어요.
  - We have a major break in the sterile field. | 멸균 필드의 무균 상태가 크게 깨졌어요 | 선언
  - So hold the case — we need to re-drape and re-gown. | 그러니 케이스를 멈추세요, 재드레이프와 재가운이 필요해요 | 중단
  - While we re-drape, everyone step back from the field. | 다시 드레이프하는 동안 모두 필드에서 물러서세요 | 물러서기
  - Once you've stepped back, I'll lead the re-gowning. | 다들 물러서면 제가 재가운을 이끌게요 | 역할
검토 B가 본 옛 order:
  ko 필드 대규모 오염 4문장 순서 · why 큰 붕괴를 선언하고, 그래서 케이스를 멈추게 한 뒤, 다시 드레이프하는 동안 모두 물러서게 하고, 물러서면 재가운을 이끌어요.
  - We have a major break in the sterile field. | 멸균 필드에 큰 붕괴가 생겼어요 | 선언
  - So hold the case — we need to re-drape and re-gown. | 그러니 케이스를 멈추세요, 재드레이프와 재가운이 필요해요 | 중단
  - While we re-drape, everyone step back from the field. | 다시 드레이프하는 동안 모두 필드에서 물러서세요 | 물러서기
  - Once you've stepped back, I'll lead the re-gowning. | 다들 물러서면 제가 재가운을 이끌게요 | 역할

## 16. 멸균 지표 실패 확인
- persona: Daniel Ortiz (소독간호사) · mood anxious · 안전을 최우선함 · 단호하게 중단을 알린다 · role colleague
- tagline: The sterilization indicator didn't change — this tray isn't sterile, we have to stop using it.
- brief: 멸균 지표 실패 기구는 즉시 사용을 중단하세요.
- goals: ['멸균 지표 실패를 정확히 판독한다', '실패 기구 사용을 즉시 중단한다']
- keyPhrases: ['The chemical indicator failed to change color.', "This tray can't be considered sterile.", 'Stop using it and pull a verified set.']

### 16.4 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: We'll pull a verified set right away.
  ko: 검증된 세트를 바로 꺼낼게요.
  chunks: We'll pull / a verified set / right away / .
  goal: 2 · tag: 준비 예고 · icon: check
  why: right away를 문장 끝에 붙여 지체 없이 한다는 점을 분명히 하고, verified set은 검증이 끝난 세트라 지표가 실패한 것을 대신해요.
  distractorsKo: ['검증된 세트를 바로 반납할게요.', '검증된 세트가 있나 바로 볼게요.']
  blank: verified ← ['verified', 'heavy', 'crowded', 'narrow']
  decoy: at the front desk
    decoy@0: at the front desk a verified set right away.
    decoy@1: We'll pull at the front desk right away.
    decoy@2: We'll pull a verified set at the front desk.
검토 B가 본 옛 값:
  en: We'll pull a verified set before the next case.
  ko: 다음 케이스 전에 검증된 세트를 꺼낼게요.
  chunks: We'll pull / a verified set / before the next / case / .
  goal: 2 · tag: 준비 예고 · icon: check
  why: before the next case로 다음 수술이 시작되기 전까지 준비를 끝낸다는 시점을 밝혀요.
  distractorsKo: ['다음 케이스 전에 이 세트를 처리실로 보낼게요.', '검증된 세트가 남았는지 확인할게요.']
  blank: next ← ['next', 'last', 'first', 'same']
  decoy: for the next shift

## 17. 오염 후 긴급 재멸균 — seed 바뀜, 전부 실음
- persona: Karen Doyle (순회간호사) · mood anxious · 판단이 빠름 · 선택지를 빠르게 제시한다 · role colleague
- tagline: We need this instrument back fast — can we use immediate-use steam sterilization, or do we open a new set?
- brief: 오염 후 긴급 재멸균 여부를 판단하세요.
- goals: ['긴급 재멸균 가능 여부를 판단한다', '대안을 신속히 마련한다']
- keyPhrases: ['Can we immediate-use steam sterilize this one?', 'How fast can we turn it around?', "If not, let's open a backup set now."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 순회간호사 · anxious · 판단이 빠름 · 선택지를 빠르게 제시한다
  - 옛 tagline: We need this instrument back fast — can we flash-sterilize it, or do we open a new set?

### 17.0 (keyPhrase) — B와 다른 필드: ko, chunks, distractorsKo
지금:
  en: Can we immediate-use steam sterilize this one?
  ko: 이걸 즉시 사용 증기멸균할 수 있을까요?
  chunks: Can we / immediate-use steam sterilize / this one / ?
  goal: 1 · tag: 가능 문의 · icon: lab
  why: Can we...?로 가능한지부터 묻는 질문이라 곧바로 하자는 지시가 아니라 판단을 구하는 말투예요. 가능 여부는 기관 정책과 제조사 설명서를 따라요.
  distractorsKo: ['이걸 즉시 사용 증기멸균할 시간이 있을까요?', '이걸 지금 처리실로 보내도 될까요?']
  blank: sterilize ← ['organize', 'sterilize', 'stabilize', 'deliver']
  decoy: the tray
    decoy@0: the tray immediate-use steam sterilize this one?
    decoy@1: Can we the tray this one?
    decoy@2: Can we immediate-use steam sterilize the tray?
검토 B가 본 옛 값:
  en: Can we immediate-use steam sterilize this one?
  ko: 이걸 즉시멸균 증기로 소독할 수 있을까요?
  chunks: Can we / immediate-use steam / sterilize this one / ?
  goal: 1 · tag: 가능 문의 · icon: lab
  why: Can we...?로 가능한지부터 묻는 질문이라 곧바로 하자는 지시가 아니라 판단을 구하는 말투예요. 가능 여부는 기관 정책과 제조사 설명서를 따라요.
  distractorsKo: ['이걸 즉시멸균 증기로 소독해 본 적 있어요?', '이걸 지금 처리실로 보내도 될까요?']
  blank: sterilize ← ['organize', 'sterilize', 'stabilize', 'deliver']
  decoy: the tray

### 17.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: How fast can we turn it around?
  ko: 얼마나 빨리 돌릴 수 있어요?
  chunks: How fast / can we turn / it around / ?
  goal: 1 · tag: 소요 문의 · icon: calendar
  why: How fast ...?로 걸리는 시간을 묻고, turn it around는 처리해서 다시 쓸 수 있게 돌려받는다는 뜻의 관용구예요.
  distractorsKo: ['얼마나 빨리 가져올 수 있어요?', '얼마나 자주 돌릴 수 있어요?']
  blank: fast ← ['far', 'wide', 'fast', 'high']
  decoy: How far
    decoy@0: How far can we turn it around?
    decoy@1: How fast How far it around?
    decoy@2: How fast can we turn How far?

### 17.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: If not, let's open a backup set now.
  ko: 안 되면 예비 세트를 지금 엽시다.
  chunks: If not, / let's open / a backup set now / .
  goal: 2 · tag: 대안 제안 · icon: redo
  why: If not,으로 앞 질문의 답이 '아니오'일 때를 이어받고, now로 기다리지 않고 바로 연다는 뜻이에요.
  distractorsKo: ['안 되면 예비 세트를 지금 가져옵시다.', '예비 세트도 지표를 봅시다.']
  blank: open ← ['tilt', 'hang', 'drag', 'open']
  decoy: If so,
    decoy@0: If so, let's open a backup set now.
    decoy@1: If not, If so, a backup set now.
    decoy@2: If not, let's open If so,.

### 17.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Immediate-use sterilization works, but it's not our first choice.
  ko: 즉시 사용 멸균도 되지만 첫 선택은 아니에요.
  chunks: Immediate-use sterilization / works, / but it's not / our first choice / .
  goal: 1 · tag: 선택 설명 · icon: lab
  why: A works, but B로 가능은 인정하면서 우선순위는 아니라고 선을 그어요. flash 대신 지금 쓰는 말이고 정식 이름은 immediate-use steam sterilization(IUSS)이며, 쓸 수 있는지는 기관 정책과 제조사 설명서를 따라요.
  distractorsKo: ['즉시 사용 멸균도 되지만 이 기구에는 쓰지 않아요.', '사용 가능 여부는 제조사 설명서에 나와요.']
  blank: choice ← ['choice', 'chance', 'change', 'check']
  decoy: very fast
    decoy@0: very fast works, but it's not our first choice.
    decoy@1: Immediate-use sterilization very fast but it's not our first choice.
    decoy@2: Immediate-use sterilization works, very fast our first choice.
    decoy@3: Immediate-use sterilization works, but it's not very fast.
검토 B가 본 옛 값:
  en: Flash sterilizing works, but it's not our first choice.
  ko: 순간멸균도 되지만 첫 선택은 아니에요.
  chunks: Flash sterilizing works, / but it's not / our first / choice / .
  goal: 1 · tag: 선택 설명 · icon: lab
  why: A works, but B로 가능은 인정하면서 우선순위는 아니라고 선을 그어요. 지금 용어는 IUSS이고 사용 기준은 기관 정책과 제조사 설명서를 따라요.
  distractorsKo: ['순간멸균은 이 기구에는 쓰지 않아요.', '사용 가능 여부는 제조사 설명서에 나와요.']
  blank: choice ← ['choice', 'chance', 'change', 'check']
  decoy: very fast

### 17.4 — B와 다른 필드: 없음
지금:
  en: Let's find a backup set so we don't delay the case.
  ko: 케이스가 늦어지지 않게 예비 세트를 찾읍시다.
  chunks: Let's find / a backup set / so we don't / delay the case / .
  goal: 2 · tag: 대안 마련 · icon: redo
  why: so we don't delay로 목적을 밝혀, 예비 세트를 찾는 이유가 수술 지연을 막는 것임을 알려 줘요.
  distractorsKo: ['지표를 미리 볼 수 있게 예비 세트를 찾읍시다.', '예비 세트가 어디 있는지 재고표를 봅시다.']
  blank: backup ← ['bigger', 'backup', 'noisy', 'heavy']
  decoy: if there's time
    decoy@0: if there's time a backup set so we don't delay the case.
    decoy@1: Let's find if there's time so we don't delay the case.
    decoy@2: Let's find a backup set if there's time delay the case.
    decoy@3: Let's find a backup set so we don't if there's time.

### 뉘앙스 17·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-immediate
    - w-steam
    - w-sterilize
    cue: 필드에서 쓰던 기구가 오염됐는데 지금 꼭 필요해요. 동료에게 어떻게 말할까요?
    scale:
    - Could we maybe use steam or something?
    - Can we immediate-use steam sterilize this one?
    - I'm immediate-use sterilizing it now.
    answerAt: 1
    why: 즉시 사용 증기멸균(IUSS)이 가능한지는 기관 정책과 제조사 사용 설명(IFU)에 따라 정해져요. 막연히 묻지도, 혼자 정해서 하지도 말고 가능한지 분명히 물어요.
    example: Can we immediate-use steam sterilize this one?
    exKo: 이걸 즉시 사용 증기멸균할 수 있을까요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-immediate
    - w-steam
    - w-sterilize
    cue: 필드에서 쓰던 기구가 오염됐는데 지금 꼭 필요해요. 동료에게 어떻게 말할까요?
    scale:
    - Could we maybe use steam or something?
    - Can we immediate-use steam sterilize this one?
    - I'm immediate-use sterilizing it now.
    answerAt: 1
    why: 즉시 사용 증기멸균(IUSS)이 가능한지는 기관 정책과 제조사 사용 설명(IFU)에 따라 정해져요. 막연히 묻지도, 혼자 정해서 하지도 말고 가능한지 분명히 물어요.
    example: Can we immediate-use steam sterilize this one?
    exKo: 이걸 즉시멸균 증기로 소독할 수 있을까요?

### 뉘앙스 17·1 context — B와 같음
지금:
    kind: context
    words:
    - w-backup
    word: backup
    ko: 예비
    scenes:
    - who: 순회간호사 → 스크럽
      icon: me
      en: Let's find a backup set so we don't delay the case.
      ok: true
    - who: 수술 기록
      icon: board
      en: Backup set opened, dropped instrument held for processing per policy.
      ok: true
    - who: 순회간호사 → 스크럽
      icon: me
      en: In the event that the instrument cannot be turned around quickly enough, we would open a backup set in accordance with the case plan.
      ok: false
      fix: If not, let's open a backup set now.
    why: 뜻은 셋 다 '예비'예요. 급한 때에는 안 되면 예비를 열자는 한마디면 충분해요. 길게 풀어 말하면 결정이 늦어져요.

### 뉘앙스 17·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-immediate
    - w-steam
    - w-sterilize
    who: 순회간호사 → 동료 · 기구를 다시 쓰고 싶을 때
    icon: me
    before:
    - ''
    - Can we flash-sterilize this one?
    - ''
    options:
    - I'm going to run it through steam now.
    - Can we flash-sterilize this one?
    - Can we immediate-use steam sterilize this one?
    answer: Can we immediate-use steam sterilize this one?
    notes:
      Can we immediate-use steam sterilize this one?: 지금 쓰는 정식 용어(IUSS)로, 가능한지 묻는 형태라 정책과 사용 설명을 따라 판단하게 한다.
      Can we flash-sterilize this one?: flash sterilization은 예전에 쓰던 말이고 지금은 immediate-use steam sterilization(IUSS)이라고 부른다. 현장에서 아직 들릴 수는 있어도 문서와 정책에는 IUSS로 적는다.
      I'm going to run it through steam now.: 쓸 수 있는지 판단은 기관 정책과 제조사 사용 설명에 따라 정해지는데 혼자 정해서 말하는 것처럼 들린다.
    why: 지금 쓰는 용어는 immediate-use steam sterilization(IUSS)이에요. 가능 여부는 정책과 사용 설명에 따라 정해지니 묻는 형태로 말해요.
    ko: 이걸 즉시 사용 증기멸균할 수 있을까요

### order 17 — B와 다름
지금:
  ko 오염 뒤 긴급 재멸균 4문장 순서 · why 예비 세트가 있는지 먼저 묻고, 그게 즉시 사용 증기멸균보다 첫 선택이라고 밝힌 뒤, 없을 때만 즉시 사용 증기멸균이 되는지 확인하고, 쓰게 되면 이유를 기록해요.
  - Is there a backup set we can open right now? | 지금 열 수 있는 예비 세트가 있어요? | 문의
  - That's our first choice over immediate-use steam. | 즉시 사용 증기멸균보다 그게 첫 선택이에요 | 우선
  - If there isn't one, we'll check whether immediate-use steam is allowed. | 없으면 즉시 사용 증기멸균을 써도 되는지 확인할게요 | 대안
  - If it is, we'll document why we had to use it. | 된다면 왜 써야 했는지 기록할게요 | 기록
검토 B가 본 옛 order:
  ko 오염 뒤 긴급 재멸균 4문장 순서 · why 예비 세트가 있는지 먼저 묻고, 그게 즉시멸균보다 첫 선택이라고 밝힌 뒤, 없을 때만 즉시멸균이 되는지 확인하고, 쓰게 되면 이유를 기록해요.
  - Is there a backup set we can open right now? | 지금 열 수 있는 예비 세트가 있어요? | 문의
  - That's our first choice over immediate-use steam. | 즉시멸균 증기보다 그게 첫 선택이에요 | 우선
  - If there isn't one, we'll check whether immediate-use steam is allowed. | 없으면 즉시멸균 증기를 써도 되는지 확인할게요 | 대안
  - If it is, we'll document why we had to use it. | 된다면 왜 써야 했는지 기록할게요 | 기록

## 18. 참관자 필드 오염
- persona: Patrick Nolan (순회간호사) · mood anxious · 통솔력 있고 단호함 · 단호히 통제하며 조치한다 · role colleague
- tagline: The observer just brushed the field — I need you to step out and I'll manage the exposure.
- brief: 필드를 오염시킨 참관 인원을 통제하세요.
- goals: ['오염 인원을 즉시 통제한다', '노출 부위를 재조치한다']
- keyPhrases: ['The observer contaminated the field.', 'I need you to step back out of the sterile zone.', "We'll assess and re-drape the affected area."]

### 18.1 (keyPhrase) — B와 다른 필드: ko, chunks, decoy
지금:
  en: I need you to step back out of the sterile zone.
  ko: 멸균 영역 밖으로 물러서 주세요.
  chunks: I / need you / to step back / out of the sterile zone / .
  goal: 1 · tag: 퇴거 요청 · icon: lock
  why: I need you to...는 부탁이 아니라 필요한 행동을 분명히 요구하는 말이라, 급한 상황에서 쓰기 좋아요.
  distractorsKo: ['도중에는 출입이 제한돼요.', '참관 자리는 문 쪽에 마련됐어요.']
  blank: zone ← ['door', 'desk', 'hall', 'zone']
  decoy: out of the sterile hallway
    decoy@0: out of the sterile hallway need you to step back out of the sterile zone.
    decoy@1: I out of the sterile hallway to step back out of the sterile zone.
    decoy@2: I need you out of the sterile hallway out of the sterile zone.
    decoy@3: I need you to step back out of the sterile hallway.
검토 B가 본 옛 값:
  en: I need you to step back out of the sterile zone.
  ko: 멸균 구역 밖으로 물러서 주세요.
  chunks: I need you / to step back / out of the sterile / zone / .
  goal: 1 · tag: 퇴거 요청 · icon: lock
  why: I need you to...는 부탁이 아니라 필요한 행동을 분명히 요구하는 말이라, 급한 상황에서 쓰기 좋아요.
  distractorsKo: ['도중에는 출입이 제한돼요.', '참관 자리는 문 쪽에 마련됐어요.']
  blank: zone ← ['door', 'desk', 'hall', 'zone']
  decoy: hallway

### 뉘앙스 18·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-step
    - w-back
    - w-zone
    cue: 견학 온 사람의 소매가 방금 멸균 필드에 닿았어요.
    scale:
    - Please be more careful next time.
    - I need you to step back, please.
    - Get out of this room right now!
    answerAt: 1
    why: 오염이 생겼다면 앞으로 조심하라는 말로는 부족해요. 어디로 물러나야 하는지 분명히 말하고, 소리치지 않아도 같은 효과를 얻어요.
    example: I need you to step back out of the sterile zone.
    exKo: 멸균 영역 밖으로 물러서 주세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-step
    - w-back
    - w-zone
    cue: 견학 온 사람의 소매가 방금 멸균 필드에 닿았어요.
    scale:
    - Please be more careful next time.
    - I need you to step back, please.
    - Get out of this room right now!
    answerAt: 1
    why: 오염이 생겼다면 앞으로 조심하라는 말로는 부족해요. 어디로 물러나야 하는지 분명히 말하고, 소리치지 않아도 같은 효과를 얻어요.
    example: I need you to step back out of the sterile zone.
    exKo: 멸균 구역 밖으로 물러서 주세요.

## 19. 응급 중 무균 유지 압박
- persona: Vanessa Cho (소독간호사) · mood anxious · 압박 속에서도 침착함 · 빠르지만 단호하게 말한다 · role colleague
- tagline: I know we're moving fast, but we can't skip asepsis — give me one second to keep this sterile.
- brief: 응급 상황에서도 무균 원칙을 지켜내세요.
- goals: ['응급 중에도 무균을 사수한다', '팀에 근거를 들어 협조를 구한다']
- keyPhrases: ['Even in an emergency, we protect asepsis.', 'Give me a second to keep this field sterile.', 'Rushing now risks a serious infection later.']

### 19.1 (keyPhrase) — B와 다른 필드: ko, chunks, decoy, distractorsKo
지금:
  en: Give me a second to keep this field sterile.
  ko: 이 필드를 멸균 상태로 지키게 잠깐만 시간을 주세요.
  chunks: Give me / a second / to keep / this field sterile / .
  goal: 1 · tag: 시간 요청 · icon: pushpin
  why: Give me a second는 잠깐 기다려 달라는 관용 표현이고, to keep this field sterile이 기다려야 할 이유를 밝혀요.
  distractorsKo: ['이 스탠드를 멸균 상태로 지키게 잠깐만 시간을 주세요.', '이 필드를 깔끔하게 정돈하게 잠깐만 시간을 주세요.']
  blank: keep ← ['keep', 'wash', 'call', 'find']
  decoy: to count
    decoy@0: to count a second to keep this field sterile.
    decoy@1: Give me to count to keep this field sterile.
    decoy@2: Give me a second to count this field sterile.
    decoy@3: Give me a second to keep to count.
검토 B가 본 옛 값:
  en: Give me a second to keep this field sterile.
  ko: 이 필드를 멸균 상태로 유지할 잠깐만 주세요.
  chunks: Give me / a second / to keep this / field sterile / .
  goal: 1 · tag: 시간 요청 · icon: pushpin
  why: Give me a second는 잠깐 기다려 달라는 관용 표현이고, to keep this field sterile이 기다려야 할 이유를 밝혀요.
  distractorsKo: ['이 스탠드를 멸균 상태로 유지할 잠깐만 주세요.', '이 필드를 깔끔하게 정돈할 잠깐만 주세요.']
  blank: keep ← ['keep', 'wash', 'call', 'find']
  decoy: to count this

### 19.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Rushing now risks a serious infection later.
  ko: 지금 서두르면 나중에 심각한 감염 위험이 있어요.
  chunks: Rushing now / risks / a serious infection / later / .
  goal: 2 · tag: 위험 설명 · icon: siren
  why: Rushing now ... later로 지금과 나중을 맞세워, 서두름의 대가가 뒤늦게 온다는 점을 알려 줘요.
  distractorsKo: ['지금 서두르면 나중에 재수술 위험이 있어요.', '상처 부위 감염은 며칠 늦게 나타날 수 있어요.']
  blank: later ← ['earlier', 'later', 'above', 'inside']
  decoy: Talking now
    decoy@0: Talking now risks a serious infection later.
    decoy@1: Rushing now Talking now a serious infection later.
    decoy@2: Rushing now risks Talking now later.
    decoy@3: Rushing now risks a serious infection Talking now.
검토 B가 본 옛 값:
  en: Rushing now risks a serious infection later.
  ko: 지금 서두르면 나중에 심각한 감염 위험이 있어요.
  chunks: Rushing now / risks a serious / infection later / .
  goal: 2 · tag: 위험 설명 · icon: siren
  why: Rushing now ... later로 지금과 나중을 맞세워, 서두름의 대가가 뒤늦게 온다는 점을 알려 줘요.
  distractorsKo: ['지금 서두르면 나중에 재수술 위험이 있어요.', '상처 부위 감염은 며칠 늦게 나타날 수 있어요.']
  blank: later ← ['earlier', 'later', 'above', 'inside']
  decoy: Talking now

### 19.4 — B와 다른 필드: chunks
지금:
  en: A slower, sterile start is safer than a fast, contaminated one.
  ko: 느리지만 멸균된 시작이 빠르고 오염된 것보다 안전해요.
  chunks: A slower, sterile start / is safer / than / a fast, contaminated one / .
  goal: 1 · tag: 우선순위 · icon: shield
  why: A is safer than B로 두 선택을 직접 견주어, 빠름보다 멸균이 우선이라는 결론을 한 문장으로 보여 줘요.
  distractorsKo: ['느리지만 멸균된 시작이 결국 수술을 더 빨리 끝내요.', '오염이 생기면 처음부터 다시 맞춰야 해서 오래 걸려요.']
  blank: safer ← ['shorter', 'louder', 'tighter', 'safer']
  decoy: a calm, quiet one
    decoy@0: a calm, quiet one is safer than a fast, contaminated one.
    decoy@1: A slower, sterile start a calm, quiet one than a fast, contaminated one.
    decoy@2: A slower, sterile start is safer a calm, quiet one a fast, contaminated one.
    decoy@3: A slower, sterile start is safer than a calm, quiet one.
검토 B가 본 옛 값:
  en: A slower, sterile start is safer than a fast, contaminated one.
  ko: 느리지만 멸균된 시작이 빠르고 오염된 것보다 안전해요.
  chunks: A slower, sterile start / is safer / than a fast, / contaminated one / .
  goal: 1 · tag: 우선순위 · icon: shield
  why: A is safer than B로 두 선택을 직접 견주어, 빠름보다 멸균이 우선이라는 결론을 한 문장으로 보여 줘요.
  distractorsKo: ['느리지만 멸균된 시작이 결국 수술을 더 빨리 끝내요.', '오염이 생기면 처음부터 다시 맞춰야 해서 오래 걸려요.']
  blank: safer ← ['shorter', 'louder', 'tighter', 'safer']
  decoy: a calm, quiet one

### 뉘앙스 19·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-give
    - w-second
    - w-keep
    - w-field
    - w-sterile
    cue: 응급 상황이라 모두 서두르고 있어요. 필드를 멸균으로 지키려면 잠깐 필요해요.
    scale:
    - Give me a second.
    - Give me a few minutes.
    - Give me as long as it takes.
    answerAt: 0
    why: 응급 중에는 무균을 지키되 필요한 시간만 요청해요. 길게 달라고 하면 협조를 얻기 어렵고 응급이 늦어져요.
    example: Give me a second to keep this field sterile.
    exKo: 이 필드를 멸균 상태로 지키게 잠깐만 시간을 주세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-give
    - w-second
    - w-keep
    - w-field
    - w-sterile
    cue: 응급 상황이라 모두 서두르고 있어요. 필드를 멸균으로 지키려면 잠깐 필요해요.
    scale:
    - Give me a second.
    - Give me a few minutes.
    - Give me a long time.
    answerAt: 0
    why: 응급 중에는 무균을 지키되 필요한 시간만 요청해요. 길게 달라고 하면 협조를 얻기 어렵고 응급이 늦어져요.
    example: Give me a second to keep this field sterile.
    exKo: 이 필드를 멸균 상태로 유지할 잠깐만 주세요.

## 20. 오염 은폐 압력 상황
- persona: Robert Fields (외과의) · mood angry · 결과에 예민하고 강압적 · 넘어가자며 압박한다 · role colleague
- tagline: I saw the break in sterility and I have to report it — we can't pretend it didn't happen.
- brief: 오염 사실을 원칙대로 보고하고 은폐 압력에 대응하세요.
- goals: ['오염 사실을 원칙대로 보고한다', '은폐 압력에 굴하지 않는다']
- keyPhrases: ['There was a break in sterility and I have to document it.', 'Patient safety comes before covering this up.', 'We report it and manage the risk transparently.']

### 20.3 — B와 다른 필드: ko, distractorsKo
지금:
  en: I saw the break, so I have to say something.
  ko: 무균이 깨진 걸 봤으니 뭔가 말해야 해요.
  chunks: I saw / the break, / so I have / to say something / .
  goal: 1 · tag: 목격 책임 · icon: speech
  why: I saw ..., so I have to say something은 본 사람이 침묵하지 않는다는 원칙이고, so가 목격에서 의무로 이어요.
  distractorsKo: ['저는 그 순간 가까이서 보았어요.', '깨졌다는 얘기를 들었으니 뭔가 말해야 해요.']
  blank: saw ← ['heard', 'read', 'felt', 'saw']
  decoy: to take a seat
    decoy@0: to take a seat the break, so I have to say something.
    decoy@1: I saw to take a seat so I have to say something.
    decoy@2: I saw the break, to take a seat to say something.
    decoy@3: I saw the break, so I have to take a seat.
검토 B가 본 옛 값:
  en: I saw the break, so I have to say something.
  ko: 그 붕괴를 봤으니 뭔가 말해야 해요.
  chunks: I saw / the break, / so I have / to say something / .
  goal: 1 · tag: 목격 책임 · icon: speech
  why: I saw ..., so I have to say something은 본 사람이 침묵하지 않는다는 원칙이고, so가 목격에서 의무로 이어요.
  distractorsKo: ['저는 그 순간 가까이서 보았어요.', '그 붕괴 얘기를 들었으니 뭔가 말해야 해요.']
  blank: saw ← ['heard', 'read', 'felt', 'saw']
  decoy: to take a seat

### 뉘앙스 20·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-document
    - w-break
    - w-sterility
    cue: 멸균이 깨진 것을 봤는데, 누군가 그냥 넘어가자고 해요.
    scale:
    - Let's keep this quiet.
    - I have to document it.
    - I'll announce it to the whole building.
    answerAt: 1
    why: 무균이 깨졌다면 먼저 바로잡고(다시 덮기·교체), 정해진 절차대로 기록하고 보고해요. 덮자는 말에 동조하지 않되, 건물 전체에 알리듯 크게 키울 필요도 없어요.
    example: There was a break in sterility and I have to document it.
    exKo: 멸균이 깨졌고 그걸 기록해야 해요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-document
    - w-break
    - w-sterility
    cue: 멸균이 깨진 것을 봤는데, 누군가 그냥 넘어가자고 해요.
    scale:
    - Let's keep this quiet.
    - I have to document it.
    - I'll announce it to the whole building.
    answerAt: 1
    why: 무균이 깨졌다면 기록하고 보고해야 해요. 덮자는 말에 동조하지 않되, 건물 전체에 알릴 필요도 없이 정해진 절차대로 기록하고 알려요.
    example: There was a break in sterility and I have to document it.
    exKo: 멸균이 깨졌고 그걸 기록해야 해요.

### 뉘앙스 20·1 context — B와 다름
지금:
    kind: context
    words:
    - w-report
    word: report
    ko: 보고하다
    scenes:
    - who: 스크럽 → 순회간호사
      icon: me
      en: We report it and manage the risk transparently.
      ok: true
    - who: 순회간호사 → 처음 온 학생
      icon: me
      en: Sterility break, so I'll report it per policy.
      ok: false
      fix: Something touched the sterile area, so I need to report it and write it down.
    - who: 수술 기록
      icon: board
      en: Break in sterility reported per policy and documented.
      ok: true
    why: 뜻은 셋 다 '보고하다'예요. 동료와 기록에는 '정책대로 보고'면 충분하지만, 처음 온 학생에게 'sterility break'·'per policy'라고 하면 무슨 일이 있었고 왜 알리는지 몰라요. 학생에게는 무엇이 일어났고 그래서 보고한다고 쉬운 말로 해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-report
    word: report
    ko: 보고하다
    scenes:
    - who: 스크럽 → 순회간호사
      icon: me
      en: We report it and manage the risk transparently.
      ok: true
    - who: 순회간호사 → 스크럽
      icon: me
      en: To report means to inform the appropriate people about an event, which is why I am going to report it right now.
      ok: false
      fix: I'm going to report it per policy.
    - who: 수술 기록
      icon: board
      en: Break in sterility reported per policy and documented.
      ok: true
    why: 뜻은 셋 다 '보고하다'예요. 같은 팀에게는 '정책대로 보고하겠다' 한마디면 충분해요. 보고의 뜻을 설명하면 정작 중요한 결정이 흐려져요.

### order 20 — B와 다름
지금:
  ko 오염 은폐 압력에 대응하는 4문장 순서 · why 본 것을 말해야 한다고 밝히고, 덮으면 환자가 위험하다고 근거를 댄 뒤, 대신 기록하고 보고하며, 그래야 투명하게 관리된다고 말해요.
  - I saw the break, so I have to say something. | 무균이 깨진 걸 봤으니 말해야 해요 | 알림
  - Covering it up would put the patient at risk. | 그걸 덮으면 환자가 위험해져요 | 근거
  - Instead, I'll document it and report it. | 대신 그걸 기록하고 보고할게요 | 기록
  - That way, we manage the risk transparently. | 그래야 위험을 투명하게 관리할 수 있어요 | 보고
검토 B가 본 옛 order:
  ko 오염 은폐 압력에 대응하는 4문장 순서 · why 본 것을 말해야 한다고 밝히고, 덮으면 환자가 위험하다고 근거를 댄 뒤, 대신 기록하고 보고하며, 그래야 투명하게 관리된다고 말해요.
  - I saw the break, so I have to say something. | 그 붕괴를 봤으니 말해야 해요 | 알림
  - Covering it up would put the patient at risk. | 그걸 덮으면 환자가 위험해져요 | 근거
  - Instead, I'll document it and report it. | 대신 그걸 기록하고 보고할게요 | 기록
  - That way, we manage the risk transparently. | 그래야 위험을 투명하게 관리할 수 있어요 | 보고

