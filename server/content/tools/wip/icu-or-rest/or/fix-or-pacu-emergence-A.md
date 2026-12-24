# or-pacu-emergence — A 검토

- **1단계**(§0·§5-2·§9)는 2026-12-22에 저작 전 원본(`base-or-pacu-emergence.yaml` 105문장, `in-or-pacu-emergence.json`)과 정본 seed(`nurse/topics/or.yaml`, 읽기만)를 보고 썼다. 그때는 저작 중인 `*.A.yaml`·`*.B.yaml`을 읽지 않았다.
- **2단계**(나머지 절)는 같은 날 저작 결과 `or-pacu-emergence.yaml`(단어 149, 상황 21, 문장 105, 뉘앙스 63, order 21)을 읽고 썼다. keyPhrase와 seed는 `prompts/batch15/owner-decisions.md`의 권고 값을 전제로 했다. 그 문서가 이 문서의 §9보다 우선한다. 다른 곳은 16.0 하나다(§10).
- 고칠 값은 모두 그대로 붙여 넣을 수 있는 값이다. 심각도는 CRITICAL·HIGH·MEDIUM·LOW로 적는다. 대상 파일과 정본은 고치지 않았다.
- **선택 이름:** A = seed에서 상대의 직군·경력을 바꾼다(sub와 tagline) · B = 상대(sub)는 두고 tagline을 바꾼다(필요하면 말투·성격도) · C = keyPhrase en을 바꾼다 · ✓ = 그대로 둔다.
- 함수 확인: 1단계 `_reviewA_or-pacu-emergence_alt.py`, 2단계 `_reviewA_or-pacu-emergence_s2.py`(제안 값을 메모리 사본에 모두 적용해 검사). 출력은 같은 이름의 `.txt`에 있다(둘 다 FAIL 0).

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

**2단계에서 이은 사실(조회일 2026-12-22)**

| 번호 | 물음 | 내용(요약) | 출처 | 확인 수준 |
|---|---|---|---|---|
| F17 | AHA 2025의 마약성 호흡정지(18) | 호흡정지가 의심되면 날록손 같은 길항제를 준다. 맥박이 있고 숨을 쉬지 않는 성인은 6초에 한 번 환기한다. 심정지에서는 가슴 압박을 끊지 않는 한에서 쓴다. AHA 본문에서 환기와 날록손의 앞뒤를 적은 문장은 확인하지 못했다. 적십자의 성인 카드(2025-12)는 기도와 환기를 앞에 두고 날록손을 되도록 빨리 주며, 맥박이 없으면 가슴 압박을 우선한다. 「환기 먼저」라는 판정은 F3과 이 카드에 기댄다 | https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation · https://guidelines.redcross.org/wp-content/uploads/2025/12/ALS-Code-Cards-ADULT-SUSPECTED-OR-KNOWN-OPIOID-Emergency-FINAL-PRINT.pdf | 둘 다 검색 요약(AHA 본문은 403) |
| F18 | 성인 각성 흥분에서 먼저 볼 것(13) | 저산소를 먼저 의심하고 통증과 방광 팽만을 보라는 회복실 교육 자료가 검색 요약에 나온다. 성인 연구 하나(PMC7403114)는 저산소와 방광을 다루지 않고, 통증 점수와 흥분의 관련도 뚜렷하지 않았다. 소아 중심 종설(PMC7394591)은 환기와 산소화를 살피라고 하고 저산소·통증을 원인에 넣는다 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7403114/fullTextXML · https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7394591/fullTextXML · 교육 자료 https://clasi.edvance360.com/upload/bson/media/dropbox/75608-pacuoutline2024.pdf 와 https://clasi.edvance360.com/upload/bson/media/dropbox/64948-PACUOutline2022.pdf | 두 논문은 원문 확인(요약 경유), 교육 자료는 검색 요약(두 판이 함께 나와 어느 판의 문구인지 확인 못 함). **성인에서 방광 팽만을 확인하라는 지침은 확인 못 함** |
| F19 | 간호사의 보고 수치와 수액(11·20) | 한 교육 자료는 수축기 90 미만이나 맥박 60 미만이면 알리게 한다. 한 병원의 회복실 정책은 수액을 처방된 속도로 준다고 적는다. 전국 기준은 찾지 못했다 | 교육 자료는 F18의 두 판 · https://anesthesia.bidmc.harvard.edu/Policies/Clinical/Peri/SOP/Post%20Anesthesia%20Assessment.pdf | 둘 다 검색 요약(교육 자료는 어느 판인지 확인 못 함, BIDMC 본문은 404). **오더 없이 간호사가 수액을 여는 근거는 확인 못 함** |
| F20 | 토할 것 같은 환자를 옆으로 눕히기(order 4) | 회복실 지침에서 직접 다룬 곳은 찾지 못했다. 진정된 성인을 옆으로 눕히면 저산소가 줄었다는 2025년 시험이 검색 요약에 있다. AHRQ의 사례 해설은 토한 환자를 바로 눕혔다가 나빠진 일을 다룬다. OpenStax의 수술 후 단원은 옆으로 눕히라고 쓰지 않는다 | https://openstax.org/books/fundamentals-nursing/pages/31-4-postoperative-phase · https://eprints.soton.ac.uk/505539/1/bmj-2025-084539.full.pdf · https://psnet.ahrq.gov/node/863308/psn-pdf | OpenStax는 원문 확인(요약 경유), 시험(403)과 AHRQ는 검색 요약. **틀렸다고 볼 근거도, 회복실 기준이라고 볼 근거도 확인 못 함** |
| F21 | ASPAN 기준 본문, ASA 2023 근이완 지침 본문, 머리 중립 자세(order 1) | 2단계에서 더 찾지 않았다 | — | 확인 못 함 |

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

## 1. 점수

| 항목 | 점수(5점) | 근거 |
|---|---|---|
| 1 distractorsEn | 4 | 품사가 다른 것은 w-discharge 하나, 소리가 같은 것은 w-oral 하나다 |
| 2 distractorsKo·뜻 | 3 | 카드 ko 가운데 여섯(rate·take·flag·escalate·collapse·update)이 틀리거나 옆 카드와 갈리지 않는다. 완전히 같은 ko는 없다 |
| 3 cue | 4 | 정답 영어가 보이는 cue는 없다. ko를 되풀이하는 cue가 남아 있다 |
| 4 chips·decoyChips | 4 | 속어 하나(w-check), 어색한 자르기 하나(w-wear-off) |
| 5 뉘앙스 사실 | 5 | 틀린 사실을 찾지 못했다 |
| 6 뉘앙스 설계 | 4 | 정답은 모두 하나다. 새 상대와 맞지 않는 who·why가 넷이다 |
| 7 결정 11(변경 목록) | 5 | 46건이 base와 모두 맞는다 |
| 비keyPhrase 문장 | 2 | 42문장 가운데 18문장의 en을 고친다. 도움이나 보고를 미루는 말이 다섯이다 |
| order | 2 | 새 tagline과 부딪히는 카드가 많다. 셋(12·15·17)은 그대로 쓰면 안 된다 |

## 2. 사실 오류·심각한 문제

1. **[안전] 도움 요청이나 보고를 미루는 비keyPhrase 다섯.** 6.3·6.4·9.4·14.4는 HIGH, 10.4는 MEDIUM이다. 6.4는 호흡수가 이미 8인데 「8 아래로 떨어지면 불러 달라」고 한다. → §5-1
2. **[안전] order 12.** 새 tagline 「지금 병동에 올려도 되나요?」에 첫 줄이 `Sure`로 답한다. → O 표
3. **[역할] order 15·17.** 15는 환기하는 사람과 부르는 사람이 거꾸로이고, 17은 동료 간호사에게 삽관하라고 한다. 네 줄을 모두 다시 쓴다. → O 표
4. **[원인 확인] 상황 13.** 흥분한 환자에게 산소와 통증을 살피는 말이 문장에도 order에도 없다(F12·F18). 13.3·13.4와 order 13을 함께 고친다.
5. **[사실] why 12.2·19.1.** Aldrete 항목이 셋인 것처럼, 각성 지연의 원인이 셋이면 빠짐없는 것처럼 적혀 있다. → §5-4
6. **[범위] 18.4·20.4.** 날록손과 수액에 처방·프로토콜 근거가 없고, 부르기나 환기보다 먼저 나온다.
7. **[교체 때 생기는 문제] 정답이 둘이 되는 distractorsKo.** 새 2.2와 새 8.2의 ko가 지금 오답과 같은 뜻이 된다. → §8-2
8. **[교체 때 생기는 문제] V15 실패.** 새 18.0에서 `w-respiratory`가 빠지므로 18.3에 더해야 한다(C1).

---

## 3. 고칠 것 — 단어

카드 149장을 모두 읽었다. 값은 `_reviewA_or-pacu-emergence_s2.py`가 사본에 적용해 `check_word_v45`로 확인했다(실패 0). 표에 없는 필드는 그대로 둔다.

