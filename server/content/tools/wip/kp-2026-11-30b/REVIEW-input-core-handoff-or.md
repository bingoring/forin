# core-handoff-or — 검토 B를 거치지 않은 값 (독립 리뷰 입력)

각 항목: 상황 번호.문장 번호, 바뀐 필드, 지금 값 전부, 검토 B가 본 옛 값.
decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.
바뀐 문장 46개, 바뀐 order 8장.


## 0. 수술 전 인계 수신
- persona: Megan Foster (병동 간호사) · role: colleague
- tagline: I'm the OR nurse, walk me through her preop handoff before we bring her back.
- brief: 병동 간호사에게서 수술 전 인계를 SBAR로 수신하세요.
- goals: ['수술 전 핵심 정보를 인계받는다', '되읽기로 정보를 확인한다']
- keyPhrases: ['Give me the SBAR before she comes back.', 'Confirm her NPO status and last vitals.', 'Let me read that back to make sure I have it.']

### 0.0 (keyPhrase) — 바뀐 필드: ko, decoy, distractorsKo
지금:
  en: Give me the SBAR before she comes back.
  ko: 수술실로 들어오기 전에 SBAR로 말씀해 주세요.
  chunks: Give me / the SBAR / before / she comes back / .
  goal: 1 · tag: 인계 요청 · icon: speech
  why: Give me ~는 부탁보다 업무용 직설 요청이라 인계 자리에 맞아요. before she comes back으로 마감 시점도 함께 줘요.
  distractorsKo: ['수술복으로 갈아입기 전에 SBAR로 말씀해 주세요.', '보호자가 오기 전에 SBAR로 말씀해 주세요.']
  blank: before ← ['after', 'before', 'once', 'until']
  decoy: she wakes up
    decoy@0: she wakes up the SBAR before she comes back.
    decoy@1: Give me she wakes up before she comes back.
    decoy@2: Give me the SBAR she wakes up she comes back.
    decoy@3: Give me the SBAR before she wakes up.
검토 B가 본 옛 값:
  en: Give me the SBAR before she comes back.
  ko: 돌아오기 전에 SBAR로 말씀해 주세요.
  chunks: Give me / the SBAR / before / she comes back / .
  goal: 1 · tag: 인계 요청 · icon: speech
  why: Give me ~는 부탁보다 업무용 직설 요청이라 인계 자리에 맞아요. before she comes back으로 마감 시점도 함께 줘요.
  distractorsKo: ['마취 전에 SBAR로 말씀해 주세요.', '보호자가 오기 전에 SBAR로 말씀해 주세요.']
  blank: before ← ['after', 'before', 'once', 'until']
  decoy: the case starts

### 0.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Confirm her NPO status and last vitals.
  ko: 금식 상태와 최근 활력징후를 확인해 주세요.
  chunks: Confirm / her NPO status / and last vitals / .
  goal: 1 · tag: 확인 요청 · icon: check
  why: Confirm은 짧은 명령형이라 인계 속도에 맞아요. 두 항목을 and로 묶어 한 번에 요청하는 틀이에요.
  distractorsKo: ['금식 상태와 활력징후를 확인하게 차트를 펴 주세요.', '금식 상태와 최근 활력징후는 모니터에 떠요.']
  blank: last ← ['first', 'last', 'next', 'usual']
  decoy: and bed number
    decoy@0: and bed number her NPO status and last vitals.
    decoy@1: Confirm and bed number and last vitals.
    decoy@2: Confirm her NPO status and bed number.
검토 B가 본 옛 값:
  en: Confirm her NPO status and last vitals.
  ko: 금식 상태와 최근 활력징후를 확인해 주세요.
  chunks: Confirm her / NPO status / and last vitals / .
  goal: 1 · tag: 확인 요청 · icon: check
  why: Confirm은 짧은 명령형이라 인계 속도에 맞아요. 두 항목을 and로 묶어 한 번에 요청하는 틀이에요.
  distractorsKo: ['금식 상태와 활력징후를 확인하게 차트를 펴 주세요.', '금식 상태와 최근 활력징후는 모니터에 떠요.']
  blank: last ← ['first', 'last', 'next', 'usual']
  decoy: and bed number

### 0.4 — 바뀐 필드: en, ko, chunks, why, distractorsKo
지금:
  en: I've confirmed her name and date of birth against the chart.
  ko: 이름과 생년월일을 차트와 대조해서 확인했어요.
  chunks: I've confirmed / her name / and date of birth / against the chart / .
  goal: 2 · tag: 대조 확인 · icon: board
  why: I've confirmed는 현재완료라 이미 확인을 끝냈다는 보고예요. 이름과 생년월일 두 가지를 함께 말해 식별을 두 가지로 했다는 점이 전해져요.
  distractorsKo: ['이름과 생년월일을 차트와 대조해서 확인할게요.', '이름과 생년월일은 차트 맨 위 칸에 나와요.']
  blank: chart ← ['whiteboard', 'chart', 'roster', 'invoice']
  decoy: the door sign
    decoy@0: the door sign her name and date of birth against the chart.
    decoy@1: I've confirmed the door sign and date of birth against the chart.
    decoy@2: I've confirmed her name the door sign against the chart.
    decoy@3: I've confirmed her name and date of birth the door sign.
검토 B가 본 옛 값:
  en: I have her name confirmed against the chart.
  ko: 이름을 차트와 대조해서 확인했어요.
  chunks: I have / her name / confirmed against / the chart / .
  goal: 2 · tag: 대조 확인 · icon: board
  why: have + 목적어 + 과거분사(have her name confirmed)는 "이미 해 둔 상태"를 말해요. against the chart로 무엇과 대조했는지까지 밝혀 줘요.
  distractorsKo: ['이름은 차트에 먼저 적혔어요.', '이름을 차트와 대조해서 고쳤어요.']
  blank: chart ← ['whiteboard', 'chart', 'roster', 'invoice']
  decoy: the door sign

### order 0 — 바뀜
지금: ko 수술 전 인계 수신 4문장 순서 · why SBAR를 먼저 요청하고, 그 안에서 금식·활력을 확인한 뒤 알레르기 이력을 듣고, 마지막에 전부 되읽어요. that SBAR·those·all of that이 앞 줄을 가리켜 순서를 잡아 줘요.
  - Give me the SBAR before she comes back. | 수술실로 들어오기 전에 SBAR로 말씀해 주세요 | 요청
  - In that SBAR, confirm her NPO status and last vitals. | 그 SBAR에서 금식 상태와 최근 활력징후를 확인해 주세요 | 확인
  - After those, tell me her allergy history before we start. | 그다음 시작 전에 알레르기 이력을 말씀해 주세요 | 이력
  - Let me read all of that back to make sure I have it. | 전부 제가 맞게 이해했는지 되읽어 볼게요 | 복창
검토 B가 본 옛 order:
  - Give me the SBAR before she comes back. | 돌아오기 전에 SBAR로 말씀해 주세요
  - In that SBAR, confirm her NPO status and last vitals. | 그 SBAR에서 금식 상태와 최근 활력징후를 확인해 주세요
  - After those, tell me her allergy history before we start. | 그다음 시작 전에 알레르기 이력을 말씀해 주세요
  - Let me read all of that back to make sure I have it. | 전부 제가 맞게 이해했는지 되읽어 볼게요

## 1. SBAR 구조 인계
- persona: Daniel Price (순회간호사) · role: colleague
- tagline: Let's keep this handoff in SBAR so nothing gets missed.
- brief: SBAR 형식에 맞춰 구조적으로 인계하세요.
- goals: ['SBAR 네 단계로 인계를 구성한다', '각 단계의 핵심을 빠뜨리지 않는다']
- keyPhrases: ['Situation, background, assessment, recommendation.', "I'll give you each part in order.", 'Stop me if you need me to expand any section.']

### 1.2 (keyPhrase) — 바뀐 필드: ko, distractorsKo
지금:
  en: Stop me if you need me to expand any section.
  ko: 어느 항목이든 더 자세히 들어야 하면 중간에 끊어 주세요.
  chunks: Stop me / if you need me / to expand / any section / .
  goal: 2 · tag: 질문 허락 · icon: handshake2
  why: Stop me if ~는 말을 끊어도 된다고 먼저 허락하는 인계 표현이라 받는 사람이 질문하기 편해요.
  distractorsKo: ['어느 항목이든 다시 들어야 하면 중간에 끊어 주세요.', '어느 항목이든 더 자세히 들어야 하면 손을 들어 주세요.']
  blank: expand ← ['staple', 'laminate', 'expand', 'erase']
  decoy: the schedule
    decoy@0: the schedule if you need me to expand any section.
    decoy@1: Stop me the schedule to expand any section.
    decoy@2: Stop me if you need me the schedule any section.
    decoy@3: Stop me if you need me to expand the schedule.
검토 B가 본 옛 값:
  en: Stop me if you need me to expand any section.
  ko: 어느 항목이든 더 자세히 필요하면 멈춰 세워 주세요.
  chunks: Stop me / if you need me / to expand / any section / .
  goal: 2 · tag: 질문 허락 · icon: handshake2
  why: Stop me if ~는 말을 끊어도 된다고 먼저 허락하는 인계 표현이라 받는 사람이 질문하기 편해요.
  distractorsKo: ['어느 항목이든 다시 들어야 하면 멈춰 세워 주세요.', '어느 항목이든 더 자세히 필요하면 손을 들어 주세요.']
  blank: expand ← ['staple', 'laminate', 'expand', 'erase']
  decoy: the schedule

### 1.4 — 바뀐 필드: chunks
지금:
  en: Let me know which section needs the most detail.
  ko: 어느 항목에 가장 자세한 설명이 필요한지 알려 주세요.
  chunks: Let me know / which section / needs / the most detail / .
  goal: 2 · tag: 세부 요청 · icon: magnify
  why: Let me know ~는 알려 달라는 부드러운 요청이에요. which section 같은 의문사절이 목적어로 와서 무엇을 알려 줄지 정해요.
  distractorsKo: ['어느 항목에 가장 시간이 많이 필요한지 알려 주세요.', '어느 항목을 가장 먼저 설명해야 하는지 알려 주세요.']
  blank: detail ← ['copies', 'signatures', 'stamps', 'detail']
  decoy: which drain
    decoy@0: which drain which section needs the most detail.
    decoy@1: Let me know which drain needs the most detail.
    decoy@2: Let me know which section which drain the most detail.
    decoy@3: Let me know which section needs which drain.
검토 B가 본 옛 값:
  en: Let me know which section needs the most detail.
  ko: 어느 항목에 가장 자세한 설명이 필요한지 알려 주세요.
  chunks: Let me know / which section / needs the most / detail / .
  goal: 2 · tag: 세부 요청 · icon: magnify
  why: Let me know ~는 알려 달라는 부드러운 요청이에요. which section 같은 의문사절이 목적어로 와서 무엇을 알려 줄지 정해요.
  distractorsKo: ['어느 항목에 가장 시간이 많이 필요한지 알려 주세요.', '어느 항목을 가장 먼저 설명해야 하는지 알려 주세요.']
  blank: detail ← ['copies', 'signatures', 'stamps', 'detail']
  decoy: which drain

## 3. 수술 부위·동의 인계
- persona: Henry Watts (순회간호사) · role: colleague
- tagline: Let's verify the surgical site and that consent is signed and matches.
- brief: 수술 부위와 동의서를 인계하고 대조하세요.
- goals: ['수술 부위 표시와 동의서를 대조한다', '불일치 시 진행을 멈춘다']
- keyPhrases: ['The consent reads left knee, and the site is marked.', 'Confirm the mark matches the consent and the schedule.', 'Any discrepancy, we stop and clarify.']

### 3.0 (keyPhrase) — 바뀐 필드: distractorsKo
지금:
  en: The consent reads left knee, and the site is marked.
  ko: 동의서에는 왼쪽 무릎이라고 적혀 있고 부위 표시도 돼 있어요.
  chunks: The consent reads / left knee / , and the site / is marked / .
  goal: 1 · tag: 부위·동의 · icon: scalpel
  why: 동의서 내용(reads left knee)과 피부의 부위 표시를 한 문장에 함께 말해 둘이 맞는다는 점을 알려요. reads는 문서에 적힌 내용을 말할 때 써요.
  distractorsKo: ['동의서에는 왼쪽 무릎이라고 적혀 있고 부위 표시는 곧 할 거예요.', '부위 표시는 집도의가 직접 하고 소독해도 보이게 해요.']
  blank: marked ← ['closed', 'stapled', 'splinted', 'marked']
  decoy: , and the date
    decoy@0: , and the date left knee, and the site is marked.
    decoy@1: The consent reads, and the date, and the site is marked.
    decoy@2: The consent reads left knee, and the date is marked.
    decoy@3: The consent reads left knee, and the site, and the date.
