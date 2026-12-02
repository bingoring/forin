# or-preop-meds — 검토 B를 거치지 않은 값 (독립 리뷰 입력)

각 항목: 상황 번호.문장 번호, 바뀐 필드, 지금 값 전부, 검토 B가 본 옛 값.
decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
바뀐 문장 36개, 바뀐 order 5장.


## 0. 항응고제 종류 확인
- persona: Harold Bennett (72y / Male) · role: patient
- tagline: I take a blood thinner every morning, but I couldn't tell you the exact name.
- brief: 환자가 복용 중인 항응고제 종류를 정확히 파악하세요.
- goals: ['복용 중인 항응고제 이름과 종류를 확인한다', '확인한 정보를 기록으로 정리한다']
- keyPhrases: ['Can you tell me the name of the blood thinner you take?', 'Do you have the pill bottle or a medication list with you?', 'Is it a daily pill, or something you take now and then?']

### 0.4 — 바뀐 필드: chunks, decoy
지금:
  en: Let me write that down on your medication record.
  ko: 그걸 투약 기록에 적어 둘게요.
  chunks: Let me / write that down / on / your medication record / .
  goal: 2 · tag: 기록 예고 · icon: pencil
  why: Let me …로 하겠다고 먼저 알려, 환자가 말한 약 이름이 기록에 남는다는 걸 알게 해요.
  distractorsKo: ['그걸 입원 서류에 적어 둘게요.', '그걸 투약 기록에 복사해 둘게요.']
  blank: medication record ← ['billing record', 'visitor record', 'insurance record', 'medication record']
  decoy: your intake form
    decoy@0: your intake form write that down on your medication record.
    decoy@1: Let me your intake form on your medication record.
    decoy@2: Let me write that down your intake form your medication record.
    decoy@3: Let me write that down on your intake form.
검토 B가 본 옛 값:
  en: Let me write that down on your medication record.
  ko: 그걸 투약 기록에 적어 둘게요.
  chunks: Let me / write that down / on your / medication record / .
  goal: 2 · tag: 기록 예고 · icon: pencil
  why: Let me …로 하겠다고 먼저 알려, 환자가 말한 약 이름이 기록에 남는다는 걸 알게 해요.
  distractorsKo: ['그걸 입원 서류에 적어 둘게요.', '그걸 투약 기록에 복사해 둘게요.']
  blank: medication record ← ['billing record', 'visitor record', 'insurance record', 'medication record']
  decoy: intake form

## 2. 경구 혈당약 중단 확인
- persona: Frank Delgado (61y / Male) · role: patient
- tagline: The office told me to skip my diabetes pills this morning — did I do that right?
- brief: 수술 당일 경구 혈당약을 중단했는지 확인하세요.
- goals: ['당일 경구 혈당약 복용 여부를 확인한다', '올바른 중단이면 안심시키고 기록한다']
- keyPhrases: ['Did you take any of your diabetes pills this morning?', 'The plan was to hold them today — is that what you did?', 'You did the right thing by skipping them.']

### 2.0 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Did you take any of your diabetes pills this morning?
  ko: 오늘 아침에 당뇨약을 드셨나요?
  chunks: Did you take / any / of your diabetes pills / this morning / ?
  goal: 1 · tag: 복용 확인 · icon: pill
  why: Did you take any of …?는 어떤 것이든 하나라도 먹었는지 묻는 틀이라 일부만 먹은 경우도 놓치지 않아요.
  distractorsKo: ['아침 당뇨약, 약통에 남아 있나요?', '일부 당뇨약은 굶을 때 위험해요.']
  blank: take ← ['take', 'drop', 'sort', 'refill']
  decoy: last night
    decoy@0: last night any of your diabetes pills this morning?
    decoy@1: Did you take last night of your diabetes pills this morning?
    decoy@2: Did you take any last night this morning?
    decoy@3: Did you take any of your diabetes pills last night?
검토 B가 본 옛 값:
  en: Did you take any of your diabetes pills this morning?
  ko: 오늘 아침에 당뇨약을 드셨나요?
  chunks: Did you take / any of your / diabetes pills / this morning / ?
  goal: 1 · tag: 복용 확인 · icon: pill
  why: Did you take any of …?는 어떤 것이든 하나라도 먹었는지 묻는 틀이라 일부만 먹은 경우도 놓치지 않아요.
  distractorsKo: ['아침 당뇨약, 약통에 남아 있나요?', '일부 당뇨약은 굶을 때 위험해요.']
  blank: take ← ['take', 'drop', 'sort', 'refill']
  decoy: last night

## 3. 수술일 인슐린 조정
- persona: Gloria Hartman (58y / Female) · role: patient
- tagline: How much insulin was I supposed to take this morning before surgery?
- brief: 수술 당일 아침 인슐린 용량을 어떻게 조정했는지 확인하세요.
- goals: ['아침 인슐린 종류와 실제 투여 용량을 확인한다', '지시된 조정과 일치하는지 대조한다']
- keyPhrases: ['How much insulin did you take this morning?', 'Did you take your usual dose, or a smaller one?', "Let's compare that with what your doctor asked you to do."]

### 3.1 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Did you take your usual dose, or a smaller one?
  ko: 평소 용량을 맞으셨나요, 아니면 더 적게 맞으셨나요?
  chunks: Did you / take your usual dose / , or / a smaller one / ?
  goal: 1 · tag: 선택지 질문 · icon: pill
  why: A, or B?로 평소와 줄인 양 두 가지를 보여 줘 환자가 고르기 쉬워요.
  distractorsKo: ['평소 용량인지 줄인 용량인지 펜에 기록돼 있나요?', '줄인 용량은 처방한 선생님이 미리 정해 드려요.']
  blank: smaller ← ['later', 'smaller', 'cheaper', 'newer']
  decoy: a late one
    decoy@0: a late one take your usual dose, or a smaller one?
    decoy@1: Did you a late one, or a smaller one?
    decoy@2: Did you take your usual dose a late one a smaller one?
    decoy@3: Did you take your usual dose, or a late one?
검토 B가 본 옛 값:
  en: Did you take your usual dose, or a smaller one?
  ko: 평소 용량을 맞으셨나요, 아니면 더 적게 맞으셨나요?
  chunks: Did you / take your usual dose / , or a smaller / one / ?
  goal: 1 · tag: 선택지 질문 · icon: pill
  why: A, or B?로 평소와 줄인 양 두 가지를 보여 줘 환자가 고르기 쉬워요.
  distractorsKo: ['평소 용량인지 줄인 용량인지 펜에 기록돼 있나요?', '줄인 용량은 처방한 선생님이 미리 정해 드려요.']
  blank: smaller ← ['later', 'smaller', 'cheaper', 'newer']
  decoy: or a late one

### 3.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Let's compare that with what your doctor asked you to do.
  ko: 그걸 의사 선생님이 말씀하신 것과 비교해 봐요.
  chunks: Let's compare that / with what / your doctor / asked you to do / .
  goal: 2 · tag: 지시 대조 · icon: check
  why: Let's compare로 환자 기억과 의사의 지시를 나란히 놓고 맞는지 보겠다는 뜻이에요. what your doctor asked는 기준이 지시라는 것을 분명히 해요.
  distractorsKo: ['그걸 의사 선생님이 주신 안내문에서 찾아봐요.', '수술 날 인슐린 양은 사람마다 다르게 정해져요.']
  blank: compare ← ['mail', 'share', 'staple', 'compare']
  decoy: asked you to eat
    decoy@0: asked you to eat with what your doctor asked you to do.
    decoy@1: Let's compare that asked you to eat your doctor asked you to do.
    decoy@2: Let's compare that with what asked you to eat asked you to do.
    decoy@3: Let's compare that with what your doctor asked you to eat.
검토 B가 본 옛 값:
  en: Let's compare that with what your doctor asked you to do.
  ko: 그걸 의사 선생님이 말씀하신 것과 비교해 봐요.
  chunks: Let's compare that / with what / your doctor asked / you to do / .
  goal: 2 · tag: 지시 대조 · icon: check
  why: Let's compare로 환자 기억과 의사의 지시를 나란히 놓고 맞는지 보겠다는 뜻이에요. what your doctor asked는 기준이 지시라는 것을 분명히 해요.
  distractorsKo: ['그걸 의사 선생님이 주신 안내문에서 찾아봐요.', '수술 날 인슐린 양은 사람마다 다르게 정해져요.']
  blank: compare ← ['mail', 'share', 'staple', 'compare']
  decoy: you to eat

## 4. 항혈소판제 복용 확인
- persona: Walter Kowalski (75y / Male) · role: patient
- tagline: I take a baby aspirin every day for my heart — should I have stopped it?
- brief: 아스피린 등 항혈소판제 복용 여부를 확인하세요.
- goals: ['항혈소판제 복용 여부와 목적을 확인한다', '마지막 복용 시각을 기록한다']
- keyPhrases: ['Do you take aspirin or any other blood-thinning pill?', 'Is that a daily baby aspirin for your heart?', 'When was the last time you took it?']

### 4.0 (keyPhrase) — 바뀐 필드: ko, chunks, decoy, distractorsKo
지금:
  en: Do you take aspirin or any other blood-thinning pill?
  ko: 아스피린이나 다른 피를 묽게 하는 약을 드시나요?
  chunks: Do you take / aspirin / or / any other blood-thinning pill / ?
  goal: 1 · tag: 복용 확인 · icon: pill
  why: Do you take…로 지금 복용 중인지 묻고, any other로 아스피린 말고도 있는지 한 번에 넓게 확인해요.
  distractorsKo: ['약 목록에 아스피린이나 다른 피를 묽게 하는 것이 있나요?', '아스피린은 처방 없이 사서 드시는 분도 많아요.']
  blank: take ← ['take', 'buy', 'order', 'store']
  decoy: any other sleeping pill
    decoy@0: any other sleeping pill aspirin or any other blood-thinning pill?
    decoy@1: Do you take any other sleeping pill or any other blood-thinning pill?
    decoy@2: Do you take aspirin any other sleeping pill any other blood-thinning pill?
    decoy@3: Do you take aspirin or any other sleeping pill?