| 번호 | 심각도 | 카드 | 필드 | 지금 | 고칠 값 | 까닭 |
|---|---|---|---|---|---|---|
| W1 | MEDIUM | w-check | decoyChips | ["chick"] | ["cheek"] | `chick`은 여성을 낮잡아 부르는 속어다(묶음 14 W1과 같다) |
| W2 | MEDIUM | w-vital | en | vital | vitals | 문장은 `vitals`인데 헤드워드가 `vital`(형용사)이고 ko는 명사다. 정본도 `vitals`가 많다(OR 5, ICU 11). id는 그대로 둔다 |
|  |  |  | ipa | /ˈvaɪtl/ | /ˈvaɪtlz/ |  |
|  |  |  | chips | [["vi", "tal"]] | [["vi", "tals"]] |  |
|  |  |  | decoyChips | ["tle"] | ["tles"] |  |
| W3 | MEDIUM | w-rate | ko | 수치 | 횟수 | 「수치」는 `rate`가 아니다. 카드의 cue도 「일 분에 몇 번」이다 |
| W4 | MEDIUM | w-flag | ko | 표시하다 | 짚어 알리다 | 저작자가 물은 것. 3.2에서는 표를 남기는 것이 아니라 바로 말하는 것이다. 정본에 「짚어 알리다」가 이미 있다(OR 2, ICU 3). `page`(호출하다)는 알리는 일이라 정답과 가까워 바꿨다 |
|  |  |  | cue | 이상이 보이면 눈에 띄게 짚어 두겠다고 할 때 | 달라진 것이 보이면 묻어 두지 않고 바로 말하겠다고 할 때 |  |
|  |  |  | distractorsEn | ["chart", "page"] | ["chart", "mute"] |  |
|  |  |  | distractorsKo | ["기록하다", "호출하다"] | ["기록하다", "소리를 끄다"] |  |
|  |  |  | exKo | 변화가 있으면 바로 표시할게요. | 변화가 있으면 바로 알릴게요. |  |
| W5 | MEDIUM | w-anesthesia | ko | 마취 | 마취(과) | 이 단어를 태그한 문장은 5.2만 빼고 모두 부서를 가리킨다. or-anaphylaxis와 같은 값이다 |
| W6 | MEDIUM | w-oral | distractorsEn | ["nasal", "aural"] | ["nasal", "renal"] | `aural`은 `oral`과 발음이 같아, 듣고 뜻을 고르면 「구강의」와 「귀의」가 둘 다 맞는다 |
|  |  |  | distractorsKo | ["코의", "귀의"] | ["코의", "신장의"] |  |
| W7 | MEDIUM | w-take | ko | 취하다 | (숨을) 들이쉬다 | 「취하다」로는 `take a slow breath`를 알 수 없다. cue도 「숨을 쉬라」가 보여 바꿨다. `make`·`talk`의 ko는 정답과 꼴을 맞췄다 |
|  |  |  | cue | 숨을 한 번 쉬라고 할 때 숨 앞에 붙는 동사 | a deep breath 앞에 붙는 동사 |  |
|  |  |  | distractorsKo | ["만들다", "이야기하다"] | ["(자리를) 만들다", "(말을) 건네다"] |  |
| W8 | MEDIUM | w-update | ko | 알려주다 | 경과를 알리다 | 「알려주다」가 w-notify 「알리다」와 갈리지 않는다. ICU 정본에 「경과를 알리다」가 있다(5) |
| W9 | MEDIUM | w-escalate | ko | 상황을 격상하다 | 상급자에게 알리다 | 「상황을 격상하다」는 병원에서 쓰지 않는 말이다(§5-2 19.2). 오답 ko는 길이를 맞춰 다시 썼다. or-anaphylaxis는 「단계를 높이다」인데, 그쪽 문장(`let's escalate`)의 뜻은 검토 A(anaphylaxis)와 맞춘다 |
|  |  |  | distractorsKo | ["어림하다", "대피시키다"] | ["어림잡아 계산하다", "밖으로 대피시키다"] |  |
|  |  |  | cue | 더 높은 도움 단계로 올려 알리다 | 더 높은 사람을 불러 도움을 넓힐 때 |  |
| W10 | MEDIUM | w-collapse | ko | 허탈에 빠지다 | 순환 허탈이 오다 | 「허탈에 빠지다」는 기운이 빠진 마음으로 읽힌다. §5-2 20.0과 맞춘다. cue의 「순환」은 새 ko를 되풀이해 바꿨다 |
|  |  |  | cue | 몸의 순환이 버티지 못하고 무너지다 | 피가 제대로 돌지 못해 몸이 더 버티지 못하다 |  |
| W11 | LOW | w-open | cue | 감겨 있는 눈을 떠 보라고 부탁할 때 | 감긴 눈꺼풀을 올려 보라고 부탁할 때 | cue가 ko 「(눈을) 뜨다」를 되풀이한다 |
| W12 | LOW | w-confirm | cue | 맞다고 여기는 것을 한 번 더 짚어 확실히 할 때 | 맞는 것 같아도 한 번 더 짚어 틀림없게 할 때 | cue가 ko 「확실히」를 되풀이한다 |
| W13 | LOW | w-keep | cue | 열린 상태가 계속되게 두는 것 | 하던 일이나 상태가 끊기지 않게 할 때 | `keep it open`(유지)과 `keep bagging`(계속)을 한 카드가 맡는데 cue는 앞의 뜻만 말한다 |
| W14 | LOW | w-equal | ko | 동등한 | 서로 같은 | 「동등한」은 사람의 지위에 쓰는 말로 들린다 |
| W15 | LOW | w-pain | distractorsKo | ["가려움", "쥐"] | ["가려움", "근육 경련"] | `cramp` 「쥐」는 동물로도 읽힌다 |
| W16 | LOW | w-wear-off | chips | [["we", "ar"], ["off"]] | [["wear"], ["off"]] | 한 음절 낱말 `wear`를 `we/ar`로 쪼갰다 |
| W17 | LOW | w-remind | cue | 잊어버리면 몇 번이고 알려 주겠다고 할 때 | 잊어버린 환자에게 몇 번이고 일러 줄 때 | cue가 ko 「알려 주다」를 되풀이한다 |
| W18 | LOW | w-strength | cue | 근육이 낼 수 있는 힘의 정도 | 손을 쥐거나 머리를 들 때 근육이 내는 정도 | cue가 ko 「힘」을 그대로 쓴다 |
| W19 | LOW | w-bring | cue | 담요나 카트를 이쪽으로 가져올 때 | 담요나 카트를 들고 이쪽으로 올 때 | cue가 ko 「가져다주다」를 되풀이한다 |
| W20 | LOW | w-shiver | cue | 추워서 몸이 덜덜 떨리는 것 | 추울 때 몸이 저절로 덜덜거리는 것 | cue가 ko 「떨림」을 되풀이한다 |
| W21 | LOW | w-medication | cue | 처방에 따라 주는 약을 조금 격식 있게 부를 때 | 의사가 정해 준 대로 시간 맞춰 환자에게 주는 것 | cue가 ko 「처방 약」을 되풀이한다 |
| W22 | LOW | w-call | cue | 사람을 부르거나 연락할 때 | 전화나 호출 버튼으로 사람을 오게 할 때 | cue가 ko 「부르다」를 되풀이한다 |
| W23 | LOW | w-improve | cue | 상태가 더 나아지다 | 상태가 전보다 좋은 쪽으로 갈 때 | cue가 ko 「나아지다」를 그대로 쓴다 |
| W24 | LOW | w-discharge | distractorsEn | ["disconnect", "disclose"] | ["discomfort", "disposal"] | 정답은 명사인데 오답 둘이 동사다 |
|  |  |  | distractorsKo | ["분리하다", "공개하다"] | ["불편감", "폐기"] |  |
| W25 | LOW | w-over | cue | 수술 시간이 다 지나가 마쳐진 | 더 할 것이 남지 않고 마무리된 | cue가 어색하다 |
| W26 | LOW | w-sugar | cue | 저혈당을 확인할 때 흔히 줄여 부르는 혈액 속 당 | glucose를 짧고 쉽게 부르는 말 | cue의 「저혈당」이 ko 「혈당」을 보여 준다 |
| W27 | LOW | w-start | cue | 하던 것이 없던 처치에 손을 댈 때 | 아직 하지 않던 처치에 들어갈 때 | cue 「하던 것이 없던 처치에」가 비문이다 |
| W28 | LOW | w-bagmask | ipa | /bæg mæsk/ | /bæɡ mæsk/ | ipa에 보통 글자 `g`가 섞였다(다른 카드는 `ɡ`) |
| W29 | LOW | w-apply | ko | 적용하다 | (압력을) 걸다 | 「양압을 적용하다」는 번역 투다(§5-2 16.0과 맞춤) |
|  |  |  | cue | 압력이나 처치를 가해 줄 때 | 마스크로 공기를 밀어 넣는 힘을 실어 줄 때 |  |
| W30 | LOW | w-eight | 카드 삭제 | 6.0·6.4가 태그 | 6.0 words `[w-respiratory, w-rate, w-drop]`, 새 6.4는 태그하지 않음, 카드 삭제 | 저작 A가 `zero`·`ten`을 쉬운 말로 뺐는데 `eight`만 남았다. 빼도 상황 6의 단어는 13개다. **이 항목을 받지 않으면** 6.0의 words는 그대로 두고 새 6.4의 words에 `w-eight`를 더한다. 뉘앙스도 이 단어를 쓰지 않는다 |

**저작자가 물은 것의 답**
- **`flag`:** 「표시하다」가 아니라 「짚어 알리다」로 한다(위 표의 w-flag).
- **태그를 뺀 `eye`·`thursday`·`together`·`side`:** 동의한다. 모두 쉬운 말이고, 상황마다 다른 단어가 8개 이상 남는다. 함께 지운 `go`·`hand`·`head`·`minute`·`zero`·`ten`·`bad`·`afternoon`도 같다.
- **부사로 바꾼 `closely`·`immediately`·`partially`:** 동의한다. 문장에 나온 꼴이 모두 부사이고, id·ko·ipa·chips가 부사에 맞다. 정본에도 `closely` 「면밀히」, `immediately` 「즉시」가 있다.

