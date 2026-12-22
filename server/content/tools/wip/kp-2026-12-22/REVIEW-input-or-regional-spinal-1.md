# or-regional-spinal — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 99개, 뉘앙스 60문항, order 18장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 9, 11, 12, 14, 15, 16, 17, 18, 19, 20].

(이 파일은 상황 0~10만 담은 나눔본이다.)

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

