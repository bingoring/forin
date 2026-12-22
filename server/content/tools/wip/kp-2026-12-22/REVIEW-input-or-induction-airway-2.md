# or-induction-airway — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 102개, 뉘앙스 41문항, order 18장. seed 바뀐 상황: [0, 1, 2, 5, 8, 9, 10, 15, 17, 18, 19, 20].

(이 파일은 상황 11~20만 담은 나눔본이다.)

## 11. 기도 확보 자세 보조
- persona: Tanya Boyd (CRNA) · mood neutral · 실무적이고 협업적 · 자세를 함께 맞춘다 · role colleague
- tagline: Help me get him into the sniffing position — I need his ear lined up with his sternal notch.
- brief: 삽관을 위한 sniffing position을 정확히 잡도록 환자 자세를 보조하세요.
- goals: ['sniffing position으로 기도를 정렬한다', '삽관 시야를 확보하도록 자세를 보조한다']
- keyPhrases: ["I'll place a pad under his head for you.", 'His ear is now level with the sternal notch.', 'Tell me if you need the head raised more.']

### 11.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: His ear is now level with the sternal notch.
  ko: 귀가 이제 흉골절흔과 같은 높이예요.
  chunks: His ear / is now / level / with the sternal notch / .
  goal: 1 · tag: 자세 보고 · icon: check
  why: now와 level with로 높이가 맞춰졌다는 현재 상태를 알려요.
  distractorsKo: ['귀가 이제 흉골절흔보다 낮아요.', '귀가 이제 흉골절흔보다 높아요.']
  blank: level ← ['above', 'below', 'behind', 'level']
  decoy: is nearly
    decoy@0: is nearly is now level with the sternal notch.
    decoy@1: His ear is nearly level with the sternal notch.
    decoy@2: His ear is now is nearly with the sternal notch.
    decoy@3: His ear is now level is nearly.
검토 B가 본 옛 값:
  en: His ear is now level with the sternal notch.
  ko: 귀가 이제 흉골절흔과 같은 높이예요.
  chunks: His ear / is now / level with / the sternal notch / .
  goal: 1 · tag: 자세 보고 · icon: check
  why: now와 level with로 높이가 맞춰졌다는 현재 상태를 알려요.
  distractorsKo: ['귀가 이제 흉골절흔보다 낮아요.', '귀가 이제 흉골절흔보다 높아요.']
  blank: level ← ['above', 'below', 'behind', 'level']
  decoy: is nearly

## 12. 튜브 고정·커프 확인
- persona: George Fulton (CRNA) · mood neutral · 꼼꼼하고 안정적 · 수치로 확인한다 · role colleague
- tagline: Let's secure the tube at twenty-two and check the cuff pressure before we drape.
- brief: 삽관 후 튜브 깊이 고정과 커프 압력을 확인해 기도를 안정화하세요.
- goals: ['튜브 깊이를 확인하고 안전하게 고정한다', '커프 압력을 적정 범위로 확인한다']
- keyPhrases: ['Securing the tube at twenty-two centimeters.', 'Cuff pressure is within the safe range.', "Let me confirm it's taped well before draping."]

### 12.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Securing the tube at twenty-two centimeters.
  ko: 튜브를 22센티미터에서 고정할게요.
  chunks: Securing / the tube / at twenty-two centimeters / .
  goal: 1 · tag: 고정 알림 · icon: lock
  why: Securing으로 지금 하는 행동을 먼저 말하고 at twenty-two centimeters로 기준 눈금을 밝혀요.
  distractorsKo: ['22센티미터는 튜브 눈금이에요.', '22센티미터에 고정할 테이프를 자를게요.']
  blank: tube ← ['tube', 'mask', 'cuff', 'line']
  decoy: the chart
    decoy@0: the chart the tube at twenty-two centimeters.
    decoy@1: Securing the chart at twenty-two centimeters.
    decoy@2: Securing the tube the chart.
검토 B가 본 옛 값:
  en: Securing the tube at twenty-two centimeters.
  ko: 튜브를 22센티미터에서 고정할게요.
  chunks: Securing the tube / at twenty-two / centimeters / .
  goal: 1 · tag: 고정 알림 · icon: lock
  why: Securing으로 지금 하는 행동을 먼저 말하고 at twenty-two centimeters로 기준 눈금을 밝혀요.
  distractorsKo: ['22센티미터는 튜브 눈금이에요.', '22센티미터에 고정할 테이프를 자를게요.']
  blank: tube ← ['tube', 'mask', 'cuff', 'line']
  decoy: Marking the chart

### 12.1 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Cuff pressure is within the safe range.
  ko: 커프 압력은 안전한 범위 안에 있어요.
  chunks: Cuff pressure / is within / the safe range / .
  goal: 2 · tag: 커프 보고 · icon: stetho
  why: within the safe range로 범위 안이라는 것을 알려 압력이 괜찮다는 근거 있는 보고예요.
  distractorsKo: ['커프 압력은 안전 범위를 넘었어요.', '커프 압력은 안전한 범위 아래에 있어요.']
  blank: Cuff ← ['Drape', 'Cuff', 'Suture', 'Specimen']
  decoy: is above
    decoy@0: is above is within the safe range.
    decoy@1: Cuff pressure is above the safe range.
    decoy@2: Cuff pressure is within is above.
검토 B가 본 옛 값:
  en: Cuff pressure is within the safe range.
  ko: 커프 압력은 안전한 범위 안에 있어요.
  chunks: Cuff pressure / is within / the safe range / .
  goal: 2 · tag: 커프 보고 · icon: stetho
  why: within the safe range로 범위 안이라는 것을 알려 압력이 괜찮다는 근거 있는 보고예요.
  distractorsKo: ['커프 압력은 안전 범위를 넘었어요.', '커프 압력은 안전한 범위 아래에 있어요.']
  blank: Cuff ← ['Water', 'Cuff', 'Budget', 'Chest']
  decoy: is above

### 12.2 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Let me confirm it's taped well before draping.
  ko: 소독포 덮기 전에 테이프가 잘 붙었는지 확인할게요.
  chunks: Let me confirm / it's taped well / before draping / .
  goal: 1 · tag: 확인 제안 · icon: magnify
  why: before draping으로 소독포를 덮기 전에 확인한다는 순서를 밝혀요.
  distractorsKo: ['환자를 옮기기 전에 테이프가 잘 붙었는지 확인할게요.', '테이프는 튜브와 입 주변 피부에 붙이는 거예요.']
  blank: draping ← ['extubating', 'discharging', 'draping', 'suturing']
  decoy: Let me show you
    decoy@0: Let me show you it's taped well before draping.
    decoy@1: Let me confirm Let me show you before draping.
    decoy@2: Let me confirm it's taped well Let me show you.
검토 B가 본 옛 값:
  en: Let me confirm it's taped well before draping.
  ko: 소독포 덮기 전에 테이프가 잘 붙었는지 확인할게요.
  chunks: Let me confirm / it's taped well / before draping / .
  goal: 1 · tag: 확인 제안 · icon: magnify
  why: before draping으로 소독포를 덮기 전에 확인한다는 순서를 밝혀요.
  distractorsKo: ['환자를 옮기기 전에 테이프가 잘 붙었는지 확인할게요.', '테이프는 튜브와 입 주변 피부에 붙이는 거예요.']
  blank: draping ← ['extubating', 'billing', 'draping', 'suturing']
  decoy: Let me show you

### 12.3 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: The tube reads twenty-two at the lip — is that right?
  ko: 튜브가 입술 기준 22예요 — 맞나요?
  chunks: The tube / reads twenty-two / at the lip / — is that right / ?
  goal: 1 · tag: 깊이 확인 · icon: magnify
  why: reads로 눈금에 보이는 값을 그대로 말하고, is that right으로 맞는지는 기도 담당자가 판단하게 해요.
  distractorsKo: ['튜브가 입술 기준 22예요 — 보여요?', '테이프가 입술 기준 22예요 — 맞나요?']
  blank: reads ← ['drains', 'inflates', 'coughs', 'reads']
  decoy: The drape
    decoy@0: The drape reads twenty-two at the lip — is that right?
    decoy@1: The tube The drape at the lip — is that right?
    decoy@2: The tube reads twenty-two The drape — is that right?
    decoy@3: The tube reads twenty-two at the lip The drape?
검토 B가 본 옛 값:
  en: Twenty-two at the lip looks right for him.
  ko: 입술 기준 22가 이 환자분께 맞아 보여요.
  chunks: Twenty-two at the lip / looks right / for him / .
  goal: 1 · tag: 깊이 판단 · icon: magnify
  why: looks right는 눈으로 본 판단이라 단정하지 않는 말투예요. 튜브 깊이는 마취과가 정해요.
  distractorsKo: ['입술 기준 22가 환자분께 깊어 보여요.', '입술 기준 22가 환자분께 얕아 보여요.']
  blank: looks ← ['sounds', 'tastes', 'smells', 'looks']
  decoy: for the chart

### 12.4 — B와 다른 필드: blank
지금:
  en: I'll check the cuff pressure one more time.
  ko: 커프 압력을 한 번 더 확인할게요.
  chunks: I'll check / the cuff pressure / one more time / .
  goal: 2 · tag: 재확인 · icon: redo
  why: one more time으로 이미 한 확인을 다시 한다는 뜻이에요.
  distractorsKo: ['커프 압력은 게이지로 확인해요.', '커프 압력을 한 번 더 알려 드릴게요.']
  blank: cuff ← ['cuff', 'scalpel', 'stylet', 'gauze']
  decoy: on the pump
    decoy@0: on the pump the cuff pressure one more time.
    decoy@1: I'll check on the pump one more time.
    decoy@2: I'll check the cuff pressure on the pump.
검토 B가 본 옛 값:
  en: I'll check the cuff pressure one more time.
  ko: 커프 압력을 한 번 더 확인할게요.
  chunks: I'll check / the cuff pressure / one more time / .
  goal: 2 · tag: 재확인 · icon: redo
  why: one more time으로 이미 한 확인을 다시 한다는 뜻이에요.
  distractorsKo: ['커프 압력은 게이지로 확인해요.', '커프 압력을 한 번 더 알려 드릴게요.']
  blank: cuff ← ['cuff', 'water', 'cap', 'tire']
  decoy: on the pump

### 12.5 — B와 다른 필드: blank
지금:
  en: Tape's secure — we're ready to drape.
  ko: 테이프 고정됐어요 — 소독포 덮을 준비 됐어요.
  chunks: Tape's secure / — we're ready / to drape / .
  goal: 1 · tag: 준비 보고 · icon: check
  why: Tape's secure로 고정 상태를 보고하고 we're ready to drape로 다음 단계가 가능함을 알려요.
  distractorsKo: ['테이프 고정됐어요 — 소독포 덮을 준비 거의 됐어요.', '테이프 고정됐어요 — 소독약 바를 준비 됐어요.']
  blank: secure ← ['sedated', 'secure', 'intubated', 'inflated']
  decoy: — we're out of
    decoy@0: — we're out of — we're ready to drape.
    decoy@1: Tape's secure — we're out of to drape.
    decoy@2: Tape's secure — we're ready — we're out of.
검토 B가 본 옛 값:
  en: Tape's secure — we're ready to drape.
  ko: 테이프 고정됐어요 — 소독포 덮을 준비 됐어요.
  chunks: Tape's secure / — we're ready / to drape / .
  goal: 1 · tag: 준비 보고 · icon: check
  why: Tape's secure로 고정 상태를 보고하고 we're ready to drape로 다음 단계가 가능함을 알려요.
  distractorsKo: ['테이프 고정됐어요 — 소독포 덮을 준비 거의 됐어요.', '테이프 고정됐어요 — 소독약 바를 준비 됐어요.']
  blank: secure ← ['white', 'secure', 'cheap', 'striped']
  decoy: — we're out of

### 뉘앙스 12·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-tape
    - w-secure
    - w-drape
    cue: 튜브를 테이프로 고정했고 소독포를 덮기 전이다. CRNA에게 어떻게 알릴까?
    scale:
    - I think the tape is on, but I haven't looked closely.
    - Tape is holding well — I'm ready to drape when you are.
    - The tape is on, so it should hold for the whole case.
    answerAt: 1
    why: 소독포를 덮으면 튜브와 테이프를 다시 보기 어려워요. 덮기 전에 직접 본 고정 상태를 알리고 덮는 시점은 CRNA에게 맞춰요. 자세히 안 봤다고 하거나 끝까지 괜찮을 거라고 보장하면 믿고 덮을 수 없어요.
    example: Tape is holding well — I'm ready to drape when you are.
    exKo: 테이프가 잘 붙어 있어요 — 말씀하시면 소독포를 덮을게요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-tape
    - w-secure
    - w-drape
    cue: 튜브를 테이프로 고정했고 소독포를 덮기 전이다. CRNA에게 어떻게 알릴까?
    scale:
    - I think the tape is on, but I haven't looked closely.
    - The tape is on, so it should hold for the whole case.
    - Tape is holding well — I'm ready to drape when you are.
    answerAt: 2
    why: 소독포를 덮으면 튜브와 테이프를 다시 보기 어려워요. 덮기 전에 직접 본 고정 상태를 알리고 덮는 시점은 CRNA에게 맞춰요. 자세히 안 봤다고 하거나 끝까지 괜찮을 거라고 보장하면 믿고 덮을 수 없어요.
    example: Tape is holding well — I'm ready to drape when you are.
    exKo: 테이프가 잘 붙어 있어요 — 말씀하시면 소독포를 덮을게요.

### order 12 — B와 다름
지금:
  ko 튜브 고정·커프 확인 4문장 순서 · why 눈금을 알리고 맞는지 확인받은 뒤 그 깊이에서 고정하고, 커프 압력을 알리고, 소독포를 덮기 전에 테이프를 확인해요.
  - The tube reads twenty-two at the lip — is that right? | 튜브가 입술 기준 22예요 — 맞나요? | 확인
  - With that confirmed, I'm securing the tube at twenty-two centimeters. | 확인됐으니 튜브를 22센티미터에서 고정하고 있어요 | 고정
  - With it secured, the cuff pressure reads within the safe range. | 고정했으니 커프 압력은 안전한 범위 안이에요 | 커프
  - With the cuff checked, let me confirm it's taped well before draping. | 커프를 확인했으니 소독포 덮기 전에 테이프가 잘 붙었는지 확인할게요 | 확인
