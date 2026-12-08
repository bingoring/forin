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

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 3 | 소리·철자가 닮은 말로 골랐다. 그러나 **정답으로도 맞는 오답이 둘**이다(maximal `maximum` — `maximum warming`은 같은 뜻, maximized `maximum`). (약) go under `go out`(구어로 '의식을 잃다'), back off `back up`(뒤로 물러서다)도 정답과 겹친다. **품사가 다른 오답이 61단어에 걸쳐 있다**(§7 둘째 표). 불쾌한 오답 하나(`chick`), (약) `nerd`(놀림말) |
| 2 distractorsKo·다른 뜻 | 4 | 길이 위반은 없다. 정답 단어의 다른 뜻을 쓴 오답 1(measure `측정값` — ko는 `조치`), 정답과 가까운 뜻 1(demand `소모` — 산소 요구와 산소 소모). **단어 은행 안에서 ko가 같은 쌍이 둘**(place·put `놓다`, close `가까이`·closeby `가까이에`) |
| 3 cue | 3 | 정답 영어 노출 0. **ko를 그대로 되풀이한 cue 12개**(스크립트 6: soon·start·first·early·throughout·demand, 눈으로 6: comfortable·close·handle·back off·cardiac·surgeon). 약한 되풀이 8개(surgery·case·normothermic·normothermia·induction·down·warm·old). degree(`도`)는 스크립트가 잘못 잡은 것이다 |
| 4 chips·decoyChips | 3 | 다른 경로로 정답을 만드는 조합 0. 그러나 **불쾌한 조각이 셋**이다(w-irrigation `gay`, (중) w-comfortable `fart`, (약) w-adult `dolt`). 넷(`gay`·`fart`·`dolt`, 오답의 `chick`)과 (약) `nerd` 모두 검사기의 `OFFENSIVE_CHIPS`에 없다. 눈으로 찾은 뒤 확장 목록(`_wextra.py`)으로 전수 대조했다 |
| 5 뉘앙스 사실 | 3 | **slider 20이 가온을 끄는 말을 오답으로 가르친다**(F2·F4 원문은 끄거나 치우라고 함). **slider 10이 간호사의 일(혈액을 가온기에 거치게 하기)을 하고 있다고 알리는 말을 오답으로 가르친다.** 같은 카드 why·swap 10 정답·context 10 맞는 장면은 그것이 간호사의 일이라고 한다. swap 20 why에 마취과에 알리는 단계가 빠졌다(slider 20 why에는 있다, F4). 재는 간격(15분·10분)이 기관 정책이라는 말이 why에 없다(§0) |
| 6 뉘앙스 설계 | 3 | **slider 3은 가볍게 청하는 말을 오답으로 둔다.** 그 오답은 KP 3.0과 거의 같고(0.86), context 3 맞는 장면과 tagline 3도 청하는 말이다. slider 2·13 오답 [1]이 같은 상황 비KP 2.3·13.4와 거의 같다(0.80). swap 3 정답에 카드 words가 하나도 없다. context 19 어색한 장면은 듣는 사람이 다른 장면이 아니라 같은 마취과 의사에게 강의하는 말이고, KP 19.2와 부딪힌다. 위치 분포(7/7/7 셋 다), context word 21/21, swap before 21/21은 좋다 |
| 7 결정 11 | 3 | 변경 40건(삭제 8·단어 ko 8·문장 태그 24)은 모두 타당하다. 놓친 것: **w-warmer ko `온풍기`**(태그된 7문장 중 4문장이 수액·혈액 가온기라 틀린 ko), 3.1 `A warmer room`(비교급 형용사)에 붙은 w-warmer 태그, place·put과 close·closeby의 같은 ko, 문장에서 늘 부사 `gently`로 쓰는 `gentle` 헤드워드, start·trend·back off·drop ko의 품사·뜻 |

**seed(§9-1): 21상황 가운데 20상황을 고친다(5만 그대로).** tagline이 학습자 문장 X.3과 같은 문자열인 곳은 없다. 대신 16상황(0·1·2·3·4·6·7·8·9·11·12·13·14·16·17·20)은 tagline이 학습자의 제안·설명이고 상대의 말투·성격(speakingStyle·personality)도 학습자를 묘사한다((나)+(다)). 10·15·18은 상대의 말투로 학습자의 다음 말을 먼저 한다((다)). 18은 goals[1]도 [범위]다. 19는 KP 19.2가 상대(코드를 지휘하는 마취과 의사)의 목소리이기도 하다((가)).

---

## 2. 사실 오류·심각한 문제

1. **★ [범위] slider 10이 간호사의 일을 오답으로 가르친다.** 오답 [1] `I'm running the blood through the warmer now.`는 간호사가 맡은 일을 하고 있다고 알리는 말이다. 같은 카드의 why가 "간호사는 가온기를 거치게 하는 일을 … 해요"라고 쓰고, swap 10 정답 `I'll run each unit through the blood warmer before it goes in.`과 why `가온기를 거치게 하는 것은 간호사의 일이에요`, context 10 맞는 장면, 비KP 10.3 `Let's run the blood through the warmer too.`(유사도 0.84)도 같은 말이다. 정답 [0] `Are we running the blood through the warmer?`는 간호사의 일을 마취과 의사에게 묻는 꼴이다 → N2.
2. **★ slider 3이 같은 상황의 다른 카드와 반대로 가르친다.** 오답 [1] `Could we raise the room temperature a bit?`는 KP 3.0 `Let's raise the room temperature a bit.`과 거의 같다(0.86). 정답 [2] `Raise the room temperature before she's wheeled in.`은 동료 순회간호사에게 하는 명령이다. 그런데 context 3 맞는 장면과 tagline 3은 가볍게 청하거나 제안하는 말을 가르친다 → N1.
3. **★ w-warmer의 ko `온풍기`가 틀렸다.** 이 단어가 태그된 7문장 가운데 4문장(2.2·2.5·10.2·10.3)이 **수액·혈액 가온기**이고, 2문장(1.0·13.2)은 강제공기 가온기, 1문장(3.1 `A warmer room`)은 비교급 형용사다. 학습자는 `fluid warmer`·`blood warmer`를 "온풍기"로 배우고, 3.1에서는 뜻이 다른 말에 같은 단어 카드가 붙는다. 뉘앙스 slider 10·context 10·swap 10(혈액 가온기)도 이 단어를 쓴다 → W9·W10.
4. **(중) [범위] KP 15.0 `Her hypothermia is impairing coagulation.`** — 상대가 마취과 의사인데, 출혈의 원인을 간호사가 단정한다. 같은 상황 slider 15 why가 "원인을 단정하지 않고"라고 가르치는 것과 부딪힌다. 저체온이 응고를 떨어뜨리는 것 자체는 사실이다(F6, 2차) → §9-2 K3.
5. **(중) KP 19.2 `Handle her gently — cold hearts are irritable.`** — 코드를 지휘하는 마취과 의사에게 다루는 법을 지시하고 이유까지 가르친다. 상대가 할 말이다((가)). context 19의 어색한 장면은 같은 마취과 의사에게 `…her cold heart is irritable and prone to arrest.`라고 강의하는 말을 틀렸다고 가르쳐서, KP와 같은 상황 카드가 부딪힌다. 부드럽게 다루라는 내용은 우발적 저체온 자료의 권고와 맞다(F7, 2차) → §9-2 K4 · C1.
6. **(중) KP 5.2 `We'll keep you warm and comfortable during surgery.`** — 간호사 혼자 지킬 수 없는 약속이다. 유도 직후 재분포로 중심 체온이 떨어지고 사전 가온도 그것을 줄일 뿐이다(F3 원문). 오너 기준의 "지킬 수 없는 약속" → §9-2 K1.
7. **(중) 상황 20(과가온)에서 아무도 마취과에 알리지 않는다.** F4(원문)는 체온이 오를 때 첫 단계로 도움을 부르고 팀에 알리며, 원인을 먼저 가리라고 한다. 원인 목록에 과도한 가온과 악성 고열이 함께 있다(F4·F5). 지금은 tagline `We overdid the warming — she's up to 38.5 now, so let's back off and cool her down.`이 원인을 단정하고 "식히자"고 하며, KP 20.0~20.2·order·swap 20 why 어디에도 마취과에 알리는 말이 없다. slider 20 why만 "마취과에도 수치와 추세를 알려요"라고 쓴다. 이 장면의 설정(brief)이 과가온이라 "가온을 줄인다"는 맞으므로 **사실 오류가 아니라 빠진 단계**로 본다 → §9-1 상황 20 · N8 · §10 order 20 줄 2.
8. **seed 20상황에서 tagline이 학습자의 말을 먼저 하고, 그중 16상황은 상대의 말투도 학습자를 묘사한다** → §9-1. 18(goals[1])은 상급 재가온을 간호사가 정하는 꼴이다([범위]).
9. **[범위] 비KP 17.4 `I'll watch his saturation closely and consider medication.`** — 떨림 약은 처방이 필요하다(F8). 간호사가 약을 "고려하겠다"고 한다 → S3.
10. **불쾌한 조각과 오답:** distractorsEn w-check `chick`(여성을 낮잡는 속어), decoyChips w-irrigation `gay`, (중) w-comfortable `fart`, (약) w-adult `dolt` → W1 · W2.
11. **정답이 둘이 되는 오답과 같은 ko:** w-maximal `maximum`, w-maximize `maximum`, 은행 안 같은 ko(place·put `놓다`, close·closeby `가까이(에)`), 다른 뜻 dKo(measure `측정값`) → W3 · W4 · W7 · W11 · W12.
12. **(중) [사실] slider 20이 가온을 끄는 말을 오답으로 가르친다.** 오답 [1] `Turn the warming off right now.`은 F2 원문("discontinue therapy when the therapeutic goal is reached")·F4 원문("Remove … heating devices")에 맞는 처치다. why는 끄기와 모두 벗기기를 한데 묶어 "체온이 반대로 떨어질 수 있다"고 한다 → N5.

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

