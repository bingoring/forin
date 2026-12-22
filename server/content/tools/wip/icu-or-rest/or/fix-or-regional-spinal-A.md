# or-regional-spinal — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-regional-spinal.yaml`(A·B 합본). 단어 187(base에서 16개 삭제), 상황 21(문장 106, keyPhrase 63), 뉘앙스 63(slider 21 · context 21 · swap 21 · pair 0 · reel 0).
검사기는 이미 통과했다. 검사기 함수(`check_word_v45`·`check_sentence_v46`·`check_nuance`·`check_order`)를 직접 불러도 0건이다(`_reviewA_or-regional-spinal_vcheck.py`). 아래에는 기계가 보지 못하는 것만 적었다. 대상 파일·정본·`in-or-regional-spinal.json`은 수정하지 않았다. 확인용 스크립트는 `_reviewA_or-regional-spinal_*.py`로만 만들었고, 출력은 같은 이름의 `.txt`에 있다.

표시:
- **[안전]** 학습자가 그대로 따라 하면 실무에서 문제가 되는 것.
- **[범위]** 간호사 업무 범위 밖. 이 주제에서는 블록 시행·소독(시술자의 무균술)·국소마취제와 용량·블록 레벨 판정과 추가 마취·승압제·아트로핀·지질 유제·항경련제의 결정과 투여·기도 계획·전신마취 전환과 그 설명·동의·시술 부위 표시가 마취과(의사) 몫이다. 간호사는 체위를 잡고 지지하고, 환자에게 감각과 절차를 알리고, 호흡·의식·활력을 감시해 보고하고, 약 확인에 함께하고, 장비·카트를 준비하고, 도움을 부른다.
- **[사실]** 지침·원문과 다른 것.
- **★** 꼭 바꿀 것. **(중)** 바꾸기를 권함. **(약)** 바꾸면 좋지만 두어도 학습이 틀어지지 않는 것.

문장의 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓴다**. 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`와 order 줄도 함께 맞춘다.

## 0. 판정 기준과 원문 대조(조회일 2026-12-14)

확인 수준:
- **원문 확인** 지침·기관 문서 원문(웹·PDF·출판본 사본)을 직접 읽었다.
- **2차 자료** 초록·검색 요약·다른 문서의 인용으로만 확인했다. NCBI·PMC·asahq 일부·jointcommission.org·rapm.bmj.com·APSF는 403으로 열리지 않았다.
- **확인 못 함** 근거를 찾지 못했다. **오류로 단정하지 않고**, 역할 경계로만 판정하거나 유지한다.

| # | 사실 | 판정에 쓴 내용 | 출처(URL) | 확인 수준 |
|---|---|---|---|---|
| F1 | 척추마취 후 두통(PDPH) 예방 — Cochrane(Arevalo-Rodriguez 2016, CD009199) | RCT 24건. **침상안정은 PDPH를 막는다는 근거가 없고** 즉시 보행보다 오히려 늘 수 있다(RR 1.24). **수액 보충은 예방 효과가 확인되지 않았다**("The role of fluid supplementation in the prevention of PDPH remains unclear."). 두 방법 모두 예방 목적으로 일상적으로 권하지 말라고 결론 | https://www.cochrane.org/evidence/CD009199_body-position-and-intake-fluids-preventing-headache-after-lumbar-puncture (초록 Europe PMC PMID 26950232) | 2차 자료(초록·쉬운말 요약 직접 읽음, 전문 403) |
| F2 | PDPH 처치·특징 — 2023 다학회 국제 지침(Uppal 외, JAMA Netw Open) | 치료: 아세트아미노펜·NSAID(B), 카페인(B), **경구 수분은 "적정 수분 유지"(C, 추가 수액 권고 아님)**, 침상안정은 일시적 완화용으로만 허용(C), **예방 목적 침상안정은 비권고(D)**. 특징: 대개 체위성(앉거나 서면 악화, 누우면 호전). 발생률 2% 미만~40%, 비절단(pencil-point) 바늘이 위험이 낮다(A) | https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2808365 | 원문 확인 |
| F3 | 수술 후 요저류·방광 스캔 | 수술 후 요저류 5~70%, 척추마취는 방광 충만 감각을 둔하게 해 위험인자(Baldini 2009, 2차). RAND/UCLA 합의(Chrouser 2024): **증상이 있는 환자는 방광 스캐너로 평가**, 도뇨보다 스캐너. VUMC 실무지침: "방광 충만감 호소"가 평가 기준이고 간호사가 스캔해 기준을 넘으면 **의사 오더로 단순도뇨** | https://jamanetwork.com/journals/jamanetworkopen/fullarticle/10.1001/jamanetworkopen.2024.22281 · https://www.vumc.org/trauma-and-scc/sites/default/files/public_files/EGS-RES/Urinary-retention-2026.pdf | 원문 확인(Baldini는 2차) |
| F4 | ASA 2018 중등도 진정 지침 | 의식(말 지시에 대한 반응)·환기(임상 징후, 가능하면 capnography)·산소화(pulse oximetry)·혈역학을 감시. **시술자가 아닌 지정된 사람**이 내내 감시하고 도움을 부를 권한이 있다 | https://medic.usm.my/images/Procedural_Sedation_Anaesthesia_2018.pdf (Anesthesiology 2018;128:437–79 사본) | 원문 확인 |
| F5 | Joint Commission Universal Protocol(부위 표시·확인) | 부위 표시는 **시술에 최종 책임을 지고 시술 때 그 자리에 있을 licensed practitioner**가 한다(위임은 수련의·APRN·PA 등 제한된 경우). 가능하면 환자를 참여시킨다. VA: 환자에게 "state (NOT confirm)" — 이름·부위를 직접 말하게. Pennsylvania Patient Safety Advisory 2012: 수동적 동의가 아니라 **구체적인 답을 요구하는 질문**, 예 "Which side is the surgery on?" | https://ascquality.org/wp-content/uploads/2024/10/The-Joint-Commission-Universal-Protocol-Ambulatory-Health-Care-Jan-202442.docx · https://www.patientsafety.va.gov/media/correctsurg.asp · https://digirepo.nlm.nih.gov/txt/nlm:nlmuid-101596479-pdf | 원문 확인(JC는 원문 미러, jointcommission.org 403) |
| F6 | Stop Before You Block(SALG·RCoA) | 바늘 넣기 직전 Blocker와 Blocker's Assistant가 **수술 부위 표시를 보고** 좌우를 말로 확인한다. 조수는 동의서와 대조. 팀원 누구나 시작할 수 있다(RCoA 보조 자료, 2차). 말초신경블록용 | https://www.salg.ac.uk/salg-publications/stop-before-you-block/ · https://www.rcoa.ac.uk/sites/default/files/documents/2020-08/SBYB-Supporting-Info.pdf | 원문 확인(RCoA 보조 자료는 2차) |
| F7 | 신경축 시술의 무균술(누가 등을 소독하나) | ASA 2017 Practice Advisory: 바늘 삽입 무균술 묶음에 멸균 장갑·마스크·드레이프·클로르헥시딘-알코올 소독. 대상은 "performing neuraxial techniques"하는 사람. **소독 주체를 명시하지는 않는다**(시술자가 한다는 함의). SCOPE 교재: 시술자 절차가 멸균 장갑 → 등 소독 → 드레이프 순서. OpenStax: 간호사는 체위 유지를 돕고 활력을 감시. **간호사가 등을 소독한다는 출처는 찾지 못했다** | https://www.asahq.org/~/media/sites/asahq/files/public/resources/standards-guidelines/practice-advisory-for-the-prevention-diagnosis-and-management-of-infectious-complications.pdf · https://txwes.pressbooks.pub/scope/chapter/chapter-2-neuraxial-techniques/ · https://openstax.org/books/maternal-newborn-nursing/pages/17-3-anesthesia | 원문 확인(주체는 함의 — 확인 못 함) |
| F8 | 블록 레벨 검사와 적정성 판정 | 마취 교육 자료는 감각 레벨 검사(냉감·pinprick)를 **마취 제공자 시술의 한 단계**로 다루고, 수술 전에 블록 정도를 확인해야 한다고 한다. 판정 주체 문장은 없다(함의는 마취 제공자). 간호사는 회복실 입·퇴실 때 dermatome을 기록하거나(2차), 분만실에서 레벨을 감시한다(원문) | https://e-safe-anaesthesia.org/e_library/09/Assessment_of_spinal_anaesthetic_spread_TOTW_036_2006.pdf · https://openstax.org/books/maternal-newborn-nursing/pages/17-3-anesthesia | 원문 확인(판정 주체는 함의) |
| F9 | ASRA 항응고 환자의 부위마취 지침(Horlocker 2018, 4판) | 응고 이상이 척추혈종 위험을 높인다(Vandermeulen 61건 중 87%에 응고 이상·삽입 곤란). 권고는 **마지막 투여로부터의 간격** 기반(DOAC 72시간 등 — 이 검토는 수치를 쓰지 않는다). 징후는 **감각·운동 차단의 진행(68%)·장·방광 기능 장애**. "Protocols must be in place for urgent MRI and hematoma evacuation", 증상 8시간 안 감압이 결과가 낫다. 5판(2025)은 요약만 봄 | https://vle.upm.edu.ph/mod/resource/view.php?id=72080 (출판본 사본, DOI 10.1097/AAP.0000000000000763) | 원문 확인(5판은 확인 못 함) |
| F10 | ASRA LAST 체크리스트 2020·2017 자문(Neal 2018) | 체크리스트 첫 칸: **도움 요청, LAST 키트, 심폐우회팀 고려, 지질 유제 조기 투여 고려**. 경련: 기도 확보, **벤조디아제핀 우선**(프로포폴은 소량). 피할 약에 국소마취제. 2017 자문: 즉각 기도 관리 → 첫 징후에 지질. 초기 징후: 이명·입 주위 감각 이상·금속성 맛·초조. **주입 중단 문구는 체크리스트 PDF에 없고**(AVOID 칸의 "Local anesthetics"), AORN 간호 기사에 있다(2차). **지질을 누가 정하는지 명시한 자료는 없다** | https://asra.com/docs/default-source/guidelines-articles/local-anesthetic-systemic-toxicity-rgb.pdf · https://vle.upm.edu.ph/pluginfile.php/134981/mod_resource/content/2/Practice%20Advisory%20on%20Local%20Anesthetic.pdf · https://www.aorn.org/article/3-steps-to-protect-your-patient-from-local-anesthetic-systemic-toxicity-last | 원문 확인(주입 중단·결정 주체는 2차·확인 못 함) |
| F11 | 고위·전척수마취 | 미국 산과 시뮬레이션: 팀 호출·리더 지정, 수액·승압제, 고유량 산소, 필요하면 **BVM 보조 환기, RSI 삽관**, 코드 카트 준비. NHS Borders: 둘째 마취과 의사 호출, 승압제·아트로핀 고려. 지휘 주체는 두 자료 모두 명시하지 않는다 | https://openanesthesia.org/wp-content/uploads/2024/02/05/SIMOM-2-High-Spinal_2.pdf · https://www.rightdecisions.scot.nhs.uk/nhs-borders-clinical-guidelines/emergency-care/obstetric-emergencies/high-regional-or-total-spinal-block | 원문 확인(주체는 확인 못 함) |
| F12 | 척추마취 중 서맥·심정지 | Caplan 1988(건강한 환자 14건 중 6명 사망). Pollard 2001(기전·예방). 단계: 아트로핀 → 에페드린 → 에피네프린, 무수축·지속 중증 서맥이면 **에피네프린을 일찍**, 약물이 듣지 않으면 경피 조율. 약물에도 40회 미만이 지속되면 CPR처럼 다룬다. "30대 = 심정지 직전"이라는 문구 자체는 찾지 못했다 | https://hrcak.srce.hr/file/156133 · https://scielo.br/j/rba/a/q77RMxK5gyxN54M73kDxD6q/?lang=en · https://www.apsf.org/article/cardiac-arrests-during-spinal-anesthesia-review-of-persisting-problem/ | 원문 확인(APSF는 2차) |
| F13 | 경련 처치 | LAST 경련은 벤조디아제핀 1차(F10). 머리 보호·억제 금지는 CDC 일반인 응급처치 자료에만 있다(수술실 지침 출처 없음) | https://www.cdc.gov/epilepsy/first-aid-for-seizures/index.html | 원문 확인(일반인용) |

**판정 기준(이 주제):**
- **12.2 수분·안정.** 예방 근거가 없다(F1 2차, F2 원문 — 예방 침상안정 D 비권고). 치료(증상 완화)에서는 적정 수분·일시적 누움이 허용된다(F2). 상황 12는 "두통 예방 소통"이고 12.2는 두통이 생기기 전에 하는 말이라 **예방 효과를 말하는 것으로 읽힌다** → 사실과 다르다([사실], K).
- **12.0·12.1·12.4 두통 설명.** 드물다·앉으면 심해진다는 사실과 맞다(F2 원문). 다만 체위 요건은 ICHD-3 최종판에서 빠졌으므로 why가 "15분 안"처럼 진단 기준을 단정하지 않으면 된다.
- **14 부위 확인.** 부위 표시는 시술에 책임지는 licensed practitioner(이 장면에서는 블록하는 마취과 의사)가 한다(F5 원문). 확인은 환자가 직접 말하게 하는 질문이 원칙이다(F5 원문 — VA "state (NOT confirm)", PA Advisory "Which side is the surgery on?"). 14.1은 답을 넣어 묻는 질문이고, 14.2는 간호사가 표시한다 → [사실·범위].
- **1 무균 준비.** 신경축 시술의 소독은 시술자의 무균술 묶음 안에 있고(F7 원문), 간호사가 등을 소독한다는 출처는 찾지 못했다. **주체가 명시돼 있지 않으므로 사실 오류로 단정하지 않고**, 역할 경계(간호사는 체위·지지·알림)로 판정한다.
- **2 블록 레벨.** 레벨 검사는 마취 제공자 시술의 단계이고(F8 원문), 간호사도 기관 프로토콜로 레벨을 확인할 수 있다(F8). 그러나 **수술에 적정한지 판정하는 말(2.2)은 마취과 몫**이다(F8 함의, 같은 상황 slider 2·swap 2가 그렇게 가르침).
- **10 요저류.** 충만감 호소는 평가 대상이다(F3 원문). 스캔은 간호사가, 도뇨는 프로토콜·오더로(F3 원문). 10.3 「It's normal to feel full after a spinal.」은 스캔 전 안심이라 잘못된 안심이다.
- **11 항응고.** 마지막 투여 시각은 간격 판단의 기초다(F9 — 원문은 간격 권고, "핵심 확인 항목" 문장은 추론). 11.1·11.3의 위험 서술은 사실과 맞다(F9). 판정은 화자(마취과 의사에게 원리를 강의함)로 한다.
- **16 LAST.** 도움 요청·LAST 키트(지질)·기도·벤조디아제핀이 첫 칸이다(F10 원문). **주입 중단은 간호 기사에만 있는 2차 문구**이고 결정 주체는 확인 못 했다. 오너 기준 "위기에 누구나 하는 말(알리기·멈추기·도움 요청)은 유지"에 따라 "멈추자"는 말은 간호사가 해도 되는 말로 본다. 지질 유제를 **쓰는(투여) 결정**은 처방이 필요한 약의 투여라 마취과 몫으로 본다(주체 명시 자료 없음 — 역할 경계로 판정).
- **7·17 저혈압·서맥.** 약(에페드린·아트로핀·에피네프린)과 조율은 처치 결정이다(F12). 40회 미만 지속 서맥은 심정지처럼 다룬다(F12 원문) — 30대 서맥을 위급으로 다루는 이 주제의 설정은 맞다.
- **15 전척수마취.** 산소·BVM·삽관·승압제·팀 호출(F11 원문). 지휘 주체는 명시가 없어 역할 경계로 판정한다.
- **18 척추혈종.** 진행하는 감각·운동 차단과 방광 기능 장애가 징후이고, 긴급 MRI와 감압이 시간 싸움이다(F9 원문). 회복실 간호사는 마취과에 즉시 알린다. 원문은 "심한 요통"이 대표 징후는 아니라고 적으므로(F9), 등 통증을 **혈종의 대표 징후로 단정하는 why**는 피해야 한다(slider 18 why는 "같은 응급 가능성"으로 써서 괜찮다).
- **19 경련.** 기도·산소·벤조디아제핀(F10·F13). 항경련제는 처방 약이다.

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 3 | 소리·철자가 닮은 말로 골랐다. 정답과 뜻이 겹치는 오답이 둘이다(both `either` — `either side`는 '양쪽', grab `grasp` — 같은 뜻). 비슷한 뜻 3(where `wherever`, possible `plausible`, steady `sturdy`). **품사가 다른 오답이 27단어에 걸쳐 있다**(§7). 은행 단어와 겹치는 오답 3(drop `drug`, switch `twitch`, twitch `switch`). 놀림말·속어 뜻 2(full `fool`, track `crack`, 약) |
| 2 distractorsKo·같은 ko | 4 | 길이 위반 0. 결정 11이 check·fall·site의 ko를 고쳤지만 **괄호를 뺀 핵심은 여전히 같다**(fall `떨어지다(하락)` = drop `떨어지다`, site `(수술) 부위` = area `부위`). 그 밖에 같은 핵심 ko: rest `걸쳐 놓다(기대다)` ↔ lean `기대다`, block `마취(차단)` ↔ anesthesia `마취(과)`, draw `(약을) 준비하다` ↔ prep `(부위를) 준비하다` ↔ prepare `준비하다`, give ↔ push `(투여하다)` |
| 3 cue | 3 | 정답 영어 노출 0. ko를 그대로 되풀이한 cue 5(block `마취`, while `동안`, side `쪽` — 스크립트, watch `지켜보다`, let `알려 주세요` — 눈). 약한 되풀이 9(stay·look·check·draw·down·last·surgical·push·anesthesiologist). support는 `쓰러지지`가 걸린 오탐이다 |
| 4 chips·decoyChips | 4 | 다른 경로로 정답을 만드는 조합 0. 확장 목록에 걸린 조각 2(far `fat`, gently·general `gin`). 둘 다 일상어라 (약) |
| 5 뉘앙스 사실·역할 | 2 | **같은 상황 KP 11문장을 카드 16장이 오답으로 가르친다**(§2 4). **swap 16 오답이 KP 16.1과 거의 같고(0.97) "주입 중단은 마취과가 정한다"고 가르친다.** 오너 기준("멈추기"는 누구나 하는 위기 말)과 반대다. slider 16 [1]·why도 같다 |
| 6 뉘앙스 설계 | 2 | **context 21장 모두 who 라벨에 답이 적혀 있다**(`(전문어)`·`(딱딱하게)`·`(차갑게)`·`(가르치듯)`·`(달래듯)`·`(돌려 말함)`·`(차트 말투)`). **남자 환자를 she/her로 부른 곳이 9곳**(slider 9 [1]·[2], slider 13 cue, context 1·3·6·9·13·20). slider 0·3·12는 약 → 강 축이 거꾸로이고 20 [0]은 축을 벗어난다. 정답 칸·어색한 장면 칸이 세 종류 모두 0·1·2로 돈다. context 4·5·7·16·19의 어색한 장면은 듣는 사람이 아니라 말투(차갑게·가르치듯·달래듯)가 어색하다 |
| 7 결정 11 | 4 | 변경 64건(단어 삭제 16·단어 ko 5·문장 태그 43)은 모두 타당하다. 놓친 것: 위 2의 같은 핵심 ko, spinal `척추마취의`(11.1 `spinal hematoma`는 '척추의', 10.0·10.3·12.0·20.0은 명사 '척추마취'), shoot `찌릿하게 쏘는 느낌`(명사구, 문장은 `shooting … feeling`) |

**seed(§9-1): 21상황 가운데 12상황의 tagline을 고친다.** 동료 상황 7개(5·7·11·15·16·17·19)는 모두 마취과 의사가 학습자의 첫 보고(X.0)를 먼저 말한다((다)). 17·19는 tagline이 약·장비를 먼저 지시해서, 학습자 KP가 그 지시를 다시 하는 꼴이 된다. 환자 상황 4개(2·6·9·18)는 tagline에서 이미 말한 증상을 학습자가 다시 묻는다. 14는 환자가 먼저 부위를 말해 열린 질문이 의미를 잃는다. persona(speakingStyle 포함)가 학습자를 묘사하는 (나)는 5의 `항목을 소리내어 확인한다` 하나뿐이다(약). goals는 4(`통증 없이 진행됨을 설명`)·17(`atropine 투여`)·20(전환 설명·동의 확인)을 고친다.

---

## 2. 사실 오류·심각한 문제

1. **★ [사실] KP 12.2 `Staying hydrated and resting can help.`** — 두통이 생기기 전에 하는 말이라 예방 효과를 말하는 것으로 읽힌다. Cochrane(F1, 2차)은 침상안정과 수액 보충 모두 예방 근거가 없다고 했고, 2023 국제 지침(F2, 원문)은 예방 목적 침상안정을 비권고(D)했다. 수분 유지·일시적으로 눕기는 **두통이 생긴 뒤** 증상 완화로만 허용된다 → §9-2 K8.
2. **★ [사실·범위] 상황 14 부위 확인.** KP 14.1 `The right shoulder, matching your surgical site?`는 답을 넣어 묻는 질문이다. 원문 지침은 환자가 부위를 **직접 말하게** 하라고 한다(F5: VA "state (NOT confirm)", PA Advisory "Which side is the surgery on?"). KP 14.2 `I'll mark it…`은 간호사가 표시한다는 말이다. 표시는 시술에 책임지고 그 자리에 있을 licensed practitioner가 한다(F5 원문) → K9·K10. tagline 14도 환자가 먼저 부위를 말한다 → §9-1.
3. **★ [범위] 동료 상황의 KP가 마취과 의사에게 처치를 지시하거나 간호사가 약을 정한다.** 15.2 `Push fluids and pressors…`, 17.1 `Let's give atropine now…`, 19.2 `I'll draw up a benzodiazepine — call for help.`가 그렇다. (중) 7.1 `Let's give fluids…`, 16.2 `Call for help…`, 17.2 `Be ready for pacing…`, 19.1 `Get suction and oxygen ready.`는 의사에게 하는 명령형이다. 비KP 7.4·17.4·19.3도 같다 → K7·K11~K16, S3·S7·S8.
4. **★ 같은 상황의 KP 11문장을 오답으로 가르치는 카드 16장**(slider 2·3·4·7·14·16·19·20, swap 2·3·4·7·15·16·17·20). 작성자가 의심 KP를 일부러 오답에 넣었다. 그래서 KP를 그대로 두면 학습자는 같은 말을 정답(KP)과 오답(카드)으로 동시에 배운다. 아래 표는 KP를 바꾸면 풀리고, KP를 그대로 두면 카드를 고쳐야 한다(§9-2 「유지할 때 고칠 것」).

   | KP | 같은 말을 오답으로 가르치는 카드 |
   |---|---|
   | 2.2 `That level looks just right for your surgery.` | slider 2 [2] `That level is exactly where it's supposed to be, so relax.` · swap 2 오답 `You're all set — that's exactly where it should be.` |
   | 3.0 `The beeping is just the monitor tracking your numbers.` | slider 3 [1] `That's just the monitor doing its job, nothing more.` · swap 3 오답 `It's just the machine being noisy, so just ignore it.`(비KP 3.3도 같은 말) |
   | 4.1 `You won't feel pain, just some pressure at times.` | slider 4 [1] `You won't feel a thing during the whole case.` · swap 4 오답 `You won't feel a single thing, I promise you that.` |
   | 7.1 `Let's give fluids and have ephedrine ready.` | slider 7 [1] `I think we should go ahead and give her ephedrine.` · swap 7 오답 `We should go ahead and give her some ephedrine.`(비KP 7.4 ≈ swap 7 오답 `I'll give her ephedrine now…`) |
   | 14.1 `The right shoulder, matching your surgical site?` | slider 14 [0] `Yes, the right shoulder — that's what I have in my notes too.` |
   | 15.2 `Push fluids and pressors — I'll call for help.` | swap 15 오답 `Let's push the pressors and start bagging her right now.` |
   | 16.1 `Let's stop the injection and get the lipid emulsion.` | swap 16 오답 `Let's stop the injection and give the lipid emulsion.`(0.97) · slider 16 [1] `…so we should stop the injection now.` |
   | 17.1 `Let's give atropine now and get the crash cart.` | swap 17 오답 `Let's give atropine now and get ready to start pacing.`(0.77) |
   | 19.2 `I'll draw up a benzodiazepine — call for help.` | slider 19 [1] `I'll draw up a benzodiazepine now without waiting.` |
   | 20.1 `For your comfort and safety, we'll switch to general anesthesia.` | slider 20 [2] `I'll explain the whole general anesthesia plan to you myself.` · swap 20 정답 `…the anesthesiologist will explain…` |
   | 20.2 `You'll be fully asleep and won't feel anything.` | swap 20 오답 `Yes, you'll be completely asleep, and you won't feel a single thing.`(0.77) |