**그대로 두는 것**
- `scared`의 오답 `scarred`, `emergence`의 오답 `emergency`: 검사기가 「같은 말의 다른 꼴일 수 있다」고 알리지만 뜻이 다른 말이다.
- `open`(뜨다)·`pressure`(혈압)·`bag`(백을 짜다)·`help`(돕다)·`drop`(떨어지다): or-anaphylaxis와 ko가 다르지만 문장의 뜻과 품사가 달라서다.
- `Aldrete`의 ipa는 맞는지 **확인하지 못했다**.

### 3-2. 예문을 갈아야 하는 카드

en이 바뀌는 문장을 예문으로 쓰는 카드다. `example`은 새 en, `exKo`는 그 문장의 새 ko로 한다.

| 카드 | 지금 예문 자리 | 새 예문 자리 | 새 example | 새 exKo |
|---|---|---|---|---|
| w-fine | 2.2 | 2.2 | Let me make sure your breathing is fine. | 호흡이 괜찮은지 제가 확인해 볼게요. |
| w-feel | 2.4 | 2.4 | Let me know if you still feel short of breath. | 그래도 숨이 차면 알려 주세요. |
| w-confused | 5.3 | 5.3 | Feeling confused can happen after surgery — I'll keep checking on you. | 수술 뒤에는 혼란스러울 수 있어요 — 제가 계속 살펴볼게요. |
| w-naloxone | 6.2 | 6.2 | I'll have naloxone ready in case it worsens. | 악화될 수 있으니 날록손을 준비해 둘게요. |
| w-ready | 6.2 | 6.2 | I'll have naloxone ready in case it worsens. | 악화될 수 있으니 날록손을 준비해 둘게요. |
| w-worsen | 6.2 | 6.2 | I'll have naloxone ready in case it worsens. | 악화될 수 있으니 날록손을 준비해 둘게요. |
| w-medication | 8.2 | 8.2 | I can ask the doctor about medication to help it settle. | 가라앉게 도와줄 약이 있는지 의사 선생님께 여쭤볼게요. |
| w-settle | 8.2 | 8.2 | I can ask the doctor about medication to help it settle. | 가라앉게 도와줄 약이 있는지 의사 선생님께 여쭤볼게요. |
| w-oral | 9.2 | 9.2 | Get an oral airway ready in case he needs it. | 필요할 수 있으니 구강 기도기를 준비해 주세요. |
| w-need | 9.2 | 9.2 | Get an oral airway ready in case he needs it. | 필요할 수 있으니 구강 기도기를 준비해 주세요. |
| w-call | 9.4 | 9.4 | Let's call for help while we clear the obstruction. | 폐쇄를 풀면서 도움을 요청합시다. |
| w-obstruction | 9.4 | 9.4 | Let's call for help while we clear the obstruction. | 폐쇄를 풀면서 도움을 요청합시다. |
| w-improve | 11.2 | 11.2 | I'll notify anesthesia now in case it doesn't improve. | 나아지지 않을 수 있으니 지금 마취과에 알릴게요. |
| w-scared | 13.3 | 13.3 | I know you're scared — let me check your oxygen. | 무서우신 거 알아요 — 산소 수치부터 볼게요. |
| w-update | 14.4 | 14.4 | I'll update anesthesia now — she's not waking up. | 지금 마취과에 알릴게요 — 깨어나지 않고 있어요. |
| w-team | 14.4 | 16.4 | Let's call the team and get ready for medication. | 팀을 부르고 투약을 준비합시다. |
| w-code | 15.4 | 15.4 | Can you call anesthesia and bring the code cart? | 마취과를 부르고 응급 카트를 가져와 주시겠어요? |
| w-laryngospasm | 16.0 | 16.0 | I think she's in laryngospasm — apply positive pressure now. | 후두경련 같아요 — 지금 양압을 걸어 주세요. |
| w-apply | 16.0 | 16.0 | I think she's in laryngospasm — apply positive pressure now. | 후두경련 같아요 — 지금 양압을 걸어 주세요. |
| w-positive | 16.0 | 16.0 | I think she's in laryngospasm — apply positive pressure now. | 후두경련 같아요 — 지금 양압을 걸어 주세요. |
| w-arrest | 18.0 | 18.3 | This is a respiratory arrest — call the code now. | 호흡정지예요 — 지금 코드를 부르세요. |
| w-opioid | 18.0 | 18.0 | He's stopped breathing after the opioids — bag him now. | 마약성 진통제를 맞은 뒤 숨이 멈췄어요 — 지금 백을 짜 주세요. |
| w-bag | 18.0 | 18.0 | He's stopped breathing after the opioids — bag him now. | 마약성 진통제를 맞은 뒤 숨이 멈췄어요 — 지금 백을 짜 주세요. |
| w-fluid | 20.1 | 20.1 | Call the code, get help, and start fluids now. | 코드를 부르고, 도움을 요청하고, 지금 수액을 시작하세요. |
| w-backup | 20.4 | 20.4 | Let's call for backup and start the ordered fluids. | 지원을 요청하고 처방된 수액을 시작합시다. |

예문의 en은 그대로이고 **exKo만** 바뀌는 카드(새 ko를 그대로 쓴다):

- 1.2 「기도가 계속 열려 있게 머리 자세를 바꿔 봅시다.」: w-reposition, w-keep
- 1.3 「양쪽 호흡음이 같아요.」: w-equal
- 3.2 「변화가 있으면 바로 알릴게요.」: w-flag, w-change
- 6.0 「호흡수가 떨어지고 있어요 — 지금 분당 8회예요.」: w-respiratory, w-drop
- 7.2 「마취과에 알리고 면밀히 관찰합시다.」: w-notify, w-monitor
- 15.1 「마취과를 부르고 기도 카트를 가져오세요.」: w-cart
- 16.1 「마취과를 부르고 투약을 준비하세요.」: w-prep
- 17.2 「마취과를 부르고 삽관 키트를 준비하세요.」: w-intubation, w-kit
- 19.2 「마취과를 부르고 바로 상급자에게도 알리세요.」: w-escalate, w-immediate
- 20.0 「혈압이 급격히 떨어졌어요 — 순환 허탈이 오고 있어요.」: w-crash, w-collapse

---

## 4. 고칠 것 — 뉘앙스

카드 63장(slider·pair 21, context 21, swap 21)과 order 21장을 모두 읽었다. 고친 값을 사본에 적용해 `check_nuance`·`check_order`로 확인했다(실패 0).

### 4-1. slider·swap·pair

| 번호 | 심각도 | 카드 | 필드 | 지금 | 고칠 값 | 까닭 |
|---|---|---|---|---|---|---|
| N1 | MEDIUM | swap 18 | words | ["w-opioid"] | ["w-breathe"] | 새 18.0은 `w-opioid`를 태그하지만, 이 카드의 정답 `He stopped breathing`에는 없다. 카드가 연습시키는 말로 맞춘다 |
| N2 | MEDIUM | swap 16 | who | 도움을 외치는 동료에게 · 대답 | 마스크를 잡은 동료에게 · 할 일 알리기 | 새 tagline에서 상대는 도움을 외치지 않고 마스크를 잡고 무엇이 문제인지 묻는다. 지금 who와 why는 옛 tagline에 기대고 있다 |
|  |  |  | why | 도움을 외치면 무엇을 지금 하는지 소리 내어 답해요. | 급할 때는 지금 무엇을 하는지 소리 내어 분명하게 말해요. |  |
|  |  |  | notes `I'm calling anesthesia now` | 맡은 일을 지금 한다고 분명히 되받아요. | 누가 부르는지 분명해서 동료는 마스크에만 집중할 수 있어요. |  |
| N3 | MEDIUM | swap 9 | who | 동료에게 · 기도 열기 | 신규 간호사에게 · 기도 열기 | 상대가 신규 간호사로 바뀌어 why 「동료끼리는」이 맞지 않는다 |
|  |  |  | why | 동료끼리는 동작 이름(jaw thrust)으로 말해요. | 급할 때는 신규에게도 동작 이름(jaw thrust)으로 정확하게 부탁해요. |  |
| N4 | MEDIUM | swap 12 | who | 동료에게 · 퇴실 전 평가 | 신규 간호사에게 · 퇴실 전 평가 | 상대가 신규 간호사로 바뀐다. 오답 「눈대중으로 보내자」가 새 tagline의 서두름과 맞물려 더 좋은 카드가 된다 |
| N5 | LOW | swap 17 | who | 마취과 의사에게 · 삽관 준비 | 도착한 마취과 의사에게 · 삽관 준비 | 상대는 PACU RN이 된다. 이 카드는 나중에 도착한 마취과 의사에게 하는 말로 남겨, 의사에게 말하는 연습을 하나 지킨다 |
| N6 | LOW | swap 7 | words | ["w-blockade"] | ["w-lift"] | 정답에는 `blockade`가 아니라 `block`이 나온다. 앞 절의 `lift`를 연습 단어로 둔다 |

