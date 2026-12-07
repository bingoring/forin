# or-positioning — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 124개, 뉘앙스 63문항, order 21장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].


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

## 11. 체위 변경 관·라인 보호 — seed 바뀜, 전부 실음
- persona: Angela Reyes (마취과 간호사) · mood neutral · 조율에 능함 · 준비 상황을 묻는다 · role colleague
- tagline: We're about ready to turn him — anything you need first?
- brief: 체위 변경 시 관과 라인을 보호하세요.
- goals: ['이동 전 기도와 라인 담당을 분담한다', '이동 중 관 이탈과 당김을 방지한다']
- keyPhrases: ["Who's securing the airway during the turn?", 'Watch the IV lines and the Foley so nothing pulls.', 'Call out if any line gets tight.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 마취과 간호사 · neutral · 조율에 능함 · 역할을 지정한다
  - 옛 tagline: Before we turn him, who's got the ET tube and who's got the IV lines?

### 11.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Who's securing the airway during the turn?
  ko: 돌리는 동안 기도는 누가 고정하나요?
  chunks: Who's securing / the airway / during the turn / ?
  goal: 1 · tag: 담당 질문 · icon: speech
  why: Who's ...?로 기도를 고정할 담당을 사람으로 정하게 해요. during the turn이 그 담당이 필요한 시간을 말해요.
  distractorsKo: ['돌리는 동안 기도는 어느 쪽에서 고정하나요?', '돌릴 때 기도 튜브가 빠질 위험이 커요.']
  blank: turn ← ['visit', 'rounds', 'turn', 'handoff']
  decoy: the pump
    decoy@0: the pump the airway during the turn?
    decoy@1: Who's securing the pump during the turn?
    decoy@2: Who's securing the airway the pump?

### 11.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Watch the IV lines and the Foley so nothing pulls.
  ko: IV 라인이랑 유치도뇨관이 당겨지지 않게 살펴보세요.
  chunks: Watch / the IV lines / and the Foley / so nothing pulls / .
  goal: 2 · tag: 라인 보호 · icon: shield
  why: so nothing pulls는 살피는 목적을 결과절로 이어요. Watch는 눈을 떼지 않고 계속 본다는 뜻이에요.
  distractorsKo: ['IV 라인이랑 유치도뇨관이 꼬이지 않게 살펴보세요.', '라인이 당겨지면 정맥로가 빠질 위험이 훨씬 커요.']
  blank: pulls ← ['leaks', 'drips', 'clogs', 'pulls']
  decoy: and the suction
    decoy@0: and the suction the IV lines and the Foley so nothing pulls.
    decoy@1: Watch and the suction and the Foley so nothing pulls.
    decoy@2: Watch the IV lines and the suction so nothing pulls.
    decoy@3: Watch the IV lines and the Foley and the suction.

### 11.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Call out if any line gets tight.
  ko: 라인이 팽팽해지면 소리쳐 알려 주세요.
  chunks: Call out / if any line / gets tight / .
  goal: 2 · tag: 경고 구령 · icon: speaker
  why: Call out은 소리 내어 모두에게 알리라는 뜻의 구어예요. if any line gets tight가 소리쳐야 하는 조건이에요.
  distractorsKo: ['라인이 팽팽해지면 손을 들어 알려 주세요.', '라인이 팽팽하면 삽입 부위가 당겨져요.']
  blank: tight ← ['wet', 'dirty', 'tight', 'long']
  decoy: gets cold
    decoy@0: gets cold if any line gets tight.
    decoy@1: Call out gets cold gets tight.
    decoy@2: Call out if any line gets cold.

### 11.3 — B와 다른 필드: distractorsKo
지금:
  en: Before we turn him, who's got the ET tube and who's got the IV lines?
  ko: 돌리기 전에 기관튜브는 누가, IV 라인은 누가 맡을까요?
  chunks: Before we turn him, / who's got / the ET tube / and who's got / the IV lines / ?
  goal: 1 · tag: 담당 정하기 · icon: speech
  why: who's got은 누가 맡았는지 묻는 구어예요. 기관튜브와 IV 라인을 따로 물어 각각 담당이 정해지게 해요.
  distractorsKo: ['돌리기 전에 기관튜브와 IV 라인을 맡을 분들께 말할까요?', '기관튜브와 IV 라인은 돌리는 중에 쉽게 꼬여요.']
  blank: turn ← ['feed', 'bathe', 'dress', 'turn']
  decoy: and who's got the bed
    decoy@0: and who's got the bed who's got the ET tube and who's got the IV lines?
    decoy@1: Before we turn him, and who's got the bed the ET tube and who's got the IV lines?
    decoy@2: Before we turn him, who's got and who's got the bed and who's got the IV lines?
    decoy@3: Before we turn him, who's got the ET tube and who's got the bed the IV lines?
    decoy@4: Before we turn him, who's got the ET tube and who's got and who's got the bed?
검토 B가 본 옛 값:
  en: Before we turn him, who's got the ET tube and who's got the IV lines?
  ko: 돌리기 전에 기관튜브는 누가, IV 라인은 누가 맡을까요?
  chunks: Before we turn him, / who's got / the ET tube / and who's got / the IV lines / ?
  goal: 1 · tag: 담당 정하기 · icon: speech
  why: who's got은 누가 맡았는지 묻는 구어예요. 기관튜브와 IV 라인을 따로 물어 각각 담당이 정해지게 해요.
  distractorsKo: ['돌리기 전에 기관튜브와 IV 라인을 맡을 분들께 말할까요?', '기관튜브와 IV 라인은 담당이 따로 있으면 덜 꼬여요.']
  blank: turn ← ['feed', 'bathe', 'dress', 'turn']
  decoy: and who's got the bed

### 11.4 — B와 다른 필드: 없음
지금:
  en: Let's decide who watches the airway before we move him.
  ko: 옮기기 전에 기도는 누가 볼지 정할게요.
  chunks: Let's decide / who watches / the airway / before we move him / .
  goal: 1 · tag: 담당 확정 · icon: check
  why: Let's decide who watches로 누가 볼지를 같이 정하자고 말해요. before we move him이 정해야 할 시점이에요.
  distractorsKo: ['옮기기 전에 기도는 누가 볼지 물을게요.', '기도 담당이 없으면 돌리는 순간 공백이 생겨요.']
  blank: move ← ['bathe', 'feed', 'dress', 'move']
  decoy: the lights
    decoy@0: the lights who watches the airway before we move him.
    decoy@1: Let's decide the lights the airway before we move him.
    decoy@2: Let's decide who watches the lights before we move him.
    decoy@3: Let's decide who watches the airway the lights.

### 11.5 — B와 다른 필드: 없음
지금:
  en: I'll hold the Foley steady so it doesn't pull during the turn.
  ko: 돌리는 동안 유치도뇨관이 당겨지지 않게 잡고 있을게요.
  chunks: I'll hold / the Foley steady / so it doesn't pull / during the turn / .
  goal: 2 · tag: 도뇨관 잡기 · icon: handshake2
  why: so it doesn't pull이 잡고 있는 목적을 말해요. steady는 흔들리지 않게 꼭 잡아 둔다는 뜻이에요.
  distractorsKo: ['돌리는 동안 유치도뇨관이 꼬이지 않게 잡고 있을게요.', '유치도뇨관은 소변 주머니와 길게 이어져 있어요.']
  blank: steady ← ['warm', 'low', 'neat', 'steady']
  decoy: by the bed
    decoy@0: by the bed the Foley steady so it doesn't pull during the turn.
    decoy@1: I'll hold by the bed so it doesn't pull during the turn.
    decoy@2: I'll hold the Foley steady by the bed during the turn.
    decoy@3: I'll hold the Foley steady so it doesn't pull by the bed.

### 뉘앙스 11·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-secure
    - w-airway
    - w-turn
    - w-tube
    cue: '마취과 간호사와: 돌리는 동안 기관 튜브를 누가 잡을지 확인한다.'
    scale:
    - Who's got the airway?
    - Who's got the tube during the turn?
    - Who has tube, IV lines, and Foley?
    answerAt: 1
    why: 체위를 바꿀 때 기관 튜브와 기도는 마취과 쪽이 맡아요. 간호사는 그 담당이 누구인지 확인해요. 가운데 문장은 튜브를 돌리는 동안 누가 잡는지를 정확히 묻고, 마지막 문장은 IV와 도뇨관까지 한꺼번에 묻는 질문이라 지금 필요한 범위를 넘어요.
    example: Who's got the tube during the turn?
    exKo: 돌리는 동안 기관 튜브는 누가 잡나요?

### 뉘앙스 11·1 context — B와 같음
지금:
    kind: context
    words:
    - w-tube
    - w-turn
    - w-airway
    word: ET tube
    ko: 기관 튜브
    scenes:
    - who: 마취과 간호사와
      icon: me
      en: Are you holding the ET tube during the turn?
      ok: true
    - who: 유도 전 환자에게
      icon: me
      en: Once you're out, we'll turn you with the ET tube taped in place.
      ok: false
      fix: While you're asleep, we'll turn you carefully and keep your breathing tube steady.
    - who: 수술 기록
      icon: board
      en: ET tube secured and lines checked before and after the turn.
      ok: true
    why: ET tube는 팀끼리 쓰는 약어예요. 환자에게는 breathing tube라고 풀어 쓰고, 잠든 뒤 어떻게 돌리는지도 쉬운 말로 전해요.

### 뉘앙스 11·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-airway
    - w-tube
    - w-turn
    who: 마취과 간호사와 · 체위 변경 중 기도
    icon: me
    before:
    - ''
    - I'll hold the tube myself during the turn.
    - ''
    options:
    - The tube will be fine, so just turn him.
    - Are you holding the tube and airway during the turn?
    - I'll hold the tube myself during the turn.
    answer: Are you holding the tube and airway during the turn?
    notes:
      The tube will be fine, so just turn him.: 튜브가 괜찮을 것이라 단정한다. 돌리는 동안 가장 빠지기 쉬운 것이 튜브다.
      Are you holding the tube and airway during the turn?: 기관 튜브와 기도를 누가 잡는지 묻는다. 기도는 마취과 쪽 일이고 간호사는 담당을 확인한다.
      I'll hold the tube myself during the turn.: 기관 튜브를 임의로 맡겠다고 한다. 기도 관리는 마취과의 몫이다.
    why: 체위를 바꿀 때 기도와 기관 튜브는 마취과 쪽이 맡아요. 간호사는 누가 잡는지를 소리 내어 확인해요.
    ko: 돌리는 동안 튜브와 기도를 맡아 주시나요?
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-airway
    - w-tube
    - w-turn
    who: 마취과 간호사와 · 체위 변경 중 기도
    icon: me
    before:
    - ''
    - I'll hold the tube myself during the turn.
    - ''
    options:
    - The tube will be fine, so just turn him.
    - Are you holding the tube and airway during the turn?
    - I'll hold the tube myself during the turn.
    answer: Are you holding the tube and airway during the turn?
    notes:
      The tube will be fine, so just turn him.: 튜브가 괜찮을 것이라 단정한다. 돌리는 동안 가장 빠지기 쉬운 것이 튜브다.
      Are you holding the tube and airway during the turn?: 기관 튜브와 기도를 누가 잡는지 묻는다. 기도는 마취과 쪽 일이고 간호사는 담당을 확인한다.
      I'll hold the tube myself during the turn.: 기관 튜브를 임의로 맡겠다고 한다. 기도 관리는 마취과의 몫이다.
    why: 체위를 바꿀 때 기도와 기관 튜브는 마취과 쪽이 맡아요. 간호사는 누가 잡는지를 소리 내어 확인해요.
    ko: 돌리는 동안 튜브와 기도를 잡고 계신가요

### order 11 — B와 같음
지금:
  ko 체위 변경 관·라인 보호 4문장 순서 · why 기관튜브와 라인 담당을 먼저 정하고, 라인을 살피며, 팽팽하면 소리쳐 알리고, 돌린 뒤 라인이 제자리인지 다시 봐요.
  - Before we turn him, who's got the ET tube and who's got the IV lines? | 돌리기 전에 기관튜브는 누가, IV 라인은 누가 맡을까요 | 담당
  - Good. Watch the IV lines and the Foley so nothing pulls. | 좋아요. 아무것도 당겨지지 않게 IV 라인이랑 유치도뇨관을 살피세요 | 살피기
  - During the turn, call out if any line gets tight. | 돌리는 동안 라인이 팽팽해지면 소리쳐 알려 주세요 | 경고
  - Once he's turned, let's check that every line is still where it was. | 돌린 뒤에는 모든 라인이 제자리인지 확인해요 | 재확인

## 12. 압력점 패딩 — seed 바뀜, 전부 실음
- persona: Kelly Mars (수술 테크) · mood neutral · 배우려 하고 성실함 · 다음 단계를 묻는다 · role colleague
- tagline: He's positioned — should I start draping?
- brief: 압력점을 적절히 패딩하세요.
- goals: ['모든 압력점을 패딩으로 분산한다', '패딩이 유지되는지 점검한다']
- keyPhrases: ["Let's pad every bony prominence.", 'Check the elbows, heels, and the sacrum.', 'Make sure the padding stays in place.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 수술 테크 · neutral · 배우려 하고 성실함 · 항목을 따라 확인한다
  - 옛 tagline: Let's pad the elbows, heels, and any bony point before the drapes go on.

### 12.0 (keyPhrase) — B와 다른 필드: chunks, distractorsKo
지금:
  en: Let's pad every bony prominence.
  ko: 뼈가 튀어나온 곳은 다 패딩할게요.
  chunks: Let's / pad / every bony prominence / .
  goal: 1 · tag: 압력점 패딩 · icon: shield
  why: Let's pad는 함께 하자는 제안이에요. every는 하나도 빠뜨리지 않고 모두라는 뜻이에요.
  distractorsKo: ['뼈가 튀어나온 곳은 두 겹으로 패딩할게요.', '뼈가 튀어나온 곳은 피부가 얇아요.']
  blank: bony ← ['soft', 'swollen', 'bony', 'loose']
  decoy: every pillow
    decoy@0: every pillow pad every bony prominence.
    decoy@1: Let's every pillow every bony prominence.
    decoy@2: Let's pad every pillow.
검토 B가 본 옛 값:
  en: Let's pad every bony prominence.
  ko: 뼈가 튀어나온 곳은 다 패딩할게요.
  chunks: Let's pad / every bony / prominence / .
  goal: 1 · tag: 압력점 패딩 · icon: shield
  why: Let's pad는 함께 하자는 제안이에요. every는 하나도 빠뜨리지 않고 모두라는 뜻이에요.
  distractorsKo: ['튀어나온 곳을 패딩하고 나서 적을게요.', '뼈가 튀어나온 곳은 피부가 얇아요.']
  blank: bony ← ['soft', 'swollen', 'bony', 'loose']
  decoy: every pillow

### 12.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Check the elbows, heels, and the sacrum.
  ko: 팔꿈치, 발꿈치, 엉치뼈를 확인하세요.
  chunks: Check / the elbows, heels, / and the sacrum / .
  goal: 1 · tag: 부위 점검 · icon: check
  why: 세 부위를 순서대로 짚어 빠짐없이 확인하게 해요. 나열 항목을 and로 마무리해 목록이 끝났음을 알려요.
  distractorsKo: ['팔꿈치, 발꿈치, 엉치뼈를 봤으면 기록하세요.', '누우면 엉치뼈에 하중이 실려 있어요.']
  blank: sacrum ← ['navel', 'knuckle', 'sacrum', 'wrist']
  decoy: and the knees
    decoy@0: and the knees the elbows, heels, and the sacrum.
    decoy@1: Check and the knees and the sacrum.
    decoy@2: Check the elbows, heels, and the knees.

### 12.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Make sure the padding stays in place.
  ko: 패딩이 제자리에 유지되는지 확인하세요.
  chunks: Make sure / the padding stays / in place / .
  goal: 2 · tag: 유지 확인 · icon: check
  why: stays in place는 제자리를 벗어나지 않고 그대로 있다는 뜻이에요. Make sure로 한 번 더 확인하라고 말해요.
  distractorsKo: ['패딩이 제자리면 수술포를 덮으세요.', '패딩이 밀리면 뼈 부위가 그대로 드러나요.']
  blank: padding ← ['strap', 'sheet', 'padding', 'tray']
  decoy: in the bag
    decoy@0: in the bag the padding stays in place.
    decoy@1: Make sure in the bag in place.
    decoy@2: Make sure the padding stays in the bag.

### 12.3 — B와 다른 필드: 없음
지금:
  en: Let's pad the elbows, heels, and any bony point before the drapes go on.
  ko: 수술포를 덮기 전에 팔꿈치, 발꿈치, 그리고 뼈가 튀어나온 곳을 패딩할게요.
  chunks: Let's pad / the elbows, heels, / and any bony point / before the drapes go on / .
  goal: 1 · tag: 사전 패딩 · icon: shield
  why: before the drapes go on이 수술포가 덮이기 전이라는 기한을 정해요. and any bony point가 목록 밖 부위도 놓치지 말라는 뜻이에요.
  distractorsKo: ['수술포를 덮기 전에 팔꿈치, 발꿈치, 뼈 부위를 패딩할 패드를 챙길게요.', '수술포를 덮기 전에 패딩을 끝내 두면 나중에 다시 손볼 일이 없어요.']
  blank: drapes ← ['gloves', 'drapes', 'masks', 'gowns']
  decoy: before the lights go on
    decoy@0: before the lights go on the elbows, heels, and any bony point before the drapes go on.
    decoy@1: Let's pad before the lights go on and any bony point before the drapes go on.
    decoy@2: Let's pad the elbows, heels, before the lights go on before the drapes go on.
    decoy@3: Let's pad the elbows, heels, and any bony point before the lights go on.

### 12.4 — B와 다른 필드: 없음
지금:
  en: Let's check that the sacrum padding hasn't shifted.
  ko: 엉치뼈 패딩이 밀리지 않았는지 확인할게요.
  chunks: Let's check / that the sacrum padding / hasn't shifted / .
  goal: 2 · tag: 패딩 점검 · icon: magnify
  why: hasn't shifted는 이미 일어난 이동이 지금까지 없었는지 현재완료로 확인해요. that절이 확인할 내용을 담아요.
  distractorsKo: ['엉치뼈 패딩이 밀렸으면 제자리로 옮길게요.', '엉치뼈 패딩은 체중을 제일 많이 받아요.']
  blank: shifted ← ['shifted', 'warmed', 'dried', 'faded']
  decoy: that the pillow
    decoy@0: that the pillow that the sacrum padding hasn't shifted.
    decoy@1: Let's check that the pillow hasn't shifted.
    decoy@2: Let's check that the sacrum padding that the pillow.

### 12.5 — B와 다른 필드: 없음
지금:
  en: I'll make sure every pressure point stays padded.
  ko: 모든 압력점이 계속 패딩되어 있는지 확인할게요.
  chunks: I'll make sure / every pressure point / stays padded / .
  goal: 2 · tag: 유지 약속 · icon: handshake2
  why: stays padded는 패딩된 상태를 계속 유지한다는 뜻이에요. I'll make sure로 내가 책임지고 확인하겠다고 말해요.
  distractorsKo: ['압력점 패딩이 얇아지면 새 패드로 바꿀게요.', '수술이 길어질수록 압력점의 부담이 커져요.']
  blank: padded ← ['lit', 'heated', 'sealed', 'padded']
  decoy: every pressure gauge
    decoy@0: every pressure gauge every pressure point stays padded.
    decoy@1: I'll make sure every pressure gauge stays padded.
    decoy@2: I'll make sure every pressure point every pressure gauge.

### 뉘앙스 12·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-pad
    - w-bony
    - w-elbow
    - w-heel
    - w-sacrum
    cue: '수술 테크와: 수술포를 덮기 전에, 팔꿈치와 발꿈치와 엉치뼈를 하나씩 짚어 패딩을 확인한다.'
    scale:
    - Is he padded everywhere?
    - Are the bony areas padded?
    - 'Elbows, heels, sacrum: all padded?'
    answerAt: 2
    why: 압력점은 뼈가 겉으로 도드라진 곳이에요. '다 패딩됐어요?'는 어디를 봤는지 남지 않아요. 이 장면은 부위를 이름으로 하나씩 짚는 상황이라 가장 구체적인 마지막 문장이 맞아요.
    example: 'Elbows, heels, sacrum: all padded?'
    exKo: 팔꿈치, 발꿈치, 엉치뼈 모두 패딩됐나요?

### 뉘앙스 12·1 context — B와 같음
지금:
    kind: context
    words:
    - w-bony
    - w-prominence
    - w-pad
    word: bony prominence
    ko: 뼈 돌출부
    scenes:
    - who: 수술 테크와
      icon: me
      en: Did we pad every bony prominence before the drapes?
      ok: true
    - who: 수술 기록
      icon: board
      en: Bony prominences padded; skin intact at start of case.
      ok: true
    - who: 유도 전 환자에게
      icon: me
      en: Your bony prominences make you prone to pressure injury, so we'll pad them.
      ok: false
      fix: We'll add soft cushions under your hips and heels so nothing presses on your skin.
    why: bony prominence는 팀끼리 압력이 몰리는 부위를 가리키는 말이에요. 환자에게 '상처 입기 쉽다'고 하면 몸을 탓하는 말로 들릴 수 있어서, 어디를 받쳐 주는지를 쉬운 말로 전해요.

### 뉘앙스 12·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-pad
    - w-elbow
    - w-heel
    - w-sacrum
    - w-stay
    who: 수술 테크와 · 압력점 패딩
    icon: me
    before:
    - ''
    - I padded him already, so we're done.
    - ''
    options:
    - Let's pad each bony point, then check the padding stays in place.
    - I padded him already, so we're done.
    - Let's pad only where we can reach.
    answer: Let's pad each bony point, then check the padding stays in place.
    notes:
      Let's pad each bony point, then check the padding stays in place.: 패딩을 한 뒤 제자리에 있는지 다시 본다. 눌림이 생기는 곳을 계속 지킨다.
      I padded him already, so we're done.: 한 번 했으니 끝났다고 여긴다. 자세를 잡는 동안 패딩이 밀릴 수 있다.
      Let's pad only where we can reach.: 닿는 곳만 하면 손이 닿지 않는 압력점이 비어 있게 된다.
    why: 패딩은 한 번 대는 것으로 끝나지 않고, 자세를 잡은 뒤에도 제자리에 있는지 확인해요.
    ko: 뼈가 튀어나온 곳을 패딩하고 제자리에 있는지 확인해요

### order 12 — B와 같음
지금:
  ko 압력점 패딩 4문장 순서 · why 수술포 전에 패딩할 곳을 말하고, 세 부위에 패딩이 있는지 보고, 그 세 곳의 패딩이 유지되는지 확인한 뒤, 확인했다고 기록해요.
  - Let's pad every bony prominence before the drapes go on. | 수술포 전에 뼈가 튀어나온 곳은 다 패딩할게요 | 패딩
  - Check that the elbows, heels, and sacrum all have it. | 팔꿈치, 발꿈치, 엉치뼈에 다 있는지 확인하세요 | 부위
  - After you check those three, make sure the padding stays in place. | 그 세 곳을 본 뒤에는 패딩이 제자리에 유지되는지 확인하세요 | 유지
  - I'll note in the chart that they were padded and checked. | 패딩하고 확인했다고 차트에 적어 둘게요 | 기록

## 13. 관절 과신전 방지 — seed 바뀜, 전부 실음
- persona: Peter Nguyen (마취과 의사) · mood neutral · 세심함 · 손을 보태며 묻는다 · role colleague
- tagline: I'm adjusting his arm and neck — how do you want them?
- brief: 관절이 과신전되지 않도록 방지하세요.
- goals: ['관절을 중립 범위로 유지한다', '사지가 늘어지지 않게 지지한다']
- keyPhrases: ['Keep the joints in a natural, neutral range.', "The neck and shoulder shouldn't be over-extended.", "Support the limb so it doesn't hang."]
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 마취과 의사 · neutral · 세심함 · 정확히 짚어준다
  - 옛 tagline: Let's make sure his shoulder and neck aren't over-extended in this position.

### 13.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Keep the joints in a natural, neutral range.
  ko: 관절은 자연스럽고 중립적인 범위로 유지하세요.
  chunks: Keep / the joints / in a natural, neutral range / .
  goal: 1 · tag: 관절 범위 · icon: compass
  why: natural, neutral처럼 형용사를 쉼표로 이어 범위의 성격을 두 번 말해요. range는 움직여도 되는 허용 폭을 뜻해요.
  distractorsKo: ['관절이 중립 범위면 받침을 고정하세요.', '관절은 중립 범위를 벗어나면 통증이 생겨요.']
  blank: range ← ['rule', 'limit', 'level', 'range']
  decoy: in a natural, fixed angle
    decoy@0: in a natural, fixed angle the joints in a natural, neutral range.
    decoy@1: Keep in a natural, fixed angle in a natural, neutral range.
    decoy@2: Keep the joints in a natural, fixed angle.
검토 B가 본 옛 값:
  en: Keep the joints in a natural, neutral range.
  ko: 관절은 자연스럽고 중립적인 범위로 유지하세요.
  chunks: Keep the joints / in a natural, / neutral range / .
  goal: 1 · tag: 관절 범위 · icon: compass
  why: natural, neutral처럼 형용사를 쉼표로 이어 범위의 성격을 두 번 말해요. range는 움직여도 되는 허용 폭을 뜻해요.
  distractorsKo: ['관절이 중립 범위면 받침을 고정하세요.', '관절은 중립 범위를 벗어나면 통증이 생겨요.']
  blank: range ← ['rule', 'limit', 'level', 'range']
  decoy: fixed angle

### 13.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: The neck and shoulder shouldn't be over-extended.
  ko: 목과 어깨가 과하게 늘어나면 안 돼요.
  chunks: The neck and shoulder / shouldn't be / over-extended / .
  goal: 1 · tag: 과신전 금지 · icon: shield
  why: shouldn't be는 하면 안 되는 상태를 말하는 꼴이에요. over-extended는 정상 범위를 넘게 젖혀졌다는 뜻이에요.
  distractorsKo: ['목과 어깨가 과하게 꺾이면 안 돼요.', '목과 어깨는 과하게 꺾이면 아파요.']
  blank: shouldn't ← ["can't", "won't", "wouldn't", "shouldn't"]
  decoy: while he's prone
    decoy@0: while he's prone shouldn't be over-extended.
    decoy@1: The neck and shoulder while he's prone over-extended.
    decoy@2: The neck and shoulder shouldn't be while he's prone.

### 13.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Support the limb so it doesn't hang.
  ko: 사지가 늘어지지 않게 지지해 주세요.
  chunks: Support / the limb / so it doesn't hang / .
  goal: 2 · tag: 사지 지지 · icon: handshake2
  why: so it doesn't hang이 지지하는 목적을 말해요. limb는 팔이나 다리 같은 사지를 가리켜요.
  distractorsKo: ['사지를 지지한 다음에 맥박을 봐 주세요.', '늘어진 사지는 관절을 잡아당겨요.']
  blank: limb ← ['cord', 'limb', 'hose', 'pad']
  decoy: so it doesn't beep
    decoy@0: so it doesn't beep the limb so it doesn't hang.
    decoy@1: Support so it doesn't beep so it doesn't hang.
    decoy@2: Support the limb so it doesn't beep.
검토 B가 본 옛 값:
  en: Support the limb so it doesn't hang.
  ko: 사지가 늘어지지 않게 지지해 주세요.
  chunks: Support the limb / so it doesn't / hang / .
  goal: 2 · tag: 사지 지지 · icon: handshake2
  why: so it doesn't hang이 지지하는 목적을 말해요. limb는 팔이나 다리 같은 사지를 가리켜요.
  distractorsKo: ['사지를 지지한 다음에 맥박을 봐 주세요.', '늘어진 사지는 관절을 잡아당겨요.']
  blank: limb ← ['cord', 'limb', 'hose', 'pad']
  decoy: beep

### 13.3 — B와 다른 필드: 없음
지금:
  en: Let's make sure his shoulder and neck aren't over-extended in this position.
  ko: 이 자세에서 어깨와 목이 과신전되지 않았는지 확인할게요.
  chunks: Let's make sure / his shoulder and neck / aren't over-extended / in this position / .
  goal: 1 · tag: 과신전 확인 · icon: check
  why: aren't over-extended는 과하게 젖혀지지 않은 상태를 확인해요. in this position이 이 체위에서의 위험임을 짚어요.
  distractorsKo: ['이 자세에서 어깨와 목이 과신전됐으면 받침을 다시 댈게요.', '이 자세에서는 어깨와 목이 뒤로 젖혀지기 쉬워요.']
  blank: position ← ['position', 'room', 'bed', 'chair']
  decoy: in recovery
    decoy@0: in recovery his shoulder and neck aren't over-extended in this position.
    decoy@1: Let's make sure in recovery aren't over-extended in this position.
    decoy@2: Let's make sure his shoulder and neck in recovery in this position.
    decoy@3: Let's make sure his shoulder and neck aren't over-extended in recovery.

### 13.4 — B와 다른 필드: 없음
지금:
  en: Let's keep every joint in a neutral range during the case.
  ko: 수술 내내 모든 관절을 중립 범위로 유지할게요.
  chunks: Let's keep / every joint / in a neutral range / during the case / .
  goal: 1 · tag: 유지 약속 · icon: handshake2
  why: during the case가 유지해야 하는 기간 전체를 말해요. every joint로 예외 없이 모든 관절을 대상에 넣어요.
  distractorsKo: ['수술 내내 모든 관절을 30분마다 살펴볼게요.', '수술이 길어지면 자세가 서서히 변해요.']
  blank: case ← ['case', 'shift', 'visit', 'walk']
  decoy: for the next case
    decoy@0: for the next case every joint in a neutral range during the case.
    decoy@1: Let's keep for the next case in a neutral range during the case.
    decoy@2: Let's keep every joint for the next case during the case.
    decoy@3: Let's keep every joint in a neutral range for the next case.

### 13.5 — B와 다른 필드: 없음
지금:
  en: I'll support his arm so it doesn't hang off the table.
  ko: 팔이 수술대 밖으로 늘어지지 않게 지지할게요.
  chunks: I'll support / his arm / so it doesn't hang / off the table / .
  goal: 2 · tag: 팔 지지 · icon: handshake2
  why: so it doesn't hang off the table이 지지하는 목적을 말해요. support는 받쳐서 떨어지지 않게 한다는 뜻이에요.
  distractorsKo: ['팔 아래 받칠 쿠션을 수술대 옆에 놓을게요.', '수술대 밖으로 나온 팔은 금방 저려 와요.']
  blank: support ← ['wash', 'support', 'count', 'weigh']
  decoy: over his head
    decoy@0: over his head his arm so it doesn't hang off the table.
    decoy@1: I'll support over his head so it doesn't hang off the table.
    decoy@2: I'll support his arm over his head off the table.
    decoy@3: I'll support his arm so it doesn't hang over his head.

### 뉘앙스 13·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-joint
    - w-neutral
    - w-range
    - w-extend
    cue: '마취과 의사와: 환자의 목이 중립 범위 안에 있는지 기준을 짚어 확인한다.'
    scale:
    - Is his neck in a neutral range?
    - Neck neutral, shoulders down, arms under 90?
    - Let's recheck every joint from head to toe.
    answerAt: 0
    why: 목 하나를 확인하는 장면이라 중립 범위라는 기준을 짚어 묻는 첫 문장이 맞아요. 어깨와 팔까지 늘어놓거나 온몸을 처음부터 다시 보자고 하면 지금 묻는 범위를 넘어요.
    example: Is his neck in a neutral range from where you are?
    exKo: 거기서 보시기에 목이 중립 범위 안에 있나요?
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-joint
    - w-neutral
    - w-range
    - w-extend
    cue: '마취과 의사와: 환자의 목과 어깨가 중립 범위 안에 있는지 가볍게 물어 확인한다.'
    scale:
    - Is his neck all right?
    - Is his neck in a neutral range?
    - Neck and shoulder neutral, no over-extension?
    answerAt: 0
    why: 수술 중 관절은 자연스러운 중립 범위에 두어요. 이 장면은 목 하나를 가볍게 확인하는 상황이라 짧게 묻는 첫 문장이 맞고, 뒤의 문장은 확인 대상과 기준을 더 구체적으로 짚어 가요.
    example: Is his neck all right from where you are?
    exKo: 거기서 보시기에 목은 괜찮은가요?

### 뉘앙스 13·1 context — B와 같음
지금:
    kind: context
    words:
    - w-neutral
    - w-joint
    - w-range
    word: neutral
    ko: 중립
    scenes:
    - who: 유도 전 환자에게
      icon: me
      en: Your cervical spine and shoulders will be neutral and not hyperextended.
      ok: false
      fix: We'll keep your neck and shoulders comfortably straight, with nothing stretched.
    - who: 마취과 의사와
      icon: me
      en: Is his neck still in a neutral range from where you are?
      ok: true
    - who: 수술 기록
      icon: board
      en: Joints kept neutral; no over-extension noted at shoulder or neck.
      ok: true
    why: neutral은 관절이 꺾이거나 늘어나지 않은 자연스러운 위치를 가리키는 팀의 말이에요. 환자에게 cervical spine이나 hyperextended 같은 말을 쓰면 알아듣기 어려워서, 편하게 곧게 둔다고 풀어 줘요.

### 뉘앙스 13·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-support
    - w-limb
    - w-hang
    - w-joint
    who: 마취과 의사와 · 팔 늘어짐 방지
    icon: me
    before:
    - ''
    - Let the arm hang off the table, it's fine.
    - ''
    options:
    - I'll tuck the arm under him so it stays put.
    - I'll support his arm so it doesn't hang off the table.
    - Let the arm hang off the table, it's fine.
    answer: I'll support his arm so it doesn't hang off the table.
    notes:
      I'll tuck the arm under him so it stays put.: 팔을 몸 밑에 끼우면 눌려서 오히려 신경 압박이 생길 수 있다.
      I'll support his arm so it doesn't hang off the table.: 팔을 받쳐서 수술대 밖으로 늘어지지 않게 한다. 간호사가 직접 할 수 있는 지지다.
      Let the arm hang off the table, it's fine.: 팔이 늘어져도 괜찮다고 한다. 어깨와 신경에 당김이 간다.
    why: 팔이나 다리는 수술대 밖으로 늘어지지 않게 받쳐요. 수술 중 팔의 위치를 바꾸는 일은 집도의·마취과와 함께 정해요.
    ko: 팔이 수술대 밖으로 늘어지지 않게 받칠게요

### order 13 — B와 같음
지금:
  ko 관절 과신전 방지 4문장 순서 · why 먼저 관절 범위의 원칙을 말하고, 목과 어깨에도 같은 원칙을 짚고, 사지를 받친 뒤, 수술 내내 그 범위를 지키겠다고 약속해요.
  - Keep the joints in a natural, neutral range. | 관절은 자연스럽고 중립적인 범위로 유지하세요 | 원칙
  - That goes for his neck and shoulder too — don't over-extend them. | 목과 어깨도 마찬가지예요 — 과하게 젖히지 마세요 | 확인
  - Support the limb so it doesn't hang off the table. | 팔다리가 수술대 밖으로 늘어지지 않게 지지하세요 | 지지
  - Once everything is supported, I'll keep every joint in that range during the case. | 다 받쳤으면 수술 내내 모든 관절을 그 범위로 유지할게요 | 약속

## 14. 장시간 수술 체위 재점검 — seed 바뀜, 전부 실음
- persona: Sharon Delacroix (순회간호사) · mood neutral · 책임감 강함 · 진행 상황을 전한다 · role colleague
- tagline: This one's turning into a long case — they're only about halfway done.
- brief: 장시간 수술에서 체위와 압력점을 주기적으로 재점검하세요.
- goals: ['주기적으로 압력점과 패딩을 재점검한다', '점검 내용을 기록한다']
- keyPhrases: ["It's been a while — let's reassess the pressure points.", 'Any redness or shifting we should correct?', "I'll document the position check."]
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 순회간호사 · neutral · 책임감 강함 · 시간을 챙긴다
  - 옛 tagline: We've been going a few hours now — let's recheck the pressure points and padding.

### 14.0 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: It's been a while — let's reassess the pressure points.
  ko: 시간이 좀 지났으니 압력점을 다시 평가할게요.
  chunks: It's been a while / — / let's reassess / the pressure points / .
  goal: 1 · tag: 시간 경과 · icon: calendar
  why: It's been a while은 한참 지났다는 뜻의 구어예요. let's reassess는 다시 평가하자는 제안이에요.
  distractorsKo: ['시간이 좀 지났으니 압력점을 보려고 손전등을 켤게요.', '압력점은 시간이 갈수록 상태가 달라져요.']
  blank: while ← ['while', 'day', 'month', 'year']
  decoy: It's only been a short while
    decoy@0: It's only been a short while — let's reassess the pressure points.
    decoy@1: It's been a while It's only been a short while let's reassess the pressure points.
    decoy@2: It's been a while — It's only been a short while the pressure points.
    decoy@3: It's been a while — let's reassess It's only been a short while.
검토 B가 본 옛 값:
  en: It's been a while — let's reassess the pressure points.
  ko: 시간이 좀 지났으니 압력점을 다시 평가할게요.
  chunks: It's / been a while / — let's reassess / the pressure points / .
  goal: 1 · tag: 시간 경과 · icon: calendar
  why: It's been a while은 한참 지났다는 뜻의 구어예요. let's reassess는 다시 평가하자는 제안이에요.
  distractorsKo: ['시간이 좀 지났으니 압력점을 보려고 손전등을 켤게요.', '압력점은 시간이 갈수록 상태가 달라져요.']
  blank: while ← ['while', 'day', 'month', 'year']
  decoy: for a short while

### 14.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Any redness or shifting we should correct?
  ko: 바로잡아야 할 발적이나 밀림이 있나요?
  chunks: Any redness / or shifting / we should correct / ?
  goal: 1 · tag: 이상 질문 · icon: magnify
  why: Any redness or shifting ...?는 있는지 없는지 묻는 짧은 질문이에요. we should correct가 바로잡아야 할 것만 물어 범위를 좁혀요.
  distractorsKo: ['바로잡을 발적이나 밀림을 보셨어요?', '바로잡아야 할 발적이나 밀림이 어디 있나요?']
  blank: shifting ← ['shifting', 'noise', 'smell', 'glare']
  decoy: or swelling
    decoy@0: or swelling or shifting we should correct?
    decoy@1: Any redness or swelling we should correct?
    decoy@2: Any redness or shifting or swelling?

### 14.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: I'll document the position check.
  ko: 자세 확인 내용을 기록할게요.
  chunks: I'll / document / the position check / .
  goal: 2 · tag: 기록 약속 · icon: pencil
  why: document는 문서로 남긴다는 뜻의 동사예요. position check를 명사구로 묶어 무엇을 남기는지 한 덩어리로 말해요.
  distractorsKo: ['자세 확인 내용을 구두로 전할게요.', '자세 확인은 기록에 남아요.']
  blank: document ← ['announce', 'order', 'document', 'print']
  decoy: the supply check
    decoy@0: the supply check document the position check.
    decoy@1: I'll the supply check the position check.
    decoy@2: I'll document the supply check.
검토 B가 본 옛 값:
  en: I'll document the position check.
  ko: 자세 확인 내용을 기록할게요.
  chunks: I'll document / the position / check / .
  goal: 2 · tag: 기록 약속 · icon: pencil
  why: document는 문서로 남긴다는 뜻의 동사예요. position check를 명사구로 묶어 무엇을 남기는지 한 덩어리로 말해요.
  distractorsKo: ['자세 확인 내용을 구두로 전할게요.', '자세 확인은 기록에 남아요.']
  blank: document ← ['announce', 'order', 'document', 'print']
  decoy: the supply

### 14.3 — B와 다른 필드: 없음
지금:
  en: We've been going a few hours now — let's recheck the pressure points and padding.
  ko: 몇 시간째 진행 중이니 압력점과 패딩을 다시 확인할게요.
  chunks: We've been going / a few hours now / — let's recheck / the pressure points / and padding / .
  goal: 1 · tag: 재점검 · icon: redo
  why: We've been going은 일이 계속 진행 중이라는 현재완료 진행형이에요. a few hours now가 재점검이 필요한 이유를 시간으로 말해요.
  distractorsKo: ['몇 시간째 진행 중이니 압력점과 패딩을 확인할 담당을 지정할게요.', '몇 시간째 지나면 패딩이 눌려서 두께가 줄어요.']
  blank: recheck ← ['rewrite', 'relabel', 'recheck', 'reorder']
  decoy: just a few minutes
    decoy@0: just a few minutes a few hours now — let's recheck the pressure points and padding.
    decoy@1: We've been going just a few minutes — let's recheck the pressure points and padding.
    decoy@2: We've been going a few hours now just a few minutes the pressure points and padding.
    decoy@3: We've been going a few hours now — let's recheck just a few minutes and padding.
    decoy@4: We've been going a few hours now — let's recheck the pressure points just a few minutes.

### 14.4 — B와 다른 필드: distractorsKo
지금:
  en: Let's check for any redness where the padding has been.
  ko: 패딩이 있던 자리에 발적이 없는지 확인할게요.
  chunks: Let's check / for any redness / where the padding / has been / .
  goal: 1 · tag: 발적 확인 · icon: magnify
  why: where the padding has been은 패딩이 있었던 자리를 관계부사로 짚어요. for any redness로 발적의 유무를 확인 대상으로 삼아요.
  distractorsKo: ['패딩이 있던 자리에 발적이 보이면 기록할게요.', '장시간 눌린 자리는 붉은 자국이 남아요.']
  blank: padding ← ['suction', 'monitor', 'padding', 'light']
  decoy: where the light
    decoy@0: where the light for any redness where the padding has been.
    decoy@1: Let's check where the light where the padding has been.
    decoy@2: Let's check for any redness where the light has been.
    decoy@3: Let's check for any redness where the padding where the light.
검토 B가 본 옛 값:
  en: Let's check for any redness where the padding has been.
  ko: 패딩이 있던 자리에 발적이 없는지 확인할게요.
  chunks: Let's check / for any redness / where the padding / has been / .
  goal: 1 · tag: 발적 확인 · icon: magnify
  why: where the padding has been은 패딩이 있었던 자리를 관계부사로 짚어요. for any redness로 발적의 유무를 확인 대상으로 삼아요.
  distractorsKo: ['패딩이 있던 자리에 발적이 보이면 기록할게요.', '패딩을 길게 대고 있으면 붉은 자국이 남아요.']
  blank: padding ← ['suction', 'monitor', 'padding', 'light']
  decoy: where the light

### 14.5 — B와 다른 필드: chunks
지금:
  en: I'll record what we corrected and who checked it.
  ko: 무엇을 바로잡았고 누가 확인했는지 기록할게요.
  chunks: I'll record / what we corrected / and / who checked it / .
  goal: 2 · tag: 교정 기록 · icon: pencil
  why: what we corrected와 who checked는 각각 의문사 절로 기록할 두 항목을 말해요. 무엇을 고쳤는지와 누가 확인했는지를 함께 남겨요.
  distractorsKo: ['무엇을 바로잡았고 언제 확인했는지 기록할게요.', '교정 내용과 확인한 사람은 기록에 남아요.']
  blank: record ← ['order', 'print', 'record', 'count']
  decoy: what we ordered
    decoy@0: what we ordered what we corrected and who checked it.
    decoy@1: I'll record what we ordered and who checked it.
    decoy@2: I'll record what we corrected what we ordered who checked it.
    decoy@3: I'll record what we corrected and what we ordered.
검토 B가 본 옛 값:
  en: I'll record what we corrected and who checked it.
  ko: 무엇을 바로잡았고 누가 확인했는지 기록할게요.
  chunks: I'll record / what we corrected / and who checked / it / .
  goal: 2 · tag: 교정 기록 · icon: pencil
  why: what we corrected와 who checked는 각각 의문사 절로 기록할 두 항목을 말해요. 무엇을 고쳤는지와 누가 확인했는지를 함께 남겨요.
  distractorsKo: ['무엇을 바로잡았고 언제 확인했는지 기록할게요.', '교정 내용과 확인한 사람은 기록에 남아요.']
  blank: record ← ['order', 'print', 'record', 'count']
  decoy: what we ordered

### 뉘앙스 14·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-reassess
    - w-pressure
    - w-point
    - w-recheck
    - w-pad
    cue: '순회간호사와: 수술이 길어져, 압력점과 패딩을 지금 다시 보자고 말을 꺼낸다.'
    scale:
    - Should we look at him again?
    - Time to recheck pressure points and padding?
    - Recheck points, padding, and chart it now?
    answerAt: 1
    why: 수술이 길어지면 같은 자리가 계속 눌려 상태가 달라질 수 있어서 압력점과 패딩을 다시 봐요. 다시 보는 것은 이 장면의 핵심이라 무엇을 볼지 짚는 가운데 문장이 맞고, 마지막 문장은 기록까지 한꺼번에 얹어요.
    example: Time to recheck pressure points and padding?
    exKo: 압력점과 패딩을 다시 확인할 때 됐나요?

### 뉘앙스 14·1 context — B와 같음
지금:
    kind: context
    words:
    - w-recheck
    - w-pressure
    - w-point
    - w-redness
    word: recheck
    ko: 다시 확인하다
    scenes:
    - who: 순회간호사와
      icon: me
      en: It's been a while, so let's recheck his pressure points.
      ok: true
    - who: 회복실의 환자에게
      icon: me
      en: We rechecked your pressure points and found redness over the sacrum.
      ok: false
      fix: We looked at your skin again during surgery and saw some redness; we've noted it so we can keep an eye on it.
    - who: 수술 기록
      icon: board
      en: Position recheck done; redness at sacrum, padding adjusted.
      ok: true
    why: recheck는 오래 걸리는 수술 중 팀이 압력점을 다시 보는 확인이에요. 환자에게는 sacrum 같은 전문어와 결과만 던지면 불안해요. 무엇을 봤고 어떻게 지켜볼지를 쉬운 말로 이어서 알려 줘요.

### 뉘앙스 14·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-document
    - w-record
    - w-correct
    - w-redness
    who: 순회간호사와 · 장시간 수술 중 점검 기록
    icon: me
    before:
    - ''
    - Nothing changed, so there's nothing to record.
    - ''
    options:
    - Nothing changed, so there's nothing to record.
    - I'll record it at the end of the case.
    - I'll record what we checked and who checked it.
    answer: I'll record what we checked and who checked it.
    notes:
      Nothing changed, so there's nothing to record.: 변화가 없으면 기록할 것이 없다고 여긴다. 확인했다는 사실 자체가 남지 않는다.
      I'll record it at the end of the case.: 끝나고 몰아서 쓰면 중간에 본 것이 흐려지고 확인 시점이 남지 않는다.
      I'll record what we checked and who checked it.: 무엇을 봤고 누가 봤는지를 남긴다. 나중에 같은 정보를 이어받을 수 있다.
    why: 재점검은 한 일을 바로 기록으로 남겨야 이어받는 사람이 알 수 있어요. 기록 양식과 항목은 기관 정책을 따라요.
    ko: 무엇을 확인했고 누가 확인했는지 기록할게요

### order 14 — B와 같음
지금:
  ko 장시간 체위 재점검 4문장 순서 · why 시간이 지났다고 재평가를 시작하고, 이상을 묻고, 찾은 것을 바로잡은 뒤, 고친 것과 확인한 사람을 기록해요.
  - It's been a while — let's reassess the pressure points. | 시간이 좀 지났으니 압력점을 다시 평가할게요 | 시작
  - Any redness or shifting we should correct? | 바로잡아야 할 발적이나 밀림이 있나요 | 질문
  - Let's fix what we find right away. | 찾은 건 바로 바로잡아요 | 교정
  - I'll record what we corrected and who checked it. | 무엇을 바로잡았고 누가 확인했는지 기록할게요 | 기록

## 15. 체위 변경 중 활력 급강하 — seed 바뀜, 전부 실음
- persona: Dr. Helen Cross (마취과 의사) · mood neutral · 위기에 침착함 · 빠르게 지시한다 · role colleague
- tagline: He's turned — I'm just re-securing the tube. How's he looking?
- brief: 체위 변경 후 활력이 급강하한 환자에게 대응하세요.
- goals: ['체위성 저혈압을 신속히 인지한다', '체위를 복원하고 팀과 대응한다']
- keyPhrases: ['His blood pressure dropped right after the position change.', "Let's bring the table back to neutral.", 'Do you want me to grab some fluids?']
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 마취과 의사 · neutral · 위기에 침착함 · 빠르게 지시한다
  - 옛 tagline: His pressure just dropped hard after we repositioned — let's level the table and check.
  - 옛 keyPhrases: ['His blood pressure dropped right after the position change.', "Let's bring the table back to neutral.", "I'll grab fluids and let anesthesia know."]

### 15.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: His blood pressure dropped right after the position change.
  ko: 자세를 바꾼 직후에 혈압이 떨어졌어요.
  chunks: His blood pressure / dropped / right after / the position change / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: right after로 변화가 일어난 시점을 짚어요. dropped는 갑자기 낮아졌다는 보고 동사예요. 처치는 상대 판단을 따라요.
  distractorsKo: ['자세를 바꾼 직후에 혈압이 두 번 떨어졌어요.', '마취 중에는 혈압이 체위에 민감해요.']
  blank: pressure ← ['sugar', 'flow', 'volume', 'pressure']
  decoy: on the screen
    decoy@0: on the screen dropped right after the position change.
    decoy@1: His blood pressure on the screen right after the position change.
    decoy@2: His blood pressure dropped on the screen the position change.
    decoy@3: His blood pressure dropped right after on the screen.

### 15.1 (keyPhrase) — B와 다른 필드: ko, distractorsKo
지금:
  en: Let's bring the table back to neutral.
  ko: 테이블을 다시 중립으로 되돌려요.
  chunks: Let's bring / the table back / to neutral / .
  goal: 2 · tag: 중립 복귀 · icon: redo
  why: bring ... back to neutral은 원래의 중립으로 돌려놓는다는 뜻이에요. back이 되돌아가는 방향을 말해요.
  distractorsKo: ['중립으로 되돌렸으면 말씀드려요.', '수술대 경사는 조작 장치로 바꿔요.']
  blank: back ← ['up', 'out', 'over', 'back']
  decoy: to the wall
    decoy@0: to the wall the table back to neutral.
    decoy@1: Let's bring to the wall to neutral.
    decoy@2: Let's bring the table back to the wall.
검토 B가 본 옛 값:
  en: Let's bring the table back to neutral.
  ko: 테이블을 다시 중립으로 되돌릴게요.
  chunks: Let's bring / the table back / to neutral / .
  goal: 2 · tag: 중립 복귀 · icon: redo
  why: bring ... back to neutral은 원래의 중립으로 돌려놓는다는 뜻이에요. back이 되돌아가는 방향을 말해요.
  distractorsKo: ['중립으로 되돌렸으면 말씀드릴게요.', '수술대 경사는 조작 장치로 바꿔요.']
  blank: back ← ['up', 'out', 'over', 'back']
  decoy: to the wall

### 15.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, icon, why, decoy, distractorsKo
지금:
  en: Do you want me to grab some fluids?
  ko: 제가 수액을 가져올까요?
  chunks: Do you want me / to grab / some fluids / ?
  goal: 2 · tag: 수액 묻기 · icon: speech
  why: Do you want me to…?로 할 일을 제안하면서 결정은 상대에게 남겨요. grab은 얼른 가져온다는 구어예요. 수액을 쓸지는 마취과 의사가 정해요.
  distractorsKo: ['제가 담요를 가져올까요?', '수액은 혈압을 올리는 데 써요.']
  blank: fluids ← ['gloves', 'fluids', 'tape', 'towels']
  decoy: some gauze
    decoy@0: some gauze to grab some fluids?
    decoy@1: Do you want me some gauze some fluids?
    decoy@2: Do you want me to grab some gauze?
검토 B가 본 옛 값:
  en: I'll grab fluids and let anesthesia know.
  ko: 수액을 가져오고 마취과에 알릴게요.
  chunks: I'll grab fluids / and let / anesthesia know / .
  goal: 2 · tag: 수액·알림 · icon: pager
  why: let ... know는 알려 준다는 뜻의 구어예요. 수액을 실제로 쓸지는 마취 쪽 판단이라 이 문장은 준비와 알림의 말투로만 익혀요.
  distractorsKo: ['수액을 가져오고 큰 소리로 알릴게요.', '수액 라인은 팔에 미리 잡아 둬요.']
  blank: fluids ← ['gloves', 'fluids', 'tape', 'towels']
  decoy: and update the chart

### 15.3 — B와 다른 필드: 없음
지금:
  en: His pressure just dropped hard after we repositioned — let's level the table and check.
  ko: 자세를 바꾸자마자 혈압이 확 떨어졌어요 — 테이블을 수평으로 맞추고 확인할게요.
  chunks: His pressure just dropped / hard after we repositioned / — let's level the table / and check / .
  goal: 1 · tag: 혈압 보고 · icon: siren
  why: just dropped hard가 갑작스럽고 큰 하락을 강조해요. let's level the table and check는 테이블부터 맞추고 상태를 본다는 제안이에요.
  distractorsKo: ['자세를 바꾸자마자 혈압과 맥박이 확 떨어졌어요 — 테이블을 수평으로 맞추고 확인할게요.', '자세를 바꾸자마자 혈압이 확 떨어졌어요 — 맞추고 확인했으면 기록할게요.']
  blank: level ← ['lock', 'level', 'raise', 'fold']
  decoy: the cart
    decoy@0: the cart hard after we repositioned — let's level the table and check.
    decoy@1: His pressure just dropped the cart — let's level the table and check.
    decoy@2: His pressure just dropped hard after we repositioned the cart and check.
    decoy@3: His pressure just dropped hard after we repositioned — let's level the table the cart.

### 15.4 — B와 다른 필드: en, ko, chunks, distractorsKo
지금:
  en: Let's tell the surgeon his pressure is dropping.
  ko: 집도의에게 혈압이 떨어지고 있다고 알려요.
  chunks: Let's tell / the surgeon / his pressure / is dropping / .
  goal: 2 · tag: 알림 · icon: pager
  why: Let's tell로 함께 알리자고 제안해요. his pressure is dropping은 지금도 떨어지는 중이라는 진행형 보고예요.
  distractorsKo: ['혈압이 떨어진다고 알린 다음에 시각을 적을게요.', '낮은 혈압은 장기로 가는 피를 줄여요.']
  blank: pressure ← ['pressure', 'voice', 'gown', 'chart']
  decoy: his pressure cuff
    decoy@0: his pressure cuff the surgeon his pressure is dropping.
    decoy@1: Let's tell his pressure cuff his pressure is dropping.
    decoy@2: Let's tell the surgeon his pressure cuff is dropping.
    decoy@3: Let's tell the surgeon his pressure his pressure cuff.
검토 B가 본 옛 값:
  en: Let's tell anesthesia his pressure is dropping.
  ko: 마취과에 혈압이 떨어지고 있다고 알릴게요.
  chunks: Let's tell / anesthesia / his pressure is dropping / .
  goal: 2 · tag: 알림 · icon: pager
  why: Let's tell로 함께 알리자고 제안해요. his pressure is dropping은 지금도 떨어지는 중이라는 진행형 보고예요.
  distractorsKo: ['혈압이 떨어진다고 알린 다음에 시각을 적을게요.', '혈압은 모니터에서 숫자로 바로 보여요.']
  blank: pressure ← ['pressure', 'voice', 'gown', 'chart']
  decoy: his pressure cuff

### 15.5 — B와 다른 필드: 없음
지금:
  en: We'll bring him back to neutral and recheck his pressure.
  ko: 다시 중립으로 되돌리고 혈압을 재확인할게요.
  chunks: We'll bring him back / to neutral / and recheck / his pressure / .
  goal: 2 · tag: 복귀 후 확인 · icon: redo
  why: We'll로 팀이 함께 한다고 말해요. recheck의 re-가 다시 확인한다는 뜻이에요.
  distractorsKo: ['중립으로 되돌려 혈압을 잰 다음에 기록할게요.', '혈압 수치는 모니터에 그래프로도 나와요.']
  blank: recheck ← ['recheck', 'rewrite', 'reprint', 'relabel']
  decoy: to the screen
    decoy@0: to the screen to neutral and recheck his pressure.
    decoy@1: We'll bring him back to the screen and recheck his pressure.
    decoy@2: We'll bring him back to neutral to the screen his pressure.
    decoy@3: We'll bring him back to neutral and recheck to the screen.

### 뉘앙스 15·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-blood
    - w-pressure
    - w-drop
    - w-reposition
    - w-level
    cue: '마취과 의사와: 자세를 바꾼 직후 혈압이 떨어진 것을, 언제 떨어졌는지까지 짧게 알린다.'
    scale:
    - His pressure dropped right after we repositioned.
    - Pressure dropped after the turn — I'll start fluids.
    - Pressure's crashing — I'm putting him flat and running fluids wide.
    answerAt: 0
    why: 자세를 바꾼 직후라는 때를 함께 알리면 마취과 의사가 원인을 바로 짐작해요. 수액을 시작하겠다거나 눕히고 수액을 빨리 넣겠다고 하면 마취과가 정할 처치를 간호사가 먼저 정하는 말이 돼요.
    example: His pressure dropped right after we repositioned.
    exKo: 자세를 바꾼 직후에 혈압이 떨어졌어요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-blood
    - w-pressure
    - w-drop
    - w-reposition
    - w-level
    cue: '마취과 의사와: 자세를 바꾼 직후 혈압이 떨어진 것을 가장 먼저 짧게 알린다.'
    scale:
    - His pressure just dropped.
    - Pressure dropped after we repositioned.
    - 'Pressure dropped after the turn: level the table?'
    answerAt: 0
    why: 급한 순간에는 마취과 의사가 가장 먼저 필요한 정보를 짧고 분명하게 알려 줘요. 이 장면은 막 떨어진 사실을 먼저 알리는 상황이라 첫 문장이 맞고, 뒤의 문장은 원인과 요청을 더 얹어요. 수액이나 약은 마취과가 정해요.
    example: His pressure just dropped.
    exKo: 혈압이 방금 떨어졌어요.

### 뉘앙스 15·1 context — B와 같음
지금:
    kind: context
    words:
    - w-blood
    - w-pressure
    - w-drop
    - w-change
    word: blood pressure
    ko: 혈압
    scenes:
    - who: 위기 중 마취과 의사에게
      icon: me
      en: Doctor, blood pressure is the force against the vessel walls, and his has dropped.
      ok: false
      fix: His blood pressure dropped right after the position change.
    - who: 마취과 의사와
      icon: me
      en: His blood pressure dropped right after the position change.
      ok: true
    - who: 수술 기록
      icon: board
      en: Blood pressure dropped after position change; anesthesia notified, table leveled.
      ok: true
    why: 위기 순간에 마취과 의사에게는 혈압이 무엇인지 설명할 필요가 없어요. 필요한 사실만 짧게 말해야 해요. 설명이 길면 가장 중요한 정보가 늦게 전해져요.

### 뉘앙스 15·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-grab
    - w-fluid
    - w-drop
    who: 마취과 의사와 · 체위 변경 직후
    icon: me
    before:
    - ''
    - I'll start a fluid bolus now, don't worry about it.
    - ''
    options:
    - His pressure dropped, but it'll probably come back.
    - I'll start a fluid bolus now, don't worry about it.
    - His pressure dropped right after the turn. What do you need from me?
    answer: His pressure dropped right after the turn. What do you need from me?
    notes:
      His pressure dropped, but it'll probably come back.: 곧 오를 것이라고 안심시킨다. 마취과가 바로 대응해야 할 일을 늦춘다.
      I'll start a fluid bolus now, don't worry about it.: 수액 처치를 마취과와 상의 없이 시작하겠다고 한다. 혈압 처치는 마취과의 몫이다.
      His pressure dropped right after the turn. What do you need from me?: 사실을 알리고 무엇을 도울지 묻는다. 수액이나 약 같은 처치는 마취과가 정한다.
    why: 체위를 바꾼 뒤 혈압이 떨어지면 먼저 사실을 알리고 도울 일을 물어요. 수액이나 승압제 같은 처치는 마취과가 결정해요.
    ko: 자세를 바꾸자마자 혈압이 떨어졌어요. 제가 뭘 도울까요?
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-grab
    - w-fluid
    - w-anesthesia
    - w-drop
    who: 마취과 의사와 · 체위 변경 직후
    icon: me
    before:
    - ''
    - I'll start a fluid bolus now, don't worry about it.
    - ''
    options:
    - His pressure dropped, but it'll probably come back.
    - I'll start a fluid bolus now, don't worry about it.
    - His pressure dropped right after the turn. What do you need from me?
    answer: His pressure dropped right after the turn. What do you need from me?
    notes:
      His pressure dropped, but it'll probably come back.: 곧 오를 것이라고 안심시킨다. 마취과가 바로 대응해야 할 일을 늦춘다.
      I'll start a fluid bolus now, don't worry about it.: 수액 처치를 마취과와 상의 없이 시작하겠다고 한다. 혈압 처치는 마취과의 몫이다.
      His pressure dropped right after the turn. What do you need from me?: 사실을 알리고 무엇을 도울지 묻는다. 수액이나 약 같은 처치는 마취과가 정한다.
    why: 체위를 바꾼 뒤 혈압이 떨어지면 먼저 사실을 알리고 도울 일을 물어요. 수액이나 승압제 같은 처치는 마취과가 결정해요.
    ko: 자세를 바꾸자마자 혈압이 떨어졌어요. 제가 뭘 도울까요?

### order 15 — B와 다름
지금:
  ko 체위 변경 뒤 혈압 하락 4문장 순서 · why 먼저 혈압이 떨어졌다고 알리고, 곧바로 테이블을 맞추며 더 필요한 걸 묻고, 요청받은 수액을 가져온 뒤, 수액이 들어가는 동안 재확인하며 변화를 알려요.
  - His pressure just dropped hard after we repositioned. | 자세를 바꾸자마자 혈압이 확 떨어졌어요 | 알림
  - Let's level the table right away — tell me what else you need. | 바로 테이블을 수평으로 맞춰요 — 더 필요한 걸 말씀해 주세요 | 조치
  - I'll bring whatever fluids you ask for. | 요청하시는 수액은 제가 가져올게요 | 준비
  - While those go in, we'll recheck his pressure and tell you about any change. | 수액이 들어가는 동안 혈압을 재확인하고 변화가 있으면 알려 드릴게요 | 재확인
검토 B가 본 옛 order:
  ko 체위 변경 뒤 혈압 하락 4문장 순서 · why 먼저 혈압이 떨어졌다고 알리고, 곧바로 테이블을 맞추며 더 필요한 걸 묻고, 요청받은 수액을 가져온 뒤, 수액이 들어가는 동안 재확인하며 변화를 알려요.
  - His pressure just dropped hard after we repositioned. | 자세를 바꾸자마자 혈압이 확 떨어졌어요 | 알림
  - Let's level the table right away — tell me what else you need. | 바로 테이블을 수평으로 맞출게요 — 더 필요한 걸 말씀해 주세요 | 조치
  - I'll bring whatever fluids you ask for. | 요청하시는 수액은 제가 가져올게요 | 준비
  - While those go in, we'll recheck his pressure and tell you about any change. | 수액이 들어가는 동안 혈압을 재확인하고 변화가 있으면 알려 드릴게요 | 재확인

## 16. 쇄석위 구획증후군 위험 — seed 바뀜, 전부 실음
- persona: Dr. Omar Haddad (외과 의사) · mood neutral · 수술에 몰두함 · 수술에 집중한다 · role colleague
- tagline: We've still got a couple of hours to go on this one.
- brief: 장시간 쇄석위 환자의 구획증후군 위험을 감시하고 보고하세요.
- goals: ['장시간 거상에 따른 구획증후군 위험을 감시한다', '다리를 낮출지 집도의와 정하고 팀에 알린다']
- keyPhrases: ['His legs have been elevated for a long time now.', "Let's check the calves for tightness and swelling.", "I'm concerned about compartment syndrome — can we lower the legs?"]
- 바뀐 seed 필드: persona.personality, persona.speakingStyle, tagline, goals, keyPhrases
  - 옛 persona: 외과 의사 · neutral · 위험 인지가 빠름 · 우려를 분명히 말한다
  - 옛 tagline: His legs have been up in stirrups for hours — I'm worried about compartment syndrome.
  - 옛 goals: ['장시간 거상에 따른 구획증후군 위험을 감시한다', '다리를 낮추고 팀에 보고한다']
  - 옛 keyPhrases: ['His legs have been elevated for a long time now.', "Let's check the calves for tightness and swelling.", "I'm concerned about compartment syndrome — let's lower the legs."]

### 16.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: His legs have been elevated for a long time now.
  ko: 다리를 오랫동안 거상해 두었어요.
  chunks: His legs / have been elevated / for a long time / now / .
  goal: 1 · tag: 상태 보고 · icon: monitor
  why: have been elevated처럼 현재완료는 지금까지 이어진 상태를 말해요. for a long time now가 위험 요인인 시간을 보고해요.
  distractorsKo: ['다리를 오랫동안 등자에 묶어 두었어요.', '등자에 올린 다리는 혈류가 줄어요.']
  blank: elevated ← ['padded', 'wrapped', 'elevated', 'strapped']
  decoy: at the stirrups
    decoy@0: at the stirrups have been elevated for a long time now.
    decoy@1: His legs at the stirrups for a long time now.
    decoy@2: His legs have been elevated at the stirrups now.
    decoy@3: His legs have been elevated for a long time at the stirrups.

### 16.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's check the calves for tightness and swelling.
  ko: 종아리가 뻣뻣하거나 부어 있지 않은지 확인할게요.
  chunks: Let's check / the calves / for tightness and swelling / .
  goal: 1 · tag: 종아리 확인 · icon: magnify
  why: for tightness and swelling이 확인할 두 징후를 and로 묶어요. check ... for ~는 ~이 있는지 살핀다는 꼴이에요.
  distractorsKo: ['종아리가 뻣뻣하거나 부었으면 말씀드릴게요.', '뻣뻣하고 부은 종아리는 압력이 높다는 신호로 봐요.']
  blank: tightness ← ['dryness', 'itching', 'tightness', 'odor']
  decoy: and the chart
    decoy@0: and the chart the calves for tightness and swelling.
    decoy@1: Let's check and the chart for tightness and swelling.
    decoy@2: Let's check the calves and the chart.

### 16.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo, blank
지금:
  en: I'm concerned about compartment syndrome — can we lower the legs?
  ko: 구획증후군이 걱정돼요 — 다리를 낮춰도 될까요?
  chunks: I'm concerned / about compartment syndrome / — can we lower / the legs / ?
  goal: 2 · tag: 우려 알리고 묻기 · icon: siren
  why: I'm concerned about으로 걱정을 먼저 밝히고, can we lower the legs?로 다리를 낮춰도 되는지 물어요. 수술 중에 다리를 내릴지는 집도의와 함께 정해요.
  distractorsKo: ['구획증후군이 걱정돼요 — 다리를 언제 낮출까요?', '구획증후군은 근육 압력이 높아져 생겨요.']
  blank: concerned ← ['relieved', 'pleased', 'concerned', 'excited']
  decoy: about a pressure sore
    decoy@0: about a pressure sore about compartment syndrome — can we lower the legs?
    decoy@1: I'm concerned about a pressure sore — can we lower the legs?
    decoy@2: I'm concerned about compartment syndrome about a pressure sore the legs?
    decoy@3: I'm concerned about compartment syndrome — can we lower about a pressure sore?
검토 B가 본 옛 값:
  en: I'm concerned about compartment syndrome — let's lower the legs.
  ko: 구획증후군이 걱정돼요 — 다리를 낮출게요.
  chunks: I'm concerned / about compartment syndrome / — let's lower / the legs / .
  goal: 2 · tag: 위험 알림 · icon: siren
  why: I'm concerned about으로 걱정을 먼저 밝혀 상대가 상황을 알게 해요. 다리를 실제로 내릴지는 집도의와 마취팀이 함께 정하는 일이라 이 문장은 말투로만 익혀요.
  distractorsKo: ['구획증후군이 걱정돼요 — 낮췄으면 종아리를 볼게요.', '구획증후군은 근육 압력이 높아져 생겨요.']
  blank: lower ← ['mark', 'slide', 'lower', 'shave']
  decoy: about a pressure sore

### 16.3 — B와 다른 필드: 없음
지금:
  en: His legs have been up in stirrups for hours — I'm worried about compartment syndrome.
  ko: 몇 시간째 다리가 등자에 올려져 있어서 구획증후군이 걱정돼요.
  chunks: His legs have been up / in stirrups for hours / — I'm worried / about compartment syndrome / .
  goal: 1 · tag: 위험 보고 · icon: siren
  why: I'm worried about으로 걱정을 밝혀요. for hours가 오래 지속된 시간을 위험 요인으로 짚어요.
  distractorsKo: ['몇 시간째 다리가 등자에 올려져 있어서 종아리가 부은 것 같아요.', '다리를 장시간 올려 두면 종아리 근육에 하중이 쌓여요.']
  blank: stirrups ← ['stirrups', 'cuffs', 'pillows', 'sheets']
  decoy: on the drape
    decoy@0: on the drape in stirrups for hours — I'm worried about compartment syndrome.
    decoy@1: His legs have been up on the drape — I'm worried about compartment syndrome.
    decoy@2: His legs have been up in stirrups for hours on the drape about compartment syndrome.
    decoy@3: His legs have been up in stirrups for hours — I'm worried on the drape.

### 16.4 — B와 다른 필드: chunks
지금:
  en: Let's watch for any swelling before it gets worse.
  ko: 더 심해지기 전에 부종이 있는지 살펴볼게요.
  chunks: Let's watch / for any swelling / before / it gets worse / .
  goal: 1 · tag: 부종 관찰 · icon: magnify
  why: before it gets worse가 악화되기 전이라는 기한을 말해요. watch for는 눈을 떼지 않고 지켜본다는 뜻이에요.
  distractorsKo: ['더 심해지기 전에 부종이 보이면 곧장 알려 드릴게요.', '부종은 종아리가 굵어지는 모습으로 보여요.']
  blank: swelling ← ['bleeding', 'drainage', 'swelling', 'tremor']
  decoy: before the next check
    decoy@0: before the next check for any swelling before it gets worse.
    decoy@1: Let's watch before the next check before it gets worse.
    decoy@2: Let's watch for any swelling before the next check it gets worse.
    decoy@3: Let's watch for any swelling before before the next check.
검토 B가 본 옛 값:
  en: Let's watch for any swelling before it gets worse.
  ko: 더 심해지기 전에 부종이 있는지 살펴볼게요.
  chunks: Let's watch / for any swelling / before it / gets worse / .
  goal: 1 · tag: 부종 관찰 · icon: magnify
  why: before it gets worse가 악화되기 전이라는 기한을 말해요. watch for는 눈을 떼지 않고 지켜본다는 뜻이에요.
  distractorsKo: ['더 심해지기 전에 부종이 보이면 곧장 알려 드릴게요.', '부종은 종아리가 굵어지는 모습으로 보여요.']
  blank: swelling ← ['bleeding', 'drainage', 'swelling', 'tremor']
  decoy: before the next check

### 16.5 — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo
지금:
  en: Once you give the okay, we'll lower his legs together.
  ko: 선생님이 괜찮다고 하시면 다리를 같이 낮출게요.
  chunks: Once you give the okay, / we'll lower / his legs / together / .
  goal: 2 · tag: 하강 약속 · icon: siren
  why: Once you give the okay,로 상대의 허락을 먼저 두고, 낮추는 일은 we'll로 함께 한다고 말해요. 수술 중 다리를 내리는 일은 집도의와 함께 정해요.
  distractorsKo: ['장시간 올려 둔 다리는 근육이 부어올라요.', '구획증후군은 다리 근육과 혈관에 손상을 줘요.']
  blank: lower ← ['lower', 'shave', 'mark', 'scrub']
  decoy: and move the bed
    decoy@0: and move the bed we'll lower his legs together.
    decoy@1: Once you give the okay, and move the bed his legs together.
    decoy@2: Once you give the okay, we'll lower and move the bed together.
    decoy@3: Once you give the okay, we'll lower his legs and move the bed.
검토 B가 본 옛 값:
  en: I'll lower his legs and let the team know now.
  ko: 지금 다리를 낮추고 팀에 알릴게요.
  chunks: I'll lower / his legs / and let the team know / now / .
  goal: 2 · tag: 하강·보고 · icon: siren
  why: and로 낮추기와 알리기를 한 문장에 묶어요. let the team know는 알려 준다는 뜻의 구어예요. 다리를 낮출지는 집도의와 마취팀이 함께 정하는 일이라 이 문장은 말투 연습으로만 봐요.
  distractorsKo: ['낮추고 알렸으면 종아리를 볼게요.', '구획증후군은 빨리 알려야 해요.']
  blank: lower ← ['lower', 'shave', 'mark', 'scrub']
  decoy: and move the bed

### 뉘앙스 16·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-leg
    - w-elevate
    - w-concern
    - w-compartment
    - w-syndrome
    cue: '외과 의사와: 다리를 오래 거상한 것이 마음에 걸려, 걱정을 분명히 꺼낸다.'
    scale:
    - His legs have been up a while.
    - His legs have been up a while. Any concern?
    - I'm concerned about compartment syndrome.
    answerAt: 2
    why: 걱정이 있을 때는 돌려 말하지 않고 무엇이 걱정인지를 이름으로 말해야 의사가 판단할 수 있어요. 마지막 문장이 가장 분명하게 위험을 짚어요. 다리를 낮출지는 집도의와 함께 정해요.
    example: I'm concerned about compartment syndrome from his leg position.
    exKo: 다리 자세 때문에 구획증후군이 걱정돼요.

### 뉘앙스 16·1 context — B와 같음
지금:
    kind: context
    words:
    - w-compartment
    - w-syndrome
    - w-concern
    word: compartment syndrome
    ko: 구획증후군
    scenes:
    - who: 외과 의사와
      icon: me
      en: I'm concerned about compartment syndrome. Can we lower his legs?
      ok: true
    - who: 위기 중 외과 의사에게
      icon: me
      en: Doctor, compartment syndrome means pressure builds inside a muscle compartment, and I think that's happening.
      ok: false
      fix: I'm concerned about compartment syndrome. Can we lower his legs?
    - who: 수술 기록
      icon: board
      en: Calves checked; concern for compartment syndrome raised with surgeon.
      ok: true
    why: 외과 의사에게 compartment syndrome을 길게 설명하면 시간만 쓰고 요청이 흐려져요. 우려하는 것과 원하는 조치를 짧게 함께 말하는 것이 맞아요. 진단은 의사가 해요.

### 뉘앙스 16·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-lower
    - w-leg
    - w-worry
    - w-concern
    who: 외과 의사와 · 쇄석위 오래 유지
    icon: me
    before:
    - ''
    - I'm lowering his legs now, I'll tell you after.
    - ''
    options:
    - His legs have been up a long time. Can we lower them?
    - I'm lowering his legs now, I'll tell you after.
    - His legs have been up a while, but he's probably fine.
    answer: His legs have been up a long time. Can we lower them?
    notes:
      His legs have been up a long time. Can we lower them?: 걱정을 사실로 알리고 낮출 수 있는지 묻는다. 수술 중 다리를 낮추는 일은 집도의와 함께 정한다.
      I'm lowering his legs now, I'll tell you after.: 집도의 허락 없이 다리를 내리겠다고 한다. 수술 중 체위 변경은 집도의·마취과와 정한다.
      His legs have been up a while, but he's probably fine.: 괜찮을 것이라고 넘긴다. 구획증후군은 조기에 말해야 하는 위험이다.
    why: 다리를 오래 들어 둔 것이 걱정되면 사실과 걱정을 집도의에게 알리고 어떻게 할지 함께 정해요. 간호사가 먼저 낮추겠다고 하는 말은 맞지 않아요.
    ko: 다리를 오랫동안 올려 두었어요. 낮춰도 될까요?

### order 16 — B와 같음
지금:
  ko 쇄석위 구획증후군 위험 4문장 순서 · why 위험을 먼저 알리고, 팀에게 바로 알리며 판단을 청하고, 종아리를 확인하고, 본 것과 한 일을 기록해요.
  - His legs have been up in stirrups for hours — I'm worried about compartment syndrome. | 몇 시간째 다리가 등자에 올려져 있어서 구획증후군이 걱정돼요 | 알림
  - I'm letting the team know now, so please tell us what you want done. | 지금 팀에 알리는 중이에요, 어떻게 할지 말씀해 주세요 | 보고
  - Let's check the calves for tightness and swelling while we wait for your call. | 결정을 기다리는 동안 종아리가 뻣뻣하거나 부었는지 확인해요 | 확인
  - I'll document what we found and what was done. | 확인한 것과 조치한 것을 기록할게요 | 기록

## 17. 복와위 기도 이탈 — seed 바뀜, 전부 실음
- persona: Dr. Rebecca Lin (마취과 의사) · mood panic · 다급하지만 집중함 · 짧고 급하게 지시한다 · role colleague
- tagline: Something's off — can you get down and look at his face for me?
- brief: 복와위에서 기도가 이탈한 환자에게 응급 대응하세요.
- goals: ['복와위 기도 이탈을 즉시 인지한다', '응급 인력을 소집하고 필요 시 앙와위 전환을 준비한다']
- keyPhrases: ['The airway looks displaced and his sats are falling.', 'I need everyone to help stabilize the head.', 'Should we get ready to turn him supine if we lose the airway?']
- 바뀐 seed 필드: tagline, keyPhrases
  - 옛 persona: 마취과 의사 · panic · 다급하지만 집중함 · 짧고 급하게 지시한다
  - 옛 tagline: The tube shifted while he's prone — his sats are dropping, I need help now.
  - 옛 keyPhrases: ['The airway looks displaced and his sats are falling.', 'I need everyone to help stabilize the head.', 'Be ready to turn him supine if we lose the airway.']

### 17.0 (keyPhrase) — B와 다른 필드: chunks
지금:
  en: The airway looks displaced and his sats are falling.
  ko: 기도가 빠진 것 같고 산소포화도가 떨어지고 있어요.
  chunks: The airway / looks displaced / and his sats / are falling / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: looks displaced는 빠진 것처럼 보인다는 뜻으로 확정이 아니라 관찰을 말해요. and his sats are falling이 진행 중인 하락을 이어서 알려요.
  distractorsKo: ['기도가 완전히 빠졌고 산소포화도가 계속 떨어지고 있어요.', '복와위에서는 튜브 위치가 바뀌는 일이 있어요.']
  blank: displaced ← ['labeled', 'cleaned', 'padded', 'displaced']
  decoy: and his lines
    decoy@0: and his lines looks displaced and his sats are falling.
    decoy@1: The airway and his lines and his sats are falling.
    decoy@2: The airway looks displaced and his lines are falling.
    decoy@3: The airway looks displaced and his sats and his lines.
검토 B가 본 옛 값:
  en: The airway looks displaced and his sats are falling.
  ko: 기도가 빠진 것 같고 산소포화도가 떨어지고 있어요.
  chunks: The airway looks / displaced / and his sats / are falling / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: looks displaced는 빠진 것처럼 보인다는 뜻으로 확정이 아니라 관찰을 말해요. and his sats are falling이 진행 중인 하락을 이어서 알려요.
  distractorsKo: ['기도가 완전히 빠졌고 산소포화도가 계속 떨어지고 있어요.', '복와위에서는 튜브 위치가 바뀌는 일이 있어요.']
  blank: displaced ← ['labeled', 'cleaned', 'padded', 'displaced']
  decoy: and his lines

### 17.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: I need everyone to help stabilize the head.
  ko: 머리를 고정하도록 다들 도와주세요.
  chunks: I need everyone / to help / stabilize the head / .
  goal: 2 · tag: 도움 요청 · icon: siren
  why: I need everyone to ...로 필요한 것을 분명히 말해 모두가 같은 일을 하게 해요. help stabilize the head가 구체적인 도움 내용이에요.
  distractorsKo: ['머리를 고정하고 나면 다들 그대로 계세요.', '머리를 받치는 손이 따로 필요해요.']
  blank: stabilize ← ['stabilize', 'measure', 'clean', 'wrap']
  decoy: the frame steady
    decoy@0: the frame steady to help stabilize the head.
    decoy@1: I need everyone the frame steady stabilize the head.
    decoy@2: I need everyone to help the frame steady.

### 17.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Should we get ready to turn him supine if we lose the airway?
  ko: 기도를 잃으면 앙와위로 돌릴 준비를 할까요?
  chunks: Should we get ready / to turn him supine / if we lose / the airway / ?
  goal: 2 · tag: 대비 묻기 · icon: siren
  why: Should we get ready…?로 준비를 해 둘지 물어 결정은 상대에게 남겨요. if we lose the airway가 그 조건이에요. 앙와위로 돌릴지는 마취과 의사가 정해요.
  distractorsKo: ['기도를 잃으면 앙와위로 돌릴 준비는 누가 할까요?', '복와위에서는 기도에 손이 닿기 어려워요.']
  blank: lose ← ['lose', 'clear', 'suction', 'open']
  decoy: the monitor
    decoy@0: the monitor to turn him supine if we lose the airway?
    decoy@1: Should we get ready the monitor if we lose the airway?
    decoy@2: Should we get ready to turn him supine the monitor the airway?
    decoy@3: Should we get ready to turn him supine if we lose the monitor?
검토 B가 본 옛 값:
  en: Be ready to turn him supine if we lose the airway.
  ko: 기도를 놓치면 바로 앙와위로 돌릴 준비를 하세요.
  chunks: Be ready / to turn him supine / if we lose / the airway / .
  goal: 2 · tag: 대비 준비 · icon: siren
  why: Be ready to는 곧 움직일 수 있게 준비해 두라는 뜻이에요. if we lose the airway가 그 조건이에요. 앙와위로 돌릴지는 마취 쪽이 정하는 일이라 이 문장은 준비의 말투로만 익혀요.
  distractorsKo: ['앙와위로 돌린 뒤에는 기도를 다시 확인하세요.', '기도를 놓치면 산소포화도가 빠르게 떨어져요.']
  blank: airway ← ['airway', 'chart', 'pen', 'badge']
  decoy: if we lose the monitor

### 17.3 — B와 다른 필드: 없음
지금:
  en: The tube shifted while he's prone — his sats are dropping, I need help now.
  ko: 복와위 중에 튜브가 밀렸어요 — 산소포화도가 떨어지고 있어서 지금 도움이 필요해요.
  chunks: The tube shifted / while he's prone / — his sats are dropping, / I need help now / .
  goal: 1 · tag: 도움 요청 · icon: siren
  why: while he's prone이 복와위인 동안이라는 상황을 짚어요. 대시 뒤에 지금의 위험을 이어 말하고 I need help now로 바로 도움을 청해요.
  distractorsKo: ['복와위 중에 튜브가 빠졌어요 — 산소포화도가 떨어지고 있어서 지금 도움이 필요해요.', '복와위 중에 튜브가 또 밀렸어요 — 산소포화도가 떨어지고 있어서 지금 도움이 필요해요.']
  blank: shifted ← ['leaked', 'dried', 'shifted', 'expired']
  decoy: while he's asleep
    decoy@0: while he's asleep while he's prone — his sats are dropping, I need help now.
    decoy@1: The tube shifted while he's asleep — his sats are dropping, I need help now.
    decoy@2: The tube shifted while he's prone while he's asleep I need help now.
    decoy@3: The tube shifted while he's prone — his sats are dropping, while he's asleep.

### 17.4 — B와 다른 필드: 없음
지금:
  en: Let's stabilize his head and check the airway right now.
  ko: 지금 바로 머리를 고정하고 기도를 확인할게요.
  chunks: Let's stabilize / his head / and check / the airway right now / .
  goal: 1 · tag: 즉시 조치 · icon: siren
  why: right now가 지금 당장이라는 긴급함을 더해요. 기도 처치는 마취 쪽 몫이라 간호사는 머리를 고정하고 살피는 일을 돕는 꼴로 익혀요.
  distractorsKo: ['기도를 확인하려면 머리가 흔들리지 않아야 해요.', '머리를 고정하면 튜브도 함께 안정돼요.']
  blank: check ← ['trace', 'wash', 'check', 'weigh']
  decoy: and check the strap
    decoy@0: and check the strap his head and check the airway right now.
    decoy@1: Let's stabilize and check the strap and check the airway right now.
    decoy@2: Let's stabilize his head and check the strap the airway right now.
    decoy@3: Let's stabilize his head and check and check the strap.

### 17.5 — B와 다른 필드: en, ko, chunks, tag, why, distractorsKo
지금:
  en: If we lose the airway, we'll turn him supine on your call.
  ko: 기도를 잃으면 선생님 지시에 맞춰 앙와위로 돌릴게요.
  chunks: If we lose / the airway, / we'll turn him supine / on your call / .
  goal: 2 · tag: 대비 전환 · icon: siren
  why: If we lose the airway가 조건을 앞에 두고, on your call이 상대의 지시에 맞춰 움직이겠다는 약속을 말해요. 앙와위로 돌릴지는 마취과 의사가 정해요.
  distractorsKo: ['기도를 잃으면 산소포화도가 바로 떨어져요.', '복와위에서 앙와위로 돌리려면 여러 사람이 필요해요.']
  blank: airway ← ['circuit', 'strap', 'frame', 'airway']
  decoy: if we lose the signal,
    decoy@0: if we lose the signal, the airway, we'll turn him supine on your call.
    decoy@1: If we lose if we lose the signal, we'll turn him supine on your call.
    decoy@2: If we lose the airway, if we lose the signal, on your call.
    decoy@3: If we lose the airway, we'll turn him supine if we lose the signal,.
검토 B가 본 옛 값:
  en: If we lose the airway, we'll turn him supine immediately.
  ko: 기도를 놓치면 바로 앙와위로 돌릴게요.
  chunks: If we lose / the airway, / we'll turn him / supine immediately / .
  goal: 2 · tag: 즉시 전환 · icon: siren
  why: If we lose the airway가 조건을 앞에 두고 we'll turn him supine immediately가 곧바로 할 행동을 말해요. 앙와위 전환은 마취팀·집도의와 함께 정하는 일이라 문장의 짜임만 익혀요.
  distractorsKo: ['앙와위로 돌렸으면 라인을 정리할게요.', '기도를 놓치면 산소가 바로 떨어져요.']
  blank: airway ← ['circuit', 'strap', 'frame', 'airway']
  decoy: if we lose the signal,

### 뉘앙스 17·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-airway
    - w-displace
    - w-sat
    - w-fall
    cue: '마취과 의사와: 복와위 중 산소포화도가 떨어지는 것을 보고, 기도가 밀린 것 같다고 급하게 알린다.'
    scale:
    - Something's wrong with the airway.
    - The tube looks shifted and sats are falling.
    - Tube shifted, sats falling — I'll re-tape the tube.
    answerAt: 1
    why: 산소포화도가 떨어지는 위기에서는 본 것을 짧게 사실로 알려야 마취과가 바로 대응해요. 가운데 문장이 본 것을 정확히 전해요. 막연히 이상하다고만 하면 어디를 볼지 모르고, 튜브를 직접 다시 고정하겠다고 하면 마취과의 기도 처치를 간호사가 맡는 말이 돼요.
    example: The tube looks shifted and sats are falling.
    exKo: 튜브가 밀린 것 같고 산소포화도가 떨어지고 있어요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-airway
    - w-displace
    - w-sat
    - w-fall
    cue: '마취과 의사와: 복와위 중 산소포화도가 떨어지는 것을 보고, 기도가 밀린 것 같다고 급하게 알린다.'
    scale:
    - Something's wrong with the airway.
    - The tube looks shifted and sats are falling.
    - Tube shifted, sats falling. I'm calling for help.
    answerAt: 1
    why: 산소포화도가 떨어지는 위기에서는 본 것을 짧게 사실로 알려야 마취과가 바로 대응해요. 가운데 문장이 본 것(튜브가 밀림, 수치가 떨어짐)을 정확히 전하고, 첫 문장은 막연하며 마지막은 도움 요청까지 한꺼번에 얹어요.
    example: The tube looks shifted and sats are falling.
    exKo: 튜브가 밀린 것 같고 산소포화도가 떨어지고 있어요.

### 뉘앙스 17·1 context — B와 같음
지금:
    kind: context
    words:
    - w-sat
    - w-fall
    - w-airway
    word: sats
    ko: 산소포화도
    scenes:
    - who: 마취과 의사와
      icon: me
      en: His sats are falling and the tube looks shifted.
      ok: true
    - who: 수술 기록
      icon: board
      en: Sats fell after the tube shifted; anesthesia managing the airway.
      ok: true
    - who: 위기 중 마취과 의사에게
      icon: me
      en: Doctor, sats means oxygen saturation, and his sats are falling.
      ok: false
      fix: His sats are falling and the tube looks shifted.
    why: sats는 팀끼리 산소포화도를 부르는 말이라 마취과 의사에게 풀어 줄 필요가 없어요. 위기에서는 필요한 사실만 짧게 말해야 해요. 기도 처치는 마취과가 해요.

### 뉘앙스 17·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-tube
    - w-displace
    - w-sat
    - w-lose
    who: 마취과 의사와 · 복와위 중 산소포화도 저하
    icon: me
    before:
    - ''
    - I'll pull the tube and reseat it myself.
    - ''
    options:
    - Sats are low, so let's finish this step first.
    - The tube looks shifted and sats are falling. What do you need?
    - I'll pull the tube and reseat it myself.
    answer: The tube looks shifted and sats are falling. What do you need?
    notes:
      Sats are low, so let's finish this step first.: 하던 일을 끝낸 뒤로 미룬다. 위기에서는 즉시 알려야 한다.
      The tube looks shifted and sats are falling. What do you need?: 본 것을 사실대로 알리고 무엇이 필요한지 묻는다. 튜브 처치는 마취과가 한다.
      I'll pull the tube and reseat it myself.: 간호사가 기관 튜브를 직접 다루겠다고 한다. 기도 처치는 마취과의 몫이다.
    why: 복와위에서 튜브가 밀리고 산소포화도가 떨어지면 마취과에 바로 알리고 도울 일을 물어요. 기도 처치와 앙와위로 돌릴지는 마취과가 결정해요.
    ko: 튜브가 밀린 것 같고 산소포화도가 떨어지고 있어요. 뭐가 필요하세요?

### order 17 — B와 같음
지금:
  ko 복와위 기도 이탈 4문장 순서 · why 튜브가 밀렸다고 알리며 도움을 청하고, 머리 고정을 도와 달라고 하고, 기도 평가를 청한 뒤, 앙와위 전환은 마취 쪽 판단에 맞춰 준비해요.
  - The tube shifted while he's prone — his sats are dropping, I need help now. | 복와위 중에 튜브가 밀렸어요 — 산소포화도가 떨어져서 지금 도움이 필요해요 | 알림
  - Everyone, help stabilize the head. | 다들 머리 고정을 도와주세요 | 도움
  - Please look at the airway — we're holding his head steady. | 기도를 봐 주세요 — 머리는 저희가 잡고 있어요 | 평가
  - Tell us if you want him turned supine, and we'll be ready. | 앙와위로 돌리길 원하시면 말씀하세요, 준비할게요 | 대비

## 18. 이동 중 낙상 위험 — seed 바뀜, 전부 실음
- persona: Steve Farrell (이송 담당) · mood neutral · 순발력 있음 · 서두르는 편이다 · role colleague
- tagline: I've got the foot end — ready to slide him over?
- brief: 이동 중 낙상 위험을 방지하세요.
- goals: ['이동 중 낙상 위험을 즉시 차단한다', '전원 준비 후에만 이동을 시작한다']
- keyPhrases: ["Watch that side — he's sliding toward the edge.", "Don't move until we all have a firm hold.", 'Lock the bed and the table before we transfer.']
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 이송 담당 · neutral · 순발력 있음 · 급히 외친다
  - 옛 tagline: He's sedated and sliding toward the edge — grab that side before he falls.

### 18.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Watch that side — he's sliding toward the edge.
  ko: 그쪽을 보세요 — 가장자리로 미끄러지고 있어요.
  chunks: Watch that side / — / he's sliding / toward the edge / .
  goal: 1 · tag: 위험 경고 · icon: siren
  why: Watch that side처럼 짧은 명령으로 주의를 돌려요. he's sliding은 지금 진행 중인 위험을 진행형으로 알려요.
  distractorsKo: ['그쪽을 보세요 — 가장자리로 이미 반쯤 미끄러졌어요.', '진정된 환자는 스스로 몸을 잡지 못해요.']
  blank: sliding ← ['sitting', 'sliding', 'waking', 'turning']
  decoy: toward the wall
    decoy@0: toward the wall — he's sliding toward the edge.
    decoy@1: Watch that side toward the wall he's sliding toward the edge.
    decoy@2: Watch that side — toward the wall toward the edge.
    decoy@3: Watch that side — he's sliding toward the wall.

### 18.1 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Don't move until we all have a firm hold.
  ko: 다들 확실히 붙잡을 때까지 움직이지 마세요.
  chunks: Don't move / until / we all have / a firm hold / .
  goal: 2 · tag: 이동 금지 · icon: siren
  why: Don't move until로 조건이 채워질 때까지 움직이지 말라고 막아요. firm hold는 흔들림 없이 단단한 잡기를 뜻해요.
  distractorsKo: ['다들 확실히 붙잡고 나서 손을 들어 주세요.', '다 같이 붙잡으면 무게가 나뉘어 들려요.']
  blank: move ← ['talk', 'leave', 'move', 'sign']
  decoy: the lights on
    decoy@0: the lights on until we all have a firm hold.
    decoy@1: Don't move the lights on we all have a firm hold.
    decoy@2: Don't move until the lights on a firm hold.
    decoy@3: Don't move until we all have the lights on.
검토 B가 본 옛 값:
  en: Don't move until we all have a firm hold.
  ko: 다들 확실히 붙잡을 때까지 움직이지 마세요.
  chunks: Don't move / until we all / have a firm / hold / .
  goal: 2 · tag: 이동 금지 · icon: siren
  why: Don't move until로 조건이 채워질 때까지 움직이지 말라고 막아요. firm hold는 흔들림 없이 단단한 잡기를 뜻해요.
  distractorsKo: ['다들 확실히 붙잡고 나서 손을 들어 주세요.', '다 같이 붙잡으면 무게가 나뉘어 들려요.']
  blank: move ← ['talk', 'leave', 'move', 'sign']
  decoy: until the lights are on

### 18.2 (keyPhrase) — B와 다른 필드: chunks, decoy
지금:
  en: Lock the bed and the table before we transfer.
  ko: 옮기기 전에 침대와 테이블을 잠그세요.
  chunks: Lock the bed / and the table / before / we transfer / .
  goal: 2 · tag: 잠금 확인 · icon: lock
  why: Lock ... before we transfer로 잠금이 이동보다 먼저라는 순서를 정해요. the bed and the table 둘 다 잠가야 한다는 점을 and로 묶어요.
  distractorsKo: ['침대와 테이블을 잠근 다음에 살짝 밀어 보세요.', '바퀴가 풀리면 침대가 저절로 밀려요.']
  blank: transfer ← ['scan', 'transfer', 'clean', 'count']
  decoy: we scrub in
    decoy@0: we scrub in and the table before we transfer.
    decoy@1: Lock the bed we scrub in before we transfer.
    decoy@2: Lock the bed and the table we scrub in we transfer.
    decoy@3: Lock the bed and the table before we scrub in.
검토 B가 본 옛 값:
  en: Lock the bed and the table before we transfer.
  ko: 옮기기 전에 침대와 테이블을 잠그세요.
  chunks: Lock the bed / and the table / before we / transfer / .
  goal: 2 · tag: 잠금 확인 · icon: lock
  why: Lock ... before we transfer로 잠금이 이동보다 먼저라는 순서를 정해요. the bed and the table 둘 다 잠가야 한다는 점을 and로 묶어요.
  distractorsKo: ['침대와 테이블을 잠근 다음에 살짝 밀어 보세요.', '바퀴가 풀리면 침대가 저절로 밀려요.']
  blank: transfer ← ['scan', 'transfer', 'clean', 'count']
  decoy: scrub in

### 18.3 — B와 다른 필드: 없음
지금:
  en: He's sedated and sliding toward the edge — grab that side before he falls.
  ko: 진정된 상태로 가장자리로 미끄러지고 있어요 — 떨어지기 전에 그쪽을 잡으세요.
  chunks: He's sedated / and sliding / toward the edge / — grab that side / before he falls / .
  goal: 1 · tag: 낙상 경고 · icon: siren
  why: He's sedated는 환자가 진정된 상태라는 이유를 알려요. grab that side before he falls는 떨어지기 전에 그쪽을 먼저 잡으라는 즉각적인 명령이에요.
  distractorsKo: ['진정된 환자는 균형을 잡는 반응이 거의 없어서 한번 미끄러지면 막기 어려워요.', '진정된 상태로 가장자리로 미끄러지고 있어요 — 그쪽을 잡았으면 다른 분을 부르세요.']
  blank: sedated ← ['sedated', 'coughing', 'shaking', 'bleeding']
  decoy: and waking
    decoy@0: and waking and sliding toward the edge — grab that side before he falls.
    decoy@1: He's sedated and waking toward the edge — grab that side before he falls.
    decoy@2: He's sedated and sliding and waking — grab that side before he falls.
    decoy@3: He's sedated and sliding toward the edge and waking before he falls.
    decoy@4: He's sedated and sliding toward the edge — grab that side and waking.

### 18.4 — B와 다른 필드: 없음
지금:
  en: Let's lock the wheels before anyone moves him.
  ko: 누구든 움직이기 전에 바퀴부터 잠글게요.
  chunks: Let's lock / the wheels / before anyone moves him / .
  goal: 2 · tag: 바퀴 잠금 · icon: lock
  why: before anyone moves him으로 누구도 먼저 움직이지 않게 시점을 정해요. lock the wheels는 바퀴를 잠가 침대가 굴러가지 않게 한다는 뜻이에요.
  distractorsKo: ['바퀴를 잠그고 나면 제가 구령을 셀게요.', '바퀴가 잠기면 침대는 움직이지 않아요.']
  blank: wheels ← ['doors', 'wheels', 'lights', 'drawers']
  decoy: with your foot
    decoy@0: with your foot the wheels before anyone moves him.
    decoy@1: Let's lock with your foot before anyone moves him.
    decoy@2: Let's lock the wheels with your foot.

### 18.5 — B와 다른 필드: chunks
지금:
  en: Everybody needs a firm hold before we transfer him.
  ko: 옮기기 전에 다들 확실히 붙잡아야 해요.
  chunks: Everybody needs / a firm hold / before / we transfer him / .
  goal: 2 · tag: 확실한 잡기 · icon: siren
  why: Everybody needs로 한 사람도 빠지면 안 된다는 점을 말해요. firm hold는 흔들림 없이 단단히 잡는다는 뜻이에요.
  distractorsKo: ['확실히 붙잡았으면 바퀴 잠금을 봐야 해요.', '다들 붙잡으면 몸이 덜 흔들려요.']
  blank: transfer ← ['greet', 'thank', 'page', 'transfer']
  decoy: before the break
    decoy@0: before the break a firm hold before we transfer him.
    decoy@1: Everybody needs before the break before we transfer him.
    decoy@2: Everybody needs a firm hold before the break we transfer him.
    decoy@3: Everybody needs a firm hold before before the break.
검토 B가 본 옛 값:
  en: Everybody needs a firm hold before we transfer him.
  ko: 옮기기 전에 다들 확실히 붙잡아야 해요.
  chunks: Everybody needs / a firm hold / before we / transfer him / .
  goal: 2 · tag: 확실한 잡기 · icon: siren
  why: Everybody needs로 한 사람도 빠지면 안 된다는 점을 말해요. firm hold는 흔들림 없이 단단히 잡는다는 뜻이에요.
  distractorsKo: ['확실히 붙잡았으면 바퀴 잠금을 봐야 해요.', '다들 붙잡으면 몸이 덜 흔들려요.']
  blank: transfer ← ['greet', 'thank', 'page', 'transfer']
  decoy: before the break

### 뉘앙스 18·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-slide
    - w-edge
    - w-grab
    - w-fall
    cue: '이송 담당과: 진정된 환자가 가장자리로 미끄러지는 것을 보고, 바로 그쪽을 붙잡으라고 알린다.'
    scale:
    - He's moving on the table.
    - He's sliding toward the edge.
    - Sliding to the edge. Grab that side now!
    answerAt: 2
    why: 떨어질 위험이 눈앞에 있을 때는 어디를 어떻게 하라는 말이 있어야 곁의 사람이 바로 움직여요. 마지막 문장이 위험과 행동을 모두 말해요. 앞 문장들은 상황만 말하고 무엇을 해야 하는지가 빠져요.
    example: He's sliding toward the edge. Grab that side now!
    exKo: 가장자리로 미끄러지고 있어요. 그쪽 지금 잡으세요!

### 뉘앙스 18·1 context — B와 같음
지금:
    kind: context
    words:
    - w-firm
    - w-hold
    - w-transfer
    word: firm hold
    ko: 확실한 붙잡기
    scenes:
    - who: 위기 중 이송 담당에게
      icon: me
      en: A firm hold means everyone grips the sheet securely and the bed stays locked, so please do that now.
      ok: false
      fix: Get a firm hold. He's sliding.
    - who: 이송 담당과
      icon: me
      en: Everybody needs a firm hold before we transfer him.
      ok: true
    - who: 수술 기록
      icon: board
      en: Bed and table locked; firm hold kept on patient during transfer.
      ok: true
    why: firm hold는 옮길 때 모두가 확실히 잡는다는 말이에요. 환자가 미끄러지는 순간에 길게 풀어 말하면 그 사이에 떨어질 수 있어서, 짧게 말해 바로 움직이게 해요.

### 뉘앙스 18·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-lock
    - w-transfer
    - w-firm
    - w-hold
    - w-fall
    who: 이송 담당과 · 환자 이동
    icon: me
    before:
    - ''
    - He'll be fine, so just slide him over.
    - ''
    options:
    - He'll be fine, so just slide him over.
    - Let's move him fast and lock up afterwards.
    - Lock the bed first, and everyone take a firm hold before we move.
    answer: Lock the bed first, and everyone take a firm hold before we move.
    notes:
      He'll be fine, so just slide him over.: 괜찮을 것이라고 넘기고 서둘러 민다. 떨어질 위험을 막는 준비가 없다.
      Let's move him fast and lock up afterwards.: 잠금을 나중으로 미룬다. 바퀴가 풀린 채 옮기면 침대가 밀려 환자가 떨어질 수 있다.
      Lock the bed first, and everyone take a firm hold before we move.: 바퀴를 잠그고 모두가 확실히 잡은 뒤 옮긴다. 떨어질 위험을 먼저 막는다.
    why: 옮기기 전에 바퀴를 잠그고 모두가 잡을 자세를 갖춰요. 이동 방법은 기관 정책을 따라요.
    ko: 먼저 침대를 잠그고 다들 확실히 잡은 뒤에 옮겨요

### order 18 — B와 같음
지금:
  ko 이동 중 낙상 위험 4문장 순서 · why 미끄러진다고 먼저 경고하고, 그래서 모두 단단히 붙잡고, 그 상태에서 잠금을 확인한 뒤, 구령에 맞춰서만 옮겨요.
  - Watch that side — he's sliding toward the edge. | 그쪽을 보세요 — 가장자리로 미끄러지고 있어요 | 경고
  - So everyone, get a firm hold on him now. | 그러니 다들 지금 단단히 붙잡으세요 | 잡기
  - With everyone holding, lock the bed and the table before we transfer. | 다 붙잡은 채로 옮기기 전에 침대와 테이블을 잠그세요 | 잠금
  - Once it's locked, move only on my count. | 잠겼으면 제 구령에 맞춰서만 움직이세요 | 이동

## 19. 급성 신경 압박 발견 — seed 바뀜, 전부 실음
- persona: Dr. Grace Kim (마취과 의사) · mood neutral · 세심하고 단호함 · 확인을 부탁한다 · role colleague
- tagline: Can you check his arms from your side? I can't see them under the drapes.
- brief: 급성 신경 압박을 발견해 즉시 완화하세요.
- goals: ['급성 신경 압박을 즉시 인지한다', '사지를 재정렬해 압박을 완화한다']
- keyPhrases: ['His arm has been compressed against the rail.', "Let's reposition it to neutral right away.", "We'll document this and watch for nerve signs."]
- 바뀐 seed 필드: persona.speakingStyle, tagline
  - 옛 persona: 마취과 의사 · neutral · 세심하고 단호함 · 즉시 조치를 지시한다
  - 옛 tagline: His arm slipped off the board and it's been compressed — let's reposition it now.

### 19.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: His arm has been compressed against the rail.
  ko: 팔이 난간에 눌려 있었어요.
  chunks: His arm / has been compressed / against the rail / .
  goal: 1 · tag: 상태 보고 · icon: siren
  why: has been compressed는 눌린 채 이어졌던 상태를 현재완료 수동태로 말해요. against the rail이 눌린 지점을 알려요.
  distractorsKo: ['팔이 난간에 눌려 있었고 저려요.', '난간은 팔을 받치지 않아요.']
  blank: compressed ← ['stretched', 'scanned', 'labeled', 'compressed']
  decoy: against the wall
    decoy@0: against the wall has been compressed against the rail.
    decoy@1: His arm against the wall against the rail.
    decoy@2: His arm has been compressed against the wall.

### 19.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Let's reposition it to neutral right away.
  ko: 바로 중립 자세로 다시 잡을게요.
  chunks: Let's reposition it / to neutral / right away / .
  goal: 2 · tag: 즉시 교정 · icon: redo
  why: Let's reposition it은 함께 자세를 다시 잡자는 제안이에요. right away가 지체 없이라는 뜻이고 to neutral이 목표 자세예요.
  distractorsKo: ['중립 자세로 잡고 나서 패드를 덧댈게요.', '압박이 길면 손상이 커져요.']
  blank: reposition ← ['reposition', 'rewrap', 'rewrite', 'repack']
  decoy: the chart
    decoy@0: the chart to neutral right away.
    decoy@1: Let's reposition it the chart right away.
    decoy@2: Let's reposition it to neutral the chart.

### 19.2 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: We'll document this and watch for nerve signs.
  ko: 이걸 기록하고 신경 징후를 살펴볼게요.
  chunks: We'll document this / and watch / for nerve signs / .
  goal: 2 · tag: 기록과 관찰 · icon: pencil
  why: document this와 watch for ... signs를 and로 이어 기록과 관찰 두 일을 말해요. nerve signs는 저림이나 힘 빠짐처럼 신경이 눌린 징후를 가리켜요.
  distractorsKo: ['신경이 눌리면 손가락 감각이 먼저 무뎌져요.', '시각을 적고 신경 징후를 살펴볼게요.']
  blank: document ← ['paste', 'copy', 'document', 'stamp']
  decoy: and update the board
    decoy@0: and update the board and watch for nerve signs.
    decoy@1: We'll document this and update the board for nerve signs.
    decoy@2: We'll document this and watch and update the board.

### 19.3 — B와 다른 필드: 없음
지금:
  en: His arm slipped off the board and it's been compressed — let's reposition it now.
  ko: 팔이 받침대에서 미끄러져 눌려 있었어요 — 지금 다시 자세를 잡을게요.
  chunks: His arm slipped / off the board / and it's been compressed / — let's reposition it now / .
  goal: 1 · tag: 발견 보고 · icon: siren
  why: slipped off the board는 받침대에서 미끄러져 내려갔다는 뜻이에요. it's been compressed로 눌린 상태가 이어졌음을 알리고 let's reposition it now로 곧바로 조치를 제안해요.
  distractorsKo: ['팔이 받침대에서 미끄러져 오래 눌려 있었어요 — 지금 다시 자세를 잡을게요.', '팔이 눌려 있던 시간이 길수록 신경이 받는 손상도 커져요.']
  blank: slipped ← ['slipped', 'dripped', 'ripped', 'jumped']
  decoy: off the bed
    decoy@0: off the bed off the board and it's been compressed — let's reposition it now.
    decoy@1: His arm slipped off the bed and it's been compressed — let's reposition it now.
    decoy@2: His arm slipped off the board off the bed — let's reposition it now.
    decoy@3: His arm slipped off the board and it's been compressed off the bed.

### 19.4 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: I just noticed the pressure on his arm.
  ko: 방금 팔이 눌린 걸 발견했어요.
  chunks: I just noticed / the pressure / on his arm / .
  goal: 1 · tag: 발견 보고 · icon: siren
  why: I just noticed는 방금 알아챈 것을 그대로 알리는 보고 동사예요. 발견한 순간을 말하면 상대가 바로 대응해요.
  distractorsKo: ['한참 팔이 눌려 있던 걸 발견했어요.', '눌린 팔은 감각이 둔해져요.']
  blank: noticed ← ['measured', 'noticed', 'charted', 'heard']
  decoy: on his chest
    decoy@0: on his chest the pressure on his arm.
    decoy@1: I just noticed on his chest on his arm.
    decoy@2: I just noticed the pressure on his chest.
검토 B가 본 옛 값:
  en: I noticed the pressure on his arm right away.
  ko: 팔에 눌린 압력을 바로 알아챘어요.
  chunks: I noticed / the pressure / on his arm / right away / .
  goal: 1 · tag: 발견 보고 · icon: siren
  why: I noticed는 알아챘다는 과거형 보고 동사예요. right away는 지체 없이를 뜻해요.
  distractorsKo: ['팔에 눌린 압력을 이제야 알아챘어요.', '팔 압력은 모니터에 나오지 않아요.']
  blank: noticed ← ['measured', 'noticed', 'charted', 'heard']
  decoy: on his chest

### 19.5 — B와 다른 필드: 없음
지금:
  en: Let's watch his hand for any nerve signs after this.
  ko: 이후로 손에 신경 징후가 있는지 살펴볼게요.
  chunks: Let's watch / his hand / for any nerve signs / after this / .
  goal: 2 · tag: 이후 관찰 · icon: magnify
  why: after this가 지금 조치가 끝난 뒤에도 이어서 본다는 뜻이에요. any nerve signs가 어떤 신경 징후도 놓치지 않겠다는 범위를 말해요.
  distractorsKo: ['이후로 손에 신경 징후가 보이면 차트에 남길게요.', '손 색깔은 혈류를 보여 주는 단서가 돼요.']
  blank: hand ← ['foot', 'hand', 'knee', 'ear']
  decoy: before this
    decoy@0: before this his hand for any nerve signs after this.
    decoy@1: Let's watch before this for any nerve signs after this.
    decoy@2: Let's watch his hand before this after this.
    decoy@3: Let's watch his hand for any nerve signs before this.

### 뉘앙스 19·0 slider — B와 다름
지금:
    kind: slider
    words:
    - w-arm
    - w-slip
    - w-board
    - w-compress
    - w-reposition
    cue: '마취과 의사와: 팔이 받침대에서 빠져 눌린 것을 발견하고, 무슨 일이 있었는지 짚어 알리며 바로 풀어 준다.'
    scale:
    - His arm slipped off the board and was compressed.
    - Arm's compressed — should I wait to move it?
    - Arm's compressed — let's leave it till we close.
    answerAt: 0
    why: 눌린 것을 발견하면 무엇이 어떻게 눌렸는지 짧게 알리고 바로 압박을 풀어요. 옮겨도 되는지 기다리거나 수술이 끝날 때까지 두면 그동안 신경이 계속 눌려요.
    example: His arm slipped off the board and was compressed.
    exKo: 팔이 받침대에서 빠져서 눌려 있었어요.
검토 B가 본 옛 값:
    kind: slider
    words:
    - w-arm
    - w-slip
    - w-board
    - w-compress
    - w-reposition
    cue: '마취과 의사와: 팔이 받침대에서 빠져 눌려 있는 것을 발견하고, 바로 알리면서 자세를 바로잡아도 되는지 묻는다.'
    scale:
    - His arm was pressed.
    - His arm slipped and was compressed.
    - Arm slipped, compressed. May I reposition it?
    answerAt: 0
    why: 눌린 것을 발견했을 때는 먼저 짧게 사실을 알려야 마취과가 바로 알 수 있어요. 이 장면은 우선 사실을 알리는 상황이라 가장 짧은 첫 문장이 맞고, 뒤의 문장은 원인과 요청을 더 얹어요. 자세를 바로잡는 일은 팀과 함께 해요.
    example: His arm was pressed against the rail.
    exKo: 팔이 난간에 눌려 있었어요.

### 뉘앙스 19·1 context — B와 같음
지금:
    kind: context
    words:
    - w-compress
    - w-arm
    - w-rail
    word: compressed
    ko: 눌린
    scenes:
    - who: 마취과 의사와
      icon: me
      en: His arm was compressed against the rail.
      ok: true
    - who: 위기 중 마취과 의사에게
      icon: me
      en: Doctor, compressed means pressure stayed on his arm for a while, and that can hurt the nerve.
      ok: false
      fix: His arm was compressed. I'm moving it now.
    - who: 수술 기록
      icon: board
      en: Right arm found compressed against rail; repositioned and nerve checks planned.
      ok: true
    why: compressed는 팀끼리 눌림을 말하는 정확한 단어라 마취과 의사에게 뜻을 풀 필요가 없어요. 발견했을 때는 사실과 하려는 일만 짧게 말해요.

### 뉘앙스 19·2 swap — B와 같음
지금:
    kind: swap
    words:
    - w-arm
    - w-slip
    - w-board
    - w-document
    - w-reposition
    who: 마취과 의사와 · 팔 눌림 발견
    icon: me
    before:
    - ''
    - It's nothing, I'll just move it and carry on.
    - ''
    options:
    - His arm slipped, but arms are tough. I'll recheck at closing.
    - His arm slipped off the board. I'm repositioning it and will document it.
    - It's nothing, I'll just move it and carry on.
    answer: His arm slipped off the board. I'm repositioning it and will document it.
    notes:
      His arm slipped, but arms are tough. I'll recheck at closing.: 괜찮을 것이라 믿고 확인을 마지막으로 미룬다. 신경 손상은 빨리 확인해야 한다.
      His arm slipped off the board. I'm repositioning it and will document it.: 일어난 일을 알리고 바로잡으며 기록하겠다고 한다. 팀이 신경 확인을 이어갈 수 있다.
      It's nothing, I'll just move it and carry on.: 별일 아니라며 넘긴다. 눌렸던 사실이 팀과 기록에 남지 않는다.
    why: 팔이 눌린 것을 발견하면 바로 알리고 자세를 바로잡고 기록해요. 이후 신경 확인은 팀의 판단과 기관 절차를 따라요.
    ko: 팔이 받침대에서 빠졌어요. 자세를 다시 잡고 기록할게요

### order 19 — B와 같음
지금:
  ko 급성 신경 압박 발견 4문장 순서 · why 눌린 것을 먼저 알리고, 바로 중립으로 되돌리고, 기록하며 신경 징후를 살피고, 살피는 동안 변화가 보이면 바로 알려요.
  - His arm slipped off the board and it's been compressed. | 팔이 받침대에서 미끄러져 눌려 있었어요 | 알림
  - Let's reposition it to neutral right away. | 바로 중립 자세로 다시 잡을게요 | 교정
  - We'll document this and watch for nerve signs. | 이걸 기록하고 신경 징후를 살펴볼게요 | 기록
  - While we watch, if anything changes in his hand, I'll tell you. | 살펴보는 동안 손에 변화가 있으면 알려 드릴게요 | 공유

## 20. 척추 손상 주의 이동 — seed 바뀜, 전부 실음
- persona: Dr. Nathan Poole (정형외과 의사) · mood neutral · 원칙적 · 필요한 것을 짧게 말한다 · role colleague
- tagline: I need him on his side so I can check his back.
- brief: 척추 손상이 의심되는 환자를 보호하며 이동하세요.
- goals: ['척추 정렬을 유지하며 log-roll로 이동한다', '구령으로 팀 이동을 통일한다']
- keyPhrases: ["We'll log-roll him as one unit to protect the spine.", 'Keep his head, neck, and spine in line.', 'Move only on the count.']
- 바뀐 seed 필드: persona.speakingStyle, tagline, keyPhrases
  - 옛 persona: 정형외과 의사 · neutral · 원칙적 · 절차를 분명히 지시한다
  - 옛 tagline: He's got a possible spine injury — we log-roll as one unit on my count.
  - 옛 keyPhrases: ["We'll log-roll him as one unit to protect the spine.", 'Keep his head, neck, and spine in line.', 'Move only on my count.']

### 20.0 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: We'll log-roll him as one unit to protect the spine.
  ko: 척추를 보호하려고 한 몸처럼 통나무 굴리듯 옮길게요.
  chunks: We'll log-roll him / as one unit / to protect / the spine / .
  goal: 1 · tag: 통나무 굴리기 · icon: shield
  why: log-roll은 통나무를 굴리듯 몸을 한 덩어리로 돌린다는 뜻이에요. as one unit이 머리·몸통·다리를 따로 움직이지 않는다는 점이에요.
  distractorsKo: ['통증을 줄이려고 한 몸처럼 통나무 굴리듯 옮길게요.', '척추 손상이 의심되면 머리와 몸통을 함께 돌려요.']
  blank: unit ← ['pair', 'line', 'unit', 'side']
  decoy: to protect the bed
    decoy@0: to protect the bed as one unit to protect the spine.
    decoy@1: We'll log-roll him to protect the bed to protect the spine.
    decoy@2: We'll log-roll him as one unit to protect the bed the spine.
    decoy@3: We'll log-roll him as one unit to protect to protect the bed.

### 20.1 (keyPhrase) — B와 다른 필드: 없음
지금:
  en: Keep his head, neck, and spine in line.
  ko: 머리, 목, 척추를 일직선으로 유지하세요.
  chunks: Keep his head, neck, / and spine / in line / .
  goal: 1 · tag: 정렬 유지 · icon: compass
  why: in line은 한 줄로 나란히라는 뜻이에요. 머리·목·척추 세 부위를 and로 묶어 함께 지키게 해요.
  distractorsKo: ['머리, 목, 척추가 일직선이면 구령을 기다리세요.', '목과 척추는 한 줄로 이어져서 함께 기울어요.']
  blank: in line ← ['in pairs', 'in turns', 'in line', 'in rows']
  decoy: the board
    decoy@0: the board and spine in line.
    decoy@1: Keep his head, neck, the board in line.
    decoy@2: Keep his head, neck, and spine the board.

### 20.2 (keyPhrase) — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: Move only on the count.
  ko: 구령에 맞춰서만 움직이세요.
  chunks: Move / only / on the count / .
  goal: 2 · tag: 구령 지키기 · icon: speaker
  why: only가 구령이 떨어질 때만으로 범위를 한정해요. on the count는 정해진 구령에 맞춰 모두 같은 순간에 움직인다는 뜻이에요.
  distractorsKo: ['구령에 맞춰서 천천히 움직이세요.', '구령은 짧고 크게 붙여요.']
  blank: Move ← ['Stop', 'Move', 'Talk', 'Wait']
  decoy: loudly
    decoy@0: loudly only on the count.
    decoy@1: Move loudly on the count.
    decoy@2: Move only loudly.
검토 B가 본 옛 값:
  en: Move only on my count.
  ko: 제 구령에 맞춰서만 움직이세요.
  chunks: Move / only / on my count / .
  goal: 2 · tag: 구령 지키기 · icon: speaker
  why: only가 구령 신호가 있을 때만으로 범위를 한정해요. 구령을 누가 맡는지는 팀 약속을 따라요.
  distractorsKo: ['구령이 있으면 다 같은 순간에 움직여요.', '구령은 큰 소리로 짧게 세요.']
  blank: Move ← ['Stop', 'Move', 'Talk', 'Wait']
  decoy: loudly

### 20.3 — B와 다른 필드: en, ko, chunks, why, distractorsKo
지금:
  en: He's got a possible spine injury — we log-roll as one unit on the count.
  ko: 척추 손상 가능성이 있어요 — 구령에 맞춰 한 몸처럼 통나무 굴리듯 옮겨요.
  chunks: He's got a possible spine injury / — we log-roll / as one unit / on the count / .
  goal: 1 · tag: 위험 알림 · icon: siren
  why: possible spine injury로 가능성을 먼저 알려요. we log-roll as one unit on the count가 곧바로 어떻게 옮길지를 말해요. 구령을 누가 맡는지는 팀 약속을 따라요.
  distractorsKo: ['척추 손상 가능성이 높아요 — 구령에 맞춰 한 몸처럼 통나무 굴리듯 옮겨요.', '척추 손상이 의심되는 사람은 목과 등에 통증이 있을 수 있어요.']
  blank: count ← ['count', 'phone', 'badge', 'pager']
  decoy: the backboard
    decoy@0: the backboard — we log-roll as one unit on the count.
    decoy@1: He's got a possible spine injury the backboard as one unit on the count.
    decoy@2: He's got a possible spine injury — we log-roll the backboard on the count.
    decoy@3: He's got a possible spine injury — we log-roll as one unit the backboard.
검토 B가 본 옛 값:
  en: He's got a possible spine injury — we log-roll as one unit on my count.
  ko: 척추 손상 가능성이 있어요 — 제 구령에 맞춰 한 몸처럼 통나무 굴리듯 옮길게요.
  chunks: He's got a possible spine injury / — we log-roll / as one unit / on my count / .
  goal: 1 · tag: 위험 알림 · icon: siren
  why: possible spine injury로 가능성을 먼저 알려요. we log-roll as one unit on my count가 곧바로 어떻게 옮길지를 말해요. 구령을 누가 맡는지는 팀 약속을 따라요.
  distractorsKo: ['척추 손상 가능성이 높아요 — 제 구령에 맞춰 한 몸처럼 통나무 굴리듯 옮길게요.', '척추 손상 가능성이 있어요 — 한 몸처럼 돌렸으면 등을 살펴볼게요.']
  blank: count ← ['count', 'phone', 'badge', 'pager']
  decoy: the backboard

### 20.4 — B와 다른 필드: 없음
지금:
  en: Let's protect his spine and move together as a team.
  ko: 척추를 보호하면서 팀으로 함께 움직일게요.
  chunks: Let's protect / his spine / and move together / as a team / .
  goal: 1 · tag: 협동 이동 · icon: handshake2
  why: Let's protect ... and move together로 목적과 방법을 and로 묶어요. as a team은 한 팀으로 동시에 한다는 뜻이에요.
  distractorsKo: ['척추를 보호하며 함께 움직이고 나서 다리를 받칠게요.', '함께 움직이면 한 사람에게 힘이 안 쏠려요.']
  blank: together ← ['together', 'loudly', 'early', 'often']
  decoy: and mark the floor
    decoy@0: and mark the floor his spine and move together as a team.
    decoy@1: Let's protect and mark the floor and move together as a team.
    decoy@2: Let's protect his spine and mark the floor as a team.
    decoy@3: Let's protect his spine and move together and mark the floor.

### 20.5 — B와 다른 필드: en, ko, chunks, why
지금:
  en: We move only on the count to keep his spine in line.
  ko: 척추를 일직선으로 유지하려고 구령에 맞춰서만 움직여요.
  chunks: We move only / on the count / to keep his spine / in line / .
  goal: 2 · tag: 구령 약속 · icon: speaker
  why: to keep his spine in line이 구령에 맞춰 움직이는 목적이에요. We move only on the count는 신호가 있을 때만 움직인다는 팀 약속이에요.
  distractorsKo: ['구령 없이 움직이면 몸이 한쪽으로 먼저 돌아가요.', '척추를 일직선으로 두려면 머리와 몸통이 한 덩어리로 돌아가야 해요.']
  blank: keep ← ['trace', 'scan', 'guard', 'keep']
  decoy: to keep his gown in place
    decoy@0: to keep his gown in place on the count to keep his spine in line.
    decoy@1: We move only to keep his gown in place to keep his spine in line.
    decoy@2: We move only on the count to keep his gown in place in line.
    decoy@3: We move only on the count to keep his spine to keep his gown in place.
검토 B가 본 옛 값:
  en: We move only on my count to keep his spine in line.
  ko: 척추를 일직선으로 유지하려고 제 구령에 맞춰서만 움직여요.
  chunks: We move only / on my count / to keep his spine / in line / .
  goal: 2 · tag: 구령 약속 · icon: speaker
  why: to keep his spine in line이 구령에 맞춰 움직이는 목적이에요. We move only on my count는 신호가 있을 때만 움직인다는 팀 약속이에요.
  distractorsKo: ['구령 없이 움직이면 몸이 한쪽으로 먼저 돌아가요.', '척추를 일직선으로 두려면 머리와 몸통이 한 덩어리로 돌아가야 해요.']
  blank: keep ← ['trace', 'scan', 'guard', 'keep']
  decoy: to keep his gown in place

### 뉘앙스 20·0 slider — B와 같음
지금:
    kind: slider
    words:
    - w-logroll
    - w-unit
    - w-spine
    - w-move
    cue: '정형외과 의사와: 척추 손상이 의심되는 환자를 옮기기 전에, 방법을 같이 맞춘다.'
    scale:
    - Let's move him carefully.
    - Let's log-roll him as one unit.
    - Log-roll as one unit, head and neck in line.
    answerAt: 2
    why: 척추 손상이 의심될 때는 몸을 한 덩어리로 굴려 척추가 꺾이지 않게 해요. 마지막 문장은 방법(log-roll)과 머리와 목의 정렬까지 짚어 이 장면에 가장 꼭 맞고, 앞 문장들은 방법이 막연해요.
    example: Log-roll as one unit, head and neck in line.
    exKo: 한 몸으로 통나무 굴리듯, 머리와 목은 일직선으로 해요.

### 뉘앙스 20·1 context — B와 같음
지금:
    kind: context
    words:
    - w-logroll
    - w-unit
    - w-spine
    word: log-roll
    ko: 통나무 굴리기
    scenes:
    - who: 정형외과 의사와
      icon: me
      en: We'll log-roll him together to keep his spine in line.
      ok: true
    - who: 수술 기록
      icon: board
      en: Log-roll as one unit with spine kept in line.
      ok: true
    - who: 깨어 있는 환자에게
      icon: me
      en: We'll log-roll you now as one unit to protect your spine.
      ok: false
      fix: We'll turn you slowly together, like one piece, to keep your back straight.
    why: log-roll은 팀끼리 척추를 지키며 돌리는 방법을 가리키는 말이에요. 환자에게는 처음 듣는 말이라 어떻게 움직일지를 쉬운 말로 풀어 줘요.

### 뉘앙스 20·2 swap — B와 다름
지금:
    kind: swap
    words:
    - w-count
    - w-move
    - w-spine
    who: 정형외과 의사와 · 척추 손상 의심 환자 이동
    icon: me
    before:
    - ''
    - Just roll him over quickly, we'll sort it out after.
    - ''
    options:
    - Before we move him, who's calling the count and who has the head?
    - Just roll him over quickly, we'll sort it out after.
    - He's probably fine, so let's turn him like normal.
    answer: Before we move him, who's calling the count and who has the head?
    notes:
      Before we move him, who's calling the count and who has the head?: 움직이기 전에 구령과 머리 담당을 정한다. 척추를 지키는 데 필요한 역할을 먼저 확인한다.
      Just roll him over quickly, we'll sort it out after.: 서둘러 굴리고 나중에 정리하자고 한다. 척추 손상이 의심되는 환자에게 맞지 않는다.
      He's probably fine, so let's turn him like normal.: 손상이 의심되는데 평소처럼 돌린다. 척추를 일직선으로 지키지 못한다.
    why: 척추 손상이 의심될 때는 움직이기 전에 누가 구령을 붙이고 누가 머리를 잡는지를 정해요. 구체적인 방법은 기관 정책과 정형외과의 지시를 따라요.
    ko: 옮기기 전에, 구령은 누가 붙이고 머리는 누가 잡나요?
검토 B가 본 옛 값:
    kind: swap
    words:
    - w-count
    - w-move
    - w-spine
    who: 정형외과 의사와 · 척추 손상 의심 환자 이동
    icon: me
    before:
    - ''
    - Just roll him over quickly, we'll sort it out after.
    - ''
    options:
    - Before we move him, who's calling the count and who has the head?
    - Just roll him over quickly, we'll sort it out after.
    - He's probably fine, so let's turn him like normal.
    answer: Before we move him, who's calling the count and who has the head?
    notes:
      Before we move him, who's calling the count and who has the head?: 움직이기 전에 구령과 머리 담당을 정한다. 척추를 지키는 데 필요한 역할을 먼저 확인한다.
      Just roll him over quickly, we'll sort it out after.: 서둘러 굴리고 나중에 정리하자고 한다. 척추 손상이 의심되는 환자에게 맞지 않는다.
      He's probably fine, so let's turn him like normal.: 손상이 의심되는데 평소처럼 돌린다. 척추를 일직선으로 지키지 못한다.
    why: 척추 손상이 의심될 때는 움직이기 전에 누가 구령을 붙이고 누가 머리를 잡는지를 정해요. 구체적인 방법은 기관 정책과 정형외과의 지시를 따라요.
    ko: 옮기기 전에 누가 구령을 붙이고 누가 머리를 잡을지 정해요

### order 20 — B와 다름
지금:
  ko 척추 손상 주의 이동 4문장 순서 · why 척추 손상 가능성을 알리며 옮기는 방식을 말하고, 그러려면 정렬을 유지하라고 하고, 구령에만 움직이게 한 뒤, 돌린 다음 정렬을 다시 확인해요.
  - He's got a possible spine injury, so we'll log-roll him as one unit. | 척추 손상 가능성이 있어서 한 몸처럼 통나무 굴리듯 옮길게요 | 알림
  - To do that, keep his head, neck, and spine in line. | 그러려면 머리, 목, 척추를 일직선으로 유지하세요 | 정렬
  - Everyone ready? Move only on the count. | 다들 준비됐나요? 구령에 맞춰서만 움직이세요 | 구령
  - After we roll, let's recheck that his spine is still in line. | 돌린 뒤에 척추가 아직 일직선인지 다시 확인해요 | 재확인
검토 B가 본 옛 order:
  ko 척추 손상 주의 이동 4문장 순서 · why 척추 손상 가능성을 알리며 옮기는 방식을 말하고, 그러려면 정렬을 유지하라고 하고, 구령에만 움직이게 한 뒤, 돌린 다음 정렬을 다시 확인해요.
  - He's got a possible spine injury, so we'll log-roll him as one unit. | 척추 손상 가능성이 있어서 한 몸처럼 통나무 굴리듯 옮길게요 | 알림
  - To do that, keep his head, neck, and spine in line. | 그러려면 머리, 목, 척추를 일직선으로 유지하세요 | 정렬
  - Everyone ready? Move only on my count. | 다들 준비됐나요? 제 구령에 맞춰서만 움직이세요 | 구령
  - After we roll, let's recheck that his spine is still in line. | 돌린 뒤에 척추가 아직 일직선인지 다시 확인해요 | 재확인

