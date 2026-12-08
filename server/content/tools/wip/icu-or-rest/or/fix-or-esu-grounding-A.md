# or-esu-grounding — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-esu-grounding.yaml`(A·B 합본). 단어 217(base 232에서 15개 삭제), 상황 21(문장 126, keyPhrase 63), 뉘앙스 63(slider 21 · context 21 · swap 21 · pair 0 · reel 0).
검사기는 이미 통과했다(keyPhrase 63/63, 변경 목록 63건). 검사기 함수를 직접 불러도 0건이다(`_reviewA_or-esu-grounding_vcheck.py`). 아래에는 기계가 보지 못하는 것만 적었다. 대상 파일·정본·`in-or-esu-grounding.json`은 수정하지 않았다. 확인용 스크립트는 `_reviewA_or-esu-grounding_*.py`(덤프 `_dump`, 뉘앙스 보기 `_nu`, 기계 확인 `_checks`, 검사기 직접 호출 `_vcheck`, 대안 문장·chunks 검증 `_alt`, 품사 표 대안의 길이·불쾌 낱말 `_pos`, 제안 tagline과 같은 상황 문장·order·뉘앙스 대조 `_tagwrong`)로만 만들었고, 출력은 같은 이름의 `.txt`에 있다.

표시:
- **[안전]** 학습자가 그대로 따라 하면 실무에서 문제가 되는 것.
- **[범위]** 간호사 업무 범위 밖. 이 주제에서는 출력 설정(집도의), 심박동기·ICD 관리(자석·재프로그래밍·치료 기능 정지 — 마취과와 장치 담당 팀), 산소 농도(마취과), 화상 처치·협진(의사)이 간호사 몫이 아니다. 간호사는 알리고, 묻고, 준비하고, 복창한다. 위기에서 멈추기·알리기·도움 요청은 누구나 한다. 또 **상대가 그 장면에서 할 수 있는 일인지**도 이 표시로 적었다(스크럽한 테크는 비멸균 본체·패드·피부를 만지지 않고, 비멸균 순회간호사는 멸균 필드의 전극봉·holster·흡인구를 잡지 않는다).
- **[사실]** 지침·제조사 원문과 다른 것.
- **★** 꼭 바꿀 것. **(중)** 바꾸기를 권함. **(약)** 바꾸면 좋지만 두어도 학습이 틀어지지 않는 것.