검토 B가 본 옛 order:
  ko 튜브 고정·커프 확인 4문장 순서 · why CRNA가 정한 깊이를 확인하고, 그 깊이에서 고정한 뒤 커프 압력을 알리고, 소독포를 덮기 전에 테이프를 확인해요.
  - Twenty-two at the lip, just like you said. | 말씀하신 대로 입술 기준 22예요 | 깊이
  - So I'm securing the tube at twenty-two centimeters. | 그래서 튜브를 22센티미터에서 고정하고 있어요 | 고정
  - With it secured, the cuff pressure reads within the safe range. | 고정했으니 커프 압력은 안전한 범위 안이에요 | 커프
  - With the cuff checked, let me confirm it's taped well before draping. | 커프를 확인했으니 소독포 덮기 전에 테이프가 잘 붙었는지 확인할게요 | 확인

## 13. 소아 유도 보조
- persona: Nicole Adler (마취과 의사) · mood neutral · 온화하고 세심함 · 차분하게 협응한다 · role colleague
- tagline: We'll do an inhalation induction — help me keep the mask gentle on his face as he drifts off.
- brief: 소아 흡입 마취 유도를 보조하며 부드러운 마스크 적용과 안정을 지원하세요.
- goals: ['소아 흡입 유도를 부드럽게 보조한다', '소아 규격 장비를 준비하고 대기한다']
- keyPhrases: ["I'll hold the mask gently and keep him calm.", 'Ready with the pediatric tube and blade.', 'Watching his breathing as he goes under.']

### 13.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: I'll hold the mask gently and keep him calm.
  ko: 마스크를 부드럽게 잡고 아이를 차분하게 해 줄게요.
  chunks: I'll hold / the mask / gently / and keep him calm / .
  goal: 1 · tag: 아이 달래기 · icon: baby
  why: gently로 부드럽게 잡고 calm으로 아이가 안정되도록 한다는 두 가지를 함께 말해요.
  distractorsKo: ['마스크 향을 고르고 아이를 차분하게 해 줄게요.', '마스크를 부드럽게 잡고 아이 손을 잡아 줄게요.']
  blank: gently ← ['tightly', 'quickly', 'gently', 'loudly']
  decoy: and wave to him
    decoy@0: and wave to him the mask gently and keep him calm.
    decoy@1: I'll hold and wave to him gently and keep him calm.
    decoy@2: I'll hold the mask and wave to him and keep him calm.
    decoy@3: I'll hold the mask gently and wave to him.
검토 B가 본 옛 값:
  en: I'll hold the mask gently and keep him calm.
  ko: 마스크를 부드럽게 잡고 아이를 차분하게 해 줄게요.
  chunks: I'll hold / the mask gently / and keep him / calm / .
  goal: 1 · tag: 아이 달래기 · icon: baby
  why: gently로 부드럽게 잡고 calm으로 아이가 안정되도록 한다는 두 가지를 함께 말해요.
  distractorsKo: ['마스크 향을 고르고 아이를 차분하게 해 줄게요.', '마스크를 부드럽게 잡고 아이 손을 잡아 줄게요.']
  blank: gently ← ['tightly', 'quickly', 'gently', 'loudly']
  decoy: and wave to him

### 13.1 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Ready with the pediatric tube and blade.
  ko: 소아용 튜브와 블레이드는 준비됐어요.
  chunks: Ready with / the pediatric tube / and blade / .
  goal: 2 · tag: 기구 보고 · icon: scalpel
  why: Ready with로 문장을 열어 소아용 기구가 준비됐다고 먼저 알려요.
  distractorsKo: ['소아용 튜브와 블레이드는 준비 중이에요.', '소아용 튜브는 성인용보다 가늘어요.']
  blank: pediatric ← ['sedated', 'sutured', 'swollen', 'pediatric']
  decoy: the extra tube
    decoy@0: the extra tube the pediatric tube and blade.
    decoy@1: Ready with the extra tube and blade.
    decoy@2: Ready with the pediatric tube the extra tube.
검토 B가 본 옛 값:
  en: Ready with the pediatric tube and blade.
  ko: 소아용 튜브와 블레이드는 준비됐어요.
  chunks: Ready with / the pediatric tube / and blade / .
  goal: 2 · tag: 기구 보고 · icon: scalpel
  why: Ready with로 문장을 열어 소아용 기구가 준비됐다고 먼저 알려요.
  distractorsKo: ['소아용 튜브와 블레이드는 준비 중이에요.', '소아용 튜브는 성인용보다 가늘어요.']
  blank: pediatric ← ['musical', 'wooden', 'paper', 'pediatric']
  decoy: the extra tube

### 13.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Watching his breathing as he goes under.
  ko: 잠드는 동안 호흡을 지켜보고 있어요.
  chunks: Watching / his breathing / as he goes under / .
  goal: 1 · tag: 관찰 보고 · icon: monitor
  why: as he goes under로 잠드는 동안 계속 지켜본다는 시점을 알려요.
  distractorsKo: ['잠드는 동안 호흡이 얕아져요.', '잠드는 동안 아이 얼굴은 마스크로 덮여 있어요.']
  blank: breathing ← ['breathing', 'crying', 'sleeping', 'talking']
  decoy: as he sits
    decoy@0: as he sits his breathing as he goes under.
    decoy@1: Watching as he sits as he goes under.
    decoy@2: Watching his breathing as he sits.
검토 B가 본 옛 값:
  en: Watching his breathing as he goes under.
  ko: 잠드는 동안 호흡을 지켜보고 있어요.
  chunks: Watching his breathing / as he goes / under / .
  goal: 1 · tag: 관찰 보고 · icon: monitor
  why: as he goes under로 잠드는 동안 계속 지켜본다는 시점을 알려요.
  distractorsKo: ['잠드는 동안 호흡이 얕아져요.', '잠드는 동안 아이 얼굴은 마스크로 덮여 있어요.']
  blank: breathing ← ['breathing', 'crying', 'sleeping', 'talking']
  decoy: as he sits

### 13.4 — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo, blank
지금:
  en: Is it okay for his mom to stay right beside him?
  ko: 엄마가 바로 옆에 있어도 될까요?
  chunks: Is it okay / for his mom / to stay / right beside him / ?
  goal: 1 · tag: 보호자 질문 · icon: home
  why: Is it okay for로 허락을 구해, 보호자가 함께할지는 마취과 의사와 기관 방침에 맡겨요.
  distractorsKo: ['아빠가 바로 옆에 있어도 될까요?', '엄마가 바로 문 앞에 있어도 될까요?']
  blank: beside ← ['inside', 'above', 'beside', 'under']
  decoy: to read
    decoy@0: to read for his mom to stay right beside him?
    decoy@1: Is it okay to read to stay right beside him?
    decoy@2: Is it okay for his mom to read right beside him?
    decoy@3: Is it okay for his mom to stay to read?
검토 B가 본 옛 값:
  en: It's okay for his mom to stay right beside him.
  ko: 엄마가 바로 옆에 있어도 괜찮아요.
  chunks: It's okay / for his mom / to stay / right beside him / .
  goal: 1 · tag: 보호자 안내 · icon: home
  why: It's okay for로 허용한다는 말투이고 right beside him으로 바로 곁이라는 자리를 알려요. 보호자가 함께할지는 마취과와 기관 방침이 정해요.
  distractorsKo: ['엄마가 바로 문 앞에 있어도 괜찮아요.', '아빠가 바로 옆에 있어도 괜찮아요.']
  blank: beside ← ['behind', 'above', 'beside', 'under']
  decoy: to read

### order 13 — B와 다름
지금:
  ko 소아 유도 보조 4문장 순서 · why 엄마가 곁에 있어도 되는지 묻고, 마스크를 부드럽게 대도록 돕고, 풍선을 불게 해 달래며, 편안하게 잠든다고 알려요.
  - Is it okay for his mom to stay right beside him? | 엄마가 바로 옆에 있어도 될까요? | 질문
  - With his mom there, I'll help you keep the mask gentle. | 엄마가 있으니 마스크를 부드럽게 대도록 도와드릴게요 | 달래기
  - To help with that, let's have him blow up the balloon on the mask. | 그걸 돕도록 마스크에 달린 풍선을 불게 해요 | 놀이
  - He's drifting off nice and easy now. | 아이가 편안하게 스르르 잠들고 있어요 | 보고
검토 B가 본 옛 order:
  ko 소아 유도 보조 4문장 순서 · why 엄마가 곁에 있어도 된다고 알리고, 마스크를 부드럽게 대도록 돕고, 풍선을 불게 해 달래며, 편안하게 잠든다고 알려요.
  - It's okay for his mom to stay right beside him. | 엄마가 바로 옆에 있어도 괜찮아요 | 안내
  - With his mom there, I'll help you keep the mask gentle. | 엄마가 있으니 마스크를 부드럽게 대도록 도와드릴게요 | 달래기
  - To help with that, let's have him blow up the balloon on the mask. | 그걸 돕도록 마스크에 달린 풍선을 불게 해요 | 놀이
  - He's drifting off nice and easy now. | 아이가 편안하게 스르르 잠들고 있어요 | 보고

## 14. 후두마스크 대안 준비
- persona: Daniel Espinoza (마취과 의사) · mood worried · 대비적이고 신중함 · 백업 계획을 지시한다 · role colleague
- tagline: If the tube won't pass, I want an LMA ready as a backup — pull the right size for me.
- brief: 삽관 대안으로 후두마스크(LMA)를 규격에 맞게 준비해 대기하세요.
- goals: ['후두마스크를 규격에 맞게 준비한다', '삽관 대안으로 즉시 사용 가능하게 대기한다']
- keyPhrases: ['The correct-size LMA is ready and checked.', 'Cuff is tested and lubricated.', "I'll have it in your hand the moment you need it."]

### 14.0 (keyPhrase) — B와 다른 필드: blank
지금:
  en: The correct-size LMA is ready and checked.
  ko: 규격에 맞는 후두마스크가 준비되고 확인됐어요.
  chunks: The correct-size LMA / is ready / and checked / .
  goal: 1 · tag: 준비 보고 · icon: check
  why: ready and checked로 준비와 확인이 모두 끝났다는 것을 알려요.
  distractorsKo: ['규격 맞는 후두마스크가 준비됐고 확인 전이에요.', '후두마스크는 규격마다 들어가는 공기량이 달라요.']
  blank: checked ← ['checked', 'swallowed', 'inflamed', 'fractured']
  decoy: is on the tray
    decoy@0: is on the tray is ready and checked.
    decoy@1: The correct-size LMA is on the tray and checked.
    decoy@2: The correct-size LMA is ready is on the tray.
검토 B가 본 옛 값:
  en: The correct-size LMA is ready and checked.
  ko: 규격에 맞는 후두마스크가 준비되고 확인됐어요.
  chunks: The correct-size LMA / is ready / and checked / .
  goal: 1 · tag: 준비 보고 · icon: check
  why: ready and checked로 준비와 확인이 모두 끝났다는 것을 알려요.
  distractorsKo: ['규격 맞는 후두마스크가 준비됐고 확인 전이에요.', '후두마스크는 규격마다 들어가는 공기량이 달라요.']
  blank: checked ← ['checked', 'priced', 'framed', 'boxed']
  decoy: is on the tray

### 14.1 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Cuff is tested and lubricated.
  ko: 커프는 확인했고 윤활제도 발랐어요.
  chunks: Cuff / is tested / and lubricated / .
  goal: 1 · tag: 커프 보고 · icon: stetho
  why: tested and lubricated로 시험과 윤활을 모두 마쳤다는 뜻이에요.
  distractorsKo: ['커프는 확인했고 윤활제는 아직이에요.', '윤활제는 커프 뒷면에 발라요.']
  blank: lubricated ← ['labeled', 'lubricated', 'folded', 'wrapped']
  decoy: and blue
    decoy@0: and blue is tested and lubricated.
    decoy@1: Cuff and blue and lubricated.
    decoy@2: Cuff is tested and blue.
검토 B가 본 옛 값:
  en: Cuff is tested and lubricated.
  ko: 커프는 확인했고 윤활제도 발랐어요.
  chunks: Cuff is / tested / and lubricated / .
  goal: 1 · tag: 커프 보고 · icon: stetho
  why: tested and lubricated로 시험과 윤활을 모두 마쳤다는 뜻이에요.
  distractorsKo: ['커프는 확인했고 윤활제는 아직이에요.', '윤활제는 커프 뒷면에 발라요.']
  blank: lubricated ← ['labeled', 'lubricated', 'folded', 'wrapped']
  decoy: and blue

### 14.3 — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: Which size LMA do you want if the tube can't pass?
  ko: 튜브가 안 들어가면 어떤 사이즈의 후두마스크를 쓰시겠어요?
  chunks: Which size LMA / do you want / if the tube / can't pass / ?
  goal: 2 · tag: 사이즈 질문 · icon: speech
  why: Which size ... do you want로 사이즈는 마취과 의사가 고르게 하고, if the tube can't pass로 쓰게 될 상황을 밝혀요.
  distractorsKo: ['튜브가 안 들어가면 어떤 색깔의 후두마스크를 쓰시겠어요?', '후두경이 안 들어가면 어떤 사이즈의 후두마스크를 쓰시겠어요?']
  blank: LMA ← ['stapler', 'tourniquet', 'bedpan', 'LMA']
  decoy: Which color LMA
    decoy@0: Which color LMA do you want if the tube can't pass?
    decoy@1: Which size LMA Which color LMA if the tube can't pass?
    decoy@2: Which size LMA do you want Which color LMA can't pass?
    decoy@3: Which size LMA do you want if the tube Which color LMA?
검토 B가 본 옛 값:
  en: If the tube can't pass, the LMA is our backup plan.
  ko: 튜브가 안 들어가면 후두마스크가 예비 계획이에요.
  chunks: If the tube can't pass, / the LMA / is our / backup plan / .
  goal: 2 · tag: 대안 설명 · icon: compass
  why: If ... can't pass로 조건을 먼저 말하고 backup plan으로 대안임을 밝혀요.
  distractorsKo: ['후두마스크는 튜브 대신 인두에 놓는 기구예요.', '튜브가 안 들어가면 후두마스크를 바로 건네요.']
  blank: LMA ← ['clock', 'cuff', 'tray', 'LMA']
  decoy: usual size