새 distractorsEn·distractorsKo는 모두 `length_tell`로 길이를 확인했고, 새 decoyChips는 다른 경로로 정답을 만드는 조합과 불쾌한 조합이 없는지 1~5조각 순열로 확인했다(`_reviewA_or-hypothermia_alt.py` → `.txt`, 213건 OK · FAIL 0). 새 cue는 정답 영어와 ko 앞 두 글자가 들어 있지 않은지 같은 스크립트로 봤다. 태그를 빼고 ko를 바꾼 뒤 상황별 단어 수(V3)·뉘앙스 words(V15)·고아 단어도 같은 스크립트로 모의 반영해 봤다(§8).

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| W1 ★ | w-check `distractorsEn` `[chick, cheek]` | `chick`은 여성을 낮잡는 속어다(묶음 11 W21, 묶음 12 W1과 같음). `cheek`는 명사라 동사 정답과 품사도 다르다 | `[chase, chuck]` |
| W2 ★ | decoyChips | w-irrigation `[er, gay]`(`gay`는 놀림말로 쓰인다) · (중) w-comfortable `[cam, fart]`(`fart`는 방귀) · (약) w-adult `[e, dolt]`(`dolt`는 바보) | irrigation `[er, ge]` · comfortable `[cam, fert]` · adult `[e, dalt]`(셋 다 다른 경로 0·불쾌 조합 0 확인). 확장 목록에 걸린 나머지 일상어 조각(`rim`·`spit`·`gin`·`rat`·`hurt`)은 둔다(§8) |
| W3 ★ | w-maximal `distractorsEn` `[maximum, minimal]` | `maximum warming`은 `maximal warming`과 같은 뜻이라 정답이 둘이다(18.0 `Despite maximal warming…`) | `[marginal, minimal]` |
| W4 (중) | w-maximize `maximized` `distractorsEn` `[minimize, maximum]` | `maximum`은 정답과 같은 뜻이고, `minimize`는 원형이라 헤드워드 꼴(과거분사)과 다르다 | `[minimized, memorized]`. 헤드워드 `maximized`는 13.2에서 형용사처럼 쓰인 분사라 그대로 둔다(묶음 12 `displaced`와 같은 판단) |
| W5 (약) | w-gounder `distractorsEn` `[go over, go out]` | `go out`은 구어로 '의식을 잃다'라 ko `마취되다`와 겹친다 | `[go over, go up]` |
| W6 (약) | w-backoff `distractorsEn` `[back up, black off]` | `back up`은 '뒤로 물러서다'로 지금 ko `물러서다`에 맞는다. `black off`는 없는 말이다 | `[pack off, kick off]`(둘 다 구동사) |
| W7 | w-measure `distractorsKo` `[측정값, 결과]` | `측정값`은 measure의 다른 뜻(재다·잼)이다. ko는 `조치` | `[일정, 결과]` |
| W8 (중) | w-demand `distractorsKo` `[공급, 소모]` | 산소 `요구`와 산소 `소모`는 이 장면(떨림)에서 거의 같은 말로 읽힌다 | `[공급, 배출]` |
| W9 ★ (결정 11, 틀린 ko) | w-warmer ko `온풍기` | 태그된 7문장 가운데 4문장(2.2·2.5·10.2·10.3)이 수액·혈액 가온기, 2문장(1.0·13.2)이 강제공기 가온기다. slider 10·context 10·swap 10(혈액 가온기)도 이 단어를 쓴다. `온풍기`는 강제공기 가온기 본체에는 쓸 수 있지만 수액·혈액 가온기에는 틀린 말이다 | ko `가온기`, distractorsKo `[냉각기, 가습기]` 그대로(길이 확인), cue 그대로(`몸이나 수액을 따뜻하게 데워 주는 기계…` — 새 ko 앞 두 글자 없음). exKo는 1.0의 새 ko(KO2)로. changes `{kind: word, fields: [ko, exKo]}`. 강제공기 가온기 본체를 가리키는 1·13의 tag·distractorsKo·order ko·order why의 `온풍기`는 틀린 말은 아니다. 단어 카드와 맞추려면 `가온기`로(약, §10) |
| W10 ★ (결정 11, 뜻이 다른 태그) | w-warmer가 3.1(KP) `A warmer room reduces the patient's heat loss.`에 태그됨 | 여기의 warmer는 비교급 형용사(더 따뜻한)다. 가온 기기가 아니다 | 3.1 words에서 w-warmer를 뺀다(`[w-reduce, w-heatloss]`). changes `{kind: sentence, fields: [words]}`. 3.1은 w-warmer의 example이 아니다. 상황 3은 15 → 14단어, 상황 3 뉘앙스 words에 w-warmer 없음(모의 반영) |
| W11 ★ (결정 11, 같은 ko) | w-place ko `놓다` · w-put ko `놓다` | 같은 ko라 듣고 뜻 고르기·짝 맞추기에서 가를 수 없다. put은 두 문장 모두 `puts her at higher risk`(3.5·6.0)라 '놓다'가 아니라 '어떤 처지에 놓이게 하다'다 | put ko `처하게 하다`, distractorsKo `[벗어나게 하다, 알려 주다]`(길이 확인). cue `누군가를 어떤 불리한 처지나 상태에 놓게 될 때 쓰는 말`은 새 ko 앞 두 글자가 없어 그대로 둔다. place는 그대로 |
| W12 (중, 같은 ko·품사) | w-close ko `가까이` · w-closeby ko `가까이에` | 핵심어가 같다. close의 distractorsKo `[먼, 넓은]`은 형용사인데 쓰임 5.5 `I'll stay close`는 부사다 | close ko `곁에`, distractorsKo `[멀리, 밖에]`. closeby는 그대로 |
| W13 (중, 결정 11 헤드워드) | w-gentle `gentle` | 유일한 쓰임 19.2 `Handle her gently`가 부사다. 결정 11의 "문장이 부사를 쓰면 헤드워드도 부사"(close→closely 선례)에 걸린다. ko `부드러운`도 형용사다 | en `gently`, ipa `/ˈdʒɛntli/`, ko `부드럽게`, distractorsKo `[거칠게, 재빨리]`, chips `[[gen, tly]]`, decoyChips `[gin, tell]` 그대로(다른 경로 0, `gin`은 일상어라 둠), distractorsEn `[jointly, evenly]`(부사, 길이 확인). id는 바꾸지 않는다. changes `{kind: word, fields: [en, ipa, ko, chips, distractorsEn, distractorsKo]}`. K4를 받아도 새 19.2에 `gently`가 남는다 |
| W14 (약, 결정 11 ko 품사) | w-start ko `시작` | 4쓰임 가운데 3쓰임이 동사(7.3 `before we start`·8.4 `Let's start`·9.4 `let's start early`)다. 명사는 6.4 `from the start` 하나 | ko `시작하다`, distractorsKo `[중단하다, 미루다]` |
| W15 (약) | w-trendv ko `추이를 기록하다` | 6.2 `I'll trend her temperature…`는 흐름을 보는 말이다. `기록하다`는 다른 동작(document)이다 | ko `추이를 보다`, distractorsKo `[예측하다, 삭제하다]` 그대로(길이 확인). 6.2 ko는 KO3 |
| W16 (약) | w-backoff ko `물러서다` | 20.3 `…so let's back off.`는 가온을 한 단계 줄이는 말이다. `물러섭시다`는 몸을 뒤로 빼는 말로 읽힌다 | ko `늦추다`, distractorsKo `[밀어붙이다, 늘리다]` 그대로(길이 확인). 20.3 ko는 S4 |
| W17 (약, 결정 11 ko 품사) | w-drop ko `떨어뜨리다` | 9쓰임 가운데 명사 3(0.4 `a small drop`·12.1·12.4 `initial drop`), 자동사 2(11.4 `keeps dropping`·12.3 `drops right after`)다. 타동사 `떨어뜨리다`만으로는 절반이 맞지 않는다 | ko `떨어뜨리다(하강)`, distractorsKo `[끌어올리다(상승), 붙잡아 두다(정체)]`(길이 확인) |
| W18 ★ cue | ko를 그대로 되풀이한 cue 12개 | soon `…곧` · throughout `…내내` · early `…일찍` · first `…가장 먼저` · comfortable `…편안하게 느끼는` · close `…가까운` · start `…시작하는 일` · handle `다루는 방식에…` · back off `…물러날 때` · demand `…요구하는 양` · cardiac `심장과 관련된…` · surgeon `…집도하는 의사` | soon `오래 기다리게 하지 않고 머지않아 — 환자에게 다시 오겠다고 할 때` · throughout `수술이 시작될 때부터 끝날 때까지 한 번도 끊기지 않고` · early `늦기 전에 앞당겨서 — 열을 잃기 시작하기 전부터` · first `다른 일에 앞서 맨 처음 순서로 — 쓰기 전에 해 둘 일` · comfortable `춥거나 아프지 않아 몸과 마음이 놓이는 상태 — 환자에게 해 주고 싶은 것` · close `환자 옆을 떠나지 않고 손이 닿을 만큼 바짝 붙어서` · start `일을 처음 손대어 출발하는 때, 또는 그렇게 출발하는 것` · handle `환자를 손으로 만지고 들어 옮길 때 — 저체온 환자는 살살 해야 한다` · back off `하던 것을 한 단계 덜 세게 하도록 손을 뗄 때 — 가온이 지나칠 때` · demand `몸이 더 많이 필요로 해서 채워야 하는 양 — 떨면 산소가 더 든다` · cardiac `가슴 속에서 피를 뿜는 기관에 관한 — 정지·리듬 앞에 붙는 말` · surgeon `수술을 직접 맡아 칼을 잡는 의사 — 세척액도 이 사람이 쓴다`(모두 W12·W14·W16의 새 ko 기준으로도 확인). degree(`도`)는 스크립트가 잘못 잡은 것이라 그대로 둔다 |
| W19 (약) cue | ko를 약하게 되풀이한 cue 8개 | surgery `…수술실에서 받는 것` · case `…수술 하나를…수술실 말` · normothermic `…정상 범위…` · normothermia `…정상 범위…` · induction `…마취 상태로…` · down `…아래쪽으로…` · warm `…따뜻한 상태로…` · old `나이가 많이 든…` | surgery `몸을 열거나 째서 고치는 치료 — 마취한 환자가 이 방에서 받는 것` · case `한 환자에게 하는 일정 하나를 세는 말 — 길어질수록 열을 더 잃는다` · normothermic `몸 온도가 기준 범위 안에 머물러 있는` · normothermia `몸 중심 온도가 기준 범위 안에 머무는 상태의 이름 — 수술 내내 지킬 목표` · induction `약을 넣어 잠들게 하는 시작 단계 — 이 직후 열이 바깥으로 옮겨 간다` · down `수치가 내려가는 쪽으로` · warm `차가운 것에 열을 더해 덥힐 때` · old `연세가 많은 — 이런 환자는 열을 빨리 잃는다`(모두 정답 영어·ko 앞 두 글자 없음 확인). saturation `…산소를 얼마나 머금었는지…`는 산소를 빼면 장면이 서지 않아 그대로 둔다 |
| W20 | example·exKo | 문장 en·ko를 바꾸면 따라 바꿀 것(그 문장을 example로 쓰는 단어): 0.0 ko → w-monitor·w-core·w-temperature·w-continuously exKo(KO1) · 1.0 ko → w-place·w-forcedair·w-warmer exKo(KO2) · 5.3 → w-normal(S1) · 6.2 ko → w-trendv exKo(KO3) · 9.2 → **w-induction example을 9.1 `Let's pre-warm before induction.`(ko `유도 전에 미리 가온합시다.`)로 옮김**(S2. 새 9.2에는 induction이 없음) · 9.5 ko → w-arrive exKo(S4) · 13.2 ko → w-maximize exKo(KO5) · 19.0 ko → w-high·w-hypothermic·w-cardiac·w-arrest exKo(KO6) · 20.3 ko → w-backoff exKo(S4) · K1(5.2) → w-comfortable·w-during·w-surgery · K2(12.2, 받을 때) → w-gounder · K3(15.0) → w-impair·w-coagulation · K4(19.2) → w-handle·w-gentle·w-heart·w-irritable(K4를 유지해도 W13 때문에 w-gentle exKo는 그대로, 12.2를 유지하면 KO4로 w-gounder exKo) | 새 문장 en·ko와 같게. 3.5·17.4·0.5·6.3·11.3을 example로 쓰는 단어는 없거나(3.5·17.4·0.5) chunks만 바뀐다(6.3 w-begin·11.3 w-stabilize) |
| W21 (권장) | 품사가 다른 distractorsEn(61단어) | §7 둘째 표 | §7의 대안 |

- **쉬운 단어(참고):** need·use·every·keep·check·cold·long·small·high·low·old가 남았다. 이미 판단분으로 8개를 지웠고(§5-3), 남은 것은 문장 뜻에 기대는 말이라 바꾸지 않는다.
- **고아·V3:** 위를 모두 반영해도 고아 단어 0, 상황마다 서로 다른 단어 11개 이상이다(§8 모의 반영).

---

## 4. 고칠 것 — 뉘앙스

### 4-1. slider·swap (pair 없음)

이 주제의 slider 축은 대부분 "막연함 → 알맞은 말 → 지나친 말(명령·단정·지휘를 가져감)"이다. 고친 scale은 이 축을 지키게 세웠다. 새 **오답** 보기가 같은 상황 문장·order 줄·다른 카드 보기와 0.72를 넘지 않는지(`_mock2.py`), 새 정답 위치와 "정답이 가장 긴 것" 개수(`_alt.py`)를 스크립트로 셌고, 새 값을 얹은 뒤 `check_nuance`도 0건이다(§8).

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| N1 ★ | 상황 3 slider. cue `…서둘러야 해서 입실 전에 실내 온도를 올려 달라고 분명히 말한다.` · scale `["Is it okay to nudge the temperature up?", "Could we raise the room temperature a bit?", "Raise the room temperature before she's wheeled in."]` · answerAt 2 · example [2] | 오답 [1]이 KP 3.0 `Let's raise the room temperature a bit.`과 거의 같다(0.86). 정답 [2]는 동료 순회간호사에게 하는 명령이다. context 3 맞는 장면 `Can we raise the room temperature before she comes in?`과 tagline 3도 청하거나 제안하는 말이다(§2 2) | cue `간호사 → 순회간호사: 환자가 들어오기 전, 실내 온도를 조금 올리자고 동료에게 가볍게 청한다.` · scale `["Could we raise the room temperature a bit?", "Let's crank the heat way up for her.", "Turn the thermostat all the way up and leave it."]` · answerAt **0** · example `Could we raise the room temperature a bit?`(다른 20개 slider처럼 정답 문자열과 같게) · exKo `실내 온도를 조금 올릴 수 있을까요?` · why `환자가 들어오기 전에 조금 올리자고 가볍게 청하면 동료가 바로 도와요. 확 올리자거나 끝까지 올리고 두자는 말은 너무 더워질 수 있고 확인을 빼먹어요. 실내 온도 조절은 기관 정책에 맞춰 해요.` · words 그대로 `[w-raise, w-temperature, w-bit]`(모두 example에 있음) |
| N2 ★ [범위] | 상황 10 slider. cue `…가온기를 거치게 하는지 질문으로 확인한다.` · scale `["Are we running the blood through the warmer?", "I'm running the blood through the warmer now.", "I'm running every unit through the warmer, no exceptions."]` · answerAt 0 | 오답 [1]이 간호사가 맡은 일을 하고 있다고 알리는 말인데, 같은 카드 why·swap 10 정답·context 10 맞는 장면·10.3(0.84)은 그것이 간호사의 일이라고 한다. 정답 [0]은 간호사의 일을 마취과 의사에게 묻는다(§2 1) | cue `간호사 → 마취과 의사: 대량 수혈이 시작되는 순간이다. 가온기를 거치게 하는 일은 간호사가 맡으니, 하고 있다고 알린다.` · scale `["Should we maybe warm the blood at some point?", "I'm running the blood through the warmer now.", "Nobody hangs a unit unless I've warmed it myself."]` · answerAt **1** · example `I'm running the blood through the warmer now.` · exKo `지금 혈액을 가온기에 거치고 있어요.` · why `수혈이 시작될 때 간호사가 맡은 가온을 하고 있다고 짧게 알리면 마취과는 다른 일에 집중할 수 있어요. 언젠가 데우자는 말은 막연해 차가운 혈액이 그대로 들어갈 수 있고, 내가 데우지 않으면 아무도 걸지 말라는 말은 마취과의 수혈 지시까지 막아요. 혈액제제를 쓸지와 속도는 마취과가 정해요.` · words 그대로 |
| N3 (중) | 상황 2 slider [1] `Let's warm every bag before it goes in.` | 오답이 같은 상황 비KP 2.3 `Let's make sure every bag is warmed before it goes in.`과 거의 같다(0.80). 학습자가 맞다고 배운 문장을 오답으로 고르게 된다 | [1] `This bag has to go through the warmer first.` · why 둘째 문장 앞에 `이 백은 꼭 먼저 거쳐야 한다고 못박으면 바쁜 동료에게 지시처럼 들리고,`를 넣어 `…처음부터 '멈춰요'라고 하면 불필요하게 다급해 보여요.`로 잇는다 · answerAt 0 그대로 |
| N4 (중) | 상황 13 slider [1] `Let's cover every area we can, right now.` | 오답이 같은 상황 비KP 13.4 `Let's cover every area we can while it's open.`(0.80)·swap 13 정답과 거의 같다 | [1] `We need to cover her up right now.` · why 끝에 `지금 당장 덮어야 한다고 몰아붙이면 수술팀의 흐름을 끊어요.`를 더한다 · answerAt 0 그대로 |
| N5 (중) [사실] | 상황 20 slider. scale `["Let's turn the warming down a bit.", "Turn the warming off right now.", "Stop all warming and uncover her completely!"]` · answerAt 0 · why `…갑자기 다 끄고 모두 벗기면 체온이 반대로 떨어질 수 있어요…` | 오답 [1] `Turn the warming off right now.`(가온 장치를 끔)은 F2 원문 "Adjust air temperature or discontinue therapy when the therapeutic goal is reached"와 F4 원문 "Remove cause of hyperthermia including any insulation and heating devices"에 맞는 처치다. **끄는 것을 틀렸다고 가르친다.** why도 끄기와 모두 벗기기를 한데 묶었다 | [1] `Who left the warming on this high? Turn it down.`(탓하는 말 — 축을 말투로) · why `높게 오르는 체온에는 가온을 줄이거나 끄고 계속 지켜보는 것이 간호사가 할 수 있는 대응이에요. 누가 그랬냐고 따지면 팀이 위축되고, 모두 벗기면 노출된 채 체온이 반대로 떨어질 수 있어요. 마취 중에 체온이 계속 오르면 마취과에도 수치와 추세를 알려요.` · answerAt 0·cue·example 그대로 |
| N6 (약) | 상황 19 slider cue `…위급함을 알리고 응급 카트를 가까이 둔다.` | 세 보기 어디에도 카트가 없다. 정답 [1] `Come now — …`은 와 달라는 요청이다 | cue `간호사 → 마취과 의사: 환자의 체온이 아주 낮고 심박이 느려졌다. 위급함을 알리고 바로 와 달라고 한다.` |
| N7 (약) | 상황 3 swap 정답 `Let's warm the room before she comes in, even if we feel fine.` · words `[w-raise, w-temperature, w-bit]` | 정답 문장에 카드 words가 하나도 없다 | 정답 `Let's raise the room temperature a bit before she comes in.`(notes 키도 이 문자열로) · ko `환자가 들어오기 전에 실내 온도를 조금 올려요` · why 그대로 |
| N8 (중) | 상황 20 swap why `체온이 높게 오르면 가온을 줄이고 지켜봐요. 두고 보지도, 모두 벗겨 급히 식히지도 않아요.` | 마취과에 알리는 단계가 빠졌다. 같은 상황 slider 20 why와 F4(원문)는 알린다(§2 7) | why `체온이 높게 오르면 가온을 줄이고 지켜보며, 마취 중이면 마취과에도 바로 알려요. 두고 보지도, 모두 벗겨 급히 식히지도 않아요.` |
| N9 (약) | slider exKo 셋 | slider 0 `그녀의 심부 체온을 계속 지켜봅시다.` · slider 1 `지금 강제 온풍식 온풍기를 놓아 주세요.` · slider 12 `유도 전에 지금 그녀의 사전 가온을 시작할게요.` — `그녀`는 한국어 병원 말에서 어색하고, `온풍기`는 W9, `place`는 장비를 '적용'하는 말이다 | slider 0 `심부 체온을 계속 지켜봅시다.` · slider 1 `지금 강제 온풍식 가온기를 적용해 주세요.` · slider 12 `유도 전에 지금 사전 가온을 시작할게요.` |
| N10 (약) | `all case` 다섯 곳: context 0 맞는 장면 `Let's keep her core temperature on the monitor all case.` · swap 0 정답 `…on the monitor all case.` · slider 14 [1](정답)·example `Let's aim to keep her normothermic all case.` · swap 14 정답 `Let's set the target now and keep warming all case.` | `all case`는 자연스러운 영어가 아니다(`all day`처럼 쓰려면 `all case long`). 같은 주제 2.5는 `the whole case`를 쓴다 | 다섯 곳 모두 `the whole case`로. swap 0·14는 notes 키도 같은 문자열로. ko는 이미 `수술 내내`라 그대로. 바꿔도 slider 14 정답 위치·"정답이 가장 긴 것" 개수(12/21)는 그대로다 |