문장의 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓴다**. 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`와 order 줄도 함께 맞춘다.

## 0. 판정 기준과 원문 대조(조회일 2026-12-07)

확인 수준:
- **원문 확인** 지침·기관·제조사 문서 원문(PDF·웹)을 직접 읽었다. PDF는 `pdftotext`로 텍스트를 뽑아 읽었다.
- **2차 자료** 학회 요약·교육 자료·검색 결과 요약으로만 확인했다. AORN 전기수술 지침 본문은 유료이고, AORN 정책 문서(공개 PDF)는 직접 열면 404였다. ASA 2020 CIED 권고 본문(pubs.asahq.org)과 3M IFU(multimedia.3m.com)는 403으로 열지 못했다.
- **확인 못 함** 근거를 찾지 못했다. **오류로 단정하지 않고**, 유지하거나 B에게 확인을 넘긴다.

| # | 사실 | 판정에 쓴 내용 | 출처(URL) | 확인 수준 |
|---|---|---|---|---|
| F1 | ASA 수술실 화재 예방·관리 실무 권고(Anesthesiology 2013;118:271–90) | 조기 경고 신호는 "Unexpected flash, flame, smoke or heat, unusual sounds … or odors" — 보이면 **수술을 멈추고 평가를 부른다**. 기도 밖 화재: 모든 기도 가스 흐름을 멈추고, 드레이프와 타는 물질을 치우고, 식염수로 끈다. **산소 공급은 마취과 의사가 조절한다**(산소 농도를 낮추는 일은 마취과 몫). 인화성 소독액은 드레이프 전에 마르게 한다. 팀원마다 미리 맡은 일이 있다. 화재 장비는 즉시 쓸 수 있게 둔다. | https://www.asahq.org/~/media/sites/asahq/files/public/resources/standards-guidelines/practice-advisory-for-the-prevention-and-management-of-operating-room-fires.pdf | 원문 확인 |
| F2 | HRS/ASA 2011 전문가 합의(주술기 CIED 관리) 요약본, Crossley GH et al., Heart Rhythm 2011;8:e1(doi 10.1016/j.hrthm.2011.05.010) | **CIED 팀이 수술 팀에 처방(prescription)을 주고**, 수술 팀은 마취과 의사와 집도의다. 양극 전기수술은 장치에 직접 대지 않으면 EMI를 일으키지 않는다. **가능하면 양극을 쓰고, 단극은 5초 이하로 끊어 쓴다**. 귀환 전극은 전류 경로가 CIED를 지나지 않게 둔다. 자석은 ICD 감지를 멈추지만 ICD의 심박 조율을 비동기로 바꾸지 않는다. 자석은 즉시 쓸 수 있게 둔다. "External defibrillation equipment is required … immediately available", "Some patients may need to have pads placed prophylactically". 배꼽 위에서 단극을 쓰면 ICD 감지를 끄는 것을 권한다. | https://anesth.utmb.edu/Residents/Joint_Commission/HRS%20Pacemaker%20guidelines.pdf | 원문 확인 |
| F3 | MHRA "Electrosurgery – top tips"(영국 의약품규제청, 2015-11) | 귀환 전극은 깨끗하고 마르고 털 없는 피부에. **흉터·금속 이식물에 대한 위치를 확인**. 활성 전극은 쓰지 않을 때 절연 quiver(holster)에. 귀환 전극을 뗄 때 밑의 피부를 확인. 심박동기는 전문가 확인이 필요할 수 있음. 연기 배출기 사용. 사고는 보고. | https://assets.publishing.service.gov.uk/media/5a80b93840f0b62305b8cc9a/Electrosurgery_top_tips_Nov_15__2_.pdf | 원문 확인 |
| F4 | CONMED 임상 보고서 "Dispersive Electrode Placement"(2004, AORN 2004 권고 인용) | 깨끗하고 마른 피부, **크고 혈류가 좋은 근육 위, 수술 쪽, 수술 부위 가까이**. 뼈 돌출부·털 많은 피부·흉터·금속 이식물·문신 위, 지혈대 먼 쪽은 피한다. 들뜸·틈·습기 없이 고르게 붙인다. 25 lb 미만 환자는 소아용 패드. (CONMED 문서 자체는 원문이고, 그 안의 AORN 내용은 재인용이다.) | https://www.conmed.com/-/media/conmed/documents/clinical/dispersiveelectrodeplacement_clinicalreport.ashx | 원문 확인(AORN 부분은 재인용) |
| F5 | Solventum(3M) Universal Electrosurgical Pads 안내서(2026) | 혈관이 잘 발달한 근육 면에 둔다. 흉터·뼈 돌출부·이식물·심박동기·과다한 털·액체가 고일 수 있는 피부는 위치를 제한할 수 있다. 범용 패드는 "can be used on any sized patient (including infants) when used in full accordance with the Instructions for Use". | https://assets.solventum.com/is/content/mmmspinco/msd-electrosurgical-pads-brochure-us-en_gbl-pdfapdf | 원문 확인 |
| F6 | Medtronic Valleylab PolyHesive 귀환 전극 제품 페이지 | 패드 종류를 체중으로 나눈다: "infant (less than 30 lbs.), and neonatal (less than 6 lbs.)". REM(접촉 감시)은 접촉 이상이면 발생기를 멈춘다. | https://www.medtronic.com/en-us/healthcare-professionals/products/surgical-energy/electrosurgical-instruments/electrodes/valleylab-polyhesive-corded-patient-return-electrode.html | 원문 확인 |
| F7 | FDA 의료인 서한 "Safe Use of Megadyne Mega 2000 and Mega Soft Patient Return Electrodes"(2024-07-31, 2025-03 갱신) | 라벨의 체중 범위와 별개로 **12세 이상에만** 쓰라고 권고. 화상 보고가 있었고 MedWatch로 보고하라고 한다. → 소아 패드 선택은 **제조사·기관 기준(체중·나이)**을 따른다는 뜻이고, 기전은 이 서한에 없다. | https://www.fda.gov/medical-devices/letters-health-care-providers/safe-use-megadyne-mega-2000-and-mega-soft-patient-return-electrodes-letter-health-care-providers | 원문 확인 |
| F8 | ASA 2020 주술기 CIED 관리 실무 권고(Apfelbaum et al., Anesthesiology 2020;132:225–252) | 가능하면 단극 대신 양극, 단극은 짧고 불규칙하게 끊어 가장 낮은 에너지로. ICD 위의 자석은 감지를 멈추고, 심박동기 위의 자석은 비동기 조율을 만든다. 결정은 마취과·장치 팀 몫. | https://nysora.com/anesthesia/cardiac-implantable-electronic-devices/ (pubs.asahq.org 본문은 열지 못함; APSF·Guideline Central 요약 검색 결과도 함께 봄) | 2차 자료 |
| F9 | 3M 귀환 전극 사용 설명서(IFU) | "Do not reposition Universal Pad after initial application. If patient is repositioned, confirm full pad-to-skin contact…". 소아용 1182 패드는 15 kg 이하. | (multimedia.3m.com IFU는 403, 검색 결과 요약으로만 봄) | 2차 자료 |
| F10 | AORN 전기수술 안전 권고를 옮긴 기관 정책 문서 | 최종 체위를 잡은 뒤 패드를 붙이고, 체위를 바꾸면 접촉을 확인하고 필요하면 새 패드를 쓴다. 금속 위는 피한다. 과다한 털은 **클리퍼로 자른다**(면도기 아님). | (AORN 정책 PDF는 직접 열면 404, 검색 결과 요약으로만 봄) | 2차 자료 |
| F11 | FDA 수술 화재 예방 권고 | 알코올 소독액은 마르게 하고 고이지 않게. 쓰지 않는 활성 기기는 환자·드레이프에서 떨어진 곳(holster)에. 화재가 나면 점화원을 먼저 멈춘다. | (fda.gov 수술 화재 안내, 검색 결과 요약으로만 봄) | 2차 자료 |
| F12 | 교육 자료·특허 문헌의 전류 밀도 설명 | 털은 면도기가 아니라 클리퍼. 접촉 면적이 줄면 전류 밀도가 커진다(패드가 들뜨거나 일부만 닿으면 화상). 근육은 뼈·지방·흉터보다 전도가 좋다. | (검색 결과 요약) | 2차 자료 |
| F13 | 성인 패드를 소아에게 쓰면 "전류가 몰린다"는 기전 | 찾지 못했다. F4·F6·F9는 **체중으로 패드를 고르라**고만 하고, F5는 범용 패드가 영아에게도 쓰일 수 있다고 한다. 큰 패드가 작은 몸에서 들뜨거나 일부만 닿으면 접촉 면적이 줄어 위험하다는 설명은 F12의 일반 원리에서 끌어낸 추론이다. | — | 확인 못 함 |
| F14 | AORN 2020/2021 전기수술 지침 본문, 연기 배출 흡인구 2인치 거리 | 본문을 읽지 못했다. | — | 확인 못 함 |

**판정 기준(이 주제):**
- **역할 경계.** 출력값은 집도의가 정하고 간호사는 맞추고 복창한다. 심박동기·ICD의 자석·재프로그래밍·치료 기능 정지는 CIED 팀의 처방을 받아 마취과가 정한다(F2·F8). 간호사는 장치가 있다고 알리고, 어떻게 할지 묻고, 자석·외부 제세동 패드를 준비한다. 산소 농도는 마취과 몫(F1). 화상 처치·협진은 의사 몫, 간호사는 기록·보고한다(F3·F7).
- **상대가 할 수 있는 일.** 스크럽한 테크는 비멸균 본체의 흡입력·전원·패드·피부·소화기를 만지지 않는다. 비멸균 순회간호사는 멸균 전극봉·holster·흡인구를 잡지 않는다.
- **패드 위치.** 깨끗하고 마른, 털을 자른 피부의 큰 근육 위, 수술 부위 가까이, 뼈·흉터·금속·털을 피한다(F3·F4·F5, 원문). 체위를 바꾸면 접촉을 확인하고 들뜨거나 밀린 패드는 새것으로 바꾼다(F9·F10, 2차).
- **소아 패드.** 체중(제조사마다 다름)·나이 기준으로 고른다(F4·F6·F7 원문). "성인 패드가 전류를 몰리게 한다"는 기전은 **확인 못 함**(F13)이라 오류로 단정하지 않는다.
- **CIED.** 가능하면 양극, 단극은 짧게 끊어(F2 원문). 자석·외부 제세동 패드는 바로 쓸 수 있게(F2 원문). 결정은 마취과·CIED 팀(F2 원문, F8 2차).
- **화재 신호.** 연기·냄새가 나면 멈추고 알린다(F1). 산소는 마취과가 끈다(F1). 식염수로 끈다(F1).
- 2차 자료나 확인 못 함에만 기대는 판정(13.0 clip, 14.2 교체, 6.0·7.1 전도·금속, 15.2 사진)에는 **[사실]을 붙이지 않는다**. 모두 2차 자료와 맞아 유지한다.

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 3 | 소리·철자가 닮은 말로 골랐다. 그러나 **정답으로도 맞는 오답이 4개(★)**(alternate `alternative`, incident `accident`, seat `sit`, alarm `alert`)와 (중) 4개(setting `setup`, bump `pump`, normal `nominal`, holster `holder`)다. **품사가 다른 오답이 84단어에 걸쳐 115개**다(§7-1). 철자가 틀리거나 드문 말이 여섯(nozzel·pastemaker·prothesis·dray·distinguisher, dye는 품사 다름) |
| 2 distractorsKo·다른 뜻 | 3 | **정답으로 읽히는 오답 2개(★)**(case `환자`, pass `이상 없다`), 뜻이 가까운 오답 (중) 2·(약) 5, 정답 단어의 다른 뜻을 쓴 오답 4개(turn 2, switch 1, return 1). far 오답은 품사가 다르다(부사). 길이 위반은 없다 |
| 3 cue | 4 | 정답 영어 노출 0. **ko를 되풀이한 cue 13개**(bone·well·evenly·unit·right·size·wet·nick·short·worse·therapy·extent·secure). ko 자체가 문장 뜻과 어긋난 단어 3개(clip `깎다`, practical `실용적인`, fresh `신선한`) |
| 4 chips·decoyChips | 3 | 다른 경로로 정답을 만드는 조합 0. 그러나 **decoyChips에 문자열 `True`가 2개(★, YAML 불리언 버그)**, 낮잡는 말 `cow` 2개(약) |
| 5 뉘앙스 사실 | 4 | 원문과 다른 사실은 없다. slider 9 why·context 9 어색한 장면이 **확인 못 한 기전**(성인 패드가 아이에게 전류를 몰리게 함)을 말한다(약). swap 11 정답·context 11 맞는 장면은 학습자가 모드를 **제안**해 범위를 넘는다(★[범위]) |
| 6 뉘앙스 설계 | 3 | **swap 11이 slider 11과 정면으로 반대로 가르친다.** 오답이 같은 상황 학습자 문장과 거의 같은 slider 4개(0·3·14·15), cue와 정답이 어긋난 slider 3개(4·5·6, 6은 화살표도 거꾸로), why가 오답을 맞다고 인정한 slider 2개(3·5). context 1 어색한 장면은 내용이 다르다. 정답 위치 분포(6/8/7·7/7/7·7/7/7)와 context word 21/21, swap before 21/21은 좋다 |
| 7 결정 11 | 4 | 변경 63건(삭제 15·ko 12·문장 태그 36)은 모두 타당하다. 놓친 것: clip·practical·fresh의 ko(W19~W21), 13.2에서 다른 뜻에 붙은 w-prep 태그(W27). 결정 11에서 바꾼 damage `훼손`·area `구역`은 몸·조직에 어색하다(약) |

**seed(§9-1): 21상황 모두 고칠 것.** 7상황(1·5·9·11·12·13·17)은 tagline이 학습자 문장 X.3과 같은 문자열이고, 나머지 14상황도 tagline이 학습자가 할 지시·판단·보고를 먼저 한다. 상대의 말투·성격(personality·speakingStyle)이 학습자 몫을 상대에게 주는 곳이 여러 곳(1·3·4·5·7·8·13·15·18·20). keyPhrase가 상대의 목소리인 곳((가))은 약하게 둘(3·12, 상대가 생체의공 담당자). 상황 1은 keyPhrase의 청자가 집도의라 상대를 집도의로 바꾸는 선택 C를 권한다.

---

## 2. 사실 오류·심각한 문제

1. **★ decoyChips에 `True`가 들어갔다(데이터 버그).** w-incision `decoyChips: ['True','ce']`, w-incident `['True','cod']`. 저작 파일에서 따옴표 없이 쓴 `on`을 YAML이 불리언으로 읽어 문자열 `True`가 됐다. 학습자 화면에 `True` 조각이 나온다. 검사기(V11)는 이 경우를 잡지 못한다. → W1.
2. **★[범위] 학습자 keyPhrase가 다른 사람이 정하거나 상대가 할 수 없는 일을 시킨다(§9-2).** 8.1 스크럽테크에게 비멸균 본체의 흡입력을 올리라고 함(K1), 16.1 마취과 의사에게 양극·짧게 끊어 쓰기를 지시(K3, 전기수술기는 집도의가 쓴다), 17.1 스크럽테크에게 산소를 줄이라고 함(K4, 산소는 마취과 몫, F1 원문), 19.1 마취과 의사에게 ICD 정지 방법을 단정(K6, CIED 팀 처방, F2 원문). 지난 묶음 기준(core-safety-or "ask anesthesia to lower the oxygen", or-latex-allergy·or-surgical-fire 질문·요청 꼴)과 같은 꼴로 바꾸기를 권한다.
3. **★[범위] 16.4(비KP)·tagline 16이 마취과 의사 앞에서 「anesthesia」를 3인칭으로 부른다.** 상대가 마취과 의사인 상황에서 학습자가 "Let's alert anesthesia now"라고 하고, tagline은 마취과 의사 자신이 "let's alert anesthesia now"라고 한다. → S9, §9-1 상황 16.
4. **★ swap 11 정답이 slider 11의 가르침과 반대다.** slider 11은 집도의가 이미 양극을 정했으면 "그 결정을 그대로 전하라"를 정답으로 두고, why에서 「혼자 제안하는 말」(보기 [1] "Let's set up bipolar…")을 틀린 쪽으로 가르친다. 그런데 swap 11 정답과 context 11의 맞는 장면은 학습자가 양극을 **제안**하는 말("Could we set up bipolar…?")이다. 비KP 11.3·11.5도 학습자가 모드를 고른다. → N8, C3, S5, S6.
5. **★ slider 정답 위치·보기가 어긋난 카드 4개.** slider 0 오답 [1] "Pick a spot with good muscle."이 KP 0.0과 거의 같다(0.78). slider 6은 cue의 화살표가 반대(「선임 순회간호사 → 순회간호사」인데 말하는 쪽이 후배)이고, cue가 「이유를 짚으며」인데 이유가 없는 [0]이 정답이다. slider 15 오답 [0] "I see a burn where the pad was."가 KP 15.0과 거의 같다(0.9). slider 3 정답이 막연하고 오답 [1]이 3.3과 거의 같다(0.94). → N1, N6, N10, N3.
6. **★ 정답으로도 맞는 오답 6개(§7).** case dKo `환자`(9.3 ko가 "pediatric case"를 소아 환자로 옮김), pass dKo `이상 없다`, alternate dEn `alternative`, incident dEn `accident`, seat dEn `sit`(cue가 「앉듯」), alarm dEn `alert`. → W2~W7.
7. **★ context 1 어색한 장면이 같은 말을 다른 사람에게 한 것이 아니라 내용을 바꿨다.** BAD 장면이 환자에게 cut·coag 차이를 설명해 주겠다는 제안이라, 맞는 장면과 같은 내용이 아니다. → C1.
8. **[범위] 비KP 문장 넷이 간호사가 정할 수 없는 것을 정한다.** 11.3(학습자가 양극으로 정함), 11.5(모드를 고르자), 19.3(치료 기능을 끄자고 단정, slider 19 why가 이 단정을 틀렸다고 가르침), 15.4(상처 처치를 시작하자 — 처치는 의사 오더). 1.4는 "가장 낮은 설정을 쓰겠다"고 간호사가 약속한다. → S3, S5, S6, S8, S10.
9. **seed: 21상황 모두 고칠 것(§9-1).** 7상황(1·5·9·11·12·13·17)은 tagline이 학습자 문장 X.3과 같은 문자열이고, 나머지도 tagline이 학습자가 할 지시·제안·보고를 먼저 한다(0·2·3·4·6·7·8·10·14·15·18·19·20, 유사도 0.49~0.92). 0은 상대가 신규 순회간호사(「배우려는 태도」)인데 학습자에게 위치를 지시하고, 16은 마취과 의사가 자기 직군을 3인칭으로 부른다. 1은 KP 1.0·1.1이 집도의에게 묻고 복창하는 말인데 상대가 순회간호사다.
10. **9.0 「An adult pad on a child concentrates the current.」는 오류로 단정하지 않는다.** 체중으로 고른다는 것은 원문으로 확인했지만(F4·F6·F7), "성인 패드가 전류를 몰리게 한다"는 기전은 확인하지 못했다(F13). 많은 아동은 성인 패드 체중 범위 안에 든다. 약한 바꾸기 권고로 §9-2 K2에 둔다.

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

대안 오답은 모두 `length_tell`(오답 길이 단서) 위반 0, 같은 단어의 남는 오답·단어장 표제어와 겹치지 않음을 확인했다(`_reviewA_or-esu-grounding_alt.txt` 「단어 오답 대안 길이」).

| W | 단어 | 필드 | 지금 | 고칠 값 | 이유 |
|---|---|---|---|---|---|
| W1 ★ | incision, incident | decoyChips | `['True','ce']`, `['True','cod']` | incision `["en","ce"]`, incident `["en","cod"]` (또는 `"on"`을 따옴표로 감싸기) | 저작 파일의 따옴표 없는 `on`이 YAML 불리언이 되어 화면에 `True`가 나온다. 검사기 V11이 못 잡는다(§10) |
| W2 ★ | case | distractorsKo | `환자` | `일정` | 9.3 ko가 "pediatric case"를 「소아 환자」로 옮긴다 — `환자`도 정답으로 읽힌다 |
| W3 ★ | pass | distractorsKo | `이상 없다` | `반납하다` | "the unit passed the check" = 점검에서 이상 없다 — 정답과 같은 뜻 |
| W4 ★ | alternate | distractorsEn | `alternative` | `altered` | "an alternative path"도 맞는 영어라 정답이 둘 |
| W5 ★ | incident | distractorsEn | `accident` | `incidence` | "accident report"도 쓰이는 말이고 cue(「계획에 없던 사고」)가 accident를 가리킨다 |
| W6 ★ | seat | distractorsEn | `sit` | `sear` | cue가 「제자리에 앉듯 붙는 것」이라 `sit`이 정답처럼 읽힌다 |
| W7 ★ | alarm | distractorsEn | `alert` | `aroma` | 기기가 내는 alert도 cue(「소리와 불빛으로 알려 주는 장치」)에 맞는다 |
| W8 (중) | setting | distractorsEn | `setup` | `seating` | 기기 setup도 「값을 맞춰 둔 상태」로 읽힌다 |
| W9 (중) | bump | distractorsEn | `pump` | `dump` | "pump up the suction"이 같은 뜻의 구어 |
| W10 (중) | normal | distractorsEn | `nominal` | `neural` | "reads nominal"은 기기 상태로 맞는 말 |
| W11 (중) | remove | distractorsKo | `옮겨 놓다` | `덮어 두다` | 인화물을 치우는 것(remove)과 거의 같은 뜻 |
| W12 (중) | return | distractorsKo | `우회(돌아가는)` | `분기(갈라지는)` | 「돌아가는」이 「되돌아가는」과 헷갈린다. (약) ko `귀환(되돌아오는)`은 "귀환 전극"으로 통하니 둔다 |
| W13 (중) | plume | distractorsKo | `증기 구름` | `탄 자국` | 연기 기둥과 거의 같은 뜻(plume은 증기·연기 둘 다) |
| W14 (중) | turn | distractorsKo | `['돌려 잠그다·막다','돌려 열다·늘리다']` | `["당겨 빼다·떼다","눌러 붙이다·막다"]` | 둘 다 turn의 다른 뜻(turn off·turn up)이라 정답의 다른 뜻을 쓴 오답(§7) |
| W14 (중) | switch | distractorsKo | `스위치를 끄다·잠그다` | `손잡이를 돌리다·조이다` (다른 하나 `전원을 연결하다·꽂다`는 둠) | switch off도 switch — 정답의 다른 뜻 |
| W15 (중) | holster | distractorsEn | `holder` | `bolster` | cue가 「거치대」라 holder도 맞다 |
| W16 (약) | clean·run·park·grab·extend | distractorsEn | clean `clear`, run `rub`·`rut`, park `pack`, grab `grip`, extend `expand` | `glean`, `rid`·`ram`, `bark`, `grade`, `extract` | 문장 안에서 정답처럼 읽히는 오답(clear skin, rub the edge, pack it, grip, expand) |
| W17 (약) | surgeon·prep·evacuator·implant·ignition | distractorsKo | `전문의`, `세정제`, `흡인기`, `이식편`, `연소` | `내과 의사`, `보습제`, `가습기`, `배액관`, `냉각` | 정답과 뜻이 가까운 말(집도의도 전문의, 세정제≈소독 준비, 흡인기≈배출기, 이식편≈이식물, 연소≈발화) |
| W18 (약) | nozzle·pacemaker·prosthesis·dry·extinguisher | distractorsEn | `nozzel`, `pastemaker`, `prothesis`, `dye`·`dray`, `distinguisher` | `muzzle`, `papermaker`, `synthesis`, `dim`·`shy`, `exterminator` | 철자 틀린 말·드문 말(nozzel·pastemaker·dray·distinguisher), `prothesis`는 prosthesis의 다른 철자로도 쓰인다 |
| W19 (중) | clip | ko·distractorsKo | ko `깎다`, dKo `['뽑다','바르다']` | ko `짧게 자르다`, dKo `["뿌리째 뽑다","녹여 없애다"]` | 「깎다」는 면도로 읽혀 13.0 "Clip, don't shave"와 어긋난다(F10·F12). 새 ko 길이에 맞춰 오답도 바꿈 |
| W20 (중) | practical | ko | `실용적인` | `가능한` | 6.2 "as close … as practical" = 가능한 한. 오답 `이상적인`·`임시의`는 그대로(길이 위반 0) |
| W21 (중) | fresh | ko | `신선한` | `쓰지 않은` | 18.1 "fresh muscle"은 아직 패드를 붙이지 않은 근육 부위. 오답 `오래된`·`젖은` 그대로 |
| W22 (약) | damage, area | ko | `훼손`, `구역` | damage `손상 정도`(injury의 `손상`과 갈리고 오답 길이 위반 0), area `곳(부위)` | 결정 11에서 다른 단어와 가르려고 바꾼 ko가 조직·몸에 어색하다(「훼손」은 물건·명예에 쓰는 말) |
| W23 (약) | far | distractorsKo | `가까이`, `바로 옆에`(부사) | `가까운`, `바로 옆의` | 정답 `먼`은 관형형이라 품사를 맞춘다 |
| W24 (약) | breathe | ko | `숨쉬다` | `숨 쉬다` | 띄어쓰기 |
| W25 (약~중) | cue가 ko를 되풀이한 12단어 | cue | (§8 A) | nick(중) `날이 스쳐 피부에 생긴 작은 상처` · bone `몸을 지탱하는 단단한 조직 — 패드 밑에 있으면 전류가 몰리는 곳` · well `무엇이 제대로, 충분히 되는 정도를 말할 때 쓰는 부사` · evenly `한쪽으로 치우치지 않고 어디나 똑같이 퍼진 모양` · unit `소작기 같은 장비 한 대를 가리키는 말` · right `정확히 그 자리에, 틈 없이 붙어 있음을 강조하는 말` · size `물건이 얼마나 큰지를 나타내는 규격` · wet `물이나 액체가 묻어 마르지 않은 상태` · short `길이나 시간이 길지 않은 것` · worse `지금보다 상태가 더 안 좋아지는 쪽` · therapy `심장 부정맥을 멈추게 하려고 기기가 하는 전기 처치 동작` · extent `어떤 일이 미친 크기나 넓이` · (약) secure `흔들리지 않게 단단히 마련해 두는 것`(지금 「확보」 되풀이) | cue 안에 정답 ko가 그대로 있어 cue만 보고 맞힌다 |
| W26 (약) | cauterize, cautery | decoyChips | `cow` | `caw` | `cow`는 여성을 낮잡는 욕으로도 쓰인다 |
| W27 (중) | prep | 문장 13.2 words | 13.2 `[w-prep,w-mean,w-contact,w-burn]` | 13.2에서 `w-prep` 빼기 | 13.2의 "Good prep"은 피부 준비(클리핑·닦기)인데 w-prep의 ko는 `소독제`다. w-prep은 10.1~10.4에 남는다. ko는 KO3 |

**결정 11 상한.** 쉬운 단어 삭제 15개로 상한에 닿았다. 남은 쉬운 단어(keep·well·back·better·right·far·near·team·fit·mean·full·plan·ready)는 적어 두기만 한다.

---

## 4. 고칠 것 — 뉘앙스

### 4-1. slider·swap (pair 없음)

보기 문자열은 `_reviewA_or-esu-grounding_alt.py`로 같은 상황 문장과의 유사도, 정답 위치·가장 긴 보기 분포를 확인했다. 고친 뒤 slider 정답 위치 {0:5, 1:9, 2:7}, 정답이 가장 긴 보기인 카드 13/21(62%, 지금 11/21) — W20 상한 70% 안이지만 가깝다(§10).

| N | 카드 | 지금 | 문제 | 고칠 값 | 강약 |
|---|---|---|---|---|---|
| N1 | slider 0 | `[0] Want to pick a spot together?` 정답 · `[1] Pick a spot with good muscle.` · `[2] Put it on the thigh right now.` | 오답 [1]이 KP 0.0과 거의 같다(0.78) — 학습자가 외운 문장이 틀린 보기로 나온다. 정답에는 why가 칭찬하는 기준(근육이 좋은 자리)이 없다 | scale `["Want to pick a spot with good muscle together?","Pick any spot on the thigh.","Put it on the thigh right now."]`, answerAt 0. why `처음 하는 동료에게는 기준(근육이 좋은 자리)을 넣어 '같이 골라 볼까요?'라고 하면 부담이 적고 이유까지 배워요. '허벅지 아무 데나'는 기준이 빠지고, '지금 허벅지에 붙여요'는 혼자 정해 지시하는 말이에요. 어디에 붙일지는 수술 부위와 체위, 기관 지침을 보고 정해요.` ex `Want to pick a spot with good muscle together? / 근육이 좋은 자리를 같이 골라 볼까요?` | ★ |
| N2 | slider 1 | `[2] Is cut set to the cut value and coag to the coag value?` | 같은 말을 되풀이한 문장이고, why가 「값 이름을 하나씩 길게 짚으면 흐름이 끊겨요」라고 해 1.1·1.5의 복창 가르침과 어긋난다 | [2] `You did set it exactly how he said, right?`. why `출력 값은 집도의가 정하고, 간호사는 그 값에 맞춰 두고 복창해요. '맞췄어요?'만 물으면 기준이 빠지고, '정확히 그대로 한 거 맞죠?'처럼 다그치면 동료를 의심하는 말이 돼요. '집도의가 말한 대로'가 기준을 짚으면서 가벼워요.` | (중) |
| N3 | slider 3 | `[0] Could you take a look at the unit?` 정답 · `[1] Please test the unit before the incision.` · `[2] Nobody uses the unit until it's tested.` | 정답이 막연하고(무엇을 언제), why가 「시험을 요청하는 것은 괜찮지만」이라 [1]도 맞다고 인정한다. [1]은 3.3과 거의 같다(0.94) | scale `["Could you test the unit before the incision?","Test the unit right now, please.","Nobody is to use this unit until it's been tested."]`, answerAt 0. why `기기를 점검하고 고치는 것은 생체의공 담당자의 일이라, 무엇을 언제 봐 달라는지 정중하게 청하는 말이 맞아요. '지금 당장'은 급하지 않은 점검에 재촉이 되고, '아무도 쓰지 말라'는 담당자에게 명령하는 말이에요. 쓸지 말지는 기관 지침과 담당자 판단을 따라요.` ex `Could you test the unit before the incision? / 절개 전에 기기를 시험해 주시겠어요?` | (중) |
| N4 | slider 4 | cue `…지적하지 않고 holster에 넣어 달라고 부드럽게 부탁한다.` · 정답 `[1] Pencil in the holster when it's idle.` | cue는 부드러운 부탁인데 정답은 규칙을 짚는 말이다(부탁은 [0]). why는 규칙을 짚는 말을 가르친다 | cue를 `순회간호사 → 스크럽테크: 활성 전극봉이 수술포 위에 놓여 있다. 멸균 필드는 스크럽테크가 다루므로, 지적하지 않고 평소 규칙을 짧게 짚어 홀스터에 넣게 한다.`로. 보기·정답은 그대로 | (중) |
| N5 | slider 5 | cue `…연기 배출기를 켰는지 슬쩍 확인하는 말이다.` · 정답 `[2] Nobody cauterizes without the evacuator on.` | cue는 「슬쩍 확인」인데 정답은 가장 센 원칙 진술이고, why가 「가볍게 묻는 것도 괜찮지만」이라 [0]·[1]도 맞다고 인정한다 | cue `순회간호사 → 순회간호사: 곧 소작을 시작한다. 연기 배출기를 켰는지 확인하는 말이다. 동료도 알지만, 팀 규칙으로 분명히 짚어 둔다.` why `곧 소작을 시작하는 자리에서 묻기만 하면 확인이 동료의 기억에 달려요. '켜기 전에는 아무도 소작하지 않는다'는 원칙을 짚으면 확인이 팀의 규칙이 돼요. 실제 기준은 기관 정책을 따라요.` answerAt 2 그대로 | (중) |
| N6 | slider 6 | cue `선임 순회간호사 → 순회간호사: …후배가 선임에게 … 이유를 짚으며 다른 자리를 제안한다.` · 정답 `[0] Would a different spot work better?` | 화살표가 거꾸로다(말하는 쪽이 후배). cue는 「이유를 짚으며」인데 이유가 없는 [0]이 정답이고, 이유를 짚은 [1] `This area is bony, so shall we move it?`이 오답이다 | cue 머리를 `순회간호사 → 선임 순회간호사:`로. answerAt 0 → **1**. why `선임에게는 이유(뼈가 튀어나온 자리)를 짚어 묻는 말이 맞아요. 이유 없이 '다른 자리가 나을까요?'만 하면 선임이 왜인지 다시 물어야 하고, '틀렸다'고 단정하면 무례해요. 자리는 수술 부위와 체위를 보고 팀이 정해요.` ex `This area is bony, so shall we move it? / 여기는 뼈가 튀어나온 자리라, 옮길까요?` | ★ |
| N7 | slider 9 | why `…성인용 패드를 아이에게 쓰면 접촉이 한곳에 몰릴 수 있어서, 소아용 크기를 제조사 체중 범위에 맞춰 골라요.` | 기전은 확인 못 함(F13) | 기전 구절을 빼고 `…소아용 패드는 제조사가 정한 체중 범위에 맞춰 골라요.` | (약) |
| N8 | swap 11 | 정답 `Could we set up bipolar for this delicate tissue?` — 설명 `스크럽테크에게 조직에 맞는 양극을 준비하자고 제안한다.` · ko `섬세한 조직이니 양극을 준비해 주실래요?` · why `…고르는 것은 집도의이고…` | **slider 11과 정면으로 어긋난다.** slider 11은 집도의가 이미 정한 양극을 "그대로 전하라"가 정답이고, why가 「혼자 제안하는 말」([1] `Let's set up bipolar…`)을 틀렸다고 한다. swap 정답은 학습자의 제안이다. swap why도 「고르는 것은 집도의」라고 하면서 정답은 학습자가 고른다 | 정답 `The surgeon wants bipolar set up for this delicate tissue.` 설명 `집도의가 정한 모드를 스크럽테크에게 그대로 전한다.` ko `집도의가 섬세한 조직이라 양극을 준비해 달래요` why `어떤 모드를 쓸지는 집도의가 정해요. 간호사는 그 결정을 그대로 전하고, 스크럽테크는 그에 맞춰 준비해요. 둘이 같다고 하거나 간호사가 대신 바꾸는 것은 맞지 않아요.` 오답 둘은 그대로 | ★[범위] |
| N9 | slider 14 | `[1] Let's recheck the pad after that move.` | 오답 [1]이 비KP 14.5 `Let's recheck contact after every move.`와 거의 같다(0.75) — 학습자 문장이 틀린 보기로 나온다 | [1] `Maybe recheck the pad if there's time?` (여유가 있으면 하자는 흐린 제안 — [0] 상태만 묻기와 [2] 멈추고 확인하기 사이). 14.5와 유사도 0.55, 정답 [2]보다 짧다. why는 그대로 | (약) |
| N10 | slider 15 | `[0] I see a burn where the pad was.` | 오답 [0]이 KP 15.0 `I see a burn where the pad was seated.`과 거의 같다(0.9) | [0] `Hm, the skin there looks a bit off.` (본 것을 흐리게 말함). why의 「사실만 말하면 멈추는 행동이 빠지고」는 「흐리게 말하면 무엇을 봤는지와 멈추는 행동이 빠지고」로 | ★ |