검토 B가 본 옛 값:
  en: The consent reads left knee, and the site is marked.
  ko: 동의서에는 왼쪽 무릎이라고 적혀 있고 부위 표시도 돼 있어요.
  chunks: The consent reads / left knee / , and the site / is marked / .
  goal: 1 · tag: 부위·동의 · icon: scalpel
  why: 동의서 내용(reads left knee)과 피부의 부위 표시를 한 문장에 함께 말해 둘이 맞는다는 점을 알려요. reads는 문서에 적힌 내용을 말할 때 써요.
  distractorsKo: ['동의서에는 왼쪽 무릎이라고 적혀 있고 부위 소독도 돼 있어요.', '동의서에는 왼쪽 무릎이라고 적혀 있고 부위 사진도 찍혀 있어요.']
  blank: marked ← ['closed', 'stapled', 'splinted', 'marked']
  decoy: , and the date

### 3.4 — 바뀐 필드: chunks
지금:
  en: The site marking has to match what's on the schedule.
  ko: 부위 표시는 일정표와 일치해야 해요.
  chunks: The site marking / has to match / what's / on the schedule / .
  goal: 2 · tag: 일치 규칙 · icon: lock
  why: has to는 선택이 아니라 규칙이라는 강한 의무 표현이에요. what's on the schedule처럼 what절로 일정표 내용을 가리켜요.
  distractorsKo: ['부위 표시는 소독 뒤에도 보여야 해요.', '부위 표시는 수술 전에 해야 해요.']
  blank: match ← ['change', 'replace', 'match', 'override']
  decoy: the label
    decoy@0: the label has to match what's on the schedule.
    decoy@1: The site marking the label what's on the schedule.
    decoy@2: The site marking has to match the label on the schedule.
    decoy@3: The site marking has to match what's the label.
검토 B가 본 옛 값:
  en: The site marking has to match what's on the schedule.
  ko: 부위 표시는 일정표와 일치해야 해요.
  chunks: The site marking / has to match / what's on / the schedule / .
  goal: 2 · tag: 일치 규칙 · icon: lock
  why: has to는 선택이 아니라 규칙이라는 강한 의무 표현이에요. what's on the schedule처럼 what절로 일정표 내용을 가리켜요.
  distractorsKo: ['부위 표시는 소독 뒤에도 보여야 해요.', '부위 표시는 수술 전에 해야 해요.']
  blank: match ← ['change', 'replace', 'match', 'override']
  decoy: the label

## 4. 활력·검사 인계
- persona: Sophie Lane (병동 간호사) · role: colleague
- tagline: Here are her latest vitals and labs before we take her back.
- brief: 활력징후와 검사 결과를 인계하세요.
- goals: ['최신 활력징후와 검사 결과를 전달한다', '이상 수치를 강조한다']
- keyPhrases: ['Her last BP was 128 over 76, heart rate 72.', 'Hemoglobin and coags are within range.', 'Type and screen is on file.']

### 4.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Hemoglobin and coags are within range.
  ko: 혈색소와 응고 수치가 정상 범위예요.
  chunks: Hemoglobin and coags / are / within range / .
  goal: 1 · tag: 검사 결과 · icon: lab
  why: within range는 수치가 기준 안에 있다는 인계 표준어예요. 검사 이름 둘을 and로 묶어 한꺼번에 알려요.
  distractorsKo: ['혈색소와 응고 수치가 정상 범위에 가까워요.', '혈색소와 응고 수치는 오전 결과예요.']
  blank: within ← ['above', 'below', 'within', 'outside']
  decoy: Sodium and potassium
    decoy@0: Sodium and potassium are within range.
    decoy@1: Hemoglobin and coags Sodium and potassium within range.
    decoy@2: Hemoglobin and coags are Sodium and potassium.
검토 B가 본 옛 값:
  en: Hemoglobin and coags are within range.
  ko: 혈색소와 응고 수치가 정상 범위예요.
  chunks: Hemoglobin and coags / are within / range / .
  goal: 1 · tag: 검사 결과 · icon: lab
  why: within range는 수치가 기준 안에 있다는 인계 표준어예요. 검사 이름 둘을 and로 묶어 한꺼번에 알려요.
  distractorsKo: ['혈색소와 응고 수치가 정상 범위에 가까워요.', '혈색소와 응고 수치는 오전 결과예요.']
  blank: within ← ['above', 'below', 'within', 'outside']
  decoy: Sodium and potassium

### 4.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Type and screen is on file.
  ko: 타입 앤 스크린 검사는 기록돼 있어요.
  chunks: Type and screen / is / on file / .
  goal: 1 · tag: 혈액형 검사 · icon: lab
  why: on file은 서류나 기록에 이미 들어와 있다는 뜻이에요. 혈액 준비 여부를 짧게 알릴 때 쓰는 표준 표현이에요.
  distractorsKo: ['타입 앤 스크린 검사는 곧 나올 거예요.', '타입 앤 스크린 검사는 3일 동안 유효해요.']
  blank: file ← ['hold', 'file', 'call', 'track']
  decoy: on the way
    decoy@0: on the way is on file.
    decoy@1: Type and screen on the way on file.
    decoy@2: Type and screen is on the way.
검토 B가 본 옛 값:
  en: Type and screen is on file.
  ko: 타입 앤 스크린 검사는 기록돼 있어요.
  chunks: Type and screen / is on / file / .
  goal: 1 · tag: 혈액형 검사 · icon: lab
  why: on file은 서류나 기록에 이미 들어와 있다는 뜻이에요. 혈액 준비 여부를 짧게 알릴 때 쓰는 표준 표현이에요.
  distractorsKo: ['타입 앤 스크린 검사는 곧 나올 거예요.', '타입 앤 스크린 검사는 3일 동안 유효해요.']
  blank: file ← ['hold', 'file', 'call', 'track']
  decoy: the way

### 4.3 — 바뀐 필드: en, ko, chunks, distractorsKo
지금:
  en: Let me flag that her potassium is a little low.
  ko: 칼륨 수치가 조금 낮다는 걸 표시할게요.
  chunks: Let me flag / that her potassium / is / a little low / .
  goal: 2 · tag: 이상 표시 · icon: pushpin
  why: Let me flag ~는 알리고 표시하겠다고 먼저 말하는 틀이에요. 뒤의 that절이 무엇이 문제인지 구체적으로 말해요.
  distractorsKo: ['칼륨 수치가 조금 낮은 건 어제부터예요.', '칼륨 수치가 아주 낮다는 걸 표시할게요.']
  blank: low ← ['low', 'high', 'late', 'old']
  decoy: was repeated
    decoy@0: was repeated that her potassium is a little low.
    decoy@1: Let me flag was repeated is a little low.
    decoy@2: Let me flag that her potassium was repeated a little low.
    decoy@3: Let me flag that her potassium is was repeated.
검토 B가 본 옛 값:
  en: Let me flag that her hemoglobin is a little low.
  ko: 혈색소 수치가 조금 낮다는 걸 표시할게요.
  chunks: Let me flag / that her hemoglobin / is a little / low / .
  goal: 2 · tag: 이상 표시 · icon: pushpin
  why: Let me flag ~는 알리고 표시하겠다고 먼저 말하는 틀이에요. 뒤의 that절이 무엇이 문제인지 구체적으로 말해요.
  distractorsKo: ['혈색소 수치가 조금 낮은 건 어제부터예요.', '혈색소 수치가 아주 낮다는 걸 표시할게요.']
  blank: low ← ['low', 'high', 'late', 'old']
  decoy: was repeated

### 4.4 — 바뀐 필드: en, ko, chunks, distractorsKo, blank
지금:
  en: Her glucose came back a bit high, so I noted it.
  ko: 혈당이 조금 높게 나와서 기록해 뒀어요.
  chunks: Her glucose came back / a bit high / , so / I noted it / .
  goal: 2 · tag: 결과 기록 · icon: pencil
  why: came back은 검사 결과가 나왔다는 인계 표현이에요. so I noted it으로 이상 소견을 어떻게 처리했는지 이어 말해요.
  distractorsKo: ['혈당이 조금 높게 나온 건 재검 결과예요.', '혈당이 조금 높게 나와서 피를 다시 뽑았어요.']
  blank: glucose ← ['glucose', 'sodium', 'calcium', 'magnesium']
  decoy: sent it
    decoy@0: sent it a bit high, so I noted it.
    decoy@1: Her glucose came back sent it, so I noted it.
    decoy@2: Her glucose came back a bit high sent it I noted it.
    decoy@3: Her glucose came back a bit high, so sent it.
검토 B가 본 옛 값:
  en: Coags came back a bit prolonged, so I noted it.
  ko: 응고 수치가 조금 길게 나와서 기록해 뒀어요.
  chunks: Coags came back / a bit prolonged / , so I / noted it / .
  goal: 2 · tag: 결과 기록 · icon: pencil
  why: came back은 검사 결과가 나왔다는 인계 표현이에요. so I noted it으로 이상 소견을 어떻게 처리했는지 이어 말해요.
  distractorsKo: ['응고 수치가 조금 길게 나온 건 재검 결과예요.', '응고 수치가 조금 길게 나와서 피를 다시 뽑았어요.']
  blank: prolonged ← ['prolonged', 'shortened', 'delayed', 'clotted']
  decoy: sent it

### order 4 — 바뀜
지금: ko 활력·검사 인계 4문장 순서 · why 활력징후를 먼저 알리고, 그에 이어 낮은 칼륨 수치를 말하고, 그것을 표시한 뒤, 그 표시 말고 다른 수치는 정상이라고 닫는 순서예요. those, that, that flag가 앞 줄을 가리켜요.
  - Her last BP was 128 over 76, heart rate 72. | 최근 혈압은 128에 76, 맥박은 72예요 | 활력
  - Along with those, her potassium is a little low. | 그와 함께 칼륨 수치가 조금 낮아요 | 검사
  - Let me flag that so the whole team sees it. | 팀 전체가 보도록 그걸 표시할게요 | 표시
  - Besides that flag, her hemoglobin and coags are within range. | 그 표시 외에 혈색소와 응고 수치는 정상 범위예요 | 검사
검토 B가 본 옛 order:
  - Her last BP was 128 over 76, heart rate 72. | 최근 혈압은 128에 76, 맥박은 72예요
  - Along with those, her hemoglobin is a little low. | 그와 함께 혈색소 수치가 조금 낮아요
  - Let me flag that so the whole team sees it. | 팀 전체가 보도록 그걸 표시할게요
  - With that flagged, type and screen is on file if she needs blood. | 표시했으니 혈액이 필요하면 타입 앤 스크린이 기록돼 있어요

## 5. 인계 기록 작성
- persona: Grace Miller (순회간호사) · role: colleague
- tagline: Let's document this handoff so it's all captured in the record.
- brief: 인계 내용을 기록으로 남기세요.
- goals: ['인계 내용과 시각을 기록한다', '인계자와 수신자를 명시한다']
- keyPhrases: ["I'll chart what we handed off and when.", 'Note who gave and who received the report.', 'Anything verbal also goes in the record.']

### 5.4 — 바뀐 필드: chunks
지금:
  en: I'll write down who gave the report and who took it.
  ko: 인계한 사람과 받은 사람을 적어 둘게요.
  chunks: I'll write down / who gave / the report / and who took it / .
  goal: 2 · tag: 담당자 기록 · icon: pencil
  why: write down은 note보다 손으로 적어 두는 느낌의 구동사예요. who gave ... and who took로 주고받은 사람을 대칭으로 말해요.
  distractorsKo: ['인계 중에는 전화를 잠시 미뤄요.', '인계한 사람과 받은 사람을 적을 양식을 꺼낼게요.']
  blank: gave ← ['wrote', 'lost', 'gave', 'filed']
  decoy: printed it
    decoy@0: printed it who gave the report and who took it.
    decoy@1: I'll write down printed it the report and who took it.
    decoy@2: I'll write down who gave printed it and who took it.
    decoy@3: I'll write down who gave the report printed it.
