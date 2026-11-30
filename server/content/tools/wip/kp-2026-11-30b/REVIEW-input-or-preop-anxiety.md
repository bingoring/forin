# or-preop-anxiety — 검토 B를 거치지 않은 값 (독립 리뷰 입력)

각 항목: 상황 번호.문장 번호, 바뀐 필드, 지금 값 전부, 검토 B가 본 옛 값.
decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
바뀐 문장 46개, 바뀐 order 10장.


## 0. 수술 절차 간단 설명
- persona: Robert Hayes (54y / Male) · role: patient
- tagline: Can you walk me through what's actually going to happen once I go back there?
- brief: 수술 전 환자에게 예상 과정을 쉬운 말로 안내하세요.
- goals: ['수술 과정을 순서대로 쉽게 설명한다', '환자의 궁금증에 답하며 안심시킨다']
- keyPhrases: ['Let me walk you through what happens step by step.', "First we'll take you back, then the anesthesia team will get you comfortable.", "You'll wake up in the recovery room when it's all done."]

### 0.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: First we'll take you back, then the anesthesia team will get you comfortable.
  ko: 먼저 안으로 모시고, 그다음 마취팀이 편안하게 해 드릴 거예요.
  chunks: First / we'll take you back / , then the anesthesia team / will get you comfortable / .
  goal: 1 · tag: 진행 순서 · icon: hospital
  why: First … then으로 순서를 붙여 말하면 환자가 다음에 올 일을 예측할 수 있어요. get you comfortable은 '재운다'는 말 대신 쓰는 부드러운 표현이에요.
  distractorsKo: ['먼저 안으로 모시고, 그다음 마취팀이 인사드릴 거예요.', '먼저 위층으로 모시고, 그다음 마취팀이 편안하게 해 드릴 거예요.']
  blank: comfortable ← ['restless', 'nervous', 'comfortable', 'exhausted']
  decoy: , then your family
    decoy@0: , then your family we'll take you back, then the anesthesia team will get you comfortable.
    decoy@1: First, then your family, then the anesthesia team will get you comfortable.
    decoy@2: First we'll take you back, then your family will get you comfortable.
    decoy@3: First we'll take you back, then the anesthesia team, then your family.
검토 B가 본 옛 값:
  en: First we'll take you back, then the anesthesia team will get you comfortable.
  ko: 먼저 안으로 모시고, 그다음 마취팀이 편안하게 해 드릴 거예요.
  chunks: First we'll take you back / , then the anesthesia team / will get you / comfortable / .
  goal: 1 · tag: 진행 순서 · icon: hospital
  why: First … then으로 순서를 붙여 말하면 환자가 다음에 올 일을 예측할 수 있어요. get you comfortable은 '재운다'는 말 대신 쓰는 부드러운 표현이에요.
  distractorsKo: ['먼저 안으로 모시고, 그다음 마취팀이 인사드릴 거예요.', '먼저 위층으로 모시고, 그다음 마취팀이 편안하게 해 드릴 거예요.']
  blank: comfortable ← ['restless', 'nervous', 'comfortable', 'exhausted']
  decoy: , then your family

### 0.2 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: You'll wake up in the recovery room when it's all done.
  ko: 다 끝나면 회복실에서 깨어나실 거예요.
  chunks: You'll wake up / in the recovery room / when / it's all done / .
  goal: 1 · tag: 회복 안내 · icon: hospital
  why: when it's all done은 끝나는 시점을 '모두 끝났을 때'로 두루뭉술하게 말해 구체적인 시각의 부담을 주지 않아요. wake up은 마취에서 '깨어난다'는 자연스러운 말이에요.
  distractorsKo: ['다 끝나면 병실에서 깨어나실 거예요.', '다 끝나면 회복실에서 쉬실 거예요.']
  blank: recovery ← ['waiting', 'recovery', 'dressing', 'storage']
  decoy: in the waiting room
    decoy@0: in the waiting room in the recovery room when it's all done.
    decoy@1: You'll wake up in the waiting room when it's all done.
    decoy@2: You'll wake up in the recovery room in the waiting room it's all done.
    decoy@3: You'll wake up in the recovery room when in the waiting room.
검토 B가 본 옛 값:
  en: You'll wake up in the recovery room when it's all done.
  ko: 다 끝나면 회복실에서 깨어나실 거예요.
  chunks: You'll wake up / in the recovery room / when it's all / done / .
  goal: 1 · tag: 회복 안내 · icon: hospital
  why: when it's all done은 끝나는 시점을 '모두 끝났을 때'로 두루뭉술하게 말해 구체적인 시각의 부담을 주지 않아요. wake up은 마취에서 '깨어난다'는 자연스러운 말이에요.
  distractorsKo: ['다 끝나면 병실에서 깨어나실 거예요.', '다 끝나면 회복실에서 쉬실 거예요.']
  blank: recovery ← ['waiting', 'recovery', 'dressing', 'storage']
  decoy: in the waiting room

### 0.4 — 바뀐 필드: en, ko, chunks, why, distractorsKo
지금:
  en: I'll be right here with you until we go back.
  ko: 들어가기 전까지 제가 바로 옆에 있을게요.
  chunks: I'll be / right here / with you / until we go back / .
  goal: 2 · tag: 곁에 있기 · icon: me
  why: right here는 곁에 있다는 말을 위치로 구체화해 막연한 위로보다 믿음이 가요. until we go back이 곁에 있는 때를 수술실로 들어가기 전까지로 한정해 지킬 수 있는 약속이 돼요.
  distractorsKo: ['들어가기 전까지 제가 바로 밖에 있을게요.', '수술 끝날 때까지 제가 바로 옆에 있을게요.']
  blank: right here ← ['up there', 'over there', 'right here', 'out there']
  decoy: with your wife
    decoy@0: with your wife right here with you until we go back.
    decoy@1: I'll be with your wife with you until we go back.
    decoy@2: I'll be right here with your wife until we go back.
    decoy@3: I'll be right here with you with your wife.
검토 B가 본 옛 값:
  en: I'll be right here with you the whole time.
  ko: 제가 계속 옆에 있을 거예요.
  chunks: I'll be / right here / with you / the whole time / .
  goal: 2 · tag: 곁에 있기 · icon: me
  why: right here는 곁에 있다는 말을 위치로 구체화해 막연한 위로보다 믿음이 가요. the whole time은 도중에 사라지지 않는다는 약속이에요.
  distractorsKo: ['제가 계속 밖에 있을 거예요.', '제가 계속 문 앞에 있을 거예요.']
  blank: right here ← ['up there', 'over there', 'right here', 'out there']
  decoy: with your wife

### 0.5 — 바뀐 필드: chunks
지금:
  en: We'll take things one step at a time.
  ko: 한 번에 한 단계씩 진행할 거예요.
  chunks: We'll / take things / one step at a time / .
  goal: 1 · tag: 속도 조절 · icon: compass
  why: take things는 일의 진행 속도를 우리가 조절한다는 뜻이라 환자가 휘둘리지 않는다는 느낌을 줘요. one step at a time이 부담을 잘게 나눠요.
  distractorsKo: ['한 번에 한 사람씩 진행할 거예요.', '한 번에 두 단계씩 진행할 거예요.']
  blank: take ← ['keep', 'take', 'make', 'hold']
  decoy: one day
    decoy@0: one day take things one step at a time.
    decoy@1: We'll one day one step at a time.
    decoy@2: We'll take things one day.
검토 B가 본 옛 값:
  en: We'll take things one step at a time.
  ko: 한 번에 한 단계씩 진행할 거예요.
  chunks: We'll take things / one step / at a time / .
  goal: 1 · tag: 속도 조절 · icon: compass
  why: take things는 일의 진행 속도를 우리가 조절한다는 뜻이라 환자가 휘둘리지 않는다는 느낌을 줘요. one step at a time이 부담을 잘게 나눠요.
  distractorsKo: ['한 번에 한 사람씩 진행할 거예요.', '한 번에 두 단계씩 진행할 거예요.']
  blank: take ← ['keep', 'take', 'make', 'hold']
  decoy: one day

## 1. 대기 시간 안내
- persona: Linda Foster (63y / Female) · role: patient
- tagline: Do you have any idea how much longer I'll be waiting before they take me in?
- brief: 환자에게 예상 대기 시간을 현실적으로 안내하세요.
- goals: ['예상 대기 시간을 구체적으로 전달한다', '지연 상황에서 환자를 안심시킨다']
- keyPhrases: ['The team is finishing the case before yours right now.', 'It should be about another thirty minutes or so.', "I'll come right back and update you if anything changes."]

### 1.4 — 바뀐 필드: chunks
지금:
  en: I know waiting is the hardest part.
  ko: 기다리는 게 제일 힘드시다는 거 알아요.
  chunks: I know / waiting / is the hardest part / .
  goal: 2 · tag: 공감 · icon: faceWorried
  why: I know로 시작해 환자의 감정을 먼저 인정해요. the hardest part는 기다림 자체가 가장 힘들다고 짚어 불평으로 받지 않고 공감으로 받아 줘요.
  distractorsKo: ['기다리는 게 제일 중요하다는 거 알아요.', '걱정하는 게 제일 힘드시다는 거 알아요.']
  blank: hardest ← ['hardest', 'safest', 'shortest', 'first']
  decoy: the best part
    decoy@0: the best part waiting is the hardest part.
    decoy@1: I know the best part is the hardest part.
    decoy@2: I know waiting the best part.
검토 B가 본 옛 값:
  en: I know waiting is the hardest part.
  ko: 기다리는 게 제일 힘드시다는 거 알아요.
  chunks: I know / waiting is / the hardest part / .
  goal: 2 · tag: 공감 · icon: faceWorried
  why: I know로 시작해 환자의 감정을 먼저 인정해요. the hardest part는 기다림 자체가 가장 힘들다고 짚어 불평으로 받지 않고 공감으로 받아 줘요.
  distractorsKo: ['기다리는 게 제일 중요하다는 거 알아요.', '걱정하는 게 제일 힘드시다는 거 알아요.']
  blank: hardest ← ['hardest', 'safest', 'shortest', 'first']
  decoy: the best part

## 2. 불안 감정 경청
- persona: Grace Miller (47y / Female) · role: patient
- tagline: I just... I can't stop thinking about everything that could go wrong today.
- brief: 환자의 불안한 감정을 판단 없이 반영하며 경청하세요.
- goals: ['환자의 감정을 반영하며 경청한다', '판단 없이 정서적으로 지지한다']
- keyPhrases: ['It sounds like a lot is on your mind right now.', 'Those feelings are completely understandable before surgery.', "I'm right here, and you can tell me whatever you're feeling."]

### 2.0 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: It sounds like a lot is on your mind right now.
  ko: 지금 마음에 걸리는 게 많으신가 봐요.
  chunks: It sounds like / a lot / is on your mind / right now / .
  goal: 1 · tag: 감정 반영 · icon: faceWorried
  why: It sounds like…는 환자 말을 해석해 돌려주는 반영 화법이라 판단 없이 들었다는 걸 보여 줘요. on your mind는 마음에 걸린다는 관용 표현이에요.
  distractorsKo: ['어제 마음에 걸리는 게 많으셨나 봐요.', '지금 마음에 걸리는 게 한 가지 있으신가 봐요.']
  blank: mind ← ['hands', 'chart', 'mind', 'desk']
  decoy: at home
    decoy@0: at home a lot is on your mind right now.
    decoy@1: It sounds like at home is on your mind right now.
    decoy@2: It sounds like a lot at home right now.
    decoy@3: It sounds like a lot is on your mind at home.
검토 B가 본 옛 값:
  en: It sounds like a lot is on your mind right now.
  ko: 지금 마음에 걸리는 게 많으신가 봐요.
  chunks: It sounds like / a lot is / on your mind / right now / .
  goal: 1 · tag: 감정 반영 · icon: faceWorried
  why: It sounds like…는 환자 말을 해석해 돌려주는 반영 화법이라 판단 없이 들었다는 걸 보여 줘요. on your mind는 마음에 걸린다는 관용 표현이에요.
  distractorsKo: ['어제 마음에 걸리는 게 많으셨나 봐요.', '지금 마음에 걸리는 게 한 가지 있으신가 봐요.']
  blank: mind ← ['hands', 'chart', 'mind', 'desk']
  decoy: at home

### 2.2 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: I'm right here, and you can tell me whatever you're feeling.
  ko: 제가 여기 있으니, 느끼는 걸 뭐든 말씀해 주세요.
  chunks: I'm right here / , and / you can tell me / whatever you're feeling / .
  goal: 2 · tag: 대화 초대 · icon: speech
  why: right here로 곁에 있음을 먼저 알린 뒤 whatever you're feeling으로 말할 범위를 제한하지 않아요. can tell은 해도 된다는 허락이에요.
  distractorsKo: ['제가 여기 있으니, 느끼는 걸 뭐든 적어 주세요.', '제가 여기 있으니, 걱정되는 걸 하나만 말씀해 주세요.']
  blank: whatever ← ['whichever', 'whenever', 'wherever', 'whatever']
  decoy: what your husband said
    decoy@0: what your husband said, and you can tell me whatever you're feeling.
    decoy@1: I'm right here what your husband said you can tell me whatever you're feeling.
    decoy@2: I'm right here, and what your husband said whatever you're feeling.
    decoy@3: I'm right here, and you can tell me what your husband said.
검토 B가 본 옛 값:
  en: I'm right here, and you can tell me whatever you're feeling.
  ko: 제가 여기 있으니, 느끼는 걸 뭐든 말씀해 주세요.
  chunks: I'm right here / , and you / can tell me / whatever you're feeling / .
  goal: 2 · tag: 대화 초대 · icon: speech
  why: right here로 곁에 있음을 먼저 알린 뒤 whatever you're feeling으로 말할 범위를 제한하지 않아요. can tell은 해도 된다는 허락이에요.
  distractorsKo: ['제가 여기 있으니, 느끼는 걸 뭐든 적어 주세요.', '제가 여기 있으니, 걱정되는 걸 하나만 말씀해 주세요.']
  blank: whatever ← ['whichever', 'whenever', 'wherever', 'whatever']
  decoy: what your husband said

