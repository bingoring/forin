# or-induction-airway — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 102개, 뉘앙스 41문항, order 18장. seed 바뀐 상황: [0, 1, 2, 5, 8, 9, 10, 15, 17, 18, 19, 20].

(이 파일은 상황 0~10만 담은 나눔본이다.)

## 0. 유도 전 모니터 부착 — seed 바뀜, 전부 실음
- persona: Carol Bishop (55y / Female) · mood anxious · 긴장했으나 협조적 · 조용히 따른다 · role patient
- tagline: What are all these stickers for? Is something wrong with my heart?
- brief: 마취 유도 전 환자에게 모니터 부착 과정을 설명하며 안심시키세요.
- goals: ['모니터 부착 과정을 환자에게 설명한다', '환자를 안심시키며 유도를 준비한다']
- keyPhrases: ['These stickers let us watch your heart and breathing.', 'The cuff on your arm will squeeze now and then.', "You're doing great — this is all routine."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 55y / Female · anxious · 긴장했으나 협조적 · 조용히 따른다
  - 옛 tagline: We're placing a few monitors on you before you drift off — you'll just feel some little stickers.

### 0.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: These stickers let us watch your heart and breathing.
  ko: 이 스티커들로 심장박동과 호흡을 지켜볼 거예요.
  chunks: These stickers / let us watch / your heart / and breathing / .
  goal: 1 · tag: 모니터 설명 · icon: monitor
  why: let us watch로 '우리'가 함께 지켜본다는 틀이라 감시가 환자를 위한 일로 들려요.
  distractorsKo: ['이 스티커들로 심장박동과 호흡을 보여 드릴 거예요.', '이 스티커들은 가슴과 어깨에 붙여 둘 거예요.']
  blank: breathing ← ['breathing', 'snoring', 'coughing', 'bleeding']
  decoy: and your temperature
    decoy@0: and your temperature let us watch your heart and breathing.
    decoy@1: These stickers and your temperature your heart and breathing.
    decoy@2: These stickers let us watch and your temperature and breathing.
    decoy@3: These stickers let us watch your heart and your temperature.

### 0.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The cuff on your arm will squeeze now and then.
  ko: 팔에 있는 커프가 가끔 조여올 거예요.
  chunks: The cuff / on your arm / will squeeze / now and then / .
  goal: 1 · tag: 커프 안내 · icon: stetho
  why: will squeeze와 now and then으로 조이는 느낌이 가끔 반복된다는 것을 미리 알려요.
  distractorsKo: ['팔에 있는 커프가 자주 조여올 거예요.', '팔에 있는 커프는 소매 위에 감을 거예요.']
  blank: squeeze ← ['vibrate', 'squeeze', 'slip', 'loosen']
  decoy: all night long
    decoy@0: all night long on your arm will squeeze now and then.
    decoy@1: The cuff all night long will squeeze now and then.
    decoy@2: The cuff on your arm all night long now and then.
    decoy@3: The cuff on your arm will squeeze all night long.

### 0.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: You're doing great — this is all routine.
  ko: 잘하고 계세요 — 다 정해진 순서예요.
  chunks: You're doing great / — this is / all routine / .
  goal: 2 · tag: 안심시키기 · icon: check
  why: routine은 특별한 일이 아니라 늘 하는 순서라는 뜻이라 긴장한 환자에게 안심을 줘요.
  distractorsKo: ['잘하고 계세요 — 다 정해진 부위예요.', '잘하고 계세요 — 다 가슴에 붙이는 거예요.']
  blank: routine ← ['urgent', 'unusual', 'routine', 'optional']
  decoy: and so simple
    decoy@0: and so simple — this is all routine.
    decoy@1: You're doing great and so simple all routine.
    decoy@2: You're doing great — this is and so simple.

### 0.3 — B와 다른 필드: 없음
지금:
  en: I'm putting a clip on your finger to check your oxygen.
  ko: 산소 농도를 확인하려고 손가락에 클립을 끼울게요.
  chunks: I'm putting / a clip / on your finger / to check your oxygen / .
  goal: 1 · tag: 산소 확인 · icon: monitor
  why: to check your oxygen으로 손가락 클립을 끼우는 목적을 알려 환자가 놀라지 않아요.
  distractorsKo: ['산소 농도를 확인하려고 발가락에 클립을 끼울게요.', '산소 농도를 확인하려고 손가락에 커프를 감을게요.']
  blank: oxygen ← ['temperature', 'sugar', 'pressure', 'oxygen']
  decoy: on your ear
    decoy@0: on your ear a clip on your finger to check your oxygen.
    decoy@1: I'm putting on your ear on your finger to check your oxygen.
    decoy@2: I'm putting a clip on your ear to check your oxygen.
    decoy@3: I'm putting a clip on your finger on your ear.

### 0.4 — B와 다른 필드: 없음
지금:
  en: You'll feel a little squeeze, and then we're all set.
  ko: 살짝 조이는 느낌이 들고 나면 다 준비된 거예요.
  chunks: You'll feel / a little squeeze, / and then / we're all set / .
  goal: 2 · tag: 느낌 안내 · icon: faceWorried
  why: a little squeeze로 불편함이 작고 짧다는 것을 알려 겁을 덜어 줘요.
  distractorsKo: ['살짝 따끔한 느낌이 들고 나면 다 준비된 거예요.', '살짝 조이는 느낌이 들고 나면 커프가 풀려요.']
  blank: little ← ['little', 'strong', 'long', 'painful']
  decoy: and then it hurts
    decoy@0: and then it hurts a little squeeze, and then we're all set.
    decoy@1: You'll feel and then it hurts and then we're all set.
    decoy@2: You'll feel a little squeeze, and then it hurts we're all set.
    decoy@3: You'll feel a little squeeze, and then and then it hurts.

### 0.5 — B와 다른 필드: 없음
지금:
  en: Just relax for me while I get everything connected.
  ko: 제가 다 연결하는 동안 긴장을 풀고 계세요.
  chunks: Just relax / for me / while I get / everything connected / .
  goal: 2 · tag: 긴장 풀기 · icon: me
  why: for me를 붙여 환자에게 부탁하는 말투로 부드럽게 들리고, while로 연결이 끝나는 동안임을 알려요.
  distractorsKo: ['제가 다 연결하는 동안 편하게 앉아 계세요.', '제가 다 연결하는 동안 눈을 감고 계세요.']
  blank: relax ← ['stand', 'relax', 'sit', 'turn']
  decoy: the room ready
    decoy@0: the room ready for me while I get everything connected.
    decoy@1: Just relax the room ready while I get everything connected.
    decoy@2: Just relax for me the room ready everything connected.
    decoy@3: Just relax for me while I get the room ready.

### 뉘앙스 0·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-cuff
    - w-squeeze
    - w-arm
    cue: 긴장한 환자가 팔에 감긴 커프가 아프냐고 묻는다. 어떻게 안내할까?
    scale:
    - It's nothing at all, so there's no need to worry.
    - It's a cuff on your arm, and it stays there for a while.
    - It squeezes for a moment and then lets go again.
    answerAt: 2
    why: 환자가 알고 싶은 건 무엇을 느끼느냐예요. 대수롭지 않다고만 하면 질문이 무시된 느낌이 들고, 팔에 있다고만 하면 정보가 없어요. 조였다가 풀리는 느낌을 미리 말해 주면 놀라지 않아요.
    example: It squeezes for a moment and then lets go again.
    exKo: 잠깐 조였다가 다시 풀려요.

### 뉘앙스 0·1 context — B와 같음
지금:
    kind: context
    words:
    - w-cuff
    word: cuff
    ko: 커프
    scenes:
    - who: 환자에게 (안내)
      icon: me
      en: The cuff on your arm will squeeze now and then.
      ok: true
    - who: 환자에게 (장비 설명)
      icon: me
      en: The NIBP cuff will auto-cycle at a preset interval.
      ok: false
      fix: The cuff on your arm will squeeze a little every so often.
    - who: 마취과 의사에게 (보고)
      icon: speech
      en: BP cuff is on and cycling.
      ok: true
    why: 뜻은 셋 다 팔에 감는 혈압 커프예요. 동료에게는 짧은 장비 용어가 맞지만, 환자에게는 이 말이 어떤 느낌인지 남지 않아요. 환자에게는 가끔 팔을 조인다고 쉬운 말로 알려요.

### 뉘앙스 0·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-sticker
    - w-watch
    - w-heart
    who: 순회간호사 → 환자 · 스티커를 붙이며
    icon: me
    before:
    - ''
    - They're just stickers, you don't need to know.
    - ''
    options:
    - They let us keep watching your heart and breathing.
    - They're just stickers, you don't need to know.
    - They're wired to a machine, and it's complicated.
    answer: They let us keep watching your heart and breathing.
    notes:
      They let us keep watching your heart and breathing.: 무엇을 지켜보는지 쉬운 말로 알려 줘서 불안을 줄인다.
      They're just stickers, you don't need to know.: 질문을 막는 말이라 환자가 더 불안해하고 다음 질문을 삼킨다.
      They're wired to a machine, and it's complicated.: 설명을 포기하는 말이라 환자가 이유를 알 수 없다.
    why: 환자가 모니터를 붙이는 이유를 물으면 쉬운 말로 무엇을 지켜보는지 알려요. 알 필요 없다고 하면 불안이 커지고, 복잡하다고만 하면 설명을 포기한 거예요.
    ko: 심장과 호흡을 계속 지켜보려고 붙이는 거예요

### order 0 — B와 같음
지금:
  ko 모니터 부착 안내 4문장 순서 · why 스티커로 무엇을 지켜보는지 먼저 알리고, 그것을 붙인 뒤 손가락 클립을 끼우며 조이는 느낌을 미리 안내하고, 다 될 때까지 긴장을 풀게 해요.
  - These stickers let us watch your heart and breathing. | 이 스티커들로 심장박동과 호흡을 지켜볼 거예요 | 안내
  - With those on, I'm putting a clip on your finger to check your oxygen. | 스티커를 붙였으니 산소 농도를 확인하려고 손가락에 클립을 끼울게요 | 부착
  - It'll feel like a little squeeze, and then we're all set. | 클립이 살짝 조이는 느낌이 들고 나면 다 준비된 거예요 | 느낌
  - Until then, just relax for me while I get everything connected. | 그때까지 제가 다 연결하는 동안 긴장을 풀고 계세요 | 안심

## 1. 사전 산소화 보조 — seed 바뀜, 전부 실음
- persona: Dennis Krause (62y / Male) · mood anxious · 순응적이나 불안 · 지시를 따르려 애쓴다 · role patient
- tagline: Do I really need this mask? It feels like I can't get enough air.
- brief: 마취 유도 전 환자의 preoxygenation을 보조하며 마스크 호흡을 안내하세요.
- goals: ['환자의 사전 산소화를 효과적으로 보조한다', '마스크 호흡을 안내해 협조를 얻는다']
- keyPhrases: ['Take slow, deep breaths through the mask.', 'This builds up your oxygen before we start.', "You're breathing perfectly — keep it steady."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 62y / Male · anxious · 순응적이나 불안 · 지시를 따르려 애쓴다
  - 옛 tagline: Just breathe normally through the mask for me — this oxygen keeps you safe while you fall asleep.

### 1.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Take slow, deep breaths through the mask.
  ko: 마스크로 천천히 깊게 숨을 쉬세요.
  chunks: Take slow, / deep breaths / through the mask / .
  goal: 1 · tag: 호흡 지시 · icon: mic
  why: slow, deep으로 숨의 속도와 깊이를 함께 지시해서 환자가 따라 하기 쉬워요.
  distractorsKo: ['마스크로 편안하게 깊게 숨을 쉬세요.', '마스크는 코와 입을 함께 덮어요.']
  blank: deep ← ['shallow', 'short', 'deep', 'quick']
  decoy: through your nose
    decoy@0: through your nose deep breaths through the mask.
    decoy@1: Take slow, through your nose through the mask.
    decoy@2: Take slow, deep breaths through your nose.

### 1.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: This builds up your oxygen before we start.
  ko: 시작하기 전에 이게 산소를 채워 줘요.
  chunks: This builds up / your oxygen / before we start / .
  goal: 1 · tag: 이유 설명 · icon: bulb
  why: before we start로 이 호흡이 시작 전 준비라는 이유를 밝혀 환자가 따르는 까닭을 알려요.
  distractorsKo: ['산소를 채우기 전에 마스크를 얼굴에 맞춰요.', '시작하기 전에 침대 머리를 올릴게요.']
  blank: oxygen ← ['energy', 'strength', 'fluids', 'oxygen']
  decoy: for a while
    decoy@0: for a while your oxygen before we start.
    decoy@1: This builds up for a while before we start.
    decoy@2: This builds up your oxygen for a while.

### 1.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: You're breathing perfectly — keep it steady.
  ko: 숨을 아주 잘 쉬고 계세요 — 그대로 안정적으로 계속하세요.
  chunks: You're breathing / perfectly / — keep it steady / .
  goal: 2 · tag: 호흡 칭찬 · icon: check
  why: keep it steady는 지금 하는 것을 그대로 유지하라는 요청이라 칭찬과 지시가 한 문장에 있어요.
  distractorsKo: ['숨을 조금 빠르게 쉬고 계세요 — 그대로 계속하세요.', '숨을 아주 잘 쉬고 계세요 — 이제 눈을 감고 계세요.']
  blank: steady ← ['steady', 'shallow', 'fast', 'loud']
  decoy: very slowly
    decoy@0: very slowly perfectly — keep it steady.
    decoy@1: You're breathing very slowly — keep it steady.
    decoy@2: You're breathing perfectly very slowly.
검토 B가 본 옛 값:
  en: You're breathing perfectly — keep it steady.
  ko: 숨을 아주 잘 쉬고 계세요 — 그대로 안정적으로 계속하세요.
  chunks: You're breathing perfectly / — keep it / steady / .
  goal: 2 · tag: 호흡 칭찬 · icon: check
  why: keep it steady는 지금 하는 것을 그대로 유지하라는 요청이라 칭찬과 지시가 한 문장에 있어요.
  distractorsKo: ['숨을 조금 빠르게 쉬고 계세요 — 그대로 계속하세요.', '숨을 아주 잘 쉬고 계세요 — 이제 눈을 감고 계세요.']
  blank: steady ← ['steady', 'shallow', 'fast', 'loud']
  decoy: very slowly

### 1.3 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: You'll start to feel sleepy once the medicine goes in.
  ko: 약이 들어가면 졸린 느낌이 시작될 거예요.
  chunks: You'll start / to feel sleepy / once the medicine / goes in / .
  goal: 2 · tag: 느낌 안내 · icon: faceWorried
  why: 시간 약속 대신 once the medicine goes in으로 약이 들어간 때를 기준으로 말해 지킬 수 있는 안내가 돼요.
  distractorsKo: ['약이 들어가면 가벼운 느낌이 시작될 거예요.', '약이 들어가면 찬 느낌이 시작될 거예요.']
  blank: sleepy ← ['hungry', 'sleepy', 'cold', 'numb']
  decoy: wears off
    decoy@0: wears off to feel sleepy once the medicine goes in.
    decoy@1: You'll start wears off once the medicine goes in.
    decoy@2: You'll start to feel sleepy wears off goes in.
    decoy@3: You'll start to feel sleepy once the medicine wears off.
검토 B가 본 옛 값:
  en: You'll start to feel sleepy in just a minute.
  ko: 곧 졸린 느낌이 시작될 거예요.
  chunks: You'll start / to feel / sleepy / in just a minute / .
  goal: 2 · tag: 느낌 안내 · icon: faceWorried
  why: in just a minute로 졸림이 곧 온다는 시간감을 알려 환자가 놀라지 않아요.
  distractorsKo: ['곧 따뜻한 느낌이 시작돼요.', '곧 가벼운 느낌이 시작될 거예요.']
  blank: sleepy ← ['hungry', 'sleepy', 'cold', 'numb']
  decoy: in this bed

### 1.4 — B와 다른 필드: 없음
지금:
  en: When you wake up, it will all be over.
  ko: 깨어나시면 다 끝나 있을 거예요.
  chunks: When you / wake up, / it will / all be over / .
  goal: 2 · tag: 결과 안내 · icon: calendar
  why: When you wake up으로 시간을 먼저 잡고 결과를 말하는 어순이에요.
  distractorsKo: ['집에 가시면 다 끝나 있을 거예요.', '깨어나시면 회복실에 계실 거예요.']
  blank: wake up ← ['go home', 'sit up', 'wake up', 'lie down']
  decoy: get home,
    decoy@0: get home, wake up, it will all be over.
    decoy@1: When you get home, it will all be over.
    decoy@2: When you wake up, get home, all be over.
    decoy@3: When you wake up, it will get home,.

### 1.5 — B와 다른 필드: 없음
지금:
  en: I'll stay right here with you until you're asleep.
  ko: 잠드실 때까지 바로 여기 옆에 있을게요.
  chunks: I'll stay / right here / with you / until you're asleep / .
  goal: 2 · tag: 곁에 있기 · icon: handshake2
  why: right here with you로 환자 옆을 지키는 사람이 있다는 안정감을 줘요.
  distractorsKo: ['잠드실 때까지 마스크를 잡고 있을게요.', '잠드실 때까지 이불을 덮어 드릴게요.']
  blank: asleep ← ['awake', 'numb', 'dizzy', 'asleep']
  decoy: until it's over
    decoy@0: until it's over right here with you until you're asleep.
    decoy@1: I'll stay until it's over with you until you're asleep.
    decoy@2: I'll stay right here until it's over until you're asleep.
    decoy@3: I'll stay right here with you until it's over.

### 뉘앙스 1·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-slow
    - w-deep
    - w-breathe
    cue: 마스크를 쓴 환자가 긴장해서 숨을 얕고 급하게 쉰다. 호흡을 어떻게 이끌까?
    scale:
    - Nice and slow through the mask — you're doing well.
    - Deeper breaths now, you need to do more than that.
    - Breathe deep and fast — you're not doing it right!
    answerAt: 0
    why: 사전 산소화는 환자가 편하게 협조해야 잘돼요. 천천히 깊게 쉬도록 격려하며 이끌고, 다그치면 긴장해서 숨이 더 흐트러져요. 산소 농도 같은 설정은 마취과가 정해요.
    example: Nice and slow through the mask — you're doing well.
    exKo: 마스크로 천천히 쉬세요 — 잘하고 계세요.

### 뉘앙스 1·1 context — B와 같음
지금:
    kind: context
    words:
    - w-oxygen
    word: oxygen
    ko: 산소
    scenes:
    - who: 환자에게 (안내)
      icon: me
      en: This oxygen helps keep you safe while you fall asleep.
      ok: true
    - who: 마취과 의사에게 (보고)
      icon: speech
      en: Oxygen is flowing and the mask is on.
      ok: true
    - who: 환자에게 (장비 설명)
      icon: me
      en: We're flushing nitrogen out of your lungs with high-flow oxygen.
      ok: false
      fix: This oxygen fills your lungs, so you have extra while you fall asleep.
    why: 뜻은 셋 다 산소예요. 환자에게 질소를 뺀다는 식으로 말하면 알아듣기 어렵고 겁을 줘요. 왜 마스크로 산소를 주는지를 쉬운 말로 알려요.

### 뉘앙스 1·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-stay
    - w-asleep
    who: 순회간호사 → 환자 · 마스크 호흡 중
    icon: me
    before:
    - ''
    - Nothing can go wrong, I promise you.
    - ''
    options:
    - Nothing can go wrong, I promise you.
    - We're right here watching you, even after you're asleep.
    - Please stop asking and just breathe.
    answer: We're right here watching you, even after you're asleep.
    notes:
      Nothing can go wrong, I promise you.: 지킬 수 없는 약속이에요. 마취에는 위험이 전혀 없다고 할 수 없어서 환자가 나중에 믿음을 잃는다.
      We're right here watching you, even after you're asleep.: 저희가 하는 일(곁에서 지켜봄)을 말해 안심시키고, 결과를 보장하지 않는다.
      Please stop asking and just breathe.: 환자의 불안을 외면하고 다그쳐 협조를 해친다.
    why: 긴장한 환자에게는 결과를 장담하는 대신 우리가 하고 있는 일을 말해 안심시켜요. 모든 게 잘될 거라는 약속은 지킬 수 없고, 다그치면 협조가 깨져요.
    ko: 잠드신 뒤에도 저희가 바로 곁에서 지켜봐요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-stay
    - w-asleep
    who: 순회간호사 → 환자 · 마스크 호흡 중
    icon: me
    before:
    - ''
    - Nothing can go wrong, I promise you.
    - ''
    options:
    - Nothing can go wrong, I promise you.
    - We're right here watching you the whole time.
    - Please stop asking and just breathe.
    answer: We're right here watching you the whole time.
    notes:
      Nothing can go wrong, I promise you.: 지킬 수 없는 약속이에요. 마취에는 위험이 전혀 없다고 할 수 없어서 환자가 나중에 믿음을 잃는다.
      We're right here watching you the whole time.: 저희가 하는 일(곁에서 지켜봄)을 말해 안심시키고, 결과를 보장하지 않는다.
      Please stop asking and just breathe.: 환자의 불안을 외면하고 다그쳐 협조를 해친다.
    why: 긴장한 환자에게는 결과를 장담하는 대신 우리가 하고 있는 일을 말해 안심시켜요. 모든 게 잘될 거라는 약속은 지킬 수 없고, 다그치면 협조가 깨져요.
    ko: 저희가 계속 곁에서 지켜보고 있어요

### order 1 — B와 다름
지금:
  ko 사전 산소화 안내 4문장 순서 · why 마스크가 도움이 된다고 답하며 호흡을 지시하고, 그렇게 쉬는 숨이 산소를 채운다는 이유를 알리고, 약이 들어가면 졸릴 거라고 안내한 뒤, 잠드는 동안 곁에 있겠다고 안심시켜요.
  - It really helps — take slow, deep breaths through the mask. | 정말 도움이 돼요 — 마스크로 천천히 깊게 숨을 쉬세요 | 지시
  - Breathing like that builds up your oxygen before we start. | 그렇게 숨을 쉬면 시작하기 전에 산소가 채워져요 | 이유
  - You'll start to feel sleepy once the medicine goes in. | 약이 들어가면 졸린 느낌이 시작될 거예요 | 느낌
  - As you drift off, I'll stay right here with you. | 잠드시는 동안 바로 여기 옆에 있을게요 | 안심
검토 B가 본 옛 order:
  ko 사전 산소화 안내 4문장 순서 · why 호흡을 지시하고, 그것이 산소를 채운다는 이유를 알리고, 곧 졸릴 거라고 안내한 뒤, 잠드는 동안 곁에 있겠다고 안심시켜요.
  - Take slow, deep breaths through the mask. | 마스크로 천천히 깊게 숨을 쉬세요 | 지시
  - That builds up your oxygen before we start. | 그게 시작하기 전에 산소를 채워 줘요 | 이유
  - You'll start to feel sleepy in just a minute. | 곧 졸린 느낌이 시작될 거예요 | 느낌
  - As you drift off, I'll stay right here with you. | 잠드시는 동안 바로 여기 옆에 있을게요 | 안심

## 2. 삽관 기구 준비 — seed 바뀜, 전부 실음
- persona: Ian Foster (마취과 의사) · mood neutral · 체계적이고 명료함 · 필요 물품을 지정한다 · role colleague
- tagline: Let's get the blade, tube, and stylet ready before we put him to sleep.
- brief: 삽관에 필요한 물품을 점검하고 마취의와 규격을 확인해 준비하세요.
- goals: ['삽관 물품을 규격에 맞게 준비한다', '마취의와 장비를 확인하고 점검한다']
- keyPhrases: ['The laryngoscope and tube are ready and checked.', 'Which tube size and blade would you like?', 'Stylet and backup are within reach.']
- 바뀐 seed 필드: tagline
  - 옛 persona: 마취과 의사 · neutral · 체계적이고 명료함 · 필요 물품을 지정한다
  - 옛 tagline: Let's have the blade, tube, and stylet ready — what size ET tube do you want for him?

### 2.0 (keyPhrase) — B와 다른 필드: blank
지금:
  en: The laryngoscope and tube are ready and checked.
  ko: 후두경과 튜브는 준비되고 확인됐어요.
  chunks: The laryngoscope / and tube / are ready / and checked / .
  goal: 1 · tag: 준비 보고 · icon: check
  why: ready and checked로 준비와 확인을 함께 말해 단순 준비가 아니라 점검까지 끝났음을 알려요.
  distractorsKo: ['후두경과 튜브는 준비됐고 확인 전이에요.', '후두경과 튜브는 트레이에 올려 뒀어요.']
  blank: laryngoscope ← ['laryngoscope', 'incision', 'appendectomy', 'anatomy']
  decoy: are purple
    decoy@0: are purple and tube are ready and checked.
    decoy@1: The laryngoscope are purple are ready and checked.
    decoy@2: The laryngoscope and tube are purple and checked.
    decoy@3: The laryngoscope and tube are ready are purple.
검토 B가 본 옛 값:
  en: The laryngoscope and tube are ready and checked.
  ko: 후두경과 튜브는 준비되고 확인됐어요.
  chunks: The laryngoscope / and tube / are ready / and checked / .
  goal: 1 · tag: 준비 보고 · icon: check
  why: ready and checked로 준비와 확인을 함께 말해 단순 준비가 아니라 점검까지 끝났음을 알려요.
  distractorsKo: ['후두경과 튜브는 준비됐고 확인 전이에요.', '후두경과 튜브는 트레이에 올려 뒀어요.']
  blank: laryngoscope ← ['laryngoscope', 'consent', 'wristband', 'schedule']
  decoy: are purple

### 2.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Which tube size and blade would you like?
  ko: 튜브 사이즈와 블레이드는 어떤 걸로 하시겠어요?
  chunks: Which tube size / and blade / would you like / ?
  goal: 1 · tag: 선택 질문 · icon: speech
  why: Which ...?로 고르는 질문을 던져 크기와 블레이드를 마취과 의사가 정하도록 해요.
  distractorsKo: ['튜브 사이즈와 블레이드는 몇 개씩 준비할까요?', '튜브 사이즈와 블레이드는 카트에서 꺼내 둘까요?']
  blank: blade ← ['brand', 'blade', 'color', 'label']
  decoy: and cuff type
    decoy@0: and cuff type and blade would you like?
    decoy@1: Which tube size and cuff type would you like?
    decoy@2: Which tube size and blade and cuff type?

### 2.2 (keyPhrase) — B와 다른 필드: ko, chunks, decoy, distractorsKo, blank
지금:
  en: Stylet and backup are within reach.
  ko: 스타일렛과 예비 기구는 손 닿는 곳에 있어요.
  chunks: Stylet / and backup / are within reach / .
  goal: 1 · tag: 물품 위치 · icon: pushpin
  why: within reach로 손을 뻗으면 닿는 거리라는 뜻이라 필요할 때 바로 쓸 수 있다는 걸 알려요.
  distractorsKo: ['스타일렛과 예비 기구는 카트 안쪽에 있어요.', '스타일렛과 예비 기구는 둘째 서랍에 있어요.']
  blank: backup ← ['fracture', 'swelling', 'backup', 'diagnosis']
  decoy: are within the cabinet
    decoy@0: are within the cabinet and backup are within reach.
    decoy@1: Stylet are within the cabinet are within reach.
    decoy@2: Stylet and backup are within the cabinet.
검토 B가 본 옛 값:
  en: Stylet and backup are within reach.
  ko: 스타일렛과 예비 물품은 손 닿는 곳에 있어요.
  chunks: Stylet and backup / are within / reach / .
  goal: 1 · tag: 물품 위치 · icon: pushpin
  why: within reach로 손을 뻗으면 닿는 거리라는 뜻이라 필요할 때 바로 쓸 수 있다는 걸 알려요.
  distractorsKo: ['스타일렛과 예비 물품은 카트 안쪽에 있어요.', '스타일렛과 예비 물품은 둘째 서랍에 있어요.']
  blank: backup ← ['consent', 'billing', 'backup', 'schedule']
  decoy: the cabinet

### 2.3 — B와 다른 필드: 없음
지금:
  en: I'll set the stylet inside the tube now.
  ko: 지금 튜브 안에 스타일렛을 넣어 둘게요.
  chunks: I'll set / the stylet / inside the tube / now / .
  goal: 1 · tag: 준비 행동 · icon: scalpel
  why: I'll set으로 지금 직접 하는 행동을 말하고 now로 시점을 분명히 해요.
  distractorsKo: ['스타일렛 넣게 튜브 포장을 먼저 뜯어 둘게요.', '지금 튜브 안에 윤활제를 발라 둘게요.']
  blank: stylet ← ['syringe', 'catheter', 'gauze', 'stylet']
  decoy: next to the cart
    decoy@0: next to the cart the stylet inside the tube now.
    decoy@1: I'll set next to the cart inside the tube now.
    decoy@2: I'll set the stylet next to the cart now.
    decoy@3: I'll set the stylet inside the tube next to the cart.

### 2.4 — B와 다른 필드: 없음
지금:
  en: Let's confirm the blade size before he's asleep.
  ko: 환자분이 잠들기 전에 블레이드 사이즈를 확인해요.
  chunks: Let's confirm / the blade size / before he's asleep / .
  goal: 2 · tag: 사전 확인 · icon: magnify
  why: before he's asleep로 확인이 유도보다 앞서야 한다는 순서를 밝혀요.
  distractorsKo: ['환자분이 눕기 전에 블레이드 사이즈를 확인해요.', '블레이드 사이즈를 확인하게 카트를 열어 둬요.']
  blank: size ← ['size', 'brand', 'color', 'price']
  decoy: in the hallway
    decoy@0: in the hallway the blade size before he's asleep.
    decoy@1: Let's confirm in the hallway before he's asleep.
    decoy@2: Let's confirm the blade size in the hallway.

### 2.5 — B와 다른 필드: chunks
지금:
  en: Everything's laid out in case you need it fast.
  ko: 빨리 필요할 때를 대비해 다 펼쳐 놓았어요.
  chunks: Everything's / laid out / in case / you need it fast / .
  goal: 2 · tag: 대비 보고 · icon: bell
  why: in case you need it fast로 빨리 필요할 때를 미리 대비했다는 이유를 알려요.
  distractorsKo: ['빨리 필요할 때를 대비해 다 닦아 놓았어요.', '빨리 필요할 때를 대비해 다 두 벌 놓았어요.']
  blank: fast ← ['daily', 'fast', 'alone', 'quietly']
  decoy: twice
    decoy@0: twice laid out in case you need it fast.
    decoy@1: Everything's twice in case you need it fast.
    decoy@2: Everything's laid out twice you need it fast.
    decoy@3: Everything's laid out in case twice.
검토 B가 본 옛 값:
  en: Everything's laid out in case you need it fast.
  ko: 빨리 필요할 때를 대비해 다 펼쳐 놓았어요.
  chunks: Everything's laid out / in case / you need it / fast / .
  goal: 2 · tag: 대비 보고 · icon: bell
  why: in case you need it fast로 빨리 필요할 때를 미리 대비했다는 이유를 알려요.
  distractorsKo: ['빨리 필요할 때를 대비해 다 닦아 놓았어요.', '빨리 필요할 때를 대비해 다 두 벌 놓았어요.']
  blank: fast ← ['daily', 'fast', 'alone', 'quietly']
  decoy: twice

### 뉘앙스 2·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-confirm
    - w-blade
    - w-size
    cue: 삽관 직전이다. 마취과 의사에게 블레이드 규격을 어떻게 물을까?
    scale:
    - Is the blade okay, or maybe something different?
    - Which blade size would you like me to have ready?
    - Tell me the blade size right now — I'm waiting.
    answerAt: 1
    why: 삽관 규격은 마취과 의사가 정해요. 간호사는 어떤 것을 준비할지 정중하고 분명하게 묻고, 막연하게 물으면 답이 안 되며, 재촉하면 유도 직전에 분위기만 급해져요.
    example: Which blade size would you like me to have ready?
    exKo: 어떤 블레이드 사이즈를 준비해 둘까요?

### 뉘앙스 2·1 context — B와 같음
지금:
    kind: context
    words:
    - w-tube
    word: tube
    ko: 튜브
    scenes:
    - who: 환자에게 (잠들기 전)
      icon: me
      en: The ET tube goes past your vocal cords once you're under.
      ok: false
      fix: We'll place a small breathing tube once you're asleep.
    - who: 마취과 의사에게 (보고)
      icon: speech
      en: The tube and stylet are ready and checked.
      ok: true
    - who: 물품 기록
      icon: board
      en: Tube checked and cuff tested before induction.
      ok: true
    why: 뜻은 셋 다 호흡용 튜브예요. 동료에게는 ET tube라고 간단히 말해도 되지만, 환자에게 성대 같은 말을 풀이 없이 하면 겁이 나요. 환자에게는 숨 쉬게 도와줄 작은 관이라고 알려요.

### 뉘앙스 2·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-laryngoscope
    - w-tube
    - w-reach
    who: 순회간호사 → 마취과 의사 · 기구 준비 보고
    icon: speech
    before:
    - ''
    - Everything's probably fine over here.
    - ''
    options:
    - Everything's probably fine over here.
    - I'll grab whatever you end up needing.
    - Laryngoscope, tube, and stylet are checked and within reach.
    answer: Laryngoscope, tube, and stylet are checked and within reach.
    notes:
      Everything's probably fine over here.: 아마 괜찮다는 말은 확인한 것이 없어서 믿고 유도에 들어갈 수 없다.
      I'll grab whatever you end up needing.: 필요한 순간에 가져오겠다는 말은 늦고, 지금 준비돼 있는지 알 수 없다.
      Laryngoscope, tube, and stylet are checked and within reach.: 무엇을 확인했고 어디 있는지 구체적으로 말해 바로 쓸 수 있다.
    why: 유도 직전에는 준비 상태를 확인한 대로 구체적으로 보고해요. 아마 괜찮다거나 나중에 가져오겠다는 말로는 마취과가 믿고 시작할 수 없어요.
    ko: 후두경, 튜브, 스타일렛을 확인했고 손 닿는 곳에 있어요

### order 2 — B와 같음
지금:
  ko 삽관 기구 준비 4문장 순서 · why 점검된 기구를 보고한 뒤 그 튜브의 크기를 묻고, 고른 크기에 맞춰 스타일렛을 넣고, 그렇게 마친 뒤 다 펼쳐 놓았다고 알려요.
  - The laryngoscope and tube are ready and checked. | 후두경과 튜브는 준비되고 확인됐어요 | 보고
  - Which size and blade would you like for that tube? | 그 튜브는 사이즈와 블레이드를 어떤 걸로 하시겠어요? | 질문
  - I'll set the stylet inside the tube for that size now. | 그 사이즈에 맞는 튜브에 지금 스타일렛을 넣어 둘게요 | 준비
  - With that done, everything's laid out in case you need it fast. | 그걸 마쳤으니 빨리 필요할 때를 대비해 다 펼쳐 놓았어요 | 대비

## 3. 흡인기 준비
- persona: Susan Ambrose (마취과 의사) · mood neutral · 대비가 철저함 · 준비를 지시한다 · role colleague
- tagline: Make sure suction is on and within reach before we induce — I want it ready if he vomits.
- brief: 유도 전 흡인기를 작동 상태로 준비해 즉시 사용 가능하게 배치하세요.
- goals: ['흡인기를 작동 상태로 준비한다', '즉시 사용 가능하도록 배치한다']
- keyPhrases: ['Suction is on and tested.', 'The Yankauer is right here within reach.', "I'll keep it ready throughout induction."]

### 3.0 (keyPhrase) — B와 다른 필드: chunks, decoy, blank
지금:
  en: Suction is on and tested.
  ko: 흡인기는 켜져 있고 확인했어요.
  chunks: Suction / is on / and tested / .
  goal: 1 · tag: 흡인기 보고 · icon: check
  why: on and tested로 켜져 있다는 것과 시험까지 마쳤다는 것을 함께 말해 준비 완료를 분명히 해요.
  distractorsKo: ['흡인기는 켜졌고 확인 전이에요.', '흡인기는 관이 길게 이어졌어요.']
  blank: tested ← ['intubated', 'sedated', 'tested', 'sutured']
  decoy: is brand new
    decoy@0: is brand new is on and tested.
    decoy@1: Suction is brand new and tested.
    decoy@2: Suction is on is brand new.
검토 B가 본 옛 값:
  en: Suction is on and tested.
  ko: 흡인기는 켜져 있고 확인했어요.
  chunks: Suction is / on / and tested / .
  goal: 1 · tag: 흡인기 보고 · icon: check
  why: on and tested로 켜져 있다는 것과 시험까지 마쳤다는 것을 함께 말해 준비 완료를 분명히 해요.
  distractorsKo: ['흡인기는 켜졌고 확인 전이에요.', '흡인기는 관이 길게 이어졌어요.']
  blank: tested ← ['billed', 'scheduled', 'tested', 'recycled']
  decoy: brand new

### 3.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: The Yankauer is right here within reach.
  ko: 얀카우어는 바로 손 닿는 곳에 있어요.
  chunks: The Yankauer / is right here / within reach / .
  goal: 1 · tag: 위치 보고 · icon: pushpin
  why: right here within reach로 지금 손이 닿는 거리에 있다는 것을 알려요.
  distractorsKo: ['얀카우어는 끝이 넓은 단단한 관이에요.', '얀카우어는 바로 옆에 포장째 있어요.']
  blank: Yankauer ← ['Foley', 'trocar', 'speculum', 'Yankauer']
  decoy: from the wall
    decoy@0: from the wall is right here within reach.
    decoy@1: The Yankauer from the wall within reach.
    decoy@2: The Yankauer is right here from the wall.
검토 B가 본 옛 값:
  en: The Yankauer is right here within reach.
  ko: 얀카우어는 바로 손 닿는 곳에 있어요.
  chunks: The Yankauer is / right here / within reach / .
  goal: 1 · tag: 위치 보고 · icon: pushpin
  why: right here within reach로 지금 손이 닿는 거리에 있다는 것을 알려요.
  distractorsKo: ['얀카우어는 끝이 넓은 단단한 관이에요.', '얀카우어는 바로 옆에 포장째 있어요.']
  blank: Yankauer ← ['Foley', 'trocar', 'speculum', 'Yankauer']
  decoy: from the wall

### 3.5 — B와 다른 필드: chunks
지금:
  en: Everything's set for a smooth induction.
  ko: 순조로운 유도를 위해 다 준비됐어요.
  chunks: Everything's / set / for a smooth induction / .
  goal: 2 · tag: 준비 마무리 · icon: star
  why: smooth induction으로 준비의 목적이 매끄러운 유도임을 밝혀 마무리해요.
  distractorsKo: ['순조로운 유도를 위해 거의 준비됐어요.', '빠른 유도를 위해 다 준비됐어요.']
  blank: smooth ← ['long', 'noisy', 'late', 'smooth']
  decoy: a short case
    decoy@0: a short case set for a smooth induction.
    decoy@1: Everything's a short case for a smooth induction.
    decoy@2: Everything's set a short case.
검토 B가 본 옛 값:
  en: Everything's set for a smooth induction.
  ko: 순조로운 유도를 위해 다 준비됐어요.
  chunks: Everything's / set for / a smooth induction / .
  goal: 2 · tag: 준비 마무리 · icon: star
  why: smooth induction으로 준비의 목적이 매끄러운 유도임을 밝혀 마무리해요.
  distractorsKo: ['순조로운 유도를 위해 거의 준비됐어요.', '빠른 유도를 위해 다 준비됐어요.']
  blank: smooth ← ['long', 'noisy', 'late', 'smooth']
  decoy: a short case

## 4. 유도 약물 확인
- persona: Robert Chan (마취과 의사) · mood neutral · 신중하고 정확함 · 복창을 요청한다 · role colleague
- tagline: Let's verify the induction drugs together — read me back the propofol and the paralytic doses.
- brief: 유도 약물의 종류와 용량을 마취의와 이중 확인해 안전하게 준비하세요.
- goals: ['유도 약물의 종류와 용량을 확인한다', '마취의와 이중 확인으로 안전을 확보한다']
- keyPhrases: ['Propofol is drawn up and labeled.', 'Let me read back the paralytic dose to you.', 'All induction meds are checked and ready.']

### 4.0 (keyPhrase) — B와 다른 필드: ko, chunks, decoy, distractorsKo, blank
지금:
  en: Propofol is drawn up and labeled.
  ko: 프로포폴은 뽑아 두었고 라벨도 붙어 있어요.
  chunks: Propofol / is drawn up / and labeled / .
  goal: 1 · tag: 약 준비 보고 · icon: pill
  why: drawn up and labeled로 뽑아 두었다는 것과 라벨까지 붙였다는 것을 함께 알려요.
  distractorsKo: ['프로포폴은 뽑아 두었지만 라벨은 아직이에요.', '프로포폴은 라벨이 붙은 바이알 그대로예요.']
  blank: labeled ← ['labeled', 'inflated', 'intubated', 'sutured']
  decoy: is white
    decoy@0: is white is drawn up and labeled.
    decoy@1: Propofol is white and labeled.
    decoy@2: Propofol is drawn up is white.
검토 B가 본 옛 값:
  en: Propofol is drawn up and labeled.
  ko: 프로포폴은 준비됐고 라벨도 붙였어요.
  chunks: Propofol is / drawn up / and labeled / .
  goal: 1 · tag: 약 준비 보고 · icon: pill
  why: drawn up and labeled로 뽑아 두었다는 것과 라벨까지 붙였다는 것을 함께 알려요.
  distractorsKo: ['프로포폴은 준비됐지만 라벨은 아직이에요.', '프로포폴은 주사기에 뽑아 뒀어요.']
  blank: labeled ← ['labeled', 'mailed', 'framed', 'painted']
  decoy: white

### 4.2 (keyPhrase) — B와 다른 필드: blank
지금:
  en: All induction meds are checked and ready.
  ko: 유도 약물은 전부 확인됐고 준비됐어요.
  chunks: All induction meds / are checked / and ready / .
  goal: 1 · tag: 전체 확인 · icon: check
  why: All ...가 주어라 일부가 아니라 전부가 확인됐다는 범위를 밝혀요.
  distractorsKo: ['유도 약물은 일부만 확인됐어요.', '유도 약물은 전부 한 트레이에 놓였어요.']
  blank: induction ← ['suture', 'splint', 'induction', 'drape']
  decoy: and counted
    decoy@0: and counted are checked and ready.
    decoy@1: All induction meds and counted and ready.
    decoy@2: All induction meds are checked and counted.
검토 B가 본 옛 값:
  en: All induction meds are checked and ready.
  ko: 유도 약물은 전부 확인됐고 준비됐어요.
  chunks: All induction meds / are checked / and ready / .
  goal: 1 · tag: 전체 확인 · icon: check
  why: All ...가 주어라 일부가 아니라 전부가 확인됐다는 범위를 밝혀요.
  distractorsKo: ['유도 약물은 일부만 확인됐어요.', '유도 약물은 전부 한 트레이에 놓였어요.']
  blank: induction ← ['travel', 'home', 'induction', 'holiday']
  decoy: and counted

### 4.3 — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: Everything's ready whenever you want to push these.
  ko: 언제 투여하셔도 되게 다 준비됐어요.
  chunks: Everything's ready / whenever / you want / to push these / .
  goal: 1 · tag: 준비 보고 · icon: check
  why: whenever you want로 약을 넣는 시점은 마취과 의사에게 맡기고, 준비가 끝났다는 것만 알려요.
  distractorsKo: ['언제 확인하셔도 되게 다 준비됐어요.', '언제 투여하셔도 되게 거의 준비됐어요.']
  blank: push ← ['inflate', 'splint', 'staple', 'push']
  decoy: to see these
    decoy@0: to see these whenever you want to push these.
    decoy@1: Everything's ready to see these you want to push these.
    decoy@2: Everything's ready whenever to see these to push these.
    decoy@3: Everything's ready whenever you want to see these.
검토 B가 본 옛 값:
  en: Once these go in, he'll be asleep in seconds.
  ko: 이게 들어가면 몇 초 안에 잠드실 거예요.
  chunks: Once these go in, / he'll be / asleep / in seconds / .
  goal: 1 · tag: 진행 예고 · icon: pill
  why: Once these go in으로 약이 들어간 뒤의 일을 먼저 예고해요.
  distractorsKo: ['이게 들어가면 몇 분 안에 잠드실 거예요.', '이게 들어가면 팔이 따뜻할 거예요.']
  blank: asleep ← ['awake', 'cold', 'numb', 'asleep']
  decoy: in the room

### 4.5 — B와 다른 필드: chunks
지금:
  en: I won't say anything about him once he's under.
  ko: 마취가 들어가면 환자분 얘기는 하지 않을게요.
  chunks: I won't say / anything / about him / once he's under / .
  goal: 2 · tag: 환자 존중 · icon: shield
  why: once he's under로 마취가 들어간 뒤라는 시점을 밝히고 환자 얘기를 삼가겠다는 약속이에요.
  distractorsKo: ['마취되면 환자분 눈은 테이프로 덮을게요.', '마취가 들어가면 환자분 이름은 부르지 않을게요.']
  blank: once ← ['before', 'once', 'unless', 'although']
  decoy: in the hallway
    decoy@0: in the hallway anything about him once he's under.
    decoy@1: I won't say in the hallway about him once he's under.
    decoy@2: I won't say anything in the hallway once he's under.
    decoy@3: I won't say anything about him in the hallway.
검토 B가 본 옛 값:
  en: I won't say anything about him once he's under.
  ko: 마취가 들어가면 환자분 얘기는 하지 않을게요.
  chunks: I won't say / anything about him / once he's / under / .
  goal: 2 · tag: 환자 존중 · icon: shield
  why: once he's under로 마취가 들어간 뒤라는 시점을 밝히고 환자 얘기를 삼가겠다는 약속이에요.
  distractorsKo: ['마취되면 환자분 눈은 테이프로 덮을게요.', '마취가 들어가면 환자분 이름은 부르지 않을게요.']
  blank: once ← ['before', 'once', 'unless', 'although']
  decoy: in the hallway

### 뉘앙스 4·1 context — B와 다름
지금:
    kind: context
    words:
    - w-dose
    word: dose
    ko: 용량
    scenes:
    - who: 환자에게 (잠들기 전)
      icon: me
      en: The paralytic dose is calculated from your weight.
      ok: false
      fix: The medicine is measured carefully for you.
    - who: 마취과 의사에게 (복창)
      icon: speech
      en: Let me read back the dose to you.
      ok: true
    - who: 마취 기록
      icon: board
      en: Dose read back and verified before induction.
      ok: true
    why: 뜻은 셋 다 약의 양이에요. 동료와는 용량을 되받아 읽어 확인하지만, 환자에게 체중 기준 계산 같은 말을 하면 불안해져요. 환자에게는 정해진 양을 조심해서 쓴다고 알려요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-dose
    word: dose
    ko: 용량
    scenes:
    - who: 환자에게 (잠들기 전)
      icon: me
      en: The paralytic dose is calculated by your ideal body weight.
      ok: false
      fix: The medicine is measured carefully for you.
    - who: 마취과 의사에게 (복창)
      icon: speech
      en: Let me read back the dose to you.
      ok: true
    - who: 마취 기록
      icon: board
      en: Dose read back and verified before induction.
      ok: true
    why: 뜻은 셋 다 약의 양이에요. 동료와는 용량을 되받아 읽어 확인하지만, 환자에게 체중 기준 계산 같은 말을 하면 불안해져요. 환자에게는 정해진 양을 조심해서 쓴다고 알려요.

### 뉘앙스 4·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-readback
    - w-paralytic
    - w-dose
    who: 순회간호사 → 마취과 의사 · 약 확인
    icon: speech
    before:
    - ''
    - I'm sure the dose is fine, so I'll skip the read-back.
    - ''
    options:
    - I'm sure the dose is fine, so I'll skip the read-back.
    - I'll just trust the label and nod along.
    - Let me read the dose back so we both verify it.
    answer: Let me read the dose back so we both verify it.
    notes:
      I'm sure the dose is fine, so I'll skip the read-back.: 스스로 맞다고 믿고 복창을 건너뛰어 이중 확인이 사라진다.
      I'll just trust the label and nod along.: 라벨만 믿고 고개만 끄덕이면 서로 확인한 기록이 없다.
      Let me read the dose back so we both verify it.: 소리 내어 되받아 읽어 둘 다 같은 용량을 확인한다.
    why: 이중 확인은 둘이 같은 말을 소리 내어 맞춰 보는 일이에요. 맞을 거라는 믿음으로 건너뛰지 않아요.
    ko: 제가 용량을 복창할 테니 같이 확인해요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-readback
    - w-paralytic
    - w-dose
    who: 순회간호사 → 마취과 의사 · 약 확인
    icon: speech
    before:
    - ''
    - I'm sure the dose is fine, so I'll skip the read-back.
    - ''
    options:
    - I'm sure the dose is fine, so I'll skip the read-back.
    - I'll just trust the label and nod along.
    - Let me read the dose back so we both verify it.
    answer: Let me read the dose back so we both verify it.
    notes:
      I'm sure the dose is fine, so I'll skip the read-back.: 스스로 맞다고 믿고 복창을 건너뛰어 이중 확인이 사라진다.
      I'll just trust the label and nod along.: 라벨만 믿고 고개만 끄덕이면 서로 확인한 기록이 없다.
      Let me read the dose back so we both verify it.: 소리 내어 되받아 읽어 둘 다 같은 용량을 확인한다.
    why: 이중 확인은 둘이 같은 말을 소리 내어 맞춰 보는 일이에요. 맞을 거라는 믿음으로 건너뛰지 않아요.
    ko: 용량을 복창해서 같이 확인해요

### order 4 — B와 다름
지금:
  ko 유도 약물 확인 4문장 순서 · why 약이 뽑혀 있다고 알리고, 라벨에서 용량을 복창한 뒤, 전부 확인됐다고 알리고, 약이 들어가는 동안 곁에 있겠다고 해요.
  - Propofol is drawn up and labeled. | 프로포폴은 뽑아 두었고 라벨도 붙어 있어요 | 준비
  - After that one, let me read back the paralytic dose from its label. | 그다음 근이완제 라벨에서 용량을 복창해 드릴게요 | 복창
  - With that confirmed, all induction meds are checked and ready. | 그게 확인됐으니 유도 약물은 전부 확인됐고 준비됐어요 | 확인
  - I'll stay with him while these go in. | 약이 들어가는 동안 곁에 있을게요 | 곁
검토 B가 본 옛 order:
  ko 유도 약물 확인 4문장 순서 · why 약이 뽑혀 있다고 알리고, 라벨에서 용량을 복창한 뒤, 전부 확인됐다고 알리고, 약이 들어가면 곧 잠든다고 예고해요.
  - Propofol is drawn up and labeled. | 프로포폴은 준비됐고 라벨도 붙였어요 | 준비
  - After that one, let me read back the paralytic dose from its label. | 그다음 근이완제 라벨에서 용량을 복창해 드릴게요 | 복창
  - With that confirmed, all induction meds are checked and ready. | 그게 확인됐으니 유도 약물은 전부 확인됐고 준비됐어요 | 확인
  - Once these go in, he'll be asleep in seconds. | 이게 들어가면 몇 초 안에 잠드실 거예요 | 예고

## 5. 삽관 후 위치 확인 — seed 바뀜, 전부 실음
- persona: Emily Sato (마취과 의사) · mood neutral · 꼼꼼하고 확인 지향 · 단계별로 확인한다 · role colleague
- tagline: Tube's in — let's confirm placement with end-tidal CO2 and bilateral breath sounds.
- brief: 삽관 후 ETT 위치를 EtCO2와 호흡음으로 확인해 정확한 삽관을 검증하세요.
- goals: ['ETT 위치를 EtCO2와 호흡음으로 확인한다', '정확한 삽관을 검증하고 고정한다']
- keyPhrases: ['I see a good end-tidal CO2 waveform.', 'Breath sounds are equal on both sides.', 'Do you want the tube secured at this depth?']
- 바뀐 seed 필드: keyPhrases
  - 옛 persona: 마취과 의사 · neutral · 꼼꼼하고 확인 지향 · 단계별로 확인한다
  - 옛 keyPhrases: ['I see a good end-tidal CO2 waveform.', 'Breath sounds are equal on both sides.', "Let's secure the tube at this depth."]

### 5.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I see a good end-tidal CO2 waveform.
  ko: 이산화탄소 파형이 좋게 나오고 있어요.
  chunks: I see / a good / end-tidal CO2 waveform / .
  goal: 1 · tag: 파형 보고 · icon: monitor
  why: I see로 직접 눈으로 확인한 것을 말해 근거 있는 보고임을 알려요.
  distractorsKo: ['이산화탄소 파형이 희미하게 나와요.', '이산화탄소 파형은 모니터 아래쪽에 나와요.']
  blank: see ← ['hear', 'feel', 'see', 'smell']
  decoy: a flat
    decoy@0: a flat a good end-tidal CO2 waveform.
    decoy@1: I see a flat end-tidal CO2 waveform.
    decoy@2: I see a good a flat.

### 5.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Breath sounds are equal on both sides.
  ko: 호흡음이 양쪽 다 동일하게 들려요.
  chunks: Breath sounds / are equal / on both sides / .
  goal: 1 · tag: 호흡음 보고 · icon: stetho
  why: equal on both sides로 양쪽을 비교한 결과임을 분명히 해요.
  distractorsKo: ['호흡음이 왼쪽이 약하게 들려요.', '호흡음이 양쪽 다 약하게 들려요.']
  blank: equal ← ['louder', 'softer', 'muffled', 'equal']
  decoy: at the apex
    decoy@0: at the apex are equal on both sides.
    decoy@1: Breath sounds at the apex on both sides.
    decoy@2: Breath sounds are equal at the apex.

### 5.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Do you want the tube secured at this depth?
  ko: 이 깊이에서 튜브를 고정할까요?
  chunks: Do you want / the tube / secured / at this depth / ?
  goal: 2 · tag: 고정 질문 · icon: lock
  why: Do you want …?로 물어 고정할지와 깊이를 마취과 의사가 정하게 하고, at this depth로 지금 깊이를 가리켜요.
  distractorsKo: ['이 깊이에서 튜브를 표시할까요?', '이 깊이를 기록에 적어 둘까요?']
  blank: depth ← ['depth', 'dose', 'speed', 'volume']
  decoy: the cable
    decoy@0: the cable the tube secured at this depth?
    decoy@1: Do you want the cable secured at this depth?
    decoy@2: Do you want the tube the cable at this depth?
    decoy@3: Do you want the tube secured the cable?
검토 B가 본 옛 값:
  en: Let's secure the tube at this depth.
  ko: 이 깊이에서 튜브를 고정해요.
  chunks: Let's secure / the tube / at this depth / .
  goal: 2 · tag: 고정 제안 · icon: lock
  why: Let's secure로 고정을 함께 하자는 말이고, at this depth는 지금 깊이를 가리켜요. 깊이는 마취과가 정해요.
  distractorsKo: ['이 깊이에서 튜브를 확인해요.', '이 깊이로 튜브 테이프를 잘라요.']
  blank: depth ← ['depth', 'angle', 'speed', 'volume']
  decoy: on the left side

### 5.3 — B와 다른 필드: 없음
지금:
  en: Tube's in — let's keep our voices down now.
  ko: 튜브 들어갔어요 — 이제 목소리를 낮춰요.
  chunks: Tube's in / — let's keep / our voices down / now / .
  goal: 2 · tag: 조용히 하기 · icon: speaker
  why: keep our voices down으로 삽관 직후 목소리를 낮추자고 해요.
  distractorsKo: ['튜브 들어갔어요 — 이제 의자를 낮춰요.', '튜브 들어갔어요 — 이제 침대를 낮춰요.']
  blank: voices ← ['lights', 'voices', 'sleeves', 'heads']
  decoy: Line's in
    decoy@0: Line's in — let's keep our voices down now.
    decoy@1: Tube's in Line's in our voices down now.
    decoy@2: Tube's in — let's keep Line's in now.
    decoy@3: Tube's in — let's keep our voices down Line's in.

### 5.4 — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: I'll listen to both sides to help confirm placement.
  ko: 위치 확인을 도우려고 양쪽을 들어 볼게요.
  chunks: I'll listen / to both sides / to help / confirm placement / .
  goal: 1 · tag: 확인 보조 · icon: stetho
  why: to help confirm으로 위치를 판정하는 사람은 마취과이고 나는 확인을 돕는다는 것을 밝혀요.
  distractorsKo: ['위치 확인을 도우려고 양쪽을 살펴볼게요.', '위치 확인을 도우려고 청진기를 가져올게요.']
  blank: sides ← ['blades', 'cuffs', 'sides', 'lips']
  decoy: to both nurses
    decoy@0: to both nurses to both sides to help confirm placement.
    decoy@1: I'll listen to both nurses to help confirm placement.
    decoy@2: I'll listen to both sides to both nurses confirm placement.
    decoy@3: I'll listen to both sides to help to both nurses.
검토 B가 본 옛 값:
  en: I'm confirming placement before we say anything else.
  ko: 다른 말 하기 전에 위치부터 확인할게요.
  chunks: I'm confirming placement / before we say / anything else / .
  goal: 1 · tag: 확인 우선 · icon: magnify
  why: before we say anything else로 위치 확인이 다른 말보다 먼저임을 밝혀요.
  distractorsKo: ['위치 확인 중에는 다른 말을 줄일게요.', '자세를 바꾸기 전에 위치부터 확인할게요.']
  blank: confirming ← ['pricing', 'repeating', 'confirming', 'copying']
  decoy: after we chat

### 5.5 — B와 다른 필드: 없음
지금:
  en: Chest rise looks good on both sides.
  ko: 가슴이 양쪽 다 잘 오르내려요.
  chunks: Chest rise / looks good / on both sides / .
  goal: 1 · tag: 가슴 보고 · icon: chartup
  why: both sides로 양쪽을 비교한 보고이고 looks good은 눈으로 본 판단이에요.
  distractorsKo: ['가슴이 한쪽만 조금 올라와요.', '가슴이 양쪽 다 조금만 오르내려요.']
  blank: good ← ['uneven', 'weak', 'slow', 'good']
  decoy: in the mirror
    decoy@0: in the mirror looks good on both sides.
    decoy@1: Chest rise in the mirror on both sides.
    decoy@2: Chest rise looks good in the mirror.

### 뉘앙스 5·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-waveform
    - w-confirm
    - w-placement
    cue: 삽관 직후 이산화탄소 파형이 모니터에 뜬다. 마취과 의사에게 무엇을 보고할까?
    scale:
    - Something is showing on the monitor, but I'm not sure.
    - The monitor looks the way it should, as far as I can tell.
    - I see a waveform with each breath, and the chest rises evenly.
    answerAt: 2
    why: 위치 확인은 파형, 가슴 오름, 호흡음을 함께 보는 일이에요. 막연하게 보인다고만 하면 정보가 없고, 호흡마다 파형이 있고 가슴이 고르게 오른다고 구체적으로 말해야 마취과가 판단해요. 위치를 확정하는 건 마취과예요.
    example: I see a waveform with each breath, and the chest rises evenly.
    exKo: 호흡마다 파형이 보이고 가슴이 고르게 올라와요.

### 뉘앙스 5·1 context — B와 같음
지금:
    kind: context
    words:
    - w-breathsound
    word: breath sounds
    ko: 호흡음
    scenes:
    - who: 마취과 의사에게 (보고)
      icon: speech
      en: Breath sounds are equal on both sides.
      ok: true
    - who: 보호자에게 (수술 중 안내)
      icon: me
      en: Bilateral breath sounds were auscultated and are symmetric.
      ok: false
      fix: We listened to his lungs, and the air is going in evenly.
    - who: 마취 기록
      icon: board
      en: Breath sounds equal bilaterally after intubation.
      ok: true
    why: 뜻은 셋 다 양쪽 폐의 숨소리예요. 팀과 기록에는 짧은 임상어가 맞지만, 보호자에게 청진 용어를 쓰면 무슨 말인지 몰라 걱정만 커져요. 보호자에게는 폐 소리를 들어 봤다고 쉽게 말해요.

### 뉘앙스 5·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-chest
    - w-rise
    - w-side
    who: 순회간호사 → 마취과 의사 · 삽관 직후
    icon: speech
    before:
    - ''
    - Looks fine to me, so you can tape it now.
    - ''
    options:
    - I see the waveform and the chest rising evenly on both sides.
    - Looks fine to me, so you can tape it now.
    - Don't worry, it's definitely in the right place.
    answer: I see the waveform and the chest rising evenly on both sides.
    notes:
      I see the waveform and the chest rising evenly on both sides.: 본 것을 그대로 알려서 마취과가 판단하게 한다.
      Looks fine to me, so you can tape it now.: 간호사가 위치를 판단하고 고정을 지시하는 말이라 마취과의 몫을 넘는다.
      Don't worry, it's definitely in the right place.: 확신을 보증하는 말이라 확인 없이 넘어가게 만든다.
    why: 삽관 위치를 판단하고 고정하는 시점을 정하는 것은 마취과 의사의 몫이에요. 간호사는 파형과 가슴 오름처럼 본 것을 알려요.
    ko: 파형이 보이고 가슴이 양쪽 다 고르게 올라와요

### order 5 — B와 다름
지금:
  ko 삽관 후 위치 확인 4문장 순서 · why 위치 확인을 돕겠다고 알리고, 파형과 함께 양쪽 호흡음을 보고한 뒤, 확인이 끝났으니 이 깊이에서 고정할지 물어요.
  - I'll listen to both sides to help confirm placement. | 위치 확인을 도우려고 양쪽을 들어 볼게요 | 예고
  - I see a good end-tidal CO2 waveform. | 이산화탄소 파형이 좋게 나오고 있어요 | 파형
  - Along with it, breath sounds are equal on both sides. | 그것과 함께 호흡음이 양쪽 다 동일해요 | 호흡음
  - With that confirmed, do you want the tube secured at this depth? | 그게 확인됐으니 이 깊이에서 튜브를 고정할까요? | 고정
검토 B가 본 옛 order:
  ko 삽관 후 위치 확인 4문장 순서 · why 다른 말보다 위치 확인을 먼저 알리고, 파형과 함께 양쪽 호흡음을 보고한 뒤, 확인이 끝났으니 깊이를 알려 주면 고정을 돕겠다고 해요.
  - I'm confirming placement before we say anything else. | 다른 말 하기 전에 위치부터 확인할게요 | 예고
  - I see a good end-tidal CO2 waveform. | 이산화탄소 파형이 좋게 나오고 있어요 | 파형
  - Along with it, breath sounds are equal on both sides. | 그것과 함께 호흡음이 양쪽 다 동일해요 | 호흡음
  - With that confirmed, tell me the depth and I'll help secure it. | 그게 확인됐으니 깊이를 알려 주시면 고정을 도울게요 | 고정

## 7. 흡인 위험 환자 유도
- persona: Julia Kwon (마취과 의사) · mood worried · 신속하고 대비적 · 위험을 짚어 지시한다 · role colleague
- tagline: He's a full stomach — let's do a rapid sequence induction and keep suction ready.
- brief: 흡인 위험이 높은 환자의 RSI 유도를 지원하고 흡인 예방을 준비하세요.
- goals: ['흡인 위험 환자의 RSI를 지원한다', '흡인 예방 장비를 준비하고 대기한다']
- keyPhrases: ['Suction is on and right at my hand.', "I'm ready for cricoid pressure on your cue.", 'Tube and backup are prepped for a fast intubation.']

### 7.0 (keyPhrase) — B와 다른 필드: chunks, decoy, blank
지금:
  en: Suction is on and right at my hand.
  ko: 흡인기는 켜져 있고 바로 제 손에 있어요.
  chunks: Suction / is on / and right at my hand / .
  goal: 2 · tag: 장비 보고 · icon: check
  why: on and right at my hand로 켜져 있다는 것과 손에 있다는 것을 함께 알려요.
  distractorsKo: ['흡인기는 켜져 있지만 손에는 없어요.', '흡인기는 켜져 있고 호스가 침대 옆에 있어요.']
  blank: Suction ← ['Incision', 'Anatomy', 'Suction', 'Biopsy']
  decoy: is loud
    decoy@0: is loud is on and right at my hand.
    decoy@1: Suction is loud and right at my hand.
    decoy@2: Suction is on is loud.
검토 B가 본 옛 값:
  en: Suction is on and right at my hand.
  ko: 흡인기는 켜져 있고 바로 제 손에 있어요.
  chunks: Suction is on / and right / at my hand / .
  goal: 2 · tag: 장비 보고 · icon: check
  why: on and right at my hand로 켜져 있다는 것과 손에 있다는 것을 함께 알려요.
  distractorsKo: ['흡인기는 켜져 있지만 손에는 없어요.', '흡인기는 켜져 있고 호스가 침대 옆에 있어요.']
  blank: Suction ← ['Light', 'Music', 'Suction', 'Laundry']
  decoy: and fully charged

### 7.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Tube and backup are prepped for a fast intubation.
  ko: 빠른 삽관을 위해 튜브와 예비품이 준비됐어요.
  chunks: Tube / and backup / are prepped / for a fast intubation / .
  goal: 1 · tag: 기구 보고 · icon: scalpel
  why: prepped for a fast intubation으로 튜브와 예비품이 빠른 삽관에 맞춰 준비됐다는 뜻이에요.
  distractorsKo: ['빠른 삽관을 위해 튜브와 예비품 준비 중이에요.', '빠른 삽관을 위해 튜브와 예비품이 트레이에 놓였어요.']
  blank: intubation ← ['intubation', 'transfer', 'discharge', 'closure']
  decoy: for a fast lunch
    decoy@0: for a fast lunch and backup are prepped for a fast intubation.
    decoy@1: Tube for a fast lunch are prepped for a fast intubation.
    decoy@2: Tube and backup for a fast lunch for a fast intubation.
    decoy@3: Tube and backup are prepped for a fast lunch.
검토 B가 본 옛 값:
  en: Tube and backup are prepped for a fast intubation.
  ko: 빠른 삽관을 위해 튜브와 예비품이 준비됐어요.
  chunks: Tube / and backup / are prepped for / a fast intubation / .
  goal: 1 · tag: 기구 보고 · icon: scalpel
  why: prepped for a fast intubation으로 튜브와 예비품이 빠른 삽관에 맞춰 준비됐다는 뜻이에요.
  distractorsKo: ['빠른 삽관을 위해 튜브와 예비품 준비 중이에요.', '빠른 삽관을 위해 튜브와 예비품이 트레이에 놓였어요.']
  blank: intubation ← ['intubation', 'transfer', 'discharge', 'closure']
  decoy: a fast lunch

### 7.3 — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo, blank
지금:
  en: He's not empty — will you skip the mask and go straight to the tube?
  ko: 위가 비어 있지 않은데, 마스크 없이 바로 튜브로 가실 건가요?
  chunks: He's not empty / — will you skip / the mask / and go straight to the tube / ?
  goal: 1 · tag: 방법 질문 · icon: compass
  why: He's not empty로 위험 요인을 먼저 알리고 will you로 물어, 마스크 환기를 건너뛸지는 마취과가 정하게 해요.
  distractorsKo: ['위가 비어 있지 않은데, 기도기 없이 바로 튜브로 가실 건가요?', '위가 비었는지 모르는데, 마스크 없이 바로 튜브로 가실 건가요?']
  blank: skip ← ['inflate', 'skip', 'staple', 'autoclave']
  decoy: and stay calm
    decoy@0: and stay calm — will you skip the mask and go straight to the tube?
    decoy@1: He's not empty and stay calm the mask and go straight to the tube?
    decoy@2: He's not empty — will you skip and stay calm and go straight to the tube?
    decoy@3: He's not empty — will you skip the mask and stay calm?
검토 B가 본 옛 값:
  en: He's not empty, so we skip the mask and go straight to the tube.
  ko: 위가 비어 있지 않아서 마스크 없이 바로 튜브로 갈 거예요.
  chunks: He's not empty, / so we skip / the mask / and go straight / to the tube / .
  goal: 1 · tag: 방법 설명 · icon: compass
  why: so로 위가 비어 있지 않다는 사실이 방법 선택의 이유임을 보여 줘요. 마스크 환기를 건너뛸지는 마취과가 정해요.
  distractorsKo: ['위가 비어 있지 않아서 머리 쪽을 조금 올릴 거예요.', '위가 비어 있지 않아서 금식 시간을 다시 확인해요.']
  blank: empty ← ['ready', 'empty', 'alone', 'awake']
  decoy: and stay calm

### 7.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: I'll press cricoid the second you call for it.
  ko: 말씀하시는 순간 바로 윤상연골을 누를게요.
  chunks: I'll press cricoid / the second / you call / for it / .
  goal: 1 · tag: 압박 시점 · icon: play
  why: the second you call for it으로 누르는 때를 내가 정하지 않고 마취과 의사의 말에 맞춰요.
  distractorsKo: ['손짓하시는 순간 바로 윤상연골을 누를게요.', '말씀하시기 전에 윤상연골 자리를 확인해 둘게요.']
  blank: cricoid ← ['record', 'shoulder', 'cricoid', 'thigh']
  decoy: the family
    decoy@0: the family the second you call for it.
    decoy@1: I'll press cricoid the family you call for it.
    decoy@2: I'll press cricoid the second the family for it.
    decoy@3: I'll press cricoid the second you call the family.
검토 B가 본 옛 값:
  en: I'll press cricoid the second the drugs go in.
  ko: 약물이 들어가는 순간 바로 윤상연골을 누를게요.
  chunks: I'll press cricoid / the second / the drugs / go in / .
  goal: 1 · tag: 압박 시점 · icon: play
  why: the second the drugs go in으로 약물이 들어가는 즉시라는 시점을 밝혀요.
  distractorsKo: ['약물이 들어가기 전에 윤상연골 자리를 확인해 둘게요.', '윤상연골은 갑상연골 아래에서 만져져요.']
  blank: cricoid ← ['record', 'shoulder', 'cricoid', 'thigh']
  decoy: the family

### order 7 — B와 다름
지금:
  ko 흡인 위험 환자 유도 4문장 순서 · why 흡인기가 켜져 손에 있다고 알리고, 튜브와 예비품 준비를 알린 뒤, 신호에 따른 윤상연골 압박을 준비하고 말씀하시는 순간 누른다고 해요.
  - Suction is on and right at my hand. | 흡인기는 켜져 있고 바로 제 손에 있어요 | 흡인
  - With that in place, tube and backup are prepped for a fast intubation. | 그렇게 해 뒀으니 빠른 삽관을 위해 튜브와 예비품이 준비됐어요 | 기구
  - With those ready, I'm set for cricoid pressure on your cue. | 그것들이 준비됐으니 신호 주시면 윤상연골 압박할 준비 됐어요 | 준비
  - That means I'll press cricoid the second you call for it. | 그러니 말씀하시는 순간 바로 윤상연골을 누를게요 | 압박
검토 B가 본 옛 order:
  ko 흡인 위험 환자 유도 4문장 순서 · why 위가 비어 있지 않아 켜진 흡인기를 손에 두고, 튜브와 예비품 준비를 알린 뒤, 신호에 따른 윤상연골 압박을 준비하고 약물이 들어갈 때 누른다고 해요.
  - He's not empty, so suction is on and right at my hand. | 위가 비어 있지 않아서 흡인기는 켜져 있고 바로 제 손에 있어요 | 흡인
  - With that in place, tube and backup are prepped for a fast intubation. | 그렇게 해 뒀으니 빠른 삽관을 위해 튜브와 예비품이 준비됐어요 | 기구
  - With those ready, I'm set for cricoid pressure on your cue. | 그것들이 준비됐으니 신호 주시면 윤상연골 압박할 준비 됐어요 | 준비
  - That means I'll press cricoid the second the drugs go in. | 그러니 약물이 들어가는 순간 바로 윤상연골을 누를게요 | 압박

## 8. 마스크 환기 보조 — seed 바뀜, 전부 실음
- persona: Andrew Platt (마취과 의사) · mood worried · 협업적이고 침착함 · 도움을 구체적으로 요청한다 · role colleague
- tagline: I'm having trouble ventilating — give me a two-handed mask seal while I bag him.
- brief: 마스크 환기가 어려운 상황에서 two-hand seal과 기도 개방을 보조하세요.
- goals: ['마스크 밀착과 기도 개방을 보조한다', '효과적인 환기를 확보하도록 지원한다']
- keyPhrases: ["I've got a two-handed seal on the mask.", "I'll do a jaw thrust to open his airway.", "Do you want an oral airway if it's still tight?"]
- 바뀐 seed 필드: keyPhrases
  - 옛 persona: 마취과 의사 · worried · 협업적이고 침착함 · 도움을 구체적으로 요청한다
  - 옛 keyPhrases: ["I've got a two-handed seal on the mask.", "I'll do a jaw thrust to open his airway.", "Let's add an oral airway if it's still tight."]

### 8.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I've got a two-handed seal on the mask.
  ko: 양손으로 마스크를 밀착시켰어요.
  chunks: I've got / a two-handed seal / on the mask / .
  goal: 1 · tag: 밀착 보고 · icon: check
  why: two-handed seal로 양손 밀착이라는 방법을 밝혀 마스크 환기가 확보됐음을 알려요.
  distractorsKo: ['한 손으로 마스크를 밀착시켰어요.', '양손으로 마스크를 느슨하게 얹었어요.']
  blank: mask ← ['mask', 'bag', 'cuff', 'strap']
  decoy: a spare mask
    decoy@0: a spare mask a two-handed seal on the mask.
    decoy@1: I've got a spare mask on the mask.
    decoy@2: I've got a two-handed seal a spare mask.

### 8.1 (keyPhrase) — B와 다른 필드: ko, why, distractorsKo
지금:
  en: I'll do a jaw thrust to open his airway.
  ko: 턱을 앞으로 밀어 올려 기도를 열게요.
  chunks: I'll do / a jaw thrust / to open / his airway / .
  goal: 1 · tag: 턱 들기 · icon: run
  why: jaw thrust는 아래턱을 앞으로 밀어 올리는 기도 확보 방법이라 I'll do로 직접 한다고 말해요.
  distractorsKo: ['턱을 앞으로 밀어 올려 입을 열게요.', '턱을 앞으로 밀어 올려 마스크를 맞출게요.']
  blank: airway ← ['chest', 'airway', 'eyes', 'lips']
  decoy: to check
    decoy@0: to check a jaw thrust to open his airway.
    decoy@1: I'll do to check to open his airway.
    decoy@2: I'll do a jaw thrust to check his airway.
    decoy@3: I'll do a jaw thrust to open to check.
검토 B가 본 옛 값:
  en: I'll do a jaw thrust to open his airway.
  ko: 턱을 들어 기도를 열어 볼게요.
  chunks: I'll do / a jaw thrust / to open / his airway / .
  goal: 1 · tag: 턱 들기 · icon: run
  why: jaw thrust는 턱을 앞으로 들어 올리는 기도 확보 방법이라 I'll do로 직접 한다고 말해요.
  distractorsKo: ['턱을 들어 입을 열어 볼게요.', '턱 들기는 아래턱을 앞으로 밀어요.']
  blank: airway ← ['chest', 'airway', 'eyes', 'lips']
  decoy: to check

### 8.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo, blank
지금:
  en: Do you want an oral airway if it's still tight?
  ko: 여전히 빡빡하면 구강 기도기를 넣을까요?
  chunks: Do you want / an oral airway / if it's / still tight / ?
  goal: 1 · tag: 기도기 질문 · icon: speech
  why: Do you want …?로 물어 기구를 쓸지는 마취과 의사가 고르게 하고, if it's still tight로 어떤 때를 말하는지 밝혀요.
  distractorsKo: ['여전히 빡빡하면 구강 기도기를 몇 호로 할까요?', '마스크가 새면 구강 기도기를 넣을까요?']
  blank: tight ← ['folded', 'wet', 'tight', 'cold']
  decoy: an extra pillow
    decoy@0: an extra pillow an oral airway if it's still tight?
    decoy@1: Do you want an extra pillow if it's still tight?
    decoy@2: Do you want an oral airway an extra pillow still tight?
    decoy@3: Do you want an oral airway if it's an extra pillow?
검토 B가 본 옛 값:
  en: Let's add an oral airway if it's still tight.
  ko: 여전히 빡빡하면 구강 기도기를 추가해요.
  chunks: Let's add / an oral airway / if it's / still tight / .
  goal: 1 · tag: 보조 제안 · icon: scalpel
  why: if it's still tight로 조건을 달아 구강 기도기를 추가하는 때를 정해요. 기구 선택은 마취과 판단이에요.
  distractorsKo: ['구강 기도기는 혀가 기도를 막지 않게 해요.', '여전히 빡빡하면 구강 기도기 크기를 재요.']
  blank: tight ← ['loose', 'wet', 'tight', 'cold']
  decoy: an extra pillow

### 8.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Let me help with the seal — tell me if you still have trouble ventilating.
  ko: 밀착을 도와드릴게요 — 그래도 환기가 잘 안 되면 말씀해 주세요.
  chunks: Let me help / with the seal / — tell me / if you still have / trouble ventilating / .
  goal: 2 · tag: 도움 제안 · icon: handshake2
  why: let me help로 먼저 돕겠다고 한 뒤 if you still have로 밀착 뒤에도 안 되는지 알려 달라고 해, 환기 판단을 마취과에 남겨요.
  distractorsKo: ['자세를 도와드릴게요 — 그래도 환기가 잘 안 되면 말씀해 주세요.', '밀착을 도와드릴게요 — 그래도 삽관이 잘 안 되면 말씀해 주세요.']
  blank: seal ← ['strap', 'tape', 'pad', 'seal']
  decoy: with the strap
    decoy@0: with the strap with the seal — tell me if you still have trouble ventilating.
    decoy@1: Let me help with the strap — tell me if you still have trouble ventilating.
    decoy@2: Let me help with the seal with the strap if you still have trouble ventilating.
    decoy@3: Let me help with the seal — tell me with the strap trouble ventilating.
    decoy@4: Let me help with the seal — tell me if you still have with the strap.
검토 B가 본 옛 값:
  en: You're having trouble ventilating — let me help with the seal.
  ko: 환기가 잘 안 되시네요 — 밀착을 도와드릴게요.
  chunks: You're having / trouble ventilating / — let me help / with the seal / .
  goal: 2 · tag: 도움 제안 · icon: handshake2
  why: let me help로 직접 돕겠다고 말해 환기가 안 되는 상황에서 곁에서 지원해요.
  distractorsKo: ['환기가 잘 안 되시네요 — 자세를 도와드릴게요.', '환기가 잘 안 되시네요 — 틈이 있으면 공기가 새요.']
  blank: seal ← ['strap', 'tape', 'pad', 'seal']
  decoy: with the strap

### 8.4 — B와 다른 필드: 없음
지금:
  en: Two hands on the mask should get a better seal.
  ko: 양손으로 마스크를 잡으면 밀착이 더 좋아질 거예요.
  chunks: Two hands / on the mask / should get / a better seal / .
  goal: 2 · tag: 방법 제안 · icon: handshake2
  why: Two hands ... should get a better seal로 양손이 밀착을 개선하는 이유를 밝혀요.
  distractorsKo: ['양손으로 마스크를 잡으면 백은 다른 사람이 짜야 해요.', '마스크는 코에서 턱까지 덮어서 써야 해요.']
  blank: seal ← ['seal', 'view', 'sound', 'rhythm']
  decoy: a lighter bag
    decoy@0: a lighter bag on the mask should get a better seal.
    decoy@1: Two hands a lighter bag should get a better seal.
    decoy@2: Two hands on the mask a lighter bag a better seal.
    decoy@3: Two hands on the mask should get a lighter bag.

### 8.5 — B와 다른 필드: 없음
지금:
  en: I'll keep his chin lifted so the airway stays open.
  ko: 기도가 열려 있도록 턱을 계속 들어 올릴게요.
  chunks: I'll keep / his chin lifted / so the airway / stays open / .
  goal: 1 · tag: 턱 유지 · icon: lock
  why: so the airway stays open으로 턱을 드는 이유가 기도 개방 유지임을 밝혀요.
  distractorsKo: ['턱을 들어 올리면 혀가 앞으로 나와요.', '밀착이 유지되도록 턱을 계속 들어 올릴게요.']
  blank: lifted ← ['dry', 'lifted', 'turned', 'warm']
  decoy: so the mask
    decoy@0: so the mask his chin lifted so the airway stays open.
    decoy@1: I'll keep so the mask so the airway stays open.
    decoy@2: I'll keep his chin lifted so the mask stays open.
    decoy@3: I'll keep his chin lifted so the airway so the mask.

### 뉘앙스 8·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-seal
    - w-mask
    - w-help
    cue: 마취과 의사가 마스크 환기가 잘 안 된다고 말한다. 간호사가 도울 방법을 어떻게 말할까?
    scale:
    - Let me know if you ever want a hand.
    - I'll hold both hands on the mask while you bag.
    - Step aside and I'll bag him for you myself.
    answerAt: 1
    why: 마스크 밀착을 양손으로 돕는 건 간호사가 할 수 있는 일이에요. 막연히 도울 수 있다고만 하면 지금 필요한 도움이 안 되고, 환기를 대신 맡겠다고 하면 마취과의 일을 가로채요.
    example: I'll hold both hands on the mask while you bag.
    exKo: 백으로 환기하시는 동안 제가 양손으로 마스크를 잡을게요.

### 뉘앙스 8·1 context — B와 다름
지금:
    kind: context
    words:
    - w-mask
    word: mask
    ko: 마스크
    scenes:
    - who: 마취과 의사에게 (환기가 어려운 순간)
      icon: speech
      en: I was thinking maybe, if it's okay with you, I could try holding the mask with both hands for a bit?
      ok: false
      fix: Both hands on the mask — sealing now.
    - who: 마취과 의사에게 (보고)
      icon: speech
      en: I've got a two-handed seal on the mask.
      ok: true
    - who: 마취 기록
      icon: board
      en: Difficult mask ventilation; two-person technique used.
      ok: true
    why: 뜻은 셋 다 마스크예요. 환기가 어려운 순간에는 마취과 의사에게 짧고 분명한 말이 필요해요. 돌려 묻고 말을 늘이면 그 시간이 아까워요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-mask
    word: mask
    ko: 마스크
    scenes:
    - who: 마취과 의사에게 (환기가 어려운 순간)
      icon: speech
      en: A mask is a device placed over the nose and mouth, and a seal keeps the gas from leaking.
      ok: false
      fix: Both hands on the mask — sealing now.
    - who: 마취과 의사에게 (보고)
      icon: speech
      en: I've got a two-handed seal on the mask.
      ok: true
    - who: 마취 기록
      icon: board
      en: Difficult mask ventilation; two-person technique used.
      ok: true
    why: 뜻은 셋 다 마스크예요. 환기가 어려운 순간에는 마취과 의사에게 짧고 분명한 말이 필요해요. 마스크가 무엇인지 풀어 설명하면 그 시간이 아까워요.

### 뉘앙스 8·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-jawthrust
    - w-airway
    - w-open
    who: 순회간호사 → 마취과 의사 · 환기가 어려울 때
    icon: speech
    before:
    - ''
    - Maybe it's just the mask. Not my area, though.
    - ''
    options:
    - Maybe it's just the mask. Not my area, though.
    - I'll swap the mask for another one on my own.
    - Do you want me to hold a jaw thrust while you bag?
    answer: Do you want me to hold a jaw thrust while you bag?
    notes:
      Maybe it's just the mask. Not my area, though.: 내 일이 아니라고 선을 긋고 돕지 않는다.
      I'll swap the mask for another one on my own.: 마취과의 판단 없이 장비를 마음대로 바꿔 환기를 끊을 수 있다.
      Do you want me to hold a jaw thrust while you bag?: 할 수 있는 도움을 구체적으로 묻고 마취과의 지시를 기다린다.
    why: 양손으로 마스크를 잡고 턱을 앞으로 밀어 주는 일은 간호사가 도울 수 있어요. 무엇을 도울지 구체적으로 말하면 지금 필요한 도움이 바로 이어져요. 내 일이 아니라고 물러서거나 마스크를 마음대로 바꾸면 환기가 늦어져요.
    ko: 백으로 환기하시는 동안 제가 턱을 앞으로 밀어 올릴까요?
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-jawthrust
    - w-airway
    - w-open
    who: 순회간호사 → 마취과 의사 · 환기가 어려울 때
    icon: speech
    before:
    - ''
    - Maybe it's just the mask. Not my area, though.
    - ''
    options:
    - Maybe it's just the mask. Not my area, though.
    - I'll swap the mask for another one on my own.
    - Do you want me to hold a jaw thrust while you bag?
    answer: Do you want me to hold a jaw thrust while you bag?
    notes:
      Maybe it's just the mask. Not my area, though.: 내 일이 아니라고 선을 긋고 돕지 않는다.
      I'll swap the mask for another one on my own.: 마취과의 판단 없이 장비를 마음대로 바꿔 환기를 끊을 수 있다.
      Do you want me to hold a jaw thrust while you bag?: 할 수 있는 도움을 구체적으로 묻고 마취과의 지시를 기다린다.
    why: 턱을 들어 기도를 여는 일은 간호사가 도울 수 있지만, 할지 말지는 마취과가 정해요. 해도 되는지 구체적으로 물으면 지금 필요한 도움이 바로 이어져요.
    ko: 백으로 환기하시는 동안 제가 턱을 들어 드릴까요?

### order 8 — B와 다름
지금:
  ko 마스크 환기 보조 4문장 순서 · why 밀착을 돕겠다며 그래도 안 되면 말해 달라고 하고, 양손 밀착을 알린 뒤, 그 양손으로 턱을 앞으로 밀어 올려 기도를 열고, 그래도 빡빡하면 구강 기도기를 넣을지 물어요.
  - Let me help with the seal — tell me if you still have trouble ventilating. | 밀착을 도와드릴게요 — 그래도 환기가 잘 안 되면 말씀해 주세요 | 도움
  - I've got a two-handed seal on the mask now. | 지금 양손으로 마스크를 밀착시켰어요 | 밀착
  - With both hands set, I'll do a jaw thrust to open his airway. | 양손을 댄 채 턱을 앞으로 밀어 올려 기도를 열게요 | 턱 밀어 올리기
  - If it's still tight with the jaw thrust, do you want an oral airway? | 턱을 밀어 올려도 여전히 빡빡하면 구강 기도기를 넣을까요? | 질문
검토 B가 본 옛 order:
  ko 마스크 환기 보조 4문장 순서 · why 환기가 어려워 밀착을 돕겠다고 하고, 양손 밀착을 알린 뒤, 그 양손으로 턱을 들어 기도를 열고, 그래도 빡빡하면 구강 기도기를 추가해요.
  - You're having trouble ventilating — let me help with the seal. | 환기가 잘 안 되시네요 — 밀착을 도와드릴게요 | 도움
  - I've got a two-handed seal on the mask now. | 지금 양손으로 마스크를 밀착시켰어요 | 밀착
  - With both hands set, I'll do a jaw thrust to open his airway. | 양손을 댄 채 턱을 들어 기도를 열어 볼게요 | 턱 들기
  - Let's add an oral airway if it's still tight. | 여전히 빡빡하면 구강 기도기를 추가해요 | 추가

## 9. 삽관 재시도 준비 — seed 바뀜, 전부 실음
- persona: Lisa Grant (마취과 의사) · mood worried · 침착하고 유연함 · 다음 단계를 지시한다 · role colleague
- tagline: First attempt failed — let's reposition, switch blades, and I'll try again on the next pass.
- brief: 삽관 실패 후 자세 재조정과 대체 장비를 준비해 재시도를 지원하세요.
- goals: ['재시도를 위해 자세와 장비를 재조정한다', '재시도 사이 환기로 산소화를 유지한다']
- keyPhrases: ["I'll reposition his head into a better sniffing position.", "Here's the video laryngoscope for the next attempt.", 'Can we bag him back up before you try again?']
- 바뀐 seed 필드: keyPhrases
  - 옛 persona: 마취과 의사 · worried · 침착하고 유연함 · 다음 단계를 지시한다
  - 옛 keyPhrases: ["I'll reposition his head into a better sniffing position.", "Here's the video laryngoscope for the next attempt.", "Let's bag him back up before you try again."]

### 9.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll reposition his head into a better sniffing position.
  ko: 머리를 더 나은 스니핑 자세로 다시 잡아 볼게요.
  chunks: I'll reposition / his head / into a better / sniffing position / .
  goal: 1 · tag: 자세 조정 · icon: run
  why: reposition ... into a better sniffing position으로 다시 잡는 방향이 더 나은 자세임을 말해요.
  distractorsKo: ['머리를 다시 잡기 전에 베개를 하나 가져올게요.', '스니핑 자세는 귀와 흉골절흔을 맞추는 자세예요.']
  blank: sniffing ← ['prone', 'lateral', 'sniffing', 'seated']
  decoy: the lights
    decoy@0: the lights his head into a better sniffing position.
    decoy@1: I'll reposition the lights into a better sniffing position.
    decoy@2: I'll reposition his head the lights sniffing position.
    decoy@3: I'll reposition his head into a better the lights.

### 9.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Here's the video laryngoscope for the next attempt.
  ko: 다음 시도를 위한 비디오 후두경이에요.
  chunks: Here's / the video laryngoscope / for the next attempt / .
  goal: 1 · tag: 기구 전달 · icon: scalpel
  why: Here's로 장비를 건네며 for the next attempt로 용도를 알려요.
  distractorsKo: ['비디오 후두경 날엔 카메라가 달렸어요.', '다음 시도를 위한 비디오 후두경을 켜 둘게요.']
  blank: attempt ← ['break', 'scan', 'shift', 'attempt']
  decoy: for the last attempt
    decoy@0: for the last attempt the video laryngoscope for the next attempt.
    decoy@1: Here's for the last attempt for the next attempt.
    decoy@2: Here's the video laryngoscope for the last attempt.
검토 B가 본 옛 값:
  en: Here's the video laryngoscope for the next attempt.
  ko: 다음 시도를 위한 비디오 후두경이에요.
  chunks: Here's the video laryngoscope / for the next / attempt / .
  goal: 1 · tag: 기구 전달 · icon: scalpel
  why: Here's로 장비를 건네며 for the next attempt로 용도를 알려요.
  distractorsKo: ['비디오 후두경 날엔 카메라가 달렸어요.', '다음 시도를 위한 비디오 후두경을 켜 둘게요.']
  blank: attempt ← ['break', 'scan', 'shift', 'attempt']
  decoy: for the last

### 9.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Can we bag him back up before you try again?
  ko: 다시 시도하기 전에 백으로 산소부터 채울까요?
  chunks: Can we / bag him / back up / before you try again / ?
  goal: 2 · tag: 환기 질문 · icon: mic
  why: Can we …?로 제안하듯 물어 환기할 때를 마취과 의사가 정하게 하고, before you try again으로 산소화가 재시도보다 앞선다는 순서를 밝혀요.
  distractorsKo: ['머리 자세를 잡으면서 백으로 산소를 채울까요?', '다시 시도하기 전에 백으로 산소를 얼마나 채울까요?']
  blank: bag ← ['bag', 'label', 'chart', 'scan']
  decoy: before you chart again
    decoy@0: before you chart again bag him back up before you try again?
    decoy@1: Can we before you chart again back up before you try again?
    decoy@2: Can we bag him before you chart again before you try again?
    decoy@3: Can we bag him back up before you chart again?
검토 B가 본 옛 값:
  en: Let's bag him back up before you try again.
  ko: 다시 시도하기 전에 백으로 환기부터 해요.
  chunks: Let's bag him / back up / before you / try again / .
  goal: 2 · tag: 환기 제안 · icon: mic
  why: before you try again으로 재시도에 앞서 환기가 먼저임을 순서로 밝혀요.
  distractorsKo: ['백으로 환기하면 산소포화도가 올라가요.', '다시 시도하기 전에 백을 마스크에 연결해요.']
  blank: bag ← ['bag', 'lift', 'wrap', 'strap']
  decoy: before you call

### 9.3 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Got it — I'll change the setup so the next attempt works better.
  ko: 알겠습니다 — 다음 시도가 더 잘되게 준비를 바꿀게요.
  chunks: Got it / — I'll change the setup / so the next attempt / works better / .
  goal: 1 · tag: 지시 수용 · icon: compass
  why: Got it으로 지시를 받았다고 먼저 알리고, so ... works better로 바꾸는 목적을 말해요.
  distractorsKo: ['알겠습니다 — 다음 시도가 더 잘되게 조명을 바꿀게요.', '알겠습니다 — 다음 시도가 더 잘되게 장갑을 바꿀게요.']
  blank: change ← ['autoclave', 'change', 'sign', 'weigh']
  decoy: sounds better
    decoy@0: sounds better — I'll change the setup so the next attempt works better.
    decoy@1: Got it sounds better so the next attempt works better.
    decoy@2: Got it — I'll change the setup sounds better works better.
    decoy@3: Got it — I'll change the setup so the next attempt sounds better.
검토 B가 본 옛 값:
  en: First attempt didn't work, so let's change something.
  ko: 첫 시도가 안 됐으니 뭔가 바꿔 봐요.
  chunks: First attempt / didn't work, / so let's change something / .
  goal: 1 · tag: 방법 제안 · icon: compass
  why: so let's change something으로 같은 방법을 되풀이하지 않고 바꾸자는 제안이에요.
  distractorsKo: ['두 번째 시도 안 됐으니 뭔가 바꿔요.', '첫 시도가 안 됐으니 뭔가 적어 둬요.']
  blank: change ← ['repeat', 'change', 'finish', 'order']
  decoy: was close,

### 9.4 — B와 다른 필드: 없음
지금:
  en: I've got a new blade ready this time.
  ko: 이번엔 새 블레이드를 준비해 뒀어요.
  chunks: I've got / a new blade ready / this time / .
  goal: 1 · tag: 준비 보고 · icon: check
  why: this time으로 이전과 다르다는 점을 밝히고 new blade가 바뀐 부분이에요.
  distractorsKo: ['이번엔 새 블레이드는 서랍에 넣어 놨어요.', '이번엔 새 블레이드를 카트에 놨어요.']
  blank: new ← ['used', 'dirty', 'new', 'broken']
  decoy: in the drawer
    decoy@0: in the drawer a new blade ready this time.
    decoy@1: I've got in the drawer this time.
    decoy@2: I've got a new blade ready in the drawer.

### 9.5 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Let's take a breath — I'll reset everything for the next try.
  ko: 숨 한 번 돌려요 — 다음 시도를 위해 제가 다 다시 준비할게요.
  chunks: Let's take a breath / — I'll reset / everything / for the next try / .
  goal: 2 · tag: 마음 가다듬기 · icon: me
  why: Let's take a breath로 함께 숨을 고르고 I'll reset으로 내 몫을 맡아, 시간이 얼마나 있는지는 단정하지 않아요.
  distractorsKo: ['숨 한 번 돌려요 — 다음 시도를 위해 제가 다 다시 닦을게요.', '숨 한 번 돌려요 — 다음 시도를 위해 제가 다 다시 확인할게요.']
  blank: reset ← ['bandage', 'inflate', 'drain', 'reset']
  decoy: — I'll label
    decoy@0: — I'll label — I'll reset everything for the next try.
    decoy@1: Let's take a breath — I'll label everything for the next try.
    decoy@2: Let's take a breath — I'll reset — I'll label for the next try.
    decoy@3: Let's take a breath — I'll reset everything — I'll label.
검토 B가 본 옛 값:
  en: Take a breath — we've got time to reset.
  ko: 숨 한 번 쉬세요 — 다시 준비할 시간은 있어요.
  chunks: Take a breath / — we've / got time / to reset / .
  goal: 2 · tag: 마음 가다듬기 · icon: me
  why: Take a breath로 먼저 숨을 고르게 하고 time to reset으로 다시 준비할 여유를 알려요.
  distractorsKo: ['숨 한 번 쉬세요 — 다시 준비할 사람은 있어요.', '숨 한 번 쉬세요 — 다시 확인할 시간은 있어요.']
  blank: breath ← ['look', 'step', 'seat', 'breath']
  decoy: got help

### 뉘앙스 9·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-attempt
    - w-video
    - w-laryngoscope
    cue: 첫 삽관 시도가 실패했다. 다음 장비를 어떻게 건넬까?
    scale:
    - Here's the video laryngoscope for your next attempt.
    - You should use the video laryngoscope this time.
    - I'm putting the video laryngoscope in your hand — use it.
    answerAt: 0
    why: 재시도에 쓸 장비는 마취과가 고르니 간호사는 건네면서 준비됐다고 알려요. 이번엔 이걸 쓰라고 권하거나 손에 쥐여 주며 재촉하면 판단을 대신하는 거예요.
    example: Here's the video laryngoscope for your next attempt.
    exKo: 다음 시도에 쓰실 비디오 후두경이에요.

### 뉘앙스 9·1 context — B와 같음
지금:
    kind: context
    words:
    - w-attempt
    word: attempt
    ko: 시도
    scenes:
    - who: 마취과 의사에게 (준비 보고)
      icon: speech
      en: I've got a new blade ready for the next attempt.
      ok: true
    - who: 마취 기록
      icon: board
      en: First intubation attempt unsuccessful; second attempt with video laryngoscope.
      ok: true
    - who: 보호자에게 (설명)
      icon: me
      en: The first intubation attempt was unsuccessful due to an anterior larynx.
      ok: false
      fix: The breathing tube didn't go in on the first try, so we changed our approach.
    why: 뜻은 셋 다 한 번의 삽관 시도예요. 동료와 기록에는 정확히 적지만, 보호자에게 전방 후두 같은 말을 쓰면 알아듣지 못하고 불안해해요. 보호자에게는 첫 번에 안 들어가서 방법을 바꿨다고 쉽게 알려요.

### 뉘앙스 9·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-blade
    - w-ready
    - w-video
    who: 순회간호사 → 마취과 의사 · 재시도 전
    icon: speech
    before:
    - ''
    - Just try again right away — you can do it.
    - ''
    options:
    - Just try again right away — you can do it.
    - The next blade and the video scope are ready when you are.
    - I've decided we should skip the video scope this time.
    answer: The next blade and the video scope are ready when you are.
    notes:
      Just try again right away — you can do it.: 준비도 안 된 채 서두르라고 재촉하는 말이라 도움이 안 된다.
      The next blade and the video scope are ready when you are.: 다음에 쓸 장비가 준비됐다고 알리고 시작은 마취과에 맡긴다.
      I've decided we should skip the video scope this time.: 간호사가 장비 선택을 정해 버려 마취과의 판단을 가로챈다.
    why: 재시도는 마취과 의사가 정해요. 간호사는 다음에 쓸 장비를 준비하고 준비됐다고 알려요. 서두르라고 재촉하거나 장비를 임의로 빼면 판단을 가로채는 거예요.
    ko: 다음 블레이드와 비디오 후두경이 준비됐어요, 준비되시면 말씀하세요

### order 9 — B와 다름
지금:
  ko 삽관 재시도 준비 4문장 순서 · why 지시를 받아 준비를 바꾸겠다고 하고, 재시도 전에 백으로 산소를 채울지 물은 뒤, 그동안 머리 자세를 다시 잡고, 새 블레이드를 끼운 비디오 후두경을 건네요.
  - Got it — I'll change the setup so the next attempt works better. | 알겠습니다 — 다음 시도가 더 잘되게 준비를 바꿀게요 | 수용
  - Before that attempt, can we bag him back up? | 그 시도 전에 백으로 산소부터 채울까요? | 환기
  - While you bag him, I'll get his head into a better sniffing position. | 백 환기하시는 동안 머리를 더 나은 스니핑 자세로 잡을게요 | 자세
  - With his head set, here's the video laryngoscope with a new blade. | 머리가 잡혔으니 새 블레이드를 끼운 비디오 후두경이에요 | 기구
검토 B가 본 옛 order:
  ko 삽관 재시도 준비 4문장 순서 · why 첫 시도가 안 돼 바꾸자고 하고, 재시도 전에 환기하고, 그동안 머리 자세를 다시 잡은 뒤, 새 블레이드를 끼운 비디오 후두경을 건네요.
  - First attempt didn't work, so let's change something. | 첫 시도가 안 됐으니 뭔가 바꿔 봐요 | 제안
  - Let's bag him back up before you try again. | 다시 시도하기 전에 백으로 환기부터 해요 | 환기
  - While you bag him, I'll get his head into a better sniffing position. | 백 환기하시는 동안 머리를 더 나은 스니핑 자세로 잡을게요 | 자세
  - With his head set, here's the video laryngoscope with a new blade. | 머리가 잡혔으니 새 블레이드를 끼운 비디오 후두경이에요 | 기구

## 10. 유도 중 저혈압 대응 — seed 바뀜, 전부 실음
- persona: Peter Osei (마취과 의사) · mood worried · 신속하고 침착함 · 대응을 지시한다 · role colleague
- tagline: Watch his pressure after induction — if it drops, open the fluids and have phenylephrine ready.
- brief: 유도 중 발생한 저혈압에 수액과 승압제를 준비해 신속히 대응하세요.
- goals: ['유도 중 저혈압을 인지하고 대응한다', '수액과 승압제를 신속히 준비한다']
- keyPhrases: ['Fluids are running wide open now.', 'Phenylephrine is drawn up and ready.', "I'm cycling the blood pressure every minute."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 마취과 의사 · worried · 신속하고 침착함 · 대응을 지시한다
  - 옛 tagline: His pressure dropped after induction — let's give fluids and I may need a vasopressor.

### 10.0 (keyPhrase) — B와 다른 필드: ko
지금:
  en: Fluids are running wide open now.
  ko: 수액이 지금 최대 속도로 들어가고 있어요.
  chunks: Fluids are running / wide open / now / .
  goal: 2 · tag: 수액 보고 · icon: bell
  why: wide open은 조절기를 최대로 열었다는 뜻이고 now로 지금 진행 중임을 알려요.
  distractorsKo: ['수액이 지금 천천히 들어가고 있어요.', '수액이 지금 반쯤 열려 들어가고 있어요.']
  blank: now ← ['now', 'soon', 'again', 'today']
  decoy: The door is
    decoy@0: The door is wide open now.
    decoy@1: Fluids are running The door is now.
    decoy@2: Fluids are running wide open The door is.
검토 B가 본 옛 값:
  en: Fluids are running wide open now.
  ko: 수액이 지금 전속력으로 들어가고 있어요.
  chunks: Fluids are running / wide open / now / .
  goal: 2 · tag: 수액 보고 · icon: bell
  why: wide open은 조절기를 최대로 열었다는 뜻이고 now로 지금 진행 중임을 알려요.
  distractorsKo: ['수액이 지금 천천히 들어가고 있어요.', '수액이 지금 반쯤 열려 들어가고 있어요.']
  blank: now ← ['now', 'soon', 'again', 'today']
  decoy: The door is

### 10.1 (keyPhrase) — B와 다른 필드: ko, chunks, why, distractorsKo, blank
지금:
  en: Phenylephrine is drawn up and ready.
  ko: 페닐레프린은 뽑아 두었고 바로 쓸 수 있어요.
  chunks: Phenylephrine / is drawn up / and ready / .
  goal: 2 · tag: 약 준비 보고 · icon: pill
  why: drawn up and ready로 뽑아 두었다는 것과 쓸 수 있다는 것을 함께 알려요.
  distractorsKo: ['페닐레프린은 아직 바이알에 그대로 있어요.', '페닐레프린은 승압제로 쓰는 약이에요.']
  blank: ready ← ['splinted', 'ready', 'inflated', 'draped']
  decoy: in the fridge
    decoy@0: in the fridge is drawn up and ready.
    decoy@1: Phenylephrine in the fridge and ready.
    decoy@2: Phenylephrine is drawn up in the fridge.
검토 B가 본 옛 값:
  en: Phenylephrine is drawn up and ready.
  ko: 페닐레프린은 준비됐고 뽑아 뒀어요.
  chunks: Phenylephrine is / drawn up / and ready / .
  goal: 2 · tag: 약 준비 보고 · icon: pill
  why: drawn up and ready로 뽑아 두었다는 것과 쓸 수 있다는 것을 함께 알려요. 쓸지와 언제 쓸지는 마취과가 정해요.
  distractorsKo: ['페닐레프린은 준비됐지만 아직 바이알이에요.', '페닐레프린은 혈압 올리는 약이에요.']
  blank: ready ← ['folded', 'ready', 'boxed', 'warmed']
  decoy: in the fridge

### 10.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm cycling the blood pressure every minute.
  ko: 혈압을 매분 주기적으로 재고 있어요.
  chunks: I'm cycling / the blood pressure / every minute / .
  goal: 1 · tag: 감시 보고 · icon: monitor
  why: cycling은 자동 혈압계가 주기적으로 재도록 돌린다는 말이고 every minute은 그 간격이에요.
  distractorsKo: ['혈압 커프는 매분 위팔을 조여요.', '혈압을 매분 재게 기계 설정을 바꿔요.']
  blank: pressure ← ['sugar', 'count', 'pressure', 'flow']
  decoy: on his arm
    decoy@0: on his arm the blood pressure every minute.
    decoy@1: I'm cycling on his arm every minute.
    decoy@2: I'm cycling the blood pressure on his arm.

### 10.3 — B와 다른 필드: blank
지금:
  en: His pressure dropped right after induction.
  ko: 유도 직후 혈압이 떨어졌어요.
  chunks: His pressure dropped / right after / induction / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: right after induction으로 혈압이 떨어진 시점이 유도 직후임을 알려 원인 단서를 줘요.
  distractorsKo: ['유도 직후 혈압이 많이 떨어졌어요.', '유도 직후 맥박도 떨어졌어요.']
  blank: induction ← ['rehab', 'discharge', 'extubation', 'induction']
  decoy: The room went quiet
    decoy@0: The room went quiet right after induction.
    decoy@1: His pressure dropped The room went quiet induction.
    decoy@2: His pressure dropped right after The room went quiet.
검토 B가 본 옛 값:
  en: His pressure dropped right after induction.
  ko: 유도 직후 혈압이 떨어졌어요.
  chunks: His pressure dropped / right after / induction / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: right after induction으로 혈압이 떨어진 시점이 유도 직후임을 알려 원인 단서를 줘요.
  distractorsKo: ['유도 직후 혈압이 많이 떨어졌어요.', '유도 직후 맥박도 떨어졌어요.']
  blank: induction ← ['billing', 'discharge', 'extubation', 'induction']
  decoy: The room went quiet

### 10.4 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Do you want the vasopressor if his pressure doesn't come up?
  ko: 혈압이 안 오르면 승압제를 쓰시겠어요?
  chunks: Do you want / the vasopressor / if his pressure / doesn't come up / ?
  goal: 2 · tag: 대비 질문 · icon: bell
  why: Do you want로 물어 승압제를 쓸지는 마취과가 정하게 하고, if his pressure doesn't come up으로 조건을 밝혀요.
  distractorsKo: ['혈압이 또 내리면 승압제를 쓰시겠어요?', '혈압이 안 오르면 승압제를 언제 쓰시겠어요?']
  blank: vasopressor ← ['vasopressor', 'stylet', 'specimen', 'scalpel']
  decoy: the blade
    decoy@0: the blade the vasopressor if his pressure doesn't come up?
    decoy@1: Do you want the blade if his pressure doesn't come up?
    decoy@2: Do you want the vasopressor the blade doesn't come up?
    decoy@3: Do you want the vasopressor if his pressure the blade?
검토 B가 본 옛 값:
  en: I may need a vasopressor if this doesn't come up.
  ko: 이게 회복되지 않으면 승압제가 필요할 수도 있어요.
  chunks: I may need / a vasopressor / if this doesn't / come up / .
  goal: 2 · tag: 대비 보고 · icon: bell
  why: may need와 if this doesn't come up으로 필요할 가능성만 말해 단정하지 않아요. 승압제를 쓸지는 마취과가 정해요.
  distractorsKo: ['승압제는 혈압을 높이는 데 쓰는 약이에요.', '이게 회복되지 않으면 승압제를 준비할 수도 있어요.']
  blank: vasopressor ← ['vasopressor', 'wheelchair', 'newspaper', 'screwdriver']
  decoy: if he wakes

### 10.5 — B와 다른 필드: blank
지금:
  en: Let's give a fluid bolus and recheck the pressure.
  ko: 수액을 급속 주입하고 혈압을 재확인해요.
  chunks: Let's give / a fluid bolus / and recheck / the pressure / .
  goal: 2 · tag: 처치 제안 · icon: chartup
  why: Let's로 함께 하자는 제안이고 recheck으로 처치 뒤 다시 확인함을 알려요.
  distractorsKo: ['수액을 급속 주입할 라인을 재확인해요.', '급속 주입 수액은 큰 정맥로로 들어가요.']
  blank: recheck ← ['bandage', 'recheck', 'splint', 'swab']
  decoy: an extra line
    decoy@0: an extra line a fluid bolus and recheck the pressure.
    decoy@1: Let's give an extra line and recheck the pressure.
    decoy@2: Let's give a fluid bolus an extra line the pressure.
    decoy@3: Let's give a fluid bolus and recheck an extra line.
검토 B가 본 옛 값:
  en: Let's give a fluid bolus and recheck the pressure.
  ko: 수액을 급속 주입하고 혈압을 재확인해요.
  chunks: Let's give / a fluid bolus / and recheck / the pressure / .
  goal: 2 · tag: 처치 제안 · icon: chartup
  why: Let's로 함께 하자는 제안이고 recheck으로 처치 뒤 다시 확인함을 알려요.
  distractorsKo: ['수액을 급속 주입할 라인을 재확인해요.', '급속 주입 수액은 큰 정맥로로 들어가요.']
  blank: recheck ← ['borrow', 'recheck', 'print', 'relax']
  decoy: an extra line

### 뉘앙스 10·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-cycle
    - w-bloodpressure
    - w-recheck
    cue: 유도 직후 혈압이 떨어졌다. 간호사가 측정값을 어떻게 알릴까?
    scale:
    - I'll keep an eye on the pressure myself.
    - I'll tell you if the pressure changes much.
    - I'll call out every reading as the cuff cycles.
    answerAt: 2
    why: 혈압이 떨어질 때 대응은 마취과가 정해요. 간호사는 측정값이 나올 때마다 소리 내어 알려야 팀이 같은 숫자를 보고 판단해요. 혼자 지켜보거나 많이 변할 때만 말하면 중요한 변화가 늦게 전해져요.
    example: I'll call out every reading as the cuff cycles.
    exKo: 커프가 돌 때마다 측정값을 불러 드릴게요.

### 뉘앙스 10·1 context — B와 같음
지금:
    kind: context
    words:
    - w-bloodpressure
    word: blood pressure
    ko: 혈압
    scenes:
    - who: 마취과 의사에게 (보고)
      icon: speech
      en: His blood pressure dropped right after induction.
      ok: true
    - who: 보호자에게 (설명)
      icon: me
      en: His blood pressure nadired post-induction and required vasopressor support.
      ok: false
      fix: His blood pressure dipped after the anesthesia medicine, and the team treated it right away.
    - who: 마취 기록
      icon: board
      en: Blood pressure dropped after induction; fluids given.
      ok: true
    why: 뜻은 셋 다 혈압이에요. 동료와 기록에는 정확한 임상어가 맞지만, 보호자에게 승압제 같은 말을 쓰면 겁만 줘요. 보호자에게는 혈압이 잠깐 떨어졌고 바로 처치했다고 쉽게 알려요.

### 뉘앙스 10·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-drop
    - w-pressure
    - w-recheck
    who: 순회간호사 → 마취과 의사 · 저혈압 보고
    icon: speech
    before:
    - ''
    - His pressure is a bit low, I guess, maybe.
    - ''
    options:
    - His pressure is dropping — I'll recheck and call out each reading.
    - His pressure is a bit low, I guess, maybe.
    - His pressure is low, so I'm starting the vasopressor.
    answer: His pressure is dropping — I'll recheck and call out each reading.
    notes:
      His pressure is dropping — I'll recheck and call out each reading.: 떨어지고 있다는 사실과 할 확인을 분명히 말한다.
      His pressure is a bit low, I guess, maybe.: 얼버무리는 말이라 얼마나 급한지 전해지지 않는다.
      His pressure is low, so I'm starting the vasopressor.: 승압제를 스스로 시작한다는 말이라 마취과의 결정을 앞지른다.
    why: 저혈압을 알릴 때는 떨어지고 있다는 사실과 하려는 확인을 분명히 말해요. 얼버무리면 심각도가 안 전해지고, 승압제를 직접 시작한다고 하면 마취과의 결정을 앞질러요.
    ko: 혈압이 떨어지고 있어요 — 다시 재서 수치를 불러 드릴게요

### order 10 — B와 다름
지금:
  ko 유도 중 저혈압 대응 4문장 순서 · why 혈압이 떨어진 것을 알리고, 그때부터 매분 재면서, 지시대로 수액이 들어가고 있다고 하고, 수액으로 오르지 않을 때를 대비해 페닐레프린을 준비했다고 알려요.
  - His pressure dropped right after induction. | 유도 직후 혈압이 떨어졌어요 | 보고
  - Since then, I'm cycling the blood pressure every minute. | 그때부터 혈압을 매분 주기적으로 재고 있어요 | 감시
  - Between readings, fluids are running wide open as you ordered. | 측정 사이사이 지시하신 대로 수액이 최대 속도로 들어가고 있어요 | 처치
  - If those don't bring it up, phenylephrine is drawn up and ready. | 수액으로 안 오르면 페닐레프린은 뽑아 두었고 바로 쓸 수 있어요 | 대비
검토 B가 본 옛 order:
  ko 유도 중 저혈압 대응 4문장 순서 · why 혈압이 떨어진 것을 알리고, 그때부터 매분 재면서, 지시대로 수액이 들어가고 있다고 하고, 수액으로 오르지 않을 때를 대비해 페닐레프린을 준비했다고 알려요.
  - His pressure dropped right after induction. | 유도 직후 혈압이 떨어졌어요 | 보고
  - Since then, I'm cycling the blood pressure every minute. | 그때부터 혈압을 매분 주기적으로 재고 있어요 | 감시
  - Between readings, fluids are running wide open as you ordered. | 측정 사이사이 지시하신 대로 수액이 전속력으로 들어가고 있어요 | 처치
  - If those don't bring it up, phenylephrine is drawn up and ready. | 수액으로 안 오르면 쓰시도록 페닐레프린은 준비됐고 뽑아 뒀어요 | 대비