**유지.** slider 8(정답 `Nozzle to the tip now, smoke's drifting!`)은 위기 장면에서 짧고 분명한 말을 가르쳐 context 8과 같은 방향이다. 고치지 않는다. slider 16·19는 사실을 알리고 계획을 묻는 쪽이 정답이라 K3·K6을 바꾸면 KP와 맞는다. slider 17은 위기 장면이라 그대로 둔다.

**약 → 강 축(21카드).** 17카드(0~10·12·14·15·17·19·20)는 질문·부탁 → 제안·이유 → 명령·단정으로 세기가 올라간다(N1·N3·N9·N10을 고친 뒤에도 같음). 16·18은 세기가 아니라 **말하는 정보의 양**으로 늘어난다(사실 → 사실+계획 → 걱정 덧붙임, 멈춤 → 멈춤+확인 → 멈춤+확인+교체) — cue·why가 그 축을 말해 주므로 둔다. 다만 18 오답 [1] `…hold cautery and recheck contact.`은 18.2·18.5가 가르치는 다음 단계라 틀린 말이 아니다(약, B 참고). 13 [2] `Shave it down…`과 11 [0]·[1]은 세기보다 내용이 틀린 보기다(11은 N8과 함께 바로잡힘, 13은 약).

### 4-2. context — 핸드오프 모양(v46 7번)

| C | 카드 | 지금 | 문제 | 고칠 값 | 강약 |
|---|---|---|---|---|---|
| C1 | context 1 | BAD (수술 중 집도의에게) `Pardon the interruption, but regarding the current setting, would you perhaps like me to explain how cut mode differs from coag mode?` · fix `Cut setting is confirmed as you said.` | 같은 말을 맞지 않는 상대에게 한 장면이 아니라 **다른 내용**(모드 차이를 설명해 주겠다는 제안)을 넣었다. 집도의에게 모드 차이를 설명하겠다는 장면 자체가 성립하지 않는다 | BAD (마취 전 환자에게) `Your cut setting will be confirmed with the surgeon before we start.` · fix `Before we start, we double-check all the equipment with your surgeon.` · why `의료진끼리는 cut setting처럼 짧은 말로 바로 통해요. 환자에게 풀이 없이 하면 무슨 뜻인지 모르고 불안해요. 환자에게는 무엇을 확인하는지를 쉬운 말로 전해요.` | ★/(중) |
| C2 | context 9 | BAD (패드를 잘못 집은 순간, 동료에게) `In a child, an adult return electrode pad yields a higher current density over a smaller contact area, which risks thermal injury, so please reconsider the pad.` | 장면 모양(급한 순간에 길게 풀어 말함)은 맞지만, 확인 못 한 기전(F13)을 문장에 넣었다 | `In a child, please reconsider using an adult return electrode pad and choose one rated for her weight range, as the manufacturer recommends.` (fix·why 그대로) | (약) |
| C3 | context 11 | OK (순회간호사 → 스크럽테크) `Could we set up bipolar for this tissue?` | N8과 같은 문제 — 학습자가 모드를 제안한다 | `The surgeon wants bipolar set up for this tissue.` | ★[범위] |

**어색한 장면 판정.** 12장면(0·2·4·5·6·7·10·11·12·13·16·19)은 같은 내용을 마취 전 환자에게 임상어로 한 장면이라 핸드오프 모양에 맞는다. 8장면(3·14·15·18은 수술 중 집도의에게, 8·9·17·20은 같은 상대에게 급한 순간)은 같은 내용을 지나치게 에둘러 길게 말한 장면이다. 무례·협박이 아니라 자리에 맞지 않는 말투라 받아들인다(약). 내용이 달라진 C1만 고친다.

### 4-3. swap `ko`

| SK | 카드 | 지금 ko | 고칠 ko | 강약 |
|---|---|---|---|---|
| SK1 | swap 13 | `털을 깎고 부위를 닦아서 패드가 잘 붙게 해요` | `털을 짧게 자르고 부위를 닦아서 패드가 잘 붙게 해요`. 정답 설명 `클리퍼로 깎고 닦아서…`, 오답 설명 `…일반적으로 클리퍼로 깎는다`, why `털은 클리퍼로 깎고…`도 `클리퍼로 짧게 자르고`로(W19와 같은 이유 — 「깎다」는 면도로 읽힘) | (약) |
| SK2 | swap 4 | `쓰지 않을 때는 전극봉을 holster에 넣어 주실래요?` | `…전극봉을 홀스터에 넣어 주실래요?` — 단어 ko(`홀스터`)와 표기를 맞춘다. 같은 상황 4.0·4.3·4.5 ko, slider 4 why, order 4 ko도 함께(KO5) | (약) |

나머지 19개 swap ko는 정답 en의 뜻·말투와 맞는다(swap 11은 N8에서 새 ko).

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장

en을 바꾸는 문장은 v46 필드를 B가 새로 쓴다. 대안 chunks는 모두 V5·V8·V9·`word_appears`를 통과했다(`_reviewA_or-esu-grounding_alt.txt`의 S·r 줄과 「추가 대안(2차)」).

| S | 문장 | 지금 | 문제 | 고칠 en · chunks · words · ko | 강약 |
|---|---|---|---|---|---|
| S1 | 0.3 | ko `접지 패드를 여기에 붙일게요.` | "Let's place"인데 ko가 「제가 하겠다」로 옮겨졌다 | ko만 `접지 패드를 여기에 붙여요.` | (약) |
| S2 | 1.3 | `Let's confirm the cut and coag settings with the surgeon before we start.` | **선택 C(상대=집도의)일 때만.** 집도의 앞에서 집도의를 3인칭으로 부르게 된다 | `Let's confirm your cut and coag settings before we start.` · `["Let's confirm","your cut and coag settings","before","we start","."]` · words `[w-confirm,w-cut,w-coag,w-setting]`(w-surgeon 빠짐 — w-surgeon의 `example`을 다른 문장으로) · ko `시작 전에 선생님 절개·응고 설정을 같이 확인하시죠.` | (중) C일 때 |
| S3 | 1.4 | `We'll use the lowest setting that still works.` | [범위] 값은 집도의가 정하는데 간호사가 "가장 낮은 값을 쓰겠다"고 약속한다 | `The lowest setting that still works is the safest.` · `["The lowest setting","that still works","is","the safest","."]` · words 그대로 `[w-low,w-setting,w-work]` · ko `효과가 나는 가장 낮은 설정이 가장 안전합니다.` | (약)[범위] |
| S4 | 5.4 | `Hold the nozzle right where the smoke rises.` | [범위] 상대가 비멸균 순회간호사다. 멸균 흡인구를 잡으라고 시킨다 | `The nozzle should sit right where the smoke rises.` · `["The nozzle","should sit","right where","the smoke rises","."]` · words `[w-nozzle,w-smoke,w-rise]`(w-hold 빠짐 — w-hold는 18.0·18.3에 남으니 `example`을 18.3으로) · ko `흡인구는 연기가 올라오는 바로 그 자리에 있어야 해요.` · order 5 2번째 줄도 같게 | (중)[범위] |
| S5 | 11.3 | `For this delicate tissue, let's set up bipolar instead of monopolar.` | [범위] 학습자가 모드를 정한다. slider 11·N8과 맞춰 집도의의 결정을 전하는 말로 | `For this delicate tissue, the surgeon wants bipolar set up instead of monopolar.` · `["For this delicate tissue,","the surgeon wants","bipolar set up","instead of monopolar","."]` · words `[w-delicate,w-tissue,w-surgeon,w-set,w-bipolar,w-monopolar]` · ko `섬세한 조직이라 집도의가 단극 대신 양극을 준비해 달래요.` · order 11 2번째 줄도 같게 | (중)[범위] |
| S6 | 11.5 | `Let's choose the mode that fits this tissue.` | [범위] 학습자가 모드를 고른다 | `Let's ask the surgeon to choose the mode that fits this tissue.` · `["Let's ask","the surgeon","to choose the mode","that fits this tissue","."]` · words `[w-surgeon,w-choose,w-mode,w-fit,w-tissue]`(w-choose가 쓰인 문장은 11.5뿐이라 choose를 남겼다) · ko `이 조직에 맞는 모드를 집도의에게 골라 달라고 합시다.` · order 11 첫 줄도 같게 | (중)[범위] |
| S7 | 13.3 | ko `패드가 잘 안착하도록 체모를 깎고 부위를 닦읍시다.` | 「깎고」가 면도로 읽힌다(W19) | ko만 `패드가 잘 안착하도록 체모를 짧게 자르고 부위를 닦읍시다.` | (약) |
| S8 | 15.4 | `Let's document this and start wound care.` | [범위] 상처 처치는 의사 오더(이 문장의 distractorsKo도 「상처 처치는 의사 지시에 따른다」고 한다) | `Let's document this and ask the surgeon about wound care.` · `["Let's document this","and ask","the surgeon","about wound care","."]` · words `[w-document,w-surgeon,w-wound,w-care]` · ko `이걸 기록하고 상처 처치는 집도의에게 물어봅시다.` | (약)[범위] |
| S9 | 16.4 | `Let's alert anesthesia now, before we start.` | **[범위] 상대가 마취과 의사인데 그 앞에서 「anesthesia」를 3인칭으로 부른다** | `Let's alert the surgeon now, before we start.` · `["Let's alert","the surgeon","now,","before we start","."]` · words `[w-alert,w-surgeon]` · ko `시작 전에 지금 집도의에게 알립시다.` · order 16 2번째 줄도 같게 | ★[범위] |
| S10 | 19.3 | `She has an ICD, so let's disable therapy before we use cautery.` | [범위] 치료 기능을 끄자고 단정한다. slider 19 why가 이 단정(「'꺼야 한다'고 단정하면 의사의 결정을 대신」)을 틀렸다고 가르친다 | `She has an ICD — should we disable therapy before we use cautery?` · `["She has an ICD","— should we disable","therapy","before we use","cautery","?"]` · words 그대로 `[w-icd,w-disable,w-therapy,w-cautery]` · ko `ICD가 있는데, 소작 전에 치료 기능을 꺼야 할까요?` | (중)[범위] |
| S11 | 19.5 | `Keep the magnet ready in case we need it.` | 마취과 의사에게 준비를 시키는 명령형. 자석은 간호사가 챙겨 두는 물건이다(F2 — 즉시 쓸 수 있게) | `I'll keep the magnet ready in case you need it.` · `["I'll keep","the magnet","ready","in case you need it","."]` · words 그대로 `[w-keep,w-magnet,w-ready]` · ko `필요하실 때를 대비해 자석을 준비해 둘게요.` · order 19 4번째 줄도 같게 | (약~중) |
| S12 | 비KP chunks | 7.3 `She has a hip implant, / so let's watch / the current / path / .` · 13.4 `A clean, dry / site / helps the pad / seat evenly / .` · 20.4 `Let's assess / the full extent / of this electrical / injury / .` · (약) 3.4 `We're good / to go / once the alarm / checks out / .` · (약) 4.3 `When it's not / in use, / park it / in the holster / .` · (약) 13.5 `Let's check / the skin is ready / before we apply / it / .` · (약) 19.5(유지할 때) `Keep the magnet / ready / in case we need / it / .` | 명사구·관용구가 갈리거나 대명사가 매달림 | 7.3 `["She has a hip implant,","so","let's watch","the current path","."]` (중) · 13.4 `["A clean, dry site","helps","the pad","seat evenly","."]` (중) · 20.4 `["Let's","assess","the full extent","of this electrical injury","."]` (중) · 3.4 `["We're good to go","once","the alarm","checks out","."]` · 4.3 `["When","it's not in use,","park it","in the holster","."]` · 13.5 `["Let's check","the skin is ready","before","we apply it","."]` · 19.5 `["Keep the magnet","ready","in case","we need it","."]` | (중)/(약) |
| S13 | 17.5 | `Keep the saline and extinguisher within reach.` | [범위] 상대가 스크럽테크다. 필드 밖 소화기를 테크가 둘 수 없다(K5와 같은 이유) | `Keep saline within reach; I'll keep the extinguisher close.` · `["Keep saline","within reach;","I'll keep","the extinguisher close","."]` · words `[w-keep,w-saline,w-reach,w-extinguisher,w-close]` · ko `식염수는 손 닿는 곳에 두세요. 소화기는 제가 가까이 둘게요.` · order 17 4번째 줄 `Keep them within reach…`도 `I'll keep the extinguisher close until this is over.` 쪽으로 | (약)[범위] |
| S14 | 9.5 빈칸 | `Check her weight range before you grab a pad.` 빈칸 정답 `grab`, 오답 `open`·`hang`·`lift` | 오답 `open`이 `before you open a pad`로 정답처럼 읽힌다(패드는 꺼내기 전에 고른다) | 오답 `open` → `wash` (en·ko·chunks 그대로, `blank` 오답만) | (중) |