**K를 유지할 때 고칠 뉘앙스:** K3(15.0)을 유지하면 slider 15 why `원인을 단정하지 않고 본 것을 말하면 돼요`가 KP 15.0 `Her hypothermia is impairing coagulation.`(원인 단정)과 부딪힌다. 이때는 why 둘째 문장을 `원인은 마취과가 가리니, 본 것을 먼저 말해요.`로 누그러뜨린다. K4(19.2)는 받든 유지하든 C1을 고친다.

**분포:** slider `answerAt`은 지금 0:7 · 1:7 · 2:7이다. N1(2 → 0)·N2(0 → 1)를 반영하면 0:7 · 1:8 · 2:6이 된다. 정답이 가장 긴 slider는 반영 뒤 12/21(0.57)로 기준(0.7) 안이다. swap 정답 칸은 0:7 · 1:7 · 2:7 그대로다.

**참고(고치지 않음):**
- slider 1 오답 [1] `Let's place the forced-air warmer soon.` ≈ KP 1.0(0.94)이지만 차이(`soon` ↔ `now`)가 바로 가르칠 점이라 둔다.
- slider 9 오답 [1] `Let's plan on pre-warming him before induction.` ≈ 9.1(0.81)도 `plan on`(미룸)이 가르칠 점이라 둔다(약).
- slider 12 오답 [1] `Can we hold a moment and pre-warm her first?`는 유도를 멈추자는 말이라 [0]·[2]의 "허락 구하기 → 알리기" 축과 조금 섞였지만, why가 "유도 시점을 정하거나 멈추는 것은 마취과의 판단"이라고 그 이유를 설명하므로 둔다(처음 고른 대안 `Can we pre-warm her before induction?`은 context 12 맞는 장면 `I'll have her pre-warmed before induction.`과 0.76이라 버렸다).
- N1의 새 [2] `Turn the thermostat all the way up and leave it.`은 swap 3 오답 `I'll turn the thermostat way up and walk away.`과 0.72로 닮았다. 둘 다 오답이라 같은 가르침이다.
- slider 9와 slider 12의 정답(`I'm starting to pre-warm him now, before induction.` · `I'm starting her pre-warming now, before induction.`)이 거의 같은 문장이다(약).
- swap 18 오답 `I'll start an advanced rewarming method myself.` ≈ KP 18.2(0.74)는 `myself`(간호사가 정함)가 오답 이유라 둔다.
- slider 2·12·13의 지금 example에 카드 words 일부(2: w-fluid·w-infuse, 12: w-redistribute, 13: w-exposed·w-area)가 없다. 검사 규칙(V15)은 상황 문장 기준이라 위반은 아니다.

### 4-2. context — 핸드오프 모양(v46 7번)

21개 모두 `word`가 세 장면 `en`에 있다. 어색한 장면 위치는 0:7 · 1:7 · 2:7이다. 어색한 장면은 19개가 듣는 사람이 다른 두 장면과 다르다(마취 전 환자 9 · 보호자 8 · 아이 1 · 회복 중인 환자 1, 모두 임상어를 풀이 없이 씀). 무례한 장면은 없다. 19만 듣는 사람이 같은 마취과 의사(위급 순간)이고 장황하게 원리를 풀어 주는 말이다. 묶음 12에서는 이런 "위기 중 동료에게 장황하게"를 자리 차이로 보고 두었지만, 여기서는 **같은 상황 KP 19.2가 같은 사람에게 같은 원리를 말하라고 가르쳐서** 카드끼리 부딪힌다. 5는 듣는 사람이 맞는 장면과 같은 수술 전 환자지만, 그 환자에게 `normothermic range`·`active warming`을 풀이 없이 쓰는 말이라 "듣는 사람에게 맞지 않게 쓴 곳"으로 받아들인다. **핸드오프 모양 20개, 고칠 것 3건.**

| # | word | 문제 | 고칠 것 |
|---|---|---|---|
| C1 (중) | 19 cold | 어색한 장면 `(간호사 → 마취과 의사 (위급 순간)) As you know, cold hearts are irritable, and cold patients can progress to arrest, so I wanted to explain why this matters.` — 듣는 사람이 맞는 장면과 같고, KP 19.2 `…cold hearts are irritable.`과 부딪힌다(§2 5) | 어색한 장면을 **보호자에게**로: en `She's hypothermic and bradycardic, and her cold heart is irritable and prone to arrest.` · fix `She got very cold and her heartbeat slowed down, so the team is right with her, warming her up.` · why `마취과 의사에게는 임상어로 짧게 말해야 정확해요. 보호자에게 같은 말을 풀이 없이 하면 알아듣지 못하고 놀라요. 보호자에게는 무슨 일이 있고 팀이 무엇을 하는지를 쉬운 말로 전해요.` (word `cold` 세 장면에 있음) |
| C2 (약) | 20 warming | 어색한 장면 fix `We warmed her a bit too much, so we're turning the warming down…` — 보호자에게 원인을 단정해 말한다. 과가온 말고도 원인이 있을 수 있다(F4·F5) | fix `Her temperature went up a little high, so we're turning the warming down and watching her closely.` |
| C3 (약) | 12 induction | 어색한 장면 fix `We'll warm you first, because getting sleepy can make you feel chilled.` — 열을 잃는 까닭이 졸림이 아니라 마취약(재분포)이다(F3) | fix `We'll warm you first, because the medicine that puts you to sleep can make your body lose heat.` (사실 오류라기보다 원인을 흐리게 말한 것이라 [사실]은 달지 않는다) |

### 4-3. swap `ko`

21개 모두 `before[0]`·`before[2]`가 빈 문자열이고 `before[1]`은 오답 보기 안에 있다(이어 읽기 21/21 문법이 맞음. 0·14 정답의 `all case`만 N10, §8). ko는 21개 모두 정답 문장의 뜻과 맞는다. 고칠 것은 아래 다섯이고 모두 (약)이다. en이 `I'll …`(하겠다)인데 ko가 `…해요`(평서·권유)로 옮겨진 것이 넷이다.

| # | swap | 지금 ko | 고칠 것 |
|---|---|---|---|
| SK1 (약) | 6 `I'll trend her temperature on a regular schedule.` | `정해진 일정으로 체온 추이를 봐요` | `정해진 일정으로 체온 추이를 볼게요` |
| SK2 (약) | 9 `I'll keep active warming on throughout, starting before induction.` | `유도 전부터 시작해 내내 능동 가온을 켜 둬요` | `유도 전부터 시작해 내내 능동 가온을 켜 둘게요` |
| SK3 (약) | 10 `I'll run each unit through the blood warmer before it goes in.` | `혈액은 가온기를 거친 뒤에 넣어요` — `each unit`이 빠졌다 | `혈액은 한 단위씩 가온기를 거쳐 넣을게요` |
| SK4 (약) | 12 `I'll start warming her now, before induction.` | `유도 전에 지금 그녀를 데우기 시작해요` | `유도 전에 지금 가온을 시작할게요` |
| SK5 (약) | 15 `She's cold and oozing — I'm warming everything and telling you now.` | `체온이 낮고 스며 나와요 — 모든 것을 데우는 중이고 지금 알려요` — 무엇이 스며 나오는지 빠졌다 | `체온이 낮고 피가 스며 나와요 — 다 데우는 중이고 지금 알려 드려요` |

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장

대안 en·chunks·words는 모두 `verify_lesson_content.py` 함수(V5·V8·V9·`word_appears`)로 확인했다(`_reviewA_or-hypothermia_alt.txt`). 바뀐 문장의 v46 필드(tag·icon·why·decoy·distractorsKo 둘·blank)는 **B가 새로 쓴다**. changes는 en을 바꾸면 `{kind: sentence, fields: [en, ko, chunks, words]}`, ko만 바꾸면 `fields: [ko]`, chunks만 바꾸면 `fields: [chunks]`로 적는다. 모든 S는 §9의 K 결정과 상관없이 맞게 썼다.

| # | 문장 | 문제 | 고칠 것(en · chunks · words · ko) | 딸린 것 |
|---|---|---|---|---|
| S1 (중) | 5.3 `Your temperature looks normal right now.` | 춥다는 환자에게 "정상으로 **보여요**"라고 눈대중으로 말한다. 체온은 재는 값이다. 같은 상황 swap 5 오답 `Your temperature is normal, so you shouldn't feel cold.`(재기 전에 정상이라 하고 느낌을 부정)·slider 5 오답과 결이 같다. 저작 A 메모도 같은 지적 | `Your temperature reads normal, but let's still get you warm.` · `["Your temperature", "reads normal,", "but let's still", "get you warm", "."]` · `[w-temperature, w-normal, w-warm]` · `재 보니 체온은 정상이지만, 그래도 따뜻하게 해 드릴게요.` | 잰 뒤의 말(`reads`)이고, 춥다는 느낌을 받아들여 swap 5 오답과 같은 사실에서 반대로 답한다(유사도 0.59, 일부러 맞선 짝). w-normal example·exKo를 새 문장으로. (처음 고른 `Your temperature reads normal right now.`은 swap 5 오답과 0.65이고 느낌을 받아들이는 말이 없어 버렸다) |
| S2 (중) | 9.2 `Let's pre-warm her early, well before induction.` | 상황 9는 남자 노인 환자(9.5 `before he arrives`, slider 9 `him`)인데 `her`다. 9.1 `Let's pre-warm before induction.`과 거의 같은 말이다. chunks `, well before induction`이 쉼표로 시작한다 | `Let's pre-warm him early, while he's still awake.` · `["Let's pre-warm him", "early,", "while he's still awake", "."]` · `[w-warm, w-early]` · `아직 깨어 있을 때 일찍 미리 가온합시다.` | **w-induction example·exKo를 9.1(`유도 전에 미리 가온합시다.`)로 옮긴다**(W20). w-induction은 9.1·12.0에 남고, 상황 9 뉘앙스 words(slider 9·context 9)도 지킨다(모의 반영 V15 0) |
| S3 (중) [범위] | 17.4 `I'll watch his saturation closely and consider medication.` | 떨림 약은 처방이 필요하다(F8). 간호사가 약을 "고려하겠다"고 한다 | `I'll watch his saturation closely and ask about medication.` · `["I'll watch", "his saturation closely", "and ask", "about medication", "."]` · `[w-watch, w-saturation, w-closely, w-medication]` · `산소포화도를 면밀히 보고 약물에 대해 물어볼게요.` | w-consider는 17.1에 남는다. 이 문장을 example로 쓰는 단어 없음 |
| S4 (약) | ko만 3문장 | 3.5 `A colder room puts her at higher risk.` ko `더 추운 방은 그녀를 더 큰 위험에 놓아요.`(번역투, `그녀`) · 9.5 `…before he arrives.` ko `그가 도착하기 전에…`(`그가`) · 20.3 `…so let's back off.` ko `체온이 지금 너무 높으니 물러섭시다.`(가온을 줄이는 말인데 몸을 빼는 말로 읽힘, W16) | 3.5 `방이 추울수록 위험이 더 커져요.` · 9.5 `환자가 도착하기 전에 가온이 준비됐는지 확인할게요.` · 20.3 `체온이 지금 너무 높으니 가온을 늦춥시다.` | 세 문장 distractorsKo 둘을 B가 새 ko에 맞춰 다시. w-arrive(9.5)·w-backoff(20.3) exKo. 3.5는 example로 쓰는 단어 없음 |
| S5 (약) | chunks만 3문장 | 구 경계를 끊었다. 0.5 `if the trend / keeps dropping` · 6.3 `before we / even begin` · 11.3 `until it / stabilizes` | 0.5 `["I'll flag it", "to the team", "if", "the trend keeps dropping", "."]` · 6.3 `["We should start", "warming her", "before", "we even begin", "."]` · 11.3 `["I'll keep monitoring", "until", "it stabilizes", "."]`(모두 V5·V8·V9 확인) | changes `fields: [chunks]`. B는 decoy가 새 청크와 같지 않은지만 본다 |

