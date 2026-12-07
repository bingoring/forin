# or-positioning — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 124개, 뉘앙스 63문항, order 21장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].


(이 파일은 상황 0~10만 담은 나눔본이다.)

## 0. 앙와위 정렬 — seed 바뀜, 전부 실음
- persona: Rachel Owens (순회간호사) · mood neutral · 꼼꼼하고 협조적 · 단계를 확인하며 말한다 · role colleague
- tagline: He's on the table and anesthesia's all set — where do you want to start?
- brief: 앙와위에서 환자를 바르게 정렬하세요.
- goals: ['앙와위 정렬을 바르게 맞춘다', '정렬 상태를 팀과 함께 확인한다']
- keyPhrases: ["Let's make sure his spine is in neutral alignment.", 'Head, shoulders, and hips all lined up straight?', "Check that his heels aren't hanging off the edge."]
- 바뀐 seed 필드: tagline
  - 옛 persona: 순회간호사 · neutral · 꼼꼼하고 협조적 · 단계를 확인하며 말한다
  - 옛 tagline: Let's get him supine and lined up straight before we drape.

### 0.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: Let's make sure his spine is in neutral alignment.
  ko: 척추가 중립 정렬 상태인지 확인할게요.
  chunks: Let's make sure / his spine / is in / neutral alignment / .
  goal: 1 · tag: 정렬 확인 · icon: magnify
  why: make sure로 확인을 앞에 두고, neutral alignment를 목표 상태 한 덩어리로 말해요.
  distractorsKo: ['척추가 중립 정렬이 되면 안전대를 채울게요.', '척추 정렬은 자세에 따라 틀어져요.']
  blank: neutral ← ['flexed', 'neutral', 'rotated', 'tilted']
  decoy: his pelvis
    decoy@0: his pelvis his spine is in neutral alignment.
    decoy@1: Let's make sure his pelvis is in neutral alignment.
    decoy@2: Let's make sure his spine his pelvis neutral alignment.
    decoy@3: Let's make sure his spine is in his pelvis.
검토 B가 본 옛 값:
  en: Let's make sure his spine is in neutral alignment.
  ko: 척추가 중립 정렬 상태인지 확인할게요.
  chunks: Let's make sure / his spine / is in neutral / alignment / .
  goal: 1 · tag: 정렬 확인 · icon: magnify
  why: make sure로 확인을 앞에 두고, neutral alignment를 목표 상태 한 덩어리로 말해요.
  distractorsKo: ['척추가 중립 정렬이 되면 안전대를 채울게요.', '척추 정렬은 자세에 따라 틀어져요.']
  blank: neutral ← ['flexed', 'neutral', 'rotated', 'tilted']
  decoy: his pelvis

### 0.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Head, shoulders, and hips all lined up straight?
  ko: 머리, 어깨, 엉덩이가 다 일직선으로 맞춰졌나요?
  chunks: Head, shoulders, and hips / all lined up / straight / ?
  goal: 2 · tag: 정렬 질문 · icon: compass
  why: 끝을 올려 상태를 묻는 짧은 구어예요. 동사 없이 나열만 해도 정렬을 확인하는 말로 통해요.
  distractorsKo: ['머리, 어깨, 엉덩이가 다 일직선인지 발치에서 보셨어요?', '머리와 어깨와 엉덩이는 정렬의 기준점이 돼요.']
  blank: shoulders ← ['shoulders', 'knees', 'ankles', 'elbows']
  decoy: with the pillow
    decoy@0: with the pillow all lined up straight?
    decoy@1: Head, shoulders, and hips with the pillow straight?
    decoy@2: Head, shoulders, and hips all lined up with the pillow?

### 0.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Check that his heels aren't hanging off the edge.
  ko: 발꿈치가 침대 가장자리에 걸쳐 있지 않은지 확인하세요.
  chunks: Check / that his heels / aren't hanging off / the edge / .
  goal: 2 · tag: 발꿈치 확인 · icon: check
  why: Check that으로 확인할 내용을 절 하나에 담았어요. aren't hanging off는 걸쳐 있는 상태를 부정으로 확인하는 꼴이에요.
  distractorsKo: ['발이 침대 가장자리에 걸쳐 있지 않은지 확인하세요.', '침대 가장자리에 걸친 발꿈치는 압박을 더 받아요.']
  blank: edge ← ['rail', 'cart', 'edge', 'pad']
  decoy: the floor
    decoy@0: the floor that his heels aren't hanging off the edge.
    decoy@1: Check the floor aren't hanging off the edge.
    decoy@2: Check that his heels the floor the edge.
    decoy@3: Check that his heels aren't hanging off the floor.

### 0.3 — B와 다른 필드: distractorsKo
지금:
  en: Let's get him positioned supine before we drape.
  ko: 수술포를 덮기 전에 앙와위 자세부터 잡을게요.
  chunks: Let's get him / positioned supine / before we drape / .
  goal: 1 · tag: 자세 잡기 · icon: hospital
  why: before we drape가 순서를 정해요. 수술포를 덮고 나면 자세를 고치기 어려우니 먼저 잡아요.
  distractorsKo: ['앙와위 자세를 잡을 인원부터 모을게요.', '덮인 수술포 밑에서는 자세가 잘 안 보여요.']
  blank: supine ← ['prone', 'lateral', 'upright', 'supine']
  decoy: before we scrub
    decoy@0: before we scrub positioned supine before we drape.
    decoy@1: Let's get him before we scrub before we drape.
    decoy@2: Let's get him positioned supine before we scrub.
검토 B가 본 옛 값:
  en: Let's get him positioned supine before we drape.
  ko: 수술포를 덮기 전에 앙와위 자세부터 잡을게요.
  chunks: Let's get him / positioned supine / before we drape / .
  goal: 1 · tag: 자세 잡기 · icon: hospital
  why: before we drape가 순서를 정해요. 수술포를 덮고 나면 자세를 고치기 어려우니 먼저 잡아요.
  distractorsKo: ['앙와위 자세를 잡을 인원부터 모을게요.', '수술포를 덮은 뒤에는 자세를 고치기 어려워요.']
  blank: supine ← ['prone', 'lateral', 'upright', 'supine']
  decoy: before we scrub

### 0.4 — B와 다른 필드: distractorsKo
지금:
  en: Can you confirm his arms are resting at his sides?
  ko: 팔이 양옆에 잘 놓여 있는지 확인해 주시겠어요?
  chunks: Can you confirm / his arms / are resting / at his sides / ?
  goal: 2 · tag: 확인 요청 · icon: handshake2
  why: Can you…?로 지시 대신 부탁으로 건네요. 순회간호사와 테크가 서로 확인을 맡길 때 쓰는 부드러운 꼴이에요.
  distractorsKo: ['팔이 양옆에 잘 놓여 있는지 직접 보셨어요?', '양옆에 놓인 팔은 어깨에 걸리는 부담이 덜해요.']
  blank: resting ← ['stretching', 'folding', 'lifting', 'resting']
  decoy: across his chest
    decoy@0: across his chest his arms are resting at his sides?
    decoy@1: Can you confirm across his chest are resting at his sides?
    decoy@2: Can you confirm his arms across his chest at his sides?
    decoy@3: Can you confirm his arms are resting across his chest?
검토 B가 본 옛 값:
  en: Can you confirm his arms are resting at his sides?
  ko: 팔이 양옆에 잘 놓여 있는지 확인해 주시겠어요?
  chunks: Can you confirm / his arms / are resting / at his sides / ?
  goal: 2 · tag: 확인 요청 · icon: handshake2
  why: Can you…?로 지시 대신 부탁으로 건네요. 순회간호사와 테크가 서로 확인을 맡길 때 쓰는 부드러운 꼴이에요.
  distractorsKo: ['팔이 양옆에 잘 놓여 있는지 직접 보셨어요?', '팔이 양옆에 놓였으면 손바닥 방향도 봐 주시겠어요?']
  blank: resting ← ['stretching', 'folding', 'lifting', 'resting']
  decoy: across his chest

### 0.5 — B와 다른 필드: 없음
지금:
  en: I'll check that his head is centered on the table.
  ko: 머리가 수술대 중앙에 있는지 확인할게요.
  chunks: I'll check / that his head / is centered / on the table / .
  goal: 2 · tag: 위치 확인 · icon: magnify
  why: I'll로 내가 직접 보겠다고 말해 두면 곁의 동료가 같은 확인을 되풀이하지 않아도 돼요.
  distractorsKo: ['머리가 중앙이면 목 정렬도 이어서 볼게요.', '수술대 중앙선이 머리 정렬의 기준이 돼요.']
  blank: centered ← ['strapped', 'centered', 'tucked', 'covered']
  decoy: on the pillow
    decoy@0: on the pillow that his head is centered on the table.
    decoy@1: I'll check on the pillow is centered on the table.
    decoy@2: I'll check that his head on the pillow on the table.
    decoy@3: I'll check that his head is centered on the pillow.

### 뉘앙스 0·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-position
    - w-check
    - w-straight
    - w-alignment
    cue: '순회간호사와: 드레이프 직전, 머리와 엉덩이가 일직선인지 둘이 같이 눈으로 확인하려 한다.'
    scale:
    - Does he look okay to you now?
    - Are his head and hips lined up?
    - Spine neutral, arms padded, heels off?
    answerAt: 1
    why: 확인을 청할 때 '괜찮아 보여요?'는 상대가 어디를 볼지 몰라 대답이 막연해져요. 확인할 부위를 짚어 물으면 같은 곳을 보게 돼요. 이 장면은 머리와 엉덩이의 정렬이 목적이라 그 부위만 짚는 가운데 문장이 맞고, 점검 전체를 한꺼번에 나열하는 말은 지금 묻는 범위를 넘어요.
    example: Are his head and hips lined up before we drape?
    exKo: 수술포를 덮기 전에 머리와 엉덩이가 일직선으로 맞춰졌나요?

### 뉘앙스 0·1 context — B와 같음
지금:
    kind: context
    words:
    - w-alignment
    - w-position
    - w-neutral
    word: alignment
    ko: 정렬
    scenes:
    - who: 수술 테크와
      icon: me
      en: Let's recheck his alignment before we drape.
      ok: true
    - who: 수술 기록
      icon: board
      en: Supine alignment verified before prep and drape.
      ok: true
    - who: 유도 전 환자에게
      icon: me
      en: Your spinal alignment will be neutral, with shoulders and hips level on the table.
      ok: false
      fix: We'll lay you flat and straight on the table and make sure you're comfortable.
    why: 수술팀끼리는 alignment 한 단어로 척추·어깨·엉덩이의 정렬을 정확하게 말해요. 같은 말도 환자에게는 척추·중립 같은 전문어가 겹치면 낯설어서, 어디가 어떻게 놓이는지 쉬운 말로 풀어 줘야 해요.

### 뉘앙스 0·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-check
    - w-alignment
    - w-drape
    who: 순회간호사와 · 드레이프 전 정렬 확인
    icon: me
    before:
    - ''
    - He looks fine to me, so let's drape.
    - ''
    options:
    - Let's check his alignment first, then we'll drape.
    - He looks fine to me, so let's drape.
    - We can fix his alignment after we drape.
    answer: Let's check his alignment first, then we'll drape.
    notes:
      Let's check his alignment first, then we'll drape.: 수술포를 덮으면 몸이 가려져 정렬을 다시 보기 어렵다. 덮기 전에 확인하자는 순서가 안전하다.
      He looks fine to me, so let's drape.: 눈대중만으로 확인을 건너뛴다. 어느 부위를 봤는지가 팀에 남지 않는다.
      We can fix his alignment after we drape.: 덮은 뒤에는 몸이 가려져 정렬을 바로잡기 어려워진다. 확인 시점을 뒤로 미룬다.
    why: 체위는 수술포를 덮기 전에 팀이 함께 확인하는 것이 일반적인 실무예요. 덮고 나면 몸이 가려지므로 확인을 앞으로 당겨 말해요.
    ko: 먼저 정렬을 확인하고 나서 수술포를 덮을게요

### order 0 — B와 같음
지금:
  ko 앙와위 정렬 4문장 순서 · why 자세를 먼저 잡고, 정렬을 확인한 뒤, 그렇게 맞춰진 상태에서 발꿈치를 보고, 모두 맞으면 수술포를 덮어요. 앞 줄의 결과가 뒷줄의 전제예요.
  - Let's get him positioned supine before we drape. | 수술포를 덮기 전에 앙와위 자세부터 잡을게요 | 자세
  - Are his head, shoulders, and hips lined up straight? | 머리, 어깨, 엉덩이가 일직선인가요 | 정렬
  - Good. With that lined up, check that his heels aren't hanging off the edge. | 좋아요. 그렇게 맞춰졌으면 발꿈치가 가장자리에 걸쳐 있지 않은지 확인하세요 | 발꿈치
  - Once all of that looks right, we can drape. | 그게 다 맞으면 수술포를 덮어도 돼요 | 덮기

## 1. 안전대 고정 적용 — seed 바뀜, 전부 실음
- persona: Tyler Brooks (수술 테크) · mood neutral · 열정적이고 배우려 함 · 확인차 되묻는다 · role colleague
- tagline: Safety strap's here — where do you want it?
- brief: 안전대를 적절한 위치에 적용하세요.
- goals: ['안전대를 올바른 위치와 강도로 적용한다', '압박이 과하지 않은지 확인한다']
- keyPhrases: ['The safety strap goes about two inches above the knees.', "Make sure it's snug but not too tight.", 'Can you slip two fingers under the strap?']
- 바뀐 seed 필드: tagline
  - 옛 persona: 수술 테크 · neutral · 열정적이고 배우려 함 · 확인차 되묻는다
  - 옛 tagline: I'll place the safety strap two fingers above the knees — can you hold his leg?

### 1.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: The safety strap goes about two inches above the knees.
  ko: 안전대는 무릎 위 약 2인치 되는 곳에 채웁니다.
  chunks: The safety strap / goes / about two inches / above the knees / .
  goal: 1 · tag: 안전대 위치 · icon: shield
  why: about으로 대략의 위치를 말해요. 실제 위치와 조임은 기관 지침과 수술팀 판단을 따라요.
  distractorsKo: ['안전대를 채울 무릎 위 지점을 표시합니다.', '안전대는 다리가 밀리지 않게 잡아 둡니다.']
  blank: strap ← ['cuff', 'strap', 'drape', 'pillow']
  decoy: The warm blanket
    decoy@0: The warm blanket goes about two inches above the knees.
    decoy@1: The safety strap The warm blanket about two inches above the knees.
    decoy@2: The safety strap goes The warm blanket above the knees.
    decoy@3: The safety strap goes about two inches The warm blanket.
검토 B가 본 옛 값:
  en: The safety strap goes about two inches above the knees.
  ko: 안전대는 무릎 위 약 2인치 되는 곳에 채웁니다.
  chunks: The safety strap / goes about / two inches / above the knees / .
  goal: 1 · tag: 안전대 위치 · icon: shield
  why: about으로 대략의 위치를 말해요. 실제 위치와 조임은 기관 지침과 수술팀 판단을 따라요.
  distractorsKo: ['안전대를 채울 무릎 위 지점을 표시합니다.', '안전대는 다리가 밀리지 않게 잡아 둡니다.']
  blank: strap ← ['cuff', 'strap', 'drape', 'pillow']
  decoy: The warm blanket

### 1.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Make sure it's snug but not too tight.
  ko: 꼭 맞게, 너무 조이지는 않게 해 주세요.
  chunks: Make sure / it's snug / but not too tight / .
  goal: 2 · tag: 조임 확인 · icon: check
  why: snug but not too tight처럼 두 형용사를 but으로 묶어 너무 느슨해도 너무 조여도 안 된다는 균형을 말해요.
  distractorsKo: ['너무 조이면 다리 순환을 방해해요.', '느슨하면 고정 효과가 떨어져요.']
  blank: snug ← ['tidy', 'dry', 'snug', 'sterile']
  decoy: it's labeled
    decoy@0: it's labeled it's snug but not too tight.
    decoy@1: Make sure it's labeled but not too tight.
    decoy@2: Make sure it's snug it's labeled.

### 1.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Can you slip two fingers under the strap?
  ko: 안전대 밑으로 손가락 두 개가 들어가나요?
  chunks: Can you slip / two fingers / under the strap / ?
  goal: 2 · tag: 여유 질문 · icon: magnify
  why: 손가락이 들어가는지를 직접 묻는 질문이라, 조임을 느낌이 아니라 확인 동작으로 바꿔 줘요. 얼마나 여유가 맞는지는 기관 지침을 따라요.
  distractorsKo: ['안전대를 손으로 눌러 조임을 보셨어요?', '안전대 밑으로 시트가 구겨져 들어갔나요?']
  blank: slip ← ['fold', 'slip', 'pull', 'bend']
  decoy: over the strap
    decoy@0: over the strap two fingers under the strap?
    decoy@1: Can you slip over the strap under the strap?
    decoy@2: Can you slip two fingers over the strap?

### 1.3 — B와 다른 필드: en, ko, chunks, distractorsKo
지금:
  en: I'll place the safety strap above the knees — can you hold his leg?
  ko: 무릎 위에 안전대를 채울게요 — 다리 좀 잡아 주시겠어요?
  chunks: I'll place / the safety strap / above the knees / — can you / hold his leg / ?
  goal: 1 · tag: 안전대 채우기 · icon: handshake2
  why: — can you hold his leg?로 내 행동을 말한 뒤 곧바로 도움을 청해요. 한 사람은 다리를 잡고 한 사람은 채워요.
  distractorsKo: ['무릎 위에 안전대를 채울게요 — 베개 좀 건네 주시겠어요?', '무릎 위에 안전대를 채울게요 — 장갑 좀 건네 주시겠어요?']
  blank: place ← ['wash', 'cut', 'order', 'place']
  decoy: the second strap
    decoy@0: the second strap the safety strap above the knees — can you hold his leg?
    decoy@1: I'll place the second strap above the knees — can you hold his leg?
    decoy@2: I'll place the safety strap the second strap — can you hold his leg?
    decoy@3: I'll place the safety strap above the knees the second strap hold his leg?
    decoy@4: I'll place the safety strap above the knees — can you the second strap?