**유지(판정만).**
- 1.5 `I heard forty for cut and thirty for coag.` — 새로 쓴 수치지만 집도의가 말한 값을 복창하는 예라 권고값이 아니다. 유지. (선택 C면 상대가 집도의라 더 자연스럽다.)
- 8.5 `Move the nozzle closer so nobody breathes the smoke.` — 상대가 스크럽테크라 흡인구를 옮길 수 있는 사람에게 하는 말이다. 유지(저작자 메모 B의 의심 해소).
- 10.5 `Check that the drapes are dry too.` — 고인 소독액이 드레이프에 스미는 것을 보는 말로 맞다(F1·F11). 유지. 다만 order 10 3번째 줄 `Once it's dry, check that the drapes are dry before we drape.`는 덮기 전에 드레이프를 확인하라는 모순이라 B가 고친다(§10).
- 15.5 `I'll file the incident report and notify the team.`, 20.5 `I'll document the injury and notify the team.` — 간호사 몫(기록·보고). 유지.
- 16.5·18.5·나머지 비KP는 사실·범위 문제 없음.

### 5-2. keyPhrase 문장의 ko만 (en·chunks 그대로, changes에 `fields: [ko]`)

| KO | 문장 | 지금 ko | 고칠 ko | 이유 | 강약 |
|---|---|---|---|---|---|
| KO1 | 14.2 `If it shifted, we replace it, not press it back.` | `들떴다면 눌러 붙이지 말고 교체하세요.` | `밀렸다면 눌러 붙이지 말고 교체하세요.` | en은 shifted(밀림)이고, 들뜸(lifted)은 14.1의 말이다. order 14 3번째 줄 ko도 같게 | (중) |
| KO2 | 18.1 `Let's place a new pad on fresh muscle.` | `새 근육 위에 새 패드를 붙입시다.` | `아직 쓰지 않은 근육 부위에 새 패드를 붙입시다.` | 「새 근육」은 뜻이 안 통한다. fresh muscle = 패드를 붙인 적 없는 다른 근육 부위(W21과 같은 뜻). order 18 2번째 줄 ko도 같게 | (중) |
| KO3 | 13.2 `Good prep means good contact and no burns.` | `좋은 소독 준비는 좋은 접촉과 화상 없음을 뜻합니다.` | `피부 준비를 잘하면 접촉이 좋아지고 화상이 없습니다.` | 이 상황의 prep은 소독이 아니라 클리핑·닦기다(W27). 「화상 없음을 뜻합니다」는 번역투. order 13 4번째 줄 ko도 같게 | (중) |
| KO4 | 20.2 `Notify the surgeon, we may need a consult.` | `집도의에게 알리고 협진이 필요할 수 있습니다.` | `집도의에게 알리세요, 협진이 필요할 수 있습니다.` | 「알리고 … 필요할 수 있습니다」로 이어져 문장이 깨졌다 | (중) |
| KO5 | 4.0 `Always holster the pencil when it's idle.` | `…항상 전극봉을 holster에 넣으세요.` | `…항상 전극봉을 홀스터에 넣으세요.` | 단어 ko가 `홀스터`다. 4.3·4.5 ko, slider 4 why, swap 4 ko(SK2), order 4 ko도 함께 맞춘다(B 메모의 holster/홀스터 섞임) | (약) |
| KO6 | 17.0 `Deactivate the ESU, we have an ignition risk.` | `소작기를 차단하세요, 발화 위험이 있습니다.` | `소작기 사용을 멈추세요, 발화 위험이 있습니다.` | 「차단」은 전원을 끊는 말로 읽히는데, 상대(스크럽테크)는 비멸균 본체 전원을 만지지 않는다. 학습자가 하는 말은 "쓰는 것을 멈춰라"다 | (약) |

ko만 바꾸는 KP도 그 문장의 `distractorsKo`가 같은 틀을 따르므로 B가 함께 맞춘다: 14.2 오답 `들떴다면 당기지 말고…`, 18.1 오답 `새 근육 위에 새 패드를…` 둘, 13.2 오답 `좋은 소독 준비는 …을 뜻합니다` 둘, 20.2 오답 `집도의에게 알리고 … 필요할 수 있습니다` 둘.

### 5-3. 변경 목록(`changes-or-esu-grounding.yaml`, 63건) 판정

63건 = 단어 삭제 15 · 단어 ko 12 · 문장 words 태그 36. **모두 타당하다.**
- **단어 삭제 15**(patient·hand·time·go·good·see 공통 6 + need·want·use·hear·first·new·find·start·small 판단 9): 모두 쉬운 말이고, 삭제 뒤 상황마다 서로 다른 단어가 12개 이상 남는다(§8 D, 고아 0).
- **문장 태그 36**: 삭제한 단어의 태그를 뺀 것뿐이고, 남은 태그는 모두 문장에 나타난다(`word_appears` 0건 위반).
- **단어 ko 12**(check·switch·turn·hold·alert·notify·nick·damage·area·extent·fail·case): 같은 뜻 쌍을 가르거나 문장 뜻에 맞춘 것으로 모두 타당하다. 덧붙일 것:
  - damage `훼손`·area `구역`은 조직·몸에 어색하다 → W22(약).
  - nick `베인 자국`·extent `정도`는 cue가 ko를 되풀이한다 → W25.
  - switch·turn은 가른 ko는 좋지만 오답이 정답의 다른 뜻(switch off, turn off·up)이다 → W14.
  - hold `대다·보류하다`: S4로 5.4 "Hold the nozzle"이 빠지면 「대다」 뜻을 쓰는 문장이 없어진다. S4를 받아들이면 ko를 `보류하다`로 줄이는 것을 B가 검토한다(`stop`이 `멈추다`라 겹치지 않게).
  - case `수술 건`은 좋지만 오답 `환자`가 정답으로 읽힌다 → W2.

**놓친 것.** clip `깎다`·practical `실용적인`·fresh `신선한`은 문장 뜻과 어긋난다(W19~W21). 13.2의 w-prep 태그는 다른 뜻(피부 준비)에 붙었다(W27).

---

## 6. 저작자 메모 판정

**저작 A 메모(`notes-or-esu-grounding-A.md`)**

| 지적 | 판정 |
|---|---|
| 1.3·5.3·9.3·11.3·12.3·13.3이 tagline과 같은 문자열 | **맞다.** 17.3도 같다(7상황). 나머지 14상황도 tagline이 학습자 말을 먼저 한다 → §9-1 21상황 모두 고침 |
| 0: 신규 순회간호사가 학습자에게 위치를 지시 | **맞다.** (나)+(다), tagline 0 |
| 1.0: 집도의에게 묻는 말인데 상대가 순회간호사 | **맞다.** KP는 두고 seed 선택 C(상대를 집도의로) |
| 3.0~3.2·12.0~12.2: 생체의공 담당자에게 점검 지시·판정 | **약하게 맞다.** (가)(약). KP는 두고 seed 선택 B(담당자를 불러 함께 보는 장면)로 맞춘다. 뉘앙스 3·12가 「청하는 말」을 정답으로 둔 것은 맞다(N3으로 slider 3 보기만 손봄) |
| 4.0·8.0·8.5(4.1·4.3·4.5): 상대 스크럽테크인데 학습자가 holster·흡인구를 다루는 듯 | **문제 아님.** 학습자(순회간호사)가 그 일을 하는 스크럽테크에게 **말하는** 문장이라 할 수 있는 일이다. 문제는 반대 방향이다: 8.1(흡입력은 비멸균 본체 — K1), 17.1·17.2·17.5(산소·소화기 — K4·K5·S13), 5.4(비멸균 순회간호사에게 흡인구를 잡으라 — S4) |
| 9.0: 성인 패드가 소아에게 문제가 되는 이유 | **기전 확인 못 함**(F13). 오류로 단정하지 않고 K2(약). 뉘앙스 why가 이유를 단정하지 않은 방향은 맞다 — 다만 slider 9 why에 기전 구절이 남았다(N7), context 9 어색한 장면에도 있다(C2) |
| 15.0·15.1·15.2: 시점·사진 | 15.0 "was seated"는 뗀 뒤의 말이 맞다. tagline 15를 수술 중 패드를 바꾸려고 뗀 장면으로 하면 15.1 "Stop cautery"와 시점이 맞는다. 15.2 사진은 기관 정책(2차) — KP 유지 |
| 16: tagline·16.4의 3인칭 「anesthesia」, 16.1 처치 지시 | **맞다.** S9 ★, K3, seed 16. 뉘앙스 16 fix(환자에게 「the anesthesia team」)는 듣는 사람이 환자라 괜찮다는 판단도 맞다 |
| 17.1 산소, 17.2 순서·몫 | **맞다.** K4(산소는 마취과 — F1 원문), K5(스크럽테크는 소화기를 가지러 갈 수 없음) |
| 19.1·19.5: ICD 정지·자석 | **맞다.** K6(F2 원문 — CIED 팀 처방), S11(자석은 간호사가 준비) |
| 20.2: 선임 순회간호사에게 「Notify the surgeon」 | **유지.** 위기에서 알리라는 말은 누구나 한다. ko 문장이 깨진 것은 고친다(KO4) |
| ko: 4.0·4.3·4.5 holster 미번역 | **맞다.** 단어 ko `홀스터`로 맞춘다(KO5·SK2) |
| ko: 13.3 「체모를 깎고」 | **맞다.** S7(단어 clip ko도 W19) |
| ko: 18.1 「새 근육 위에」 | **맞다.** KO2 |
| 11.1·11.4: 양극은 접지 패드가 필요 없다는 문장에 기관 지침 단서가 없음 | **유지.** 양극은 귀환 전극이 필요 없다는 것은 사실이다. 다만 order 11 4번째 줄 `So we can leave the pad out this time.`은 학습자가 패드를 뺄지 정하는 말로 읽힌다 — 새 11 장면(집도의가 양극을 원함)에 맞춰 B가 판단해서 다듬는다(약, §10) |
| 결정 11 요약 | §5-3 — 모두 타당 |

**저작 B 메모(`notes-or-esu-grounding-B.md`)**

| 지적 | 판정 |
|---|---|
| 오답 둘 다 사실인 문장 31건(목표 15 초과) — 위기·원리 문장은 정답 동사를 바꿀 수 없음 | **이유는 타당하다.** K·S로 en이 바뀌는 문장(8.1·9.0·16.1·17.1·17.2·19.1·19.3 등)을 다시 쓸 때 줄일 기회가 있다(약) |
| 의심 문장: 1.0 | seed 선택 C |
| 4.0 | 유지(위 A 메모 판정과 같음) |
| 9.0 | K2(약) |
| 15.1 | 유지 — tagline 15로 시점을 맞춤 |
| 16.1 | K3(중) |
| 17.1 | K4(중) |
| 19.1 | K6(중) |
| 20.2 | 유지, KO4 |
| 16.4 | S9 ★ |
| 8.5 | 유지 — 흡인구를 옮기는 스크럽테크에게 하는 말 |
| 15.4 | S8(약) — 상처 처치는 의사에게 묻는 꼴로 |
| 15.5·20.5 | 유지 — 기록·보고는 간호사 몫 |
| tagline과 같은 문자열 7개(1.3·5.3·9.3·11.3·12.3·13.3·17.3) | §9-1에서 tagline을 모두 바꾼다. X.3은 학습자의 말이라 그대로 두되, 11.3은 S5, 1.3은 선택 C일 때 S2 |
| holster/홀스터 표기 섞임 | KO5·SK2로 `홀스터` 통일 |
| 16.x·19.x에서 3인칭 마취과 오답을 쓰지 않음 | **맞다.** 상대가 마취과 의사다 |
| 빈칸 오답 wet·damp·tape·small·label 각 3회(W18 상한) | 사실이다. 바뀌는 문장의 빈칸을 다시 쓸 때 이 다섯을 피한다(§10) |

---

## 7. 표 — distractorsEn 품사가 다른 것, 정답으로도 맞는 오답, 정답의 다른 뜻을 쓴 오답

### 7-1. 품사가 다른 distractorsEn — 84단어, 오답 115개

정답과 품사가 다른 오답은 문장 빈칸·듣기에서 품사만 보고 지울 수 있다. 대안은 모두 정답과 같은 품사이고, `length_tell` 위반 0, 단어장 표제어·같은 단어의 남는 오답과 겹치지 않으며, 불쾌 낱말 목록(검사기 `OFFENSIVE_CHIPS` + 추가 목록)에 걸리지 않는다(`_reviewA_or-esu-grounding_pos.txt`). 처음 대안 가운데 남는 오답과 겹친 것(idle·work·document·rise·metal·tighten·range·reactivate·moisture·shift·magnet·rhythm·suspend·plan)과 불쾌 낱말(adult `addict`, choose `choke`)은 바꿔 넣었다. W16·W18에서 따로 바꾸는 오답은 이 표에 넣지 않았다. **(약)** — 결정 11 범위 안에서 B가 한 번에 바꾼다.