검토 B가 본 옛 값:
  en: Do you take aspirin or any other blood-thinning pill?
  ko: 아스피린이나 다른 항혈소판제를 복용하시나요?
  chunks: Do you take / aspirin / or any other / blood-thinning pill / ?
  goal: 1 · tag: 복용 확인 · icon: pill
  why: Do you take…로 지금 복용 중인지 묻고, any other로 아스피린 말고도 있는지 한 번에 넓게 확인해요.
  distractorsKo: ['복용약 목록에 아스피린이나 다른 항혈소판제가 있나요?', '아스피린은 처방 없이 사서 드시는 분도 많아요.']
  blank: take ← ['take', 'buy', 'order', 'store']
  decoy: sleeping pill

### 4.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Is that a daily baby aspirin for your heart?
  ko: 그게 심장을 위한 매일 드시는 베이비 아스피린인가요?
  chunks: Is / that / a daily baby aspirin / for your heart / ?
  goal: 1 · tag: 용도 확인 · icon: calendar
  why: a daily baby aspirin for your heart처럼 빈도와 목적을 한 문장에 담아, 환자가 맞는지 틀린지만 답하면 돼요.
  distractorsKo: ['그 베이비 아스피린은 심장내과에서 처방받으셨나요?', '베이비 아스피린은 일반 아스피린보다 양이 적어요.']
  blank: heart ← ['knee', 'stomach', 'back', 'heart']
  decoy: for your joints
    decoy@0: for your joints that a daily baby aspirin for your heart?
    decoy@1: Is for your joints a daily baby aspirin for your heart?
    decoy@2: Is that for your joints for your heart?
    decoy@3: Is that a daily baby aspirin for your joints?
검토 B가 본 옛 값:
  en: Is that a daily baby aspirin for your heart?
  ko: 그게 심장을 위한 매일 드시는 베이비 아스피린인가요?
  chunks: Is that / a daily / baby aspirin / for your heart / ?
  goal: 1 · tag: 용도 확인 · icon: calendar
  why: a daily baby aspirin for your heart처럼 빈도와 목적을 한 문장에 담아, 환자가 맞는지 틀린지만 답하면 돼요.
  distractorsKo: ['그 베이비 아스피린은 심장내과에서 처방받으셨나요?', '베이비 아스피린은 일반 아스피린보다 양이 적어요.']
  blank: heart ← ['knee', 'stomach', 'back', 'heart']
  decoy: for your joints

### order 4 — 바뀜
지금: ko 아스피린 복용 확인 4문장 순서 · why 아스피린 등 복용 여부를 묻고, 매일 심장 때문에 드시는지 확인하고, 마지막 복용을 묻고, 그 시각을 기록해요.
  - Do you take aspirin or any other blood-thinning pill? | 아스피린이나 다른 피를 묽게 하는 약을 드시나요? | 질문
  - Is that a daily baby aspirin for your heart? | 그게 심장을 위한 매일 드시는 베이비 아스피린인가요? | 용도
  - When did you last take that daily pill? | 그 매일 드시는 약은 마지막으로 언제 드셨어요? | 시각
  - I'll write down exactly when you last took it. | 마지막으로 드신 시각을 정확히 적어 둘게요 | 기록
검토 B가 본 옛 order:
  - Do you take aspirin or any other blood-thinning pill? | 아스피린이나 다른 항혈소판제를 복용하시나요?
  - Is that a daily baby aspirin for your heart? | 그게 심장을 위한 매일 드시는 베이비 아스피린인가요?
  - When did you last take that daily pill? | 그 매일 드시는 약은 마지막으로 언제 드셨어요?
  - I'll write down exactly when you last took it. | 마지막으로 드신 시각을 정확히 적어 둘게요

## 5. 입실 전 혈당 측정
- persona: Ruth Callahan (66y / Female) · role: patient
- tagline: Do you need to check my sugar again before I go back?
- brief: 수술실 입실 전 혈당을 측정하고 설명하세요.
- goals: ['입실 전 혈당을 측정하고 절차를 안내한다', '결과 수치를 환자에게 설명한다']
- keyPhrases: ["I'm going to check your blood sugar before we go in.", "You'll feel a quick little poke on your finger.", 'Your number looks good — let me tell you what it is.']

### 5.0 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: I'm going to check your blood sugar before we go in.
  ko: 들어가기 전에 혈당을 확인해 볼게요.
  chunks: I'm going to check / your blood sugar / before / we go in / .
  goal: 1 · tag: 검사 예고 · icon: lab
  why: I'm going to…로 하려는 일을 먼저 알려 환자가 놀라지 않게 해요. before we go in은 입실보다 앞서 한다는 순서예요.
  distractorsKo: ['재기 전에 손가락을 소독솜으로 닦을게요.', '손끝 혈당 결과는 몇 초 만에 나와요.']
  blank: blood sugar ← ['cholesterol', 'vitamin D', 'blood sugar', 'bone density']
  decoy: your sugar log
    decoy@0: your sugar log your blood sugar before we go in.
    decoy@1: I'm going to check your sugar log before we go in.
    decoy@2: I'm going to check your blood sugar your sugar log we go in.
    decoy@3: I'm going to check your blood sugar before your sugar log.
검토 B가 본 옛 값:
  en: I'm going to check your blood sugar before we go in.
  ko: 들어가기 전에 혈당을 확인해 볼게요.
  chunks: I'm going to check / your blood sugar / before we / go in / .
  goal: 1 · tag: 검사 예고 · icon: lab
  why: I'm going to…로 하려는 일을 먼저 알려 환자가 놀라지 않게 해요. before we go in은 입실보다 앞서 한다는 순서예요.
  distractorsKo: ['재기 전에 손가락을 소독솜으로 닦을게요.', '손끝 혈당 결과는 몇 초 만에 나와요.']
  blank: blood sugar ← ['cholesterol', 'vitamin D', 'blood sugar', 'bone density']
  decoy: your sugar log

### 5.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: You'll feel a quick little poke on your finger.
  ko: 손가락에 살짝 콕 찌르는 느낌이 있을 거예요.
  chunks: You'll / feel / a quick little poke / on your finger / .
  goal: 1 · tag: 느낌 안내 · icon: bandage
  why: You'll feel…로 미리 어떤 느낌일지 알려 주면 환자가 긴장을 덜어요. quick little은 짧고 약하다는 뜻이에요.
  distractorsKo: ['손가락에 살짝 시원한 느낌이 있을 거예요.', '손가락에 살짝 간지러운 느낌이 있을 거예요.']
  blank: poke ← ['burn', 'tickle', 'chill', 'poke']
  decoy: in your ear
    decoy@0: in your ear feel a quick little poke on your finger.
    decoy@1: You'll in your ear a quick little poke on your finger.
    decoy@2: You'll feel in your ear on your finger.
    decoy@3: You'll feel a quick little poke in your ear.
검토 B가 본 옛 값:
  en: You'll feel a quick little poke on your finger.
  ko: 손가락에 살짝 콕 찌르는 느낌이 있을 거예요.
  chunks: You'll feel / a quick little / poke / on your finger / .
  goal: 1 · tag: 느낌 안내 · icon: bandage
  why: You'll feel…로 미리 어떤 느낌일지 알려 주면 환자가 긴장을 덜어요. quick little은 짧고 약하다는 뜻이에요.
  distractorsKo: ['손가락에 살짝 시원한 느낌이 있을 거예요.', '손가락에 살짝 간지러운 느낌이 있을 거예요.']
  blank: poke ← ['burn', 'tickle', 'chill', 'poke']
  decoy: in your ear

### 5.2 (keyPhrase) — 바뀐 필드: ko, why, distractorsKo
지금:
  en: Your number looks good — let me tell you what it is.
  ko: 수치가 좋아 보이네요 — 몇인지 말씀드릴게요.
  chunks: Your number / looks good / — let me tell you / what it is / .
  goal: 2 · tag: 결과 안내 · icon: chartup
  why: let me tell you은 결과를 숨기지 않고 바로 알려 주겠다는 말이고, looks good으로 결과가 괜찮다는 걸 먼저 전해 환자가 마음을 놓게 해요.
  distractorsKo: ['수치가 조금 높아 보이네요 — 몇인지 말씀드릴게요.', '혈당 수치는 기계 작은 화면에 금방 떠요.']
  blank: tell ← ['ask', 'teach', 'remind', 'tell']
  decoy: looks high
    decoy@0: looks high looks good — let me tell you what it is.
    decoy@1: Your number looks high — let me tell you what it is.
    decoy@2: Your number looks good looks high what it is.
    decoy@3: Your number looks good — let me tell you looks high.
검토 B가 본 옛 값:
  en: Your number looks good — let me tell you what it is.
  ko: 수치가 좋아 보이네요 — 뭔지 말씀드릴게요.
  chunks: Your number / looks good / — let me tell you / what it is / .
  goal: 2 · tag: 결과 안내 · icon: chartup
  why: let me tell you은 결과를 숨기지 않고 바로 알려 주겠다는 말이고, looks good은 확정이 아닌 보이는 인상으로 말하는 완곡한 표현이에요.
  distractorsKo: ['수치가 조금 높아 보이네요 — 뭔지 말씀드릴게요.', '혈당 수치는 기계 작은 화면에 금방 떠요.']
  blank: tell ← ['ask', 'teach', 'remind', 'tell']
  decoy: looks high