5. **★ swap 16·slider 16이 "주입을 멈추자"는 말을 틀렸다고 가르친다.** swap 16 오답의 note는 `주입 중단과 지질 유제 투여는 마취과 의사가 결정하는데…`이고, slider 16 why는 `주입을 멈출지, 지질 유제를 쓸지 정하는 건 마취과예요`다. 오너 기준은 위기에 누구나 하는 말(알리기·멈추기·도움 요청)을 유지하는 것이다. ASRA 체크리스트(F10 원문)의 첫 칸도 도움 요청·LAST 키트다. 주입 중단 문구는 간호 기사(F10, 2차)에만 있고 결정 주체를 정한 자료는 찾지 못했다. **지질 유제를 쓰는 결정만 마취과 몫으로 남기고, 멈추자는 말은 오답에서 뺀다** → N9·N12.
6. **★ context 21장 모두 who 라벨에 답이 적혀 있다.** 어색한 장면의 라벨이 `같은 환자에게 (전문어)`·`(가르치듯)`처럼 무엇이 틀렸는지 말해 준다. 다른 주제(hypothermia·induction-airway·esu-grounding)의 라벨은 듣는 사람만 적는다 → N20.
7. **★ 남자 환자를 she/her로 부른 곳 9곳**(Roy·Alan·Gary·Derek·Louis·Kevin) → N21. 문장 106개와 order 줄은 맞다(`_reviewA_or-regional-spinal_gender.py`).
8. **[범위·잘못된 안심] 비KP.** 3.3 `…just means the monitor is working.`(확인 전 안심), 8.4 `I'll add more coverage now.`(추가 마취를 간호사가 함), 9.4 `I'll go let anesthesia know…`(곁에 있는 마취과를 찾으러 환자 곁을 떠남 — swap 9 오답과 같은 말), 10.3 `It's normal to feel full after a spinal.`(F3: 충만감 호소는 스캔으로 평가할 대상), 20.3·20.4(전환 통보·결과 장담) → S1~S10.
9. **(중) [범위, 확인 못 함] 1.0 `I'm cleaning your back…`·1.2 `…while I prep the area.`** — 신경축 시술의 소독은 시술자의 무균술 묶음 안에 있고, 간호사가 등을 소독한다는 출처는 찾지 못했다(F7). 주체를 명시한 원문은 없어서 사실 오류로 단정하지 않고 역할 경계로 판정한다 → K2·K3, S1.
10. **seed 12상황**(§9-1)과 **goals 3상황**(4·17·20).
11. **slider 0·3·12의 축이 거꾸로다**(scale[0]이 가장 세다). 앱은 왼쪽을 `약함 · 완곡`, 오른쪽을 `강함 · 직설`로 표시한다(`mobile/src/i18n/catalog/ko.ts`). 세 종류의 정답 칸이 모두 0·1·2로 돈다 → §4-1·§4-2.

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

대안은 모두 `_reviewA_or-regional-spinal_alt.py`로 확인했다(길이 위반 0, 불쾌 목록 걸림 0, 단어 은행과 겹침 0, decoy로 정답을 다르게 만드는 조합 0, cue가 ko 어간을 되풀이하지 않음).

| # | 단어 | 지금 | 문제 | 고칠 값 |
|---|---|---|---|---|
| W1 (중) | both | distractorsEn `[each, either]` | `either side`는 '양쪽'이라 정답과 겹친다 | `[each, neither]` |
| W2 (중) | grab | distractorsEn `[grasp, grind]` | `grasp`는 같은 뜻 | `[grin, grind]` |
| W3 (약) | where · possible · steady | `wherever` · `plausible` · `sturdy` | 정답과 비슷한 뜻 | where `[there, whether]` · possible `[positive, passable]` · steady `[seedy, shady]` |
| W4 (약) | full · track | `fool` · `crack` | 놀림말·속어 뜻(§7에서 품사와 함께 바꿈) | full `[dull, foul]` · track `[trace, treat]` |
| W5 (약) | far · gently · general | decoyChips `fat` · `gin` · `gin` | 몸을 놀리는 말·술 이름 | far `[jar]` · gently `[gem]` · general `[gem]` |
| W6 (중) | rest | ko `걸쳐 놓다(기대다)` | 괄호가 lean `기대다`와 같다 | `걸쳐 놓다(얹다)` |
| W7 (중) | fall | ko `떨어지다(하락)` | 결정 11에서 괄호만 붙여 핵심이 drop `떨어지다`와 여전히 같다 | `내려가다(하락)` |
| W8 (중) | block | ko `마취(차단)` | 핵심이 anesthesia `마취(과)`와 같다 | `블록(신경 차단)` |
| W9 (중) | draw · prepare | ko `(약을) 준비하다` · `준비하다` | prep `(부위를) 준비하다`와 핵심이 셋 다 같다 | draw `(주사기에 약을) 뽑다` · prepare `대비하다`(16.4 `prepare the lipid emulsion`은 '준비'라 B가 example을 16.2로 둔다) |
| W10 (중) | area | ko `부위` | 결정 11에서 site를 `(수술) 부위`로 바꿨지만 핵심이 같다 | `구역`(dKo `도구`·`서류`와 길이 맞음) |
| W11 (약) | push | ko `밀어 넣다(투여하다)` | 괄호가 give `주다(투여하다)`와 같다 | `밀어 넣다(빠르게 투여)` |
| W12 (중) | block · while · side · watch · let | cue에 ko를 그대로 씀 | 뜻 고르기에서 cue가 답을 준다 | block `신경 가까이에 약을 넣어 그 구역 감각을 막는 방법` · while `어떤 일이 이어지는 사이, 또는 꽤 긴 시간` · side `몸의 왼편이나 오른편 같은 한 방향` · watch `눈을 떼지 않고 상태 변화를 계속 볼 때` · let `누군가에게 소식을 건넬 때 know와 함께 쓰는 말` |
| W13 (약) | stay · look · check · draw · down · last · surgical · push · anesthesiologist | cue가 ko 어간을 되풀이 | 약한 힌트 | stay `자리를 바꾸지 않고 지금 자세로 머물러 달라고 할 때` · look `겉모습이나 상태가 어떤 인상을 주는지 말할 때` · check `이상이 없는지 하나씩 직접 따져 볼 때` · draw `주사기로 약병에서 약을 빨아올릴 때` · down `위에서 바닥 쪽 방향을 가리킬 때` · last `가장 최근 때에 한 일을 가리킬 때` · surgical `칼을 대는 시술과 관련된 자리를 가리키는 형용사` · push `주사기를 눌러 약이나 수액을 빠르게 들여보낼 때` · anesthesiologist `수술 중 잠들게 하거나 감각을 막는 일을 계획하고 시행하는 전문의` |
| W14 (중) | drop · switch · twitch | distractorsEn `drug` · `twitch` · `switch` | 은행 단어라 같은 수업에서 배운 말이 오답으로 나온다 | §7 표 |
| W15 (약, 결정 11) | spinal | ko `척추마취의` | 11.1 `spinal hematoma`는 '척추의', 명사 `a spinal`(10.0·10.3·12.0·20.0)은 '척추마취' | B가 `척추(마취)의`처럼 두 쓰임을 덮는 값을 정한다(dKo와 길이 차이 3자 이내) |
| W16 (약, 결정 11) | shoot | ko `찌릿하게 쏘는 느낌` | 문장은 `shooting … feeling`(형용사적) | 유지 가능. 바꾼다면 `찌릿하게 뻗치다` |

---

## 4. 고칠 것 — 뉘앙스

앱 slider는 왼쪽이 `약함 · 완곡`, 오른쪽이 `강함 · 직설`이다(`mobile/src/i18n/catalog/ko.ts` `recall.sliderWeak`·`recall.sliderStrong`). 그래서 scale[0]이 가장 약하고 완곡해야 한다. 새 scale은 모두 `_alt.py` §5로 같은 상황 문장과 대조했다. KP를 모두 받은 상태에서 오답이 같은 상황 문장과 0.72 이상 닮은 곳은 0이다.

### 4-1. slider·swap (pair·reel 없음)

