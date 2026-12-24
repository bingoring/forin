# or-anaphylaxis — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 105개, 뉘앙스 63문항, order 21장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].


## 0. 알레르기 재확인 — seed 바뀜, 전부 실음
- persona: Emily Carter (마취간호사) · mood neutral · 꼼꼼하고 신중함 · 출발 전에 빠진 것이 없는지 묻는다 · role colleague
- tagline: I'm about to take her back — anything we should go over first?
- brief: 마취 유도 전 환자의 알레르기를 다시 확인하세요.
- goals: ['유도 전 알레르기를 재확인한다', '팀 전체에 알레르기 정보를 공유한다']
- keyPhrases: ["Let's read back her allergies before induction.", 'Any reaction to antibiotics or latex?', "I'll flag these in the room for everyone."]
- 바뀐 seed 필드: tagline, persona.speakingStyle
  - 옛 persona: 마취간호사 · neutral · 꼼꼼하고 신중함 · 항목을 짚어 확인한다
  - 옛 tagline: Before induction, let's reconfirm every allergy on her band and chart.

### 0.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's read back her allergies before induction.
  ko: 유도 전에 환자의 알레르기를 다시 읽어 확인해요.
  chunks: Let's read back / her allergies / before induction / .
  goal: 1 · tag: 재확인 제안 · icon: board
  why: Let's read back은 혼자 보는 대신 소리 내어 함께 맞춰 보자는 제안으로 들려요.
  distractorsKo: ['알레르기를 다시 읽으면 빠진 항목이 드러나요.', '알레르기를 읽기 전에 환자의 차트를 먼저 펼쳐요.']
  blank: induction ← ['induction', 'anatomy', 'posture', 'hygiene']
  decoy: Let's translate
    decoy@0: Let's translate her allergies before induction.
    decoy@1: Let's read back Let's translate before induction.
    decoy@2: Let's read back her allergies Let's translate.

### 0.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Any reaction to antibiotics or latex?
  ko: 항생제나 라텍스에 대한 반응이 있나요?
  chunks: Any reaction / to antibiotics / or latex / ?
  goal: 1 · tag: 반응 확인 · icon: magnify
  why: Any reaction to…?는 진단명이 없어도 겪은 일을 떠올리게 해 주는 열린 물음이에요.
  distractorsKo: ['항생제나 라텍스 반응을 들으셨나요?', '항생제나 라텍스 반응을 차트에 적으셨나요?']
  blank: reaction ← ['objection', 'upgrade', 'subscription', 'reaction']
  decoy: Any access
    decoy@0: Any access to antibiotics or latex?
    decoy@1: Any reaction Any access or latex?
    decoy@2: Any reaction to antibiotics Any access?

### 0.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll flag these in the room for everyone.
  ko: 모두가 알 수 있게 이 알레르기를 방에 표시해 둘게요.
  chunks: I'll flag these / in the room / for everyone / .
  goal: 2 · tag: 표시 약속 · icon: pushpin
  why: I'll…로 내가 할 일을 먼저 밝히면 다른 사람이 그 일을 되묻지 않아도 돼요.
  distractorsKo: ['이 알레르기가 적힌 종이를 차트에 끼워 둘게요.', '이 알레르기를 적어 붙일 스티커를 찾아볼게요.']
  blank: flag ← ['weigh', 'fold', 'flag', 'rinse']
  decoy: in alphabetical order
    decoy@0: in alphabetical order in the room for everyone.
    decoy@1: I'll flag these in alphabetical order for everyone.
    decoy@2: I'll flag these in the room in alphabetical order.

### 0.3 — B와 다른 필드: 없음
지금:
  en: Let's confirm every allergy on her wristband and chart.
  ko: 손목밴드와 차트에서 모든 알레르기를 확인해요.
  chunks: Let's confirm / every allergy / on her wristband / and chart / .
  goal: 1 · tag: 이중 대조 · icon: check
  why: wristband and chart처럼 대조할 두 곳을 말해 두면 어디를 볼지 분명해져요.
  distractorsKo: ['알레르기를 확인하기에 앞서 이름을 맞춰요.', '알레르기는 손목밴드에 색으로도 표시돼요.']
  blank: allergy ← ['incision', 'allergy', 'specimen', 'stitch']
  decoy: in blue ink
    decoy@0: in blue ink every allergy on her wristband and chart.
    decoy@1: Let's confirm in blue ink on her wristband and chart.
    decoy@2: Let's confirm every allergy in blue ink and chart.
    decoy@3: Let's confirm every allergy on her wristband in blue ink.

### 0.4 — B와 다른 필드: 없음
지금:
  en: Please share this with the whole team before we start.
  ko: 시작하기 전에 이걸 팀 전체와 공유해 주세요.
  chunks: Please / share this / with the whole team / before we start / .
  goal: 2 · tag: 팀 공유 · icon: speech
  why: Please와 before we start를 함께 쓰면 부탁하면서도 언제까지인지 알려 줘요.
  distractorsKo: ['팀 전체와 공유할 내용을 먼저 정리해 주세요.', '이걸 팀과 공유한 방법을 짧게 적어 주세요.']
  blank: share ← ['dispute', 'share', 'laminate', 'shorten']
  decoy: in large print
    decoy@0: in large print share this with the whole team before we start.
    decoy@1: Please in large print with the whole team before we start.
    decoy@2: Please share this in large print before we start.
    decoy@3: Please share this with the whole team in large print.

### 뉘앙스 0·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-allergy
    - w-wristband
    - w-chart
    cue: '순회간호사 → 마취간호사: 유도 직전, 손목밴드에는 페니실린 알레르기가 있는데 차트에는 ''알레르기 없음''이에요. 얼마나 구체적으로 말할까요?'
    scale:
    - Something's off with this chart.
    - There's an allergy question here.
    - Band says penicillin; chart says none.
    answerAt: 2
    why: 무엇과 무엇이 어긋나는지를 말해야 상대가 바로 확인할 수 있어요. '뭔가 이상하다'만으로는 어디를 볼지 알 수 없어요.
    example: Band says penicillin; chart says none.
    exKo: 밴드에는 페니실린, 차트에는 없음이에요.

### 뉘앙스 0·1 context — B와 같음
지금:
    kind: context
    words:
    - w-induction
    word: induction
    ko: 마취 유도
    scenes:
    - who: 마취간호사에게
      icon: speech
      en: Can we recheck her allergies before induction?
      ok: true
    - who: 환자에게
      icon: me
      en: We'll reconfirm your allergy status prior to induction.
      ok: false
      fix: We'll go over your allergies once more before you go to sleep.
    - who: 수술 기록
      icon: board
      en: Allergy band checked before induction.
      ok: true
    why: induction은 의료진끼리 쓰는 말이에요. 환자에게는 'before you go to sleep'처럼 풀어 말해요.