검토 B가 본 옛 값:
  en: I'll write down who gave the report and who took it.
  ko: 인계한 사람과 받은 사람을 적어 둘게요.
  chunks: I'll write down / who gave the report / and who / took it / .
  goal: 2 · tag: 담당자 기록 · icon: pencil
  why: write down은 note보다 손으로 적어 두는 느낌의 구동사예요. who gave ... and who took로 주고받은 사람을 대칭으로 말해요.
  distractorsKo: ['인계 중에는 전화를 잠시 미뤄요.', '인계한 사람과 받은 사람을 적을 양식을 꺼낼게요.']
  blank: gave ← ['wrote', 'lost', 'gave', 'filed']
  decoy: printed it

## 6. 마취팀 인계 협조
- persona: Mark Ellis (마취과 의사) · role: colleague
- tagline: Let's line up the nursing and anesthesia handoff so we're on the same page.
- brief: 마취팀과 협조해 인계 정보를 맞추세요.
- goals: ['간호와 마취 인계 정보를 일치시킨다', '마취 계획을 공유하고 기록한다']
- keyPhrases: ["Let's confirm the airway plan and access together.", 'Our allergy and NPO info should match.', 'Tell me the anesthetic plan for my notes.']

### 6.3 — 바뀐 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Let's get on the same page before we go back.
  ko: 수술실에 들어가기 전에 서로 내용을 맞춰 둡시다.
  chunks: Let's get / on the same page / before / we go back / .
  goal: 1 · tag: 정보 맞추기 · icon: handshake2
  why: get on the same page는 서로 같은 이해를 갖는다는 관용구예요. before we go back으로 수술실에 들어가기 전이라는 때를 정해 줘요.
  distractorsKo: ['수술실에 들어가기 전에 서로 순서를 맞춰 둡시다.', '수술실에 들어가기 전에 서로 시계를 맞춰 둡시다.']
  blank: page ← ['shift', 'floor', 'page', 'elevator']
  decoy: about the plan
    decoy@0: about the plan on the same page before we go back.
    decoy@1: Let's get about the plan before we go back.
    decoy@2: Let's get on the same page about the plan we go back.
    decoy@3: Let's get on the same page before about the plan.
검토 B가 본 옛 값:
  en: Let's line up our stories before we go back.
  ko: 돌아가기 전에 서로 말을 맞춰 둡시다.
  chunks: Let's line up / our stories / before / we go back / .
  goal: 1 · tag: 정보 맞추기 · icon: handshake2
  why: line up은 서로 어긋나지 않게 가지런히 맞춘다는 구동사예요. our stories는 두 팀이 같은 이야기를 하게 한다는 비유예요.
  distractorsKo: ['돌아가기 전에 서로 순서를 맞춰 둡시다.', '돌아가기 전에 서로 짐을 챙겨 둡시다.']
  blank: stories ← ['shifts', 'badges', 'stories', 'carts']
  decoy: we scrub in

### 6.4 — 바뀐 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: I'll note the plan so our records match.
  ko: 서로의 기록이 일치하도록 계획을 적어 둘게요.
  chunks: I'll note / the plan / so / our records match / .
  goal: 2 · tag: 기록 일치 · icon: pencil
  why: so + 절은 앞 행동의 목적을 밝혀요. our records match처럼 기록을 한 묶음으로 말해 서로의 기록이 같아야 한다는 점을 전해요.
  distractorsKo: ['서로의 기록이 일치하도록 일정을 적어 둘게요.', '계획을 적는 칸은 병원마다 위치가 달라요.']
  blank: records ← ['shifts', 'records', 'badges', 'uniforms']
  decoy: for the patient
    decoy@0: for the patient the plan so our records match.
    decoy@1: I'll note for the patient so our records match.
    decoy@2: I'll note the plan for the patient our records match.
    decoy@3: I'll note the plan so for the patient.
검토 B가 본 옛 값:
  en: I'll note the plan so anesthesia and nursing match.
  ko: 간호와 마취 기록이 일치하도록 계획을 적어 둘게요.
  chunks: I'll note / the plan / so anesthesia and nursing / match / .
  goal: 2 · tag: 기록 일치 · icon: pencil
  why: so + 절은 앞 행동의 목적을 밝혀요. anesthesia and nursing match처럼 주어를 둘로 묶어 두 기록이 같아야 한다는 점을 말해요.
  distractorsKo: ['간호 기록과 마취 기록은 각자 따로 작성돼요.', '간호와 외과 기록이 일치하도록 계획을 적어 둘게요.']
  blank: anesthesia ← ['surgery', 'anesthesia', 'pharmacy', 'radiology']
  decoy: so surgery and nursing

### order 6 — 바뀜
지금: ko 마취팀 인계 4문장 순서 · why 기도·정맥 확보를 함께 확인한 뒤 나머지 마취 계획을 묻고, 나머지도 적어 기록을 맞춘 다음, 수술실에 들어가기 전에 서로 내용을 맞추며 닫아요. After that·the rest too·that written이 앞 줄에 매여요.
  - Let's confirm the airway plan and access together. | 기도 유지 계획과 정맥 확보를 함께 확인해요 | 협조
  - After that, tell me the rest of the anesthetic plan for my notes. | 그다음 제 기록을 위해 나머지 마취 계획을 알려 주세요 | 요청
  - I'll note the rest too, so our records match. | 기록이 일치하도록 나머지도 적어 둘게요 | 기록
  - With that written, let's get on the same page before we go back. | 적어 뒀으니 수술실에 들어가기 전에 서로 내용을 맞춰 둡시다 | 조율
검토 B가 본 옛 order:
  - Let's confirm the airway plan and access together. | 기도 유지 계획과 정맥 확보를 함께 확인해요
  - After that, tell me the rest of the anesthetic plan for my notes. | 그다음 제 기록을 위해 나머지 마취 계획을 알려 주세요
  - I'll note the rest too, so our records match. | 기록이 일치하도록 나머지도 적어 둘게요
  - With that written, let's line up our stories before we go back. | 적어 뒀으니 돌아가기 전에 서로 말을 맞춰 둡시다

## 7. OR→PACU 인계
- persona: Grace Han (PACU 간호사) · role: colleague
- tagline: Ready for the handoff? Let me give you SBAR before she wakes up.
- brief: 수술 종료 후 PACU 간호사에게 SBAR로 마취와 수술 경과를 인계하세요.
- goals: ['마취와 수술 경과를 SBAR로 전달한다', '약물과 라인을 되읽어 확인한다']
- keyPhrases: ["Situation, she's post-op lap chole, extubated and stable.", 'General anesthesia, estimated blood loss was minimal.', 'Read back the drips and her last pain med.']

### 7.0 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Situation, she's post-op lap chole, extubated and stable.
  ko: 환자는 복강경 담낭절제술 수술 후이고, 발관했고 안정적이에요.
  chunks: Situation / , she's / post-op lap chole / , extubated and stable / .
  goal: 1 · tag: 상황 보고 · icon: hospital
  why: Situation으로 시작해 SBAR의 첫 칸을 열어요. post-op lap chole처럼 줄임말을 써서 PACU 간호사에게 한 줄로 전달해요.
  distractorsKo: ['환자는 복강경 담낭절제술 수술 후이고, 발관했고 편안해요.', '환자는 복강경 담낭절제술 수술 후이고, 발관했고 깨어났어요.']
  blank: extubated ← ['intubated', 'admitted', 'extubated', 'prepped']
  decoy: awake and calm
    decoy@0: awake and calm, she's post-op lap chole, extubated and stable.
    decoy@1: Situation awake and calm post-op lap chole, extubated and stable.
    decoy@2: Situation, she's awake and calm, extubated and stable.
    decoy@3: Situation, she's post-op lap chole awake and calm.
검토 B가 본 옛 값:
  en: Situation, she's post-op lap chole, extubated and stable.
  ko: 환자는 복강경 담낭절제술 수술 후이고, 발관했고 안정적이에요.
  chunks: Situation / , she's post-op / lap chole / , extubated and stable / .
  goal: 1 · tag: 상황 보고 · icon: hospital
  why: Situation으로 시작해 SBAR의 첫 칸을 열어요. post-op lap chole처럼 줄임말을 써서 PACU 간호사에게 한 줄로 전달해요.
  distractorsKo: ['환자는 복강경 담낭절제술 수술 후이고, 발관했고 편안해요.', '환자는 복강경 담낭절제술 수술 후이고, 발관했고 깨어났어요.']
  blank: extubated ← ['intubated', 'admitted', 'extubated', 'prepped']
  decoy: awake and calm

### 7.1 (keyPhrase) — 바뀐 필드: ko, distractorsKo
지금:
  en: General anesthesia, estimated blood loss was minimal.
  ko: 전신마취였고 추정 출혈량은 최소였어요.
  chunks: General anesthesia / , estimated blood loss / was minimal / .
  goal: 1 · tag: 마취·출혈 · icon: scalpel
  why: 마취 종류와 estimated blood loss를 쉼표로 나열해 PACU가 먼저 알아야 할 두 가지를 전달해요. minimal은 거의 없다는 뜻이에요.
  distractorsKo: ['전신마취였고 추정 출혈량은 중간이었어요.', '전신마취였고 출혈량은 거즈로 쟀어요.']
  blank: minimal ← ['minimal', 'moderate', 'heavy', 'unclear']
  decoy: Spinal block
    decoy@0: Spinal block, estimated blood loss was minimal.
    decoy@1: General anesthesia Spinal block was minimal.
    decoy@2: General anesthesia, estimated blood loss Spinal block.
검토 B가 본 옛 값:
  en: General anesthesia, estimated blood loss was minimal.
  ko: 전신마취였고 예상 출혈량은 최소였어요.
  chunks: General anesthesia / , estimated blood loss / was minimal / .
  goal: 1 · tag: 마취·출혈 · icon: scalpel
  why: 마취 종류와 estimated blood loss를 쉼표로 나열해 PACU가 먼저 알아야 할 두 가지를 전달해요. minimal은 거의 없다는 뜻이에요.
  distractorsKo: ['전신마취였고 예상 출혈량은 중간이었어요.', '전신마취였고 출혈량은 거즈로 쟀어요.']
  blank: minimal ← ['minimal', 'moderate', 'heavy', 'unclear']
  decoy: Spinal block

### 7.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Read back the drips and her last pain med.
  ko: 투여 중인 약과 마지막 진통제를 되읽어 주세요.
  chunks: Read back / the drips / and / her last pain med / .
  goal: 2 · tag: 복창 요청 · icon: redo
  why: Read back은 들은 내용을 그대로 되읽어 확인하는 인계 표준 동작이에요. the drips and her last pain med로 되읽을 두 항목을 지정해요.
  distractorsKo: ['약과 마지막 진통제를 되읽기 전에 투약표를 펴 주세요.', '투여 중인 약과 마지막 진통제는 펌프에 떠요.']
  blank: drips ← ['drips', 'labs', 'vitals', 'drapes']
  decoy: her last antibiotic
    decoy@0: her last antibiotic the drips and her last pain med.
    decoy@1: Read back her last antibiotic and her last pain med.
    decoy@2: Read back the drips her last antibiotic her last pain med.
    decoy@3: Read back the drips and her last antibiotic.
검토 B가 본 옛 값:
  en: Read back the drips and her last pain med.
  ko: 투여 중인 약과 마지막 진통제를 되읽어 주세요.
  chunks: Read back / the drips / and her last / pain med / .
  goal: 2 · tag: 복창 요청 · icon: redo
  why: Read back은 들은 내용을 그대로 되읽어 확인하는 인계 표준 동작이에요. the drips and her last pain med로 되읽을 두 항목을 지정해요.
  distractorsKo: ['약과 마지막 진통제를 되읽기 전에 투약표를 펴 주세요.', '투여 중인 약과 마지막 진통제는 펌프에 떠요.']
  blank: drips ← ['drips', 'labs', 'vitals', 'drapes']
  decoy: antibiotic