| # | 지금 | 문제 | 고칠 값 |
|---|---|---|---|
| N1 (중) | slider 0 scale `["Stay still, and don't say a word.", "Just breathe, and try to relax your shoulders.", "I'll hold your shoulders, so you can lean on me."]` · answerAt 2 | 축이 거꾸로다. [0]이 가장 센 명령이다 | scale `["I'll hold your shoulders, so you can lean on me.", "Just breathe, and try to relax your shoulders.", "Stay still, and don't say a word."]` · answerAt **0** · cue·why·example 그대로 |
| N2 (중) | slider 3 scale `["Ignore that beeping — it's nothing at all.", "That's just the monitor doing its job, nothing more.", "Let me look at your numbers, then I'll explain the beeping."]` · answerAt 2 | 축이 거꾸로다. 가장 센 단정(무시하라)이 [0]이다. 오답 [1]은 KP 3.0과 같은 말이다(§2 4) | scale `["Let me look at your numbers, then I'll explain the beeping.", "That's just the monitor doing its job, nothing more.", "Ignore that beeping — it's nothing at all."]` · answerAt **0** · why 그대로 |
| N3 (약, 칸 섞기) | slider 5 scale `[…trust…, Let's read the label together…, I'll check the label by myself…]` · answerAt 1 | 정답 칸 순환을 끊으려고 옮긴다 | scale `["I'll trust that it's right and stay out of the way.", "It looks right from here, so go ahead.", "Let's read the label together and match it to the order."]` · answerAt **2** · why `약 확인은 한 사람을 믿고 넘어가거나 멀리서 훑어보는 게 아니라, 두 사람이 라벨을 함께 읽고 처방과 맞춰 보는 이중 확인이에요. 정확한 절차는 기관 정책을 따라요.` |
| N4 ★ | slider 9 [1] `She may have felt…her leg.` · [2] `Doctor, she just felt…her leg.` | 환자 Derek은 남자다 | [1] `He may have felt a little something in his leg.` · [2] `Doctor, he just felt a sharp shock in his leg.` · answerAt 2 그대로 |
| N5 (중) | slider 12 scale `["You definitely won't get a headache, I promise.", "It's rare, so you probably won't have any trouble at all.", "It can happen, so tell us if sitting up makes it worse."]` · answerAt 2 | 축이 거꾸로다(가장 센 장담이 [0]) | scale `["I can't really say anything about headaches.", "It can happen, so tell us if sitting up makes it worse.", "You definitely won't get a headache, I promise."]` · answerAt **1** · why `'절대 안 생겨요'는 지킬 수 없는 약속이고, '말씀드릴 수 없어요'는 걱정을 그대로 두는 말이에요. 드물어도 생길 수 있다는 사실과, 앉으면 심해질 때 알려 달라는 구체적인 행동을 알려 줘요.` |
| N6 ★ | slider 13 cue `…check she is responsive…` | 환자 Louis는 남자다 | `…check he is responsive and breathing well.` |
| N7 (약, 칸 섞기) | slider 14 scale `[agree, check together, "Don't worry, the team has already checked it without you."]` · answerAt 1 | 정답 칸 순환을 끊는다. 지금 축도 흐리다 | scale `["Yes, the right shoulder — that's what I have in my notes too.", "I'll look at your chart on my own in a bit.", "Let's check that together against your chart and the mark."]` · answerAt **2**(동의만 → 나중에 혼자 → 지금 함께) · why `환자가 말한 부위에 그냥 동의하거나 나중에 혼자 차트만 보는 건 확인이 아니에요. 환자·동의서·수술 부위 표시를 팀과 함께 맞춰 보는 게 Universal Protocol의 취지예요. 표시는 시술하는 사람이 해요.`(마지막 문장은 지금 why 그대로) |
| N8 (중) | slider 15 scale `[watching, wait for orders, calling for help + airway cart]` · answerAt 2 | [0]·[1]이 둘 다 지켜보기라 축이 없다 | scale `["I'll keep watching and wait until you tell me what to do.", "I'm calling for help and bringing the airway cart.", "I'll take over her airway myself until help arrives."]` · answerAt **1** · why `블록이 너무 올라가 호흡이 힘들면 기도와 호흡은 마취과 의사가 관리해요. 간호사는 지시만 기다리지 않고 도움을 부르고 기도 장비를 곁에 가져다 둬요. 기도를 혼자 맡거나 승압제를 쓸지 정하는 건 마취과 몫이에요.`([2]를 swap 15 오답 `Let's push the pressors…`와 겹치지 않게 골랐다) |
| N9 ★ [안전] | slider 16 scale `["She says her ears are ringing and she's twitching.", "Her ears are ringing, so we should stop the injection now.", "Stop the injection now and give her the lipid emulsion."]` · answerAt 0 · why `…주입을 멈출지, 지질 유제를 쓸지 정하는 건 마취과예요…` | 오답 [1]의 "멈추자"는 오너 기준상 누구나 하는 위기 말이라 정답이 둘이 된다. [2]는 KP 16.1과 0.84. why가 멈추자는 말을 마취과 몫으로 가르친다(§2 5) | scale `["She seems a bit uneasy, but it's probably nothing serious.", "She mentioned her ears feel a little funny right now.", "Ringing ears and twitching — I'm worried this is LAST."]` · answerAt **2**(길이 58·53·54, 정답이 길이로 드러나지 않게) · why `이명과 근육 떨림은 국소마취제 독성의 초기 징후일 수 있어요. 흐리게 말하거나 '별일 아닐 거예요'라고 줄이지 말고, 본 징후와 걱정을 분명히 말해요. 주입을 멈추자는 말과 도움 요청은 누구나 할 수 있고, 지질 유제를 쓸지는 마취과가 정해요. 정확한 절차는 기관 정책을 따라요.` · example 16.0 |
| N10 ★ | slider 19 [1] `I'll draw up a benzodiazepine now without waiting.` · answerAt 0 | 오답 [1]이 KP 19.2와 같은 말이다 | scale `["Um, should I go and find someone?", "He's shaking a lot — is there anything I can do?", "Suction and oxygen are ready — what do you need?"]` · answerAt **2** · why `경련이 오면 간호사는 곁에서 다치지 않게 보호하고, 흡인기와 산소를 준비하고, 도움을 불러요. 자리를 뜨거나 막연히 묻기만 하지 않아요. 항경련제는 마취과 의사가 정하니 준비한 것을 말하고 '무엇이 필요하세요?'라고 물어요.`([1]은 swap 19 오답 `…wait until it stops on its own.`과 겹치지 않게 골랐다) · example 19.4 |
| N11 (중) | slider 20 [0] `It's already decided, so there's nothing to discuss.` · 정답 [1] `The anesthesiologist will explain the plan and your options.` | [0]은 단칼에 막는 말이라 [0](약함·완곡)에 맞지 않는다. 정답에 카드 words(general·anesthesia·switch·coverage)가 하나도 없다(이 주제의 slider 가운데 이 카드 하나, N13과 같은 문제) | [0] `I'm not sure — you'll have to ask someone else.` · [1] `The anesthesiologist will explain the switch and your options.` · answerAt 1 그대로 · why의 `'이미 정해졌어요'나`를 `'잘 모르니 다른 사람에게 물어보세요'처럼 넘기거나`로 |
| N12 ★ [안전] | swap 16 오답 `Let's stop the injection and give the lipid emulsion.` · note `주입 중단과 지질 유제 투여는 마취과 의사가 결정하는데…` | KP 16.1과 0.97로 같다. note가 멈추자는 말을 틀렸다고 가르친다(§2 5) | 오답 `I'll push the lipid emulsion myself right now.` · note `지질 유제를 쓸지는 마취과 의사가 정하는데 간호사가 혼자 주겠다는 말이다.` · why·정답 그대로 |
| N13 (중) | swap 20 정답 `I hear you — the anesthesiologist will explain, and I'm right here.` | 카드 words(general·anesthesia·switch)가 정답에 하나도 없다. 이 주제의 slider·swap 42장 가운데 정답에 카드 단어가 없는 것은 이 카드와 slider 20뿐이다(`_reviewA_or-regional-spinal_cardwords.py`) | 정답 `I hear you — the anesthesiologist will explain the switch, and I'm right here.` · ko `걱정되시죠, 전환은 마취과 의사가 설명해 드릴 거고 저는 바로 곁에 있어요` · notes의 키도 바꾼다 |
| N14 (연쇄) | swap 7 words `[w-fluid, w-ephedrine, w-ready, w-give]` | K7·S3을 받으면 상황 7 문장에서 give가 빠져 V15에 걸린다 | words에서 `w-give`를 뺀다(K7을 유지하면 그대로) |
| N15 (약) | slider 15·16·17·19·20 example 없음 | 다른 16장은 같은 상황 문장을 example로 둔다. 앱은 example이 있으면 풀이 화면에 보여 준다(`RecallPrompt.tsx` L431) | 15 → 15.1 · 16 → 16.0 · 17 → 17.3 · 19 → 19.4 · 20 → 20.0(각 exKo는 그 문장 ko) |
| N16 (연쇄) | slider 2 example 2.4 | S11로 2.4 en이 바뀐다 | 새 2.4 en·ko로 |

**정답 칸 섞기.** 세 종류 모두 지금 0·1·2가 차례로 돈다(slider `201201…`, swap `012012…`, context 어색한 장면 `120120…`). 개수 7·7·7은 그대로 두고 아래처럼 옮긴다. 연속 같은 칸은 2번을 넘지 않는다(`_alt.py` §6).
- **slider:** N1(0: 2 → 0) · N2(3: 2 → 0) · N3(5: 1 → 2) · N5(12: 2 → 1) · N7(14: 1 → 2) · N8(15: 2 → 1) · N9(16: 0 → 2) · N10(19: 0 → 2). 결과 `001002201201102121221`. slider는 축을 지켜야 해서 scale을 다시 쓰는 카드에만 옮겼다. 정답이 가장 긴 보기인 slider는 지금 2/21, 고친 뒤 5/21이다(W20 기준 70%에 멀다, `_reviewA_or-regional-spinal_longest.py`).
- **swap(options 순서만 바꿈, answer 문자열은 그대로):** 0: 0 → 2 · 1: 1 → 2 · 2: 2 → 0 · 3: 0 → 1 · 4: 1 → 2 · 5: 2 → 1 · 8: 2 → 0 · 9: 0 → 1 · 10: 1 → 2 · 11: 2 → 0 · 16: 1 → 0 · 18: 0 → 1. 결과 `220121010120012002112`.
- **context(scenes 순서만 바꿈):** 0: 1 → 0 · 1: 2 → 1 · 4: 2 → 1 · 8: 0 → 2 · 9: 1 → 0 · 10: 2 → 1 · 11: 0 → 2 · 12: 1 → 0 · 14: 0 → 1 · 15: 1 → 2 · 19: 2 → 0 · 20: 0 → 2. 결과 `010110122012021220102`.

### 4-2. context — 핸드오프 모양(v46 7번)

세 장면이 같은 뜻이고 어색한 장면 하나가 듣는 사람에게 맞지 않는 모양은 21장 모두 지켰다. 그러나 아래를 고친다.

| # | 카드 | 문제 | 고칠 값 |
|---|---|---|---|
| N20 ★ | 21장 모두의 어색한 장면 who | 라벨이 답을 말한다: `같은 환자에게 (전문어)`(0·3·6·9·10·12·18), `환자에게 (전문어)`(2·8·11·14·20), `같은 환자에게 (딱딱하게)`(1), `환자에게 (차갑게)`(4), `같은 환자에게 (차트 말투)`(13), `간호사 → 마취과 의사 (가르치듯)`(5·16·19), `(달래듯)`(7), `(돌려 말함)`(15·17) | 괄호와 `같은`을 뺀다. 환자 장면은 `환자에게`, 동료 장면은 `간호사 → 마취과 의사`. 18 맞는 장면의 `(전화)`는 말하는 방법이라 둔다 |
| N21 ★ | context 1 장면 1 · 3 장면 2 · 6 장면 2 · 9 장면 2 · 13 장면 1 · 20 장면 2 | 남자 환자를 she/her로 부른다 | 1 `He says the prep felt cold on his back, and otherwise he's comfortable.` · 3 `I'm watching the monitor — his numbers are steady so far.` · 6 `He says his chest feels tight, and his breath looks shallow to me.` · 9 `He felt a sharp zing down his leg just now.` · 13 `He's sleepy but wakes when I say his name, and his breathing looks steady.` · 20 `He's asking about general anesthesia, so he'd like to hear the plan from you.` |
| N22 (중) | context 4 어색한 장면 `You're nervous? Everyone is nervous. Just lie still.` | 듣는 사람이 아니라 차가운 말투가 어색하다(무시하는 말) | who `환자에게` · en `Being nervous is a common anxiety response to neuraxial procedures.` · fix 그대로 · why `뜻은 셋 다 '긴장된다'예요. 차트와 팀 사이에서는 짧게 적고 말하지만, 깨어 있는 환자에게 '신경축 시술에 대한 흔한 불안 반응'처럼 전문어로 말하면 위로가 되지 않아요. 긴장이 정상이라고 쉬운 말로 인정하고 곁에 있다고 말해요.` |
| N23 (중) | context 5 어색한 장면 `Let me explain what we confirm and why it matters, okay?`(마취과 의사에게) | 가르치는 말투가 어색한 것이고, 확인하는 내용이 빠져 다른 장면과 뜻도 다르다 | 어색한 장면: who `환자에게` · en `We confirm the local anesthetic concentration against the order.` · fix `We always confirm your medicine with a second person.` · 지금 장면 1(`환자에게`, 위 fix와 거의 같은 말)은 who `간호사 → 마취과 의사` · en `Can we confirm the drug, concentration, and expiration together?`로 · why `뜻은 셋 다 '확인하다'예요. 마취과 의사와는 항목을 짧게 맞추고 차트에는 결과를 적지만, 환자에게 '국소마취제 농도를 처방과 대조 확인한다'고 하면 무슨 말인지 몰라요. 두 사람이 약을 확인한다고 쉽게 말해요.` |
| N24 (약) | context 7 `…okay? Just relax.` · 16 `…okay?` · 19 `…okay?` | 환자에게 하는 달래는 말·쉬운 풀이를 전문가에게 한 것은 듣는 사람 불일치라 맞는 모양이다. 다만 끝의 `Just relax.`·`okay?`가 무례한 말투로 읽힌다 | 7 `Don't worry, we'll get everything ready for you.` · 16 `Lipid is a kind of fat, doctor — it goes in the vein for this.` · 19 `Suction, the machine that pulls fluid from the mouth, is here.` · why의 `알겠죠?` 인용도 뺀다 |
| N25 (약) | context 15·17 `(돌려 말함)` | 위기에 돌려 말하는 것은 말투 문제지만 선례상 둔다 | 라벨만 N20대로 |
| N26 (약) | why가 장면에 없는 말을 인용: 3 `텔레메트리`(장면은 `parameters outside set thresholds`) · 10 `경복부`(장면은 `by ultrasound`) · 12 `발생률, 기립성 두통`(장면은 `is rare; please report any`) · 14 `독립적 검증`(장면은 `requires verifying … laterality`) · 18 `에스컬레이션`(장면에 없음) | 학습자가 why와 장면을 맞춰 보지 못한다 | 3 `설정 기준을 벗어난 수치 알람` · 10 `초음파로 방광 용적을 정량화해` · 12 `경막 천자 후 두통은 드물다, 있으면 보고하라` · 14 `수술 부위 좌우 확인이 요구된다` · 18 `하지 운동 약화, 상행 감각 수준` |

### 4-3. swap `ko`

| # | 카드 | 지금 ko | 고칠 ko |
|---|---|---|---|
| N30 (약) | swap 1 정답 `It's a cold antiseptic, so feeling the cold is expected.` | `차가운 소독제로 등을 닦는 중이라 차가운 게 맞아요` | `차가운 소독제라서 차갑게 느껴지는 게 정상이에요`(en에 '닦는 중'이 없다. K2의 소독 주체 문제도 피한다) |
| N31 (약) | swap 4 정답 `…I'll talk you through it.` | `긴장되는 게 당연해요, 단계마다 말씀드릴게요` | `긴장되는 게 당연해요, 계속 말씀드리며 함께할게요`(en에 '단계마다'가 없다) |
| N32 (약) | swap 9 정답 `…I'm telling the anesthesiologist.` | `…지금 마취과 의사에게 알릴게요` | `최대한 가만히 계세요, 지금 마취과 의사에게 알리고 있어요`(진행형) |
| N33 (약) | swap 15 정답 ko | `…석션과 백을 준비하고 있어요` | `…흡인기와 백을 준비하고 있어요`(19 문장 ko와 맞춤) |
| N13 | swap 20 | 위 N13 | 위 N13 |

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장