| 단어 (ko) | 지금 distractorsEn | 품사가 다른 오답 → 대안 |
|---|---|---|
| thigh (허벅지) | `thumb`, `thin` | `thin` → `thing` |
| skin (피부) | `skim`, `skip` | `skim` → `skit`, `skip` → `kin` |
| keep (유지하다) | `kneel`, `keen` | `keen` → `peep` |
| close (가까운) | `cloth`, `chose` | `cloth` → `cross`, `chose` → `coarse` |
| surgical (수술의) | `surgeon`, `sterile` | `surgeon` → `surreal` |
| bone (뼈) | `bond`, `born` | `born` → `cone` |
| place (놓다) | `plane`, `plate` | `plane` → `pace`, `plate` → `plead` |
| pad (패드) | `pat`, `paid` | `paid` → `pod` |
| whole (전체의) | `hole`, `hall` | `hole` → `holy`, `hall` → `hollow` |
| touch (닿다) | `tough`, `torch` | `tough` → `teach`, `torch` → `tow` |
| carry (전달하다) | `cherry`, `marry` | `cherry` → `curry` |
| well (잘) | `wall`, `wheel` | `wall` → `wholly`, `wheel` → `weakly` |
| back (되짚어) | `black`, `pack` | `black` → `aback`, `pack` → `barely` |
| low (낮은) | `law`, `load` | `law` → `slow`, `load` → `loud` |
| safe (안전한) | `save`, `sage` | `save` → `sane` |
| work (작동하다) | `walk`, `word` | `word` → `wake` |
| flat (평평한) | `float`, `flap` | `float` → `flaky`, `flap` → `fat` |
| evenly (고르게) | `eventful`, `evidently` | `eventful` → `eagerly` |
| check (점검하다) | `chuck`, `cheek` | `cheek` → `chase` |
| power (전원을 켜다) | `pour`, `tower` | `tower` → `cower` |
| active (활성화된) | `actor`, `acting` | `actor` → `native` |
| document (기록하다) | `doctor`, `dominate` | `doctor` → `decorate` |
| idle (사용하지 않는) | `ideal`, `idol` | `idol` → `irate` |
| leave (두다) | `live`, `leaf` | `leaf` → `heave` |
| loose (헐거운) | `lose`, `loop` | `lose` → `lousy`, `loop` → `lofty` |
| fire (화재) | `fine`, `fare` | `fine` → `fiber` |
| hazard (위험 요소) | `haphazard`, `hazelnut` | `haphazard` → `buzzard` |
| breathe (숨쉬다) | `bathe`, `breeze` | `breeze` → `breed` |
| hold (대다·보류하다) | `hole`, `hood` | `hole` → `hoard`, `hood` → `fold` |
| rise (올라오다) | `rice`, `rinse` | `rice` → `ride` |
| avoid (피하다) | `void`, `android` | `android` → `annoy` |
| conduct (전도하다) | `conducive`, `condemn` | `conducive` → `construct` |
| better (더 잘) | `bitter`, `butter` | `bitter` → `bigger`, `butter` → `bolder` |
| bony (뼈가 도드라진) | `bonus`, `bowl` | `bonus` → `bossy`, `bowl` → `phony` |
| metal (금속) | `medal`, `mental` | `mental` → `petal` |
| concentrate (집중시키다) | `concentric`, `contaminate` | `concentric` → `consecrate` |
| hip (고관절) | `hop`, `lip` | `hop` → `hut` |
| far (먼) | `fur`, `fair` | `fur` → `faint` |
| right (바로) | `write`, `ride` | `write` → `bright`, `ride` → `rigid` |
| capture (포집하다) | `capsule`, `culture` | `capsule` → `puncture`, `culture` → `caption` |
| nobody (아무도 ~않다) | `somebody`, `nowhere` | `nowhere` → `nothing` |
| tighten (강화하다) | `tighter`, `lighten` | `tighter` → `frighten` |
| move (옮기다) | `mood`, `mow` | `mood` → `prove` |
| adult (성인) | `adopt`, `adapt` | `adopt` → `adept`, `adapt` → `adroit` |
| child (아동) | `chill`, `chide` | `chill` → `chili`, `chide` → `chord` |
| weight (체중) | `wait`, `height` | `wait` → `freight` |
| range (범위) | `rage`, `arrange` | `arrange` → `rank` |
| full (완전한) | `fool`, `fall` | `fool` → `foul`, `fall` → `fuzzy` |
| pediatric (소아의) | `pediatrician`, `geriatric` | `pediatrician` → `pedantic` |
| wet (젖은) | `web`, `wit` | `web` → `wry`, `wit` → `weak` |
| fully (완전히) | `fool`, `fuel` | `fool` → `fondly`, `fuel` → `foully` |
| delicate (섬세한) | `delegate`, `dedicate` | `delegate` → `desolate`, `dedicate` → `dedicated` |
| choose (선택하다) | `choke`, `cheese` | `choke` → `chime`, `cheese` → `chase` |
| fit (맞다) | `fix`, `fat` | `fat` → `fib` |
| mean (의미하다) | `men`, `mind` | `men` → `moan` |
| poor (좋지 않은) | `pour`, `power` | `pour` → `pure`, `power` → `pale` |
| reactivate (재작동시키다) | `reactive`, `recreate` | `reactive` → `relocate` |
| safely (안전하게) | `safety`, `surely` | `safety` → `sadly` |
| shave (면도하다) | `shaven`, `shape` | `shaven` → `shove` |
| wipe (닦다) | `wine`, `white` | `wine` → `whip`, `white` → `wire` |
| moisture (습기) | `moisten`, `mixture` | `moisten` → `posture` |
| apply (부착하다) | `apple`, `reply` | `apple` → `ally` |
| reposition (다시 자세를 잡다) | `reproduce`, `proposition` | `proposition` → `repossess` |
| shift (밀리다) | `shaft`, `sift` | `shaft` → `shirk` |
| press (누르다) | `dress`, `price` | `price` → `prize` |
| file (제출하다) | `fine`, `film` | `fine` → `foil` |
| short (짧은) | `shirt`, `sort` | `shirt` → `sharp`, `sort` → `shy` |
| magnet (자석) | `magnify`, `magnate` | `magnify` → `magpie` |
| rhythm (심장 리듬) | `rhyme`, `rhythmic` | `rhythmic` → `ritual` |
| deactivate (차단하다) | `deactivation`, `decorate` | `deactivation` → `deviate` |
| remove (제거하다) | `remote`, `removal` | `remote` → `remodel`, `removal` → `revoke` |
| fuel (인화물) | `fur`, `foul` | `foul` → `feud` |
| saline (생리식염수) | `saliva`, `salient` | `salient` → `salon` |
| smell (냄새 맡다) | `spell`, `small` | `small` → `smile` |
| worse (더 나쁜) | `worth`, `worry` | `worth` → `wiser`, `worry` → `worn` |
| reach (손 닿는 곳) | `rich`, `teach` | `rich` → `ranch`, `teach` → `peach` |
| electrode (전극) | `electron`, `electric` | `electric` → `electorate` |
| secure (확보하다) | `secret`, `severe` | `severe` → `seclude` |
| trigger (유발하다) | `tiger`, `trimmer` | `tiger` → `trudge`, `trimmer` → `tinker` |
| suspend (정지시키다) | `suspect`, `suspense` | `suspense` → `spend` |
| defib (제세동기) | `defrost`, `deflate` | `defrost` → `debit`, `deflate` → `debris` |
| plan (계획하다) | `plant`, `plank` | `plank` → `plead` |
| expect (예상하다) | `expert`, `except` | `expert` → `expel`, `except` → `exert` |
| electrical (전기의) | `electorate`, `electronic` | `electorate` → `elective` |

### 7-2. 정답으로도 맞는 오답

| 단어 | 필드 | 오답 | 왜 정답으로 읽히나 | 고칠 값 | W |
|---|---|---|---|---|---|
| case | distractorsKo | `환자` | 9.3 ko가 "pediatric case"를 「소아 환자」로 옮긴다 | `일정` | W2 ★ |
| pass | distractorsKo | `이상 없다` | "passed the check" = 점검에서 이상 없다 | `반납하다` | W3 ★ |
| alternate | distractorsEn | `alternative` | "an alternative path"도 맞는 영어 | `altered` | W4 ★ |
| incident | distractorsEn | `accident` | accident report도 쓰이고 cue가 「사고」를 말한다 | `incidence` | W5 ★ |
| seat | distractorsEn | `sit` | cue 「제자리에 앉듯」 | `sear` | W6 ★ |
| alarm | distractorsEn | `alert` | 기기 alert도 cue에 맞는다 | `aroma` | W7 ★ |
| setting | distractorsEn | `setup` | 「값을 맞춰 둔 상태」로 읽힌다 | `seating` | W8 (중) |
| bump | distractorsEn | `pump` | "pump up the suction" | `dump` | W9 (중) |
| normal | distractorsEn | `nominal` | "reads nominal" | `neural` | W10 (중) |
| remove | distractorsKo | `옮겨 놓다` | 치워 없애는 것과 거의 같음 | `덮어 두다` | W11 (중) |
| plume | distractorsKo | `증기 구름` | 연기 기둥과 거의 같음 | `탄 자국` | W13 (중) |
| holster | distractorsEn | `holder` | cue가 「거치대」 | `bolster` | W15 (중) |
| clean·run·park·grab·extend | distractorsEn | `clear`·`rub`·`pack`·`grip`·`expand` | 문장 안에서 맞는 말로 읽힌다 | W16 | W16 (약) |
| surgeon·prep·evacuator·implant·ignition | distractorsKo | `전문의`·`세정제`·`흡인기`·`이식편`·`연소` | 뜻이 가깝다 | W17 | W17 (약) |

### 7-3. 정답 단어의 다른 뜻을 쓴 오답

| 단어 | 필드 | 오답 | 다른 뜻 | 고칠 값 | W |
|---|---|---|---|---|---|
| turn | distractorsKo | `돌려 잠그다·막다`, `돌려 열다·늘리다` | turn off, turn up — 둘 다 turn | `당겨 빼다·떼다`, `눌러 붙이다·막다` | W14 (중) |
| switch | distractorsKo | `스위치를 끄다·잠그다` | switch off도 switch | `손잡이를 돌리다·조이다` | W14 (중) |
| return | distractorsKo | `우회(돌아가는)` | 「돌아가는」이 return(되돌아가다)으로 읽힌다 | `분기(갈라지는)` | W12 (중) |

---

## 8. 기계적 전수 확인 결과

`_reviewA_or-esu-grounding_checks.py` → `_checks.txt`(295줄), 검사기 직접 호출 `_vcheck.py`(위반 0).

- **A. 단어(217).** 정답 영어가 cue에 나온 것 0. cue가 ko를 되풀이한 것 12(bone·well·evenly·unit·right·size·wet·nick·short·worse·therapy·extent) + 눈으로 찾은 secure 1 → W25. decoyChips 문자열 `True` 2(incision·incident) → W1 ★. 불쾌 조각 `cow` 2(cauterize·cautery) → W26. distractorsEn `fool`(full·fully)은 낮잡는 말이지만 흔한 일반어라 품사 표(§7-1)의 대안으로 함께 바꾼다. chips·decoyChips·distractorsEn 전부를 YAML 불리언 꼴(true·false·on·off·yes·no·y·n)과 불쾌 목록으로 훑었다 — 위 넷 말고 없다(chips의 `no`·`y` 조각은 문자열로 제대로 읽힌다). chips·decoyChips로 다른 경로를 만들어 정답이 되는 조합 0.
- **B. 문장 chunks·blank(126).** V5·V8·V9는 검사기 통과. 구 경계가 갈린 곳: keyPhrase 13(§9-3), 비KP 7(S12). 빈칸 오답이 정답보다 눈에 띄게 짧거나 긴 곳(blankLEN) — 1.0 `pads`, 2.0 `wrinkled`, 4.2 `brief`·`noisy`, 4.3·4.5 `bag`, 5.0 `drape`·`count`, 5.2 `glare`, 6.5 `dry`, 7.0 `bed`, 7.1 `spread`·`absorb`, 7.2 `pole`·`tray`, 9.0 `delays`·`records`, 9.3 `long`, 10.4 `no`, 12.2 `unplug`·`reset`, 12.5 `length`·`color`, 13.1 `dust`·`lint`, 16.3 `beep`·`stall`, 17.2 `blanket`·`drill`, 19.0 `routine`·`repeated`, 그리고 0.3 보기 `tape`. 검사기 W규칙은 통과한 것이라 B가 눈으로 한 번 보기만 한다(§10).
- **C. 뉘앙스.** slider 정답 위치 지금 {0:6, 1:8, 2:7} → 고친 뒤 {0:5, 1:9, 2:7}. 정답이 가장 긴 보기 지금 11/21 → 고친 뒤 13/21(62%, W20 상한 70%에 가까움). context 어색한 장면 위치 {0:7, 1:7, 2:7}, swap 정답 위치 {0:7, 1:7, 2:7}. context word는 21/21 문장에 나타남, swap before는 21/21 오답 하나와 같음. 오답이 같은 상황 학습자 문장과 거의 같은 slider 4개(0 [1] 0.78, 3 [1] 0.94, 14 [1] 0.75, 15 [0] 0.9) → N1·N3·N9·N10. 같은 상황 안에서 slider와 swap이 서로 반대로 가르치는 곳 1(상황 11) → N8.
- **D. 단어 쓰임.** 상황마다 12~23단어, 고아 단어 0. 이 검토의 문장 대안을 모두 받아들여도 고아 0(w-hold는 18.0·18.3, w-choose는 새 11.5, w-prep은 10.1~10.4, w-set은 1.1·새 11.3에 남는다). `example`이 바뀌는 문장을 가리키는 단어는 §10에 적었다.
- **E. swap before+보기 이어 읽기.** 21카드 모두 before 문장과 보기가 자연스럽게 이어진다. 내용 문제는 swap 11(N8) 하나.
- **F. 역할 단어(anesthesia·surgeon·magnet·ICD·oxygen·bipolar·holster·nozzle·suction·setting)가 든 문장·order 줄**을 모두 상황 persona와 대 보았다. 결과는 K1·K3~K6, S2·S3·S5·S6·S8~S11·S13과 seed 1·11·16·17·19 판정에 들어갔다. order 1의 `With that confirmed, we'll use the lowest setting that still works.`도 S3과 같은 문제다(§10).

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정

keyPhrase는 학습자(수술실 순회간호사)가 하는 말이다. tagline은 상대(persona)가 대화 화면에서 처음 하는 말이고, 서버 롤플레이 프롬프트에도 들어간다. 21상황마다 아래를 나란히 놓고 대조했다(`_reviewA_or-esu-grounding_seed.txt`).
- 정본 seed(`nurse/topics/or.yaml`, `theme: or-esu-grounding`)의 persona·tagline·brief·goals
- 첫 keyPhrase(X.0)와 order 첫 줄
- 뉘앙스 카드가 적은 청자(slider cue·swap who·context 장면 who)

**slider cue와 swap who의 청자는 21상황 모두 persona.sub와 같다**(slider 6 cue만 화살표가 거꾸로 적혔다 — N6). 그래서 묶음 11·12의 선택 A(persona.sub를 뉘앙스 청자로 바꾸기)와 선택 B(sub는 두고 tagline만)가 이 주제에서는 **같은 결과**다. 같은 직군 13상황(0·1·2·5·6·7·9·10·13·14·15·18·20)도 sub를 바꾸지 않고 tagline·speakingStyle만 고치기를 권한다. 다만 상황 1은 keyPhrase의 청자가 집도의라서 **선택 C(sub를 집도의로)**를 따로 비교했다.

