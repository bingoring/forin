# or-positioning — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부

각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.
그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
실은 문장 124개, 뉘앙스 63문항, order 21장. seed 바뀐 상황: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20].


(이 파일은 상황 11~20만 담은 나눔본이다.)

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

