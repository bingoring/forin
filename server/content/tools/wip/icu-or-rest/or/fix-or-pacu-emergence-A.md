# or-pacu-emergence — A 검토 (1단계: §0·§5-2·§9)

- 2026-12-22, 저작 전 원본(`base-or-pacu-emergence.yaml` 105문장, `in-or-pacu-emergence.json`)과 정본 seed(`nurse/topics/or.yaml`, 읽기만)를 보고 썼다. 저작 중인 `*.A.yaml`·`*.B.yaml`은 읽지 않았다.
- 2단계가 나머지 절을 채운다. 1단계에서 할 수 없어 넘긴 것은 §9 끝의 「2단계로 넘김」에 있다.
- **선택 이름:** A = seed에서 상대의 직군·경력을 바꾼다(sub와 tagline) · B = 상대(sub)는 두고 tagline을 바꾼다(필요하면 말투·성격도) · C = keyPhrase en을 바꾼다 · ✓ = 그대로 둔다.
- 함수 확인: `_reviewA_or-pacu-emergence_alt.py` → `.txt`(FAIL 0).

## 0. 판정 기준과 원문 대조(조회일 2026-12-22)

확인 수준은 넷으로 적는다.
- **원문 확인:** PDF 본문을 글자로 뽑아 직접 읽었다.
- **원문 확인(요약 경유):** 페이지를 열었지만, 읽어 주는 도구가 요약한 답으로 봤다. 문장 하나하나는 다시 대조하지 않았다.
- **검색 요약:** 본문을 열지 못했다(차단·404 등).
- **확인 못 함:** 근거를 찾지 못했다. 이런 항목은 사실 오류라고 적지 않는다.

UToledo와 Houston Methodist는 **한 병원의 예**이지 전국 기준이 아니다. Stanford 매뉴얼은 마취 제공자용이라 「무엇을 하나」의 근거일 뿐 「간호사가 하나」의 근거는 아니다.

| 번호 | 물음 | 원문 내용(요약) | 출처 | 확인 수준 |
|---|---|---|---|---|
| F1 | 호흡수 8에서 날록손과 보고(6) | Houston Methodist의 PACU 오더세트는 날록손 PRN(0.1 mg IV)을 **미리 선택된 오더**로 둔다. 쓰는 조건은 호흡수 8 이하이거나, 졸리고 깨우기 어려울 때다. 같은 문서의 머리말은 「8 미만」이라고 써서 서로 다르다. 투여하면 마취과에 알리고, 날록손이 필요하면 의사나 응급팀을 부르게 한다. → 6.0의 「여덟, 얕음」은 이미 오더 조건에 닿았거나 바로 그 경계다. | https://it.houstonmethodist.org/wp-content/uploads/2020/01/1461_HM_IP_ANES_ADULT_ANESTHESIA_POST_OP.pdf (2019-04 인쇄본) | 원문 확인 |
| F2 | 같은 물음, 다른 기관 | NHS Highland는 호흡수 9 미만이면서 진정 점수 1~2이면 기도를 확보하고 산소를 주고 통증팀에 연락하게 한다. 7 미만이면 도움을 부르고 날록손을 준다. AHRQ PSNet이 실은 POSS 표는 자극해도 거의 반응이 없는 4점에서 마약을 멈추고, **오더에 따라** 날록손을 고려하고, 의사에게 알리게 한다. | https://www.rightdecisions.scot.nhs.uk/tam-treatments-and-medicines-nhs-highland/adult-therapeutic-guidelines/acute-pain/naloxone-and-managing-opioid-complications-guidelines/ · https://psnet.ahrq.gov/sites/default/files/2022-01/final_spotlight_stacked_opioid_administration_01.03.2022.pdf | NHS는 원문 확인(요약 경유) / POSS는 원문 확인 |
| F3 | 마약성 호흡정지의 순서(18) | 맥박이 있으면 기도를 열고 백마스크 환기를 먼저 하고, 날록손은 되도록 빨리 준다. **날록손을 준비하거나 주느라 응급 호출을 늦추지 않는다.** PSNet도 기도와 환기를 가장 앞에 둔다. | https://www.openanesthesia.org/keywords/acls-special-considerations/ · 위 PSNet | OpenAnesthesia는 원문 확인(요약 경유) / PSNet은 원문 확인 / AHA 2025 본문은 검색 요약(403) |
| F4 | 잔류 근이완(7) | 머리 들기·악력 같은 임상 검사는 민감도와 특이도가 모두 낮다. 잔류 차단은 사연속반응비(TOF 비) 0.9 미만으로 정의한다. TOF 0.9 미만인 환자는 회복실에서 근력 약화 증상이 더 많고 심했다. → 약하면 의심할 근거가 되지만, 정상이라고 배제하지는 못한다. | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10856567/fullTextXML · Anesth Analg 2013 초록(PMID 23337416) | 원문 확인(요약 경유, 앞부분 10만 자) / ASA 2023 지침 본문은 검색 요약 |
| F5 | 부분 기도 폐쇄(9) | UToledo PACU 간호 지침(2025-06): 머리 자세를 바꾸고 → 턱 밀어 올리기·턱 들기 → 필요하면 흡인 → **마취과 의사에게 알린다.** 「풀리지 않으면」 같은 조건은 없다. Merck: 손으로 여는 방법에 기도 유지기를 더하고, 그래도 안 되면 CPAP를 고려한다. | https://www.utoledo.edu/policies/utmc/nursing/guidelines/pacu-pat-pec/pdfs/Guideline%20PACU%20-%20Emergency%20conditions.pdf · https://www.merckmanuals.com/professional/critical-care-medicine/how-to-do-basic-airway-procedures/how-to-do-head-tilt-chin-lift-and-jaw-thrust-maneuvers | UToledo는 원문 확인 / Merck는 원문 확인(요약 경유) |
| F6 | 구강 기도기(9.2) | 의식이 있거나 구역반사가 있으면 절대 금기다. 구역반사가 남은 둔한 환자에게는 비강 기도기를 먼저 쓴다. → 깨어나는 환자에게 **준비**는 맞지만, 넣기 전에 반사를 확인해야 한다. | https://www.msdmanuals.com/professional/critical-care-medicine/how-to-do-basic-airway-procedures/how-to-insert-an-oropharyngeal-airway | 원문 확인(요약 경유) |
| F7 | 산소포화도 90(10) | Houston Methodist 오더는 산소포화도를 94% 위로 유지하도록 산소를 조절하게 한다. 한 연구에서 회복실 간호사는 90% 미만이 20초 이상이면 마취과 의사에게 알렸고, 가장 흔한 원인은 상기도 폐쇄(75.5%)였다. Stanford는 100% 산소, 도움 요청, 파형·탐촉자 확인을 든다. | F1 URL · https://www.pubmed.gov/25185590/ 를 함께 띄운 검색 결과(75.5%가 어느 논문의 값인지는 확인 못 함) · https://web.stanford.edu/dept/anesthesia/em/epic-manual.pdf | HM·Stanford는 원문 확인 / 연구는 검색 요약 |
| F8 | 심박수 48·저혈압(11) | Stanford 서맥 카드는 심박수 50 미만이면서 관류가 부족할 때다. 첫 줄이 팀에 알리고 코드를 부르는 것이다. 저혈압 카드도 도움 요청이 먼저고, 그 뒤에 정맥로를 확인하고 수액을 빠르게 준다. 회복실 간호사가 몇에서 알려야 하는지 정한 미국 전국 기준은 찾지 못했다. | F7의 Stanford URL | 원문 확인 / 간호사 보고 기준은 확인 못 함 |
| F9 | Aldrete와 퇴실 판단(12) | 수정 Aldrete는 활동·호흡·순환·의식·산소포화도 다섯 항목이고, 9점 이상이면 1단계 회복실 퇴실이 가능하다고 본다(기관에 따라 8~10). **ASA 기준 V(2019 개정): 퇴실 책임은 의사에게 있다. 의사가 없을 때는 PACU 간호사가 기준 충족 여부를 판정하고, 책임 의사 이름을 기록한다.** UToledo는 점수 8~10과 마취과 의사의 승인을 요구한다. | https://www.openanesthesia.org/keywords/pacu-discharge-criteria/ · https://static1.squarespace.com/static/5e6d2ea8ff954d5b7b122439/t/61f85993eb7e9f2bb6858fcc/1718141350030/ASA+Standards+for+Post+Anesthesia+Care.pdf (ASA 사이트가 아닌 사본) · https://www.utoledo.edu/policies/utmc/nursing/unit/PACU_OPS/pdfs/3364-125-05-admission-and-discharge-of-post-anesthetic-patients.pdf | OpenAnesthesia는 원문 확인(요약 경유) / ASA·UToledo는 원문 확인 |
| F10 | 활력징후 간격(3.0) | 처음 15분은 5분마다, 안정되면 15분마다(OpenStax가 2018년 자료를 인용). 기관마다 다르다. ASPAN 기준 원문은 열지 못했다. | https://openstax.org/books/medical-surgical-nursing/pages/27-1-postanesthesia-recovery-and-care | 원문 확인(요약 경유) / ASPAN은 확인 못 함 |
| F11 | 떨림(8) | UToledo 체온 정책(2023, ASPAN 기준 인용): 떨거나 춥다고 하면 체온이 정상이어도 저체온 경로를 따른다. 담요 같은 수동 가온과 온풍 같은 능동 가온을 하고 15분마다 체온을 잰다. 약은 Houston Methodist 오더세트에서 meperidine이 **선택 항목(기본 해제)**이다. 반면 구토 약 ondansetron은 **기본 선택**이다. 떨림은 저체온 말고 통증 때문에도 온다. | https://www.utoledo.edu/policies/utmc/nursing/unit/PACU_OPS/pdfs/3364-125-28-thermal-management-of-the-peri-operative-patient.pdf · F1 URL · Minerva Anestesiol 2003 초록(PMID 12768180) | UToledo·HM은 원문 확인 / 초록은 요약 경유 |
| F12 | 각성 흥분(13) | OpenAnesthesia(소아 중심)는 통증·저산소·이산화탄소 이상·저혈당·저혈압·뇌압 상승 같은 위험한 원인을 먼저 살피고, 대부분은 지지와 손상 예방으로 가라앉는다고 쓴다. 방광 팽만은 이 문서에 없고, 성인 문헌의 검색 요약에서 요의·도뇨관이 위험 요인으로 나온다. | https://www.openanesthesia.org/keywords/emergence-delirium/ · 검색 결과의 PMC7403114 | 원문 확인(요약 경유) / 성인의 확인 순서와 방광 팽만은 검색 요약 |
| F13 | 각성 지연(14·19) | Stanford: 팀에 알리고 → 마취제가 꺼졌는지 확인 → 저산소·고이산화탄소·저체온·저혈압 교정 → 잔류 근이완 확인·역전 → 신경학적 검사 → 약물 역전 → 혈당 순이다. OpenAnesthesia는 60~90분 안에 깨어나야 한다고 보고, 약물 영향이 가장 흔한 원인이라고 쓴다. 잔류 약물의 확인·역전은 임상의 몫으로 적혀 있다. | F7의 Stanford URL · https://www.openanesthesia.org/keywords/delayed-emergence-after-anesthesia/ | Stanford는 원문 확인 / OpenAnesthesia는 원문 확인(요약 경유) |
| F14 | 후두경련(16) | OpenAnesthesia: 자극을 없애고, 꼭 맞는 마스크로 100% 산소 CPAP를 주고, 턱을 힘껏 밀어 올린다. 과격한 마스크 환기는 피한다. 회복실 간호사 교육 자료(Dyer, 2022)는 완전 후두경련에서 도움 요청 → 기도 열기 → 백마스크 양압 → 석시닐콜린 순으로 적는다. | https://www.openanesthesia.org/keywords/laryngospasm/ · https://s3.amazonaws.com/nursing-network/production/files/113256/original/Perianesthesia_emergencies_ABC_27s_handouts.pdf | OpenAnesthesia는 원문 확인(요약 경유) / Dyer는 원문 확인 |
| F15 | 무호흡·정지의 순서(15·18·20) | UToledo PACU: 마취과 호출 버튼을 누르고 → 응급 카트와 제세동기를 침대 곁으로 → CPR. 순환 허탈의 수액은 F8. **오더 없이 간호사가 먼저 수액을 여는 것이 되는지는 확인하지 못했다.** | F5의 UToledo URL · F7의 Stanford URL | 원문 확인 / 수액 주체는 확인 못 함 |
| F16 | 「수술이 잘 끝났다」는 말(0.0·5.0) | 간호사가 이 말을 해도 되는지 정한 규정은 찾지 못했다. 오리건 의사면허위원회는 수술 환자의 설명과 관리 책임을 집도의에게 둔다. ASA 기준 III은 수술·마취 경과를 PACU 간호사에게 인계하게 하므로, 간호사가 경과를 알 근거는 있다. | https://www.oregon.gov/omb/board/philosophy/pages/care-of-the-surgical-patient.aspx · F9의 ASA URL | 오리건은 검색 요약 / ASA는 원문 확인 / 표현 자체는 확인 못 함 |

