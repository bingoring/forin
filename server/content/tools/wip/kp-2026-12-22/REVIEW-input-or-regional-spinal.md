# or-regional-spinal — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 99개, 뉘앙스 60문항, order 18장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 9, 11, 12, 14, 15, 16, 17, 18, 19, 20].


## 0. 척추마취 체위 보조 — seed 바뀜, 전부 실음
- persona: Katherine Ellis (43y / Female) · mood anxious · 겁이 많고 긴장함 · 떨리는 목소리로 묻는다 · role patient
- tagline: Can you help me curl forward? I'm scared I'll move at the wrong time.
- brief: 척추마취를 위해 좌위·측와위 체위를 취하도록 환자를 보조하세요.
- goals: ['환자가 바른 척추마취 자세를 취하도록 돕는다', '움직이지 않도록 안심시키고 지지한다']
- keyPhrases: ['Curl forward and round your back out, like a shrimp.', 'Rest your arms on the pillow and stay still.', "I'll hold your shoulders so you feel steady."]
- 바뀐 seed 필드: keyPhrases
  - 옛 persona: 43y / Female · anxious · 겁이 많고 긴장함 · 떨리는 목소리로 묻는다
  - 옛 keyPhrases: ['Round your back out toward me, like a shrimp.', 'Rest your arms on the pillow and stay still.', "I'll hold your shoulders so you feel steady."]

### 0.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Curl forward and round your back out, like a shrimp.
  ko: 앞으로 숙여 새우처럼 등을 둥글게 말아 보세요.
  chunks: Curl forward / and round / your back out / , like a shrimp / .
  goal: 1 · tag: 체위 안내 · icon: board
  why: Curl forward와 round your back out을 and로 이어 몸을 어떻게 움직일지 차례로 말해요. like a shrimp는 눈에 그려지는 비유라 긴장한 환자도 따라 하기 쉬워요.
  distractorsKo: ['앞으로 숙여 공처럼 등을 둥글게 말아 보세요.', '침대 끝에 앉아 발을 받침대에 올려 보세요.']
  blank: shrimp ← ['shrimp', 'table', 'stretcher', 'statue']
  decoy: , like a snail
    decoy@0: , like a snail and round your back out, like a shrimp.
    decoy@1: Curl forward, like a snail your back out, like a shrimp.
    decoy@2: Curl forward and round, like a snail, like a shrimp.
    decoy@3: Curl forward and round your back out, like a snail.
검토 B가 본 옛 값:
  en: Round your back out toward me, like a shrimp.
  ko: 새우처럼 등을 저를 향해 둥글게 말아 보세요.
  chunks: Round your back out / toward me / , like / a shrimp / .
  goal: 1 · tag: 체위 안내 · icon: board
  why: like a shrimp처럼 눈에 그려지는 비유는 긴 설명 없이도 동작을 한 번에 전해 줘요. 긴장한 환자에게 쓰기 좋은 방식이에요.
  distractorsKo: ['공처럼 등을 저를 향해 둥글게 말아 보세요.', '침대 끝에 앉아 발을 받침대에 올려 보세요.']
  blank: shrimp ← ['shrimp', 'ladder', 'bridge', 'statue']
  decoy: a snail

### 0.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Rest your arms on the pillow and stay still.
  ko: 베개에 팔을 얹고 가만히 계세요.
  chunks: Rest your arms / on the pillow / and / stay still / .
  goal: 1 · tag: 자세 유지 · icon: board
  why: Rest와 stay still을 and로 이어 두 동작을 한 호흡에 말해요. 팔 놓을 자리가 정해지면 몸이 덜 흔들려서 움직임 요청이 자연스러워요.
  distractorsKo: ['무릎에 팔을 얹고 가만히 계세요.', '베개에 머리를 얹고 가만히 계세요.']
  blank: still ← ['awake', 'quiet', 'brave', 'still']
  decoy: over your head
    decoy@0: over your head on the pillow and stay still.
    decoy@1: Rest your arms over your head and stay still.
    decoy@2: Rest your arms on the pillow over your head stay still.
    decoy@3: Rest your arms on the pillow and over your head.

### 0.2 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: I'll hold your shoulders so you feel steady.
  ko: 흔들리지 않게 어깨를 잡아 드릴게요.
  chunks: I'll hold your shoulders / so you feel / steady / .
  goal: 2 · tag: 지지 안내 · icon: handshake2
  why: I'll hold 뒤에 so you feel을 붙여 손길의 이유를 바로 말해요. 하는 동작과 기대하는 느낌을 함께 알리는 안심 문장이에요.
  distractorsKo: ['흔들리지 않게 팔을 잡아 드릴게요.', '어깨를 잡을 테니 천천히 숨 쉬세요.']
  blank: steady ← ['dizzy', 'drowsy', 'steady', 'numb']
  decoy: so you can see
    decoy@0: so you can see so you feel steady.
    decoy@1: I'll hold your shoulders so you can see steady.
    decoy@2: I'll hold your shoulders so you feel so you can see.
검토 B가 본 옛 값:
  en: I'll hold your shoulders so you feel steady.
  ko: 어깨를 잡아 드릴 테니 안정감을 느끼실 거예요.
  chunks: I'll hold your shoulders / so you feel / steady / .
  goal: 2 · tag: 지지 안내 · icon: handshake2
  why: I'll hold 뒤에 so you feel을 붙여 손길의 이유를 바로 말해요. 하는 동작과 기대하는 느낌을 함께 알리는 안심 문장이에요.
  distractorsKo: ['팔을 잡아 드릴 테니 안정감을 느끼실 거예요.', '어깨를 잡아 드릴 테니 숨을 천천히 쉬어 보세요.']
  blank: steady ← ['dizzy', 'drowsy', 'steady', 'numb']
  decoy: so you can see

### 0.3 — B와 다른 필드: chunks
지금:
  en: Curl your back like a cat would.
  ko: 고양이처럼 등을 둥글게 말아 보세요.
  chunks: Curl / your back / like a cat would / .
  goal: 1 · tag: 자세 안내 · icon: board
  why: 비유를 다른 동물로 바꿔 말해도 같은 동작을 가리켜요. like a cat would의 would는 고양이가 하는 모습을 떠올리게 하는 말투예요.
  distractorsKo: ['강아지처럼 등을 둥글게 말아 보세요.', '고양이처럼 어깨를 둥글게 말아 보세요.']
  blank: back ← ['neck', 'back', 'knees', 'shoulders']
  decoy: like a bear
    decoy@0: like a bear your back like a cat would.
    decoy@1: Curl like a bear like a cat would.
    decoy@2: Curl your back like a bear.
검토 B가 본 옛 값:
  en: Curl your back like a cat would.
  ko: 고양이처럼 등을 둥글게 말아 보세요.
  chunks: Curl your back / like a cat / would / .
  goal: 1 · tag: 자세 안내 · icon: board
  why: 비유를 다른 동물로 바꿔 말해도 같은 동작을 가리켜요. like a cat would의 would는 고양이가 하는 모습을 떠올리게 하는 말투예요.
  distractorsKo: ['강아지처럼 등을 둥글게 말아 보세요.', '고양이처럼 어깨를 둥글게 말아 보세요.']
  blank: back ← ['neck', 'back', 'knees', 'shoulders']
  decoy: like a bear

### 0.4 — B와 다른 필드: chunks
지금:
  en: Try not to move, but tell me if you need to.
  ko: 움직이지 않으려 해 보시고, 그래야 하면 말씀해 주세요.
  chunks: Try not to move / , but / tell me / if you need to / .
  goal: 2 · tag: 움직임 안내 · icon: speech
  why: Try not to move는 부드럽게 요청하고, but tell me로 말할 길을 열어 줘요. 환자가 억지로 참지 않고 필요를 알릴 수 있게 해요.
  distractorsKo: ['기침하지 않으려 해 보시고, 그래야 하면 말씀해 주세요.', '움직이지 않으려 해 보시고, 그래야 하면 눈짓으로 알려 주세요.']
  blank: move ← ['speak', 'move', 'laugh', 'sleep']
  decoy: if you sneeze
    decoy@0: if you sneeze, but tell me if you need to.
    decoy@1: Try not to move if you sneeze tell me if you need to.
    decoy@2: Try not to move, but if you sneeze if you need to.
    decoy@3: Try not to move, but tell me if you sneeze.
검토 B가 본 옛 값:
  en: Try not to move, but tell me if you need to.
  ko: 움직이지 않으려 해 보시고, 그래야 하면 말씀해 주세요.
  chunks: Try not to move / , but tell me / if you need / to / .
  goal: 2 · tag: 움직임 안내 · icon: speech
  why: Try not to move는 부드럽게 요청하고, but tell me로 말할 길을 열어 줘요. 환자가 억지로 참지 않고 필요를 알릴 수 있게 해요.
  distractorsKo: ['기침하지 않으려 해 보시고, 그래야 하면 말씀해 주세요.', '움직이지 않으려 해 보시고, 그래야 하면 눈짓으로 알려 주세요.']
  blank: move ← ['speak', 'move', 'laugh', 'sleep']
  decoy: if you sneeze

### 0.5 — B와 다른 필드: chunks, decoy
지금:
  en: I've got you — lean into my arms.
  ko: 제가 잡고 있어요 — 제 팔에 기대세요.
  chunks: I've got you / — lean / into my arms / .
  goal: 2 · tag: 지지 안내 · icon: handshake2
  why: I've got you는 내가 받치고 있다는 짧은 확인이에요. 뒤의 명령형 lean into가 몸을 맡겨도 된다는 허락으로 들려요.
  distractorsKo: ['제가 잡고 있어요 — 제 팔을 잡으세요.', '제가 잡고 있어요 — 제 어깨에 기대세요.']
  blank: lean ← ['lean', 'step', 'turn', 'back']
  decoy: into the bed
    decoy@0: into the bed — lean into my arms.
    decoy@1: I've got you into the bed into my arms.
    decoy@2: I've got you — lean into the bed.
검토 B가 본 옛 값:
  en: I've got you — lean into my arms.
  ko: 제가 잡고 있어요 — 제 팔에 기대세요.
  chunks: I've got you / — lean into / my arms / .
  goal: 2 · tag: 지지 안내 · icon: handshake2
  why: I've got you는 내가 받치고 있다는 짧은 확인이에요. 뒤의 명령형 lean into가 몸을 맡겨도 된다는 허락으로 들려요.
  distractorsKo: ['제가 잡고 있어요 — 제 팔을 잡으세요.', '제가 잡고 있어요 — 제 어깨에 기대세요.']
  blank: lean ← ['lean', 'step', 'turn', 'back']
  decoy: the bed

### 뉘앙스 0·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-hold
    - w-lean
    - w-still
    cue: 'Patient: "I''m scared I''ll move at the wrong time." She is curled forward on the bed.'
    scale:
    - I'll hold your shoulders, so you can lean on me.
    - Just breathe, and try to relax your shoulders.
    - Stay still, and don't say a word.
    answerAt: 0
    why: 겁먹은 환자에게는 가만히 있으라는 명령보다 몸을 지지해 주는 말이 도움이 돼요. 체위를 잡고 지지하는 건 간호사의 일이에요. 몸을 움직여도 되는 시점과 시술 순서는 시술하는 마취과 의사가 알려요.
    example: I've got you — lean into my arms.
    exKo: 제가 잡고 있어요 — 제 팔에 기대세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-hold
    - w-lean
    - w-still
    cue: 'Patient: "I''m scared I''ll move at the wrong time." She is curled forward on the bed.'
    scale:
    - Stay still, and don't say a word.
    - Just breathe, and try to relax your shoulders.
    - I'll hold your shoulders, so you can lean on me.
    answerAt: 2
    why: 겁먹은 환자에게는 가만히 있으라는 명령보다 몸을 지지해 주는 말이 도움이 돼요. 체위를 잡고 지지하는 건 간호사의 일이에요. 몸을 움직여도 되는 시점과 시술 순서는 시술하는 마취과 의사가 알려요.
    example: I've got you — lean into my arms.
    exKo: 제가 잡고 있어요 — 제 팔에 기대세요.

### 뉘앙스 0·1 context — B와 다름
지금:
    kind: context
    words:
    - w-steady
    word: steady
    ko: 안정된
    scenes:
    - who: 환자에게
      icon: me
      en: Maintain steady lumbar flexion and minimize truncal movement.
      ok: false
      fix: Stay curled just like that — I've got you steady.
    - who: 환자에게
      icon: me
      en: Lean on me — I'll hold you steady.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She's sitting steady and well supported, with her back curled.
      ok: true
    why: 뜻은 셋 다 '자세가 흔들리지 않는다'예요. 마취과 의사에게는 상태를 짧게 보고해도 되지만, 겁먹은 환자에게 '요추 굴곡 유지, 체간 움직임 최소화'처럼 전문어로 말하면 못 알아들어 더 긴장해요. 쉬운 말로 지지하고 있다고 알려요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-steady
    word: steady
    ko: 안정된
    scenes:
    - who: 환자에게
      icon: me
      en: Lean on me — I'll hold you steady.
      ok: true
    - who: 같은 환자에게 (전문어)
      icon: me
      en: Maintain steady lumbar flexion and minimize truncal movement.
      ok: false
      fix: Stay curled just like that — I've got you steady.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She's sitting steady and well supported, with her back curled.
      ok: true
    why: 뜻은 셋 다 '자세가 흔들리지 않는다'예요. 마취과 의사에게는 상태를 짧게 보고해도 되지만, 겁먹은 환자에게 '요추 굴곡 유지, 체간 움직임 최소화'처럼 전문어로 말하면 못 알아들어 더 긴장해요. 쉬운 말로 지지하고 있다고 알려요.

### 뉘앙스 0·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-lean
    - w-arm
    - w-hold
    who: 간호사 → 환자 · 체위를 잡을 때
    icon: me
    before:
    - ''
    - Don't move! You must not move now!
    - ''
    options:
    - You'll be fine, it's an easy position.
    - Don't move! You must not move now!
    - I've got you — lean into my arms.
    answer: I've got you — lean into my arms.
    notes:
      I've got you — lean into my arms.: 몸을 받쳐 주고 있다고 알려 환자가 기대어 안정되게 한다. 간호사가 체위에서 하는 지지다.
      Don't move! You must not move now!: 명령을 되풀이하면 겁먹은 환자가 더 굳는다. 어떻게 지지하는지는 말해 주지 않는다.
      You'll be fine, it's an easy position.: 결과 장담뿐이라 무엇을 해야 하는지, 누가 받쳐 주는지 알려 주지 않는다.
    why: 체위를 잡을 때는 환자가 몸을 맡길 수 있게 지지하고 있다고 말해 줘요.
    ko: 제가 잡고 있어요, 제 팔에 기대세요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-lean
    - w-arm
    - w-hold
    who: 간호사 → 환자 · 체위를 잡을 때
    icon: me
    before:
    - ''
    - Don't move! You must not move now!
    - ''
    options:
    - I've got you — lean into my arms.
    - Don't move! You must not move now!
    - You'll be fine, it's an easy position.
    answer: I've got you — lean into my arms.
    notes:
      I've got you — lean into my arms.: 몸을 받쳐 주고 있다고 알려 환자가 기대어 안정되게 한다. 간호사가 체위에서 하는 지지다.
      Don't move! You must not move now!: 명령을 되풀이하면 겁먹은 환자가 더 굳는다. 어떻게 지지하는지는 말해 주지 않는다.
      You'll be fine, it's an easy position.: 결과 장담뿐이라 무엇을 해야 하는지, 누가 받쳐 주는지 알려 주지 않는다.
    why: 체위를 잡을 때는 환자가 몸을 맡길 수 있게 지지하고 있다고 말해 줘요.
    ko: 제가 잡고 있어요, 제 팔에 기대세요

### order 0 — B와 다름
지금:
  ko 척추마취 체위 보조 4문장 순서 · why 손길보다 먼저 무엇을 할지 알리고, 등을 말게 한 뒤, 팔 둘 자리를 안내하고, 그 자세를 유지하는 방법을 알려 주는 순서예요.
  - I'm going to help you into position for the spinal. | 척추마취 자세를 잡도록 도와드릴게요 | 알림
  - First, curl forward and round your back out, like a shrimp. | 먼저 앞으로 숙여 새우처럼 등을 둥글게 말아 보세요 | 자세
  - Good — now rest your arms on the pillow. | 좋아요 — 이제 베개에 팔을 얹으세요 | 팔 위치
  - Stay like that, and tell me if you need to move. | 그 상태로 계시고, 움직여야 하면 말씀해 주세요 | 유지
검토 B가 본 옛 order:
  ko 척추마취 체위 보조 4문장 순서 · why 손길보다 먼저 무엇을 할지 알리고, 등을 말게 한 뒤, 팔 둘 자리를 안내하고, 그 자세를 유지하는 방법을 알려 주는 순서예요.
  - I'm going to help you into position for the spinal. | 척추마취 자세를 잡도록 도와드릴게요 | 알림
  - First, round your back out toward me, like a shrimp. | 먼저 새우처럼 등을 저를 향해 둥글게 말아 보세요 | 자세
  - Good — now rest your arms on the pillow. | 좋아요 — 이제 베개에 팔을 얹으세요 | 팔 위치
  - Stay like that, and tell me if you need to move. | 그 상태로 계시고, 움직여야 하면 말씀해 주세요 | 유지

## 1. 무균 준비 보조 — seed 바뀜, 전부 실음
- persona: Roy Sanders (54y / Male) · mood anxious · 예민하고 궁금해함 · 감각을 즉시 묻는다 · role patient
- tagline: That feels cold on my back — what are you putting on me?
- brief: 무균 준비 동안 환자에게 절차를 설명하고 안심시키세요.
- goals: ['무균 준비 절차를 환자에게 설명한다', '감각을 미리 안내해 불안을 줄인다']
- keyPhrases: ["That's a cold antiseptic to clean your back.", "You'll feel cold and some pressure, but no cutting.", 'Try to stay still while we prep the area.']
- 바뀐 seed 필드: brief, keyPhrases
  - 옛 persona: 54y / Male · anxious · 예민하고 궁금해함 · 감각을 즉시 묻는다
  - 옛 brief: 무균 준비를 진행하며 환자에게 절차를 설명하고 안심시키세요.
  - 옛 keyPhrases: ["I'm cleaning your back with a cold antiseptic.", "You'll feel cold and some pressure, but no cutting.", 'Try to stay still while I prep the area.']