| 상황 | persona(상대) | tagline의 목소리 | brief·goals가 말하는 학습자 | 첫 KP(X.0) | order 첫 줄 | 판정 |
|---|---|---|---|---|---|---|
| 0 접지 패드 부착 | 신규 순회간호사, `배우려는 태도`·`위치를 확인받는다` | **학습자의 지시**(KP 0.0·0.1 내용, 0.3과 0.56). 배우는 쪽이 가르치는 쪽에게 지시한다 | 근육이 많은 깨끗한 자리를 고르는 쪽 | `Pick a spot with good muscle, like the thigh.` | `Let's pick a spot with good muscle near the site.` | **(나)+(다)** |
| 1 출력 설정 | 순회간호사, `확인을 철저히 함`·`설정을 복창한다` | **=1.3**. speakingStyle이 학습자 몫(복창)을 상대에게 준다 | 집도의 값을 확인하고 복창하는 쪽 | `What settings do you want for cut and coag?` — **집도의에게 묻는 말** | 1.0과 같음 | **(나)+(다)**, KP 1.0·1.1의 청자가 persona와 다름 |
| 2 밀착 확인 | 순회간호사, `세심함`·`점검 항목을 짚는다` | **≈2.3·order 첫 줄**(0.69·0.68, 손으로 훑으라는 지시) | 가장자리 들뜸을 확인하는 쪽 | `Check that all edges are flat with no lifting.` | `Run your hand around the pad edge.` | **(나)+(다)** |
| 3 작동 점검 | 생체의공 담당자, `기계에 밝음`·`점검 결과를 알린다` | **≈3.3**(0.79, 학습자의 제안). speakingStyle이 3.2(결과 보고)를 상대에게 준다 | 작동과 알람을 점검하는 쪽 | `Power it on and confirm the tone works.` | 3.0과 같음 | **(가)(약)+(나)+(다)** |
| 4 holster | 스크럽테크, `안전 습관이 몸에 뱀`·`습관을 상기시킨다` | **≈4.3**(0.78). persona가 학습자(상기시키는 쪽)를 묘사 | holster에 넣게 하는 쪽 | `Always holster the pencil when it's idle.` | `A loose active pencil on the drapes can catch fire.` | **(나)+(다)** |
| 5 연기 배출 | 순회간호사, `직원 안전을 챙김`·`장비 사용을 권한다` | **=5.3**. persona가 학습자(권하는 쪽)를 묘사 | 배출기를 켜고 흡인구를 가까이 두는 쪽 | `Switch on the smoke evacuator before we cauterize.` | 5.0과 같음 | **(나)+(다)** |
| 6 부위 선택 | 선임 순회간호사, `판단이 빠름`·`근거와 함께 지목한다` | **학습자의 기준 제시**(6.1·6.3·6.4 내용, order 첫 줄 0.49) | 근육 위를 고르고 뼈·흉터·털을 피하는 쪽 | `Muscle conducts better and spreads the current.` | `Let's pick an area with good muscle for the pad.` | **(나)+(다)** |
| 7 금속 이식물 | 순회간호사, `위험 요소를 미리 챙김`·`해부 위치를 설명한다` | **≈7.3·order 첫 줄**(0.73) | 전류 경로가 금속을 피하게 두는 쪽 | `Place the pad so current avoids the implant.` | `She has a hip implant, so let's watch the current path.` | **(나)+(다)** |
| 8 연기 흡입 저감 | 스크럽테크, `환경에 민감함`·`조정을 제안한다` | **≈8.4·order 첫 줄**(0.70), 8.3 내용. persona가 학습자(조정을 제안하는 쪽)를 묘사 | 흡인구 위치·흡입력을 조정하는 쪽 | `The evacuator nozzle needs to be right at the tip.` | `The plume is drifting toward the team.` | **(나)+(다)** |
| 9 소아 패드 | 소아 순회간호사, `아이에게 세심함`·`크기를 강조한다` | **=9.3=order 첫 줄** | 체중에 맞는 소아 패드를 고르는 쪽 | `An adult pad on a child concentrates the current.` | 9.3과 같음 | **(나)+(다)** |
| 10 습기·소독액 | 순회간호사, `꼼꼼하게 점검함`·`위험을 짚어 말한다` | **≈10.3**(0.89) | 고인 소독액을 없애고 말리는 쪽 | `Wet skin under the pad can cause a burn.` | `Wick away any pooled prep before we drape.` | **(나)+(다)** |
| 11 단극·양극 | 스크럽테크, `기술적 이해가 깊음`·`차이를 설명한다` | **=11.3=order 2번째 줄**. 학습자가 모드를 정하는 말 | 조직에 맞는 모드를 **선택**하는 쪽(goals[0]) — [범위] | `Bipolar keeps the current between the tips.` | `Let's choose the mode that fits this tissue.` | **(나)+(다)+[범위]** |
| 12 오류 알람 | 생체의공 담당자, `침착하게 원인 추적`·`단계적으로 점검한다` | **=12.3**(order 첫 줄 0.78) | 알람 뜻을 확인하고 원인을 찾는 쪽 | `That alarm means the pad contact is poor.` | `The unit's throwing a pad contact alarm.` | **(가)(약)+(나)+(다)** |
| 13 피부 준비 | 순회간호사, `준비를 철저히 함`·`순서대로 안내한다` | **=13.3**. persona가 학습자(안내하는 쪽)를 묘사 | 털을 자르고 피부를 준비하는 쪽 | `Clip, don't shave, to avoid nicks.` | 13.0과 같음 | **(나)+(다)** |
| 14 이동 후 재확인 | 순회간호사, `빠짐없이 확인함`·`체크리스트처럼 말한다` | **≈14.3=order 첫 줄**(0.92) | 체위 변경 뒤 접촉을 다시 보는 쪽 | `After repositioning, always recheck the pad.` | `We repositioned him, so let's recheck the pad hasn't shifted.` | **(나)+(다)** |
| 15 화상 발견 | 선임 순회간호사, `책임감 강함`·`상황을 명확히 보고한다` | **≈15.3·order 첫 줄**(0.75). 학습자가 발견해 보고할 화상을 상대가 먼저 말한다 | 화상을 확인하고 멈추고 보고하는 쪽 | `I see a burn where the pad was seated.` | `There's a burn under the grounding pad, let's stop right now.` | **(나)+(다)** |
| 16 심박동기 | 마취과 의사, `신중하고 결단력 있음`·`지시를 명확히 한다` | **≈16.3·order 첫 줄**(0.78). 「let's alert anesthesia now」 — **마취과 의사가 자기 직군을 3인칭으로** 부른다 | 간섭을 알리고 대비를 조율하는 쪽 | `Monopolar EMI can disrupt his pacemaker.` | `He has a pacemaker, so monopolar could interfere.` | **(나)+(다)** |
| 17 화재 위험 | 스크럽테크, `위험에 기민함`·`짧고 강하게 외친다` | **=17.3=order 첫 줄**. persona가 학습자(외치는 쪽)를 묘사 | 소작기를 멈추고 산소·인화물을 통제하는 쪽 — 산소는 [범위] | `Deactivate the ESU, we have an ignition risk.` | 17.3과 같음 | **(나)+(다)** |
| 18 접지 실패 | 순회간호사, `문제 해결에 집중함`·`대안을 빠르게 제시한다` | **≈18.4·order 첫 줄**(0.78·0.66). speakingStyle이 학습자 몫(대안 제시) | 소작을 멈추고 대체 접지를 확보하는 쪽 | `The return electrode isn't reading, hold cautery.` | `The return pad failed mid-case, so let's hold cautery.` | **(나)+(다)** |
| 19 ICD | 마취과 의사, `위험 관리에 철저함`·`대비책을 지시한다` | **≈19.3**(0.88). 학습자가 묻고 알릴 ICD 대비를 상대가 먼저 정한다 | ICD 위험을 알리고 대비를 조율하는 쪽 | `Cautery could trigger an inappropriate ICD shock.` | `She has an ICD, so let's plan ahead before we use cautery.` | **(나)+(다)** |
| 20 전기 손상 | 선임 순회간호사, `관찰력이 뛰어남`·`소견을 체계적으로 전달한다` | **≈20.4·20.3**(0.72·0.58). speakingStyle이 학습자 몫(소견 전달) | 범위를 평가하고 보고하는 쪽 | `This burn extends beyond the pad site.` | 20.0과 같음 | **(나)+(다)** |

**판정 요약.** (가)는 약하게 둘(3·12, 상대가 생체의공 담당자인데 학습자가 점검을 지시·판정). (나)+(다)는 21상황 전부다. ✓로 둘 상황은 없다.

**선택 비교(상황 1·3·12).**
- **상황 1 — 선택 C(권고, 중):** persona.sub를 `순회간호사` → `집도의`로. KP 1.0("What settings do you want…")·1.1("I'll set it and read it back to you.")은 집도의에게 하는 말이라, 상대를 집도의로 바꾸면 keyPhrase를 그대로 둔 채 대화가 맞는다. 비용: 뉘앙스 1(slider cue·swap who·context 맞는 장면)은 `순회간호사 → 순회간호사`로 남아 persona와 달라진다. B가 그대로 두거나(집도의에게 묻고 나서 동료와 확인하는 다른 장면으로 읽힘) 청자를 집도의로 고쳐 쓴다. 1.3은 집도의를 3인칭으로 부르게 되므로 S2로 고친다. 또 KP 1.2(`Lowest effective setting keeps the patient safer.`)와 1.4(S3 대안 `The lowest setting that still works is the safest.`)가 간호사가 집도의에게 원칙을 일러 주는 말이 된다 — 출력은 집도의가 정한다는 원칙을 상기시키는 정도라 두어도 되지만(약), B가 order 1에서 이 두 줄을 집도의 값 복창 뒤에 두어 "값을 정한 뒤의 확인"으로 읽히게 한다.
- **상황 1 — 선택 B(대안):** sub는 두고 tagline을 `The surgeon's gowned and at the table — want to grab his settings?`, speakingStyle `설정을 복창한다` → `집도의 쪽을 챙긴다`. 이 경우 1.0·1.1을 동료에게 하는 꼴이 되어 화자 문제가 남는다.
- **상황 3·12 — 선택 B(권고):** 생체의공 담당자를 두고, tagline을 학습자가 부른 담당자가 와서 묻는 말로 바꾼다. 그러면 3.0·3.1·12.1은 "무엇을 봐 달라"는 요청으로, 3.2·12.0은 학습자가 본 결과·알람 표시를 전하는 말로 읽힌다. 선택 A′(sub를 순회간호사로)는 뉘앙스 문자열 상황 3에서 8개, 상황 12에서 4개와 slider 12 재작성이 필요해 권하지 않는다.

**새 tagline의 원칙.**
- 상대가 그 장면에서 할 수 있는 말: 질문, 진행 상황, 또는 학습자가 바로잡을 **틀린 제안**(4·6·18 — 같은 상황 swap·slider 오답과 같은 방향이라 오답은 그대로 오답이다).
- 학습자의 지시·판단·보고를 먼저 말하지 않는다. 첫 KP와 order 첫 줄이 그 말에 대한 답으로 이어진다.
- 상대가 할 수 있는 일만 말한다(스크럽테크는 비멸균 본체·패드를 만지지 않음, 마취과 의사는 소작기를 쓰지 않음).
- `_reviewA_or-esu-grounding_tagwrong.txt`로 대조했다. (1) 유사도: 같은 상황의 문장 en·order 줄·slider 보기·swap 보기(지금 값)와 견줘 최대 0.59(상황 10, slider 정답 `Is the prep fully dry before we drape?` — 상대의 질문이라 학습자 몫을 말하지 않음). 첫 KP와 겹치는 내용어는 `check`·`pad`·`pencil`·`alarm`·`cautery` 같은 장면 낱말뿐이다. (2) 오답 대조: 같은 상황 6문장의 distractorsKo·빈칸 오답·decoy를 tagline 옆에 늘어놓고 눈으로 읽었다(2차 출력). 처치·물건을 말하는 tagline(4 수술포 위, 6 엉덩뼈 위, 15 새 패드, 18 출력 올리기, 20 옮기기 전)은 상대의 틀린 제안이나 상황 설명이라 그 상황 오답을 정답으로 만들지 않는다. 부딪힌 곳은 하나다 — 처음 안의 tagline 9 `open a grounding pad`가 9.5 빈칸 오답 `open`과 겹쳐 `get`으로 바꿨고, 그 오답은 원래부터 정답으로 읽혀 S14로 고친다. 이 검토의 새 보기(N·S·K 대안)는 tagline과 따로 대조하지 않았다 — 모두 학습자 쪽 말이라 tagline이 그것을 먼저 말하는지만 보았다.