검토 B가 본 옛 값:
  en: I'll place the safety strap two fingers above the knees — can you hold his leg?
  ko: 무릎 위 손가락 두 마디쯤에 안전대를 채울게요 — 다리 좀 잡아 주시겠어요?
  chunks: I'll place / the safety strap / two fingers above the knees / — can you hold / his leg / ?
  goal: 1 · tag: 안전대 채우기 · icon: handshake2
  why: — can you hold his leg?로 내 행동을 말한 뒤 곧바로 도움을 청해요. 한 사람은 다리를 잡고 한 사람은 채워요.
  distractorsKo: ['무릎 위 손가락 두 마디쯤에 안전대를 채울게요 — 베개 좀 건네 주시겠어요?', '무릎 위 손가락 두 마디쯤에 안전대를 채울게요 — 장갑 좀 건네 주시겠어요?']
  blank: place ← ['wash', 'cut', 'order', 'place']
  decoy: the second strap

### 1.4 — B와 다른 필드: 없음
지금:
  en: Let's double-check the strap isn't pressing on his skin.
  ko: 안전대가 피부를 누르지 않는지 다시 확인할게요.
  chunks: Let's double-check / the strap / isn't pressing / on his skin / .
  goal: 2 · tag: 다시 확인 · icon: redo
  why: double-check에서 double이 이미 한 번 확인했다는 뜻을 담아요. isn't pressing on his skin은 눌림이 없는 상태를 확인하는 꼴이에요.
  distractorsKo: ['피부를 다시 확인하기 전에 시트를 걷어 둘게요.', '안전대 자국은 오래 두면 피부에 남아요.']
  blank: skin ← ['skin', 'tube', 'chart', 'wrist']
  decoy: on the table
    decoy@0: on the table the strap isn't pressing on his skin.
    decoy@1: Let's double-check on the table isn't pressing on his skin.
    decoy@2: Let's double-check the strap on the table on his skin.
    decoy@3: Let's double-check the strap isn't pressing on the table.

### 1.5 — B와 다른 필드: chunks
지금:
  en: I'll check the strap again once the legs are positioned.
  ko: 다리 자세가 잡히면 안전대를 다시 확인할게요.
  chunks: I'll check / the strap again / once / the legs are positioned / .
  goal: 1 · tag: 재확인 약속 · icon: calendar
  why: once the legs are positioned로 다리 자세가 달라지는 시점을 기준으로 삼아요. 자세가 바뀌면 안전대 상태도 달라질 수 있어서예요.
  distractorsKo: ['다리 자세가 바뀔 때마다 안전대를 다시 확인할게요.', '다리 자세가 바뀌면 안전대 조임도 달라져요.']
  blank: strap ← ['strap', 'cuff', 'pillow', 'gown']
  decoy: before the drape
    decoy@0: before the drape the strap again once the legs are positioned.
    decoy@1: I'll check before the drape once the legs are positioned.
    decoy@2: I'll check the strap again before the drape the legs are positioned.
    decoy@3: I'll check the strap again once before the drape.
검토 B가 본 옛 값:
  en: I'll check the strap again once the legs are positioned.
  ko: 다리 자세가 잡히면 안전대를 다시 확인할게요.
  chunks: I'll check / the strap again / once the legs / are positioned / .
  goal: 1 · tag: 재확인 약속 · icon: calendar
  why: once the legs are positioned로 다리 자세가 달라지는 시점을 기준으로 삼아요. 자세가 바뀌면 안전대 상태도 달라질 수 있어서예요.
  distractorsKo: ['다리 자세가 바뀔 때마다 안전대를 다시 확인할게요.', '다리 자세가 바뀌면 안전대 조임도 달라져요.']
  blank: strap ← ['strap', 'cuff', 'pillow', 'gown']
  decoy: before the drape

### 뉘앙스 1·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-strap
    - w-snug
    - w-tight
    cue: '수술 테크와: 안전대를 채운 직후, 헐거운지 너무 조이는지 같이 살펴 달라고 부탁한다.'
    scale:
    - Is it snug but not too tight?
    - Is it tight enough that he can't move?
    - Pull it as tight as it goes, okay?
    answerAt: 0
    why: 안전대는 꼭 맞되 지나치게 조이지 않아야 해요. 못 움직일 만큼 조이자거나 끝까지 당기자고 하면 피부와 신경에 압박이 가요. 조임 정도를 짚어 묻는 첫 문장이 이 장면에 맞아요.
    example: Is it snug but not too tight?
    exKo: 꼭 맞으면서 너무 조이지는 않나요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-strap
    - w-snug
    - w-tight
    cue: '수술 테크와: 안전대를 채운 직후, 헐거운지 너무 조이는지 같이 살펴 달라고 부탁한다.'
    scale:
    - Is the strap on all right?
    - Is it snug but not too tight?
    - Is it snug, and is the skin clear?
    answerAt: 0
    why: 안전대는 환자가 움직이지 않도록 꼭 맞아야 하지만, 지나치게 조이면 피부와 혈류에 부담이 가요. 막연히 '괜찮아요?'로 묻는 말은 이 장면의 목적인 조임 정도를 직접 묻지 않으므로 가장 약한 쪽에 놓이고, 구체적으로 짚는 말이 더 강해요.
    example: Is it snug but not too tight?
    exKo: 꼭 맞으면서 너무 조이지는 않나요?

### 뉘앙스 1·1 context — B와 같음
지금:
    kind: context
    words:
    - w-strap
    - w-snug
    - w-tight
    word: safety strap
    ko: 안전대
    scenes:
    - who: 유도 전 환자에게
      icon: me
      en: The safety strap will immobilize you across the thighs so you can't move.
      ok: false
      fix: A soft strap will rest across your legs to keep you safe and steady during surgery.
    - who: 수술 테크와
      icon: me
      en: I'll put the safety strap on once his legs are positioned.
      ok: true
    - who: 수술 기록
      icon: board
      en: Safety strap applied; skin checked under the strap.
      ok: true
    why: 수술팀끼리는 safety strap을 위치와 조임으로 말하면 충분해요. 환자에게 '움직이지 못하게 한다'고 풀어 말하면 갇힌다는 느낌을 주니, 안전을 위한 부드러운 띠라고 전하는 말이 맞아요.

### 뉘앙스 1·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-strap
    - w-snug
    - w-tight
    - w-slip
    who: 수술 테크와 · 안전대 조임 확인
    icon: me
    before:
    - ''
    - Pull it as tight as it goes, he can't slip.
    - ''
    options:
    - Leave it loose so he's comfortable.
    - Let's make it snug, then check we can slip fingers under it.
    - Pull it as tight as it goes, he can't slip.
    answer: Let's make it snug, then check we can slip fingers under it.
    notes:
      Leave it loose so he's comfortable.: 헐겁게 두면 편해 보이지만 환자가 미끄러지거나 몸이 움직일 수 있다.
      Let's make it snug, then check we can slip fingers under it.: 꼭 맞게 채운 뒤 손가락이 들어가는지로 조임을 확인한다. 헐겁지도 너무 조이지도 않게 점검하는 방법이다.
      Pull it as tight as it goes, he can't slip.: 최대한 조이는 것을 안전으로 여긴다. 피부와 혈류에 부담이 갈 수 있다.
    why: 안전대는 헐겁지 않으면서도 지나치게 조이지 않아야 해요. 조임을 어떻게 확인하는지(손가락이 들어가는지)는 기관 정책을 따라요.
    ko: 꼭 맞게 채우고 손가락이 들어가는지 확인해 볼게요

### order 1 — B와 같음
지금:
  ko 안전대 적용 4문장 순서 · why 먼저 채울 위치를 말하며 도움을 청하고, 손가락 두 개 여유를 본 뒤, 그 여유로 피부 눌림을 확인하고, 다리 자세가 바뀌면 다시 확인해요.
  - I'll place the strap above the knees — can you hold his leg? | 무릎 위에 안전대를 채울게요, 다리 좀 잡아 주시겠어요 | 채우기
  - Can you slip two fingers under it? | 그 밑으로 손가락 두 개가 들어가나요 | 여유
  - With that much room, let's make sure it isn't pressing on his skin. | 그만큼 여유가 있으면 피부를 누르지 않는지 확인해요 | 피부
  - I'll check it again once the legs are positioned. | 다리 자세가 잡히면 다시 확인할게요 | 재확인

## 2. 팔 받침대 각도 — seed 바뀜, 전부 실음
- persona: Monica Reed (순회간호사) · mood neutral · 경험 많고 차분함 · 요점을 짚어 말한다 · role colleague
- tagline: I've put his arms out on the boards — how do they look to you?
- brief: 팔 받침대 각도를 90도 이내로 유지하세요.
- goals: ['팔 외전 각도를 90도 이내로 유지한다', '손바닥을 위로 두고 팔과 손목을 곧게 맞춰 신경을 보호한다']
- keyPhrases: ['Keep the arm abducted less than ninety degrees.', 'Palm up, with the arm in neutral alignment.', 'That protects the brachial plexus from stretch.']
- 바뀐 seed 필드: tagline, goals, keyPhrases
  - 옛 persona: 순회간호사 · neutral · 경험 많고 차분함 · 요점을 짚어 말한다
  - 옛 tagline: Let's keep his arm boards under ninety degrees to protect the brachial plexus.
  - 옛 goals: ['팔 외전 각도를 90도 이내로 유지한다', '손바닥을 위로 한 중립 자세로 신경을 보호한다']
  - 옛 keyPhrases: ['Keep the arm abducted less than ninety degrees.', 'Palm up, so the arm is in a neutral position.', 'That protects the brachial plexus from stretch.']

### 2.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Keep the arm abducted less than ninety degrees.
  ko: 팔은 90도 미만으로만 벌려 주세요.
  chunks: Keep the arm / abducted / less than ninety degrees / .
  goal: 1 · tag: 각도 제한 · icon: compass
  why: only 없이도 less than이 상한을 한정해요. 정확한 한계는 기관 지침과 수술팀 판단을 따라요.
  distractorsKo: ['팔을 너무 벌리면 신경이 당겨져요.', '팔은 80도 미만으로만 벌려 주세요.']
  blank: arm ← ['leg', 'arm', 'knee', 'neck']
  decoy: on the board
    decoy@0: on the board abducted less than ninety degrees.
    decoy@1: Keep the arm on the board less than ninety degrees.
    decoy@2: Keep the arm abducted on the board.

### 2.1 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo
지금:
  en: Palm up, with the arm in neutral alignment.
  ko: 손바닥은 위로, 팔은 중립 정렬로 두세요.
  chunks: Palm up, / with the arm / in neutral alignment / .
  goal: 2 · tag: 손바닥·정렬 · icon: pushpin
  why: Palm up처럼 동사 없이 방향부터 짧게 말하고, with the arm in neutral alignment로 팔의 상태를 덧붙여요. 손바닥 방향과 팔의 중립 정렬을 함께 맞추라는 말이에요.
  distractorsKo: ['손바닥은 위로, 팔은 끈으로 고정하세요.', '손바닥 방향은 자세마다 달라져요.']
  blank: neutral ← ['neutral', 'folded', 'crossed', 'raised']
  decoy: at his side
    decoy@0: at his side with the arm in neutral alignment.
    decoy@1: Palm up, at his side in neutral alignment.
    decoy@2: Palm up, with the arm at his side.
검토 B가 본 옛 값:
  en: Palm up, so the arm is in a neutral position.
  ko: 손바닥을 위로 해서 팔이 중립 자세가 되게 하세요.
  chunks: Palm up, / so the arm / is in a neutral / position / .
  goal: 2 · tag: 손바닥 방향 · icon: pushpin
  why: Palm up처럼 동사 없이 방향부터 말하면 구령처럼 짧게 전해져요. so가 그 자세의 목적을 뒤에 이어 줘요.
  distractorsKo: ['중립 자세로 두면 신경에 걸리는 당김이 줄어요.', '손바닥을 위로 두고 나면 받침대 끈을 채우세요.']
  blank: neutral ← ['neutral', 'folded', 'crossed', 'raised']
  decoy: at his side

### 2.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: That protects the brachial plexus from stretch.
  ko: 그래야 상완신경총이 늘어나지 않게 보호돼요.
  chunks: That protects / the brachial plexus / from stretch / .
  goal: 2 · tag: 이유 설명 · icon: shield
  why: That이 앞 문장의 내용을 받고 protects가 목적을 말해요. from stretch로 막으려는 위험을 짚어요.
  distractorsKo: ['그래야 팔이 한쪽으로 기울지 않게 고정돼요.', '상완신경총은 목에서 팔로 이어져 내려가요.']
  blank: protects ← ['checks', 'exposes', 'measures', 'protects']
  decoy: from the rail
    decoy@0: from the rail the brachial plexus from stretch.
    decoy@1: That protects from the rail from stretch.
    decoy@2: That protects the brachial plexus from the rail.

### 2.3 — B와 다른 필드: 없음
지금:
  en: Let's keep his arm boards under ninety degrees to protect the brachial plexus.
  ko: 상완신경총을 보호하려면 팔 받침대를 90도 이내로 유지할게요.
  chunks: Let's keep / his arm boards / under ninety degrees / to protect / the brachial plexus / .
  goal: 1 · tag: 각도 유지 · icon: shield
  why: to protect 뒤에 보호할 대상을 이어 목적을 밝혀요. under는 정해진 한계를 넘지 않게 유지한다는 뜻이에요.
  distractorsKo: ['어깨 관절을 보호하려면 팔 받침대를 90도 이내로 유지할게요.', '팔도 높이 벌릴수록 상완신경총이 더 팽팽하게 당겨져요.']
  blank: protect ← ['weigh', 'protect', 'scan', 'trim']
  decoy: on the side
    decoy@0: on the side his arm boards under ninety degrees to protect the brachial plexus.
    decoy@1: Let's keep on the side under ninety degrees to protect the brachial plexus.
    decoy@2: Let's keep his arm boards on the side to protect the brachial plexus.
    decoy@3: Let's keep his arm boards under ninety degrees on the side the brachial plexus.
    decoy@4: Let's keep his arm boards under ninety degrees to protect on the side.

### 2.4 — B와 다른 필드: distractorsKo
지금:
  en: Let's check the angle before we secure the strap.
  ko: 끈을 고정하기 전에 각도부터 확인할게요.
  chunks: Let's check / the angle / before we secure / the strap / .
  goal: 1 · tag: 각도 점검 · icon: magnify
  why: before we secure로 끈을 고정하기 전이라는 순서를 정해요. 고정한 뒤에는 각도를 바꾸기 번거로워요.
  distractorsKo: ['끈을 고정하기 전에 각도를 볼 높이부터 잡을게요.', '받침대 위 팔 각도는 어깨에 영향을 줘요.']
  blank: angle ← ['weight', 'color', 'length', 'angle']
  decoy: the height
    decoy@0: the height the angle before we secure the strap.
    decoy@1: Let's check the height before we secure the strap.
    decoy@2: Let's check the angle the height the strap.
    decoy@3: Let's check the angle before we secure the height.
검토 B가 본 옛 값:
  en: Let's check the angle before we secure the strap.
  ko: 끈을 고정하기 전에 각도부터 확인할게요.
  chunks: Let's check / the angle / before we secure / the strap / .
  goal: 1 · tag: 각도 점검 · icon: magnify
  why: before we secure로 끈을 고정하기 전이라는 순서를 정해요. 고정한 뒤에는 각도를 바꾸기 번거로워요.
  distractorsKo: ['끈을 고정하기 전에 각도를 볼 높이부터 잡을게요.', '고정한 뒤에는 각도를 바꾸기 번거로워요.']
  blank: angle ← ['weight', 'color', 'length', 'angle']
  decoy: the height

### 2.5 — B와 다른 필드: distractorsKo
지금:
  en: If his arm slips past ninety degrees, bring it back to neutral.
  ko: 팔이 90도를 넘어가면 다시 중립 자세로 돌려 주세요.
  chunks: If his arm slips / past ninety degrees, / bring it back / to neutral / .
  goal: 1 · tag: 각도 복귀 · icon: redo
  why: If로 조건을 먼저 말하고 bring it back으로 되돌리는 동작을 이어요. past는 기준선을 지나쳤다는 뜻이에요.
  distractorsKo: ['각도가 넘어가면 팔의 신경도 같이 늘어나요.', '팔이 80도를 넘어가면 다시 중립 자세로 돌려 주세요.']
  blank: ninety ← ['thirty', 'ninety', 'sixty', 'fifteen']
  decoy: to the side
    decoy@0: to the side past ninety degrees, bring it back to neutral.
    decoy@1: If his arm slips to the side bring it back to neutral.
    decoy@2: If his arm slips past ninety degrees, to the side to neutral.
    decoy@3: If his arm slips past ninety degrees, bring it back to the side.
검토 B가 본 옛 값:
  en: If his arm slips past ninety degrees, bring it back to neutral.
  ko: 팔이 90도를 넘어가면 다시 중립 자세로 돌려 주세요.
  chunks: If his arm slips / past ninety degrees, / bring it back / to neutral / .
  goal: 1 · tag: 각도 복귀 · icon: redo
  why: If로 조건을 먼저 말하고 bring it back으로 되돌리는 동작을 이어요. past는 기준선을 지나쳤다는 뜻이에요.
  distractorsKo: ['각도가 넘어가면 팔의 신경도 같이 늘어나요.', '중립으로 돌린 뒤에는 각도를 다시 재 주세요.']
  blank: ninety ← ['thirty', 'ninety', 'sixty', 'fifteen']
  decoy: to the side