### 1.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: That's a cold antiseptic to clean your back.
  ko: 등을 닦는 차가운 소독제예요.
  chunks: That's / a cold antiseptic / to clean your back / .
  goal: 1 · tag: 절차 설명 · icon: shield
  why: 무엇을 바르느냐는 질문에 That's a cold antiseptic으로 정체를 먼저 답해요. to clean your back이 왜 바르는지 목적을 붙여 줘요.
  distractorsKo: ['팔을 닦는 차가운 소독제예요.', '등에 덮는 파란 수술포예요.']
  blank: antiseptic ← ['blanket', 'pillow', 'monitor', 'antiseptic']
  decoy: a gauze pad
    decoy@0: a gauze pad a cold antiseptic to clean your back.
    decoy@1: That's a gauze pad to clean your back.
    decoy@2: That's a cold antiseptic a gauze pad.
검토 B가 본 옛 값:
  en: I'm cleaning your back with a cold antiseptic.
  ko: 차가운 소독제로 등을 닦고 있어요.
  chunks: I'm cleaning / your back / with a cold antiseptic / .
  goal: 1 · tag: 절차 설명 · icon: shield
  why: 지금 하는 일을 진행형 I'm cleaning으로 말해 주면 차가운 느낌이 오기 전에 이유를 알 수 있어요. with a cold antiseptic이 곧 올 감각까지 미리 알려 줘요.
  distractorsKo: ['차가운 소독제로 팔을 닦고 있어요.', '따뜻한 소독제로 등을 닦고 있어요.']
  blank: antiseptic ← ['lotion', 'ointment', 'gel', 'antiseptic']
  decoy: with a dry gauze

### 1.1 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: You'll feel cold and some pressure, but no cutting.
  ko: 차갑고 약간 눌리는 느낌이 들 텐데, 칼로 자르는 건 없어요.
  chunks: You'll feel / cold / and some pressure / , but no cutting / .
  goal: 2 · tag: 감각 안내 · icon: faceWorried
  why: 느낌을 먼저 나열하고 but no cutting으로 아닌 것을 분명히 짚어요. 환자가 가장 걱정하는 감각을 이름 붙여 불안을 줄이는 구조예요.
  distractorsKo: ['축축하고 약간 눌리는 느낌이 들 텐데, 칼로 자르는 건 없어요.', '차갑고 약간 따끔한 느낌이 들 텐데, 칼로 자르는 건 없어요.']
  blank: pressure ← ['warmth', 'tapping', 'pressure', 'buzzing']
  decoy: and some tapping
    decoy@0: and some tapping cold and some pressure, but no cutting.
    decoy@1: You'll feel and some tapping and some pressure, but no cutting.
    decoy@2: You'll feel cold and some tapping, but no cutting.
    decoy@3: You'll feel cold and some pressure and some tapping.
검토 B가 본 옛 값:
  en: You'll feel cold and some pressure, but no cutting.
  ko: 차갑고 약간 눌리는 느낌이 들 텐데, 절개는 아니에요.
  chunks: You'll feel / cold / and some pressure / , but no cutting / .
  goal: 2 · tag: 감각 안내 · icon: faceWorried
  why: 느낌을 먼저 나열하고 but no cutting으로 아닌 것을 분명히 짚어요. 환자가 가장 걱정하는 감각을 이름 붙여 불안을 줄이는 구조예요.
  distractorsKo: ['축축하고 약간 눌리는 느낌이 들 텐데, 절개는 아니에요.', '차갑고 약간 따끔한 느낌이 들 텐데, 절개는 아니에요.']
  blank: pressure ← ['warmth', 'tapping', 'pressure', 'buzzing']
  decoy: and some tapping

### 1.2 (keyPhrase) — B와 다른 필드: en, chunks, why
지금:
  en: Try to stay still while we prep the area.
  ko: 부위를 준비하는 동안 가만히 계셔 보세요.
  chunks: Try / to stay still / while we prep / the area / .
  goal: 1 · tag: 자세 유지 · icon: shield
  why: Try to stay still은 명령이 아니라 부탁처럼 들려서 환자가 덜 긴장해요. while we prep the area가 가만히 있어야 하는 때를 알려 주고, we는 팀이 함께 준비한다는 뜻이에요.
  distractorsKo: ['부위를 살피는 동안 가만히 계셔 보세요.', '부위를 준비하는 동안 소독제가 차갑게 닿아요.']
  blank: area ← ['room', 'tray', 'area', 'chart']
  decoy: the tray
    decoy@0: the tray to stay still while we prep the area.
    decoy@1: Try the tray while we prep the area.
    decoy@2: Try to stay still the tray the area.
    decoy@3: Try to stay still while we prep the tray.
검토 B가 본 옛 값:
  en: Try to stay still while I prep the area.
  ko: 부위를 준비하는 동안 가만히 계셔 보세요.
  chunks: Try to stay still / while I / prep / the area / .
  goal: 1 · tag: 자세 유지 · icon: shield
  why: Try to stay still은 명령이 아니라 부탁처럼 들려서 환자가 덜 긴장해요. while I prep the area가 가만히 있어야 하는 이유와 때를 함께 알려 줘요.
  distractorsKo: ['부위를 살피는 동안 가만히 계셔 보세요.', '부위를 준비하는 동안 소독제가 차갑게 닿아요.']
  blank: area ← ['room', 'tray', 'area', 'chart']
  decoy: the tray

### 1.3 — B와 다른 필드: 없음
지금:
  en: This antiseptic will feel cold on your skin.
  ko: 이 소독제는 피부에 차갑게 느껴질 거예요.
  chunks: This antiseptic / will feel cold / on your skin / .
  goal: 2 · tag: 감각 안내 · icon: faceWorried
  why: will feel을 쓰면 곧 올 감각을 미리 알리는 말이 돼요. cold on your skin처럼 닿는 자리까지 말해 주면 놀라지 않아요.
  distractorsKo: ['이 소독제는 피부에 끈적하게 느껴질 거예요.', '이 소독제는 피부에 차갑게 뿌려질 거예요.']
  blank: cold ← ['warm', 'cold', 'sticky', 'tight']
  decoy: on your sheet
    decoy@0: on your sheet will feel cold on your skin.
    decoy@1: This antiseptic on your sheet on your skin.
    decoy@2: This antiseptic will feel cold on your sheet.

### 1.4 — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: You'll feel a small pinch next, so hold still for me.
  ko: 다음에 살짝 따끔할 거예요, 그러니 가만히 계셔 주세요.
  chunks: You'll feel / a small pinch next / , so hold still / for me / .
  goal: 1 · tag: 감각 예고 · icon: faceWorried
  why: You'll feel a small pinch next로 올 느낌을 먼저 알리고 so hold still을 붙여요. 왜 가만히 있어야 하는지가 함께 전해져요.
  distractorsKo: ['다음에 살짝 차가울 거예요, 그러니 가만히 계셔 주세요.', '다음에 살짝 눌릴 거예요, 그러니 가만히 계셔 주세요.']
  blank: feel ← ['feel', 'see', 'smell', 'taste']
  decoy: a warm blanket
    decoy@0: a warm blanket a small pinch next, so hold still for me.
    decoy@1: You'll feel a warm blanket, so hold still for me.
    decoy@2: You'll feel a small pinch next a warm blanket for me.
    decoy@3: You'll feel a small pinch next, so hold still a warm blanket.
검토 B가 본 옛 값:
  en: I need you to hold still while I clean the area.
  ko: 부위를 닦는 동안 가만히 계셔 주셔야 해요.
  chunks: I need you / to hold still / while I clean / the area / .
  goal: 1 · tag: 자세 유지 · icon: shield
  why: I need you to는 상대가 해야 할 일을 분명하게 말하는 틀이에요. hold still처럼 짧은 동사구라 긴장한 환자도 바로 알아들어요.
  distractorsKo: ['부위를 가리는 동안 가만히 계셔 주셔야 해요.', '부위를 닦는 동안 이불을 덮어 둘게요.']
  blank: clean ← ['clean', 'mark', 'scan', 'tape']
  decoy: the drape

### 뉘앙스 1·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-antiseptic
    - w-cold
    - w-skin
    - w-feel
    cue: 'Patient: "That feels so cold — what are you putting on me?"'
    scale:
    - It's a cold antiseptic, so it feels cool on your skin.
    - It's a cold antiseptic, and you'll barely feel the rest.
    - It's a cold antiseptic, and you won't feel anything else.
    answerAt: 0
    why: 지금 느끼는 차가움이 무엇 때문인지 사실대로 말하면 충분해요. 다음에 느낄 것까지 '거의 못 느낀다', '아무것도 못 느낀다'고 장담하면 눌리는 느낌이 왔을 때 신뢰가 깨져요.
    example: This antiseptic will feel cold on your skin.
    exKo: 이 소독제는 피부에 차갑게 느껴질 거예요.

### 뉘앙스 1·1 context — B와 다름
지금:
    kind: context
    words:
    - w-cold
    word: cold
    ko: 차가운
    scenes:
    - who: 환자에게
      icon: me
      en: The antiseptic is cold, so your back may feel chilly for a moment.
      ok: true
    - who: 환자에게
      icon: me
      en: Cold stimulus applied; report any abnormal thermal perception.
      ok: false
      fix: Your back may feel a bit cold now — tell me if it feels strange.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: He says the prep felt cold on his back, and otherwise he's comfortable.
      ok: true
    why: 뜻은 셋 다 '차갑다'예요. 팀에는 느낌을 짧게 전해도 되지만, 환자에게 '냉자극 적용, 비정상 온도 지각 보고'처럼 차트 말투로 말하면 무슨 일인지 몰라 불안해요. 무엇이 왜 차가운지 풀어 말해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-cold
    word: cold
    ko: 차가운
    scenes:
    - who: 환자에게
      icon: me
      en: The antiseptic is cold, so your back may feel chilly for a moment.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She says the prep felt cold on her back, and otherwise she's comfortable.
      ok: true
    - who: 같은 환자에게 (딱딱하게)
      icon: me
      en: Cold stimulus applied; report any abnormal thermal perception.
      ok: false
      fix: Your back may feel a bit cold now — tell me if it feels strange.
    why: 뜻은 셋 다 '차갑다'예요. 팀에는 느낌을 짧게 전해도 되지만, 환자에게 '냉자극 적용, 비정상 온도 지각 보고'처럼 차트 말투로 말하면 무슨 일인지 몰라 불안해요. 무엇이 왜 차가운지 풀어 말해요.

### 뉘앙스 1·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-antiseptic
    - w-cold
    - w-clean
    - w-back
    who: 간호사 → 환자 · 차갑다고 물을 때
    icon: me
    before:
    - ''
    - It's nothing to worry about, it's just a quick little wipe.
    - ''
    options:
    - It's nothing to worry about, it's just a quick little wipe.
    - It's just a quick spray, so it'll be over in no time.
    - It's a cold antiseptic, so feeling the cold is expected.
    answer: It's a cold antiseptic, so feeling the cold is expected.
    notes:
      It's nothing to worry about, it's just a quick little wipe.: 환자가 물은 것에 답하지 않고 별것 아니라고만 해서 무시당하는 느낌이 든다.
      It's a cold antiseptic, so feeling the cold is expected.: 무엇이고 차가운 게 정상이라는 사실을 함께 말해 준다.
      It's just a quick spray, so it'll be over in no time.: 무엇인지 말하지 않고, 끝나는 시간까지 장담해 틀리면 신뢰를 잃는다.
    why: 무엇을 묻는 환자에게는 지금 하는 일을 쉬운 말로 알려 주는 게 먼저예요.
    ko: 차가운 소독제라서 차갑게 느껴지는 게 정상이에요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-antiseptic
    - w-cold
    - w-clean
    - w-back
    who: 간호사 → 환자 · 차갑다고 물을 때
    icon: me
    before:
    - ''
    - It's nothing to worry about, it's just a quick little wipe.
    - ''
    options:
    - It's nothing to worry about, it's just a quick little wipe.
    - It's a cold antiseptic, so feeling the cold is expected.
    - It's just a quick spray, so it'll be over in no time.
    answer: It's a cold antiseptic, so feeling the cold is expected.
    notes:
      It's nothing to worry about, it's just a quick little wipe.: 환자가 물은 것에 답하지 않고 별것 아니라고만 해서 무시당하는 느낌이 든다.
      It's a cold antiseptic, so feeling the cold is expected.: 무엇이고 차가운 게 정상이라는 사실을 함께 말해 준다.
      It's just a quick spray, so it'll be over in no time.: 무엇인지 말하지 않고, 끝나는 시간까지 장담해 틀리면 신뢰를 잃는다.
    why: 무엇을 묻는 환자에게는 지금 하는 일을 쉬운 말로 알려 주는 게 먼저예요.
    ko: 차가운 소독제로 등을 닦는 중이라 차가운 게 맞아요

### order 1 — B와 다름
지금:
  ko 무균 준비 보조 4문장 순서 · why 등에 닿는 것이 무엇인지 알리고, 올 감각을 안내한 뒤, 그 동안 가만히 있어 달라고 부탁하고, 협조에 감사하는 순서예요.
  - That's a cold antiseptic to clean your back. | 등을 닦는 차가운 소독제예요 | 알림
  - As we wipe it on, you'll feel cold and some pressure, but no cutting. | 그걸 바르는 동안 차갑고 약간 눌리는 느낌이 들 텐데, 칼로 자르는 건 없어요 | 감각
  - For all of that, I need you to hold still. | 그 모든 동안 가만히 계셔 주셔야 해요 | 부탁
  - Thank you for staying so still. | 이렇게 가만히 계셔 주셔서 고마워요 | 감사
검토 B가 본 옛 order:
  ko 무균 준비 보조 4문장 순서 · why 무엇을 하는지 알리고, 올 감각을 안내한 뒤, 그 동안 가만히 있어 달라고 부탁하고, 협조에 감사하는 순서예요.
  - I'm cleaning your back with a cold antiseptic. | 차가운 소독제로 등을 닦고 있어요 | 알림
  - You'll feel cold and some pressure, but no cutting. | 차갑고 약간 눌리는 느낌이 들 텐데, 절개는 아니에요 | 감각
  - For all of that, I need you to hold still. | 그 모든 동안 가만히 계셔 주셔야 해요 | 부탁
  - Thank you for staying so still. | 이렇게 가만히 계셔 주셔서 고마워요 | 감사

## 2. 블록 레벨 확인 — seed 바뀜, 전부 실음
- persona: Brenda Pace (51y / Female) · mood anxious · 협조적이지만 긴장함 · 감각을 자세히 설명한다 · role patient
- tagline: They said you'd check how numb I am — what do I need to do?
- brief: 감각 레벨을 확인하며 환자와 소통하세요.
- goals: ['냉감 검사로 블록 감각 레벨을 확인한다', '좌우 대칭과 레벨을 환자와 함께 점검한다']
- keyPhrases: ['Tell me where the cold feels different as I move up.', 'Can you feel this the same on both sides?', 'The anesthesiologist will check that level for your surgery.']
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 51y / Female · anxious · 협조적이지만 긴장함 · 감각을 자세히 설명한다
  - 옛 tagline: It feels cold up to about my belly button — is that where it's supposed to be?
  - 옛 keyPhrases: ['Tell me where the cold feels different as I move up.', 'Can you feel this the same on both sides?', 'That level looks just right for your surgery.']

### 2.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Tell me where the cold feels different as I move up.
  ko: 제가 위로 올라가면서 차가운 느낌이 달라지는 곳을 말씀해 주세요.
  chunks: Tell me / where the cold / feels different / as I move up / .
  goal: 1 · tag: 확인 요청 · icon: stetho
  why: where the cold feels different처럼 환자가 느낀 것을 위치로 말하게 해요. as I move up이 확인이 어느 방향으로 진행되는지 알려 줘요.
  distractorsKo: ['제가 위로 올라가면서 차가운 느낌이 달라지는 곳을 표시할게요.', '제가 위로 올라가기 전에 차가운 느낌이 어떤지 말씀해 주세요.']
  blank: different ← ['louder', 'heavier', 'wetter', 'different']
  decoy: as I count
    decoy@0: as I count where the cold feels different as I move up.
    decoy@1: Tell me as I count feels different as I move up.
    decoy@2: Tell me where the cold as I count as I move up.
    decoy@3: Tell me where the cold feels different as I count.

### 2.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Can you feel this the same on both sides?
  ko: 양쪽에서 이게 똑같이 느껴지시나요?
  chunks: Can you feel / this / the same / on both sides / ?
  goal: 2 · tag: 확인 질문 · icon: stetho
  why: Can you feel...? 질문으로 환자가 느끼는 것을 묻고, the same on both sides로 비교할 기준을 줘요. 예 아니오로 답할 수 있어서 마취 중에도 쉽게 대답해요.
  distractorsKo: ['양쪽을 똑같이 만져 보시겠어요?', '양쪽이 똑같이 느껴지시면 끄덕여 주세요.']
  blank: feel ← ['see', 'hear', 'taste', 'feel']
  decoy: in one hand
    decoy@0: in one hand this the same on both sides?
    decoy@1: Can you feel in one hand the same on both sides?
    decoy@2: Can you feel this in one hand on both sides?
    decoy@3: Can you feel this the same in one hand?

### 2.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: The anesthesiologist will check that level for your surgery.
  ko: 그 레벨이 수술에 맞는지는 마취과 의사가 확인할 거예요.
  chunks: The anesthesiologist / will check / that level / for your surgery / .
  goal: 1 · tag: 확인 연결 · icon: check
  why: The anesthesiologist will로 누가 확인하는지 밝혀요. 레벨이 수술에 맞는지 판정하는 일은 마취과가 해서, 간호사는 맞다고 말하지 않고 이어 줘요.
  distractorsKo: ['그 레벨이 수술에 맞는지는 마취과 의사가 설명할 거예요.', '느끼신 곳을 마취과 의사에게 그대로 전할게요.']
  blank: check ← ['fold', 'staple', 'check', 'pour']
  decoy: will rinse
    decoy@0: will rinse will check that level for your surgery.
    decoy@1: The anesthesiologist will rinse that level for your surgery.
    decoy@2: The anesthesiologist will check will rinse for your surgery.
    decoy@3: The anesthesiologist will check that level will rinse.