### 7.4 — 바뀐 필드: chunks
지금:
  en: Confirm the pain med dose and the last time given.
  ko: 진통제 용량과 마지막 투여 시각을 확인하세요.
  chunks: Confirm / the pain med dose / and / the last time given / .
  goal: 2 · tag: 투약 확인 · icon: pill
  why: Confirm 뒤에 용량(dose)과 마지막 투여 시각을 and로 묶어요. 진통제는 간격이 중요해서 마지막으로 준 시각까지 함께 확인해요.
  distractorsKo: ['용량과 투여 시각을 확인할 화면을 띄워 주세요.', '진통제 용량과 마지막 투여 시각은 앞 장에 붙었어요.']
  blank: dose ← ['color', 'brand', 'dose', 'price']
  decoy: allergy
    decoy@0: allergy the pain med dose and the last time given.
    decoy@1: Confirm allergy and the last time given.
    decoy@2: Confirm the pain med dose allergy the last time given.
    decoy@3: Confirm the pain med dose and allergy.
검토 B가 본 옛 값:
  en: Confirm the pain med dose and the last time given.
  ko: 진통제 용량과 마지막 투여 시각을 확인하세요.
  chunks: Confirm the pain med / dose / and the last / time given / .
  goal: 2 · tag: 투약 확인 · icon: pill
  why: Confirm 뒤에 용량(dose)과 마지막 투여 시각을 and로 묶어요. 진통제는 간격이 중요해서 마지막으로 준 시각까지 함께 확인해요.
  distractorsKo: ['용량과 투여 시각을 확인할 화면을 띄워 주세요.', '진통제 용량과 마지막 투여 시각은 앞 장에 붙었어요.']
  blank: dose ← ['color', 'brand', 'dose', 'price']
  decoy: allergy

### order 7 — 바뀜
지금: ko OR→PACU 인계 4문장 순서 · why Situation으로 열고, Background로 마취·출혈을 알린 뒤, 약을 되읽게 하고, 되읽은 진통제의 용량과 시각까지 확인하는 순서예요. Background, Now, that이 앞뒤를 잡아 줘요.
  - Situation, she's post-op lap chole, extubated and stable. | 환자는 복강경 담낭절제술 수술 후이고, 발관했고 안정적이에요 | 상황
  - Background, general anesthesia, estimated blood loss was minimal. | 배경은 전신마취였고 추정 출혈량은 최소였어요 | 배경
  - Now read back the drips and her last pain med. | 이제 투여 중인 약과 마지막 진통제를 되읽어 주세요 | 복창
  - Confirm that pain med's dose and the last time given. | 그 진통제의 용량과 마지막 투여 시각을 확인하세요 | 확인
검토 B가 본 옛 order:
  - Situation, she's post-op lap chole, extubated and stable. | 환자는 복강경 담낭절제술 수술 후이고, 발관했고 안정적이에요
  - Background, general anesthesia, estimated blood loss was minimal. | 배경은 전신마취였고 예상 출혈량은 최소였어요
  - Now read back the drips and her last pain med. | 이제 투여 중인 약과 마지막 진통제를 되읽어 주세요
  - Confirm that pain med's dose and the last time given. | 그 진통제의 용량과 마지막 투여 시각을 확인하세요

## 9. 집도의 술중 소견 인계
- persona: Robert Shaw (집도의) · role: colleague
- tagline: Give me the intraoperative findings so I can hand them off accurately.
- brief: 집도의의 술중 소견을 인계에 반영하세요.
- goals: ['술중 소견과 합병증 여부를 확인한다', '소견을 다음 인계에 반영한다']
- keyPhrases: ['What were the key intraoperative findings?', 'Any complications I should pass along?', "I'll include that in the PACU handoff."]

### 9.0 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: What were the key intraoperative findings?
  ko: 핵심 술중 소견이 무엇이었나요?
  chunks: What / were / the key intraoperative findings / ?
  goal: 1 · tag: 소견 질문 · icon: magnify
  why: What were ~는 과거 사실을 묻는 의문사 질문이에요. key를 붙여 모든 소견이 아니라 인계에 꼭 필요한 것을 묻는다는 점을 짚어요.
  distractorsKo: ['핵심 술중 소견은 어디에 적혀 있나요?', '핵심 술중 소견이 몇 개였나요?']
  blank: key ← ['final', 'key', 'first', 'minor']
  decoy: the key intraoperative times
    decoy@0: the key intraoperative times were the key intraoperative findings?
    decoy@1: What the key intraoperative times the key intraoperative findings?
    decoy@2: What were the key intraoperative times?
검토 B가 본 옛 값:
  en: What were the key intraoperative findings?
  ko: 핵심 술중 소견이 무엇이었나요?
  chunks: What were / the key intraoperative / findings / ?
  goal: 1 · tag: 소견 질문 · icon: magnify
  why: What were ~는 과거 사실을 묻는 의문사 질문이에요. key를 붙여 모든 소견이 아니라 인계에 꼭 필요한 것을 묻는다는 점을 짚어요.
  distractorsKo: ['핵심 술중 소견은 어디에 적혀 있나요?', '핵심 술중 소견이 몇 개였나요?']
  blank: key ← ['final', 'key', 'first', 'minor']
  decoy: times

### 9.1 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Any complications I should pass along?
  ko: 제가 전달해야 할 합병증이 있나요?
  chunks: Any complications / I should / pass along / ?
  goal: 1 · tag: 합병증 질문 · icon: magnify
  why: Any ~?는 동사 없이 명사로 묻는 짧은 질문이에요. I should pass along이 그 내용을 다음 사람에게 넘길 책임이 나에게 있다는 뜻을 밝혀요.
  distractorsKo: ['제가 전달해야 할 합병증이 몇 가지인가요?', '제가 기록해야 할 합병증이 있나요?']
  blank: complications ← ['rumors', 'greetings', 'congratulations', 'complications']
  decoy: Any messages
    decoy@0: Any messages I should pass along?
    decoy@1: Any complications Any messages pass along?
    decoy@2: Any complications I should Any messages?
검토 B가 본 옛 값:
  en: Any complications I should pass along?
  ko: 제가 전달해야 할 합병증이 있나요?
  chunks: Any complications / I should pass / along / ?
  goal: 1 · tag: 합병증 질문 · icon: magnify
  why: Any ~?는 동사 없이 명사로 묻는 짧은 질문이에요. I should pass along이 그 내용을 다음 사람에게 넘길 책임이 나에게 있다는 뜻을 밝혀요.
  distractorsKo: ['제가 전달해야 할 합병증이 몇 가지인가요?', '제가 기록해야 할 합병증이 있나요?']
  blank: complications ← ['rumors', 'greetings', 'congratulations', 'complications']
  decoy: Any messages

### 9.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: I'll include that in the PACU handoff.
  ko: 회복실 인계에 그 내용을 포함시킬게요.
  chunks: I'll include / that / in the PACU handoff / .
  goal: 2 · tag: 인계 포함 · icon: speech
  why: include는 빠뜨리지 않고 함께 넣는다는 뜻이에요. that은 앞에서 들은 소견을 가리키고, in the PACU handoff로 어디에 넣을지 정해요.
  distractorsKo: ['합병증은 회복실에서도 다시 생겨요.', '회복실 인계에 넣을 그 내용을 메모해 둘게요.']
  blank: PACU ← ['PACU', 'ICU', 'clinic', 'ward']
  decoy: in the ICU handoff
    decoy@0: in the ICU handoff that in the PACU handoff.
    decoy@1: I'll include in the ICU handoff in the PACU handoff.
    decoy@2: I'll include that in the ICU handoff.
검토 B가 본 옛 값:
  en: I'll include that in the PACU handoff.
  ko: 회복실 인계에 그 내용을 포함시킬게요.
  chunks: I'll include / that in the PACU / handoff / .
  goal: 2 · tag: 인계 포함 · icon: speech
  why: include는 빠뜨리지 않고 함께 넣는다는 뜻이에요. that은 앞에서 들은 소견을 가리키고, in the PACU handoff로 어디에 넣을지 정해요.
  distractorsKo: ['합병증은 회복실에서도 다시 생겨요.', '회복실 인계에 넣을 그 내용을 메모해 둘게요.']
  blank: PACU ← ['PACU', 'ICU', 'clinic', 'ward']
  decoy: that in the ICU

### 9.4 — 바뀐 필드: chunks
지금:
  en: I'll pass the key findings straight to the PACU nurse.
  ko: 핵심 소견을 회복실 간호사에게 바로 전달할게요.
  chunks: I'll pass / the key findings / straight / to the PACU nurse / .
  goal: 2 · tag: 직접 전달 · icon: speech
  why: straight to는 중간에 다른 사람을 거치지 않고 곧바로라는 뜻이에요. pass the key findings로 중요한 내용을 다음 사람에게 넘기겠다고 약속해요.
  distractorsKo: ['핵심 소견은 회복실 간호사가 되읽어 확인해요.', '핵심 소견을 회복실 간호사에게 순서대로 전달할게요.']
  blank: straight ← ['straight', 'slowly', 'quietly', 'twice']
  decoy: the front desk
    decoy@0: the front desk the key findings straight to the PACU nurse.
    decoy@1: I'll pass the front desk straight to the PACU nurse.
    decoy@2: I'll pass the key findings the front desk to the PACU nurse.
    decoy@3: I'll pass the key findings straight the front desk.
검토 B가 본 옛 값:
  en: I'll pass the key findings straight to the PACU nurse.
  ko: 핵심 소견을 회복실 간호사에게 바로 전달할게요.
  chunks: I'll pass / the key findings / straight to / the PACU nurse / .
  goal: 2 · tag: 직접 전달 · icon: speech
  why: straight to는 중간에 다른 사람을 거치지 않고 곧바로라는 뜻이에요. pass the key findings로 중요한 내용을 다음 사람에게 넘기겠다고 약속해요.
  distractorsKo: ['핵심 소견은 회복실 간호사가 되읽어 확인해요.', '핵심 소견을 회복실 간호사에게 순서대로 전달할게요.']
  blank: straight ← ['straight', 'slowly', 'quietly', 'twice']
  decoy: the front desk

## 10. 이식물·기기 정보 인계
- persona: Laura Kim (스크럽테크) · role: colleague
- tagline: Let me hand off the implant details and the device card for her chart.
- brief: 이식물과 기기 정보를 정확히 인계하세요.
- goals: ['이식물의 종류·크기·로트번호를 인계한다', '기기 카드를 기록에 남긴다']
- keyPhrases: ["Here's the implant type, size, and lot number.", 'The device card goes in her permanent record.', 'Note the manufacturer for future imaging.']

### 10.1 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: The device card goes in her permanent record.
  ko: 기기 카드는 영구 기록에 들어가요.
  chunks: The device card / goes / in her permanent record / .
  goal: 2 · tag: 기기 카드 · icon: pushpin
  why: goes in은 어디에 보관하는지 말하는 간단한 동사구예요. permanent는 잠깐 쓰는 기록이 아니라 계속 남는 기록이라는 뜻이에요.
  distractorsKo: ['기기 카드는 환자에게 전달돼요.', '포장 스티커는 영구 기록에 들어가요.']
  blank: permanent ← ['permanent', 'temporary', 'daily', 'shared']
  decoy: in her shift notes
    decoy@0: in her shift notes goes in her permanent record.
    decoy@1: The device card in her shift notes in her permanent record.
    decoy@2: The device card goes in her shift notes.
검토 B가 본 옛 값:
  en: The device card goes in her permanent record.
  ko: 기기 카드는 영구 기록에 들어가요.
  chunks: The device card / goes in / her permanent record / .
  goal: 2 · tag: 기기 카드 · icon: pushpin
  why: goes in은 어디에 보관하는지 말하는 간단한 동사구예요. permanent는 잠깐 쓰는 기록이 아니라 계속 남는 기록이라는 뜻이에요.
  distractorsKo: ['기기 카드는 환자에게 전달돼요.', '포장 스티커는 영구 기록에 들어가요.']
  blank: permanent ← ['permanent', 'temporary', 'daily', 'shared']
  decoy: her shift notes

### 10.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Note the manufacturer for future imaging.
  ko: 향후 영상 촬영을 위해 제조사를 기록하세요.
  chunks: Note / the manufacturer / for future imaging / .
  goal: 2 · tag: 제조사 기록 · icon: pencil
  why: for + 명사로 기록하는 이유를 짧게 붙여요. future imaging은 나중 촬영 때 기기 정보가 필요하다는 뜻을 담아요.
  distractorsKo: ['향후 재수술을 위해 제조사를 기록하세요.', '향후 수술 일정을 위해 제조사를 기록하세요.']
  blank: manufacturer ← ['surgeon', 'manufacturer', 'anesthetist', 'pharmacist']
  decoy: for future lab work
    decoy@0: for future lab work the manufacturer for future imaging.
    decoy@1: Note for future lab work for future imaging.
    decoy@2: Note the manufacturer for future lab work.
