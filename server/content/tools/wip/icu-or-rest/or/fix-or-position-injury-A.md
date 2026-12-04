# or-position-injury — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-position-injury.yaml`(A·B 합본). 단어 168(기준 182에서 14개 지움), 상황 21(문장 105, keyPhrase 63), 뉘앙스 63(slider 21 · context 21 · swap 21 · pair 0 · reel 0).
검사기는 이미 통과(상황 21/21, keyPhrase 63/63, 변경 목록 54건). 아래는 기계가 못 보는 것만 적었다. 대상 파일·정본·`in-or-position-injury.json`은 수정하지 않았다. 확인용 스크립트는 `_reviewA_or-position-injury_*.py`(덤프·기계 확인·대안 검증·모의 반영·tagline 대조)로만 만들었다.

표시: **[안전]** = 학습자가 그대로 따라 하면 실무에서 문제가 되는 것. **[범위]** = 간호사 업무 범위 밖(신경 손상·시력 손상·구획증후군·횡문근융해의 진단과 검사·처치 결정은 의사 몫, 수술 중 체위 변경은 집도의·마취과와 함께 정함, 간호사는 사정·즉시 보고·기록). **[사실]** = 미국 현행 지침과 다름.
**★** = 꼭 바꿀 것. **(약)** = 바꾸면 좋지만 두어도 학습이 틀어지지 않는 것. 문장 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓰고**, 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`, order 줄도 맞춘다(항목마다 적음). 문장 `ko`만 고치면 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓴다. 이 주제는 정본 tagline과 같은 문자열인 문장이 0개라, seed를 고쳐도 문장 en은 따라 바뀌지 않는다.

## 0. 판정 기준과 원문 대조(조회일 2026-12-04)

확인 수준: **원문 확인** = 지침·자료 원문(웹·PDF)을 직접 읽음. **2차 자료** = 학회 요약·뉴스 요약·검색 요약으로만 확인. **확인 못 함** = 근거를 찾지 못했거나 본문을 못 읽음 — **오류로 단정하지 않고** 유지 쪽으로 판정한다.

| # | 사실 | 판정에 쓴 내용 | 출처(URL) | 확인 수준 |
|---|---|---|---|---|
| F1 | ASA 말초신경병증 예방 실무 권고(2018, Anesthesiology 2018;128:11–26, doi 10.1097/ALN.0000000000001937) | 누운 환자의 팔 외전은 **가능하면 90°까지로 제한**. **팔 받침대 위에서는 뒤침(supination) 또는 중립**, **팔을 몸 옆에 붙일 때(tucked)는 아래팔을 중립**으로. 팔꿈치 굽힘을 피함. **비골두의 비골신경에 오래 압박이 가지 않게**. 패딩한 팔 받침대·비골두 패딩(너무 조이지 않게). 원하는 체위가 유지되는지 **수술 중 주기적으로 확인할 수 있다**(간격은 정하지 않음 — 근거로 정해진 간격이 없다는 해설도 확인). 수술 뒤 사지 신경 기능 사정, 체위 조치 기록. 위험 요인(2011판 요약): 당뇨·혈관 질환·체중 극단 | Medical Dialogues 요약 https://speciality.medicaldialogues.in/prevention-of-perioperative-peripheral-neuropathies-asa-guideline · Guideline Central 요약 https://guidelinecentral.com/guideline/8712 · 간격 해설 https://www.patientsafetysolutions.com/docs/January_2_2018_Preventing_Perioperative_Nerve_Injuries.htm | 2차 자료(원문 학술지는 열지 못함) |
| F2 | AORN 체위 지침 공개 요약(Spruce, "Back to Basics 2.0: Positioning the Patient", AORN J 2021;114(1):75–82, doi 10.1002/aorn.13442) | **몸 옆에 붙인 팔은 중립, 손바닥이 몸쪽**, 감싸는 시트는 꼭 맞되 압박원이 되지 않게. **팔 받침대는 패딩하고 매트와 같은 높이, 손바닥이 위로 오는 중립 정렬, 90° 넘지 않게**. 안전대는 무릎 위 약 2인치(손가락 기준은 없음). 발꿈치를 띄움. 지식 점검 문항: 순회간호사가 **보호되지 않은 눈을 보고 마취 담당자에게 알리고 마취 담당자가 처리**. 로봇 수술 3~4시간에 두 번째 타임아웃을 두자는 **일부 전문가 의견**, 재배치 간격은 **수술 전 허들에서 팀이 정함**(예: 다리 4시간마다), 집도의가 1시간 시점 재배치를 계획하는 문항. 쇄석위 위험: 구획증후군·횡문근융해·급성 신부전. 복와위: 눈에 직접 압박이 없는지 감시. 지식 점검 문항: **집도의가 구획증후군을 진단하고 즉시 근막절개**. 체위 사건·근접 오류는 기관 정책에 따라 보고. 회복실 간호사와 함께 고위험 환자를 파악·감시 | https://www.aorn.org/docs/default-source/aorn/essentials/positioning-the-patient/files/aorn-journal---2021---spruce---positioning-the-patient.pdf | 원문 확인(공개 요약 논문 — 지침 본문은 유료) |
| F3 | ASA 척추 수술 관련 수술 후 시력 손상 실무 권고(2019, Anesthesiology 2019;130:12–30) | 고위험 환자는 **깨어나면 시력을 사정**. **시력 손상이 우려되면 원인을 가리기 위해 안과에 긴급 협진**. 눈에 직접 압박을 피함. 눈 위치를 주기적으로 확인(간격 없음). 장시간 수술 = 4시간 초과 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9556164 | 원문 확인 |
| F4 | 수술 중 각막 찰과상 예방(아이오와대 EyeRounds 2012, UNMC 2022) | **마취 담당자가 눈꺼풀을 가로로 테이프 고정**하고 **수술 중 재확인도 마취 담당자**가 한다고 서술. 윤활 연고는 발생을 줄인다고 증명되지 않았고 논란. (검색 요약: 수술실 간호사들이 눈 보호를 마취팀 몫으로 여긴다는 질 개선 보고 — 기관마다 분담이 다름) | https://webeye.ophth.uiowa.edu/eyeforum/cases/152-perioperative-corneal-abrasions.htm · https://www.unmc.edu/newsroom/2022/11/21/preventing-corneal-abrasions-more-than-dont-rub-your-eyes | 원문 확인(기관 자료) · 분담 차이는 2차 자료 |
| F5 | 구획증후군(MSD 매뉴얼 전문가판, 2025-03 검토) | **가장 이른 증상은 소견에 비해 과도한 통증**, 구획이 팽팽하게 만져질 수 있음, 맥박은 남아 있을 수 있음. 진단은 임상 소견과 구획압 측정, 처치는 응급 근막절개 | https://www.merckmanuals.com/professional/injuries-poisoning/fractures/compartment-syndrome | 원문 확인 |
| F6 | 횡문근융해(MSD 매뉴얼 전문가판) | **진한 찻빛 소변**, 오래 움직이지 못한 것이 원인이 됨. **진단은 병력과 CK 상승의 검사 확인**, 고전적 세 징후는 10% 미만, 처치는 수액 | https://www.merckmanuals.com/professional/genitourinary-disorders/acute-kidney-injury/rhabdomyolysis | 원문 확인 |
| F7 | 간호사의 검사 시행 근거(워싱턴주 간호위원회) | **피부를 찌르는 검사는 권한 있는 의료인의 오더가 있어야** 함. 상시 오더·프로토콜이 있으면 그것이 근거. (뉴욕주 비환자특정 오더 안내도 같은 흐름) | https://nursing.wa.gov/node/918 · https://www.op.nysed.gov/professions/registered-professional-nursing/non-patient-specific-orders-and-protocols | 원문 확인(한 주) · 뉴욕주는 2차 자료 |
| F8 | 수술 환자의 척골신경병증 경과(Warner 외 1999, PubMed 9915312) | 1,502명 중 7명, 증상은 수술 2~7일 뒤 시작, 4명은 6주 안에 회복, **3명은 2년 뒤에도 증상이 남음** → "대개 좋아진다"는 환자에게 보장할 수 있는 말이 아님 | https://pubmed.ncbi.nlm.nih.gov/9915312 | 2차 자료(초록 검색 요약 — PubMed 본문 페이지는 쿠키 화면) |
| F9 | 압박 손상과 수술 시간·인계(AORN Outpatient Surgery 2024) | 수술 시간은 여러 위험 요인 중 하나, 수술실 간호사는 인계 때 피부 상태를 전함. **재평가를 몇 시간마다 하라는 고정 간격은 NPIAP·AORN 공개 자료에서 찾지 못함**. 수술실 기인 압박 손상을 48~72시간 안에 나타나는 것으로 보는 정의는 검색 요약에서만 봄 | https://www.aorn.org/outpatient-surgery/article/pressure-injury-prevention-and-treatment-essentials | 원문 확인(고정 간격 없음은 찾지 못한 결과) · 48~72시간은 2차 자료 |
| F10 | 안전대 아래 손가락 두 개 기준 | 근거 자료를 찾지 못함(F2는 위치만 적음) | — | 확인 못 함 → 5.2·5.4·order 5 줄 4는 유지 |

열지 못한 자료: ASA 학술지 원문(pubs.asahq.org → journals.lww.com 리디렉트), ASA silverchair·Guideline Central 본문·StatPearls(403), BIDMC 체위 PDF(404), PubMed 본문(쿠키 화면). 이 자료에만 기대는 판정은 하지 않았다.

**문장 판정 기준(묶음 4~11과 같음 + 이 주제 기준):**
- 전완 자세(F1·F2): **팔 받침대 위 = 뒤침 또는 중립(손바닥 위)**, **몸 옆에 붙인 팔 = 중립(손바닥이 몸쪽)**. "몸에 붙이며 뒤침"은 고치고, 조건 없이 "늘 뒤침"으로 읽히는 말은 조건을 넣는다.
- 재평가 간격(F1·F2·F9): 근거로 정해진 간격이 없다. "두 시간이 지났다"처럼 장면의 사실은 두고, "한 시간 뒤에"처럼 정해진 간격처럼 말하는 것은 바꾼다(시간 약속 전례).
- 눈 보호(F2·F4): 누가 하는지는 기관마다 다르고 대개 마취 담당자다. 순회간호사는 확인하고 알린다 → 상태 보고는 두고, 학습자가 직접 했다는 말은 바꾼다.
- 역할 경계(F3·F5·F6·F7): 진단·검사·처치 결정은 의사. 간호사는 사정하고 즉시 보고하고 기록한다. 검사(CK)는 오더·프로토콜이 있어야 보낸다. 시력 변화는 응급(F3 "긴급 협진").
- 환자에게 원인·경과를 단정하거나 결과를 보장하지 않는다(F8). 대화 상대를 3인칭으로 부르지 않는다. 지킬 수 없는 약속·시간 약속은 바꾼다.

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 2 | 소리·철자는 닮게 골랐지만 **품사가 다른 오답이 74단어**(168단어의 4할 남짓, 지울 w-tuck·w-eight를 빼면 72 — §7 표). **정답으로도 맞는 오답** 2개(incident `accident` — `an accident report`가 그대로 통함, avoid `evade` — 동의어)와 (약) 1개(escalate `elevate`). **불쾌한 오답 1개**(check `chick` — 여성 비하 속어, 묶음 10 W9·묶음 11 latex W2와 같은 오답) |
| 2 distractorsKo·다른 뜻 | 4 | 길이 위반 0, 정답의 뜻을 쓴 오답 0. 두 오답이 같은 뜻이라 정답이 드러나는 것 (약) 5(pinch·firm·offload·objective·tailor). 다른 은행 단어의 ko를 오답으로 쓴 곳 16은 지시서가 허용하는 꼴(같은 분야의 헷갈리는 말)이라 둠 |
| 3 cue | 4 | 정답 노출 0(검사기 V13). ko를 되풀이하는 cue 3(back `뒤쪽`·strength `힘`·accurate `정확한`), 뜻이 둘로 읽히는 cue 1(protect `해가 닿지 않게` — '해'가 햇빛으로 읽힘), 장면과 어긋난 cue 1(change `어제와 달라진 점` — 수술 직후 장면) — 모두 (약) |
| 4 chips·decoyChips | 5 | 168단어 전부를 (조각 + decoy)의 모든 순열로 이어 봄: 다른 경로로 정답을 만드는 조합 0. 비속어·불쾌한 조각 0(`gin`·`pint`는 `pot` 전례처럼 일상어라 둠) |
| 5 뉘앙스 사실 | 5 | 뉘앙스는 역할 경계를 정확히 가르친다 — 15 slider·swap(원인·경과를 말하지 않고 지금 확인하고 팀에 알림), 16(시력 변화는 지금 의사를 부름, F3), 17(진단·근막절개는 의사 몫, F5), 18(검사를 원하는지 묻기, F6·F7), 13(맥박이 약하다고만 말하고 허혈을 단정하지 않음), 14(집도의에게 허락을 구함), 3(눈 보호 분담을 먼저 확인, F4). 사실 오류 0. 다만 **KP 15.1·18.2가 이 뉘앙스가 오답으로 가르치는 말과 같은 내용**이다(§2·§9-2) |
| 6 뉘앙스 설계 | 4 | 위치 분포 고름(slider answerAt 0:7·1:7·2:7, swap 정답 자리 7·7·7, context 어색한 장면 7·7·7). context 21개 모두 word가 세 장면에 있고 어색한 장면은 모두 듣는 사람(환자·보호자)에게 전문어·병명을 쓴 꼴. slider 정답이 글자 수로 가장 긴 보기 11/21(약, 참고). context 15 OK 장면 `her hand`는 상황 15 환자(54세 남성)와 어긋남(약) |
| 7 결정 11 | 4 | 변경 54건(word-remove 14 · word 11 · sentence 29)은 모두 타당(§5-4). 놓친 것: 13.0 ko `피부 체온`(저작자가 w-temperature ko를 `온도`로 바꾼 이유 그대로인데 문장 ko·exKo는 남음), w-stretch ko가 자동사(`늘어나다`)인데 쓰임 셋이 모두 타동사, w-shift ko `밀리다`가 14.4(`shift his position`)와 어긋남, w-position ko `자세`가 8.2(`headrest position` = 위치)와 어긋남, 14.0 ko `압박점`(다른 문장은 모두 `압력점`), 숫자 단어 w-eight(공통 목록의 `ten`과 같은 꼴), order 17·18·20 ko `그의`·`그들이` |

**keyPhrase 화자·seed(이 주제의 가장 큰 문제):** 21상황 중 **19상황의 seed가 학습자의 말과 맞지 않는다** — (나) 19상황(0~14·17~20: 상대 동료가 학습자 KP 둘의 지시·설명·보고를 tagline으로 먼저 하고, persona 말투도 학습자를 묘사). 환자 상황 15는 ✓, 16은 ✓(약한 (다) — 환자가 학습자가 물을 증상을 먼저 말함, tagline 바꾸기는 선택). (가)는 0 — keyPhrase 63문장은 모두 학습자(간호사)의 목소리다. 상황 0의 tagline은 **사실도 틀렸다**(팔을 몸에 붙이며 아래팔을 뒤침, F1·F2). §9-1.

---

## 2. 사실 오류·심각한 문제

1. **[사실]★ 상황 0의 전완 자세** — 정본 tagline 0 `Let's tuck the arms with the forearms supinated so we take pressure off the ulnar nerves.`와 비KP 0.3 `I'll tuck both arms with the palms turned up.`(w-tuck·w-palm 예문)은 **팔을 몸 옆에 붙이면서 손바닥을 위로** 둔다. ASA(F1, 2차 자료)는 몸 옆에 붙인 팔은 아래팔 중립, AORN(F2, 원문 확인)은 손바닥이 몸쪽을 향하게라고 한다. KP 0.0 `Keep the forearms supinated to protect the ulnar nerve.`는 **팔 받침대 위에서는 맞지만**(F1 뒤침 또는 중립, F2 손바닥 위) 조건이 없어 "늘 뒤침"으로 읽힌다. → seed 0(§9-1, 팔 받침대 장면으로), S1(0.3), K1(0.0에 조건).
2. **[범위]·단정 위로 — KP 15.1** `Some positioning-related numbness can happen and often improves.` 환자가 "자세 때문이냐"고 물은 데 이 말로 답하면 원인을 사실상 인정하고 호전을 예측한다. 원인·경과는 의사가 평가하고(F8 — 7명 중 3명은 2년 뒤에도 증상), **같은 상황 swap 15가 `It's from the way you were lying, and it should get better soon.`을 오답(원인·호전 단정)으로, slider 15가 `It could be from positioning…`을 비정답으로 가르친다** — KP가 뉘앙스의 오답을 정답으로 가르치는 꼴. → K2(바꾸기, 중~강).
3. **[범위] KP 18.2** `Let's send a CK and notify the team.` — 오더 없이 간호사가 검사를 보내는 꼴(F7). **swap 18 오답 `I'll send a CK now so the results are ready for the team.`과 거의 같은 말**이고, swap 18 why·slider 18 why·order 18 줄 3(`We'll follow his orders for labs…`)과 반대로 가르친다. 정본 goals 18 `검사와 보고를 신속히 진행한다`도 같은 결함. → K3(바꾸기, 중)·seed 18 goals.
4. **seed 화자 불일치 19상황** — (나) 0~14·17~20(16은 ✓, 선택으로 tagline만). → §9-1.
5. **[범위](중) order 3 줄 1** `I've put lubricant in his eyes and taped them closed.` — 학습자(순회간호사)가 눈 보호를 직접 했다는 보고. 눈 보호는 대개 마취 담당자가 하고 기관마다 분담이 다르며(F4), AORN 문항은 순회간호사가 보고 알리는 쪽(F2). **swap 3이 바로 이 행동(`I'll tape and lubricate the eyes myself right now.`)을 오답으로 가르친다.** → O1. KP 3.0 `The eyes are lubricated and taped shut.`은 누가 했는지 말하지 않는 상태 보고라 유지.
6. **(중) 정해진 간격처럼 말하는 재평가 시간** — 비KP 7.4 `Let's note the time and reassess again in an hour.` 근거로 정해진 간격이 없고(F1·F2·F9) 간격은 팀·기관이 정한다(slider 7 why도 그렇게 씀). → S2. KP 7.0 `We're past the two-hour mark…`은 장면의 사실이라 유지(§9-2).
7. **(약) KP 19.1** `After eight hours we check every pressure point.` — 홀로 읽으면 "여덟 시간이 지나야 확인한다"는 규칙으로 읽힌다(F9 — 그런 기준 없음). ko `여덟 시간이 지나면…`이 그 뜻을 굳힌다. → K4(약)·KO3.
8. **정답이 둘이 되는 것** — w-incident 오답 `accident`(`an accident report`), w-avoid 오답 `evade`(동의어), (약) w-escalate `elevate`. → W2·W3·W4.
9. **불쾌한 오답** — w-check `chick`. → W1.
10. **틀린 ko·번역투** — 13.0 `피부 체온`(KO1), 14.0 `압박점`(KO2), w-stretch·w-shift·w-position ko(W11~W13), order 17·18·20 ko `그의`·`그들이`(O2), slider 12 example ko `그분`(N1).

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

