# core-handoff-or — 리뷰 뒤에 바뀐 값 (재확인 입력)

기준: 리뷰어가 본 커밋 d311460 → 지금. 바뀐 필드만, 값만 적는다.

## 0. 수술 전 인계 수신

### 0.4 I've confirmed her name and date of birth against the chart.
- ko(지금): 이름과 생년월일을 차트와 대조해서 확인했어요. · chunks: I've confirmed / her name / and date of birth / against the chart / .
- decoy: the door sign  →  against the schedule
  - decoy@0: against the schedule her name and date of birth against the chart.
  - decoy@1: I've confirmed against the schedule and date of birth against the chart.
  - decoy@2: I've confirmed her name against the schedule against the chart.
  - decoy@3: I've confirmed her name and date of birth against the schedule.

## 4. 활력·검사 인계

### 4.1 Hemoglobin and coags are within range.
- ko(지금): 혈색소와 응고 수치가 정상 범위예요. · chunks: Hemoglobin and coags / are / within range / .
- decoy: Sodium and potassium  →  Sodium and creatinine
  - decoy@0: Sodium and creatinine are within range.
  - decoy@1: Hemoglobin and coags Sodium and creatinine within range.
  - decoy@2: Hemoglobin and coags are Sodium and creatinine.

### 4.3 Let me flag that her potassium is a little low.
- ko(지금): 칼륨 수치가 조금 낮다는 걸 표시할게요. · chunks: Let me flag / that her potassium / is / a little low / .
- decoy: was repeated  →  from yesterday
  - decoy@0: from yesterday that her potassium is a little low.
  - decoy@1: Let me flag from yesterday is a little low.
  - decoy@2: Let me flag that her potassium from yesterday a little low.
  - decoy@3: Let me flag that her potassium is from yesterday.

### 4.4 Her glucose came back a bit high, so I noted it.
- ko(지금): 혈당이 조금 높게 나와서 기록해 뒀어요. · chunks: Her glucose came back / a bit high / , so / I noted it / .
- decoy: sent it  →  I repeated it
- blank: glucose ← ['glucose', 'sodium', 'calcium', 'magnesium']  →  noted ← ['noted', 'counted', 'draped', 'scrubbed']
  - decoy@0: I repeated it a bit high, so I noted it.
  - decoy@1: Her glucose came back I repeated it, so I noted it.
  - decoy@2: Her glucose came back a bit high I repeated it I noted it.
  - decoy@3: Her glucose came back a bit high, so I repeated it.

### order 4
- 전:
  1. Her last BP was 128 over 76, heart rate 72. | 최근 혈압은 128에 76, 맥박은 72예요
  2. Along with those, her potassium is a little low. | 그와 함께 칼륨 수치가 조금 낮아요
  3. Let me flag that so the whole team sees it. | 팀 전체가 보도록 그걸 표시할게요
  4. Besides that flag, her hemoglobin and coags are within range. | 그 표시 외에 혈색소와 응고 수치는 정상 범위예요
- 지금:
  1. Her last BP was 128 over 76, heart rate 72. | 최근 혈압은 128에 76, 맥박은 72예요
  2. Along with those, her potassium is a little low. | 그와 함께 칼륨 수치가 조금 낮아요
  3. Let me flag that so the whole team sees it. | 팀 전체가 보도록 그걸 표시할게요
  4. Besides that flag, her hemoglobin and coags are within range. | 그 표시 외에 혈색소와 응고 수치는 정상 범위예요
- why(지금): 활력징후를 먼저 알리고, 그에 이어 낮은 칼륨 수치를 말하고, 그것을 표시한 뒤, 혈색소와 응고 수치는 정상 범위라고 닫는 순서예요. those, that, that flag가 앞 줄을 가리켜요.

## 5. 인계 기록 작성

### 5.4 I'll write down who gave the report and who took it.
- ko(지금): 인계한 사람과 받은 사람을 적어 둘게요. · chunks: I'll write down / who gave / the report / and who took it / .
- decoy: printed it  →  and who printed it
  - decoy@0: and who printed it who gave the report and who took it.
  - decoy@1: I'll write down and who printed it the report and who took it.
  - decoy@2: I'll write down who gave and who printed it and who took it.
  - decoy@3: I'll write down who gave the report and who printed it.

## 6. 마취팀 인계 협조

