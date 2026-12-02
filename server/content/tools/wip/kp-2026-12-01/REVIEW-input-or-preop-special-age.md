# or-preop-special-age — 검토 B를 거치지 않은 값 (독립 리뷰 입력)

각 항목: 상황 번호.문장 번호, 바뀐 필드, 지금 값 전부, 검토 B가 본 옛 값.
decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
바뀐 문장 42개, 바뀐 order 6장.


## 0. 노인 청력 고려 소통
- persona: Walter Boyd (76y / Male) · role: patient
- tagline: I can't hear you too well, honey — could you say that a little louder and look at me?
- brief: 청력이 저하된 노인 환자와 눈을 맞추고 천천히 또박또박 확인하며 수술 전 안내를 진행하세요.
- goals: ['청력 저하를 배려해 명확하게 소통한다', '수술 전 안내를 이해했는지 확인한다']
- keyPhrases: ['Let me face you so you can see my lips.', "I'll speak slowly and check that you understand.", 'Please tell me if you need me to repeat anything.']

### 0.4 — 바뀐 필드: chunks
지금:
  en: Can you tell me in your own words what we just talked about?
  ko: 방금 말씀드린 내용을 본인 말로 다시 말씀해 주시겠어요?
  chunks: Can you tell me / in your own words / what / we just talked about / ?
  goal: 2 · tag: 본인 말 확인 · icon: bulb
  why: in your own words는 고개만 끄덕이는 대답이 아니라 환자가 스스로 설명하게 해, 이해를 확인하는 질문이에요.
  distractorsKo: ['방금 말씀드린 내용을 본인 말로 다시 적어 주시겠어요?', '어제 말씀드린 내용을 본인 말로 다시 말씀해 주시겠어요?']
  blank: own ← ['first', 'own', 'best', 'short']
  decoy: in one word
    decoy@0: in one word in your own words what we just talked about?
    decoy@1: Can you tell me in one word what we just talked about?
    decoy@2: Can you tell me in your own words in one word we just talked about?
    decoy@3: Can you tell me in your own words what in one word?
검토 B가 본 옛 값:
  en: Can you tell me in your own words what we just talked about?
  ko: 방금 말씀드린 내용을 본인 말로 다시 말씀해 주시겠어요?
  chunks: Can you tell me / in your own words / what we just / talked about / ?
  goal: 2 · tag: 본인 말 확인 · icon: bulb
  why: in your own words는 고개만 끄덕이는 대답이 아니라 환자가 스스로 설명하게 해, 이해를 확인하는 질문이에요.
  distractorsKo: ['방금 말씀드린 내용을 본인 말로 다시 적어 주시겠어요?', '어제 말씀드린 내용을 본인 말로 다시 말씀해 주시겠어요?']
  blank: own ← ['first', 'own', 'best', 'short']
  decoy: in one word

### 0.5 — 바뀐 필드: chunks
지금:
  en: I'll write it down if that's easier for you.
  ko: 그게 더 편하시면 적어드릴게요.
  chunks: I'll write it down / if / that's easier / for you / .
  goal: 2 · tag: 적어 주기 · icon: pencil
  why: if that's easier for you는 선택권을 환자에게 넘겨, 글이 더 편한 환자가 거절하기 쉽게 해요.
  distractorsKo: ['그게 더 편하시면 그려드릴게요.', '그게 더 편하시면 읽어드릴게요.']
  blank: write ← ['draw', 'sign', 'write', 'turn']
  decoy: if you prefer
    decoy@0: if you prefer if that's easier for you.
    decoy@1: I'll write it down if you prefer that's easier for you.
    decoy@2: I'll write it down if if you prefer for you.
    decoy@3: I'll write it down if that's easier if you prefer.
검토 B가 본 옛 값:
  en: I'll write it down if that's easier for you.
  ko: 그게 더 편하시면 적어드릴게요.
  chunks: I'll write / it down / if that's easier / for you / .
  goal: 2 · tag: 적어 주기 · icon: pencil
  why: if that's easier for you는 선택권을 환자에게 넘겨, 글이 더 편한 환자가 거절하기 쉽게 해요.
  distractorsKo: ['그게 더 편하시면 그려드릴게요.', '그게 더 편하시면 읽어드릴게요.']
  blank: write ← ['draw', 'sign', 'write', 'turn']
  decoy: if you prefer

## 1. 소아 보호자 동반 안내
- persona: Melissa Grant (소아 환자 어머니) · role: family
- tagline: Can I stay with my son until he falls asleep? He's really scared without me.
- brief: 소아 환자의 보호자에게 마취 유도까지 동반 가능 여부와 절차를 안내하세요.
- goals: ['보호자 동반 절차를 명확히 안내한다', '보호자의 불안을 낮추고 협조를 얻는다']
- keyPhrases: ["You can stay with him until he's asleep.", "I'll walk you through what to expect in the room.", "We'll help him feel safe the whole time."]

### 1.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: I'll walk you through what to expect in the room.
  ko: 방 안에서 어떤 일이 있을지 미리 알려드릴게요.
  chunks: I'll / walk you through / what to expect / in the room / .
  goal: 1 · tag: 절차 안내 · icon: compass
  why: walk you through는 먼저 길을 안내하듯 설명하겠다는 말이고, what to expect로 앞으로 일어날 일을 미리 알려요.
  distractorsKo: ['방 안에서 어떤 준비가 필요한지 미리 알려드릴게요.', '복도에서 어떤 일이 있을지 미리 알려드릴게요.']
  blank: expect ← ['expect', 'order', 'repeat', 'sign']
  decoy: at the desk
    decoy@0: at the desk walk you through what to expect in the room.
    decoy@1: I'll at the desk what to expect in the room.
    decoy@2: I'll walk you through at the desk in the room.
    decoy@3: I'll walk you through what to expect at the desk.
검토 B가 본 옛 값:
  en: I'll walk you through what to expect in the room.
  ko: 방 안에서 어떤 일이 있을지 미리 알려드릴게요.
  chunks: I'll walk you / through what / to expect / in the room / .
  goal: 1 · tag: 절차 안내 · icon: compass
  why: walk you through는 먼저 길을 안내하듯 설명하겠다는 말이고, what to expect로 앞으로 일어날 일을 미리 알려요.
  distractorsKo: ['방 안에서 어떤 준비가 필요한지 미리 알려드릴게요.', '복도에서 어떤 일이 있을지 미리 알려드릴게요.']
  blank: expect ← ['expect', 'order', 'repeat', 'sign']
  decoy: at the desk

### 1.3 — 바뀐 필드: chunks
지금:
  en: You'll wear a gown and mask like the rest of the team.
  ko: 다른 팀원들처럼 가운과 마스크를 착용하시게 됩니다.
  chunks: You'll wear / a gown and mask / like / the rest of the team / .
  goal: 1 · tag: 복장 안내 · icon: hospital
  why: like the rest of the team으로 보호자도 같은 복장 규칙을 따른다고 해, 특별 대우나 요구로 들리지 않게 해요.
  distractorsKo: ['다른 팀원들처럼 가운과 장갑을 착용하시게 됩니다.', '다른 팀원들처럼 모자와 마스크를 착용하시게 됩니다.']
  blank: mask ← ['mask', 'badge', 'watch', 'ring']
  decoy: in the hallway
    decoy@0: in the hallway a gown and mask like the rest of the team.
    decoy@1: You'll wear in the hallway like the rest of the team.
    decoy@2: You'll wear a gown and mask in the hallway the rest of the team.
    decoy@3: You'll wear a gown and mask like in the hallway.
검토 B가 본 옛 값:
  en: You'll wear a gown and mask like the rest of the team.
  ko: 다른 팀원들처럼 가운과 마스크를 착용하시게 됩니다.
  chunks: You'll wear / a gown and mask / like the rest / of the team / .
  goal: 1 · tag: 복장 안내 · icon: hospital
  why: like the rest of the team으로 보호자도 같은 복장 규칙을 따른다고 해, 특별 대우나 요구로 들리지 않게 해요.
  distractorsKo: ['다른 팀원들처럼 가운과 장갑을 착용하시게 됩니다.', '다른 팀원들처럼 모자와 마스크를 착용하시게 됩니다.']
  blank: mask ← ['mask', 'badge', 'watch', 'ring']
  decoy: in the hallway

### 1.4 — 바뀐 필드: chunks
지금:
  en: Once he's asleep, I'll walk you back out to the waiting area.
  ko: 아이가 잠들면 대기 구역까지 다시 안내해 드릴게요.
  chunks: Once he's asleep / , / I'll walk you / back out / to the waiting area / .
  goal: 1 · tag: 퇴실 안내 · icon: compass
  why: Once he's asleep로 동반이 끝나는 시점을 다시 못 박고, walk you back out으로 보호자를 혼자 두지 않겠다고 해요.
  distractorsKo: ['아이가 잠들면 회복 구역까지 다시 안내해 드릴게요.', '아이가 잠들면 대기 구역 위치를 알려드릴게요.']
  blank: waiting ← ['recovery', 'storage', 'pharmacy', 'waiting']
  decoy: to the parking lot
    decoy@0: to the parking lot, I'll walk you back out to the waiting area.
    decoy@1: Once he's asleep to the parking lot I'll walk you back out to the waiting area.
    decoy@2: Once he's asleep, to the parking lot back out to the waiting area.
    decoy@3: Once he's asleep, I'll walk you to the parking lot to the waiting area.
    decoy@4: Once he's asleep, I'll walk you back out to the parking lot.
검토 B가 본 옛 값:
  en: Once he's asleep, I'll walk you back out to the waiting area.
  ko: 아이가 잠들면 대기 구역까지 다시 안내해 드릴게요.
  chunks: Once he's asleep / , / I'll walk you back / out / to the waiting area / .
  goal: 1 · tag: 퇴실 안내 · icon: compass
  why: Once he's asleep로 동반이 끝나는 시점을 다시 못 박고, walk you back out으로 보호자를 혼자 두지 않겠다고 해요.
  distractorsKo: ['아이가 잠들면 회복 구역까지 다시 안내해 드릴게요.', '아이가 잠들면 대기 구역 위치를 알려드릴게요.']
  blank: waiting ← ['recovery', 'storage', 'pharmacy', 'waiting']
  decoy: to the parking lot

### order 1 — 바뀜
지금: ko 소아 보호자 동반 4문장 순서 · why 동반을 안내하고, 함께 있을 테니 방 안 일을 미리 알리고, 그동안 내내 안전하게 돕겠다고 안심시킨 뒤, 잠들면 대기 구역으로 안내한다고 해요.
  - You can stay with him until he's asleep. | 잠들 때까지 아이 곁에 계셔도 됩니다 | 허락
  - Since you'll be there, I'll walk you through what to expect in the room. | 함께 계실 테니 방 안에서 일어날 일을 알려드릴게요 | 안내
  - Through all of that, we'll help him feel safe the whole time. | 그 모든 동안 내내 아이가 안전하다고 느끼게 도울게요 | 안심
  - Once he's asleep, I'll walk you back out to the waiting area. | 아이가 잠들면 대기 구역까지 안내해 드릴게요 | 퇴실
검토 B가 본 옛 order:
  - You can stay with him until he's asleep. | 잠들 때까지 아이 곁에 계셔도 됩니다
  - Since you'll be there, I'll walk you through what to expect in the room. | 함께 계실 테니 방 안에서 일어날 일을 알려드릴게요
  - Through all of that, we'll help him feel safe the whole time. | 그 모든 동안 내내 아이가 안전하다고 느끼게 도울게요
  - Once he's asleep, I'll walk you back out to the waiting area. | 아이가 잠들면 대기 구역까지 안내해 드릴게요