검토 B가 본 옛 값:
  en: That level looks just right for your surgery.
  ko: 그 레벨이 수술에 딱 맞아 보이네요.
  chunks: That level looks / just right / for your surgery / .
  goal: 1 · tag: 상태 전달 · icon: monitor
  why: looks just right는 판단을 전하는 말이라 환자에게는 결과 위주로 짧게 들려요. 레벨이 맞는지 판정하는 일은 마취과가 해요.
  distractorsKo: ['그 레벨이 수술에 조금 모자라 보이네요.', '그 레벨은 얼음으로 확인해요.']
  blank: level ← ['angle', 'rash', 'level', 'bruise']
  decoy: for your position

### 2.3 — B와 다른 필드: 없음
지금:
  en: Let me know if you feel anything sharp instead of cold.
  ko: 차가운 대신 날카로운 느낌이 들면 알려 주세요.
  chunks: Let me know / if you feel anything / sharp / instead of cold / .
  goal: 1 · tag: 이상 알림 요청 · icon: bell
  why: Let me know는 환자가 알려 줄 일을 부탁하는 틀이에요. sharp instead of cold로 달라져야 할 감각을 구체적으로 말해 줘요.
  distractorsKo: ['따뜻한 대신 날카로운 느낌이 들면 알려 주세요.', '차가운 느낌이 어디까지 올라왔는지 짚어요.']
  blank: sharp ← ['loud', 'sharp', 'bright', 'wet']
  decoy: instead of warm
    decoy@0: instead of warm if you feel anything sharp instead of cold.
    decoy@1: Let me know instead of warm sharp instead of cold.
    decoy@2: Let me know if you feel anything instead of warm instead of cold.
    decoy@3: Let me know if you feel anything sharp instead of warm.

### 2.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: We're checking both sides to see if the block feels even.
  ko: 마취가 고르게 됐는지 보려고 양쪽을 확인하고 있어요.
  chunks: We're checking / both sides / to see if / the block feels even / .
  goal: 2 · tag: 이유 설명 · icon: check
  why: to see if를 붙여 확인하는 이유를 말해요. 양쪽을 비교해 마취가 고르게 됐는지 본다는 뜻이라 결과를 미리 말하지 않아요.
  distractorsKo: ['마취가 아직 고르지 않아 양쪽을 확인하고 있어요.', '양쪽을 확인한 결과는 마취과 의사에게 알릴게요.']
  blank: block ← ['block', 'bed', 'table', 'sheet']
  decoy: for your comfort
    decoy@0: for your comfort both sides to see if the block feels even.
    decoy@1: We're checking for your comfort to see if the block feels even.
    decoy@2: We're checking both sides for your comfort the block feels even.
    decoy@3: We're checking both sides to see if for your comfort.
검토 B가 본 옛 값:
  en: We're checking both sides so the block feels even.
  ko: 마취가 고르게 되도록 양쪽을 확인하고 있어요.
  chunks: We're checking / both sides / so the block / feels even / .
  goal: 2 · tag: 이유 설명 · icon: check
  why: We're checking both sides처럼 진행형으로 지금 하는 확인을 알려요. so 뒤에 목적을 붙이는 틀이지만, 양쪽을 비교하는 건 블록이 고르게 퍼졌는지 보려는 것이지 블록을 고르게 만드는 일은 아니라서 이 문장은 상황을 보고 써요.
  distractorsKo: ['마취가 아직 고르지 않아 양쪽을 확인하고 있어요.', '양쪽을 확인하는 동안 불빛을 낮출게요.']
  blank: block ← ['block', 'bed', 'table', 'sheet']
  decoy: for your comfort

### 뉘앙스 2·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-level
    - w-tell
    - w-feel
    cue: 'Patient: "I only start to feel the cold around my belly button — is that where it''s supposed to be?" You are not the one who judges the block level.'
    scale:
    - I can't say anything about the level at all.
    - The anesthesiologist checks the level; I'll pass it on.
    - That level is exactly where it's supposed to be, so relax.
    answerAt: 1
    why: 블록 레벨이 적절한지 판정하는 건 마취과의 몫이에요. 간호사는 '맞아요'라고 판정하지도, '말할 수 없어요'라고 막지도 않고 환자가 느끼는 감각을 듣고 마취과 의사에게 전해요.
    example: We're checking both sides to see if the block feels even.
    exKo: 마취가 고르게 됐는지 보려고 양쪽을 확인하고 있어요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-level
    - w-tell
    - w-feel
    cue: 'Patient: "Is that where it''s supposed to be?" You are not the one who judges the block level.'
    scale:
    - I can't say anything about the level at all.
    - The anesthesiologist checks the level; I'll pass it on.
    - That level is exactly where it's supposed to be, so relax.
    answerAt: 1
    why: 블록 레벨이 적절한지 판정하는 건 마취과의 몫이에요. 간호사는 '맞아요'라고 판정하지도, '말할 수 없어요'라고 막지도 않고 환자가 느끼는 감각을 듣고 마취과 의사에게 전해요.
    example: We're checking both sides so the block feels even.
    exKo: 마취가 고르게 되도록 양쪽을 확인하고 있어요.

### 뉘앙스 2·1 context — B와 다름
지금:
    kind: context
    words:
    - w-even
    word: even
    ko: 고르게
    scenes:
    - who: 환자에게
      icon: me
      en: We're assessing bilateral dermatomal symmetry so the block is even.
      ok: false
      fix: I'm checking both sides to see if the numbness feels even.
    - who: 환자에게
      icon: me
      en: We're checking both sides to see if the block feels even.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She says the cold feels even on both sides, and she's comfortable right now.
      ok: true
    why: 뜻은 셋 다 '양쪽이 고르다'예요. 마취과 의사에게는 느낀 그대로 전하면 되지만, 환자에게 '양측 피부분절 대칭성'처럼 말하면 무슨 검사인지 몰라 낯설어요. 쉬운 말로 양쪽을 비교한다고 알려요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-even
    word: even
    ko: 고르게
    scenes:
    - who: 환자에게 (전문어)
      icon: me
      en: We're assessing bilateral dermatomal symmetry so the block is even.
      ok: false
      fix: I'm checking both sides to see if the numbness feels even.
    - who: 환자에게
      icon: me
      en: We're checking both sides so the block feels even.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She says the cold feels even on both sides, and she's comfortable right now.
      ok: true
    why: 뜻은 셋 다 '양쪽이 고르다'예요. 마취과 의사에게는 느낀 그대로 전하면 되지만, 환자에게 '양측 피부분절 대칭성'처럼 말하면 무슨 검사인지 몰라 낯설어요. 쉬운 말로 양쪽을 비교한다고 알려요.

### 뉘앙스 2·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-tell
    - w-feel
    who: 간호사 → 환자 · 레벨을 물을 때
    icon: me
    before:
    - ''
    - You're all set — that's exactly where it should be.
    - ''
    options:
    - Thank you — I'll tell the anesthesiologist what you feel.
    - Your dermatomes appear symmetric to cold on both of your sides.
    - You're all set — that's exactly where it should be.
    answer: Thank you — I'll tell the anesthesiologist what you feel.
    notes:
      You're all set — that's exactly where it should be.: 간호사가 레벨을 판정한 것처럼 들리고, 틀렸을 때 환자가 잘못 안심한다.
      Your dermatomes appear symmetric to cold on both of your sides.: 환자에게 전문어를 써서 알아듣지 못하고, 이것 역시 판정이다.
      Thank you — I'll tell the anesthesiologist what you feel.: 환자가 말한 감각을 마취과 의사에게 전하겠다고 해서 레벨 판정을 대신하지 않는다.
    why: 레벨이 맞는지는 마취과가 판단해요. 간호사는 환자가 느끼는 것을 듣고 전해요.
    ko: 고마워요, 느끼시는 걸 마취과 의사에게 알릴게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-tell
    - w-feel
    who: 간호사 → 환자 · 레벨을 물을 때
    icon: me
    before:
    - ''
    - You're all set — that's exactly where it should be.
    - ''
    options:
    - You're all set — that's exactly where it should be.
    - Your dermatomes appear symmetric to cold on both of your sides.
    - Thank you — I'll tell the anesthesiologist what you feel.
    answer: Thank you — I'll tell the anesthesiologist what you feel.
    notes:
      You're all set — that's exactly where it should be.: 간호사가 레벨을 판정한 것처럼 들리고, 틀렸을 때 환자가 잘못 안심한다.
      Your dermatomes appear symmetric to cold on both of your sides.: 환자에게 전문어를 써서 알아듣지 못하고, 이것 역시 판정이다.
      Thank you — I'll tell the anesthesiologist what you feel.: 환자가 말한 감각을 마취과 의사에게 전하겠다고 해서 레벨 판정을 대신하지 않는다.
    why: 레벨이 맞는지는 마취과가 판단해요. 간호사는 환자가 느끼는 것을 듣고 전해요.
    ko: 고마워요, 느끼시는 걸 마취과 의사에게 알릴게요

### order 2 — B와 다름
지금:
  ko 블록 레벨 확인 4문장 순서 · why 차가운 것을 어떻게 대 볼지 알리고, 차가운 느낌이 달라지는 곳을 묻고, 그 자리에서 양쪽을 비교해 묻고, 그 비교로 마취가 고르게 퍼졌는지 안다고 설명하며 날카로운 느낌을 알려 달라고 하는 순서예요.
  - I'll touch you with something cold, starting low and moving up. | 차가운 것을 아래쪽에서 위로 올라가며 대 볼게요 | 알림
  - Tell me where the cold feels different as I move up. | 제가 위로 올라가면서 차가운 느낌이 달라지는 곳을 말씀해 주세요 | 요청
  - At that spot, does it feel the same on both sides? | 그 자리에서 양쪽이 똑같이 느껴지시나요 | 비교
  - That shows us if the block is even — tell me if anything feels sharp. | 그걸로 마취가 고르게 퍼졌는지 알 수 있어요 — 날카로운 느낌이 들면 알려 주세요 | 이유
검토 B가 본 옛 order:
  ko 블록 레벨 확인 4문장 순서 · why 무엇을 확인할지 알리고, 차가운 느낌이 달라지는 곳을 묻고, 그 자리에서 양쪽을 비교해 묻고, 그 비교로 마취가 고르게 퍼졌는지 안다고 설명하며 날카로운 느낌을 알려 달라고 하는 순서예요.
  - I'm going to check how far the numbness goes. | 마비가 어디까지 되었는지 확인할게요 | 알림
  - Tell me where the cold feels different as I move up. | 제가 위로 올라가면서 차가운 느낌이 달라지는 곳을 말씀해 주세요 | 요청
  - At that spot, does it feel the same on both sides? | 그 자리에서 양쪽이 똑같이 느껴지시나요 | 비교
  - That shows us if the block is even — tell me if anything feels sharp. | 그걸로 마취가 고르게 퍼졌는지 알 수 있어요 — 날카로운 느낌이 들면 알려 주세요 | 이유

## 3. 시술 중 활력 감시 — seed 바뀜, 전부 실음
- persona: Alan Whitfield (62y / Male) · mood worried · 기계 소리에 민감함 · 걱정스레 묻는다 · role patient
- tagline: The machine keeps beeping — is something wrong with me?
- brief: 시술 중 활력징후를 감시하며 환자를 안심시키세요.
- goals: ['활력징후를 감시하며 이상을 조기에 파악한다', '모니터 소리를 설명해 불안을 줄인다']
- keyPhrases: ['That beeping is the monitor tracking your numbers — let me check.', 'Your blood pressure and heart rate look good.', "I'm watching everything closely the whole time."]
- 바뀐 seed 필드: keyPhrases
  - 옛 persona: 62y / Male · worried · 기계 소리에 민감함 · 걱정스레 묻는다
  - 옛 keyPhrases: ['The beeping is just the monitor tracking your numbers.', 'Your blood pressure and heart rate look good.', "I'm watching everything closely the whole time."]

### 3.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: That beeping is the monitor tracking your numbers — let me check.
  ko: 그 삐 소리는 모니터가 수치를 추적하는 소리예요 — 확인해 볼게요.
  chunks: That beeping / is the monitor / tracking your numbers / — let me check / .
  goal: 2 · tag: 소리 설명 · icon: monitor
  why: That beeping is the monitor로 소리의 정체를 먼저 알려요. let me check를 붙여 설명으로 끝내지 않고 수치를 직접 보겠다고 말해요.
  distractorsKo: ['그 삐 소리는 모니터가 맥박을 세는 소리예요 — 확인해 볼게요.', '그 삐 소리가 왜 나는지 모니터와 전극을 함께 확인해 볼게요.']
  blank: monitor ← ['monitor', 'pump', 'cuff', 'bed']
  decoy: is the pump
    decoy@0: is the pump is the monitor tracking your numbers — let me check.
    decoy@1: That beeping is the pump tracking your numbers — let me check.
    decoy@2: That beeping is the monitor is the pump — let me check.
    decoy@3: That beeping is the monitor tracking your numbers is the pump.
검토 B가 본 옛 값:
  en: The beeping is just the monitor tracking your numbers.
  ko: 삐 소리는 모니터가 수치를 추적하는 것뿐이에요.
  chunks: The beeping / is just / the monitor / tracking your numbers / .
  goal: 2 · tag: 소리 설명 · icon: monitor
  why: The beeping is just...의 just가 소리가 아무 문제 신호가 아니라는 뜻처럼 들려요. 환자가 소리에 놀라는 상황에서 소리의 정체를 먼저 말해 줘요.
  distractorsKo: ['삐 소리는 모니터가 수치 변화를 알리는 거예요.', '삐 소리는 모니터가 심장 박동에 맞춰 나는 것뿐이에요.']
  blank: monitor ← ['monitor', 'pump', 'cuff', 'bed']
  decoy: recording your voice

### 3.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Your blood pressure and heart rate look good.
  ko: 혈압과 심박수가 좋아 보여요.
  chunks: Your blood pressure / and heart rate / look good / .
  goal: 1 · tag: 상태 전달 · icon: chartup
  why: look good처럼 짧은 평가 문장은 환자가 가장 궁금한 결과를 바로 알려 줘요. 항목 이름을 먼저 대면 무엇이 좋은지도 전해져요.
  distractorsKo: ['혈압과 심박수가 조금 낮아 보여요.', '혈압과 심박수는 화면에 떠요.']
  blank: good ← ['low', 'high', 'weak', 'good']
  decoy: on the table
    decoy@0: on the table and heart rate look good.
    decoy@1: Your blood pressure on the table look good.
    decoy@2: Your blood pressure and heart rate on the table.

### 3.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm watching everything closely the whole time.
  ko: 내내 모든 걸 자세히 지켜보고 있어요.
  chunks: I'm watching everything / closely / the whole time / .
  goal: 1 · tag: 감시 안내 · icon: magnify
  why: 진행형 I'm watching은 지금 하고 있는 일을 알려 줘요. closely와 the whole time이 계속 지켜본다는 점을 강조해요.
  distractorsKo: ['내내 모든 걸 조용히 지켜보고 있어요.', '저희 팀도 곁에서 지켜보고 있어요.']
  blank: closely ← ['quietly', 'loosely', 'closely', 'slowly']
  decoy: your numbers
    decoy@0: your numbers closely the whole time.
    decoy@1: I'm watching everything your numbers the whole time.
    decoy@2: I'm watching everything closely your numbers.

### 3.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Beeping means the monitor is working, but I'll still check it.
  ko: 삐 소리는 모니터가 작동한다는 뜻이지만, 그래도 확인해 볼게요.
  chunks: Beeping means / the monitor is working / , but I'll still / check it / .
  goal: 2 · tag: 소리 설명 · icon: monitor
  why: but I'll still check it를 붙여 설명으로 끝내지 않고 직접 확인하겠다고 말해요. 소리만 듣고 괜찮다고 단정하지 않는 말이에요.
  distractorsKo: ['불빛은 모니터가 작동한다는 뜻이지만, 그래도 확인해 볼게요.', '삐 소리는 모니터가 확인이 필요하다는 뜻일 수 있어요.']
  blank: working ← ['charging', 'working', 'resetting', 'breaking']
  decoy: is charging
    decoy@0: is charging the monitor is working, but I'll still check it.
    decoy@1: Beeping means is charging, but I'll still check it.
    decoy@2: Beeping means the monitor is working is charging check it.
    decoy@3: Beeping means the monitor is working, but I'll still is charging.
검토 B가 본 옛 값:
  en: That beeping sound just means the monitor is working.
  ko: 그 삐 소리는 모니터가 작동하고 있다는 뜻일 뿐이에요.
  chunks: That beeping sound / just means / the monitor / is working / .
  goal: 2 · tag: 소리 설명 · icon: monitor
  why: just means 뒤에 소리가 뜻하는 것을 한 줄로 붙이는 틀이에요. 확인되지 않은 소리를 단정하지 않도록 이 문장은 상황을 보고 쓰는 게 좋아요.
  distractorsKo: ['그 삐 소리는 모니터가 확인이 필요하다는 뜻일 수 있어요.', '그 불빛은 모니터가 작동하고 있다는 뜻일 뿐이에요.']
  blank: working ← ['charging', 'working', 'resetting', 'breaking']
  decoy: is charging

### 3.4 — B와 다른 필드: 없음
지금:
  en: Your numbers still look good right now.
  ko: 수치는 지금도 계속 좋아 보여요.
  chunks: Your numbers / still look good / right now / .
  goal: 1 · tag: 상태 전달 · icon: chartup
  why: still을 넣으면 앞서 말한 좋은 상태가 지금도 이어진다는 뜻이 돼요. right now가 말하는 시점을 현재로 못 박아 줘요.
  distractorsKo: ['수치는 지금도 흔들려 보여요.', '수치는 화면에 올라오고 있어요.']
  blank: still ← ['barely', 'still', 'rarely', 'hardly']
  decoy: this morning
    decoy@0: this morning still look good right now.
    decoy@1: Your numbers this morning right now.
    decoy@2: Your numbers still look good this morning.

