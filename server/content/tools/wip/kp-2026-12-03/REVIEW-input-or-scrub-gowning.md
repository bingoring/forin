# or-scrub-gowning — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 92개, 뉘앙스 53문항, order 17장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 9, 11, 12, 14, 15, 16, 17, 19, 20].


## 0. 외과적 손씻기 절차 — seed 바뀜, 전부 실음
- persona: Olivia Brooks (신규 순회간호사) · mood neutral · 배우려는 자세가 뚜렷함 · 단계마다 확인을 구한다 · role colleague
- tagline: I've never seen a full surgical scrub—can you walk me through it?
- brief: surgical scrub 순서를 손끝에서 팔꿈치까지 단계별로 시행하세요.
- goals: ['surgical scrub의 정해진 순서를 지킨다', '손을 팔꿈치보다 높게 유지한다']
- keyPhrases: ['Keep your hands above your elbows the whole time.', 'Scrub each finger, then the palm, then the forearm.', "Don't let the lather run back down onto your hands."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 신규 순회간호사 · neutral · 배우려는 자세가 뚜렷함 · 단계마다 확인을 구한다
  - 옛 tagline: Start at the fingertips and work down to the elbows, one hand at a time.

### 0.0 — B와 다른 필드: 없음
지금:
  en: Start at your fingertips and work down to the elbows.
  ko: 손끝에서 시작해서 팔꿈치까지 내려가며 씻으세요.
  chunks: Start at / your fingertips / and work down / to the elbows / .
  goal: 1 · tag: 순서 안내 · icon: compass
  why: Start at…and work down to…로 시작점과 끝점을 한 문장에 묶어 방향을 알려 줘요. 손끝에서 팔꿈치로 내려가야 오염이 위로 오르지 않아요.
  distractorsKo: ['씻기 전에 팔 윗부분까지 반팔을 걷어 올리세요.', '손끝에서 시작해서 팔꿈치까지 문지르는 시간이 정해져요.']
  blank: fingertips ← ['palms', 'wrists', 'fingertips', 'shoulders']
  decoy: with warm water
    decoy@0: with warm water your fingertips and work down to the elbows.
    decoy@1: Start at with warm water and work down to the elbows.
    decoy@2: Start at your fingertips with warm water to the elbows.
    decoy@3: Start at your fingertips and work down with warm water.

### 0.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Keep your hands above your elbows the whole time.
  ko: 내내 손을 팔꿈치보다 위에 두세요.
  chunks: Keep / your hands / above your elbows / the whole time / .
  goal: 2 · tag: 자세 지시 · icon: shield
  why: Keep A above B는 위치를 유지하라는 지시 틀이에요. the whole time으로 중간에 내리지 말라는 범위까지 정해 줘요.
  distractorsKo: ['내내 손목시계는 풀어 둔 채로 계세요.', '내내 시선은 손끝에 두고 계세요.']
  blank: elbows ← ['shoulders', 'head', 'chin', 'elbows']
  decoy: under the light
    decoy@0: under the light your hands above your elbows the whole time.
    decoy@1: Keep under the light above your elbows the whole time.
    decoy@2: Keep your hands under the light the whole time.
    decoy@3: Keep your hands above your elbows under the light.

### 0.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Scrub each finger, then the palm, then the forearm.
  ko: 손가락 하나하나, 그다음 손바닥, 그다음 아래팔을 문질러 씻으세요.
  chunks: Scrub / each finger, / then the palm, / then the forearm / .
  goal: 1 · tag: 부위 순서 · icon: lab
  why: then을 이어 붙이면 몸의 어느 부위가 먼저인지 순서가 들려요. 지시문은 동사 Scrub으로 바로 시작해요.
  distractorsKo: ['손 씻는 솔과 스펀지는 일회용 포장 그대로 뜯어서 바로 쓰세요.', '손톱 밑은 손톱 청소 도구로 흐르는 물 아래에서 닦으세요.']
  blank: forearm ← ['shoulder', 'forearm', 'nails', 'thumb']
  decoy: then the faucet,
    decoy@0: then the faucet, each finger, then the palm, then the forearm.
    decoy@1: Scrub then the faucet, then the palm, then the forearm.
    decoy@2: Scrub each finger, then the faucet, then the forearm.
    decoy@3: Scrub each finger, then the palm, then the faucet,.

### 0.3 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Don't let the lather run back down onto your hands.
  ko: 거품이 다시 손 쪽으로 흘러내리지 않게 하세요.
  chunks: Don't let / the lather / run back down / onto your hands / .
  goal: 2 · tag: 금지 지시 · icon: shield
  why: Don't let A + 동사원형은 A가 그렇게 되지 않게 막으라는 틀이에요. run back down으로 거품이 돌아오는 방향을 그려 줘요.
  distractorsKo: ['거품이 손 쪽으로 흘러내리면 스크럽을 다시 하세요.', '거품은 솔의 스펀지 면으로 충분히 내요.']
  blank: hands ← ['hands', 'elbows', 'shoulders', 'upper arms']
  decoy: onto your gown
    decoy@0: onto your gown the lather run back down onto your hands.
    decoy@1: Don't let onto your gown run back down onto your hands.
    decoy@2: Don't let the lather onto your gown onto your hands.
    decoy@3: Don't let the lather run back down onto your gown.

### 0.4 — B와 다른 필드: 없음
지금:
  en: We scrub one hand at a time, fingertips first.
  ko: 한 번에 한 손씩, 손끝부터 문질러 씻어요.
  chunks: We scrub / one hand / at a time, / fingertips first / .
  goal: 1 · tag: 방식 설명 · icon: lab
  why: at a time은 한 번에 하나씩이라는 표현이고, fingertips first로 시작 위치를 덧붙여 순서를 분명히 해요.
  distractorsKo: ['한 번에 두 손씩, 손끝부터 문질러 씻어요.', '쓰는 물은 너무 뜨겁지 않게 맞춰 두어요.']
  blank: fingertips ← ['thumbs', 'knuckles', 'wrists', 'fingertips']
  decoy: one brush
    decoy@0: one brush one hand at a time, fingertips first.
    decoy@1: We scrub one brush at a time, fingertips first.
    decoy@2: We scrub one hand one brush fingertips first.
    decoy@3: We scrub one hand at a time, one brush.

### 뉘앙스 0·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-elbow
    - w-above
    - w-keep
    cue: 'New nurse: ''My arms are tired, so I''m letting my hands hang low while I scrub.'''
    scale:
    - Sure, hang them low and rest a bit.
    - Try to hold them a little higher if you can.
    - Please lift your hands above your elbows now.
    answerAt: 2
    why: 손이 팔꿈치보다 낮아지면 팔꿈치 쪽 물이 손으로 흘러내려 씻은 의미가 없어져요. 힘들다고 봐 주거나 '가능하면'이라고 흐리게 말하면 신규 간호사는 그대로 하니, 이유와 함께 분명하게 바로잡아요.
    example: Keep your hands up so the water drains toward your elbows.
    exKo: 물이 팔꿈치 쪽으로 빠지도록 손을 위로 유지하세요.

### 뉘앙스 0·1 context — B와 같음
지금:
    kind: context
    words:
    - w-scrub
    word: scrub
    ko: 문질러 씻다
    scenes:
    - who: 스크럽테크에게
      icon: me
      en: I'm scrubbing for the next case, so I'll be at the sink for a bit.
      ok: true
    - who: 신규 간호사에게
      icon: me
      en: Scrub, gown, glove, step up, you're on this case.
      ok: false
      fix: Start with the scrub at the sink, and I'll talk you through the gown and gloves after.
    - who: 순회간호사에게
      icon: me
      en: I'll scrub in as soon as the room is ready, so please let me know.
      ok: true
    why: 뜻은 셋 다 '손을 문질러 씻다'예요. 숙련된 동료끼리는 단계를 줄여 말해도 통하지만, 신규 간호사에게 단계만 나열하면 어디서 무엇을 하는지 놓쳐요. 첫 단계부터 하나씩 안내해요.

### 뉘앙스 0·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-fingertip
    - w-elbow
    - w-work
    who: 간호사 → 신규 간호사 · 손씻기 순서를 물을 때
    icon: me
    before:
    - ''
    - Wash it in whatever order feels natural to you.
    - ''
    options:
    - Fingers first, then down toward the elbow, one hand at a time.
    - Wash it in whatever order feels natural to you.
    - Do the forearms first, then come back and finish the fingers.
    answer: Fingers first, then down toward the elbow, one hand at a time.
    notes:
      Fingers first, then down toward the elbow, one hand at a time.: 손끝에서 시작해 팔꿈치 쪽으로 가면 물과 거품이 늘 아래쪽으로 흘러서 씻은 곳을 다시 적시지 않는다. 한 손씩이라 빠뜨리지 않는다.
      Wash it in whatever order feels natural to you.: 순서가 정해져 있는 절차라 마음대로 하라고 하면 빠뜨리는 곳이 생긴다.
      Do the forearms first, then come back and finish the fingers.: 아래팔의 물과 거품이 손으로 흘러내려 손을 다시 오염시킬 수 있다.
    why: 손씻기는 손끝에서 팔꿈치 쪽으로 가는 정해진 순서가 있어요. 신규 간호사가 물을 때는 마음대로 하라고 하지 말고 순서를 그대로 알려 줘요.
    ko: 손가락부터 시작해서 팔꿈치 쪽으로 내려가요, 한 번에 한 손씩
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-fingertip
    - w-elbow
    - w-work
    who: 간호사 → 신규 간호사 · 손씻기 순서를 물을 때
    icon: me
    before:
    - ''
    - Wash it in whatever order feels natural to you.
    - ''
    options:
    - Fingers first, then up toward the elbow, one hand at a time.
    - Wash it in whatever order feels natural to you.
    - Do the forearms first, then come back and finish the fingers.
    answer: Fingers first, then up toward the elbow, one hand at a time.
    notes:
      Fingers first, then up toward the elbow, one hand at a time.: 손끝에서 시작해 팔꿈치 쪽으로 가면 물과 거품이 늘 아래쪽으로 흘러서 씻은 곳을 다시 적시지 않는다. 한 손씩이라 빠뜨리지 않는다.
      Wash it in whatever order feels natural to you.: 순서가 정해져 있는 절차라 마음대로 하라고 하면 빠뜨리는 곳이 생긴다.
      Do the forearms first, then come back and finish the fingers.: 아래팔의 물과 거품이 손으로 흘러내려 손을 다시 오염시킬 수 있다.
    why: 손씻기는 손끝에서 팔꿈치 쪽으로 가는 정해진 순서가 있어요. 신규 간호사가 물을 때는 마음대로 하라고 하지 말고 순서를 그대로 알려 줘요.
    ko: 손가락부터 시작해서 팔꿈치 쪽으로 올라가요, 한 번에 한 손씩

### order 0 — B와 같음
지금:
  ko 외과적 손씻기 4문장 순서 · why 손끝에서 팔꿈치로 시작하고, 그 손을 헹구고, 다른 손도 같은 방식으로 한 뒤, 두 손이 끝나면 물을 잠가요.
  - Start at your fingertips and work down to the elbows. | 손끝에서 시작해서 팔꿈치까지 내려가며 씻으세요 | 시작
  - Rinse that hand, fingertips first, and keep it up. | 그 손을 손끝부터 헹구고 위로 들고 계세요 | 헹굼
  - Do the other hand the same way. | 다른 손도 같은 방식으로 하세요 | 반대 손
  - When both hands are rinsed, turn the water off with your elbow. | 두 손을 헹구면 팔꿈치로 물을 잠그세요 | 마무리

## 1. 무균 가운 착용 — seed 바뀜, 전부 실음
- persona: Ethan Cole (스크럽테크) · mood neutral · 침착하고 협조적 · 동작을 하나씩 확인받는다 · role colleague
- tagline: I'm scrubbed and dry—can you help me into my gown?
- brief: 순회간호사로서 스크럽 동료가 가운을 무균으로 입도록 도우세요.
- goals: ['가운의 안쪽만 잡도록 안내한다', '뒤를 묶어 앞쪽 무균을 지킨다']
- keyPhrases: ['Hold the gown by the inside shoulder seams only.', 'Slide your arms in but stop at the cuffs.', "I'll tie the back so you stay sterile in front."]
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline, brief, goals
  - 옛 persona: 순회간호사 · neutral · 침착하고 협조적 · 동작을 미리 안내한다
  - 옛 tagline: Let me open the gown for you so you only touch the inside.
  - 옛 brief: 순회간호사의 도움을 받아 가운을 무균으로 착용하세요.
  - 옛 goals: ['가운의 안쪽만 만져 무균을 유지한다', '순회간호사와 역할을 나눠 착용한다']

### 1.0 — B와 다른 필드: 없음
지금:
  en: Let me open the gown for you so you only touch the inside.
  ko: 안쪽만 만지도록 제가 가운을 열어 드릴게요.
  chunks: Let me open / the gown for you / so you only touch / the inside / .
  goal: 2 · tag: 가운 개봉 · icon: shield
  why: so you only touch the inside로 내가 여는 이유를 밝혀요. 여는 사람은 포장 바깥만 만지고, 입는 사람은 가운 안쪽만 잡아요.
  distractorsKo: ['안쪽만 만지도록 제가 드레이프를 열어 드릴게요.', '가운 꾸러미가 젖거나 찢어졌는지 볼게요.']
  blank: gown ← ['gown', 'gloves', 'towel', 'pack']
  decoy: the drape for you
    decoy@0: the drape for you the gown for you so you only touch the inside.
    decoy@1: Let me open the drape for you so you only touch the inside.
    decoy@2: Let me open the gown for you the drape for you the inside.
    decoy@3: Let me open the gown for you so you only touch the drape for you.

### 1.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Hold the gown by the inside shoulder seams only.
  ko: 가운은 안쪽 어깨 솔기만 잡으세요.
  chunks: Hold the gown / by / the inside shoulder seams / only / .
  goal: 1 · tag: 잡는 법 · icon: shield
  why: by the inside shoulder seams only처럼 only를 끝에 두면 잡아도 되는 곳이 한 군데뿐이라는 점이 남아요.
  distractorsKo: ['가운은 물기 없는 손으로 집어 드세요.', '가운은 접힌 채로 안쪽이 위를 봐요.']
  blank: shoulder ← ['sleeve', 'side', 'shoulder', 'waist']
  decoy: the sleeve
    decoy@0: the sleeve by the inside shoulder seams only.
    decoy@1: Hold the gown the sleeve the inside shoulder seams only.
    decoy@2: Hold the gown by the sleeve only.
    decoy@3: Hold the gown by the inside shoulder seams the sleeve.
검토 B가 본 옛 값:
  en: Hold the gown by the inside shoulder seams only.
  ko: 가운은 안쪽 어깨 솔기만 잡으세요.
  chunks: Hold the gown / by the inside / shoulder seams / only / .
  goal: 1 · tag: 잡는 법 · icon: shield
  why: by the inside shoulder seams only처럼 only를 끝에 두면 잡아도 되는 곳이 한 군데뿐이라는 점이 남아요.
  distractorsKo: ['가운은 물기 없는 손으로 집어 드세요.', '가운은 접힌 채로 안쪽이 위를 봐요.']
  blank: shoulder ← ['sleeve', 'side', 'shoulder', 'waist']
  decoy: by the sleeve

### 1.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Slide your arms in but stop at the cuffs.
  ko: 팔을 밀어 넣되 소맷부리에서 멈추세요.
  chunks: Slide / your arms in / but stop / at the cuffs / .
  goal: 1 · tag: 멈출 곳 · icon: run
  why: Slide…but stop at…은 어디까지 하고 멈출지를 정해 줘요. 소맷부리에서 멈추면 손이 소매 끝 밖으로 나오지 않아요.
  distractorsKo: ['팔을 밀어 넣되 팔꿈치에서 멈추세요.', '팔을 밀어 넣으면 소맷부리가 손목에 닿아요.']
  blank: cuffs ← ['collar', 'cuffs', 'belt', 'hem']
  decoy: at the elbows
    decoy@0: at the elbows your arms in but stop at the cuffs.
    decoy@1: Slide at the elbows but stop at the cuffs.
    decoy@2: Slide your arms in at the elbows at the cuffs.
    decoy@3: Slide your arms in but stop at the elbows.

### 1.3 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll tie the back so you stay sterile in front.
  ko: 앞쪽은 멸균 상태를 유지하도록 제가 뒤를 묶을게요.
  chunks: I'll tie / the back / so you stay sterile / in front / .
  goal: 2 · tag: 역할 분담 · icon: handshake2
  why: I'll tie…so you stay sterile은 내가 묶는 이유가 입는 사람의 멸균 유지라는 것을 알려 줘요.
  distractorsKo: ['앞쪽은 멸균 상태를 유지하도록 제가 옆을 묶을게요.', '앞쪽은 멸균 상태를 유지하도록 제가 끈을 챙길게요.']
  blank: back ← ['mask', 'back', 'sleeve', 'cap']
  decoy: the front
    decoy@0: the front the back so you stay sterile in front.
    decoy@1: I'll tie the front so you stay sterile in front.
    decoy@2: I'll tie the back the front in front.
    decoy@3: I'll tie the back so you stay sterile the front.

### 1.4 — B와 다른 필드: 없음
지금:
  en: I've got the back, you keep your hands inside.
  ko: 뒤는 제가 맡을 테니 손은 안쪽에 두세요.
  chunks: I've got / the back, / you keep / your hands inside / .
  goal: 2 · tag: 손 위치 · icon: handshake2
  why: I've got A, you keep B로 각자 맡을 곳을 나눠 말해요. 손을 안쪽에 두라는 지시가 입는 사람의 몫이에요.
  distractorsKo: ['뒤를 묶고 이어서 목 끈도 매 드릴게요.', '뒤는 제가 맡을 테니 팔은 앞으로 뻗어 두세요.']
  blank: inside ← ['outside', 'forward', 'inside', 'apart']
  decoy: your gloves outside
    decoy@0: your gloves outside the back, you keep your hands inside.
    decoy@1: I've got your gloves outside you keep your hands inside.
    decoy@2: I've got the back, your gloves outside your hands inside.
    decoy@3: I've got the back, you keep your gloves outside.

### 뉘앙스 1·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-touch
    - w-gown
    - w-sterile
    cue: 'Colleague: ''Oops, I grabbed the outer front of the gown when I lifted it out of the pack.'''
    scale:
    - That's okay, the gown looks fine, so keep going.
    - That side is outer, so I'll open a new gown.
    - You ruined it, now we're all in trouble.
    answerAt: 1
    why: 가운의 겉면은 멸균 필드에 닿는 면이라, 손으로 만지면 그 가운은 더 쓸 수 없어요. 괜찮다고 넘기지도, 사람을 탓하지도 않고 담담하게 새 가운을 열어 줘요.
    example: If the outer side was touched, I'll open a new gown for you.
    exKo: 겉면을 만지셨다면 새 가운을 열어 드릴게요.

### 뉘앙스 1·1 context — B와 같음
지금:
    kind: context
    words:
    - w-gown
    word: gown
    ko: 가운
    scenes:
    - who: 수술 기록
      icon: board
      en: Gown on, all good, nothing weird to report.
      ok: false
      fix: Sterile gown donned with circulator assistance, no breaks noted.
    - who: 신규 간호사에게
      icon: me
      en: This is a sterile gown, so we only touch the inside of it.
      ok: true
    - who: 스크럽테크에게
      icon: me
      en: Your gown is on the back table, so tell me when you want me to tie it.
      ok: true
    why: 뜻은 셋 다 '멸균 가운'이에요. 말로 할 때는 편하게 해도 되지만, 기록에는 무엇을 했고 무균이 지켜졌는지를 정해진 말로 남겨요. '아무 문제 없음' 같은 가벼운 표현은 기록으로 쓸 수 없어요.

### 뉘앙스 1·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-hold
    - w-inside
    - w-shoulder
    who: 간호사 → 신규 간호사 · 가운을 어디서 잡는지 물을 때
    icon: me
    before:
    - ''
    - Grab it anywhere you like, the front part is fine.
    - ''
    options:
    - Grab it anywhere you like, the front part is fine.
    - Pinch the outer cuff so it doesn't flop open on you.
    - Take it by the inside, near the neck and shoulders.
    answer: Take it by the inside, near the neck and shoulders.
    notes:
      Take it by the inside, near the neck and shoulders.: 안쪽 목과 어깨 쪽은 몸에 닿는 면이라 만져도 멸균 겉면이 오염되지 않는다.
      Grab it anywhere you like, the front part is fine.: 앞면은 멸균 필드에 닿는 겉면이라 손으로 잡으면 오염된다.
      Pinch the outer cuff so it doesn't flop open on you.: 소맷부리 겉면도 멸균 면이라 맨손으로 잡을 수 없다.
    why: 아직 장갑을 끼기 전이라 맨손이 닿아도 되는 곳은 가운 안쪽뿐이에요. 겉면은 멸균 필드에 닿는 면이라 잡지 않아요.
    ko: 안쪽, 목과 어깨 쪽을 잡으세요

### order 1 — B와 같음
지금:
  ko 무균 가운 착용 4문장 순서 · why 가운을 열어 주겠다고 하고, 안쪽 솔기를 잡게 하고, 팔을 넣되 소맷부리에서 멈추게 한 뒤, 뒤를 묶겠다고 해요.
  - Let me open the gown for you so you only touch the inside. | 안쪽만 만지도록 가운을 열어 드릴게요 | 개봉
  - Hold it by the inside shoulder seams only. | 안쪽 어깨 솔기만 잡으세요 | 잡기
  - Slide your arms in, but stop at the cuffs. | 팔을 밀어 넣되 소맷부리에서 멈추세요 | 입기
  - I'll tie the back so you stay sterile in front. | 앞쪽 멸균이 유지되도록 뒤를 묶을게요 | 묶기

## 2. 폐쇄식 장갑 착용 — seed 바뀜, 전부 실음
- persona: Sophia Reyes (신규 스크럽테크) · mood neutral · 꼼꼼하고 차분함 · 단계마다 묻는다 · role colleague
- tagline: This is my first time closed gloving—can you talk me through it?
- brief: 신규 동료가 closed gloving으로 장갑을 끼도록 단계마다 안내하세요.
- goals: ['손이 소매 밖으로 나오지 않게 안내한다', 'closed gloving 순서를 정확히 짚어 준다']
- keyPhrases: ["Keep your fingers inside the cuff, don't push through yet.", 'Grab the glove through the gown sleeve.', 'Now work your hand into the glove and unroll the cuff.']
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline, brief, goals
  - 옛 persona: 스크럽테크 · neutral · 꼼꼼하고 차분함 · 손 위치를 짚어준다
  - 옛 tagline: Keep your hands inside the cuffs and I'll guide the closed-glove technique.
  - 옛 brief: 소매 안에 손을 둔 채 closed gloving 기법으로 장갑을 착용하세요.
  - 옛 goals: ['손이 소매 밖으로 나오지 않게 한다', 'closed gloving 순서를 정확히 따른다']

### 2.0 — B와 다른 필드: chunks
지금:
  en: I'll guide you through the closed-glove technique.
  ko: 폐쇄식 장갑 착용법을 안내해 드릴게요.
  chunks: I'll guide you / through / the closed-glove technique / .
  goal: 2 · tag: 안내 예고 · icon: handshake2
  why: I'll guide you through…로 내가 옆에서 단계를 안내하겠다고 미리 말해 처음 하는 사람의 부담을 덜어요.
  distractorsKo: ['개방식 장갑 착용법을 안내해 드릴게요.', '폐쇄식 장갑은 소매 안에서 손가락을 움직여 껴요.']
  blank: closed-glove ← ['open-glove', 'double-glove', 'sterile-glove', 'closed-glove']
  decoy: to the glove table
    decoy@0: to the glove table through the closed-glove technique.
    decoy@1: I'll guide you to the glove table the closed-glove technique.
    decoy@2: I'll guide you through to the glove table.
검토 B가 본 옛 값:
  en: I'll guide you through the closed-glove technique.
  ko: 폐쇄식 장갑 착용법을 안내해 드릴게요.
  chunks: I'll guide you / through the closed-glove / technique / .
  goal: 2 · tag: 안내 예고 · icon: handshake2
  why: I'll guide you through…로 내가 옆에서 단계를 안내하겠다고 미리 말해 처음 하는 사람의 부담을 덜어요.
  distractorsKo: ['개방식 장갑 착용법을 안내해 드릴게요.', '폐쇄식 장갑은 소매 안에서 손가락을 움직여 껴요.']
  blank: closed-glove ← ['open-glove', 'double-glove', 'sterile-glove', 'closed-glove']
  decoy: to the glove table

### 2.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Keep your fingers inside the cuff, don't push through yet.
  ko: 손가락은 소맷부리 안에 두고 아직 밀어내지 마세요.
  chunks: Keep your fingers / inside the cuff, / don't push through / yet / .
  goal: 1 · tag: 손 위치 · icon: shield
  why: Keep…inside the cuff는 손가락을 소맷부리 안에 두라는 지시고, don't push through yet으로 아직 하지 말 일을 짚어 줘요.
  distractorsKo: ['손가락은 소맷부리 안에 두고 아직 아무것도 잡지 마세요.', '소맷부리는 신축성 있는 천으로 돼 있어요.']
  blank: fingers ← ['fingers', 'wrists', 'palms', 'knuckles']
  decoy: under the glove
    decoy@0: under the glove inside the cuff, don't push through yet.
    decoy@1: Keep your fingers under the glove don't push through yet.
    decoy@2: Keep your fingers inside the cuff, under the glove yet.
    decoy@3: Keep your fingers inside the cuff, don't push through under the glove.

### 2.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Grab the glove through the gown sleeve.
  ko: 가운 소매 너머로 장갑을 잡으세요.
  chunks: Grab the glove / through / the gown sleeve / .
  goal: 2 · tag: 잡는 법 · icon: pushpin
  why: Grab A through B는 B 너머로 A를 잡는다는 틀이에요. 손이 소매 밖으로 나오지 않은 채 장갑을 잡는 폐쇄식의 핵심이에요.
  distractorsKo: ['가운 소매 너머로 수건을 잡으세요.', '가운 소매를 손바닥이 위로 오게 돌리세요.']
  blank: glove ← ['pack', 'glove', 'tray', 'drape']
  decoy: the drape
    decoy@0: the drape through the gown sleeve.
    decoy@1: Grab the glove the drape the gown sleeve.
    decoy@2: Grab the glove through the drape.
검토 B가 본 옛 값:
  en: Grab the glove through the gown sleeve.
  ko: 가운 소매 너머로 장갑을 잡으세요.
  chunks: Grab the glove / through the gown / sleeve / .
  goal: 2 · tag: 잡는 법 · icon: pushpin
  why: Grab A through B는 B 너머로 A를 잡는다는 틀이에요. 손이 소매 밖으로 나오지 않은 채 장갑을 잡는 폐쇄식의 핵심이에요.
  distractorsKo: ['가운 소매 너머로 수건을 잡으세요.', '가운 소매를 손바닥이 위로 오게 돌리세요.']
  blank: glove ← ['pack', 'glove', 'tray', 'drape']
  decoy: through the drape

### 2.3 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Now work your hand into the glove and unroll the cuff.
  ko: 이제 손을 장갑 안으로 넣고 소맷부리를 펼치세요.
  chunks: Now work your hand / into the glove / and unroll / the cuff / .
  goal: 2 · tag: 착용 단계 · icon: redo
  why: Now로 앞 단계가 끝난 뒤의 다음 단계라는 걸 알려요. work A into B는 손을 천천히 밀어 넣는 동작이에요.
  distractorsKo: ['장갑 소맷부리를 소매 위로 뒤집어 씌우세요.', '장갑을 낀 두 손은 허리 위 몸 앞에 두세요.']
  blank: unroll ← ['unroll', 'fold', 'pinch', 'twist']
  decoy: and fold the cuff
    decoy@0: and fold the cuff into the glove and unroll the cuff.
    decoy@1: Now work your hand and fold the cuff and unroll the cuff.
    decoy@2: Now work your hand into the glove and fold the cuff the cuff.
    decoy@3: Now work your hand into the glove and unroll and fold the cuff.

### 2.4 — B와 다른 필드: 없음
지금:
  en: Don't let your fingers show outside the cuff.
  ko: 손가락이 소맷부리 밖으로 보이지 않게 하세요.
  chunks: Don't let / your fingers show / outside the cuff / .
  goal: 1 · tag: 금지 지시 · icon: shield
  why: Don't let A + 동사원형으로 막아야 할 상태를 말해요. outside the cuff가 손이 나가면 안 되는 경계예요.
  distractorsKo: ['손가락이 소맷부리 끝에 닿지도 않게 하세요.', '소맷부리가 장갑에 덮였는지 확인할게요.']
  blank: outside ← ['inside', 'under', 'behind', 'outside']
  decoy: beyond the sleeve
    decoy@0: beyond the sleeve your fingers show outside the cuff.
    decoy@1: Don't let beyond the sleeve outside the cuff.
    decoy@2: Don't let your fingers show beyond the sleeve.

### 뉘앙스 2·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-keep
    - w-inside
    - w-cuff
    cue: 'Colleague, fingers still inside the cuff, glove lying flat on the sleeve: ''Like this, right?'''
    scale:
    - Yes, that's right, keep them there.
    - Almost, but check them once more.
    - No, stop and start the whole thing over.
    answerAt: 0
    why: 손가락이 소맷부리 안에 있고 장갑이 제자리에 놓였다면 맞게 하고 있는 거예요. 잘하는 사람에게 확인만 시키거나 다시 하라고 하면 오히려 헷갈리니, 맞다고 분명히 말해 줘요.
    example: Good, your fingers are still inside the cuff, so keep them there.
    exKo: 좋아요, 손가락이 아직 소맷부리 안에 있으니 그대로 두세요.

### 뉘앙스 2·1 context — B와 같음
지금:
    kind: context
    words:
    - w-glove
    word: glove
    ko: 장갑
    scenes:
    - who: 순회간호사에게
      icon: me
      en: Could you open a pair of sterile gloves for the closed technique?
      ok: true
    - who: 스크럽테크에게
      icon: me
      en: Gloves are on the back table when you're ready to start.
      ok: true
    - who: 신규 간호사에게
      icon: me
      en: 'Glove: cuff-in, thumb-to-thumb, push through, unroll, done.'
      ok: false
      fix: Keep your fingers in the sleeve, line the glove up with your hand, then push through and unroll the cuff.
    why: 뜻은 셋 다 '멸균 장갑'이에요. 숙련자끼리는 필요한 것만 짧게 요청해도 통하지만, 처음 하는 신규 간호사에게 단계를 암호처럼 이어 붙이면 어디서 무엇을 하는지 몰라요. 한 단계씩 문장으로 안내해요.

### 뉘앙스 2·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-grab
    - w-sleeve
    - w-glove
    who: 간호사 → 신규 간호사 · 첫 장갑을 끼운 뒤
    icon: me
    before:
    - ''
    - Now use your bare fingers to pick up the second glove from the cuff.
    - ''
    options:
    - Now use your bare fingers to pick up the second glove from the cuff.
    - Now pick up the second glove through the other sleeve, like the first.
    - Now rest your bare hand on the table edge and reach over for the glove.
    answer: Now pick up the second glove through the other sleeve, like the first.
    notes:
      Now pick up the second glove through the other sleeve, like the first.: 폐쇄식은 두 번째 장갑도 소매 너머로 잡아야 맨손이 장갑에 닿지 않는다.
      Now use your bare fingers to pick up the second glove from the cuff.: 맨손으로 장갑을 잡으면 폐쇄식이 아니고 장갑 겉면이 오염된다.
      Now rest your bare hand on the table edge and reach over for the glove.: 테이블 가장자리는 멸균이 아니라 그 손이 오염된다.
    why: 폐쇄식은 첫 장갑을 낀 뒤에도 두 번째 장갑을 소매 너머로 잡아요. 맨손이 장갑 겉면에 닿는 순간 폐쇄식의 의미가 없어져요.
    ko: 이제 두 번째 장갑도 처음처럼 소매 너머로 잡으세요

### order 2 — B와 같음
지금:
  ko 폐쇄식 장갑 4문장 순서 · why 손가락을 소맷부리 안에 두게 하고, 그 상태로 소매 너머 장갑을 잡게 하고, 장갑 소맷부리를 소매 위로 뒤집어 씌운 뒤, 손을 장갑 안으로 넣게 해요.
  - Keep your fingers inside the cuff for now. | 지금은 손가락을 소맷부리 안에 두세요 | 준비
  - With them still inside, grab the glove through the gown sleeve. | 손가락을 안에 둔 채 가운 소매 너머로 장갑을 잡으세요 | 잡기
  - Holding it there, flip the glove cuff over your sleeve. | 그대로 잡고 장갑 소맷부리를 소매 위로 뒤집어 씌우세요 | 뒤집기
  - With the cuff flipped, work your hand into the glove. | 소맷부리를 씌웠으면 손을 장갑 안으로 넣으세요 | 착용

## 3. 손 무균 건조 — seed 바뀜, 전부 실음
- persona: Grace Park (신규 스크럽테크) · mood neutral · 원칙에 충실함 · 방법을 하나씩 묻는다 · role colleague
- tagline: How do I dry off without contaminating my hands?
- brief: 동료가 무균 수건으로 손끝에서 팔꿈치 방향으로 말리도록 안내하세요.
- goals: ['손끝에서 팔꿈치 방향으로만 말리게 한다', '수건 한 면당 한 손만 쓰게 한다']
- keyPhrases: ["Blot, don't rub, and always move toward the elbow.", 'Use one side of the towel per hand.', 'Drop the towel once you reach the elbow.']
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline, brief, goals
  - 옛 persona: 선임 스크럽테크 · neutral · 원칙에 충실함 · 방향을 강조한다
  - 옛 tagline: Blot from fingertips to elbow and toss the towel before it doubles back.
  - 옛 brief: 무균 수건으로 손끝에서 팔꿈치 방향으로 눌러 건조하세요.
  - 옛 goals: ['손끝에서 팔꿈치 방향으로만 건조한다', '수건 한 면당 한 손만 사용한다']

### 3.0 — B와 다른 필드: 없음
지금:
  en: Blot from fingertips to elbow and toss the towel before it doubles back.
  ko: 손끝에서 팔꿈치까지 눌러 닦고, 수건이 되돌아 닿기 전에 버리세요.
  chunks: Blot from fingertips / to elbow / and toss the towel / before it doubles back / .
  goal: 1 · tag: 수건 사용 · icon: lab
  why: before it doubles back의 before가 시간 한계를 정해요. 수건이 팔꿈치에서 손 쪽으로 되돌아오면 말린 쪽이 다시 오염돼요.
  distractorsKo: ['손끝에서 팔꿈치까지 눌러 닦고, 수건은 다른 손으로 옮겨 쥐세요.', '수건은 펼쳐 둔 가운 위에서 집어 몸에 닿지 않게 펼쳐 드세요.']
  blank: towel ← ['sponge', 'soap', 'towel', 'brush']
  decoy: with the sponge
    decoy@0: with the sponge to elbow and toss the towel before it doubles back.
    decoy@1: Blot from fingertips with the sponge and toss the towel before it doubles back.
    decoy@2: Blot from fingertips to elbow with the sponge before it doubles back.
    decoy@3: Blot from fingertips to elbow and toss the towel with the sponge.

### 3.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Blot, don't rub, and always move toward the elbow.
  ko: 문지르지 말고 눌러 닦으며, 항상 팔꿈치 쪽으로 움직이세요.
  chunks: Blot, / don't rub, / and always move / toward the elbow / .
  goal: 1 · tag: 방향 지시 · icon: compass
  why: Blot, don't rub처럼 하지 말 것을 한 번 더 말하면 동작이 선명해져요. toward the elbow로 움직이는 방향을 정해요.
  distractorsKo: ['무균 수건은 말리는 용도로만 쓰고 다른 곳은 닦지 마세요.', '받은 수건의 한쪽 끝을 첫 손 손끝에 대고 시작하세요.']
  blank: rub ← ['press', 'tap', 'rub', 'squeeze']
  decoy: toward the sink
    decoy@0: toward the sink don't rub, and always move toward the elbow.
    decoy@1: Blot, toward the sink and always move toward the elbow.
    decoy@2: Blot, don't rub, toward the sink toward the elbow.
    decoy@3: Blot, don't rub, and always move toward the sink.

### 3.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Use one side of the towel per hand.
  ko: 수건 한 면당 한 손만 쓰세요.
  chunks: Use one side / of the towel / per hand / .
  goal: 2 · tag: 면 나누기 · icon: redo
  why: Use A per B는 B마다 A를 하나씩 쓰라는 틀이에요. 한 면을 한 손에만 쓰면 한쪽 손의 세균이 다른 손으로 옮지 않아요.
  distractorsKo: ['수건 한 장당 한 사람만 쓰세요.', '수건은 새 걸로 한 장 써요.']
  blank: side ← ['corner', 'side', 'fold', 'edge']
  decoy: per person
    decoy@0: per person of the towel per hand.
    decoy@1: Use one side per person per hand.
    decoy@2: Use one side of the towel per person.

### 3.3 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Drop the towel once you reach the elbow.
  ko: 팔꿈치까지 도달하면 수건을 떨어뜨리세요.
  chunks: Drop the towel / once you reach / the elbow / .
  goal: 2 · tag: 마무리 시점 · icon: check
  why: Drop A once B는 B가 되는 순간 A를 하라는 틀이에요. 팔꿈치에 닿으면 수건 사용을 끝내라는 뜻이에요.
  distractorsKo: ['수건을 떨어뜨리면 다시 줍지 말고 두세요.', '다 말린 수건은 몸 쪽으로 가져오지 마세요.']
  blank: elbow ← ['forearm', 'wrist', 'palm', 'elbow']
  decoy: your sleeve
    decoy@0: your sleeve once you reach the elbow.
    decoy@1: Drop the towel your sleeve the elbow.
    decoy@2: Drop the towel once you reach your sleeve.

### 3.4 — B와 다른 필드: 없음
지금:
  en: Move from fingertips down to the elbow, never back up.
  ko: 손끝에서 팔꿈치 쪽으로만 움직이고, 절대 다시 위로 올리지 마세요.
  chunks: Move from fingertips / down to the elbow, / never / back up / .
  goal: 1 · tag: 방향 지시 · icon: compass
  why: never back up은 다시 위로 올라가는 동작을 막는 말이에요. 말린 쪽이 아래에서 위로 돌아오면 팔꿈치의 물기와 세균이 손 쪽으로 옮겨요.
  distractorsKo: ['손끝에서 팔꿈치 쪽으로만 움직이고, 수건이 옷에 닿지 않게 하세요.', '수건은 몸에서 떨어뜨려 한 손으로 잡고 다른 손을 말리세요.']
  blank: fingertips ← ['fingertips', 'palms', 'forearm', 'knuckles']
  decoy: toward the wrist
    decoy@0: toward the wrist down to the elbow, never back up.
    decoy@1: Move from fingertips toward the wrist never back up.
    decoy@2: Move from fingertips down to the elbow, toward the wrist back up.
    decoy@3: Move from fingertips down to the elbow, never toward the wrist.

### 뉘앙스 3·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-blot
    - w-rub
    - w-elbow
    cue: 'Colleague: ''My hands are still wet, can I rub them hard to get them dry fast?'''
    scale:
    - Just blot, fingertips to elbow.
    - Rub lightly, back and forth, to speed it up.
    - Rub hard, back and forth, until they're dry.
    answerAt: 0
    why: 수건이 팔꿈치에서 손 쪽으로 되돌아오면 씻은 곳이 다시 오염돼요. 빨리 말리고 싶어도 손끝에서 팔꿈치 쪽으로만 가요.
    example: Blot each hand dry, working from the fingertips toward the elbow.
    exKo: 각 손을 손끝에서 팔꿈치 쪽으로 눌러 닦아 말리세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-blot
    - w-rub
    - w-elbow
    cue: 'Colleague: ''My hands are still wet, can I rub them hard to get them dry fast?'''
    scale:
    - Just blot, fingertips to elbow.
    - Rub lightly, back and forth, to speed it up.
    - Rub hard, back and forth, until they're dry.
    answerAt: 0
    why: 문지르면 피부가 자극을 받고, 수건이 팔꿈치에서 손 쪽으로 되돌아오면 씻은 곳이 다시 오염돼요. 빨리 말리고 싶어도 눌러 닦으며 손끝에서 팔꿈치 쪽으로만 가요.
    example: Blot each hand dry, working from the fingertips toward the elbow.
    exKo: 각 손을 손끝에서 팔꿈치 쪽으로 눌러 닦아 말리세요.

### 뉘앙스 3·1 context — B와 다름
지금:
    kind: context
    words:
    - w-towel
    word: towel
    ko: 수건
    scenes:
    - who: 신규 간호사에게
      icon: me
      en: The towel is sterile, so lift it straight up from the pack and step back before you dry.
      ok: true
    - who: 스크럽테크에게
      icon: me
      en: I'm drying off with the sterile towel now, then I'll gown.
      ok: true
    - who: 순회간호사에게
      icon: me
      en: The towel has to stay sterile, so please open it without touching the inside and hold it away from your body.
      ok: false
      fix: Could you open a sterile towel for me at sink 2?
    why: 뜻은 셋 다 '멸균 수건'이에요. 신규에게는 어떻게 집는지부터 알려 주는 게 맞지만, 매번 수건을 열어 주는 순회간호사에게 수건을 다루는 법을 하나하나 늘어놓으면 어색해요. 필요한 것만 짧게 부탁해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-towel
    word: towel
    ko: 수건
    scenes:
    - who: 신규 간호사에게
      icon: me
      en: The towel is sterile, so lift it straight up from the pack and step back before you dry.
      ok: true
    - who: 스크럽테크에게
      icon: me
      en: I'm drying off with the sterile towel now, then I'll gown.
      ok: true
    - who: 순회간호사에게
      icon: me
      en: A towel is a sterile cloth for drying hands, so I'll explain how it stays sterile.
      ok: false
      fix: Could you open a sterile towel for me at sink 2?
    why: 뜻은 셋 다 '멸균 수건'이에요. 신규에게는 어떻게 집는지부터 알려 주는 게 맞지만, 매번 수건을 열어 주는 순회간호사에게 수건의 정의와 이유를 늘어놓으면 어색해요. 필요한 것만 짧게 부탁해요.

### 뉘앙스 3·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-fingertip
    - w-elbow
    - w-toward
    who: 간호사 → 신규 간호사 · 손을 말리는 방향
    icon: me
    before:
    - ''
    - Dry from the elbow back down to the fingertips.
    - ''
    options:
    - Dry from the elbow back down to the fingertips.
    - Dry from the fingertips toward the elbow.
    - Dry your fingers and your elbow at the same time.
    answer: Dry from the fingertips toward the elbow.
    notes:
      Dry from the fingertips toward the elbow.: 가장 깨끗한 손끝에서 시작해 팔꿈치 쪽으로 가야 오염이 손으로 되돌아오지 않는다.
      Dry from the elbow back down to the fingertips.: 팔꿈치 쪽의 물과 오염이 씻은 손끝으로 옮겨 온다.
      Dry your fingers and your elbow at the same time.: 수건 한 면을 양쪽에 같이 쓰게 돼 방향도 한 손씩이라는 원칙도 지킬 수 없다.
    why: 말리는 방향은 늘 깨끗한 쪽에서 덜 깨끗한 쪽으로예요. 손끝에서 팔꿈치 쪽으로만 가고, 되돌아오지 않아요.
    ko: 손끝에서 팔꿈치 쪽으로 닦으세요

### order 3 — B와 같음
지금:
  ko 손 무균 건조 4문장 순서 · why 수건으로 첫 손을 말리고, 다른 면으로 둘째 손을 시작하고, 팔꿈치 방향으로만 움직이며, 둘째 팔꿈치까지 마르면 수건을 버려요.
  - Grab the sterile towel and blot your first hand dry. | 무균 수건으로 첫 손을 눌러 말리세요 | 첫 손
  - Switch to the other side of the towel for the second hand. | 둘째 손은 수건의 다른 면을 쓰세요 | 둘째 손
  - With that second side, blot toward the elbow, never back up. | 그 다른 면으로 팔꿈치 쪽으로만 닦고 다시 올라가지 마세요 | 방향
  - Drop the towel once the second elbow is dry. | 둘째 팔꿈치가 마르면 수건을 버리세요 | 버리기

## 4. 손톱·장신구 제거 — seed 바뀜, 전부 실음
- persona: Chloe Nguyen (신규 간호사) · mood neutral · 성실하고 조심스러움 · 규정을 되묻는다 · role colleague
- tagline: Do I really have to take my ring off before I scrub?
- brief: 착용 전 손톱과 장신구를 제거해 무균 준비를 하세요.
- goals: ['반지·시계·손톱 장식을 모두 제거한다', '손톱 길이와 상태를 규정에 맞춘다']
- keyPhrases: ['Take off your ring and watch before scrubbing.', 'Nails need to be short with no polish or gel.', 'Nothing on your hands past the wrist.']
- 바뀐 seed 필드: tagline
  - 옛 persona: 신규 간호사 · neutral · 성실하고 조심스러움 · 규정을 되묻는다
  - 옛 tagline: Rings, watch, and polish all come off before you touch the sink.

### 4.0 — B와 다른 필드: 없음
지금:
  en: Rings, watch, and polish all come off before you touch the sink.
  ko: 반지, 시계, 매니큐어는 싱크대를 만지기 전에 다 빼세요.
  chunks: Rings, watch, / and polish / all come off / before you touch / the sink / .
  goal: 1 · tag: 제거 목록 · icon: pushpin
  why: all come off before…는 모두 빼는 시점을 말해요. 나열한 물건(반지·시계·매니큐어)이 손씻기 앞의 준비 목록이에요.
  distractorsKo: ['장신구는 사물함에 넣어 두고 열쇠를 꼭 챙기세요.', '싱크대에 가기 전에 모자와 마스크를 다 쓰세요.']
  blank: watch ← ['pager', 'watch', 'scarf', 'shoes']
  decoy: or a pager
    decoy@0: or a pager and polish all come off before you touch the sink.
    decoy@1: Rings, watch, or a pager all come off before you touch the sink.
    decoy@2: Rings, watch, and polish or a pager before you touch the sink.
    decoy@3: Rings, watch, and polish all come off or a pager the sink.
    decoy@4: Rings, watch, and polish all come off before you touch or a pager.

### 4.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Take off your ring and watch before scrubbing.
  ko: 손 씻기 전에 반지와 시계를 빼세요.
  chunks: Take off / your ring and watch / before scrubbing / .
  goal: 1 · tag: 시점 지시 · icon: calendar
  why: before scrubbing으로 손씻기보다 앞서 할 일이라는 순서를 알려요. 반지와 시계를 먼저 빼야 그 아래 피부까지 씻을 수 있어요.
  distractorsKo: ['손 씻기 전에 이름표와 펜을 빼세요.', '손 씻은 뒤에는 반지를 다시 끼지 마세요.']
  blank: ring ← ['ring', 'lanyard', 'glasses', 'badge']
  decoy: your jacket and badge
    decoy@0: your jacket and badge your ring and watch before scrubbing.
    decoy@1: Take off your jacket and badge before scrubbing.
    decoy@2: Take off your ring and watch your jacket and badge.

### 4.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Nails need to be short with no polish or gel.
  ko: 손톱은 짧아야 하고 매니큐어나 젤도 없어야 해요.
  chunks: Nails need to be / short / with no polish / or gel / .
  goal: 2 · tag: 손톱 기준 · icon: check
  why: Nails need to be…with no…는 손톱이 갖출 조건과 없어야 할 것을 한 문장에 담아요.
  distractorsKo: ['손톱은 짧아야 하고 인조 손톱도 없어야 해요.', '손톱 밑은 스크럽 솔의 손톱 쪽으로 씻어요.']
  blank: short ← ['round', 'wide', 'dark', 'short']
  decoy: with no cuts
    decoy@0: with no cuts short with no polish or gel.
    decoy@1: Nails need to be with no cuts with no polish or gel.
    decoy@2: Nails need to be short with no cuts or gel.
    decoy@3: Nails need to be short with no polish with no cuts.

### 4.3 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Nothing on your hands past the wrist.
  ko: 손부터 손목 너머까지 아무것도 없어야 해요.
  chunks: Nothing / on your hands / past the wrist / .
  goal: 2 · tag: 범위 설명 · icon: shield
  why: Nothing on…past the wrist로 아무것도 없어야 하는 범위를 정해요. 시계 같은 물건이 손목에 남으면 그 아래 피부를 씻기 어려워요.
  distractorsKo: ['손부터 손목 너머까지 물기가 없어야 해요.', '손부터 손목 너머까지 정해진 소독 비누만 써요.']
  blank: wrist ← ['elbow', 'knuckle', 'wrist', 'palm']
  decoy: before the sink
    decoy@0: before the sink on your hands past the wrist.
    decoy@1: Nothing before the sink past the wrist.
    decoy@2: Nothing on your hands before the sink.
검토 B가 본 옛 값:
  en: Nothing on your hands past the wrist.
  ko: 손목 위쪽으로는 아무것도 없어야 해요.
  chunks: Nothing / on your hands / past the wrist / .
  goal: 2 · tag: 범위 설명 · icon: shield
  why: Nothing on…past the wrist로 아무것도 없어야 하는 범위를 정해요. 시계 같은 물건이 손목에 남으면 그 아래 피부를 씻기 어려워요.
  distractorsKo: ['손목 위쪽으로는 물기가 없어야 해요.', '손에는 정해진 소독 비누와 솔만 써요.']
  blank: wrist ← ['elbow', 'knuckle', 'wrist', 'palm']
  decoy: before the sink

### 4.4 — B와 다른 필드: 없음
지금:
  en: Please take off your ring before you come to the sink.
  ko: 싱크대로 오기 전에 반지를 빼 주세요.
  chunks: Please take off / your ring / before you come / to the sink / .
  goal: 1 · tag: 정중한 요청 · icon: handshake2
  why: Please로 시작하면 동료에게도 부드러운 요청이 돼요. before you come to the sink로 반지를 빼야 할 때를 정해요.
  distractorsKo: ['싱크대로 오기 전에 손톱을 보여 주세요.', '싱크대로 오기 전에 모자를 써 주세요.']
  blank: sink ← ['sink', 'desk', 'door', 'locker']
  decoy: to the cart
    decoy@0: to the cart your ring before you come to the sink.
    decoy@1: Please take off to the cart before you come to the sink.
    decoy@2: Please take off your ring to the cart to the sink.
    decoy@3: Please take off your ring before you come to the cart.

### 뉘앙스 4·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-ring
    - w-off
    - w-scrub
    cue: 'Colleague at the locker: ''It''s just a plain band, can I leave it on and wear a glove over it?'''
    scale:
    - Leave it on and cover it with a glove.
    - Slide it up your finger, out of the way.
    - Take it off before the scrub starts.
    answerAt: 2
    why: 반지는 틈과 홈에 세균이 남고 장갑을 찢을 수 있어서, 단순한 반지여도 스크럽 전에 빼는 게 원칙이에요. 장갑으로 덮거나 손가락 위로 밀어 올리는 타협은 하지 않고, 기관 정책대로 완전히 뺀다고 분명히 말해요.
    example: Plain or not, the ring has to come off before you scrub.
    exKo: 단순한 반지여도 스크럽 전에는 빼야 해요.

### 뉘앙스 4·1 context — B와 다름
지금:
    kind: context
    words:
    - w-ring
    word: ring
    ko: 반지
    scenes:
    - who: 스크럽테크에게
      icon: me
      en: Rings stay in the locker bin until after the case.
      ok: true
    - who: 신규 간호사에게
      icon: me
      en: Any ring is a bioburden risk, so remove it first.
      ok: false
      fix: Please take your ring off before you come close to the sink.
    - who: 수술 기록
      icon: board
      en: Ring and watch removed before surgical scrub.
      ok: true
    why: 뜻은 셋 다 '반지를 빼다'예요. 숙련된 동료나 기록에서는 짧게 말하면 되지만, 아직 용어가 낯선 신규 간호사에게 '생물학적 부담' 같은 말로 지시하면 와닿지 않아요. 같은 이유를 쉬운 말로 풀어 줘요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-ring
    word: ring
    ko: 반지
    scenes:
    - who: 스크럽테크에게
      icon: me
      en: Rings stay in the locker bin until after the case.
      ok: true
    - who: 이송 직원에게
      icon: me
      en: Any ring is a bioburden risk, so remove it first.
      ok: false
      fix: Please take your ring off before you come close to the sink.
    - who: 수술 기록
      icon: board
      en: Ring and watch removed before surgical scrub.
      ok: true
    why: 뜻은 셋 다 '반지를 빼다'예요. 숙련된 동료나 기록에서는 짧게 말하면 되지만, 수술실 용어를 모르는 이송 직원에게 '생물학적 부담' 같은 말로 지시하면 와닿지 않아요. 같은 이유를 쉬운 말로 풀어 줘요.

### 뉘앙스 4·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-ring
    - w-off
    - w-scrub
    who: 간호사 → 동료 · 탈의실에서 스크럽 전
    icon: me
    before:
    - ''
    - Plain rings can stay on, since they don't have stones.
    - ''
    options:
    - Rings come off before the scrub, plain or not.
    - Plain rings can stay on, since they don't have stones.
    - Rings can stay on as long as they fit nice and tight.
    answer: Rings come off before the scrub, plain or not.
    notes:
      Rings come off before the scrub, plain or not.: 단순한 반지도 틈에 세균이 남고 장갑을 찢을 수 있어 스크럽 전에 뺀다.
      Plain rings can stay on, since they don't have stones.: 보석이 없어도 반지 아래에는 세균이 남는다.
      Rings can stay on as long as they fit nice and tight.: 꽉 끼는 반지는 오히려 반지 밑 피부를 씻기 어렵게 만든다.
    why: 반지가 단순한지, 꽉 끼는지는 기준이 아니에요. 장신구는 스크럽 전에 모두 빼는 게 원칙이에요.
    ko: 반지는 단순한 것이어도 스크럽 전에 빼요

### order 4 — B와 다름
지금:
  ko 손톱·장신구 제거 4문장 순서 · why 반지와 시계를 빼고, 반지를 뺀 상태로 손톱을 확인하고, 두 확인 뒤에 손목 너머까지 살피고, 싱크대로 가서 손씻기를 시작해요.
  - Take off your ring and watch before you leave the locker area. | 사물함 구역을 떠나기 전에 반지와 시계를 빼세요 | 제거
  - With the ring off, check that your nails are short with no polish or gel. | 반지를 뺀 상태로 손톱이 짧고 매니큐어나 젤이 없는지 보세요 | 손톱
  - After both checks, make sure nothing is left past the wrist. | 두 확인이 끝나면 손목 너머까지 남은 게 없는지 보세요 | 점검
  - Then walk to the sink and start your scrub. | 그다음 싱크대로 가서 손씻기를 시작하세요 | 시작
검토 B가 본 옛 order:
  ko 손톱·장신구 제거 4문장 순서 · why 반지와 시계를 빼고, 반지를 뺀 상태로 손톱을 확인하고, 두 확인 뒤에 손목 위쪽을 살피고, 싱크대로 가서 손씻기를 시작해요.
  - Take off your ring and watch before you leave the locker area. | 사물함 구역을 떠나기 전에 반지와 시계를 빼세요 | 제거
  - With the ring off, check that your nails are short with no polish or gel. | 반지를 뺀 상태로 손톱이 짧고 매니큐어나 젤이 없는지 보세요 | 손톱
  - After both checks, make sure nothing is left past the wrist. | 두 확인이 끝나면 손목 위쪽에 남은 게 없는지 보세요 | 점검
  - Then walk to the sink and start your scrub. | 그다음 싱크대로 가서 손씻기를 시작하세요 | 시작

## 5. 두 번째 착용자 보조 — seed 바뀜, 전부 실음
- persona: Mason Ford (스크럽테크) · mood neutral · 손발이 잘 맞음 · 장갑을 벌려 잡고 기다린다 · role colleague
- tagline: I'm already gowned and gloved—hold your hand out and I'll glove you.
- brief: 이미 무균인 동료에게 개방식으로 장갑을 끼워 달라고 하고 무균을 지키며 받으세요.
- goals: ['장갑을 끼워 주는 동료에게 순서를 짚어 준다', '맨손이 동료의 멸균 장갑에 닿지 않게 한다']
- keyPhrases: ['Hold the glove open with your fingers under the cuff.', "I'll drop my hand straight in, don't touch my skin.", 'Now stretch the cuff over my gown sleeve.']
- 바뀐 seed 필드: persona.speakingStyle, tagline, brief, goals
  - 옛 persona: 스크럽테크 · neutral · 손발이 잘 맞음 · 동작을 리드한다
  - 옛 tagline: You're already sterile, so open-glove me while I keep my hands out.
  - 옛 brief: 이미 무균인 동료가 두 번째 착용자에게 개방식 장갑을 끼워 주도록 보조하세요.
  - 옛 goals: ['개방식 장갑을 무균으로 끼워 준다', '착용자의 피부와 접촉하지 않는다']

### 5.0 — B와 다른 필드: 없음
지금:
  en: You're already sterile, so open-glove me while I keep my hands out.
  ko: 이미 멸균 상태시니, 제가 손을 밖에 두는 동안 개방식으로 장갑을 끼워 주세요.
  chunks: You're already sterile, / so open-glove me / while I keep / my hands out / .
  goal: 1 · tag: 도움 요청 · icon: handshake2
  why: You're already sterile이라고 이유를 먼저 밝히고 so로 요청을 이어요. 멸균 상태인 사람만 두 번째 착용자의 장갑을 만질 수 있어요.
  distractorsKo: ['이미 멸균 상태시니, 겉 장갑 상자는 순회간호사가 대신 열어 줄 거예요.', '이미 멸균 상태시니, 장갑 포장 안쪽에서 제 장갑을 꺼내 주세요.']
  blank: while ← ['until', 'while', 'unless', 'before']
  decoy: so check my glove size
    decoy@0: so check my glove size so open-glove me while I keep my hands out.
    decoy@1: You're already sterile, so check my glove size while I keep my hands out.
    decoy@2: You're already sterile, so open-glove me so check my glove size my hands out.
    decoy@3: You're already sterile, so open-glove me while I keep so check my glove size.

### 5.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Hold the glove open with your fingers under the cuff.
  ko: 손가락을 소맷부리 아래에 두고 장갑을 벌려 잡아 주세요.
  chunks: Hold / the glove open / with your fingers / under the cuff / .
  goal: 1 · tag: 손 위치 · icon: pushpin
  why: Hold A open은 A를 벌려 잡는다는 표현이에요. with your fingers under the cuff로 손이 닿아도 되는 곳을 정해 줘요.
  distractorsKo: ['장갑은 소맷부리 위로 잘 덮이는 걸로 골라 주세요.', '벌려 잡은 장갑에 제가 손을 아래로 곧장 넣을게요.']
  blank: open ← ['closed', 'flat', 'open', 'folded']
  decoy: by the sleeve
    decoy@0: by the sleeve the glove open with your fingers under the cuff.
    decoy@1: Hold by the sleeve with your fingers under the cuff.
    decoy@2: Hold the glove open by the sleeve under the cuff.
    decoy@3: Hold the glove open with your fingers by the sleeve.

### 5.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll drop my hand straight in, don't touch my skin.
  ko: 손을 곧바로 넣을 테니 제 피부는 만지지 마세요.
  chunks: I'll drop my hand / straight in, / don't touch / my skin / .
  goal: 2 · tag: 금지 지시 · icon: shield
  why: I'll…, don't…처럼 내가 할 일과 상대가 하지 말 일을 한 문장에 나란히 말해요. 서로 닿으면 안 되는 것을 미리 정해 줘요.
  distractorsKo: ['손을 곧바로 넣을 테니 제 소매도 만지지 마세요.', '손을 곧바로 넣을 테니 벌린 채로 움직이지 마세요.']
  blank: skin ← ['cuff', 'stool', 'tray', 'skin']
  decoy: right here
    decoy@0: right here straight in, don't touch my skin.
    decoy@1: I'll drop my hand right here don't touch my skin.
    decoy@2: I'll drop my hand straight in, right here my skin.
    decoy@3: I'll drop my hand straight in, don't touch right here.

### 5.3 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Now stretch the cuff over my gown sleeve.
  ko: 이제 소맷부리를 제 가운 소매 위로 늘려 주세요.
  chunks: Now stretch / the cuff / over my gown sleeve / .
  goal: 1 · tag: 착용 단계 · icon: redo
  why: Now로 앞 단계 뒤의 다음 단계라는 걸 알려요. stretch A over B는 B를 덮도록 A를 늘리는 동작이에요.
  distractorsKo: ['이제 손가락 쪽을 제 손가락에 맞춰 주세요.', '이제 왼쪽도 같은 방법으로 끼워 주세요.']
  blank: sleeve ← ['collar', 'pocket', 'hem', 'sleeve']
  decoy: under my gown sleeve
    decoy@0: under my gown sleeve the cuff over my gown sleeve.
    decoy@1: Now stretch under my gown sleeve over my gown sleeve.
    decoy@2: Now stretch the cuff under my gown sleeve.
검토 B가 본 옛 값:
  en: Now stretch the cuff over my gown sleeve.
  ko: 이제 소맷부리를 제 가운 소매 위로 늘려 주세요.
  chunks: Now stretch / the cuff / over my gown / sleeve / .
  goal: 1 · tag: 착용 단계 · icon: redo
  why: Now로 앞 단계 뒤의 다음 단계라는 걸 알려요. stretch A over B는 B를 덮도록 A를 늘리는 동작이에요.
  distractorsKo: ['이제 손가락 쪽을 제 손가락에 맞춰 주세요.', '이제 왼쪽도 같은 방법으로 끼워 주세요.']
  blank: sleeve ← ['collar', 'pocket', 'hem', 'sleeve']
  decoy: under my gown

### 5.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: I'll keep my hands out so I don't touch your gloves.
  ko: 손을 앞으로 내밀고 있을 테니 장갑에는 닿지 않게 할게요.
  chunks: I'll keep / my hands out / so I don't touch / your gloves / .
  goal: 2 · tag: 상호 약속 · icon: handshake2
  why: so I don't touch…로 내 행동의 목적을 밝혀 상대가 안심하게 해요. 맨손이 상대의 멸균 장갑에 닿지 않게 하는 것이 이 장면의 규칙이에요.
  distractorsKo: ['손을 앞으로 내밀고 있을 테니 가운에는 닿지 않게 할게요.', '손을 앞으로 내밀고 있을 테니 팔에는 닿지 않게 할게요.']
  blank: hands ← ['elbows', 'hands', 'sleeves', 'pockets']
  decoy: so we both stay dry
    decoy@0: so we both stay dry my hands out so I don't touch your gloves.
    decoy@1: I'll keep so we both stay dry so I don't touch your gloves.
    decoy@2: I'll keep my hands out so we both stay dry your gloves.
    decoy@3: I'll keep my hands out so I don't touch so we both stay dry.
검토 B가 본 옛 값:
  en: I'll keep my hands out so I don't touch your skin.
  ko: 제가 손을 밖에 둘 테니 당신 피부를 만지지 않을게요.
  chunks: I'll keep / my hands out / so I don't touch / your skin / .
  goal: 2 · tag: 상호 약속 · icon: handshake2
  why: so I don't touch…로 내 행동의 목적을 밝혀 상대가 안심하게 해요. 두 사람이 서로 닿지 않는 것이 이 장면의 규칙이에요.
  distractorsKo: ['제가 손을 밖에 둘 테니 당신은 손끝만 보세요.', '제가 손을 밖에 둘 테니 가운에도 닿지 않을게요.']
  blank: hands ← ['elbows', 'hands', 'sleeves', 'pockets']
  decoy: so we both stay dry

### 뉘앙스 5·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-straight
    - w-touch
    - w-hold
    cue: Your colleague, already gloved, holds the glove open for your bare hand.
    scale:
    - Let me steady my hand on your fingers first.
    - I'll go straight in, clear of your fingers.
    - I won't put my hand near the glove at all.
    answerAt: 1
    why: 장갑을 들어 주는 동료는 이미 멸균이고 내 손은 맨손이라서, 서로 닿으면 안 돼요. 손가락에 기대면 오염되고, 아예 다가가지 않으면 장갑을 낄 수 없어요. 닿지 않게 곧바로 넣겠다고 말해요.
    example: Hold it open and I'll slide my hand straight in without touching you.
    exKo: 벌려 잡고 계세요, 닿지 않게 곧바로 손을 넣을게요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-straight
    - w-touch
    - w-hold
    cue: 'Second person, gowned but not gloved: ''I''m about to put my hand in, should I steady myself on your fingers?'''
    scale:
    - Sure, steady yourself on my fingers if needed.
    - Stay clear of my fingers and go straight in.
    - Don't put your hand near the glove at all.
    answerAt: 1
    why: 장갑을 들어 주는 사람은 이미 멸균이고 받는 사람의 맨손은 아니라서, 서로 닿으면 안 돼요. 손가락에 기대도 된다고 하면 오염되고, 아예 가까이 오지 말라고 하면 장갑을 낄 수 없어요. 닿지 않게 곧바로 넣으라고 말해요.
    example: Hold it open and I'll slide my hand straight in without touching you.
    exKo: 벌려 잡고 계세요, 닿지 않게 곧바로 손을 넣을게요.

### 뉘앙스 5·1 context — B와 같음
지금:
    kind: context
    words:
    - w-cuff
    word: cuff
    ko: 소맷부리
    scenes:
    - who: 신규 간호사에게
      icon: me
      en: Evert the cuff over my gown sleeve without epidermal contact.
      ok: false
      fix: Fold the cuff back over the edge of my gown sleeve, and don't touch my skin.
    - who: 이미 멸균인 동료에게
      icon: me
      en: Keep your fingers under the cuff and hold it open for me.
      ok: true
    - who: 수술 기록
      icon: board
      en: Second gown wearer gloved by open-assisted technique, cuff over sleeve.
      ok: true
    why: 뜻은 셋 다 '장갑의 소맷부리'예요. 숙련자끼리는 기록처럼 간결하게 말해도 되지만, 신규 간호사에게 '상피 접촉' 같은 어려운 말로 지시하면 손이 헷갈려요. 어디를 어떻게 접는지 쉬운 말로 풀어 줘요.

### 뉘앙스 5·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-stretch
    - w-cuff
    - w-skin
    who: 간호사 → 장갑을 끼워 주는 동료 · 소맷부리를 올릴 때
    icon: me
    before:
    - ''
    - Pull the cuff up fast, a little skin contact is no problem.
    - ''
    options:
    - Pull the cuff up fast, a little skin contact is no problem.
    - Let go of the glove as soon as my fingers are in.
    - Stretch the cuff over my sleeve without touching my skin.
    answer: Stretch the cuff over my sleeve without touching my skin.
    notes:
      Stretch the cuff over my sleeve without touching my skin.: 멸균 장갑 겉면이 맨피부에 닿으면 오염되니, 소매 위로만 올리고 피부는 피한다.
      Pull the cuff up fast, a little skin contact is no problem.: 장갑 겉면이 피부에 닿으면 조금이어도 오염된다.
      Let go of the glove as soon as my fingers are in.: 손이 완전히 들어가기 전에 놓으면 장갑이 처지고 겉면이 닿을 수 있다.
    why: 끼워 주는 사람의 장갑 낀 손과 받는 사람의 맨피부는 닿지 않게 해요. 서둘러 올리다 닿는 일이 생기지 않게 천천히 소매 위로 올려요.
    ko: 제 피부에 닿지 않게 소맷부리를 소매 위로 올려 주세요

### order 5 — B와 같음
지금:
  ko 두 번째 착용자 보조 4문장 순서 · why 이미 멸균인 동료에게 개방식으로 끼워 달라고 하고, 장갑을 벌려 잡게 하고, 손을 넣을 테니 피부를 만지지 말라고 한 뒤, 소맷부리를 가운 소매 위로 늘리게 해요.
  - You're already sterile, so please open-glove me. | 이미 멸균 상태시니 개방식으로 장갑을 끼워 주세요 | 요청
  - Hold the glove open with your fingers under the cuff. | 소맷부리 아래 손가락으로 장갑을 벌려 잡아 주세요 | 벌리기
  - I'll drop my hand in, so don't touch my skin. | 손을 넣을 테니 제 피부는 만지지 마세요 | 넣기
  - Now stretch the cuff over my gown sleeve. | 이제 소맷부리를 제 가운 소매 위로 늘려 주세요 | 마무리

## 6. 장갑 천공 발견 — seed 바뀜, 전부 실음
- persona: Ava Bennett (순회간호사) · mood neutral · 침착하게 돕는다 · 필요한 것을 묻는다 · role colleague
- tagline: You stopped—is something wrong with your glove?
- brief: 착용 중 장갑 손상을 발견하면 즉시 교체하도록 대응하세요.
- goals: ['손상된 장갑을 즉시 교체한다', '교체 중 무균 필드를 보호한다']
- keyPhrases: ['I think my glove is compromised, I need a fresh pair.', 'Open me a new glove so someone sterile can glove me.', "Don't touch the field until I'm regloved."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 스크럽테크 · neutral · 문제를 바로 알림 · 간결하게 요청한다
  - 옛 tagline: I felt a nick on my glove, let's break scrub and reglove me now.

### 6.0 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: I felt a nick on my glove, so I'm stepping back to reglove now.
  ko: 장갑에서 흠집이 느껴져서, 지금 물러나 장갑을 다시 낄게요.
  chunks: I felt a nick / on my glove, / so I'm stepping back / to reglove / now / .
  goal: 1 · tag: 즉시 교체 · icon: siren
  why: I felt…, so I'm…로 이유를 먼저 말하고 바로 할 일을 이어요. stepping back과 now로 지금 필드에서 물러난다는 급함이 들려요.
  distractorsKo: ['장갑에 얼룩이 보여서, 지금 물러나 장갑을 다시 낄게요.', '장갑에서 습기가 느껴져서, 지금 물러나 장갑을 다시 낄게요.']
  blank: nick ← ['nick', 'stain', 'wrinkle', 'label']
  decoy: on my sleeve,
    decoy@0: on my sleeve, on my glove, so I'm stepping back to reglove now.
    decoy@1: I felt a nick on my sleeve, so I'm stepping back to reglove now.
    decoy@2: I felt a nick on my glove, on my sleeve, to reglove now.
    decoy@3: I felt a nick on my glove, so I'm stepping back on my sleeve, now.
    decoy@4: I felt a nick on my glove, so I'm stepping back to reglove on my sleeve,.
검토 B가 본 옛 값:
  en: I felt a nick on my glove, let's break scrub and reglove me now.
  ko: 장갑에서 흠집이 느껴져서요, 지금 스크럽을 중단하고 장갑을 다시 끼워 주세요.
  chunks: I felt a nick / on my glove, / let's break scrub / and reglove me / now / .
  goal: 1 · tag: 즉시 교체 · icon: siren
  why: I felt…, let's…로 이유를 먼저 말하고 바로 할 일을 이어요. break scrub과 now로 지금 멈추라는 급함이 들려요.
  distractorsKo: ['장갑에 얼룩이 보여서요, 지금 스크럽을 중단하고 장갑을 다시 끼워 주세요.', '장갑에서 흠집이 느껴져서요, 일단 필드에서 한 걸음 물러설게요.']
  blank: nick ← ['nick', 'stain', 'wrinkle', 'label']
  decoy: and open a new gown

### 6.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I think my glove is compromised, I need a fresh pair.
  ko: 장갑이 손상된 것 같아서 새 장갑이 필요해요.
  chunks: I think / my glove is compromised, / I need / a fresh pair / .
  goal: 1 · tag: 교체 요청 · icon: siren
  why: I think…, I need…로 의심을 말하고 필요한 것을 바로 요청해요. compromised는 막이 손상돼 믿을 수 없다는 뜻이에요.
  distractorsKo: ['장갑이 젖은 것 같아서 새 장갑이 필요해요.', '장갑이 손상된 것 같아서 손을 몸 쪽으로 뺄게요.']
  blank: compromised ← ['stretched', 'sticky', 'compromised', 'dusty']
  decoy: my cap is slipping,
    decoy@0: my cap is slipping, my glove is compromised, I need a fresh pair.
    decoy@1: I think my cap is slipping, I need a fresh pair.
    decoy@2: I think my glove is compromised, my cap is slipping, a fresh pair.
    decoy@3: I think my glove is compromised, I need my cap is slipping,.

### 6.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo, blank
지금:
  en: Open me a new glove so someone sterile can glove me.
  ko: 새 장갑을 열어 주세요, 멸균 상태인 사람이 끼워 줄 수 있게요.
  chunks: Open me / a new glove / so someone sterile / can glove me / .
  goal: 1 · tag: 보조 재착용 · icon: handshake2
  why: Open me A so…로 부탁할 일과 그 이유를 한 문장에 묶어요. 수술 중에는 가운 소맷부리가 멸균이 아니라서 폐쇄식으로 다시 끼지 않고, 멸균 상태인 사람이 끼워 줘요.
  distractorsKo: ['새 장갑을 열어 주세요, 멸균 상태인 사람이 곧 올 거예요.', '수술 중 장갑을 바꿀 때 가운 소맷부리는 멸균이 아니에요.']
  blank: new ← ['stained', 'punctured', 'new', 'damp']
  decoy: Show me
    decoy@0: Show me a new glove so someone sterile can glove me.
    decoy@1: Open me Show me so someone sterile can glove me.
    decoy@2: Open me a new glove Show me can glove me.
    decoy@3: Open me a new glove so someone sterile Show me.
검토 B가 본 옛 값:
  en: Open me a new glove and I'll reglove closed.
  ko: 새 장갑을 열어 주시면 폐쇄식으로 다시 낄게요.
  chunks: Open me / a new glove / and I'll reglove / closed / .
  goal: 1 · tag: 폐쇄식 재착용 · icon: redo
  why: Open me A and I'll…로 상대가 할 일과 내가 할 일을 이어 말해요. closed는 폐쇄식으로 다시 낀다는 방식이에요.
  distractorsKo: ['새 장갑 상자는 필드 밖에서 열어 주세요.', '새 장갑은 작은 탁자 위에 놓아 두었어요.']
  blank: glove ← ['gown', 'towel', 'glove', 'sponge']
  decoy: Show me

### 6.3 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Don't touch the field until I'm regloved.
  ko: 제가 장갑을 다시 낄 때까지 필드를 만지지 마세요.
  chunks: Don't touch / the field / until / I'm regloved / .
  goal: 2 · tag: 금지 지시 · icon: shield
  why: Don't touch A until B로 B가 끝나기까지의 금지를 말해요. 새 장갑을 끼기 전까지는 필드에 손이 닿으면 안 돼요.
  distractorsKo: ['제가 장갑을 다시 낄 때까지 필드 가까이 오지 마세요.', '제가 장갑을 다시 낄 때까지 기구도 건네지 마세요.']
  blank: regloved ← ['gowned', 'regloved', 'scrubbed', 'seated']
  decoy: the count is done
    decoy@0: the count is done the field until I'm regloved.
    decoy@1: Don't touch the count is done until I'm regloved.
    decoy@2: Don't touch the field the count is done I'm regloved.
    decoy@3: Don't touch the field until the count is done.
검토 B가 본 옛 값:
  en: Don't touch the field until I'm regloved.
  ko: 제가 장갑을 다시 낄 때까지 필드를 만지지 마세요.
  chunks: Don't touch / the field / until I'm / regloved / .
  goal: 2 · tag: 금지 지시 · icon: shield
  why: Don't touch A until B로 B가 끝나기까지의 금지를 말해요. 새 장갑을 끼기 전까지는 필드에 손이 닿으면 안 돼요.
  distractorsKo: ['제가 장갑을 다시 낄 때까지 필드 가까이 오지 마세요.', '제가 장갑을 다시 낄 때까지 기구도 건네지 마세요.']
  blank: regloved ← ['gowned', 'regloved', 'scrubbed', 'seated']
  decoy: for the count

### 6.4 — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo
지금:
  en: Let's step back now and get a fresh pair.
  ko: 지금 물러나서 새 장갑을 받읍시다.
  chunks: Let's step back / now / and get / a fresh pair / .
  goal: 1 · tag: 즉시 교체 · icon: siren
  why: Let's step back now and…로 지금 물러나고 다음 일을 같이 하자는 권유예요. get a fresh pair로 해야 할 일을 이어요.
  distractorsKo: ['지금 물러나서 새 장갑 상자를 찾읍시다.', '지금 물러나서 장갑을 벗읍시다.']
  blank: fresh ← ['fresh', 'used', 'torn', 'wet']
  decoy: and get a drape
    decoy@0: and get a drape now and get a fresh pair.
    decoy@1: Let's step back and get a drape and get a fresh pair.
    decoy@2: Let's step back now and get a drape a fresh pair.
    decoy@3: Let's step back now and get and get a drape.
검토 B가 본 옛 값:
  en: Let's break scrub now and get a fresh pair.
  ko: 지금 스크럽을 중단하고 새 장갑을 가져옵시다.
  chunks: Let's break scrub / now / and get / a fresh pair / .
  goal: 1 · tag: 즉시 중단 · icon: siren
  why: Let's break scrub now and…로 지금 멈추고 다음 일을 같이 하자는 권유예요. get a fresh pair로 해야 할 일을 이어요.
  distractorsKo: ['지금 스크럽을 중단하고 가운도 새로 입읍시다.', '지금 스크럽을 중단하고 손상된 장갑을 벗읍시다.']
  blank: fresh ← ['fresh', 'used', 'torn', 'wet']
  decoy: and get a drape

### 뉘앙스 6·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-nick
    - w-feel
    - w-glove
    cue: Before the first cut, you feel a tiny scratch on your glove fingertip; you can barely see it.
    scale:
    - It's a small nick.
    - It's a long tear.
    - It's completely shredded.
    answerAt: 0
    why: nick, tear, shredded는 손상의 크기를 나타내는 말이에요. 눈에 거의 안 보이는 작은 흠집이면 nick이에요. 다만 작다고 미루지는 않아요. 방어막이 깨진 장갑은 크기와 상관없이 알리고 바로 갈아 껴요.
    example: It's only a small nick, but I'm still going to change my glove.
    exKo: 작은 흠집이지만 그래도 장갑을 갈아 낄 거예요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-nick
    - w-feel
    - w-glove
    cue: 'Colleague, before the first cut: ''I felt a tiny scratch on my fingertip glove, you can barely see it.'''
    scale:
    - It's a small nick.
    - It's a long tear.
    - It's completely shredded.
    answerAt: 0
    why: nick, tear, shredded는 손상의 크기를 나타내는 말이에요. 눈에 거의 안 보이는 작은 흠집이면 nick이에요. 다만 작다고 미루지는 않아요. 방어막이 깨진 장갑은 크기와 상관없이 알리고 바로 갈아 껴요.
    example: It's only a small nick, but I'm still going to change my glove.
    exKo: 작은 흠집이지만 그래도 장갑을 갈아 낄 거예요.

### 뉘앙스 6·1 context — B와 같음
지금:
    kind: context
    words:
    - w-fresh
    word: fresh
    ko: 새로운
    scenes:
    - who: 순회간호사에게
      icon: me
      en: Could you open a fresh pair in my size?
      ok: true
    - who: 수술 기록
      icon: board
      en: Changed my glove, got a fresh pair, no big deal.
      ok: false
      fix: Glove changed after a nick was found, fresh pair applied.
    - who: 스크럽테크에게
      icon: me
      en: Grab a fresh pair from the shelf and glove up when you're ready.
      ok: true
    why: 뜻은 셋 다 '새 장갑'이에요. 말로 요청할 때는 짧게 해도 되지만, 기록에는 왜 바꿨는지와 무엇을 했는지를 남겨요. '별일 아님' 같은 가벼운 말은 기록에 맞지 않아요.

### 뉘앙스 6·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-glove
    - w-reglove
    - w-compromise
    who: 간호사 → 순회간호사 · 장갑 손상을 알릴 때
    icon: me
    before:
    - ''
    - Let me finish this step first, then I'll change my glove.
    - ''
    options:
    - Let me finish this step first, then I'll change my glove.
    - I'll change my glove the next time we pause.
    - I'll step back and reglove right now.
    answer: I'll step back and reglove right now.
    notes:
      I'll step back and reglove right now.: 손상된 장갑은 알게 된 즉시 필드에서 물러나 갈아 낀다. 미루지 않는다.
      Let me finish this step first, then I'll change my glove.: 한 단계만 더 하려는 사이 손상된 장갑이 환자 쪽과 내 손 쪽 모두에 노출된다.
      I'll change my glove the next time we pause.: 언제 쉴지 모르는 때까지 손상된 장갑으로 일하게 된다.
    why: 장갑 손상은 알게 되는 즉시 알리고 바로 갈아 껴요. 한 단계만 더, 다음에 쉴 때까지 같은 말로 미루지 않아요.
    ko: 물러나서 지금 장갑을 다시 낄게요

### order 6 — B와 같음
지금:
  ko 장갑 천공 발견 4문장 순서 · why 손상 의심을 알리며 새 장갑이 필요하다고 하고, 다시 낄 때까지 필드에서 물러서고, 그동안 새 장갑을 열어 달라고 한 뒤, 다시 끼고 필드로 돌아가요.
  - I think my glove is compromised, I need a fresh pair. | 장갑이 손상된 것 같아서 새 장갑이 필요해요 | 알림
  - So I'm stepping back from the field until I'm regloved. | 그래서 다시 낄 때까지 필드에서 물러서 있을게요 | 물러서기
  - While I stay back, please open a fresh pair for me. | 제가 물러서 있는 동안 새 장갑을 열어 주세요 | 요청
  - Okay, I'm regloved, so we can go back to the field. | 다시 끼었으니 필드로 돌아가도 돼요 | 복귀

## 7. 손씻기 중 오염 재시작 — seed 바뀜, 전부 실음
- persona: Liam Scott (동료 간호사) · mood neutral · 서두름 · 지름길을 권한다 · role colleague
- tagline: You barely touched the faucet—can't you just keep going?
- brief: scrub 중 오염이 발생하면 처음부터 다시 시작하도록 판단하세요.
- goals: ['오염 발생을 인정하고 처음부터 재시작한다', '오염 후 지름길을 택하지 않는다']
- keyPhrases: ['I touched the sink, that counts as contaminated.', "There's no shortcut, I have to restart the scrub.", 'Grab me a new brush and sponge, please.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 동료 간호사 · neutral · 원칙적이고 정직함 · 상황을 소리 내어 확인한다
  - 옛 tagline: My hand brushed the faucet, so I'm starting the whole scrub over.

### 7.0 — B와 다른 필드: 없음
지금:
  en: My hand brushed the faucet, so I'm starting the whole scrub over.
  ko: 손이 수도꼭지에 스쳐서 스크럽을 처음부터 다시 시작할게요.
  chunks: My hand brushed / the faucet, / so I'm starting / the whole scrub / over / .
  goal: 1 · tag: 재시작 선언 · icon: redo
  why: My hand brushed A, so I'm…으로 원인을 먼저 말하고 so로 결과를 이어요. over는 처음부터 다시라는 뜻이에요.
  distractorsKo: ['손이 벽에 스쳐서 스크럽을 처음부터 다시 시작할게요.', '손이 문손잡이에 스쳐서 스크럽을 처음부터 다시 시작할게요.']
  blank: faucet ← ['soap', 'pipe', 'tile', 'faucet']
  decoy: the soap dish
    decoy@0: the soap dish the faucet, so I'm starting the whole scrub over.
    decoy@1: My hand brushed the soap dish so I'm starting the whole scrub over.
    decoy@2: My hand brushed the faucet, the soap dish the whole scrub over.
    decoy@3: My hand brushed the faucet, so I'm starting the soap dish over.
    decoy@4: My hand brushed the faucet, so I'm starting the whole scrub the soap dish.

### 7.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I touched the sink, that counts as contaminated.
  ko: 싱크대를 만졌으니 그건 오염된 걸로 칩니다.
  chunks: I touched the sink, / that counts / as contaminated / .
  goal: 1 · tag: 오염 판정 · icon: siren
  why: that counts as…는 어떤 접촉을 어떻게 취급하는지 기준을 말해요. 싱크대는 멸균 구역이 아니라서 닿으면 오염이에요.
  distractorsKo: ['싱크대 선반의 일회용 솔을 하나 뜯어 써요.', '수도꼭지를 만졌으니 그건 오염된 걸로 칩니다.']
  blank: touched ← ['washed', 'filled', 'touched', 'cleaned']
  decoy: as a break
    decoy@0: as a break that counts as contaminated.
    decoy@1: I touched the sink, as a break as contaminated.
    decoy@2: I touched the sink, that counts as a break.

### 7.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: There's no shortcut, I have to restart the scrub.
  ko: 지름길은 없어요, 스크럽을 재시작해야 해요.
  chunks: There's no shortcut, / I have to / restart / the scrub / .
  goal: 2 · tag: 재시작 이유 · icon: redo
  why: There's no shortcut은 줄여서 넘어갈 길이 없다는 말이에요. 재시작이 규칙이라는 걸 알려 줘요.
  distractorsKo: ['지름길은 없어요, 솔도 새것으로 바꿔야 해요.', '지름길은 없어요, 물은 무릎으로 다시 틀어야 해요.']
  blank: restart ← ['log', 'time', 'check', 'restart']
  decoy: count
    decoy@0: count I have to restart the scrub.
    decoy@1: There's no shortcut, count restart the scrub.
    decoy@2: There's no shortcut, I have to count the scrub.
    decoy@3: There's no shortcut, I have to restart count.
검토 B가 본 옛 값:
  en: There's no shortcut, I have to restart the scrub.
  ko: 지름길은 없어요, 스크럽을 재시작해야 해요.
  chunks: There's no shortcut, / I have / to restart / the scrub / .
  goal: 2 · tag: 재시작 이유 · icon: redo
  why: There's no shortcut은 줄여서 넘어갈 길이 없다는 말이에요. 재시작이 규칙이라는 걸 알려 줘요.
  distractorsKo: ['지름길은 없어요, 솔도 새것으로 바꿔야 해요.', '지름길은 없어요, 물은 무릎으로 다시 틀어야 해요.']
  blank: restart ← ['log', 'time', 'check', 'restart']
  decoy: to count

### 7.3 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Grab me a new brush and sponge, please.
  ko: 새 솔과 스펀지를 가져다주세요.
  chunks: Grab me / a new brush / and sponge, / please / .
  goal: 1 · tag: 물품 요청 · icon: handshake2
  why: Grab me A, please는 가볍게 부탁하는 틀이에요. 재시작하려면 솔과 스펀지도 새것이 있어야 해요.
  distractorsKo: ['새 마스크와 모자를 갖다주세요.', '새 솔로 손끝에서 다시 시작할게요.']
  blank: brush ← ['soap', 'brush', 'cap', 'glove']
  decoy: a new mask
    decoy@0: a new mask a new brush and sponge, please.
    decoy@1: Grab me a new mask and sponge, please.
    decoy@2: Grab me a new brush a new mask please.
    decoy@3: Grab me a new brush and sponge, a new mask.

### 7.4 — B와 다른 필드: 없음
지금:
  en: Once it's contaminated, we don't take shortcuts, we restart.
  ko: 오염됐으면 지름길을 택하지 않고 재시작해요.
  chunks: Once it's contaminated, / we don't take / shortcuts, / we restart / .
  goal: 2 · tag: 원칙 설명 · icon: shield
  why: Once it's…, we don't…는 조건과 하지 않는 일을 나란히 놓아요. we restart로 오염 뒤에 하는 일을 정해요.
  distractorsKo: ['수도꼭지에 닿았으면 지름길 없이 재시작해요.', '오염되지 않았어도 지름길을 택하지 않고 끝까지 씻어요.']
  blank: shortcuts ← ['shortcuts', 'breaks', 'notes', 'photos']
  decoy: extra time,
    decoy@0: extra time, we don't take shortcuts, we restart.
    decoy@1: Once it's contaminated, extra time, shortcuts, we restart.
    decoy@2: Once it's contaminated, we don't take extra time, we restart.
    decoy@3: Once it's contaminated, we don't take shortcuts, extra time,.

### 뉘앙스 7·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-count
    - w-restart
    - w-sink
    cue: 'Hurrying colleague: ''Your elbow only bumped the sink edge for a second, just keep going.'''
    scale:
    - You're right, it was only a second.
    - I'll rinse that spot off and keep going.
    - It counts, so I'll restart the scrub.
    answerAt: 2
    why: 싱크대나 수도꼭지는 멸균이 아니라서 잠깐 스쳐도 오염으로 쳐요. 닿은 부분만 헹구고 이어 가지 않고, 기관의 정해진 절차대로 처음부터 다시 시작해요.
    example: Even a quick touch counts, so I have to restart.
    exKo: 잠깐 닿았어도 오염으로 치니까 다시 시작해야 해요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-count
    - w-restart
    - w-sink
    cue: 'Colleague: ''My elbow bumped the edge of the sink, but only for a second.'''
    scale:
    - It was only a second, so it's no big deal.
    - Rinse that spot off and just keep going.
    - It counts, so I'll restart the scrub.
    answerAt: 2
    why: 싱크대나 수도꼭지는 멸균이 아니라서 잠깐 스쳐도 오염으로 쳐요. 닿은 부분만 헹구고 이어 가지 않고, 기관의 정해진 절차대로 처음부터 다시 시작해요.
    example: Even a quick touch counts, so I have to restart.
    exKo: 잠깐 닿았어도 오염으로 치니까 다시 시작해야 해요.

### 뉘앙스 7·1 context — B와 다름
지금:
    kind: context
    words:
    - w-restart
    word: restart
    ko: 재시작하다
    scenes:
    - who: 스크럽테크에게
      icon: me
      en: I need to restart my scrub, so give me a minute at the sink, please.
      ok: true
    - who: 수술 기록
      icon: board
      en: Scrub restarted after contact with the faucet.
      ok: true
    - who: 신규 간호사에게
      icon: me
      en: Contact with a non-sterile surface requires a full scrub restart.
      ok: false
      fix: If your hand touches the sink, we start the scrub over from the beginning.
    why: 뜻은 셋 다 '손씻기를 처음부터 다시 하다'예요. 숙련된 동료나 기록에서는 짧고 건조하게 써도 되지만, 신규 간호사에게 'non-sterile surface'·'full scrub restart' 같은 딱딱한 말로 말하면 무엇을 해야 하는지 와닿지 않아요. 무엇이 닿았고 어떻게 다시 하는지를 쉬운 말로 풀어 줘요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-restart
    word: restart
    ko: 재시작하다
    scenes:
    - who: 스크럽테크에게
      icon: me
      en: I need to restart my scrub, so give me a minute at the sink, please.
      ok: true
    - who: 수술 기록
      icon: board
      en: Scrub restarted after contact with the faucet.
      ok: true
    - who: 신규 간호사에게
      icon: me
      en: Contact with a non-sterile surface requires a full scrub restart.
      ok: false
      fix: If your hand touches the sink, we start the scrub over from the beginning.
    why: 뜻은 셋 다 '손씻기를 처음부터 다시 하다'예요. 숙련된 동료나 기록에서는 짧고 건조하게 써도 되지만, 신규 간호사에게 '표준 진료'처럼 딱딱한 말로 말하면 무엇을 해야 하는지 와닿지 않아요. 무엇이 닿았고 어떻게 다시 하는지를 쉬운 말로 풀어 줘요.

### 뉘앙스 7·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-restart
    - w-whole
    - w-shortcut
    who: 간호사 → 서두르는 동료 · 수도꼭지에 손이 닿은 뒤
    icon: me
    before:
    - ''
    - I'll rinse this hand off again, then carry on from where I was.
    - ''
    options:
    - I'll rinse this hand off again, then carry on from where I was.
    - I'll start the scrub over, this hand isn't clean anymore.
    - I'll just dry this hand off and go straight to gowning.
    answer: I'll start the scrub over, this hand isn't clean anymore.
    notes:
      I'll rinse this hand off again, then carry on from where I was.: 헹구기만 하고 넘어가면 오염된 손으로 이어 가는 지름길이 된다.
      I'll start the scrub over, this hand isn't clean anymore.: 어디까지 닿았는지 확실하지 않으면 처음부터 다시 씻는 것이 가장 안전하다.
      I'll just dry this hand off and go straight to gowning.: 씻지 않고 말리기만 하면 오염된 손으로 가운을 입게 된다.
    why: 오염이 생기면 지름길 없이 처음부터 다시 시작해요. 서두르는 동료가 그냥 하라고 해도 기관 정책대로 같은 기준을 지켜요.
    ko: 처음부터 다시 씻을게요, 이 손은 더 이상 깨끗하지 않아요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-restart
    - w-whole
    - w-shortcut
    who: 간호사 → 서두르는 동료 · 수도꼭지에 손이 닿은 뒤
    icon: me
    before:
    - ''
    - Rinse that hand off again, then carry on from where you were.
    - ''
    options:
    - Rinse that hand off again, then carry on from where you were.
    - Please start the scrub over, that hand isn't clean anymore.
    - Scrub only the fingers that you touched the faucet with.
    answer: Please start the scrub over, that hand isn't clean anymore.
    notes:
      Please start the scrub over, that hand isn't clean anymore.: 오염이 생기면 일부만 다시 하지 않고 처음부터 다시 시작해야 한다.
      Rinse that hand off again, then carry on from where you were.: 헹구기만 하고 넘어가면 오염된 손으로 이어 가는 지름길이 된다.
      Scrub only the fingers that you touched the faucet with.: 닿은 곳만 다시 씻어서는 어디까지 오염됐는지 알 수 없다.
    why: 오염이 생기면 지름길 없이 처음부터 다시 시작해요. 서두르는 동료에게도 같은 기준으로 말해요.
    ko: 처음부터 다시 씻어요, 그 손은 더 이상 깨끗하지 않아요

### order 7 — B와 같음
지금:
  ko 손씻기 중 오염 4문장 순서 · why 오염됐다고 말하고, 재시작이 규칙이라고 하고, 새 솔을 요청하고, 처음부터 다시 시작해요.
  - My hand brushed the faucet, so that counts as contaminated. | 손이 수도꼭지에 스쳤으니 오염된 걸로 칩니다 | 판정
  - There's no shortcut, so I'm starting the whole scrub over. | 지름길은 없으니 스크럽을 처음부터 다시 시작할게요 | 재시작
  - Since I'm starting over, I need a new brush and sponge, please. | 처음부터 다시 하니까 새 솔과 스펀지가 필요해요 | 요청
  - Thanks, I'll start again from the fingertips. | 고마워요, 손끝부터 다시 시작할게요 | 시작

## 8. 가운 소매 오염
- persona: Zoe Harper (스크럽테크) · mood neutral · 세심하고 신중함 · 오염 부위를 명확히 짚는다 · role colleague
- tagline: The sleeve dragged the back table, so that arm isn't sterile anymore.
- brief: 가운 소매가 오염되면 무균을 다시 확보하도록 관리하세요.
- goals: ['소매 오염 범위를 판단한다', '필요 시 재가운·소매 커버로 무균을 회복한다']
- keyPhrases: ['My cuff touched a non-sterile edge.', 'The forearm and cuff are the trickiest to keep sterile.', "I'll need a sterile sleeve cover or a regown."]

### 8.0 — B와 다른 필드: chunks
지금:
  en: The sleeve dragged the back table, so that arm isn't sterile anymore.
  ko: 소매가 뒤쪽 테이블에 스쳐서 그 팔은 더 이상 멸균 상태가 아니에요.
  chunks: The sleeve dragged / the back table, / so that arm / isn't sterile anymore / .
  goal: 1 · tag: 오염 판정 · icon: siren
  why: so that arm isn't sterile anymore로 접촉의 결과를 판정해요. dragged는 스치듯 끌렸다는 뜻이라 닿은 사실을 알려요.
  distractorsKo: ['가운 앞자락이 뒤쪽 테이블에 스쳐서 그 부분은 더 이상 멸균 상태가 아니에요.', '그 팔은 이제 멸균이 아니니 멸균 소매 덮개를 받을게요.']
  blank: sleeve ← ['sleeve', 'shoe', 'chair', 'bucket']
  decoy: the wall,
    decoy@0: the wall, the back table, so that arm isn't sterile anymore.
    decoy@1: The sleeve dragged the wall, so that arm isn't sterile anymore.
    decoy@2: The sleeve dragged the back table, the wall, isn't sterile anymore.
    decoy@3: The sleeve dragged the back table, so that arm the wall,.
검토 B가 본 옛 값:
  en: The sleeve dragged the back table, so that arm isn't sterile anymore.
  ko: 소매가 뒤쪽 테이블에 스쳐서 그 팔은 더 이상 멸균 상태가 아니에요.
  chunks: The sleeve dragged / the back table, / so that arm isn't / sterile anymore / .
  goal: 1 · tag: 오염 판정 · icon: siren
  why: so that arm isn't sterile anymore로 접촉의 결과를 판정해요. dragged는 스치듯 끌렸다는 뜻이라 닿은 사실을 알려요.
  distractorsKo: ['가운 앞자락이 뒤쪽 테이블에 스쳐서 그 부분은 더 이상 멸균 상태가 아니에요.', '그 팔은 이제 멸균이 아니니 멸균 소매 덮개를 받을게요.']
  blank: sleeve ← ['sleeve', 'shoe', 'chair', 'bucket']
  decoy: the wall,

### 8.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: My cuff touched a non-sterile edge.
  ko: 제 소맷부리가 비멸균 가장자리에 닿았어요.
  chunks: My cuff / touched / a non-sterile edge / .
  goal: 1 · tag: 접촉 보고 · icon: siren
  why: My cuff touched…로 어디가 무엇에 닿았는지 사실만 짧게 알려요. 비멸균은 소독하지 않은 면을 뜻해요.
  distractorsKo: ['제 소맷부리가 마취 스크린에 닿았어요.', '제 팔꿈치가 비멸균 가장자리에 닿았어요.']
  blank: cuff ← ['boot', 'cuff', 'glasses', 'lanyard']
  decoy: a wet edge
    decoy@0: a wet edge touched a non-sterile edge.
    decoy@1: My cuff a wet edge a non-sterile edge.
    decoy@2: My cuff touched a wet edge.
검토 B가 본 옛 값:
  en: My cuff touched a non-sterile edge.
  ko: 제 소맷부리가 비멸균 가장자리에 닿았어요.
  chunks: My cuff touched / a non-sterile / edge / .
  goal: 1 · tag: 접촉 보고 · icon: siren
  why: My cuff touched…로 어디가 무엇에 닿았는지 사실만 짧게 알려요. 비멸균은 소독하지 않은 면을 뜻해요.
  distractorsKo: ['제 소맷부리가 마취 스크린에 닿았어요.', '제 팔꿈치가 비멸균 가장자리에 닿았어요.']
  blank: cuff ← ['boot', 'cuff', 'glasses', 'lanyard']
  decoy: a wet

### 8.3 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: I'll need a sterile sleeve cover or a regown.
  ko: 멸균 소매 덮개나 재가운이 필요할 것 같아요.
  chunks: I'll need / a sterile sleeve cover / or / a regown / .
  goal: 2 · tag: 해결책 제시 · icon: bandage
  why: I'll need A or B로 선택지를 두 가지 보여 줘요. 소매만 덮는 방법과 가운 전체를 바꾸는 방법이에요.
  distractorsKo: ['덮개가 올 때까지 그 팔은 아무 데도 대지 않을게요.', '멸균 소매 덮개는 한 번 쓰고 버리는 거예요.']
  blank: regown ← ['reglove', 'rescrub', 'regown', 'recount']
  decoy: a towel pack
    decoy@0: a towel pack a sterile sleeve cover or a regown.
    decoy@1: I'll need a towel pack or a regown.
    decoy@2: I'll need a sterile sleeve cover a towel pack a regown.
    decoy@3: I'll need a sterile sleeve cover or a towel pack.
검토 B가 본 옛 값:
  en: I'll need a sterile sleeve cover or a regown.
  ko: 멸균 소매 덮개나 재가운이 필요할 것 같아요.
  chunks: I'll need / a sterile sleeve / cover / or a regown / .
  goal: 2 · tag: 해결책 제시 · icon: bandage
  why: I'll need A or B로 선택지를 두 가지 보여 줘요. 소매만 덮는 방법과 가운 전체를 바꾸는 방법이에요.
  distractorsKo: ['덮개가 올 때까지 그 팔은 아무 데도 대지 않을게요.', '멸균 소매 덮개는 한 번 쓰고 버리는 거예요.']
  blank: regown ← ['reglove', 'rescrub', 'regown', 'recount']
  decoy: or a towel pack

### 뉘앙스 8·1 context — B와 다름
지금:
    kind: context
    words:
    - w-sleeve
    word: sleeve
    ko: 소매
    scenes:
    - who: 신규 간호사에게
      icon: me
      en: Sleeve breach at the cuff-forearm junction, so we have to stop and fix it.
      ok: false
      fix: Something unsterile touched your sleeve, so we have to stop and fix it before you go on.
    - who: 순회간호사에게
      icon: me
      en: My sleeve touched the back table, can you bring me a replacement gown?
      ok: true
    - who: 수술 기록
      icon: board
      en: Sterile gown sleeve contaminated, regowned per policy.
      ok: true
    why: 뜻은 셋 다 '가운 소매'예요. 의료진끼리는 부위를 정확히 짚어 말해도 되지만, 신규 간호사에게 '소맷부리와 아래팔 경계' 같은 말로 알리면 무엇을 해야 하는지 몰라요. 무엇이 닿았고 어떻게 하는지를 쉬운 말로 풀어 줘요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-sleeve
    word: sleeve
    ko: 소매
    scenes:
    - who: 신규 간호사에게
      icon: me
      en: Sleeve contamination at the cuff, so we have to stop and fix it.
      ok: false
      fix: Something unsterile touched your sleeve, so we have to stop and fix it before you go on.
    - who: 순회간호사에게
      icon: me
      en: My sleeve touched the back table, can you bring me a replacement gown?
      ok: true
    - who: 수술 기록
      icon: board
      en: Sterile gown sleeve contaminated, regowned per policy.
      ok: true
    why: 뜻은 셋 다 '가운 소매'예요. 의료진끼리는 부위를 정확히 짚어 말해도 되지만, 신규 간호사에게 '소맷부리와 아래팔 경계' 같은 말로 알리면 무엇을 해야 하는지 몰라요. 무엇이 닿았고 어떻게 하는지를 쉬운 말로 풀어 줘요.

## 9. 이중 장갑 착용 판단 — seed 바뀜, 전부 실음
- persona: Noah Whitman (정형외과 스크럽테크) · mood neutral · 경험이 풍부함 · 근거를 들어 설명한다 · role colleague
- tagline: This is an ortho case with sharp hardware, so let's double glove.
- brief: 손상 위험이 높은 수술에서 double gloving을 챙기세요.
- goals: ['이중 장갑을 기본으로 하고, 위험이 큰 수술에서 빠뜨리지 않는다', '지시 장갑으로 천공을 조기에 발견한다']
- keyPhrases: ['Sharp instruments and bone mean we double glove.', 'Put a larger pair underneath for comfort.', 'The colored indicator layer shows any perforation.']
- 바뀐 seed 필드: brief, goals
  - 옛 persona: 정형외과 스크럽테크 · neutral · 경험이 풍부함 · 근거를 들어 설명한다
  - 옛 brief: 손상 위험이 높은 수술에서 double gloving 적용을 판단하세요.
  - 옛 goals: ['수술 위험도에 따라 이중 장갑을 결정한다', '지시 장갑으로 천공을 조기에 발견한다']

### 9.0 — B와 다른 필드: 없음
지금:
  en: This is an ortho case with sharp hardware, so let's double glove.
  ko: 날카로운 금속 기구가 있는 정형외과 케이스니까 이중 장갑을 낍시다.
  chunks: This is / an ortho case / with sharp hardware, / so let's double glove / .
  goal: 1 · tag: 판단 이유 · icon: shield
  why: This is A, so…로 상황을 먼저 말하고 판단을 이어요. sharp hardware가 이중 장갑의 이유예요.
  distractorsKo: ['날카로운 금속 기구가 있는 척추 케이스니까 이중 장갑을 낍시다.', '날카로운 금속 기구가 있는 외상 케이스니까 이중 장갑을 낍시다.']
  blank: sharp ← ['soft', 'plastic', 'small', 'sharp']
  decoy: with a long incision
    decoy@0: with a long incision an ortho case with sharp hardware, so let's double glove.
    decoy@1: This is with a long incision with sharp hardware, so let's double glove.
    decoy@2: This is an ortho case with a long incision so let's double glove.
    decoy@3: This is an ortho case with sharp hardware, with a long incision.

### 9.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Sharp instruments and bone mean we double glove.
  ko: 날카로운 기구와 뼈가 있으면 이중 장갑을 낀다는 뜻이에요.
  chunks: Sharp instruments / and bone / mean we double glove / .
  goal: 1 · tag: 조건 설명 · icon: shield
  why: A and B mean…으로 두 조건이 함께 있으면 어떻게 한다는 기준을 말해요.
  distractorsKo: ['날카로운 기구와 뼈가 있으면 장갑 천공이 잦다는 뜻이에요.', '이중 장갑은 바깥 장갑이 뚫려도 손에 닿는 피를 줄여 줘요.']
  blank: bone ← ['bone', 'gauze', 'tape', 'water']
  decoy: and drapes
    decoy@0: and drapes and bone mean we double glove.
    decoy@1: Sharp instruments and drapes mean we double glove.
    decoy@2: Sharp instruments and bone and drapes.

### 9.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Put a larger pair underneath for comfort.
  ko: 편안함을 위해 안쪽에 더 큰 것을 넣으세요.
  chunks: Put a larger pair / underneath / for comfort / .
  goal: 2 · tag: 착용 요령 · icon: redo
  why: Put A underneath는 아래에 놓으라는 위치 표현이에요. for comfort로 이유를 짧게 붙여요.
  distractorsKo: ['보호를 위해 안쪽에 더 큰 것을 넣으세요.', '안쪽 것을 끼우고 겉에 한 켤레를 더 끼세요.']
  blank: comfort ← ['style', 'color', 'comfort', 'price']
  decoy: on top
    decoy@0: on top underneath for comfort.
    decoy@1: Put a larger pair on top for comfort.
    decoy@2: Put a larger pair underneath on top.

### 9.3 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The colored indicator layer shows any perforation.
  ko: 색이 있는 지시제 층이 천공을 보여줘요.
  chunks: The colored indicator layer / shows / any perforation / .
  goal: 2 · tag: 지시제 설명 · icon: lab
  why: The colored indicator layer가 주어고 shows가 동사예요. 안쪽 층의 색이 보이면 겉 장갑이 손상됐다는 신호예요.
  distractorsKo: ['색이 있는 지시제 층은 안쪽 층이에요.', '색이 비쳐 보이는 겉 장갑은 곧장 바꿔요.']
  blank: indicator ← ['powder', 'latex', 'cotton', 'indicator']
  decoy: from the outside
    decoy@0: from the outside shows any perforation.
    decoy@1: The colored indicator layer from the outside any perforation.
    decoy@2: The colored indicator layer shows from the outside.

### 9.4 — B와 다른 필드: 없음
지금:
  en: This case needs double gloves to catch any perforation early.
  ko: 이 케이스는 천공을 일찍 발견하려면 이중 장갑이 필요해요.
  chunks: This case needs / double gloves / to catch / any perforation early / .
  goal: 2 · tag: 이유 설명 · icon: check
  why: to catch…early는 일찍 발견하려는 목적을 밝혀요. 천공을 빨리 알아야 바로 교체할 수 있어요.
  distractorsKo: ['이중 장갑은 케이스 시작 전에 미리 챙겨 둡시다.', '이 케이스는 피가 많이 나서 이중 장갑이 필요해요.']
  blank: perforation ← ['swelling', 'perforation', 'bleeding', 'odor']
  decoy: to record
    decoy@0: to record double gloves to catch any perforation early.
    decoy@1: This case needs to record to catch any perforation early.
    decoy@2: This case needs double gloves to record any perforation early.
    decoy@3: This case needs double gloves to catch to record.

### 뉘앙스 9·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-double
    - w-sharp
    - w-hardware
    cue: 'Colleague, reading the board: ''Spine case with a lot of sharp hardware today.'''
    scale:
    - One pair of gloves is plenty here.
    - A single pair, but check it often.
    - Double glove for this case, please.
    answerAt: 2
    why: 날카로운 금속 기구가 많은 수술은 장갑이 뚫릴 위험이 커서 이중 장갑을 써요. 한 겹으로 충분하다거나 자주 확인하면 된다고 위험을 낮춰 말하지 않아요. 구체적인 방식은 기관 정책과 제조사 설명을 따라요. 이중 장갑은 수술 종류와 관계없이 권장되고, 이런 수술에서는 더 빠뜨리면 안 돼요.
    example: With this much sharp hardware, I'd double glove.
    exKo: 날카로운 금속 기구가 이만큼 많으면 저는 이중 장갑을 낄 거예요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-double
    - w-sharp
    - w-hardware
    cue: 'Colleague, reading the board: ''Spine case with a lot of sharp hardware today.'''
    scale:
    - One pair of gloves is plenty here.
    - A single pair, but check it often.
    - Double glove for this case, please.
    answerAt: 2
    why: 날카로운 금속 기구가 많은 수술은 장갑이 뚫릴 위험이 커서 이중 장갑을 써요. 한 겹으로 충분하다거나 자주 확인하면 된다고 위험을 낮춰 말하지 않아요. 구체적인 방식은 기관 정책과 제조사 설명을 따라요.
    example: With this much sharp hardware, I'd double glove.
    exKo: 날카로운 금속 기구가 이만큼 많으면 저는 이중 장갑을 낄 거예요.

### 뉘앙스 9·1 context — B와 같음
지금:
    kind: context
    words:
    - w-double
    word: double
    ko: 두 겹의
    scenes:
    - who: 스크럽테크에게
      icon: me
      en: Double glove means two pairs, one on top, so I'll go over how it works.
      ok: false
      fix: Spine case today, so I'll double glove, can you open two pairs?
    - who: 신규 간호사에게
      icon: me
      en: We double glove for sharp hardware, so wear a colored pair underneath it.
      ok: true
    - who: 수술 기록
      icon: board
      en: Double gloved with indicator underglove for hardware case.
      ok: true
    why: 뜻은 셋 다 '장갑을 두 겹 끼다'예요. 신규에게는 이유와 방법을 풀어 주는 게 좋지만, 이미 매번 이중 장갑을 끼는 스크럽테크에게 뜻부터 설명하면 어색해요. 숙련된 동료에게는 필요한 것만 짧게 요청해요.

### 뉘앙스 9·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-color
    - w-underneath
    - w-perforation
    who: 간호사 → 신규 간호사 · 이중 장갑을 처음 낄 때
    icon: me
    before:
    - ''
    - Wear two plain pairs so nothing looks different.
    - ''
    options:
    - Wear two plain pairs so nothing looks different.
    - Wear a colored pair underneath so a hole shows up.
    - Wear one pair, and add a second if you feel a hole.
    answer: Wear a colored pair underneath so a hole shows up.
    notes:
      Wear a colored pair underneath so a hole shows up.: 색이 있는 안쪽 장갑은 바깥 장갑에 구멍이 나면 보여서 천공을 일찍 알아챌 수 있다.
      Wear two plain pairs so nothing looks different.: 같은 색 두 겹은 구멍이 나도 눈에 띄지 않는다.
      Wear one pair, and add a second if you feel a hole.: 구멍을 느꼈을 때는 이미 노출된 뒤라 두 겹의 의미가 없다.
    why: 이중 장갑의 이점 하나는 안쪽 색 장갑이 천공을 보여 주는 거예요. 보이지 않는 구멍을 나중에 느끼는 것에 기대지 않아요.
    ko: 안쪽에 색 있는 장갑을 껴서 구멍이 나면 보이게 하세요

### order 9 — B와 같음
지금:
  ko 이중 장갑 판단 4문장 순서 · why 이중 장갑을 끼자고 하고, 색 있는 장갑을 안쪽에 두게 하고, 지시제가 천공을 보여 준다고 한 뒤, 일찍 발견하는 이유를 말해요.
  - This is an ortho case with sharp hardware, so let's double glove. | 날카로운 금속 기구가 있는 정형외과 케이스니까 이중 장갑을 낍시다 | 판단
  - Put the colored indicator pair underneath. | 색이 있는 지시제 장갑을 안쪽에 끼세요 | 착용
  - That colored layer shows any perforation in the outer glove. | 그 색 있는 층이 바깥 장갑의 천공을 보여 줘요 | 지시제
  - That way we catch a breach early. | 그래야 손상을 일찍 발견해요 | 이유

## 10. 라텍스 장갑 대체
- persona: Isabella Cruz (순회간호사) · mood neutral · 안전을 우선함 · 라벨을 재확인한다 · role colleague
- tagline: The patient has a latex allergy, so pull only latex-free gloves for this room.
- brief: 라텍스 알레르기 환자를 위해 라텍스 프리 장갑을 선택하세요.
- goals: ['라텍스 프리 장갑을 정확히 선택한다', '필드의 라텍스 물품을 모두 교체한다']
- keyPhrases: ['This patient is latex-allergic, so nitrile only.', 'Double-check every glove box says latex-free.', 'Swap out any latex products on the field.']

### 뉘앙스 10·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-latex
    - w-allergic
    - w-swap
    cue: Colleague is about to open a box of latex gloves for this latex-allergic patient.
    scale:
    - Hold on, that box has latex, so let's swap it.
    - No, that's latex, you should know better than that.
    - Stop! Latex! What are you doing?!
    answerAt: 0
    why: 라텍스 알레르기 환자에게 라텍스 장갑을 열려는 동료를 보면 바로 말해서 막아요. 정중하더라도 분명하게 멈추고 바꾸자고 하면 충분하고, 윽박지르면 동료가 위축돼 다음에는 말하지 않게 돼요.
    example: Hold on, that one has latex, so let's use the latex-free box.
    exKo: 잠깐만요, 그건 라텍스가 들어 있으니 라텍스 프리 상자를 쓰죠.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-latex
    - w-allergic
    - w-swap
    cue: Colleague is about to open a box of latex gloves for this latex-allergic patient.
    scale:
    - Hold on, that box has latex, so let's swap it.
    - That's latex, put it back and get the other one.
    - Stop! Latex! What are you doing?!
    answerAt: 0
    why: 라텍스 알레르기 환자에게 라텍스 장갑을 열려는 동료를 보면 바로 말해서 막아요. 정중하더라도 분명하게 멈추고 바꾸자고 하면 충분하고, 윽박지르면 동료가 위축돼 다음에는 말하지 않게 돼요.
    example: Hold on, that one has latex, so let's use the latex-free box.
    exKo: 잠깐만요, 그건 라텍스가 들어 있으니 라텍스 프리 상자를 쓰죠.

## 11. 착용 중 필드 접촉 — seed 바뀜, 전부 실음
- persona: Ryan Mitchell (신규 스크럽테크) · mood worried · 실수에 예민함 · 사과하며 지시를 구한다 · role colleague
- tagline: Oh no, I think I reached over the field before I was gloved—what do I do?
- brief: 착용 순서 중 무균 필드를 접촉한 오염을 바로잡으세요.
- goals: ['착용 순서 위반을 알아채고 멈춘다', '오염된 필드를 회복한다']
- keyPhrases: ['Your bare arm crossed the sterile field.', 'Step back and regown before you touch anything.', "We'll recover the field where you brushed it."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 신규 스크럽테크 · worried · 실수에 예민함 · 사과하며 지시를 구한다
  - 옛 tagline: You reached over the sterile field before you were gloved, let's fix that.

### 11.0 — B와 다른 필드: 없음
지금:
  en: You reached over the sterile field before you were gloved, let's fix that.
  ko: 장갑을 끼기 전에 멸균 필드 위로 손을 뻗으셨네요, 바로잡읍시다.
  chunks: You reached / over the sterile field / before you were gloved, / let's fix that / .
  goal: 1 · tag: 사실 지적 · icon: siren
  why: You reached over…before…로 무엇을 했고 언제였는지 사실만 짚어요. let's fix that으로 책망 대신 바로잡자는 말로 이어요.
  distractorsKo: ['수술을 시작하기 전에 멸균 필드 위로 손을 뻗으셨네요, 바로잡읍시다.', '장갑을 끼기 전에 멸균 필드를 손으로 짚으셨네요, 바로잡읍시다.']
  blank: reached ← ['looked', 'nodded', 'stopped', 'reached']
  decoy: without the towel
    decoy@0: without the towel over the sterile field before you were gloved, let's fix that.
    decoy@1: You reached without the towel before you were gloved, let's fix that.
    decoy@2: You reached over the sterile field without the towel let's fix that.
    decoy@3: You reached over the sterile field before you were gloved, without the towel.

### 11.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Your bare arm crossed the sterile field.
  ko: 맨살 팔이 멸균 필드를 가로질렀어요.
  chunks: Your bare arm / crossed / the sterile field / .
  goal: 1 · tag: 오염 지적 · icon: siren
  why: Your bare arm crossed…로 무엇이 어디를 가로질렀는지 짧게 말해요. 맨살은 멸균이 아니라서 넘어가면 오염이에요.
  distractorsKo: ['맨살 팔이 메이요 스탠드를 가로질렀어요.', '맨살 손이 멸균 필드에 닿았어요.']
  blank: bare ← ['bare', 'long', 'tired', 'wrinkled']
  decoy: with the curtain
    decoy@0: with the curtain crossed the sterile field.
    decoy@1: Your bare arm with the curtain the sterile field.
    decoy@2: Your bare arm crossed with the curtain.

### 11.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Step back and regown before you touch anything.
  ko: 무엇이든 만지기 전에 물러서서 재가운하세요.
  chunks: Step back / and regown / before you touch / anything / .
  goal: 2 · tag: 수습 지시 · icon: redo
  why: Step back and…으로 먼저 물러서는 동작을 말해요. before you touch anything이 그동안 아무것도 만지지 말라는 범위예요.
  distractorsKo: ['만지기 전에 물러서서 다시 스크럽하세요.', '무엇이든 만지기 전에 물러서서 제 지시를 기다리세요.']
  blank: regown ← ['reglove', 'rescrub', 'regown', 'recount']
  decoy: and recount
    decoy@0: and recount and regown before you touch anything.
    decoy@1: Step back and recount before you touch anything.
    decoy@2: Step back and regown and recount anything.
    decoy@3: Step back and regown before you touch and recount.

### 11.3 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: We'll recover the field where you brushed it.
  ko: 스친 자리는 저희가 다시 무균 상태로 되돌릴게요.
  chunks: We'll recover / the field / where you brushed it / .
  goal: 2 · tag: 필드 처리 · icon: bandage
  why: We'll…로 내가 하겠다는 말이라 상대 부담을 덜어요. where you brushed it은 닿은 자리를 짚어요.
  distractorsKo: ['스친 자리가 어디까지였는지 저희가 짚어 볼게요.', '스친 자리 둘레도 저희가 함께 살펴볼게요.']
  blank: where ← ['when', 'where', 'why', 'how']
  decoy: after you touched it
    decoy@0: after you touched it the field where you brushed it.
    decoy@1: We'll recover after you touched it where you brushed it.
    decoy@2: We'll recover the field after you touched it.
검토 B가 본 옛 값:
  en: We'll recover the field where you brushed it.
  ko: 당신이 스친 자리를 다시 회복시킬게요.
  chunks: We'll recover / the field / where you brushed it / .
  goal: 2 · tag: 필드 처리 · icon: bandage
  why: We'll…로 내가 하겠다는 말이라 상대 부담을 덜어요. where you brushed it은 닿은 자리를 짚어요.
  distractorsKo: ['스친 자리가 어디까지였는지 짚어 볼게요.', '덮은 자리 둘레도 함께 살펴볼게요.']
  blank: where ← ['when', 'where', 'why', 'how']
  decoy: after you touched it

### 11.4 — B와 다른 필드: 없음
지금:
  en: Step back before your bare arm crosses the field again.
  ko: 맨살 팔이 필드를 다시 가로지르기 전에 물러서세요.
  chunks: Step back / before your bare arm / crosses the field / again / .
  goal: 1 · tag: 물러서기 · icon: shield
  why: Step back before…는 어떤 일이 다시 일어나기 전에 물러서라는 틀이에요. again이 한 번 넘은 일이 반복되지 않게 하라는 뜻이에요.
  distractorsKo: ['맨살 팔이 필드를 다시 가로지르기 전에 방 밖으로 나가세요.', '맨살 팔이 드레이프에 닿기 전에 물러서세요.']
  blank: before ← ['because', 'while', 'until', 'before']
  decoy: before your gloved hand
    decoy@0: before your gloved hand before your bare arm crosses the field again.
    decoy@1: Step back before your gloved hand crosses the field again.
    decoy@2: Step back before your bare arm before your gloved hand again.
    decoy@3: Step back before your bare arm crosses the field before your gloved hand.

### 뉘앙스 11·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-bare
    - w-cross
    - w-field
    cue: 'Colleague, not yet gowned: ''My bare arm just swept across the sterile field.'''
    scale:
    - Nothing touched it, so the field is still fine.
    - That field is contaminated, so we'll set it up again.
    - It's a disaster, so we'll cancel the whole case.
    answerAt: 1
    why: 가운을 입기 전의 맨팔이 멸균 필드 위를 지나갔다면 그 필드는 오염으로 봐요. 아무 일 없다고 넘기지도, 수술 전체를 취소할 만큼 키우지도 않아요. 오염된 범위가 분명하지 않으면 기관 정책에 따라 필드를 다시 세팅해요.
    example: Your bare arm crossed it, so we have to set the field up again.
    exKo: 맨팔이 지나갔으니 필드를 다시 세팅해야 해요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-bare
    - w-cross
    - w-field
    cue: 'Colleague, not yet gowned: ''My bare arm just swept across the sterile field.'''
    scale:
    - Nothing touched it, so the field is still fine.
    - That field is contaminated, so we'll set it up again.
    - It's a disaster, so we'll cancel the whole case.
    answerAt: 1
    why: 가운을 입기 전의 맨팔이 멸균 필드 위를 지나갔다면 그 필드는 오염으로 봐요. 아무 일 없다고 넘기지도, 수술 전체를 취소할 만큼 키우지도 않고 필드를 다시 세팅해요.
    example: Your bare arm crossed it, so we have to set the field up again.
    exKo: 맨팔이 지나갔으니 필드를 다시 세팅해야 해요.

### 뉘앙스 11·1 context — B와 같음
지금:
    kind: context
    words:
    - w-field
    word: field
    ko: 필드
    scenes:
    - who: 신규 간호사에게
      icon: me
      en: The sterile field is everything on the draped table, so keep your arms off it until you're gowned.
      ok: true
    - who: 수술 기록
      icon: board
      en: Field contaminated by unsterile contact, replaced per policy.
      ok: true
    - who: 스크럽테크에게
      icon: me
      en: The field is the sterile area on the table, and anything unsterile crossing it contaminates it.
      ok: false
      fix: Your arm crossed the field, so we'll reset it.
    why: 뜻은 셋 다 '멸균 필드'예요. 신규에게는 어디까지가 필드인지 알려 주는 게 맞지만, 이미 아는 스크럽테크에게 정의부터 다시 말하면 어색해요. 필요한 것만 짧게 말해요.

### 뉘앙스 11·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-step
    - w-back
    - w-field
    who: 간호사 → 동료 · 가운 입기 전 필드 위로 손을 뻗은 뒤
    icon: me
    before:
    - ''
    - No harm done, go ahead and glove up.
    - ''
    options:
    - Step back first, because that field has to be reset.
    - No harm done, go ahead and glove up.
    - Tell the team once the case is over.
    answer: Step back first, because that field has to be reset.
    notes:
      Step back first, because that field has to be reset.: 오염된 필드는 그대로 두고 일할 수 없어서 먼저 물러서고 다시 세팅한다.
      No harm done, go ahead and glove up.: 맨팔이 지나간 필드는 이미 오염이라 장갑을 끼고 이어 가면 안 된다.
      Tell the team once the case is over.: 수술이 끝난 뒤에 알리면 이미 오염된 필드로 수술을 진행한 뒤다.
    why: 오염이 생기면 일을 이어 가기 전에 먼저 알리고 물러서요. 아무 일 없다고 하거나 끝난 뒤로 미루지 않아요.
    ko: 먼저 물러서세요, 그 필드는 다시 세팅해야 해요

### order 11 — B와 다름
지금:
  ko 착용 중 필드 접촉 4문장 순서 · why 맨살 팔이 넘었다고 알리고, 물러서서 재가운하게 하고, 그동안 스친 자리를 처리하고, 재가운 뒤에 다시 들어오게 해요.
  - Your bare arm crossed the sterile field. | 맨살 팔이 멸균 필드를 가로질렀어요 | 지적
  - Step back and regown before you touch anything. | 무엇이든 만지기 전에 물러서서 재가운하세요 | 수습
  - While you do that, we'll recover the field where you brushed it. | 그동안 스친 자리는 저희가 다시 무균 상태로 되돌릴게요 | 처리
  - Once you're regowned, you can step back in. | 재가운하면 다시 들어오셔도 돼요 | 복귀
검토 B가 본 옛 order:
  ko 착용 중 필드 접촉 4문장 순서 · why 맨살 팔이 넘었다고 알리고, 물러서서 재가운하게 하고, 그동안 스친 자리를 처리하고, 재가운 뒤에 다시 들어오게 해요.
  - Your bare arm crossed the sterile field. | 맨살 팔이 멸균 필드를 가로질렀어요 | 지적
  - Step back and regown before you touch anything. | 무엇이든 만지기 전에 물러서서 재가운하세요 | 수습
  - While you do that, we'll recover the field where you brushed it. | 그동안 스친 자리를 다시 덮을게요 | 처리
  - Once you're regowned, you can step back in. | 재가운하면 다시 들어오셔도 돼요 | 복귀

## 12. 손 상처·피부염 상태 — seed 바뀜, 전부 실음
- persona: Emma Sullivan (스크럽테크) · mood worried · 신중하고 배려심 있음 · 들어가도 되는지 묻는다 · role colleague
- tagline: I've got a small cut on my hand—can I still scrub in?
- brief: 손에 상처가 있는 동료가 스크럽에 들어갈지 규정과 담당자 판단으로 정하도록 도우세요.
- goals: ['손 상처가 무균에 미치는 위험을 설명한다', '규정을 확인하고 담당자 판단으로 연결한다']
- keyPhrases: ['An open lesion is a route for contamination.', 'With an open cut, you may need to sit this case out.', "Let's check policy before you scrub in."]
- 바뀐 seed 필드: persona.sub, persona.mood, persona.speakingStyle, tagline, brief, goals
  - 옛 persona: 선임 순회간호사 · neutral · 신중하고 배려심 있음 · 안전 규정을 설명한다
  - 옛 tagline: You've got an open cut on your hand, so let's talk about whether you should scrub in.
  - 옛 brief: 손 상처나 피부염 상태에서 수술 참여 여부를 판단하세요.
  - 옛 goals: ['손 상처가 무균에 미치는 위험을 평가한다', '참여 여부와 보호 조치를 결정한다']

### 12.0 — B와 다른 필드: 없음
지금:
  en: You've got an open cut on your hand, so let's talk about whether you should scrub in.
  ko: 손에 열린 상처가 있으니, 스크럽에 들어갈지 이야기해 봅시다.
  chunks: You've got / an open cut / on your hand, / so let's talk / about whether / you should scrub in / .
  goal: 1 · tag: 상태 확인 · icon: bandage
  why: You've got…, so…로 사실을 말하고 so로 이야기를 이어요. whether로 아직 결정이 안 났다는 열린 질문이에요.
  distractorsKo: ['팔에 열린 상처가 있으니, 스크럽에 들어갈지 이야기해 봅시다.', '손에 난 상처가 어디까지 벌어졌는지 저한테 보여 주세요.']
  blank: cut ← ['bruise', 'mole', 'scar', 'cut']
  decoy: a long nail
    decoy@0: a long nail an open cut on your hand, so let's talk about whether you should scrub in.
    decoy@1: You've got a long nail on your hand, so let's talk about whether you should scrub in.
    decoy@2: You've got an open cut a long nail so let's talk about whether you should scrub in.
    decoy@3: You've got an open cut on your hand, a long nail about whether you should scrub in.
    decoy@4: You've got an open cut on your hand, so let's talk a long nail you should scrub in.
    decoy@5: You've got an open cut on your hand, so let's talk about whether a long nail.

### 12.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: An open lesion is a route for contamination.
  ko: 열린 병변은 오염의 경로가 돼요.
  chunks: An open lesion / is a route / for contamination / .
  goal: 1 · tag: 위험 설명 · icon: siren
  why: A is a route for B는 A가 B가 지나가는 길이라는 비유 표현이에요. open이 덮이지 않은 상태를 알려요.
  distractorsKo: ['짓무른 피부도 열린 병변이에요.', '열린 병변은 손에도 팔에도 생겨요.']
  blank: open ← ['inner', 'oval', 'open', 'old']
  decoy: of infection
    decoy@0: of infection is a route for contamination.
    decoy@1: An open lesion of infection for contamination.
    decoy@2: An open lesion is a route of infection.

### 12.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: With an open cut, you may need to sit this case out.
  ko: 손에 열린 상처가 있으면 이번 케이스는 빠지셔야 할 수도 있어요.
  chunks: With an open cut, / you may need / to sit / this case out / .
  goal: 2 · tag: 참여 제한 · icon: shield
  why: With an open cut,으로 무엇 때문인지 먼저 밝히고, may need to로 빠질 수도 있다고만 말해 최종 판단은 규정과 담당자에게 남겨요. sit…out은 이번 일에서 빠진다는 표현이에요.
  distractorsKo: ['손에 열린 상처가 있으면 오늘 하루는 빠지셔야 할 수도 있어요.', '스크럽에 들어갈 수 있는지는 규정과 담당자가 정해요.']
  blank: case ← ['case', 'room', 'team', 'floor']
  decoy: With a small bruise,
    decoy@0: With a small bruise, you may need to sit this case out.
    decoy@1: With an open cut, With a small bruise, to sit this case out.
    decoy@2: With an open cut, you may need With a small bruise, this case out.
    decoy@3: With an open cut, you may need to sit With a small bruise,.
검토 B가 본 옛 값:
  en: Cover it, or you may need to sit this case out.
  ko: 덮으시거나, 이번 케이스는 빠지셔야 할 수도 있어요.
  chunks: Cover it, / or you may need / to sit / this case out / .
  goal: 2 · tag: 선택지 제시 · icon: shield
  why: Cover it, or…으로 먼저 덮는 방법을 보이고 or로 못 덮을 때를 말해요. may need to로 단정하지 않고 정책에 따를 여지를 남겨요.
  distractorsKo: ['덮으시거나, 이번 케이스는 바깥 역할을 맡으셔야 할 수도 있어요.', '덮을 자리 둘레를 소독하고 물기를 잘 말리세요.']
  blank: case ← ['case', 'room', 'team', 'floor']
  decoy: to scrub

### 12.3 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Let's check policy before you scrub in.
  ko: 스크럽에 들어가기 전에 규정을 확인합시다.
  chunks: Let's check policy / before / you scrub in / .
  goal: 2 · tag: 규정 확인 · icon: pushpin
  why: Let's check…로 같이 확인하자는 권유예요. 덮어도 되는지는 개인이 아니라 정책이 정해요.
  distractorsKo: ['스크럽에 들어가기 전에 일정을 확인합시다.', '규정에 맞춰 덮을지 빠질지 같이 정합시다.']
  blank: policy ← ['schedule', 'policy', 'chart', 'roster']
  decoy: Let's check your schedule
    decoy@0: Let's check your schedule before you scrub in.
    decoy@1: Let's check policy Let's check your schedule you scrub in.
    decoy@2: Let's check policy before Let's check your schedule.
검토 B가 본 옛 값:
  en: Let's check policy before you scrub in.
  ko: 스크럽에 들어가기 전에 규정을 확인합시다.
  chunks: Let's check policy / before you / scrub in / .
  goal: 2 · tag: 규정 확인 · icon: pushpin
  why: Let's check…로 같이 확인하자는 권유예요. 덮어도 되는지는 개인이 아니라 정책이 정해요.
  distractorsKo: ['스크럽에 들어가기 전에 일정을 확인합시다.', '규정에 맞춰 덮을지 빠질지 같이 정합시다.']
  blank: policy ← ['schedule', 'policy', 'chart', 'roster']
  decoy: your schedule

### 12.4 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: If the policy says no, you should sit this case out.
  ko: 규정상 안 된다고 하면 이번 케이스는 빠지셔야 해요.
  chunks: If the policy / says no, / you should / sit this case out / .
  goal: 2 · tag: 조건 판단 · icon: shield
  why: If…, you should…로 조건에 따른 결론을 말해요. 손에 상처가 있을 때 스크럽에 들어갈 수 있는지는 규정과 담당자가 판단해요.
  distractorsKo: ['시간상 안 된다고 하면 이번 케이스는 빠지셔야 해요.', '규정상 안 된다고 하면 이번 케이스는 제가 대신 들어갈게요.']
  blank: sit ← ['stay', 'step', 'miss', 'sit']
  decoy: If the surgeon
    decoy@0: If the surgeon says no, you should sit this case out.
    decoy@1: If the policy If the surgeon you should sit this case out.
    decoy@2: If the policy says no, If the surgeon sit this case out.
    decoy@3: If the policy says no, you should If the surgeon.
검토 B가 본 옛 값:
  en: If you can't cover the cut, you should sit this case out.
  ko: 상처를 덮을 수 없다면 이번 케이스는 빠지셔야 해요.
  chunks: If you can't cover / the cut, / you should / sit this case out / .
  goal: 2 · tag: 조건 판단 · icon: shield
  why: If you can't…, you should…로 조건에 따른 결론을 말해요. 덮을 수 없는 상처는 오염의 길이 열려 있다는 뜻이에요.
  distractorsKo: ['상처를 덮을 수 없다면 이번 케이스는 제가 대신 들어갈게요.', '상처가 있으면 이번 케이스 전에 손부터 보여야 해요.']
  blank: cover ← ['wash', 'feel', 'find', 'cover']
  decoy: If you can't reach

### 뉘앙스 12·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-cut
    - w-policy
    - w-scrub
    cue: 'Colleague at the locker: ''I''ve got a small cut on my hand, what should I do?'''
    scale:
    - Let's look at what the policy says.
    - You can probably scrub in with it covered.
    - You're fine, just scrub in like normal.
    answerAt: 0
    why: 손에 상처가 있을 때 스크럽에 들어가도 되는지는 간호사 한 사람이 정하는 일이 아니라 기관 정책과 담당자의 판단에 달려 있어요. 괜찮을 거라고 단정하지 말고 정책이 뭐라고 하는지 먼저 같이 보자고 말해요.
    example: Let's look at the policy together before you scrub in.
    exKo: 스크럽에 들어가기 전에 같이 규정을 봅시다.

### 뉘앙스 12·1 context — B와 다름
지금:
    kind: context
    words:
    - w-policy
    word: policy
    ko: 규정
    scenes:
    - who: 스크럽테크에게
      icon: me
      en: Our policy on hand injuries is on the board, so let's look at it together.
      ok: true
    - who: 수술 기록
      icon: board
      en: Hand lesion reviewed per policy before scrub.
      ok: true
    - who: 신규 간호사에게
      icon: me
      en: Per policy, non-intact skin on the hands precludes scrub participation.
      ok: false
      fix: Our policy says a cut on your hand can keep you out of the scrub, so let's check what it says.
    why: 뜻은 셋 다 '기관의 규정'이에요. 숙련된 동료나 기록에서는 짧게 써도 통하지만, 신규 간호사에게 'non-intact skin(온전하지 않은 피부)'·'preclude' 같은 딱딱한 표현으로 말하면 무슨 뜻인지 와닿지 않아요. 상처가 있으면 어떻게 되는지를 쉬운 말로 풀어 줘요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-policy
    word: policy
    ko: 규정
    scenes:
    - who: 스크럽테크에게
      icon: me
      en: Our policy on hand injuries is on the board, so let's look at it together.
      ok: true
    - who: 수술 기록
      icon: board
      en: Hand lesion reviewed per policy before scrub.
      ok: true
    - who: 신규 간호사에게
      icon: me
      en: Per policy, non-intact skin on the hands precludes scrub participation.
      ok: false
      fix: Our policy says a cut on your hand can keep you out of the scrub, so let's check what it says.
    why: 뜻은 셋 다 '기관의 규정'이에요. 숙련된 동료나 기록에서는 짧게 써도 통하지만, 신규 간호사에게 '손상되지 않은 피부' 같은 딱딱한 표현으로 말하면 무슨 뜻인지 와닿지 않아요. 상처가 있으면 어떻게 되는지를 쉬운 말로 풀어 줘요.

### 뉘앙스 12·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-check
    - w-policy
    - w-scrub
    who: 간호사 → 동료 · 손에 상처가 있다고 할 때
    icon: me
    before:
    - ''
    - It's only a small cut, so just go ahead and scrub in.
    - ''
    options:
    - It's only a small cut, so just go ahead and scrub in.
    - Let's look up the policy together before you scrub.
    - Put on two pairs of gloves and nobody will know.
    answer: Let's look up the policy together before you scrub.
    notes:
      Let's look up the policy together before you scrub.: 스크럽 가능 여부는 정책과 담당자 판단에 달려 있어서 함께 확인하자고 연결한다.
      It's only a small cut, so just go ahead and scrub in.: 열린 상처는 오염 경로가 될 수 있어 간호사가 그냥 들어가라고 정할 수 없다.
      Put on two pairs of gloves and nobody will know.: 숨기자는 말은 환자 안전과 정직한 보고에 어긋난다.
    why: 상처가 있는 손으로 스크럽에 들어갈지는 정책과 담당자가 정해요. 간호사는 그냥 들어가라고 하거나 숨기자고 하지 않고 정책을 같이 확인하자고 연결해요.
    ko: 스크럽하기 전에 같이 규정을 찾아봅시다

### order 12 — B와 다름
지금:
  ko 손 상처 4문장 순서 · why 손의 상처를 짚고, 병변이 오염의 길이라고 설명하고, 규정을 확인하자고 한 뒤, 그 규정이 안 된다고 하면 빠지라고 해요.
  - You've got an open cut on your hand. | 손에 열린 상처가 있어요 | 확인
  - An open lesion is a route for contamination. | 열린 병변은 오염의 경로가 돼요 | 설명
  - Let's check policy before you scrub in. | 스크럽에 들어가기 전에 규정을 확인합시다 | 규정
  - If that policy says no, you should sit this case out. | 규정상 안 된다고 하면 이번 케이스는 빠지셔야 해요 | 결론
검토 B가 본 옛 order:
  ko 손 상처 4문장 순서 · why 손의 상처를 알리고, 병변이 오염의 길이라고 설명하고, 규정을 확인하자고 한 뒤, 그 규정이 안 된다고 하면 빠지라고 해요.
  - You've got an open cut on your hand. | 손에 열린 상처가 있어요 | 확인
  - An open lesion is a route for contamination. | 열린 병변은 오염의 경로가 돼요 | 설명
  - Let's check policy before you scrub in. | 스크럽에 들어가기 전에 규정을 확인합시다 | 규정
  - If that policy says no, you should sit this case out. | 규정상 안 된다고 하면 이번 케이스는 빠지셔야 해요 | 결론

## 13. 장시간 수술 장갑 교체
- persona: Lucas Bright (스크럽테크) · mood neutral · 계획적이고 꼼꼼함 · 시간을 짚어 알린다 · role colleague
- tagline: We're past two hours, so let's swap gloves before the barrier breaks down.
- brief: 장시간 수술에서 주기적으로 장갑을 교체하도록 관리하세요.
- goals: ['정해진 주기에 맞춰 장갑을 교체한다', '교체 중 무균을 유지한다']
- keyPhrases: ['Gloves lose integrity after long wear, time to change.', "I'll open a fresh pair, and someone sterile can glove you.", "Let's set a reminder for the next glove change."]

### 13.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: I'll open a fresh pair, and someone sterile can glove you.
  ko: 새 장갑을 열어 드릴 테니 멸균 상태인 사람이 끼워 줄 거예요.
  chunks: I'll open / a fresh pair, / and someone sterile / can glove you / .
  goal: 2 · tag: 역할 분담 · icon: handshake2
  why: I'll open…, and someone sterile can…로 내가 할 일과 장갑을 끼워 줄 사람을 나눠 말해요. 가운을 입은 채 장갑만 바꿀 때는 멸균 상태인 사람의 도움을 받아 껴요.
  distractorsKo: ['새 장갑을 열어 드릴 테니 두 손은 몸 앞에 모으고 계세요.', '벗으신 장갑은 제가 오염물 통에 따로 모아 버릴게요.']
  blank: open ← ['close', 'count', 'open', 'label']
  decoy: a spare cap,
    decoy@0: a spare cap, a fresh pair, and someone sterile can glove you.
    decoy@1: I'll open a spare cap, and someone sterile can glove you.
    decoy@2: I'll open a fresh pair, a spare cap, can glove you.
    decoy@3: I'll open a fresh pair, and someone sterile a spare cap,.
검토 B가 본 옛 값:
  en: I'll open a fresh pair and you reglove closed.
  ko: 새 장갑을 열어 드릴 테니 폐쇄식으로 다시 끼세요.
  chunks: I'll open / a fresh pair / and you reglove / closed / .
  goal: 2 · tag: 역할 분담 · icon: handshake2
  why: I'll…and you…로 내가 할 일과 상대가 할 일을 나눠요. closed는 폐쇄식으로 다시 낀다는 방식이에요.
  distractorsKo: ['새 장갑을 열 테니 손은 몸 앞에 모으고 계세요.', '벗으신 장갑은 오염물 통에 따로 버릴게요.']
  blank: open ← ['close', 'count', 'open', 'check']
  decoy: a spare cap

### 13.3 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Let's set a reminder for the next glove change.
  ko: 다음 장갑 교체를 위해 알림을 맞춰 둡시다.
  chunks: Let's set / a reminder / for / the next glove change / .
  goal: 1 · tag: 다음 계획 · icon: calendar
  why: Let's set A for B는 B를 위해 A를 정해 두자는 틀이에요. 다음 교체 시점을 잊지 않게 해요.
  distractorsKo: ['다음 교체 때 쓸 장갑을 카트 위에 올려 둡시다.', '다음 장갑 교체 때는 제가 장갑을 열게요.']
  blank: reminder ← ['rule', 'break', 'reminder', 'menu']
  decoy: the last glove change
    decoy@0: the last glove change a reminder for the next glove change.
    decoy@1: Let's set the last glove change for the next glove change.
    decoy@2: Let's set a reminder the last glove change the next glove change.
    decoy@3: Let's set a reminder for the last glove change.
검토 B가 본 옛 값:
  en: Let's set a reminder for the next glove change.
  ko: 다음 장갑 교체를 위해 알림을 맞춰 둡시다.
  chunks: Let's set / a reminder / for the next / glove change / .
  goal: 1 · tag: 다음 계획 · icon: calendar
  why: Let's set A for B는 B를 위해 A를 정해 두자는 틀이에요. 다음 교체 시점을 잊지 않게 해요.
  distractorsKo: ['다음 교체 때 쓸 장갑을 카트 위에 올려 둡시다.', '다음 장갑 교체 때는 제가 장갑을 열게요.']
  blank: reminder ← ['rule', 'break', 'reminder', 'menu']
  decoy: for the last

## 14. 가운 사이즈 부적합 — seed 바뀜, 전부 실음
- persona: Mia Foster (순회간호사) · mood neutral · 실용적임 · 필요를 바로 말한다 · role colleague
- tagline: This gown's too small to wrap fully, so let's regown before we go any further.
- brief: 가운 사이즈가 맞지 않으면 무균 유지를 위해 교체하세요.
- goals: ['가운 사이즈 문제로 인한 무균 위험을 판단한다', '적정 사이즈로 교체한다']
- keyPhrases: ["The gown won't close in back, that's a sterility gap.", 'Grab me the next size up.', "Let's regown before we start prepping."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 순회간호사 · neutral · 실용적임 · 필요를 바로 말한다
  - 옛 tagline: This gown's too small to wrap fully, so let's regown before we lose the sterile back.

### 14.0 — B와 다른 필드: en, ko, chunks, distractorsKo, blank
지금:
  en: This gown's too small to wrap fully, so let's regown before we go any further.
  ko: 이 가운은 너무 작아서 완전히 감쌀 수 없으니, 더 진행하기 전에 재가운합시다.
  chunks: This gown's too small / to wrap fully, / so let's regown / before we go / any further / .
  goal: 1 · tag: 교체 제안 · icon: redo
  why: so let's…before…로 원인에 이어 바로 할 일과 그 시한을 말해요. 가운이 몸을 다 감싸지 못하면 멸균 범위를 지킬 수 없어서 바로 바꿔요.
  distractorsKo: ['이 가운은 끈이 떨어져 나가서 완전히 감쌀 수 없으니, 더 진행하기 전에 재가운합시다.', '이 가운은 너무 작으니, 더 진행하기 전에 필드에서 한 걸음 물러섭시다.']
  blank: regown ← ['rescrub', 'regown', 'retie', 'recount']
  decoy: to carry easily,
    decoy@0: to carry easily, to wrap fully, so let's regown before we go any further.
    decoy@1: This gown's too small to carry easily, so let's regown before we go any further.
    decoy@2: This gown's too small to wrap fully, to carry easily, before we go any further.
    decoy@3: This gown's too small to wrap fully, so let's regown to carry easily, any further.
    decoy@4: This gown's too small to wrap fully, so let's regown before we go to carry easily,.
검토 B가 본 옛 값:
  en: This gown's too small to wrap fully, so let's regown before we lose the sterile back.
  ko: 이 가운은 너무 작아서 완전히 감쌀 수 없으니, 뒤쪽 멸균을 잃기 전에 재가운합시다.
  chunks: This gown's too small / to wrap fully, / so let's regown / before we lose / the sterile back / .
  goal: 1 · tag: 교체 제안 · icon: redo
  why: so let's…before…로 원인에 이어 바로 할 일과 그 시한을 말해요. 가운이 몸을 다 감싸지 못하면 멸균 범위를 지킬 수 없어서 바로 바꿔요.
  distractorsKo: ['이 가운은 끈이 떨어져 나가서 완전히 감쌀 수 없으니, 뒤쪽 멸균을 잃기 전에 재가운합시다.', '이 가운은 너무 작으니, 재가운하기 전에 필드에서 한 걸음 물러섭시다.']
  blank: sterile ← ['loose', 'sterile', 'short', 'paper']
  decoy: to carry easily,

### 14.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The gown won't close in back, that's a sterility gap.
  ko: 가운이 뒤에서 여며지지 않아요, 그건 멸균 상태의 틈이에요.
  chunks: The gown / won't close / in back, / that's a sterility gap / .
  goal: 1 · tag: 상태 판정 · icon: magnify
  why: that's a…로 앞 상황을 하나의 이름으로 판정해요. sterility gap은 멸균이 끊긴 틈이라는 뜻이에요.
  distractorsKo: ['가운 끈이 풀렸어요, 그건 멸균 상태의 틈이에요.', '가운 뒤쪽은 입는 사람이 직접 볼 수 없는 쪽이에요.']
  blank: gap ← ['gap', 'rule', 'test', 'habit']
  decoy: that's a size chart
    decoy@0: that's a size chart won't close in back, that's a sterility gap.
    decoy@1: The gown that's a size chart in back, that's a sterility gap.
    decoy@2: The gown won't close that's a size chart that's a sterility gap.
    decoy@3: The gown won't close in back, that's a size chart.

### 14.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Grab me the next size up.
  ko: 다음 큰 사이즈를 가져다주세요.
  chunks: Grab me / the next size / up / .
  goal: 2 · tag: 물품 요청 · icon: handshake2
  why: Grab me A는 가져다 달라는 가벼운 부탁이에요. the next size up은 지금보다 한 치수 큰 것을 뜻해요.
  distractorsKo: ['다음 큰 사이즈가 있나 봐 주세요.', '다음 큰 사이즈를 받으면 제가 입을게요.']
  blank: size ← ['row', 'size', 'shelf', 'level']
  decoy: the blue pack
    decoy@0: the blue pack the next size up.
    decoy@1: Grab me the blue pack up.
    decoy@2: Grab me the next size the blue pack.

### 14.3 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's regown before we start prepping.
  ko: 준비를 시작하기 전에 재가운합시다.
  chunks: Let's regown / before we start / prepping / .
  goal: 2 · tag: 시점 지시 · icon: calendar
  why: before we start…는 어떤 일을 시작하기 전이라는 시점이에요. prepping은 피부 준비 같은 수술 전 준비예요.
  distractorsKo: ['카운트를 시작하기 전에 재가운합시다.', '준비물을 펼치기 전에 재가운합시다.']
  blank: prepping ← ['prepping', 'closing', 'leaving', 'resting']
  decoy: before we call
    decoy@0: before we call before we start prepping.
    decoy@1: Let's regown before we call prepping.
    decoy@2: Let's regown before we start before we call.

### 14.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo, blank
지금:
  en: Grab a bigger gown so the back wraps all the way around.
  ko: 뒤가 끝까지 감싸지도록 더 큰 가운을 가져오세요.
  chunks: Grab a bigger gown / so the back / wraps / all the way around / .
  goal: 2 · tag: 물품 요청 · icon: handshake2
  why: Grab A so…로 가져올 것과 그 이유를 한 문장에 묶어요. wraps all the way around는 가운이 뒤까지 완전히 감싸야 한다는 뜻이에요.
  distractorsKo: ['뒤가 끝까지 감싸지도록 가운을 하나 더 가져오세요.', '앞이 끝까지 감싸지도록 더 큰 가운을 가져오세요.']
  blank: bigger ← ['thinner', 'cleaner', 'darker', 'bigger']
  decoy: Grab a bigger drape
    decoy@0: Grab a bigger drape so the back wraps all the way around.
    decoy@1: Grab a bigger gown Grab a bigger drape wraps all the way around.
    decoy@2: Grab a bigger gown so the back Grab a bigger drape all the way around.
    decoy@3: Grab a bigger gown so the back wraps Grab a bigger drape.
검토 B가 본 옛 값:
  en: Grab a bigger gown before we lose the sterile back again.
  ko: 뒤쪽 멸균을 다시 잃기 전에 더 큰 가운을 가져오세요.
  chunks: Grab a bigger gown / before we lose / the sterile back / again / .
  goal: 2 · tag: 물품 요청 · icon: handshake2
  why: Grab A before…로 가져올 것과 그 시한을 한 문장에 묶어요. again이 앞서 한 번 잃었다는 걸 알려요.
  distractorsKo: ['뒤쪽 멸균을 다시 잃기 전에 지금 가운을 벗을게요.', '뒤쪽 멸균을 다시 잃기 전에 새 팩을 열 준비를 하세요.']
  blank: bigger ← ['thinner', 'longer', 'darker', 'bigger']
  decoy: Grab a bigger drape

### 뉘앙스 14·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-small
    - w-wrap
    - w-size
    cue: 'Colleague, tying up: ''The back of the gown won''t meet, there''s a gap down my spine.'''
    scale:
    - It's a bit snug, so just wear it.
    - It's too small, so we'll swap to a larger size.
    - It's too small, so we'll cancel the case.
    answerAt: 1
    why: 뒤가 맞닿지 않는 가운은 멸균이 아닌 면이 드러나는 틈이 생겨서 입을 수 없어요. 억지로 입자고 넘기지도, 수술을 취소할 만큼 일을 키우지도 않고 더 큰 사이즈로 바꿔요.
    example: It won't wrap all the way around, so I need a bigger size.
    exKo: 끝까지 감기지 않으니 더 큰 사이즈가 필요해요.

### 뉘앙스 14·1 context — B와 같음
지금:
    kind: context
    words:
    - w-regown
    word: regown
    ko: 가운을 다시 입다
    scenes:
    - who: 이송 직원에게
      icon: me
      en: Give me a minute, I have to regown before we go on.
      ok: false
      fix: Give me a minute, I need to put on a new sterile gown.
    - who: 순회간호사에게
      icon: me
      en: This gown is too small, so I need to regown, can you open the next size?
      ok: true
    - who: 수술 기록
      icon: board
      en: Regowned in larger size, sterility maintained.
      ok: true
    why: 뜻은 셋 다 '가운을 다시 입다'예요. 수술실 안에서는 regown이 통하지만, 수술실 용어가 낯선 이송 직원에게는 무슨 일을 하는지 알기 어려워요. 새 멸균 가운으로 갈아입는다는 말로 풀어 줘요.

### 뉘앙스 14·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-gap
    - w-close
    - w-size
    who: 간호사 → 동료 · 뒤가 안 맞는 가운
    icon: me
    before:
    - ''
    - Just tie it as tightly as you can and it will hold fine.
    - ''
    options:
    - That gap won't close, so let's switch to a bigger gown.
    - Just tie it as tightly as you can and it will hold fine.
    - Pin the back together and keep going.
    answer: That gap won't close, so let's switch to a bigger gown.
    notes:
      That gap won't close, so let's switch to a bigger gown.: 가운 뒤의 틈은 멸균이 아닌 면이 드러나는 것이라 큰 사이즈로 바꾼다.
      Just tie it as tightly as you can and it will hold fine.: 끈을 세게 묶어도 모자란 폭이 생기지는 않아서 틈이 남는다.
      Pin the back together and keep going.: 핀으로 고정해도 멸균 가운이 아니게 되고 찔릴 위험까지 생긴다.
    why: 가운이 작아서 생기는 틈은 묶거나 핀으로 메울 수 없어요. 더 큰 사이즈로 바꿔요.
    ko: 틈이 닫히지 않으니 더 큰 가운으로 바꿔요

### order 14 — B와 같음
지금:
  ko 가운 사이즈 부적합 4문장 순서 · why 가운이 작아 뒤가 안 닫힌다고 하고, 멸균 틈이라서 재가운하자고 하고, 큰 사이즈를 요청한 뒤, 입고 나서 준비를 시작해요.
  - This gown's too small to wrap fully, so the back won't close. | 가운이 너무 작아 감쌀 수 없어서 뒤가 안 닫혀요 | 상태
  - That's a sterility gap, so let's regown. | 그건 멸균 틈이니 재가운합시다 | 판정
  - Grab me the next size up. | 다음 큰 사이즈를 가져다주세요 | 요청
  - Once I'm regowned, we can start prepping. | 재가운하고 나면 준비를 시작해도 돼요 | 준비

## 15. 수술 중 장갑 관통 — seed 바뀜, 전부 실음
- persona: Daniel Reed (순회간호사) · mood neutral · 침착하게 돕는다 · 필요한 것을 짧게 묻는다 · role colleague
- tagline: Your glove's torn—what do you need from me?
- brief: 수술 중 장갑 관통을 즉시 교체하고 보고하도록 대응하세요.
- goals: ['관통 즉시 장갑을 교체하고 필드를 보호한다', '사건을 보고하고 기록한다']
- keyPhrases: ['My glove is torn, I need to reglove immediately.', "I'll step back from the wound while I change.", 'We need to document this glove breach.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 스크럽테크 · neutral · 위기에 침착함 · 지시를 명확히 내린다
  - 옛 tagline: My glove just tore against the retractor, break scrub and get me a new pair now.

### 15.0 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: My glove just tore against the retractor, I'm stepping back, get me a new pair now.
  ko: 견인기에 장갑이 찢어졌어요, 물러날 테니 지금 새 장갑을 주세요.
  chunks: My glove just tore / against the retractor, / I'm stepping back, / get me / a new pair now / .
  goal: 1 · tag: 즉시 교체 · icon: siren
  why: My glove just tore…, I'm…, get me…로 일어난 일과 물러남, 바로 필요한 것을 차례로 이어요. now로 미루지 않는다는 점을 알려요.
  distractorsKo: ['겸자에 장갑이 찢어졌어요, 물러날 테니 지금 새 장갑을 주세요.', '견인기에 장갑이 젖었어요, 물러날 테니 지금 새 장갑을 주세요.']
  blank: glove ← ['gown', 'apron', 'glove', 'drape']
  decoy: a new drape now
    decoy@0: a new drape now against the retractor, I'm stepping back, get me a new pair now.
    decoy@1: My glove just tore a new drape now I'm stepping back, get me a new pair now.
    decoy@2: My glove just tore against the retractor, a new drape now get me a new pair now.
    decoy@3: My glove just tore against the retractor, I'm stepping back, a new drape now a new pair now.
    decoy@4: My glove just tore against the retractor, I'm stepping back, get me a new drape now.
검토 B가 본 옛 값:
  en: My glove just tore against the retractor, break scrub and get me a new pair now.
  ko: 견인기에 장갑이 찢어졌어요, 스크럽을 중단하고 지금 새 장갑을 가져다주세요.
  chunks: My glove just tore / against the retractor, / break scrub / and get me / a new pair now / .
  goal: 1 · tag: 즉시 교체 · icon: siren
  why: My glove just tore…, break scrub and…로 일어난 일과 바로 할 일을 이어요. now로 미루지 않는다는 점을 알려요.
  distractorsKo: ['겸자에 장갑이 찢어졌어요, 스크럽을 중단하고 지금 새 장갑을 가져다주세요.', '견인기에 장갑이 찢어졌어요, 상처 쪽에서 손을 떼고 바로 물러설게요.']
  blank: glove ← ['gown', 'apron', 'glove', 'drape']
  decoy: a new drape now

### 15.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: My glove is torn, I need to reglove immediately.
  ko: 장갑이 찢어져서 즉시 다시 껴야 해요.
  chunks: My glove is torn, / I need / to reglove / immediately / .
  goal: 1 · tag: 즉시 교체 · icon: siren
  why: I need to…immediately로 필요한 행동을 숨김없이 바로 말해요. 찢어진 장갑은 막이 끊겨서 즉시 바꿔요.
  distractorsKo: ['장갑에 피가 스며서 즉시 다시 껴야 해요.', '다시 끼고 손에 상처가 있나 볼게요.']
  blank: torn ← ['dusty', 'small', 'torn', 'foggy']
  decoy: My mask is loose,
    decoy@0: My mask is loose, I need to reglove immediately.
    decoy@1: My glove is torn, My mask is loose, to reglove immediately.
    decoy@2: My glove is torn, I need My mask is loose, immediately.
    decoy@3: My glove is torn, I need to reglove My mask is loose,.

### 15.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, distractorsKo, blank
지금:
  en: I'll step back from the wound while I change.
  ko: 교체하는 동안 저는 상처에서 물러서 있을게요.
  chunks: I'll / step back / from the wound / while I change / .
  goal: 1 · tag: 물러서기 · icon: shield
  why: I'll step back으로 물러나는 사람이 장갑을 바꾸는 나 자신이라고 밝혀요. while I change는 교체하는 동안만이라는 뜻이라 다시 끼면 돌아온다는 게 들려요.
  distractorsKo: ['교체하는 동안 저희 모두 상처에서 물러서 있을게요.', '장갑이 찢어지면 그 안의 손도 노출될 수 있어요.']
  blank: change ← ['chart', 'rest', 'suture', 'change']
  decoy: from the monitor
    decoy@0: from the monitor step back from the wound while I change.
    decoy@1: I'll from the monitor from the wound while I change.
    decoy@2: I'll step back from the monitor while I change.
    decoy@3: I'll step back from the wound from the monitor.
검토 B가 본 옛 값:
  en: Step back from the wound while I change.
  ko: 제가 교체하는 동안 상처에서 물러서 계세요.
  chunks: Step back / from the wound / while I change / .
  goal: 1 · tag: 물러서기 · icon: shield
  why: Step back from A while I change로 상대가 할 일과 그 시간 범위를 정해요. while은 교체하는 동안만이라는 뜻이에요.
  distractorsKo: ['교체하기 전부터 상처에서 물러서 계세요.', '제가 교체하는 동안 필드 전체에서 물러서 계세요.']
  blank: change ← ['rest', 'talk', 'eat', 'change']
  decoy: from the monitor

### 15.3 (keyPhrase) — B와 다른 필드: ko, chunks, distractorsKo
지금:
  en: We need to document this glove breach.
  ko: 이 장갑 파손은 기록해야 해요.
  chunks: We need / to document / this glove breach / .
  goal: 2 · tag: 기록 필요 · icon: pencil
  why: We need to…로 팀이 해야 할 일을 말해요. breach는 장벽이 뚫린 사건이라 기록 대상이에요.
  distractorsKo: ['이 장갑 포장은 기록해야 해요.', '이 장갑 제조번호는 기록해야 해요.']
  blank: document ← ['document', 'replace', 'measure', 'weigh']
  decoy: to measure
    decoy@0: to measure to document this glove breach.
    decoy@1: We need to measure this glove breach.
    decoy@2: We need to document to measure.
검토 B가 본 옛 값:
  en: We need to document this glove breach.
  ko: 이 장갑 위반은 기록해야 해요.
  chunks: We need / to document / this glove / breach / .
  goal: 2 · tag: 기록 필요 · icon: pencil
  why: We need to…로 팀이 해야 할 일을 말해요. breach는 장벽이 뚫린 사건이라 기록 대상이에요.
  distractorsKo: ['이 장갑 포장은 기록해야 해요.', '이 장갑은 폐기물 통에 버려요.']
  blank: document ← ['document', 'replace', 'measure', 'weigh']
  decoy: to measure

### 15.4 — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's get a fresh pair and document the breach right away.
  ko: 새 장갑을 가져와서 바로 파손을 기록합시다.
  chunks: Let's get / a fresh pair / and document / the breach right away / .
  goal: 2 · tag: 교체와 기록 · icon: pencil
  why: Let's…and…right away로 두 가지를 바로 하자는 권유예요. 교체와 기록이 함께 이어지는 일이에요.
  distractorsKo: ['새 장갑을 가져와서 바로 제조번호를 기록합시다.', '새 장갑을 가져와서 바로 시각을 적읍시다.']
  blank: fresh ← ['dusty', 'fresh', 'bent', 'cracked']
  decoy: a second suture
    decoy@0: a second suture a fresh pair and document the breach right away.
    decoy@1: Let's get a second suture and document the breach right away.
    decoy@2: Let's get a fresh pair a second suture the breach right away.
    decoy@3: Let's get a fresh pair and document a second suture.
검토 B가 본 옛 값:
  en: Let's get a fresh pair and document the breach right away.
  ko: 새 장갑을 가져와서 바로 위반 사항을 기록합시다.
  chunks: Let's get / a fresh pair / and document / the breach right away / .
  goal: 2 · tag: 교체와 기록 · icon: pencil
  why: Let's…and…right away로 두 가지를 바로 하자는 권유예요. 교체와 기록이 함께 이어지는 일이에요.
  distractorsKo: ['찢어진 장갑은 안쪽이 밖으로 오게 얼른 벗읍시다.', '새 장갑을 가져와서 바로 교체 시각을 적어 둡시다.']
  blank: fresh ← ['dusty', 'fresh', 'bent', 'cracked']
  decoy: a second suture

### 뉘앙스 15·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-tear
    - w-glove
    - w-step
    cue: Mid-case, you feel your glove tear against the retractor.
    scale:
    - My glove tore, so I'm stepping back.
    - Hold everything, everyone, my glove just tore!
    - Stop the whole case now, my glove tore!
    answerAt: 0
    why: 장갑이 찢어지면 짧고 분명하게 알리고 필드에서 물러나 갈아 껴요. 모두를 멈춰 세우거나 수술 전체를 멈추라고 외치는 것은 필요보다 커요.
    example: My glove tore, so I'm stepping back from the field to change it.
    exKo: 장갑이 찢어져서 필드에서 물러나 갈아 낄게요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-tear
    - w-glove
    - w-step
    cue: Mid-case, you feel your glove tear against the retractor.
    scale:
    - My glove tore, so I'm stepping back.
    - Hold everything, everyone, my glove just tore!
    - Stop the whole case now, my glove tore!
    answerAt: 0
    why: 장갑이 찢어지면 숨기지 말고 바로 알리고 필드에서 물러나요. 조용히 넘기는 것은 위험하고, 소리쳐 모두를 멈추게 하는 건 과해요. 짧고 분명하게 말하고 물러나 갈아 껴요.
    example: My glove tore, so I'm stepping back from the field to change it.
    exKo: 장갑이 찢어져서 필드에서 물러나 갈아 낄게요.

### 뉘앙스 15·1 context — B와 같음
지금:
    kind: context
    words:
    - w-document
    word: document
    ko: 기록하다
    scenes:
    - who: 수술 기록
      icon: board
      en: Glove breach documented per policy.
      ok: true
    - who: 신규 간호사에게
      icon: me
      en: Document the percutaneous exposure potential under the incident taxonomy.
      ok: false
      fix: I'll write up what happened so the team has a record of it.
    - who: 순회간호사에게
      icon: me
      en: Could you document the glove tear in the record for me when you get a moment?
      ok: true
    why: 뜻은 셋 다 '기록으로 남기다'예요. 기록과 동료 사이에서는 짧게 써도 되지만, 신규 간호사에게 보고 시스템 분류 같은 말로 지시하면 무엇을 적어야 하는지 모를 수 있어요. 무슨 일이 있었는지 적는다고 쉬운 말로 풀어 줘요.

### 뉘앙스 15·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-step
    - w-fresh
    - w-pair
    who: 간호사 → 순회간호사 · 장갑이 찢어진 직후
    icon: me
    before:
    - ''
    - Let me finish suturing this layer first, then I'll change gloves.
    - ''
    options:
    - Let me finish suturing this layer first, then I'll change gloves.
    - I'll change gloves once the next count is done.
    - I'm stepping back from the field, I need a fresh pair now.
    answer: I'm stepping back from the field, I need a fresh pair now.
    notes:
      I'm stepping back from the field, I need a fresh pair now.: 찢어진 장갑은 바로 필드에서 물러나 새 장갑으로 갈아 껴야 한다.
      Let me finish suturing this layer first, then I'll change gloves.: 하던 봉합을 마치는 동안 찢어진 장갑으로 환자 조직에 닿는다.
      I'll change gloves once the next count is done.: 다음 카운트까지 기다리는 사이 찢어진 장갑 상태가 이어진다.
    why: 찢어진 장갑은 마무리할 때까지 기다리지 않고 바로 물러나서 갈아 껴요. 순회간호사에게는 무엇이 필요한지 짧게 알려요.
    ko: 필드에서 물러날게요, 지금 새 장갑이 필요해요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-step
    - w-fresh
    - w-pair
    who: 간호사 → 순회간호사 · 장갑이 찢어진 직후
    icon: me
    before:
    - ''
    - Let me finish suturing this layer first, then I'll change gloves.
    - ''
    options:
    - Let me finish suturing this layer first, then I'll change gloves.
    - I'll change gloves once the next count is done.
    - I'm stepping back from the field, I need a fresh pair now.
    answer: I'm stepping back from the field, I need a fresh pair now.
    notes:
      I'm stepping back from the field, I need a fresh pair now.: 찢어진 장갑은 바로 필드에서 물러나 새 장갑으로 갈아 껴야 한다.
      Let me finish suturing this layer first, then I'll change gloves.: 하던 봉합을 마치는 동안 찢어진 장갑으로 환자 조직에 닿는다.
      I'll change gloves once the next count is done.: 다음 카운트까지 기다리는 사이 찢어진 장갑 상태가 이어진다.
    why: 찢어진 장갑은 마무리할 때까지 기다리지 않고 바로 물러나서 갈아 껴요. 순회간호사에게는 무엇이 필요한지 짧게 알려요.
    ko: 필드에서 물러나 있을 테니 지금 새 장갑을 주세요

### order 15 — B와 다름
지금:
  ko 수술 중 장갑 관통 4문장 순서 · why 찢어졌다고 알리며 물러나고, 교체하는 동안 상처에서 물러나 있고, 다시 낀 뒤 복귀하고, 복귀한 뒤 파손을 기록해요.
  - My glove just tore against the retractor, so I'm stepping back. | 견인기에 장갑이 찢어져서 물러나요 | 중단
  - I'll step back from the wound while I change. | 교체하는 동안 저는 상처에서 물러서 있을게요 | 물러서기
  - Okay, I'm regloved, so I'm coming back in. | 다시 꼈으니 다시 들어갈게요 | 복귀
  - Now that I'm back in, we need to document this glove breach. | 다시 들어왔으니 이 장갑 파손을 기록해야 해요 | 기록
검토 B가 본 옛 order:
  ko 수술 중 장갑 관통 4문장 순서 · why 찢어졌다고 알리고 중단하고, 교체하는 동안 물러서게 하고, 다시 낀 뒤 복귀하게 하고, 복귀한 뒤 파손을 기록해요.
  - My glove just tore against the retractor, so I'm breaking scrub. | 견인기에 장갑이 찢어져서 스크럽을 중단해요 | 중단
  - Step back from the wound while I change. | 제가 교체하는 동안 상처에서 물러서 계세요 | 물러서기
  - Okay, I'm regloved, so you can come back in. | 다시 끼었으니 들어오셔도 돼요 | 복귀
  - Now that you're back in, we need to document this glove breach. | 다시 들어오셨으니 이 장갑 파손을 기록해야 해요 | 기록

## 16. 혈액 노출 사고 — seed 바뀜, 전부 실음
- persona: Hannah Price (순회간호사) · mood neutral · 침착함 · 다음 할 일을 묻는다 · role colleague
- tagline: Did something just splash in your eye? What do you need?
- brief: 혈액 노출 사고 발생 시 노출 후 프로토콜을 시작하세요.
- goals: ['즉시 세척하고 노출 후 프로토콜을 개시한다', '사건을 보고하고 대체 인력을 요청한다']
- keyPhrases: ["I had a blood splash to my eye, I'm flushing now.", 'We need source patient labs and the exposure form.', 'Get someone to relieve me at the field.']
- 바뀐 seed 필드: persona.sub, persona.mood, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 스크럽테크 · anxious · 절차를 지키려 애씀 · 다급하지만 순서를 지킨다
  - 옛 tagline: Blood splashed into my eye, someone start the exposure protocol with me.

### 16.0 — B와 다른 필드: 없음
지금:
  en: Blood splashed into my eye, someone start the exposure protocol with me.
  ko: 혈액이 제 눈에 튀었어요, 누가 저와 함께 노출 프로토콜을 시작해 주세요.
  chunks: Blood splashed / into my eye, / someone start / the exposure protocol / with me / .
  goal: 1 · tag: 도움 요청 · icon: siren
  why: someone start…with me로 혼자 하지 않고 같이 시작해 달라고 요청해요. 노출 프로토콜은 눈에 혈액이 튀었을 때 병원이 정한 절차예요.
  distractorsKo: ['혈액이 제 입에 튀었어요, 누가 저와 함께 노출 프로토콜을 시작해 주세요.', '혈액이 제 눈에 튀었어요, 지금 바로 세척대로 가서 씻을게요.']
  blank: exposure ← ['pressure', 'release', 'billing', 'exposure']
  decoy: in room three
    decoy@0: in room three into my eye, someone start the exposure protocol with me.
    decoy@1: Blood splashed in room three someone start the exposure protocol with me.
    decoy@2: Blood splashed into my eye, in room three the exposure protocol with me.
    decoy@3: Blood splashed into my eye, someone start in room three with me.
    decoy@4: Blood splashed into my eye, someone start the exposure protocol in room three.

### 16.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I had a blood splash to my eye, I'm flushing now.
  ko: 눈에 혈액이 튀어서 지금 세척하고 있어요.
  chunks: I had a blood splash / to my eye, / I'm flushing / now / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: I'm flushing now처럼 진행형으로 지금 하는 중이라고 알려요. 눈에 튄 혈액은 바로 물로 씻어 내는 것이 첫 처치예요.
  distractorsKo: ['눈에 혈액이 튀었는데 아직 세척을 못 했어요.', '입에 혈액이 튀어서 지금 헹구고 있어요.']
  blank: splash ← ['stain', 'splash', 'cut', 'test']
  decoy: to my glove,
    decoy@0: to my glove, to my eye, I'm flushing now.
    decoy@1: I had a blood splash to my glove, I'm flushing now.
    decoy@2: I had a blood splash to my eye, to my glove, now.
    decoy@3: I had a blood splash to my eye, I'm flushing to my glove,.

### 16.2 (keyPhrase) — B와 다른 필드: ko, chunks, decoy, distractorsKo
지금:
  en: We need source patient labs and the exposure form.
  ko: 노출원 환자 검사와 노출 보고 양식이 필요해요.
  chunks: We need / source patient labs / and / the exposure form / .
  goal: 2 · tag: 필요 물품 · icon: pencil
  why: We need A and B로 필요한 것 두 가지를 묶어 말해요. source patient는 노출을 일으킨 혈액의 주인인 노출원 환자예요.
  distractorsKo: ['노출원 환자 동의서와 노출 보고 양식이 필요해요.', '제 혈액 검사와 노출 보고 양식이 필요해요.']
  blank: labs ← ['forms', 'vitals', 'labs', 'charts']
  decoy: the case schedule
    decoy@0: the case schedule source patient labs and the exposure form.
    decoy@1: We need the case schedule and the exposure form.
    decoy@2: We need source patient labs the case schedule the exposure form.
    decoy@3: We need source patient labs and the case schedule.
검토 B가 본 옛 값:
  en: We need source patient labs and the exposure form.
  ko: 공여 환자 검사 결과와 노출 양식이 필요해요.
  chunks: We need / source / patient labs / and the exposure form / .
  goal: 2 · tag: 필요 물품 · icon: pencil
  why: We need A and B로 필요한 것 두 가지를 묶어 말해요. source patient는 노출을 일으킨 혈액의 주인인 노출원 환자예요.
  distractorsKo: ['공여 환자 동의서와 노출 양식이 필요해요.', '제 혈액 검사 결과와 노출 양식이 필요해요.']
  blank: labs ← ['forms', 'vitals', 'labs', 'charts']
  decoy: and the case schedule

### 16.3 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Get someone to relieve me at the field.
  ko: 필드에서 저를 교대해 줄 사람을 데려와 주세요.
  chunks: Get someone / to relieve me / at the field / .
  goal: 2 · tag: 교대 요청 · icon: handshake2
  why: Get someone to…는 누군가를 시켜 오라는 틀이에요. relieve me는 제 자리를 대신 맡아 달라는 뜻이에요.
  distractorsKo: ['들고 있던 기구는 내려놓고 필드를 떠날게요.', '필드를 교대하는 동안 기구는 그대로 두세요.']
  blank: relieve ← ['relieve', 'follow', 'meet', 'thank']
  decoy: at the desk
    decoy@0: at the desk to relieve me at the field.
    decoy@1: Get someone at the desk at the field.
    decoy@2: Get someone to relieve me at the desk.

### 16.4 — B와 다른 필드: 없음
지금:
  en: Let's start the exposure protocol and flush the eye right now.
  ko: 지금 바로 노출 프로토콜을 시작하고 눈을 세척합시다.
  chunks: Let's start / the exposure protocol / and flush the eye / right now / .
  goal: 1 · tag: 즉시 실행 · icon: siren
  why: Let's start…and flush…right now로 두 가지를 지금 같이 하자는 권유예요. flush는 물로 씻어 내는 동작이에요.
  distractorsKo: ['눈을 충분히 씻고 지금 바로 노출 양식을 씁시다.', '지금 바로 눈을 세척하는 동안 제 자리는 교대합시다.']
  blank: eye ← ['sink', 'floor', 'tray', 'eye']
  decoy: and flush the tray
    decoy@0: and flush the tray the exposure protocol and flush the eye right now.
    decoy@1: Let's start and flush the tray and flush the eye right now.
    decoy@2: Let's start the exposure protocol and flush the tray right now.
    decoy@3: Let's start the exposure protocol and flush the eye and flush the tray.

### 뉘앙스 16·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-flush
    - w-eye
    - w-exposure
    cue: Blood just splashed into your eye mid-case.
    scale:
    - Blink it out and keep working.
    - Flush it now and report it right away.
    - Flush it, report it, and pick your own medication.
    answerAt: 1
    why: 눈에 혈액이 튀면 바로 물로 씻고 곧바로 보고해요. 깜빡여 넘기면 씻는 일도 보고도 늦어져요. 노출 뒤 약을 쓸지는 혼자 고르지 않고, 직원 건강팀·의사의 평가를 받아 함께 정해요.
    example: I need to flush my eye and report this exposure right now.
    exKo: 지금 바로 눈을 씻고 이 노출을 보고해야 해요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-flush
    - w-eye
    - w-exposure
    cue: Blood just splashed into your eye mid-case.
    scale:
    - Blink it out and keep working.
    - Flush it now and report it right away.
    - Flush it, report it, and pick your own medication.
    answerAt: 1
    why: 눈에 혈액이 튀면 바로 물로 씻고 곧바로 보고해요. 깜빡여 넘기면 씻는 일도 보고도 늦어져요. 노출 뒤 약을 쓸지는 간호사가 정하지 않고 직원 건강팀과 의사가 정해요.
    example: I need to flush my eye and report this exposure right now.
    exKo: 지금 바로 눈을 씻고 이 노출을 보고해야 해요.

### 뉘앙스 16·1 context — B와 같음
지금:
    kind: context
    words:
    - w-exposure
    word: exposure
    ko: 노출
    scenes:
    - who: 신규 간호사에게
      icon: me
      en: An exposure is when blood or body fluid gets on your eyes, skin, or mouth.
      ok: true
    - who: 이송 직원에게
      icon: me
      en: I had a blood exposure to my eye, so I have to step out and follow the safety steps, please wait a moment.
      ok: true
    - who: 수술 기록
      icon: board
      en: Blood exposure to the eye, handled, no worries.
      ok: false
      fix: Blood exposure to the eye reported, protocol started.
    why: 뜻은 셋 다 '혈액에 노출됐다'예요. 이송 직원에게는 무슨 일이고 왜 나가는지를 쉬운 말로 알려 주면 되고, 기록에는 노출 부위와 보고, 절차 시작까지 정해진 말로 남겨요. '처리함, 걱정 없음' 같은 말은 기록으로 쓸 수 없고 보고했는지도 알 수 없어요.

### 뉘앙스 16·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-flush
    - w-eye
    - w-relieve
    who: 간호사 → 순회간호사 · 눈에 혈액이 튄 직후
    icon: me
    before:
    - ''
    - It's just a little blood, I'll rinse my eye after the case.
    - ''
    options:
    - It's just a little blood, I'll rinse my eye after the case.
    - I need to flush my eye right now, can someone relieve me?
    - I'll write it in the chart first and flush later.
    answer: I need to flush my eye right now, can someone relieve me?
    notes:
      I need to flush my eye right now, can someone relieve me?: 눈에 혈액이 튀면 바로 씻어야 해서 바로 알리고 교대를 요청한다.
      It's just a little blood, I'll rinse my eye after the case.: 씻는 것을 수술이 끝난 뒤로 미루면 노출 시간이 길어진다.
      I'll write it in the chart first and flush later.: 기록보다 씻는 것이 먼저다.
    why: 눈에 혈액이 튀면 양이 적어 보여도 바로 씻고 바로 알려요. 끝난 뒤나 기록을 먼저로 미루지 않아요.
    ko: 지금 바로 눈을 씻어야 해요, 저를 교대해 줄 수 있나요?

### order 16 — B와 같음
지금:
  ko 혈액 노출 사고 4문장 순서 · why 눈을 씻고 있다고 알리고, 씻는 동안 프로토콜을 같이 시작해 달라고 하고, 그 프로토콜에 쓸 검사 결과를 말한 뒤, 노출 양식도 가져오게 해요.
  - I had a blood splash to my eye, I'm flushing now. | 눈에 혈액이 튀어서 지금 세척하고 있어요 | 세척
  - While I flush, someone start the exposure protocol with me. | 제가 씻는 동안 누가 같이 노출 프로토콜을 시작해 주세요 | 프로토콜
  - For that protocol, we need the source patient's labs. | 그 프로토콜에는 노출원 환자 검사 결과가 필요해요 | 검사
  - Along with those labs, bring the exposure form. | 검사 결과와 함께 노출 양식도 가져와 주세요 | 양식

## 17. 바늘 자상 동시 오염 — seed 바뀜, 전부 실음
- persona: Jacob Lane (순회간호사) · mood neutral · 침착하게 돕는다 · 할 일을 짧게 묻는다 · role colleague
- tagline: Did you just get stuck? Tell me what you need.
- brief: 바늘 자상과 오염이 동시에 발생한 상황에 대응하세요.
- goals: ['자상 부위를 세척하고 노출 프로토콜을 시작한다', '오염 경위를 보고하고 후속 검사는 산업보건팀에 연결한다']
- keyPhrases: ["Sharps injury, I'm washing it with soap and water now.", 'That needle was in the surgical field.', 'Page occupational health about testing the source patient.']
- 바뀐 seed 필드: persona.sub, persona.mood, persona.personality, persona.speakingStyle, tagline, goals
  - 옛 persona: 스크럽테크 · pain · 통증에도 절차를 챙김 · 짧게 끊어 말한다
  - 옛 tagline: I got a needlestick and it's contaminated, help me start the sharps injury steps.
  - 옛 goals: ['자상 부위를 세척하고 노출 프로토콜을 시작한다', '오염 경위를 보고하고 후속 검사를 준비한다']

### 17.0 — B와 다른 필드: 없음
지금:
  en: I got a needlestick and it's contaminated, help me start the sharps injury steps.
  ko: 바늘에 찔렸고 오염됐어요, 날카로운 물품 부상 절차를 시작하게 도와주세요.
  chunks: I got a needlestick / and it's contaminated, / help me start / the sharps injury steps / .
  goal: 1 · tag: 사고 알림 · icon: siren
  why: I got…and it's…로 무슨 일이 있었고 상태가 어떤지 함께 알려요. help me start…로 혼자 하지 않고 도움을 청해요.
  distractorsKo: ['메스에 베였고 오염됐어요, 날카로운 물품 부상 절차를 시작하게 도와주세요.', '바늘에 찔렸고 오염됐어요, 지금 바로 비누와 물로 씻으러 갈게요.']
  blank: needlestick ← ['needlestick', 'nosebleed', 'concussion', 'sunburn']
  decoy: and it's my left hand,
    decoy@0: and it's my left hand, and it's contaminated, help me start the sharps injury steps.
    decoy@1: I got a needlestick and it's my left hand, help me start the sharps injury steps.
    decoy@2: I got a needlestick and it's contaminated, and it's my left hand, the sharps injury steps.
    decoy@3: I got a needlestick and it's contaminated, help me start and it's my left hand,.

### 17.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo
지금:
  en: Sharps injury, I'm washing it with soap and water now.
  ko: 날카로운 물품에 다쳤어요, 지금 비누와 물로 씻고 있어요.
  chunks: Sharps injury, / I'm washing it / with soap and water / now / .
  goal: 1 · tag: 사고와 세척 · icon: siren
  why: Sharps injury로 무슨 사고인지 먼저 짧게 알리고, I'm washing it…now처럼 진행형으로 지금 씻는 중이라고 전해요. 찔리거나 베인 곳은 비누와 물로 씻는 것이 첫 처치예요.
  distractorsKo: ['피부에 피가 튀었어요, 지금 비누와 물로 씻고 있어요.', '날카로운 물품 부상은 작은 상처라도 그냥 넘기지 않아요.']
  blank: injury ← ['drill', 'alarm', 'injury', 'alert']
  decoy: under the light
    decoy@0: under the light I'm washing it with soap and water now.
    decoy@1: Sharps injury, under the light with soap and water now.
    decoy@2: Sharps injury, I'm washing it under the light now.
    decoy@3: Sharps injury, I'm washing it with soap and water under the light.
검토 B가 본 옛 값:
  en: Sharps injury, I'm bleeding it out under water now.
  ko: 날카로운 물품 부상이에요, 지금 물 아래서 피를 짜내고 있어요.
  chunks: Sharps injury, / I'm bleeding it out / under water / now / .
  goal: 1 · tag: 사고 선언 · icon: siren
  why: Sharps injury처럼 사건 종류를 먼저 짧게 말해 주위가 알아듣게 해요. 노출 사고에서는 비누와 물로 씻는 것이 기본이고 상처를 짜내는 것은 근거가 없어서 병원 지침을 따라요.
  distractorsKo: ['날카로운 물품 부상이에요, 아직 상처를 씻지 못했어요.', '날카로운 물품 부상이에요, 지금 다른 분께 제 자리를 넘기고 있어요.']
  blank: injury ← ['drill', 'alarm', 'injury', 'alert']
  decoy: under the light

### 17.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: That needle was in the surgical field.
  ko: 그 바늘은 수술 필드 안에 있던 거예요.
  chunks: That needle / was / in the surgical field / .
  goal: 2 · tag: 상황 설명 · icon: magnify
  why: That needle was in…으로 어디에 있던 바늘인지 사실을 알려요. 필드 안 바늘이라 오염 가능성이 있어요.
  distractorsKo: ['그 바늘은 환자 상처 안에 있던 거예요.', '그 바늘은 환자 혈관에 들어갔던 거예요.']
  blank: needle ← ['bottle', 'needle', 'cart', 'monitor']
  decoy: in the waste
    decoy@0: in the waste was in the surgical field.
    decoy@1: That needle in the waste in the surgical field.
    decoy@2: That needle was in the waste.
검토 B가 본 옛 값:
  en: That needle was in the surgical field.
  ko: 그 바늘은 수술 필드 안에 있던 거예요.
  chunks: That needle was / in the surgical / field / .
  goal: 2 · tag: 상황 설명 · icon: magnify
  why: That needle was in…으로 어디에 있던 바늘인지 사실을 알려요. 필드 안 바늘이라 오염 가능성이 있어요.
  distractorsKo: ['그 바늘은 환자 상처 안에 있던 거예요.', '그 바늘은 환자 혈관에 들어갔던 거예요.']
  blank: needle ← ['bottle', 'needle', 'cart', 'monitor']
  decoy: in the waste

### 17.3 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Page occupational health about testing the source patient.
  ko: 노출원 환자 검사 건으로 산업보건팀을 호출해 주세요.
  chunks: Page occupational health / about testing / the source patient / .
  goal: 2 · tag: 검사 연결 · icon: pager
  why: Page A about B로 부를 곳과 용건을 한 문장에 담아요. 노출원 환자 검사는 산업보건팀이 동의를 받아 진행해서, 간호사는 그쪽에 연결해요.
  distractorsKo: ['부상 보고서 건으로 산업보건팀을 호출해 주세요.', '산업보건팀이 노출된 직원의 검사와 처치를 안내해요.']
  blank: testing ← ['testing', 'treating', 'moving', 'discharging']
  decoy: the used needle
    decoy@0: the used needle about testing the source patient.
    decoy@1: Page occupational health the used needle the source patient.
    decoy@2: Page occupational health about testing the used needle.
검토 B가 본 옛 값:
  en: Page occupational health and pull the source labs.
  ko: 산업보건팀을 호출하고 공여 검사 결과를 꺼내 주세요.
  chunks: Page occupational health / and pull / the source labs / .
  goal: 2 · tag: 호출과 준비 · icon: pager
  why: Page A and pull B로 부를 곳과 가져올 자료를 한 문장에 묶어요. 산업보건팀이 노출 뒤 처치를 안내해요.
  distractorsKo: ['산업보건팀을 호출하고 공여 환자 차트를 꺼내 주세요.', '검사 결과를 꺼내고 노출 양식도 같이 써 주세요.']
  blank: labs ← ['labs', 'vitals', 'notes', 'orders']
  decoy: the source gown

### 17.4 — B와 다른 필드: en, ko, chunks, tag, distractorsKo
지금:
  en: Let's wash it with soap and water and page occupational health now.
  ko: 비누와 물로 씻고 지금 산업보건팀을 호출합시다.
  chunks: Let's wash it / with soap and water / and page occupational health / now / .
  goal: 1 · tag: 씻기와 호출 · icon: pager
  why: and page A now로 하던 일에 이어 바로 부르자는 권유예요. 호출 대상이 산업보건팀이에요.
  distractorsKo: ['비누와 물로 씻고 지금 산업보건팀 번호를 찾읍시다.', '비누와 물로 씻고 지금 산업보건팀을 찾아갑시다.']
  blank: page ← ['mail', 'thank', 'page', 'fax']
  decoy: and print the report
    decoy@0: and print the report with soap and water and page occupational health now.
    decoy@1: Let's wash it and print the report and page occupational health now.
    decoy@2: Let's wash it with soap and water and print the report now.
    decoy@3: Let's wash it with soap and water and page occupational health and print the report.
검토 B가 본 옛 값:
  en: Let's bleed it out under water and page occupational health now.
  ko: 물 아래서 피를 짜내고 지금 산업보건팀을 호출합시다.
  chunks: Let's bleed it out / under water / and page occupational health / now / .
  goal: 1 · tag: 즉시 호출 · icon: pager
  why: and page A now로 하던 일에 이어 바로 부르자는 권유예요. 호출 대상이 산업보건팀이에요.
  distractorsKo: ['물로 씻는 동안 산업보건팀 번호를 찾아 주세요.', '산업보건팀을 호출하고 사고 보고서도 같이 씁시다.']
  blank: page ← ['mail', 'thank', 'page', 'fax']
  decoy: and print the report

### 뉘앙스 17·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-needlestick
    - w-injury
    - w-page
    cue: At the field, a contaminated needle pricks your finger.
    scale:
    - Just wipe it off on a towel and keep going.
    - Finish the whole case first, then report it.
    - Step out, wash with soap and water, report it.
    answerAt: 2
    why: CDC는 바늘에 찔린 곳을 비누와 물로 씻으라고 해요. 그리고 바로 보고해서 직원 건강팀 절차를 시작해요. 닦고 넘기거나 수술이 끝난 뒤로 미루면 안 돼요. 처치와 이후 결정은 직원 건강팀과 의사가 해요.
    example: I got stuck by a needle, so I'm going to wash it and report it now.
    exKo: 바늘에 찔려서 지금 씻고 보고할게요.

### 뉘앙스 17·1 context — B와 같음
지금:
    kind: context
    words:
    - w-injury
    word: injury
    ko: 부상
    scenes:
    - who: 순회간호사에게
      icon: me
      en: A sharps injury means getting stuck by a sharp item, so I'll explain what that means.
      ok: false
      fix: Sharps injury at the field, I'm stepping out to wash, so please page occupational health.
    - who: 신규 간호사에게
      icon: me
      en: If you get a sharps injury, wash the area with soap and water and report it right away.
      ok: true
    - who: 수술 기록
      icon: board
      en: Sharps injury reported to occupational health, exposure form started.
      ok: true
    why: 뜻은 셋 다 '날카로운 물품에 다친 일'이에요. 신규에게는 어떻게 하는지부터 알려 주는 게 맞지만, 이미 아는 순회간호사에게 뜻을 풀어 설명하면 그 사이 보고가 늦어져요. 급할수록 필요한 말만 짧게 해요.

### 뉘앙스 17·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-needlestick
    - w-page
    - w-occupational
    who: 간호사 → 순회간호사 · 바늘에 찔린 직후
    icon: me
    before:
    - ''
    - I'm fine, it's only a small prick on my finger, so I'll keep going.
    - ''
    options:
    - I got stuck, so I'm stepping out to wash it and report it now.
    - I'm fine, it's only a small prick on my finger, so I'll keep going.
    - I got stuck, so I'll report it after we close.
    answer: I got stuck, so I'm stepping out to wash it and report it now.
    notes:
      I got stuck, so I'm stepping out to wash it and report it now.: 바늘에 찔리면 바로 나와 씻고 바로 보고해서 직원 건강팀 절차를 시작한다.
      I'm fine, it's only a small prick on my finger, so I'll keep going.: 작아 보여도 오염된 바늘이면 노출이라 계속 일하면 안 된다.
      I got stuck, so I'll report it after we close.: 보고를 수술이 끝난 뒤로 미루면 필요한 평가가 늦어진다.
    why: 오염된 바늘에 찔리면 작아 보여도 바로 나와서 씻고 바로 보고해요. 끝난 뒤로 미루거나 그냥 넘기지 않아요.
    ko: 찔렸어요, 지금 나가서 씻고 보고할게요

### order 17 — B와 다름
지금:
  ko 바늘 자상 4문장 순서 · why 찔렸다고 알리며 비누와 물로 씻고, 자리를 맡길 사람과 산업보건팀을 부르고, 노출원 환자 검사는 산업보건팀에 맡긴 뒤, 그 검사와 함께 낼 부상 보고서를 말해요.
  - I got a needlestick and it's contaminated, so I'm washing it with soap and water now. | 바늘에 찔려 오염돼서 지금 비누와 물로 씻고 있어요 | 세척
  - Get someone to take over my place and page occupational health. | 제 자리를 맡을 사람을 데려오고 산업보건팀을 호출해 주세요 | 호출
  - They'll arrange testing for the source patient. | 노출원 환자 검사는 그쪽에서 진행할 거예요 | 검사
  - Along with that testing, they'll need my sharps injury report. | 그 검사와 함께 제 날카로운 물품 부상 보고서도 필요해요 | 보고
검토 B가 본 옛 order:
  ko 바늘 자상 4문장 순서 · why 찔렸다고 알리며 물로 씻고, 자리를 맡길 사람과 산업보건팀을 부르고, 그쪽에 줄 공여 환자 검사 결과를 꺼내게 한 뒤, 그 결과와 함께 낼 부상 보고서를 말해요.
  - I got a needlestick and it's contaminated, so I'm washing it under water now. | 바늘에 찔려 오염돼서 지금 물로 씻고 있어요 | 세척
  - Get someone to take over my place and page occupational health. | 제 자리를 맡을 사람을 데려오고 산업보건팀을 호출해 주세요 | 호출
  - Pull the source patient's labs for them. | 그쪽에 줄 공여 환자 검사 결과를 꺼내 주세요 | 검사
  - Along with those labs, they'll need my sharps injury report. | 그 검사 결과와 함께 제 날카로운 물품 부상 보고서도 필요해요 | 보고

## 18. 무균 위반 은폐 목격
- persona: Nathan Cole (선임 순회간호사) · mood neutral · 원칙을 굽히지 않음 · 단호하게 말한다 · role colleague
- tagline: I saw that break in technique, and we can't just cover it up.
- brief: 무균 위반을 은폐하려는 상황을 목격하고 보고하도록 대응하세요.
- goals: ['무균 위반을 은폐하지 않고 공개한다', '환자 안전을 위한 시정과 보고를 요구한다']
- keyPhrases: ['That contamination has to be called out.', 'Patient safety comes before saving face.', 'We need to break scrub and document it.']

### 18.0 — B와 다른 필드: chunks
지금:
  en: I saw that break in technique, and we can't just cover it up.
  ko: 그 기법 위반을 봤고, 그냥 덮을 수는 없어요.
  chunks: I saw / that break in technique, / and we can't / just cover it up / .
  goal: 1 · tag: 입장 표명 · icon: shield
  why: I saw…, and we can't…로 본 사실과 하지 않을 일을 이어 말해요. cover it up은 사실을 덮어 감춘다는 관용구예요.
  distractorsKo: ['그 소매 오염을 봤고, 그냥 덮을 수는 없어요.', '그 기법 위반을 봤으니, 지금 바로 말씀드릴게요.']
  blank: saw ← ['heard', 'smelled', 'felt', 'saw']
  decoy: and we can help
    decoy@0: and we can help that break in technique, and we can't just cover it up.
    decoy@1: I saw and we can help and we can't just cover it up.
    decoy@2: I saw that break in technique, and we can help just cover it up.
    decoy@3: I saw that break in technique, and we can't and we can help.
검토 B가 본 옛 값:
  en: I saw that break in technique, and we can't just cover it up.
  ko: 그 기법 위반을 봤고, 그냥 덮을 수는 없어요.
  chunks: I saw that break / in technique, / and we can't / just cover it up / .
  goal: 1 · tag: 입장 표명 · icon: shield
  why: I saw…, and we can't…로 본 사실과 하지 않을 일을 이어 말해요. cover it up은 사실을 덮어 감춘다는 관용구예요.
  distractorsKo: ['그 소매 오염을 봤고, 그냥 덮을 수는 없어요.', '그 기법 위반을 봤으니, 지금 바로 말씀드릴게요.']
  blank: saw ← ['heard', 'smelled', 'felt', 'saw']
  decoy: and we can help

### 18.4 — B와 다른 필드: chunks
지금:
  en: I saw the contamination, so let's call it out and document it.
  ko: 오염을 봤으니 지적하고 기록합시다.
  chunks: I saw the contamination, / so let's / call it out / and document it / .
  goal: 1 · tag: 함께 지적 · icon: handshake2
  why: I saw A, so let's…로 본 사실을 이유로 같이 하자고 권해요. call it out은 큰 소리로 알려 지적한다는 뜻이에요.
  distractorsKo: ['지적하고 교대 때도 알려 줍시다.', '오염된 자리를 짚어 보고 지적합시다.']
  blank: call ← ['carry', 'pass', 'call', 'put']
  decoy: I saw the whiteboard,
    decoy@0: I saw the whiteboard, so let's call it out and document it.
    decoy@1: I saw the contamination, I saw the whiteboard, call it out and document it.
    decoy@2: I saw the contamination, so let's I saw the whiteboard, and document it.
    decoy@3: I saw the contamination, so let's call it out I saw the whiteboard,.
검토 B가 본 옛 값:
  en: I saw the contamination, so let's call it out and document it.
  ko: 오염을 봤으니 지적하고 기록합시다.
  chunks: I saw the contamination, / so let's call / it out / and document it / .
  goal: 1 · tag: 함께 지적 · icon: handshake2
  why: I saw A, so let's…로 본 사실을 이유로 같이 하자고 권해요. call it out은 큰 소리로 알려 지적한다는 뜻이에요.
  distractorsKo: ['지적하고 교대 때도 알려 줍시다.', '오염된 자리를 짚어 보고 지적합시다.']
  blank: call ← ['carry', 'pass', 'call', 'put']
  decoy: I saw the whiteboard,

## 19. 응급 신속 무균 착용 — seed 바뀜, 전부 실음
- persona: Ella Ward (순회간호사) · mood neutral · 압박에도 정확함 · 짧게 묻는다 · role colleague
- tagline: Crash open in two minutes—what do you need opened first?
- brief: 응급 상황에서 신속하면서도 무균을 지키며 착용하세요.
- goals: ['속도를 내면서도 무균 원칙을 지킨다', '팀과 협력해 신속히 착용을 마친다']
- keyPhrases: ['Fast but clean, open my gown and gloves.', "Call out any break, we're moving quick.", "I'm gloved, ready to pass the blade."]
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline
  - 옛 persona: 스크럽테크 · neutral · 압박에도 정확함 · 빠르고 분명하게 지시한다
  - 옛 tagline: This is a crash open, gown and glove me fast but don't skip sterility.

### 19.0 — B와 다른 필드: 없음
지금:
  en: This is a crash open, gown and glove me fast but don't skip sterility.
  ko: 이건 응급 개복이에요, 빨리 가운과 장갑을 입히되 멸균은 건너뛰지 마세요.
  chunks: This is a crash open, / gown and glove me / fast / but don't skip sterility / .
  goal: 1 · tag: 상황 선언 · icon: siren
  why: This is a crash open으로 급박한 응급 개복이라는 상황을 먼저 알려요. but don't skip sterility로 빨라도 멸균은 지킨다는 한계를 정해요.
  distractorsKo: ['이건 응급 제왕절개예요, 빨리 가운과 장갑을 입히되 멸균은 건너뛰지 마세요.', '이건 응급 개복이에요, 가운 포장은 빨리 열되 멸균은 건너뛰지 마세요.']
  blank: crash ← ['crash', 'routine', 'planned', 'simple']
  decoy: This is a long case,
    decoy@0: This is a long case, gown and glove me fast but don't skip sterility.
    decoy@1: This is a crash open, This is a long case, fast but don't skip sterility.
    decoy@2: This is a crash open, gown and glove me This is a long case, but don't skip sterility.
    decoy@3: This is a crash open, gown and glove me fast This is a long case,.

### 19.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Fast but clean, open my gown and gloves.
  ko: 빠르지만 깨끗하게, 제 가운과 장갑을 열어 주세요.
  chunks: Fast but clean, / open my gown / and gloves / .
  goal: 1 · tag: 요청 · icon: handshake2
  why: Fast but clean처럼 대비되는 두 말로 속도와 청결을 함께 요구해요. 짧은 지시문이라 동사 open으로 바로 시작해요.
  distractorsKo: ['빠르지만 깨끗하게, 가운 포장이 온전한지 봐 주세요.', '빠르지만 깨끗하게, 가운 끈을 뒤에서 묶어 주세요.']
  blank: gloves ← ['badge', 'pager', 'gloves', 'watch']
  decoy: and the saw
    decoy@0: and the saw open my gown and gloves.
    decoy@1: Fast but clean, and the saw and gloves.
    decoy@2: Fast but clean, open my gown and the saw.

### 19.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Call out any break, we're moving quick.
  ko: 위반이 있으면 지적해 주세요, 빠르게 움직이고 있어요.
  chunks: Call out / any break, / we're moving / quick / .
  goal: 2 · tag: 위반 지적 · icon: siren
  why: Call out any break로 위반이 보이면 바로 소리 내어 알리라고 해요. we're moving quick이 급한 상황 속에서 이 말이 더 필요한 이유예요.
  distractorsKo: ['위반이 있으면 지적해 주세요, 환자가 곧 들어와요.', '위반이 있으면 지적해 주세요, 우리 모두 같은 것을 보고 있어요.']
  blank: out ← ['up', 'off', 'back', 'out']
  decoy: any rest,
    decoy@0: any rest, any break, we're moving quick.
    decoy@1: Call out any rest, we're moving quick.
    decoy@2: Call out any break, any rest, quick.
    decoy@3: Call out any break, we're moving any rest,.

### 19.3 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, distractorsKo, blank
지금:
  en: I'm gloved, ready to pass the blade.
  ko: 장갑 다 꼈어요, 메스를 건넬 준비 됐어요.
  chunks: I'm gloved, / ready to pass / the blade / .
  goal: 2 · tag: 준비 완료 · icon: check
  why: I'm gloved로 상태를 짧게 알리고 ready to pass로 메스를 건넬 준비가 됐다고 이어요. 스크럽은 메스를 받는 쪽이 아니라 집도의에게 건네는 쪽이에요.
  distractorsKo: ['장갑 다 꼈어요, 겸자를 건넬 준비 됐어요.', '장갑 다 꼈어요, 카운트를 시작할 준비 됐어요.']
  blank: pass ← ['pass', 'sharpen', 'clean', 'bend']
  decoy: the clamp
    decoy@0: the clamp ready to pass the blade.
    decoy@1: I'm gloved, the clamp the blade.
    decoy@2: I'm gloved, ready to pass the clamp.
검토 B가 본 옛 값:
  en: I'm gloved, hand me the blade.
  ko: 장갑을 다 꼈어요, 메스날을 건네주세요.
  chunks: I'm gloved, / hand me / the blade / .
  goal: 2 · tag: 준비 완료 · icon: check
  why: I'm gloved처럼 상태를 짧게 알리면 다음 지시를 바로 받을 수 있어요. 급할 때는 쉼표로 두 문장을 붙여 말해요.
  distractorsKo: ['장갑을 다 꼈어요, 겸자를 건네주세요.', '장갑을 다 꼈어요, 거즈를 건네주세요.']
  blank: gloved ← ['gloved', 'late', 'sorry', 'clear']
  decoy: the clamp

### 19.4 — B와 다른 필드: 없음
지금:
  en: Let's move fast but call out any break right away.
  ko: 빠르게 움직이되 위반이 있으면 바로 지적합시다.
  chunks: Let's move fast / but call out / any break / right away / .
  goal: 2 · tag: 함께 약속 · icon: handshake2
  why: Let's…but…로 속도를 높이되 지킬 것을 함께 정해요. right away로 위반을 미루지 않는다는 점을 짚어요.
  distractorsKo: ['한 명씩 움직이되 위반이 있으면 바로 지적합시다.', '조용히 움직이되 위반이 있으면 바로 지적합시다.']
  blank: move ← ['talk', 'move', 'wait', 'rest']
  decoy: Let's move the cart
    decoy@0: Let's move the cart but call out any break right away.
    decoy@1: Let's move fast Let's move the cart any break right away.
    decoy@2: Let's move fast but call out Let's move the cart right away.
    decoy@3: Let's move fast but call out any break Let's move the cart.

### 뉘앙스 19·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-crash
    - w-fast
    - w-skip
    cue: Emergency laparotomy, the team is rushing you to gown and glove.
    scale:
    - Skip the sterile steps, we're in a hurry.
    - Keep the key sterile steps, skip the rest.
    - Keep every sterile step, just move fast.
    answerAt: 2
    why: 응급이어도 무균 단계는 건너뛰지 않아요. 서두를수록 접촉 위반이 생기기 쉬우니 모든 단계를 지키면서 빠르게 하고, 위반이 생기면 바로 말해서 고쳐요. 일부만 지키자거나 아예 건너뛰자는 말은 응급에도 맞지 않아요.
    example: We move fast, but we don't skip a single sterile step.
    exKo: 빠르게 움직이되 무균 단계는 하나도 건너뛰지 않아요.

### 뉘앙스 19·1 context — B와 다름
지금:
    kind: context
    words:
    - w-fast
    word: fast
    ko: 빠르게
    scenes:
    - who: 순회간호사에게
      icon: me
      en: We need to go fast, so open the outer wrap away from you first, then the sides, then the near flap.
      ok: false
      fix: Can you gown and glove me fast? I'll call out anything that touches.
    - who: 신규 간호사에게
      icon: me
      en: In an emergency we go fast, but we still gown and glove the clean way.
      ok: true
    - who: 이송 직원에게
      icon: me
      en: This is an emergency, so I need to gown and glove fast, please stay back from the table.
      ok: true
    why: 뜻은 셋 다 '빠르게'예요. 신규에게는 빨리 하되 깨끗하게 하라고 알려 주고 이송 직원에게는 급하다는 이유와 떨어져 있으라는 말이면 충분하지만, 응급 순간에 이미 아는 순회간호사에게 포장 여는 순서까지 설명하면 그 시간이 낭비돼요. 필요한 것만 짧게 요청해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-fast
    word: fast
    ko: 빠르게
    scenes:
    - who: 순회간호사에게
      icon: me
      en: Fast means we need to move quickly, so I'll explain how quickly I need the gown on.
      ok: false
      fix: Can you gown and glove me fast? I'll call out anything that touches.
    - who: 신규 간호사에게
      icon: me
      en: In an emergency we go fast, but we still gown and glove the clean way.
      ok: true
    - who: 이송 직원에게
      icon: me
      en: This is an emergency, so I need to gown and glove fast, please stay back from the table.
      ok: true
    why: 뜻은 셋 다 '빠르게'예요. 신규에게는 빨리 하되 깨끗하게 하라고 알려 주고 이송 직원에게는 급하다는 이유와 떨어져 있으라는 말이면 충분하지만, 응급 순간에 이미 아는 순회간호사에게 '빠르게'가 무슨 뜻인지 풀어 설명하면 그 시간이 낭비돼요. 필요한 것만 짧게 요청해요.

### 뉘앙스 19·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-fast
    - w-gown
    - w-glove
    who: 간호사 → 순회간호사 · 응급 개복
    icon: me
    before:
    - ''
    - No time for the gown right now, just glove up and let's get going.
    - ''
    options:
    - No time for the gown right now, just glove up and let's get going.
    - Be quick with my gown and gloves, and keep every step clean.
    - Gown me quickly and we'll deal with any breaks later on.
    answer: Be quick with my gown and gloves, and keep every step clean.
    notes:
      Be quick with my gown and gloves, and keep every step clean.: 응급이어도 가운과 장갑의 단계를 모두 지키면서 빠르게 한다.
      No time for the gown right now, just glove up and let's get going.: 가운을 건너뛰면 팔과 몸통이 비멸균으로 필드에 닿는다.
      Gown me quickly and we'll deal with any breaks later on.: 위반은 생기는 즉시 말하고 고쳐야 하며 나중으로 미루지 않는다.
    why: 응급일수록 빨리 하라는 말이 단계를 줄이라는 말로 들리지 않게 해요. 빠르게, 그러나 모든 무균 단계를 지키라고 말해요.
    ko: 가운과 장갑을 빨리 해 주되 모든 단계는 깨끗하게 지켜 주세요

### order 19 — B와 다름
지금:
  ko 응급 신속 무균 착용 4문장 순서 · why 응급이라 빨리 하되 멸균은 지키자고 하고, 가운과 장갑을 열어 달라고 하고, 다 끼면 메스를 건넬 준비가 됐다고 하고, 이후에도 위반을 지적하자고 해요.
  - This is a crash open, gown and glove me fast but don't skip sterility. | 이건 응급 개복이에요, 빨리 입히되 멸균은 건너뛰지 마세요 | 선언
  - So open my gown and gloves, fast but clean. | 그러니 빠르지만 깨끗하게 가운과 장갑을 열어 주세요 | 요청
  - I'm gloved, so I'm ready to pass the blade. | 장갑을 다 꼈으니 메스를 건넬 준비가 됐어요 | 준비
  - With the blade ready, call out any break from here on. | 메스가 준비됐으니 이제부터 위반이 있으면 지적해 주세요 | 지적
검토 B가 본 옛 order:
  ko 응급 신속 무균 착용 4문장 순서 · why 응급이라 빨리 하되 멸균은 지키자고 하고, 가운과 장갑을 열어 달라고 하고, 다 끼면 메스날을 달라고 하고, 이후에도 위반을 지적하자고 해요.
  - This is a crash open, gown and glove me fast but don't skip sterility. | 이건 응급 개복이에요, 빨리 입히되 멸균은 건너뛰지 마세요 | 선언
  - So open my gown and gloves, fast but clean. | 그러니 빠르지만 깨끗하게 가운과 장갑을 열어 주세요 | 요청
  - I'm gloved, so hand me the blade. | 장갑을 다 꼈으니 메스날을 건네주세요 | 준비
  - With the blade in hand, call out any break from here on. | 메스날을 받았으니 이제부터 위반이 있으면 지적해 주세요 | 지적

## 20. 미착용자 필드 진입 — seed 바뀜, 전부 실음
- persona: Owen Blake (이송 직원) · mood worried · 상황을 잘 몰라 당황함 · 사과하며 물러선다 · role colleague
- tagline: Sorry, I just need to drop this off by the table—is that okay?
- brief: 미착용자가 무균 필드에 진입하면 즉시 차단하세요.
- goals: ['미착용자의 필드 진입을 즉시 차단한다', '오염된 부분을 판단해 회복한다']
- keyPhrases: ["You're unsterile, back away from the table.", 'Anything you touched is now contaminated.', 'Give us a wide margin around the field.']
- 바뀐 seed 필드: tagline
  - 옛 persona: 이송 직원 · worried · 상황을 잘 몰라 당황함 · 사과하며 물러선다
  - 옛 tagline: Stop, you're not sterile, step back from the field right now.

### 20.0 — B와 다른 필드: 없음
지금:
  en: Stop, you're not sterile, step back from the field right now.
  ko: 멈추세요, 멸균 상태가 아니시니 지금 바로 필드에서 물러서세요.
  chunks: Stop, / you're not sterile, / step back / from the field / right now / .
  goal: 1 · tag: 즉시 제지 · icon: siren
  why: Stop으로 먼저 멈추게 하고 이유를 밝힌 뒤 step back으로 물러서게 해요. right now가 지체 없이 하라는 뜻이에요.
  distractorsKo: ['멈추세요, 바닥이 젖었으니 지금 바로 필드에서 물러서세요.', '멈추세요, 멸균 상태가 아니시니 지금 바로 방에서 나가 주세요.']
  blank: sterile ← ['late', 'tired', 'sterile', 'loud']
  decoy: from the corner
    decoy@0: from the corner you're not sterile, step back from the field right now.
    decoy@1: Stop, from the corner step back from the field right now.
    decoy@2: Stop, you're not sterile, from the corner from the field right now.
    decoy@3: Stop, you're not sterile, step back from the corner right now.
    decoy@4: Stop, you're not sterile, step back from the field from the corner.

### 20.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: You're unsterile, back away from the table.
  ko: 비멸균 상태시니 테이블에서 떨어지세요.
  chunks: You're unsterile, / back away / from the table / .
  goal: 1 · tag: 제지 · icon: shield
  why: You're unsterile은 멸균 상태가 아니라는 뜻이에요. back away from…으로 떨어져 서라는 지시를 이어요.
  distractorsKo: ['바닥에 선이 있으니 테이블에서 떨어지세요.', '비멸균 상태시니 벽 쪽으로 붙어 서세요.']
  blank: table ← ['stretcher', 'table', 'window', 'ceiling']
  decoy: from the window
    decoy@0: from the window back away from the table.
    decoy@1: You're unsterile, from the window from the table.
    decoy@2: You're unsterile, back away from the window.

### 20.2 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Anything you touched is now contaminated.
  ko: 만지신 건 무엇이든 이제 오염된 거예요.
  chunks: Anything you touched / is now / contaminated / .
  goal: 2 · tag: 오염 설명 · icon: magnify
  why: Anything you touched는 만진 것이 전부 포함된다는 뜻이에요. is now contaminated로 닿은 순간 상태가 바뀌었다고 알려요.
  distractorsKo: ['들고 오신 건 무엇이든 이제 오염된 거예요.', '만지신 건 무엇이든 이제 교체할 거예요.']
  blank: touched ← ['signed', 'counted', 'labeled', 'touched']
  decoy: on the list
    decoy@0: on the list is now contaminated.
    decoy@1: Anything you touched on the list contaminated.
    decoy@2: Anything you touched is now on the list.
검토 B가 본 옛 값:
  en: Anything you touched is now contaminated.
  ko: 당신이 만진 건 무엇이든 이제 오염된 거예요.
  chunks: Anything you touched / is now / contaminated / .
  goal: 2 · tag: 오염 설명 · icon: magnify
  why: Anything you touched는 만진 것이 전부 포함된다는 뜻이에요. is now contaminated로 닿은 순간 상태가 바뀌었다고 알려요.
  distractorsKo: ['들고 오신 건 무엇이든 이제 오염된 거예요.', '당신 손은 아직 스크럽을 하지 않은 손이에요.']
  blank: touched ← ['signed', 'counted', 'labeled', 'touched']
  decoy: on the list

### 20.3 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Give us a wide margin around the field.
  ko: 필드 주위로 넓은 여유 공간을 주세요.
  chunks: Give us / a wide margin / around the field / .
  goal: 2 · tag: 공간 확보 · icon: shield
  why: Give us A는 우리에게 A를 달라는 요청이에요. a wide margin은 넓게 떨어져 달라는 부탁이에요.
  distractorsKo: ['필드 주위로는 아예 다가오지 마세요.', '필드 주위가 정리되면 그때 알려 드릴게요.']
  blank: margin ← ['margin', 'cart', 'desk', 'towel']
  decoy: a long table
    decoy@0: a long table a wide margin around the field.
    decoy@1: Give us a long table around the field.
    decoy@2: Give us a wide margin a long table.

### 20.4 — B와 다른 필드: ko, distractorsKo
지금:
  en: Step back now, anything you touched is contaminated.
  ko: 지금 물러서세요, 만지신 건 오염된 거예요.
  chunks: Step back now, / anything you touched / is contaminated / .
  goal: 1 · tag: 제지 요약 · icon: siren
  why: Step back now, anything you…처럼 물러서기와 이유를 쉼표로 묶어요. now가 바로 하라는 뜻이에요.
  distractorsKo: ['지금 물러서세요, 뒤쪽은 비멸균 구역이에요.', '지금 물러서세요, 그 손잡이도 오염됐어요.']
  blank: touched ← ['saw', 'touched', 'heard', 'asked']
  decoy: Anything you saw
    decoy@0: Anything you saw anything you touched is contaminated.
    decoy@1: Step back now, Anything you saw is contaminated.
    decoy@2: Step back now, anything you touched Anything you saw.
검토 B가 본 옛 값:
  en: Step back now, anything you touched is contaminated.
  ko: 지금 물러서세요, 당신이 만진 건 오염된 거예요.
  chunks: Step back now, / anything you touched / is contaminated / .
  goal: 1 · tag: 제지 요약 · icon: siren
  why: Step back now, anything you…처럼 물러서기와 이유를 쉼표로 묶어요. now가 바로 하라는 뜻이에요.
  distractorsKo: ['지금 물러서세요, 당신 뒤쪽은 비멸균 구역이에요.', '지금 물러서세요, 그 침대 손잡이도 오염됐어요.']
  blank: touched ← ['saw', 'touched', 'heard', 'asked']
  decoy: Anything you saw

### 뉘앙스 20·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-away
    - w-table
    - w-unsterile
    cue: A transport worker, not gowned, walks up to the sterile table to hand you a chart.
    scale:
    - Please stay back and leave it on the counter.
    - Come a little closer, but don't touch.
    - Come up to the table and set it down.
    answerAt: 0
    why: 가운을 입지 않은 사람은 멸균 필드에서 떨어져 있어야 해요. 조금만 가까이 오라는 말도 접촉할 위험을 키워요. 정중하되 분명하게 물러나 달라고 말해요.
    example: Please stay back from the table, you're not sterile.
    exKo: 테이블에서 떨어져 계세요, 멸균 상태가 아니시니까요.

### 뉘앙스 20·1 context — B와 같음
지금:
    kind: context
    words:
    - w-sterile
    word: sterile
    ko: 멸균된
    scenes:
    - who: 이송 직원에게
      icon: me
      en: This area is sterile, so please stay back and don't walk past the table.
      ok: true
    - who: 신규 간호사에게
      icon: me
      en: Sterile means free of germs, so only scrubbed people stand this close to the field.
      ok: true
    - who: 순회간호사에게
      icon: me
      en: Sterile means free of germs, so remember that nothing unsterile can cross the field.
      ok: false
      fix: Please keep anything unsterile off the field.
    why: 뜻은 셋 다 '멸균된'이에요. 수술실 용어가 낯선 이송 직원에게는 어디까지 오면 안 되는지를 쉬운 말로 알려 주고 신규에게는 무슨 뜻인지부터 풀어 주지만, 매번 필드 옆에서 일하는 순회간호사에게 같은 설명을 되풀이하면 잔소리처럼 들려요. 필요한 것만 짧게 말해요.

### 뉘앙스 20·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-stop
    - w-step
    - w-table
    who: 간호사 → 가운을 입지 않은 이송 직원 · 테이블에 다가올 때
    icon: me
    before:
    - ''
    - It's fine, just don't touch the drapes.
    - ''
    options:
    - Please stop here and step back from the table.
    - It's fine, just don't touch the drapes.
    - Come in quickly and we'll sort it out afterwards.
    answer: Please stop here and step back from the table.
    notes:
      Please stop here and step back from the table.: 가운을 입지 않은 사람은 필드에 가까이 오지 않아야 해서 바로 멈추고 물러나게 한다.
      It's fine, just don't touch the drapes.: 만지지 않아도 가까이 오는 것만으로 필드가 위험해진다.
      Come in quickly and we'll sort it out afterwards.: 들어온 뒤에 정리하면 이미 오염된 뒤다.
    why: 가운을 입지 않은 사람이 필드에 가까워지면 바로 멈추고 물러나게 해요. 괜찮다고 하거나 나중에 정리하자고 하지 않아요.
    ko: 여기서 멈추고 테이블에서 물러나 주세요

### order 20 — B와 같음
지금:
  ko 미착용자 필드 진입 4문장 순서 · why 멈추고 물러서라고 하고, 만진 것이 오염됐다고 알리고, 넓은 공간을 달라고 하고, 안전해지면 알려 주겠다고 해요.
  - Stop, you're not sterile, step back from the field right now. | 멈추세요, 멸균 상태가 아니시니 지금 바로 물러서세요 | 제지
  - Anything you touched is now contaminated, so we'll replace it. | 만진 건 이제 오염됐으니 우리가 교체할게요 | 판정
  - Please give us a wide margin around the field while we do. | 그동안 필드 주위로 넓은 공간을 주세요 | 공간
  - We'll let you know when it's safe to come back. | 안전해지면 다시 와도 된다고 알려 드릴게요 | 안내