### 뉘앙스 2·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-arm
    - w-board
    - w-angle
    - w-abduct
    cue: '순회간호사와: 팔 받침대를 펼친 정도가 기관 기준 안에 있는지 확인해 달라고 청한다.'
    scale:
    - Does the arm look okay out there?
    - Is the arm board angle where we want it?
    - Is the arm abducted within our policy?
    answerAt: 2
    why: 팔을 지나치게 벌리면 어깨 쪽 신경총이 늘어나 손상될 수 있어서, 받침대의 각도는 기관이 정한 한계 안에 두어요. 이 장면은 그 한계를 직접 묻는 상황이라 기준을 짚는 마지막 문장이 가장 정확하고, 앞의 말들은 점점 막연해져요.
    example: Is the arm abducted within our policy?
    exKo: 팔 벌린 각도가 우리 기관 기준 안에 있나요?

### 뉘앙스 2·1 context — B와 같음
지금:
    kind: context
    words:
    - w-plexus
    - w-protect
    - w-stretch
    word: brachial plexus
    ko: 상완신경총
    scenes:
    - who: 순회간호사와
      icon: me
      en: Keep the arm board angle down to protect the brachial plexus.
      ok: true
    - who: 유도 전 환자에게
      icon: me
      en: We're protecting your brachial plexus from stretch by limiting arm abduction.
      ok: false
      fix: We'll rest your arm so the nerves in your shoulder don't get pulled.
    - who: 수술 기록
      icon: board
      en: Arm board angle checked; brachial plexus protected from stretch.
      ok: true
    why: brachial plexus와 abduction은 팀끼리의 정확한 해부학 용어예요. 환자에게는 풀이 없는 전문어라서 알아듣기 어렵고, 어깨 신경이 당기지 않게 팔을 놓는다고 말해야 해요.

### 뉘앙스 2·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-arm
    - w-angle
    - w-board
    - w-palm
    who: 순회간호사와 · 팔 받침대 점검
    icon: me
    before:
    - ''
    - The arm is fine out there, we'll look later.
    - ''
    options:
    - The arm is fine out there, we'll look later.
    - Just tape the arm down so it stays put.
    - Let's check the arm board angle and the hand position now.
    answer: Let's check the arm board angle and the hand position now.
    notes:
      The arm is fine out there, we'll look later.: 나중에 보겠다고 미룬다. 어긋난 채 시간이 흐를 수 있다.
      Just tape the arm down so it stays put.: 테이프로 고정하는 것은 각도 점검이 아니다. 각도가 틀린 채로 굳어질 수 있다.
      Let's check the arm board angle and the hand position now.: 팔을 올리자마자 각도와 손 자세를 보자는 말이다. 확인 시점이 앞이라 안전하다.
    why: 팔은 받침대에 올린 직후 각도와 손 방향을 함께 확인하는 것이 좋아요. 정확한 한계와 손바닥 방향은 기관 지침과 수술팀의 판단을 따라요.
    ko: 지금 팔 받침대 각도와 손 위치를 확인할게요

### order 2 — B와 다름
지금:
  ko 팔 받침대 각도 4문장 순서 · why 각도 기준을 먼저 말하고, 그 팔을 손바닥 위로 두고, 그렇게 둔 채 끈을 고정하기 전에 각도를 확인한 뒤, 밀리면 되돌려요.
  - Keep the arm abducted less than ninety degrees. | 팔은 90도 미만으로만 벌려 주세요 | 기준
  - Keep it palm up, with the arm in neutral alignment. | 손바닥은 위로, 팔은 중립 정렬로 두세요 | 자세
  - With the palm up like that, let's check the angle before we secure the strap. | 손바닥을 그렇게 위로 둔 채 끈을 고정하기 전에 각도를 확인할게요 | 확인
  - If it slips past that angle, bring it back to neutral. | 그 각도를 넘어 밀리면 다시 중립으로 돌려 주세요 | 복귀
검토 B가 본 옛 order:
  ko 팔 받침대 각도 4문장 순서 · why 각도 기준을 먼저 말하고, 그 팔을 손바닥 위로 두고, 그렇게 둔 채 끈을 고정하기 전에 각도를 확인한 뒤, 밀리면 되돌려요.
  - Keep the arm abducted less than ninety degrees. | 팔은 90도 미만으로만 벌려 주세요 | 기준
  - Keep it palm up, so the arm is in a neutral position. | 손바닥을 위로 둬서 팔이 중립 자세가 되게 하세요 | 자세
  - With the palm up like that, let's check the angle before we secure the strap. | 손바닥을 그렇게 위로 둔 채 끈을 고정하기 전에 각도를 확인할게요 | 확인
  - If it slips past that angle, bring it back to neutral. | 그 각도를 넘어 밀리면 다시 중립으로 돌려 주세요 | 복귀

## 3. 발꿈치 압력 완화 — seed 바뀜, 전부 실음
- persona: Chris Donovan (수술 테크) · mood neutral · 성실하고 세심함 · 조용히 확인한다 · role colleague
- tagline: I've got a pillow here for his legs — where do you want it?
- brief: 발꿈치를 띄워 압력을 없애세요.
- goals: ['발꿈치를 표면에서 완전히 띄운다', '압력점 압박이 없는지 확인한다']
- keyPhrases: ["Let's float the heels off the mattress.", 'Place a pillow under the calves, not the heels.', "Check that there's no pressure on the bony points."]
- 바뀐 seed 필드: tagline, brief
  - 옛 persona: 수술 테크 · neutral · 성실하고 세심함 · 조용히 확인한다
  - 옛 tagline: Let's float his heels on a pillow so they're off the table completely.
  - 옛 brief: 발꿈치의 압력을 완화하도록 패딩하세요.

### 3.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's float the heels off the mattress.
  ko: 발꿈치를 매트리스에서 완전히 띄울게요.
  chunks: Let's float / the heels / off the mattress / .
  goal: 1 · tag: 발꿈치 띄우기 · icon: shield
  why: float는 닿지 않게 가볍게 띄운다는 느낌의 동사예요. off the mattress가 목표 상태를 말해요.
  distractorsKo: ['발꿈치를 띄우려고 베개를 챙겨 올게요.', '눌린 발꿈치는 피부가 금세 상해요.']
  blank: heels ← ['heels', 'toes', 'knees', 'elbows']
  decoy: off the pillow
    decoy@0: off the pillow the heels off the mattress.
    decoy@1: Let's float off the pillow off the mattress.
    decoy@2: Let's float the heels off the pillow.

### 3.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Place a pillow under the calves, not the heels.
  ko: 베개는 발꿈치가 아니라 종아리 밑에 받쳐 주세요.
  chunks: Place / a pillow / under the calves, / not the heels / .
  goal: 1 · tag: 베개 위치 · icon: hospital
  why: A, not B로 놓을 곳과 피할 곳을 한 번에 말해요. 헷갈리기 쉬운 자리를 콕 집어 알려 줘요.
  distractorsKo: ['종아리 밑에 받쳤으면 발꿈치가 떴는지 봐 주세요.', '종아리 밑 베개는 발꿈치가 뜨게 도와줘요.']
  blank: calves ← ['thighs', 'ankles', 'shins', 'calves']
  decoy: next to him
    decoy@0: next to him a pillow under the calves, not the heels.
    decoy@1: Place next to him under the calves, not the heels.
    decoy@2: Place a pillow next to him not the heels.
    decoy@3: Place a pillow under the calves, next to him.

### 3.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Check that there's no pressure on the bony points.
  ko: 뼈가 튀어나온 부위에 압력이 없는지 확인하세요.
  chunks: Check / that there's / no pressure / on the bony points / .
  goal: 2 · tag: 압력 확인 · icon: check
  why: no pressure처럼 있어서는 안 되는 것을 없음으로 확인하는 꼴이에요. bony points는 뼈가 튀어나온 부위예요.
  distractorsKo: ['뼈가 튀어나온 부위를 보려고 덮은 시트를 걷으세요.', '튀어나온 뼈 부위에는 압력이 한곳에 모여요.']
  blank: bony ← ['sore', 'wet', 'bony', 'dry']
  decoy: on the monitor
    decoy@0: on the monitor that there's no pressure on the bony points.
    decoy@1: Check on the monitor no pressure on the bony points.
    decoy@2: Check that there's on the monitor on the bony points.
    decoy@3: Check that there's no pressure on the monitor.

### 3.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo, blank
지금:
  en: I'll pad under his calves so his heels stay off the mattress.
  ko: 종아리 밑을 패딩해서 발꿈치가 매트리스에 닿지 않게 할게요.
  chunks: I'll pad / under his calves / so / his heels stay off / the mattress / .
  goal: 1 · tag: 패딩 약속 · icon: handshake2
  why: so his heels stay off the mattress가 패딩의 목적이에요. 종아리 밑을 받치는 방법을 I'll로 내가 하겠다고 말해 같은 일이 겹치지 않아요.
  distractorsKo: ['종아리 밑을 패딩해서 발꿈치가 시트 끝에 걸리지 않게 할게요.', '매트리스에 닿은 발꿈치에는 압력이 걸려서 피부가 쉽게 상해요.']
  blank: pad ← ['sew', 'pad', 'tape', 'wipe']
  decoy: on the rail
    decoy@0: on the rail under his calves so his heels stay off the mattress.
    decoy@1: I'll pad on the rail so his heels stay off the mattress.
    decoy@2: I'll pad under his calves on the rail his heels stay off the mattress.
    decoy@3: I'll pad under his calves so on the rail the mattress.
    decoy@4: I'll pad under his calves so his heels stay off on the rail.
검토 B가 본 옛 값:
  en: I'll pad the heels so nothing presses against the mattress.
  ko: 발꿈치를 패딩해서 매트리스에 눌리지 않게 할게요.
  chunks: I'll pad / the heels / so nothing presses / against the mattress / .
  goal: 1 · tag: 패딩 약속 · icon: handshake2
  why: so nothing presses가 패딩의 목적을 결과절로 붙여요. I'll로 내가 하겠다고 말해 같은 일이 겹치지 않아요.
  distractorsKo: ['발꿈치를 패딩해서 시트 끝에 걸리지 않게 할게요.', '발꿈치는 매트리스에 닿으면 압력이 걸려요.']
  blank: nothing ← ['no one', 'nothing', 'anyone', 'someone']
  decoy: on the rail

### 3.4 — B와 다른 필드: distractorsKo
지금:
  en: Let's check the pressure points again before we drape.
  ko: 수술포를 덮기 전에 압력점을 한 번 더 확인할게요.
  chunks: Let's check / the pressure points / again / before we drape / .
  goal: 2 · tag: 압력점 재확인 · icon: redo
  why: again이 앞서 한 확인을 다시 한다는 뜻을 더하고, before we drape가 마지막 기회를 정해요.
  distractorsKo: ['압력점을 한 번 더 확인할 순서부터 잡을게요.', '수술포 밑으로 뼈 부위가 가려져서 눈에 안 보여요.']
  blank: pressure ← ['pulse', 'entry', 'pain', 'pressure']
  decoy: for the count
    decoy@0: for the count the pressure points again before we drape.
    decoy@1: Let's check for the count again before we drape.
    decoy@2: Let's check the pressure points for the count before we drape.
    decoy@3: Let's check the pressure points again for the count.
검토 B가 본 옛 값:
  en: Let's check the pressure points again before we drape.
  ko: 수술포를 덮기 전에 압력점을 한 번 더 확인할게요.
  chunks: Let's check / the pressure points / again / before we drape / .
  goal: 2 · tag: 압력점 재확인 · icon: redo
  why: again이 앞서 한 확인을 다시 한다는 뜻을 더하고, before we drape가 마지막 기회를 정해요.
  distractorsKo: ['압력점을 한 번 더 확인할 순서부터 잡을게요.', '수술포를 덮고 나면 압력점은 눈에 안 보여요.']
  blank: pressure ← ['pulse', 'entry', 'pain', 'pressure']
  decoy: for the count

### 뉘앙스 3·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-float
    - w-heel
    - w-mattress
    cue: '수술 테크와: 발꿈치가 매트리스에서 떠 있는지만 가볍게 확인한다.'
    scale:
    - Are his heels floating off the mattress?
    - Are heels floating and calves supported?
    - Heels floating, calves supported, pads set?
    answerAt: 0
    why: 발꿈치는 매트리스에 닿으면 눌리기 쉬운 곳이라 띄워 두는 것이 목적이에요. 이 장면은 그 한 가지만 묻는 상황이라 발꿈치가 떠 있는지만 묻는 첫 문장이 맞고, 뒤의 말은 점검 항목을 더 얹은 것이에요.
    example: Are his heels floating off the mattress?
    exKo: 발꿈치가 매트리스에서 떠 있나요?

### 뉘앙스 3·1 context — B와 같음
지금:
    kind: context
    words:
    - w-pressure
    - w-point
    - w-pad
    word: pressure points
    ko: 압력점
    scenes:
    - who: 유도 전 환자에게
      icon: me
      en: Your pressure points are at risk of injury from the mattress.
      ok: false
      fix: We'll cushion your heels and any bony spots so nothing presses on them.
    - who: 수술 테크와
      icon: me
      en: Let's pad the pressure points before the drapes go on.
      ok: true
    - who: 수술 기록
      icon: board
      en: Pressure points padded and heels floated off the mattress.
      ok: true
    why: pressure points는 팀이 압력이 몰리는 곳을 짚는 말이에요. 환자에게 'at risk of injury'라고 하면 겁만 주니, 어디를 어떻게 받쳐 주는지 쉬운 말로 알려 줘요.

### 뉘앙스 3·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-pillow
    - w-calf
    - w-heel
    - w-pressure
    who: 수술 테크와 · 발꿈치 띄우기
    icon: me
    before:
    - ''
    - Put the pillow right under his heels.
    - ''
    options:
    - Let's pad the heels and lay them on the mattress.
    - Let's put the pillow under the calves so the heels float.
    - Put the pillow right under his heels.
    answer: Let's put the pillow under the calves so the heels float.
    notes:
      Let's pad the heels and lay them on the mattress.: 패딩을 해도 발꿈치가 매트리스에 닿아 있으면 눌림이 이어진다.
      Let's put the pillow under the calves so the heels float.: 베개를 종아리 밑에 받쳐 발꿈치가 떠 있게 한다. 발꿈치 압력을 줄이는 방법이다.
      Put the pillow right under his heels.: 발꿈치 밑에 베개를 괴면 발꿈치가 그대로 눌린다.
    why: 발꿈치를 띄우려면 종아리 밑을 받쳐요. 발꿈치 자체를 받치거나 매트리스에 두면 같은 자리가 계속 눌려요.
    ko: 발꿈치가 뜨도록 베개를 종아리 밑에 받칠게요

### order 3 — B와 같음
지금:
  ko 발꿈치 압력 완화 4문장 순서 · why 발꿈치를 띄우는 목표를 말하고, 그러려고 베개 위치를 정하고, 압력이 없는지 확인하고, 수술포 전에 한 번 더 봐요.
  - Let's float the heels off the mattress. | 발꿈치를 매트리스에서 띄울게요 | 목표
  - To do that, place a pillow under the calves, not the heels. | 그러려면 베개는 발꿈치가 아니라 종아리 밑에 받쳐요 | 방법
  - With them floating, check that there's no pressure on the bony points. | 떠 있는 상태에서 뼈 부위에 압력이 없는지 확인해요 | 확인
  - Let's check the pressure points again before we drape. | 수술포 덮기 전에 압력점을 한 번 더 확인해요 | 재확인

## 4. 체위 변경 팀 조율 — seed 바뀜, 전부 실음
- persona: Denise Park (순회간호사) · mood neutral · 협조적 · 지시를 받아 손을 맞춘다 · role colleague
- tagline: He's all set to turn whenever you're ready.
- brief: 체위 변경 시 팀 이동을 조율하세요.
- goals: ['구령으로 팀 이동을 통일한다', '이동 전 기도와 라인 담당을 확인한다']
- keyPhrases: ["Let's move on my count — one, two, three.", "Who's watching the airway and the lines?", 'Everyone ready before we roll?']
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 리더십 있음 · 명확히 구령한다
  - 옛 tagline: On my count, we'll roll him together — everybody ready?

### 4.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's move on my count — one, two, three.
  ko: 제 구령에 맞춰 옮길게요 — 하나, 둘, 셋.
  chunks: Let's move / on my count / — / one, two, three / .
  goal: 1 · tag: 구령 정하기 · icon: speaker
  why: on my count는 내 구령에 맞춘다는 고정 표현이에요. 숫자를 소리 내어 세면 모두가 같은 순간에 움직여요. 구령을 누가 맡는지는 팀 약속을 따라요.
  distractorsKo: ['구령에 맞춰 옮기기 전에 손 위치를 잡을게요.', '구령은 팀이 동시에 움직이게 해 줘요.']
  blank: move ← ['tilt', 'move', 'lock', 'stop']
  decoy: to the side
    decoy@0: to the side on my count — one, two, three.
    decoy@1: Let's move to the side — one, two, three.
    decoy@2: Let's move on my count to the side one, two, three.
    decoy@3: Let's move on my count — to the side.

### 4.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Who's watching the airway and the lines?
  ko: 기도랑 라인은 누가 보고 있나요?
  chunks: Who's watching / the airway / and the lines / ?
  goal: 2 · tag: 담당 질문 · icon: speech
  why: Who's ...?로 담당을 사람 이름으로 정하게 해요. 기도와 라인을 한 질문에 묶으면 한쪽을 빠뜨리지 않아요.
  distractorsKo: ['기도랑 라인은 몇 분이 보시나요?', '라인은 돌릴 때 가장 앞서 당겨져요.']
  blank: watching ← ['washing', 'watching', 'folding', 'stacking']
  decoy: Who's ready
    decoy@0: Who's ready the airway and the lines?
    decoy@1: Who's watching Who's ready and the lines?
    decoy@2: Who's watching the airway Who's ready?

