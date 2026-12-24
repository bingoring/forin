# or-pacu-emergence — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 92개, 뉘앙스 51문항, order 18장. seed 바뀐 상황: [1, 2, 3, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20].


## 1. 기도 개방 확인 — seed 바뀜, 전부 실음
- persona: Tina Marsh (PACU RN / Female) · mood neutral · 꼼꼼하고 침착 · 하는 일을 알리고 손을 맞춘다 · role colleague
- tagline: He just got here from the OR — I'm hooking up his monitor.
- brief: 회복 중 환자의 기도 개방 상태를 확인하세요.
- goals: ['환자의 기도 개방을 확인한다', '호흡음을 청진하며 안전을 확인한다']
- keyPhrases: ["Let's confirm his airway is patent.", 'I hear clear, unobstructed breath sounds.', "Let's reposition his head to keep it open."]
- 바뀐 seed 필드: tagline, persona.speakingStyle
  - 옛 persona: PACU RN / Female · neutral · 꼼꼼하고 침착 · 관찰을 공유한다
  - 옛 tagline: Let's confirm his airway's patent — I want to hear clear breath sounds before we relax.

### 1.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's confirm his airway is patent.
  ko: 기도가 개방되어 있는지 확인해 봅시다.
  chunks: Let's confirm / his airway / is patent / .
  goal: 1 · tag: 개방 확인 · icon: stetho
  why: "Let's confirm"은 혼자 판단하지 않고 함께 확인하자는 팀의 말이에요.
  distractorsKo: ['기도가 깨끗하면 머리를 편히 받쳐 줍시다.', '기도를 확인한 결과를 서로 말합시다.']
  blank: patent ← ['painful', 'patent', 'dry', 'swollen']
  decoy: his ID band
    decoy@0: his ID band his airway is patent.
    decoy@1: Let's confirm his ID band is patent.
    decoy@2: Let's confirm his airway his ID band.

### 1.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I hear clear, unobstructed breath sounds.
  ko: 깨끗하고 막히지 않은 호흡음이 들려요.
  chunks: I hear / clear / , unobstructed / breath sounds / .
  goal: 2 · tag: 호흡음 보고 · icon: speaker
  why: 들은 것을 "I hear"로 말하면 추측이 아니라 관찰이라는 점이 분명해요.
  distractorsKo: ['호흡음은 들리는데 조금 거칠게 들려요.', '막힌 듯한 호흡음이 간간이 들려요.']
  blank: clear ← ['muffled', 'wheezy', 'faint', 'clear']
  decoy: hallway sounds
    decoy@0: hallway sounds clear, unobstructed breath sounds.
    decoy@1: I hear hallway sounds, unobstructed breath sounds.
    decoy@2: I hear clear hallway sounds breath sounds.
    decoy@3: I hear clear, unobstructed hallway sounds.

### 1.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Let's reposition his head to keep it open.
  ko: 기도가 계속 열려 있게 머리 자세를 바꿔 봅시다.
  chunks: Let's reposition / his head / to keep it open / .
  goal: 1 · tag: 머리 자세 · icon: bandage
  why: "to keep it open"으로 목적을 붙이면 왜 자세를 바꾸는지 팀이 바로 알아요.
  distractorsKo: ['머리 자세를 바꾸도록 베개를 뺍시다.', '침이 고이지 않게 머리 자세를 바꿔 봅시다.']
  blank: head ← ['head', 'knee', 'ankle', 'wrist']
  decoy: his ankles
    decoy@0: his ankles his head to keep it open.
    decoy@1: Let's reposition his ankles to keep it open.
    decoy@2: Let's reposition his head his ankles.
검토 B가 본 옛 값:
  en: Let's reposition his head to keep it open.
  ko: 기도가 계속 열려 있게 머리 자세를 바꿔 봅시다.
  chunks: Let's reposition / his head / to keep it / open / .
  goal: 1 · tag: 머리 자세 · icon: bandage
  why: "to keep it open"으로 목적을 붙이면 왜 자세를 바꾸는지 팀이 바로 알아요.
  distractorsKo: ['머리 자세를 바꾸도록 베개를 뺍시다.', '침이 고이지 않게 머리 자세를 바꿔 봅시다.']
  blank: head ← ['head', 'knee', 'ankle', 'wrist']
  decoy: his ankles

### 1.3 — B와 다른 필드: 없음
지금:
  en: Breath sounds are equal on both sides.
  ko: 양쪽 호흡음이 같아요.
  chunks: Breath sounds / are equal / on both sides / .
  goal: 2 · tag: 양측 비교 · icon: stetho
  why: "both sides"를 말하면 좌우를 비교해 들었다는 것까지 전해져요.
  distractorsKo: ['양쪽 호흡음이 작아요.', '왼쪽 호흡음이 더 작아요.']
  blank: equal ← ['equal', 'absent', 'diminished', 'noisy']
  decoy: on the left arm
    decoy@0: on the left arm are equal on both sides.
    decoy@1: Breath sounds on the left arm on both sides.
    decoy@2: Breath sounds are equal on the left arm.

### 1.4 — B와 다른 필드: 없음
지금:
  en: Let's watch him closely for the next few minutes.
  ko: 앞으로 몇 분간 면밀히 지켜봅시다.
  chunks: Let's watch him / closely / for the next / few minutes / .
  goal: 2 · tag: 면밀 관찰 · icon: magnify
  why: "for the next few minutes"로 언제까지 더 살필지 팀에 알려요.
  distractorsKo: ['앞으로 몇 분은 귀 기울입시다.', '앞으로 몇 분간 옆에 머뭅시다.']
  blank: closely ← ['neatly', 'politely', 'closely', 'loudly']
  decoy: with a smile
    decoy@0: with a smile closely for the next few minutes.
    decoy@1: Let's watch him with a smile for the next few minutes.
    decoy@2: Let's watch him closely with a smile few minutes.
    decoy@3: Let's watch him closely for the next with a smile.

### 뉘앙스 1·0 pair — B와 같음
지금:
    kind: pair
    words:
    - w-reposition
    pairs:
    - - listen to
      - both lungs
    - - reposition
      - his head
    - - for the next
      - few minutes
    decoys:
    - patent on
    why: listen to는 청진 대상(both lungs), reposition은 자세를 바꿀 부위(his head), for the next는 앞으로의 시간을 여는 말이에요.

### 뉘앙스 1·1 context — B와 같음
지금:
    kind: context
    words:
    - w-patent
    - w-airway
    word: patent
    ko: 개방된
    scenes:
    - who: 동료 간호사에게
      icon: speech
      en: Airway's patent — I just checked.
      ok: true
    - who: 차트 기록
      icon: pencil
      en: Airway patent, breath sounds clear bilaterally.
      ok: true
    - who: 보호자에게
      icon: me
      en: Your husband's airway is patent.
      ok: false
      fix: He's breathing on his own, and his airway is open. We're watching him closely.
    why: patent는 의료진끼리는 정확한 말이지만, 가족은 '특허'로 떠올리거나 못 알아들을 수 있어요. 가족에게는 open이라고 해요.

### 뉘앙스 1·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-equal
    - w-clear
    who: 동료에게 · 청진 결과
    icon: speech
    before:
    - 'Breath sounds '
    - are fine I guess
    - .
    options:
    - are fine I guess
    - are clear and equal
    - sound like nothing's wrong
    answer: are clear and equal
    notes:
      are fine I guess: 추측처럼 들려서 확인했는지 알 수 없어요.
      are clear and equal: 들은 것을 그대로 말해서 동료가 바로 판단에 쓸 수 있어요.
      sound like nothing's wrong: 무엇을 들었는지 빠지고 결론만 남아요.
    ko: 호흡음이 깨끗하고 양쪽이 같아요.
    why: 청진 결과는 '괜찮다'보다 들은 성질(clear, equal)로 전해요.

### order 1 — B와 다름
지금:
  ko 기도 개방 확인 순서 · why 먼저 양쪽을 들어 보고 결과를 말한 뒤, 자세를 잡아 주고 이어서 지켜봐요.
  - While you do that, I'll listen to both sides of his chest. | 그동안 제가 양쪽 가슴을 들어 볼게요 | 청진
  - Both of those sides have clear, unobstructed breath sounds. | 양쪽 모두 깨끗한 호흡음이에요 | 보고
  - To keep them clear, let's reposition his head a little. | 호흡음이 계속 깨끗하게 들리도록 머리 자세를 조금 바꿔 봅시다 | 자세
  - With his head set, I'll watch him closely for a few minutes. | 머리를 잡았으니 몇 분간 지켜볼게요 | 관찰
검토 B가 본 옛 order:
  ko 기도 개방 확인 순서 · why 먼저 양쪽을 들어 보고 결과를 말한 뒤, 자세를 잡아 주고 이어서 지켜봐요.
  - While you do that, I'll listen to both sides of his chest. | 그동안 제가 양쪽 가슴을 들어 볼게요 | 청진
  - Both of those sides have clear, unobstructed breath sounds. | 양쪽 모두 깨끗한 호흡음이에요 | 보고
  - To keep them clear, let's reposition his head a little. | 계속 깨끗하게 머리 자세를 조금 바꿔 봅시다 | 자세
  - With his head set, I'll watch him closely for a few minutes. | 머리를 잡았으니 몇 분간 지켜볼게요 | 관찰

## 2. 산소 투여 — seed 바뀜, 전부 실음
- persona: Nancy Boyd (57y / Female) · mood anxious · 호흡에 예민 · 불안하게 확인한다 · role patient
- tagline: I feel like I can't get a full breath — is that normal?
- brief: 회복 중 환자에게 산소를 투여하며 안심시키세요.
- goals: ['환자에게 산소를 투여한다', '호흡을 사정하고 안심시킨다']
- keyPhrases: ["I'm giving you some oxygen to help you breathe easier.", 'Take slow, deep breaths for me.', 'Let me make sure your breathing is fine.']
- 바뀐 seed 필드: keyPhrases
  - 옛 persona: 57y / Female · anxious · 호흡에 예민 · 불안하게 확인한다
  - 옛 keyPhrases: ["I'm giving you some oxygen to help you breathe easier.", 'Take slow, deep breaths for me.', 'Your breathing is doing just fine.']

### 2.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm giving you some oxygen to help you breathe easier.
  ko: 숨쉬기 편하시라고 산소를 좀 드릴게요.
  chunks: I'm giving you / some oxygen / to help you / breathe easier / .
  goal: 1 · tag: 산소 설명 · icon: bulb
  why: 무엇을 하는지와 이유("to help you")를 함께 말하면 마스크를 받아들이기 쉬워요.
  distractorsKo: ['산소를 드리면서 손끝에 센서도 낄게요.', '마취가 덜 깨셔서 산소를 좀 드릴게요.']
  blank: oxygen ← ['gauze', 'lotion', 'paper', 'oxygen']
  decoy: a fresh sheet
    decoy@0: a fresh sheet some oxygen to help you breathe easier.
    decoy@1: I'm giving you a fresh sheet to help you breathe easier.
    decoy@2: I'm giving you some oxygen a fresh sheet breathe easier.
    decoy@3: I'm giving you some oxygen to help you a fresh sheet.

### 2.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Take slow, deep breaths for me.
  ko: 천천히 깊게 숨을 쉬어 보세요.
  chunks: Take / slow, deep breaths / for me / .
  goal: 2 · tag: 심호흡 유도 · icon: speech
  why: "for me"는 명령을 부탁처럼 부드럽게 해 줘요.
  distractorsKo: ['어깨 힘을 편히 빼 보세요.', '숨 쉬기 전에 등을 곧게 세워 보세요.']
  blank: deep ← ['deep', 'shaky', 'loud', 'forced']
  decoy: for the clipboard
    decoy@0: for the clipboard slow, deep breaths for me.
    decoy@1: Take for the clipboard for me.
    decoy@2: Take slow, deep breaths for the clipboard.
검토 B가 본 옛 값:
  en: Take slow, deep breaths for me.
  ko: 천천히 깊게 숨을 쉬어 보세요.
  chunks: Take slow / , deep breaths / for me / .
  goal: 2 · tag: 심호흡 유도 · icon: speech
  why: "for me"는 명령을 부탁처럼 부드럽게 해 줘요.
  distractorsKo: ['어깨 힘을 편히 빼 보세요.', '숨 쉬기 전에 등을 곧게 세워 보세요.']
  blank: deep ← ['deep', 'shaky', 'loud', 'forced']
  decoy: for the clipboard

### 2.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo, blank
지금:
  en: Let me make sure your breathing is fine.
  ko: 호흡이 괜찮은지 제가 확인해 볼게요.
  chunks: Let me make sure / your breathing / is fine / .
  goal: 2 · tag: 호흡 확인 · icon: stetho
  why: 숨이 안 쉬어진다는 말에는 괜찮다고 하기 전에 먼저 확인하겠다고 답해요.
  distractorsKo: ['호흡이 답답하시니 제가 옆에 있을게요.', '호흡이 편하시게 침대를 세울게요.']
  blank: fine ← ['fine', 'torn', 'signed', 'stapled']
  decoy: is scheduled
    decoy@0: is scheduled your breathing is fine.
    decoy@1: Let me make sure is scheduled is fine.
    decoy@2: Let me make sure your breathing is scheduled.
검토 B가 본 옛 값:
  en: Your breathing is doing just fine.
  ko: 호흡은 아주 잘 하고 계세요.
  chunks: Your breathing / is doing / just fine / .
  goal: 2 · tag: 호흡 안심 · icon: check
  why: 사정해서 확인한 뒤에 전해야 하는 말이에요. 호소 직후에는 먼저 확인부터 해요.
  distractorsKo: ['호흡이 어떤지 살필게요.', '숨쉬기 편한 자세가 따로 정해져요.']
  blank: breathing ← ['breathing', 'hearing', 'walking', 'eating']
  decoy: is scheduled

### 2.3 — B와 다른 필드: 없음
지금:
  en: This mask will give you extra oxygen.
  ko: 이 마스크가 산소를 더 드릴 거예요.
  chunks: This mask / will give you / extra oxygen / .
  goal: 1 · tag: 마스크 설명 · icon: shield
  why: 기구의 역할을 한 문장으로 말하면 얼굴에 덮이는 느낌의 불안이 줄어요.
  distractorsKo: ['이 마스크가 얼굴에 좀 차가울 거예요.', '이 마스크는 코와 입을 덮어요.']
  blank: mask ← ['sling', 'mask', 'drape', 'splint']
  decoy: This sheet
    decoy@0: This sheet will give you extra oxygen.
    decoy@1: This mask This sheet extra oxygen.
    decoy@2: This mask will give you This sheet.

### 2.4 — B와 다른 필드: 없음
지금:
  en: Let me know if you still feel short of breath.
  ko: 그래도 숨이 차면 알려 주세요.
  chunks: Let me know / if you / still feel / short of breath / .
  goal: 2 · tag: 증상 알림 · icon: pager
  why: 산소를 드린 뒤에도 답답함이 남으면 말해 달라는 뜻이에요. "still"이 앞의 호소를 들었다는 표시가 돼요.
  distractorsKo: ['마스크가 불편하면 알려 주세요.', '어지러우면 알려 주세요.']
  blank: breath ← ['sleep', 'breath', 'time', 'patience']
  decoy: if you feel bored
    decoy@0: if you feel bored if you still feel short of breath.
    decoy@1: Let me know if you feel bored still feel short of breath.
    decoy@2: Let me know if you if you feel bored short of breath.
    decoy@3: Let me know if you still feel if you feel bored.

### 뉘앙스 2·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-breathe
    cue: 숨이 다 안 쉬어진다며 불안해하는 환자에게, 지금 해 달라고 분명하면서도 차분하게 말해요.
    scale:
    - You could breathe a bit deeper if you like.
    - Take slow, deep breaths for me.
    - Big breath! Come on, breathe!
    answerAt: 1
    why: 첫 문장은 해도 되고 안 해도 되는 것처럼 들리고, 마지막은 다급해서 불안을 키워요. 가운데가 분명하고 차분해요.
    example: Take slow, deep breaths for me.
    exKo: 천천히 깊게 숨을 쉬어 보세요.

### 뉘앙스 2·1 context — B와 같음
지금:
    kind: context
    words:
    - w-oxygen
    word: oxygen
    ko: 산소
    scenes:
    - who: 환자에게
      icon: me
      en: Supplemental oxygen is being initiated for desaturation.
      ok: false
      fix: I'm putting some oxygen on you to help you breathe.
    - who: 동료 간호사에게
      icon: speech
      en: She's on oxygen by mask now.
      ok: true
    - who: 환자에게
      icon: me
      en: This mask gives you extra oxygen. Keep it on for me.
      ok: true
    why: 첫 장면은 차트 문장 같아서 숨이 찬 환자에게 더 겁을 줄 수 있어요. 무엇을 왜 하는지 쉬운 말로 해요.

### 뉘앙스 2·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-oxygen
    who: 환자에게 · 숨이 안 쉬어진다는 호소
    icon: me
    before:
    - 'I hear you. '
    - Try not to think about it
    - .
    options:
    - Try not to think about it
    - Let's wait and see for now
    - Let me check your oxygen
    answer: Let me check your oxygen
    notes:
      Try not to think about it: 호소를 다른 데로 돌리려는 말이라 확인이 빠져요.
      Let's wait and see for now: 숨이 차다는 호소를 지켜보기로 미뤄요.
      Let me check your oxygen: 호소를 받고 바로 확인하겠다고 말해요.
    ko: 말씀 들었어요. 산소 수치를 확인해 볼게요.
    why: 숨이 차다는 호소에는 미루지 않고 사정해요.

### order 2 — B와 다름
지금:
  ko 숨이 답답한 환자 응대 순서 · why 호소를 받고 바로 확인하면서 산소를 드려요. 그다음 숨을 함께 고르고, 그래도 답답하면 말해 달라고 해요.
  - Thank you for telling me — I'm checking your breathing now. | 말해 줘서 고마워요, 숨을 확인할게요 | 사정
  - While I check, this mask will give you extra oxygen. | 확인하는 동안 마스크로 산소를 드려요 | 산소
  - With that mask on, take slow, deep breaths for me. | 마스크를 쓴 채 천천히 깊게 숨 쉬세요 | 호흡
  - If those breaths still feel short, tell me right away. | 그렇게 쉬어도 답답하면 바로 말해 주세요 | 알림
검토 B가 본 옛 order:
  ko 숨이 답답한 환자 응대 순서 · why 호소를 받고 먼저 확인한 뒤 마스크를 대고, 호흡을 돕고 다시 알릴 방법을 알려요.
  - Thank you for telling me — I'm checking your breathing now. | 말해 줘서 고마워요, 숨을 확인할게요 | 사정
  - While I check, this mask will give you extra oxygen. | 확인하는 동안 마스크로 산소를 드려요 | 산소
  - With that mask on, take slow, deep breaths for me. | 마스크를 쓴 채 천천히 깊게 숨 쉬세요 | 호흡
  - If those breaths still feel short, tell me right away. | 그렇게 쉬어도 답답하면 바로 말해 주세요 | 알림

## 3. 회복 활력 감시 — seed 바뀜, 전부 실음
- persona: Brandon Lee (PACU RN / Male) · mood neutral · 성실하고 관찰력 좋음 · 할 일을 묻고 맞춰 움직인다 · role colleague
- tagline: She's settled in — how often do you want vitals on her?
- brief: 회복 중 환자의 활력징후를 지속적으로 감시하세요.
- goals: ['회복 중 활력징후를 감시한다', '변화를 조기에 파악한다']
- keyPhrases: ["Let's check her vitals every five minutes.", 'Her pressure and heart rate look stable.', "I'll flag any change right away."]
- 바뀐 seed 필드: tagline, persona.speakingStyle
  - 옛 persona: PACU RN / Male · neutral · 성실하고 관찰력 좋음 · 수치를 확인하며 말한다
  - 옛 tagline: Let's keep a close eye on her vitals every five minutes while she wakes up.

### 3.0 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Let's check her vitals every five minutes.
  ko: 5분마다 활력징후를 확인합시다.
  chunks: Let's check / her vitals / every five minutes / .
  goal: 1 · tag: 활력 주기 · icon: monitor
  why: 간격을 정해 말해야 팀이 같은 박자로 봐요. 5분은 막 도착했을 때의 예이고, 그 뒤는 기관 기준을 따라요.
  distractorsKo: ['활력징후를 재고 담요를 덮읍시다.', '활력징후를 재는 동안 팔을 펴 둡시다.']
  blank: vitals ← ['gowns', 'pillows', 'vitals', 'trays']
  decoy: her linens
    decoy@0: her linens her vitals every five minutes.
    decoy@1: Let's check her linens every five minutes.
    decoy@2: Let's check her vitals her linens.
검토 B가 본 옛 값:
  en: Let's check her vitals every five minutes.
  ko: 5분마다 활력징후를 확인합시다.
  chunks: Let's check / her vitals / every five minutes / .
  goal: 1 · tag: 활력 주기 · icon: monitor
  why: 간격을 정해 말해야 팀이 같은 박자로 봐요. 5분은 막 도착했을 때의 예이고, 그 뒤는 기관 기준을 따라요.
  distractorsKo: ['첫 활력징후를 기준으로 삼읍시다.', '활력징후를 재는 동안 팔을 펴 둡시다.']
  blank: vitals ← ['gowns', 'pillows', 'vitals', 'trays']
  decoy: her linens

### 3.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Her pressure and heart rate look stable.
  ko: 혈압과 심박수가 안정적으로 보여요.
  chunks: Her pressure / and heart rate / look stable / .
  goal: 1 · tag: 안정 보고 · icon: chartup
  why: "look stable"은 지금 본 수치를 말하는 것이라 단정하지 않는 보고예요.
  distractorsKo: ['혈압과 심박수가 조금 흔들려요.', '혈압과 심박수를 함께 화면에 띄웠어요.']
  blank: stable ← ['erratic', 'high', 'faint', 'stable']
  decoy: her gown
    decoy@0: her gown and heart rate look stable.
    decoy@1: Her pressure her gown look stable.
    decoy@2: Her pressure and heart rate her gown.

### 3.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll flag any change right away.
  ko: 변화가 있으면 바로 알릴게요.
  chunks: I'll flag / any change / right away / .
  goal: 2 · tag: 변화 알림 · icon: pager
  why: "flag"는 표시만 남기는 게 아니라 짚어서 알린다는 말이에요. "right away"로 모아 두지 않겠다고 약속해요.
  distractorsKo: ['변화에 대비해 알람을 켤게요.', '지금 수치를 바로 알릴게요.']
  blank: change ← ['change', 'diet', 'room', 'visitor']
  decoy: any label
    decoy@0: any label any change right away.
    decoy@1: I'll flag any label right away.
    decoy@2: I'll flag any change any label.

### 3.3 — B와 다른 필드: 없음
지금:
  en: We'll check her pressure again in five minutes.
  ko: 5분 후에 혈압을 다시 확인할게요.
  chunks: We'll check / her pressure / again / in five minutes / .
  goal: 1 · tag: 재측정 · icon: redo
  why: 언제 다시 잴지 말해 두면 그 사이에 누가 볼지 헷갈리지 않아요.
  distractorsKo: ['5분 전 혈압과 나란히 비교할게요.', '5분 후까지 커프를 팔에 둘게요.']
  blank: pressure ← ['gown', 'pressure', 'height', 'curtain']
  decoy: in this room
    decoy@0: in this room her pressure again in five minutes.
    decoy@1: We'll check in this room again in five minutes.
    decoy@2: We'll check her pressure in this room in five minutes.
    decoy@3: We'll check her pressure again in this room.

### 3.4 — B와 다른 필드: 없음
지금:
  en: I'll let you know the moment anything changes.
  ko: 무엇이든 바뀌는 순간 바로 알려 드릴게요.
  chunks: I'll let you know / the moment / anything changes / .
  goal: 2 · tag: 즉시 알림 · icon: speech
  why: "the moment"로 변화가 생기는 즉시 알린다고 분명히 해요.
  distractorsKo: ['무엇이든 궁금하시면 바로 알려 드릴게요.', '무엇이든 바뀌는 순간 알람이 울리게 할게요.']
  blank: changes ← ['melts', 'folds', 'dries', 'changes']
  decoy: the curtain
    decoy@0: the curtain the moment anything changes.
    decoy@1: I'll let you know the curtain anything changes.
    decoy@2: I'll let you know the moment the curtain.