## 3. 심호흡 이완 유도
- persona: Daniel Price (38y / Male) · role: patient
- tagline: My heart is racing — is there anything I can do to calm myself down right now?
- brief: 환자에게 이완 호흡을 함께 안내해 긴장을 낮추세요.
- goals: ['심호흡을 단계별로 함께 유도한다', '이완을 통해 긴장을 낮춘다']
- keyPhrases: ["Let's take a slow breath in together through your nose.", "Now breathe out gently, like you're blowing out a candle.", "You're doing great — let's do that a few more times."]

### 3.0 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Let's take a slow breath in together through your nose.
  ko: 코로 함께 천천히 숨을 들이마셔 봐요.
  chunks: Let's take / a slow breath in / together / through your nose / .
  goal: 1 · tag: 호흡 시작 · icon: me
  why: Let's는 간호사도 함께 한다는 초대형이라 지시보다 부담이 적어요. through your nose로 숨이 들어오는 길을 짚어 방법이 분명해져요.
  distractorsKo: ['입으로 함께 천천히 숨을 들이마셔 봐요.', '코로 함께 천천히 숨을 내쉬어 봐요.']
  blank: slow ← ['quick', 'slow', 'short', 'warm']
  decoy: through your mouth
    decoy@0: through your mouth a slow breath in together through your nose.
    decoy@1: Let's take through your mouth together through your nose.
    decoy@2: Let's take a slow breath in through your mouth through your nose.
    decoy@3: Let's take a slow breath in together through your mouth.
검토 B가 본 옛 값:
  en: Let's take a slow breath in together through your nose.
  ko: 코로 함께 천천히 숨을 들이마셔 봐요.
  chunks: Let's take / a slow breath / in together / through your nose / .
  goal: 1 · tag: 호흡 시작 · icon: me
  why: Let's는 간호사도 함께 한다는 초대형이라 지시보다 부담이 적어요. through your nose로 숨이 들어오는 길을 짚어 방법이 분명해져요.
  distractorsKo: ['입으로 함께 천천히 숨을 들이마셔 봐요.', '코로 함께 천천히 숨을 내쉬어 봐요.']
  blank: slow ← ['quick', 'slow', 'short', 'warm']
  decoy: through your mouth

### 3.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Now breathe out gently, like you're blowing out a candle.
  ko: 이제 촛불을 끄듯이 부드럽게 숨을 내쉬어 봐요.
  chunks: Now breathe out gently / , like / you're blowing out / a candle / .
  goal: 1 · tag: 내쉬기 · icon: fire
  why: like로 시작하는 비유는 숨 내쉬는 세기를 눈에 그려지게 해요. gently는 숨을 세게 몰아쉬지 않게 하는 말이에요.
  distractorsKo: ['이제 풍선을 불듯이 부드럽게 숨을 내쉬어 봐요.', '이제 촛불을 끄듯이 길게 숨을 내쉬어 봐요.']
  blank: gently ← ['quickly', 'nervously', 'gently', 'sharply']
  decoy: the lights
    decoy@0: the lights, like you're blowing out a candle.
    decoy@1: Now breathe out gently the lights you're blowing out a candle.
    decoy@2: Now breathe out gently, like the lights a candle.
    decoy@3: Now breathe out gently, like you're blowing out the lights.
검토 B가 본 옛 값:
  en: Now breathe out gently, like you're blowing out a candle.
  ko: 이제 촛불을 끄듯이 부드럽게 숨을 내쉬어 봐요.
  chunks: Now breathe out gently / , like you're / blowing out / a candle / .
  goal: 1 · tag: 내쉬기 · icon: fire
  why: like로 시작하는 비유는 숨 내쉬는 세기를 눈에 그려지게 해요. gently는 숨을 세게 몰아쉬지 않게 하는 말이에요.
  distractorsKo: ['이제 풍선을 불듯이 부드럽게 숨을 내쉬어 봐요.', '이제 촛불을 끄듯이 길게 숨을 내쉬어 봐요.']
  blank: gently ← ['quickly', 'nervously', 'gently', 'sharply']
  decoy: the lights

### 3.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: You're doing great — let's do that a few more times.
  ko: 아주 잘하고 계세요 — 몇 번만 더 해 봐요.
  chunks: You're doing great / — let's / do that / a few more times / .
  goal: 2 · tag: 격려·반복 · icon: star
  why: doing great로 칭찬을 먼저 해 줘 계속 따라 하게 해요. a few more는 끝이 있는 횟수라 부담을 줄여요.
  distractorsKo: ['아주 잘하고 계세요 — 열 번만 더 해 봐요.', '아주 천천히 하고 계세요 — 몇 번만 더 해 봐요.']
  blank: more ← ['more', 'other', 'hard', 'odd']
  decoy: many more times
    decoy@0: many more times — let's do that a few more times.
    decoy@1: You're doing great many more times do that a few more times.
    decoy@2: You're doing great — let's many more times a few more times.
    decoy@3: You're doing great — let's do that many more times.
검토 B가 본 옛 값:
  en: You're doing great — let's do that a few more times.
  ko: 아주 잘하고 계세요 — 몇 번만 더 해 봐요.
  chunks: You're doing great / — let's do that / a few more / times / .
  goal: 2 · tag: 격려·반복 · icon: star
  why: doing great로 칭찬을 먼저 해 줘 계속 따라 하게 해요. a few more는 끝이 있는 횟수라 부담을 줄여요.
  distractorsKo: ['아주 잘하고 계세요 — 열 번만 더 해 봐요.', '아주 천천히 하고 계세요 — 몇 번만 더 해 봐요.']
  blank: more ← ['more', 'other', 'hard', 'odd']
  decoy: many more

### 3.5 — 바뀐 필드: chunks
지금:
  en: Each breath will help your body relax a little more.
  ko: 숨을 쉴 때마다 몸이 조금씩 더 편안해질 거예요.
  chunks: Each breath / will help your body / relax / a little more / .
  goal: 2 · tag: 효과 설명 · icon: me
  why: Each breath로 한 번 쉴 때마다 나아진다는 점진적 효과를 말해 기대를 작게 나눠요. a little more는 한꺼번에 사라지지 않아도 괜찮다는 현실적인 약속이에요.
  distractorsKo: ['숨을 쉴 때마다 손이 조금씩 더 편안해질 거예요.', '숨을 쉴 때마다 몸이 조금씩 더 따뜻해질 거예요.']
  blank: relax ← ['shake', 'grow', 'relax', 'wake']
  decoy: your hands
    decoy@0: your hands will help your body relax a little more.
    decoy@1: Each breath your hands relax a little more.
    decoy@2: Each breath will help your body your hands a little more.
    decoy@3: Each breath will help your body relax your hands.
검토 B가 본 옛 값:
  en: Each breath will help your body relax a little more.
  ko: 숨을 쉴 때마다 몸이 조금씩 더 편안해질 거예요.
  chunks: Each breath will help / your body / relax a little / more / .
  goal: 2 · tag: 효과 설명 · icon: me
  why: Each breath로 한 번 쉴 때마다 나아진다는 점진적 효과를 말해 기대를 작게 나눠요. a little more는 한꺼번에 사라지지 않아도 괜찮다는 현실적인 약속이에요.
  distractorsKo: ['숨을 쉴 때마다 손이 조금씩 더 편안해질 거예요.', '숨을 쉴 때마다 몸이 조금씩 더 따뜻해질 거예요.']
  blank: relax ← ['shake', 'grow', 'relax', 'wake']
  decoy: your hands

## 4. 가족 면회 안내
- persona: Susan Bennett (56y / Female) · role: patient
- tagline: Will my husband be able to stay with me until they take me back?
- brief: 환자에게 가족 면회와 대기 안내를 명확히 설명하세요.
- goals: ['가족 면회 규정을 명확히 안내한다', '대기 가족과의 소통 방법을 설명한다']
- keyPhrases: ['Your husband can stay with you right up until we head to the OR.', "He'll wait in the family lounge and we'll update him during surgery.", "Once you're settled in recovery, we'll bring him to see you."]

### 4.2 (keyPhrase) — 바뀐 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Once you're settled in recovery, we'll bring him to see you.
  ko: 회복실에서 안정되시면 남편분을 모셔 올게요.
  chunks: Once you're settled / in recovery / , we'll bring him / to see you / .
  goal: 2 · tag: 재회 안내 · icon: hospital
  why: Once you're settled는 회복실에 오자마자가 아니라 자리를 잡고 안정된 뒤라는 조건이라, 지킬 수 있는 시점만 말해요. bring him to see you는 간호사가 남편을 데려온다는 말이라 가족이 길을 헤매지 않아요.
  distractorsKo: ['병실에서 안정되시면 남편분을 모셔 올게요.', '회복실 면회 시간은 병원마다 달라요.']
  blank: recovery ← ['recovery', 'surgery', 'triage', 'radiology']
  decoy: Once you're asleep
    decoy@0: Once you're asleep in recovery, we'll bring him to see you.
    decoy@1: Once you're settled Once you're asleep, we'll bring him to see you.
    decoy@2: Once you're settled in recovery Once you're asleep to see you.
    decoy@3: Once you're settled in recovery, we'll bring him Once you're asleep.
검토 B가 본 옛 값:
  en: As soon as you're in recovery, we'll bring him to see you.
  ko: 회복실로 옮기시면 바로 남편분을 모셔올게요.
  chunks: As soon as you're / in recovery / , we'll bring him / to see you / .
  goal: 2 · tag: 재회 안내 · icon: hospital
  why: As soon as는 하는 즉시라는 뜻이라 기다리는 가족에게 시점이 분명해져요. bring him to see you는 간호사가 데려온다는 말이라 가족이 길을 헤매지 않아요.
  distractorsKo: ['회복실로 옮기시면 바로 남편분께 전화드릴게요.', '병실로 옮기시면 바로 남편분을 모셔올게요.']
  blank: recovery ← ['recovery', 'surgery', 'pain', 'line']
  decoy: to your room

### order 4 — 바뀜
지금: ko 가족 면회 안내 4문장 순서 · why 수술실에 가기 직전까지 함께 있을 수 있다고 알리고, 그다음 가족 대기실에서 기다리며 수술 중 소식을 듣고, 회복실에서 안정되면 남편분을 모셔 온다고 시간 순서로 말해요.
  - Your husband can stay with you right up until we head to the OR. | 수술실로 가기 직전까지 남편분이 함께 계실 수 있어요 | 동반
  - After that, he'll wait in the family lounge. | 그다음에는 가족 대기실에서 기다리실 거예요 | 대기
  - We'll update him there during the surgery. | 수술 중에 거기서 소식을 전해 드릴게요 | 소식
  - Once you're settled in recovery, we'll bring him to see you. | 회복실에서 안정되시면 남편분을 모셔 올게요 | 재회
검토 B가 본 옛 order:
  - Your husband can stay with you right up until we head to the OR. | 수술실로 가기 직전까지 남편분이 함께 계실 수 있어요
  - After that, he'll wait in the family lounge. | 그다음에는 가족 대기실에서 기다리실 거예요
  - We'll update him there during the surgery. | 수술 중에 거기서 소식을 전해 드릴게요
  - As soon as you're in recovery, we'll bring him to see you. | 회복실로 옮기시면 바로 남편분을 모셔올게요

## 5. 회복 과정 설명
- persona: James Carter (61y / Male) · role: patient
- tagline: After the surgery's over, what happens to me — where do I wake up?
- brief: 환자에게 수술 후 회복 흐름을 순서대로 안내하세요.
- goals: ['수술 후 회복 단계를 순서대로 설명한다', '환자가 이후 과정을 예측하도록 돕는다']
- keyPhrases: ["You'll wake up in the recovery room, or PACU, right after surgery.", 'A nurse will be watching you closely as the anesthesia wears off.', "Once you're stable and awake, we'll move you to your room."]

### 5.1 (keyPhrase) — 바뀐 필드: ko, chunks, decoy, distractorsKo
지금:
  en: A nurse will be watching you closely as the anesthesia wears off.
  ko: 마취가 풀리는 동안 간호사가 주의 깊게 계속 지켜볼 거예요.
  chunks: A nurse will be watching you / closely / as / the anesthesia wears off / .
  goal: 1 · tag: 관찰 안내 · icon: monitor
  why: wears off는 약 효과가 서서히 사라진다는 뜻이라 갑자기 깨는 게 아니라는 인상을 줘요. watching closely로 혼자 두지 않는다는 점이 전해져요.
  distractorsKo: ['마취가 시작되는 동안 간호사가 주의 깊게 계속 지켜볼 거예요.', '마취가 풀리는 동안 간호사가 주의 깊게 계속 기록할 거예요.']
  blank: closely ← ['closely', 'slowly', 'politely', 'openly']
  decoy: the anesthesia kicks in
    decoy@0: the anesthesia kicks in closely as the anesthesia wears off.
    decoy@1: A nurse will be watching you the anesthesia kicks in as the anesthesia wears off.
    decoy@2: A nurse will be watching you closely the anesthesia kicks in the anesthesia wears off.
    decoy@3: A nurse will be watching you closely as the anesthesia kicks in.