## 2. 노인 피부 상태 사정
- persona: Doris Kang (81y / Female) · role: patient
- tagline: My skin bruises so easily these days — is that going to be a problem for the surgery?
- brief: 노인 환자의 취약한 피부와 기존 손상 부위를 확인하고 압박 손상 예방을 설명하세요.
- goals: ['취약 피부와 손상 부위를 확인한다', '압박 손상 예방 조치를 설명한다']
- keyPhrases: ["I'm checking your skin for any fragile or bruised areas.", "We'll pad the pressure points to protect you.", 'Let me know if any spot feels sore right now.']

### 2.0 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: I'm checking your skin for any fragile or bruised areas.
  ko: 약해졌거나 멍든 부위가 있는지 피부를 확인하고 있어요.
  chunks: I'm checking / your skin / for / any fragile or bruised areas / .
  goal: 1 · tag: 피부 사정 · icon: magnify
  why: I'm checking처럼 진행형으로 지금 하는 일을 말해, 환자가 갑자기 몸을 만져도 놀라지 않게 해요.
  distractorsKo: ['약해졌거나 멍든 부위가 있으면 수술팀에 전할게요.', '약해졌거나 부은 부위가 있는지 피부를 확인하고 있어요.']
  blank: fragile ← ['swollen', 'clean', 'fragile', 'pale']
  decoy: any dry or bruised areas
    decoy@0: any dry or bruised areas your skin for any fragile or bruised areas.
    decoy@1: I'm checking any dry or bruised areas for any fragile or bruised areas.
    decoy@2: I'm checking your skin any dry or bruised areas any fragile or bruised areas.
    decoy@3: I'm checking your skin for any dry or bruised areas.
검토 B가 본 옛 값:
  en: I'm checking your skin for any fragile or bruised areas.
  ko: 약해졌거나 멍든 부위가 있는지 피부를 확인하고 있어요.
  chunks: I'm checking / your skin / for any fragile / or bruised areas / .
  goal: 1 · tag: 피부 사정 · icon: magnify
  why: I'm checking처럼 진행형으로 지금 하는 일을 말해, 환자가 갑자기 몸을 만져도 놀라지 않게 해요.
  distractorsKo: ['약해졌거나 멍든 부위가 있으면 수술팀에 전할게요.', '약해졌거나 부은 부위가 있는지 피부를 확인하고 있어요.']
  blank: fragile ← ['swollen', 'clean', 'fragile', 'pale']
  decoy: for any dry

### 2.3 — 바뀐 필드: chunks
지금:
  en: Your skin looks a little thinner than it used to.
  ko: 피부가 예전보다 조금 얇아지신 것 같아요.
  chunks: Your skin looks / a little thinner / than / it used to / .
  goal: 1 · tag: 피부 설명 · icon: magnify
  why: a little로 상태를 부드럽게 말하고, than it used to로 예전과 비교해 노화에 따른 변화임을 담담히 알려요.
  distractorsKo: ['피부가 예전보다 조금 건조해지신 것 같아요.', '피부가 예전보다 조금 붉어지신 것 같아요.']
  blank: thinner ← ['thinner', 'darker', 'warmer', 'tighter']
  decoy: than the arm
    decoy@0: than the arm a little thinner than it used to.
    decoy@1: Your skin looks than the arm than it used to.
    decoy@2: Your skin looks a little thinner than the arm it used to.
    decoy@3: Your skin looks a little thinner than than the arm.
검토 B가 본 옛 값:
  en: Your skin looks a little thinner than it used to.
  ko: 피부가 예전보다 조금 얇아지신 것 같아요.
  chunks: Your skin looks / a little thinner / than it / used to / .
  goal: 1 · tag: 피부 설명 · icon: magnify
  why: a little로 상태를 부드럽게 말하고, than it used to로 예전과 비교해 노화에 따른 변화임을 담담히 알려요.
  distractorsKo: ['피부가 예전보다 조금 건조해지신 것 같아요.', '피부가 예전보다 조금 붉어지신 것 같아요.']
  blank: thinner ← ['thinner', 'darker', 'warmer', 'tighter']
  decoy: than the arm

## 3. 소아 체중 기준 준비
- persona: Brian Whitfield (소아 환자 아버지) · role: family
- tagline: You need his exact weight? We weighed him this morning — is the dose based on that?
- brief: 소아 환자의 정확한 체중을 확인해 체중 기반 약물 용량 준비의 이유를 보호자에게 설명하세요.
- goals: ['소아의 정확한 체중을 확인한다', '체중 기반 용량 준비의 필요성을 설명한다']
- keyPhrases: ['We dose his medications by his exact weight.', 'Let me confirm the weight we have on file.', 'This keeps everything safe and accurate for him.']

### 3.3 — 바뀐 필드: chunks
지금:
  en: Can you tell me the last time he was weighed?
  ko: 아이 체중을 마지막으로 잰 게 언제였나요?
  chunks: Can you / tell me / the last time / he was weighed / ?
  goal: 1 · tag: 최근 측정 · icon: calendar
  why: the last time으로 마지막 측정 시점을 묻고, 보호자가 어제 잰 체중과 기록이 어긋나는지 가늠해요.
  distractorsKo: ['아이 체중을 마지막으로 잰 기록이 있으세요?', '체중을 다시 잴 테니 신발을 벗겨 주세요.']
  blank: weighed ← ['washed', 'dressed', 'bathed', 'weighed']
  decoy: he was fed
    decoy@0: he was fed tell me the last time he was weighed?
    decoy@1: Can you he was fed the last time he was weighed?
    decoy@2: Can you tell me he was fed he was weighed?
    decoy@3: Can you tell me the last time he was fed?
검토 B가 본 옛 값:
  en: Can you tell me the last time he was weighed?
  ko: 아이 체중을 마지막으로 잰 게 언제였나요?
  chunks: Can you tell me / the last time / he was / weighed / ?
  goal: 1 · tag: 최근 측정 · icon: calendar
  why: the last time으로 마지막 측정 시점을 묻고, 보호자가 어제 잰 체중과 기록이 어긋나는지 가늠해요.
  distractorsKo: ['아이 체중을 마지막으로 잰 기록이 있으세요?', '체중을 다시 잴 테니 신발을 벗겨 주세요.']
  blank: weighed ← ['washed', 'dressed', 'bathed', 'weighed']
  decoy: he was fed

### 3.4 — 바뀐 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: Most of his doses are calculated from his weight, not his age.
  ko: 아이 약 용량은 대부분 나이가 아니라 체중으로 계산해요.
  chunks: Most of his doses / are calculated / from his weight / , / not his age / .
  goal: 2 · tag: 체중 기준 · icon: pill
  why: Most of로 '대부분'이라 범위를 한정하고 not his age로 나이가 아닌 체중이 기준임을 대비해, 보호자의 흔한 오해를 바로잡아요.
  distractorsKo: ['아이 약 용량은 대부분 나이가 아니라 체중으로 기록해요.', '어른 약 용량은 대부분 나이가 아니라 체중으로 계산해요.']
  blank: calculated ← ['guessed', 'rounded', 'calculated', 'averaged']
  decoy: not his room
    decoy@0: not his room are calculated from his weight, not his age.
    decoy@1: Most of his doses not his room from his weight, not his age.
    decoy@2: Most of his doses are calculated not his room, not his age.
    decoy@3: Most of his doses are calculated from his weight not his room not his age.
    decoy@4: Most of his doses are calculated from his weight, not his room.
검토 B가 본 옛 값:
  en: Every child's dose is calculated from their weight, not their age.
  ko: 아이의 용량은 나이가 아니라 체중으로 계산됩니다.
  chunks: Every child's dose / is calculated / from their weight / , / not their age / .
  goal: 2 · tag: 체중 기준 · icon: pill
  why: not their age로 용량 기준이 나이가 아님을 대비해 말해, 보호자의 흔한 오해를 바로잡아요.
  distractorsKo: ['아이의 용량은 나이가 아니라 체중으로 기록됩니다.', '어른의 용량은 나이가 아니라 체중으로 계산됩니다.']
  blank: calculated ← ['guessed', 'rounded', 'calculated', 'averaged']
  decoy: not their room

## 5. 소아 금식 시간 안내
- persona: Ana Ramos (소아 환자 어머니) · role: family
- tagline: She had a little juice at breakfast — is that okay, or does it push the surgery back?
- brief: 소아 금식 지침을 보호자에게 설명하고 마지막 섭취 시간을 정확히 확인하세요.
- goals: ['마지막 섭취 시간을 정확히 확인한다', '금식 지침과 그 이유를 설명한다']
- keyPhrases: ['When did she last have anything to eat or drink?', 'Clear liquids and solids have different cutoff times.', 'This keeps her safe during anesthesia.']

### 5.1 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Clear liquids and solids have different cutoff times.
  ko: 맑은 액체와 고형식은 제한 시간이 다릅니다.
  chunks: Clear liquids and solids / have / different cutoff times / .
  goal: 2 · tag: 금식 설명 · icon: board
  why: different cutoff times로 음식 종류마다 기준이 다르다고 알려, 하나의 시간만 기억하는 오해를 막아요.
  distractorsKo: ['맑은 액체와 고형식은 준비 방법이 다릅니다.', '맑은 액체와 고형식은 검사 시간이 다릅니다.']
  blank: cutoff ← ['cutoff', 'visiting', 'dosing', 'discharge']
  decoy: different meal times
    decoy@0: different meal times have different cutoff times.
    decoy@1: Clear liquids and solids different meal times different cutoff times.
    decoy@2: Clear liquids and solids have different meal times.
검토 B가 본 옛 값:
  en: Clear liquids and solids have different cutoff times.
  ko: 맑은 액체와 고형식은 제한 시간이 다릅니다.
  chunks: Clear liquids / and solids have / different cutoff times / .
  goal: 2 · tag: 금식 설명 · icon: board
  why: different cutoff times로 음식 종류마다 기준이 다르다고 알려, 하나의 시간만 기억하는 오해를 막아요.
  distractorsKo: ['맑은 액체와 고형식은 준비 방법이 다릅니다.', '맑은 액체와 고형식은 검사 시간이 다릅니다.']
  blank: cutoff ← ['cutoff', 'visiting', 'dosing', 'discharge']
  decoy: for each meal

## 6. 노인 다약제 정리
- persona: Harold Simmons (78y / Male) · role: patient
- tagline: I take about nine pills a day — I brought the list, but I'm not sure which ones I took today.
- brief: 노인 환자의 복용약을 정리해 polypharmacy 상호작용과 오늘 복용 여부를 확인하세요.
- goals: ['복용약과 오늘 복용 여부를 확인한다', '상호작용 위험 약물을 식별해 보고한다']
- keyPhrases: ["Let's go through each medication one at a time.", 'Which of these did you take this morning?', "I'll flag any that could interact with anesthesia."]

### 6.0 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Let's go through each medication one at a time.
  ko: 약물을 하나씩 차례로 살펴볼게요.
  chunks: Let's / go through / each medication / one at a time / .
  goal: 1 · tag: 약 점검 · icon: pill
  why: one at a time으로 순서대로 하나씩 보겠다고 말해, 많은 약 때문에 환자가 압도되지 않게 해요.
  distractorsKo: ['가져오신 목록부터 받을게요.', '다 살펴본 약은 봉투에 다시 넣을게요.']
  blank: medication ← ['bandage', 'medication', 'syringe', 'wristband']
  decoy: in a bag
    decoy@0: in a bag go through each medication one at a time.
    decoy@1: Let's in a bag each medication one at a time.
    decoy@2: Let's go through in a bag one at a time.
    decoy@3: Let's go through each medication in a bag.