### 뉘앙스 3·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-pressure
    cue: 방금 잰 혈압이 뚝 떨어졌고 계속 내려가요. 동료의 손이 당장 필요해요.
    scale:
    - Her pressure might be a little different.
    - Her pressure is a bit lower than the last reading.
    - Her pressure is dropping fast — I need you now.
    answerAt: 2
    why: 급한 정도에 맞춰 '얼마나 변했는지'와 '무엇이 필요한지'를 함께 말해요. 급할 때 에두르면 동료가 늦게 움직여요.
    example: Her pressure is dropping fast — I need you now.
    exKo: 혈압이 빠르게 떨어지고 있어요 — 지금 도와주세요.

### 뉘앙스 3·1 context — B와 같음
지금:
    kind: context
    words:
    - w-stable
    word: stable
    ko: 안정된
    scenes:
    - who: 동료 간호사에게
      icon: speech
      en: Her vitals have been stable since she arrived.
      ok: true
    - who: 차트 기록
      icon: pencil
      en: Hemodynamically stable on reassessment.
      ok: true
    - who: 보호자에게
      icon: me
      en: She is hemodynamically stable.
      ok: false
      fix: Her blood pressure and heart rate are steady right now. We're still watching her closely.
    why: hemodynamically stable은 의료진끼리의 말이에요. 가족에게는 무엇이 안정적인지 풀어 말해요.

### 뉘앙스 3·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-change
    who: 동료에게 · 보고 약속
    icon: speech
    before:
    - 'I''ll '
    - tell you at some point
    - ' if anything changes.'
    options:
    - let you know right away
    - tell you at some point
    - mention it at shift change
    answer: let you know right away
    notes:
      let you know right away: 변화를 미루지 않고 알리겠다는 말이라 동료가 믿고 맡길 수 있어요.
      tell you at some point: 언제 알릴지 흐려요.
      mention it at shift change: 교대 때까지 미루겠다는 말이 돼요.
    ko: 바뀌는 게 있으면 바로 알려 드릴게요.
    why: 활력 변화는 본 때 바로 알리는 말로 약속해요.

### order 3 — B와 같음
지금:
  ko 5분 활력 감시 순서 · why 간격을 먼저 맞추고, 첫 수치를 기준 삼아 이후 값을 비교해 바로 알려요.
  - Every five minutes for now — I'll set the monitor to that. | 우선 5분마다요, 모니터를 그렇게 맞출게요 | 설정
  - Its first cycle shows a stable pressure and heart rate. | 첫 측정은 혈압과 심박수가 안정적이에요 | 보고
  - I'll compare each later reading with that first one. | 이후 값은 그 첫 값과 비교할게요 | 비교
  - If any of those differ from it, I'll tell you right away. | 그중 다른 게 있으면 바로 말할게요 | 알림

## 4. 통증·오심 초기 사정
- persona: Emma Wallace (43y / Female) · mood pain · 통증과 오심에 힘들어함 · 힘겹게 호소한다 · role patient
- tagline: I'm hurting a lot and I feel really nauseous — I might be sick.
- brief: 회복 초기 환자의 통증과 오심을 사정하세요.
- goals: ['통증과 오심을 사정한다', '초기 증상을 신속히 중재한다']
- keyPhrases: ['On a scale of zero to ten, how bad is your pain?', 'I can give you something for the nausea right now.', "Let me know if it gets worse and I'll help."]

### 4.1 (keyPhrase) — B와 다른 필드: decoy
지금:
  en: I can give you something for the nausea right now.
  ko: 메스꺼움에 지금 바로 약을 드릴 수 있어요.
  chunks: I can give you / something / for the nausea / right now / .
  goal: 1 · tag: 오심 처치 · icon: pill
  why: 오심 약이 이미 처방돼 있을 때 하는 말이에요. 처방과 앞서 준 약을 먼저 확인해요.
  distractorsKo: ['메스꺼움이 언제부터인지 여쭤볼게요.', '메스꺼움 때문에 입에 침이 고일 수 있어요.']
  blank: nausea ← ['mattress', 'nausea', 'hallway', 'paperwork']
  decoy: for the lighthouse
    decoy@0: for the lighthouse something for the nausea right now.
    decoy@1: I can give you for the lighthouse for the nausea right now.
    decoy@2: I can give you something for the lighthouse right now.
    decoy@3: I can give you something for the nausea for the lighthouse.
검토 B가 본 옛 값:
  en: I can give you something for the nausea right now.
  ko: 메스꺼움에 지금 바로 약을 드릴 수 있어요.
  chunks: I can give you / something / for the nausea / right now / .
  goal: 1 · tag: 오심 처치 · icon: pill
  why: 오심 약이 이미 처방돼 있을 때 하는 말이에요. 처방과 앞서 준 약을 먼저 확인해요.
  distractorsKo: ['메스꺼움이 언제부터인지 여쭤볼게요.', '메스꺼움 때문에 입에 침이 고일 수 있어요.']
  blank: nausea ← ['mattress', 'nausea', 'hallway', 'paperwork']
  decoy: for the dry lips

### 4.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Let me know if it gets worse and I'll help.
  ko: 더 심해지면 알려 주세요, 도와드릴게요.
  chunks: Let me know / if it gets worse / and / I'll help / .
  goal: 2 · tag: 악화 알림 · icon: pager
  why: "and I'll help"를 덧붙이면 말해도 도움을 받는다는 걸 알아 말하기 쉬워져요.
  distractorsKo: ['추워지면 알려 주세요, 도와드릴게요.', '움직이고 싶으면 알려 주세요, 도와드릴게요.']
  blank: worse ← ['quiet', 'bright', 'early', 'worse']
  decoy: the pillowcase
    decoy@0: the pillowcase if it gets worse and I'll help.
    decoy@1: Let me know the pillowcase and I'll help.
    decoy@2: Let me know if it gets worse the pillowcase I'll help.
    decoy@3: Let me know if it gets worse and the pillowcase.
검토 B가 본 옛 값:
  en: Let me know if it gets worse and I'll help.
  ko: 더 심해지면 알려 주세요, 도와드릴게요.
  chunks: Let me / know if it / gets worse / and I'll help / .
  goal: 2 · tag: 악화 알림 · icon: pager
  why: "and I'll help"를 덧붙이면 말해도 도움을 받는다는 걸 알아 말하기 쉬워져요.
  distractorsKo: ['추워지면 알려 주세요, 도와드릴게요.', '움직이고 싶으면 알려 주세요, 도와드릴게요.']
  blank: worse ← ['quiet', 'bright', 'early', 'worse']
  decoy: feels warm

### 4.4 — B와 다른 필드: decoy
지금:
  en: I'll get you medicine for the nausea now.
  ko: 메스꺼움에 지금 약을 갖다 드릴게요.
  chunks: I'll get you / medicine / for the nausea / now / .
  goal: 2 · tag: 약 전달 · icon: run
  why: 약은 오더를 확인한 뒤 가져오는 일이에요. 무엇을 언제 할지 말해 두면 환자가 기다릴 수 있어요.
  distractorsKo: ['메스꺼움 약 처방을 확인할게요.', '메스꺼우니 지금 고개를 돌려 드릴게요.']
  blank: medicine ← ['medicine', 'pillows', 'staples', 'slippers']
  decoy: for the doorway
    decoy@0: for the doorway medicine for the nausea now.
    decoy@1: I'll get you for the doorway for the nausea now.
    decoy@2: I'll get you medicine for the doorway now.
    decoy@3: I'll get you medicine for the nausea for the doorway.
검토 B가 본 옛 값:
  en: I'll get you medicine for the nausea now.
  ko: 메스꺼움에 지금 약을 갖다 드릴게요.
  chunks: I'll get you / medicine / for the nausea / now / .
  goal: 2 · tag: 약 전달 · icon: run
  why: 약은 오더를 확인한 뒤 가져오는 일이에요. 무엇을 언제 할지 말해 두면 환자가 기다릴 수 있어요.
  distractorsKo: ['메스꺼움 약 처방을 확인할게요.', '메스꺼우니 지금 고개를 돌려 드릴게요.']
  blank: medicine ← ['medicine', 'pillows', 'staples', 'slippers']
  decoy: for the dry mouth

## 5. 지남력 확인
- persona: Arthur Payne (74y / Male) · mood worried · 혼란스럽고 방향감을 잃음 · 두서없이 묻는다 · role patient
- tagline: Wait... is the surgery over? What day is it?
- brief: 회복 중 환자의 지남력을 확인하고 안심시키세요.
- goals: ['환자의 지남력을 확인한다', '재지남을 도우며 안심시킨다']
- keyPhrases: ['Your surgery is all done and it went well.', "You're in the recovery room — it's Thursday afternoon.", "It's normal to feel foggy as the anesthesia wears off."]

### 5.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Your surgery is all done and it went well.
  ko: 수술은 다 끝났고 잘 되었어요.
  chunks: Your surgery / is all done / and / it went well / .
  goal: 1 · tag: 수술 종료 · icon: check
  why: "all done"을 먼저 말하면 끝났는지부터 궁금한 환자에게 바로 답이 돼요. "went well"은 인계에서 들은 대로 말해요.
  distractorsKo: ['수술 부위는 이따 볼게요.', '수술 뒤라 여기서 지켜봐요.']
  blank: surgery ← ['blanket', 'surgery', 'pillow', 'bedrail']
  decoy: is on the tray
    decoy@0: is on the tray is all done and it went well.
    decoy@1: Your surgery is on the tray and it went well.
    decoy@2: Your surgery is all done is on the tray it went well.
    decoy@3: Your surgery is all done and is on the tray.
검토 B가 본 옛 값:
  en: Your surgery is all done and it went well.
  ko: 수술은 다 끝났고 잘 되었어요.
  chunks: Your surgery / is all done / and it / went well / .
  goal: 1 · tag: 수술 종료 · icon: check
  why: "all done"을 먼저 말하면 끝났는지부터 궁금한 환자에게 바로 답이 돼요. "went well"은 인계에서 들은 대로 말해요.
  distractorsKo: ['수술 부위는 이따 볼게요.', '수술 뒤라 여기서 지켜봐요.']
  blank: surgery ← ['blanket', 'surgery', 'pillow', 'bedrail']
  decoy: is on the tray

### 5.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: You're in the recovery room — it's Thursday afternoon.
  ko: 회복실에 계시고, 지금은 목요일 오후예요.
  chunks: You're in / the recovery room / — it's Thursday afternoon / .
  goal: 1 · tag: 장소·시간 · icon: calendar
  why: 장소와 요일을 함께 말하면 흐릿한 시간 감각을 잡아 줘요. 요일과 시간은 그날에 맞춰 바꿔 말해요.
  distractorsKo: ['지금 계신 곳은 이따 다시 여쭤볼게요.', '회복실에 계시고, 침대 옆에 제가 있어요.']
  blank: afternoon ← ['stretcher', 'afternoon', 'monitor', 'wristband']
  decoy: a clean gown
    decoy@0: a clean gown the recovery room — it's Thursday afternoon.
    decoy@1: You're in a clean gown — it's Thursday afternoon.
    decoy@2: You're in the recovery room a clean gown.
검토 B가 본 옛 값:
  en: You're in the recovery room — it's Thursday afternoon.
  ko: 회복실에 계시고, 지금은 목요일 오후예요.
  chunks: You're in / the recovery room / — it's Thursday / afternoon / .
  goal: 1 · tag: 장소·시간 · icon: calendar
  why: 장소와 요일을 함께 말하면 흐릿한 시간 감각을 잡아 줘요. 요일과 시간은 그날에 맞춰 바꿔 말해요.
  distractorsKo: ['지금 계신 곳은 이따 다시 여쭤볼게요.', '회복실에 계시고, 침대 옆에 제가 있어요.']
  blank: afternoon ← ['stretcher', 'afternoon', 'monitor', 'wristband']
  decoy: a clean gown

### order 5 — B와 다름
지금:
  ko 혼란스러운 환자 재지남 순서 · why 물은 것에 먼저 답하고, 장소와 상태를 알려 안심시킨 뒤 언제든 다시 묻도록 해요.
  - Yes, your surgery is done, and it's Thursday afternoon. | 네, 수술은 끝났고 목요일 오후예요 | 답
  - You're waking up in the recovery room after that surgery. | 그 수술 뒤 회복실에서 깨어나고 계세요 | 장소
  - As your anesthesia wears off there, feeling foggy can be normal. | 거기서 마취가 풀리는 동안 몽롱할 수 있어요 | 설명
  - So whenever that foggy feeling makes you forget where you are, just ask me. | 그러니 그렇게 몽롱해서 어디인지 헷갈리면 언제든 물어보세요 | 약속
검토 B가 본 옛 order:
  ko 혼란스러운 환자 재지남 순서 · why 물은 것에 먼저 답하고, 장소와 상태를 알려 안심시킨 뒤 언제든 다시 묻도록 해요.
  - Yes, your surgery is done, and it's Thursday afternoon. | 네, 수술은 끝났고 목요일 오후예요 | 답
  - You're waking up in the recovery room after that surgery. | 그 수술 뒤 회복실에서 깨어나고 계세요 | 장소
  - As your anesthesia wears off there, feeling foggy can be normal. | 거기서 마취가 풀리는 동안 몽롱할 수 있어요 | 설명
  - So whenever you lose track of where you are, just ask me. | 그러니 어디인지 헷갈리면 언제든 물어보세요 | 약속

## 6. 호흡 억제 감시 — seed 바뀜, 전부 실음
- persona: Chris Doyle (PACU RN / Male) · mood neutral · 협조적이고 차분함 · 한 일을 알리고 상태를 묻는다 · role colleague
- tagline: That last dose of pain medicine really helped — how's he looking now?
- brief: 회복 중 호흡 억제를 감시하고 조기에 중재하세요.
- goals: ['호흡 억제를 조기에 감시한다', '신속히 중재하고 팀에 알린다']
- keyPhrases: ['His respiratory rate is dropping — now eight.', "Let's stimulate him and encourage deep breaths.", "I'll have naloxone ready in case it worsens."]
- 바뀐 seed 필드: tagline, persona.personality, persona.speakingStyle, persona.mood, keyPhrases
  - 옛 persona: PACU RN / Male · worried · 위험 감지에 민감 · 관찰을 즉시 공유한다
  - 옛 tagline: His respiratory rate's down to eight and shallow — I think the opioids are depressing his breathing.
  - 옛 keyPhrases: ['His respiratory rate is dropping — now eight.', "Let's stimulate him and encourage deep breaths.", "I'll have naloxone ready if it worsens."]

### 6.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: His respiratory rate is dropping — now eight.
  ko: 호흡수가 떨어지고 있어요 — 지금 분당 8회예요.
  chunks: His respiratory rate / is dropping / — now eight / .
  goal: 1 · tag: 호흡수 보고 · icon: siren
  why: 수치와 방향("dropping")을 함께 말해야 급한 정도가 전해져요.
  distractorsKo: ['마약성 진통제는 숨을 느리게 만들어요.', '호흡수가 떨어지고 있어요 — 불러도 잘 안 깨요.']
  blank: rate ← ['history', 'rate', 'therapist', 'mask']
  decoy: — now louder
    decoy@0: — now louder is dropping — now eight.
    decoy@1: His respiratory rate — now louder — now eight.
    decoy@2: His respiratory rate is dropping — now louder.

### 6.1 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Let's stimulate him and encourage deep breaths.
  ko: 자극을 주고 깊게 숨쉬도록 격려합시다.
  chunks: Let's stimulate him / and encourage / deep breaths / .
  goal: 2 · tag: 자극·심호흡 · icon: speech
  why: "Let's"로 동료와 함께 바로 움직이자고 제안해요.
  distractorsKo: ['깊게 숨쉬도록 격려하고 횟수를 셉시다.', '자극을 주는 동안 턱도 살짝 받쳐 줍시다.']
  blank: stimulate ← ['stimulate', 'weigh', 'bathe', 'photograph']
  decoy: and borrow
    decoy@0: and borrow and encourage deep breaths.
    decoy@1: Let's stimulate him and borrow deep breaths.
    decoy@2: Let's stimulate him and encourage and borrow.
검토 B가 본 옛 값:
  en: Let's stimulate him and encourage deep breaths.
  ko: 자극을 주고 깊게 숨쉬도록 격려합시다.
  chunks: Let's stimulate him / and encourage / deep breaths / .
  goal: 2 · tag: 자극·심호흡 · icon: speech
  why: "Let's"로 동료와 함께 바로 움직이자고 제안해요.
  distractorsKo: ['깊게 숨쉬면 잘했다고 말해 줍시다.', '자극을 주는 동안 턱도 살짝 받쳐 줍시다.']
  blank: stimulate ← ['stimulate', 'weigh', 'bathe', 'photograph']
  decoy: and borrow

### 6.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: I'll have naloxone ready in case it worsens.
  ko: 악화될 수 있으니 날록손을 준비해 둘게요.
  chunks: I'll have naloxone / ready / in case it worsens / .
  goal: 2 · tag: 길항제 대기 · icon: pill
  why: "in case"는 나빠지기 전에 갖춰 둔다는 말이에요. 쓸지와 용량은 오더나 프로토콜을 따르고, 마취과는 지금 불러요.
  distractorsKo: ['날록손을 준비하고 진통제 맞은 시각도 볼게요.', '악화될 수 있으니 백마스크를 곁에 둘게요.']
  blank: worsens ← ['scrubs', 'unlocks', 'worsens', 'sterilizes']
  decoy: in case it snows
    decoy@0: in case it snows ready in case it worsens.
    decoy@1: I'll have naloxone in case it snows in case it worsens.
    decoy@2: I'll have naloxone ready in case it snows.
검토 B가 본 옛 값:
  en: I'll have naloxone ready if it worsens.
  ko: 악화되면 대비해 날록손을 준비해 둘게요.
  chunks: I'll have naloxone / ready / if it worsens / .
  goal: 2 · tag: 길항제 대기 · icon: pill
  why: 날록손을 쓸지와 용량은 의사의 결정이에요. 호흡이 억제되면 도움 요청을 미루지 않아요.
  distractorsKo: ['날록손은 마약성 진통제의 작용을 되돌려요.', '날록손의 효과는 그리 오래 가지 않아요.']
  blank: worsens ← ['improves', 'settles', 'worsens', 'resolves']
  decoy: if he talks

### 6.3 — B와 다른 필드: 없음
지금:
  en: Let's open his airway and reassess his breathing.
  ko: 기도를 열어 주고 호흡을 다시 사정합시다.
  chunks: Let's open / his airway / and reassess / his breathing / .
  goal: 1 · tag: 기도·재사정 · icon: redo
  why: 느린 숨은 기다려 보지 않고 기도부터 열어 준 뒤 바로 다시 봐요.
  distractorsKo: ['기도를 열어 주면서 이름도 크게 부릅시다.', '호흡을 다시 사정하고 수치를 말합시다.']
  blank: reassess ← ['reassess', 'reorder', 'repeat', 'reserve']
  decoy: his slippers
    decoy@0: his slippers his airway and reassess his breathing.
    decoy@1: Let's open his slippers and reassess his breathing.
    decoy@2: Let's open his airway his slippers his breathing.
    decoy@3: Let's open his airway and reassess his slippers.

### 6.4 — B와 다른 필드: 없음
지금:
  en: Call anesthesia now — his rate is down to eight.
  ko: 지금 마취과를 불러 주세요 — 호흡수가 분당 8회까지 떨어졌어요.
  chunks: Call anesthesia / now / — his rate / is down to eight / .
  goal: 2 · tag: 즉시 호출 · icon: pager
  why: 이미 낮은 호흡수는 더 떨어지기를 기다리지 않고 지금 불러요. 부르는 까닭을 한마디로 붙여요.
  distractorsKo: ['지금 마취과를 불러 주세요 — 산소포화도도 같이 내려가요.', '지금 마취과를 불러 주세요 — 호흡이 얕고 자주 끊겨요.']
  blank: rate ← ['rate', 'age', 'bed', 'shoe']
  decoy: — his blanket
    decoy@0: — his blanket now — his rate is down to eight.
    decoy@1: Call anesthesia — his blanket — his rate is down to eight.
    decoy@2: Call anesthesia now — his blanket is down to eight.
    decoy@3: Call anesthesia now — his rate — his blanket.

### 뉘앙스 6·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-breathe
    cue: 숨이 느리고 얕아졌지만 아직 스스로 쉬고 있어요. 곁의 동료에게 함께 보자고 해요.
    scale:
    - His breathing seems a bit quiet, maybe.
    - His breathing is slow and shallow — look at him.
    - He's not breathing — bag him, call a code!
    answerAt: 1
    why: 본 것(느림·얕음)을 말하고 봐 달라고 해야 상황에 맞아요. 첫 말은 흐리고, 마지막은 숨이 멎었을 때의 말이에요.
    example: His breathing is slow and shallow — look at him.
    exKo: 숨이 느리고 얕아요 — 좀 보세요.

### 뉘앙스 6·1 context — B와 같음
지금:
    kind: context
    words:
    - w-respiratory
    word: respiratory
    ko: 호흡의
    scenes:
    - who: 보호자에게
      icon: me
      en: He has opioid-induced respiratory depression.
      ok: false
      fix: His breathing has slowed down. We're waking him up, watching closely, and calling the anesthesia team.
    - who: 동료 간호사에게
      icon: speech
      en: His respiratory rate has slowed since arrival.
      ok: true
    - who: 차트 기록
      icon: pencil
      en: Respiratory rate decreasing; pt stimulated.
      ok: true
    why: respiratory depression은 가족에게 '우울증'처럼 들리거나 뜻이 안 닿을 수 있어요. 숨이 느려졌다고 말하고 무엇을 하는지 알려요.

### 뉘앙스 6·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-breathe
    who: 마취과에 전화 · 상태 보고
    icon: speech
    before:
    - 'His breathing is slow — '
    - maybe swing by later
    - '?'
    options:
    - can you come now
    - maybe swing by later
    - do you want a note
    answer: can you come now
    notes:
      can you come now: 급한 정도와 필요한 것이 분명해요.
      maybe swing by later: 급한 일이 아닌 것처럼 들려요.
      do you want a note: 직접 와서 보라는 요청이 빠져요.
    ko: 환자 호흡이 느려요 — 지금 와 주실 수 있어요?
    why: 호흡이 느려졌을 때는 와 달라는 요청을 분명하게 말해요.

### order 6 — B와 같음
지금:
  ko 호흡 억제 대응 순서 · why 도움을 먼저 부르고, 자극해 숨을 쉬게 하고, 기도를 열고, 계속 세어 알려요.
  - His breathing is slow and shallow — I'm calling anesthesia right now. | 숨이 느리고 얕아요, 지금 마취과를 부를게요 | 호출
  - While they're coming, let's stimulate him and coach deep breaths. | 오시는 동안 깨우고 깊은 숨을 유도해요 | 자극
  - As we coach those breaths, I'll hold a chin lift. | 호흡을 유도하며 제가 턱을 들게요 | 기도
  - With that airway held, I'll keep counting his rate aloud. | 기도를 잡은 채 호흡수를 계속 셀게요 | 감시

## 7. 잔류 근이완 감시 — seed 바뀜, 전부 실음
- persona: Alicia Green (PACU RN / Female) · mood worried · 세심하고 신중 · 확인한 결과를 묻고 받아 적는다 · role colleague
- tagline: I'm about to chart on her — did you get to check her strength?
- brief: 회복 중 잔류 근이완 여부를 감시하고 보고하세요.
- goals: ['잔류 근이완을 감시한다', '근력을 사정하고 마취팀에 보고한다']
- keyPhrases: ['Her grip strength is weak and head lift is poor.', 'This may be residual neuromuscular blockade.', "Let's notify anesthesia and monitor her closely."]
- 바뀐 seed 필드: tagline, persona.speakingStyle
  - 옛 persona: PACU RN / Female · worried · 세심하고 신중 · 소견을 명확히 말한다
  - 옛 tagline: Her grip's weak and she can't lift her head — I'm worried about residual neuromuscular blockade.

### 7.0 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Her grip strength is weak and head lift is poor.
  ko: 쥐는 힘이 약하고 머리 들기도 좋지 않아요.
  chunks: Her grip strength / is weak / and head lift / is poor / .
  goal: 2 · tag: 근력 보고 · icon: stetho
  why: 쥐는 힘과 머리 들기를 나란히 말해야 근력 소견이 한 번에 전해져요.
  distractorsKo: ['쥐는 힘이 약하고 물건도 겹쳐 보인대요.', '머리 들기가 좋지 않고 침도 잘 못 삼켜요.']
  blank: weak ← ['weak', 'sore', 'cold', 'sweaty']
  decoy: and bed number
    decoy@0: and bed number is weak and head lift is poor.
    decoy@1: Her grip strength and bed number and head lift is poor.
    decoy@2: Her grip strength is weak and bed number is poor.
    decoy@3: Her grip strength is weak and head lift and bed number.