**읽고 그대로 두는 것**
- 정답은 모두 하나로 정해진다. slider의 축도 한 가지로 읽힌다(정답 위치는 처음 5, 가운데 5, 끝 5). swap 정답 위치는 7·7·7이다.
- pair 1·4·8·12·15·18의 다른 짝을 모두 이어 봤다. 자연스러운 다른 짝은 없다.
- 새 en과 같은 방향으로 가르치는 카드: swap 2(산소부터 확인), swap 7(걱정으로 말하기), slider 19(더 기다리지 않기), slider 20(급락이면 바로 도움).
- slider 17의 cue 「마취과 선생님께 전해요」는 상대가 바뀌어도 혼자 서는 장면이라 둔다.
- slider 16의 정답 `I can't move any air`는 백을 쥔 사람의 말이다. 새 tagline 16에서는 상대가 백을 쥐지만, 카드의 cue가 따로 장면을 세우므로 둔다.
- 새 tagline 15개를 slider·swap·context·order의 모든 문장과 견줬다. 가장 닮은 값이 0.47이고, tagline 때문에 정답이 둘이 되는 오답은 없다.

### 4-2. context

| 번호 | 심각도 | 카드 | 필드 | 지금 | 고칠 값 | 까닭 |
|---|---|---|---|---|---|---|
| C1 | MEDIUM | context 18 | (문장 18.3의 words) | `[w-arrest, w-call, w-code]` | `[w-respiratory, w-arrest, w-call, w-code]` | 카드는 `w-respiratory`를 쓰는데, 새 18.0에서 이 태그가 빠진다. **18.3에 더하지 않으면 V15에서 실패한다.** 18.3에는 `respiratory`가 원래 나온다 |
| C2 | LOW | context 15 장면 1 | fix | She's not breathing — start bagging! | She's not breathing — call anesthesia! | 새 tagline에서 백을 짜는 사람은 학습자다 |
| C3 | LOW | context 9 장면 2 | who | 동료 간호사에게 | 도우러 온 동료에게 | 상대가 신규라, 뜻풀이가 신규에게 하는 친절한 설명으로 읽힐 수 있다 |
| C4 | LOW | context 20 장면 1 | who | 동료 간호사에게 | 도우러 온 동료에게 | C3과 같다 |

- `word`는 21장 모두 세 장면에 다 나온다. 저작 메모가 새어 든 why·fix·notes는 없다.
- (참고) 어색한 장면이 「동료에게 뜻풀이하기」인 카드가 9·10·15·16·17·19·20으로 일곱이라 뒤로 갈수록 쉽게 골라진다. 이번에는 고치지 않는다.

### 4-3. swap ko

21개가 모두 정답 문장의 뜻과 맞다. 고칠 것 없음.

### 4-4. order와 새 tagline의 대조

order의 최종 값은 검토 B가 정한다. 아래는 상대·역할·사실이 어긋난 곳과 제안 값이다. 제안 값은 `check_order`를 통과했고, 바꾸지 않는 줄까지 이어 읽었다. 상황 0·2·8은 고칠 것이 없다. O1의 3줄과 O4는 상대나 사실의 문제가 아니라 문체다. O5의 `shallow`는 새로 만든 관찰이 아니라 지금 tagline 6에 있던 것이다. 새 tagline에서 빠져 학습자가 말하게 된다.

| 번호 | 심각도 | 상황 | 줄 | 지금 | 제안 en | 제안 ko(note) | 문제 |
|---|---|---|---|---|---|---|---|
| O1 | LOW | 1 | 1 | Sure, I'll listen to both sides of his chest now. | While you do that, I'll listen to both sides of his chest. | 그동안 제가 양쪽 가슴을 들어 볼게요(청진) | 새 tagline(모니터를 붙이는 중)에 `Sure`로 답한다. 3줄 `in neutral`은 덜 쓰는 말이다 |
|  |  |  | 3 | To keep it that way, let's hold his head in neutral. | To keep it that way, let's set his head in a neutral position. | 그대로 유지되게 머리를 바로 둡시다(자세) |  |
| O2 | MEDIUM | 3 | 1 | Got it — I'll set the monitor to cycle every five minutes. | Every five minutes for now — I'll set the monitor to that. | 우선 5분마다요, 모니터를 그렇게 맞출게요(설정) | 「얼마나 자주」라고 묻는데 `Got it`으로 답한다 |
| O3 | LOW | 4 | why | 토할 수 있어 먼저 옆으로 눕히고, 위치와 점수를 물은 뒤 약을 알아봐요. | — | 토할 수 있어 자세 제한이 없으면 먼저 옆으로 눕히고, 위치와 점수를 물은 뒤 약을 알아봐요. | 수술에 따라 옆으로 눕힐 수 없는 환자가 있다(F20). why만 고친다 |
| O4 | LOW | 5 | 4 | So whenever that fog hides where you are, just ask me. | So whenever you lose track of where you are, just ask me. | 그러니 어디인지 헷갈리면 언제든 물어보세요(약속) | 안개가 장소를 숨긴다는 비유가 어색하다 |
| O5 | MEDIUM | 6 | 1 | I see it too — I'm calling anesthesia right now. | His breathing is slow and shallow — I'm calling anesthesia right now. | 숨이 느리고 얕아요, 지금 마취과를 부를게요(호출) | 「지금은 어때요?」라는 물음에 `I see it too`로 답한다 |
| O6 | MEDIUM | 7 | 1 | I'm worried too, so I'm notifying anesthesia about that weakness. | Yes, and it's weak — I'm notifying anesthesia right now. | 네, 힘이 약해요, 지금 마취과에 알릴게요(알림) | 상대는 걱정을 말한 적이 없는데 `I'm worried too`라고 한다 |
|  |  |  | why | 걱정에 동의하고 바로 알린 뒤, 호흡을 보고 힘의 회복을 이어서 지켜봐요. | — | 물은 것에 답하며 바로 알리고, 호흡을 본 뒤 힘이 돌아오는지 이어서 지켜봐요. |  |
| O7 | MEDIUM | 9 | 1 | On it — I'm calling for help and doing a jaw thrust. | No — he's snoring, so I'm calling for help and doing a jaw thrust. | 아니요, 코를 골아요, 도움을 부르고 턱을 밀어 올릴게요(처치) | 「쉬게 둘까요?」에 `On it`으로 답해 그러자는 말로 들린다. 3줄은 `With that airflow in mind`가 어색하다 |
|  |  |  | 3 | With that airflow in mind, I'll keep an oral airway handy. | Even with that air moving, I'll keep an oral airway handy. | 공기가 통해도 구강 기도기를 곁에 둘게요(대비) |  |
| O8 | MEDIUM | 10 | 1 | Agreed — I'm raising her oxygen and calling anesthesia. | Yes — her sat's dropping, so I'm raising her oxygen and calling anesthesia. | 네, 산소포화도가 떨어져서 산소를 올리고 마취과를 부를게요(처치) | 「도와줄까요?」에 `Agreed`로 답하고, 무슨 일인지 말하지 않는다 |
| O9 | MEDIUM | 11 | 1 | I'm rechecking both of those and calling anesthesia now. | His heart rate and pressure are low — I'm calling anesthesia now. | 심박수와 혈압이 낮아요, 지금 마취과를 부를게요(호출) | `both of those`가 가리키는 것이 새 tagline에 없다 |
|  |  |  | why | 다시 재며 바로 알리고, 원인을 살핀 결과를 도착한 마취과에 넘겨요. | — | 바로 알리고 원인을 살핀 뒤, 다시 잰 활력과 함께 도착한 마취과에 넘겨요. |  |
| O10 | HIGH | 12 | 1 | Sure, let's score her Aldrete together at the bedside. | Not yet — let's score her Aldrete together first. | 아직요, 먼저 함께 Aldrete 점수를 매겨요(시작) | **[안전]** 「지금 올려 보내도 되나요?」에 `Sure`로 답한다 |
| O11 | MEDIUM | 13 | 2 | I'm staying right with you while you wake up from that. | While you wake up from that, this finger clip checks your oxygen. | 깨어나시는 동안 손가락 집게로 산소를 볼게요(산소) | 저산소와 통증을 살피는 말이 없다(F12·F18) |
|  |  |  | 3 | With me beside you, try one slow breath. | With that clip on, try one slow breath with me. | 집게를 끼운 채 저와 천천히 숨 쉬어요(호흡) |  |
|  |  |  | 4 | As you breathe like that, I'll explain what each line does. | As you breathe like that, point to anywhere that hurts. | 그렇게 숨 쉬면서 아픈 곳을 짚어 주세요(통증) |  |
|  |  |  | why | 어디인지 먼저 알리고, 곁에 있겠다고 한 뒤 호흡을 함께하고 줄을 설명해요. | — | 어디인지 먼저 알리고 산소부터 확인해요. 그다음 숨을 함께 고르며 아픈 곳을 물어요. |  |
| O12 | MEDIUM | 14 | 1 | I'll keep watching, and I'm letting anesthesia know right now. | Not yet — I'm letting anesthesia know right now. | 아직요, 지금 마취과에 알릴게요(알림) | 「깼어요?」에 답하지 않고 `I'll keep watching`부터 말한다 |
|  |  |  | why | 지켜보면서 바로 알리고, 호흡과 산소를 먼저 본 뒤 혈당을 확인해 전해요. | — | 바로 알리고 깨워 보면서, 호흡을 먼저 본 뒤 혈당을 확인해 전해요. |  |
| O13 | HIGH | 15 | 1 | Calling anesthesia for you right now. | She's not breathing — I'm bagging her now. | 숨을 안 쉬어요, 지금 제가 백을 짤게요(환기) | **[역할]** 새 tagline에서는 학습자가 백을 짜고 상대가 부르고 가져온다. 네 줄이 모두 거꾸로다 |
|  |  |  | 2 | With that call made, I'm bringing the airway cart over. | While I bag her, call anesthesia and get the airway cart. | 제가 백을 짜는 동안 마취과를 부르고 기도 카트를 가져와 주세요(호출) |  |
|  |  |  | 3 | From that cart, I'll set up suction and an oral airway. | From that cart, hand me suction and an oral airway. | 그 카트에서 흡인기와 구강 기도기를 건네주세요(준비) |  |
|  |  |  | 4 | With those ready, I'll watch her chest rise and saturation. | With those ready, watch her chest rise and saturation with me. | 갖춰지면 가슴 움직임과 산소포화도를 함께 봐 주세요(확인) |  |
|  |  |  | why | 호출을 바로 하고 카트를 가져온 뒤, 흡인과 기도기를 갖추고 환기 효과를 살펴요. | — | 혼자 숨을 넣으며 호출과 카트를 맡기고, 도구를 갖춘 뒤 환기가 되는지 함께 봐요. |  |
| O14 | LOW | 16 | 1 | Calling for help now, so keep that mask sealed. | I think it's laryngospasm — I'm calling for help, keep that mask sealed. | 후두경련 같아요, 도움을 부를 테니 마스크를 밀착해 주세요(호출) | 「무엇이 문제예요?」에 답하지 않는다 |
| O15 | HIGH | 17 | 1 | Agreed, I'm getting the intubation kit and suction now. | Her sats keep dropping, and she can't protect her airway. | 산소포화도가 계속 떨어지고 기도를 못 지켜요(상황) | **[역할]** 동료 간호사에게 `Agreed`와 `while you intubate`라고 한다. 네 줄이 모두 마취과 의사에게 하는 말이다 |
|  |  |  | 2 | With those beside you, I'll keep bag-mask ventilating her. | Call anesthesia about that, then get the intubation kit. | 그 일로 마취과를 부르고, 삽관 키트를 가져와 주세요(호출) |  |
|  |  |  | 3 | As I ventilate, I'm watching her saturation and chest rise. | While you get it, I'll keep ventilating her with the bag-mask. | 가져오시는 동안 제가 백마스크 환기를 이어 갈게요(환기) |  |
|  |  |  | 4 | I'll call out both of those while you intubate. | When anesthesia arrives, I'll report her saturation and what we've done. | 마취과가 오면 산소포화도와 한 일을 알릴게요(보고) |  |
|  |  |  | why | 동의하고 장비를 가져온 뒤, 그 곁에서 환기를 하며 수치를 알려요. | — | 무슨 일인지 먼저 알리고 호출과 장비를 맡긴 뒤, 그동안 환기하고 도착한 마취과에 전해요. |  |
| O16 | MEDIUM | 18 | 1 | I'm bagging him now and calling the code. | He's not breathing — bag him while I call the code. | 숨을 안 쉬어요, 제가 코드를 부르는 동안 백을 짜 주세요(환기) | 한 사람이 백을 짜면서 코드도 부른다. 새 18.0(상대가 백을 짠다)과 역할이 어긋난다 |
|  |  |  | 2 | While I do that, please get the ordered naloxone. | With the code called, I'll get the ordered naloxone. | 코드를 불렀으니 처방된 날록손을 가져올게요(약) |  |
|  |  |  | 3 | Once it's given, I'll keep ventilating until he breathes well. | Once that's given, keep ventilating until he breathes well. | 약이 들어가면 잘 숨쉴 때까지 환기를 이어 가 주세요(지속) |  |
|  |  |  | 4 | After he does, I'll watch for that sedation coming back. | After he does, we'll watch for that sedation coming back. | 숨을 쉬면 진정이 다시 오는지 지켜봐요(감시) |  |
| O17 | MEDIUM | 19 | 1 | I'm calling anesthesia now and staying on his airway. | He's still unresponsive — I'm calling anesthesia and holding his airway. | 아직 반응이 없어요, 마취과를 부르고 기도를 지킬게요(호출) | 「어때요?」에 상태를 말하지 않고 `I'm calling`부터 말한다 |
| O18 | MEDIUM | 20 | 1 | Calling the code now, so help is coming to us. | Don't silence it — his pressure crashed, so call the code. | 끄지 마세요, 혈압이 급락했으니 코드를 불러 주세요(호출) | 「알람을 끌까요?」에 답하지 않는다 |