검토 B가 본 옛 값:
  en: Note the manufacturer for future imaging.
  ko: 향후 영상 촬영을 위해 제조사를 기록하세요.
  chunks: Note the manufacturer / for future / imaging / .
  goal: 2 · tag: 제조사 기록 · icon: pencil
  why: for + 명사로 기록하는 이유를 짧게 붙여요. future imaging은 나중 촬영 때 기기 정보가 필요하다는 뜻을 담아요.
  distractorsKo: ['향후 재수술을 위해 제조사를 기록하세요.', '향후 수술 일정을 위해 제조사를 기록하세요.']
  blank: manufacturer ← ['surgeon', 'manufacturer', 'anesthetist', 'pharmacist']
  decoy: billing

### 10.4 — 바뀐 필드: chunks
지금:
  en: I'll chart the implant size for the permanent record.
  ko: 이식물 크기를 영구 기록에 남길게요.
  chunks: I'll / chart / the implant size / for the permanent record / .
  goal: 2 · tag: 크기 기록 · icon: pencil
  why: chart는 명사지만 동사로 "기록하다"라는 뜻이에요. for the permanent record로 나중에도 찾아볼 수 있게 남긴다는 목적을 말해요.
  distractorsKo: ['이식물 크기는 영구 서류에도 나와요.', '이식물 크기를 영구 기록에 남길 칸을 열게요.']
  blank: size ← ['color', 'size', 'price', 'weight']
  decoy: the implant brand
    decoy@0: the implant brand chart the implant size for the permanent record.
    decoy@1: I'll the implant brand the implant size for the permanent record.
    decoy@2: I'll chart the implant brand for the permanent record.
    decoy@3: I'll chart the implant size the implant brand.
검토 B가 본 옛 값:
  en: I'll chart the implant size for the permanent record.
  ko: 이식물 크기를 영구 기록에 남길게요.
  chunks: I'll chart / the implant size / for the permanent / record / .
  goal: 2 · tag: 크기 기록 · icon: pencil
  why: chart는 명사지만 동사로 "기록하다"라는 뜻이에요. for the permanent record로 나중에도 찾아볼 수 있게 남긴다는 목적을 말해요.
  distractorsKo: ['이식물 크기는 영구 서류에도 나와요.', '이식물 크기를 영구 기록에 남길 칸을 열게요.']
  blank: size ← ['color', 'size', 'price', 'weight']
  decoy: the implant brand

## 11. 계수·검체 결과 인계
- persona: Chris Dawson (순회간호사) · role: colleague
- tagline: Counts are correct and here's how the specimens were sent.
- brief: 계수 결과와 검체 처리 내용을 인계하세요.
- goals: ['계수 결과를 인계하고 확인한다', '검체 처리와 라벨을 대조한다']
- keyPhrases: ['Final count is correct, times two.', 'The specimen went to pathology, labeled and logged.', 'Confirm the specimen requisition matches.']

### 11.3 — 바뀐 필드: chunks
지금:
  en: We counted the sponges and needles twice.
  ko: 거즈와 바늘을 두 번 세었어요.
  chunks: We counted / the sponges and needles / twice / .
  goal: 1 · tag: 계수 완료 · icon: check
  why: We counted는 팀이 함께 했다는 느낌의 과거형이에요. twice로 한 번이 아니라 두 번 확인했다는 점을 문장 끝에 둬요.
  distractorsKo: ['거즈와 바늘을 세 번 세었어요.', '거즈와 바늘을 따로 세었어요.']
  blank: twice ← ['once', 'twice', 'daily', 'slowly']
  decoy: and towels twice
    decoy@0: and towels twice the sponges and needles twice.
    decoy@1: We counted and towels twice twice.
    decoy@2: We counted the sponges and needles and towels twice.
검토 B가 본 옛 값:
  en: We counted the sponges and needles twice.
  ko: 거즈와 바늘을 두 번 세었어요.
  chunks: We counted / the sponges / and needles twice / .
  goal: 1 · tag: 계수 완료 · icon: check
  why: We counted는 팀이 함께 했다는 느낌의 과거형이에요. twice로 한 번이 아니라 두 번 확인했다는 점을 문장 끝에 둬요.
  distractorsKo: ['거즈와 바늘을 세 번 세었어요.', '거즈와 바늘을 따로 세었어요.']
  blank: twice ← ['once', 'twice', 'daily', 'slowly']
  decoy: and towels twice

## 12. 통역 통한 인계 확인
- persona: Emily Ross (순회간호사) · role: colleague
- tagline: Let's use the interpreter to confirm the handoff details with the patient.
- brief: 통역을 통해 인계 정보를 환자와 확인하세요.
- goals: ['통역을 통해 정보를 환자와 확인한다', '환자의 되읽기로 이해를 검증한다']
- keyPhrases: ["Let's get the interpreter on the line.", 'Ask her to confirm the surgery and site.', 'Have her repeat it back through the interpreter.']

### 12.3 — 바뀐 필드: ko, chunks, distractorsKo
지금:
  en: Let the interpreter know we need her allergy history too.
  ko: 알레르기 이력도 필요하다고 통역사에게 알려 주세요.
  chunks: Let the interpreter know / we need / her allergy history / too / .
  goal: 1 · tag: 통역사 안내 · icon: speaker
  why: Let ~ know는 알려 달라는 부드러운 부탁이에요. we need her allergy history too로 무엇이 더 필요한지 한 번에 말해요.
  distractorsKo: ['알레르기 이력도 필요한 이유를 통역사에게 알려 주세요.', '알레르기 이력도 급하다고 통역사에게 알려 주세요.']
  blank: allergy ← ['employment', 'travel', 'vaccine', 'allergy']
  decoy: her phone number
    decoy@0: her phone number we need her allergy history too.
    decoy@1: Let the interpreter know her phone number her allergy history too.
    decoy@2: Let the interpreter know we need her phone number too.
    decoy@3: Let the interpreter know we need her allergy history her phone number.
검토 B가 본 옛 값:
  en: Let the interpreter know we need her allergy history too.
  ko: 통역사에게도 알레르기 이력이 필요하다고 알려 주세요.
  chunks: Let the interpreter / know we need / her allergy history / too / .
  goal: 1 · tag: 통역사 안내 · icon: speaker
  why: Let ~ know는 알려 달라는 부드러운 부탁이에요. we need her allergy history too로 무엇이 더 필요한지 한 번에 말해요.
  distractorsKo: ['통역사에게도 알레르기 이력이 필요한 이유를 알려 주세요.', '통역사에게도 알레르기 이력이 급하다고 알려 주세요.']
  blank: allergy ← ['employment', 'travel', 'vaccine', 'allergy']
  decoy: her phone number

## 14. 다과 인계 우선순위
- persona: Diane Park (OR 차지널스) · role: colleague
- tagline: We've got several handoffs stacking up, let's prioritize the unstable one first.
- brief: 여러 인계가 겹칠 때 우선순위를 정하세요.
- goals: ['인계의 긴급도에 따라 순서를 정한다', '업무를 분산해 안전을 지킨다']
- keyPhrases: ["The unstable patient's handoff goes first.", "Let's stagger these so nothing gets rushed.", 'Who can take the routine transfer?']

### 14.0 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: The unstable patient's handoff goes first.
  ko: 불안정한 환자의 인계가 먼저예요.
  chunks: The unstable patient's handoff / goes / first / .
  goal: 1 · tag: 우선순위 · icon: siren
  why: goes first는 순서를 못 박는 짧은 규칙 표현이에요. 소유격 The unstable patient's로 누구의 인계인지 밝히고 가장 급한 사람을 앞에 세워요.
  distractorsKo: ['불안정한 환자의 인계가 길어요.', '불안정한 환자의 인계는 침상 옆에서 해요.']
  blank: handoff ← ['discharge', 'admission', 'billing', 'handoff']
  decoy: on paper
    decoy@0: on paper goes first.
    decoy@1: The unstable patient's handoff on paper first.
    decoy@2: The unstable patient's handoff goes on paper.
검토 B가 본 옛 값:
  en: The unstable patient's handoff goes first.
  ko: 불안정한 환자의 인계가 먼저예요.
  chunks: The unstable patient's / handoff / goes first / .
  goal: 1 · tag: 우선순위 · icon: siren
  why: goes first는 순서를 못 박는 짧은 규칙 표현이에요. 소유격 The unstable patient's로 누구의 인계인지 밝히고 가장 급한 사람을 앞에 세워요.
  distractorsKo: ['불안정한 환자의 인계가 길어요.', '불안정한 환자의 인계는 침상 옆에서 해요.']
  blank: handoff ← ['discharge', 'admission', 'billing', 'handoff']
  decoy: is on paper

### 14.2 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: Who can take the routine transfer?
  ko: 일반 전동은 누가 맡을 수 있나요?
  chunks: Who / can take / the routine transfer / ?
  goal: 2 · tag: 업무 분담 · icon: handshake2
  why: Who can take ~?는 일을 나눌 사람을 찾는 질문이에요. routine transfer로 급하지 않은 일이라는 점을 밝혀 급한 환자에게 집중하게 해요.
  distractorsKo: ['일반 전동은 언제 맡을 수 있나요?', '일반 전동은 어디서 맡을 수 있나요?']
  blank: take ← ['cancel', 'take', 'bill', 'insure']
  decoy: the routine discharge
    decoy@0: the routine discharge can take the routine transfer?
    decoy@1: Who the routine discharge the routine transfer?
    decoy@2: Who can take the routine discharge?
검토 B가 본 옛 값:
  en: Who can take the routine transfer?
  ko: 일반 전동은 누가 맡을 수 있나요?
  chunks: Who can take / the routine / transfer / ?
  goal: 2 · tag: 업무 분담 · icon: handshake2
  why: Who can take ~?는 일을 나눌 사람을 찾는 질문이에요. routine transfer로 급하지 않은 일이라는 점을 밝혀 급한 환자에게 집중하게 해요.
  distractorsKo: ['일반 전동은 언제 맡을 수 있나요?', '일반 전동은 어디서 맡을 수 있나요?']
  blank: take ← ['cancel', 'take', 'bill', 'insure']
  decoy: discharge

### 14.3 — 바뀐 필드: chunks
지금:
  en: The most unstable patient's report goes first, always.
  ko: 가장 불안정한 환자의 보고가 항상 먼저예요.
  chunks: The most unstable patient's report / goes / first / , always / .
  goal: 1 · tag: 우선 원칙 · icon: siren
  why: most + 형용사로 가장 위험한 사람을 지목해요. always가 예외 없는 원칙이라는 점을 마지막에 못 박아요.
  distractorsKo: ['가장 불안정한 환자의 보고가 항상 길어요.', '가장 불안정한 환자의 보고는 항상 따로 해요.']
  blank: report ← ['report', 'discharge', 'bath', 'billing']
  decoy: , alphabetically
    decoy@0: , alphabetically goes first, always.
    decoy@1: The most unstable patient's report, alphabetically first, always.
    decoy@2: The most unstable patient's report goes, alphabetically, always.
    decoy@3: The most unstable patient's report goes first, alphabetically.
검토 B가 본 옛 값:
  en: The most unstable patient's report goes first, always.
  ko: 가장 불안정한 환자의 보고가 항상 먼저예요.
  chunks: The most unstable / patient's report / goes first / , always / .
  goal: 1 · tag: 우선 원칙 · icon: siren
  why: most + 형용사로 가장 위험한 사람을 지목해요. always가 예외 없는 원칙이라는 점을 마지막에 못 박아요.
  distractorsKo: ['가장 불안정한 환자의 보고가 항상 길어요.', '가장 불안정한 환자의 보고는 항상 따로 해요.']
  blank: report ← ['report', 'discharge', 'bath', 'billing']
  decoy: , alphabetically