### 뉘앙스 3·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-beep
    - w-monitor
    - w-number
    - w-look
    cue: 'Patient: "The machine keeps beeping — is something wrong with me?"'
    scale:
    - Let me look at your numbers, then I'll explain the beeping.
    - That's just the monitor doing its job, nothing more.
    - Ignore that beeping — it's nothing at all.
    answerAt: 0
    why: 왜 울리는지 확인하기 전에 '아무것도 아니에요'라고 하면 진짜 경보를 놓칠 수 있어요. 먼저 수치를 보고, 그다음 소리가 무슨 뜻인지 설명해요.
    example: I'm watching everything closely the whole time.
    exKo: 내내 모든 걸 자세히 지켜보고 있어요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-beep
    - w-monitor
    - w-number
    - w-look
    cue: 'Patient: "The machine keeps beeping — is something wrong with me?"'
    scale:
    - Ignore that beeping — it's nothing at all.
    - That's just the monitor doing its job, nothing more.
    - Let me look at your numbers, then I'll explain the beeping.
    answerAt: 2
    why: 왜 울리는지 확인하기 전에 '아무것도 아니에요'라고 하면 진짜 경보를 놓칠 수 있어요. 먼저 수치를 보고, 그다음 소리가 무슨 뜻인지 설명해요.
    example: I'm watching everything closely the whole time.
    exKo: 내내 모든 걸 자세히 지켜보고 있어요.

### 뉘앙스 3·1 context — B와 다름
지금:
    kind: context
    words:
    - w-monitor
    word: monitor
    ko: 모니터
    scenes:
    - who: 환자에게
      icon: me
      en: Let me look at the monitor and see what your numbers are doing.
      ok: true
    - who: 환자에게
      icon: me
      en: The monitor is alarming on parameters outside set thresholds.
      ok: false
      fix: The monitor is beeping, so I'm checking your numbers right now.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: I'm watching the monitor — his numbers are steady so far.
      ok: true
    why: 뜻은 셋 다 '화면으로 수치를 보여 주는 기계'예요. 마취과 의사와는 짧게 주고받아도 되지만, 환자에게 '설정 기준을 벗어난 수치 알람'이라고 하면 무슨 일인지 몰라 더 불안해요. 쉬운 말로 확인하고 있다고 알려요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-monitor
    word: monitor
    ko: 모니터
    scenes:
    - who: 환자에게
      icon: me
      en: Let me look at the monitor and see what your numbers are doing.
      ok: true
    - who: 같은 환자에게 (전문어)
      icon: me
      en: The monitor is alarming on parameters outside set thresholds.
      ok: false
      fix: The monitor is beeping, so I'm checking your numbers right now.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: I'm watching the monitor — her numbers are steady so far.
      ok: true
    why: 뜻은 셋 다 '화면으로 수치를 보여 주는 기계'예요. 마취과 의사와는 짧게 주고받아도 되지만, 환자에게 '설정 기준을 벗어난 텔레메트리 알람'이라고 하면 무슨 일인지 몰라 더 불안해요. 쉬운 말로 확인하고 있다고 알려요.

### 뉘앙스 3·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-number
    - w-monitor
    - w-beep
    who: 간호사 → 환자 · 모니터가 울릴 때
    icon: me
    before:
    - ''
    - It's just the machine being noisy, so just ignore it.
    - ''
    options:
    - It's just the machine being noisy, so just ignore it.
    - Let me check your numbers — I'll tell you what I see.
    - That's the alarm going off, so something must be wrong.
    answer: Let me check your numbers — I'll tell you what I see.
    notes:
      Let me check your numbers — I'll tell you what I see.: 먼저 확인하고 본 것을 말해 주겠다고 해서 불안을 줄이고 경보도 놓치지 않는다.
      It's just the machine being noisy, so just ignore it.: 확인도 전에 소리를 무시하라고 하면 진짜 경보를 놓칠 수 있다.
      That's the alarm going off, so something must be wrong.: 확인하기 전에 이상이 있다고 단정해 불안만 키운다.
    why: 모니터가 울리면 환자를 안심시키기 전에 먼저 수치를 확인해요.
    ko: 수치를 확인하고 보이는 걸 말씀드릴게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-number
    - w-monitor
    - w-beep
    who: 간호사 → 환자 · 모니터가 울릴 때
    icon: me
    before:
    - ''
    - It's just the machine being noisy, so just ignore it.
    - ''
    options:
    - Let me check your numbers — I'll tell you what I see.
    - It's just the machine being noisy, so just ignore it.
    - That's the alarm going off, so something must be wrong.
    answer: Let me check your numbers — I'll tell you what I see.
    notes:
      Let me check your numbers — I'll tell you what I see.: 먼저 확인하고 본 것을 말해 주겠다고 해서 불안을 줄이고 경보도 놓치지 않는다.
      It's just the machine being noisy, so just ignore it.: 확인도 전에 소리를 무시하라고 하면 진짜 경보를 놓칠 수 있다.
      That's the alarm going off, so something must be wrong.: 확인하기 전에 이상이 있다고 단정해 불안만 키운다.
    why: 모니터가 울리면 환자를 안심시키기 전에 먼저 수치를 확인해요.
    ko: 수치를 확인하고 보이는 걸 말씀드릴게요

### order 3 — B와 다름
지금:
  ko 시술 중 활력 감시 4문장 순서 · why 소리가 놀랍게 들릴 수 있다고 공감하고, 소리의 정체를 설명하며 확인하겠다고 하고, 무엇을 지켜보는지 알린 뒤, 지금 상태를 전하는 순서예요.
  - I know the beeping can be startling. | 삐 소리가 놀랍게 들릴 수 있다는 걸 알아요 | 공감
  - It's the monitor tracking your numbers — let me check them. | 모니터가 수치를 추적하는 소리예요 — 확인해 볼게요 | 설명
  - I'm watching your blood pressure and heart rate closely. | 혈압과 심박수를 자세히 지켜보고 있어요 | 감시
  - Right now, both look good. | 지금은 둘 다 좋아 보여요 | 상태
검토 B가 본 옛 order:
  ko 시술 중 활력 감시 4문장 순서 · why 소리가 놀랍게 들릴 수 있다고 공감하고, 소리의 정체를 설명하고, 무엇을 지켜보는지 알린 뒤, 지금 상태를 전하는 순서예요.
  - I know the beeping can be startling. | 삐 소리가 놀랍게 들릴 수 있다는 걸 알아요 | 공감
  - It's just the monitor tracking your numbers. | 그건 모니터가 수치를 추적하는 것뿐이에요 | 설명
  - I'm watching your blood pressure and heart rate closely. | 혈압과 심박수를 자세히 지켜보고 있어요 | 감시
  - Right now, both look good. | 지금은 둘 다 좋아 보여요 | 상태

## 4. 환자 안심 소통 — seed 바뀜, 전부 실음
- persona: Melissa Grant (36y / Female) · mood anxious · 처음이라 긴장함 · 솔직히 불안을 말한다 · role patient
- tagline: I've never been awake for surgery before — I'm really nervous about this.
- brief: 척추마취로 깨어 있는 환자를 안심시키세요.
- goals: ['깨어 있는 수술에 대한 불안을 정서적으로 지지한다', '느낄 수 있는 감각을 미리 알리고 곁을 지킨다']
- keyPhrases: ["It's normal to feel nervous being awake for this.", "You shouldn't feel pain, just some pressure at times.", "I'll be right here talking you through it."]
- 바뀐 seed 필드: goals, keyPhrases
  - 옛 persona: 36y / Female · anxious · 처음이라 긴장함 · 솔직히 불안을 말한다
  - 옛 goals: ['깨어 있는 수술에 대한 불안을 정서적으로 지지한다', '통증 없이 진행됨을 설명하고 곁을 지킨다']
  - 옛 keyPhrases: ["It's normal to feel nervous being awake for this.", "You won't feel pain, just some pressure at times.", "I'll be right here talking you through it."]

### 4.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: It's normal to feel nervous being awake for this.
  ko: 이걸 위해 깨어 있으면서 긴장되는 건 정상이에요.
  chunks: It's normal / to feel nervous / being awake / for this / .
  goal: 1 · tag: 공감 · icon: faceWorried
  why: It's normal to feel...은 감정을 먼저 인정하는 말이에요. being awake for this가 긴장의 원인을 짚어 줘서 환자가 이해받는다고 느껴요.
  distractorsKo: ['이걸 위해 깨어 있으면서 궁금한 건 정상이에요.', '이걸 위해 깨어 있으면서 지치는 건 정상이에요.']
  blank: nervous ← ['nervous', 'bored', 'angry', 'proud']
  decoy: being cold
    decoy@0: being cold to feel nervous being awake for this.
    decoy@1: It's normal being cold being awake for this.
    decoy@2: It's normal to feel nervous being cold for this.
    decoy@3: It's normal to feel nervous being awake being cold.

### 4.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: You shouldn't feel pain, just some pressure at times.
  ko: 통증은 없어야 하고, 가끔 눌리는 느낌만 있을 거예요.
  chunks: You shouldn't feel / pain / , just some pressure / at times / .
  goal: 2 · tag: 감각 안내 · icon: faceWorried
  why: You shouldn't feel pain은 아프지 않다는 약속이 아니라 아프면 예상과 다른 일이라는 뜻이에요. just some pressure로 느낄 수 있는 감각을 미리 알려요.
  distractorsKo: ['통증은 없어야 하고, 가끔 차가운 느낌만 있을 거예요.', '통증은 없어야 하고, 계속 눌리는 느낌만 있을 거예요.']
  blank: pressure ← ['warmth', 'tapping', 'buzzing', 'pressure']
  decoy: at night
    decoy@0: at night pain, just some pressure at times.
    decoy@1: You shouldn't feel at night, just some pressure at times.
    decoy@2: You shouldn't feel pain at night at times.
    decoy@3: You shouldn't feel pain, just some pressure at night.
검토 B가 본 옛 값:
  en: You won't feel pain, just some pressure at times.
  ko: 통증은 없고, 가끔 눌리는 느낌만 있을 거예요.
  chunks: You won't feel / pain / , just some pressure / at times / .
  goal: 2 · tag: 감각 안내 · icon: faceWorried
  why: You won't feel...로 오지 않을 감각을 먼저 말하고 just some pressure로 올 감각을 알려요. 이 약속은 환자 상태에 따라 달라질 수 있어서 이 문장은 상황을 보고 써요.
  distractorsKo: ['통증은 없고, 가끔 차가운 느낌만 있을 거예요.', '통증은 없고, 계속 눌리는 느낌만 있을 거예요.']
  blank: pressure ← ['warmth', 'tapping', 'buzzing', 'pressure']
  decoy: at night

### 4.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll be right here talking you through it.
  ko: 제가 바로 여기서 계속 말씀드리며 함께할게요.
  chunks: I'll be right here / talking you / through it / .
  goal: 2 · tag: 곁에서 지지 · icon: handshake2
  why: right here는 지금 이 자리에 있다는 뜻으로 곁에 머문다는 약속처럼 들려요. talking you through it은 말로 이끌어 준다는 표현이에요.
  distractorsKo: ['제가 바로 여기서 어깨를 받치며 함께할게요.', '제가 바로 여기서 계속 이야기를 들으며 함께할게요.']
  blank: talking ← ['rushing', 'pushing', 'talking', 'dragging']
  decoy: right behind
    decoy@0: right behind talking you through it.
    decoy@1: I'll be right here right behind through it.
    decoy@2: I'll be right here talking you right behind.

### 4.3 — B와 다른 필드: 없음
지금:
  en: It's normal to feel a little scared right now.
  ko: 지금 조금 무서운 건 정상이에요.
  chunks: It's normal / to feel / a little scared / right now / .
  goal: 1 · tag: 공감 · icon: faceWorried
  why: a little을 넣으면 큰 두려움이 아니라 조금 무서운 정도로 부드럽게 말해져요. right now는 지금 이 순간의 감정이라는 걸 알려 줘요.
  distractorsKo: ['지금 조금 추운 건 정상이에요.', '지금 조금 지치는 건 정상이에요.']
  blank: scared ← ['hungry', 'proud', 'scared', 'tired']
  decoy: this morning
    decoy@0: this morning to feel a little scared right now.
    decoy@1: It's normal this morning a little scared right now.
    decoy@2: It's normal to feel this morning right now.
    decoy@3: It's normal to feel a little scared this morning.

### 4.4 — B와 다른 필드: chunks
지금:
  en: I'll talk you through every step.
  ko: 모든 단계를 말씀드리며 함께할게요.
  chunks: I'll talk you / through / every step / .
  goal: 2 · tag: 곁에서 지지 · icon: handshake2
  why: every step이 모든 단계마다 말해 준다는 범위를 보여 줘요. talk you through는 도와주는 사람이 말로 이끈다는 표현이에요.
  distractorsKo: ['모든 단계를 보여 드리며 함께할게요.', '모든 단계마다 질문을 받으며 함께할게요.']
  blank: step ← ['page', 'step', 'tool', 'light']
  decoy: the monitor
    decoy@0: the monitor through every step.
    decoy@1: I'll talk you the monitor every step.
    decoy@2: I'll talk you through the monitor.
검토 B가 본 옛 값:
  en: I'll talk you through every step.
  ko: 모든 단계를 말씀드리며 함께할게요.
  chunks: I'll talk you / through every / step / .
  goal: 2 · tag: 곁에서 지지 · icon: handshake2
  why: every step이 모든 단계마다 말해 준다는 범위를 보여 줘요. talk you through는 도와주는 사람이 말로 이끈다는 표현이에요.
  distractorsKo: ['모든 단계를 보여 드리며 함께할게요.', '모든 단계마다 질문을 받으며 함께할게요.']
  blank: step ← ['page', 'step', 'tool', 'light']
  decoy: the monitor

### 뉘앙스 4·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-feel
    - w-pressure
    - w-talk
    - w-through
    cue: 'Patient: "I''ve never been awake for surgery before — I''m really nervous about this."'
    scale:
    - I'll tell you what you may feel as we go.
    - You won't feel a thing during the whole case.
    - Nothing at all is going to bother you today.
    answerAt: 0
    why: 깨어 있는 환자에게는 결과를 장담하기보다 느낄 수 있는 것을 알려 주고 곁에서 안내하겠다고 말해요. 눌림이나 불편이 올 수 있어서 '아무것도 못 느낄 거예요'는 지킬 수 없는 약속이에요.
    example: It's normal to feel a little scared right now.
    exKo: 지금 조금 무서운 건 정상이에요.

### 뉘앙스 4·1 context — B와 다름
지금:
    kind: context
    words:
    - w-nervous
    word: nervous
    ko: 긴장되는
    scenes:
    - who: 차트 기록
      icon: board
      en: Pt nervous about being awake; reassured, emotional support given.
      ok: true
    - who: 환자에게
      icon: me
      en: Being nervous is a common anxiety response to neuraxial procedures.
      ok: false
      fix: It's normal to feel nervous being awake for this — I'm right here with you.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She's nervous about being awake, so I'll keep talking her through it.
      ok: true
    why: 뜻은 셋 다 '긴장된다'예요. 차트와 팀 사이에서는 짧게 적고 말하지만, 깨어 있는 환자에게 '신경축 시술에 대한 흔한 불안 반응'처럼 전문어로 말하면 위로가 되지 않아요. 긴장이 정상이라고 쉬운 말로 인정하고 곁에 있다고 말해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-nervous
    word: nervous
    ko: 긴장되는
    scenes:
    - who: 차트 기록
      icon: board
      en: Pt nervous about being awake; reassured, emotional support given.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She's nervous about being awake, so I'll keep talking her through it.
      ok: true
    - who: 환자에게 (차갑게)
      icon: me
      en: You're nervous? Everyone is nervous. Just lie still.
      ok: false
      fix: It's normal to feel nervous being awake for this — I'm right here with you.
    why: 뜻은 셋 다 '긴장된다'예요. 차트와 팀 사이에서는 사실로 짧게 적지만, 환자에게 '다들 긴장해요, 가만히 계세요'라고 하면 감정을 무시당했다고 느껴요. 긴장이 정상이라고 인정하고 곁에 있다고 말해요.

### 뉘앙스 4·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-nervous
    - w-talk
    - w-step
    - w-through
    who: 간호사 → 환자 · 긴장을 말했을 때
    icon: me
    before:
    - ''
    - Try not to be so nervous — it's really not that hard at all.
    - ''
    options:
    - Try not to be so nervous — it's really not that hard at all.
    - You won't feel a single thing, I promise you that.
    - It's normal to feel nervous — I'll talk you through it.
    answer: It's normal to feel nervous — I'll talk you through it.
    notes:
      Try not to be so nervous — it's really not that hard at all.: 긴장하지 말라는 말은 감정을 무시하고, 쉽다는 말은 근거가 없다.
      It's normal to feel nervous — I'll talk you through it.: 긴장을 인정하고 계속 말씀드리겠다는, 간호사가 지킬 수 있는 약속을 한다.
      You won't feel a single thing, I promise you that.: 느낄 것을 장담하는 말이라 눌림이 오면 신뢰가 깨진다.
    why: 깨어 있는 환자에게는 긴장을 인정하고 단계마다 알려 주겠다고 하는 말이 도움이 돼요.
    ko: 긴장되는 게 당연해요, 계속 말씀드리며 함께할게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-nervous
    - w-talk
    - w-step
    - w-through
    who: 간호사 → 환자 · 긴장을 말했을 때
    icon: me
    before:
    - ''
    - Try not to be so nervous — it's really not that hard at all.
    - ''
    options:
    - Try not to be so nervous — it's really not that hard at all.
    - It's normal to feel nervous — I'll talk you through it.
    - You won't feel a single thing, I promise you that.
    answer: It's normal to feel nervous — I'll talk you through it.
    notes:
      Try not to be so nervous — it's really not that hard at all.: 긴장하지 말라는 말은 감정을 무시하고, 쉽다는 말은 근거가 없다.
      It's normal to feel nervous — I'll talk you through it.: 긴장을 인정하고 계속 말씀드리겠다는, 간호사가 지킬 수 있는 약속을 한다.
      You won't feel a single thing, I promise you that.: 느낄 것을 장담하는 말이라 눌림이 오면 신뢰가 깨진다.
    why: 깨어 있는 환자에게는 긴장을 인정하고 단계마다 알려 주겠다고 하는 말이 도움이 돼요.
    ko: 긴장되는 게 당연해요, 단계마다 말씀드릴게요