### 5.3 — 바뀐 필드: chunks
지금:
  en: This is just a quick finger stick before you go back.
  ko: 들어가시기 전에 간단한 손가락 채혈이에요.
  chunks: This is just / a quick finger stick / before / you go back / .
  goal: 1 · tag: 이유 설명 · icon: shield
  why: just a quick…으로 부담스럽지 않은 일이라고 알려요. before you go back은 입실 전에 하는 확인이라는 뜻이에요.
  distractorsKo: ['손가락 채혈에는 피 한 방울로 충분해요.', '채혈한 자리는 솜으로 잠깐 눌러 드려요.']
  blank: finger ← ['arm', 'finger', 'heel', 'ear']
  decoy: a quick blood draw
    decoy@0: a quick blood draw a quick finger stick before you go back.
    decoy@1: This is just a quick blood draw before you go back.
    decoy@2: This is just a quick finger stick a quick blood draw you go back.
    decoy@3: This is just a quick finger stick before a quick blood draw.
검토 B가 본 옛 값:
  en: This is just a quick finger stick before you go back.
  ko: 들어가시기 전에 간단한 손가락 채혈이에요.
  chunks: This is just / a quick finger stick / before you / go back / .
  goal: 1 · tag: 이유 설명 · icon: shield
  why: just a quick…으로 부담스럽지 않은 일이라고 알려요. before you go back은 입실 전에 하는 확인이라는 뜻이에요.
  distractorsKo: ['손가락 채혈에는 피 한 방울로 충분해요.', '채혈한 자리는 솜으로 잠깐 눌러 드려요.']
  blank: finger ← ['arm', 'finger', 'heel', 'ear']
  decoy: a quick blood draw

## 6. 와파린 중단 브릿징
- persona: Donald Pierce (68y / Male) · role: patient
- tagline: I stopped my warfarin, but I've been giving myself those belly shots — is that still the plan?
- brief: 와파린 중단 후 헤파린 bridging을 제대로 이행했는지 확인하세요.
- goals: ['와파린 중단 시점과 bridging 헤파린 이행을 확인한다', '마지막 주사 시각을 기록하고 지시와 대조한다']
- keyPhrases: ['When did you take your last warfarin dose?', 'Have you been giving yourself the heparin shots as planned?', 'When was your last injection?']

### 6.0 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: When did you take your last warfarin dose?
  ko: 와파린 마지막 복용은 언제 하셨어요?
  chunks: When did you / take / your last warfarin dose / ?
  goal: 1 · tag: 시각 질문 · icon: calendar
  why: When did you…?로 마지막 한 번의 시각을 직접 묻는 열린 질문이에요.
  distractorsKo: ['와파린 마지막 복용, 달력에 표시하셨어요?', '와파린은 피가 굳는 걸 늦춰요.']
  blank: dose ← ['bottle', 'cap', 'dose', 'label']
  decoy: your last vitamin dose
    decoy@0: your last vitamin dose take your last warfarin dose?
    decoy@1: When did you your last vitamin dose your last warfarin dose?
    decoy@2: When did you take your last vitamin dose?
검토 B가 본 옛 값:
  en: When did you take your last warfarin dose?
  ko: 와파린 마지막 복용은 언제 하셨어요?
  chunks: When did you / take / your last / warfarin dose / ?
  goal: 1 · tag: 시각 질문 · icon: calendar
  why: When did you…?로 마지막 한 번의 시각을 직접 묻는 열린 질문이에요.
  distractorsKo: ['와파린 마지막 복용, 달력에 표시하셨어요?', '와파린은 피가 굳는 걸 늦춰요.']
  blank: dose ← ['bottle', 'cap', 'dose', 'label']
  decoy: vitamin dose

### 6.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: When was your last injection?
  ko: 마지막 주사는 언제였나요?
  chunks: When / was / your last injection / ?
  goal: 2 · tag: 시각 질문 · icon: calendar
  why: When was your last…?는 마지막 한 번을 짚는 틀이에요. injection은 주사 맞은 일을 가리켜요.
  distractorsKo: ['주사 시각, 휴대폰에 있나요?', '주사 시각은 차트에 남겨요.']
  blank: injection ← ['appointment', 'injection', 'delivery', 'visit']
  decoy: your last flu shot
    decoy@0: your last flu shot was your last injection?
    decoy@1: When your last flu shot your last injection?
    decoy@2: When was your last flu shot?
검토 B가 본 옛 값:
  en: When was your last injection?
  ko: 마지막 주사는 언제였나요?
  chunks: When was / your last / injection / ?
  goal: 2 · tag: 시각 질문 · icon: calendar
  why: When was your last…?는 마지막 한 번을 짚는 틀이에요. injection은 주사 맞은 일을 가리켜요.
  distractorsKo: ['주사 시각, 휴대폰에 있나요?', '주사 시각은 차트에 남겨요.']
  blank: injection ← ['appointment', 'injection', 'delivery', 'visit']
  decoy: flu shot

## 8. 메트포르민 조영 병용
- persona: Raymond Foster (59y / Male) · role: patient
- tagline: I take metformin — is that a problem with the dye they're using today?
- brief: 조영제 사용 예정 환자의 메트포르민 병용 위험을 확인하세요.
- goals: ['메트포르민 마지막 복용과 조영제 병용 여부를 확인한다', '위험을 설명하고 팀에 보고한다']
- keyPhrases: ['When did you last take your metformin?', 'We may hold it around the time of the contrast dye.', "I'll flag this with the team before we proceed."]

### 8.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: I'll flag this with the team before we proceed.
  ko: 진행하기 전에 팀에 알릴게요.
  chunks: I'll flag this / with the team / before / we proceed / .
  goal: 2 · tag: 알림 약속 · icon: bell
  why: flag는 눈에 띄게 알린다는 뜻이에요. before we proceed가 진행 앞에서 알린다는 순서를 밝혀요.
  distractorsKo: ['팀에 알리기 전에 내용을 정리할게요.', '조영제는 신장으로 빠져요.']
  blank: flag ← ['copy', 'mail', 'flag', 'file']
  decoy: we start the dye
    decoy@0: we start the dye with the team before we proceed.
    decoy@1: I'll flag this we start the dye before we proceed.
    decoy@2: I'll flag this with the team we start the dye we proceed.
    decoy@3: I'll flag this with the team before we start the dye.
검토 B가 본 옛 값:
  en: I'll flag this with the team before we proceed.
  ko: 진행하기 전에 팀에 알릴게요.
  chunks: I'll flag this / with the team / before we / proceed / .
  goal: 2 · tag: 알림 약속 · icon: bell
  why: flag는 눈에 띄게 알린다는 뜻이에요. before we proceed가 진행 앞에서 알린다는 순서를 밝혀요.
  distractorsKo: ['팀에 알리기 전에 내용을 정리할게요.', '조영제는 신장으로 빠져요.']
  blank: flag ← ['copy', 'mail', 'flag', 'file']
  decoy: start the dye

### 8.3 — 바뀐 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Contrast dye can be hard on your kidneys, which clear metformin.
  ko: 조영제는 메트포르민을 걸러 내는 신장에 부담이 될 수 있어요.
  chunks: Contrast dye / can be hard / on your kidneys / , which clear / metformin / .
  goal: 1 · tag: 이유 설명 · icon: bulb
  why: can be hard on …으로 부담이 될 가능성만 말해 불안을 키우지 않고, which clear metformin으로 왜 메트포르민과 이어지는지 이유를 알려요.
  distractorsKo: ['메트포르민은 당뇨가 있는 분들이 흔히 처방받는 약이에요.', '조영제는 엑스선 검사 영상을 더 선명하게 보이게 해 줘요.']
  blank: kidneys ← ['lungs', 'kidneys', 'eyes', 'teeth']
  decoy: on the pump
    decoy@0: on the pump can be hard on your kidneys, which clear metformin.
    decoy@1: Contrast dye on the pump on your kidneys, which clear metformin.
    decoy@2: Contrast dye can be hard on the pump, which clear metformin.
    decoy@3: Contrast dye can be hard on your kidneys on the pump metformin.
    decoy@4: Contrast dye can be hard on your kidneys, which clear on the pump.
검토 B가 본 옛 값:
  en: Metformin and contrast dye together can be hard on your kidneys.
  ko: 메트포르민과 조영제를 같이 쓰면 신장에 부담이 될 수 있어요.
  chunks: Metformin and contrast dye / together / can be hard / on your kidneys / .
  goal: 1 · tag: 이유 설명 · icon: bulb
  why: can be hard on …으로 위험을 단정하지 않고 가능성으로 말해, 불안을 키우지 않으면서 이유를 알려요.
  distractorsKo: ['메트포르민은 당뇨가 있는 분들이 흔히 처방받는 약이에요.', '신장은 약과 노폐물을 몸 밖으로 내보내는 장기예요.']
  blank: kidneys ← ['lungs', 'kidneys', 'eyes', 'teeth']
  decoy: on the pump

### order 8 — 바뀜
지금: ko 메트포르민 조영제 확인 4문장 순서 · why 마지막 복용을 묻고, 조영제 때 중단할 수 있다고 알리고, 신장 부담이라는 이유를 설명한 뒤, 그 위험 때문에 팀에 보고해요.
  - When did you last take your metformin? | 메트포르민을 마지막으로 언제 드셨어요? | 질문
  - We may hold it around the time of the contrast dye. | 조영제를 쓰는 시간 즈음에는 중단할 수도 있어요 | 계획
  - That's because the dye can be hard on your kidneys, which clear metformin. | 조영제가 메트포르민을 걸러 내는 신장에 부담이 될 수 있어서예요 | 이유
  - Given that risk, I'm reporting this so the team can adjust the plan. | 그런 위험이 있으니 팀이 계획을 조정할 수 있게 보고할게요 | 보고