en·ko를 바꾸는 문장은 B가 v46 필드(tag·icon·why·decoy·distractorsKo 둘·blank)를 새로 쓰고, 그 문장을 example로 쓰는 단어의 example·exKo도 옮긴다(§10). chunks·words는 모두 `_alt.py` §2로 V5·V8·V9·word_appears를 통과했다.

| # | 문장 | 지금 | 문제 | 고칠 값(en · chunks · words · ko) |
|---|---|---|---|---|
| S1 (중) [범위] | 1.4 | `I need you to hold still while I clean the area.` | 간호사가 등을 소독한다(F7, 주체 확인 못 함 — 역할 경계). 상황 1 어디에도 국소마취 주사의 따끔함 안내가 없다(KP 1.1은 차가움·눌림만) | `You'll feel a small pinch next, so hold still for me.` · `You'll feel / a small pinch next / , so hold still / for me / .` · `[w-feel, w-still]` · `다음에 살짝 따끔할 거예요, 그러니 가만히 계셔 주세요.` |
| S2 ★ [안전·잘못된 안심] | 3.3 | `That beeping sound just means the monitor is working.` | 확인 전에 "모니터가 작동한다는 뜻일 뿐"이라고 단정한다. slider 3 [1]·swap 3 오답과 같은 말이다 | `Beeping means the monitor is working, but I'll still check it.` · `Beeping means / the monitor is working / , but I'll still / check it / .` · `[w-beep, w-mean, w-monitor, w-work, w-check]` · `삐 소리는 모니터가 작동한다는 뜻이지만, 그래도 확인해 볼게요.` |
| S3 ★ [범위] | 7.4 | `I'm giving fluids now and keeping ephedrine ready.` | 간호사가 수액 투여를 정한다(swap 7 오답 `I'll give her ephedrine now…`와 같은 꼴) | `I'm keeping fluids and ephedrine ready for you.` · `I'm keeping / fluids and ephedrine / ready / for you / .` · `[w-keep, w-fluid, w-ephedrine, w-ready]` · `수액과 에페드린을 준비해 두고 있어요.` |
| S4 ★ [범위] | 8.4 | `Thank you for telling me — I'll add more coverage now.` | 추가 마취를 간호사가 한다(slider 8 오답 [2]와 같은 말) | `Thank you for telling me — anesthesia can add more coverage.` · `Thank you / for telling me / — anesthesia can add / more coverage / .` · `[w-thank, w-tell, w-anesthesia, w-add, w-coverage]` · `말씀해 주셔서 감사해요 — 마취과에서 마취를 보강할 수 있어요.` |
| S5 ★ [안전] | 9.4 | `I'll go let anesthesia know right away.` | 바늘이 들어간 상태에서 곁에 있는 마취과 의사를 찾으러 환자 곁을 떠난다(swap 9 오답 `Hold on, I'll go off and find the anesthesiologist…`와 같은 말) | `Stay still — I'm letting anesthesia know right now.` · `Stay still / — I'm letting / anesthesia know / right now / .` · `[w-stay, w-still, w-let, w-anesthesia, w-right]` · `가만히 계세요 — 지금 바로 마취과에 알리고 있어요.` |
| S6 ★ [안전·사실] | 10.3 | `It's normal to feel full after a spinal.` | 충만감 호소는 스캔으로 평가할 대상이다(F3 원문). slider 10 [1]·swap 10 오답과 같은 말 | `That full feeling after a spinal is worth checking.` · `That full feeling / after a spinal / is worth / checking / .` · `[w-full, w-feel, w-after, w-spinal, w-check]` · `척추마취 후의 가득 찬 느낌은 확인해 봐야 해요.` |
| S7 (중) | 17.4 | `Get the crash cart ready in case she doesn't respond.` | 마취과 의사에게 하는 명령형이다. ko `크래시 카트` | `The crash cart is here in case she doesn't respond.` · `The crash cart / is here / in case / she doesn't respond / .` · `[w-crash, w-cart, w-respond]` · `반응이 없을 경우를 대비해 응급 카트가 여기 있어요.` |
| S8 (중) | 19.3 | `Protect his head while he's seizing.` | 명령형(ko `보호하세요`) | `I'm protecting his head while he's seizing.` · `I'm protecting / his head / while / he's seizing / .` · `[w-protect, w-while, w-seize]` · `경련하는 동안 머리를 보호하고 있어요.` |
| S9 ★ [범위] | 20.3 | `We'll switch to general anesthesia for your safety.` | 간호사가 전환을 통보한다(전환 결정·설명·동의는 마취과). ko 합쇼체 | `The anesthesiologist will talk with you about general anesthesia.` · `The anesthesiologist / will talk with you / about / general anesthesia / .` · `[w-anesthesiologist, w-talk, w-general, w-anesthesia]` · `전신마취에 대해서는 마취과 의사가 말씀드릴 거예요.` |
| S10 (중) [약속] | 20.4 | `You won't feel anything once you're fully asleep.` | 간호사가 결과를 장담한다(swap 20 오답과 같은 말) | `Once you're fully asleep, the anesthesiologist stays with you.` · `Once / you're fully asleep / , the anesthesiologist / stays with you / .` · `[w-fully, w-asleep, w-anesthesiologist, w-stay]` · `완전히 잠드시면 마취과 의사가 계속 곁에 있어요.` |
| S11 (약) | 2.4 | `We're checking both sides so the block feels even.` | 확인한다고 블록이 고르게 되는 것은 아니다 | `We're checking both sides to see if the block feels even.` · `We're checking / both sides / to see if / the block feels even / .` · words 그대로 · `마취가 고르게 됐는지 보려고 양쪽을 확인하고 있어요.` |
| S12 (약) | 11.3 ko | `항응고제를 쓰면 혈종 위험이 더 높아집니다.` | 합쇼체(다른 ko는 해요체) | `항응고제를 쓰면 혈종 위험이 더 높아져요.` |
| S13 (약) chunks | 0.3 · 0.4 · 0.5 · 4.4 · 5.3 · 5.4 · 12.3 | `Curl your back / like a cat / would` · `if you need / to` · `— lean into / my arms` · `through every / step` · `The dose / and concentration match` · `before we draw / it up` · `, but let us / know` | 구 경계가 아닌 곳에서 잘랐다 | 0.3 `Curl / your back / like a cat would / .` · 0.4 `Try not to move / , but / tell me / if you need to / .` · 0.5 `I've got you / — lean / into my arms / .` · 4.4 `I'll talk you / through / every step / .` · 5.3 `The dose and concentration / match / what's ordered / .` · 5.4 `Let's confirm / the expiration date / before / we draw it up / .` · 12.3 `It's uncommon / , but / let us know / if it happens / .` |
| S14 (약) | 15.4 | `Let's support her airway while we push fluids.` | 팀 동작(`we`)이라 둔다. K11을 받으면 15.2와 함께 수액을 정하는 말이 이 문장 하나만 남는다 | 유지 |

**order 줄**(원문은 `_reviewA_or-regional-spinal_order.txt`). K와 묶인 줄은 K를 받을 때만 바꾸고, **「K와 상관없이」** 표시한 줄은 order에만 있는 말이라 그대로 고친다.

| # | order | 지금 | 고칠 값 |
|---|---|---|---|
| O1 | 0 줄 2 | `First, round your back out toward me, like a shrimp.` | (K1) `First, curl forward and round your back out, like a shrimp.` |
| O2 | 1 줄 1 · 설명 | `I'm cleaning your back with a cold antiseptic.` | (K2) `That's a cold antiseptic to clean your back.` · 설명 `무엇을 하는지 알리고`는 `등에 닿는 것이 무엇인지 알리고`로 |
| O3 | 2 줄 4 | `That's so the block feels even — let me know if anything feels sharp.` | (S11) `That's to see if the block feels even — let me know if anything feels sharp.` |
| O4 (중) [안전] | 3 줄 2 | `It's just the monitor tracking your numbers.` | (K5와 상관없이, 잘못된 안심) `It's the monitor tracking your numbers — let me check them.` |
| O5 | 7 줄 2 · 설명 | `Let's give fluids and have ephedrine ready.` · `함께 할 대응을 제안하고` | (K7) `Do you want fluids, and should I have ephedrine ready?` · `수액과 약을 쓸지 묻고` |
| O6 | 14 줄 2·3 · 설명 | `The right shoulder, matching your surgical site?` · `I'll mark it and verify with the team.` | (K9·K10) `Can you point to your surgical site for me?` · `We'll check the mark and verify it with the team.` · 설명 `부위가 수술 부위와 맞는지 되묻고, 표시와 대조하겠다고 말한 뒤`를 `수술 부위를 직접 가리키게 하고, 표시를 확인해 팀과 대조하겠다고 말한 뒤`로 |
| O7 (중) | 16 줄 3 · 설명 | `While help comes, get the lipid emulsion ready and prepare for possible seizures.` | (K와 상관없이, 의사에게 하는 명령형) `While help comes, I'll get the lipid emulsion and set up for possible seizures.` · 설명 `지질 유제와 경련 대비를 하고`는 그대로 |
| O8 | 17 줄 2·3 · 설명 | `Let's give atropine now and get the crash cart.` · `Be ready for pacing if she doesn't respond to it.` | (K13·K14) `Atropine is ready, and I'm getting the crash cart.` · `I'll set up for pacing if she doesn't respond to it.` · 설명 `아트로핀과 카트를 준비하자고 말하고, 반응이 없으면 페이싱에 대비하라고 이어 가고`를 `아트로핀이 준비됐다고 알리며 카트를 가져오고, 반응이 없으면 페이싱을 준비하겠다고 이어 가고`로 「§9-1-2에서 바뀜」 |
| O9 (중) | 19 줄 2·3 · 설명 | `Call for help now.` · `While help comes, get suction and oxygen ready.` | (K와 상관없이, 의사에게 하는 명령형) `I'm calling for help now.` · `While help comes, I'll get suction and oxygen ready.` · 설명 `바로 도움을 요청하고, 도움이 오는 동안 장비를 준비한 뒤`는 그대로 맞는다 |
| O10 ★ [범위] | 20 줄 2·3 · 설명 | `So for your comfort and safety, we'll switch to general anesthesia.` · `You'll be fully asleep and won't feel anything.` | (K와 상관없이, [범위]·약속) `So the anesthesiologist will talk with you about general anesthesia.` · `You'll be fully asleep, and the team will watch you closely.` · 설명 `전신마취로 전환한다고 알리고, 잠든 뒤의 느낌을 안내하고`를 `전환 설명은 마취과 의사가 한다고 잇고, 잠든 뒤에도 팀이 지켜본다고 안내하고`로 |
| O11 (약) | 9 줄 3 | `I'm right beside you, and I'm not going anywhere.` | 순회간호사는 장비를 가지러 자리를 뜰 수 있다 → `I'm right beside you through this.` |

order 줄 ko(B가 그대로 쓰거나 다듬는다): O1 `먼저 앞으로 숙여 새우처럼 등을 둥글게 말아 보세요` · O2 `등을 닦는 차가운 소독제예요` · O3 `마취가 고르게 됐는지 보려는 거예요 — 날카로운 느낌이 들면 알려 주세요` · O4 `모니터가 수치를 추적하는 소리예요 — 확인해 볼게요` · O5 `수액을 쓸까요, 에페드린도 준비해 둘까요` · O6 `수술 부위를 저에게 가리켜 주시겠어요` / `표시를 확인하고 팀과 함께 대조할게요` · O7 `도움이 오는 동안 지질 유제를 가져오고 경련에 대비할게요` · O8 `아트로핀 준비됐고, 응급 카트를 가져올게요` / `그것에 반응이 없으면 페이싱을 준비할게요` · O9 `지금 도움을 요청하고 있어요` / `도움이 오는 동안 흡인기와 산소를 준비할게요` · O10 `그래서 전신마취에 대해서는 마취과 의사가 말씀드릴 거예요` / `완전히 잠드시고, 팀이 곁에서 자세히 지켜볼 거예요` · O11 `이 시간 내내 바로 곁에 있을게요`. 그 밖에 order 16 줄 4 ko `씰룩거림` → `근육 떨림`(KO4와 맞춤), order 17 줄 2 ko `크래시 카트` → `응급 카트`(K13을 유지할 때도). O8의 ko는 「§9-1-2에서 바뀜」.

### 5-2. keyPhrase 문장의 ko만 (en·chunks 그대로, changes에 `fields: [ko]`)

| # | 문장 | 지금 ko | 고칠 ko |
|---|---|---|---|
| KO1 (중) | 0.2 `I'll hold your shoulders so you feel steady.` | `어깨를 잡아 드릴 테니 안정감을 느끼실 거예요.` | `흔들리지 않게 어깨를 잡아 드릴게요.`(결과 장담처럼 들리지 않게) |
| KO2 (중) | 8.2 `I'll let anesthesia know so we can add more coverage.` | `마취과에 알려서 마취 범위를 더 넓힐게요.` | `마취를 보강할 수 있게 마취과에 알릴게요.`(간호사가 넓히는 것처럼 읽히지 않게) |
| KO3 (약) | 11.1 | `신경축 마취는 척추혈종 위험을 높입니다.` | `신경축 마취는 척추혈종 위험을 높여요.` |
| KO4 (약) | 16.0 | `이명과 근육 씰룩거림이 있어요 — LAST가 걱정돼요.` | `이명과 근육 떨림이 있어요 — LAST가 걱정돼요.` |
| KO5 (약) | 17.1(K13을 유지할 때) | `…크래시 카트를 가져옵시다.` | `…응급 카트를 가져옵시다.` |
| KO6 (약) | 20.1(K17을 유지할 때) | `…전신마취로 전환하겠습니다.` | `…전신마취로 전환할 거예요.` |
| KO7 (약) | 1.1 | `차갑고 약간 눌리는 느낌이 들 텐데, 절개는 아니에요.` | `차갑고 약간 눌리는 느낌이 들 텐데, 칼로 자르는 건 없어요.` |

### 5-3. 변경 목록(`changes-or-regional-spinal.yaml`, 64건) 판정

- **단어 삭제 16건 모두 타당.** 공통 쉬운 단어 6(time·now·know·go·good·head)과 판단분 10(nice·then·get·take·more·cat·here·every·little·make). 모두 어느 문장도 태그하지 않게 됐고 고아·V3 위반이 없다(상황별 단어 수 최소 11, 검사 통과).
- **단어 ko 5건 모두 방향은 타당.** pressure(혈압·눌림)·help(도움)는 문장에 맞게 뜻을 보탰다. 다만 check·fall·site는 괄호만 붙여 **핵심 ko가 confirm·drop·area와 여전히 같다**(fall `떨어지다(하락)`, site `(수술) 부위`). check `살펴 확인하다`는 핵심이 `살펴 확인하다`로 confirm `확인하다`와 갈렸다 → fall·site 쪽은 §3 W7·W10.
- **문장 태그 43건 모두 타당.** `아직`의 still 5곳, hold still의 hold, right shoulder의 right, 12.2 staying·resting, 13.4 rest를 뺀 것은 헤드워드 ko와 문장 뜻이 달라서 맞다.
- **놓친 것:** §3 W6·W8·W9·W11의 같은 핵심 ko, W15 spinal, W16 shoot, W14 은행 단어와 겹치는 오답.

---

## 6. 저작자 메모 판정

**A 메모(`notes-or-regional-spinal-A.md`)**

