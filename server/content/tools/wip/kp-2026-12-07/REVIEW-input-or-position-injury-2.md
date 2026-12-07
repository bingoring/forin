# or-position-injury — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 101개, 뉘앙스 60문항, order 20장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20].


(이 파일은 상황 11~20만 담은 나눔본이다.)

## 11. 체형별 압박 관리 — seed 바뀜, 전부 실음
- persona: Justin Hale (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 늘 하던 대로 했다며 충분한지 묻는다 · role colleague
- tagline: I put our usual padding on him — is that enough?
- brief: 환자 체형에 맞춰 압박 부위 관리를 달리하세요.
- goals: ['체형에 따른 압박 위험을 사정한다', '패딩을 개별화하여 적용한다']
- keyPhrases: ['This patient is thin, so bony prominences are at higher risk.', "Let's add extra padding at the pressure points.", "We'll tailor the padding to their body habitus."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 개별 사정에 능함 · 환자 상태를 근거로 조정한다
  - 옛 tagline: This patient is quite thin, so the bony prominences need extra padding this case.

### 11.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: This patient is thin, so bony prominences are at higher risk.
  ko: 이 환자는 마른 체형이라 뼈 돌출부의 압박 위험이 더 높아요.
  chunks: This patient is thin, / so bony prominences / are / at higher risk / .
  goal: 1 · tag: 체형 위험 · icon: pushpin
  why: This patient is…, so…는 이유와 결론을 이어 말하는 틀이에요. bony prominences는 뼈가 튀어나온 곳을 가리켜요.
  distractorsKo: ['이 환자는 마른 체형이라 뼈 돌출부의 압박 위험이 아주 높아요.', '이 환자는 마른 체형이라 뼈 위 피부가 얇은 편이에요.']
  blank: bony ← ['bony', 'soft', 'swollen', 'flat']
  decoy: so soft tissues
    decoy@0: so soft tissues so bony prominences are at higher risk.
    decoy@1: This patient is thin, so soft tissues are at higher risk.
    decoy@2: This patient is thin, so bony prominences so soft tissues at higher risk.
    decoy@3: This patient is thin, so bony prominences are so soft tissues.
검토 B가 본 옛 값:
  en: This patient is thin, so bony prominences are at higher risk.
  ko: 이 환자는 마른 체형이라 뼈 돌출부의 압박 위험이 더 높아요.
  chunks: This patient is thin, / so bony prominences / are at / higher risk / .
  goal: 1 · tag: 체형 위험 · icon: pushpin
  why: This patient is…, so…는 이유와 결론을 이어 말하는 틀이에요. bony prominences는 뼈가 튀어나온 곳을 가리켜요.
  distractorsKo: ['이 환자는 마른 체형이라 뼈 돌출부의 압박 위험이 아주 높아요.', '이 환자는 마른 체형이라 뼈 위 피부가 얇은 편이에요.']
  blank: bony ← ['bony', 'soft', 'swollen', 'flat']
  decoy: so soft tissues

### 11.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's add extra padding at the pressure points.
  ko: 압력점에 패딩을 더 추가할게요.
  chunks: Let's add / extra padding / at the pressure points / .
  goal: 2 · tag: 패딩 추가 · icon: bandage
  why: Let's add extra…는 함께 더하자는 제안이에요. at the pressure points가 더할 위치예요.
  distractorsKo: ['패딩을 더 넣으려고 폼 패드를 자를게요.', '압력점은 뼈 돌출부와 겹쳐요.']
  blank: padding ← ['tape', 'gauze', 'padding', 'lotion']
  decoy: at the table edge
    decoy@0: at the table edge extra padding at the pressure points.
    decoy@1: Let's add at the table edge at the pressure points.
    decoy@2: Let's add extra padding at the table edge.

### 11.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: We'll tailor the padding to their body habitus.
  ko: 환자의 체형에 맞춰 패딩을 조정할게요.
  chunks: We'll tailor / the padding / to their body habitus / .
  goal: 2 · tag: 체형 맞춤 · icon: bandage
  why: tailor…to는 맞춰 짓는다는 뜻의 동사예요. body habitus는 체형을 가리키는 의학 용어예요.
  distractorsKo: ['환자의 체형에 맞춰 팔 받침대 높이를 조정할게요.', '체형에 따라 눌리는 곳이 바뀌어요.']
  blank: padding ← ['gown', 'light', 'schedule', 'padding']
  decoy: to the table size
    decoy@0: to the table size the padding to their body habitus.
    decoy@1: We'll tailor to the table size to their body habitus.
    decoy@2: We'll tailor the padding to the table size.

### 11.3 — B와 다른 필드: 없음
지금:
  en: I'll check his bony points more often since he's thin.
  ko: 마른 체형이라 뼈 튀어나온 곳을 더 자주 확인할게요.
  chunks: I'll check / his bony points / more often / since he's thin / .
  goal: 1 · tag: 확인 빈도 · icon: magnify
  why: I'll check…more often since…는 더 자주 하겠다고 이유를 붙여요. bony points는 뼈가 튀어나온 곳이에요.
  distractorsKo: ['뼈 튀어나온 곳을 더 자주 보려고 알림을 맞춰 둘게요.', '마른 체형이면 누웠을 때 뼈 부분이 먼저 눌려요.']
  blank: often ← ['often', 'gently', 'slowly', 'quietly']
  decoy: with a flashlight
    decoy@0: with a flashlight his bony points more often since he's thin.
    decoy@1: I'll check with a flashlight more often since he's thin.
    decoy@2: I'll check his bony points with a flashlight since he's thin.
    decoy@3: I'll check his bony points more often with a flashlight.

### 11.4 — B와 다른 필드: chunks
지금:
  en: We'll assess his body habitus and adjust the padding early.
  ko: 체형을 사정하고 패딩을 미리 조정할게요.
  chunks: We'll assess / his body habitus / and adjust / the padding / early / .
  goal: 1 · tag: 미리 조정 · icon: check
  why: We'll assess…and adjust…early는 사정과 조정을 한 문장에 묶어요. early가 미리 한다는 때를 말해요.
  distractorsKo: ['체형을 사정하고 보호대 위치를 미리 정할게요.', '체형은 환자를 처음 보면 대강 알아요.']
  blank: habitus ← ['gait', 'habitus', 'language', 'temperature']
  decoy: his arm length
    decoy@0: his arm length his body habitus and adjust the padding early.
    decoy@1: We'll assess his arm length and adjust the padding early.
    decoy@2: We'll assess his body habitus his arm length the padding early.
    decoy@3: We'll assess his body habitus and adjust his arm length early.
    decoy@4: We'll assess his body habitus and adjust the padding his arm length.
검토 B가 본 옛 값:
  en: We'll assess his body habitus and adjust the padding early.
  ko: 체형을 사정하고 패딩을 미리 조정할게요.
  chunks: We'll assess / his body habitus / and adjust / the padding early / .
  goal: 1 · tag: 미리 조정 · icon: check
  why: We'll assess…and adjust…early는 사정과 조정을 한 문장에 묶어요. early가 미리 한다는 때를 말해요.
  distractorsKo: ['체형을 사정하고 보호대 위치를 미리 정할게요.', '체형은 환자를 처음 보면 대강 알아요.']
  blank: habitus ← ['gait', 'habitus', 'language', 'temperature']
  decoy: his arm length

### 뉘앙스 11·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-pad
    - w-bony
    cue: '순회간호사 → 동료 간호사: 마른 체형 환자를 눕혔다. 이미 패딩은 있지만 뼈 돌출부가 걱정돼서, 부담 주지 않고 더 대 보자고 제안한다.'
    scale:
    - Could we add a little more padding?
    - We need more padding at the bony points.
    - Pad every bony point, thick, no exceptions.
    answerAt: 0
    why: 마른 체형은 뼈가 피부 가까이 있어 돌출부에 압력이 몰리기 쉬워요. 이미 패딩이 있는 상태라면 '더 대 볼까요?'가 협조적으로 들리고 확인으로 이어져요. 위험이 눈에 띄게 크면 더 분명하게 말해도 돼요.
    example: Could we add a little more padding?
    exKo: 패딩을 조금 더 대 볼까요?

### 뉘앙스 11·1 context — B와 같음
지금:
    kind: context
    words:
    - w-bony
    - w-prominence
    - w-pad
    word: bony
    ko: 뼈가 튀어나온
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: You're thin, so your bony prominences are at risk for pressure necrosis.
      ok: false
      fix: Because you're slim, we'll add extra cushioning where your bones sit close to the skin.
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: He's thin, so the bony points need extra padding.
      ok: true
    - who: 수술 기록
      icon: board
      en: Bony prominences padded; skin checked at each site.
      ok: true
    why: 동료끼리는 뼈 돌출부라는 말이 정확해요. 환자에게 '압박 괴사' 같은 말을 풀이 없이 하면 몸 상태를 탓하는 듯하고 겁만 나요. 환자에게는 뼈가 가까운 곳을 푹신하게 해 준다고 말해요.

### 뉘앙스 11·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-thin
    - w-bony
    - w-pad
    - w-check
    who: 순회간호사 → 동료 간호사 · 체형에 맞춘 패딩
    icon: me
    before:
    - ''
    - He's skinny, so the bones are going to be a big problem tonight.
    - ''
    options:
    - The standard padding should be enough for him too, like everyone else.
    - He's thin, so let's pad the bony points and check them often.
    - He's skinny, so the bones are going to be a big problem tonight.
    answer: He's thin, so let's pad the bony points and check them often.
    notes:
      The standard padding should be enough for him too, like everyone else.: 환자마다 다르다는 점을 건너뛰고 기본 패딩으로 충분하다고 단정한다.
      He's thin, so let's pad the bony points and check them often.: 이유를 말하고 할 일과 확인을 함께 말해서, 동료가 바로 같이 할 수 있다.
      He's skinny, so the bones are going to be a big problem tonight.: 문제가 된다고만 말해서 무엇을 할지가 없고, 체형을 가리키는 말도 거칠다.
    why: 체형에 따라 눌리는 곳이 달라요. 이유와 조치와 확인을 함께 말하면 동료가 바로 움직이고, 확인 횟수는 기관 지침에 맞춰요.
    ko: 마른 체형이니 뼈 튀어나온 곳을 패딩하고 자주 확인해요

### order 11 — B와 같음
지금:
  ko 체형별 압박 4문장 순서 · why 체형 때문에 뼈 튀어나온 곳을 먼저 보고, 그 자리가 압력을 더 받아 패딩이 더 필요하다고 이유를 댄 뒤, 덮기 전에 그 자리에 더하고, 그다음 더 자주 다시 보는 순서예요.
  - He's thin, so I'm looking at his bony points first. | 마른 체형이라 먼저 뼈 튀어나온 곳을 보고 있어요 | 확인
  - Those spots take more pressure, so they need extra padding. | 그 자리는 압력을 더 받아서 패딩을 더 대야 해요 | 이유
  - I'll add it to those spots before we drape. | 덮기 전에 그 자리에 패딩을 더할게요 | 패딩
  - After padding, I'll recheck those spots more often. | 패딩한 뒤 그 자리를 더 자주 다시 볼게요 | 재확인

## 12. 취약군 말초 보호 — seed 바뀜, 전부 실음
- persona: Deborah Hunt (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 이 환자에게 다른 점이 있는지 묻는다 · role colleague
- tagline: She's positioned now — anything different I should know about her?
- brief: 당뇨·혈관 취약 환자의 말초를 중점 보호하세요.
- goals: ['취약군의 말초 손상 위험을 사정한다', '말초 압박을 집중 관리한다']
- keyPhrases: ["She's diabetic with compromised circulation.", "Let's minimize any pressure on the extremities.", "We'll check distal perfusion more often."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 위험군에 주의 깊음 · 위험 요인을 짚어 설명한다
  - 옛 tagline: She's diabetic with poor circulation, so let's be extra careful with the extremities.

### 12.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: She's diabetic with compromised circulation.
  ko: 당뇨가 있고 순환이 저하된 환자예요.
  chunks: She's diabetic / with / compromised circulation / .
  goal: 1 · tag: 위험 설명 · icon: pushpin
  why: She's diabetic with…는 환자의 조건을 짧게 보고해요. compromised는 기능이 떨어졌다는 형용사예요.
  distractorsKo: ['당뇨는 순환을 떨어뜨리기 쉬워요.', '순환이 나쁘면 압박 자국이 늦게 사라져요.']
  blank: diabetic ← ['diabetic', 'anemic', 'asthmatic', 'allergic']
  decoy: She's anemic
    decoy@0: She's anemic with compromised circulation.
    decoy@1: She's diabetic She's anemic compromised circulation.
    decoy@2: She's diabetic with She's anemic.
검토 B가 본 옛 값:
  en: She's diabetic with compromised circulation.
  ko: 당뇨가 있고 순환이 저하된 환자예요.
  chunks: She's diabetic / with compromised / circulation / .
  goal: 1 · tag: 위험 설명 · icon: pushpin
  why: She's diabetic with…는 환자의 조건을 짧게 보고해요. compromised는 기능이 떨어졌다는 형용사예요.
  distractorsKo: ['당뇨는 순환을 떨어뜨리기 쉬워요.', '순환이 나쁘면 압박 자국이 늦게 사라져요.']
  blank: diabetic ← ['diabetic', 'anemic', 'asthmatic', 'allergic']
  decoy: She's anemic

### 12.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's minimize any pressure on the extremities.
  ko: 사지에 가는 압박을 최소화할게요.
  chunks: Let's minimize / any pressure / on the extremities / .
  goal: 2 · tag: 압박 최소화 · icon: shield
  why: Let's minimize…on…으로 함께 줄이자고 제안해요. the extremities는 팔다리를 가리켜요.
  distractorsKo: ['사지에 가는 압박을 줄일 패드를 꺼낼게요.', '몸 전체의 압박을 최소화할게요.']
  blank: extremities ← ['shoulders', 'extremities', 'abdomen', 'ribs']
  decoy: on the abdomen
    decoy@0: on the abdomen any pressure on the extremities.
    decoy@1: Let's minimize on the abdomen on the extremities.
    decoy@2: Let's minimize any pressure on the abdomen.

### 12.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: We'll check distal perfusion more often.
  ko: 말초 관류를 더 자주 확인할게요.
  chunks: We'll check / distal perfusion / more often / .
  goal: 2 · tag: 말초 관류 · icon: magnify
  why: We'll check…more often은 더 자주 확인하겠다고 알려요. distal은 몸 중심에서 먼 쪽을 뜻해요.
  distractorsKo: ['사지 전체 관류를 더 자주 확인할게요.', '발끝을 보려고 양말을 벗길게요.']
  blank: distal ← ['gastric', 'cranial', 'pulmonary', 'distal']
  decoy: with the Doppler
    decoy@0: with the Doppler distal perfusion more often.
    decoy@1: We'll check with the Doppler more often.
    decoy@2: We'll check distal perfusion with the Doppler.

### 12.3 — B와 다른 필드: 없음
지금:
  en: She's at higher risk because of her diabetes and poor circulation.
  ko: 당뇨와 순환 저하 때문에 위험이 더 높아요.
  chunks: She's at higher risk / because / of her diabetes / and poor circulation / .
  goal: 1 · tag: 위험 이유 · icon: bulb
  why: She's at higher risk because of…로 위험이 높은 이유를 두 가지 이어요. 이유가 되는 병이 diabetes예요.
  distractorsKo: ['당뇨와 순환 저하 때문에 피부를 더 자주 볼게요.', '당뇨와 순환 저하 때문에 패딩을 더 댈게요.']
  blank: diabetes ← ['anemia', 'asthma', 'diabetes', 'allergy']
  decoy: of her surgery
    decoy@0: of her surgery because of her diabetes and poor circulation.
    decoy@1: She's at higher risk of her surgery of her diabetes and poor circulation.
    decoy@2: She's at higher risk because of her surgery and poor circulation.
    decoy@3: She's at higher risk because of her diabetes of her surgery.

### 12.4 — B와 다른 필드: chunks
지금:
  en: I'll check her fingers and toes for any color change.
  ko: 손가락과 발가락 색이 변했는지 확인할게요.
  chunks: I'll check / her fingers and toes / for / any color change / .
  goal: 2 · tag: 손발 색 · icon: magnify
  why: I'll check…for any color change로 무엇을 찾는지 알려요. fingers and toes로 손발 끝을 정확히 가리켜요.
  distractorsKo: ['손가락과 발가락 색을 확인하고서 적을게요.', '손가락과 발가락은 순환이 나쁘면 색이 변해요.']
  blank: color ← ['shape', 'size', 'position', 'color']
  decoy: any loose tape
    decoy@0: any loose tape her fingers and toes for any color change.
    decoy@1: I'll check any loose tape for any color change.
    decoy@2: I'll check her fingers and toes any loose tape any color change.
    decoy@3: I'll check her fingers and toes for any loose tape.
검토 B가 본 옛 값:
  en: I'll check her fingers and toes for any color change.
  ko: 손가락과 발가락 색이 변했는지 확인할게요.
  chunks: I'll check / her fingers and toes / for any / color change / .
  goal: 2 · tag: 손발 색 · icon: magnify
  why: I'll check…for any color change로 무엇을 찾는지 알려요. fingers and toes로 손발 끝을 정확히 가리켜요.
  distractorsKo: ['손가락과 발가락 색을 확인하고서 적을게요.', '손가락과 발가락은 순환이 나쁘면 색이 변해요.']
  blank: color ← ['shape', 'size', 'position', 'color']
  decoy: any loose tape

### 뉘앙스 12·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-check
    - w-extremity
    cue: '순회간호사 → 동료 간호사: 당뇨와 순환 저하가 있는 환자를 눕히고 있다. 막연한 걱정이 아니라 점검 횟수를 늘리자고 분명히 말한다.'
    scale:
    - Could we peek at her hands and feet?
    - Let's check her hands and feet more often.
    - Let's make her extremities our top priority.
    answerAt: 1
    why: 당뇨와 순환 저하는 압박 손상 위험을 높이는 요인이에요. 위험이 큰 환자는 확인을 더 자주 하는 것이 맞고, 얼마나 자주인지는 기관 지침을 따라요. '한번 볼까요?'는 약하고, '최우선'은 다른 일과의 균형을 말해 주지 않아요.
    example: Let's check her hands and feet more often.
    exKo: 환자 손과 발을 더 자주 확인해요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-check
    - w-extremity
    cue: '순회간호사 → 동료 간호사: 당뇨와 순환 저하가 있는 환자를 눕히고 있다. 막연한 걱정이 아니라 점검 횟수를 늘리자고 분명히 말한다.'
    scale:
    - Could we peek at her hands and feet?
    - Let's check her hands and feet more often.
    - Let's make her extremities our top priority.
    answerAt: 1
    why: 당뇨와 순환 저하는 압박 손상 위험을 높이는 요인이에요. 위험이 큰 환자는 확인을 더 자주 하는 것이 맞고, 얼마나 자주인지는 기관 지침을 따라요. '한번 볼까요?'는 약하고, '최우선'은 다른 일과의 균형을 말해 주지 않아요.
    example: Let's check her hands and feet more often.
    exKo: 그분 손과 발을 더 자주 확인해요.

### 뉘앙스 12·1 context — B와 같음
지금:
    kind: context
    words:
    - w-circulation
    - w-extremity
    word: circulation
    ko: 순환
    scenes:
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: Her circulation is poor, so let's protect her extremities.
      ok: true
    - who: 수술 기록
      icon: board
      en: Impaired circulation noted; extremities padded and checked.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Your circulation is compromised, so your extremities are at risk for ischemic injury.
      ok: false
      fix: Blood flow to your hands and feet isn't as strong, so we'll take extra care of them.
    why: 동료끼리는 순환 저하와 사지 말단이라는 말이 정확해요. 환자에게 '허혈성 손상' 같은 말을 풀이 없이 하면 겁이 나요. 환자에게는 손과 발로 가는 피 흐름이 약해서 더 신경 쓴다고 쉬운 말로 알려요.

### 뉘앙스 12·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-circulation
    - w-extremity
    - w-check
    who: 순회간호사 → 동료 간호사 · 취약한 환자 체위
    icon: me
    before:
    - ''
    - Her circulation is fine for now, so we can check it again a bit later.
    - ''
    options:
    - Her circulation is poor, so let's check her extremities more often.
    - Her circulation is fine for now, so we can check it again a bit later.
    - I'll change her position on my own to help her circulation, then tell you.
    answer: Her circulation is poor, so let's check her extremities more often.
    notes:
      Her circulation is poor, so let's check her extremities more often.: 위험 요인을 말하고 확인을 더 자주 하자고 해서 이유와 행동이 같이 간다.
      Her circulation is fine for now, so we can check it again a bit later.: 지금 괜찮다는 이유로 확인을 미뤄서 위험이 높은 환자에게 맞지 않는다.
      I'll change her position on my own to help her circulation, then tell you.: 혼자 체위를 바꾸겠다는 말이라 팀과 함께 정하는 일을 건너뛴다.
    why: 위험이 높은 환자는 확인을 더 자주 해요. 체위를 바꾸는 일은 팀과 함께 정하고, 간호사는 점검을 늘리자고 말해요.
    ko: 순환이 안 좋으니 사지 말단을 더 자주 확인해요

### order 12 — B와 같음
지금:
  ko 취약군 말초 4문장 순서 · why 당뇨 때문에 손발 끝을 먼저 보고, 발가락 색이 어두우면 혈류 저하일 수 있다고 짚은 뒤, 그쪽 발의 압박을 덜면서 팀에 알리고, 마지막에 다시 확인하는 순서예요.
  - Because of her diabetes, I'm checking her fingers and toes. | 당뇨 때문에 손가락과 발가락을 확인하고 있어요 | 확인
  - Doing that, I can see her left toes look dusky — flow may be poor. | 그러다 보니 왼발 발가락이 거무스름해요, 혈류가 나쁠 수 있어요 | 소견
  - So I'll ease the pressure on that foot and tell the team. | 그래서 그쪽 발의 압박을 덜고 팀에 알릴게요 | 조정
  - After that, I'll check them again. | 그다음 다시 확인할게요 | 재확인

## 13. 말초 순환 감시 — seed 바뀜, 전부 실음
- persona: Andrew Price (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 준비가 끝났는지 묻는다 · role colleague
- tagline: The strap's on across the legs — are we all set?
- brief: 말초 순환과 온도를 주기적으로 확인하세요.
- goals: ['말초 순환을 주기적으로 확인한다', '순환 저하 징후를 조기 포착한다']
- keyPhrases: ['Let me check distal pulses and skin temperature.', 'Circulation below the strap looks intact.', "I'll recheck perfusion periodically."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 관찰이 꼼꼼함 · 확인 결과를 담담히 알린다
  - 옛 tagline: Let me check the pulses and skin temperature distal to the strap every so often.

### 13.0 (keyPhrase) — B와 다른 필드: ko, tag
지금:
  en: Let me check distal pulses and skin temperature.
  ko: 말초 맥박과 피부 온도를 확인할게요.
  chunks: Let me check / distal pulses / and skin temperature / .
  goal: 1 · tag: 맥박·온도 · icon: stetho
  why: Let me check…는 내가 확인하겠다고 양해를 구해요. distal pulses and skin temperature로 확인할 두 가지를 말해요.
  distractorsKo: ['말초 맥박은 발등이나 손목에서 짚어요.', '확인이 끝나면 차트에 남길게요.']
  blank: temperature ← ['thickness', 'graft', 'temperature', 'tags']
  decoy: and the cuff size
    decoy@0: and the cuff size distal pulses and skin temperature.
    decoy@1: Let me check and the cuff size and skin temperature.
    decoy@2: Let me check distal pulses and the cuff size.
검토 B가 본 옛 값:
  en: Let me check distal pulses and skin temperature.
  ko: 말초 맥박과 피부 체온을 확인할게요.
  chunks: Let me check / distal pulses / and skin temperature / .
  goal: 1 · tag: 맥박·체온 · icon: stetho
  why: Let me check…는 내가 확인하겠다고 양해를 구해요. distal pulses and skin temperature로 확인할 두 가지를 말해요.
  distractorsKo: ['말초 맥박은 발등이나 손목에서 짚어요.', '확인이 끝나면 차트에 남길게요.']
  blank: temperature ← ['thickness', 'graft', 'temperature', 'tags']
  decoy: and the cuff size

### 13.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Circulation below the strap looks intact.
  ko: 보호대 아래 순환은 괜찮아 보여요.
  chunks: Circulation below / the strap / looks intact / .
  goal: 1 · tag: 보호대 아래 · icon: faceWorried
  why: Circulation below the strap…으로 어느 자리의 순환인지 먼저 말해요. looks intact는 이상이 없어 보인다는 보고예요.
  distractorsKo: ['보호대 아래 발이 차가워 보여요.', '보호대 아래 발끝 색이 조금 창백해 보여요.']
  blank: strap ← ['strap', 'knee', 'cuff', 'wrap']
  decoy: looks poor
    decoy@0: looks poor the strap looks intact.
    decoy@1: Circulation below looks poor looks intact.
    decoy@2: Circulation below the strap looks poor.

### 13.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: I'll recheck perfusion periodically.
  ko: 관류를 주기적으로 다시 확인할게요.
  chunks: I'll recheck / perfusion / periodically / .
  goal: 2 · tag: 관류 재확인 · icon: magnify
  why: I'll recheck…periodically는 다시 확인하겠다고 알리고 주기적이라는 점을 덧붙여요.
  distractorsKo: ['다시 확인하려고 담요를 걷을게요.', '발끝이 차면 관류가 떨어졌을지 몰라요.']
  blank: perfusion ← ['posture', 'perfusion', 'tubing', 'drapes']
  decoy: tape position
    decoy@0: tape position perfusion periodically.
    decoy@1: I'll recheck tape position periodically.
    decoy@2: I'll recheck perfusion tape position.
검토 B가 본 옛 값:
  en: I'll recheck perfusion periodically.
  ko: 관류를 주기적으로 다시 확인할게요.
  chunks: I'll recheck / perfusion periodically / .
  goal: 2 · tag: 관류 재확인 · icon: magnify
  why: I'll recheck…periodically는 다시 확인하겠다고 알리고 주기적이라는 점을 덧붙여요.
  distractorsKo: ['다시 확인하려고 담요를 걷을게요.', '발끝이 차면 관류가 떨어졌을지 몰라요.']
  blank: perfusion ← ['posture', 'perfusion', 'tubing', 'drapes']
  decoy: tape position

### 13.3 — B와 다른 필드: 없음
지금:
  en: I'll compare both feet for color and warmth.
  ko: 양쪽 발의 색과 온기를 비교할게요.
  chunks: I'll compare / both feet / for color and warmth / .
  goal: 2 · tag: 양쪽 비교 · icon: magnify
  why: I'll compare…for color and warmth로 비교할 두 가지를 말해요. both feet이 양쪽을 다 본다는 뜻이에요.
  distractorsKo: ['한쪽 발만 차면 그쪽 순환을 의심해요.', '양쪽 손발 색과 온기를 비교할게요.']
  blank: feet ← ['cheeks', 'ears', 'elbows', 'feet']
  decoy: for size and shape
    decoy@0: for size and shape both feet for color and warmth.
    decoy@1: I'll compare for size and shape for color and warmth.
    decoy@2: I'll compare both feet for size and shape.

### 13.4 — B와 다른 필드: chunks
지금:
  en: Let's watch for any early signs of poor circulation.
  ko: 순환 저하의 초기 징후가 있는지 살펴볼게요.
  chunks: Let's watch / for / any early signs / of poor circulation / .
  goal: 2 · tag: 초기 징후 · icon: magnify
  why: Let's watch for any early signs로 이상이 커지기 전 작은 신호를 살피자고 해요.
  distractorsKo: ['어떤 이상이든 초기 징후를 살펴볼게요.', '순환이 나빠지면 발끝 색과 온도가 먼저 변해요.']
  blank: poor ← ['good', 'poor', 'normal', 'steady']
  decoy: of tight padding
    decoy@0: of tight padding for any early signs of poor circulation.
    decoy@1: Let's watch of tight padding any early signs of poor circulation.
    decoy@2: Let's watch for of tight padding of poor circulation.
    decoy@3: Let's watch for any early signs of tight padding.
검토 B가 본 옛 값:
  en: Let's watch for any early signs of poor circulation.
  ko: 순환 저하의 초기 징후가 있는지 살펴볼게요.
  chunks: Let's watch / for any / early signs / of poor circulation / .
  goal: 2 · tag: 초기 징후 · icon: magnify
  why: Let's watch for any early signs로 이상이 커지기 전 작은 신호를 살피자고 해요.
  distractorsKo: ['어떤 이상이든 초기 징후를 살펴볼게요.', '순환이 나빠지면 발끝 색과 온도가 먼저 변해요.']
  blank: poor ← ['good', 'poor', 'normal', 'steady']
  decoy: of tight padding

### 뉘앙스 13·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-pulse
    - w-strap
    cue: '순회간호사 → 동료 간호사: 안전대 아래 맥박이 약한지 확신이 없다. 단정하지 않고 느낀 대로 말하고 같이 짚어 달라고 한다.'
    scale:
    - The pulse below the strap feels faint.
    - There is no pulse below the strap.
    - The limb below the strap is ischemic.
    answerAt: 0
    why: 확신이 없을 때는 느낀 것을 있는 그대로 말하고 같이 확인하자고 하는 것이 맞아요. '맥박이 없다'나 '허혈'은 확인하기 전에 단정하는 말이고, 진단은 간호사의 몫이 아니에요. 확인한 뒤에도 이상하면 바로 보고해요.
    example: The pulse below the strap feels faint — can you feel it too?
    exKo: 안전대 아래 맥박이 약하게 느껴져요, 같이 짚어 봐 주실래요?

### 뉘앙스 13·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pulse
    - w-strap
    - w-distal
    word: pulse
    ko: 맥박
    scenes:
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: Let me check the pulse below the strap again.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Your distal pulse will be monitored for signs of vascular compromise.
      ok: false
      fix: We'll keep feeling the pulse in your foot to make sure blood is flowing well.
    - who: 수술 기록
      icon: board
      en: Distal pulse present; skin warm below the strap.
      ok: true
    why: 동료끼리는 말초 맥박과 혈관 문제라는 말이 정확해요. 환자에게 풀이 없이 쓰면 혈관에 문제가 있다는 말처럼 들려 걱정만 커져요. 환자에게는 발의 맥박을 계속 짚어서 피가 잘 흐르는지 본다고 말해요.

### 뉘앙스 13·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-pulse
    - w-recheck
    - w-strap
    - w-color
    - w-skin
    who: 순회간호사 → 동료 간호사 · 안전대 아래 말초 확인
    icon: me
    before:
    - ''
    - The pulse is probably fine; it's hard to feel in the OR anyway, so let's go on.
    - ''
    options:
    - I'll loosen the strap myself right now and see what happens, then tell you.
    - The pulse is probably fine; it's hard to feel in the OR anyway, so let's go on.
    - Let me recheck the pulse and skin color below the strap, then tell the team.
    answer: Let me recheck the pulse and skin color below the strap, then tell the team.
    notes:
      I'll loosen the strap myself right now and see what happens, then tell you.: 혼자 안전대를 풀어 보겠다는 말이라 고정과 안전을 함께 정하는 일을 건너뛴다.
      The pulse is probably fine; it's hard to feel in the OR anyway, so let's go on.: 짐작과 핑계로 확인하지 않아서 놓친 이상이 보고되지 않는다.
      Let me recheck the pulse and skin color below the strap, then tell the team.: 다시 보고 본 대로 알리겠다고 해서 짐작이 아닌 확인이 남는다.
    why: 맥박이 약한지 모르겠으면 다시 확인하고 본 대로 팀에 알려요. 짐작으로 넘기거나 혼자 안전대를 푸는 것은 안전한 방법이 아니에요.
    ko: 안전대 아래 맥박과 피부색을 다시 보고 팀에 알릴게요

### order 13 — B와 같음
지금:
  ko 말초 순환 4문장 순서 · why 맥박을 확인하고, 이상 징후를 알리고, 압박을 풀어 준 뒤 다시 확인하는 순서예요.
  - I'm checking the pulses in both feet now. | 지금 양쪽 발 맥박을 확인하고 있어요 | 확인
  - A cold foot can mean poor flow, so I'll tell the team what I find. | 발이 차면 혈류 저하일 수 있어서 확인한 걸 팀에 말할게요 | 공유
  - With their input, we'll loosen anything pressing on that leg. | 의견을 들어 그 다리를 누르는 것을 풀게요 | 조정
  - Once it's loosened, I'll check the pulses again. | 풀리면 맥박을 다시 확인할게요 | 재확인

## 14. 체위 재조정 압박 완화 — seed 바뀜, 전부 실음
- persona: Christine Yu (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 환자를 걱정하며 할 일을 묻는다 · role colleague
- tagline: This case is going really long — is there anything we can do for him?
- brief: 주기적 재배치로 압박을 완화하세요.
- goals: ['주기적 재배치로 압박을 완화한다', '재조정을 팀과 조율한다']
- keyPhrases: ["Let's micro-reposition to offload the pressure points.", "I'll clear it with the surgeon first.", 'Even small shifts help relieve compression.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 예방에 적극적 · 제안하며 협조를 구한다
  - 옛 tagline: Long case — with the surgeon's okay, let's micro-reposition to relieve the pressure points.

### 14.0 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's micro-reposition to offload the pressure points.
  ko: 압력점을 덜어 주도록 살짝씩 재배치할게요.
  chunks: Let's micro-reposition / to offload / the pressure points / .
  goal: 1 · tag: 미세 재배치 · icon: compass
  why: micro-reposition은 아주 조금씩 자세를 바꾼다는 한 낱말이에요. to offload가 목적이에요.
  distractorsKo: ['압력점을 덜어낼 부위를 먼저 표시할게요.', '압력점은 환자마다 위치가 조금씩 어긋나요.']
  blank: points ← ['points', 'pads', 'lines', 'tubes']
  decoy: to measure
    decoy@0: to measure to offload the pressure points.
    decoy@1: Let's micro-reposition to measure the pressure points.
    decoy@2: Let's micro-reposition to offload to measure.
검토 B가 본 옛 값:
  en: Let's micro-reposition to offload the pressure points.
  ko: 압박점을 덜어내도록 살짝씩 재배치할게요.
  chunks: Let's micro-reposition / to offload / the pressure points / .
  goal: 1 · tag: 미세 재배치 · icon: compass
  why: micro-reposition은 아주 조금씩 자세를 바꾼다는 한 낱말이에요. to offload가 목적이에요.
  distractorsKo: ['압박점을 덜어낼 부위를 먼저 표시할게요.', '압박점은 환자마다 위치가 조금씩 어긋나요.']
  blank: points ← ['points', 'pads', 'lines', 'tubes']
  decoy: to measure

### 14.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll clear it with the surgeon first.
  ko: 먼저 외과의와 확인할게요.
  chunks: I'll clear it / with the surgeon / first / .
  goal: 2 · tag: 사전 협의 · icon: handshake2
  why: I'll clear it with…first는 먼저 허락을 받겠다는 말이에요. 상대는 the surgeon이에요.
  distractorsKo: ['외과의가 괜찮다고 하면 옮길게요.', '옮기면 시야가 달라져요.']
  blank: clear ← ['file', 'print', 'clear', 'label']
  decoy: I'll tape it
    decoy@0: I'll tape it with the surgeon first.
    decoy@1: I'll clear it I'll tape it first.
    decoy@2: I'll clear it with the surgeon I'll tape it.

### 14.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Even small shifts help relieve compression.
  ko: 작은 자세 이동만으로도 압박이 줄어요.
  chunks: Even small shifts / help relieve / compression / .
  goal: 1 · tag: 작은 이동 · icon: bulb
  why: Even small shifts help…로 작은 일도 효과가 있다고 말해요. 효과는 압박이 줄어드는 것이에요.
  distractorsKo: ['압박이 오래 이어지면 조직이 손상돼요.', '작은 자세 이동만으로도 순환이 나아져요.']
  blank: relieve ← ['measure', 'photograph', 'describe', 'relieve']
  decoy: Even small pads
    decoy@0: Even small pads help relieve compression.
    decoy@1: Even small shifts Even small pads compression.
    decoy@2: Even small shifts help relieve Even small pads.

### 14.3 — B와 다른 필드: 없음
지금:
  en: Let's do a small reposition and check the pressure points again.
  ko: 살짝 자세를 바꾸고 압력점을 다시 확인할게요.
  chunks: Let's do / a small reposition / and check / the pressure points again / .
  goal: 1 · tag: 이동 후 확인 · icon: check
  why: Let's do…and check…again으로 두 동작을 이어 말해요. a small reposition이 작은 재배치예요.
  distractorsKo: ['자세를 바꾸고 나면 눌리는 곳이 달라져요.', '살짝 자세를 바꾸고 온몸을 다시 확인할게요.']
  blank: pressure ← ['trigger', 'entry', 'pressure', 'port']
  decoy: a small pad change
    decoy@0: a small pad change a small reposition and check the pressure points again.
    decoy@1: Let's do a small pad change and check the pressure points again.
    decoy@2: Let's do a small reposition a small pad change the pressure points again.
    decoy@3: Let's do a small reposition and check a small pad change.

### 14.4 — B와 다른 필드: 없음
지금:
  en: I'll ask the surgeon before we shift his position.
  ko: 자세를 바꾸기 전에 외과의에게 물어볼게요.
  chunks: I'll ask / the surgeon / before we shift / his position / .
  goal: 2 · tag: 집도의 문의 · icon: handshake2
  why: I'll ask…before we shift…는 움직이기 전에 허락을 구하겠다는 말이에요.
  distractorsKo: ['외과의는 자세가 시야를 가리는지 판단해요.', '외과의에게 묻기 전에 압력점을 훑어볼게요.']
  blank: position ← ['position', 'pillow', 'drape', 'monitor']
  decoy: his arm board
    decoy@0: his arm board the surgeon before we shift his position.
    decoy@1: I'll ask his arm board before we shift his position.
    decoy@2: I'll ask the surgeon his arm board his position.
    decoy@3: I'll ask the surgeon before we shift his arm board.

### 뉘앙스 14·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-shift
    - w-surgeon
    - w-small
    cue: '순회간호사 → 집도의: 수술이 길어져 압박 부위를 덜어 주고 싶다. 집도의가 손을 쓰고 있어서, 허락을 구하는 말로 분명하게 요청한다.'
    scale:
    - We might shift him a bit sometime.
    - Could we shift him a bit later on?
    - May we shift him slightly now, if you agree?
    answerAt: 2
    why: 수술 중 체위를 바꾸는 일은 집도의·마취팀과 함께 정해요. '언젠가'나 '나중에'로 막연히 말하면 압박이 계속되고, '괜찮으시면 지금'처럼 허락을 구하며 분명히 요청해야 팀이 판단할 수 있어요.
    example: May we shift him slightly now, if you agree?
    exKo: 괜찮으시면 지금 살짝 자세를 옮겨도 될까요?

### 뉘앙스 14·1 context — B와 다름
지금:
    kind: context
    words:
    - w-reposition
    - w-pressure
    - w-point
    word: reposition
    ko: 자세를 다시 잡다
    scenes:
    - who: 대기실 보호자에게
      icon: me
      en: We'll micro-reposition him to offload his pressure points once the surgeon approves.
      ok: false
      fix: With the surgeon's okay, we'll gently shift him to ease the pressure on his body.
    - who: 순회간호사 → 집도의
      icon: me
      en: With your okay, we'd like to reposition him slightly.
      ok: true
    - who: 수술 기록
      icon: board
      en: Slight reposition done with surgeon's approval; pressure points rechecked.
      ok: true
    why: 집도의에게는 허락을 구하는 정확한 말이 맞고 기록에도 그대로 남겨요. 보호자에게 '미세 재배치'와 '압력점 덜기'를 풀이 없이 말하면 알아듣기 어려워요. 보호자에게는 의사 허락을 받아 살짝 옮겨 눌림을 줄인다고 쉬운 말로 알려요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-reposition
    - w-pressure
    - w-point
    word: reposition
    ko: 자세를 다시 잡다
    scenes:
    - who: 대기실 보호자에게
      icon: me
      en: We'll micro-reposition him to offload his pressure points once the surgeon approves.
      ok: false
      fix: With the surgeon's okay, we'll gently shift him to ease the pressure on his body.
    - who: 순회간호사 → 집도의
      icon: me
      en: With your okay, we'd like to reposition him slightly.
      ok: true
    - who: 수술 기록
      icon: board
      en: Slight reposition done with surgeon's approval; pressure points rechecked.
      ok: true
    why: 집도의에게는 허락을 구하는 정확한 말이 맞고 기록에도 그대로 남겨요. 보호자에게 '미세 재배치'와 '압박점 덜기'를 풀이 없이 말하면 알아듣기 어려워요. 보호자에게는 의사 허락을 받아 살짝 옮겨 눌림을 줄인다고 쉬운 말로 알려요.

### 뉘앙스 14·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-small
    - w-shift
    - w-offload
    - w-pressure
    - w-point
    who: 순회간호사 → 집도의 · 수술 중 재배치 요청
    icon: me
    before:
    - ''
    - I'm just going to shift him a bit to relieve the pressure on him.
    - ''
    options:
    - I'm just going to shift him a bit to relieve the pressure on him.
    - Would you be okay with a small shift to offload the pressure points?
    - Let's just wait until the surgeon tells us that it's okay to move him.
    answer: Would you be okay with a small shift to offload the pressure points?
    notes:
      I'm just going to shift him a bit to relieve the pressure on him.: 통보하는 말이라 수술 중 체위를 함께 정하는 일을 건너뛴다.
      Would you be okay with a small shift to offload the pressure points?: 허락을 구하는 질문이라 집도의가 판단할 자리를 남긴다.
      Let's just wait until the surgeon tells us that it's okay to move him.: 먼저 말하지 않고 기다리기만 해서 압박이 그대로 이어진다.
    why: 수술 중 체위는 집도의·마취팀과 함께 정해요. 압박이 걱정되면 먼저 말하되, 통보가 아니라 허락을 구하는 질문으로 해요.
    ko: 압력점을 덜도록 살짝 옮겨도 괜찮을까요?

### order 14 — B와 같음
지금:
  ko 재배치 4문장 순서 · why 줄일 자리를 찾고, 집도의에게 먼저 묻고, 조금 옮긴 뒤 다시 확인하는 순서예요.
  - I'm looking for a spot that a small shift could relieve. | 작은 이동으로 덜 수 있는 자리를 찾고 있어요 | 사정
  - Before we move anything, I'll ask the surgeon. | 움직이기 전에 외과의에게 물을게요 | 문의
  - With the surgeon's okay, we'll shift him a little. | 외과의가 동의하면 조금 옮길게요 | 조정
  - After the shift, I'll check that spot again. | 옮긴 뒤 그 자리를 다시 확인할게요 | 재확인

## 15. 술후 신경 손상 발견 — seed 바뀜, 전부 실음
- persona: Gary Simmons (54y / Male) · mood worried · 걱정이 많고 예민함 · 불안하게 묻는다 · role patient
- tagline: My hand's been numb and weak since I woke up — is that from how I was lying during surgery?
- brief: 술후 신경 손상을 사정하고 환자에게 설명하세요.
- goals: ['술후 신경 손상을 체계적으로 사정한다', '환자에게 증상과 계획을 설명한다']
- keyPhrases: ['Let me check the strength and sensation in your hand.', "I can't say yet what's causing the numbness.", "I'll document this and have the team evaluate it."]
- 바뀐 seed 필드: keyPhrases
  - 옛 persona: 54y / Male · worried · 걱정이 많고 예민함 · 불안하게 묻는다
  - 옛 keyPhrases: ['Let me check the strength and sensation in your hand.', 'Some positioning-related numbness can happen and often improves.', "I'll document this and have the team evaluate it."]

### 15.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let me check the strength and sensation in your hand.
  ko: 손의 힘과 감각을 확인해볼게요.
  chunks: Let me check / the strength / and sensation / in your hand / .
  goal: 1 · tag: 힘·감각 확인 · icon: stetho
  why: Let me check…는 내가 확인하겠다고 양해를 구해요. strength and sensation으로 확인할 두 가지를 묶어요.
  distractorsKo: ['손을 보려고 담요를 걷을게요.', '손의 힘과 감각은 신경 상태의 단서예요.']
  blank: hand ← ['foot', 'hand', 'face', 'leg']
  decoy: in your arm
    decoy@0: in your arm the strength and sensation in your hand.
    decoy@1: Let me check in your arm and sensation in your hand.
    decoy@2: Let me check the strength in your arm in your hand.
    decoy@3: Let me check the strength and sensation in your arm.

### 15.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: I can't say yet what's causing the numbness.
  ko: 아직은 저림의 원인을 말씀드릴 수 없어요.
  chunks: I can't say yet / what's causing / the numbness / .
  goal: 2 · tag: 정직한 답 · icon: speech
  why: I can't say yet으로 지금은 모른다고 솔직히 말하고, yet으로 평가가 이어진다는 여지를 남겨요. 저림의 원인과 경과는 의사가 평가하니 짐작해서 안심시키지 않아요.
  distractorsKo: ['아직은 저림이 얼마나 갈지 말씀드릴 수 없어요.', '저림이 언제 시작됐는지가 중요해요.']
  blank: numbness ← ['bruising', 'numbness', 'nausea', 'itching']
  decoy: what's helping
    decoy@0: what's helping what's causing the numbness.
    decoy@1: I can't say yet what's helping the numbness.
    decoy@2: I can't say yet what's causing what's helping.
검토 B가 본 옛 값:
  en: Some positioning-related numbness can happen and often improves.
  ko: 체위로 인한 저림은 생길 수 있고 대개 좋아져요.
  chunks: Some positioning-related numbness / can happen / and often / improves / .
  goal: 2 · tag: 저림 설명 · icon: speech
  why: Some…can happen은 생길 수 있다고 가능성을 알려 주는 틀이에요. often improves는 대개 좋아진다는 뜻이에요.
  distractorsKo: ['체위로 인한 저림은 생길 수 있고 의사가 살펴볼 거예요.', '체위로 인한 저림은 생길 수 있고 알려 주세요.']
  blank: improves ← ['continues', 'improves', 'returns', 'spreads']
  decoy: needs a check

### 15.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll document this and have the team evaluate it.
  ko: 이걸 기록하고 팀이 평가하도록 할게요.
  chunks: I'll document this / and have / the team / evaluate it / .
  goal: 1 · tag: 기록·평가 · icon: pencil
  why: I'll document this and have…evaluate it으로 기록과 평가 요청을 이어 말해요. have X do는 X가 하도록 한다는 틀이에요.
  distractorsKo: ['팀이 평가하면 결과를 말씀드릴게요.', '평가는 의사와 팀이 함께 맡아서 해요.']
  blank: evaluate ← ['replace', 'relocate', 'restock', 'evaluate']
  decoy: I'll recheck this
    decoy@0: I'll recheck this and have the team evaluate it.
    decoy@1: I'll document this I'll recheck this the team evaluate it.
    decoy@2: I'll document this and have I'll recheck this evaluate it.
    decoy@3: I'll document this and have the team I'll recheck this.

### 15.3 — B와 다른 필드: 없음
지금:
  en: Can you squeeze my fingers and tell me if you feel this?
  ko: 제 손가락을 쥐어보시고 이게 느껴지는지 말씀해 주세요.
  chunks: Can you squeeze / my fingers / and tell me / if you feel this / ?
  goal: 1 · tag: 감각 질문 · icon: stetho
  why: Can you…and tell me if…는 요청과 확인 질문을 이어요. squeeze는 손가락을 쥐는 동작이에요.
  distractorsKo: ['제 손가락을 쥐어보시고 이게 느껴지는지 손가락으로 알려 주세요.', '제 손가락을 쥐어보시고 이게 느껴지면 끄덕여 주세요.']
  blank: feel ← ['see', 'hear', 'feel', 'smell']
  decoy: if it hurts
    decoy@0: if it hurts my fingers and tell me if you feel this?
    decoy@1: Can you squeeze if it hurts and tell me if you feel this?
    decoy@2: Can you squeeze my fingers if it hurts if you feel this?
    decoy@3: Can you squeeze my fingers and tell me if it hurts?

### 15.4 — B와 다른 필드: 없음
지금:
  en: We'll keep checking your hand and let you know what we find.
  ko: 손 상태를 계속 확인하고 알게 되는 대로 말씀드릴게요.
  chunks: We'll keep checking / your hand / and let you know / what we find / .
  goal: 2 · tag: 경과 안내 · icon: speech
  why: We'll keep checking…and let you know…는 계속 살피겠다고 약속하는 틀이에요. what we find로 확인한 결과를 알려요.
  distractorsKo: ['손 상태를 계속 확인하고 의사 선생님께도 알려 드릴게요.', '손 상태를 계속 확인하고 달라지면 기록해 둘게요.']
  blank: checking ← ['checking', 'washing', 'covering', 'warming']
  decoy: your pulse
    decoy@0: your pulse your hand and let you know what we find.
    decoy@1: We'll keep checking your pulse and let you know what we find.
    decoy@2: We'll keep checking your hand your pulse what we find.
    decoy@3: We'll keep checking your hand and let you know your pulse.

### 뉘앙스 15·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-check
    - w-team
    - w-evaluate
    cue: '간호사 → 환자: 수술 뒤 한 손이 저리고 힘이 없다는 환자가 자세 때문이냐고 묻는다. 원인을 단정하지 않고, 지금 확인하고 팀에 알린다고 분명하게 말한다.'
    scale:
    - It's probably nothing — let's wait and see.
    - It could be from positioning; the team will look.
    - I'm checking your hand and telling the team now.
    answerAt: 2
    why: 원인이 자세인지 다른 것인지, 얼마나 심한지는 의사가 평가할 일이에요. 간호사는 원인을 짐작해 말하거나 지켜보자고 하지 않고, 지금 확인하고 팀에 알린다고 분명히 말해야 해요. 그래야 환자도 안심하고 필요한 평가도 빨리 시작돼요.
    example: I'm checking your hand and telling the team now.
    exKo: 지금 손을 확인하고 팀에 알리고 있어요.

### 뉘앙스 15·1 context — B와 다름
지금:
    kind: context
    words:
    - w-numbness
    - w-document
    - w-team
    word: numbness
    ko: 저림
    scenes:
    - who: 회복실 간호사 → 동료 간호사
      icon: me
      en: Patient reports numbness in his hand since waking up.
      ok: true
    - who: 회복실 기록
      icon: board
      en: Numbness and weak grip in the left hand; documented and reported.
      ok: true
    - who: 회복실 환자에게
      icon: me
      en: Your numbness is consistent with ulnar neuropathy from positioning.
      ok: false
      fix: I hear you — your hand feels numb, so I'm checking it and getting the team to look.
    why: 동료에게는 증상을 정확히 말하는 것이 맞아요. 환자에게 간호사가 '자세 때문에 생긴 척골신경병증'이라고 진단하듯 말하면 근거 없는 단정이고 풀이도 없어 겁만 나요. 환자에게는 증상을 인정하고 지금 확인해 팀이 보게 한다고 말해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-numbness
    - w-document
    - w-team
    word: numbness
    ko: 저림
    scenes:
    - who: 회복실 간호사 → 동료 간호사
      icon: me
      en: Patient reports numbness in her hand since waking up.
      ok: true
    - who: 회복실 기록
      icon: board
      en: Numbness and weak grip in the left hand; documented and reported.
      ok: true
    - who: 회복실 환자에게
      icon: me
      en: Your numbness is consistent with ulnar neuropathy from positioning.
      ok: false
      fix: I hear you — your hand feels numb, so I'm checking it and getting the team to look.
    why: 동료에게는 증상을 정확히 말하는 것이 맞아요. 환자에게 간호사가 '자세 때문에 생긴 척골신경병증'이라고 진단하듯 말하면 근거 없는 단정이고 풀이도 없어 겁만 나요. 환자에게는 증상을 인정하고 지금 확인해 팀이 보게 한다고 말해요.

### 뉘앙스 15·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-check
    - w-team
    - w-numbness
    who: 회복실 간호사 → 환자 · 손 저림 호소
    icon: me
    before:
    - ''
    - It's from the way you were lying, and it should get better soon.
    - ''
    options:
    - Don't worry about it — lots of people feel that after surgery.
    - Let me check your hand now, and I'll have the team take a look.
    - It's from the way you were lying, and it should get better soon.
    answer: Let me check your hand now, and I'll have the team take a look.
    notes:
      Don't worry about it — lots of people feel that after surgery.: 걱정 말라는 말로 증상을 가볍게 만들어 환자가 더 말하기를 멈추게 한다.
      Let me check your hand now, and I'll have the team take a look.: 원인이나 경과를 말하지 않고 지금 할 일을 말해서, 약속할 수 있는 것만 말한다.
      It's from the way you were lying, and it should get better soon.: 원인과 호전을 단정해서 간호사가 할 수 없는 진단과 예측을 하고, 평가가 늦어질 수 있다.
    why: 수술 뒤 저림과 힘 빠짐은 환자에게 중요한 말이에요. 원인과 경과는 의사가 평가하므로 간호사는 지금 확인하고 팀이 보게 한다고만 말해요. '곧 나아질 거예요' 같은 보장은 할 수 없어요.
    ko: 지금 손을 확인하고 팀이 보도록 할게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-check
    - w-team
    - w-numbness
    - w-improve
    who: 회복실 간호사 → 환자 · 손 저림 호소
    icon: me
    before:
    - ''
    - It's from the way you were lying, and it should get better soon.
    - ''
    options:
    - Don't worry about it — lots of people feel that after surgery.
    - Let me check your hand now, and I'll have the team take a look.
    - It's from the way you were lying, and it should get better soon.
    answer: Let me check your hand now, and I'll have the team take a look.
    notes:
      Don't worry about it — lots of people feel that after surgery.: 걱정 말라는 말로 증상을 가볍게 만들어 환자가 더 말하기를 멈추게 한다.
      Let me check your hand now, and I'll have the team take a look.: 원인이나 경과를 말하지 않고 지금 할 일을 말해서, 약속할 수 있는 것만 말한다.
      It's from the way you were lying, and it should get better soon.: 원인과 호전을 단정해서 간호사가 할 수 없는 진단과 예측을 하고, 평가가 늦어질 수 있다.
    why: 수술 뒤 저림과 힘 빠짐은 환자에게 중요한 말이에요. 원인과 경과는 의사가 평가하므로 간호사는 지금 확인하고 팀이 보게 한다고만 말해요. '곧 나아질 거예요' 같은 보장은 할 수 없어요.
    ko: 지금 손을 확인하고 팀이 보도록 할게요

### order 15 — B와 같음
지금:
  ko 저림 대응 4문장 순서 · why 손 상태를 보고, 바로 의사에게 알리고, 의사 지시를 따른 뒤 기록하는 순서예요. 마지막 줄이 앞 줄의 의사 결정을 가리켜요.
  - Let me test the grip in your hand. | 손의 쥐는 힘을 확인해 볼게요 | 사정
  - Numbness after surgery matters, so I'm telling the doctor now. | 수술 후 저림은 중요해서 지금 의사에게 알릴게요 | 보고
  - We'll do whatever the doctor orders next. | 다음에 의사가 지시하는 대로 할게요 | 조치
  - Afterward, I'll chart what happened and what the doctor decided. | 그 뒤 있었던 일과 의사의 결정을 기록할게요 | 기록

## 16. 급성 시력 손상 의심
- persona: Susan Reed (63y / Female) · mood panic · 몹시 놀라 겁먹음 · 다급하고 떨리는 목소리로 묻는다 · role patient
- tagline: Everything looks blurry and dark on one side since I woke up — what's happening to my eyes?
- brief: 술후 급성 시력 손상 위험을 사정하고 대응하세요.
- goals: ['술후 시력 변화를 신속히 사정한다', '실명 위험을 긴급 보고한다']
- keyPhrases: ["Tell me exactly what you can and can't see.", "I'm going to have the doctor evaluate this right away.", 'We take any change in vision very seriously.']

### 16.4 — B와 다른 필드: chunks
지금:
  en: I'll note the time this started and call the doctor now.
  ko: 증상이 시작된 시간을 기록하고 지금 의사를 부를게요.
  chunks: I'll note / the time this started / and call / the doctor / now / .
  goal: 2 · tag: 시간 기록·호출 · icon: siren
  why: I'll note…and call…now로 기록과 호출을 한 문장에 묶어요. this started가 증상이 시작된 때예요.
  distractorsKo: ['증상이 시작된 시간은 의사가 판단할 때 중요해요.', '증상이 시작된 시간을 물어보고 지금 의사를 부를게요.']
  blank: started ← ['ended', 'repeated', 'moved', 'started']
  decoy: the time of surgery
    decoy@0: the time of surgery the time this started and call the doctor now.
    decoy@1: I'll note the time of surgery and call the doctor now.
    decoy@2: I'll note the time this started the time of surgery the doctor now.
    decoy@3: I'll note the time this started and call the time of surgery now.
    decoy@4: I'll note the time this started and call the doctor the time of surgery.
검토 B가 본 옛 값:
  en: I'll note the time this started and call the doctor now.
  ko: 증상이 시작된 시간을 기록하고 지금 의사를 부를게요.
  chunks: I'll note / the time this started / and call / the doctor now / .
  goal: 2 · tag: 시간 기록·호출 · icon: siren
  why: I'll note…and call…now로 기록과 호출을 한 문장에 묶어요. this started가 증상이 시작된 때예요.
  distractorsKo: ['증상이 시작된 시간은 의사가 판단할 때 중요해요.', '증상이 시작된 시간을 물어보고 지금 의사를 부를게요.']
  blank: started ← ['ended', 'repeated', 'moved', 'started']
  decoy: the time of surgery

## 17. 구획증후군 조기 징후 — seed 바뀜, 전부 실음
- persona: Monica Diaz (신규 회복실간호사) · mood anxious · 경험이 적어 확신이 없음 · 본 것을 조심스럽게 묻는다 · role colleague
- tagline: Can you come look at his leg? Something doesn't seem right to me.
- brief: 구획증후군 조기 징후를 인지하고 알리세요.
- goals: ['구획증후군 조기 징후를 인지한다', '즉시 의료진에 보고한다']
- keyPhrases: ['The compartment feels tense and firm.', 'Pain is out of proportion to the exam.', 'We need to escalate this immediately.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 회복실간호사 · anxious · 위험 신호에 민감함 · 다급히 소견을 전한다
  - 옛 tagline: The calf is tense and the patient's pain is out of proportion — I'm worried about compartment syndrome.

### 17.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The compartment feels tense and firm.
  ko: 구획이 팽팽하고 딱딱하게 느껴져요.
  chunks: The compartment / feels tense / and firm / .
  goal: 1 · tag: 구획 상태 · icon: siren
  why: The compartment feels…로 만져서 느낀 상태를 보고해요. tense and firm이 팽팽하고 딱딱한 정도예요.
  distractorsKo: ['구획이 돌처럼 딱딱하게 느껴져요.', '구획이 팽팽하고 딱딱해 보여요.']
  blank: compartment ← ['incision', 'dressing', 'compartment', 'pillow']
  decoy: and cold
    decoy@0: and cold feels tense and firm.
    decoy@1: The compartment and cold and firm.
    decoy@2: The compartment feels tense and cold.

### 17.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Pain is out of proportion to the exam.
  ko: 통증이 진찰 소견에 비해 과도해요.
  chunks: Pain / is out of proportion / to the exam / .
  goal: 1 · tag: 통증 보고 · icon: siren
  why: Pain is out of proportion to…는 이 분야의 정해진 표현이에요. 소견에 비해 통증이 지나치게 크다는 뜻이에요.
  distractorsKo: ['통증이 진통제를 써도 가라앉지 않아요.', '통증이 다리를 움직일 때 더 심해요.']
  blank: proportion ← ['control', 'proportion', 'reach', 'range']
  decoy: to the dressing
    decoy@0: to the dressing is out of proportion to the exam.
    decoy@1: Pain to the dressing to the exam.
    decoy@2: Pain is out of proportion to the dressing.
검토 B가 본 옛 값:
  en: Pain is out of proportion to the exam.
  ko: 통증이 진찰 소견에 비해 과도해요.
  chunks: Pain is / out of proportion / to the exam / .
  goal: 1 · tag: 통증 보고 · icon: siren
  why: Pain is out of proportion to…는 이 분야의 정해진 표현이에요. 소견에 비해 통증이 지나치게 크다는 뜻이에요.
  distractorsKo: ['통증이 진통제를 써도 가라앉지 않아요.', '통증이 다리를 움직일 때 더 심해요.']
  blank: proportion ← ['control', 'proportion', 'reach', 'range']
  decoy: to the dressing

### 17.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: We need to escalate this immediately.
  ko: 이건 즉시 상급 보고해야 해요.
  chunks: We need / to escalate this / immediately / .
  goal: 2 · tag: 즉시 보고 · icon: siren
  why: We need to…는 해야 한다는 필요를 말해요. escalate는 더 높은 사람에게 올린다는 동사예요.
  distractorsKo: ['늦으면 근육과 신경이 상해요.', '보고할 땐 징후와 시작 시간을 말해요.']
  blank: escalate ← ['escalate', 'photograph', 'relabel', 'rephrase']
  decoy: to escalate the dressing
    decoy@0: to escalate the dressing to escalate this immediately.
    decoy@1: We need to escalate the dressing immediately.
    decoy@2: We need to escalate this to escalate the dressing.
검토 B가 본 옛 값:
  en: We need to escalate this immediately.
  ko: 이건 즉시 상급 보고해야 해요.
  chunks: We need to / escalate this / immediately / .
  goal: 2 · tag: 즉시 보고 · icon: siren
  why: We need to…는 해야 한다는 필요를 말해요. escalate는 더 높은 사람에게 올린다는 동사예요.
  distractorsKo: ['늦으면 근육과 신경이 상해요.', '보고할 땐 징후와 시작 시간을 말해요.']
  blank: escalate ← ['escalate', 'photograph', 'relabel', 'rephrase']
  decoy: the dressing

### 17.3 — B와 다른 필드: 없음
지금:
  en: The calf looks swollen and the skin feels tight.
  ko: 종아리가 부어 보이고 피부가 팽팽하게 느껴져요.
  chunks: The calf / looks swollen / and the skin / feels tight / .
  goal: 1 · tag: 종아리 소견 · icon: magnify
  why: The calf looks…and the skin feels…로 눈으로 본 것과 만져서 느낀 것을 이어요.
  distractorsKo: ['종아리가 부어 보이고 피부가 팽팽해 보여요.', '종아리가 부어 보이고 피부가 차갑게 느껴져요.']
  blank: calf ← ['thigh', 'ankle', 'calf', 'knee']
  decoy: looks pale
    decoy@0: looks pale looks swollen and the skin feels tight.
    decoy@1: The calf looks pale and the skin feels tight.
    decoy@2: The calf looks swollen looks pale feels tight.
    decoy@3: The calf looks swollen and the skin looks pale.

### 17.4 — B와 다른 필드: chunks, decoy
지금:
  en: Let's call the surgeon now before it gets worse.
  ko: 더 나빠지기 전에 지금 외과의를 부를게요.
  chunks: Let's call / the surgeon / now / before it gets worse / .
  goal: 2 · tag: 외과의 호출 · icon: siren
  why: Let's call…now before…로 지금 부르는 이유를 앞서 말해요. gets worse는 나빠진다는 뜻이에요.
  distractorsKo: ['외과의는 다리 상태를 직접 보고 판단해요.', '압력이 계속 오르면 조직이 망가져요.']
  blank: worse ← ['red', 'loud', 'warm', 'worse']
  decoy: before it gets tight
    decoy@0: before it gets tight the surgeon now before it gets worse.
    decoy@1: Let's call before it gets tight now before it gets worse.
    decoy@2: Let's call the surgeon before it gets tight before it gets worse.
    decoy@3: Let's call the surgeon now before it gets tight.
검토 B가 본 옛 값:
  en: Let's call the surgeon now before it gets worse.
  ko: 더 나빠지기 전에 지금 외과의를 부를게요.
  chunks: Let's call / the surgeon now / before it / gets worse / .
  goal: 2 · tag: 외과의 호출 · icon: siren
  why: Let's call…now before…로 지금 부르는 이유를 앞서 말해요. gets worse는 나빠진다는 뜻이에요.
  distractorsKo: ['외과의는 다리 상태를 직접 보고 판단해요.', '압력이 계속 오르면 조직이 망가져요.']
  blank: worse ← ['red', 'loud', 'warm', 'worse']
  decoy: gets tight

### 뉘앙스 17·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-calf
    - w-tight
    - w-firm
    cue: '회복실 간호사 → 동료 간호사: 환자의 종아리가 팽팽하다. 진단을 단정하지 않고, 본 것과 만져 본 것을 객관적으로 말한다.'
    scale:
    - The calf feels tight and firm to me.
    - This is definitely compartment syndrome.
    - He needs a fasciotomy right now.
    answerAt: 0
    why: 구획증후군인지 판단하고 수술 같은 처치를 정하는 것은 의사의 몫이에요. 간호사는 본 것과 만져 본 것, 통증 정도를 객관적으로 말하고 바로 보고해요. 진단 이름이나 처치를 말하면 근거 없이 단정하는 말이 돼요.
    example: The calf feels tight and firm to me.
    exKo: 종아리가 땅기고 단단하게 느껴져요.

### 뉘앙스 17·1 context — B와 같음
지금:
    kind: context
    words:
    - w-compartment
    - w-tense
    - w-firm
    word: compartment
    ko: 구획(근육 구획)
    scenes:
    - who: 회복실 간호사 → 동료 간호사
      icon: me
      en: The calf compartment feels tense, and the pain is out of proportion.
      ok: true
    - who: 회복실 환자에게
      icon: me
      en: I'm worried about compartment syndrome.
      ok: false
      fix: Your calf is tight and painful, so I'm getting the surgeon to examine it right away.
    - who: 회복실 기록
      icon: board
      en: Calf compartment tense and firm; surgeon notified.
      ok: true
    why: 동료에게는 구획이 팽팽하다는 말이 정확하고 빨라요. 환자에게 풀이 없이 병명을 말하면 겁만 나고 간호사가 진단하는 말처럼 들려요. 환자에게는 종아리가 땅기고 아프니 외과의가 바로 본다고 쉬운 말로 알려요.

### 뉘앙스 17·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-calf
    - w-tense
    - w-pain
    - w-proportion
    - w-surgeon
    who: 회복실 간호사 → 동료 간호사 · 종아리 이상
    icon: me
    before:
    - ''
    - It's probably just swelling after a long case — let's wait and watch for now.
    - ''
    options:
    - The calf is tense and the pain is out of proportion — I'm calling the surgeon now.
    - I'm sure it's compartment syndrome, so I'll tell the surgeon it's confirmed.
    - It's probably just swelling after a long case — let's wait and watch for now.
    answer: The calf is tense and the pain is out of proportion — I'm calling the surgeon now.
    notes:
      The calf is tense and the pain is out of proportion — I'm calling the surgeon now.: 본 것을 객관적으로 말하고 지금 부르겠다고 해서 보고가 바로 간다.
      I'm sure it's compartment syndrome, so I'll tell the surgeon it's confirmed.: 진단을 단정해서 의사가 판단할 일을 간호사가 정해 버린다.
      It's probably just swelling after a long case — let's wait and watch for now.: 부기라고 짐작해서 지켜보자고 하므로 보고가 늦어진다.
    why: 소견이 심상치 않으면 지켜보지 말고 본 것을 객관적으로 말하며 바로 부르세요. 진단을 단정하거나 부기라고 짐작하는 것은 간호사의 일이 아니에요.
    ko: 종아리가 팽팽하고 통증이 소견에 비해 심해서 지금 외과의를 부를게요

### order 17 — B와 다름
지금:
  ko 구획증후군 4문장 순서 · why 소견을 사정하고, 바로 외과의를 부르고, 지시를 따른 뒤 기록하는 순서예요.
  - The calf is swollen and tight, and the pain is out of proportion. | 종아리가 붓고 팽팽하며 통증이 과도해요 | 사정
  - That's a warning sign, so I'm calling the surgeon now. | 경고 신호라서 지금 외과의를 부를게요 | 보고
  - We'll follow his orders for what comes next. | 다음은 외과의 지시를 따를게요 | 조치
  - When it's done, I'll chart the findings and the time. | 끝나면 소견과 시간을 기록할게요 | 기록
검토 B가 본 옛 order:
  ko 구획증후군 4문장 순서 · why 소견을 사정하고, 바로 외과의를 부르고, 지시를 따른 뒤 기록하는 순서예요.
  - The calf is swollen and tight, and the pain is out of proportion. | 종아리가 붓고 팽팽하며 통증이 과도해요 | 사정
  - That's a warning sign, so I'm calling the surgeon now. | 경고 신호라서 지금 외과의를 부를게요 | 보고
  - We'll follow his orders for what comes next. | 다음은 그의 지시를 따를게요 | 조치
  - When it's done, I'll chart the findings and the time. | 끝나면 소견과 시간을 기록할게요 | 기록

## 18. 압박성 횡문근융해 의심 — seed 바뀜, 전부 실음
- persona: Eric Sullivan (신규 회복실간호사) · mood anxious · 경험이 적어 확신이 없음 · 색이 맞는지 확신 없이 묻는다 · role colleague
- tagline: Can you look at his urine bag? I'm not sure about the color.
- brief: 압박성 횡문근융해 의심 소견을 보고하세요.
- goals: ['횡문근융해 의심 소견을 인지한다', '소견을 신속히 보고하고 검사 여부를 확인한다']
- keyPhrases: ['The urine is dark, tea-colored.', "After prolonged pressure I'm concerned about rhabdo.", "Let's notify the team and ask whether to send a CK."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, goals, keyPhrases
  - 옛 persona: 회복실간호사 · anxious · 근거 중심적 · 소견과 계획을 함께 전한다
  - 옛 tagline: After that long case the urine looks tea-colored — I'm thinking rhabdo from prolonged pressure.
  - 옛 goals: ['횡문근융해 의심 소견을 인지한다', '검사와 보고를 신속히 진행한다']
  - 옛 keyPhrases: ['The urine is dark, tea-colored.', "After prolonged pressure I'm concerned about rhabdo.", "Let's send a CK and notify the team."]

### 18.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: The urine is dark, tea-colored.
  ko: 소변이 진한 찻빛이에요.
  chunks: The urine / is dark, / tea-colored / .
  goal: 1 · tag: 소변 색 · icon: lab
  why: The urine is…로 소변이 어떻게 보이는지 말해요. dark, tea-colored로 색을 두 낱말로 짚어요.
  distractorsKo: ['소변이 탁한 찻빛이에요.', '소변이 진한 붉은빛이에요.']
  blank: urine ← ['urine', 'drainage', 'stool', 'sputum']
  decoy: blood-red
    decoy@0: blood-red is dark, tea-colored.
    decoy@1: The urine blood-red tea-colored.
    decoy@2: The urine is dark, blood-red.
검토 B가 본 옛 값:
  en: The urine is dark, tea-colored.
  ko: 소변이 진한 찻빛이에요.
  chunks: The urine is / dark, / tea-colored / .
  goal: 1 · tag: 소변 색 · icon: lab
  why: The urine is…로 소변이 어떻게 보이는지 말해요. dark, tea-colored로 색을 두 낱말로 짚어요.
  distractorsKo: ['소변이 탁한 찻빛이에요.', '소변이 진한 붉은빛이에요.']
  blank: urine ← ['urine', 'drainage', 'stool', 'sputum']
  decoy: blood-red

### 18.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: After prolonged pressure I'm concerned about rhabdo.
  ko: 장시간 압박 후라 횡문근융해가 걱정돼요.
  chunks: After prolonged pressure / I'm concerned / about rhabdo / .
  goal: 1 · tag: 걱정 표현 · icon: faceWorried
  why: After…I'm concerned about…으로 원인과 걱정을 나란히 말해요. rhabdo는 횡문근융해의 줄임말이에요.
  distractorsKo: ['횡문근융해는 눌린 근육이 손상돼서 생겨요.', '소변 색은 근육 손상을 의심하는 단서예요.']
  blank: prolonged ← ['sudden', 'prolonged', 'gentle', 'light']
  decoy: a long case
    decoy@0: a long case I'm concerned about rhabdo.
    decoy@1: After prolonged pressure a long case about rhabdo.
    decoy@2: After prolonged pressure I'm concerned a long case.

### 18.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo
지금:
  en: Let's notify the team and ask whether to send a CK.
  ko: 팀에 알리고 CK 검사를 보낼지 물어볼게요.
  chunks: Let's notify / the team / and ask whether / to send a CK / .
  goal: 2 · tag: 알리고 묻기 · icon: speech
  why: Let's notify…and ask whether…로 소견을 알리는 일과 검사 여부를 묻는 일을 한 문장에 묶어요. CK 같은 혈액검사는 오더나 기관 프로토콜에 따라 보내니, 보낼지는 의사가 정해요.
  distractorsKo: ['팀에 알리고 CK 검사를 미룰지 물어볼게요.', 'CK는 근육 상태를 보는 혈액검사예요.']
  blank: notify ← ['thank', 'teach', 'notify', 'greet']
  decoy: to send a culture
    decoy@0: to send a culture the team and ask whether to send a CK.
    decoy@1: Let's notify to send a culture and ask whether to send a CK.
    decoy@2: Let's notify the team to send a culture to send a CK.
    decoy@3: Let's notify the team and ask whether to send a culture.
검토 B가 본 옛 값:
  en: Let's send a CK and notify the team.
  ko: CK 검사를 보내고 팀에 알릴게요.
  chunks: Let's send / a CK / and notify / the team / .
  goal: 2 · tag: 검사·알림 · icon: lab
  why: Let's send…and notify…는 두 일을 함께 하자는 제안이에요.
  distractorsKo: ['CK는 근육 상태를 보는 혈액검사예요.', '검사 결과는 의사가 해석해요.']
  blank: notify ← ['thank', 'teach', 'notify', 'greet']
  decoy: a note

### 18.3 — B와 다른 필드: 없음
지금:
  en: His urine output has been low since the long case.
  ko: 장시간 수술 이후로 소변량이 적어요.
  chunks: His urine output / has been low / since / the long case / .
  goal: 1 · tag: 소변량 · icon: lab
  why: His urine output has been low는 지금까지 이어진 상태를 현재완료로 말해요. since the long case가 시작 시점이에요.
  distractorsKo: ['장시간 수술 이후로 소변량이 점점 줄어요.', '장시간 수술 이후로 소변이 안 나와요.']
  blank: urine ← ['drain', 'wound', 'suction', 'urine']
  decoy: has been zero
    decoy@0: has been zero has been low since the long case.
    decoy@1: His urine output has been zero since the long case.
    decoy@2: His urine output has been low has been zero the long case.
    decoy@3: His urine output has been low since has been zero.

### 18.4 — B와 다른 필드: chunks
지금:
  en: I'll notify the surgeon and document the finding now.
  ko: 외과의에게 알리고 지금 소견을 기록할게요.
  chunks: I'll notify / the surgeon / and document / the finding / now / .
  goal: 2 · tag: 알림·기록 · icon: siren
  why: I'll notify…and document…now는 알림과 기록을 지금 함께 하겠다는 말이에요.
  distractorsKo: ['외과의는 소견을 보고 검사를 정해요.', '소변 색과 소변량은 근육 손상의 단서예요.']
  blank: finding ← ['finding', 'visit', 'shift', 'count']
  decoy: the wound
    decoy@0: the wound the surgeon and document the finding now.
    decoy@1: I'll notify the wound and document the finding now.
    decoy@2: I'll notify the surgeon the wound the finding now.
    decoy@3: I'll notify the surgeon and document the wound now.
    decoy@4: I'll notify the surgeon and document the finding the wound.
검토 B가 본 옛 값:
  en: I'll notify the surgeon and document the finding now.
  ko: 외과의에게 알리고 지금 소견을 기록할게요.
  chunks: I'll notify / the surgeon / and document / the finding now / .
  goal: 2 · tag: 알림·기록 · icon: siren
  why: I'll notify…and document…now는 알림과 기록을 지금 함께 하겠다는 말이에요.
  distractorsKo: ['외과의는 소견을 보고 검사를 정해요.', '소변 색과 소변량은 근육 손상의 단서예요.']
  blank: finding ← ['finding', 'visit', 'shift', 'count']
  decoy: the wound

### 뉘앙스 18·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-urine
    - w-dark
    - w-teacolored
    cue: '회복실 간호사 → 동료 간호사: 긴 수술 뒤 소변이 진한 찻빛이다. 진단이나 검사를 정하지 않고, 본 것을 객관적으로 말하며 보고하겠다고 한다.'
    scale:
    - His urine looks a bit darker than before.
    - His urine is dark and tea-colored — we should report it.
    - He's in rhabdo — start fluids and send labs.
    answerAt: 1
    why: 횡문근융해인지 판단하고 수액이나 CK 같은 검사를 정하는 것은 의사의 몫이에요. 간호사는 소변 색과 소변량을 객관적으로 보고하고 기록해요. '조금 진해졌다'는 너무 약하고, 진단과 처치를 말하는 것은 간호사의 일이 아니에요.
    example: His urine is dark and tea-colored — we should report it.
    exKo: 소변이 진한 찻빛이에요, 보고해야 해요.

### 뉘앙스 18·1 context — B와 같음
지금:
    kind: context
    words:
    - w-urine
    - w-dark
    - w-output
    word: urine
    ko: 소변
    scenes:
    - who: 회복실 간호사 → 동료 간호사
      icon: me
      en: His urine is dark, and the output has been low.
      ok: true
    - who: 회복실 기록
      icon: board
      en: Urine dark, tea-colored; output low since the long case; surgeon notified.
      ok: true
    - who: 회복실 환자에게
      icon: me
      en: Your urine is positive for myoglobin, which suggests rhabdomyolysis.
      ok: false
      fix: Your urine is darker than normal, so I'm telling the team and we'll watch it closely.
    why: 동료에게는 소변 색과 양을 있는 그대로 말하는 것이 맞아요. 환자에게 간호사가 검사 결과와 병명을 말하면 근거 없는 단정이고 풀이도 없어 겁만 나요. 환자에게는 평소보다 진하니 팀에 알리고 계속 본다고 쉬운 말로 알려요.

### 뉘앙스 18·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-urine
    - w-notify
    - w-team
    - w-ck
    - w-send
    who: 회복실 간호사 → 동료 간호사 · 진한 소변
    icon: me
    before:
    - ''
    - Dark urine isn't urgent, so it can wait until the end of the shift.
    - ''
    options:
    - Dark urine isn't urgent, so it can wait until the end of the shift.
    - I'll send a CK now so the results are ready for the team.
    - I'll tell the team about the urine and ask if they want labs.
    answer: I'll tell the team about the urine and ask if they want labs.
    notes:
      Dark urine isn't urgent, so it can wait until the end of the shift.: 교대 때까지 미루자는 말이라 보고가 늦어진다.
      I'll send a CK now so the results are ready for the team.: 오더 없이 검사를 보내겠다는 말이라 검사를 정하는 의사의 몫을 대신한다.
      I'll tell the team about the urine and ask if they want labs.: 본 것을 알리고 검사는 팀이 정하도록 물어서 간호사와 의사의 역할이 지켜진다.
    why: 진한 소변은 바로 알려야 하지만, 어떤 검사를 할지는 의사가 정해요. 간호사는 본 것을 알리고 검사를 원하는지 물어요.
    ko: 소변 소견을 팀에 알리고 검사를 원하시는지 물어볼게요

### order 18 — B와 다름
지금:
  ko 횡문근융해 의심 4문장 순서 · why 소견을 사정하고, 바로 외과의에게 알리고, 지시를 따른 뒤 기록하는 순서예요.
  - His urine is dark and the output is low. | 소변이 진하고 양이 적어요 | 사정
  - That worries me for muscle injury, so I'm notifying the surgeon now. | 근육 손상이 걱정돼서 지금 외과의에게 알려요 | 보고
  - We'll follow his orders for labs and fluids. | 검사와 수액은 외과의 지시를 따를게요 | 조치
  - Once that's settled, I'll chart what we found and did. | 정해지면 확인한 것과 한 일을 기록할게요 | 기록
검토 B가 본 옛 order:
  ko 횡문근융해 의심 4문장 순서 · why 소견을 사정하고, 바로 외과의에게 알리고, 지시를 따른 뒤 기록하는 순서예요.
  - His urine is dark and the output is low. | 소변이 진하고 양이 적어요 | 사정
  - That worries me for muscle injury, so I'm notifying the surgeon now. | 근육 손상이 걱정돼서 지금 외과의에게 알려요 | 보고
  - We'll follow his orders for labs and fluids. | 검사와 수액은 그의 지시를 따를게요 | 조치
  - Once that's settled, I'll chart what we found and did. | 정해지면 확인한 것과 한 일을 기록할게요 | 기록

## 19. 장시간 수술 손상 재평가 — seed 바뀜, 전부 실음
- persona: Paula Frost (신규 회복실간호사) · mood neutral · 성실하지만 경험이 적음 · 순서를 묻는다 · role colleague
- tagline: He just came out of that long case — where do we start?
- brief: 장시간 수술 후 손상 여부를 전신 재평가하세요.
- goals: ['장시간 수술 후 손상을 전신 재평가한다', '소견을 인계 전 문서화한다']
- keyPhrases: ["Let's do a full skin and neuro reassessment.", 'After a long case like this, we check every pressure point.', 'Document findings before we hand off.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, keyPhrases
  - 옛 persona: 회복실간호사 · neutral · 철저하고 체계적 · 단계별로 짚어 확인한다
  - 옛 tagline: That was an eight-hour case — let's do a head-to-toe skin and neuro reassessment before handoff.
  - 옛 keyPhrases: ["Let's do a full skin and neuro reassessment.", 'After eight hours we check every pressure point.', 'Document findings before we hand off.']

### 19.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's do a full skin and neuro reassessment.
  ko: 전신 피부와 신경학적 재평가를 할게요.
  chunks: Let's do / a full skin / and neuro reassessment / .
  goal: 1 · tag: 전신 재평가 · icon: magnify
  why: Let's do…는 함께 하자는 제안이에요. a full skin and neuro reassessment로 피부와 신경을 한 번에 묶어요.
  distractorsKo: ['전신 재평가를 마치고 결과를 남길게요.', '신경학적 재평가는 손발의 힘과 감각도 포함해요.']
  blank: neuro ← ['lung', 'neuro', 'dental', 'hearing']
  decoy: a full pain
    decoy@0: a full pain a full skin and neuro reassessment.
    decoy@1: Let's do a full pain and neuro reassessment.
    decoy@2: Let's do a full skin a full pain.

### 19.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: After a long case like this, we check every pressure point.
  ko: 이렇게 긴 수술 뒤에는 압력점을 전부 확인해요.
  chunks: After a long case / like this, / we check / every pressure point / .
  goal: 1 · tag: 압력점 확인 · icon: magnify
  why: After a long case like this로 지금 장면을 짚어, 몇 시간이 지나야 본다는 규칙이 아니라 긴 수술 뒤라서 본다는 말이 돼요. every pressure point가 하나도 빼지 않는다는 뜻이에요.
  distractorsKo: ['이렇게 긴 수술 뒤에는 눌린 자리가 붉게 남기 쉬워요.', '수술이 길면 압력점이 눌린 시간도 길어요.']
  blank: check ← ['cover', 'check', 'count', 'draw']
  decoy: every skin fold
    decoy@0: every skin fold like this, we check every pressure point.
    decoy@1: After a long case every skin fold we check every pressure point.
    decoy@2: After a long case like this, every skin fold every pressure point.
    decoy@3: After a long case like this, we check every skin fold.
검토 B가 본 옛 값:
  en: After eight hours we check every pressure point.
  ko: 여덟 시간이 지나면 모든 압력점을 확인해요.
  chunks: After eight hours / we check / every pressure point / .
  goal: 1 · tag: 압력점 확인 · icon: magnify
  why: After…we check…는 때와 확인을 이어 말해요. every가 하나도 빼지 않는다는 뜻이에요.
  distractorsKo: ['수술이 길면 압력점이 눌린 시간도 길어요.', '모든 압력점을 보려고 몸을 옆으로 돌려요.']
  blank: check ← ['cover', 'check', 'count', 'draw']
  decoy: every skin fold

### 19.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Document findings before we hand off.
  ko: 인계하기 전에 소견을 기록하세요.
  chunks: Document findings / before / we hand off / .
  goal: 2 · tag: 기록 지시 · icon: pencil
  why: Document…before we hand off는 명령형으로 시작해 기한을 말해요. hand off는 환자를 넘겨주는 일이에요.
  distractorsKo: ['인계하기 전에 기록할 소견을 확인하세요.', '인계 때는 소견을 말로도 전해요.']
  blank: findings ← ['findings', 'supplies', 'visitors', 'belongings']
  decoy: Document vitals
    decoy@0: Document vitals before we hand off.
    decoy@1: Document findings Document vitals we hand off.
    decoy@2: Document findings before Document vitals.
검토 B가 본 옛 값:
  en: Document findings before we hand off.
  ko: 인계하기 전에 소견을 기록하세요.
  chunks: Document findings / before we / hand off / .
  goal: 2 · tag: 기록 지시 · icon: pencil
  why: Document…before we hand off는 명령형으로 시작해 기한을 말해요. hand off는 환자를 넘겨주는 일이에요.
  distractorsKo: ['인계하기 전에 기록할 소견을 확인하세요.', '인계 때는 소견을 말로도 전해요.']
  blank: findings ← ['findings', 'supplies', 'visitors', 'belongings']
  decoy: Document vitals

### 19.3 — B와 다른 필드: 없음
지금:
  en: I'll compare today's skin findings with the ones from before surgery.
  ko: 오늘 피부 소견을 수술 전과 비교할게요.
  chunks: I'll compare / today's skin findings / with the ones / from before surgery / .
  goal: 1 · tag: 수술 전 비교 · icon: magnify
  why: I'll compare…with the ones…으로 두 시점을 비교하겠다고 알려요. the ones는 앞의 findings를 되풀이하지 않는 대명사예요.
  distractorsKo: ['수술 전 피부 소견은 수술 전 기록지에 남아요.', '비교하려고 수술 전 차트를 열게요.']
  blank: today's ← ["yesterday's", "last month's", "next week's", "today's"]
  decoy: from the last shift
    decoy@0: from the last shift today's skin findings with the ones from before surgery.
    decoy@1: I'll compare from the last shift with the ones from before surgery.
    decoy@2: I'll compare today's skin findings from the last shift from before surgery.
    decoy@3: I'll compare today's skin findings with the ones from the last shift.

### 19.4 — B와 다른 필드: chunks, decoy
지금:
  en: Let's write it all down clearly before the next nurse takes over.
  ko: 다음 간호사가 인계받기 전에 전부 명확히 적어둘게요.
  chunks: Let's write it all down / clearly / before / the next nurse takes over / .
  goal: 2 · tag: 명확한 기록 · icon: pencil
  why: Let's write it all down은 빠짐없이 적자는 뜻이에요. clearly가 읽는 사람이 알아보게 쓴다는 점을 말해요. before 뒤에 인계받을 사람이 와요.
  distractorsKo: ['인계받기 전에 적어둘 내용을 전부 모아 둘게요.', '인계받는 간호사는 기록을 먼저 읽고 질문해요.']
  blank: nurse ← ['patient', 'visitor', 'nurse', 'pharmacist']
  decoy: the next patient comes in
    decoy@0: the next patient comes in clearly before the next nurse takes over.
    decoy@1: Let's write it all down the next patient comes in before the next nurse takes over.
    decoy@2: Let's write it all down clearly the next patient comes in the next nurse takes over.
    decoy@3: Let's write it all down clearly before the next patient comes in.
검토 B가 본 옛 값:
  en: Let's write it all down clearly before the next nurse takes over.
  ko: 다음 간호사가 인계받기 전에 전부 명확히 적어둘게요.
  chunks: Let's write it / all down clearly / before the next nurse / takes over / .
  goal: 2 · tag: 명확한 기록 · icon: pencil
  why: Let's write it all down은 빠짐없이 적자는 뜻이에요. clearly가 읽는 사람이 알아보게 쓴다는 점을 말해요. before 뒤에 인계받을 사람이 와요.
  distractorsKo: ['인계받기 전에 적어둘 내용을 전부 모아 둘게요.', '인계받는 간호사는 기록을 먼저 읽고 질문해요.']
  blank: nurse ← ['patient', 'visitor', 'nurse', 'pharmacist']
  decoy: before the next patient

### 뉘앙스 19·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-skin
    - w-neuro
    - w-check
    cue: '회복실 간호사 → 동료 간호사: 긴 수술이 끝나 인계 전이다. 동료에게 피부와 신경 재평가를 같이 하자고 가볍게 청한다.'
    scale:
    - Can we do a skin and neuro check together?
    - We have to finish a full reassessment first.
    - Nobody leaves until every finding is documented.
    answerAt: 0
    why: 긴 수술 뒤 인계 전에는 피부와 신경 상태를 다시 보고 소견을 기록하는 것이 좋아요. 동료에게는 같이 하자고 청하는 말이 서로 편하고, 시기와 항목은 기관 지침을 따라요. 소견이 있으면 기록에서 그치지 않고 바로 보고해요.
    example: Can we do a skin and neuro check together?
    exKo: 피부와 신경 상태를 같이 확인해 볼까요?

### 뉘앙스 19·1 context — B와 같음
지금:
    kind: context
    words:
    - w-reassessment
    - w-neuro
    - w-skin
    word: reassessment
    ko: 재평가
    scenes:
    - who: 회복실 간호사 → 동료 간호사
      icon: me
      en: Let's do a skin and neuro reassessment before handoff.
      ok: true
    - who: 회복실 환자에게
      icon: me
      en: We're completing your neurovascular reassessment per post-op protocol.
      ok: false
      fix: We're checking your skin and how well you can feel and move, since you were on the table a long time.
    - who: 회복실 기록
      icon: board
      en: Full skin and neuro reassessment completed; findings documented.
      ok: true
    why: 동료끼리는 재평가와 절차를 말하는 것이 정확해요. 환자에게 '신경혈관 재평가'와 '프로토콜'을 풀이 없이 말하면 무슨 일을 하는지 알 수 없어요. 환자에게는 피부와 감각, 움직임을 본다고 쉬운 말로 알려요.

### 뉘앙스 19·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-check
    - w-skin
    - w-neuro
    - w-document
    who: 회복실 간호사 → 동료 간호사 · 인계 전
    icon: me
    before:
    - ''
    - After a case that long, everyone's skin is probably fine, so let's not worry.
    - ''
    options:
    - Let's check the skin and neuro status together before we hand off.
    - I'll write 'skin intact' in the chart now so we can hand off sooner.
    - After a case that long, everyone's skin is probably fine, so let's not worry.
    answer: Let's check the skin and neuro status together before we hand off.
    notes:
      Let's check the skin and neuro status together before we hand off.: 같이 확인하자고 해서 인계 전에 실제로 보는 일이 남는다.
      I'll write 'skin intact' in the chart now so we can hand off sooner.: 확인하기 전에 기록부터 써서 사실이 아닌 기록이 남는다.
      After a case that long, everyone's skin is probably fine, so let's not worry.: 짐작으로 괜찮다고 해서 긴 수술 뒤 확인이 빠진다.
    why: 기록은 실제로 보고 나서 써야 사실이에요. 긴 수술 뒤에는 짐작으로 넘기지 말고 같이 확인한 뒤에 기록하고 인계해요.
    ko: 인계하기 전에 피부와 신경 상태를 같이 확인해요

### order 19 — B와 같음
지금:
  ko 장시간 수술 재평가 4문장 순서 · why 전신을 사정하고, 이상이 보이면 바로 외과의에게 알리고, 그 지시를 따른 뒤 기록하는 순서예요.
  - I'm doing a full skin and neuro check after this long case. | 이 긴 수술 뒤에 전신 피부와 신경을 확인하고 있어요 | 사정
  - If anything looks abnormal, I'll tell the surgeon right away. | 이상한 점이 보이면 바로 외과의에게 알릴게요 | 보고
  - Then we'll follow whatever he orders for it. | 그다음 외과의가 지시하는 대로 따를게요 | 조치
  - Once that's settled, I'll chart what we found and what we did. | 정해지면 확인한 것과 한 일을 기록할게요 | 기록

## 20. 손상 발생 기록·보고 — seed 바뀜, 전부 실음
- persona: Howard Grant (신규 회복실간호사) · mood neutral · 정직하지만 절차에 익숙하지 않음 · 발견한 것을 알리고 할 일을 묻는다 · role colleague
- tagline: I found an injury on him after the case — what do we do now?
- brief: 발생한 손상을 정확히 기록하고 보고하세요.
- goals: ['손상 소견을 정확히 문서화한다', '사건 보고 절차를 이행한다']
- keyPhrases: ["I'm documenting the injury with objective findings.", 'This needs an incident report for follow-up.', 'Accurate records protect the patient and the team.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 회복실간호사 · neutral · 원칙적이고 정직함 · 사실 위주로 기록을 정리한다
  - 옛 tagline: There's a positioning-related injury here — I need to document it accurately and file an incident report.

### 20.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm documenting the injury with objective findings.
  ko: 객관적인 소견으로 손상을 기록하고 있어요.
  chunks: I'm documenting / the injury / with objective findings / .
  goal: 1 · tag: 객관적 기록 · icon: pencil
  why: I'm documenting…with…으로 무엇을 어떤 방식으로 기록하는지 말해요. objective findings는 보고 잰 사실이에요.
  distractorsKo: ['객관적인 소견으로 경위를 기록하고 있어요.', '기록은 누가 읽어도 같은 상황을 떠올려야 하는 거예요.']
  blank: injury ← ['allergy', 'order', 'injury', 'visit']
  decoy: the IV site
    decoy@0: the IV site the injury with objective findings.
    decoy@1: I'm documenting the IV site with objective findings.
    decoy@2: I'm documenting the injury the IV site.

### 20.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: This needs an incident report for follow-up.
  ko: 이건 후속 조치를 위한 사건 보고서가 필요해요.
  chunks: This needs / an incident report / for follow-up / .
  goal: 2 · tag: 사건 보고 · icon: pencil
  why: This needs…for…는 필요한 것과 쓰임을 말해요. incident report는 사건 보고서예요.
  distractorsKo: ['사건 보고서는 같은 일이 되풀이되지 않게 원인을 살펴요.', '사건 보고서는 병원 절차에 따라 작성해요.']
  blank: incident ← ['incident', 'audit', 'annual', 'inventory']
  decoy: by end of shift
    decoy@0: by end of shift an incident report for follow-up.
    decoy@1: This needs by end of shift for follow-up.
    decoy@2: This needs an incident report by end of shift.

### 20.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Accurate records protect the patient and the team.
  ko: 정확한 기록이 환자와 팀을 보호해요.
  chunks: Accurate records / protect / the patient and the team / .
  goal: 1 · tag: 기록의 이유 · icon: bulb
  why: Accurate records protect…는 정확한 기록이 하는 일을 주어로 말해요. the patient and the team이 보호받는 대상이에요.
  distractorsKo: ['정확한 기록은 다음 간호사가 이어 돌보게 해요.', '기록은 병원이 정한 형식으로 남겨요.']
  blank: protect ← ['replace', 'protect', 'remove', 'delay']
  decoy: the bed and the room
    decoy@0: the bed and the room protect the patient and the team.
    decoy@1: Accurate records the bed and the room the patient and the team.
    decoy@2: Accurate records protect the bed and the room.

### 20.3 — B와 다른 필드: 없음
지금:
  en: I'll describe exactly what happened and when we noticed it.
  ko: 정확히 무슨 일이 있었고 언제 알아챘는지 적을게요.
  chunks: I'll describe exactly / what happened / and when / we noticed it / .
  goal: 1 · tag: 경위 기록 · icon: pencil
  why: I'll describe exactly…는 정확히 적겠다는 말이에요. what happened and when we noticed it으로 사건과 알아챈 때를 둘 다 적어요.
  distractorsKo: ['사건 보고서는 의무기록과 따로 작성해서 내요.', '정확히 무슨 일이 있었고 누가 알아챘는지 적을게요.']
  blank: noticed ← ['covered', 'cleaned', 'moved', 'noticed']
  decoy: what he said
    decoy@0: what he said what happened and when we noticed it.
    decoy@1: I'll describe exactly what he said and when we noticed it.
    decoy@2: I'll describe exactly what happened what he said we noticed it.
    decoy@3: I'll describe exactly what happened and when what he said.

### 20.4 — B와 다른 필드: chunks, decoy
지금:
  en: I'll file the report today and update the team at handoff.
  ko: 오늘 보고서를 제출하고 인계 때 팀에 업데이트할게요.
  chunks: I'll file / the report / today / and update the team / at handoff / .
  goal: 2 · tag: 제출·공유 · icon: pencil
  why: I'll file…and update…으로 두 일을 이어 말해요. at handoff는 인계 때라는 시점이에요.
  distractorsKo: ['사건 보고서는 누구를 탓하려는 게 아니에요.', '인계 때는 확인한 소견과 조치를 함께 전해요.']
  blank: file ← ['print', 'read', 'copy', 'file']
  decoy: by phone
    decoy@0: by phone the report today and update the team at handoff.
    decoy@1: I'll file by phone today and update the team at handoff.
    decoy@2: I'll file the report by phone and update the team at handoff.
    decoy@3: I'll file the report today by phone at handoff.
    decoy@4: I'll file the report today and update the team by phone.
검토 B가 본 옛 값:
  en: I'll file the report today and update the team at handoff.
  ko: 오늘 보고서를 제출하고 인계 때 팀에 업데이트할게요.
  chunks: I'll file / the report today / and update / the team at handoff / .
  goal: 2 · tag: 제출·공유 · icon: pencil
  why: I'll file…and update…으로 두 일을 이어 말해요. at handoff는 인계 때라는 시점이에요.
  distractorsKo: ['사건 보고서는 누구를 탓하려는 게 아니에요.', '인계 때는 확인한 소견과 조치를 함께 전해요.']
  blank: file ← ['print', 'read', 'copy', 'file']
  decoy: the team by phone

### 뉘앙스 20·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-finding
    - w-incident
    - w-report
    cue: '회복실 간호사 → 동료 간호사: 체위와 관련된 손상을 발견했다. 객관적인 사실만 차트에 쓰고 사건 보고까지 마친다고 분명하게 말한다.'
    scale:
    - I'll make a note if I get the chance.
    - I'll chart what I saw and what I did.
    - I'll chart the findings and file the incident report.
    answerAt: 2
    why: 체위 관련 손상은 본 것과 시각, 한 조치를 객관적으로 기록하고, 사건 보고는 기관 절차에 따라 올려요. '기회가 되면'은 기록이 밀릴 수 있고, 차트만 쓰면 사건 보고가 빠져요. 원인 추측이나 누구 탓인지는 쓰지 않아요.
    example: I'll chart the findings and file the incident report.
    exKo: 소견을 차트에 쓰고 사건 보고서를 제출할게요.

### 뉘앙스 20·1 context — B와 같음
지금:
    kind: context
    words:
    - w-document
    - w-finding
    - w-injury
    word: document
    ko: 기록하다
    scenes:
    - who: 회복실 환자에게
      icon: me
      en: We've documented that you sustained a pressure injury in the OR, and a report was filed.
      ok: false
      fix: I've noted what we found in your chart, and the surgeon will talk with you about it.
    - who: 회복실 간호사 → 동료 간호사
      icon: me
      en: I'll document exactly what I found and when.
      ok: true
    - who: 회복실 기록
      icon: board
      en: 'Findings documented: area reddened, surgeon notified.'
      ok: true
    why: 동료에게는 무엇을 기록했는지 정확히 말하는 것이 맞아요. 환자에게 간호사가 손상이라는 말과 보고 사실을 한꺼번에 통보하면 설명이 빠져 불안해져요. 환자에게는 본 것을 차트에 적었고 의사가 직접 설명할 거라고 알려요.

### 뉘앙스 20·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-describe
    - w-notice
    - w-incident
    - w-report
    - w-file
    - w-objective
    who: 회복실 간호사 → 동료 간호사 · 체위 손상 기록
    icon: me
    before:
    - ''
    - I'll write that the circulator positioned him badly.
    - ''
    options:
    - I'll write that the circulator positioned him badly.
    - I'll describe what I saw and when, and file the incident report.
    - I'll write that it's probably a positioning injury and leave it there.
    answer: I'll describe what I saw and when, and file the incident report.
    notes:
      I'll write that the circulator positioned him badly.: 누구 탓인지를 적어서 사실이 아닌 해석이 기록에 들어간다.
      I'll describe what I saw and when, and file the incident report.: 본 것과 시각만 적고 보고는 따로 올려서 사실과 절차가 둘 다 지켜진다.
      I'll write that it's probably a positioning injury and leave it there.: 원인을 짐작해 적고 보고는 건너뛴다. 진단은 간호사의 몫이 아니다.
    why: 기록에는 본 것과 시각, 한 조치만 적고 누구 탓인지나 원인 추측은 쓰지 않아요. 사건 보고는 기관 절차에 따라 따로 올려요.
    ko: 본 것과 시각을 적고 사건 보고서를 제출할게요

### order 20 — B와 다름
지금:
  ko 사건 기록·보고 4문장 순서 · why 소견을 확인하고, 바로 보고하고, 지시를 따른 뒤 보고서와 인계로 마무리하는 순서예요.
  - I've examined the injury and noted what I can see. | 손상을 살피고 보이는 것을 적어 뒀어요 | 사정
  - I'm reporting it to the surgeon now. | 지금 외과의에게 보고하고 있어요 | 보고
  - We'll do whatever they order for follow-up. | 후속 조치는 지시받은 대로 할게요 | 조치
  - After that, I'll file an incident report and update the team at handoff. | 그다음 사건 보고서를 제출하고 인계 때 팀에 알릴게요 | 기록
검토 B가 본 옛 order:
  ko 사건 기록·보고 4문장 순서 · why 소견을 확인하고, 바로 보고하고, 지시를 따른 뒤 보고서와 인계로 마무리하는 순서예요.
  - I've examined the injury and noted what I can see. | 손상을 살피고 보이는 것을 적어 뒀어요 | 사정
  - I'm reporting it to the surgeon now. | 지금 외과의에게 보고하고 있어요 | 보고
  - We'll do whatever they order for follow-up. | 후속 조치로 그들이 지시하는 대로 할게요 | 조치
  - After that, I'll file an incident report and update the team at handoff. | 그다음 사건 보고서를 제출하고 인계 때 팀에 알릴게요 | 기록