검토 B가 본 옛 값:
  en: A nurse will be watching you closely as the anesthesia wears off.
  ko: 마취가 풀리는 동안 간호사가 가까이서 계속 지켜볼 거예요.
  chunks: A nurse will be watching you / closely / as the anesthesia / wears off / .
  goal: 1 · tag: 관찰 안내 · icon: monitor
  why: wears off는 약 효과가 서서히 사라진다는 뜻이라 갑자기 깨는 게 아니라는 인상을 줘요. watching closely로 혼자 두지 않는다는 점이 전해져요.
  distractorsKo: ['마취가 시작되는 동안 간호사가 가까이서 계속 지켜볼 거예요.', '마취가 풀리는 동안 간호사가 가까이서 계속 기록할 거예요.']
  blank: closely ← ['closely', 'slowly', 'politely', 'openly']
  decoy: kicks in

### 5.4 — 바뀐 필드: chunks
지금:
  en: We'll let you know each step as it happens.
  ko: 각 단계가 진행될 때마다 알려 드릴게요.
  chunks: We'll / let you know / each step / as it happens / .
  goal: 2 · tag: 진행 공유 · icon: speech
  why: as it happens는 일이 일어나는 바로 그때 알려 준다는 뜻이라 갑작스러운 일이 없다는 안정감을 줘요. each step으로 단계마다 빠뜨리지 않겠다는 약속이에요.
  distractorsKo: ['각 단계가 끝날 때마다 알려 드릴게요.', '각 단계가 진행될 때마다 물어볼게요.']
  blank: step ← ['pill', 'step', 'meal', 'visitor']
  decoy: once it's over
    decoy@0: once it's over let you know each step as it happens.
    decoy@1: We'll once it's over each step as it happens.
    decoy@2: We'll let you know once it's over as it happens.
    decoy@3: We'll let you know each step once it's over.
검토 B가 본 옛 값:
  en: We'll let you know each step as it happens.
  ko: 각 단계가 진행될 때마다 알려 드릴게요.
  chunks: We'll let you / know / each step / as it happens / .
  goal: 2 · tag: 진행 공유 · icon: speech
  why: as it happens는 일이 일어나는 바로 그때 알려 준다는 뜻이라 갑작스러운 일이 없다는 안정감을 줘요. each step으로 단계마다 빠뜨리지 않겠다는 약속이에요.
  distractorsKo: ['각 단계가 끝날 때마다 알려 드릴게요.', '각 단계가 진행될 때마다 물어볼게요.']
  blank: step ← ['pill', 'step', 'meal', 'visitor']
  decoy: once it's over

### order 5 — 바뀜
지금: ko 회복 과정 설명 4문장 순서 · why 회복실에서 깨어난다고 말하고, 거기서 간호사가 지켜본다고 알린 뒤, 안정되면 병실로 옮긴다고 말하고, 각 단계를 그때그때 알려 주겠다고 맺어요.
  - You'll wake up in the recovery room right after surgery. | 수술 직후 회복실에서 깨어나실 거예요 | 깨어남
  - A nurse will be watching you closely there as the anesthesia wears off. | 마취가 풀리는 동안 거기서 간호사가 주의 깊게 지켜볼 거예요 | 관찰
  - Once you're stable and awake, we'll move you to your room. | 안정되고 깨어나시면 병실로 옮겨 드릴게요 | 이동
  - We'll let you know about each of those steps as they happen. | 그 단계들이 진행될 때마다 알려 드릴게요 | 공유
검토 B가 본 옛 order:
  - You'll wake up in the recovery room right after surgery. | 수술 직후 회복실에서 깨어나실 거예요
  - A nurse will be watching you closely there as the anesthesia wears off. | 마취가 풀리는 동안 거기서 간호사가 가까이서 지켜볼 거예요
  - Once you're stable and awake, we'll move you to your room. | 안정되고 깨어나시면 병실로 옮겨 드릴게요
  - We'll let you know about each of those steps as they happen. | 그 단계들이 진행될 때마다 알려 드릴게요

## 6. 통증 두려움 호소
- persona: Angela Reed (44y / Female) · role: patient
- tagline: I'm terrified of the pain afterward — I have such a low tolerance for it.
- brief: 수술 후 통증 관리 계획을 구체적으로 설명해 두려움을 낮추세요.
- goals: ['통증 관리 계획을 구체적으로 설명한다', '통증에 대한 두려움을 현실적으로 완화한다']
- keyPhrases: ['We have a clear plan to keep your pain under control.', "You'll be able to tell us your pain level, and we'll adjust the medication.", 'The goal is to keep you comfortable enough to rest and heal.']

### 6.4 — 바뀐 필드: chunks
지금:
  en: Please tell us the moment something starts to hurt.
  ko: 아프기 시작하는 순간 바로 말씀해 주세요.
  chunks: Please tell us / the moment / something / starts to hurt / .
  goal: 2 · tag: 통증 알리기 · icon: bell
  why: the moment는 그 순간 바로라는 뜻의 접속 표현이라 참지 말라는 요청이 돼요. starts to hurt로 심해지기 전 시작될 때 알리라고 구체적으로 짚어요.
  distractorsKo: ['가렵기 시작하는 순간 바로 말씀해 주세요.', '숨이 차기 시작하는 순간 바로 말씀해 주세요.']
  blank: hurt ← ['itch', 'hurt', 'smell', 'glow']
  decoy: to itch
    decoy@0: to itch the moment something starts to hurt.
    decoy@1: Please tell us to itch something starts to hurt.
    decoy@2: Please tell us the moment to itch starts to hurt.
    decoy@3: Please tell us the moment something to itch.
검토 B가 본 옛 값:
  en: Please tell us the moment something starts to hurt.
  ko: 아프기 시작하는 순간 바로 말씀해 주세요.
  chunks: Please tell us / the moment / something starts / to hurt / .
  goal: 2 · tag: 통증 알리기 · icon: bell
  why: the moment는 그 순간 바로라는 뜻의 접속 표현이라 참지 말라는 요청이 돼요. starts to hurt로 심해지기 전 시작될 때 알리라고 구체적으로 짚어요.
  distractorsKo: ['가렵기 시작하는 순간 바로 말씀해 주세요.', '숨이 차기 시작하는 순간 바로 말씀해 주세요.']
  blank: hurt ← ['itch', 'hurt', 'smell', 'glow']
  decoy: to itch

## 7. 마취 각성 못할까 두려움
- persona: Ellen Brooks (62y / Female) · role: patient
- tagline: What if I go under and I just... don't wake up again?
- brief: 마취팀이 계속 지켜본다는 것을 알리고, 위험에 대한 질문은 마취팀에 연결해 각성 두려움을 덜어 주세요.
- goals: ['마취팀이 계속 지켜본다는 사실을 쉬운 말로 알린다', '위험에 대한 질문은 마취팀에 연결한다']
- keyPhrases: ["The anesthesia team monitors you every second you're asleep.", 'Your anesthesia team can explain how they keep you safe.', "They're trained to help you wake up as smoothly as possible."]

### 7.0 (keyPhrase) — 바뀐 필드: ko, distractorsKo
지금:
  en: The anesthesia team monitors you every second you're asleep.
  ko: 잠드신 동안 마취팀이 매 순간 지켜봐요.
  chunks: The anesthesia team / monitors you / every second / you're asleep / .
  goal: 1 · tag: 감시 안심 · icon: monitor
  why: every second는 잠든 동안 한순간도 비지 않는다는 과장 없는 강조예요. monitors는 기계와 사람이 함께 상태를 계속 본다는 뜻의 동사예요.
  distractorsKo: ['잠드신 동안 마취팀이 매 순간 기록해요.', '깨어 계신 동안 마취팀이 매 순간 지켜봐요.']
  blank: monitors ← ['wakes', 'monitors', 'turns', 'bathes']
  decoy: you're awake
    decoy@0: you're awake monitors you every second you're asleep.
    decoy@1: The anesthesia team you're awake every second you're asleep.
    decoy@2: The anesthesia team monitors you you're awake you're asleep.
    decoy@3: The anesthesia team monitors you every second you're awake.
검토 B가 본 옛 값:
  en: The anesthesia team monitors you every second you're asleep.
  ko: 마취팀이 환자님이 잠든 매초를 감시하고 있어요.
  chunks: The anesthesia team / monitors you / every second / you're asleep / .
  goal: 1 · tag: 감시 안심 · icon: monitor
  why: every second는 잠든 동안 한순간도 비지 않는다는 과장 없는 강조예요. monitors는 기계와 사람이 함께 상태를 계속 본다는 뜻의 동사예요.
  distractorsKo: ['마취팀이 환자님이 잠든 매초를 기록하고 있어요.', '마취팀이 환자님이 깨어 있는 매초를 감시하고 있어요.']
  blank: monitors ← ['wakes', 'monitors', 'turns', 'bathes']
  decoy: you're awake

### 7.1 (keyPhrase) — 바뀐 필드: en, ko, chunks, goal, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: Your anesthesia team can explain how they keep you safe.
  ko: 마취팀이 어떻게 안전하게 지켜 드리는지 직접 설명해 드릴 수 있어요.
  chunks: Your anesthesia team / can explain / how / they keep you safe / .
  goal: 2 · tag: 설명 연결 · icon: speech
  why: can explain으로 안전에 대한 설명은 간호사가 대신 단정하지 않고 마취팀이 직접 하도록 이어 줘요. how they keep you safe는 '안전하다'고 못 박는 대신 그들이 무엇을 해서 지켜 주는지 들을 수 있다고 알려요.
  distractorsKo: ['마취팀이 어떻게 체온을 유지해 드리는지 직접 설명해 드릴 수 있어요.', '마취팀이 어떻게 안전하게 지켜 드리는지 직접 보여 드릴 수 있어요.']
  blank: safe ← ['busy', 'awake', 'safe', 'moving']
  decoy: why
    decoy@0: why can explain how they keep you safe.
    decoy@1: Your anesthesia team why how they keep you safe.
    decoy@2: Your anesthesia team can explain why they keep you safe.
    decoy@3: Your anesthesia team can explain how why.
검토 B가 본 옛 값:
  en: Modern anesthesia is very safe and carefully controlled.
  ko: 요즘 마취는 아주 안전하고 신중하게 조절돼요.
  chunks: Modern anesthesia is / very safe / and carefully / controlled / .
  goal: 1 · tag: 안전성 · icon: shield
  why: very safe는 완전 무위험이 아니라 매우 안전하다는 정도 표현이에요. 다만 마취의 위험을 설명하는 건 마취과 의사의 몫이라, 더 물으면 마취팀과 직접 이야기하도록 이어 줘요.
  distractorsKo: ['요즘 마취는 아주 빠르고 신중하게 조절돼요.', '요즘 마취는 아주 안전하고 신중하게 개발돼요.']
  blank: safe ← ['quick', 'heavy', 'safe', 'cheap']
  decoy: very new

### 7.2 (keyPhrase) — 바뀐 필드: en, ko, chunks, goal, why, decoy, distractorsKo, blank
지금:
  en: They're trained to help you wake up as smoothly as possible.
  ko: 그분들은 최대한 순조롭게 깨어나시도록 돕는 훈련을 받았어요.
  chunks: They're trained / to help you / wake up / as smoothly as possible / .
  goal: 1 · tag: 전문성 · icon: shield
  why: as smoothly as possible은 결과를 약속하지 않고 할 수 있는 만큼 순조롭게 돕는다는 뜻이에요. They're trained to help…로 깨어나는 일을 돕도록 훈련받은 사람들이 곁에 있다는 점을 말해요.
  distractorsKo: ['그분들은 최대한 순조롭게 잠드시도록 돕는 훈련을 받았어요.', '그분들은 최대한 빠르게 깨어나시도록 돕는 훈련을 받았어요.']
  blank: trained ← ['trained', 'paid', 'late', 'afraid']
  decoy: woke up
    decoy@0: woke up to help you wake up as smoothly as possible.
    decoy@1: They're trained woke up wake up as smoothly as possible.
    decoy@2: They're trained to help you woke up as smoothly as possible.
    decoy@3: They're trained to help you wake up woke up.
검토 B가 본 옛 값:
  en: Waking up smoothly is exactly what they're trained to ensure.
  ko: 순조롭게 깨어나도록 하는 게 바로 그들이 훈련받은 일이에요.
  chunks: Waking up smoothly / is exactly / what they're trained / to ensure / .
  goal: 2 · tag: 전문성 · icon: shield
  why: trained to ensure는 순조로운 각성이 우연이 아니라 그들이 훈련받은 일이라는 뜻이에요. 결과를 보장하는 말로 들릴 수 있어, 위험에 대한 질문은 마취팀이 답하도록 이어 줘요.
  distractorsKo: ['순조롭게 잠들도록 하는 게 바로 그들이 훈련받은 일이에요.', '순조롭게 깨어나도록 하는 게 바로 그들이 좋아하는 일이에요.']
  blank: trained ← ['trained', 'paid', 'asked', 'told']
  decoy: Falling asleep safely

### 7.3 — 바뀐 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: I can ask the anesthesia team to come talk with you about it.
  ko: 마취팀이 와서 그 이야기를 직접 해 드리도록 부탁할 수 있어요.
  chunks: I can ask / the anesthesia team / to come talk with you / about it / .
  goal: 2 · tag: 마취팀 연결 · icon: speech
  why: I can ask…로 마취 위험의 설명은 간호사가 하지 않고 마취팀이 직접 하도록 이어 주겠다고 말해요. 위험이 얼마나 되는지는 마취과의 몫이에요.
  distractorsKo: ['마취팀이 전화로 그 이야기를 직접 해 드리도록 부탁할 수 있어요.', '마취팀이 와서 그 이야기를 가족분께 해 드리도록 부탁할 수 있어요.']
  blank: ask ← ['force', 'forbid', 'require', 'ask']
  decoy: about the schedule
    decoy@0: about the schedule the anesthesia team to come talk with you about it.
    decoy@1: I can ask about the schedule to come talk with you about it.
    decoy@2: I can ask the anesthesia team about the schedule about it.
    decoy@3: I can ask the anesthesia team to come talk with you about the schedule.