| 상황 | 현재 값 | 문제 | 제안 값(바꿀 것만) | 권고 | 부딪히는 오답 |
|---|---|---|---|---|---|
| 0 | tagline `Place the grounding pad on clean, dry skin over good muscle mass.` | 신규 동료가 학습자에게 위치를 지시. KP 0.0·0.1을 먼저 말함 | tagline `I've got the grounding pad — where should I put it?` (다른 필드는 그대로 — `배우려는 태도`·`위치를 확인받는다`와 맞음) | ★ | 없음 |
| 1 | sub `순회간호사`, personality `확인을 철저히 함`, speakingStyle `설정을 복창한다`, tagline =1.3 | 복창은 학습자 몫. 1.0·1.1의 청자는 집도의 | **선택 C:** sub `집도의`, personality `바쁨`, speakingStyle `값을 짧게 말한다`, tagline `I'm ready to start — is the cautery set up?` (S2·S3 함께) / 선택 B: 위 대안 | (중) C | 없음. C면 1.3을 S2로 |
| 2 | speakingStyle `점검 항목을 짚는다`, tagline `Run your hand around the pad edge to make sure it's fully adhered.` | 학습자가 할 점검 지시를 상대가 함 | speakingStyle `확인 방법을 묻는다`, tagline `Pad's on — what should we check before we start?` | ★ | 없음 |
| 3 | speakingStyle `점검 결과를 알린다`, tagline `Let's test the unit and check the alarms before the incision.` | 학습자의 제안(3.3)을 상대가 먼저. 결과 보고(3.2)도 상대 몫으로 적힘 | speakingStyle `요청을 받아 함께 확인한다`, tagline `You called about the ESU tone sounding off?` (무엇을 언제 볼지는 학습자가 말하게 둔다) | (중) B | 없음 |
| 4 | personality `안전 습관이 몸에 뱀`, speakingStyle `습관을 상기시킨다`, tagline `When it's not in use, park the active electrode in its holster.` | persona가 학습자를 묘사. tagline ≈4.3 | personality `손이 빠름`, speakingStyle `일을 서둘러 처리한다`, tagline `He's done with the pencil for now — I'll just set it down on the drapes.` | ★ | swap 4 오답 `It's fine on the drapes…`와 같은 방향 — 상대의 틀린 제안이라 오답은 그대로 오답 |
| 5 | speakingStyle `장비 사용을 권한다`, tagline =5.3 | 학습자 문장과 같은 문자열 | speakingStyle `진행을 알린다`, tagline `The surgeon's about to start cauterizing — anything left before we go?` | ★ | 없음 |
| 6 | speakingStyle `근거와 함께 지목한다`, tagline `Let's pick a well-muscled area and avoid bony or scarred skin.` | 학습자의 기준(6.1·6.3·6.4)을 상대가 먼저 말함 | speakingStyle `빠르게 정한다`, tagline `Let's put the pad right over his hip bone — it's closest to the site.` (slider 6 cue "선임이 패드 자리를 뼈가 튀어나온 쪽으로 잡았다"와 맞음) | ★ | 6.2 `Keep it as close to the site as practical.`(0.45)와 "가까이"가 겹치지만 학습자 KP는 뼈를 피하라는 쪽이라 충돌 없음 |
| 7 | speakingStyle `해부 위치를 설명한다`, tagline `She has a hip implant, so keep the current path away from that metal.` | 학습자의 판단(7.0·7.3)을 상대가 먼저. speakingStyle도 상대가 위치를 설명하게 만든다 | speakingStyle `위치를 묻는다`, tagline `I've got the pad ready — where do you want it on her?` | ★ | 없음 |
| 8 | personality `환경에 민감함`, speakingStyle `조정을 제안한다`, tagline `Let's tighten up smoke capture, the plume is drifting toward the team.` | persona가 학습자를 묘사, tagline ≈8.3·8.4 | personality `수술 보조에 집중함`, speakingStyle `짧게 답한다`, tagline `The surgeon's going to be on the cautery for a while with this one.` | ★ | 없음 |
| 9 | speakingStyle `크기를 강조한다`, tagline =9.3 | 학습자 문장과 같은 문자열 | speakingStyle `필요한 것을 묻는다`, tagline `I'm about to get a grounding pad for her — anything I should know?` | ★ | 9.5 빈칸 오답 `open`(`before you open a pad`)은 지금도 정답으로 읽힌다 — tagline에 open을 쓰지 않았고, 빈칸은 S14로 고친다 |
| 10 | speakingStyle `위험을 짚어 말한다`, tagline `Let's make sure no prep solution pooled under the pad or the drapes.` | ≈10.3 | speakingStyle `다음 순서를 묻는다`, tagline `Prep's on — what's next before we drape?` | ★ | 없음(slider 10 정답과 0.59지만 상대의 질문) |
| 11 | speakingStyle `차이를 설명한다`, tagline =11.3, brief `조직과 상황에 맞게 mono·bipolar를 선택하세요.`, goals[0] `조직과 위험도에 맞는 모드를 선택한다` | 학습자가 모드를 정한다 — [범위](모드는 집도의가 정함). slider 11과 어긋남 | speakingStyle `준비 상황을 알린다`, tagline `I've got the monopolar pencil set up like usual — anything else?` (스크럽테크는 비멸균 패드를 붙이지 않으므로 pad는 넣지 않는다), brief `집도의가 정한 mono·bipolar 모드를 확인하고 준비하세요.`, goals[0] `집도의가 고른 모드를 확인하고 준비한다` | ★[범위] | 없음. 11.3은 S5로 |
| 12 | speakingStyle `단계적으로 점검한다`, tagline =12.3 | 학습자 문장과 같은 문자열 | tagline `Got your page about a pad alarm — what's the unit doing?` (speakingStyle은 그대로 둬도 됨) | (중) B | 없음 |
| 13 | speakingStyle `순서대로 안내한다`, tagline =13.3 | 학습자 문장과 같은 문자열 | speakingStyle `방법을 묻는다`, tagline `There's a lot of hair where the pad goes — how do you want to handle it?` | ★ | 없음 |
| 14 | speakingStyle `체크리스트처럼 말한다`, tagline ≈14.3 | 학습자 문장과 0.92 | speakingStyle `진행을 묻는다`, tagline `He's turned and secured — what do you want to do next?` | ★ | 없음 |
| 15 | speakingStyle `상황을 명확히 보고한다`, tagline `There's a burn under the grounding pad, stop and let's get this documented.`, goals[1] `상처를 관리하고 사건을 보고한다` | 학습자가 발견할 화상을 상대가 먼저 말함. goals[1]의 "상처를 관리" 는 의사 오더 | speakingStyle `확인을 부탁한다`, tagline `I pulled the old pad off so we can put a new one on — can you take a look?` (소작을 계속 쓰는 수술 중에 패드를 바꾸려고 뗀 장면 — 15.0 "was seated", 15.1 "Stop cautery", slider 15 cue "패드를 뗐더니"와 맞음), (약) goals[1] `상처 처치를 요청하고 사건을 보고한다` | ★ | 없음 |
| 16 | tagline `He has a pacemaker, so monopolar could interfere, let's alert anesthesia now.` | 마취과 의사가 자기 직군을 3인칭으로 부르고, 학습자가 알릴 내용(16.0·16.3)을 먼저 말함 | tagline `Induction went smoothly — anything you need before they start?` (다른 필드는 그대로) | ★ | 없음. 16.4는 S9로 |
| 17 | speakingStyle `짧고 강하게 외친다`, tagline =17.3, goals[1] `산소와 인화물을 통제한다` | 학습자 문장과 같은 문자열. 산소 통제는 마취과 몫 | speakingStyle `놀라서 묻는다`, tagline `Something smells off over here — is that the pencil?`, (약)[범위] goals[1] `마취과에 산소 조절을 요청하고 인화물을 치운다` | ★ | 없음 |
| 18 | speakingStyle `대안을 빠르게 제시한다`, tagline `The return pad failed mid-case, let's secure an alternate path before we cauterize again.` | 학습자가 정할 멈춤·대안을 상대가 먼저 | speakingStyle `급하게 해결하려 한다`, tagline `The surgeon says the cautery isn't working — should I turn the power up?` | ★ | swap 18 오답 `Just turn the output up…`과 같은 방향 — 상대의 틀린 제안이라 오답은 그대로 오답 |
| 19 | tagline `She has an ICD, so let's disable therapy before we use cautery to avoid a shock.` | 학습자가 알리고 물을 내용을 상대가 먼저 정함 | tagline `She's under and stable — what do you need from me before the surgeon starts?` | ★ | 없음 |
| 20 | speakingStyle `소견을 체계적으로 전달한다`, tagline `There's more tissue damage than expected, let's assess the full extent of this electrical injury.` | 학습자의 소견(20.3·20.4)을 상대가 먼저 | speakingStyle `차분히 부탁한다`, tagline `The pad's off — can you check her skin there before we move her?` | ★ | 없음 |

**이어짐 확인.** 새 tagline 뒤에 첫 KP를 이어 읽었다: 0 "어디 붙일까요?" → "근육 좋은 자리를 고르세요", 2 "무엇을 확인할까요?" → "가장자리가 평평한지 확인하세요", 4 "수술포 위에 둘게요" → "쉴 때는 holster에", 6 "뼈 위에 붙이자" → "근육이 전도가 더 좋다", 3 "알림음 때문에 부르셨죠?" → "전원을 켜고 알림음이 나는지 봐 주세요", 9 "패드 가지러 가요, 알아 둘 것 있어요?" → "아이에게 성인 패드는…", 11 "평소처럼 단극 펜슬 준비했어요" → "양극은 전류를 끝 사이에 둔다"(집도의가 양극을 원한다는 전달은 S5·11.3으로), 15 "뗐는데 봐 줄래요?" → "패드 자리에 화상이 보입니다", 16 "필요한 것 있어요?" → "단극 EMI가 심박동기를 방해할 수 있습니다", 17 "냄새가 나요" → "소작기를 멈추세요", 18 "출력 올릴까요?" → "접지 전극이 안 읽히니 소작을 멈추세요", 19 "무엇이 필요해요?" → "소작이 ICD 방전을 일으킬 수 있습니다", 20 "피부 봐 줄래요?" → "화상이 패드 자리를 넘었습니다". 모두 자연스럽게 이어진다.

### 9-2. keyPhrase 문장 결정

keyPhrase 63문장을 모두 판정했다. 기준은 지난 오너 결정이다(간호사가 의사·마취과 몫을 하는 말은 묻기·요청 꼴로, 사실이 틀린 처치는 바꾸기, 위기에서 누구나 하는 말은 유지, 상대를 그 앞에서 3인칭으로 부르지 않기, 표현만 어색하면 유지). 대안 chunks는 `_reviewA_or-esu-grounding_alt.py`에서 `assembles_to`(V5)·`meaningful_chunks`/`min_chunks_for`(V8)·`dangling_chunks`(V9)·`word_appears`로 모두 통과를 확인했다.

| K | 문장 | 현재 en | 문제 | 대안 en · chunks · words · ko | 권고 | 연쇄 영향 |
|---|---|---|---|---|---|---|
| K1 | 8.1 | `Bump up the suction so we capture the plume.` | [범위] 상대가 스크럽테크다. 흡입력은 **비멸균 본체**에서 맞추므로 스크럽한 테크가 할 수 없다. 학습자(순회간호사)가 할 일이다 | `I'll bump up the suction so we capture the plume.` · `["I'll bump up","the suction","so we capture","the plume","."]` · words 그대로 `[w-bump,w-suction,w-capture,w-plume]` · ko `연기를 잡도록 흡입력을 올릴게요.` | **바꾸기(중)** | 8.1 v46 필드. w-bump·w-suction·w-capture `example`·`exKo`. order 8 4번째 줄 → `With the nozzle there, I'll bump up the suction to capture the rest.` |
| K2 | 9.0 | `An adult pad on a child concentrates the current.` | 체중으로 고른다는 것은 원문 확인(F4·F6·F7)이지만, 성인 패드가 전류를 "몰리게 한다"는 기전은 **확인 못 함**(F13). 범용 패드는 영아에게도 쓰일 수 있고(F5), 많은 아동은 성인 패드 체중 범위 안에 든다. 단정형이라 "아이에게 성인 패드를 쓰면 언제나 몰린다"로 읽힌다. **오류로 단정하지 않는다** | `An adult pad that doesn't fit a child can concentrate the current.` · `["An adult pad","that doesn't fit","a child","can concentrate","the current","."]` · words `[w-adult,w-pad,w-fit,w-child,w-concentrate,w-current]` · ko `아이에게 맞지 않는 성인용 패드는 전류를 한곳에 모을 수 있습니다.` | **바꾸기(약)** — 기전 확인 못 함 | 9.0 v46 필드. w-adult·w-child `example`·`exKo`. 유지해도 N7(slider 9 why)·C2(context 9 어색한 장면)는 고친다 |
| K3 | 16.1 | `Switch to bipolar or use short bursts.` | [범위] 상대가 마취과 의사인데 학습자가 처치를 지시한다. 전기수술기는 집도의가 쓰고, 방법은 마취과·CIED 팀 처방을 따른다(F2 원문). 내용 자체(양극, 짧게 끊어)는 F2 원문과 맞다 | `Can we switch to bipolar or use short bursts?` · `["Can we switch","to bipolar","or use","short bursts","?"]` · words 그대로 `[w-switch,w-bipolar,w-short,w-burst]` · ko `양극으로 바꾸거나 짧게 끊어 쓸 수 있을까요?` | **바꾸기(중)** | 16.1 v46 필드. w-short·w-burst `example`·`exKo`. order 16 4번째 줄 → `Until then, can we switch to bipolar or use short bursts?` |
| K4 | 17.1 | `Turn down the oxygen and remove the fuel source.` | [범위] 상대가 스크럽테크다. **산소는 마취과 몫**(F1 원문)이라 테크가 줄일 수 없다. 선례 core-safety-or "ask anesthesia to lower the oxygen". 인화물 치우기는 스크럽테크도 한다(F1) | `I'll ask anesthesia to turn down the oxygen — remove the fuel source.` · `["I'll ask anesthesia","to turn down","the oxygen","— remove","the fuel source","."]` · words `[w-anesthesia,w-turn,w-oxygen,w-remove,w-fuel,w-source]` · ko `마취과에 산소를 줄여 달라고 할게요 — 인화물을 치워 주세요.` | **바꾸기(중)** | 17.1 v46 필드. w-oxygen·w-remove·w-fuel `example`·`exKo`. order 17 2번째 줄. 유지하면 slider 17 why·swap 17 why(「산소 조절은 마취과가」)와 어긋남 |
| K5 | 17.2 | `Get the fire extinguisher and saline ready.` | [범위](약~중) 상대가 스크럽테크다. 스크럽한 테크는 필드 밖 소화기를 가지러 갈 수 없다. 식염수는 필드에 있다 | `Have saline ready — I'll grab the fire extinguisher.` · `["Have saline ready","—","I'll grab","the fire extinguisher","."]` · words `[w-saline,w-ready,w-grab,w-fire,w-extinguisher]` · ko `식염수를 준비해 두세요 — 소화기는 제가 가져올게요.` | **바꾸기(약~중)** | 17.2 v46 필드. w-extinguisher·w-saline `example`·`exKo`. order 17 3번째 줄 → `In case it ignites anyway, have saline ready — I'll grab the fire extinguisher.` |
| K6 | 19.1 | `We should suspend the ICD with a magnet or programming.` | [범위] 상대가 마취과 의사인데 ICD 정지 방법을 학습자가 단정한다. CIED 팀이 처방하고 마취과가 정한다(F2 원문). slider 19는 바로 이런 단정([2] `…therapy must be off before cautery.`)을 틀렸다고 가르친다 | `Should we suspend ICD therapy with a magnet or programming?` · `["Should we suspend","ICD therapy","with a magnet","or programming","?"]` · words `[w-suspend,w-icd,w-therapy,w-magnet,w-programming]` · ko `자석이나 프로그래밍으로 ICD 치료 기능을 정지할까요?` | **바꾸기(중)** | 19.1 v46 필드. w-suspend·w-programming `example`·`exKo`. order 19 2번째 줄. 유지하면 slider 19 [2]·why를 고쳐야 함 |

**유지 권고(한 줄씩).**
- 0.0 유지(chunks는 §9-3). 0.1 유지. 0.2 유지 — "수술 부위 가까이, 뼈 위는 피함"은 F4 원문과 같다.
- 1.0·1.1 유지 — 집도의에게 묻고 복창하는 말이라 seed 선택 C(상대를 집도의로)로 맞춘다. 1.2 유지 — 원칙 진술이고 수치가 없다.
- 2.0·2.1·2.2 유지 — F4 원문(들뜸·틈 없이 고르게).
- 3.0·3.1·3.2 유지 — seed 선택 B(담당자를 불러 함께 확인하는 장면)로 맞춘다. (가)는 약함.
- 4.0 유지 — 순회간호사가 스크럽테크에게 holster를 상기시키는 말이라 멸균 필드 일을 테크에게 맡긴 것이다(F3·F11). ko는 KO5. 4.1·4.2 유지.
- 5.0 유지. 5.1 유지(약) — 상대가 비멸균 순회간호사지만 "흡인구를 발생원 가까이 둔다"는 규칙 진술로 읽힌다(직접 잡으라는 말은 5.4 — S4). 5.2 유지(chunks §9-3).
- 6.0 유지 — 근육이 전도가 좋다는 것은 2차 자료(F12)와 맞고 F4·F5 원문(근육 위)과 같은 방향이다. 6.1 유지(F3·F4·F5 원문). 6.2 유지(F4 원문).
- 7.0 유지(F2·F3 원문). 7.1 유지 — 2차 자료와 맞고, 원문은 금속 위를 피하라고만 한다(F4). 7.2 유지.
- 8.0 유지 — 스크럽테크에게 흡인구 위치를 말하는 것이라 할 수 있는 일이다. 8.2 유지.
- 9.1 유지(F6·F7 원문 — 체중·나이 기준). 9.2 유지.
- 10.0·10.1·10.2 유지(F1·F5·F11).
- 11.0 유지(F2 원문 — 양극은 장치에 직접 대지 않으면 EMI 없음). 11.1 유지 — 양극은 귀환 전극이 필요 없다. 11.2 유지(F2 원문 "use bipolar whenever possible").
- 12.0·12.1·12.2 유지 — seed 선택 B. 12.1은 (약) 경계 — 환자 피부 위 패드 가장자리는 간호사가 보는 곳이지만, 케이블과 함께 "봐 달라"는 요청으로 읽힌다.
- 13.0 유지 — 클리퍼 사용은 2차 자료(F10·F12)와 맞다. 13.1 유지. 13.2 유지(ko는 KO3, words는 W27).
- 14.0·14.1 유지. 14.2 유지 — 2차 자료(F9·F10)와 맞다. ko는 KO1.
- 15.0 유지 — "was seated"는 뗀 뒤의 말이다. tagline 15를 수술 중 패드를 바꾸려고 뗀 장면으로 맞추면 15.1 "Stop cautery"와 시점이 맞는다. 15.1 유지 — 위기에서 멈추고 알리는 말. 15.2 유지 — "We need"는 필요를 말한 것이고 사진은 기관 정책을 따른다(2차).
- 16.0 유지(F2 원문). 16.2 유지(약) — 「Anesthesia,」는 상대를 부르는 호격이라 3인칭이 아니다.
- 17.0 유지 — 위기에서 멈추라는 말은 누구나 한다(F1). ko는 KO6.
- 18.0 유지 — 위기에서 멈추기. 18.1 유지(ko는 KO2). 18.2 유지.
- 19.0 유지(F2 원문). 19.2 유지(약) — F2 원문은 외부 제세동 장비를 즉시 쓸 수 있게 하고 일부 환자는 미리 패드를 붙인다고 한다. 마취과 의사에게 명령형이지만 준비물을 챙기는 말이다.
- 20.0·20.1 유지. 20.2 유지 — 위기에서 알리기(누구나). 협진은 "may need"라 결정이 아니다. tagline 20으로 시점을 맞춘다. ko는 KO4.