검토 B가 본 옛 order:
  - When did you last take your metformin? | 메트포르민을 마지막으로 언제 드셨어요?
  - We may hold it around the time of the contrast dye. | 조영제를 쓰는 시간 즈음에는 중단할 수도 있어요
  - That's because they can be hard on your kidneys together. | 같이 쓰면 신장에 부담이 될 수 있어서예요
  - Given that risk, I'm reporting this so the team can adjust the plan. | 그런 위험이 있으니 팀이 계획을 조정할 수 있게 보고할게요

## 9. 인슐린 펌프 착용
- persona: Emily Sanders (34y / Female) · role: patient
- tagline: I have an insulin pump on — do I keep it running during surgery?
- brief: 인슐린 펌프 착용 환자의 수술 중 펌프 관리 계획을 확인하세요.
- goals: ['펌프 위치와 기저 주입률을 확인한다', '수술 중 펌프 관리 계획을 팀과 조율한다']
- keyPhrases: ['Can you show me where your pump is placed?', "What's your current basal rate set to?", 'The team will decide whether to keep it running or switch over.']

### 9.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: What's your current basal rate set to?
  ko: 현재 기저 주입률이 어떻게 설정되어 있나요?
  chunks: What's / your current basal rate / set to / ?
  goal: 1 · tag: 설정 확인 · icon: gear
  why: What's your current…?로 지금 설정을 묻고, set to로 환자가 정해 둔 값을 짚어요.
  distractorsKo: ['현재 기저 주입률을 펌프 화면에서 같이 볼까요?', '기저 주입률은 종일 조금씩 들어가요.']
  blank: rate ← ['alarm', 'volume', 'rate', 'limit']
  decoy: in the morning
    decoy@0: in the morning your current basal rate set to?
    decoy@1: What's in the morning set to?
    decoy@2: What's your current basal rate in the morning?
검토 B가 본 옛 값:
  en: What's your current basal rate set to?
  ko: 현재 기저 주입률이 어떻게 설정되어 있나요?
  chunks: What's your current / basal rate / set to / ?
  goal: 1 · tag: 설정 확인 · icon: gear
  why: What's your current…?로 지금 설정을 묻고, set to로 환자가 정해 둔 값을 짚어요.
  distractorsKo: ['현재 기저 주입률을 펌프 화면에서 같이 볼까요?', '기저 주입률은 종일 조금씩 들어가요.']
  blank: rate ← ['alarm', 'volume', 'rate', 'limit']
  decoy: in the morning

## 10. 상시 스테로이드 복용
- persona: Barbara Quinn (62y / Female) · role: patient
- tagline: I've been on prednisone for years — will I need a stress dose today?
- brief: 상시 스테로이드 복용 환자의 스트레스 용량 필요 여부를 확인하세요.
- goals: ['스테로이드 종류·용량·복용 기간을 확인한다', '스트레스 용량 필요성을 팀에 전달한다']
- keyPhrases: ['How long have you been taking steroids?', "What's your usual daily dose?", "I'll let the team know you may need a stress dose."]

### 10.1 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: What's your usual daily dose?
  ko: 평소 매일 드시는 용량이 어떻게 되나요?
  chunks: What's / your usual / daily dose / ?
  goal: 1 · tag: 용량 질문 · icon: pill
  why: What's your usual …?은 평소 기준을 묻는 틀이에요. usual과 daily로 오늘이 아니라 매일 먹는 양을 짚어요.
  distractorsKo: ['평소 매일 드시는 용량이 약병에 적혀 있나요?', '스테로이드는 서서히 줄여서 끊어요.']
  blank: usual ← ['final', 'first', 'usual', 'largest']
  decoy: your lowest
    decoy@0: your lowest your usual daily dose?
    decoy@1: What's your lowest daily dose?
    decoy@2: What's your usual your lowest?
검토 B가 본 옛 값:
  en: What's your usual daily dose?
  ko: 평소 매일 드시는 용량이 어떻게 되나요?
  chunks: What's your usual / daily / dose / ?
  goal: 1 · tag: 용량 질문 · icon: pill
  why: What's your usual …?은 평소 기준을 묻는 틀이에요. usual과 daily로 오늘이 아니라 매일 먹는 양을 짚어요.
  distractorsKo: ['평소 매일 드시는 용량이 약병에 적혀 있나요?', '스테로이드는 서서히 줄여서 끊어요.']
  blank: usual ← ['final', 'first', 'usual', 'largest']
  decoy: What's your lowest

### 10.4 — 바뀐 필드: en, ko, chunks, why, blank
지금:
  en: If you need a stress dose, missing it could put you at risk.
  ko: 스트레스 용량이 필요한데 놓치면 위험해질 수 있어요.
  chunks: If you need / a stress dose / , missing it / could put you / at risk / .
  goal: 2 · tag: 위험 안내 · icon: shield
  why: If you need…로 필요한지는 아직 정해지지 않았다는 조건으로 말하고, could put you at risk로 놓쳤을 때의 결과를 가능성으로만 밝혀 겁주지 않아요.
  distractorsKo: ['스트레스 용량은 담당 팀이 상황에 맞춰 드려요.', '오래 드신 스테로이드는 몸의 스트레스 반응을 줄여요.']
  blank: missing ← ['charting', 'labeling', 'pricing', 'missing']
  decoy: at home
    decoy@0: at home a stress dose, missing it could put you at risk.
    decoy@1: If you need at home, missing it could put you at risk.
    decoy@2: If you need a stress dose at home could put you at risk.
    decoy@3: If you need a stress dose, missing it at home at risk.
    decoy@4: If you need a stress dose, missing it could put you at home.
검토 B가 본 옛 값:
  en: Missing a stress dose today could put you at risk.
  ko: 오늘 스트레스 용량을 놓치면 위험해질 수 있어요.
  chunks: Missing / a stress dose / today / could put you at risk / .
  goal: 2 · tag: 위험 안내 · icon: shield
  why: Missing …could put you at risk로 놓쳤을 때의 결과를 밝혀, 팀에 알리는 이유를 환자가 알게 해요.
  distractorsKo: ['스트레스 용량은 담당 팀이 상황에 맞춰 드려요.', '오래 드신 스테로이드는 몸의 스트레스 반응을 줄여요.']
  blank: Missing ← ['Charting', 'Labeling', 'Pricing', 'Missing']
  decoy: at home

### order 10 — 바뀜
지금: ko 상시 스테로이드 확인 4문장 순서 · why 복용 기간을 묻고, 그동안의 평소 용량을 묻고, 스트레스 용량이 필요할 수 있다고 팀에 알린다고 하고, 그 이유를 설명해요.
  - How long have you been taking steroids? | 스테로이드를 얼마나 오래 복용해 오셨어요? | 기간
  - Over that time, what's been your usual daily dose? | 그 기간 동안 평소 매일 드신 용량이 어떻게 되나요? | 용량
  - I'll let the team know you may need a stress dose. | 스트레스 용량이 필요할 수도 있다고 팀에 알려 둘게요 | 알림
  - That's because missing a needed stress dose could put you at risk. | 필요한 스트레스 용량을 놓치면 위험해질 수 있어서예요 | 이유
검토 B가 본 옛 order:
  - How long have you been taking steroids? | 스테로이드를 얼마나 오래 복용해 오셨어요?
  - Over that time, what's been your usual daily dose? | 그 기간 동안 평소 매일 드신 용량이 어떻게 되나요?
  - I'll let the team know you may need a stress dose. | 스트레스 용량이 필요할 수도 있다고 팀에 알려 둘게요
  - That's because missing a stress dose today could put you at risk. | 오늘 스트레스 용량을 놓치면 위험해질 수 있어서예요

## 11. 항혈소판 중단 심장 위험
- persona: Vincent Russo (67y / Male) · role: patient
- tagline: They told me to stop my heart medicine, but won't that put my heart at risk?
- brief: 항혈소판제 중단 시 혈전 위험과 출혈 위험의 균형을 설명하고 확인하세요.
- goals: ['중단에 대한 환자의 불안을 확인하고 설명한다', '심장 위험을 팀과 확인해 계획을 재확인한다']
- keyPhrases: ["I understand you're worried about stopping your heart medicine.", 'The team weighs your clot risk against bleeding during surgery.', 'Let me confirm the plan with your cardiologist and anesthesia.']

### 11.4 — 바뀐 필드: chunks
지금:
  en: I'll check back with your surgeon before we change anything.
  ko: 뭔가 바꾸기 전에 집도의께 다시 확인해 볼게요.
  chunks: I'll check back / with your surgeon / before / we change anything / .
  goal: 2 · tag: 재확인 약속 · icon: check
  why: check back with으로 다시 확인하겠다고 하고, before we change anything으로 바꾸기 전에 확인이 먼저라는 순서를 밝혀요.
  distractorsKo: ['집도의 답을 듣고 다시 말씀드릴게요.', '집도의는 수술을 직접 맡는 의사예요.']
  blank: change ← ['post', 'order', 'sign', 'change']
  decoy: with your dentist
    decoy@0: with your dentist with your surgeon before we change anything.
    decoy@1: I'll check back with your dentist before we change anything.
    decoy@2: I'll check back with your surgeon with your dentist we change anything.
    decoy@3: I'll check back with your surgeon before with your dentist.
검토 B가 본 옛 값:
  en: I'll check back with your surgeon before we change anything.
  ko: 뭔가 바꾸기 전에 집도의께 다시 확인해 볼게요.
  chunks: I'll check back / with your surgeon / before we / change anything / .
  goal: 2 · tag: 재확인 약속 · icon: check
  why: check back with으로 다시 확인하겠다고 하고, before we change anything으로 바꾸기 전에 확인이 먼저라는 순서를 밝혀요.
  distractorsKo: ['집도의 답을 듣고 다시 말씀드릴게요.', '집도의는 수술을 직접 맡는 의사예요.']
  blank: change ← ['post', 'order', 'sign', 'change']
  decoy: with your dentist