### order 4 — B와 같음
지금:
  ko 환자 안심 소통 4문장 순서 · why 감정을 인정하고, 올 감각을 알리고, 그때그때 말씀드리겠다고 한 뒤, 그렇게 하는 동안 곁에 있겠다고 이어 가는 순서예요.
  - It's normal to feel nervous being awake for this. | 이걸 위해 깨어 있으면서 긴장되는 건 정상이에요 | 공감
  - You may feel some pressure at times. | 가끔 눌리는 느낌이 있을 수 있어요 | 안내
  - I'll talk you through each of those as it happens. | 그 하나하나를 그때그때 말씀드릴게요 | 안내
  - While I do that, I'll stay right here with you. | 그렇게 하는 동안 바로 곁에 있을게요 | 곁에 있기

## 5. 국소마취제 확인 — seed 바뀜, 전부 실음
- persona: Dr. Julia Novak (마취과 의사) · mood neutral · 원칙적이고 정확함 · 확인을 청하고 함께 읽는다 · role colleague
- tagline: Here's the local for the spinal — can you check it with me?
- brief: 국소마취제 종류와 용량을 팀과 확인하세요.
- goals: ['국소마취제 종류·농도·용량을 이중 확인한다', '유효기간을 함께 점검한다']
- keyPhrases: ['Can we confirm the drug, concentration, and dose?', "Bupivacaine 0.5 percent — is that what's drawn up?", "Let's double-check the expiration together."]
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 마취과 의사 · neutral · 원칙적이고 정확함 · 항목을 소리내어 확인한다
  - 옛 tagline: Let's confirm the local — bupivacaine 0.5 percent, right dose and expiration?

### 5.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Can we confirm the drug, concentration, and dose?
  ko: 약물과 농도, 용량을 확인할까요?
  chunks: Can we confirm / the drug / , concentration, and dose / ?
  goal: 1 · tag: 확인 요청 · icon: pill
  why: Can we...?로 함께 확인하자고 묻는 형태라 동료에게 부담이 적어요. 약물, 농도, 용량을 한 번에 나열해서 확인할 항목을 빠뜨리지 않게 해요.
  distractorsKo: ['약물과 농도, 용량을 적어 둘까요?', '약물과 농도, 용량이 적힌 라벨을 볼까요?']
  blank: dose ← ['dose', 'color', 'shape', 'size']
  decoy: the gauze
    decoy@0: the gauze the drug, concentration, and dose?
    decoy@1: Can we confirm the gauze, concentration, and dose?
    decoy@2: Can we confirm the drug the gauze?

### 5.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Bupivacaine 0.5 percent — is that what's drawn up?
  ko: 부피바카인 0.5퍼센트 — 준비된 게 맞나요?
  chunks: Bupivacaine 0.5 percent / — is that / what's drawn up / ?
  goal: 1 · tag: 확인 질문 · icon: pill
  why: 숫자와 이름을 먼저 대고 is that what's drawn up?으로 맞는지 묻는 방식이에요. 준비된 것을 소리 내어 읽으면 확인이 분명해져요.
  distractorsKo: ['부피바카인 0.5퍼센트 — 라벨이 맞나요?', '부피바카인 0.5퍼센트 — 처방에 적힌 게 맞나요?']
  blank: drawn ← ['mixed', 'poured', 'picked', 'drawn']
  decoy: what's cleaned up
    decoy@0: what's cleaned up — is that what's drawn up?
    decoy@1: Bupivacaine 0.5 percent what's cleaned up what's drawn up?
    decoy@2: Bupivacaine 0.5 percent — is that what's cleaned up?
검토 B가 본 옛 값:
  en: Bupivacaine 0.5 percent — is that what's drawn up?
  ko: 부피바카인 0.5퍼센트 — 준비된 게 맞나요?
  chunks: Bupivacaine 0.5 percent / — is that / what's drawn / up / ?
  goal: 1 · tag: 확인 질문 · icon: pill
  why: 숫자와 이름을 먼저 대고 is that what's drawn up?으로 맞는지 묻는 방식이에요. 준비된 것을 소리 내어 읽으면 확인이 분명해져요.
  distractorsKo: ['부피바카인 0.5퍼센트 — 라벨이 맞나요?', '부피바카인 0.5퍼센트 — 처방에 적힌 게 맞나요?']
  blank: drawn ← ['mixed', 'poured', 'picked', 'drawn']
  decoy: what's labeled

### 5.2 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Let's double-check the expiration together.
  ko: 유효기간을 함께 다시 확인합시다.
  chunks: Let's double-check / the expiration / together / .
  goal: 2 · tag: 함께 확인 · icon: pill
  why: Let's double-check는 한 번 확인한 것을 다시 한 번 보자는 제안이에요. together가 혼자가 아니라 함께 본다는 뜻이에요.
  distractorsKo: ['유효기간을 라벨에서 찾읍시다.', '유효기간을 함께 기록합시다.']
  blank: together ← ['topically', 'distally', 'bilaterally', 'together']
  decoy: out loud
    decoy@0: out loud the expiration together.
    decoy@1: Let's double-check out loud together.
    decoy@2: Let's double-check the expiration out loud.
검토 B가 본 옛 값:
  en: Let's double-check the expiration together.
  ko: 유효기간을 함께 다시 확인합시다.
  chunks: Let's double-check / the expiration / together / .
  goal: 2 · tag: 함께 확인 · icon: pill
  why: Let's double-check는 한 번 확인한 것을 다시 한 번 보자는 제안이에요. together가 혼자가 아니라 함께 본다는 뜻이에요.
  distractorsKo: ['유효기간을 라벨에서 찾읍시다.', '유효기간을 함께 기록합시다.']
  blank: together ← ['musically', 'sideways', 'upstairs', 'together']
  decoy: out loud

### 5.3 — B와 다른 필드: chunks, blank
지금:
  en: The dose and concentration match what's ordered.
  ko: 용량과 농도가 처방과 일치해요.
  chunks: The dose and concentration / match / what's ordered / .
  goal: 1 · tag: 확인 보고 · icon: check
  why: match what's ordered는 처방과 맞는지 비교한 결과를 전하는 틀이에요. 용량과 농도를 같이 말해 확인한 항목을 분명히 해요.
  distractorsKo: ['용량과 농도를 처방과 맞춰 봐요.', '용량과 농도가 처방과 거의 일치해요.']
  blank: ordered ← ['bandaged', 'intubated', 'ordered', 'reclined']
  decoy: what's outside
    decoy@0: what's outside match what's ordered.
    decoy@1: The dose and concentration what's outside what's ordered.
    decoy@2: The dose and concentration match what's outside.
검토 B가 본 옛 값:
  en: The dose and concentration match what's ordered.
  ko: 용량과 농도가 처방과 일치해요.
  chunks: The dose / and concentration match / what's ordered / .
  goal: 1 · tag: 확인 보고 · icon: check
  why: match what's ordered는 처방과 맞는지 비교한 결과를 전하는 틀이에요. 용량과 농도를 같이 말해 확인한 항목을 분명히 해요.
  distractorsKo: ['용량과 농도를 처방과 맞춰 봐요.', '용량과 농도가 처방과 거의 일치해요.']
  blank: ordered ← ['borrowed', 'painted', 'ordered', 'folded']
  decoy: what's outside

### 5.4 — B와 다른 필드: chunks
지금:
  en: Let's confirm the expiration date before we draw it up.
  ko: 준비하기 전에 유효기간을 확인합시다.
  chunks: Let's confirm / the expiration date / before / we draw it up / .
  goal: 2 · tag: 함께 확인 · icon: pill
  why: before we draw it up으로 확인할 때를 준비 전으로 못 박아요. Let's confirm은 같이 하자는 청유라 동료 사이에 어울려요.
  distractorsKo: ['유효기간이 적힌 앰풀을 듭시다.', '준비하기 전에 유효기간을 두 번 확인합시다.']
  blank: draw ← ['mix', 'draw', 'tidy', 'shake']
  decoy: before we label
    decoy@0: before we label the expiration date before we draw it up.
    decoy@1: Let's confirm before we label before we draw it up.
    decoy@2: Let's confirm the expiration date before we label we draw it up.
    decoy@3: Let's confirm the expiration date before before we label.
검토 B가 본 옛 값:
  en: Let's confirm the expiration date before we draw it up.
  ko: 준비하기 전에 유효기간을 확인합시다.
  chunks: Let's confirm / the expiration date / before we draw / it up / .
  goal: 2 · tag: 함께 확인 · icon: pill
  why: before we draw it up으로 확인할 때를 준비 전으로 못 박아요. Let's confirm은 같이 하자는 청유라 동료 사이에 어울려요.
  distractorsKo: ['유효기간이 적힌 앰풀을 듭시다.', '준비하기 전에 유효기간을 두 번 확인합시다.']
  blank: draw ← ['mix', 'draw', 'tidy', 'shake']
  decoy: before we label

### 뉘앙스 5·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-confirm
    - w-together
    - w-match
    - w-order
    cue: 'Anesthesiologist: "The local is drawn up." You are the second person for the drug check.'
    scale:
    - I'll trust that it's right and stay out of the way.
    - It looks right from here, so go ahead.
    - Let's read the label together and match it to the order.
    answerAt: 2
    why: 약 확인은 한 사람을 믿고 넘어가거나 멀리서 훑어보는 게 아니라, 두 사람이 라벨을 함께 읽고 처방과 맞춰 보는 이중 확인이에요. 정확한 절차는 기관 정책을 따라요.
    example: Let's double-check the expiration together.
    exKo: 유효기간을 함께 다시 확인합시다.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-confirm
    - w-together
    - w-match
    - w-order
    cue: 'Anesthesiologist: "The local is drawn up." You are the second person for the drug check.'
    scale:
    - I'll trust that it's right and stay out of the way.
    - Let's read the label together and match it to the order.
    - I'll check the label by myself while you set up the tray.
    answerAt: 1
    why: 약 확인은 한 사람을 믿고 넘어가거나 혼자 하는 게 아니라, 두 사람이 라벨을 함께 읽고 처방과 맞춰 보는 이중 확인이에요. 정확한 절차는 기관 정책을 따라요.
    example: Let's double-check the expiration together.
    exKo: 유효기간을 함께 다시 확인합시다.

### 뉘앙스 5·1 context — B와 다름
지금:
    kind: context
    words:
    - w-confirm
    word: confirm
    ko: 확인하다
    scenes:
    - who: 환자에게
      icon: me
      en: We confirm the local anesthetic concentration against the order.
      ok: false
      fix: We always confirm your medicine with a second person.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: Can we confirm the drug, concentration, and expiration together?
      ok: true
    - who: 차트 기록
      icon: board
      en: Drug, concentration, and expiration confirmed with a second person.
      ok: true
    why: 뜻은 셋 다 '확인하다'예요. 마취과 의사와는 항목을 짧게 맞추고 차트에는 결과를 적지만, 환자에게 '국소마취제 농도를 처방과 대조 확인한다'고 하면 무슨 말인지 몰라요. 두 사람이 약을 확인한다고 쉽게 말해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-confirm
    word: confirm
    ko: 확인하다
    scenes:
    - who: 간호사 → 마취과 의사 (가르치듯)
      icon: speech
      en: Let me explain what we confirm and why it matters, okay?
      ok: false
      fix: Can we confirm the drug, concentration, and expiration together?
    - who: 환자에게
      icon: me
      en: We always confirm the medicine with a second person before we start.
      ok: true
    - who: 차트 기록
      icon: board
      en: Drug, concentration, and expiration confirmed with a second person.
      ok: true
    why: 뜻은 셋 다 '확인하다'예요. 환자에게는 풀어 말하고 차트에는 짧게 적지만, 시술 직전 마취과 의사에게 '왜 중요한지 단계별로 설명할게요'라고 하면 가르치는 말투라 어색해요. 같은 일을 하는 동료에게는 짧게 함께 확인하자고 해요.

### 뉘앙스 5·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-draw
    - w-expiration
    - w-together
    who: 간호사 → 마취과 의사 · 약을 준비하기 전
    icon: speech
    before:
    - ''
    - I'll check the expiration date later, after you draw it up.
    - ''
    options:
    - Great, I trust it's right, so let's get started.
    - Let's read the label together before we draw it up.
    - I'll check the expiration date later, after you draw it up.
    answer: Let's read the label together before we draw it up.
    notes:
      Great, I trust it's right, so let's get started.: 확인 없이 믿고 넘어가면 이중 확인이 없어진다.
      I'll check the expiration date later, after you draw it up.: 유효기간은 약을 준비하기 전에 확인해야 해서 순서가 틀리다.
      Let's read the label together before we draw it up.: 약을 준비하기 전에 라벨을 함께 읽어 이중 확인의 순서를 지킨다.
    why: 약은 준비하기 전에 두 사람이 함께 확인해요. 나중에 하는 확인은 이중 확인이 되지 못해요.
    ko: 약을 준비하기 전에 라벨을 함께 읽읍시다
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-draw
    - w-expiration
    - w-together
    who: 간호사 → 마취과 의사 · 약을 준비하기 전
    icon: speech
    before:
    - ''
    - I'll check the expiration date later, after you draw it up.
    - ''
    options:
    - Great, I trust it's right, so let's get started.
    - I'll check the expiration date later, after you draw it up.
    - Let's read the label together before we draw it up.
    answer: Let's read the label together before we draw it up.
    notes:
      Great, I trust it's right, so let's get started.: 확인 없이 믿고 넘어가면 이중 확인이 없어진다.
      I'll check the expiration date later, after you draw it up.: 유효기간은 약을 준비하기 전에 확인해야 해서 순서가 틀리다.
      Let's read the label together before we draw it up.: 약을 준비하기 전에 라벨을 함께 읽어 이중 확인의 순서를 지킨다.
    why: 약은 준비하기 전에 두 사람이 함께 확인해요. 나중에 하는 확인은 이중 확인이 되지 못해요.
    ko: 약을 준비하기 전에 라벨을 함께 읽읍시다

### order 5 — B와 같음
지금:
  ko 국소마취제 확인 4문장 순서 · why 무엇을 확인할지 묻고, 준비된 약을 소리 내어 읽고, 유효기간을 함께 보고, 처방과 맞는지 알리는 순서예요.
  - Can we confirm the drug, concentration, and dose? | 약물과 농도, 용량을 확인할까요 | 제안
  - Bupivacaine 0.5 percent — is that what's drawn up? | 부피바카인 0.5퍼센트 — 준비된 게 맞나요 | 약 읽기
  - For that bupivacaine, let's double-check the expiration together. | 그 부피바카인의 유효기간을 함께 다시 확인합시다 | 유효기간
  - Good — with the expiration fine, it all matches what's ordered. | 좋아요 — 유효기간도 괜찮고 전부 처방과 일치해요 | 일치

