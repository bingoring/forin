# or-anaphylaxis — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 105개, 뉘앙스 63문항, order 21장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].

(이 파일은 상황 0~6만 담은 나눔본이다.)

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