### 14.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: I've got two backup sizes here just in case.
  ko: 만약을 대비해 예비 두 사이즈를 여기 뒀어요.
  chunks: I've got / two backup sizes / here / just in case / .
  goal: 1 · tag: 사이즈 보고 · icon: pushpin
  why: backup sizes와 just in case로 첫 사이즈가 맞지 않을 때를 대비해 뒀다는 것을 알려요.
  distractorsKo: ['만약을 대비해 예비 세 사이즈를 여기 뒀어요.', '만약을 대비해 예비 두 사이즈를 서랍에 뒀어요.']
  blank: sizes ← ['sizes', 'brands', 'colors', 'shifts']
  decoy: just in the box
    decoy@0: just in the box two backup sizes here just in case.
    decoy@1: I've got just in the box here just in case.
    decoy@2: I've got two backup sizes just in the box just in case.
    decoy@3: I've got two backup sizes here just in the box.
검토 B가 본 옛 값:
  en: I've got two sizes here just in case.
  ko: 만약을 대비해 두 사이즈를 여기 뒀어요.
  chunks: I've got / two sizes here / just in case / .
  goal: 1 · tag: 사이즈 보고 · icon: pushpin
  why: just in case로 쓰지 않을 수도 있지만 대비해 둔 것임을 알려요.
  distractorsKo: ['만약을 대비해 세 사이즈를 여기 뒀어요.', '만약을 대비해 두 사이즈를 서랍에 뒀어요.']
  blank: sizes ← ['sizes', 'brands', 'colors', 'shifts']
  decoy: just in the box

### order 14 — B와 다름
지금:
  ko 후두마스크 대안 준비 4문장 순서 · why 튜브가 안 들어갈 때 쓸 사이즈를 묻고, 말씀하신 사이즈가 준비·확인됐다고 한 뒤, 만약을 대비한 한 사이즈를 더 알리고, 필요한 순간에 건넨다고 해요.
  - Which size LMA do you want if the tube can't pass? | 튜브가 안 들어가면 어떤 사이즈의 후두마스크를 쓰시겠어요? | 질문
  - The size you asked for is ready and checked, with the cuff tested. | 말씀하신 사이즈는 준비되고 확인됐고 커프도 확인했어요 | 확인
  - Besides that one, I've got a second size here just in case. | 그것 말고도 만약을 대비해 한 사이즈 더 여기 뒀어요 | 예비
  - I'll have either one in your hand the moment you need it. | 필요한 순간에 어느 쪽이든 바로 손에 쥐어 드릴게요 | 건넴
검토 B가 본 옛 order:
  ko 후두마스크 대안 준비 4문장 순서 · why 튜브가 안 들어갈 때의 대안임을 알리고, 사이즈를 두 개 마련했다고 하고, 맞는 것의 준비와 확인을 보고한 뒤, 필요한 순간에 건넨다고 해요.
  - If the tube can't pass, the LMA is our backup plan. | 튜브가 안 들어가면 후두마스크가 예비 계획이에요 | 대안
  - I've got two sizes here just in case. | 만약을 대비해 두 사이즈를 여기 뒀어요 | 사이즈
  - The one that fits is ready and checked, with the cuff tested. | 맞는 것은 준비되고 확인됐고 커프도 확인했어요 | 확인
  - I'll have it in your hand the moment you need it. | 필요한 순간에 바로 손에 쥐어 드릴게요 | 건넴

## 15. 삽관 실패 저산소 — seed 바뀜, 전부 실음
- persona: Rachel Downing (마취과 의사) · mood panic · 신속하고 단호함 · 긴박하게 지시한다 · role colleague
- tagline: I can't intubate — go to the difficult airway algorithm and call for help.
- brief: 삽관 실패로 저산소가 진행되는 위기에서 어려운 기도 알고리즘 대응을 지원하세요.
- goals: ['삽관 실패와 저산소 위기를 인지한다', '어려운 기도 알고리즘과 자원을 신속히 동원한다']
- keyPhrases: ["I'm calling for the difficult airway cart and backup.", 'The LMA is ready if you want to rescue and reoxygenate with it.', 'Surgeon is alerted for a possible surgical airway.']
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 마취과 의사 · panic · 신속하고 단호함 · 긴박하게 지시한다
  - 옛 tagline: I can't intubate and his sats are dropping — go to the difficult airway algorithm and call for help.
  - 옛 keyPhrases: ["I'm calling for the difficult airway cart and backup.", "Let's rescue with an LMA while you reoxygenate.", 'Surgeon is alerted for a possible surgical airway.']

### 15.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm calling for the difficult airway cart and backup.
  ko: 어려운 기도 카트와 지원 인력을 부르고 있어요.
  chunks: I'm calling for / the difficult / airway cart / and backup / .
  goal: 2 · tag: 지원 요청 · icon: siren
  why: I'm calling for로 지금 부르는 중이라고 진행형으로 말하고 cart와 backup을 함께 불러요.
  distractorsKo: ['어려운 기도 카트와 지원 인력이 오는 데 시간이 걸려요.', '어려운 기도 카트에는 후두마스크가 있어요.']
  blank: cart ← ['table', 'shelf', 'cart', 'bed']
  decoy: the heavy
    decoy@0: the heavy the difficult airway cart and backup.
    decoy@1: I'm calling for the heavy airway cart and backup.
    decoy@2: I'm calling for the difficult the heavy and backup.
    decoy@3: I'm calling for the difficult airway cart the heavy.

### 15.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: The LMA is ready if you want to rescue and reoxygenate with it.
  ko: 후두마스크로 구조해서 산소화하실 수 있게 준비해 뒀어요.
  chunks: The LMA is ready / if you want / to rescue and reoxygenate / with it / .
  goal: 2 · tag: 구조 준비 · icon: check
  why: The LMA is ready로 기구가 준비됐다는 것만 알리고, if you want to로 그것으로 구조할지는 마취과 의사가 정하게 해요.
  distractorsKo: ['후두마스크로 구조해서 시간을 버실 수 있게 준비해 뒀어요.', '후두마스크는 성대 위쪽에 놓여서 산소를 넣어 줘요.']
  blank: reoxygenate ← ['cauterize', 'irrigate', 'sterilize', 'reoxygenate']
  decoy: with the tape
    decoy@0: with the tape if you want to rescue and reoxygenate with it.
    decoy@1: The LMA is ready with the tape to rescue and reoxygenate with it.
    decoy@2: The LMA is ready if you want with the tape with it.
    decoy@3: The LMA is ready if you want to rescue and reoxygenate with the tape.
검토 B가 본 옛 값:
  en: Let's rescue with an LMA while you reoxygenate.
  ko: 산소화하시는 동안 후두마스크로 구조해요.
  chunks: Let's rescue / with an LMA / while you reoxygenate / .
  goal: 2 · tag: 대안 제안 · icon: compass
  why: Let's로 함께 하자는 제안이고 while you reoxygenate로 산소화가 동시에 이뤄진다는 뜻이에요. 후두마스크를 쓸지는 마취과가 정해요.
  distractorsKo: ['후두마스크는 백 환기가 어려울 때 써요.', '삽관이 안 되니 후두마스크로 구조해요.']
  blank: reoxygenate ← ['celebrate', 'decorate', 'translate', 'reoxygenate']
  decoy: with a smile

### 15.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Surgeon is alerted for a possible surgical airway.
  ko: 외과적 기도 가능성 때문에 외과의에게 알렸어요.
  chunks: Surgeon / is alerted / for a possible surgical airway / .
  goal: 2 · tag: 외과의 알림 · icon: bell
  why: for a possible로 확정이 아니라 가능성이라서 미리 알려 둔다는 뜻이에요.
  distractorsKo: ['외과의에게 미리 알렸는데 답이 늦어요.', '외과적 기도는 목 앞쪽으로 기도를 확보해요.']
  blank: surgical ← ['surgical', 'nasal', 'oral', 'pediatric']
  decoy: is labeled
    decoy@0: is labeled is alerted for a possible surgical airway.
    decoy@1: Surgeon is labeled for a possible surgical airway.
    decoy@2: Surgeon is alerted is labeled.
검토 B가 본 옛 값:
  en: Surgeon is alerted for a possible surgical airway.
  ko: 외과적 기도 가능성 때문에 외과의에게 알렸어요.
  chunks: Surgeon is alerted / for a possible / surgical airway / .
  goal: 2 · tag: 외과의 알림 · icon: bell
  why: for a possible로 확정이 아니라 가능성이라서 미리 알려 둔다는 뜻이에요.
  distractorsKo: ['외과의에게 미리 알렸는데 답이 늦어요.', '외과적 기도는 목 앞쪽으로 기도를 확보해요.']
  blank: surgical ← ['surgical', 'nasal', 'oral', 'pediatric']
  decoy: for a simple

### 15.3 — B와 다른 필드: 없음
지금:
  en: Sats are dropping fast — we need help now.
  ko: 산소포화도가 빠르게 떨어져요 — 지금 도움이 필요해요.
  chunks: Sats are dropping fast / — we need / help / now / .
  goal: 1 · tag: 도움 요청 · icon: siren
  why: we need help now로 필요를 분명하게 말하고 now로 지금 바로임을 강조해요.
  distractorsKo: ['산소포화도는 손가락 끝 센서로 재서 보여 줘요.', '산소포화도가 낮으면 입술색이 파랗게 변해요.']
  blank: help ← ['rest', 'help', 'space', 'light']
  decoy: — we'll check
    decoy@0: — we'll check — we need help now.
    decoy@1: Sats are dropping fast — we'll check help now.
    decoy@2: Sats are dropping fast — we need — we'll check now.
    decoy@3: Sats are dropping fast — we need help — we'll check.

### 15.4 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: Second attempt failed — are we moving to plan B?
  ko: 두 번째 시도도 실패했어요 — 계획 B로 넘어갈까요?
  chunks: Second attempt / failed / — are we moving / to plan B / ?
  goal: 1 · tag: 계획 질문 · icon: compass
  why: 실패를 먼저 알리고 are we moving으로 물어, 계획을 바꾸는 결정은 마취과에 맡겨요.
  distractorsKo: ['세 번째 시도도 실패했어요 — 계획 B로 넘어갈까요?', '두 번째 시도도 실패했어요 — 산소포화도가 떨어지고 있어요.']
  blank: Second ← ['Third', 'Fourth', 'Second', 'Fifth']
  decoy: — are we draping
    decoy@0: — are we draping failed — are we moving to plan B?
    decoy@1: Second attempt — are we draping — are we moving to plan B?
    decoy@2: Second attempt failed — are we draping to plan B?
    decoy@3: Second attempt failed — are we moving — are we draping?
검토 B가 본 옛 값:
  en: Second attempt failed, so we move to plan B.
  ko: 두 번째 시도도 실패해서 계획 B로 넘어가요.
  chunks: Second attempt failed, / so we move / to plan / B / .
  goal: 1 · tag: 계획 전환 · icon: compass
  why: so로 앞 시도의 실패가 다음 단계로 가는 이유임을 밝혀요. 계획을 바꾸는 결정은 마취과가 해요.
  distractorsKo: ['산소포화도가 떨어져서 계획 B로 넘어가요.', '첫 번째 시도도 실패해서 계획 B로 넘어가요.']
  blank: Second ← ['Third', 'Fourth', 'Second', 'Fifth']
  decoy: to the lab

### 15.5 — B와 다른 필드: 없음
지금:
  en: I'm getting the crash cart just in case.
  ko: 만약을 대비해 응급 카트를 가져올게요.
  chunks: I'm getting / the crash cart / just in case / .
  goal: 2 · tag: 카트 준비 · icon: siren
  why: just in case로 쓰지 않을 수도 있지만 대비해 가져온다는 뜻이에요.
  distractorsKo: ['심정지에 대비해 응급 카트를 가져올게요.', '응급 카트엔 제세동기와 약이 들었어요.']
  blank: crash ← ['linen', 'meal', 'bed', 'crash']
  decoy: just for show
    decoy@0: just for show the crash cart just in case.
    decoy@1: I'm getting just for show just in case.
    decoy@2: I'm getting the crash cart just for show.

### 뉘앙스 15·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-call
    - w-help
    - w-cart
    cue: 삽관이 실패하고 산소포화도가 떨어지는 위기다. 도움과 카트를 어떻게 부를까?
    scale:
    - Does anyone have a spare moment to help us in here?
    - I need some help in here whenever someone is free.
    - I need the difficult airway cart and extra hands in here now.
    answerAt: 2
    why: 위기에서는 필요한 것과 급함을 짧고 분명하게 불러요. 머뭇거리는 말로는 사람이 오지 않고, 한가할 때 오라는 말로는 무엇이 급한지 전해지지 않아요.
    example: I need the difficult airway cart and extra hands in here now.
    exKo: 어려운 기도 카트와 일손이 지금 필요해요.

### 뉘앙스 15·1 context — B와 같음
지금:
    kind: context
    words:
    - w-help
    word: help
    ko: 도움
    scenes:
    - who: 마취과 의사에게 (위기)
      icon: speech
      en: I'm calling for help and the difficult airway cart.
      ok: true
    - who: 마취 기록
      icon: board
      en: Help called; difficult airway cart brought into the room.
      ok: true
    - who: 마취과 의사에게 (위기)
      icon: speech
      en: If it's convenient, I was wondering whether I might call for some help.
      ok: false
      fix: Calling for help now.
    why: 뜻은 셋 다 도움을 청한다는 거예요. 위기에서 동료에게 공손하게 에둘러 말하면 시간이 새요. 지금 부른다고 짧고 분명하게 말해요.

### 뉘앙스 15·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-surgeon
    - w-alert
    - w-possible
    who: 순회간호사 → 마취과 의사 · 외과의 알림
    icon: speech
    before:
    - ''
    - Nothing's decided yet, so I won't bother the surgeon.
    - ''
    options:
    - Nothing's decided yet, so I won't bother the surgeon.
    - I told the surgeon to start cutting right away.
    - I've let the surgeon know a surgical airway may be needed.
    answer: I've let the surgeon know a surgical airway may be needed.
    notes:
      Nothing's decided yet, so I won't bother the surgeon.: 결정이 나지 않았다며 미루면 필요할 때 외과의가 준비할 시간이 없다.
      I told the surgeon to start cutting right away.: 시작을 지시하는 말이라 마취과의 결정을 넘는다.
      I've let the surgeon know a surgical airway may be needed.: 가능성을 미리 알려 외과의가 준비하게 하고 결정은 마취과에 남긴다.
    why: 외과적 기도 가능성은 미리 외과의에게 알려야 준비할 시간이 생겨요. 결정되지 않았다며 미루면 필요할 때 늦고, 시작하라고 지시하면 마취과의 결정을 넘어요. 알리는 것까지가 간호사의 몫이에요.
    ko: 외과적 기도가 필요할 수 있다고 외과의에게 알렸어요