검토 B가 본 옛 값:
  en: Not waking up is extremely rare with modern monitoring.
  ko: 다시 깨어나지 못하는 건 요즘 감시 체계에서 극히 드물어요.
  chunks: Not waking up / is extremely rare / with modern / monitoring / .
  goal: 2 · tag: 가능성 · icon: shield
  why: extremely rare는 불가능하다고 단정하지 않는 정도 표현이고, with modern monitoring이 그 근거예요. 위험이 얼마나 드문지 더 묻는다면 마취과 의사가 설명하도록 이어 줘요.
  distractorsKo: ['마취 중에 눈을 뜨는 건 요즘 감시 체계에서 극히 드물어요.', '궁금한 건 마취과 선생님께 직접 여쭤봐도 돼요.']
  blank: rare ← ['slow', 'late', 'bright', 'rare']
  decoy: is extremely slow

### 7.4 — 바뀐 필드: chunks
지금:
  en: Someone is always watching your heart and your breathing.
  ko: 누군가는 항상 심장과 호흡을 지켜보고 있어요.
  chunks: Someone / is always watching / your heart / and your breathing / .
  goal: 1 · tag: 계속 감시 · icon: monitor
  why: always는 사람이 교대로 빈틈없이 본다는 점을 한 단어로 보여 줘요. 심장과 호흡을 짚어 말하면 무엇을 보는지 구체적으로 전해져요.
  distractorsKo: ['수술이 끝나면 곧바로 회복실로 옮겨 드려요.', '깨어나시면 회복실에서 간호사가 살펴봐요.']
  blank: heart ← ['hands', 'heart', 'face', 'feet']
  decoy: the screens
    decoy@0: the screens is always watching your heart and your breathing.
    decoy@1: Someone the screens your heart and your breathing.
    decoy@2: Someone is always watching the screens and your breathing.
    decoy@3: Someone is always watching your heart the screens.
검토 B가 본 옛 값:
  en: Someone is always watching your heart and your breathing.
  ko: 누군가는 항상 심장과 호흡을 지켜보고 있어요.
  chunks: Someone is always watching / your heart / and your / breathing / .
  goal: 1 · tag: 계속 감시 · icon: monitor
  why: always는 사람이 교대로 빈틈없이 본다는 점을 한 단어로 보여 줘요. 심장과 호흡을 짚어 말하면 무엇을 보는지 구체적으로 전해져요.
  distractorsKo: ['수술이 끝나면 곧바로 회복실로 옮겨 드려요.', '깨어나시면 회복실에서 간호사가 살펴봐요.']
  blank: heart ← ['hands', 'heart', 'face', 'feet']
  decoy: the screens

### order 7 — 바뀜
지금: ko 마취 두려움 안심 4문장 순서 · why 마취팀이 잠든 동안 매 순간 지켜본다고 시작하고, 심장과 호흡을 본다고 구체화한 뒤, 그렇게 지켜보는 것이 안전을 지키는 방법이라고 잇고, 자세한 이야기는 마취과 선생님이 직접 한다고 맺어요.
  - The anesthesia team monitors you every second you're asleep. | 잠드신 동안 마취팀이 매 순간 지켜봐요 | 감시
  - They're always watching your heart and your breathing. | 그분들은 항상 심장과 호흡을 지켜보고 있어요 | 구체
  - Watching that closely is how they keep you safe. | 그렇게 주의 깊게 지켜보는 게 환자님을 안전하게 지키는 방법이에요 | 이유
  - Your anesthesiologist will talk with you about all of this before surgery. | 수술 전에 마취과 선생님이 이 모든 걸 직접 이야기해 드릴 거예요 | 연결
검토 B가 본 옛 order:
  - The anesthesia team monitors you every second you're asleep. | 마취팀이 잠든 매초를 감시하고 있어요
  - They're always watching your heart and your breathing. | 그분들은 항상 심장과 호흡을 지켜보고 있어요
  - Watching that closely is how they keep you safe. | 그렇게 가까이 지켜보는 게 환자님을 안전하게 지키는 방법이에요
  - Your anesthesiologist will talk with you about all of this before surgery. | 수술 전에 마취과 선생님이 이 모든 걸 직접 이야기해 드릴 거예요

## 8. 이전 나쁜 수술 경험
- persona: Patricia Nolan (58y / Female) · role: patient
- tagline: Last time I had surgery, I woke up in so much pain and no one listened to me.
- brief: 과거의 부정적 수술 경험을 반영하며 이번에는 다르게 지지하세요.
- goals: ['과거의 부정적 경험을 경청하고 인정한다', '이번 경험에 대한 신뢰를 형성한다']
- keyPhrases: ['That sounds like a really frightening experience last time.', 'Thank you for telling me — it helps us take better care of you.', "We'll listen to you closely and stay ahead of your pain this time."]

### 8.0 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: That sounds like a really frightening experience last time.
  ko: 지난번엔 정말 무서운 경험이셨겠어요.
  chunks: That sounds / like / a really frightening experience / last time / .
  goal: 1 · tag: 공감 · icon: faceWorried
  why: That sounds like…는 환자 이야기를 듣고 느낌을 짐작해 돌려주는 공감 화법이에요. really frightening으로 감정의 크기를 낮추지 않고 인정해요.
  distractorsKo: ['지난번엔 정말 아픈 경험이셨겠어요.', '지난번엔 정말 외로운 경험이셨겠어요.']
  blank: last ← ['last', 'next', 'this', 'every']
  decoy: next time
    decoy@0: next time like a really frightening experience last time.
    decoy@1: That sounds next time a really frightening experience last time.
    decoy@2: That sounds like next time last time.
    decoy@3: That sounds like a really frightening experience next time.
검토 B가 본 옛 값:
  en: That sounds like a really frightening experience last time.
  ko: 지난번엔 정말 무서운 경험이셨겠어요.
  chunks: That sounds / like a really frightening / experience / last time / .
  goal: 1 · tag: 공감 · icon: faceWorried
  why: That sounds like…는 환자 이야기를 듣고 느낌을 짐작해 돌려주는 공감 화법이에요. really frightening으로 감정의 크기를 낮추지 않고 인정해요.
  distractorsKo: ['지난번엔 정말 아픈 경험이셨겠어요.', '지난번엔 정말 외로운 경험이셨겠어요.']
  blank: last ← ['last', 'next', 'this', 'every']
  decoy: next time

### 8.2 (keyPhrase) — 바뀐 필드: ko, chunks, distractorsKo
지금:
  en: We'll listen to you closely and stay ahead of your pain this time.
  ko: 귀 기울여 잘 듣고, 이번에는 통증이 심해지기 전에 미리 대비할게요.
  chunks: We'll listen to you / closely / and stay ahead of your pain / this time / .
  goal: 2 · tag: 약속 · icon: shield
  why: stay ahead of your pain은 아프다고 말한 뒤에 쫓아가지 않고 먼저 대비한다는 뜻이에요. this time이 지난번 경험과 달라질 것임을 짚어요.
  distractorsKo: ['귀 기울여 잘 지켜보고, 이번에는 통증이 심해지기 전에 미리 대비할게요.', '귀 기울여 잘 듣고, 이번에는 통증이 심해지기 전에 미리 설명할게요.']
  blank: ahead ← ['out', 'clear', 'ahead', 'outside']
  decoy: quietly
    decoy@0: quietly closely and stay ahead of your pain this time.
    decoy@1: We'll listen to you quietly and stay ahead of your pain this time.
    decoy@2: We'll listen to you closely quietly this time.
    decoy@3: We'll listen to you closely and stay ahead of your pain quietly.
검토 B가 본 옛 값:
  en: We'll listen to you closely and stay ahead of your pain this time.
  ko: 저희가 가까이서 귀 기울이고 통증보다 한발 앞서 대비할게요.
  chunks: We'll listen to you / closely / and stay ahead / of your pain this time / .
  goal: 2 · tag: 약속 · icon: shield
  why: stay ahead of your pain은 아프다고 말한 뒤에 쫓아가지 않고 먼저 대비한다는 뜻이에요. this time이 지난번 경험과 달라질 것임을 짚어요.
  distractorsKo: ['저희가 가까이서 지켜보고 통증보다 한발 앞서 대비할게요.', '저희가 가까이서 귀 기울이고 통증보다 한발 앞서 설명할게요.']
  blank: ahead ← ['out', 'clear', 'ahead', 'outside']
  decoy: quietly

### 8.4 — 바뀐 필드: chunks
지금:
  en: I'm going to check on your pain often today.
  ko: 오늘은 통증을 자주 확인하러 올게요.
  chunks: I'm going to / check on your pain / often / today / .
  goal: 2 · tag: 통증 확인 · icon: bell
  why: I'm going to…는 이미 정해진 계획을 알리는 말투라 약속에 무게가 실려요. often today로 빈도와 기간을 함께 밝혀요.
  distractorsKo: ['오늘은 통증을 먼저 확인하러 올게요.', '오늘은 통증이 있으면 언제든 불러 주셔도 돼요.']
  blank: often ← ['often', 'loudly', 'quietly', 'politely']
  decoy: tonight
    decoy@0: tonight check on your pain often today.
    decoy@1: I'm going to tonight often today.
    decoy@2: I'm going to check on your pain tonight today.
    decoy@3: I'm going to check on your pain often tonight.
검토 B가 본 옛 값:
  en: I'm going to check on your pain often today.
  ko: 오늘은 통증을 자주 확인하러 올게요.
  chunks: I'm going to check / on your pain / often / today / .
  goal: 2 · tag: 통증 확인 · icon: bell
  why: I'm going to…는 이미 정해진 계획을 알리는 말투라 약속에 무게가 실려요. often today로 빈도와 기간을 함께 밝혀요.
  distractorsKo: ['오늘은 통증을 먼저 확인하러 올게요.', '오늘은 통증이 있으면 언제든 불러 주셔도 돼요.']
  blank: often ← ['often', 'loudly', 'quietly', 'politely']
  decoy: tonight

### order 8 — 바뀜
지금: ko 이전 나쁜 경험 응대 4문장 순서 · why 지난 경험에 먼저 공감하고, 이번에는 귀 기울이며 통증보다 앞서 대비하겠다고 약속한 뒤, 그 약속을 자주 확인하러 오는 것으로 구체화하고, 들를 때마다 솔직하게 말해 달라고 청해요.
  - That sounds like a really frightening experience last time. | 지난번엔 정말 무서운 경험이셨겠어요 | 공감
  - This time, we'll listen to you closely and stay ahead of your pain. | 이번에는 귀 기울여 잘 듣고, 통증이 심해지기 전에 미리 대비할게요 | 약속
  - That means I'll check on your pain often today. | 그러니 오늘은 통증을 자주 확인하러 올게요 | 실행
  - Each time I come by, tell me honestly how much it hurts. | 제가 들를 때마다 얼마나 아픈지 솔직하게 말씀해 주세요 | 요청
검토 B가 본 옛 order:
  - That sounds like a really frightening experience last time. | 지난번엔 정말 무서운 경험이셨겠어요
  - This time, we'll listen to you closely and stay ahead of your pain. | 이번에는 가까이서 귀 기울이고 통증보다 앞서 대비할게요
  - That means I'll check on your pain often today. | 그러니 오늘은 통증을 자주 확인하러 올게요
  - Each time I come by, tell me honestly how much it hurts. | 제가 들를 때마다 얼마나 아픈지 솔직하게 말씀해 주세요

## 9. 종교·문화적 요구
- persona: Omar Farah (45y / Male) · role: patient
- tagline: Before surgery, I need a moment to pray — is that something you can allow?
- brief: 환자의 종교적 문화적 요구를 존중하며 배려하세요.
- goals: ['환자의 종교적 문화적 요구를 존중한다', '가능한 범위에서 요구를 수용한다']
- keyPhrases: ['Of course — please take the time you need to pray.', 'Is there anything I can do to make that easier for you?', "We want to respect what's important to you today."]

### 9.3 — 바뀐 필드: ko, distractorsKo
지금:
  en: Please let me know if you'd like some privacy to pray.
  ko: 기도하실 때 혼자 계실 공간이 필요하면 알려 주세요.
  chunks: Please let me know / if you'd like / some privacy / to pray / .
  goal: 2 · tag: 사생활 제안 · icon: lock
  why: if you'd like는 원하시면이라는 선택권을 환자에게 줘요. some privacy는 구체적인 방법을 정해 두지 않고 환자가 바라는 만큼을 말하게 해요.
  distractorsKo: ['기도하실 때 함께할 분이 필요하면 알려 주세요.', '독서하실 때 혼자 계실 공간이 필요하면 알려 주세요.']
  blank: privacy ← ['music', 'blankets', 'pillows', 'privacy']
  decoy: some music
    decoy@0: some music if you'd like some privacy to pray.
    decoy@1: Please let me know some music some privacy to pray.
    decoy@2: Please let me know if you'd like some music to pray.
    decoy@3: Please let me know if you'd like some privacy some music.
검토 B가 본 옛 값:
  en: Please let me know if you'd like some privacy to pray.
  ko: 기도하실 때 사생활이 필요하면 알려 주세요.
  chunks: Please let me know / if you'd like / some privacy / to pray / .
  goal: 2 · tag: 사생활 제안 · icon: lock
  why: if you'd like는 원하시면이라는 선택권을 환자에게 줘요. some privacy는 구체적인 방법을 정해 두지 않고 환자가 바라는 만큼을 말하게 해요.
  distractorsKo: ['기도하실 때 조명이 필요하면 알려 주세요.', '독서하실 때 사생활이 필요하면 알려 주세요.']
  blank: privacy ← ['music', 'blankets', 'pillows', 'privacy']
  decoy: some music

