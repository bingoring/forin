# or-anaphylaxis — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 105개, 뉘앙스 63문항, order 21장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].

(이 파일은 상황 7~13만 담은 나눔본이다.)

## 7. 기관지 경련 감시 — seed 바뀜, 전부 실음
- persona: Alan Reeves (선임 순회간호사) · mood neutral · 상황 판단이 빠름 · 방을 살피며 필요한 것을 묻는다 · role colleague
- tagline: Just checking on your room — is everything okay in here?
- brief: 기관지 경련의 징후인 wheeze를 감시하세요.
- goals: ['기관지 경련의 징후를 감지한다', '환기 저항 증가를 알리고 도움을 더 부른다']
- keyPhrases: ["There's wheezing and rising airway pressures.", "It's getting hard to ventilate her.", "This looks like bronchospasm, let's escalate."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, persona.mood, tagline, goals
  - 옛 persona: 마취과 의사 · worried · 청진 소견에 민감함 · 소견을 단호히 전한다
  - 옛 tagline: I'm hearing wheeze and the peak pressures are up, watch for bronchospasm.
  - 옛 goals: ['기관지 경련의 징후를 감지한다', '환기 저항 증가를 보고하고 대응을 시작한다']

### 7.0 (keyPhrase) — B와 다른 필드: chunks, why, decoy
지금:
  en: There's wheezing and rising airway pressures.
  ko: 쌕쌕거림과 기도압 상승이 있어요.
  chunks: There's / wheezing / and rising airway pressures / .
  goal: 1 · tag: 호흡 보고 · icon: stetho
  why: 마취과가 들은 소리와 화면의 변화를 함께 전하면 근거 두 가지가 한 번에 들려요.
  distractorsKo: ['산소 포화도가 조금씩 내려가고 있어요.', '기도압 알람은 설정값에서 울려요.']
  blank: wheezing ← ['clapping', 'wheezing', 'hiccups', 'sneezing']
  decoy: and rising table height
    decoy@0: and rising table height wheezing and rising airway pressures.
    decoy@1: There's and rising table height and rising airway pressures.
    decoy@2: There's wheezing and rising table height.
검토 B가 본 옛 값:
  en: There's wheezing and rising airway pressures.
  ko: 쌕쌕거림과 기도압 상승이 있어요.
  chunks: There's wheezing / and rising / airway pressures / .
  goal: 1 · tag: 호흡 보고 · icon: stetho
  why: 들리는 소리와 화면의 변화를 함께 말하면 근거 두 가지가 한 번에 전해져요.
  distractorsKo: ['산소 포화도가 조금씩 내려가고 있어요.', '기도압 알람은 설정값에서 울려요.']
  blank: wheezing ← ['clapping', 'wheezing', 'hiccups', 'sneezing']
  decoy: table height

### 7.1 (keyPhrase) — B와 다른 필드: chunks, why
지금:
  en: It's getting hard to ventilate her.
  ko: 환기시키기가 점점 힘들어지고 있어요.
  chunks: It's getting / hard / to ventilate her / .
  goal: 2 · tag: 환기 어려움 · icon: faceWorried
  why: getting으로 지금도 나빠지는 중이라는 흐름이 보여요. 환기가 힘든지는 마취과의 말과 기도압 경보로 알아요.
  distractorsKo: ['입술 색이 점점 파래지고 있어요.', '쌕쌕거림이 줄면 공기가 막힌 것일 수 있어요.']
  blank: ventilate ← ['shave', 'ventilate', 'photograph', 'weigh']
  decoy: to pronounce
    decoy@0: to pronounce hard to ventilate her.
    decoy@1: It's getting to pronounce to ventilate her.
    decoy@2: It's getting hard to pronounce.
검토 B가 본 옛 값:
  en: It's getting hard to ventilate her.
  ko: 환기시키기가 점점 힘들어지고 있어요.
  chunks: It's getting hard / to ventilate / her / .
  goal: 2 · tag: 환기 어려움 · icon: faceWorried
  why: getting을 쓰면 상태가 지금도 나빠지는 중이라는 흐름이 보여요.
  distractorsKo: ['입술 색이 점점 파래지고 있어요.', '쌕쌕거림이 줄면 공기가 막힌 것일 수 있어요.']
  blank: ventilate ← ['shave', 'ventilate', 'photograph', 'weigh']
  decoy: to pronounce

### 7.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: This looks like bronchospasm, let's escalate.
  ko: 기관지 경련 같아요, 대응 단계를 높입시다.
  chunks: This looks / like bronchospasm / , let's escalate / .
  goal: 2 · tag: 대응 격상 · icon: siren
  why: looks like로 판단의 여지를 두면서 let's로 바로 움직이자고 해요.
  distractorsKo: ['단계를 높인 까닭을 함께 적어 둡시다.', '높인 단계에 맞춰 각자 할 일을 나눕시다.']
  blank: bronchospasm ← ['bronchospasm', 'nosebleed', 'heartburn', 'fatigue']
  decoy: like a nosebleed
    decoy@0: like a nosebleed like bronchospasm, let's escalate.
    decoy@1: This looks like a nosebleed, let's escalate.
    decoy@2: This looks like bronchospasm like a nosebleed.

### 7.3 — B와 다른 필드: 없음
지금:
  en: Her airway pressure keeps rising every breath.
  ko: 환자의 기도압이 숨 쉴 때마다 계속 오르고 있어요.
  chunks: Her airway pressure / keeps rising / every breath / .
  goal: 1 · tag: 압력 상승 · icon: chartup
  why: every breath를 붙이면 한 번 튄 값이 아니라 이어지는 변화라는 게 전해져요.
  distractorsKo: ['숨 쉴 때마다 쌕쌕거림이 더 길게 들리고 있어요.', '기도압 값은 마취 기록지에 순서대로 남고 있어요.']
  blank: breath ← ['week', 'shift', 'meal', 'breath']
  decoy: Her armboard
    decoy@0: Her armboard keeps rising every breath.
    decoy@1: Her airway pressure Her armboard every breath.
    decoy@2: Her airway pressure keeps rising Her armboard.

### 7.4 — B와 다른 필드: 없음
지금:
  en: Anesthesia wants a bronchodilator — can you bring one in?
  ko: 마취과가 기관지 확장제를 달라고 해요. 하나 가져다주시겠어요?
  chunks: Anesthesia wants / a bronchodilator / — can you / bring one in / ?
  goal: 2 · tag: 약 요청 · icon: pill
  why: 누가 무엇을 찾는지 먼저 말하면 동료가 되묻지 않고 움직여요. 어떤 약을 쓸지는 마취과가 정하고, 간호사는 그 요청을 전해요.
  distractorsKo: ['마취과가 확장제를 넣었어요. 숨소리를 같이 들어 주시겠어요?', '가져오신 확장제의 용량을 마취과에 다시 읽어 주시겠어요?']
  blank: bring ← ['tape', 'paint', 'bring', 'steam']
  decoy: a bookshelf
    decoy@0: a bookshelf a bronchodilator — can you bring one in?
    decoy@1: Anesthesia wants a bookshelf — can you bring one in?
    decoy@2: Anesthesia wants a bronchodilator a bookshelf bring one in?
    decoy@3: Anesthesia wants a bronchodilator — can you a bookshelf?

### 뉘앙스 7·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-wheeze
    cue: '순회간호사 → 마취과 의사: 쌕 소리가 들린 것 같은데 확실하지 않아요. 들은 만큼 말하려면?'
    scale:
    - I think I may be hearing a wheeze.
    - I'm hearing a loud, clear wheeze.
    - She's in full-blown bronchospasm now.
    answerAt: 0
    why: 확실하지 않은 소리는 확실하지 않다고 말해야 의사가 직접 들어 확인해요. 기관지 경련이라고 단정하는 것은 앞서가요.
    example: I think I may be hearing a wheeze.
    exKo: 쌕 소리가 들리는 것 같아요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-wheeze
    cue: '순회간호사 → 마취과 의사: 쌕 소리가 들린 것 같은데 확실하지 않아요. 들은 만큼 말하려면?'
    scale:
    - I think I may be hearing a wheeze.
    - I'm hearing a loud, clear wheeze.
    - She's in full-blown bronchospasm now.
    answerAt: 0
    why: 확실하지 않은 소리는 확실하지 않다고 말해야 의사가 직접 들어 확인해요. 기관지 경련이라는 판단은 앞서가요.
    example: I think I may be hearing a wheeze.
    exKo: 쌕 소리가 들리는 것 같아요.

### 뉘앙스 7·1 context — B와 같음
지금:
    kind: context
    words:
    - w-bronchospasm
    word: bronchospasm
    ko: 기관지 경련
    scenes:
    - who: 마취과 의사에게
      icon: speech
      en: I'm worried this is bronchospasm.
      ok: true
    - who: 보호자에게
      icon: me
      en: Your mother had an episode of bronchospasm.
      ok: false
      fix: Her airways tightened up, so it was harder to get air in.
    - who: 수술 기록
      icon: board
      en: Bronchospasm noted by the team; time recorded.
      ok: true
    why: bronchospasm은 보호자에게 낯선 말이에요. 숨길이 조여 공기가 잘 안 들어갔다고 풀어요.

### 뉘앙스 7·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-airway
    - w-pressure
    - w-rise
    who: 마취과 의사에게 · 모니터를 보고
    icon: speech
    before:
    - 'Her airway pressures are '
    - changing
    - .
    options:
    - climbing
    - changing
    - from a kinked tube
    answer: climbing
    notes:
      climbing: 어느 쪽으로 변하는지 바로 전해져요.
      changing: 올랐는지 내렸는지 알 수 없어요.
      from a kinked tube: 확인하지 않은 원인을 단정해요.
    why: 본 변화의 방향을 말하면 의사가 바로 판단할 수 있어요.
    ko: 기도압이 오르고 있어요.

### order 7 — B와 같음
지금:
  ko 방 상황을 묻는 말에 답하기 · why 괜찮지 않다고 먼저 말하고, 손이 필요하다고 한 뒤, 가져올 것을 부탁하고, 약 이름은 복창하겠다고 해요.
  - No, she's wheezing and her airway pressure keeps climbing. | 아니요, 쌕쌕거리고 기도압이 계속 올라요. | 상태
  - Anesthesia's working on that now, and they need more hands. | 마취과가 지금 그걸 보고 있고 손이 더 필요해요. | 호출
  - Since they're short on hands, could you bring the inhaled meds cart? | 손이 부족하니 흡입약 카트를 가져다주시겠어요? | 부탁
  - When you're back, I'll read back whatever drug they name. | 돌아오시면 마취과가 말하는 약을 제가 복창할게요. | 복창

## 8. 원인 물질 중단 — seed 바뀜, 전부 실음
- persona: Sandra Lopez (신규 순회간호사) · mood anxious · 경험이 적어 당황함 · 본 것을 다급하게 알리고 할 일을 묻는다 · role colleague
- tagline: She turned red right after that bag went up, and anesthesia knows — what do I do?
- brief: 아나필락시스가 의심되는 순간, 당황한 신규 동료에게 원인 물질부터 중단하게 하세요.
- goals: ['의심 원인 물질을 즉시 중단한다', '라텍스 등 접촉 원인을 제거한다']
- keyPhrases: ['Stop whatever we just started.', 'Clamp the antibiotic and swap the IV tubing.', 'Remove any latex from contact too.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, brief, keyPhrases
  - 옛 persona: 마취간호사 · anxious · 즉각 행동함 · 명령형으로 지시한다
  - 옛 tagline: Stop the antibiotic infusion now, it may be the trigger.
  - 옛 brief: 아나필락시스가 의심되면 원인 물질을 즉시 중단하세요.
  - 옛 keyPhrases: ['Stop whatever we just started.', 'Clamp the antibiotic and swap the line.', 'Remove any latex from contact too.']

### 8.0 (keyPhrase) — B와 다른 필드: chunks, why, distractorsKo
지금:
  en: Stop whatever we just started.
  ko: 방금 시작한 건 뭐든 중단하세요.
  chunks: Stop / whatever / we just started / .
  goal: 1 · tag: 즉시 중단 · icon: cross
  why: whatever we just started는 이름을 따지기 전에 방금 것부터 멈추라는 말이에요. 멈추는 것은 약이고, 정맥 라인은 그대로 지켜요.
  distractorsKo: ['멈춰도 정맥 라인은 빼지 마세요.', '중단한 백은 버리지 말고 남기세요.']
  blank: started ← ['folded', 'counted', 'started', 'cleaned']
  decoy: just folded
    decoy@0: just folded whatever we just started.
    decoy@1: Stop just folded we just started.
    decoy@2: Stop whatever just folded.
검토 B가 본 옛 값:
  en: Stop whatever we just started.
  ko: 방금 시작한 건 뭐든 중단하세요.
  chunks: Stop / whatever we / just started / .
  goal: 1 · tag: 즉시 중단 · icon: cross
  why: whatever we just started는 이름을 따지기 전에 방금 것부터 멈추라는 말이에요. 멈추는 것은 약이고, 정맥로는 그대로 지켜요.
  distractorsKo: ['중단해도 정맥로는 빼지 마세요.', '중단한 백은 버리지 말고 남기세요.']
  blank: started ← ['folded', 'counted', 'started', 'cleaned']
  decoy: just folded

### 8.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo, blank
지금:
  en: Clamp the antibiotic and swap the IV tubing.
  ko: 항생제를 잠그고 수액 세트를 교체하세요.
  chunks: Clamp the antibiotic / and swap / the IV tubing / .
  goal: 1 · tag: 세트 교체 · icon: redo
  why: Clamp와 swap을 순서대로 말해 먼저 막고 그다음 바꾸게 해요. 바꾸는 것은 약이 남아 있는 수액 세트이고, 정맥 라인은 그대로 둬요.
  distractorsKo: ['잠근 항생제의 이름을 소리 내어 읽으세요.', '교체한 세트에 새 수액을 흘려보내세요.']
  blank: tubing ← ['sponge', 'tubing', 'blanket', 'stool']
  decoy: the gown
    decoy@0: the gown and swap the IV tubing.
    decoy@1: Clamp the antibiotic the gown the IV tubing.
    decoy@2: Clamp the antibiotic and swap the gown.
검토 B가 본 옛 값:
  en: Clamp the antibiotic and swap the line.
  ko: 항생제를 잠그고 라인을 교체하세요.
  chunks: Clamp the antibiotic / and swap / the line / .
  goal: 1 · tag: 라인 교체 · icon: redo
  why: Clamp와 swap을 순서대로 말해 먼저 막고 그다음 바꾸게 해요.
  distractorsKo: ['교체하는 라인에는 수액만 채우세요.', '잠근 항생제 백은 원인 확인용으로 남기세요.']
  blank: line ← ['gown', 'line', 'drape', 'pillow']
  decoy: the gown

### 8.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Remove any latex from contact too.
  ko: 환자에게 닿는 라텍스도 모두 치우세요.
  chunks: Remove any latex / from contact / too / .
  goal: 2 · tag: 라텍스 제거 · icon: shield
  why: too를 붙여 약만이 아니라 접촉 물질도 함께 빼자고 해요.
  distractorsKo: ['라텍스 없는 물품을 손 가까이 두세요.', '제거한 라텍스는 방 밖에 모으세요.']
  blank: latex ← ['latex', 'cotton', 'paper', 'steel']
  decoy: with a ruler
    decoy@0: with a ruler from contact too.
    decoy@1: Remove any latex with a ruler too.
    decoy@2: Remove any latex from contact with a ruler.

### 8.3 — B와 다른 필드: why
지금:
  en: Leave her IV line in, and switch only the tubing.
  ko: 정맥 라인은 그대로 두고 수액 세트만 바꾸세요.
  chunks: Leave / her IV line in / , and switch / only the tubing / .
  goal: 1 · tag: 라인 유지 · icon: lock
  why: 바꾸는 것은 약이 남아 있는 수액 세트예요. 정맥 라인까지 빼면 에피와 수액이 들어갈 길을 잃어요.
  distractorsKo: ['바꾼 세트에는 연결한 날짜를 붙이세요.', '새 세트는 공기를 모두 빼고 연결하세요.']
  blank: IV ← ['fishing', 'phone', 'laundry', 'IV']
  decoy: the pillowcase
    decoy@0: the pillowcase her IV line in, and switch only the tubing.
    decoy@1: Leave the pillowcase, and switch only the tubing.
    decoy@2: Leave her IV line in the pillowcase only the tubing.
    decoy@3: Leave her IV line in, and switch the pillowcase.
검토 B가 본 옛 값:
  en: Leave her IV line in, and switch only the tubing.
  ko: 정맥 라인은 그대로 두고 수액 세트만 바꾸세요.
  chunks: Leave / her IV line in / , and switch / only the tubing / .
  goal: 1 · tag: 라인 유지 · icon: lock
  why: 바꾸는 것은 약이 남아 있는 수액 세트예요. 정맥로까지 빼면 에피와 수액이 들어갈 길을 잃어요.
  distractorsKo: ['바꾼 세트에는 연결한 날짜를 붙이세요.', '새 세트는 공기를 모두 빼고 연결하세요.']
  blank: IV ← ['fishing', 'phone', 'laundry', 'IV']
  decoy: the pillowcase

### 8.4 — B와 다른 필드: 없음
지금:
  en: Take any latex gloves out of the room now.
  ko: 라텍스 장갑은 지금 방에서 모두 치우세요.
  chunks: Take / any latex gloves / out of the room / now / .
  goal: 2 · tag: 장갑 치우기 · icon: run
  why: out of the room now까지 말해 벗어 두는 데서 그치지 않게 해요.
  distractorsKo: ['라텍스 장갑을 만진 사람은 손을 닦으세요.', '치운 장갑 대신 라텍스 없는 것을 놓으세요.']
  blank: gloves ← ['clocks', 'charts', 'blankets', 'gloves']
  decoy: Paint
    decoy@0: Paint any latex gloves out of the room now.
    decoy@1: Take Paint out of the room now.
    decoy@2: Take any latex gloves Paint now.
    decoy@3: Take any latex gloves out of the room Paint.

### 뉘앙스 8·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-latex
    - w-remove
    cue: '순회간호사 → 마취간호사: 환자 곁의 라텍스 제품을 지금 치우는 중이고 아직 끝나지 않았어요. 진행 상태를 맞게 말하려면?'
    scale:
    - I noticed some latex over there.
    - I'm pulling the latex away now.
    - All the latex is already gone.
    answerAt: 1
    why: 알아차림, 치우는 중, 다 치움은 다른 상태예요. 끝나지 않았는데 다 치웠다고 하면 남은 노출을 아무도 다시 보지 않아요.
    example: I'm pulling the latex away now.
    exKo: 지금 라텍스를 치우고 있어요.

### 뉘앙스 8·1 context — B와 다름
지금:
    kind: context
    words:
    - w-latex
    - w-contact
    word: latex
    ko: 라텍스
    scenes:
    - who: 마취간호사에게
      icon: speech
      en: I pulled the latex, the stretchy rubber some people react to, off the field.
      ok: false
      fix: I pulled the latex off the field.
    - who: 보호자에게
      icon: me
      en: We're taking all latex items away from her.
      ok: true
    - who: 수술 기록
      icon: board
      en: Latex items removed; time recorded.
      ok: true
    why: latex는 보호자도 알아듣는 말이에요. 다만 위기 중에 동료에게 라텍스가 무엇인지까지 풀어 말하면 알림이 늦어져요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-latex
    - w-contact
    word: latex
    ko: 라텍스
    scenes:
    - who: 위기 중 마취간호사에게
      icon: speech
      en: I pulled the latex, the stretchy rubber some people react to, off the field.
      ok: false
      fix: I pulled the latex off the field.
    - who: 보호자에게
      icon: me
      en: We're taking all latex items away from her.
      ok: true
    - who: 수술 기록
      icon: board
      en: Latex items removed; time recorded.
      ok: true
    why: latex는 보호자도 알아듣는 말이에요. 다만 위기 중에 동료에게 라텍스가 무엇인지까지 풀어 말하면 알림이 늦어져요.

### 뉘앙스 8·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-antibiotic
    - w-clamp
    who: 마취간호사에게 · 한 일 알리기
    icon: speech
    before:
    - 'The antibiotic is '
    - taken care of
    - .
    options:
    - taken care of
    - clamped off
    - out of her system
    answer: clamped off
    notes:
      taken care of: 잠갔는지 뺐는지 알 수 없어요.
      clamped off: 잠겼다는 상태가 정확히 전해져요.
      out of her system: 이미 들어간 약은 몸에 남아 있으니 사실이 아니에요.
    why: 원인으로 의심되는 주입은 어떤 상태가 됐는지 분명히 말해야 팀이 다시 확인하지 않아도 돼요.
    ko: 항생제는 잠갔어요.

### order 8 — B와 다름
지금:
  ko 원인 물질 끊는 순서 · why 들어가는 것부터 막고, 정맥 라인은 둔 채 세트만 바꾸고, 닿은 라텍스를 치운 뒤, 백을 검사용으로 남겨요.
  - Clamp that antibiotic bag first — don't let any more run in. | 그 항생제 백부터 잠그세요. 더 들어가면 안 돼요. | 중단
  - Good, it's clamped — now swap the tubing but keep her IV in. | 네, 잠겼어요. 이제 수액 세트를 바꾸되 정맥 라인은 두세요. | 교체
  - With clean tubing on, take any latex off her skin too. | 새 세트를 달았으니 피부에 닿은 라텍스도 치우세요. | 라텍스
  - Once the latex is off, save that clamped bag for the workup. | 라텍스를 치웠으면 잠근 백은 검사용으로 남기세요. | 보관
검토 B가 본 옛 order:
  ko 원인 물질 끊는 순서 · why 들어가는 것부터 막고, 정맥로는 둔 채 세트만 바꾸고, 닿은 라텍스를 치운 뒤, 백을 검사용으로 남겨요.
  - Clamp that antibiotic bag first — don't let any more run in. | 그 항생제 백부터 잠그세요. 더 들어가면 안 돼요. | 중단
  - Good, it's clamped — now swap the tubing but keep her IV in. | 네, 잠겼어요. 이제 수액 세트를 바꾸되 정맥로는 두세요. | 교체
  - With clean tubing on, take any latex off her skin too. | 새 세트를 달았으니 피부에 닿은 라텍스도 치우세요. | 라텍스
  - Once the latex is off, save that clamped bag for the workup. | 라텍스를 치웠으면 잠근 백은 검사용으로 남기세요. | 보관

## 9. 항생제 유발 반응 — seed 바뀜, 전부 실음
- persona: Paul Griffin (마취과 의사) · mood worried · 직전에 들어간 약부터 따짐 · 무엇이 들어갔는지 짧게 묻는다 · role colleague
- tagline: She was fine a minute ago — what went in right before this?
- brief: 항생제 유발 반응을 인지하고 대응하세요.
- goals: ['항생제와 반응의 시간 관계를 파악한다', '주입을 멈추고, 대응 경로를 시작할지 묻는다']
- keyPhrases: ['The timing points to the antibiotic.', "I'm stopping the infusion and noting the dose and time.", 'Should we start the anaphylaxis pathway?']
- 바뀐 seed 필드: tagline, persona.personality, persona.speakingStyle, goals, keyPhrases
  - 옛 persona: 마취과 의사 · worried · 인과를 빠르게 추론함 · 판단 근거를 밝힌다
  - 옛 tagline: She reacted right after the cefazolin, let's treat this as antibiotic anaphylaxis.
  - 옛 goals: ['항생제와 반응의 시간 관계를 파악한다', '원인을 중단하고 대응 경로를 시작한다']
  - 옛 keyPhrases: ['The timing points to the antibiotic.', 'Stop the infusion and note the dose and time.', "Let's start the anaphylaxis pathway."]

### 9.0 (keyPhrase) — B와 다른 필드: why
지금:
  en: The timing points to the antibiotic.
  ko: 시점을 보면 항생제가 의심돼요.
  chunks: The timing / points to / the antibiotic / .
  goal: 1 · tag: 시점 근거 · icon: calendar
  why: points to는 확정이 아니라 근거가 가리키는 쪽을 말하는 표현이에요. 원인은 나중에 검사로 확인해요.
  distractorsKo: ['시간 관계는 투여 순서로 따져요.', '첫 투여에도 반응은 생겨요.']
  blank: timing ← ['color', 'price', 'timing', 'size']
  decoy: the thermostat
    decoy@0: the thermostat points to the antibiotic.
    decoy@1: The timing the thermostat the antibiotic.
    decoy@2: The timing points to the thermostat.
검토 B가 본 옛 값:
  en: The timing points to the antibiotic.
  ko: 시점을 보면 항생제가 의심돼요.
  chunks: The timing / points to / the antibiotic / .
  goal: 1 · tag: 시점 근거 · icon: calendar
  why: points to는 확정 대신 근거가 가리키는 쪽을 말하는 표현이에요.
  distractorsKo: ['시간 관계는 투여 순서로 따져요.', '첫 투여에도 반응은 생겨요.']
  blank: timing ← ['color', 'price', 'timing', 'size']
  decoy: the thermostat

### 9.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: I'm stopping the infusion and noting the dose and time.
  ko: 주입을 멈추고 용량과 시각을 기록할게요.
  chunks: I'm stopping / the infusion / and noting / the dose and time / .
  goal: 2 · tag: 중단·기록 · icon: pencil
  why: I'm stopping을 먼저 두고 noting을 뒤에 두어 기록 때문에 중단이 밀리지 않게 해요. 진행형이라 지금 하고 있다는 보고로 들려요.
  distractorsKo: ['주입을 멈추고 백에 적힌 약 이름을 크게 읽을게요.', '주입을 멈추고 항생제 백을 보관해 둘게요.']
  blank: infusion ← ['footrest', 'infusion', 'dressing', 'armrest']
  decoy: the ceiling color
    decoy@0: the ceiling color the infusion and noting the dose and time.
    decoy@1: I'm stopping the ceiling color and noting the dose and time.
    decoy@2: I'm stopping the infusion the ceiling color the dose and time.
    decoy@3: I'm stopping the infusion and noting the ceiling color.
검토 B가 본 옛 값:
  en: Stop the infusion and note the dose and time.
  ko: 주입을 중단하고 용량과 시각을 기록하세요.
  chunks: Stop the infusion / and note / the dose / and time / .
  goal: 2 · tag: 중단·기록 · icon: pencil
  why: Stop을 먼저 두고 note를 뒤에 두어 기록 때문에 중단이 밀리지 않게 해요.
  distractorsKo: ['주입을 중단하게 펌프 앞을 비키세요.', '중단한 항생제 백은 검토용으로 챙기세요.']
  blank: infusion ← ['suction', 'infusion', 'dressing', 'traction']
  decoy: the weight

### 9.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Should we start the anaphylaxis pathway?
  ko: 아나필락시스 대응 경로를 시작할까요?
  chunks: Should we / start / the anaphylaxis pathway / ?
  goal: 2 · tag: 대응 질문 · icon: run
  why: pathway는 아나필락시스 때 할 일을 순서대로 정해 둔 절차를 가리켜요. 시작할지는 의사가 정하니 Should we…?로 물어요.
  distractorsKo: ['대응 경로의 첫 단계를 제가 읽을까요?', '대응 경로를 시작한 시각도 적을까요?']
  blank: pathway ← ['pathway', 'blanket', 'armrest', 'laundry']
  decoy: the anaphylaxis poster
    decoy@0: the anaphylaxis poster start the anaphylaxis pathway?
    decoy@1: Should we the anaphylaxis poster the anaphylaxis pathway?
    decoy@2: Should we start the anaphylaxis poster?
검토 B가 본 옛 값:
  en: Let's start the anaphylaxis pathway.
  ko: 아나필락시스 대응 경로를 시작합시다.
  chunks: Let's / start / the anaphylaxis pathway / .
  goal: 2 · tag: 대응 시작 · icon: run
  why: pathway라는 말은 정해진 순서대로 함께 움직이자는 뜻을 담아요.
  distractorsKo: ['대응 경로를 시작하는 지침 카드를 펼칩시다.', '대응에 필요한 응급 카트를 옮깁시다.']
  blank: pathway ← ['pathway', 'meeting', 'survey', 'break']
  decoy: the warming protocol

### 9.3 — B와 다른 필드: 없음
지금:
  en: I'm writing down exactly when the reaction began.
  ko: 반응이 정확히 언제 시작됐는지 적고 있어요.
  chunks: I'm writing down / exactly when / the reaction began / .
  goal: 1 · tag: 시작 시각 · icon: pencil
  why: exactly when으로 대략이 아니라 정확한 시각을 남긴다고 알려요. 적는 사람이 있으면 의사는 치료에 집중할 수 있어요.
  distractorsKo: ['반응이 처음 보인 화면의 활력을 뽑고 있어요.', '반응 전에 넣은 약병을 모으고 있어요.']
  blank: began ← ['began', 'rhymed', 'parked', 'froze']
  decoy: the drapes arrived
    decoy@0: the drapes arrived exactly when the reaction began.
    decoy@1: I'm writing down the drapes arrived the reaction began.
    decoy@2: I'm writing down exactly when the drapes arrived.

### 9.4 — B와 다른 필드: 없음
지금:
  en: Do you think this antibiotic is the most likely cause?
  ko: 이 항생제가 가장 유력한 원인이라고 보세요?
  chunks: Do you think / this antibiotic / is the most likely / cause / ?
  goal: 1 · tag: 원인 질문 · icon: magnify
  why: Do you think로 원인 판단을 의사에게 물어요. 간호사는 시간 관계를 알리고, 확정은 나중 평가에서 해요.
  distractorsKo: ['이 항생제 반응이 검사로 가려진다고 보세요?', '이 항생제를 알레르기 목록에 올려야 한다고 보세요?']
  blank: cause ← ['outcome', 'order', 'excuse', 'cause']
  decoy: color
    decoy@0: color this antibiotic is the most likely cause?
    decoy@1: Do you think color is the most likely cause?
    decoy@2: Do you think this antibiotic color cause?
    decoy@3: Do you think this antibiotic is the most likely color?

### 뉘앙스 9·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-antibiotic
    cue: '순회간호사 → 마취과 의사: 항생제가 들어간 뒤 반응이 시작됐고 원인은 아직 확정되지 않았어요. 시간 관계를 보고하려면?'
    scale:
    - It started after the antibiotic went in.
    - The antibiotic has to be what did this.
    - Nothing but the antibiotic did this.
    answerAt: 0
    why: 간호사가 확실히 말할 수 있는 것은 순서예요. 원인 판단은 의사가 하고, 다른 노출도 함께 따져 봐야 해요.
    example: It started after the antibiotic went in.
    exKo: 항생제가 들어간 뒤에 시작됐어요.

### 뉘앙스 9·1 context — B와 같음
지금:
    kind: context
    words:
    - w-infusion
    word: infusion
    ko: 주입
    scenes:
    - who: 마취과 의사에게
      icon: speech
      en: The antibiotic infusion is stopped.
      ok: true
    - who: 보호자에게
      icon: me
      en: Her infusion has been discontinued.
      ok: false
      fix: We stopped the medicine that was going into her IV.
    - who: 수술 기록
      icon: board
      en: Infusion stopped; dose given and time recorded.
      ok: true
    why: infusion, discontinued는 기록에 맞는 말이에요. 보호자에게는 정맥으로 들어가던 약을 멈췄다고 말해요.

### 뉘앙스 9·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-antibiotic
    - w-begin
    who: 마취과 의사에게 · 시작 시점 알리기
    icon: speech
    before:
    - 'It began '
    - sometime
    - ' after the antibiotic went in.'
    options:
    - sometime
    - long
    - right
    answer: right
    notes:
      sometime: 언제인지 흐려져 원인을 따지기 어려워요.
      long: 직후에 시작한 것과 달라 사실이 바뀌어요.
      right: 투여 직후였다는 시간 관계가 전해져요.
    why: 시간 관계는 원인을 가리는 단서라서 직후인지 한참 뒤인지 정확해야 해요.
    ko: 항생제가 들어간 직후에 시작됐어요.

### order 9 — B와 같음
지금:
  ko 무엇이 들어갔는지 답하기 · why 들어간 약을 먼저 답하고, 껐다고 알린 뒤, 도움을 부르고, 오는 동안 지시를 받아요.
  - The cefazolin — it started just before she turned red. | 세파졸린이요. 붉어지기 바로 전에 들어갔어요. | 답
  - It's off now, clamped and disconnected from her line. | 지금은 잠그고 라인에서 분리했어요. | 중단
  - With it off, I'm calling for extra staff and the code cart. | 껐으니 추가 인력과 응급 카트를 부를게요. | 호출
  - While they're coming, tell me what you need drawn up. | 오는 동안 뽑아 둘 약을 말씀해 주세요. | 지시

## 10. 근이완제 반응 — seed 바뀜, 전부 실음
- persona: Teresa Vance (신규 순회간호사) · mood worried · 배우려는 태도 · 들은 말이 맞는지 이유를 묻는다 · role colleague
- tagline: Anesthesia thinks it was the muscle relaxant — can that really do this?
- brief: 근이완제(NMBA)가 왜 의심되는지 신규 동료에게 설명하고, 약과 시각을 기록하게 하세요.
- goals: ['근이완제가 의심되는 이유를 설명한다', '투여 약물과 시각을 정확히 기록한다']
- keyPhrases: ['NMBAs are a leading cause of OR anaphylaxis.', 'Onset right after induction fits the picture.', 'Document which relaxant and the exact time.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, brief, goals
  - 옛 persona: 마취과 의사 · worried · 약물 반응에 밝음 · 감별 논리를 설명한다
  - 옛 tagline: This started seconds after the rocuronium, so suspect an NMBA reaction.
  - 옛 brief: 근이완제(NMBA) 유발 반응을 감별하고 대응하세요.
  - 옛 goals: ['근이완제를 유력한 원인으로 감별한다', '투여 약물과 시각을 정확히 기록한다']

### 10.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: NMBAs are a leading cause of OR anaphylaxis.
  ko: 근이완제는 수술실 아나필락시스의 주된 원인이에요.
  chunks: NMBAs are / a leading cause / of OR anaphylaxis / .
  goal: 1 · tag: 원인 지식 · icon: pill
  why: a leading cause라고 해 여러 원인 가운데 큰 것이라는 무게만 실어요.
  distractorsKo: ['근이완제는 방금 삽관하면서 함께 준 약이에요.', '트립타아제는 아나필락시스를 따질 때 보는 검사예요.']
  blank: anaphylaxis ← ['hiccups', 'nausea', 'anaphylaxis', 'shivering']
  decoy: a leading brand
    decoy@0: a leading brand a leading cause of OR anaphylaxis.
    decoy@1: NMBAs are a leading brand of OR anaphylaxis.
    decoy@2: NMBAs are a leading cause a leading brand.

### 10.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Onset right after induction fits the picture.
  ko: 유도 직후에 시작된 점이 이 양상과 들어맞아요.
  chunks: Onset / right after induction / fits the picture / .
  goal: 1 · tag: 양상 일치 · icon: compass
  why: fits the picture는 시점과 증상이 맞아떨어진다는 임상 관용 표현이에요.
  distractorsKo: ['유도 직후에는 여러 약이 잇따라 들어가요.', '떨어진 혈압이 이 양상과 잘 어울려요.']
  blank: induction ← ['gauze', 'induction', 'signage', 'paperwork']
  decoy: fits the armboard
    decoy@0: fits the armboard right after induction fits the picture.
    decoy@1: Onset fits the armboard fits the picture.
    decoy@2: Onset right after induction fits the armboard.

### 10.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Document which relaxant and the exact time.
  ko: 어떤 이완제였는지와 정확한 시각을 기록하세요.
  chunks: Document / which relaxant / and the exact time / .
  goal: 2 · tag: 약·시각 기록 · icon: pencil
  why: which와 exact time을 함께 말해 빠지기 쉬운 두 항목을 챙겨요.
  distractorsKo: ['어떤 이완제였는지와 정확한 시각을 말해 주세요.', '기록에 참고하게 이완제 약병을 모아 놓으세요.']
  blank: exact ← ['noisy', 'exact', 'wrinkled', 'salty']
  decoy: which pillow
    decoy@0: which pillow which relaxant and the exact time.
    decoy@1: Document which pillow and the exact time.
    decoy@2: Document which relaxant which pillow.

### 10.3 — B와 다른 필드: 없음
지금:
  en: This reaction started right after we gave rocuronium.
  ko: 로쿠로늄을 준 직후 이 반응이 시작됐어요.
  chunks: This reaction started / right after / we gave rocuronium / .
  goal: 1 · tag: 시점 보고 · icon: bell
  why: 약 이름과 right after를 함께 말해 시간 관계를 사실대로 전해요.
  distractorsKo: ['로쿠로늄은 삽관을 돕는 근이완제예요.', '로쿠로늄 약병은 버리지 않고 뒀어요.']
  blank: reaction ← ['reaction', 'incision', 'transfer', 'count']
  decoy: on the invoice
    decoy@0: on the invoice right after we gave rocuronium.
    decoy@1: This reaction started on the invoice we gave rocuronium.
    decoy@2: This reaction started right after on the invoice.

### 10.4 — B와 다른 필드: 없음
지금:
  en: Note which drug was given and exactly when.
  ko: 어떤 약물을 언제 줬는지 기록하세요.
  chunks: Note which drug / was given / and exactly when / .
  goal: 2 · tag: 투여 기록 · icon: board
  why: Note which … and exactly when처럼 물음의 모양으로 말하면 적을 칸이 분명해져요.
  distractorsKo: ['어떤 약물을 언제 줬는지 말하세요.', '기록과 맞춰 보도록 약병을 모으세요.']
  blank: given ← ['billed', 'stocked', 'spilled', 'given']
  decoy: was stitched
    decoy@0: was stitched was given and exactly when.
    decoy@1: Note which drug was stitched and exactly when.
    decoy@2: Note which drug was given was stitched.

### 뉘앙스 10·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-relaxant
    - w-fit
    cue: '순회간호사 → 마취과 의사: 로쿠로늄 직후에 반응이 시작됐지만 검사로 확인한 것은 없어요. 어느 정도로 말할까요?'
    scale:
    - The relaxant has nothing to do with it.
    - The timing does fit the relaxant.
    - The relaxant is proven to be the cause.
    answerAt: 1
    why: 시간이 맞는다는 것과 원인이 증명됐다는 것은 달라요. 원인 확정은 뒤의 평가에서 해요.
    example: The timing does fit the relaxant.
    exKo: 시간상으로는 이완제와 맞아요.

### 뉘앙스 10·1 context — B와 같음
지금:
    kind: context
    words:
    - w-onset
    - w-induction
    word: onset
    ko: 발현 시점
    scenes:
    - who: 보호자에게
      icon: me
      en: Symptom onset was immediately post-induction.
      ok: false
      fix: It started just after she went to sleep.
    - who: 마취과 의사에게
      icon: speech
      en: Onset was right after induction.
      ok: true
    - who: 수술 기록
      icon: board
      en: Onset time recorded after rocuronium.
      ok: true
    why: onset, post-induction은 의료진의 시간 표현이에요. 보호자에게는 '잠든 직후'라고 풀어요.

### 뉘앙스 10·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-relaxant
    who: 기록을 맡은 신규 간호사에게 · 투여 약 확인
    icon: speech
    before:
    - 'The relaxant she got '
    - was the usual one
    - .
    options:
    - was rocuronium
    - was the usual one
    - was some relaxant
    answer: was rocuronium
    notes:
      was rocuronium: 약 이름을 말해 기록과 평가에 바로 쓸 수 있어요.
      was the usual one: '''평소 것''은 사람마다 다르게 알아들어요.'
      was some relaxant: 어느 약인지 전해지지 않아요.
    why: 원인을 따지려면 약 이름이 그대로 남아야 해요.
    ko: 환자에게 들어간 이완제는 로쿠로늄이었어요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-relaxant
    who: 마취과 의사에게 · 투여 약 확인
    icon: speech
    before:
    - 'The relaxant she got '
    - was the usual one
    - .
    options:
    - was rocuronium
    - was the usual one
    - was some relaxant
    answer: was rocuronium
    notes:
      was rocuronium: 약 이름을 말해 기록과 평가에 바로 쓸 수 있어요.
      was the usual one: '''평소 것''은 사람마다 다르게 알아들어요.'
      was some relaxant: 어느 약인지 전해지지 않아요.
    why: 원인을 따지려면 약 이름이 그대로 남아야 해요.
    ko: 환자에게 들어간 이완제는 로쿠로늄이었어요.

### order 10 — B와 같음
지금:
  ko 근이완제 의심에 답하기 · why 그럴 수 있다고 답하며 투여 시점을 대고, 도움을 부른 뒤, 기록을 맡기고, 적은 것을 되읽어 맞춰요.
  - Yes, they can — and hers went in just before her pressure fell. | 네, 그럴 수 있어요. 혈압이 떨어지기 직전에 들어갔어요. | 답
  - That's reason enough for more help, so I'm calling now. | 그 정도면 도움이 더 필요하니 지금 부를게요. | 호출
  - Help's on the way — write down the drug and exact time. | 도움이 오고 있어요. 약과 정확한 시각을 적어 주세요. | 기록
  - Then read it back to me so we know it matches. | 그다음 맞는지 알 수 있게 제게 되읽어 주세요. | 복창

## 11. 조영제·라텍스 감별 — seed 바뀜, 전부 실음
- persona: George Bailey (마취과 의사) · mood worried · 감별에 신중함 · 약을 하나씩 빼 보고 다른 노출을 묻는다 · role colleague
- tagline: None of my drugs explain this — what else could it be?
- brief: 조영제와 라텍스 중 원인을 감별하세요.
- goals: ['조영제와 라텍스의 반응 양상을 비교한다', '원인을 좁히고 노출을 제거한다']
- keyPhrases: ['Was it the contrast or a latex exposure?', 'Latex reactions often build more slowly.', "Let's remove latex and note the contrast timing."]
- 바뀐 seed 필드: tagline, persona.speakingStyle
  - 옛 persona: 마취과 의사 · worried · 감별에 신중함 · 가능성을 따져 말한다
  - 옛 tagline: We gave contrast and there's latex in the room, let's work out which is the culprit.

### 11.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Was it the contrast or a latex exposure?
  ko: 조영제 때문일까요, 라텍스 노출 때문일까요?
  chunks: Was it / the contrast / or a latex exposure / ?
  goal: 1 · tag: 원인 감별 · icon: magnify
  why: Was it A or B?로 후보 둘을 나란히 놓아 좁혀 보자고 해요.
  distractorsKo: ['조영제와 라텍스 노출 때가 적혀 있을까요?', '조영제와 라텍스 가운데 더 흔한 쪽이 있을까요?']
  blank: exposure ← ['delivery', 'donation', 'exposure', 'invoice']
  decoy: the wallpaper
    decoy@0: the wallpaper the contrast or a latex exposure?
    decoy@1: Was it the wallpaper or a latex exposure?
    decoy@2: Was it the contrast the wallpaper?

### 11.1 (keyPhrase) — B와 다른 필드: why
지금:
  en: Latex reactions often build more slowly.
  ko: 라텍스 반응은 대개 더 느리게 진행돼요.
  chunks: Latex reactions / often build / more slowly / .
  goal: 1 · tag: 진행 속도 · icon: chartup
  why: often으로 늘 그렇다고 단정하지 않아요. 빠르게 시작되는 예도 있어서 느리다는 것만으로 가려내지는 않아요.
  distractorsKo: ['라텍스 장갑을 낀 팀원이 곁에 있어요.', '라텍스가 든 물품은 포장에 표시해요.']
  blank: slowly ← ['loudly', 'evenly', 'slowly', 'neatly']
  decoy: often smell
    decoy@0: often smell often build more slowly.
    decoy@1: Latex reactions often smell more slowly.
    decoy@2: Latex reactions often build often smell.
검토 B가 본 옛 값:
  en: Latex reactions often build more slowly.
  ko: 라텍스 반응은 대개 더 느리게 진행돼요.
  chunks: Latex reactions / often build / more slowly / .
  goal: 1 · tag: 진행 속도 · icon: chartup
  why: often으로 늘 그렇다고 단정하지 않아요.
  distractorsKo: ['라텍스 장갑을 낀 팀원이 곁에 있어요.', '라텍스가 든 물품은 포장에 표시해요.']
  blank: slowly ← ['loudly', 'evenly', 'slowly', 'neatly']
  decoy: often smell

### 11.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's remove latex and note the contrast timing.
  ko: 라텍스를 제거하고 조영제 투여 시각을 기록해요.
  chunks: Let's remove latex / and note / the contrast timing / .
  goal: 2 · tag: 제거·기록 · icon: shield
  why: remove를 앞에 두어 시각을 따지는 동안에도 노출이 이어지지 않게 해요.
  distractorsKo: ['라텍스를 치운 자리에 쓸 물품을 바로 꺼내요.', '라텍스를 제거하고 조영제 투여 시각을 불러요.']
  blank: timing ← ['price', 'timing', 'flavor', 'shelf']
  decoy: the contrast brand
    decoy@0: the contrast brand and note the contrast timing.
    decoy@1: Let's remove latex the contrast brand the contrast timing.
    decoy@2: Let's remove latex and note the contrast brand.

### 11.3 — B와 다른 필드: 없음
지금:
  en: Can a contrast reaction happen this fast?
  ko: 조영제 반응이 이렇게 빨리 일어나기도 하나요?
  chunks: Can / a contrast reaction / happen / this fast / ?
  goal: 1 · tag: 속도 질문 · icon: run
  why: Can…?으로 단정하지 않고 의사에게 물어요. 빠르기만으로 라텍스와 가려낼 수는 없어서 노출 시각도 함께 봐요.
  distractorsKo: ['조영제 반응에도 두드러기가 흔히 나타나나요?', '조영제는 지금 모두 주입된 상태인가요?']
  blank: happen ← ['happen', 'rhyme', 'dance', 'park']
  decoy: a contrast brochure
    decoy@0: a contrast brochure a contrast reaction happen this fast?
    decoy@1: Can a contrast brochure happen this fast?
    decoy@2: Can a contrast reaction a contrast brochure this fast?
    decoy@3: Can a contrast reaction happen a contrast brochure?

### 11.4 — B와 다른 필드: 없음
지금:
  en: Let's figure out which exposure came first.
  ko: 어느 노출이 먼저였는지 알아냅시다.
  chunks: Let's figure out / which exposure / came first / .
  goal: 2 · tag: 순서 확인 · icon: compass
  why: came first로 어느 쪽이 먼저였는지를 감별의 실마리로 삼자고 해요.
  distractorsKo: ['각 노출 시각을 적는 빈칸을 만듭시다.', '노출 순서가 보이게 기록지를 펼칩시다.']
  blank: exposure ← ['specimen', 'bandage', 'stretcher', 'exposure']
  decoy: which trolley
    decoy@0: which trolley which exposure came first.
    decoy@1: Let's figure out which trolley came first.
    decoy@2: Let's figure out which exposure which trolley.

### 뉘앙스 11·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-latex
    cue: '순회간호사 → 수술 팀원: 라텍스 반응이 의심되는데 한 팀원이 아직 라텍스 장갑을 끼고 수술 부위 곁에 있어요. 얼마나 분명하게 말할까요?'
    scale:
    - Gloves might be an issue somewhere.
    - Some gloves here could be latex.
    - Your gloves are latex — please change.
    answerAt: 2
    why: 누구의 무엇이 문제이고 어떻게 해 달라는지까지 말해야 그 사람이 바로 움직여요.
    example: Your gloves are latex — please change.
    exKo: 장갑이 라텍스예요. 바꿔 주세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-latex
    cue: '순회간호사 → 수술 팀원: 라텍스 반응이 의심되는데 한 팀원이 아직 라텍스 장갑을 끼고 수술 부위 곁에 있어요.'
    scale:
    - Gloves might be an issue somewhere.
    - Some gloves here could be latex.
    - Your gloves are latex — please change.
    answerAt: 2
    why: 누구의 무엇이 문제이고 어떻게 해 달라는지까지 말해야 그 사람이 바로 움직여요.
    example: Your gloves are latex — please change.
    exKo: 장갑이 라텍스예요. 바꿔 주세요.

### 뉘앙스 11·1 context — B와 같음
지금:
    kind: context
    words:
    - w-exposure
    word: exposure
    ko: 노출
    scenes:
    - who: 마취과 의사에게
      icon: speech
      en: I'm checking for any other latex exposure.
      ok: true
    - who: 수술 기록
      icon: board
      en: Contrast exposure time recorded.
      ok: true
    - who: 보호자에게
      icon: me
      en: We are still isolating the causative exposure.
      ok: false
      fix: We're still trying to find out what caused her reaction.
    why: causative exposure는 평가 보고서의 말이에요. 보호자에게는 무엇 때문인지 알아보는 중이라고 말해요.

### 뉘앙스 11·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-latex
    who: 마취과 의사에게 · 원인 이야기
    icon: speech
    before:
    - 'Latex '
    - definitely caused
    - ' this — there was some on the field.'
    options:
    - definitely caused
    - may have caused
    - couldn't have caused
    answer: may have caused
    notes:
      definitely caused: 조영제 같은 다른 노출을 닫아 버려요.
      may have caused: 본 노출을 알리면서 원인은 가능성으로 남겨요.
      couldn't have caused: 노출이 있었는데 원인에서 빼 버려요.
    why: 노출 사실은 분명히, 원인은 가능성으로 말해요.
    ko: 수술 부위에 라텍스가 있었으니 그게 원인일 수 있어요.

### order 11 — B와 같음
지금:
  ko 원인 가려내는 순서 · why 의심할 두 가지를 답하고, 라텍스부터 치운 뒤, 조영제 시각을 찾아 그대로 알려요. 원인 판단은 마취과가 해요.
  - It could be the contrast, or the latex in the gloves. | 조영제거나 장갑의 라텍스일 수 있어요. | 후보
  - In case it's those gloves, I'm taking all latex away now. | 그 장갑 때문일 수 있으니 지금 라텍스를 모두 치울게요. | 제거
  - With the latex gone, I'll look up the contrast time. | 라텍스는 치웠으니 조영제 시각을 찾아볼게요. | 시각
  - Here it is — the contrast went in just before the rash. | 여기 있어요. 발진 바로 전에 조영제가 들어갔어요. | 보고

## 12. 중증도 등급 사정 — seed 바뀜, 전부 실음
- persona: Monica Reed (마취간호사) · mood neutral · 체계적으로 판단함 · 카드를 읽어 달라고 하고 판단은 직접 한다 · role colleague
- tagline: My hands are full — can you read me the grading off the card?
- brief: 아나필락시스의 중증도를 등급으로 사정하세요.
- goals: ['카드의 등급 기준을 읽어 중증도를 맞춰 본다', '등급에 맞춰 치료 강도를 조율한다']
- keyPhrases: ['Grade one is skin only, grade three is life-threatening.', 'She has severe hypotension, so this is at least grade three.', 'The grade drives the epi dose and route.']
- 바뀐 seed 필드: tagline, persona.speakingStyle, goals, keyPhrases
  - 옛 persona: 마취간호사 · neutral · 체계적으로 판단함 · 등급 기준을 짚는다
  - 옛 tagline: Let's grade this reaction so we match the treatment to the severity.
  - 옛 goals: ['반응의 중증도를 등급으로 사정한다', '등급에 맞춰 치료 강도를 조율한다']
  - 옛 keyPhrases: ['Grade one is skin only, grade three is life-threatening.', 'She has hypotension, so this is at least grade three.', 'The grade drives the epi dose and route.']

### 12.0 (keyPhrase) — B와 다른 필드: why
지금:
  en: Grade one is skin only, grade three is life-threatening.
  ko: 1등급은 피부만, 3등급은 생명을 위협해요.
  chunks: Grade one is / skin only / , grade three / is life-threatening / .
  goal: 1 · tag: 등급 기준 · icon: board
  why: 두 등급을 나란히 놓고 차이를 대비해 말해요. 2등급은 그 사이의 중등도, 4등급은 심정지예요.
  distractorsKo: ['카드 아래쪽 글자가 조금 지워져 있어요.', '중증도는 피부와 순환과 호흡을 보고 정해요.']
  blank: skin ← ['bone', 'hair', 'nail', 'skin']
  decoy: bone only
    decoy@0: bone only skin only, grade three is life-threatening.
    decoy@1: Grade one is bone only, grade three is life-threatening.
    decoy@2: Grade one is skin only bone only is life-threatening.
    decoy@3: Grade one is skin only, grade three bone only.
검토 B가 본 옛 값:
  en: Grade one is skin only, grade three is life-threatening.
  ko: 1등급은 피부만, 3등급은 생명을 위협해요.
  chunks: Grade one is / skin only / , grade three / is life-threatening / .
  goal: 1 · tag: 등급 기준 · icon: board
  why: 두 등급을 나란히 놓고 차이를 대비해 말하는 구조예요.
  distractorsKo: ['카드 아래쪽 글자가 조금 지워져 있어요.', '중증도는 피부와 순환과 호흡을 보고 정해요.']
  blank: skin ← ['bone', 'hair', 'nail', 'skin']
  decoy: bone only

### 12.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: She has severe hypotension, so this is at least grade three.
  ko: 심한 저혈압이 있으니 최소 3등급이에요.
  chunks: She has / severe hypotension / , so this is / at least grade three / .
  goal: 1 · tag: 등급 판단 · icon: monitor
  why: so this is로 소견에서 등급으로 넘어가요. severe가 붙어서 3등급이고, 심하지 않은 저혈압은 2등급이에요. 등급 체계마다 경계는 조금 달라요.
  distractorsKo: ['심한 저혈압이 있으니 혈압을 계속 재고 있어요.', '등급마다 대표 소견이 카드에 나와요.']
  blank: hypotension ← ['footwear', 'furniture', 'hypotension', 'signage']
  decoy: new dentures
    decoy@0: new dentures severe hypotension, so this is at least grade three.
    decoy@1: She has new dentures, so this is at least grade three.
    decoy@2: She has severe hypotension new dentures at least grade three.
    decoy@3: She has severe hypotension, so this is new dentures.
검토 B가 본 옛 값:
  en: She has hypotension, so this is at least grade three.
  ko: 저혈압이 있으니 최소 3등급이에요.
  chunks: She has hypotension / , so this is / at least / grade three / .
  goal: 1 · tag: 등급 판단 · icon: monitor
  why: so this is는 앞에 말한 소견에서 결론으로 넘어가는 연결이에요.
  distractorsKo: ['등급 판단은 시간이 지나며 바뀌어요.', '마취 중인 환자는 증상을 말하기 어려워요.']
  blank: hypotension ← ['constipation', 'itching', 'hypotension', 'nausea']
  decoy: She has dentures

### 12.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The grade drives the epi dose and route.
  ko: 등급에 따라 에피 용량과 경로가 달라져요.
  chunks: The grade drives / the epi dose / and route / .
  goal: 2 · tag: 등급 의미 · icon: compass
  why: drives는 여기서 '좌우하다'라는 뜻이에요. 등급에 맞춰 용량과 경로를 정하는 사람은 마취과예요.
  distractorsKo: ['등급이 인계 내용에도 그대로 담겨요.', '에피는 아나필락시스의 첫째 약이에요.']
  blank: drives ← ['polishes', 'drives', 'decorates', 'photographs']
  decoy: and flavor
    decoy@0: and flavor the epi dose and route.
    decoy@1: The grade drives and flavor and route.
    decoy@2: The grade drives the epi dose and flavor.

### 12.3 — B와 다른 필드: 없음
지금:
  en: I'll keep reading the grades while you treat the reaction.
  ko: 치료하시는 동안 등급을 계속 읽을게요.
  chunks: I'll keep reading / the grades / while you treat / the reaction / .
  goal: 1 · tag: 등급 읽기 · icon: board
  why: while you treat으로 읽는 일과 치료가 동시에 간다고 말해요. 아나필락시스가 의심되면 등급이 정해지기 전이라도 치료를 시작해요.
  distractorsKo: ['치료하시는 동안 피부 변화를 불러 드릴게요.', '정하신 등급은 기록지에 남겨 둘게요.']
  blank: grades ← ['grades', 'lyrics', 'recipes', 'coupons']
  decoy: the menu
    decoy@0: the menu the grades while you treat the reaction.
    decoy@1: I'll keep reading the menu while you treat the reaction.
    decoy@2: I'll keep reading the grades the menu the reaction.
    decoy@3: I'll keep reading the grades while you treat the menu.

### 12.4 — B와 다른 필드: why
지금:
  en: Higher grades need faster, stronger treatment.
  ko: 높은 등급일수록 더 빠르고 강한 치료가 필요해요.
  chunks: Higher grades / need faster / , stronger treatment / .
  goal: 2 · tag: 치료 강도 · icon: chartup
  why: faster, stronger처럼 비교급 둘을 겹쳐 차이를 분명히 해요. 등급이 낮으면 치료를 미뤄도 된다는 뜻은 아니에요.
  distractorsKo: ['낮은 등급도 갑자기 나빠질 수 있어 지켜봐야 해요.', '치료에 대한 반응은 활력 변화로 계속 살펴야 해요.']
  blank: grades ← ['grades', 'beds', 'floors', 'shelves']
  decoy: , thicker blankets
    decoy@0: , thicker blankets need faster, stronger treatment.
    decoy@1: Higher grades, thicker blankets, stronger treatment.
    decoy@2: Higher grades need faster, thicker blankets.
검토 B가 본 옛 값:
  en: Higher grades need faster, stronger treatment.
  ko: 높은 등급일수록 더 빠르고 강한 치료가 필요해요.
  chunks: Higher grades / need faster / , stronger treatment / .
  goal: 2 · tag: 치료 강도 · icon: chartup
  why: faster, stronger처럼 비교급 둘을 겹쳐 차이를 분명히 해요.
  distractorsKo: ['낮은 등급도 갑자기 나빠질 수 있어 지켜봐야 해요.', '치료에 대한 반응은 활력 변화로 계속 살펴야 해요.']
  blank: grades ← ['grades', 'beds', 'floors', 'shelves']
  decoy: , thicker blankets

### 뉘앙스 12·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-grade
    - w-hypotension
    cue: '순회간호사 → 마취간호사: 마취간호사가 등급을 정하려고 본 것을 물어요. 소견을 얼마나 구체적으로 말할까요?'
    scale:
    - She just seems a bit unwell to me.
    - She has some changes on her skin.
    - She has hives and her pressure is down.
    answerAt: 2
    why: 어떤 소견이 어디에 있는지를 말해야 팀이 중증도를 판단할 수 있어요. 피부와 혈압은 함께 말해요.
    example: She has hives and her pressure is down.
    exKo: 두드러기가 있고 혈압이 떨어졌어요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-grade
    - w-hypotension
    cue: '순회간호사 → 마취간호사: 등급을 매기려 해요. 근거가 될 소견을 얼마나 구체적으로 말할까요?'
    scale:
    - She just seems a bit unwell to me.
    - She has some changes on her skin.
    - She has hives and her pressure is down.
    answerAt: 2
    why: 어떤 소견이 어디에 있는지를 말해야 팀이 중증도를 판단할 수 있어요. 피부와 혈압은 함께 말해요.
    example: She has hives and her pressure is down.
    exKo: 두드러기가 있고 혈압이 떨어졌어요.

### 뉘앙스 12·1 context — B와 같음
지금:
    kind: context
    words:
    - w-hypotension
    word: hypotension
    ko: 저혈압
    scenes:
    - who: 마취간호사에게
      icon: speech
      en: She has hypotension along with the hives.
      ok: true
    - who: 수술 기록
      icon: board
      en: Hypotension noted after the antibiotic.
      ok: true
    - who: 회복한 환자에게
      icon: me
      en: You experienced intraoperative hypotension.
      ok: false
      fix: Your blood pressure dropped during the surgery.
    why: intraoperative hypotension은 환자에게 어려운 말이에요. 수술 중에 혈압이 떨어졌다고 말해요.

### 뉘앙스 12·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-grade
    - w-skin
    who: 마취간호사에게 · 등급을 매길 때
    icon: speech
    before:
    - 'For the grading: skin changes and '
    - a pressure change
    - .
    options:
    - low blood pressure
    - a pressure change
    - shock for sure
    answer: low blood pressure
    notes:
      low blood pressure: 어떤 소견인지 분명해요.
      a pressure change: 올랐는지 내렸는지 알 수 없어요.
      shock for sure: 소견이 아니라 판단을 단정해요.
    why: 중증도는 어떤 계통에 어떤 소견이 있는지로 따지기 때문에 이름을 붙여 말해요.
    ko: 등급을 정할 소견은 피부 변화와 저혈압이에요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-grade
    - w-skin
    who: 마취간호사에게 · 등급을 매길 때
    icon: speech
    before:
    - 'For the grading: skin changes and '
    - a pressure change
    - .
    options:
    - low blood pressure
    - a pressure change
    - shock for sure
    answer: low blood pressure
    notes:
      low blood pressure: 어떤 소견인지 분명해요.
      a pressure change: 올랐는지 내렸는지 알 수 없어요.
      shock for sure: 소견이 아니라 판단을 단정해요.
    why: 중증도는 어떤 계통에 어떤 소견이 있는지로 따지기 때문에 이름을 붙여 말해요.
    ko: 등급 판단에는 피부 변화와 저혈압이 있어요.

### order 12 — B와 같음
지금:
  ko 등급 카드 읽어 주기 · why 카드를 위에서부터 차례로 읽고, 몇 등급인지는 마취간호사에게 물어요.
  - Sure, from the top: grade one is skin signs only. | 네, 위에서부터요. 1등급은 피부 증상만 있어요. | 1등급
  - Then grade two: pressure or heart rate changes, not yet life-threatening. | 다음 2등급은 혈압이나 심박수가 변하지만 생명을 위협하진 않아요. | 2등급
  - Grade three is life-threatening, like collapse or severe bronchospasm. | 3등급은 허탈이나 심한 기관지 경련처럼 생명을 위협해요. | 3등급
  - Last, grade four is cardiac arrest — which one is she? | 마지막 4등급은 심정지예요. 환자는 몇 등급인가요? | 질문

## 13. 수액 부하 대응 — seed 바뀜, 전부 실음
- persona: Victor Hayes (동료 간호사) · mood anxious · 신속하게 움직임 · 도우러 와서 할 일을 묻는다 · role colleague
- tagline: Anesthesia wants fluids in fast — how can I help?
- brief: 저혈압에 대한 수액 부하로 대응하세요.
- goals: ['대량 수액 부하로 순환을 지지한다', '여러 라인을 확보해 투여를 가속한다']
- keyPhrases: ['Run both IVs wide open.', 'She may need liters, not milliliters.', 'Squeeze the bags and get pressure bags ready.']
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline, keyPhrases
  - 옛 persona: 마취간호사 · anxious · 신속하게 움직임 · 행동을 재촉한다
  - 옛 tagline: She needs volume, let's bolus fluids wide open through both lines.
  - 옛 keyPhrases: ['Run both IVs wide open.', 'She may need liters, not milliliters.', 'Squeeze the bags and get pressure lines ready.']

### 13.0 (keyPhrase) — B와 다른 필드: why
지금:
  en: Run both IVs wide open.
  ko: 두 정맥 라인 모두 완전히 열어 흘려보내세요.
  chunks: Run / both IVs / wide open / .
  goal: 1 · tag: 전개방 요청 · icon: run
  why: wide open은 조절기를 끝까지 연다는 현장 표현이라 짧게 통해요. 얼마나 빠르게 넣을지는 마취과의 지시를 따라요.
  distractorsKo: ['두 라인으로 보낸 양을 백마다 부르세요.', '열어 둔 두 라인의 삽입 부위도 보세요.']
  blank: IVs ← ['monitors', 'curtains', 'lamps', 'IVs']
  decoy: both monitors
    decoy@0: both monitors both IVs wide open.
    decoy@1: Run both monitors wide open.
    decoy@2: Run both IVs both monitors.
검토 B가 본 옛 값:
  en: Run both IVs wide open.
  ko: 두 정맥 라인 모두 완전히 열어 흘려보내세요.
  chunks: Run / both IVs / wide open / .
  goal: 1 · tag: 전개방 요청 · icon: run
  why: wide open은 조절기를 끝까지 연다는 현장 표현이라 짧게 통해요.
  distractorsKo: ['두 라인으로 보낸 양을 백마다 부르세요.', '열어 둔 두 라인의 삽입 부위도 보세요.']
  blank: IVs ← ['monitors', 'curtains', 'lamps', 'IVs']
  decoy: both monitors

### 13.1 (keyPhrase) — B와 다른 필드: why
지금:
  en: She may need liters, not milliliters.
  ko: 밀리리터가 아니라 리터 단위가 필요할 수도 있어요.
  chunks: She may need / liters / , not milliliters / .
  goal: 1 · tag: 필요량 예고 · icon: bulb
  why: not milliliters를 덧붙여 평소와 다른 규모라는 걸 대비시켜요. 실제 양은 마취과가 반응을 보며 정해요.
  distractorsKo: ['수액을 데울 기계가 하나 더 필요할 수도 있어요.', '아나필락시스에서는 혈관에서 수분이 빠져나갈 수 있어요.']
  blank: liters ← ['pills', 'patches', 'liters', 'sutures']
  decoy: , not stitches
    decoy@0: , not stitches liters, not milliliters.
    decoy@1: She may need, not stitches, not milliliters.
    decoy@2: She may need liters, not stitches.
검토 B가 본 옛 값:
  en: She may need liters, not milliliters.
  ko: 밀리리터가 아니라 리터 단위가 필요할 수도 있어요.
  chunks: She may need / liters / , not milliliters / .
  goal: 1 · tag: 필요량 예고 · icon: bulb
  why: not milliliters를 덧붙여 평소와 다른 규모라는 걸 대비시켜요.
  distractorsKo: ['수액을 데울 기계가 하나 더 필요할 수도 있어요.', '아나필락시스에서는 혈관에서 수분이 빠져나갈 수 있어요.']
  blank: liters ← ['pills', 'patches', 'liters', 'sutures']
  decoy: , not stitches

### 13.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Squeeze the bags and get pressure bags ready.
  ko: 백을 짜고 가압백을 준비하세요.
  chunks: Squeeze the bags / and get / pressure bags ready / .
  goal: 2 · tag: 가압 준비 · icon: gear
  why: Squeeze처럼 몸으로 하는 동사를 쓰면 지금 손을 대라는 뜻이 분명해요. pressure bag은 수액 백을 감싸 눌러 빨리 들어가게 하는 가압백이에요.
  distractorsKo: ['짜는 백에 공기가 드는지 살피세요.', '백을 짜고 빈 백은 모아 두세요.']
  blank: Squeeze ← ['Iron', 'Squeeze', 'Braid', 'Mail']
  decoy: pressure cookers ready
    decoy@0: pressure cookers ready and get pressure bags ready.
    decoy@1: Squeeze the bags pressure cookers ready pressure bags ready.
    decoy@2: Squeeze the bags and get pressure cookers ready.
검토 B가 본 옛 값:
  en: Squeeze the bags and get pressure lines ready.
  ko: 백을 짜고 압력 라인을 준비하세요.
  chunks: Squeeze the bags / and get / pressure lines ready / .
  goal: 2 · tag: 압력 준비 · icon: gear
  why: Squeeze처럼 몸으로 하는 동사를 쓰면 지금 손을 대라는 뜻이 분명해요.
  distractorsKo: ['짜는 백에 공기가 드는지 살피세요.', '짜는 동안 여분 백을 옮기세요.']
  blank: bags ← ['gowns', 'bags', 'drapes', 'sheets']
  decoy: the sponge count ready

### 13.3 — B와 다른 필드: 없음
지금:
  en: Let's get a second large-bore line in her arm.
  ko: 팔에 굵은 관 라인을 하나 더 확보해요.
  chunks: Let's get / a second / large-bore line / in her arm / .
  goal: 2 · tag: 추가 라인 · icon: bandage
  why: a second로 지금 라인에 하나를 더하자는 뜻을 분명히 해요.
  distractorsKo: ['확보하는 팔의 커프를 옮겨요.', '확보한 라인의 고정 테이프를 챙겨요.']
  blank: arm ← ['hair', 'arm', 'gown', 'cushion']
  decoy: in her chart
    decoy@0: in her chart a second large-bore line in her arm.
    decoy@1: Let's get in her chart large-bore line in her arm.
    decoy@2: Let's get a second in her chart in her arm.
    decoy@3: Let's get a second large-bore line in her chart.

### 13.4 — B와 다른 필드: 없음
지금:
  en: Keep both fluid lines running wide open.
  ko: 두 수액 라인 모두 완전히 열어 두세요.
  chunks: Keep both fluid lines / running / wide open / .
  goal: 1 · tag: 개방 유지 · icon: check
  why: Keep … running으로 이미 연 것을 줄이지 말라고 해요.
  distractorsKo: ['열어 둔 라인의 꺾인 데를 펴세요.', '열린 라인 곁에 다음 백을 거세요.']
  blank: fluid ← ['fluid', 'phone', 'ribbon', 'cable']
  decoy: Keep both paper clips
    decoy@0: Keep both paper clips running wide open.
    decoy@1: Keep both fluid lines Keep both paper clips wide open.
    decoy@2: Keep both fluid lines running Keep both paper clips.

### 뉘앙스 13·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-bag
    cue: '순회간호사 → 마취간호사: 다음 수액 백을 지금 가지러 가는 중이고 아직 걸지 않았어요. 진행 상태를 맞게 말하려면?'
    scale:
    - I'm getting the next bag now.
    - The next bag is hanging now.
    - The next bag has all gone in.
    answerAt: 0
    why: 가져오는 중, 걸었음, 다 들어갔음은 서로 다른 상태예요. 앞서 말하면 들어간 양을 잘못 셀 수 있어요.
    example: I'm getting the next bag now.
    exKo: 지금 다음 백을 가져오고 있어요.

### 뉘앙스 13·1 context — B와 같음
지금:
    kind: context
    words:
    - w-largebore
    - w-line
    word: large-bore
    ko: 굵은 관의
    scenes:
    - who: 보호자에게
      icon: me
      en: We've established large-bore IV access.
      ok: false
      fix: She has a second, bigger IV so fluids can go in faster.
    - who: 마취간호사에게
      icon: speech
      en: We have a large-bore line in her left arm.
      ok: true
    - who: 동료 간호사에게
      icon: handshake2
      en: Can you bring another large-bore catheter?
      ok: true
    why: large-bore access는 의료진의 말이에요. 보호자에게는 더 큰 정맥 주사를 넣었고 왜 필요한지 말해요.

### 뉘앙스 13·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-bag
    - w-second
    who: 마취간호사의 수액 요청을 받아
    icon: speech
    before:
    - ''
    - Yeah, I'm on it.
    - ''
    options:
    - Yeah, I'm on it.
    - The fluids are all taken care of.
    - Second bag's going up on the left.
    answer: Second bag's going up on the left.
    notes:
      Yeah, I'm on it.: 무슨 요청을 들었는지 확인되지 않아요.
      The fluids are all taken care of.: 다 끝났다는 말로 들려 남은 양을 놓칠 수 있어요.
      Second bag's going up on the left.: 무엇을 어디에 하고 있는지 되말해 상대가 확인할 수 있어요.
    why: 요청을 받으면 지금 무엇을 어디에 하는지 되말해요.
    ko: 왼쪽에 두 번째 백을 걸고 있어요.

### order 13 — B와 다름
지금:
  ko 두 라인 수액 열기 · why 두 라인을 나눠 열고, 흐르는 백에 압력을 걸고, 이어서 걸 백을 준비시킨 뒤, 들어간 양을 알려요.
  - Open the left IV all the way while I open the right. | 왼쪽 라인을 끝까지 열어 주세요. 저는 오른쪽을 열게요. | 개방
  - Now that both are flowing, put pressure bags on them. | 이제 둘 다 흐르니 가압백을 씌워 주세요. | 가압
  - With those squeezing, get the next two bags ready to hang. | 압력이 걸렸으니 다음 백 두 개를 준비해 주세요. | 다음 백
  - As you hang each of those two, I'll call out the total to anesthesia. | 그 두 백을 걸 때마다 제가 마취과에 총량을 알릴게요. | 보고
검토 B가 본 옛 order:
  ko 두 라인 수액 열기 · why 두 라인을 나눠 열고, 흐르는 백에 압력을 걸고, 이어서 걸 백을 준비시킨 뒤, 들어간 양을 알려요.
  - Open the left IV all the way while I open the right. | 왼쪽 라인을 끝까지 열어 주세요. 저는 오른쪽을 열게요. | 개방
  - Now that both are flowing, put pressure bags on them. | 이제 둘 다 흐르니 압력백을 씌워 주세요. | 가압
  - With those squeezing, get the next two bags ready to hang. | 압력이 걸렸으니 다음 백 두 개를 준비해 주세요. | 다음 백
  - As you hang each of those two, I'll call out the total to anesthesia. | 그 두 백을 걸 때마다 제가 마취과에 총량을 알릴게요. | 보고