**X.3 = tagline 판정:** 21상황 모두 X.3이 tagline과 같은 문자열이 아니다. 6.4 `Let's stay ahead of hypothermia from the start.`만 tagline 6의 뒷부분과 같다. X.3은 모두 학습자가 할 수 있는 말이라 둔다. 바꿀 것은 tagline 쪽이다(§9-1).

### 5-2. keyPhrase 문장의 ko만 (en·chunks 그대로, changes에 `fields: [ko]`)

| # | 문장(KP) | 문제 | 새 ko | 딸린 것 |
|---|---|---|---|---|
| KO1 (약) | 0.0 `Let's monitor her core temperature continuously.` | `그녀의 심부 체온을…` — 한국어 병원 말에서 `그녀`는 어색하다 | `심부 체온을 지속적으로 감시합시다.` | distractorsKo 둘의 `그녀의`. w-monitor·w-core·w-temperature·w-continuously exKo |
| KO2 (중) | 1.0 `Let's place the forced-air warmer now.` | `지금 강제 온풍식 온풍기를 놓읍시다.` — `온풍기`(W9)이고, 가온 담요·장비는 '놓는' 것이 아니라 '적용하는' 것이다 | `지금 강제 온풍식 가온기를 적용합시다.` | distractorsKo 둘(`온풍기 놓을 자리에…`·`지금 온풍기 호스 끝을…`)과 tag `온풍기 놓기`. w-place·w-forcedair·w-warmer exKo |
| KO3 (약) | 6.2 `I'll trend her temperature every fifteen minutes.` | `15분마다 체온 추이를 기록할게요` — trend는 흐름을 보는 말이다(W15) | `15분마다 체온 추이를 볼게요.` | distractorsKo 둘. w-trendv exKo. order 6 줄 4 ko |
| KO4 (약, K2를 유지할 때만) | 12.2 `Let's warm her before we go under.` | `마취되기 전에 그녀를 데웁시다.` — `그녀` | `마취되기 전에 환자를 데웁시다.` | distractorsKo 둘의 `그녀를`. w-gounder exKo |
| KO5 (약) | 13.2 `I'll keep the forced-air warmer maximized.` | `강제 온풍식 온풍기를…` — W9 | `강제 온풍식 가온기를 최대로 가동해 둘게요.` | distractorsKo 둘·tag `온풍기 최대`는 (약)으로 맞춤. w-maximize exKo |
| KO6 (약) | 19.0 `She's at high risk for a hypothermic cardiac arrest.` | `그녀는 저체온성 심정지의 고위험군이에요.` — `그녀`, `고위험군`은 집단을 가리키는 말이다 | `저체온성 심정지 위험이 높아요.` | distractorsKo 둘(`그녀는 …`). w-high·w-hypothermic·w-cardiac·w-arrest exKo |

### 5-3. 변경 목록(`changes-or-hypothermia.yaml`, 40건) 판정

내역을 스크립트로 셌다: word-remove 8 · word ko 8 · sentence words 24 = 40.

- **word-remove 8건:** now·room·patient·body·minute·come·up·have. 모두 간호사가 이미 아는 말이고 공통 목록·판단분 상한 안이다. **타당.** 삭제 뒤 상황마다 서로 다른 단어 8개 이상(V3)도 지킨다.
- **word ko 8건:** temperature `체온 → 온도`(room·fluid temperature까지 쓰이고 temp `체온(약칭)`과 가름) · begin `착수하다`(start와 가름) · actively `능동적으로`(aggressively와 가름) · area `구역`(site `부위`와 가름) · source `발생원`(cause `원인`과 가름) · setup `세팅하다`·prep `대비하다`(서로 가름) · maintain `꾸준히 이어 가다`(keep `유지하다`와 가름). **모두 타당.**
- **sentence words 24건:** 지운 8단어의 태그를 문장에서 뺐다. **타당.**
- **놓친 것:**
  - w-warmer의 틀린 ko `온풍기` → W9.
  - 3.1 `A warmer room`(비교급)에 붙은 w-warmer 태그 → W10.
  - place·put의 같은 ko `놓다`, close·closeby의 `가까이(에)` → W11·W12.
  - 문장에서 부사로만 쓰는 `gentle` 헤드워드 → W13.
  - start·trend·back off·drop ko의 품사·뜻 → W14~W17.

---

## 6. 저작자 메모 판정

**저작 A 메모(`notes-or-hypothermia-A.md`)**

| 메모 | 판정 |
|---|---|
| 공통 — 거의 모든 상황에서 tagline이 학습자 keyPhrase를 먼저 말함(6은 6.4와 같은 말, 11은 상대가 11.0을 먼저) | **동의.** 20상황을 고친다(§9-1). 5만 그대로 |
| 0.0 — 지속 감시 장비·방법은 기관 정책, 누가 맡는지 미정 | **유지.** `Let's`로 함께 하자는 제안이고, 체온 감시는 순회간호사 둘이 함께 맡을 수 있다. ko의 `그녀`만 KO1 |
| 5.2 — 결과를 보장하는 약속 | **동의(중)** → K1. 유도 직후 재분포로 사전 가온을 해도 체온이 떨어진다(F3 원문) |
| 5.3 — 재기 전에 "정상"이라 함 | **동의(중)** → S1 |
| 9.1·9.2 — 거의 같은 말 | **동의(중)** → S2. 9.2는 남자 환자 상황에서 `her`이기도 하다 |
| 12.0·12.1 — 상대 마취과 의사의 설명과 겹침 | **유지.** 사실과 맞다(F3). 겹치는 것은 상대 tagline이 원리를 먼저 말하기 때문이라 seed를 고친다(§9-1 상황 12) |
| 12.2 — 마취되는 사람은 환자인데 `we` | **유지(약)** → K2. 주어가 어색할 뿐 뜻은 분명하다. 받으면 `…before she goes under.` |
| 15.0 — 원인 단정 | **동의(중) [범위]** → K3. slider 15 why와도 부딪힌다 |
| 16.0 — 원인 단정 | **유지.** `may be`로 단정하지 않는다 |
| 15.1·16.1·18.2·19.1 — 처치 방향을 말함 | **유지(약).** 모두 `Let's`·`may need` 꼴의 제안이고, 15.1의 제제 가온과 16.1·19.1의 리듬 감시·카트 준비는 간호사가 맡는 몫이다. 상급 재가온·코드를 정하는 것은 마취과지만 "함께 하자·필요할 수 있다"는 그 결정을 가져가지 않는다 |
| 19.2 — 상대가 할 말 | **동의(중)** → K4. 같은 상황 context 19 어색한 장면과도 부딪힌다(C1) |
| 17.1 — 약은 처방 필요 | **유지(약).** `consider`(고려)는 함께 검토하자는 말로 읽힌다. why에 "처방을 요청한다"를 넣는다(§9-2). 같은 뜻의 비KP 17.4는 `I'll … consider`(혼자 정함)라 고친다(S3) |
| 17.2 — 상대 회복실 간호사에게 산소 지시 | **유지(약).** 회복실에서 산소를 늘리는 것은 보통 프로토콜·처방 안에서 간호사가 한다. 원문은 확인하지 못했다. why에 "프로토콜·처방에 따라"를 넣는다(§9-2) |
| 20 — 마취과에 알리는 단계 필요 여부 | **동의(중).** F4(원문) 첫 단계가 팀에 알리기다. KP는 유지하고 seed 20 brief·goals, order 20 줄 2, swap 20 why(N8), context 20 fix(C2)로 채운다 |
| 6.2·11.2 — 간격은 기관 정책 | **유지.** 지침보다 잦은 쪽이라 해롭지 않다(§0). why가 "간격은 기관 정책"이라고 짚게 한다(§9-2) |
| 14.0 — 목표 표현은 기관 정책 | **유지.** 36°C 미만이 저체온이라는 기준과 맞다(F3 원문). why에 "섭씨"를 넣으면 더 좋다(약) |
| 13.2 — 최대 설정이 제조사 설명과 맞는지 | **유지.** 처음에 높게 두고 목표에 이르면 조절하는 것이 맞다(F1 2차, F2 원문). 호스를 담요 없이 쓰지 않는 것만 지키면 된다 |
| ko — `그녀`(0.0·3.5·12.2), 1.0 `온풍기를 놓읍시다`, 6.2 `기록`, 20.3 `물러섭시다` | **모두 동의** → KO1·S4·KO4·KO2·KO3·S4. `그녀`는 9.5 `그가`·19.0도 있다(S4·KO6) |

**저작 B 메모(`notes-or-hypothermia-B.md`)**

| 메모 | 판정 |
|---|---|
| 오답 둘 다 사실문 29문장 | **B 검토 몫.** 이 검토가 바꾸는 3.5·15.0(K3)은 B가 새 문장 기준으로 다시 쓴다 |
| keyPhrase·검토 대상 문장(why에서 옳다고 단정하지 않음) | 판정은 위 A 메모와 같다. 17.4·20.3은 이 검토가 고친다(S3·S4) |
| 20 — order 20은 팀에 알리는 줄을 넣어 보완 | **부분 동의.** order 20 줄 2 `I'm flagging it to the team right now.`는 상대가 순회간호사라 "팀"이 누구인지 흐리다. F4가 말하는 것은 마취과(마취 중인 환자의 체온)에 알리기다. 마취과를 가리키게 고친다(§10) |
| 13.2 — 오답은 호스를 담요 안에 끼우는 쪽으로만 씀 | **맞다.** F2(원문)의 호스 경고와 어긋나지 않는다 |
| 한계 — `해요` 어미가 오답 쪽에 조금 많음 | B 검토 몫 |

---

## 7. 표 — distractorsEn 품사가 다른 것, 정답으로도 맞는 오답, 정답의 다른 뜻을 쓴 오답

150단어를 모두 봤다. ★ = 꼭 바꿀 것(정답이 둘이거나 불쾌한 말). 나머지는 권장이다. 대안은 모두 `length_tell`로 길이를 확인하고 `OFFENSIVE_CHIPS`와 비속어·성적·폭력·민감 낱말 목록에 대 봤다(`_reviewA_or-hypothermia_alt.py`·`_pos.py` → `.txt`, 길이 위반 0, 걸림 0, 단어 은행과 겹침 0). 2차로 고른 `pending`(during 자리, `pending surgery`는 '수술을 기다리는 동안'으로 말이 된다)은 눈으로 보고 `unlike`로 바꿨다. 품사는 이 주제의 문장에서 쓰인 꼴로 판정했다.

**정답으로도 맞는 오답·정답의 다른 뜻을 쓴 오답·불쾌한 오답·헤드워드가 바뀌는 것**

| 단어(품사) | 지금 오답 | 문제 | 대안 |
|---|---|---|---|
| ★ check(동) | chick · cheek | `chick`은 여성을 낮잡는 속어, `cheek`는 명사(W1) | chase · chuck |
| ★ maximal(형) | maximum · minimal | `maximum warming`은 같은 뜻(W3) | marginal · minimal |
| (중) maximized(형·분사) | minimize · maximum | `maximum`은 같은 뜻, `minimize`는 원형(W4) | minimized · memorized |
| (약) go under(동) | go over · go out | `go out`은 구어로 '의식을 잃다'(W5) | go over · go up |
| (약) back off(동) | back up · black off | `back up`은 '뒤로 물러서다', `black off`는 없는 말(W6) | pack off · kick off |
| (약) need(동) | knee · nerd | `nerd`는 놀림말, 둘 다 명사 | kneel · heed |
| (중) gently(부) | gentry · jungle | 헤드워드가 부사 `gently`로 바뀐다(W13). 둘 다 명사 | jointly · evenly |
| measure(명) | dKo 측정값 · 결과 | `측정값`은 measure의 다른 뜻(W7) | 일정 · 결과 |
| (중) demand(명) | dKo 공급 · 소모 | 산소 `소모`는 산소 `요구`와 거의 같게 읽힘(W8) | 공급 · 배출 |

**품사가 다른 오답(권장, 61단어)** — 괄호는 지금 오답의 품사. 괄호가 없는 것은 품사가 맞아 그대로 두는 오답이다. 한 단어에서 하나만 바꾼 것 가운데 down `dawn`(명)은 소리가 가장 가까운 짝이라 남겼다(약).

| 단어(품사) | 지금 오답 | 대안 |
|---|---|---|
| monitor(동) | mentor · motor(명) | mentor · mutter |
| keep(동) | peek · keel(명) | peek · seep |
| place(동) | plane(명) · plate(명) | plead · glaze |
| cold(형) | cord(명) · gold(명) | bold · calm |
| fast(부) | fact(명) · fist(명) | last · past |
| set up(동) | setback(명) · sit up | set down · sit up |
| cover(동) | coven(명, 드문 말) · covet | hover · covet |
| add(동) | ask · odd(형) | ask · aid |
| right away(부) | right way(명사구) · bright day(명사구) | far away · rightly |
| during(전) | daring(형) · dueling(동명사) | barring · unlike |
| surgery(명) | surgeon · surgical(형) | surgeon · sorcery |
| long(형) | lung(명) · along(전·부) | lone · lean |
| higher(형) | hiker(명) · hire(동) | tighter · lighter |
| every(한정) | ivory(명) · query(명) | ever · very |
| soon(부) | son(명) · spoon(명) | once · seldom |
| close(부) | clone(명·동) · cloth(명) | clear · aloud |
| begin(동) | begone(감탄사, 고어) · bargain | beckon · bargain |
| first(부) | fist(명) · forced(형·분사) | worst · forth |
| ready(형) | reedy(형, 드문 말) · reader(명) | steady · readily |
| child(명) | chill · chide(동, 드문 말) | chill · chime |
| lose(동) | loose(형) · louse(명) | lure · loosen |
| adult(명) | adopt(동) · adept(형) | adage · idol |
| early(부) | earn(동) · yearly | nearly · yearly |
| closely(부) | closet(명) · clearly | loosely · clearly |
| small(형) | smell(동·명) · shall(조동) | smart · tall |
| prone(형) | phone(명) · prune(명·동) | proud · proven |
| arrive(동) | arrow(명) · arise | derive · arise |
| run(동) | rub · rug(명) | rub · ruin |
| down(부) | dawn · gown(명) | dawn · drown |
| open(형) | oven(명) · often(부) | overt · opaque |
| abdomen(명) | abduct(동) · abnormal(형) | abode · acumen |
| major(형) | mayor(명) · minor | meager · minor |
| above(전) | abuse(명·동, 민감) · about | aboard · about |
| degree(명) | decree · deprive(동) | decree · debris |
| lower(동) | lover(명, 민감) · power(명) | cower · lure |
| hit(동) | hip(명) · hat(명) | hint · hid |
| team(명) | tame(형·동) · term | tram · term |
| low(형) | law(명) · row(명) | slow · loud |
| increase(동) | decrease · increment(명) | decrease · incise |
| high(형) | hike(명·동) · hi(감탄사) | shy · dry |
| handle(동) | candle(명) · hand(명) | dangle · tangle |
| heart(명) | hurt(동) · heard(동, 과거) | hearth · harp |
| climb(동) | clamp · climate(명) | clamp · clip |
| trend(동) | tremble · tender(형) | tremble · tread |
| exposed(형·분사) | exposure(명) · exploded | expired · exploded |
| uncovered(형·분사) | discover(동 원형) · recover(동 원형) | discovered · recovered |
| trend(명) | tend(동) · trench | tent · trench |
| appropriate(형) | approximate · appreciate(동) | approximate · appreciable |
| fluid(명) | fluent(형) · flu | flute · flu |
| throughout(부) | throw out(동사구) · thoroughly | thereabout · thoroughly |
| target(명) | tarnish(동) · market | tartan · market |
| shiver(동) | shaver(명) · silver(명) | shimmer · slither |
| medication(명) | meditation · medical(형) | meditation · dedication |
| saturation(명) | saturate(동) · situation | situation · salutation |
| despite(전) | desktop(명) · respite(명) | beside · inside |
| underlying(형) | underline(동) · undermining | outlying · undermining |
| arrest(명) | arrive(동) · errand | unrest · errand |
| sign(명) | sing(동) · sine | sigh · sine |
| core(명사 앞) | cord · cure(동·명) | coarse · cord |
| blanket(명) | bracket · blanker(형, 드문 말) | bracket · basket |
| overheat(동) | overeat · overheard(동, 과거) | overeat · overrate |