**판정 기준(이 주제)**
- **A와 B를 가르는 선.** A는 상대의 직군이나 경력을 바꾸는 것이고, B는 상대(sub)를 두고 tagline을 바꾸는 것이다. B에서도 personality·speakingStyle이 학습자 몫(보고·지시)을 묘사하면 함께 고친다(묶음 12의 선택 B와 같은 뜻).
  - keyPhrase가 `Let's …`·보고·「내가 하겠다」이면 같은 회복실 간호사에게 자연스럽다 → **B**.
  - keyPhrase가 상대에게 시키거나 가르치는 말이고, 새 tagline에서 상대가 잘못 읽거나 어쩔 줄 몰라야 장면이 서면 → **A(신규 회복실간호사)**.
  - 위기라도 상대가 달려온 동료이거나 이미 손을 보태고 있으면, 짧은 지시는 동료에게 하는 말로 맞다 → **B**.
- **날록손(6·18).** 상대가 의사가 아니라 회복실 간호사라서 「의사가 요청했는가」로는 가릴 수 없다. 대신 **미리 난 PRN 오더나 프로토콜이 있는가**로 본다(F1·F2). 준비는 둔다. 투여를 시키는 말에는 근거(`per protocol`)를 문장 안에 넣는다. keyPhrase는 복습 카드에서 장면 없이 나오기 때문이다.
- **도움 요청·보고.** 조건으로 미루면 바꾼다. 이미 보고할 조건이면 더 그렇다(F1·F5·F8).
- **환자에게 약을 권하는 말(4.1·8.2).** 기본 PRN 오더가 있는 구토 약과, 선택 항목이고 가온이 먼저인 떨림 약을 나눠 본다(F11).
- **원인 확인(14.1·19.1).** 산소포화도와 혈당은 간호사가 볼 수 있고, 잔류 약물의 판정과 역전은 마취과 몫이다(F13). 묶음 12의 position-injury K3(검사를 보낼지 물어본다)이 선례다.

---

## 5-2. keyPhrase 문장의 ko만

en은 그대로 두고 ko만 고친다(결정 없이 가능). 고치면 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓴다.

| 문장 | 지금 ko | 고칠 ko | 까닭 |
|---|---|---|---|
| 3.2 | 변화가 있으면 바로 표시할게요. | 변화가 있으면 바로 알릴게요. | 여기서 `flag`는 표를 남기는 것이 아니라 바로 알리는 것이다. 단어 w-flag의 ko 「표시하다」도 2단계에서 함께 본다 |
| 6.0 | 호흡수가 떨어지고 있어요 — 지금 여덟이에요. | 호흡수가 떨어지고 있어요 — 지금 분당 8회예요. | 수치에 단위가 없어 어색하다 |
| 19.2 | 마취팀을 부르고 즉시 상황을 격상하세요. | 마취팀을 부르고 바로 상급자에게도 알리세요. | `escalate`는 윗선에 올려 도움을 넓히는 일이다. 「상황을 격상」은 병원에서 쓰지 않는 말이다 |
| 20.0 | 혈압이 급격히 떨어졌어요 — 허탈에 빠지고 있어요. | 혈압이 급격히 떨어졌어요 — 순환 허탈이 오고 있어요. | 「허탈에 빠지다」는 기운이 빠진 마음으로 읽힌다 |
| 1.2(약) | 기도를 열어 두게 머리 자세를 바꿔 봅시다. | 기도가 계속 열려 있게 머리 자세를 바꿔 봅시다. | `keep it open`의 뜻을 살린다 |
| 16.0(약) | 후두경련이에요 — 지금 양압을 적용하세요. | 후두경련이에요 — 지금 양압을 걸어 주세요. | 「적용하세요」는 번역 투다 |

바꾸기를 권하는 8문장의 새 ko는 §9-2에 있다. keyPhrase에는 `draw up`과 `code cart`가 없다(비keyPhrase 15.4의 「코드 카트」는 2단계에서 「응급 카트」로).

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정

판정 기호: **(가)** keyPhrase가 학습자의 말이 아니다 · **(나)** tagline이나 persona가 학습자 쪽 말·일을 한다 · **(다)** tagline이 학습자의 첫 문장과 같은 뜻을 먼저 말한다(선 1) · **✓** 고칠 것 없음.

강약은 이렇게 갈랐다. **강**은 tagline이 X.0에 더해 X.1이나 X.2까지 먼저 말하거나 상대의 역할이 어긋난 곳, **중**은 X.0만 겹치는 곳이다.