**바뀌는 seed 값과의 대조(9·12·17·18·20)**
- **17:** 새 제목·brief·goals·skills와 다섯 문장, 위 O15의 order가 맞는다. 17.0·17.3은 새 목표 1(징후를 알린다), 17.1·17.2·17.4는 새 목표 2(마취과를 부르고 기구를 준비한다)에 들어가 goal 번호를 바꿀 것이 없다. 재삽관을 결정하는 말은 카드에도 없다. slider·swap 두 장만 의사에게 하는 말로 남는다(§4-1).
- **18:** 새 목표 2(환기 먼저, 날록손은 프로토콜에 따라)는 18.2·18.4·O16과 맞는다.
- **9·12·20:** seed에서 상대와 tagline만 바뀐다. goal 번호는 그대로 맞고, 새 상대에 맞추는 카드는 N3·N4·C3·C4다.

---

## 5. 고칠 것 — 문장

### 5-1. 비keyPhrase 문장

42문장(X.3·X.4)을 모두 읽었다. chunks는 V5·V8·V9 함수로, words는 `word_appears`로 확인했다. 고친 문장은 `distractorsKo`·`blank`·`decoy`·`tag`를 검토 B가 새로 쓴다.

- **S1 · 2.4 · MEDIUM** · 지금 `Let me know if you feel short of breath.`
  - 문제: 환자가 이미 숨이 안 쉬어진다고 호소했는데, 숨이 차면 말하라고 한다
  - en `Let me know if you still feel short of breath.`
  - ko 「그래도 숨이 차면 알려 주세요.」
  - chunks `["Let me know", "if you", "still feel", "short of breath", "."]` · words `[w-feel, w-breathe]` · goal 2
  - why 「산소를 드린 뒤에도 답답함이 남으면 말해 달라는 뜻이에요. "still"이 앞의 호소를 들었다는 표시가 돼요.」
- **S2 · 5.3 · MEDIUM** · 지금 `It's normal to feel confused right after surgery.`
  - 문제: 74세 환자의 혼란을 확인 없이 「정상」이라고 한다
  - en `Feeling confused can happen after surgery — I'll keep checking on you.`
  - ko 「수술 뒤에는 혼란스러울 수 있어요 — 제가 계속 살펴볼게요.」
  - chunks `["Feeling confused", "can happen", "after surgery", "— I'll keep checking on you", "."]` · words `[w-feel, w-confused, w-surgery, w-keep, w-check]` · goal 2
  - why 「흔히 있는 일이라고 하되 정상이라고 단정하지 않고, 계속 살펴보겠다고 말해요.」
- **S3 · 6.3 · HIGH** · 지금 `Let's give him a moment and reassess his breathing.`
  - 문제: [안전] 호흡수가 8인데 잠시 두고 본다. 새 문장의 기도 열기는 지금 order 6의 3줄(턱 들기)에 이미 있는 처치다. 숨이 멈춘 환자에게는 기도를 여는 것이 먼저다(F3). 숨은 쉬지만 느린 환자에게 맞춘 근거는 따로 확인하지 못했다
  - en `Let's open his airway and reassess his breathing.`
  - ko 「기도를 열어 주고 호흡을 다시 사정합시다.」
  - chunks `["Let's open", "his airway", "and reassess", "his breathing", "."]` · words `[w-airway, w-breathe]` · goal 1
  - why 「느린 숨은 기다려 보지 않고 기도부터 열어 준 뒤 바로 다시 봐요.」
- **S4 · 6.4 · HIGH** · 지금 `Call me right away if his rate drops below eight.`
  - 문제: [안전] 이미 8인데 8 아래로 떨어지면 부르라고 한다
  - en `Call anesthesia now — his rate is down to eight.`
  - ko 「지금 마취과를 불러 주세요 — 호흡수가 분당 8회까지 떨어졌어요.」
  - chunks `["Call anesthesia", "now", "— his rate", "is down to eight", "."]` · words `[w-call, w-anesthesia, w-rate]` · goal 2
  - why 「이미 낮은 호흡수는 더 떨어지기를 기다리지 않고 지금 불러요. 부르는 까닭을 한마디로 붙여요.」
- **S5 · 7.3 · MEDIUM** · 지금 `Can you squeeze my hand and lift your head for me?`
  - 문제: 상대가 동료인데 환자에게 하는 말이다
  - en `I asked her to squeeze my hand and lift her head.`
  - ko 「제 손을 쥐고 머리를 들어 보시라고 했어요.」
  - chunks `["I asked her", "to squeeze my hand", "and lift", "her head", "."]` · words `[w-squeeze, w-lift]` · goal 1
  - why 「무엇을 해 보게 했는지 말하면, 기록하는 동료가 근력을 어떻게 확인했는지 바로 알아요.」