### order 15 — B와 같음
지금:
  ko 삽관 실패 저산소 4문장 순서 · why 산소포화도가 떨어져 도움이 필요하다고 알리고, 그래서 카트와 지원 인력을 부르고, 외과의에게 미리 알린 뒤, 외과의가 올 때까지 후두마스크를 들고 대기해요.
  - Sats are dropping fast — we need help now. | 산소포화도가 빠르게 떨어져요 — 지금 도움이 필요해요 | 상황
  - So I'm calling for the difficult airway cart and backup. | 그래서 어려운 기도 카트와 지원 인력을 부르고 있어요 | 호출
  - With help coming, the surgeon is alerted for a possible surgical airway. | 도움이 오는 중이라 외과적 기도 가능성 때문에 외과의에게 알렸어요 | 알림
  - Until the surgeon gets here, I'm holding the LMA ready for you. | 외과의가 올 때까지 후두마스크를 들고 대기할게요 | 대기

## 16. 흡인 발생 대응
- persona: Kyle Barnett (마취과 의사) · mood panic · 빠르고 결단력 있음 · 짧게 지시한다 · role colleague
- tagline: He aspirated — turn him to the side, deep suction now, and let's protect that airway.
- brief: 유도 중 흡인이 발생한 상황에서 체위 변경과 흡인, 기도 보호를 지원하세요.
- goals: ['흡인 발생을 인지하고 즉시 흡인한다', '기도를 보호하고 삽관을 지원한다']
- keyPhrases: ['Suctioning the airway deeply right now.', 'Turning his head to the side to clear it.', "Ready to secure the airway as soon as it's clear."]

### 16.0 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Suctioning the airway deeply right now.
  ko: 지금 바로 기도를 깊이 흡인하고 있어요.
  chunks: Suctioning the airway / deeply / right now / .
  goal: 1 · tag: 흡인 대응 · icon: siren
  why: right now로 지금 바로임을 강조하고 deeply로 깊이 흡인하는 정도를 알려요.
  distractorsKo: ['기도를 깊이 흡인해도 계속 나와요.', '기도를 깊이 흡인할 땐 카테터를 써요.']
  blank: airway ← ['airway', 'ankle', 'knee', 'elbow']
  decoy: from the side
    decoy@0: from the side deeply right now.
    decoy@1: Suctioning the airway from the side right now.
    decoy@2: Suctioning the airway deeply from the side.
검토 B가 본 옛 값:
  en: Suctioning the airway deeply right now.
  ko: 지금 바로 기도를 깊이 흡인하고 있어요.
  chunks: Suctioning the airway / deeply / right now / .
  goal: 1 · tag: 흡인 대응 · icon: siren
  why: right now로 지금 바로임을 강조하고 deeply로 깊이 흡인하는 정도를 알려요.
  distractorsKo: ['기도를 깊이 흡인해도 계속 나와요.', '기도를 깊이 흡인할 땐 카테터를 써요.']
  blank: airway ← ['airway', 'pillow', 'blanket', 'elbow']
  decoy: from the side

### 16.1 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Turning his head to the side to clear it.
  ko: 기도가 비워지도록 고개를 옆으로 돌리고 있어요.
  chunks: Turning / his head / to the side / to clear it / .
  goal: 1 · tag: 체위 조정 · icon: run
  why: to the side로 방향을 말하고 to clear it으로 목적을 밝혀요.
  distractorsKo: ['입 안이 잘 보이도록 고개를 옆으로 돌리고 있어요.', '옆으로 돌리면 분비물이 입 밖으로 흘러요.']
  blank: side ← ['front', 'side', 'wall', 'foot']
  decoy: to see it
    decoy@0: to see it his head to the side to clear it.
    decoy@1: Turning to see it to the side to clear it.
    decoy@2: Turning his head to see it to clear it.
    decoy@3: Turning his head to the side to see it.
검토 B가 본 옛 값:
  en: Turning his head to the side to clear it.
  ko: 머리를 옆으로 돌려서 없애 볼게요.
  chunks: Turning / his head / to the side / to clear it / .
  goal: 1 · tag: 체위 조정 · icon: run
  why: to the side로 방향을 말하고 to clear it으로 목적을 밝혀요.
  distractorsKo: ['머리를 옆으로 돌려서 닦아 볼게요.', '옆으로 돌리면 분비물이 입 밖으로 흘러요.']
  blank: side ← ['front', 'side', 'wall', 'foot']
  decoy: to see it

### 16.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo, blank
지금:
  en: I'm suctioning deep right now to get out what he aspirated.
  ko: 기도로 넘어간 걸 빼내려고 지금 깊이 흡인하고 있어요.
  chunks: I'm suctioning deep / right now / to get out / what he aspirated / .
  goal: 1 · tag: 흡인 보고 · icon: siren
  why: I'm suctioning으로 지금 하는 일을 먼저 알리고, to get out what he aspirated로 무엇을 빼내는지 붙여요.
  distractorsKo: ['기도로 넘어간 걸 빼내려고 지금 고개를 옆으로 돌리고 있어요.', '입에 고인 걸 빼내려고 지금 깊이 흡인하고 있어요.']
  blank: suctioning ← ['wiping', 'drying', 'stapling', 'suctioning']
  decoy: from the left side
    decoy@0: from the left side right now to get out what he aspirated.
    decoy@1: I'm suctioning deep from the left side to get out what he aspirated.
    decoy@2: I'm suctioning deep right now from the left side what he aspirated.
    decoy@3: I'm suctioning deep right now to get out from the left side.
검토 B가 본 옛 값:
  en: He aspirated — I'm suctioning deep right now.
  ko: 흡인이 발생했어요 — 지금 깊이 흡인하고 있어요.
  chunks: He aspirated / — I'm suctioning / deep right now / .
  goal: 1 · tag: 흡인 보고 · icon: siren
  why: He aspirated로 일어난 일을 먼저 알리고 I'm suctioning으로 하는 일을 이어 말해요.
  distractorsKo: ['흡인이 발생했어요 — 숨소리가 거칠어요.', '흡인이 발생했어요 — 위 내용물이 폐로 들어갔어요.']
  blank: suctioning ← ['wiping', 'drying', 'rinsing', 'suctioning']
  decoy: from the left side

### 16.5 — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo, blank
지금:
  en: The airway looks clear now — it's your call when to secure it.
  ko: 이제 기도가 깨끗해 보여요 — 고정할 때는 정해 주세요.
  chunks: The airway / looks clear now / — it's your call / when to secure it / .
  goal: 2 · tag: 시점 맡기기 · icon: lock
  why: looks clear로 본 것을 알리고, it's your call로 기도를 고정할 때는 마취과 의사에게 맡겨요.
  distractorsKo: ['이제 기도가 깨끗해 보여요 — 고정할 깊이는 정해 주세요.', '이제 입 안이 깨끗해 보여요 — 고정할 때는 정해 주세요.']
  blank: clear ← ['dry', 'clear', 'short', 'sterile']
  decoy: The monitor
    decoy@0: The monitor looks clear now — it's your call when to secure it.
    decoy@1: The airway The monitor — it's your call when to secure it.
    decoy@2: The airway looks clear now The monitor when to secure it.
    decoy@3: The airway looks clear now — it's your call The monitor.
검토 B가 본 옛 값:
  en: The airway looks clear, so let's secure it.
  ko: 기도가 깨끗해 보이니 고정해요.
  chunks: The airway / looks clear, / so let's secure it / .
  goal: 2 · tag: 고정 제안 · icon: lock
  why: looks clear로 눈으로 본 판단이고 so let's secure it으로 다음 행동을 제안해요.
  distractorsKo: ['깨끗지 않아 보여 흡인해요.', '튜브가 준비됐으니 고정해요.']
  blank: clear ← ['dry', 'clear', 'short', 'tight']
  decoy: The monitor

### 뉘앙스 16·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-suction
    - w-deep
    - w-airway
    cue: 유도 중 환자가 토해서 기도로 넘어갔다. 마취과 의사가 흡인을 요청한다. 간호사는 어떻게 답할까?
    scale:
    - I'm suctioning now and I'll tell you what comes up.
    - I'm suctioning, and I'll decide when he's clear to intubate.
    - I'm suctioning and treating his lungs at the same time.
    answerAt: 0
    why: 위기에서도 무엇을 하는지와 보이는 것을 짧게 알려야 팀이 같은 그림을 봐요. 삽관할 때를 정하거나 폐 치료까지 스스로 맡겠다고 하면 마취과의 판단을 넘어요.
    example: I'm suctioning now and I'll tell you what comes up.
    exKo: 지금 흡인하고 있고, 올라오는 것을 알려 드릴게요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-suction
    - w-deep
    - w-airway
    cue: 유도 중 환자가 토해서 기도로 넘어갔다. 마취과 의사가 흡인을 요청한다. 간호사는 어떻게 답할까?
    scale:
    - I'm suctioning now and I'll tell you what comes up.
    - I'm suctioning and I'll turn him onto his side myself.
    - I'm suctioning and treating his lungs at the same time.
    answerAt: 0
    why: 위기에서도 무엇을 하는지와 보이는 것을 짧게 알려야 팀이 같은 그림을 봐요. 체위 변경이나 폐 치료까지 스스로 맡겠다고 하면 마취과의 판단을 넘어요.
    example: I'm suctioning now and I'll tell you what comes up.
    exKo: 지금 흡인하고 있고, 올라오는 것을 알려 드릴게요.

### 뉘앙스 16·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-turn
    - w-side
    - w-clear
    who: 순회간호사 → 마취과 의사 · 흡인 중
    icon: speech
    before:
    - ''
    - Don't worry, it's probably nothing serious.
    - ''
    options:
    - Suction is going and his head is to the side — it's still clearing.
    - Don't worry, it's probably nothing serious.
    - I'll start treating his lungs myself once it's clear.
    answer: Suction is going and his head is to the side — it's still clearing.
    notes:
      Suction is going and his head is to the side — it's still clearing.: 요청받은 흡인과 고개 돌리기를 하고 있다고 알리고, 아직 비워지는 중이라고 본 것을 말한다.
      Don't worry, it's probably nothing serious.: 보이는 것을 알리지 않고 별일 아니라고 넘겨 위기가 가볍게 들린다.
      I'll start treating his lungs myself once it's clear.: 폐 치료를 혼자 시작하겠다는 말이라 마취과의 몫을 넘는다.
    why: 흡인이 일어나면 간호사는 요청받은 대로 흡인하고 고개를 옆으로 돌려 두며, 하는 일과 보이는 것을 소리 내어 알려요. 별일 아니라며 줄여 말하면 위기가 가볍게 들리고, 폐 치료를 스스로 시작하면 마취과의 판단을 넘어요.
    ko: 흡인 중이고 고개는 옆으로 돌려 뒀어요 — 아직 비워지는 중이에요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-turn
    - w-side
    - w-clear
    who: 순회간호사 → 마취과 의사 · 흡인 중
    icon: speech
    before:
    - ''
    - Don't worry, it's probably nothing serious.
    - ''
    options:
    - I'm suctioning now — tell me when you want him turned.
    - Don't worry, it's probably nothing serious.
    - I'll turn him onto his side and start treating the lungs myself.
    answer: I'm suctioning now — tell me when you want him turned.
    notes:
      I'm suctioning now — tell me when you want him turned.: 하는 일을 알리고 돌려 눕히는 시점은 마취과의 지시를 기다린다.
      Don't worry, it's probably nothing serious.: 별일 아니라고 안심시키는 말이라 위기 상황을 축소한다.
      I'll turn him onto his side and start treating the lungs myself.: 체위 변경과 폐 치료를 혼자 정하는 말이라 마취과의 몫을 넘는다.
    why: 흡인이 일어났을 때 간호사는 흡인하면서 무엇을 할지 마취과의 지시를 기다려요. 별일 아니라며 줄여 말하면 위기가 가볍게 들리고, 직접 눕혀 치료를 시작하면 판단을 넘어요.
    ko: 지금 흡인하고 있어요 — 돌려 눕히실 때 말씀해 주세요

### order 16 — B와 다름
지금:
  ko 흡인 발생 대응 4문장 순서 · why 넘어간 것을 빼내려고 깊이 흡인한다고 알리고, 그동안 고개를 옆으로 돌려 두고, 깨끗해지면 기도 고정을 돕겠다고 한 뒤, 깨끗해 보이자 튜브와 테이프가 준비됐다고 알려요.
  - I'm suctioning deep right now to get out what he aspirated. | 기도로 넘어간 걸 빼내려고 지금 깊이 흡인하고 있어요 | 보고
  - While I suction, I've got his head turned to the side. | 흡인하는 동안 고개를 옆으로 돌려 뒀어요 | 체위
  - Once it's clear, I'm ready to help you secure the airway. | 깨끗해지면 기도 고정을 도울 준비 됐어요 | 도움
  - It looks clear now — the tube and tape are ready for you. | 이제 깨끗해 보여요 — 튜브와 테이프 준비됐어요 | 준비
검토 B가 본 옛 order:
  ko 흡인 발생 대응 4문장 순서 · why 흡인이 일어난 것을 알리고 깊이 흡인하며, 그동안 머리를 옆으로 돌려 두고, 깨끗해지면 기도 고정을 돕겠다고 한 뒤, 깨끗해 보이자 튜브와 테이프가 준비됐다고 알려요.
  - He aspirated — I'm suctioning deep right now. | 흡인이 발생했어요 — 지금 깊이 흡인하고 있어요 | 보고
  - While I suction, I've got his head turned to the side. | 흡인하는 동안 머리를 옆으로 돌려 뒀어요 | 체위
  - Once it's clear, I'm ready to help you secure the airway. | 깨끗해지면 기도 고정을 도울 준비 됐어요 | 도움
  - It looks clear now — the tube and tape are ready for you. | 이제 깨끗해 보여요 — 튜브와 테이프 준비됐어요 | 준비