검토 B가 본 옛 값:
  en: Let's go through each medication one at a time.
  ko: 약물을 하나씩 차례로 살펴볼게요.
  chunks: Let's go / through each / medication / one at a time / .
  goal: 1 · tag: 약 점검 · icon: pill
  why: one at a time으로 순서대로 하나씩 보겠다고 말해, 많은 약 때문에 환자가 압도되지 않게 해요.
  distractorsKo: ['가져오신 목록부터 받을게요.', '다 살펴본 약은 봉투에 다시 넣을게요.']
  blank: medication ← ['bandage', 'medication', 'syringe', 'wristband']
  decoy: in a bag

### 6.2 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: I'll flag any that could interact with anesthesia.
  ko: 마취와 상호작용할 수 있는 약은 표시해 둘게요.
  chunks: I'll flag / any / that could interact / with anesthesia / .
  goal: 2 · tag: 상호작용 표시 · icon: bulb
  why: flag는 의료진이 놓치지 않게 표시해 둔다는 말이고, interact with anesthesia로 문제가 되는 이유를 짚어요.
  distractorsKo: ['표시해 둔 약은 마취과 선생님께 알릴게요.', '약 이름을 하나씩 소리 내어 읽어 드릴게요.']
  blank: flag ← ['sell', 'hide', 'flag', 'drop']
  decoy: for the pharmacy
    decoy@0: for the pharmacy any that could interact with anesthesia.
    decoy@1: I'll flag for the pharmacy that could interact with anesthesia.
    decoy@2: I'll flag any for the pharmacy with anesthesia.
    decoy@3: I'll flag any that could interact for the pharmacy.
검토 B가 본 옛 값:
  en: I'll flag any that could interact with anesthesia.
  ko: 마취와 상호작용할 수 있는 약은 표시해 둘게요.
  chunks: I'll flag / any that could / interact with anesthesia / .
  goal: 2 · tag: 상호작용 표시 · icon: bulb
  why: flag는 의료진이 놓치지 않게 표시해 둔다는 말이고, interact with anesthesia로 문제가 되는 이유를 짚어요.
  distractorsKo: ['표시해 둔 약은 마취과 선생님께 알릴게요.', '약 이름을 하나씩 소리 내어 읽어 드릴게요.']
  blank: flag ← ['sell', 'hide', 'flag', 'drop']
  decoy: for the pharmacy

## 7. 소아 분리 불안 완화
- persona: Rachel Novak (소아 환자 어머니) · role: family
- tagline: He won't let go of my hand — please, is there any way to make this easier for him?
- brief: 부모와 떨어지기 힘들어하는 소아의 분리 불안을 중재하고 보호자를 안심시키세요.
- goals: ['소아의 분리 불안을 완화하는 방법을 제안한다', '보호자를 안심시켜 협조를 이끈다']
- keyPhrases: ['We can bring his favorite toy into the room.', "You'll stay right beside him until he's asleep.", "Let's make this feel like a calm, safe game for him."]

### 7.0 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: We can bring his favorite toy into the room.
  ko: 아이가 가장 좋아하는 장난감을 방에 가져올 수 있어요.
  chunks: We / can bring / his favorite toy / into the room / .
  goal: 1 · tag: 장난감 허용 · icon: baby
  why: bring은 허락과 함께 구체적인 방법을 내놓는 동사예요. his favorite toy로 아이에게 익숙한 물건이 안정에 도움이 된다고 알려요.
  distractorsKo: ['아이가 가장 좋아하는 담요를 방에 가져올 수 있어요.', '아이가 가장 좋아하는 장난감을 집에 가져갈 수 있어요.']
  blank: toy ← ['card', 'toy', 'chair', 'shoe']
  decoy: his favorite book
    decoy@0: his favorite book can bring his favorite toy into the room.
    decoy@1: We his favorite book his favorite toy into the room.
    decoy@2: We can bring his favorite book into the room.
    decoy@3: We can bring his favorite toy his favorite book.
검토 B가 본 옛 값:
  en: We can bring his favorite toy into the room.
  ko: 아이가 가장 좋아하는 장난감을 방에 가져올 수 있어요.
  chunks: We can bring / his favorite / toy / into the room / .
  goal: 1 · tag: 장난감 허용 · icon: baby
  why: bring은 허락과 함께 구체적인 방법을 내놓는 동사예요. his favorite toy로 아이에게 익숙한 물건이 안정에 도움이 된다고 알려요.
  distractorsKo: ['아이가 가장 좋아하는 담요를 방에 가져올 수 있어요.', '아이가 가장 좋아하는 장난감을 집에 가져갈 수 있어요.']
  blank: toy ← ['card', 'toy', 'chair', 'shoe']
  decoy: his favorite book

### 7.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: You'll stay right beside him until he's asleep.
  ko: 아이가 잠들 때까지 바로 곁에 계실 수 있어요.
  chunks: You'll stay / right beside him / until he's asleep / .
  goal: 1 · tag: 곁 유지 · icon: home
  why: right beside him으로 바로 옆에 있겠다는 거리를 구체적으로 말해, 분리 불안이 큰 보호자와 아이를 안심시켜요.
  distractorsKo: ['아이가 잠들 때까지 바로 문 앞에 계실 수 있어요.', '마스크를 쓸 때까지 바로 곁에 계실 수 있어요.']
  blank: beside ← ['above', 'below', 'against', 'beside']
  decoy: until he's calm
    decoy@0: until he's calm right beside him until he's asleep.
    decoy@1: You'll stay until he's calm until he's asleep.
    decoy@2: You'll stay right beside him until he's calm.
검토 B가 본 옛 값:
  en: You'll stay right beside him until he's asleep.
  ko: 아이가 잠들 때까지 바로 곁에 계실 수 있어요.
  chunks: You'll stay right / beside him / until he's asleep / .
  goal: 1 · tag: 곁 유지 · icon: home
  why: right beside him으로 바로 옆에 있겠다는 거리를 구체적으로 말해, 분리 불안이 큰 보호자와 아이를 안심시켜요.
  distractorsKo: ['아이가 잠들 때까지 바로 문 앞에 계실 수 있어요.', '마스크를 쓸 때까지 바로 곁에 계실 수 있어요.']
  blank: beside ← ['above', 'below', 'against', 'beside']
  decoy: until he's calm

### 7.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Let's make this feel like a calm, safe game for him.
  ko: 아이에게는 차분하고 안전한 놀이처럼 느끼게 해줄게요.
  chunks: Let's make this / feel like / a calm, safe game / for him / .
  goal: 1 · tag: 놀이화 · icon: star
  why: make this feel like로 실제 절차를 바꾸지 않고 아이가 느끼는 방식만 바꾼다고 말해요. calm과 safe 두 낱말이 분위기를 정해요.
  distractorsKo: ['아이에게는 차분하고 안전한 이야기처럼 느끼게 해줄게요.', '어머님께는 차분하고 안전한 놀이처럼 느끼게 할게요.']
  blank: calm ← ['loud', 'rough', 'calm', 'messy']
  decoy: a loud, rough game
    decoy@0: a loud, rough game feel like a calm, safe game for him.
    decoy@1: Let's make this a loud, rough game a calm, safe game for him.
    decoy@2: Let's make this feel like a loud, rough game for him.
    decoy@3: Let's make this feel like a calm, safe game a loud, rough game.
검토 B가 본 옛 값:
  en: Let's make this feel like a calm, safe game for him.
  ko: 아이에게는 차분하고 안전한 놀이처럼 느끼게 해줄게요.
  chunks: Let's make this / feel like / a calm / , / safe game / for him / .
  goal: 1 · tag: 놀이화 · icon: star
  why: make this feel like로 실제 절차를 바꾸지 않고 아이가 느끼는 방식만 바꾼다고 말해요. calm과 safe 두 낱말이 분위기를 정해요.
  distractorsKo: ['아이에게는 차분하고 안전한 이야기처럼 느끼게 해줄게요.', '어머님께는 차분하고 안전한 놀이처럼 느끼게 할게요.']
  blank: calm ← ['loud', 'rough', 'calm', 'messy']
  decoy: a loud game

### 7.3 — 바뀐 필드: ko, chunks, distractorsKo
지금:
  en: Some kids do better holding something soft from home.
  ko: 집에서 가져온 부드러운 걸 안고 있으면 더 잘 견디는 아이들도 있어요.
  chunks: Some kids / do better / holding something soft / from home / .
  goal: 1 · tag: 안는 물건 · icon: baby
  why: Some kids로 일반적인 아이들 경우라고 말해, 보호자가 부모의 잘못이 아니라 흔한 방법이라고 느끼게 해요.
  distractorsKo: ['병원에서 가져온 부드러운 걸 안고 있으면 더 잘 견디는 아이들도 있어요.', '집에서 가져온 부드러운 걸 보고 있으면 더 잘 견디는 아이들도 있어요.']
  blank: soft ← ['soft', 'heavy', 'sharp', 'loud']
  decoy: from the hospital
    decoy@0: from the hospital do better holding something soft from home.
    decoy@1: Some kids from the hospital holding something soft from home.
    decoy@2: Some kids do better from the hospital from home.
    decoy@3: Some kids do better holding something soft from the hospital.
검토 B가 본 옛 값:
  en: Some kids do better holding something soft from home.
  ko: 집에서 가져온 부드러운 것을 안고 있으면 더 나은 아이들도 있어요.
  chunks: Some kids do / better holding / something soft / from home / .
  goal: 1 · tag: 안는 물건 · icon: baby
  why: Some kids로 일반적인 아이들 경우라고 말해, 보호자가 부모의 잘못이 아니라 흔한 방법이라고 느끼게 해요.
  distractorsKo: ['병원에서 가져온 부드러운 것을 안고 있으면 더 나은 아이들도 있어요.', '집에서 가져온 부드러운 것을 보고 있으면 더 나은 아이들도 있어요.']
  blank: soft ← ['soft', 'heavy', 'sharp', 'loud']
  decoy: from the hospital

## 9. 소아 정맥로 확보 배려
- persona: Kevin Doyle (소아 환자 아버지) · role: family
- tagline: She's terrified of needles — can you numb it first so the IV doesn't hurt so much?
- brief: 소아의 정맥로 확보 시 통증과 불안을 줄이는 배려 방법을 보호자에게 설명하세요.
- goals: ['소아 IV 확보의 통증·불안 완화 방법을 설명한다', '보호자의 협조를 얻어 시술을 준비한다']
- keyPhrases: ["We'll use numbing cream before the IV.", 'You can hold her and help keep her calm.', "We'll do it as quickly and gently as possible."]

### 9.3 — 바뀐 필드: en, ko, chunks, why, distractorsKo, blank
지금:
  en: The cream takes a while to start working.
  ko: 크림이 듣기까지 시간이 좀 걸려요.
  chunks: The cream takes / a while / to start / working / .
  goal: 1 · tag: 효과 대기 · icon: calendar
  why: a while로 크림이 듣는 데 시간이 걸린다고 미리 알려, 바로 바늘을 쓰지 않는 이유를 이해시켜요.
  distractorsKo: ['크림이 마르기까지 시간이 좀 걸려요.', '크림을 바른 자리는 비닐로 덮어 둬요.']
  blank: working ← ['peeling', 'melting', 'working', 'sticking']
  decoy: a few drops
    decoy@0: a few drops a while to start working.
    decoy@1: The cream takes a few drops to start working.
    decoy@2: The cream takes a while a few drops working.
    decoy@3: The cream takes a while to start a few drops.