---

## 8. 기계적 전수 확인 결과

스크립트는 `_reviewA_or-hypothermia_checks.py`(출력 `.txt`), 검사기 함수 직접 호출은 `_vcheck.py`, 단어 추가 확인은 `_wextra.py`, 대안 확인·모의 반영은 `_alt.py`, 품사 표는 `_pos.py`, tagline 대조는 `_tagwrong.py`다. 모두 읽기 전용이다.

- **검사기 함수 직접 호출(`_vcheck.py`).** `check_word_v45`·`check_sentence_v46`·`check_nuance`·`check_order`와 V3·V5·V8·V9·V15를 지금 파일에 돌렸다. **위반 0.**
- **decoyChips × chips.** 정답 조각과 decoy로 1~5조각 모든 순열을 만들어 봤다. 정답 철자를 다른 경로로 만드는 조합은 **0**이다. 1~3조각 조합과 distractorsEn을 `OFFENSIVE_CHIPS`와 확장 목록(`_wextra.py`)에 대 봤다. 확장 목록 걸림은 16건(15단어)이다. 고칠 것: decoy `gay`(w-irrigation)·`fart`(w-comfortable)·`dolt`(w-adult), 오답 `chick`(w-check)·`nerd`(w-need)(W1·W2·§7). §7 품사 대안으로 함께 빠지는 것: 오답 `coven`(w-cover)·`abuse`(w-above)·`lover`(w-lower)·`hurt`(w-heart). 일상어라 두는 것: 오답 `hate`(w-heat)·`pot`(w-put), decoy `rim`(w-arrhythmia)·`spit`(w-despite)·`gin`(w-gentle)·`rat`(w-irritable)·`hurt`(w-heart). 16건 모두 검사기의 `OFFENSIVE_CHIPS`에는 없다.
- **단어 오답 길이(`length_tell`).** distractorsEn·distractorsKo 위반 **0**. W1~W21과 §7의 새 값도 0이다.
- **cue.** 정답 영어가 cue에 나온 것 **0**. ko를 되풀이한 cue는 스크립트가 8개를 잡았다. degree(`도`)는 잘못 잡은 것이라 7개다(그중 surgery는 약한 되풀이로 W19). 눈으로 6개(comfortable·close·handle·back off·cardiac·surgeon)를 더 찾아 W18은 12개다. 약한 되풀이 8개는 W19.
- **같은 ko(단어 은행 안).** place·put `놓다`, close `가까이`·closeby `가까이에`(W11·W12). W9~W17을 반영한 뒤에는 같은 ko 쌍이 **0**이다(`_alt.txt` §4).
- **단어 쓰임.** 문장 words가 그 문장에 없는 것 0, example에 그 단어가 없는 것 0, 고아 0. 상황마다 서로 다른 단어 11~18개.
- **chunks(112문장).** V5·V8·V9 모두 통과한다. 구 경계를 끊은 것은 KP 11문장(+약 4, §9-3), 비KP 3문장(S5)이고, 9.2는 청크가 쉼표로 시작한다(S2가 함께 고침). 이 검토가 낸 대안 chunks도 모두 함수로 확인했다(`_alt.txt`).
- **blank(v46, B 몫).** 오답 하나가 정답과 길이가 크게 다른 문장이 25개다(1.1·1.2·2.4·3.4·4.3·4.5·5.0·5.2·5.4·6.1·6.2·6.4·7.3·11.0·11.4·12.0·12.3·13.3·14.2·14.4·15.0·15.1·16.0·17.4·18.3). 검사 기준(오답 전부가 다른 것)에는 걸리지 않는다. 정답이 둘이 되는지는 B가 본다(§10).
- **정답 칸·장면 위치 분포.** slider `answerAt` 0:7 · 1:7 · 2:7, swap 정답 칸 0:7 · 1:7 · 2:7, context 어색한 장면 0:7 · 1:7 · 2:7. N1(3: 2 → 0)·N2(10: 0 → 1)를 반영하면 slider는 0:7 · 1:8 · 2:6이다. 정답이 가장 긴 slider는 12/21.
- **pair.** 이 주제에는 pair 카드가 **0**개다(reel도 0). 전 조합 출력은 해당이 없다.
- **swap before + option 이어 읽기.** 21/21 문법이 맞다. 정답 0·14의 `all case`는 어색한 영어라 N10.
- **context word.** 21/21 세 장면 `en`에 `word`가 있다.
- **뉘앙스 보기 ↔ 같은 상황 문장 대조(유사도 0.72 이상).**
  - slider 3 [1] ≈ KP 3.0(0.86) → N1. slider 10 [1] ≈ 10.3(0.84) → N2. slider 2 [1] ≈ 2.3(0.80) → N3. slider 13 [1] ≈ 13.4(0.80) → N4.
  - slider 1 [1] ≈ KP 1.0(0.94) — `soon` ↔ `now`가 가르칠 점이라 **유지**. slider 9 [1] ≈ 9.1(0.81) — `plan on`(미룸)이 가르칠 점이라 **유지(약)**. swap 18 오답 ≈ KP 18.2(0.74) — `myself`가 오답 이유라 **유지**.
  - swap 3 정답에 카드 words가 없다 → N7.
  - 유사도로 안 걸린 뜻 겹침을 눈으로 찾았다: KP 19.2 ↔ context 19 어색한 장면(C1), KP 15.0 ↔ slider 15 why(K3).
- **뉘앙스 제안값 검사(2차 모의 반영, `_mock2.py` → `.txt`).** N1~N10·C1~C3의 새 값을 메모리에서 얹고 S1~S3의 새 en·words를 넣어 `check_nuance`를 21상황에 돌렸다. **위반 0.** slider 21개 모두 example이 정답 문자열과 같다(N1 example을 그에 맞춤). 새 slider 보기와 같은 상황 문장·order·swap·context의 최대 유사도는 slider 3 [0] ≈ KP 3.0(0.86, 정답이라 괜찮음)·slider 10 [1] ≈ 10.3(0.84, 정답)이고 오답 쪽은 0.72(slider 3 [2] ≈ swap 3 오답, 둘 다 오답) 이하다. S·K 대안과 같은 상황 오답 보기의 최대 유사도는 S1 ↔ swap 5 오답 0.59(일부러 맞선 짝)이고 나머지는 0.55 이하다. W19의 새 surgery cue도 `check_word_v45` 0건, ko·영어 노출 0.
- **고친 뒤 확인(모의 반영, `_alt.py` → `.txt`).** W9~W17의 ko·태그, S1~S5의 en·ko·chunks·words, example 옮김을 메모리에서 얹어 돌렸다. K1~K4는 넣은 경우와 뺀 경우를 따로 돌렸다.
  - K를 모두 받으면: 상황별 단어 수 `[12, 13, 13, 14, 12, 14, 15, 16, 14, 16, 14, 11, 11, 17, 18, 13, 12, 12, 13, 14, 12]`(V3 통과), 뉘앙스 words V15 위반 0, 문장 words·example 위반 0, 고아 0.
  - K를 모두 유지해도 같은 수, 위반 0, 고아 0. K는 words를 바꾸지 않아서다.
  - example을 옮길 것: K1 → w-comfortable·w-during·w-surgery, S1 → w-normal, S2 → w-induction(9.1로), K2 → w-gounder, K3 → w-impair·w-coagulation, K4 → w-handle·w-gentle·w-heart·w-irritable.
- **tagline(`_tagwrong.txt`).** §9-1 제안 tagline 21개를 같은 상황의 문장·빈칸 보기·order 줄·slider·swap 보기·context 장면·distractorsKo와 나란히 놓았다. 최대 유사도 0.51(tagline 7 ↔ 빈칸 7.3 보기)이다. X.0·order 첫 줄과 겹치는 내용어는 주제 명사(iv·irrigation·blood·abdomen·open·target·temp)뿐이다. 제안 tagline에 든 수치(33·30·38.5)는 모두 같은 상황에 이미 있는 값이다.
- **수치.** 뉘앙스·order에 새로 쓴 수치는 없다. 있는 값(a couple degrees·fifteen·ten·35.4·36)만 쓴다.

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정

keyPhrase는 학습자(수술실 간호사)가 하는 말이다. tagline은 상대(persona)가 대화 화면에서 처음 하는 말이고, 서버 롤플레이 프롬프트에도 들어간다. 21상황마다 아래를 나란히 놓고 대조했다(`_reviewA_or-hypothermia_seed.txt`, 표는 `_seedtab.py` → `.txt`).
- 정본 seed(`nurse/topics/or.yaml`, `theme: or-hypothermia`, 읽기만)의 persona·tagline·brief·goals
- 첫 keyPhrase(X.0)와 order 첫 줄
- 뉘앙스 카드가 적은 청자(slider cue·swap who·context 장면 who)

**slider cue와 swap who의 청자는 21상황 모두 persona.sub와 같다**(스크립트로 확인). 그래서 이 주제에도 묶음 11처럼 "뉘앙스 청자와 persona가 다른" 상황이 없다. 판정 기호: **(가)** keyPhrase가 상대의 목소리, **(나)** tagline이 학습자의 말이거나 persona(말투·성격)가 학습자를 묘사, **(다)** tagline이 학습자가 알리거나 물을 것을 먼저 함, **✓** 그대로.