검토 B가 본 옛 값:
  en: Her grip strength is weak and head lift is poor.
  ko: 쥐는 힘이 약하고 머리 들기도 좋지 않아요.
  chunks: Her grip strength / is weak / and head lift / is poor / .
  goal: 2 · tag: 근력 보고 · icon: stetho
  why: 쥐는 힘과 머리 들기를 나란히 말해야 근력 소견이 한 번에 전해져요.
  distractorsKo: ['쥐는 힘이 약하고 눈도 겹쳐 보인대요.', '머리 들기가 좋지 않고 침도 잘 못 삼켜요.']
  blank: weak ← ['weak', 'sore', 'cold', 'sweaty']
  decoy: and bed number

### 7.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: This may be residual neuromuscular blockade.
  ko: 잔류 신경근 차단일 수 있어요.
  chunks: This / may be / residual neuromuscular blockade / .
  goal: 1 · tag: 가능성 제시 · icon: bulb
  why: "may be"는 진단을 단정하지 않고 가능성을 전하는 말이에요. 확인과 처치는 마취과가 정해요.
  distractorsKo: ['신경근 차단인지 검사해요.', '숨 쉬는 근육도 약할 수 있어요.']
  blank: residual ← ['portable', 'complete', 'residual', 'local']
  decoy: a billing code
    decoy@0: a billing code may be residual neuromuscular blockade.
    decoy@1: This a billing code residual neuromuscular blockade.
    decoy@2: This may be a billing code.
검토 B가 본 옛 값:
  en: This may be residual neuromuscular blockade.
  ko: 잔류 신경근 차단일 수 있어요.
  chunks: This may be / residual neuromuscular / blockade / .
  goal: 1 · tag: 가능성 제시 · icon: bulb
  why: "may be"는 진단을 단정하지 않고 가능성을 전하는 말이에요. 확인과 처치는 마취과가 정해요.
  distractorsKo: ['신경근 차단인지 검사해요.', '숨 쉬는 근육도 약할 수 있어요.']
  blank: residual ← ['portable', 'complete', 'residual', 'local']
  decoy: a billing code

### 7.2 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Let's notify anesthesia and monitor her closely.
  ko: 마취과에 알리고 면밀히 관찰합시다.
  chunks: Let's notify anesthesia / and monitor her / closely / .
  goal: 2 · tag: 마취과 알림 · icon: pager
  why: 알리는 일과 지켜보는 일을 함께 말해, 부르는 사이에도 환자 곁이 비지 않게 해요.
  distractorsKo: ['난간을 올리고 면밀히 관찰합시다.', '마취과에 알리고 환자도 안심시킵시다.']
  blank: monitor ← ['weigh', 'bathe', 'monitor', 'label']
  decoy: and update her
    decoy@0: and update her and monitor her closely.
    decoy@1: Let's notify anesthesia and update her closely.
    decoy@2: Let's notify anesthesia and monitor her and update her.
검토 B가 본 옛 값:
  en: Let's notify anesthesia and monitor her closely.
  ko: 마취과에 알리고 면밀히 관찰합시다.
  chunks: Let's notify anesthesia / and monitor her / closely / .
  goal: 2 · tag: 마취과 알림 · icon: pager
  why: 알리는 일과 지켜보는 일을 함께 말해, 부르는 사이에도 환자 곁이 비지 않게 해요.
  distractorsKo: ['마취과가 올 때까지 호흡을 살핍시다.', '마취과에 알리고 환자도 안심시킵시다.']
  blank: monitor ← ['weigh', 'bathe', 'monitor', 'label']
  decoy: and update her

### 7.3 — B와 다른 필드: distractorsKo
지금:
  en: I asked her to squeeze my hand and lift her head.
  ko: 제 손을 쥐고 머리를 들어 보시라고 했어요.
  chunks: I asked her / to squeeze my hand / and lift / her head / .
  goal: 1 · tag: 근력 검사 · icon: handshake2
  why: 무엇을 해 보게 했는지 말하면, 기록하는 동료가 근력을 어떻게 확인했는지 바로 알아요.
  distractorsKo: ['머리를 들어 보시라고 하고 시간을 쟀어요.', '손을 쥐어 보시라고 하고 통증도 물었어요.']
  blank: head ← ['head', 'clipboard', 'badge', 'tray']
  decoy: with the stapler
    decoy@0: with the stapler to squeeze my hand and lift her head.
    decoy@1: I asked her with the stapler and lift her head.
    decoy@2: I asked her to squeeze my hand with the stapler her head.
    decoy@3: I asked her to squeeze my hand and lift with the stapler.
검토 B가 본 옛 값:
  en: I asked her to squeeze my hand and lift her head.
  ko: 제 손을 쥐고 머리를 들어 보시라고 했어요.
  chunks: I asked her / to squeeze my hand / and lift / her head / .
  goal: 1 · tag: 근력 검사 · icon: handshake2
  why: 무엇을 해 보게 했는지 말하면, 기록하는 동료가 근력을 어떻게 확인했는지 바로 알아요.
  distractorsKo: ['제 손을 쥐고 머리를 드는 동안 시간도 쟀어요.', '손을 쥐어 보시라고 하고 통증도 물었어요.']
  blank: head ← ['head', 'clipboard', 'badge', 'tray']
  decoy: with the stapler

### 7.4 — B와 다른 필드: distractorsKo
지금:
  en: I'll keep monitoring her strength until it returns.
  ko: 힘이 돌아올 때까지 계속 관찰할게요.
  chunks: I'll keep monitoring / her strength / until it returns / .
  goal: 1 · tag: 지속 관찰 · icon: magnify
  why: "until it returns"로 언제까지 볼지 정해 두면 감시가 끊기지 않아요.
  distractorsKo: ['퇴실하실 때까지 계속 관찰할게요.', '머리를 받쳐 드리고 계속 관찰할게요.']
  blank: strength ← ['stretcher', 'curtain', 'locker', 'strength']
  decoy: with a clean tray
    decoy@0: with a clean tray her strength until it returns.
    decoy@1: I'll keep monitoring with a clean tray until it returns.
    decoy@2: I'll keep monitoring her strength with a clean tray.
검토 B가 본 옛 값:
  en: I'll keep monitoring her strength until it returns.
  ko: 힘이 돌아올 때까지 계속 관찰할게요.
  chunks: I'll keep monitoring / her strength / until it returns / .
  goal: 1 · tag: 지속 관찰 · icon: magnify
  why: "until it returns"로 언제까지 볼지 정해 두면 감시가 끊기지 않아요.
  distractorsKo: ['힘이 돌아올 때까지 침대에 계시게 할게요.', '힘이 돌아올 때까지 보온을 해 둘게요.']
  blank: strength ← ['stretcher', 'curtain', 'locker', 'strength']
  decoy: with a clean tray

### 뉘앙스 7·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-grip
    - w-lift
    cue: 지시에 따라 손을 쥐려 하지만 힘이 거의 안 들어가고 베개에서 머리를 못 뗍니다.
    scale:
    - Her grip is strong and her head stays up.
    - Her grip is a little weaker than before.
    - Her grip is barely there and she can't lift her head.
    answerAt: 2
    why: 본 것을 정도에 맞게 말해요. 쥐는 힘과 머리 들기를 함께 말하면 근력 상태가 분명해져요.
    example: Her grip is barely there and she can't lift her head.
    exKo: 손에 힘이 거의 없고 머리를 못 들어요.

### 뉘앙스 7·1 context — B와 같음
지금:
    kind: context
    words:
    - w-weak
    word: weak
    ko: 약한
    scenes:
    - who: 환자에게
      icon: me
      en: Your hand still feels weak. Squeeze as hard as you can.
      ok: true
    - who: 환자에게
      icon: me
      en: You're weak due to residual neuromuscular blockade.
      ok: false
      fix: Your muscles are still weak. We're watching you, and I'm letting the anesthesia team know.
    - who: 동료 간호사에게
      icon: speech
      en: Her grip feels weaker on this check.
      ok: true
    why: 덜 깬 채 힘이 안 들어가는 환자에게 전문어로 원인을 말하면 겁만 커져요. 확인 전 원인을 단정하지 말고 지켜보고 알린다고 말해요.

### 뉘앙스 7·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-lift
    who: 동료에게 · 걱정 전하기
    icon: speech
    before:
    - 'She can''t lift her head. '
    - It's probably nothing
    - .
    options:
    - It's probably nothing
    - I'm worried the block hasn't worn off
    - She just wants to sleep
    answer: I'm worried the block hasn't worn off
    notes:
      It's probably nothing: 근거 없이 안심해서 확인이 늦어져요.
      I'm worried the block hasn't worn off: 본 것 다음에 걱정을 I'm worried로 이어 원인을 단정하지 않아요.
      She just wants to sleep: 힘 빠짐을 잠 탓으로 돌려요.
    ko: 머리를 못 들어요. 근이완이 덜 풀렸을까 걱정돼요.
    why: 원인은 단정하지 않고 걱정으로 전해요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-blockade
    who: 동료에게 · 걱정 전하기
    icon: speech
    before:
    - 'She can''t lift her head. '
    - It's probably nothing
    - .
    options:
    - It's probably nothing
    - I'm worried the block hasn't worn off
    - She just wants to sleep
    answer: I'm worried the block hasn't worn off
    notes:
      It's probably nothing: 근거 없이 안심해서 확인이 늦어져요.
      I'm worried the block hasn't worn off: 본 것 다음에 걱정을 I'm worried로 이어 원인을 단정하지 않아요.
      She just wants to sleep: 힘 빠짐을 잠 탓으로 돌려요.
    ko: 머리를 못 들어요. 근이완이 덜 풀렸을까 걱정돼요.
    why: 원인은 단정하지 않고 걱정으로 전해요.

### order 7 — B와 같음
지금:
  ko 잔류 근이완 보고 순서 · why 물은 것에 답하며 바로 알리고, 호흡을 본 뒤 힘이 돌아오는지 이어서 지켜봐요.
  - Yes, and it's weak — I'm notifying anesthesia right now. | 네, 힘이 약해요, 지금 마취과에 알릴게요 | 알림
  - While they're on the way, I'll check her breathing and saturation. | 오는 동안 호흡과 산소포화도를 볼게요 | 사정
  - With those checked, I'll test her grip and head lift again. | 그 확인 뒤 악력과 머리 들기를 다시 볼게요 | 재검
  - I'll report all of that to anesthesia when they arrive. | 오시면 그 모두를 전할게요 | 보고

## 8. shivering 대응 — seed 바뀜, 전부 실음
- persona: Diane Cooper (53y / Female) · mood pain · 추위와 떨림에 힘들어함 · 떨며 호소한다 · role patient
- tagline: I'm freezing — I can't stop shaking, it's awful.
- brief: 회복 중 shivering을 보이는 환자를 가온하고 중재하세요.
- goals: ['shivering을 가온으로 완화한다', '환자를 안심시키며 중재한다']
- keyPhrases: ["I'm bringing you warm blankets right now.", 'The shivering is common as you wake up.', 'I can ask the doctor about medication to help it settle.']
- 바뀐 seed 필드: keyPhrases
  - 옛 persona: 53y / Female · pain · 추위와 떨림에 힘들어함 · 떨며 호소한다
  - 옛 keyPhrases: ["I'm bringing you warm blankets right now.", 'The shivering is common as you wake up.', 'I can give you medication to help it settle.']

### 8.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm bringing you warm blankets right now.
  ko: 지금 바로 따뜻한 담요를 갖다 드릴게요.
  chunks: I'm bringing you / warm blankets / right now / .
  goal: 1 · tag: 가온 제공 · icon: fire
  why: "right now"로 바로 움직인다고 알리면 추위를 참는 시간이 덜 길게 느껴져요.
  distractorsKo: ['담요가 식으면 따뜻한 것으로 바꿔 드릴게요.', '지금 젖은 시트를 걷어 드릴게요.']
  blank: blankets ← ['clipboards', 'blankets', 'monitors', 'labels']
  decoy: extra towels
    decoy@0: extra towels warm blankets right now.
    decoy@1: I'm bringing you extra towels right now.
    decoy@2: I'm bringing you warm blankets extra towels.

### 8.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: The shivering is common as you wake up.
  ko: 깨어나면서 떨리는 건 흔한 일이에요.
  chunks: The shivering / is common / as you wake up / .
  goal: 2 · tag: 떨림 설명 · icon: bulb
  why: 흔한 일이라고 말해 주되 체온은 따로 확인해야 해요.
  distractorsKo: ['떨림은 열을 내려는 반응이에요.', '깨어나면서 목이 칼칼한 건 흔한 일이에요.']
  blank: common ← ['common', 'portable', 'sterile', 'labeled']
  decoy: as you fax it
    decoy@0: as you fax it is common as you wake up.
    decoy@1: The shivering as you fax it as you wake up.
    decoy@2: The shivering is common as you fax it.
검토 B가 본 옛 값:
  en: The shivering is common as you wake up.
  ko: 깨어나면서 떨리는 건 흔한 일이에요.
  chunks: The shivering / is common / as you / wake up / .
  goal: 2 · tag: 떨림 설명 · icon: bulb
  why: 흔한 일이라고 말해 주되 체온은 따로 확인해야 해요.
  distractorsKo: ['떨림은 열을 내려는 반응이에요.', '깨어나면서 목이 칼칼한 건 흔한 일이에요.']
  blank: common ← ['common', 'portable', 'sterile', 'labeled']
  decoy: as you sit up

### 8.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: I can ask the doctor about medication to help it settle.
  ko: 가라앉게 도와줄 약이 있는지 의사 선생님께 여쭤볼게요.
  chunks: I can ask / the doctor / about medication / to help it settle / .
  goal: 1 · tag: 약 문의 · icon: pill
  why: 떨림에 약을 쓸지는 오더를 따르는 일이라, 환자에게는 여쭤보겠다고 말해요. 몸을 데우고 체온을 재는 일이 먼저예요.
  distractorsKo: ['떨림이 언제쯤 멎을지 의사 선생님께 여쭤볼게요.', '가라앉게 방 온도를 올려 달라고 부탁해 볼게요.']
  blank: settle ← ['sterilize', 'staple', 'settle', 'recline']
  decoy: about the weather
    decoy@0: about the weather the doctor about medication to help it settle.
    decoy@1: I can ask about the weather about medication to help it settle.
    decoy@2: I can ask the doctor about the weather to help it settle.
    decoy@3: I can ask the doctor about medication about the weather.
검토 B가 본 옛 값:
  en: I can give you medication to help it settle.
  ko: 가라앉게 도와줄 약을 드릴 수 있어요.
  chunks: I can give you / medication / to help it / settle / .
  goal: 1 · tag: 약 선택지 · icon: pill
  why: 떨림에 약을 쓸지는 오더를 따르는 일이라, 환자에게는 확인하겠다고 말해요.
  distractorsKo: ['떨림에 쓸 약이 있는지 물어볼게요.', '약을 써도 되는지 마취과에 물을게요.']
  blank: settle ← ['spread', 'start', 'settle', 'double']
  decoy: to help it spread

### 8.3 — B와 다른 필드: 없음
지금:
  en: I know it's uncomfortable, but we're working on the shivering.
  ko: 불편하신 거 알아요, 떨림이 덜하도록 돕고 있어요.
  chunks: I know / it's uncomfortable / , but we're working / on the shivering / .
  goal: 2 · tag: 공감 안심 · icon: handshake2
  why: 불편을 먼저 인정하고, 지나갈 거라는 예측 대신 지금 하고 있는 일을 말해요.
  distractorsKo: ['불편하시죠, 떨림은 추위 때문일지도 몰라요.', '불편하신 거 알아요, 어느 쪽이 제일 떨리는지 볼게요.']
  blank: uncomfortable ← ['disposable', 'uncomfortable', 'convenient', 'entertaining']
  decoy: but the monitor
    decoy@0: but the monitor it's uncomfortable, but we're working on the shivering.
    decoy@1: I know but the monitor, but we're working on the shivering.
    decoy@2: I know it's uncomfortable but the monitor on the shivering.
    decoy@3: I know it's uncomfortable, but we're working but the monitor.

### 8.4 — B와 다른 필드: decoy, blank
지금:
  en: Let's warm you up and check your temperature.
  ko: 몸을 데우고 체온을 확인합시다.
  chunks: Let's warm you up / and check / your temperature / .
  goal: 1 · tag: 가온·체온 · icon: monitor
  why: 가온과 체온 확인을 함께 말해야 효과를 수치로 볼 수 있어요.
  distractorsKo: ['체온을 재게 고개를 돌립시다.', '체온이 오르면 담요를 한 겹 걷읍시다.']
  blank: temperature ← ['temperature', 'mailbox', 'handwriting', 'appointment']
  decoy: during the parade
    decoy@0: during the parade and check your temperature.
    decoy@1: Let's warm you up during the parade your temperature.
    decoy@2: Let's warm you up and check during the parade.
검토 B가 본 옛 값:
  en: Let's warm you up and check your temperature.
  ko: 몸을 데우고 체온을 확인합시다.
  chunks: Let's warm you up / and check / your temperature / .
  goal: 1 · tag: 가온·체온 · icon: monitor
  why: 가온과 체온 확인을 함께 말해야 효과를 수치로 볼 수 있어요.
  distractorsKo: ['체온을 재게 고개를 돌립시다.', '체온이 오르면 담요를 한 겹 걷읍시다.']
  blank: temperature ← ['temperature', 'prescription', 'handwriting', 'appointment']
  decoy: your bed height

### 뉘앙스 8·0 pair — B와 같음
지금:
    kind: pair
    words:
    - w-bring
    - w-warm
    - w-temperature
    pairs:
    - - check
      - your temperature
    - - bring you
      - a warm blanket
    - - as you
      - wake up
    decoys:
    - with shiver
    why: check는 재 보는 대상(temperature), bring you는 가져다줄 물건, as you … 는 '깨어나면서'라는 때를 나타내요.

### 뉘앙스 8·1 context — B와 같음
지금:
    kind: context
    words:
    - w-warm
    word: warm
    ko: 따뜻한
    scenes:
    - who: 환자에게
      icon: me
      en: Here's a warm blanket. Let's get you warm.
      ok: true
    - who: 동료 간호사에게
      icon: speech
      en: She's shivering, so I'm getting her warm.
      ok: true
    - who: 환자에게
      icon: me
      en: We're initiating active warming for perioperative hypothermia.
      ok: false
      fix: I'm going to warm you up with a heated blanket.
    why: 떨고 있는 환자에게 warming·hypothermia 같은 말은 낯설어요. 무엇을 해 주는지 쉬운 말로 해요.

### 뉘앙스 8·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-shiver
    - w-warm
    who: 환자에게 · 떨림 대응
    icon: me
    before:
    - 'You''re '
    - exhibiting rigors
    - .
    options:
    - exhibiting rigors
    - thermally dysregulated
    - shivering, so I'll warm you up
    answer: shivering, so I'll warm you up
    notes:
      exhibiting rigors: 의료진 말이라 환자가 못 알아들어요.
      thermally dysregulated: 체온 조절 설명이라 겁이 날 수 있어요.
      shivering, so I'll warm you up: 보이는 것을 말하고 바로 도울 일을 말해요.
    ko: 떨고 계시네요, 따뜻하게 해 드릴게요.
    why: 환자에게는 rigors보다 shivering이 쉽고, 해 줄 일을 붙이면 안심이 돼요.

### order 8 — B와 같음
지금:
  ko 떨림 환자 대응 순서 · why 먼저 따뜻하게 하고 체온을 잰 뒤, 결과를 전하고 약을 알아봐요.
  - I can see you're freezing, so here's a warm blanket. | 많이 추우시죠, 따뜻한 담요예요 | 가온
  - With that on, I'll check your temperature. | 덮은 채로 체온을 잴게요 | 측정
  - I'll share that number with anesthesia and mention the shaking. | 그 수치와 떨림을 마취과에 전할게요 | 보고
  - If they order medicine after hearing that, I'll bring it. | 들은 뒤 처방이 나면 약을 가져올게요 | 후속