검토 B가 본 옛 값:
  en: The cream needs a few minutes to start working.
  ko: 크림이 듣기까지 몇 분 걸려요.
  chunks: The cream needs / a few minutes / to start / working / .
  goal: 1 · tag: 효과 대기 · icon: calendar
  why: a few minutes로 크림이 듣는 데 시간이 걸린다고 미리 알려, 바로 바늘을 쓰지 않는 이유를 이해시켜요.
  distractorsKo: ['크림이 듣기까지 몇 초 걸려요.', '크림이 마르기까지 몇 분 걸려요.']
  blank: minutes ← ['seconds', 'doses', 'minutes', 'tubes']
  decoy: a few drops

### 9.4 — 바뀐 필드: chunks
지금:
  en: She might feel a quick pinch, but it won't last long.
  ko: 따끔할 수 있지만 오래가지는 않을 거예요.
  chunks: She might feel / a quick pinch / , / but / it won't last long / .
  goal: 1 · tag: 따끔함 설명 · icon: bell
  why: might와 but it won't last long으로 아픔을 솔직하게 알리면서 길지 않다고 덧붙여, 거짓 안심 없이 마음의 준비를 시켜요.
  distractorsKo: ['크림을 발라도 누르는 느낌은 남을 수 있어요.', 'IV를 넣으면 테이프로 고정해요.']
  blank: pinch ← ['pinch', 'shock', 'sneeze', 'nap']
  decoy: a long pain
    decoy@0: a long pain a quick pinch, but it won't last long.
    decoy@1: She might feel a long pain, but it won't last long.
    decoy@2: She might feel a quick pinch a long pain but it won't last long.
    decoy@3: She might feel a quick pinch, a long pain it won't last long.
    decoy@4: She might feel a quick pinch, but a long pain.
검토 B가 본 옛 값:
  en: She might feel a quick pinch, but it won't last long.
  ko: 따끔할 수 있지만 오래가지는 않을 거예요.
  chunks: She might feel / a quick pinch / , / but it / won't last long / .
  goal: 1 · tag: 따끔함 설명 · icon: bell
  why: might와 but it won't last long으로 아픔을 솔직하게 알리면서 길지 않다고 덧붙여, 거짓 안심 없이 마음의 준비를 시켜요.
  distractorsKo: ['크림을 발라도 누르는 느낌은 남을 수 있어요.', 'IV를 넣으면 테이프로 고정해요.']
  blank: pinch ← ['pinch', 'shock', 'sneeze', 'nap']
  decoy: a long pain

### order 9 — 바뀜
지금: ko 소아 정맥로 4문장 순서 · why 크림을 먼저 바른다고 알리고, 듣는 데 시간이 걸린다고 설명하고, 크림이 들어도 따끔할 수 있다고 알린 뒤, 그 순간 보호자가 안아 줄 수 있다고 해요.
  - We'll use numbing cream before the IV. | IV 전에 마취 크림을 바를 거예요 | 계획
  - The cream takes a while to start working. | 크림이 듣기까지 시간이 좀 걸려요 | 설명
  - Even once it works, she may feel a quick pinch. | 크림이 들어도 잠깐 따끔할 수는 있어요 | 예고
  - For that moment, you can hold her and help keep her calm. | 그 순간에는 아이를 안고 진정하도록 도와주셔도 돼요 | 역할
검토 B가 본 옛 order:
  - We'll use numbing cream before the IV. | IV 전에 마취 크림을 바를 거예요
  - The cream needs a few minutes to start working. | 크림이 듣기까지 몇 분 걸려요
  - Even once it works, she may feel a quick pinch. | 크림이 들어도 잠깐 따끔할 수는 있어요
  - For that moment, you can hold her and help keep her calm. | 그 순간에는 아이를 안고 진정하도록 도와주셔도 돼요

## 10. 노인 섬망 위험 선별
- persona: Nancy Ott (77y / Female) · role: patient
- tagline: After my last surgery I was confused for days — is that going to happen again this time?
- brief: 노인 환자의 수술 전 섬망 위험 인자를 선별하고 예방 계획을 설명하세요.
- goals: ['수술 전 섬망 위험 인자를 선별한다', '섬망 예방 조치를 환자에게 설명한다']
- keyPhrases: ['Have you ever felt confused after surgery before?', "We'll take steps to lower the risk of delirium.", 'Keeping your glasses and hearing aids nearby helps.']

### 10.1 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: We'll take steps to lower the risk of delirium.
  ko: 섬망 위험을 낮추기 위한 조치를 할게요.
  chunks: We'll / take steps / to lower / the risk of delirium / .
  goal: 2 · tag: 예방 약속 · icon: shield
  why: take steps로 구체적인 행동이 있다고 알려, 섬망을 막연한 걱정이 아니라 대응할 수 있는 일로 말해요.
  distractorsKo: ['감염 위험을 낮추기 위한 조치를 할게요.', '섬망 위험을 알리기 위한 조치를 할게요.']
  blank: delirium ← ['diabetes', 'delirium', 'anemia', 'asthma']
  decoy: the cost of delirium
    decoy@0: the cost of delirium take steps to lower the risk of delirium.
    decoy@1: We'll the cost of delirium to lower the risk of delirium.
    decoy@2: We'll take steps the cost of delirium the risk of delirium.
    decoy@3: We'll take steps to lower the cost of delirium.
검토 B가 본 옛 값:
  en: We'll take steps to lower the risk of delirium.
  ko: 섬망 위험을 낮추기 위한 조치를 할게요.
  chunks: We'll take steps / to lower / the risk / of delirium / .
  goal: 2 · tag: 예방 약속 · icon: shield
  why: take steps로 구체적인 행동이 있다고 알려, 섬망을 막연한 걱정이 아니라 대응할 수 있는 일로 말해요.
  distractorsKo: ['감염 위험을 낮추기 위한 조치를 할게요.', '섬망 위험을 알리기 위한 조치를 할게요.']
  blank: delirium ← ['diabetes', 'delirium', 'anemia', 'asthma']
  decoy: to lower the cost

### 10.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Keeping your glasses and hearing aids nearby helps.
  ko: 안경과 보청기를 가까이 두는 것이 도움이 됩니다.
  chunks: Keeping / your glasses and hearing aids / nearby / helps / .
  goal: 2 · tag: 보조 기구 · icon: bulb
  why: Keeping ... nearby helps로 감각 기구를 가까이 두는 것이 도움이 된다고 알려, 환자와 가족이 할 수 있는 일을 구체적으로 말해요.
  distractorsKo: ['안경과 지갑을 가까이 두는 것이 도움이 됩니다.', '안경과 신발을 가까이 두는 것이 도움이 됩니다.']
  blank: glasses ← ['shoes', 'gloves', 'keys', 'glasses']
  decoy: your glasses and your phone
    decoy@0: your glasses and your phone your glasses and hearing aids nearby helps.
    decoy@1: Keeping your glasses and your phone nearby helps.
    decoy@2: Keeping your glasses and hearing aids your glasses and your phone helps.
    decoy@3: Keeping your glasses and hearing aids nearby your glasses and your phone.
검토 B가 본 옛 값:
  en: Keeping your glasses and hearing aids nearby helps.
  ko: 안경과 보청기를 가까이 두는 것이 도움이 됩니다.
  chunks: Keeping your glasses / and hearing aids / nearby helps / .
  goal: 2 · tag: 보조 기구 · icon: bulb
  why: Keeping ... nearby helps로 감각 기구를 가까이 두는 것이 도움이 된다고 알려, 환자와 가족이 할 수 있는 일을 구체적으로 말해요.
  distractorsKo: ['안경과 지갑을 가까이 두는 것이 도움이 됩니다.', '안경과 신발을 가까이 두는 것이 도움이 됩니다.']
  blank: glasses ← ['shoes', 'gloves', 'keys', 'glasses']
  decoy: and your phone

### 10.4 — 바뀐 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: It also helps if your family tells us about any sudden confusion.
  ko: 갑작스러운 혼란이 보이면 가족분들이 알려 주시는 것도 도움이 돼요.
  chunks: It also helps / if / your family tells us / about any sudden confusion / .
  goal: 1 · tag: 가족 역할 · icon: home
  why: It also helps로 환자 본인의 노력에 가족의 도움을 더하고, if your family tells us로 가족이 할 일을 구체적으로 말해 역할을 인정해 줘요.
  distractorsKo: ['갑작스러운 혼란이 보이면 가족분들이 기록해 주시는 것도 도움이 돼요.', '갑작스러운 혼란은 낮보다 밤에 더 심해지기도 한다고 알려져 있어요.']
  blank: sudden ← ['slow', 'expected', 'sudden', 'rare']
  decoy: about any new rash
    decoy@0: about any new rash if your family tells us about any sudden confusion.
    decoy@1: It also helps about any new rash your family tells us about any sudden confusion.
    decoy@2: It also helps if about any new rash about any sudden confusion.
    decoy@3: It also helps if your family tells us about any new rash.
검토 B가 본 옛 값:
  en: Your family noticing any sudden confusion is important too.
  ko: 갑작스러운 혼란을 가족이 알아차리는 것도 중요해요.
  chunks: Your family noticing / any sudden confusion / is important / too / .
  goal: 1 · tag: 가족 역할 · icon: home
  why: too로 환자 본인의 노력뿐 아니라 가족의 관찰도 중요하다고 더해, 가족이 할 역할을 인정해 줘요.
  distractorsKo: ['갑작스러운 혼란을 가족이 기록하는 것도 중요해요.', '갑작스러운 졸음을 가족이 알아차리는 것도 중요해요.']
  blank: sudden ← ['slow', 'expected', 'sudden', 'rare']
  decoy: is unusual

### order 10 — 바뀜
지금: ko 노인 섬망 선별 4문장 순서 · why 예전 경험을 묻고, 위험을 낮추겠다고 하고, 그 방법으로 안경과 보청기를 두라고 안내한 뒤, 그것들과 함께 가족도 변화를 봐 달라고 해요.
  - Have you ever felt confused after surgery before? | 예전 수술 후 혼란스러웠던 적이 있나요? | 질문
  - We'll take steps to lower the risk of delirium. | 섬망 위험을 낮추는 조치를 할게요 | 약속
  - To lower it, keeping your glasses and hearing aids nearby helps. | 그러려면 안경과 보청기를 가까이 두는 게 도움이 돼요 | 안내
  - Along with those, it helps if your family tells us about any sudden confusion. | 그것들과 함께, 갑작스러운 혼란이 보이면 가족이 알려 주는 것도 도움이 돼요 | 협조
검토 B가 본 옛 order:
  - Have you ever felt confused after surgery before? | 예전 수술 후 혼란스러웠던 적이 있나요?
  - We'll take steps to lower the risk of delirium. | 섬망 위험을 낮추는 조치를 할게요
  - To lower it, keeping your glasses and hearing aids nearby helps. | 그러려면 안경과 보청기를 가까이 두는 게 도움이 돼요
  - Along with those, your family noticing any sudden confusion is important. | 그것들과 함께, 가족이 갑작스러운 혼란을 알아차리는 것도 중요해요

## 11. 소아 최근 감염·접종 확인
- persona: Sophia Lang (소아 환자 어머니) · role: family
- tagline: She had a runny nose last week and just got her flu shot — does any of that affect the surgery?
- brief: 소아 환자의 최근 감염 증상과 예방접종 이력을 확인해 마취 위험을 사정하세요.
- goals: ['최근 감염 증상과 접종 이력을 확인한다', '마취 위험을 사정해 팀에 알린다']
- keyPhrases: ['Has she had any fever, cough, or cold recently?', 'When did she get her last vaccination?', 'A recent infection can affect anesthesia safety.']