### 6.3 Let's get on the same page before we go back.
- ko(지금): 수술실에 들어가기 전에 서로 내용을 맞춰 둡시다. · chunks: Let's get / on the same page / before / we go back / .
- decoy: about the plan  →  we call the surgeon
- blank: page ← ['shift', 'floor', 'page', 'elevator']  →  page ← ['chart', 'form', 'page', 'list']
  - decoy@0: we call the surgeon on the same page before we go back.
  - decoy@1: Let's get we call the surgeon before we go back.
  - decoy@2: Let's get on the same page we call the surgeon we go back.
  - decoy@3: Let's get on the same page before we call the surgeon.

### 6.4 I'll note the plan so our records match.
- ko(지금): 서로의 기록이 일치하도록 계획을 적어 둘게요. · chunks: I'll note / the plan / so / our records match / .
- decoy: for the patient  →  the start time
- blank: records ← ['shifts', 'records', 'badges', 'uniforms']  →  records ← ['labels', 'records', 'consents', 'wristbands']
  - decoy@0: the start time the plan so our records match.
  - decoy@1: I'll note the start time so our records match.
  - decoy@2: I'll note the plan the start time our records match.
  - decoy@3: I'll note the plan so the start time.

### order 6
- 전:
  1. Let's confirm the airway plan and access together. | 기도 유지 계획과 정맥 확보를 함께 확인해요
  2. After that, tell me the rest of the anesthetic plan for my notes. | 그다음 제 기록을 위해 나머지 마취 계획을 알려 주세요
  3. I'll note the rest too, so our records match. | 기록이 일치하도록 나머지도 적어 둘게요
  4. With that written, let's get on the same page before we go back. | 적어 뒀으니 수술실에 들어가기 전에 서로 내용을 맞춰 둡시다
- 지금:
  1. Let's confirm the airway plan and access together. | 기도 유지 계획과 정맥 확보를 함께 확인해요
  2. After that, tell me the rest of the anesthetic plan for my notes. | 그다음 제 기록을 위해 나머지 마취 계획을 알려 주세요
  3. I'll note the rest too, so our records match. | 기록이 일치하도록 나머지도 적어 둘게요
  4. With that written, we're on the same page before we go back. | 적어 뒀으니 수술실에 들어가기 전에 서로 내용이 맞춰졌네요
- why(지금): 기도·정맥 확보를 함께 확인한 뒤 나머지 마취 계획을 묻고, 나머지도 적어 기록을 맞춘 다음, 수술실에 들어가기 전에 서로 내용이 맞춰졌다고 닫아요. After that·the rest too·that written이 앞 줄에 매여요.

## 7. OR→PACU 인계

### 7.4 Confirm the pain med dose and the last time given.
- ko(지금): 진통제 용량과 마지막 투여 시각을 확인하세요. · chunks: Confirm / the pain med dose / and / the last time given / .
- decoy: allergy  →  the last time charted
  - decoy@0: the last time charted the pain med dose and the last time given.
  - decoy@1: Confirm the last time charted and the last time given.
  - decoy@2: Confirm the pain med dose the last time charted the last time given.
  - decoy@3: Confirm the pain med dose and the last time charted.

## 9. 집도의 술중 소견 인계

### 9.4 I'll pass the key findings straight to the PACU nurse.
- ko(지금): 핵심 소견을 회복실 간호사에게 바로 전달할게요. · chunks: I'll pass / the key findings / straight / to the PACU nurse / .
- decoy: the front desk  →  to the front desk
  - decoy@0: to the front desk the key findings straight to the PACU nurse.
  - decoy@1: I'll pass to the front desk straight to the PACU nurse.
  - decoy@2: I'll pass the key findings to the front desk to the PACU nurse.
  - decoy@3: I'll pass the key findings straight to the front desk.

## 11. 계수·검체 결과 인계

### 11.3 We counted the sponges and needles twice.
- ko(지금): 거즈와 바늘을 두 번 세었어요. · chunks: We counted / the sponges and needles / twice / .
- decoy: and towels twice  →  out loud
  - decoy@0: out loud the sponges and needles twice.
  - decoy@1: We counted out loud twice.
  - decoy@2: We counted the sponges and needles out loud.

## 14. 다과 인계 우선순위

### 14.0 The unstable patient's handoff goes first.
- ko(지금): 불안정한 환자의 인계가 먼저예요. · chunks: The unstable patient's handoff / goes / first / .
- decoy: on paper  →  to the ICU
  - decoy@0: to the ICU goes first.
  - decoy@1: The unstable patient's handoff to the ICU first.
  - decoy@2: The unstable patient's handoff goes to the ICU.

## 15. 응급 이송 신속 인계