### 4.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Everyone ready before we roll?
  ko: 옮기기 전에 다들 준비되셨나요?
  chunks: Everyone ready / before / we roll / ?
  goal: 1 · tag: 준비 확인 · icon: check
  why: Everyone ready?는 be동사를 줄여 움직이기 직전에 짧게 묻는 구어예요. before we roll이 시점을 정해요.
  distractorsKo: ['옮기기 전에 다들 장갑 끼셨나요?', '옮길 때는 여럿이 함께 힘을 써요.']
  blank: ready ← ['quiet', 'sterile', 'ready', 'seated']
  decoy: we scrub
    decoy@0: we scrub before we roll?
    decoy@1: Everyone ready we scrub we roll?
    decoy@2: Everyone ready before we scrub?
검토 B가 본 옛 값:
  en: Everyone ready before we roll?
  ko: 옮기기 전에 다들 준비되셨나요?
  chunks: Everyone ready / before we / roll / ?
  goal: 1 · tag: 준비 확인 · icon: check
  why: Everyone ready?는 be동사를 줄여 움직이기 직전에 짧게 묻는 구어예요. before we roll이 시점을 정해요.
  distractorsKo: ['옮기기 전에 다들 장갑 끼셨나요?', '옮길 때는 여럿이 함께 힘을 써요.']
  blank: ready ← ['quiet', 'sterile', 'ready', 'seated']
  decoy: scrub

### 4.3 — B와 다른 필드: 없음
지금:
  en: On my count, we'll roll him together — everybody ready?
  ko: 제 구령에 맞춰 같이 돌릴게요 — 다들 준비되셨나요?
  chunks: On my count, / we'll roll him / together / — everybody ready / ?
  goal: 1 · tag: 구령과 확인 · icon: speaker
  why: On my count로 신호를 먼저 정하고 — everybody ready?로 마지막 확인을 붙여요. together는 동시에 움직인다는 뜻이에요.
  distractorsKo: ['제 구령에 맞춰 같이 돌릴게요 — 다들 라인 정리하셨나요?', '돌릴 때는 한 분이 구령을 맡아서 같이 맞춰요.']
  blank: ready ← ['ready', 'sterile', 'masked', 'gowned']
  decoy: on the table
    decoy@0: on the table we'll roll him together — everybody ready?
    decoy@1: On my count, on the table together — everybody ready?
    decoy@2: On my count, we'll roll him on the table — everybody ready?
    decoy@3: On my count, we'll roll him together on the table?

### 4.4 — B와 다른 필드: 없음
지금:
  en: Let's confirm who's got the airway before we move him.
  ko: 옮기기 전에 기도는 누가 맡을지 확인할게요.
  chunks: Let's confirm / who's got / the airway / before we move him / .
  goal: 2 · tag: 담당 확정 · icon: check
  why: who's got the airway는 누가 맡았는지 묻는 구어예요. confirm은 정한 담당을 소리 내어 맞춰 본다는 뜻이에요.
  distractorsKo: ['옮기기 전에 기도를 맡을 분께 먼저 말할게요.', '기도를 미리 맡겨 두면 혼선이 줄어요.']
  blank: move ← ['move', 'bathe', 'feed', 'dress']
  decoy: is ready
    decoy@0: is ready who's got the airway before we move him.
    decoy@1: Let's confirm is ready the airway before we move him.
    decoy@2: Let's confirm who's got is ready before we move him.
    decoy@3: Let's confirm who's got the airway is ready.

### 4.5 — B와 다른 필드: distractorsKo
지금:
  en: I'll count to three, and then we roll together.
  ko: 제가 셋까지 세면 그때 같이 돌릴게요.
  chunks: I'll count / to three, / and then we roll / together / .
  goal: 1 · tag: 구령 약속 · icon: speaker
  why: I'll count to three로 내가 세겠다고 미리 말해 신호를 모두가 알게 해요. and then이 센 다음에야 움직인다는 순서를 정해요.
  distractorsKo: ['제가 다섯까지 세면 그때 같이 돌릴게요.', '구령 덕에 모두 같은 순간에 움직여요.']
  blank: roll ← ['lower', 'tilt', 'roll', 'wait']
  decoy: to five
    decoy@0: to five to three, and then we roll together.
    decoy@1: I'll count to five and then we roll together.
    decoy@2: I'll count to three, to five together.
    decoy@3: I'll count to three, and then we roll to five.
검토 B가 본 옛 값:
  en: I'll count to three, and then we roll together.
  ko: 제가 셋까지 세면 그때 같이 돌릴게요.
  chunks: I'll count / to three, / and then we roll / together / .
  goal: 1 · tag: 구령 약속 · icon: speaker
  why: I'll count to three로 내가 세겠다고 미리 말해 신호를 모두가 알게 해요. and then이 센 다음에야 움직인다는 순서를 정해요.
  distractorsKo: ['제가 다섯까지 세면 그때 같이 돌릴게요.', '구령이 있으면 힘이 쏠리지 않아요.']
  blank: roll ← ['lower', 'tilt', 'roll', 'wait']
  decoy: to five

### 뉘앙스 4·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-watch
    - w-airway
    - w-line
    - w-confirm
    cue: '순회간호사와: 환자를 돌리기 직전, 기도와 라인을 각각 누가 맡는지 짚어 확인하려 한다.'
    scale:
    - Is everyone set to move him?
    - Who's on the airway and the lines?
    - 'Airway, lines, Foley: who has each?'
    answerAt: 1
    why: 체위를 바꾸기 전에는 누가 무엇을 맡는지를 확인해요. '다들 준비됐어요?'는 아무도 구체적으로 답하지 않아도 넘어가기 쉬워요. 기도와 라인을 짚어 묻는 가운데 문장이 지금 필요한 확인이고, 마지막 문장은 도뇨관까지 한꺼번에 나열해 이 장면이 묻는 범위를 넘어요.
    example: Who's on the airway and the lines?
    exKo: 기도랑 라인은 누가 맡나요?

### 뉘앙스 4·1 context — B와 다름
지금:
    kind: context
    words:
    - w-count
    - w-roll
    - w-ready
    word: count
    ko: 구령
    scenes:
    - who: 순회간호사와
      icon: me
      en: Let's agree who calls the count before we roll him.
      ok: true
    - who: 수술팀 전체에게
      icon: me
      en: Wait for the count, then we all roll together.
      ok: true
    - who: 유도 전 환자에게
      icon: me
      en: On the count, we'll roll you once your airway and lines are secured.
      ok: false
      fix: Once you're asleep, we'll turn you together, slowly and carefully.
    why: count는 여럿이 동시에 움직이려고 박자를 맞추는 말이에요. 팀끼리는 누가 구령을 붙일지 정해 두면 돼요. 환자에게는 기도·라인 같은 말이 낯설고 불안하니, 천천히 함께 돌린다고 쉬운 말로 전해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-count
    - w-roll
    - w-ready
    word: count
    ko: 구령
    scenes:
    - who: 순회간호사와
      icon: me
      en: Let's agree who calls the count before we roll him.
      ok: true
    - who: 수술팀 전체에게
      icon: me
      en: Wait for the count, then we all roll together.
      ok: true
    - who: 유도 전 환자에게
      icon: me
      en: On the count, we'll roll you once your airway and lines are secured.
      ok: false
      fix: We'll turn you together, slowly, and I'll tell you before we start.
    why: count는 여럿이 동시에 움직이려고 박자를 맞추는 말이에요. 팀끼리는 누가 구령을 붙일지 정해 두면 돼요. 환자에게는 기도·라인 같은 말이 낯설고 불안하니, 천천히 함께 돌린다고 쉬운 말로 전해요.

### 뉘앙스 4·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-airway
    - w-line
    - w-move
    - w-roll
    who: 순회간호사와 · 체위 변경 전 역할 확인
    icon: me
    before:
    - ''
    - We'll just roll him and sort out roles as we go.
    - ''
    options:
    - We'll just roll him and sort out roles as we go.
    - Everyone knows their jobs, so let's roll.
    - Let's agree who has the airway and the lines before we roll.
    answer: Let's agree who has the airway and the lines before we roll.
    notes:
      We'll just roll him and sort out roles as we go.: 움직이면서 역할을 정하자는 말이다. 가장 위험한 순간에 담당이 비는 사람이 생길 수 있다.
      Everyone knows their jobs, so let's roll.: 알 것이라 넘겨 버려서 실제로 누가 맡았는지 확인되지 않는다.
      Let's agree who has the airway and the lines before we roll.: 돌리기 전에 기도와 라인 담당을 정한다. 움직이는 순간에 빠지는 것이 없게 한다.
    why: 체위를 바꿀 때는 움직이기 전에 기도·라인·도뇨관 담당을 소리 내어 정해요. 기도는 마취과가 맡는 것이 일반적이라, 간호사는 그 담당이 누구인지를 확인해요.
    ko: 돌리기 전에 기도랑 라인을 누가 맡는지 정해요

### order 4 — B와 같음
지금:
  ko 체위 변경 조율 4문장 순서 · why 기도와 라인 담당을 먼저 정하고, 준비를 확인한 뒤, 구령에 맞춰 함께 돌리고, 돌린 뒤 정렬과 라인을 다시 봐요.
  - Who's got the airway, and who's got the lines? | 기도는 누가, 라인은 누가 맡았나요 | 담당
  - Good. Is everyone ready before we roll? | 좋아요. 돌리기 전에 다들 준비됐나요 | 준비
  - On my count, we'll roll him together — one, two, three. | 제 구령에 맞춰 같이 돌려요 — 하나, 둘, 셋 | 구령
  - Now that he's turned, let's recheck the lines and his alignment. | 돌렸으니 라인과 정렬을 다시 확인해요 | 재확인

## 5. 유도 후 체위 확인 — seed 바뀜, 전부 실음
- persona: Laura Simmons (순회간호사) · mood neutral · 효율을 중시함 · 진행을 서두르는 편이다 · role colleague
- tagline: Induction's done and anesthesia's happy — okay to start prepping?
- brief: 마취 유도 후 체위와 정렬을 다시 확인하세요.
- goals: ['유도 후 정렬과 압력점을 재점검한다', '유도 중 이동이 없었는지 확인한다']
- keyPhrases: ["Now that he's asleep, let's recheck his positioning.", 'Are his arms still in neutral and well padded?', "Let's confirm nothing shifted during induction."]
- 바뀐 seed 필드: persona.speakingStyle, persona.personality, tagline
  - 옛 persona: 순회간호사 · neutral · 꼼꼼함 · 항목별로 확인한다
  - 옛 tagline: Now that he's under, let's recheck his alignment and all the pressure points.

### 5.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Now that he's asleep, let's recheck his positioning.
  ko: 잠드셨으니 자세를 다시 확인할게요.
  chunks: Now that he's asleep, / let's recheck / his positioning / .
  goal: 1 · tag: 재확인 · icon: redo
  why: Now that이 환자가 잠든 지금이 새 상황이라고 알려요. recheck의 re-가 이미 한 확인을 다시 한다는 뜻이에요.
  distractorsKo: ['잠드셨으니 모니터 선을 다시 정리할게요.', '유도 뒤엔 스스로 몸을 못 가눠요.']
  blank: positioning ← ['bedding', 'positioning', 'clothing', 'monitoring']
  decoy: his monitors
    decoy@0: his monitors let's recheck his positioning.
    decoy@1: Now that he's asleep, his monitors his positioning.
    decoy@2: Now that he's asleep, let's recheck his monitors.

### 5.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Are his arms still in neutral and well padded?
  ko: 팔이 아직 중립 자세로 잘 패딩되어 있나요?
  chunks: Are / his arms still / in neutral / and well padded / ?
  goal: 1 · tag: 팔 상태 · icon: magnify
  why: still이 아까 잡은 자세가 지금까지 유지되는지 묻는 신호예요. neutral and well padded 두 조건을 한 질문에 묶어요.
  distractorsKo: ['팔이 아직 중립으로 잘 패딩됐는지 눈으로 보셨어요?', '마취 중에는 팔에 힘이 하나도 없어요.']
  blank: neutral ← ['flexion', 'traction', 'spasm', 'neutral']
  decoy: on the rail
    decoy@0: on the rail his arms still in neutral and well padded?
    decoy@1: Are on the rail in neutral and well padded?
    decoy@2: Are his arms still on the rail and well padded?
    decoy@3: Are his arms still in neutral on the rail?

### 5.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's confirm nothing shifted during induction.
  ko: 유도 중에 자세가 밀리지 않았는지 확인할게요.
  chunks: Let's confirm / nothing shifted / during induction / .
  goal: 2 · tag: 이동 확인 · icon: check
  why: nothing shifted는 아무것도 움직이지 않았다는 뜻으로, 밀림이 없는 상태를 확인해요. during induction이 점검할 시간대를 정해요.
  distractorsKo: ['유도 중에 자세가 밀렸으면 그 자리에서 바로잡을게요.', '유도 중에는 조금씩 밀릴 때도 종종 생겨요.']
  blank: shifted ← ['bled', 'shifted', 'dripped', 'spilled']
  decoy: during transport
    decoy@0: during transport nothing shifted during induction.
    decoy@1: Let's confirm during transport during induction.
    decoy@2: Let's confirm nothing shifted during transport.

### 5.3 — B와 다른 필드: distractorsKo
지금:
  en: Let's recheck his alignment now that he's under.
  ko: 마취가 들어갔으니 정렬을 다시 확인할게요.
  chunks: Let's recheck / his alignment / now that he's under / .
  goal: 1 · tag: 정렬 재확인 · icon: redo
  why: now that he's under에서 under는 마취 아래에 있다는 뜻의 구어예요. now that이 달라진 상황을 이유로 내세워요.
  distractorsKo: ['마취가 들어갔으니 정렬을 확인할 동료를 부를게요.', '근육이 풀린 몸은 정렬이 쉽게 틀어져요.']
  blank: under ← ['awake', 'walking', 'under', 'standing']
  decoy: his gown
    decoy@0: his gown his alignment now that he's under.
    decoy@1: Let's recheck his gown now that he's under.
    decoy@2: Let's recheck his alignment his gown.
검토 B가 본 옛 값:
  en: Let's recheck his alignment now that he's under.
  ko: 마취가 들어갔으니 정렬을 다시 확인할게요.
  chunks: Let's recheck / his alignment / now that he's under / .
  goal: 1 · tag: 정렬 재확인 · icon: redo
  why: now that he's under에서 under는 마취 아래에 있다는 뜻의 구어예요. now that이 달라진 상황을 이유로 내세워요.
  distractorsKo: ['마취가 들어갔으니 정렬을 확인할 동료를 부를게요.', '정렬이 마취 뒤에 틀어지는 때가 많아요.']
  blank: under ← ['awake', 'walking', 'under', 'standing']
  decoy: his gown

### 5.4 — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: His muscles relax after he's induced, so let's check his pressure points.
  ko: 유도 뒤에는 근육이 풀리니 압력점을 확인해요.
  chunks: His muscles relax / after he's induced, / so / let's check / his pressure points / .
  goal: 2 · tag: 이유 설명 · icon: magnify
  why: after he's induced가 근육이 풀리는 때를, so let's check가 그 결과로 할 일을 이어요. 이유를 먼저 말하고 제안하면 같이 확인하자는 말로 들려요.
  distractorsKo: ['유도 뒤에는 혈압이 떨어지니 압력점을 확인해요.', '풀린 근육은 환자가 자세를 못 바꿔요.']
  blank: relax ← ['tighten', 'shiver', 'swell', 'relax']
  decoy: for a few minutes,
    decoy@0: for a few minutes, after he's induced, so let's check his pressure points.
    decoy@1: His muscles relax for a few minutes, so let's check his pressure points.
    decoy@2: His muscles relax after he's induced, for a few minutes, let's check his pressure points.
    decoy@3: His muscles relax after he's induced, so for a few minutes, his pressure points.
    decoy@4: His muscles relax after he's induced, so let's check for a few minutes,.
검토 B가 본 옛 값:
  en: Nothing should have moved while we were inducing him.
  ko: 유도하는 동안 아무것도 움직이지 않았어야 해요.
  chunks: Nothing should / have moved / while we were inducing / him / .
  goal: 2 · tag: 기대 상태 · icon: compass
  why: should have p.p.는 그랬어야 한다는 기대를 말해요. 지금 그대로인지 확인해야 하는 이유를 깔아 줘요.
  distractorsKo: ['유도하는 동안 아무도 몸을 건드리지 않았어야 해요.', '유도하는 동안 근육에서 점점 힘이 빠져요.']
  blank: moved ← ['dropped', 'leaked', 'expired', 'moved']
  decoy: have rested

### 뉘앙스 5·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-asleep
    - w-recheck
    - w-induction
    - w-shift
    cue: '순회간호사와: 마취 유도가 끝난 직후, 유도 중에 자세가 밀렸는지를 확인하려 한다.'
    scale:
    - Does he look the same as before?
    - Did anything shift during induction?
    - Did induction shift his head, arms, or hips?
    answerAt: 1
    why: 유도 뒤에는 근육이 풀려 자세가 밀릴 수 있어요. 전과 같아 보이냐고 막연히 물으면 어디를 볼지 흐리고, 머리·팔·엉덩이를 다 늘어놓으면 이 장면의 짧은 확인을 넘어요. 유도 중에 밀린 게 있는지 짚는 가운데 문장이 맞아요.
    example: Did anything shift during induction?
    exKo: 유도 중에 밀린 게 있나요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-asleep
    - w-recheck
    - w-induction
    - w-shift
    cue: '순회간호사와: 마취 유도가 끝난 직후, 유도 중에 자세가 밀렸는지를 확인하려 한다.'
    scale:
    - Does he look the same as before?
    - Did anything shift during induction?
    - Did induction shift his head, arms, or hips?
    answerAt: 0
    why: 유도 뒤에는 환자가 스스로 자세를 바로잡지 못하므로 팀이 다시 확인해요. 이 장면은 유도 전후가 같은지를 가볍게 확인하는 상황이라 첫 문장이 맞고, 뒤의 문장은 확인 항목을 더 구체적으로 좁혀 가요.
    example: Did anything shift during induction?
    exKo: 유도 중에 밀린 게 있나요?