**유지할 때 고칠 것(따로).**
- K2(9.0)를 유지해도: slider 9 why의 기전 문구(「접촉이 한곳에 몰릴 수 있어서」)를 빼고 "제조사 체중 범위에 맞춰 고른다"만 남긴다(N7). context 9 어색한 장면의 기전 문장(「higher current density over a smaller contact area」)을 기전 없이 다시 쓴다(C2).
- K1(8.1)을 유지하면: order 8 4번째 줄 `…bump up the suction…`도 스크럽테크에게 시키는 말로 남는다. 최소한 (약)으로 표시해 둔다.
- K3(16.1)을 유지하면: order 16 4번째 줄 `Until we hear back, switch to bipolar or use short bursts.`가 마취과 의사에게 지시로 남는다. 줄만이라도 `Until then, can we switch to bipolar or use short bursts?`로.
- K4(17.1)를 유지하면: slider 17 why·swap 17 why(「산소 조절은 마취과가」)와 어긋나므로, 그 why에 "학습자는 마취과에 알린다"를 분명히 하거나 order 17 2번째 줄을 `I'll ask anesthesia to turn down the oxygen.`으로.
- K6(19.1)을 유지하면: slider 19 [2](`She has an ICD, so therapy must be off before cautery.`)와 why(「'꺼야 한다'고 단정하면 의사의 결정을 대신」)가 KP와 정면으로 어긋난다. [2]를 다른 지나친 말로 바꾸고 why를 고쳐야 한다.
- 16.2를 유지할 때: 고칠 것 없음. 17.0을 유지할 때: ko만 KO6.

### 9-3. keyPhrase chunks 구 경계(보고만)

keyPhrase chunks에서 구를 가운데서 끊었거나 기능어가 매달린 곳이다. en은 그대로 두고 chunks만 바꾸는 안이다(사용자 결정). 대안은 모두 V5·V8·V9를 통과했다(`_reviewA_or-esu-grounding_alt.txt`의 R 줄).

| 문장 | 현재 chunks | 끊긴 곳 | 대안 chunks |
|---|---|---|---|
| 0.0 | `Pick a spot / with good muscle / , like / the thigh / .` | 쉼표가 다음 덩어리 머리에 붙음(`, like`) | `["Pick a spot","with good muscle,","like","the thigh","."]` |
| 9.2 | `Confirm full skin contact / on smaller / anatomy / .` | 명사구 `smaller anatomy`가 갈림 | `["Confirm","full skin contact","on smaller anatomy","."]` |
| 12.1 | `Check / for a lifted / edge / or a loose cable / .` | 명사구 `a lifted edge`가 갈림 | `["Check","for a lifted edge","or","a loose cable","."]` |
| 15.2 | `We need photos, / wound care, / and an incident / report / .` | 명사구 `an incident report`가 갈림 | `["We need","photos,","wound care,","and an incident report","."]` |
| 19.0 | `Cautery could trigger / an inappropriate / ICD shock / .` | 명사구 `an inappropriate ICD shock`이 갈림 | `["Cautery","could trigger","an inappropriate ICD shock","."]` |
| 19.2 | `Keep external / defib pads / on and ready / .` | 명사구 `external defib pads`가 갈림 | `["Keep","external defib pads","on and ready","."]` |
| (약) 1.1 | `I'll set it / and read it / back / to you / .` | 구동사 `read it back`이 갈림 | `["I'll set it","and","read it back","to you","."]` |
| (약) 3.2 | `Everything reads normal, / we're good / to go / .` | 관용구 `good to go`가 갈림 | `["Everything","reads normal,","we're good to go","."]` |
| (약) 5.2 | `Surgical smoke / is a real / inhalation hazard / .` | 명사구 `a real inhalation hazard`가 갈림 | `["Surgical smoke","is","a real inhalation hazard","."]` |
| (약) 7.0 | `Place the pad / so current / avoids the implant / .` | 절 `current avoids the implant`의 주어가 앞 덩어리에 붙음 | `["Place the pad","so","current avoids","the implant","."]` |
| (약) 7.1 | `Metal can concentrate / the current / and burn / tissue / .` | 동사구 `burn tissue`가 갈림 | `["Metal","can concentrate","the current","and burn tissue","."]` |
| (약) 8.0 | `The evacuator nozzle / needs to be / right at / the tip / .` | 전치사구 `right at the tip`이 갈림 | `["The evacuator nozzle","needs","to be","right at the tip","."]` |
| (약) 14.2 | `If it shifted, / we replace it, / not press it / back / .` | 구동사 `press it back`이 갈림 | `["If it shifted,","we replace it,","not","press it back","."]` |

모두 13건(꼭 볼 것 6 · (약) 7).

---

## 10. B에게 넘길 것(참고)

1. **v46 필드를 새로 쓸 문장.** en이 바뀌는 비KP: 1.3(선택 C일 때), 1.4, 5.4, 11.3, 11.5, 15.4, 16.4, 17.5, 19.3, 19.5. ko만 바뀌는 문장: 0.3, 13.3(비KP), 4.0·13.2·14.2·17.0·18.1·20.2(KP) — 그 문장의 distractorsKo도 같은 틀로(§5-2 끝). 빈칸 오답만 바꾸는 문장: 9.5(S14). 사용자가 K를 받아들이면 8.1·9.0·16.1·17.1·17.2·19.1도. chunks만 바뀌는 문장(S12, 받아들인 §9-3)은 `blank`가 덩어리 경계에 맞는지 다시 본다.
2. **`example`·`exKo`를 맞출 단어.** 1.3 → w-confirm·w-surgeon(선택 C면 w-surgeon은 다른 문장으로), 1.4 → w-work, 5.4 → w-hold(18.3으로 옮김)·w-rise, 11.3 → w-delicate, 11.5 → w-choose·w-mode·w-fit, 16.4 → w-alert, 17.5 → w-reach, 19.3 → w-disable·w-therapy, K를 받으면 8.1 → w-bump·w-suction·w-capture, 9.0 → w-adult·w-child, 16.1 → w-short·w-burst, 17.1 → w-oxygen·w-remove·w-fuel, 17.2 → w-extinguisher·w-saline, 19.1 → w-suspend·w-programming. ko만 바뀌는 KP를 example로 쓰는 단어(4.0 → w-holster·w-pencil·w-idle, 14.2 → w-shift·w-replace·w-press, 17.0 → w-deactivate·w-esu·w-ignition, 18.1 → w-fresh, 20.2 → w-consult)는 `exKo`만.
3. **order 줄.**
   - order 1: `With that confirmed, we'll use the lowest setting that still works.` → S3에 맞춰 `With that confirmed, the lowest setting that still works is the safest.` 쪽으로.
   - order 4: ko의 holster → 홀스터(KO5).
   - order 5 2번째 줄 → S4.
   - order 8 4번째 줄 `With the nozzle there, bump up the suction so we capture the rest.` → `With the nozzle there, I'll bump up the suction to capture the rest.`(K1을 받지 않아도 권함).
   - order 10 3번째 줄 `Once it's dry, check that the drapes are dry before we drape.` — 덮기 전에 드레이프를 확인하라는 모순이다. `Once it's dry, check that nothing has pooled before we drape.` 쪽으로(새 사실을 넣지 않게).
   - order 11 1·2번째 줄 → S6·S5. 4번째 줄 `So we can leave the pad out this time.`은 학습자가 패드를 뺄지 정하는 말로 읽히니 새 장면(집도의가 양극을 원함)에 맞게 다듬는다(약).
   - order 13 4번째 줄 ko → KO3.
   - order 14 3번째 줄 ko → KO1.
   - order 16 2번째 줄 → S9, 4번째 줄 `Until we hear back, switch to bipolar or use short bursts.` → `Until then, can we switch to bipolar or use short bursts?`(K3을 받지 않아도 권함).
   - order 17 2~4번째 줄 → K4·K5·S13.
   - order 18 2번째 줄 ko → KO2.
   - order 19 2번째 줄 → K6, 4번째 줄 `Along with them, keep the magnet ready in case we need it.` → `Along with them, I'll keep the magnet ready in case you need it.`(S11).
4. **holster/홀스터 표기 통일.** 단어 ko가 `홀스터`이므로 4.0·4.3·4.5 ko, slider 4 cue·why, swap 4 ko·설명, order 4 ko를 `홀스터`로(KO5·SK2·N4).
5. **seed(정본 `nurse/topics/or.yaml`) 반영은 사용자 결정 뒤.** §9-1의 tagline·persona·brief·goals 제안. 상황 1을 선택 C로 정하면 뉘앙스 1(slider cue·swap who·context 맞는 장면)의 청자를 집도의로 다시 쓸지 함께 정한다.
6. **slider 분포.** 이 검토대로 고치면 정답이 가장 긴 slider가 13/21(62%)이다. 새로 쓰는 보기에서 정답을 가장 길게 만들지 않도록 한다(W20 상한 70%).
7. **빈칸 오답.** §8 B의 blankLEN 목록(1.0·2.0·4.2·4.3·4.5·5.0·5.2·6.5·7.0·7.1·7.2·9.0·9.3·10.4·12.2·12.5·13.1·16.3·17.2·19.0, 0.3 `tape`)을 눈으로 한 번 본다. 새로 쓰는 빈칸에서는 이미 3회 쓴 wet·damp·tape·small·label을 피한다(W18).
8. **검사기 빈틈(V11).** decoyChips 문자열 `True`(YAML이 `on`을 불리언으로 읽어 생김)를 잡지 못한다. 원인은 저작 A 파일 `add_or-esu-grounding_A_words_2.yaml`의 `decoy: [on, ce]`(따옴표 없음)다. 합본에서 W1대로 고치고, 검사기에 "chips·decoyChips·distractors가 `True`·`False`면 실패"를 더하는 것을 권한다(다른 주제도 같은 위험).
9. **결정 11.** 상한에 닿아 남은 쉬운 단어(keep·well·back·better·right·far·near·team·fit·mean·full·plan·ready)는 적어 두기만 했다. hold ko는 S4를 받으면 `보류하다`로 줄이는 것을 검토(§5-3).

---

## 11. 종합

패드 위치(깨끗하고 마른 근육 위, 수술 부위 가까이, 뼈·흉터·털·금속 피하기), 밀착 확인, 체위 변경 뒤 재확인과 들뜬 패드 교체, 소독액 고임·건조, holster, 연기 배출, CIED 환자에서 양극·짧게 끊어 쓰기와 자석·외부 제세동 준비, 화재 신호에서 멈추기는 MHRA·CONMED(AORN 재인용)·제조사·HRS/ASA·ASA 화재 권고와 맞게 가르친다. 원문과 다른 사실([사실])은 찾지 못했다. 정답 위치 분포와 context 장면 설계도 좋다. 다만 다음이 이 주제의 약점이다.
- **누가 무엇을 하는지가 흔들린다.** 학습자가 스크럽테크에게 비멸균 본체의 흡입력·산소·소화기를 시키고(8.1·17.1·17.2·17.5), 비멸균 순회간호사에게 멸균 흡인구를 잡게 하고(5.4), 마취과 의사에게 처치·ICD 정지를 정해 주고(16.1·19.1·19.3), 그 앞에서 「anesthesia」를 3인칭으로 부른다(16.4·tagline 16). 모드 선택도 학습자가 한다(11.3·11.5·swap 11·context 11).
- **같은 상황 안에서 서로 어긋난다.** swap 11은 slider 11과 반대로 가르치고, slider 0·3·14·15는 오답이 같은 상황 학습자 문장과 거의 같고, slider 4·5·6은 cue와 정답이 어긋난다(6은 화살표도 거꾸로).
- **데이터 버그.** decoyChips에 문자열 `True`가 2개 있다(YAML이 `on`을 불리언으로 읽음). 검사기가 못 잡는다.
- **seed 21상황 모두**에서 tagline이 학습자의 말을 먼저 한다(7상황은 X.3과 같은 문자열).

그 밖에 고칠 것은 다음과 같다.
- 정답으로도 맞는 단어 오답 6개(★ — 환자·이상 없다·alternative·accident·sit·alert)와 (중) 6개, 정답으로 읽히는 빈칸 오답 1개(9.5 `open`), 정답의 다른 뜻을 쓴 오답 4개, 품사가 다른 오답 84단어 115개(§7-1).
- 문장 뜻과 어긋난 단어 ko 3개(clip·practical·fresh)와 KP ko 6개(14.2 shifted, 18.1 fresh muscle, 13.2 prep, 20.2 깨진 문장, holster 표기, 17.0 차단).

★와 [범위] 항목을 고치고, §9의 사용자 결정(K1~K6·seed)을 반영한 뒤 다시 검사를 통과하면 내보내도 된다.

**개수:** 고칠 것 **62건** = 단어 27(W1~W27, W14는 두 단어, W16~W18·W25는 여러 단어 묶음) · 뉘앙스 10(N1~N10) · context 3(C1~C3) · swap ko 2(SK1·SK2) · 문장 14(S1~S14, S2는 선택 C일 때만, S12는 7문장, S14는 빈칸 오답 하나) · KP ko 6(KO1~KO6). 이와 따로 §7-1 품사 표(84단어 115개, 약)와 §10의 order 줄.
- **★ 14건:** W1~W7 · N1 · N6 · N8 · N10 · C1 · C3 · S9.
- **안전·범위·사실 10건:** [안전] 0 · [사실] 0 · [범위] 10(N8·C3·S3·S4·S5·S6·S8·S9·S10·S13).
- **(중) 26건:** W8~W15 · W19~W21 · W27 · N2~N5 · S2·S4~S6·S10·S14 · KO1~KO4 (C1은 ★/중). **(약~중) 2건:** W25 · S11. **(약) 19건:** W16~W18 · W22~W24 · W26 · N7 · N9 · C2 · SK1 · SK2 · S1 · S3 · S7 · S8 · S13 · KO5 · KO6 (S12는 3문장 중·4문장 약).

**이와 별도로 사용자 결정:**
- **KP 63문장:** 바꾸기 6건 — K1 8.1 (중)[범위] · K2 9.0 (약, 기전 확인 못 함) · K3 16.1 (중)[범위] · K4 17.1 (중)[범위] · K5 17.2 (약~중)[범위] · K6 19.1 (중)[범위]. 나머지 57문장 유지(그중 (약) 유지: 5.1·12.1·16.2·19.2). 유지할 때 고칠 것은 §9-2 끝에 따로 적었다. KP chunks 구 경계 보고 **13건**(6 + 약 7, §9-3). 비KP chunks는 S12(7문장).
- **seed 21상황:**
  - (가) 약하게 2: 3·12(상대 생체의공 담당자에게 점검 지시·판정). 둘 다 sub는 두고 tagline으로 푸는 선택 B를 권한다.
  - (나)+(다) 21상황 전부. 그중 11은 +[범위](brief·goals가 학습자가 모드를 고른다고 함). 16은 마취과 의사가 자기를 3인칭으로 부른다.
  - 권고 강약: ★ 18(0·2·4~11·13~20) · (중) 3(1 선택 C, 3·12 선택 B).
  - tagline 21개를 바꾼다. speakingStyle 17곳(1·2·3·4·5·6·7·8·9·10·11·13·14·15·17·18·20), personality 3곳(1·4·8), persona.sub 1곳(1 선택 C — 집도의), brief 1곳(11), goals 3곳(11 goals[0], (약) 15·17 goals[1]).
  - 같은 직군 13상황(0·1·2·5·6·7·9·10·13·14·15·18·20): 뉘앙스 청자가 이미 persona.sub와 같아 선택 A와 B가 같다. **sub는 두고 tagline·말투만 바꾸기를 권한다.** 상황 1만 keyPhrase의 청자가 집도의라 선택 C(sub를 집도의로, 뉘앙스 1은 B가 함께 판단)를 권한다.