| 메모 항목 | 판정 | 처리 |
|---|---|---|
| 5 tagline이 5.0·5.1과 겹침, 5.0은 양쪽 말이 됨 | 타당 | seed 5 tagline(§9-1). KP 5.0~5.2는 두 사람이 함께 하는 확인이라 유지 |
| 7.1 승압제 투여를 정하는 말, 7.0 tagline 겹침 | 타당 | K7, seed 7 |
| 11.0~11.2 tagline 겹침, 11.1 원리를 마취과에 설명 | 겹침은 타당. 11.1은 tagline을 고치면 학습자가 걱정의 근거를 대는 말(speak-up)이 되어 유지할 수 있다 | seed 11, KO3 |
| 15.2 투여 지시, 15.1 처치를 정하는 말에 가까움 | 15.2 타당. 15.1은 기도 지지와 백 마스크 **준비**라 위기에 간호사가 하는 일이다 → 동의하지 않음 | K11, 15.1 유지 |
| 16.1 주입 중단·지질 유제를 정하는 마취과 말, 16.2 지시형 | 16.1은 동의하지 않음: 멈추자는 말은 오너 기준상 누구나 하는 위기 말이고 `get`은 가져오는 일이다. 16.2는 타당 | 16.1 유지 + N9·N12, K12 |
| 17.1·17.2 마취과의 지시 | 타당 | K13·K14 |
| 19.1·19.2 마취과의 지시, 지시 없이 항경련제 준비 | 타당 | K15·K16 |
| 6.2·9.2·9.4 곁에 있는 마취과에게 알리기 | 6.2·9.2는 환자에게 "알리고 있어요"라고 하는 말이라 오너 기준상 괜찮다(유지). 9.4는 환자 곁을 떠나는 말이라 타당 | S5 |
| 2.2 레벨 판정 | 타당 | K4 |
| 8.4 추가 마취를 간호사가 함 | 타당 | S4 |
| 14.2 표시는 시술자가 | 타당(F5 원문) | K10 |
| 20.1·20.3 전환 결정·설명·동의는 마취과 | 타당 | K17·S9, goals 20 |
| 1.0·1.2 등 소독 주체 | 타당하나 원문이 주체를 명시하지 않는다(F7) | K2·K3·S1(역할 경계로) |
| 4.1·20.2(20.4) 결과 보장 | 타당 | K6·K18·S10 |
| 3.0·3.3 확인 전 단정 | 타당 | K5·S2, O4 |
| 10.3 확인 전 안심 | 타당(F3 원문) | S6 |
| 12.2 예방 근거 불확실 | 타당. 원문은 "근거 없음"이다(F1·F2) | K8 [사실] |
| 1.1 절개 없다는 사실 진술 | 사실이다(국소마취·척추 천자는 절개가 아니다). 문제는 주사의 따끔함을 빼먹은 것 | 유지 + S1·KO7 |
| 14 환자가 먼저 부위를 말함, 14.0 「우리가 어느 쪽을」, 14.1 답을 넣어 물음 | 14.1 타당(F5). 14.0은 환자가 직접 말하게 하는 열린 질문이라 F5와 맞다(유지) | K9, seed 14 |
| 2.0·9.0·18.0 다시 묻기 | 타당 | seed 2·9·18(KP는 유지) |
| ko 0.2 · 합쇼체 11.1·11.3·20.1·20.3 · 16.0 씰룩거림 · 17.1·17.4 크래시 카트 | 모두 타당 | KO1·KO3·S12·KO6·S9·KO4·KO5·S7 |
| "의심 KP를 뉘앙스 정답·example·맞는 장면에 쓰지 않았다" | 사실이지만 **오답에는 썼다**. 그래서 KP를 두면 같은 말을 정답과 오답으로 동시에 배운다(§2 4) | §9-2 「유지할 때 고칠 것」 |
| 결정 11 정리 | 타당. 놓친 것은 §5-3 | W6~W11·W15·W16 |

**B 메모(`notes-or-regional-spinal-B.md`)**

| 메모 항목 | 판정 | 처리 |
|---|---|---|
| 오답(distractorsKo) 둘 다 사실문인 문장 6.2·9.2·9.4·16.1·16.4·17.2·15.2·19.1·19.3·13.1 | 듣고 뜻 고르기는 en의 번역을 고르는 문항이라, 오답이 참인 문장이어도 en과 뜻이 다르면 문제없다. 유지 | 9.4·15.2·17.2·19.1·19.3은 K·S로 바뀌므로 B가 새로 쓴다 |
| 다시 볼 문장 목록 | 모두 위에서 판정 | §5·§9 |
| 19 order 줄 4 「지시하시면 준비」 | 줄 4 `…on your order.`는 맞는 꼴이다. 화자가 섞이는 것은 줄 2·3의 명령형이다 | O9 |
| 6·9 「곁에 있겠다」 줄 | 6 줄 3은 순회간호사가 할 수 있는 말이라 유지. 9 줄 3 `I'm not going anywhere`는 지킬 수 없는 약속에 가깝다(약) | O11 |

---

## 7. 표 — distractorsEn 품사가 다른 것·정답과 겹치는 오답·은행 단어 오답

187단어를 모두 봤다. 품사는 이 주제의 문장에서 쓰인 꼴로 판정했다. 대안은 모두 `length_tell`로 길이를 확인하고 `OFFENSIVE_CHIPS`와 확장 불쾌 목록, 단어 은행에 대 봤다(`_reviewA_or-regional-spinal_alt.py`·`_pos.py` → `.txt`, 길이 위반 0, 걸림 0, 은행 겹침 0). 맨 위 여섯 줄은 §3 W1~W4와 같은 것이다. twitch는 오답 `switch`가 은행 단어라 넣었다(`[twirl, twist]`). 받아들일 때 바꾸는 쪽만 고치고 나머지 하나는 그대로 둔다.

| 단어(품사) | 지금 오답(바꿀 것의 품사·문제) | 대안 |
|---|---|---|
| both(한정) | each · either(한정, either side = 양쪽) | each · neither |
| grab(동) | grasp(동, 같은 뜻) · grind | grin · grind |
| where(부) | there · wherever(부, 비슷한 뜻) | there · whether |
| possible(형) | positive · plausible(형, 비슷한 뜻) | positive · passable |
| steady(형) | sturdy(형, 비슷한 뜻) · shady | seedy · shady |
| full(형) | fool(명, 놀림말) · foul | dull · foul |
| back(명) | pack · black(형) | pack · rack |
| hold(동) | fold · hood(명) | fold · mold |
| same(형) | some(한정) · sane | tame · sane |
| block(명) | black(형) · blank | flock · blank |
| even(형) | ever(부) · seven(수) | odd · open |
| track(동) | crack(동·명, 속어 뜻) · tract(명) | trace · treat |
| heart(명) | heard(동 과거) · hearth | hearth · herd |
| everything(대) | everyone · everywhere(부) | everyone · nothing |
| through(전) | thorough(형) · throw(동) | toward · across |
| percent(명) | precinct · perfect(형) | precinct · parent |
| together(부) | tougher(형) · tether(명·동) | forever · tomorrow |
| slow(형) | slot(명) · slim | slim · slack |
| fluid(명) | fluent(형) · flood | flute · flood |
| drop(동) | drip · drug(명, 은행 단어) | drip · drown |
| far(부) | fair(형) · fur(명) | fast · flat |
| down(부) | dawn(명) · town(명) | about · aloud |
| while(명·접) | white(형) · wheel | whale · wheel |
| after(전) | alter(동) · offer(동) | above · amid |
| too(부) | two(수) · tool(명) | so · thus |
| interval(명) | internal(형) · interview | interior · interview |
| worse(형) | worth · nurse(명) | worth · coarse |
| okay(형) | oval · ocean(명) | oval · oily |
| drift(동) | draft · thrift(명) | draft · drill |
| local(명) | vocal(형) · loyal(형) | locale · lodge |
| switch(동) | twitch(동, 은행 단어) · swatch(명) | swish · stitch |
| comfort(명) | comfit(명, 드문 말) · comport(동, 드문 말) | comet · combat |
| twitch(동) | switch(동, 은행 단어) · twist | twirl · twist |

남긴 것: still `[slowly, softly]`(문장에서 `stay still`·`hold still`은 '가만히'라 부사로 읽힌다), shoot `short`(문장은 형용사적 `shooting`), double `[dabble, bubble]`(`double-check`의 앞말), post(`Post-spinal`의 앞말), bupivacaine `ropivacaine`·ephedrine `epinephrine`(같은 계열 약 이름이지만 ko가 달라 영어 고르기에서 갈린다), hematoma `hemorrhage`(가까운 개념이지만 다른 말).

---

## 8. 기계적 전수 확인 결과

스크립트는 모두 `<작업 폴더>/_reviewA_or-regional-spinal_*.py`이고, 결과는 같은 이름의 `.txt`다.

| 확인 | 범위 | 결과 |
|---|---|---|
| 검사기 함수 직접 호출(`_vcheck.py`) | 단어 187·문장 106·뉘앙스 63·order 21 | 위반 0 |
| pair | — | 이 주제에 pair 카드 없음 |
| chunks(V5·V8·V9 + 구 경계 눈 확인) | 106문장 | 검사 위반 0. 구 경계가 아닌 곳에서 자른 것: 비KP 7(S13), KP 11(§9-3) |
| blank | 106문장 | 정답 칸 0:26·1:27·2:27·3:26. 정답이 혼자 가장 긴 보기 24, 혼자 가장 짧은 보기 10(4지선다 우연 기대치 약 50%보다 낮음). 다만 오답 하나가 정답과 길이가 크게 다른(`length_tell`) 문장이 12개다: 0.3 `shoulders` · 1.0 `lotion`·`gel` · 3.0 `bed` · 6.4 `mood` · 9.0 `warm` · 9.2 `radiologist`·`cardiologist` · 11.0 `antacid`·`vitamin` · 11.3 `antacids`·`laxatives` · 12.4 `itch`·`rash` · 15.2 `bags`·`pads` · 17.3 `appetite` · 20.3 `convenience`(`_checks.txt` B절). 검사기 규칙 위반은 아니고 B 몫이다(§10). 1.0·3.0·15.2·20.3은 K·S로 문장이 바뀌면 새로 쓴다 |
| distractorsEn 품사·뜻 겹침·은행 겹침 | 187단어 | §7 표 33줄(품사 27, 뜻 겹침 5, 은행 겹침 3, 드문 말 1 — 겹쳐 셈) |
| distractorsKo 길이·같은 ko | 187단어 | 길이 위반 0. 같은 핵심 ko 7쌍(§3 W6~W11) |
| cue가 ko를 되풀이 | 187단어 | 중 5·약 9(§3 W12·W13) |
| decoyChips 다른 경로·불쾌 조각 | 187단어 | 다른 경로 0, 확장 목록 걸림 3(far `fat`, gently·general `gin`) |
| swap 이어 읽기 | 21장 63보기 | 21장 모두 before[0]·before[2]가 비어 있어 보기 하나가 문장 전체다. 63보기 모두 자연스럽게 읽힌다. 문제는 내용이다: swap 8장(2·3·4·7·15·16·17·20)의 오답이 같은 상황 KP와 같은 말이고(§2 4, swap 16은 0.97), swap 20 정답에 카드 words가 없다(N13) |
| 뉘앙스 보기 ↔ 같은 상황 문장 유사도(0.72 이상) | 63장 | slider 16 [2] ≈ 16.1(0.84), swap 16 오답 ≈ 16.1(0.97)·16.4(0.73), swap 17 오답 ≈ 17.1(0.77), swap 20 오답 ≈ 20.2(0.77). 눈으로 본 같은 뜻: §2 4 표 |
| 같은 상황 카드끼리(`_xcard.py`) | 21상황, 고친 뒤 상태 | 새로 쓴 보기끼리 겹침 0. 원래 있던 오답 반복 2(약): slider 7 [1] ≈ swap 7 오답(0.87), slider 12 [2] ≈ swap 12 오답(0.78) — 같은 틀린 생각을 두 카드가 되풀이한다. slider 1 [1]·[2]와 swap 1 정답이 `It's a cold antiseptic, …`로 같은 머리를 써서 0.68~0.69(뜻은 다름). 「유지할 때 고칠 것」 대안 10개는 같은 상황 KP·정답과 0.60 미만 |
| 정답에 카드 단어(`_cardwords.py`) | slider·swap 42장 | 지금 slider 20·swap 20만 정답에 카드 단어가 없다 → N11·N13 뒤 0 |
| 대명사·성별(`_gender.py`) | 문장 106·order 84줄·뉘앙스 전 필드·tagline | 문장·order·tagline은 맞다. 뉘앙스 9곳 틀림(N4·N6·N21) |
| 정답 칸·어색한 장면 칸 | slider·swap·context 각 21 | 모두 7·7·7이지만 0·1·2가 차례로 돈다 → §4-1 끝에서 섞음 |
| 상황별 단어 수(V3)·고아 | 21상황 | 11~16, 고아 0. K·S를 모두 받으면 10~17, 고아 0, V15 위반 0(N14 반영 시)(`_alt.py` §3) |
| 새 수치 | 문장·tagline·제안 | 이미 있는 수치(5.1·tagline 5 `0.5 percent`, 17.0·17.3·tagline 17 `30s`) 밖의 새 수치 없음. 제안 tagline에는 수치가 없다 |
| 노인(3·10·14·18) 말투 | 해당 문장·order·뉘앙스 | 아이처럼 대하는 말(호칭·칭찬 반복) 없음 |

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정

keyPhrase는 학습자(수술실 간호사)가 하는 말이다. tagline은 상대(persona)가 대화 화면에서 처음 하는 말이고, 서버 롤플레이 프롬프트에도 들어간다. 21상황마다 정본 seed(`nurse/topics/or.yaml`, `theme: or-regional-spinal`, 읽기만)의 persona·tagline·goals를 첫 KP·order 첫 줄·뉘앙스 청자와 나란히 놓았다(`_reviewA_or-regional-spinal_seed.txt`). 제안 tagline은 같은 상황의 문장·blank 오답·order·slider·swap·context 보기와 모두 대조했다(`_tagwrong.py` → `.txt`). 가장 닮은 것이 0.47이고, 새 수치는 없다.

**뉘앙스 청자는 21상황 모두 persona.sub와 같다**(동료 7상황은 마취과 의사, 환자 14상황은 환자). slider 9 정답만 같은 자리의 마취과 의사에게 하는 말인데, cue가 그 장면을 적고 있어 그대로 둔다. 판정 기호: **(가)** KP가 상대의 목소리이거나 상대 몫의 일, **(나)** tagline이 학습자의 말이거나 persona가 학습자를 묘사, **(다)** tagline이 학습자가 알리거나 물을 것을 먼저 함(환자 상황은 이미 말한 증상을 학습자가 다시 묻게 됨), **✓** 그대로.

