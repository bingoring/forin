# or-hypothermia — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-hypothermia.yaml`(A·B 합본). 단어 150(base 158에서 8개 삭제), 상황 21(문장 112, keyPhrase 63), 뉘앙스 63(slider 21 · context 21 · swap 21 · pair 0 · reel 0).
검사기는 이미 통과했다(keyPhrase 63/63, 변경 목록 40건). 검사기 함수(`check_word_v45`·`check_sentence_v46`·`check_nuance`·`check_order`)를 직접 불러도 0건이다(`_reviewA_or-hypothermia_vcheck.py`). 아래에는 기계가 보지 못하는 것만 적었다. 대상 파일·정본·`in-or-hypothermia.json`은 수정하지 않았다. 확인용 스크립트는 `_reviewA_or-hypothermia_*.py`로만 만들었다(덤프 `_dump`, 뉘앙스 보기 `_nu`, 기계 확인 `_checks`, 검사기 직접 호출 `_vcheck`, 단어 추가 확인 `_wextra`, 대안 검증·모의 반영 `_alt`, 제안 tagline과 같은 상황 문장·오답 대조 `_tagwrong`). 출력은 같은 이름의 `.txt`에 있다.

표시:
- **[안전]** 학습자가 그대로 따라 하면 실무에서 문제가 되는 것.
- **[범위]** 간호사 업무 범위 밖. 이 주제에서는 떨림 약·혈액제제를 쓸지·상급 재가온·원인 감별·코드 지휘가 마취과(의사) 몫이다. 가온 장비(강제공기 담요·수액/혈액 가온기·세척액 가온 캐비닛·실내 온도)를 적용하고 조절하는 일은 간호사가 제조사 사용 설명과 기관 정책대로 한다. 간호사는 알리고, 묻고, 준비하고, 자기 장비로 데운다.
- **[사실]** 지침·원문과 다른 것.
- **★** 꼭 바꿀 것. **(중)** 바꾸기를 권함. **(약)** 바꾸면 좋지만 두어도 학습이 틀어지지 않는 것.