## 9. 기도 폐쇄 조기 인지 — seed 바뀜, 전부 실음
- persona: Marcus Reed (신규 회복실간호사) · mood neutral · 성실하지만 경험이 적음 · 본 대로 말하고 괜찮은지 묻는다 · role colleague
- tagline: He's finally sleeping soundly — should I just let him rest?
- brief: 회복 중 기도 폐쇄를 조기에 인지하고 개방하세요.
- goals: ['기도 폐쇄를 조기에 인지한다', '기도를 개방하고 팀에 알린다']
- keyPhrases: ['I hear snoring — his airway is partially obstructed.', "Let's do a jaw thrust and reposition his head.", 'Get an oral airway ready in case he needs it.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, persona.mood, tagline, keyPhrases
  - 옛 persona: PACU RN / Male · worried · 신속 판단형 · 관찰을 즉시 알린다
  - 옛 tagline: I'm hearing snoring respirations — his airway's starting to obstruct, let's reposition now.
  - 옛 keyPhrases: ['I hear snoring — his airway is partially obstructed.', "Let's do a jaw thrust and reposition his head.", 'Get an oral airway ready if needed.']

### 9.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: I hear snoring — his airway is partially obstructed.
  ko: 코골이가 들려요 — 기도가 부분적으로 막혔어요.
  chunks: I hear snoring / — his airway / is partially obstructed / .
  goal: 1 · tag: 폐쇄 인지 · icon: siren
  why: 들은 소리와 판단을 이어 말하면 왜 지금 움직여야 하는지 전해져요.
  distractorsKo: ['코골이가 들려요 — 숨이 중간에 끊겨요.', '코골이는 혀가 뒤로 처지면 생기곤 하죠.']
  blank: snoring ← ['snoring', 'typing', 'sneezing', 'humming']
  decoy: — the hallway
    decoy@0: — the hallway — his airway is partially obstructed.
    decoy@1: I hear snoring — the hallway is partially obstructed.
    decoy@2: I hear snoring — his airway — the hallway.
검토 B가 본 옛 값:
  en: I hear snoring — his airway is partially obstructed.
  ko: 코골이가 들려요 — 기도가 부분적으로 막혔어요.
  chunks: I hear snoring / — his airway / is partially / obstructed / .
  goal: 1 · tag: 폐쇄 인지 · icon: siren
  why: 들은 소리와 판단을 이어 말하면 왜 지금 움직여야 하는지 전해져요.
  distractorsKo: ['코골이가 들려요 — 숨이 중간에 끊겨요.', '코골이는 혀가 뒤로 처지면 생기곤 하죠.']
  blank: snoring ← ['snoring', 'typing', 'sneezing', 'humming']
  decoy: — the hallway

### 9.1 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Let's do a jaw thrust and reposition his head.
  ko: 턱을 밀어 올리고 머리 자세를 바꿔 봅시다.
  chunks: Let's do / a jaw thrust / and reposition / his head / .
  goal: 2 · tag: 턱 밀기 · icon: bandage
  why: 처치 이름을 그대로 불러 주면 함께 손을 맞춰 바로 할 수 있어요.
  distractorsKo: ['턱을 밀어 올린 채 입 안도 살펴봅시다.', '머리 자세를 바꾸고 베개를 치웁시다.']
  blank: jaw ← ['knee', 'jaw', 'hip', 'toe']
  decoy: his locker
    decoy@0: his locker a jaw thrust and reposition his head.
    decoy@1: Let's do his locker and reposition his head.
    decoy@2: Let's do a jaw thrust his locker his head.
    decoy@3: Let's do a jaw thrust and reposition his locker.
검토 B가 본 옛 값:
  en: Let's do a jaw thrust and reposition his head.
  ko: 턱을 밀어 올리고 머리 자세를 바꿔 봅시다.
  chunks: Let's do / a jaw thrust / and reposition / his head / .
  goal: 2 · tag: 턱 밀기 · icon: bandage
  why: 처치 이름을 그대로 불러 주면 함께 손을 맞춰 바로 할 수 있어요.
  distractorsKo: ['턱을 밀어 올린 채 입 안도 살펴봅시다.', '턱을 밀어 올리고 공기가 통하는지 들읍시다.']
  blank: jaw ← ['knee', 'jaw', 'hip', 'toe']
  decoy: his locker

### 9.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: Get an oral airway ready in case he needs it.
  ko: 필요할 수 있으니 구강 기도기를 준비해 주세요.
  chunks: Get / an oral airway / ready / in case he needs it / .
  goal: 2 · tag: 기도기 준비 · icon: gear
  why: 필요해지기 전에 손 닿는 곳에 두자는 말이에요. 구역반사가 있으면 넣지 않으니 반사부터 확인해요.
  distractorsKo: ['도움이 필요할 수 있으니 제 옆에 있어 주세요.', '코를 골고 있으니 구강 기도기를 준비해 주세요.']
  blank: oral ← ['ostomy', 'ear', 'oral', 'eye']
  decoy: in case he sings it
    decoy@0: in case he sings it an oral airway ready in case he needs it.
    decoy@1: Get in case he sings it ready in case he needs it.
    decoy@2: Get an oral airway in case he sings it in case he needs it.
    decoy@3: Get an oral airway ready in case he sings it.
검토 B가 본 옛 값:
  en: Get an oral airway ready if needed.
  ko: 필요하면 구강 기도기를 준비해 주세요.
  chunks: Get an oral airway / ready / if needed / .
  goal: 2 · tag: 기도기 준비 · icon: gear
  why: "if needed"는 쓸지 말지를 정하기 전에 손 닿는 곳에 두자는 뜻이에요.
  distractorsKo: ['구강 기도기 쪽 서랍을 열어 두세요.', '필요한 구강 기도기 크기를 대 보세요.']
  blank: oral ← ['ostomy', 'ear', 'oral', 'eye']
  decoy: a nasal cannula

### 9.3 — B와 다른 필드: 없음
지금:
  en: I can hear him snoring from the doorway.
  ko: 문가에서도 코고는 소리가 들려요.
  chunks: I can hear him / snoring / from the doorway / .
  goal: 1 · tag: 원거리 청취 · icon: speaker
  why: 어디서 들렸는지 말하면 소리가 얼마나 큰지 알 수 있어요.
  distractorsKo: ['문가에서도 숨 쉬는 게 힘들어 보여요.', '코골이를 곁에서 다시 살필게요.']
  blank: doorway ← ['pharmacy', 'stairwell', 'lobby', 'doorway']
  decoy: from the hallway
    decoy@0: from the hallway snoring from the doorway.
    decoy@1: I can hear him from the hallway from the doorway.
    decoy@2: I can hear him snoring from the hallway.

### 9.4 — B와 다른 필드: distractorsKo
지금:
  en: Let's call for help while we clear the obstruction.
  ko: 폐쇄를 풀면서 도움을 요청합시다.
  chunks: Let's call / for help / while we clear / the obstruction / .
  goal: 2 · tag: 도움 요청 · icon: pager
  why: "while"로 부르는 일과 기도를 여는 일을 함께 해요. 풀리는지 보고 나서 부르면 늦어요.
  distractorsKo: ['도움을 요청하고 환자를 깨웁시다.', '도움을 요청하며 곁을 지킵시다.']
  blank: help ← ['rain', 'mail', 'paint', 'help']
  decoy: the whiteboard
    decoy@0: the whiteboard for help while we clear the obstruction.
    decoy@1: Let's call the whiteboard while we clear the obstruction.
    decoy@2: Let's call for help the whiteboard the obstruction.
    decoy@3: Let's call for help while we clear the whiteboard.
검토 B가 본 옛 값:
  en: Let's call for help while we clear the obstruction.
  ko: 폐쇄를 풀면서 도움을 요청합시다.
  chunks: Let's call / for help / while we clear / the obstruction / .
  goal: 2 · tag: 도움 요청 · icon: pager
  why: "while"로 부르는 일과 기도를 여는 일을 함께 해요. 풀리는지 보고 나서 부르면 늦어요.
  distractorsKo: ['도움이 오면 본 것을 차례로 전합시다.', '도움을 요청하며 곁을 지킵시다.']
  blank: help ← ['rain', 'mail', 'paint', 'help']
  decoy: the whiteboard

### 뉘앙스 9·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-snore
    - w-airway
    cue: 환자가 드르렁거리며 숨 쉬고 있고 가슴은 오르내려요.
    scale:
    - He's breathing quietly and evenly.
    - There's some snoring, so I'm opening his airway.
    - I can't move any air at all!
    answerAt: 1
    why: 코골이 같은 소리는 기도가 일부 막혔을 때 날 수 있어요. 공기가 전혀 안 통하면 소리가 없을 수 있어 훨씬 급해요.
    example: There's some snoring, so I'm opening his airway.
    exKo: 코골이가 있어서 기도를 열고 있어요.

### 뉘앙스 9·1 context — B와 다름
지금:
    kind: context
    words:
    - w-snore
    word: snoring
    ko: 코골이
    scenes:
    - who: 보호자에게
      icon: me
      en: He's snoring because his airway is a bit blocked. We're repositioning him now.
      ok: true
    - who: 도우러 온 동료에게
      icon: speech
      en: His airway, the passage he breathes through, is partly blocked, and that's causing the snoring noise.
      ok: false
      fix: He's snoring — help me with a jaw thrust.
    - who: 차트 기록
      icon: pencil
      en: Snoring respirations noted; head repositioned.
      ok: true
    why: 같은 풀이가 보호자에게는 친절하지만, 급한 순간의 동료에게는 길고 늦어요. 동료에게는 본 것과 할 일만 짧게 말해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-snore
    word: snoring
    ko: 코골이
    scenes:
    - who: 보호자에게
      icon: me
      en: He's snoring because his airway is a bit blocked. We're repositioning him now.
      ok: true
    - who: 동료 간호사에게
      icon: speech
      en: His airway, the passage he breathes through, is partly blocked, and that's causing the snoring noise.
      ok: false
      fix: He's snoring — help me with a jaw thrust.
    - who: 차트 기록
      icon: pencil
      en: Snoring respirations noted; head repositioned.
      ok: true
    why: 같은 풀이가 보호자에게는 친절하지만, 급한 순간의 동료에게는 길고 늦어요. 동료에게는 본 것과 할 일만 짧게 말해요.

### 뉘앙스 9·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-jaw
    - w-thrust
    who: 신규 간호사에게 · 기도 열기
    icon: speech
    before:
    - 'Can you '
    - do that jaw thingy
    - ' while I reposition his head?'
    options:
    - do a jaw thrust
    - do that jaw thingy
    - open up his face
    answer: do a jaw thrust
    notes:
      do a jaw thrust: 동작 이름이 정확해서 바로 알아들어요.
      do that jaw thingy: 급할 때 흐린 말은 다시 묻게 만들어요.
      open up his face: 무슨 동작인지 알 수 없는 말이에요.
    ko: 제가 머리 자세를 바꾸는 동안 턱 밀어 올리기를 해 주실래요?
    why: 급할 때는 신규에게도 동작 이름(jaw thrust)으로 정확하게 부탁해요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-jaw
    - w-thrust
    who: 동료에게 · 기도 열기
    icon: speech
    before:
    - 'Can you '
    - do that jaw thingy
    - ' while I reposition his head?'
    options:
    - do a jaw thrust
    - do that jaw thingy
    - open up his face
    answer: do a jaw thrust
    notes:
      do a jaw thrust: 동작 이름이 정확해서 바로 알아들어요.
      do that jaw thingy: 급할 때 흐린 말은 다시 묻게 만들어요.
      open up his face: 무슨 동작인지 알 수 없는 말이에요.
    ko: 제가 머리 자세를 바꾸는 동안 턱 밀어 올리기를 해 주실래요?
    why: 동료끼리는 동작 이름(jaw thrust)으로 말해요.

### order 9 — B와 같음
지금:
  ko 코골이 기도 폐쇄 대응 순서 · why 잠이 아니라 코골이라고 바로잡으며 도움을 부르게 하고, 턱을 든 채 공기 흐름을 듣고, 기도기를 준비시킨 뒤 도착한 사람에게 전해요.
  - No — he's snoring, so call for help while I do a jaw thrust. | 아니요, 코를 골아요, 제가 턱을 밀어 올릴 테니 도움을 불러 주세요 | 처치
  - While I hold that thrust, I'm listening for air movement. | 턱을 유지하며 공기 흐름을 들을게요 | 사정
  - While I keep listening, get an oral airway ready in case. | 제가 계속 듣는 동안 만약을 위해 기도기를 준비해 주세요 | 준비
  - When help arrives, tell them that's ready and I'll report what I heard. | 도움이 오면 그게 준비됐다고 하세요, 들은 건 제가 알릴게요 | 보고

## 10. 저산소 조기 감시 — seed 바뀜, 전부 실음
- persona: Holly Barnes (PACU RN / Female) · mood worried · 손이 빠르고 협조적 · 필요한 것을 묻고 손을 보탠다 · role colleague
- tagline: I've got a minute — do you need a hand with her?
- brief: 회복 중 저산소증을 조기에 감시하고 중재하세요.
- goals: ['저산소증을 조기에 감시한다', '신속히 산소를 조정하고 중재한다']
- keyPhrases: ['Her oxygen saturation is drifting down to 90.', "Let's increase her oxygen and stimulate her.", 'Encourage deep breaths and watch the trend.']
- 바뀐 seed 필드: tagline, persona.personality, persona.speakingStyle
  - 옛 persona: PACU RN / Female · worried · 수치 변화에 민감 · 상태를 짚어 보고한다
  - 옛 tagline: Her sat's drifting down to 90 and she looks a little dusky — let's act before it drops further.

### 10.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Her oxygen saturation is drifting down to 90.
  ko: 산소포화도가 90까지 서서히 내려가고 있어요.
  chunks: Her oxygen saturation / is drifting down / to 90 / .
  goal: 1 · tag: 포화도 보고 · icon: monitor
  why: "drifting down"은 서서히 내려간다는 흐름까지 담은 말이에요.
  distractorsKo: ['산소포화도가 90에서 좀처럼 오르지 않아요.', '산소포화도는 손끝에 끼운 센서로 재요.']
  blank: saturation ← ['appointment', 'saturation', 'registration', 'signature']
  decoy: on her arm
    decoy@0: on her arm is drifting down to 90.
    decoy@1: Her oxygen saturation on her arm to 90.
    decoy@2: Her oxygen saturation is drifting down on her arm.

### 10.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's increase her oxygen and stimulate her.
  ko: 산소를 늘리고 자극을 줍시다.
  chunks: Let's increase / her oxygen / and stimulate her / .
  goal: 2 · tag: 산소·자극 · icon: bell
  why: 산소 늘리기와 깨우기를 함께 말해 두 손이 동시에 움직여요.
  distractorsKo: ['산소를 늘린 뒤 곁을 지킵시다.', '자극을 주면서 상체도 세웁시다.']
  blank: oxygen ← ['alarm', 'oxygen', 'monitor', 'chart']
  decoy: her locker key
    decoy@0: her locker key her oxygen and stimulate her.
    decoy@1: Let's increase her locker key and stimulate her.
    decoy@2: Let's increase her oxygen her locker key.

### 10.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Encourage deep breaths and watch the trend.
  ko: 깊게 숨쉬도록 격려하고 추세를 지켜보세요.
  chunks: Encourage deep breaths / and watch / the trend / .
  goal: 2 · tag: 추세 관찰 · icon: chartup
  why: "the trend"는 한 번의 값보다 방향을 보라는 말이에요. 계속 내려가면 지켜보기만 하지 않고 바로 알려요.
  distractorsKo: ['깊게 숨쉬는 법을 천천히 보여 주세요.', '깊게 숨쉬도록 상체를 조금 세워 주세요.']
  blank: trend ← ['sink', 'tray', 'apron', 'trend']
  decoy: the paper towels
    decoy@0: the paper towels and watch the trend.
    decoy@1: Encourage deep breaths the paper towels the trend.
    decoy@2: Encourage deep breaths and watch the paper towels.

### 10.3 — B와 다른 필드: 없음
지금:
  en: Her saturation was 96 just a few minutes ago.
  ko: 몇 분 전만 해도 산소포화도가 96이었어요.
  chunks: Her saturation / was 96 / just a few / minutes ago / .
  goal: 1 · tag: 이전 수치 · icon: redo
  why: 직전 값을 알려 주면 얼마나 빨리 바뀌었는지 판단할 수 있어요.
  distractorsKo: ['몇 분 전 산소포화도도 제가 재 뒀어요.', '산소포화도는 몇 분 사이에도 바뀌어요.']
  blank: saturation ← ['elimination', 'medication', 'saturation', 'hydration']
  decoy: was on the screen
    decoy@0: was on the screen was 96 just a few minutes ago.
    decoy@1: Her saturation was on the screen just a few minutes ago.
    decoy@2: Her saturation was 96 was on the screen minutes ago.
    decoy@3: Her saturation was 96 just a few was on the screen.

### 10.4 — B와 다른 필드: distractorsKo
지금:
  en: Let's recheck the reading and let anesthesia know now.
  ko: 수치를 다시 확인하고 지금 마취과에 알립시다.
  chunks: Let's recheck / the reading / and let anesthesia know / now / .
  goal: 1 · tag: 재측정·알림 · icon: pager
  why: 다시 재는 동안에도 알리는 일은 미루지 않아요.
  distractorsKo: ['마취과에 알리고 산소 유량도 전합시다.', '지금 마취과에 알리고 안색도 살핍시다.']
  blank: reading ← ['reading', 'armrest', 'pillow', 'hallway']
  decoy: the parking meter
    decoy@0: the parking meter the reading and let anesthesia know now.
    decoy@1: Let's recheck the parking meter and let anesthesia know now.
    decoy@2: Let's recheck the reading the parking meter now.
    decoy@3: Let's recheck the reading and let anesthesia know the parking meter.
검토 B가 본 옛 값:
  en: Let's recheck the reading and let anesthesia know now.
  ko: 수치를 다시 확인하고 지금 마취과에 알립시다.
  chunks: Let's recheck / the reading / and let anesthesia know / now / .
  goal: 1 · tag: 재측정·알림 · icon: pager
  why: 다시 재는 동안에도 알리는 일은 미루지 않아요.
  distractorsKo: ['마취과에 알리고 산소 유량도 전합시다.', '마취과가 오면 그사이 수치를 전합시다.']
  blank: reading ← ['reading', 'armrest', 'pillow', 'hallway']
  decoy: the parking meter

### 뉘앙스 10·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-drift
    cue: 수치가 딱 한 번 살짝 내려갔다가 곧 돌아왔고 환자 호흡과 피부색은 괜찮아 보여요. 지나간 일을 전해요.
    scale:
    - It dipped once and came right back.
    - It's drifting down — please watch with me.
    - It's falling fast — I need help now.
    answerAt: 0
    why: 본 추세에 맞는 세기로 말해요. 한 번 내려갔다 돌아온 것과 계속 내려가는 것은 다르게 전해요.
    example: It dipped once and came right back.
    exKo: 한 번 내려갔다가 바로 돌아왔어요.

### 뉘앙스 10·1 context — B와 같음
지금:
    kind: context
    words:
    - w-oxygen
    word: oxygen
    ko: 산소
    scenes:
    - who: 환자에게
      icon: me
      en: Your oxygen is a bit low. Take a big breath for me.
      ok: true
    - who: 차트 기록
      icon: pencil
      en: Oxygen increased for downward saturation trend.
      ok: true
    - who: 동료 간호사에게
      icon: speech
      en: Her oxygen, the gas her body needs, is getting lower in her blood than we'd like.
      ok: false
      fix: Her sat's drifting down — help me get her oxygen up.
    why: 동료에게 oxygen이 무엇인지까지 풀어 말하면 급한 내용이 뒤로 밀려요. 동료끼리는 sat과 방향을 바로 말해요.

### 뉘앙스 10·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-saturation
    who: 동료에게 · 추세 보고
    icon: speech
    before:
    - 'Her sat '
    - looks kind of off
    - .
    options:
    - looks kind of off
    - has been falling since earlier
    - is probably just the probe
    answer: has been falling since earlier
    notes:
      looks kind of off: 어느 쪽으로 어떻게 이상한지 알 수 없어요.
      has been falling since earlier: 방향과 비교 시점이 들어 있어 바로 쓸 수 있는 보고예요.
      is probably just the probe: 확인 전에 기계 탓으로 돌려요.
    ko: 산소포화도가 아까부터 계속 내려가고 있어요.
    why: '''이상해요'' 대신 방향과 언제와 비교한 것인지를 말해요.'

### order 10 — B와 같음
지금:
  ko 산소포화도 하락 대응 순서 · why 산소를 올리며 도움을 부르고, 자극하고 지켜본 결과를 전해요.
  - Yes — her sat's dropping, so call anesthesia while I raise her oxygen. | 네, 산소포화도가 떨어져요, 제가 산소를 올리는 동안 마취과를 불러 주세요 | 호출
  - While they're coming, I'll stimulate her and coach deep breaths. | 오시는 동안 깨우고 깊은 숨을 유도할게요 | 자극
  - As she takes those breaths, I'll watch the saturation trend. | 그 호흡 동안 산소포화도 흐름을 볼게요 | 감시
  - I'll report that trend to anesthesia at the bedside. | 그 흐름을 침상에서 전할게요 | 보고

## 11. 서맥·저혈압 관찰 — seed 바뀜, 전부 실음
- persona: Derek Shaw (PACU RN / Male) · mood worried · 침착하고 관찰력 좋음 · 무슨 일인지 묻고 함께 확인한다 · role colleague
- tagline: You keep looking at his monitor — is something going on?
- brief: 회복 중 서맥과 저혈압을 관찰하고 보고하세요.
- goals: ['서맥과 저혈압을 관찰한다', '변화를 보고하고 원인을 탐색한다']
- keyPhrases: ['His heart rate is down to 48 and pressure is low.', "Let's recheck and look for a cause.", "I'll notify anesthesia now in case it doesn't improve."]
- 바뀐 seed 필드: tagline, persona.speakingStyle, keyPhrases
  - 옛 persona: PACU RN / Male · worried · 침착하고 관찰력 좋음 · 수치를 명확히 전한다
  - 옛 tagline: His heart rate's dropped to 48 and pressure's soft — let's watch his hemodynamics closely.
  - 옛 keyPhrases: ['His heart rate is down to 48 and pressure is low.', "Let's recheck and look for a cause.", "I'll notify anesthesia if it doesn't improve."]

### 11.0 (keyPhrase) — B와 다른 필드: decoy
지금:
  en: His heart rate is down to 48 and pressure is low.
  ko: 심박수가 48까지 떨어졌고 혈압도 낮아요.
  chunks: His heart rate / is down to 48 / and pressure / is low / .
  goal: 1 · tag: 서맥·저혈압 · icon: monitor
  why: 수치와 혈압 상태를 한 문장에 담으면 심박과 혈압이 함께 문제라는 게 전해져요.
  distractorsKo: ['서맥은 약의 영향 때문에도 생기곤 해요.', '심박수가 48까지 떨어졌고 얼굴도 창백해요.']
  blank: heart ← ['heart', 'liver', 'bone', 'pain']
  decoy: in the elevator
    decoy@0: in the elevator is down to 48 and pressure is low.
    decoy@1: His heart rate in the elevator and pressure is low.
    decoy@2: His heart rate is down to 48 in the elevator is low.
    decoy@3: His heart rate is down to 48 and pressure in the elevator.
검토 B가 본 옛 값:
  en: His heart rate is down to 48 and pressure is low.
  ko: 심박수가 48까지 떨어졌고 혈압도 낮아요.
  chunks: His heart rate / is down to 48 / and pressure / is low / .
  goal: 1 · tag: 서맥·저혈압 · icon: monitor
  why: 수치와 혈압 상태를 한 문장에 담으면 심박과 혈압이 함께 문제라는 게 전해져요.
  distractorsKo: ['서맥은 약의 영향 때문에도 생기곤 해요.', '심박수가 48까지 떨어졌고 얼굴도 창백해요.']
  blank: heart ← ['heart', 'liver', 'bone', 'pain']
  decoy: is on the screen

### 11.1 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Let's recheck and look for a cause.
  ko: 다시 확인하고 원인을 찾아봅시다.
  chunks: Let's recheck / and look / for a cause / .
  goal: 2 · tag: 원인 탐색 · icon: magnify
  why: 다시 재서 맞는지 본 뒤 원인을 찾자는 순서예요.
  distractorsKo: ['커프 위치를 다시 살펴봅시다.', '다시 확인하고 값을 소리 내어 말합시다.']
  blank: cause ← ['visit', 'shift', 'birthday', 'cause']
  decoy: and the doorbell
    decoy@0: and the doorbell and look for a cause.
    decoy@1: Let's recheck and the doorbell for a cause.
    decoy@2: Let's recheck and look and the doorbell.
검토 B가 본 옛 값:
  en: Let's recheck and look for a cause.
  ko: 다시 확인하고 원인을 찾아봅시다.
  chunks: Let's recheck / and look / for a cause / .
  goal: 2 · tag: 원인 탐색 · icon: magnify
  why: 다시 재서 맞는지 본 뒤 원인을 찾자는 순서예요.
  distractorsKo: ['커프 위치를 다시 살펴봅시다.', '다시 확인한 값을 소리 내어 말합시다.']
  blank: cause ← ['visit', 'shift', 'birthday', 'cause']
  decoy: and the doorbell

### 11.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: I'll notify anesthesia now in case it doesn't improve.
  ko: 나아지지 않을 수 있으니 지금 마취과에 알릴게요.
  chunks: I'll notify anesthesia / now / in case / it doesn't improve / .
  goal: 2 · tag: 마취과 알림 · icon: pager
  why: 낮은 심박수와 혈압은 나아지는지 보고 나서가 아니라 지금 알려요.
  distractorsKo: ['어지럽다고 하시니 지금 마취과에 알릴게요.', '마취과에 알리고 옆에서 계속 지켜볼게요.']
  blank: improve ← ['print', 'ring', 'unlock', 'improve']
  decoy: it doesn't rhyme
    decoy@0: it doesn't rhyme now in case it doesn't improve.
    decoy@1: I'll notify anesthesia it doesn't rhyme in case it doesn't improve.
    decoy@2: I'll notify anesthesia now it doesn't rhyme it doesn't improve.
    decoy@3: I'll notify anesthesia now in case it doesn't rhyme.
검토 B가 본 옛 값:
  en: I'll notify anesthesia if it doesn't improve.
  ko: 나아지지 않으면 마취팀에 알릴게요.
  chunks: I'll notify anesthesia / if it doesn't / improve / .
  goal: 2 · tag: 마취과 알림 · icon: pager
  why: 이 말은 기다림의 조건이 되기 쉬워요. 낮은 혈압은 마취과와 기관 기준에 따라 바로 알려요.
  distractorsKo: ['약 영향으로 심박수가 느려지는 일도 있죠.', '마취 뒤 혈압은 출혈로도 낮아져요.']
  blank: improve ← ['print', 'ring', 'expire', 'improve']
  decoy: if it beeps

### 11.3 — B와 다른 필드: decoy, distractorsKo
지금:
  en: His pressure has been trending low since I last checked.
  ko: 지난번 확인한 뒤로 혈압이 계속 낮아지고 있어요.
  chunks: His pressure / has been / trending low / since I last checked / .
  goal: 1 · tag: 추세 보고 · icon: chartup
  why: "since I last checked"로 언제부터 낮아졌는지 알려요. 한 번의 값이 아니라 흐름이에요.
  distractorsKo: ['지난번 확인한 뒤로 심박수도 같이 느려졌어요.', '지난번 확인한 뒤로 피부가 점점 차가워져요.']
  blank: pressure ← ['appetite', 'weight', 'hearing', 'pressure']
  decoy: the parking garage
    decoy@0: the parking garage has been trending low since I last checked.
    decoy@1: His pressure the parking garage trending low since I last checked.
    decoy@2: His pressure has been the parking garage since I last checked.
    decoy@3: His pressure has been trending low the parking garage.
검토 B가 본 옛 값:
  en: His pressure has been trending low since I last checked.
  ko: 지난번 확인한 뒤로 혈압이 계속 낮아지고 있어요.
  chunks: His pressure / has been / trending low / since I last checked / .
  goal: 1 · tag: 추세 보고 · icon: chartup
  why: "since I last checked"로 언제부터 낮아졌는지 알려요. 한 번의 값이 아니라 흐름이에요.
  distractorsKo: ['지난번 확인한 뒤로 심박수도 같이 느려졌어요.', '지난번 확인한 뒤로 혈압이 들쭉날쭉했어요.']
  blank: pressure ← ['appetite', 'weight', 'hearing', 'pressure']
  decoy: on the clipboard

### 11.4 — B와 다른 필드: 없음
지금:
  en: Let's find the cause before it gets worse.
  ko: 더 나빠지기 전에 원인을 찾읍시다.
  chunks: Let's find / the cause / before it gets worse / .
  goal: 2 · tag: 선제 대응 · icon: run
  why: "before it gets worse"가 지금 움직이는 이유를 말해 줘요.
  distractorsKo: ['더 나빠지기 전에 정맥로를 살핍시다.', '원인을 찾게 배액관도 살펴봅시다.']
  blank: cause ← ['cause', 'bedtime', 'visit', 'shift']
  decoy: in purple ink
    decoy@0: in purple ink the cause before it gets worse.
    decoy@1: Let's find in purple ink before it gets worse.
    decoy@2: Let's find the cause in purple ink.

### 뉘앙스 11·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-pressure
    - w-low
    cue: 혈압이 낮고 불러도 겨우 눈을 뜹니다. 동료에게 본 그대로 전해요.
    scale:
    - His pressure is close to what it was earlier.
    - His pressure is lower than it was earlier.
    - His pressure is low and he's hard to rouse.
    answerAt: 2
    why: 수치의 변화에 환자 상태까지 붙이면 얼마나 급한지가 함께 전해져요.
    example: His pressure is low and he's hard to rouse.
    exKo: 혈압이 낮고 잘 깨지 않아요.

### 뉘앙스 11·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pressure
    word: pressure
    ko: 혈압
    scenes:
    - who: 환자에게
      icon: me
      en: Your pressure is soft and you're bradycardic.
      ok: false
      fix: Your blood pressure is a little low. I'm checking it again.
    - who: 동료 간호사에게
      icon: speech
      en: His pressure has been low for a while.
      ok: true
    - who: 차트 기록
      icon: pencil
      en: Pressure trending low; anesthesia notified.
      ok: true
    why: soft, bradycardic은 의료진끼리의 말이에요. 환자에게는 blood pressure is low처럼 말하고 확인 중이라고 알려요.

### 뉘앙스 11·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-cause
    who: 동료에게 · 저혈압 상의
    icon: speech
    before:
    - 'His pressure is low, and '
    - it's definitely the anesthetic
    - .
    options:
    - it's definitely the anesthetic
    - it's surely nothing serious
    - I'm worried about the cause
    answer: I'm worried about the cause
    notes:
      it's definitely the anesthetic: 원인을 확인하기 전에 단정해요.
      it's surely nothing serious: 근거 없이 안심해서 원인 찾기가 늦어져요.
      I'm worried about the cause: 본 것 다음에 걱정을 말해 함께 찾자는 뜻이 전해져요.
    ko: 혈압이 낮아서 원인이 걱정돼요.
    why: 원인은 단정하지 않고 걱정으로 이어요.

### order 11 — B와 같음
지금:
  ko 서맥·저혈압 대응 순서 · why 바로 알리고 원인을 살핀 뒤, 다시 잰 활력과 함께 도착한 마취과에 넘겨요.
  - His heart rate and pressure are low — I'm calling anesthesia now. | 심박수와 혈압이 낮아요, 지금 마취과를 부를게요 | 호출
  - While they're on the way, I'll look for bleeding or other causes. | 오는 동안 출혈 등 원인을 살필게요 | 탐색
  - Whatever that search shows, I'll note it with fresh vitals. | 살핀 내용을 새 활력과 함께 적을게요 | 기록
  - I'll hand anesthesia all of those notes when they arrive. | 도착하면 그 기록을 전달할게요 | 전달

## 12. Aldrete 점수 평가 — seed 바뀜, 전부 실음
- persona: Sandra Hill (신규 회복실간호사) · mood neutral · 환자를 빨리 보내고 싶어 함 · 다음 단계로 가도 되는지 묻는다 · role colleague
- tagline: She says she feels great — can I send her up to the floor now?
- brief: 회복 중 Aldrete 점수를 평가해 퇴실 기준을 확인하세요.
- goals: ['Aldrete 점수를 평가한다', '퇴실 기준 충족 여부를 확인한다']
- keyPhrases: ["Let's calculate her Aldrete score together.", 'She needs to meet discharge criteria first.', "Let's document her activity, breathing, and circulation."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: PACU RN / Female · neutral · 체계적이고 기준에 충실 · 항목을 짚어 확인한다
  - 옛 tagline: Let's score her Aldrete — I want to make sure she meets criteria before we discharge her.

### 12.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's calculate her Aldrete score together.
  ko: 함께 Aldrete 점수를 계산해 봅시다.
  chunks: Let's calculate / her Aldrete score / together / .
  goal: 1 · tag: 점수 계산 · icon: board
  why: "together"로 두 사람이 같은 항목을 함께 보자고 해요.
  distractorsKo: ['함께 Aldrete 항목을 차례로 읽읍시다.', '함께 Aldrete 기록지를 폅시다.']
  blank: score ← ['schedule', 'diet', 'supply', 'score']
  decoy: her ID band
    decoy@0: her ID band her Aldrete score together.
    decoy@1: Let's calculate her ID band together.
    decoy@2: Let's calculate her Aldrete score her ID band.

### 12.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: She needs to meet discharge criteria first.
  ko: 먼저 퇴실 기준을 충족해야 해요.
  chunks: She needs / to meet / discharge criteria / first / .
  goal: 2 · tag: 퇴실 기준 · icon: check
  why: 점수와 판단은 순서가 있어요. 최종 퇴실은 마취과 판단과 기관 정책을 따라요.
  distractorsKo: ['퇴실 기준에는 순환도 들어가죠.', '퇴실 기준표를 같이 봐야 해요.']
  blank: criteria ← ['visiting', 'admission', 'billing', 'criteria']
  decoy: to print
    decoy@0: to print to meet discharge criteria first.
    decoy@1: She needs to print discharge criteria first.
    decoy@2: She needs to meet to print first.
    decoy@3: She needs to meet discharge criteria to print.

### 12.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's document her activity, breathing, and circulation.
  ko: 활동, 호흡, 순환을 기록합시다.
  chunks: Let's document / her activity / , breathing / , and circulation / .
  goal: 1 · tag: 항목 기록 · icon: pencil
  why: 다섯 항목 가운데 셋이에요. 의식과 산소포화도까지 매겨야 점수가 완성돼요.
  distractorsKo: ['활동, 호흡, 순환 점수를 읽읍시다.', '활동, 호흡, 순환을 말합시다.']
  blank: breathing ← ['billing', 'breathing', 'parking', 'spelling']
  decoy: , seating
    decoy@0: , seating her activity, breathing, and circulation.
    decoy@1: Let's document, seating, breathing, and circulation.
    decoy@2: Let's document her activity, seating, and circulation.
    decoy@3: Let's document her activity, breathing, seating.

### 12.3 — B와 다른 필드: distractorsKo
지금:
  en: Her Aldrete score meets discharge criteria now.
  ko: 이제 Aldrete 점수가 퇴실 기준을 충족해요.
  chunks: Her Aldrete score / meets / discharge criteria / now / .
  goal: 2 · tag: 기준 충족 · icon: star
  why: 점수가 지금 기준에 닿았다는 사실만 말해요. 퇴실 결정은 따로예요.
  distractorsKo: ['Aldrete 점수는 활동과 호흡 등을 봐요.', '이제 Aldrete 점수가 아까보다 올랐어요.']
  blank: discharge ← ['visiting', 'diet', 'parking', 'discharge']
  decoy: visiting hours
    decoy@0: visiting hours meets discharge criteria now.
    decoy@1: Her Aldrete score visiting hours discharge criteria now.
    decoy@2: Her Aldrete score meets visiting hours now.
    decoy@3: Her Aldrete score meets discharge criteria visiting hours.
검토 B가 본 옛 값:
  en: Her Aldrete score meets discharge criteria now.
  ko: 이제 Aldrete 점수가 퇴실 기준을 충족해요.
  chunks: Her Aldrete score / meets / discharge criteria / now / .
  goal: 2 · tag: 기준 충족 · icon: star
  why: 점수가 지금 기준에 닿았다는 사실만 말해요. 퇴실 결정은 따로예요.
  distractorsKo: ['Aldrete 점수는 활동과 호흡 등을 봐요.', '이제 Aldrete 점수를 마취과에 전할게요.']
  blank: discharge ← ['visiting', 'diet', 'parking', 'discharge']
  decoy: visiting hours

### 12.4 — B와 다른 필드: 없음
지금:
  en: Let's check her activity level together.
  ko: 함께 활동 수준을 확인합시다.
  chunks: Let's check / her activity level / together / .
  goal: 1 · tag: 활동 확인 · icon: run
  why: 활동 수준은 점수 항목 하나라서, 함께 직접 움직임을 보고 매겨요.
  distractorsKo: ['함께 움직여 보라고 부탁합시다.', '활동 수준의 뜻을 설명합시다.']
  blank: activity ← ['noise', 'activity', 'literacy', 'paperwork']
  decoy: her shoe size
    decoy@0: her shoe size her activity level together.
    decoy@1: Let's check her shoe size together.
    decoy@2: Let's check her activity level her shoe size.

### 뉘앙스 12·0 pair — B와 같음
지금:
    kind: pair
    words:
    - w-meet
    - w-discharge
    - w-criteria
    pairs:
    - - meet
      - discharge criteria
    - - move
      - her arms and legs
    - - take
      - a deep breath
    decoys:
    - of circulation
    why: meet는 기준을 '충족하다', move는 팔다리를 움직이는지, take는 숨을 쉬는 것과 붙어요.

### 뉘앙스 12·1 context — B와 같음
지금:
    kind: context
    words:
    - w-discharge
    - w-criteria
    word: discharge
    ko: 퇴실
    scenes:
    - who: 동료 간호사에게
      icon: speech
      en: She met discharge criteria on my last check.
      ok: true
    - who: 차트 기록
      icon: pencil
      en: Aldrete scored; discharge criteria reviewed.
      ok: true
    - who: 보호자에게
      icon: me
      en: She hasn't met PACU discharge criteria per Aldrete.
      ok: false
      fix: She isn't ready for discharge from the recovery room yet. We're still checking a few things.
    why: Aldrete, criteria 같은 말은 가족에게 어려워요. 아직 나갈 준비가 덜 됐고 확인 중이라고 말해요.

### 뉘앙스 12·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-score
    - w-criteria
    who: 신규 간호사에게 · 퇴실 전 평가
    icon: speech
    before:
    - 'Let''s '
    - eyeball her and send her
    - ' before we call the floor.'
    options:
    - score her against the criteria
    - eyeball her and send her
    - jump to the transfer form
    answer: score her against the criteria
    notes:
      score her against the criteria: 정해진 기준으로 점수를 매긴 뒤 연락하자는 말이에요.
      eyeball her and send her: 눈대중으로 보내자는 말이라 기준을 건너뛰어요.
      jump to the transfer form: 평가 전에 서류부터 쓰자는 말이에요.
    ko: 병동에 연락하기 전에 기준에 맞춰 점수를 매겨 봅시다.
    why: 퇴실은 눈대중이 아니라 평가 기준과 오더·기관 절차에 따라 정해요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-score
    - w-criteria
    who: 동료에게 · 퇴실 전 평가
    icon: speech
    before:
    - 'Let''s '
    - eyeball her and send her
    - ' before we call the floor.'
    options:
    - score her against the criteria
    - eyeball her and send her
    - jump to the transfer form
    answer: score her against the criteria
    notes:
      score her against the criteria: 정해진 기준으로 점수를 매긴 뒤 연락하자는 말이에요.
      eyeball her and send her: 눈대중으로 보내자는 말이라 기준을 건너뛰어요.
      jump to the transfer form: 평가 전에 서류부터 쓰자는 말이에요.
    ko: 병동에 연락하기 전에 기준에 맞춰 점수를 매겨 봅시다.
    why: 퇴실은 눈대중이 아니라 평가 기준과 오더·기관 절차에 따라 정해요.

### order 12 — B와 같음
지금:
  ko Aldrete 평가 순서 · why 함께 시작해 활동·호흡, 순환·의식·산소포화도를 차례로 매기고 마취과에 확인해요.
  - Not yet — let's score her Aldrete together first. | 아직요, 먼저 함께 Aldrete 점수를 매겨요 | 시작
  - We'll start with activity and breathing from that scale. | 그 척도의 활동과 호흡부터 해요 | 항목1
  - Next come circulation, consciousness, and oxygen saturation. | 이어서 순환, 의식, 산소포화도예요 | 항목2
  - With all five scored, we'll take the total to anesthesia. | 다섯 항목을 매기면 합계를 마취과에 가져가요 | 확인

## 13. 각성 흥분 관찰
- persona: Tyler Nguyen (24y / Male) · mood panic · 각성 중 혼란과 흥분 · 소리치며 몸부림친다 · role patient
- tagline: Get these off me — I have to leave, let me go!
- brief: 각성 흥분을 보이는 환자를 안전하게 진정시키세요.
- goals: ['각성 흥분을 인지하고 안전을 확보한다', '환자를 진정시키며 재지남한다']
- keyPhrases: ["You're safe — your surgery is over.", "I'm right here, let me help you settle.", 'Try to relax and take a slow breath with me.']

### 13.0 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: You're safe — your surgery is over.
  ko: 안전해요 — 수술은 끝났어요.
  chunks: You're safe / — your surgery / is over / .
  goal: 1 · tag: 안전 안내 · icon: shield
  why: "surgery is over"처럼 사실을 주면 흥분한 환자가 상황을 붙잡을 수 있어요.
  distractorsKo: ['잠에서 깨고 계신 거예요.', '안전해요 — 저는 간호사예요.']
  blank: surgery ← ['pillow', 'bedrail', 'stretcher', 'surgery']
  decoy: — your gown
    decoy@0: — your gown — your surgery is over.
    decoy@1: You're safe — your gown is over.
    decoy@2: You're safe — your surgery — your gown.
검토 B가 본 옛 값:
  en: You're safe — your surgery is over.
  ko: 안전해요 — 수술은 끝났어요.
  chunks: You're safe / — your surgery / is over / .
  goal: 1 · tag: 안전 안내 · icon: shield
  why: "surgery is over"처럼 사실을 주면 흥분한 환자가 상황을 붙잡을 수 있어요.
  distractorsKo: ['잠에서 깨고 계신 거예요.', '안전해요 — 여기는 회복실이에요.']
  blank: surgery ← ['pillow', 'bedrail', 'stretcher', 'surgery']
  decoy: — your gown

### 13.3 — B와 다른 필드: decoy
지금:
  en: I know you're scared — let me check your oxygen.
  ko: 무서우신 거 알아요 — 산소 수치부터 볼게요.
  chunks: I know / you're scared / — let me check / your oxygen / .
  goal: 1 · tag: 산소 확인 · icon: monitor
  why: 흥분은 산소가 모자라서 올 수도 있어요. 두려움을 알아준 뒤 산소부터 확인해요.
  distractorsKo: ['무서우신 거 알아요 — 산소를 조금 더 드릴게요.', '아프신 거 알아요 — 산소 수치부터 볼게요.']
  blank: scared ← ['billable', 'scared', 'washable', 'stackable']
  decoy: by the seaside
    decoy@0: by the seaside you're scared — let me check your oxygen.
    decoy@1: I know by the seaside — let me check your oxygen.
    decoy@2: I know you're scared by the seaside your oxygen.
    decoy@3: I know you're scared — let me check by the seaside.
검토 B가 본 옛 값:
  en: I know you're scared — let me check your oxygen.
  ko: 무서우신 거 알아요 — 산소 수치부터 볼게요.
  chunks: I know / you're scared / — let me check / your oxygen / .
  goal: 1 · tag: 산소 확인 · icon: monitor
  why: 흥분은 산소가 모자라서 올 수도 있어요. 두려움을 알아준 뒤 산소부터 확인해요.
  distractorsKo: ['무서우신 거 알아요 — 산소를 조금 더 드릴게요.', '아프신 거 알아요 — 산소 수치부터 볼게요.']
  blank: scared ← ['billable', 'scared', 'washable', 'stackable']
  decoy: the ceiling lights

## 14. 각성 지연 회복 — seed 바뀜, 전부 실음
- persona: Paula Reyes (PACU RN / Female) · mood worried · 신중하고 관찰적 · 그동안의 상태를 차분히 묻는다 · role colleague
- tagline: I'm back from my break — is she awake yet?
- brief: 각성이 지연되는 환자를 감시하고 원인을 살피세요.
- goals: ['각성 지연을 감시한다', '원인을 탐색하고 팀에 알린다']
- keyPhrases: ["Her emergence is slower than we'd expect.", "Let's check for residual anesthetic or other causes.", "I'll keep stimulating her and watching closely."]
- 바뀐 seed 필드: tagline, persona.speakingStyle
  - 옛 persona: PACU RN / Female · worried · 신중하고 관찰적 · 상태를 차분히 전한다
  - 옛 tagline: She's still not fully waking up — her emergence is slower than expected, let's keep monitoring.

### 14.0 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Her emergence is slower than we'd expect.
  ko: 각성이 예상보다 느려요.
  chunks: Her emergence / is slower / than we'd expect / .
  goal: 1 · tag: 지연 보고 · icon: monitor
  why: "than we'd expect"로 기준이 팀의 예상이라는 점을 드러내요.
  distractorsKo: ['맥박이 예상보다 느려요.', '각성이 아까보다 더뎌요.']
  blank: emergence ← ['healing', 'digestion', 'emergence', 'swelling']
  decoy: than the clock
    decoy@0: than the clock is slower than we'd expect.
    decoy@1: Her emergence than the clock than we'd expect.
    decoy@2: Her emergence is slower than the clock.
검토 B가 본 옛 값:
  en: Her emergence is slower than we'd expect.
  ko: 각성이 예상보다 느려요.
  chunks: Her emergence / is slower / than we'd expect / .
  goal: 1 · tag: 지연 보고 · icon: monitor
  why: "than we'd expect"로 기준이 팀의 예상이라는 점을 드러내요.
  distractorsKo: ['지금 깨우는 중이에요.', '각성이 아까보다 더뎌요.']
  blank: emergence ← ['healing', 'digestion', 'emergence', 'swelling']
  decoy: than the clock

### 14.1 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Let's check for residual anesthetic or other causes.
  ko: 잔류 마취제나 다른 원인이 있는지 확인합시다.
  chunks: Let's check / for residual anesthetic / or other causes / .
  goal: 2 · tag: 원인 확인 · icon: magnify
  why: "or other causes"로 가능성을 열어 둬요. 남은 마취제는 투약 기록을 보고 마취과에 물어요.
  distractorsKo: ['다른 원인이 있는지 동공도 살펴봅시다.', '잔류 마취제를 확인하며 호흡도 같이 봅시다.']
  blank: anesthetic ← ['paperwork', 'laundry', 'handwriting', 'anesthetic']
  decoy: her magazine
    decoy@0: her magazine for residual anesthetic or other causes.
    decoy@1: Let's check her magazine or other causes.
    decoy@2: Let's check for residual anesthetic her magazine.
검토 B가 본 옛 값:
  en: Let's check for residual anesthetic or other causes.
  ko: 잔류 마취제나 다른 원인이 있는지 확인합시다.
  chunks: Let's check / for residual anesthetic / or other causes / .
  goal: 2 · tag: 원인 확인 · icon: magnify
  why: "or other causes"로 가능성을 열어 둬요. 남은 마취제는 투약 기록을 보고 마취과에 물어요.
  distractorsKo: ['확인한 내용을 마취과에 차례로 전합시다.', '잔류 마취제를 확인하며 호흡도 같이 봅시다.']
  blank: anesthetic ← ['paperwork', 'laundry', 'handwriting', 'anesthetic']
  decoy: her magazine

### 14.2 (keyPhrase) — B와 다른 필드: chunks, distractorsKo
지금:
  en: I'll keep stimulating her and watching closely.
  ko: 계속 자극을 주고 면밀히 지켜볼게요.
  chunks: I'll keep / stimulating her / and watching closely / .
  goal: 1 · tag: 자극 지속 · icon: bell
  why: "keep"과 "watching"을 이어 말해 지켜보기가 끊기지 않는다고 알려요.
  distractorsKo: ['계속 자극을 주고 고개도 바로 둘게요.', '남은 약은 자극 반응을 늦추곤 해요.']
  blank: watching ← ['billing', 'parking', 'watching', 'printing']
  decoy: and the crossword
    decoy@0: and the crossword stimulating her and watching closely.
    decoy@1: I'll keep and the crossword and watching closely.
    decoy@2: I'll keep stimulating her and the crossword.
검토 B가 본 옛 값:
  en: I'll keep stimulating her and watching closely.
  ko: 계속 자극을 주고 면밀히 지켜볼게요.
  chunks: I'll keep stimulating / her / and watching closely / .
  goal: 1 · tag: 자극 지속 · icon: bell
  why: "keep"과 "watching"을 이어 말해 지켜보기가 끊기지 않는다고 알려요.
  distractorsKo: ['계속 자극을 주고 이름도 불러 볼게요.', '남은 약은 자극 반응을 늦추곤 해요.']
  blank: watching ← ['billing', 'parking', 'watching', 'printing']
  decoy: and the crossword

### 14.3 — B와 다른 필드: distractorsKo
지금:
  en: Let's rule out low sugar or leftover anesthetic.
  ko: 저혈당이나 남은 마취제를 배제해 봅시다.
  chunks: Let's rule out / low sugar / or leftover anesthetic / .
  goal: 2 · tag: 배제 확인 · icon: lab
  why: "rule out"은 가능한 원인을 하나씩 지워 간다는 뜻이에요.
  distractorsKo: ['저혈당을 배제한 뒤 체온도 재어 봅시다.', '남은 마취제를 배제하고 보온도 해 줍시다.']
  blank: sugar ← ['ceiling', 'sugar', 'shelf', 'chair']
  decoy: or leftover tape
    decoy@0: or leftover tape low sugar or leftover anesthetic.
    decoy@1: Let's rule out or leftover tape or leftover anesthetic.
    decoy@2: Let's rule out low sugar or leftover tape.
검토 B가 본 옛 값:
  en: Let's rule out low sugar or leftover anesthetic.
  ko: 저혈당이나 남은 마취제를 배제해 봅시다.
  chunks: Let's rule out / low sugar / or leftover anesthetic / .
  goal: 2 · tag: 배제 확인 · icon: lab
  why: "rule out"은 가능한 원인을 하나씩 지워 간다는 뜻이에요.
  distractorsKo: ['저혈당을 배제한 뒤 체온도 재어 봅시다.', '남은 마취제 얘기는 마취과와 나눕시다.']
  blank: sugar ← ['ceiling', 'sugar', 'shelf', 'chair']
  decoy: or leftover tape

### 14.4 — B와 다른 필드: distractorsKo
지금:
  en: I'll update anesthesia now — she's not waking up.
  ko: 지금 마취과에 알릴게요 — 깨어나지 않고 있어요.
  chunks: I'll update / anesthesia / now / — she's not waking up / .
  goal: 2 · tag: 마취과 보고 · icon: pager
  why: 더 지켜보다 알리지 않고 지금 알려요. 본 것을 뒤에 한마디로 붙여요.
  distractorsKo: ['지금 마취과에 알릴게요 — 호흡이 느려지고 있어요.', '지금 마취과에 알릴게요 — 혈압도 떨어져요.']
  blank: waking ← ['signing', 'dressing', 'waking', 'lining']
  decoy: — the printer
    decoy@0: — the printer anesthesia now — she's not waking up.
    decoy@1: I'll update — the printer now — she's not waking up.
    decoy@2: I'll update anesthesia — the printer — she's not waking up.
    decoy@3: I'll update anesthesia now — the printer.
검토 B가 본 옛 값:
  en: I'll update anesthesia now — she's not waking up.
  ko: 지금 마취과에 알릴게요 — 깨어나지 않고 있어요.
  chunks: I'll update / anesthesia / now / — she's not waking up / .
  goal: 2 · tag: 마취과 보고 · icon: pager
  why: 더 지켜보다 알리지 않고 지금 알려요. 본 것을 뒤에 한마디로 붙여요.
  distractorsKo: ['지금 마취과에 알릴게요 — 호흡이 느려지고 있어요.', '지금 마취과에 알릴게요 — 자극에 늦게 반응해요.']
  blank: waking ← ['signing', 'dressing', 'waking', 'lining']
  decoy: — the printer

### 뉘앙스 14·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-wake
    cue: 이름을 불러서는 반응이 없고 어깨를 흔들면 잠깐 눈을 뜹니다.
    scale:
    - She wakes and answers when I call her.
    - She only wakes when I shake her shoulder.
    - She doesn't respond to voice or touch at all.
    answerAt: 1
    why: 어떤 자극에 어떻게 반응하는지를 말하면 각성 정도가 분명해져요. 가운데 말이 지금 본 모습이에요.
    example: She only wakes when I shake her shoulder.
    exKo: 어깨를 흔들어야만 깨요.

### 뉘앙스 14·1 context — B와 같음
지금:
    kind: context
    words:
    - w-emergence
    word: emergence
    ko: 각성
    scenes:
    - who: 동료 간호사에게
      icon: speech
      en: Emergence is taking longer than usual for her.
      ok: true
    - who: 보호자에게
      icon: me
      en: Her emergence from anesthesia is delayed.
      ok: false
      fix: She's taking longer than usual to wake up. We're watching her and letting the anesthesia team know.
    - who: 차트 기록
      icon: pencil
      en: Delayed emergence; anesthesia updated.
      ok: true
    why: emergence는 가족에게 '응급'처럼 들릴 수 있어요. 가족에게는 wake up으로 풀어 말해요.

### 뉘앙스 14·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-check
    - w-sugar
    who: 동료에게 · 다음 할 일
    icon: speech
    before:
    - 'I''ll '
    - wait it out quietly
    - ' and watch her closely.'
    options:
    - wait it out quietly
    - keep it to myself
    - check her blood sugar
    answer: check her blood sugar
    notes:
      wait it out quietly: 확인 없이 기다리기만 하는 말이에요.
      keep it to myself: 알리지 않고 혼자 두면 도움이 늦어져요.
      check her blood sugar: 원인 가운데 하나를 직접 확인하겠다는 말이에요.
    ko: 혈당을 확인하고 면밀히 지켜볼게요.
    why: 깨는 게 느릴 때는 기다리기만 하지 않고 확인할 것을 확인해요(오더·기관 지침에 따라).

### order 14 — B와 같음
지금:
  ko 각성 지연 대응 순서 · why 바로 알리고 깨워 보면서, 호흡을 먼저 본 뒤 혈당을 확인해 전해요.
  - Not yet — I'm letting anesthesia know right now. | 아직요, 지금 마취과에 알릴게요 | 알림
  - Until they arrive, I'll keep calling her name and squeezing her hand. | 오실 때까지 이름을 부르며 손을 쥐어 볼게요 | 자극
  - Between those calls, I'll check her breathing and blood sugar. | 부르는 사이에 호흡과 혈당을 볼게요 | 확인
  - I'll give them those findings with her drug record. | 그 소견과 투약 기록을 전할게요 | 보고

## 15. 무호흡 발생 — seed 바뀜, 전부 실음
- persona: Jordan Blake (PACU RN / Male) · mood panic · 위기 대응형 · 달려와 무엇을 할지 짧게 묻는다 · role colleague
- tagline: I heard her alarm — what do you need?
- brief: 회복 중 무호흡이 발생한 환자에게 즉시 대응하세요.
- goals: ['무호흡을 즉시 인지한다', '환기를 지원하며 팀을 소집한다']
- keyPhrases: ["No respiratory effort — I'm starting bag-mask ventilation.", 'Call anesthesia and get the airway cart.', "Let's check for a reversible cause."]
- 바뀐 seed 필드: tagline, persona.speakingStyle
  - 옛 persona: PACU RN / Male · panic · 위기 대응형 · 다급히 지시한다
  - 옛 tagline: She's stopped breathing — no respiratory effort, I'm bagging her now, call anesthesia!

### 15.0 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: No respiratory effort — I'm starting bag-mask ventilation.
  ko: 호흡 노력이 없어요 — 백마스크 환기를 시작할게요.
  chunks: No respiratory effort / — I'm starting / bag-mask ventilation / .
  goal: 1 · tag: 환기 시작 · icon: siren
  why: 본 것과 지금 하는 일을 이어 말해 팀이 바로 맞춰 움직여요.
  distractorsKo: ['호흡이 멎으면 산소는 금방 떨어지게 돼요.', '입술이 파래요 — 백마스크 환기를 시작할게요.']
  blank: ventilation ← ['bandaging', 'ventilation', 'lifting', 'dressing']
  decoy: — the parking lot
    decoy@0: — the parking lot — I'm starting bag-mask ventilation.
    decoy@1: No respiratory effort — the parking lot bag-mask ventilation.
    decoy@2: No respiratory effort — I'm starting — the parking lot.
검토 B가 본 옛 값:
  en: No respiratory effort — I'm starting bag-mask ventilation.
  ko: 호흡 노력이 없어요 — 백마스크 환기를 시작할게요.
  chunks: No respiratory effort / — I'm starting / bag-mask ventilation / .
  goal: 1 · tag: 환기 시작 · icon: siren
  why: 본 것과 지금 하는 일을 이어 말해 팀이 바로 맞춰 움직여요.
  distractorsKo: ['호흡이 멎으면 산소는 금방 떨어지게 돼요.', '호흡 노력이 없어요 — 환기하며 가슴 오르는지 볼게요.']
  blank: ventilation ← ['bandaging', 'ventilation', 'lifting', 'dressing']
  decoy: — the parking lot

### 15.1 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Call anesthesia and get the airway cart.
  ko: 마취과를 부르고 기도 카트를 가져오세요.
  chunks: Call anesthesia / and get / the airway cart / .
  goal: 2 · tag: 호출·카트 · icon: pager
  why: 부를 곳과 가져올 물건을 한 번에 말해 지체를 줄여요.
  distractorsKo: ['기도 카트를 제 오른쪽으로 가져오세요.', '마취과를 부를 때 무호흡이라고 하세요.']
  blank: airway ← ['laundry', 'airway', 'meal', 'trash']
  decoy: the rooftop
    decoy@0: the rooftop and get the airway cart.
    decoy@1: Call anesthesia the rooftop the airway cart.
    decoy@2: Call anesthesia and get the rooftop.
검토 B가 본 옛 값:
  en: Call anesthesia and get the airway cart.
  ko: 마취과를 부르고 기도 카트를 가져오세요.
  chunks: Call anesthesia / and get / the airway cart / .
  goal: 2 · tag: 호출·카트 · icon: pager
  why: 부를 곳과 가져올 물건을 한 번에 말해 지체를 줄여요.
  distractorsKo: ['가져온 기도 카트는 제 오른쪽에 대세요.', '마취과를 부를 때 무호흡이라고 하세요.']
  blank: airway ← ['laundry', 'airway', 'meal', 'trash']
  decoy: the rooftop

### 15.2 (keyPhrase) — B와 다른 필드: chunks, decoy, distractorsKo
지금:
  en: Let's check for a reversible cause.
  ko: 되돌릴 수 있는 원인이 있는지 확인합시다.
  chunks: Let's / check for / a reversible cause / .
  goal: 2 · tag: 원인 점검 · icon: magnify
  why: "reversible"은 고치면 되돌릴 수 있는 원인을 먼저 찾자는 말이에요. 환기는 계속해요.
  distractorsKo: ['남은 근이완제도 원인 후보로 올립시다.', '원인을 확인하면서 시각도 적읍시다.']
  blank: reversible ← ['washable', 'distant', 'billable', 'reversible']
  decoy: under the printer
    decoy@0: under the printer check for a reversible cause.
    decoy@1: Let's under the printer a reversible cause.
    decoy@2: Let's check for under the printer.
검토 B가 본 옛 값:
  en: Let's check for a reversible cause.
  ko: 되돌릴 수 있는 원인이 있는지 확인합시다.
  chunks: Let's check / for a reversible / cause / .
  goal: 2 · tag: 원인 점검 · icon: magnify
  why: "reversible"은 고치면 되돌릴 수 있는 원인을 먼저 찾자는 말이에요. 환기는 계속해요.
  distractorsKo: ['남은 근이완제도 원인 후보로 올립시다.', '찾은 원인을 마취과와 맞춰 봅시다.']
  blank: reversible ← ['washable', 'distant', 'billable', 'reversible']
  decoy: for a printed

### 15.3 — B와 다른 필드: distractorsKo
지금:
  en: She's still not breathing — I'll keep bagging her.
  ko: 아직 숨을 안 쉬어요 — 제가 계속 백을 짤게요.
  chunks: She's still not breathing / — I'll keep / bagging her / .
  goal: 1 · tag: 백 환기 유지 · icon: siren
  why: 환자 상태와 내가 맡은 일을 말하면, 동료는 나머지 일을 맡으면 된다는 걸 알아요.
  distractorsKo: ['제가 백을 짜는 동안 턱도 계속 들고 있을게요.', '아직 맥박이 약해요 — 제가 계속 백을 짤게요.']
  blank: breathing ← ['breathing', 'eating', 'walking', 'singing']
  decoy: — the coffee
    decoy@0: — the coffee — I'll keep bagging her.
    decoy@1: She's still not breathing — the coffee bagging her.
    decoy@2: She's still not breathing — I'll keep — the coffee.
검토 B가 본 옛 값:
  en: She's still not breathing — I'll keep bagging her.
  ko: 아직 숨을 안 쉬어요 — 제가 계속 백을 짤게요.
  chunks: She's still not breathing / — I'll keep / bagging her / .
  goal: 1 · tag: 백 환기 유지 · icon: siren
  why: 환자 상태와 내가 맡은 일을 말하면, 동료는 나머지 일을 맡으면 된다는 걸 알아요.
  distractorsKo: ['제가 백을 짜는 동안 턱도 계속 들고 있을게요.', '아직 깨어나지 않아요 — 제가 계속 백을 짤게요.']
  blank: breathing ← ['breathing', 'eating', 'walking', 'singing']
  decoy: — the coffee

### 15.4 — B와 다른 필드: 없음
지금:
  en: Can you call anesthesia and bring the code cart?
  ko: 마취과를 부르고 응급 카트를 가져와 주시겠어요?
  chunks: Can you call / anesthesia / and bring / the code cart / ?
  goal: 2 · tag: 응급 카트 요청 · icon: pager
  why: 앞에 있는 사람에게 바로 부탁하면 누가 할지 분명해요. 여럿이면 이름을 불러요.
  distractorsKo: ['마취과를 부르면서 숨이 멎었다고 해 주시겠어요?', '응급 카트를 침대 발치에 대 주시겠어요?']
  blank: code ← ['code', 'linen', 'gown', 'food']
  decoy: the wallpaper
    decoy@0: the wallpaper anesthesia and bring the code cart?
    decoy@1: Can you call the wallpaper and bring the code cart?
    decoy@2: Can you call anesthesia the wallpaper the code cart?
    decoy@3: Can you call anesthesia and bring the wallpaper?

### 뉘앙스 15·0 pair — B와 같음
지금:
    kind: pair
    words:
    - w-call
    - w-bring
    - w-cart
    - w-code
    - w-start
    pairs:
    - - someone call
      - for help
    - - bring
      - the code cart
    - - start
      - bagging
    decoys:
    - to effort
    why: for help는 누군가를 부를 때, bring은 물건을 가져올 때, start는 처치를 시작할 때 붙어요.

### 뉘앙스 15·1 context — B와 다름
지금:
    kind: context
    words:
    - w-breathe
    word: breathing
    ko: 숨쉬기
    scenes:
    - who: 동료 간호사에게
      icon: speech
      en: She isn't breathing, which means no air is going in or out of her lungs right now.
      ok: false
      fix: She's not breathing — call anesthesia!
    - who: 보호자에게
      icon: me
      en: She isn't breathing on her own right now, so we're breathing for her. We've called for help.
      ok: true
    - who: 차트 기록
      icon: pencil
      en: Not breathing; bag-mask ventilation started.
      ok: true
    why: 보호자에게는 풀어 말하는 게 맞지만, 동료는 not breathing만으로 바로 알아들어요. 위기에는 설명보다 할 일을 붙여요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-breathe
    word: breathing
    ko: 숨쉬기
    scenes:
    - who: 동료 간호사에게
      icon: speech
      en: She isn't breathing, which means no air is going in or out of her lungs right now.
      ok: false
      fix: She's not breathing — start bagging!
    - who: 보호자에게
      icon: me
      en: She isn't breathing on her own right now, so we're breathing for her. We've called for help.
      ok: true
    - who: 차트 기록
      icon: pencil
      en: Not breathing; bag-mask ventilation started.
      ok: true
    why: 보호자에게는 풀어 말하는 게 맞지만, 동료는 not breathing만으로 바로 알아들어요. 위기에는 설명보다 할 일을 붙여요.

### 뉘앙스 15·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-bring
    - w-cart
    - w-code
    who: 동료에게 · 위기 분담
    icon: speech
    before:
    - ''
    - Maybe someone could get
    - ' the code cart — now!'
    options:
    - Jin, bring
    - Maybe someone could get
    - Maybe we should find
    answer: Jin, bring
    notes:
      Jin, bring: 이름을 불러 맡기면 누가 할지 분명해요.
      Maybe someone could get: maybe가 붙으면 안 해도 되는 말처럼 들려요.
      Maybe we should find: 요청이 아니라 의논처럼 들려요.
    ko: 진 선생님, 응급 카트 가져오세요 — 지금요!
    why: 위기에는 한 사람을 지목해 분명하게 맡겨요.

### order 15 — B와 다름
지금:
  ko 무호흡 대응 순서 · why 혼자 숨을 넣으며 호출과 카트를 맡기고, 도구를 갖춘 뒤 환기가 되는지 함께 봐요.
  - She's not breathing — I'm starting to bag her now. | 숨을 안 쉬어요, 지금 제가 백을 짜기 시작할게요 | 환기
  - While I bag her, call anesthesia and get the airway cart. | 제가 백을 짜는 동안 마취과를 부르고 기도 카트를 가져와 주세요 | 호출
  - From that cart, hand me suction and an oral airway. | 그 카트에서 흡인기와 구강 기도기를 건네주세요 | 준비
  - With those ready, watch her chest rise and saturation with me. | 갖춰지면 가슴 움직임과 산소포화도를 함께 봐 주세요 | 확인
검토 B가 본 옛 order:
  ko 무호흡 대응 순서 · why 혼자 숨을 넣으며 호출과 카트를 맡기고, 도구를 갖춘 뒤 환기가 되는지 함께 봐요.
  - She's not breathing — I'm bagging her now. | 숨을 안 쉬어요, 지금 제가 백을 짤게요 | 환기
  - While I bag her, call anesthesia and get the airway cart. | 제가 백을 짜는 동안 마취과를 부르고 기도 카트를 가져와 주세요 | 호출
  - From that cart, hand me suction and an oral airway. | 그 카트에서 흡인기와 구강 기도기를 건네주세요 | 준비
  - With those ready, watch her chest rise and saturation with me. | 갖춰지면 가슴 움직임과 산소포화도를 함께 봐 주세요 | 확인

## 16. 후두경련 재발 — seed 바뀜, 전부 실음
- persona: Vanessa Ortiz (PACU RN / Female) · mood panic · 위기에 집중 · 급박하게 묻고 시키는 대로 움직인다 · role colleague
- tagline: I've got the bag and mask on her, but something's wrong — what is it?
- brief: 후두경련이 재발한 환자에게 즉시 대응하세요.
- goals: ['후두경련을 즉시 인지한다', '양압 환기로 대응하고 팀을 소집한다']
- keyPhrases: ["I think she's in laryngospasm — apply positive pressure now.", 'Call anesthesia and prep for medication.', 'Perform a jaw thrust and get the airway open.']
- 바뀐 seed 필드: tagline, persona.speakingStyle, keyPhrases
  - 옛 persona: PACU RN / Female · panic · 위기에 집중 · 급박하게 외친다
  - 옛 tagline: She's laryngospasming again — I can't move air, let's do positive pressure and call for help!
  - 옛 keyPhrases: ["She's in laryngospasm — apply positive pressure now.", 'Call anesthesia and prep for medication.', 'Perform a jaw thrust and get the airway open.']

### 16.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: I think she's in laryngospasm — apply positive pressure now.
  ko: 후두경련 같아요 — 지금 양압을 걸어 주세요.
  chunks: I think / she's in laryngospasm / — apply positive pressure / now / .
  goal: 1 · tag: 추정·양압 · icon: siren
  why: "I think"로 짐작임을 밝히고 할 일을 바로 말해요. 꼭 맞는 마스크로 산소를 주며 압을 걸고, 세게 짜지는 않아요.
  distractorsKo: ['후두경련 같아요 — 사람을 더 불러 주세요.', '포화도가 뚝 떨어져요 — 지금 양압을 걸어 주세요.']
  blank: laryngospasm ← ['packaging', 'documentation', 'handwriting', 'laryngospasm']
  decoy: she's in the brochure
    decoy@0: she's in the brochure she's in laryngospasm — apply positive pressure now.
    decoy@1: I think she's in the brochure — apply positive pressure now.
    decoy@2: I think she's in laryngospasm she's in the brochure now.
    decoy@3: I think she's in laryngospasm — apply positive pressure she's in the brochure.
검토 B가 본 옛 값:
  en: She's in laryngospasm — apply positive pressure now.
  ko: 후두경련이에요 — 지금 양압을 적용하세요.
  chunks: She's in laryngospasm / — apply positive / pressure now / .
  goal: 1 · tag: 양압 적용 · icon: siren
  why: 상태 이름을 먼저 말하면 왜 양압이 필요한지 바로 알아요.
  distractorsKo: ['후두경련이에요 — 양압 마스크를 맞추세요.', '후두경련은 성대가 닫혀 버리는 상태예요.']
  blank: laryngospasm ← ['hypothermia', 'retention', 'isolation', 'laryngospasm']
  decoy: — adjust the pillow

### 16.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Call anesthesia and prep for medication.
  ko: 마취과를 부르고 투약을 준비하세요.
  chunks: Call anesthesia / and prep / for medication / .
  goal: 2 · tag: 호출·투약 준비 · icon: pager
  why: 약과 용량은 마취과가 정해요. "prep for"는 오면 바로 줄 수 있게 물품을 갖춰 두라는 말이에요.
  distractorsKo: ['마취과를 부르면서 문도 여세요.', '마취과를 부르고 흡인기도 켜 주세요.']
  blank: medication ← ['medication', 'visiting', 'laundry', 'bedtime']
  decoy: for the printer
    decoy@0: for the printer and prep for medication.
    decoy@1: Call anesthesia for the printer for medication.
    decoy@2: Call anesthesia and prep for the printer.

### 16.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Perform a jaw thrust and get the airway open.
  ko: 턱을 밀어 올리고 기도를 여세요.
  chunks: Perform / a jaw thrust / and get / the airway open / .
  goal: 2 · tag: 턱 밀기 · icon: bandage
  why: 자세와 목표("airway open")를 이어 말해 무엇을 위해 하는지 분명해요.
  distractorsKo: ['턱을 밀어 올린 채 가슴을 보세요.', '턱을 밀며 공기 소리를 들으세요.']
  blank: airway ← ['gown', 'airway', 'splint', 'drawer']
  decoy: a coat hanger
    decoy@0: a coat hanger a jaw thrust and get the airway open.
    decoy@1: Perform a coat hanger and get the airway open.
    decoy@2: Perform a jaw thrust a coat hanger the airway open.
    decoy@3: Perform a jaw thrust and get a coat hanger.
검토 B가 본 옛 값:
  en: Perform a jaw thrust and get the airway open.
  ko: 턱을 밀어 올리고 기도를 여세요.
  chunks: Perform a jaw / thrust / and get / the airway open / .
  goal: 2 · tag: 턱 밀기 · icon: bandage
  why: 자세와 목표("airway open")를 이어 말해 무엇을 위해 하는지 분명해요.
  distractorsKo: ['턱을 밀어 올린 채 가슴을 보세요.', '턱을 밀며 공기 소리를 들으세요.']
  blank: airway ← ['gown', 'airway', 'splint', 'drawer']
  decoy: a coat hanger

### 16.3 — B와 다른 필드: distractorsKo
지금:
  en: She's not moving any air — let's apply positive pressure.
  ko: 공기가 전혀 안 통해요 — 양압을 걸어 봅시다.
  chunks: She's not moving / any air / — let's apply / positive pressure / .
  goal: 1 · tag: 환기 불가 · icon: speaker
  why: 공기가 안 통한다는 것을 먼저 말하고, 마스크를 든 동료와 함께 할 일을 말해요.
  distractorsKo: ['얼굴이 파래지고 있어요 — 양압을 걸어 봅시다.', '양압을 걸면서 공기가 들어가는지 들읍시다.']
  blank: pressure ← ['pressure', 'posture', 'heat', 'ice']
  decoy: positive feedback
    decoy@0: positive feedback any air — let's apply positive pressure.
    decoy@1: She's not moving positive feedback — let's apply positive pressure.
    decoy@2: She's not moving any air positive feedback positive pressure.
    decoy@3: She's not moving any air — let's apply positive feedback.
검토 B가 본 옛 값:
  en: She's not moving any air — let's apply positive pressure.
  ko: 공기가 전혀 안 통해요 — 양압을 걸어 봅시다.
  chunks: She's not moving / any air / — let's apply / positive pressure / .
  goal: 1 · tag: 환기 불가 · icon: speaker
  why: 공기가 안 통한다는 것을 먼저 말하고, 마스크를 든 동료와 함께 할 일을 말해요.
  distractorsKo: ['공기가 전혀 안 통해요 — 산소를 최대로 올립시다.', '양압을 걸면서 공기가 들어가는지 들읍시다.']
  blank: pressure ← ['pressure', 'posture', 'heat', 'ice']
  decoy: positive feedback

### 16.4 — B와 다른 필드: distractorsKo
지금:
  en: Let's call the team and get ready for medication.
  ko: 팀을 부르고 투약을 준비합시다.
  chunks: Let's call / the team / and get ready / for medication / .
  goal: 2 · tag: 팀 호출 · icon: pager
  why: 호출과 준비를 함께 말해 도움과 약이 같이 도착하게 해요.
  distractorsKo: ['팀을 부르면서 상황을 알립시다.', '팀을 부르고 응급 카트도 댑시다.']
  blank: team ← ['mattress', 'team', 'kitchen', 'valet']
  decoy: the doormat
    decoy@0: the doormat the team and get ready for medication.
    decoy@1: Let's call the doormat and get ready for medication.
    decoy@2: Let's call the team the doormat for medication.
    decoy@3: Let's call the team and get ready the doormat.
검토 B가 본 옛 값:
  en: Let's call the team and get ready for medication.
  ko: 팀을 부르고 투약을 준비합시다.
  chunks: Let's call / the team / and get ready / for medication / .
  goal: 2 · tag: 팀 호출 · icon: pager
  why: 호출과 준비를 함께 말해 도움과 약이 같이 도착하게 해요.
  distractorsKo: ['팀을 부르면서 상황을 알립시다.', '팀을 부르고 백을 계속 짭시다.']
  blank: team ← ['mattress', 'team', 'kitchen', 'valet']
  decoy: the doormat

### 뉘앙스 16·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-airway
    cue: 백을 짜도 가슴이 전혀 올라오지 않아요. 도움이 당장 필요해요.
    scale:
    - She sounds a little hoarse.
    - I hear a high-pitched sound when she breathes in.
    - I can't move any air — I need help now!
    answerAt: 2
    why: 높은 소리가 나면 일부 막힘일 수 있지만, 공기가 전혀 안 통하면 소리도 사라질 수 있어 가장 급해요.
    example: I can't move any air — I need help now!
    exKo: 공기가 전혀 안 통해요 — 지금 도움이 필요해요!

### 뉘앙스 16·1 context — B와 같음
지금:
    kind: context
    words:
    - w-laryngospasm
    word: laryngospasm
    ko: 후두경련
    scenes:
    - who: 보호자에게
      icon: me
      en: Her vocal cords have tightened. It's called laryngospasm, and the team is treating it now.
      ok: true
    - who: 동료 간호사에게
      icon: speech
      en: She has a laryngospasm, which is when the vocal cords clamp shut and keep air from getting in.
      ok: false
      fix: Laryngospasm — I need hands in here!
    - who: 차트 기록
      icon: pencil
      en: Laryngospasm on emergence; positive pressure applied.
      ok: true
    why: 뜻풀이는 가족에게 필요한 것이에요. 동료에게는 상태 이름과 필요한 것만 말해야 빨라요.

### 뉘앙스 16·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-call
    - w-anesthesia
    who: 마스크를 잡은 동료에게 · 할 일 알리기
    icon: speech
    before:
    - ''
    - I'll see what I can do
    - .
    options:
    - I'll see what I can do
    - I'm calling anesthesia now
    - Should I maybe call someone
    answer: I'm calling anesthesia now
    notes:
      I'll see what I can do: 무엇을 하겠다는 것인지 알 수 없어요.
      I'm calling anesthesia now: 누가 부르는지 분명해서 동료는 마스크에만 집중할 수 있어요.
      Should I maybe call someone: 급한 순간에 되묻는 말이라 호출이 늦어져요.
    ko: 지금 마취과를 부를게요.
    why: 급할 때는 지금 무엇을 하는지 소리 내어 분명하게 말해요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-call
    - w-anesthesia
    who: 도움을 외치는 동료에게 · 대답
    icon: speech
    before:
    - ''
    - I'll see what I can do
    - .
    options:
    - I'll see what I can do
    - I'm calling anesthesia now
    - Should I maybe call someone
    answer: I'm calling anesthesia now
    notes:
      I'll see what I can do: 무엇을 하겠다는 것인지 알 수 없어요.
      I'm calling anesthesia now: 맡은 일을 지금 한다고 분명히 되받아요.
      Should I maybe call someone: 급한 순간에 되묻는 말이라 호출이 늦어져요.
    ko: 지금 마취과를 부를게요.
    why: 도움을 외치면 무엇을 지금 하는지 소리 내어 답해요.

### order 16 — B와 다름
지금:
  ko 후두경련 대응 순서 · why 무엇 같은지 답하며 도움을 부르고, 턱을 밀어 올려 양압을 주면서 약 물품도 갖춰 둬요.
  - I think it's laryngospasm — I'm calling for help, keep that mask sealed. | 후두경련 같아요, 도움을 부를 테니 마스크를 밀착해 주세요 | 호출
  - With help coming, I'll do a jaw thrust for you. | 도움이 오니 제가 턱을 밀어 올릴게요 | 자세
  - While I hold that thrust, give steady positive pressure. | 턱을 유지하는 동안 일정한 양압을 주세요 | 양압
  - With that pressure going, I'll ask a second nurse for medication supplies. | 압이 들어가는 동안 다른 간호사에게 약 물품을 부탁할게요 | 대비
검토 B가 본 옛 order:
  ko 후두경련 대응 순서 · why 무엇 같은지 답하며 도움을 부르고, 턱을 밀어 올려 양압을 주면서 약 물품도 갖춰 둬요.
  - I think it's laryngospasm — I'm calling for help, keep that mask sealed. | 후두경련 같아요, 도움을 부를 테니 마스크를 밀착해 주세요 | 호출
  - With help coming, I'll do a jaw thrust for you. | 도움이 오니 제가 턱을 밀어 올릴게요 | 자세
  - While I hold that thrust, squeeze steady positive pressure. | 턱을 유지하는 동안 일정한 양압을 주세요 | 양압
  - With that pressure going, I'll ask a second nurse for medication supplies. | 압이 들어가는 동안 다른 간호사에게 약 물품을 부탁할게요 | 대비

## 17. 재삽관 대비 — seed 바뀜, 전부 실음
- persona: Nathan Ford (PACU RN / Male) · mood worried · 침착하고 손이 빠름 · 상황을 묻고 맡은 일을 바로 한다 · role colleague
- tagline: I saw you wave me over — what's happening with her?
- brief: 재삽관이 필요할 수 있는 환자를 알아채고, 마취과를 부르며 준비하세요.
- goals: ['재삽관이 필요할 수 있는 징후를 알린다', '마취과를 부르고 기도 기구를 준비한다']
- keyPhrases: ["She can't protect her airway and is desaturating.", "Let's prepare for reintubation.", 'Call anesthesia and get the intubation kit ready.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, title, brief, goals, skills
  - 옛 persona: Anesthesiologist / Male · worried · 결단력 있고 신중 · 판단을 명확히 전한다
  - 옛 tagline: She's not protecting her airway and her sats keep falling — I think we need to reintubate.
  - 옛 brief: 회복 중 재삽관 필요성을 판단하고 팀에 연계하세요.
  - 옛 goals: ['재삽관 필요성을 판단한다', '기도를 확보하며 팀에 연계한다']

### 17.0 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: She can't protect her airway and is desaturating.
  ko: 기도를 보호하지 못하고 산소포화도가 떨어지고 있어요.
  chunks: She can't protect / her airway / and is desaturating / .
  goal: 1 · tag: 기도 위험 · icon: siren
  why: 기도를 못 지키는 것과 산소 저하를 함께 말하면, 왜 마취과를 불러야 하는지 바로 전해져요.
  distractorsKo: ['가래 소리가 나고 산소포화도가 떨어지고 있어요.', '기도를 보호하지 못하고 불러도 반응이 점점 줄어요.']
  blank: protect ← ['see', 'rest', 'protect', 'fold']
  decoy: and is printing
    decoy@0: and is printing her airway and is desaturating.
    decoy@1: She can't protect and is printing and is desaturating.
    decoy@2: She can't protect her airway and is printing.
검토 B가 본 옛 값:
  en: She can't protect her airway and is desaturating.
  ko: 기도를 보호하지 못하고 산소포화도가 떨어지고 있어요.
  chunks: She can't protect / her airway / and is desaturating / .
  goal: 1 · tag: 기도 위험 · icon: siren
  why: 기도를 못 지키는 것과 산소 저하를 함께 말하면, 왜 마취과를 불러야 하는지 바로 전해져요.
  distractorsKo: ['기도를 보호하는 반사가 수술 뒤에는 둔해져요.', '기도를 보호하지 못하고 불러도 반응이 점점 줄어요.']
  blank: protect ← ['see', 'rest', 'protect', 'fold']
  decoy: and is printing

### 17.1 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Let's prepare for reintubation.
  ko: 재삽관을 준비합시다.
  chunks: Let's prepare / for reintubation / .
  goal: 2 · tag: 재삽관 준비 · icon: gear
  why: 결정은 의사의 몫이고, 간호사는 바로 할 수 있게 갖춰 둬요.
  distractorsKo: ['삽관 전에 산소를 채웁시다.', '턱을 들어 줍시다.']
  blank: reintubation ← ['reeducation', 'retraining', 'registration', 'reintubation']
  decoy: for recycling
    decoy@0: for recycling for reintubation.
    decoy@1: Let's prepare for recycling.
검토 B가 본 옛 값:
  en: Let's prepare for reintubation.
  ko: 재삽관을 준비합시다.
  chunks: Let's prepare / for reintubation / .
  goal: 2 · tag: 재삽관 준비 · icon: gear
  why: 결정은 의사의 몫이고, 간호사는 바로 할 수 있게 갖춰 둬요.
  distractorsKo: ['재삽관 판단을 여쭙시다.', '환기를 이어 갑시다.']
  blank: reintubation ← ['reeducation', 'retraining', 'registration', 'reintubation']
  decoy: for recycling

### 17.2 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Call anesthesia and get the intubation kit ready.
  ko: 마취과를 부르고 삽관 키트를 준비하세요.
  chunks: Call anesthesia / and get / the intubation kit / ready / .
  goal: 2 · tag: 호출·키트 · icon: pager
  why: "intubation kit"는 삽관에 쓰는 물품을 모아 둔 묶음을 가리켜요.
  distractorsKo: ['마취과에 기도 상태도 바로 말하세요.', '마취과를 부르고 머리 위치를 맞추세요.']
  blank: intubation ← ['repair', 'intubation', 'shaving', 'visitor']
  decoy: the sewing kit
    decoy@0: the sewing kit and get the intubation kit ready.
    decoy@1: Call anesthesia the sewing kit the intubation kit ready.
    decoy@2: Call anesthesia and get the sewing kit ready.
    decoy@3: Call anesthesia and get the intubation kit the sewing kit.
검토 B가 본 옛 값:
  en: Call anesthesia and get the intubation kit ready.
  ko: 마취과를 부르고 삽관 키트를 준비하세요.
  chunks: Call anesthesia / and get / the intubation kit / ready / .
  goal: 2 · tag: 호출·키트 · icon: pager
  why: "intubation kit"는 삽관에 쓰는 물품을 모아 둔 묶음을 가리켜요.
  distractorsKo: ['마취과에 기도 상태도 바로 말하세요.', '마취과를 부르고 환기를 계속 도우세요.']
  blank: intubation ← ['repair', 'intubation', 'shaving', 'visitor']
  decoy: the sewing kit

### 17.3 — B와 다른 필드: 없음
지금:
  en: Her oxygen levels keep dropping despite the mask.
  ko: 마스크를 써도 산소 수치가 계속 떨어져요.
  chunks: Her oxygen levels / keep dropping / despite the mask / .
  goal: 1 · tag: 악화 보고 · icon: chartup
  why: "despite the mask"로 산소를 주는데도 나빠진다는 점이 급함을 알려요.
  distractorsKo: ['마스크를 써도 입술이 점점 파래져요.', '마스크를 써도 숨 쉬는 게 점점 얕아져요.']
  blank: oxygen ← ['noise', 'water', 'literacy', 'oxygen']
  decoy: despite the blanket
    decoy@0: despite the blanket keep dropping despite the mask.
    decoy@1: Her oxygen levels despite the blanket despite the mask.
    decoy@2: Her oxygen levels keep dropping despite the blanket.

### 17.4 — B와 다른 필드: distractorsKo
지금:
  en: Let's protect her airway before she gets worse.
  ko: 더 나빠지기 전에 기도를 보호합시다.
  chunks: Let's protect / her airway / before she gets worse / .
  goal: 2 · tag: 기도 선제 확보 · icon: shield
  why: "before"는 더 나빠지기 전에 움직이자는 말이에요.
  distractorsKo: ['기도를 보호하면서 산소를 더 올립시다.', '더 나빠지기 전에 입안을 흡인합시다.']
  blank: airway ← ['locker', 'clipboard', 'armrest', 'airway']
  decoy: before the movie
    decoy@0: before the movie her airway before she gets worse.
    decoy@1: Let's protect before the movie before she gets worse.
    decoy@2: Let's protect her airway before the movie.
검토 B가 본 옛 값:
  en: Let's protect her airway before she gets worse.
  ko: 더 나빠지기 전에 기도를 보호합시다.
  chunks: Let's protect / her airway / before she gets worse / .
  goal: 2 · tag: 기도 선제 확보 · icon: shield
  why: "before"는 더 나빠지기 전에 움직이자는 말이에요.
  distractorsKo: ['더 나빠지기 전에 산소를 더 올립시다.', '더 나빠지기 전에 입안을 흡인합시다.']
  blank: airway ← ['locker', 'clipboard', 'armrest', 'airway']
  decoy: before the movie

### 뉘앙스 17·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-oxygen
    cue: 마취과 선생님께 전해요. 산소포화도가 아까 잠깐 낮아졌다가 지금은 돌아왔고 환자는 기도를 잘 지키고 있어요.
    scale:
    - Her sats dipped briefly earlier.
    - Her sats are lower — can you look soon?
    - Her sats keep falling — I need you now.
    answerAt: 0
    why: 지난 일을 지금 급한 것처럼 말하지 않아요. 계속 떨어지고 있을 때는 마지막 말처럼 바로 와 달라고 해요.
    example: Her sats dipped briefly earlier.
    exKo: 아까 산소포화도가 잠깐 떨어졌어요.

### 뉘앙스 17·1 context — B와 같음
지금:
    kind: context
    words:
    - w-airway
    word: airway
    ko: 기도
    scenes:
    - who: 보호자에게
      icon: me
      en: She's having trouble keeping her airway open. The anesthesia doctor is being called.
      ok: true
    - who: 차트 기록
      icon: pencil
      en: Not protecting airway; anesthesia called.
      ok: true
    - who: 동료 간호사에게
      icon: speech
      en: Her airway, meaning the passage that carries air down to her lungs, isn't staying open by itself.
      ok: false
      fix: She's not protecting her airway — get the kit!
    why: airway가 무엇인지 동료에게 풀어 말하면 급한 말이 길어져요. 풀이는 가족에게, 동료에게는 임상 표현 그대로 말해요.

### 뉘앙스 17·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-kit
    - w-ready
    who: 도착한 마취과 의사에게 · 삽관 준비
    icon: speech
    before:
    - 'I have the kit ready. '
    - I'll put the tube in
    - '?'
    options:
    - I'll put the tube in
    - Shall I just start
    - What else do you need
    answer: What else do you need
    notes:
      I'll put the tube in: 삽관은 간호사가 맡는 일이 아니에요.
      Shall I just start: 무엇을 시작하겠다는 것인지 흐리고 지시 없이 나서는 말이에요.
      What else do you need: 준비를 알리고 다음 지시를 구해요.
    ko: 키트는 준비됐어요. 더 필요하신 게 있나요?
    why: 간호사는 장비를 갖추고 필요한 것을 물어 손을 보태요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-kit
    - w-ready
    who: 마취과 의사에게 · 삽관 준비
    icon: speech
    before:
    - 'I have the kit ready. '
    - I'll put the tube in
    - '?'
    options:
    - I'll put the tube in
    - Shall I just start
    - What else do you need
    answer: What else do you need
    notes:
      I'll put the tube in: 삽관은 간호사가 맡는 일이 아니에요.
      Shall I just start: 무엇을 시작하겠다는 것인지 흐리고 지시 없이 나서는 말이에요.
      What else do you need: 준비를 알리고 다음 지시를 구해요.
    ko: 키트는 준비됐어요. 더 필요하신 게 있나요?
    why: 간호사는 장비를 갖추고 필요한 것을 물어 손을 보태요.

### order 17 — B와 다름
지금:
  ko 재삽관 준비 순서 · why 무슨 일인지 먼저 알리고 호출과 장비를 맡긴 뒤, 그동안 환기하고 도착한 마취과에 전해요.
  - Her sats keep dropping, and she can't protect her airway. | 산소포화도가 계속 떨어지고 기도를 못 지켜요 | 상황
  - Call anesthesia about that, then get the intubation kit. | 그 일로 마취과를 부르고, 삽관 키트를 가져와 주세요 | 호출
  - While you get it, I'll keep ventilating her with the bag-mask. | 가져오시는 동안 제가 백마스크 환기를 이어 갈게요 | 환기
  - When anesthesia arrives, I'll report how she did on that bagging. | 마취과가 오면 그렇게 환기하는 동안 어땠는지 알릴게요 | 보고
검토 B가 본 옛 order:
  ko 재삽관 준비 순서 · why 무슨 일인지 먼저 알리고 호출과 장비를 맡긴 뒤, 그동안 환기하고 도착한 마취과에 전해요.
  - Her sats keep dropping, and she can't protect her airway. | 산소포화도가 계속 떨어지고 기도를 못 지켜요 | 상황
  - Call anesthesia about that, then get the intubation kit. | 그 일로 마취과를 부르고, 삽관 키트를 가져와 주세요 | 호출
  - While you get it, I'll keep ventilating her with the bag-mask. | 가져오시는 동안 제가 백마스크 환기를 이어 갈게요 | 환기
  - When anesthesia arrives, I'll report how she did on that bagging. | 마취과가 오면 그 환기에 어땠는지 알릴게요 | 보고

## 18. 마약 과다 호흡정지 — seed 바뀜, 전부 실음
- persona: Olivia Grant (신규 회복실간호사) · mood panic · 경험이 적어 크게 놀람 · 다급하게 상황을 알리고 도움을 청한다 · role colleague
- tagline: I gave him his pain medicine a few minutes ago, and now he won't wake up!
- brief: 마약 과다로 인한 호흡정지에 즉시 대응하세요.
- goals: ['마약성 호흡정지를 즉시 인지한다', '환기를 먼저 지원하고 프로토콜에 따라 naloxone을 투여한다']
- keyPhrases: ["He's stopped breathing after the opioids — bag him now.", 'Call the code team and give naloxone per protocol.', 'Keep ventilating until he responds.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, goals, keyPhrases
  - 옛 persona: PACU RN / Female · panic · 위기 대응 신속 · 다급히 명령한다
  - 옛 tagline: He's in respiratory arrest from the opioids — start bagging, give naloxone, call the code!
  - 옛 goals: ['마약성 호흡정지를 즉시 인지한다', 'naloxone 투여와 환기로 대응한다']
  - 옛 keyPhrases: ['Respiratory arrest from opioids — bag him now.', 'Give naloxone and call the code team.', 'Keep ventilating until he responds.']

### 18.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: He's stopped breathing after the opioids — bag him now.
  ko: 마약성 진통제를 맞은 뒤 숨이 멈췄어요 — 지금 백을 짜 주세요.
  chunks: He's stopped breathing / after the opioids / — bag him / now / .
  goal: 1 · tag: 호흡정지 환기 · icon: siren
  why: 본 것("stopped breathing")을 먼저 말하고, 언제부터인지를 뒤에 붙여요.
  distractorsKo: ['마약성 진통제를 맞은 뒤 입술이 파래졌어요 — 지금 백을 짜 주세요.', '가끔 헐떡이는 숨만 겨우 나와요 — 지금 백을 짜 주세요.']
  blank: opioids ← ['labels', 'staplers', 'opioids', 'drawers']
  decoy: after the bookshelf
    decoy@0: after the bookshelf after the opioids — bag him now.
    decoy@1: He's stopped breathing after the bookshelf — bag him now.
    decoy@2: He's stopped breathing after the opioids after the bookshelf now.
    decoy@3: He's stopped breathing after the opioids — bag him after the bookshelf.
검토 B가 본 옛 값:
  en: Respiratory arrest from opioids — bag him now.
  ko: 마약성 진통제로 인한 호흡정지예요 — 지금 백을 짜세요.
  chunks: Respiratory arrest / from opioids / — bag him now / .
  goal: 1 · tag: 호흡정지 환기 · icon: siren
  why: "bag him"은 백마스크로 환기하라는 짧은 현장 표현이에요.
  distractorsKo: ['마약성 진통제로 숨이 멈췄어요 — 마스크를 잡으세요.', '마약성 진통제는 숨쉬려는 신호를 약하게 해요.']
  blank: opioids ← ['vitamins', 'laxatives', 'opioids', 'antacids']
  decoy: — turn him now

### 18.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: Call the code team and give naloxone per protocol.
  ko: 코드팀을 부르고, 프로토콜에 따라 날록손을 주세요.
  chunks: Call / the code team / and give naloxone / per protocol / .
  goal: 2 · tag: 코드·날록손 · icon: pager
  why: 호출을 먼저 말해 약 때문에 도움이 늦어지지 않게 해요. 날록손은 오더나 프로토콜에 따라 줘요.
  distractorsKo: ['코드팀을 부르고, 제세동기를 가져와 주세요.', '코드팀을 부르고, 맥박이 잡히는지 봐 주세요.']
  blank: team ← ['linen', 'shelf', 'team', 'sink']
  decoy: the dress code
    decoy@0: the dress code the code team and give naloxone per protocol.
    decoy@1: Call the dress code and give naloxone per protocol.
    decoy@2: Call the code team the dress code per protocol.
    decoy@3: Call the code team and give naloxone the dress code.
검토 B가 본 옛 값:
  en: Give naloxone and call the code team.
  ko: 날록손을 주고 코드팀을 부르세요.
  chunks: Give naloxone / and call / the code team / .
  goal: 2 · tag: 투약·코드 · icon: pill
  why: 약은 처방과 프로토콜에 따라 주고, 호출은 동시에 해요.
  distractorsKo: ['날록손은 효과가 짧은 약이에요.', '날록손은 마약성 진통제의 작용을 막아요.']
  blank: team ← ['cart', 'word', 'team', 'status']
  decoy: and page the desk

### 18.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Keep ventilating until he responds.
  ko: 반응할 때까지 계속 환기하세요.
  chunks: Keep / ventilating / until he responds / .
  goal: 2 · tag: 환기 지속 · icon: redo
  why: "until he responds"로 멈추는 때를 정해 둬요. 여기서는 스스로 충분히 숨 쉬는 것을 말해요.
  distractorsKo: ['환기하는 동안 가슴을 계속 보세요.', '환기는 둘이서 번갈아 하세요.']
  blank: responds ← ['signs', 'votes', 'parks', 'responds']
  decoy: a postcard
    decoy@0: a postcard ventilating until he responds.
    decoy@1: Keep a postcard until he responds.
    decoy@2: Keep ventilating a postcard.

### 18.3 — B와 다른 필드: decoy, distractorsKo
지금:
  en: This is a respiratory arrest — call the code now.
  ko: 호흡정지예요 — 지금 코드를 부르세요.
  chunks: This is / a respiratory arrest / — call the code / now / .
  goal: 1 · tag: 코드 호출 · icon: pager
  why: 상태를 먼저 말하면 코드를 왜 부르는지 바로 전달돼요.
  distractorsKo: ['코드를 부르면서 환자 위치도 말하세요.', '맥박이 약해져요 — 지금 코드를 부르세요.']
  blank: code ← ['code', 'kitchen', 'valet', 'cafeteria']
  decoy: — the umbrella
    decoy@0: — the umbrella a respiratory arrest — call the code now.
    decoy@1: This is — the umbrella — call the code now.
    decoy@2: This is a respiratory arrest — the umbrella now.
    decoy@3: This is a respiratory arrest — call the code — the umbrella.
검토 B가 본 옛 값:
  en: This is a respiratory arrest — call the code now.
  ko: 호흡정지예요 — 지금 코드를 부르세요.
  chunks: This is / a respiratory arrest / — call the code / now / .
  goal: 1 · tag: 코드 호출 · icon: pager
  why: 상태를 먼저 말하면 코드를 왜 부르는지 바로 전달돼요.
  distractorsKo: ['코드를 부르면서 환자 위치도 말하세요.', '호흡정지예요 — 코드 부른 시각을 말하세요.']
  blank: code ← ['code', 'kitchen', 'valet', 'cafeteria']
  decoy: — the postcard

### 18.4 — B와 다른 필드: decoy, distractorsKo
지금:
  en: Keep bagging him while we give the ordered naloxone.
  ko: 처방된 날록손을 주는 동안 계속 백을 짜 주세요.
  chunks: Keep bagging him / while / we give / the ordered naloxone / .
  goal: 2 · tag: 투약·환기 · icon: pill
  why: 약을 주는 동안에도 환기를 멈추지 않아요. 날록손은 처방된 것을 줘요.
  distractorsKo: ['계속 백을 짜면서 가슴이 오르는지 봐 주세요.', '코드팀이 오는 동안 계속 백을 짜 주세요.']
  blank: bagging ← ['weighing', 'greeting', 'bagging', 'measuring']
  decoy: and the crayons
    decoy@0: and the crayons while we give the ordered naloxone.
    decoy@1: Keep bagging him and the crayons we give the ordered naloxone.
    decoy@2: Keep bagging him while and the crayons the ordered naloxone.
    decoy@3: Keep bagging him while we give and the crayons.
검토 B가 본 옛 값:
  en: Keep bagging him while we give the ordered naloxone.
  ko: 처방된 날록손을 주는 동안 계속 백을 짜 주세요.
  chunks: Keep bagging him / while / we give / the ordered naloxone / .
  goal: 2 · tag: 투약·환기 · icon: pill
  why: 약을 주는 동안에도 환기를 멈추지 않아요. 날록손은 처방된 것을 줘요.
  distractorsKo: ['계속 백을 짜면서 가슴이 오르는지 봐 주세요.', '날록손이 들어간 뒤에도 계속 백을 짜 주세요.']
  blank: bagging ← ['weighing', 'greeting', 'bagging', 'measuring']
  decoy: and the postcards

### 뉘앙스 18·0 pair — B와 같음
지금:
    kind: pair
    words:
    - w-call
    - w-code
    - w-keep
    - w-bag
    - w-arrest
    pairs:
    - - call
      - the code team
    - - keep
      - bagging him
    - - respiratory
      - arrest
    decoys:
    - arrested by
    why: call은 부를 팀, keep은 이어 갈 동작(-ing), respiratory arrest는 '호흡정지'라는 한 덩어리예요.

### 뉘앙스 18·1 context — B와 같음
지금:
    kind: context
    words:
    - w-respiratory
    - w-arrest
    word: respiratory
    ko: 호흡의
    scenes:
    - who: 동료 간호사에게
      icon: speech
      en: This is a respiratory arrest — I need the code team.
      ok: true
    - who: 보호자에게
      icon: me
      en: He's in respiratory arrest secondary to opioids.
      ok: false
      fix: He stopped breathing, so we're breathing for him, and the emergency team is here.
    - who: 차트 기록
      icon: pencil
      en: Respiratory arrest; bag-mask ventilation; code called.
      ok: true
    why: 가족에게 respiratory arrest secondary to…는 알아듣기 어려워요. 숨이 멎어 대신 숨을 넣어 주고 있다고 말해요.

### 뉘앙스 18·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-breathe
    who: 도착한 코드팀에게 · 상황 보고
    icon: speech
    before:
    - ''
    - He kind of dozed off
    - ' after the pain medicine.'
    options:
    - He stopped breathing
    - He kind of dozed off
    - He's been sleepy-ish
    answer: He stopped breathing
    notes:
      He stopped breathing: 가장 중요한 일을 첫마디에 분명히 말해요.
      He kind of dozed off: 잠든 것처럼 들려 급함이 안 전해져요.
      He's been sleepy-ish: 숨이 멎은 것을 말하지 않아요.
    ko: 진통제를 맞은 뒤 숨을 멈췄어요.
    why: 보고는 가장 위험한 사실을 먼저, 그다음 앞서 있었던 일을 말해요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-opioid
    who: 도착한 코드팀에게 · 상황 보고
    icon: speech
    before:
    - ''
    - He kind of dozed off
    - ' after the pain medicine.'
    options:
    - He stopped breathing
    - He kind of dozed off
    - He's been sleepy-ish
    answer: He stopped breathing
    notes:
      He stopped breathing: 가장 중요한 일을 첫마디에 분명히 말해요.
      He kind of dozed off: 잠든 것처럼 들려 급함이 안 전해져요.
      He's been sleepy-ish: 숨이 멎은 것을 말하지 않아요.
    ko: 진통제를 맞은 뒤 숨을 멈췄어요.
    why: 보고는 가장 위험한 사실을 먼저, 그다음 앞서 있었던 일을 말해요.

### order 18 — B와 같음
지금:
  ko 마약성 호흡정지 대응 순서 · why 환기와 코드 호출이 먼저이고, 처방된 길항제를 준 뒤에도 환기와 감시를 이어요.
  - He's not breathing — bag him while I call the code. | 숨을 안 쉬어요, 제가 코드를 부르는 동안 백을 짜 주세요 | 환기
  - With the code called, I'll get the ordered naloxone. | 코드를 불렀으니 처방된 날록손을 가져올게요 | 약
  - Once that's given, keep ventilating until he breathes well. | 약이 들어가면 잘 숨쉴 때까지 환기를 이어 가 주세요 | 지속
  - After he does, we'll watch for that sedation coming back. | 숨을 쉬면 진정이 다시 오는지 지켜봐요 | 감시

## 19. 각성 지연 원인 위기 — seed 바뀜, 전부 실음
- persona: Ellen Ross (PACU RN / Female) · mood worried · 침착하지만 긴박 · 상황을 빠르게 묻고 바로 돕는다 · role colleague
- tagline: I just came on shift — how's he doing?
- brief: 각성이 심각하게 지연된 환자의 원인을 긴급히 파악하세요.
- goals: ['심각한 각성 지연을 위기로 인지한다', '원인을 긴급히 탐색하고 팀에 알린다']
- keyPhrases: ["He's unresponsive well past expected emergence.", "Let's check glucose, oxygen, and residual drugs.", 'Call anesthesia and escalate immediately.']
- 바뀐 seed 필드: tagline, persona.speakingStyle
  - 옛 persona: PACU RN / Female · worried · 침착하지만 긴박 · 상황을 빠르게 정리한다
  - 옛 tagline: He should be awake by now but he's completely unresponsive — something's wrong, let's investigate fast.

### 19.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: He's unresponsive well past expected emergence.
  ko: 예상 각성 시점을 훨씬 지났는데 반응이 없어요.
  chunks: He's unresponsive / well past / expected emergence / .
  goal: 1 · tag: 반응 없음 · icon: siren
  why: 예상 시점을 기준으로 말해야 이상이라는 것이 분명해져요.
  distractorsKo: ['반응이 없는 환자는 기도가 가장 먼저예요.', '예상 각성 시점을 훨씬 지났는데 호흡도 얕아요.']
  blank: unresponsive ← ['washable', 'stackable', 'refundable', 'unresponsive']
  decoy: expected visiting
    decoy@0: expected visiting well past expected emergence.
    decoy@1: He's unresponsive expected visiting expected emergence.
    decoy@2: He's unresponsive well past expected visiting.

### 19.1 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Let's check glucose, oxygen, and residual drugs.
  ko: 혈당, 산소, 잔류 약물을 확인합시다.
  chunks: Let's check / glucose / , oxygen / , and residual drugs / .
  goal: 2 · tag: 원인 점검 · icon: lab
  why: 흔한 원인 셋이에요. 산소부터 확인하고, 남은 약은 투약 기록을 보고 마취과에 물어요.
  distractorsKo: ['뇌 문제도 원인 후보로 올립시다.', '혈당을 재는 동안 호흡수를 셉시다.']
  blank: glucose ← ['posture', 'spelling', 'footwear', 'glucose']
  decoy: , and seating
    decoy@0: , and seating glucose, oxygen, and residual drugs.
    decoy@1: Let's check, and seating, oxygen, and residual drugs.
    decoy@2: Let's check glucose, and seating, and residual drugs.
    decoy@3: Let's check glucose, oxygen, and seating.
검토 B가 본 옛 값:
  en: Let's check glucose, oxygen, and residual drugs.
  ko: 혈당, 산소, 잔류 약물을 확인합시다.
  chunks: Let's check / glucose / , oxygen / , and residual drugs / .
  goal: 2 · tag: 원인 점검 · icon: lab
  why: 흔한 원인 셋이에요. 산소부터 확인하고, 남은 약은 투약 기록을 보고 마취과에 물어요.
  distractorsKo: ['뇌 문제도 원인 후보로 올립시다.', '혈당과 산소를 확인하며 수치를 전합시다.']
  blank: glucose ← ['posture', 'spelling', 'footwear', 'glucose']
  decoy: , and seating

### 19.2 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Call anesthesia and escalate immediately.
  ko: 마취과를 부르고 바로 상급자에게도 알리세요.
  chunks: Call anesthesia / and escalate / immediately / .
  goal: 2 · tag: 상급자 알림 · icon: pager
  why: "escalate immediately"는 기다리지 않고 윗선까지 알리라는 말이에요.
  distractorsKo: ['마취과를 부르고 동공 반응도 봐 주세요.', '마취과에 무반응이라고 먼저 말하세요.']
  blank: escalate ← ['rehearse', 'translate', 'escalate', 'vacuum']
  decoy: and decorate
    decoy@0: and decorate and escalate immediately.
    decoy@1: Call anesthesia and decorate immediately.
    decoy@2: Call anesthesia and escalate and decorate.
검토 B가 본 옛 값:
  en: Call anesthesia and escalate immediately.
  ko: 마취과를 부르고 바로 상급자에게도 알리세요.
  chunks: Call anesthesia / and escalate / immediately / .
  goal: 2 · tag: 상급자 알림 · icon: pager
  why: "escalate immediately"는 기다리지 않고 윗선까지 알리라는 말이에요.
  distractorsKo: ['마취과를 부르면서 기도를 지켜 주세요.', '마취과에 무반응이라고 먼저 말하세요.']
  blank: escalate ← ['rehearse', 'translate', 'escalate', 'vacuum']
  decoy: and decorate

### 19.3 — B와 다른 필드: blank
지금:
  en: His glucose and oxygen levels both look normal.
  ko: 혈당과 산소 수치 모두 정상으로 보여요.
  chunks: His glucose / and oxygen levels / both look normal / .
  goal: 2 · tag: 수치 정상 · icon: chartup
  why: "look normal"은 그 두 항목에 대한 말일 뿐, 반응 없음은 여전히 문제예요.
  distractorsKo: ['저혈당과 저산소는 각성을 늦출 수 있어요.', '혈당과 산소 수치를 방금 불러 드렸어요.']
  blank: normal ← ['folded', 'scheduled', 'normal', 'padded']
  decoy: look blurry
    decoy@0: look blurry and oxygen levels both look normal.
    decoy@1: His glucose look blurry both look normal.
    decoy@2: His glucose and oxygen levels look blurry.
검토 B가 본 옛 값:
  en: His glucose and oxygen levels both look normal.
  ko: 혈당과 산소 수치 모두 정상으로 보여요.
  chunks: His glucose / and oxygen levels / both look normal / .
  goal: 2 · tag: 수치 정상 · icon: chartup
  why: "look normal"은 그 두 항목에 대한 말일 뿐, 반응 없음은 여전히 문제예요.
  distractorsKo: ['저혈당과 저산소는 각성을 늦출 수 있어요.', '혈당과 산소 수치를 방금 불러 드렸어요.']
  blank: normal ← ['absent', 'high', 'normal', 'low']
  decoy: look blurry

### 19.4 — B와 다른 필드: distractorsKo
지금:
  en: Let's escalate now and call for backup.
  ko: 지금 상급자에게도 알리고 지원을 요청합시다.
  chunks: Let's escalate now / and call / for backup / .
  goal: 1 · tag: 지원 요청 · icon: siren
  why: "now"로 지원 요청을 뒤로 미루지 않는다고 분명히 해요.
  distractorsKo: ['지원을 요청하면서 체온도 다시 재 봅시다.', '지금 상급자에게도 알리고 응급 카트를 가져옵시다.']
  blank: backup ← ['backup', 'furniture', 'a signature', 'visitors']
  decoy: a grocery list
    decoy@0: a grocery list and call for backup.
    decoy@1: Let's escalate now a grocery list for backup.
    decoy@2: Let's escalate now and call a grocery list.
검토 B가 본 옛 값:
  en: Let's escalate now and call for backup.
  ko: 지금 상급자에게도 알리고 지원을 요청합시다.
  chunks: Let's escalate now / and call / for backup / .
  goal: 1 · tag: 지원 요청 · icon: siren
  why: "now"로 지원 요청을 뒤로 미루지 않는다고 분명히 해요.
  distractorsKo: ['지원을 요청하면서 기도를 계속 지킵시다.', '지원이 오면 누가 뭘 할지 미리 나눕시다.']
  blank: backup ← ['backup', 'furniture', 'a signature', 'visitors']
  decoy: a grocery list

### 뉘앙스 19·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-unresponsive
    cue: 예상 시점이 지났는데 불러도 건드려도 반응이 없어요.
    scale:
    - Let's give him a bit more time and see.
    - Let's recheck him again in a little while.
    - He's still unresponsive — I need anesthesia now.
    answerAt: 2
    why: 깨어날 때가 지났는데 반응이 없으면 더 기다리지 않고 바로 알려요.
    example: He's still unresponsive — I need anesthesia now.
    exKo: 아직 반응이 없어요 — 지금 마취과가 필요해요.

### 뉘앙스 19·1 context — B와 같음
지금:
    kind: context
    words:
    - w-unresponsive
    word: unresponsive
    ko: 반응이 없는
    scenes:
    - who: 보호자에게
      icon: me
      en: He's unresponsive right now, which means he isn't waking when we call him. We're getting the doctor.
      ok: true
    - who: 차트 기록
      icon: pencil
      en: Pt unresponsive to voice; anesthesia called.
      ok: true
    - who: 동료 간호사에게
      icon: speech
      en: He's unresponsive, by which I mean he doesn't wake up or react when I talk to him or touch him.
      ok: false
      fix: He's still unresponsive — get anesthesia now!
    why: 가족에게는 unresponsive의 뜻을 붙여 주지만, 동료에게 뜻풀이를 하면 호출이 늦어져요.

### 뉘앙스 19·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-glucose
    who: 동료에게 · 확인 결과 전하기
    icon: speech
    before:
    - 'Glucose and oxygen look normal, '
    - so he's fine
    - .
    options:
    - so he's fine
    - but he's still not responding
    - so we can relax
    answer: but he's still not responding
    notes:
      so he's fine: 두 수치가 정상이어도 반응이 없는 문제는 남아요.
      but he's still not responding: 정상 수치와 남은 문제를 함께 전해요.
      so we can relax: 원인을 모르는데 긴장을 늦추자는 말이에요.
    ko: 혈당과 산소는 정상인데 아직 반응이 없어요.
    why: 수치가 정상이어도 반응이 없으면 다른 원인을 계속 찾아야 해요.

### order 19 — B와 같음
지금:
  ko 원인 모를 각성 지연 대응 순서 · why 먼저 부르고 기도를 지키며, 호흡과 혈당을 확인해 도착한 팀에 전해요.
  - He's still unresponsive — I'm calling anesthesia and holding his airway. | 아직 반응이 없어요, 마취과를 부르고 기도를 지킬게요 | 호출
  - While I hold it, I'm reading his saturation off the monitor. | 기도를 지키며 모니터의 산소포화도를 읽을게요 | 호흡
  - With that number noted, could you check his glucose next? | 그 수치를 봤으니 다음은 혈당을 재 주시겠어요? | 혈당
  - They'll get both values and his drug list from me. | 두 수치와 투약 목록을 제가 전할게요 | 보고

## 20. 순환 허탈 발생 — seed 바뀜, 전부 실음
- persona: Aaron Webb (신규 회복실간호사) · mood panic · 경험이 적어 당황함 · 모니터를 보며 어떻게 할지 묻는다 · role colleague
- tagline: His monitor won't stop alarming — should I silence it?
- brief: 회복 중 순환 허탈이 발생한 환자에게 즉시 대응하세요.
- goals: ['순환 허탈을 즉시 인지한다', '소생 중재를 시작하고 팀을 소집한다']
- keyPhrases: ["His pressure has crashed — he's collapsing.", 'Call the code, get help, and start fluids now.', "Let's find the cause while we resuscitate."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, keyPhrases
  - 옛 persona: PACU RN / Male · panic · 위기 지휘형 · 긴박하게 지시한다
  - 옛 tagline: His pressure just crashed and he's barely perfusing — we're heading into circulatory collapse, call the code!
  - 옛 keyPhrases: ["His pressure has crashed — he's collapsing.", 'Start fluids, call the code, and get help now.', "Let's find the cause while we resuscitate."]

### 20.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: His pressure has crashed — he's collapsing.
  ko: 혈압이 급격히 떨어졌어요 — 순환 허탈이 오고 있어요.
  chunks: His pressure / has crashed / — he's collapsing / .
  goal: 1 · tag: 급격 저하 · icon: siren
  why: "crashed"와 "collapsing"을 이어 말해 지금 위급하다는 점이 전해져요.
  distractorsKo: ['낮은 혈압은 뇌로 가는 피를 눈에 띄게 줄여요.', '혈압이 급격히 떨어졌어요 — 안색이 잿빛이에요.']
  blank: pressure ← ['pressure', 'mood', 'weight', 'appetite']
  decoy: — he's printing
    decoy@0: — he's printing has crashed — he's collapsing.
    decoy@1: His pressure — he's printing — he's collapsing.
    decoy@2: His pressure has crashed — he's printing.

### 20.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: Call the code, get help, and start fluids now.
  ko: 코드를 부르고, 도움을 요청하고, 지금 수액을 시작하세요.
  chunks: Call the code / , get help / , and start fluids / now / .
  goal: 2 · tag: 코드·수액 · icon: pager
  why: "call the code"는 병원 응급팀을 부르는 말이에요. 부르기를 먼저 말하고, 수액은 부르는 일과 동시에 오더나 프로토콜대로 시작해요.
  distractorsKo: ['코드를 부르고, 도움을 요청하고, 제세동기를 가져오세요.', '코드를 부르고, 침대 옆을 비우고, 지금 수액을 시작하세요.']
  blank: fluids ← ['curtains', 'visitors', 'fluids', 'shelves']
  decoy: , and the teapot
    decoy@0: , and the teapot, get help, and start fluids now.
    decoy@1: Call the code, and the teapot, and start fluids now.
    decoy@2: Call the code, get help, and the teapot now.
    decoy@3: Call the code, get help, and start fluids, and the teapot.
검토 B가 본 옛 값:
  en: Start fluids, call the code, and get help now.
  ko: 수액을 시작하고, 코드를 부르고, 지금 도움을 요청하세요.
  chunks: Start fluids / , call the code / , and get help / now / .
  goal: 2 · tag: 수액·코드 · icon: pill
  why: "call the code"는 병원 응급팀을 부른다는 표현이에요. 수액은 처방과 프로토콜을 따라요.
  distractorsKo: ['혈압 붕괴는 여러 장기의 손상을 아주 빠르게 불러와요.', '순환 허탈은 수액만으로는 풀리지 않는 때도 있어요.']
  blank: fluids ← ['meals', 'visitors', 'fluids', 'lotion']
  decoy: , move the chair

### 20.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's find the cause while we resuscitate.
  ko: 소생시키면서 원인을 찾읍시다.
  chunks: Let's find / the cause / while we resuscitate / .
  goal: 2 · tag: 원인 탐색 · icon: magnify
  why: "while we resuscitate"로 처치를 멈추지 않고 원인을 함께 찾아요.
  distractorsKo: ['소생시키면서 역할을 나눕시다.', '소생시키면서 반응을 살핍시다.']
  blank: resuscitate ← ['retire', 'rehearse', 'resuscitate', 'repaint']
  decoy: while we vacation
    decoy@0: while we vacation the cause while we resuscitate.
    decoy@1: Let's find while we vacation while we resuscitate.
    decoy@2: Let's find the cause while we vacation.

### 20.3 — B와 다른 필드: distractorsKo
지금:
  en: His pressure is crashing — I need help in here now.
  ko: 혈압이 급격히 떨어지고 있어요 — 지금 여기 도움이 필요해요.
  chunks: His pressure / is crashing / — I need help / in here now / .
  goal: 1 · tag: 도움 호출 · icon: pager
  why: "in here now"로 어디에 언제 필요한지 바로 알려요.
  distractorsKo: ['급격한 혈압 저하는 의식까지 흐리게 만드는 법이죠.', '맥박이 점점 약해지고 있어요 — 지금 여기 도움이 필요해요.']
  blank: help ← ['rest', 'help', 'mail', 'paint']
  decoy: — the stamps
    decoy@0: — the stamps is crashing — I need help in here now.
    decoy@1: His pressure — the stamps — I need help in here now.
    decoy@2: His pressure is crashing — the stamps in here now.
    decoy@3: His pressure is crashing — I need help — the stamps.
검토 B가 본 옛 값:
  en: His pressure is crashing — I need help in here now.
  ko: 혈압이 급격히 떨어지고 있어요 — 지금 여기 도움이 필요해요.
  chunks: His pressure / is crashing / — I need help / in here now / .
  goal: 1 · tag: 도움 호출 · icon: pager
  why: "in here now"로 어디에 언제 필요한지 바로 알려요.
  distractorsKo: ['급격한 혈압 저하는 의식까지 흐리게 만드는 법이죠.', '혈압이 급격히 떨어지고 있어요 — 맥박이 점점 약해져요.']
  blank: help ← ['rest', 'help', 'mail', 'paint']
  decoy: — the stamps

### 20.4 — B와 다른 필드: distractorsKo
지금:
  en: Let's call for backup and start the ordered fluids.
  ko: 지원을 요청하고 처방된 수액을 시작합시다.
  chunks: Let's call / for backup / and start / the ordered fluids / .
  goal: 2 · tag: 지원·수액 · icon: siren
  why: 부르기를 먼저 말해요. 수액은 처방된 것을 시작해요.
  distractorsKo: ['지원을 요청하고 응급 카트를 가져옵시다.', '지원을 요청하면서 지금 혈압도 말합시다.']
  blank: backup ← ['visitors', 'a mirror', 'backup', 'signatures']
  decoy: a birthday card
    decoy@0: a birthday card for backup and start the ordered fluids.
    decoy@1: Let's call a birthday card and start the ordered fluids.
    decoy@2: Let's call for backup a birthday card the ordered fluids.
    decoy@3: Let's call for backup and start a birthday card.
검토 B가 본 옛 값:
  en: Let's call for backup and start the ordered fluids.
  ko: 지원을 요청하고 처방된 수액을 시작합시다.
  chunks: Let's call / for backup / and start / the ordered fluids / .
  goal: 2 · tag: 지원·수액 · icon: siren
  why: 부르기를 먼저 말해요. 수액은 처방된 것을 시작해요.
  distractorsKo: ['지원을 요청하고 맥박을 계속 지켜봅시다.', '지원을 요청하면서 지금 혈압도 말합시다.']
  blank: backup ← ['visitors', 'a mirror', 'backup', 'signatures']
  decoy: a birthday card

### 뉘앙스 20·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-crash
    - w-help
    cue: 혈압이 순식간에 떨어졌지만 맥박은 아직 잡혀요.
    scale:
    - His pressure's a bit on the low side.
    - His pressure is crashing — I need help now!
    - We've lost his pulse — start compressions!
    answerAt: 1
    why: 맥박이 있는 급격한 저혈압과 맥박이 없는 상황은 말이 달라요. 지금은 급락을 알리고 도움을 불러요.
    example: His pressure is crashing — I need help now!
    exKo: 혈압이 급격히 떨어져요 — 지금 도와주세요!

### 뉘앙스 20·1 context — B와 다름
지금:
    kind: context
    words:
    - w-pressure
    word: pressure
    ko: 혈압
    scenes:
    - who: 도우러 온 동료에게
      icon: speech
      en: His blood pressure, the force that pushes blood around his body, has dropped a great deal.
      ok: false
      fix: His pressure is crashing — get in here!
    - who: 보호자에게
      icon: me
      en: His blood pressure dropped suddenly. The team is working on him right now.
      ok: true
    - who: 차트 기록
      icon: pencil
      en: Pressure dropped acutely; code team called.
      ok: true
    why: 보호자에게는 쉬운 말이 맞지만, 동료에게 blood pressure의 뜻까지 말할 시간은 없어요. 급락과 필요한 것을 바로 말해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-pressure
    word: pressure
    ko: 혈압
    scenes:
    - who: 동료 간호사에게
      icon: speech
      en: His blood pressure, the force that pushes blood around his body, has dropped a great deal.
      ok: false
      fix: His pressure is crashing — get in here!
    - who: 보호자에게
      icon: me
      en: His blood pressure dropped suddenly. The team is working on him right now.
      ok: true
    - who: 차트 기록
      icon: pencil
      en: Pressure dropped acutely; code team called.
      ok: true
    why: 보호자에게는 쉬운 말이 맞지만, 동료에게 blood pressure의 뜻까지 말할 시간은 없어요. 급락과 필요한 것을 바로 말해요.

### 뉘앙스 20·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-fluid
    - w-start
    who: 동료에게 · 지시 분담
    icon: speech
    before:
    - ''
    - Could somebody maybe
    - ' start the fluids the doctor ordered?'
    options:
    - Could somebody maybe
    - Is anyone free to
    - Min, can you
    answer: Min, can you
    notes:
      Could somebody maybe: 누가 할지 정해지지 않아요.
      Is anyone free to: 여유 있는 사람을 찾는 말이라 늦어질 수 있어요.
      Min, can you: 이름을 불러 맡겨 누가 하는지 분명해요.
    ko: 민 선생님, 처방된 수액 시작해 주실래요?
    why: 위기에는 이름을 불러 맡기고, 시작했다는 대답을 받아요.

### order 20 — B와 같음
지금:
  ko 순환 허탈 대응 순서 · why 알람을 끄지 않고 코드부터 부르게 한 뒤, 맥박을 보고 처방 수액을 주며 팀에 알려요.
  - Don't silence it — his pressure crashed, so call the code. | 끄지 마세요, 혈압이 급락했으니 코드를 불러 주세요 | 호출
  - With the code called, I'm checking his pulse. | 코드를 불렀으니 맥박을 볼게요 | 맥박
  - Now stay on that pulse while I run the ordered fluids. | 이제 그 맥박을 계속 봐 주세요, 제가 처방 수액을 올릴게요 | 수액
  - When the team arrives, I'll report his pressure and those fluids. | 팀이 오면 혈압과 수액을 알릴게요 | 보고