### order 9 — 바뀜
지금: ko 종교적 요구 응대 4문장 순서 · why 기도할 시간을 흔쾌히 허락하고, 더 편하게 할 방법을 물은 뒤, 그 예로 혼자 계실 공간을 마련해 줄 수 있다고 하고, 신념이 치료만큼 중요하다고 이유를 밝혀요.
  - Of course — please take the time you need to pray. | 물론이죠 — 기도하는 데 필요한 시간을 가지세요 | 수락
  - Is there anything I can do to make that easier for you? | 그걸 더 편하게 해 드리려면 제가 뭘 하면 될까요? | 제안
  - For example, I can give you some privacy for it. | 예를 들면, 기도하실 때 혼자 계실 공간을 마련해 드릴 수 있어요 | 공간
  - That's because your beliefs matter to us just as much as your care. | 환자님의 신념도 치료만큼 저희에게 중요하기 때문이에요 | 이유
검토 B가 본 옛 order:
  - Of course — please take the time you need to pray. | 물론이죠 — 기도하는 데 필요한 시간을 가지세요
  - Is there anything I can do to make that easier for you? | 그걸 더 편하게 해 드리려면 제가 뭘 하면 될까요?
  - For example, I can give you some privacy for it. | 예를 들면, 기도하실 수 있게 사생활을 지켜 드릴 수 있어요
  - That's because your beliefs matter to us just as much as your care. | 환자님의 신념도 치료만큼 저희에게 중요하기 때문이에요

## 10. 정보 과다 요구 환자
- persona: Kevin Walsh (35y / Male) · role: patient
- tagline: I've read everything online and I need to know every single detail before I agree to this.
- brief: 정보를 과하게 요구하는 환자에게 수준을 조절하며 응대하세요.
- goals: ['정보 요구 수준을 적절히 조절한다', '핵심 정보에 집중하도록 안내한다']
- keyPhrases: ["I can tell you've done a lot of research — that's good.", 'Let me focus on what matters most for you today.', 'Your surgeon can answer the more detailed medical questions.']

### 10.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Let me focus on what matters most for you today.
  ko: 오늘은 환자님께 가장 중요한 것에 집중할게요.
  chunks: Let me focus / on what matters most / for you / today / .
  goal: 2 · tag: 초점 맞추기 · icon: compass
  why: Let me는 환자의 허락을 구하는 형태라 말을 자르는 느낌을 줄여요. what matters most로 모든 정보를 줄 수 없는 이유를 비난 없이 우선순위로 바꿔 말해요.
  distractorsKo: ['오늘은 환자님께 가장 어려운 것에 집중할게요.', '오늘은 의사 선생님께 가장 중요한 것에 집중할게요.']
  blank: matters ← ['changes', 'matters', 'costs', 'hurts']
  decoy: tomorrow
    decoy@0: tomorrow on what matters most for you today.
    decoy@1: Let me focus tomorrow for you today.
    decoy@2: Let me focus on what matters most tomorrow today.
    decoy@3: Let me focus on what matters most for you tomorrow.
검토 B가 본 옛 값:
  en: Let me focus on what matters most for you today.
  ko: 오늘은 환자님께 가장 중요한 것에 집중할게요.
  chunks: Let me focus / on what matters / most for you / today / .
  goal: 2 · tag: 초점 맞추기 · icon: compass
  why: Let me는 환자의 허락을 구하는 형태라 말을 자르는 느낌을 줄여요. what matters most로 모든 정보를 줄 수 없는 이유를 비난 없이 우선순위로 바꿔 말해요.
  distractorsKo: ['오늘은 환자님께 가장 어려운 것에 집중할게요.', '오늘은 의사 선생님께 가장 중요한 것에 집중할게요.']
  blank: matters ← ['changes', 'matters', 'costs', 'hurts']
  decoy: tomorrow

### 10.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Your surgeon can answer the more detailed medical questions.
  ko: 더 자세한 의학적 질문은 집도의가 답해 드릴 수 있어요.
  chunks: Your surgeon / can answer / the more detailed / medical questions / .
  goal: 2 · tag: 역할 안내 · icon: scalpel
  why: the more detailed는 모든 질문이 아니라 더 깊은 질문을 구분해 간호사의 선을 부드럽게 그어요. Your surgeon으로 누가 답해 줄지 사람을 지정해 줘요.
  distractorsKo: ['더 자세한 비용 질문은 집도의가 답해 드릴 수 있어요.', '더 자세한 의학적 질문은 집도의가 적어 드릴 수 있어요.']
  blank: detailed ← ['detailed', 'basic', 'routine', 'common']
  decoy: medical bills
    decoy@0: medical bills can answer the more detailed medical questions.
    decoy@1: Your surgeon medical bills the more detailed medical questions.
    decoy@2: Your surgeon can answer medical bills medical questions.
    decoy@3: Your surgeon can answer the more detailed medical bills.
검토 B가 본 옛 값:
  en: Your surgeon can answer the more detailed medical questions.
  ko: 더 자세한 의학적 질문은 집도의가 답해 드릴 수 있어요.
  chunks: Your surgeon can answer / the more / detailed medical / questions / .
  goal: 2 · tag: 역할 안내 · icon: scalpel
  why: the more detailed는 모든 질문이 아니라 더 깊은 질문을 구분해 간호사의 선을 부드럽게 그어요. Your surgeon으로 누가 답해 줄지 사람을 지정해 줘요.
  distractorsKo: ['더 자세한 비용 질문은 집도의가 답해 드릴 수 있어요.', '더 자세한 의학적 질문은 집도의가 적어 드릴 수 있어요.']
  blank: detailed ← ['detailed', 'basic', 'routine', 'common']
  decoy: bills

## 11. 침묵·회피 불안 환자
- persona: Thomas Grant (52y / Male) · role: patient
- tagline: I'm fine. I don't really want to talk about it.
- brief: 말이 없고 회피하는 환자의 비언어적 불안을 알아차리세요.
- goals: ['비언어적 불안 신호를 알아차린다', '압박 없이 신뢰를 형성한다']
- keyPhrases: ["You seem a little quiet — that's okay.", 'I noticed your hands are shaking a bit.', "I'm here whenever you feel like talking."]

### 11.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: I'm here whenever you feel like talking.
  ko: 이야기하고 싶어지시면 언제든 제가 여기 있을게요.
  chunks: I'm here / whenever / you feel like talking / .
  goal: 2 · tag: 대화 초대 · icon: speech
  why: whenever는 시간 제한을 두지 않아 재촉하지 않는다는 뜻이에요. feel like talking은 말해야 한다가 아니라 말하고 싶을 때에 방점을 둬요.
  distractorsKo: ['쉬고 싶어지시면 언제든 제가 여기 있을게요.', '이야기하고 싶어지시면 언제든 제가 문 앞에 있을게요.']
  blank: talking ← ['talking', 'resting', 'walking', 'reading']
  decoy: you feel like resting
    decoy@0: you feel like resting whenever you feel like talking.
    decoy@1: I'm here you feel like resting you feel like talking.
    decoy@2: I'm here whenever you feel like resting.
검토 B가 본 옛 값:
  en: I'm here whenever you feel like talking.
  ko: 이야기하고 싶어지시면 언제든 제가 여기 있을게요.
  chunks: I'm here / whenever you feel / like talking / .
  goal: 2 · tag: 대화 초대 · icon: speech
  why: whenever는 시간 제한을 두지 않아 재촉하지 않는다는 뜻이에요. feel like talking은 말해야 한다가 아니라 말하고 싶을 때에 방점을 둬요.
  distractorsKo: ['쉬고 싶어지시면 언제든 제가 여기 있을게요.', '이야기하고 싶어지시면 언제든 제가 문 앞에 있을게요.']
  blank: talking ← ['talking', 'resting', 'walking', 'reading']
  decoy: like resting

## 12. 소아 놀이 통한 안심
- persona: Mia Sullivan (7y / Female) · role: patient
- tagline: Is the sleepy air going to hurt? I don't want a shot.
- brief: 소아 환자에게 발달 단계에 맞춰 놀이로 안심시키세요.
- goals: ['발달 단계에 맞는 언어로 소통한다', '놀이를 활용해 두려움을 낮춘다']
- keyPhrases: ["The sleepy air smells a little funny, but it doesn't hurt at all.", 'You can hold your teddy bear the whole time.', "Let's pretend we're blowing up a big balloon together."]

### 12.0 (keyPhrase) — 바뀐 필드: ko, chunks, distractorsKo
지금:
  en: The sleepy air smells a little funny, but it doesn't hurt at all.
  ko: 잠 오는 공기는 냄새가 좀 이상하지만, 전혀 아프지 않아요.
  chunks: The sleepy air smells / a little funny / , but / it doesn't hurt at all / .
  goal: 1 · tag: 마취 설명 · icon: baby
  why: sleepy air는 마취 가스를 아이가 아는 말로 바꾼 표현이에요. but it doesn't hurt로 냄새라는 낯선 감각 뒤에 아프지 않다는 사실을 붙여 불안을 줄여요.
  distractorsKo: ['잠 오는 공기는 냄새가 좀 달콤하지만, 전혀 아프지 않아요.', '잠 오는 공기는 냄새가 좀 이상하지만, 전혀 시끄럽지 않아요.']
  blank: air ← ['juice', 'air', 'soap', 'paint']
  decoy: a little cold
    decoy@0: a little cold a little funny, but it doesn't hurt at all.
    decoy@1: The sleepy air smells a little cold, but it doesn't hurt at all.
    decoy@2: The sleepy air smells a little funny a little cold it doesn't hurt at all.
    decoy@3: The sleepy air smells a little funny, but a little cold.
검토 B가 본 옛 값:
  en: The sleepy air smells a little funny, but it doesn't hurt at all.
  ko: 졸린 공기는 냄새가 좀 이상하지만 전혀 아프지 않아요.
  chunks: The sleepy air smells / a little funny / , but it doesn't / hurt at all / .
  goal: 1 · tag: 마취 설명 · icon: baby
  why: sleepy air는 마취 가스를 아이가 아는 말로 바꾼 표현이에요. but it doesn't hurt로 냄새라는 낯선 감각 뒤에 아프지 않다는 사실을 붙여 불안을 줄여요.
  distractorsKo: ['졸린 공기는 냄새가 좀 달콤하지만 전혀 아프지 않아요.', '졸린 공기는 냄새가 좀 이상하지만 전혀 시끄럽지 않아요.']
  blank: air ← ['juice', 'air', 'soap', 'paint']
  decoy: a little cold

### 12.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: You can hold your teddy bear the whole time.
  ko: 계속 곰인형을 안고 있어도 돼요.
  chunks: You / can hold / your teddy bear / the whole time / .
  goal: 2 · tag: 안심 물건 · icon: baby
  why: You can…은 허락의 말이라 아이가 규칙을 어길까 걱정하지 않게 해요. the whole time으로 도중에 빼앗기지 않는다는 점을 알려 줘요.
  distractorsKo: ['계속 곰인형을 쓰다듬어도 돼요.', '계속 토끼인형을 안고 있어도 돼요.']
  blank: hold ← ['feed', 'hold', 'wash', 'break']
  decoy: your toy truck
    decoy@0: your toy truck can hold your teddy bear the whole time.
    decoy@1: You your toy truck your teddy bear the whole time.
    decoy@2: You can hold your toy truck the whole time.
    decoy@3: You can hold your teddy bear your toy truck.
검토 B가 본 옛 값:
  en: You can hold your teddy bear the whole time.
  ko: 계속 곰인형을 안고 있어도 돼요.
  chunks: You can hold / your teddy bear / the whole / time / .
  goal: 2 · tag: 안심 물건 · icon: baby
  why: You can…은 허락의 말이라 아이가 규칙을 어길까 걱정하지 않게 해요. the whole time으로 도중에 빼앗기지 않는다는 점을 알려 줘요.
  distractorsKo: ['계속 곰인형을 쓰다듬어도 돼요.', '계속 토끼인형을 안고 있어도 돼요.']
  blank: hold ← ['feed', 'hold', 'wash', 'break']
  decoy: your toy truck

### order 12 — 바뀜
지금: ko 소아 놀이 안심 4문장 순서 · why 잠 오는 공기가 아프지 않다고 먼저 알려 주고, 숨 쉬는 동안 인형을 안아도 된다고 한 뒤, 인형을 안은 채 그 공기를 풍선 불기로 바꿔 놀이로 만들고, 낮잠 뒤의 보상으로 맺어요.
  - The sleepy air smells a little funny, but it doesn't hurt at all. | 잠 오는 공기는 냄새가 좀 이상하지만 전혀 아프지 않아요 | 설명
  - You can hold your teddy bear while you breathe it in. | 그걸 들이마시는 동안 곰인형을 안고 있어도 돼요 | 허락
  - While you hug it, let's pretend that air is a big balloon. | 곰인형을 안은 채로, 그 공기가 큰 풍선이라고 해 봐요 | 놀이
  - After your nap, your favorite toy will be waiting for you. | 낮잠에서 깨면 제일 좋아하는 장난감이 기다리고 있을 거예요 | 보상
검토 B가 본 옛 order:
  - The sleepy air smells a little funny, but it doesn't hurt at all. | 졸린 공기는 냄새가 좀 이상하지만 전혀 아프지 않아요
  - You can hold your teddy bear while you breathe it in. | 그걸 들이마시는 동안 곰인형을 안고 있어도 돼요
  - While you hug it, let's pretend that air is a big balloon. | 곰인형을 안은 채로, 그 공기가 큰 풍선이라고 해 봐요
  - After your nap, your favorite toy will be waiting for you. | 낮잠에서 깨면 제일 좋아하는 장난감이 기다리고 있을 거예요

## 13. 통역 통한 불안 완화
- persona: Rosa Morales (55y / Female) · role: patient
- tagline: I don't understand much English — I'm scared and I need someone to explain.
- brief: 통역을 통해 언어 장벽이 있는 환자를 정서적으로 지지하세요.
- goals: ['통역을 활용해 정확히 소통한다', '언어 장벽 속에서 정서적으로 지지한다']
- keyPhrases: ["I'm going to bring an interpreter so we understand each other clearly.", "Please take your time — we're in no rush.", 'I want to make sure you feel safe and informed.']