### 15.4 Confirm the critical drips now, and we'll cover the rest at the bedside.
- ko(지금): 지금은 중요한 약물을 확인하고, 나머지는 침상에서 이어서 넘길게요. · chunks: Confirm / the critical drips now / , and we'll cover / the rest / at the bedside / .
- ko: 지금은 중요한 약물만 확인하고, 나머지는 침상에서 이어서 넘길게요.  →  지금은 중요한 약물을 확인하고, 나머지는 침상에서 이어서 넘길게요.
- distractorsKo: ['지금은 중요한 약물만 확인하고, 나머지는 이송하는 동안 이어서 넘길게요.', '중요한 약물의 이름과 농도는 펌프에 붙은 라벨로도 바로 확인돼요.']  →  ['지금은 중요한 약물을 확인하고, 나머지는 이송하는 동안 이어서 넘길게요.', '중요한 약물의 이름과 농도는 펌프에 붙은 라벨로도 바로 확인돼요.']
- blank: bedside ← ['bedside', 'pharmacy', 'laundry', 'lobby']  →  bedside ← ['bedside', 'desk', 'doorway', 'elevator']

## 16. 불안정 환자 인계

### 16.3 Keep titrating the pressor to the ordered goal.
- ko(지금): 승압제는 오더된 목표에 맞춰 계속 조절하세요. · chunks: Keep titrating / the pressor / to the ordered goal / .
- decoy: to the family  →  on the pump
- blank: ordered ← ['typical', 'ordered', 'average', 'minimal']  →  goal ← ['form', 'goal', 'sheet', 'set']
  - decoy@0: on the pump the pressor to the ordered goal.
  - decoy@1: Keep titrating on the pump to the ordered goal.
  - decoy@2: Keep titrating the pressor on the pump.

## 20. 위기 폐쇄루프 인계

### 20.1 Epi drip at ten micrograms a minute, read that back to me.
- ko(지금): 에피 점적은 분당 10마이크로그램이에요, 저에게 되읽어 주세요. · chunks: Epi drip / at ten micrograms a minute / , read that back / to me / .
- ko: 에피 점적은 분당 10마이크로그램이에요, 되읽어 주세요.  →  에피 점적은 분당 10마이크로그램이에요, 저에게 되읽어 주세요.
- decoy: to myself  →  to the team
- blank: read ← ['sew', 'glue', 'tape', 'read']  →  read ← ['drape', 'scrub', 'gown', 'read']
  - decoy@0: to the team at ten micrograms a minute, read that back to me.
  - decoy@1: Epi drip to the team, read that back to me.
  - decoy@2: Epi drip at ten micrograms a minute to the team to me.
  - decoy@3: Epi drip at ten micrograms a minute, read that back to the team.

### order 20
- 전:
  1. Here's how we do it, I'll say it, you read it back, I'll confirm. | 이렇게 해요, 제가 말하면 되읽고, 제가 확인할게요
  2. Epi drip at ten micrograms a minute, read that back to me. | 에피 점적은 분당 10마이크로그램이에요, 되읽어 주세요
  3. That matches what I said, so I confirm it. | 제가 말한 것과 맞으니 확인합니다
  4. That's one item closed; nothing moves until the rest are too. | 항목 하나가 닫혔어요, 나머지도 그렇게 될 때까지 아무것도 움직이지 않아요
- 지금:
  1. Here's how we do it, I'll say it, you read it back, I'll confirm. | 이렇게 해요, 제가 말하면 되읽고, 제가 확인할게요
  2. Epi drip at ten micrograms a minute, read that back to me. | 에피 점적은 분당 10마이크로그램이에요, 저에게 되읽어 주세요
  3. That matches what I said, so I confirm it. | 제가 말한 것과 맞으니 확인합니다
  4. That's one item closed; nothing moves until the rest are too. | 항목 하나가 닫혔어요, 나머지도 그렇게 될 때까지 아무것도 움직이지 않아요
- why(지금): 방식을 먼저 알리고, 항목 하나를 말해 되읽게 한 뒤, 맞으면 확인하고, 그 항목이 닫혔으니 나머지도 닫힐 때까지 움직이지 않는다고 해요. Here's how·That matches·one item closed가 앞 줄에 매여요.

- 단어 w-rest: exKo 지금은 중요한 약물만 확인하고, 나머지는 침상에서 이어서 넘길게요. → 지금은 중요한 약물을 확인하고, 나머지는 침상에서 이어서 넘길게요.
- 단어 w-epi: exKo 에피 점적은 분당 10마이크로그램이에요, 되읽어 주세요. → 에피 점적은 분당 10마이크로그램이에요, 저에게 되읽어 주세요.