| 상황 | persona(상대) · speakingStyle | tagline의 목소리 | 학습자의 첫 keyPhrase | 판정 | 권고 |
|---|---|---|---|---|---|
| 0 각성 의식 사정 | 환자 63세 남 · `느리고 어눌하게 말한다` | 환자가 어디인지 묻는다 | `You're in the recovery room and your surgery went well.` | ✓ 질문에 답한다 | **✓** |
| 1 기도 개방 확인 | PACU RN · `관찰을 공유한다` | **학습자의 제안** 1.0을 거의 그대로, 1.1(깨끗한 호흡음)도 먼저 | `Let's confirm his airway is patent.` | (다)+(나) | **B 강** |
| 2 산소 투여 | 환자 57세 여 · `불안하게 확인한다` | 환자가 증상을 말하고 정상인지 묻는다 | `I'm giving you some oxygen to help you breathe easier.` | ✓ | **✓** (2.2는 K1) |
| 3 회복 활력 감시 | PACU RN · `수치를 확인하며 말한다` | **학습자의 제안** 3.0(5분마다)을 먼저 | `Let's check her vitals every five minutes.` | (다) | **B 중** |
| 4 통증·오심 초기 사정 | 환자 43세 여 · `힘겹게 호소한다` | 환자가 통증과 오심을 호소한다 | `On a scale of zero to ten, how bad is your pain?` | ✓ 호소를 받아 정도를 묻는다 | **✓** |
| 5 지남력 확인 | 환자 74세 남 · `두서없이 묻는다` | 환자가 수술과 요일을 묻는다 | `Your surgery is all done and it went well.` | ✓ 두 질문에 5.0·5.1이 차례로 답한다 | **✓** |
| 6 호흡 억제 감시 | PACU RN · `관찰을 즉시 공유한다` | **학습자의 보고** 6.0(여덟)에 원인(마약)까지 단정 | `His respiratory rate is dropping — now eight.` | (다)+(나) | **B 강** |
| 7 잔류 근이완 감시 | PACU RN · `소견을 명확히 말한다` | **학습자의 보고** 7.0·7.1을 모두 먼저 | `Her grip strength is weak and head lift is poor.` | (다)+(나) | **B 강** |
| 8 shivering 대응 | 환자 53세 여 · `떨며 호소한다` | 환자가 춥고 떨린다고 호소한다 | `I'm bringing you warm blankets right now.` | ✓ | **✓** (8.2는 K3) |
| 9 기도 폐쇄 조기 인지 | PACU RN · `관찰을 즉시 알린다` | **학습자의 보고·제안** 9.0·9.1을 모두 먼저 | `I hear snoring — his airway is partially obstructed.` | (다)+(나) | **A 강** |
| 10 저산소 조기 감시 | PACU RN · `상태를 짚어 보고한다` | **학습자의 보고** 10.0(90)을 먼저 | `Her oxygen saturation is drifting down to 90.` | (다)+(나) | **B 중** |
| 11 서맥·저혈압 관찰 | PACU RN · `수치를 명확히 전한다` | **학습자의 보고** 11.0(48, 저혈압)을 먼저 | `His heart rate is down to 48 and pressure is low.` | (다)+(나) | **B 중** (11.2는 K5) |
| 12 Aldrete 점수 평가 | PACU RN 40대 · `항목을 짚어 확인한다` | **학습자의 제안** 12.0·12.1을 모두 먼저 | `Let's calculate her Aldrete score together.` | (다)+(나) | **A 강** |
| 13 각성 흥분 관찰 | 환자 24세 남 · `소리치며 몸부림친다` | 환자가 빠져나가려고 소리친다 | `You're safe — your surgery is over.` | ✓ | **✓** |
| 14 각성 지연 회복 | PACU RN · `상태를 차분히 전한다` | **학습자의 보고** 14.0을 거의 그대로, 14.2(계속 지켜보기)도 먼저 | `Her emergence is slower than we'd expect.` | (다)+(나) | **B 강** |
| 15 무호흡 발생 | PACU RN · `다급히 지시한다` | **학습자의 보고·지시** 15.0·15.1을 모두 먼저. 상대가 이미 백을 짜는데 학습자가 「시작할게요」라고 한다 | `No respiratory effort — I'm starting bag-mask ventilation.` | (다)+(나) | **B 강** |
| 16 후두경련 재발 | PACU RN · `급박하게 외친다` | **학습자의 보고·지시** 16.0·16.1을 모두 먼저 | `She's in laryngospasm — apply positive pressure now.` | (다)+(나) | **B 강** |
| 17 재삽관 필요 판단 | **마취과 의사** · `판단을 명확히 전한다` | 상대가 17.0을 먼저 말하고 재삽관을 정한다 | `She can't protect her airway and is desaturating.` | (다)+**(가)** — 17.2 `Call anesthesia …`를 마취과 의사에게 한다 | **A 강** |
| 18 마약 과다 호흡정지 | PACU RN · `다급히 명령한다` | **학습자의 보고·지시** 18.0·18.1을 모두 먼저 | `Respiratory arrest from opioids — bag him now.` | (다)+(나) | **A 강** (18.0은 K23, 18.1은 K6) |
| 19 각성 지연 원인 위기 | PACU RN 40대 · `상황을 빠르게 정리한다` | **학습자의 보고** 19.0을 먼저 | `He's unresponsive well past expected emergence.` | (다)+(나) | **B 중** |
| 20 순환 허탈 발생 | PACU RN `위기 지휘형` · `긴박하게 지시한다` | **학습자의 보고·지시** 20.0·20.1을 모두 먼저 | `His pressure has crashed — he's collapsing.` | (다)+(나) | **A 강** (20.1은 K7) |

**합계: ✓ 6(환자 0·2·4·5·8·13) · B 10(1·3·6·7·10·11·14·15·16·19) · A 5(9·12·17·18·20). C가 seed보다 앞서는 상황은 없다**(문장을 따로 바꾸는 곳은 §9-2). keyPhrase가 상대에게 맞지 않는 곳((가))은 17.2 하나다.

**모두에 적용한 것**
- name·gender·ageRange는 그대로 둔다. mood는 6·9만 `neutral`로 바꾼다(약).
- sub는 새 값을 들이지 않는다. A는 정본 `or.yaml`에 이미 4번 있는 `신규 회복실간호사`를 쓰고(묶음 12), 17은 이 주제에 있는 `PACU RN / Male`을 쓴다.
- 새 tagline에는 수치·진단·새 임상 사실이 없다. 상대는 자기가 한 일을 말하거나 묻는다.
- 스크립트로 새 tagline 15개를 학습자 문장 105개(와 바꾸기 대안)에 대 봤다. 같은 상황에서 가장 닮은 값은 0.39이고(옛 tagline은 0.31~0.65), 세 단어가 겹치는 것은 18의 `a few minutes ago` ↔ 10.3 하나로 다른 상황이다.

#### 상황 0~4

- **0 ✓ · 2 ✓ · 4 ✓** — 환자의 호소나 질문이고 학습자가 답하거나 더 묻는다. persona도 환자를 묘사한다.
- **1 → B(강)**
  - tagline: `Let's confirm his airway's patent — I want to hear clear breath sounds before we relax.` → **`He just got here from the OR — I'm hooking up his monitor.`**
  - speakingStyle: `관찰을 공유한다` → `하는 일을 알리고 손을 맞춘다`
  - 이유: 상대가 모니터를 붙이는 동안 학습자가 기도부터 보자고 한다. 1.1의 호흡음 보고도 학습자에게 남는다.
  - 버린 선택지: A(신규) — `Let's …` 세 문장은 동료와 함께 하자는 말이라 상대를 신규로 낮출 이유가 없다. C — 문장에 문제가 없다.
  - 단점: 상대가 기도를 보지 않고 모니터를 먼저 붙이는 사람으로 보일 수 있다.
- **3 → B(중)**
  - tagline: `Let's keep a close eye on her vitals every five minutes while she wakes up.` → **`She's settled in — how often do you want vitals on her?`**
  - speakingStyle: `수치를 확인하며 말한다` → `할 일을 묻고 맞춰 움직인다`(약)
  - 이유: 3.0이 질문의 답이 된다. 지금 말투를 두면 롤플레이에서 상대가 3.1의 수치를 먼저 말한다.
  - 버린 선택지: A — 간격을 묻는 것은 담당 간호사에게 동료가 하는 질문으로 충분하다.
  - 단점: 간격은 대개 기관 기준이라(F10) 동료끼리 정하는 것처럼 들린다.

#### 상황 5~9

- **5 ✓ · 8 ✓** — 환자의 질문·호소다. 5의 tagline이 요일을 묻기 때문에 5.1 `Thursday afternoon`이 자연스럽다.
- **6 → B(강)**
  - tagline: `His respiratory rate's down to eight and shallow — I think the opioids are depressing his breathing.` → **`That last dose of pain medicine really helped — how's he looking now?`**
  - personality: `위험 감지에 민감` → `협조적이고 차분함` · speakingStyle: `관찰을 즉시 공유한다` → `한 일을 알리고 상태를 묻는다` · mood: `worried` → `neutral`(약)
  - 이유: 호흡수는 간호사가 알려도 되는 관찰이라 tagline에서 뺀다(선 4). 상대는 진통제를 줬다는 사실만 말하고, 원인은 단정하지 않는다. 조용해진 환자를 「나아졌다」로 읽는 동료에게 학습자가 호흡수를 알리는 장면이 된다.
  - 버린 선택지: A — 6.0~6.2는 보고·제안·내가 할 일이라 상대가 동료여도 맞다.
  - 단점: 학습자가 「마약 때문일 수 있다」고 말할 자리가 keyPhrase에 없다(6.2의 날록손이 암시할 뿐이다).