## 6. 블록 레벨 상승 감시 — seed 바뀜, 전부 실음
- persona: Gary Lambert (57y / Male) · mood anxious · 변화에 예민함 · 증상을 즉시 알린다 · role patient
- tagline: My chest feels a little tight — is that supposed to happen?
- brief: 블록 레벨이 상승하는지 감시하고 환자를 사정하세요.
- goals: ['블록 레벨 상승 징후를 감시한다', '호흡 변화를 사정하고 팀에 보고한다']
- keyPhrases: ['Tell me if the numbness is moving up your chest.', 'Take a slow, easy breath for me — how does that feel?', "I'm letting anesthesia know right away."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 57y / Male · anxious · 변화에 예민함 · 증상을 즉시 알린다
  - 옛 tagline: My chest feels a little tight now, and the numbness seems to be creeping up.

### 6.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Tell me if the numbness is moving up your chest.
  ko: 감각 없는 느낌이 가슴 쪽으로 올라오면 말씀해 주세요.
  chunks: Tell me / if the numbness / is moving up / your chest / .
  goal: 1 · tag: 이상 알림 요청 · icon: bell
  why: Tell me if로 환자가 알려 줄 때를 정해 줘요. numbness is moving up처럼 방향까지 말해야 환자가 무엇을 느껴야 알릴지 알 수 있어요.
  distractorsKo: ['감각 없는 느낌이 배꼽 위로 올라오면 말씀해 주세요.', '감각 없는 느낌이 가슴 쪽으로 올라오면 고개를 끄덕여 주세요.']
  blank: numbness ← ['numbness', 'traffic', 'music', 'laughter']
  decoy: your spine
    decoy@0: your spine if the numbness is moving up your chest.
    decoy@1: Tell me your spine is moving up your chest.
    decoy@2: Tell me if the numbness your spine your chest.
    decoy@3: Tell me if the numbness is moving up your spine.

### 6.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Take a slow, easy breath for me — how does that feel?
  ko: 천천히 편하게 숨을 쉬어 보세요 — 어떤 느낌이세요?
  chunks: Take / a slow, easy breath / for me / — how does that feel / ?
  goal: 2 · tag: 호흡 확인 · icon: stetho
  why: Take a slow, easy breath for me처럼 for me를 붙이면 지시가 부탁처럼 들려요. how does that feel?로 환자가 느낀 점을 바로 물어요.
  distractorsKo: ['천천히 편하게 숨을 쉬어 보세요 — 말하기 편하세요?', '천천히 편하게 숨을 쉬어 보세요 — 같이 세어 드릴게요.']
  blank: breath ← ['breath', 'stretch', 'rest', 'step']
  decoy: a quick look
    decoy@0: a quick look a slow, easy breath for me — how does that feel?
    decoy@1: Take a quick look for me — how does that feel?
    decoy@2: Take a slow, easy breath a quick look — how does that feel?
    decoy@3: Take a slow, easy breath for me a quick look?
검토 B가 본 옛 값:
  en: Take a slow, easy breath for me — how does that feel?
  ko: 천천히 편하게 숨을 쉬어 보세요 — 어떤 느낌이세요?
  chunks: Take a slow, easy breath / for me / — how does that / feel / ?
  goal: 2 · tag: 호흡 확인 · icon: stetho
  why: Take a slow, easy breath for me처럼 for me를 붙이면 지시가 부탁처럼 들려요. how does that feel?로 환자가 느낀 점을 바로 물어요.
  distractorsKo: ['천천히 편하게 숨을 쉬어 보세요 — 말하기 편하세요?', '천천히 편하게 숨을 쉬어 보세요 — 같이 세어 드릴게요.']
  blank: breath ← ['breath', 'stretch', 'rest', 'step']
  decoy: a quick look

### 6.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm letting anesthesia know right away.
  ko: 마취과에 바로 알리고 있어요.
  chunks: I'm letting / anesthesia know / right away / .
  goal: 2 · tag: 알림 보고 · icon: siren
  why: 진행형 I'm letting과 right away를 함께 써서 지금 바로 하고 있다는 뜻을 전해요. 환자에게 알리는 일을 숨기지 않고 말하는 방식이에요.
  distractorsKo: ['모니터는 호흡 수도 보여 줘요.', '지금 느낌을 잘 듣고 있어요.']
  blank: anesthesia ← ['pharmacy', 'radiology', 'laboratory', 'anesthesia']
  decoy: the pillow
    decoy@0: the pillow anesthesia know right away.
    decoy@1: I'm letting the pillow right away.
    decoy@2: I'm letting anesthesia know the pillow.

### 6.3 — B와 다른 필드: 없음
지금:
  en: Let me know the moment it feels different.
  ko: 느낌이 달라지는 순간 바로 알려 주세요.
  chunks: Let me know / the moment / it feels different / .
  goal: 1 · tag: 이상 알림 요청 · icon: bell
  why: the moment는 바로 그 순간이라는 뜻으로 즉시 알려 달라는 말이에요. 느낌이 달라지는 시점이 중요한 장면에서 쓰기 좋아요.
  distractorsKo: ['느낌이 달라지는 곳을 손으로 짚어 주세요.', '느낌이 달라지는지 함께 지켜봐요.']
  blank: feels ← ['looks', 'sounds', 'feels', 'smells']
  decoy: for a while
    decoy@0: for a while the moment it feels different.
    decoy@1: Let me know for a while it feels different.
    decoy@2: Let me know the moment for a while.

### 6.4 — B와 다른 필드: 없음
지금:
  en: I'll check your breathing and tell the team.
  ko: 호흡을 확인하고 팀에 알릴게요.
  chunks: I'll check / your breathing / and tell the team / .
  goal: 2 · tag: 확인 보고 · icon: stetho
  why: I'll check와 and tell the team을 한 문장으로 이어 확인한 뒤 알린다는 순서를 보여 줘요. 환자에게는 무엇을 할지와 누구에게 알릴지를 함께 말하게 돼요.
  distractorsKo: ['호흡과 맥박을 확인하고 팀에 알릴게요.', '숨소리를 듣고 팀에 알릴게요.']
  blank: breathing ← ['hearing', 'breathing', 'vision', 'mood']
  decoy: your gown
    decoy@0: your gown your breathing and tell the team.
    decoy@1: I'll check your gown and tell the team.
    decoy@2: I'll check your breathing your gown.

### 뉘앙스 6·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-numbness
    - w-chest
    - w-breath
    - w-team
    cue: 'Patient: "My chest feels tight, and the numbness is moving up."'
    scale:
    - Let me know again if it keeps getting worse, okay?
    - Take a slow breath and let's see if it settles down a bit.
    - I'm telling the anesthesiologist now — breathe slowly.
    answerAt: 2
    why: 가슴 답답함과 감각이 올라오는 느낌은 블록 레벨이 오르는 신호일 수 있어서 기다리며 지켜볼 일이 아니에요. 간호사는 호흡을 살피며 바로 마취과 의사에게 알리고, 레벨 판단과 처치는 마취과가 해요.
    example: I'll check your breathing and tell the team.
    exKo: 호흡을 확인하고 팀에 알릴게요.

### 뉘앙스 6·1 context — B와 다름
지금:
    kind: context
    words:
    - w-breath
    word: breath
    ko: 숨
    scenes:
    - who: 환자에게
      icon: me
      en: Take a slow breath for me and tell me how that feels.
      ok: true
    - who: 환자에게
      icon: me
      en: Describe your inspiratory breath effort and thoracic restriction.
      ok: false
      fix: Let's try a slow, easy breath together — tell me how it feels.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: He says his chest feels tight, and his breath looks shallow to me.
      ok: true
    why: 뜻은 셋 다 '숨'이에요. 마취과 의사에게는 본 것을 짧게 전해도 되지만, 가슴이 답답한 환자에게 '흡기 노력, 흉곽 제한을 설명하세요'라고 하면 무슨 말인지 몰라 더 불안해요. 쉬운 말로 숨을 쉬어 보게 하고 어떤지 물어요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-breath
    word: breath
    ko: 숨
    scenes:
    - who: 환자에게
      icon: me
      en: Take a slow breath for me and tell me how that feels.
      ok: true
    - who: 같은 환자에게 (전문어)
      icon: me
      en: Describe your inspiratory breath effort and thoracic restriction.
      ok: false
      fix: Let's try a slow, easy breath together — tell me how it feels.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She says her chest feels tight, and her breath looks shallow to me.
      ok: true
    why: 뜻은 셋 다 '숨'이에요. 마취과 의사에게는 본 것을 짧게 전해도 되지만, 가슴이 답답한 환자에게 '흡기 노력, 흉곽 제한을 설명하세요'라고 하면 무슨 말인지 몰라 더 불안해요. 쉬운 말로 숨을 쉬어 보게 하고 어떤지 물어요.

### 뉘앙스 6·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-check
    - w-breath
    - w-tell
    - w-team
    who: 간호사 → 환자 · 가슴 답답함을 말했을 때
    icon: me
    before:
    - ''
    - That's perfectly normal after a spinal, so don't worry about it.
    - ''
    options:
    - I'm checking your breathing and telling the anesthesiologist now.
    - That's perfectly normal after a spinal, so don't worry about it.
    - Try to relax now, and I'll come back to check on you in a minute.
    answer: I'm checking your breathing and telling the anesthesiologist now.
    notes:
      I'm checking your breathing and telling the anesthesiologist now.: 환자 곁에서 호흡을 살피며 바로 마취과 의사에게 알린다.
      That's perfectly normal after a spinal, so don't worry about it.: 확인하기 전에 정상이라고 안심시키면 레벨 상승 신호를 놓친다.
      Try to relax now, and I'll come back to check on you in a minute.: 증상을 말한 환자 곁을 떠나고 시간을 약속한다.
    why: 가슴 답답함 같은 증상을 말하면 안심시키기 전에 사정하고 바로 알려요.
    ko: 호흡을 확인하고 지금 마취과 의사에게 알릴게요

### order 6 — B와 같음
지금:
  ko 블록 레벨 상승 감시 4문장 순서 · why 먼저 숨 쉬는 느낌을 묻고, 그 느낌을 바로 마취과에 알리고, 알리는 동안 느낌이 달라지면 바로 말해 달라고 한 뒤, 그럴 수 있게 곁에 있겠다고 하는 순서예요.
  - First, take a slow, easy breath for me — how does that feel? | 먼저 천천히 편하게 숨을 쉬어 보세요 — 어떤 느낌이세요 | 호흡 확인
  - Thank you — I'm letting anesthesia know about that right away. | 고마워요 — 그 느낌을 바로 마취과에 알리고 있어요 | 알리기
  - While I let them know, tell me the moment that feeling changes. | 제가 알리는 동안 그 느낌이 달라지는 순간 바로 알려 주세요 | 다시 확인
  - I'll stay right beside you so you can. | 그러실 수 있게 바로 곁에 있을게요 | 곁에 있기

## 7. 교감차단 저혈압·서맥 — seed 바뀜, 전부 실음
- persona: Dr. Paul Vega (마취과 의사) · mood neutral · 침착하고 빠름 · 약물을 지시한다 · role colleague
- tagline: We're laying her back now — tell me how her numbers look.
- brief: 교감신경 차단에 따른 저혈압과 서맥에 대응하세요.
- goals: ['교감차단성 저혈압·서맥을 인지한다', '수액과 승압제·atropine를 준비해 대응한다']
- keyPhrases: ['Her pressure and heart rate are both falling.', 'Do you want fluids, and should I have ephedrine ready?', "I'll grab atropine in case the rate keeps dropping."]
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 마취과 의사 · neutral · 침착하고 빠름 · 약물을 지시한다
  - 옛 tagline: Her pressure and heart rate are both dropping — classic sympathetic block; let's treat it.
  - 옛 keyPhrases: ['Her pressure and heart rate are both falling.', "Let's give fluids and have ephedrine ready.", "I'll grab atropine in case the rate keeps dropping."]

### 7.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Her pressure and heart rate are both falling.
  ko: 혈압과 심박수가 둘 다 떨어지고 있어요.
  chunks: Her pressure / and heart rate / are both falling / .
  goal: 1 · tag: 상태 보고 · icon: chartup
  why: Her pressure and heart rate처럼 두 수치를 이름으로 나란히 말하고 are both falling으로 방향을 이어요. 간결하게 항목과 변화를 함께 알리는 보고 틀이에요.
  distractorsKo: ['혈압과 심박수가 둘 다 빠르게 떨어지고 있어요.', '혈압이 떨어지고 맥도 고르지 않아요.']
  blank: pressure ← ['glucose', 'pressure', 'sodium', 'hemoglobin']
  decoy: are both alarming
    decoy@0: are both alarming and heart rate are both falling.
    decoy@1: Her pressure are both alarming are both falling.
    decoy@2: Her pressure and heart rate are both alarming.

### 7.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Do you want fluids, and should I have ephedrine ready?
  ko: 수액을 쓸까요, 에페드린도 준비해 둘까요?
  chunks: Do you want / fluids / , and should I / have ephedrine ready / ?
  goal: 2 · tag: 대응 질문 · icon: pill
  why: Do you want fluids로 쓸지를 묻고 should I have ephedrine ready로 내가 준비할 일을 물어요. 수액과 약을 쓸지는 마취과가 정해요.
  distractorsKo: ['수액 속도를 올릴까요, 에페드린도 준비해 둘까요?', '수액을 쓸까요, 에페드린 라벨도 읽을까요?']
  blank: ready ← ['ready', 'draped', 'stapled', 'scrubbed']
  decoy: have ephedrine folded
    decoy@0: have ephedrine folded fluids, and should I have ephedrine ready?
    decoy@1: Do you want have ephedrine folded, and should I have ephedrine ready?
    decoy@2: Do you want fluids have ephedrine folded have ephedrine ready?
    decoy@3: Do you want fluids, and should I have ephedrine folded?
검토 B가 본 옛 값:
  en: Let's give fluids and have ephedrine ready.
  ko: 수액을 주고 에페드린을 준비해 둡시다.
  chunks: Let's give fluids / and have / ephedrine ready / .
  goal: 2 · tag: 대응 제안 · icon: pill
  why: Let's로 함께 하자고 제안하면서 give와 have ready로 지금 할 일과 준비할 일을 나눠요. 약을 쓸지 정하는 일은 마취과의 판단을 따라요.
  distractorsKo: ['수액을 주기 전에 라인이 열려 있는지 봅시다.', '수액을 주고 에페드린 라벨을 읽읍시다.']
  blank: fluids ← ['fluids', 'blankets', 'towels', 'pillows']
  decoy: and label

### 7.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll grab atropine in case the rate keeps dropping.
  ko: 맥박수가 계속 떨어지면 대비해 아트로핀을 챙길게요.
  chunks: I'll grab atropine / in case / the rate keeps / dropping / .
  goal: 2 · tag: 대비 보고 · icon: pill
  why: in case 뒤에 걱정되는 상황을 붙이면 미리 준비하는 이유가 돼요. I'll grab은 짧고 바로 움직이겠다는 해요체 구어예요.
  distractorsKo: ['아트로핀을 챙겨 오면 바로 손에 건네 드릴게요.', '맥박수는 모니터 오른쪽 아래 숫자로 나와요.']
  blank: grab ← ['hide', 'label', 'mark', 'grab']
  decoy: since the rate keeps
    decoy@0: since the rate keeps in case the rate keeps dropping.
    decoy@1: I'll grab atropine since the rate keeps the rate keeps dropping.
    decoy@2: I'll grab atropine in case since the rate keeps dropping.
    decoy@3: I'll grab atropine in case the rate keeps since the rate keeps.

### 7.3 — B와 다른 필드: 없음
지금:
  en: Both her pressure and rate keep falling.
  ko: 혈압과 맥박수가 둘 다 계속 떨어지고 있어요.
  chunks: Both her pressure / and rate / keep falling / .
  goal: 1 · tag: 상태 보고 · icon: chartup
  why: Both를 문장 앞에 두면 두 수치가 함께 변한다는 점이 먼저 들려요. keep falling은 한 번이 아니라 계속된다는 뜻이에요.
  distractorsKo: ['혈압과 맥박수가 둘 다 점점 빨리 떨어지고 있어요.', '혈압과 맥박수가 둘 다 많이 떨어졌어요.']
  blank: pressure ← ['calcium', 'sodium', 'pressure', 'potassium']
  decoy: keep alarming
    decoy@0: keep alarming and rate keep falling.
    decoy@1: Both her pressure keep alarming keep falling.
    decoy@2: Both her pressure and rate keep alarming.

### 7.4 — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: I'm keeping fluids and ephedrine ready for you.
  ko: 수액과 에페드린을 준비해 두고 있어요.
  chunks: I'm keeping / fluids and ephedrine / ready / for you / .
  goal: 2 · tag: 준비 보고 · icon: pill
  why: keeping ... ready는 약을 쓰자는 말이 아니라 준비해 둔 상태를 알리는 말이에요. 쓸지는 마취과가 정해요.
  distractorsKo: ['수액과 에페드린 용량을 읽고 있어요.', '수액과 에페드린이 어디 있는지 알려 드릴게요.']
  blank: keeping ← ['clamping', 'tying', 'keeping', 'clipping']
  decoy: for the chart
    decoy@0: for the chart fluids and ephedrine ready for you.
    decoy@1: I'm keeping for the chart ready for you.
    decoy@2: I'm keeping fluids and ephedrine for the chart for you.
    decoy@3: I'm keeping fluids and ephedrine ready for the chart.
검토 B가 본 옛 값:
  en: I'm giving fluids now and keeping ephedrine ready.
  ko: 지금 수액을 주면서 에페드린도 준비해 두고 있어요.
  chunks: I'm giving fluids / now and / keeping ephedrine ready / .
  goal: 2 · tag: 진행 보고 · icon: siren
  why: I'm giving과 keeping으로 지금 하고 있는 일 둘을 and로 이어 말해요. now가 들어가 있어서 아직 끝나지 않은 일이라는 게 전해져요.
  distractorsKo: ['지금 수액을 주면서 에페드린 용량을 읽고 있어요.', '지금 수액을 주면서 라인이 잘 들어가는지 보고 있어요.']
  blank: giving ← ['taking', 'losing', 'giving', 'wasting']
  decoy: the pump ready

### 뉘앙스 7·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-pressure
    - w-heart
    - w-rate
    - w-fall
    cue: You are at the bedside and the anesthesiologist is at the head of the bed. You see her numbers drop.
    scale:
    - I'm seeing her pressure and heart rate drop.
    - I think we should go ahead and give her ephedrine.
    - Give her ephedrine now, she's crashing on us.
    answerAt: 0
    why: 이 장면의 상대는 투약을 결정하는 마취과 의사라서 간호사는 본 수치를 먼저 보고해요. '투여해야 해요', '투여하세요'는 처치 결정을 대신하는 말이에요. 약이 필요하다고 하면 쓸 수 있게 준비해 두었다고 알려요.
    example: I'll grab atropine in case the rate keeps dropping.
    exKo: 맥박수가 계속 떨어지면 대비해 아트로핀을 챙길게요.

### 뉘앙스 7·1 context — B와 다름
지금:
    kind: context
    words:
    - w-ready
    word: ready
    ko: 준비된
    scenes:
    - who: 간호사 → 마취과 의사
      icon: speech
      en: I have fluids and ephedrine ready if you want them, and I'm right here.
      ok: true
    - who: 차트 기록
      icon: board
      en: Fluids and ephedrine kept ready at the bedside for the anesthesia team.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: Don't worry, we'll get everything ready for you.
      ok: false
      fix: Fluids and ephedrine are ready — tell me what else you need.
    why: 뜻은 셋 다 '준비돼 있다'예요. 위기 순간 마취과 의사에게는 무엇이 준비됐는지 짧고 분명하게 말해야 해요. '걱정 마세요, 다 준비해 드릴게요'는 환자를 달래는 말투라 동료에게는 맞지 않고, 무엇이 준비됐는지도 알려 주지 않아요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-ready
    word: ready
    ko: 준비된
    scenes:
    - who: 간호사 → 마취과 의사
      icon: speech
      en: I have fluids and ephedrine ready if you want them, and I'm right here.
      ok: true
    - who: 차트 기록
      icon: board
      en: Fluids and ephedrine kept ready at the bedside for the anesthesia team.
      ok: true
    - who: 간호사 → 마취과 의사 (달래듯)
      icon: speech
      en: Don't worry, we'll get everything ready for you, okay? Just relax.
      ok: false
      fix: Fluids and ephedrine are ready — tell me what else you need.
    why: 뜻은 셋 다 '준비돼 있다'예요. 위기 순간 마취과 의사에게는 무엇이 준비됐는지 짧고 분명하게 말해야 해요. '걱정 마세요, 편하게 계세요'는 환자를 달래는 말투라 동료에게는 맞지 않고, 무엇이 준비됐는지도 알려 주지 않아요.

### 뉘앙스 7·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-fluid
    - w-ephedrine
    - w-ready
    who: 간호사 → 마취과 의사 · 저혈압을 보고한 뒤
    icon: speech
    before:
    - ''
    - We should go ahead and give her some ephedrine.
    - ''
    options:
    - We should go ahead and give her some ephedrine.
    - Fluids and ephedrine are ready if you want them.
    - I'll give her ephedrine now so you don't have to.
    answer: Fluids and ephedrine are ready if you want them.
    notes:
      We should go ahead and give her some ephedrine.: 약을 쓰자는 말은 투약 결정을 간호사가 내리는 것처럼 들린다.
      Fluids and ephedrine are ready if you want them.: 준비 상태를 알리고 쓸지는 마취과 의사가 정하게 둔다.
      I'll give her ephedrine now so you don't have to.: 지시 없이 승압제를 직접 투여하겠다는 말이라 마취과의 결정을 건너뛴다.
    why: 승압제를 쓸지 정하는 건 마취과 의사예요. 간호사는 준비해 두고 필요할 때 바로 쓸 수 있다고 알려요.
    ko: 수액과 에페드린은 필요하실 때 바로 쓸 수 있게 준비돼 있어요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-fluid
    - w-ephedrine
    - w-ready
    - w-give
    who: 간호사 → 마취과 의사 · 저혈압을 보고한 뒤
    icon: speech
    before:
    - ''
    - We should go ahead and give her some ephedrine.
    - ''
    options:
    - We should go ahead and give her some ephedrine.
    - Fluids and ephedrine are ready if you want them.
    - I'll give her ephedrine now so you don't have to.
    answer: Fluids and ephedrine are ready if you want them.
    notes:
      We should go ahead and give her some ephedrine.: 약을 쓰자는 말은 투약 결정을 간호사가 내리는 것처럼 들린다.
      Fluids and ephedrine are ready if you want them.: 준비 상태를 알리고 쓸지는 마취과 의사가 정하게 둔다.
      I'll give her ephedrine now so you don't have to.: 지시 없이 승압제를 직접 투여하겠다는 말이라 마취과의 결정을 건너뛴다.
    why: 승압제를 쓸지 정하는 건 마취과 의사예요. 간호사는 준비해 두고 필요할 때 바로 쓸 수 있다고 알려요.
    ko: 수액과 에페드린은 필요하실 때 바로 쓸 수 있게 준비돼 있어요

### order 7 — B와 다름
지금:
  ko 교감차단 저혈압·서맥 4문장 순서 · why 수치 변화를 보고하고, 수액과 약을 쓸지 묻고, 에페드린에 더해 아트로핀을 챙기겠다고 한 뒤, 두 약을 준비해 둔 채 수치 변화를 알리겠다고 말하는 순서예요.
  - Her pressure and heart rate are both falling. | 혈압과 심박수가 둘 다 떨어지고 있어요 | 보고
  - Do you want fluids, and should I have ephedrine ready? | 수액을 쓸까요, 에페드린도 준비해 둘까요 | 질문
  - Besides the ephedrine, I'll grab atropine in case the rate keeps dropping. | 에페드린에 더해 맥박수가 계속 떨어질 때를 대비해 아트로핀도 챙길게요 | 대비
  - With both drugs ready, I'll watch the numbers and call out any change. | 두 약을 준비해 둔 채 수치를 지켜보고 변화가 있으면 말씀드릴게요 | 감시
검토 B가 본 옛 order:
  ko 교감차단 저혈압·서맥 4문장 순서 · why 수치 변화를 보고하고, 수액과 에페드린 대응을 제안하고, 에페드린에 더해 아트로핀을 챙기겠다고 한 뒤, 두 약을 준비해 둔 채 수치 변화를 알리겠다고 말하는 순서예요.
  - Her pressure and heart rate are both falling. | 혈압과 심박수가 둘 다 떨어지고 있어요 | 보고
  - Let's give fluids and have ephedrine ready. | 수액을 주고 에페드린을 준비해 둡시다 | 대응
  - Besides the ephedrine, I'll grab atropine in case the rate keeps dropping. | 에페드린에 더해 맥박수가 계속 떨어질 때를 대비해 아트로핀도 챙길게요 | 대비
  - With both drugs ready, I'll watch the numbers and call out any change. | 두 약을 준비해 둔 채 수치를 지켜보고 변화가 있으면 말씀드릴게요 | 감시

## 8. 부위마취 실패 보완
- persona: Cynthia Ross (45y / Female) · mood anxious · 통증에 민감하고 불안함 · 통증을 분명히 호소한다 · role patient
- tagline: I can still feel sharp pain right there — the numbing didn't really work for me.
- brief: 부위마취가 충분치 않은 환자를 사정하고 보완 계획을 안내하세요.
- goals: ['마취 실패 부위와 통증을 사정한다', '팀에 보고해 보완 계획을 안내한다']
- keyPhrases: ['Show me exactly where you still feel sharp pain.', "You shouldn't feel anything sharp — thank you for telling me.", "I'll let anesthesia know so we can add more coverage."]

### 8.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: You shouldn't feel anything sharp — thank you for telling me.
  ko: 날카로운 느낌은 없어야 해요 — 말씀해 주셔서 감사해요.
  chunks: You shouldn't feel / anything sharp / — thank you / for telling me / .
  goal: 1 · tag: 공감 · icon: faceWorried
  why: You shouldn't...로 말하면 환자가 느끼는 게 이상하다는 걸 확인해 줘요. thank you for telling me가 알려 준 일을 고맙게 받아들이는 말이에요.
  distractorsKo: ['날카로운 느낌은 없어야 해요 — 기다려 주셔서 감사해요.', '날카로운 느낌이 어디서 오는지 함께 살펴볼게요.']
  blank: telling ← ['telling', 'asking', 'helping', 'hearing']
  decoy: for asking me
    decoy@0: for asking me anything sharp — thank you for telling me.
    decoy@1: You shouldn't feel for asking me — thank you for telling me.
    decoy@2: You shouldn't feel anything sharp for asking me for telling me.
    decoy@3: You shouldn't feel anything sharp — thank you for asking me.
검토 B가 본 옛 값:
  en: You shouldn't feel anything sharp — thank you for telling me.
  ko: 날카로운 느낌은 없어야 해요 — 말씀해 주셔서 감사해요.
  chunks: You shouldn't feel anything sharp / — thank you / for telling / me / .
  goal: 1 · tag: 공감 · icon: faceWorried
  why: You shouldn't...로 말하면 환자가 느끼는 게 이상하다는 걸 확인해 줘요. thank you for telling me가 알려 준 일을 고맙게 받아들이는 말이에요.
  distractorsKo: ['날카로운 느낌은 없어야 해요 — 기다려 주셔서 감사해요.', '날카로운 느낌이 어디서 오는지 함께 살펴볼게요.']
  blank: telling ← ['telling', 'asking', 'helping', 'hearing']
  decoy: for asking

### 8.2 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: I'll let anesthesia know so we can add more coverage.
  ko: 마취를 보강할 수 있게 마취과에 알릴게요.
  chunks: I'll let anesthesia know / so we can / add more / coverage / .
  goal: 2 · tag: 알림 보고 · icon: siren
  why: I'll let anesthesia know로 누구에게 알릴지 말하고 so we can으로 목적을 붙여요. 범위를 늘리는 결정과 시행은 마취과가 해요.
  distractorsKo: ['마취 범위를 살필 수 있게 마취과에 알릴게요.', '마취과에 알리고 방법을 의논할게요.']
  blank: coverage ← ['drapes', 'lights', 'pillows', 'coverage']
  decoy: go over
    decoy@0: go over so we can add more coverage.
    decoy@1: I'll let anesthesia know go over add more coverage.
    decoy@2: I'll let anesthesia know so we can go over coverage.
    decoy@3: I'll let anesthesia know so we can add more go over.
검토 B가 본 옛 값:
  en: I'll let anesthesia know so we can add more coverage.
  ko: 마취과에 알려서 마취 범위를 더 넓힐게요.
  chunks: I'll let anesthesia know / so we can / add more / coverage / .
  goal: 2 · tag: 알림 보고 · icon: siren
  why: I'll let anesthesia know로 누구에게 알릴지 말하고 so we can으로 목적을 붙여요. 범위를 늘리는 결정과 시행은 마취과가 해요.
  distractorsKo: ['마취과에 알려서 방법을 의논할게요.', '마취과에 알려서 마취 범위를 살필게요.']
  blank: coverage ← ['drapes', 'lights', 'pillows', 'coverage']
  decoy: go over

### 8.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Thank you for telling me — anesthesia can add more coverage.
  ko: 말씀해 주셔서 감사해요 — 마취과에서 마취를 보강할 수 있어요.
  chunks: Thank you / for telling me / — anesthesia can add / more coverage / .
  goal: 2 · tag: 공감 · icon: handshake2
  why: Thank you for telling me로 먼저 고마움을 말해요. anesthesia can add로 마취를 보강하는 쪽이 마취과라는 것을 밝혀요.
  distractorsKo: ['도와주셔서 감사해요 — 마취과에서 마취를 보강할 수 있어요.', '말씀해 주셔서 감사해요 — 마취과에서 아픈 곳을 살펴볼 수 있어요.']
  blank: add ← ['lose', 'drop', 'add', 'trim']
  decoy: for waiting
    decoy@0: for waiting for telling me — anesthesia can add more coverage.
    decoy@1: Thank you for waiting — anesthesia can add more coverage.
    decoy@2: Thank you for telling me for waiting more coverage.
    decoy@3: Thank you for telling me — anesthesia can add for waiting.
검토 B가 본 옛 값:
  en: Thank you for telling me — I'll add more coverage now.
  ko: 말씀해 주셔서 감사해요 — 지금 마취 범위를 더 넓힐게요.
  chunks: Thank you / for telling me / — I'll add / more coverage now / .
  goal: 2 · tag: 공감 · icon: handshake2
  why: Thank you for telling me로 먼저 고마움을 말해 환자가 계속 말할 마음이 들게 해요. 추가 마취를 누가 하는지는 장면에 따라 달라서 이 문장은 상황을 보고 써요.
  distractorsKo: ['도와주셔서 감사해요 — 지금 마취 범위를 더 넓힐게요.', '말씀해 주셔서 감사해요 — 아픈 곳을 다시 보여 주세요.']
  blank: add ← ['lose', 'drop', 'add', 'trim']
  decoy: for waiting

### 뉘앙스 8·1 context — B와 다름
지금:
    kind: context
    words:
    - w-pain
    word: pain
    ko: 통증
    scenes:
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She's reporting sharp pain over the surgical site, even with the block.
      ok: true
    - who: 환자에게
      icon: me
      en: I'm sorry you still have pain — show me exactly where.
      ok: true
    - who: 환자에게
      icon: me
      en: Rate your pain on the visual analog scale and its nociceptive quality.
      ok: false
      fix: Show me where you still feel pain.
    why: 뜻은 셋 다 '통증'이에요. 마취과 의사에게는 어디가 얼마나 아픈지 짧게 보고하지만, 아픈 환자에게 '시각 아날로그 척도, 침해수용성 양상'이라고 하면 무슨 말인지 몰라요. 미안함을 전하고 어디가 아픈지 쉬운 말로 물어요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-pain
    word: pain
    ko: 통증
    scenes:
    - who: 환자에게 (전문어)
      icon: me
      en: Rate your pain on the visual analog scale and its nociceptive quality.
      ok: false
      fix: Show me where you still feel pain.
    - who: 환자에게
      icon: me
      en: I'm sorry you still have pain — show me exactly where.
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She's reporting sharp pain over the surgical site, even with the block.
      ok: true
    why: 뜻은 셋 다 '통증'이에요. 마취과 의사에게는 어디가 얼마나 아픈지 짧게 보고하지만, 아픈 환자에게 '시각 아날로그 척도, 침해수용성 양상'이라고 하면 무슨 말인지 몰라요. 미안함을 전하고 어디가 아픈지 쉬운 말로 물어요.

### 뉘앙스 8·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-tell
    - w-let
    - w-anesthesia
    who: 간호사 → 환자 · 아픔을 말했을 때
    icon: me
    before:
    - ''
    - It's probably just pressure, so it's most likely nothing.
    - ''
    options:
    - Thank you — I'll let the anesthesiologist know right now.
    - The numbing will kick in soon, so just wait a little bit.
    - It's probably just pressure, so it's most likely nothing.
    answer: Thank you — I'll let the anesthesiologist know right now.
    notes:
      It's probably just pressure, so it's most likely nothing.: 통증을 사정하기 전에 압력일 거라고 단정하면 날카로운 통증을 놓친다.
      The numbing will kick in soon, so just wait a little bit.: 마취가 곧 들 거라고 시간을 약속하고 환자를 기다리게 한다.
      Thank you — I'll let the anesthesiologist know right now.: 말해 준 것에 감사하고 마취과 의사에게 바로 알리겠다고 한다. 간호사의 몫이다.
    why: 아프다고 말한 환자에게는 감사하고 마취과 의사에게 바로 알려요. 증상을 줄이거나 기다리라고 하지 않아요.
    ko: 말씀해 주셔서 감사해요, 지금 마취과 의사에게 알릴게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-tell
    - w-let
    - w-anesthesia
    who: 간호사 → 환자 · 아픔을 말했을 때
    icon: me
    before:
    - ''
    - It's probably just pressure, so it's most likely nothing.
    - ''
    options:
    - It's probably just pressure, so it's most likely nothing.
    - The numbing will kick in soon, so just wait a little bit.
    - Thank you — I'll let the anesthesiologist know right now.
    answer: Thank you — I'll let the anesthesiologist know right now.
    notes:
      It's probably just pressure, so it's most likely nothing.: 통증을 사정하기 전에 압력일 거라고 단정하면 날카로운 통증을 놓친다.
      The numbing will kick in soon, so just wait a little bit.: 마취가 곧 들 거라고 시간을 약속하고 환자를 기다리게 한다.
      Thank you — I'll let the anesthesiologist know right now.: 말해 준 것에 감사하고 마취과 의사에게 바로 알리겠다고 한다. 간호사의 몫이다.
    why: 아프다고 말한 환자에게는 감사하고 마취과 의사에게 바로 알려요. 증상을 줄이거나 기다리라고 하지 않아요.
    ko: 말씀해 주셔서 감사해요, 지금 마취과 의사에게 알릴게요

## 9. 이상 감각 신경 자극 — seed 바뀜, 전부 실음
- persona: Derek Hollis (38y / Male) · mood anxious · 예민하고 불안함 · 즉각 반응한다 · role patient
- tagline: Whoa, a weird feeling just went down my leg — is that normal?
- brief: 시술 중 이상 감각을 호소하는 환자를 사정하세요.
- goals: ['이상 감각의 위치와 양상을 사정한다', '신경 자극 가능성을 즉시 팀에 보고한다']
- keyPhrases: ['Tell me right away if you feel any shooting or electric feeling.', 'Which leg, and how far down did it go?', "I'm letting the anesthesiologist know immediately."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 38y / Male · anxious · 예민하고 불안함 · 즉각 반응한다
  - 옛 tagline: I felt a sharp zing shoot down my leg just now — is that normal?

### 9.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Tell me right away if you feel any shooting or electric feeling.
  ko: 찌릿하거나 전기가 흐르는 느낌이 들면 바로 말씀해 주세요.
  chunks: Tell me / right away / if you feel any shooting / or electric feeling / .
  goal: 1 · tag: 이상 알림 요청 · icon: bell
  why: Tell me right away if로 즉시 알려 달라는 때를 정해요. shooting or electric feeling처럼 환자가 알아들을 만한 느낌 말로 설명해 줘요.
  distractorsKo: ['엉덩이나 발끝으로 찌릿한 느낌이 들면 바로 말씀해 주세요.', '찌릿하거나 전기가 흐르는 느낌은 신경에서 와요.']
  blank: electric ← ['angry', 'electric', 'lucky', 'hungry']
  decoy: if you feel hungry
    decoy@0: if you feel hungry right away if you feel any shooting or electric feeling.
    decoy@1: Tell me if you feel hungry if you feel any shooting or electric feeling.
    decoy@2: Tell me right away if you feel hungry or electric feeling.
    decoy@3: Tell me right away if you feel any shooting if you feel hungry.

### 9.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Which leg, and how far down did it go?
  ko: 어느 다리이고, 얼마나 아래까지 내려갔나요?
  chunks: Which leg / , and / how far down / did it go / ?
  goal: 1 · tag: 증상 확인 · icon: magnify
  why: Which leg로 쪽을 먼저 묻고 how far down으로 범위를 묻는 두 부분 질문이에요. 한 문장에 위치와 정도를 함께 묻는 틀이에요.
  distractorsKo: ['어느 다리이고, 무릎 아래까지 내려갔나요?', '어느 다리이고, 발끝까지 쭉 내려갔나요?']
  blank: leg ← ['leg', 'arm', 'hand', 'neck']
  decoy: Which arm
    decoy@0: Which arm, and how far down did it go?
    decoy@1: Which leg Which arm how far down did it go?
    decoy@2: Which leg, and Which arm did it go?
    decoy@3: Which leg, and how far down Which arm?
검토 B가 본 옛 값:
  en: Which leg, and how far down did it go?
  ko: 어느 다리이고, 얼마나 아래까지 내려갔나요?
  chunks: Which leg / , and how far / down did it / go / ?
  goal: 1 · tag: 증상 확인 · icon: magnify
  why: Which leg로 쪽을 먼저 묻고 how far down으로 범위를 묻는 두 부분 질문이에요. 한 문장에 위치와 정도를 함께 묻는 틀이에요.
  distractorsKo: ['어느 다리이고, 무릎 아래까지 내려갔나요?', '어느 다리이고, 발끝까지 쭉 내려갔나요?']
  blank: leg ← ['leg', 'arm', 'hand', 'neck']
  decoy: Which arm

### 9.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm letting the anesthesiologist know immediately.
  ko: 마취과 의사에게 즉시 알리고 있어요.
  chunks: I'm letting / the anesthesiologist / know immediately / .
  goal: 2 · tag: 알림 보고 · icon: siren
  why: 진행형으로 immediately를 붙이면 지금 즉시 하고 있다는 뜻이 돼요. 시술한 마취과 의사가 곁에 있을 수 있어서 이 문장은 상황을 보고 써요.
  distractorsKo: ['척추마취는 허리 아래쪽에 놓아요.', '마취약은 척수를 둘러싼 액체에 들어가요.']
  blank: anesthesiologist ← ['anesthesiologist', 'radiologist', 'cardiologist', 'ophthalmologist']
  decoy: the monitor
    decoy@0: the monitor the anesthesiologist know immediately.
    decoy@1: I'm letting the monitor know immediately.
    decoy@2: I'm letting the anesthesiologist the monitor.

### 9.3 — B와 다른 필드: 없음
지금:
  en: Tell me which leg it's in.
  ko: 어느 다리인지 말씀해 주세요.
  chunks: Tell me / which leg / it's in / .
  goal: 1 · tag: 증상 확인 · icon: magnify
  why: Tell me which leg처럼 which를 쓰면 정해진 후보 중에서 고르게 해요. 짧게 하나만 답하면 되니 환자가 말하기 쉬워요.
  distractorsKo: ['어느 다리인지 가리켜 주세요.', '어느 다리인지 제가 살펴볼게요.']
  blank: leg ← ['wrist', 'jaw', 'elbow', 'leg']
  decoy: which hand
    decoy@0: which hand which leg it's in.
    decoy@1: Tell me which hand it's in.
    decoy@2: Tell me which leg which hand.

### 9.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Stay still — I'm letting anesthesia know right now.
  ko: 가만히 계세요 — 지금 바로 마취과에 알리고 있어요.
  chunks: Stay still / — I'm letting / anesthesia know / right now / .
  goal: 2 · tag: 알림 보고 · icon: siren
  why: Stay still을 먼저 말해 움직이지 않게 하고, I'm letting으로 지금 알리고 있다고 전해요. 환자 곁을 떠나지 않고 쓰는 말이에요.
  distractorsKo: ['가만히 계세요 — 또 느껴지면 바로 말씀해 주세요.', '곁에 있을게요 — 마취과에 어느 다리인지 알릴게요.']
  blank: anesthesia ← ['radiology', 'pharmacy', 'anesthesia', 'laboratory']
  decoy: your gown
    decoy@0: your gown — I'm letting anesthesia know right now.
    decoy@1: Stay still your gown anesthesia know right now.
    decoy@2: Stay still — I'm letting your gown right now.
    decoy@3: Stay still — I'm letting anesthesia know your gown.
검토 B가 본 옛 값:
  en: I'll go let anesthesia know right away.
  ko: 지금 바로 마취과에 알리러 갈게요.
  chunks: I'll go / let anesthesia know / right away / .
  goal: 2 · tag: 알림 보고 · icon: siren
  why: I'll go ... right away로 지금 가겠다는 뜻을 전해요. 환자 곁을 떠나야 하는지는 장면에 따라 달라서 이 문장은 상황을 보고 써요.
  distractorsKo: ['등에는 소독제가 아직 남아 있어요.', '지금 바로 마취과에 알리고 곧 돌아올게요.']
  blank: anesthesia ← ['radiology', 'pharmacy', 'anesthesia', 'laboratory']
  decoy: your gown

### 뉘앙스 9·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-shoot
    - w-electric
    - w-leg
    - w-anesthesiologist
    - w-immediately
    cue: 'Patient: "I felt a sharp zing shoot down my leg just now!" The anesthesiologist is at the table beside you.'
    scale:
    - Let's wait and see if it happens a second time.
    - He may have felt a little something in his leg.
    - Doctor, he just felt a sharp shock in his leg.
    answerAt: 2
    why: 시술 중 다리로 내려가는 찌릿한 감각은 신경 자극 가능성이 있어 바로 알려야 해요. '뭔가 느꼈을지도'처럼 흐리게 말하지 말고 무슨 감각이 어디로 갔는지 분명히 말해요. 시술을 계속할지는 마취과 의사가 판단해요.
    example: Which leg, and how far down did it go?
    exKo: 어느 다리이고, 얼마나 아래까지 내려갔나요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-shoot
    - w-electric
    - w-leg
    - w-anesthesiologist
    - w-immediately
    cue: 'Patient: "I felt a sharp zing shoot down my leg just now!" The anesthesiologist is at the table beside you.'
    scale:
    - Let's wait and see if it happens a second time.
    - She may have felt a little something in her leg.
    - Doctor, she just felt a sharp shock in her leg.
    answerAt: 2
    why: 시술 중 다리로 내려가는 찌릿한 감각은 신경 자극 가능성이 있어 바로 알려야 해요. '뭔가 느꼈을지도'처럼 흐리게 말하지 말고 무슨 감각이 어디로 갔는지 분명히 말해요. 시술을 계속할지는 마취과 의사가 판단해요.
    example: Which leg, and how far down did it go?
    exKo: 어느 다리이고, 얼마나 아래까지 내려갔나요?

### 뉘앙스 9·1 context — B와 다름
지금:
    kind: context
    words:
    - w-leg
    word: leg
    ko: 다리
    scenes:
    - who: 환자에게
      icon: me
      en: Any paresthesia or radicular pain in the lower leg?
      ok: false
      fix: Did you feel a zing in your leg? Show me which part of the leg.
    - who: 환자에게
      icon: me
      en: Which leg did you feel it in, and how far down did it go?
      ok: true
    - who: 간호사 → 마취과 의사
      icon: speech
      en: He felt a sharp zing down his leg just now.
      ok: true
    why: 뜻은 셋 다 '다리'예요. 마취과 의사에게는 느낀 감각을 짧게 전하지만, 놀란 환자에게 '이상감각, 신경근 방사통'이라고 물으면 무슨 말인지 몰라 대답하기 어려워요. 쉬운 말로 어디서 느꼈는지 물어요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-leg
    word: leg
    ko: 다리
    scenes:
    - who: 환자에게
      icon: me
      en: Which leg did you feel it in, and how far down did it go?
      ok: true
    - who: 같은 환자에게 (전문어)
      icon: me
      en: Any paresthesia or radicular pain in the lower leg?
      ok: false
      fix: Did you feel a zing in your leg? Show me which part of the leg.
    - who: 간호사 → 마취과 의사
      icon: speech
      en: She felt a sharp zing down her leg just now.
      ok: true
    why: 뜻은 셋 다 '다리'예요. 마취과 의사에게는 느낀 감각을 짧게 전하지만, 놀란 환자에게 '이상감각, 신경근 방사통'이라고 물으면 무슨 말인지 몰라 대답하기 어려워요. 쉬운 말로 어디서 느꼈는지 물어요.

### 뉘앙스 9·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-tell
    - w-anesthesiologist
    - w-immediately
    who: 간호사 → 환자 · 찌릿하다고 했을 때
    icon: me
    before:
    - ''
    - That's a totally normal feeling with a spinal, so relax.
    - ''
    options:
    - That's a totally normal feeling with a spinal, so relax.
    - Stay as still as you can — I'm telling the anesthesiologist.
    - Hold on, I'll go off and find the anesthesiologist for you.
    answer: Stay as still as you can — I'm telling the anesthesiologist.
    notes:
      Stay as still as you can — I'm telling the anesthesiologist.: 환자 곁에서 자세를 유지하게 하며 마취과 의사에게 바로 알린다.
      That's a totally normal feeling with a spinal, so relax.: 확인하기 전에 정상이라고 안심시키면 신경 자극 신호를 놓친다.
      Hold on, I'll go off and find the anesthesiologist for you.: 이상 감각을 말한 환자 곁을 떠나고, 마취과 의사는 바로 곁에 있을 수 있다.
    why: 찌릿한 감각을 말하면 안심시키기보다 곁에서 알려야 해요. 마취과 의사가 바로 곁에 있는 장면이면 자리를 떠나지 않고 말해요.
    ko: 최대한 가만히 계세요, 지금 마취과 의사에게 알리고 있어요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-tell
    - w-anesthesiologist
    - w-immediately
    who: 간호사 → 환자 · 찌릿하다고 했을 때
    icon: me
    before:
    - ''
    - That's a totally normal feeling with a spinal, so relax.
    - ''
    options:
    - Stay as still as you can — I'm telling the anesthesiologist.
    - That's a totally normal feeling with a spinal, so relax.
    - Hold on, I'll go off and find the anesthesiologist for you.
    answer: Stay as still as you can — I'm telling the anesthesiologist.
    notes:
      Stay as still as you can — I'm telling the anesthesiologist.: 환자 곁에서 자세를 유지하게 하며 마취과 의사에게 바로 알린다.
      That's a totally normal feeling with a spinal, so relax.: 확인하기 전에 정상이라고 안심시키면 신경 자극 신호를 놓친다.
      Hold on, I'll go off and find the anesthesiologist for you.: 이상 감각을 말한 환자 곁을 떠나고, 마취과 의사는 바로 곁에 있을 수 있다.
    why: 찌릿한 감각을 말하면 안심시키기보다 곁에서 알려야 해요. 마취과 의사가 바로 곁에 있는 장면이면 자리를 떠나지 않고 말해요.
    ko: 최대한 가만히 계세요, 지금 마취과 의사에게 알릴게요

### order 9 — B와 다름
지금:
  ko 이상 감각 신경 자극 4문장 순서 · why 어느 다리이고 어디까지인지 묻고, 그 다리를 바로 마취과 의사에게 알리고, 알리는 동안 그 느낌이 다시 들면 바로 말해 달라고 한 뒤, 곁에 있어 들을 수 있다고 하는 순서예요.
  - Which leg, and how far down did it go? | 어느 다리이고, 얼마나 아래까지 내려갔나요 | 확인
  - Thanks — I'm letting the anesthesiologist know about that leg immediately. | 고마워요 — 그 다리를 마취과 의사에게 즉시 알리고 있어요 | 알리기
  - As I tell them, let me know right away if that feeling returns. | 제가 알리는 동안 그 느낌이 다시 들면 바로 말씀해 주세요 | 다시 확인
  - I'm right beside you, so I'll hear it. | 바로 곁에 있으니 바로 들을 수 있어요 | 곁에 있기
검토 B가 본 옛 order:
  ko 이상 감각 신경 자극 4문장 순서 · why 어느 다리이고 어디까지인지 묻고, 그 다리를 바로 마취과 의사에게 알리고, 알리는 동안 다시 찌릿하면 바로 말해 달라고 한 뒤, 곁에 있어 들을 수 있다고 하는 순서예요.
  - Which leg, and how far down did it go? | 어느 다리이고, 얼마나 아래까지 내려갔나요 | 확인
  - Thanks — I'm letting the anesthesiologist know about that leg immediately. | 고마워요 — 그 다리를 마취과 의사에게 즉시 알리고 있어요 | 알리기
  - As I tell them, let me know right away if that shooting feeling returns. | 제가 알리는 동안 그 찌릿한 느낌이 다시 들면 바로 말씀해 주세요 | 다시 확인
  - I'm right beside you, so I'll hear it. | 바로 곁에 있으니 바로 들을 수 있어요 | 곁에 있기

## 10. 배뇨 지연 감시
- persona: Helen Mercer (63y / Female) · mood worried · 참을성 있지만 불편해함 · 조심스레 호소한다 · role patient
- tagline: It's been hours and I still can't pee — my lower belly feels really full.
- brief: 척추마취 후 요저류를 감시하고 환자를 사정하세요.
- goals: ['요저류 징후를 사정한다', '방광 스캔과 필요 시 도뇨를 안내한다']
- keyPhrases: ['It can be hard to void for a while after a spinal.', 'Let me check your bladder with a quick scan.', "We can help empty it if it's too full."]

### 10.1 (keyPhrase) — B와 다른 필드: chunks, decoy, blank
지금:
  en: Let me check your bladder with a quick scan.
  ko: 빠른 스캔으로 방광을 확인해 볼게요.
  chunks: Let me check / your bladder / with / a quick scan / .
  goal: 2 · tag: 확인 제안 · icon: stetho
  why: Let me check는 허락을 구하는 말투라 환자가 거부감 없이 받아들여요. with a quick scan으로 방법과 짧은 시간을 함께 알려 줘요.
  distractorsKo: ['이불을 살짝 걷고 방광 스캐너를 가져올게요.', '아랫배를 만져 방광을 확인할게요.']
  blank: bladder ← ['stretcher', 'bladder', 'scalpel', 'gown']
  decoy: a quick press
    decoy@0: a quick press your bladder with a quick scan.
    decoy@1: Let me check a quick press with a quick scan.
    decoy@2: Let me check your bladder a quick press a quick scan.
    decoy@3: Let me check your bladder with a quick press.
검토 B가 본 옛 값:
  en: Let me check your bladder with a quick scan.
  ko: 빠른 스캔으로 방광을 확인해 볼게요.
  chunks: Let me check / your bladder / with a quick / scan / .
  goal: 2 · tag: 확인 제안 · icon: stetho
  why: Let me check는 허락을 구하는 말투라 환자가 거부감 없이 받아들여요. with a quick scan으로 방법과 짧은 시간을 함께 알려 줘요.
  distractorsKo: ['이불을 살짝 걷고 방광 스캐너를 가져올게요.', '아랫배를 만져 방광을 확인할게요.']
  blank: bladder ← ['pillow', 'bladder', 'slippers', 'blanket']
  decoy: press

### 10.3 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: That full feeling after a spinal is worth checking.
  ko: 척추마취 후의 가득 찬 느낌은 확인해 봐야 해요.
  chunks: That full feeling / after a spinal / is worth / checking / .
  goal: 1 · tag: 증상 설명 · icon: faceWorried
  why: is worth checking으로 호소를 정상이라고 넘기지 않고 확인할 일로 받아요. That full feeling이 환자가 말한 느낌을 그대로 가리켜요.
  distractorsKo: ['척추마취 후의 어지러운 느낌은 확인해 봐야 해요.', '수액을 맞은 뒤 가득 찬 느낌은 확인해 봐야 해요.']
  blank: full ← ['angry', 'proud', 'lucky', 'full']
  decoy: after a meal
    decoy@0: after a meal after a spinal is worth checking.
    decoy@1: That full feeling after a meal is worth checking.
    decoy@2: That full feeling after a spinal after a meal checking.
    decoy@3: That full feeling after a spinal is worth after a meal.
검토 B가 본 옛 값:
  en: It's normal to feel full after a spinal.
  ko: 척추마취 후에 가득 찬 느낌이 드는 건 정상이에요.
  chunks: It's normal / to feel full / after a spinal / .
  goal: 1 · tag: 증상 설명 · icon: faceWorried
  why: It's normal to...로 시작하면 환자가 느낀 것을 인정하는 말이에요. 이 정도가 정상인지는 상황에 따라 달라서 이 문장은 상황을 보고 써요.
  distractorsKo: ['척추마취 후에 추운 느낌이 드는 건 정상이에요.', '척추마취 후에 졸린 느낌이 드는 건 정상이에요.']
  blank: full ← ['angry', 'proud', 'lucky', 'full']
  decoy: to feel itchy

### 뉘앙스 10·1 context — B와 다름
지금:
    kind: context
    words:
    - w-bladder
    word: bladder
    ko: 방광
    scenes:
    - who: 환자에게
      icon: me
      en: Let me check your bladder with a quick scan, and I'll tell you what I see.
      ok: true
    - who: 환자에게
      icon: me
      en: We'll quantify bladder volume by ultrasound to rule out retention.
      ok: false
      fix: I'll use a quick scan to see how full your bladder is.
    - who: 차트 기록
      icon: board
      en: Bladder scan done per protocol; result reported to provider.
      ok: true
    why: 뜻은 셋 다 '방광'이에요. 차트에는 짧게 기록하지만, 소변이 안 나와 걱정하는 환자에게 '초음파로 방광 용적을 정량화해 요저류를 배제한다'고 하면 겁이 나요. 어떤 검사를 왜 하는지 쉬운 말로 알려요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-bladder
    word: bladder
    ko: 방광
    scenes:
    - who: 환자에게
      icon: me
      en: Let me check your bladder with a quick scan, and I'll tell you what I see.
      ok: true
    - who: 차트 기록
      icon: board
      en: Bladder scan done per protocol; result reported to provider.
      ok: true
    - who: 같은 환자에게 (전문어)
      icon: me
      en: We'll quantify bladder volume by ultrasound to rule out retention.
      ok: false
      fix: I'll use a quick scan to see how full your bladder is.
    why: 뜻은 셋 다 '방광'이에요. 차트에는 짧게 기록하지만, 소변이 안 나와 걱정하는 환자에게 '경복부 초음파로 용적을 정량화해 요저류를 배제한다'고 하면 겁이 나요. 어떤 검사를 왜 하는지 쉬운 말로 알려요.

### 뉘앙스 10·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-scan
    - w-bladder
    - w-full
    who: 간호사 → 환자 · 배뇨가 안 될 때
    icon: me
    before:
    - ''
    - It's just the spinal wearing off, so it'll go away soon.
    - ''
    options:
    - It's just the spinal wearing off, so it'll go away soon.
    - You're going to need a catheter right away, I think.
    - Let me scan your bladder to see how full it is.
    answer: Let me scan your bladder to see how full it is.
    notes:
      It's just the spinal wearing off, so it'll go away soon.: 확인 전에 원인을 단정하고 곧 낫는다고 장담한다.
      Let me scan your bladder to see how full it is.: 원인을 단정하지 않고 스캔으로 먼저 확인한다.
      You're going to need a catheter right away, I think.: 도뇨는 스캔 결과와 기관 프로토콜, 의사 지시에 따라 정해서 간호사가 먼저 단정하지 않는다.
    why: 배뇨가 안 되는 환자는 먼저 방광 스캔으로 확인해요. 도뇨 같은 다음 단계는 스캔 결과와 기관 프로토콜에 따라요.
    ko: 방광을 스캔해서 얼마나 찼는지 볼게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-scan
    - w-bladder
    - w-full
    who: 간호사 → 환자 · 배뇨가 안 될 때
    icon: me
    before:
    - ''
    - It's just the spinal wearing off, so it'll go away soon.
    - ''
    options:
    - It's just the spinal wearing off, so it'll go away soon.
    - Let me scan your bladder to see how full it is.
    - You're going to need a catheter right away, I think.
    answer: Let me scan your bladder to see how full it is.
    notes:
      It's just the spinal wearing off, so it'll go away soon.: 확인 전에 원인을 단정하고 곧 낫는다고 장담한다.
      Let me scan your bladder to see how full it is.: 원인을 단정하지 않고 스캔으로 먼저 확인한다.
      You're going to need a catheter right away, I think.: 도뇨는 스캔 결과와 기관 프로토콜, 의사 지시에 따라 정해서 간호사가 먼저 단정하지 않는다.
    why: 배뇨가 안 되는 환자는 먼저 방광 스캔으로 확인해요. 도뇨 같은 다음 단계는 스캔 결과와 기관 프로토콜에 따라요.
    ko: 방광을 스캔해서 얼마나 찼는지 볼게요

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