## 12. 금식 중 저혈당 증상
- persona: Theresa Boyd (55y / Female) · role: patient
- tagline: I've been fasting since midnight and now I feel shaky and sweaty.
- brief: 금식 중 저혈당 증상을 호소하는 환자를 사정하고 대응하세요.
- goals: ['저혈당 증상을 사정하고 즉시 혈당을 측정한다', '필요 시 신속히 처치하고 팀에 보고한다']
- keyPhrases: ["Tell me exactly how you're feeling right now.", "I'm going to check your blood sugar right away.", "Stay with me — we'll treat this quickly if it's low."]

### 12.2 (keyPhrase) — 바뀐 필드: ko, distractorsKo
지금:
  en: Stay with me — we'll treat this quickly if it's low.
  ko: 정신 놓지 마세요 — 낮으면 빠르게 처치할게요.
  chunks: Stay with me / — we'll treat this / quickly / if it's low / .
  goal: 2 · tag: 안심과 처치 · icon: shield
  why: Stay with me로 정신을 놓지 말라고 하고, if it's low로 결과에 따라 빠르게 처치할 것을 밝혀요.
  distractorsKo: ['혈당이 낮으면 어지러움을 느끼기도 해요.', '정신 놓지 마세요 — 낮으면 드릴 포도당을 꺼낼게요.']
  blank: quickly ← ['quietly', 'quickly', 'gently', 'loudly']
  decoy: with juice
    decoy@0: with juice — we'll treat this quickly if it's low.
    decoy@1: Stay with me with juice quickly if it's low.
    decoy@2: Stay with me — we'll treat this with juice if it's low.
    decoy@3: Stay with me — we'll treat this quickly with juice.
검토 B가 본 옛 값:
  en: Stay with me — we'll treat this quickly if it's low.
  ko: 제 곁에 계세요 — 낮으면 빠르게 처치할게요.
  chunks: Stay with me / — we'll treat this / quickly / if it's low / .
  goal: 2 · tag: 안심과 처치 · icon: shield
  why: Stay with me로 정신을 놓지 말라고 하고, if it's low로 결과에 따라 빠르게 처치할 것을 밝혀요.
  distractorsKo: ['혈당이 낮으면 어지러움을 느끼기도 해요.', '제 곁에 계세요 — 낮으면 드릴 포도당을 꺼낼게요.']
  blank: quickly ← ['quietly', 'quickly', 'gently', 'loudly']
  decoy: with juice

## 13. 한약·보조제 출혈 위험
- persona: Diane Nakamura (52y / Female) · role: patient
- tagline: I only take some herbal supplements — those don't really count, do they?
- brief: 비처방 한약·보조제의 출혈 위험 인자를 다시 확인하세요.
- goals: ['복용 중인 모든 보조제·한약을 확인한다', '출혈 위험이 있는 성분을 파악해 기록한다']
- keyPhrases: ['Even herbal supplements can matter before surgery.', 'Can you list everything you take, including vitamins and teas?', 'Some of these can increase bleeding, so we need to know.']

### 13.3 — 바뀐 필드: chunks
지금:
  en: Please tell me about any teas, oils, or vitamins you use at home.
  ko: 집에서 드시는 차, 오일, 비타민이 있으면 말씀해 주세요.
  chunks: Please tell me / about any teas / , oils / , or vitamins / you use at home / .
  goal: 1 · tag: 구체 질문 · icon: speech
  why: any teas, oils, or vitamins처럼 예를 들어 주면 환자가 자기가 먹는 것이 해당되는지 떠올리기 쉬워요.
  distractorsKo: ['집에서 드시는 차, 크림, 비타민이 있으면 말씀해 주세요.', '집에서 드시는 차, 오일, 주스가 있으면 말씀해 주세요.']
  blank: oils ← ['creams', 'gums', 'soups', 'oils']
  decoy: on your skin
    decoy@0: on your skin about any teas, oils, or vitamins you use at home.
    decoy@1: Please tell me on your skin, oils, or vitamins you use at home.
    decoy@2: Please tell me about any teas on your skin, or vitamins you use at home.
    decoy@3: Please tell me about any teas, oils on your skin you use at home.
    decoy@4: Please tell me about any teas, oils, or vitamins on your skin.
검토 B가 본 옛 값:
  en: Please tell me about any teas, oils, or vitamins you use at home.
  ko: 집에서 드시는 차, 오일, 비타민이 있으면 말씀해 주세요.
  chunks: Please tell me / about any teas, oils / , or vitamins / you use at home / .
  goal: 1 · tag: 구체 질문 · icon: speech
  why: any teas, oils, or vitamins처럼 예를 들어 주면 환자가 자기가 먹는 것이 해당되는지 떠올리기 쉬워요.
  distractorsKo: ['집에서 드시는 차, 크림, 비타민이 있으면 말씀해 주세요.', '집에서 드시는 차, 오일, 주스가 있으면 말씀해 주세요.']
  blank: oils ← ['creams', 'gums', 'soups', 'oils']
  decoy: on your skin

## 14. 약물 중단 지시 미이행
- persona: Dr. Alan Reyes (마취과 의사) · role: colleague
- tagline: Heads up — bed 4 took his full dose of apixaban this morning; the hold order wasn't followed.
- brief: 중단 지시가 이행되지 않은 사실을 발견해 팀에 보고하세요.
- goals: ['미중단 사실과 마지막 복용 시각을 정확히 파악한다', '팀에 SBAR로 신속히 보고한다']
- keyPhrases: ["Mr. Hayes in bed 4 didn't hold his blood thinner as ordered.", 'He took a full dose about six hours ago.', 'I wanted to flag this before the case moves forward.']

### 14.0 (keyPhrase) — 바뀐 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Mr. Hayes in bed 4 didn't hold his blood thinner as ordered.
  ko: 4번 침상 헤이스 씨가 지시대로 항응고제를 중단하지 않으셨어요.
  chunks: Mr. Hayes / in bed 4 / didn't hold / his blood thinner / as ordered / .
  goal: 1 · tag: 상황 보고 · icon: siren
  why: Mr. Hayes in bed 4처럼 이름으로 누구 이야기인지 먼저 밝히고 침상 번호로 위치를 더해요. didn't hold … as ordered로 무엇이 지시와 달랐는지 사실만 말해요.
  distractorsKo: ['헤이스 씨 차트에는 항응고제 중단 지시가 분명히 적혀 있었어요.', '헤이스 씨는 지금 대기실 4번 침상에서 순서를 기다리고 계세요.']
  blank: ordered ← ['ordered', 'printed', 'labeled', 'wished']
  decoy: as he planned
    decoy@0: as he planned in bed 4 didn't hold his blood thinner as ordered.
    decoy@1: Mr. Hayes as he planned didn't hold his blood thinner as ordered.
    decoy@2: Mr. Hayes in bed 4 as he planned his blood thinner as ordered.
    decoy@3: Mr. Hayes in bed 4 didn't hold as he planned as ordered.
    decoy@4: Mr. Hayes in bed 4 didn't hold his blood thinner as he planned.
검토 B가 본 옛 값:
  en: The patient in bed 4 didn't hold his blood thinner as ordered.
  ko: 4번 침상 환자분이 지시대로 항응고제를 중단하지 않으셨어요.
  chunks: The patient / in bed 4 / didn't hold / his blood thinner / as ordered / .
  goal: 1 · tag: 상황 보고 · icon: siren
  why: The patient in bed 4…로 누구 이야기인지 먼저 밝히고, didn't hold … as ordered로 무엇이 지시와 달랐는지 사실만 말해요.
  distractorsKo: ['그분 차트에는 항응고제 중단 지시가 분명히 적혀 있었어요.', '그분은 지금 대기실 4번 침상에서 순서를 기다리고 계세요.']
  blank: ordered ← ['ordered', 'printed', 'labeled', 'wished']
  decoy: as he planned

### 14.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: He took a full dose about six hours ago.
  ko: 약 여섯 시간 전에 전체 용량을 복용하셨어요.
  chunks: He took / a full dose / about / six hours ago / .
  goal: 1 · tag: 사실 보고 · icon: pill
  why: took a full dose about six hours ago처럼 무엇을 얼마나 언제 했는지 숫자로 말하면 판단 근거가 돼요.
  distractorsKo: ['항응고제 용량은 약병 라벨에 표기돼요.', '복용 뒤에도 성분은 한동안 몸에 남아요.']
  blank: took ← ['lost', 'took', 'dropped', 'spilled']
  decoy: a full breakfast
    decoy@0: a full breakfast a full dose about six hours ago.
    decoy@1: He took a full breakfast about six hours ago.
    decoy@2: He took a full dose a full breakfast six hours ago.
    decoy@3: He took a full dose about a full breakfast.
검토 B가 본 옛 값:
  en: He took a full dose about six hours ago.
  ko: 약 여섯 시간 전에 전체 용량을 복용하셨어요.
  chunks: He took / a full dose / about six hours / ago / .
  goal: 1 · tag: 사실 보고 · icon: pill
  why: took a full dose about six hours ago처럼 무엇을 얼마나 언제 했는지 숫자로 말하면 판단 근거가 돼요.
  distractorsKo: ['항응고제 용량은 약병 라벨에 표기돼요.', '복용 뒤에도 성분은 한동안 몸에 남아요.']
  blank: took ← ['lost', 'took', 'dropped', 'spilled']
  decoy: a full breakfast