영어 대안은 `_reviewA_or-position-injury_words.py`로 길이 규칙(1.25배·3자)·정답과 같지 않음·decoyChips 다른 경로 없음을, 한국어 대안은 길이 규칙과 다른 단어의 ko와 겹치지 않음을 확인했다. 뜻이 통하는지(정답으로도 맞지 않는지)는 스크립트가 못 보므로 예문에 넣어 눈으로 봤다.

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| W1 ★ | w-check distractorsEn `['chick','cheek']` | `chick`은 여성 비하 속어로도 쓰임(묶음 10 W9·묶음 11 latex W2와 같은 오답), 둘 다 명사(check는 동사) | `['chuck','cheer']` |
| W2 | w-incident distractorsEn `['accident','incidence']` | 예문 `This needs an incident report for follow-up.`에 `an accident report`가 그대로 맞는 영어이고 뜻도 통함 — 정답으로도 맞는 오답 | `['incidence','incense']` |
| W3 | w-avoid distractorsEn `['devoid','evade']` | `evade`는 동의어(`We want to evade stretching the nerve.`도 뜻이 통함), `devoid`는 형용사 | `['annoy','avow']` |
| W4 (약) | w-escalate distractorsEn `['escape','elevate']` | `elevate`는 '높은 데로 올리다'로 `elevate this`가 '상부에 올리다'로 읽힐 여지 | `['escape','estimate']` |
| W5 | w-eight(예문 19.1) | 숫자 단어 — 결정 11 공통 쉬운 단어 목록의 `ten`과 같은 꼴(일곱 다음 수를 배울 단어로 두지 않음) | **K4를 받으면** 19.1에서 빠져 고아가 되므로 **word-remove**. **K4를 유지해도** 19.1 words에서 `w-eight`를 빼고 word-remove(모의 반영: 상황 19는 서로 다른 단어 8 이상으로 남음, 문제 0) |
| W6 | w-tuck(예문 0.3) | S1을 받으면 어느 문장에도 남지 않음(모의 반영 고아) | S1을 받으면 **word-remove**. S1의 몸에 붙이는 대안을 쓰면 남김 |
| W7 | w-improve(예문 15.1) | K2를 받으면 어느 문장에도 남지 않음 | K2를 받으면 **word-remove**하고 **swap 15 `words`에서도 뺀다**(모의 반영 통과). K2를 유지하면 그대로 |
| W8 (약) | cue 5개 | protect `해가 닿지 않게…`의 '해'가 햇빛으로도 읽힘 · back `앞이 아니라 뒤쪽 면을…`이 ko `뒤쪽`을 되풀이 · strength `…힘의 정도`가 ko `힘`을 되풀이 · accurate `…없이 정확한`이 ko `정확한`을 되풀이 · change `어제와 달라진 점`은 수술 직후 장면(예문 16.x 시력 변화)과 어긋남 | protect `다치지 않게 막아 주는 것 — 신경이나 눈 같은 약한 곳 앞에 붙는다` · back `머리나 몸에서 얼굴·가슴 반대편 면을 가리킬 때` · strength `근육이 얼마나 세게 쥐고 밀 수 있는지 — 쥐는 동작으로 가늠한다` · accurate `사실과 어긋나는 데 하나 없이 꼭 맞는 — 기록이 이래야 한다` · change `이전과 달라진 점 — 보이는 것이든 느껴지는 것이든` |
| W9 (약) | 두 오답이 같은 뜻이거나 정답에 가까운 distractorsKo 5개 | 두 오답을 함께 지우면 정답이 드러남: pinch `['헐거워지다','풀리다']`, firm `['물렁하게 퍼진','말랑하게 눌린']`, objective `['주관적인','추측하는']`, tailor `['일반화하다','표준화하다']`. offload의 `짐을 옮기다/자리를 바꾸다`는 정답(무게를 다른 곳으로 덜어 냄)과 가까움 | pinch `['헐거워지다','미끄러지다']` · firm `['물렁하게 퍼진','차갑게 식은']` · offload `['짐을 싣다/하중을 더하다','짐을 묶다/단단히 고정하다']` · objective `['주관적인','일시적인']` · tailor `['표준화하다','축소하다']` |
| W10 | 품사가 다른 distractorsEn 72단어(W5·W6으로 지울 tuck·eight를 빼고) | v45 규칙(같은 품사) 위반 — 168단어의 4할 남짓 | §7-4 표의 대안으로(W1·W3은 그 표에도 들어 있음) |
| W11 | w-stretch ko `늘어나다`(자동사) | 쓰임 셋이 모두 타동사: 6.1 `Over-abduction stretches the brachial plexus.`(예문), 6.4 `…so we don't stretch the plexus.`, 10.2 `We want to avoid stretching the nerve.` cue도 `당겨져 …길어지는 상태`(자동) | ko `당겨 늘이다` · cue `양쪽으로 당겨 원래 길이보다 길게 만드는 것 — 신경에 오래 걸리면 해롭다` · dKo `['밀어 줄이다','비틀어 꼬다']` |
| W12 | w-shift ko `밀리다` | 14.4 `I'll ask the surgeon before we shift his position.`은 '자세를 바꾸다'(타동) — `밀리다`와 어긋남. 다른 쓰임(`padding hasn't shifted`)은 `밀리다`가 맞음 | ko `움직이다/밀리다` · dKo `['고정하다/고정되다','접다/접히다']` |
| W13 | w-position ko `자세` | 8.2 `Let me recheck the headrest position.`(예문)은 '위치'(exKo도 `머리받침대 위치`), 14.4 `shift his position`은 '자세' — 두 뜻을 다 담아야 함 | ko `자세/위치` · dKo `['온도/열기','속도/빠르기']` |
| W14 | w-temperature exKo `말초 맥박과 피부 체온을 확인할게요.` | 저작자가 ko를 `온도`로 고친 이유(피부는 '체온'이 아님) 그대로인데 exKo·13.0 ko가 남음 | exKo `말초 맥박과 피부 온도를 확인할게요.`(KO1과 같이) |
| W15 (약) | w-forearm example `Keep the forearm supinated.`, w-supinate example `Supinate the forearm to protect the nerve.` | 주제 문장이 아닌 예문(허용)이지만 K1이 다루는 '조건 없는 뒤침'과 같은 꼴 | **K1을 받으면** 두 단어 example을 새 0.0으로, exKo `팔 받침대 위에서는 척골신경을 보호하도록 아래팔을 뒤침 자세로 두세요.` K1을 유지하면 그대로 |