### 뉘앙스 5·1 context — B와 같음
지금:
    kind: context
    words:
    - w-recheck
    - w-position
    - w-alignment
    word: recheck
    ko: 다시 확인하다
    scenes:
    - who: 순회간호사와
      icon: me
      en: Now that he's asleep, let's recheck his position.
      ok: true
    - who: 유도 전 환자에게
      icon: me
      en: After induction we'll recheck your positioning for any shift in alignment.
      ok: false
      fix: Once you're asleep, we'll check again that you're lying comfortably and safely.
    - who: 수술 기록
      icon: board
      en: Position recheck done after induction; arms padded and neutral.
      ok: true
    why: recheck는 유도 뒤에 자세를 다시 보는 팀의 확인이에요. 환자에게 shift나 alignment 같은 말을 쓰면 낯설어요. 잠든 뒤에도 다시 살펴 편하고 안전하게 해 둔다고 전해요.

### 뉘앙스 5·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-asleep
    - w-recheck
    - w-shift
    who: 순회간호사와 · 유도 직후 확인
    icon: me
    before:
    - ''
    - He's asleep, so the position can't have changed.
    - ''
    options:
    - He's asleep now, so let's recheck that nothing shifted.
    - We checked before induction, so we can skip it.
    - He's asleep, so the position can't have changed.
    answer: He's asleep now, so let's recheck that nothing shifted.
    notes:
      He's asleep now, so let's recheck that nothing shifted.: 잠든 뒤에는 환자가 스스로 고칠 수 없으니 팀이 다시 본다. 유도 직후 확인이다.
      We checked before induction, so we can skip it.: 유도 전에 본 것으로 충분하다고 여긴다. 유도 중에 달라졌을 수 있다.
      He's asleep, so the position can't have changed.: 잠들었으니 그대로일 것이라고 단정한다. 유도 중에 밀렸을 가능성을 놓친다.
    why: 마취가 들어가면 근육이 풀려 자세가 달라질 수 있어서 유도 뒤에 다시 확인하는 것이 실무예요.
    ko: 이제 잠드셨으니 밀린 게 없는지 다시 확인해요

### order 5 — B와 같음
지금:
  ko 유도 후 체위 확인 4문장 순서 · why 잠든 뒤 재확인을 선언하고, 팔부터 보고, 나머지가 밀리지 않았는지 보고, 바로잡은 뒤 수술포 전에 다시 확인해요.
  - Now that he's asleep, let's recheck his positioning. | 잠드셨으니 자세를 다시 확인할게요 | 선언
  - Let's start with his arms — are they still in neutral and well padded? | 팔부터 볼게요 — 아직 중립이고 패딩이 잘 돼 있나요 | 팔
  - Good. Now check that nothing else shifted during induction. | 좋아요. 이제 유도 중에 다른 건 밀리지 않았는지 확인해요 | 나머지
  - Let's fix anything that moved, then recheck it before we drape. | 움직인 건 바로잡고 수술포 전에 다시 확인해요 | 교정

## 6. 복와위 준비 — seed 바뀜, 전부 실음
- persona: Greg Halloran (마취과 의사) · mood neutral · 안전 우선 · 체크리스트처럼 말한다 · role colleague
- tagline: We're about to go prone — what do you need set up on your end?
- brief: 복와위를 위한 준비와 지지대를 세팅하세요.
- goals: ['복와위 지지대와 패딩을 준비한다', '안전한 flip을 위해 인력을 확보한다']
- keyPhrases: ["Let's position the chest rolls to keep the abdomen free.", 'We need enough hands before we flip him prone.', 'Protect the face and eyes with proper padding.']
- 바뀐 seed 필드: tagline
  - 옛 persona: 마취과 의사 · neutral · 안전 우선 · 체크리스트처럼 말한다
  - 옛 tagline: Let's set up the prone frame and get our chest rolls ready before we flip him.

### 6.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's position the chest rolls to keep the abdomen free.
  ko: 복부가 눌리지 않게 가슴 롤 위치를 잡을게요.
  chunks: Let's position / the chest rolls / to keep / the abdomen free / .
  goal: 1 · tag: 롤 위치 · icon: shield
  why: to keep the abdomen free가 목적을 말해요. free는 눌리지 않고 자유로운 상태를 뜻해요.
  distractorsKo: ['숨쉬기 편하도록 가슴 롤 위치를 잡을게요.', '복부가 눌리면 숨쉬기가 더 힘들어요.']
  blank: free ← ['warm', 'free', 'dry', 'quiet']
  decoy: the head rest
    decoy@0: the head rest the chest rolls to keep the abdomen free.
    decoy@1: Let's position the head rest to keep the abdomen free.
    decoy@2: Let's position the chest rolls the head rest the abdomen free.
    decoy@3: Let's position the chest rolls to keep the head rest.

### 6.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: We need enough hands before we flip him prone.
  ko: 복와위로 뒤집기 전에 손이 충분히 필요해요.
  chunks: We need / enough hands / before / we flip him prone / .
  goal: 2 · tag: 인력 확보 · icon: handshake2
  why: hands는 손이 아니라 일손, 즉 인력이라는 관용 표현이에요. before we flip이 움직이기 전에 모아야 한다는 순서를 정해요.
  distractorsKo: ['뒤집을 때는 머리와 몸이 나란히 돌아가요.', '복와위에서는 얼굴을 한쪽으로 돌려 둬요.']
  blank: hands ← ['gowns', 'chairs', 'hands', 'tables']
  decoy: we flip him supine
    decoy@0: we flip him supine enough hands before we flip him prone.
    decoy@1: We need we flip him supine before we flip him prone.
    decoy@2: We need enough hands we flip him supine we flip him prone.
    decoy@3: We need enough hands before we flip him supine.
검토 B가 본 옛 값:
  en: We need enough hands before we flip him prone.
  ko: 복와위로 뒤집기 전에 손이 충분히 필요해요.
  chunks: We need / enough hands / before we flip / him prone / .
  goal: 2 · tag: 인력 확보 · icon: handshake2
  why: hands는 손이 아니라 일손, 즉 인력이라는 관용 표현이에요. before we flip이 움직이기 전에 모아야 한다는 순서를 정해요.
  distractorsKo: ['뒤집을 때는 머리와 몸이 나란히 돌아가요.', '복와위에서는 얼굴을 한쪽으로 돌려 둬요.']
  blank: hands ← ['gowns', 'chairs', 'hands', 'tables']
  decoy: him supine

### 6.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Protect the face and eyes with proper padding.
  ko: 얼굴과 눈은 적절한 패딩으로 보호하세요.
  chunks: Protect / the face and eyes / with proper padding / .
  goal: 1 · tag: 얼굴 보호 · icon: shield
  why: 보호 대상 둘을 and로 묶어 한 번에 말해요. proper는 상황에 알맞다는 뜻이에요.
  distractorsKo: ['얼굴과 눈을 보호하고 나서 거울로 한 번 보세요.', '복와위에서는 얼굴과 눈에 압력이 걸려요.']
  blank: proper ← ['thin', 'wet', 'proper', 'spare']
  decoy: the knees and feet
    decoy@0: the knees and feet the face and eyes with proper padding.
    decoy@1: Protect the knees and feet with proper padding.
    decoy@2: Protect the face and eyes the knees and feet.
검토 B가 본 옛 값:
  en: Protect the face and eyes with proper padding.
  ko: 얼굴과 눈은 적절한 패딩으로 보호하세요.
  chunks: Protect the face / and eyes / with proper padding / .
  goal: 1 · tag: 얼굴 보호 · icon: shield
  why: 보호 대상 둘을 and로 묶어 한 번에 말해요. proper는 상황에 알맞다는 뜻이에요.
  distractorsKo: ['얼굴과 눈을 보호하고 나서 거울로 한 번 보세요.', '복와위에서는 얼굴과 눈에 압력이 걸려요.']
  blank: proper ← ['thin', 'wet', 'proper', 'spare']
  decoy: are padded

### 6.3 — B와 다른 필드: 없음
지금:
  en: Let's set up the prone frame and get our chest rolls ready before we flip him.
  ko: 뒤집기 전에 복와위 지지대를 세팅하고 가슴 롤을 준비할게요.
  chunks: Let's set up / the prone frame / and get our chest rolls / ready before we flip him / .
  goal: 1 · tag: 장비 세팅 · icon: gear
  why: set up과 get ready는 순서대로 하는 두 준비 동작이에요. before we flip him이 마감 시점이에요.
  distractorsKo: ['복와위 지지대를 세팅하려고 바닥 공간을 비워 둘게요.', '복와위 지지대는 가슴과 골반을 받쳐서 복부를 비워 줘요.']
  blank: frame ← ['stirrup', 'tower', 'frame', 'monitor']
  decoy: the arm boards
    decoy@0: the arm boards the prone frame and get our chest rolls ready before we flip him.
    decoy@1: Let's set up the arm boards and get our chest rolls ready before we flip him.
    decoy@2: Let's set up the prone frame the arm boards ready before we flip him.
    decoy@3: Let's set up the prone frame and get our chest rolls the arm boards.

### 6.4 — B와 다른 필드: chunks
지금:
  en: Make sure we have enough staff before we turn him prone.
  ko: 복와위로 돌리기 전에 인력이 충분한지 확인하세요.
  chunks: Make sure / we have enough staff / before / we turn him prone / .
  goal: 2 · tag: 인력 확인 · icon: check
  why: we로 팀 전체의 일임을 말해요. before we turn him prone이 확인해야 할 시점이에요.
  distractorsKo: ['인력이 충분하면 누가 구령을 맡을지 정하세요.', '인력이 부족하면 돌리는 도중에 균형을 잃어요.']
  blank: staff ← ['staff', 'pumps', 'pens', 'beds']
  decoy: him supine
    decoy@0: him supine we have enough staff before we turn him prone.
    decoy@1: Make sure him supine before we turn him prone.
    decoy@2: Make sure we have enough staff him supine we turn him prone.
    decoy@3: Make sure we have enough staff before him supine.
검토 B가 본 옛 값:
  en: Make sure we have enough staff before we turn him prone.
  ko: 복와위로 돌리기 전에 인력이 충분한지 확인하세요.
  chunks: Make sure / we have enough staff / before we turn / him prone / .
  goal: 2 · tag: 인력 확인 · icon: check
  why: we로 팀 전체의 일임을 말해요. before we turn him prone이 확인해야 할 시점이에요.
  distractorsKo: ['인력이 충분하면 누가 구령을 맡을지 정하세요.', '인력이 부족하면 돌리는 도중에 균형을 잃어요.']
  blank: staff ← ['staff', 'pumps', 'pens', 'beds']
  decoy: him supine

### 6.5 — B와 다른 필드: 없음
지금:
  en: I'll pad his face carefully once he's flipped.
  ko: 뒤집고 나면 얼굴을 조심스럽게 패딩할게요.
  chunks: I'll pad / his face carefully / once he's flipped / .
  goal: 1 · tag: 얼굴 패딩 · icon: handshake2
  why: once he's flipped가 뒤집힌 직후라는 시점을 정해요. carefully는 건드리는 방식을 조심스럽게로 한정해요.
  distractorsKo: ['얼굴을 패딩할 패드를 뒤집기 전에 꺼내 둘게요.', '뒤집힌 얼굴은 한쪽 뺨에 압력이 걸려요.']
  blank: pad ← ['rinse', 'shave', 'pad', 'warm']
  decoy: once he's asleep
    decoy@0: once he's asleep his face carefully once he's flipped.
    decoy@1: I'll pad once he's asleep once he's flipped.
    decoy@2: I'll pad his face carefully once he's asleep.

### 뉘앙스 6·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-flip
    - w-prone
    - w-ready
    cue: '마취과 의사와: 복와위로 뒤집기 전에, 기도가 확보되었는지 마취과의 신호를 기다리며 확인한다.'
    scale:
    - Ready when you are.
    - Are you ready for us to flip him?
    - Airway secure? Then we flip on your say.
    answerAt: 2
    why: 복와위로 뒤집는 순간에는 기도 관리가 마취과의 몫이라 신호도 마취과에서 받아요. 가장 강한 마지막 문장은 기도 확보를 먼저 묻고 마취과의 신호에 맞추겠다고 해서 이 장면이 필요로 하는 순서를 모두 담았어요.
    example: Airway secure? Then we'll flip him on your say.
    exKo: 기도 확보됐나요? 그럼 말씀하시면 뒤집을게요.

### 뉘앙스 6·1 context — B와 같음
지금:
    kind: context
    words:
    - w-prone
    - w-flip
    - w-ready
    word: prone
    ko: 복와위의
    scenes:
    - who: 마취과 의사와
      icon: me
      en: We'll turn him prone once you say the airway is secure.
      ok: true
    - who: 유도 전 환자에게
      icon: me
      en: Prone positioning carries a risk of pressure injury and vision loss.
      ok: false
      fix: After you're asleep, we'll turn you onto your stomach and cushion your face and eyes carefully.
    - who: 수술 기록
      icon: board
      en: Placed prone with chest rolls; face and eyes padded.
      ok: true
    why: prone은 팀끼리의 정확한 체위 용어예요. 환자에게 위험을 나열하듯 말하면 겁이 나요. 어떻게 돌리고 얼굴과 눈을 어떻게 받치는지를 쉬운 말로 전해요.

### 뉘앙스 6·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-flip
    - w-prone
    - w-position
    - w-roll
    who: 마취과 의사와 · 복와위 전 준비
    icon: me
    before:
    - ''
    - We're ready, so I'll flip him now.
    - ''
    options:
    - We're ready, so I'll flip him now.
    - We're ready, so you can finish later.
    - The rolls are set. Tell us when you're ready, then we'll flip.
    answer: The rolls are set. Tell us when you're ready, then we'll flip.
    notes:
      We're ready, so I'll flip him now.: 마취과의 신호 없이 혼자 시작한다. 기도 관리 중인 사람과 박자가 어긋난다.
      We're ready, so you can finish later.: 마취과가 하던 일을 나중으로 미루게 한다. 뒤집는 순간의 기도 준비를 건너뛰게 만든다.
      The rolls are set. Tell us when you're ready, then we'll flip.: 준비가 끝났음을 알리되 마취과가 신호를 줄 때까지 기다린다. 기도를 맡은 사람의 준비를 존중한다.
    why: 체위를 바꾸는 순간에는 기도를 맡은 마취과가 신호를 주도록 맞춰요. 간호사는 준비 상태를 알리고 신호를 기다려요.
    ko: 롤은 준비됐어요. 준비되시면 말씀해 주세요, 그때 뒤집을게요

### order 6 — B와 같음
지금:
  ko 복와위 준비 4문장 순서 · why 장비를 먼저 준비하고, 인력을 확인한 뒤, 뒤집은 직후 얼굴을 패딩하고, 그 뒤 눈과 복부를 확인해요.
  - Let's set up the prone frame and get our chest rolls ready. | 복와위 지지대를 세팅하고 가슴 롤을 준비할게요 | 장비
  - With that ready, make sure we have enough staff to turn him. | 준비가 되면 돌릴 인력이 충분한지 확인하세요 | 인력
  - Once he's flipped, I'll pad his face carefully. | 뒤집고 나면 얼굴을 조심스럽게 패딩할게요 | 얼굴
  - After that, check that his eyes are protected and his abdomen is free. | 그다음 눈이 보호됐고 복부가 눌리지 않는지 확인하세요 | 확인

## 7. 쇄석위 다리 거치 — seed 바뀜, 전부 실음
- persona: Olivia Frank (수술 테크) · mood neutral · 세심함 · 동작을 맞춰 말한다 · role colleague
- tagline: Stirrups are up and locked — want me to start with his left leg?
- brief: 쇄석위에서 다리를 안전하게 거치하세요.
- goals: ['양 다리를 동시에 거상해 고관절을 보호한다', '비골신경 압박을 예방한다']
- keyPhrases: ['Raise both legs into the stirrups together.', 'Keep the hips flexed but not over-rotated.', 'Watch the peroneal nerve against the stirrup post.']
- 바뀐 seed 필드: tagline
  - 옛 persona: 수술 테크 · neutral · 세심함 · 동작을 맞춰 말한다
  - 옛 tagline: Let's raise both legs into the stirrups at the same time to protect his hips.

### 7.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Raise both legs into the stirrups together.
  ko: 양쪽 다리를 동시에 등자에 올려 주세요.
  chunks: Raise both legs / into the stirrups / together / .
  goal: 1 · tag: 동시 거상 · icon: hospital
  why: together가 한쪽씩이 아니라 같은 순간에 올린다는 뜻이에요. both legs로 대상을 두 다리 모두로 한정해요.
  distractorsKo: ['다리를 올린 다음에 발 위치를 봐 주세요.', '등자는 다리를 받치는 높이가 조절돼요.']
  blank: together ← ['early', 'together', 'quietly', 'firmly']
  decoy: over the rail
    decoy@0: over the rail into the stirrups together.
    decoy@1: Raise both legs over the rail together.
    decoy@2: Raise both legs into the stirrups over the rail.

### 7.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Keep the hips flexed but not over-rotated.
  ko: 고관절은 굽히되 과하게 회전시키지 마세요.
  chunks: Keep the hips / flexed / but not over-rotated / .
  goal: 1 · tag: 관절 범위 · icon: shield
  why: A but not B 구조라 굽히는 것은 두고 과한 회전만 막아요. over-rotated는 정상 범위를 넘게 돌렸다는 뜻이에요.
  distractorsKo: ['고관절을 굽혔으면 무릎 바깥쪽 패딩을 보세요.', '고관절은 과하게 돌리면 손상을 입어요.']
  blank: flexed ← ['locked', 'tucked', 'flexed', 'lowered']
  decoy: but not over-padded
    decoy@0: but not over-padded flexed but not over-rotated.
    decoy@1: Keep the hips but not over-padded but not over-rotated.
    decoy@2: Keep the hips flexed but not over-padded.