- **7 → B(강)**
  - tagline: `Her grip's weak and she can't lift her head — I'm worried about residual neuromuscular blockade.` → **`I'm about to chart on her — did you get to check her strength?`**
  - speakingStyle: `소견을 명확히 말한다` → `확인한 결과를 묻고 받아 적는다`
  - 이유: 7.0이 답이 되고, 7.1의 걱정과 7.2의 보고가 학습자에게 남는다.
  - 버린 선택지: A — 7.2 `Let's notify …`는 동료에게 맞는 말이다.
  - 단점: 상대가 「근력」이라고 짚어 주어, 무엇을 볼지 학습자가 스스로 떠올리는 부담이 준다.
- **9 → A(강)**
  - sub: `PACU RN / Male` → `신규 회복실간호사` · personality: `신속 판단형` → `성실하지만 경험이 적음` · speakingStyle: `관찰을 즉시 알린다` → `본 대로 말하고 괜찮은지 묻는다` · mood: `worried` → `neutral`(약)
  - tagline: `I'm hearing snoring respirations — his airway's starting to obstruct, let's reposition now.` → **`He's finally sleeping soundly — should I just let him rest?`**
  - 이유: 코골이를 깊은 잠으로 읽는 것은 경험이 적은 사람의 실수다. 9.0이 바로잡고, 9.2 `Get an oral airway ready …`가 자연스러운 지시가 된다.
  - 버린 선택지: B — 경험 있는 동료가 코골이를 잠으로 읽는다고 하면 어색하고, 9.2의 명령도 세게 들린다.
  - 단점: 롤플레이에서 상대가 처치를 능숙하게 돕지 못하는 사람으로 나와, 9.1을 함께 하자는 말이 가르치는 말로 바뀐다.

#### 상황 10~14

- **10 → B(중)**
  - tagline: `Her sat's drifting down to 90 and she looks a little dusky — let's act before it drops further.` → **`I've got a minute — do you need a hand with her?`**
  - personality: `수치 변화에 민감` → `손이 빠르고 협조적` · speakingStyle: `상태를 짚어 보고한다` → `필요한 것을 묻고 손을 보탠다`
  - 이유: 산소포화도는 학습자의 관찰이라 뺀다(선 4). 손이 비는 동료라서 10.2의 지시(`Encourage …, watch …`)를 받을 사람이 생긴다.
  - 버린 선택지: A — 도우러 온 동료면 10.2가 이미 자연스럽다.
  - 단점: 상대의 첫마디에 급한 느낌이 없어 긴급 장면의 긴장이 학습자의 첫 문장에서야 시작된다.
- **11 → B(중)**
  - tagline: `His heart rate's dropped to 48 and pressure's soft — let's watch his hemodynamics closely.` → **`You keep looking at his monitor — is something going on?`**
  - speakingStyle: `수치를 명확히 전한다` → `무슨 일인지 묻고 함께 확인한다`
  - 이유: 수치 보고가 학습자에게 남고, 11.1 `Let's recheck …`가 함께 하자는 말이 된다.
  - 버린 선택지: A — 가르치는 말이 없다. 상대를 마취과로 바꾸기 — 11.2가 마취과를 3인칭으로 부른다.
  - 단점: 없다시피 하다. 상대가 모니터를 직접 보지 않고 묻는 것이 조금 수동적이다.
- **12 → A(강)**
  - sub: `PACU RN / Female` → `신규 회복실간호사` · personality: `체계적이고 기준에 충실` → `환자를 빨리 보내고 싶어 함` · speakingStyle: `항목을 짚어 확인한다` → `다음 단계로 가도 되는지 묻는다`
  - tagline: `Let's score her Aldrete — I want to make sure she meets criteria before we discharge her.` → **`She says she feels great — can I send her up to the floor now?`**
  - 이유: 12.1 `She needs to meet discharge criteria first.`는 기준을 가르치는 말이다. 상대가 서둘러 보내려 해야 이 말이 필요해진다. 12.0의 `together`도 함께 해 보자는 말로 산다.
  - 버린 선택지: B — 기준을 아는 동료에게 12.1을 하면 훈계로 들린다.
  - 단점: 상대가 40대라 「신규」가 낯설 수 있다(다른 부서에서 옮겨 온 사람으로 읽으면 된다). ageRange는 바꾸지 않는다.
- **13 ✓** — 흥분한 환자의 말이다. 다만 다섯 문장 어디에도 저산소·통증·방광을 살피는 말이 없다(F12). seed가 아니라 비keyPhrase 13.3·13.4에서 채운다(2단계).
- **14 → B(강)**
  - tagline: `She's still not fully waking up — her emergence is slower than expected, let's keep monitoring.` → **`I'm back from my break — is she awake yet?`**
  - speakingStyle: `상태를 차분히 전한다` → `그동안의 상태를 차분히 묻는다`
  - 이유: 14.0이 질문의 답이 된다.
  - 버린 선택지: A — 14.1·14.2는 동료에게 하는 제안과 내가 할 일이다.
  - 단점: 19와 비슷하게 「자리를 비웠다 온 동료」다. 14는 쉬고 온 사람, 19는 근무를 막 시작한 사람으로 갈랐다.

#### 상황 15~20

- **15 → B(강)**
  - tagline: `She's stopped breathing — no respiratory effort, I'm bagging her now, call anesthesia!` → **`I heard her alarm — what do you need?`**
  - speakingStyle: `다급히 지시한다` → `달려와 무엇을 할지 짧게 묻는다`
  - 이유: 학습자가 처음 발견해 백을 짜고, 달려온 동료에게 15.1을 시킨다. 한 사람이 환기하고 한 사람이 부르는 실제 역할 나눔과 맞다(F3·F15).
  - 버린 선택지: A — 달려온 동료에게 하는 짧은 지시는 경력과 상관없이 맞다. C — 15.0·15.1은 위기에 누구나 하는 말이다.
  - 단점: 상대가 알람을 듣고 올 때까지 학습자가 혼자 있었던 장면이 된다.
- **16 → B(강)**
  - tagline: `She's laryngospasming again — I can't move air, let's do positive pressure and call for help!` → **`I've got the bag and mask on her, but something's wrong — what is it?`**
  - speakingStyle: `급박하게 외친다` → `급박하게 묻고 시키는 대로 움직인다`
  - 이유: 상대가 마스크를 들고 있어야 16.0(양압)과 16.2(턱 밀어 올리기)를 받을 수 있다. 진단 이름은 학습자의 keyPhrase라 tagline에서 뺀다(선 4 끝 문장).
  - 버린 선택지: A — 신규에게 기도 처치를 맡기고 학습자는 말만 하는 꼴이 된다.
  - 단점: 마스크를 든 사람이 16.1(마취과 부르기·투약 준비)까지 할 수는 없다. 세 문장 가운데 하나는 옆 사람에게 외치는 말로 읽어야 한다.
- **17 → A(강, 17.2와 함께 정함)**
  - sub: `Anesthesiologist / Male` → `PACU RN / Male` · personality: `결단력 있고 신중` → `침착하고 손이 빠름` · speakingStyle: `판단을 명확히 전한다` → `상황을 묻고 맡은 일을 바로 한다`
  - tagline: `She's not protecting her airway and her sats keep falling — I think we need to reintubate.` → **`I saw you wave me over — what's happening with her?`**
  - 제목: `재삽관 필요 판단` → `재삽관 대비`(약, `kind: title` 항목 필요) · brief: `회복 중 재삽관 필요성을 판단하고 팀에 연계하세요.` → `재삽관이 필요할 수 있는 환자를 알아채고, 마취과를 부르며 준비하세요.` · goals: `재삽관 필요성을 판단한다` → `재삽관이 필요할 수 있는 징후를 알린다`, `기도를 확보하며 팀에 연계한다` → `마취과를 부르고 기도 기구를 준비한다` · skills: `재삽관 판단` → `재삽관 징후 인지`
  - 이유: 마취과 의사 앞에서 「마취과를 부르라」고 할 수는 없다. 상대를 동료로 바꾸면 세 문장이 모두 그대로 산다. 재삽관 결정은 마취과 몫이라, 제목·brief·goals·skills는 상대를 누구로 하든 고친다.
  - 버린 선택지 **「17 대안(B+C)」**: 마취과 의사를 두고 tagline을 `I came as soon as you called — how's she doing?`으로, 17.1을 `Should we prepare for reintubation?`(chunks `["Should we", "prepare", "for reintubation", "?"]`)으로, 17.2를 `I'm getting the intubation kit ready and calling for help.`로 바꾼다. keyPhrase 둘이 바뀌어 권하지 않는다.
  - 단점: **이 주제의 유일한 의사 상대가 사라져**, 마취과 의사에게 직접 보고하는 연습이 없어진다. 그것을 지키고 싶으면 「17 대안(B+C)」을 고른다.