### 13.0 (keyPhrase) — 바뀐 필드: chunks, blank
지금:
  en: I'm going to bring an interpreter so we understand each other clearly.
  ko: 통역사를 모셔와서 서로 명확하게 이해할 수 있게 할게요.
  chunks: I'm going to bring / an interpreter / so we understand each other / clearly / .
  goal: 1 · tag: 통역 연결 · icon: speech
  why: I'm going to는 이미 정한 행동을 알리는 말이라 환자가 요청할 필요가 없게 해요. so we understand each other는 통역의 목적을 서로로 말해 환자 탓이 아니게 해요.
  distractorsKo: ['통역사를 모셔와서 서로 빠르게 이해할 수 있게 할게요.', '통역사를 모셔와서 서로 편하게 이해할 수 있게 할게요.']
  blank: clearly ← ['barely', 'rarely', 'loudly', 'clearly']
  decoy: a clipboard
    decoy@0: a clipboard an interpreter so we understand each other clearly.
    decoy@1: I'm going to bring a clipboard so we understand each other clearly.
    decoy@2: I'm going to bring an interpreter a clipboard clearly.
    decoy@3: I'm going to bring an interpreter so we understand each other a clipboard.
검토 B가 본 옛 값:
  en: I'm going to bring an interpreter so we understand each other clearly.
  ko: 통역사를 모셔와서 서로 명확하게 이해할 수 있게 할게요.
  chunks: I'm going to bring / an interpreter / so we understand / each other clearly / .
  goal: 1 · tag: 통역 연결 · icon: speech
  why: I'm going to는 이미 정한 행동을 알리는 말이라 환자가 요청할 필요가 없게 해요. so we understand each other는 통역의 목적을 서로로 말해 환자 탓이 아니게 해요.
  distractorsKo: ['통역사를 모셔와서 서로 빠르게 이해할 수 있게 할게요.', '통역사를 모셔와서 서로 편하게 이해할 수 있게 할게요.']
  blank: interpreter ← ['umbrella', 'ice pack', 'extra chair', 'interpreter']
  decoy: a clipboard

### 13.1 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Please take your time — we're in no rush.
  ko: 천천히 하세요 — 저희는 서두르지 않아요.
  chunks: Please take / your time / — we're / in no rush / .
  goal: 2 · tag: 여유 주기 · icon: coffee
  why: take your time은 대답을 재촉하지 않겠다는 관용 표현이에요. we're in no rush를 덧붙여 지켜보는 쪽도 급하지 않다는 점을 밝혀요.
  distractorsKo: ['천천히 앉으세요 — 저희는 서두르지 않아요.', '천천히 하세요 — 저희는 여기 있어요.']
  blank: rush ← ['rush', 'trouble', 'debt', 'doubt']
  decoy: in the lobby
    decoy@0: in the lobby your time — we're in no rush.
    decoy@1: Please take in the lobby — we're in no rush.
    decoy@2: Please take your time in the lobby in no rush.
    decoy@3: Please take your time — we're in the lobby.
검토 B가 본 옛 값:
  en: Please take your time — we're in no rush.
  ko: 천천히 하세요 — 저희는 서두르지 않아요.
  chunks: Please take / your time / — we're in / no rush / .
  goal: 2 · tag: 여유 주기 · icon: coffee
  why: take your time은 대답을 재촉하지 않겠다는 관용 표현이에요. we're in no rush를 덧붙여 지켜보는 쪽도 급하지 않다는 점을 밝혀요.
  distractorsKo: ['천천히 앉으세요 — 저희는 서두르지 않아요.', '천천히 하세요 — 저희는 여기 있어요.']
  blank: rush ← ['rush', 'trouble', 'debt', 'doubt']
  decoy: the lobby

### 13.2 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: I want to make sure you feel safe and informed.
  ko: 환자님이 안전하고 잘 안내받았다고 느끼셨으면 해요.
  chunks: I want to / make sure / you feel / safe and informed / .
  goal: 2 · tag: 목표 공유 · icon: shield
  why: make sure you feel은 환자가 느끼는 것을 기준 삼겠다는 뜻이라 환자 입장에서 평가해요. safe and informed로 안전감과 정보 이해를 함께 짚어요.
  distractorsKo: ['환자님이 편안하고 잘 안내받았다고 느끼셨으면 해요.', '환자님이 안전하고 잘 대접받았다고 느끼셨으면 해요.']
  blank: informed ← ['rushed', 'informed', 'pressured', 'sleepy']
  decoy: rested and ready
    decoy@0: rested and ready make sure you feel safe and informed.
    decoy@1: I want to rested and ready you feel safe and informed.
    decoy@2: I want to make sure rested and ready safe and informed.
    decoy@3: I want to make sure you feel rested and ready.
검토 B가 본 옛 값:
  en: I want to make sure you feel safe and informed.
  ko: 환자님이 안전하고 잘 안내받았다고 느끼셨으면 해요.
  chunks: I want to make / sure you feel / safe and / informed / .
  goal: 2 · tag: 목표 공유 · icon: shield
  why: make sure you feel은 환자가 느끼는 것을 기준 삼겠다는 뜻이라 환자 입장에서 평가해요. safe and informed로 안전감과 정보 이해를 함께 짚어요.
  distractorsKo: ['환자님이 편안하고 잘 안내받았다고 느끼셨으면 해요.', '환자님이 안전하고 잘 대접받았다고 느끼셨으면 해요.']
  blank: informed ← ['rushed', 'informed', 'pressured', 'sleepy']
  decoy: rested and ready

### 13.3 — 바뀐 필드: en, ko, chunks, tag, why, distractorsKo
지금:
  en: I'll explain everything, and the interpreter will tell you in your language.
  ko: 제가 모두 설명하면 통역사가 환자분 언어로 전해 드릴 거예요.
  chunks: I'll explain / everything / , and the interpreter / will tell you / in your language / .
  goal: 1 · tag: 통역 역할 · icon: speech
  why: I'll explain everything으로 설명하는 사람은 간호사이고, the interpreter will tell you는 통역사가 그 말을 환자의 언어로 옮기는 역할이라는 뜻이에요. 통역사가 따로 설명한다고 하면 내용이 달라질 수 있어요.
  distractorsKo: ['제가 모두 설명하면 통역사가 환자분 언어로 읽어 드릴 거예요.', '제가 핵심만 설명하면 통역사가 환자분 언어로 전해 드릴 거예요.']
  blank: language ← ['handwriting', 'chart', 'accent', 'language']
  decoy: in writing
    decoy@0: in writing everything, and the interpreter will tell you in your language.
    decoy@1: I'll explain in writing, and the interpreter will tell you in your language.
    decoy@2: I'll explain everything in writing will tell you in your language.
    decoy@3: I'll explain everything, and the interpreter in writing in your language.
    decoy@4: I'll explain everything, and the interpreter will tell you in writing.
검토 B가 본 옛 값:
  en: The interpreter will explain everything in your language.
  ko: 통역사가 환자님의 언어로 전부 설명해 드릴 거예요.
  chunks: The interpreter will explain / everything / in your language / .
  goal: 1 · tag: 통역 범위 · icon: speech
  why: everything은 중요한 부분만이 아니라 전부를 통역한다는 약속이에요. in your language로 환자가 이해하는 언어로 듣게 한다는 점을 밝혀요.
  distractorsKo: ['통역사가 환자님의 언어로 전부 읽어 드릴 거예요.', '통역사가 천천히 전부 설명해 드릴 거예요.']
  blank: language ← ['handwriting', 'chart', 'accent', 'language']
  decoy: in writing

### order 13 — 바뀜
지금: ko 통역 통한 불안 완화 4문장 순서 · why 통역사를 부르겠다고 알리고, 내가 설명하면 통역사가 환자의 언어로 전해 준다고 말한 뒤, 그중 모르는 부분은 다시 말해 달라고 하라고 하고, 그런 질문은 서두르지 않아도 된다고 맺어요.
  - I'm going to bring an interpreter so we understand each other clearly. | 통역사를 모셔와서 서로 명확하게 이해하게 할게요 | 연결
  - I'll explain everything, and the interpreter will tell you in your language. | 제가 모두 설명하면 통역사가 환자분 언어로 전해 드릴 거예요 | 역할
  - If any part of that is unclear, ask us to repeat it. | 그중 잘 모르겠는 부분이 있으면 다시 말해 달라고 하세요 | 확인
  - Take your time with those questions — we're in no rush. | 그런 질문은 천천히 하셔도 돼요 — 저희는 서두르지 않아요 | 여유
검토 B가 본 옛 order:
  - I'm going to bring an interpreter so we understand each other clearly. | 통역사를 모셔와서 서로 명확하게 이해하게 할게요
  - The interpreter will explain everything in your language. | 통역사가 환자님의 언어로 전부 설명해 드릴 거예요
  - If any part of that is unclear, ask us to repeat it. | 그중 잘 모르겠는 부분이 있으면 다시 말해 달라고 하세요
  - Take your time with those questions — we're in no rush. | 그런 질문은 천천히 하셔도 돼요 — 저희는 서두르지 않아요

## 14. 수술 취소 걱정 안심
- persona: Harold Simmons (64y / Male) · role: patient
- tagline: They keep delaying — are they going to cancel my surgery after I fasted all night?
- brief: 지연 사유를 설명하며 수술 취소 걱정을 안심시키세요.
- goals: ['지연 사유를 명확히 설명한다', '수술 취소에 대한 걱정을 완화한다']
- keyPhrases: ["Your surgery isn't cancelled — the schedule just shifted a bit.", 'The delay is because the previous case ran longer than expected.', "I'll keep you updated the moment we have a time."]

### 14.4 — 바뀐 필드: chunks
지금:
  en: The team is moving as quickly as they safely can.
  ko: 팀은 안전한 범위에서 최대한 빠르게 움직이고 있어요.
  chunks: The team / is moving / as quickly / as they safely can / .
  goal: 2 · tag: 팀 노력 · icon: run
  why: as quickly as they safely can은 속도보다 안전이 우선임을 한 구절에 담아요. 두 요소를 함께 말해 지연이 소홀함 때문이 아니라는 인상을 줘요.
  distractorsKo: ['팀은 안전한 범위에서 최대한 일찍 움직이고 있어요.', '팀은 안전한 범위에서 최대한 빠르게 기록하고 있어요.']
  blank: safely ← ['safely', 'usually', 'easily', 'comfortably']
  decoy: as planned
    decoy@0: as planned is moving as quickly as they safely can.
    decoy@1: The team as planned as quickly as they safely can.
    decoy@2: The team is moving as planned as they safely can.
    decoy@3: The team is moving as quickly as planned.
검토 B가 본 옛 값:
  en: The team is moving as quickly as they safely can.
  ko: 팀은 안전한 범위에서 최대한 빠르게 움직이고 있어요.
  chunks: The team is moving / as quickly / as they / safely can / .
  goal: 2 · tag: 팀 노력 · icon: run
  why: as quickly as they safely can은 속도보다 안전이 우선임을 한 구절에 담아요. 두 요소를 함께 말해 지연이 소홀함 때문이 아니라는 인상을 줘요.
  distractorsKo: ['팀은 안전한 범위에서 최대한 일찍 움직이고 있어요.', '팀은 안전한 범위에서 최대한 빠르게 기록하고 있어요.']
  blank: safely ← ['safely', 'usually', 'easily', 'comfortably']
  decoy: as planned

## 15. 극심한 공황 발작
- persona: Nicole Adams (33y / Female) · role: patient
- tagline: I can't breathe — I have to get out of here, I can't do this!
- brief: 급성 불안 발작을 보이는 환자를 침착하게 진정시키세요.
- goals: ['급성 불안 발작을 침착하게 진정시킨다', '안전을 확보하며 호흡을 안정시킨다']
- keyPhrases: ["I'm right here with you — you're safe.", "Let's breathe together slowly, in and out.", 'Focus on my voice — this feeling will pass.']

### 15.3 — 바뀐 필드: en, ko, chunks, why, distractorsKo
지금:
  en: You're not alone, and this will pass.
  ko: 혼자가 아니에요, 이건 지나갈 거예요.
  chunks: You're not alone / , and this / will pass / .
  goal: 1 · tag: 곁에 있음 · icon: handshake2
  why: You're not alone으로 고립감을 먼저 덜고, this will pass로 이 느낌이 지나간다고 알려요. 곧 지나간다는 시간 약속은 붙이지 않아요. 가슴 통증이나 숨참이 계속되면 공황으로 단정하지 말고 팀에 알려요.
  distractorsKo: ['이상한 게 아니에요, 이건 지나갈 거예요.', '이런 느낌은 많은 분이 겪는 일이에요.']
  blank: alone ← ['alone', 'angry', 'tired', 'lost']
  decoy: You're not late
    decoy@0: You're not late, and this will pass.
    decoy@1: You're not alone You're not late will pass.
    decoy@2: You're not alone, and this You're not late.
검토 B가 본 옛 값:
  en: You're not alone, and this will pass soon.
  ko: 혼자가 아니에요, 이건 곧 지나갈 거예요.
  chunks: You're not alone / , and this / will pass soon / .
  goal: 1 · tag: 곁에 있음 · icon: handshake2
  why: You're not alone으로 고립감을 먼저 덜고, this will pass soon으로 끝이 있다는 걸 알려요. 두 절을 and로 이어 안심을 한 문장에 담아요.
  distractorsKo: ['이상한 게 아니에요, 이건 곧 지나갈 거예요.', '이런 느낌은 많은 분이 겪는 일이에요.']
  blank: alone ← ['alone', 'angry', 'tired', 'lost']
  decoy: You're not late