문장의 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓴다**. 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`와 order 줄도 함께 맞춘다.

## 0. 판정 기준과 원문 대조(조회일 2026-12-07)

확인 수준:
- **원문 확인** 지침·기관 문서·제조사 설명서 원문(웹·PDF)을 직접 읽었다. PDF는 `pdftotext`로 텍스트를 뽑아 읽었다.
- **2차 자료** 검색 결과 요약·초록·다른 문서의 인용으로만 확인했다. nice.org.uk·NCBI·PMC·PubMed·APSF·asahq 원문은 403·로봇 확인 화면으로 열리지 않았다.
- **확인 못 함** 근거를 찾지 못했다. **오류로 단정하지 않고**, 유지하거나 B에게 확인을 넘긴다.

| # | 사실 | 판정에 쓴 내용 | 출처(URL) | 확인 수준 |
|---|---|---|---|---|
| F1 | NICE CG65 Hypothermia: prevention and management in adults having surgery(2008, 2016 개정 점검) | 유도 전 체온을 재어 기록하고 **수술이 끝날 때까지 30분마다** 잰다. 응급이 아니면 **36.0°C 이상이어야 유도**한다. 강제공기 가온은 "set at maximum and then adjusted to maintain a patient temperature of at least 36.5°C". 환자가 노출된 동안 실내 21°C 이상. 500 mL 이상 수액과 **혈액제제는 가온 장치로 37°C**로 데운다. 세척액은 온도 조절 캐비닛에서 38~40°C. 저체온은 중심 체온 36.0°C 미만. 회복실에서는 도착 때 재고 **15분마다** 재며, 36.0°C 미만이면 강제공기 가온을 하고 적어도 30분마다 잰다. 36.0°C 미만이면 병동으로 보내지 않는다. | https://www.nice.org.uk/guidance/cg65/chapter/1-guidance · https://nice.org.uk/guidance/cg65/chapter/1-Guidance | 2차 자료(사이트 403, 검색 요약의 권고 문구) |
| F2 | 3M Bair Hugger Model 750 서비스 설명서(강제공기 가온기 제조사 자료) | 경고 3 "**Do not warm patients with the temperature management unit hose alone.** Thermal injury may result. Always connect the hose to a Bair Hugger blanket or Bair Paws gown before providing therapy." 경고 8: 호스가 피부에 직접 닿지 않게. 경고 1: 관류가 나쁜 환자를 감시 없이 두지 않는다. 금기: 대동맥 교차 겸자 중 하지를 데우지 않는다. 주의 2 "Monitor the temperature and cutaneous response of patients who are incapable of reacting, communicating and/or who are without a sense of feeling **every 10-20 minutes or according to institutional protocol**. … **Adjust air temperature or discontinue therapy when the therapeutic goal is reached** or if vital sign instability occurs. **Notify physician of vital sign instability immediately.**" 설정은 Ambient·32·38·43°C(High). 다른 모델(775·505 등) 설명서 검색 요약에도 같은 호스 경고가 있다(2차). | https://ia903208.us.archive.org/4/items/manual_3M_Bair_Hugger_Model_750_Service_Manual/3M_Bair_Hugger_Model_750_Service_Manual.pdf | 원문 확인 |
| F3 | AORN 기사 "Maintaining Normothermia in the Perioperative Period"(Delgado & Mitzova-Vladinov, 2025-07-15) | 저체온은 "a core temperature less than 36° C (96.8°F)". 수술실 입실 전 30분 사전 가온이 가장 좋은 방법이지만 "**Prewarming does not prevent a decrease in body temperature after induction**"(줄여 줄 뿐). 장비는 "following the manufacturer instructions for use". 호스를 가운·담요 없이 쓰거나 피부에 바로 대면 화상 위험. 장비를 쓰는 동안 체온을 감시. 실내 온도를 올리는 것도 한 방법. AORN 2019 지침 본문은 유료라 읽지 못했다. 미리보기 검색 요약(2차): 유도 뒤 재분포로 중심 체온이 0.5~1.5°C 떨어질 수 있고, 떨림은 통증·두개내압·안압을 올릴 수 있다. | https://www.aorn.org/article/maintaining-normothermia-in-the-perioperative-period | 원문 확인(AORN 2019 지침 본문은 2차) |
| F4 | AAGBI Quick Reference Handbook 2-8 "Peri-operative hyperthermia"(NHS Lothian Right Decisions 게재, 2019-08-31 점검) | 첫 단계 "Call for help. Inform theatre team of problem. Measure and record core temperature." "**Remove cause of hyperthermia including any insulation and heating devices.**" "**Make an initial diagnosis of the cause as this affects further management**". 원인 목록에 "Excessive insulation, high ambient temperature, external warming devices… (most common)"과 "Malignant hyperthermia crisis (late sign)"가 함께 있다. 39°C 이상은 임상 응급. | https://www.rightdecisions.scot.nhs.uk/sjh-theatres-and-anaesthetics/anaesthetic-emergencies/2-8-peri-operative-hyperthermia/ | 원문 확인 |
| F5 | 수술 중 고체온 감별(악성 고열) | MHAUS 위기 대응 페이지: 39°C를 넘으면 식히고 38°C 아래로 내려가면 멈춘다, 도움을 부르고 핫라인에 연락. MHAUS FAQ: 징후는 심박 증가·대사 증가·근강직·발열. Sessler 2008(Anesthesiology 109:318): 수술 중 고체온은 악성 고열보다 **과도한 가온**·감염성 발열·부적합 수혈 같은 다른 원인이 더 흔하고, "any perioperative hyperthermia requires diagnostic attention", 악성 고열은 빈맥과 EtCO2 상승으로 먼저 드러나고 체온은 늦다. 정본 `or-malignant-hyperthermia`(읽기만)는 EtCO2가 가장 이른 징후이고 갑자기 오르면 바로 알리며 "Let's alert anesthesia"를 가르친다. | https://www.mhaus.org/healthcare-professionals/managing-a-crisis/ · https://mhaus.org/faqs/category/frequently-asked-questions-about/about-mh · (Sessler 2008은 검색 초록) | MHAUS 원문 확인 · Sessler 2차 자료 |
| F6 | 저체온과 응고·출혈 | Rajagopalan 2008(Anesthesiology 108:71–7) 메타분석 초록: 1°C 미만의 경한 저체온도 출혈량을 약 16%(4~26%), 수혈 상대 위험을 약 22%(3~37%) 늘린다. | (검색 초록) | 2차 자료 |
| F7 | 심한 저체온에서 거친 움직임과 부정맥 | WMS 우발적 저체온 진료 지침: 심실세동을 막으려고 부드럽게 다루고 수평을 유지(강한 권고). BMJ Best Practice·영국 국방부 자료: 30°C 미만에서 부드러운 취급이 중요. RCEM: 근거는 주로 동물 연구. **모두 우발적(사고) 저체온 자료이고 수술 중 저체온 자료가 아니다.** | (검색 요약) | 2차 자료 |
| F8 | 떨림 | 떨림은 산소 소비·이산화탄소 생성·심장 부담을 늘린다. 약물 가운데 메페리딘이 가장 효과적(25 mg, NNT 2.7)이고 처방이 필요한 약이다. 피부를 데우는 것이 먼저다. | (검색 요약) | 2차 자료 |
| F9 | 정상체온 범위 | 정상체온 36~38°C(96.8~100.4°F), 저체온은 36°C 미만(F3 원문과 같음). ASPAN 2010 정상체온 지침 본문과 FDA 2017 강제공기 가온 서한 본문은 읽지 못했다(AORN 사설은 FDA가 "임상적으로 필요할 때 계속 쓰라"고 했다고 적음). | (검색 요약) · F3 | 2차 자료(ASPAN·FDA 본문은 확인 못 함) |

**판정 기준(이 주제):**
- **강제공기 가온.** 호스는 반드시 전용 담요·가운에 연결한다(F2 원문, F3 원문). 처음에는 높게 두고 목표에 이르면 조절한다(F1 2차, F2 원문 "Adjust air temperature … when the therapeutic goal is reached"). 그래서 13.2 `maximized`·1.2 `appropriate temperature`는 틀린 말이 아니다.
- **목표 체온.** 36°C 미만이 저체온이다(F3 원문). `above 36 degrees`는 이 기준과 맞는다. 미국 수술실의 중심 체온은 섭씨로 말하고, 화씨 36도는 사람 체온일 수 없으니 단위가 헷갈리지 않는다.
- **재는 간격.** 수술 중 중심 체온을 15분·10분마다 재라는 지침 문구는 찾지 못했다. NICE는 수술 중 30분, 회복실 15분이다(F1 2차). 3M 설명서의 "10~20분마다"는 **장비 아래 피부 반응과 체온 감시**이지 중심 체온 기록 간격이 아니다(F2). 6.2 `every fifteen minutes`·11.2 `ten minutes`는 지침보다 잦은 쪽이라 해롭지 않다. 다만 지침이 정한 간격이 아니므로 why가 "간격은 기관 정책"이라고 짚어야 한다.
- **재분포와 사전 가온.** 유도 직후 열이 몸 중심에서 바깥으로 옮겨 가 중심 체온이 떨어지고, 사전 가온은 그 하강을 **줄인다**(막지는 못한다)(F3 원문·2차). 12.0·12.1은 사실과 맞는다.
- **가온 뒤 체온이 오를 때(20).** 가온 장비를 줄이거나 끄는 것은 맞다(F2·F4 원문). 그러나 **팀(마취과)에 알리고 원인을 감별하는 것이 첫 단계**에 함께 있고, 악성 고열도 감별 목록에 있다(F4 원문, F5). 이 장면의 설정(brief)이 과가온이라 "가온을 줄인다"는 맞지만, 마취과에 알리는 말이 keyPhrase에 없다. **확인된 사실 오류가 아니라 빠진 단계**로 본다.
- **위기 15~19의 역할.** 간호사는 본 것을 알리고 도움을 부르고 자기 장비로 데우고 카트를 준비한다. 원인을 단정하거나, 약·혈액제제·상급 재가온·코드를 정하는 말은 마취과 몫이다. 떨림 약은 처방이 필요하다(F8).
- **19.2 `cold hearts are irritable`.** 심한 저체온에서 부드럽게 다루라는 것은 우발적 저체온 자료의 권고다(F7, 2차). 사실로 틀렸다고 하지 않는다. 판정은 화자(상대가 할 말인가)와 같은 상황 context 카드와의 충돌로 한다(§2·§9-2).

---