### 11.4 — 바뀐 필드: chunks
지금:
  en: I'll let the anesthesia team know what you told me.
  ko: 말씀해 주신 내용을 마취팀에 전달할게요.
  chunks: I'll let / the anesthesia team / know / what you told me / .
  goal: 2 · tag: 전달 약속 · icon: speech
  why: I'll let ... know로 보호자의 말을 내가 마취팀에 전하겠다고 해, 보호자가 같은 말을 되풀이하지 않아도 되게 해요.
  distractorsKo: ['제가 본 내용을 마취팀에 전달할게요.', '말씀해 주신 내용을 다시 여쭤볼게요.']
  blank: anesthesia ← ['anesthesia', 'billing', 'cleaning', 'security']
  decoy: I found
    decoy@0: I found the anesthesia team know what you told me.
    decoy@1: I'll let I found know what you told me.
    decoy@2: I'll let the anesthesia team I found what you told me.
    decoy@3: I'll let the anesthesia team know I found.
검토 B가 본 옛 값:
  en: I'll let the anesthesia team know what you told me.
  ko: 말씀해 주신 내용을 마취팀에 전달할게요.
  chunks: I'll let / the anesthesia team / know what / you told me / .
  goal: 2 · tag: 전달 약속 · icon: speech
  why: I'll let ... know로 보호자의 말을 내가 마취팀에 전하겠다고 해, 보호자가 같은 말을 되풀이하지 않아도 되게 해요.
  distractorsKo: ['제가 본 내용을 마취팀에 전달할게요.', '말씀해 주신 내용을 다시 여쭤볼게요.']
  blank: anesthesia ← ['anesthesia', 'billing', 'cleaning', 'security']
  decoy: I found

## 12. 노인 저체온 취약성
- persona: Earl Hutchins (82y / Male) · role: patient
- tagline: I'm freezing already — I always get so cold in these rooms, is there a warm blanket?
- brief: 열손실에 취약한 노인 환자의 저체온을 예방하기 위한 보온 조치를 준비하고 안내하세요.
- goals: ['저체온 취약성을 인지하고 보온을 준비한다', '능동 보온 계획을 환자에게 설명한다']
- keyPhrases: ["I'll bring you a warmed blanket right now.", "We'll use a warming device during your surgery.", 'Staying warm helps you heal and stay safe.']

### 12.4 — 바뀐 필드: en, ko, chunks, why, distractorsKo
지금:
  en: We'll keep checking your temperature throughout your surgery.
  ko: 수술 내내 체온을 계속 확인할 거예요.
  chunks: We'll keep checking / your temperature / throughout your surgery / .
  goal: 1 · tag: 체온 감시 · icon: monitor
  why: keep checking ... throughout으로 수술 내내 체온을 재 간다는 지속성을 알리고, We'll로 수술팀이 함께 지켜본다는 점을 보여, 환자가 마취 중에도 지켜지고 있음을 알려요.
  distractorsKo: ['수술실은 보통 서늘하게 유지돼요.', '수술 중에는 체온이 쉽게 떨어져요.']
  blank: checking ← ['changing', 'hiding', 'sharing', 'checking']
  decoy: in the room
    decoy@0: in the room your temperature throughout your surgery.
    decoy@1: We'll keep checking in the room throughout your surgery.
    decoy@2: We'll keep checking your temperature in the room.
검토 B가 본 옛 값:
  en: I'll keep checking your temperature throughout the case.
  ko: 수술 내내 체온을 계속 확인할게요.
  chunks: I'll keep checking / your temperature / throughout the case / .
  goal: 1 · tag: 체온 감시 · icon: monitor
  why: keep checking ... throughout으로 수술 내내 체온을 재 간다는 지속성을 약속해, 환자가 마취 중에도 지켜지고 있음을 알려요.
  distractorsKo: ['지금 체온을 한 번 재 두고 시작할게요.', '수술 중에는 체온이 쉽게 떨어져요.']
  blank: checking ← ['changing', 'hiding', 'sharing', 'checking']
  decoy: in the room

### order 12 — 바뀜
지금: ko 노인 저체온 4문장 순서 · why 담요를 바로 주겠다고 하고, 그다음 수술 중 보온 장치를 쓴다고 알리고, 둘 다 필요한 이유를 설명한 뒤, 그래서 체온을 계속 확인하겠다고 해요.
  - I'll bring you a warmed blanket right now. | 지금 바로 따뜻한 담요를 가져다드릴게요 | 제공
  - After this blanket, we'll use a warming device during your surgery. | 이 담요 다음엔 수술 중에 보온 장치를 쓸 거예요 | 계획
  - Both are needed because older skin loses heat faster than you'd think. | 나이 든 피부는 생각보다 열을 빨리 잃어서 둘 다 필요해요 | 이유
  - Because of that, we'll keep checking your temperature throughout your surgery. | 그래서 수술 내내 체온을 계속 확인할 거예요 | 감시
검토 B가 본 옛 order:
  - I'll bring you a warmed blanket right now. | 지금 바로 따뜻한 담요를 가져다드릴게요
  - After this blanket, we'll use a warming device during your surgery. | 이 담요 다음엔 수술 중에 보온 장치를 쓸 거예요
  - Both are needed because older skin loses heat faster than you'd think. | 나이 든 피부는 생각보다 열을 빨리 잃어서 둘 다 필요해요
  - Because of that, I'll keep checking your temperature throughout the case. | 그래서 수술 내내 체온을 계속 확인할게요

## 13. 소아 연령별 설명법
- persona: Tyler Brooks (7y / Male) · role: patient
- tagline: Is the sleepy medicine going to hurt? I don't want a big needle.
- brief: 발달 단계에 맞춰 소아 환자에게 마취와 수술 과정을 이해하기 쉬운 말로 설명하세요.
- goals: ['발달 단계에 맞는 말로 과정을 설명한다', '소아의 두려움을 낮추고 협조를 얻는다']
- keyPhrases: ['The sleepy medicine works like a magic mask, no big needle.', "You'll take a nap and wake up when it's all done.", "You're being so brave — I'll be right here with you."]

### 13.0 (keyPhrase) — 바뀐 필드: ko, distractorsKo
지금:
  en: The sleepy medicine works like a magic mask, no big needle.
  ko: 잠 오는 약은 마법 마스크 같은 거야. 큰 바늘은 없어.
  chunks: The sleepy medicine / works like / a magic mask / , / no big needle / .
  goal: 1 · tag: 마법 마스크 · icon: baby
  why: like a magic mask처럼 아이가 아는 놀이 이미지에 마취를 비유하고, no big needle로 아이가 가장 무서워하는 것을 먼저 덜어요.
  distractorsKo: ['잠 오는 약은 마법 모자 같은 거야. 큰 바늘은 없어.', '잠 오는 약은 마법 마스크 같은 거야. 큰 소리는 없어.']
  blank: mask ← ['hat', 'mask', 'cape', 'wand']
  decoy: like a magic hat
    decoy@0: like a magic hat works like a magic mask, no big needle.
    decoy@1: The sleepy medicine like a magic hat a magic mask, no big needle.
    decoy@2: The sleepy medicine works like like a magic hat, no big needle.
    decoy@3: The sleepy medicine works like a magic mask like a magic hat no big needle.
    decoy@4: The sleepy medicine works like a magic mask, like a magic hat.
검토 B가 본 옛 값:
  en: The sleepy medicine works like a magic mask, no big needle.
  ko: 잠 오는 약은 마법 마스크처럼 작동해서, 큰 바늘은 없어요.
  chunks: The sleepy medicine / works like / a magic mask / , / no big needle / .
  goal: 1 · tag: 마법 마스크 · icon: baby
  why: like a magic mask처럼 아이가 아는 놀이 이미지에 마취를 비유하고, no big needle로 아이가 가장 무서워하는 것을 먼저 덜어요.
  distractorsKo: ['잠 오는 약은 마법 모자처럼 작동해서, 큰 바늘은 없어요.', '잠 오는 약은 마법 마스크처럼 작동해서, 큰 소리는 없어요.']
  blank: mask ← ['hat', 'mask', 'cape', 'wand']
  decoy: like a magic hat

### 13.1 (keyPhrase) — 바뀐 필드: ko, chunks, distractorsKo
지금:
  en: You'll take a nap and wake up when it's all done.
  ko: 낮잠 한숨 자고 일어나면 다 끝나 있을 거야.
  chunks: You'll take a nap / and wake up / when / it's all done / .
  goal: 1 · tag: 낮잠 비유 · icon: star
  why: take a nap으로 마취를 무서운 잠이 아닌 짧은 낮잠으로 말하고, wake up으로 깬다는 점을 분명히 알려요.
  distractorsKo: ['밤잠 한숨 자고 일어나면 다 끝나 있을 거야.', '낮잠 한숨 자고 일어나면 다 준비돼 있을 거야.']
  blank: nap ← ['trip', 'walk', 'nap', 'bath']
  decoy: and have a snack
    decoy@0: and have a snack and wake up when it's all done.
    decoy@1: You'll take a nap and have a snack when it's all done.
    decoy@2: You'll take a nap and wake up and have a snack it's all done.
    decoy@3: You'll take a nap and wake up when and have a snack.
검토 B가 본 옛 값:
  en: You'll take a nap and wake up when it's all done.
  ko: 낮잠을 자고 나면 다 끝나 있을 거예요.
  chunks: You'll take a nap / and wake up / when it's / all done / .
  goal: 1 · tag: 낮잠 비유 · icon: star
  why: take a nap으로 마취를 무서운 잠이 아닌 짧은 낮잠으로 말하고, wake up으로 깬다는 점을 분명히 알려요.
  distractorsKo: ['밤잠을 자고 나면 다 끝나 있을 거예요.', '낮잠을 자고 나면 다 준비돼 있을 거예요.']
  blank: nap ← ['trip', 'walk', 'nap', 'bath']
  decoy: and have a snack

## 14. 노인 사전연명의향 확인
- persona: Ruth Abernathy (84y / Female) · role: patient
- tagline: I have a living will — I want you to know I don't want to be kept on machines.
- brief: 노인 환자의 DNR 및 사전연명의향을 수술 전에 존중하며 정확히 확인하세요.
- goals: ['사전연명의향과 DNR 상태를 확인한다', '환자의 뜻을 존중하며 팀에 전달한다']
- keyPhrases: ['Thank you for telling me about your living will.', "Let's make sure your wishes are on the record for today.", 'The team will discuss how this applies during surgery.']

### 14.0 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Thank you for telling me about your living will.
  ko: 생전 유언장에 대해 말씀해 주셔서 감사합니다.
  chunks: Thank you / for telling me / about / your living will / .
  goal: 1 · tag: 감사 · icon: handshake2
  why: Thank you for telling me로 환자가 사전연명의향서를 알려 준 행동 자체에 먼저 감사해, 앞으로도 숨김없이 말하게 해요.
  distractorsKo: ['생전 유언장에 대해 물어봐 주셔서 감사합니다.', '건강 보험증에 대해 말씀해 주셔서 감사합니다.']
  blank: will ← ['room', 'trust', 'will', 'wage']
  decoy: for showing me
    decoy@0: for showing me for telling me about your living will.
    decoy@1: Thank you for showing me about your living will.
    decoy@2: Thank you for telling me for showing me your living will.
    decoy@3: Thank you for telling me about for showing me.
검토 B가 본 옛 값:
  en: Thank you for telling me about your living will.
  ko: 생전 유언장에 대해 말씀해 주셔서 감사합니다.
  chunks: Thank you / for telling me / about your / living will / .
  goal: 1 · tag: 감사 · icon: handshake2
  why: Thank you for telling me로 환자가 사전연명의향서를 알려 준 행동 자체에 먼저 감사해, 앞으로도 숨김없이 말하게 해요.
  distractorsKo: ['생전 유언장에 대해 물어봐 주셔서 감사합니다.', '건강 보험증에 대해 말씀해 주셔서 감사합니다.']
  blank: will ← ['room', 'trust', 'will', 'wage']
  decoy: for showing me