### 뉘앙스 0·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-allergy
    who: 환자에게 · 유도 전 확인
    icon: me
    before:
    - 'Do you have any '
    - hypersensitivities
    - ' we should know about?'
    options:
    - allergies
    - hypersensitivities
    - contraindications
    answer: allergies
    notes:
      allergies: 환자가 바로 알아듣는 일상적인 말이에요.
      hypersensitivities: 의료진이 쓰는 긴 용어라 환자가 되묻기 쉬워요.
      contraindications: '''금기 사항''이라는 임상 용어라 환자에게 묻는 말로는 맞지 않아요.'
    why: 환자에게는 쉬운 말로 물어야 빠짐없는 대답을 들을 수 있어요.
    ko: 저희가 알아야 할 알레르기가 있으세요?

### order 0 — B와 같음
지금:
  ko 알레르기 재확인에서 공유까지 · why 먼저 볼 것이 알레르기라고 답한 뒤 항목을 읽고, 환자에게 더 있는지 되묻고, 모인 정보를 팀에 알려요.
  - Yes, her allergies — I have her wristband and chart right here. | 네, 알레르기요. 손목밴드와 차트가 여기 있어요. | 응답
  - Both of them list latex and penicillin as allergies. | 둘 다 라텍스와 페니실린 알레르기로 돼 있어요. | 대조
  - Let me ask her whether there's anything besides those two. | 그 두 가지 말고 더 있는지 여쭤볼게요. | 추가
  - She says that's all, so I'll post both on the board. | 그게 전부라고 하시니 둘 다 게시판에 올릴게요. | 공유

## 1. 흔한 원인 약물 인지 — seed 바뀜, 전부 실음
- persona: David Ortiz (신규 순회간호사) · mood neutral · 배우려는 태도 · 궁금한 점을 하나씩 묻는다 · role colleague
- tagline: I've never seen anaphylaxis in the OR — what usually sets it off?
- brief: 신규 동료에게 마취 중 아나필락시스의 흔한 원인을 짚어 주고, 투여 직후를 잘 보게 하세요.
- goals: ['흔한 유발 약물을 인지한다', '투여 직후 반응을 주의 깊게 관찰한다']
- keyPhrases: ['NMBAs and antibiotics are top triggers.', 'Latex is a less common cause now, but still a risk.', 'Watch closely right after we give these.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, brief, keyPhrases
  - 옛 persona: 마취간호사 · neutral · 지식을 나누길 좋아함 · 요점을 정리해 말한다
  - 옛 tagline: The usual triggers here are muscle relaxants, antibiotics, and latex, so let's stay alert.
  - 옛 brief: 마취 중 아나필락시스의 흔한 원인 약물을 인지하세요.
  - 옛 keyPhrases: ['NMBAs and antibiotics are top triggers.', 'Latex is still a common cause in the OR.', 'Watch closely right after we give these.']

### 1.0 (keyPhrase) — B와 다른 필드: why
지금:
  en: NMBAs and antibiotics are top triggers.
  ko: 근이완제와 항생제가 가장 흔한 유발 요인이에요.
  chunks: NMBAs and antibiotics / are / top triggers / .
  goal: 1 · tag: 원인 짚기 · icon: pill
  why: top triggers는 흔한 쪽이라는 뜻이지 순위를 매기는 말은 아니에요. 지역에 따라 항생제가 더 흔한 곳도, 근이완제가 더 흔한 곳도 있어요.
  distractorsKo: ['근이완제와 항생제가 곧 들어갈 약이에요.', '원인 약은 알레르기 검사로 나중에 확인해요.']
  blank: antibiotics ← ['antibiotics', 'antacids', 'vitamins', 'laxatives']
  decoy: common painkillers
    decoy@0: common painkillers are top triggers.
    decoy@1: NMBAs and antibiotics common painkillers top triggers.
    decoy@2: NMBAs and antibiotics are common painkillers.
검토 B가 본 옛 값:
  en: NMBAs and antibiotics are top triggers.
  ko: 근이완제와 항생제가 가장 흔한 유발 요인이에요.
  chunks: NMBAs and antibiotics / are / top triggers / .
  goal: 1 · tag: 원인 짚기 · icon: pill
  why: top triggers처럼 짧게 말하면 무엇부터 눈여겨볼지 팀이 바로 떠올려요.
  distractorsKo: ['근이완제와 항생제가 곧 들어갈 약이에요.', '원인 약은 알레르기 검사로 나중에 확인해요.']
  blank: antibiotics ← ['antibiotics', 'antacids', 'vitamins', 'laxatives']
  decoy: common painkillers

### 1.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Latex is a less common cause now, but still a risk.
  ko: 라텍스는 이제 덜 흔한 원인이지만 여전히 위험해요.
  chunks: Latex is / a less common cause / now / , but still a risk / .
  goal: 1 · tag: 라텍스 주의 · icon: shield
  why: a less common cause now로 예전보다 줄었다고 말하고, but still a risk를 붙여 그래도 조심해야 한다고 전해요.
  distractorsKo: ['라텍스는 이제 덜 쓰지만 이 방에는 조금 남아 있어요.', '라텍스에 대한 반응은 환자에게 미리 물어 두었어요.']
  blank: cause ← ['shift', 'heartbeat', 'appointment', 'cause']
  decoy: a less common color
    decoy@0: a less common color a less common cause now, but still a risk.
    decoy@1: Latex is a less common color now, but still a risk.
    decoy@2: Latex is a less common cause a less common color, but still a risk.
    decoy@3: Latex is a less common cause now a less common color.
검토 B가 본 옛 값:
  en: Latex is still a common cause in the OR.
  ko: 라텍스는 수술실에서 여전히 흔한 원인이에요.
  chunks: Latex / is still / a common cause / in the OR / .
  goal: 1 · tag: 라텍스 주의 · icon: shield
  why: still을 넣으면 예전 문제로만 여기지 말자는 뜻이 함께 전해져요.
  distractorsKo: ['라텍스는 수술실에서 미리 묻는 항목이에요.', '라텍스 없는 장갑은 수술실에 두는 물품이에요.']
  blank: cause ← ['remedy', 'treatment', 'shield', 'cause']
  decoy: a common glove

### 1.2 (keyPhrase) — B와 다른 필드: why
지금:
  en: Watch closely right after we give these.
  ko: 이 약들을 준 직후를 면밀히 관찰하세요.
  chunks: Watch closely / right after / we give these / .
  goal: 2 · tag: 직후 관찰 · icon: magnify
  why: these는 앞에서 말한 근이완제와 항생제를 가리켜요. right after로 언제 눈을 떼지 말아야 하는지 콕 집어 말해요.
  distractorsKo: ['면밀히 관찰하려면 화면 가까이 서세요.', '이 약들을 준 시각을 바로 적으세요.']
  blank: Watch ← ['Shave', 'Warm', 'Watch', 'Rinse']
  decoy: the wall clock
    decoy@0: the wall clock right after we give these.
    decoy@1: Watch closely the wall clock we give these.
    decoy@2: Watch closely right after the wall clock.
검토 B가 본 옛 값:
  en: Watch closely right after we give these.
  ko: 이 약들을 준 직후를 면밀히 관찰하세요.
  chunks: Watch closely / right after / we give these / .
  goal: 2 · tag: 직후 관찰 · icon: magnify
  why: right after로 언제 눈을 떼지 말아야 하는지 콕 집어 말해요.
  distractorsKo: ['면밀히 관찰하려면 화면 가까이 서세요.', '이 약들을 준 시각을 바로 적으세요.']
  blank: Watch ← ['Shave', 'Warm', 'Watch', 'Rinse']
  decoy: the wall clock

### 1.3 — B와 다른 필드: 없음
지금:
  en: Muscle relaxants can trigger a reaction fast.
  ko: 근이완제는 반응을 빠르게 유발할 수 있어요.
  chunks: Muscle relaxants / can trigger / a reaction fast / .
  goal: 1 · tag: 빠른 반응 · icon: siren
  why: can trigger는 늘 그렇다는 말 없이 가능성을 분명히 알리는 표현이에요.
  distractorsKo: ['근이완제는 삽관을 빠르게 도울 수 있어요.', '근이완제를 준 시각은 따로 남겨 둬요.']
  blank: trigger ← ['polish', 'borrow', 'trigger', 'rehearse']
  decoy: a sore throat
    decoy@0: a sore throat can trigger a reaction fast.
    decoy@1: Muscle relaxants a sore throat a reaction fast.
    decoy@2: Muscle relaxants can trigger a sore throat.

### 1.4 — B와 다른 필드: 없음
지금:
  en: Stay alert whenever we push a new drug.
  ko: 새 약물을 투여할 때마다 경계하세요.
  chunks: Stay alert / whenever we push / a new drug / .
  goal: 2 · tag: 경계 당부 · icon: bell
  why: whenever로 한 번이 아니라 새 약이 들어갈 때마다라는 뜻을 담아요.
  distractorsKo: ['새 약물의 이름표를 함께 읽으세요.', '새 약물을 투여할 때마다 서로 알리세요.']
  blank: drug ← ['splint', 'drug', 'glove', 'mask']
  decoy: a new dressing
    decoy@0: a new dressing whenever we push a new drug.
    decoy@1: Stay alert a new dressing a new drug.
    decoy@2: Stay alert whenever we push a new dressing.

### 뉘앙스 1·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-trigger
    - w-reaction
    cue: '순회간호사 → 신규 간호사: 아직 아무 반응이 없어요. 방금 들어간 약이 반응을 일으킬 가능성을 말할 때, 얼마나 단정할까요?'
    scale:
    - It could still trigger a reaction.
    - It's probably going to trigger a reaction.
    - It's definitely going to trigger a reaction.
    answerAt: 0
    why: 아직 일어나지 않은 일은 'could'처럼 가능성으로 말해야 해요. 흔한 원인 약이라고 해서 반응이 난다고 단정할 수는 없어요.
    example: It could still trigger a reaction.
    exKo: 아직 반응을 일으킬 수 있어요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-trigger
    - w-reaction
    cue: '순회간호사 → 마취간호사: 아직 아무 반응이 없어요. 방금 준 약이 반응을 일으킬 가능성을 말할 때, 얼마나 단정할까요?'
    scale:
    - It could still trigger a reaction.
    - It's probably going to trigger a reaction.
    - It's definitely going to trigger a reaction.
    answerAt: 0
    why: 아직 일어나지 않은 일은 'could'처럼 가능성으로 말해야 해요. 흔한 원인 약이라고 해서 반응이 난다고 단정할 수는 없어요.
    example: It could still trigger a reaction.
    exKo: 아직 반응을 일으킬 수 있어요.

### 뉘앙스 1·1 context — B와 같음
지금:
    kind: context
    words:
    - w-trigger
    word: trigger
    ko: 유발 요인
    scenes:
    - who: 마취간호사에게
      icon: speech
      en: Latex is a possible trigger for her.
      ok: true
    - who: 수술 기록
      icon: board
      en: Suspected trigger and time of exposure recorded.
      ok: true
    - who: 보호자에게
      icon: me
      en: We are eliminating every identified trigger.
      ok: false
      fix: We're keeping anything she has reacted to before away from her.
    why: trigger는 팀 안에서는 짧고 정확하지만, 보호자에게는 딱딱하고 무엇을 한다는 건지 잘 안 들려요.

### 뉘앙스 1·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-antibiotic
    - w-watch
    who: 팀에게 · 항생제가 들어가는 순간
    icon: speech
    before:
    - ''
    - Something's going in, I guess.
    - ''
    options:
    - Something's going in, I guess.
    - Antibiotic's going in now — I'm watching her.
    - The antibiotic is all in already.
    answer: Antibiotic's going in now — I'm watching her.
    notes:
      Something's going in, I guess.: 어떤 약인지 알 수 없어 시간 관계를 따지기 어려워요.
      Antibiotic's going in now — I'm watching her.: 무엇이 언제 들어가는지와 지켜보고 있다는 것이 전해져요.
      The antibiotic is all in already.: 아직 들어가는 중인데 끝났다고 하면 시간 기록이 틀어져요.
    why: 투여 직후를 지켜보려면 무슨 약이 지금 들어가는지를 말해야 해요.
    ko: 항생제가 지금 들어가요. 지켜보고 있어요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-antibiotic
    - w-watch
    who: 마취간호사에게 · 약이 들어가는 순간
    icon: speech
    before:
    - ''
    - Something's going in, I guess.
    - ''
    options:
    - Something's going in, I guess.
    - Antibiotic's going in now — I'm watching her.
    - The antibiotic is all in already.
    answer: Antibiotic's going in now — I'm watching her.
    notes:
      Something's going in, I guess.: 어떤 약인지 알 수 없어 시간 관계를 따지기 어려워요.
      Antibiotic's going in now — I'm watching her.: 무엇이 언제 들어가는지와 지켜보고 있다는 것이 전해져요.
      The antibiotic is all in already.: 아직 들어가는 중인데 끝났다고 하면 시간 기록이 틀어져요.
    why: 투여 직후를 지켜보려면 무슨 약이 지금 들어가는지를 말해야 해요.
    ko: 항생제가 지금 들어가요. 지켜보고 있어요.

### order 1 — B와 같음
지금:
  ko 원인을 알려 주고 대비하기 · why 무엇이 흔한 원인인지 답한 뒤 이 환자의 위험을 짚고, 그에 맞춘 준비를 알리고, 투여 순간을 함께 보자고 해요.
  - Mostly antibiotics and muscle relaxants, and sometimes latex. | 주로 항생제와 근이완제고, 가끔 라텍스예요. | 답
  - She already has that last one, latex, on her allergy list. | 마지막에 말한 라텍스는 이미 알레르기 목록에 있어요. | 위험
  - With that on her list, I've set out latex-free gloves and supplies. | 목록에 있으니 라텍스 없는 장갑과 물품을 꺼내 놨어요. | 준비
  - With latex covered, let's watch her skin as each drug goes in. | 라텍스는 챙겼으니 약이 들어갈 때마다 피부를 봅시다. | 관찰

## 2. epinephrine 위치 확인 — seed 바뀜, 전부 실음
- persona: Laura Bennett (마취간호사) · mood neutral · 대비를 미리 함 · 준비해 둘 것을 말하고 궁금한 점을 받는다 · role colleague
- tagline: I want epi ready to go before we induce — anything you need to know?
- brief: 응급약 epinephrine의 위치를 미리 확인하세요.
- goals: ['epinephrine의 위치를 확인한다', '즉시 사용할 수 있게 준비한다']
- keyPhrases: ["Where's the epi if we need it fast?", "Let's have a syringe drawn up and labeled.", 'The code cart is right outside the door.']
- 바뀐 seed 필드: tagline, persona.speakingStyle
  - 옛 persona: 마취간호사 · neutral · 대비를 미리 함 · 준비 상태를 확인한다
  - 옛 tagline: Let's confirm where the epinephrine is before we induce.

### 2.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Where's the epi if we need it fast?
  ko: 급하게 필요할 때 쓸 에피는 어디에 있나요?
  chunks: Where's / the epi / if we need it fast / ?
  goal: 1 · tag: 위치 질문 · icon: magnify
  why: if we need it fast를 덧붙이면 급할 때 손이 바로 갈 자리를 묻는 것이 분명해져요.
  distractorsKo: ['급하게 쓸 에피를 따로 챙겨 두셨나요?', '급하게 쓸 에피 자리를 목록에서 보셨나요?']
  blank: need ← ['need', 'fold', 'sterilize', 'weigh']
  decoy: on the calendar
    decoy@0: on the calendar the epi if we need it fast?
    decoy@1: Where's on the calendar if we need it fast?
    decoy@2: Where's the epi on the calendar?
검토 B가 본 옛 값:
  en: Where's the epi if we need it fast?
  ko: 급하게 필요할 때 쓸 에피는 어디에 있나요?
  chunks: Where's the epi / if we need it / fast / ?
  goal: 1 · tag: 위치 질문 · icon: magnify
  why: if we need it fast를 덧붙이면 급할 때 손이 바로 갈 자리를 묻는 것이 분명해져요.
  distractorsKo: ['급하게 쓸 에피를 따로 챙겨 두셨나요?', '급하게 쓸 에피 자리를 목록에서 보셨나요?']
  blank: need ← ['need', 'fold', 'sterilize', 'weigh']
  decoy: on the calendar

### 2.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's have a syringe drawn up and labeled.
  ko: 주사기에 미리 뽑아 두고 라벨을 붙여 둡시다.
  chunks: Let's have / a syringe drawn up / and labeled / .
  goal: 2 · tag: 미리 준비 · icon: pill
  why: Let's have …는 준비된 상태를 함께 만들자는 부드러운 제안이에요.
  distractorsKo: ['주사기와 라벨을 약 옆에 꺼내 둡시다.', '서랍에 남은 주사기 개수를 세어 둡시다.']
  blank: labeled ← ['warmed', 'frozen', 'weighed', 'labeled']
  decoy: and weighed
    decoy@0: and weighed a syringe drawn up and labeled.
    decoy@1: Let's have and weighed and labeled.
    decoy@2: Let's have a syringe drawn up and weighed.

### 2.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: The code cart is right outside the door.
  ko: 응급 카트는 문 바로 밖에 있어요.
  chunks: The code cart / is / right outside the door / .
  goal: 1 · tag: 카트 위치 · icon: compass
  why: right outside the door처럼 기준이 되는 곳을 말하면 듣는 사람이 바로 그려 볼 수 있어요.
  distractorsKo: ['응급 카트의 봉인이 뜯겨 있어요.', '응급 카트는 때맞춰 점검하고 있어요.']
  blank: outside ← ['above', 'during', 'beneath', 'outside']
  decoy: painted red
    decoy@0: painted red is right outside the door.
    decoy@1: The code cart painted red right outside the door.
    decoy@2: The code cart is painted red.
검토 B가 본 옛 값:
  en: The code cart is right outside the door.
  ko: 응급 카트는 문 바로 밖에 있어요.
  chunks: The code cart / is right outside / the door / .
  goal: 1 · tag: 카트 위치 · icon: compass
  why: right outside the door처럼 기준이 되는 곳을 말하면 듣는 사람이 바로 그려 볼 수 있어요.
  distractorsKo: ['응급 카트의 봉인이 뜯겨 있어요.', '응급 카트는 때맞춰 점검하고 있어요.']
  blank: outside ← ['above', 'during', 'beneath', 'outside']
  decoy: painted red

### 2.3 — B와 다른 필드: 없음
지금:
  en: Keep the epi within reach at all times.
  ko: 에피를 항상 손 닿는 곳에 두세요.
  chunks: Keep the epi / within reach / at all times / .
  goal: 2 · tag: 곁에 두기 · icon: pushpin
  why: within reach는 몸을 옮기지 않고 잡을 수 있는 거리라는 뜻이에요.
  distractorsKo: ['에피의 유효 기간을 먼저 보세요.', '에피 곁에 주삿바늘도 두세요.']
  blank: reach ← ['memory', 'season', 'reach', 'rhythm']
  decoy: by color
    decoy@0: by color within reach at all times.
    decoy@1: Keep the epi by color at all times.
    decoy@2: Keep the epi within reach by color.

### 2.4 — B와 다른 필드: 없음
지금:
  en: Everyone on the team should know where it is.
  ko: 팀원 모두가 그게 어디 있는지 알아야 해요.
  chunks: Everyone / on the team / should know / where it is / .
  goal: 1 · tag: 팀 공지 · icon: speech
  why: Everyone으로 시작해 한 사람만 아는 정보로 남지 않게 해요.
  distractorsKo: ['팀원에게 알리기 앞서 제가 봐야 해요.', '팀원 모두가 자기 역할도 알아야 해요.']
  blank: know ← ['choose', 'know', 'guess', 'doubt']
  decoy: what it weighs
    decoy@0: what it weighs on the team should know where it is.
    decoy@1: Everyone what it weighs should know where it is.
    decoy@2: Everyone on the team what it weighs where it is.
    decoy@3: Everyone on the team should know what it weighs.

### 뉘앙스 2·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-epi
    cue: '순회간호사 → 마취간호사: 유도 전인데 에피가 카트 어느 칸에 있는지 아직 확인하지 못했어요. 얼마나 급하게 말할까요?'
    scale:
    - I'll track down the epi after induction.
    - Let me find the epi before we start.
    - Nobody moves until I've seen that epi!
    answerAt: 1
    why: 위치 확인은 유도 전에 끝내야 하지만 아직 위기는 아니에요. 시점을 분명히 하되 팀을 몰아세우지는 않아요.
    example: Let me find the epi before we start.
    exKo: 시작하기 전에 에피를 찾아 둘게요.

### 뉘앙스 2·1 context — B와 다름
지금:
    kind: context
    words:
    - w-epi
    word: epi
    ko: 에피네프린
    scenes:
    - who: 환자에게
      icon: me
      en: Your epi's drawn up and labeled in case you crash.
      ok: false
      fix: We keep emergency medicine close by for every patient, just in case.
    - who: 마취간호사에게
      icon: speech
      en: Is the epi labeled?
      ok: true
    - who: 팀에게
      icon: pushpin
      en: The epi is in the top drawer of the code cart.
      ok: true
    why: epi와 'crash'는 의료진끼리의 말이에요. 잠들기 전 환자에게 그대로 쓰면 겁을 줘요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-epi
    word: epi
    ko: 에피네프린
    scenes:
    - who: 환자에게
      icon: me
      en: Your epi's drawn up and labeled in case you crash.
      ok: false
      fix: We keep emergency medicine close by for every patient, just in case.
    - who: 마취간호사에게
      icon: speech
      en: Is the epi labeled?
      ok: true
    - who: 팀에게
      icon: pushpin
      en: The epi is on the anesthesia cart.
      ok: true
    why: epi와 'crash'는 의료진끼리의 말이에요. 잠들기 전 환자에게 그대로 쓰면 겁을 줘요.

### 뉘앙스 2·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-epi
    - w-cart
    who: 마취간호사에게 · 에피 위치 알리기
    icon: speech
    before:
    - 'The epi is '
    - around here somewhere
    - .
    options:
    - around here somewhere
    - probably close by
    - in the top drawer of the cart
    answer: in the top drawer of the cart
    notes:
      around here somewhere: 어디인지 다시 찾아야 해요.
      probably close by: 짐작이라 급할 때 믿고 움직일 수 없어요.
      in the top drawer of the cart: 누구든 바로 손이 갈 수 있는 정확한 위치예요.
    why: 응급약 위치는 찾아보지 않아도 되게 칸까지 말해야 해요.
    ko: 에피는 카트 맨 위 서랍에 있어요.

### order 2 — B와 같음
지금:
  ko 에피네프린 위치 확인 순서 · why 알아야 할 것은 자리라고 답한 뒤 위치를 짚고, 그 자리에서 내용물을 살핀 다음, 팀이 알게 해요.
  - Just where it is — let's find it together before she's asleep. | 어디 있는지만요. 잠들기 전에 같이 찾아요. | 응답
  - It's in the top drawer of the code cart by the door. | 문 옆 응급 카트 맨 위 서랍에 있어요. | 위치
  - While that drawer is open, I'll check the expiry date. | 그 서랍을 연 김에 유효 기간을 볼게요. | 점검
  - The date is fine, so I'll tell the team where it sits. | 날짜는 괜찮으니 팀에 자리를 알릴게요. | 공유

## 3. 활력 급변 감시 — seed 바뀜, 전부 실음
- persona: Chris Palmer (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 무엇을 볼지 묻는다 · role colleague
- tagline: There are so many numbers on that monitor — what do I need to catch?
- brief: 신규 동료와 함께 마취 중 활력징후를 지켜보며, 놓치면 안 되는 변화를 짚어 주세요.
- goals: ['먼저 봐야 할 활력징후 변화를 짚어 준다', '이상 소견을 즉시 알린다']
- keyPhrases: ['Call out any sudden drop in pressure.', 'Watch the heart rate and end-tidal CO2.', 'Early recognition buys us time.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, brief, goals
  - 옛 persona: 마취간호사 · neutral · 집중력이 높음 · 수치를 소리 내어 읽는다
  - 옛 tagline: Keep an eye on the monitor, I want to catch any sudden vital change early.
  - 옛 brief: 마취 중 활력징후의 급변을 감시하세요.
  - 옛 goals: ['활력징후의 급변을 조기에 감지한다', '이상 소견을 즉시 알린다']

### 3.0 (keyPhrase) — B와 다른 필드: why
지금:
  en: Call out any sudden drop in pressure.
  ko: 혈압이 갑자기 떨어지면 소리 내어 알리세요.
  chunks: Call out / any sudden drop / in pressure / .
  goal: 1 · tag: 급락 알림 · icon: siren
  why: Call out은 혼잣말이 아니라 방 안이 다 듣게 말하라는 표현이에요. 마취과도 함께 보고 있지만, 먼저 본 사람이 바로 말해요.
  distractorsKo: ['혈압 알람이 잘 들리게 음량을 올리세요.', '혈압 커프의 감긴 상태를 미리 점검하세요.']
  blank: sudden ← ['sudden', 'scheduled', 'sterile', 'painless']
  decoy: in bed height
    decoy@0: in bed height any sudden drop in pressure.
    decoy@1: Call out in bed height in pressure.
    decoy@2: Call out any sudden drop in bed height.
검토 B가 본 옛 값:
  en: Call out any sudden drop in pressure.
  ko: 혈압이 갑자기 떨어지면 소리 내어 알리세요.
  chunks: Call out / any sudden drop / in pressure / .
  goal: 1 · tag: 급락 알림 · icon: siren
  why: Call out은 혼잣말이 아니라 방 안이 다 듣게 말하라는 표현이에요.
  distractorsKo: ['혈압 알람이 잘 들리게 음량을 올리세요.', '혈압 커프의 감긴 상태를 미리 점검하세요.']
  blank: sudden ← ['sudden', 'scheduled', 'sterile', 'painless']
  decoy: in bed height

### 3.1 (keyPhrase) — B와 다른 필드: why
지금:
  en: Watch the heart rate and end-tidal CO2.
  ko: 심박수와 호기말 이산화탄소를 관찰하세요.
  chunks: Watch / the heart rate / and end-tidal CO2 / .
  goal: 1 · tag: 지표 관찰 · icon: monitor
  why: 볼 지표를 이름으로 말하면 화면의 어디를 볼지 바로 정해져요. 마취과와 함께 보는 값이고, 이것만으로 판단하지는 않아요.
  distractorsKo: ['심박수와 호기말 이산화탄소의 첫 값을 적으세요.', '심박수와 이산화탄소 센서를 이어 두세요.']
  blank: Watch ← ['Watch', 'Shade', 'Fold', 'Shave']
  decoy: with both hands
    decoy@0: with both hands the heart rate and end-tidal CO2.
    decoy@1: Watch with both hands and end-tidal CO2.
    decoy@2: Watch the heart rate with both hands.
검토 B가 본 옛 값:
  en: Watch the heart rate and end-tidal CO2.
  ko: 심박수와 호기말 이산화탄소를 관찰하세요.
  chunks: Watch / the heart rate / and end-tidal CO2 / .
  goal: 1 · tag: 지표 관찰 · icon: monitor
  why: 볼 지표를 이름으로 말하면 화면의 어디를 볼지 바로 정해져요.
  distractorsKo: ['심박수와 호기말 이산화탄소의 첫 값을 적으세요.', '심박수와 이산화탄소 센서를 이어 두세요.']
  blank: Watch ← ['Watch', 'Shade', 'Fold', 'Shave']
  decoy: with both hands

### 3.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Early recognition buys us time.
  ko: 조기에 알아채면 시간을 벌 수 있어요.
  chunks: Early recognition / buys / us time / .
  goal: 1 · tag: 조기 인지 · icon: bulb
  why: buys us time은 빨리 알수록 대응할 여유가 생긴다는 관용 표현이에요.
  distractorsKo: ['기준값을 정해 두면 변화를 견줄 수 있어요.', '활력의 흐름은 이어서 볼 수 있어요.']
  blank: recognition ← ['labeling', 'draping', 'cleaning', 'recognition']
  decoy: space
    decoy@0: space buys us time.
    decoy@1: Early recognition space us time.
    decoy@2: Early recognition buys space.
검토 B가 본 옛 값:
  en: Early recognition buys us time.
  ko: 조기에 알아채면 시간을 벌 수 있어요.
  chunks: Early recognition / buys us / time / .
  goal: 1 · tag: 조기 인지 · icon: bulb
  why: buys us time은 빨리 알수록 대응할 여유가 생긴다는 관용 표현이에요.
  distractorsKo: ['기준값을 정해 두면 변화를 견줄 수 있어요.', '활력의 흐름은 이어서 볼 수 있어요.']
  blank: recognition ← ['labeling', 'draping', 'cleaning', 'recognition']
  decoy: space

### 3.3 — B와 다른 필드: 없음
지금:
  en: Tell me right away if her oxygen saturation drops.
  ko: 산소 포화도가 떨어지면 바로 알려 주세요.
  chunks: Tell me / right away / if her oxygen saturation / drops / .
  goal: 2 · tag: 즉시 보고 · icon: bell
  why: Tell me right away로 기다리지 말라는 뜻을 분명히 해요.
  distractorsKo: ['산소 포화도 센서를 옮길 땐 알려 주세요.', '산소 포화도의 지금 값을 말해 주세요.']
  blank: saturation ← ['temperature', 'capacity', 'saturation', 'resistance']
  decoy: the room number
    decoy@0: the room number right away if her oxygen saturation drops.
    decoy@1: Tell me the room number if her oxygen saturation drops.
    decoy@2: Tell me right away the room number drops.
    decoy@3: Tell me right away if her oxygen saturation the room number.

### 3.4 — B와 다른 필드: 없음
지금:
  en: Any abnormal reading gets reported immediately.
  ko: 비정상적인 측정값은 즉시 보고해요.
  chunks: Any abnormal reading / gets reported / immediately / .
  goal: 2 · tag: 보고 원칙 · icon: pager
  why: 수동태 gets reported는 누가 보든 같은 규칙이 적용된다는 느낌을 줘요.
  distractorsKo: ['비정상적인 측정값은 차트에도 남겨요.', '알람 범위 밖의 값은 소리로 울려요.']
  blank: abnormal ← ['routine', 'abnormal', 'expected', 'printed']
  decoy: gets laminated
    decoy@0: gets laminated gets reported immediately.
    decoy@1: Any abnormal reading gets laminated immediately.
    decoy@2: Any abnormal reading gets reported gets laminated.

### 뉘앙스 3·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-pressure
    - w-drop
    cue: '순회간호사 → 마취간호사: 마취 중 혈압이 방금 뚝 떨어졌어요. 얼마나 분명하게 알릴까요?'
    scale:
    - The numbers look a bit different.
    - Her pressure's a little lower.
    - Her pressure just dropped sharply.
    answerAt: 2
    why: 갑자기 크게 떨어진 것은 무엇이 어떻게 변했는지 바로 알 수 있게 말해야 해요. 흐릿한 말은 급함이 전해지지 않아요.
    example: Her pressure just dropped sharply.
    exKo: 혈압이 방금 뚝 떨어졌어요.

### 뉘앙스 3·1 context — B와 같음
지금:
    kind: context
    words:
    - w-saturation
    word: saturation
    ko: 포화도
    scenes:
    - who: 보호자에게
      icon: me
      en: Her saturation is being trended.
      ok: false
      fix: We're watching her oxygen level the whole time.
    - who: 마취간호사에게
      icon: speech
      en: Her saturation is starting to drop.
      ok: true
    - who: 수술 기록
      icon: board
      en: Oxygen saturation monitored throughout.
      ok: true
    why: saturation과 'trended'는 보호자가 알아듣기 어려워요. 보호자에게는 'oxygen level'로 말해요.

### 뉘앙스 3·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-etco2
    who: 마취간호사에게 · 모니터를 보고
    icon: speech
    before:
    - 'Her end-tidal CO2 '
    - looks different
    - .
    options:
    - looks different
    - just fell
    - shows she's crashing
    answer: just fell
    notes:
      looks different: 올랐는지 내렸는지 알 수 없어요.
      just fell: 무엇이 어느 쪽으로 변했는지 바로 전해져요.
      shows she's crashing: 본 변화를 넘어 상태를 단정하는 말이에요.
    why: 이상 소견은 지표 이름과 변화 방향을 함께 말해야 상대가 바로 확인할 수 있어요.
    ko: 호기말 이산화탄소가 방금 떨어졌어요.

### order 3 — B와 같음
지금:
  ko 볼 지표를 알려 주는 순서 · why 볼 것을 먼저 답하고, 지금 값을 기준으로 삼고, 벗어나면 알리라고 한 뒤, 그 말이 마취과에 닿았는지 챙겨요.
  - Watch her pressure, pulse and end-tidal CO2 most closely. | 혈압, 맥박, 호기말 이산화탄소를 가장 잘 보세요. | 대상
  - All three are steady right now, so that's our baseline. | 지금은 셋 다 안정적이니 이게 기준이에요. | 기준
  - If any of them moves off that baseline, call it out. | 하나라도 그 기준에서 벗어나면 소리 내어 알리세요. | 알림
  - Once you call it out, I'll make sure anesthesia heard you. | 알리시면 마취과가 들었는지 제가 확인할게요. | 확인

## 4. 피부 발진 관찰 — seed 바뀜, 전부 실음
- persona: Nina Walsh (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 무엇을 찾아야 하는지 묻는다 · role colleague
- tagline: Anesthesia asked me to check her skin — what am I looking for?
- brief: 피부를 보러 가는 신규 동료에게 어떤 변화를 어디서 찾을지 알려 주세요.
- goals: ['피부 발진과 홍조를 관찰한다', '초기 징후를 즉시 보고한다']
- keyPhrases: ['Look for flushing, hives, or wheals.', 'Check areas the drapes are hiding.', 'Skin signs can be the first clue.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, brief
  - 옛 persona: 마취간호사 · neutral · 관찰이 세심함 · 발견을 바로 알린다
  - 옛 tagline: Lift the drape edge and check her skin for any flushing or hives.
  - 옛 brief: 마취 중 피부 발진을 관찰하세요.

### 4.0 (keyPhrase) — B와 다른 필드: why
지금:
  en: Look for flushing, hives, or wheals.
  ko: 홍조나 두드러기, 팽진이 있는지 살펴보세요.
  chunks: Look for flushing / , hives / , or wheals / .
  goal: 1 · tag: 피부 관찰 · icon: magnify
  why: Look for 뒤에 모양을 나열하면 무엇을 찾을지 구체적으로 전해져요. wheals는 두드러기에서 볼록하게 부푼 자국을 가리켜요.
  distractorsKo: ['홍조가 잘 드러나도록 조명을 밝게 켜세요.', '홍조를 살핀 부위를 펜으로 표시하세요.']
  blank: flushing ← ['zippers', 'flushing', 'stitches', 'tattoos']
  decoy: , or buttons
    decoy@0: , or buttons, hives, or wheals.
    decoy@1: Look for flushing, or buttons, or wheals.
    decoy@2: Look for flushing, hives, or buttons.
검토 B가 본 옛 값:
  en: Look for flushing, hives, or wheals.
  ko: 홍조나 두드러기, 팽진이 있는지 살펴보세요.
  chunks: Look for flushing / , hives / , or wheals / .
  goal: 1 · tag: 피부 관찰 · icon: magnify
  why: Look for 뒤에 모양을 나열하면 무엇을 찾아야 하는지 구체적으로 전해져요.
  distractorsKo: ['홍조가 잘 드러나도록 조명을 밝게 켜세요.', '홍조를 살핀 부위를 펜으로 표시하세요.']
  blank: flushing ← ['zippers', 'flushing', 'stitches', 'tattoos']
  decoy: , or buttons

### 4.1 (keyPhrase) — B와 다른 필드: chunks, why, distractorsKo
지금:
  en: Check areas the drapes are hiding.
  ko: 수술포가 가리고 있는 부위를 확인하세요.
  chunks: Check / areas / the drapes are hiding / .
  goal: 1 · tag: 가린 곳 · icon: shield
  why: the drapes are hiding으로 눈에 안 띄는 부위를 콕 집어 말해요. 들추기 전에 무균 영역이 깨지지 않게 스크럽 간호사와 맞춰요.
  distractorsKo: ['수술포를 만지는 손의 위생을 확인하세요.', '확인한 부위는 수술포로 도로 덮으세요.']
  blank: drapes ← ['drapes', 'stitches', 'goggles', 'syringes']
  decoy: the lamps
    decoy@0: the lamps areas the drapes are hiding.
    decoy@1: Check the lamps the drapes are hiding.
    decoy@2: Check areas the lamps.
검토 B가 본 옛 값:
  en: Check areas the drapes are hiding.
  ko: 수술포가 가리고 있는 부위를 확인하세요.
  chunks: Check areas / the drapes / are hiding / .
  goal: 1 · tag: 가린 곳 · icon: shield
  why: the drapes are hiding으로 눈에 안 띄는 부위를 콕 집어 말해요.
  distractorsKo: ['수술포를 만지는 손의 위생을 확인하세요.', '수술포를 들어도 되는지 물어보세요.']
  blank: drapes ← ['drapes', 'stitches', 'goggles', 'syringes']
  decoy: the lamps

### 4.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Skin signs can be the first clue.
  ko: 피부 징후가 첫 단서일 수 있어요.
  chunks: Skin signs / can be / the first clue / .
  goal: 1 · tag: 첫 단서 · icon: bulb
  why: can be로 단정하지 않으면서 살펴볼 이유를 알려요. 피부가 깨끗해도 아나필락시스일 수 있고, 혈압이나 기도압이 먼저 변하는 일이 더 많아요.
  distractorsKo: ['피부 징후가 아직 안 보일 수 있어요.', '짙은 피부는 붉은기가 덜 보여요.']
  blank: clue ← ['incision', 'dressing', 'count', 'clue']
  decoy: the last layer
    decoy@0: the last layer can be the first clue.
    decoy@1: Skin signs the last layer the first clue.
    decoy@2: Skin signs can be the last layer.

### 4.3 — B와 다른 필드: 없음
지금:
  en: Tell the team right away if you see a rash.
  ko: 발진이 보이면 바로 팀에 알리세요.
  chunks: Tell the team / right away / if you see / a rash / .
  goal: 2 · tag: 발진 보고 · icon: siren
  why: if you see와 right away를 묶어 보는 순간 곧바로 말해 달라고 해요.
  distractorsKo: ['발진을 살피러 간다고 팀에 알리세요.', '팀에 알린 발진 위치를 적어 두세요.']
  blank: rash ← ['scar', 'tattoo', 'rash', 'mole']
  decoy: a tattoo
    decoy@0: a tattoo right away if you see a rash.
    decoy@1: Tell the team a tattoo if you see a rash.
    decoy@2: Tell the team right away a tattoo a rash.
    decoy@3: Tell the team right away if you see a tattoo.

### 4.4 — B와 다른 필드: 없음
지금:
  en: This could be an early sign of a reaction.
  ko: 이건 반응의 초기 징후일 수 있어요.
  chunks: This / could be / an early sign / of a reaction / .
  goal: 2 · tag: 초기 신호 · icon: bell
  why: could be는 확정하지 않고 가능성을 열어 두는 조심스러운 말이에요.
  distractorsKo: ['이건 반응이 꽤 번진 모습일 수 있어요.', '이건 약을 준 뒤에 생긴 변화예요.']
  blank: early ← ['elegant', 'audible', 'early', 'annual']
  decoy: in the hallway
    decoy@0: in the hallway could be an early sign of a reaction.
    decoy@1: This in the hallway an early sign of a reaction.
    decoy@2: This could be in the hallway of a reaction.
    decoy@3: This could be an early sign in the hallway.

### 뉘앙스 4·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-rash
    cue: '순회간호사 → 마취간호사: 목에 옅은 붉은 기가 조금 보일 뿐, 두드러기인지는 아직 몰라요. 본 만큼 말하려면?'
    scale:
    - I see a little redness on her neck.
    - I see a clear rash across her neck.
    - I see hives all over her whole body.
    answerAt: 0
    why: 본 것보다 크게 말하면 상대의 판단이 달라져요. 옅은 붉은 기는 그대로 말하고, 바로 더 살펴요.
    example: I see a little redness on her neck.
    exKo: 목에 붉은 기가 조금 보여요.

### 뉘앙스 4·1 context — B와 같음
지금:
    kind: context
    words:
    - w-wheal
    word: wheals
    ko: 팽진
    scenes:
    - who: 마취간호사에게
      icon: speech
      en: I'm seeing wheals on her trunk.
      ok: true
    - who: 보호자에게
      icon: me
      en: She developed wheals on her trunk.
      ok: false
      fix: She broke out in raised red bumps on her chest and belly.
    - who: 수술 기록
      icon: board
      en: Wheals noted on both thighs.
      ok: true
    why: wheals와 trunk는 차트와 의료진의 말이에요. 보호자에게는 'raised red bumps'처럼 눈에 그려지게 말해요.

### 뉘앙스 4·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-drape
    who: 마취간호사에게 · 수술포 밑을 보고
    icon: speech
    before:
    - 'Under the drape I see '
    - a little something
    - ' on her thigh.'
    options:
    - a little something
    - an allergic reaction
    - raised red welts
    answer: raised red welts
    notes:
      a little something: 무엇이 보이는지 전해지지 않아요.
      an allergic reaction: 본 것이 아니라 진단을 말해요.
      raised red welts: 모양과 색을 그대로 전해서 상대가 바로 그려 볼 수 있어요.
    why: 간호사는 본 모양을 말하고, 무엇 때문인지는 팀이 판단해요.
    ko: 수술포 밑 허벅지에 붉게 솟은 자국이 보여요.

### order 4 — B와 같음
지금:
  ko 수술포 아래 피부 살피기 · why 살필 것을 답하면서 피부가 깨끗해도 안심할 수 없다고 먼저 알려요. 스크럽 간호사와 맞춰 들어 보고, 새로 보이는 것을 바로 마취과에 알려요.
  - Redness, hives or raised bumps, but clear skin doesn't rule it out. | 붉은 기, 두드러기, 부푼 자국이요. 피부가 깨끗해도 안심할 수는 없어요. | 살필 것
  - The drapes hide those, so I'll ask the scrub to lift this edge. | 수술포에 가려지니 스크럽 간호사에게 이 가장자리를 들어 달라고 할게요. | 요청
  - With it lifted, her chest and belly look red to me. | 들어 보니 가슴과 배가 붉어 보여요. | 관찰
  - That's new since prep, so let's tell anesthesia right now. | 준비할 때는 없던 거니 지금 마취과에 알려요. | 알림

## 5. 산소 공급 준비 — seed 바뀜, 전부 실음
- persona: Mark Sullivan (마취 테크) · mood neutral · 준비성이 철저함 · 무엇을 준비할지 묻는다 · role colleague
- tagline: Anesthesia sent me in to help set up — what do you want ready for her?
- brief: 기도 반응에 대비해 산소 공급을 준비하세요.
- goals: ['고농도 산소 공급을 준비한다', '기도 응급에 대비한 물품을 확인한다']
- keyPhrases: ['Set up for 100 percent oxygen in case we need it.', 'Check the circuit and the bag are ready.', 'Suction should be within reach too.']
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline, keyPhrases
  - 옛 persona: 마취간호사 · neutral · 준비성이 철저함 · 준비물을 점검한다
  - 옛 tagline: Let's have high-flow oxygen ready in case her airway reacts.
  - 옛 keyPhrases: ['Set up for 100 percent oxygen if needed.', 'Check the circuit and the bag are ready.', 'Suction should be within reach too.']

### 5.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Set up for 100 percent oxygen in case we need it.
  ko: 필요할 때를 대비해 100퍼센트 산소를 준비해 두세요.
  chunks: Set up / for 100 percent oxygen / in case / we need it / .
  goal: 1 · tag: 산소 대비 · icon: gear
  why: in case는 '혹시 모르니 미리'라는 뜻이라, 필요해진 뒤가 아니라 지금 갖춰 두자는 말이에요.
  distractorsKo: ['혹시 모르니 마취기 옆 통로를 넓게 비워 두세요.', '벽 산소 배관이 단단히 연결됐는지 손으로 점검하세요.']
  blank: need ← ['suture', 'need', 'drape', 'staple']
  decoy: we fold it
    decoy@0: we fold it for 100 percent oxygen in case we need it.
    decoy@1: Set up we fold it in case we need it.
    decoy@2: Set up for 100 percent oxygen we fold it we need it.
    decoy@3: Set up for 100 percent oxygen in case we fold it.
검토 B가 본 옛 값:
  en: Set up for 100 percent oxygen if needed.
  ko: 필요하면 100퍼센트 산소를 준비하세요.
  chunks: Set up / for 100 percent oxygen / if needed / .
  goal: 1 · tag: 산소 대비 · icon: gear
  why: if needed를 끝에 두면 지금 쓰자는 말이 아니라 대비하자는 말이 돼요.
  distractorsKo: ['산소 배관이 단단히 연결됐는지 점검하세요.', '산소 예비 통의 남은 양을 확인하세요.']
  blank: needed ← ['folded', 'needed', 'signed', 'counted']
  decoy: for a warm blanket

### 5.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Check the circuit and the bag are ready.
  ko: 회로와 백이 준비됐는지 확인하세요.
  chunks: Check / the circuit and the bag / are ready / .
  goal: 1 · tag: 회로 점검 · icon: check
  why: Check … are ready는 있는지만이 아니라 바로 쓸 수 있는지 보라는 말이에요.
  distractorsKo: ['회로와 백의 포장 상태를 확인하세요.', '회로와 백의 점검 결과를 적으세요.']
  blank: circuit ← ['circuit', 'curtain', 'stool', 'pillow']
  decoy: on schedule
    decoy@0: on schedule the circuit and the bag are ready.
    decoy@1: Check on schedule are ready.
    decoy@2: Check the circuit and the bag on schedule.
검토 B가 본 옛 값:
  en: Check the circuit and the bag are ready.
  ko: 회로와 백이 준비됐는지 확인하세요.
  chunks: Check the circuit / and the bag / are ready / .
  goal: 1 · tag: 회로 점검 · icon: check
  why: Check … are ready는 있는지만이 아니라 바로 쓸 수 있는지 보라는 말이에요.
  distractorsKo: ['회로와 백의 포장 상태를 확인하세요.', '회로와 백의 점검 결과를 적으세요.']
  blank: circuit ← ['circuit', 'curtain', 'stool', 'pillow']
  decoy: on schedule

### 5.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Suction should be within reach too.
  ko: 흡인기도 손 닿는 곳에 있어야 해요.
  chunks: Suction should be / within reach / too / .
  goal: 2 · tag: 흡인 준비 · icon: pushpin
  why: too를 붙여 앞에서 챙긴 것에 하나를 더 얹어 말해요.
  distractorsKo: ['흡인기도 유도 전에 켜 봐야 해요.', '흡인기의 여분 팁도 곁에 있어야 해요.']
  blank: reach ← ['earshot', 'memory', 'reason', 'reach']
  decoy: The footrest should be
    decoy@0: The footrest should be within reach too.
    decoy@1: Suction should be The footrest should be too.
    decoy@2: Suction should be within reach The footrest should be.

### 5.3 — B와 다른 필드: 없음
지금:
  en: Let's have the airway equipment set up early.
  ko: 기도 장비를 미리 준비해 둡시다.
  chunks: Let's have / the airway equipment / set up early / .
  goal: 2 · tag: 장비 준비 · icon: stetho
  why: early는 필요해지기 전에 챙기자는 뜻을 담아요.
  distractorsKo: ['쓴 기도 장비는 따로 모아 둡시다.', '기도 장비의 불빛을 켜 봅시다.']
  blank: airway ← ['dialysis', 'casting', 'traction', 'airway']
  decoy: the positioning pillows
    decoy@0: the positioning pillows the airway equipment set up early.
    decoy@1: Let's have the positioning pillows set up early.
    decoy@2: Let's have the airway equipment the positioning pillows.

### 5.4 — B와 다른 필드: 없음
지금:
  en: Make sure the mask seals well before we start.
  ko: 시작하기 전에 마스크가 잘 밀착되는지 확인하세요.
  chunks: Make sure / the mask seals / well / before we start / .
  goal: 1 · tag: 밀착 확인 · icon: check
  why: Make sure로 말하면 빠뜨리지 말아야 할 확인이라는 무게가 실려요.
  distractorsKo: ['시작하기 전에 마스크가 크기별로 있는지 확인하세요.', '마스크를 대기 전에 환자분께 설명하세요.']
  blank: seals ← ['whistles', 'folds', 'seals', 'prints']
  decoy: in the brochure
    decoy@0: in the brochure the mask seals well before we start.
    decoy@1: Make sure in the brochure well before we start.
    decoy@2: Make sure the mask seals in the brochure before we start.
    decoy@3: Make sure the mask seals well in the brochure.

### 뉘앙스 5·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-oxygen
    - w-set
    cue: '순회간호사 → 마취간호사: 기도 반응은 아직 없고, 고농도 산소를 바로 쓸 수 있게 차려만 놓았어요. 지금 상태를 맞게 말하려면?'
    scale:
    - I'll go find the oxygen if it comes to that.
    - The oxygen's set up in case she needs it.
    - The oxygen's already running at full flow.
    answerAt: 1
    why: 대비해 둔 것과 이미 주고 있는 것은 달라요. 'in case'를 쓰면 일이 생기기 전에 준비했다는 뜻이 전해져요.
    example: The oxygen's set up in case she needs it.
    exKo: 필요할 때를 대비해 산소를 준비해 뒀어요.

### 뉘앙스 5·1 context — B와 다름
지금:
    kind: context
    words:
    - w-circuit
    word: circuit
    ko: 호흡 회로
    scenes:
    - who: 마취간호사에게
      icon: speech
      en: The circuit and bag are checked.
      ok: true
    - who: 마취 테크에게
      icon: handshake2
      en: Can you grab a spare circuit?
      ok: true
    - who: 환자에게
      icon: me
      en: I'm verifying circuit integrity before preoxygenation.
      ok: false
      fix: I'm making sure your breathing equipment works before you go to sleep.
    why: 회로 온전성과 산소 전처치는 환자에게 풀이 없이 쓰면 무슨 일인지 알 수 없어요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-circuit
    word: circuit
    ko: 호흡 회로
    scenes:
    - who: 마취간호사에게
      icon: speech
      en: The circuit and bag are checked.
      ok: true
    - who: 동료 간호사에게
      icon: handshake2
      en: Can you grab a spare circuit?
      ok: true
    - who: 환자에게
      icon: me
      en: I'm verifying circuit integrity before preoxygenation.
      ok: false
      fix: I'm making sure your breathing equipment works before you go to sleep.
    why: 회로 온전성과 산소 전처치는 환자에게 풀이 없이 쓰면 무슨 일인지 알 수 없어요.

### 뉘앙스 5·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-suction
    - w-reach
    who: 마취간호사에게 · 준비 상태 알리기
    icon: speech
    before:
    - 'The suction is '
    - somewhere nearby
    - .
    options:
    - on and within reach
    - somewhere nearby
    - still in its wrapper
    answer: on and within reach
    notes:
      on and within reach: 켜져 있고 손이 닿는다는 두 가지가 다 전해져요.
      somewhere nearby: 어디인지, 쓸 수 있는지 알 수 없어요.
      still in its wrapper: 아직 쓸 수 없는 상태예요. 기도 대비로는 부족해요.
    why: 흡인기는 있다는 말보다 바로 쓸 수 있다는 말이 필요해요.
    ko: 흡인기는 켜져 있고 손 닿는 곳에 있어요.

### order 5 — B와 같음
지금:
  ko 산소 공급 준비 순서 · why 무엇부터 할지 답한 뒤 공급원을 켜고, 거기에 회로를 연결해 새는지 보고, 준비됐다고 알려요.
  - Let's start with the wall oxygen — can you turn it on? | 벽 산소부터 하죠. 틀어 주시겠어요? | 응답
  - It's flowing well, so let's connect the circuit and bag to it. | 잘 나오니 회로와 백을 거기에 연결합시다. | 연결
  - With those connected, squeeze the bag to check for leaks. | 연결했으니 백을 짜서 새는지 봐 주세요. | 점검
  - No leaks, so I'll tell anesthesia it's all ready. | 새지 않으니 준비됐다고 마취과에 말할게요. | 보고

## 6. 저혈압·빈맥 초기 — seed 바뀜, 전부 실음
- persona: Rachel Kim (마취간호사) · mood worried · 변화를 예민하게 포착함 · 손이 묶여 수치를 불러 달라고 한다 · role colleague
- tagline: I'm tied up at her airway — what are her numbers doing?
- brief: 초기 순환 변화인 저혈압과 빈맥에 대응하세요.
- goals: ['초기 순환 변화를 아나필락시스 가능성으로 의심한다', '수액과 보고로 즉시 대응한다']
- keyPhrases: ["Pressure's falling and heart rate's climbing.", "I'll tell the surgeon — want me to open the fluids?", 'Could this be the start of anaphylaxis?']
- 바뀐 seed 필드: tagline, persona.speakingStyle, keyPhrases
  - 옛 persona: 마취간호사 · worried · 변화를 예민하게 포착함 · 수치와 판단을 함께 전한다
  - 옛 tagline: Her pressure's dropping and she's tachycardic, this could be an early reaction.
  - 옛 keyPhrases: ["Pressure's falling and heart rate's climbing.", "Let's open the fluids and tell the surgeon.", 'Could this be the start of anaphylaxis?']

### 6.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Pressure's falling and heart rate's climbing.
  ko: 혈압은 떨어지고 심박수는 오르고 있어요.
  chunks: Pressure's / falling / and heart rate's climbing / .
  goal: 1 · tag: 순환 보고 · icon: monitor
  why: 두 수치의 방향을 한 문장에 붙여 말하면 상대가 양상을 바로 그려요.
  distractorsKo: ['혈압과 심박수 알람이 함께 울리고 있어요.', '마취 중에는 환자가 어지럼을 호소하지 못해요.']
  blank: climbing ← ['folding', 'climbing', 'printing', 'drying']
  decoy: and the table's rising
    decoy@0: and the table's rising falling and heart rate's climbing.
    decoy@1: Pressure's and the table's rising and heart rate's climbing.
    decoy@2: Pressure's falling and the table's rising.
검토 B가 본 옛 값:
  en: Pressure's falling and heart rate's climbing.
  ko: 혈압은 떨어지고 심박수는 오르고 있어요.
  chunks: Pressure's falling / and heart rate's / climbing / .
  goal: 1 · tag: 순환 보고 · icon: monitor
  why: 두 수치의 방향을 한 문장에 붙여 말하면 상대가 양상을 바로 그려요.
  distractorsKo: ['혈압과 심박수 알람이 함께 울리고 있어요.', '마취 중에는 환자가 어지럼을 호소하지 못해요.']
  blank: climbing ← ['folding', 'climbing', 'printing', 'drying']
  decoy: and the table's

### 6.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: I'll tell the surgeon — want me to open the fluids?
  ko: 집도의에게는 제가 알릴게요. 수액을 열까요?
  chunks: I'll tell / the surgeon / — want me / to open the fluids / ?
  goal: 2 · tag: 대응 제안 · icon: run
  why: I'll tell로 내가 할 일은 바로 맡고, want me to…?로 수액을 열지는 마취간호사에게 물어요.
  distractorsKo: ['집도의에게는 제가 알렸어요. 수액은 얼마나 열까요?', '집도의도 들었어요. 수액 백을 새로 걸까요?']
  blank: surgeon ← ['surgeon', 'scalpel', 'footrest', 'forceps']
  decoy: to open the mail
    decoy@0: to open the mail the surgeon — want me to open the fluids?
    decoy@1: I'll tell to open the mail — want me to open the fluids?
    decoy@2: I'll tell the surgeon to open the mail to open the fluids?
    decoy@3: I'll tell the surgeon — want me to open the mail?
검토 B가 본 옛 값:
  en: Let's open the fluids and tell the surgeon.
  ko: 수액을 열고 집도의에게 알립시다.
  chunks: Let's open the fluids / and tell / the surgeon / .
  goal: 2 · tag: 대응 제안 · icon: run
  why: Let's로 묶어 말하면 할 일 두 가지를 함께 움직이자는 제안이 돼요.
  distractorsKo: ['수액을 여는 팔을 먼저 말합시다.', '집도의에게 알리는 값을 띄웁시다.']
  blank: surgeon ← ['surgeon', 'porter', 'visitor', 'cleaner']
  decoy: Let's open the packs

### 6.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Could this be the start of anaphylaxis?
  ko: 이게 아나필락시스의 시작일 수 있을까요?
  chunks: Could this be / the start / of anaphylaxis / ?
  goal: 1 · tag: 가능성 제기 · icon: bulb
  why: Could this be…?는 단정하지 않고 상대의 판단을 청하는 물음이에요.
  distractorsKo: ['이게 아나필락시스라면 피부도 변할까요?', '이게 아나필락시스라면 누구를 더 부를까요?']
  blank: start ← ['start', 'cure', 'cost', 'name']
  decoy: the cure
    decoy@0: the cure the start of anaphylaxis?
    decoy@1: Could this be the cure of anaphylaxis?
    decoy@2: Could this be the start the cure?

### 6.3 — B와 다른 필드: 없음
지금:
  en: Let's check her blood pressure again.
  ko: 혈압을 다시 확인해요.
  chunks: Let's check / her blood pressure / again / .
  goal: 1 · tag: 재측정 · icon: redo
  why: again으로 방금 본 값을 한 번 더 보자는 뜻을 전해요.
  distractorsKo: ['혈압을 확인할 커프를 잡아요.', '혈압이 여전히 낮아요.']
  blank: pressure ← ['drive', 'orange', 'donor', 'pressure']
  decoy: with a smile
    decoy@0: with a smile her blood pressure again.
    decoy@1: Let's check with a smile again.
    decoy@2: Let's check her blood pressure with a smile.

### 6.4 — B와 다른 필드: 없음
지금:
  en: This pattern fits early anaphylaxis — should I get the epi?
  ko: 이 양상은 초기 아나필락시스와 맞아요, 에피를 가져올까요?
  chunks: This pattern fits / early anaphylaxis / — should I / get the epi / ?
  goal: 1 · tag: 준비 질문 · icon: board
  why: fits로 본 것이 어디에 맞는지만 말하고, 할 일은 should I로 물어요. 판단은 마취과에 남기면서 준비는 늦추지 않아요.
  distractorsKo: ['이 양상이 처음 나온 때는 적었어요, 불러 드릴까요?', '에피를 가져왔어요, 라벨에 적힌 농도를 읽어 드릴까요?']
  blank: early ← ['dental', 'seasonal', 'early', 'chronic']
  decoy: This drape fits
    decoy@0: This drape fits early anaphylaxis — should I get the epi?
    decoy@1: This pattern fits This drape fits — should I get the epi?
    decoy@2: This pattern fits early anaphylaxis This drape fits get the epi?
    decoy@3: This pattern fits early anaphylaxis — should I This drape fits?

### 뉘앙스 6·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-anaphylaxis
    cue: '순회간호사 → 마취간호사: 혈압이 떨어지고 심박수가 오르지만 원인은 아직 몰라요. 걱정을 어느 정도로 말할까요?'
    scale:
    - This can't be a reaction to a drug.
    - I'm worried this could be anaphylaxis.
    - This is anaphylaxis, without any doubt.
    answerAt: 1
    why: 가능성은 분명히 올려야 하지만 진단을 못 박는 것은 간호사의 몫이 아니에요. 'I'm worried this could be'는 급함과 여지를 함께 전해요.
    example: I'm worried this could be anaphylaxis.
    exKo: 아나필락시스일까 봐 걱정돼요.

### 뉘앙스 6·1 context — B와 같음
지금:
    kind: context
    words:
    - w-anaphylaxis
    word: anaphylaxis
    ko: 아나필락시스
    scenes:
    - who: 마취간호사에게
      icon: speech
      en: I'm worried about anaphylaxis — her pressure is falling.
      ok: true
    - who: 수술 기록
      icon: board
      en: Possible anaphylaxis; time of first change recorded.
      ok: true
    - who: 보호자에게
      icon: me
      en: We're treating this as anaphylaxis until proven otherwise.
      ok: false
      fix: We think she may be having a serious allergic reaction, and the team is with her.
    why: '''until proven otherwise''는 의료진의 판단 방식이에요. 보호자에게는 심한 알레르기 반응이라고 풀어 말해요.'