### 15.4 — 바뀐 필드: chunks
지금:
  en: Let your body relax with each breath out.
  ko: 숨을 내쉴 때마다 몸에 힘을 빼 보세요.
  chunks: Let your body / relax / with each breath out / .
  goal: 2 · tag: 이완 유도 · icon: me
  why: with each breath out으로 이완 시점을 날숨에 맞춰 동작과 호흡을 연결해요. Let은 억지로 하라는 게 아니라 그냥 두라는 뉘앙스예요.
  distractorsKo: ['숨을 들이쉴 때마다 몸에 힘을 빼 보세요.', '숨을 내쉴 때마다 손에 힘을 빼 보세요.']
  blank: relax ← ['shake', 'tighten', 'relax', 'stiffen']
  decoy: breath in
    decoy@0: breath in relax with each breath out.
    decoy@1: Let your body breath in with each breath out.
    decoy@2: Let your body relax breath in.
검토 B가 본 옛 값:
  en: Let your body relax with each breath out.
  ko: 숨을 내쉴 때마다 몸에 힘을 빼 보세요.
  chunks: Let your body relax / with each / breath out / .
  goal: 2 · tag: 이완 유도 · icon: me
  why: with each breath out으로 이완 시점을 날숨에 맞춰 동작과 호흡을 연결해요. Let은 억지로 하라는 게 아니라 그냥 두라는 뉘앙스예요.
  distractorsKo: ['숨을 들이쉴 때마다 몸에 힘을 빼 보세요.', '숨을 내쉴 때마다 손에 힘을 빼 보세요.']
  blank: relax ← ['shake', 'tighten', 'relax', 'stiffen']
  decoy: breath in

## 16. 수술 직전 거부 의사
- persona: Walter Reed (67y / Male) · role: patient
- tagline: I've changed my mind — I don't want to go through with this surgery.
- brief: 수술 거부 의사를 존중하며 경청하고 팀에 보고하세요.
- goals: ['환자의 거부 의사를 존중하고 경청한다', '상황을 팀에 즉시 보고한다']
- keyPhrases: ["It's your right to change your mind, and I'll respect that.", "Can you help me understand what's making you hesitate?", "I'll let your surgeon know so we can talk it through together."]

### 16.0 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: It's your right to change your mind, and I'll respect that.
  ko: 마음을 바꾸는 건 환자님의 권리이고, 저는 그걸 존중할게요.
  chunks: It's your right / to change your mind / , and / I'll respect that / .
  goal: 1 · tag: 권리 존중 · icon: shield
  why: It's your right는 거부를 문제 행동이 아니라 환자의 권리로 말해요. and I'll respect that으로 말뿐 아니라 존중하겠다는 행동 약속까지 이어져요.
  distractorsKo: ['마음을 바꾸는 건 환자님의 권리이고, 저는 끝까지 들을게요.', '마음을 바꾸는 건 환자님의 권리이고, 저는 여기 있을게요.']
  blank: right ← ['right', 'job', 'turn', 'time']
  decoy: I'll write that down
    decoy@0: I'll write that down to change your mind, and I'll respect that.
    decoy@1: It's your right I'll write that down, and I'll respect that.
    decoy@2: It's your right to change your mind I'll write that down I'll respect that.
    decoy@3: It's your right to change your mind, and I'll write that down.
검토 B가 본 옛 값:
  en: It's your right to change your mind, and I'll respect that.
  ko: 마음을 바꾸는 건 환자님의 권리이고, 저는 그걸 존중할게요.
  chunks: It's your right / to change your mind / , and I'll / respect that / .
  goal: 1 · tag: 권리 존중 · icon: shield
  why: It's your right는 거부를 문제 행동이 아니라 환자의 권리로 말해요. and I'll respect that으로 말뿐 아니라 존중하겠다는 행동 약속까지 이어져요.
  distractorsKo: ['마음을 바꾸는 건 환자님의 권리이고, 저는 끝까지 들을게요.', '마음을 바꾸는 건 환자님의 권리이고, 저는 여기 있을게요.']
  blank: right ← ['right', 'job', 'turn', 'time']
  decoy: write that down

### 16.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: I'll let your surgeon know so we can talk it through together.
  ko: 집도의에게 알려서 함께 이야기 나눌 수 있게 할게요.
  chunks: I'll let your surgeon know / so / we can talk it through / together / .
  goal: 2 · tag: 집도의 연결 · icon: scalpel
  why: let … know로 간호사가 혼자 처리하지 않고 집도의에게 알린다는 걸 투명하게 말해요. talk it through together로 거부를 설득이 아니라 대화로 다룬다는 뜻이에요.
  distractorsKo: ['집도의에게 알려서 함께 일정을 살펴볼 수 있게 할게요.', '집도의에게 알려서 함께 설명을 들을 수 있게 할게요.']
  blank: together ← ['briefly', 'together', 'by phone', 'separately']
  decoy: we can read it through
    decoy@0: we can read it through so we can talk it through together.
    decoy@1: I'll let your surgeon know we can read it through we can talk it through together.
    decoy@2: I'll let your surgeon know so we can read it through together.
    decoy@3: I'll let your surgeon know so we can talk it through we can read it through.
검토 B가 본 옛 값:
  en: I'll let your surgeon know so we can talk it through together.
  ko: 집도의에게 알려서 함께 이야기 나눌 수 있게 할게요.
  chunks: I'll let your surgeon know / so we can talk / it through / together / .
  goal: 2 · tag: 집도의 연결 · icon: scalpel
  why: let … know로 간호사가 혼자 처리하지 않고 집도의에게 알린다는 걸 투명하게 말해요. talk it through together로 거부를 설득이 아니라 대화로 다룬다는 뜻이에요.
  distractorsKo: ['집도의에게 알려서 함께 일정을 살펴볼 수 있게 할게요.', '집도의에게 알려서 함께 설명을 들을 수 있게 할게요.']
  blank: together ← ['briefly', 'together', 'by phone', 'separately']
  decoy: so we can read

## 17. 자해 위험 표현
- persona: Brian Cole (49y / Male) · role: patient
- tagline: Honestly, part of me hopes I just don't make it off that table.
- brief: 자해 위험을 시사하는 표현을 즉시 인지하고 보고하세요.
- goals: ['자해 위험 표현을 즉시 인지한다', '팀과 정신건강팀에 즉시 보고하고 지지한다']
- keyPhrases: ["I'm really glad you told me how you're feeling.", 'I want to make sure you have the support you need right now.', "I'm going to stay with you and bring in someone who can help."]

### 17.0 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: I'm really glad you told me how you're feeling.
  ko: 느끼는 걸 말씀해 주셔서 정말 다행이에요.
  chunks: I'm really glad / you told me / how / you're feeling / .
  goal: 1 · tag: 말해 준 감사 · icon: faceWorried
  why: I'm really glad you told me는 위험한 말을 꺼낸 행동 자체를 환영해 더 말하게 해요. how you're feeling으로 감정을 묻되 판단하지 않아요.
  distractorsKo: ['오늘 일을 말씀해 주셔서 정말 다행이에요.', '느끼는 걸 가족에게 말씀해 주셔서 정말 다행이에요.']
  blank: glad ← ['sure', 'confident', 'aware', 'glad']
  decoy: you told them
    decoy@0: you told them you told me how you're feeling.
    decoy@1: I'm really glad you told them how you're feeling.
    decoy@2: I'm really glad you told me you told them you're feeling.
    decoy@3: I'm really glad you told me how you told them.
검토 B가 본 옛 값:
  en: I'm really glad you told me how you're feeling.
  ko: 느끼는 걸 말씀해 주셔서 정말 다행이에요.
  chunks: I'm really glad / you told me / how you're / feeling / .
  goal: 1 · tag: 말해 준 감사 · icon: faceWorried
  why: I'm really glad you told me는 위험한 말을 꺼낸 행동 자체를 환영해 더 말하게 해요. how you're feeling으로 감정을 묻되 판단하지 않아요.
  distractorsKo: ['오늘 일을 말씀해 주셔서 정말 다행이에요.', '느끼는 걸 가족에게 말씀해 주셔서 정말 다행이에요.']
  blank: glad ← ['sure', 'confident', 'aware', 'glad']
  decoy: you told them

### 17.2 (keyPhrase) — 바뀐 필드: ko, distractorsKo
지금:
  en: I'm going to stay with you and bring in someone who can help.
  ko: 제가 곁에 있으면서, 도와줄 수 있는 분을 이리 부를게요.
  chunks: I'm going to stay / with you / and bring in someone / who can help / .
  goal: 2 · tag: 곁·도움 요청 · icon: shield
  why: stay with you와 bring in someone을 and로 묶어 환자를 혼자 두지 않은 채 도울 사람을 부른다는 두 행동을 함께 말해요. someone who can help는 사람을 특정하지 않아 상황에 맞는 사람을 부를 수 있어요.
  distractorsKo: ['지금 환자님이 느끼는 감정은 충분히 이해가 돼요.', '지금은 천천히 숨을 고르셔도 충분히 괜찮아요.']
  blank: bring ← ['take', 'check', 'hand', 'bring']
  decoy: I'm going to pray
    decoy@0: I'm going to pray with you and bring in someone who can help.
    decoy@1: I'm going to stay I'm going to pray and bring in someone who can help.
    decoy@2: I'm going to stay with you I'm going to pray who can help.
    decoy@3: I'm going to stay with you and bring in someone I'm going to pray.
검토 B가 본 옛 값:
  en: I'm going to stay with you and bring in someone who can help.
  ko: 제가 옆에 있으면서 도와줄 수 있는 분을 모셔올게요.
  chunks: I'm going to stay / with you / and bring in someone / who can help / .
  goal: 2 · tag: 곁·도움 요청 · icon: shield
  why: stay with you와 bring in someone을 and로 묶어 환자를 혼자 두지 않은 채 도울 사람을 부른다는 두 행동을 함께 말해요. someone who can help는 사람을 특정하지 않아 상황에 맞는 사람을 부를 수 있어요.
  distractorsKo: ['지금 환자님이 느끼는 감정은 충분히 이해가 돼요.', '지금은 천천히 숨을 쉬셔도 충분히 괜찮아요.']
  blank: bring ← ['take', 'check', 'hand', 'bring']
  decoy: I'm going to pray

## 18. 과호흡 진정 요구
- persona: Chloe Turner (26y / Female) · role: patient
- tagline: My hands are tingling and I can't slow my breathing down — help me!
- brief: 과호흡을 보이는 환자를 진정시키고 호흡을 중재하세요.
- goals: ['과호흡을 인지하고 호흡을 진정시킨다', '환자를 안심시키며 증상을 중재한다']
- keyPhrases: ["I'm here — let's slow this down together.", 'Breathe in with me for four, and out for four.', 'The tingling will ease as your breathing settles.']

### 18.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: The tingling will ease as your breathing settles.
  ko: 숨이 안정되면 저린 느낌도 가라앉을 거예요.
  chunks: The tingling / will ease / as / your breathing settles / .
  goal: 2 · tag: 증상 설명 · icon: monitor
  why: tingling이 숨 쉬는 속도와 이어져 있다는 인과를 환자에게 짚어 줘요. will ease는 사라진다가 아니라 서서히 줄어든다는 현실적인 말이에요.
  distractorsKo: ['숨이 안정되면 어지러운 느낌도 가라앉을 거예요.', '몸이 안정되면 저린 느낌도 가라앉을 거예요.']
  blank: as ← ['until', 'unless', 'before', 'as']
  decoy: your pain settles
    decoy@0: your pain settles will ease as your breathing settles.
    decoy@1: The tingling your pain settles as your breathing settles.
    decoy@2: The tingling will ease your pain settles your breathing settles.
    decoy@3: The tingling will ease as your pain settles.
검토 B가 본 옛 값:
  en: The tingling will ease as your breathing settles.
  ko: 숨이 안정되면 저린 느낌도 가라앉을 거예요.
  chunks: The tingling will ease / as your / breathing settles / .
  goal: 2 · tag: 증상 설명 · icon: monitor
  why: tingling이 숨 쉬는 속도와 이어져 있다는 인과를 환자에게 짚어 줘요. will ease는 사라진다가 아니라 서서히 줄어든다는 현실적인 말이에요.
  distractorsKo: ['숨이 안정되면 어지러운 느낌도 가라앉을 거예요.', '몸이 안정되면 저린 느낌도 가라앉을 거예요.']
  blank: as ← ['until', 'unless', 'before', 'as']
  decoy: pain settles

### 18.3 — 바뀐 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Breathing fast can make your fingers tingle.
  ko: 숨을 빠르게 쉬면 손가락이 저릴 수 있어요.
  chunks: Breathing fast / can make / your fingers / tingle / .
  goal: 2 · tag: 가능성 설명 · icon: monitor
  why: can make는 확정이 아니라 가능성을 말해 저림의 흔한 이유를 짚으면서도 원인을 단정하지 않아요. 호흡이 가라앉아도 저림이 남거나 가슴 통증이 있으면 바로 팀에 알려요.
  distractorsKo: ['숨을 빠르게 쉬면 손가락이 차가울 수 있어요.', '손가락이 저린 건 많은 분이 겪는 일이에요.']
  blank: fast ← ['slowly', 'quietly', 'fast', 'gently']
  decoy: Cold water
    decoy@0: Cold water can make your fingers tingle.
    decoy@1: Breathing fast Cold water your fingers tingle.
    decoy@2: Breathing fast can make Cold water tingle.
    decoy@3: Breathing fast can make your fingers Cold water.