| 상황 | persona(상대) | 지금 tagline | 첫 KP(X.0) | 판정 | 결정 · 제안 tagline |
|---|---|---|---|---|---|
| 0 체위 보조 | 환자 Katherine 43 | `Can you help me curl forward? …` | `Round your back out toward me, …` | (가) 0.0 | tagline ✓ · K1 |
| 1 무균 준비 | 환자 Roy 54 | `That feels cold on my back — what are you putting on me?` | `I'm cleaning your back …` | (가) 1.0·1.2 | tagline ✓ · K2·K3 · K2·K3을 받으면 brief `무균 준비를 진행하며 환자에게 절차를 설명하고 안심시키세요.` → `무균 준비 동안 환자에게 절차를 설명하고 안심시키세요.` |
| 2 블록 레벨 | 환자 Brenda 51 | `It feels cold up to about my belly button — is that where it's supposed to be?` | `Tell me where the cold feels different as I move up.` | (다) 이미 말한 레벨을 다시 묻는다 · (가) 2.2 | **B** `They said you'd check how numb I am — what do I need to do?` · K4 |
| 3 활력 감시 | 환자 Alan 62 | `The machine keeps beeping — is something wrong with me?` | `The beeping is just the monitor …` | ✓(KP는 K5) | tagline ✓ |
| 4 안심 | 환자 Melissa 36 | `I've never been awake for surgery before …` | `It's normal to feel nervous …` | ✓ · goals[1] `통증 없이 진행됨을 설명하고 곁을 지킨다`는 약속 | goals[1] → `느낄 수 있는 감각을 미리 알리고 곁을 지킨다`(묶인 4.1·4.2·4.4와 맞음, K6을 받을 때) |
| 5 국소마취제 확인 | 마취과 Novak · `항목을 소리내어 확인한다` | `Let's confirm the local — bupivacaine 0.5 percent, right dose and expiration?` | `Can we confirm the drug, concentration, and dose?` | **(다)** 5.0~5.2를 먼저 한다 · (나, 약) 말투가 학습자가 할 일 | **B** `Here's the local for the spinal — can you check it with me?` · speakingStyle `확인을 청하고 함께 읽는다` |
| 6 레벨 상승 | 환자 Gary 57 | `My chest feels a little tight now, and the numbness seems to be creeping up.` | `Tell me if the numbness is moving up your chest.` | (다) 이미 말한 증상을 다시 묻는다 | **B** `My hands feel kind of tingly — is that supposed to happen?`(손 저림은 레벨 상승 신호. swap 6 오답 `That's perfectly normal…`은 그대로 틀린 말) 「§9-1-2에서 바뀜」 |
| 7 저혈압·서맥 | 마취과 Vega · `약물을 지시한다` | `Her pressure and heart rate are both dropping — classic sympathetic block; let's treat it.` | `Her pressure and heart rate are both falling.` | **(다)** 7.0을 먼저 한다 · (가) 7.1 | **B** `We're laying her back now — tell me how her numbers look.` + K7 |
| 8 블록 실패 | 환자 Cynthia 45 | `I can still feel sharp pain right there …` | `Show me exactly where you still feel sharp pain.` | ✓(위치를 묻는 후속 질문) | tagline ✓ |
| 9 이상 감각 | 환자 Derek 38 | `I felt a sharp zing shoot down my leg just now — is that normal?` | `Tell me right away if you feel any shooting or electric feeling.` | (다) 이미 느낀 감각을 "느끼면 말하라"고 한다 | **B** `Is the needle going in now? What if I feel something strange?`(9.0 안내 → 감각 → 9.1 질문 → 9.2 알림 순서가 된다) 「§9-1-2에서 바뀜」 |
| 10 배뇨 지연 | 환자 Helen 63 | `It's been hours and I still can't pee …` | `It can be hard to void for a while after a spinal.` | ✓ | tagline ✓ |
| 11 항응고 | 마취과 Marin · `근거를 확인한다` | `She's on a DOAC — before any neuraxial block, we need to confirm the timing for hematoma risk.` | `When did she last take her anticoagulant?` | **(다)** 11.0~11.2를 먼저 한다 | **B** `She's next for the spinal — anything I should know before we start?`(그러면 11.1은 학습자가 걱정의 근거를 대는 말이 된다) 「§9-1-2에서 바뀜」 |
| 12 두통 | 환자 Tara 32 | `My friend got a terrible headache after her spinal …` | `Post-spinal headaches are uncommon but can happen.` | ✓ | tagline ✓ · K8 · K8을 받으면 title `두통 예방 소통`(order 제목 ko도)과 brief `척추마취 후 두통 예방과 대처를 환자에게 설명하세요.`의 '예방'을 '안내'로(환자 행동으로 예방할 근거 없음, F1·F2) |
| 13 진정 | 환자 Louis 56 | `I feel really drowsy now… is it okay if I just drift off a little?` | `It's okay to feel sleepy — …` | ✓ | tagline ✓ |
| 14 부위 확인 | 환자 George 64 · `확인차 되묻는다` | `You're numbing my right shoulder for the surgery, correct?` | `Let's confirm together — which side are we blocking?` | (다) 환자가 먼저 부위를 말해 열린 질문이 뜻을 잃는다 · (가)·[사실] 14.1·14.2 | **B** `Is this where you double-check everything before the block?` · K9·K10 |
| 15 전척수마취 | 마취과 Rhodes | `The block's gone way too high — she can't breathe well and her pressure's crashing.` | `The block level is too high — she's struggling to breathe.` | **(다)** 15.0을 먼저 한다 · (가) 15.2 | **B** `She just said her arms feel heavy — what are you seeing?` + K11 「§9-1-2에서 바뀜」 |
| 16 LAST | 마취과 Storm · `프로토콜을 지시한다` | `She's got ringing in her ears and twitching — I think this is local anesthetic toxicity.` | `She has tinnitus and muscle twitching — I'm worried about LAST.` | **(다)** 16.0을 먼저 한다 · (가) 16.2 | **B** `I'm still injecting — how's she doing on your side?`(16.1 `stop the injection`이 뜻을 갖는다) + K12 |
| 17 급성 서맥 | 마취과 Alcott · `짧게 지시한다` | `Her heart rate just dropped into the 30s — grab atropine, we can't let this stall.` | `Her heart rate is in the 30s and dropping.` | **(다)** 17.0을 먼저 하고 아트로핀까지 지시한다 · (가) 17.1·17.2 · goals[1] `atropine 투여` | **B** `I'm still working at her back — how's her heart rate?` + K13·K14 · goals[1] → `atropine과 응급 장비를 신속히 준비한다`(묶인 17.1·17.2·17.4와 맞음) 「§9-1-2에서 바뀜」 |
| 18 척추혈종 | 환자 Susan 53 | `The numbness in my legs is getting worse and my back is really hurting now.` | `Tell me if the weakness is getting worse or spreading.` | (다) 이미 말한 악화를 다시 묻는다 | **B** `My legs still feel numb, and now my back really hurts.`(오래가는 저림은 F9의 주 징후다) 「§9-1-2에서 바뀜」 |
| 19 경련 | 마취과 Patel · `지시가 명확하다` | `He's seizing — protect his head and get suction and airway ready now.` | `He's seizing — let's protect his head and airway.` | **(다)** 19.0·19.1을 먼저 하고 장비를 지시한다 · (가) 19.1·19.2 | **B** `Something's wrong — he just stopped answering me!` + K15·K16 |
| 20 전신마취 전환 | 환자 Kevin 41 | `So the spinal isn't working — does that mean you'll put me all the way to sleep now?` | `The spinal didn't give us enough coverage.` | (가) 20.1·20.2 · goals 둘 다 [범위](전환 이유 설명·동의 확인) | tagline ✓ · K17·K18 · brief `부위마취 실패로 전신마취 전환이 필요한 환자에게 설명하세요.` → `…환자의 걱정을 듣고 마취과 의사의 설명으로 이어 주세요.` · goals[0] → `블록이 충분하지 않았음을 알리고 전환 설명을 마취과 의사에게 잇는다`(20.0·20.1·20.3) · goals[1] → `잠든 뒤에도 팀이 곁에 있음을 알려 안심시킨다`(20.2·20.4) |

**동료 7상황 — 선택 비교.** 표의 "tagline이 이미 지시한 것", "KP가 요청에 대한 답인지 스스로 정한 말인지(오너 기준)", "오답이 여전히 오답인지"를 지금 tagline과 제안 tagline에 모두 대 봤다.

| 상황 | 지금 tagline이 이미 한 것 | 선택 A(상대를 다른 직군으로) | 선택 B(tagline만) | 선택 C(KP를 질문·요청·복창으로) | 권고 |
|---|---|---|---|---|---|
| 5 | 약·농도·용량·유효기간 확인을 먼저 꺼냄 | ✗ 약 이중 확인은 마취과와 하는 일이고 slider 5 cue·swap 5 who가 마취과 | ✓ 확인을 청하는 말로 바꾸면 5.0~5.2가 답이 된다. 오답(믿고 넘어감·나중에 확인)은 여전히 틀림 | 불필요 | **B** |
| 7 | 7.0 보고, "치료하자" | ✗ cue·who·why 세 장이 "마취과가 정한다"에 기대 있음 | ✓ 7.0이 답이 된다. 그러나 7.1은 여전히 간호사가 수액을 정함 | ✓ 7.1을 질문으로(K7) | **B + C** |
| 11 | 11.0~11.2 전부 | ✗(같은 이유) | ✓ 학습자가 항응고제를 짚는 말이 된다. 오답(안전하다·진행 못 한다고 간호사가 단정)은 여전히 틀림 | 불필요(11.1은 근거를 대는 말로 읽힘) | **B** |
| 15 | 15.0 보고 | ✗ | ✓ 15.0이 답이 된다 | ✓ 15.2를 준비 알림으로(K11) | **B + C** |
| 16 | 16.0 보고·LAST 의심 | ✗ | ✓ 주입 중이라 16.1의 멈추자는 말이 맞는 자리에 온다 | ✓ 16.2를 내가 부르는 말로(K12) | **B + C** |
| 17 | 17.0 보고 + **아트로핀 지시** | ✗ | ✓ 약을 지시하지 않아야 swap 17 오답(아트로핀을 하자)이 계속 오답이다. 지금 tagline을 두면 그 오답이 지시의 복창이 되어 정답이 둘이 된다 | ✓ 17.1·17.2를 준비 알림으로(K13·K14) | **B + C** |
| 19 | 19.0 보고 + **흡인·기도 장비 지시** | ✗ | ✓ 장비를 지시하지 않아야 19.1이 학습자가 스스로 하는 준비가 된다 | ✓ 19.1·19.2(K15·K16) | **B + C** |

선택 A는 7상황 모두 권하지 않는다. 동료 카드 세 장(slider cue·swap who·context 장면 who와 why)이 모두 "투약·처치는 마취과가 정한다"를 축으로 쓰여 있어, 상대를 바꾸면 상황마다 세 장을 다시 써야 하고 KP 대부분의 청자도 어긋난다.

### 9-1-2. 새 tagline 보완 — 증상 출처·장면 이어짐·K13 (2026-12-22)

앞 절과 다르면 이 절이 맞다. 바뀐 곳은 앞 절의 그 자리에 「§9-1-2에서 바뀜」이라고 적었다.

**(1) 새 tagline이 들인 증상의 출처**

| # | 사실 | 판정에 쓴 내용 | 출처(URL, 조회일 2026-12-22) | 확인 수준 |
|---|---|---|---|---|
| F14 | 손·팔의 저림이나 감각 저하 | NYSORA의 척수 분절별 표: C6~C8(손·팔)이 막히면 이상 감각·감각 저하, 근력 저하, 숨참. T1~T4는 저혈압·서맥 | https://www.nysora.com/anesthesia/high-or-total-spinal-anesthesia/ | 원문에서 해당 표를 읽음(교육 자료) |
| F15 | 팔 힘 빠짐 | NHS Borders: 고위 블록의 특징에 `weakness of upper limbs`와 호흡 곤란. NHS SJH: 저혈압·서맥 → 호흡 곤란 → 팔 마비 순서 | https://www.rightdecisions.scot.nhs.uk/nhs-borders-clinical-guidelines/emergency-care/obstetric-emergencies/high-regional-or-total-spinal-block · https://www.rightdecisions.scot.nhs.uk/sjh-theatres-and-anaesthetics/anaesthetic-emergencies/3-11-high-central-neuraxial-block/ | 원문에서 해당 문장을 읽음(기관 지침) |

- **6 손 저림:** 고위 블록의 신호라는 근거는 있다(F14). 그래도 tagline은 바꾼다. 손(C6~C8)은 가슴(T1~T4)보다 위 분절이라, 손이 저리다는 환자에게 KP 6.0이 「가슴 쪽으로 올라오면 말해 달라」고 하면 순서가 거꾸로다.
- **15 팔이 무거움:** 세 자료 모두 「무겁다」고 쓰지 않는다. 확인된 말은 힘 빠짐(weakness)이라 `heavy`를 `weak`으로 바꾼다.

**(2) 새 tagline → X.0 → order 첫 줄 → 뉘앙스 장면**

| 상황 | 이어짐 | 최종 tagline | 함께 다시 볼 곳 |
|---|---|---|---|
| 2 | 이어진다. 검사 전이라 2.0·order 줄 1이 바로 답이 된다 | 그대로 `They said you'd check how numb I am — what do I need to do?` | slider 2 cue의 `Is that where it's supposed to be?`는 옛 tagline에 기대고 있어 `that`이 가리킬 것이 없다 → `Patient: "I only start to feel the cold around my belly button — is that where it's supposed to be?" You are not the one who judges the block level.` swap 2 who(레벨을 물을 때)는 검사 뒤 장면이라 둔다 |
| 5 | 이어진다 | 그대로 `Here's the local for the spinal — can you check it with me?` | 없음. 다만 5.1(이미 뽑음)과 5.4·swap 5(뽑기 전)의 시점은 tagline과 상관없이 원래 다르다(약, 유지) |
| 6 | **안 이어진다**((1)의 해부 순서). slider cue·swap who·context는 모두 가슴 답답함을 전제한다 | **`My chest feels a little tight — is that supposed to happen?`** | 없음. 답답함은 환자가, 「올라오는지」는 학습자가 처음 꺼내므로 6.0이 새 질문이 된다. order 줄 1·4, slider cue, swap who, context와 모두 맞는다 |
| 7 | 이어진다 | 그대로 `We're laying her back now — tell me how her numbers look.` | 없음(swap 7은 보고한 뒤 장면) |
| 9 | **안 이어진다.** 9.0만 감각이 오기 전에도 맞고 9.1·9.3·order 줄 1·4·slider cue·swap who·context·brief·goals는 모두 감각이 온 뒤다 | **`Whoa, a weird feeling just went down my leg — is that normal?`** | 없음. 「찌릿함」인지는 환자가 말하지 않아 9.0이 어떤 느낌인지 짚는 말이 되고, 9.1·order 줄 1은 바로 이어진다. 9.0은 앞으로의 일을 말하는 꼴이라 조금 어색하지만 둔다(확신 낮음) |
| 11 | **어색하다.** `anything I should know?`라고 묻는 의사에게 11.0이 되묻고, 항응고제가 갑자기 나온다. order 줄 1과는 맞는다 | **`I'm about to start her spinal — can you go over her meds with me?`** | 없음. 약을 함께 훑는 자리라 11.0과 order 줄 1이 모두 이어지고, slider cue·swap 11(투여 시각이 차트에 있음)과도 맞는다 |
| 14 | 이어진다. 단 **K9를 받을 때만**이다. 14.1을 유지하면 환자가 말하지 않은 `The right shoulder`를 학습자가 먼저 꺼낸다 | 그대로 `Is this where you double-check everything before the block?` | K9를 유지하면 14.1과 order 줄 2가 답을 먼저 준다. slider cue(환자가 오른쪽 어깨라고 말함)·swap who는 14.0에 답한 뒤 장면이라 둔다 |
| 15 | 이어진다. `heavy`만 바꾼다 | **`She says her arms feel weak now — what are you seeing?`** | 없음. 팔 증상은 이 상황의 다른 보기에 없다 |
| 16 | 이어진다. 주입 중이라 16.1·16.4의 「멈추자」와 맞는다 | 그대로 `I'm still injecting — how's she doing on your side?` | 없음 |
| 17 | X.0과는 이어진다. 그러나 `still working at her back`은 척추마취가 들어가기 전으로 읽혀, 블록 뒤의 서맥(F12)과 시점이 어긋날 수 있다 | **`The spinal's in — how's her heart rate doing?`** | order 줄 2~3은 (3)대로. 뉘앙스는 없음 |
| 18 | **첫 KP와 어긋난다.** 환자는 저림만 말했는데 18.0이 `the weakness`라고 한다 | **`My legs feel weak, and now my back really hurts.`** | 없음. order 줄 1·4, slider cue(더 나빠진 뒤), swap who, context 보고(`new leg weakness and worsening back pain`)와 맞는다. 운동 차단은 F9의 징후다 |
| 19 | 이어진다 | 그대로 `Something's wrong — he just stopped answering me!` | 없음 |

- 최종 tagline 12개를 같은 상황의 문장·order·slider·swap·context 보기와 대조했다. 유사도는 최대 0.49다(6 ↔ context의 의사 보고). blank 오답과 distractorsKo는 문장에 딸린 것이라 tagline이 바뀌어도 고칠 것이 없다.

**(3) K13 판정 — 바꾼다**

`Atropine is ready`는 요청 없이 이미 뽑아 두었다는 말로 읽힐 수 있다. 새 tagline 17도 아트로핀을 요청하지 않는다. 가져오는 일로만 읽히게 바꾼다.

| 곳 | 앞 제안 | 새 값 |
|---|---|---|
| K13(17.1) | `Atropine is ready — I'm getting the crash cart now.` | `I'll grab the atropine and the crash cart right now.` · chunks `I'll grab / the atropine / and the crash cart / right now / .` · words `[w-grab, w-atropine, w-crash, w-cart, w-right]` · ko `지금 바로 아트로핀과 응급 카트를 가져올게요.` |
| O8 줄 2 | `Atropine is ready, and I'm getting the crash cart.` | `I'll grab the atropine and the crash cart.` · ko `아트로핀과 응급 카트를 가져올게요` |
| O8 줄 3 | `I'll set up for pacing if she doesn't respond to it.` | `I'll set up for pacing if she doesn't respond to the atropine.` · ko `아트로핀에 반응이 없으면 페이싱을 준비할게요`(줄 2가 바뀌어 `it`이 흐려진다) |
| O8 설명 | `아트로핀이 준비됐다고 알리며 카트를 가져오고` | `아트로핀과 카트를 가져오겠다고 알리고` |

- 새 K13은 V5·V8·V9·`word_appears`를 통과했다. 상황 17의 slider·swap 보기와는 최대 0.55다. 17.1의 tag·icon·why·decoy·distractorsKo·blank는 B가 새 en에 맞춰 쓴다. ready의 example은 17.1로 옮기지 않는다.
- **같은 잣대에 걸릴 수 있는 K11(15.2 `…fluids and pressors are ready.`):** 상황 15도 승압제를 요청하지 않는다. K13과 똑같이 맞추려면 `I'm calling for help — I'll bring the fluids and pressors.`(chunks `I'm calling / for help / — I'll bring / the fluids and pressors / .` · words `[w-call, w-help, w-fluid, w-pressor]` · ko `도움을 요청할게요 — 수액과 승압제를 가져올게요.` · 검사 통과). 요청받은 범위 밖이라 K11 칸은 그대로 두고 **고를 대안**으로만 적는다.
- K7(7.1)은 준비할지 묻는 말이라 걸리지 않는다.