### 14.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Let's make sure your wishes are on the record for today.
  ko: 오늘 뜻을 기록에 정확히 남겨 둘게요.
  chunks: Let's make sure / your wishes / are / on the record / for today / .
  goal: 1 · tag: 기록 확인 · icon: pencil
  why: on the record는 공식 기록에 올라 있다는 말이고, for today로 오늘 수술에 적용될 내용임을 분명히 해요.
  distractorsKo: ['오늘 연락처를 기록에 정확히 남겨 둘게요.', '기록에 남긴 뒤 사본을 한 장 드릴게요.']
  blank: today ← ['tomorrow', 'Monday', 'yesterday', 'today']
  decoy: for next year
    decoy@0: for next year your wishes are on the record for today.
    decoy@1: Let's make sure for next year are on the record for today.
    decoy@2: Let's make sure your wishes for next year on the record for today.
    decoy@3: Let's make sure your wishes are for next year for today.
    decoy@4: Let's make sure your wishes are on the record for next year.
검토 B가 본 옛 값:
  en: Let's make sure your wishes are on the record for today.
  ko: 오늘 뜻을 기록에 정확히 남겨 둘게요.
  chunks: Let's make sure / your wishes / are on / the record / for today / .
  goal: 1 · tag: 기록 확인 · icon: pencil
  why: on the record는 공식 기록에 올라 있다는 말이고, for today로 오늘 수술에 적용될 내용임을 분명히 해요.
  distractorsKo: ['오늘 연락처를 기록에 정확히 남겨 둘게요.', '기록에 남긴 뒤 사본을 한 장 드릴게요.']
  blank: today ← ['tomorrow', 'Monday', 'yesterday', 'today']
  decoy: for next year

## 15. 노인 응급 인지저하 동의
- persona: Diane Schultz (환자 딸·대리인) · role: family
- tagline: Dad can't understand the consent — I'm his healthcare proxy, what do you need from me right now?
- brief: 인지 저하 노인 환자의 응급 수술을 위해 대리 동의를 신속히 확보하세요.
- goals: ['대리 동의권자를 확인하고 동의를 확보한다', '응급 상황에서 신속히 절차를 진행한다']
- keyPhrases: ['As his proxy, you can consent on his behalf.', "I'll get the surgeon to explain the risks to you now.", "We need to move quickly, so let's confirm your authority."]

### 15.4 — 바뀐 필드: en, ko, chunks, why, distractorsKo, blank
지금:
  en: I'll stay with you while the surgeon explains everything.
  ko: 외과의가 모두 설명하는 동안 곁에 있을게요.
  chunks: I'll stay / with you / while the surgeon explains / everything / .
  goal: 2 · tag: 곁에 있음 · icon: home
  why: while the surgeon explains로 설명은 외과의가 하고 나는 그동안 곁에 있겠다고 나눠, 보호자가 혼자 듣지 않게 해요.
  distractorsKo: ['외과의가 모두 설명하는 동안 문 앞에 있을게요.', '외과의가 모두 설명한 뒤에 곁에 있을게요.']
  blank: explains ← ['explains', 'leaves', 'charges', 'guesses']
  decoy: by the phone
    decoy@0: by the phone with you while the surgeon explains everything.
    decoy@1: I'll stay by the phone while the surgeon explains everything.
    decoy@2: I'll stay with you by the phone everything.
    decoy@3: I'll stay with you while the surgeon explains by the phone.
검토 B가 본 옛 값:
  en: Every minute counts, so I'll stay right here with you.
  ko: 1분 1초가 중요하니 제가 바로 옆에 있을게요.
  chunks: Every minute counts / , / so I'll stay / right here / with you / .
  goal: 2 · tag: 곁에 있음 · icon: home
  why: Every minute counts로 시간이 급하다고 밝히고, stay right here로 보호자가 혼자 판단하지 않게 곁에 있겠다고 약속해요.
  distractorsKo: ['1분 1초가 중요하니 제가 바로 앞에 있을게요.', '1분 1초가 중요하니 제가 바로 서류를 가져올게요.']
  blank: minute ← ['minute', 'vote', 'penny', 'point']
  decoy: by the phone

## 16. 소아 유도 중 후두경련 위험
- persona: David Cho (마취과 의사) · role: colleague
- tagline: He's spasming down and I can't ventilate — deepen him and get me succinylcholine now.
- brief: 소아 마취 유도 중 후두경련 위험을 즉시 인지하고 기도 위기 대응을 지원하세요.
- goals: ['소아 후두경련을 즉시 인지하고 지원한다', '응급 기도 약물과 장비를 신속히 준비한다']
- keyPhrases: ["I'm ready to help with positive pressure and jaw thrust.", 'Succinylcholine is drawn up and ready.', "I'm calling for backup and the difficult airway cart."]

### 16.0 (keyPhrase) — 바뀐 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo
지금:
  en: I'm ready to help with positive pressure and jaw thrust.
  ko: 양압 환기와 턱 밀어올리기를 도울 준비가 됐어요.
  chunks: I'm ready / to help / with positive pressure / and jaw thrust / .
  goal: 1 · tag: 처치 지원 · icon: handshake2
  why: ready to help with는 처치를 맡겠다는 말이 아니라 돕는 쪽에 선다는 말이라, 마스크를 잡은 마취과 의사가 처치를 이끌어요. positive pressure와 jaw thrust를 함께 짚어 무엇을 거들지 바로 알게 해요.
  distractorsKo: ['양압 환기는 후두경련을 풀 때 먼저 쓰는 방법이에요.', '턱 밀어올리기는 혀를 들어 기도를 열어 줘요.']
  blank: pressure ← ['volume', 'suction', 'pressure', 'rhythm']
  decoy: with negative pressure
    decoy@0: with negative pressure to help with positive pressure and jaw thrust.
    decoy@1: I'm ready with negative pressure with positive pressure and jaw thrust.
    decoy@2: I'm ready to help with negative pressure and jaw thrust.
    decoy@3: I'm ready to help with positive pressure with negative pressure.
검토 B가 본 옛 값:
  en: I'll apply positive pressure and jaw thrust now.
  ko: 양압 환기와 턱 밀어올리기를 지금 적용할게요.
  chunks: I'll apply / positive pressure / and jaw thrust / now / .
  goal: 1 · tag: 기도 처치 · icon: siren
  why: apply positive pressure and jaw thrust 두 가지를 함께 말해 기도를 열고 환기하는 행동을 한 문장에 묶고, now로 지체 없음을 알려요.
  distractorsKo: ['양압 환기를 하기 전에 마스크를 꽉 밀착할게요.', '턱 밀어올리기는 혀를 들어 기도를 열어 줘요.']
  blank: pressure ← ['volume', 'suction', 'pressure', 'rhythm']
  decoy: and a lullaby

### 16.1 (keyPhrase) — 바뀐 필드: ko, chunks, distractorsKo
지금:
  en: Succinylcholine is drawn up and ready.
  ko: 석시닐콜린이 주사기에 준비돼 있어요.
  chunks: Succinylcholine / is drawn up / and ready / .
  goal: 2 · tag: 약 준비 · icon: pill
  why: drawn up and ready로 약이 이미 뽑혀 바로 쓸 수 있는 상태라고 알려, 팀이 다음 처치에 대비하게 해요.
  distractorsKo: ['석시닐콜린이 주사기에 담겨 전달됐어요.', '석시닐콜린 주사기에 라벨이 붙어 있어요.']
  blank: ready ← ['empty', 'ready', 'expired', 'frozen']
  decoy: and labeled
    decoy@0: and labeled is drawn up and ready.
    decoy@1: Succinylcholine and labeled and ready.
    decoy@2: Succinylcholine is drawn up and labeled.
검토 B가 본 옛 값:
  en: Succinylcholine is drawn up and ready.
  ko: 석시닐콜린은 뽑아뒀고 준비됐어요.
  chunks: Succinylcholine is / drawn up / and ready / .
  goal: 2 · tag: 약 준비 · icon: pill
  why: drawn up and ready로 약이 이미 뽑혀 바로 쓸 수 있는 상태라고 알려, 팀이 다음 처치에 대비하게 해요.
  distractorsKo: ['석시닐콜린은 뽑아뒀고 전달됐어요.', '석시닐콜린은 뽑아뒀고 표시했어요.']
  blank: ready ← ['empty', 'ready', 'expired', 'frozen']
  decoy: and labeled

### 16.2 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: I'm calling for backup and the difficult airway cart.
  ko: 지원 인력과 어려운 기도용 카트를 부르고 있어요.
  chunks: I'm calling / for backup / and / the difficult airway cart / .
  goal: 2 · tag: 지원 요청 · icon: bell
  why: calling for로 지금 요청하는 중이라고 말해, 위기에서 혼자 버티지 않고 사람과 장비를 부른다고 알려요.
  distractorsKo: ['후두경련이 길어지면 손이 더 필요해요.', '마스크 환기는 둘이서 할 때 훨씬 더 잘 돼요.']
  blank: airway ← ['linen', 'supply', 'transport', 'airway']
  decoy: for a recipe
    decoy@0: for a recipe for backup and the difficult airway cart.
    decoy@1: I'm calling for a recipe and the difficult airway cart.
    decoy@2: I'm calling for backup for a recipe the difficult airway cart.
    decoy@3: I'm calling for backup and for a recipe.
검토 B가 본 옛 값:
  en: I'm calling for backup and the difficult airway cart.
  ko: 지원 인력과 어려운 기도용 카트를 부르고 있어요.
  chunks: I'm calling / for backup / and the difficult airway / cart / .
  goal: 2 · tag: 지원 요청 · icon: bell
  why: calling for로 지금 요청하는 중이라고 말해, 위기에서 혼자 버티지 않고 사람과 장비를 부른다고 알려요.
  distractorsKo: ['후두경련이 길어지면 손이 더 필요해요.', '마스크 환기는 둘이서 할 때 훨씬 더 잘 돼요.']
  blank: airway ← ['linen', 'supply', 'transport', 'airway']
  decoy: for a recipe

### 16.4 — 바뀐 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: Here's the succinylcholine — I'll note the time you push it.
  ko: 석시닐콜린 여기 있어요 — 투여하시는 시각을 기록할게요.
  chunks: Here's / the succinylcholine / — / I'll note the time / you push it / .
  goal: 2 · tag: 약 전달·기록 · icon: pill
  why: Here's로 약을 건네며 말을 열고, I'll note the time으로 투여 시각을 적는 일은 내가 맡는다고 해요. 투여는 you push it, 곧 마취과 의사의 몫으로 남겨요.
  distractorsKo: ['석시닐콜린 여기 있어요 — 투여하시는 용량을 기록할게요.', '석시닐콜린은 성대 근육을 풀어 주는 근이완제예요.']
  blank: note ← ['note', 'guess', 'drop', 'hide']
  decoy: you hold it
    decoy@0: you hold it the succinylcholine — I'll note the time you push it.
    decoy@1: Here's you hold it — I'll note the time you push it.
    decoy@2: Here's the succinylcholine you hold it I'll note the time you push it.
    decoy@3: Here's the succinylcholine — you hold it you push it.
    decoy@4: Here's the succinylcholine — I'll note the time you hold it.