**예문이 바뀌는 단어(문장 수정에 따라):** w-palm(0.3, S1 — exKo `팔 받침대 위에서 양쪽 손바닥이 위를 향하게 둘게요.`) · w-protect·w-ulnar·w-nerve(0.0, K1) · w-numbness(15.1, K2) · w-send·w-ck·w-notify(18.2, K3) · w-temperature exKo(KO1). K를 유지하면 그 단어들은 그대로. (w-note·w-reassess 예문은 7.4가 아니라 S2와 무관.)

**검토하고 둔 것:** eye·ear·nose·face는 hand·head만큼 쉬운 말이지만 상황 4의 V3(서로 다른 단어 8)와 V15(뉘앙스 word가 문장에 있음)를 지키려면 남겨야 한다(지우면 모의 반영에서 상황 4가 깨짐). 다른 은행 단어의 ko를 오답으로 쓴 distractorsKo 16곳은 같은 분야의 헷갈리는 말이라 둠(§7-2). `gin`·`pint` 조각은 일상어라 둠.

---

## 4. 고칠 것 — 뉘앙스

### 4-1. slider·swap

slider 21개의 축(약 → 강)은 모두 한 방향으로 서고 정답 자리가 고르다(answerAt 0:7·1:7·2:7). swap 21개 정답 자리도 7·7·7. 사실 오류 0 — 뉘앙스는 이 주제의 역할 경계(진단·검사·처치 결정은 의사, 간호사는 사정·즉시 보고·기록)를 정확히 가르친다. 고칠 것은 ko 한 곳과 **K를 유지할 때만** 생기는 두 곳이다.

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| N1 (약) | slider 12 exKo `그분 손과 발을 더 자주 확인해요.` | 동료에게 하는 말인데 `그분`은 번역투(묶음 11 `그녀의` 고친 전례와 같은 꼴) | `환자 손과 발을 더 자주 확인해요.` |
| N2 (조건) | swap 15 오답 `It's from the way you were lying, and it should get better soon.`, slider 15 가운데 `It could be from positioning; the team will look.` | **K2(15.1)를 유지하면** KP가 `…can happen and often improves`로 이 오답과 같은 내용을 정답으로 가르친다 — 같은 상황에서 서로 반대로 가르침 | **K2를 받는 것을 권함**(그러면 N2 없음). K2를 유지한다면 swap 15 오답과 **`before[1]`(같은 문장)** 을 함께 `It's all from how you were lying — it'll clear up by itself.`로, 그 note를 `원인을 단정하고 저절로 낫는다고 보장해서, 간호사가 할 수 없는 진단과 예측을 한다.`로 바꿔 KP(가능성·hedge)와 정면으로 부딪치는 것만 피한다(`before[1]`이 options 안에 있어야 하는 규칙 유지, 다른 오답 `Don't worry about it…`과 겹치지 않음). 그래도 slider 15 why(`원인을 짐작해 말하지 않고`)와 KP는 어긋난 채 남는다 |
| N3 (조건) | swap 18 오답 `I'll send a CK now so the results are ready for the team.`, note `오더 없이 검사를 보내겠다는 말이라…`, why `어떤 검사를 할지는 의사가 정해요` | **K3(18.2)를 유지하면** KP `Let's send a CK and notify the team.`이 이 오답과 거의 같은 말이다 | **K3를 받는 것을 권함**(그러면 N3 없음). K3를 유지한다면 오답을 `I'll start extra fluids now so he's ahead of it.`, note `오더 없이 수액을 올리겠다는 말이라 처치를 정하는 의사의 몫을 대신한다.`로, why를 `진한 소변은 바로 알려야 해요. 검사와 수액은 오더나 기관 프로토콜에 따라 하고, 간호사는 본 것을 알리고 무엇을 원하는지 물어요.`로. 그래도 정답(`…ask if they want labs`)과 KP는 반대로 남는다 |

**검토하고 둔 것:** slider 정답이 셋 중 글자 수로 가장 긴 보기인 곳 11/21(참고 — 절반 남짓이라 길이로 답이 드러나는 쏠림은 아님). swap 3(`Let's confirm who protects the eyes…`)은 F4·F2와 맞고, order 3 줄 1을 O1로 고치면 서로 맞는다. swap 16·17은 응급 보고를 정답으로 둬 F3·F5와 맞음.

### 4-2. context — 핸드오프 모양(v46 7번)

21개 모두 `word`가 세 장면 `en`에 있다(21/21, 스크립트). 어색한 장면 자리는 [0]·[1]·[2]가 7·7·7로 고르다. 어색한 장면이 무례·협박인 곳은 0이고 **모두 같은 말을 듣는 사람에게 안 맞게 쓴 꼴**이다 — 환자·보호자에게 전문어·병명(`ulnar neuropathy precautions`·`consistent with ulnar neuropathy` 등)을 그대로 쓴 장면. 고친 말(`fix`)은 모두 쉬운 말로 증상을 인정하고 확인·보고를 말해 역할 경계를 지킨다.

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| C1 (약) | context 15 OK 장면 [0] `Patient reports numbness in her hand since waking up.` | 상황 15 환자는 54세 남성(seed persona) — 같은 상황의 swap·문장과 성별이 어긋남 | `Patient reports numbness in his hand since waking up.` |
| C2 (참고) | §9-1의 상대 바꾸기 | 0~14·17~20의 상대를 신규 간호사로 바꿔도 context 장면은 따로 선 장면(`who`가 장면마다 적힘)이라 그대로 맞음 | — |

### 4-3. swap `ko`

21개 모두 바꾼 정답 문장의 뜻과 맞다(21/21). N3을 쓰게 되면(K3 유지) swap 18 ko는 그대로 둔다(정답은 바뀌지 않음).

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장

모든 대안 chunks는 `_reviewA_or-position-injury_alt.py`로 V5(조각을 이으면 en)·V8(조각 수)·V9(관사·of로 끝나는 조각 없음)와 words의 V2(단어가 문장에 있음)를 확인했다. en·ko를 바꾸는 문장은 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)를 **B가 새로 쓴다.**

| # | 문장 | 문제 | 고칠 것(en · chunks · words · ko) |
|---|---|---|---|
| S1 ★ [사실] | 0.3 `I'll tuck both arms with the palms turned up.` | 몸 옆에 붙인 팔은 중립·손바닥이 몸쪽(F1·F2). '붙이면서 손바닥 위'를 정답으로 가르침 | **권함(팔 받침대 장면 — 0.0을 그대로 두어도 맞음):** `I'll keep both palms turned up on the arm boards.` · `["I'll keep", "both palms", "turned up", "on the arm boards", "."]` · `[w-palm, w-board]` · `팔 받침대 위에서 양쪽 손바닥이 위를 향하게 둘게요.` (w-tuck은 W6으로 지움) **다른 안(붙이는 장면을 남길 때):** `I'll tuck both arms with the palms facing the body.` · `["I'll tuck", "both arms", "with the palms", "facing the body", "."]` · `[w-tuck, w-palm]` · `양팔을 손바닥이 몸쪽을 향하게 몸에 붙일게요.` — 이 안을 쓰면 상황 0이 붙이는 장면이 되므로 **K1(0.0)도 반드시 바꿔야** 한다(붙인 팔에 뒤침은 틀림) |
| S2 [시간 약속] | 7.4 `Let's note the time and reassess again in an hour.` | 근거로 정해진 재평가 간격이 없음(F1·F2·F9). slider 7 why도 `간격은 팀과 기관 지침을 따라요`라고 가르침 | `Let's note the time and reassess again at the next pause.` · `["Let's note", "the time", "and reassess again", "at the next pause", "."]` · `[w-note, w-reassess]` · `시간을 기록하고 다음 쉬는 틈에 다시 평가할게요.` (context 7 OK 장면의 `at the next pause`와 같은 말) |
| S3 | chunks가 구 경계를 끊은 비KP 6문장 + (약) 5문장(en 그대로) | 명사구·전치사구를 가름(`for any early`/`skin breakdown`, `the surgeon now`/`before it` 등) | 6.3 `["Let's check", "the arm angle", "is", "under ninety degrees", "."]` · 9.3 `["I'll check", "the sacrum and heels", "for", "any early skin breakdown", "."]` · 12.4 `["I'll check", "her fingers and toes", "for", "any color change", "."]` · 13.4 `["Let's watch", "for", "any early signs", "of poor circulation", "."]` · 17.4 `["Let's call", "the surgeon", "now", "before it gets worse", "."]` · 19.4 `["Let's write it all down", "clearly", "before", "the next nurse takes over", "."]` · (약) 3.4 `["I'll make sure", "nothing heavy", "rests", "on his face", "."]` · (약) 16.4 `["I'll note", "the time this started", "and call", "the doctor", "now", "."]` · (약) 18.4 `["I'll notify", "the surgeon", "and document", "the finding", "now", "."]` · (약) 20.4 `["I'll file", "the report", "today", "and update the team", "at handoff", "."]` · (약) 11.4 `["We'll assess", "his body habitus", "and adjust", "the padding", "early", "."]` |

**S1의 연쇄:** 0.3이 팔 받침대 장면이 되면 상황 0의 다른 곳 — 0.2 `Make sure the arm isn't pressing against the rail.`, order 0, slider 0(`…elbow padding and rail contact`), swap 0 — 은 문장을 바꾸지 않고 둔다. 다만 팔 받침대 위의 팔이 수술대 난간에 닿는 일이 얼마나 흔한지는 근거를 찾지 못했다(**확인 못 함** — 난간 접촉은 몸에 붙인 팔에서 더 전형적인 장면). **맞바꿈:** 권함 안(팔 받침대 장면)은 KP 0.0을 사실로 지켜 주지만 난간 문장들은 덜 전형적인 장면이 되고, 다른 안(몸에 붙이는 장면)은 난간 문장들이 자연스럽지만 K1을 반드시 바꿔야 한다. 어느 쪽이든 seed 0은 S1과 같은 장면으로 맞춘다(§9-1).

**검토하고 둔 비KP:** 14.3·14.4(작게 재배치하되 자세 변경은 집도의에게 먼저 물음 — 역할 경계 맞음, 저작자 메모와 같음) · 6.4·10.4(받침대를 낮춰 외전을 줄임, F1·F2 90° 이하) · 5.3·5.4(5.4 `two fingers`는 근거를 못 찾았으나(F10) 틀렸다고 단정할 수 없어 유지) · 7.3 · 15.3·15.4(원인·경과 단정 없이 확인과 알림을 말함) · 16.3·16.4(시력 변화는 지금 의사를 부름, F3) · 17.3(F5) · 18.3(F6) · 19.3 · 20.3·20.4(`today`는 학습자 자신이 낼 보고서라 남에게 하는 시간 약속이 아님) · 0.4.

### 5-2. keyPhrase 문장의 ko만 (en·chunks 그대로, changes에 `fields: [ko]`)

| # | 문장 | 지금 ko | 고칠 ko |
|---|---|---|---|
| KO1 | 13.0 `Let me check distal pulses and skin temperature.` | `말초 맥박과 피부 체온을 확인할게요.` | `말초 맥박과 피부 온도를 확인할게요.` (w-temperature exKo도, W14) |
| KO2 | 14.0 `Let's micro-reposition to offload the pressure points.` | `압박점을 덜어내도록 살짝씩 재배치할게요.` | `압력점을 덜어 주도록 살짝씩 재배치할게요.` (주제의 다른 문장은 모두 `압력점`) |
| KO3 (K4 유지 때만) | 19.1 `After eight hours we check every pressure point.` | `여덟 시간이 지나면 모든 압력점을 확인해요.` | `여덟 시간이나 지났으니 압력점을 전부 확인해요.` — '여덟 시간이 지나야 본다'는 규칙이 아니라 이 장면의 사실로 읽히게 |