### 9-2. keyPhrase 문장 결정

63문장을 모두 판정했다. **바꾸기 권고 18(★ 8, 중 9, 약 1), 유지 45.** 판정 기준은 지난 오너 결정이다: 의사(마취과) 몫을 간호사가 정하거나 지시하는 말은 요청·질문·준비 알림 꼴로, 사실이 틀리면 바꾸고, 절대 규칙처럼 읽히는 말은 조건을 붙이고, 지킬 수 없는 약속은 바꾸고, 상대를 그 앞에서 3인칭으로 부르지 않는다. 위기에 누구나 하는 말(알리기·멈추기·도움 요청)과 어색하기만 한 말은 둔다.

대안 chunks·words는 모두 `verify_lesson_content.py` 함수(V5·V8·V9·`word_appears`)로 확인했다(`_reviewA_or-regional-spinal_alt.py` → `.txt` §2, FAIL 0). 새로 붙는 단어(curl·anesthesiologist·check·headache·point·ready·atropine·team·watch·closely)는 모두 이미 단어 은행에 있다. 18개를 모두 받은 상태로 모의 반영하면 상황별 단어 수 10~17, 고아 0, V15 위반 0이다(N14 반영 시). 옮겨야 할 단어 example은 `_alt.txt` §3 「example 옮김」에 단어별로 후보 문장까지 적었다.

| K | 문장 | 현재 en | 문제 | 대안 en | 대안 chunks | words | ko | 권고 | 연쇄 영향 |
|---|---|---|---|---|---|---|---|---|---|
| K1 (중) | 0.0 | `Round your back out toward me, like a shrimp.` | 등을 '저를 향해' 내밀라는 말은 등 뒤에서 바늘을 넣는 사람(마취과)의 말이다. 간호사는 환자 앞에서 어깨를 잡는다(0.2·0.5). 앉은 자세에서 환자 앞에 선 간호사 쪽으로 등이 나오지 않는다 | `Curl forward and round your back out, like a shrimp.` | `Curl forward / and round / your back out / , like a shrimp / .` | `[w-curl, w-round, w-back, w-shrimp]`(+curl) | `앞으로 숙여 새우처럼 등을 둥글게 말아 보세요.` | **바꾸기** | O1 · example round·back·shrimp |
| K2 (중) [범위] | 1.0 | `I'm cleaning your back with a cold antiseptic.` | 신경축 시술의 피부 소독은 시술자의 무균술 묶음 안에 있다. 간호사가 소독한다는 출처는 찾지 못했다(F7, 주체를 명시한 원문 없음 → 사실 오류로 단정하지 않음) | `That's a cold antiseptic to clean your back.` | `That's / a cold antiseptic / to clean your back / .` | 그대로 `[w-cold, w-antiseptic, w-clean, w-back]` | `등을 닦는 차가운 소독제예요.` | **바꾸기** | O2 · example clean·cold·antiseptic · tagline 1 `what are you putting on me?`에 바로 답이 된다 |
| K3 (약) [범위] | 1.2 | `Try to stay still while I prep the area.` | K2와 같은 이유로 `I` → `we`. 지금 chunks `while I / prep`도 구 경계가 아니다 | `Try to stay still while we prep the area.` | `Try / to stay still / while we prep / the area / .` | 그대로 | 지금 ko 그대로 `부위를 준비하는 동안 가만히 계셔 보세요.` | **바꾸기(약)** | example prep·area |
| K4 ★ [범위] | 2.2 | `That level looks just right for your surgery.` | 블록 레벨이 수술에 충분한지는 마취 제공자가 판정한다(F8). 같은 상황 slider 2 [2]·swap 2 오답이 같은 말을 틀렸다고 가르친다(§2 4) | `The anesthesiologist will check that level for your surgery.` | `The anesthesiologist / will check / that level / for your surgery / .` | `[w-anesthesiologist, w-check, w-level, w-surgery]`(−look −right) | `그 레벨이 수술에 맞는지는 마취과 의사가 확인할 거예요.` | **바꾸기** | example level·look·right·surgery · seed 2(K4를 받아야 새 tagline과 맞는다) |
| K5 (중) [잘못된 안심] | 3.0 | `The beeping is just the monitor tracking your numbers.` | 확인 전에 `just`로 소리를 깎아내린다. slider 3 [1]·swap 3 오답과 같은 말이다(§2 4) | `That beeping is the monitor tracking your numbers — let me check.` | `That beeping / is the monitor / tracking your numbers / — let me check / .` | `[w-beep, w-monitor, w-track, w-number, w-check]`(+check) | `그 삐 소리는 모니터가 수치를 추적하는 소리예요 — 확인해 볼게요.` | **바꾸기** | O4(K와 상관없이) · example beep·monitor·track·number |
| K6 (중) [약속] | 4.1 | `You won't feel pain, just some pressure at times.` | 블록 실패가 있다(상황 8·20). 결과를 장담한다. 같은 상황 slider 4 why가 '결과를 장담하기보다'라고 가르친다 | `You shouldn't feel pain, just some pressure at times.` | `You shouldn't feel / pain / , just some pressure / at times / .` | 그대로 | `통증은 없어야 하고, 가끔 눌리는 느낌만 있을 거예요.` | **바꾸기** | example pain · goals 4[1] |
| K7 (중) [범위] | 7.1 | `Let's give fluids and have ephedrine ready.` | 투약을 정하는 마취과 의사에게 수액을 주자고 정한다. slider 7 [1]·swap 7 오답과 같은 꼴이고 slider 7 why가 '투여해야 해요'를 결정을 대신하는 말로 가르친다 | `Do you want fluids, and should I have ephedrine ready?` | `Do you want / fluids / , and should I / have ephedrine ready / ?` | `[w-fluid, w-ephedrine, w-ready]`(−give) | `수액을 쓸까요, 에페드린도 준비해 둘까요?` | **바꾸기** | O5 · N14(S3과 함께 받을 때) · example give·fluid·ephedrine·ready · seed 7 |
| K8 ★ [사실] | 12.2 | `Staying hydrated and resting can help.` | 두통이 생기기 전에 하는 말이라 예방으로 읽힌다. 침상안정·수액은 예방 근거가 없고(F1), 예방 목적 침상안정은 비권고(F2 원문, D). 수분 유지·눕기는 두통이 생긴 뒤 증상 완화로만 허용된다 | `If a headache starts, lying down and staying hydrated can ease it.` | `If a headache starts / , lying down / and staying hydrated / can ease it / .` | `[w-headache, w-hydrated]`(−help) | `두통이 생기면 누워 있고 수분을 잘 유지하는 게 덜어 줄 수 있어요.` | **바꾸기** | example hydrated · help는 다른 문장에 남음 |
| K9 ★ [사실] | 14.1 | `The right shoulder, matching your surgical site?` | 답을 넣어 묻는다. 지침은 환자가 부위를 직접 말하게 한다(F5 원문: VA "state (NOT confirm)", PA Advisory "Which side is the surgery on?"). slider 14 [0]이 같은 말을 오답으로 둔다 | `Can you point to your surgical site for me?` | `Can you point / to / your surgical site / for me / ?` | `[w-point, w-surgical, w-site]`(−shoulder −match) | `수술 부위를 저에게 가리켜 주시겠어요?` | **바꾸기** | O6 · example surgical·site · seed 14 |
| K10 ★ [사실·범위] | 14.2 | `I'll mark it and verify with the team.` | 부위 표시는 시술에 책임지고 그 자리에 있을 licensed practitioner가 한다(F5 원문). slider 14 why `표시는 시술하는 사람이 해요`와 정면으로 부딪힌다 | `We'll check the mark and verify it with the team.` | `We'll check / the mark / and verify it / with the team / .` | `[w-check, w-mark, w-verify, w-team]`(+check) | `표시를 확인하고 팀과 함께 대조할게요.` | **바꾸기** | O6 · example mark·verify |
| K11 ★ [범위] | 15.2 | `Push fluids and pressors — I'll call for help.` | 마취과 의사에게 승압제 투여를 지시한다. swap 15 오답 `Let's push the pressors…`와 같은 꼴, slider 15 why와 어긋난다 | `I'm calling for help — fluids and pressors are ready.` | `I'm calling / for help / — fluids and pressors / are ready / .` | `[w-call, w-help, w-fluid, w-pressor, w-ready]`(−push) | `도움을 요청할게요 — 수액과 승압제가 준비돼 있어요.` | **바꾸기** | example push(15.4로)·pressor·call |
| K12 (중) | 16.2 | `Call for help and prepare for possible seizures.` | 마취과 의사에게 도움을 부르라고 시키는 명령형. 도움 요청은 간호사가 스스로 한다 | `I'm calling for help — let's prepare for possible seizures.` | `I'm calling / for help / — let's prepare / for possible seizures / .` | 그대로 | `도움을 요청할게요 — 경련 가능성에 대비합시다.` | **바꾸기** | O7(K와 상관없이) · example prepare·possible·seizure |
| K13 ★ [범위] | 17.1 | `Let's give atropine now and get the crash cart.` | 아트로핀 투여를 간호사가 정한다. swap 17 오답 `Let's give atropine now and get ready to start pacing.`(0.77)과 같은 말이고, slider 17 why가 `아트로핀 투여와 페이싱 시작은 마취과 의사가 정해요`라고 가르친다. tagline 17이 아트로핀을 지시하는 지금은 복창처럼도 읽힌다(seed 17) | `Atropine is ready — I'm getting the crash cart now.` | `Atropine is ready / — I'm getting / the crash cart / now / .` | `[w-atropine, w-ready, w-crash, w-cart]`(−give) | `아트로핀 준비됐어요 — 지금 응급 카트를 가져올게요.` | **바꾸기** | O8 · example crash·cart · goals 17[1] · seed 17 「§9-1-2에서 바뀜」 |
| K14 (중) | 17.2 | `Be ready for pacing if she doesn't respond.` | 마취과 의사에게 하는 명령형 | `I'll set up for pacing if the atropine doesn't work.` | `I'll set up / for pacing / if the atropine / doesn't work / .` | `[w-pacing, w-atropine]`(−ready −respond) | `아트로핀이 듣지 않으면 페이싱을 준비할게요.` | **바꾸기** | O8 · example pacing·respond(17.4로) |
| K15 (중) | 19.1 | `Get suction and oxygen ready.` | 마취과 의사에게 하는 명령형. tagline 19가 같은 지시를 먼저 한다 | `I'm getting suction and oxygen ready.` | `I'm getting / suction and oxygen / ready / .` | 그대로 | `흡인기와 산소를 준비할게요.` | **바꾸기** | O9(K와 상관없이) · example suction·oxygen · seed 19 |
| K16 ★ [범위] | 19.2 | `I'll draw up a benzodiazepine — call for help.` | 지시 없이 항경련제를 준비하고 의사에게 도움 요청을 시킨다. slider 19 [1] `I'll draw up a benzodiazepine now without waiting.`이 같은 말을 오답으로 두고, slider 19 why가 `항경련제는 마취과 의사가 결정`이라고 가르친다. order 19 줄 4 `…on your order.`와도 어긋난다 | `I'm calling for help — want me to draw up a benzodiazepine?` | `I'm calling / for help / — want me / to draw up / a benzodiazepine / ?` | 그대로 | `도움을 요청할게요 — 벤조디아제핀을 준비할까요?` | **바꾸기** | example benzodiazepine · N10과 함께 |
| K17 ★ [범위] | 20.1 | `For your comfort and safety, we'll switch to general anesthesia.` | 전환 결정·설명·동의는 마취과 의사 몫인데 간호사가 통보한다. 같은 상황 slider 20 why·swap 20 정답이 `마취과 의사가 설명`을 가르친다 | `The anesthesiologist will explain the switch — it's for your comfort and safety.` | `The anesthesiologist / will explain / the switch / — it's for your comfort and safety / .` | `[w-anesthesiologist, w-switch, w-comfort, w-safety]`(−general −anesthesia, 둘은 20.3에 남음) | `전환은 마취과 의사가 설명해 드릴 거예요 — 편안함과 안전을 위한 거예요.` | **바꾸기** | O10 · goals 20 · example comfort·safety·switch · N13 |
| K18 (중) [약속] | 20.2 | `You'll be fully asleep and won't feel anything.` | 결과를 장담한다. swap 20 오답 `Yes, you'll be completely asleep, and you won't feel a single thing.`(0.77)과 같은 말 | `You'll be fully asleep, and the team will watch you closely.` | `You'll be / fully asleep / , and the team / will watch you closely / .` | `[w-fully, w-asleep, w-team, w-watch, w-closely]`(−feel) | `완전히 잠드시고, 팀이 곁에서 자세히 지켜볼 거예요.` | **바꾸기** | O10 · example fully·asleep · goals 20[1] |

**유지 45문장(한 줄씩).** 괄호는 유지하면서 함께 고칠 것이다.
- 0.1 `Rest your arms on the pillow and stay still.` — 유지
- 0.2 `I'll hold your shoulders so you feel steady.` — 유지(KO1)
- 1.1 `You'll feel cold and some pressure, but no cutting.` — 유지(약, 따끔함은 S1에서 보충, KO7)
- 2.0 `Tell me where the cold feels different as I move up.` — 유지(냉감 검사는 PACU·L&D 간호사도 한다, F8)
- 2.1 `Can you feel this the same on both sides?` — 유지
- 3.1 `Your blood pressure and heart rate look good.` — 유지
- 3.2 `I'm watching everything closely the whole time.` — 유지(약, `the whole time`)
- 4.0 `It's normal to feel nervous being awake for this.` — 유지
- 4.2 `I'll be right here talking you through it.` — 유지
- 5.0 `Can we confirm the drug, concentration, and dose?` — 유지(두 사람 확인을 청하는 말)
- 5.1 `Bupivacaine 0.5 percent — is that what's drawn up?` — 유지(chunks §9-3)
- 5.2 `Let's double-check the expiration together.` — 유지
- 6.0 `Tell me if the numbness is moving up your chest.` — 유지(seed 6)
- 6.1 `Take a slow, easy breath for me — how does that feel?` — 유지(chunks)
- 6.2 `I'm letting anesthesia know right away.` — 유지(환자에게 하는 말이라 3인칭이 괜찮다)
- 7.0 `Her pressure and heart rate are both falling.` — 유지(seed 7)
- 7.2 `I'll grab atropine in case the rate keeps dropping.` — 유지(가져오는 일)
- 8.0 `Show me exactly where you still feel sharp pain.` — 유지
- 8.1 `You shouldn't feel anything sharp — thank you for telling me.` — 유지(chunks)
- 8.2 `I'll let anesthesia know so we can add more coverage.` — 유지(KO2)
- 9.0 `Tell me right away if you feel any shooting or electric feeling.` — 유지(seed 9)
- 9.1 `Which leg, and how far down did it go?` — 유지(chunks)
- 9.2 `I'm letting the anesthesiologist know immediately.` — 유지
- 10.0 `It can be hard to void for a while after a spinal.` — 유지(약, `void`는 쉬운 말 `pee`가 낫지만 의료 현장 말)
- 10.1 `Let me check your bladder with a quick scan.` — 유지(chunks)
- 10.2 `We can help empty it if it's too full.` — 유지
- 11.0 `When did she last take her anticoagulant?` — 유지(seed 11)
- 11.1 `Neuraxial anesthesia raises the risk of spinal hematoma.` — 유지(새 tagline 아래 걱정의 근거를 대는 말, KO3)
- 11.2 `Let's confirm the safe interval before proceeding.` — 유지(함께 확인, F9 간격 기반)
- 12.0 `Post-spinal headaches are uncommon but can happen.` — 유지
- 12.1 `Tell us if you get a headache that's worse when you sit up.` — 유지(체위성 두통, F2)
- 13.0 `It's okay to feel sleepy — I'm watching your breathing.` — 유지
- 13.1 `Take a nice deep breath for me now and then.` — 유지(chunks)
- 13.2 `I'll wake you gently if I need you.` — 유지
- 14.0 `Let's confirm together — which side are we blocking?` — 유지(열린 질문, F5와 맞음; chunks)
- 15.0 `The block level is too high — she's struggling to breathe.` — 유지(seed 15)
- 15.1 `Let's support her airway and get ready to bag her.` — 유지(위기 준비, chunks)
- 16.0 `She has tinnitus and muscle twitching — I'm worried about LAST.` — 유지(KO4, seed 16)
- 16.1 `Let's stop the injection and get the lipid emulsion.` — 유지(멈추기는 누구나 하는 위기 말, `get`은 가져오는 일; N9·N12 필수)
- 17.0 `Her heart rate is in the 30s and dropping.` — 유지(seed 17)
- 18.0 `Tell me if the weakness is getting worse or spreading.` — 유지(seed 18)
- 18.1 `Can you still move your toes and feel me touch here?` — 유지
- 18.2 `I'm calling anesthesia right now — this needs quick attention.` — 유지(F9 긴급)
- 19.0 `He's seizing — let's protect his head and airway.` — 유지(seed 19)
- 20.0 `The spinal didn't give us enough coverage.` — 유지