검토 B가 본 옛 값:
  en: Push the succinylcholine now and bag him hard.
  ko: 지금 석시닐콜린을 투여하고 세게 백 환기 해주세요.
  chunks: Push the succinylcholine / now and / bag him hard / .
  goal: 2 · tag: 투여 지시 · icon: siren
  why: Push는 정맥으로 빠르게 넣는 투여 동사이고, bag him hard는 백으로 힘 있게 환기하라는 말이에요. 두 지시를 and로 이어 연속 동작으로 말해요.
  distractorsKo: ['석시닐콜린을 밀기 전에 정맥 라인을 열어 주세요.', '석시닐콜린은 성대 근육을 풀어 주는 근이완제예요.']
  blank: bag ← ['bag', 'tape', 'rub', 'turn']
  decoy: bag his shoes

## 17. 노쇠 환자 수술 위험 재논의
- persona: Karen Willis (마취과 의사) · role: colleague
- tagline: He's frailer than the chart suggests — I think we need to revisit the risk before we proceed.
- brief: 고위험 노쇠 환자의 수술 위험을 재평가해 팀과 즉시 논의하세요.
- goals: ['노쇠 환자의 고위험 상태를 평가한다', '수술 진행 여부를 팀과 재논의한다']
- keyPhrases: ['His frailty markers put him at high risk today.', "Let's page the surgeon to reassess before induction.", 'I want the whole team to weigh in on this plan.']

### 17.1 (keyPhrase) — 바뀐 필드: ko, distractorsKo
지금:
  en: Let's page the surgeon to reassess before induction.
  ko: 마취유도 전에 외과의를 호출해 재평가를 부탁하죠.
  chunks: Let's page / the surgeon / to reassess / before induction / .
  goal: 2 · tag: 재평가 요청 · icon: pager
  why: Let's page로 같이 하자는 말투를 써 팀의 결정으로 만들고, before induction으로 마취유도 전에 해야 한다고 시점을 못 박아요.
  distractorsKo: ['입실 전에 외과의를 호출해 재평가를 부탁하죠.', '외과의를 호출하기 전에 노쇠 점수를 정리해 둘게요.']
  blank: page ← ['email', 'thank', 'page', 'fax']
  decoy: to rehearse
    decoy@0: to rehearse the surgeon to reassess before induction.
    decoy@1: Let's page to rehearse to reassess before induction.
    decoy@2: Let's page the surgeon to rehearse before induction.
    decoy@3: Let's page the surgeon to reassess to rehearse.
검토 B가 본 옛 값:
  en: Let's page the surgeon to reassess before induction.
  ko: 마취유도 전에 외과의를 호출해서 재평가하죠.
  chunks: Let's page / the surgeon / to reassess / before induction / .
  goal: 2 · tag: 재평가 요청 · icon: pager
  why: Let's page로 같이 하자는 말투를 써 팀의 결정으로 만들고, before induction으로 마취유도 전에 해야 한다고 시점을 못 박아요.
  distractorsKo: ['입실 전에 외과의를 호출해서 재평가하죠.', '외과의를 호출하기 전에 노쇠 점수를 정리해 둘게요.']
  blank: page ← ['email', 'thank', 'page', 'fax']
  decoy: to rehearse

### 17.2 (keyPhrase) — 바뀐 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: I want the whole team to weigh in on this plan.
  ko: 이 계획에 팀 전체의 의견을 듣고 싶어요.
  chunks: I want / the whole team / to weigh in / on this plan / .
  goal: 2 · tag: 팀 의견 · icon: speech
  why: weigh in on은 결정에 의견을 보태 달라는 관용구예요. the whole team으로 외과의·마취과·간호를 모두 논의에 불러, 한 사람의 판단으로 정하지 않게 해요.
  distractorsKo: ['이 계획에 팀 전체의 동의를 받고 싶어요.', '이 계획을 팀 전체에 알리고 싶어요.']
  blank: plan ← ['bill', 'form', 'shift', 'plan']
  decoy: to weigh out
    decoy@0: to weigh out the whole team to weigh in on this plan.
    decoy@1: I want to weigh out to weigh in on this plan.
    decoy@2: I want the whole team to weigh out on this plan.
    decoy@3: I want the whole team to weigh in to weigh out.
검토 B가 본 옛 값:
  en: I want anesthesia to weigh in on this plan.
  ko: 이 계획에 마취과 의견도 듣고 싶어요.
  chunks: I want / anesthesia to weigh in / on this / plan / .
  goal: 2 · tag: 의견 청취 · icon: speech
  why: weigh in on은 결정에 의견을 보태 달라는 관용구라, 마취과를 계획 논의에 초대하는 정중한 말이에요.
  distractorsKo: ['이 계획에 마취과 의견도 알리고 싶어요.', '이 계획에 마취과 동의도 받고 싶어요.']
  blank: plan ← ['bill', 'form', 'shift', 'plan']
  decoy: in the hall

### 17.3 — 바뀐 필드: en, ko, chunks, why, distractorsKo
지금:
  en: His labs and function scores are worse than the chart summary suggests.
  ko: 검사 수치와 기능 점수가 차트 요약에 나온 것보다 나빠요.
  chunks: His labs / and function scores / are worse / than the chart summary suggests / .
  goal: 1 · tag: 수치 설명 · icon: lab
  why: worse than the chart summary suggests로 차트 요약만 보면 상태를 덜 심각하게 읽게 된다고 짚어, 재논의가 필요한 근거를 줘요.
  distractorsKo: ['검사 수치와 기능 점수가 지난주 기록에 나온 것보다 나빠요.', '검사 수치와 기능 점수가 의사 소견서에 나온 것보다 나빠요.']
  blank: labs ← ['meals', 'labs', 'visits', 'beds']
  decoy: than last week
    decoy@0: than last week and function scores are worse than the chart summary suggests.
    decoy@1: His labs than last week are worse than the chart summary suggests.
    decoy@2: His labs and function scores than last week than the chart summary suggests.
    decoy@3: His labs and function scores are worse than last week.
검토 B가 본 옛 값:
  en: His labs and function scores are worse than they look on paper.
  ko: 검사 수치와 기능 점수가 서류상보다 더 안 좋아요.
  chunks: His labs / and function scores / are worse / than they look / on paper / .
  goal: 1 · tag: 수치 설명 · icon: lab
  why: worse than they look on paper로 서류 수치가 실제 상태를 덜 보여 준다는 점을 말해, 재논의가 필요한 근거를 줘요.
  distractorsKo: ['검사 수치와 기능 점수가 어제보다 더 안 좋아요.', '검사 수치와 영상 결과가 서류상보다 더 안 좋아요.']
  blank: labs ← ['meals', 'labs', 'visits', 'beds']
  decoy: than last week

### order 17 — 바뀜
지금: ko 노쇠 환자 재논의 4문장 순서 · why 위험이 높다고 말하고, 그 근거가 서류보다 나쁜 수치라고 대고, 그러니 외과의를 불러 재평가하자고 한 뒤, 그 계획에 대한 선생님 의견을 물어요.
  - His frailty markers put him at high risk today. | 노쇠 지표를 보면 오늘 고위험군이에요 | 평가
  - That shows in his labs and function scores — worse than the chart summary suggests. | 그건 검사 수치와 기능 점수에 보여요 — 차트 요약보다 나빠요 | 근거
  - Given that, let's page the surgeon to reassess before induction. | 그러니 마취유도 전에 외과의를 호출해 재평가하죠 | 제안
  - What's your view on that plan? | 그 계획에 대한 선생님 의견은 어떠세요? | 의견
검토 B가 본 옛 order:
  - His frailty markers put him at high risk today. | 노쇠 지표를 보면 오늘 고위험군이에요
  - That shows in his labs and function scores — worse than on paper. | 그건 검사 수치와 기능 점수에 보여요 — 서류보다 나빠요
  - Given that, let's page the surgeon to reassess before induction. | 그러니 마취유도 전에 외과의를 호출해 재평가하죠
  - What's your view on that plan? | 그 계획에 대한 선생님 의견은 어떠세요?

## 18. 소아 급성 탈수·저혈량
- persona: Marcus Bell (마취과 의사) · role: colleague
- tagline: This kid's tachy and his cap refill is delayed — he's hypovolemic, let's bolus before we induce.
- brief: 소아 환자의 급성 탈수와 저혈량을 인지하고 수액 긴급 보정을 지원하세요.
- goals: ['소아 저혈량 징후를 인지하고 보고한다', '체중 기반 수액 보정을 신속히 준비한다']
- keyPhrases: ["I'll draw up a weight-based fluid bolus now.", "His heart rate and cap refill say he's dry.", "Let's hold induction until his volume improves."]

### 18.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Let's hold induction until his volume improves.
  ko: 혈량이 좋아질 때까지 마취유도를 미루죠.
  chunks: Let's hold / induction / until / his volume improves / .
  goal: 1 · tag: 유도 보류 · icon: bell
  why: Let's hold는 미룬다는 뜻의 짧은 팀 제안이고, until his volume improves로 보류를 푸는 조건을 밝혀요.
  distractorsKo: ['마취유도 시점은 선생님이 정하시죠.', '저혈량에 유도하면 혈압이 크게 떨어져요.']
  blank: volume ← ['volume', 'pain', 'rash', 'appetite']
  decoy: his hair improves
    decoy@0: his hair improves induction until his volume improves.
    decoy@1: Let's hold his hair improves until his volume improves.
    decoy@2: Let's hold induction his hair improves his volume improves.
    decoy@3: Let's hold induction until his hair improves.
검토 B가 본 옛 값:
  en: Let's hold induction until his volume improves.
  ko: 혈량이 좋아질 때까지 마취유도를 미루죠.
  chunks: Let's hold / induction / until his volume / improves / .
  goal: 1 · tag: 유도 보류 · icon: bell
  why: Let's hold는 미룬다는 뜻의 짧은 팀 제안이고, until his volume improves로 보류를 푸는 조건을 밝혀요.
  distractorsKo: ['마취유도 시점은 선생님이 정하시죠.', '저혈량에 유도하면 혈압이 크게 떨어져요.']
  blank: volume ← ['volume', 'pain', 'rash', 'appetite']
  decoy: until his hair

### 18.4 — 바뀐 필드: en, ko, chunks, tag, why, distractorsKo
지금:
  en: Once the bolus is in, I'll recheck his vitals right away.
  ko: 볼루스가 다 들어가면 바로 활력징후를 다시 확인할게요.
  chunks: Once the bolus is in / , / I'll recheck / his vitals / right away / .
  goal: 2 · tag: 재확인 · icon: check
  why: Once the bolus is in으로 먼저 할 일의 끝을 짚고, I'll recheck ... right away로 곧바로 이어 할 일을 말해요. 투여 뒤 반응을 보는 흐름이에요.
  distractorsKo: ['볼루스는 아이 체중에 맞춰 계산해서 정한 양이에요.', '탈수가 심한 아이는 혈압보다 맥박이 먼저 빨라지곤 해요.']
  blank: vitals ← ['bags', 'vitals', 'labels', 'orders']
  decoy: Once he's bathed
    decoy@0: Once he's bathed, I'll recheck his vitals right away.
    decoy@1: Once the bolus is in Once he's bathed I'll recheck his vitals right away.
    decoy@2: Once the bolus is in, Once he's bathed his vitals right away.
    decoy@3: Once the bolus is in, I'll recheck Once he's bathed right away.
    decoy@4: Once the bolus is in, I'll recheck his vitals Once he's bathed.
검토 B가 본 옛 값:
  en: Once he's bolused, recheck his vitals right away.
  ko: 볼루스 투여 후에는 바로 활력징후를 다시 확인하세요.
  chunks: Once he's bolused / , / recheck his vitals / right away / .
  goal: 2 · tag: 재확인 지시 · icon: check
  why: Once he's bolused로 먼저 할 일의 끝을 짚고, recheck ... right away로 곧바로 이어 할 일을 말해요. 투여 후 반응을 보는 흐름이에요.
  distractorsKo: ['볼루스가 들어가면 다시 잰 활력징후를 알려 주세요.', '볼루스 뒤에는 아이 반응을 보고 더 줄지 정해요.']
  blank: vitals ← ['bags', 'vitals', 'labels', 'orders']
  decoy: Once he's bathed