### 14.4 — 바뀐 필드: en, ko, chunks, why
지금:
  en: I'll also report this to the surgeon right now.
  ko: 집도의께도 지금 바로 보고할게요.
  chunks: I'll also / report this / to the surgeon / right now / .
  goal: 2 · tag: 즉시 보고 · icon: siren
  why: I'll also …로 지금 하는 보고에 더해 한다는 걸 밝히고, right now로 곧바로 올리겠다고 해 미루지 않는다는 걸 분명히 해요.
  distractorsKo: ['집도의께 보고한 내용은 기록에 남길게요.', '보고는 미루지 않는 게 원칙이에요.']
  blank: report ← ['post', 'wrap', 'report', 'sort']
  decoy: in person
    decoy@0: in person report this to the surgeon right now.
    decoy@1: I'll also in person to the surgeon right now.
    decoy@2: I'll also report this in person right now.
    decoy@3: I'll also report this to the surgeon in person.
검토 B가 본 옛 값:
  en: I'll report this to the surgeon and anesthesia right now.
  ko: 지금 바로 집도의와 마취팀에 보고할게요.
  chunks: I'll report this / to the surgeon / and anesthesia / right now / .
  goal: 2 · tag: 즉시 보고 · icon: siren
  why: I'll report this …right now로 곧바로 올리겠다고 해 미루지 않는다는 걸 분명히 해요.
  distractorsKo: ['집도의께 보고한 내용은 기록에 남길게요.', '보고는 미루지 않는 게 원칙이에요.']
  blank: report ← ['post', 'wrap', 'report', 'sort']
  decoy: in person

### order 14 — 바뀜
지금: ko 항응고제 중단 지시 미이행 4문장 순서 · why 누가 지시를 안 지켰는지 말하고, 복용 내용을 알리고, 그 복용 때문에 진행 전에 알린다고 한 뒤, 이어서 집도의께도 바로 알린다고 해요.
  - Mr. Hayes in bed 4 didn't hold his blood thinner as ordered. | 4번 침상 헤이스 씨가 지시대로 항응고제를 중단하지 않으셨어요 | 보고
  - He took a full dose about six hours ago. | 약 여섯 시간 전에 전체 용량을 복용하셨어요 | 사실
  - Because of that dose, I wanted to flag this before the case moves forward. | 그 복용 때문에 수술 건이 진행되기 전에 알리고 싶었어요 | 목적
  - Right after telling you, I'll let the surgeon know too. | 선생님께 말씀드리고 바로 집도의께도 알릴게요 | 보고
검토 B가 본 옛 order:
  - The patient in bed 4 didn't hold his blood thinner as ordered. | 4번 침상 환자분이 지시대로 항응고제를 중단하지 않으셨어요
  - He took a full dose about six hours ago. | 약 여섯 시간 전에 전체 용량을 복용하셨어요
  - Because of that dose, I wanted to flag this before the case moves forward. | 그 복용 때문에 수술 건이 진행되기 전에 알리고 싶었어요
  - Right after telling you, I'll let the surgeon know too. | 선생님께 말씀드리고 바로 집도의께도 알릴게요

## 15. 항응고제 미중단 응급 출혈
- persona: Dr. Priya Nair (마취과 의사) · role: colleague
- tagline: He never stopped his warfarin and now he's oozing everywhere — can we get the reversal agent ready?
- brief: 항응고제 미중단 환자의 출혈에 대비해 역전제를 긴급 준비하세요.
- goals: ['미중단으로 인한 출혈 위험을 팀에 전달한다', '역전제와 응급 준비를 신속히 협조한다']
- keyPhrases: ["He didn't hold his warfarin and he's bleeding more than expected.", 'Can we get vitamin K and reversal agent to the room now?', "I'll draw a stat coag panel and stay on it."]

### 15.2 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: I'll draw a stat coag panel and stay on it.
  ko: 응고 패널을 즉시 뽑고 계속 지켜볼게요.
  chunks: I'll draw / a stat coag panel / and / stay on it / .
  goal: 2 · tag: 즉시 시행 · icon: lab
  why: I'll draw …and stay on it으로 내가 검사를 하고 결과를 놓치지 않겠다는 두 가지를 약속해요.
  distractorsKo: ['응고 패널은 혈액이 굳는 시간을 재요.', '응고 패널 뽑을 튜브를 바로 챙길게요.']
  blank: draw ← ['draw', 'read', 'spin', 'wipe']
  decoy: a stat CBC
    decoy@0: a stat CBC a stat coag panel and stay on it.
    decoy@1: I'll draw a stat CBC and stay on it.
    decoy@2: I'll draw a stat coag panel a stat CBC stay on it.
    decoy@3: I'll draw a stat coag panel and a stat CBC.
검토 B가 본 옛 값:
  en: I'll draw a stat coag panel and stay on it.
  ko: 응고 패널을 즉시 뽑고 계속 지켜볼게요.
  chunks: I'll draw / a stat coag panel / and stay / on it / .
  goal: 2 · tag: 즉시 시행 · icon: lab
  why: I'll draw …and stay on it으로 내가 검사를 하고 결과를 놓치지 않겠다는 두 가지를 약속해요.
  distractorsKo: ['응고 패널은 혈액이 굳는 시간을 재요.', '응고 패널 뽑을 튜브를 바로 챙길게요.']
  blank: draw ← ['draw', 'read', 'spin', 'wipe']
  decoy: a stat CBC

### 15.4 — 바뀐 필드: ko, distractorsKo
지금:
  en: Let's get blood products ready in case we need them fast.
  ko: 급하게 필요할 수 있으니 혈액 제제를 준비해 두죠.
  chunks: Let's get / blood products / ready / in case we need them / fast / .
  goal: 2 · tag: 준비 요청 · icon: bell
  why: in case we need them fast로 아직 필요하다고 확정하지 않았지만 준비해 둔다는 이유를 밝혀요.
  distractorsKo: ['혈액 제제 준비 상황을 바로 알려 드리죠.', '혈액형이 맞는지 꼭 살핀 다음에 사용해요.']
  blank: ready ← ['billed', 'sorted', 'weighed', 'ready']
  decoy: warm blankets
    decoy@0: warm blankets blood products ready in case we need them fast.
    decoy@1: Let's get warm blankets ready in case we need them fast.
    decoy@2: Let's get blood products warm blankets in case we need them fast.
    decoy@3: Let's get blood products ready warm blankets fast.
    decoy@4: Let's get blood products ready in case we need them warm blankets.
검토 B가 본 옛 값:
  en: Let's get blood products ready in case we need them fast.
  ko: 급하게 필요할 수 있으니 혈액 제제를 준비해 둘게요.
  chunks: Let's get / blood products / ready / in case we need them / fast / .
  goal: 2 · tag: 준비 요청 · icon: bell
  why: in case we need them fast로 아직 필요하다고 확정하지 않았지만 준비해 둔다는 이유를 밝혀요.
  distractorsKo: ['혈액 제제 준비 상황을 바로 알려 드릴게요.', '혈액형이 맞는지 꼭 살핀 다음에 사용해요.']
  blank: ready ← ['billed', 'sorted', 'weighed', 'ready']
  decoy: warm blankets

## 17. 저혈당 의식 저하
- persona: Jordan Blake (순회간호사) · role: colleague
- tagline: Her sugar just came back at 38 and she's barely responding — I need help here.
- brief: 저혈당으로 의식이 저하된 환자에게 응급 처치를 시행하세요.
- goals: ['저혈당에 따른 의식 저하를 즉시 인지한다', 'D50 투여 등 응급 처치를 신속히 협조한다']
- keyPhrases: ["Her blood sugar is 38 and she's not responding well.", 'Can we push D50 and recheck in a few minutes?', 'I need another set of hands right now.']

### 17.0 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Her blood sugar is 38 and she's not responding well.
  ko: 혈당이 38이고 반응이 좋지 않아요.
  chunks: Her blood sugar / is 38 / and / she's not responding well / .
  goal: 1 · tag: 상황 보고 · icon: siren
  why: and she's not responding well로 수치와 반응 상태를 한 문장에 묶어 심각함을 바로 전해요.
  distractorsKo: ['뇌는 저혈당에 가장 약한 장기예요.', '의식이 처지면 입으로는 당을 못 드려요.']
  blank: responding ← ['walking', 'hearing', 'responding', 'eating']
  decoy: she's not sleeping well
    decoy@0: she's not sleeping well is 38 and she's not responding well.
    decoy@1: Her blood sugar she's not sleeping well and she's not responding well.
    decoy@2: Her blood sugar is 38 she's not sleeping well she's not responding well.
    decoy@3: Her blood sugar is 38 and she's not sleeping well.
검토 B가 본 옛 값:
  en: Her blood sugar is 38 and she's not responding well.
  ko: 혈당이 38이고 반응이 좋지 않아요.
  chunks: Her blood sugar is 38 / and she's not / responding / well / .
  goal: 1 · tag: 상황 보고 · icon: siren
  why: and she's not responding well로 수치와 반응 상태를 한 문장에 묶어 심각함을 바로 전해요.
  distractorsKo: ['뇌는 저혈당에 가장 약한 장기예요.', '의식이 처지면 입으로는 당을 못 드려요.']
  blank: responding ← ['walking', 'hearing', 'responding', 'eating']
  decoy: sleeping

### 17.2 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: I need another set of hands right now.
  ko: 지금 바로 도와줄 손이 하나 더 필요해요.
  chunks: I need / another set of hands / right now / .
  goal: 2 · tag: 도움 요청 · icon: siren
  why: another set of hands는 사람이 한 명 더 필요하다는 관용 표현이고, right now가 급하다는 걸 보여 줘요.
  distractorsKo: ['저혈당 처치는 여럿이 나눠 맡아요.', '의식이 처진 환자는 기도도 같이 살펴요.']
  blank: hands ← ['hands', 'chairs', 'charts', 'pens']
  decoy: for the transfer
    decoy@0: for the transfer another set of hands right now.
    decoy@1: I need for the transfer right now.
    decoy@2: I need another set of hands for the transfer.