- **18 → A(강)**
  - sub: `PACU RN / Female` → `신규 회복실간호사` · personality: `위기 대응 신속` → `경험이 적어 크게 놀람` · speakingStyle: `다급히 명령한다` → `다급하게 상황을 알리고 도움을 청한다`
  - tagline: `He's in respiratory arrest from the opioids — start bagging, give naloxone, call the code!` → **`I gave him his pain medicine a few minutes ago, and now he won't wake up!`**
  - goals 2: `naloxone 투여와 환기로 대응한다` → `환기를 먼저 지원하고 프로토콜에 따라 naloxone을 투여한다`(중, K6과 함께)
  - 이유: 상대는 자기가 한 일과 본 것만 말하고, 숨을 쉬지 않는다는 판단과 지시는 학습자가 한다. 진통제를 줬다는 말이 있어 18.0의 `opioids`에 근거가 생긴다(지금 en이든 대안이든).
  - 버린 선택지: B — 경험 있는 동료가 깨우지도 백을 짜지도 않고 알리기만 하는 것은 어색하다. A만으로 날록손 지시가 풀리지는 않으므로 18.1은 K6으로 따로 올린다.
  - 단점: 약을 준 사람이 신규라 탓하는 장면으로 흐를 수 있다. 학습자 문장에는 탓하는 말이 없다.
- **19 → B(중)**
  - tagline: `He should be awake by now but he's completely unresponsive — something's wrong, let's investigate fast.` → **`I just came on shift — how's he doing?`**
  - speakingStyle: `상황을 빠르게 정리한다` → `상황을 빠르게 묻고 바로 돕는다`
  - 이유: 19.0이 경과를 모르는 사람에게 하는 보고가 되고, 19.2를 맡길 사람이 생긴다.
  - 버린 선택지: A — 막 근무를 시작한 동료면 충분하다.
  - 단점: 첫마디가 평온해 위기 장면의 급박함이 19.0에서야 드러난다.
- **20 → A(강)**
  - sub: `PACU RN / Male` → `신규 회복실간호사` · personality: `위기 지휘형` → `경험이 적어 당황함` · speakingStyle: `긴박하게 지시한다` → `모니터를 보며 어떻게 할지 묻는다`
  - tagline: `His pressure just crashed and he's barely perfusing — we're heading into circulatory collapse, call the code!` → **`His monitor won't stop alarming — should I silence it?`**
  - 이유: 알람을 끄려는 신규에게 학습자가 환자를 보고 상황을 알린다. `위기 지휘형`은 학습자의 몫이다.
  - 버린 선택지: B(`위기 지휘형`을 둔 채 tagline만) — 롤플레이에서 상대가 계속 지휘해 학습자가 20.1을 할 자리가 없다.
  - 단점: 9·12·18·20 네 상황이 신규 간호사라 학습자가 늘 선배다. 15·16·17은 동료로 두어 위기 여섯이 모두 그렇게 되지는 않게 했다.

### 9-2. keyPhrase 문장 결정

63문장을 모두 판정했다. **바꾸기 8(강 2 · 중 3 · 약 3), 유지하되 단점을 적는 것 18, 고칠 것 없음 37**이다. K23은 번호를 둔 채 바꾸기 쪽에 적었다.

대안은 모두 V5·V8·V9와 words를 함수로 확인했다. 바꾸기 8개 가운데 단어 태그가 빠지는 것은 8.2(w-give)와 18.0(w-respiratory·w-arrest)이고, 모두 다른 문장에 남아 단어 카드는 지우지 않는다. 새 단어 카드도 생기지 않는다. 연쇄 영향에 적은 것 말고도, 바꾼 문장은 why·decoy·오답·빈칸을 새로 쓰고 그 문장을 예문으로 쓰는 단어 카드의 예문을 함께 고친다.

#### 바꾸기를 권하는 8문장

- **K1 · 2.2** · 지금 `Your breathing is doing just fine.`
  - 문제: [확인 전 안심] 「숨이 다 안 쉬어진다」고 막 호소한 환자에게, 아무것도 확인하지 않고 괜찮다고 단정한다. 마취 직후의 이런 호소는 잔류 근이완 같은 원인을 살펴야 할 신호일 수 있다(F4). goals 「호흡을 사정하고 안심시킨다」와도 어긋난다.
  - 대안 `Let me make sure your breathing is fine.` · chunks `["Let me make sure", "your breathing", "is fine", "."]` · words `[w-breathe, w-fine]`(그대로) · ko 「호흡이 괜찮은지 제가 확인해 볼게요.」
  - **권고: 바꾸기(강)**
  - 단점: 바로 안심시키는 말이 이 상황에서 사라진다(2.1의 차분한 안내가 대신한다).
  - 연쇄: w-fine 예문. order에서 2.2가 끝에 있으면 산소를 준 뒤 확인하는 순서로 읽히는지 본다. seed는 그대로 둔다.
- **K2 · 6.2** · 지금 `I'll have naloxone ready if it worsens.`
  - 문제: [대비를 조건으로] 호흡수 8에 얕은 호흡은 이미 날록손 PRN 오더의 조건에 닿거나 그 경계다(F1). `if`는 나빠진 다음에 준비한다는 말로 들린다. 지금 ko 「악화되면 대비해」도 두 뜻이 섞여 있다. 의사가 요청한 약은 아니지만, PRN 오더를 기본으로 두는 병원의 예가 있고(F1), 준비까지는 간호사가 할 수 있는 일로 본다.
  - 대안 `I'll have naloxone ready in case it worsens.` · chunks `["I'll have naloxone", "ready", "in case it worsens", "."]` · words `[w-naloxone, w-ready, w-worsen]`(그대로) · ko 「악화될 수 있으니 날록손을 준비해 둘게요.」
  - **권고: 바꾸기(중)**
  - 단점: 이 상황의 keyPhrase 셋에 **마취과에 알린다는 말이 여전히 없다.** 비keyPhrase 6.4를 「지금 부른다」로 고쳐 채운다(2단계). 문장 안에서 채우려면 `I'll call anesthesia and have naloxone ready in case it worsens.`(chunks `["I'll call anesthesia", "and have naloxone", "ready", "in case it worsens", "."]`)도 되지만, 11낱말로 길고 7.2·11.2와 겹친다.
  - 연쇄: seed 6과 따로 받아도 이어진다.
- **K3 · 8.2** · 지금 `I can give you medication to help it settle.`
  - 문제: [범위, 약함] 떨림 약은 오더가 있어야 하고, 확인한 오더세트에서도 기본이 아니라 선택 항목이다. 가온과 체온 확인이 먼저다(F11). 오더를 모른 채 환자에게 약을 약속한다.
  - 대안 `I can ask the doctor about medication to help it settle.` · chunks `["I can ask", "the doctor", "about medication", "to help it settle", "."]` · words `[w-medication, w-help, w-settle]`(w-give 빠짐) · ko 「가라앉게 도와줄 약이 있는지 의사 선생님께 여쭤볼게요.」
  - **권고: 바꾸기(약, 유지해도 됨)**
  - 단점: PRN 오더가 이미 있는 병원에서는 지금 문장이 더 맞고 빠르다. 근거가 한 병원의 오더세트다.
  - 유지할 때 고칠 것: why에 「오더가 있을 때」를 적고, order에서 8.4(체온 확인)를 8.2 앞에 둔다. chunks는 §9-3.
- **K4 · 9.2** · 지금 `Get an oral airway ready if needed.`
  - 문제: [대비를 조건으로] `ready if needed`는 필요해진 다음에 준비하라는 말로 들린다. 묶음 14 결과 검토에서 regional 17.2를 `in case`로 바꾼 기준과 같다(`wip/icu-or-rest/README.md` 「묶음 15에 넘기는 기준」).
  - 대안 `Get an oral airway ready in case he needs it.` · chunks `["Get", "an oral airway", "ready", "in case he needs it", "."]` · words `[w-oral, w-airway, w-ready, w-need]`(그대로) · ko 「필요할 수 있으니 구강 기도기를 준비해 주세요.」
  - **권고: 바꾸기(중)**
  - 단점: 깨어나며 구역반사가 돌아오는 환자에게는 구강 기도기가 금기다(F6). 문장은 준비만 말하므로 틀리지는 않지만, 이 조건을 why에 꼭 적어야 한다.
  - 연쇄: seed 9(신규)와 따로 받아도 이어진다.
- **K5 · 11.2** · 지금 `I'll notify anesthesia if it doesn't improve.`
  - 문제: [보고를 조건으로] 심박수 48에 혈압까지 낮은데 나아지는지 보고 알린다고 한다. Stanford 카드는 50 미만에 관류가 부족하면 팀에 알리고 코드를 부르는 것을 첫 줄에 둔다(F8). 간호사의 보고 수치를 정한 기준은 찾지 못해, 사실 오류가 아니라 「보고를 미루지 않는다」는 기준 위반으로 본다.
  - 대안 `I'll notify anesthesia now in case it doesn't improve.` · chunks `["I'll notify anesthesia", "now", "in case", "it doesn't improve", "."]` · words `[w-notify, w-anesthesia, w-improve]`(그대로) · ko 「나아지지 않을 수 있으니 지금 마취팀에 알릴게요.」
  - **권고: 바꾸기(강)**
  - 단점: 원래 혈압이 낮고 증상이 없는 환자에게는 이르게 들릴 수 있다.
  - 연쇄: 묶음 14의 induction 19.2와 같은 꼴이다. order에서 11.1(원인 찾기)보다 앞에 와도 된다.