**유지할 때 고칠 것.** 오너가 K를 받지 않고 지금 KP를 두면, 같은 말을 오답으로 가르치는 카드를 고쳐야 한다(§2 4). 대안 문장은 B가 길이·유사도를 다시 잰다.

| K를 유지하면 | 고칠 것 |
|---|---|
| K1 | chunks `Round / your back out / toward me / , like a shrimp / .`(§9-3) |
| K2 | 없음(F7 확인 못 함이라 사실 오류 아님). swap 1 ko는 N30대로 |
| K3 | chunks `Try / to stay still / while I prep / the area / .`(§9-3) |
| K4 | slider 2 [2]와 swap 2 오답을 KP와 다른 넘침으로: slider 2 [2] `That level is perfect, so we can start the surgery now.` · swap 2 오답 `You're all set, so the surgery can start right away.` · note `수술을 시작해도 되는지는 마취과 의사가 정하는데 간호사가 정한다.` |
| K5 | slider 3 [1](N2 뒤에도 [1]) → `It's probably nothing, so try not to worry about it.` · S2는 그대로 받는다 |
| K6 | 카드 오답은 '아무것도 못 느낀다'라 KP와 갈린다. slider 4 why 끝에 `통증이 없도록 마취하지만 눌림은 느낄 수 있다고 미리 말해요.`를 더한다 |
| K7 | slider 7 [1] → `I'll start the ephedrine while you set up.` · swap 7 오답 `We should go ahead and give her some ephedrine.` → `I'll start the ephedrine myself right now.` · slider 7 why의 `'투여해야 해요', '투여하세요'는`을 `'제가 줄게요', '투여하세요'는`으로 |
| K8 | 사실과 달라 유지를 권하지 않는다. 그래도 두면 slider 12 why 끝에 `수분 유지와 누워 있기는 두통이 생긴 뒤 증상을 덜어 주는 방법이에요.`를 더한다 |
| K9 | 사실과 달라 유지를 권하지 않는다. 그래도 두면 slider 14 [0](N7 뒤에도 [0]) → `Sounds right — I'll go with what you said.` |
| K10 | 사실과 달라 유지를 권하지 않는다. slider 14 why `표시는 시술하는 사람이 해요`는 사실(F5)이라 지우지 않는다 → 같은 상황에서 KP와 why가 계속 부딪힌다 |
| K11 | swap 15 오답 `Let's push the pressors and start bagging her right now.` → `I'll hang a pressor drip on my own right now.` · note `지시 없이 승압제를 간호사가 혼자 시작한다.`(slider 15 새 [2]와 겹치지 않게) |
| K12 | 없음 |
| K13 | swap 17 오답 → `I'll give the atropine myself and start pacing her.` · note `아트로핀과 페이싱은 마취과 의사가 정하는데 간호사가 혼자 하겠다는 말이다.` · KO5 · chunks `Let's give atropine / now / and get / the crash cart / .`(§9-3) |
| K14 | 없음(slider 17 [2]는 `start pacing`이라 갈린다) |
| K15 | 없음 |
| K16 | N10(slider 19 새 scale)을 꼭 받는다. order 19 줄 4 `After that, I'll draw up a benzodiazepine on your order.`는 맞는 말이라 그대로 둔다(KP보다 order가 옳다) |
| K17 | slider 20 why의 `간호사가 직접 설명하는 것은 모두 맞지 않아요`와 부딪힌다(why는 사실이라 둔다) · KO6 · goals 20은 지금대로 두면 [범위] |
| K18 | swap 20 오답 → `Nothing can go wrong once you're asleep, I promise.` · note `잠든 뒤 결과를 간호사가 장담한다.` |
| 16.1(유지 권고) | N9(slider 16 새 scale·why)와 N12(swap 16 새 오답·note)를 꼭 받는다. 받지 않으면 KP 16.1과 같은 말이 오답으로 남는다 |

### 9-3. keyPhrase chunks 보고 (en은 그대로, chunks만)

구 경계가 아닌 곳에서 자른 KP 11문장. 대안은 모두 V5·V8·V9 통과(`_alt.txt` §2 `R` 줄). K1·K3·K13을 받으면 그 문장의 chunks는 K 대안으로 대신한다.

| 문장 | 지금 | 대안 |
|---|---|---|
| 0.0(K1 유지 시) | `Round your back out / toward me / , like / a shrimp / .` | `Round / your back out / toward me / , like a shrimp / .` |
| 1.2(K3 유지 시) | `Try to stay still / while I / prep / the area / .` | `Try / to stay still / while I prep / the area / .` |
| 5.1 | `Bupivacaine 0.5 percent / — is that / what's drawn / up / ?` | `Bupivacaine 0.5 percent / — is that / what's drawn up / ?` |
| 6.1 | `Take a slow, easy breath / for me / — how does that / feel / ?` | `Take / a slow, easy breath / for me / — how does that feel / ?` |
| 8.1 | `You shouldn't feel anything sharp / — thank you / for telling / me / .` | `You shouldn't feel / anything sharp / — thank you / for telling me / .` |
| 9.1 | `Which leg / , and how far / down did it / go / ?` | `Which leg / , and / how far down / did it go / ?` |
| 10.1 | `Let me check / your bladder / with a quick / scan / .` | `Let me check / your bladder / with / a quick scan / .` |
| 13.1 | `Take a nice deep breath / for me / now / and then / .` | `Take / a nice deep breath / for me / now and then / .` |
| 14.0 | `Let's confirm together / — which side / are we / blocking / ?` | `Let's confirm together / — which side / are we blocking / ?` |
| 15.1 | `Let's support her airway / and get ready / to bag / her / .` | `Let's support / her airway / and get ready / to bag her / .` |
| 17.1(K13 유지 시) | `Let's give atropine / now and / get the crash / cart / .` | `Let's give atropine / now / and get / the crash cart / .` |

---

## 10. B에게 넘길 것(참고)

- **문장이 바뀌어 v46 필드(tag·icon·why·decoy·distractorsKo 둘·blank)를 새로 쓸 곳:** 비KP 11문장 1.4·2.4·3.3·7.4·8.4·9.4·10.3·17.4·19.3·20.3·20.4(S1~S11). KP를 바꾸면 K1~K18의 18문장(0.0·1.0·1.2·2.2·3.0·4.1·7.1·12.2·14.1·14.2·15.2·16.2·17.1·17.2·19.1·19.2·20.1·20.2).
- **chunks만 바뀌는 곳:** 0.3·0.4·0.5·4.4·5.3·5.4·12.3(S13). KP는 §9-3(오너가 받을 때). decoy가 새 청크와 같아지지 않는지만 본다.
- **문장 ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳:** 11.3(S12), 0.2(KO1)·8.2(KO2)·11.1(KO3)·16.0(KO4)·1.1(KO7), K13·K17을 유지하면 17.1(KO5)·20.1(KO6).
- **단어 example 옮기기:** 문장이 바뀌면 그 문장을 example로 쓰던 단어 카드(round·back·shrimp·clean·cold·antiseptic·prep·area·level·look·right·surgery·check·block·even·beep·monitor·track·number·mean·work·pain·give·fluid·ephedrine·ready·hydrated·surgical·site·mark·verify·push·pressor·call·prepare·possible·seizure·crash·cart·pacing·respond·suction·oxygen·benzodiazepine·comfort·safety·switch·general·fully·asleep)의 example·exKo를 옮긴다. 후보 문장은 `_reviewA_or-regional-spinal_alt.txt` §3에 K를 받을 때·받지 않을 때 둘 다 적었다.
- **why에 넣을 것(유지하는 KP):** 16.1 `약과 투여 판단은 마취과를 따르고…` → `주입을 멈추자는 말과 지질 유제를 가져오는 일은 누구나 할 수 있고, 쓸지는 마취과가 정해요.`(N9·N12와 맞춤) · 16.4 `Let's stop and prepare the lipid emulsion now.`도 같은 결로 · 11.1 `…상황을 보고 써요`는 새 tagline 11이면 `걱정의 근거를 대는 말이에요`로(약) · 15.4 `push fluids`는 K11을 받으면 이 상황에서 수액을 정하는 말로 남는 유일한 문장이라 why에 `수액 속도는 마취과 지시를 따라요`를 넣는다(약).
- **order 줄:** §5-1 O1~O11과 그 ko. K와 상관없이 고칠 줄은 O4(3 줄 2)·O7(16 줄 3)·O9(19 줄 2·3)·O10(20 줄 2·3)·O11(9 줄 3, 약). 나머지는 K·S를 받을 때만.
- **seed:** §9-1의 tagline 12개·speakingStyle 5·goals 4·17·20은 정본 `nurse/topics/or.yaml`의 일이라 오너 결정 뒤 정본 반영 단계에서 고친다. 제안 tagline은 이미 같은 상황 보기와 겹치지 않음을 확인했다(`_tagwrong.txt`, 최대 0.47).
- **blank:** 오답 하나가 정답과 길이가 크게 다른 12문장(§8 목록: 0.3·1.0·3.0·6.4·9.0·9.2·11.0·11.3·12.4·15.2·17.3·20.3 가운데 K·S로 바뀌지 않는 것). 정답이 길이로 드러나는지 함께 봐 달라. 바뀌는 문장의 blank는 새로 쓴다.
- **둘 다 사실문인 distractorsKo(저작 B 메모):** 듣고 뜻 고르기에서는 en과 뜻이 다르면 된다. 유지(§6).
- **되풀이 확인:** K11·K12·K16이 모두 `I'm calling for help —`로 시작하고, order 15 줄 2 `I'm calling for help right now.`, swap 15·19 정답도 `I'm calling for help…`다. 상황이 달라(15·16·19) 위기의 같은 행동을 같은 말로 배우는 셈이라 둘 만하지만, 오너가 셋을 모두 받으면 K16을 `Help is on the way — want me to draw up a benzodiazepine?`(words에서 call 빠짐)로 바꿔 두는 것을 고려한다(약). `check_theme_repetition`(W18~W21)은 문장 decoy·blank 오답·distractorsKo 낱말만 보므로 B가 새 필드를 쓴 뒤 돌려 확인한다.
- **slider 정답 칸 섞기와 swap·context 칸 섞기(§4-1 끝):** options·scenes 순서만 바꾸고 answer·notes는 문자열 그대로라 B가 옮기면서 ok 자리만 확인하면 된다.

---

## 11. 종합

척추·말초신경 블록 주변의 간호 흐름(체위 보조, 감각을 미리 알리기, 활력 감시, 레벨 상승·서맥·전척수마취·LAST·경련에서 알리고 도움을 부르기, 요저류 스캔, 척추혈종 신경 악화의 긴급 보고, 항응고제 간격 확인)은 원문(ASRA·Horlocker 2018·Uppal 2023·JC Universal Protocol·SALG)과 크게 맞게 가르친다. 단어·문장 기계 검사는 모두 통과했고, blank·decoy도 깨끗하다. 문제는 네 갈래다.
- **같은 상황의 KP 11문장을 오답으로 가르치는 카드 16장**(§2 4). KP를 바꾸거나 카드를 고쳐야 한다. 특히 swap 16·slider 16은 LAST에서 "주입을 멈추자"는 말을 틀렸다고 가르친다(N9·N12, [안전]).
- **잘못된 안심·환자 곁을 떠나기:** 3.3·order 3 줄 2(확인 전에 "모니터일 뿐"), 10.3(충만감은 정상, [사실] F3), 9.4(바늘이 들어간 환자 곁을 떠남).
- **context 21장의 라벨이 답을 말하고, 남자 환자를 she로 부른 곳이 9곳.**
- **seed:** 동료 7상황 모두 마취과 의사가 학습자의 첫 보고를 먼저 하고, 17·19는 약·장비까지 지시한다. 환자 4상황은 이미 말한 증상을 학습자가 다시 묻는다. 14는 환자가 먼저 부위를 말해 Universal Protocol의 "직접 말하게 하기"를 막는다.

★ 항목과 [안전]·[사실]·[범위] 항목을 고치고, §9의 사용자 결정(K1~K18·seed)을 반영한 뒤 다시 검사를 통과하면 내보내도 된다.

**개수:** 고칠 것 **68건** = 단어 16(W1~W16) · 뉘앙스 27(slider·swap N1~N16, context N20~N26, swap ko N30~N33) · 비KP 문장 13(S1~S13, S13은 7문장 chunks) · order 줄 5(O4·O7·O9·O10·O11, K와 상관없는 것) · KP ko 7(KO1~KO7, KO5·KO6은 K13·K17을 유지할 때만).
- **★ 14건:** N4 · N6 · N9 · N10 · N12 · N20 · N21 · S2 · S3 · S4 · S5 · S6 · S9 · O10.
- **안전·사실 6건:** [안전] 6(S2 확인 전 안심 · S5 바늘이 들어간 환자 곁을 떠남 · S6 충만감을 정상이라 함 · O4 order 3 확인 전 안심 · N9·N12 LAST에서 주입 중단을 오답으로 가르침), 그중 [사실] 1(S6, F3 원문). 이와 별도로 [범위] 5(S1 · S3 · S4 · S9 · O10), [약속] 1(S10). **KP의 ★[사실] 3건(K8 12.2 · K9 14.1 · K10 14.2)은 en을 고치지 않는 원칙에 따라 사용자 결정(§9-2)에 두었고 이 개수 밖이다.**
- **(중) 26건:** W1 · W2 · W6 · W7 · W8 · W9 · W10 · W12 · W14 · N1 · N2 · N5 · N8 · N11 · N13 · N22 · N23 · S1 · S7 · S8 · S10 · O4 · O7 · O9 · KO1 · KO2.
- **(약) 26건:** W3 · W4 · W5 · W11 · W13 · W15 · W16 · N3 · N7 · N15 · N24 · N25 · N26 · N30 · N31 · N32 · N33 · S11 · S12 · S13 · O11 · KO3 · KO4 · KO5 · KO6 · KO7.
- **연쇄 2건:** N14(K7·S3을 받을 때) · N16(S11을 받을 때).
- K·S에 딸린 order 줄 6개(O1·O2·O3·O5·O6·O8)는 개수에 넣지 않았다.

**이와 별도로 사용자 결정:**
- **KP 63문장:** 바꾸기 18건 — ★ 8(K4 2.2 레벨 판정 · K8 12.2 [사실] 예방 근거 없음 · K9 14.1 [사실] 답을 넣어 묻기 · K10 14.2 [사실·범위] 간호사가 표시 · K11 15.2 승압제 지시 · K13 17.1 아트로핀 결정 · K16 19.2 지시 없이 항경련제 · K17 20.1 전환 통보), (중) 9(K1 0.0 · K2 1.0 · K5 3.0 · K6 4.1 · K7 7.1 · K12 16.2 · K14 17.2 · K15 19.1 · K18 20.2), (약) 1(K3 1.2). 유지 45문장(16.1은 유지하되 N9·N12 필수). 「유지할 때 고칠 것」은 §9-2 표.
- **seed 21상황:** tagline 12상황 고치기(동료 (다) 5·7·11·15·16·17·19 → 선택 B, 7·15·16·17·19는 B+C · 환자 다시 묻기 2·6·9·18 · 환자가 먼저 말함 14), 9상황 유지(0·1·3·4·8·10·12·13·20). 선택 A(상대 직군 바꾸기)는 권하지 않는다. speakingStyle 5(약), goals 4[1]·17[1]·20[0]·20[1], brief 1·20(K2·K3·K17을 받을 때)과 title·brief 12의 '예방'(K8을 받을 때).
- **KP chunks 구 경계 보고 11건**(§9-3, 그중 0.0·1.2·17.1은 K1·K3·K13을 유지할 때만). 비KP chunks 7문장은 고칠 것(S13)에 넣었다.