## 15. 응급 이송 신속 인계
- persona: Alan Reeves (ICU 간호사) · role: colleague
- tagline: This is an emergency transfer, let me give you a fast focused SBAR to the ICU.
- brief: 응급 이송 상황에서 신속하게 핵심만 인계하세요.
- goals: ['응급 상황의 핵심만 신속히 인계한다', '중요 항목을 되읽어 확인한다']
- keyPhrases: ['Situation, unstable post-op, heading to the ICU now.', 'Active drips, secured airway, two units hung.', 'Read back the critical items only.']

### 15.1 (keyPhrase) — 바뀐 필드: ko, distractorsKo
지금:
  en: Active drips, secured airway, two units hung.
  ko: 점적 약물이 들어가고 있고, 기도는 확보됐고, 혈액 두 팩을 걸었어요.
  chunks: Active drips / , secured airway / , two units hung / .
  goal: 1 · tag: 상태 요약 · icon: monitor
  why: 명사구를 쉼표로 이어 말하는 압축 인계예요. drips, airway, units를 한 줄씩 짧게 세워 급한 이송 중에도 놓치지 않게 해요.
  distractorsKo: ['점적 약물이 들어가고 있고, 기도는 확보됐고, 혈액 두 팩을 기다리고 있어요.', '수혈 중인 환자는 이송하는 동안에도 활력징후를 자주 재요.']
  blank: airway ← ['drain', 'wound', 'limb', 'airway']
  decoy: two lines open
    decoy@0: two lines open, secured airway, two units hung.
    decoy@1: Active drips two lines open, two units hung.
    decoy@2: Active drips, secured airway two lines open.
검토 B가 본 옛 값:
  en: Active drips, secured airway, two units hung.
  ko: 투여 중인 약물이 있고, 기도를 확보했고, 두 팩이 걸려 있어요.
  chunks: Active drips / , secured airway / , two units hung / .
  goal: 1 · tag: 상태 요약 · icon: monitor
  why: 명사구를 쉼표로 이어 말하는 압축 인계예요. drips, airway, units를 한 줄씩 짧게 세워 급한 이송 중에도 놓치지 않게 해요.
  distractorsKo: ['투여 중인 약물이 있고, 기도를 확보했고, 두 팩을 기다리고 있어요.', '수혈 중인 환자는 이송하는 동안에도 활력징후를 자주 재요.']
  blank: airway ← ['drain', 'wound', 'limb', 'airway']
  decoy: two lines open

### 15.4 — 바뀐 필드: en, ko, chunks, tag, why, decoy, distractorsKo, blank
지금:
  en: Confirm the critical drips now, and we'll cover the rest at the bedside.
  ko: 지금은 중요한 약물만 확인하고, 나머지는 침상에서 이어서 넘길게요.
  chunks: Confirm / the critical drips now / , and we'll cover / the rest / at the bedside / .
  goal: 2 · tag: 핵심 먼저 · icon: check
  why: now와 at the bedside로 중요한 약물은 지금, 나머지는 침상에서라고 때와 자리를 나눠 말해요. we'll cover로 나머지를 빠뜨리지 않고 이어 넘기겠다는 뜻을 전해요.
  distractorsKo: ['지금은 중요한 약물만 확인하고, 나머지는 이송하는 동안 이어서 넘길게요.', '중요한 약물의 이름과 농도는 펌프에 붙은 라벨로도 바로 확인돼요.']
  blank: bedside ← ['bedside', 'pharmacy', 'laundry', 'lobby']
  decoy: with the family
    decoy@0: with the family the critical drips now, and we'll cover the rest at the bedside.
    decoy@1: Confirm with the family, and we'll cover the rest at the bedside.
    decoy@2: Confirm the critical drips now with the family the rest at the bedside.
    decoy@3: Confirm the critical drips now, and we'll cover with the family at the bedside.
    decoy@4: Confirm the critical drips now, and we'll cover the rest with the family.
검토 B가 본 옛 값:
  en: Just confirm the critical drips, skip the rest for now.
  ko: 지금은 중요한 약물만 확인하고 나머지는 넘어가요.
  chunks: Just confirm / the critical drips / , skip the rest / for now / .
  goal: 2 · tag: 핵심만 · icon: check
  why: Just가 범위를 critical drips로 좁혀요. skip the rest for now는 나머지는 지금 하지 않는다는 뜻이라 급할 때 우선순위를 말해요.
  distractorsKo: ['지금은 중요한 약물만 확인하고 나머지는 모아 둬요.', '중요한 약물은 펌프에 붙은 라벨로 바로 확인돼요.']
  blank: skip ← ['skip', 'count', 'bag', 'tag']
  decoy: , label the rest

### order 15 — 바뀜
지금: ko 응급 이송 신속 인계 4문장 순서 · why 상황을 짧게 알리고, 약물·기도·혈액 상태를 말한 뒤, 그것들을 단 채 바로 이동하고, 이동하는 동안 그 중요한 항목만 되읽게 해요. those running·On the way·those critical items가 앞 줄에 매여요.
  - Situation, unstable post-op, heading to the ICU now. | 상황: 불안정한 수술 후 환자, 지금 중환자실로 이동해요 | 상황
  - Active drips, secured airway, two units hung. | 점적 약물이 들어가고 있고, 기도는 확보됐고, 혈액 두 팩을 걸었어요 | 상태
  - With those running, we're moving now, not later. | 그것들을 단 채 나중이 아니라 지금 바로 이동해요 | 이동
  - On the way, read back those critical items only. | 이동하는 동안 그 중요한 항목만 되읽어 주세요 | 복창
검토 B가 본 옛 order:
  - Situation, unstable post-op, heading to the ICU now. | 상황: 불안정한 수술 후 환자, 지금 중환자실로 이동해요
  - Active drips, secured airway, two units hung. | 투여 중인 약물이 있고, 기도를 확보했고, 두 팩이 걸려 있어요
  - With those running, we're moving now, not later. | 그것들을 단 채 나중이 아니라 지금 바로 이동해요
  - On the way, read back those critical items only. | 이동하는 동안 그 중요한 항목만 되읽어 주세요

## 16. 불안정 환자 인계
- persona: Karen Wells (ICU 간호사) · role: colleague
- tagline: She's still unstable, so let's do this handoff carefully at the bedside together.
- brief: 불안정한 환자를 신중하게 인계하세요.
- goals: ['불안정한 상태를 상세히 공유한다', '안전이 확보될 때까지 함께 관리한다']
- keyPhrases: ["Her pressure's labile, keep the pressor titrating.", "Let's not disconnect anything mid-report.", "I'll stay until you're comfortable with her."]

### 16.2 (keyPhrase) — 바뀐 필드: ko, distractorsKo
지금:
  en: I'll stay until you're comfortable with her.
  ko: 선생님이 이 환자를 맡는 게 괜찮아질 때까지 곁에 있을게요.
  chunks: I'll stay / until you're comfortable / with her / .
  goal: 2 · tag: 곁 지킴 · icon: handshake2
  why: I'll stay는 떠나지 않고 곁에 있겠다는 약속이에요. until you're comfortable로 받는 사람이 준비될 때까지라는 끝 조건을 줘요.
  distractorsKo: ['이 환자에 대해 질문할 게 있으면 언제든 저에게 물어보세요.', '선생님이 이 환자를 맡고 퇴근할 때까지 곁에 있을게요.']
  blank: comfortable ← ['comfortable', 'impatient', 'bored', 'frustrated']
  decoy: until you're back
    decoy@0: until you're back until you're comfortable with her.
    decoy@1: I'll stay until you're back with her.
    decoy@2: I'll stay until you're comfortable until you're back.
검토 B가 본 옛 값:
  en: I'll stay until you're comfortable with her.
  ko: 당신이 편안해질 때까지 함께 있을게요.
  chunks: I'll stay / until you're comfortable / with her / .
  goal: 2 · tag: 곁 지킴 · icon: handshake2
  why: I'll stay는 떠나지 않고 곁에 있겠다는 약속이에요. until you're comfortable로 받는 사람이 준비될 때까지라는 끝 조건을 줘요.
  distractorsKo: ['질문할 게 있으면 언제든 물어보세요.', '당신이 퇴근할 때까지 함께 있을게요.']
  blank: comfortable ← ['comfortable', 'impatient', 'bored', 'frustrated']
  decoy: until you're back

### 16.3 — 바뀐 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Keep titrating the pressor to the ordered goal.
  ko: 승압제는 오더된 목표에 맞춰 계속 조절하세요.
  chunks: Keep titrating / the pressor / to the ordered goal / .
  goal: 1 · tag: 조절 지속 · icon: pill
  why: to the ordered goal로 조절의 기준이 오더에 정해진 목표라고 밝혀요. Keep titrating은 하던 조절을 이어 가라는 명령형이에요.
  distractorsKo: ['혈압 목표는 환자마다 오더가 달라요.', '승압제는 펌프로 천천히 조절하는 약이에요.']
  blank: ordered ← ['typical', 'ordered', 'average', 'minimal']
  decoy: to the family
    decoy@0: to the family the pressor to the ordered goal.
    decoy@1: Keep titrating to the family to the ordered goal.
    decoy@2: Keep titrating the pressor to the family.
검토 B가 본 옛 값:
  en: Keep titrating the pressor until her pressure's stable.
  ko: 혈압이 안정될 때까지 승압제를 계속 조절하세요.
  chunks: Keep titrating / the pressor / until her pressure's stable / .
  goal: 1 · tag: 조절 지속 · icon: pill
  why: until + 절은 계속할 기간의 끝을 정해요. her pressure's stable이라는 목표 상태가 곧 멈추는 기준이 돼요.
  distractorsKo: ['혈압이 안정되는 시간은 환자마다 달라요.', '승압제는 펌프로 천천히 조절하는 약이에요.']
  blank: until ← ['since', 'until', 'though', 'because']
  decoy: on the pump

### 16.4 — 바뀐 필드: ko, distractorsKo
지금:
  en: Don't disconnect any lines while she's this unstable.
  ko: 이렇게 불안정한 동안에는 어떤 라인도 분리하지 마세요.
  chunks: Don't disconnect / any lines / while she's this unstable / .
  goal: 2 · tag: 라인 유지 · icon: lock
  why: Don't는 금지를 가장 직접 말하는 명령형이에요. while she's this unstable로 금지가 유효한 기간을 정해 줘요.
  distractorsKo: ['라인마다 무엇이 들어가는지 이름표를 붙여요.', '이렇게 불안정한 동안에는 어떤 라인도 꺾지 마세요.']
  blank: lines ← ['calls', 'lines', 'chargers', 'speakers']
  decoy: any chairs
    decoy@0: any chairs any lines while she's this unstable.
    decoy@1: Don't disconnect any chairs while she's this unstable.
    decoy@2: Don't disconnect any lines any chairs.
검토 B가 본 옛 값:
  en: Don't disconnect any lines while she's this unstable.
  ko: 이렇게 불안정한 동안에는 라인을 빼지 마세요.
  chunks: Don't disconnect / any lines / while she's this unstable / .
  goal: 2 · tag: 라인 유지 · icon: lock
  why: Don't는 금지를 가장 직접 말하는 명령형이에요. while she's this unstable로 금지가 유효한 기간을 정해 줘요.
  distractorsKo: ['라인마다 무엇이 들어가는지 이름표를 붙여요.', '이렇게 불안정한 동안에는 라인을 꺾지 마세요.']
  blank: lines ← ['calls', 'lines', 'chargers', 'speakers']
  decoy: any chairs

### order 16 — 바뀜
지금: ko 불안정 환자 인계 4문장 순서 · why 혈압이 흔들리니 승압제 조절을 계속하라고 하고, 그래서 인계 중 연결을 건드리지 말자고 하고, 받는 사람이 편해질 때까지 곁에 있겠다고 하고, 편해지면 조절을 넘기는 순서예요. So, When이 앞뒤를 잡아 줘요.
  - Her pressure's labile, keep the pressor titrating. | 혈압이 불안정하게 변동하니 승압제를 계속 조절하세요 | 지시
  - So let's not disconnect anything mid-report. | 그러니 인계 도중에는 아무것도 연결 해제하지 맙시다 | 금지
  - While we do that, I'll stay until you're comfortable with her. | 그러는 동안 선생님이 이 환자를 맡는 게 괜찮아질 때까지 곁에 있을게요 | 곁 지킴
  - When you're comfortable, you take over the titration. | 괜찮아지면 승압제 조절은 선생님이 이어받아요 | 인수