- **K6 · 18.1** · 지금 `Give naloxone and call the code team.`
  - 문제 둘: [범위] 날록손은 오더나 프로토콜에 따라 주는 약인데(F1·F2) 문장만 보면 간호사가 투여를 정한다. 상대를 신규로 바꿔도 풀리지 않는다. [순서] 날록손 때문에 응급 호출을 늦추지 않는데(F3) 약을 먼저 말한다.
  - 대안 `Call the code team and give naloxone per protocol.` · chunks `["Call", "the code team", "and give naloxone", "per protocol", "."]` · words `[w-give, w-naloxone, w-call, w-code, w-team]`(그대로) · ko 「코드팀을 부르고, 프로토콜에 따라 날록손을 주세요.」
  - **권고: 바꾸기(중)**
  - 단점: 위기의 외침으로는 길다. ICU 정본은 같은 꼴 `He's barely breathing — bag him and give naloxone now.`를 그대로 두고 why와 order에만 프로토콜을 적었으므로, 부서끼리 처리가 달라진다.
  - 유지할 때 고칠 것: why와 order에 「프로토콜에 따라」를 넣는다(ICU 방식). goals 2는 어느 쪽이든 고친다(§9-1 상황 18).
- **K23 · 18.0** · 지금 `Respiratory arrest from opioids — bag him now.`
  - 문제: [원인 단정] 본 것(숨이 멈춤)을 말하기 전에 원인을 정한다. 묶음 14의 검토 A는 같은 꼴인 regional 15.0을 「유지(seed로 보완)」로 권했지만, 오너가 결과 검토에서 본 것을 먼저 말하고 걱정을 뒤에 두게 바꿨다(`wip/icu-or-rest/README.md` 「묶음 15에 넘기는 기준」). 그 결정을 따른다.
  - 대안 `He's stopped breathing after the opioids — bag him now.` · chunks `["He's stopped breathing", "after the opioids", "— bag him", "now", "."]` · words `[w-breathe, w-opioid, w-bag]`(w-respiratory·w-arrest 빠지고 w-breathe 더함) · ko 「마약성 진통제를 맞은 뒤 숨이 멈췄어요 — 지금 백을 짜 주세요.」
  - **권고: 바꾸기(약)**
  - 단점: `respiratory arrest`라는 용어를 keyPhrase에서 배우지 못한다(비keyPhrase 18.3에 남는다). 원인을 짧게 부르는 지금 문장이 날록손을 더 빨리 떠올리게 하는 면도 있다.
  - 유지할 때 고칠 것: seed 18을 꼭 함께 받는다. 새 tagline이 진통제를 줬다고 알려 `from opioids`에 근거가 생긴다. why에 「본 것을 먼저 말해도 된다」를 적는다.
  - 연쇄: 단어 카드는 지우지 않는다(w-respiratory는 6.0·15.0, w-arrest는 18.3에 남음).
- **K7 · 20.1** · 지금 `Start fluids, call the code, and get help now.`
  - 문제: [순서] Stanford 저혈압 카드와 UToledo 지침은 부르기를 먼저 둔다(F8·F15). [범위, 확인 못 함] 간호사가 오더 없이 수액을 먼저 열어도 되는지는 확인하지 못했다.
  - 대안 `Call the code, get help, and start fluids now.` · chunks `["Call the code", ", get help", ", and start fluids", "now", "."]` · words `[w-fluid, w-call, w-code, w-help]`(그대로) · ko 「코드를 부르고, 도움을 요청하고, 지금 수액을 시작하세요.」
  - **권고: 바꾸기(약, 유지해도 됨)**
  - 단점: 순서만 바뀌고 수액을 누가 정하는지는 그대로 남는다. 실제로는 여러 사람이 동시에 하는 일이라 순서의 뜻이 작다.
  - 유지할 때 고칠 것: why에 「부르는 일과 동시에, 수액은 오더나 프로토콜대로」를 적는다. 바꿔도 이 말은 넣는다.

#### 유지하되 단점을 적는 18문장

| K | 문장 | 지금 en | 알려진 단점 | 고를 수 있는 대안 en(chunks) | 권고 | 유지할 때 고칠 것 |
|---|---|---|---|---|---|---|
| K8 | 0.0 | You're in the recovery room and your surgery went well. | 수술 결과를 간호사가 좋다고 말한다. 결과 설명은 집도의 몫으로 보지만, 이 표현을 막는 규정은 찾지 못했다(F16). 합병증이 있던 환자에게도 버릇처럼 쓸 수 있다 | `You're in the recovery room and your surgery is all done.` (`You're in / the recovery room / and your surgery / is all done`) | 유지(약) — ER·ICU 정본도 같은 표현을 쓰고, 인계로 경과를 안다 | why에 「인계에서 문제가 없었을 때」 |
| K9 | 5.0 | Your surgery is all done and it went well. | K8과 같다. 0.0과 내용도 겹친다 | `Your surgery is all done, and you're waking up now.` (`Your surgery / is all done / , and you're waking up / now`) | 유지(약) | K8과 같음. K8·K9는 같은 쪽으로 정한다 |
| K10 | 3.0 | Let's check her vitals every five minutes. | 5분 간격은 처음 15분의 기준이고 그 뒤에는 넓어진다(F10). 카드만 보면 늘 5분으로 읽힌다 | `Let's check her vitals every five minutes for now.` (`Let's check / her vitals / every five minutes / for now`) | 유지(약) | why에 「막 도착한 초기에는, 기관 기준대로」 |
| K11 | 4.1 | I can give you something for the nausea right now. | 오더와 이미 준 약을 확인하기 전에 약속한다 | 없음 | 유지(약) — 구토 약은 기본 PRN 오더로 두는 예를 확인했다(F11) | why에 「PRN 오더 안에서」 |
| K12 | 5.1 | You're in the recovery room — it's Thursday afternoon. | 요일이 고정돼 롤플레이의 실제 날짜와 다르다 | 없음 | 유지 — tagline 5가 요일을 묻는다 | why에 「그날의 요일로 바꿔 말한다」 |
| K13 | 5.2 | It's normal to feel foggy as the anesthesia wears off. | 74세 환자의 혼란을 확인 없이 정상이라고 한다. 저산소 같은 원인을 놓칠 수 있다(F12·F13) | `Many people feel foggy as the anesthesia wears off.` (`Many people / feel foggy / as the anesthesia / wears off`) | 유지(약) — `foggy`는 혼란보다 가벼운 말이다 | 더 센 비keyPhrase 5.3을 2단계에서 고침 |
| K14 | 7.1 | This may be residual neuromuscular blockade. | 간호사가 진단 이름을 말한다. 악력과 머리 들기로는 확정할 수 없다(F4) | 없음 | 유지 — `may be`로 가능성만 말하고 7.2에서 바로 알린다 | why에 「확인은 마취과가 근이완 감시로」 |
| K15 | 10.2 | Encourage deep breaths and watch the trend. | 90까지 떨어졌는데 마취과에 알리는 말이 keyPhrase에 없다. 「지켜보라」로 끝난다 | 없음 | 유지(약) — 하는 일은 맞다 | 비keyPhrase 10.4를 마취과에 알리는 말로(2단계) |
| K16 | 12.2 | Let's document her activity, breathing, and circulation. | 다섯 항목 가운데 셋만 든다(F9). 틀린 말은 아니지만 셋이 전부로 외워질 수 있다 | `Let's document all five items, starting with her activity.` (`Let's document / all five items / , starting with / her activity`) — w-breathe·w-circulation 태그가 빠지고 w-circulation은 카드를 지워야 한다 | 유지(약) | why와 order에 의식·산소포화도를 더해 다섯을 채움 |
| K17 | 14.1 | Let's check for residual anesthetic or other causes. | 잔류 마취제의 판정과 역전은 마취과 몫이다(F13). 알리는 말도 없다 | `Let's ask anesthesia about residual anesthetic or other causes.` (`Let's ask / anesthesia / about residual anesthetic / or other causes`) | 유지(약) — 원인을 단정하지 않는다 | why에 「기록을 보고 마취과에 묻는다」. 14.4를 「지금 알린다」로(2단계) |
| K18 | 15.2 | Let's check for a reversible cause. | 환기와 호출보다 앞서면 틀린 순서가 된다. 문장에는 때가 없다 | `While we bag her, let's check for a reversible cause.` (`While we bag her / , let's / check for / a reversible cause`) | 유지 | order에서 15.0·15.1 뒤에 둠 |
| K19 | 16.0 | She's in laryngospasm — apply positive pressure now. | 진단을 먼저 단정하고, 본 것은 말하지 않는다. 과격한 양압은 피해야 한다(F14) | `I think she's in laryngospasm — apply positive pressure now.` (`I think / she's in laryngospasm / — apply positive pressure / now`) | 유지 — K23과 달리 새 tagline 16이 「뭐냐」고 물어 이름을 대는 것이 답이고, 「재발」 장면이라 몇 초를 다툰다 | why에 「꼭 맞는 마스크로 100% 산소, 세게 짜지 않는다」 |
| K20 | 16.1 | Call anesthesia and prep for medication. | 무슨 약인지, 누가 정하는지 없다 | 없음 | 유지(약) — 준비까지만 말한다 | why에 「약과 용량은 마취과가 정한다」 |
| K21 | 17.1 | Let's prepare for reintubation. | 재삽관 결정은 마취과 몫인데 정해진 일처럼 들린다 | `Let's prepare in case she needs reintubation.` (`Let's prepare / in case / she needs reintubation`) | 유지(약), **seed 17을 A로 받을 때** — 기구 준비는 간호사 몫이다 | why에 「결정은 마취과」 |
| K22 | 17.2 | Call anesthesia and get the intubation kit ready. | 지금 상대가 마취과 의사라 그 앞에서 3인칭으로 부른다 | `I'm getting the intubation kit ready and calling for help.` (`I'm getting / the intubation kit / ready / and calling for help`) | 유지, **seed 17을 A로 받을 때만** | seed 17을 받지 않으면 반드시 대안으로 바꾼다 |
| K24 | 18.2 | Keep ventilating until he responds. | `responds`가 눈을 뜨는 것인지 스스로 숨 쉬는 것인지 모호하다. 멈출 기준은 충분한 자발 호흡이다 | 없음(w-respond가 이 문장에만 있어 카드가 사라진다) | 유지(약) | why에 「스스로 충분히 숨 쉴 때까지」 |
| K25 | 19.1 | Let's check glucose, oxygen, and residual drugs. | 산소와 환기가 혈당보다 먼저다(F13). 잔류 약물은 간호사가 확인할 수 있는 것이 아니다 | `Let's check oxygen, glucose, and residual drugs.` (`Let's check / oxygen / , glucose / , and residual drugs`) | 유지(약) — 함께 보는 목록이고 산소포화도는 이미 감시 중이다 | why에 「잔류 약물은 기록을 보고 마취과에 묻는다」. order에서 19.2가 늦어지지 않게 |
| K26 | 20.0 | His pressure has crashed — he's collapsing. | 뒷부분이 진단에 가깝다. 누운 환자에게 `collapsing`은 쓰러진다는 뜻으로도 들린다 | `His pressure has crashed — I'm worried he's collapsing.` (`His pressure / has crashed / — I'm worried / he's collapsing`) | 유지 — K23과 달리 본 것(혈압)을 이미 먼저 말한다 | ko는 §5-2 |