| 상황 | persona(상대) | tagline의 목소리 | brief·goals가 말하는 학습자 | 첫 KP(X.0) | order 첫 줄 | 판정 |
|---|---|---|---|---|---|---|
| 0 중심 체온 지속 감시 | 순회간호사, `꼼꼼하고 감시에 충실`·`수치를 확인하며 말한다` | **학습자의 제안**(KP 0.0 지속 감시). 말투·성격이 학습자(감시에 충실, 수치를 확인) | 중심 체온을 지속 감시하는 쪽 | `Let's monitor her core temperature continuously.` | `Our goal is to keep her normothermic.` | **(나)+(다)** |
| 1 가온 담요 적용 | 순회간호사, `실행이 빠르고 준비성이 좋음`·`간결히 행동을 알린다` | **학습자의 제안**(order 첫 줄·1.3 `…before we lose any body heat`). 말투가 학습자(행동을 알림) | 가온 담요를 적용하는 쪽 | `Let's place the forced-air warmer now.` | `Let's get the blanket over her before she loses heat.` | **(나)+(다)** |
| 2 가온 수액 적용 | 순회간호사, `성실하고 세심함`·`조치를 차분히 알린다` | **학습자의 KP 2.0**(수액을 가온기에). 말투가 학습자(조치를 알림) | 수액을 가온해 넣는 쪽 | `Let's warm the IV fluids before infusing.` | `Cold fluids drop the core temperature fast.` | **(나)+(다)** |
| 3 실내 온도 조정 | 순회간호사, `환경 관리에 신경 씀`·`팀에 제안한다` | **학습자의 KP 3.0**(실내 온도를 올리자). 말투가 학습자(팀에 제안) | 실내 온도를 조정하는 쪽 | `Let's raise the room temperature a bit.` | `A colder room puts her at higher risk.` | **(나)+(다)** |
| 4 노출 최소화 | 수술 테크, `세심하고 배려심 있음`·`부드럽게 상기시킨다` | **학습자의 KP 4.0**(부위만 드러내고 덮자). 말투가 학습자(상기시킴). 손을 씻은 수술 테크는 환자를 덮거나 담요를 가져올 수 없다 | 노출을 줄이는 쪽 | `Let's keep everything but the site covered.` | `I'll check how much skin is still uncovered.` | **(나)+(다)** |
| 5 입실 기저 체온 확인 | 환자(65y / Female), `추위를 많이 타고 예민함`·`떨며 불편을 호소한다` | 환자가 춥다고 하며 체온을 묻는다. 학습자의 5.0으로 이어진다 | 체온을 재고 안심시키는 쪽 | `Let me check your temperature before we go in.` | `Let me check your temperature first.` | ✓ |
| 6 장시간 수술 저체온 위험 | 순회간호사, `계획적이고 선제적`·`전략을 짚어 말한다` | **학습자의 6.0·6.4**(뒷부분이 6.4와 같은 문자열). 말투가 학습자(전략을 짚음) | 선제 가온을 강화하는 쪽 | `Long cases put her at higher risk for hypothermia.` | X.0과 같음 | **(나)+(다)** |
| 7 세척액 가온 | 수술 테크, `준비성 있고 협조적`·`물품 상태를 알린다` | **학습자의 KP 7.0**(세척액을 먼저 데우자). 손을 씻은 수술 테크는 가온 캐비닛을 열 수 없다 | 세척액을 가온하는 쪽 | `Let's warm the irrigation fluid first.` | `Cold irrigation cools the body cavity fast.` | **(나)+(다)** |
| 8 소아 저체온 취약 | 소아 간호사, `소아 간호에 능숙`·`주의 깊게 상기시킨다` | **학습자의 8.0·8.1**(아이는 열을 빨리 잃으니 적극 가온). 말투가 학습자(상기시킴) | 소아 체온을 적극 관리하는 쪽 | `Children lose body heat much faster than adults.` | `She's small, so she'll lose heat much faster.` | **(나)+(다)** |
| 9 노인 열손실 대비 | 순회간호사, `노인 위험 관리에 밝음`·`위험 요인을 짚는다` | **학습자의 9.0·order 첫 줄**(노인은 열을 빨리 잃음)과 9.5(가온 준비). 말투가 학습자(위험 요인을 짚음) | 가온을 미리 준비하는 쪽 | `Older patients are prone to rapid heat loss.` | X.0과 같음 | **(나)+(다)** |
| 10 대량 수혈 저체온 | 마취과 의사, `신중하고 협조적`·`상태를 공유하며 조율한다` | **학습자의 10.0·10.3**(혈액을 가온기에) — 가온은 간호사 몫. 말투는 상대에게 맞다 | 혈액을 가온하는 쪽 | `Let's warm all the blood products.` | `Rapid cold transfusion drops core temperature.` | **(다)** |
| 11 체온 하강 추세 보고 | 순회간호사, `변화에 민감하고 적극적`·`수치를 명확히 보고한다` | **학습자의 11.0·order 첫 줄**(35.4·하강 추세·팀에 알림). 말투가 학습자(수치를 보고) | 하강을 감지하고 보고하는 쪽 | `Her temperature is trending down — now 35.4.` | `Her temperature keeps dropping, so I'm flagging it to the team.` | **(나)+(다)** |
| 12 마취 열재분포 대비 | 마취과 의사, `생리를 잘 아는 전문가`·`원리를 짚어 설명한다` | **학습자의 KP 12.0·12.1**(재분포·사전 가온의 원리). 말투 `원리를 짚어 설명한다`가 학습자 KP의 내용 | 사전 가온하는 쪽 | `Heat redistributes right after induction.` | X.0과 같음 | **(나)+(다)** |
| 13 개복 노출 열손실 | 순회간호사, `상황 인지가 빠름`·`대책을 제안한다` | **학습자의 13.0·13.1**(열린 복부·덮고 데우자). 말투가 학습자(대책을 제안) | 노출을 관리하는 쪽 | `The open abdomen is a major source of heat loss.` | X.0과 같음 | **(나)+(다)** |
| 14 목표 정상체온 유지 | 순회간호사, `목표 지향적`·`기준을 명확히 말한다` | **학습자의 KP 14.0·order 첫 줄**(36도 목표). 말투가 학습자(기준을 말함) | 목표를 정하고 유지하는 쪽 | `Our target is to keep her above 36 degrees.` | `Let's set a target above 36 degrees for every case.` | **(나)+(다)** |
| 15 중증 저체온 응고장애 | 마취과 의사, `위기 인지가 빠름`·`긴박하게 상황을 공유한다` | **학습자의 15.0**(저체온이 응고를 떨어뜨림)을 상대가 먼저 단정. 말투는 상대에게 맞다 | 재가온을 강화하는 쪽 | `Her hypothermia is impairing coagulation.` | `I'll alert the team about the bleeding risk.` | **(다)** |
| 16 저체온 부정맥 발생 | 마취과 의사, `침착하지만 긴장`·`리듬 변화를 짚는다` | **학습자의 16.0·16.1**(저체온 때문일 수 있음·빨리 재가온). 말투가 학습자(리듬 변화를 짚음) | 즉시 재가온하며 리듬을 보는 쪽 | `The arrhythmia may be from her low temperature.` | `Her low temperature could be causing this arrhythmia.` | **(나)+(다)** |
| 17 shivering 산소요구 급증 | 회복실 간호사, `신속 대응형`·`다급히 조치를 알린다` | **학습자의 17.0·order 첫 줄**(떨림·산소 요구). 말투가 학습자(다급히 조치를 알림) | 즉시 중재하는 쪽 | `Shivering is driving his oxygen demand way up.` | `I'm calling for help — he's shivering hard and his oxygen demand is spiking.` | **(나)+(다)** |
| 18 재가온 실패 지속 저하 | 마취과 의사, `문제 해결 지향적`·`원인을 따져 묻는다` | **학습자의 18.0**(최대 가온에도 계속 떨어짐)을 상대가 먼저 알림. 말투(원인을 따져 묻는다)는 상대에게 맞다. goals[1] `원인을 탐색하고 상급 재가온을 고려한다`는 간호사가 정하는 꼴([범위]) | 원인 탐색·상급 재가온을 정하는 쪽([범위]) | `Despite maximal warming, her temp keeps falling.` | `Despite maximal warming, her temp keeps falling, so I'm calling for help.` | **(다)+[범위]** |
| 19 저체온 심정지 위험 | 마취과 의사, `위기 지휘형`·`단호히 지시한다` | **학습자의 19.0·order 첫 줄**(심정지 직전). KP 19.2가 이 사람(단호히 지시하는 코드 지휘자)의 목소리 | 재가온하며 정지에 대비하는 쪽 | `She's at high risk for a hypothermic cardiac arrest.` | `I'm calling for help now — she's at high risk for a hypothermic arrest.` | **(가)+(다)** |
| 20 과가온 고체온 대응 | 순회간호사, `균형을 중시`·`조정을 제안한다` | **학습자의 20.0·20.1**(너무 올랐다·가온을 줄이자)에 원인 단정(`We overdid…`)과 `cool her down`까지. 말투가 학습자(조정을 제안). 아무도 마취과에 알리지 않는다 | 가온을 조정하는 쪽(알리기 빠짐) | `We've overshot — her temp is climbing too high.` | X.0과 같음 | **(나)+(다)**, 중~강 |

**(가)는 19 하나다.** KP 19.2 `Handle her gently — cold hearts are irritable.`는 코드를 지휘하는 마취과 의사가 팀에게 할 말이다(§9-2 K4). 나머지 KP는 학습자(간호사)가 할 수 있는 말이다. 0.0·13.1·14.2·20.1처럼 `Let's` 꼴로 동료에게 하는 제안은 새 tagline에서 상대가 학습자에게 먼저 묻거나 상황을 알리므로 응답으로 읽힌다.

**같은 직군(순회간호사 ↔ 순회간호사) 10상황(0·1·2·3·6·9·11·13·14·20) — 선택 A·B 비교.**
- 묶음 11의 **선택 A**(persona.sub를 뉘앙스 청자로)는 여기서 **바꾸는 것이 없다.** 뉘앙스 청자가 이미 `순회간호사`다. 그래서 A와 B(sub는 두고 tagline만)는 결과가 같다.
- 묶음 12 상황 14에서 쓴 **A'**(sub를 `신규 순회간호사`로)는 여기서 14에만 맞는다. 상대가 목표 체온을 묻는 장면이라 신규 간호사가 물으면 더 자연스럽다. 이때 slider 14 cue·swap 14 who·context 14 맞는 장면 who의 `순회간호사` 세 곳도 함께 바꾼다(선택).
- 직군 겹침을 정말 없애려면 sub를 다른 직군으로 바꾸고 뉘앙스 문자열을 함께 고쳐야 한다. 무겁고, 체온 관리는 실제로 순회간호사 둘이 손을 맞추는 일이 흔하다.
- **권고: sub는 두고(B), tagline과 speakingStyle·personality로 상대를 "일정·상황을 알리거나 도움을 청하는 동료"로 만든다.** 학습자를 묘사하던 말투(`수치를 확인하며 말한다`·`팀에 제안한다`·`전략을 짚어 말한다`·`위험 요인을 짚는다`·`수치를 명확히 보고한다`·`원리를 짚어 설명한다`·`대책을 제안한다`·`기준을 명확히 말한다`·`리듬 변화를 짚는다`·`다급히 조치를 알린다`·`조정을 제안한다` 등)를 상대의 말투로 바꾼다.

**새 tagline의 원칙:**
- 새 수치나 새 임상 사실을 넣지 않는다(수치 33·30·38.5는 같은 상황에 이미 있음).
- 학습자의 판단·제안·보고를 먼저 말하지 않는다. 상대는 상황을 알리거나, 묻거나, 다음 단계로 넘어가자고 한다.
- 학습자의 첫 KP와 order 첫 줄이 **응답·보고**로 이어지게 한다. K1~K4를 받든 유지하든 이어지게 썼다.
- 손을 씻은 수술 테크(4·7)에게는 멸균 영역 밖의 일(덮기·가온 캐비닛)을 맡기지 않는다.
- 제안 tagline 21개를 같은 상황의 swap·slider 보기, 빈칸 보기, distractorsKo와 나란히 놓고 봤다(`_tagwrong.txt`). **tagline이 먼저 말한 처치를 오답이 말해 정답이 둘이 되는 곳은 0**이다. 2·7은 상대가 틀린 쪽(데우지 않은 백을 걸 준비·데우지 않은 병을 열어 달라)을 꺼내 학습자가 바로잡는 장면을 일부러 만들었다. 그 오답(swap 2 `The fluids are fine at room temperature, so just hang them.`, swap 7 `Irrigation bottles are fine straight from storage.`)은 학습자가 거기에 따르는 말이라 계속 오답이다.