검토 B가 본 옛 값:
  en: Your fingers tingle because you're breathing fast.
  ko: 빠르게 숨을 쉬어서 손가락이 저린 거예요.
  chunks: Your fingers tingle / because you're / breathing fast / .
  goal: 2 · tag: 원인 설명 · icon: monitor
  why: because로 낯선 감각의 흔한 이유를 짚어 주면 덜 무서워져요. 다만 원인을 단정하는 말이라, 호흡이 가라앉아도 저림이 남거나 가슴 통증이 있으면 바로 팀에 알려요.
  distractorsKo: ['지금은 저와 눈을 맞춰 보는 게 좋아요.', '손가락이 저린 건 많은 분이 겪는 일이에요.']
  blank: because ← ['although', 'unless', 'because', 'until']
  decoy: sitting still

### 18.4 — 바뀐 필드: chunks
지금:
  en: Let's slow everything down, one breath at a time.
  ko: 한 번에 하나씩, 천천히 가라앉혀 봐요.
  chunks: Let's / slow everything down / , one breath / at a time / .
  goal: 1 · tag: 속도 낮추기 · icon: me
  why: one breath at a time은 큰 목표를 호흡 한 번 단위로 쪼개 부담을 줄여요. slow everything down의 everything은 호흡뿐 아니라 마음의 속도까지 포함해요.
  distractorsKo: ['한 걸음씩, 천천히 가라앉혀 봐요.', '한 번에 하나씩, 부드럽게 가라앉혀 봐요.']
  blank: breath ← ['day', 'word', 'breath', 'page']
  decoy: the music down
    decoy@0: the music down slow everything down, one breath at a time.
    decoy@1: Let's the music down, one breath at a time.
    decoy@2: Let's slow everything down the music down at a time.
    decoy@3: Let's slow everything down, one breath the music down.
검토 B가 본 옛 값:
  en: Let's slow everything down, one breath at a time.
  ko: 한 번에 하나씩, 천천히 가라앉혀 봐요.
  chunks: Let's slow / everything down / , one breath / at a time / .
  goal: 1 · tag: 속도 낮추기 · icon: me
  why: one breath at a time은 큰 목표를 호흡 한 번 단위로 쪼개 부담을 줄여요. slow everything down의 everything은 호흡뿐 아니라 마음의 속도까지 포함해요.
  distractorsKo: ['한 걸음씩, 천천히 가라앉혀 봐요.', '한 번에 하나씩, 부드럽게 가라앉혀 봐요.']
  blank: breath ← ['day', 'word', 'breath', 'page']
  decoy: the music down

### order 18 — 바뀜
지금: ko 과호흡 진정 4문장 순서 · why 곁에서 함께 속도를 낮추자고 말하고, 넷을 세는 호흡 박자를 알려 준 뒤, 그렇게 세면 빠른 숨이 느려질 수 있다고 설명하고, 호흡이 안정되면 저림이 가라앉는다고 맺어요.
  - I'm here — let's slow this down together. | 제가 여기 있어요 — 함께 천천히 가라앉혀 봐요 | 곁에
  - Breathe in with me for four, and out for four. | 저와 함께 넷을 세며 들이쉬고 내쉬어요 | 박자
  - Counting like that can slow fast breathing, which may be why your fingers tingle. | 그렇게 세면 빠른 숨이 느려질 수 있고, 손가락이 저린 것도 그 때문일 수 있어요 | 이유
  - The tingling will ease as your breathing settles. | 숨이 안정되면 저린 느낌도 가라앉을 거예요 | 전망
검토 B가 본 옛 order:
  - I'm here — let's slow this down together. | 제가 여기 있어요 — 함께 천천히 가라앉혀 봐요
  - Breathe in with me for four, and out for four. | 저와 함께 넷을 세며 들이쉬고 내쉬어요
  - Counting like that slows the fast breathing that makes your fingers tingle. | 그렇게 세면 손가락을 저리게 하는 빠른 숨이 느려져요
  - The tingling will ease as your breathing settles. | 숨이 안정되면 저린 느낌도 가라앉을 거예요

## 19. 유도 중 극도 저항
- persona: Derek Hall (42y / Male) · role: patient
- tagline: No — take it off, I don't want the mask on my face!
- brief: 마취 유도 중 마스크를 거부하는 환자 곁에서 두려움을 듣고, 거부 의사를 마취팀에 알리세요.
- goals: ['유도 중 환자의 불안을 안정시킨다', '거부 의사를 마취팀에 알리고 곁에서 두려움을 듣는다']
- keyPhrases: ["I've got you — you're safe, just look at me.", 'The mask is only oxygen to help you rest.', "Take slow breaths, we're right here with you."]

### 19.1 (keyPhrase) — 바뀐 필드: goal
지금:
  en: The mask is only oxygen to help you rest.
  ko: 이 마스크는 그냥 산소예요, 편히 쉬시라고요.
  chunks: The mask is / only oxygen / to help you / rest / .
  goal: 1 · tag: 마스크 설명 · icon: shield
  why: only oxygen은 마스크로 산소만 줄 때(정맥 마취 전 산소 공급) 하는 말이에요. 마취 가스를 함께 줄 때는 이렇게 말하지 않고, to help you rest처럼 목적만 환자 입장에서 말해요.
  distractorsKo: ['이 마스크는 그냥 산소예요, 따뜻하시라고요.', '이 마스크는 그냥 가벼워요, 편히 쉬시라고요.']
  blank: oxygen ← ['plastic', 'cloth', 'oxygen', 'silicone']
  decoy: to keep you warm
    decoy@0: to keep you warm only oxygen to help you rest.
    decoy@1: The mask is to keep you warm to help you rest.
    decoy@2: The mask is only oxygen to keep you warm rest.
    decoy@3: The mask is only oxygen to help you to keep you warm.
검토 B가 본 옛 값:
  en: The mask is only oxygen to help you rest.
  ko: 이 마스크는 그냥 산소예요, 편히 쉬시라고요.
  chunks: The mask is / only oxygen / to help you / rest / .
  goal: 2 · tag: 마스크 설명 · icon: shield
  why: only oxygen은 마스크로 산소만 줄 때(정맥 마취 전 산소 공급) 하는 말이에요. 마취 가스를 함께 줄 때는 이렇게 말하지 않고, to help you rest처럼 목적만 환자 입장에서 말해요.
  distractorsKo: ['이 마스크는 그냥 산소예요, 따뜻하시라고요.', '이 마스크는 그냥 가벼워요, 편히 쉬시라고요.']
  blank: oxygen ← ['plastic', 'cloth', 'oxygen', 'silicone']
  decoy: to keep you warm

### 19.3 — 바뀐 필드: en, ko, chunks, goal, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: It's okay to be scared — tell me what's scaring you.
  ko: 무서우셔도 괜찮아요 — 뭐가 무서운지 말씀해 주세요.
  chunks: It's okay / to be scared / — tell me / what's scaring you / .
  goal: 2 · tag: 두려움 인정 · icon: faceWorried
  why: It's okay to be scared로 두려움을 막지 않고 먼저 받아 줘요. tell me what's scaring you는 무엇이 무서운지 직접 말하게 청해요. 환자가 계속 마스크를 떼어 달라고 하면 그 말을 바로 마취팀에 전해요.
  distractorsKo: ['무서우셔도 괜찮아요 — 뭐가 편한지 말씀해 주세요.', '울어도 괜찮아요 — 뭐가 무서운지 말씀해 주세요.']
  blank: scared ← ['tired', 'cold', 'scared', 'late']
  decoy: to be shy
    decoy@0: to be shy to be scared — tell me what's scaring you.
    decoy@1: It's okay to be shy — tell me what's scaring you.
    decoy@2: It's okay to be scared to be shy what's scaring you.
    decoy@3: It's okay to be scared — tell me to be shy.
검토 B가 본 옛 값:
  en: You don't have to fight it, just let it happen.
  ko: 맞서 싸우지 않으셔도 돼요, 그냥 흘러가게 두세요.
  chunks: You don't have to / fight it / , just let it / happen / .
  goal: 1 · tag: 저항 내려놓기 · icon: shield
  why: don't have to fight it은 저항을 꾸짖지 않고 내려놓아도 된다고 허락하는 말이에요. 환자가 계속 마스크를 떼어 달라고 하면 그 말을 바로 마취팀에 전해요.
  distractorsKo: ['맞서 싸우지 않으셔도 돼요, 그냥 손을 펴세요.', '맞서 싸우지 않으셔도 돼요, 그냥 눈을 감으세요.']
  blank: fight ← ['explain', 'prove', 'fight', 'change']
  decoy: , just let me

### order 19 — 바뀜
지금: ko 유도 중 극도 저항 응대 4문장 순서 · why 붙잡아 주며 안전하다고 말하고 눈을 맞추게 한 뒤, 계속 눈을 맞춘 채 무엇이 무서운지 말하게 하고, 들은 두려움과 거부 의사를 마취팀에 알린 다음, 마취팀이 함께 이야기하는 동안 곁에 있겠다고 맺어요. Keep looking, telling me, they가 앞 줄을 가리켜 순서가 하나로 정해져요.
  - I've got you — you're safe, just look at me. | 제가 잡고 있어요 — 안전해요, 저만 보세요 | 안심
  - Keep looking at me and tell me what's scaring you. | 저를 계속 보시면서 뭐가 무서운지 말씀해 주세요 | 듣기
  - Thank you for telling me — I'll let the anesthesia team know right now. | 말씀해 주셔서 고마워요 — 지금 바로 마취팀에 알릴게요 | 알림
  - While they talk it over with you, we're staying right beside you. | 마취팀이 함께 이야기 나누는 동안 저희가 바로 곁에 있을게요 | 곁에
검토 B가 본 옛 order:
  - I've got you — you're safe, just look at me. | 제가 잡고 있어요 — 안전해요, 저만 보세요
  - That's it — this mask is giving you oxygen. | 그렇죠, 잘하고 계세요 — 이 마스크로 산소가 나와요
  - Take slow breaths through it. | 그걸로 천천히 숨 쉬세요
  - With each of those breaths, we're staying right beside you. | 그렇게 숨 쉬는 동안 저희가 바로 곁에 있을게요

## 20. 나쁜 예후 인지 절망
- persona: Margaret Doyle (72y / Female) · role: patient
- tagline: The doctor told me this might be the last time I'm awake — what's even the point?
- brief: 나쁜 예후를 인지한 환자의 절망을 지지하고 연계하세요.
- goals: ['절망적 정서를 판단 없이 지지한다', '정신적 사회적 지지 자원에 연계한다']
- keyPhrases: ["I can hear how much pain you're carrying right now.", "You don't have to face this alone.", "I'd like to bring in our chaplain and support team to be with you."]

### 20.2 (keyPhrase) — 바뀐 필드: ko, distractorsKo
지금:
  en: I'd like to bring in our chaplain and support team to be with you.
  ko: 원목님과 지원팀을 이리 불러, 곁에 함께 있게 하고 싶어요.
  chunks: I'd like to bring in / our chaplain / and support team / to be with you / .
  goal: 2 · tag: 지지 연결 · icon: handshake2
  why: I'd like to는 정중하게 의사를 밝히는 말투라 환자에게 선택의 여지가 있다는 느낌을 줘요. chaplain과 support team을 함께 말해 종교적·정서적 지지를 모두 열어 둬요.
  distractorsKo: ['원목님과 지원팀을 이리 불러, 이야기 나누게 하고 싶어요.', '원목님과 지원팀이 오면, 커튼을 쳐 드리고 싶어요.']
  blank: bring ← ['bring', 'take', 'sign', 'check']
  decoy: to update your chart
    decoy@0: to update your chart our chaplain and support team to be with you.
    decoy@1: I'd like to bring in to update your chart and support team to be with you.
    decoy@2: I'd like to bring in our chaplain to update your chart to be with you.
    decoy@3: I'd like to bring in our chaplain and support team to update your chart.
검토 B가 본 옛 값:
  en: I'd like to bring in our chaplain and support team to be with you.
  ko: 원목님과 지지팀을 모셔와서 함께 있게 할게요.
  chunks: I'd like to bring in / our chaplain / and support team / to be with you / .
  goal: 2 · tag: 지지 연결 · icon: handshake2
  why: I'd like to는 정중하게 의사를 밝히는 말투라 환자에게 선택의 여지가 있다는 느낌을 줘요. chaplain과 support team을 함께 말해 종교적·정서적 지지를 모두 열어 둬요.
  distractorsKo: ['원목님과 지지팀을 모셔와서 이야기 나누게 할게요.', '원목님과 지지팀이 오면, 커튼을 쳐 드릴게요.']
  blank: bring ← ['bring', 'take', 'sign', 'check']
  decoy: to update your chart

### order 20 — 바뀜
지금: ko 나쁜 예후 절망 응대 4문장 순서 · why 아픔의 무게를 먼저 알아봐 주고, 혼자 마주하지 않아도 된다고 말한 뒤, 그렇게 되도록 원목과 지원팀을 부르겠다고 알리고, 그분들과 함께 무슨 일이 있어도 곁에 있겠다고 맺어요.
  - I can hear how much pain you're carrying right now. | 지금 얼마나 큰 아픔을 짊어지고 계신지 들려요 | 공감
  - You don't have to face this alone. | 이걸 혼자 마주하지 않으셔도 돼요 | 곁에
  - To make sure of that, I'd like to bring in our chaplain and support team. | 그렇게 되도록 원목님과 지원팀을 부르고 싶어요 | 지지
  - Together with them, we'll be here for you and your family, whatever happens. | 그분들과 함께, 무슨 일이 있어도 환자님과 가족 곁에 있을게요 | 약속
검토 B가 본 옛 order:
  - I can hear how much pain you're carrying right now. | 지금 얼마나 큰 아픔을 짊어지고 계신지 들려요
  - You don't have to face this alone. | 이걸 혼자 마주하지 않으셔도 돼요
  - To make sure of that, I'd like to bring in our chaplain and support team. | 그렇게 되도록 원목님과 지지팀을 부르고 싶어요
  - Together with them, we'll be here for you and your family, whatever happens. | 그분들과 함께, 무슨 일이 있어도 환자님과 가족 곁에 있을게요

