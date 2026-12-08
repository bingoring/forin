# or-esu-grounding — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 126개, 뉘앙스 63문항, order 21장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].


## 0. 접지 패드 부착 — seed 바뀜, 전부 실음
- persona: Aiden Cross (신규 순회간호사) · mood neutral · 배우려는 태도 · 위치를 확인받는다 · role colleague
- tagline: I've got the grounding pad — where should I put it?
- brief: 접지판을 근육이 많은 깨끗한 부위에 부착하세요.
- goals: ['근육이 충분한 부위를 선택한다', '피부를 준비한 뒤 패드를 부착한다']
- keyPhrases: ['Pick a spot with good muscle, like the thigh.', 'Skin needs to be clean and dry first.', 'Keep it close to the surgical site but not over bone.']
- 바뀐 seed 필드: tagline
  - 옛 persona: 신규 순회간호사 · neutral · 배우려는 태도 · 위치를 확인받는다
  - 옛 tagline: Place the grounding pad on clean, dry skin over good muscle mass.

### 0.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Pick a spot with good muscle, like the thigh.
  ko: 허벅지처럼 근육이 좋은 자리를 고르세요.
  chunks: Pick a spot / with good muscle, / like / the thigh / .
  goal: 1 · tag: 부위 고르기 · icon: pushpin
  why: Pick이 명령형이라 곧바로 행동을 말하고, like the thigh가 근육 좋은 자리의 예를 하나 들어 줘요.
  distractorsKo: ['허벅지처럼 근육이 좋은 자리를 짚어 보세요.', '허벅지처럼 근육이 좋은 자리를 말하세요.']
  blank: muscle ← ['muscle', 'fat', 'bone', 'hair']
  decoy: with good circulation,
    decoy@0: with good circulation, with good muscle, like the thigh.
    decoy@1: Pick a spot with good circulation, like the thigh.
    decoy@2: Pick a spot with good muscle, with good circulation, the thigh.
    decoy@3: Pick a spot with good muscle, like with good circulation,.
검토 B가 본 옛 값:
  en: Pick a spot with good muscle, like the thigh.
  ko: 허벅지처럼 근육이 좋은 자리를 고르세요.
  chunks: Pick a spot / with good muscle / , like / the thigh / .
  goal: 1 · tag: 부위 고르기 · icon: pushpin
  why: Pick이 명령형이라 곧바로 행동을 말하고, like the thigh가 근육 좋은 자리의 예를 하나 들어 줘요.
  distractorsKo: ['허벅지처럼 근육이 좋은 자리를 짚어 보세요.', '허벅지처럼 근육이 좋은 자리를 말하세요.']
  blank: muscle ← ['muscle', 'fat', 'bone', 'hair']
  decoy: with good circulation

### 0.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Skin needs to be clean and dry first.
  ko: 피부는 먼저 깨끗하고 말라 있어야 합니다.
  chunks: Skin needs to be / clean and dry / first / .
  goal: 2 · tag: 피부 준비 · icon: bandage
  why: needs to be는 권하는 정도가 아니라 필수 조건이고, first가 패드를 붙이기 전이라는 순서를 알려 줘요.
  distractorsKo: ['패드를 붙일 자리의 털은 클리퍼로 자릅니다.', '젖은 피부에는 패드가 잘 붙지 않습니다.']
  blank: dry ← ['pink', 'dry', 'oily', 'cold']
  decoy: warm and soft
    decoy@0: warm and soft clean and dry first.
    decoy@1: Skin needs to be warm and soft first.
    decoy@2: Skin needs to be clean and dry warm and soft.

### 0.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Keep it close to the surgical site but not over bone.
  ko: 수술 부위 가까이에 두되 뼈 위는 피하세요.
  chunks: Keep it close / to the surgical site / but not / over bone / .
  goal: 1 · tag: 금지 부위 · icon: shield
  why: but이 앞의 가까이 두기와 뒤의 뼈 위는 안 된다는 조건을 맞세워 한 문장에 담아요.
  distractorsKo: ['뼈가 도드라진 곳을 손으로 짚으세요.', '수술 부위와 같은 쪽에 두되 뼈 위는 피하세요.']
  blank: bone ← ['trays', 'drapes', 'bone', 'poles']
  decoy: over the drapes
    decoy@0: over the drapes to the surgical site but not over bone.
    decoy@1: Keep it close over the drapes but not over bone.
    decoy@2: Keep it close to the surgical site over the drapes over bone.
    decoy@3: Keep it close to the surgical site but not over the drapes.

### 0.3 — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's place the grounding pad here.
  ko: 접지 패드를 여기에 붙여요.
  chunks: Let's place / the grounding pad / here / .
  goal: 2 · tag: 패드 부착 · icon: pushpin
  why: Let's place는 제안 꼴이라 동료와 함께 하자는 부드러운 말이고, here가 손으로 짚는 자리를 알려 줘요.
  distractorsKo: ['접지 패드를 여기서 꺼내요.', '접지 패드 겉면을 여기서 닦아요.']
  blank: place ← ['store', 'hang', 'return', 'place']
  decoy: the cable clip
    decoy@0: the cable clip the grounding pad here.
    decoy@1: Let's place the cable clip here.
    decoy@2: Let's place the grounding pad the cable clip.
검토 B가 본 옛 값:
  en: Let's place the grounding pad here.
  ko: 접지 패드를 여기에 붙일게요.
  chunks: Let's place / the grounding pad / here / .
  goal: 2 · tag: 패드 부착 · icon: pushpin
  why: Let's place는 제안 꼴이라 동료와 함께 하자는 부드러운 말이고, here가 손으로 짚는 자리를 알려 줘요.
  distractorsKo: ['접지 패드를 여기서 꺼낼게요.', '접지 패드 겉면을 여기서 닦을게요.']
  blank: place ← ['store', 'hang', 'return', 'place']
  decoy: the cable clip

### 0.4 — B와 다른 필드: 없음
지금:
  en: The whole pad has to touch the skin.
  ko: 패드 전체가 피부에 닿아야 해요.
  chunks: The whole pad / has to touch / the skin / .
  goal: 2 · tag: 밀착 기준 · icon: check
  why: has to는 선택이 아니라 필수 조건이고, whole이 일부만 닿아서는 안 된다고 못 박아요.
  distractorsKo: ['일부만 닿은 패드는 열이 몰려요.', '붙일 패드의 젤이 마르지 않았는지 봐요.']
  blank: whole ← ['whole', 'wet', 'small', 'folded']
  decoy: the gown
    decoy@0: the gown has to touch the skin.
    decoy@1: The whole pad the gown the skin.
    decoy@2: The whole pad has to touch the gown.

### 0.5 — B와 다른 필드: 없음
지금:
  en: Muscle carries the current well.
  ko: 근육은 전류를 잘 전달합니다.
  chunks: Muscle carries / the current / well / .
  goal: 1 · tag: 근육 이유 · icon: bulb
  why: Muscle을 주어로 앞세워 왜 근육 자리인가의 이유를 한 문장으로 주고, well이 끝에서 정도를 보태요.
  distractorsKo: ['근육은 전류를 잘 가둬 둡니다.', '근육은 전류를 한쪽으로만 보냅니다.']
  blank: carries ← ['blocks', 'carries', 'stores', 'traps']
  decoy: the signal
    decoy@0: the signal the current well.
    decoy@1: Muscle carries the signal well.
    decoy@2: Muscle carries the current the signal.

### 뉘앙스 0·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-pick
    - w-spot
    - w-muscle
    - w-thigh
    cue: '순회간호사 → 신규 순회간호사: 접지 패드 자리를 정하는 중이다. 새로 온 동료가 처음이라, 맡기듯 하지 않고 같이 고르며 가르쳐 주려 한다.'
    scale:
    - Want to pick a spot with good muscle together?
    - Pick any spot on the thigh.
    - Put it on the thigh right now.
    answerAt: 0
    why: 처음 하는 동료에게는 기준(근육이 좋은 자리)을 넣어 '같이 골라 볼까요?'라고 하면 부담이 적고 이유까지 배워요. '허벅지 아무 데나'는 기준이 빠지고, '지금 허벅지에 붙여요'는 혼자 정해 지시하는 말이에요. 어디에 붙일지는 수술 부위와 체위, 기관 지침을 보고 정해요.
    example: Want to pick a spot with good muscle together?
    exKo: 근육이 좋은 자리를 같이 골라 볼까요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-pick
    - w-spot
    - w-muscle
    - w-thigh
    cue: '순회간호사 → 신규 순회간호사: 접지 패드 자리를 정하는 중이다. 새로 온 동료가 처음이라, 맡기듯 하지 않고 같이 고르며 가르쳐 주려 한다.'
    scale:
    - Want to pick a spot together?
    - Pick a spot with good muscle.
    - Put it on the thigh right now.
    answerAt: 0
    why: 처음 하는 동료에게는 '같이 골라 볼까요?'가 부담이 적고, 고르는 기준(근육이 좋은 자리)을 함께 말하며 배울 수 있어요. 어디에 붙일지는 수술 부위와 체위, 기관 지침을 보고 정해요.
    example: Want to pick a spot together?
    exKo: 자리를 같이 골라 볼까요?

### 뉘앙스 0·1 context — B와 같음
지금:
    kind: context
    words:
    - w-muscle
    - w-thigh
    word: muscle
    ko: 근육
    scenes:
    - who: 순회간호사 → 신규 순회간호사
      icon: me
      en: Let's put the pad over good muscle on the thigh.
      ok: true
    - who: 수술 기록
      icon: board
      en: Return pad placed over thigh muscle; skin clean and dry.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: The return electrode goes over a large muscle mass to lower current density.
      fix: We'll put a soft pad on your thigh; it keeps the electric current safe during surgery.
      ok: false
    why: 의료진끼리는 muscle mass 같은 정확한 말이 빠르고 분명해요. 같은 말을 환자에게 풀이 없이 하면 무슨 뜻인지 남지 않고 겁만 나요. 환자에게는 무엇을 하는지를 쉬운 말로 전해요.

### 뉘앙스 0·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-pick
    - w-spot
    - w-muscle
    - w-skin
    who: 순회간호사 → 신규 순회간호사 · 패드 자리
    icon: me
    before:
    - ''
    - Just stick it anywhere that's flat.
    - ''
    options:
    - Just stick it anywhere that's flat.
    - Let's pick a spot with good muscle and clean skin.
    - The spot is my call, so you just hand me the pad.
    answer: Let's pick a spot with good muscle and clean skin.
    notes:
      Just stick it anywhere that's flat.: 평평하기만 하면 된다는 말이라, 근육이 좋은지와 피부 상태라는 기준이 빠진다.
      Let's pick a spot with good muscle and clean skin.: 고르는 기준을 같이 말해 줘서, 처음인 동료가 이유까지 배운다.
      The spot is my call, so you just hand me the pad.: 혼자 정하고 동료는 건네기만 하라는 말이라, 같이 확인하는 일을 건너뛴다.
    why: 새 동료에게는 기준을 같이 말하며 고르는 것이 가장 좋은 가르침이에요. 기준 없이 붙이거나 혼자 정해 버리면 배울 기회도, 같이 보는 확인도 사라져요.
    ko: 근육이 좋고 피부가 깨끗한 자리를 같이 골라요

### order 0 — B와 같음
지금:
  ko 접지 패드 부착 4문장 순서 · why 근육 좋은 자리를 먼저 고르고, 그 자리 피부를 준비한 뒤 붙이고, 마지막에 가장자리가 붙었는지 손으로 확인해요.
  - Let's pick a spot with good muscle near the site. | 수술 부위 가까운 근육 좋은 자리를 고릅시다 | 부위
  - Make sure the skin there is clean and dry. | 그 자리 피부가 깨끗하고 마른지 확인하세요 | 피부
  - Place the pad flat on that skin. | 그 피부에 패드를 평평하게 붙이세요 | 부착
  - Run your hand around its edges to check for lifting. | 가장자리를 손으로 훑어 들뜸을 확인하세요 | 밀착