ko를 고친 문장은 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓴다.

**order**

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| O1 [범위](중) | order 3 줄 1 `I've put lubricant in his eyes and taped them closed.` · `눈에 윤활제를 넣고 테이프로 감았어요` | 학습자(순회간호사)가 눈 보호를 직접 했다는 말 — 대개 마취 담당자 몫이고(F4) 순회간호사는 확인하고 알림(F2). swap 3이 바로 이 행동을 오답으로 가르침 | `His eyes are lubricated and taped closed — I've checked them.` · `눈에 윤활제가 들어가 있고 테이프로 감겨 있어요 — 확인했어요` (줄 2~4는 그대로 이어짐) |
| O2 | order 17·18·20 줄 3 ko | `다음은 그의 지시를 따를게요` · `검사와 수액은 그의 지시를 따를게요` · `후속 조치로 그들이 지시하는 대로 할게요` — 번역투 `그의`·`그들이` | 17 `다음은 외과의 지시를 따를게요` · 18 `검사와 수액은 외과의 지시를 따를게요` · 20 `후속 조치는 지시받은 대로 할게요` |

### 5-3. 변경 목록(`changes-or-position-injury.yaml`, 54건) 판정

스크립트로 셈: sentence 29(모두 `fields: [words]` — 쉬운 단어 태그 빼기와 뜻이 어긋난 태그 빼기), word-remove 14(공통 쉬운 단어 9 + 신체 부위 기초어 5: arm·leg·knee·toe·finger), word 11(모두 ko).
- **모두 타당.** ko 11건(check `점검하다`↔confirm, watch, note↔document, firm↔hard, tight↔tense, clear↔free, integrity↔intact, pinch↔press로 뜻 고르기의 정답 둘을 가름, pad를 명사 쓰임에 맞춤, temperature를 `온도`로)은 은행 안에서 뜻이 겹치는 짝을 정확히 갈랐다.
- 놓친 것: W5(eight — 숫자 단어), W11~W13(stretch·shift·position ko), W14·KO1(temperature를 고친 이유 그대로인 exKo·13.0 ko), KO2(14.0 `압박점`), O2(order ko 번역투), N1(slider 12 exKo `그분`).

---

## 6. 저작자 메모 판정

**A 메모(문장 의심)**

| 메모 | 판정 |
|---|---|
| 0.0·0.3·tagline 0 전완 자세(붙인 팔 vs 팔 받침대) | **타당.** F1(2차)·F2(원문) — 받침대 위 = 뒤침 또는 중립(손바닥 위), 몸 옆 = 중립(손바닥이 몸쪽). 0.3은 S1★, 0.0은 K1(조건 넣기), tagline은 §9-1 0(사실 오류) |
| 3.0·tagline 3 눈 보호를 누가 하는지 | 3.0 **유지** — 누가 했는지 말하지 않는 상태 보고라 순회간호사가 확인하고 말하는 꼴로 읽힘. 대신 order 3 줄 1(`I've put lubricant…`)이 학습자가 직접 한 말이라 **O1**. tagline 3은 §9-1 (나) |
| 7.0·7.4 재평가 간격 수치 | 7.0 **유지** — `We're past the two-hour mark`는 장면의 사실이고 '두 시간마다'라는 규칙을 말하지 않음. 7.4 `in an hour`는 정해진 간격처럼 말하는 시간 약속이라 **S2** |
| 15.1 원인·호전 예측 | **타당.** F8 — 7명 중 3명은 2년 뒤에도 증상. swap 15·slider 15가 같은 말을 오답으로 가르침 → **K2(바꾸기 중~강)** |
| 18.2 오더 없이 CK | **타당.** F7 — 검사는 오더·프로토콜이 있어야. swap 18 오답과 거의 같은 말 → **K3(바꾸기 중)**, seed 18 goals도 |
| 19.1 여덟 시간 | **타당(약).** 홀로 읽으면 규칙(F9 — 그런 기준 없음). **K4(약, 유지해도 됨)**, 유지하면 KO3·W5 |
| 2.2 확인 뒤 보고인지 모호 | **유지** — 2.0·2.1(압력점을 짚어 확인)에 이어 나오는 결과 보고라 순서상 확인 뒤 말. swap 2 정답과도 맞음 |
| 14.3 동의 없이 재배치 | **유지** — 14.0(KP)도 같은 micro-reposition이고, 상황 14는 14.1·14.4로 집도의 동의를 구하는 흐름 안에 있음. 작은 압력 덜기는 순회간호사·마취팀이 흔히 하는 일이라 범위 밖이 아님 |
| 5.2·5.4 손가락 두 개 | **유지** — 근거를 찾지 못했으나(F10) 틀렸다는 근거도 없어 단정하지 않음. F2는 안전대 위치만 적음 |
| 6.0·10.0 90도 | **맞음** — F1·F2 모두 90° 이하 |
| 13.1 `Circulation below the strap looks intact.` | **유지** — 13.0(확인하겠다) 다음의 결과 보고이고 `looks`로 본 것을 말함 |
| 15·16 tagline 환자 말, 17~20 tagline이 학습자 keyPhrase를 먼저 말함 | **타당하고 범위가 더 넓다** — 0~14도 같은 (나). 15는 ✓, 16은 약한 (다)라 ✓로 두고 tagline은 선택. §9-1 |
| 18.1 `I'm concerned about rhabdo.` | **유지** — 걱정을 말하는 보고(진단 아님), F6 소변 소견과 맞음 |
| 20.4 `today` | **유지** — 학습자 자신이 낼 사건 보고서의 기한이라 남에게 결과를 약속하는 말이 아님 |
| 결정 11 정리(지움 14·ko 11·태그) | **타당**(§5-3). 놓친 것은 §5-3 끝 |

**B 메모**

| 메모 | 판정 |
|---|---|
| 의심 문장 0.0·0.3·3.0·7.0·7.4·19.1·15.1·18.2·6.0·10.0 | A 메모와 같음 — 위 표대로(K1·K2·K3·K4, S1·S2, O1, 나머지 유지). why에서 자세·수치를 옳다고 풀지 않은 처리는 맞음 |
| 오답 둘 다 사실문 40/105, 「~부터」 앞 단계 꼴 약 40곳 | v46 distractorsKo 판정이라 **B 검토 몫**(A는 판정하지 않음) |
| 16.3 오답 오른쪽/왼쪽 | **B 검토 몫.** A가 보기에는 묻는 항목을 바꾸지 않고 어느 쪽 눈인지만 좁혀 정답 `한쪽`과 뜻이 다른 오답으로 성립 |
| 2.3 오답(기록 없이 만지기·말만 하기) | **B 검토 몫** |

---

## 7. 표 — distractorsEn 품사가 다른 것, 정답으로도 맞는 오답, 정답의 다른 뜻을 쓴 오답

### 7-1. 정답으로도 맞는 오답·정답이 둘이 되는 것

| 어디 | 오답 | 왜 맞는가 | 고칠 것 |
|---|---|---|---|
| w-incident | `accident` | 예문 20.1(KP) `This needs an incident report for follow-up.` → `an accident report`도 맞는 영어이고 뜻이 통함 | W2 |
| w-avoid | `evade` | 동의어 — `We want to evade stretching the nerve.`도 뜻이 통함 | W3 |
| w-escalate (약) | `elevate` | '위로 올리다'라 `elevate this`가 '상부로 올리다'로 읽힐 여지 | W4 |

decoyChips: 168단어 전부를 (조각 + decoy)의 모든 부분집합 순열로 이어 봄 — **다른 경로로 정답을 만드는 조합 0**.

### 7-2. 정답의 다른 뜻·같은 뜻 둘을 쓴 오답(distractorsKo)·정답 ko 자체

| 어디 | 오답 | 문제 | 고칠 것 |
|---|---|---|---|
| pinch · firm · objective · tailor | `헐거워지다·풀리다` · `물렁하게 퍼진·말랑하게 눌린` · `주관적인·추측하는` · `일반화하다·표준화하다` | 두 오답이 같은 뜻 | W9 |
| offload | `짐을 옮기다/자리를 바꾸다` | 정답(무게를 다른 곳으로 덜어 냄)과 가까움 | W9 |
| w-stretch(정답 ko 자체) | `늘어나다` | 자동사 — 쓰임은 모두 타동 | W11 |
| w-shift(정답 ko 자체) | `밀리다` | 14.4 `shift his position`과 어긋남 | W12 |
| w-position(정답 ko 자체) | `자세` | 8.2 `headrest position`(위치)과 어긋남 | W13 |

**다른 은행 단어의 ko를 오답으로 쓴 것 16곳(유지):** pressure `온도`(temperature) · shift `접히다`(fold) · eye `귀`·`코`(ear·nose) · ear `눈`·`코` · safety `위험`(risk) · strap `받침대`(board) · board `보호대`(strap) · sign `기록`(record) · redness `부종`(edema) · position `온도` · risk `안전` · color `온도` · temperature `압력` · sensation `통증`(pain). 모두 정답과 다른 뜻이고 같은 분야의 헷갈리는 말이라 둔다(공통 규칙상 허용). W12·W13을 받으면 shift·position의 이 두 곳은 사라짐.

### 7-3. 불쾌한 오답

w-check `chick`(W1). distractorsEn 전부와 decoyChips 전부(서로 다른 조각 229)를 비속어·불쾌한 말 관점에서 읽음 — 그 밖에 없음. `gin`·`pint`(decoy)는 일상어(묶음 10 `pot` 전례처럼 유지), `addiction`·`extortion`·`diabolic`·`lover`(distractorsEn)는 불쾌한 말이 아니라 유지.

### 7-4. 품사가 다른 distractorsEn — 72단어(W10)

"품사가 다른 것"은 이 주제 문장(예문)에서의 쓰임과 다른 오답이다. W5·W6으로 지울 tuck·eight는 뺐다(그 둘을 넣으면 74). 대안은 `_reviewA_or-position-injury_pos.py`로 길이 규칙·정답과 같지 않음을 확인했고(전부 통과), 뜻이 정답으로도 통하지 않는지는 예문에 넣어 눈으로 봤다. 다른 은행 단어를 오답으로 쓴 대안(notice → `notify` 등)은 허용 범위이고 그 예문에서 뜻이 통하지 않는다.