- **S6 · 8.3 · MEDIUM** · 지금 `I know it's uncomfortable, but the shivering will pass.`
  - 문제: 체온을 재기 전에 지나갈 것이라고 예측한다
  - en `I know it's uncomfortable, but we're working on the shivering.`
  - ko 「불편하신 거 알아요, 떨림이 덜하도록 돕고 있어요.」
  - chunks `["I know", "it's uncomfortable", ", but we're working", "on the shivering", "."]` · words `[w-shiver]` · goal 2
  - why 「불편을 먼저 인정하고, 지나갈 거라는 예측 대신 지금 하고 있는 일을 말해요.」
- **S7 · 9.4 · HIGH** · 지금 `Let's call for help if the obstruction doesn't clear.`
  - 문제: [안전] 도움 요청을 「풀리지 않으면」으로 미룬다(F5)
  - en `Let's call for help while we clear the obstruction.`
  - ko 「폐쇄를 풀면서 도움을 요청합시다.」
  - chunks `["Let's call", "for help", "while we clear", "the obstruction", "."]` · words `[w-call, w-help, w-obstruction]` · goal 2
  - why 「"while"로 부르는 일과 기도를 여는 일을 함께 해요. 풀리는지 보고 나서 부르면 늦어요.」
- **S8 · 10.4 · MEDIUM** · 지금 `Let's recheck the reading and stay close.`
  - 문제: [안전] 90까지 떨어졌는데 다섯 문장 어디에도 알리는 말이 없다
  - en `Let's recheck the reading and let anesthesia know now.`
  - ko 「수치를 다시 확인하고 지금 마취과에 알립시다.」
  - chunks `["Let's recheck", "the reading", "and let anesthesia know", "now", "."]` · words `[w-recheck, w-anesthesia]` · goal 1
  - why 「다시 재는 동안에도 알리는 일은 미루지 않아요.」
- **S9 · 11.3 · LOW** · 지금 `His pressure has been trending low for the last hour.`
  - 문제: 한 시간 동안 낮았는데 이제야 알린다는 말로도 들린다
  - en `His pressure has been trending low since I last checked.`
  - ko 「지난번 확인한 뒤로 혈압이 계속 낮아지고 있어요.」
  - chunks `["His pressure", "has been", "trending low", "since I last checked", "."]` · words `[w-pressure, w-low, w-check]` · goal 1
  - why 「"since I last checked"로 언제부터 낮아졌는지 알려요. 한 번의 값이 아니라 흐름이에요.」
- **S10 · 12.3 · LOW** · 지금 `Her Aldrete score meets discharge criteria today.`
  - 문제: 점수는 몇 분 사이에 바뀌므로 `today`가 어색하고, 새 tagline 뒤에서 12.1(아직 채워야 한다)과 부딪힌다. chunks도 `meets discharge / criteria today`로 끊겼다
  - en `Her Aldrete score meets discharge criteria now.`
  - ko 「이제 Aldrete 점수가 퇴실 기준을 충족해요.」
  - chunks `["Her Aldrete score", "meets", "discharge criteria", "now", "."]` · words `[w-aldrete, w-score, w-meet, w-discharge, w-criteria]` · goal 2
  - why 「점수가 지금 기준에 닿았다는 사실만 말해요. 퇴실 결정은 따로예요.」
- **S11 · 13.3 · MEDIUM** · 지금 `I know you're scared, but you're safe now.`
  - 문제: 원인을 보지 않고 안전하다고만 되풀이한다(13.0과 겹침)
  - en `I know you're scared — let me check your oxygen.`
  - ko 「무서우신 거 알아요 — 산소 수치부터 볼게요.」
  - chunks `["I know", "you're scared", "— let me check", "your oxygen", "."]` · words `[w-scared, w-check, w-oxygen]` · goal 1
  - why 「흥분은 산소가 모자라서 올 수도 있어요. 두려움을 알아준 뒤 산소부터 확인해요.」
- **S12 · 13.4 · MEDIUM** · 지금 `Let's take this one slow breath at a time.`
  - 문제: 13.2와 거의 같은 말이고, 통증을 묻는 말이 상황에 없다
  - en `Breathe slowly, and tell me if anything hurts.`
  - ko 「천천히 숨 쉬면서, 아픈 데가 있으면 말해 주세요.」
  - chunks `["Breathe slowly", ", and tell me", "if anything hurts", "."]` · words `[w-breathe, w-slow, w-hurt]` · goal 2
  - why 「통증도 흥분의 원인일 수 있어요. 함께 숨을 고르면서 짧게 물어요.」
- **S13 · 14.4 · HIGH** · 지금 `I'll update the team if she doesn't wake soon.`
  - 문제: [안전] 이미 예상보다 늦은데 「곧 깨지 않으면」으로 미룬다
  - en `I'll update anesthesia now — she's not waking up.`
  - ko 「지금 마취과에 알릴게요 — 깨어나지 않고 있어요.」
  - chunks `["I'll update", "anesthesia", "now", "— she's not waking up", "."]` · words `[w-update, w-anesthesia, w-wake]` · goal 2
  - why 「더 지켜보다 알리지 않고 지금 알려요. 본 것을 뒤에 한마디로 붙여요.」
- **S14 · 15.3 · MEDIUM** · 지금 `She's not breathing — start bagging her now.`
  - 문제: 15.0에서 학습자가 백을 짜기 시작했는데 상대에게 「시작하라」고 한다
  - en `She's still not breathing — I'll keep bagging her.`
  - ko 「아직 숨을 안 쉬어요 — 제가 계속 백을 짤게요.」
  - chunks `["She's still not breathing", "— I'll keep", "bagging her", "."]` · words `[w-breathe, w-keep, w-bag]` · goal 1
  - why 「환자 상태와 내가 맡은 일을 말하면, 동료는 나머지 일을 맡으면 된다는 걸 알아요.」
- **S15 · 15.4 · MEDIUM** · 지금 `Someone call anesthesia and bring the code cart.`
  - 문제: 달려온 동료가 한 명인데 `Someone`으로 부르고, 이름을 불러 맡기라는 swap과 반대로 가르친다
  - en `Can you call anesthesia and bring the code cart?`
  - ko 「마취과를 부르고 응급 카트를 가져와 주시겠어요?」
  - chunks `["Can you call", "anesthesia", "and bring", "the code cart", "?"]` · words `[w-call, w-anesthesia, w-bring, w-cart, w-code]` · goal 2
  - why 「앞에 있는 사람에게 바로 부탁하면 누가 할지 분명해요. 여럿이면 이름을 불러요.」
- **S16 · 16.3 · MEDIUM** · 지금 `I can't move air — let's apply positive pressure.`
  - 문제: 새 tagline에서 백과 마스크를 든 사람은 상대인데 `I can't move air`라고 한다
  - en `She's not moving any air — let's apply positive pressure.`
  - ko 「공기가 전혀 안 통해요 — 양압을 걸어 봅시다.」
  - chunks `["She's not moving", "any air", "— let's apply", "positive pressure", "."]` · words `[w-apply, w-positive]` · goal 1
  - why 「공기가 안 통한다는 것을 먼저 말하고, 마스크를 든 동료와 함께 할 일을 말해요.」
- **S17 · 18.4 · MEDIUM** · 지금 `Let's give the naloxone and keep bagging him.`
  - 문제: [범위] 날록손의 근거(처방·프로토콜)가 없고, 환기보다 약을 먼저 말한다(F2·F3)
  - en `Keep bagging him while we give the ordered naloxone.`
  - ko 「처방된 날록손을 주는 동안 계속 백을 짜 주세요.」
  - chunks `["Keep bagging him", "while", "we give", "the ordered naloxone", "."]` · words `[w-keep, w-bag, w-give, w-naloxone]` · goal 2
  - why 「약을 주는 동안에도 환기를 멈추지 않아요. 날록손은 처방된 것을 줘요.」
- **S18 · 20.4 · MEDIUM** · 지금 `Let's start fluids and call for backup right away.`
  - 문제: 수액을 호출보다 먼저 말하고 처방 근거가 없다(새 20.1과 순서가 반대)
  - en `Let's call for backup and start the ordered fluids.`
  - ko 「지원을 요청하고 처방된 수액을 시작합시다.」
  - chunks `["Let's call", "for backup", "and start", "the ordered fluids", "."]` · words `[w-start, w-fluid, w-call, w-backup]` · goal 2
  - why 「부르기를 먼저 말해요. 수액은 처방된 것을 시작해요.」

**en은 두고 ko나 words만 고치는 문장**

| 번호 | 심각도 | 문장 | 필드 | 지금 | 고칠 값 | 까닭 |
|---|---|---|---|---|---|---|
| S19 | LOW | 1.3 | ko | 양쪽 호흡음이 동일해요. | 양쪽 호흡음이 같아요. | 「동일」은 입말로 딱딱하다 |
| S20 | MEDIUM | 19.4 | ko | 지금 상황을 격상하고 지원을 요청합시다. | 지금 상급자에게도 알리고 지원을 요청합시다. | 19.2와 같은 말로 맞춘다 |

18.3은 words만 바뀐다(C1). 20.1의 words에는 `w-start`를 더한다(§8-1).

**읽고 그대로 두는 문장:** 0.3·0.4·1.4·2.3·3.3·3.4·4.3·4.4·5.4·7.4·8.4·9.3·10.3·11.4·12.4·14.3·16.4·17.3·17.4·18.3·19.3·20.3. 이 가운데 3.4(↔3.2)·4.4(↔4.1)·14.3(↔14.1)·16.4(↔16.1)·17.3(↔17.0)·20.3(↔20.0)은 keyPhrase와 비슷하지만 틀린 말은 아니어서 둔다.