### order 18 — 바뀜
지금: ko 소아 탈수 4문장 순서 · why 빈맥 수치를 보고하고, 그것과 모세혈관 재충전으로 탈수라고 판단하고, 그래서 볼루스를 준비한 뒤, 들어가면 바로 활력징후를 다시 재겠다고 해요.
  - He's tachycardic, with a heart rate over one-eighty. | 빈맥이고 심박수가 180이 넘어요 | 보고
  - That and his slow cap refill say he's dry. | 그것과 느린 모세혈관 재충전을 보면 탈수예요 | 판단
  - For that, I'll draw up a weight-based fluid bolus now. | 그러니 체중 기반 수액 볼루스를 지금 뽑아둘게요 | 준비
  - Once the bolus is in, I'll recheck his vitals right away. | 볼루스가 다 들어가면 제가 바로 활력징후를 다시 확인할게요 | 재확인
검토 B가 본 옛 order:
  - He's tachycardic, with a heart rate over one-eighty. | 빈맥이고 심박수가 180이 넘어요
  - That and his slow cap refill say he's dry. | 그것과 느린 모세혈관 재충전을 보면 탈수예요
  - For that, I'll draw up a weight-based fluid bolus now. | 그러니 체중 기반 수액 볼루스를 지금 뽑아둘게요
  - Once he's bolused, I'll recheck his vitals right away. | 볼루스가 들어가면 제가 바로 활력징후를 다시 잴게요

## 19. 노인 심혈관 불안정 도착
- persona: Laura Mendez (동료 간호사) · role: colleague
- tagline: His pressure's dropping and the rhythm looks off — I need you to call anesthesia and the surgeon now.
- brief: 심혈관계가 불안정한 노인 환자의 도착을 인지하고 즉시 보고하세요.
- goals: ['노인 환자의 심혈관 불안정을 인지한다', '즉시 보고하고 응급 대응을 시작한다']
- keyPhrases: ['His blood pressure and rhythm are unstable.', "I'm getting a fresh set of vitals and an EKG.", 'Paging anesthesia and the surgeon to the bedside.']

### 19.1 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: I'm getting a fresh set of vitals and an EKG.
  ko: 새로 활력징후 한 세트와 심전도를 잴게요.
  chunks: I'm getting / a fresh set of vitals / and / an EKG / .
  goal: 2 · tag: 재측정 · icon: chartup
  why: fresh set은 이전 값이 아니라 지금 새로 잰 값이 필요하다는 말이고, EKG로 리듬 확인까지 한 문장에 묶어요.
  distractorsKo: ['새로 잰 활력징후와 심전도를 바로 보여 줄게요.', '새로 활력징후 두 세트와 심전도를 잴게요.']
  blank: EKG ← ['EKG', 'X-ray', 'MRI', 'EEG']
  decoy: a spare set of vitals
    decoy@0: a spare set of vitals a fresh set of vitals and an EKG.
    decoy@1: I'm getting a spare set of vitals and an EKG.
    decoy@2: I'm getting a fresh set of vitals a spare set of vitals an EKG.
    decoy@3: I'm getting a fresh set of vitals and a spare set of vitals.
검토 B가 본 옛 값:
  en: I'm getting a fresh set of vitals and an EKG.
  ko: 새로 활력징후 한 세트와 심전도를 잴게요.
  chunks: I'm getting / a fresh set / of vitals / and an EKG / .
  goal: 2 · tag: 재측정 · icon: chartup
  why: fresh set은 이전 값이 아니라 지금 새로 잰 값이 필요하다는 말이고, EKG로 리듬 확인까지 한 문장에 묶어요.
  distractorsKo: ['새로 잰 활력징후와 심전도를 바로 보여 줄게요.', '새로 활력징후 두 세트와 심전도를 잴게요.']
  blank: EKG ← ['EKG', 'X-ray', 'MRI', 'EEG']
  decoy: a spare set

## 20. 미숙아 체온 위기
- persona: Priya Nair (마취과 의사) · role: colleague
- tagline: Her temp is crashing — get the isolette warmer up and wrap her, we can't let her get cold.
- brief: 미숙아의 급격한 체온 저하를 인지하고 신생아 체온을 긴급히 유지하세요.
- goals: ['미숙아의 저체온 위기를 인지한다', '능동 보온으로 체온을 긴급히 유지한다']
- keyPhrases: ["I'm raising the room and warmer temperature now.", "Let's wrap her and use warmed fluids and gases.", "I'll keep monitoring her temp every few minutes."]

### 20.0 (keyPhrase) — 바뀐 필드: ko, chunks, decoy
지금:
  en: I'm raising the room and warmer temperature now.
  ko: 지금 수술실과 보온기 온도를 올리고 있어요.
  chunks: I'm raising / the room and warmer temperature / now / .
  goal: 2 · tag: 온도 올리기 · icon: fire
  why: raising은 지금 올리는 중이라는 진행형이고, room and warmer로 방과 보온기 두 곳을 함께 올려 열 손실을 막아요.
  distractorsKo: ['온도를 올릴 보온기 전원부터 볼게요.', '미숙아는 피부가 얇아 열을 빨리 잃어요.']
  blank: raising ← ['dimming', 'raising', 'covering', 'signing']
  decoy: the room and warmer humidity
    decoy@0: the room and warmer humidity the room and warmer temperature now.
    decoy@1: I'm raising the room and warmer humidity now.
    decoy@2: I'm raising the room and warmer temperature the room and warmer humidity.
검토 B가 본 옛 값:
  en: I'm raising the room and warmer temperature now.
  ko: 지금 병실과 보온기 온도를 올리고 있어요.
  chunks: I'm raising / the room and warmer / temperature now / .
  goal: 2 · tag: 온도 올리기 · icon: fire
  why: raising은 지금 올리는 중이라는 진행형이고, room and warmer로 방과 보온기 두 곳을 함께 올려 열 손실을 막아요.
  distractorsKo: ['온도를 올릴 보온기 전원부터 볼게요.', '미숙아는 피부가 얇아 열을 빨리 잃어요.']
  blank: raising ← ['dimming', 'raising', 'covering', 'signing']
  decoy: and humidity

### 20.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Let's wrap her and use warmed fluids and gases.
  ko: 아이를 감싸고 데운 수액과 가스를 쓰죠.
  chunks: Let's / wrap her / and use / warmed fluids and gases / .
  goal: 2 · tag: 감싸기 · icon: bandage
  why: wrap her으로 몸을 감싸는 것과 warmed fluids and gases로 몸속으로 들어가는 것을 데워 쓰는 두 겹의 보온 방법을 말해요.
  distractorsKo: ['아이를 감쌀 데운 담요를 바로 꺼내죠.', '감싸면 피부로 잃는 열이 줄어요.']
  blank: gases ← ['scales', 'pens', 'gases', 'carts']
  decoy: and sing
    decoy@0: and sing wrap her and use warmed fluids and gases.
    decoy@1: Let's and sing and use warmed fluids and gases.
    decoy@2: Let's wrap her and sing warmed fluids and gases.
    decoy@3: Let's wrap her and use and sing.
검토 B가 본 옛 값:
  en: Let's wrap her and use warmed fluids and gases.
  ko: 아이를 감싸고 데운 수액과 가스를 쓰죠.
  chunks: Let's wrap her / and use / warmed fluids / and gases / .
  goal: 2 · tag: 감싸기 · icon: bandage
  why: wrap her으로 몸을 감싸는 것과 warmed fluids and gases로 몸속으로 들어가는 것을 데워 쓰는 두 겹의 보온 방법을 말해요.
  distractorsKo: ['아이를 감쌀 데운 담요를 바로 꺼내죠.', '감싸면 피부로 잃는 열이 줄어요.']
  blank: gases ← ['scales', 'pens', 'gases', 'carts']
  decoy: and sing

### 20.3 — 바뀐 필드: chunks
지금:
  en: Her temp dropped almost a full degree in ten minutes.
  ko: 체온이 10분 만에 거의 1도나 떨어졌어요.
  chunks: Her temp / dropped / almost a full degree / in ten minutes / .
  goal: 1 · tag: 저체온 보고 · icon: monitor
  why: dropped almost a full degree로 떨어진 양을, in ten minutes로 걸린 시간을 함께 말해 변화의 속도가 위험하다는 점을 알려요.
  distractorsKo: ['체온이 10분 만에 거의 2도나 떨어졌어요.', '체온이 5분 만에 거의 1도나 떨어졌어요.']
  blank: degree ← ['degree', 'pound', 'inch', 'gram']
  decoy: in the isolette
    decoy@0: in the isolette dropped almost a full degree in ten minutes.
    decoy@1: Her temp in the isolette almost a full degree in ten minutes.
    decoy@2: Her temp dropped in the isolette in ten minutes.
    decoy@3: Her temp dropped almost a full degree in the isolette.
검토 B가 본 옛 값:
  en: Her temp dropped almost a full degree in ten minutes.
  ko: 체온이 10분 만에 거의 1도나 떨어졌어요.
  chunks: Her temp dropped / almost a full / degree / in ten minutes / .
  goal: 1 · tag: 저체온 보고 · icon: monitor
  why: dropped almost a full degree로 떨어진 양을, in ten minutes로 걸린 시간을 함께 말해 변화의 속도가 위험하다는 점을 알려요.
  distractorsKo: ['체온이 10분 만에 거의 2도나 떨어졌어요.', '체온이 5분 만에 거의 1도나 떨어졌어요.']
  blank: degree ← ['degree', 'pound', 'inch', 'gram']
  decoy: in the isolette

### 20.4 — 바뀐 필드: en, ko, chunks, tag, why
지금:
  en: I'll grab the extra blankets and shut the isolette door.
  ko: 여분의 담요를 가져오고 인큐베이터 문을 닫을게요.
  chunks: I'll grab / the extra blankets / and shut / the isolette door / .
  goal: 2 · tag: 담요·문 · icon: bell
  why: I'll로 내가 하겠다고 말하고, grab과 shut 두 동작을 and로 이어 보온과 열 손실 차단을 연속으로 맡는다고 알려요.
  distractorsKo: ['인큐베이터 문이 열리면 따뜻한 공기가 빠져나가요.', '미숙아는 큰 머리로 열을 특히 많이 잃어요.']
  blank: blankets ← ['wipes', 'blankets', 'gowns', 'charts']
  decoy: and paint
    decoy@0: and paint the extra blankets and shut the isolette door.
    decoy@1: I'll grab and paint and shut the isolette door.
    decoy@2: I'll grab the extra blankets and paint the isolette door.
    decoy@3: I'll grab the extra blankets and shut and paint.
검토 B가 본 옛 값:
  en: Grab the extra blankets and shut the isolette door.
  ko: 여분의 담요를 가져오고 인큐베이터 문을 닫으세요.
  chunks: Grab the extra / blankets / and shut / the isolette door / .
  goal: 2 · tag: 담요·문 지시 · icon: bell
  why: Grab과 shut으로 두 동작을 and로 이어 말해, 보온과 열 손실 차단을 연속해서 하라는 짧은 지시예요.
  distractorsKo: ['인큐베이터 문이 열리면 따뜻한 공기가 빠져나가요.', '미숙아는 큰 머리로 열을 특히 많이 잃어요.']
  blank: blankets ← ['wipes', 'blankets', 'gowns', 'charts']
  decoy: and paint