| # | 단어 | 지금 distractorsEn | 품사가 다른 것 | 대안(같은 품사) |
|---|---|---|---|---|
| 1 | forearm (명사) | forehead, forward | forward(부사) | forehead, foreman |
| 2 | ulnar (형용사) | ulcer, lunar | ulcer(명사) | lunar, polar |
| 3 | pad (동사) | pat, paid | paid(과거형) | pat, pare |
| 4 | elbow (명사) | bellow, below | below(전치사) | bellow, bowel |
| 5 | direct (형용사) | divert, detect | divert·detect(동사) | defunct, discreet |
| 6 | pressure (명사) | pleasure, preserve | preserve(동사 위주) | pleasure, presence |
| 7 | press (동사) | dress, price | price(명사 위주) | dress, prance |
| 8 | palm (명사) | calm, psalm | calm(형용사) | balm, psalm |
| 9 | check (동사) | chick, cheek | chick·cheek(명사, chick 비하 속어) | chuck, cheer |
| 10 | fibular (형용사) | fiber, vascular | fiber(명사) | tubular, vascular |
| 11 | outer (형용사) | other, outing | outing(명사) | other, utter |
| 12 | hard (형용사) | heard, harsh | heard(동사) | harsh, hearty |
| 13 | heel (명사) | heal, feel | heal·feel(동사) | keel, hull |
| 14 | sacrum (명사) | sacred, scrum | sacred(형용사) | scrum, sachet |
| 15 | red (형용사) | rid, reed | rid(동사)·reed(명사) | rude, ripe |
| 16 | shift (동사) | shirt, swift | shirt(명사)·swift(형용사) | sift, shirk |
| 17 | tape (동사) | type, tale | tale(명사) | type, tap |
| 18 | shut (형용사(taped shut)) | shot, shout | shot(명사)·shout(동사) | short, shy |
| 19 | face (명사) | fact, fade | fade(동사) | fact, fame |
| 20 | ear (명사) | era, eat | eat(동사) | era, oar |
| 21 | fold (동사) | food, fault | food(명사)·fault(명사 위주) | foil, flout |
| 22 | clear (형용사) | clean, clerk | clerk(명사) | clean, clever |
| 23 | dig (동사) | dog, dim | dog(명사)·dim(형용사 위주) | rig, dye |
| 24 | skin (명사) | skim, skip | skim·skip(동사) | skid, skit |
| 25 | degree (명사) | decree, degrade | degrade(동사) | decree, debris |
| 26 | stretch (동사) | sketch, stretcher | stretcher(명사) | sketch, stitch |
| 27 | brachial (형용사) | brutal, bracelet | bracelet(명사) | brutal, bronchial |
| 28 | plexus (명사) | complex, perplex | perplex(동사) | complex, nexus |
| 29 | board (명사) | bond, broad | broad(형용사) | bond, beard |
| 30 | lower (동사) | lover, louder | lover(명사)·louder(형용사) | cower, loiter |
| 31 | sign (명사) | sing, sigh | sing(동사) | sigh, sine |
| 32 | blanch (동사(blanching)) | branch, blank | blank(형용사·명사) | branch, blab |
| 33 | note (동사) | nose, vote | nose(명사) | nod, vote |
| 34 | lift (동사) | lie, loft | loft(명사) | lie, list |
| 35 | prone (형용사) | phone, prove | phone(명사)·prove(동사) | prime, proud |
| 36 | closely (부사) | closet, clearly | closet(명사) | clearly, loosely |
| 37 | free (형용사) | fee, flee | fee(명사)·flee(동사) | fresh, frail |
| 38 | swollen (형용사) | sullen, swallow | swallow(동사) | sullen, stolen |
| 39 | float (동사) | flood, flute | flute(명사) | flood, flout |
| 40 | avoid (동사) | devoid, evade | devoid(형용사), evade는 동의어 | annoy, avow |
| 41 | bring (동사) | ring, brink | brink(명사) | ring, bribe |
| 42 | thin (형용사) | thick, think | think(동사) | thick, shiny |
| 43 | bony (형용사) | bonus, bowel | bonus·bowel(명사) | bonny, phony |
| 44 | high (형용사) | hug, hit | hug·hit(동사) | huge, shy |
| 45 | extra (형용사) | extreme, extract | extract(동사) | extreme, exact |
| 46 | tailor (동사) | trailer, tiller | trailer·tiller(명사) | tally, trail |
| 47 | temperature (명사) | temperament, temporary | temporary(형용사) | temperament, temptation |
| 48 | intact (형용사) | contact, intake | contact·intake(명사) | inexact, intent |
| 49 | compare (동사) | compass, compete | compass(명사) | compete, compile |
| 50 | first (부사) | fist, fifth | fist(명사)·fifth(서수) | forth, further |
| 51 | small (형용사) | smell, stall | smell·stall(명사·동사) | stale, smug |
| 52 | sensation (명사) | sensitive, situation | sensitive(형용사) | situation, senator |
| 53 | document (동사) | decrement, doctrine | decrement·doctrine(명사) | decorate, dominate |
| 54 | team (명사) | tame, term | tame(형용사) | term, beam |
| 55 | blurry (형용사) | blurt, bury | blurt·bury(동사) | burly, blustery |
| 56 | dark (형용사) | dare, park | dare(동사)·park(명사) | dank, dear |
| 57 | tense (형용사) | tent, tens | tent·tens(명사) | terse, tepid |
| 58 | firm (형용사) | form, farm | form·farm(명사) | fierce, grim |
| 59 | calf (명사) | half, calm | calm(형용사) | half, chaff |
| 60 | tight (형용사) | light, tie | tie(동사) | light, trite |
| 61 | worse (형용사) | verse, wore | verse(명사)·wore(동사) | wiser, wordy |
| 62 | urine (명사) | union, urban | urban(형용사) | union, urn |
| 63 | notify (동사) | modify, notary | notary(명사) | modify, nullify |
| 64 | low (형용사) | law, load | law·load(명사) | lax, loud |
| 65 | finding (명사) | funding, fending | fending(동사 -ing) | funding, fencing |
| 66 | full (형용사) | fool, fuel | fool·fuel(명사) | foul, dull |
| 67 | neuro (형용사(neuro reassessment)) | neon, neutron | neon·neutron(명사) | nervy, neutral |
| 68 | write (동사) | rite, wrist | rite·wrist(명사) | writhe, wring |
| 69 | objective (형용사) | objection, effective | objection(명사) | effective, obsessive |
| 70 | happen (동사) | hasten, heaven | heaven(명사) | hasten, harden |
| 71 | notice (동사) | notion, novice | notion·novice(명사) | notify, nourish |
| 72 | file (동사) | fire, fine | fine(형용사 위주) | fire, foil |

---

## 8. 기계적 전수 확인 결과

스크립트(모두 작업 폴더, 이름에 `_reviewA_or-position-injury_`): `dump.py`(words·sents·nuance·order 덤프 → `_words.txt`·`_sents.txt`·`_nuance.txt`·`_order.txt`), (뉘앙스 읽기 `_nu.txt`), `checks.py`(swap 이음·context word·slider 위치·의심 청크 → `_checks.txt`), `seed.py`(21상황 persona·tagline·brief·goals·KP·order 첫 줄 → `_seed.txt`), `words.py`(decoyChips 다른 경로·길이·불쾌 읽기·같은 ko → `_wordchk.txt`), `pos.py`(품사 표·대안 길이 → `_pos.md`, tuck·eight를 뺀 72줄 `_pos72.md`), `alt.py`(K·S 대안과 chunks 재분할의 V2·V5·V8·V9), `mock.py`(고친 뒤 모의 반영), `tagchk.py`(제안 tagline ↔ 학습자 문장·order 줄·오답 겹침 → `_tagchk.txt`), `_wordsent.txt`(단어마다 태그한 문장 전부).

- **위치 분포** — slider answerAt 0:7·1:7·2:7, swap 정답 자리 0:7·1:7·2:7, context 어색한 장면 0:7·1:7·2:7. slider 정답이 글자 수로 가장 긴 보기 11/21(참고).
- **context** — word가 세 장면 모두에 있음 21/21. 어색한 장면은 모두 환자·보호자에게 전문어·병명을 쓴 꼴(§4-2). `fix`에 word가 남은 곳은 5/21 — 나머지 16은 전문어를 쉬운 말로 바꾼 것 자체가 고친 점이라 맞음(REVIEW 7번은 장면 `en`만 요구). context `ko` 21개 모두 정확. 고칠 것 1(C1, 약).
- **swap** — `before[0]`·`before[2]`가 빈 문자열이고 `before[1]`이 options 안에 있음 21/21(이어 읽어도 선택지 문장 그대로라 문법 문제 없음). swap `ko`가 정답 뜻 21/21.
- **단어 오답 길이** — distractorsEn·distractorsKo 길이 위반 0. 이 검토가 낸 영어 대안(W1~W4 + 품사 표 72단어)·한국어 대안(W9·W11~W13) 모두 `length_tell` 통과, 정답과 같지 않음, 다른 단어의 ko와 겹침 0.
- **decoyChips** — 168단어 전부를 (chips + decoys)의 모든 순열로 이어 봄: 다른 경로로 정답을 만드는 조합 0. 비속어·불쾌한 조각 0(서로 다른 조각 229개를 읽음).
- **distractorsEn 품사** — 72단어가 품사가 다름(tuck·eight 포함 74, §7-4). 정답으로도 맞는 오답 2 + (약) 1. 불쾌 1(chick).
- **v45 필드 검사기** — cue 정답 노출·길이·필드 빠짐 0.
- **chunks(V8·V9를 넘어 구 경계)** — KP 12문장 + 조건 1(§9-3, 보고만), 비KP 6 + (약) 5(S3). 모든 대안이 V5·V8·V9 통과(`alt.py`).
- **persona·3인칭** — 105문장에 대화 상대를 3인칭으로 부르는 말 없음. `his`·`her`·`the surgeon`은 모두 상대가 아닌 환자·집도의(상황 14·17·18·20의 상대는 동료 간호사). ko 번역투 `그의`·`그들이`·`그분`은 order 3줄 + slider 12 exKo 1(O2·N1). 문장 ko에는 없음.
- **keyPhrase 화자·seed** — 63문장 전부를 persona·tagline·brief·goals·order 첫 줄과 대조(§9-1). KP는 모두 학습자 목소리((가) 0). seed 불일치 19상황(모두 (나)) + 16 선택(약한 (다) → ✓), 개별 KP 4(K1~K4).
- **tagline = 문장** — 정본 tagline과 완전히 같은 문장 0.
- **제안 tagline 겹침(`tagchk.py`)** — 제안 tagline 20개(19 + 16 선택. 19의 K4 유지 안 `…an eight-hour case…`은 같은 방식으로 따로 돌림 — 겹침 0)를 학습자 문장 105·order 줄 84·뉘앙스 오답과 3단어 이상 겹침으로 대어 봄: 겹침은 사물·자리 이름뿐(6 `on the board` ↔ order 6 첫 줄, 10 `the arm board` ↔ 10.1). 학습자의 판단·지시·보고를 먼저 말하는 것 0. 상황마다 뉘앙스 오답을 함께 출력해 눈으로 대조 — 새 tagline이 오답의 말을 정답처럼 먼저 하는 곳 0.
- **고친 뒤 확인(모의 반영, `mock.py`)** — K1~K4 모두 받음 + S1·S2 + W5~W7(swap 15 words에서 w-improve 뺌): V2·V3·V15 문제 0, 고아는 지우기로 한 w-tuck·w-improve·w-eight뿐, 상황마다 서로 다른 단어 최소 8. **K를 모두 유지(DECISIONS 2026-12-03 기본값)** + S1·S2 + 19.1에서 w-eight 태그 뺌: 문제 0, 고아 w-tuck·w-eight(둘 다 word-remove).
- **변경 목록** — 54건(sentence 29 · word-remove 14 · word 11)을 스크립트로 셈.

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

KP en을 바꾸기로 하면 **정본 `server/content/nurse/topics/or.yaml`의 `keyPhrases`**(검사기 V4가 여기서 읽음)와 `in-or-position-injury.json`의 같은 문자열을 함께 바꿔야 한다. 바꾸면 그 문장의 chunks·ko·v46 필드(B), 그 문장을 example로 쓰는 단어의 example·exKo, 뉘앙스 보기·example, order 줄이 따라 바뀐다(항목마다 적음). 대안 chunks는 모두 V5·V8·V9 함수로 확인했고(`_reviewA_or-position-injury_alt.py`), 대안은 대화 상대를 3인칭으로 부르지 않는다.

### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정

keyPhrase는 학습자(수술실·회복실 간호사)가 하는 말이다. tagline은 상대(persona)가 대화 화면에서 처음 하는 말이고, 서버 롤플레이 프롬프트에도 들어간다. 21상황마다 정본 seed의 persona·tagline·brief·goals, 첫 keyPhrase(X.0)와 order 첫 줄, 뉘앙스 카드가 적은 화자 → 청자(slider cue·swap who·context 장면 who)를 나란히 놓고 대조했다(`_reviewA_or-position-injury_seed.txt`). 정본 tagline과 완전히 같은 문장은 0이지만, 0~14·17~20의 tagline은 **학습자 KP 둘을 거의 그대로 이어 붙인 말**이다.

판정: **(가)** KP가 학습자 목소리가 아님 · **(나)** tagline이 학습자의 첫 KP나 이어서 할 말(판단·지시·설명·보고)을 먼저 함 · **(다)** 상대의 말이지만 학습자가 물을·말할 내용을 미리 다 말함 · **✓** 맞음.