## 1. 소작기 출력 설정 — seed 바뀜, 전부 실음
- persona: Julia Stone (집도의) · mood neutral · 바쁨 · 값을 짧게 말한다 · role colleague
- tagline: I'm ready to start — is the cautery set up?
- brief: 집도의와 함께 소작기 출력 설정을 확인하세요.
- goals: ['집도의의 출력 설정을 확인하고 되읽는다', '안전한 최소 출력을 유지한다']
- keyPhrases: ['What settings do you want for cut and coag?', "I'll set it and read it back to you.", 'Lowest effective setting keeps the patient safer.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 확인을 철저히 함 · 설정을 복창한다
  - 옛 tagline: Let's confirm the cut and coag settings with the surgeon before we start.

### 1.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: What settings do you want for cut and coag?
  ko: 절개와 응고 모드를 어떻게 설정하고 싶으세요?
  chunks: What settings / do you want / for cut / and coag / ?
  goal: 1 · tag: 설정 묻기 · icon: speech
  why: What settings ...?는 열린 질문이라 예·아니오가 아니라 값이 대답으로 돌아와요.
  distractorsKo: ['절개와 응고 설정값을 적어 주시겠어요?', '절개와 응고 설정값이 선호 카드에 적혀 있나요?']
  blank: settings ← ['pads', 'alarms', 'settings', 'cables']
  decoy: did you use
    decoy@0: did you use do you want for cut and coag?
    decoy@1: What settings did you use for cut and coag?
    decoy@2: What settings do you want did you use and coag?
    decoy@3: What settings do you want for cut did you use?

### 1.1 (keyPhrase) — B와 다른 필드: chunks, decoy, distractorsKo
지금:
  en: I'll set it and read it back to you.
  ko: 설정하고 나서 다시 읽어 드릴게요.
  chunks: I'll set it / and / read it back / to you / .
  goal: 1 · tag: 복창 약속 · icon: speech
  why: read it back은 설정한 값을 소리 내어 되읽는 복창이라, 잘못 알아들은 것을 바로 잡을 수 있어요.
  distractorsKo: ['읽어 드릴 설정값을 적어 둘게요.', '설정값은 선호 카드를 따라요.']
  blank: set ← ['clear', 'print', 'lock', 'set']
  decoy: show it back
    decoy@0: show it back and read it back to you.
    decoy@1: I'll set it show it back read it back to you.
    decoy@2: I'll set it and show it back to you.
    decoy@3: I'll set it and read it back show it back.
검토 B가 본 옛 값:
  en: I'll set it and read it back to you.
  ko: 설정하고 나서 다시 읽어 드릴게요.
  chunks: I'll set it / and read it / back / to you / .
  goal: 1 · tag: 복창 약속 · icon: speech
  why: read it back은 설정한 값을 소리 내어 되읽는 복창이라, 잘못 알아들은 것을 바로 잡을 수 있어요.
  distractorsKo: ['읽어 드릴 설정값을 적어 둘게요.', '설정값은 집도의 말을 그대로 따라요.']
  blank: set ← ['clear', 'print', 'lock', 'set']
  decoy: and show it

### 1.2 (keyPhrase) — B와 다른 필드: decoy
지금:
  en: Lowest effective setting keeps the patient safer.
  ko: 효과가 있는 한 가장 낮은 설정이 환자를 더 안전하게 합니다.
  chunks: Lowest effective setting / keeps / the patient / safer / .
  goal: 2 · tag: 낮은 출력 · icon: gear
  why: Lowest effective에서 effective가 효과가 나는 범위 안에서라는 하한을 붙여, 무조건 낮추라는 뜻이 아님을 알려 줘요.
  distractorsKo: ['효과가 있는 한 가장 낮은 설정이 연기를 덜 만들어 냅니다.', '효과가 있는 한 가장 낮은 설정이 전극 끝을 덜 달궈 줍니다.']
  blank: effective ← ['effective', 'standard', 'visible', 'default']
  decoy: the tray
    decoy@0: the tray keeps the patient safer.
    decoy@1: Lowest effective setting the tray the patient safer.
    decoy@2: Lowest effective setting keeps the tray safer.
    decoy@3: Lowest effective setting keeps the patient the tray.
검토 B가 본 옛 값:
  en: Lowest effective setting keeps the patient safer.
  ko: 효과가 있는 한 가장 낮은 설정이 환자를 더 안전하게 합니다.
  chunks: Lowest effective setting / keeps / the patient / safer / .
  goal: 2 · tag: 낮은 출력 · icon: gear
  why: Lowest effective에서 effective가 효과가 나는 범위 안에서라는 하한을 붙여, 무조건 낮추라는 뜻이 아님을 알려 줘요.
  distractorsKo: ['효과가 있는 한 가장 낮은 설정이 연기를 덜 만들어 냅니다.', '효과가 있는 한 가장 낮은 설정이 전극 끝을 덜 달궈 줍니다.']
  blank: effective ← ['effective', 'standard', 'visible', 'default']
  decoy: the surgeon

### 1.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Let's confirm your cut and coag settings before we start.
  ko: 시작 전에 선생님 절개·응고 설정을 같이 확인하시죠.
  chunks: Let's confirm / your cut and coag settings / before / we start / .
  goal: 1 · tag: 설정 확인 · icon: check
  why: Let's로 함께 하자는 제안 꼴이라 혼자 정하지 않고 맞춰 본다는 태도가 담기고, your cut and coag settings가 상대가 정한 값을 직접 짚어요. before we start가 시점을 못 박아요.
  distractorsKo: ['전원을 켜기 전에 선생님 절개·응고 설정을 같이 확인하시죠.', '시작 전에 선생님 절개·응고 설정을 같이 바꾸시죠.']
  blank: before ← ['because', 'before', 'unless', 'although']
  decoy: the pad size
    decoy@0: the pad size your cut and coag settings before we start.
    decoy@1: Let's confirm the pad size before we start.
    decoy@2: Let's confirm your cut and coag settings the pad size we start.
    decoy@3: Let's confirm your cut and coag settings before the pad size.
검토 B가 본 옛 값:
  en: Let's confirm the cut and coag settings with the surgeon before we start.
  ko: 시작 전에 집도의와 절개·응고 설정을 확인합시다.
  chunks: Let's confirm / the cut and coag settings / with the surgeon / before we start / .
  goal: 1 · tag: 설정 확인 · icon: check
  why: Let's로 함께 하자는 제안 꼴이라 혼자 정하지 않고 맞춰 본다는 태도가 담기고, before we start가 시점을 못 박아요.
  distractorsKo: ['집도의와 설정을 확인하기 전에 전원을 켭시다.', '절개·응고 설정은 시작 전에 집도의가 정합니다.']
  blank: before ← ['because', 'before', 'unless', 'although']
  decoy: the pad size

### 1.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: The lowest setting that still works is the safest.
  ko: 효과가 나는 가장 낮은 설정이 가장 안전합니다.
  chunks: The lowest setting / that still works / is / the safest / .
  goal: 2 · tag: 최소 출력 · icon: gear
  why: The lowest setting that still works에서 that still works가 lowest를 제한해, 일이 되는 범위의 맨 아래라는 뜻을 만들어요. is the safest가 그것이 가장 안전하다는 일반 원칙을 말해요. 실제로 어떤 값을 쓸지는 집도의가 정해요.
  distractorsKo: ['효과가 나는 가장 낮은 설정이 연기가 가장 적습니다.', '효과가 나는 가장 낮은 설정이 열이 가장 적게 납니다.']
  blank: lowest ← ['saved', 'usual', 'lowest', 'default']
  decoy: that we saw earlier
    decoy@0: that we saw earlier that still works is the safest.
    decoy@1: The lowest setting that we saw earlier is the safest.
    decoy@2: The lowest setting that still works that we saw earlier the safest.
    decoy@3: The lowest setting that still works is that we saw earlier.
검토 B가 본 옛 값:
  en: We'll use the lowest setting that still works.
  ko: 그래도 작동하는 가장 낮은 설정을 쓸게요.
  chunks: We'll use / the lowest setting / that still works / .
  goal: 2 · tag: 최소 출력 · icon: gear
  why: that still works가 lowest를 제한해서, 일이 되는 범위의 맨 아래라는 뜻을 만들어요.
  distractorsKo: ['그래도 작동하는 가장 낮은 설정을 볼게요.', '그래도 작동하는 가장 낮은 설정을 말해 둘게요.']
  blank: lowest ← ['saved', 'usual', 'lowest', 'default']
  decoy: that we saw earlier

### 1.5 — B와 다른 필드: 없음
지금:
  en: I heard forty for cut and thirty for coag.
  ko: 절개는 40, 응고는 30으로 들었어요.
  chunks: I heard / forty for cut / and thirty / for coag / .
  goal: 1 · tag: 수치 복창 · icon: speech
  why: I heard로 들은 값을 그대로 돌려줘서, 상대가 틀린 곳을 바로 바로잡을 수 있게 해요.
  distractorsKo: ['절개는 40, 응고는 30으로 적었어요.', '절개는 40, 응고는 30으로 복창했어요.']
  blank: cut ← ['blend', 'bipolar', 'spray', 'cut']
  decoy: I asked for
    decoy@0: I asked for forty for cut and thirty for coag.
    decoy@1: I heard I asked for and thirty for coag.
    decoy@2: I heard forty for cut I asked for for coag.
    decoy@3: I heard forty for cut and thirty I asked for.

### 뉘앙스 1·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-setting
    - w-cut
    - w-coag
    - w-set
    cue: '순회간호사 → 순회간호사: 집도의가 방금 출력 값을 말했고, 동료가 기기를 맞췄다. 기기에 나온 값이 집도의 말과 같은지 확인하자고 한다.'
    scale:
    - Is it set yet?
    - Is it set the way the surgeon asked?
    - You did set it exactly how he said, right?
    answerAt: 1
    why: 출력 값은 집도의가 정하고, 간호사는 그 값에 맞춰 두고 복창해요. '맞췄어요?'만 물으면 기준이 빠지고, '정확히 그대로 한 거 맞죠?'처럼 다그치면 동료를 의심하는 말이 돼요. '집도의가 말한 대로'가 기준을 짚으면서 가벼워요.
    example: Is it set the way the surgeon asked?
    exKo: 집도의가 말한 대로 맞춰져 있나요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-setting
    - w-cut
    - w-coag
    - w-surgeon
    - w-set
    cue: '순회간호사 → 순회간호사: 집도의가 방금 출력 값을 말했고, 동료가 기기를 맞췄다. 기기에 나온 값이 집도의 말과 같은지 확인하자고 한다.'
    scale:
    - Is it set yet?
    - Is it set the way the surgeon asked?
    - Is cut set to the cut value and coag to the coag value?
    answerAt: 1
    why: 출력 값은 집도의가 정하고, 간호사는 그 값에 맞춰 기기를 두고 복창해요. '맞췄어요?'만 물으면 무엇이 기준인지 빠지고, 값 이름을 하나씩 길게 짚으면 흐름이 끊겨요. '집도의가 말한 대로'가 기준을 짚으면서 가벼워요.
    example: Is it set the way the surgeon asked?
    exKo: 집도의가 말한 대로 맞춰져 있나요?

### 뉘앙스 1·1 context — B와 다름
지금:
    kind: context
    words:
    - w-setting
    - w-cut
    word: setting
    ko: 설정
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: Your cut setting will be confirmed with the surgeon before we start.
      fix: Before we start, we double-check all the equipment with your surgeon.
      ok: false
    - who: 순회간호사 → 순회간호사
      icon: me
      en: Let's read back the cut setting to the surgeon.
      ok: true
    - who: 수술 기록
      icon: board
      en: ESU setting for cut confirmed with surgeon before start.
      ok: true
    why: 의료진끼리는 cut setting처럼 짧은 말로 바로 통해요. 환자에게 풀이 없이 하면 무슨 뜻인지 모르고 불안해요. 환자에게는 무엇을 확인하는지를 쉬운 말로 전해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-setting
    - w-cut
    word: setting
    ko: 설정
    scenes:
    - who: 수술 중 집도의에게
      icon: me
      en: Pardon the interruption, but regarding the current setting, would you perhaps like me to explain how cut mode differs from coag mode?
      fix: Cut setting is confirmed as you said.
      ok: false
    - who: 순회간호사 → 순회간호사
      icon: me
      en: Let's read back the cut setting to the surgeon.
      ok: true
    - who: 수술 기록
      icon: board
      en: ESU setting for cut confirmed with surgeon before start.
      ok: true
    why: 수술 중 집도의에게는 짧고 정확하게 확인만 전해요. 모드의 차이를 길게 풀어 묻는 것은 흐름을 끊고 지금 필요한 확인이 아니에요.

### 뉘앙스 1·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-setting
    - w-cut
    - w-coag
    - w-set
    - w-read
    - w-back
    who: 순회간호사 → 순회간호사 · 설정 확인
    icon: me
    before:
    - ''
    - I think the settings look about right to me.
    - ''
    options:
    - I think the settings look about right to me.
    - I'll lower the settings a bit on my own to be safe.
    - I'll read the settings back the way the surgeon said them.
    answer: I'll read the settings back the way the surgeon said them.
    notes:
      I think the settings look about right to me.: '''대충 맞아 보인다''는 짐작이라 집도의가 말한 값과 비교한 확인이 아니다.'
      I'll lower the settings a bit on my own to be safe.: 출력은 집도의가 정하는 값이라 간호사가 임의로 낮추면 안 된다.
      I'll read the settings back the way the surgeon said them.: 집도의가 말한 값을 그대로 복창해서 확인이 남는다.
    why: 복창은 값이 집도의의 말과 같은지 소리 내어 맞춰 보는 확인이에요. 눈대중으로 넘기거나 출력을 혼자 바꾸는 것은 역할 밖이에요. 바꾸고 싶으면 집도의에게 먼저 말해요.
    ko: 집도의가 말한 대로 설정을 복창할게요

### order 1 — B와 다름
지금:
  ko 출력 설정 확인 4문장 순서 · why 설정을 먼저 묻고, 설정한 값을 복창하고, 맞게 들었는지 확인받은 뒤, 효과가 나는 가장 낮은 설정이 가장 안전하다고 짚어요.
  - What settings do you want for cut and coag? | 절개와 응고 설정을 어떻게 원하세요? | 질문
  - I'll set it and read the numbers back to you. | 설정하고 수치를 다시 읽어 드릴게요 | 복창
  - Did I read that back correctly? | 제가 맞게 읽었나요? | 확인
  - With that confirmed, the lowest setting that still works is the safest. | 확인됐으니 효과가 나는 가장 낮은 설정이 가장 안전해요 | 최소 출력
검토 B가 본 옛 order:
  ko 출력 설정 확인 4문장 순서 · why 설정을 먼저 묻고, 설정한 값을 복창하고, 맞게 들었는지 확인받은 뒤, 효과가 나는 가장 낮은 출력으로 가요.
  - What settings do you want for cut and coag? | 절개와 응고 설정을 어떻게 원하세요? | 질문
  - I'll set it and read the numbers back to you. | 설정하고 수치를 다시 읽어 드릴게요 | 복창
  - Did I read that back correctly? | 제가 맞게 읽었나요? | 확인
  - With that confirmed, we'll use the lowest setting that still works. | 확인됐으니 그래도 작동하는 가장 낮은 설정을 쓸게요 | 최소 출력

## 2. 패드 피부 밀착 확인 — seed 바뀜, 전부 실음
- persona: Grace Lee (순회간호사) · mood neutral · 세심함 · 확인 방법을 묻는다 · role colleague
- tagline: Pad's on — what should we check before we start?
- brief: 접지 패드가 피부에 완전히 밀착되었는지 확인하세요.
- goals: ['패드 가장자리의 들뜸이 없는지 확인한다', '균일한 밀착으로 화상을 예방한다']
- keyPhrases: ['Check that all edges are flat with no lifting.', 'No gaps, or you risk a burn.', 'The whole pad should contact the skin evenly.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 세심함 · 점검 항목을 짚는다
  - 옛 tagline: Run your hand around the pad edge to make sure it's fully adhered.

### 2.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Check that all edges are flat with no lifting.
  ko: 가장자리가 다 평평하고 들뜬 곳이 없는지 확인하세요.
  chunks: Check / that all edges / are flat / with no lifting / .
  goal: 1 · tag: 가장자리 · icon: magnify
  why: all edges와 no lifting을 한 문장에 두어, 어디를 무엇으로 확인하는지 대상과 기준을 같이 말해요.
  distractorsKo: ['가장자리가 다 보이게 시트를 한쪽으로 걷으세요.', '가장자리 젤은 시간이 지나며 접촉을 나쁘게 해요.']
  blank: flat ← ['flat', 'loose', 'damp', 'wrinkled']
  decoy: that all wires
    decoy@0: that all wires that all edges are flat with no lifting.
    decoy@1: Check that all wires are flat with no lifting.
    decoy@2: Check that all edges that all wires with no lifting.
    decoy@3: Check that all edges are flat that all wires.

### 2.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: No gaps, or you risk a burn.
  ko: 틈이 있으면 화상 위험이 있어요.
  chunks: No gaps, / or you risk / a burn / .
  goal: 2 · tag: 틈 위험 · icon: siren
  why: No gaps를 먼저 말하고 or you risk로 어길 때의 결과를 잇는 경고 짜임이에요.
  distractorsKo: ['틈이 있으면 가장자리가 더 들떠요.', '틈이 있으면 새 패드로 바꿔요.']
  blank: burn ← ['clot', 'burn', 'leak', 'fever']
  decoy: a nick
    decoy@0: a nick or you risk a burn.
    decoy@1: No gaps, a nick a burn.
    decoy@2: No gaps, or you risk a nick.

### 2.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The whole pad should contact the skin evenly.
  ko: 패드 전체가 피부에 고르게 닿아야 해요.
  chunks: The whole pad / should contact / the skin / evenly / .
  goal: 2 · tag: 고른 접촉 · icon: check
  why: should는 단정 대신 기준을 제시하는 말이고, evenly가 전체가 같은 정도로 닿아야 함을 보태요.
  distractorsKo: ['패드 전체가 고르게 닿게 몸을 반듯하게 눕혀요.', '패드 크기는 몸집에 잘 맞아야 해요.']
  blank: evenly ← ['partly', 'loosely', 'evenly', 'briefly']
  decoy: the sheet
    decoy@0: the sheet should contact the skin evenly.
    decoy@1: The whole pad the sheet the skin evenly.
    decoy@2: The whole pad should contact the sheet evenly.
    decoy@3: The whole pad should contact the skin the sheet.

### 2.3 — B와 다른 필드: distractorsKo
지금:
  en: Run your hand around the pad edge to check for lifting.
  ko: 패드 가장자리를 손으로 훑어 들뜸을 확인하세요.
  chunks: Run your hand / around the pad edge / to check / for lifting / .
  goal: 1 · tag: 손으로 확인 · icon: magnify
  why: Run your hand around는 눈으로만 보지 말고 손끝으로 훑으라는 방법을 구체적으로 알려 줘요.
  distractorsKo: ['들뜸을 확인할 가장자리 주변을 정리하세요.', '패드 가장자리는 들뜨기 쉬운 곳이에요.']
  blank: edge ← ['center', 'cable', 'handle', 'edge']
  decoy: around the cart
    decoy@0: around the cart around the pad edge to check for lifting.
    decoy@1: Run your hand around the cart to check for lifting.
    decoy@2: Run your hand around the pad edge around the cart for lifting.
    decoy@3: Run your hand around the pad edge to check around the cart.
검토 B가 본 옛 값:
  en: Run your hand around the pad edge to check for lifting.
  ko: 패드 가장자리를 손으로 훑어 들뜸을 확인하세요.
  chunks: Run your hand / around the pad edge / to check / for lifting / .
  goal: 1 · tag: 손으로 확인 · icon: magnify
  why: Run your hand around는 눈으로만 보지 말고 손끝으로 훑으라는 방법을 구체적으로 알려 줘요.
  distractorsKo: ['가장자리가 들뜬 패드는 바로 새것으로 바꾸세요.', '패드 가장자리는 들뜨기 쉬운 곳이에요.']
  blank: edge ← ['center', 'cable', 'handle', 'edge']
  decoy: around the cart

### 2.4 — B와 다른 필드: 없음
지금:
  en: Even a small gap can cause a burn.
  ko: 작은 틈도 화상을 일으킬 수 있어요.
  chunks: Even a small gap / can cause / a burn / .
  goal: 2 · tag: 작은 틈 · icon: siren
  why: Even이 크지 않아도라는 뜻을 더해, 작은 틈이라고 가볍게 넘기지 말라는 경고가 돼요.
  distractorsKo: ['작은 주름도 화상을 일으킬 수 있어요.', '작은 틈도 접착을 약하게 해요.']
  blank: cause ← ['cause', 'stop', 'treat', 'relieve']
  decoy: can hide
    decoy@0: can hide can cause a burn.
    decoy@1: Even a small gap can hide a burn.
    decoy@2: Even a small gap can cause can hide.

### 2.5 — B와 다른 필드: 없음
지금:
  en: Feel for any lifted corner before we start.
  ko: 시작 전에 들뜬 모서리가 있는지 손으로 느껴 보세요.
  chunks: Feel / for any lifted corner / before we start / .
  goal: 1 · tag: 시작 전 점검 · icon: check
  why: Feel for는 눈보다 손으로 더듬어 찾는 감각 동사라 눈에 안 띄는 들뜸까지 찾고, before we start가 시점이에요.
  distractorsKo: ['드레이프를 덮기 전에 들뜬 모서리가 있는지 손으로 느껴 보세요.', '들뜬 모서리가 있는지 느껴 보기 전에 손을 닦아요.']
  blank: corner ← ['label', 'corner', 'tube', 'wheel']
  decoy: for any loose cable
    decoy@0: for any loose cable for any lifted corner before we start.
    decoy@1: Feel for any loose cable before we start.
    decoy@2: Feel for any lifted corner for any loose cable.

### 뉘앙스 2·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-check
    - w-edge
    - w-pad
    - w-lift
    cue: '순회간호사 → 순회간호사: 패드를 붙인 직후다. 들뜬 곳을 놓치지 않도록, 눈으로 훑는 데서 그치지 말고 확인하는 방법까지 짚어 청한다.'
    scale:
    - Does the pad look okay to you?
    - Is the pad down all the way around?
    - Run a hand along the whole pad edge.
    answerAt: 2
    why: 패드 가장자리가 들뜨면 접촉 면적이 줄어 전류가 한곳에 몰릴 수 있어요. '괜찮아 보여요?'는 눈대중으로 끝나기 쉽고, 손으로 가장자리를 따라 훑으면 들뜬 곳을 실제로 찾아요. 어떻게 확인할지까지 짚으면 같은 곳을 봐요.
    example: Run a hand along the whole pad edge.
    exKo: 패드 가장자리를 따라 손으로 훑어 봐요.

### 뉘앙스 2·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pad
    - w-edge
    word: pad
    ko: 패드
    scenes:
    - who: 순회간호사 → 순회간호사
      icon: me
      en: Is the pad flat all the way around the edge?
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: The return electrode pad must keep edge lift to a minimum or current density rises.
      fix: We'll stick a flat pad on your leg and check that it stays stuck down.
      ok: false
    - who: 수술 기록
      icon: board
      en: Return pad applied; edges flat, full skin contact.
      ok: true
    why: 동료끼리는 edge lift 같은 말이 정확하고 빨라요. 환자에게 풀이 없이 하면 무슨 뜻인지 모르고 걱정만 커져요. 환자에게는 무엇을 붙이고 무엇을 확인하는지를 쉬운 말로 전해요.

### 뉘앙스 2·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-check
    - w-pad
    - w-edge
    - w-lift
    who: 순회간호사 → 순회간호사 · 가장자리 확인
    icon: me
    before:
    - ''
    - It looks stuck, so it's probably fine.
    - ''
    options:
    - Let's feel around the pad edge for any lift.
    - It looks stuck, so it's probably fine.
    - Tape the corners down and we won't need to look again.
    answer: Let's feel around the pad edge for any lift.
    notes:
      Let's feel around the pad edge for any lift.: 손으로 가장자리를 훑는 구체적 확인이라 들뜬 곳을 실제로 찾는다.
      It looks stuck, so it's probably fine.: 보이는 것만으로 '아마 괜찮다'고 넘겨서 들뜬 곳을 확인하지 않는다.
      Tape the corners down and we won't need to look again.: 테이프로 눌러 놓고 다시 안 보겠다는 말이라 밀착 확인을 건너뛴다.
    why: 눈으로 붙어 보이는 것과 가장자리 전체가 닿아 있는 것은 달라요. 손으로 확인하는 것이 확실하고, 들뜬 패드를 임시로 눌러 두고 넘어가는 것은 확인이 아니에요.
    ko: 패드 가장자리에 들뜬 곳이 없는지 손으로 느껴 봐요

### order 2 — B와 같음
지금:
  ko 패드 밀착 확인 4문장 순서 · why 손으로 가장자리를 훑고, 들뜬 모서리를 찾고, 모든 모서리를 확인한 뒤, 전체가 고르게 닿는다고 알려요.
  - Run your hand around the pad edge. | 패드 가장자리를 손으로 훑으세요 | 훑기
  - Feel for any lifted corner as you go around it. | 돌면서 들뜬 모서리가 없는지 느껴 보세요 | 촉감
  - With every corner checked, confirm all edges are flat. | 모든 모서리를 봤으면 가장자리가 평평한지 확인하세요 | 확인
  - Tell me when the whole pad contacts the skin evenly. | 패드 전체가 피부에 고르게 닿으면 알려 주세요 | 보고

## 3. 소작기 작동 점검 — seed 바뀜, 전부 실음
- persona: Tyler Hunt (생체의공 담당자) · mood neutral · 기계에 밝음 · 요청을 받아 함께 확인한다 · role colleague
- tagline: You called about the ESU tone sounding off?
- brief: 절개 전 소작기 작동과 알람을 점검하세요.
- goals: ['소작기의 작동과 알람을 점검한다', '이상이 없음을 확인하고 준비를 마친다']
- keyPhrases: ['Power it on and confirm the tone works.', 'Check the pad contact alarm is active.', "Everything reads normal, we're good to go."]
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 생체의공 담당자 · neutral · 기계에 밝음 · 점검 결과를 알린다
  - 옛 tagline: Let's test the unit and check the alarms before the incision.

### 3.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Power it on and confirm the tone works.
  ko: 전원을 켜고 알림음이 작동하는지 확인하세요.
  chunks: Power it on / and confirm / the tone works / .
  goal: 1 · tag: 전원 점검 · icon: gear
  why: Power it on과 confirm the tone works를 and로 이어, 켜는 일과 확인하는 일을 순서대로 말해요.
  distractorsKo: ['알림음을 들을 수 있게 볼륨을 키우세요.', '전원을 켠 장비는 스스로 점검을 시작해요.']
  blank: tone ← ['fan', 'cord', 'tone', 'wheel']
  decoy: the cart rolls
    decoy@0: the cart rolls and confirm the tone works.
    decoy@1: Power it on the cart rolls the tone works.
    decoy@2: Power it on and confirm the cart rolls.

### 3.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Check the pad contact alarm is active.
  ko: 패드 접촉 경보가 활성화되어 있는지 확인하세요.
  chunks: Check / the pad contact alarm / is active / .
  goal: 1 · tag: 경보 활성 · icon: bell
  why: Check ... is active로 경보가 있다는 것뿐 아니라 켜져 있는 상태까지 확인하라고 해요.
  distractorsKo: ['접촉 경보를 켤 패드 선을 본체에 꽂으세요.', '패드 접촉 경보는 패드가 연결돼야 활성화돼요.']
  blank: active ← ['sterile', 'new', 'nearby', 'active']
  decoy: the cable light
    decoy@0: the cable light the pad contact alarm is active.
    decoy@1: Check the cable light is active.
    decoy@2: Check the pad contact alarm the cable light.

### 3.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Everything reads normal, we're good to go.
  ko: 모두 정상으로 나오니 진행해도 좋습니다.
  chunks: Everything / reads normal, / we're good to go / .
  goal: 2 · tag: 진행 신호 · icon: check
  why: Everything reads normal로 근거를 먼저 말하고 we're good to go로 결론을 이어, 근거 없이 괜찮다고만 하지 않아요.
  distractorsKo: ['모두 정상으로 나오는지 보고 진행합시다.', '모두 정상으로 나오니 대기로 둬도 좋습니다.']
  blank: normal ← ['normal', 'sterile', 'early', 'heavy']
  decoy: we're good to wait
    decoy@0: we're good to wait reads normal, we're good to go.
    decoy@1: Everything we're good to wait we're good to go.
    decoy@2: Everything reads normal, we're good to wait.
검토 B가 본 옛 값:
  en: Everything reads normal, we're good to go.
  ko: 모두 정상으로 나오니 진행해도 좋습니다.
  chunks: Everything reads normal, / we're good / to go / .
  goal: 2 · tag: 진행 신호 · icon: check
  why: Everything reads normal로 근거를 먼저 말하고 we're good to go로 결론을 이어, 근거 없이 괜찮다고만 하지 않아요.
  distractorsKo: ['모두 정상으로 나오는지 보고 진행합시다.', '모두 정상으로 나오니 대기로 둬도 좋습니다.']
  blank: normal ← ['normal', 'sterile', 'early', 'heavy']
  decoy: we're good to wait

### 3.3 — B와 다른 필드: 없음
지금:
  en: Let's test the unit before the incision.
  ko: 절개 전에 기기를 시험해 봅시다.
  chunks: Let's test / the unit / before the incision / .
  goal: 1 · tag: 작동 시험 · icon: gear
  why: Let's test로 팀이 함께 하는 일로 말하고, before the incision이 시험을 끝내야 하는 때를 못 박아요.
  distractorsKo: ['기기를 시험하기 전에 전원을 켭시다.', '기기는 설명서대로 시험합니다.']
  blank: test ← ['clean', 'test', 'move', 'count']
  decoy: the table
    decoy@0: the table the unit before the incision.
    decoy@1: Let's test the table before the incision.
    decoy@2: Let's test the unit the table.

### 3.4 — B와 다른 필드: chunks, decoy
지금:
  en: We're good to go once the alarm checks out.
  ko: 경보가 이상 없으면 진행해도 됩니다.
  chunks: We're good to go / once / the alarm / checks out / .
  goal: 2 · tag: 진행 조건 · icon: check
  why: once는 조건이 끝나는 순간을 가리켜서, 경보 확인이 끝나기 전에는 진행하지 않는다는 뜻이에요.
  distractorsKo: ['경보가 울리면 사용을 멈추고 점검합니다.', '경보가 이상 없으면 기록해도 됩니다.']
  blank: alarm ← ['bed', 'lamp', 'alarm', 'door']
  decoy: the cart
    decoy@0: the cart once the alarm checks out.
    decoy@1: We're good to go the cart the alarm checks out.
    decoy@2: We're good to go once the cart checks out.
    decoy@3: We're good to go once the alarm the cart.
검토 B가 본 옛 값:
  en: We're good to go once the alarm checks out.
  ko: 경보가 이상 없으면 진행해도 됩니다.
  chunks: We're good / to go / once the alarm / checks out / .
  goal: 2 · tag: 진행 조건 · icon: check
  why: once는 조건이 끝나는 순간을 가리켜서, 경보 확인이 끝나기 전에는 진행하지 않는다는 뜻이에요.
  distractorsKo: ['경보가 울리면 사용을 멈추고 점검합니다.', '경보가 이상 없으면 기록해도 됩니다.']
  blank: alarm ← ['bed', 'lamp', 'alarm', 'door']
  decoy: once the cart

### 3.5 — B와 다른 필드: 없음
지금:
  en: I'll document that the unit passed the check.
  ko: 기기가 점검을 통과했다고 기록할게요.
  chunks: I'll document / that the unit / passed the check / .
  goal: 2 · tag: 기록 약속 · icon: pencil
  why: I'll document로 기록을 내가 맡겠다는 약속을 하고, that절이 무엇을 기록하는지 말해요.
  distractorsKo: ['기기가 통과했다고 말씀드릴게요.', '기기 일련번호를 점검표에 기록할게요.']
  blank: passed ← ['failed', 'missed', 'ended', 'passed']
  decoy: that the unit failed
    decoy@0: that the unit failed that the unit passed the check.
    decoy@1: I'll document that the unit failed passed the check.
    decoy@2: I'll document that the unit that the unit failed.

### 뉘앙스 3·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-test
    - w-unit
    - w-incision
    - w-check
    cue: '순회간호사 → 생체의공 담당자: 소작기 알림음이 가끔 이상하게 들린다. 담당자에게 정중하게 한번 봐 달라고 청한다.'
    scale:
    - Could you test the unit before the incision?
    - Test the unit right now, please.
    - Nobody is to use this unit until it's been tested.
    answerAt: 0
    why: 기기를 점검하고 고치는 것은 생체의공 담당자의 일이라, 무엇을 언제 봐 달라는지 정중하게 청하는 말이 맞아요. '지금 당장'은 급하지 않은 점검에 재촉이 되고, '아무도 쓰지 말라'는 담당자에게 명령하는 말이에요. 쓸지 말지는 기관 지침과 담당자 판단을 따라요.
    example: Could you test the unit before the incision?
    exKo: 절개 전에 기기를 시험해 주시겠어요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-test
    - w-unit
    - w-incision
    - w-check
    cue: '순회간호사 → 생체의공 담당자: 소작기 알림음이 가끔 이상하게 들린다. 담당자에게 정중하게 한번 봐 달라고 청한다.'
    scale:
    - Could you take a look at the unit?
    - Please test the unit before the incision.
    - Nobody uses the unit until it's tested.
    answerAt: 0
    why: 기기를 점검하고 고치는 것은 생체의공 담당자의 일이라, 부탁하는 말투가 맞아요. 시험을 요청하는 것은 괜찮지만 '아무도 쓰지 말라'고 금지하는 것은 담당자에게 명령하는 말이 돼요. 쓸지 말지는 기관 지침과 담당자 판단을 따라요.
    example: Could you take a look at the unit?
    exKo: 기기를 좀 봐 주시겠어요?

### 뉘앙스 3·1 context — B와 같음
지금:
    kind: context
    words:
    - w-alarm
    - w-pad
    word: alarm
    ko: 경보
    scenes:
    - who: 순회간호사 → 생체의공 담당자
      icon: me
      en: The pad contact alarm didn't sound when I tested it.
      ok: true
    - who: 수술 기록
      icon: board
      en: Pad contact alarm active; unit passed pre-use check.
      ok: true
    - who: 수술 중 집도의에게
      icon: me
      en: Sorry to interrupt, but I think the alarm might possibly be about the pad, maybe, if you have a moment.
      fix: The pad contact alarm is on, please hold cautery.
      ok: false
    why: 경보가 울린 순간에는 짧고 분명하게 말해요. 돌려 말하면 무슨 일인지, 지금 무엇을 해야 하는지 전해지지 않아요.

### 뉘앙스 3·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-test
    - w-unit
    - w-alarm
    - w-check
    who: 순회간호사 → 생체의공 담당자 · 기기 점검 요청
    icon: me
    before:
    - ''
    - The unit is fine; I tested it myself yesterday.
    - ''
    options:
    - The unit is fine; I tested it myself yesterday.
    - Could you test the alarm on the unit before we start?
    - I'll open the unit up and fix the alarm myself.
    answer: Could you test the alarm on the unit before we start?
    notes:
      The unit is fine; I tested it myself yesterday.: 어제 한 점검을 근거로 오늘 상태를 보장해서, 담당자의 점검 기회를 막는다.
      Could you test the alarm on the unit before we start?: 시작 전에 경보를 시험해 달라고 정중히 청해서, 담당자가 점검할 수 있다.
      I'll open the unit up and fix the alarm myself.: 기기 수리는 담당자의 일이라 간호사가 직접 열어 고치겠다는 말은 맞지 않다.
    why: 점검과 수리는 생체의공 담당자가 해요. 간호사는 이상을 말하고 시험을 요청해요. 어제의 점검을 근거로 괜찮다고 하거나 직접 고치겠다는 것은 맞지 않아요.
    ko: 시작 전에 기기 경보를 시험해 주실래요?

### order 3 — B와 같음
지금:
  ko 소작기 작동 점검 4문장 순서 · why 전원을 켜고 알림음을 보고, 경보가 켜져 있는지 확인한 뒤, 정상이면 통과 기록을 남기고, 기록이 끝나야 진행해요.
  - Power it on and confirm the tone works. | 전원을 켜고 알림음이 작동하는지 확인하세요 | 전원
  - With the tone working, check the pad contact alarm is active. | 알림음이 나면 패드 접촉 경보가 활성인지 확인하세요 | 경보
  - Everything reads normal, so I'll document that the unit passed. | 모두 정상이니 기기가 통과했다고 기록할게요 | 기록
  - With that documented, we're good to go before the incision. | 기록했으니 절개 전에 진행해도 좋습니다 | 진행

## 4. 활성 전극 보관 — seed 바뀜, 전부 실음
- persona: Sarah Kim (스크럽테크) · mood neutral · 손이 빠름 · 일을 서둘러 처리한다 · role colleague
- tagline: He's done with the pencil for now — I'll just set it down on the drapes.
- brief: 사용하지 않는 활성 전극을 holster에 안전하게 보관하세요.
- goals: ['활성 전극을 holster에 보관한다', '우발적 작동으로 인한 화재를 예방한다']
- keyPhrases: ["Always holster the pencil when it's idle.", 'Never leave it loose on the drapes.', 'That keeps an accidental activation off the patient.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 스크럽테크 · neutral · 안전 습관이 몸에 뱀 · 습관을 상기시킨다
  - 옛 tagline: When it's not in use, park the active electrode in its holster.

### 4.0 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Always holster the pencil when it's idle.
  ko: 사용하지 않을 때는 항상 전극봉을 홀스터에 넣으세요.
  chunks: Always holster / the pencil / when it's idle / .
  goal: 1 · tag: 전극봉 보관 · icon: shield
  why: Always가 예외 없이를, when it's idle이 그 조건인 쓰지 않는 순간을 짚어요. holster는 명사를 동사로 써서 홀스터에 넣다를 한 단어로 말해요.
  distractorsKo: ['홀스터에 넣을 전극봉의 선을 모두 풀어 두세요.', '홀스터는 시작 전에 드레이프에 고정해 둬요.']
  blank: idle ← ['idle', 'active', 'broken', 'new']
  decoy: when it's sterile
    decoy@0: when it's sterile the pencil when it's idle.
    decoy@1: Always holster when it's sterile when it's idle.
    decoy@2: Always holster the pencil when it's sterile.
검토 B가 본 옛 값:
  en: Always holster the pencil when it's idle.
  ko: 사용하지 않을 때는 항상 전극봉을 holster에 넣으세요.
  chunks: Always holster / the pencil / when it's idle / .
  goal: 1 · tag: 전극봉 보관 · icon: shield
  why: Always가 예외 없이를, when it's idle이 그 조건인 쓰지 않는 순간을 짚어요. holster는 명사를 동사로 써서 홀스터에 넣다를 한 단어로 말해요.
  distractorsKo: ['전극봉을 holster에 넣었으면 선은 수술포 위에 곧게 펴세요.', 'holster는 시작 전에 드레이프에 고정해 둬요.']
  blank: idle ← ['idle', 'active', 'broken', 'new']
  decoy: when it's sterile

### 4.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Never leave it loose on the drapes.
  ko: 수술포 위에 그냥 헐겁게 두지 마세요.
  chunks: Never leave it / loose / on the drapes / .
  goal: 2 · tag: 금지 행동 · icon: siren
  why: Never는 어떤 경우에도 하지 않는 일을 강조하는 부정 명령이고, loose on the drapes로 어디에 어떤 상태로 두면 안 되는지 말해요.
  distractorsKo: ['전선을 바닥에 늘어뜨리지 마세요.', '수술포 위에 날카로운 기구를 그냥 두지 마세요.']
  blank: loose ← ['bent', 'loose', 'cold', 'stiff']
  decoy: wet
    decoy@0: wet loose on the drapes.
    decoy@1: Never leave it wet on the drapes.
    decoy@2: Never leave it loose wet.

### 4.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: That keeps an accidental activation off the patient.
  ko: 그래야 우발적인 작동이 환자에게 닿지 않습니다.
  chunks: That keeps / an accidental activation / off the patient / .
  goal: 2 · tag: 이유 설명 · icon: shield
  why: That이 앞의 holster 습관을 가리키고, keeps A off B 꼴로 무엇이 어디에 닿지 않게 하는지 말해요.
  distractorsKo: ['그래야 전극봉 선이 다른 기구에 덜 엉킵니다.', '그래야 전극봉 팁이 덜 더러워지고 오래갑니다.']
  blank: accidental ← ['early', 'extra', 'accidental', 'audible']
  decoy: off the drapes
    decoy@0: off the drapes an accidental activation off the patient.
    decoy@1: That keeps off the drapes off the patient.
    decoy@2: That keeps an accidental activation off the drapes.

### 4.3 — B와 다른 필드: ko, chunks, distractorsKo
지금:
  en: When it's not in use, park it in the holster.
  ko: 사용하지 않을 때는 홀스터에 넣어 두세요.
  chunks: When / it's not in use, / park it / in the holster / .
  goal: 1 · tag: 보관 습관 · icon: pushpin
  why: park it은 잠깐 세워 두다라는 말맛이라 쓰고 내버려 두는 게 아니라 정해진 자리에 두라는 뜻이에요.
  distractorsKo: ['홀스터에 넣기 전에 팁에 묻은 찌꺼기를 닦으세요.', '사용하지 않을 때도 전극봉은 멸균 상태로 두세요.']
  blank: holster ← ['basin', 'bag', 'sleeve', 'holster']
  decoy: in the basin
    decoy@0: in the basin it's not in use, park it in the holster.
    decoy@1: When in the basin park it in the holster.
    decoy@2: When it's not in use, in the basin in the holster.
    decoy@3: When it's not in use, park it in the basin.
검토 B가 본 옛 값:
  en: When it's not in use, park it in the holster.
  ko: 사용하지 않을 때는 holster에 넣어 두세요.
  chunks: When it's not / in use, / park it / in the holster / .
  goal: 1 · tag: 보관 습관 · icon: pushpin
  why: park it은 잠깐 세워 두다라는 말맛이라 쓰고 내버려 두는 게 아니라 정해진 자리에 두라는 뜻이에요.
  distractorsKo: ['holster에 넣기 전에 팁에 묻은 찌꺼기를 닦으세요.', '사용하지 않을 때도 전극봉은 멸균 상태로 두세요.']
  blank: holster ← ['basin', 'bag', 'sleeve', 'holster']
  decoy: in the basin

### 4.4 — B와 다른 필드: 없음
지금:
  en: A loose pencil on the drapes can catch fire.
  ko: 수술포 위의 헐거운 전극봉은 불이 붙을 수 있어요.
  chunks: A loose pencil / on the drapes / can catch / fire / .
  goal: 2 · tag: 화재 위험 · icon: fire
  why: A loose pencil on the drapes가 위험이 생기는 조건이고 can catch fire가 결과예요. can은 반드시가 아니라 가능성을 말해요.
  distractorsKo: ['수술포 위의 헐거운 전극봉은 쉽게 밀릴 수 있어요.', '수술포 위의 헐거운 전극봉은 바닥에 떨어질 수 있어요.']
  blank: loose ← ['loose', 'damp', 'dull', 'cracked']
  decoy: on the floor
    decoy@0: on the floor on the drapes can catch fire.
    decoy@1: A loose pencil on the floor can catch fire.
    decoy@2: A loose pencil on the drapes on the floor fire.
    decoy@3: A loose pencil on the drapes can catch on the floor.

### 4.5 — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's holster it every time between uses.
  ko: 쓸 때마다 매번 홀스터에 넣읍시다.
  chunks: Let's holster it / every time / between uses / .
  goal: 1 · tag: 매번 습관 · icon: handshake2
  why: Let's로 팀이 함께 지키는 습관으로 말하고, every time between uses가 쓰고 난 사이마다라는 반복을 못 박아요.
  distractorsKo: ['홀스터에 넣을 선을 매번 정리합시다.', '홀스터는 전극봉을 꽂는 통입니다.']
  blank: holster ← ['wipe', 'holster', 'hand', 'bag']
  decoy: for the team
    decoy@0: for the team every time between uses.
    decoy@1: Let's holster it for the team between uses.
    decoy@2: Let's holster it every time for the team.
검토 B가 본 옛 값:
  en: Let's holster it every time between uses.
  ko: 쓸 때마다 매번 holster에 넣읍시다.
  chunks: Let's holster it / every time / between uses / .
  goal: 1 · tag: 매번 습관 · icon: handshake2
  why: Let's로 팀이 함께 지키는 습관으로 말하고, every time between uses가 쓰고 난 사이마다라는 반복을 못 박아요.
  distractorsKo: ['holster에 넣은 뒤에는 매번 선을 정리합시다.', 'holster는 전극봉을 꽂는 통입니다.']
  blank: holster ← ['wipe', 'holster', 'hand', 'bag']
  decoy: for the team

### 뉘앙스 4·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-holster
    - w-pencil
    - w-idle
    cue: '순회간호사 → 스크럽테크: 활성 전극봉이 수술포 위에 놓여 있다. 멸균 필드는 스크럽테크가 다루므로, 지적하지 않고 평소 규칙을 짧게 짚어 홀스터에 넣게 한다.'
    scale:
    - Can the pencil go in the holster?
    - Pencil in the holster when it's idle.
    - Holster that pencil right now.
    answerAt: 1
    why: 멸균 필드 위의 전극봉은 스크럽한 사람이 다뤄요. 순회간호사는 말로 부탁해요. '지금 당장'은 급한 위험일 때 쓰고, 평소에는 '쓰지 않을 때는 홀스터에'처럼 규칙을 짚는 말이 가볍고 분명해요.
    example: Pencil in the holster when it's idle.
    exKo: 쓰지 않을 때는 전극봉을 홀스터에 넣어 주세요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-holster
    - w-pencil
    - w-idle
    cue: '순회간호사 → 스크럽테크: 활성 전극봉이 수술포 위에 놓여 있다. 멸균 필드는 스크럽테크가 다루므로, 지적하지 않고 holster에 넣어 달라고 부드럽게 부탁한다.'
    scale:
    - Can the pencil go in the holster?
    - Pencil in the holster when it's idle.
    - Holster that pencil right now.
    answerAt: 1
    why: 멸균 필드 위의 전극봉은 스크럽한 사람이 다뤄요. 순회간호사는 말로 부탁해요. '지금 당장'은 급한 위험일 때 쓰고, 평소에는 '쓰지 않을 때는 holster에'처럼 규칙을 짚는 말이 가볍고 분명해요.
    example: Pencil in the holster when it's idle.
    exKo: 쓰지 않을 때는 전극봉을 holster에 넣어 주세요.

### 뉘앙스 4·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pencil
    - w-holster
    word: pencil
    ko: 전극봉
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: A sterile electrosurgical pencil will rest in its holster whenever it isn't activated.
      fix: The surgeon's cutting tool will be set down safely whenever it isn't being used.
      ok: false
    - who: 순회간호사 → 스크럽테크
      icon: me
      en: Could the pencil go back in the holster between uses?
      ok: true
    - who: 수술 기록
      icon: board
      en: Active pencil kept in holster when not in use.
      ok: true
    why: 동료끼리는 pencil, holster가 바로 통해요. 환자에게 이 말을 풀이 없이 하면 무슨 도구인지 알 수 없어요. 환자에게는 무엇을 안전하게 둔다는 사실만 쉬운 말로 전해요.

### 뉘앙스 4·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-pencil
    - w-holster
    - w-idle
    - w-leave
    who: 순회간호사 → 스크럽테크 · 전극봉 보관
    icon: me
    before:
    - ''
    - I'll just tuck the pencil under the drape for you.
    - ''
    options:
    - I'll just tuck the pencil under the drape for you.
    - It's fine on the drapes if nobody is activating it.
    - Could the pencil go in the holster when it's idle?
    answer: Could the pencil go in the holster when it's idle?
    notes:
      I'll just tuck the pencil under the drape for you.: 멸균 필드 위 전극봉을 순회간호사가 직접 만지겠다는 말이고, 수술포 밑은 보관 자리도 아니다.
      It's fine on the drapes if nobody is activating it.: 작동하지 않으면 수술포 위에 둬도 된다는 말이라, 우발적 작동 위험을 놓친다.
      Could the pencil go in the holster when it's idle?: 멸균 필드를 다루는 스크럽테크에게 홀스터에 넣어 달라고 부탁한다.
    why: 순회간호사는 멸균 필드의 기구를 직접 만지지 않고 말로 부탁해요. 활성 전극봉은 쓰지 않을 때 홀스터에 두는 것이 원칙이고, 수술포 위나 밑에 두는 것은 안전하지 않아요.
    ko: 쓰지 않을 때는 전극봉을 홀스터에 넣어 주실래요?
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-pencil
    - w-holster
    - w-idle
    - w-leave
    who: 순회간호사 → 스크럽테크 · 전극봉 보관
    icon: me
    before:
    - ''
    - I'll just tuck the pencil under the drape for you.
    - ''
    options:
    - I'll just tuck the pencil under the drape for you.
    - It's fine on the drapes if nobody is activating it.
    - Could the pencil go in the holster when it's idle?
    answer: Could the pencil go in the holster when it's idle?
    notes:
      I'll just tuck the pencil under the drape for you.: 멸균 필드 위 전극봉을 순회간호사가 직접 만지겠다는 말이고, 수술포 밑은 보관 자리도 아니다.
      It's fine on the drapes if nobody is activating it.: 작동하지 않으면 수술포 위에 둬도 된다는 말이라, 우발적 작동 위험을 놓친다.
      Could the pencil go in the holster when it's idle?: 멸균 필드를 다루는 스크럽테크에게 holster에 넣어 달라고 부탁한다.
    why: 순회간호사는 멸균 필드의 기구를 직접 만지지 않고 말로 부탁해요. 활성 전극봉은 쓰지 않을 때 holster에 두는 것이 원칙이고, 수술포 위나 밑에 두는 것은 안전하지 않아요.
    ko: 쓰지 않을 때는 전극봉을 holster에 넣어 주실래요?

### order 4 — B와 다름
지금:
  ko 전극봉 보관 4문장 순서 · why 위험을 먼저 말하고, 보관 규칙을 정하고, 그렇게 하면 무엇을 막는지 이유를 대고, 마지막에 서로 상기시키자고 닫아요.
  - A loose active pencil on the drapes can catch fire. | 수술포 위의 헐거운 활성 전극봉은 불이 붙을 수 있어요 | 위험
  - So when it's not in use, park it in the holster. | 그러니 쓰지 않을 때는 홀스터에 넣어 두세요 | 규칙
  - Doing so keeps an accidental activation off the patient. | 그렇게 하면 우발적 작동이 환자에게 닿지 않아요 | 이유
  - To keep that activation off the patient, let's remind each other to holster it. | 그런 작동이 환자에게 닿지 않게 홀스터에 넣자고 서로 상기시킵시다 | 습관
검토 B가 본 옛 order:
  ko 전극봉 보관 4문장 순서 · why 위험을 먼저 말하고, 보관 규칙을 정하고, 그렇게 하면 무엇을 막는지 이유를 대고, 마지막에 서로 상기시키자고 닫아요.
  - A loose active pencil on the drapes can catch fire. | 수술포 위의 헐거운 활성 전극봉은 불이 붙을 수 있어요 | 위험
  - So when it's not in use, park it in the holster. | 그러니 쓰지 않을 때는 holster에 넣어 두세요 | 규칙
  - Doing so keeps an accidental activation off the patient. | 그렇게 하면 우발적 작동이 환자에게 닿지 않아요 | 이유
  - To keep that activation off the patient, let's remind each other to holster it. | 그런 작동이 환자에게 닿지 않게 holster에 넣자고 서로 상기시킵시다 | 습관

## 5. 연기 배출 확인 — seed 바뀜, 전부 실음
- persona: Kevin Brooks (순회간호사) · mood neutral · 진행에 집중함 · 진행을 알린다 · role colleague
- tagline: The surgeon's about to start cauterizing — anything left before we go?
- brief: 소작 연기를 배출하도록 smoke evacuation을 확인하세요.
- goals: ['연기 배출 장치를 작동시킨다', '흡인구를 발생원 가까이 유지한다']
- keyPhrases: ['Switch on the smoke evacuator before we cauterize.', 'Keep the nozzle close to the source.', 'Surgical smoke is a real inhalation hazard.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 직원 안전을 챙김 · 장비 사용을 권한다
  - 옛 tagline: Turn on the smoke evacuator so we're not breathing the plume.

### 5.0 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Switch on the smoke evacuator before we cauterize.
  ko: 소작하기 전에 연기 배출기를 켜세요.
  chunks: Switch on / the smoke evacuator / before we cauterize / .
  goal: 1 · tag: 배출기 켜기 · icon: gear
  why: Switch on은 켜다를 짧게 말하는 구동사이고, before we cauterize가 소작을 시작하기 전이라는 시점을 정해요.
  distractorsKo: ['연기 배출기에는 필터가 달렸어요.', '연기 배출기를 켜기 전에 전원 코드를 꽂으세요.']
  blank: cauterize ← ['drape', 'irrigate', 'cauterize', 'count']
  decoy: before we count
    decoy@0: before we count the smoke evacuator before we cauterize.
    decoy@1: Switch on before we count before we cauterize.
    decoy@2: Switch on the smoke evacuator before we count.
검토 B가 본 옛 값:
  en: Switch on the smoke evacuator before we cauterize.
  ko: 소작하기 전에 연기 배출기를 켜세요.
  chunks: Switch on / the smoke evacuator / before we cauterize / .
  goal: 1 · tag: 배출기 켜기 · icon: gear
  why: Switch on은 켜다를 짧게 말하는 구동사이고, before we cauterize가 소작을 시작하기 전이라는 시점을 정해요.
  distractorsKo: ['켜진 배출기의 호스를 곧게 펴세요.', '연기 배출기를 켜기 전에 전원 코드를 꽂으세요.']
  blank: cauterize ← ['drape', 'irrigate', 'cauterize', 'count']
  decoy: before we count

### 5.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Keep the nozzle close to the source.
  ko: 흡인구를 발생원 가까이 유지하세요.
  chunks: Keep the nozzle / close / to the source / .
  goal: 2 · tag: 흡인구 위치 · icon: pushpin
  why: Keep ... close는 한 번 놓고 끝이 아니라 계속 가까이 두라는 뜻이고, to the source가 어디에 가깝게 둘지 정해요.
  distractorsKo: ['가까이 둘 흡인구를 호스에 연결하세요.', '흡인구는 연기를 빨아들입니다.']
  blank: nozzle ← ['filter', 'cord', 'plug', 'nozzle']
  decoy: to the screen
    decoy@0: to the screen close to the source.
    decoy@1: Keep the nozzle to the screen to the source.
    decoy@2: Keep the nozzle close to the screen.

### 5.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Surgical smoke is a real inhalation hazard.
  ko: 수술 연기는 실제 흡입 위험 요소입니다.
  chunks: Surgical smoke / is / a real inhalation hazard / .
  goal: 1 · tag: 연기 위험 · icon: siren
  why: a real inhalation hazard의 real이 그냥 불편이 아니라 실제 건강 위험이라는 점을 강조해요.
  distractorsKo: ['수술 연기는 시야를 가리기도 합니다.', '수술 연기는 마스크를 써도 흡입 위험 요소입니다.']
  blank: inhalation ← ['inhalation', 'tripping', 'cutting', 'glare']
  decoy: a real noise hazard
    decoy@0: a real noise hazard is a real inhalation hazard.
    decoy@1: Surgical smoke a real noise hazard a real inhalation hazard.
    decoy@2: Surgical smoke is a real noise hazard.
검토 B가 본 옛 값:
  en: Surgical smoke is a real inhalation hazard.
  ko: 수술 연기는 실제 흡입 위험 요소입니다.
  chunks: Surgical smoke / is a real / inhalation hazard / .
  goal: 1 · tag: 연기 위험 · icon: siren
  why: a real inhalation hazard의 real이 그냥 불편이 아니라 실제 건강 위험이라는 점을 강조해요.
  distractorsKo: ['수술 연기는 시야를 가리기도 합니다.', '수술 연기는 마스크를 써도 흡입 위험 요소입니다.']
  blank: inhalation ← ['inhalation', 'tripping', 'cutting', 'glare']
  decoy: a real noise

### 5.3 — B와 다른 필드: 없음
지금:
  en: Turn on the smoke evacuator so we're not breathing the plume.
  ko: 연기를 들이마시지 않도록 배출기를 켜세요.
  chunks: Turn on / the smoke evacuator / so we're not breathing / the plume / .
  goal: 1 · tag: 켜는 이유 · icon: bulb
  why: so we're not breathing 이하가 켜는 목적을 말하는 so-절이라, 무엇을 위해 켜는지 이유가 같이 와요.
  distractorsKo: ['연기를 들이마시지 않도록 호스를 꽂으세요.', '시야가 흐려지지 않게 배출기를 켜세요.']
  blank: breathing ← ['watching', 'breathing', 'touching', 'hearing']
  decoy: so we can still see
    decoy@0: so we can still see the smoke evacuator so we're not breathing the plume.
    decoy@1: Turn on so we can still see so we're not breathing the plume.
    decoy@2: Turn on the smoke evacuator so we can still see the plume.
    decoy@3: Turn on the smoke evacuator so we're not breathing so we can still see.

### 5.4 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: The nozzle should sit right where the smoke rises.
  ko: 흡인구는 연기가 올라오는 바로 그 자리에 있어야 해요.
  chunks: The nozzle / should sit / right where / the smoke rises / .
  goal: 2 · tag: 연기 포집 · icon: pushpin
  why: should sit은 있어야 한다는 기준을 말하고, right where가 위치를 가장 좁혀서 바로 그 자리로 말해요. the smoke rises는 where 뒤에 오는 절이라 연기가 올라오는 자리를 가리켜요.
  distractorsKo: ['흡인구는 연기가 올라오기 전부터 그 자리에 있어야 해요.', '흡인구 호스는 연기가 올라오는 바로 그 자리까지 닿아야 해요.']
  blank: rises ← ['falls', 'glows', 'rises', 'hides']
  decoy: the light shines
    decoy@0: the light shines should sit right where the smoke rises.
    decoy@1: The nozzle the light shines right where the smoke rises.
    decoy@2: The nozzle should sit the light shines the smoke rises.
    decoy@3: The nozzle should sit right where the light shines.
검토 B가 본 옛 값:
  en: Hold the nozzle right where the smoke rises.
  ko: 연기가 올라오는 바로 그 자리에 흡인구를 대세요.
  chunks: Hold the nozzle / right / where the smoke rises / .
  goal: 2 · tag: 연기 포집 · icon: pushpin
  why: Hold는 짧게 대고 떼는 게 아니라 계속 유지하라는 동사이고, right where가 위치를 가장 좁혀서 바로 그 자리로 말해요.
  distractorsKo: ['연기가 올라오는 자리에 댈 흡인구를 고르세요.', '흡인구를 댄 자리에서 연기가 빨려 드는지 보세요.']
  blank: rises ← ['falls', 'glows', 'rises', 'hides']
  decoy: where the light shines

### 5.5 — B와 다른 필드: 없음
지금:
  en: The whole team should avoid the plume.
  ko: 팀 전체가 연기 기둥을 피해야 합니다.
  chunks: The whole team / should avoid / the plume / .
  goal: 2 · tag: 팀 전체 · icon: shield
  why: The whole team으로 특정 사람이 아니라 방 안 모두에게 해당하는 일로 말하고, should avoid가 강한 권고를 보태요.
  distractorsKo: ['연기 기둥은 조직이 타며 올라옵니다.', '모두가 연기가 흐르는 쪽을 알아야 합니다.']
  blank: avoid ← ['watch', 'measure', 'record', 'avoid']
  decoy: should watch
    decoy@0: should watch should avoid the plume.
    decoy@1: The whole team should watch the plume.
    decoy@2: The whole team should avoid should watch.

### 뉘앙스 5·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-switch
    - w-smoke
    - w-evacuator
    - w-cauterize
    cue: '순회간호사 → 순회간호사: 곧 소작을 시작한다. 연기 배출기를 켰는지 확인하는 말이다. 동료도 알지만, 팀 규칙으로 분명히 짚어 둔다.'
    scale:
    - Is the evacuator on?
    - Evacuator's on before we cauterize?
    - Nobody cauterizes without the evacuator on.
    answerAt: 2
    why: 곧 소작을 시작하는 자리에서 묻기만 하면 확인이 동료의 기억에 달려요. '켜기 전에는 아무도 소작하지 않는다'는 원칙을 짚으면 확인이 팀의 규칙이 돼요. 실제 기준은 기관 정책을 따라요.
    example: Nobody cauterizes without the evacuator on.
    exKo: 배출기를 켜기 전에는 아무도 소작하지 않아요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-switch
    - w-smoke
    - w-evacuator
    - w-cauterize
    cue: '순회간호사 → 순회간호사: 곧 소작을 시작한다. 연기 배출기를 켰는지 슬쩍 확인하는 말이다. 동료도 알지만 습관처럼 한 번 더 확인한다.'
    scale:
    - Is the evacuator on?
    - Evacuator's on before we cauterize?
    - Nobody cauterizes without the evacuator on.
    answerAt: 2
    why: 연기 배출은 수술팀 모두의 건강과 관련돼요. 곧 소작을 시작하는 자리에서는 가볍게 묻는 것도 괜찮지만, '켜기 전에는 아무도 소작하지 않는다'는 원칙을 짚으면 확인이 팀의 규칙이 돼요. 실제 기준은 기관 정책을 따라요.
    example: Nobody cauterizes without the evacuator on.
    exKo: 배출기를 켜기 전에는 아무도 소작하지 않아요.

### 뉘앙스 5·1 context — B와 같음
지금:
    kind: context
    words:
    - w-smoke
    - w-evacuator
    word: smoke
    ko: 연기
    scenes:
    - who: 순회간호사 → 순회간호사
      icon: me
      en: Switch on the evacuator so we don't breathe the smoke.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Surgical smoke is a hazard, so we capture the plume at the source with an evacuator.
      fix: We have a device that pulls the smoke away so the air stays clean.
      ok: false
    - who: 수술 기록
      icon: board
      en: Smoke evacuator in use throughout; smoke captured at source.
      ok: true
    why: 동료끼리는 hazard, plume 같은 말이 정확해요. 환자에게 풀이 없이 하면 위험하다는 말만 남아 겁이 나요. 환자에게는 공기를 깨끗하게 하려고 연기를 빨아들인다고 쉬운 말로 전해요.

### 뉘앙스 5·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-switch
    - w-smoke
    - w-evacuator
    - w-cauterize
    who: 순회간호사 → 순회간호사 · 소작 전 배출기
    icon: me
    before:
    - ''
    - We can turn the evacuator on later if the smoke gets bad.
    - ''
    options:
    - Let's switch on the evacuator before we cauterize.
    - We can turn the evacuator on later if the smoke gets bad.
    - Use the mask and skip the evacuator for short bursts.
    answer: Let's switch on the evacuator before we cauterize.
    notes:
      Let's switch on the evacuator before we cauterize.: 소작 전에 켜자고 해서, 첫 연기부터 막는다.
      We can turn the evacuator on later if the smoke gets bad.: 연기가 심해지면 켜겠다는 말이라, 처음 나오는 연기를 팀이 들이마신다.
      Use the mask and skip the evacuator for short bursts.: 마스크만 믿고 배출기를 건너뛰자는 말이라, 연기를 발생원에서 줄이지 못한다.
    why: 수술 연기는 발생원에서 빨아들이는 것이 기본이고, 마스크는 보조예요. 연기가 보인 뒤에 켜거나 짧은 소작이라고 건너뛰면 그동안 팀이 연기를 마셔요. 기관 정책을 따라요.
    ko: 소작하기 전에 배출기를 켜요

### order 5 — B와 다름
지금:
  ko 연기 배출 확인 4문장 순서 · why 소작 전에 배출기를 켜고, 연기가 올라오는 자리에 흡인구가 있어야 한다고 말하고, 흡인구가 거기 있어야 연기를 안 마신다고 이유를 대고, 이 상태를 계속 지키자고 닫아요.
  - Switch on the smoke evacuator before we cauterize. | 소작하기 전에 연기 배출기를 켜세요 | 켜기
  - The nozzle should sit right where the smoke rises. | 흡인구는 연기가 올라오는 바로 그 자리에 있어야 해요 | 위치
  - With the nozzle there, we're not breathing the plume. | 흡인구가 거기 있어야 연기를 들이마시지 않아요 | 이유
  - Surgical smoke is a real hazard, so let's keep that up all case. | 수술 연기는 실제 위험이니 케이스 내내 유지합시다 | 유지
검토 B가 본 옛 order:
  ko 연기 배출 확인 4문장 순서 · why 소작 전에 배출기를 켜고, 연기가 올라오는 자리에 흡인구를 대고, 흡인구가 거기 있어야 연기를 안 마신다고 이유를 대고, 이 상태를 계속 지키자고 닫아요.
  - Switch on the smoke evacuator before we cauterize. | 소작하기 전에 연기 배출기를 켜세요 | 켜기
  - Hold the nozzle right where the smoke rises. | 연기가 올라오는 자리에 흡인구를 대세요 | 위치
  - With the nozzle there, we're not breathing the plume. | 흡인구가 거기 있어야 연기를 들이마시지 않아요 | 이유
  - Surgical smoke is a real hazard, so let's keep that up all case. | 수술 연기는 실제 위험이니 케이스 내내 유지합시다 | 유지

## 6. 접지 패드 부위 선택 — seed 바뀜, 전부 실음
- persona: Rachel Adams (선임 순회간호사) · mood neutral · 판단이 빠름 · 빠르게 정한다 · role colleague
- tagline: Let's put the pad right over his hip bone — it's closest to the site.
- brief: 근육 위 부위를 골라 접지 패드를 부착하세요.
- goals: ['근육이 충분한 부위를 선택한다', '뼈·흉터·체모 부위를 피한다']
- keyPhrases: ['Muscle conducts better and spreads the current.', 'Avoid bone, scar tissue, and hairy skin.', 'Keep it as close to the site as practical.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 선임 순회간호사 · neutral · 판단이 빠름 · 근거와 함께 지목한다
  - 옛 tagline: Let's pick a well-muscled area and avoid bony or scarred skin.

### 6.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Muscle conducts better and spreads the current.
  ko: 근육은 더 잘 전도하고 전류를 퍼뜨립니다.
  chunks: Muscle conducts better / and spreads / the current / .
  goal: 1 · tag: 전도 이유 · icon: bulb
  why: conducts better의 better가 비교급이라 다른 조직보다 낫다는 뜻이고, and spreads로 이점을 하나 더 이어요.
  distractorsKo: ['근육은 혈류가 많고 전류를 퍼뜨립니다.', '근육은 더 잘 전도하고 열을 잘 보냅니다.']
  blank: better ← ['better', 'worse', 'slower', 'harder']
  decoy: the load
    decoy@0: the load and spreads the current.
    decoy@1: Muscle conducts better the load the current.
    decoy@2: Muscle conducts better and spreads the load.

### 6.1 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Avoid bone, scar tissue, and hairy skin.
  ko: 뼈, 흉터 조직, 털이 많은 피부는 피하세요.
  chunks: Avoid bone, / scar tissue, / and hairy skin / .
  goal: 2 · tag: 피할 부위 · icon: cross
  why: Avoid 하나에 세 항목을 나열해 한 번에 피할 곳을 묶어 말해요. 나열은 끝 항목 앞에 and를 둬요.
  distractorsKo: ['뼈 위는 평평한 면이 드물어 붙기 어렵습니다.', '피할 부위를 먼저 손으로 짚어 보세요.']
  blank: scar ← ['lung', 'scar', 'joint', 'tooth']
  decoy: and warm skin
    decoy@0: and warm skin scar tissue, and hairy skin.
    decoy@1: Avoid bone, and warm skin and hairy skin.
    decoy@2: Avoid bone, scar tissue, and warm skin.
검토 B가 본 옛 값:
  en: Avoid bone, scar tissue, and hairy skin.
  ko: 뼈, 흉터 조직, 털이 많은 피부는 피하세요.
  chunks: Avoid bone, / scar tissue, / and hairy skin / .
  goal: 2 · tag: 피할 부위 · icon: cross
  why: Avoid 하나에 세 항목을 나열해 한 번에 피할 곳을 묶어 말해요. 나열은 끝 항목 앞에 and를 둬요.
  distractorsKo: ['뼈 위는 평평한 면이 드물어 붙기 어렵습니다.', '피할 부위를 먼저 손으로 짚어 보세요.']
  blank: scar ← ['lung', 'scar', 'paper', 'tooth']
  decoy: and warm skin

### 6.2 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Keep it as close to the site as practical.
  ko: 가능한 한 부위 가까이에 두세요.
  chunks: Keep it / as close / to the site / as practical / .
  goal: 1 · tag: 가까이 두기 · icon: pushpin
  why: as close ... as practical은 가능한 만큼이라는 비교 틀이라, 무리하지 않는 범위에서 가까이라는 한계를 말해요.
  distractorsKo: ['가까이 붙일 곳의 피부를 살피세요.', '접지 패드는 한 번 쓰고 버립니다.']
  blank: site ← ['monitor', 'window', 'site', 'cart']
  decoy: to the table
    decoy@0: to the table as close to the site as practical.
    decoy@1: Keep it to the table to the site as practical.
    decoy@2: Keep it as close to the table as practical.
    decoy@3: Keep it as close to the site to the table.
검토 B가 본 옛 값:
  en: Keep it as close to the site as practical.
  ko: 가능한 한 부위 가까이에 두세요.
  chunks: Keep it / as close / to the site / as practical / .
  goal: 1 · tag: 가까이 두기 · icon: pushpin
  why: as close ... as practical은 가능한 만큼이라는 비교 틀이라, 무리하지 않는 범위에서 가까이라는 한계를 말해요.
  distractorsKo: ['가까이 붙일 곳의 피부를 살피세요.', '붙인 패드의 선은 몸에서 떼세요.']
  blank: site ← ['monitor', 'window', 'site', 'cart']
  decoy: to the table

### 6.3 — B와 다른 필드: 없음
지금:
  en: Let's pick an area with good muscle.
  ko: 근육이 좋은 부위를 고릅시다.
  chunks: Let's pick / an area / with good muscle / .
  goal: 1 · tag: 부위 선택 · icon: pushpin
  why: Let's pick은 제안이라 동료와 같이 고르자는 뜻이고, with good muscle이 어떤 부위인지 기준을 붙여요.
  distractorsKo: ['근육이 좋은 부위를 눌러 둡시다.', '근육이 좋은 부위를 만집시다.']
  blank: muscle ← ['fat', 'pulse', 'color', 'muscle']
  decoy: with good light
    decoy@0: with good light an area with good muscle.
    decoy@1: Let's pick with good light with good muscle.
    decoy@2: Let's pick an area with good light.

### 6.4 — B와 다른 필드: 없음
지금:
  en: We avoid scarred or hairy skin too.
  ko: 흉터가 있거나 털이 많은 피부도 피합니다.
  chunks: We avoid / scarred or hairy skin / too / .
  goal: 2 · tag: 추가 금지 · icon: cross
  why: too가 앞에서 말한 뼈에 더해 흉터와 털도 같은 이유로 피한다는 점을 덧붙여요.
  distractorsKo: ['흉터 조직은 혈류가 부족해 전도가 나쁩니다.', '흉터나 털이 있는지 먼저 피부를 살핍니다.']
  blank: hairy ← ['hairy', 'fresh', 'thin', 'pale']
  decoy: or oily skin
    decoy@0: or oily skin scarred or hairy skin too.
    decoy@1: We avoid or oily skin too.
    decoy@2: We avoid scarred or hairy skin or oily skin.

### 6.5 — B와 다른 필드: 없음
지금:
  en: Bony areas don't conduct as well.
  ko: 뼈가 도드라진 부위는 전도가 덜 잘 됩니다.
  chunks: Bony areas / don't conduct / as well / .
  goal: 2 · tag: 뼈 부위 · icon: cross
  why: don't conduct as well에서 as well이 근육만큼은 아니라는 비교를 뜻해요.
  distractorsKo: ['뼈가 도드라진 부위는 밀착이 덜 됩니다.', '근육이 두꺼운 부위는 전도가 더 잘 됩니다.']
  blank: conduct ← ['heal', 'conduct', 'bend', 'dry']
  decoy: as loudly
    decoy@0: as loudly don't conduct as well.
    decoy@1: Bony areas as loudly as well.
    decoy@2: Bony areas don't conduct as loudly.

### 뉘앙스 6·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-bony
    - w-scar
    - w-hairy
    - w-avoid
    - w-skin
    cue: '순회간호사 → 선임 순회간호사: 선임이 패드 자리를 뼈가 튀어나온 쪽으로 잡았다. 후배가 선임에게 이의를 제기하는 게 아니라, 이유를 짚으며 다른 자리를 제안한다.'
    scale:
    - Would a different spot work better?
    - This area is bony, so shall we move it?
    - That's wrong. Move the pad now.
    answerAt: 1
    why: 선임에게는 이유(뼈가 튀어나온 자리)를 짚어 묻는 말이 맞아요. 이유 없이 '다른 자리가 나을까요?'만 하면 선임이 왜인지 다시 물어야 하고, '틀렸다'고 단정하면 무례해요. 자리는 수술 부위와 체위를 보고 팀이 정해요.
    example: This area is bony, so shall we move it?
    exKo: 여기는 뼈가 튀어나온 자리라, 옮길까요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-bony
    - w-scar
    - w-hairy
    - w-avoid
    - w-skin
    cue: '선임 순회간호사 → 순회간호사: 선임이 패드 자리를 뼈가 튀어나온 쪽으로 잡았다. 후배가 선임에게 이의를 제기하는 게 아니라, 이유를 짚으며 다른 자리를 제안한다.'
    scale:
    - Would a different spot work better?
    - This area is bony, so shall we move it?
    - That's wrong. Move the pad now.
    answerAt: 0
    why: 선임에게는 '다른 자리가 더 나을까요?'처럼 묻는 말이 맞아요. 이유(뼈가 튀어나온 부위)를 함께 짚으면 더 분명하지만, '틀렸다'고 단정하는 말은 선임에게 무례하고 협조를 얻기 어려워요. 자리는 수술 부위와 체위를 보고 팀이 정해요.
    example: Would a different spot work better?
    exKo: 다른 자리가 더 낫지 않을까요?

### 뉘앙스 6·1 context — B와 같음
지금:
    kind: context
    words:
    - w-skin
    - w-avoid
    word: avoid
    ko: 피하다
    scenes:
    - who: 순회간호사 → 선임 순회간호사
      icon: me
      en: Should we avoid the bony area and scarred skin?
      ok: true
    - who: 수술 기록
      icon: board
      en: Pad site chosen to avoid bony prominences and scar tissue.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: To prevent current concentration we avoid bony prominences, scar tissue, and hirsute skin at the electrode site.
      fix: We'll put the pad on a soft, flat spot, away from bone and scars.
      ok: false
    why: 동료끼리는 정확한 임상어가 빨라요. 환자에게 같은 말을 풀이 없이 하면 알아듣지 못해요. 환자에게는 어디에 붙이고 어디를 피하는지를 쉬운 말로 전해요.

### 뉘앙스 6·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-bony
    - w-avoid
    - w-scar
    - w-hairy
    - w-skin
    who: 순회간호사 → 선임 순회간호사 · 패드 자리
    icon: me
    before:
    - ''
    - Bone, scar, or hair, it's all the same for the pad.
    - ''
    options:
    - Bone, scar, or hair, it's all the same for the pad.
    - Could we avoid bone, scar, and hairy skin for the pad?
    - Skip the rule this time, the pad always sticks anyway.
    answer: Could we avoid bone, scar, and hairy skin for the pad?
    notes:
      Bone, scar, or hair, it's all the same for the pad.: 뼈·흉터·털이 많은 피부는 전도가 나빠 같지 않다.
      Could we avoid bone, scar, and hairy skin for the pad?: 피할 자리를 이름으로 짚어서 제안하는 말이라, 선임이 판단하기 쉽다.
      Skip the rule this time, the pad always sticks anyway.: 규칙을 이번만 건너뛰자는 말이라, 안전 확인을 줄인다.
    why: 뼈, 흉터 조직, 털이 많은 피부는 접촉이나 전도가 나빠져 피하는 것이 기본이에요. 선임에게는 이유를 이름으로 짚어 제안하면 부드럽고 분명해요.
    ko: 패드는 뼈, 흉터, 털이 많은 피부를 피할까요?

### order 6 — B와 같음
지금:
  ko 접지 패드 부위 선택 4문장 순서 · why 근육 좋은 곳을 먼저 고르고, 그 안에서 피할 곳을 거르고, 남은 곳 중 수술 부위와 가까운 곳을 고른 뒤, 거기에 붙여요.
  - Let's pick an area with good muscle for the pad. | 패드를 붙일 근육 좋은 부위를 고릅시다 | 선택
  - Avoid bone, scar tissue, and hairy skin there. | 거기서 뼈, 흉터 조직, 털이 많은 피부는 피하세요 | 제외
  - Within what's left, keep it as close to the site as practical. | 남은 곳 중 가능한 한 부위 가까이에 두세요 | 거리
  - Once you've chosen it, let's place the pad there. | 정했으면 거기에 패드를 붙입시다 | 부착

## 7. 금속 이식물 우회 — seed 바뀜, 전부 실음
- persona: Brian Foster (순회간호사) · mood neutral · 협조적 · 위치를 묻는다 · role colleague
- tagline: I've got the pad ready — where do you want it on her?
- brief: 금속 이식물을 피해 접지 패드 위치를 선정하세요.
- goals: ['전류 경로가 금속 이식물을 지나지 않게 배치한다', '이식물 주변 화상을 예방한다']
- keyPhrases: ['Place the pad so current avoids the implant.', 'Metal can concentrate the current and burn tissue.', 'Keep the return path clear of the prosthesis.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 위험 요소를 미리 챙김 · 해부 위치를 설명한다
  - 옛 tagline: She has a hip implant, so keep the current path away from that metal.

### 7.0 (keyPhrase) — B와 다른 필드: chunks, distractorsKo
지금:
  en: Place the pad so current avoids the implant.
  ko: 전류가 이식물을 피하도록 패드를 붙이세요.
  chunks: Place the pad / so / current avoids / the implant / .
  goal: 1 · tag: 이식물 우회 · icon: shield
  why: so current avoids ...는 패드를 붙이는 목적을 so-절로 밝혀, 위치 선택의 기준이 전류 경로임을 알려 줘요.
  distractorsKo: ['전류가 이식물을 피하도록 패드 자리를 짚으세요.', '이식물은 수술 부위 근처에 있을 수 있습니다.']
  blank: implant ← ['bed', 'tape', 'implant', 'cart']
  decoy: the table
    decoy@0: the table so current avoids the implant.
    decoy@1: Place the pad the table current avoids the implant.
    decoy@2: Place the pad so the table the implant.
    decoy@3: Place the pad so current avoids the table.
검토 B가 본 옛 값:
  en: Place the pad so current avoids the implant.
  ko: 전류가 이식물을 피하도록 패드를 붙이세요.
  chunks: Place the pad / so current / avoids the implant / .
  goal: 1 · tag: 이식물 우회 · icon: shield
  why: so current avoids ...는 패드를 붙이는 목적을 so-절로 밝혀, 위치 선택의 기준이 전류 경로임을 알려 줘요.
  distractorsKo: ['전류가 이식물을 피하도록 패드 자리를 짚으세요.', '붙인 패드가 이식물에서 먼지 다시 살피세요.']
  blank: implant ← ['bed', 'tape', 'implant', 'cart']
  decoy: the table

### 7.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Metal can concentrate the current and burn tissue.
  ko: 금속은 전류를 모아 조직을 태울 수 있습니다.
  chunks: Metal / can concentrate / the current / and burn tissue / .
  goal: 2 · tag: 금속 위험 · icon: siren
  why: can이 가능성을, and가 전류 집중이라는 원인과 조직 손상이라는 결과를 한 흐름으로 이어요.
  distractorsKo: ['금속 이식물은 영상 검사에서 보입니다.', '금속 장신구도 전류를 모아 조직을 태울 수 있습니다.']
  blank: concentrate ← ['spread', 'neutralize', 'absorb', 'concentrate']
  decoy: and cool tissue
    decoy@0: and cool tissue can concentrate the current and burn tissue.
    decoy@1: Metal and cool tissue the current and burn tissue.
    decoy@2: Metal can concentrate and cool tissue and burn tissue.
    decoy@3: Metal can concentrate the current and cool tissue.
검토 B가 본 옛 값:
  en: Metal can concentrate the current and burn tissue.
  ko: 금속은 전류를 모아 조직을 태울 수 있습니다.
  chunks: Metal can concentrate / the current / and burn / tissue / .
  goal: 2 · tag: 금속 위험 · icon: siren
  why: can이 가능성을, and가 전류 집중이라는 원인과 조직 손상이라는 결과를 한 흐름으로 이어요.
  distractorsKo: ['금속 이식물은 영상 검사에서 보입니다.', '금속 장신구도 전류를 모아 조직을 태울 수 있습니다.']
  blank: concentrate ← ['spread', 'neutralize', 'absorb', 'concentrate']
  decoy: and cool

### 7.2 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Keep the return path clear of the prosthesis.
  ko: 전류가 돌아오는 경로를 인공 삽입물에서 비켜 두세요.
  chunks: Keep the return path / clear / of the prosthesis / .
  goal: 1 · tag: 경로 확보 · icon: compass
  why: Keep A clear of B는 무엇을 어디에서 떨어뜨려 두라는 틀이고, return path는 전류가 장비로 돌아오는 길이에요.
  distractorsKo: ['돌아오는 전류는 패드를 통해 기계로 들어갑니다.', '인공 삽입물이 어느 쪽에 있는지 먼저 확인하세요.']
  blank: prosthesis ← ['prosthesis', 'ventilator', 'pole', 'tray']
  decoy: of the drapes
    decoy@0: of the drapes clear of the prosthesis.
    decoy@1: Keep the return path of the drapes of the prosthesis.
    decoy@2: Keep the return path clear of the drapes.
검토 B가 본 옛 값:
  en: Keep the return path clear of the prosthesis.
  ko: 전류가 돌아오는 경로를 인공 삽입물에서 비켜 두세요.
  chunks: Keep the return path / clear / of the prosthesis / .
  goal: 1 · tag: 경로 확보 · icon: compass
  why: Keep A clear of B는 무엇을 어디에서 떨어뜨려 두라는 틀이고, return path는 전류가 장비로 돌아오는 길이에요.
  distractorsKo: ['삽입물에서 비켜 둔 경로를 집도의에게 알려 주세요.', '인공 삽입물이 어느 쪽에 있는지 먼저 확인하세요.']
  blank: prosthesis ← ['prosthesis', 'ventilator', 'pole', 'tray']
  decoy: of the drapes

### 7.3 — B와 다른 필드: chunks
지금:
  en: She has a hip implant, so let's watch the current path.
  ko: 고관절 이식물이 있으니 전류 경로를 살핍시다.
  chunks: She has a hip implant, / so / let's watch / the current path / .
  goal: 1 · tag: 경로 주시 · icon: magnify
  why: so가 앞 사실인 이식물을 이유로 삼아 뒤 행동을 이끌고, let's watch가 팀이 함께 눈여겨보자는 제안이에요.
  distractorsKo: ['고관절 이식물이 있으니 집도의와 먼저 상의합시다.', '심박동기가 있으니 전류 경로를 살핍시다.']
  blank: implant ← ['injury', 'implant', 'rash', 'cast']
  decoy: She has a hip brace,
    decoy@0: She has a hip brace, so let's watch the current path.
    decoy@1: She has a hip implant, She has a hip brace, let's watch the current path.
    decoy@2: She has a hip implant, so She has a hip brace, the current path.
    decoy@3: She has a hip implant, so let's watch She has a hip brace,.
검토 B가 본 옛 값:
  en: She has a hip implant, so let's watch the current path.
  ko: 고관절 이식물이 있으니 전류 경로를 살핍시다.
  chunks: She has a hip implant, / so let's watch / the current / path / .
  goal: 1 · tag: 경로 주시 · icon: magnify
  why: so가 앞 사실인 이식물을 이유로 삼아 뒤 행동을 이끌고, let's watch가 팀이 함께 눈여겨보자는 제안이에요.
  distractorsKo: ['고관절 이식물이 있으니 집도의와 먼저 상의합시다.', '심박동기가 있으니 전류 경로를 살핍시다.']
  blank: implant ← ['injury', 'implant', 'rash', 'cast']
  decoy: She has a hip brace,

### 7.4 — B와 다른 필드: 없음
지금:
  en: We don't want the current burning tissue near the metal.
  ko: 금속 근처에서 전류가 조직을 태우는 건 원치 않습니다.
  chunks: We don't want / the current burning / tissue / near the metal / .
  goal: 2 · tag: 금속 경계 · icon: siren
  why: We don't want ...는 금지 명령이 아니라 팀의 바람을 부드럽게 말하는 꼴이고, burning tissue가 피하려는 결과예요.
  distractorsKo: ['금속 근처에서 전선이 서로 엉키는 건 원치 않습니다.', '금속 근처에서 전류가 밖으로 새는 건 원치 않습니다.']
  blank: tissue ← ['wires', 'gel', 'tissue', 'floor']
  decoy: near the monitor
    decoy@0: near the monitor the current burning tissue near the metal.
    decoy@1: We don't want near the monitor tissue near the metal.
    decoy@2: We don't want the current burning near the monitor near the metal.
    decoy@3: We don't want the current burning tissue near the monitor.

### 7.5 — B와 다른 필드: 없음
지금:
  en: Let's place it far enough from the prosthesis.
  ko: 인공 삽입물에서 충분히 먼 곳에 붙입시다.
  chunks: Let's place it / far enough / from the prosthesis / .
  goal: 1 · tag: 거리 두기 · icon: compass
  why: far enough의 enough가 충분히라는 기준을 붙이고, from 뒤가 피할 대상이에요. 얼마나 먼지는 숫자가 아니라 충분한 거리를 뜻해요.
  distractorsKo: ['충분히 먼 곳에 붙일 자리를 잡읍시다.', '인공 삽입물 종류는 기록에서 찾습니다.']
  blank: far ← ['high', 'wide', 'late', 'far']
  decoy: wide enough
    decoy@0: wide enough far enough from the prosthesis.
    decoy@1: Let's place it wide enough from the prosthesis.
    decoy@2: Let's place it far enough wide enough.

### 뉘앙스 7·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-place
    - w-pad
    - w-implant
    - w-avoid
    cue: '순회간호사 → 순회간호사: 고관절 이식물이 있는 환자다. 패드를 붙일 자리를 정하는 중이라, 동료에게 이식물 쪽을 피하자는 방향으로 말을 꺼낸다.'
    scale:
    - Where should we put the pad?
    - Let's keep the pad off the implant side.
    - No pad anywhere near any metal, ever.
    answerAt: 1
    why: 금속은 전류를 모아 조직을 상하게 할 수 있어서, 전류가 가는 길이 이식물을 피하게 패드를 두는 것이 기본이에요. 방향을 짚는 말이 가장 쓸모 있어요. '어디에 붙일까요?'는 이 환자의 위험을 짚지 않고, '어디에도 절대'는 사실과 달라 실제 자리 선택에 도움이 안 돼요. 구체적인 자리는 기관 지침과 제조사 설명, 집도의 의견을 따라요.
    example: Let's keep the pad off the implant side.
    exKo: 패드는 이식물 쪽을 피해서 붙여요.

### 뉘앙스 7·1 context — B와 같음
지금:
    kind: context
    words:
    - w-implant
    - w-metal
    word: implant
    ko: 이식물
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: Your metal implant can concentrate the electrosurgical current and burn tissue.
      fix: We'll place the pad so the electricity stays away from your hip implant.
      ok: false
    - who: 순회간호사 → 순회간호사
      icon: me
      en: Let's keep the pad away from the hip implant.
      ok: true
    - who: 수술 기록
      icon: board
      en: Hip implant noted; pad site chosen to keep current path clear of it.
      ok: true
    why: 동료끼리는 정확한 위험을 그대로 말해도 돼요. 환자에게 같은 말을 풀이 없이 하면 겁만 나요. 환자에게는 무엇을 해서 안전하게 하는지를 쉬운 말로 전해요.

### 뉘앙스 7·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-place
    - w-pad
    - w-implant
    - w-current
    - w-path
    - w-clear
    who: 순회간호사 → 순회간호사 · 이식물 환자 패드
    icon: me
    before:
    - ''
    - The implant is deep inside, so the pad can go anywhere.
    - ''
    options:
    - The implant is deep inside, so the pad can go anywhere.
    - I'll tell the surgeon to skip cautery for this patient.
    - Let's place the pad so the current path stays clear of the implant.
    answer: Let's place the pad so the current path stays clear of the implant.
    notes:
      The implant is deep inside, so the pad can go anywhere.: 금속이 깊이 있어도 전류가 모일 수 있어서 자리를 아무 데나 둘 수 없다.
      I'll tell the surgeon to skip cautery for this patient.: 소작을 할지 말지는 집도의가 정한다. 간호사가 건너뛰라고 말하는 것은 역할 밖이다.
      Let's place the pad so the current path stays clear of the implant.: 전류가 지나는 길이 이식물을 피하게 하자는 구체적인 제안이다.
    why: 패드는 전류가 이식물을 피하게 붙여요. 이식물이 깊다고 자리를 아무렇게나 두면 안 되고, 소작 여부를 정하는 것도 집도의예요. 간호사는 위험을 말하고 자리를 같이 고르는 쪽이에요.
    ko: 전류가 이식물을 피하도록 패드를 붙여요

### order 7 — B와 같음
지금:
  ko 금속 이식물 우회 4문장 순서 · why 이식물이 있으니 전류 경로를 보자고 하고, 이유를 대고, 패드를 멀리 붙이고, 돌아오는 경로도 비켜 두라고 닫아요.
  - She has a hip implant, so let's watch the current path. | 고관절 이식물이 있으니 전류 경로를 살핍시다 | 주시
  - That's because metal can concentrate the current and burn tissue. | 금속이 전류를 모아 조직을 태울 수 있어서예요 | 이유
  - Since metal does that, let's place the pad far enough from the prosthesis. | 금속이 그럴 수 있으니 인공 삽입물에서 충분히 먼 곳에 붙입시다 | 위치
  - Keep the return path clear of it. | 돌아오는 경로도 거기서 비켜 두세요 | 경로

## 8. 소작 연기 흡입 저감 — seed 바뀜, 전부 실음
- persona: Megan Ross (스크럽테크) · mood neutral · 수술 보조에 집중함 · 짧게 답한다 · role colleague
- tagline: The surgeon's going to be on the cautery for a while with this one.
- brief: 소작 연기 흡입을 줄이도록 배출을 조정하세요.
- goals: ['흡인구 위치와 흡입력을 조정한다', '팀의 연기 흡입을 줄인다']
- keyPhrases: ['The evacuator nozzle needs to be right at the tip.', "I'll bump up the suction so we capture the plume.", 'Nobody should be inhaling this smoke.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline, keyPhrases
  - 옛 persona: 스크럽테크 · neutral · 환경에 민감함 · 조정을 제안한다
  - 옛 tagline: Let's tighten up smoke capture, the plume is drifting toward the team.
  - 옛 keyPhrases: ['The evacuator nozzle needs to be right at the tip.', 'Bump up the suction so we capture the plume.', 'Nobody should be inhaling this smoke.']

### 8.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: The evacuator nozzle needs to be right at the tip.
  ko: 배출기 흡인구는 팁 바로 옆에 있어야 합니다.
  chunks: The evacuator nozzle / needs / to be / right at the tip / .
  goal: 1 · tag: 바로 옆 · icon: pushpin
  why: needs to be는 선택이 아니라 필수 요건이고, right at이 바로 그 자리로 거리를 가장 좁혀요.
  distractorsKo: ['배출기 필터는 주기적으로 교체해야 합니다.', '흡인구를 팁 옆에 두려면 호스가 넉넉해야 합니다.']
  blank: tip ← ['tip', 'wall', 'foot', 'door']
  decoy: right at the wall
    decoy@0: right at the wall needs to be right at the tip.
    decoy@1: The evacuator nozzle right at the wall to be right at the tip.
    decoy@2: The evacuator nozzle needs right at the wall right at the tip.
    decoy@3: The evacuator nozzle needs to be right at the wall.
검토 B가 본 옛 값:
  en: The evacuator nozzle needs to be right at the tip.
  ko: 배출기 흡인구는 팁 바로 옆에 있어야 합니다.
  chunks: The evacuator nozzle / needs to be / right at / the tip / .
  goal: 1 · tag: 바로 옆 · icon: pushpin
  why: needs to be는 선택이 아니라 필수 요건이고, right at이 바로 그 자리로 거리를 가장 좁혀요.
  distractorsKo: ['배출기 필터는 주기적으로 교체해야 합니다.', '흡인구를 팁 옆에 두려면 호스가 넉넉해야 합니다.']
  blank: tip ← ['tip', 'wall', 'foot', 'door']
  decoy: the wall

### 8.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: I'll bump up the suction so we capture the plume.
  ko: 연기를 잡도록 흡입력을 올릴게요.
  chunks: I'll bump up / the suction / so we capture / the plume / .
  goal: 1 · tag: 흡입력 올리기 · icon: gear
  why: I'll bump up으로 흡입력을 한 단계 올리는 일을 내가 맡겠다고 말해요. 흡입력은 필드 밖 배출기에서 맞추고, so we capture the plume이 올리는 이유예요.
  distractorsKo: ['연기를 잡도록 필터를 새로 끼울게요.', '흡입력은 배출기에서 직접 맞춰요.']
  blank: suction ← ['volume', 'suction', 'light', 'heat']
  decoy: so we measure
    decoy@0: so we measure the suction so we capture the plume.
    decoy@1: I'll bump up so we measure so we capture the plume.
    decoy@2: I'll bump up the suction so we measure the plume.
    decoy@3: I'll bump up the suction so we capture so we measure.
검토 B가 본 옛 값:
  en: Bump up the suction so we capture the plume.
  ko: 연기를 포집하도록 흡입력을 높이세요.
  chunks: Bump up / the suction / so we capture / the plume / .
  goal: 1 · tag: 흡입력 올리기 · icon: gear
  why: Bump up은 조금 올리다의 가벼운 구동사라 크게 바꾸지 않고 한 단계 높이는 느낌이에요. so we capture the plume이 올리는 이유예요.
  distractorsKo: ['연기를 포집하도록 노브를 찾으세요.', '연기가 팀에 닿지 않게 흡입력을 높이세요.']
  blank: suction ← ['volume', 'suction', 'light', 'heat']
  decoy: so we measure

### 8.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Nobody should be inhaling this smoke.
  ko: 아무도 이 연기를 들이마셔서는 안 됩니다.
  chunks: Nobody should be / inhaling / this smoke / .
  goal: 2 · tag: 연기 금지 · icon: siren
  why: should be inhaling은 진행형이라 지금 이 순간에도 마시지 않아야 한다는 느낌이고, Nobody가 예외 없이를 뜻해요.
  distractorsKo: ['이 연기는 조직이 타며 계속 올라옵니다.', '아무도 이 연기 쪽으로 몸을 숙여서는 안 됩니다.']
  blank: inhaling ← ['watching', 'touching', 'inhaling', 'moving']
  decoy: should be watching
    decoy@0: should be watching inhaling this smoke.
    decoy@1: Nobody should be should be watching this smoke.
    decoy@2: Nobody should be inhaling should be watching.

### 8.3 — B와 다른 필드: 없음
지금:
  en: Let's tighten up smoke capture at the source.
  ko: 발생원에서 연기 포집을 더 확실하게 합시다.
  chunks: Let's tighten up / smoke capture / at the source / .
  goal: 1 · tag: 포집 강화 · icon: gear
  why: tighten up은 느슨한 것을 조이다에서 온 말이라 이미 하던 일을 더 확실하게 다잡자는 뜻이고, at the source가 어디서 하는지 정해요.
  distractorsKo: ['연기 포집을 더 확실하게 할 호스를 고릅시다.', '연기는 발생원 가까이에서 가장 짙습니다.']
  blank: source ← ['table', 'corner', 'edge', 'source']
  decoy: at the table
    decoy@0: at the table smoke capture at the source.
    decoy@1: Let's tighten up at the table at the source.
    decoy@2: Let's tighten up smoke capture at the table.

### 8.4 — B와 다른 필드: 없음
지금:
  en: The plume is drifting toward the team.
  ko: 연기가 팀 쪽으로 흘러가고 있습니다.
  chunks: The plume / is drifting / toward the team / .
  goal: 2 · tag: 상태 보고 · icon: siren
  why: is drifting의 진행형이 지금 연기가 움직이는 중이라는 현재 상황을 알려 주고, toward the team이 방향이에요.
  distractorsKo: ['연기가 마취과 쪽으로 흘러갑니다.', '연기가 집도의 쪽으로 흘러가고 있습니다.']
  blank: drifting ← ['drifting', 'falling', 'shrinking', 'resting']
  decoy: toward the door
    decoy@0: toward the door is drifting toward the team.
    decoy@1: The plume toward the door toward the team.
    decoy@2: The plume is drifting toward the door.

### 8.5 — B와 다른 필드: distractorsKo
지금:
  en: Move the nozzle closer so nobody breathes the smoke.
  ko: 아무도 연기를 마시지 않도록 흡인구를 더 가까이 옮기세요.
  chunks: Move the nozzle / closer / so nobody breathes / the smoke / .
  goal: 2 · tag: 흡인구 이동 · icon: pushpin
  why: closer로 거리를 줄이라고 방향을 분명히 하고, so nobody breathes the smoke로 이유를 붙여요.
  distractorsKo: ['아무도 연기를 마시지 않도록 흡인구를 옮길 자리를 찾으세요.', '수술 연기에는 눈에 보이지 않는 입자도 들어 있습니다.']
  blank: closer ← ['quieter', 'closer', 'wider', 'slower']
  decoy: so nobody hears
    decoy@0: so nobody hears closer so nobody breathes the smoke.
    decoy@1: Move the nozzle so nobody hears so nobody breathes the smoke.
    decoy@2: Move the nozzle closer so nobody hears the smoke.
    decoy@3: Move the nozzle closer so nobody breathes so nobody hears.
검토 B가 본 옛 값:
  en: Move the nozzle closer so nobody breathes the smoke.
  ko: 아무도 연기를 마시지 않도록 흡인구를 더 가까이 옮기세요.
  chunks: Move the nozzle / closer / so nobody breathes / the smoke / .
  goal: 2 · tag: 흡인구 이동 · icon: pushpin
  why: closer로 거리를 줄이라고 방향을 분명히 하고, so nobody breathes the smoke로 이유를 붙여요.
  distractorsKo: ['아무도 연기를 마시지 않도록 흡인구를 옮길 자리를 찾으세요.', '더 가까이 옮긴 흡인구는 그대로 손에 잡아 두세요.']
  blank: closer ← ['quieter', 'closer', 'wider', 'slower']
  decoy: so nobody hears

### 뉘앙스 8·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-nozzle
    - w-tip
    - w-plume
    - w-drift
    cue: '순회간호사 → 스크럽테크: 소작 중에 연기가 팀 얼굴 쪽으로 흘러가고 있어 바로 흡인구를 가까이 대 달라고 해야 한다.'
    scale:
    - Could the nozzle come a bit closer?
    - Please hold the nozzle right at the tip.
    - Nozzle to the tip now, smoke's drifting!
    answerAt: 2
    why: 연기가 팀 쪽으로 흘러가는 순간에는 '조금 가까이 가능할까요?'처럼 에둘러 말하면 늦어요. 짧고 분명하게 지금 해 달라고 하는 말이 맞아요. 흡인구는 멸균 필드에서 스크럽한 사람이 잡아요.
    example: Nozzle to the tip now, smoke's drifting!
    exKo: 지금 흡인구를 팁에 대 주세요, 연기가 흘러가고 있어요!

### 뉘앙스 8·1 context — B와 같음
지금:
    kind: context
    words:
    - w-nozzle
    - w-tip
    word: nozzle
    ko: 흡인구
    scenes:
    - who: 순회간호사 → 스크럽테크
      icon: me
      en: Could you move the nozzle closer to the tip?
      ok: true
    - who: 스크럽테크에게, 연기가 번지는 중
      icon: me
      en: Excuse me, when you have a moment, I wonder if the nozzle might possibly be repositioned a little nearer to the source of the plume.
      fix: Nozzle closer to the tip, please.
      ok: false
    - who: 수술 기록
      icon: board
      en: Evacuator nozzle held at the tip throughout; smoke captured at source.
      ok: true
    why: 연기가 번지는 순간에는 에둘러 길게 말하면 무엇을 해야 하는지 늦게 전해져요. 같은 뜻이라도 급한 자리에서는 짧고 분명하게 말해요.

### 뉘앙스 8·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-nozzle
    - w-tip
    - w-plume
    - w-move
    who: 순회간호사 → 스크럽테크 · 흡인구 위치
    icon: me
    before:
    - ''
    - The smoke will thin out by itself, so just keep going.
    - ''
    options:
    - Could you bring the nozzle closer to the tip?
    - The smoke will thin out by itself, so just keep going.
    - I'll reach over the field and move the nozzle myself.
    answer: Could you bring the nozzle closer to the tip?
    notes:
      Could you bring the nozzle closer to the tip?: 스크럽테크가 흡인구를 팁 가까이 대게 해서 연기를 발생원에서 잡는다.
      The smoke will thin out by itself, so just keep going.: 연기가 저절로 줄기를 기다리는 말이라 그동안 팀이 연기를 마신다.
      I'll reach over the field and move the nozzle myself.: 비멸균인 순회간호사가 멸균 필드 너머로 손을 뻗는 것은 오염 위험이 있다.
    why: 흡인구는 멸균 필드 안에 있어서 스크럽한 사람이 옮겨요. 순회간호사는 말로 요청해요. 연기가 줄기를 기다리거나 필드 너머로 직접 손을 뻗는 것은 맞지 않아요.
    ko: 흡인구를 팁 가까이에 대 주실래요?

### order 8 — B와 다름
지금:
  ko 소작 연기 흡입 저감 4문장 순서 · why 연기가 팀 쪽으로 간다고 먼저 알리고, 발생원 포집을 다잡자고 하고, 흡인구를 가까이 옮기게 한 뒤, 흡입력은 직접 올려 나머지를 잡아요.
  - The plume is drifting toward the team. | 연기가 팀 쪽으로 흘러가고 있어요 | 상황
  - So let's tighten up smoke capture at the source. | 그러니 발생원에서 연기 포집을 더 확실하게 합시다 | 제안
  - Move the nozzle closer so nobody breathes it. | 아무도 마시지 않도록 흡인구를 더 가까이 옮기세요 | 이동
  - With the nozzle there, I'll bump up the suction to capture the rest. | 흡인구가 거기 있으니 제가 흡입력을 올려 나머지도 잡을게요 | 보강
검토 B가 본 옛 order:
  ko 소작 연기 흡입 저감 4문장 순서 · why 연기가 팀 쪽으로 간다고 먼저 알리고, 발생원 포집을 다잡자고 하고, 흡인구를 가까이 옮기고, 흡입력까지 올려 나머지를 잡아요.
  - The plume is drifting toward the team. | 연기가 팀 쪽으로 흘러가고 있어요 | 상황
  - So let's tighten up smoke capture at the source. | 그러니 발생원에서 연기 포집을 더 확실하게 합시다 | 제안
  - Move the nozzle closer so nobody breathes it. | 아무도 마시지 않도록 흡인구를 더 가까이 옮기세요 | 이동
  - With the nozzle there, bump up the suction so we capture the rest. | 그 자리에서 흡입력을 높여 나머지도 포집하세요 | 보강

## 9. 소아 접지 패드 크기 — seed 바뀜, 전부 실음
- persona: Laura Dean (소아 순회간호사) · mood neutral · 아이에게 세심함 · 필요한 것을 묻는다 · role colleague
- tagline: I'm about to get a grounding pad for her — anything I should know?
- brief: 소아 환자에게 맞는 접지 패드 크기를 선택하세요.
- goals: ['환자 체중에 맞는 소아 패드를 선택한다', '작은 부위에도 완전 밀착을 확인한다']
- keyPhrases: ["An adult pad that doesn't fit a child can concentrate the current.", "Match the pad to the patient's weight range.", 'Confirm full skin contact on smaller anatomy.']
- 바뀐 seed 필드: persona.speakingStyle, tagline, keyPhrases
  - 옛 persona: 소아 순회간호사 · neutral · 아이에게 세심함 · 크기를 강조한다
  - 옛 tagline: This is a pediatric case, so we need the correctly sized child pad.
  - 옛 keyPhrases: ['An adult pad on a child concentrates the current.', "Match the pad to the patient's weight range.", 'Confirm full skin contact on smaller anatomy.']

### 9.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: An adult pad that doesn't fit a child can concentrate the current.
  ko: 아이에게 맞지 않는 성인용 패드는 전류를 한곳에 모을 수 있습니다.
  chunks: An adult pad / that doesn't fit / a child / can concentrate / the current / .
  goal: 1 · tag: 크기 위험 · icon: baby
  why: that doesn't fit a child가 아이 몸에 맞지 않는 성인용 패드로 범위를 좁히고, can은 늘 그렇다는 단정이 아니라 그럴 수 있다는 가능성이에요. 패드는 제조사가 정한 체중 범위에 맞춰 골라요.
  distractorsKo: ['아이에게 맞지 않는 성인용 패드는 피부에서 쉽게 떨어질 수 있습니다.', '소아용 접지 패드는 성인용 패드보다 크기가 작게 나옵니다.']
  blank: concentrate ← ['delay', 'eliminate', 'concentrate', 'record']
  decoy: a cart
    decoy@0: a cart that doesn't fit a child can concentrate the current.
    decoy@1: An adult pad a cart a child can concentrate the current.
    decoy@2: An adult pad that doesn't fit a cart can concentrate the current.
    decoy@3: An adult pad that doesn't fit a child a cart the current.
    decoy@4: An adult pad that doesn't fit a child can concentrate a cart.
검토 B가 본 옛 값:
  en: An adult pad on a child concentrates the current.
  ko: 아동에게 성인용 패드를 쓰면 전류가 한곳에 모입니다.
  chunks: An adult pad / on a child / concentrates / the current / .
  goal: 1 · tag: 크기 위험 · icon: baby
  why: An adult pad on a child 전체가 주어이고, 동사 concentrates 하나로 결과를 말해요.
  distractorsKo: ['소아용 패드는 성인용보다 크기가 작게 나옵니다.', '패드 크기는 제조사 사용 설명서에 따릅니다.']
  blank: concentrates ← ['delays', 'eliminates', 'concentrates', 'records']
  decoy: on a cart

### 9.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Match the pad to the patient's weight range.
  ko: 환자 체중 범위에 맞는 패드를 고르세요.
  chunks: Match the pad / to the patient's / weight range / .
  goal: 1 · tag: 체중 맞춤 · icon: check
  why: Match A to B 틀로 패드를 환자 몸에 맞추라는 방향을 분명히 하고, weight range는 정확한 값이 아니라 범위예요.
  distractorsKo: ['체중 범위를 라벨에서 읽으세요.', '패드 유통기한은 겉면에 적혀 있어요.']
  blank: weight ← ['shift', 'bed', 'room', 'weight']
  decoy: room number
    decoy@0: room number to the patient's weight range.
    decoy@1: Match the pad room number weight range.
    decoy@2: Match the pad to the patient's room number.

### 9.2 (keyPhrase) — B와 다른 필드: chunks, distractorsKo, blank
지금:
  en: Confirm full skin contact on smaller anatomy.
  ko: 작은 부위에도 완전 밀착을 확인하세요.
  chunks: Confirm / full skin contact / on smaller anatomy / .
  goal: 2 · tag: 밀착 확인 · icon: check
  why: Confirm은 한 번 보는 것보다 확실히 해 두라는 동사이고, on smaller anatomy가 작은 부위일수록 더 신경 쓰라는 범위를 붙여요.
  distractorsKo: ['밀착을 확인할 작은 부위에 조명을 맞추세요.', '작은 부위일수록 크기가 작아야 해요.']
  blank: full ← ['full', 'thin', 'warm', 'early']
  decoy: on the label
    decoy@0: on the label full skin contact on smaller anatomy.
    decoy@1: Confirm on the label on smaller anatomy.
    decoy@2: Confirm full skin contact on the label.
검토 B가 본 옛 값:
  en: Confirm full skin contact on smaller anatomy.
  ko: 작은 부위에도 완전 밀착을 확인하세요.
  chunks: Confirm full skin contact / on smaller / anatomy / .
  goal: 2 · tag: 밀착 확인 · icon: check
  why: Confirm은 한 번 보는 것보다 확실히 해 두라는 동사이고, on smaller anatomy가 작은 부위일수록 더 신경 쓰라는 범위를 붙여요.
  distractorsKo: ['밀착을 확인한 시각을 기록지에 적으세요.', '작은 부위일수록 크기가 작아야 해요.']
  blank: full ← ['full', 'loud', 'blue', 'early']
  decoy: on the label

### 9.3 — B와 다른 필드: 없음
지금:
  en: This is a pediatric case, so we need the correctly sized child pad.
  ko: 소아 환자이니 크기가 맞는 소아용 패드가 필요합니다.
  chunks: This is a pediatric case, / so we need / the correctly sized / child pad / .
  goal: 1 · tag: 소아 패드 · icon: baby
  why: This is a pediatric case가 이유를, so we need가 그 결과를 이어요. correctly sized는 정확히 맞는 크기를 한 덩어리로 말해요.
  distractorsKo: ['소아 환자이니 크기가 맞는 소아용 마스크가 필요합니다.', '소아 환자이니 소아용 패드가 있는지 물어봅니다.']
  blank: pediatric ← ['complex', 'pediatric', 'routine', 'long']
  decoy: child gown
    decoy@0: child gown so we need the correctly sized child pad.
    decoy@1: This is a pediatric case, child gown the correctly sized child pad.
    decoy@2: This is a pediatric case, so we need child gown child pad.
    decoy@3: This is a pediatric case, so we need the correctly sized child gown.

### 9.4 — B와 다른 필드: blank
지금:
  en: Let's confirm the whole pad contacts her skin.
  ko: 패드 전체가 피부에 닿는지 확인합시다.
  chunks: Let's confirm / the whole pad / contacts her skin / .
  goal: 2 · tag: 전체 밀착 · icon: check
  why: Let's confirm으로 같이 확인하자는 제안을 하고, the whole pad가 일부가 아니라 전체가 대상임을 못 박아요.
  distractorsKo: ['패드 전체가 피부에 닿게 담요를 걷읍시다.', '패드는 몸이 움직이는 쪽으로 밀립니다.']
  blank: whole ← ['empty', 'spare', 'whole', 'smooth']
  decoy: contacts her bed
    decoy@0: contacts her bed the whole pad contacts her skin.
    decoy@1: Let's confirm contacts her bed contacts her skin.
    decoy@2: Let's confirm the whole pad contacts her bed.
검토 B가 본 옛 값:
  en: Let's confirm the whole pad contacts her skin.
  ko: 패드 전체가 피부에 닿는지 확인합시다.
  chunks: Let's confirm / the whole pad / contacts her skin / .
  goal: 2 · tag: 전체 밀착 · icon: check
  why: Let's confirm으로 같이 확인하자는 제안을 하고, the whole pad가 일부가 아니라 전체가 대상임을 못 박아요.
  distractorsKo: ['패드 전체가 피부에 닿게 담요를 걷읍시다.', '패드는 몸이 움직이는 쪽으로 밀립니다.']
  blank: whole ← ['empty', 'paper', 'whole', 'silent']
  decoy: contacts her bed

### 9.5 — B와 다른 필드: blank
지금:
  en: Check her weight range before you grab a pad.
  ko: 패드를 집기 전에 체중 범위를 확인하세요.
  chunks: Check her / weight range / before you grab / a pad / .
  goal: 1 · tag: 집기 전 확인 · icon: check
  why: before you grab a pad가 패드를 손에 쥐기 전이라는 시점을 정해, 크기를 먼저 보고 고르는 순서를 만들어요.
  distractorsKo: ['패드를 집기 전에 환자 차트를 열어 보세요.', '체중 범위는 패드 겉면에 적혀 있어요.']
  blank: grab ← ['stack', 'hang', 'store', 'grab']
  decoy: a tray
    decoy@0: a tray weight range before you grab a pad.
    decoy@1: Check her a tray before you grab a pad.
    decoy@2: Check her weight range a tray a pad.
    decoy@3: Check her weight range before you grab a tray.
검토 B가 본 옛 값:
  en: Check her weight range before you grab a pad.
  ko: 패드를 집기 전에 체중 범위를 확인하세요.
  chunks: Check her / weight range / before you grab / a pad / .
  goal: 1 · tag: 집기 전 확인 · icon: check
  why: before you grab a pad가 패드를 손에 쥐기 전이라는 시점을 정해, 크기를 먼저 보고 고르는 순서를 만들어요.
  distractorsKo: ['패드를 집기 전에 환자 차트를 열어 보세요.', '체중 범위는 패드 겉면에 적혀 있어요.']
  blank: grab ← ['mail', 'hang', 'paint', 'grab']
  decoy: a tray

### 뉘앙스 9·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-pad
    - w-grab
    - w-adult
    - w-child
    cue: '순회간호사 → 소아 순회간호사: 동료가 패드를 집어 드는 것이 보이지만, 어떤 패드인지 아직 모른다. 단정하지 않고 먼저 무엇을 집었는지 묻는다.'
    scale:
    - Which pad did you grab?
    - Is that an adult pad for a child?
    - Wrong pad, that's way too big!
    answerAt: 0
    why: 무슨 패드인지 확인하기 전에 틀렸다고 말하면 동료가 방어적으로 돼요. 먼저 '어떤 패드를 집었어요?'라고 물으면 동료가 직접 보고 알아채요. 소아용 패드는 제조사가 정한 체중 범위에 맞춰 골라요.
    example: Which pad did you grab?
    exKo: 어떤 패드를 집으셨어요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-pad
    - w-grab
    - w-adult
    - w-child
    cue: '순회간호사 → 소아 순회간호사: 동료가 패드를 집어 드는 것이 보이지만, 어떤 패드인지 아직 모른다. 단정하지 않고 먼저 무엇을 집었는지 묻는다.'
    scale:
    - Which pad did you grab?
    - Is that an adult pad for a child?
    - Wrong pad, that's way too big!
    answerAt: 0
    why: 무슨 패드인지 확인하기 전에 틀렸다고 말하면 동료가 방어적으로 돼요. 먼저 '어떤 패드를 집었어요?'라고 물으면 동료가 직접 보고 알아채요. 성인용 패드를 아이에게 쓰면 접촉이 한곳에 몰릴 수 있어서, 소아용 크기를 제조사 체중 범위에 맞춰 골라요.
    example: Which pad did you grab?
    exKo: 어떤 패드를 집으셨어요?

### 뉘앙스 9·1 context — B와 다름
지금:
    kind: context
    words:
    - w-pad
    - w-child
    word: pad
    ko: 패드
    scenes:
    - who: 순회간호사 → 소아 순회간호사
      icon: me
      en: Let's match the pad to her weight range.
      ok: true
    - who: 수술 기록
      icon: board
      en: Pediatric return pad applied; sized to patient weight range.
      ok: true
    - who: 패드를 잘못 집은 순간, 동료에게
      icon: me
      en: In a child, please reconsider using an adult return electrode pad and choose one rated for her weight range, as the manufacturer recommends.
      fix: Wait, that's an adult pad. Let's get the child pad.
      ok: false
    why: 위급한 순간에 이유를 길게 풀어 말하면 손은 그대로 그 패드를 붙이게 돼요. 무엇이 문제인지와 무엇을 할지를 짧게 먼저 말하고, 이유는 나중에 설명해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-pad
    - w-child
    word: pad
    ko: 패드
    scenes:
    - who: 순회간호사 → 소아 순회간호사
      icon: me
      en: Let's match the pad to her weight range.
      ok: true
    - who: 수술 기록
      icon: board
      en: Pediatric return pad applied; sized to patient weight range.
      ok: true
    - who: 패드를 잘못 집은 순간, 동료에게
      icon: me
      en: In a child, an adult return electrode pad yields a higher current density over a smaller contact area, which risks thermal injury, so please reconsider the pad.
      fix: Wait, that's an adult pad. Let's get the child pad.
      ok: false
    why: 위급한 순간에 이유를 길게 풀어 말하면 손은 그대로 그 패드를 붙이게 돼요. 무엇이 문제인지와 무엇을 할지를 짧게 먼저 말하고, 이유는 나중에 설명해요.

### 뉘앙스 9·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-pad
    - w-match
    - w-weight
    - w-range
    who: 순회간호사 → 소아 순회간호사 · 패드 크기
    icon: me
    before:
    - ''
    - A bigger pad is always safer, so grab the biggest one.
    - ''
    options:
    - A bigger pad is always safer, so grab the biggest one.
    - Let's match the pad to her weight range first.
    - I'll trim an adult pad down so it fits her.
    answer: Let's match the pad to her weight range first.
    notes:
      A bigger pad is always safer, so grab the biggest one.: 큰 패드가 항상 안전한 것은 아니다. 작은 몸에는 크기가 맞지 않아 밀착이 어렵다.
      Let's match the pad to her weight range first.: 체중 범위에 맞는 크기를 먼저 고르자고 해서 제조사 기준을 따른다.
      I'll trim an adult pad down so it fits her.: 패드를 잘라 쓰면 제조사 설명에 어긋나고 접촉 면적과 전류 분포가 달라진다.
    why: 소아용 패드는 체중 범위에 맞춰 골라요. 크기가 너무 크면 몸에 닿지 못하고, 잘라 쓰는 것은 제조사 설명에 맞지 않아요. 크기는 제조사 표시와 기관 지침을 따라요.
    ko: 먼저 체중 범위에 맞는 패드를 골라요

### order 9 — B와 같음
지금:
  ko 소아 접지 패드 크기 4문장 순서 · why 소아 환자임을 먼저 말하고, 패드를 집기 전에 체중 범위를 보고, 그 범위에 맞는 패드를 고른 뒤, 붙인 다음 밀착을 확인해요.
  - This is a pediatric case, so we need the correctly sized child pad. | 소아 환자이니 크기가 맞는 소아용 패드가 필요합니다 | 상황
  - Check her weight range before you grab a pad. | 패드를 집기 전에 체중 범위를 확인하세요 | 확인
  - Match the pad to that range. | 그 범위에 맞는 패드를 고르세요 | 선택
  - Confirm full skin contact on her smaller anatomy. | 작은 부위에도 완전 밀착을 확인하세요 | 밀착

## 10. 습기·소독액 화상 예방 — seed 바뀜, 전부 실음
- persona: Steven Park (순회간호사) · mood neutral · 꼼꼼하게 점검함 · 다음 순서를 묻는다 · role colleague
- tagline: Prep's on — what's next before we drape?
- brief: 소독액 고임과 습기로 인한 화상을 예방하세요.
- goals: ['패드 아래와 드레이프의 소독액 고임을 제거한다', '알코올 소독액을 완전히 건조시킨다']
- keyPhrases: ['Wet skin under the pad can cause a burn.', 'Wick away any pooled prep before we drape.', 'Let the alcohol prep dry fully first.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 꼼꼼하게 점검함 · 위험을 짚어 말한다
  - 옛 tagline: Let's make sure no prep solution pooled under the pad or the drapes.

### 10.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Wet skin under the pad can cause a burn.
  ko: 패드 아래 젖은 피부는 화상을 일으킬 수 있습니다.
  chunks: Wet skin / under the pad / can cause / a burn / .
  goal: 1 · tag: 젖은 피부 · icon: siren
  why: Wet skin under the pad가 위험한 조건이고 can cause a burn이 가능한 결과예요. can은 반드시가 아니라 가능성을 말해요.
  distractorsKo: ['패드 아래 젖은 피부는 패드를 들뜨게 합니다.', '패드 아래 젖은 피부는 밀착을 떨어뜨립니다.']
  blank: Wet ← ['Wet', 'Loud', 'Pale', 'Thin']
  decoy: a rash
    decoy@0: a rash under the pad can cause a burn.
    decoy@1: Wet skin a rash can cause a burn.
    decoy@2: Wet skin under the pad a rash a burn.
    decoy@3: Wet skin under the pad can cause a rash.

### 10.1 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Wick away any pooled prep before we drape.
  ko: 드레이프를 덮기 전에 고인 소독제를 흡수시켜 제거하세요.
  chunks: Wick away / any pooled prep / before we drape / .
  goal: 1 · tag: 고임 제거 · icon: check
  why: Wick away는 심지처럼 빨아들여 없애다라는 구동사라 문지르지 않고 흡수시켜 걷어 내는 방법을 말해요. any는 하나도 남기지 말라는 뉘앙스예요.
  distractorsKo: ['드레이프를 덮기 전에 고인 소독제를 흡수시킬 거즈를 펴 두세요.', '드레이프 아래의 소독제는 잘 마르지 않습니다.']
  blank: Wick ← ['Spray', 'Wick', 'Pour', 'Sweep']
  decoy: before we gown
    decoy@0: before we gown any pooled prep before we drape.
    decoy@1: Wick away before we gown before we drape.
    decoy@2: Wick away any pooled prep before we gown.
검토 B가 본 옛 값:
  en: Wick away any pooled prep before we drape.
  ko: 드레이프를 덮기 전에 고인 소독제를 흡수시켜 제거하세요.
  chunks: Wick away / any pooled prep / before we drape / .
  goal: 1 · tag: 고임 제거 · icon: check
  why: Wick away는 심지처럼 빨아들여 없애다라는 구동사라 문지르지 않고 흡수시켜 걷어 내는 방법을 말해요. any는 하나도 남기지 말라는 뉘앙스예요.
  distractorsKo: ['드레이프를 덮기 전에 고인 소독제를 흡수시킬 거즈를 펴 두세요.', '고인 소독제를 걷어 낸 거즈는 수술대에서 치우세요.']
  blank: Wick ← ['Spray', 'Wick', 'Pour', 'Sweep']
  decoy: before we gown

### 10.2 (keyPhrase) — B와 다른 필드: distractorsKo
지금:
  en: Let the alcohol prep dry fully first.
  ko: 알코올 소독제를 먼저 완전히 말리세요.
  chunks: Let the alcohol prep / dry fully / first / .
  goal: 2 · tag: 충분히 말리기 · icon: calendar
  why: Let은 사역 구조라 소독제가 스스로 마르게 놔두라는 뜻이고, fully는 겉만이 아니라 끝까지를 말해요.
  distractorsKo: ['말릴 소독제 옆의 거즈를 치우세요.', '알코올 증기는 드레이프 아래에 갇힐 수 있어요.']
  blank: fully ← ['loudly', 'upward', 'fully', 'slowly']
  decoy: turn blue
    decoy@0: turn blue dry fully first.
    decoy@1: Let the alcohol prep turn blue first.
    decoy@2: Let the alcohol prep dry fully turn blue.
검토 B가 본 옛 값:
  en: Let the alcohol prep dry fully first.
  ko: 알코올 소독제를 먼저 완전히 말리세요.
  chunks: Let the alcohol prep / dry fully / first / .
  goal: 2 · tag: 충분히 말리기 · icon: calendar
  why: Let은 사역 구조라 소독제가 스스로 마르게 놔두라는 뜻이고, fully는 겉만이 아니라 끝까지를 말해요.
  distractorsKo: ['다 마른 부위에 드레이프를 덮으세요.', '알코올 증기는 드레이프 아래에 갇힐 수 있어요.']
  blank: fully ← ['loudly', 'upward', 'fully', 'slowly']
  decoy: turn blue

### 10.3 — B와 다른 필드: 없음
지금:
  en: Let's make sure no prep solution pooled under the pad.
  ko: 패드 아래 소독액이 고이지 않았는지 확인합시다.
  chunks: Let's make sure / no prep solution / pooled / under the pad / .
  goal: 1 · tag: 고임 확인 · icon: check
  why: make sure는 틀림없이 하도록 확인하다라는 뜻이라 한 번 훑는 것보다 확실히 하자는 느낌이고, pooled는 이미 일어난 일이라 과거형이에요.
  distractorsKo: ['패드 아래 소독액이 고이지 않았는지 조명으로 비춥시다.', '소독액은 몸의 낮은 곳으로 흘러서 고입니다.']
  blank: under ← ['during', 'until', 'despite', 'under']
  decoy: under the lamp
    decoy@0: under the lamp no prep solution pooled under the pad.
    decoy@1: Let's make sure under the lamp pooled under the pad.
    decoy@2: Let's make sure no prep solution under the lamp under the pad.
    decoy@3: Let's make sure no prep solution pooled under the lamp.

### 10.4 — B와 다른 필드: blank
지금:
  en: Give the prep enough time to dry before we drape.
  ko: 드레이프를 덮기 전에 소독제가 마를 시간을 충분히 주세요.
  chunks: Give the prep / enough time / to dry / before we drape / .
  goal: 2 · tag: 건조 시간 · icon: calendar
  why: enough time to dry에서 enough가 짧게 넘기지 말라는 기준이에요. 필요한 시간은 제품 사용 설명서를 따라요.
  distractorsKo: ['드레이프를 덮기 전에 소독제가 마를 시간을 시계로 재세요.', '드레이프를 덮기 전에 소독제마다 마르는 시간이 달라요.']
  blank: enough ← ['enough', 'wide', 'clean', 'quiet']
  decoy: to cool
    decoy@0: to cool enough time to dry before we drape.
    decoy@1: Give the prep to cool to dry before we drape.
    decoy@2: Give the prep enough time to cool before we drape.
    decoy@3: Give the prep enough time to dry to cool.
검토 B가 본 옛 값:
  en: Give the prep enough time to dry before we drape.
  ko: 드레이프를 덮기 전에 소독제가 마를 시간을 충분히 주세요.
  chunks: Give the prep / enough time / to dry / before we drape / .
  goal: 2 · tag: 건조 시간 · icon: calendar
  why: enough time to dry에서 enough가 짧게 넘기지 말라는 기준이에요. 필요한 시간은 제품 사용 설명서를 따라요.
  distractorsKo: ['드레이프를 덮기 전에 소독제가 마를 시간을 시계로 재세요.', '드레이프를 덮기 전에 소독제마다 마르는 시간이 달라요.']
  blank: enough ← ['enough', 'green', 'sunny', 'quiet']
  decoy: to cool

### 10.5 — B와 다른 필드: 없음
지금:
  en: Check that the drapes are dry too.
  ko: 드레이프도 말랐는지 확인하세요.
  chunks: Check / that the drapes / are dry too / .
  goal: 2 · tag: 드레이프 건조 · icon: check
  why: too가 앞에서 말한 피부와 소독제에 이어 드레이프도 같은 조건이라는 점을 덧붙여요.
  distractorsKo: ['젖은 드레이프는 교체해야 해요.', '말랐는지 확인할 드레이프를 꺼내 오세요.']
  blank: dry ← ['flat', 'dry', 'folded', 'open']
  decoy: are tight too
    decoy@0: are tight too that the drapes are dry too.
    decoy@1: Check are tight too are dry too.
    decoy@2: Check that the drapes are tight too.

### 뉘앙스 10·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-prep
    - w-dry
    - w-fully
    - w-drape
    cue: '순회간호사 → 순회간호사: 알코올 소독제를 바른 직후라 아직 마르지 않았다. 드레이프를 덮기 전에 다 말랐는지 확인하자고 한다.'
    scale:
    - Is the prep dry yet?
    - Is the prep fully dry before we drape?
    - Nobody drapes until the prep is dry.
    answerAt: 1
    why: 알코올 소독제가 덜 마르면 소작기 불꽃에 불이 붙을 수 있고, 패드 아래 고인 소독액은 피부 손상의 원인이 돼요. '다 말랐는지, 덮기 전에'처럼 시점을 짚는 질문이 확인으로 이어져요. 마르는 시간은 소독제 제조사 설명과 기관 정책을 따라요.
    example: Is the prep fully dry before we drape?
    exKo: 드레이프를 덮기 전에 소독제가 완전히 말랐나요?

### 뉘앙스 10·1 context — B와 같음
지금:
    kind: context
    words:
    - w-prep
    - w-pool
    word: prep
    ko: 소독제
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: Pooled alcohol prep is a flammable hazard and can cause a thermal burn under the return electrode.
      fix: We're letting the skin cleaner dry completely before we start, to keep you safe.
      ok: false
    - who: 순회간호사 → 순회간호사
      icon: me
      en: Let's wick away any pooled prep before we drape.
      ok: true
    - who: 수술 기록
      icon: board
      en: Prep allowed to dry fully; no pooling under pad or drapes.
      ok: true
    why: 동료끼리는 정확한 위험을 그대로 말해도 돼요. 환자에게 화재나 화상 같은 말을 풀이 없이 하면 겁만 나요. 환자에게는 무엇을 하는지만 쉬운 말로 전해요.

### 뉘앙스 10·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-prep
    - w-wick
    - w-pool
    - w-drape
    - w-dry
    - w-fully
    who: 순회간호사 → 순회간호사 · 소독제 말리기
    icon: me
    before:
    - ''
    - A quick wipe is enough; it'll dry under the drape.
    - ''
    options:
    - A quick wipe is enough; it'll dry under the drape.
    - We'll start cautery and the heat will dry it off.
    - Let's wick away pooled prep and let it dry fully before we drape.
    answer: Let's wick away pooled prep and let it dry fully before we drape.
    notes:
      A quick wipe is enough; it'll dry under the drape.: 드레이프 아래에서 마르기를 기다리면 소독제가 갇혀 화상과 발화 위험이 남는다.
      We'll start cautery and the heat will dry it off.: 열로 말린다는 말은 소독제 위에서 소작하겠다는 뜻이라 발화 위험이 크다.
      Let's wick away pooled prep and let it dry fully before we drape.: 고인 소독제를 걷어 내고 완전히 마른 뒤 덮자고 해서 시점까지 분명하다.
    why: 소독제는 고이지 않게 걷어 내고 다 마른 뒤에 드레이프를 덮어요. 덮은 채 마르기를 기다리거나 소작 열로 말리는 것은 갇힌 소독액과 발화 위험을 남겨요.
    ko: 고인 소독제를 걷어 내고 다 마른 뒤에 덮어요

### order 10 — B와 다름
지금:
  ko 습기·소독액 화상 예방 4문장 순서 · why 고인 소독제를 먼저 걷어 내고, 충분히 말리고, 고인 게 남지 않았는지 확인한 뒤에야 덮을 수 있어요.
  - Wick away any pooled prep before we drape. | 드레이프를 덮기 전에 고인 소독제를 흡수시켜 제거하세요 | 고임
  - After that, let the alcohol prep dry fully. | 그다음 알코올 소독제를 완전히 말리세요 | 건조
  - Once it's dry, check that nothing has pooled before we drape. | 마르면 덮기 전에 고인 게 없는지 확인하세요 | 점검
  - Only then do we drape. | 그제야 드레이프를 덮어요 | 덮기
검토 B가 본 옛 order:
  ko 습기·소독액 화상 예방 4문장 순서 · why 고인 소독제를 먼저 걷어 내고, 충분히 말리고, 드레이프도 말랐는지 확인한 뒤에야 덮을 수 있어요.
  - Wick away any pooled prep before we drape. | 드레이프를 덮기 전에 고인 소독제를 흡수시켜 제거하세요 | 고임
  - After that, let the alcohol prep dry fully. | 그다음 알코올 소독제를 완전히 말리세요 | 건조
  - Once it's dry, check that the drapes are dry before we drape. | 마르면 덮기 전에 드레이프도 말랐는지 확인하세요 | 점검
  - Only then do we drape. | 그제야 드레이프를 덮어요 | 덮기

## 11. 단극·양극 선택 — seed 바뀜, 전부 실음
- persona: Amanda Hughes (스크럽테크) · mood neutral · 평소 방식대로 함 · 준비 상황을 알린다 · role colleague
- tagline: I've got the monopolar pencil set up like usual — anything else?
- brief: 집도의가 정한 mono·bipolar 모드를 확인하고 준비하세요.
- goals: ['집도의가 고른 모드를 확인하고 준비한다', '각 모드의 접지 요건을 이해한다']
- keyPhrases: ['Bipolar keeps the current between the tips.', "Monopolar needs a return pad, bipolar doesn't.", 'Near a pacemaker, bipolar is safer.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline, brief, goals
  - 옛 persona: 스크럽테크 · neutral · 기술적 이해가 깊음 · 차이를 설명한다
  - 옛 tagline: For this delicate tissue, let's set up bipolar instead of monopolar.
  - 옛 brief: 조직과 상황에 맞게 mono·bipolar를 선택하세요.
  - 옛 goals: ['조직과 위험도에 맞는 모드를 선택한다', '각 모드의 접지 요건을 이해한다']

### 11.0 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Bipolar keeps the current between the tips.
  ko: 양극은 전류를 양 끝 사이에만 유지합니다.
  chunks: Bipolar keeps / the current / between the tips / .
  goal: 2 · tag: 양극 원리 · icon: gear
  why: keeps ... between the tips는 전류가 새지 않고 두 끝 사이에 머문다는 뜻이에요.
  distractorsKo: ['양극은 집은 조직만 응고시킵니다.', '양극은 주로 섬세한 조직에 쓰는 편입니다.']
  blank: tips ← ['handles', 'hands', 'tips', 'cables']
  decoy: between the lights
    decoy@0: between the lights the current between the tips.
    decoy@1: Bipolar keeps between the lights between the tips.
    decoy@2: Bipolar keeps the current between the lights.
검토 B가 본 옛 값:
  en: Bipolar keeps the current between the tips.
  ko: 양극은 전류를 양 끝 사이에만 유지합니다.
  chunks: Bipolar keeps / the current / between the tips / .
  goal: 2 · tag: 양극 원리 · icon: gear
  why: keeps ... between the tips는 전류가 새지 않고 두 끝 사이에 머문다는 뜻이에요.
  distractorsKo: ['양극은 집은 조직만 응고시킵니다.', '양극은 주로 섬세한 조직에 쓰는 편입니다.']
  blank: tips ← ['walls', 'hands', 'tips', 'rooms']
  decoy: between the lights

### 11.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Monopolar needs a return pad, bipolar doesn't.
  ko: 단극은 접지 패드가 필요하지만 양극은 필요 없습니다.
  chunks: Monopolar needs / a return pad, / bipolar doesn't / .
  goal: 2 · tag: 패드 필요 · icon: check
  why: needs와 doesn't를 쉼표로 맞세워 단극과 양극의 차이를 한 문장에 나란히 놓아요.
  distractorsKo: ['단극은 전류가 몸을 거쳐 패드로 돌아옵니다.', '단극은 펜슬을 쓰지만 양극은 집게를 씁니다.']
  blank: return ← ['heat', 'foam', 'paper', 'return']
  decoy: a heat pad,
    decoy@0: a heat pad, a return pad, bipolar doesn't.
    decoy@1: Monopolar needs a heat pad, bipolar doesn't.
    decoy@2: Monopolar needs a return pad, a heat pad,.

### 11.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Near a pacemaker, bipolar is safer.
  ko: 심박동기 근처에서는 양극이 더 안전합니다.
  chunks: Near a pacemaker, / bipolar / is safer / .
  goal: 1 · tag: 심박동기 · icon: shield
  why: Near a pacemaker가 조건을 문장 앞에 먼저 놓아 어떤 상황의 판단인지 밝히고, safer는 단극보다 낫다는 비교예요.
  distractorsKo: ['심박동기 보유자는 장치 종류가 중요합니다.', 'ICD 근처에서도 양극이 더 안전합니다.']
  blank: safer ← ['safer', 'faster', 'louder', 'slower']
  decoy: is quieter
    decoy@0: is quieter bipolar is safer.
    decoy@1: Near a pacemaker, is quieter is safer.
    decoy@2: Near a pacemaker, bipolar is quieter.

### 11.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: For this delicate tissue, the surgeon wants bipolar set up instead of monopolar.
  ko: 섬세한 조직이라 집도의가 단극 대신 양극을 준비해 달래요.
  chunks: For this delicate tissue, / the surgeon wants / bipolar set up / instead of monopolar / .
  goal: 1 · tag: 모드 선택 · icon: gear
  why: For this delicate tissue가 이유를 앞에서 주고, the surgeon wants가 모드를 정하는 사람이 집도의라는 점을 밝혀요. instead of로 고르지 않을 쪽을 함께 말해, 단극 대신 양극이라는 결정을 한 문장에 담아요.
  distractorsKo: ['신경 가까이라 집도의가 단극 대신 양극을 준비해 달래요.', '섬세한 조직이라 집도의가 단극 대신 양극을 미리 시험해 달래요.']
  blank: delicate ← ['thick', 'delicate', 'dense', 'scarred']
  decoy: instead of suction
    decoy@0: instead of suction the surgeon wants bipolar set up instead of monopolar.
    decoy@1: For this delicate tissue, instead of suction bipolar set up instead of monopolar.
    decoy@2: For this delicate tissue, the surgeon wants instead of suction instead of monopolar.
    decoy@3: For this delicate tissue, the surgeon wants bipolar set up instead of suction.
검토 B가 본 옛 값:
  en: For this delicate tissue, let's set up bipolar instead of monopolar.
  ko: 섬세한 조직이니 단극 대신 양극을 준비합시다.
  chunks: For this delicate tissue, / let's set up / bipolar / instead of monopolar / .
  goal: 1 · tag: 모드 선택 · icon: gear
  why: instead of로 고르지 않을 쪽을 함께 밝혀 단극 대신 양극이라는 선택을 한 문장에 담고, For this delicate tissue가 이유를 앞에서 줘요.
  distractorsKo: ['신경 가까이라 단극 대신 양극을 준비합시다.', '양극을 준비할 자리를 메이요 위에 비웁시다.']
  blank: delicate ← ['thick', 'delicate', 'dense', 'scarred']
  decoy: instead of suction

### 11.4 — B와 다른 필드: 없음
지금:
  en: Bipolar doesn't need a return pad at all.
  ko: 양극은 접지 패드가 아예 필요 없습니다.
  chunks: Bipolar doesn't need / a return pad / at all / .
  goal: 2 · tag: 패드 불필요 · icon: check
  why: at all은 조금도라는 강조예요. 양극은 전류가 집게 끝 사이에서 돌아와서 접지 패드가 필요 없어요.
  distractorsKo: ['양극은 집게 끝 사이로 전류가 흐릅니다.', '양극은 접지 패드 경보도 울리지 않습니다.']
  blank: need ← ['touch', 'hold', 'need', 'wear']
  decoy: a fresh pad
    decoy@0: a fresh pad a return pad at all.
    decoy@1: Bipolar doesn't need a fresh pad at all.
    decoy@2: Bipolar doesn't need a return pad a fresh pad.

### 11.5 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Let's ask the surgeon to choose the mode that fits this tissue.
  ko: 이 조직에 맞는 모드를 집도의에게 골라 달라고 합시다.
  chunks: Let's ask / the surgeon / to choose the mode / that fits this tissue / .
  goal: 1 · tag: 모드 고르기 · icon: gear
  why: Let's ask the surgeon to ...는 모드를 정하는 일을 집도의에게 맡기고 팀이 함께 부탁하자는 제안이에요. that fits this tissue가 mode를 꾸며 기준을 줘요. 어떤 모드인지는 말하지 않고 기준만 말해요.
  distractorsKo: ['이 조직에 맞는 모드를 집도의에게 적어 달라고 합시다.', '단극과 양극 모드는 장비마다 이름이 다릅니다.']
  blank: fits ← ['heals', 'hurts', 'stains', 'fits']
  decoy: this cable
    decoy@0: this cable the surgeon to choose the mode that fits this tissue.
    decoy@1: Let's ask this cable to choose the mode that fits this tissue.
    decoy@2: Let's ask the surgeon this cable that fits this tissue.
    decoy@3: Let's ask the surgeon to choose the mode this cable.
검토 B가 본 옛 값:
  en: Let's choose the mode that fits this tissue.
  ko: 이 조직에 맞는 모드를 고릅시다.
  chunks: Let's choose / the mode / that fits / this tissue / .
  goal: 1 · tag: 모드 고르기 · icon: gear
  why: Let's choose는 같이 정하자는 제안이고, that fits this tissue가 mode를 꾸며 기준을 줘요. 어떤 모드인지는 말하지 않고 기준만 말해요.
  distractorsKo: ['이 조직에 맞는 모드를 적읍시다.', '단극과 양극 모드는 장비마다 다릅니다.']
  blank: fits ← ['heals', 'hurts', 'stains', 'fits']
  decoy: this cable

### 뉘앙스 11·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-bipolar
    - w-monopolar
    - w-delicate
    - w-set
    cue: '순회간호사 → 스크럽테크: 집도의가 양극만 쓰겠다고 방금 말했다. 그 말을 스크럽테크에게 그대로 전한다.'
    scale:
    - Do we have the bipolar forceps ready on the field?
    - Let's set up bipolar for this delicate tissue first.
    - The surgeon wants bipolar only, so no monopolar out.
    answerAt: 2
    why: 양극을 쓸지 단극을 쓸지는 집도의가 정해요. 집도의가 이미 말했다면 '집도의가 이렇게 원한다'는 사실 그대로를 전해야 스크럽테크가 기구를 맞게 준비해요. 준비가 됐는지 묻거나 혼자 제안하는 말은 이미 정해진 결정을 전하는 말이 아니에요.
    example: The surgeon wants bipolar only, so no monopolar out.
    exKo: 집도의가 양극만 원하시니 단극은 꺼내지 마세요.

### 뉘앙스 11·1 context — B와 다름
지금:
    kind: context
    words:
    - w-bipolar
    - w-monopolar
    word: bipolar
    ko: 양극
    scenes:
    - who: 순회간호사 → 스크럽테크
      icon: me
      en: The surgeon wants bipolar set up for this tissue.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: We're using bipolar instead of monopolar, so no return electrode is needed.
      fix: We'll use a tool that keeps the electricity to the small area being treated.
      ok: false
    - who: 수술 기록
      icon: board
      en: Bipolar used for delicate tissue; return pad not required.
      ok: true
    why: 동료끼리는 bipolar, return electrode가 바로 통해요. 환자에게 풀이 없이 말하면 무슨 뜻인지 남지 않아요. 환자에게는 전기를 어디에 쓰는지를 쉬운 말로 전해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-bipolar
    - w-monopolar
    word: bipolar
    ko: 양극
    scenes:
    - who: 순회간호사 → 스크럽테크
      icon: me
      en: Could we set up bipolar for this tissue?
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: We're using bipolar instead of monopolar, so no return electrode is needed.
      fix: We'll use a tool that keeps the electricity to the small area being treated.
      ok: false
    - who: 수술 기록
      icon: board
      en: Bipolar used for delicate tissue; return pad not required.
      ok: true
    why: 동료끼리는 bipolar, return electrode가 바로 통해요. 환자에게 풀이 없이 말하면 무슨 뜻인지 남지 않아요. 환자에게는 전기를 어디에 쓰는지를 쉬운 말로 전해요.

### 뉘앙스 11·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-bipolar
    - w-monopolar
    - w-delicate
    - w-set
    who: 순회간호사 → 스크럽테크 · 양극 준비
    icon: me
    before:
    - ''
    - Monopolar and bipolar are the same, so use whichever is closer.
    - ''
    options:
    - The surgeon wants bipolar set up for this delicate tissue.
    - Monopolar and bipolar are the same, so use whichever is closer.
    - I'll switch the surgeon over to bipolar myself.
    answer: The surgeon wants bipolar set up for this delicate tissue.
    notes:
      The surgeon wants bipolar set up for this delicate tissue.: 집도의가 정한 모드를 스크럽테크에게 그대로 전한다.
      Monopolar and bipolar are the same, so use whichever is closer.: 단극은 접지 패드가 필요하고 전류 경로가 달라 둘은 같지 않다.
      I'll switch the surgeon over to bipolar myself.: 어떤 방식을 쓸지는 집도의가 정한다. 간호사가 대신 바꾸는 것은 역할 밖이다.
    why: 어떤 모드를 쓸지는 집도의가 정해요. 간호사는 그 결정을 그대로 전하고, 스크럽테크는 그에 맞춰 준비해요. 둘이 같다고 하거나 간호사가 대신 바꾸는 것은 맞지 않아요.
    ko: 집도의가 섬세한 조직이라 양극을 준비해 달래요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-bipolar
    - w-monopolar
    - w-delicate
    - w-set
    who: 순회간호사 → 스크럽테크 · 양극 준비
    icon: me
    before:
    - ''
    - Monopolar and bipolar are the same, so use whichever is closer.
    - ''
    options:
    - Could we set up bipolar for this delicate tissue?
    - Monopolar and bipolar are the same, so use whichever is closer.
    - I'll switch the surgeon over to bipolar myself.
    answer: Could we set up bipolar for this delicate tissue?
    notes:
      Could we set up bipolar for this delicate tissue?: 스크럽테크에게 조직에 맞는 양극을 준비하자고 제안한다.
      Monopolar and bipolar are the same, so use whichever is closer.: 단극은 접지 패드가 필요하고 전류 경로가 달라 둘은 같지 않다.
      I'll switch the surgeon over to bipolar myself.: 어떤 방식을 쓸지는 집도의가 정한다. 간호사가 대신 바꾸는 것은 역할 밖이다.
    why: 단극과 양극은 전류가 가는 길이 달라서 상황에 맞게 골라야 해요. 고르는 것은 집도의이고, 간호사와 스크럽은 그에 맞춰 준비해요.
    ko: 섬세한 조직이니 양극을 준비해 주실래요?

### order 11 — B와 다름
지금:
  ko 단극·양극 선택 4문장 순서 · why 조직에 맞는 모드는 집도의에게 골라 달라고 먼저 말하고, 섬세한 조직이라 집도의가 양극을 원한다고 전하고, 양극은 접지 패드가 필요 없다는 점을 알리고, 집도의가 단극으로 바꾸면 패드가 다시 필요하다고 짚어 닫아요.
  - Let's ask the surgeon to choose the mode that fits this tissue. | 이 조직에 맞는 모드를 집도의에게 골라 달라고 합시다 | 선택
  - For this delicate tissue, the surgeon wants bipolar set up instead of monopolar. | 섬세한 조직이라 집도의가 단극 대신 양극을 준비해 달래요 | 결정
  - Bipolar doesn't need a return pad at all. | 양극은 접지 패드가 아예 필요 없습니다 | 이유
  - If the surgeon switches to monopolar, we'd still need a pad. | 집도의가 단극으로 바꾸면 그때는 패드가 필요해요 | 단서
검토 B가 본 옛 order:
  ko 단극·양극 선택 4문장 순서 · why 조직에 맞는 모드를 고르자고 먼저 말하고, 섬세한 조직이라 양극을 정하고, 양극은 접지 패드가 필요 없다는 점을 알리고, 단극으로 바꾸면 패드가 다시 필요하다고 짚어 닫아요.
  - Let's choose the mode that fits this tissue. | 이 조직에 맞는 모드를 고릅시다 | 선택
  - For this delicate tissue, let's set up bipolar instead of monopolar. | 섬세한 조직이니 단극 대신 양극을 준비합시다 | 결정
  - Bipolar doesn't need a return pad at all. | 양극은 접지 패드가 아예 필요 없습니다 | 이유
  - If we switch to monopolar, we'd still need a pad. | 단극으로 바꾸면 그때는 패드가 필요해요 | 단서

## 12. 오류 알람 대응 — seed 바뀜, 전부 실음
- persona: Derek Hall (생체의공 담당자) · mood neutral · 침착하게 원인 추적 · 단계적으로 점검한다 · role colleague
- tagline: Got your page about a pad alarm — what's the unit doing?
- brief: 소작기 오류 알람을 확인하고 원인을 찾으세요.
- goals: ['알람의 의미를 확인한다', '원인을 찾아 해결한 뒤 사용을 재개한다']
- keyPhrases: ['That alarm means the pad contact is poor.', 'Check for a lifted edge or a loose cable.', "Don't reactivate until we clear the fault."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 생체의공 담당자 · neutral · 침착하게 원인 추적 · 단계적으로 점검한다
  - 옛 tagline: The unit's throwing a pad contact alarm, let's find the fault.

### 12.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: That alarm means the pad contact is poor.
  ko: 그 알람은 패드 접촉이 좋지 않다는 뜻입니다.
  chunks: That alarm means / the pad contact / is poor / .
  goal: 1 · tag: 알람 뜻 · icon: bell
  why: That alarm means ...는 소리의 뜻을 풀어 주는 설명 틀이고, poor는 접촉이 부족하다는 상태를 말해요.
  distractorsKo: ['그 알람은 케이블이 빠졌을 수도 있다는 뜻입니다.', '패드 접촉 알람은 장비가 스스로 감지합니다.']
  blank: poor ← ['poor', 'strong', 'wet', 'slow']
  decoy: the drape
    decoy@0: the drape the pad contact is poor.
    decoy@1: That alarm means the drape is poor.
    decoy@2: That alarm means the pad contact the drape.

### 12.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Check for a lifted edge or a loose cable.
  ko: 들뜬 가장자리나 헐거운 케이블이 있는지 확인하세요.
  chunks: Check / for a lifted edge / or / a loose cable / .
  goal: 2 · tag: 원인 찾기 · icon: magnify
  why: Check for a ... or a ...는 확인할 후보를 or로 나열해 하나만 보지 말고 둘 다 보라는 뜻이에요.
  distractorsKo: ['들뜬 가장자리나 헐거운 케이블 쪽으로 불빛을 비추세요.', '알람과 함께 뜨는 메시지를 끝까지 읽으세요.']
  blank: lifted ← ['dirty', 'lifted', 'flat', 'small']
  decoy: a spare cable
    decoy@0: a spare cable for a lifted edge or a loose cable.
    decoy@1: Check a spare cable or a loose cable.
    decoy@2: Check for a lifted edge a spare cable a loose cable.
    decoy@3: Check for a lifted edge or a spare cable.
검토 B가 본 옛 값:
  en: Check for a lifted edge or a loose cable.
  ko: 들뜬 가장자리나 헐거운 케이블이 있는지 확인하세요.
  chunks: Check / for a lifted / edge / or a loose cable / .
  goal: 2 · tag: 원인 찾기 · icon: magnify
  why: Check for a ... or a ...는 확인할 후보를 or로 나열해 하나만 보지 말고 둘 다 보라는 뜻이에요.
  distractorsKo: ['들뜬 가장자리나 헐거운 케이블 쪽으로 불빛을 비추세요.', '알람과 함께 뜨는 메시지를 끝까지 읽으세요.']
  blank: lifted ← ['dirty', 'lifted', 'flat', 'small']
  decoy: or a spare cable

### 12.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Don't reactivate until we clear the fault.
  ko: 결함을 해결할 때까지 재작동하지 마세요.
  chunks: Don't reactivate / until we clear / the fault / .
  goal: 2 · tag: 재작동 금지 · icon: siren
  why: Don't ... until은 할 때까지 하지 마라는 틀로, 조건이 풀리기 전의 금지를 말해요. fault를 해결해야 금지가 풀려요.
  distractorsKo: ['결함을 찾으며 소리를 줄이지 마세요.', '결함을 해결할 때까지 알람 메시지를 지우지 마세요.']
  blank: reactivate ← ['unplug', 'reset', 'reactivate', 'replace']
  decoy: the tray
    decoy@0: the tray until we clear the fault.
    decoy@1: Don't reactivate the tray the fault.
    decoy@2: Don't reactivate until we clear the tray.

### 12.3 — B와 다른 필드: 없음
지금:
  en: The unit's throwing a pad contact alarm, let's find the fault.
  ko: 기기가 패드 접촉 알람을 울리니 결함을 찾읍시다.
  chunks: The unit's throwing / a pad contact alarm, / let's find / the fault / .
  goal: 1 · tag: 결함 찾기 · icon: magnify
  why: throwing은 알람을 던지듯 울린다는 구어 표현이고, let's find the fault가 곧바로 할 일을 같이 하자고 말해요.
  distractorsKo: ['알람을 울리니 결함이 뜬 메시지를 읽읍시다.', '패드 접촉 알람은 소리와 불빛으로 알립니다.']
  blank: throwing ← ['pulling', 'hiding', 'filling', 'throwing']
  decoy: the stool
    decoy@0: the stool a pad contact alarm, let's find the fault.
    decoy@1: The unit's throwing the stool let's find the fault.
    decoy@2: The unit's throwing a pad contact alarm, the stool the fault.
    decoy@3: The unit's throwing a pad contact alarm, let's find the stool.

### 12.4 — B와 다른 필드: 없음
지금:
  en: Once we fix it, we can reactivate safely.
  ko: 고치고 나면 안전하게 다시 작동시킬 수 있습니다.
  chunks: Once we fix it, / we can reactivate / safely / .
  goal: 2 · tag: 재작동 조건 · icon: check
  why: Once we fix it가 조건이 풀리는 순간을 말하고, we can reactivate safely가 그때 허락되는 일이에요. safely가 허락의 이유예요.
  distractorsKo: ['고치고 나면 메시지를 닫을 수 있습니다.', '고치고 나면 원인을 차트에 남길 수 있습니다.']
  blank: safely ← ['safely', 'quickly', 'quietly', 'twice']
  decoy: we can restock
    decoy@0: we can restock we can reactivate safely.
    decoy@1: Once we fix it, we can restock safely.
    decoy@2: Once we fix it, we can reactivate we can restock.

### 12.5 — B와 다른 필드: 없음
지금:
  en: Let's check the cable connection first.
  ko: 먼저 케이블 연결을 확인합시다.
  chunks: Let's check / the cable connection / first / .
  goal: 1 · tag: 케이블 점검 · icon: gear
  why: first가 여러 원인 중 손쉬운 것부터 순서를 정해요. Let's check는 같이 보자는 제안이에요.
  distractorsKo: ['먼저 케이블 연결을 풀어 둡시다.', '케이블은 전용 소켓에만 맞습니다.']
  blank: connection ← ['length', 'connection', 'position', 'color']
  decoy: the cable holder
    decoy@0: the cable holder the cable connection first.
    decoy@1: Let's check the cable holder first.
    decoy@2: Let's check the cable connection the cable holder.

### 뉘앙스 12·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-check
    - w-unit
    - w-alarm
    - w-pad
    cue: '순회간호사 → 생체의공 담당자: 패드 접촉 경보가 울려 소작은 이미 멈춘 상태라 급한 위험은 없다. 담당자에게 시간이 될 때 와서 봐 달라고 청한다.'
    scale:
    - Could you check the unit when you can?
    - The pad alarm is on, can you check it?
    - Alarm's on, cautery held, need you now!
    answerAt: 0
    why: 소작이 이미 멈춰서 위급하지 않을 때는 '시간 되실 때 봐 주시겠어요?'가 담당자에게 맞는 부탁이에요. 급할 때만 '지금 와 주세요'라고 해요. 기기 점검과 수리는 담당자가 하고, 다시 쓸지는 점검 결과와 집도의 판단, 기관 정책에 따라요.
    example: Could you check the unit when you can?
    exKo: 시간 되실 때 기기를 봐 주시겠어요?

### 뉘앙스 12·1 context — B와 같음
지금:
    kind: context
    words:
    - w-fault
    - w-cable
    word: fault
    ko: 결함
    scenes:
    - who: 순회간호사 → 생체의공 담당자
      icon: me
      en: Let's find the fault before we reactivate.
      ok: true
    - who: 수술 기록
      icon: board
      en: Fault traced to loose cable connection; corrected before restart.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: A fault in the return electrode circuit triggered the contact alarm.
      fix: A safety alarm went off, so we paused to fix a connection.
      ok: false
    why: 동료끼리는 fault, circuit 같은 말이 정확해요. 환자에게 풀이 없이 하면 기계가 고장 났다는 말로만 들려 겁이 나요. 환자에게는 무엇을 하는지를 쉬운 말로 전해요.

### 뉘앙스 12·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-fault
    - w-reactivate
    - w-unit
    - w-alarm
    who: 순회간호사 → 생체의공 담당자 · 경보 대응
    icon: me
    before:
    - ''
    - I'll just silence the alarm and carry on.
    - ''
    options:
    - I'll just silence the alarm and carry on.
    - Can you help us find the fault before we reactivate?
    - I'll swap in a spare unit and start right away.
    answer: Can you help us find the fault before we reactivate?
    notes:
      I'll just silence the alarm and carry on.: 경보를 끄면 접촉이 나빠도 알 수 없어 화상 위험이 남는다.
      Can you help us find the fault before we reactivate?: 결함을 찾은 뒤에 다시 쓰자고 해서 경보의 원인을 확인한다.
      I'll swap in a spare unit and start right away.: 기기를 바꿔 바로 시작하겠다는 말이라, 원인이 패드나 케이블이면 그대로 남는다.
    why: 접촉 경보는 패드나 케이블에 문제가 있다는 신호예요. 소리만 끄거나 기기만 바꾸면 원인이 그대로 남아요. 원인을 찾고 해결한 뒤 다시 쓰는 것이 맞아요.
    ko: 다시 쓰기 전에 결함을 같이 찾아 주실래요?

### order 12 — B와 다름
지금:
  ko 오류 알람 대응 4문장 순서 · why 알람이 아직 울린다고 알리고, 결함을 풀기 전에는 다시 켜지 않기로 하고, 원인을 찾은 뒤, 고쳐야 안전하게 다시 켜요.
  - It's still throwing the pad contact alarm. | 아직도 패드 접촉 알람이 울리고 있어요 | 알람
  - Don't reactivate until we clear the fault. | 결함을 해결할 때까지 재작동하지 마세요 | 금지
  - Check for a lifted edge or a loose cable to find it. | 그걸 찾으려면 들뜬 가장자리나 헐거운 케이블을 확인하세요 | 원인
  - Once we fix it, we can reactivate safely. | 고치고 나면 안전하게 다시 작동시킬 수 있어요 | 재개
검토 B가 본 옛 order:
  ko 오류 알람 대응 4문장 순서 · why 알람을 알리고, 결함을 풀기 전에는 다시 켜지 않기로 하고, 원인을 찾은 뒤, 고쳐야 안전하게 다시 켜요.
  - The unit's throwing a pad contact alarm. | 기기가 패드 접촉 알람을 울리고 있어요 | 알람
  - Don't reactivate until we clear the fault. | 결함을 해결할 때까지 재작동하지 마세요 | 금지
  - Check for a lifted edge or a loose cable to find it. | 그걸 찾으려면 들뜬 가장자리나 헐거운 케이블을 확인하세요 | 원인
  - Once we fix it, we can reactivate safely. | 고치고 나면 안전하게 다시 작동시킬 수 있어요 | 재개

## 13. 부착면 피부 준비 — seed 바뀜, 전부 실음
- persona: Nicole Barnes (순회간호사) · mood neutral · 준비를 철저히 함 · 방법을 묻는다 · role colleague
- tagline: There's a lot of hair where the pad goes — how do you want to handle it?
- brief: 체모 제거와 피부 준비로 접지면을 마련하세요.
- goals: ['체모를 제거하고 피부를 청결히 준비한다', '밀착이 잘 되도록 부착면을 마련한다']
- keyPhrases: ["Clip, don't shave, to avoid nicks.", 'Wipe off lotion or moisture first.', 'Good prep means good contact and no burns.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 준비를 철저히 함 · 순서대로 안내한다
  - 옛 tagline: Let's clip the hair and wipe the site so the pad seats well.

### 13.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Clip, don't shave, to avoid nicks.
  ko: 상처를 피하려면 면도가 아니라 클리핑하세요.
  chunks: Clip, / don't shave, / to avoid nicks / .
  goal: 1 · tag: 털 정리 · icon: check
  why: Clip, don't shave는 할 것과 하지 말 것을 쉼표로 나란히 놓아 대비를 만들고, to avoid nicks가 이유예요.
  distractorsKo: ['상처가 없게 클리퍼 날을 갈아 두세요.', '클리퍼는 날이 피부에 바로 닿지 않게 돼 있어요.']
  blank: shave ← ['scrub', 'pluck', 'shave', 'scratch']
  decoy: don't rub,
    decoy@0: don't rub, don't shave, to avoid nicks.
    decoy@1: Clip, don't rub, to avoid nicks.
    decoy@2: Clip, don't shave, don't rub,.

### 13.1 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Wipe off lotion or moisture first.
  ko: 먼저 로션이나 습기를 닦아 내세요.
  chunks: Wipe off / lotion or moisture / first / .
  goal: 1 · tag: 닦아 내기 · icon: check
  why: Wipe off는 표면에 붙은 것을 닦아 떼어 내는 구동사이고, lotion or moisture는 두 가지를 or로 나열해요. first가 순서예요.
  distractorsKo: ['로션이나 습기를 닦을 거즈를 접으세요.', '로션은 접착을 잘 방해해요.']
  blank: moisture ← ['sound', 'metal', 'jewelry', 'moisture']
  decoy: gloves or gowns
    decoy@0: gloves or gowns lotion or moisture first.
    decoy@1: Wipe off gloves or gowns first.
    decoy@2: Wipe off lotion or moisture gloves or gowns.
검토 B가 본 옛 값:
  en: Wipe off lotion or moisture first.
  ko: 먼저 로션이나 습기를 닦아 내세요.
  chunks: Wipe off / lotion or moisture / first / .
  goal: 1 · tag: 닦아 내기 · icon: check
  why: Wipe off는 표면에 붙은 것을 닦아 떼어 내는 구동사이고, lotion or moisture는 두 가지를 or로 나열해요. first가 순서예요.
  distractorsKo: ['로션이나 습기를 닦을 거즈를 접으세요.', '로션은 접착을 잘 방해해요.']
  blank: moisture ← ['sound', 'sugar', 'jewelry', 'moisture']
  decoy: gloves or gowns

### 13.2 (keyPhrase) — B와 다른 필드: ko, distractorsKo, blank
지금:
  en: Good prep means good contact and no burns.
  ko: 피부 준비를 잘하면 접촉이 좋아지고 화상이 없습니다.
  chunks: Good prep / means / good contact / and no burns / .
  goal: 2 · tag: 준비의 결과 · icon: bulb
  why: Good prep means good contact...는 준비가 결과로 이어진다는 등식 꼴이고, good이 두 번 반복돼 준비와 접촉을 짝지어요.
  distractorsKo: ['피부 준비를 잘하면 접촉이 좋아지고 시작이 빠릅니다.', '피부 준비를 잘하면 접촉이 좋아지고 소음이 적습니다.']
  blank: burns ← ['burns', 'gloves', 'leaks', 'noise']
  decoy: and no leaks
    decoy@0: and no leaks means good contact and no burns.
    decoy@1: Good prep and no leaks good contact and no burns.
    decoy@2: Good prep means and no leaks and no burns.
    decoy@3: Good prep means good contact and no leaks.
검토 B가 본 옛 값:
  en: Good prep means good contact and no burns.
  ko: 좋은 소독 준비는 좋은 접촉과 화상 없음을 뜻합니다.
  chunks: Good prep / means / good contact / and no burns / .
  goal: 2 · tag: 준비의 결과 · icon: bulb
  why: Good prep means good contact...는 준비가 결과로 이어진다는 등식 꼴이고, good이 두 번 반복돼 준비와 접촉을 짝지어요.
  distractorsKo: ['좋은 소독 준비는 좋은 접촉과 빠른 시작을 뜻합니다.', '좋은 소독 준비는 좋은 접촉과 적은 소음을 뜻합니다.']
  blank: burns ← ['burns', 'delays', 'leaks', 'noise']
  decoy: and no leaks

### 13.3 — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's clip the hair and wipe the site so the pad seats well.
  ko: 패드가 잘 안착하도록 체모를 짧게 자르고 부위를 닦읍시다.
  chunks: Let's clip the hair / and wipe the site / so the pad / seats well / .
  goal: 1 · tag: 털·피부 준비 · icon: check
  why: clip과 wipe 두 동작을 and로 이어 순서대로 하자고 하고, so the pad seats well이 둘을 하는 목적이에요.
  distractorsKo: ['패드가 잘 안착하도록 체모를 자를 곳을 정합시다.', '체모를 자르고 부위를 닦을 클리퍼와 거즈를 챙깁시다.']
  blank: wipe ← ['scrub', 'wipe', 'name', 'wrap']
  decoy: and count the site
    decoy@0: and count the site and wipe the site so the pad seats well.
    decoy@1: Let's clip the hair and count the site so the pad seats well.
    decoy@2: Let's clip the hair and wipe the site and count the site seats well.
    decoy@3: Let's clip the hair and wipe the site so the pad and count the site.
검토 B가 본 옛 값:
  en: Let's clip the hair and wipe the site so the pad seats well.
  ko: 패드가 잘 안착하도록 체모를 깎고 부위를 닦읍시다.
  chunks: Let's clip the hair / and wipe the site / so the pad / seats well / .
  goal: 1 · tag: 털·피부 준비 · icon: check
  why: clip과 wipe 두 동작을 and로 이어 순서대로 하자고 하고, so the pad seats well이 둘을 하는 목적이에요.
  distractorsKo: ['패드가 잘 안착하도록 체모를 깎을 곳을 정합시다.', '체모를 깎고 부위를 닦을 클리퍼와 거즈를 챙깁시다.']
  blank: wipe ← ['scrub', 'wipe', 'name', 'wrap']
  decoy: and count the site

### 13.4 — B와 다른 필드: chunks, decoy
지금:
  en: A clean, dry site helps the pad seat evenly.
  ko: 깨끗하고 마른 부위는 패드가 고르게 안착하도록 돕습니다.
  chunks: A clean, dry site / helps / the pad / seat evenly / .
  goal: 2 · tag: 깨끗·건조 · icon: check
  why: A clean, dry site가 주어이고 helps the pad seat evenly가 도움이 되는 결과예요. helps라서 이것이 유일한 조건은 아니에요.
  distractorsKo: ['깨끗하고 마른 부위는 패드가 오래 붙어 있도록 돕습니다.', '깨끗하고 마른 부위는 소음이 덜 나도록 돕습니다.']
  blank: dry ← ['warm', 'soft', 'dry', 'pale']
  decoy: the hand
    decoy@0: the hand helps the pad seat evenly.
    decoy@1: A clean, dry site the hand the pad seat evenly.
    decoy@2: A clean, dry site helps the hand seat evenly.
    decoy@3: A clean, dry site helps the pad the hand.
검토 B가 본 옛 값:
  en: A clean, dry site helps the pad seat evenly.
  ko: 깨끗하고 마른 부위는 패드가 고르게 안착하도록 돕습니다.
  chunks: A clean, dry / site / helps the pad / seat evenly / .
  goal: 2 · tag: 깨끗·건조 · icon: check
  why: A clean, dry site가 주어이고 helps the pad seat evenly가 도움이 되는 결과예요. helps라서 이것이 유일한 조건은 아니에요.
  distractorsKo: ['깨끗하고 마른 부위는 패드가 오래 붙어 있도록 돕습니다.', '깨끗하고 마른 부위는 소음이 덜 나도록 돕습니다.']
  blank: dry ← ['warm', 'soft', 'dry', 'pale']
  decoy: hand

### 13.5 — B와 다른 필드: chunks, decoy, distractorsKo
지금:
  en: Let's check the skin is ready before we apply it.
  ko: 부착하기 전에 피부가 준비됐는지 확인합시다.
  chunks: Let's check / the skin is ready / before / we apply it / .
  goal: 2 · tag: 붙이기 전 확인 · icon: check
  why: before we apply it가 확인을 마쳐야 하는 때를 못 박고, skin is ready는 준비가 끝난 상태를 말해요.
  distractorsKo: ['피부 준비는 붙이기 전에 미리 끝냅니다.', '붙일 쪽 피부에 미리 표시를 해 둡시다.']
  blank: ready ← ['red', 'tight', 'new', 'ready']
  decoy: we clean it
    decoy@0: we clean it the skin is ready before we apply it.
    decoy@1: Let's check we clean it before we apply it.
    decoy@2: Let's check the skin is ready we clean it we apply it.
    decoy@3: Let's check the skin is ready before we clean it.
검토 B가 본 옛 값:
  en: Let's check the skin is ready before we apply it.
  ko: 부착하기 전에 피부가 준비됐는지 확인합시다.
  chunks: Let's check / the skin is ready / before we apply / it / .
  goal: 2 · tag: 붙이기 전 확인 · icon: check
  why: before we apply it가 확인을 마쳐야 하는 때를 못 박고, skin is ready는 준비가 끝난 상태를 말해요.
  distractorsKo: ['피부 준비는 붙이기 전에 미리 끝냅니다.', '준비가 끝난 피부에 한 번에 부착합시다.']
  blank: ready ← ['red', 'tight', 'new', 'ready']
  decoy: before we clean it

### 뉘앙스 13·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-clip
    - w-hair
    - w-wipe
    - w-shave
    cue: '순회간호사 → 순회간호사: 패드를 붙일 자리에 털이 있다. 동료에게 털을 어떻게 처리할지 방법을 제안한다.'
    scale:
    - Should we trim the hair first?
    - Let's clip the hair and wipe the site.
    - Shave it down and we're done with it.
    answerAt: 1
    why: 패드 자리의 털은 밀착을 방해해서 처리하되, 면도날은 피부에 작은 상처를 낼 수 있어 클리퍼로 깎는 것이 일반적인 방법이에요. 방법(clip)과 다음 단계(닦기)까지 짚는 말이 가장 도움이 돼요. 실제 방법은 기관 정책을 따라요.
    example: Let's clip the hair and wipe the site.
    exKo: 털을 깎고 부위를 닦아요.

### 뉘앙스 13·1 context — B와 같음
지금:
    kind: context
    words:
    - w-hair
    - w-clip
    word: hair
    ko: 체모
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: We'll remove hair at the return electrode site so the adhesive achieves full skin contact.
      fix: We'll trim a little hair where the pad goes so it sticks well.
      ok: false
    - who: 순회간호사 → 순회간호사
      icon: me
      en: Let's clip the hair and wipe the site first.
      ok: true
    - who: 수술 기록
      icon: board
      en: Hair clipped at pad site; skin cleaned and dry.
      ok: true
    why: 동료끼리는 정확한 임상어가 빨라요. 환자에게 풀이 없이 하면 무슨 뜻인지 남지 않아요. 환자에게는 무엇을 하고 왜 하는지만 쉬운 말로 전해요.

### 뉘앙스 13·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-clip
    - w-hair
    - w-wipe
    - w-seat
    - w-shave
    who: 순회간호사 → 순회간호사 · 부착면 준비
    icon: me
    before:
    - ''
    - Shave it down with a razor, the closer the better.
    - ''
    options:
    - Shave it down with a razor, the closer the better.
    - Put lotion on first so the pad slides into place.
    - Let's clip the hair and wipe the site so the pad seats well.
    answer: Let's clip the hair and wipe the site so the pad seats well.
    notes:
      Shave it down with a razor, the closer the better.: 면도날은 피부에 작은 상처를 낼 수 있어서 일반적으로 클리퍼로 짧게 자른다.
      Put lotion on first so the pad slides into place.: 로션이나 습기는 패드의 밀착을 방해한다.
      Let's clip the hair and wipe the site so the pad seats well.: 클리퍼로 짧게 자르고 닦아서 패드가 안착하게 하자는 방법이다.
    why: 털은 클리퍼로 짧게 자르고 부위를 닦아 마른 피부에 패드를 붙여요. 면도날로 상처를 내거나 로션을 바르면 접촉이 나빠져요. 방법은 기관 정책을 따라요.
    ko: 털을 짧게 자르고 부위를 닦아서 패드가 잘 붙게 해요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-clip
    - w-hair
    - w-wipe
    - w-seat
    - w-shave
    who: 순회간호사 → 순회간호사 · 부착면 준비
    icon: me
    before:
    - ''
    - Shave it down with a razor, the closer the better.
    - ''
    options:
    - Shave it down with a razor, the closer the better.
    - Put lotion on first so the pad slides into place.
    - Let's clip the hair and wipe the site so the pad seats well.
    answer: Let's clip the hair and wipe the site so the pad seats well.
    notes:
      Shave it down with a razor, the closer the better.: 면도날은 피부에 작은 상처를 낼 수 있어서 일반적으로 클리퍼로 깎는다.
      Put lotion on first so the pad slides into place.: 로션이나 습기는 패드의 밀착을 방해한다.
      Let's clip the hair and wipe the site so the pad seats well.: 클리퍼로 깎고 닦아서 패드가 안착하게 하자는 방법이다.
    why: 털은 클리퍼로 깎고 부위를 닦아 마른 피부에 패드를 붙여요. 면도날로 상처를 내거나 로션을 바르면 접촉이 나빠져요. 방법은 기관 정책을 따라요.
    ko: 털을 깎고 부위를 닦아서 패드가 잘 붙게 해요

### order 13 — B와 다름
지금:
  ko 부착면 피부 준비 4문장 순서 · why 털을 먼저 깎고, 로션과 습기를 닦아 낸 뒤, 피부가 준비됐는지 확인하고, 좋은 준비가 좋은 접촉으로 이어진다고 닫아요.
  - Clip, don't shave, to avoid nicks. | 상처를 피하려면 면도 말고 클리핑하세요 | 털
  - After that, wipe off lotion or moisture. | 그다음 로션이나 습기를 닦아 내세요 | 닦기
  - Check that the skin is clean and dry before we apply the pad. | 패드를 붙이기 전에 피부가 깨끗하고 마른지 확인하세요 | 확인
  - Good prep means good contact and no burns. | 피부 준비를 잘하면 접촉이 좋아지고 화상이 없어요 | 결과
검토 B가 본 옛 order:
  ko 부착면 피부 준비 4문장 순서 · why 털을 먼저 깎고, 로션과 습기를 닦아 낸 뒤, 피부가 준비됐는지 확인하고, 좋은 준비가 좋은 접촉으로 이어진다고 닫아요.
  - Clip, don't shave, to avoid nicks. | 상처를 피하려면 면도 말고 클리핑하세요 | 털
  - After that, wipe off lotion or moisture. | 그다음 로션이나 습기를 닦아 내세요 | 닦기
  - Check that the skin is clean and dry before we apply the pad. | 패드를 붙이기 전에 피부가 깨끗하고 마른지 확인하세요 | 확인
  - Good prep means good contact and no burns. | 좋은 준비는 좋은 접촉과 화상 없음을 뜻해요 | 결과

## 14. 이동 후 접촉 재확인 — seed 바뀜, 전부 실음
- persona: Patrick Owens (순회간호사) · mood neutral · 진행을 서두름 · 진행을 묻는다 · role colleague
- tagline: He's turned and secured — what do you want to do next?
- brief: 환자 이동 후 접지 패드 접촉을 재확인하세요.
- goals: ['체위 변경 후 패드 접촉을 다시 확인한다', '들뜬 경우 눌러 붙이지 않고 교체한다']
- keyPhrases: ['After repositioning, always recheck the pad.', 'Feel for any edge that lifted during the move.', 'If it shifted, we replace it, not press it back.']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 빠짐없이 확인함 · 체크리스트처럼 말한다
  - 옛 tagline: We repositioned him, so let's re-check the pad hasn't shifted or lifted.

### 14.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: After repositioning, always recheck the pad.
  ko: 체위를 바꾼 뒤에는 항상 패드를 다시 확인하세요.
  chunks: After repositioning, / always recheck / the pad / .
  goal: 1 · tag: 체위 후 확인 · icon: redo
  why: After repositioning이 때를 앞에 놓은 부사구이고 always가 예외 없이를 강조해요. re-가 이미 한 번 한 것을 다시라는 뜻이에요.
  distractorsKo: ['체위를 바꿀 때 패드가 눌리지 않게 받쳐 주세요.', '체위를 바꾼 뒤에는 패드가 자주 밀려요.']
  blank: recheck ← ['recheck', 'relabel', 'resize', 'restock']
  decoy: the light
    decoy@0: the light always recheck the pad.
    decoy@1: After repositioning, the light the pad.
    decoy@2: After repositioning, always recheck the light.

### 14.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Feel for any edge that lifted during the move.
  ko: 옮기는 동안 들뜬 가장자리가 없는지 느껴 보세요.
  chunks: Feel / for any edge / that lifted / during the move / .
  goal: 1 · tag: 들뜸 확인 · icon: magnify
  why: Feel for는 손으로 더듬어 찾는 감각 동사이고, that lifted during the move가 어떤 가장자리인지 때와 함께 좁혀요.
  distractorsKo: ['느껴 볼 가장자리 위의 담요를 먼저 걷으세요.', '옮기는 동안 선이 당겨지니 조심하세요.']
  blank: lifted ← ['cooled', 'lifted', 'faded', 'shrank']
  decoy: during the prep
    decoy@0: during the prep for any edge that lifted during the move.
    decoy@1: Feel during the prep that lifted during the move.
    decoy@2: Feel for any edge during the prep during the move.
    decoy@3: Feel for any edge that lifted during the prep.

### 14.2 (keyPhrase) — B와 다른 필드: ko, chunks, distractorsKo
지금:
  en: If it shifted, we replace it, not press it back.
  ko: 밀렸다면 눌러 붙이지 말고 교체하세요.
  chunks: If it shifted, / we replace it, / not / press it back / .
  goal: 2 · tag: 교체 원칙 · icon: redo
  why: If it shifted로 조건을 먼저 말하고, replace it과 not press it back을 나란히 놓아 할 일과 하지 말 일을 대비해요.
  distractorsKo: ['밀렸다면 당기지 말고 교체하세요.', '들뜬 부분은 접착력이 이미 약해요.']
  blank: replace ← ['weigh', 'count', 'replace', 'name']
  decoy: If it's sealed,
    decoy@0: If it's sealed, we replace it, not press it back.
    decoy@1: If it shifted, If it's sealed, not press it back.
    decoy@2: If it shifted, we replace it, If it's sealed, press it back.
    decoy@3: If it shifted, we replace it, not If it's sealed,.
검토 B가 본 옛 값:
  en: If it shifted, we replace it, not press it back.
  ko: 들떴다면 눌러 붙이지 말고 교체하세요.
  chunks: If it shifted, / we replace it, / not press it / back / .
  goal: 2 · tag: 교체 원칙 · icon: redo
  why: If it shifted로 조건을 먼저 말하고, replace it과 not press it back을 나란히 놓아 할 일과 하지 말 일을 대비해요.
  distractorsKo: ['들떴다면 당기지 말고 교체하세요.', '들뜬 부분은 접착력이 이미 약해요.']
  blank: replace ← ['weigh', 'count', 'replace', 'name']
  decoy: If it's sealed,

### 14.3 — B와 다른 필드: 없음
지금:
  en: We repositioned him, so let's recheck the pad hasn't shifted.
  ko: 체위를 바꿨으니 패드가 밀리지 않았는지 다시 확인합시다.
  chunks: We repositioned him, / so let's recheck / the pad / hasn't shifted / .
  goal: 1 · tag: 이동 후 점검 · icon: redo
  why: We repositioned him이 이유가 되는 사실이고 so let's recheck가 그 결과로 할 일이에요. hasn't shifted는 지금까지 이어지는 상태를 확인하는 현재완료예요.
  distractorsKo: ['체위를 바꿨으니 패드가 밀렸는지 볼 조명을 켭시다.', '체위를 바꾼 몸은 전선이 밑에 깔리기 쉽습니다.']
  blank: shifted ← ['dried', 'expired', 'faded', 'shifted']
  decoy: the bed rail
    decoy@0: the bed rail so let's recheck the pad hasn't shifted.
    decoy@1: We repositioned him, the bed rail the pad hasn't shifted.
    decoy@2: We repositioned him, so let's recheck the bed rail hasn't shifted.
    decoy@3: We repositioned him, so let's recheck the pad the bed rail.

### 14.4 — B와 다른 필드: distractorsKo, blank
지금:
  en: Don't press a lifted pad back down, replace it.
  ko: 들뜬 패드를 눌러 붙이지 말고 교체하세요.
  chunks: Don't press / a lifted pad / back down, / replace it / .
  goal: 2 · tag: 눌러 붙임 금지 · icon: cross
  why: 쉼표 뒤 replace it이 하지 말 일을 대신할 올바른 행동이고, press back down은 이미 들뜬 패드를 다시 눌러 붙이는 동작이에요.
  distractorsKo: ['패드 접착면에는 젤이 발라져 있습니다.', '들뜬 패드를 떼고 살갗 상태를 보세요.']
  blank: lifted ← ['lifted', 'square', 'dark', 'plastic']
  decoy: the drape
    decoy@0: the drape a lifted pad back down, replace it.
    decoy@1: Don't press the drape back down, replace it.
    decoy@2: Don't press a lifted pad the drape replace it.
    decoy@3: Don't press a lifted pad back down, the drape.
검토 B가 본 옛 값:
  en: Don't press a lifted pad back down, replace it.
  ko: 들뜬 패드를 눌러 붙이지 말고 교체하세요.
  chunks: Don't press / a lifted pad / back down, / replace it / .
  goal: 2 · tag: 눌러 붙임 금지 · icon: cross
  why: 쉼표 뒤 replace it이 하지 말 일을 대신할 올바른 행동이고, press back down은 이미 들뜬 패드를 다시 눌러 붙이는 동작이에요.
  distractorsKo: ['새로 붙인 패드는 가장자리까지 쓸어 주세요.', '들뜬 패드를 떼고 살갗 상태를 보세요.']
  blank: lifted ← ['lifted', 'heavy', 'dark', 'round']
  decoy: the drape

### 14.5 — B와 다른 필드: distractorsKo
지금:
  en: Let's recheck contact after every move.
  ko: 옮길 때마다 접촉을 다시 확인합시다.
  chunks: Let's recheck / contact / after every move / .
  goal: 1 · tag: 매번 재확인 · icon: redo
  why: after every move가 기준 시점을 매번으로 정해요. recheck의 re-가 이미 한 번 본 것을 또 본다는 뜻이에요.
  distractorsKo: ['다시 확인할 자리 가까이로 조명을 옮깁시다.', '옮기고 나면 접촉이 달라집니다.']
  blank: after ← ['despite', 'after', 'beneath', 'beyond']
  decoy: the count
    decoy@0: the count contact after every move.
    decoy@1: Let's recheck the count after every move.
    decoy@2: Let's recheck contact the count.
검토 B가 본 옛 값:
  en: Let's recheck contact after every move.
  ko: 옮길 때마다 접촉을 다시 확인합시다.
  chunks: Let's recheck / contact / after every move / .
  goal: 1 · tag: 매번 재확인 · icon: redo
  why: after every move가 기준 시점을 매번으로 정해요. recheck의 re-가 이미 한 번 본 것을 또 본다는 뜻이에요.
  distractorsKo: ['옮길 때마다 다시 확인한 시각을 적읍시다.', '옮기고 나면 접촉이 달라집니다.']
  blank: after ← ['despite', 'after', 'beneath', 'beyond']
  decoy: the count

### 뉘앙스 14·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-reposition
    - w-recheck
    - w-pad
    - w-move
    cue: '순회간호사 → 순회간호사: 체위를 바꾼 직후라 팀이 바로 다음 단계로 넘어가려 한다. 패드가 밀렸을 수 있으니 넘어가기 전에 다시 확인하자고 분명히 말한다.'
    scale:
    - Did the pad stay put after that move?
    - Maybe recheck the pad if there's time?
    - Hold on, recheck the pad before we go on.
    answerAt: 2
    why: 체위를 바꾸면 패드가 밀리거나 들뜰 수 있어요. 팀이 이미 다음으로 넘어가려 할 때는 궁금해하는 말보다 '넘어가기 전에 확인하자'가 분명해요. 확인을 일의 순서 안에 넣어 말하는 거예요.
    example: Hold on, recheck the pad before we go on.
    exKo: 잠깐만요, 넘어가기 전에 패드를 다시 확인해요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-reposition
    - w-recheck
    - w-pad
    - w-move
    cue: '순회간호사 → 순회간호사: 체위를 바꾼 직후라 팀이 바로 다음 단계로 넘어가려 한다. 패드가 밀렸을 수 있으니 넘어가기 전에 다시 확인하자고 분명히 말한다.'
    scale:
    - Did the pad stay put after that move?
    - Let's recheck the pad after that move.
    - Hold on, recheck the pad before we go on.
    answerAt: 2
    why: 체위를 바꾸면 패드가 밀리거나 들뜰 수 있어요. 팀이 이미 다음으로 넘어가려 할 때는 궁금해하는 말보다 '넘어가기 전에 확인하자'가 분명해요. 확인을 일의 순서 안에 넣어 말하는 거예요.
    example: Hold on, recheck the pad before we go on.
    exKo: 잠깐만요, 넘어가기 전에 패드를 다시 확인해요.

### 뉘앙스 14·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pad
    - w-recheck
    word: pad
    ko: 패드
    scenes:
    - who: 순회간호사 → 순회간호사
      icon: me
      en: Let's recheck the pad after we reposition him.
      ok: true
    - who: 수술 중 집도의에게
      icon: me
      en: Excuse me, in light of the recent repositioning, might it be worthwhile to consider whether the pad has possibly shifted?
      fix: We moved him. I'm rechecking the pad before you continue.
      ok: false
    - who: 수술 기록
      icon: board
      en: Return pad rechecked after repositioning; contact intact.
      ok: true
    why: 집도의에게 지금 필요한 것은 무엇을 하고 있는지와 계속해도 되는지예요. 돌려서 길게 말하면 집도의가 어떻게 해야 할지 알기 어려워요.

### 뉘앙스 14·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-shift
    - w-lift
    - w-press
    - w-replace
    - w-pad
    who: 순회간호사 → 순회간호사 · 체위 변경 뒤
    icon: me
    before:
    - ''
    - If it lifted, just press it back down and keep going.
    - ''
    options:
    - If it lifted, let's replace it, not press it back.
    - If it lifted, just press it back down and keep going.
    - The pad was fine before, so it can't have shifted.
    answer: If it lifted, let's replace it, not press it back.
    notes:
      If it lifted, let's replace it, not press it back.: 들뜬 패드는 접착력이 약해져서 교체하는 것이 맞다.
      If it lifted, just press it back down and keep going.: 한 번 들뜬 패드를 눌러 붙이면 접착이 약해 다시 들뜨기 쉽다.
      The pad was fine before, so it can't have shifted.: 이전에 괜찮았다는 것은 지금의 접촉을 보장하지 않는다.
    why: 체위를 바꾼 뒤에는 이전 상태가 아니라 지금의 접촉을 확인해요. 들떴다면 눌러 붙이지 말고 교체해요. 교체 방법은 제조사 설명과 기관 지침을 따라요.
    ko: 들떴다면 눌러 붙이지 말고 교체해요

### order 14 — B와 다름
지금:
  ko 이동 후 접촉 재확인 4문장 순서 · why 체위를 바꿨으니 다시 확인하자고 하고, 들뜬 가장자리를 손으로 찾고, 들떴으면 교체하고, 옮길 때마다 되풀이하자고 닫아요.
  - Now that he's turned, let's recheck the pad hasn't shifted. | 돌려 눕혔으니 패드가 밀리지 않았는지 다시 확인합시다 | 재확인
  - Feel for any edge that lifted during the move. | 옮기는 동안 들뜬 가장자리가 없는지 느껴 보세요 | 촉감
  - If you find one, we replace the pad, not press it back. | 그런 곳이 있으면 패드를 눌러 붙이지 말고 교체하세요 | 교체
  - Let's recheck contact again after every move. | 옮길 때마다 접촉을 또 확인합시다 | 반복
검토 B가 본 옛 order:
  ko 이동 후 접촉 재확인 4문장 순서 · why 체위를 바꿨으니 다시 확인하자고 하고, 들뜬 가장자리를 손으로 찾고, 들떴으면 교체하고, 옮길 때마다 되풀이하자고 닫아요.
  - We repositioned him, so let's recheck the pad hasn't shifted. | 체위를 바꿨으니 패드가 밀리지 않았는지 다시 확인합시다 | 재확인
  - Feel for any edge that lifted during the move. | 옮기는 동안 들뜬 가장자리가 없는지 느껴 보세요 | 촉감
  - If you find one, we replace the pad, not press it back. | 그런 곳이 있으면 패드를 눌러 붙이지 말고 교체하세요 | 교체
  - Let's recheck contact again after every move. | 옮길 때마다 접촉을 또 확인합시다 | 반복

## 15. 접지 부위 화상 발견 — seed 바뀜, 전부 실음
- persona: Karen Wells (선임 순회간호사) · mood worried · 책임감 강함 · 확인을 부탁한다 · role colleague
- tagline: I pulled the old pad off so we can put a new one on — can you take a look?
- brief: 접지 부위 화상을 발견하면 즉시 대응하세요.
- goals: ['화상을 확인하고 소작을 중단한다', '상처 처치를 요청하고 사건을 보고한다']
- keyPhrases: ['I see a burn where the pad was seated.', 'Stop cautery and notify the surgeon and anesthesia.', 'We need photos, wound care, and an incident report.']
- 바뀐 seed 필드: persona.speakingStyle, tagline, goals
  - 옛 persona: 선임 순회간호사 · worried · 책임감 강함 · 상황을 명확히 보고한다
  - 옛 tagline: There's a burn under the grounding pad, stop and let's get this documented.
  - 옛 goals: ['화상을 확인하고 소작을 중단한다', '상처를 관리하고 사건을 보고한다']

### 15.0 (keyPhrase) — B와 다른 필드: blank
지금:
  en: I see a burn where the pad was seated.
  ko: 패드가 있던 자리에 화상이 보입니다.
  chunks: I see / a burn / where the pad / was seated / .
  goal: 1 · tag: 화상 발견 · icon: siren
  why: I see a burn에서 see가 눈으로 확인한 사실을 말하고, where the pad was seated가 어디인지 장소를 붙여요. 보이는 대로 사실만 말하는 보고예요.
  distractorsKo: ['패드 가장자리에 화상이 보입니다.', '패드가 있던 자리에 물집이 보입니다.']
  blank: burn ← ['wire', 'gel', 'burn', 'tab']
  decoy: where the pad was torn
    decoy@0: where the pad was torn a burn where the pad was seated.
    decoy@1: I see where the pad was torn where the pad was seated.
    decoy@2: I see a burn where the pad was torn was seated.
    decoy@3: I see a burn where the pad where the pad was torn.
검토 B가 본 옛 값:
  en: I see a burn where the pad was seated.
  ko: 패드가 있던 자리에 화상이 보입니다.
  chunks: I see / a burn / where the pad / was seated / .
  goal: 1 · tag: 화상 발견 · icon: siren
  why: I see a burn에서 see가 눈으로 확인한 사실을 말하고, where the pad was seated가 어디인지 장소를 붙여요. 보이는 대로 사실만 말하는 보고예요.
  distractorsKo: ['패드 가장자리에 화상이 보입니다.', '패드가 있던 자리에 물집이 보입니다.']
  blank: burn ← ['logo', 'spoon', 'burn', 'ticket']
  decoy: where the pad was torn

### 15.1 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Stop cautery and notify the surgeon and anesthesia.
  ko: 소작을 멈추고 집도의와 마취과에 알리세요.
  chunks: Stop cautery / and notify / the surgeon / and anesthesia / .
  goal: 1 · tag: 멈추고 알리기 · icon: siren
  why: Stop과 notify 두 동사를 and로 이어, 먼저 멈추고 바로 알리는 순서를 한 문장에 담아요. 알릴 대상은 둘이라 and로 나란히 말해요.
  distractorsKo: ['화상은 붙였던 곳에서 가장 잘 생깁니다.', '멈추고 알렸으면 쓰던 기기는 따로 빼 놓으세요.']
  blank: Stop ← ['Wrap', 'Fold', 'Sort', 'Stop']
  decoy: the whole team
    decoy@0: the whole team and notify the surgeon and anesthesia.
    decoy@1: Stop cautery the whole team the surgeon and anesthesia.
    decoy@2: Stop cautery and notify the whole team and anesthesia.
    decoy@3: Stop cautery and notify the surgeon the whole team.
검토 B가 본 옛 값:
  en: Stop cautery and notify the surgeon and anesthesia.
  ko: 소작을 멈추고 집도의와 마취과에 알리세요.
  chunks: Stop cautery / and notify / the surgeon / and anesthesia / .
  goal: 1 · tag: 멈추고 알리기 · icon: siren
  why: Stop과 notify 두 동사를 and로 이어, 먼저 멈추고 바로 알리는 순서를 한 문장에 담아요. 알릴 대상은 둘이라 and로 나란히 말해요.
  distractorsKo: ['화상은 붙였던 곳에서 가장 잘 생깁니다.', '멈추고 알렸으면 쓰던 기기는 따로 빼 놓으세요.']
  blank: Stop ← ['Greet', 'Weigh', 'Name', 'Stop']
  decoy: the whole team

### 15.2 (keyPhrase) — B와 다른 필드: chunks, decoy, blank
지금:
  en: We need photos, wound care, and an incident report.
  ko: 사진, 상처 관리, 사건 보고서가 필요합니다.
  chunks: We need / photos, / wound care, / and an incident report / .
  goal: 2 · tag: 사후 필요 · icon: pencil
  why: We need 뒤에 세 가지를 나열해 곧 필요한 일을 한꺼번에 알려요. 처치는 의사의 판단을 따르고 사진·기록은 기관 절차를 따라요.
  distractorsKo: ['화상 사진은 기관 절차에 따라 찍습니다.', '사건 보고서에 적은 장비는 점검을 받습니다.']
  blank: photos ← ['photos', 'pagers', 'bands', 'badges']
  decoy: and an incident invoice
    decoy@0: and an incident invoice photos, wound care, and an incident report.
    decoy@1: We need and an incident invoice wound care, and an incident report.
    decoy@2: We need photos, and an incident invoice and an incident report.
    decoy@3: We need photos, wound care, and an incident invoice.
검토 B가 본 옛 값:
  en: We need photos, wound care, and an incident report.
  ko: 사진, 상처 관리, 사건 보고서가 필요합니다.
  chunks: We need photos, / wound care, / and an incident / report / .
  goal: 2 · tag: 사후 필요 · icon: pencil
  why: We need 뒤에 세 가지를 나열해 곧 필요한 일을 한꺼번에 알려요. 처치는 의사의 판단을 따르고 사진·기록은 기관 절차를 따라요.
  distractorsKo: ['화상 사진은 기관 절차에 따라 찍습니다.', '사건 보고서에 적은 장비는 점검을 받습니다.']
  blank: photos ← ['photos', 'pagers', 'stamps', 'badges']
  decoy: invoice

### 15.3 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: There's a burn at the pad site, let's stop right now.
  ko: 패드 자리에 화상이 있으니 지금 바로 멈춥시다.
  chunks: There's a burn / at the pad site, / let's stop / right now / .
  goal: 1 · tag: 즉시 중단 · icon: siren
  why: There's a burn at the pad site로 패드를 뗀 자리에서 본 사실을 먼저 말하고 let's stop right now로 곧바로 멈추자고 해요. right now가 지연 없이 바로라는 뜻이에요.
  distractorsKo: ['패드 자리에 화상이 넓으니 지금 바로 멈춥시다.', '전기 화상은 겉보다 속이 깊을 수 있습니다.']
  blank: burn ← ['leak', 'burn', 'spill', 'tear']
  decoy: at the drape edge,
    decoy@0: at the drape edge, at the pad site, let's stop right now.
    decoy@1: There's a burn at the drape edge, let's stop right now.
    decoy@2: There's a burn at the pad site, at the drape edge, right now.
    decoy@3: There's a burn at the pad site, let's stop at the drape edge,.
검토 B가 본 옛 값:
  en: There's a burn under the grounding pad, let's stop right now.
  ko: 접지 패드 아래 화상이 있으니 지금 바로 멈춥시다.
  chunks: There's a burn / under the grounding pad, / let's stop / right now / .
  goal: 1 · tag: 즉시 중단 · icon: siren
  why: There's a burn으로 지금 보이는 사실을 먼저 말하고 let's stop right now로 곧바로 멈추자고 해요. right now가 지연 없이 바로라는 뜻이에요.
  distractorsKo: ['접지 패드 위 화상이 있으니 지금 바로 멈춥시다.', '접지 패드 아래 화상이 넓으니 지금 바로 멈춥시다.']
  blank: burn ← ['leak', 'burn', 'spill', 'tear']
  decoy: on the drape,

### 15.4 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: Let's document this and ask the surgeon about wound care.
  ko: 이걸 기록하고 상처 처치는 집도의에게 물어봅시다.
  chunks: Let's document this / and ask / the surgeon / about wound care / .
  goal: 2 · tag: 기록·처치 · icon: pencil
  why: document this는 방금 발견한 일을 글로 남기자는 말이고, ask the surgeon about wound care가 처치는 집도의에게 물어서 정하자는 말이에요. 처치 내용은 의사의 판단을 따라요.
  distractorsKo: ['이걸 기록하고 상처 사진은 집도의에게 물어봅시다.', '이걸 기록하고 상처 처치 물품은 집도의에게 물어봅시다.']
  blank: document ← ['label', 'repeat', 'document', 'rehearse']
  decoy: about the table
    decoy@0: about the table and ask the surgeon about wound care.
    decoy@1: Let's document this about the table the surgeon about wound care.
    decoy@2: Let's document this and ask about the table about wound care.
    decoy@3: Let's document this and ask the surgeon about the table.
검토 B가 본 옛 값:
  en: Let's document this and start wound care.
  ko: 이걸 기록하고 상처 관리를 시작합시다.
  chunks: Let's document this / and start / wound care / .
  goal: 2 · tag: 기록·처치 · icon: pencil
  why: document this는 방금 발견한 일을 글로 남기자는 말이고, start wound care가 이어서 처치를 시작하자는 말이에요. 처치 내용은 의사의 판단을 따라요.
  distractorsKo: ['기록한 화상 부위는 계속 지켜봅시다.', '화상 상처 관리는 의사의 지시를 따릅니다.']
  blank: document ← ['label', 'repeat', 'document', 'rehearse']
  decoy: and finish

### 15.5 — B와 다른 필드: 없음
지금:
  en: I'll file the incident report and notify the team.
  ko: 사건 보고서를 제출하고 팀에 알릴게요.
  chunks: I'll file / the incident report / and notify / the team / .
  goal: 2 · tag: 보고 약속 · icon: pencil
  why: I'll file ... and notify ...는 내가 하겠다는 약속이고, 보고서 제출과 팀 알림을 and로 이어요. 사건 보고서는 기관 절차에 따라 내는 문서예요.
  distractorsKo: ['제출한 보고서는 팀과 함께 되짚을게요.', '사건 보고서는 기관 절차에 따라 제출합니다.']
  blank: file ← ['sign', 'print', 'read', 'file']
  decoy: the lamp
    decoy@0: the lamp the incident report and notify the team.
    decoy@1: I'll file the lamp and notify the team.
    decoy@2: I'll file the incident report the lamp the team.
    decoy@3: I'll file the incident report and notify the lamp.

### 뉘앙스 15·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-burn
    - w-pad
    - w-seat
    - w-stop
    - w-cautery
    cue: '순회간호사 → 선임 순회간호사: 패드를 뗐더니 그 자리에 화상이 보인다. 침착하지만 사실과 함께 소작을 멈추자는 제안까지 선임에게 전한다.'
    scale:
    - Hm, the skin there looks a bit off.
    - A burn at the pad site, let's hold cautery.
    - Burn! Everyone stop, call for help now!
    answerAt: 1
    why: 화상을 발견하면 본 것을 사실대로 말하고, 소작을 멈추자는 제안까지 하는 것이 필요해요. 흐리게 말하면 무엇을 봤는지와 멈추는 행동이 빠지고, 모두 멈추고 도움을 부르라고 소리치면 상황 판단이 앞서 팀이 혼란스러워요. 이후 처치와 협진은 의사가 정하고, 간호사는 알리고 기록해요.
    example: A burn at the pad site, let's hold cautery.
    exKo: 패드 자리에 화상이 있어요, 소작을 멈춰요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-burn
    - w-pad
    - w-seat
    - w-stop
    - w-cautery
    cue: '순회간호사 → 선임 순회간호사: 패드를 뗐더니 그 자리에 화상이 보인다. 침착하지만 사실과 함께 소작을 멈추자는 제안까지 선임에게 전한다.'
    scale:
    - I see a burn where the pad was.
    - A burn at the pad site, let's hold cautery.
    - Burn! Everyone stop, call for help now!
    answerAt: 1
    why: 화상을 발견하면 본 것을 사실대로 말하고, 소작을 멈추자는 제안까지 하는 것이 필요해요. 사실만 말하면 멈추는 행동이 빠지고, 모두 멈추고 도움을 부르라고 소리치면 상황 판단이 앞서 팀이 혼란스러워요. 이후 처치와 협진은 의사가 정하고, 간호사는 알리고 기록해요.
    example: A burn at the pad site, let's hold cautery.
    exKo: 패드 자리에 화상이 있어요, 소작을 멈춰요.

### 뉘앙스 15·1 context — B와 같음
지금:
    kind: context
    words:
    - w-burn
    - w-pad
    word: burn
    ko: 화상
    scenes:
    - who: 순회간호사 → 선임 순회간호사
      icon: me
      en: There's a burn where the pad was; let's hold cautery.
      ok: true
    - who: 수술 기록
      icon: board
      en: Burn noted at return pad site; surgeon and anesthesia notified.
      ok: true
    - who: 수술 중 집도의에게
      icon: me
      en: I regret to report that there may be what looks like a burn, possibly from the pad, though I'm not certain.
      fix: Burn at the pad site. Please hold cautery.
      ok: false
    why: 집도의에게는 무엇을 봤고 무엇을 해야 하는지를 짧게 말해요. 완곡하게 길게 말하면 소작이 계속돼 상처가 커질 수 있어요.

### 뉘앙스 15·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-stop
    - w-cautery
    - w-notify
    - w-surgeon
    - w-anesthesia
    who: 순회간호사 → 선임 순회간호사 · 화상 발견
    icon: me
    before:
    - ''
    - It's probably just redness; let's keep going and watch it.
    - ''
    options:
    - It's probably just redness; let's keep going and watch it.
    - Let's stop cautery and let the surgeon and anesthesia know.
    - I'll start treating the burn myself and tell them later.
    answer: Let's stop cautery and let the surgeon and anesthesia know.
    notes:
      It's probably just redness; let's keep going and watch it.: 화상일 수 있는 것을 짐작으로 넘기고 소작을 계속하면 손상이 커질 수 있다.
      Let's stop cautery and let the surgeon and anesthesia know.: 소작을 멈추고 의사들에게 알리자는 말이라 수술팀 누구나 할 수 있는 조치다.
      I'll start treating the burn myself and tell them later.: 화상 처치는 의사가 정하는 일이라 간호사가 먼저 시작하고 나중에 알리는 것은 맞지 않다.
    why: 화상이 의심되면 소작을 멈추고 집도의와 마취과에 알려요. 짐작으로 넘기거나 혼자 처치하고 나중에 알리는 것은 맞지 않아요. 처치와 협진은 의사가 정하고, 간호사는 기록과 보고를 해요.
    ko: 소작을 멈추고 집도의와 마취과에 알려요

### order 15 — B와 다름
지금:
  ko 접지 부위 화상 대응 4문장 순서 · why 화상을 보면 먼저 소작을 멈추고, 바로 집도의와 마취과에 알린 뒤, 기록하고 상처 처치는 집도의에게 묻고, 마지막에 사건 보고를 해요.
  - There's a burn at the pad site, let's stop right now. | 패드 자리에 화상이 있으니 지금 바로 멈춥시다 | 중단
  - Notify the surgeon and anesthesia. | 집도의와 마취과에 알리세요 | 알림
  - Let's document this and ask the surgeon about wound care. | 이걸 기록하고 상처 처치는 집도의에게 물어봅시다 | 기록
  - After all of that, I'll file the incident report. | 그 모든 걸 마치면 사건 보고서를 제출할게요 | 보고
검토 B가 본 옛 order:
  ko 접지 부위 화상 대응 4문장 순서 · why 화상을 보면 먼저 소작을 멈추고, 바로 집도의와 마취과에 알린 뒤, 기록하고 처치를 시작하고, 마지막에 사건 보고를 해요.
  - There's a burn under the grounding pad, let's stop right now. | 접지 패드 아래 화상이 있으니 지금 바로 멈춥시다 | 중단
  - Notify the surgeon and anesthesia. | 집도의와 마취과에 알리세요 | 알림
  - Let's document this and start wound care. | 이걸 기록하고 상처 관리를 시작합시다 | 기록
  - After all of that, I'll file the incident report. | 그 모든 걸 마치면 사건 보고서를 제출할게요 | 보고

## 16. 심박동기 소작 간섭 — seed 바뀜, 전부 실음
- persona: James Porter (마취과 의사) · mood neutral · 신중하고 결단력 있음 · 지시를 명확히 한다 · role colleague
- tagline: Induction went smoothly — anything you need before they start?
- brief: pacemaker 환자에서 소작 간섭 위기에 대응하세요.
- goals: ['소작이 심박동기에 미치는 간섭을 인지한다', '모드 전환과 대비책을 팀과 조율한다']
- keyPhrases: ['Monopolar EMI can disrupt his pacemaker.', 'Can we switch to bipolar or use short bursts?', 'Anesthesia, do we need the magnet ready?']
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 마취과 의사 · neutral · 신중하고 결단력 있음 · 지시를 명확히 한다
  - 옛 tagline: He has a pacemaker, so monopolar could interfere, let's alert anesthesia now.
  - 옛 keyPhrases: ['Monopolar EMI can disrupt his pacemaker.', 'Switch to bipolar or use short bursts.', 'Anesthesia, do we need the magnet ready?']

### 16.0 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Monopolar EMI can disrupt his pacemaker.
  ko: 단극에서 나오는 전자기 간섭이 심박동기를 방해할 수 있습니다.
  chunks: Monopolar EMI / can disrupt / his pacemaker / .
  goal: 1 · tag: 간섭 위험 · icon: siren
  why: Monopolar EMI can disrupt ...는 위험 원인과 대상을 한 문장에 담고 can이 가능성을 말해요. EMI는 전자기 간섭의 약어예요.
  distractorsKo: ['단극에서 나오는 전자기 간섭이 심박수를 바꿀 수 있습니다.', '단극에서 나오는 전자기 간섭이 모니터 신호를 흐릴 수 있습니다.']
  blank: disrupt ← ['disrupt', 'charge', 'replace', 'update']
  decoy: his monitor
    decoy@0: his monitor can disrupt his pacemaker.
    decoy@1: Monopolar EMI his monitor his pacemaker.
    decoy@2: Monopolar EMI can disrupt his monitor.
검토 B가 본 옛 값:
  en: Monopolar EMI can disrupt his pacemaker.
  ko: 단극에서 나오는 전자기 간섭이 심박동기를 방해할 수 있습니다.
  chunks: Monopolar EMI / can disrupt / his pacemaker / .
  goal: 1 · tag: 간섭 위험 · icon: siren
  why: Monopolar EMI can disrupt ...는 위험 원인과 대상을 한 문장에 담고 can이 가능성을 말해요. EMI는 전자기 간섭의 약어예요.
  distractorsKo: ['단극에서 나오는 전자기 간섭이 심박수를 바꿀 수 있습니다.', '단극에서 나오는 전자기 간섭이 모니터 신호를 흐릴 수 있습니다.']
  blank: disrupt ← ['disrupt', 'charge', 'replace', 'polish']
  decoy: his monitor

### 16.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo
지금:
  en: Can we switch to bipolar or use short bursts?
  ko: 양극으로 바꾸거나 짧게 끊어 쓸 수 있을까요?
  chunks: Can we switch / to bipolar / or use / short bursts / ?
  goal: 2 · tag: 양극 전환 묻기 · icon: speech
  why: Can we …?로 양극 전환이나 짧게 끊어 쓰기를 정하지 않고 제안하며 물어요. 모드와 출력은 집도의와 장치 담당 팀이 정해요.
  distractorsKo: ['양극으로 바꾸거나 출력을 낮춰 쓸 수 있을까요?', '양극은 전류가 집게 끝 사이를 흘러요.']
  blank: bipolar ← ['manual', 'bipolar', 'backup', 'battery']
  decoy: to standby
    decoy@0: to standby to bipolar or use short bursts?
    decoy@1: Can we switch to standby or use short bursts?
    decoy@2: Can we switch to bipolar to standby short bursts?
    decoy@3: Can we switch to bipolar or use to standby?
검토 B가 본 옛 값:
  en: Switch to bipolar or use short bursts.
  ko: 양극으로 바꾸거나 짧게 끊어 쏘세요.
  chunks: Switch to bipolar / or use / short bursts / .
  goal: 2 · tag: 양극 전환 · icon: gear
  why: Switch to A or B는 대안을 or로 이어 두 선택지를 한 번에 줘요. 모드와 출력은 집도의와 장치 담당 팀이 정해요.
  distractorsKo: ['양극으로 바꿔도 리듬은 계속 지켜보세요.', '양극 집게는 전용 소켓에 꽂아요.']
  blank: bipolar ← ['manual', 'bipolar', 'backup', 'battery']
  decoy: the lamp

### 16.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Anesthesia, do we need the magnet ready?
  ko: 마취과, 자석을 준비해 둘 필요가 있을까요?
  chunks: Anesthesia, / do we need / the magnet / ready / ?
  goal: 2 · tag: 자석 질문 · icon: speech
  why: Anesthesia,로 부르는 말을 앞에 두어 누구에게 묻는지 밝혀요. do we need ...?는 필요 여부를 같이 따져 보자는 열린 질문이에요.
  distractorsKo: ['마취과, 자석을 준비할지 알려 주시겠어요?', '마취과, 자석이 필요한지 판단해 주시겠어요?']
  blank: magnet ← ['charger', 'camera', 'magnet', 'remote']
  decoy: the cart
    decoy@0: the cart do we need the magnet ready?
    decoy@1: Anesthesia, the cart the magnet ready?
    decoy@2: Anesthesia, do we need the cart ready?
    decoy@3: Anesthesia, do we need the magnet the cart?

### 16.3 — B와 다른 필드: 없음
지금:
  en: He has a pacemaker, so monopolar could interfere.
  ko: 심박동기가 있으니 단극이 간섭할 수 있습니다.
  chunks: He has a pacemaker, / so monopolar / could interfere / .
  goal: 1 · tag: 단극 주의 · icon: siren
  why: He has a pacemaker가 이유이고 so monopolar could interfere가 그 결과로 걱정되는 일이에요. could는 확실하지 않지만 일어날 수 있다는 뜻이에요.
  distractorsKo: ['심박동기 의존 환자라 단극이 간섭할 수 있습니다.', '심박동기가 있으니 맥박을 계속 지켜봅니다.']
  blank: interfere ← ['overheat', 'beep', 'stall', 'interfere']
  decoy: could beep
    decoy@0: could beep so monopolar could interfere.
    decoy@1: He has a pacemaker, could beep could interfere.
    decoy@2: He has a pacemaker, so monopolar could beep.

### 16.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo, blank
지금:
  en: Let's alert the surgeon now, before we start.
  ko: 시작 전에 지금 집도의에게 알립시다.
  chunks: Let's alert / the surgeon / now, / before we start / .
  goal: 2 · tag: 먼저 알리기 · icon: bell
  why: Let's alert는 같이 알리자는 제안이고, the surgeon이 알릴 대상이에요. now와 before we start가 지금 바로·시작 전이라는 두 시점을 겹쳐 말해요.
  distractorsKo: ['알린 내용은 차트에 함께 적읍시다.', '단극은 시작하자마자 간섭할 수 있습니다.']
  blank: start ← ['start', 'spark', 'hum', 'glow']
  decoy: quietly,
    decoy@0: quietly, the surgeon now, before we start.
    decoy@1: Let's alert quietly, now, before we start.
    decoy@2: Let's alert the surgeon quietly, before we start.
    decoy@3: Let's alert the surgeon now, quietly,.
검토 B가 본 옛 값:
  en: Let's alert anesthesia now, before we start.
  ko: 시작 전에 지금 마취과에 알립시다.
  chunks: Let's alert anesthesia / now, / before we start / .
  goal: 2 · tag: 먼저 알리기 · icon: bell
  why: Let's alert는 같이 알리자는 제안이고, now와 before we start가 지금 바로·시작 전이라는 두 시점을 겹쳐 말해요.
  distractorsKo: ['알린 내용은 차트에 함께 적읍시다.', '알렸으면 시작 전에 집도의와 상의합시다.']
  blank: start ← ['start', 'print', 'dim', 'spell']
  decoy: quietly,

### 16.5 — B와 다른 필드: 없음
지금:
  en: Interference from monopolar can disrupt the rhythm.
  ko: 단극에서 오는 간섭은 심장 리듬을 방해할 수 있습니다.
  chunks: Interference from monopolar / can disrupt / the rhythm / .
  goal: 1 · tag: 리듬 방해 · icon: siren
  why: Interference from monopolar가 주어이고 can disrupt the rhythm이 그 결과예요. 앞 문장의 EMI를 간섭이라는 낱말로 다시 말해요.
  distractorsKo: ['단극에서 오는 간섭은 심박수를 흔들 수 있습니다.', '단극에서 오는 간섭은 맥박 신호를 흐릴 수 있습니다.']
  blank: rhythm ← ['screen', 'rhythm', 'alarm', 'battery']
  decoy: the display
    decoy@0: the display can disrupt the rhythm.
    decoy@1: Interference from monopolar the display the rhythm.
    decoy@2: Interference from monopolar can disrupt the display.

### 뉘앙스 16·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-pacemaker
    - w-monopolar
    cue: '순회간호사 → 마취과 의사: 심박동기가 있는 환자에게 단극 소작을 쓸 예정이다. 장치를 어떻게 다룰지는 마취과가 정하므로, 사실을 알려 그 판단을 청한다.'
    scale:
    - He has a pacemaker.
    - He has a pacemaker, and monopolar is planned.
    - He has a pacemaker, monopolar is planned, and I'm worried.
    answerAt: 1
    why: 심박동기 환자의 장치 관리(자석, 재프로그래밍)는 마취과와 장치 담당 팀이 정해요. 간호사는 단극을 쓸 예정이라는 정보까지 정확히 알려서 판단할 재료를 줘요. 사실만 말하면 단극 사용 계획이 빠지고, 걱정을 덧붙이는 말은 필요한 정보가 아니에요.
    example: He has a pacemaker, and monopolar is planned.
    exKo: 심박동기가 있고, 단극을 쓸 예정입니다.

### 뉘앙스 16·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pacemaker
    - w-monopolar
    word: pacemaker
    ko: 심박동기
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: Your pacemaker may undergo electromagnetic interference and oversensing from the monopolar cautery.
      fix: Your heart device can be affected by the electricity we use, so the anesthesia team will plan for it.
      ok: false
    - who: 순회간호사 → 마취과 의사
      icon: me
      en: He has a pacemaker, and we plan monopolar cautery.
      ok: true
    - who: 수술 기록
      icon: board
      en: Pacemaker noted; anesthesia aware before start.
      ok: true
    why: 의료진끼리는 정확한 임상어가 빨라요. 환자에게 풀이 없이 하면 무슨 뜻인지 알 수 없고 겁이 나요. 환자에게는 무엇이 영향을 받고 누가 준비하는지를 쉬운 말로 전해요.

### 뉘앙스 16·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-pacemaker
    - w-monopolar
    who: 순회간호사 → 마취과 의사 · 심박동기
    icon: me
    before:
    - ''
    - I'll put the magnet on his chest to stop any problems.
    - ''
    options:
    - I'll put the magnet on his chest to stop any problems.
    - The pacemaker will be fine, so no plan is needed.
    - He has a pacemaker. How would you like to handle the cautery?
    answer: He has a pacemaker. How would you like to handle the cautery?
    notes:
      I'll put the magnet on his chest to stop any problems.: 자석 사용은 마취과와 장치 팀이 정하는 일이라 간호사가 혼자 하면 안 된다.
      The pacemaker will be fine, so no plan is needed.: 괜찮을 것이라는 장담이고, 계획을 세울 기회를 없앤다.
      He has a pacemaker. How would you like to handle the cautery?: 장치 관리는 마취과의 판단이라 사실을 알리고 방법을 묻는다.
    why: 심박동기와 단극 소작의 관계는 마취과와 장치 담당 팀이 판단해요. 간호사는 환자에게 장치가 있다는 사실과 소작 계획을 알리고 방법을 물어요. 혼자 자석을 쓰거나 괜찮다고 장담하는 것은 맞지 않아요.
    ko: 심박동기가 있어요. 소작은 어떻게 할까요?

### order 16 — B와 다름
지금:
  ko 심박동기 소작 간섭 4문장 순서 · why 심박동기가 있어 단극이 간섭할 수 있다고 말하고, 시작 전에 지금 집도의에게 알리고, 마취과 의사에게 자석이 필요한지 묻고, 어느 쪽이든 양극으로 바꾸거나 짧게 끊어 쓸 수 있는지 물어요.
  - He has a pacemaker, so monopolar could interfere. | 심박동기가 있으니 단극이 간섭할 수 있습니다 | 위험
  - Let's alert the surgeon now, before we start. | 시작 전에 지금 집도의에게 알립시다 | 알림
  - Anesthesia, do we need the magnet ready? | 마취과, 자석을 준비해 둘 필요가 있을까요? | 질문
  - Either way, can we switch to bipolar or use short bursts? | 어느 쪽이든 양극으로 바꾸거나 짧게 끊어 쓸 수 있을까요? | 대안
검토 B가 본 옛 order:
  ko 심박동기 소작 간섭 4문장 순서 · why 심박동기가 있어 단극이 간섭할 수 있다고 말하고, 시작 전에 마취과 의사에게 바로 알리고, 자석이 필요한지 묻고, 어느 쪽이든 집도의에게 양극이나 짧게 끊어 쓰기를 권해요.
  - He has a pacemaker, so monopolar could interfere. | 심박동기가 있으니 단극이 간섭할 수 있습니다 | 위험
  - I'm flagging that with you now, before we start. | 시작 전에 지금 그 점을 말씀드려요 | 알림
  - Anesthesia, do we need the magnet ready? | 마취과, 자석을 준비해 둘 필요가 있을까요? | 질문
  - Either way, let's suggest bipolar or short bursts to the surgeon. | 어느 쪽이든 집도의에게 양극이나 짧게 끊어 쓰기를 권합시다 | 대안

## 17. 소작기 오작동 화재 위험 — seed 바뀜, 전부 실음
- persona: Tom Riley (스크럽테크) · mood anxious · 위험에 기민함 · 놀라서 묻는다 · role colleague
- tagline: Something smells off over here — is that the pencil?
- brief: 소작기 오작동과 발화 위험을 즉시 차단하세요.
- goals: ['소작기를 즉시 차단해 발화를 막는다', '마취과에 산소 조절을 요청하고 인화물을 치운다']
- keyPhrases: ['Deactivate the ESU, we have an ignition risk.', "I'll ask anesthesia to turn down the oxygen — remove the fuel source.", "Have saline ready — I'll grab the fire extinguisher."]
- 바뀐 seed 필드: persona.speakingStyle, tagline, goals, keyPhrases
  - 옛 persona: 스크럽테크 · anxious · 위험에 기민함 · 짧고 강하게 외친다
  - 옛 tagline: I smell smoke and there's oxygen pooling, kill the ESU before this ignites.
  - 옛 goals: ['소작기를 즉시 차단해 발화를 막는다', '산소와 인화물을 통제한다']
  - 옛 keyPhrases: ['Deactivate the ESU, we have an ignition risk.', 'Turn down the oxygen and remove the fuel source.', 'Get the fire extinguisher and saline ready.']

### 17.0 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Deactivate the ESU, we have an ignition risk.
  ko: 소작기 사용을 멈추세요, 발화 위험이 있습니다.
  chunks: Deactivate the ESU, / we have / an ignition risk / .
  goal: 1 · tag: 즉시 차단 · icon: siren
  why: Deactivate는 명령형이라 이유보다 행동이 먼저 나오고, 쉼표 뒤 we have an ignition risk가 그 이유예요. 급할 때는 행동을 먼저 말해요.
  distractorsKo: ['소작기 사용을 멈추세요, 불꽃이 이미 보입니다.', '발화 위험은 산소가 고인 곳에서 커집니다.']
  blank: ignition ← ['infection', 'allergy', 'ignition', 'inhalation']
  decoy: a power surge
    decoy@0: a power surge we have an ignition risk.
    decoy@1: Deactivate the ESU, a power surge an ignition risk.
    decoy@2: Deactivate the ESU, we have a power surge.
검토 B가 본 옛 값:
  en: Deactivate the ESU, we have an ignition risk.
  ko: 소작기를 차단하세요, 발화 위험이 있습니다.
  chunks: Deactivate the ESU, / we have / an ignition risk / .
  goal: 1 · tag: 즉시 차단 · icon: siren
  why: Deactivate는 명령형이라 이유보다 행동이 먼저 나오고, 쉼표 뒤 we have an ignition risk가 그 이유예요. 급할 때는 행동을 먼저 말해요.
  distractorsKo: ['소작기를 차단하세요, 불꽃이 이미 보입니다.', '발화 위험은 산소가 고인 곳에서 커집니다.']
  blank: ignition ← ['infection', 'allergy', 'ignition', 'inhalation']
  decoy: a power surge

### 17.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo, blank
지금:
  en: I'll ask anesthesia to turn down the oxygen — remove the fuel source.
  ko: 마취과에 산소를 줄여 달라고 할게요 — 인화물을 치워 주세요.
  chunks: I'll ask anesthesia / to turn down / the oxygen / — remove / the fuel source / .
  goal: 2 · tag: 산소 요청·치우기 · icon: fire
  why: I'll ask anesthesia to…로 산소 조절은 마취과에 요청한다는 것을 밝히고, 대시 뒤 remove the fuel source로 상대가 할 일을 바로 말해요. 위기에서는 역할을 나눠 한 번에 말해요.
  distractorsKo: ['산소는 스스로 타지 않고 다른 물질의 연소를 도와요.', '인화물에는 수술포와 알코올 소독제도 들어가요.']
  blank: oxygen ← ['music', 'light', 'radio', 'oxygen']
  decoy: the fuel gauge
    decoy@0: the fuel gauge to turn down the oxygen — remove the fuel source.
    decoy@1: I'll ask anesthesia the fuel gauge the oxygen — remove the fuel source.
    decoy@2: I'll ask anesthesia to turn down the fuel gauge — remove the fuel source.
    decoy@3: I'll ask anesthesia to turn down the oxygen the fuel gauge the fuel source.
    decoy@4: I'll ask anesthesia to turn down the oxygen — remove the fuel gauge.
검토 B가 본 옛 값:
  en: Turn down the oxygen and remove the fuel source.
  ko: 산소를 줄이고 인화물 발생원을 제거하세요.
  chunks: Turn down / the oxygen / and remove / the fuel source / .
  goal: 2 · tag: 산소·연료 · icon: fire
  why: Turn down과 remove 두 동작을 and로 이어, 산소는 낮추고 불붙을 것은 치우라고 해요. 산소 조절은 마취과의 몫이라 간호사는 알리고 돕는 쪽이에요.
  distractorsKo: ['치운 인화물은 수술대에서 멀리 옮기세요.', '인화물에는 알코올 소독제 같은 물질이 속합니다.']
  blank: oxygen ← ['volume', 'light', 'radio', 'oxygen']
  decoy: the fuel gauge

### 17.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Have saline ready — I'll grab the fire extinguisher.
  ko: 식염수를 준비해 두세요 — 소화기는 제가 가져올게요.
  chunks: Have saline ready / — / I'll grab / the fire extinguisher / .
  goal: 2 · tag: 소화 준비 · icon: fire
  why: Have saline ready로 필드 위의 식염수를 준비하게 하고, 대시 뒤 I'll grab으로 필드 밖 소화기는 내가 가져온다고 역할을 나눠요. grab은 얼른 집어 온다는 구어예요.
  distractorsKo: ['식염수를 준비해 두세요 — 소화기는 안전핀을 뽑고 써요.', '멸균 식염수는 필드 위의 작은 불을 끄는 데 써요.']
  blank: extinguisher ← ['extinguisher', 'poster', 'inspector', 'drill']
  decoy: the step stool
    decoy@0: the step stool — I'll grab the fire extinguisher.
    decoy@1: Have saline ready the step stool I'll grab the fire extinguisher.
    decoy@2: Have saline ready — the step stool the fire extinguisher.
    decoy@3: Have saline ready — I'll grab the step stool.
검토 B가 본 옛 값:
  en: Get the fire extinguisher and saline ready.
  ko: 소화기와 생리식염수를 준비하세요.
  chunks: Get the fire extinguisher / and saline / ready / .
  goal: 2 · tag: 소화 준비 · icon: fire
  why: Get ... ready는 무엇을 준비된 상태로 만들다라는 틀이에요. 소화기와 식염수를 and로 묶어 한 번에 챙기라고 해요.
  distractorsKo: ['생리식염수로 작은 불을 끌 수 있어요.', '준비한 생리식염수는 뚜껑을 미리 여세요.']
  blank: extinguisher ← ['extinguisher', 'poster', 'suppressor', 'drill']
  decoy: and the stool

### 17.3 — B와 다른 필드: 없음
지금:
  en: I smell smoke and there's oxygen pooling, kill the ESU before this ignites.
  ko: 연기 냄새가 나고 산소가 고여 있으니 발화 전에 소작기를 끄세요.
  chunks: I smell smoke / and there's oxygen pooling, / kill the ESU / before this ignites / .
  goal: 1 · tag: 발화 임박 · icon: fire
  why: 두 가지 관찰을 and로 이어 근거를 대고, kill the ESU before this ignites가 곧바로 할 행동이에요. before this ignites가 불붙기 전이라는 시한이에요.
  distractorsKo: ['연기가 짙어지고 산소가 고여 있으니 발화 전에 소작기를 끄세요.', '산소가 고인 곳에서는 작은 불꽃에도 금방 불이 붙어요.']
  blank: ignites ← ['melts', 'ignites', 'spills', 'jams']
  decoy: and there's water pooling,
    decoy@0: and there's water pooling, and there's oxygen pooling, kill the ESU before this ignites.
    decoy@1: I smell smoke and there's water pooling, kill the ESU before this ignites.
    decoy@2: I smell smoke and there's oxygen pooling, and there's water pooling, before this ignites.
    decoy@3: I smell smoke and there's oxygen pooling, kill the ESU and there's water pooling,.

### 17.4 — B와 다른 필드: 없음
지금:
  en: Deactivate it now, before the risk gets worse.
  ko: 위험이 더 커지기 전에 지금 차단하세요.
  chunks: Deactivate it now, / before the risk / gets worse / .
  goal: 1 · tag: 지금 차단 · icon: siren
  why: now가 미루지 말라는 신호이고, before the risk gets worse가 지금 해야 하는 이유예요. gets worse는 점점 나빠진다는 뜻이에요.
  distractorsKo: ['위험은 시간이 갈수록 커집니다.', '차단한 소작기는 다시 켜지 마세요.']
  blank: worse ← ['louder', 'wider', 'worse', 'longer']
  decoy: gets louder
    decoy@0: gets louder before the risk gets worse.
    decoy@1: Deactivate it now, gets louder gets worse.
    decoy@2: Deactivate it now, before the risk gets louder.

### 17.5 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Keep saline within reach; I'll keep the extinguisher close.
  ko: 식염수는 손 닿는 곳에 두세요. 소화기는 제가 가까이 둘게요.
  chunks: Keep saline / within reach; / I'll keep / the extinguisher close / .
  goal: 2 · tag: 손 닿는 곳 · icon: pushpin
  why: Keep은 지시이고 within reach는 손이 닿는 거리 안을 한 덩어리로 말해요. 세미콜론 뒤 I'll keep ...은 소화기는 내가 맡는다는 역할 나누기예요.
  distractorsKo: ['식염수는 손 닿는 곳에 두세요. 소화기는 제가 한 개 더 둘게요.', '식염수는 손 닿는 곳에 두세요. 소화기에는 압력 게이지가 달렸어요.']
  blank: reach ← ['tray', 'earshot', 'limit', 'reach']
  decoy: the cable clip close
    decoy@0: the cable clip close within reach; I'll keep the extinguisher close.
    decoy@1: Keep saline the cable clip close I'll keep the extinguisher close.
    decoy@2: Keep saline within reach; the cable clip close the extinguisher close.
    decoy@3: Keep saline within reach; I'll keep the cable clip close.
검토 B가 본 옛 값:
  en: Keep the saline and extinguisher within reach.
  ko: 생리식염수와 소화기를 손 닿는 곳에 두세요.
  chunks: Keep / the saline and extinguisher / within reach / .
  goal: 2 · tag: 손 닿는 곳 · icon: pushpin
  why: within reach는 손이 닿는 거리 안을 한 덩어리로 말하고, Keep은 한 번 놓고 끝이 아니라 계속 그 자리에 두라는 뜻이에요.
  distractorsKo: ['손 닿는 곳에 둔 소화기는 안전핀을 확인하세요.', '생리식염수는 멸균된 것을 써야 해요.']
  blank: reach ← ['budget', 'earshot', 'limit', 'reach']
  decoy: the cable clip

### 뉘앙스 17·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-deactivate
    - w-ignition
    - w-risk
    - w-smoke
    - w-smell
    cue: '순회간호사 → 스크럽테크: 연기 냄새가 나고 산소가 고여 있어 발화 위험이 있다. 스크럽테크에게 바로 소작기를 멈추라고 말해야 하는 순간이다.'
    scale:
    - Could you please stop using cautery for a moment?
    - Please stop cautery, I smell something burning.
    - Stop cautery now! I smell smoke, fire risk!
    answerAt: 2
    why: 불이 날 수 있는 순간에는 부탁하는 말투로 시간을 쓰면 안 돼요. 짧고 분명하게 지금 멈추라고 하고 이유를 한마디로 말해요. 소작을 멈추자고 말하는 것은 수술팀 누구나 할 수 있고, 산소 조절은 마취과가, 이후 대응은 팀의 절차가 정해요.
    example: Stop cautery now! I smell smoke, fire risk!
    exKo: 지금 소작을 멈춰요! 연기 냄새가 나요, 화재 위험이에요!

### 뉘앙스 17·1 context — B와 같음
지금:
    kind: context
    words:
    - w-fire
    - w-risk
    word: fire
    ko: 화재
    scenes:
    - who: 순회간호사 → 스크럽테크
      icon: me
      en: Deactivate the ESU; we have a fire risk.
      ok: true
    - who: 위기 순간, 스크럽테크에게
      icon: me
      en: Excuse me, I smell what may be smoke, and since oxygen can accelerate combustion, it might be wise to consider whether a fire could potentially occur.
      fix: Stop cautery now! Fire risk!
      ok: false
    - who: 수술 기록
      icon: board
      en: Fire risk identified; ESU deactivated; anesthesia notified.
      ok: true
    why: 불이 날 수 있는 순간에는 이유를 길게 풀어 말하는 사이 소작이 계속돼요. 같은 뜻이라도 위기에서는 해야 할 일을 먼저 짧게 말해요.

### 뉘앙스 17·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-deactivate
    - w-ignition
    - w-risk
    who: 순회간호사 → 스크럽테크 · 발화 위험
    icon: me
    before:
    - ''
    - It's probably nothing; finish this cut first.
    - ''
    options:
    - Please deactivate the ESU now, there's an ignition risk.
    - It's probably nothing; finish this cut first.
    - Pour saline on the drapes first, then stop cautery.
    answer: Please deactivate the ESU now, there's an ignition risk.
    notes:
      Please deactivate the ESU now, there's an ignition risk.: 발화 위험을 말하고 소작기를 지금 멈추라고 해서 불이 나기 전에 막는다.
      It's probably nothing; finish this cut first.: 짐작으로 넘기고 소작을 끝내면 발화 위험이 그대로 남는다.
      Pour saline on the drapes first, then stop cautery.: 식염수를 붓는 것이 먼저가 되면 소작이 계속돼 위험이 길어진다.
    why: 연기 냄새와 고인 산소는 발화 위험이에요. 먼저 소작을 멈추게 하고, 그다음 팀의 절차와 마취과의 산소 조절, 소화 준비가 이어져요. 짐작으로 넘기거나 순서를 바꾸면 위험이 길어져요.
    ko: 발화 위험이 있으니 지금 소작기를 멈춰 주세요

### order 17 — B와 다름
지금:
  ko 소작기 오작동 화재 위험 4문장 순서 · why 먼저 소작기를 끄게 하고, 마취과에 산소를 줄여 달라고 하며 인화물을 치우게 하고, 그래도 불이 붙을 때를 대비해 식염수를 준비시키고 소화기를 가져와, 끝날 때까지 가까이 둬요.
  - I smell smoke and there's oxygen pooling, kill the ESU before this ignites. | 연기 냄새가 나고 산소가 고여 있으니 발화 전에 소작기를 끄세요 | 차단
  - I'll ask anesthesia to turn down the oxygen — remove the fuel source. | 마취과에 산소를 줄여 달라고 할게요 — 인화물을 치워 주세요 | 제거
  - In case it ignites anyway, have saline ready — I'll grab the fire extinguisher. | 그래도 불붙을 때를 대비해 식염수를 준비해 두세요 — 소화기는 제가 가져올게요 | 대비
  - I'll keep the extinguisher close until this is over. | 상황이 끝날 때까지 소화기를 가까이 둘게요 | 배치
검토 B가 본 옛 order:
  ko 소작기 오작동 화재 위험 4문장 순서 · why 먼저 소작기를 끄고, 산소를 낮추고 연료를 치우고, 그래도 불이 붙을 때를 대비해 소화 물품을 준비하고, 손 닿는 곳에 둬요.
  - I smell smoke and there's oxygen pooling, kill the ESU before this ignites. | 연기 냄새가 나고 산소가 고여 있으니 발화 전에 소작기를 끄세요 | 차단
  - Turn down the oxygen and remove the fuel source. | 산소를 줄이고 인화물 발생원을 제거하세요 | 제거
  - In case it ignites anyway, get the fire extinguisher and saline ready. | 그래도 불붙을 때를 대비해 소화기와 생리식염수를 준비하세요 | 대비
  - Keep them within reach until this is over. | 상황이 끝날 때까지 손 닿는 곳에 두세요 | 배치

## 18. 접지 실패 응급 대응 — seed 바뀜, 전부 실음
- persona: Angela Cruz (순회간호사) · mood anxious · 문제 해결에 집중함 · 급하게 해결하려 한다 · role colleague
- tagline: The surgeon says the cautery isn't working — should I turn the power up?
- brief: 접지 실패 시 대체 접지를 확보하도록 대응하세요.
- goals: ['접지 실패를 확인하고 소작을 중단한다', '대체 접지를 확보하고 접촉을 검증한다']
- keyPhrases: ["The return electrode isn't reading, hold cautery.", "Let's place a new pad on fresh muscle.", 'Verify contact before we reactivate.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · anxious · 문제 해결에 집중함 · 대안을 빠르게 제시한다
  - 옛 tagline: The return pad failed mid-case, let's secure an alternate path before we cauterize again.

### 18.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The return electrode isn't reading, hold cautery.
  ko: 접지 전극이 수치를 읽지 못하니 소작을 멈추세요.
  chunks: The return electrode / isn't reading, / hold cautery / .
  goal: 1 · tag: 소작 중단 · icon: siren
  why: isn't reading은 장비가 값을 못 읽는 상태이고, 쉼표 뒤 hold cautery가 그때 할 행동이에요. hold는 멈추고 기다린다는 뜻이에요.
  distractorsKo: ['접지 전극이 뜨거우니 소작을 멈추세요.', '접지 전극은 케이블로 본체에 연결됩니다.']
  blank: reading ← ['reading', 'charging', 'heating', 'humming']
  decoy: isn't charging,
    decoy@0: isn't charging, isn't reading, hold cautery.
    decoy@1: The return electrode isn't charging, hold cautery.
    decoy@2: The return electrode isn't reading, isn't charging,.

### 18.1 (keyPhrase) — B와 다른 필드: ko, distractorsKo, blank
지금:
  en: Let's place a new pad on fresh muscle.
  ko: 아직 쓰지 않은 근육 부위에 새 패드를 붙입시다.
  chunks: Let's place / a new pad / on fresh muscle / .
  goal: 2 · tag: 새 패드 · icon: pushpin
  why: a new pad on fresh muscle이 새 패드와 새 자리, 두 가지가 모두 새것이라는 점을 짚어요. fresh는 아직 쓰지 않은 자리라는 뜻이에요.
  distractorsKo: ['새로 붙인 패드의 선을 본체에 꽂읍시다.', '쓰던 패드는 접착력이 약해져 다시 쓰지 않습니다.']
  blank: fresh ← ['cold', 'fresh', 'tired', 'sore']
  decoy: on a clean sheet
    decoy@0: on a clean sheet a new pad on fresh muscle.
    decoy@1: Let's place on a clean sheet on fresh muscle.
    decoy@2: Let's place a new pad on a clean sheet.
검토 B가 본 옛 값:
  en: Let's place a new pad on fresh muscle.
  ko: 새 근육 위에 새 패드를 붙입시다.
  chunks: Let's place / a new pad / on fresh muscle / .
  goal: 2 · tag: 새 패드 · icon: pushpin
  why: a new pad on fresh muscle이 새 패드와 새 자리, 두 가지가 모두 새것이라는 점을 짚어요. fresh는 아직 쓰지 않은 자리라는 뜻이에요.
  distractorsKo: ['새로 붙인 패드의 선을 본체에 꽂읍시다.', '쓰던 패드는 다시 쓰지 않습니다.']
  blank: fresh ← ['polite', 'fresh', 'tired', 'sore']
  decoy: on a clean sheet

### 18.2 (keyPhrase) — B와 다른 필드: blank
지금:
  en: Verify contact before we reactivate.
  ko: 재작동 전에 접촉을 검증하세요.
  chunks: Verify / contact / before we reactivate / .
  goal: 2 · tag: 재작동 전 · icon: check
  why: Verify는 맞는지 확실히 확인하다라는 뜻이라 눈으로 한 번 보는 것보다 단단한 동사이고, before we reactivate가 확인을 끝내야 하는 시점이에요.
  distractorsKo: ['재작동 전에 검증한 값을 알려 주세요.', '검증을 마친 선은 몸에서 떼세요.']
  blank: Verify ← ['Rinse', 'Tilt', 'Verify', 'Pack']
  decoy: before we restock
    decoy@0: before we restock contact before we reactivate.
    decoy@1: Verify before we restock before we reactivate.
    decoy@2: Verify contact before we restock.
검토 B가 본 옛 값:
  en: Verify contact before we reactivate.
  ko: 재작동 전에 접촉을 검증하세요.
  chunks: Verify / contact / before we reactivate / .
  goal: 2 · tag: 재작동 전 · icon: check
  why: Verify는 맞는지 확실히 확인하다라는 뜻이라 눈으로 한 번 보는 것보다 단단한 동사이고, before we reactivate가 확인을 끝내야 하는 시점이에요.
  distractorsKo: ['재작동 전에 검증한 값을 알려 주세요.', '검증을 마친 선은 몸에서 떼세요.']
  blank: Verify ← ['Bless', 'Paint', 'Verify', 'Spell']
  decoy: before we restock

### 18.3 — B와 다른 필드: 없음
지금:
  en: The return pad failed mid-case, so let's hold cautery.
  ko: 수술 도중 접지 패드가 고장 났으니 소작을 멈춥시다.
  chunks: The return pad failed / mid-case, / so let's hold / cautery / .
  goal: 1 · tag: 고장 대응 · icon: siren
  why: The return pad failed mid-case가 일어난 일이고 so let's hold cautery가 그 결과로 할 행동이에요. mid-case는 수술 한가운데라는 뜻이에요.
  distractorsKo: ['수술 도중 접지 패드에서 연기가 나니 소작을 멈춥시다.', '접지 패드 고장은 본체에 오류 문구로 뜹니다.']
  blank: mid-case ← ['pre-case', 'post-case', 'off-case', 'mid-case']
  decoy: the line
    decoy@0: the line mid-case, so let's hold cautery.
    decoy@1: The return pad failed the line so let's hold cautery.
    decoy@2: The return pad failed mid-case, the line cautery.
    decoy@3: The return pad failed mid-case, so let's hold the line.

### 18.4 — B와 다른 필드: blank
지금:
  en: Let's secure an alternate path before we cauterize again.
  ko: 다시 소작하기 전에 대체 경로를 확보합시다.
  chunks: Let's secure / an alternate path / before we cauterize / again / .
  goal: 2 · tag: 대체 경로 · icon: compass
  why: secure는 확실하게 마련해 두다라는 뜻이라 구해 오기만이 아니라 제대로 갖추는 데까지를 말해요. before we cauterize again이 다시 소작하기 전에 끝내야 한다는 시점이에요.
  distractorsKo: ['다시 소작하기 전에 확보한 경로를 알립시다.', '대체 경로는 다른 근육에 붙여서 만듭니다.']
  blank: alternate ← ['alternate', 'ordinary', 'empty', 'idle']
  decoy: an alternate room
    decoy@0: an alternate room an alternate path before we cauterize again.
    decoy@1: Let's secure an alternate room before we cauterize again.
    decoy@2: Let's secure an alternate path an alternate room again.
    decoy@3: Let's secure an alternate path before we cauterize an alternate room.
검토 B가 본 옛 값:
  en: Let's secure an alternate path before we cauterize again.
  ko: 다시 소작하기 전에 대체 경로를 확보합시다.
  chunks: Let's secure / an alternate path / before we cauterize / again / .
  goal: 2 · tag: 대체 경로 · icon: compass
  why: secure는 확실하게 마련해 두다라는 뜻이라 구해 오기만이 아니라 제대로 갖추는 데까지를 말해요. before we cauterize again이 다시 소작하기 전에 끝내야 한다는 시점이에요.
  distractorsKo: ['다시 소작하기 전에 확보한 경로를 알립시다.', '대체 경로는 다른 근육에 붙여서 만듭니다.']
  blank: alternate ← ['alternate', 'imaginary', 'elegant', 'orange']
  decoy: an alternate room

### 18.5 — B와 다른 필드: 없음
지금:
  en: Check the electrode reading before we reactivate.
  ko: 재작동 전에 전극 수치를 확인하세요.
  chunks: Check / the electrode reading / before we reactivate / .
  goal: 1 · tag: 수치 확인 · icon: monitor
  why: 18.2와 같은 틀로, 다시 켜기 전에 확인해야 한다는 순서를 못 박아요. reading은 기기가 보여 주는 값을 뜻해요.
  distractorsKo: ['재작동 전에 수치가 보이게 모니터를 돌리세요.', '수치는 연결이 나빠서 안 보입니다.']
  blank: reading ← ['color', 'reading', 'shape', 'brand']
  decoy: the electrode tray
    decoy@0: the electrode tray the electrode reading before we reactivate.
    decoy@1: Check the electrode tray before we reactivate.
    decoy@2: Check the electrode reading the electrode tray.

### 뉘앙스 18·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-return
    - w-pad
    - w-read
    - w-hold
    - w-cautery
    cue: '순회간호사 → 순회간호사: 접지 패드 수치가 읽히지 않는다. 원인은 아직 모른다. 일단 소작을 멈추게만 하고 다음 확인은 이어서 정한다.'
    scale:
    - The pad isn't reading, so hold cautery.
    - The pad isn't reading, so hold cautery and recheck contact.
    - The pad isn't reading, so hold cautery, recheck contact, and replace it.
    answerAt: 0
    why: 원인을 모르는 채 교체까지 말하면 순서를 앞서가요. 수치가 읽히지 않으면 먼저 소작을 멈추게 하고, 그다음 접촉과 케이블을 확인해서 원인에 맞게 정해요. 쓰던 패드를 계속 쓸지, 교체할지, 재개할지는 점검 결과와 집도의 판단, 기관 정책을 따라요.
    example: The pad isn't reading, so hold cautery.
    exKo: 패드 수치가 읽히지 않으니 소작을 멈춰요.

### 뉘앙스 18·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pad
    - w-return
    word: pad
    ko: 패드
    scenes:
    - who: 순회간호사 → 순회간호사
      icon: me
      en: The return pad isn't reading; hold cautery.
      ok: true
    - who: 수술 기록
      icon: board
      en: Return pad failed mid-case; cautery held; new pad applied.
      ok: true
    - who: 수술 중 집도의에게
      icon: me
      en: Doctor, I wanted to let you know that the return pad may possibly not be reading properly, if that's all right.
      fix: Pad isn't reading. Hold cautery.
      ok: false
    why: 집도의에게는 문제와 해야 할 일을 짧게 말해요. 양해를 구하며 에둘러 말하면 소작이 계속돼 패드가 없는 상태로 전류가 흐를 수 있어요.

### 뉘앙스 18·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-verify
    - w-reactivate
    - w-hold
    - w-cautery
    who: 순회간호사 → 순회간호사 · 패드 고장
    icon: me
    before:
    - ''
    - Just turn the output up so it works through the pad.
    - ''
    options:
    - Just turn the output up so it works through the pad.
    - Let's hold cautery and verify contact before we reactivate.
    - I'll tell the surgeon it's fixed once I tape the pad down.
    answer: Let's hold cautery and verify contact before we reactivate.
    notes:
      Just turn the output up so it works through the pad.: 출력을 올리는 것은 집도의의 결정이고, 접촉이 나쁜 패드에서는 열 손상 위험이 커진다.
      Let's hold cautery and verify contact before we reactivate.: 소작을 멈추고 접촉을 확인한 뒤 다시 켜자는 순서가 안전하다.
      I'll tell the surgeon it's fixed once I tape the pad down.: 테이프로 눌러 놓은 것은 확인이 아니고, 해결됐다고 알리기 전에 접촉을 확인해야 한다.
    why: 패드가 읽히지 않으면 출력을 올려서 해결하려 하지 않고 소작을 멈춰요. 접촉을 확인하고 필요하면 교체한 뒤에 다시 시작하자고 말해요. 출력과 재개는 집도의가 정해요.
    ko: 소작을 멈추고 접촉을 확인한 뒤에 다시 켜요

### order 18 — B와 다름
지금:
  ko 접지 실패 응급 대응 4문장 순서 · why 패드 이상을 알고 먼저 소작을 멈추고, 새 패드를 붙이고, 수치가 나오는지 보고, 접촉을 검증한 뒤에야 다시 켜요.
  - The return pad failed mid-case, so let's hold cautery. | 수술 도중 접지 패드가 고장 났으니 소작을 멈춥시다 | 중단
  - Let's place a new pad on fresh muscle. | 아직 쓰지 않은 근육 부위에 새 패드를 붙입시다 | 교체
  - Check the electrode reading on it. | 그 패드에서 전극 수치를 확인하세요 | 수치
  - Once it reads, verify contact before we reactivate. | 수치가 나오면 재작동 전에 접촉을 검증하세요 | 검증
검토 B가 본 옛 order:
  ko 접지 실패 응급 대응 4문장 순서 · why 패드 이상을 알고 먼저 소작을 멈추고, 새 패드를 붙이고, 수치가 나오는지 보고, 접촉을 검증한 뒤에야 다시 켜요.
  - The return pad failed mid-case, so let's hold cautery. | 수술 도중 접지 패드가 고장 났으니 소작을 멈춥시다 | 중단
  - Let's place a new pad on fresh muscle. | 새 근육 위에 새 패드를 붙입시다 | 교체
  - Check the electrode reading on it. | 그 패드에서 전극 수치를 확인하세요 | 수치
  - Once it reads, verify contact before we reactivate. | 수치가 나오면 재작동 전에 접촉을 검증하세요 | 검증

## 19. ICD 방전 위험 — seed 바뀜, 전부 실음
- persona: Robert Chen (마취과 의사) · mood neutral · 위험 관리에 철저함 · 대비책을 지시한다 · role colleague
- tagline: She's under and stable — what do you need from me before the surgeon starts?
- brief: 제세동기 방전 위험에 대비해 소작 전에 대응하세요.
- goals: ['소작으로 인한 ICD 오작동 위험을 인지한다', 'ICD 정지와 외부 제세동 대비를 조율한다']
- keyPhrases: ['Cautery could trigger an inappropriate ICD shock.', 'Should we suspend ICD therapy with a magnet or programming?', 'Keep external defib pads on and ready.']
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 마취과 의사 · neutral · 위험 관리에 철저함 · 대비책을 지시한다
  - 옛 tagline: She has an ICD, so let's disable therapy before we use cautery to avoid a shock.
  - 옛 keyPhrases: ['Cautery could trigger an inappropriate ICD shock.', 'We should suspend the ICD with a magnet or programming.', 'Keep external defib pads on and ready.']

### 19.0 (keyPhrase) — B와 다른 필드: chunks, decoy, blank
지금:
  en: Cautery could trigger an inappropriate ICD shock.
  ko: 소작이 부적절한 ICD 방전을 유발할 수 있습니다.
  chunks: Cautery / could trigger / an inappropriate ICD shock / .
  goal: 1 · tag: 방전 위험 · icon: siren
  why: Cautery could trigger는 could로 확실하지는 않지만 일어날 수 있는 위험을 말하고, inappropriate는 필요하지 않은데도 걸리는 방전이라는 뜻이에요.
  distractorsKo: ['소작이 삽입 기구에 잡음을 일으킬 수 있습니다.', '소작이 ICD 설정에 영향을 줄 수 있습니다.']
  blank: inappropriate ← ['intermittent', 'audible', 'inappropriate', 'oval']
  decoy: an inappropriate ICD alarm
    decoy@0: an inappropriate ICD alarm could trigger an inappropriate ICD shock.
    decoy@1: Cautery an inappropriate ICD alarm an inappropriate ICD shock.
    decoy@2: Cautery could trigger an inappropriate ICD alarm.
검토 B가 본 옛 값:
  en: Cautery could trigger an inappropriate ICD shock.
  ko: 소작이 부적절한 ICD 방전을 유발할 수 있습니다.
  chunks: Cautery could trigger / an inappropriate / ICD shock / .
  goal: 1 · tag: 방전 위험 · icon: siren
  why: Cautery could trigger는 could로 확실하지는 않지만 일어날 수 있는 위험을 말하고, inappropriate는 필요하지 않은데도 걸리는 방전이라는 뜻이에요.
  distractorsKo: ['소작이 삽입 기구에 잡음을 일으킬 수 있습니다.', '소작이 ICD 설정에 영향을 줄 수 있습니다.']
  blank: inappropriate ← ['ornamental', 'educational', 'inappropriate', 'agricultural']
  decoy: ICD alarm

### 19.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo
지금:
  en: Should we suspend ICD therapy with a magnet or programming?
  ko: 자석이나 프로그래밍으로 ICD 치료 기능을 정지할까요?
  chunks: Should we suspend / ICD therapy / with a magnet / or programming / ?
  goal: 2 · tag: ICD 정지 묻기 · icon: speech
  why: Should we …?로 ICD 치료 기능을 정지할지 물어 결정은 상대에게 남기고, with a magnet or programming이 방법 두 가지를 or로 보여 줘요. 정지할지와 방법은 마취과와 장치 담당 팀이 정해요.
  distractorsKo: ['자석이나 프로그래밍으로 ICD 치료 기능 정지는 누가 할까요?', 'ICD 치료 기능은 빠른 리듬에 전기 충격을 줘요.']
  blank: magnet ← ['battery', 'pager', 'cable', 'magnet']
  decoy: or a battery
    decoy@0: or a battery ICD therapy with a magnet or programming?
    decoy@1: Should we suspend or a battery with a magnet or programming?
    decoy@2: Should we suspend ICD therapy or a battery or programming?
    decoy@3: Should we suspend ICD therapy with a magnet or a battery?
검토 B가 본 옛 값:
  en: We should suspend the ICD with a magnet or programming.
  ko: 자석이나 프로그래밍으로 ICD를 정지시켜야 합니다.
  chunks: We should suspend / the ICD / with a magnet / or programming / .
  goal: 2 · tag: ICD 정지 · icon: gear
  why: should가 의무에 가까운 권고이고, with a magnet or programming이 방법 두 가지를 or로 보여 줘요. 실제 방법은 마취과와 장치 담당 팀이 정해요.
  distractorsKo: ['정지시킨 ICD는 수술을 마친 뒤 다시 켜야 합니다.', 'ICD 설정은 장치 담당 팀이 직접 따로 봅니다.']
  blank: magnet ← ['battery', 'pager', 'cable', 'magnet']
  decoy: or a battery

### 19.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Keep external defib pads on and ready.
  ko: 외부 제세동 패드를 붙여 두고 준비하세요.
  chunks: Keep / external defib pads / on and ready / .
  goal: 2 · tag: 제세동 대기 · icon: shield
  why: Keep ... on and ready는 붙여 둔 상태와 쓸 수 있는 상태를 and로 함께 유지하라는 뜻이에요. 외부 패드는 소작 접지 패드와 다른 물건이에요.
  distractorsKo: ['제세동 패드가 접지 패드와 먼지 살피세요.', '제세동 패드는 접지 패드와 다른 물건입니다.']
  blank: ready ← ['ready', 'dry', 'loud', 'empty']
  decoy: on and clean
    decoy@0: on and clean external defib pads on and ready.
    decoy@1: Keep on and clean on and ready.
    decoy@2: Keep external defib pads on and clean.
검토 B가 본 옛 값:
  en: Keep external defib pads on and ready.
  ko: 외부 제세동 패드를 붙여 두고 준비하세요.
  chunks: Keep external / defib pads / on and ready / .
  goal: 2 · tag: 제세동 대기 · icon: shield
  why: Keep ... on and ready는 붙여 둔 상태와 쓸 수 있는 상태를 and로 함께 유지하라는 뜻이에요. 외부 패드는 소작 접지 패드와 다른 물건이에요.
  distractorsKo: ['제세동 패드가 접지 패드와 먼지 살피세요.', '제세동 패드는 접지 패드와 다른 물건입니다.']
  blank: ready ← ['ready', 'dry', 'loud', 'empty']
  decoy: on and clean

### 19.3 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: She has an ICD — should we disable therapy before we use cautery?
  ko: ICD가 있는데, 소작 전에 치료 기능을 꺼야 할까요?
  chunks: She has an ICD / — should we disable / therapy / before we use / cautery / ?
  goal: 1 · tag: 치료 해제 · icon: gear
  why: She has an ICD가 이유이고 — should we disable therapy ...?는 하자고 정하지 않고 묻는 말이에요. before we use cautery가 소작을 쓰기 전이라는 시점이에요. 치료 기능을 끌지는 마취과와 장치 팀이 정해요.
  distractorsKo: ['ICD가 있는데, 소작 전에 치료 기능 정지가 차트에 적혀 있나요?', 'ICD는 소작 전기를 심장 신호로 잘못 읽곤 해요.']
  blank: disable ← ['rinse', 'disable', 'fold', 'charge']
  decoy: suction
    decoy@0: suction — should we disable therapy before we use cautery?
    decoy@1: She has an ICD suction therapy before we use cautery?
    decoy@2: She has an ICD — should we disable suction before we use cautery?
    decoy@3: She has an ICD — should we disable therapy suction cautery?
    decoy@4: She has an ICD — should we disable therapy before we use suction?
검토 B가 본 옛 값:
  en: She has an ICD, so let's disable therapy before we use cautery.
  ko: ICD가 있으니 소작 전에 치료 기능을 비활성화합시다.
  chunks: She has an ICD, / so let's disable therapy / before we use / cautery / .
  goal: 1 · tag: 치료 해제 · icon: gear
  why: She has an ICD가 이유이고 so let's disable therapy가 그 결과로 하자는 제안이에요. before we use cautery가 소작을 쓰기 전이라는 시점이에요.
  distractorsKo: ['ICD 방전 이력이 있으니 소작 전에 치료 기능을 비활성화합시다.', '비활성화한 시각을 마취 기록에 함께 남깁시다.']
  blank: disable ← ['frame', 'disable', 'salt', 'charge']
  decoy: before we use suction

### 19.4 — B와 다른 필드: 없음
지금:
  en: Let's avoid a shock by planning ahead.
  ko: 미리 계획해서 방전을 피합시다.
  chunks: Let's avoid / a shock / by planning ahead / .
  goal: 1 · tag: 미리 계획 · icon: calendar
  why: by planning ahead가 방법을 by + -ing로 말하고, Let's avoid a shock이 같이 피하자는 제안이에요.
  distractorsKo: ['미리 계획해서 지연을 피합시다.', '미리 계획해서 혼선을 피합시다.']
  blank: ahead ← ['sideways', 'twice', 'ahead', 'aloud']
  decoy: by working faster
    decoy@0: by working faster a shock by planning ahead.
    decoy@1: Let's avoid by working faster by planning ahead.
    decoy@2: Let's avoid a shock by working faster.

### 19.5 — B와 다른 필드: en, ko, chunks, why, decoy, distractorsKo
지금:
  en: I'll keep the magnet ready in case you need it.
  ko: 필요하실 때를 대비해 자석을 준비해 둘게요.
  chunks: I'll keep / the magnet / ready / in case you need it / .
  goal: 2 · tag: 자석 대기 · icon: pushpin
  why: in case you need it은 필요할 때를 대비해라는 관용구로, 지금 쓰는 게 아니라 만약을 위한 준비예요. I'll keep ... ready는 내가 준비된 상태로 둔다는 약속이에요.
  distractorsKo: ['필요하실 때를 대비해 자석 위치를 말씀드릴게요.', '자석은 ICD의 감지 기능을 잠시 멈춥니다.']
  blank: need ← ['lose', 'break', 'drop', 'need']
  decoy: in case you lose it
    decoy@0: in case you lose it the magnet ready in case you need it.
    decoy@1: I'll keep in case you lose it ready in case you need it.
    decoy@2: I'll keep the magnet in case you lose it in case you need it.
    decoy@3: I'll keep the magnet ready in case you lose it.
검토 B가 본 옛 값:
  en: Keep the magnet ready in case we need it.
  ko: 필요할 경우를 대비해 자석을 준비해 두세요.
  chunks: Keep the magnet / ready / in case we need / it / .
  goal: 2 · tag: 자석 대기 · icon: pushpin
  why: in case we need it은 필요할 때를 대비해라는 관용구로, 지금 쓰는 게 아니라 만약을 위한 준비예요. Keep ... ready가 준비된 상태를 유지하라는 뜻이에요.
  distractorsKo: ['필요할 경우를 대비해 자석 위치를 말하세요.', '준비한 자석은 가슴 가까이 두지 마세요.']
  blank: need ← ['lose', 'break', 'drop', 'need']
  decoy: in case we lose

### 뉘앙스 19·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-icd
    - w-cautery
    - w-therapy
    - w-disable
    cue: '순회간호사 → 마취과 의사: ICD가 있는 환자에게 소작을 쓸 예정이다. 장치 치료 기능을 어떻게 할지는 마취과가 정하므로, 사실을 알리고 계획을 묻는다.'
    scale:
    - She has an ICD and cautery is planned today.
    - She has an ICD; what's your plan for it during cautery?
    - She has an ICD, so therapy must be off before cautery.
    answerAt: 1
    why: ICD 환자의 치료 기능(자석, 프로그래밍으로 정지)은 마취과와 장치 담당 팀이 정해요. 간호사는 장치가 있다는 사실과 소작 계획을 알려서 마취과가 계획을 말하게 해요. 사실만 말하면 요청이 빠지고, '꺼야 한다'고 단정하면 의사의 결정을 대신하게 돼요.
    example: She has an ICD; what's your plan for it during cautery?
    exKo: ICD가 있는데, 소작하는 동안 어떻게 하실 계획인가요?

### 뉘앙스 19·1 context — B와 같음
지금:
    kind: context
    words:
    - w-icd
    - w-shock
    word: ICD
    ko: 삽입형 제세동기
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: Your ICD may deliver an inappropriate shock from EMI, so tachytherapies will be suspended.
      fix: Your heart device could give an unneeded shock from the electricity, so the team will plan for it first.
      ok: false
    - who: 순회간호사 → 마취과 의사
      icon: me
      en: She has an ICD; what's your plan during cautery?
      ok: true
    - who: 수술 기록
      icon: board
      en: ICD noted; plan for therapy confirmed with anesthesia before start.
      ok: true
    why: 의료진끼리는 ICD, EMI 같은 정확한 말이 빨라요. 환자에게 풀이 없이 하면 무슨 뜻인지 모르고 충격이라는 말에 겁이 나요. 환자에게는 기기에 어떤 일이 생길 수 있고 팀이 미리 준비한다는 것을 쉬운 말로 전해요.

### 뉘앙스 19·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-icd
    - w-cautery
    - w-therapy
    - w-magnet
    who: 순회간호사 → 마취과 의사 · ICD 환자
    icon: me
    before:
    - ''
    - I'll put the magnet on her chest to stop the shocks.
    - ''
    options:
    - I'll put the magnet on her chest to stop the shocks.
    - The ICD only matters if she's awake, so no plan is needed.
    - She has an ICD. How would you like to handle therapy during cautery?
    answer: She has an ICD. How would you like to handle therapy during cautery?
    notes:
      I'll put the magnet on her chest to stop the shocks.: 자석의 효과와 사용은 장치와 계획에 따라 달라서 마취과와 장치 팀이 정한다.
      The ICD only matters if she's awake, so no plan is needed.: 마취 중에도 ICD는 작동할 수 있어서 계획이 필요 없다는 말은 사실이 아니다.
      She has an ICD. How would you like to handle therapy during cautery?: 장치 치료 기능은 마취과가 정하므로 사실을 알리고 방법을 묻는다.
    why: ICD의 치료 기능을 어떻게 할지는 마취과와 장치 담당 팀이 정해요. 간호사는 장치가 있다는 것을 알리고 계획을 물어요. 혼자 자석을 쓰거나 계획이 필요 없다고 하는 것은 맞지 않아요.
    ko: ICD가 있어요. 소작하는 동안 치료 기능은 어떻게 할까요?

### order 19 — B와 다름
지금:
  ko ICD 방전 위험 4문장 순서 · why ICD가 있으니 미리 계획하자고 하고, 자석이나 프로그래밍으로 치료 기능을 정지할지 묻고, 외부 제세동 패드를 대기시키고, 필요할 때를 대비해 자석도 함께 준비해 둬요.
  - She has an ICD, so let's plan ahead before we use cautery. | ICD가 있으니 소작 전에 미리 계획합시다 | 계획
  - Should we suspend ICD therapy with a magnet or programming? | 자석이나 프로그래밍으로 ICD 치료 기능을 정지할까요? | 정지
  - Keep external defib pads on and ready. | 외부 제세동 패드를 붙여 두고 준비하세요 | 대기
  - Along with them, I'll keep the magnet ready in case you need it. | 그와 함께 필요하실 때를 대비해 자석을 준비해 둘게요 | 자석
검토 B가 본 옛 order:
  ko ICD 방전 위험 4문장 순서 · why ICD가 있으니 미리 계획하자고 하고, 자석이나 프로그래밍으로 정지하자고 하고, 외부 제세동 패드를 대기시키고, 자석도 함께 준비해 둬요.
  - She has an ICD, so let's plan ahead before we use cautery. | ICD가 있으니 소작 전에 미리 계획합시다 | 계획
  - We should suspend the ICD with a magnet or programming. | 자석이나 프로그래밍으로 ICD를 정지시켜야 합니다 | 정지
  - Keep external defib pads on and ready. | 외부 제세동 패드를 붙여 두고 준비하세요 | 대기
  - Along with them, keep the magnet ready in case we need it. | 그와 함께 필요할 경우를 대비해 자석을 준비해 두세요 | 자석

## 20. 전기 손상 광범위 발견 — seed 바뀜, 전부 실음
- persona: Diane Foster (선임 순회간호사) · mood worried · 관찰력이 뛰어남 · 차분히 부탁한다 · role colleague
- tagline: The pad's off — can you check her skin there before we move her?
- brief: 광범위한 전기 손상을 발견하고 평가하세요.
- goals: ['전기 손상의 범위를 평가한다', '소견을 보고하고 후속 조치를 조율한다']
- keyPhrases: ['This burn extends beyond the pad site.', "Let's map the full area of injury.", 'Notify the surgeon, we may need a consult.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 선임 순회간호사 · worried · 관찰력이 뛰어남 · 소견을 체계적으로 전달한다
  - 옛 tagline: There's more tissue damage than expected, let's assess the full extent of this electrical injury.

### 20.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: This burn extends beyond the pad site.
  ko: 이 화상은 패드 부위를 넘어서 번져 있습니다.
  chunks: This burn extends / beyond / the pad site / .
  goal: 1 · tag: 범위 확인 · icon: siren
  why: This burn extends beyond ...는 상태 보고이고 beyond가 선을 넘어선 느낌을 줘요. 패드 자리 안에 머물지 않는다는 점이 핵심이에요.
  distractorsKo: ['이 화상은 패드 부위에서 물집까지 잡혀 있습니다.', '화상 범위는 사진과 함께 기록합니다.']
  blank: beyond ← ['beyond', 'until', 'during', 'despite']
  decoy: the drape edge
    decoy@0: the drape edge beyond the pad site.
    decoy@1: This burn extends the drape edge the pad site.
    decoy@2: This burn extends beyond the drape edge.

### 20.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's map the full area of injury.
  ko: 손상 범위 전체를 그려 봅시다.
  chunks: Let's map / the full area / of injury / .
  goal: 1 · tag: 범위 그리기 · icon: pencil
  why: Let's map은 같이 그려서 확인하자는 제안이고, the full area가 일부가 아니라 전체 범위를 뜻해요. map은 지도를 그리듯 범위를 표시한다는 동사예요.
  distractorsKo: ['손상 범위를 찍어 둡시다.', '그린 범위는 사진으로도 남깁시다.']
  blank: map ← ['cover', 'map', 'clean', 'wrap']
  decoy: of the incision
    decoy@0: of the incision the full area of injury.
    decoy@1: Let's map of the incision of injury.
    decoy@2: Let's map the full area of the incision.

### 20.2 (keyPhrase) — B와 다른 필드: ko, distractorsKo, blank
지금:
  en: Notify the surgeon, we may need a consult.
  ko: 집도의에게 알리세요, 협진이 필요할 수 있습니다.
  chunks: Notify the surgeon, / we may need / a consult / .
  goal: 2 · tag: 집도의 보고 · icon: bell
  why: Notify the surgeon으로 바로 알릴 대상을 먼저 말하고, we may need a consult로 이유와 가능성을 말해요. may는 확정이 아니고 협진 여부는 의사가 정해요.
  distractorsKo: ['집도의에게 알리세요, 사진이 필요할 수 있습니다.', '집도의에게 알리세요, 추가 처치가 필요할 수 있습니다.']
  blank: consult ← ['recount', 'refill', 'consult', 'reprint']
  decoy: a refill
    decoy@0: a refill we may need a consult.
    decoy@1: Notify the surgeon, a refill a consult.
    decoy@2: Notify the surgeon, we may need a refill.
검토 B가 본 옛 값:
  en: Notify the surgeon, we may need a consult.
  ko: 집도의에게 알리고 협진이 필요할 수 있습니다.
  chunks: Notify the surgeon, / we may need / a consult / .
  goal: 2 · tag: 집도의 보고 · icon: bell
  why: Notify the surgeon으로 바로 알릴 대상을 먼저 말하고, we may need a consult로 이유와 가능성을 말해요. may는 확정이 아니고 협진 여부는 의사가 정해요.
  distractorsKo: ['집도의에게 알리고 사진이 필요할 수 있습니다.', '집도의에게 알리고 추가 처치가 필요할 수 있습니다.']
  blank: consult ← ['recount', 'refill', 'consult', 'monitor']
  decoy: a refill

### 20.3 — B와 다른 필드: 없음
지금:
  en: There's more tissue damage than we expected.
  ko: 예상보다 조직 손상이 더 큽니다.
  chunks: There's more / tissue damage / than we expected / .
  goal: 1 · tag: 손상 보고 · icon: siren
  why: There's more ... than we expected는 더 크다는 비교를 than we expected로 기준에 맞대어 말해요. 예상을 넘었다는 점 자체가 알릴 이유예요.
  distractorsKo: ['예상보다 조직 손상이 더 깊습니다.', '예상보다 손상이 빨리 번집니다.']
  blank: expected ← ['counted', 'measured', 'charted', 'expected']
  decoy: than we counted
    decoy@0: than we counted tissue damage than we expected.
    decoy@1: There's more than we counted than we expected.
    decoy@2: There's more tissue damage than we counted.

### 20.4 — B와 다른 필드: chunks, decoy
지금:
  en: Let's assess the full extent of this electrical injury.
  ko: 이 전기 손상의 전체 범위를 평가합시다.
  chunks: Let's / assess / the full extent / of this electrical injury / .
  goal: 1 · tag: 전체 평가 · icon: magnify
  why: Let's assess는 같이 평가하자는 제안이고, the full extent of ...가 평가할 대상을 범위 전체로 못 박아요.
  distractorsKo: ['손상 범위를 평가하며 조명을 켭시다.', '손상 범위를 평가하게 장갑을 낍시다.']
  blank: extent ← ['extent', 'cause', 'source', 'history']
  decoy: of this routine injury
    decoy@0: of this routine injury assess the full extent of this electrical injury.
    decoy@1: Let's of this routine injury the full extent of this electrical injury.
    decoy@2: Let's assess of this routine injury of this electrical injury.
    decoy@3: Let's assess the full extent of this routine injury.
검토 B가 본 옛 값:
  en: Let's assess the full extent of this electrical injury.
  ko: 이 전기 손상의 전체 범위를 평가합시다.
  chunks: Let's assess / the full extent / of this electrical / injury / .
  goal: 1 · tag: 전체 평가 · icon: magnify
  why: Let's assess는 같이 평가하자는 제안이고, the full extent of ...가 평가할 대상을 범위 전체로 못 박아요.
  distractorsKo: ['손상 범위를 평가하며 조명을 켭시다.', '손상 범위를 평가하게 장갑을 낍시다.']
  blank: extent ← ['extent', 'cause', 'source', 'history']
  decoy: this routine

### 20.5 — B와 다른 필드: 없음
지금:
  en: I'll document the injury and notify the team.
  ko: 손상을 기록하고 팀에 알릴게요.
  chunks: I'll document / the injury / and notify / the team / .
  goal: 2 · tag: 기록·보고 · icon: pencil
  why: I'll document ... and notify ...는 내가 하겠다는 약속이고 기록과 보고를 and로 이어요. 기록이 먼저 나오지만 알리는 일을 미루라는 뜻은 아니에요.
  distractorsKo: ['손상을 찍고 팀에 알릴게요.', '손상 기록은 기관 절차에 따라 남깁니다.']
  blank: document ← ['measure', 'document', 'repeat', 'review']
  decoy: the schedule
    decoy@0: the schedule the injury and notify the team.
    decoy@1: I'll document the schedule and notify the team.
    decoy@2: I'll document the injury the schedule the team.
    decoy@3: I'll document the injury and notify the schedule.

### 뉘앙스 20·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-burn
    - w-extend
    - w-notify
    - w-surgeon
    cue: '순회간호사 → 선임 순회간호사: 화상이 패드 자리를 넘어 번져 있다. 침착하지만 지금 바로 집도의에게 알려야 하는 상황이라, 선임에게 분명히 말한다.'
    scale:
    - The burn looks bigger than the pad site.
    - The burn goes past the pad site; should we tell the surgeon?
    - The burn goes past the pad site; tell the surgeon now.
    answerAt: 2
    why: 화상이 패드 자리를 넘어 번졌다면 알릴지 묻는 것이 아니라 알려야 해요. 크기만 말하면 보고라는 행동이 빠지고, 알릴지 묻는 것은 시간을 쓰게 해요. 협진이 필요한지는 의사가 정하고, 간호사는 알리고 기록해요.
    example: The burn goes past the pad site; tell the surgeon now.
    exKo: 화상이 패드 자리를 넘었어요, 지금 집도의에게 알려요.

### 뉘앙스 20·1 context — B와 같음
지금:
    kind: context
    words:
    - w-injury
    - w-extend
    word: injury
    ko: 손상
    scenes:
    - who: 순회간호사 → 선임 순회간호사
      icon: me
      en: This injury goes beyond the pad site.
      ok: true
    - who: 위기 순간, 선임에게
      icon: me
      en: I wonder whether, in your experience, this injury might possibly be somewhat larger than the pad site, though I could be mistaken.
      fix: This injury goes past the pad site. Let's tell the surgeon.
      ok: false
    - who: 수술 기록
      icon: board
      en: Electrical injury extends beyond pad site; surgeon notified.
      ok: true
    why: 위기에서는 선임에게도 무엇을 봤고 무엇을 할지 짧게 말해요. 조심스럽게 길게 돌려 말하면 알려야 할 시간이 늦어져요.

### 뉘앙스 20·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-notify
    - w-surgeon
    - w-extend
    - w-injury
    who: 순회간호사 → 선임 순회간호사 · 손상 범위
    icon: me
    before:
    - ''
    - It's probably surface-level; I'll treat it after the case.
    - ''
    options:
    - Let's tell the surgeon now and note how far it extends.
    - It's probably surface-level; I'll treat it after the case.
    - I'll order the consult and tell the surgeon afterward.
    answer: Let's tell the surgeon now and note how far it extends.
    notes:
      Let's tell the surgeon now and note how far it extends.: 집도의에게 알리고 번진 범위를 기록하자는 말이라 간호사의 역할 안이다.
      It's probably surface-level; I'll treat it after the case.: 깊이를 모른 채 짐작으로 미루면 처치가 늦어지고, 처치는 의사가 정한다.
      I'll order the consult and tell the surgeon afterward.: 협진을 정하는 것은 의사이고, 먼저 알리지 않고 나중에 말하는 순서도 맞지 않다.
    why: 전기 손상이 번졌다면 먼저 집도의에게 알리고 범위를 기록해요. 협진이 필요한지와 처치는 의사가 정해요. 짐작으로 미루거나 먼저 정한 뒤 알리는 것은 맞지 않아요.
    ko: 집도의에게 지금 알리고 번진 범위를 기록해요

### order 20 — B와 같음
지금:
  ko 전기 손상 광범위 발견 4문장 순서 · why 화상이 패드 부위를 넘었다고 먼저 알리고, 집도의에게 바로 알리고, 범위를 그려 확인한 뒤, 기록과 팀 알림으로 닫아요.
  - This burn extends beyond the pad site. | 이 화상은 패드 부위를 넘어서 번져 있습니다 | 발견
  - Notify the surgeon, we may need a consult. | 집도의에게 알리세요, 협진이 필요할 수 있습니다 | 알림
  - Let's map the full area of injury. | 손상 범위 전체를 그려 봅시다 | 범위
  - I'll document it all and notify the team. | 전부 기록하고 팀에 알릴게요 | 기록