| 상황 | 현재 값 | 문제 | 제안 값 | 권고 | 부딪히는 오답 |
|---|---|---|---|---|---|
| 0 | personality `꼼꼼하고 감시에 충실` · speakingStyle `수치를 확인하며 말한다` · tagline `Let's keep a continuous core temp reading on her throughout the case.` | KP 0.0을 상대가 먼저 함. 말투·성격이 학습자 | personality `협조적` · speakingStyle `다음 할 일을 묻는다` · tagline `We're almost ready to start — anything you want set up before we prep?` | 중 | 없음 |
| 1 | speakingStyle `간결히 행동을 알린다` · tagline `Let's get the forced-air warming blanket on before we lose any body heat.` | order 첫 줄·1.3을 상대가 먼저 함 | speakingStyle `도울 일을 묻는다` · tagline `She's on the table and uncovered right now — what do you want on her?` | 중 | 없음 |
| 2 | speakingStyle `조치를 차분히 알린다` · tagline `Let's run her IV fluids through the fluid warmer to prevent heat loss.` | KP 2.0을 상대가 먼저 함 | speakingStyle `준비 상황을 알린다` · tagline `I've got her IV bags spiked and ready to hang.` | 중 | 없음(위 원칙 참고) |
| 3 | personality `환경 관리에 신경 씀` · speakingStyle `팀에 제안한다` · tagline `Can we bump the room temperature up a couple degrees before we bring the patient in?` | KP 3.0·slider 3 정답을 상대가 먼저 함 | personality `일정을 챙김` · speakingStyle `진행 상황을 알린다` · tagline `Room's set up — I'm heading out to bring her back now.` | 중 | 없음(swap 3 오답 `The room feels fine to us…`는 계속 오답) |
| 4 | speakingStyle `부드럽게 상기시킨다` · tagline `Let's keep her covered as much as we can and only expose the surgical site.` | KP 4.0을 상대가 먼저 함. 손을 씻은 수술 테크가 환자를 덮자고 이끄는 꼴 | speakingStyle `준비 상황을 묻는다` · tagline `My table's almost ready — are we close to prepping her?` | 중 | 없음 |
| 6 | personality `계획적이고 선제적` · speakingStyle `전략을 짚어 말한다` · tagline `This case is going to run long — let's stay ahead of hypothermia from the start.` | 뒷부분이 6.4와 같은 문자열. 6.0·6.3을 먼저 함 | personality `소식을 빨리 전함` · speakingStyle `일정을 알린다` · tagline `Heads up — the surgeon says this one could go most of the day.` | 중 | 없음 |
| 7 | speakingStyle `물품 상태를 알린다` · tagline `Let's make sure the irrigation fluid is warmed before the surgeon uses it.` | KP 7.0을 상대가 먼저 함. 가온 캐비닛은 순회간호사 몫 | speakingStyle `필요한 물품을 요청한다`(약) · tagline `I'm going to need irrigation soon — can you open some bottles for me?` | 중 | 없음(위 원칙 참고) |
| 8 | speakingStyle `주의 깊게 상기시킨다` · tagline `She's so small — kids lose heat fast, so let's be aggressive with warming.` | KP 8.0·8.1·order 첫 줄을 먼저 함 | speakingStyle `아이를 달래며 묻는다` · tagline `She's all settled with me — anything you need before we bring her in?` | 중 | 없음 |
| 9 | personality `노인 위험 관리에 밝음` · speakingStyle `위험 요인을 짚는다` · tagline `He's elderly with low muscle mass — he'll lose heat quickly, so let's prep warming now.` | 9.0·9.5를 먼저 함 | personality `협조적` · speakingStyle `환자 소식을 전한다` · tagline `Our next patient is on his way back now — he's elderly and pretty thin.` | 중 | 없음 |
| 10 | tagline `We're transfusing a lot of units — let's run them through the warmer to avoid dropping her temp.` | 혈액 가온(간호사 몫, KP 10.0·10.3)을 상대가 먼저 함 | tagline `We'll be giving a lot of blood, and fast — I've called for more units.` (말투 그대로) | 중 | 없음(swap 10 오답 `I'll hang the units straight from the cooler…`는 계속 오답) |
| 11 | personality `변화에 민감하고 적극적` · speakingStyle `수치를 명확히 보고한다` · mood `worried` · tagline `Her core temp's dropped to 35.4 and still trending down — I'm flagging it to the team.` | 학습자의 보고(11.0·order 첫 줄)를 상대가 먼저 함 | personality `다른 일에 바쁨` · speakingStyle `바쁜 중에 묻는다` · mood `neutral` · tagline `I've been tied up with the count — how's her temp looking?` | 중 | 없음 |
| 12 | personality `생리를 잘 아는 전문가` · speakingStyle `원리를 짚어 설명한다` · tagline `Right after induction her temp will drop from redistribution — let's pre-warm to blunt it.` | KP 12.0·12.1의 원리를 상대가 먼저 설명 | personality `일정을 서두름` · speakingStyle `진행 일정을 알린다` · tagline `We'll be inducing in a few minutes, once the surgeon's here.` | 중 | 없음(swap 12 오답 `We can warm her after induction…`은 계속 오답) |
| 13 | speakingStyle `대책을 제안한다` · tagline `With the abdomen open this long, she's losing a lot of heat — let's cover and warm what we can.` | 13.0·13.1을 먼저 함 | speakingStyle `진행 상황을 전한다` · tagline `Sounds like they'll have the abdomen open for a while yet.` | 중 | 없음 |
| 14 | personality `목표 지향적` · speakingStyle `기준을 명확히 말한다` · tagline `Let's keep her above 36 degrees the whole case — that's our normothermia target.` | KP 14.0·order 첫 줄을 먼저 함 | personality `꼼꼼히 확인함` · speakingStyle `확인을 청한다` · tagline `Before we start — what's our temp target for her today?` (A'를 고르면 sub `신규 순회간호사`) | 중 | 없음(swap 14 오답 `I'll pick a target on my own…`은 계속 오답) |
| 15 | tagline `She's at 33 degrees and starting to ooze everywhere — hypothermia's hitting her coagulation.` | 15.0(원인)을 상대가 먼저 단정 | tagline `Her temp's down to 33 on my monitor — how's the field looking?` (말투 그대로) | 중 | 없음 |
| 16 | speakingStyle `리듬 변화를 짚는다` · tagline `Her rhythm's getting irregular as she cools — this could be hypothermia-driven, let's rewarm fast.` | 16.0·16.1·order 첫 줄을 먼저 함 | speakingStyle `다른 일에 집중하다 확인을 부탁한다` · tagline `I'm charting for a second — let me know if anything changes on your end.` | 중 | 없음(swap 16 오답 `It's probably just artifact…`는 계속 오답) |
| 17 | speakingStyle `다급히 조치를 알린다` · tagline `He's shivering hard now and his oxygen demand is spiking — we need to control this fast.` | 17.0·order 첫 줄을 먼저 함 | speakingStyle `도움을 청한다` · tagline `He just came in from the OR — can you take a look at him with me?` | 중 | 없음 |
| 18 | tagline `We've maxed out warming and her temp still won't come up — she keeps dropping.` · goals[1] `원인을 탐색하고 상급 재가온을 고려한다` | 18.0을 먼저 함. goals가 상급 재가온을 간호사가 정하는 꼴([범위]) | tagline `I just got back in the room — where are we with her temp?` · goals[1] `마취과에 알려 원인 탐색과 상급 재가온을 함께 정한다` (말투 `원인을 따져 묻는다`는 상대에게 맞아 그대로) | 중 | 없음 |
| 19 | tagline `She's down to 30 degrees and bradycardic — we're on the edge of a hypothermic arrest.` | 19.0·order 첫 줄을 먼저 함. KP 19.2가 이 사람의 목소리((가), K4) | tagline `Her temp's reading 30 on my screen — what are you seeing down there?` (말투 `단호히 지시한다`는 그대로) | 중 | 없음 |
| 20 | speakingStyle `조정을 제안한다` · mood `worried` · tagline `We overdid the warming — she's up to 38.5 now, so let's back off and cool her down.` · brief `과도한 가온으로 인한 고체온을 인지하고 조정하세요.` · goals[0] `과가온으로 인한 고체온을 인지한다` | 20.0·20.1을 먼저 하고, 원인을 단정하며(`We overdid…`) `cool her down`(식히기)까지 말한다. 마취과에 알리는 사람이 없다(§2 7, F4) | speakingStyle `확인을 부탁한다` · mood `neutral` · tagline `Her temp just read 38.5 — can you take a look at her with me?` · brief `가온 중 체온이 높이 오르는 것을 인지하고, 마취과에 알리며 가온을 조정하세요.` · goals[0] `가온 중 체온 상승을 인지하고 마취과에 알린다` · goals[1] 그대로 | **중~강** | 없음(swap 20 오답 `I'll uncover her completely to cool her down fast.`는 tagline에서 `cool her down`이 빠져 계속 오답) |

- persona.sub·name·gender는 21상황 모두 그대로 둔다(14만 A' 선택). speakingStyle 16곳(0·1·2·3·4·6·7·8·9·11·12·13·14·16·17·20), personality 7곳(0·3·6·9·11·12·14), mood 2곳(11·20)을 바꾼다. goals는 18·20, brief는 20만 바꾼다. 5는 그대로다.
- 새 tagline과 이어지는지 확인했다(제안 tagline → 첫 KP·order 첫 줄):
  - 2 `I've got her IV bags spiked and ready to hang.` → order 첫 줄 `Cold fluids drop the core temperature fast.` → 2.0 `Let's warm the IV fluids before infusing.`
  - 7 `…can you open some bottles for me?` → 7.0 `Let's warm the irrigation fluid first.`
  - 11 `…how's her temp looking?` → 11.0 `Her temperature is trending down — now 35.4.`
  - 12 `We'll be inducing in a few minutes, once the surgeon's here.` → 12.0 `Heat redistributes right after induction.`
  - 15 `…how's the field looking?` → order 첫 줄 `I'll alert the team about the bleeding risk.` → 15.0(K3을 받으면 `…may be impairing…`)
  - 19 `…what are you seeing down there?` → order 첫 줄 `I'm calling for help now — she's at high risk for a hypothermic arrest.`
  - 20 `Her temp just read 38.5 — can you take a look at her with me?` → 20.0 `We've overshot — her temp is climbing too high.` → order 줄 2(고친 뒤) `I'm letting anesthesia know right now.`
  - 그 밖의 상황도 모두 응답·보고로 이어진다(`_tagwrong.txt`의 ∩ X.0·∩ order1은 주제 명사뿐).

### 9-2. keyPhrase 문장 결정

63문장을 모두 판정했다. **바꾸기 권고는 셋이다(K1·K3·K4, 모두 중). K2는 유지(약)이고 고를 대안만 적었다.** 판정 기준은 지난 오너 결정이다: 마취과(의사) 몫(원인 단정·처치·약·혈액제제·상급 재가온·코드)을 간호사가 정하는 말은 요청·질문 꼴로, 사실과 다른 규칙은 바꾸기, 참이 아닌 단정은 조건을 붙이고, 지킬 수 없는 약속은 바꾸고, 상대를 3인칭으로 부르지 않는다. 위기에 누구나 하는 말(알리기·멈추기·도움 부르기)은 둔다. 어색하기만 한 문장은 두고, 이유가 약하면 유지를 권한다.

이 주제에도 같은 상황의 뉘앙스가 KP와 반대로 가르치는 곳이 있다(15.0 ↔ slider 15 why, 19.2 ↔ context 19). 그래서 K마다 **유지할 때 무엇을 고칠지**도 적었다. 대안 chunks와 words는 모두 `verify_lesson_content.py` 함수(V5·V8·V9·`word_appears`)로 확인했다(`_alt.txt`의 `K` 줄). 대안은 지금 words를 모두 남기게 골라 단어 카드가 바뀌지 않는다(example만 옮김).

| K | 문장 | 현재 en | 문제 | 대안 en · chunks · words · ko | 권고 | 연쇄 영향 |
|---|---|---|---|---|---|---|
| K1 | 5.2 | `We'll keep you warm and comfortable during surgery.` | **지킬 수 없는 약속.** 수술 전 환자에게 결과를 보장한다. 유도 직후 재분포로 사전 가온을 해도 중심 체온이 떨어진다(F3 원문). 같은 상황 swap 5 정답은 `I'll bring you a warm blanket and stay close.`(지킬 수 있는 행동)이고, **slider 5 why는 "하루 종일 따뜻할 거라거나 다시는 춥지 않을 거라는 말은 간호사가 지킬 수 없는 약속"이라고 가르쳐 이 KP와 부딪힌다.** 저작 A·B 메모도 같은 지적. 반대 근거: 수술 전 흔히 하는 안심의 말이고, 간호사가 실제로 할 일(가온)을 말한다 | `We'll work to keep you warm and comfortable during surgery.` · `["We'll work to", "keep you", "warm and comfortable", "during surgery", "."]` · words 그대로 `[w-keep, w-warm, w-comfortable, w-during, w-surgery]` · ko `수술 동안 따뜻하고 편안하시도록 힘쓸게요.` | **바꾸기(중)** | order 5 줄 3 `With that on, we'll keep you warm and comfortable during surgery.` → `With that on, we'll work to keep you warm and comfortable during surgery.` · ko `그걸 덮고, 수술 동안 따뜻하게 해 드리려고 힘쓸게요`. w-comfortable·w-during·w-surgery example·exKo. B는 why·distractorsKo·blank를 새로 |
| K2 | 12.2 | `Let's warm her before we go under.` | 마취되는 사람은 환자인데 주어가 `we`다(저작 A·B 메모). 뜻은 분명하고 내용은 맞다(사전 가온, F3). 오너 기준의 "어색하기만 한 것"에 든다 | (고를 때) `Let's warm her before she goes under.` · `["Let's", "warm her", "before she goes under", "."]` · words 그대로 `[w-warm, w-gounder]` · ko `마취되기 전에 환자를 데웁시다.` | **유지(약)** | 유지하면 ko만 KO4, chunks §9-3(`before we / go under`). 고르면 order 12 줄 3 `So let's warm her before we go under.` → `So let's warm her before she goes under.`, w-gounder example |
| K3 | 15.0 | `Her hypothermia is impairing coagulation.` | **[범위] 원인 단정.** 상대가 마취과 의사인데, 출혈의 원인을 간호사가 단정한다. 같은 상황 slider 15 why `원인을 단정하지 않고 본 것을 말하면 돼요`와 부딪힌다. 저체온이 응고를 떨어뜨린다는 것 자체는 사실이다(F6, 2차) — 조건을 붙이면 된다. 16.0 `…may be from her low temperature.`가 같은 꼴의 바른 예다 | `Her hypothermia may be impairing coagulation.` · `["Her hypothermia", "may be impairing", "coagulation", "."]` · words 그대로 `[w-hypothermia, w-impair, w-coagulation]` · ko `저체온 때문에 응고가 잘 안 되는 것일 수 있어요.` | **바꾸기(중)** | order 15 줄 2 `Her hypothermia is impairing coagulation, so let's rewarm aggressively.` → `Her hypothermia may be impairing coagulation, so let's rewarm aggressively.` · ko `저체온 때문에 응고가 잘 안 될 수 있으니 적극적으로 재가온합시다`. w-impair·w-coagulation example·exKo. **유지하면** slider 15 why 둘째 문장을 `원인은 마취과가 가리니, 본 것을 먼저 말해요.`로(§4-1). 새 tagline 15는 상대의 원인 단정을 뺐으므로, 유지하면 15.0이 대화에서 **처음 나오는 원인 단정**이 된다(받을 이유가 더 커짐) |
| K4 | 19.2 | `Handle her gently — cold hearts are irritable.` | **(가) 상대의 목소리.** 코드를 지휘하는 마취과 의사(`위기 지휘형`·`단호히 지시한다`)에게 다루는 법을 지시하고 원리까지 가르친다. 같은 상황 context 19는 같은 마취과 의사에게 `…cold hearts are irritable…`을 풀어 말하는 것을 틀렸다고 가르친다(§2 5). 내용은 우발적 저체온 자료의 권고와 맞다(F7, 2차) | `I'll handle her gently — cold hearts are irritable.` · `["I'll handle her", "gently", "— cold hearts are irritable", "."]` · words 그대로 `[w-handle, w-gentle, w-cold, w-heart, w-irritable]` · ko `부드럽게 다룰게요 — 차가운 심장은 과민하니까요.` | **바꾸기(중)** | order 19 줄 4 `As we do all that, handle her gently — cold hearts are irritable.` → `As we do all that, I'll handle her gently — cold hearts are irritable.` · ko `그동안 부드럽게 다룰게요 — 차가운 심장은 과민하니까요`. w-handle·w-gentle·w-heart·w-irritable example·exKo(W13과 함께). **두 번째 길:** 19.2를 유지하고 C1만 고친다. C1은 어느 쪽이든 고친다 |

**유지 권고(60문장):**
- **0.0 `Let's monitor her core temperature continuously.`** — **유지.** `Let's`로 함께 하자는 제안이다. ko만 KO1.
- **1.2 `I'll set it to the appropriate temperature.`** — **유지.** 설정은 제조사 사용 설명대로 하고 목표에 이르면 조절한다(F2 원문). chunks §9-3.
- **6.2 `…every fifteen minutes.` · 11.2 `Let's reassess in ten minutes.`** — **유지(약).** 지침보다 잦은 쪽이라 해롭지 않다(§0, F1 2차). **유지할 때 고칠 것:** B의 why에 "간격은 기관 정책을 따라요"를 넣는다. 6.2 ko는 KO3.
- **12.0·12.1** — **유지.** 사실과 맞다(F3). 겹침은 seed 12를 고쳐 푼다(§9-1).
- **13.2 `I'll keep the forced-air warmer maximized.`** — **유지(약).** 처음 높게 두고 목표에 이르면 조절한다(F1 2차·F2 원문). ko는 KO5.
- **14.0 `Our target is to keep her above 36 degrees.`** — **유지.** 36°C 미만이 저체온이다(F3 원문). why에 "섭씨"를 넣으면 더 좋다(약). chunks §9-3.
- **15.1 · 16.1 · 19.1** — **유지(약).** `Let's`로 함께 하자는 제안이고, 제제 가온·리듬 감시·카트 준비는 간호사 몫이다. 상급 재가온과 코드 결정을 가져가는 말이 아니다.
- **16.0 `The arrhythmia may be from her low temperature.`** — **유지.** `may be`로 단정하지 않는다.
- **16.2 `Keep the crash cart close by.`** — **유지(약).** 위기에 누구나 하는 대비 말이다. **유지할 때 고칠 것:** order 16 줄 4 `Keep the crash cart close by in case it changes.` → `I'll keep the crash cart close by in case it changes.` · ko `바뀔 경우에 대비해 카트를 가까이 둘게요`(카트를 가져오는 것은 간호사 몫).
- **17.1 `Let's actively warm him and consider medication.`** — **유지(약).** `Let's … consider`는 함께 검토하자는 말로 읽힌다. **유지할 때 고칠 것:** B의 why에 "약은 처방을 요청한다"를 넣는다(F8). 혼자 정하는 비KP 17.4는 S3으로 고친다.
- **17.2 `Increase his oxygen and watch his saturation.`** — **유지(약).** 회복실에서 산소를 늘리는 것은 보통 프로토콜·처방 안에서 간호사가 한다. 원문은 확인하지 못했다. **유지할 때 고칠 것:** why에 "프로토콜·처방에 따라"를 넣고, order 17 줄 3 `Increase his oxygen and watch his saturation as he warms.` → `Let's increase his oxygen and watch his saturation as he warms.` · ko `데우는 동안 산소를 늘리고 포화도를 봅시다`(상대 회복실 간호사에게 명령하지 않게).
- **18.1 `Let's look for an underlying cause.` · 18.2 `We may need advanced rewarming methods.`** — **유지(약·유지).** 함께 찾자는 제안과 `may need`의 가능성이다. 상급 재가온을 정하는 말이 아니다. seed 18 goals[1]만 고친다(§9-1). chunks §9-3.
- **20.0 · 20.1 · 20.2** — **유지(20.0·20.2는 약).** 과가온 설정에서 가온을 줄이는 것은 맞다(F2·F4 원문). 빠진 "마취과에 알리기"는 seed 20 brief·goals, order 20 줄 2, swap 20 why(N8), context 20 fix(C2)로 채운다. 새 tagline 20은 상대의 `We overdid the warming`을 뺐으므로 20.0 `We've overshot`이 처음 원인을 말하는 말이 된다. 가온 장비는 간호사가 다루고 장면 설정(brief)이 과가온이라 유지하되, **유지할 때 고칠 것:** B의 why에 "다른 원인도 있을 수 있어 마취과와 함께 봐요"(F4·F5)를 넣는다.
- 그 밖의 KP(0.1·0.2, 1.0·1.1, 2.0~2.2, 3.0~3.2, 4.0~4.2, 5.0·5.1, 6.0·6.1, 7.0~7.2, 8.0~8.2, 9.0·9.1·9.3(상황 9는 KP가 9.0·9.1·9.3이다), 10.0~10.2, 11.0·11.1, 13.0·13.1, 14.1·14.2, 15.2, 17.0, 18.0, 19.0) — 학습자의 목소리이고 F1~F9와 맞다. **유지.** ko는 KO1~KO6, chunks는 §9-3.

### 9-3. keyPhrase chunks 구 경계(보고만)

모두 V5·V8·V9를 함수로 확인했다(`_alt.txt`의 `R` 줄). 두 덩어리로만 나누면 V8(의미 덩어리 3개 이상)에 걸려서, 11.1·18.2·19.0·10.0·12.0·14.1·0.2는 동사나 짧은 말을 따로 떼었다.

| 문장 | 현재 chunks | 끊긴 곳 | 대안 chunks |
|---|---|---|---|
| 0.1 | `I'll watch / for any / downward trend` | 명사구 `any downward trend` | `["I'll watch", "for", "any downward trend", "."]` |
| 1.2 | `I'll set it / to the appropriate / temperature` | 명사구 `the appropriate temperature` | `["I'll set it", "to", "the appropriate temperature", "."]` |
| 2.1 | `Cold fluids / drop the core / temperature fast` | 명사구 `the core temperature` | `["Cold fluids", "drop", "the core temperature", "fast", "."]` |
| 3.1 | `A warmer room / reduces the patient's / heat loss` | 명사구 `the patient's heat loss` | `["A warmer room", "reduces", "the patient's heat loss", "."]` |
| 5.0 | `Let me check / your temperature / before we / go in` | 부사절의 주어와 동사 | `["Let me check", "your temperature", "before", "we go in", "."]` |
| 11.1 | `I'm escalating / our / warming measures` | 명사구 `our warming measures` | `["I'm", "escalating", "our warming measures", "."]` |
| 12.2(K2를 유지할 때) | `Let's warm her / before we / go under` | 부사절의 주어와 동사 | `["Let's warm her", "before", "we go under", "."]` |
| 14.0 | `Our target / is to keep her / above / 36 degrees` | 전치사구 `above 36 degrees` | `["Our target", "is", "to keep her", "above 36 degrees", "."]` |
| 18.1 | `Let's look / for an underlying / cause` | 명사구 `an underlying cause` | `["Let's look", "for", "an underlying cause", "."]` |
| 18.2 | `We may need / advanced rewarming / methods` | 명사구 `advanced rewarming methods` | `["We", "may need", "advanced rewarming methods", "."]` |
| 19.0 | `She's / at high risk / for a hypothermic / cardiac arrest` | 명사구 `a hypothermic cardiac arrest` | `["She's", "at high risk", "for", "a hypothermic cardiac arrest", "."]` |
| (약) 10.0 | `Let's warm / all / the blood products` | 명사구 `all the blood products` | `["Let's", "warm", "all the blood products", "."]` |
| (약) 12.0 | `Heat redistributes / right after / induction` | 전치사구 `right after induction` | `["Heat", "redistributes", "right after induction", "."]` |
| (약) 14.1 | `Normothermia lowers / infection / and bleeding risk` | 등위 명사구 `infection and bleeding risk` | `["Normothermia", "lowers", "infection and bleeding risk", "."]` |
| (약) 0.2 | `Keeping her / normothermic / is the goal` | 동명사구 `Keeping her normothermic` | `["Keeping her normothermic", "is", "the goal", "."]` |

11건 + (약) 4건 = 15건. 12.2는 K2를 유지할 때만 쓴다(고르면 대안 문장의 chunks가 대신한다). K1·K3·K4의 대안 문장 chunks는 §9-2에 있다.

---

## 10. B에게 넘길 것(참고)

- **문장이 바뀌어 v46 필드(tag·icon·why·decoy·distractorsKo 둘·blank)를 새로 쓸 곳:** 5.3·9.2·17.4(S1~S3). KP를 바꾸면 5.2·15.0·19.2(K1·K3·K4), K2를 고르면 12.2.
- **chunks만 바뀌는 곳:** 0.5·6.3·11.3(S5). KP는 §9-3(오너가 받을 때). decoy가 새 청크와 같아지지 않는지만 본다.
- **문장 ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳:** 3.5·9.5·20.3(S4), 0.0(KO1)·1.0(KO2)·6.2(KO3)·13.2(KO5)·19.0(KO6), K2를 유지하면 12.2(KO4). 지금 distractorsKo에 남은 `그녀`·`그가`(0.0·9.5·12.2·19.0)도 새 ko에 맞춰 뺀다.
- **`온풍기`(W9를 받을 때, 약):** 1.0 tag `온풍기 놓기`와 distractorsKo 둘, 1.4 distractorsKo `이 담요에 온풍기 호스가 잘 연결됐어요.`, 13.2 tag `온풍기 최대`와 distractorsKo 둘, order 1·13 why. 강제공기 가온기 본체를 가리키므로 틀린 말은 아니지만 단어 카드 ko `가온기`와 맞추면 좋다.
- **why에 넣을 것(유지하는 KP):** 6.2·11.2 "간격은 기관 정책을 따라요" · 14.0 "섭씨"(약) · 17.1 "약은 처방을 요청해요" · 17.2 "회복실 프로토콜·처방에 따라" · 20.0 "다른 원인도 있을 수 있어 마취과와 함께 봐요" · 5.3(S1) "잰 뒤에, 춥다는 느낌을 받아들이며 하는 말". 지금 why가 이 문장들을 옳다고 단정하지 않는 것(저작 B 메모)은 맞다.
- **order 줄:**
  - **★ 15 줄 3** `Whatever the anesthesiologist orders, I'll run through the warmer.` — 상대가 마취과 의사인데 3인칭으로 부르고, `run` 뒤 목적어가 빠졌다 → `Whatever you order, I'll run it through the warmer.` · ko `지시하시는 건 모두 가온기를 거치게 할게요`.
  - **(중) 20 줄 2** `I'm flagging it to the team right now.` → `I'm letting anesthesia know right now.` · ko `지금 바로 마취과에 알리고 있어요`(상대가 순회간호사라 3인칭이 맞다, §2 7). order 20 why `…팀에 알린 뒤…`도 `마취과에 알린 뒤`로.
  - (약) 20 줄 3 `With that said, let's reduce the active warming now.` — `With that said`는 '그렇긴 하지만'이라 앞 줄과 이어지지 않는다 → `Meanwhile, let's reduce the active warming now.` · ko `그사이 지금 능동 가온을 줄입시다`.
  - (약) 16 줄 4 `Keep the crash cart close by in case it changes.` → `I'll keep the crash cart close by in case it changes.` · ko `바뀔 경우에 대비해 카트를 가까이 둘게요`(§9-2 16.2).
  - (약) 17 줄 3 `Increase his oxygen and watch his saturation as he warms.` → `Let's increase his oxygen and watch his saturation as he warms.` · ko `데우는 동안 산소를 늘리고 포화도를 봅시다`(§9-2 17.2).
  - K에 딸린 줄: 5 줄 3(K1) · 12 줄 3(K2를 고를 때) · 15 줄 2(K3) · 19 줄 4(K4). 값은 §9-2.
  - ko만: 1 줄 2 `그 담요에 온풍기 호스를…` → `가온기 호스`(약) · 13 줄 3 `…온풍기를 최대로…` → `가온기`(약) · 6 줄 4 `…추이를 기록할게요` → `…추이를 볼게요`(KO3) · 9 줄 2 `그가 오기 전에` → `환자가 오기 전에` · 9 줄 3 `그가 오면` → `환자가 오면`.
- **blank:** 오답 하나가 정답과 길이가 크게 다른 25문장(§8 목록). 정답이 둘이 되는 오답이 없는지 함께 봐 달라.
- **둘 다 사실문 29문장(저작 B 메모):** B 검토 몫. 이 검토가 3.5(ko)·15.0(K3)을 바꾸면 새 문장 기준으로.
- **W 반복 검사:** 새 9.2 `Let's pre-warm him early, while he's still awake.`는 9.1 `Let's pre-warm before induction.`·9.4 `…so let's start early.`와, 새 swap 3 정답 `Let's raise the room temperature a bit before she comes in.`은 KP 3.0과, 새 5.3 `Your temperature reads normal, but let's still get you warm.`은 5.0·5.1과 꼴이 닮았다. `check_theme_repetition`(W18~W20)으로 확인해 달라.

---

## 11. 종합

강제공기 가온(호스는 담요에 연결, 처음 높게 두고 목표에서 조절), 수액·혈액·세척액 가온, 실내 온도, 노출 줄이기, 소아·노인 위험, 유도 뒤 재분포와 사전 가온, 36°C 목표, 위기에 알리고 도움을 부르는 흐름은 NICE·AORN·제조사 설명서와 맞게 가르친다. 원문과 다른 사실은 slider 20 하나다(가온을 끄는 말을 오답으로 가르침, N5). 위치 분포(7/7/7 셋 다)와 context 장면 설계도 좋다. 다만 다음이 이 주제의 약점이다.
- **slider 20이 가온을 끄는 처치를 오답으로 가르친다**([사실], N5).
- **같은 상황 안에서 서로 어긋난다.** slider 10은 간호사의 일을 하고 있다고 알리는 말을 오답으로, slider 3은 KP 3.0과 같은 가벼운 청을 오답으로 가르친다. slider 2·13 오답은 같은 상황 비KP와 거의 같다. context 19는 KP 19.2가 가르치는 말을 틀렸다고 가르친다.
- **w-warmer의 ko `온풍기`가 수액·혈액 가온기에 맞지 않고**, 비교급 `A warmer room`에도 같은 단어가 붙었다.
- **seed 20상황**에서 tagline이 학습자의 말을 먼저 하고 상대의 말투가 학습자를 묘사한다. 20(과가온)은 원인을 단정하고 아무도 마취과에 알리지 않는다.
- KP 셋(5.2 지킬 수 없는 약속, 15.0 원인 단정, 19.2 상대의 목소리)이 오너 기준에 걸린다.

그 밖에 고칠 것은 다음과 같다.
- 정답이 둘이 되는 단어 오답 2개(maximal·maximized의 `maximum`)와 불쾌한 오답·조각 4개(chick·gay, 중 fart, 약 dolt), 은행 안 같은 ko 2쌍(place·put, close·closeby).
- ko를 그대로 되풀이한 cue 12개.
- 결정 11에서 놓친 것: `gentle` 헤드워드(문장은 `gently`), start·trend·back off·drop의 ko.

★ 항목과 [사실]·[범위] 항목을 고치고, §9의 사용자 결정(K1~K4·seed)을 반영한 뒤 다시 검사를 통과하면 내보내도 된다.

**개수:** 고칠 것 **50건** = 단어 21(W1~W21) · 뉘앙스 10(N1~N10) · context 3(C1~C3) · swap ko 5(SK1~SK5) · 문장 5(S1~S5, S4·S5는 각 3문장) · KP ko 6(KO1~KO6, KO4는 K2를 유지할 때만).
- **★ 9건:** W1 · W2 · W3 · W9 · W10 · W11 · W18 · N1 · N2.
- **안전·범위·사실 3건:** [안전] 0 · [사실] 1(N5) · [범위] 2(N2·S3).
- **(중) 13건:** W4 · W8 · W12 · W13 · N3 · N4 · N5 · N8 · C1 · S1 · S2 · S3 · KO2. **(약) 25건:** W5 · W6 · W14~W17 · W19 · N6 · N7 · N9 · N10 · C2 · C3 · SK1~SK5 · S4 · S5 · KO1 · KO3~KO6. **(권장) 1건:** W21. 표시 없음 2건: W7 · W20(딸린 것).
- B에게 넘길 order 줄은 개수에 넣지 않았다(★ 15 줄 3, 중 20 줄 2, 약 셋, §10).

**이와 별도로 사용자 결정:**
- **KP 63문장:** 바꾸기 3건(K1 5.2 지킬 수 없는 약속 · K3 15.0 [범위] 원인 단정 · K4 19.2 (가) 상대의 목소리, 모두 중). K2 12.2는 유지(약)이고 고를 대안만 적었다. 나머지 60문장 유지(그중 「유지할 때 고칠 것」이 붙은 것: 0.0·6.2·11.2·13.2·16.2·17.1·17.2·19.0 등은 ko·why·order로 손봄, §9-2).
- **seed 21상황:** 20상황 고치기(5만 ✓). (나)+(다) 16상황(0·1·2·3·4·6·7·8·9·11·12·13·14·16·17·20), (다) 3상황(10·15·18), (가)+(다) 1상황(19). 18은 goals[1] [범위], 20은 중~강(brief·goals도). 같은 직군 10상황은 **선택 B 권고**(sub 그대로), 14만 A'(`신규 순회간호사`)를 고를 수 있다.
- **KP chunks 구 경계 보고 15건**(11 + 약 4, §9-3). 비KP chunks 3문장은 고칠 것(S5)에 넣었다.