| 상황 | persona(상대) | tagline의 목소리 | brief·goals가 말하는 학습자 | 첫 KP(X.0) | order 첫 줄 | 뉘앙스 학습자 → 청자 | 판정 |
|---|---|---|---|---|---|---|---|
| 0 척골신경 | 순회간호사, `체위를 하나씩 확인한다` | **학습자의 지시**(0.0 뒤침 + 척골신경) — 게다가 `tuck … supinated`는 **사실이 틀림**(F1·F2) | 팔 체위를 잡는 쪽 | `Keep the forearms supinated to protect the ulnar nerve.` | `First, I'm checking where the arm touches the rail.` | 순회 → 동료 간호사 | **(나) 강 + [사실]** |
| 1 비골신경 | 순회간호사, `압박점을 짚어 설명한다` | **학습자의 설명·제안**(1.0 비골두·비골신경 + 1.1 패딩) | 다리를 패딩하는 쪽 | `The fibular head can compress the peroneal nerve.` | `Let me look at both knees now that the legs are up.` | 순회 → 동료 | **(나) 강** |
| 2 압력점 점검 | 순회간호사, `목록대로 점검한다` | **학습자의 말**(2.0 드레이프 전 점검 + 2.1 부위 목록 그대로) | 점검하는 쪽 | `Let's check all the pressure points before draping.` | `Before we drape, I'm going to look at every pressure point.` | 순회 → 동료 | **(나) 강** |
| 3 눈 보호 | 순회간호사, `조용히 확인한다` | **학습자의 보고**(3.0 테이프·윤활 + 3.1 각막 찰과상) | 눈을 보호하는 쪽 | `The eyes are lubricated and taped shut.` | `I've put lubricant in his eyes…`(O1) | 순회 → 동료 | **(나) 강** |
| 4 안면 압박 | 순회간호사, `하나씩 확인하며 말한다` | **학습자의 말**(4.0 귀 접힘 + 4.2 끼임) | 귀·코를 확인하는 쪽 | `Let me make sure the ear isn't folded under.` | `I'm looking at both ears and the nose first.` | 순회 → 동료 | **(나) 강** |
| 5 안전대 패딩 | 순회간호사, `차분히 고정 상태를 확인한다` | **학습자의 말**(5.0 그대로 + 5.1) | 패딩하는 쪽 | `I'll pad under the safety strap.` | `First, I'm checking how the strap sits on the skin.` | 순회 → 동료 | **(나) 강** |
| 6 상완신경총 | 순회간호사, `각도를 짚어 조정한다` | **학습자의 지시**(6.0 90° + 6.1 견인) | 각도를 제한하는 쪽 | `Keep arm abduction under ninety degrees.` | `I'm checking how far out the arm is on the board.` | 순회 → 동료 | **(나) 강** |
| 7 장시간 감시 | 순회간호사, `시간을 짚으며 제안한다` | **학습자의 제안**(7.0 재평가 + 7.1 피부 상태) | 재평가하는 쪽 | `We're past the two-hour mark — let's reassess pressure points.` | `I'm lifting each pad to look at the skin under it.` | 순회 → 동료 | **(나) 강** |
| 8 복와위 | 순회간호사, `주의 깊게 확인한다` | **학습자의 말**(8.0 안면 부종 + 8.1 눈) | 감시하는 쪽 | `In prone, we watch closely for facial edema.` | `I'm checking his face and eyes for swelling or pressure.` | 순회 → 동료 | **(나) 강** |
| 9 천골·발꿈치 | 순회간호사, `조치를 제안하며 말한다` | **학습자의 설명·제안**(9.0 고위험 + 9.1 발꿈치 띄우기) | 예방하는 쪽 | `The sacrum and heels are high-risk pressure areas.` | `I'm looking at the sacrum and heels first.` | 순회 → 동료 | **(나) 강** |
| 10 외전 각도 | 순회간호사, `각도를 확인하며 조정한다` | **학습자의 판단·제안**(10.0 90° 넘음 + 10.1 받침대 내리기) | 각도를 조정하는 쪽 | `That abduction looks over ninety degrees.` | `I'm checking how far the arm is out before we drape.` | 순회 → 동료 | **(나) 강** |
| 11 체형 | 순회간호사, `환자 상태를 근거로 조정한다` | **학습자의 판단**(11.0 마름·뼈 돌출 + 11.1 패딩 추가) | 패딩을 개별화하는 쪽 | `This patient is thin, so bony prominences are at higher risk.` | `He's thin, so I'm looking at his bony points first.` | 순회 → 동료 | **(나) 강** |
| 12 취약군 말초 | 순회간호사, `위험 요인을 짚어 설명한다` | **학습자의 판단**(12.0 당뇨·순환 + 12.1 말초) | 말초를 보호하는 쪽 | `She's diabetic with compromised circulation.` | `Because of her diabetes, I'm checking her fingers and toes.` | 순회 → 동료 | **(나) 강** |
| 13 말초 순환 | 순회간호사, `확인 결과를 담담히 알린다` | **학습자의 말**(13.0 맥박·피부 온도 + 13.2 주기적 재확인) | 순환을 확인하는 쪽 | `Let me check distal pulses and skin temperature.` | `I'm checking the pulses in both feet now.` | 순회 → 동료 | **(나) 강** |
| 14 재배치 | 순회간호사, `제안하며 협조를 구한다` | **학습자의 제안**(14.0 미세 재배치 + 14.1 집도의 동의) | 재배치를 조율하는 쪽 | `Let's micro-reposition to offload the pressure points.` | `I'm looking for a spot that a small shift could relieve.` | 순회 → **집도의** | **(나) 강** |
| 15 술후 신경 손상 | 환자 54세 남, `불안하게 묻는다` | 환자의 호소와 질문 | 사정·설명하는 쪽 | `Let me check the strength and sensation in your hand.` | `Let me test the grip in your hand.` | 간호사 → 환자 | **✓** |
| 16 시력 손상 | 환자 63세 여, `다급하고 떨리는 목소리로 묻는다` | 환자의 말이지만 **학습자가 16.0·16.3으로 물을 것(흐림·어두움·한쪽)을 미리 다 말함** | 사정·긴급 보고하는 쪽 | `Tell me exactly what you can and can't see.` | `Please tell me what you can see with each eye.` | 간호사 → 환자 | **✓**(약한 (다) — 환자가 놀라서 증상을 말하는 것은 자연스럽다. 바꾼다면 아래 제안 값) |
| 17 구획증후군 | 회복실간호사 anxious, `다급히 소견을 전한다` | **학습자의 보고**(17.0 팽팽함 + 17.1 과도한 통증 + 진단명) | 징후를 인지·보고하는 쪽 | `The compartment feels tense and firm.` | `The calf is swollen and tight, and the pain is out of proportion.` | 회복실 → 동료 | **(나) 강** |
| 18 횡문근융해 | 회복실간호사 anxious, `소견과 계획을 함께 전한다` | **학습자의 보고**(18.0 찻빛 소변 + 18.1 rhabdo) | 소견을 보고하는 쪽(goals 2 `검사와 보고를 신속히 진행한다`는 [범위], K3) | `The urine is dark, tea-colored.` | `His urine is dark and the output is low.` | 회복실 → 동료 | **(나) 강** |
| 19 장시간 재평가 | 회복실간호사, `단계별로 짚어 확인한다` | **학습자의 제안**(19.0 전신 피부·신경 재평가 + 19.1 여덟 시간 + 19.2 인계 전) | 재평가·기록하는 쪽 | `Let's do a full skin and neuro reassessment.` | `I'm doing a full skin and neuro check after this long case.` | 회복실 → 동료 | **(나) 강** |
| 20 손상 기록·보고 | 회복실간호사, `사실 위주로 기록을 정리한다` | **학습자의 말**(20.0 기록 + 20.1 사건 보고 + 20.2 정확히) | 기록·보고하는 쪽 | `I'm documenting the injury with objective findings.` | `I've examined the injury and noted what I can see.` | 회복실 → 동료 | **(나) 강** |

**패턴 — 상대가 학습자와 같은 일을 하는 같은 직군이고, persona 말투가 학습자를 묘사한다(19상황).** 0~14는 순회간호사 ↔ 순회간호사, 17~20은 회복실간호사 ↔ 회복실간호사. personality·speakingStyle(`체위를 하나씩 확인한다`·`각도를 짚어 조정한다`·`소견과 계획을 함께 전한다` 등)은 모두 학습자가 할 일을 적었고, tagline은 학습자 KP 둘을 이어 붙였다. 롤플레이에서 상대가 학습자의 말을 먼저 다 해 버려 학습자가 같은 말을 되풀이하게 된다.

**강약:** 저작 중 메모에서는 1·2·3·4·7·8을 중으로 적었으나, tagline을 KP와 한 문장씩 다시 대어 보니 19상황 모두 tagline이 학습자 KP 둘의 내용(1은 1.0·1.1, 2는 2.0·2.1, 3은 3.0·3.1, 4는 4.0·4.2, 7은 7.0·7.1, 8은 8.0·8.1)을 거의 그대로 담고 있어 **강으로 통일**했다. 중으로 둘 만한 차이(상대가 '같이 하자'는 제안 꼴이라 학습자가 동의하며 이어 갈 여지)는 다른 상황에도 똑같이 있어 가르는 기준이 되지 못한다.

**맞추는 방향(권고): 상대를 "같은 직군의 신규 간호사"로 정하고 tagline을 그 사람이 묻는 말로.** 묶음 11 결정 4의 선택 A(persona.sub를 뉘앙스 청자로)를 글자 그대로 따르면 0~13·17~20은 청자가 `동료 간호사`라 sub가 바뀌지 않는다. 그래서 청자를 **신규(오리엔테이션 중인) 간호사**로 좁힌다 — sub `신규 순회간호사`(0~14), `신규 회복실간호사`(17~20). 이러면 (1) 새 tagline(상대가 묻거나 확인을 구함)과 (2) KP의 꼴(학습자가 지시·설명·보고)이 함께 맞고, (3) 한 방에 순회간호사가 둘인 이유(프리셉터와 오리엔티)도 선다. name·gender·mood는 그대로 둔다. **sub 값:** 정본 `or.yaml`에 `신규 순회간호사`는 이미 3번 쓰였고(`신규 스크럽테크` 3·`신규 간호사` 1도 있음), `신규 회복실간호사`는 **새 값**이다(`회복실간호사`는 4번 있음) — 이 주제의 선택 A는 sub 값 하나를 새로 들이는 것이다. **선택 B**(sub를 `순회간호사`·`회복실간호사`로 두고 tagline과 personality·speakingStyle만 고침)도 받아들일 만하다 — 그때도 말투는 아래처럼 묻는 쪽으로 바꿔야 상대가 학습자를 묘사하지 않는다.
- **14는 집도의로 바꾸지 않는다.** 뉘앙스 청자는 집도의지만 KP 14.1 `I'll clear it with the surgeon first.`와 14.4가 집도의를 3인칭으로 부르므로, 상대가 집도의면 대화 상대를 3인칭으로 부르는 꼴이 된다. 14도 신규 순회간호사로 하고 뉘앙스는 따로 선 장면이라 그대로 둔다.
- **15는 ✓**, **16도 ✓**(약한 (다) — 지시문대로 바꿀 이유가 약한 곳은 ✓로 둠). 16을 바꾼다면 persona는 그대로, tagline만(아래, 선택).
- brief·goals는 학습자가 할 일을 적고 있어 맞다 — 그대로 두되 18 goals 2(K3 [범위])와 3(약, O1과 맞춤)만 고친다.

**새 tagline의 원칙:**
- 학습자의 판단·지시·설명·보고를 먼저 말하지 않는다 — 상대는 지금 하는 일을 말하고 묻거나 확인을 구한다.
- 새 수치나 새 임상 사실을 넣지 않는다. 장면에 이미 있는 사실(팔을 받침대에 놓음, 쇄석위, 복와위, 긴 수술)만 쓴다.
- 상황끼리 같은 문장을 돌려쓰지 않는다.
- 학습자의 첫 keyPhrase와 order 첫 줄이 **응답**으로 이어지게 한다. K를 유지할 때와 바꿀 때 모두 이어지게 썼다(19만 둘로 나눔).
- 스크립트 확인(`_reviewA_or-position-injury_tagchk.txt`): 학습자 문장 105·order 줄 84와 3단어 이상 겹치는 것은 사물·자리 이름뿐(6 `on the board` ↔ order 6 첫 줄, 10 `the arm board` ↔ 10.1). 뉘앙스 오답과 부딪히는 것 0.

**공통 제안 값(0~14):** sub `신규 순회간호사` · personality `성실하지만 경험이 적음` · speakingStyle은 상황별(아래). **(17~20):** sub `신규 회복실간호사` · personality는 상황별 · mood는 그대로(17·18 anxious, 19·20 neutral).