검토 B가 본 옛 order:
  - Her pressure's labile, keep the pressor titrating. | 혈압이 불안정하게 변동하니 승압제를 계속 조절하세요
  - So let's not disconnect anything mid-report. | 그러니 인계 도중에는 아무것도 연결 해제하지 맙시다
  - While we do that, I'll stay until you're comfortable with her. | 그러는 동안 당신이 편안해질 때까지 함께 있을게요
  - When you're comfortable, you take over the titration. | 편안해지면 승압제 조절은 당신이 이어받아요

## 17. 인계 오류 환자 위험
- persona: Steven Marsh (PACU 간호사) · role: colleague
- tagline: The handoff I got doesn't match the chart, we need to stop and reconcile this.
- brief: 인계 오류로 인한 환자 위험을 차단하세요.
- goals: ['인계와 기록의 불일치를 발견한다', '대조로 오류를 바로잡아 위험을 차단한다']
- keyPhrases: ['What you told me conflicts with her orders.', "We can't proceed on mismatched information.", "Let's reconcile the chart before anything else."]

### 17.1 (keyPhrase) — 바뀐 필드: chunks, decoy
지금:
  en: We can't proceed on mismatched information.
  ko: 정보가 불일치하는 상태로는 진행할 수 없어요.
  chunks: We / can't proceed / on mismatched information / .
  goal: 2 · tag: 진행 불가 · icon: siren
  why: can't proceed는 진행할 수 없다는 단호한 한계 표현이에요. on mismatched information으로 어떤 상태에서 멈추는지 이유를 달아요.
  distractorsKo: ['정보가 불완전한 상태로는 진행할 수 없어요.', '정보가 맞지 않으면 받는 쪽이 그 자리에서 먼저 짚어요.']
  blank: mismatched ← ['handwritten', 'verbal', 'printed', 'mismatched']
  decoy: on old information
    decoy@0: on old information can't proceed on mismatched information.
    decoy@1: We on old information on mismatched information.
    decoy@2: We can't proceed on old information.
검토 B가 본 옛 값:
  en: We can't proceed on mismatched information.
  ko: 정보가 불일치하는 상태로는 진행할 수 없어요.
  chunks: We can't proceed / on mismatched / information / .
  goal: 2 · tag: 진행 불가 · icon: siren
  why: can't proceed는 진행할 수 없다는 단호한 한계 표현이에요. on mismatched information으로 어떤 상태에서 멈추는지 이유를 달아요.
  distractorsKo: ['정보가 불완전한 상태로는 진행할 수 없어요.', '정보가 맞지 않으면 받는 쪽이 그 자리에서 먼저 짚어요.']
  blank: mismatched ← ['handwritten', 'verbal', 'printed', 'mismatched']
  decoy: on old

### 17.3 — 바뀐 필드: ko, distractorsKo
지금:
  en: Her chart says one thing and you're telling me another.
  ko: 차트에는 이렇게 적혀 있는데 다르게 말씀하시네요.
  chunks: Her chart says / one thing / and you're telling me / another / .
  goal: 1 · tag: 불일치 표현 · icon: magnify
  why: one thing ... another는 서로 다른 둘을 대비하는 짝이에요. 상대를 탓하지 않고 두 기록이 어긋난 사실만 차분히 짚어요.
  distractorsKo: ['차트에는 이렇게 적혀 있는데 이미 말씀하셨네요.', '차트와 말이 서로 다를 때는 두 내용을 다 메모해 둬요.']
  blank: another ← ['nothing', 'everything', 'another', 'twice']
  decoy: nothing
    decoy@0: nothing one thing and you're telling me another.
    decoy@1: Her chart says nothing and you're telling me another.
    decoy@2: Her chart says one thing nothing another.
    decoy@3: Her chart says one thing and you're telling me nothing.
검토 B가 본 옛 값:
  en: Her chart says one thing and you're telling me another.
  ko: 차트에는 다르게 적혀 있는데 다르게 말씀하시네요.
  chunks: Her chart says / one thing / and you're telling me / another / .
  goal: 1 · tag: 불일치 표현 · icon: magnify
  why: one thing ... another는 서로 다른 둘을 대비하는 짝이에요. 상대를 탓하지 않고 두 기록이 어긋난 사실만 차분히 짚어요.
  distractorsKo: ['차트에는 다르게 적혀 있는데 이미 말씀하셨네요.', '차트와 말이 서로 다를 때는 두 내용을 다 메모해 둬요.']
  blank: another ← ['nothing', 'everything', 'another', 'twice']
  decoy: nothing

## 18. 술중 합병증 인계
- persona: Angela Ford (PACU 간호사) · role: colleague
- tagline: There was a complication during the case, let me hand off exactly what happened.
- brief: 술중 합병증을 다음 팀에 정확히 인계하세요.
- goals: ['합병증의 경과와 처치를 정확히 인계한다', '재발 관찰 지점을 명확히 전달한다']
- keyPhrases: ['We had significant bleeding that we controlled.', "Here's what we did and the response.", 'Watch closely for signs it recurs.']

### 18.0 (keyPhrase) — 바뀐 필드: ko, distractorsKo
지금:
  en: We had significant bleeding that we controlled.
  ko: 상당한 출혈이 있었지만 조절했어요.
  chunks: We had / significant bleeding / that we controlled / .
  goal: 1 · tag: 출혈 보고 · icon: scalpel
  why: had significant bleeding처럼 had + 명사로 있었던 일을 담담히 말해요. that we controlled로 조절했다는 결과를 바로 붙여 안심할 근거를 줘요.
  distractorsKo: ['상당한 출혈이 있었고 아직 조절 중이에요.', '상당한 출혈은 처음부터 계속 봤어요.']
  blank: significant ← ['significant', 'occasional', 'irregular', 'superficial']
  decoy: that we noted
    decoy@0: that we noted significant bleeding that we controlled.
    decoy@1: We had that we noted that we controlled.
    decoy@2: We had significant bleeding that we noted.
검토 B가 본 옛 값:
  en: We had significant bleeding that we controlled.
  ko: 출혈이 심했지만 조절했어요.
  chunks: We had / significant bleeding / that we controlled / .
  goal: 1 · tag: 출혈 보고 · icon: scalpel
  why: had significant bleeding처럼 had + 명사로 있었던 일을 담담히 말해요. that we controlled로 조절했다는 결과를 바로 붙여 안심할 근거를 줘요.
  distractorsKo: ['출혈이 심했고 아직 조절 중이에요.', '출혈은 처음부터 계속 봤어요.']
  blank: significant ← ['significant', 'occasional', 'irregular', 'superficial']
  decoy: that we noted

### 18.1 (keyPhrase) — 바뀐 필드: ko, distractorsKo
지금:
  en: Here's what we did and the response.
  ko: 저희가 한 처치와 그에 대한 반응이에요.
  chunks: Here's / what we did / and the response / .
  goal: 1 · tag: 조치 요약 · icon: board
  why: Here's ~로 건네듯 소개해 지금부터 정리해 준다고 알려요. what we did and the response처럼 한 일과 환자 반응을 짝으로 묶어요.
  distractorsKo: ['저희가 한 처치와 그 시각이에요.', '저희가 한 처치와 그에 대한 이유예요.']
  blank: response ← ['response', 'reason', 'rate', 'paperwork']
  decoy: and the cost
    decoy@0: and the cost what we did and the response.
    decoy@1: Here's and the cost and the response.
    decoy@2: Here's what we did and the cost.
검토 B가 본 옛 값:
  en: Here's what we did and the response.
  ko: 저희가 한 일과 그 대응이에요.
  chunks: Here's / what we did / and the response / .
  goal: 1 · tag: 조치 요약 · icon: board
  why: Here's ~로 건네듯 소개해 지금부터 정리해 준다고 알려요. what we did and the response처럼 한 일과 환자 반응을 짝으로 묶어요.
  distractorsKo: ['저희가 한 일과 그 시각이에요.', '저희가 한 일과 그 이유예요.']
  blank: response ← ['response', 'reason', 'rate', 'paperwork']
  decoy: and the cost

### 18.4 — 바뀐 필드: chunks
지금:
  en: Tell the next nurse exactly what to watch for.
  ko: 다음 간호사에게 무엇을 지켜봐야 하는지 정확히 말해 주세요.
  chunks: Tell the next nurse / exactly / what / to watch for / .
  goal: 2 · tag: 다음 팀 전달 · icon: speech
  why: Tell + 사람 + what to ...는 무엇을 해야 하는지 알려 주라는 명령 틀이에요. exactly로 막연히가 아니라 구체적으로 말하라고 요구해요.
  distractorsKo: ['다음 간호사에게 무엇을 지켜봐야 하는지 침상 옆에서 말해 주세요.', '지켜볼 징후는 배액량과 혈압, 맥박의 변화 같은 것들이에요.']
  blank: exactly ← ['exactly', 'vaguely', 'quietly', 'slowly']
  decoy: again
    decoy@0: again exactly what to watch for.
    decoy@1: Tell the next nurse again what to watch for.
    decoy@2: Tell the next nurse exactly again to watch for.
    decoy@3: Tell the next nurse exactly what again.
검토 B가 본 옛 값:
  en: Tell the next nurse exactly what to watch for.
  ko: 다음 간호사에게 무엇을 지켜봐야 하는지 정확히 말해 주세요.
  chunks: Tell the next nurse / exactly / what to watch / for / .
  goal: 2 · tag: 다음 팀 전달 · icon: speech
  why: Tell + 사람 + what to ...는 무엇을 해야 하는지 알려 주라는 명령 틀이에요. exactly로 막연히가 아니라 구체적으로 말하라고 요구해요.
  distractorsKo: ['다음 간호사에게 무엇을 지켜봐야 하는지 침상 옆에서 말해 주세요.', '지켜볼 징후는 배액량과 혈압, 맥박의 변화 같은 것들이에요.']
  blank: exactly ← ['exactly', 'vaguely', 'quietly', 'slowly']
  decoy: again

### order 18 — 바뀜
지금: ko 술중 합병증 인계 4문장 순서 · why 출혈이 있었다고 알리고, 그에 대한 조치와 반응을 말하고, 재발 징후를 지켜보라고 하고, 그 징후를 다음 간호사에게 정확히 전하라고 하는 순서예요. it, those signs가 앞 줄을 가리켜요.
  - We had significant bleeding that we controlled. | 상당한 출혈이 있었지만 조절했어요 | 경과
  - Here's what we did about it and the response. | 그에 대해 저희가 한 처치와 그 반응이에요 | 조치
  - Given the response, watch closely for signs it recurs. | 그 반응을 감안해 재발 징후가 있는지 자세히 지켜보세요 | 관찰
  - Tell the next nurse exactly what you just heard about those signs. | 그 징후에 대해 방금 들은 것을 다음 간호사에게 정확히 말해 주세요 | 전달
검토 B가 본 옛 order:
  - We had significant bleeding that we controlled. | 출혈이 심했지만 조절했어요
  - Here's what we did about it and the response. | 그에 대해 저희가 한 일과 그 대응이에요
  - Given the response, watch closely for signs it recurs. | 그 대응을 감안해 재발 징후가 있는지 자세히 지켜보세요
  - Tell the next nurse exactly what you just heard about those signs. | 그 징후에 대해 방금 들은 것을 다음 간호사에게 정확히 말해 주세요

## 19. 인계 누락 사고 대응
- persona: Diane Foster (PACU 간호사) · role: colleague
- tagline: A key detail got dropped in handoff and it affected her care, let's address it now.
- brief: 인계 누락으로 발생한 사고에 대응하세요.
- goals: ['인계 누락 사고를 인지하고 환자를 먼저 안정화한다', '사건을 보고하고 재발 방지책을 제안한다']
- keyPhrases: ["Her allergy wasn't passed along and she got the drug.", "Let's manage the patient first, then report it.", "We need a handoff process fix so this can't repeat."]