### 5-2. keyPhrase 문장의 ko만

en은 그대로 두고 ko만 고친다(결정 없이 가능). 고치면 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓴다.

| 문장 | 지금 ko | 고칠 ko | 까닭 |
|---|---|---|---|
| 3.2 | 변화가 있으면 바로 표시할게요. | 변화가 있으면 바로 알릴게요. | 여기서 `flag`는 표를 남기는 것이 아니라 바로 알리는 것이다. 단어 w-flag의 ko도 함께 고친다(§3) |
| 6.0 | 호흡수가 떨어지고 있어요 — 지금 여덟이에요. | 호흡수가 떨어지고 있어요 — 지금 분당 8회예요. | 수치에 단위가 없어 어색하다 |
| 19.2 | 마취팀을 부르고 즉시 상황을 격상하세요. | 마취과를 부르고 바로 상급자에게도 알리세요. | `escalate`는 윗선에 올려 도움을 넓히는 일이다. 「상황을 격상」은 병원에서 쓰지 않는 말이다 |
| 20.0 | 혈압이 급격히 떨어졌어요 — 허탈에 빠지고 있어요. | 혈압이 급격히 떨어졌어요 — 순환 허탈이 오고 있어요. | 「허탈에 빠지다」는 기운이 빠진 마음으로 읽힌다 |
| 1.2(약) | 기도를 열어 두게 머리 자세를 바꿔 봅시다. | 기도가 계속 열려 있게 머리 자세를 바꿔 봅시다. | `keep it open`의 뜻을 살린다 |
| 7.2 | 마취팀에 알리고 면밀히 관찰합시다. | 마취과에 알리고 면밀히 관찰합시다. | `anesthesia`가 부서를 가리키므로 「마취과」로 맞춘다(2단계에서 더함) |
| 15.1 | 마취팀을 부르고 기도 카트를 가져오세요. | 마취과를 부르고 기도 카트를 가져오세요. | `anesthesia`가 부서를 가리키므로 「마취과」로 맞춘다(2단계에서 더함) |
| 16.1 | 마취팀을 부르고 투약을 준비하세요. | 마취과를 부르고 투약을 준비하세요. | `anesthesia`가 부서를 가리키므로 「마취과」로 맞춘다(2단계에서 더함) |
| 17.2 | 마취팀을 부르고 삽관 키트를 준비하세요. | 마취과를 부르고 삽관 키트를 준비하세요. | `anesthesia`가 부서를 가리키므로 「마취과」로 맞춘다(2단계에서 더함) |

en을 바꾸는 9문장의 새 ko는 §9-2에 있다. 다만 **11.2의 새 ko는 「나아지지 않을 수 있으니 지금 마취과에 알릴게요.」**로 한다(§9-2에는 「마취팀」으로 적혀 있다). 16.0은 en이 바뀌므로 이 표에서 뺐다. 새 ko는 「후두경련 같아요 — 지금 양압을 걸어 주세요.」다. keyPhrase에는 `draw up`과 `code cart`가 없다.

### 5-3. 변경 목록(`changes-or-pacu-emergence.yaml`) 판정

46건(sentence 24, word-remove 12, word 9, word-add 1)을 base와 대조했다. 목록에 빠진 변경도, 목록에만 있고 실제로는 없는 변경도 0건이다. 모두 타당하다. 저작자가 함께 고친 ko 가운데 w-collapse만 다시 고친다(§3).

### 5-4. why — 넣을 문구

keyPhrase 가운데 why를 고치는 문장이다. 「새 en」은 요청서의 값으로 바꾸면 반드시 함께 바꾼다. 비keyPhrase의 why는 §5-1에 있다. 15.2·17.1·5.2는 지금 why에 조건이 이미 있어 그대로 둔다.

| 번호 | 심각도 | 문장 | 고칠 why | 까닭 |
|---|---|---|---|---|
| Y1 | LOW | 0.0 | 장소를 먼저, 수술 소식을 뒤에 둬요. "went well"은 인계에서 문제가 없었다고 들었을 때 하는 말이에요. | 조건을 보탬(§9-2 K8) |
| Y2 | MEDIUM | 2.2 | 숨이 안 쉬어진다는 말에는 괜찮다고 하기 전에 먼저 확인하겠다고 답해요. | 새 en |
| Y3 | LOW | 3.0 | 간격을 정해 말해야 팀이 같은 박자로 봐요. 5분은 막 도착했을 때의 예이고, 그 뒤는 기관 기준을 따라요. | 조건을 보탬(K10) |
| Y4 | LOW | 3.2 | "flag"는 표시만 남기는 게 아니라 짚어서 알린다는 말이에요. "right away"로 모아 두지 않겠다고 약속해요. | ko·카드와 맞춘다 |
| Y5 | MEDIUM | 4.1 | 오심 약이 이미 처방돼 있을 때 하는 말이에요. 처방과 앞서 준 약을 먼저 확인해요. | why는 「확인 뒤 도와드리겠다」인데 문장은 「지금 바로 드릴 수 있다」이다 |
| Y6 | LOW | 5.0 | "all done"을 먼저 말하면 끝났는지부터 궁금한 환자에게 바로 답이 돼요. "went well"은 인계에서 들은 대로 말해요. | 조건을 보탬(K9) |
| Y7 | LOW | 5.1 | 장소와 요일을 함께 말하면 흐릿한 시간 감각을 잡아 줘요. 요일과 시간은 그날에 맞춰 바꿔 말해요. | 조건을 보탬(K12) |
| Y8 | MEDIUM | 6.2 | "in case"는 나빠지기 전에 갖춰 둔다는 말이에요. 쓸지와 용량은 오더나 프로토콜을 따르고, 마취과는 지금 불러요. | 새 en |
| Y9 | LOW | 7.1 | "may be"는 진단을 단정하지 않고 가능성을 전하는 말이에요. 확인과 처치는 마취과가 정해요. | 조건을 보탬(K14) |
| Y10 | MEDIUM | 8.2 | 떨림에 약을 쓸지는 오더를 따르는 일이라, 환자에게는 여쭤보겠다고 말해요. | 새 en |
| Y11 | MEDIUM | 9.2 | 필요해지기 전에 손 닿는 곳에 두자는 말이에요. 구역반사가 있으면 넣지 않으니 반사부터 확인해요. | 새 en |
| Y12 | LOW | 10.2 | "the trend"는 한 번의 값보다 방향을 보라는 말이에요. 계속 내려가면 지켜보기만 하지 않고 바로 알려요. | 알린다는 말이 없다 |
| Y13 | MEDIUM | 11.2 | 낮은 심박수와 혈압은 나아지는지 보고 나서가 아니라 지금 알려요. | 새 en |
| Y14 | MEDIUM | 12.2 | 다섯 항목 가운데 셋이에요. 의식과 산소포화도까지 매겨야 점수가 완성돼요. | [사실] 「평가한 세 영역… 빠지는 게 없게」는 틀리다. 항목은 다섯이다(F9) |
| Y15 | LOW | 14.1 | "or other causes"로 가능성을 열어 둬요. 남은 마취제는 투약 기록을 보고 마취과에 물어요. | 조건을 보탬(K17) |
| Y16 | MEDIUM | 16.0 | "I think"로 짐작임을 밝히고 할 일을 바로 말해요. 꼭 맞는 마스크로 산소를 주며 압을 걸고, 세게 짜지는 않아요. | 새 en |
| Y17 | LOW | 16.1 | 약과 용량은 마취과가 정해요. "prep for"는 오면 바로 줄 수 있게 물품을 갖춰 두라는 말이에요. | 조건을 보탬(K20) |
| Y18 | MEDIUM | 17.0 | 기도를 못 지키는 것과 산소 저하를 함께 말하면, 왜 마취과를 불러야 하는지 바로 전해져요. | 상대가 의사일 때의 말(「판단의 근거를 건네요」)이다 |
| Y19 | MEDIUM | 18.0 | 본 것("stopped breathing")을 먼저 말하고, 언제부터인지를 뒤에 붙여요. | 새 en |
| Y20 | MEDIUM | 18.1 | 호출을 먼저 말해 약 때문에 도움이 늦어지지 않게 해요. 날록손은 오더나 프로토콜에 따라 줘요. | 새 en |
| Y21 | LOW | 18.2 | "until he responds"로 멈추는 때를 정해 둬요. 여기서는 스스로 충분히 숨 쉬는 것을 말해요. | 조건을 보탬(K24) |
| Y22 | MEDIUM | 19.1 | 흔한 원인 셋이에요. 산소부터 확인하고, 남은 약은 투약 기록을 보고 마취과에 물어요. | [사실] 「빠지는 원인이 없게」는 지나치다. 원인은 이보다 많고(F13), 남은 약은 간호사가 재는 것이 아니다 |
| Y23 | MEDIUM | 20.1 | 부르기가 먼저예요. "call the code"는 병원 응급팀을 부르는 말이고, 수액은 오더나 프로토콜을 따라요. | 새 en |

---

## 6. 저작자 메모 판정