### 7.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Watch the peroneal nerve against the stirrup post.
  ko: 등자 기둥에 비골신경이 눌리지 않는지 살펴보세요.
  chunks: Watch / the peroneal nerve / against the stirrup post / .
  goal: 2 · tag: 신경 확인 · icon: magnify
  why: against the post는 눌리는 지점을 말해요. Watch는 눈을 떼지 않고 계속 본다는 뜻이에요.
  distractorsKo: ['등자 기둥 쪽 비골신경을 보려고 조명을 맞추세요.', '비골신경은 무릎 바깥쪽 얕은 곳을 지나가요.']
  blank: peroneal ← ['peroneal', 'radial', 'ulnar', 'femoral']
  decoy: on the table
    decoy@0: on the table the peroneal nerve against the stirrup post.
    decoy@1: Watch on the table against the stirrup post.
    decoy@2: Watch the peroneal nerve on the table.

### 7.3 — B와 다른 필드: 없음
지금:
  en: Let's raise both legs into the stirrups at the same time to protect his hips.
  ko: 고관절을 보호하려면 양쪽 다리를 동시에 등자에 올릴게요.
  chunks: Let's raise / both legs / into the stirrups / at the same time / to protect his hips / .
  goal: 1 · tag: 동시 거상 · icon: hospital
  why: to protect his hips가 동시에 올리는 이유를 말해요. at the same time은 같은 순간이라는 뜻의 구예요.
  distractorsKo: ['허리를 보호하려면 양쪽 다리를 동시에 등자에 올릴게요.', '고관절은 다리를 벌린 채 오래 굽히면 부담을 받아요.']
  blank: protect ← ['measure', 'protect', 'mark', 'drape']
  decoy: to protect his back
    decoy@0: to protect his back both legs into the stirrups at the same time to protect his hips.
    decoy@1: Let's raise to protect his back into the stirrups at the same time to protect his hips.
    decoy@2: Let's raise both legs to protect his back at the same time to protect his hips.
    decoy@3: Let's raise both legs into the stirrups to protect his back to protect his hips.
    decoy@4: Let's raise both legs into the stirrups at the same time to protect his back.

### 7.4 — B와 다른 필드: 없음
지금:
  en: Let's check both sides for pressure on the peroneal nerve.
  ko: 양쪽 다 비골신경에 압박이 있는지 확인할게요.
  chunks: Let's check / both sides / for pressure / on the peroneal nerve / .
  goal: 2 · tag: 양쪽 확인 · icon: magnify
  why: both sides로 한쪽만 보고 끝내지 않는다는 점을 짚어요. for pressure on the peroneal nerve가 확인 대상을 정확히 말해요.
  distractorsKo: ['압박이 보이면 바로 등자를 조정할게요.', '비골신경은 등자 기둥에 닿으면 압박을 받아요.']
  blank: pressure ← ['tension', 'pressure', 'bleeding', 'swelling']
  decoy: on the stirrup boots
    decoy@0: on the stirrup boots both sides for pressure on the peroneal nerve.
    decoy@1: Let's check on the stirrup boots for pressure on the peroneal nerve.
    decoy@2: Let's check both sides on the stirrup boots on the peroneal nerve.
    decoy@3: Let's check both sides for pressure on the stirrup boots.

### 7.5 — B와 다른 필드: 없음
지금:
  en: Make sure the hips aren't rotated too far in the stirrups.
  ko: 등자 안에서 고관절이 과하게 돌아가지 않았는지 확인하세요.
  chunks: Make sure / the hips aren't / rotated too far / in the stirrups / .
  goal: 1 · tag: 회전 확인 · icon: check
  why: aren't rotated too far처럼 정도를 넘은 회전을 부정으로 확인해요. in the stirrups가 확인할 위치를 정해요.
  distractorsKo: ['등자 안에서 고관절이 과하게 돌아갔으면 바로 되돌리세요.', '등자 안에서 고관절이 과하게 돌아가면 골반이 틀어져요.']
  blank: far ← ['far', 'long', 'fast', 'often']
  decoy: on the bed
    decoy@0: on the bed the hips aren't rotated too far in the stirrups.
    decoy@1: Make sure on the bed rotated too far in the stirrups.
    decoy@2: Make sure the hips aren't on the bed in the stirrups.
    decoy@3: Make sure the hips aren't rotated too far on the bed.

### 뉘앙스 7·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-raise
    - w-leg
    - w-stirrup
    - w-hip
    cue: '수술 테크와: 쇄석위로 다리를 올리려 하는데, 한쪽씩 올릴지 양쪽을 한 번에 올릴지 방법을 짚어 맞춘다.'
    scale:
    - Can we lift his legs now?
    - Can we raise both legs together?
    - Both legs up together, hips not twisted?
    answerAt: 1
    why: 쇄석위에서는 한쪽 다리만 먼저 올리면 고관절이 틀어질 수 있어서 두 다리를 함께 올려요. 이 장면은 방법을 짚는 상황이라 '함께'를 말한 가운데 문장이 맞고, 마지막 문장은 고관절 상태까지 덧붙여 지금 필요한 확인보다 앞서가요.
    example: Can we raise both legs together?
    exKo: 양쪽 다리를 함께 올릴까요?

### 뉘앙스 7·1 context — B와 같음
지금:
    kind: context
    words:
    - w-peroneal
    - w-nerve
    - w-watch
    - w-stirrup
    word: peroneal nerve
    ko: 비골신경
    scenes:
    - who: 수술 테크와
      icon: me
      en: Watch the peroneal nerve where the leg meets the stirrup post.
      ok: true
    - who: 수술 기록
      icon: board
      en: Peroneal nerve padded at both stirrup posts; no pressure noted.
      ok: true
    - who: 유도 전 환자에게
      icon: me
      en: The stirrup could compress your peroneal nerve and cause foot drop.
      ok: false
      fix: We'll cushion the outside of your knee so nothing presses on the nerve there.
    why: peroneal nerve는 팀끼리 압박 부위를 가리킬 때 쓰는 정확한 말이에요. 환자에게 'foot drop' 같은 결과를 먼저 말하면 겁만 커져요. 어디를 어떻게 받치는지를 쉬운 말로 알려 줘요.

### 뉘앙스 7·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-raise
    - w-leg
    - w-stirrup
    - w-hip
    - w-protect
    who: 수술 테크와 · 다리 거치
    icon: me
    before:
    - ''
    - Just lift one leg, then the other.
    - ''
    options:
    - Let's raise both legs together to protect his hips.
    - Let's lift both legs as high as they'll go.
    - Just lift one leg, then the other.
    answer: Let's raise both legs together to protect his hips.
    notes:
      Let's raise both legs together to protect his hips.: 두 다리를 같이 올려 고관절이 틀어지지 않게 한다. 쇄석위에서 흔히 지키는 방법이다.
      Let's lift both legs as high as they'll go.: 높이만 앞세운다. 다리와 고관절이 편안한 범위를 넘을 수 있다.
      Just lift one leg, then the other.: 한쪽씩 올리면 올리는 사이 고관절이 한쪽으로 틀어질 수 있다.
    why: 쇄석위에서 다리는 두 다리를 함께 올리고 함께 내리는 것이 일반적이에요. 높이와 각도는 기관 정책과 집도의의 필요에 맞춰요.
    ko: 고관절을 보호하려고 양쪽 다리를 함께 올릴게요

### order 7 — B와 같음
지금:
  ko 쇄석위 다리 거치 4문장 순서 · why 두 다리를 함께 올리고, 올린 뒤 고관절 범위를 지키고, 양쪽 신경을 확인한 다음, 눌림이 보이면 알려 조정해요.
  - Raise both legs into the stirrups together. | 양쪽 다리를 동시에 등자에 올려 주세요 | 거상
  - Once they're up, keep the hips flexed but not over-rotated. | 올렸으면 고관절은 굽히되 과하게 돌리지 마세요 | 범위
  - After that, check both sides for pressure on the peroneal nerve. | 그다음 양쪽 비골신경에 압박이 있는지 확인하세요 | 확인
  - Tell me if either side looks compressed, so we can adjust it. | 어느 쪽이든 눌려 보이면 알려 주세요, 같이 조정해요 | 공유

## 8. 측와위 고정 — seed 바뀜, 전부 실음
- persona: Brian Cole (순회간호사) · mood neutral · 경험 많음 · 차분히 손을 보탠다 · role colleague
- tagline: He's over on his side now — what do you need from me?
- brief: 측와위에서 환자를 안전하게 고정하세요.
- goals: ['측와위 고정과 axillary roll을 올바르게 배치한다', '아래쪽 팔 압박을 방지한다']
- keyPhrases: ['Place the axillary roll just below the down shoulder.', 'Secure him with a bean bag and check the pressure points.', "Make sure the down arm isn't compressed."]
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 경험 많음 · 침착하게 지시한다
  - 옛 tagline: Let's secure him in the lateral position with the axillary roll placed correctly.

### 8.0 (keyPhrase) — B와 다른 필드: ko, why, distractorsKo
지금:
  en: Place the axillary roll just below the down shoulder.
  ko: 겨드랑이 롤은 아래쪽 어깨보다 살짝 발 쪽에 놓으세요.
  chunks: Place / the axillary roll / just below / the down shoulder / .
  goal: 1 · tag: 롤 위치 · icon: pushpin
  why: just below는 어깨에서 조금 내려간 곳을 정해요. the down shoulder는 침대 쪽에 눌린 어깨를 가리켜요.
  distractorsKo: ['겨드랑이 롤이 아래쪽 어깨보다 살짝 발 쪽에 있는지 보세요.', '겨드랑이 롤은 아래쪽 팔에 가는 압박을 덜어요.']
  blank: roll ← ['strap', 'roll', 'board', 'tray']
  decoy: the bed rail
    decoy@0: the bed rail the axillary roll just below the down shoulder.
    decoy@1: Place the bed rail just below the down shoulder.
    decoy@2: Place the axillary roll the bed rail the down shoulder.
    decoy@3: Place the axillary roll just below the bed rail.
검토 B가 본 옛 값:
  en: Place the axillary roll just below the down shoulder.
  ko: 겨드랑이 롤은 아래쪽 어깨 바로 밑에 놓으세요.
  chunks: Place / the axillary roll / just below / the down shoulder / .
  goal: 1 · tag: 롤 위치 · icon: pushpin
  why: just below로 위치를 아주 가깝게 정해요. the down shoulder는 침대 쪽에 눌린 어깨를 가리켜요.
  distractorsKo: ['롤을 놓고 나면 아래쪽 팔의 맥박을 보세요.', '겨드랑이 롤은 아래쪽 팔에 압박이 가지 않게 도와줘요.']
  blank: roll ← ['strap', 'roll', 'board', 'tray']
  decoy: the bed rail

### 8.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Secure him with a bean bag and check the pressure points.
  ko: 빈백으로 고정하고 압력점을 확인하세요.
  chunks: Secure him / with a bean bag / and check / the pressure points / .
  goal: 1 · tag: 고정과 확인 · icon: shield
  why: and로 고정과 확인 두 동작을 한 줄에 이어요. 고정만 하고 끝내지 않고 압력점까지 보라는 뜻이에요.
  distractorsKo: ['빈백으로 고정하기 전에 자세를 맞추세요.', '빈백은 공기를 빼면 단단하게 굳어요.']
  blank: bean bag ← ['bean bag', 'pillow', 'blanket', 'towel roll']
  decoy: with a pillow
    decoy@0: with a pillow with a bean bag and check the pressure points.
    decoy@1: Secure him with a pillow and check the pressure points.
    decoy@2: Secure him with a bean bag with a pillow the pressure points.
    decoy@3: Secure him with a bean bag and check with a pillow.

### 8.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Make sure the down arm isn't compressed.
  ko: 아래쪽 팔이 눌리지 않았는지 확인하세요.
  chunks: Make sure / the down arm / isn't compressed / .
  goal: 2 · tag: 아래팔 확인 · icon: check
  why: isn't compressed는 눌려 있지 않은 상태를 부정으로 확인해요. the down arm은 침대 쪽에 놓인 팔이에요.
  distractorsKo: ['아래쪽 팔을 보려고 조명을 낮추세요.', '아래쪽 팔이 몸 아래 깔리면 부담이 커요.']
  blank: compressed ← ['elevated', 'compressed', 'bandaged', 'covered']
  decoy: isn't labeled
    decoy@0: isn't labeled the down arm isn't compressed.
    decoy@1: Make sure isn't labeled isn't compressed.
    decoy@2: Make sure the down arm isn't labeled.

### 8.3 — B와 다른 필드: 없음
지금:
  en: Let's secure him in the lateral position with the axillary roll placed correctly.
  ko: 겨드랑이 롤을 제대로 놓고 측와위로 고정할게요.
  chunks: Let's secure him / in the lateral position / with the axillary roll / placed correctly / .
  goal: 1 · tag: 측와위 고정 · icon: shield
  why: with the axillary roll placed correctly가 고정의 조건을 붙여요. placed correctly는 제자리에 놓였다는 뜻이에요.
  distractorsKo: ['측와위에서는 아래쪽 어깨가 체중을 받아요.', '측와위로 고정한 시각을 차트에 적을게요.']
  blank: lateral ← ['lateral', 'supine', 'prone', 'sitting']
  decoy: in the supine position
    decoy@0: in the supine position in the lateral position with the axillary roll placed correctly.
    decoy@1: Let's secure him in the supine position with the axillary roll placed correctly.
    decoy@2: Let's secure him in the lateral position in the supine position placed correctly.
    decoy@3: Let's secure him in the lateral position with the axillary roll in the supine position.

### 8.4 — B와 다른 필드: chunks
지금:
  en: Let's check that the down arm has enough support.
  ko: 아래쪽 팔이 충분히 지지되는지 확인할게요.
  chunks: Let's check / that / the down arm / has enough support / .
  goal: 2 · tag: 지지 확인 · icon: check
  why: enough support로 부족하지 않은 정도를 기준으로 삼아요. that절이 확인할 내용을 한 덩어리로 묶어요.
  distractorsKo: ['아래쪽 팔이 잘 지지되면 위쪽 팔을 볼게요.', '아래쪽 팔도 지지가 없으면 늘어져요.']
  blank: support ← ['slack', 'support', 'stitches', 'height']
  decoy: that the top arm
    decoy@0: that the top arm that the down arm has enough support.
    decoy@1: Let's check that the top arm the down arm has enough support.
    decoy@2: Let's check that that the top arm has enough support.
    decoy@3: Let's check that the down arm that the top arm.
검토 B가 본 옛 값:
  en: Let's check that the down arm has enough support.
  ko: 아래쪽 팔이 충분히 지지되는지 확인할게요.
  chunks: Let's check / that the down arm / has enough / support / .
  goal: 2 · tag: 지지 확인 · icon: check
  why: enough support로 부족하지 않은 정도를 기준으로 삼아요. that절이 확인할 내용을 한 덩어리로 묶어요.
  distractorsKo: ['아래쪽 팔이 잘 지지되면 위쪽 팔을 볼게요.', '아래쪽 팔도 지지가 없으면 늘어져요.']
  blank: support ← ['slack', 'support', 'stitches', 'height']
  decoy: that the top arm

### 8.5 — B와 다른 필드: en, ko, chunks, tag, icon, why, distractorsKo, blank
지금:
  en: I'll make sure the axillary roll isn't pressing into his armpit.
  ko: 겨드랑이 롤이 겨드랑이 안을 누르지 않는지 확인할게요.
  chunks: I'll make sure / the axillary roll / isn't pressing / into his armpit / .
  goal: 2 · tag: 롤 확인 · icon: magnify
  why: I'll make sure로 확인을 내가 맡겠다고 말해요. isn't pressing into his armpit은 롤이 겨드랑이 안을 누르지 않는 상태를 부정으로 짚어요.
  distractorsKo: ['겨드랑이 롤이 피부에 자국을 남기지 않는지 확인할게요.', '겨드랑이 안쪽에는 팔로 가는 큰 신경이 지나가요.']
  blank: axillary ← ['cervical', 'lumbar', 'axillary', 'sacral']
  decoy: against the board
    decoy@0: against the board the axillary roll isn't pressing into his armpit.
    decoy@1: I'll make sure against the board isn't pressing into his armpit.
    decoy@2: I'll make sure the axillary roll against the board into his armpit.
    decoy@3: I'll make sure the axillary roll isn't pressing against the board.
검토 B가 본 옛 값:
  en: I'll pad the axillary roll so it isn't pressing on the nerve.
  ko: 겨드랑이 롤을 패딩해서 신경을 누르지 않게 할게요.
  chunks: I'll pad / the axillary roll / so it isn't pressing / on the nerve / .
  goal: 2 · tag: 롤 패딩 · icon: handshake2
  why: so it isn't pressing on the nerve가 패딩의 목적을 결과절로 이어요. 압력이 닿는 대상을 the nerve로 짚어요.
  distractorsKo: ['겨드랑이 롤을 패딩해서 피부에 자국이 남지 않게 할게요.', '롤이 단단하면 겨드랑이 쪽 신경이 눌려요.']
  blank: nerve ← ['drape', 'vein', 'nerve', 'bone']
  decoy: against the board

### 뉘앙스 8·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-axillary
    - w-roll
    - w-down
    - w-shoulder
    cue: '순회간호사와: 측와위 자세를 잡으며, 겨드랑이 롤이 아래쪽 어깨 밑에 제대로 있는지 확인한다.'
    scale:
    - Is the roll under him okay?
    - Is the axillary roll below the down shoulder?
    - Roll below shoulder, arm supported, bag firm?
    answerAt: 1
    why: 측와위에서는 아래쪽 어깨와 팔이 눌리지 않도록 겨드랑이 롤을 놓는 자리가 중요해요. 이 장면은 롤의 위치를 묻는 상황이라 어디에 있는지를 짚는 가운데 문장이 맞고, 첫 문장은 막연하고 마지막은 확인 항목을 더 많이 얹었어요.
    example: Is the axillary roll below the down shoulder?
    exKo: 겨드랑이 롤이 아래쪽 어깨 밑에 있나요?