선택 대안을 고를 때의 단어 태그 변화: 0.0(w-go → w-done), 5.0(w-go → w-wake), 5.2(w-normal 빠짐), 12.2(w-breathe·w-circulation 빠짐), 14.1(w-check → w-anesthesia), 15.2(w-bag 더함), 17.1의 `in case` 꼴(w-need 더함), 17.2(w-anesthesia → w-help), 6.2의 긴 꼴(w-anesthesia·w-call 더함). 나머지는 그대로다. **지워야 하는 단어 카드는 둘뿐이다:** 12.2를 바꾸면 w-circulation, **K8과 K9를 둘 다 바꾸면 w-go**(0.0과 5.0에만 있음).

#### 고칠 것 없음 37문장

0.1·0.2 · 1.0·1.1·1.2 · 2.0·2.1 · 3.1·3.2 · 4.0·4.2 · 6.0·6.1 · 7.0·7.2 · 8.0·8.1 · 9.0·9.1 · 10.0·10.1 · 11.0·11.1 · 12.0·12.1 · 13.0·13.1·13.2 · 14.0·14.2 · 15.0·15.1 · 16.2 · 17.0 · 19.0·19.2 · 20.2

- 9.0은 들은 것(코골이)을 먼저 말하고 막힘을 말해 기준에 맞는다. 코골이는 부분 폐쇄의 소리다.
- 12.1은 기준만 말하고 퇴실을 정하지 않는다. 의사가 없을 때 간호사가 기준 충족을 판정할 수도 있다(F9).
- 13.0~13.2는 말 자체는 맞다. 원인을 살피는 말이 빠진 것은 상황 전체의 문제라 비keyPhrase에서 채운다.
- 15.0·15.1은 위기에서 오더 없이 하는 일이다(F3·F15).

### 9-3. keyPhrase chunks 구 경계

지금 chunks 63개는 V5·V8·V9를 모두 통과한다. 아래는 함수가 잡지 못하는 「구 중간 자르기」다. **다시 자르기를 권하는 것은 12문장**이고, 2문장(8.2·11.2)은 en을 유지할 때만 쓴다. en을 바꾸는 8문장은 §9-2의 새 chunks를 쓴다.

| 문장 | 지금 chunks | 끊긴 곳 | 대안 chunks |
|---|---|---|---|
| 1.2 | `Let's reposition / his head / to keep it / open` | `keep it open` | `["Let's reposition", "his head", "to keep it open", "."]` |
| 2.1 | `Take slow / , deep breaths / for me` | `slow, deep breaths` | `["Take", "slow, deep breaths", "for me", "."]` |
| 4.2 | `Let me / know if it / gets worse / and I'll help` | `Let me know`, `if it gets worse` | `["Let me know", "if it gets worse", "and", "I'll help", "."]` |
| 5.0 | `Your surgery / is all done / and it / went well` | 주어와 동사 `it went` | `["Your surgery", "is all done", "and", "it went well", "."]` |
| 5.1 | `You're in / the recovery room / — it's Thursday / afternoon` | `Thursday afternoon` | `["You're in", "the recovery room", "— it's Thursday afternoon", "."]` |
| 7.1 | `This may be / residual neuromuscular / blockade` | 명사구 | `["This", "may be", "residual neuromuscular blockade", "."]` |
| 8.1 | `The shivering / is common / as you / wake up` | 주어와 동사 `you wake up` | `["The shivering", "is common", "as you wake up", "."]` |
| 9.0 | `I hear snoring / — his airway / is partially / obstructed` | `partially obstructed` | `["I hear snoring", "— his airway", "is partially obstructed", "."]` |
| 14.2 | `I'll keep stimulating / her / and watching closely` | 동사와 목적어 | `["I'll keep", "stimulating her", "and watching closely", "."]` |
| 15.2 | `Let's check / for a reversible / cause` | 명사구 `a reversible cause` | `["Let's", "check for", "a reversible cause", "."]` |
| 16.0 | `She's in laryngospasm / — apply positive / pressure now` | `positive pressure` | `["She's in laryngospasm", "— apply", "positive pressure", "now", "."]` |
| 16.2 | `Perform a jaw / thrust / and get / the airway open` | `a jaw thrust` | `["Perform", "a jaw thrust", "and get", "the airway open", "."]` |
| 8.2(유지할 때) | `I can give you / medication / to help it / settle` | `help it settle` | `["I can", "give you", "medication", "to help it settle", "."]` |
| 11.2(유지할 때) | `I'll notify anesthesia / if it doesn't / improve` | `doesn't improve` | `["I'll notify anesthesia", "if", "it doesn't improve", "."]` |

- 4.2와 5.0은 낱말이 9개 이상이라 네 조각이 필요해서(V8) `and`를 홀로 떼었다.
- 다음은 조금 아쉽지만 조각 수를 맞추려면 더 낫게 자를 수 없어 그대로 둔다: 2.0 `to help you / breathe easier`, 5.2 `as the anesthesia / wears off`, 13.1 `, let me / help you settle`, 18.2 `Keep / ventilating / until he responds`.
- chunks를 바꾼 문장은 decoy가 새 조각과 겹치거나 꼴이 튀지 않는지 2단계에서 본다.

### 9-4. 함께 정해야 하는 짝

| 짝 | 함께 받으면 | 한쪽만 받으면 |
|---|---|---|
| **seed 17(A) ↔ K21·K22(17.1·17.2 유지)** | 세 문장이 그대로 산다 | **seed 17을 받지 않으면 17.2가 마취과 의사에게 「마취과를 부르라」고 하는 말로 남는다.** 그때는 17.1·17.2를 「17 대안(B+C)」으로, tagline은 `I came as soon as you called — how's she doing?`으로 바꾼다. brief·goals·skills는 어느 쪽이든 고친다 |
| **seed 18(A) ↔ K23(18.0)** | 상대가 진통제를 줬다고 말하고, 학습자가 숨이 멈춘 것을 알린다 | seed만 받아도, K23만 받아도 대화는 이어진다. **둘 다 받지 않으면** 근거 없는 원인 단정과 tagline 되풀이가 함께 남는다 |
| **K6(18.1) ↔ 상황 18 goals 2** | 「프로토콜에 따라」가 문장과 목표에 함께 들어간다 | K6을 받지 않아도 goals 2는 고친다. 따로 받아도 대화는 이어진다 |
| **K8 ↔ K9(0.0·5.0)** | 같은 표현을 같은 쪽으로 정한다 | 한쪽만 바꾸면 같은 주제에서 기준이 갈린다 |
| K3(8.2) ↔ K11(4.1) | 기본 PRN 오더인지로 갈라, 8.2만 바꾸기를 권한다 | 둘을 똑같이 다루려면 둘 다 유지가 낫다 |