| 상황 | 현재 값 | 문제 | 제안 값 | 권고 | 부딪히는 오답 |
|---|---|---|---|---|---|
| 0 | personality `세심하고 꼼꼼함` · speakingStyle `체위를 하나씩 확인한다` · tagline `Let's tuck the arms with the forearms supinated so we take pressure off the ulnar nerves.` | 학습자의 0.0을 상대가 먼저 함 + **붙인 팔에 뒤침은 틀림**(F1·F2) | speakingStyle `하는 일을 말하고 주의할 점을 묻는다` · tagline `I'm putting the arms out on the boards now — anything I should watch for?` (팔 받침대 장면 — 0.0을 두어도 맞게 됨, S1과 같은 장면) | **강 [사실]** | 없음 |
| 1 | personality `해부학에 밝음` · speakingStyle `압박점을 짚어 설명한다` · tagline `In lithotomy the fibular head presses right on the peroneal nerve — let's pad and check the legs.` | 1.0·1.1을 상대가 먼저 함, persona가 학습자 묘사 | speakingStyle `다음 단계를 알리고 볼 것을 묻는다` · tagline `We're lifting the legs into lithotomy now — what should I keep an eye on?` | 강 | 없음 |
| 2 | personality `체계적이고 철저함` · speakingStyle `목록대로 점검한다` · tagline `Before we drape, let's do a full pressure-point check — heels, elbows, sacrum, and occiput.` | 2.0·2.1을 그대로 먼저 함 | speakingStyle `진행해도 되는지 묻는다` · tagline `They're ready to drape — can I tell them to go ahead?` | 강 | 없음(swap 2 오답 `I looked earlier… go ahead and drape away`는 학습자 쪽 오답이라 상대의 질문과 부딪히지 않고, 오히려 이 질문에 대한 틀린 답의 꼴) |
| 3 | personality `섬세하고 조심스러움` · speakingStyle `조용히 확인한다` · tagline `Eyes are taped and lubricated — we don't want any corneal abrasion during the case.` · brief `각막 손상을 막도록 눈을 보호하세요.` · goals 1 `각막 보호 조치를 적용한다` | 3.0·3.1을 먼저 함. brief·goals가 학습자가 직접 눈을 보호하는 것으로 읽힘(F4 — 대개 마취 담당자) | speakingStyle `할 일이 있는지 묻는다` · tagline `He's asleep now — do I need to do anything about his eyes?` · (약) brief `각막 손상을 막도록 눈 보호 상태를 확인하세요.` · goals `['각막 보호 조치를 확인한다', '안구 압박을 예방한다']` | 강(brief·goals는 약) | 없음 |
| 4 | personality `관찰력이 좋음` · speakingStyle `하나씩 확인하며 말한다` · tagline `Let me check the ears and nose aren't folded or pinched under the headrest.` | 4.0·4.2를 먼저 함 | speakingStyle `괜찮은지 확인을 구한다` · tagline `His head's on the headrest now — does everything look okay to you?` | 강 | 없음 |
| 5 | personality `안전에 민감함` · speakingStyle `차분히 고정 상태를 확인한다` · tagline `I'll pad under the safety strap so it holds without digging into the skin.` | 5.0을 그대로, 5.1도 먼저 함 | speakingStyle `해 놓은 것을 보여 주고 묻는다` · tagline `I'm putting the strap on now — is it okay like this?` | 강 | 없음 |
| 6 | personality `정확하고 신중함` · speakingStyle `각도를 짚어 조정한다` · tagline `Keep the arm abducted under ninety degrees so we don't stretch the brachial plexus.` | 6.0·6.1을 먼저 함 | speakingStyle `자기가 놓은 자리를 봐 달라고 한다` · tagline `I've set the arm on the board — how does that look to you?` | 강 | 없음 |
| 7 | personality `지속 관찰에 성실함` · speakingStyle `시간을 짚으며 제안한다` · tagline `This case is running long — let's reassess the pressure points and skin integrity now.` | 7.0·7.1을 먼저 함 | speakingStyle `남은 시간 동안 할 일을 묻는다` · tagline `We're still a while from closing — anything we should do in the meantime?` | 강 | 없음 |
| 8 | personality `위험 인식이 높음` · speakingStyle `주의 깊게 확인한다` · tagline `In prone, the face is dependent — let's confirm the eyes are clear and watch for facial edema.` | 8.0·8.1을 먼저 함 | speakingStyle `계속 볼 것을 묻는다` · tagline `He's prone now and they've started — anything I should keep watching?` | 강 | 없음 |
| 9 | personality `예방에 적극적` · speakingStyle `조치를 제안하며 말한다` · tagline `The sacrum and heels take the most pressure supine — let's float the heels off the bed.` | 9.0·9.1을 먼저 함 | speakingStyle `어디서 시작할지 묻는다` · tagline `He'll be flat on his back for a long one — where should I start?` | 강 | 없음 |
| 10 | personality `세심하고 정확함` · speakingStyle `각도를 확인하며 조정한다` · tagline `The arm board is a little high — let's bring the abduction back under ninety to be safe.` | 10.0·10.1을 먼저 함 | speakingStyle `다음 단계로 가도 되는지 묻는다` · tagline `I've set up the arm board — okay to start draping?` | 강 | 없음(swap 10 오답 `It's a little high, but… probably be fine`은 학습자 쪽 오답) |
| 11 | personality `개별 사정에 능함` · speakingStyle `환자 상태를 근거로 조정한다` · tagline `This patient is quite thin, so the bony prominences need extra padding this case.` | 11.0·11.1을 먼저 함 | speakingStyle `늘 하던 대로 했다며 충분한지 묻는다` · tagline `I put our usual padding on him — is that enough?` | 강 | 없음(swap 11 오답 `The standard padding should be enough…`과 같은 생각을 상대가 질문으로 꺼내 학습자가 바로잡는 꼴 — 부딪힘이 아니라 맞물림) |
| 12 | personality `위험군에 주의 깊음` · speakingStyle `위험 요인을 짚어 설명한다` · tagline `She's diabetic with poor circulation, so let's be extra careful with the extremities.` | 12.0·12.1을 먼저 함 | speakingStyle `이 환자에게 다른 점이 있는지 묻는다` · tagline `She's positioned now — anything different I should know about her?` | 강 | 없음 |
| 13 | personality `관찰이 꼼꼼함` · speakingStyle `확인 결과를 담담히 알린다` · tagline `Let me check the pulses and skin temperature distal to the strap every so often.` | 13.0·13.2를 먼저 함 | speakingStyle `준비가 끝났는지 묻는다` · tagline `The strap's on across the legs — are we all set?` | 강 | 없음 |
| 14 | personality `예방에 적극적` · speakingStyle `제안하며 협조를 구한다` · tagline `Long case — with the surgeon's okay, let's micro-reposition to relieve the pressure points.` | 14.0·14.1을 먼저 함 | speakingStyle `환자를 걱정하며 할 일을 묻는다` · tagline `This case is going really long — is there anything we can do for him?` (상대를 집도의로 바꾸지 않음 — 위 설명) | 강 | 없음 |
| 15 | — | — | 그대로 | ✓ | — |
| 16 | tagline `Everything looks blurry and dark on one side since I woke up — what's happening to my eyes?` | 학습자가 16.0·16.3으로 물을 것(흐림·어두움·한쪽)을 미리 다 말함 | tagline `Something's wrong with my eyes since I woke up — what's happening?` (persona 그대로) | ✓(바꾸지 않아도 됨) | 없음 |
| 17 | personality `위험 신호에 민감함` · speakingStyle `다급히 소견을 전한다` · tagline `The calf is tense and the patient's pain is out of proportion — I'm worried about compartment syndrome.` | 17.0·17.1과 진단명을 먼저 함 | sub `신규 회복실간호사` · personality `경험이 적어 확신이 없음` · speakingStyle `본 것을 조심스럽게 묻는다` · tagline `Can you come look at his leg? Something doesn't seem right to me.` (mood anxious 그대로) | 강 | 없음(swap 17 오답 `This is definitely compartment syndrome.`의 진단 단정을 상대가 하지 않음) |
| 18 | personality `근거 중심적` · speakingStyle `소견과 계획을 함께 전한다` · tagline `After that long case the urine looks tea-colored — I'm thinking rhabdo from prolonged pressure.` · goals 2 `검사와 보고를 신속히 진행한다` | 18.0·18.1을 먼저 함. goals 2는 간호사가 검사를 진행하는 것으로 읽힘(F7) | sub `신규 회복실간호사` · personality `경험이 적어 확신이 없음` · speakingStyle `색이 맞는지 확신 없이 묻는다` · tagline `Can you look at his urine bag? I'm not sure about the color.` · goals 2 `소견을 신속히 보고하고 검사 여부를 확인한다` (mood anxious 그대로) | 강(goals는 K3와 같이 중) | 없음 |
| 19 | personality `철저하고 체계적` · speakingStyle `단계별로 짚어 확인한다` · tagline `That was an eight-hour case — let's do a head-to-toe skin and neuro reassessment before handoff.` | 19.0·19.2를 먼저 함, persona가 학습자 묘사 | sub `신규 회복실간호사` · personality `성실하지만 경험이 적음` · speakingStyle `순서를 묻는다` · tagline — **K4를 받으면** `He just came out of that long case — where do we start?` · **K4를 유지하면** `He just came out of an eight-hour case — where do we start?` (19.1 `After eight hours…`가 상대가 말한 장면의 사실에 기대게 — KO3와 같이) | 강 | 없음 |
| 20 | personality `원칙적이고 정직함` · speakingStyle `사실 위주로 기록을 정리한다` · tagline `There's a positioning-related injury here — I need to document it accurately and file an incident report.` | 20.0·20.1·20.2를 먼저 함 | sub `신규 회복실간호사` · personality `정직하지만 절차에 익숙하지 않음` · speakingStyle `발견한 것을 알리고 할 일을 묻는다` · tagline `I found an injury on him after the case — what do we do now?` (정본의 장면 전제 '손상이 있다'는 두고, 원인(`positioning-related`)을 상대가 단정하지 않게 — swap 20 오답 `…it's probably a positioning injury…`이 원인 짐작을 기록하는 것을 오답으로 가르치므로) | 강 | 없음(swap 20 오답 `…the circulator positioned him badly`의 탓하기를 상대가 하지 않음) |

**어느 상황도 name·gender·mood·ageRange를 바꾸지 않는다.** 0~14의 speakingStyle을 상황마다 달리한 것은 같은 말투가 열다섯 번 되풀이되지 않게 하려는 것이고, 하나로 통일해도(`확인을 구하며 묻는다`) 틀리지 않는다.

### 9-2. keyPhrase 문장 결정