| 메모 | 판정 |
|---|---|
| A·B: 상대에게 내리는 지시이거나 상대가 이미 하는 일(9.2·10.2·15.0·15.1·16.x·17.2·18.x·19.2·20.1) | 요청서의 seed 값(결정 5)으로 풀린다 |
| A·B: X.0이 tagline을 되풀이 | 새 tagline으로 풀린다. order 첫 줄에 남은 어긋남은 §4-4 |
| A·B: 도움·보고를 조건이나 시간으로 미룸 | 6.2·11.2는 요청서, 6.3·6.4·9.4·14.4는 §5-1. 10.4도 더했다 |
| A·B: 확인 전 안심 | 2.2는 요청서, 5.3·8.3·13.3은 §5-1, 0.0·5.0은 why(Y 표). 0.2·13.0의 `You're safe`는 겁먹은 환자에게 장소와 함께 알리는 말이라 둔다 |
| A·B: 약을 간호사가 정하는 말 | 8.2·18.1은 요청서, 18.4는 §5-1. 4.1은 why로 보완하고, 4.4는 지금 why에 「오더를 확인한 뒤」가 있어 둔다 |
| A: `flag`의 ko, 15.4의 「코드 카트」 | 동의. §3과 §5-1에서 고친다 |
| B: 오답 둘이 모두 사실문인 23문장, 모양 단서 | 검토 B의 몫이다. 고친 문장은 오답을 새로 쓰므로 수가 달라진다 |

## 7. 표 — 품사가 다른 오답, 정답으로도 맞는 오답

| 갈래 | 자리 | 고칠 곳 |
|---|---|---|
| distractorsEn의 품사가 다름 | w-discharge(`disconnect`·`disclose`는 동사) | §3 |
| 소리가 같아 정답이 둘 | w-oral(`aural`) | §3 |
| 뜻이 가까움 | w-flag(`page`) | §3 |
| 새 ko와 같은 뜻이 되는 distractorsKo | 2.2 「호흡이 어떤지 살필게요.」, 8.2 「떨림에 쓸 약이 있는지 물어볼게요.」·「약을 써도 되는지 마취과에 물을게요.」 | §8-2(검토 B) |
| 앞 절이 새 정답과 같은 distractorsKo | 16.0 「후두경련이에요 — 양압 마스크를 맞추세요.」, 18.0 「마약성 진통제로 숨이 멈췄어요 — 마스크를 잡으세요.」 | §8-2(검토 B) |

## 8. 기계적 전수 확인 결과

### 8-1. 지금 상태와 교체 뒤 상태

| 확인 | 지금 | 고칠 값을 모두 적용한 사본 |
|---|---|---|
| 변경 목록과 base의 차이 | 불일치 0 | 새 변경을 목록에 더해야 한다(아래) |
| 쓰임이 0인 단어, 은행에 없는 태그 | 0 | 0 |
| 상황마다 다른 단어 8개 이상(V3) | 통과 | 통과 |
| goal 1·2가 모두 있음 | 통과 | 통과(13.4가 2, 13.3이 1로 그대로) |
| chunks(V5·V8·V9), 단어·뉘앙스·order 검사 | 통과 | 실패 0 |
| 같은 ko를 쓰는 카드 | 0쌍 | 0쌍 |
| 문장에 나오지만 태그하지 않은 은행 단어 | 18.3의 `respiratory`(C1), 20.1의 `start` | 0. 검사 함수가 짚는 나머지는 뜻이 다르다: 6.3 `open`(카드는 눈을 뜨다), 9.4 `clear`(카드는 형용사), 11.3 `trending`(카드는 명사 `trend`), 16.0·16.3 `pressure`(카드는 혈압). 7.3·12.3·15.3의 `here`와 10.4의 `ready`는 다른 낱말을 잘못 짚은 것이다 |

**단어를 지우거나 더하기:** 지울 카드는 w-eight 하나(LOW)이고, 더할 카드는 없다. 저작 A가 이미 지운 w-go는 0.0·5.0을 유지하므로 그대로 지운 채 둔다.

**교체 데이터(`wip/kp-2026-12-22b/or/`)와의 대조:** keyPhrase 20문장의 en·ko·chunks·words와 새 tagline 15개를 기계로 견줬다. 다른 것은 셋이다. ① 11.2의 ko는 데이터에 「마취팀」으로 있다. 「마취과」로 고친다. ② keyPhrase ko 아홉(§5-2)은 데이터에 없다. ③ 20.1의 words에 `w-start`를 더한다(LOW, 문장에 `start`가 나온다).

**변경 목록에 더할 것:** 요청서의 keyPhrase en 9문장과 chunks 11문장, §5-1의 18문장과 ko 2문장, §5-2의 ko, 18.3·6.0·20.1의 words, 카드 w-rate, w-take, w-flag, w-update, w-escalate, w-collapse, w-anesthesia, w-vital, w-equal, w-apply, w-bagmask의 en·ko·ipa, §3-2의 example 25장, w-eight 삭제.

### 8-2. 검토 B에 넘김

- **정답이 둘이 되는 오답(HIGH):** 2.2 하나, 8.2 둘(§7). 교체할 때 반드시 새로 쓴다.
- **검사기가 멈추는 칸:** 1.2(오답 길이), 2.2(오답 길이), 5.3(오답 길이), 6.4(오답 길이), 8.2(오답 길이), 9.2(오답 길이), 9.4(오답 길이), 10.4(오답 길이), 11.2(오답 길이), 11.3(오답 길이), 13.4(빈칸·오답 길이), 14.4(빈칸·오답 길이), 16.3(오답 길이), 18.0(오답 길이), 18.1(오답 길이), 18.4(오답 길이).
- **「마취팀」이 남은 distractorsKo:** 7.2 둘, 15.1, 15.4, 16.1, 17.2, 19.2. 정답만 「마취과」로 바꾸면 낱말만 보고 고를 수 있다.
- **tag를 다시 볼 문장:** 3.2 「변화 표시」, 13.3 「두려움 인정」, 13.4 「한 호흡씩」, 14.4 「팀 보고」, 15.3 「백 환기 지시」(이제 학습자가 짠다), 15.4 「코드 카트 요청」(응급 카트), 19.2 「즉시 격상」.
- **chunks를 다시 자른 keyPhrase 11문장:** decoy가 새 조각과 꼴이 맞는지 본다. 검사기 지적은 없다.

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

> 1단계에서 쓴 절이다. 결정 값은 `prompts/batch15/owner-decisions.md`가 우선한다. 2단계에서 달라진 것: ① 16.0(K19)은 유지가 아니라 **바꾸기**다(§10). ② 「K8과 K9를 둘 다 바꾸면 w-go를 지운다」는 낡았다. 저작 A가 w-go를 쉬운 말로 이미 지웠다. ③ §9-6에 넘긴 것은 모두 판정했다(§4-4·§5-1·§8-2). ④ 11.2의 새 ko는 아래 표가 아니라 §5-2 끝의 값(「마취과」)을 쓴다.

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

---

## 10. 요청서에 없는 keyPhrase·seed 제안

**16.0은 요청서의 값에 동의한다.** 1단계에서는 유지를 권했지만(§9-2 K19), 요청서가 우선이다. 새 tagline이 「무엇이 문제냐」고 물어 `I think`가 답으로 이어지고, 할 일을 같은 문장에서 바로 말하므로 늦어지지 않는다. chunks와 words는 함수를 통과했고, ko 「후두경련 같아요 — 지금 양압을 걸어 주세요.」도 맞다. order 16 첫 줄도 같은 말투로 맞췄다(O 표).

아래 둘은 **반영하지 않았다.** 결과 검토의 「정할 것」에 올릴지 고르면 된다. 받지 않아도 이 문서의 다른 값은 그대로 쓸 수 있다.

| 자리 | 지금 값 | 제안 값 | 이유 | 단점 |
|---|---|---|---|---|
| seed 13 goals 1(약) | 각성 흥분을 인지하고 안전을 확보한다 | 각성 흥분을 인지하고 산소와 통증부터 확인한다 | 새 13.3·13.4와 order가 산소와 통증을 묻는데 목표에는 없다(F12·F18) | keyPhrase 셋은 모두 안심시키는 말이라 목표와 덜 맞는다. 「안전」이 목표에서 빠진다 |
| seed 7 goals 2(약) | 근력을 사정하고 마취팀에 보고한다 | 근력을 사정하고 마취과에 보고한다 | 문장과 카드가 모두 「마취과」로 바뀌어 이 한 곳만 남는다 | 정본 다른 주제의 seed에도 「마취팀」이 많아, 여기만 고치면 전체가 맞춰지지는 않는다 |

## 11. 종합

요청서의 권고 값을 모두 받은 상태로 읽었다. 단어와 뉘앙스는 대체로 좋고, 고칠 것은 **비keyPhrase 문장**과 **새 tagline에 맞지 않는 order**에 몰려 있다. HIGH를 고치고 검토 B가 새 오답을 쓴 뒤 검사기를 다시 돌리면 교체할 수 있다.

| 갈래 | HIGH | MEDIUM | LOW | 합계 |
|---|---|---|---|---|
| 단어(§3) | 0 | 10 | 20 | 30 |
| 뉘앙스(§4-1) | 0 | 4 | 2 | 6 |
| context(§4-2) | 0 | 1 | 3 | 4 |
| order(§4-4) | 3 | 11 | 4 | 18 |
| 문장(§5-1) | 4 | 13 | 3 | 20 |
| why(§5-4) | 0 | 13 | 10 | 23 |
| **합계** | 7 | 52 | 42 | 101 |

CRITICAL은 없다. keyPhrase ko 9(§5-2), 예문을 가는 카드(§3-2), 검토 B에 넘긴 것(§8-2), §10의 제안 둘은 이 표에 넣지 않았다.