나머지 seed 제안과 K1·K2·K4·K5·K7은 서로 독립이다. 한쪽만 받아도 대화가 이어지는지 하나씩 읽어 확인했다. 다만 seed를 받지 않는 상황은 X.0이 tagline을 되풀이하는 결함이 그대로 남는다.

### 9-5. 21상황 이어 읽기 (`tagline → X.0 → X.1 → X.2`)

권고를 모두 받은 값으로 읽었다. 「▸」는 상대의 첫마디다.

- **0** ▸ 어디냐고 묻는다 → 회복실이라고 답한다 → 눈을 떠 보라고 한다 → 곁에 있다고 한다. **이어진다.**
- **1** ▸ 막 도착해 모니터를 붙인다 → 기도부터 확인하자 → 호흡음이 깨끗하다 → 머리 자세를 바꿔 유지하자. **이어진다.**
- **2** ▸ 숨이 다 안 쉬어진다, 정상이냐 → 산소를 드린다 → 천천히 깊게 → 호흡이 괜찮은지 확인하겠다(K1). **이어진다.** 「정상이냐」에 섣불리 답하지 않는다. 지금 en이면 마지막에 확인 없이 괜찮다고 끝난다.
- **3** ▸ 활력을 얼마나 자주 볼까 → 5분마다 → 지금은 안정적이다 → 변하면 바로 알리겠다. **이어진다.**
- **4** ▸ 아프고 토할 것 같다 → 0에서 10 중 얼마나 → 오심 약을 드릴 수 있다 → 심해지면 말해 달라. **이어진다.** 토할 것 같다는 말에 약이 두 번째로 나오지만 자연스럽다.
- **5** ▸ 수술 끝났나, 무슨 요일이냐 → 다 끝났다 → 회복실이고 목요일 오후다 → 몽롱한 것은 흔하다. **이어진다.** 두 질문에 차례로 답한다.
- **6** ▸ 진통제가 잘 들었다, 지금은 어떠냐 → 호흡수가 여덟로 떨어진다 → 자극하고 깊게 숨쉬게 하자 → 날록손을 준비해 두겠다(K2). **이어진다.** 마취과를 부르는 말은 6.4에서 채워야 한다.
- **7** ▸ 기록하려는데 근력을 봤느냐 → 악력이 약하고 머리를 잘 못 든다 → 잔류 차단일 수 있다 → 마취과에 알리고 지켜보자. **이어진다.**
- **8** ▸ 얼 것 같고 떨림이 안 멈춘다 → 담요를 가져온다 → 깨면서 흔하다 → 약은 의사에게 물어보겠다(K3). **이어진다.** K3을 유지해도 이어진다.
- **9** ▸ 이제 푹 잔다, 쉬게 둘까 → 코골이다, 기도가 일부 막혔다 → 턱을 밀어 올리고 머리를 바로잡자 → 구강 기도기를 준비해 달라(K4). **이어진다.**
- **10** ▸ 시간이 난다, 도와줄까 → 산소포화도가 90까지 내려간다 → 산소를 늘리고 자극하자 → 깊은 호흡을 격려하고 추세를 봐 달라. **이어진다.**
- **11** ▸ 모니터를 자꾸 보는데 무슨 일이냐 → 48이고 혈압도 낮다 → 다시 재고 원인을 찾자 → 지금 마취과에 알리겠다(K5). **이어진다.**
- **12** ▸ 좋다고 하는데 병동에 올려도 되나 → 함께 점수를 내 보자 → 먼저 기준을 채워야 한다 → 활동·호흡·순환을 적자. **이어진다.** 12.1이 12.0보다 먼저 와도 된다.
- **13** ▸ 떼라, 나가겠다 → 안전하고 수술은 끝났다 → 곁에서 돕겠다 → 함께 천천히 숨 쉬자. **이어진다.**
- **14** ▸ 쉬고 왔다, 깼느냐 → 예상보다 느리다 → 잔류 마취제나 다른 원인을 보자 → 계속 자극하며 지켜보겠다. **이어진다.**
- **15** ▸ 알람을 들었다, 뭐가 필요하냐 → 호흡 노력이 없다, 백마스크를 시작한다 → 마취과를 부르고 기도 카트를 가져와라 → 되돌릴 원인을 보자. **이어진다.** 15.1이 「뭐가 필요하냐」에 바로 답한다.
- **16** ▸ 백마스크를 댔는데 이상하다, 뭐냐 → 후두경련이다, 양압을 걸어라 → 마취과를 부르고 투약을 준비해라 → 턱을 밀어 올려 기도를 열어라. **대체로 이어진다.** 16.1만 마스크를 든 사람이 할 수 없는 일이다. order에서 16.2를 16.1보다 앞에 두면 낫다.
- **17** ▸ 손짓하는 걸 봤다, 무슨 일이냐 → 기도를 지키지 못하고 산소포화도가 떨어진다 → 재삽관을 준비하자 → 마취과를 부르고 키트를 준비해 달라. **이어진다.** 지금 seed로는 마지막 말이 성립하지 않는다.
- **18** ▸ 진통제를 줬는데 안 깬다 → 진통제 뒤로 숨이 멈췄다, 백을 짜라(K23) → 코드팀을 부르고 프로토콜대로 날록손을 줘라(K6) → 반응할 때까지 환기해라. **이어진다.** 셋 다 한 사람에게 시키므로 코드팀이 오는 장면으로 읽어야 한다.
- **19** ▸ 막 출근했다, 어떠냐 → 깰 때가 한참 지났는데 반응이 없다 → 혈당·산소·잔류 약물을 보자 → 마취과를 부르고 상급자에게도 알려라. **이어진다.**
- **20** ▸ 알람이 안 멈춘다, 끌까 → 혈압이 급락했다 → 코드를 부르고 도움을 청하고 수액을 시작해라(K7) → 소생하며 원인을 찾자. **이어진다.**

**결과: 21상황 가운데 20이 이어지고, 16은 한 문장이 상대와 덜 맞는다.** 어느 상황에서도 학습자의 첫 문장이 tagline을 되풀이하지 않는다.

### 9-6. 2단계로 넘김

**1단계에서 하지 못한 대조(저작 파일을 읽지 않으므로)**
- 새 tagline과 order 첫 줄이 이어지는지, order 첫 줄이 tagline을 되풀이하지 않는지.
- 새 tagline 때문에 swap·slider·빈칸·distractorsKo의 오답이 맞는 말이 되는지.
- 뉘앙스 카드의 청자가 새 상대(9·12·18·20 신규, 17 동료)와 맞는지.

**비keyPhrase 문장에서 고칠 후보(결정 없이 가능)**
- 보고·호출을 미루는 말: **6.3**(여덟인데 잠시 두고 본다), **6.4**(여덟 아래면 부른다 — 이미 여덟), **9.4**(풀리지 않으면 도움 요청), **14.4**(곧 깨지 않으면 알린다), 10.4(다시 재고 곁에 있자 — 알리는 말로).
- 확인 전 안심·예측·약속: 5.3(혼란은 정상), 8.3(떨림은 지나갈 것), 13.3.
- 원인 확인이 빠진 곳: 13(저산소·통증·방광) — 13.4를 묻는 말로 바꾸는 것이 후보다.
- 되풀이나 역할: 2.4(이미 숨이 찬 환자에게 숨차면 말하라고 함), 7.3(상대가 동료인데 환자에게 하는 말), 15.3(15.0과 달리 상대에게 환기를 시킴), 18.4(날록손에 프로토콜 근거 없음), 20.4(수액이 호출보다 먼저).
- 같은 상황에서 keyPhrase와 거의 같은 말: 14.3(↔14.1), 16.3(↔16.0), 16.4(↔16.1), 17.3(↔17.0), 18.3(↔18.0), 19.4(↔19.2), 20.3(↔20.0) — order와 swap에서 겹치지 않는지 본다.
- 11.3(한 시간 동안 혈압이 낮았다)은 그동안 알리지 않았다는 말로도 들린다. 이미 알렸는지, 지금 알리는지 드러나게 고치는 것이 후보다.
- 12.3(점수가 기준을 충족한다)은 간호사가 판정할 수 있어(F9) 사실 문제는 없다.
- 용어: 15.4 「코드 카트」 → 「응급 카트」, 6.4 「여덟」에 단위, 단어 w-flag·w-escalate·w-collapse의 ko.

**더 확인할 사실**
- ASPAN 기준 원문(활력 간격, 보고 기준), 호흡수·심박수의 간호사 보고 수치.
- ASA 2023 근이완 지침과 AHA 2025 마약 응급 지침의 본문.
- 성인 각성 흥분에서 방광 팽만을 확인하는 근거.
- 간호사가 오더 없이 수액을 여는 것(20.1·20.4).