## 17. 유도 중 아나필락시스 — seed 바뀜, 전부 실음
- persona: Sofia Marino (마취과 의사) · mood panic · 침착하나 다급함 · 긴박하게 지시한다 · role colleague
- tagline: This looks like anaphylaxis — get epinephrine and stop the agent.
- brief: 유도 중 발생한 아나필락시스를 인지하고 원인 약물 중단과 epinephrine를 지원하세요.
- goals: ['유도 중 아나필락시스를 즉시 인지한다', '원인 약물 중단과 epinephrine를 지원한다']
- keyPhrases: ['Stopping the suspected agent immediately.', 'Epinephrine and fluids are ready to go.', "I'm calling for help and the crash cart."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 마취과 의사 · panic · 침착하나 다급함 · 긴박하게 지시한다
  - 옛 tagline: He's crashing right after the drugs — this looks like anaphylaxis, get epinephrine and stop the agent.

### 17.0 (keyPhrase) — B와 다른 필드: why
지금:
  en: Stopping the suspected agent immediately.
  ko: 의심되는 약제를 즉시 중단할게요.
  chunks: Stopping / the suspected agent / immediately / .
  goal: 2 · tag: 약제 중단 · icon: siren
  why: Stopping과 immediately로 요청받은 대로 의심되는 약제를 바로 멈춘다는 뜻을 알려요.
  distractorsKo: ['혈압 때문에 약제를 즉시 끊을게요.', '의심되는 약제는 투약 기록에서 찾아요.']
  blank: suspected ← ['spare', 'final', 'suspected', 'unused']
  decoy: by hand
    decoy@0: by hand the suspected agent immediately.
    decoy@1: Stopping by hand immediately.
    decoy@2: Stopping the suspected agent by hand.
검토 B가 본 옛 값:
  en: Stopping the suspected agent immediately.
  ko: 의심되는 약제를 즉시 중단할게요.
  chunks: Stopping / the suspected agent / immediately / .
  goal: 2 · tag: 약제 중단 · icon: siren
  why: Stopping과 immediately로 의심되는 약제를 지체 없이 멈춘다는 뜻이에요. 중단할 약제는 마취과가 정해요.
  distractorsKo: ['혈압 때문에 약제를 즉시 끊을게요.', '의심되는 약제는 투약 기록에서 찾아요.']
  blank: suspected ← ['spare', 'final', 'suspected', 'unused']
  decoy: by hand

### 17.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Epinephrine and fluids are ready to go.
  ko: 에피네프린과 수액이 바로 갈 준비 됐어요.
  chunks: Epinephrine and fluids / are ready / to go / .
  goal: 2 · tag: 약 준비 보고 · icon: pill
  why: ready to go로 바로 쓸 수 있는 상태임을 알려요.
  distractorsKo: ['에피네프린과 수액이 준비 중이에요.', '에피네프린은 아나필락시스에 쓰는 약이에요.']
  blank: ready ← ['empty', 'expired', 'mixed', 'ready']
  decoy: are in the fridge
    decoy@0: are in the fridge are ready to go.
    decoy@1: Epinephrine and fluids are in the fridge to go.
    decoy@2: Epinephrine and fluids are ready are in the fridge.

### 17.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm calling for help and the crash cart.
  ko: 도움과 응급 카트를 부르고 있어요.
  chunks: I'm calling / for help / and the crash cart / .
  goal: 1 · tag: 지원 요청 · icon: siren
  why: calling for help and the crash cart로 사람과 장비를 함께 부르고 있다는 뜻이에요.
  distractorsKo: ['도움과 카트를 불렀는데 답이 없어요.', '응급 카트엔 에피네프린이 있어요.']
  blank: crash ← ['crash', 'supply', 'trash', 'laundry']
  decoy: with a smile
    decoy@0: with a smile for help and the crash cart.
    decoy@1: I'm calling with a smile and the crash cart.
    decoy@2: I'm calling for help with a smile.

### 17.3 — B와 다른 필드: blank
지금:
  en: His pressure crashed right after the drugs.
  ko: 약물 직후 혈압이 급격히 떨어졌어요.
  chunks: His pressure crashed / right after / the drugs / .
  goal: 1 · tag: 상황 보고 · icon: chartup
  why: right after the drugs로 약물과 혈압 저하의 시간 관계를 알려 원인 단서를 줘요.
  distractorsKo: ['약물 직후 혈압이 거의 안 잡혀요.', '약물 직후 맥박도 빨라졌어요.']
  blank: drugs ← ['rehab', 'drugs', 'tests', 'scan']
  decoy: The monitor beeped
    decoy@0: The monitor beeped right after the drugs.
    decoy@1: His pressure crashed The monitor beeped the drugs.
    decoy@2: His pressure crashed right after The monitor beeped.
검토 B가 본 옛 값:
  en: His pressure crashed right after the drugs.
  ko: 약물 직후 혈압이 급격히 떨어졌어요.
  chunks: His pressure crashed / right after / the drugs / .
  goal: 1 · tag: 상황 보고 · icon: chartup
  why: right after the drugs로 약물과 혈압 저하의 시간 관계를 알려 원인 단서를 줘요.
  distractorsKo: ['약물 직후 혈압이 거의 안 잡혀요.', '약물 직후 맥박도 빨라졌어요.']
  blank: drugs ← ['music', 'drugs', 'tests', 'scan']
  decoy: The monitor beeped

### 17.4 — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo
지금:
  en: Understood — we're treating this as anaphylaxis.
  ko: 알겠습니다 — 아나필락시스로 대응할게요.
  chunks: Understood / — we're treating this / as anaphylaxis / .
  goal: 1 · tag: 복창 수용 · icon: check
  why: Understood로 마취과의 판단을 받았다고 알리고, we're treating this as로 팀이 들어갈 대응을 복창해요.
  distractorsKo: ['혈압이 낮아요 — 아나필락시스로 대응할게요.', '아나필락시스는 혈압을 크게 낮춰요.']
  blank: anaphylaxis ← ['dehydration', 'pneumonia', 'anaphylaxis', 'infection']
  decoy: on the screen
    decoy@0: on the screen — we're treating this as anaphylaxis.
    decoy@1: Understood on the screen as anaphylaxis.
    decoy@2: Understood — we're treating this on the screen.
검토 B가 본 옛 값:
  en: This looks like anaphylaxis to me.
  ko: 이건 아나필락시스처럼 보여요.
  chunks: This looks like / anaphylaxis / to me / .
  goal: 1 · tag: 판단 보고 · icon: magnify
  why: looks like ... to me로 확정이 아니라 자신의 판단이라는 말투예요.
  distractorsKo: ['아나필락시스는 알레르기예요.', '아나필락시스는 혈압을 낮춰요.']
  blank: anaphylaxis ← ['dehydration', 'pneumonia', 'anaphylaxis', 'infection']
  decoy: on the screen

### 17.5 — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: Here's the epinephrine you asked for.
  ko: 요청하신 에피네프린 여기 있어요.
  chunks: Here's / the epinephrine / you asked for / .
  goal: 2 · tag: 약 건넴 · icon: handshake2
  why: Here's로 건네며 you asked for를 붙여, 요청받은 약을 손에 넘기는 것까지가 내 일임이 드러나요.
  distractorsKo: ['혈압용 에피네프린 여기 있어요.', '방금 에피네프린을 요청하셨어요.']
  blank: asked ← ['swabbed', 'splinted', 'draped', 'asked']
  decoy: you labeled
    decoy@0: you labeled the epinephrine you asked for.
    decoy@1: Here's you labeled you asked for.
    decoy@2: Here's the epinephrine you labeled.
검토 B가 본 옛 값:
  en: Epinephrine is going in now.
  ko: 에피네프린이 지금 들어가요.
  chunks: Epinephrine / is going in / now / .
  goal: 2 · tag: 약 투여 · icon: pill
  why: now로 지금 들어간다는 시점을 알려요. 에피네프린을 줄지와 용량은 마취과가 정해요.
  distractorsKo: ['에피네프린은 라인으로 가요.', '에피네프린은 정맥으로 들어가요.']
  blank: now ← ['again', 'twice', 'first', 'now']
  decoy: is on the cart

### 뉘앙스 17·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-epinephrine
    - w-ready
    - w-cart
    cue: 마취과 의사가 아나필락시스를 의심한다. 간호사가 에피네프린 준비를 어떻게 알릴까?
    scale:
    - I'll look for epinephrine if you ask for it.
    - Epinephrine and fluids are at your side, ready for you.
    - I'm giving the epinephrine now, since he's crashing.
    answerAt: 1
    why: 에피네프린 투여는 마취과가 결정하고 해요. 간호사는 약과 수액을 바로 쓸 수 있게 옆에 두고 말로 알려요. 요청을 기다렸다가 찾으면 늦고, 알아서 주입하면 월권이에요.
    example: Epinephrine and fluids are at your side, ready for you.
    exKo: 에피네프린과 수액이 옆에 준비돼 있어요.

### 뉘앙스 17·1 context — B와 같음
지금:
    kind: context
    words:
    - w-anaphylaxis
    word: anaphylaxis
    ko: 아나필락시스
    scenes:
    - who: 마취과 의사에게 (위기)
      icon: speech
      en: Could this be anaphylaxis? I have epinephrine and fluids ready.
      ok: true
    - who: 보호자에게 (설명)
      icon: me
      en: He had anaphylaxis with hemodynamic collapse after induction.
      ok: false
      fix: He had a severe allergic reaction after the medicine, and the team is treating it.
    - who: 마취 기록
      icon: board
      en: Anaphylaxis suspected after induction; epinephrine given by anesthesia.
      ok: true
    why: 뜻은 셋 다 아나필락시스예요. 동료와 기록에는 이 말이 정확하지만, 보호자에게 혈역학 허탈 같은 말을 붙이면 알아듣지 못해요. 보호자에게는 약 때문에 심한 알레르기 반응이 있었다고 쉽게 알려요.

### 뉘앙스 17·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-stop
    - w-epinephrine
    who: 순회간호사 → 마취과 의사 · 아나필락시스 의심 시
    icon: speech
    before:
    - ''
    - It's probably just a rash, so let's wait and watch.
    - ''
    options:
    - I'm giving the epinephrine myself right now.
    - Stopping the suspected drug now — how much epinephrine do you want?
    - It's probably just a rash, so let's wait and watch.
    answer: Stopping the suspected drug now — how much epinephrine do you want?
    notes:
      I'm giving the epinephrine myself right now.: 에피네프린 투여를 혼자 정하는 말이라 마취과의 몫을 넘는다.
      Stopping the suspected drug now — how much epinephrine do you want?: 의심 약은 바로 멈췄다고 알리고, 에피네프린 용량은 마취과에 물어 준비한다.
      It's probably just a rash, so let's wait and watch.: 발진으로 단정하고 지켜보자는 말이라 의심 약을 멈추는 첫 단계가 늦어진다.
    why: 아나필락시스가 의심되면 의심 약을 바로 멈추는 것이 첫 단계예요. 간호사는 멈췄다고 알리고 에피네프린 용량을 물어 준비해요. 에피네프린 용량과 투여는 마취과 의사가 정해요. 단순 발진이라며 미루면 늦고, 직접 에피네프린을 주면 월권이에요.
    ko: 의심 약을 지금 멈추고 있어요 — 에피네프린은 얼마나 쓰실까요?
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-stop
    - w-epinephrine
    who: 순회간호사 → 마취과 의사 · 아나필락시스 의심 시
    icon: speech
    before:
    - ''
    - It's probably just a rash, so let's wait and watch.
    - ''
    options:
    - I'm stopping the drug myself and giving epinephrine now.
    - I'll bring epinephrine and fluids now — tell me what to stop.
    - It's probably just a rash, so let's wait and watch.
    answer: I'll bring epinephrine and fluids now — tell me what to stop.
    notes:
      I'm stopping the drug myself and giving epinephrine now.: 약을 끊고 주입하는 일을 혼자 정하는 말이라 마취과의 결정을 넘는다.
      I'll bring epinephrine and fluids now — tell me what to stop.: 약과 수액을 가져오고, 무엇을 멈출지는 마취과에 묻는다.
      It's probably just a rash, so let's wait and watch.: 단순 발진이라며 지켜보자는 말이라 처치가 늦어진다.
    why: 아나필락시스가 의심될 때 원인 약을 멈추고 에피네프린을 쓰는 결정은 마취과가 해요. 간호사는 약과 수액을 가져오고 무엇을 멈출지 묻고 기다려요. 단순 발진이라며 미루면 늦고, 스스로 약을 끊고 주입하면 월권이에요.
    ko: 에피네프린과 수액을 가져올게요 — 멈출 것을 말씀해 주세요

### order 17 — B와 다름
지금:
  ko 유도 중 아나필락시스 4문장 순서 · why 혈압이 급락했다고 알리고, 도움과 카트를 부르고, 에피네프린과 수액을 준비한 뒤, 요청받은 에피네프린을 건네요.
  - His pressure crashed right after the drugs. | 약물 직후 혈압이 급격히 떨어졌어요 | 상황
  - So I'm calling for help and the crash cart. | 그래서 도움과 응급 카트를 부르고 있어요 | 호출
  - Until they arrive, epinephrine and fluids are ready to go. | 올 때까지 에피네프린과 수액은 바로 갈 준비 됐어요 | 준비
  - Here's the epinephrine you asked for. | 요청하신 에피네프린 여기 있어요 | 건넴
검토 B가 본 옛 order:
  ko 유도 중 아나필락시스 4문장 순서 · why 약물 직후 혈압이 떨어졌다고 알리고, 그래서 도움과 카트를 부르고, 올 때까지 에피네프린과 수액을 준비해 둔 뒤, 에피네프린이 들어간다고 알려요.
  - His pressure crashed right after the drugs. | 약물 직후 혈압이 급격히 떨어졌어요 | 상황
  - So I'm calling for help and the crash cart. | 그래서 도움과 응급 카트를 부르고 있어요 | 호출
  - Until they arrive, epinephrine and fluids are ready to go. | 올 때까지 에피네프린과 수액은 바로 갈 준비 됐어요 | 준비
  - Epinephrine is going in now. | 에피네프린이 지금 들어가요 | 투여

## 18. 후두경련 발생 — seed 바뀜, 전부 실음
- persona: Brian Tucker (마취과 의사) · mood panic · 신속하고 집중적 · 긴박하게 지시한다 · role colleague
- tagline: He's laryngospasming — a hundred percent oxygen, positive pressure, jaw thrust, and draw up succinylcholine.
- brief: 유도 중 후두경련을 인지하고 양압 환기와 응급 약물 준비를 지원하세요.
- goals: ['후두경련을 즉시 인지하고 양압 환기를 지원한다', '응급 약물을 신속히 준비한다']
- keyPhrases: ['Applying positive pressure with a tight seal.', 'Succinylcholine is drawn up and ready.', 'Increasing oxygen to one hundred percent.']
- 바뀐 seed 필드: tagline
  - 옛 persona: 마취과 의사 · panic · 신속하고 집중적 · 긴박하게 지시한다
  - 옛 tagline: He's laryngospasming — positive pressure and jaw thrust, and draw up succinylcholine now.

### 18.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Applying positive pressure with a tight seal.
  ko: 꽉 밀착시켜서 양압을 가하고 있어요.
  chunks: Applying / positive pressure / with a tight seal / .
  goal: 1 · tag: 양압 환기 · icon: mic
  why: tight seal로 새지 않게 밀착해야 양압이 들어간다는 조건을 말해요.
  distractorsKo: ['꽉 밀착시켜도 가슴이 오르지 않아요.', '양압은 산소를 폐로 밀어 넣는 거예요.']
  blank: tight ← ['tight', 'quick', 'quiet', 'wet']
  decoy: with a tight knot
    decoy@0: with a tight knot positive pressure with a tight seal.
    decoy@1: Applying with a tight knot with a tight seal.
    decoy@2: Applying positive pressure with a tight knot.
검토 B가 본 옛 값:
  en: Applying positive pressure with a tight seal.
  ko: 꽉 밀착시켜서 양압을 가하고 있어요.
  chunks: Applying positive pressure / with a tight / seal / .
  goal: 1 · tag: 양압 환기 · icon: mic
  why: tight seal로 새지 않게 밀착해야 양압이 들어간다는 조건을 말해요.
  distractorsKo: ['꽉 밀착시켜도 가슴이 오르지 않아요.', '양압은 산소를 폐로 밀어 넣는 거예요.']
  blank: tight ← ['tight', 'quick', 'quiet', 'wet']
  decoy: with a clean

### 18.1 (keyPhrase) — B와 다른 필드: ko, chunks, why, distractorsKo, blank
지금:
  en: Succinylcholine is drawn up and ready.
  ko: 석시닐콜린은 뽑아 두었고 바로 쓸 수 있어요.
  chunks: Succinylcholine / is drawn up / and ready / .
  goal: 2 · tag: 약 준비 보고 · icon: pill
  why: drawn up and ready로 뽑아 두었다는 것과 바로 쓸 수 있다는 것을 알려요.
  distractorsKo: ['석시닐콜린은 아직 뽑을 준비 중이에요.', '석시닐콜린은 근육을 이완시키는 약이에요.']
  blank: ready ← ['shaken', 'ready', 'flushed', 'draped']
  decoy: and counted
    decoy@0: and counted is drawn up and ready.
    decoy@1: Succinylcholine and counted and ready.
    decoy@2: Succinylcholine is drawn up and counted.
검토 B가 본 옛 값:
  en: Succinylcholine is drawn up and ready.
  ko: 석시닐콜린은 준비됐고 뽑아 뒀어요.
  chunks: Succinylcholine is / drawn up / and ready / .
  goal: 2 · tag: 약 준비 보고 · icon: pill
  why: drawn up and ready로 주사기에 뽑아 두었고 바로 쓸 수 있다는 것을 알려요. 줄지는 마취과가 정해요.
  distractorsKo: ['석시닐콜린은 아직 준비 중이에요.', '석시닐콜린은 근육을 이완시키는 약이에요.']
  blank: ready ← ['shaken', 'ready', 'painted', 'flushed']
  decoy: and counted

### 18.2 (keyPhrase) — B와 다른 필드: chunks, why, decoy
지금:
  en: Increasing oxygen to one hundred percent.
  ko: 산소를 100퍼센트로 올리고 있어요.
  chunks: Increasing / oxygen / to one hundred percent / .
  goal: 1 · tag: 산소 상승 · icon: monitor
  why: to one hundred percent로 올리는 목표 농도를 분명히 해요.
  distractorsKo: ['100퍼센트 산소는 마취기에서 나와요.', '100퍼센트 산소는 회로로 흘러가요.']
  blank: oxygen ← ['volume', 'rate', 'oxygen', 'flow']
  decoy: to one hundred degrees
    decoy@0: to one hundred degrees oxygen to one hundred percent.
    decoy@1: Increasing to one hundred degrees to one hundred percent.
    decoy@2: Increasing oxygen to one hundred degrees.
검토 B가 본 옛 값:
  en: Increasing oxygen to one hundred percent.
  ko: 산소를 100퍼센트로 올리고 있어요.
  chunks: Increasing oxygen / to one hundred / percent / .
  goal: 1 · tag: 산소 상승 · icon: monitor
  why: to one hundred percent로 올리는 목표 농도를 분명히 해요. 산소 농도는 마취과가 정해요.
  distractorsKo: ['100퍼센트 산소는 마취기에서 나와요.', '100퍼센트 산소는 회로로 흘러가요.']
  blank: oxygen ← ['volume', 'rate', 'oxygen', 'flow']
  decoy: in the circuit

### 18.3 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: I'm sealing tight — tell me when the airway spasm breaks.
  ko: 꽉 밀착시키고 있어요 — 기도 경련이 풀리면 말씀해 주세요.
  chunks: I'm sealing tight / — tell me / when the airway spasm / breaks / .
  goal: 1 · tag: 대응 보고 · icon: siren
  why: I'm sealing tight로 하는 일을 알리고, tell me when으로 경련이 풀렸는지는 마취과 의사가 판단해 알려 달라고 해요.
  distractorsKo: ['꽉 밀착시키고 있어요 — 산소포화도가 내리면 말씀해 주세요.', '백을 짜고 있어요 — 기도 경련이 풀리면 말씀해 주세요.']
  blank: sealing ← ['splinting', 'counting', 'suturing', 'sealing']
  decoy: when the drape
    decoy@0: when the drape — tell me when the airway spasm breaks.
    decoy@1: I'm sealing tight when the drape when the airway spasm breaks.
    decoy@2: I'm sealing tight — tell me when the drape breaks.
    decoy@3: I'm sealing tight — tell me when the airway spasm when the drape.
검토 B가 본 옛 값:
  en: His airway is spasming, so I'm sealing tight.
  ko: 기도에 경련이 와서 꽉 밀착시키고 있어요.
  chunks: His airway is spasming, / so I'm sealing / tight / .
  goal: 1 · tag: 원인 보고 · icon: siren
  why: so로 경련이 밀착을 단단히 하는 이유임을 밝혀요.
  distractorsKo: ['공기가 새서 꽉 밀착시키고 있어요.', '후두경련은 성대가 갑자기 닫히는 거예요.']
  blank: spasming ← ['bleeding', 'burning', 'drying', 'spasming']
  decoy: so I'm labeling

### 18.4 — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo
지금:
  en: Give me a second and the succinylcholine will be in your hand.
  ko: 잠깐만요, 석시닐콜린을 곧 손에 건네 드릴게요.
  chunks: Give me a second / and the succinylcholine / will be / in your hand / .
  goal: 2 · tag: 건넴 예고 · icon: handshake2
  why: will be in your hand로 내가 하는 일은 건네는 것까지이고 투여는 마취과 의사의 몫임이 드러나요.
  distractorsKo: ['잠깐만요, 석시닐콜린을 곧 트레이에 놓아 드릴게요.', '잠깐만요, 석시닐콜린은 근이완제예요.']
  blank: Give ← ['Give', 'Show', 'Tell', 'Hand']
  decoy: on your tray
    decoy@0: on your tray and the succinylcholine will be in your hand.
    decoy@1: Give me a second on your tray will be in your hand.
    decoy@2: Give me a second and the succinylcholine on your tray in your hand.
    decoy@3: Give me a second and the succinylcholine will be on your tray.
검토 B가 본 옛 값:
  en: Give me a second and the succinylcholine will be in.
  ko: 잠깐만요, 석시닐콜린이 곧 들어갈 거예요.
  chunks: Give me / a second / and the succinylcholine / will be in / .
  goal: 2 · tag: 투여 예고 · icon: pill
  why: Give me a second로 곧이라는 짧은 시간을 알려요. 줄지와 용량은 마취과가 정해요.
  distractorsKo: ['석시닐콜린은 후두경련을 빨리 풀어요.', '잠깐만요, 석시닐콜린은 근이완제예요.']
  blank: Give ← ['Give', 'Show', 'Tell', 'Hand']
  decoy: is on the tray

### 18.5 — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo, blank
지금:
  en: I'll watch his sats and heart rate once this hits.
  ko: 약이 듣기 시작하면 산소포화도와 심박수를 지켜볼게요.
  chunks: I'll watch / his sats / and heart rate / once this hits / .
  goal: 2 · tag: 감시 약속 · icon: monitor
  why: 회복을 장담하는 대신 I'll watch로 내가 지켜볼 것을 말하고, heart rate까지 넣어 약 뒤의 변화를 놓치지 않아요.
  distractorsKo: ['약이 듣기 전부터 산소포화도와 심박수를 지켜볼게요.', '약이 듣기 시작하면 산소포화도와 호흡음을 지켜볼게요.']
  blank: sats ← ['drapes', 'sats', 'sponges', 'stylets']
  decoy: stay on the screen
    decoy@0: stay on the screen his sats and heart rate once this hits.
    decoy@1: I'll watch stay on the screen and heart rate once this hits.
    decoy@2: I'll watch his sats stay on the screen once this hits.
    decoy@3: I'll watch his sats and heart rate stay on the screen.
검토 B가 본 옛 값:
  en: Sats should come back up once this hits.
  ko: 이게 듣기 시작하면 산소포화도가 돌아올 거예요.
  chunks: Sats should / come back up / once this hits / .
  goal: 2 · tag: 결과 예상 · icon: chartup
  why: once this hits로 약이 듣기 시작하는 때를 조건으로 밝히고, should로 확실한 약속이 아니라 기대라는 말투예요.
  distractorsKo: ['이게 듣기 시작해도 산소포화도는 천천히 돌아와요.', '이게 듣기 시작하면 산소포화도를 다시 볼게요.']
  blank: Sats ← ['Pulses', 'Sats', 'Lights', 'Alarms']
  decoy: stay on the screen

### 뉘앙스 18·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-spasm
    - w-seal
    - w-airway
    cue: 유도 직후 환기가 갑자기 안 된다. 마취과 의사에게 무엇을 어떻게 보고할까?
    scale:
    - The bag is stiff and I hear no air moving.
    - This is laryngospasm, I'm sure of it.
    - This is laryngospasm, so give him succinylcholine now.
    answerAt: 0
    why: 후두경련인지 판단하고 약을 정하는 건 마취과의 몫이에요. 간호사는 백이 뻣뻣하고 공기 소리가 안 난다는 식으로 본 것을 알려요. 진단을 단정하거나 약까지 말하면 월권이에요.
    example: The bag is stiff and I hear no air moving.
    exKo: 백이 뻣뻣하고 공기가 움직이는 소리가 안 들려요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-spasm
    - w-seal
    - w-airway
    cue: 후두경련으로 환기가 안 된다. 마취과 의사에게 무엇을 어떻게 보고할까?
    scale:
    - The bag is stiff and I hear no air moving.
    - This is laryngospasm, I'm sure of it.
    - This is laryngospasm, so give him succinylcholine now.
    answerAt: 0
    why: 후두경련인지 판단하고 약을 정하는 건 마취과의 몫이에요. 간호사는 백이 뻣뻣하고 공기 소리가 안 난다는 식으로 본 것을 알려요. 진단을 단정하거나 약까지 말하면 월권이에요.
    example: The bag is stiff and I hear no air moving.
    exKo: 백이 뻣뻣하고 공기가 움직이는 소리가 안 들려요.

### 뉘앙스 18·1 context — B와 다름
지금:
    kind: context
    words:
    - w-seal
    word: seal
    ko: 밀착
    scenes:
    - who: 마취과 의사에게 (위기)
      icon: speech
      en: So I'm going to try my best to keep the seal on the mask tight, but I'm honestly not sure it's working yet.
      ok: false
      fix: Tight seal — positive pressure on.
    - who: 마취과 의사에게 (보고)
      icon: speech
      en: I'm keeping a tight seal on the mask.
      ok: true
    - who: 마취 기록
      icon: board
      en: Mask seal maintained during positive pressure.
      ok: true
    why: 뜻은 셋 다 마스크가 얼굴에 틈 없이 닿는 밀착이에요. 후두경련 중에는 마취과 의사에게 짧고 분명한 말이 필요해요. 망설이며 말을 늘이면 그 시간이 아까워요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-seal
    word: seal
    ko: 밀착
    scenes:
    - who: 마취과 의사에게 (위기)
      icon: speech
      en: A seal is when the mask edge touches the face with no leaks so gas can't escape.
      ok: false
      fix: Tight seal — positive pressure on.
    - who: 마취과 의사에게 (보고)
      icon: speech
      en: I'm keeping a tight seal on the mask.
      ok: true
    - who: 마취 기록
      icon: board
      en: Mask seal maintained during positive pressure.
      ok: true
    why: 뜻은 셋 다 마스크가 얼굴에 틈 없이 닿는 밀착이에요. 후두경련 중에는 마취과 의사에게 짧고 분명한 말이 필요해요. 밀착이 무엇인지 풀어 설명하면 그 시간이 아까워요.

### 뉘앙스 18·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-succinylcholine
    - w-tight
    - w-seal
    who: 순회간호사 → 마취과 의사 · 후두경련
    icon: speech
    before:
    - ''
    - Maybe wait it out; spasms usually pass by themselves.
    - ''
    options:
    - I'm drawing up succinylcholine and I'll give it myself.
    - Maybe wait it out; spasms usually pass by themselves.
    - I'll keep the seal tight while you give the succinylcholine.
    answer: I'll keep the seal tight while you give the succinylcholine.
    notes:
      I'm drawing up succinylcholine and I'll give it myself.: 약을 직접 주겠다는 말이라 투여는 마취과의 몫인데 넘어선다.
      Maybe wait it out; spasms usually pass by themselves.: 기다려 보자는 말이라 산소가 떨어지는 동안 처치가 늦어진다.
      I'll keep the seal tight while you give the succinylcholine.: 마스크 밀착으로 손을 보태고 약은 마취과가 주도록 둔다.
    why: 후두경련의 약 선택과 투여는 마취과 의사의 결정이에요. 간호사는 마스크 밀착처럼 손을 보태는 일을 하며 약이 들어가는 동안 곁에서 지켜요. 지나가길 기다리자고 하면 산소가 떨어지고, 직접 약을 주겠다고 하면 월권이에요.
    ko: 석시닐콜린을 주시는 동안 제가 마스크를 꽉 밀착하고 있을게요

### order 18 — B와 다름
지금:
  ko 후두경련 발생 4문장 순서 · why 밀착하며 경련이 풀리면 알려 달라고 하고, 밀착한 채 지시대로 턱 밀어 올리기를 더하고, 그걸로 부족할 때를 대비한 석시닐콜린을 알린 뒤, 곧 손에 건넨다고 해요.
  - I'm sealing tight — tell me when the airway spasm breaks. | 꽉 밀착시키고 있어요 — 기도 경련이 풀리면 말씀해 주세요 | 대응
  - With the seal tight, I'm adding a jaw thrust as you asked. | 꽉 밀착한 채 지시하신 대로 턱 밀어 올리기를 더하고 있어요 | 턱 밀어 올리기
  - If the jaw thrust isn't enough, succinylcholine is drawn up and ready. | 턱 밀어 올리기로 부족하면 석시닐콜린은 뽑아 두었고 바로 쓸 수 있어요 | 준비
  - Give me a second and the succinylcholine will be in your hand. | 잠깐만요, 석시닐콜린을 곧 손에 건네 드릴게요 | 건넴
검토 B가 본 옛 order:
  ko 후두경련 발생 4문장 순서 · why 경련 때문에 꽉 밀착한다고 알리고, 밀착한 채 지시대로 턱 들기를 더하고, 그걸로 부족할 때를 대비해 석시닐콜린을 준비했다고 한 뒤, 곧 들어간다고 알려요.
  - His airway is spasming, so I'm sealing tight. | 기도에 경련이 와서 꽉 밀착시키고 있어요 | 원인
  - With the seal tight, I'm adding a jaw thrust as you asked. | 꽉 밀착한 채 지시하신 대로 턱 들기를 더할게요 | 턱 들기
  - If the jaw thrust isn't enough, succinylcholine is drawn up and ready. | 턱 들기로 부족하면 석시닐콜린은 준비됐고 뽑아 뒀어요 | 준비
  - Give me a second and the succinylcholine will be in. | 잠깐만요, 석시닐콜린이 곧 들어갈 거예요 | 투여

## 19. 산소포화도 급강하 — seed 바뀜, 전부 실음
- persona: Deborah Lang (마취과 의사) · mood panic · 기민하고 단호함 · 긴박하게 지시한다 · role colleague
- tagline: He doesn't look right — bag him with a hundred percent oxygen and let's find the problem.
- brief: 유도 중 산소포화도 급강하를 인지하고 산소화 회복을 신속히 지원하세요.
- goals: ['산소포화도 급강하를 즉시 인지한다', '산소화를 회복하고 원인을 감별한다']
- keyPhrases: ['Bagging with one hundred percent oxygen now.', 'Checking the seal, the tube, and breath sounds.', "Calling for help now in case he doesn't come up quickly."]
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 마취과 의사 · panic · 기민하고 단호함 · 긴박하게 지시한다
  - 옛 tagline: His sats are dropping fast — bag him with a hundred percent oxygen and let's find the problem.
  - 옛 keyPhrases: ['Bagging with one hundred percent oxygen now.', 'Checking the seal, the tube, and breath sounds.', "Calling for help if he doesn't come up quickly."]

### 19.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Bagging with one hundred percent oxygen now.
  ko: 지금 100퍼센트 산소로 백 환기하고 있어요.
  chunks: Bagging / with one hundred percent oxygen / now / .
  goal: 2 · tag: 백 환기 · icon: mic
  why: now로 지금 하고 있다는 진행 상황을 알려요.
  distractorsKo: ['100퍼센트 산소로 환기해도 산소포화도가 낮아요.', '백 환기는 손으로 백을 짜서 숨을 넣어요.']
  blank: now ← ['later', 'tonight', 'now', 'twice']
  decoy: with a lighter bag
    decoy@0: with a lighter bag with one hundred percent oxygen now.
    decoy@1: Bagging with a lighter bag now.
    decoy@2: Bagging with one hundred percent oxygen with a lighter bag.
검토 B가 본 옛 값:
  en: Bagging with one hundred percent oxygen now.
  ko: 지금 100퍼센트 산소로 백 환기하고 있어요.
  chunks: Bagging with / one hundred percent oxygen / now / .
  goal: 2 · tag: 백 환기 · icon: mic
  why: now로 지금 하고 있다는 진행 상황을 알려요.
  distractorsKo: ['100퍼센트 산소로 환기해도 산소포화도가 낮아요.', '백 환기는 손으로 백을 짜서 숨을 넣어요.']
  blank: now ← ['later', 'tonight', 'now', 'twice']
  decoy: a lighter bag

### 19.1 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Checking the seal, the tube, and breath sounds.
  ko: 밀착, 튜브, 호흡음을 확인하고 있어요.
  chunks: Checking the seal, / the tube, / and breath sounds / .
  goal: 2 · tag: 원인 점검 · icon: magnify
  why: seal, tube, breath sounds를 나열해 환기가 안 될 때 확인할 곳을 짚어요.
  distractorsKo: ['밀착과 튜브는 환기가 안 될 때 봐요.', '호흡음은 청진기로 양쪽 가슴에서 들어요.']
  blank: tube ← ['tibia', 'fracture', 'patella', 'tube']
  decoy: the weather,
    decoy@0: the weather, the tube, and breath sounds.
    decoy@1: Checking the seal, the weather, and breath sounds.
    decoy@2: Checking the seal, the tube, the weather,.
검토 B가 본 옛 값:
  en: Checking the seal, the tube, and breath sounds.
  ko: 밀착, 튜브, 호흡음을 확인하고 있어요.
  chunks: Checking the seal, / the tube, / and breath sounds / .
  goal: 2 · tag: 원인 점검 · icon: magnify
  why: seal, tube, breath sounds를 나열해 환기가 안 될 때 확인할 곳을 짚어요.
  distractorsKo: ['밀착과 튜브는 환기가 안 될 때 봐요.', '호흡음은 청진기로 양쪽 가슴에서 들어요.']
  blank: tube ← ['menu', 'song', 'weather', 'tube']
  decoy: the weather,

### 19.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo
지금:
  en: Calling for help now in case he doesn't come up quickly.
  ko: 빨리 회복되지 않을 수 있으니 지금 도움을 부를게요.
  chunks: Calling for help now / in case / he doesn't come up / quickly / .
  goal: 1 · tag: 지금 호출 · icon: siren
  why: Calling for help now를 앞에 두어 기다리지 않고 부른다는 것을 먼저 알리고, in case로 미리 부르는 이유를 붙여요.
  distractorsKo: ['응급 카트도 필요할 수 있으니 지금 도움을 부를게요.', '심박수도 느려질 수 있으니 지금 도움을 부를게요.']
  blank: quickly ← ['quickly', 'slowly', 'loudly', 'politely']
  decoy: quietly
    decoy@0: quietly in case he doesn't come up quickly.
    decoy@1: Calling for help now quietly he doesn't come up quickly.
    decoy@2: Calling for help now in case quietly quickly.
    decoy@3: Calling for help now in case he doesn't come up quietly.
검토 B가 본 옛 값:
  en: Calling for help if he doesn't come up quickly.
  ko: 빨리 회복 안 되면 도움을 부를게요.
  chunks: Calling for help / if he doesn't / come up / quickly / .
  goal: 1 · tag: 호출 조건 · icon: bell
  why: if he doesn't come up quickly로 도움을 부를 조건을 밝혀요.
  distractorsKo: ['회복과 상관없이 바로 도움을 부를게요.', '회복 안 되면 도움이 더 필요해요.']
  blank: quickly ← ['quickly', 'slowly', 'loudly', 'politely']
  decoy: calm down

### 19.3 — B와 다른 필드: chunks
지금:
  en: His oxygen is dropping and I don't know why yet.
  ko: 산소가 떨어지고 있는데 아직 이유를 모르겠어요.
  chunks: His oxygen / is dropping / and I don't know / why yet / .
  goal: 1 · tag: 상황 보고 · icon: faceWorried
  why: I don't know why yet으로 모르는 것을 숨기지 않고 말해요.
  distractorsKo: ['산소가 떨어지고 있는데 혈압도 떨어져요.', '산소가 떨어지는 이유는 여러 가지예요.']
  blank: why ← ['how', 'why', 'where', 'who']
  decoy: where yet
    decoy@0: where yet is dropping and I don't know why yet.
    decoy@1: His oxygen where yet and I don't know why yet.
    decoy@2: His oxygen is dropping where yet why yet.
    decoy@3: His oxygen is dropping and I don't know where yet.
검토 B가 본 옛 값:
  en: His oxygen is dropping and I don't know why yet.
  ko: 산소가 떨어지고 있는데 아직 이유를 모르겠어요.
  chunks: His oxygen is dropping / and I / don't know / why yet / .
  goal: 1 · tag: 상황 보고 · icon: faceWorried
  why: I don't know why yet으로 모르는 것을 숨기지 않고 말해요.
  distractorsKo: ['산소가 떨어지고 있는데 혈압도 떨어져요.', '산소가 떨어지는 이유는 여러 가지예요.']
  blank: why ← ['how', 'why', 'where', 'who']
  decoy: where yet

### 19.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo, blank
지금:
  en: The seal and tube look fine, so let's check the circuit.
  ko: 밀착과 튜브는 괜찮아 보이니 회로를 확인해요.
  chunks: The seal and tube / look fine, / so let's check / the circuit / .
  goal: 2 · tag: 회로 점검 · icon: gear
  why: 본 곳을 먼저 짚고 so let's check로 아직 안 본 회로로 넘어가, 문제가 없다는 말로 들리지 않게 해요.
  distractorsKo: ['모니터 경보가 계속 울리니 회로를 확인해요.', '밀착과 튜브는 괜찮아 보여도 산소포화도는 낮아요.']
  blank: circuit ← ['scalpel', 'suture', 'circuit', 'specimen']
  decoy: so let's paint
    decoy@0: so let's paint look fine, so let's check the circuit.
    decoy@1: The seal and tube so let's paint so let's check the circuit.
    decoy@2: The seal and tube look fine, so let's paint the circuit.
    decoy@3: The seal and tube look fine, so let's check so let's paint.
검토 B가 본 옛 값:
  en: Everything looks fine, so let's check the circuit.
  ko: 다 괜찮아 보이니 회로를 확인해요.
  chunks: Everything looks fine, / so let's check / the circuit / .
  goal: 2 · tag: 회로 점검 · icon: gear
  why: so let's check로 앞 판단이 점검의 이유임을 밝혀요.
  distractorsKo: ['이상해 보여 회로 확인해요.', '경보가 울리니 회로를 확인해요.']
  blank: circuit ← ['chart', 'tray', 'circuit', 'label']
  decoy: so let's paint

### 19.5 — B와 다른 필드: 없음
지금:
  en: He's coming back up — sats look better now.
  ko: 다시 올라오고 있어요 — 산소포화도가 좋아졌어요.
  chunks: He's coming back up / — sats look / better / now / .
  goal: 2 · tag: 회복 보고 · icon: chartup
  why: coming back up과 sats look better로 회복되는 방향과 근거를 함께 말해요.
  distractorsKo: ['다시 떨어지고 있어요 — 산소포화도가 나빠졌어요.', '다시 올라오고 있어요 — 산소포화도가 낮아요.']
  blank: now ← ['soon', 'later', 'tonight', 'now']
  decoy: — lips look
    decoy@0: — lips look — sats look better now.
    decoy@1: He's coming back up — lips look better now.
    decoy@2: He's coming back up — sats look — lips look now.
    decoy@3: He's coming back up — sats look better — lips look.

### 뉘앙스 19·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-circuit
    - w-check
    - w-breathsound
    cue: 산소포화도가 급하게 떨어진다. 마취과 의사가 원인을 찾는 동안 간호사는 무엇을 알릴까?
    scale:
    - Everything is probably fine with the circuit, I think.
    - I'm checking the circuit and I'll tell you what I find.
    - I found it — the circuit is the problem, so swap it now.
    answerAt: 1
    why: 원인을 진단하는 건 마취과의 몫이에요. 간호사는 회로 연결처럼 확인할 수 있는 곳을 살피고 본 것을 알려요. 괜찮을 거라고 가정하면 놓치고, 원인을 단정해 교체를 지시하면 월권이에요.
    example: I'm checking the circuit and I'll tell you what I find.
    exKo: 회로를 확인하고 찾은 것을 말씀드릴게요.

### 뉘앙스 19·1 context — B와 같음
지금:
    kind: context
    words:
    - w-circuit
    word: circuit
    ko: 회로
    scenes:
    - who: 마취과 의사에게 (위기)
      icon: speech
      en: I'm checking the circuit for a disconnect.
      ok: true
    - who: 마취 기록
      icon: board
      en: Circuit checked; no disconnect found.
      ok: true
    - who: 보호자에게 (설명)
      icon: me
      en: Breathing circuit integrity was verified to rule out a disconnect.
      ok: false
      fix: We checked all the breathing connections to make sure nothing came loose.
    why: 뜻은 셋 다 호흡 회로 점검이에요. 동료와 기록에는 짧은 말이 맞지만, 보호자에게 회로 무결성 같은 말을 쓰면 무슨 일인지 몰라 불안해요. 보호자에게는 연결이 풀리지 않았는지 확인했다고 쉽게 알려요.

### 뉘앙스 19·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-call
    - w-help
    - w-drop
    who: 순회간호사 → 마취과 의사 · 포화도가 떨어질 때
    icon: speech
    before:
    - ''
    - I'll finish this note first, then see what's wrong.
    - ''
    options:
    - I'll finish this note first, then see what's wrong.
    - Calling for help now, and I'll check the probe and the circuit.
    - He needs a stronger drug — I'll go get one.
    answer: Calling for help now, and I'll check the probe and the circuit.
    notes:
      I'll finish this note first, then see what's wrong.: 기록을 먼저 끝내겠다는 말이라 급한 순간에 확인과 도움이 늦어진다.
      Calling for help now, and I'll check the probe and the circuit.: 도움을 바로 부르고 확인할 수 있는 곳을 살핀다.
      He needs a stronger drug — I'll go get one.: 약이 필요하다고 판단하고 가져오는 일은 마취과의 몫이다.
    why: 산소포화도가 급하게 떨어질 때는 도움을 바로 부르고 프로브와 회로처럼 확인할 수 있는 곳을 살펴요. 기록을 먼저 끝내면 늦고, 약이 필요하다고 판단해 움직이면 마취과의 몫을 넘어요.
    ko: 도움을 지금 부르고 있고, 프로브와 회로를 확인할게요

### order 19 — B와 같음
지금:
  ko 산소포화도 급강하 4문장 순서 · why 산소가 떨어지는데 이유를 모른다고 알리고, 100퍼센트 산소로 환기하고, 그 사이 점검하고, 회복되면 보고해요.
  - His oxygen is dropping and I don't know why yet. | 산소가 떨어지고 있는데 아직 이유를 모르겠어요 | 상황
  - I'm bagging with one hundred percent oxygen to bring it up. | 산소를 올리려고 100퍼센트 산소로 백 환기하고 있어요 | 환기
  - With that going, I'm checking the seal, the tube, and breath sounds. | 그걸 하면서 밀착, 튜브, 호흡음을 확인하고 있어요 | 점검
  - He's coming back up — sats look better now. | 다시 올라오고 있어요 — 산소포화도가 좋아졌어요 | 회복

## 20. 외과적 기도 준비 — seed 바뀜, 전부 실음
- persona: Victor Hale (마취과 의사) · mood panic · 단호하고 신속함 · 위기 지시를 내린다 · role colleague
- tagline: We can't intubate or ventilate — open the cricothyrotomy kit and get the surgeon here now.
- brief: 삽관·환기 모두 실패한 위기에서 외과적 기도 준비를 신속히 지원하세요.
- goals: ['외과적 기도 필요성을 인지하고 준비한다', '위기 팀을 즉시 동원해 협응한다']
- keyPhrases: ['The cricothyrotomy kit is open and ready.', 'The surgeon is at the head of the bed now.', "I'm calling for all available help."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 마취과 의사 · panic · 단호하고 신속함 · 위기 지시를 내린다
  - 옛 tagline: We can't intubate or ventilate — I need the cricothyrotomy kit open and the surgeon scrubbed in.

### 20.0 (keyPhrase) — B와 다른 필드: blank
지금:
  en: The cricothyrotomy kit is open and ready.
  ko: 윤상갑상막절개술 키트가 열려 있고 준비됐어요.
  chunks: The cricothyrotomy kit / is open / and ready / .
  goal: 1 · tag: 키트 보고 · icon: scalpel
  why: open and ready로 열어 두었고 바로 쓸 수 있다는 것을 알려요.
  distractorsKo: ['윤상갑상막절개술 키트가 열려 있지만 준비 중이에요.', '윤상갑상막절개술은 목 앞쪽을 절개해요.']
  blank: ready ← ['ready', 'swallowed', 'inflamed', 'bruised']
  decoy: is on the cart
    decoy@0: is on the cart is open and ready.
    decoy@1: The cricothyrotomy kit is on the cart and ready.
    decoy@2: The cricothyrotomy kit is open is on the cart.
검토 B가 본 옛 값:
  en: The cricothyrotomy kit is open and ready.
  ko: 윤상갑상막절개술 키트가 열려 있고 준비됐어요.
  chunks: The cricothyrotomy kit / is open / and ready / .
  goal: 1 · tag: 키트 보고 · icon: scalpel
  why: open and ready로 열어 두었고 바로 쓸 수 있다는 것을 알려요.
  distractorsKo: ['윤상갑상막절개술 키트가 열려 있지만 준비 중이에요.', '윤상갑상막절개술은 목 앞쪽을 절개해요.']
  blank: ready ← ['ready', 'painted', 'cleaned', 'dated']
  decoy: is on the cart

### 20.1 (keyPhrase) — B와 다른 필드: blank
지금:
  en: The surgeon is at the head of the bed now.
  ko: 외과의가 지금 침대 머리맡에 있어요.
  chunks: The surgeon is / at the head / of the bed / now / .
  goal: 1 · tag: 위치 보고 · icon: pushpin
  why: at the head of the bed now로 외과의의 현재 자리를 알려요.
  distractorsKo: ['외과의가 지금 수술대 옆에 있어요.', '외과의가 지금 침대 발치에 있어요.']
  blank: head ← ['foot', 'head', 'stylet', 'corner']
  decoy: at the back
    decoy@0: at the back at the head of the bed now.
    decoy@1: The surgeon is at the back of the bed now.
    decoy@2: The surgeon is at the head at the back now.
    decoy@3: The surgeon is at the head of the bed at the back.
검토 B가 본 옛 값:
  en: The surgeon is at the head of the bed now.
  ko: 외과의가 지금 침대 머리맡에 있어요.
  chunks: The surgeon is / at the head / of the bed / now / .
  goal: 1 · tag: 위치 보고 · icon: pushpin
  why: at the head of the bed now로 외과의의 현재 자리를 알려요.
  distractorsKo: ['외과의가 지금 수술대 옆에 있어요.', '외과의가 지금 침대 발치에 있어요.']
  blank: head ← ['foot', 'head', 'price', 'corner']
  decoy: at the back

### 20.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'm calling for all available help.
  ko: 동원 가능한 도움을 전부 부르고 있어요.
  chunks: I'm calling / for all / available help / .
  goal: 2 · tag: 전원 호출 · icon: siren
  why: all available로 동원할 수 있는 모든 도움이라는 범위를 밝혀요.
  distractorsKo: ['환기가 안 돼서 도움을 부르고 있어요.', '동원 가능한 도움에는 마취과 팀도 있어요.']
  blank: available ← ['annual', 'familiar', 'available', 'hidden']
  decoy: the lights
    decoy@0: the lights for all available help.
    decoy@1: I'm calling the lights available help.
    decoy@2: I'm calling for all the lights.

### 20.3 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: I'll tell the whole team we can't intubate or ventilate.
  ko: 삽관도 환기도 안 된다고 팀 전체에 알릴게요.
  chunks: I'll tell / the whole team / we can't intubate / or ventilate / .
  goal: 1 · tag: 상황 알림 · icon: siren
  why: I'll tell the whole team으로 마취과가 말한 실패를 내가 전하겠다고 해, 팀 전체가 같은 상황을 알게 돼요.
  distractorsKo: ['삽관도 밀착도 안 된다고 팀 전체에 알릴게요.', '삽관도 후두마스크도 안 된다고 팀 전체에 알릴게요.']
  blank: intubate ← ['dress', 'transfer', 'discharge', 'intubate']
  decoy: the whole tray
    decoy@0: the whole tray the whole team we can't intubate or ventilate.
    decoy@1: I'll tell the whole tray we can't intubate or ventilate.
    decoy@2: I'll tell the whole team the whole tray or ventilate.
    decoy@3: I'll tell the whole team we can't intubate the whole tray.
검토 B가 본 옛 값:
  en: We can't intubate and we can't ventilate him.
  ko: 삽관도 안 되고 환기도 안 돼요.
  chunks: We can't intubate / and we can't / ventilate him / .
  goal: 1 · tag: 상황 선언 · icon: siren
  why: We can't ... and we can't ...로 두 가지 모두 안 된다는 것을 분명히 말해요.
  distractorsKo: ['삽관도 안 되고 밀착도 안 돼요.', '삽관도 안 되고 후두마스크도 안 돼요.']
  blank: intubate ← ['sedate', 'transfer', 'discharge', 'intubate']
  decoy: and we must

### 20.4 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Understood — surgical airway now, I'll clear space at the neck.
  ko: 알겠습니다 — 외과적 기도요, 목 주변을 비울게요.
  chunks: Understood / — surgical airway now, / I'll clear space / at the neck / .
  goal: 1 · tag: 복창·행동 · icon: siren
  why: Understood와 surgical airway now로 결정을 되받아 말하고, 이어서 내가 할 일인 목 주변 비우기를 붙여요.
  distractorsKo: ['알겠습니다 — 외과적 기도요, 목 주변을 밝힐게요.', '알겠습니다 — 외과적 기도요, 침대 주변을 비울게요.']
  blank: neck ← ['neck', 'wrist', 'heel', 'thumb']
  decoy: at the desk
    decoy@0: at the desk — surgical airway now, I'll clear space at the neck.
    decoy@1: Understood at the desk I'll clear space at the neck.
    decoy@2: Understood — surgical airway now, at the desk at the neck.
    decoy@3: Understood — surgical airway now, I'll clear space at the desk.
검토 B가 본 옛 값:
  en: Everyone, this is a surgical airway now.
  ko: 여러분, 지금부터 외과적 기도예요.
  chunks: Everyone, / this is / a surgical airway / now / .
  goal: 1 · tag: 기도 선언 · icon: siren
  why: Everyone으로 팀 전체를 부르고 this is로 지금 상황을 선언해요. 외과적 기도로 넘어갈지는 마취과가 정해요.
  distractorsKo: ['외과적 기도는 목 앞쪽에서 시작해요.', '외과적 기도는 윤상갑상막에 만들어요.']
  blank: surgical ← ['surgical', 'nasal', 'oral', 'difficult']
  decoy: Doctor,

### 20.5 — B와 다른 필드: 없음
지금:
  en: I've got the kit open on the tray.
  ko: 쟁반 위에 키트를 열어 뒀어요.
  chunks: I've got / the kit open / on the tray / .
  goal: 2 · tag: 키트 보고 · icon: scalpel
  why: open on the tray로 쟁반 위에 열어 뒀다는 현재 상태를 알려요.
  distractorsKo: ['키트엔 메스와 튜브가 있어요.', '키트를 열어 외과의께 드렸어요.']
  blank: open ← ['sealed', 'open', 'wrapped', 'folded']
  decoy: on the wall
    decoy@0: on the wall the kit open on the tray.
    decoy@1: I've got on the wall on the tray.
    decoy@2: I've got the kit open on the wall.

### 뉘앙스 20·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-cricothyrotomy
    - w-kit
    - w-ready
    cue: 삽관도 환기도 안 되는 상황이다. 외과적 기도 키트를 어떻게 알릴까?
    scale:
    - I'll look for the kit if we end up needing it.
    - The cricothyrotomy kit is open on the tray and ready for you.
    - I'll start the cricothyrotomy myself while you keep trying.
    answerAt: 1
    why: 외과적 기도는 마취과나 외과의가 결정하고 시행해요. 간호사는 키트를 열어 손 닿는 곳에 두고 알려요. 필요할 때 찾으면 늦고, 직접 시작하면 월권이에요.
    example: The cricothyrotomy kit is open on the tray and ready for you.
    exKo: 윤상갑상막절개술 키트가 쟁반 위에 열려 있고 준비됐어요.

### 뉘앙스 20·1 context — B와 다름
지금:
    kind: context
    words:
    - w-kit
    word: kit
    ko: 키트
    scenes:
    - who: 마취과 의사에게 (보고)
      icon: speech
      en: The cricothyrotomy kit is open and ready.
      ok: true
    - who: 마취과 의사에게 (위기)
      icon: speech
      en: So I went ahead and opened the kit, and I laid out pretty much everything I could find, just in case.
      ok: false
      fix: Kit's open on the tray and ready.
    - who: 마취 기록
      icon: board
      en: Emergency airway kit opened and placed at the head of the bed.
      ok: true
    why: 뜻은 셋 다 열어 둔 외과적 기도 키트예요. 기록에는 정확히 적고, 위기 순간 동료에게는 짧고 분명하게 말해요. 한 일을 길게 늘어놓으면 그 시간이 아까워요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-kit
    word: kit
    ko: 키트
    scenes:
    - who: 마취과 의사에게 (보고)
      icon: speech
      en: The cricothyrotomy kit is open and ready.
      ok: true
    - who: 마취과 의사에게 (위기)
      icon: speech
      en: A kit is a package of the instruments we would need to make the emergency airway.
      ok: false
      fix: Kit's open on the tray and ready.
    - who: 마취 기록
      icon: board
      en: Emergency airway kit opened and placed at the head of the bed.
      ok: true
    why: 뜻은 셋 다 열어 둔 외과적 기도 키트예요. 기록에는 정확히 적고, 위기 순간 동료에게는 짧고 분명하게 말해요. 키트가 무엇인지 풀어 설명하면 그 시간이 아까워요.

### 뉘앙스 20·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-kit
    - w-tray
    - w-surgeon
    - w-open
    who: 순회간호사 → 외과의 · 도착했을 때
    icon: speech
    before:
    - ''
    - Sorry, I'm still looking for the kit. Give me a bit.
    - ''
    options:
    - The kit is open on the tray, right where you can reach it.
    - Sorry, I'm still looking for the kit. Give me a bit.
    - I'll wait here until someone tells me what to do.
    answer: The kit is open on the tray, right where you can reach it.
    notes:
      The kit is open on the tray, right where you can reach it.: 키트가 열려 있고 어디 있는지 바로 알려서 외과의가 곧바로 쓴다.
      Sorry, I'm still looking for the kit. Give me a bit.: 아직 찾는 중이라는 말이라 결정적인 순간에 도구가 없다.
      I'll wait here until someone tells me what to do.: 지시만 기다리며 서 있는 말이라 준비된 것이 없다.
    why: 외과의가 도착했을 때는 키트가 이미 열려 있고 어디 있는지 분명히 알려야 해요. 아직 찾는 중이라거나 지시만 기다리고 서 있으면 결정적인 순간에 도구가 없어요.
    ko: 키트는 쟁반 위에 열려 있고 바로 손 닿는 곳에 있어요

### order 20 — B와 다름
지금:
  ko 외과적 기도 준비 4문장 순서 · why 실패를 팀 전체에 알리겠다고 하고, 알리면서 도움을 전부 부르고, 오는 동안 키트를 열어 두고, 외과의가 머리맡에 왔다고 알려요.
  - I'll tell the whole team we can't intubate or ventilate. | 삽관도 환기도 안 된다고 팀 전체에 알릴게요 | 알림
  - As I tell them, I'm calling for all available help. | 알리면서 동원 가능한 도움을 전부 부르고 있어요 | 호출
  - While they come, the cricothyrotomy kit is open and ready. | 오는 동안 윤상갑상막절개술 키트가 열려 있고 준비됐어요 | 키트
  - And the surgeon is here now, at the head of the bed. | 그리고 외과의가 지금 침대 머리맡에 와 있어요 | 위치
검토 B가 본 옛 order:
  ko 외과적 기도 준비 4문장 순서 · why 삽관도 환기도 안 된다고 알리고, 그래서 도움을 전부 부르고, 오는 동안 키트를 열어 두고, 외과의가 머리맡에 왔다고 알려요.
  - We can't intubate and we can't ventilate him. | 삽관도 안 되고 환기도 안 돼요 | 상황
  - So I'm calling for all available help. | 그래서 동원 가능한 도움을 전부 부르고 있어요 | 호출
  - While they come, the cricothyrotomy kit is open and ready. | 오는 동안 윤상갑상막절개술 키트가 열려 있고 준비됐어요 | 키트
  - And the surgeon is here now, at the head of the bed. | 그리고 외과의가 지금 침대 머리맡에 와 있어요 | 위치