### 뉘앙스 8·1 context — B와 같음
지금:
    kind: context
    words:
    - w-down
    - w-arm
    - w-compress
    - w-support
    word: down arm
    ko: 아래쪽 팔
    scenes:
    - who: 유도 전 환자에게
      icon: me
      en: Your down arm is at risk of compression, so we'll monitor it for nerve injury.
      ok: false
      fix: We'll rest your lower arm on a soft support so it doesn't get pressed.
    - who: 순회간호사와
      icon: me
      en: Is the down arm supported and free of pressure?
      ok: true
    - who: 수술 기록
      icon: board
      en: Down arm padded and supported on a board; no compression.
      ok: true
    why: down arm은 측와위에서 침대 쪽으로 눌리는 팔을 가리키는 팀의 말이에요. 환자에게 nerve injury 위험을 먼저 말하면 불안만 커져서, 팔을 어떻게 받치는지를 쉬운 말로 전해요.

### 뉘앙스 8·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-secure
    - w-bag
    - w-check
    - w-pressure
    - w-point
    who: 순회간호사와 · 측와위 고정
    icon: me
    before:
    - ''
    - The bean bag is firm, so the pressure points are fine.
    - ''
    options:
    - The bean bag is firm, so the pressure points are fine.
    - Let's secure the bean bag, then check the pressure points.
    - Let's secure the bean bag and skip the recheck.
    answer: Let's secure the bean bag, then check the pressure points.
    notes:
      The bean bag is firm, so the pressure points are fine.: 빈백이 단단하면 압력점도 괜찮다고 단정한다. 눌린 곳이 있어도 놓친다.
      Let's secure the bean bag, then check the pressure points.: 빈백으로 고정한 뒤 압력점을 직접 확인한다. 고정과 점검을 순서대로 한다.
      Let's secure the bean bag and skip the recheck.: 고정한 뒤의 점검을 빼 버린다. 고정하는 과정에서 눌린 곳이 생겨도 놓친다.
    why: 측와위에서는 빈백으로 고정한 다음에도 압력점과 팔의 지지를 다시 눈으로 확인해요.
    ko: 빈백을 고정하고 나서 압력점을 확인해요

### order 8 — B와 다름
지금:
  ko 측와위 고정 4문장 순서 · why 롤을 먼저 놓고, 그 상태로 고정하고, 아래쪽 팔을 확인한 뒤, 모두 갖춰지면 압력점을 다시 확인해요.
  - Place the axillary roll just below the down shoulder. | 겨드랑이 롤은 아래쪽 어깨보다 살짝 발 쪽에 놓으세요 | 롤
  - With the roll in place, secure him with the bean bag. | 롤이 자리 잡았으면 빈백으로 고정하세요 | 고정
  - Make sure the down arm isn't compressed once he's secured. | 고정한 뒤 아래쪽 팔이 눌리지 않았는지 확인하세요 | 아래팔
  - Let's recheck the pressure points now that he's all set. | 다 갖췄으니 압력점을 다시 확인할게요 | 재확인
검토 B가 본 옛 order:
  ko 측와위 고정 4문장 순서 · why 롤을 먼저 놓고, 그 상태로 고정하고, 아래쪽 팔을 확인한 뒤, 모두 갖춰지면 압력점을 다시 확인해요.
  - Place the axillary roll just below the down shoulder. | 겨드랑이 롤은 아래쪽 어깨 바로 밑에 놓으세요 | 롤
  - With the roll in place, secure him with the bean bag. | 롤이 자리 잡았으면 빈백으로 고정하세요 | 고정
  - Make sure the down arm isn't compressed once he's secured. | 고정한 뒤 아래쪽 팔이 눌리지 않았는지 확인하세요 | 아래팔
  - Let's recheck the pressure points now that he's all set. | 다 갖췄으니 압력점을 다시 확인할게요 | 재확인

## 9. 트렌델렌버그 안전 — seed 바뀜, 전부 실음
- persona: Nicole Bauer (순회간호사) · mood neutral · 안전에 민감함 · 집도의 요청을 전한다 · role colleague
- tagline: The surgeon wants him steep head-down as soon as we're ready.
- brief: 트렌델렌버그 체위에서 환자 미끄럼을 방지하세요.
- goals: ['미끄럼 방지 패드와 고정을 확인한다', '팔을 몸 옆에 고정하고 머리 쪽으로 밀리지 않는지 살핀다']
- keyPhrases: ["Let's check the anti-slip pad is under him.", "Confirm he's secured before we tilt the table down.", "Watch his shoulders — he shouldn't slide toward the head."]
- 바뀐 seed 필드: persona.speakingStyle, tagline, goals, keyPhrases
  - 옛 persona: 순회간호사 · neutral · 안전에 민감함 · 확인을 반복한다
  - 옛 tagline: Before we go steep Trendelenburg, let's confirm he won't slide on the table.
  - 옛 goals: ['미끄럼 방지 패드와 고정을 확인한다', '어깨 지지대의 과압박을 방지한다']
  - 옛 keyPhrases: ["Let's check the anti-slip pad is under him.", "Confirm he's secured before we tilt the table down.", 'Watch his shoulders — no pressure on the braces.']

### 9.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's check the anti-slip pad is under him.
  ko: 미끄럼 방지 패드가 밑에 깔려 있는지 확인할게요.
  chunks: Let's check / the anti-slip pad / is under him / .
  goal: 1 · tag: 미끄럼 점검 · icon: shield
  why: anti-slip은 미끄러짐을 막는다는 뜻의 합성어예요. is under him으로 확인할 상태를 위치로 말해요.
  distractorsKo: ['미끄럼 방지 패드가 깔렸으면 팔을 고정할게요.', '미끄럼 방지 패드는 한쪽으로 밀리는 걸 막아 줘요.']
  blank: under ← ['under', 'over', 'behind', 'beside']
  decoy: on top of him
    decoy@0: on top of him the anti-slip pad is under him.
    decoy@1: Let's check on top of him is under him.
    decoy@2: Let's check the anti-slip pad on top of him.

### 9.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Confirm he's secured before we tilt the table down.
  ko: 테이블을 기울이기 전에 고정됐는지 확인하세요.
  chunks: Confirm / he's secured / before / we tilt the table down / .
  goal: 1 · tag: 고정 확인 · icon: check
  why: Confirm으로 확인을 직접 요청해요. before we tilt the table down이 기울이기 직전이 마지막 확인 시점이라는 뜻이에요.
  distractorsKo: ['고정된 게 확인되면 천천히 기울이세요.', '테이블을 기울이면 체중이 위쪽으로 몰려요.']
  blank: secured ← ['sedated', 'draped', 'warmed', 'secured']
  decoy: we tilt the lights down
    decoy@0: we tilt the lights down he's secured before we tilt the table down.
    decoy@1: Confirm we tilt the lights down before we tilt the table down.
    decoy@2: Confirm he's secured we tilt the lights down we tilt the table down.
    decoy@3: Confirm he's secured before we tilt the lights down.
검토 B가 본 옛 값:
  en: Confirm he's secured before we tilt the table down.
  ko: 테이블을 기울이기 전에 고정됐는지 확인하세요.
  chunks: Confirm / he's secured / before we tilt / the table down / .
  goal: 1 · tag: 고정 확인 · icon: check
  why: Confirm으로 확인을 직접 요청해요. before we tilt the table down이 기울이기 직전이 마지막 확인 시점이라는 뜻이에요.
  distractorsKo: ['고정된 게 확인되면 천천히 기울이세요.', '테이블을 기울이면 체중이 위쪽으로 몰려요.']
  blank: secured ← ['sedated', 'draped', 'warmed', 'secured']
  decoy: the lights down

### 9.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo, blank
지금:
  en: Watch his shoulders — he shouldn't slide toward the head.
  ko: 어깨를 살피세요 — 머리 쪽으로 미끄러지면 안 돼요.
  chunks: Watch his shoulders / — / he shouldn't slide / toward the head / .
  goal: 2 · tag: 어깨 관찰 · icon: magnify
  why: 대시 뒤에 지켜보는 이유를 붙여요. he shouldn't slide toward the head는 가파르게 기울일 때 몸이 머리 쪽으로 밀리면 안 된다는 뜻이에요.
  distractorsKo: ['어깨를 살피세요 — 몸이 옆으로 미끄러지면 안 돼요.', '트렌델렌버그에서는 머리가 발보다 낮아요.']
  blank: shoulders ← ['heels', 'toes', 'ankles', 'shoulders']
  decoy: on the pad
    decoy@0: on the pad — he shouldn't slide toward the head.
    decoy@1: Watch his shoulders on the pad he shouldn't slide toward the head.
    decoy@2: Watch his shoulders — on the pad toward the head.
    decoy@3: Watch his shoulders — he shouldn't slide on the pad.
검토 B가 본 옛 값:
  en: Watch his shoulders — no pressure on the braces.
  ko: 어깨를 살피세요 — 지지대에 압박이 없어야 해요.
  chunks: Watch his shoulders / — / no pressure / on the braces / .
  goal: 2 · tag: 어깨 지지대 · icon: magnify
  why: 대시 뒤에 지켜볼 이유를 붙여요. no pressure on …처럼 있으면 안 되는 것을 짧게 말해요.
  distractorsKo: ['어깨를 살피세요 — 지지대가 헐거워지면 안 돼요.', '어깨 지지대는 머리 쪽으로 밀리는 것을 막아요.']
  blank: braces ← ['rails', 'cuffs', 'lights', 'braces']
  decoy: on the pad

### 9.3 — B와 다른 필드: 없음
지금:
  en: Before we go steep Trendelenburg, let's confirm he won't slide on the table.
  ko: 가파른 트렌델렌버그로 가기 전에 미끄러지지 않을지 확인할게요.
  chunks: Before we go / steep Trendelenburg, / let's confirm / he won't slide / on the table / .
  goal: 1 · tag: 미끄럼 사전확인 · icon: shield
  why: Before we go steep Trendelenburg로 큰 기울임 전의 확인 시점을 정해요. he won't slide는 미끄러지지 않을지를 확인하자는 뜻이에요.
  distractorsKo: ['미끄러지지 않을지 확인하기 전에 테이블 잠금을 걸어 둘게요.', '가파른 트렌델렌버그에서는 체중이 위쪽으로 몰려요.']
  blank: slide ← ['tilt', 'turn', 'bend', 'slide']
  decoy: reverse Trendelenburg,
    decoy@0: reverse Trendelenburg, steep Trendelenburg, let's confirm he won't slide on the table.
    decoy@1: Before we go reverse Trendelenburg, let's confirm he won't slide on the table.
    decoy@2: Before we go steep Trendelenburg, reverse Trendelenburg, he won't slide on the table.
    decoy@3: Before we go steep Trendelenburg, let's confirm reverse Trendelenburg, on the table.
    decoy@4: Before we go steep Trendelenburg, let's confirm he won't slide reverse Trendelenburg,.

### 9.4 — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo, blank
지금:
  en: Let's make sure his arms are secured at his sides before we tilt.
  ko: 기울이기 전에 양팔이 몸 옆에 고정됐는지 확인해요.
  chunks: Let's make sure / his arms / are secured / at his sides / before we tilt / .
  goal: 2 · tag: 고정 확인 · icon: magnify
  why: before we tilt가 확인할 때를 못 박아요. are secured at his sides는 팔을 몸 옆에 붙여 고정한 상태를 가리켜요.
  distractorsKo: ['양팔이 몸 옆에 고정됐으면 바로 테이블을 기울여요.', '기울어진 테이블에서는 몸이 머리 쪽으로 쏠려요.']
  blank: secured ← ['covered', 'folded', 'crossed', 'secured']
  decoy: near the monitor
    decoy@0: near the monitor his arms are secured at his sides before we tilt.
    decoy@1: Let's make sure near the monitor are secured at his sides before we tilt.
    decoy@2: Let's make sure his arms near the monitor at his sides before we tilt.
    decoy@3: Let's make sure his arms are secured near the monitor before we tilt.
    decoy@4: Let's make sure his arms are secured at his sides near the monitor.
검토 B가 본 옛 값:
  en: Let's pad the shoulder braces so they don't press too hard.
  ko: 어깨 지지대를 패딩해서 너무 세게 누르지 않게 할게요.
  chunks: Let's pad / the shoulder braces / so they don't / press too hard / .
  goal: 2 · tag: 어깨 패딩 · icon: handshake2
  why: so they don't press too hard가 패딩의 목적이에요. too hard는 지나치게 세다는 정도를 말해요.
  distractorsKo: ['어깨 지지대를 패딩해서 피부가 쓸리지 않게 할게요.', '지지대가 너무 단단하면 어깨에 압박이 심해져요.']
  blank: pad ← ['trim', 'wipe', 'stack', 'pad']
  decoy: against the table

### 9.5 — B와 다른 필드: 없음
지금:
  en: I'll double-check the pad is secure before we tilt him.
  ko: 기울이기 전에 패드가 잘 고정됐는지 다시 확인할게요.
  chunks: I'll double-check / the pad / is secure / before we tilt him / .
  goal: 1 · tag: 패드 재확인 · icon: redo
  why: double-check는 이미 본 것을 한 번 더 확인한다는 뜻이에요. is secure는 단단히 고정된 상태예요.
  distractorsKo: ['패드를 다시 확인하기 전에 밑의 시트 주름을 펼게요.', '패드가 한 번 밀리면 환자도 따라서 내려가요.']
  blank: secure ← ['clean', 'soft', 'thin', 'secure']
  decoy: on the cart
    decoy@0: on the cart the pad is secure before we tilt him.
    decoy@1: I'll double-check on the cart is secure before we tilt him.
    decoy@2: I'll double-check the pad on the cart before we tilt him.
    decoy@3: I'll double-check the pad is secure on the cart.

### 뉘앙스 9·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-tilt
    - w-table
    - w-confirm
    - w-secure
    cue: '순회간호사와: 테이블을 기울이기 전에, 환자가 미끄러지지 않게 고정되었는지 확인한다.'
    scale:
    - Is he all set for the tilt?
    - Is he secured against sliding on the table?
    - 'Secured, arms tucked, pad under him: tilt?'
    answerAt: 2
    why: 가파른 트렌델렌버그에서는 환자가 머리 쪽으로 미끄러질 수 있어서, 기울이기 전에 고정·팔·미끄럼 방지 패드를 함께 확인해요. 어깨 지지대는 어깨 신경을 누를 수 있어 권장되지 않아요.
    example: 'Secured, arms tucked, pad under him: ready to tilt?'
    exKo: 고정했고 팔도 몸 옆에 붙였고 패드도 깔았어요. 기울일까요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-tilt
    - w-table
    - w-confirm
    - w-secure
    cue: '순회간호사와: 테이블을 기울이기 전에, 환자가 미끄러지지 않게 고정되었는지 확인한다.'
    scale:
    - Is he all set for the tilt?
    - Is he secured against sliding on the table?
    - 'Secured, padded shoulders, pad snug: tilt?'
    answerAt: 2
    why: 가파른 트렌델렌버그에서는 환자가 머리 쪽으로 미끄러질 수 있어서 미끄럼 방지 패드와 고정을 먼저 확인해요. 마지막 문장은 고정·어깨 지지대·패드를 한꺼번에 확인한 뒤 기울이자는 말이라 이 장면에 가장 꼭 맞아요.
    example: 'Secured, shoulders padded, pad snug: ready to tilt?'
    exKo: 고정했고 어깨도 패딩했고 패드도 맞아요. 기울일까요?

### 뉘앙스 9·1 context — B와 다름
지금:
    kind: context
    words:
    - w-tilt
    - w-table
    - w-slide
    word: Trendelenburg
    ko: 트렌델렌버그
    scenes:
    - who: 순회간호사와
      icon: me
      en: Before we go steep Trendelenburg, is he secured on the table?
      ok: true
    - who: 수술 기록
      icon: board
      en: Placed in steep Trendelenburg with anti-slip pad; arms tucked at sides.
      ok: true
    - who: 유도 전 환자에게
      icon: me
      en: We'll place you in steep Trendelenburg and tilt the table down.
      ok: false
      fix: We'll tilt the table so your head is lower than your feet; you'll be asleep and well supported.
    why: Trendelenburg는 머리를 발보다 낮추는 체위의 이름이에요. 팀끼리는 이 한 단어면 돼요. 환자에게는 이름만 말하면 무슨 일이 생기는지 모르니, 몸이 어떻게 놓이는지 풀어서 전해요.
검토 B가 본 옛 값:
    kind: context
    words:
    - w-tilt
    - w-table
    - w-slide
    word: Trendelenburg
    ko: 트렌델렌버그
    scenes:
    - who: 순회간호사와
      icon: me
      en: Before we go steep Trendelenburg, is he secured on the table?
      ok: true
    - who: 수술 기록
      icon: board
      en: Placed in steep Trendelenburg with anti-slip pad and padded shoulder braces.
      ok: true
    - who: 유도 전 환자에게
      icon: me
      en: We'll place you in steep Trendelenburg and tilt the table down.
      ok: false
      fix: We'll tilt the table so your head is lower than your feet; you'll be asleep and well supported.
    why: Trendelenburg는 머리를 발보다 낮추는 체위의 이름이에요. 팀끼리는 이 한 단어면 돼요. 환자에게는 이름만 말하면 무슨 일이 생기는지 모르니, 몸이 어떻게 놓이는지 풀어서 전해요.