### 뉘앙스 6·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-heartrate
    - w-climb
    who: 마취간호사에게 · 순환 변화를 보고
    icon: speech
    before:
    - 'Her heart rate is '
    - up a little
    - .
    options:
    - up a little
    - just from stress
    - climbing fast
    answer: climbing fast
    notes:
      up a little: 실제보다 가볍게 들려 대응이 늦어질 수 있어요.
      just from stress: 원인을 단정해 다른 가능성을 닫아요.
      climbing fast: 방향과 속도가 바로 전해져요.
    why: 위급할수록 방향(오르는지 내리는지)과 빠르기를 정확히 말해요.
    ko: 심박수가 빠르게 오르고 있어요.

### order 6 — B와 같음
지금:
  ko 수치를 묻는 말에 답하기 · why 묻는 수치부터 말하고, 그 수치를 근거로 도움을 부른 뒤, 지시를 받아 복창하며 움직여요.
  - Seventy systolic and falling, and her pulse is up to 130. | 수축기 70이고 내려가는 중이에요. 맥박은 130까지 올랐어요. | 수치
  - With numbers like that, I'm calling for an extra nurse now. | 그런 수치라 지금 간호사를 한 명 더 부를게요. | 호출
  - Help's on the way, so tell me what you need opened. | 도움이 오고 있으니 열 것을 말씀해 주세요. | 지시
  - Fluids wide open, copy — I'm opening that line now. | 수액 전개방, 알겠어요. 지금 그 라인을 열어요. | 복창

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

