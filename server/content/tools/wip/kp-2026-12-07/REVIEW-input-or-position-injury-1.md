# or-position-injury — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 101개, 뉘앙스 60문항, order 20장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20].


(이 파일은 상황 0~10만 담은 나눔본이다.)

## 0. 척골신경 보호 — seed 바뀜, 전부 실음
- persona: Emily Ross (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 하는 일을 말하고 주의할 점을 묻는다 · role colleague
- tagline: I'm putting the arms out on the boards now — anything I should watch for?
- brief: 척골신경 압박을 피하도록 팔 체위를 잡으세요.
- goals: ['척골신경 압박을 예방하는 체위를 잡는다', '팔꿈치 패딩을 적용한다']
- keyPhrases: ['On arm boards, keep the forearms supinated to protect the ulnar nerve.', "Pad the elbows so there's no direct pressure.", "Make sure the arm isn't pressing against the rail."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, keyPhrases
  - 옛 persona: 순회간호사 · neutral · 세심하고 꼼꼼함 · 체위를 하나씩 확인한다
  - 옛 tagline: Let's tuck the arms with the forearms supinated so we take pressure off the ulnar nerves.
  - 옛 keyPhrases: ['Keep the forearms supinated to protect the ulnar nerve.', "Pad the elbows so there's no direct pressure.", "Make sure the arm isn't pressing against the rail."]

### 0.0 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: On arm boards, keep the forearms supinated to protect the ulnar nerve.
  ko: 팔 받침대 위에서는 척골신경을 보호하도록 아래팔을 뒤침 자세로 두세요.
  chunks: On arm boards, / keep the forearms supinated / to protect / the ulnar nerve / .
  goal: 1 · tag: 신경 보호 · icon: shield
  why: On arm boards,로 어느 자리의 자세인지 먼저 정해요. 팔 받침대 위에서는 뒤침이 팔꿈치 안쪽 신경을 덜 누르고, 몸 옆에 붙인 팔은 중립으로 두기 때문에 조건을 붙여 말해요.
  distractorsKo: ['팔 받침대 위에서는 팔이 편하도록 아래팔을 뒤침 자세로 두세요.', '척골신경은 팔꿈치 안쪽 뼈 뒤쪽 홈을 지나 새끼손가락까지 가요.']
  blank: protect ← ['palpate', 'test', 'protect', 'mark']
  decoy: the IV line
    decoy@0: the IV line keep the forearms supinated to protect the ulnar nerve.
    decoy@1: On arm boards, the IV line to protect the ulnar nerve.
    decoy@2: On arm boards, keep the forearms supinated the IV line the ulnar nerve.
    decoy@3: On arm boards, keep the forearms supinated to protect the IV line.
검토 B가 본 옛 값:
  en: Keep the forearms supinated to protect the ulnar nerve.
  ko: 척골신경을 보호하도록 아래팔을 뒤침 자세로 두세요.
  chunks: Keep the forearms / supinated / to protect / the ulnar nerve / .
  goal: 1 · tag: 신경 보호 · icon: shield
  why: Keep A 형용사는 자세를 유지하라는 짧은 명령 틀이고, to protect로 이유를 붙여 팀이 같은 목적을 공유해요.
  distractorsKo: ['척골신경은 팔꿈치 안쪽 뼈 뒤쪽 홈을 지나가요.', '아래팔을 뒤침 자세로 두기 전에 팔 받침대를 닦으세요.']
  blank: protect ← ['palpate', 'test', 'protect', 'mark']
  decoy: the IV line

### 0.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Pad the elbows so there's no direct pressure.
  ko: 팔꿈치에 직접 압력이 가지 않게 패딩하세요.
  chunks: Pad the elbows / so there's / no direct pressure / .
  goal: 2 · tag: 패딩 지시 · icon: bandage
  why: Pad를 동사 그대로 앞에 둔 명령형이에요. so there's no…로 목적을 붙이고, direct로 눌림의 종류를 짚어 줘요.
  distractorsKo: ['팔꿈치 패딩은 보통 젤이나 폼 패드로 대요.', '팔꿈치에 패딩한 다음 손목 끈을 채우세요.']
  blank: elbows ← ['knees', 'elbows', 'ankles', 'hips']
  decoy: no extra wrinkles
    decoy@0: no extra wrinkles so there's no direct pressure.
    decoy@1: Pad the elbows no extra wrinkles no direct pressure.
    decoy@2: Pad the elbows so there's no extra wrinkles.

### 0.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Make sure the arm isn't pressing against the rail.
  ko: 팔이 난간에 눌리지 않는지 확인하세요.
  chunks: Make sure / the arm / isn't pressing / against the rail / .
  goal: 1 · tag: 난간 확인 · icon: check
  why: Make sure는 확인을 부탁하는 기본 틀이에요. isn't pressing against처럼 눌리는 접촉을 구체적으로 말해요.
  distractorsKo: ['난간은 팔 높이에 끼워서 고정해 써요.', '팔이 난간에 닿는지 보기 전에 시트 주름을 펴세요.']
  blank: arm ← ['arm', 'head', 'hip', 'foot']
  decoy: against the drape clamp
    decoy@0: against the drape clamp the arm isn't pressing against the rail.
    decoy@1: Make sure against the drape clamp isn't pressing against the rail.
    decoy@2: Make sure the arm against the drape clamp against the rail.
    decoy@3: Make sure the arm isn't pressing against the drape clamp.
검토 B가 본 옛 값:
  en: Make sure the arm isn't pressing against the rail.
  ko: 팔이 난간에 눌리지 않는지 확인하세요.
  chunks: Make sure / the arm isn't / pressing against / the rail / .
  goal: 1 · tag: 난간 확인 · icon: check
  why: Make sure는 확인을 부탁하는 기본 틀이에요. isn't pressing against처럼 눌리는 접촉을 구체적으로 말해요.
  distractorsKo: ['난간은 팔 높이에 끼워서 고정해 써요.', '팔이 난간에 닿는지 보기 전에 시트 주름을 펴세요.']
  blank: arm ← ['arm', 'head', 'hip', 'foot']
  decoy: the drape clamp

### 0.3 — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo
지금:
  en: I'll keep both palms turned up on the arm boards.
  ko: 팔 받침대 위에서 양쪽 손바닥이 위를 향하게 둘게요.
  chunks: I'll keep / both palms / turned up / on the arm boards / .
  goal: 1 · tag: 손바닥 방향 · icon: shield
  why: I'll keep…은 그 자세를 내가 유지하겠다고 알리는 틀이에요. turned up이 손바닥 방향을, on the arm boards가 어디서 그렇게 두는지를 말해요.
  distractorsKo: ['팔 받침대 위에서 양쪽 손목에 패딩을 한 겹 더 댈게요.', '팔 받침대 위에서 한쪽 손바닥이 위를 향하게 둘게요.']
  blank: palms ← ['fingers', 'sleeves', 'edges', 'palms']
  decoy: on the draw sheet
    decoy@0: on the draw sheet both palms turned up on the arm boards.
    decoy@1: I'll keep on the draw sheet turned up on the arm boards.
    decoy@2: I'll keep both palms on the draw sheet on the arm boards.
    decoy@3: I'll keep both palms turned up on the draw sheet.
검토 B가 본 옛 값:
  en: I'll tuck both arms with the palms turned up.
  ko: 양팔을 손바닥이 위로 오게 몸에 붙일게요.
  chunks: I'll tuck / both arms / with the palms / turned up / .
  goal: 1 · tag: 팔 정리 · icon: shield
  why: I'll tuck…은 내가 직접 하겠다고 알리는 틀이에요. with 뒤에 손의 방향을 곁들여 어떤 모양으로 정리하는지 전해요.
  distractorsKo: ['양팔을 몸에 붙이기 전에 시트 끝을 정리할게요.', '몸에 붙이면 팔이 아래로 처지지 않아요.']
  blank: palms ← ['fingers', 'sleeves', 'edges', 'palms']
  decoy: with the draw sheet

### 0.4 — B와 다른 필드: 없음
지금:
  en: Let's check the elbow padding again before the drape goes on.
  ko: 수술포를 덮기 전에 팔꿈치 패딩을 다시 확인할게요.
  chunks: Let's check / the elbow padding / again / before the drape goes on / .
  goal: 2 · tag: 패딩 재확인 · icon: magnify
  why: Let's는 함께 하자는 제안이에요. again이 한 번 본 것을 다시 본다는 뜻이고, 수술포 덮기 전이라는 때를 같이 말해요.
  distractorsKo: ['수술포를 덮기 전에 양팔 패딩을 전부 다시 확인할게요.', '수술포가 덮이면 팔꿈치 패딩은 눈에 안 띄어요.']
  blank: padding ← ['cuff', 'padding', 'tape', 'sleeve']
  decoy: the arm board cover
    decoy@0: the arm board cover the elbow padding again before the drape goes on.
    decoy@1: Let's check the arm board cover again before the drape goes on.
    decoy@2: Let's check the elbow padding the arm board cover before the drape goes on.
    decoy@3: Let's check the elbow padding again the arm board cover.

### 뉘앙스 0·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-check
    - w-elbow
    - w-pad
    - w-rail
    cue: '순회간호사 → 동료 간호사: 마취가 끝나고 팔을 놓는 중이다. 팔꿈치 안쪽을 지나는 신경이 눌릴 수 있어서, 무엇을 볼지 이름으로 짚어 같이 확인하자고 한다.'
    scale:
    - Let's check how both arms are lying.
    - Let's check the elbows for any pressure.
    - Let's check elbow padding and rail contact.
    answerAt: 2
    why: 팔꿈치 안쪽 홈을 지나는 척골신경은 눌리기 쉬워요. 그냥 팔을 보자고 하면 서로 다른 곳을 보게 되니, 패딩과 난간처럼 눌릴 만한 자리를 이름으로 짚으면 같은 곳을 확인해요. 팔을 어떻게 둘지는 팀 계획과 기관 지침을 따라요.
    example: Let's check elbow padding and rail contact before we go on.
    exKo: 넘어가기 전에 팔꿈치 패딩과 난간에 닿는 곳을 확인해요.

### 뉘앙스 0·1 context — B와 같음
지금:
    kind: context
    words:
    - w-elbow
    - w-pressure
    word: elbow
    ko: 팔꿈치
    scenes:
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: Let's pad the elbow before the drape goes on.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Your elbow is a pressure-injury site, so ulnar neuropathy precautions are in place.
      ok: false
      fix: We'll cushion your elbows so they stay comfortable during surgery.
    - who: 수술 기록
      icon: board
      en: Elbow padding checked; no direct pressure on the nerve noted.
      ok: true
    why: 의료진끼리는 정확한 임상어가 빠르고 분명해요. 하지만 환자에게 같은 말을 풀이 없이 하면 무슨 뜻인지 남지 않고 겁만 나요. 환자에게는 무엇을 해 주는지를 쉬운 말로 전해요.

### 뉘앙스 0·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-check
    - w-pad
    - w-elbow
    - w-rail
    who: 순회간호사 → 동료 간호사 · 팔 체위 확인
    icon: me
    before:
    - ''
    - Arms look fine to me from here, so let's keep moving on.
    - ''
    options:
    - Let's check the elbow padding and the rail together first.
    - Arms look fine to me from here, so let's keep moving on.
    - I'll reposition both arms my way and fill you in on it later.
    answer: Let's check the elbow padding and the rail together first.
    notes:
      Let's check the elbow padding and the rail together first.: 무엇을 볼지 이름으로 짚고 같이 하자고 해서, 눈으로 훑는 것보다 확인이 남는다.
      Arms look fine to me from here, so let's keep moving on.: 한 번 훑어보고 괜찮다고 넘겨서 눌릴 만한 자리를 실제로 확인하지 않는다.
      I'll reposition both arms my way and fill you in on it later.: 혼자 팔을 다시 놓고 나중에 알리겠다는 말이라 같이 정하는 일을 건너뛴다.
    why: 같은 팀 동료에게는 '같이 확인하자'가 부담이 적고 확인도 남아요. 눈으로 보고 괜찮다고 넘기거나, 혼자 팔을 다시 놓고 나중에 알리는 것은 안전한 방법이 아니에요.
    ko: 넘어가기 전에 팔꿈치 패딩과 난간을 같이 확인해요

### order 0 — B와 같음
지금:
  ko 척골신경 예방 4문장 순서 · why 팔이 난간에 닿는 곳을 먼저 보고, 위험한 자리라 동료에게 팔을 들어 달라고 한 뒤, 드는 동안 패딩하고, 패딩이 끝나면 다시 확인하는 순서예요. 줄마다 앞 줄을 가리키는 말이 이어져요.
  - First, I'm checking where the arm touches the rail. | 먼저 팔이 난간에 닿는 곳을 확인하고 있어요 | 확인
  - That spot is risky for the ulnar nerve, so please lift the arm. | 그 자리는 척골신경에 위험하니 팔을 들어 주세요 | 요청
  - While you hold it up, I'll pad under the elbow. | 들어 주시는 동안 팔꿈치 아래에 패딩할게요 | 패딩
  - Once it's padded, I'll look at it again. | 패딩하고 나면 다시 살펴볼게요 | 재확인

## 1. 비골신경 압박 예방 — seed 바뀜, 전부 실음
- persona: Jason Flores (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 다음 단계를 알리고 볼 것을 묻는다 · role colleague
- tagline: We're lifting the legs into lithotomy now — what should I keep an eye on?
- brief: 비골신경 압박을 예방하도록 다리를 패딩하세요.
- goals: ['비골신경 압박점을 확인한다', '다리 패딩으로 압박을 예방한다']
- keyPhrases: ['The fibular head can compress the peroneal nerve.', "Let's pad the outer knee in the stirrups.", 'No hard surface should press against the lateral leg.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 해부학에 밝음 · 압박점을 짚어 설명한다
  - 옛 tagline: In lithotomy the fibular head presses right on the peroneal nerve — let's pad and check the legs.

### 1.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The fibular head can compress the peroneal nerve.
  ko: 비골두가 비골신경을 압박할 수 있어요.
  chunks: The fibular head / can compress / the peroneal nerve / .
  goal: 1 · tag: 해부 설명 · icon: stetho
  why: can이 가능성을 말해 단정하지 않고 위험을 알려요. 신경 이름과 압박하는 뼈를 한 문장에 묶어 말해요.
  distractorsKo: ['등자 가장자리가 비골신경을 압박할 수 있어요.', '쇄석위에서는 다리가 등자에 걸쳐져요.']
  blank: compress ← ['cover', 'guide', 'compress', 'follow']
  decoy: the outer thigh
    decoy@0: the outer thigh can compress the peroneal nerve.
    decoy@1: The fibular head the outer thigh the peroneal nerve.
    decoy@2: The fibular head can compress the outer thigh.

### 1.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's pad the outer knee in the stirrups.
  ko: 등자에서 무릎 바깥쪽에 패딩할게요.
  chunks: Let's pad / the outer knee / in the stirrups / .
  goal: 2 · tag: 무릎 패딩 · icon: bandage
  why: Let's pad…는 함께 하자는 제안이에요. 부위를 outer knee로 좁히고 in the stirrups로 장면을 붙여요.
  distractorsKo: ['패딩한 뒤 등자 높이를 맞출게요.', '등자에 다리를 올리면 무릎 바깥쪽이 눌려요.']
  blank: stirrups ← ['clamps', 'drapes', 'rails', 'stirrups']
  decoy: on the boot support
    decoy@0: on the boot support the outer knee in the stirrups.
    decoy@1: Let's pad on the boot support in the stirrups.
    decoy@2: Let's pad the outer knee on the boot support.

### 1.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: No hard surface should press against the lateral leg.
  ko: 딱딱한 것이 다리 바깥쪽에 닿으면 안 돼요.
  chunks: No hard surface / should press / against / the lateral leg / .
  goal: 2 · tag: 금지 설명 · icon: shield
  why: No…should는 해선 안 되는 일을 사물 중심으로 말하는 틀이에요. lateral은 바깥쪽을 가리켜요.
  distractorsKo: ['딱딱한 것이 다리 어디에도 닿으면 안 돼요.', '등자 받침 가장자리는 딱딱한 소재예요.']
  blank: hard ← ['hard', 'dry', 'flat', 'smooth']
  decoy: No loose sheet
    decoy@0: No loose sheet should press against the lateral leg.
    decoy@1: No hard surface No loose sheet against the lateral leg.
    decoy@2: No hard surface should press No loose sheet the lateral leg.
    decoy@3: No hard surface should press against No loose sheet.

### 1.3 — B와 다른 필드: 없음
지금:
  en: I'll check both legs for any pressure points before we start.
  ko: 시작하기 전에 양쪽 다리의 압력점을 확인할게요.
  chunks: I'll check / both legs / for any pressure points / before we start / .
  goal: 1 · tag: 압력점 확인 · icon: magnify
  why: I'll check…로 내가 하겠다고 알려요. for any pressure points가 무엇을 찾는지, before we start가 때를 말해요.
  distractorsKo: ['시작하기 전에 양쪽 팔다리의 압력점을 전부 확인할게요.', '시작 전에 다리를 올리면 압력점도 달라져요.']
  blank: pressure ← ['pulse', 'pressure', 'heat', 'sweat']
  decoy: for any loose straps
    decoy@0: for any loose straps both legs for any pressure points before we start.
    decoy@1: I'll check for any loose straps for any pressure points before we start.
    decoy@2: I'll check both legs for any loose straps before we start.
    decoy@3: I'll check both legs for any pressure points for any loose straps.

### 1.4 — B와 다른 필드: 없음
지금:
  en: Let's confirm the lateral knee has enough padding on each side.
  ko: 무릎 바깥쪽 양쪽 다 패딩이 충분한지 확인할게요.
  chunks: Let's confirm / the lateral knee / has enough padding / on each side / .
  goal: 2 · tag: 양쪽 확인 · icon: check
  why: Let's confirm은 이미 한 일을 한 번 더 맞춰 보자는 말이에요. on each side로 한쪽만 보지 않는다는 점을 짚어요.
  distractorsKo: ['양쪽을 다 확인하려고 반대편으로 갈게요.', '무릎 바깥쪽은 등자에 닿기 쉬운 쪽이에요.']
  blank: padding ← ['tape', 'lotion', 'slack', 'padding']
  decoy: on the thigh strap
    decoy@0: on the thigh strap the lateral knee has enough padding on each side.
    decoy@1: Let's confirm on the thigh strap has enough padding on each side.
    decoy@2: Let's confirm the lateral knee on the thigh strap on each side.
    decoy@3: Let's confirm the lateral knee has enough padding on the thigh strap.

### 뉘앙스 1·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-outer
    - w-check
    - w-pad
    cue: '순회간호사 → 동료 간호사: 다리를 거치대에 올리는 중이다. 동료가 이미 패딩을 하고 있어서, 흐름을 끊지 않고 무릎 바깥쪽을 같이 보자고 가볍게 청한다.'
    scale:
    - Can we look at the outer knee together?
    - Check the outer knee before anything else.
    - Nobody moves until the outer knee is checked.
    answerAt: 0
    why: 무릎 바깥쪽 비골두는 뼈가 피부 가까이에 있어 비골신경이 눌리기 쉬워요. 동료가 작업 중일 때는 '같이 볼까요?'가 협조적이고, 몰아붙이지 않아도 확인은 남아요.
    example: Can we look at the outer knee together?
    exKo: 무릎 바깥쪽을 같이 봐도 될까요?

### 뉘앙스 1·1 context — B와 같음
지금:
    kind: context
    words:
    - w-stirrup
    - w-pad
    - w-pressure
    word: stirrups
    ko: 다리 거치대(등자)
    scenes:
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: Let's check the pressure where the stirrups touch the leg.
      ok: true
    - who: 수술 기록
      icon: board
      en: Lithotomy position; legs padded in stirrups, no pressure points noted.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Your legs will go in the stirrups, with the fibular head padded to protect the peroneal nerve.
      ok: false
      fix: Your legs will rest in padded supports, and we'll check that nothing presses on them.
    why: 동료에게는 신경 이름까지 짚는 임상어가 정확해요. 환자에게 같은 말을 풀이 없이 하면 알아듣지 못하고 걱정만 커져요. 환자에게는 다리가 편하게 놓이도록 하겠다는 쉬운 말이 맞아요.

### 뉘앙스 1·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-pad
    - w-hard
    - w-stirrup
    - w-outer
    who: 순회간호사 → 동료 간호사 · 다리 거치대 확인
    icon: me
    before:
    - ''
    - Legs are in the stirrups, so there's nothing more to check.
    - ''
    options:
    - I'll lower the stirrups myself; the surgeon can fix it later.
    - Let's pad the outer knee and check nothing hard touches it.
    - Legs are in the stirrups, so there's nothing more to check.
    answer: Let's pad the outer knee and check nothing hard touches it.
    notes:
      I'll lower the stirrups myself; the surgeon can fix it later.: 혼자 거치대를 바꾸고 수술팀과의 상의는 나중으로 미룬다.
      Let's pad the outer knee and check nothing hard touches it.: 패딩할 곳과 확인할 것을 함께 짚어서 동료가 같이 볼 수 있다.
      Legs are in the stirrups, so there's nothing more to check.: 다리가 올라갔다는 이유로 확인을 끝내 버려서 눌리는 곳을 보지 않는다.
    why: 다리 체위는 수술팀과 함께 정하는 일이에요. 간호사는 눌릴 만한 곳을 짚어 같이 확인하자고 말하고, 확인이 끝났다고 넘기거나 혼자 바꾸지 않아요.
    ko: 무릎 바깥쪽을 패딩하고 딱딱한 것이 닿지 않는지 봐요

### order 1 — B와 같음
지금:
  ko 비골신경 예방 4문장 순서 · why 다리를 올린 뒤 위험 자리를 살피고, 동료와 정한 다음 패딩하고 마지막에 다시 확인하는 순서예요.
  - Let me look at both knees now that the legs are up. | 다리를 올렸으니 양쪽 무릎을 볼게요 | 확인
  - The outer side presses on the nerve, so please see it too. | 바깥쪽이 신경을 누르니 같이 봐 주세요 | 공유
  - Then we'll pad that side together before we begin. | 그 쪽을 시작 전에 함께 패딩할게요 | 패딩
  - When we finish, we'll check that padding once more. | 끝나면 그 패딩을 한 번 더 확인할게요 | 재확인

## 2. 압력점 점검 — seed 바뀜, 전부 실음
- persona: Hannah Lowe (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 진행해도 되는지 묻는다 · role colleague
- tagline: They're ready to drape — can I tell them to go ahead?
- brief: 주요 압박부를 드레이프 전 모두 점검하세요.
- goals: ['주요 압박점을 체계적으로 점검한다', '패딩 상태를 확인한다']
- keyPhrases: ["Let's check all the pressure points before draping.", 'Heels, elbows, sacrum, and back of the head.', "Everything's padded and nothing's compressed."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 체계적이고 철저함 · 목록대로 점검한다
  - 옛 tagline: Before we drape, let's do a full pressure-point check — heels, elbows, sacrum, and occiput.

### 2.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's check all the pressure points before draping.
  ko: 수술포를 덮기 전에 압력점을 전부 확인할게요.
  chunks: Let's check / all the pressure points / before draping / .
  goal: 1 · tag: 사전 점검 · icon: check
  why: Let's check는 함께 확인하자는 제안이에요. all로 범위를, before draping으로 마지막 기회를 정해요.
  distractorsKo: ['압력점을 전부 확인하기 전에 시트를 반듯하게 펼게요.', '수술포를 덮으면 압력점이 보이지 않아요.']
  blank: pressure ← ['trigger', 'pivot', 'pressure', 'anchor']
  decoy: all the skin folds
    decoy@0: all the skin folds all the pressure points before draping.
    decoy@1: Let's check all the skin folds before draping.
    decoy@2: Let's check all the pressure points all the skin folds.

### 2.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Heels, elbows, sacrum, and back of the head.
  ko: 발꿈치, 팔꿈치, 엉치뼈, 그리고 뒤통수요.
  chunks: Heels, elbows, / sacrum, / and back of the head / .
  goal: 1 · tag: 부위 나열 · icon: pushpin
  why: 부위를 쉼표로 이어 말하는 짧은 나열이에요. 마지막 항목 앞에 and를 붙여 끝을 알려요.
  distractorsKo: ['눌리는 곳은 누운 자세에 따라 바뀌어요.', '바로 누우면 뼈가 튀어나온 곳에 체중이 실려요.']
  blank: back ← ['back', 'top', 'side', 'front']
  decoy: and back of the hands
    decoy@0: and back of the hands sacrum, and back of the head.
    decoy@1: Heels, elbows, and back of the hands and back of the head.
    decoy@2: Heels, elbows, sacrum, and back of the hands.
검토 B가 본 옛 값:
  en: Heels, elbows, sacrum, and back of the head.
  ko: 발꿈치, 팔꿈치, 엉치뼈, 그리고 뒤통수요.
  chunks: Heels, elbows, sacrum, / and back / of the head / .
  goal: 1 · tag: 부위 나열 · icon: pushpin
  why: 부위를 쉼표로 이어 말하는 짧은 나열이에요. 마지막 항목 앞에 and를 붙여 끝을 알려요.
  distractorsKo: ['눌리는 곳은 누운 자세에 따라 바뀌어요.', '바로 누우면 뼈가 튀어나온 곳에 체중이 실려요.']
  blank: back ← ['back', 'top', 'side', 'front']
  decoy: of the hands

### 2.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Everything's padded and nothing's compressed.
  ko: 전부 패딩됐고 눌린 곳은 없어요.
  chunks: Everything's padded / and nothing's / compressed / .
  goal: 2 · tag: 상태 보고 · icon: check
  why: Everything's…and nothing's…로 두 가지를 짝지어 한 번에 보고해요. 눌린 곳이 있는지가 핵심이에요.
  distractorsKo: ['전부 패딩됐는데 눌린 곳이 하나 보여요.', '패딩은 됐고 한 곳은 다시 봐요.']
  blank: padded ← ['stocked', 'labeled', 'cleaned', 'padded']
  decoy: nothing's wrinkled
    decoy@0: nothing's wrinkled and nothing's compressed.
    decoy@1: Everything's padded nothing's wrinkled compressed.
    decoy@2: Everything's padded and nothing's nothing's wrinkled.

### 2.3 — B와 다른 필드: 없음
지금:
  en: I'll go head to toe and note anything that looks red.
  ko: 머리부터 발끝까지 살펴보며 빨갛게 보이는 곳을 기록할게요.
  chunks: I'll go / head to toe / and note anything / that looks red / .
  goal: 1 · tag: 전신 순회 · icon: magnify
  why: I'll go…로 순서 있게 훑겠다고 알려요. head to toe는 머리부터 발끝까지라는 틀이고, note로 찾은 것을 남겨요.
  distractorsKo: ['머리부터 발끝까지 살펴보며 빨갛게 보이는 곳을 눌러 볼게요.', '머리부터 발끝까지 살펴보며 빨갛게 보이는 곳을 팀에 말해 둘게요.']
  blank: red ← ['loose', 'red', 'dirty', 'sharp']
  decoy: that looks loose
    decoy@0: that looks loose head to toe and note anything that looks red.
    decoy@1: I'll go that looks loose and note anything that looks red.
    decoy@2: I'll go head to toe that looks loose that looks red.
    decoy@3: I'll go head to toe and note anything that looks loose.

### 2.4 — B와 다른 필드: 없음
지금:
  en: Let's confirm the sacrum padding hasn't shifted.
  ko: 엉치뼈 패딩이 밀리지 않았는지 확인할게요.
  chunks: Let's confirm / the sacrum padding / hasn't shifted / .
  goal: 2 · tag: 패딩 위치 · icon: check
  why: Let's confirm…hasn't shifted로 지금 상태가 처음 놓은 자리 그대로인지 맞춰 봐요.
  distractorsKo: ['엉치뼈 패딩을 확인할 곳의 시트를 올릴게요.', '엉치뼈 패딩은 환자가 미끄러지면 밀려요.']
  blank: shifted ← ['shifted', 'torn', 'dried', 'warmed']
  decoy: the heel gel
    decoy@0: the heel gel the sacrum padding hasn't shifted.
    decoy@1: Let's confirm the heel gel hasn't shifted.
    decoy@2: Let's confirm the sacrum padding the heel gel.

### 뉘앙스 2·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-check
    - w-heel
    - w-elbow
    - w-sacrum
    - w-drape
    cue: '순회간호사 → 동료 간호사: 곧 드레이프를 덮는다. 시간이 빠듯해서 길게 끌지 않되, 빠뜨리기 쉬운 부위를 이름으로 짚는다.'
    scale:
    - Let's give everything a quick look.
    - Let's check heels, elbows, sacrum, occiput.
    - Let's stop and go over each spot slowly.
    answerAt: 1
    why: 드레이프를 덮은 뒤에는 압력점이 가려져 보기 어려워요. 빠듯할 때는 '대충 보자'도, 느리게 하나씩 따지자도 아닌, 놓치기 쉬운 부위를 이름으로 짚는 말이 가장 빠르고 정확해요.
    example: Let's check heels, elbows, sacrum, occiput before we drape.
    exKo: 수술포 덮기 전에 발꿈치, 팔꿈치, 엉치뼈, 뒤통수를 확인해요.

### 뉘앙스 2·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pressure
    - w-point
    word: pressure points
    ko: 압력점
    scenes:
    - who: 마취 전 환자에게
      icon: me
      en: Your pressure points will be assessed for tissue ischemia.
      ok: false
      fix: We'll cushion the spots that carry your weight, like your heels and lower back.
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: Let's go over the pressure points before we drape.
      ok: true
    - who: 수술 기록
      icon: board
      en: Pressure points checked and padded before draping.
      ok: true
    why: 동료끼리는 압력점이라는 말이 바로 통해요. 환자에게 '조직 허혈' 같은 말을 풀이 없이 쓰면 무슨 일을 하는지 알 수 없고 겁만 나요. 환자에게는 체중이 실리는 곳을 푹신하게 해 준다고 말해요.

### 뉘앙스 2·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-check
    - w-pressure
    - w-point
    - w-drape
    who: 순회간호사 → 동료 간호사 · 드레이프 전 점검
    icon: me
    before:
    - ''
    - I looked earlier and it's all padded, so go ahead and drape away.
    - ''
    options:
    - I looked earlier and it's all padded, so go ahead and drape away.
    - Let's pad everything thickly and just skip the final look.
    - Let's look at each pressure point again and tell the team.
    answer: Let's look at each pressure point again and tell the team.
    notes:
      I looked earlier and it's all padded, so go ahead and drape away.: 이전에 본 것을 지금 상태처럼 말해서, 덮은 뒤에 문제가 가려져도 알 수 없다.
      Let's pad everything thickly and just skip the final look.: 패딩만 늘리고 마지막 확인을 빼서, 눌린 곳이 남았는지 알 수 없다.
      Let's look at each pressure point again and tell the team.: 방금 본 것을 근거로 팀에 알리자는 말이라, 안심할 근거가 말과 함께 간다.
    why: '''다 됐다''는 말은 방금 확인한 사람이 본 것과 함께 말할 때 의미가 있어요. 드레이프 전에는 마지막으로 한 번 더 보고, 본 대로 팀에 알려요.'
    ko: 압력점을 하나씩 다시 보고 팀에 알려요

### order 2 — B와 같음
지금:
  ko 압력점 점검 4문장 순서 · why 덮기 전에 점검을 알리고, 부위를 살펴 이상을 말하고, 정리한 뒤 다시 확인하는 순서예요.
  - Before we drape, I'm going to look at every pressure point. | 덮기 전에 모든 압력점을 살펴볼게요 | 점검
  - I'll point out anything red to you right away. | 빨간 곳은 바로 알려 드릴게요 | 공유
  - Once you've seen it, we'll add padding there. | 보시는 대로 거기에 패딩을 더할게요 | 패딩
  - After we adjust it, I'll check that spot one more time. | 조정하고 나서 그 자리를 한 번 더 확인할게요 | 재확인

## 3. 각막 눈 보호 — seed 바뀜, 전부 실음
- persona: Grace Miller (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 할 일이 있는지 묻는다 · role colleague
- tagline: He's asleep now — do I need to do anything about his eyes?
- brief: 각막 손상을 막도록 눈 보호 상태를 확인하세요.
- goals: ['각막 보호 조치를 확인한다', '안구 압박을 예방한다']
- keyPhrases: ['The eyes are lubricated and taped shut.', 'We want to prevent any corneal abrasion.', 'Nothing should rest against the eyes.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline, brief, goals
  - 옛 persona: 순회간호사 · neutral · 섬세하고 조심스러움 · 조용히 확인한다
  - 옛 tagline: Eyes are taped and lubricated — we don't want any corneal abrasion during the case.
  - 옛 brief: 각막 손상을 막도록 눈을 보호하세요.
  - 옛 goals: ['각막 보호 조치를 적용한다', '안구 압박을 예방한다']

### 3.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The eyes are lubricated and taped shut.
  ko: 눈에 윤활제를 바르고 테이프로 감았어요.
  chunks: The eyes / are lubricated / and taped shut / .
  goal: 1 · tag: 눈 상태 · icon: faceWorried
  why: The eyes are…로 지금 눈이 어떤 상태인지 결과를 보고해요. 두 가지 처치를 and로 이어 말해요.
  distractorsKo: ['윤활제는 발랐는데 테이프는 아직이에요.', '눈에 윤활제를 바르고 테이프로 반만 감았어요.']
  blank: lubricated ← ['cleaned', 'rinsed', 'lubricated', 'dried']
  decoy: are slightly red
    decoy@0: are slightly red are lubricated and taped shut.
    decoy@1: The eyes are slightly red and taped shut.
    decoy@2: The eyes are lubricated are slightly red.

### 3.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: We want to prevent any corneal abrasion.
  ko: 각막 찰과상을 예방하려는 거예요.
  chunks: We want / to prevent / any corneal abrasion / .
  goal: 1 · tag: 이유 설명 · icon: shield
  why: We want to…는 목적을 부드럽게 밝히는 틀이에요. prevent any corneal…으로 막으려는 손상이 무엇인지 알려요.
  distractorsKo: ['눈가 피부 손상을 막으려는 거예요.', '눈을 깜빡이지 않으면 눈이 마르기 쉬워요.']
  blank: corneal ← ['dental', 'nasal', 'corneal', 'gastric']
  decoy: any skin irritation
    decoy@0: any skin irritation to prevent any corneal abrasion.
    decoy@1: We want any skin irritation any corneal abrasion.
    decoy@2: We want to prevent any skin irritation.

### 3.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Nothing should rest against the eyes.
  ko: 눈에 아무것도 닿아 있으면 안 돼요.
  chunks: Nothing / should rest / against the eyes / .
  goal: 2 · tag: 접촉 금지 · icon: faceWorried
  why: Nothing should…는 아무것도 하면 안 된다는 뜻을 사물 중심으로 말해요. rest against는 얹혀서 닿아 있는 상태예요.
  distractorsKo: ['안구 주변 살갗은 얇아서 자국이 쉽게 나요.', '눈에 소독액이 닿아 있으면 안 돼요.']
  blank: eyes ← ['lips', 'chin', 'cheeks', 'eyes']
  decoy: against the ears
    decoy@0: against the ears should rest against the eyes.
    decoy@1: Nothing against the ears against the eyes.
    decoy@2: Nothing should rest against the ears.
검토 B가 본 옛 값:
  en: Nothing should rest against the eyes.
  ko: 눈에 아무것도 닿아 있으면 안 돼요.
  chunks: Nothing should / rest against / the eyes / .
  goal: 2 · tag: 접촉 금지 · icon: faceWorried
  why: Nothing should…는 아무것도 하면 안 된다는 뜻을 사물 중심으로 말해요. rest against는 얹혀서 닿아 있는 상태예요.
  distractorsKo: ['안구 주변 살갗은 얇아서 자국이 쉽게 나요.', '눈에 소독액이 닿아 있으면 안 돼요.']
  blank: eyes ← ['lips', 'chin', 'cheeks', 'eyes']
  decoy: hang over

### 3.3 — B와 다른 필드: 없음
지금:
  en: Let's double-check the tape is secure before we drape.
  ko: 수술포를 덮기 전에 테이프가 잘 고정됐는지 다시 확인할게요.
  chunks: Let's double-check / the tape / is secure / before we drape / .
  goal: 1 · tag: 테이프 재확인 · icon: check
  why: double-check는 이미 확인한 것을 다시 본다는 말이에요. before we drape으로 그 시점을 정해요.
  distractorsKo: ['테이프가 한 번 풀리면 수술포가 눈꺼풀 위로 내려앉아요.', '테이프를 다시 확인하기에 앞서 눈꺼풀이 다 감겼는지 살필게요.']
  blank: secure ← ['visible', 'secure', 'clean', 'labeled']
  decoy: is clean
    decoy@0: is clean the tape is secure before we drape.
    decoy@1: Let's double-check is clean is secure before we drape.
    decoy@2: Let's double-check the tape is clean before we drape.
    decoy@3: Let's double-check the tape is secure is clean.

### 3.4 — B와 다른 필드: chunks
지금:
  en: I'll make sure nothing heavy rests on his face.
  ko: 무거운 것이 얼굴에 눌리지 않게 할게요.
  chunks: I'll make sure / nothing heavy / rests / on his face / .
  goal: 2 · tag: 얼굴 압박 · icon: faceWorried
  why: I'll make sure…는 내가 책임지고 확인하겠다고 알려요. nothing heavy rests on으로 눌림을 없애겠다고 말해요.
  distractorsKo: ['얼굴을 살핀 뒤 회로 줄을 정리할게요.', '마취 기구는 얼굴 가까이 놓일 때가 많아요.']
  blank: heavy ← ['heavy', 'wet', 'cold', 'hot']
  decoy: nothing sharp
    decoy@0: nothing sharp nothing heavy rests on his face.
    decoy@1: I'll make sure nothing sharp rests on his face.
    decoy@2: I'll make sure nothing heavy nothing sharp on his face.
    decoy@3: I'll make sure nothing heavy rests nothing sharp.
검토 B가 본 옛 값:
  en: I'll make sure nothing heavy rests on his face.
  ko: 무거운 것이 얼굴에 눌리지 않게 할게요.
  chunks: I'll make sure / nothing heavy / rests on / his face / .
  goal: 2 · tag: 얼굴 압박 · icon: faceWorried
  why: I'll make sure…는 내가 책임지고 확인하겠다고 알려요. nothing heavy rests on으로 눌림을 없애겠다고 말해요.
  distractorsKo: ['얼굴을 살핀 뒤 회로 줄을 정리할게요.', '마취 기구는 얼굴 가까이 놓일 때가 많아요.']
  blank: heavy ← ['heavy', 'wet', 'cold', 'hot']
  decoy: nothing sharp

### 뉘앙스 3·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-eye
    - w-secure
    - w-tape
    cue: '순회간호사 → 동료 간호사: 눈 보호가 이미 진행 중이다. 흐름을 끊지 않고 같이 한 번 더 확인하자고 가볍게 청한다.'
    scale:
    - Mind if we double-check the eyes together?
    - Let's double-check the eyes before we drape.
    - Nobody drapes until the eyes are checked.
    answerAt: 0
    why: 눈 보호는 이미 진행 중일 수 있어서, 같이 보자고 청하는 말이 흐름을 끊지 않으면서 확인을 남겨요. 눈을 누가 어떻게 보호하는지는 기관 지침과 팀의 역할 분담에 따라요.
    example: Mind if we double-check the eyes together?
    exKo: 눈을 같이 한 번 더 확인해도 될까요?

### 뉘앙스 3·1 context — B와 같음
지금:
    kind: context
    words:
    - w-corneal
    - w-abrasion
    - w-prevent
    word: corneal abrasion
    ko: 각막 찰과상
    scenes:
    - who: 수술 전 보호자에게
      icon: me
      en: Your husband is at risk of a corneal abrasion under general anesthesia.
      ok: false
      fix: We're protecting his eyes so they don't get scratched while he's asleep.
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: We're protecting the eyes to prevent a corneal abrasion.
      ok: true
    - who: 수술 기록
      icon: board
      en: Eye protection in place; corneal abrasion precautions followed.
      ok: true
    why: 동료에게는 각막 찰과상이라는 정확한 이름이 맞아요. 보호자에게 같은 말을 풀이 없이 쓰면 위험하다는 말만 남아 불안해져요. 보호자에게는 눈이 긁히지 않게 지키고 있다고 쉬운 말로 알려요.

### 뉘앙스 3·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-eye
    - w-tape
    - w-drape
    - w-secure
    who: 순회간호사 → 동료 간호사 · 눈 보호 확인
    icon: me
    before:
    - ''
    - The anesthesia team usually handles the eyes, so I won't look.
    - ''
    options:
    - I'll tape and lubricate the eyes myself right now.
    - Let's confirm who protects the eyes, then check them together.
    - The anesthesia team usually handles the eyes, so I won't look.
    answer: Let's confirm who protects the eyes, then check them together.
    notes:
      I'll tape and lubricate the eyes myself right now.: 누가 하는지 맞추지 않고 혼자 나서서 역할이 겹치거나 어긋날 수 있다.
      Let's confirm who protects the eyes, then check them together.: 누가 하는지 먼저 맞추고 마지막에 같이 본다. 역할도 지키고 확인도 남는다.
      The anesthesia team usually handles the eyes, so I won't look.: 맡은 팀이 있다는 이유만으로 확인하지 않아서, 빠진 곳이 있어도 잡을 사람이 없다.
    why: 눈 보호는 기관 지침과 역할 분담에 따라 누가 하는지가 다를 수 있어요. 누가 하는지 확인하고 마지막에 같이 보는 것이 서로 편하고 가장 안전해요.
    ko: 눈 보호를 누가 하는지 확인하고 같이 봐요

### order 3 — B와 다름
지금:
  ko 눈 보호 4문장 순서 · why 눈 상태를 먼저 보고하고, 둘이 각막을 지킨다고 이유를 댄 뒤, 그 보호가 유지되려면 테이프가 버텨야 하니 덮기 전에 확인하고, 테이프가 붙어 있으면 얼굴 압박을 보는 순서예요.
  - His eyes are lubricated and taped closed — I've checked them. | 눈에 윤활제가 들어가 있고 테이프로 감겨 있어요 — 확인했어요 | 보고
  - Both keep the cornea from drying out or getting scratched. | 둘 다 각막이 마르거나 긁히지 않게 해요 | 이유
  - Still, that only works if the tape holds, so I'll check it before we drape. | 다만 테이프가 버텨야 그렇게 돼서 덮기 전에 확인할게요 | 확인
  - With it holding, I'll make sure nothing presses on his face. | 붙어 있으면 얼굴에 눌리는 게 없게 할게요 | 압박
검토 B가 본 옛 order:
  ko 눈 보호 4문장 순서 · why 눈 상태를 먼저 보고하고, 둘이 각막을 지킨다고 이유를 댄 뒤, 그 보호가 유지되려면 테이프가 버텨야 하니 덮기 전에 확인하고, 테이프가 붙어 있으면 얼굴 압박을 보는 순서예요.
  - His eyes are lubricated and taped closed. | 눈에 윤활제를 넣고 테이프로 감겨 있어요 | 보고
  - Both keep the cornea from drying out or getting scratched. | 둘 다 각막이 마르거나 긁히지 않게 해요 | 이유
  - Still, that only works if the tape holds, so I'll check it before we drape. | 다만 테이프가 버텨야 그렇게 돼서 덮기 전에 확인할게요 | 확인
  - With it holding, I'll make sure nothing presses on his face. | 붙어 있으면 얼굴에 눌리는 게 없게 할게요 | 압박

## 4. 안면 압박 확인 — seed 바뀜, 전부 실음
- persona: Aaron Webb (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 괜찮은지 확인을 구한다 · role colleague
- tagline: His head's on the headrest now — does everything look okay to you?
- brief: 귀와 코의 압박 여부를 확인하세요.
- goals: ['귀와 코 압박을 확인한다', '안면 압박을 예방한다']
- keyPhrases: ["Let me make sure the ear isn't folded under.", 'The nose is clear of any pressure.', 'Nothing on the face is being pinched.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 관찰력이 좋음 · 하나씩 확인하며 말한다
  - 옛 tagline: Let me check the ears and nose aren't folded or pinched under the headrest.

### 4.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Let me make sure the ear isn't folded under.
  ko: 귀가 접혀 있지 않은지 확인할게요.
  chunks: Let me / make sure / the ear / isn't folded under / .
  goal: 1 · tag: 귀 확인 · icon: magnify
  why: Let me는 내가 하겠다고 양해를 구하는 말이에요. isn't folded under로 귀가 눌려 접힌 상태를 구체적으로 짚어요.
  distractorsKo: ['귀를 본 뒤 젤 패드를 댈게요.', '머리받침대에 눕히면 귀가 접히기 쉬워요.']
  blank: ear ← ['thumb', 'toe', 'collar', 'ear']
  decoy: isn't covered up
    decoy@0: isn't covered up make sure the ear isn't folded under.
    decoy@1: Let me isn't covered up the ear isn't folded under.
    decoy@2: Let me make sure isn't covered up isn't folded under.
    decoy@3: Let me make sure the ear isn't covered up.
검토 B가 본 옛 값:
  en: Let me make sure the ear isn't folded under.
  ko: 귀가 접혀 있지 않은지 확인할게요.
  chunks: Let me / make sure / the ear isn't / folded under / .
  goal: 1 · tag: 귀 확인 · icon: magnify
  why: Let me는 내가 하겠다고 양해를 구하는 말이에요. isn't folded under로 귀가 눌려 접힌 상태를 구체적으로 짚어요.
  distractorsKo: ['귀를 본 뒤 젤 패드를 댈게요.', '머리받침대에 눕히면 귀가 접히기 쉬워요.']
  blank: ear ← ['thumb', 'toe', 'collar', 'ear']
  decoy: covered up

### 4.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The nose is clear of any pressure.
  ko: 코에는 압력이 없어요.
  chunks: The nose / is clear / of any pressure / .
  goal: 1 · tag: 코 상태 · icon: faceWorried
  why: The nose is clear of…는 코가 지금 어떤 상태인지 짧게 보고해요. clear of는 닿는 것이 없다는 뜻이에요.
  distractorsKo: ['코에 압력이 좀 있어요.', '코 옆이 약간 눌려 보여요.']
  blank: nose ← ['chin', 'nose', 'lip', 'jaw']
  decoy: of any mask strap
    decoy@0: of any mask strap is clear of any pressure.
    decoy@1: The nose of any mask strap of any pressure.
    decoy@2: The nose is clear of any mask strap.

### 4.2 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Nothing on the face is being pinched.
  ko: 얼굴 어디도 눌려 있지 않아요.
  chunks: Nothing / on the face / is being pinched / .
  goal: 2 · tag: 얼굴 상태 · icon: faceWorried
  why: Nothing on the face…로 얼굴 전체를 한 번에 훑어 보고해요. is being pinched가 지금 눌리는 중인지를 말해요.
  distractorsKo: ['얼굴 한쪽이 조금 눌려 있어요.', '턱 옆에 자국이 조금 났어요.']
  blank: pinched ← ['pinched', 'wiped', 'shaved', 'marked']
  decoy: is being taped
    decoy@0: is being taped on the face is being pinched.
    decoy@1: Nothing is being taped is being pinched.
    decoy@2: Nothing on the face is being taped.
검토 B가 본 옛 값:
  en: Nothing on the face is being pinched.
  ko: 얼굴 어디도 눌려 있지 않아요.
  chunks: Nothing on / the face / is being pinched / .
  goal: 2 · tag: 얼굴 상태 · icon: faceWorried
  why: Nothing on the face…로 얼굴 전체를 한 번에 훑어 보고해요. is being pinched가 지금 눌리는 중인지를 말해요.
  distractorsKo: ['얼굴 한쪽이 조금 눌려 있어요.', '턱 옆에 자국이 조금 났어요.']
  blank: pinched ← ['pinched', 'wiped', 'shaved', 'marked']
  decoy: is being taped

### 4.3 — B와 다른 필드: 없음
지금:
  en: I'll check both ears for any folding under the headrest.
  ko: 머리받침대 아래에서 양쪽 귀가 접히지 않았는지 확인할게요.
  chunks: I'll check / both ears / for any folding / under the headrest / .
  goal: 1 · tag: 양쪽 귀 · icon: magnify
  why: I'll check both ears…는 하겠다고 알려요. for any folding으로 찾는 것을, under the headrest로 자리를 말해요.
  distractorsKo: ['양쪽 귀를 확인하기 전에 머리를 마취과와 같이 살짝 들게요.', '머리받침대 아래에서는 귀가 가려져서 잘 안 보여요.']
  blank: headrest ← ['table', 'screen', 'headrest', 'drape']
  decoy: under the face mask
    decoy@0: under the face mask both ears for any folding under the headrest.
    decoy@1: I'll check under the face mask for any folding under the headrest.
    decoy@2: I'll check both ears under the face mask under the headrest.
    decoy@3: I'll check both ears for any folding under the face mask.

### 4.4 — B와 다른 필드: 없음
지금:
  en: Let's confirm the nose and face are free of any pressure.
  ko: 코와 얼굴에 압력이 없는지 확인할게요.
  chunks: Let's confirm / the nose and face / are free / of any pressure / .
  goal: 2 · tag: 코와 얼굴 · icon: check
  why: Let's confirm은 함께 맞춰 보자는 말이에요. free of any pressure로 어떤 상태여야 하는지 기준을 말해요.
  distractorsKo: ['코와 얼굴을 보려고 손전등을 켤게요.', '코는 얼굴에서 가장 튀어나온 부위예요.']
  blank: pressure ← ['lotion', 'wrinkles', 'gloss', 'pressure']
  decoy: of any tubing
    decoy@0: of any tubing the nose and face are free of any pressure.
    decoy@1: Let's confirm of any tubing are free of any pressure.
    decoy@2: Let's confirm the nose and face of any tubing of any pressure.
    decoy@3: Let's confirm the nose and face are free of any tubing.

### 뉘앙스 4·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-ear
    - w-fold
    - w-headrest
    cue: '순회간호사 → 동료 간호사: 머리를 받침대에 눕힌 직후 귀가 접혀 있는 것이 보인다. 지금 바로 펴 달라고 분명하게 말한다.'
    scale:
    - The ear might be folded a little.
    - I think the ear is folded under.
    - The ear is folded under — let's fix it.
    answerAt: 2
    why: 접힌 귀가 머리 아래에 눌린 채 오래가면 피부가 상할 수 있어요. 눈에 보이는 문제는 '일지도 몰라요'보다 본 대로 분명히 말하고 '같이 고치자'로 이어야 동료가 바로 움직여요.
    example: The ear is folded under — let's fix it now.
    exKo: 귀가 접혀 있어요, 지금 바로 펴요.

### 뉘앙스 4·1 context — B와 같음
지금:
    kind: context
    words:
    - w-headrest
    - w-ear
    - w-pressure
    word: headrest
    ko: 머리받침대
    scenes:
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: Let me check the ears against the headrest first.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Your face will rest on a headrest placed to avoid facial pressure injury.
      ok: false
      fix: Your head will rest on a soft cushion, and we'll check that nothing presses on your face.
    - who: 수술 기록
      icon: board
      en: Headrest padded; ears and face free of pressure.
      ok: true
    why: 동료끼리는 얼굴 압박 손상이라는 말이 바로 통해요. 환자에게 같은 말을 풀이 없이 하면 부담스럽고 무슨 뜻인지 남지 않아요. 환자에게는 머리를 부드럽게 받치고 눌리는 곳이 없는지 살핀다고 말해요.

### 뉘앙스 4·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-ear
    - w-nose
    - w-headrest
    - w-check
    who: 순회간호사 → 동료 간호사 · 머리 위치 확인
    icon: me
    before:
    - ''
    - The ear looks okay from here, so there's no real need to touch the headrest.
    - ''
    options:
    - The ear looks okay from here, so there's no real need to touch the headrest.
    - I'll just shift the headrest sideways on my own without asking anyone first.
    - Let me look at both ears and the nose, then we'll adjust the headrest together.
    answer: Let me look at both ears and the nose, then we'll adjust the headrest together.
    notes:
      The ear looks okay from here, so there's no real need to touch the headrest.: 멀리서 본 것으로 끝내서 가려진 쪽 귀와 코는 확인하지 않는다.
      I'll just shift the headrest sideways on my own without asking anyone first.: 머리 위치를 혼자 바꿔서 마취팀과 수술팀이 함께 정하는 일을 건너뛴다.
      Let me look at both ears and the nose, then we'll adjust the headrest together.: 먼저 보고, 머리받침대는 같이 조정하자고 해서 역할을 존중하면서 확인이 남는다.
    why: 머리 위치는 마취팀·수술팀과 함께 정하는 일이에요. 간호사는 귀와 코를 확인해서 본 대로 말하고, 조정은 같이 해요.
    ko: 양쪽 귀와 코를 보고 머리받침대는 같이 조정해요

### order 4 — B와 같음
지금:
  ko 얼굴 압박 확인 4문장 순서 · why 귀와 코를 먼저 보고, 접힌 귀를 찾으면 동료에게 머리를 받쳐 달라고 한 뒤, 받치는 동안 귀를 펴고, 펴지면 코와 얼굴을 다시 확인하는 순서예요.
  - I'm looking at both ears and the nose first. | 먼저 양쪽 귀와 코를 보고 있어요 | 확인
  - This ear is folded under the headrest, so please support his head. | 이쪽 귀가 머리받침대 아래에서 접혔으니 머리를 받쳐 주세요 | 요청
  - While you support it, I'll ease the ear flat. | 받쳐 주시는 동안 귀를 조심히 펴 둘게요 | 조정
  - When it's flat, I'll check the nose and face again. | 펴지면 코와 얼굴을 다시 확인할게요 | 재확인

## 5. 보호대 패딩 적용 — seed 바뀜, 전부 실음
- persona: Melissa Tan (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 해 놓은 것을 보여 주고 묻는다 · role colleague
- tagline: I'm putting the strap on now — is it okay like this?
- brief: 보호대에 패딩을 적용해 압박을 완화하세요.
- goals: ['보호대에 패딩을 적용한다', '안전하게 고정한다']
- keyPhrases: ["I'll pad under the safety strap.", 'It should be secure but not digging in.', 'Two fingers of space under the strap.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 안전에 민감함 · 차분히 고정 상태를 확인한다
  - 옛 tagline: I'll pad under the safety strap so it holds without digging into the skin.

### 5.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I'll pad under the safety strap.
  ko: 보호대 아래에 패딩을 댈게요.
  chunks: I'll / pad under / the safety strap / .
  goal: 1 · tag: 패딩 댐 · icon: bandage
  why: I'll pad under…는 내가 하겠다고 알리는 말이에요. under로 패딩이 들어갈 위치를 정확히 말해요.
  distractorsKo: ['패딩한 뒤 보호대를 채울게요.', '보호대는 환자가 안 움직이게 잡아요.']
  blank: pad ← ['wipe', 'dry', 'pad', 'mark']
  decoy: the gel roll
    decoy@0: the gel roll pad under the safety strap.
    decoy@1: I'll the gel roll the safety strap.
    decoy@2: I'll pad under the gel roll.

### 5.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: It should be secure but not digging in.
  ko: 고정은 되어 있되 파고들면 안 돼요.
  chunks: It should be secure / but not / digging in / .
  goal: 2 · tag: 고정 기준 · icon: shield
  why: It should be…but not…은 두 조건을 대비해 기준을 말하는 틀이에요. digging in은 피부로 파고드는 상태예요.
  distractorsKo: ['고정은 되어 있되 맨살에 닿으면 안 돼요.', '보호대가 넓으면 압력이 퍼져요.']
  blank: secure ← ['visible', 'secure', 'labeled', 'clean']
  decoy: pulling up
    decoy@0: pulling up but not digging in.
    decoy@1: It should be secure pulling up digging in.
    decoy@2: It should be secure but not pulling up.

### 5.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Two fingers of space under the strap.
  ko: 보호대 아래에 손가락 두 개 들어갈 공간이요.
  chunks: Two fingers / of space / under the strap / .
  goal: 2 · tag: 여유 기준 · icon: check
  why: 길이를 나타내는 수량 표현 two fingers를 먼저 말하고, of space로 무엇의 양인지 이어요. 짧은 구로 기준만 전달해요.
  distractorsKo: ['보호대는 무릎 위로 5센티쯤 되는 자리요.', '보호대는 패딩 위로 지나가게 걸어요.']
  blank: strap ← ['strap', 'drape', 'pillow', 'board']
  decoy: under the pillow
    decoy@0: under the pillow of space under the strap.
    decoy@1: Two fingers under the pillow under the strap.
    decoy@2: Two fingers of space under the pillow.

### 5.3 — B와 다른 필드: 없음
지금:
  en: Let's pad it well so it doesn't dig into the skin.
  ko: 피부를 파고들지 않게 잘 패딩할게요.
  chunks: Let's pad it well / so it doesn't / dig into / the skin / .
  goal: 1 · tag: 파고듦 예방 · icon: bandage
  why: Let's pad it well…so it doesn't…는 이유와 결과를 이어 말해요. dig into the skin이 막으려는 일이에요.
  distractorsKo: ['패딩이 얇으면 피부에 자국이 잘 남아요.', '패딩하기에 앞서 피부를 말릴게요.']
  blank: skin ← ['sheet', 'foam', 'skin', 'rail']
  decoy: the sheet
    decoy@0: the sheet so it doesn't dig into the skin.
    decoy@1: Let's pad it well the sheet dig into the skin.
    decoy@2: Let's pad it well so it doesn't the sheet the skin.
    decoy@3: Let's pad it well so it doesn't dig into the sheet.

### 5.4 — B와 다른 필드: 없음
지금:
  en: I'll check there's enough space to slide two fingers under.
  ko: 손가락 두 개가 들어갈 만큼 여유가 있는지 확인할게요.
  chunks: I'll check / there's enough space / to slide / two fingers under / .
  goal: 2 · tag: 여유 확인 · icon: check
  why: enough space to slide…는 충분한 공간이 있는지 말하는 틀이에요. slide는 부드럽게 들어가는 움직임을 가리켜요.
  distractorsKo: ['손가락 두 개가 들어가는지 확인하고서 담요를 덮을게요.', '틈이 없으면 보호대 아래 피부가 쉽게 눌려요.']
  blank: space ← ['gauze', 'light', 'foam', 'space']
  decoy: two pads under
    decoy@0: two pads under there's enough space to slide two fingers under.
    decoy@1: I'll check two pads under to slide two fingers under.
    decoy@2: I'll check there's enough space two pads under two fingers under.
    decoy@3: I'll check there's enough space to slide two pads under.

### 뉘앙스 5·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-pad
    - w-strap
    - w-dig
    cue: '순회간호사 → 동료 간호사: 시작 직전이다. 환자가 움직이지 않게 고정은 하되, 피부를 파고들지 않게 하려고 짚어 말한다.'
    scale:
    - Let's just put the strap on and go.
    - Let's pad under it so it won't dig in.
    - Let's pad, check, recheck, and log the strap.
    answerAt: 1
    why: 안전대는 환자가 움직이지 않게 해야 하지만 단단한 가장자리가 살을 파고들면 압박 손상이 생겨요. 패딩과 '파고들지 않게'라는 목적을 함께 말하면 짧고 분명하고, 지나치게 늘어지지도 않아요.
    example: Let's pad under it so it won't dig in.
    exKo: 파고들지 않게 그 아래에 패딩을 대요.

### 뉘앙스 5·1 context — B와 같음
지금:
    kind: context
    words:
    - w-strap
    - w-safety
    - w-pad
    word: strap
    ko: 안전대(보호대)
    scenes:
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: Let's pad under the safety strap before we start.
      ok: true
    - who: 수술 기록
      icon: board
      en: Safety strap padded; skin checked under the strap.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: The strap will be cinched across your thighs, with distal circulation monitored.
      ok: false
      fix: We'll place a soft strap to keep you safe on the table, and we'll check that it's comfortable.
    why: 동료끼리는 말초 순환을 본다는 말이 정확하고 빨라요. 환자에게 같은 말을 풀이 없이 쓰면 졸라맨다는 느낌만 남아요. 환자에게는 안전하게 있도록 부드러운 띠를 두고 편한지 확인한다고 말해요.

### 뉘앙스 5·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-pad
    - w-strap
    - w-dig
    - w-secure
    who: 순회간호사 → 동료 간호사 · 안전대 적용
    icon: me
    before:
    - ''
    - The strap's on nice and tight, so I think we're good to go.
    - ''
    options:
    - Let's pad under the strap, then check it doesn't dig in.
    - If it digs in later, I'll move the strap lower on my own.
    - The strap's on nice and tight, so I think we're good to go.
    answer: Let's pad under the strap, then check it doesn't dig in.
    notes:
      Let's pad under the strap, then check it doesn't dig in.: 고정과 눌림 방지를 함께 짚고 확인으로 마무리해서, 두 목적이 다 남는다.
      If it digs in later, I'll move the strap lower on my own.: 문제가 생기면 혼자 위치를 바꾸겠다고 해서 지금 하는 확인이 빠진다.
      The strap's on nice and tight, so I think we're good to go.: 세게 고정했다는 것만 말해서 파고들거나 눌리는 곳은 확인하지 않는다.
    why: 안전대는 단단히 고정하는 것과 파고들지 않게 하는 것이 둘 다 필요해요. 패딩을 먼저 말하고 확인으로 닫으면 두 가지가 다 남아요.
    ko: 안전대 아래에 패딩을 대고 파고들지 않는지 확인해요

### order 5 — B와 같음
지금:
  ko 보호대 패딩 4문장 순서 · why 보호대가 피부에 닿는 모양을 먼저 보고, 끝이 파고들면 한 칸 풀고, 느슨해진 틈에 패딩한 뒤, 손가락 두 개로 여유를 확인하는 순서예요.
  - First, I'm checking how the strap sits on the skin. | 먼저 보호대가 피부에 닿는 모습을 확인하고 있어요 | 확인
  - The strap edge is digging in, so I'll loosen it a notch. | 보호대 끝이 파고들어서 한 칸 풀게요 | 조정
  - With it looser, I'll pad under it. | 느슨해지면 그 아래에 패딩을 댈게요 | 패딩
  - Once it's padded, I'll slide two fingers under to check. | 패딩하고 나면 손가락 두 개를 넣어 확인할게요 | 재확인

## 6. 상완신경총 견인 예방 — seed 바뀜, 전부 실음
- persona: Chloe Barnes (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 자기가 놓은 자리를 봐 달라고 한다 · role colleague
- tagline: I've set the arm on the board — how does that look to you?
- brief: 상완신경총 견인을 막도록 팔 각도를 제한하세요.
- goals: ['팔 외전 각도를 안전 범위로 제한한다', '상완신경총 견인을 예방한다']
- keyPhrases: ['Keep arm abduction under ninety degrees.', 'Over-abduction stretches the brachial plexus.', "Let's reposition the arm board a bit lower."]
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 정확하고 신중함 · 각도를 짚어 조정한다
  - 옛 tagline: Keep the arm abducted under ninety degrees so we don't stretch the brachial plexus.

### 6.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Keep arm abduction under ninety degrees.
  ko: 팔 외전 각도를 90도 미만으로 유지하세요.
  chunks: Keep / arm abduction / under ninety degrees / .
  goal: 1 · tag: 각도 지시 · icon: compass
  why: Keep…under은 한도를 넘지 않게 유지하라는 지시 틀이에요. 각도를 degrees로 구체적으로 말해요.
  distractorsKo: ['팔을 옆으로 벌릴수록 상완신경총이 당겨져요.', '팔이 몸 뒤쪽으로 처지지 않게 유지하세요.']
  blank: abduction ← ['abduction', 'rotation', 'extension', 'elevation']
  decoy: on the arm board
    decoy@0: on the arm board arm abduction under ninety degrees.
    decoy@1: Keep on the arm board under ninety degrees.
    decoy@2: Keep arm abduction on the arm board.

### 6.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Over-abduction stretches the brachial plexus.
  ko: 과도한 외전은 상완신경총을 당겨요.
  chunks: Over-abduction / stretches / the brachial plexus / .
  goal: 2 · tag: 원인 설명 · icon: bulb
  why: Over-abduction은 과도한 외전을 한 낱말로 묶은 말이에요. 주어를 원인으로 두고 stretches로 영향을 이어요.
  distractorsKo: ['어깨 지지대가 눌러도 상완신경총이 다쳐요.', '고개 돌림도 상완신경총을 당겨요.']
  blank: brachial ← ['lumbar', 'brachial', 'sacral', 'cervical']
  decoy: the shoulder joint
    decoy@0: the shoulder joint stretches the brachial plexus.
    decoy@1: Over-abduction the shoulder joint the brachial plexus.
    decoy@2: Over-abduction stretches the shoulder joint.

### 6.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's reposition the arm board a bit lower.
  ko: 팔 받침대를 조금 낮춰서 다시 놓을게요.
  chunks: Let's reposition / the arm board / a bit lower / .
  goal: 1 · tag: 받침대 조정 · icon: compass
  why: Let's reposition…a bit lower는 정도를 조금으로 줄여 부드럽게 제안해요.
  distractorsKo: ['팔 받침대를 낮추기에 앞서 팔을 받쳐 들게요.', '팔 받침대 높이는 옆에서 바로 조절돼요.']
  blank: board ← ['band', 'cuff', 'sling', 'board']
  decoy: the foot board
    decoy@0: the foot board the arm board a bit lower.
    decoy@1: Let's reposition the foot board a bit lower.
    decoy@2: Let's reposition the arm board the foot board.

### 6.3 — B와 다른 필드: chunks
지금:
  en: Let's check the arm angle is under ninety degrees.
  ko: 팔 각도가 90도 미만인지 확인할게요.
  chunks: Let's check / the arm angle / is / under ninety degrees / .
  goal: 1 · tag: 각도 확인 · icon: check
  why: Let's check…is under는 기준과 비교해 확인하자는 틀이에요. 확인 대상은 arm angle이에요.
  distractorsKo: ['팔 각도를 확인하고 나서 받침대를 잠글게요.', '팔 각도는 받침대 높이에 좌우돼요.']
  blank: angle ← ['rotation', 'angle', 'stretch', 'sling']
  decoy: the board height
    decoy@0: the board height the arm angle is under ninety degrees.
    decoy@1: Let's check the board height is under ninety degrees.
    decoy@2: Let's check the arm angle the board height under ninety degrees.
    decoy@3: Let's check the arm angle is the board height.
검토 B가 본 옛 값:
  en: Let's check the arm angle is under ninety degrees.
  ko: 팔 각도가 90도 미만인지 확인할게요.
  chunks: Let's check / the arm angle / is under / ninety degrees / .
  goal: 1 · tag: 각도 확인 · icon: check
  why: Let's check…is under는 기준과 비교해 확인하자는 틀이에요. 확인 대상은 arm angle이에요.
  distractorsKo: ['팔 각도를 확인하고 나서 받침대를 잠글게요.', '팔 각도는 받침대 높이에 좌우돼요.']
  blank: angle ← ['rotation', 'angle', 'stretch', 'sling']
  decoy: the board height

### 6.4 — B와 다른 필드: 없음
지금:
  en: I'll lower the board so we don't stretch the plexus.
  ko: 신경총이 당겨지지 않도록 받침대를 낮출게요.
  chunks: I'll lower / the board / so we don't / stretch the plexus / .
  goal: 2 · tag: 낮춤 이유 · icon: compass
  why: I'll lower…so we don't…는 하겠다고 알리고 이유를 곧바로 붙여요. stretch the plexus가 피하려는 결과예요.
  distractorsKo: ['받침대를 낮추고 나서 팔 끈을 고정할게요.', '받침대를 낮추면 팔이 몸 쪽에 가까워요.']
  blank: plexus ← ['plexus', 'muscle', 'tendon', 'sheet']
  decoy: the pillow
    decoy@0: the pillow the board so we don't stretch the plexus.
    decoy@1: I'll lower the pillow so we don't stretch the plexus.
    decoy@2: I'll lower the board the pillow stretch the plexus.
    decoy@3: I'll lower the board so we don't the pillow.

### 뉘앙스 6·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-abduction
    - w-board
    cue: '순회간호사 → 동료 간호사: 팔을 막 놓은 직후 팔 받침대가 조금 높아 보인다. 부담 주지 않고 각도를 같이 보자고 말한다.'
    scale:
    - Can we look at the arm angle together?
    - The arm angle needs fixing right away.
    - Stop — that arm board comes down now.
    answerAt: 0
    why: 팔을 너무 벌리면 상완신경총이 당겨져요. 막 놓은 직후라 동료도 같은 곳을 보고 있을 수 있으니 '같이 볼까요?'가 부드럽고, 확인은 분명히 남아요. 실제 각도와 조정은 팀 계획과 기관 지침을 따라요.
    example: Can we look at the arm angle together?
    exKo: 팔 각도를 같이 봐도 될까요?

### 뉘앙스 6·1 context — B와 같음
지금:
    kind: context
    words:
    - w-abduction
    - w-brachial
    - w-plexus
    word: abduction
    ko: 외전(팔을 옆으로 벌림)
    scenes:
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: The abduction on the left arm looks high to me.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Your arm abduction will be limited to avoid brachial plexus stretch.
      ok: false
      fix: We'll rest your arm at a comfortable angle so nothing pulls on it.
    - who: 수술 기록
      icon: board
      en: Arm abduction checked after positioning.
      ok: true
    why: 동료끼리는 외전이라는 말이 정확하고 짧아요. 환자에게 '상완신경총 견인' 같은 말을 풀이 없이 하면 무슨 뜻인지 알 수 없고 겁만 나요. 환자에게는 팔이 편한 각도로 놓이고 당겨지지 않는다고 말해요.

### 뉘앙스 6·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-abduction
    - w-board
    - w-lower
    who: 순회간호사 → 동료 간호사 · 팔 각도 확인
    icon: me
    before:
    - ''
    - That arm looks way too high — fix it before we do anything else.
    - ''
    options:
    - That arm looks way too high — fix it before we do anything else.
    - Leave it as is; we'll see how the nerve does after the case.
    - The angle looks high to me — can we lower the board together?
    answer: The angle looks high to me — can we lower the board together?
    notes:
      That arm looks way too high — fix it before we do anything else.: 명령조로 말해서 같이 정하는 분위기를 깨고 상대를 몰아세운다.
      Leave it as is; we'll see how the nerve does after the case.: 수술 뒤에 지켜보자는 말이라 지금 막을 수 있는 당김을 놓친다.
      The angle looks high to me — can we lower the board together?: 본 것을 말하고 같이 고치자고 해서, 동료의 작업을 존중하면서 바로잡는다.
    why: 팔 각도는 팀 계획과 함께 맞추는 일이에요. 본 것을 말하고 같이 낮추자고 제안하면 동료도 편하고 예방 기회도 놓치지 않아요.
    ko: 각도가 높아 보여요, 받침대를 같이 낮출까요?

### order 6 — B와 같음
지금:
  ko 견인 예방 4문장 순서 · why 팔이 벌어진 정도를 보고, 위험을 알리고, 받침대를 조정한 뒤 다시 확인하는 순서예요.
  - I'm checking how far out the arm is on the board. | 받침대 위에서 팔이 얼마나 벌어졌는지 확인하고 있어요 | 확인
  - Too far out can stretch the nerves, so I'll tell the team. | 너무 벌어지면 신경이 당겨져서 팀에 알릴게요 | 공유
  - With the team's okay, we'll bring the board down. | 팀이 동의하면 받침대를 낮출게요 | 조정
  - Once it's lower, I'll check the angle again. | 낮춰지면 각도를 다시 확인할게요 | 재확인

## 7. 장시간 압박 조직 감시 — seed 바뀜, 전부 실음
- persona: Ryan Coleman (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 남은 시간 동안 할 일을 묻는다 · role colleague
- tagline: We're still a while from closing — anything we should do in the meantime?
- brief: 장시간 수술 중 압박 조직을 주기적으로 감시하세요.
- goals: ['장시간 압박 부위를 주기적으로 감시한다', '조직 상태를 재평가한다']
- keyPhrases: ["We're past the two-hour mark — let's reassess pressure points.", 'Check the skin integrity where padding sits.', 'Any sign of blanching or redness we should note.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 지속 관찰에 성실함 · 시간을 짚으며 제안한다
  - 옛 tagline: This case is running long — let's reassess the pressure points and skin integrity now.

### 7.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: We're past the two-hour mark — let's reassess pressure points.
  ko: 두 시간이 지났으니 압력점을 다시 평가할게요.
  chunks: We're past / the two-hour mark / — let's reassess / pressure points / .
  goal: 1 · tag: 재평가 · icon: calendar
  why: We're past…는 시간이 지났다는 상태를 먼저 알려요. 대시 뒤 let's reassess로 지금 할 일을 이어 말해요.
  distractorsKo: ['압력점을 다시 평가하기에 앞서 외과의에게 알릴게요.', '수술이 길면 같은 자리 압박이 오래가요.']
  blank: pressure ← ['trigger', 'vent', 'pressure', 'pivot']
  decoy: the halfway point
    decoy@0: the halfway point the two-hour mark — let's reassess pressure points.
    decoy@1: We're past the halfway point — let's reassess pressure points.
    decoy@2: We're past the two-hour mark the halfway point pressure points.
    decoy@3: We're past the two-hour mark — let's reassess the halfway point.

### 7.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Check the skin integrity where padding sits.
  ko: 패딩이 닿은 자리의 피부 상태를 확인하세요.
  chunks: Check / the skin integrity / where padding sits / .
  goal: 2 · tag: 피부 확인 · icon: magnify
  why: 명령형 Check로 시작해 확인할 것을 곧장 말해요. where padding sits가 확인할 자리를 정해 줘요.
  distractorsKo: ['피부를 확인하고 나서 패딩을 다시 대세요.', '패딩이 닿은 자리는 피부가 오래 눌린 곳이에요.']
  blank: skin ← ['strap', 'skin', 'table', 'cable']
  decoy: where tape sits
    decoy@0: where tape sits the skin integrity where padding sits.
    decoy@1: Check where tape sits where padding sits.
    decoy@2: Check the skin integrity where tape sits.

### 7.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Any sign of blanching or redness we should note.
  ko: 하얗게 변하거나 발적이 있으면 기록해야 해요.
  chunks: Any sign / of blanching / or redness / we should note / .
  goal: 2 · tag: 이상 기록 · icon: pencil
  why: Any sign of…는 어떤 징후든 해당한다는 넓은 표현이에요. 두 징후를 or로 이어 기록 대상을 알려요.
  distractorsKo: ['눌린 자리가 빨개지는 건 압박의 신호예요.', '하얗게 변하거나 발적이 있으면 팀에 말해야 해요.']
  blank: redness ← ['itching', 'dryness', 'odor', 'redness']
  decoy: or bruising
    decoy@0: or bruising of blanching or redness we should note.
    decoy@1: Any sign or bruising or redness we should note.
    decoy@2: Any sign of blanching or bruising we should note.
    decoy@3: Any sign of blanching or redness or bruising.

### 7.3 — B와 다른 필드: 없음
지금:
  en: I'll lift the pad and look at the skin underneath.
  ko: 패드를 들어 올려 아래 피부를 살펴볼게요.
  chunks: I'll lift / the pad / and look / at the skin underneath / .
  goal: 2 · tag: 패드 아래 · icon: magnify
  why: I'll lift…and look at…으로 두 동작을 이어 말해요. underneath가 직접 볼 위치를 알려요.
  distractorsKo: ['패드를 들어 올리기 전에 자세를 훑어볼게요.', '패드 아래 피부는 눌리면 땀이 쉽게 차요.']
  blank: underneath ← ['above', 'beside', 'underneath', 'opposite']
  decoy: the drape
    decoy@0: the drape the pad and look at the skin underneath.
    decoy@1: I'll lift the drape and look at the skin underneath.
    decoy@2: I'll lift the pad the drape at the skin underneath.
    decoy@3: I'll lift the pad and look the drape.

### 7.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Let's note the time and reassess again at the next pause.
  ko: 시간을 기록하고 다음 쉬는 틈에 다시 평가할게요.
  chunks: Let's note / the time / and reassess again / at the next pause / .
  goal: 1 · tag: 시간 기록 · icon: calendar
  why: Let's note…and reassess again…으로 기록과 재평가를 한 문장에 묶어요. at the next pause가 다음 시점을 팀의 흐름에 맞춰 잡아요.
  distractorsKo: ['시간을 기록하려고 모니터 시계를 볼게요.', '소견을 기록하고 다음 쉬는 틈에 다시 평가할게요.']
  blank: time ← ['time', 'date', 'order', 'code']
  decoy: the pulse
    decoy@0: the pulse the time and reassess again at the next pause.
    decoy@1: Let's note the pulse and reassess again at the next pause.
    decoy@2: Let's note the time the pulse at the next pause.
    decoy@3: Let's note the time and reassess again the pulse.
검토 B가 본 옛 값:
  en: Let's note the time and reassess again in an hour.
  ko: 시간을 기록하고 한 시간 뒤에 다시 평가할게요.
  chunks: Let's note / the time / and reassess again / in an hour / .
  goal: 1 · tag: 시간 기록 · icon: calendar
  why: Let's note…and reassess again…으로 기록과 재평가를 한 문장에 묶어요. in an hour가 다음 시점을 알려요.
  distractorsKo: ['시간을 기록하려고 모니터 시계를 볼게요.', '소견을 기록하고 한 시간 뒤에 다시 평가할게요.']
  blank: time ← ['time', 'date', 'order', 'code']
  decoy: the pulse

### 뉘앙스 7·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-reassess
    - w-pressure
    - w-point
    cue: '순회간호사 → 동료 간호사: 수술이 길어지고 있다. 집도의가 집중하는 중이라 흐름을 끊지 않고, 압력점을 곧 다시 보자고 말한다.'
    scale:
    - We could look at the padding sometime.
    - Let's reassess the pressure points soon.
    - Everyone stop — reassess the pressure points.
    answerAt: 1
    why: 재평가 시점과 간격은 기관 정책과 수술 진행에 따라 정해져요. 집도 중이면 방해가 적은 때를 골라 곧 하자고 말하는 것이 자연스러워요. 이미 눌린 흔적이 보이면 기다리지 않고 바로 말해요.
    example: Let's reassess the pressure points soon.
    exKo: 곧 압력점을 다시 평가해요.

### 뉘앙스 7·1 context — B와 같음
지금:
    kind: context
    words:
    - w-reassess
    - w-pressure
    - w-point
    word: reassess
    ko: 재평가하다
    scenes:
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: Let's reassess the pressure points at the next pause.
      ok: true
    - who: 수술 기록
      icon: board
      en: Pressure points reassessed; skin intact under the padding.
      ok: true
    - who: 대기실 보호자에게
      icon: me
      en: We reassess his pressure points regularly to rule out tissue ischemia.
      ok: false
      fix: We keep checking that nothing is pressing on his skin during the long surgery.
    why: 동료끼리는 재평가한다는 말이 정확하고 짧아요. 보호자에게 '조직 허혈을 배제한다'는 식으로 풀이 없이 말하면 겁만 나고 무슨 일인지 알 수 없어요. 보호자에게는 눌리는 곳이 없는지 계속 본다고 쉬운 말로 알려요.

### 뉘앙스 7·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-reassess
    - w-pressure
    - w-point
    - w-pad
    - w-check
    who: 순회간호사 → 동료 간호사 · 장시간 수술 중
    icon: me
    before:
    - ''
    - We've been in here a while, but I'm sure the padding is probably still fine.
    - ''
    options:
    - Let's tell the team we're reassessing pressure points, then check them.
    - I'll turn him to a new position and tell the surgeon later.
    - We've been in here a while, but I'm sure the padding is probably still fine.
    answer: Let's tell the team we're reassessing pressure points, then check them.
    notes:
      Let's tell the team we're reassessing pressure points, then check them.: 팀에 알리고 확인해서 흐름을 깨지 않으면서 실제로 본다.
      I'll turn him to a new position and tell the surgeon later.: 혼자 자세를 바꾸고 나중에 알린다는 말이라 수술 중 체위를 함께 정하는 일을 건너뛴다.
      We've been in here a while, but I'm sure the padding is probably still fine.: '''아마 괜찮다''고 짐작만 해서 눌린 곳이 있어도 알 수 없다.'
    why: 오래 걸리는 수술에서는 짐작이 아니라 실제로 보는 것이 중요해요. 팀에 알리고 확인하면 흐름도 지키고 압박도 놓치지 않아요. 체위를 바꾸는 일은 집도의·마취팀과 함께 정해요.
    ko: 압력점을 다시 평가한다고 팀에 알리고 확인해요

### order 7 — B와 같음
지금:
  ko 장시간 압박 4문장 순서 · why 패드 아래를 사정하고, 바꾸기 전에 팀에 알리고, 조정한 뒤 기록하는 순서예요.
  - I'm lifting each pad to look at the skin under it. | 패드마다 들어 올려 아래 피부를 보고 있어요 | 사정
  - Before we change anything, I'll tell the team what I see. | 바꾸기 전에 보이는 것을 팀에 알릴게요 | 공유
  - After that, we'll adjust anything that needs it. | 그다음 필요한 곳을 조정할게요 | 조정
  - When it's done, I'll chart what we found and changed. | 끝나면 확인한 것과 바꾼 것을 기록할게요 | 기록

## 8. 복와위 안면 부종 — seed 바뀜, 전부 실음
- persona: Nicole Ward (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 계속 볼 것을 묻는다 · role colleague
- tagline: He's prone now and they've started — anything I should keep watching?
- brief: 복와위에서 안면 부종과 안구 압박을 감시하세요.
- goals: ['복와위 안면 부종을 감시한다', '안구 압박을 반복 확인한다']
- keyPhrases: ['In prone, we watch closely for facial edema.', 'Confirm the eyes are free of any pressure.', 'Let me recheck the headrest position.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 위험 인식이 높음 · 주의 깊게 확인한다
  - 옛 tagline: In prone, the face is dependent — let's confirm the eyes are clear and watch for facial edema.

### 8.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: In prone, we watch closely for facial edema.
  ko: 복와위에서는 안면 부종을 주의 깊게 살펴봐요.
  chunks: In prone, / we watch closely / for facial edema / .
  goal: 1 · tag: 복와위 감시 · icon: monitor
  why: In prone은 복와위라는 조건을 먼저 깔아요. watch closely for…로 무엇을 눈여겨보는지 말해요.
  distractorsKo: ['머리를 낮춘 자세에서는 안면 부종을 주의 깊게 살펴봐요.', '얼굴 부종은 눈 주위에서 먼저 나타나요.']
  blank: facial ← ['nasal', 'lung', 'facial', 'calf']
  decoy: for tube kinks
    decoy@0: for tube kinks we watch closely for facial edema.
    decoy@1: In prone, for tube kinks for facial edema.
    decoy@2: In prone, we watch closely for tube kinks.

### 8.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Confirm the eyes are free of any pressure.
  ko: 눈에 압박이 없는지 확인하세요.
  chunks: Confirm / the eyes are free / of any pressure / .
  goal: 2 · tag: 눈 압박 · icon: faceWorried
  why: 명령형 Confirm으로 시작해 해야 할 확인을 바로 말해요. free of any pressure가 눈의 정상 상태예요.
  distractorsKo: ['눈을 본 다음 시각을 적으세요.', '눈 압박은 시력과 관련될 수 있어요.']
  blank: eyes ← ['lips', 'eyes', 'jaw', 'chin']
  decoy: of any dust
    decoy@0: of any dust the eyes are free of any pressure.
    decoy@1: Confirm of any dust of any pressure.
    decoy@2: Confirm the eyes are free of any dust.

### 8.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let me recheck the headrest position.
  ko: 머리받침대 위치를 다시 확인할게요.
  chunks: Let me / recheck / the headrest position / .
  goal: 2 · tag: 받침대 재확인 · icon: magnify
  why: Let me는 내가 하겠다고 양해를 구해요. recheck는 다시 확인한다는 한 낱말이에요.
  distractorsKo: ['다시 확인하려고 수술포 끝을 들게요.', '머리받침대는 이마와 턱을 받쳐요.']
  blank: headrest ← ['foot board', 'IV pole', 'head light', 'headrest']
  decoy: the arm board position
    decoy@0: the arm board position recheck the headrest position.
    decoy@1: Let me the arm board position the headrest position.
    decoy@2: Let me recheck the arm board position.

### 8.3 — B와 다른 필드: 없음
지금:
  en: His face looks a little swollen since we turned him prone.
  ko: 복와위로 돌린 뒤로 얼굴이 조금 부어 보여요.
  chunks: His face looks / a little swollen / since we turned him / prone / .
  goal: 1 · tag: 얼굴 부종 · icon: faceWorried
  why: looks a little swollen은 보이는 대로 말하는 표현이에요. since we turned him prone으로 변화가 생긴 때를 짚어요.
  distractorsKo: ['복와위로 돌린 뒤로 얼굴이 많이 부어 보여요.', '복와위로 돌린 뒤로 눈 주위가 조금 부어 보여요.']
  blank: swollen ← ['swollen', 'pale', 'flushed', 'dry']
  decoy: a bit pale
    decoy@0: a bit pale a little swollen since we turned him prone.
    decoy@1: His face looks a bit pale since we turned him prone.
    decoy@2: His face looks a little swollen a bit pale prone.
    decoy@3: His face looks a little swollen since we turned him a bit pale.

### 8.4 — B와 다른 필드: 없음
지금:
  en: I'll check the eyes again and confirm nothing is pressing on them.
  ko: 눈을 다시 확인하고 아무것도 눌리지 않는지 볼게요.
  chunks: I'll check the eyes again / and confirm / nothing is pressing / on them / .
  goal: 2 · tag: 눈 재확인 · icon: check
  why: I'll check…again and confirm…으로 확인을 두 단계로 말해요. nothing is pressing on them이 확인할 내용이에요.
  distractorsKo: ['양쪽 눈을 다시 확인하고 얼굴 어디도 눌리지 않는지 볼게요.', '눈을 누르는 것이 있으면 시력에 문제가 생겨요.']
  blank: eyes ← ['ears', 'lips', 'eyes', 'arms']
  decoy: on the headrest
    decoy@0: on the headrest and confirm nothing is pressing on them.
    decoy@1: I'll check the eyes again on the headrest nothing is pressing on them.
    decoy@2: I'll check the eyes again and confirm on the headrest on them.
    decoy@3: I'll check the eyes again and confirm nothing is pressing on the headrest.

### 뉘앙스 8·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-eye
    - w-pressure
    - w-check
    cue: '순회간호사 → 동료 간호사: 엎드린 자세로 돌린 뒤 얼굴이 부어 보이고 눈이 신경 쓰인다. 눈 압박부터 지금 확인하자고 분명히 말한다.'
    scale:
    - The face looks a bit puffy.
    - Let's keep an eye on the face.
    - Let's check the eyes for pressure now.
    answerAt: 2
    why: 엎드린 자세에서는 얼굴이 아래로 향해 부기가 생기기 쉽고, 눈이 눌리는지는 가장 먼저 볼 일이에요. 부기를 본 대로 말하는 데서 그치지 말고 '눈 압박부터 확인'이라는 행동까지 말해야 동료가 바로 움직여요. 머리 위치 조정은 마취팀과 함께 해요.
    example: Let's check the eyes for pressure now.
    exKo: 지금 눈이 눌리는지 확인해요.

### 뉘앙스 8·1 context — B와 같음
지금:
    kind: context
    words:
    - w-swollen
    - w-face
    - w-prone
    word: swollen
    ko: 부어 있는
    scenes:
    - who: 대기실 보호자에게
      icon: me
      en: His face is swollen from dependent edema in the prone position.
      ok: false
      fix: His face is a little puffy from lying face down, and we're watching it closely.
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: His face looks swollen since we turned him prone.
      ok: true
    - who: 수술 기록
      icon: board
      en: Face noted as swollen after prone positioning; eyes free of pressure.
      ok: true
    why: 동료끼리는 '의존성 부종' 같은 말이 정확해요. 보호자에게 풀이 없이 쓰면 심각한 병명처럼 들려 불안만 커져요. 보호자에게는 엎드려 있어서 조금 부었고 계속 본다고 쉬운 말로 알려요.

### 뉘앙스 8·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-swollen
    - w-eye
    - w-prone
    - w-check
    who: 순회간호사 → 동료 간호사 · 엎드린 자세
    icon: me
    before:
    - ''
    - He's just a little swollen, which is normal when patients are prone like this.
    - ''
    options:
    - He's just a little swollen, which is normal when patients are prone like this.
    - His face looks swollen — I'll check the eyes and tell the anesthesia team.
    - I'll turn his head to one side myself to take the pressure off the eyes.
    answer: His face looks swollen — I'll check the eyes and tell the anesthesia team.
    notes:
      He's just a little swollen, which is normal when patients are prone like this.: 정상이라고 단정해서 눈이 눌리는지 확인하는 일을 건너뛴다.
      His face looks swollen — I'll check the eyes and tell the anesthesia team.: 본 것을 말하고 눈을 확인한 뒤 머리 위치를 맡는 팀에 알린다.
      I'll turn his head to one side myself to take the pressure off the eyes.: 혼자 머리 방향을 바꾸겠다는 말이라 기도와 위치를 책임지는 팀과 함께 정하는 일을 건너뛴다.
    why: 엎드린 자세에서는 머리 위치가 기도와 눈에 영향을 주기 때문에 마취팀과 함께 정해요. 간호사는 본 것을 말하고 눈을 확인해 알려요.
    ko: 얼굴이 부어 보여서 눈을 확인하고 마취팀에 알릴게요

### order 8 — B와 같음
지금:
  ko 복와위 얼굴 4문장 순서 · why 얼굴과 눈을 살피고, 위험을 알리고, 조정한 뒤 다시 확인하는 순서예요.
  - I'm checking his face and eyes for swelling or pressure. | 부종이나 압박이 있는지 얼굴과 눈을 확인하고 있어요 | 확인
  - That can threaten his vision, so I'm telling the team now. | 시력을 위협할 수 있어서 지금 팀에 알려요 | 공유
  - Together we'll adjust the headrest to take pressure off. | 함께 머리받침대를 조정해 압박을 덜어 줄게요 | 조정
  - After that, I'll check his eyes again. | 그다음 눈을 다시 확인할게요 | 재확인

## 9. 천골·발꿈치 욕창 위험 — seed 바뀜, 전부 실음
- persona: Brandon Kelly (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 어디서 시작할지 묻는다 · role colleague
- tagline: He'll be flat on his back for a long one — where should I start?
- brief: 천골과 발꿈치의 압박성 손상을 예방하세요.
- goals: ['천골·발꿈치 압박을 완화한다', '욕창 위험을 예방한다']
- keyPhrases: ['The sacrum and heels are high-risk pressure areas.', "Let's float the heels off the surface.", 'Add padding under the sacrum.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 예방에 적극적 · 조치를 제안하며 말한다
  - 옛 tagline: The sacrum and heels take the most pressure supine — let's float the heels off the bed.

### 9.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The sacrum and heels are high-risk pressure areas.
  ko: 엉치뼈와 발꿈치는 압박 위험이 높은 부위예요.
  chunks: The sacrum and heels / are high-risk / pressure areas / .
  goal: 1 · tag: 고위험 부위 · icon: pushpin
  why: The sacrum and heels are…로 두 부위를 묶어 한 문장으로 위험을 알려요. high-risk는 위험이 높다는 형용사예요.
  distractorsKo: ['엉치뼈와 발꿈치는 패딩을 더 대야 하는 부위예요.', '발꿈치는 뼈가 바로 밑에 닿아 있어요.']
  blank: heels ← ['heels', 'ribs', 'wrists', 'thumbs']
  decoy: The elbows and ears
    decoy@0: The elbows and ears are high-risk pressure areas.
    decoy@1: The sacrum and heels The elbows and ears pressure areas.
    decoy@2: The sacrum and heels are high-risk The elbows and ears.

### 9.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's float the heels off the surface.
  ko: 발꿈치를 바닥에서 띄울게요.
  chunks: Let's float / the heels / off the surface / .
  goal: 1 · tag: 발꿈치 띄우기 · icon: bandage
  why: Let's float는 함께 띄우자는 제안이에요. off the surface가 바닥에서 떨어지게 한다는 뜻이에요.
  distractorsKo: ['띄운 다음 무릎을 살짝 굽힐게요.', '띄우면 압력이 줄어요.']
  blank: heels ← ['toes', 'fingers', 'thumbs', 'heels']
  decoy: the sheets
    decoy@0: the sheets the heels off the surface.
    decoy@1: Let's float the sheets off the surface.
    decoy@2: Let's float the heels the sheets.

### 9.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Add padding under the sacrum.
  ko: 엉치뼈 아래에 패딩을 추가하세요.
  chunks: Add padding / under / the sacrum / .
  goal: 2 · tag: 패딩 추가 · icon: bandage
  why: Add padding은 동사로 바로 시작하는 명령형이에요. under the sacrum이 패딩을 놓을 위치예요.
  distractorsKo: ['추가하고 나면 밀리지 않게 고정하세요.', '엉치뼈는 누우면 오래 눌려요.']
  blank: sacrum ← ['ribs', 'sacrum', 'wrists', 'scalp']
  decoy: the calves
    decoy@0: the calves under the sacrum.
    decoy@1: Add padding the calves the sacrum.
    decoy@2: Add padding under the calves.

### 9.3 — B와 다른 필드: chunks
지금:
  en: I'll check the sacrum and heels for any early skin breakdown.
  ko: 엉치뼈와 발꿈치에 초기 피부 손상이 있는지 확인할게요.
  chunks: I'll check / the sacrum and heels / for / any early skin breakdown / .
  goal: 2 · tag: 피부 확인 · icon: magnify
  why: I'll check…for any early skin breakdown으로 무엇을 찾는지 정확히 알려요. early가 초기라는 점을 짚어요.
  distractorsKo: ['엉치뼈와 발꿈치를 확인하고 나서 결과를 적을게요.', '초기 피부 손상은 붉은 자국으로 시작할 때가 많아요.']
  blank: skin ← ['padding', 'sheet', 'gel', 'skin']
  decoy: the shoulders and hips
    decoy@0: the shoulders and hips the sacrum and heels for any early skin breakdown.
    decoy@1: I'll check the shoulders and hips for any early skin breakdown.
    decoy@2: I'll check the sacrum and heels the shoulders and hips any early skin breakdown.
    decoy@3: I'll check the sacrum and heels for the shoulders and hips.
검토 B가 본 옛 값:
  en: I'll check the sacrum and heels for any early skin breakdown.
  ko: 엉치뼈와 발꿈치에 초기 피부 손상이 있는지 확인할게요.
  chunks: I'll check / the sacrum and heels / for any early / skin breakdown / .
  goal: 2 · tag: 피부 확인 · icon: magnify
  why: I'll check…for any early skin breakdown으로 무엇을 찾는지 정확히 알려요. early가 초기라는 점을 짚어요.
  distractorsKo: ['엉치뼈와 발꿈치를 확인하고 나서 결과를 적을게요.', '초기 피부 손상은 붉은 자국으로 시작할 때가 많아요.']
  blank: skin ← ['padding', 'sheet', 'gel', 'skin']
  decoy: the shoulders and hips

### 9.4 — B와 다른 필드: 없음
지금:
  en: Let's add extra padding to lower the pressure at the sacrum.
  ko: 엉치뼈 압력을 줄이도록 패딩을 더 추가할게요.
  chunks: Let's add / extra padding / to lower / the pressure at the sacrum / .
  goal: 1 · tag: 패딩 보강 · icon: bandage
  why: Let's add extra…to lower…로 하는 일과 목적을 이어 말해요. extra는 이미 있는 것에 더한다는 뜻이에요.
  distractorsKo: ['패딩을 더 추가한 다음 엉치뼈 피부를 다시 살필게요.', '패딩이 두꺼우면 엉치뼈 압력이 넓게 퍼져요.']
  blank: sacrum ← ['scalp', 'wrist', 'sacrum', 'ear']
  decoy: the pressure at the toes
    decoy@0: the pressure at the toes extra padding to lower the pressure at the sacrum.
    decoy@1: Let's add the pressure at the toes to lower the pressure at the sacrum.
    decoy@2: Let's add extra padding the pressure at the toes the pressure at the sacrum.
    decoy@3: Let's add extra padding to lower the pressure at the toes.

### 뉘앙스 9·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-float
    - w-heel
    - w-sacrum
    - w-pad
    cue: '순회간호사 → 동료 간호사: 눕힌 자세에서 엉치뼈와 발꿈치가 가장 눌린다. 막연히 조심하자는 말이 아니라 무엇을 할지 말한다.'
    scale:
    - Let's be gentle with the heels and sacrum.
    - Let's float the heels and pad the sacrum.
    - Let's rebuild the whole bed setup from scratch.
    answerAt: 1
    why: 발꿈치는 매트에서 띄우고 엉치뼈 밑에는 패딩을 대는 것이 압박을 줄이는 대표적인 조치예요. '조심하자'는 행동이 담기지 않고, 처음부터 다시 꾸미자는 말은 흐름과 시간을 깨요. 구체적인 조치를 짧게 말해요.
    example: Let's float the heels and pad the sacrum.
    exKo: 발꿈치를 띄우고 엉치뼈에 패딩을 대요.

### 뉘앙스 9·1 context — B와 같음
지금:
    kind: context
    words:
    - w-heel
    - w-surface
    - w-pressure
    word: heels
    ko: 발꿈치
    scenes:
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: Let's float the heels off the bed.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Your heels will be offloaded to prevent tissue breakdown.
      ok: false
      fix: We'll rest your heels on a soft pillow so nothing presses on them.
    - who: 수술 기록
      icon: board
      en: Heels floated; sacral padding in place.
      ok: true
    why: 동료끼리는 '띄운다', '하중을 덜다' 같은 말이 정확해요. 환자에게 '조직 손상을 예방한다'는 식으로 풀이 없이 말하면 알아듣기 어렵고 걱정만 늘어요. 환자에게는 푹신한 베개에 올려 눌리지 않게 한다고 말해요.

### 뉘앙스 9·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-float
    - w-heel
    - w-sacrum
    - w-pad
    - w-skin
    who: 순회간호사 → 동료 간호사 · 누운 자세 점검
    icon: me
    before:
    - ''
    - Heels and sacrum are the same for everyone — nothing special.
    - ''
    options:
    - Let's pad everything thickly and skip checking the skin.
    - Heels and sacrum are the same for everyone — nothing special.
    - Let's float the heels, pad the sacrum, and look at the skin.
    answer: Let's float the heels, pad the sacrum, and look at the skin.
    notes:
      Let's pad everything thickly and skip checking the skin.: 패딩만 늘리고 피부 확인을 빼서 이미 눌린 곳이 있어도 알 수 없다.
      Heels and sacrum are the same for everyone — nothing special.: 특별할 것 없다고 넘겨서 이 부위가 눌리기 쉬운 곳이라는 점을 놓친다.
      Let's float the heels, pad the sacrum, and look at the skin.: 조치 두 가지에 피부 확인까지 짚어서 예방과 확인이 같이 남는다.
    why: 엉치뼈와 발꿈치는 눌리기 쉬운 부위라서 예방 조치와 피부 확인을 함께 말해야 해요. 패딩만 두껍게 하고 보지 않으면 눌린 흔적을 놓쳐요.
    ko: 발꿈치를 띄우고 엉치뼈에 패딩을 대고 피부를 봐요

### order 9 — B와 같음
지금:
  ko 천골·발꿈치 4문장 순서 · why 위험 부위를 먼저 보고, 둘 다 위험이 높아 보호가 더 필요하다고 이유를 댄 뒤, 그 보호로 지금 발꿈치를 띄우고 엉치뼈에 패딩하고, 마지막에 피부를 다시 확인하는 순서예요.
  - I'm looking at the sacrum and heels first. | 먼저 엉치뼈와 발꿈치를 보고 있어요 | 확인
  - Both are high-risk, so they need more protection. | 둘 다 위험이 높아서 보호를 더 해야 해요 | 이유
  - That means floating the heels and padding the sacrum now. | 그래서 지금 발꿈치를 띄우고 엉치뼈에 패딩할게요 | 조정
  - After that, I'll check the skin there once more. | 그다음 거기 피부를 한 번 더 확인할게요 | 재확인

## 10. 팔 외전 각도 제한 — seed 바뀜, 전부 실음
- persona: Tara Nguyen (신규 순회간호사) · mood neutral · 성실하지만 경험이 적음 · 다음 단계로 가도 되는지 묻는다 · role colleague
- tagline: I've set up the arm board — okay to start draping?
- brief: 팔 외전 각도를 안전 범위로 관리하세요.
- goals: ['팔 외전 각도를 안전 범위로 조정한다', '신경 견인을 예방한다']
- keyPhrases: ['That abduction looks over ninety degrees.', "Let's bring the arm board down a notch.", 'We want to avoid stretching the nerve.']
- 바뀐 seed 필드: persona.sub, persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 세심하고 정확함 · 각도를 확인하며 조정한다
  - 옛 tagline: The arm board is a little high — let's bring the abduction back under ninety to be safe.

### 10.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: That abduction looks over ninety degrees.
  ko: 외전 각도가 90도를 넘어 보여요.
  chunks: That abduction / looks over / ninety degrees / .
  goal: 1 · tag: 각도 보고 · icon: compass
  why: That abduction은 눈앞의 자세를 가리켜요. looks over는 보기에 넘는다는 판단을 조심스럽게 말해요.
  distractorsKo: ['외전은 팔을 옆으로 벌리는 거예요.', '외전 각도가 90도를 한참 넘어 보여요.']
  blank: abduction ← ['abduction', 'tilt', 'stretch', 'bend']
  decoy: That rotation
    decoy@0: That rotation looks over ninety degrees.
    decoy@1: That abduction That rotation ninety degrees.
    decoy@2: That abduction looks over That rotation.

### 10.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's bring the arm board down a notch.
  ko: 팔 받침대를 한 칸 낮출게요.
  chunks: Let's bring / the arm board / down a notch / .
  goal: 1 · tag: 받침대 낮춤 · icon: compass
  why: Let's bring…down은 함께 내리자는 제안이에요. a notch가 눈금 한 칸 정도의 작은 정도예요.
  distractorsKo: ['내리려고 잠금을 풀게요.', '팔 받침대는 레일에 끼워서 써요.']
  blank: arm ← ['foot', 'arm', 'head', 'side']
  decoy: the foot board
    decoy@0: the foot board the arm board down a notch.
    decoy@1: Let's bring the foot board down a notch.
    decoy@2: Let's bring the arm board the foot board.

### 10.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: We want to avoid stretching the nerve.
  ko: 신경이 당겨지지 않게 하려는 거예요.
  chunks: We want / to avoid stretching / the nerve / .
  goal: 2 · tag: 이유 설명 · icon: bulb
  why: We want to avoid…는 피하고 싶은 일을 목적으로 밝혀요. stretching the nerve가 피할 일이에요.
  distractorsKo: ['어깨 관절이 상하지 않게 하려는 거예요.', '오래 벌려 두면 어깨 쪽이 당겨져요.']
  blank: nerve ← ['wire', 'strap', 'nerve', 'glove']
  decoy: the shoulder
    decoy@0: the shoulder to avoid stretching the nerve.
    decoy@1: We want the shoulder the nerve.
    decoy@2: We want to avoid stretching the shoulder.

### 10.3 — B와 다른 필드: 없음
지금:
  en: Let's check the abduction angle before we drape.
  ko: 수술포를 덮기 전에 외전 각도를 확인할게요.
  chunks: Let's check / the abduction angle / before we drape / .
  goal: 1 · tag: 각도 사전 확인 · icon: check
  why: Let's check…before we drape로 함께 확인하자고 하며 때를 정해요. abduction angle은 팔이 벌어진 정도예요.
  distractorsKo: ['수술포를 덮으면 외전 각도를 보기 어려워요.', '수술포를 덮기 전에 두 팔 각도를 모두 확인할게요.']
  blank: angle ← ['height', 'angle', 'wedge', 'splint']
  decoy: with the arm board
    decoy@0: with the arm board the abduction angle before we drape.
    decoy@1: Let's check with the arm board before we drape.
    decoy@2: Let's check the abduction angle with the arm board.

### 10.4 — B와 다른 필드: 없음
지금:
  en: I'll lower the board a bit more to protect the nerve.
  ko: 신경을 보호하도록 받침대를 조금 더 낮출게요.
  chunks: I'll lower / the board / a bit more / to protect the nerve / .
  goal: 2 · tag: 추가 낮춤 · icon: compass
  why: I'll lower…a bit more는 이미 낮춘 것을 조금 더 낮춘다는 뜻이에요. to protect the nerve가 이유예요.
  distractorsKo: ['받침대를 조금 더 낮추고 나면 각도를 잴게요.', '받침대를 낮추면 팔이 어깨 아래로 내려와요.']
  blank: board ← ['pad', 'cart', 'rail', 'board']
  decoy: to clear the rail
    decoy@0: to clear the rail the board a bit more to protect the nerve.
    decoy@1: I'll lower to clear the rail a bit more to protect the nerve.
    decoy@2: I'll lower the board to clear the rail to protect the nerve.
    decoy@3: I'll lower the board a bit more to clear the rail.

### 뉘앙스 10·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-board
    - w-lower
    - w-abduction
    cue: '순회간호사 → 동료 간호사: 수술포를 덮기 직전에 팔 받침대가 높은 것이 보인다. 망설이지 않고 바로 낮추자고 분명히 말한다.'
    scale:
    - The board might be a little high.
    - I think the board should come down.
    - The board's too high — let's lower it.
    answerAt: 2
    why: 덮고 나면 각도를 보기 어려워서, 보이는 지금 분명히 말하는 것이 가장 쉬워요. '일지도 몰라요'나 '내려야 할 것 같아요'는 동료가 그냥 지나칠 수 있고, '낮추자'는 바로 움직이게 해요. 실제 조정은 팀과 함께 해요.
    example: The board's too high — let's lower it before we drape.
    exKo: 받침대가 너무 높아요, 수술포 덮기 전에 낮춰요.

### 뉘앙스 10·1 context — B와 같음
지금:
    kind: context
    words:
    - w-board
    - w-abduction
    word: arm board
    ko: 팔 받침대
    scenes:
    - who: 순회간호사 → 동료 간호사
      icon: me
      en: The arm board is a notch too high.
      ok: true
    - who: 수술 기록
      icon: board
      en: Arm board lowered; angle rechecked before draping.
      ok: true
    - who: 마취 전 환자에게
      icon: me
      en: Your arm board will be lowered to prevent brachial plexus traction.
      ok: false
      fix: We'll rest your arm at a comfortable level so nothing pulls on it.
    why: 동료끼리는 '상완신경총 견인'이라는 말이 정확해요. 환자에게 풀이 없이 쓰면 무슨 뜻인지 알 수 없고 겁이 나요. 환자에게는 팔이 편한 높이에 놓이고 당겨지지 않는다고 말해요.

### 뉘앙스 10·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-bring
    - w-board
    - w-drape
    - w-abduction
    who: 순회간호사 → 동료 간호사 · 수술포 직전
    icon: me
    before:
    - ''
    - It's a little high, but I'm sure it'll probably be fine for now.
    - ''
    options:
    - It looks a bit high — can we bring the board down before we drape?
    - It's a little high, but I'm sure it'll probably be fine for now.
    - I'll move the board and the arm however I think is best, then tell you.
    answer: It looks a bit high — can we bring the board down before we drape?
    notes:
      It looks a bit high — can we bring the board down before we drape?: 본 것을 말하고 덮기 전에 같이 내리자고 제안해서, 시기와 방법이 분명하다.
      It's a little high, but I'm sure it'll probably be fine for now.: '''아마 괜찮다''고 넘겨서 덮은 뒤에는 고치기 어려워진다.'
      I'll move the board and the arm however I think is best, then tell you.: 혼자 판단해서 옮기겠다는 말이라 팀과 함께 정하는 일을 건너뛴다.
    why: 팔 각도는 덮기 전에 맞춰야 해요. 본 것을 말하고 같이 내리자고 하면 동료도 편하고, 덮은 뒤 놓치는 일도 없어요.
    ko: 조금 높아 보여요, 수술포 전에 받침대를 내릴까요?

### order 10 — B와 같음
지금:
  ko 외전 제한 4문장 순서 · why 벌어진 정도를 보고, 이유를 알리고, 받침대를 낮춘 뒤 각도를 다시 확인하는 순서예요.
  - I'm checking how far the arm is out before we drape. | 덮기 전에 팔이 얼마나 벌어졌는지 확인하고 있어요 | 확인
  - Too wide can stretch the nerve, so I'll tell the team. | 너무 벌어지면 신경이 당겨져서 팀에 알릴게요 | 공유
  - With their okay, I'll lower the board a notch. | 동의를 받아 받침대를 한 칸 낮출게요 | 조정
  - Once it's down, I'll look at the angle again. | 내려오면 각도를 다시 볼게요 | 재확인