검토 B가 본 옛 값:
  en: I need another set of hands right now.
  ko: 지금 바로 도와줄 손이 하나 더 필요해요.
  chunks: I need / another set / of hands / right now / .
  goal: 2 · tag: 도움 요청 · icon: siren
  why: another set of hands는 사람이 한 명 더 필요하다는 관용 표현이고, right now가 급하다는 걸 보여 줘요.
  distractorsKo: ['저혈당 처치는 여럿이 나눠 맡아요.', '의식이 처진 환자는 기도도 같이 살펴요.']
  blank: hands ← ['hands', 'chairs', 'charts', 'pens']
  decoy: for the transfer

### 17.4 — 바뀐 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Let's recheck her sugar a few minutes after we give the D50.
  ko: D50을 주고 몇 분 뒤에 혈당을 재확인해 봐요.
  chunks: Let's recheck / her sugar / a few minutes / after we give the D50 / .
  goal: 2 · tag: 재확인 제안 · icon: check
  why: a few minutes after we give…로 처치 뒤 일정 시간이 지나서 다시 잰다는 순서와 시점을 밝혀 처치 효과를 확인하게 해요.
  distractorsKo: ['D50을 주고 몇 분 뒤에 잴 혈당기를 미리 켜 둬요.', 'D50은 혈관을 자극해서 굵은 정맥이 좋아요.']
  blank: give ← ['draw', 'label', 'carry', 'give']
  decoy: her temperature
    decoy@0: her temperature her sugar a few minutes after we give the D50.
    decoy@1: Let's recheck her temperature a few minutes after we give the D50.
    decoy@2: Let's recheck her sugar her temperature after we give the D50.
    decoy@3: Let's recheck her sugar a few minutes her temperature.
검토 B가 본 옛 값:
  en: Let's recheck her sugar right after we give the D50.
  ko: D50을 준 직후에 혈당을 재확인해 봐요.
  chunks: Let's recheck / her sugar / right after / we give the D50 / .
  goal: 2 · tag: 재확인 제안 · icon: check
  why: right after we give…로 처치 직후에 다시 잰다는 순서를 밝혀 처치 효과를 확인하게 해요.
  distractorsKo: ['D50 준 직후에 잴 혈당기를 미리 켜 둬요.', 'D50은 혈관을 자극해서 굵은 정맥로가 좋아요.']
  blank: give ← ['draw', 'label', 'carry', 'give']
  decoy: her temperature

### order 17 — 바뀜
지금: ko 저혈당 의식 저하 4문장 순서 · why 혈당과 반응을 보고하고, 그래서 도움을 청하고, 도움이 오는 동안 D50 주입을 요청한 뒤, 주입하고 몇 분 뒤 혈당을 다시 재요.
  - Her blood sugar is 38 and she's not responding well. | 혈당이 38이고 반응이 좋지 않아요 | 보고
  - Because of that, I need another set of hands right now. | 그래서 지금 바로 도와줄 손이 하나 더 필요해요 | 도움
  - While help comes, can we push D50 now? | 도움이 오는 동안 지금 D50을 주입할까요? | 처치
  - Let's recheck her sugar a few minutes after we give the D50. | D50을 주고 몇 분 뒤에 혈당을 재확인해 봐요 | 재확인
검토 B가 본 옛 order:
  - Her blood sugar is 38 and she's not responding well. | 혈당이 38이고 반응이 좋지 않아요
  - Because of that, I need another set of hands right now. | 그래서 지금 바로 도와줄 손이 하나 더 필요해요
  - While help comes, can we push D50 now? | 도움이 오는 동안 지금 D50을 주입할까요?
  - Let's recheck her sugar right after we give the D50. | D50을 준 직후에 혈당을 재확인해 봐요

## 18. 이중 항혈소판 스텐트 응급
- persona: Dr. Susan Lang (마취과 의사) · role: colleague
- tagline: He's on dual antiplatelets for a recent stent — stopping both worries me for stent thrombosis.
- brief: 최근 스텐트 환자의 이중 항혈소판제 중단에 따른 혈전 위험에 대응하세요.
- goals: ['스텐트 시기와 이중 항혈소판 중단 위험을 파악한다', '심장내과와 협의해 계획을 조정한다']
- keyPhrases: ['He had a drug-eluting stent placed just two months ago.', 'Stopping both antiplatelets raises the risk of stent thrombosis.', 'Can we loop in cardiology before we proceed?']

### 18.1 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Stopping both antiplatelets raises the risk of stent thrombosis.
  ko: 이중 항혈소판제를 중단하면 스텐트 혈전증 위험이 높아져요.
  chunks: Stopping both antiplatelets / raises / the risk / of stent thrombosis / .
  goal: 1 · tag: 위험 설명 · icon: shield
  why: raises the risk of…로 중단과 위험 사이의 원인과 결과를 간단히 이어 말해요.
  distractorsKo: ['스텐트 혈전증은 스텐트 안에서 혈액이 굳는 현상이에요.', '항혈소판제는 혈소판이 뭉치는 걸 막아 주는 약이에요.']
  blank: risk ← ['cost', 'risk', 'size', 'speed']
  decoy: of stent infection
    decoy@0: of stent infection raises the risk of stent thrombosis.
    decoy@1: Stopping both antiplatelets of stent infection the risk of stent thrombosis.
    decoy@2: Stopping both antiplatelets raises of stent infection of stent thrombosis.
    decoy@3: Stopping both antiplatelets raises the risk of stent infection.
검토 B가 본 옛 값:
  en: Stopping both antiplatelets raises the risk of stent thrombosis.
  ko: 이중 항혈소판제를 중단하면 스텐트 혈전증 위험이 높아져요.
  chunks: Stopping both antiplatelets / raises the risk / of stent / thrombosis / .
  goal: 1 · tag: 위험 설명 · icon: shield
  why: raises the risk of…로 중단과 위험 사이의 원인과 결과를 간단히 이어 말해요.
  distractorsKo: ['스텐트 혈전증은 스텐트 안에서 혈액이 굳는 현상이에요.', '항혈소판제는 혈소판이 뭉치는 걸 막아 주는 약이에요.']
  blank: risk ← ['cost', 'risk', 'size', 'speed']
  decoy: infection

### 18.3 — 바뀐 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo
지금:
  en: Let me confirm exactly when the stent was placed.
  ko: 스텐트를 정확히 언제 넣었는지 확인해 볼게요.
  chunks: Let me / confirm / exactly when / the stent was placed / .
  goal: 1 · tag: 확인 약속 · icon: check
  why: Let me confirm…으로 지금 확인해 보겠다고 약속하고, exactly when으로 대략이 아니라 정확한 시기를 확인한다고 해요. 시기에 따라 약 계획이 달라져서예요.
  distractorsKo: ['스텐트를 정확히 언제 넣었는지 확인한 건 적을게요.', '스텐트 삽입 날짜는 카드에 쓰여 있기도 해요.']
  blank: exactly ← ['roughly', 'loosely', 'exactly', 'generally']
  decoy: exactly why
    decoy@0: exactly why confirm exactly when the stent was placed.
    decoy@1: Let me exactly why exactly when the stent was placed.
    decoy@2: Let me confirm exactly why the stent was placed.
    decoy@3: Let me confirm exactly when exactly why.
검토 B가 본 옛 값:
  en: Tell me exactly when the stent was placed.
  ko: 스텐트를 정확히 언제 삽입했는지 말씀해 주세요.
  chunks: Tell me exactly / when the stent / was placed / .
  goal: 1 · tag: 시기 질문 · icon: speech
  why: Tell me exactly when…은 대략이 아니라 정확한 시기를 요청해요. 시기에 따라 약 계획이 달라져서 정확히 묻는 거예요.
  distractorsKo: ['스텐트 삽입 날짜는 카드에 쓰여 있기도 해요.', '스텐트를 정확히 언제 삽입했는지 적어 주세요.']
  blank: exactly ← ['roughly', 'loosely', 'exactly', 'generally']
  decoy: where the stent

## 19. 와파린 INR 위험 상승
- persona: Dr. Kevin Ortiz (외과 의사) · role: colleague
- tagline: Her INR came back at 4.8 — that's way too high for surgery; I'm calling it up now.
- brief: 위험 수준으로 상승한 INR을 긴급히 보고하세요.
- goals: ['위험 수준의 INR을 신속히 인지한다', '팀에 보고하고 수술 지연 여부를 논의한다']
- keyPhrases: ['Her INR just resulted at 4.8.', "I'm worried that's too high to proceed safely today.", "I'm reporting this to anesthesia now as well."]

### 19.1 (keyPhrase) — 바뀐 필드: en, ko, chunks, tag, icon, why, distractorsKo
지금:
  en: I'm worried that's too high to proceed safely today.
  ko: 오늘 안전하게 진행하기에는 너무 높은 것 같아 걱정돼요.
  chunks: I'm worried / that's too high / to proceed safely / today / .
  goal: 1 · tag: 우려 전달 · icon: faceWorried
  why: I'm worried…로 진행 여부를 판정하지 않고 우려를 전해, 진행할지는 집도의가 정하도록 남겨요. too high to proceed safely로 무엇이 걱정인지 수치와 안전을 이어 분명히 말해요.
  distractorsKo: ['오늘 빠르게 진행하기에는 너무 높은 것 같아 걱정돼요.', 'INR은 혈액이 굳는 데 걸리는 시간을 비율로 나타내요.']
  blank: safely ← ['swiftly', 'quietly', 'lightly', 'safely']
  decoy: in clinic
    decoy@0: in clinic that's too high to proceed safely today.
    decoy@1: I'm worried in clinic to proceed safely today.
    decoy@2: I'm worried that's too high in clinic today.
    decoy@3: I'm worried that's too high to proceed safely in clinic.