### 19.2 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: We need a handoff process fix so this can't repeat.
  ko: 이런 일이 되풀이되지 않도록 인계 절차를 고쳐야 해요.
  chunks: We need / a handoff process fix / so / this can't repeat / .
  goal: 2 · tag: 재발 방지 · icon: gear
  why: We need ~는 필요를 말하는 직접 표현이라 개선을 제안할 때 써요. so this can't repeat로 이유를 달아 비난이 아닌 시스템 문제로 만들어요.
  distractorsKo: ['이런 일이 되풀이되지 않도록 인계 절차를 점검해야 해요.', '이런 일이 되풀이되지 않도록 인계 서식을 고쳐야 해요.']
  blank: repeat ← ['repeat', 'improve', 'matter', 'count']
  decoy: a staffing review
    decoy@0: a staffing review a handoff process fix so this can't repeat.
    decoy@1: We need a staffing review so this can't repeat.
    decoy@2: We need a handoff process fix a staffing review this can't repeat.
    decoy@3: We need a handoff process fix so a staffing review.
검토 B가 본 옛 값:
  en: We need a handoff process fix so this can't repeat.
  ko: 이런 일이 되풀이되지 않도록 인계 절차를 고쳐야 해요.
  chunks: We need / a handoff process fix / so this / can't repeat / .
  goal: 2 · tag: 재발 방지 · icon: gear
  why: We need ~는 필요를 말하는 직접 표현이라 개선을 제안할 때 써요. so this can't repeat로 이유를 달아 비난이 아닌 시스템 문제로 만들어요.
  distractorsKo: ['이런 일이 되풀이되지 않도록 인계 절차를 점검해야 해요.', '이런 일이 되풀이되지 않도록 인계 서식을 고쳐야 해요.']
  blank: repeat ← ['repeat', 'improve', 'matter', 'count']
  decoy: a staffing review

### 19.4 — 바뀐 필드: chunks
지금:
  en: I'll report this so we can fix the process.
  ko: 과정을 고칠 수 있도록 이 일을 보고할게요.
  chunks: I'll report this / so / we can fix / the process / .
  goal: 2 · tag: 보고 약속 · icon: pager
  why: I'll report this는 내가 보고하겠다는 약속이에요. so we can fix the process로 보고의 목적이 비난이 아닌 개선이라는 점을 밝혀요.
  distractorsKo: ['교육을 할 수 있도록 이 일을 보고할게요.', '비용을 줄일 수 있도록 이 일을 보고할게요.']
  blank: process ← ['budget', 'process', 'printer', 'parking']
  decoy: the plan
    decoy@0: the plan so we can fix the process.
    decoy@1: I'll report this the plan we can fix the process.
    decoy@2: I'll report this so the plan the process.
    decoy@3: I'll report this so we can fix the plan.
검토 B가 본 옛 값:
  en: I'll report this so we can fix the process.
  ko: 과정을 고칠 수 있도록 이 일을 보고할게요.
  chunks: I'll report this / so we can / fix / the process / .
  goal: 2 · tag: 보고 약속 · icon: pager
  why: I'll report this는 내가 보고하겠다는 약속이에요. so we can fix the process로 보고의 목적이 비난이 아닌 개선이라는 점을 밝혀요.
  distractorsKo: ['교육을 할 수 있도록 이 일을 보고할게요.', '비용을 줄일 수 있도록 이 일을 보고할게요.']
  blank: process ← ['budget', 'process', 'printer', 'parking']
  decoy: the plan

## 20. 위기 폐쇄루프 인계
- persona: Brian Kelly (ICU 간호사) · role: colleague
- tagline: This is a critical transfer, so every item gets a read-back and a confirmation.
- brief: 위기 상황에서 폐쇄루프(closed-loop)로 인계하세요.
- goals: ['폐쇄루프 방식으로 각 항목을 확인한다', '위기 상황에서 소통 오류를 차단한다']
- keyPhrases: ["I'll say it, you read it back, I'll confirm.", 'Epi drip at ten micrograms a minute, read that back to me.', 'Nothing moves until each item is confirmed.']

### 20.0 (keyPhrase) — 바뀐 필드: decoy
지금:
  en: I'll say it, you read it back, I'll confirm.
  ko: 제가 말하면 되읽고, 제가 확인할게요.
  chunks: I'll say / it / , you read it back / , I'll confirm / .
  goal: 1 · tag: 폐쇄루프 · icon: redo
  why: 세 동작을 I'll say, you read back, I'll confirm 순서로 짧게 나열해 closed-loop의 고리를 한 줄에 보여 줘요. 같은 틀이 순서를 귀에 박아요.
  distractorsKo: ['제가 말하는 건 한 번에 하나씩이에요.', '제가 말한 건 차트에도 적어 둘게요.']
  blank: say ← ['say', 'stamp', 'fold', 'mail']
  decoy: I'll spell
    decoy@0: I'll spell it, you read it back, I'll confirm.
    decoy@1: I'll say I'll spell, you read it back, I'll confirm.
    decoy@2: I'll say it I'll spell, I'll confirm.
    decoy@3: I'll say it, you read it back I'll spell.
검토 B가 본 옛 값:
  en: I'll say it, you read it back, I'll confirm.
  ko: 제가 말하면 되읽고, 제가 확인할게요.
  chunks: I'll say / it / , you read it back / , I'll confirm / .
  goal: 1 · tag: 폐쇄루프 · icon: redo
  why: 세 동작을 I'll say, you read back, I'll confirm 순서로 짧게 나열해 closed-loop의 고리를 한 줄에 보여 줘요. 같은 틀이 순서를 귀에 박아요.
  distractorsKo: ['제가 말하는 건 한 번에 하나씩이에요.', '제가 말한 건 차트에도 적어 둘게요.']
  blank: say ← ['say', 'stamp', 'fold', 'mail']
  decoy: , I'll chart

### 20.1 (keyPhrase) — 바뀐 필드: en, ko, chunks, why, decoy, distractorsKo, blank
지금:
  en: Epi drip at ten micrograms a minute, read that back to me.
  ko: 에피 점적은 분당 10마이크로그램이에요, 되읽어 주세요.
  chunks: Epi drip / at ten micrograms a minute / , read that back / to me / .
  goal: 2 · tag: 용량 복창 · icon: redo
  why: ten micrograms a minute처럼 숫자에 단위와 시간을 함께 붙여 말해야 받는 사람이 다른 단위로 알아듣지 않아요. 이어서 read that back to me로 들은 그대로 되읽게 해 용량 확인을 닫아요.
  distractorsKo: ['에피 점적은 분당 10마이크로그램이고, 펌프로만 들어가요.', '에피 점적은 분당 10마이크로그램이고, 고위험 약이에요.']
  blank: read ← ['sew', 'glue', 'tape', 'read']
  decoy: to myself
    decoy@0: to myself at ten micrograms a minute, read that back to me.
    decoy@1: Epi drip to myself, read that back to me.
    decoy@2: Epi drip at ten micrograms a minute to myself to me.
    decoy@3: Epi drip at ten micrograms a minute, read that back to myself.
검토 B가 본 옛 값:
  en: Epi drip at ten, read that back to me.
  ko: 에피 점적은 10, 되읽어 주세요.
  chunks: Epi drip / at ten / , read that back / to me / .
  goal: 2 · tag: 용량 복창 · icon: redo
  why: Epi drip at ten처럼 약과 수치를 붙여 말하고 read that back to me로 바로 되읽게 해요. 실제 인계에서는 단위까지 함께 말해야 숫자가 헷갈리지 않아요.
  distractorsKo: ['에피 점적은 펌프로만 들어가요.', '에피는 작은 용량 차이도 크게 작용해요.']
  blank: read ← ['pass', 'bring', 'play', 'read']
  decoy: at the pump

### 20.2 (keyPhrase) — 바뀐 필드: chunks
지금:
  en: Nothing moves until each item is confirmed.
  ko: 각 항목이 확인될 때까지 아무것도 움직이지 않아요.
  chunks: Nothing moves / until / each item is confirmed / .
  goal: 1 · tag: 확인 전 정지 · icon: lock
  why: Nothing ~ until ...은 조건이 풀리기 전엔 아무것도 하지 않는다는 부정 주어 문형이에요. each item is confirmed로 항목 하나하나 확인되어야 한다는 기준을 말해요.
  distractorsKo: ['확인하는 동안에도 환자 감시는 멈추지 않아요.', '확인이 끝난 항목은 차트에 시각과 함께 남겨요.']
  blank: moves ← ['prints', 'rings', 'ships', 'moves']
  decoy: No one panics
    decoy@0: No one panics until each item is confirmed.
    decoy@1: Nothing moves No one panics each item is confirmed.
    decoy@2: Nothing moves until No one panics.
검토 B가 본 옛 값:
  en: Nothing moves until each item is confirmed.
  ko: 각 항목이 확인될 때까지 아무것도 움직이지 않아요.
  chunks: Nothing moves / until each item / is confirmed / .
  goal: 1 · tag: 확인 전 정지 · icon: lock
  why: Nothing ~ until ...은 조건이 풀리기 전엔 아무것도 하지 않는다는 부정 주어 문형이에요. each item is confirmed로 항목 하나하나 확인되어야 한다는 기준을 말해요.
  distractorsKo: ['확인하는 동안에도 환자 감시는 멈추지 않아요.', '확인이 끝난 항목은 차트에 시각과 함께 남겨요.']
  blank: moves ← ['prints', 'rings', 'ships', 'moves']
  decoy: No one panics

### 20.3 — 바뀐 필드: chunks
지금:
  en: Say each number back to me before I confirm it.
  ko: 제가 확인하기 전에 각 숫자를 저에게 다시 말해 주세요.
  chunks: Say each number / back to me / before / I confirm it / .
  goal: 2 · tag: 숫자 되말하기 · icon: redo
  why: Say ... back to me는 들은 숫자를 그대로 되말하게 하는 명령형이에요. before I confirm으로 되말하기가 내 확인보다 먼저라는 순서를 못 박아요.
  distractorsKo: ['숫자는 열다섯을 일오처럼 끊어 말해야 덜 헷갈려요.', '제가 확인하기 전에 각 숫자를 저에게 크게 말해 주세요.']
  blank: number ← ['color', 'price', 'page', 'number']
  decoy: to the family
    decoy@0: to the family back to me before I confirm it.
    decoy@1: Say each number to the family before I confirm it.
    decoy@2: Say each number back to me to the family I confirm it.
    decoy@3: Say each number back to me before to the family.
검토 B가 본 옛 값:
  en: Say each number back to me before I confirm it.
  ko: 제가 확인하기 전에 각 숫자를 저에게 다시 말해 주세요.
  chunks: Say each number / back to me / before I confirm / it / .
  goal: 2 · tag: 숫자 되말하기 · icon: redo
  why: Say ... back to me는 들은 숫자를 그대로 되말하게 하는 명령형이에요. before I confirm으로 되말하기가 내 확인보다 먼저라는 순서를 못 박아요.
  distractorsKo: ['숫자는 열다섯을 일오처럼 끊어 말해야 덜 헷갈려요.', '제가 확인하기 전에 각 숫자를 저에게 크게 말해 주세요.']
  blank: number ← ['color', 'price', 'page', 'number']
  decoy: to the family

### order 20 — 바뀜
지금: ko 위기 폐쇄루프 인계 4문장 순서 · why 방식을 먼저 알리고, 항목 하나를 말해 되읽게 한 뒤, 맞으면 확인하고, 그 항목이 닫혔으니 나머지도 닫힐 때까지 움직이지 않는다고 해요. Here's how·That matches·one item closed가 앞 줄에 매여요.
  - Here's how we do it, I'll say it, you read it back, I'll confirm. | 이렇게 해요, 제가 말하면 되읽고, 제가 확인할게요 | 방식
  - Epi drip at ten micrograms a minute, read that back to me. | 에피 점적은 분당 10마이크로그램이에요, 되읽어 주세요 | 항목
  - That matches what I said, so I confirm it. | 제가 말한 것과 맞으니 확인합니다 | 확인
  - That's one item closed; nothing moves until the rest are too. | 항목 하나가 닫혔어요, 나머지도 그렇게 될 때까지 아무것도 움직이지 않아요 | 규칙
검토 B가 본 옛 order:
  - Here's how we do it, I'll say it, you read it back, I'll confirm. | 이렇게 해요, 제가 말하면 되읽고, 제가 확인할게요
  - Epi drip at ten, read that back to me. | 에피 점적은 10, 되읽어 주세요
  - That matches what I said, so I confirm it. | 제가 말한 것과 맞으니 확인합니다
  - That's one item closed; nothing moves until the rest are too. | 항목 하나가 닫혔어요, 나머지도 그렇게 될 때까지 아무것도 움직이지 않아요