- **K1 척골신경 0.0** `Keep the forearms supinated to protect the ulnar nerve.` · 문제: [사실, 조건 없음] 팔 받침대 위에서는 맞지만(F1 뒤침 또는 중립, F2 손바닥 위) 조건이 없어 "팔은 늘 뒤침"으로 배운다 — 몸 옆에 붙인 팔은 중립·손바닥이 몸쪽(F1·F2). KP는 복습·플래시카드에서 장면 없이 따로 나오므로 조건이 문장 안에 있어야 한다(조건 없는 절대 규칙 → 조건 넣기 전례) · 대안 `On arm boards, keep the forearms supinated to protect the ulnar nerve.`(chunks `["On arm boards,", "keep the forearms supinated", "to protect", "the ulnar nerve", "."]`, words `[w-board, w-forearm, w-supinate, w-protect, w-ulnar, w-nerve]`, ko `팔 받침대 위에서는 척골신경을 보호하도록 아래팔을 뒤침 자세로 두세요.`) · **권고: 바꾸기(중).** seed 0을 팔 받침대 장면으로 고치고(§9-1) S1(권함 안)을 받으면 장면 안에서는 지금 문장도 맞으므로 유지해도 위험은 작다. **S1의 다른 안(몸에 붙이는 장면)을 쓰면 반드시 바꾼다(강).** 연쇄: w-protect·w-ulnar·w-nerve 예문 exKo(새 0.0), W15(w-forearm·w-supinate 예문, 약). 뉘앙스·order 0에는 뒤침이 나오지 않아 연쇄 없음.
- **K2 술후 저림 15.1** `Some positioning-related numbness can happen and often improves.` · 문제: [범위·단정 위로] 환자가 "자세 때문이냐"고 물은 데(tagline 15) 이 말로 답하면 원인을 사실상 인정하고 호전을 예측한다. 원인·경과는 의사가 평가하고(F8 — 7명 중 3명은 2년 뒤에도 증상), **같은 상황 swap 15는 `It's from the way you were lying, and it should get better soon.`을 오답(원인·호전 단정)으로, slider 15는 `It could be from positioning…`을 비정답으로 가르친다** — KP가 뉘앙스의 오답을 정답으로 가르침 · 대안 `I can't say yet what's causing the numbness.`(chunks `["I can't say yet", "what's causing", "the numbness", "."]`, words `[w-numbness]`, ko `아직은 저림의 원인을 말씀드릴 수 없어요.`) — 모른다고 정직하게 말하고 15.2 `I'll document this and have the team evaluate it.`로 이어짐 · **권고: 바꾸기(중~강).** 연쇄: w-numbness 예문 exKo(새 15.1), W7(w-improve word-remove, swap 15 words에서 빼기). 유지하면 N2(swap 15 오답 바꾸기)와 chunks(§9-3).
- **K3 횡문근융해 18.2** `Let's send a CK and notify the team.` · 문제: [범위] 오더 없이 간호사가 검사를 보내는 꼴(F7 — 피부를 찌르는 검사는 오더·프로토콜이 있어야). **swap 18 오답 `I'll send a CK now so the results are ready for the team.`과 거의 같은 말**이고, swap 18 정답·why, order 18 줄 3 `We'll follow his orders for labs and fluids.`과 반대로 가르침 · 대안 `Let's notify the team and ask whether to send a CK.`(chunks `["Let's notify", "the team", "and ask whether", "to send a CK", "."]`, words `[w-notify, w-team, w-send, w-ck]`, ko `팀에 알리고 CK 검사를 보낼지 물어볼게요.`) · **권고: 바꾸기(중).** 연쇄: w-send·w-ck·w-notify 예문 exKo(새 18.2), seed 18 goals 2 `소견을 신속히 보고하고 검사 여부를 확인한다`(§9-1). 유지하면 N3(swap 18 오답·why 바꾸기)와 goals 2만이라도 고침.
- **K4 장시간 재평가 19.1** `After eight hours we check every pressure point.` · 문제: (약) 홀로 읽으면 "여덟 시간이 지나야 확인한다"는 규칙(F9 — 그런 기준 없음, 재평가 간격은 팀·기관이 정함). ko `여덟 시간이 지나면…`이 그 뜻을 굳힘. B는 오답 쪽에 `수술 중에도 주기적으로 다시 확인해요`를 두어 오독을 막았다 · 대안 `After a long case like this, we check every pressure point.`(chunks `["After a long case", "like this,", "we check", "every pressure point", "."]`, words `[w-check, w-pressure, w-point]`, ko `이렇게 긴 수술 뒤에는 압력점을 전부 확인해요.`) · **권고: 바꾸기(약, 유지해도 됨).** 연쇄: w-eight 고아 → word-remove(W5). 유지하면 KO3(ko를 장면의 사실로) + W5(19.1에서 w-eight 태그 빼고 word-remove) + seed 19 tagline을 `an eight-hour case`로(§9-1).
- **유지 권고(검토함):**
  - 7.0 `We're past the two-hour mark — let's reassess pressure points.` — 장면의 사실(두 시간이 지났다)이고 '두 시간마다'라는 규칙을 말하지 않음. 정해진 간격처럼 말하는 7.4만 S2.
  - 3.0 `The eyes are lubricated and taped shut.` — 누가 했는지 말하지 않는 상태 보고라 순회간호사가 확인하고 말하는 꼴(F2·F4). order 3 줄 1만 O1.
  - 2.2 `Everything's padded and nothing's compressed.` — 2.0·2.1로 확인한 뒤의 결과 보고.
  - 5.0~5.2 — 안전대 패딩·조임은 맞음. 5.2 `Two fingers of space under the strap.`은 근거를 찾지 못했으나(F10) 틀렸다는 근거도 없어 단정하지 않음.
  - 6.0·10.0 — 90° 이하(F1·F2)와 맞음. 6.1·6.2·10.1·10.2도 맞음.
  - 13.1 `Circulation below the strap looks intact.` — 13.0 다음의 결과 보고(`looks`). 13.0·13.2는 ko만 KO1(13.0).
  - 14.0~14.2 — 작은 재배치와 집도의 동의(14.1)는 역할 경계에 맞음. 14.0은 ko만 KO2.
  - 16.0~16.2 — 시력 변화는 지금 의사에게(F3 긴급 협진). 16.1 `right away`·16.2 `very seriously`는 응급이라 맞음.
  - 17.0~17.2 — F5와 맞음(과도한 통증·팽팽함, 즉시 상급 보고). 진단을 내리지 않음.
  - 18.0·18.1 — 찻빛 소변(F6), `I'm concerned about rhabdo`는 걱정을 말하는 보고(진단 아님).
  - 15.0·15.2 — 사정하고 기록·팀 평가로 넘김(맞음).
  - 0.1·0.2·1.0~1.2·4.0~4.2·8.0~8.2·9.0~9.2·11.0~11.2·12.0~12.2·19.0·19.2·20.0~20.2·7.1·7.2·13.2 — 사실·범위 문제 없음.
  - **화자:** 63문장 모두 학습자(간호사) 목소리 — (가) 0. 대화 상대를 3인칭으로 부르는 KP 0(14.1 `the surgeon`은 상대가 집도의가 아니어서 맞음 — §9-1 14).

### 9-3. keyPhrase chunks 구 경계(보고만 — 대안은 V8 조각 수를 지킴, 모두 함수로 확인)

- 0.2 `the arm isn't / pressing against`(주어+조동사를 끊음) → `["Make sure", "the arm", "isn't pressing", "against the rail", "."]`
- 2.1 `and back / of the head`(명사구를 끊음) → `["Heels, elbows,", "sacrum,", "and back of the head", "."]`
- 3.2 `Nothing should / rest against` → `["Nothing", "should rest", "against the eyes", "."]`
- 4.0 `the ear isn't / folded under` → `["Let me", "make sure", "the ear", "isn't folded under", "."]`
- 4.2 `Nothing on / the face`(전치사구를 끊음) → `["Nothing", "on the face", "is being pinched", "."]`
- 11.0 `are at / higher risk` → `["This patient is thin,", "so bony prominences", "are", "at higher risk", "."]`
- 12.0 `with compromised / circulation`(명사구를 끊음) → `["She's diabetic", "with", "compromised circulation", "."]`
- 17.1 `Pain is / out of proportion` → `["Pain", "is out of proportion", "to the exam", "."]`
- 18.0 `The urine is / dark,` → `["The urine", "is dark,", "tea-colored", "."]`
- 19.2 `before we / hand off` → `["Document findings", "before", "we hand off", "."]`
- (약) 13.2 `perfusion periodically`(목적어와 부사가 한 조각) → `["I'll recheck", "perfusion", "periodically", "."]`
- (약) 17.2 `We need to / escalate this` → `["We need", "to escalate this", "immediately", "."]`
- K2를 유지할 때: 15.1 `and often / improves` → `["Some positioning-related numbness", "can happen", "and often improves", "."]`

KP 13개(10 + (약) 2 + K 유지 때 1). 비KP 11개는 §5-1 S3(6 + (약) 5).

---

## 10. B에게 넘길 것(참고)

- **en이 바뀌어 v46 필드를 새로 쓸 곳:** 0.3(S1) · 7.4(S2). KP를 바꾸기로 하면 0.0·15.1·18.2·19.1(K1~K4). 새 18.2(K3)는 `ask whether to send a CK`가 요점이라, 오답이 '혼자 보낸다'·'교대까지 미룬다' 꼴이면 swap 18과 같은 기준이 된다. 새 15.1(K2)은 오답이 원인·호전을 단정하는 말이면 swap 15와 맞물린다.
- **ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳:** 13.0(KO1) · 14.0(KO2) · 19.1(KO3, K4를 유지할 때만).
- **chunks만 바뀌는 곳:** §5-1 S3의 11문장(6 + 약 5), KP는 §9-3을 받으면 그 문장들. `blank`가 바뀐 조각을 가리키면 함께 맞춘다.
- **예문·exKo:** w-palm(새 0.3, S1) · w-protect·w-ulnar·w-nerve(새 0.0, K1) · w-forearm·w-supinate(W15, K1을 받을 때, 약) · w-numbness(새 15.1, K2) · w-send·w-ck·w-notify(새 18.2, K3) · w-temperature exKo(W14) · slider 12 exKo(N1).
- **단어 지우기:** w-tuck(S1 권함 안을 받으면) · w-improve(K2를 받으면, swap 15 `words`에서도) · w-eight(K4를 받든 안 받든 — 유지하면 19.1 `words`에서 먼저 뺌).
- **order:** 3 줄 1(O1 — en·ko, 줄 2~4는 그대로 이어짐) · 17·18·20 줄 3 ko(O2). 18 줄 3 `We'll follow his orders for labs and fluids.`은 K3 대안과 맞으므로 그대로. 0은 S1·seed 0을 받아도 그대로 맞음.
- **뉘앙스(조건):** K2를 유지하면 swap 15 오답·`before[1]`·note(N2), K3을 유지하면 swap 18 오답·note·why(N3). context 15 [0] `her` → `his`(C1).
- **B 검토 몫(A는 판정하지 않음):** 오답 둘 다 사실문 40/105, 정답 동사를 남긴 앞 단계 꼴 약 40곳(B 메모), 16.3 오답 오른쪽/왼쪽(A가 보기에는 성립), 2.3 오답.

---

## 11. 종합

체위 손상 예방의 큰 줄기 — 압력점 점검, 팔 외전 90° 이하, 비골두 패딩, 발꿈치 띄우기, 복와위 눈·얼굴 확인, 집도의 동의를 구한 작은 재배치, 술후 신경·시력·구획증후군·횡문근융해의 즉시 보고와 기록 — 는 맞게 가르친다. 뉘앙스는 이 주제의 역할 경계(진단·검사·처치 결정은 의사, 간호사는 사정·즉시 보고·기록)를 정확히 가르치고, 위치 분포(7·7·7)와 context 모양도 고르다. 그런데 **전완 자세 하나가 사실과 어긋난다** — 정본 tagline 0과 비KP 0.3이 '팔을 몸에 붙이며 손바닥 위(뒤침)'를 가르치는데, 붙인 팔은 중립·손바닥이 몸쪽이다(F1·F2). 그리고 **KP 둘(15.1·18.2)이 같은 상황 뉘앙스가 오답으로 가르치는 말과 같은 내용**이다. 가장 큰 구조 문제는 seed다: 상대가 학습자와 같은 일을 하는 같은 직군이고, tagline이 학습자 KP 둘을 이어 붙인 말이라 **21상황 중 19상황에서 상대가 학습자의 말을 먼저 한다.**

**개수:** 고칠 것 **27항목** = 단어 W1~W15(15) + 뉘앙스 N1~N3(3) + context C1(1) + 문장 S1~S3(3) + ko KO1~KO3(3) + order O1~O2(2). 이 가운데 **조건부 6**(W6 — S1 권함 안을 받을 때, W7 — K2를 받을 때, W15 — K1을 받을 때, N2 — K2를 유지할 때, N3 — K3을 유지할 때, KO3 — K4를 유지할 때)이고 **무조건 21**이다. 이와 별도로 사용자 결정이 **keyPhrase K1~K4(4)** 와 **seed 19상황 + 16 선택**(§9-1)이다.
- 안전·사실: **2** — S1 ★[사실](0.3 붙인 팔에 손바닥 위, F1·F2), O1 [범위](order 3 줄 1 학습자가 직접 눈을 테이프·윤활, F2·F4). W1 `chick`(비하 속어)은 ★이지만 사실·안전 항목은 아니다. S2(7.4 `in an hour`)는 시간 약속이라 고치지만 [사실]로 세지 않았다.
- 결정 목록 안의 사실·범위 항목(위 27에 넣지 않음): K1 0.0 [사실 — 조건 넣기] · K2 15.1 [범위·단정 위로](F8) · K3 18.2 [범위](F7) · seed 0 tagline [사실](F1·F2) · seed 18 goals 2 [범위](F7). K4 19.1은 (약).
- seed: (나) 19상황(0~14·17~20, 모두 강 — 0은 [사실] 겸함) · ✓ 2상황(15, 16 — 16은 약한 (다)라 tagline 바꾸기는 선택) · (가) 0. 권고는 상대를 **신규 순회간호사·신규 회복실간호사**로 좁히고 tagline을 그 사람이 묻는 말로(선택 A의 변형, 선택 B도 가능), 14는 집도의로 바꾸지 않음.
- chunks 보고: KP 13(10 + 약 2 + K2 유지 때 1), 비KP 11(6 + 약 5, 고칠 것 S3에 포함).

**원문 대조:** F1~F10(§0). 원문 확인 F2~F7·F9(F4의 분담 차이, F7의 뉴욕주, F9의 48~72시간은 2차 자료), 2차 자료 F1·F8, 확인 못 함 F10(손가락 두 개 — 유지). 핵심 판정 둘은 원문으로 받쳤다: 전완 자세는 F2(원문)가 F1(2차)과 같은 말을 하고, CK 오더는 F7(원문). 확인 못 한 것에 기대어 오류로 단정한 항목은 없다.