검토 B가 본 옛 값:
  en: That's too high to proceed safely today.
  ko: 오늘 안전하게 진행하기에는 너무 높아요.
  chunks: That's too high / to proceed safely / today / .
  goal: 1 · tag: 판단 전달 · icon: siren
  why: too high to …로 기준을 넘었다는 판단을 전해요. safely는 안전을 위해서라는 이유를 담아요.
  distractorsKo: ['와파린 작용은 비타민 K로 되돌려요.', 'INR은 혈액 응고 시간을 비율로 나타내요.']
  blank: safely ← ['swiftly', 'quietly', 'lightly', 'safely']
  decoy: in clinic

### 19.2 (keyPhrase) — 바뀐 필드: en, ko, chunks, why, distractorsKo
지금:
  en: I'm reporting this to anesthesia now as well.
  ko: 마취팀에도 지금 이걸 보고할게요.
  chunks: I'm reporting this / to anesthesia / now / as well / .
  goal: 2 · tag: 즉시 보고 · icon: bell
  why: as well은 지금 말씀드리는 집도의께 더해 마취팀에도 알린다는 뜻이라, 상대를 3인칭으로 부르지 않고도 두 곳 모두에 보고한다는 걸 밝혀요. I'm reporting this…now로 지금 하고 있다고 말해 지체 없이 올라간다는 걸 보여 줘요.
  distractorsKo: ['보고한 시간은 차트에 남길게요.', 'INR은 응고 인자가 줄면 올라가요.']
  blank: reporting ← ['reporting', 'printing', 'posting', 'filing']
  decoy: by phone
    decoy@0: by phone to anesthesia now as well.
    decoy@1: I'm reporting this by phone now as well.
    decoy@2: I'm reporting this to anesthesia by phone as well.
    decoy@3: I'm reporting this to anesthesia now by phone.
검토 B가 본 옛 값:
  en: I'm reporting this to anesthesia and the surgeon now.
  ko: 지금 마취팀과 집도의께 이걸 보고할게요.
  chunks: I'm reporting this / to anesthesia / and the surgeon / now / .
  goal: 2 · tag: 즉시 보고 · icon: bell
  why: I'm reporting this…now로 지금 하고 있다고 말해 지체 없이 올라간다는 걸 보여 줘요.
  distractorsKo: ['결과지는 원본 그대로 차트에 붙여 둘게요.', 'INR은 응고 인자가 줄면 올라가요.']
  blank: reporting ← ['reporting', 'printing', 'posting', 'filing']
  decoy: by phone

### 19.3 — 바뀐 필드: chunks, decoy
지금:
  en: A number that high means she's at risk of bleeding.
  ko: 그 정도로 높은 수치는 출혈 위험이 있다는 뜻이에요.
  chunks: A number / that high / means / she's at risk of bleeding / .
  goal: 1 · tag: 이유 설명 · icon: bulb
  why: means she's at risk of…로 수치가 무엇을 뜻하는지 결과로 이어 말해 왜 위험한지 알려요.
  distractorsKo: ['INR 수치가 높으면 응고에 시간이 오래 걸려요.', 'INR 결과를 보고 약 용량을 조절할 때가 많아요.']
  blank: high ← ['low', 'high', 'normal', 'stable']
  decoy: she's at risk of falling
    decoy@0: she's at risk of falling that high means she's at risk of bleeding.
    decoy@1: A number she's at risk of falling means she's at risk of bleeding.
    decoy@2: A number that high she's at risk of falling she's at risk of bleeding.
    decoy@3: A number that high means she's at risk of falling.
검토 B가 본 옛 값:
  en: A number that high means she's at risk of bleeding.
  ko: 그 정도로 높은 수치는 출혈 위험이 있다는 뜻이에요.
  chunks: A number / that high / means she's / at risk of bleeding / .
  goal: 1 · tag: 이유 설명 · icon: bulb
  why: means she's at risk of…로 수치가 무엇을 뜻하는지 결과로 이어 말해 왜 위험한지 알려요.
  distractorsKo: ['INR 수치가 높으면 응고에 시간이 오래 걸려요.', 'INR 결과를 보고 약 용량을 조절할 때가 많아요.']
  blank: high ← ['low', 'high', 'normal', 'stable']
  decoy: at risk of falling

## 20. 인슐린 펌프 오작동 고혈당
- persona: Ashley Monroe (27y / Female) · role: patient
- tagline: My pump's been alarming all morning and now my sugar reading is really high.
- brief: 인슐린 펌프 오작동으로 고혈당이 발생한 환자에게 긴급히 대응하세요.
- goals: ['펌프 오작동과 고혈당 상태를 확인한다', '즉시 혈당을 재측정하고 팀에 보고한다']
- keyPhrases: ["Let's look at your pump and your last blood sugar together.", "I'm going to recheck your sugar and tell the team right away.", "We'll manage this — I know it's worrying."]

### 20.0 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Let's look at your pump and your last blood sugar together.
  ko: 펌프와 마지막 혈당을 함께 살펴봐요.
  chunks: Let's look at / your pump / and your last blood sugar / together / .
  goal: 1 · tag: 함께 살피기 · icon: magnify
  why: Let's look at…으로 함께 보자고 해 환자가 점검받는다는 느낌 없이 참여하게 해요. 펌프와 혈당을 같이 보면 원인을 찾기 쉬워요.
  distractorsKo: ['펌프 화면에 최근 주입 내역이 떠요.', '같이 살펴볼 펌프 화면을 켜 봐요.']
  blank: pump ← ['pen', 'pump', 'scale', 'mask']
  decoy: your insulin pen
    decoy@0: your insulin pen your pump and your last blood sugar together.
    decoy@1: Let's look at your insulin pen and your last blood sugar together.
    decoy@2: Let's look at your pump your insulin pen together.
    decoy@3: Let's look at your pump and your last blood sugar your insulin pen.
검토 B가 본 옛 값:
  en: Let's look at your pump and your last blood sugar together.
  ko: 펌프와 마지막 혈당을 함께 살펴봐요.
  chunks: Let's look at / your pump / and your last / blood sugar / together / .
  goal: 1 · tag: 함께 살피기 · icon: magnify
  why: Let's look at…으로 함께 보자고 해 환자가 점검받는다는 느낌 없이 참여하게 해요. 펌프와 혈당을 같이 보면 원인을 찾기 쉬워요.
  distractorsKo: ['펌프 화면에 최근 주입 내역이 떠요.', '같이 살펴볼 펌프 화면을 켜 봐요.']
  blank: pump ← ['pen', 'pump', 'scale', 'mask']
  decoy: your insulin pen

### 20.2 (keyPhrase) — 바뀐 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: We'll manage this — I know it's worrying.
  ko: 저희가 처리할게요 — 걱정되시는 거 알아요.
  chunks: We'll manage this / — I know / it's worrying / .
  goal: 2 · tag: 안심·공감 · icon: faceWorried
  why: We'll manage this로 환자 혼자가 아니라는 점을 먼저 말하고, I know it's worrying으로 걱정하지 말라고 막는 대신 걱정되는 마음을 그대로 인정해요.
  distractorsKo: ['저희가 처리할게요 — 답답하신 거 알아요.', '펌프 경보는 여러 이유로 울릴 수 있어요.']
  blank: manage ← ['manage', 'record', 'photograph', 'announce']
  decoy: it's beeping
    decoy@0: it's beeping — I know it's worrying.
    decoy@1: We'll manage this it's beeping it's worrying.
    decoy@2: We'll manage this — I know it's beeping.
검토 B가 본 옛 값:
  en: We'll manage this — try not to worry.
  ko: 저희가 처리할게요 — 너무 걱정하지 마세요.
  chunks: We'll manage this / — try not / to worry / .
  goal: 2 · tag: 안심 · icon: faceWorried
  why: We'll manage this로 환자 혼자가 아니라는 점을 먼저 말하고, try not to worry로 부드럽게 권해요. 명령이 아니라 try로 완곡해요.
  distractorsKo: ['저희가 처리할게요 — 너무 서두르지 마세요.', '펌프 경보는 여러 이유로 울릴 수 있어요.']
  blank: manage ← ['manage', 'record', 'photograph', 'announce']
  decoy: to move

### 20.3 — 바뀐 필드: chunks, decoy
지금:
  en: Tell me exactly what your pump alarm has been showing.
  ko: 펌프 경보에 정확히 뭐라고 떴는지 말씀해 주세요.
  chunks: Tell me exactly / what / your pump alarm / has been showing / .
  goal: 1 · tag: 경보 질문 · icon: speech
  why: Tell me exactly…는 대략이 아니라 정확한 내용을 요청해요. has been showing은 지금까지 계속 떴던 것을 묻는 현재완료예요.
  distractorsKo: ['펌프 경보에 정확히 뭐라고 떴는지 보여 주세요.', '펌프 경보에 정확히 뭐라고 떴는지 읽어 주세요.']
  blank: alarm ← ['strap', 'alarm', 'cover', 'clip']
  decoy: your meter
    decoy@0: your meter what your pump alarm has been showing.
    decoy@1: Tell me exactly your meter your pump alarm has been showing.
    decoy@2: Tell me exactly what your meter has been showing.
    decoy@3: Tell me exactly what your pump alarm your meter.
검토 B가 본 옛 값:
  en: Tell me exactly what your pump alarm has been showing.
  ko: 펌프 경보에 정확히 뭐라고 떴는지 말씀해 주세요.
  chunks: Tell me exactly / what your pump alarm / has been / showing / .
  goal: 1 · tag: 경보 질문 · icon: speech
  why: Tell me exactly…는 대략이 아니라 정확한 내용을 요청해요. has been showing은 지금까지 계속 떴던 것을 묻는 현재완료예요.
  distractorsKo: ['펌프 경보에 정확히 뭐라고 떴는지 보여 주세요.', '펌프 경보에 정확히 뭐라고 떴는지 읽어 주세요.']
  blank: alarm ← ['strap', 'alarm', 'cover', 'clip']
  decoy: what your meter