## 14. 이상성 반응 감시 — seed 바뀜, 전부 실음
- persona: Karen Diaz (신규 회복실간호사) · mood neutral · 환자가 좋아져 마음을 놓음 · 다음 단계로 가도 되는지 묻는다 · role colleague
- tagline: She looks great now — can I start her discharge paperwork?
- brief: 회복 후 이상성(biphasic) 반응을 감시하세요.
- goals: ['이상성 반응 가능성을 인지한다', '충분한 감시 시간을 확보한다']
- keyPhrases: ['A second wave can hit hours later.', "Keep her monitored and don't rush the discharge.", 'Have epi and fluids stay at the bedside.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, persona.mood, tagline
  - 옛 persona: PACU 간호사 · worried · 재발을 경계함 · 주의사항을 강조한다
  - 옛 tagline: She looks better now, but let's watch closely for a biphasic rebound.

### 14.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: A second wave can hit hours later.
  ko: 반응이 몇 시간 뒤에 다시 올 수 있어요.
  chunks: A second wave / can hit / hours later / .
  goal: 1 · tag: 재발 경고 · icon: bell
  why: can hit으로 반드시는 아니지만 대비해야 한다는 뜻을 전해요.
  distractorsKo: ['지금은 약 덕분에 좋아 보일 수 있어요.', '처음 반응이 심할수록 더 오래 지켜봐요.']
  blank: wave ← ['bandage', 'shift', 'visitor', 'wave']
  decoy: A second mattress
    decoy@0: A second mattress can hit hours later.
    decoy@1: A second wave A second mattress hours later.
    decoy@2: A second wave can hit A second mattress.

### 14.1 (keyPhrase) — B와 다른 필드: why
지금:
  en: Keep her monitored and don't rush the discharge.
  ko: 계속 감시하고 퇴실을 서두르지 마세요.
  chunks: Keep her monitored / and don't rush / the discharge / .
  goal: 2 · tag: 퇴실 신중 · icon: lock
  why: don't rush를 붙여 좋아 보여도 서둘러 보내지 말자고 해요. 얼마나 볼지는 병원 기준과 마취과 지시를 따라요.
  distractorsKo: ['감시 중에는 침상 난간을 올리세요.', '계속 감시한 값은 시간순으로 남기세요.']
  blank: discharge ← ['curtains', 'cleaning', 'discharge', 'dressing']
  decoy: the cleaning
    decoy@0: the cleaning and don't rush the discharge.
    decoy@1: Keep her monitored the cleaning the discharge.
    decoy@2: Keep her monitored and don't rush the cleaning.
검토 B가 본 옛 값:
  en: Keep her monitored and don't rush the discharge.
  ko: 계속 감시하고 퇴실을 서두르지 마세요.
  chunks: Keep her monitored / and don't rush / the discharge / .
  goal: 2 · tag: 퇴실 신중 · icon: lock
  why: don't rush를 뒤에 붙여 좋아 보여도 서둘러 보내지 말자고 해요.
  distractorsKo: ['감시 중에는 침상 난간을 올리세요.', '계속 감시한 값은 시간순으로 남기세요.']
  blank: discharge ← ['curtains', 'cleaning', 'discharge', 'dressing']
  decoy: the cleaning

### 14.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Have epi and fluids stay at the bedside.
  ko: 에피와 수액을 침상 곁에 계속 두세요.
  chunks: Have / epi and fluids / stay / at the bedside / .
  goal: 2 · tag: 곁에 두기 · icon: pushpin
  why: at the bedside로 어디에 둘지까지 말해 찾는 시간을 없애요.
  distractorsKo: ['곁에 둔 수액의 유효 기간을 보세요.', '곁에 두는 에피 농도를 읽으세요.']
  blank: fluids ← ['linens', 'slippers', 'fluids', 'forms']
  decoy: in silence
    decoy@0: in silence epi and fluids stay at the bedside.
    decoy@1: Have in silence stay at the bedside.
    decoy@2: Have epi and fluids in silence at the bedside.
    decoy@3: Have epi and fluids stay in silence.
검토 B가 본 옛 값:
  en: Have epi and fluids stay at the bedside.
  ko: 에피와 수액을 침상 곁에 계속 두세요.
  chunks: Have epi / and fluids stay / at the bedside / .
  goal: 2 · tag: 곁에 두기 · icon: pushpin
  why: at the bedside로 어디에 둘지까지 말해 찾는 시간을 없애요.
  distractorsKo: ['곁에 둔 수액의 유효 기간을 보세요.', '곁에 두는 에피 농도를 읽으세요.']
  blank: fluids ← ['linens', 'slippers', 'fluids', 'forms']
  decoy: in silence

### 14.3 — B와 다른 필드: 없음
지금:
  en: Biphasic reactions can happen even after she looks fine.
  ko: 이상성(두 단계) 반응은 좋아 보인 뒤에도 일어날 수 있어요.
  chunks: Biphasic reactions / can happen / even after / she looks fine / .
  goal: 1 · tag: 호전 뒤 주의 · icon: faceWorried
  why: even after she looks fine으로 겉모습만 보고 안심하지 말자고 해요.
  distractorsKo: ['이상성(두 단계) 반응은 첫 반응과 다른 모습일 수도 있어요.', '아직도 목이 조이는 느낌이 조금 남아 있을 수 있어요.']
  blank: Biphasic ← ['Dental', 'Biphasic', 'Motion', 'Sunburn']
  decoy: Biopsy results
    decoy@0: Biopsy results can happen even after she looks fine.
    decoy@1: Biphasic reactions Biopsy results even after she looks fine.
    decoy@2: Biphasic reactions can happen Biopsy results she looks fine.
    decoy@3: Biphasic reactions can happen even after Biopsy results.

### 14.4 — B와 다른 필드: why
지금:
  en: Let's keep monitoring her for several more hours.
  ko: 몇 시간 더 계속 감시합시다.
  chunks: Let's keep monitoring her / for several / more hours / .
  goal: 2 · tag: 감시 연장 · icon: monitor
  why: several more hours로 지금까지에 더해 이어 가자는 뜻을 분명히 해요. 언제까지일지는 병원 기준과 마취과 지시를 따라요.
  distractorsKo: ['감시용 알람을 켭시다.', '감시할 간격을 정합시다.']
  blank: monitoring ← ['monitoring', 'weighing', 'bathing', 'feeding']
  decoy: Let's keep shaving her
    decoy@0: Let's keep shaving her for several more hours.
    decoy@1: Let's keep monitoring her Let's keep shaving her more hours.
    decoy@2: Let's keep monitoring her for several Let's keep shaving her.
검토 B가 본 옛 값:
  en: Let's keep monitoring her for several more hours.
  ko: 몇 시간 더 계속 감시합시다.
  chunks: Let's keep monitoring her / for several / more hours / .
  goal: 2 · tag: 감시 연장 · icon: monitor
  why: several more hours로 지금까지에 더해 이어 가자는 뜻을 분명히 해요.
  distractorsKo: ['감시용 알람을 켭시다.', '감시할 간격을 정합시다.']
  blank: monitoring ← ['monitoring', 'weighing', 'bathing', 'feeding']
  decoy: Let's keep shaving her

### 뉘앙스 14·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-reaction
    cue: '순회간호사 → 신규 회복실간호사: 환자는 지금 좋아 보여요. 수술실에서 있었던 일을 얼마나 구체적으로 넘길까요?'
    scale:
    - Something went on in there.
    - She had some kind of reaction.
    - She had anaphylaxis; here are the times.
    answerAt: 2
    why: 지금 좋아 보여도 증상이 다시 올 수 있어요. 사건의 이름과 시각을 넘겨야 받는 쪽이 언제까지 무엇을 볼지 정할 수 있어요.
    example: She had anaphylaxis; here are the times.
    exKo: 아나필락시스가 있었어요. 시각을 알려 드릴게요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-reaction
    cue: '순회간호사 → PACU 간호사: 환자는 지금 좋아 보여요. 수술실에서 있었던 일을 얼마나 구체적으로 넘길까요?'
    scale:
    - Something went on in there.
    - She had some kind of reaction.
    - She had anaphylaxis; here are the times.
    answerAt: 2
    why: 지금 좋아 보여도 증상이 다시 올 수 있어요. 사건의 이름과 시각을 넘겨야 받는 쪽이 언제까지 무엇을 볼지 정할 수 있어요.
    example: She had anaphylaxis; here are the times.
    exKo: 아나필락시스가 있었어요. 시각을 알려 드릴게요.

### 뉘앙스 14·1 context — B와 다름
지금:
    kind: context
    words:
    - w-biphasic
    word: biphasic
    ko: 이상성의
    scenes:
    - who: 신규 회복실간호사에게
      icon: speech
      en: I'm flagging a biphasic risk in my handoff.
      ok: true
    - who: 보호자에게
      icon: me
      en: She's under observation for a biphasic reaction.
      ok: false
      fix: Symptoms can come back later, so we're keeping a close eye on her.
    - who: 인계 기록
      icon: board
      en: Monitoring continued due to biphasic risk.
      ok: true
    why: biphasic은 보호자에게 뜻이 전해지지 않아요. 증상이 나중에 다시 올 수 있다고 풀어요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-biphasic
    word: biphasic
    ko: 이상성의
    scenes:
    - who: PACU 간호사에게
      icon: speech
      en: I'm flagging a biphasic risk in my handoff.
      ok: true
    - who: 보호자에게
      icon: me
      en: She's under observation for a biphasic reaction.
      ok: false
      fix: Symptoms can come back later, so we're keeping a close eye on her.
    - who: 인계 기록
      icon: board
      en: Monitoring continued due to biphasic risk.
      ok: true
    why: biphasic은 보호자에게 뜻이 전해지지 않아요. 증상이 나중에 다시 올 수 있다고 풀어요.

### 뉘앙스 14·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-discharge
    who: 신규 회복실간호사에게 · 퇴실 시점
    icon: speech
    before:
    - 'Discharge waits until '
    - she feels like leaving
    - .
    options:
    - she feels like leaving
    - anesthesia clears her
    - the paperwork is done
    answer: anesthesia clears her
    notes:
      she feels like leaving: 지금 괜찮은 느낌만으로는 다시 올 수 있는 반응을 막지 못해요.
      anesthesia clears her: 누가 정하는지가 분명해서 신규 간호사가 혼자 앞서가지 않아요.
      the paperwork is done: 서류가 끝난 것과 환자가 안전한 것은 달라요.
    why: 좋아 보여도 퇴실 시점은 환자의 느낌이나 서류가 아니라 병원 기준과 마취과 지시로 정해요.
    ko: 마취과가 괜찮다고 해야 퇴실할 수 있어요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-reaction
    who: PACU 간호사에게 · 수술실 일 인계
    icon: speech
    before:
    - 'She '
    - had a reaction
    - ' in the OR, so this needs follow-up.'
    options:
    - had a reaction
    - had anaphylaxis
    - felt unwell
    answer: had anaphylaxis
    notes:
      had a reaction: 어떤 반응이었는지, 얼마나 심했는지 알 수 없어요.
      had anaphylaxis: 사건의 이름을 그대로 넘겨 받는 쪽이 무엇을 볼지 알 수 있어요.
      felt unwell: 가벼운 불편처럼 들려 감시가 느슨해져요.
    why: 인계에서는 사건의 이름을 그대로 넘겨요.
    ko: 수술실에서 아나필락시스가 있었으니 이어서 봐야 해요.

### order 14 — B와 같음
지금:
  ko 재발 살피는 회복실 순서 · why 좋아 보여도 퇴실 준비로 넘어가지 않고 감시부터 이어 둬요. 알릴 증상을 환자에게 말해 두고, 퇴실 시점은 병원 기준과 마취과 지시를 따라요.
  - Not yet — keep her on the monitor, because it can come back. | 아직이요, 반응이 다시 올 수 있으니 모니터를 계속 달아 두세요. | 유지
  - While she's on it, tell her which symptoms to report. | 달아 둔 동안 알려야 할 증상을 환자에게 말해 주세요. | 교육
  - Those include itching, tight breathing, or feeling faint again. | 가려움, 숨 답답함, 다시 어지러움 같은 거예요. | 증상
  - If she mentions any of those three, call anesthesia right away. | 그 셋 중 하나라도 말하면 바로 마취과에 연락하세요. | 연락

## 15. 아나필락시스 쇼크 — seed 바뀜, 전부 실음
- persona: Steven Marsh (동료 간호사) · mood worried · 침착하게 손을 보탬 · 상황을 짧게 묻고 바로 움직인다 · role colleague
- tagline: I'm here for your break — what's going on in here?
- brief: 아나필락시스 쇼크 상황에 즉시 대응하세요.
- goals: ['마취과가 선언한 아나필락시스 쇼크를 동료에게 알리고 알고리즘을 시작하게 한다', '원인 중단과 산소·응급약을 동시에 진행한다']
- keyPhrases: ["Anesthesia says it's anaphylactic shock — get the epi drawn.", 'Stop all triggers while anesthesia goes to 100 percent oxygen.', 'Call for help and start the algorithm.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, persona.mood, tagline, goals, keyPhrases
  - 옛 persona: 마취과 의사 · panic · 위기에서 지휘함 · 짧고 강하게 지시한다
  - 옛 tagline: She's in anaphylactic shock, call it, we're running the algorithm now.
  - 옛 goals: ['아나필락시스 쇼크를 선언하고 알고리즘을 시작한다', '원인 중단과 산소·응급약을 동시에 진행한다']
  - 옛 keyPhrases: ['This is anaphylactic shock, get the epi drawn.', 'Stop all triggers and go 100 percent oxygen.', 'Call for help and start the algorithm.']

### 15.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Anesthesia says it's anaphylactic shock — get the epi drawn.
  ko: 마취과에서 아나필락시스 쇼크라고 해요. 에피를 뽑아 두세요.
  chunks: Anesthesia says / it's anaphylactic shock / — get / the epi drawn / .
  goal: 1 · tag: 쇼크 전달 · icon: siren
  why: Anesthesia says로 쇼크라는 판단이 마취과에서 나왔다고 밝혀요. get the epi drawn은 짧아서 할 일이 바로 들리고, 언제 얼마나 넣을지는 마취과가 정해요.
  distractorsKo: ['마취과에서 아나필락시스 쇼크라고 해요. 뽑은 용량을 되읽으세요.', '마취과가 쇼크라고 해요. 들어간 에피를 하나씩 세어 두세요.']
  blank: shock ← ['label', 'carpet', 'survey', 'shock']
  decoy: it's an allergy poster
    decoy@0: it's an allergy poster it's anaphylactic shock — get the epi drawn.
    decoy@1: Anesthesia says it's an allergy poster — get the epi drawn.
    decoy@2: Anesthesia says it's anaphylactic shock it's an allergy poster the epi drawn.
    decoy@3: Anesthesia says it's anaphylactic shock — get it's an allergy poster.
검토 B가 본 옛 값:
  en: This is anaphylactic shock, get the epi drawn.
  ko: 이건 아나필락시스 쇼크예요, 에피를 뽑아 두세요.
  chunks: This is / anaphylactic shock / , get the epi drawn / .
  goal: 1 · tag: 쇼크 선언 · icon: siren
  why: 진단명을 먼저 분명히 말하면 방 안의 모두가 같은 상황으로 움직여요.
  distractorsKo: ['에피를 뽑는 주사기와 라벨을 꺼내 두세요.', '뽑아 둔 에피에는 이름과 농도를 표시해 두세요.']
  blank: shock ← ['label', 'poster', 'survey', 'shock']
  decoy: an allergy poster

### 15.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: Stop all triggers while anesthesia goes to 100 percent oxygen.
  ko: 마취과가 100퍼센트 산소로 올리는 동안 유발 요인을 모두 중단하세요.
  chunks: Stop / all triggers / while anesthesia goes / to 100 percent oxygen / .
  goal: 2 · tag: 유발 중단 · icon: cross
  why: while로 두 일이 동시에 간다고 말해요. 산소는 마취과가 올리고, 유발 요인을 끊는 일은 이쪽이 맡아요.
  distractorsKo: ['마취과가 100퍼센트 산소로 올리는 동안 중단한 약의 이름을 부르세요.', '유발 요인을 모두 중단했다고 마취과에 또렷한 소리로 알리세요.']
  blank: oxygen ← ['cotton', 'silk', 'wool', 'oxygen']
  decoy: to 100 percent cotton
    decoy@0: to 100 percent cotton all triggers while anesthesia goes to 100 percent oxygen.
    decoy@1: Stop to 100 percent cotton while anesthesia goes to 100 percent oxygen.
    decoy@2: Stop all triggers to 100 percent cotton to 100 percent oxygen.
    decoy@3: Stop all triggers while anesthesia goes to 100 percent cotton.
검토 B가 본 옛 값:
  en: Stop all triggers and go 100 percent oxygen.
  ko: 모든 유발 요인을 중단하고 100퍼센트 산소로 가세요.
  chunks: Stop all triggers / and go / 100 percent oxygen / .
  goal: 2 · tag: 유발 중단 · icon: cross
  why: Stop을 앞에 두어 원인을 끊는 일과 산소를 한 흐름으로 말해요.
  distractorsKo: ['중단하기 쉽도록 달린 주입을 하나씩 손으로 따라가세요.', '산소로 가면서 회로에 빠진 데가 없는지 살펴 주세요.']
  blank: oxygen ← ['cotton', 'silk', 'wool', 'oxygen']
  decoy: 100 percent cotton

### 15.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Call for help and start the algorithm.
  ko: 도움을 요청하고 알고리즘을 시작하세요.
  chunks: Call for help / and start / the algorithm / .
  goal: 1 · tag: 지원 요청 · icon: pager
  why: Call for help를 맨 앞에 두어 사람부터 부르게 해요. 도움은 쇼크라는 말을 들은 순간 부르고, 알고리즘은 마취과의 지휘에 맞춰 따라가요.
  distractorsKo: ['지침 카드를 도착한 사람에게 건네세요.', '도우러 온 사람에게 지금 상황을 말하세요.']
  blank: algorithm ← ['inventory', 'lecture', 'algorithm', 'brochure']
  decoy: the slideshow
    decoy@0: the slideshow and start the algorithm.
    decoy@1: Call for help the slideshow the algorithm.
    decoy@2: Call for help and start the slideshow.

### 15.3 — B와 다른 필드: 없음
지금:
  en: Everyone needs to move fast right now.
  ko: 모두 지금 빠르게 움직여야 해요.
  chunks: Everyone needs / to move fast / right now / .
  goal: 2 · tag: 속도 요청 · icon: run
  why: Everyone과 right now로 누가 언제인지를 한꺼번에 말해요.
  distractorsKo: ['모두 지금 서로의 역할을 알아야 해요.', '약은 한 사람이 적어야 해요.']
  blank: Everyone ← ['Furniture', 'Everyone', 'Paperwork', 'Linen']
  decoy: to park fast
    decoy@0: to park fast to move fast right now.
    decoy@1: Everyone needs to park fast right now.
    decoy@2: Everyone needs to move fast to park fast.

### 15.4 — B와 다른 필드: 없음
지금:
  en: Let's follow the shock algorithm step by step.
  ko: 쇼크 알고리즘을 단계별로 따라갑시다.
  chunks: Let's follow / the shock algorithm / step by step / .
  goal: 1 · tag: 단계 준수 · icon: board
  why: step by step은 빠르게 하되 건너뛰지 말자는 뜻이에요.
  distractorsKo: ['끝낸 단계는 서로 바로 알립시다.', '단계가 빠지면 누구든 바로 말합시다.']
  blank: follow ← ['follow', 'paint', 'mail', 'frame']
  decoy: in pencil
    decoy@0: in pencil the shock algorithm step by step.
    decoy@1: Let's follow in pencil step by step.
    decoy@2: Let's follow the shock algorithm in pencil.

### 뉘앙스 15·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-help
    - w-call
    cue: '순회간호사 → 방 밖 동료: 아나필락시스 쇼크가 선언됐고 손이 더 필요해요. 얼마나 급하게 부를까요?'
    scale:
    - Someone might want to stop by here.
    - I need more help in here right now!
    - Every single person in the building, come!
    answerAt: 1
    why: 누가 무엇이 필요한지 짧고 크게 말해야 사람이 와요. 지나치게 약하거나 과장된 말은 둘 다 움직임을 흐려요.
    example: I need more help in here right now!
    exKo: 지금 여기 도움이 더 필요해요!
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-help
    - w-call
    cue: '순회간호사 → 방 밖 동료: 아나필락시스 쇼크가 선언됐고 손이 더 필요해요.'
    scale:
    - Someone might want to stop by here.
    - I need more help in here right now!
    - Every single person in the building, come!
    answerAt: 1
    why: 누가 무엇이 필요한지 짧고 크게 말해야 사람이 와요. 지나치게 약하거나 과장된 말은 둘 다 움직임을 흐려요.
    example: I need more help in here right now!
    exKo: 지금 여기 도움이 더 필요해요!

### 뉘앙스 15·1 context — B와 다름
지금:
    kind: context
    words:
    - w-algorithm
    word: algorithm
    ko: 알고리즘
    scenes:
    - who: 팀에게
      icon: speech
      en: The anaphylaxis algorithm is up on the screen.
      ok: true
    - who: 수술 기록
      icon: board
      en: Anaphylaxis algorithm started; time recorded.
      ok: true
    - who: 동료 간호사에게
      icon: handshake2
      en: Grab the algorithm card, the step-by-step chart that tells us what comes next.
      ok: false
      fix: Grab the algorithm card!
    why: 동료는 algorithm이 무엇인지 알아요. 위기 중에 뜻을 풀어 말하면 요청이 묻혀요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-algorithm
    word: algorithm
    ko: 알고리즘
    scenes:
    - who: 팀에게
      icon: speech
      en: The anaphylaxis algorithm is up on the screen.
      ok: true
    - who: 수술 기록
      icon: board
      en: Anaphylaxis algorithm started; time recorded.
      ok: true
    - who: 쇼크 대응 중 동료 간호사에게
      icon: handshake2
      en: Grab the algorithm card, the step-by-step chart that tells us what comes next.
      ok: false
      fix: Grab the algorithm card!
    why: 동료는 algorithm이 무엇인지 알아요. 위기 중에 뜻을 풀어 말하면 요청이 묻혀요.

### 뉘앙스 15·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-help
    - w-call
    who: 동료에게 · 호출 맡기기
    icon: speech
    before:
    - ''
    - Somebody
    - ', call for more help, please!'
    options:
    - Somebody
    - Steven
    - Anybody
    answer: Steven
    notes:
      Somebody: 서로 다른 사람이 하겠거니 하고 빠질 수 있어요.
      Steven: 이름을 불러 맡기면 그 사람이 자기 일로 받아요.
      Anybody: 누구에게 하는 말인지 없어요.
    why: 위기에는 한 사람을 지목해 맡겨야 일이 빠지지 않아요.
    ko: Steven 선생님, 도움을 더 불러 주세요!
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-help
    - w-call
    who: 동료에게 · 호출 맡기기
    icon: speech
    before:
    - ''
    - Somebody
    - ', call for more help, please!'
    options:
    - Somebody
    - Jenny
    - Anybody
    answer: Jenny
    notes:
      Somebody: 서로 다른 사람이 하겠거니 하고 빠질 수 있어요.
      Jenny: 이름을 불러 맡기면 그 사람이 자기 일로 받아요.
      Anybody: 누구에게 하는 말인지 없어요.
    why: 위기에는 한 사람을 지목해 맡겨야 일이 빠지지 않아요.
    ko: Jenny 선생님, 도움을 더 불러 주세요!

### order 15 — B와 같음
지금:
  ko 쇼크를 알리고 움직이기 · why 사람을 부르는 일이 맨 먼저예요. 도움을 기다리지 않고 카트와 에피를 마취과에 잇고, 들어가는 동안 다음 단계를 읽어요.
  - Anesthesia says it's anaphylactic shock — please call for help right now. | 마취과가 아나필락시스 쇼크래요. 지금 도움을 불러 주세요. | 호출
  - With help on the way, bring the code cart to anesthesia. | 도움이 오는 동안 응급 카트를 마취과 쪽으로 가져와 주세요. | 준비
  - Cart's here, so hand anesthesia the epi they're asking for. | 카트가 왔으니 마취과가 찾는 에피를 건네주세요. | 전달
  - While they give it, read us the next step on the algorithm. | 넣는 동안 알고리즘의 다음 단계를 읽어 주세요. | 진행

## 16. epinephrine 투여 — seed 바뀜, 전부 실음
- persona: Angela Ford (마취간호사) · mood anxious · 정확성을 지킴 · 투여할 때마다 짧게 알린다 · role colleague
- tagline: I've got the epi, and I need someone to keep track for me.
- brief: epinephrine 투여를 복창하고 기록하며, 반복 투여 여부를 확인하세요.
- goals: ['투여 용량과 시각을 복창하고 기록한다', '반응이 없으면 반복 투여할지 묻는다']
- keyPhrases: ["Tell me when you push epi, and I'll note the dose and time.", "Do you want to repeat it every few minutes if she doesn't respond?", "I'll read the dose back so we're closed-loop."]
- 바뀐 seed 필드: tagline, persona.speakingStyle, brief, goals, skills, keyPhrases
  - 옛 persona: 마취간호사 · anxious · 정확성을 지킴 · 용량을 복창한다
  - 옛 tagline: Give epinephrine now and let's titrate to her response.
  - 옛 brief: epinephrine를 투여하고 반응에 맞춰 조정하세요.
  - 옛 goals: ['epinephrine를 정확한 용량과 경로로 투여한다', '반응에 따라 반복 투여를 조정한다']
  - 옛 keyPhrases: ['Push epi and note the dose and time.', "Repeat every few minutes if she doesn't respond.", "Read the dose back so we're closed-loop."]

### 16.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: Tell me when you push epi, and I'll note the dose and time.
  ko: 에피를 넣을 때 말해 주세요. 용량과 시각을 기록할게요.
  chunks: Tell me / when you push epi / , and I'll note / the dose and time / .
  goal: 1 · tag: 투여·기록 · icon: pill
  why: Tell me when으로 넣는 순간을 알려 달라고 하고, I'll note로 적는 일은 내가 맡아요. 넣는 사람과 적는 사람을 나누면 기록이 빠질 일이 줄어요.
  distractorsKo: ['에피를 넣을 때 말해 주세요. 모두에게 다시 전할게요.', '용량과 시각은 적었어요. 맥박 변화를 이어서 부를게요.']
  blank: dose ← ['dose', 'gown', 'bed', 'chair']
  decoy: the chair and time
    decoy@0: the chair and time when you push epi, and I'll note the dose and time.
    decoy@1: Tell me the chair and time, and I'll note the dose and time.
    decoy@2: Tell me when you push epi the chair and time the dose and time.
    decoy@3: Tell me when you push epi, and I'll note the chair and time.
검토 B가 본 옛 값:
  en: Push epi and note the dose and time.
  ko: 에피를 급속 투여하고 용량과 시각을 기록하세요.
  chunks: Push epi / and note / the dose and time / .
  goal: 1 · tag: 투여·기록 · icon: pill
  why: note the dose and time은 용량과 시각을 남긴다는 뜻의 굳은 표현이에요.
  distractorsKo: ['급속 투여하는 에피의 라벨을 소리 내어 읽으세요.', '투여한 에피의 빈 주사기는 따로 모으세요.']
  blank: dose ← ['dose', 'gown', 'bed', 'chair']
  decoy: the ward and time

### 16.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: Do you want to repeat it every few minutes if she doesn't respond?
  ko: 반응이 없으면 몇 분마다 반복하는 걸로 할까요?
  chunks: Do you want / to repeat it / every few minutes / if she doesn't respond / ?
  goal: 2 · tag: 반복 질문 · icon: redo
  why: if she doesn't respond로 반응이 없을 때라는 조건을 붙이고, Do you want…?로 반복할지는 에피를 넣는 사람에게 물어요.
  distractorsKo: ['반응이 없어 반복한다고 크게 말할까요?', '몇 번 반복했는지 제가 함께 세어 볼까요?']
  blank: respond ← ['sneeze', 'smile', 'snore', 'respond']
  decoy: if the printer jams
    decoy@0: if the printer jams to repeat it every few minutes if she doesn't respond?
    decoy@1: Do you want if the printer jams every few minutes if she doesn't respond?
    decoy@2: Do you want to repeat it if the printer jams if she doesn't respond?
    decoy@3: Do you want to repeat it every few minutes if the printer jams?
검토 B가 본 옛 값:
  en: Repeat every few minutes if she doesn't respond.
  ko: 반응이 없으면 몇 분마다 반복하세요.
  chunks: Repeat every few minutes / if she / doesn't respond / .
  goal: 2 · tag: 반복 조건 · icon: redo
  why: if she doesn't respond는 반응이 없는 경우라는 조건을 나타내요.
  distractorsKo: ['반복에 쓰는 다음 주사기를 챙기세요.', '반복한 때마다 들어간 시각을 부르세요.']
  blank: respond ← ['sneeze', 'smile', 'snore', 'respond']
  decoy: if the printer

### 16.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, goal, why, decoy, distractorsKo, blank
지금:
  en: I'll read the dose back so we're closed-loop.
  ko: 폐쇄루프가 되도록 제가 용량을 되읽을게요.
  chunks: I'll read / the dose back / so we're closed-loop / .
  goal: 1 · tag: 복창 확인 · icon: speech
  why: read back은 들은 말을 그대로 되말해 맞춰 보는 일이에요. 되읽은 용량에 맞다는 답까지 들어야 closed-loop가 돼요.
  distractorsKo: ['제가 되읽는 사이 주변을 조용히 시킬게요.', '폐쇄루프가 되도록 제 목소리를 키울게요.']
  blank: back ← ['sideways', 'upstairs', 'back', 'east']
  decoy: so we're double-gloved
    decoy@0: so we're double-gloved the dose back so we're closed-loop.
    decoy@1: I'll read so we're double-gloved so we're closed-loop.
    decoy@2: I'll read the dose back so we're double-gloved.
검토 B가 본 옛 값:
  en: Read the dose back so we're closed-loop.
  ko: 폐쇄루프가 되도록 용량을 되짚어 읽으세요.
  chunks: Read the dose back / so we're / closed-loop / .
  goal: 2 · tag: 복창 확인 · icon: speech
  why: closed-loop는 말한 것을 되짚어 맞다는 답까지 받는 방식을 가리켜요.
  distractorsKo: ['읽을 약 이름표를 손으로 꼭 짚으세요.', '되짚어 읽은 용량은 종이에도 옮겨 적으세요.']
  blank: back ← ['aside', 'ahead', 'back', 'alone']
  decoy: double-gloved

### 16.3 — B와 다른 필드: 없음
지금:
  en: She's still reacting after that last dose.
  ko: 방금 용량이 들어간 뒤에도 아직 반응 중이에요.
  chunks: She's still / reacting / after that last dose / .
  goal: 2 · tag: 반응 지속 · icon: bell
  why: 본 것을 그대로 알려 다음 용량을 정할 근거를 줘요. 더 줄지는 투여하는 마취과가 정해요.
  distractorsKo: ['방금 용량이 들어간 주사기는 따로 뒀어요.', '혈압이 방금 잰 값보다 또 떨어졌어요.']
  blank: reacting ← ['laminated', 'reacting', 'polished', 'embroidered']
  decoy: near the lamp
    decoy@0: near the lamp reacting after that last dose.
    decoy@1: She's still near the lamp after that last dose.
    decoy@2: She's still reacting near the lamp.

### 16.4 — B와 다른 필드: 없음
지금:
  en: I'll confirm the route with you before every dose.
  ko: 투여할 때마다 경로를 함께 확인할게요.
  chunks: I'll confirm / the route / with you / before every dose / .
  goal: 1 · tag: 경로 확인 · icon: check
  why: with you로 혼자 보는 확인이 아니라 함께 맞추는 확인이라고 말해요. before every dose는 처음만이 아니라 매번이라는 뜻이에요.
  distractorsKo: ['확인한 경로는 투여 기록에 남길게요.', '투여할 때마다 남은 수량을 세어 둘게요.']
  blank: route ← ['ribbon', 'route', 'poster', 'carpet']
  decoy: the weather
    decoy@0: the weather the route with you before every dose.
    decoy@1: I'll confirm the weather with you before every dose.
    decoy@2: I'll confirm the route the weather before every dose.
    decoy@3: I'll confirm the route with you the weather.

### 뉘앙스 16·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-epi
    - w-note
    cue: '순회간호사 → 마취간호사: 마지막 에피가 언제 들어갔는지 물어요. 기록을 맡은 사람으로서 어떻게 답할까요?'
    scale:
    - It was a little while ago.
    - I think it was just now.
    - It's on the record — reading it now.
    answerAt: 2
    why: 반복 투여를 따지는 시각은 기억이나 짐작이 아니라 기록에서 읽어 줘요.
    example: It's on the record — reading it now.
    exKo: 기록에 있어요. 지금 읽어 드릴게요.

### 뉘앙스 16·1 context — B와 다름
지금:
    kind: context
    words:
    - w-closedloop
    word: closed-loop
    ko: 폐쇄루프의
    scenes:
    - who: 마취간호사에게
      icon: speech
      en: Let's be closed-loop, which means I say your order back and you confirm it.
      ok: false
      fix: 'Closed-loop: say the dose and I''ll repeat it.'
    - who: 팀에게
      icon: pushpin
      en: Let's keep it closed-loop today.
      ok: true
    - who: 신규 간호사에게
      icon: handshake2
      en: Closed-loop means you repeat the order back.
      ok: true
    why: 뜻풀이는 신규 교육에는 맞지만, 투여 순간 함께 일하는 사람에게는 되말할 내용만 짧게 말해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-closedloop
    word: closed-loop
    ko: 폐쇄루프의
    scenes:
    - who: 투여 순간 마취간호사에게
      icon: speech
      en: Let's be closed-loop, which means I say your order back and you confirm it.
      ok: false
      fix: 'Closed-loop: I heard epi.'
    - who: 시작 전 팀에게
      icon: pushpin
      en: Let's keep it closed-loop today.
      ok: true
    - who: 신규 간호사 교육
      icon: handshake2
      en: Closed-loop means you repeat the order back.
      ok: true
    why: 뜻풀이는 신규 교육에는 맞지만, 투여 순간 함께 일하는 사람에게는 되말할 내용만 짧게 말해요.

### 뉘앙스 16·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-epi
    who: 에피가 들어갔다는 말을 받아 · 기록 담당
    icon: speech
    before:
    - ''
    - Okay, sure.
    - ''
    options:
    - Okay, sure.
    - I think something just went in.
    - Copy, epi is in — I'm timing it.
    answer: Copy, epi is in — I'm timing it.
    notes:
      Okay, sure.: 무엇을 들었는지 확인되지 않아요.
      I think something just went in.: 무엇이 들어갔는지 모른다는 말이라 바로 되물어 확인해야 해요.
      Copy, epi is in — I'm timing it.: 들은 내용과 내가 할 일을 함께 되말해요.
    why: 들은 약 이름을 되말하고 시각을 잡아야 틀린 점이 바로 드러나요.
    ko: 알겠어요, 에피 들어갔고 시각 재고 있어요.

### order 16 — B와 같음
지금:
  ko 에피 지시를 복창하기 · why 기록을 맡겠다고 답하며 용량을 묻고, 되읽어 맞춘 뒤, 들어간 시각을 적고, 그 뒤의 혈압을 알려요.
  - I'll keep track — tell me the dose before you push it. | 제가 기록할게요. 넣기 전에 용량을 말씀해 주세요. | 응답
  - Copy, reading that dose back — it matches your syringe label. | 알겠어요. 그 용량을 되읽을게요. 주사기 라벨과 맞아요. | 복창
  - It's in, so I'm marking the time on the record. | 들어갔으니 기록지에 시각을 적을게요. | 기록
  - Since that mark, her pressure hasn't come up yet. | 그 시각 이후로 혈압이 아직 안 올라왔어요. | 반응

## 17. 순환 허탈 CPR 준비 — seed 바뀜, 전부 실음
- persona: Brian Kelly (동료 간호사) · mood panic · 행동이 빠름 · 맡을 일을 묻는다 · role colleague
- tagline: The code cart's here — where do you want me?
- brief: 순환 허탈에 대비해 CPR을 준비하세요.
- goals: ['순환 허탈에 대비해 CPR을 준비한다', '역할을 분담해 즉시 시작할 수 있게 한다']
- keyPhrases: ['Pulse is fading, prep for compressions.', 'Get the defibrillator pads on now.', "Let's assign roles — anesthesia owns the airway."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, keyPhrases
  - 옛 persona: 마취과 의사 · panic · 결단이 빠름 · 역할을 지정한다
  - 옛 tagline: She's losing her pulse, get the code cart and be ready to start compressions.
  - 옛 keyPhrases: ['Pulse is fading, prep for compressions.', 'Get the defibrillator pads on now.', 'Assign roles, someone owns the airway.']

### 17.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Pulse is fading, prep for compressions.
  ko: 맥박이 약해지고 있어요, 흉부 압박을 준비하세요.
  chunks: Pulse / is fading / , prep for compressions / .
  goal: 1 · tag: 압박 대비 · icon: siren
  why: 소견을 먼저 말하고 할 일을 붙여 왜 준비하는지 바로 들려요. 맥박이 없거나, 맥박이 있어도 수축기 혈압이 50 아래면 준비에서 멈추지 말고 바로 압박을 시작해요.
  distractorsKo: ['맥박이 약해지고 있다고 모두에게 크게 알리세요.', '압박을 시작하면 지치기 전에 교대하세요.']
  blank: compressions ← ['compressions', 'drawings', 'dressings', 'photos']
  decoy: Battery
    decoy@0: Battery is fading, prep for compressions.
    decoy@1: Pulse Battery, prep for compressions.
    decoy@2: Pulse is fading Battery.

### 17.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Get the defibrillator pads on now.
  ko: 지금 제세동기 패드를 붙이세요.
  chunks: Get / the defibrillator pads / on now / .
  goal: 1 · tag: 패드 부착 · icon: bandage
  why: now를 끝에 두어 다른 일보다 앞선다는 걸 알려요.
  distractorsKo: ['패드가 붙으면 화면의 리듬을 보세요.', '붙인 패드는 손으로 꾹 누르세요.']
  blank: pads ← ['gowns', 'caps', 'boots', 'pads']
  decoy: the window blinds
    decoy@0: the window blinds the defibrillator pads on now.
    decoy@1: Get the window blinds on now.
    decoy@2: Get the defibrillator pads the window blinds.
검토 B가 본 옛 값:
  en: Get the defibrillator pads on now.
  ko: 지금 제세동기 패드를 붙이세요.
  chunks: Get the defibrillator pads / on / now / .
  goal: 1 · tag: 패드 부착 · icon: bandage
  why: now를 끝에 두어 다른 일보다 앞선다는 걸 알려요.
  distractorsKo: ['패드가 붙으면 화면의 리듬을 보세요.', '붙인 패드는 손으로 꾹 누르세요.']
  blank: pads ← ['gowns', 'caps', 'boots', 'pads']
  decoy: the window blinds

### 17.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Let's assign roles — anesthesia owns the airway.
  ko: 역할을 나눕시다. 기도는 마취과가 맡아요.
  chunks: Let's assign roles / — anesthesia / owns the airway / .
  goal: 2 · tag: 역할 배정 · icon: me
  why: anesthesia owns the airway로 맡을 일과 맡는 쪽을 함께 정해 줘요. 역할을 나누는 중이라도 압박할 때가 되면 바로 시작해요.
  distractorsKo: ['역할을 다 나눴어요. 기록하는 사람이 시간을 재요.', '맡은 대로 움직입시다. 약은 마취과가 줘요.']
  blank: airway ← ['calendar', 'hallway', 'airway', 'wallpaper']
  decoy: owns the elevator
    decoy@0: owns the elevator — anesthesia owns the airway.
    decoy@1: Let's assign roles owns the elevator owns the airway.
    decoy@2: Let's assign roles — anesthesia owns the elevator.
검토 B가 본 옛 값:
  en: Assign roles, someone owns the airway.
  ko: 역할을 배정하세요, 누군가는 기도를 맡아야 해요.
  chunks: Assign roles / , someone owns / the airway / .
  goal: 2 · tag: 역할 배정 · icon: me
  why: someone owns로 기도에 주인이 한 사람 있어야 한다는 뜻을 전해요.
  distractorsKo: ['역할을 배정하기 앞서 들어온 사람을 불러야 해요.', '배정받은 역할은 각자 소리 내어 되말해야 해요.']
  blank: airway ← ['linen', 'trash', 'airway', 'inventory']
  decoy: the door

### 17.3 — B와 다른 필드: 없음
지금:
  en: Start chest compressions if systolic is under 50, even with a pulse.
  ko: 수축기 혈압이 50 아래면, 맥박이 있어도 흉부 압박을 시작하세요.
  chunks: Start / chest compressions / if systolic is under 50 / , even with a pulse / .
  goal: 1 · tag: 압박 조건 · icon: run
  why: 맥박이 없을 때만이 아니라, 맥박이 있어도 수축기 혈압이 50 아래면 바로 압박을 시작해요. 마취과가 부르면 바로 움직여요.
  distractorsKo: ['흉부 압박을 하는 동안에는 깊이와 속도를 그대로 유지하세요.', '압박할 때마다 가슴이 다 올라오는지 눈으로 지켜보세요.']
  blank: pulse ← ['melody', 'sofa', 'pulse', 'ticket']
  decoy: the dishwasher
    decoy@0: the dishwasher chest compressions if systolic is under 50, even with a pulse.
    decoy@1: Start the dishwasher if systolic is under 50, even with a pulse.
    decoy@2: Start chest compressions the dishwasher, even with a pulse.
    decoy@3: Start chest compressions if systolic is under 50 the dishwasher.

### 17.4 — B와 다른 필드: 없음
지금:
  en: Call the code and get the cart ready.
  ko: 코드를 요청하고 카트를 준비하세요.
  chunks: Call the code / and get / the cart ready / .
  goal: 2 · tag: 코드 호출 · icon: pager
  why: Call과 get을 이어 사람과 장비를 함께 챙기게 해요.
  distractorsKo: ['코드 팀이 오면 투여한 약을 말하세요.', '카트에서 쓴 약은 곧바로 외치세요.']
  blank: cart ← ['linen', 'cart', 'closet', 'poster']
  decoy: a library card
    decoy@0: a library card and get the cart ready.
    decoy@1: Call the code a library card the cart ready.
    decoy@2: Call the code and get a library card.

### 뉘앙스 17·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-pulse
    cue: '순회간호사 → 마취과 의사: 손끝에 맥이 약하게 잡히는 것 같아요. 느낀 만큼 말하려면?'
    scale:
    - The pulse feels very weak to me.
    - I can't feel any pulse here now.
    - She has had no pulse for a while.
    answerAt: 0
    why: 느낀 그대로 바로 말해야 마취과가 혈압과 함께 판단해요. 맥이 약하게 남아 있어도 마취과가 부르면 바로 압박을 시작해요.
    example: The pulse feels very weak to me.
    exKo: 맥이 아주 약하게 느껴져요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-pulse
    cue: '순회간호사 → 마취과 의사: 손끝에 맥이 약하게 잡히는 것 같아요. 느낀 만큼 말하려면?'
    scale:
    - The pulse feels very weak to me.
    - I can't feel any pulse here now.
    - She has had no pulse for a while.
    answerAt: 0
    why: 약하게 잡히는 것과 안 잡히는 것은 대응이 달라져요. 느낀 그대로 말하고 계속 확인해요.
    example: The pulse feels very weak to me.
    exKo: 맥이 아주 약하게 느껴져요.

### 뉘앙스 17·1 context — B와 다름
지금:
    kind: context
    words:
    - w-compression
    word: compressions
    ko: 흉부 압박
    scenes:
    - who: 동료 간호사에게
      icon: handshake2
      en: You're second on compressions.
      ok: true
    - who: 마취과 의사에게
      icon: speech
      en: I'm ready for compressions, meaning I'll push on her chest to move the blood.
      ok: false
      fix: I've got compressions.
    - who: 수술 기록
      icon: board
      en: Staff member assigned to compressions.
      ok: true
    why: 의사에게 흉부 압박이 무엇인지 설명할 필요가 없어요. 맡았다는 말만 짧게 해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-compression
    word: compressions
    ko: 흉부 압박
    scenes:
    - who: 동료 간호사에게
      icon: handshake2
      en: You're second on compressions.
      ok: true
    - who: 압박 직전 마취과 의사에게
      icon: speech
      en: I'm ready for compressions, meaning I'll push on her chest to move the blood.
      ok: false
      fix: I've got compressions.
    - who: 수술 기록
      icon: board
      en: Staff member assigned to compressions.
      ok: true
    why: 의사에게 흉부 압박이 무엇인지 설명할 필요가 없어요. 맡았다는 말만 짧게 해요.

### 뉘앙스 17·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-defibrillator
    - w-pad
    who: 마취과 의사에게 · 패드 상태 알리기
    icon: speech
    before:
    - 'The defibrillator pads are '
    - somewhere on her
    - .
    options:
    - on and connected
    - somewhere on her
    - ready in the cart
    answer: on and connected
    notes:
      on and connected: 붙였고 연결까지 됐으니 바로 쓸 수 있어요.
      somewhere on her: 제대로 붙고 연결됐는지 알 수 없어요.
      ready in the cart: 아직 붙이지 않았다는 뜻이에요.
    why: 제세동기는 바로 쓸 수 있는 상태인지가 중요해요.
    ko: 제세동기 패드를 붙이고 연결했어요.

### order 17 — B와 같음
지금:
  ko 맥박 약화에 움직이기 · why 코드를 부르는 일이 맨 앞이에요. 맥박이 남아 있어도 마취과가 낮은 혈압을 알리면 바로 압박으로 넘어가요. 그 말이 더 일찍 나오면 패드나 발판보다 압박이 먼저예요.
  - Right here — call the code while I open the pads. | 여기요, 제가 패드를 여는 동안 코드를 불러 주세요. | 호출
  - Pads are open, so help me get them on her chest. | 패드를 열었으니 가슴에 붙이는 걸 도와주세요. | 부착
  - With the pads on, get up on the step stool beside her. | 패드를 붙였으니 옆 발판에 올라서 주세요. | 배치
  - You're up, and anesthesia says her pressure's under fifty, so start compressions now. | 올라섰고 마취과가 혈압이 50 아래라고 하니, 지금 압박을 시작하세요. | 압박

## 18. 기도 부종 폐쇄 — seed 바뀜, 전부 실음
- persona: Diana Cole (마취 테크) · mood anxious · 장비를 빨리 찾아옴 · 상황을 묻고 가져올 것을 받아 적는다 · role colleague
- tagline: I can grab whatever you need — what's going on with her?
- brief: 기도 부종으로 인한 폐쇄에 대응하세요.
- goals: ['기도 부종에 의한 폐쇄를 인지한다', '기도 확보 장비와 대안을 준비한다']
- keyPhrases: ['The airway is edematous and closing.', 'Get the difficult airway cart and a smaller tube.', "Be ready for a surgical airway in case we can't intubate."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, persona.mood, tagline, keyPhrases
  - 옛 persona: 마취과 의사 · panic · 기도 위기에 숙련됨 · 필요한 장비를 지시한다
  - 옛 tagline: Her airway is swelling shut, we need to secure it before we lose it.
  - 옛 keyPhrases: ['The airway is edematous and closing.', 'Get the difficult airway cart and a smaller tube.', "Be ready for a surgical airway if we can't intubate."]

### 18.0 (keyPhrase) — B와 다른 필드: chunks, why, decoy
지금:
  en: The airway is edematous and closing.
  ko: 기도가 부어서 닫히고 있어요.
  chunks: The airway / is edematous / and closing / .
  goal: 1 · tag: 부종 보고 · icon: faceWorried
  why: 마취과가 본 소견을 전하는 말이에요. edematous는 부었다는 임상어라 의료진끼리 짧게 통해요.
  distractorsKo: ['목에서 거친 소리가 나고 있어요.', '부종은 목소리도 바꿔요.']
  blank: closing ← ['closing', 'singing', 'printing', 'drying']
  decoy: is sterile
    decoy@0: is sterile is edematous and closing.
    decoy@1: The airway is sterile and closing.
    decoy@2: The airway is edematous is sterile.
검토 B가 본 옛 값:
  en: The airway is edematous and closing.
  ko: 기도가 부어서 닫히고 있어요.
  chunks: The airway is / edematous / and closing / .
  goal: 1 · tag: 부종 보고 · icon: faceWorried
  why: edematous는 부었다는 임상어라 의료진끼리 짧고 정확하게 통해요.
  distractorsKo: ['목에서 거친 소리가 나고 있어요.', '부종은 목소리도 바꿔요.']
  blank: closing ← ['closing', 'singing', 'printing', 'drying']
  decoy: sterile

### 18.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Get the difficult airway cart and a smaller tube.
  ko: 어려운 기도 카트와 더 작은 튜브를 가져오세요.
  chunks: Get / the difficult airway cart / and / a smaller tube / .
  goal: 2 · tag: 장비 요청 · icon: gear
  why: a smaller tube까지 말해 부은 기도에 맞는 것을 함께 챙기게 해요.
  distractorsKo: ['가져온 어려운 기도 카트는 머리맡에 대 주세요.', '가져오는 작은 튜브의 크기를 소리 내어 말해 주세요.']
  blank: smaller ← ['louder', 'warmer', 'older', 'smaller']
  decoy: a nicer view
    decoy@0: a nicer view the difficult airway cart and a smaller tube.
    decoy@1: Get a nicer view and a smaller tube.
    decoy@2: Get the difficult airway cart a nicer view a smaller tube.
    decoy@3: Get the difficult airway cart and a nicer view.

### 18.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Be ready for a surgical airway in case we can't intubate.
  ko: 삽관이 안 될 때를 대비해 외과적 기도 확보를 준비하세요.
  chunks: Be ready / for a surgical airway / in case / we can't intubate / .
  goal: 2 · tag: 대비 요청 · icon: scalpel
  why: in case we can't intubate로 삽관이 안 된 뒤가 아니라 지금 갖춰 두라는 뜻을 전해요. 외과적 기도를 쓸지는 의사들이 정해요.
  distractorsKo: ['준비한 외과적 기도 세트를 마취과 쪽으로 옮기세요.', '삽관 실패에 대비한 준비가 끝났다고 마취과에 알리세요.']
  blank: surgical ← ['musical', 'visual', 'verbal', 'surgical']
  decoy: we can't park
    decoy@0: we can't park for a surgical airway in case we can't intubate.
    decoy@1: Be ready we can't park in case we can't intubate.
    decoy@2: Be ready for a surgical airway we can't park we can't intubate.
    decoy@3: Be ready for a surgical airway in case we can't park.
검토 B가 본 옛 값:
  en: Be ready for a surgical airway if we can't intubate.
  ko: 삽관이 안 되면 외과적 기도 확보를 준비하세요.
  chunks: Be ready / for a surgical airway / if we can't / intubate / .
  goal: 2 · tag: 대비 요청 · icon: scalpel
  why: if we can't intubate로 언제 쓰게 될 대비인지 조건을 밝혀요.
  distractorsKo: ['외과적 기도 준비에 앞서 목 주변을 비우세요.', '외과적 기도를 여는 목에 조명을 맞추세요.']
  blank: surgical ← ['dental', 'visual', 'verbal', 'surgical']
  decoy: for a surgical count

### 18.3 — B와 다른 필드: 없음
지금:
  en: This airway looks harder to secure now.
  ko: 이 기도는 이제 확보하기가 더 어려워 보여요.
  chunks: This airway looks harder / to secure / now / .
  goal: 1 · tag: 난이도 보고 · icon: monitor
  why: looks harder … now로 조금 전과 달라졌다는 변화를 알려요.
  distractorsKo: ['부은 기도에는 평소보다 가는 튜브도 쓰여요.', '이 기도는 안쪽에 분비물이 꽤 많아 보여요.']
  blank: harder ← ['quieter', 'cheaper', 'harder', 'neater']
  decoy: to photograph
    decoy@0: to photograph to secure now.
    decoy@1: This airway looks harder to photograph now.
    decoy@2: This airway looks harder to secure to photograph.

### 18.4 — B와 다른 필드: 없음
지금:
  en: Have the backup plan ready before the first attempt.
  ko: 첫 시도 전에 대안 계획을 준비해 두세요.
  chunks: Have / the backup plan / ready / before the first attempt / .
  goal: 2 · tag: 대안 준비 · icon: compass
  why: before the first attempt로 안 된 뒤가 아니라 시작 전에 챙기자고 해요. 어떤 방법을 쓸지는 마취과가 정해요.
  distractorsKo: ['시도하는 동안 흡인기를 들고 계세요.', '대안 계획을 세웠으면 팀 모두와 맞추세요.']
  blank: backup ← ['seating', 'backup', 'holiday', 'parking']
  decoy: the parking plan
    decoy@0: the parking plan the backup plan ready before the first attempt.
    decoy@1: Have the parking plan ready before the first attempt.
    decoy@2: Have the backup plan the parking plan before the first attempt.
    decoy@3: Have the backup plan ready the parking plan.

### 뉘앙스 18·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-airway
    - w-close
    cue: '순회간호사 → 마취과 의사: 입술과 혀가 빠르게 붓고 목소리가 거의 안 나와요. 얼마나 급하게 알릴까요?'
    scale:
    - Her lips may look slightly puffy.
    - Her lips do seem more swollen now.
    - Her airway's closing — voice almost gone.
    answerAt: 2
    why: 기도가 막혀 가는 소견은 가장 급한 말로 알려야 해요. 본 것(목소리가 사라짐)을 붙이면 더 분명해요.
    example: Her airway's closing — voice almost gone.
    exKo: 기도가 닫히고 있어요. 목소리가 거의 안 나와요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-airway
    - w-close
    cue: '순회간호사 → 마취과 의사: 입술과 혀가 빠르게 붓고 목소리가 거의 안 나와요.'
    scale:
    - Her lips may look slightly puffy.
    - Her lips do seem more swollen now.
    - Her airway's closing — voice almost gone.
    answerAt: 2
    why: 기도가 막혀 가는 소견은 가장 급한 말로 알려야 해요. 본 것(목소리가 사라짐)을 붙이면 더 분명해요.
    example: Her airway's closing — voice almost gone.
    exKo: 기도가 닫히고 있어요. 목소리가 거의 안 나와요.

### 뉘앙스 18·1 context — B와 다름
지금:
    kind: context
    words:
    - w-edematous
    word: edematous
    ko: 부어오른
    scenes:
    - who: 마취 테크에게
      icon: handshake2
      en: Tongue's edematous — bring the airway cart.
      ok: true
    - who: 마취과 의사에게
      icon: speech
      en: Her tongue is edematous, which means fluid is making it puffy.
      ok: false
      fix: Tongue's edematous and getting worse.
    - who: 수술 기록
      icon: board
      en: Tongue edematous; cart brought to the room.
      ok: true
    why: edematous는 의료진끼리 바로 통하는 말이에요. 급할 때 뜻을 덧붙이면 정작 알릴 내용이 늦어져요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-edematous
    word: edematous
    ko: 부어오른
    scenes:
    - who: 동료 간호사에게
      icon: handshake2
      en: Tongue's edematous — bring the airway cart.
      ok: true
    - who: 기도 응급 중 마취과 의사에게
      icon: speech
      en: Her tongue is edematous, which means fluid is making it puffy.
      ok: false
      fix: Tongue's edematous and getting worse.
    - who: 수술 기록
      icon: board
      en: Tongue edematous; cart brought to the room.
      ok: true
    why: edematous는 의료진끼리 바로 통하는 말이에요. 급할 때 뜻을 덧붙이면 정작 알릴 내용이 늦어져요.

### 뉘앙스 18·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-difficult
    - w-airway
    - w-cart
    who: 마취과 의사에게 · 장비 상태 알리기
    icon: speech
    before:
    - 'The difficult airway cart is '
    - coming sometime
    - .
    options:
    - coming sometime
    - probably coming
    - here at the door
    answer: here at the door
    notes:
      coming sometime: 언제 올지 몰라 계획을 세울 수 없어요.
      probably coming: 요청이 된 것인지조차 확실하지 않아요.
      here at the door: 지금 쓸 수 있는 위치를 알려요.
    why: 기도 장비는 어디까지 왔는지가 다음 결정에 영향을 줘요.
    ko: 어려운 기도 카트가 문 앞에 와 있어요.

### order 18 — B와 같음
지금:
  ko 기도 부종에 대비하기 · why 무슨 일인지 답하며 카트를 부탁하고, 머리맡에 두게 한 뒤, 튜브를 건네게 하고, 산소 포화도를 불러요.
  - Her airway's swelling shut — please grab the difficult airway cart. | 기도가 부어서 막히고 있어요. 어려운 기도 카트를 가져다주세요. | 상황
  - Good, park it at her head and open the tube drawer. | 좋아요, 머리맡에 대고 튜브 서랍을 열어 주세요. | 배치
  - From that drawer, hand anesthesia whatever size they ask for. | 그 서랍에서 마취과가 말하는 크기를 건네주세요. | 전달
  - While they try that size, I'll call out her saturation. | 그 크기를 시도하는 동안 제가 산소 포화도를 부를게요. | 감시

## 19. 난치성 쇼크 승압 — seed 바뀜, 전부 실음
- persona: Richard Nolan (마취과 의사) · mood anxious · 끈질기게 대응함 · 다음 준비를 맡긴다 · role colleague
- tagline: I'm still pushing epi — help me get the next step ready.
- brief: 난치성(refractory) 쇼크에 쓸 승압제를 확인하고 준비를 도우세요.
- goals: ['난치성 쇼크를 인지하고 어떤 승압제를 지속 투여할지 묻는다', '병용 약물이 필요한지 묻고 수액을 이어 간다']
- keyPhrases: ["If she's refractory, do you want an epi or norepi drip?", "Should we consider glucagon if she's on beta blockers?", "I'll keep the fluids running alongside the pressor."]
- 바뀐 seed 필드: tagline, persona.speakingStyle, brief, goals, keyPhrases
  - 옛 persona: 마취과 의사 · anxious · 끈질기게 대응함 · 다음 수를 지시한다
  - 옛 tagline: She's not responding to epi, let's start a vasopressor infusion.
  - 옛 brief: 난치성(refractory) 쇼크에 승압제로 대응하세요.
  - 옛 goals: ['난치성 쇼크를 인지하고 승압제 지속 투여를 시작한다', '병용 약물과 수액을 함께 조율한다']
  - 옛 keyPhrases: ["She's refractory, we need an epi or norepi drip.", "Consider glucagon if she's on beta blockers.", 'Keep the fluids running alongside the pressor.']

### 19.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: If she's refractory, do you want an epi or norepi drip?
  ko: 난치성이면 에피와 노르에피 중 어느 것을 지속 점적할까요?
  chunks: If she's refractory / , do you want / an epi / or norepi drip / ?
  goal: 1 · tag: 승압제 질문 · icon: chartup
  why: refractory는 앞선 치료에 잘 반응하지 않는다는 뜻을 한 낱말로 전해요. 두 약을 나란히 대고 어느 것을 쓸지는 의사에게 물어요.
  distractorsKo: ['점적을 시작했다고 집도의에게도 제가 전할까요?', '난치성이라 점적을 고르셨다고 차트에 적을까요?']
  blank: refractory ← ['refractory', 'portable', 'alphabetical', 'varnished']
  decoy: If she's hungry
    decoy@0: If she's hungry, do you want an epi or norepi drip?
    decoy@1: If she's refractory If she's hungry an epi or norepi drip?
    decoy@2: If she's refractory, do you want If she's hungry or norepi drip?
    decoy@3: If she's refractory, do you want an epi If she's hungry?
검토 B가 본 옛 값:
  en: She's refractory, we need an epi or norepi drip.
  ko: 난치성이에요, 에피나 노르에피 지속 점적이 필요해요.
  chunks: She's / refractory / , we need an epi / or norepi drip / .
  goal: 1 · tag: 난치 보고 · icon: chartup
  why: refractory는 앞선 치료에 반응이 부족하다는 뜻을 한 낱말로 전해요.
  distractorsKo: ['지속 점적은 주입 펌프로 속도를 맞춰 넣는 방식이에요.', '아나필락시스에서는 혈관이 넓어져 혈압이 낮아져요.']
  blank: refractory ← ['refractory', 'stable', 'sterile', 'fasting']
  decoy: hungry

### 19.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Should we consider glucagon if she's on beta blockers?
  ko: 베타차단제를 쓰고 있다면 글루카곤을 고려할까요?
  chunks: Should we / consider / glucagon / if she's on beta blockers / ?
  goal: 2 · tag: 고려 질문 · icon: bulb
  why: if she's on beta blockers로 왜 이 약을 떠올렸는지 까닭을 함께 말해요. 쓸지는 의사가 정하니 Should we…?로 물어요.
  distractorsKo: ['베타차단제 때문에 글루카곤을 썼다고 중환자실에 전할까요?', '넣으신 글루카곤의 용량을 그대로 되읽을까요?']
  blank: beta ← ['beta', 'sun', 'road', 'door']
  decoy: if she's on vacation
    decoy@0: if she's on vacation consider glucagon if she's on beta blockers?
    decoy@1: Should we if she's on vacation glucagon if she's on beta blockers?
    decoy@2: Should we consider if she's on vacation if she's on beta blockers?
    decoy@3: Should we consider glucagon if she's on vacation?
검토 B가 본 옛 값:
  en: Consider glucagon if she's on beta blockers.
  ko: 베타차단제를 쓰고 있다면 글루카곤을 고려하세요.
  chunks: Consider glucagon / if she's / on beta blockers / .
  goal: 2 · tag: 고려 제안 · icon: bulb
  why: Consider는 결정을 받는 사람에게 남겨 두는 동사예요.
  distractorsKo: ['글루카곤을 고려하기 앞서 복용 목록을 여세요.', '글루카곤은 구토를 부를 수 있으니 흡인기를 두세요.']
  blank: beta ← ['beta', 'nerve', 'sun', 'road']
  decoy: on the stretcher

### 19.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: I'll keep the fluids running alongside the pressor.
  ko: 승압제를 쓰는 동안 수액은 제가 계속 흘려보낼게요.
  chunks: I'll keep / the fluids running / alongside the pressor / .
  goal: 2 · tag: 병행 유지 · icon: run
  why: alongside로 하나를 다른 것으로 바꾸는 게 아니라 함께 간다는 뜻을 전해요. I'll keep으로 수액은 내가 맡아 이어 간다고 알려요.
  distractorsKo: ['승압제를 쓰는 사이 들어간 수액량을 제가 셀게요.', '승압제를 쓰는 사이 맥박과 산소 포화도를 부를게요.']
  blank: pressor ← ['brochure', 'melody', 'stairwell', 'pressor']
  decoy: alongside the parade
    decoy@0: alongside the parade the fluids running alongside the pressor.
    decoy@1: I'll keep alongside the parade alongside the pressor.
    decoy@2: I'll keep the fluids running alongside the parade.
검토 B가 본 옛 값:
  en: Keep the fluids running alongside the pressor.
  ko: 승압제와 함께 수액도 계속 흘려보내세요.
  chunks: Keep the fluids running / alongside / the pressor / .
  goal: 2 · tag: 병행 유지 · icon: run
  why: alongside로 하나를 다른 것으로 바꾸는 게 아니라 함께 간다는 뜻을 전해요.
  distractorsKo: ['계속 흘려보낼 다음 수액 백을 걸어 두세요.', '수액을 흘려보내는 팔의 삽입 부위도 살피세요.']
  blank: pressor ← ['laxative', 'antacid', 'vitamin', 'pressor']
  decoy: underneath

### 19.3 — B와 다른 필드: 없음
지금:
  en: Copy, norepi drip at a low dose — what rate?
  ko: 네, 노르에피 지속 점적을 낮은 용량으로요. 속도는 얼마로 할까요?
  chunks: Copy / , norepi drip / at a low dose / — what rate / ?
  goal: 1 · tag: 복창·질문 · icon: speech
  why: Copy로 들은 지시를 되말하고, 빠진 속도를 물어 맞춰요. 약과 용량은 마취과가 정해요.
  distractorsKo: ['네, 노르에피 점적을 걸었어요. 혈압은 얼마마다 부를까요?', '네, 펌프에 노르에피 라벨을 붙였어요. 라인에도 붙일까요?']
  blank: drip ← ['mask', 'drape', 'drip', 'splint']
  decoy: at a low table
    decoy@0: at a low table, norepi drip at a low dose — what rate?
    decoy@1: Copy at a low table at a low dose — what rate?
    decoy@2: Copy, norepi drip at a low table — what rate?
    decoy@3: Copy, norepi drip at a low dose at a low table?

### 19.4 — B와 다른 필드: 없음
지금:
  en: She's not responding — do you want a second pressor?
  ko: 반응이 없어요, 두 번째 승압제를 쓸까요?
  chunks: She's / not responding / — do you want / a second pressor / ?
  goal: 1 · tag: 추가 질문 · icon: siren
  why: 본 것을 먼저 말하고, 약을 더할지는 do you want로 물어요. 결정은 마취과에 남겨 둬요.
  distractorsKo: ['승압제를 걸었어요, 속도를 적을까요?', '맥이 약해요, 승압제 넣는 팔을 다시 볼까요?']
  blank: responding ← ['juggling', 'responding', 'whistling', 'camping']
  decoy: a second clipboard
    decoy@0: a second clipboard not responding — do you want a second pressor?
    decoy@1: She's a second clipboard — do you want a second pressor?
    decoy@2: She's not responding a second clipboard a second pressor?
    decoy@3: She's not responding — do you want a second clipboard?

### 뉘앙스 19·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-epi
    cue: '순회간호사 → 마취과 의사: 에피가 여러 번 들어갔는데 혈압이 여전히 낮아요. 내가 본 것을 말하려면?'
    scale:
    - She's doing somewhat better now.
    - Her pressure's still low after the epi.
    - Her pressure is completely gone now.
    answerAt: 1
    why: 본 것보다 좋게도 나쁘게도 말하지 않아요. 무엇이 그대로인지를 말하면 다음 약은 의사가 정해요.
    example: Her pressure's still low after the epi.
    exKo: 에피 후에도 혈압이 아직 낮아요.

### 뉘앙스 19·1 context — B와 다름
지금:
    kind: context
    words:
    - w-refractory
    word: refractory
    ko: 난치성의
    scenes:
    - who: 동료 간호사에게
      icon: handshake2
      en: The doctor said it's refractory, meaning the usual medicine isn't making her better.
      ok: false
      fix: The doctor said it's refractory — get the drip supplies.
    - who: 중환자실 간호사에게
      icon: hospital
      en: Her hypotension was refractory to epi.
      ok: true
    - who: 인계 기록
      icon: board
      en: Refractory shock per the physician; drip started.
      ok: true
    why: 동료 간호사에게는 refractory 한 마디면 돼요. 위기 중의 뜻풀이는 다음 행동을 늦춰요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-refractory
    word: refractory
    ko: 난치성의
    scenes:
    - who: 쇼크 대응 중 동료 간호사에게
      icon: handshake2
      en: The doctor said it's refractory, meaning the usual medicine isn't making her better.
      ok: false
      fix: The doctor said it's refractory — get the drip supplies.
    - who: 중환자실 간호사에게
      icon: hospital
      en: Her hypotension was refractory to epi.
      ok: true
    - who: 인계 기록
      icon: board
      en: Refractory shock per the physician; drip started.
      ok: true
    why: 동료 간호사에게는 refractory 한 마디면 돼요. 위기 중의 뜻풀이는 다음 행동을 늦춰요.

### 뉘앙스 19·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-epi
    who: 마취과 의사에게 · 에피 뒤 상태
    icon: speech
    before:
    - 'She''s '
    - stable enough
    - ' after the epi.'
    options:
    - still hypotensive
    - stable enough
    - in septic shock
    answer: still hypotensive
    notes:
      still hypotensive: 무엇이 나아지지 않았는지 분명해요.
      stable enough: 회복된 것처럼 들려 사실과 다르게 안심시켜요.
      in septic shock: 확인되지 않은 다른 진단을 말해요.
    why: 에피 뒤의 상태는 어떤 지표가 그대로인지로 말해요.
    ko: 에피 후에도 아직 저혈압이에요.

### order 19 — B와 같음
지금:
  ko 다음 단계 준비 돕기 · why 어떤 약을 준비할지 묻고, 정해 준 약의 라인을 채운 뒤, 속도를 되읽고, 수액도 이어 가요. 약과 속도는 의사가 정해요.
  - Do you want an epi or norepi drip set up next? | 다음으로 에피와 노르에피 중 어느 점적을 준비할까요? | 질문
  - Copy, I'm getting a pump and priming that drip now. | 알겠어요, 펌프를 가져와 그 점적 라인을 채울게요. | 준비
  - It's primed — tell me the rate and I'll read it back. | 라인을 채웠어요. 속도를 말씀하시면 되읽을게요. | 복창
  - With the drip running, I'll keep her fluids going alongside. | 점적이 들어가는 동안 수액도 같이 흘려보낼게요. | 수액

## 20. 위기 후 중환자 이송 — seed 바뀜, 전부 실음
- persona: Susan Blake (동료 간호사) · mood worried · 이송을 꼼꼼히 챙김 · 다음 할 일을 묻는다 · role colleague
- tagline: Her pressure's been holding — should I call PACU for a spot?
- brief: 위기 후 중환자실 이송을 안전하게 준비하세요.
- goals: ['안정화 후 중환자실 이송을 준비한다', '이송 중 감시와 응급약을 유지한다']
- keyPhrases: ['She needs ICU-level monitoring after this.', 'Keep the drips running while anesthesia keeps the airway secured.', 'Bring epi and the transport monitor for the trip.']
- 바뀐 seed 필드: persona.sub, persona.speakingStyle, tagline, keyPhrases
  - 옛 persona: 마취간호사 · worried · 이송을 꼼꼼히 챙김 · 준비물을 확인한다
  - 옛 tagline: She's stabilized but fragile, let's set up a safe transfer to the ICU.
  - 옛 keyPhrases: ['She needs ICU-level monitoring after this.', 'Keep the drips running and the airway secured.', 'Bring epi and the transport monitor for the trip.']

### 20.0 (keyPhrase) — B와 다른 필드: why
지금:
  en: She needs ICU-level monitoring after this.
  ko: 이후 중환자실 수준의 감시가 필요해요.
  chunks: She needs / ICU-level monitoring / after this / .
  goal: 1 · tag: 이송 필요 · icon: hospital
  why: 정해진 계획을 동료에게 전하는 말이에요. ICU-level monitoring으로 필요한 감시 수준이 바로 들려요.
  distractorsKo: ['이후 중환자실에도 알레르기를 전해야 해요.', '지금 혈압은 승압제로 버티는 중이에요.']
  blank: monitoring ← ['parking', 'monitoring', 'feeding', 'laundry']
  decoy: ICU-level billing
    decoy@0: ICU-level billing ICU-level monitoring after this.
    decoy@1: She needs ICU-level billing after this.
    decoy@2: She needs ICU-level monitoring ICU-level billing.
검토 B가 본 옛 값:
  en: She needs ICU-level monitoring after this.
  ko: 이후 중환자실 수준의 감시가 필요해요.
  chunks: She needs / ICU-level monitoring / after this / .
  goal: 1 · tag: 이송 필요 · icon: hospital
  why: ICU-level monitoring처럼 필요한 수준을 말해 어디로 가야 하는지 드러내요.
  distractorsKo: ['이후 중환자실에도 알레르기를 전해야 해요.', '지금 혈압은 승압제로 버티는 중이에요.']
  blank: monitoring ← ['parking', 'monitoring', 'feeding', 'laundry']
  decoy: ICU-level billing

### 20.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Keep the drips running while anesthesia keeps the airway secured.
  ko: 마취과가 기도를 지키는 동안 지속 점적을 유지하세요.
  chunks: Keep / the drips running / while anesthesia / keeps the airway secured / .
  goal: 2 · tag: 유지 당부 · icon: lock
  why: while로 두 일이 나란히 이어진다고 말해요. 기도는 마취과가 지키고, 동료는 점적이 끊기지 않게 봐요.
  distractorsKo: ['마취과가 기도를 지키는 사이 점적 펌프의 속도를 읽으세요.', '지속 점적이 걸린 폴대를 침상에 고정하세요.']
  blank: running ← ['running', 'knitted', 'upholstered', 'alphabetized']
  decoy: sings a lullaby
    decoy@0: sings a lullaby the drips running while anesthesia keeps the airway secured.
    decoy@1: Keep sings a lullaby while anesthesia keeps the airway secured.
    decoy@2: Keep the drips running sings a lullaby keeps the airway secured.
    decoy@3: Keep the drips running while anesthesia sings a lullaby.
검토 B가 본 옛 값:
  en: Keep the drips running and the airway secured.
  ko: 지속 점적을 유지하고 기도를 확보한 채로 두세요.
  chunks: Keep the drips running / and the airway / secured / .
  goal: 2 · tag: 유지 당부 · icon: lock
  why: Keep … secured로 옮기는 동안에도 지금 상태가 이어져야 한다고 말해요.
  distractorsKo: ['유지하는 지속 점적의 남은 양을 봐 두세요.', '확보한 기도 튜브의 고정 상태를 봐 두세요.']
  blank: airway ← ['airway', 'locker', 'window', 'curtain']
  decoy: and the blinds

### 20.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Bring epi and the transport monitor for the trip.
  ko: 이송할 때 쓸 에피와 이송용 모니터를 챙겨 오세요.
  chunks: Bring / epi / and the transport monitor / for the trip / .
  goal: 2 · tag: 이송 장비 · icon: stetho
  why: for the trip으로 도착해서가 아니라 가는 길에 쓸 것임을 밝혀요.
  distractorsKo: ['모니터는 떠나기 전에 환자에게 연결하세요.', '이송하는 동안 쓴 약은 그때그때 제게 부르세요.']
  blank: transport ← ['weighing', 'teaching', 'imaging', 'transport']
  decoy: for the locker
    decoy@0: for the locker epi and the transport monitor for the trip.
    decoy@1: Bring for the locker and the transport monitor for the trip.
    decoy@2: Bring epi for the locker for the trip.
    decoy@3: Bring epi and the transport monitor for the locker.

### 20.3 — B와 다른 필드: 없음
지금:
  en: Let's give a full report before we leave.
  ko: 떠나기 전에 상세히 보고합시다.
  chunks: Let's give / a full report / before we leave / .
  goal: 1 · tag: 인계 제안 · icon: speech
  why: before we leave로 보고를 마치는 시점을 출발 전으로 잡아요.
  distractorsKo: ['도착하면 활력을 다시 잽시다.', '떠난 뒤엔 화면을 계속 봅시다.']
  blank: report ← ['tour', 'bill', 'report', 'lecture']
  decoy: a full tour
    decoy@0: a full tour a full report before we leave.
    decoy@1: Let's give a full tour before we leave.
    decoy@2: Let's give a full report a full tour.

### 20.4 — B와 다른 필드: 없음
지금:
  en: Make sure the epi is ready for transport.
  ko: 이송을 위해 에피가 준비됐는지 확인하세요.
  chunks: Make sure / the epi is ready / for transport / .
  goal: 2 · tag: 출발 확인 · icon: check
  why: Make sure … is ready는 챙겼는지만이 아니라 바로 쓸 수 있는지를 봐 달라는 말이에요.
  distractorsKo: ['이송하면서 에피를 쓰면 저를 바로 부르세요.', '남은 에피 개수를 중환자실에 전하세요.']
  blank: transport ← ['painting', 'carpentry', 'transport', 'homework']
  decoy: for the audit
    decoy@0: for the audit the epi is ready for transport.
    decoy@1: Make sure for the audit for transport.
    decoy@2: Make sure the epi is ready for the audit.

### 뉘앙스 20·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-transport
    - w-ready
    cue: '순회간호사 → 마취간호사: 이송 모니터 배터리를 아직 확인하지 못했어요. 준비 상태를 맞게 말하려면?'
    scale:
    - We're still getting set up to go.
    - We're just about all set to go.
    - We're fully ready, let's roll.
    answerAt: 0
    why: 확인이 끝나지 않았으면 아직 준비 중이라고 말해요. 앞당겨 말하면 빠진 채로 출발할 수 있어요.
    example: We're still getting set up to go.
    exKo: 아직 출발 준비를 하는 중이에요.

### 뉘앙스 20·1 context — B와 다름
지금:
    kind: context
    words:
    - w-transport
    word: transport
    ko: 이송
    scenes:
    - who: 보호자에게
      icon: me
      en: We're getting her ready for transport to the ICU.
      ok: true
    - who: 마취간호사에게
      icon: speech
      en: The transport monitor is on.
      ok: true
    - who: 동료 간호사에게
      icon: handshake2
      en: Grab the transport monitor, the small portable screen we use while moving people.
      ok: false
      fix: Grab the transport monitor, please.
    why: transport는 보호자에게도 쓸 수 있어요. 다만 동료에게 이송용 모니터가 무엇인지 풀어 말할 필요는 없어요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-transport
    word: transport
    ko: 이송
    scenes:
    - who: 보호자에게
      icon: me
      en: We're getting her ready for transport to the ICU.
      ok: true
    - who: 마취간호사에게
      icon: speech
      en: The transport monitor is on.
      ok: true
    - who: 이송 직전 동료 간호사에게
      icon: handshake2
      en: Grab the transport monitor, the small portable screen we use while moving people.
      ok: false
      fix: Grab the transport monitor, please.
    why: transport는 보호자에게도 쓸 수 있어요. 다만 동료에게 이송용 모니터가 무엇인지 풀어 말할 필요는 없어요.

### 뉘앙스 20·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-icu
    - w-monitor
    who: 동료 간호사에게 · 이송 준비
    icon: speech
    before:
    - 'In the ICU she''ll '
    - be out of danger
    - .
    options:
    - be out of danger
    - need close monitoring
    - need routine checks
    answer: need close monitoring
    notes:
      be out of danger: 결과를 보장하는 말이에요.
      need close monitoring: 필요한 감시 수준이 분명히 전해져요.
      need routine checks: 평소 수준이면 된다는 뜻이라 감시가 낮게 전해져요.
    why: 어디서 얼마나 지켜봐야 하는지 분명히 말해야 자리와 장비가 맞게 준비돼요.
    ko: 중환자실에서 면밀한 감시가 필요해요.
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-icu
    - w-monitor
    who: 마취간호사에게 · 이송 전 확인
    icon: speech
    before:
    - 'In the ICU she''ll '
    - be out of danger
    - .
    options:
    - be out of danger
    - need close monitoring
    - need routine checks
    answer: need close monitoring
    notes:
      be out of danger: 결과를 보장하는 말이에요.
      need close monitoring: 필요한 감시 수준이 분명히 전해져요.
      need routine checks: 평소 수준이면 된다는 뜻이라 감시가 낮게 전해져요.
    why: 이송 계획에서는 필요한 감시 수준을 분명하고 정중한 말로 해요.
    ko: 중환자실에서 면밀한 감시가 필요해요.

### order 20 — B와 같음
지금:
  ko 중환자실 이송 준비 순서 · why 회복실이 아니라 중환자실이라고 답하며 연락을 맡기고, 장비를 챙긴 뒤, 침상을 확인하고, 인계하고 떠나요.
  - Anesthesia wants ICU, not PACU — can you call their charge nurse? | 마취과는 회복실이 아니라 중환자실을 원해요. 책임간호사에게 전화해 주시겠어요? | 답
  - While you call, I'll pack the epi and the transport monitor. | 전화하시는 동안 에피와 이송용 모니터를 챙길게요. | 준비
  - Those are packed — did the ICU say the bed's ready? | 그건 다 챙겼어요. 중환자실에서 침상이 준비됐대요? | 확인
  - Good, then give them a full report before we leave. | 좋아요, 그럼 떠나기 전에 상세히 인계해 주세요. | 인계