### 뉘앙스 9·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-confirm
    - w-slip
    - w-tilt
    who: 순회간호사와 · 트렌델렌버그 전 확인
    icon: me
    before:
    - ''
    - He's strapped in, so we can tilt him as far as we like.
    - ''
    options:
    - Let's confirm the anti-slip pad is under him, then tilt as the surgeon asks.
    - Let's tilt first and watch to see if he slides.
    - He's strapped in, so we can tilt him as far as we like.
    answer: Let's confirm the anti-slip pad is under him, then tilt as the surgeon asks.
    notes:
      Let's confirm the anti-slip pad is under him, then tilt as the surgeon asks.: 미끄럼 방지 패드를 확인하고 집도의가 원하는 만큼 기울인다. 기울이는 정도는 집도의와 함께 정한다.
      Let's tilt first and watch to see if he slides.: 미끄러지는지 보면서 기울이면 이미 미끄러진 뒤에야 알게 된다.
      He's strapped in, so we can tilt him as far as we like.: 띠만 믿고 임의로 기울인다. 기울이는 정도는 집도의와 정할 일이고, 어깨 쪽으로 미끄러질 수 있다.
    why: 가파른 트렌델렌버그 전에는 미끄럼 방지 패드와 고정을 먼저 확인해요. 기울이는 정도와 시점은 집도의·마취과와 함께 정해요.
    ko: 미끄럼 방지 패드를 확인하고, 집도의가 원하는 대로 기울일게요
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-confirm
    - w-slip
    - w-pad
    - w-tilt
    who: 순회간호사와 · 트렌델렌버그 전 확인
    icon: me
    before:
    - ''
    - He's strapped in, so we can tilt him as far as we like.
    - ''
    options:
    - Let's confirm the anti-slip pad is under him, then tilt as the surgeon asks.
    - Let's tilt first and watch to see if he slides.
    - He's strapped in, so we can tilt him as far as we like.
    answer: Let's confirm the anti-slip pad is under him, then tilt as the surgeon asks.
    notes:
      Let's confirm the anti-slip pad is under him, then tilt as the surgeon asks.: 미끄럼 방지 패드를 확인하고 집도의가 원하는 만큼 기울인다. 기울이는 정도는 집도의와 함께 정한다.
      Let's tilt first and watch to see if he slides.: 미끄러지는지 보면서 기울이면 이미 미끄러진 뒤에야 알게 된다.
      He's strapped in, so we can tilt him as far as we like.: 띠만 믿고 임의로 기울인다. 기울이는 정도는 집도의와 정할 일이고, 어깨 쪽으로 미끄러질 수 있다.
    why: 가파른 트렌델렌버그 전에는 미끄럼 방지 패드와 어깨 지지를 확인해요. 기울이는 정도와 시점은 집도의·마취과와 함께 정해요.
    ko: 미끄럼 방지 패드를 확인하고, 집도의가 원하는 대로 기울일게요

### order 9 — B와 다름
지금:
  ko 트렌델렌버그 안전 4문장 순서 · why 패드부터 확인하고, 기울이기 전에 고정을 확인하고, 기울이는 동안 어깨를 보고, 미끄러지면 바로 알려요.
  - Let's check the anti-slip pad is under him. | 미끄럼 방지 패드가 밑에 있는지 확인할게요 | 패드
  - With the pad in place, confirm he's secured before we tilt the table. | 패드가 있으면 기울이기 전에 고정됐는지 확인하세요 | 고정
  - As we tilt, watch his shoulders — he shouldn't slide toward the head. | 기울이는 동안 어깨를 살피세요 — 머리 쪽으로 미끄러지면 안 돼요 | 어깨
  - If he starts to slide, stop and tell me right away. | 미끄러지기 시작하면 멈추고 바로 알려 주세요 | 중단
검토 B가 본 옛 order:
  ko 트렌델렌버그 안전 4문장 순서 · why 패드부터 확인하고, 기울이기 전에 고정을 확인하고, 기울이는 동안 어깨를 보고, 미끄러지면 바로 알려요.
  - Let's check the anti-slip pad is under him. | 미끄럼 방지 패드가 밑에 있는지 확인할게요 | 패드
  - With the pad in place, confirm he's secured before we tilt the table. | 패드가 있으면 기울이기 전에 고정됐는지 확인하세요 | 고정
  - As we tilt, watch his shoulders — no pressure on the braces. | 기울이는 동안 어깨를 살피세요 — 지지대에 압박이 없어야 해요 | 어깨
  - If he starts to slide, stop and tell me right away. | 미끄러지기 시작하면 멈추고 바로 알려 주세요 | 중단

## 10. 비만 환자 체위 지지 — seed 바뀜, 전부 실음
- persona: Marcus Webb (순회간호사) · mood neutral · 신중하고 계획적 · 필요한 것을 묻는다 · role colleague
- tagline: Our next patient is much heavier than average — how do you want to set up?
- brief: 고체중 환자의 체위를 안전하게 지지하세요.
- goals: ['충분한 인력과 적정 장비로 지지한다', '체중을 분산해 압력점을 보호한다']
- keyPhrases: ["Let's get extra staff before we move him.", 'We need bariatric-rated supports and straps.', 'Distribute his weight to protect the pressure points.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 신중하고 계획적 · 인력을 조직한다
  - 옛 tagline: He's a big guy — let's get extra hands and the right supports before we position him.

### 10.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's get extra staff before we move him.
  ko: 옮기기 전에 인력을 더 확보할게요.
  chunks: Let's get / extra staff / before we move him / .
  goal: 1 · tag: 인력 확보 · icon: handshake2
  why: before we move him이 움직이기 전에 끝내야 한다는 순서예요. extra는 이미 있는 인원에 더한다는 뜻이에요.
  distractorsKo: ['인력이 모이면 옮길 순서를 정할게요.', '무거운 분용 침대는 폭이 넓어요.']
  blank: extra ← ['local', 'senior', 'night', 'extra']
  decoy: before the next case
    decoy@0: before the next case extra staff before we move him.
    decoy@1: Let's get before the next case before we move him.
    decoy@2: Let's get extra staff before the next case.

### 10.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: We need bariatric-rated supports and straps.
  ko: 고체중 환자용 지지대와 끈이 필요해요.
  chunks: We need / bariatric-rated supports / and straps / .
  goal: 1 · tag: 장비 요구 · icon: gear
  why: bariatric-rated는 고체중 환자를 위해 허용 하중이 정해진 장비라는 표기예요. supports and straps로 필요한 두 가지를 나열해요.
  distractorsKo: ['고체중 환자용 지지대와 끈이 있나요?', '고체중용 장비는 허용 체중이 따로 정해져요.']
  blank: supports ← ['stirrups', 'blankets', 'gowns', 'supports']
  decoy: and stirrups
    decoy@0: and stirrups bariatric-rated supports and straps.
    decoy@1: We need and stirrups and straps.
    decoy@2: We need bariatric-rated supports and stirrups.

### 10.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Distribute his weight to protect the pressure points.
  ko: 압력점을 보호하려면 체중을 분산시키세요.
  chunks: Distribute his weight / to protect / the pressure points / .
  goal: 2 · tag: 체중 분산 · icon: shield
  why: 목적을 앞에 두고 distribute로 방법을 이어요. distribute는 한곳에 쏠리지 않게 고루 나눈다는 뜻이에요.
  distractorsKo: ['체중을 분산했으면 압력점 패딩을 보세요.', '체중이 클수록 압력점에 걸리는 힘도 커져요.']
  blank: Distribute ← ['Distribute', 'Measure', 'Record', 'Report']
  decoy: to move the bed
    decoy@0: to move the bed to protect the pressure points.
    decoy@1: Distribute his weight to move the bed the pressure points.
    decoy@2: Distribute his weight to protect to move the bed.

### 10.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: He's a larger patient — let's get extra hands and the right supports before we position him.
  ko: 체구가 큰 환자분이니 자세를 잡기 전에 손과 맞는 지지대를 더 챙겨요.
  chunks: He's a larger patient / — let's get / extra hands / and the right supports / before we position him / .
  goal: 1 · tag: 사전 확보 · icon: handshake2
  why: a larger patient는 체구가 큰 환자를 정중하게 가리켜요. let's get으로 이어 자세 잡기 전에 해야 할 일로 넘어가요.
  distractorsKo: ['체구가 큰 환자분이니 자세를 잡기 전에 손과 맞는 가운을 더 챙겨요.', '체구가 큰 환자는 자세 하나 바꾸는 데도 힘이 많이 들어요.']
  blank: hands ← ['chairs', 'lights', 'tables', 'hands']
  decoy: and the right lights
    decoy@0: and the right lights — let's get extra hands and the right supports before we position him.
    decoy@1: He's a larger patient and the right lights extra hands and the right supports before we position him.
    decoy@2: He's a larger patient — let's get and the right lights and the right supports before we position him.
    decoy@3: He's a larger patient — let's get extra hands and the right lights before we position him.
    decoy@4: He's a larger patient — let's get extra hands and the right supports and the right lights.
검토 B가 본 옛 값:
  en: He's a big guy — let's get extra hands and the right supports before we position him.
  ko: 체구가 크시니 자세 잡기 전에 인력과 적정 장비부터 확보할게요.
  chunks: He's a big guy / — let's get / extra hands / and the right supports / before we position him / .
  goal: 1 · tag: 사전 확보 · icon: handshake2
  why: big guy는 체구가 큰 사람을 가리키는 편한 구어예요. let's get으로 이어 해야 할 일로 넘어가요.
  distractorsKo: ['체구가 크시니 자세 잡기 전에 인력과 침대를 확보할게요.', '고체중 환자는 자세 하나 바꾸는 데도 힘이 많이 들어요.']
  blank: hands ← ['chairs', 'lights', 'tables', 'hands']
  decoy: and the right lights

### 10.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Let's use the bariatric table so we can distribute his weight evenly.
  ko: 체중을 고르게 분산하려면 고체중용 수술대를 써요.
  chunks: Let's use / the bariatric table / so we can distribute / his weight evenly / .
  goal: 2 · tag: 장비 선택 · icon: gear
  why: so we can distribute는 수술대를 쓰는 목적을 밝혀요. evenly는 한쪽에 쏠리지 않고 고르게라는 뜻이에요.
  distractorsKo: ['체중을 고르게 분산하려면 젤 패드를 써요.', '고체중용 수술대는 폭과 허용 하중이 달라요.']
  blank: evenly ← ['quickly', 'evenly', 'quietly', 'carefully']
  decoy: the transfer sheet
    decoy@0: the transfer sheet the bariatric table so we can distribute his weight evenly.
    decoy@1: Let's use the transfer sheet so we can distribute his weight evenly.
    decoy@2: Let's use the bariatric table the transfer sheet his weight evenly.
    decoy@3: Let's use the bariatric table so we can distribute the transfer sheet.
검토 B가 본 옛 값:
  en: Let's use the bariatric bed so we can distribute his weight evenly.
  ko: 체중을 고르게 분산하려면 고체중용 침대를 쓸게요.
  chunks: Let's use / the bariatric bed / so we can distribute / his weight evenly / .
  goal: 2 · tag: 장비 선택 · icon: gear
  why: so we can distribute는 침대를 쓰는 목적을 밝혀요. evenly는 한쪽에 쏠리지 않고 고르게라는 뜻이에요.
  distractorsKo: ['체중을 고르게 분산하려면 젤 패드를 쓸게요.', '고체중용 침대는 폭과 허용 하중이 달라요.']
  blank: evenly ← ['quickly', 'evenly', 'quietly', 'carefully']
  decoy: the transfer sheet

### 10.5 — B와 다른 필드: 없음
지금:
  en: Make sure we have enough staff before we turn a patient this size.
  ko: 이 정도 체구는 돌리기 전에 인력이 충분한지 확인하세요.
  chunks: Make sure / we have enough staff / before we turn / a patient this size / .
  goal: 1 · tag: 인력 확인 · icon: check
  why: this size는 환자의 체구를 직접 부르지 않고 돌려 말하는 표현이에요. before we turn이 확인할 시점을 정해요.
  distractorsKo: ['이 정도 체구는 돌리기 전에 인력을 두 배로 늘리세요.', '체구가 큰 환자를 돌릴 때는 손이 닿는 범위도 중요해요.']
  blank: enough ← ['enough', 'local', 'night', 'junior']
  decoy: a bed this size
    decoy@0: a bed this size we have enough staff before we turn a patient this size.
    decoy@1: Make sure a bed this size before we turn a patient this size.
    decoy@2: Make sure we have enough staff a bed this size a patient this size.
    decoy@3: Make sure we have enough staff before we turn a bed this size.

### 뉘앙스 10·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-staff
    - w-move
    - w-bariatric
    - w-support
    cue: '순회간호사와: 체구가 큰 환자를 옮기기 전에 사람 수만 먼저 확인한다.'
    scale:
    - Do we have enough people?
    - Enough people, and a table rated for him?
    - 'Staff, rated table, straps, and lift: all set?'
    answerAt: 0
    why: 체중이 많이 나가는 환자를 옮길 때는 평소보다 사람과 정격 장비가 더 필요해요. 이 장면은 우선 사람 수부터 확인하는 상황이라 간단히 묻는 첫 문장이 맞고, 뒤의 문장은 확인 범위를 넓혀 가요.
    example: Do we have enough people for this move?
    exKo: 이번에 옮기기에 사람이 충분한가요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-staff
    - w-move
    - w-bariatric
    - w-support
    cue: '순회간호사와: 체구가 큰 환자를 옮기기 전에 사람 수만 먼저 확인한다.'
    scale:
    - Do we have enough people?
    - Do we have extra staff for this move?
    - Extra staff and rated equipment, set?
    answerAt: 0
    why: 체중이 많이 나가는 환자를 옮길 때는 평소보다 사람과 정격 장비가 더 필요해요. 이 장면은 우선 사람 수부터 확인하는 상황이라 간단히 묻는 첫 문장이 맞고, 뒤의 문장은 확인 범위를 넓혀 가요.
    example: Do we have enough people for this move?
    exKo: 이번에 옮기기에 사람이 충분한가요?

### 뉘앙스 10·1 context — B와 같음
지금:
    kind: context
    words:
    - w-bariatric
    - w-support
    - w-staff
    word: bariatric
    ko: 고체중 환자용의
    scenes:
    - who: 유도 전 환자에게
      icon: me
      en: As a bariatric patient, you need special equipment, so we'll bring extra staff.
      ok: false
      fix: We'll bring extra people and equipment made for your size to keep you safe.
    - who: 순회간호사와
      icon: me
      en: We need bariatric-rated supports and extra hands before we move him.
      ok: true
    - who: 수술 기록
      icon: board
      en: Bariatric equipment and extra staff confirmed before positioning.
      ok: true
    why: bariatric은 체중이 많이 나가는 환자를 위한 장비·인력을 가리키는 팀의 말이에요. 환자 본인에게 분류하듯 말하면 부끄럽게 느낄 수 있어서, 안전을 위해 필요한 준비라고 쉬운 말로 전해요.

### 뉘앙스 10·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-staff
    - w-bariatric
    - w-distribute
    - w-weight
    who: 순회간호사와 · 체구가 큰 환자 이동 전
    icon: me
    before:
    - ''
    - The usual crew can handle him, so let's move.
    - ''
    options:
    - The usual crew can handle him, so let's move.
    - Let's move him first and call for help if needed.
    - Let's get extra staff and rated equipment before we move him.
    answer: Let's get extra staff and rated equipment before we move him.
    notes:
      The usual crew can handle him, so let's move.: 평소 인원으로 충분하다고 단정한다. 사람이 모자라면 환자가 떨어지거나 팀이 다친다.
      Let's move him first and call for help if needed.: 도움을 필요한 뒤에 부르면 이미 이동 중에 위험이 생긴다.
      Let's get extra staff and rated equipment before we move him.: 사람과 정격 장비를 더 확보한 뒤 옮긴다. 환자도 팀도 다치지 않게 한다.
    why: 체중이 많이 나가는 환자는 이동 전에 인력과 장비를 먼저 갖춰요. 얼마나 필요한지는 기관 정책과 장비 사용 설명을 따라요.
    ko: 옮기기 전에 인력과 정격 장비를 더 확보할게요

### order 10 — B와 다름
지금:
  ko 고체중 환자 체위 4문장 순서 · why 체구를 이유로 인력을 먼저 모으고, 그래서 고체중용 수술대를 정하고, 그 수술대에 맞는 지지대와 끈을 말한 뒤, 모두 갖춰지면 인력이 충분한지 확인해요.
  - Given his size, let's get extra hands before we position him. | 체구를 생각해서 자세 잡기 전에 인력부터 더 확보할게요 | 인력
  - So let's use the bariatric table to spread his weight evenly. | 그러니 체중을 고르게 분산하도록 고체중용 수술대를 쓸게요 | 수술대
  - For that table, we'll need bariatric-rated supports and straps. | 그 수술대에는 고체중 환자용 지지대와 끈이 필요해요 | 장비
  - Once that's all in place, let's confirm we have enough staff to turn him. | 다 갖춰지면 돌리기 전에 인력이 충분한지 확인해요 | 확인
검토 B가 본 옛 order:
  ko 고체중 환자 체위 4문장 순서 · why 체구를 이유로 인력을 먼저 모으고, 그래서 고체중용 침대를 정하고, 그 침대에 맞는 지지대와 끈을 말한 뒤, 모두 갖춰지면 인력이 충분한지 확인해요.
  - He's a big guy — let's get extra hands before we position him. | 체구가 크시니 자세 잡기 전에 인력부터 더 확보할게요 | 인력
  - So let's use the bariatric bed to spread his weight evenly. | 그러니 체중을 고르게 분산하도록 고체중용 침대를 쓸게요 | 침대
  - For that bed, we'll need bariatric-rated supports and straps. | 그 침대에는 고체중 환자용 지지대와 끈이 필요해요 | 장비
  - Once that's all in place, let's confirm we have enough staff to turn him. | 다 갖춰지면 돌리기 전에 인력이 충분한지 확인해요 | 확인

