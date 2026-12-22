# or-induction-airway — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-induction-airway.yaml`(A·B 합본). 단어 172(base 186에서 14개 삭제), 상황 21(문장 126, keyPhrase 63), 뉘앙스 63(slider 21 · context 21 · swap 21 · pair 0 · reel 0). 상대는 환자 상황 0·1, CRNA 11·12, 나머지 17상황은 마취과 의사다.

검사기는 이미 통과했다(keyPhrase 63/63, 변경 목록 40건). 검사기 함수(`check_word_v45`·`check_sentence_v46`·`check_nuance`·`check_order`)를 직접 불러도 지적은 0건이다(`_reviewA_or-induction-airway_vcheck.py`). 그래서 아래에는 기계가 보지 못하는 것만 적었다.

대상 파일·정본·`in-or-induction-airway.json`은 수정하지 않았다. 확인용 스크립트는 모두 `_reviewA_or-induction-airway_*.py`로 만들었다. 출력은 같은 이름의 `.txt`에 있다.
- 덤프 `_dump`, 뉘앙스 보기 `_nu`, 기계 확인 `_checks`, 검사기 직접 호출 `_vcheck`, 단어 추가 확인 `_wextra`
- chunks 대안 검증 `_chunks`, 대안 문장 검증 `_alt`, 단어 카드 대안 검증 `_walt`, 품사 표 `_pos`
- 제안 tagline과 같은 상황 오답 대조 `_tagwrong`
- 뉘앙스 대안 모의 반영 뒤 `check_nuance` 재검사 `_numock`
- 이 파일의 인용(백틱 영어·「」 한국어)이 대상·seed·notes에 그대로 있는지 확인 `_quotes`(없는 것은 제안 값과 풀어 쓴 말뿐임을 눈으로 확인)

표시:
- **[안전]** 학습자가 그대로 따라 하면 실무에서 문제가 되는 것.
- **[범위]** 간호사 업무 범위 밖. 이 주제에서는 다음이 마취과(의사·CRNA) 몫이다. 약을 고르고 뽑고 투여하는 일, 기도 계획(마스크 환기를 할지, 기도기·LMA·비디오 후두경 가운데 무엇을 쓸지, 재시도, 외과적 기도로 갈지), 튜브 깊이, 산소·환기 설정, 원인 진단, 위기 지휘. 간호사는 알리고, 묻고, 준비해 건네고, 요청받은 손일(윤상연골 압박·양손 마스크 밀착·흡인·자세 잡기)을 한다. 위기에서 누구나 하는 말(알리기·멈추기·도움 요청)은 상대가 의사여도 둔다(오너 기준).
- **[사실]** 지침·원문과 다른 것.
- **★** 꼭 바꿀 것. **(중)** 바꾸기를 권함. **(약)** 바꾸면 좋지만 두어도 학습이 틀어지지 않는 것.

문장의 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓴다**. 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`와 order 줄도 함께 맞춘다.

---

## 0. 판정 기준과 원문 대조(조회일 2026-12-14)

조회는 이 검토가 띄운 조사 서브에이전트 둘이 했다. 아래 "원문 확인"은 그 에이전트가 출처 본문(PDF·전문 XML·라벨)을 직접 읽었다는 뜻이다. 메인 검토자는 본문을 다시 열지 않았다.

| 번호 | 물음 | 원문 내용(요약) | 출처 | 확인 수준 |
|---|---|---|---|---|
| F1 | 윤상연골 압박의 근거(6·7) | **IRIS 시험**(Birenbaum, JAMA Surg 2019;154:9–17, 3472명 이중맹검 비열등성 RCT). 흡인은 Sellick군 0.6%, sham군 0.5%였다(RR 0.90, 95% CI 0.33–2.38). 그러나 신뢰구간 상한이 비열등성 한계를 넘어 **sham의 비열등성 입증에 실패**했다. Sellick군에서 Cormack-Lehane 3–4등급(10% 대 5%)과 30초 넘는 삽관(47% 대 40%)이 더 많았다. 압박은 훈련받은 사람만 30 N으로 했다. → 효과가 있다는 것도, 빼도 안전하다는 것도 입증되지 않았다. | https://wikianesthesia.s3.amazonaws.com/Jamasurgery_Birenbaum_2018_oi_180060.pdf (학술지 페이지 https://jamanetwork.com/journals/jamasurgery/article-abstract/2708019) | 원문 확인(온라인 선공개판 사본) |
| F2 | 윤상연골 압박 방법(6·7) | **DAS 2015**(Frerk, BJA 2015;115:827–48). 깨어 있을 때 10 N, 의식을 잃으면서 30 N으로 누른다. 영국 RSI의 표준 구성요소다. 처음 후두경 시도가 어려우면 압박을 푼다. 이때 후두경을 넣고 보면서 흡인을 준비한 상태로 풀고, 역류하면 바로 다시 누른다. SAD를 넣을 때는 뗀다. 「훈련된 보조자가 누른다」는 문구는 본문에 없다(IRIS 방법과 WFSA 검색 요약에만 있다). **DAS 2015는 DAS 2025(Ahmad, BJA 2026;136:283–307)로 대체됐다.** 2025판 본문은 열지 못했다. | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4650961/fullTextXML · DAS 2025 doi:10.1016/j.bja.2025.10.006 | 2015판 원문 확인 / 2025판 확인 못 함 |
| F3 | RSI 중 마스크 환기(7.3) | DAS 2015는 「윤상연골 압박을 한 뒤 삽관 전에 부드럽게 마스크 환기를 하면 탈포화까지 시간이 늘어난다」고 쓴다. 호흡 예비력이 나쁜 환자, 패혈증, 대사 요구가 높은 환자에게 특히 쓸모 있다고 한다. **PreVent**(Casey, NEJM 2019;380:811–21, ICU 401명)에서 백-마스크 환기군은 중증 저산소가 적었다(10.9% 대 22.8%, RR 0.48). 흡인은 2.5% 대 4.0%로 차이가 없었지만 검정력이 부족했고, 구토 중이거나 흡인 고위험인 환자는 제외됐다. → **「위가 차 있으면 마스크를 건너뛴다」는 보편 규칙이 아니다.** 할지 말지는 기도 담당자가 정한다. | F2 URL · https://pubmed.ncbi.nlm.nih.gov/30779528/ (전문 PMC6423976) | 원문 확인 |
| F4 | 도움 요청 시점·침습적 기도(15·19·20) | **ASA 2022**(Apfelbaum, Anesthesiology 2022;136:31–81). 예상하지 못한 어려운 기도 권고의 **첫 항목이 「call for help」**이다. 시도 횟수를 제한하고, 매 시도 뒤 가능하면 마스크 환기를 제공하고 확인한다. 성인 알고리즘 그림에서 삽관 실패는 「LIMIT ATTEMPTS / Consider calling for help」로, SGA까지 실패하면 응급 경로의 「CALL FOR HELP」로 이어진다. 침습적 기도는 「performed by an individual trained in invasive airway techniques, whenever possible」이라고만 쓰고 진료과는 정하지 않는다. | https://chop.edu/sites/default/files/asa-practice-guidelines-for-management-of-the-difficult-airway.pdf · https://pubmed.ncbi.nlm.nih.gov/34762729/ | 원문 확인(선공개판) |
| F5 | DAS 2015 도움 요청·CICO(15·19·20) | 「If difficulty is encountered, help should be summoned early, regardless of the level of experience of the anaesthetist.」 삽관은 최대 3회이고, 4회째는 더 숙련된 동료만 한다. Plan B는 2세대 SAD다. CICO를 선언하면 Plan D(메스 윤상갑상막절개)로 간다. 훈련된 외과의가 곧바로 오지 못할 수 있으므로 **모든 마취과 의사가 윤상갑상막절개를 할 수 있어야** 한다. 예측된 어려운 기도에서는 숙련 외과의가 대기했다가 시행할 수 있다. | F2 URL | 원문 확인 |
| F6 | 튜브 깊이·커프 압력(12) | StatPearls 「Endotracheal Tube」: 깊이는 **앞니 기준** 남성 23 cm, 여성 21 cm이고, 삽관 뒤 치아나 입술 기준 깊이를 기록한다. 커프 압력은 「20 cm H2O or less」라고 쓴다. 반면 Sengupta 2004(BMC Anesthesiol)는 20–30 cm H2O를 범위로 든다. 출처끼리 다르다. **깊이를 누가 정하는지 명시한 출처는 찾지 못했다**(관행상 기도 담당자). | https://web.archive.org/web/2025id_/https://www.ncbi.nlm.nih.gov/books/NBK539747/ · PMC535565 | 원문 확인 / 결정 주체는 확인 못 함 |
| F7 | 미국 수술실에서 마취 약을 누가 뽑는가(4.0·10.1·18.1·18.4) | **ASA Statement on Administration of Medications**(2025-10-15 개정)는 투여에 「aseptically drawing up fluid medications into syringes」를 넣는다. 투여는 법이 허용하는 범위에서 간호사 등에게 위임할 수 있다고 본다. **AHRQ PSNet**(2021)에 따르면 수술실에서는 마취과 의사 한 사람이 처방·조제·희석·투여·기록을 모두 맡는다. **ISMP 2022** 4.5조는 현장에서 준비한 주사기에 준비자 이름·이니셜을 라벨로 붙이게 한다. 준비자로 간호사도 들지만 금지 조항은 없다. → 통상 마취 제공자가 준비하고, 그 밖의 경우는 주법과 기관 정책에 따른다. 순회간호사의 준비를 금지하는 전국 규정은 확인하지 못했다. | https://www.asahq.org/standards-and-practice-parameters/statement-on-administration-of-medications · https://psnet.ahrq.gov/web-mm/dilute-or-not-dilute-drug-errors-and-consequences-operating-room · https://www.ismp.org/system/files/resources/2022-08/ISMP198-Periop-Guidelines-FINAL.pdf | 원문 확인 / 금지 규정은 확인 못 함 |
| F8 | 후두경련(18) | Gavel & Walker(CEACCP 2014;14:47–51)와 OpenAnesthesia(2023)는 같은 순서를 쓴다. 자극을 멈추고, jaw thrust를 하고, 꼭 맞는 마스크로 100% 산소 CPAP를 준다(과격한 양압 환기는 위를 부풀린다). 그래도 안 풀리면 propofol이나 석시닐콜린을 쓴다(IV 0.1–2 mg/kg, IM 4 mg/kg). 경련이 풀린 뒤에도 100% 산소로 환기를 도와야 하고, 삽관이 필요할 수 있다. **DailyMed 석시닐콜린 라벨**: 소아 사용은 후두경련 같은 응급 기도 확보로 한정한다. 서맥은 소아에서 더 흔하고 심정지로 갈 수 있다. **SpO2 회복을 보장한다는 출처는 없다.** 간호사·보조자에게 역할을 정해 준 1차 출처도 없다. | https://static1.squarespace.com/static/54b32dede4b0d2480d420a7a/t/550633f6e4b023db6729e76a/1426469878154/bjaceaccp.mkt031.full.pdf · https://www.openanesthesia.org/keywords/laryngospasm/ · https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1d4302db-a0d5-d0e8-e063-6294a90a22f8 | 원문 확인 / 역할은 확인 못 함 |
| F9 | 수술 중 아나필락시스(17) | **NAP6**(Harper, BJA 2018;121:159–71): 원인 약물은 항생제 47%, 근이완제 33%, chlorhexidine 9%, Patent Blue 4.5%다. **AAGBI Safety Drill**(2009)의 즉시 처치: 「remove all potential causative agents」, 도움 요청, 100% 산소, 성인 아드레날린 50 µg IV. **RCUK 수술 중 아나필락시스 알고리즘**(2024): 의심 원인을 중단·제거한다. **Stanford Emergency Manual**(미국): epinephrine 10–100 mcg IV. 누가 멈추고 누가 에피네프린을 주는지 정한 문서는 없다. ANZCA 2022(or-latex-allergy A 검토 F7)는 팀장을 선임 마취과 의사로 두고, 에피네프린 투여자는 보통 마취과 쪽이라고 쓴다. | https://eprints.whiterose.ac.uk/132989/8/NAP6_no_4_epidemiology_and_clin_features.pdf · https://rightdecisions.scot.nhs.uk/media/1498/management-of-a-patient-with-suspected-anaphylaxis-during-anaesthesia.pdf · https://www.resus.org.uk/sites/default/files/2024-01/2526%20AAP%20RCUK%20periop%20anaphylaxis-8C.pdf · https://web.stanford.edu/dept/anesthesia/em/epic-manual.pdf | 원문 확인(NAP6는 accepted manuscript) / 역할 배정은 확인 못 함 |
| F10 | 소아 유도 때 보호자 동석(13.4) | UPMC 피츠버그 아동병원: **최종 결정은 아이의 마취과 의사**가 한다. 응급 수술, 1세 미만, 임신한 부모는 동석이 안 될 수 있다. OpenAnesthesia(2023): 전국 표준이 없어 기관마다 다르다. Cochrane(2015): 보호자 동석은 아이의 불안을 줄이지 못했다. | https://www.chp.edu/our-services/anesthesiology/patient-procedures/parental-presence · https://www.openanesthesia.org/parental_presence_induction/ | 원문 확인(Cochrane은 2차 자료) |
| F11 | 묶음 9 결정(18.1·18.0) | 18.1은 **오너 결정으로 유지**한다. chunks는 `["Succinylcholine", "is drawn up", "and ready", "."]`로 맞춘다. 18.0은 「상대가 양압 환기를 직접 요청하는 장면이라 special-age 16.0과 조건이 다르다 — 요청 여부로 따로 판정」한다. | `README.md` 줄 207 | 저장소 기록 |
| F12 | 같은 부서 정본과의 충돌 | **or-difficult-airway** 정본은 계획을 묻는 꼴(`Should we switch to the failed airway algorithm now?`, `Oxygenation comes before intubation — can we bag him?`)과 받아서 복창하는 꼴(`Understood — we're moving to emergency front-of-neck access now.`)을 쓴다. 아래 권고(질문 꼴·복창 꼴)와 같은 방향이다. **or-malignant-hyperthermia** 정본에는 `TIVA is drawn up and ready.`와 `Stop all triggering agents immediately.`가 이미 있다. 같은 꼴의 drawn up 보고, 그리고 위기에서 원인 약을 멈추는 말이다. 이번 판정과 충돌하는 정본은 없다. | `server/content/nurse/topics/or.yaml`(읽기만) | 저장소 기록 |

**DAS 2015는 DAS 2025로 대체됐다.**
- 출처: Ahmad I 외, Br J Anaesth 2026;136(1):283–307, 온라인 2025-11-07, doi:10.1016/j.bja.2025.10.006, PMID 41203471. 조회일 2026-12-14.
- 확인 수준은 **초록만**이다. 초록에서 Plan A–D 선형 알고리즘 유지, RSI 권고 포함, 권고 65개를 확인했다. 본문은 출판사 사이트가 자동 조회를 막아 열지 못했다.
- 그래서 2025판에서 윤상연골 압박, RSI 중 마스크 환기, 도움 요청 시점, 외과적 기도를 누가 하는지의 입장은 확인하지 못했다. 위 F2·F3·F5는 2015 원문(CC BY-NC 4.0)으로 판정했다.
- DAS에 기대는 판정은 S1(7.3)·K16(9.1)·seed 20이다. 사람이 2025 본문과 한 번 대조해야 한다.
- K8(19.2)은 ASA 2022(F4)만으로도 판정이 선다.

**판정 기준(이 주제):**
- **약을 뽑는 말(4.0·10.1·18.1).** 미국 수술실에서는 마취 제공자가 자기 약을 뽑는 것이 통상이다. 다만 순회간호사의 준비를 금지하는 규정은 없고, 주법과 기관 정책이 정한다(F7). 그래서 **상대가 바로 그 약을 요청했는가**로 판정한다(묶음 9 기준, F11). 요청이 있으면 수동 보고(`… is drawn up and ready`)는 둔다. 요청이 없으면 seed에서 요청을 만들거나 문장을 바꾼다. 투여하는 말(`… will be in`, `… is going in`)은 요청과 상관없이 [범위]다.
- **윤상연골 압박(6·7).** 근거에 논란이 있다(F1). 그래도 영국 지침의 표준 구성요소이고(F2) 미국 수술실에서도 지시를 받아 한다. 6·7의 keyPhrase는 모두 신호에 맞춰 누르고 놓는 말이라 그대로 둔다. why·swap 6 why는 효과를 단정하지 않는다(「효과에 논란이 있지만 지금도 쓰이는 처치」).
- **마스크 환기를 건너뛸지(7.3).** 보편 규칙이 아니고 기도 담당자의 결정이다(F2·F3).
- **도움 요청(15·17·19·20).** ASA·DAS 모두 「일찍」 부르라고 한다(F4·F5). 조건을 붙여 미루는 말은 [사실]이다.
- **외과적 기도(20).** 마취과 의사나 훈련된 사람이 한다(F4·F5). 간호사는 키트를 열고 사람을 부른다. 「지금부터 외과적 기도」 선언은 마취과 몫이다.
- **튜브 깊이(12).** 상대 CRNA가 tagline에서 `twenty-two`를 정했으니 12.0(그 수치로 고정)은 요청을 따르는 말이다. 12.3은 간호사가 그 깊이가 맞다고 판단하는 말이라 [범위]다. 성인 깊이 기준이 앞니 21–23 cm라서(F6) 입술 기준 22는 있을 수 있는 수치다.
- **후두경련(18).** 100% 산소·CPAP·jaw thrust가 첫 단계다(F8). 18.0은 tagline이 양압을 요청한 장면이다(F11). 18.2(산소 100%)는 tagline이 요청하지 않았다. 18.5처럼 결과를 예측하는 말은 근거가 없다(F8).
- **아나필락시스(17).** 의심 약을 멈추는 것은 지침의 첫 단계이고 tagline이 요청했다(F9). 17.0은 위기에서 누구나 하는 「멈추기」다. 에피네프린 IV 볼루스(용량을 맞춰 나눠 줌)는 마취과 몫으로 본다(F9의 ANZCA, 미국 문서의 역할 배정은 확인 못 함).
- **보호자 동석(13.4).** 마취과 의사와 기관 정책이 정한다(F10).

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 3 | 소리·철자가 닮은 말로 골랐다. **정답과 뜻이 가까운 오답이 둘**이다. possible의 `plausible`, (약) drift off의 `drift away`. **품사가 다른 오답이 60단어에 걸쳐 있다**(§7 둘째 표). 불쾌한 오답도 셋이다. help `hemp`(대마)는 이전 리뷰가 바꾼 말이고, bag `bang`은 성적 속어로 쓰이며, (약) steady `steamy`는 성적 함의가 있다. (약) depth `death`도 있다 |
| 2 distractorsKo·다른 뜻 | 4 | 길이 위반은 없다. 정답과 가까운 뜻이 하나다(reoxygenate `재환기하다`). **단어 은행 안에서 ko가 같은 쌍이 하나**(drawup `(약물을) 준비하다` · prep `준비하다`)이고, 거의 같은 쌍도 하나다(stay `곁에 있다` · beside `곁에`). 품사가 어긋난 ko가 둘이다. rise `오르다`는 문장에서 명사(`Chest rise`)이고, wide open `전속력으로`는 수액에 맞지 않는다 |
| 3 cue | 3 | 정답 영어가 노출된 cue는 없다. **ko를 거의 그대로 되풀이한 cue가 16개**다(스크립트: start·lift·second·confirm, 눈으로: release·press·open·call·alert·turn·word·asleep·blow·crash·recheck·drift). 약한 되풀이는 14개다(§3 W14) |
| 4 chips·decoyChips | 4 | 다른 경로로 정답을 만드는 조합은 없다. 불쾌한 조각이 하나다(w-check decoy `chick`, 여성을 낮잡는 속어. 검사기 `OFFENSIVE_CHIPS`에는 없다). (약) w-depth decoy `death` |
| 5 뉘앙스 사실 | 3 | **swap 17의 notes·why가 의심 약을 멈추는 일을 월권으로 가르친다.** 이는 지침의 첫 단계(F9), KP 17.0, tagline 17 `stop the agent`와 반대다. **slider 16 오답 [1]·why와 swap 16 정답·why는** 환자를 옆으로 돌리는 일을 간호사가 먼저 정하면 안 되는 일로 가르친다. 그런데 tagline 16은 마취과 의사가 바로 그것을 요청하고, KP 16.1·16.4도 돌리는 말이다. swap 19 정답(지금 부른다)은 KP 19.2(조건부 호출)와 부딪힌다. context 4 어색한 장면 `…ideal body weight`는 부분적으로만 맞다(석시닐콜린은 실제 체중) |
| 6 뉘앙스 설계 | 3 | **swap 1 정답에 카드 words가 하나도 없다.** **slider 12는 약→강 순서가 아니다**([1]이 가장 강한 보장이다). (약) context 8·18·20의 어색한 장면은 위기에 낱말의 사전 정의를 늘어놓는 말이라, 실제로 나올 일이 없어 너무 쉽게 골라진다. 위치 분포(7/7/7 셋 다), context word 21/21, swap before 21/21은 좋다 |
| 7 결정 11 | 4 | 변경 40건(삭제 14·단어 6·문장 태그 20)은 모두 타당하다(§5-3). 놓친 것은 다음과 같다. drawup·prep의 같은 ko, stay·beside의 거의 같은 ko, rise ko의 품사, wide open ko, (약) help ko `돕다`(태그된 5문장 가운데 4문장이 명사 `help`) |

**문장·seed 요약.**
- 비KP 문장 가운데 [범위]·[사실]인 것은 11문장이다(§5-1 S1~S11). 투여 2문장(17.5·18.4)과 결과 예측 1문장(18.5)은 ★다. 그 밖에 자기모순 1문장(S12 19.4, 중)과 (약) 5문장(S13~S17)이 있다.
- keyPhrase 63개 가운데 결정이 필요한 것은 18개다. 바꾸기를 권하는 것이 5개(5.2·8.2·9.2·15.1·19.2), 유지를 권하는 것이 13개다(§9-2).
- **seed는 21상황 가운데 6상황을 고친다**(§9-1). **「§9-1-2에서 바뀜」**
  - 0·1: tagline이 간호사가 환자에게 하는 말이다((나)).
  - 2: tagline 뒷부분이 학습자의 질문 2.1을 상대가 거꾸로 하는 말이다((나)).
  - 10: KP 10.1 페닐레프린·10.2 매분 측정이 요청되지 않았다. 비KP 10.4는 tagline의 일부(상대의 말)다.
  - 18: KP 18.2(산소 100%)가 요청되지 않았다.
  - 20: (약) tagline의 `surgeon scrubbed in`이 위기 시간과 맞지 않는다.
- (가)·(다)는 없다. **「§9-1-2에서 바뀜」**

---

## 2. 사실 오류·심각한 문제

1. **★ [범위][안전] 간호사가 석시닐콜린을 넣는다.** 비KP 18.4 `Give me a second and the succinylcholine will be in.`과 order 18 줄 4가 그렇고, why도 「곧 들어간다고 알려요」다. 같은 상황 swap 18의 정답(`I'll keep the seal tight while you give the succinylcholine.`)과 why(「직접 약을 주겠다고 하면 월권」)와 정면으로 부딪힌다. 이어지는 18.5 `Sats should come back up once this hits.`는 결과를 예측하는 말이다. 근거가 없고, 소아에서는 서맥 위험도 있다(F8) → S10·S11.
2. **★ [범위] 간호사가 에피네프린을 넣는다.** 비KP 17.5 `Epinephrine is going in now.`, order 17 줄 4, order 17 why 「에피네프린을 넣어요」가 그렇다. IV 볼루스는 용량을 맞춰 나눠 주는 일이라 마취과 몫이다(F9) → S8.
3. **★ [사실] swap 17이 의심 약 중단을 월권으로 가르친다.** 오답 notes와 why가 그렇게 쓴다. 그런데 지침은 의심 약 중단을 첫 단계로 둔다(F9 원문 `remove all potential causative agents`). tagline 17도 `stop the agent`를 요청하고, KP 17.0 `Stopping the suspected agent immediately.`가 바로 그 말이다. 학습자는 KP와 뉘앙스 카드에서 반대로 배운다 → N3.
4. **★ 상황 16의 뉘앙스 두 장이 tagline·KP와 반대다.** tagline 16은 `turn him to the side, deep suction now`이고 KP 16.1·16.4도 옆으로 돌리는 말이다. 그런데 slider 16 오답 [1] `I'll turn him onto his side myself`의 why는 체위 변경을 스스로 맡으면 판단을 넘는다고 가르친다. swap 16 정답 `tell me when you want him turned`도 이미 요청받은 일을 다시 묻게 한다 → N1·N4.
5. **(중) [사실] KP 19.2 `Calling for help if he doesn't come up quickly.`** 산소포화도가 급히 떨어지는 장면에서 도움 요청을 조건부로 미룬다. ASA 2022의 첫 항목과 DAS 2015의 「early」에 어긋난다(F4·F5). 같은 상황 swap 19 정답(지금 부른다)과도 부딪힌다 → K8.
6. **(중) [사실][범위] 비KP 7.3 `He's not empty, so we skip the mask and go straight to the tube.`** 마스크 환기를 건너뛰는 것을 규칙처럼 말한다. 이는 기도 담당자의 결정이고, DAS 2015는 RSI 중 부드러운 마스크 환기를 지지한다(F2·F3) → S1.
7. **(중) [범위] 마취과의 판단·선언을 간호사가 하는 비KP 문장.**
   - 12.3: 튜브 깊이가 맞다고 판단한다. order 12 줄 1과 order why에도 나온다.
   - 13.4: 보호자 동석을 허락한다(F10). order 13 줄 1에도 나온다.
   - 15.4·20.4: 기도 계획을 선언한다.
   - 17.4: 진단을 말한다. order 17 줄 1에도 나온다.
   - 16.5: 기도를 고정하자고 정한다. order 16 줄 4에도 나온다.
   - 10.4: 상대(마취과 의사)의 말이다. tagline 10의 일부이고 order 10 줄 4에도 나온다.
   - → S2~S7·S9.
8. **(중) [범위] keyPhrase가 마취과의 처치 방향을 정한다.**
   - 5.2(튜브 고정 깊이), 8.2(구강 기도기), 9.2(재시도 전 환기), 15.1(LMA 구조)은 질문 꼴이나 준비 보고 꼴로 바꾸기를 권한다. 정본 or-difficult-airway와 같은 방향이다(F12) → K4~K7.
   - 10.1(페닐레프린)과 18.2(산소 100%)는 요청이 없다. seed에서 요청을 만들면 keyPhrase를 둘 수 있다 → K2·K9.
9. **학습자에게 보이는 문장 why 15곳에 저작 메모 「notes에 적음」이 새어 들어갔다.** 7.3·10.1·10.4·12.3·13.4·15.1·15.4·17.0·17.5·18.1·18.2·18.4·18.5·19.2·20.4다. 앱 화면에 「…마취과의 몫이라 notes에 적음.」이 그대로 나온다. 17.0 why 「약 중단은 마취과 판단」은 사실로도 틀렸다(F9) → §10.
10. **불쾌한 조각·오답:** w-check decoy `chick`, w-help dEn `hemp`, w-bag dEn `bang`, (약) w-steady dEn `steamy` → W1~W4.
11. **같은 ko:** w-drawup `(약물을) 준비하다` · w-prep `준비하다`, (중) w-stay `곁에 있다` · w-beside `곁에` → W5·W6.
12. **seed:**
    - tagline 0·1은 간호사가 환자에게 하는 말이다.
    - tagline 2 뒷부분 `what size ET tube do you want for him?`은 마취과 의사가 간호사에게 튜브 크기를 고르라고 묻는 꼴이다. 2.1과 방향이 뒤집혔고, speakingStyle 「필요 물품을 지정한다」와도 맞지 않는다.
    - tagline 10 뒷부분은 비KP 10.4와 같은 말(상대의 목소리)이고, KP 10.1·10.2는 요청되지 않았다.
    - → §9-1.
13. **swap 1 정답 `We're right here watching you the whole time.`에 카드 words(w-stay)가 없다.** 검사기는 통과했지만 카드가 연습시키는 단어가 정답에 없다 → N2.

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

대안은 모두 `check_word_v45`를 다시 돌렸고(지적 0), `OFFENSIVE_CHIPS`와 이전 리뷰의 확장 불쾌 목록에 대 보았고(걸림 0), 단어 은행의 다른 ko와 같지 않음을 확인했다(`_reviewA_or-induction-airway_walt.py`).

| 번호 | 단어 | 지금 | 문제 | 고칠 값 |
|---|---|---|---|---|
| W1 | ★ w-check | decoyChips `chick` · dEn `chuck`·`cheek` | `chick`은 여성을 낮잡는 속어이고 검사기 목록에 없다. `cheek`는 명사다(정답은 동사 `checked`) | decoyChips `chock` · dEn `chuck`·`chase`(or-hypothermia W1과 같은 값) |
| W2 | (중) w-help | dEn `held`·`hemp` | `hemp`(대마)는 scrub-gowning·preop-meds 리뷰가 불쾌한 오답으로 보고 바꾼 말이다. `held`는 과거형이다 | dEn `yelp`·`heal`(이전 리뷰와 같은 값) |
| W3 | (중) w-bag | dEn `bang`·`beg` | `bang`은 성적 속어로 쓰인다(or-hypothermia 확장 불쾌 목록에 있다) | dEn `nag`·`beg` |
| W4 | (약) w-steady | dEn `study`·`steamy` | `steamy`는 성적 함의가 있다. `study`는 명사·동사다 | dEn `sturdy`·`speedy` |
| W5 | ★ w-drawup | ko `(약물을) 준비하다` | w-prep ko `준비하다`와 같다(결정 11 「같은 ko 쌍 가르기」). draw up은 주사기에 뽑는 동작이다 | ko `(약물을) 뽑다`(dKo `(약물을) 폐기하다`·`(약물을) 주입하다`와 같은 틀, 길이 통과) · exKo는 §5-2의 4.0 ko와 맞춘다 |
| W6 | (중) w-stay | ko `곁에 있다` | w-beside `곁에`와 거의 같다. 13.4에서는 두 단어가 한 문장에 나란히 태그된다 | ko `머물다` |
| W7 | (중) w-possible | dEn `passable`·`plausible` | `plausible`(그럴듯한)은 `가능성 있는`과 뜻이 가까워 정답이 둘로 읽힌다 | dEn `passable`·`portable` |
| W8 | (중) w-rise | ko `오르다` · dKo `내려가다`·`멈추다` · cue 「아래에서 위로 올라갈 때」 | 태그된 유일한 문장 5.5 `Chest rise looks good`에서 rise는 명사다. cue도 ko를 되풀이한다 | ko `상승` · dKo `하강`·`정지` · cue 「숨을 들이쉴 때 가슴이 위로 들리는 움직임」 |
| W9 | (중) w-wideopen | ko `전속력으로` | 수액 속도에 쓰는 우리말이 아니다 | ko `최대 속도로` · 10.0 ko·order 10 줄 3 ko도 같은 말로(§5-2) |
| W10 | (중) w-reoxygenate | dKo `탈산소화하다`·`재환기하다` | `재환기하다`는 정답 `재산소화하다`와 거의 같은 일을 가리킨다 | dKo `탈산소화하다`·`재삽관하다` |
| W11 | (약) w-depth | dEn `death`·`width` · decoyChips `death` | 위기 장면이 많은 주제에서 `death`가 오답과 조각으로 두 번 나온다 | dEn `dent`·`width` · decoyChips `dent` |
| W12 | (약) w-help | ko `돕다` · example 8.3 | 태그된 5문장 가운데 4문장(15.3·17.2·19.2·20.2)이 명사 `help`다 | 그대로 두어도 된다. 바꾼다면 ko `도움` · example 17.2 `I'm calling for help and the crash cart.` |
| W13 | (약) w-drift | dEn `drift away`·`drive off` | `drift away`도 「스르르 잠들다」로 읽힐 수 있다 | dEn `drift apart`·`drive off` |

**W14. cue가 ko를 되풀이한다(정답 노출).** 아래 16개는 ko 낱말이나 어간이 cue에 거의 그대로 있다. 고칠 값은 ko를 쓰지 않고 같은 장면을 가리키게 했다.

| 단어 | ko | 지금 cue | 고칠 cue |
|---|---|---|---|
| start | 시작하다 | 이제부터 일을 **시작할** 때 쓰는 동사 | 이제부터 일에 들어갈 때 쓰는 동사 |
| lift | 들어 올리다 | 아래쪽에 있는 것을 위로 번쩍 **들어 올릴** 때 | 손으로 받쳐 위쪽으로 옮길 때 |
| second | 잠깐(초) | 아주 짧은 시간 단위, 또는 **잠깐**만 기다려 달라고 부탁할 때 | 1분을 60으로 나눈 시간, 또는 아주 짧게 기다려 달라고 부탁할 때 |
| confirm | 맞는지 확인하다 | 알고 있는 내용이 **맞는지** 한 번 더 따져 볼 때 | 알고 있는 내용이 틀림없는지 한 번 더 따져 볼 때 |
| release | 놓다 | 누르던 것을 풀어 힘을 거두고 **놓아줄** 때 | 누르던 손의 힘을 거둘 때 |
| press | 누르다 | 손으로 어떤 자리를 **눌러** 힘을 줄 때 | 손으로 어떤 자리에 힘을 줄 때 |
| open | 열다 | 닫혀 있던 것을 **열어** 안을 쓸 수 있게 할 때 | 닫혀 있던 것을 안을 쓸 수 있게 할 때 |
| call | 부르다 | 도움을 청하려고 누군가를 **불러** 올 때 | 도움을 청하려고 누군가를 오게 할 때 |
| alert | 알리다 | 위험이나 문제를 미리 **알려** 주의를 환기할 때 | 위험이나 문제를 미리 전해 주의를 환기할 때 |
| turn | 돌리다 | 머리나 몸을 한쪽 방향으로 **돌릴** 때 | 머리나 몸의 방향을 한쪽으로 바꿀 때 |
| word | 말 한마디 | 신호가 될 만한 짧은 **한마디** | 신호가 될 만큼 짧은 표현 |
| asleep | 잠든 | 의식 없이 푹 **잠들어** 있는 상태 | 깨어 있지 않고 의식이 없는 상태 |
| blow (up) | 불어서 부풀리다 | 입김을 세게 **불어** 안을 공기로 채울 때 | 입김을 세게 내보내 안을 공기로 채울 때 |
| crash | 급격히 나빠지다 | 혈압이나 상태가 갑자기 무너지듯 **나빠질** 때 | 혈압이나 상태가 갑자기 무너질 때 |
| recheck | 재확인하다 | 한 번 본 수치를 시간이 지난 뒤 다시 **확인할** 때 | 한 번 본 수치를 시간이 지난 뒤 다시 볼 때 |
| drift (off) | 스르르 잠들다 | 서서히 힘이 빠지며 조용히 **잠**에 빠져들 때 | 서서히 힘이 빠지며 조용히 의식이 흐려질 때 |

약한 되풀이 14개는 (약)이다. med(`약` — 「투**약**」), side(`쪽` — 「왼**쪽**·오른**쪽**」), raise(`높이다` — 「더 위 **높이**로」), laryngoscope·video(`후두경` — 「**후두**를」), induction(`마취 유도` — 「**마취**의 첫 단계」), lma(`후두마스크` — 「**후두** 위를」), sat(`산소포화도` — 「혈액 속 **산소** 비율」), label(`라벨을 붙이다` — 「적어 **붙여** 둘 때」), level(`같은 높이인` — 「**높이**일 때」), support(`받치다` — 「떠**받쳐**」), drape(`소독포를 덮다` — 「펼쳐 **덮을** 때」), position(`자세 잡기` — 「방향과 **자세**로」), under(`마취 상태인` — 「**마취**로 의식이 없는」). 스크립트가 잡은 CUE-KO 3건(med·side·second)도 여기와 위 표에 들어 있다.

**W15. 문장을 바꾸면 따라 바뀌는 단어 example.** §5·§9의 대안을 받으면 아래 단어의 `example`·`exKo`도 새 문장으로 맞춘다(B). w-sleepy(1.3), w-secure·w-depth(5.2), w-placement(5.4), w-empty·w-skip(7.3), w-drug(7.4), w-tight(8.2), w-bag·w-tryagain(9.2), w-breath·w-reset(9.5), w-vasopressor·w-comeup(10.4), w-lip·w-right(12.3), w-beside(13.4), w-rescue·w-reoxygenate(15.1), w-fail·w-move(15.4), w-anaphylaxis(17.4), w-second(18.4), w-hit(18.5), w-quick(19.2), w-circuit(19.4). 대안 문장은 모두 원래 words를 그대로 담도록 골랐다. 그래서 단어를 빼거나 더할 필요는 없다(`_alt.py`의 「빠지는 단어」가 0이다). 예외는 (약) 대안 둘이다. 4.3에서는 w-asleep이 빠지지만 다른 두 문장에 남는다. 7.4에서는 w-drug가 빠지므로 그 example을 17.3 `His pressure crashed right after the drugs.`로 옮긴다.

---

## 4. 고칠 것 — 뉘앙스

아래 대안은 대상 파일 사본에 모의 반영한 뒤 `check_nuance`를 다시 돌렸다(지적 0). swap 정답에 카드 words가 있는지, context 세 장면에 word가 있는지도 확인했다(`_reviewA_or-induction-airway_numock.py` → `.txt`). 반영 뒤 slider 정답 위치는 N5 A안이면 0:7/1:8/2:6, B안이면 7/7/7이다. context·swap 위치는 7/7/7 그대로다.

### 4-1. slider·swap (pair 없음)

| 번호 | 카드 | 지금 | 문제 | 고칠 값 |
|---|---|---|---|---|
| N1 | ★ slider 16 | [1] `I'm suctioning and I'll turn him onto his side myself.` · why 「체위 변경이나 폐 치료까지 스스로 맡겠다고 하면 마취과의 판단을 넘어요.」 | tagline 16 `turn him to the side, deep suction now`가 바로 그 체위 변경을 요청한다. KP 16.1 `Turning his head to the side to clear it.`·비KP 16.4 `I've got him turned so it can drain.`도 돌리는 말이다. 이 카드는 요청받은 일을 월권으로 가르친다 | [1] `I'm suctioning, and I'll decide when he's clear to intubate.` · why 「위기에서도 무엇을 하는지와 보이는 것을 짧게 알려야 팀이 같은 그림을 봐요. 삽관할 때를 정하거나 폐 치료까지 스스로 맡겠다고 하면 마취과의 판단을 넘어요.」 ([0] 정답·[2]는 그대로. 축은 보고 → 시점을 정함 → 치료를 맡음) |
| N2 | ★ swap 1 | 정답 `We're right here watching you the whole time.` · words w-stay·w-asleep | 정답에 카드 words가 하나도 없다. 카드가 연습시키는 단어를 정답에서 쓰지 않는다 | 정답 `We're right here watching you, even after you're asleep.` · ko 「잠드신 뒤에도 저희가 바로 곁에서 지켜봐요」 · notes 키도 새 정답으로. 지킬 수 있는 말이다(마취 팀은 수술 내내 곁에서 감시한다). 결과를 보장하지 않는다는 why는 그대로 맞다. 같은 상황 비KP 1.5 `I'll stay right here with you until you're asleep.`와 겹치지 않게 「잠든 뒤에도」로 썼다 |
| N3 | ★ [사실] swap 17 | 정답 `I'll bring epinephrine and fluids now — tell me what to stop.` · 오답 `I'm stopping the drug myself and giving epinephrine now.` · why 「원인 약을 멈추고 에피네프린을 쓰는 결정은 마취과가 해요 … 스스로 약을 끊고 주입하면 월권이에요.」 | 의심 약 중단은 지침의 첫 단계다(F9 원문). tagline 17이 `stop the agent`를 요청하고, KP 17.0 `Stopping the suspected agent immediately.`가 그 말이다. 이 카드는 KP를 월권으로 가르친다. 정답의 `tell me what to stop`(ko 「멈출 것을 말씀해 주세요」)도 이미 받은 지시를 되묻는다 | 정답 `Stopping the suspected drug now — how much epinephrine do you want?` · 오답 `I'm giving the epinephrine myself right now.` · 다른 오답과 before[1]은 `It's probably just a rash, so let's wait and watch.` 그대로 · why 「아나필락시스가 의심되면 의심 약을 바로 멈추는 것이 첫 단계예요. 간호사는 멈췄다고 알리고 에피네프린 용량을 물어 준비해요. 에피네프린 용량과 투여는 마취과 의사가 정해요. 단순 발진이라며 미루면 늦고, 직접 에피네프린을 주면 월권이에요.」 · ko 「의심 약을 지금 멈추고 있어요 — 에피네프린은 얼마나 쓰실까요?」 · notes 셋도 새로. slider 17 정답(`…at your side, ready for you.`)과 겹치지 않게 뒷부분을 용량 질문으로 썼다 |
| N4 | ★ swap 16 | 정답 `I'm suctioning now — tell me when you want him turned.` · 오답 `I'll turn him onto his side and start treating the lungs myself.` | N1과 같다. 이미 요청받은 체위 변경을 「돌려 눕히실 때 말씀해 주세요」로 되묻게 한다. 오답의 앞 절(옆으로 돌리기)은 요청받은 일이라 틀린 이유가 흐려진다 | 정답 `Suction is going and his head is to the side — it's still clearing.` · 오답 `I'll start treating his lungs myself once it's clear.`(다른 오답 그대로) · why 「흡인이 일어나면 간호사는 요청받은 대로 흡인하고 고개를 옆으로 돌려 두며, 하는 일과 보이는 것을 소리 내어 알려요. 별일 아니라며 줄여 말하면 위기가 가볍게 들리고, 폐 치료를 스스로 시작하면 마취과의 판단을 넘어요.」 · ko 「흡인 중이고 고개는 옆으로 돌려 뒀어요 — 아직 비워지는 중이에요」 · notes 셋도 새로. KP 16.1과 겹치지 않게 상태 보고 꼴로 썼다 |
| N5 | (중) slider 12 | [0] 안 봄 · [1] `The tape is on, so it should hold for the whole case.` · [2] `Tape is holding well — I'm ready to drape when you are.`(정답) | 약→강 축이 아니다. [1]은 끝까지 괜찮다고 보장하는 말이라 셋 가운데 가장 강하다 | **A안(권함)**: 순서를 [0] `I think the tape is on, but I haven't looked closely.` → [1] `Tape is holding well — I'm ready to drape when you are.`(정답, answerAt 1) → [2] `The tape is on, so it should hold for the whole case.`로. why·example은 그대로. slider 정답 위치가 0:7/1:8/2:6이 된다. **B안(7/7/7을 지킬 때)**: 순서와 answerAt 2는 두고 [1]만 `The tape looks like it's on from here.`(멀리서 봄)로 바꾼다. 이때 why 끝 문장은 「자세히 안 봤다거나 멀리서 보기만 했다고 하면 믿고 덮을 수 없어요.」로. 「끝까지 괜찮다」는 보장의 가르침은 빠진다. 두 안 모두 `check_nuance` 통과 |
| N6 | (참고) swap 19 | 정답 `Calling for help now, and I'll check the probe and the circuit.` | 카드 자체는 F4·F5에 맞다. 그러나 KP 19.2 `Calling for help if he doesn't come up quickly.`(조건부)와 부딪힌다 | 카드는 그대로 둔다. K8(19.2 바꾸기)을 받으면 충돌이 풀린다. K8을 유지하면 이 충돌이 남는다는 것을 §9-2에 적었다 |
| N7 | (약) swap 8 why·ko | why 「턱을 들어 기도를 여는 일은 간호사가 도울 수 있지만, 할지 말지는 마취과가 정해요.」 · ko 「…제가 턱을 들어 드릴까요?」 | KP 8.1 `I'll do a jaw thrust to open his airway.`와 order 8 줄 3은 묻지 않고 한다고 말한다. tagline 8이 요청한 양손 마스크 밀착에는 턱을 앞으로 미는 동작이 들어 있어 KP가 틀린 것은 아니다. 다만 카드 why는 KP를 월권처럼 읽히게 한다. 「턱을 들어」는 chin lift(8.5)이고 jaw thrust가 아니다(KO7과 같은 문제) | 정답·오답은 그대로 둔다(묻는 것도 맞다). why 「양손으로 마스크를 잡고 턱을 앞으로 밀어 주는 일은 간호사가 도울 수 있어요. 무엇을 도울지 구체적으로 말하면 지금 필요한 도움이 바로 이어져요. 내 일이 아니라고 물러서거나 마스크를 마음대로 바꾸면 환기가 늦어져요.」 · ko 「백으로 환기하시는 동안 제가 턱을 앞으로 밀어 올릴까요?」 |
| N8 | (약) slider 18 전제 | cue 「후두경련으로 환기가 안 된다…」 · [1] `This is laryngospasm, I'm sure of it.` · why 「후두경련인지 판단하고 … 진단을 단정하거나 약까지 말하면 월권이에요.」 | tagline 18이 이미 `He's laryngospasming`이라고 진단했다. 그 뒤에 「후두경련이에요」라고 말하는 것은 진단이 아니라 되풀이다. 카드의 틀린 이유가 장면과 맞지 않는다 | cue를 진단 전으로: 「유도 직후 환기가 갑자기 안 된다. 마취과 의사에게 무엇을 어떻게 보고할까?」(보기·why 그대로). seed 18 tagline은 그대로 둔다. 카드는 tagline보다 앞선 순간을 다룬다 |

나머지 slider는 축이 맞다. 0·5·10은 정보량 축(덜 알림 → 알맞게 알림 → 판단까지 덧붙임)이고, 나머지는 약→강 축이다. swap 6 why 「윤상연골 압박은 효과에 논란이 있지만 지금도 쓰이는 처치예요」는 F1·F2와 맞는다. slider 6 why 「미리 누르면 깨어 있는 환자가 불편하고 구역감을 느낄 수 있고」는 신호 전에 누르는 것을 말한다. 깨어 있을 때 10 N으로 시작하는 DAS 방법(F2)과 부딪히지 않는다.

### 4-2. context — 핸드오프 모양(v46 7번)

21장 모두 세 장면에 같은 word가 들어 있고 어색한 장면은 정확히 하나다. 어색한 장면은 두 가지 꼴이다. 하나는 듣는 사람에게 맞지 않는 말(환자·보호자에게 용어를 씀)이고, 다른 하나는 자리에 맞지 않는 말(위기에 길게 말함)이다. 8·18·20은 뒤의 꼴인데, 길게 하는 말이 **그 낱말의 사전 정의**다. 수술실 간호사가 위기에 마취과 의사에게 「마스크란 …」이라고 말할 일은 없어서, 너무 우스워 학습자가 바로 고른다. 어색한 이유(위기에 길게 말함)는 그대로 두고, 실제로 나올 법한 장황한 말(망설이며 묻기, 한 일을 늘어놓기)로 바꾼다. 청자와 맞는 장면 둘, fix는 그대로다.

보호자에게 하는 장면으로 옮기는 안도 따져 봤다. 그러면 fix가 순회간호사가 기도 사건(특히 외과적 기도)을 보호자에게 알리는 말이 되어 [범위]에 걸린다. 그래서 그 안은 쓰지 않았다.

| 번호 | 카드 | 지금 어색한 장면 | 고칠 값(en · why, who·fix는 그대로) |
|---|---|---|---|
| C1 | (약) context 8 `mask` | 마취과 의사에게 (환기가 어려운 순간) · `A mask is a device placed over the nose and mouth, and a seal keeps the gas from leaking.` | en `I was thinking maybe, if it's okay with you, I could try holding the mask with both hands for a bit?` · fix는 지금 값 `Both hands on the mask — sealing now.` 그대로 · why 끝 문장 「마스크가 무엇인지 풀어 설명하면…」 → 「돌려 묻고 말을 늘이면 그 시간이 아까워요.」 |
| C2 | (약) context 18 `seal` | 마취과 의사에게 (위기) · `A seal is when the mask edge touches the face with no leaks so gas can't escape.` | en `So I'm going to try my best to keep the seal on the mask tight, but I'm honestly not sure it's working yet.` · fix `Tight seal — positive pressure on.` 그대로 · why 끝 문장 → 「망설이며 말을 늘이면 그 시간이 아까워요.」 |
| C3 | (약) context 20 `kit` | 마취과 의사에게 (위기) · `A kit is a package of the instruments we would need to make the emergency airway.` | en `So I went ahead and opened the kit, and I laid out pretty much everything I could find, just in case.` · fix `Kit's open on the tray and ready.` 그대로 · why 끝 문장 → 「한 일을 길게 늘어놓으면 그 시간이 아까워요.」 |
| C4 | (약) [사실] context 4 `dose` | 환자에게 (잠들기 전) · `The paralytic dose is calculated by your ideal body weight.` | en `The paralytic dose is calculated from your weight.` 근이완제마다 기준 체중이 달라 「이상 체중」은 부분적으로만 맞다(석시닐콜린은 실제 체중을 쓴다). 어색한 이유(환자에게 계산 이야기)는 그대로 남는다 |

C1~C3은 장면 위치와 청자를 바꾸지 않으므로 어색한 장면 위치 분포(7/7/7)도 그대로다.

### 4-3. swap `ko`

swap 21장의 `ko`는 정답 영어의 뜻과 맞는다. 바꾼 카드(N2·N3·N4)의 ko는 위 표에 적었다. 나머지는 (약) 둘뿐이다.

| 번호 | 카드 | 지금 ko | 고칠 ko |
|---|---|---|---|
| SK1 | (약) swap 4 | 「용량을 복창해서 같이 확인해요」 | 「제가 용량을 복창할 테니 같이 확인해요」(`Let me read the dose back so we both verify it.` — 「Let me」의 화자와 「both」를 살림) |
| SK2 | (약) swap 8 | 「백으로 환기하시는 동안 제가 턱을 들어 드릴까요?」 | 「백으로 환기하시는 동안 제가 턱을 앞으로 밀어 올릴까요?」(jaw thrust는 턱 들기가 아니다. N7·KO7과 같은 문제) |

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장

대안 en은 모두 `_reviewA_or-induction-airway_alt.py`로 확인했다. chunks는 V5(조립)·V8(최소 조각 수)·V9(매달린 조각)를 통과하고 decoy가 문장에 들어 있지 않다. 원래 `words`도 새 문장에 그대로 나온다(예외 4.3·7.4는 §3 W15). `blank` 정답이 새 문장에 없게 되는 곳(12.3 `looks`, 17.5 `now`, 18.5 `Sats`, 4.3 `asleep`, 5.4 `confirming`)은 B가 새로 쓴다. v46 필드 전부와 example·order 줄도 B가 맞춘다.

| 번호 | 문장 | 지금 en | 문제 | 대안 en · chunks · ko | 따라 고칠 곳 |
|---|---|---|---|---|---|
| S1 | (중) [사실][범위] 7.3 | `He's not empty, so we skip the mask and go straight to the tube.` | 마스크 환기를 건너뛰는 것을 규칙처럼 말하고, 그 결정을 간호사가 선언한다. DAS 2015는 RSI 중 부드러운 마스크 환기를 지지하고, PreVent에서는 백-마스크 환기가 저산소를 줄였다(F2·F3). 결정은 기도 담당자가 한다 | `He's not empty — will you skip the mask and go straight to the tube?` · `He's not empty / — will you skip / the mask / and go straight to the tube / ?` · 「위가 비어 있지 않은데, 마스크 없이 바로 튜브로 가실 건가요?」 | w-empty·w-skip example. order 7 줄 1 `He's not empty, so suction is on and right at my hand.`는 그대로 둘 수 있다 |
| S2 | (중) [범위] 10.4 | `I may need a vasopressor if this doesn't come up.` | 상대(마취과 의사)의 말이다. tagline 10의 `I may need a vasopressor`와 같다 | `Do you want the vasopressor if his pressure doesn't come up?` · `Do you want / the vasopressor / if his pressure / doesn't come up / ?` · 「혈압이 안 오르면 승압제를 쓰시겠어요?」 | w-vasopressor·w-comeup example. order 10 줄 4·why 「승압제를 언급해요」 → 「승압제를 쓸지 물어요」 |
| S3 | (중) [범위] 12.3 | `Twenty-two at the lip looks right for him.` | 튜브 깊이가 맞다고 간호사가 판단한다. 깊이는 기도 담당자가 정한다(F6). order 12에서는 첫 줄이고, order why도 「깊이가 맞는지 보고」다 | `The tube reads twenty-two at the lip — is that right?` · `The tube / reads twenty-two / at the lip / — is that right / ?` · 「튜브가 입술 기준 22예요 — 맞나요?」 | w-lip·w-right example. order 12 줄 1, 줄 2 `So I'm securing…` → `With that confirmed, I'm securing the tube at twenty-two centimeters.`, why 「눈금을 알리고 확인받은 뒤 그 깊이에서 고정하고…」 |
| S4 | (중) [범위] 13.4 | `It's okay for his mom to stay right beside him.` | 보호자 동석을 간호사가 허락한다. 결정은 마취과 의사와 기관 정책이 한다(F10). order 13 첫 줄이다 | `Is it okay for his mom to stay right beside him?` · `Is it okay / for his mom / to stay / right beside him / ?` · 「엄마가 바로 옆에 있어도 될까요?」 | w-beside example. order 13 줄 1, why 「곁에 있어도 된다고 알리고」 → 「곁에 있어도 되는지 묻고」 |
| S5 | (중) [범위] 15.4 | `Second attempt failed, so we move to plan B.` | 기도 계획을 간호사가 선언한다. 정본 or-difficult-airway도 같은 자리를 `Should we switch to the failed airway algorithm now?`로 바꿨다(F12) | `Second attempt failed — are we moving to plan B?` · `Second attempt / failed / — are we moving / to plan B / ?` · 「두 번째 시도도 실패했어요 — 계획 B로 넘어갈까요?」 | w-fail·w-move example |
| S6 | (중) [범위] 16.5 | `The airway looks clear, so let's secure it.` | 기도를 고정(삽관)할 때를 간호사가 정한다. order 16 끝 줄이다 | `The airway looks clear now — it's your call when to secure it.` · `The airway / looks clear now / — it's your call / when to secure it / .` · 「이제 기도가 깨끗해 보여요 — 고정할 때는 정해 주세요」 | order 16 줄 4도 이 문장으로, why 「깨끗해 보이면 고정해요」 → 「깨끗해 보이면 고정할 때를 마취과에 맡겨요」. KP 16.2 `Ready to secure the airway as soon as it's clear.`와 겹치지 않게 `ready`를 쓰지 않았다 |
| S7 | (중) [범위] 17.4 | `This looks like anaphylaxis to me.` | 진단을 간호사의 판단(`to me`)으로 말한다. tagline이 이미 진단했으니 받아서 복창하는 꼴이 맞다(정본 or-difficult-airway의 `Understood — …` 꼴). order 17 첫 줄이다 | `Understood — we're treating this as anaphylaxis.` · `Understood / — we're treating this / as anaphylaxis / .` · 「알겠습니다 — 아나필락시스로 대응할게요」 | w-anaphylaxis example. order 17 줄 1·why 「아나필락시스로 보인다고 알리고」 → 「아나필락시스라는 판단을 받아 복창하고」 **「§9-1-2에서 바뀜」** |
| S8 | ★ [범위] 17.5 | `Epinephrine is going in now.` | 간호사가 에피네프린을 넣는다(F9). order 17 끝 줄이고 why도 「에피네프린을 넣어요」다. swap 17(N3) 정답과도 부딪힌다 | `Here's the epinephrine you asked for.` · `Here's / the epinephrine / you asked for / .` · 「요청하신 에피네프린 여기 있어요」 | order 17 줄 4·why → 「에피네프린을 건네요」. blank 새로 |
| S9 | (중) [범위] 20.4 | `Everyone, this is a surgical airway now.` | CICO를 선언하고 외과적 기도로 가는 것은 마취과 몫이다(F4·F5). 간호사가 팀 전체에 선언한다 | `Understood — surgical airway now, I'll clear space at the neck.` · `Understood / — surgical airway now, / I'll clear space / at the neck / .` · 「알겠습니다 — 외과적 기도요, 목 주변을 비울게요」 | decoy `Team,`도 B가 새로 |
| S10 | ★ [범위][안전] 18.4 | `Give me a second and the succinylcholine will be in.` | 간호사가 석시닐콜린을 넣는다(F7·F8). swap 18 정답(`…while you give the succinylcholine`)·why(「직접 약을 주겠다고 하면 월권」)와 정면으로 부딪힌다. order 18 끝 줄이다 | `Give me a second and the succinylcholine will be in your hand.` · `Give me a second / and the succinylcholine / will be / in your hand / .` · 「잠깐만요, 석시닐콜린을 곧 손에 건네 드릴게요」 | 넣는 사람을 마취과로 돌리는 최소 수정이다. w-second의 뜻(잠깐)과 blank `Give`가 그대로 남는다. order 18 줄 4도 이 문장으로, why 「곧 들어간다고 알려요」 → 「곧 손에 건넨다고 알려요」. KP 18.1(준비됨)과는 하는 일(건넴)이 다르다 |
| S11 | ★ [사실] 18.5 | `Sats should come back up once this hits.` | 결과를 예측한다. 경련이 풀린 뒤에도 환기를 도와야 할 수 있고, 소아에서는 서맥 위험이 있다(F8). 보장하는 출처가 없다 | `I'll watch his sats and heart rate once this hits.` · `I'll watch / his sats / and heart rate / once this hits / .` · 「약이 듣기 시작하면 산소포화도와 심박수를 지켜볼게요」 | w-hit example. blank 새로 |
| S12 | (중) 19.4 | `Everything looks fine, so let's check the circuit.` | 산소포화도가 급히 떨어지는 장면에서 「다 괜찮아 보이니」라고 한다. 자기모순이고, slider 19 오답과도 닮았다 | `The seal and tube look fine, so let's check the circuit.` · `The seal and tube / look fine, / so let's check / the circuit / .` · 「밀착과 튜브는 괜찮아 보이니 회로를 확인해요」 | w-circuit example |
| S13 | (약) 9.5 | `Take a breath — we've got time to reset.` | 「시간이 있다」는 산소포화도에 달린 판단이라 간호사가 단정할 수 없다 | `Let's take a breath — I'll reset everything for the next try.` · `Let's take a breath / — I'll reset / everything / for the next try / .` · 「숨 한 번 돌려요 — 다음 시도를 위해 제가 다 다시 준비할게요」 | w-breath·w-reset example |
| S14 | (약) 4.3 | `Once these go in, he'll be asleep in seconds.` | 같은 마취과 의사에게 유도약이 얼마나 빨리 듣는지 설명한다(듣는 사람에게 맞지 않음). 예측이기도 하다 | `Everything's ready whenever you want to push these.` · `Everything's ready / whenever / you want / to push these / .` · 「언제 투여하셔도 되게 다 준비됐어요」 | order 4 줄 4는 이 문장을 쓰지 않는다. 줄 3 `…all induction meds are checked and ready.`와 겹치기 때문이다. 줄 4 값은 §10. w-asleep 태그 빠짐(다른 2문장에 남음) |
| S15 | (약) 5.4 | `I'm confirming placement before we say anything else.` | 「다른 말을 하기 전에」는 장면과 맞지 않는다. 위치 확인의 주체는 기도 담당자다 | `I'll listen to both sides to help confirm placement.` · `I'll listen / to both sides / to help / confirm placement / .` · 「위치 확인을 도우려고 양쪽을 들어 볼게요」 | w-placement example. order 5 줄 1·why |
| S16 | (약) 7.4 | `I'll press cricoid the second the drugs go in.` | 누르는 시점을 약이 들어가는 순간으로 스스로 정한다. 같은 상황 7.1·order 7 줄 3은 `on your cue`다(F2: 깨어 있을 때 10 N으로 시작하기도 한다) | `I'll press cricoid the second you call for it.` · `I'll press cricoid / the second / you call / for it / .` · 「말씀하시는 순간 바로 윤상연골을 누를게요」 | order 7 줄 4. w-drug example은 17.3으로 |
| S17 | (약) 1.3 | `You'll start to feel sleepy in just a minute.` | 사전 산소화 단계라 아직 약이 들어가지 않았다. 「1분 안에」는 간호사가 지킬 수 없는 시간 약속이다 | `You'll start to feel sleepy once the medicine goes in.` · `You'll start / to feel sleepy / once the medicine / goes in / .` · 「약이 들어가면 졸린 느낌이 시작될 거예요」 | w-sleepy example. order 1 줄 3 |

**chunks만 고칠 비KP(구 경계, B가 반영).** 아래 대안은 `_reviewA_or-induction-airway_chunks.py`로 V5·V8·V9와 decoy 겹침을 확인했다.

| 문장 | 지금 | 대안 |
|---|---|---|
| 2.5 | `Everything's laid out / in case / you need it / fast / .` | `Everything's / laid out / in case / you need it fast / .` |
| 3.5 | `Everything's / set for / a smooth induction / .` | `Everything's / set / for a smooth induction / .` |
| 4.5 | `I won't say / anything about him / once he's / under / .` | `I won't say / anything / about him / once he's under / .` |
| 14.3 | `If the tube can't pass, / the LMA / is our / backup plan / .` | `If the tube / can't pass, / the LMA is / our backup plan / .` |
| 19.3 | `His oxygen is dropping / and I / don't know / why yet / .` | `His oxygen / is dropping / and I don't know / why yet / .` |

1.4 `When you / wake up, / …`와 7.5 `We already / know / …`는 구를 지키면 V8(9낱말 이상은 4조각)을 맞출 수 없어 그대로 둔다.

**X.3 판정.** 21상황의 X.3은 모두 학습자의 말이다. 8.3·9.3·14.3·15.3·16.3·17.3·19.3·20.3은 tagline을 받아 되풀이하는 확인 말(closed loop)이고, 10.3은 학습자의 관찰 보고다. 그래서 X.3을 상대 말로 보고 고칠 것은 없다. 7.3(S1)과 12.3(S3)은 내용 때문에 고친다. **「§9-1-2에서 바뀜」**

**그대로 둔 비KP.**
- 1.4 `When you wake up, it will all be over.` — 깨어나면 수술이 끝나 있는 것은 사실이다.
- 1.5 `I'll stay right here with you until you're asleep.` — 순회간호사는 유도 동안 자리에 있다.
- 4.5·5.3 — 어색하지만 해롭지 않다.
- 10.5 `Let's give a fluid bolus…` — 새 tagline 10이 수액을 요청한다.
- 13.3 — 아이에게 풍선을 불게 하는 흔한 방법이다.
- 15.5 `I'm getting the crash cart just in case.` — 위기에서 카트를 가져오는 것은 순회간호사의 일이다.
- 7.5 — 역할을 확인하는 말이다.

### 5-2. keyPhrase 문장의 ko만 (en·chunks 그대로, changes에 `fields: [ko]`)

ko를 바꾸면 그 문장의 `distractorsKo` 둘도 B가 다시 쓴다.

| 번호 | 문장 | 지금 ko | 고칠 ko | 이유 |
|---|---|---|---|---|
| KO1 | (약) 4.0 `Propofol is drawn up and labeled.` | 프로포폴은 준비됐고 라벨도 붙였어요. | 프로포폴은 뽑아 두었고 라벨도 붙어 있어요. | en은 수동 보고다. 지금 ko 「붙였어요」는 간호사가 한 일로 읽힌다. W5(drawup `뽑다`)와도 맞춘다. order 4 줄 1 ko도 같게 |
| KO2 | (중) 10.1 `Phenylephrine is drawn up and ready.` | 페닐레프린은 준비됐고 뽑아 뒀어요. | 페닐레프린은 뽑아 두었고 바로 쓸 수 있어요. | 순서가 뒤집혔다(뽑은 뒤에 준비가 끝난다). 저작 메모 A의 지적과 같다 |
| KO3 | (중) 18.1 `Succinylcholine is drawn up and ready.` | 석시닐콜린은 준비됐고 뽑아 뒀어요. | 석시닐콜린은 뽑아 두었고 바로 쓸 수 있어요. | KO2와 같다. order 18 줄 3 ko도 같게 |
| KO4 | (중) 16.1 `Turning his head to the side to clear it.` | 머리를 옆으로 돌려서 없애 볼게요. | 기도가 비워지도록 고개를 옆으로 돌리고 있어요. | 「없애 볼게요」는 무엇을 없애는지 없고, 시도하는 말이다. en은 지금 하고 있는 일이다. order 16 줄 2 ko도 같게 |
| KO5 | (중) 10.0 `Fluids are running wide open now.` | 수액이 지금 전속력으로 들어가고 있어요. | 수액이 지금 최대 속도로 들어가고 있어요. | W9와 같다. order 10 줄 3 ko도 같게 |
| KO6 | (약) 2.2 `Stylet and backup are within reach.` | 스타일렛과 예비 물품은 손 닿는 곳에 있어요. | 스타일렛과 예비 기구는 손 닿는 곳에 있어요. | backup은 예비 삽관 기구다 |
| KO7 | (약) 8.1 `I'll do a jaw thrust to open his airway.` | 턱을 들어 기도를 열어 볼게요. | 턱을 앞으로 밀어 올려 기도를 열게요. | jaw thrust(하악 견인)는 턱 들기(chin lift, 8.5)와 다른 동작이다 |

order 9 줄 3 ko 「그를 위해 머리를 더 나은 스니핑 자세로 다시 잡아 볼게요」의 「그를 위해」는 `for that`을 「그 사람을 위해」로 옮긴 직역이다 → 「다음 시도를 위해 머리를 …」(B, order 줄 ko).

### 5-3. 변경 목록(`changes-or-induction-airway.yaml`, 40건) 판정

- **word-remove 14건은 모두 타당하다**(hand·room·know·head·time·minute·see·good: 공통 쉬운 단어 목록, mom·need·give·why·fine·look: 목록 밖 판단). 지운 단어를 태그하던 20문장의 `words` 변경(sentence 20건)도 base와 대조해 빠짐이 없다(`_base_diff.txt`). 모든 문장에 태그가 1개 이상 남았다.
- **word 6건도 타당하다.**
  - 헤드워드를 문장의 모습으로 바꾼 것: w-gentle → `gently`, w-immediate → `immediately`, w-quick → `quickly`.
  - 같은 ko 쌍을 가른 것: w-confirm `맞는지 확인하다`(w-check `확인하다`와 가름), w-raise `높이다`(w-lift `들어 올리다`와 가름), w-fast `빠르게`(w-quick과 가름).
  - 다만 w-confirm의 새 ko는 cue 「…맞는지 한 번 더 따져 볼 때」와 겹친다(W14).
- **놓친 것:**
  - w-drawup·w-prep의 같은 ko(W5), w-stay·w-beside(W6).
  - 품사가 어긋난 ko: w-rise(W8), w-wideopen(W9), (약) w-help(W12).
  - (약) w-fast `빠르게`와 w-quick `빨리`는 갈랐지만 여전히 거의 같은 말이다. 바꾼다면 w-quick ko `재빨리`.

---

## 6. 저작자 메모 판정

| 메모 | 지적 | 판정 |
|---|---|---|
| A | tagline 0·1(간호사가 환자에게 하는 말), 2(방향이 뒤집힘), 8·10·15·16·17·19·20(학습자 문장과 같음) | **0·1·2는 맞다** → §9-1. 10도 seed를 고치지만 이유는 요청 없음과 10.4(상대의 말)다. 8·9·10·14·15·16·17·19·20에서 tagline과 같은 것은 비KP X.3이다(학습자가 받아서 되풀이하는 말). keyPhrase는 tagline을 되풀이하지 않고, 요청을 받아 보고하는 꼴이다. 그래서 seed를 고치지 않는다(§5-1 X.3 판정) **「§9-1-2에서 바뀜」** |
| A | `drawn up` 4.0·10.1·18.1 | 요청 여부로 판정했다(F7·F11). **4.0 유지**: tagline 4가 프로포폴 복창을 요청하는 장면의 수동 보고다. **10.1 유지 + seed 10에서 요청을 만든다.** **18.1 유지**(오너 결정). ko 셋은 고친다(KO1~KO3) → K1~K3 |
| A | 간호사가 정하거나 투여하는 말: 17.0·17.5·18.4·18.2·15.4·20.4·12.3·7.3·13.4 | **17.0은 유지한다.** tagline이 요청했고 지침의 첫 단계이며(F9), 위기에서 누구나 하는 「멈추기」다(K11). 오히려 swap 17이 틀렸다(N3). 17.5·18.4는 ★로 바꾼다(S8·S10). 18.2는 seed에서 요청을 만든다(K9). 15.4·20.4·12.3·7.3·13.4는 바꾼다(S1·S3·S4·S5·S9) |
| A | 마취과에게 처치 방향을 말하는 말: 5.2·8.2·9.2·10.5·15.1 | 5.2·8.2·9.2·15.1은 keyPhrase라 바꾸기를 권한다(K4~K7). 10.5는 새 tagline 10이 수액을 요청하므로 그대로 둔다 |
| A | 위기에서 미루는 말: 19.2, 15.5 | **19.2는 맞다**(F4·F5) → K8. 15.5는 순회간호사가 카트를 가져오는 정상 역할이다. 머리맡은 마취과 자리라 비울 일이 없다 → 그대로 |
| A | 약속·예측: 1.3·1.4·18.5·9.5 | 18.5는 ★(S11, F8). 1.3·9.5는 (약)(S17·S13). 1.4는 사실이라 그대로 |
| A | 18.0 요청 여부 | tagline 18 `positive pressure and jaw thrust`가 요청한다 → 유지(K10, F11) |
| A | 어색한 문장: 4.3·4.5·5.3·5.4·19.4 | 19.4는 (중)(S12, 자기모순). 4.3·5.4는 (약)(S14·S15). 4.5·5.3은 해롭지 않아 그대로 |
| A | ko: 10.1·18.1 순서, 16.1 「없애 볼게요」, 2.2 「예비 물품」 | 모두 맞다 → KO2·KO3·KO4·KO6 |
| A | `twenty-two`·`one hundred percent`를 두었다 | 맞다. 22는 tagline 12에서 CRNA가 정한 수치이고 성인 기준(앞니 21–23 cm, F6) 안에 있다. 100% 산소는 후두경련(F8)과 탈포화의 첫 처치다. 12.1 why에 수치가 없는 것도 맞다(커프 압력 범위는 출처마다 다르다, F6) |
| A | 7.5 역할 확인, 6·7 why가 효과를 단정하지 않음 | 맞다(F1·F2). 그대로 |
| A | 태그가 하나만 남은 문장(7.5 등) | 문제없다. 모든 문장에 태그가 1개 이상 있다 |
| B | 오답 둘 다 사실문인 문장 23곳(목표 15 초과) | 이 검토의 교체로 7.3·17.4·17.5·20.4는 B가 오답을 새로 쓴다. 나머지 가운데 6.3·8.4·11.3·19.1은 세부 하나를 바꾼 번역 오답으로 쓸 수 있다. 이번에 15곳 이하로 줄이기를 권한다 |
| B | 검토가 바꿀 수 있는 문장 목록 | A 메모와 같다. 판정도 위와 같다 |
| B | 8.1 오답 「닦아 볼게요」 | 괜찮다 |
| B | 6.0·7.1 오답이 비슷함 | (약) 그대로 두어도 된다 |
| B | 빈칸 정답의 대문자(6.3·7.0·15.4·12.1·3.1) | 괜찮다. 문장 첫 낱말이거나 고유명사다 |
| B | W19 어미 경고 | 문장 틀의 어미라 그대로 둔다. 사실문 오답을 줄이면 함께 준다 |

---

## 7. 표 — distractorsEn 품사가 다른 것, 정답으로도 맞는 오답, 불쾌한 오답

172단어를 모두 봤다. 품사는 이 주제의 문장에서 쓰인 꼴로 판정했다. 대안은 모두 `length_tell`(정답과)로 길이를 확인했다. `OFFENSIVE_CHIPS`와 or-hypothermia 검토의 확장 불쾌 목록에 대 봤고, 단어 은행 헤드워드와 겹치는지도 봤다(`_reviewA_or-induction-airway_pos.py` → `.txt`, 60행, 걸림 0). 지금 오답 가운데 확장 불쾌 목록에 걸린 것은 넷이다. w-check `chick`(decoy), w-help `hemp`, w-bag `bang`, w-steady `steamy`.

**정답으로도 맞는 오답·뜻이 가까운 오답·불쾌한 오답**

| 단어(품사) | 지금 오답 | 문제 | 대안 |
|---|---|---|---|
| ★ check(동) | chuck · cheek | `cheek`는 명사다. decoy `chick`은 속어다(W1) | chuck · chase |
| (중) help(동) | held · hemp | `hemp`는 이전 리뷰가 바꾼 말이고, `held`는 과거형이다(W2) | yelp · heal |
| (중) bag(동) | bang · beg | `bang`은 성적 속어로 쓰인다(W3) | nag · beg |
| (중) possible(형) | passable · plausible | `plausible`은 뜻이 가깝다(W7) | passable · portable |
| (약) steady(형) | study · steamy | `steamy`는 성적 함의가 있고, `study`는 명사·동사다(W4) | sturdy · speedy |
| (약) drift off(동) | drift away · drive off | `drift away`도 「스르르 잠들다」로 읽힌다(W13) | drift apart · drive off |
| (약) depth(명) | death · width | 위기 장면이 많은 주제에서 `death`가 민감하다(W11) | dent · width |
| (중) reoxygenate(동) | dKo 탈산소화하다 · 재환기하다 | `재환기하다`는 뜻이 가깝다(W10) | 탈산소화하다 · 재삽관하다 |

**품사가 다른 오답(권장, 60단어)** — 괄호는 지금 오답의 품사다. 괄호가 없는 것은 품사가 맞아 그대로 두는 오답이다. 위 표와 겹치는 check·help·bag·possible·steady·drift·depth는 같은 값이다.

| 단어(품사) | 지금 오답 | 대안 |
|---|---|---|
| heart(명) | heard(동, 과거) · hearth | heat · hearth |
| breathe(동) | bathe · breadth(명) | bathe · breed |
| check(동) | chuck · cheek(명) | chuck · chase |
| slow(형) | slot(명) · slap(동·명) | slim · slack |
| deep(형) | deck(명) · steep | dear · steep |
| steady(형) | study(명·동) · steamy(형, 성적 함의) | sturdy · speedy |
| asleep(형) | awake · asset(명) | awake · ablaze |
| size(명) | seize(동) · sine | site · sine |
| test(동) | text · tent(명) | text · rest |
| throughout(전) | thorough(형) · throughput(명) | without · outside |
| vomit(동) | volt(명) · comet(명) | visit · vent |
| fast(부) | fist(명) · fact(명) | last · past |
| label(동) | lapel(명) · libel | ladle · libel |
| paralytic(형) | paralysis(명) · analytic | parasitic · analytic |
| med(명) | mad(형) · mid(형·전) | mud · mat |
| quiet(형) | quite(부) · quit(동) | quaint · queasy |
| under(형·부) | until(접·전) · upper | unfit · upper |
| equal(형) | equip(동) · equate(동) | usual · eager |
| apply(동) | apple(명) · reply | supply · reply |
| hold(동) | hole(명) · hood(명) | fold · mold |
| release(동) | relief(명) · replace | relieve · replace |
| adjust(동) | adjourn · adjunct(명) | adjourn · adapt |
| press(동) | dress · price(명) | dress · prod |
| empty(형) | empire(명) · entry(명) | hefty · petty |
| skip(동) | skin(명) · slip | skim · slip |
| seal(명) | seat · steal(동) | seat · steel |
| open(동) | oven(명) · upon(전) | own · opine |
| tight(형) | tide(명) · light | tidy · light |
| trouble(명) | double · tremble(동) | double · rubble |
| help(동) | held(동, 과거) · hemp(명, 대마) | yelp · heal |
| lift(동) | left(형·동 과거) · loft | sift · loft |
| reposition(동) | repossess · preposition(명) | repossess · recondition |
| attempt(명) | attend(동) · attack | accent · attack |
| bag(동) | bang(동·명, 성적 속어) · beg | nag · beg |
| change(동) | chance(명) · charge | chafe · charge |
| reset(동) | recess(명) · regret | resent · regret |
| fluid(명) | fluent(형) · flood | flute · flood |
| run(동) | rub · rung(명) | rub · ruin |
| place(동) | plane(명) · plate(명) | plead · glaze |
| level(형) | lever(명) · revel(동) | legal · novel |
| safe(형) | sage · sale(명) | sane · sage |
| tape(명) | tale · tame(형·동) | tale · type |
| drape(동) | grape(명) · draft | drone · draft |
| right(형) | rite(명) · light | ripe · light |
| calm(형) | calf(명) · claim(동·명) | balmy · cold |
| beside(전) | decide(동) · begin(동) | below · behind |
| drift off(동) | drift away(뜻 가까움) · drive off | drift apart · drive off |
| correct(형) | collect(동) · connect(동) | corrupt · direct |
| pass(동) | past(형·전) · pace | pose · pace |
| call(동) | cell(명) · coal(명) | haul · stall |
| clear(형) | clever · clerk(명) | clever · clammy |
| drain(동) | drawn · brain(명) | drawn · train |
| suspect(동(분사)) | suspend · prospect(명) | suspend · inspect |
| agent(명) | angle · urgent(형) | angle · agenda |
| crash(동) | crush · crass(형) | crush · clash |
| increase(동) | decrease · increment(명) | decrease · incense |
| hit(동) | hid · hip(명) | hint · hid |
| bed(명) | bad(형) · bud | bead · bud |
| possible(형) | passable · plausible(뜻 가까움) | passable · portable |
| depth(명) | death(민감) · width | dent · width |

그대로 둔 것은 다음과 같다.
- Yankauer `Poole`·`Frazier`: 실제 다른 흡인 팁이지만 cue(「굵고 단단한 끝으로 입안 분비물을 빨아들이는 손잡이형 관」)가 갈라 준다.
- ready `reedy`: 드문 말이지만 품사가 맞다.
- routine `ritual`·`routing`: 명사로 맞다.
- side `sigh`·`slide`: 명사로 맞다.
- spasm `spam`·`stasis`: 명사로 맞다.
- chest `cheat`: 명사로도 쓰인다.

**참고 — v46 빈칸 오답 가운데 정답으로도 읽히는 것(B 몫, §10에 넘김).** 빈칸 126개를 모두 이어 읽었다.

| 문장 | 빈칸 오답 | 문제 | 대안 오답 |
|---|---|---|---|
| (중) 0.3 `…to check your ___.` (oxygen) | pulse | 손가락 클립(맥박산소측정기)은 맥박도 잰다. 정답이 둘이다 | weight |
| (중) 3.2 `I'll keep it ready ___ induction.` (throughout) | before · (약) after | `before`는 tagline 3 `before we induce`와 같아 맞는 말로 읽힌다. `after`(유도 뒤에도 준비해 둠)도 말이 된다 | despite · beneath |
| (중) 4.0 `Propofol is drawn up and ___.` (labeled) | capped | 주사기는 실제로 마개를 씌워 둔다 | frozen |
| (중) 10.1 `Phenylephrine is drawn up and ___.` (ready) | labeled · capped | 둘 다 맞는 말이다 | expired · spilled |
| (중) 11.4 `…supporting his ___.` (neck) | head | 자세를 잡을 때 머리를 받치는 것도 맞다 | knee |
| (중) 12.1 `___ pressure is within the safe range.` (Cuff) | Airway · Circuit | 기도 압력과 회로 압력도 「안전 범위」로 말한다 | Wrist · Knee |
| (중) 14.3 `…the ___ is our backup plan.` (LMA) | bag | 마스크 환기도 실제 백업 단계다(F5 Plan C) | tray |
| (중) 16.0 `Suctioning the ___ deeply…` (airway) | tube | 삽관된 환자라면 튜브 흡인도 맞다 | chest |
| (중) 20.1 `…at the ___ of the bed now.` (head) | side | 윤상갑상막절개를 하는 외과의는 오히려 옆에 선다 | frame(지금 다른 오답 `foot`과 뜻이 겹치지 않게) |
| (중) 7.1 `…on your ___.` (cue) | mark | `on your mark`는 「신호하면」이라는 관용구다 | phone |
| (약) 2.4 `…the blade ___…` (size) | shape | 곡형·직형 블레이드 모양 확인도 맞다 | price |
| (약) 10.5 `…and ___ the pressure.` (recheck) | record | 혈압을 기록하는 것도 맞다 | reverse |
| (약) 13.1 `Ready with the ___ tube and blade.` (pediatric) | sterile · clean | 둘 다 맞는 말이다 | geriatric · bariatric |
| (약) 14.0 `…ready and ___.` (checked) | opened | 포장을 뜯어 둔 것도 맞다 | expired |
| (약) 11.5 `…I'll ___ the pad again.` (adjust) | fold | 접은 수건 패드를 다시 접는 것도 맞다 | sign |
| (약) 13.3 `Let's have him ___ the balloon on the mask.` (blow up) | squeeze | 풍선(저장백)을 쥐어 짜게 하는 것도 아이와 하는 놀이로 말이 된다 | fold |
| (약) 19.2 `…come up ___.` (quickly) | fully | 「충분히 회복되지 않으면」도 말이 된다 | (K8 결과에 따라 B가 새로) |

---

## 8. 기계적 전수 확인 결과

- **검사기 함수 직접 호출**(`_vcheck.py`): 단어 172, 문장 126, 뉘앙스 63, order 21 — 지적 0건.
- **pair**: 이 주제에는 pair 카드가 없다(전 조합 확인 대상 없음).
- **chunks `/` 출력**: 126문장 전부를 눈으로 판정했다(`_checks.txt` B절).
  - 구 경계를 끊은 keyPhrase 20문장 → §9-3.
  - 비KP 5문장 → §5-1.
  - 구를 지키면 V8을 맞출 수 없어 그대로 두는 것: KP 5.0·6.1·9.0·15.0·20.1·20.2, 비KP 1.4·7.5 → §9-3 끝·§5-1.
- **distractorsEn 품사**: 172단어 전부를 봤다. 60단어가 다르다 → §7.
- **swap 이어 읽기**(before[0] + 선택지 + before[2]): 63줄 모두 문법이 맞다. 21장 모두 before가 빈 문자열이라 문장 전체를 바꾸는 카드다(`_checks.txt` E절).
- **decoyChips·오답 불쾌 조각**: `OFFENSIVE_CHIPS`에 걸린 것은 없다. 확장 목록으로 대 보니 decoy `chick`, dEn `hemp`·`bang`·`steamy`가 걸렸다 → W1~W4.
- **다른 경로로 정답을 만드는 chips 조합**: 0. **dKo 길이(1.25배·3자)**: 위반 0. **example이 문장에 없음**: 0.
- **같은 ko**: w-drawup·w-prep 한 쌍(W5). 거의 같은 것은 stay·beside(W6), (약) fast·quick(§5-3).
- **cue가 ko를 되풀이**: 강한 되풀이 16, 약한 되풀이 14 → W14.
- **위치 분포**: slider answerAt 0:7/1:7/2:7, context 어색한 장면 위치 7/7/7, swap 정답 위치 7/7/7이다. N5(slider 12 순서)를 받으면 slider가 0:7/1:8/2:6이 된다.
- **context word**: 21/21장에서 세 장면 모두 word가 들어 있다.
- **swap 정답의 words**: swap 1만 정답에 카드 words가 없다 → N2.
- **상황별 단어 수**: 9~21(3상황 9, 15상황 21). 고아 단어 0.
- **빈칸 오답 길이**: 개별 오답이 정답과 길이가 크게 다른 곳이 15문장 있다(`_checks.txt`의 `blankLEN`). W17(정답이 모든 오답과 다를 때만)은 통과한다. 참고로만 적는다.
- **학습자에게 보이는 저작 메모**: 문장 why 15곳에 「notes에 적음」 → §10.
- **3인칭 호칭**: CRNA 상황 11·12의 문장·뉘앙스·order는 상대를 「CRNA」로 부르고, `anesthesia`를 3인칭으로 쓰지 않는다. 주제 전체에서 `anesthesia`는 보호자에게 하는 context fix 하나(5)와 기록 장면 하나(17)에만 나온다. 둘 다 상대 앞에서 상대를 부르는 말이 아니다.
- **뉘앙스 청자와 persona**: 19상황은 slider cue·swap who의 청자가 persona.sub와 같다. 다른 곳은 둘이다. swap 13 who는 `순회간호사 → 아이`(마취과 의사 앞에서 아이에게 하는 말), swap 20 who는 `순회간호사 → 외과의`다. 둘 다 같은 장면 안의 다른 사람이라 그대로 둔다(참고).

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정

keyPhrase는 학습자(수술실 순회간호사)가 하는 말이다. tagline은 상대(persona)가 대화 화면에서 처음 하는 말이고, 서버 롤플레이 프롬프트에도 들어간다. 21상황마다 아래를 나란히 놓고 대조했다(`_reviewA_or-induction-airway_seed.txt`).
- 정본 seed(`nurse/topics/or.yaml`, `theme: or-induction-airway`, 읽기만)의 persona·tagline·brief·goals
- keyPhrase 셋과 order 첫 줄
- 뉘앙스 카드가 적은 청자

판정 기호:
- **(가)** keyPhrase가 상대의 목소리다.
- **(나)** tagline이 학습자 쪽 말이거나, persona(말투·성격)가 학습자를 묘사한다.
- **(다)** tagline이 학습자가 이어서 할 말을 먼저 한다.
- **요청 없음**: keyPhrase가 마취과 몫의 일을 하는데 tagline이 그 일을 요청하지 않았다.
- **✓** 고칠 것이 없다.

personality·speakingStyle은 21상황 모두 상대를 묘사한다(환자는 「긴장했으나 협조적」·「조용히 따른다」, 의료진은 「지시한다」·「요청한다」·「확인한다」 계열). 학습자를 묘사하는 persona는 없다.

| 상황 | persona(상대) · speakingStyle | tagline의 목소리 | keyPhrase(X.0~X.2) | order 첫 줄 | 판정 |
|---|---|---|---|---|---|
| 0 유도 전 모니터 부착 | 55세 여성 환자 · `조용히 따른다` | **간호사가 환자에게 하는 설명**(`We're placing a few monitors on you…`) | 스티커·커프·안심 | 0.0 | **(나)** |
| 1 사전 산소화 보조 | 62세 남성 환자 · `지시를 따르려 애쓴다` | **간호사가 환자에게 하는 안내**(`Just breathe normally through the mask for me…`) | 호흡 안내·이유·칭찬 | 1.0 | **(나)** |
| 2 삽관 기구 준비 | 마취과 의사 · `필요 물품을 지정한다` | 앞부분은 지시다. 뒷부분 `what size ET tube do you want for him?`은 **학습자의 질문 2.1을 상대가 거꾸로** 간호사에게 묻는 꼴이고, 말투와도 맞지 않는다 | 2.0 보고 · 2.1 질문 · 2.2 보고 | 2.0 | **(나)** |
| 3 흡인기 준비 | 마취과 의사 · `준비를 지시한다` | 지시 → 3.0~3.2 보고 | 보고 | 3.3 | ✓ |
| 4 유도 약물 확인 | 마취과 의사 · `복창을 요청한다` | 복창 요청 → 4.1 복창 | 4.0 수동 보고(K1) · 4.1 · 4.2 | 4.0 | ✓ |
| 5 삽관 후 위치 확인 | 마취과 의사 · `단계별로 확인한다` | 확인 방법 지시 → 5.0·5.1 결과 보고 | 5.2는 K4 | 5.4 | ✓ |
| 6 RSI 윤상연골 압박 | 마취과 의사 · `타이밍을 짚어 지시한다` | 지시 → 신호에 따른 압박 | ✓ | 6.0 | ✓ |
| 7 흡인 위험 환자 유도 | 마취과 의사 · `위험을 짚어 지시한다` | 지시 → 흡인기·압박·튜브 준비 | ✓ (7.3은 S1) | 7.3 변형 | ✓ |
| 8 마스크 환기 보조 | 마취과 의사 · `도움을 구체적으로 요청한다` | 요청 → 8.0 양손 밀착 | 8.2는 K5 · 8.3은 받아서 되풀이 | 8.3 | ✓ **「§9-1-2에서 바뀜」** |
| 9 삽관 재시도 준비 | 마취과 의사 · `다음 단계를 지시한다` | 지시 → 9.0 자세. 9.1 비디오 후두경은 tagline에 없지만, slider 9가 「건네며 준비됐다고 알림」을 정답으로 가르치는 꼴이다(K16) | 9.2는 K6 | 9.3 | ✓ **「§9-1-2에서 바뀜」** |
| 10 유도 중 저혈압 대응 | 마취과 의사 · `대응을 지시한다` | 앞부분은 10.3이 받아 되풀이하는 관찰이다. 뒷부분 `I may need a vasopressor`는 비KP 10.4와 같은 상대의 말이다. 10.1 페닐레프린·10.2 매분 측정은 요청되지 않았다 | 10.1(K2) · 10.2(K17) | 10.3 | **요청 없음** **「§9-1-2에서 바뀜」** |
| 11 기도 확보 자세 보조 | CRNA · `자세를 함께 맞춘다` | 요청 → 패드·높이 보고 | ✓ | 11.0 | ✓ |
| 12 튜브 고정·커프 확인 | CRNA · `수치로 확인한다` | 지시(22) → 12.0 복창 · 12.1 커프 보고 | ✓ (12.3은 S3) | 12.3 | ✓ |
| 13 소아 유도 보조 | 마취과 의사 · `차분하게 협응한다` | 요청 → 13.0 부드럽게 잡기 | ✓ (13.4는 S4) | 13.4 | ✓ |
| 14 후두마스크 대안 준비 | 마취과 의사 · `백업 계획을 지시한다` | 지시 → LMA 준비 보고(14.3은 받아서 되풀이) | ✓ | 14.3 | ✓ **「§9-1-2에서 바뀜」** |
| 15 삽관 실패 저산소 | 마취과 의사 · `긴박하게 지시한다` | 지시(`call for help`) → 15.0 호출 | 15.1은 K7 · 15.2는 K12 | 15.3 | ✓ **「§9-1-2에서 바뀜」** |
| 16 흡인 발생 대응 | 마취과 의사 · `짧게 지시한다` | 지시 → 16.0 흡인 · 16.1 고개 돌리기 | ✓ (뉘앙스 N1·N4) | 16.3 | ✓ **「§9-1-2에서 바뀜」** |
| 17 유도 중 아나필락시스 | 마취과 의사 · `긴박하게 지시한다` | 지시(`get epinephrine and stop the agent`) → 17.0·17.1 | 17.0은 K11 | 17.4 | ✓ **「§9-1-2에서 바뀜」** |
| 18 후두경련 발생 | 마취과 의사 · `긴박하게 지시한다` | 지시(`positive pressure and jaw thrust, and draw up succinylcholine`) → 18.0·18.1. **18.2 산소 100%는 요청되지 않았다** | 18.0(K10) · 18.1(K3) · 18.2(K9) | 18.3 | **요청 없음** **「§9-1-2에서 바뀜」** |
| 19 산소포화도 급강하 | 마취과 의사 · `긴박하게 지시한다` | 지시 → 19.0 백 환기 · 19.1 확인 | 19.2는 K8 | 19.3 | ✓ **「§9-1-2에서 바뀜」** |
| 20 외과적 기도 준비 | 마취과 의사 · `위기 지시를 내린다` | 지시 → 20.0 키트 · 20.1 외과의 · 20.2 호출. `the surgeon scrubbed in`은 손을 씻고 가운을 입을 시간을 기다리는 말이라 CICO 장면과 맞지 않는다(F5: 외과의가 바로 오지 못할 수 있어 마취과 의사가 할 수 있어야 함) | 20.1은 K13 | 20.3 | **(약)** **「§9-1-2에서 바뀜」** |

**(다) 판정의 기준.** X.3이 tagline과 같은 말로 시작하는 상황은 9곳이다(8·9·10·14·15·16·17·19·20). **「§9-1-2에서 바뀜」**
- 이 X.3은 모두 상대가 방금 한 말을 받아 되풀이하는 확인 말(closed loop)로 짜였다. 위기에서 상황을 복창하는 것은 맞는 말이다. 그래서 이것만으로는 (다)로 보지 않았다. 저작 메모 A는 이 상황들을 한 묶음으로 지적했다. 이 검토는 9곳 모두에 같은 기준을 적용했다.
- 이 기준으로 (다)인 상황은 없다. **「§9-1-2에서 바뀜」**
- 10을 고치는 이유는 둘이다. 첫째, keyPhrase 10.1(페닐레프린)·10.2(매분 측정)를 아무도 요청하지 않았다. 둘째, tagline 뒷부분 `I may need a vasopressor`가 비KP 10.4와 같은 문자열이라 학습자 문장이 상대의 목소리가 된다(S2).

**새 tagline의 원칙:**
- 새 수치나 새 임상 사실을 넣지 않는다.
- 학습자의 보고·판단을 먼저 말하지 않는다.
- 환자(0·1)는 긴장한 환자가 실제로 하는 질문으로 하고, keyPhrase가 그 질문의 답이 되게 한다.
- 마취과 의사는 keyPhrase가 하는 일을 **요청**하게 한다. 그래서 수동 보고(10.1)와 설정 변경(18.2)이 요청에 따르는 말이 된다(묶음 9 기준, F11).

제안 tagline 6개를 같은 상황의 빈칸 오답·swap 오답·slider 오답·distractorsKo와 나란히 놓고 봤다(`_reviewA_or-induction-airway_tagwrong.py` → `.txt`). **새 tagline 때문에 오답이 맞는 말이 되어 정답이 둘이 되는 곳은 없다.**
- 10의 swap 오답 `His pressure is low, so I'm starting the vasopressor.`는 새 tagline이 「준비」만 요청하므로 여전히 틀린다.
- 18의 swap 오답 `I'm drawing up succinylcholine and I'll give it myself.`는 앞 절이 요청된 일이 되지만, 뒤 절(직접 투여)이 틀린 이유로 남는다.
- 2의 slider 오답 둘(블레이드를 재촉하거나 얼버무림)은 그대로 틀린다.

| 상황 | 현재 tagline | 문제 | 제안 tagline | 권고 | 이어짐 |
|---|---|---|---|---|---|
| 0 | `We're placing a few monitors on you before you drift off — you'll just feel some little stickers.` | 간호사가 환자에게 할 말이다. KP 0.0과 내용이 겹친다 | `What are all these stickers for? Is something wrong with my heart?` | 중 | 0.0 `These stickers let us watch your heart and breathing.`이 질문에 답하고, 0.2 `You're doing great — this is all routine.`이 걱정을 받는다. slider 0 오답 `It's nothing at all, so there's no need to worry.`는 여전히 지킬 수 없는 안심이라 틀린다 |
| 1 | `Just breathe normally through the mask for me — this oxygen keeps you safe while you fall asleep.` | 간호사가 환자에게 할 말이다. KP 1.0·1.1과 내용이 겹친다 | `Do I really need this mask? It feels like I can't get enough air.` | 중 | 1.1 `This builds up your oxygen before we start.`가 「왜」에 답하고, 1.0이 호흡을 이끈다. swap 1 오답 `Please stop asking and just breathe.`가 이 질문에 대한 나쁜 답으로 더 자연스러워진다 |
| 2 | `Let's have the blade, tube, and stylet ready — what size ET tube do you want for him?` | 뒷부분이 2.1을 거꾸로 묻는다. speakingStyle `필요 물품을 지정한다`와도 맞지 않는다 | `Let's get the blade, tube, and stylet ready before we put him to sleep.` | 중 | 2.0 보고 → 2.1 `Which tube size and blade would you like?`(학습자가 묻기) → 2.2 순서가 자연스럽다. slider 2 cue(「마취과 의사에게 블레이드 규격을 어떻게 물을까?」)와도 맞는다 |
| 10 | `His pressure dropped after induction — let's give fluids and I may need a vasopressor.` | 10.1·10.2가 요청되지 않았다. 10.4가 tagline의 일부다(상대의 말) | `Watch his pressure after induction — if it drops, open the fluids and have phenylephrine ready.` | 중 | 10.3(떨어졌다고 알림) → 10.2(재고 있음) → 10.0(수액) → 10.1(페닐레프린 준비 보고) → S2(쓸지 묻기). brief·goals는 그대로 맞다 |
| 18 | `He's laryngospasming — positive pressure and jaw thrust, and draw up succinylcholine now.` | 18.2(산소 100%)가 요청되지 않았다 | `He's laryngospasming — a hundred percent oxygen, positive pressure, jaw thrust, and draw up succinylcholine.` | 중 | 18.0·18.1·18.2가 모두 요청을 받아 하는 말이 된다. 100% 산소는 후두경련의 첫 처치다(F8). K9를 「질문 꼴로 바꾸기」로 고르면 이 seed 수정은 필요 없다 |
| 20 | `We can't intubate or ventilate — I need the cricothyrotomy kit open and the surgeon scrubbed in.` | `scrubbed in`은 위기 시간과 맞지 않는다. 20.1 `at the head of the bed`와도 어긋난다 | `We can't intubate or ventilate — open the cricothyrotomy kit and get the surgeon here now.` | 약 | 20.0(키트) → 20.2(호출) → 20.1(도착)로 이어진다 |

brief·goals·skills는 고칠 곳이 없다. 18 goals 「양압 환기를 지원한다」와 10 brief 「수액과 승압제를 준비해」는 새 tagline과 맞는다. persona는 바꾸지 않는다.

### 9-1-2. tagline과 order 첫 줄의 이어짐 — 다시 판정 (2026-12-22)

기준은 DECISIONS 2026-12-04의 문구다. 「tagline은 학습자의 첫 keyPhrase와 order 첫 줄로 이어져야 한다. 학습자가 이어서 묻거나 확인할 내용을 상대가 먼저 말하지 않는다.」 §9-1은 X.3을 「받아 되풀이하는 말」로 보고 ✓로 두었다. 그런데 order 첫 줄이 바로 그 X.3이라, 대화가 방금 들은 말을 되풀이하며 시작된다. 이 문구로는 결함이 맞다. **9상황 모두 (다)로 바꾼다. 같은 꼴인 18도 (다)다.**

가르는 선은 다음과 같다.
- **상황 서술**(혈압이 떨어졌다, 흡인됐다)을 상대가 먼저 하고 학습자가 같은 말을 하면 (다)다.
- **지시**(흡인해라, 키트를 열어라)에 학습자가 「하고 있다·준비됐다」로 답하면 (다)가 아니다. 상대 몫의 일은 요청이 있어야 보고할 수 있다(묶음 9, F11).

길은 둘이다. **(i)** tagline에서 상황 서술을 빼고 요청은 남긴다(seed라 오너 결정). **(ii)** tagline은 두고 X.3과 order 첫 줄을 다시 쓴다(keyPhrase가 아니라 바로 고칠 수 있다). 고르는 기준은 「그 상황 서술을 간호사가 말해도 되는가」다. 관찰(혈압·산소포화도)이면 (i), 진단·기도 실패 선언·상대만 아는 사정이면 (ii)를 권한다.

**판정**

| 상황 | tagline(지금) | X.0 / X.1 / X.2 | X.3 | order 첫 줄 | §9-1 → 새 판정 | 권고 |
|---|---|---|---|---|---|---|
| 8 | `I'm having trouble ventilating — give me a two-handed mask seal while I bag him.` | 양손 밀착 / jaw thrust / 구강 기도기 | `You're having trouble ventilating — let me help with the seal.` | X.3 | ✓ → **(다)** | (ii) |
| 9 | `First attempt failed — let's reposition, switch blades, and I'll try again on the next pass.` | 자세 / 비디오 후두경 / 백 환기 | `First attempt didn't work, so let's change something.` | X.3 | ✓ → **(다)** | (ii) |
| 10 | `His pressure dropped after induction — let's give fluids and I may need a vasopressor.` | 수액 / 페닐레프린 / 매분 측정 | `His pressure dropped right after induction.` | X.3 | 요청 없음 → **(다)+요청 없음** | (i) |
| 14 | `If the tube won't pass, I want an LMA ready as a backup — pull the right size for me.` | LMA 준비 / 커프 / 손에 건넴 | `If the tube can't pass, the LMA is our backup plan.` | X.3 | ✓ → **(다)** | (ii) |
| 15 | `I can't intubate and his sats are dropping — go to the difficult airway algorithm and call for help.` | 카트·지원 호출 / LMA / 외과의 | `Sats are dropping fast — we need help now.` | X.3 | ✓ → **(다)** | (i) |
| 16 | `He aspirated — turn him to the side, deep suction now, and let's protect that airway.` | 흡인 / 고개 돌림 / 고정 준비 | `He aspirated — I'm suctioning deep right now.` | X.3 | ✓ → **(다)** | (ii) |
| 17 | `He's crashing right after the drugs — this looks like anaphylaxis, get epinephrine and stop the agent.` | 약 중단 / 에피네프린·수액 / 호출 | `His pressure crashed right after the drugs.` | 17.4 `This looks like anaphylaxis to me.` | ✓ → **(다)** | (i)+order 첫 줄 |
| 18 | `He's laryngospasming — positive pressure and jaw thrust, and draw up succinylcholine now.` | 양압 / 석시닐콜린 / 산소 100% | `His airway is spasming, so I'm sealing tight.` | X.3 | 요청 없음 → **(다)+요청 없음** | (ii)+seed 18 |
| 19 | `His sats are dropping fast — bag him with a hundred percent oxygen and let's find the problem.` | 백 환기 / 확인 / 도움 요청 | `His oxygen is dropping and I don't know why yet.` | X.3 | ✓ → **(다)** | (i) |
| 20 | `We can't intubate or ventilate — I need the cricothyrotomy kit open and the surgeon scrubbed in.` | 키트 / 외과의 / 호출 | `We can't intubate and we can't ventilate him.` | X.3 | (약) → **(다)+(약)** | (ii)+seed 20 |

**두 길의 비교**

| 상황 | (i) tagline | (ii) X.3 = order 첫 줄 | 권하는 까닭 |
|---|---|---|---|
| 8 | `Give me a two-handed mask seal while I bag him.` | **`Let me help with the seal — tell me if you still have trouble ventilating.`** 「밀착을 도와드릴게요 — 그래도 환기가 잘 안 되면 말씀해 주세요.」 | **(ii).** 환기가 안 된다는 것은 백을 짜는 사람이 아는 일이다. slider 8 cue도 마취과 의사가 그렇게 말하는 장면이라 (i)이면 cue까지 고쳐야 한다 |
| 9 | `Let's reposition and switch blades — I'll try again on the next pass.` | **`Got it — I'll change the setup so the next attempt works better.`** 「알겠습니다 — 다음 시도가 더 잘되게 준비를 바꿀게요.」 | **(ii).** (i)로 실패를 빼도 `let's change something`이 「자세와 블레이드를 바꾸자」는 지시를 되풀이한다 |
| 10 | **`Watch his pressure after induction — if it drops, open the fluids and have phenylephrine ready.`**(§9-1 제안 그대로) | `I'm watching how far his pressure drops after induction.` | **(i).** 요청이 없던 10.1·10.2를 (ii)로는 풀 수 없다 |
| 14 | `Pull the right size LMA for me before we start.` | **`Which size LMA do you want if the tube can't pass?`** 「튜브가 안 들어가면 어떤 사이즈의 후두마스크를 쓰시겠어요?」 | **(ii).** (i)이면 예비 계획을 간호사가 정하는 말이 된다. 질문은 14.0과 slider 14 정답 `The LMA size you asked for…`로 이어진다 |
| 15 | **`I can't intubate — go to the difficult airway algorithm and call for help.`** | `Help is on the way — I'll call out his sats while they drop.` | **(i).** 산소포화도 하락은 간호사가 알릴 관찰이다. 요청 둘은 남아 15.0이 답이 된다. 15.3과 order는 그대로다 |
| 16 | `Turn him to the side, deep suction now, and let's protect that airway.` | **`I'm suctioning deep right now to get out what he aspirated.`** 「기도로 넘어간 걸 빼내려고 지금 깊이 흡인하고 있어요.」 | **(ii).** (i)이면 이유 없는 지시가 되고, 흡인이 일어났다는 판단을 간호사가 먼저 한다 |
| 17 | **`This looks like anaphylaxis — get epinephrine and stop the agent.`** | `Got it — his pressure crashed right after the drugs, so I'm calling for help.` | **(i).** 진단은 마취과에 남기고, 혈압 급락은 17.3이 근거로 보탠다. **order 첫 줄은 17.4에서 17.3으로 바꾼다** |
| 18 | `A hundred percent oxygen, positive pressure, jaw thrust — and draw up succinylcholine.` | **`I'm sealing tight — tell me when the airway spasm breaks.`** 「꽉 밀착시키고 있어요 — 기도 경련이 풀리면 말씀해 주세요.」 | **(ii).** (i)이면 간호사가 후두경련을 진단한다. slider 18 why가 월권이라고 가르치는 일이다 |
| 19 | **`Something's wrong — bag him with a hundred percent oxygen and let's find the problem.`** | `I'm still looking for why his oxygen is dropping.` | **(i).** 산소가 떨어진다는 첫 보고를 19.3이 하게 된다. 요청은 남아 19.0·19.1이 답이 된다. 19.3과 order는 그대로다 |
| 20 | `Open the cricothyrotomy kit and get the surgeon here now.` | **`Can't intubate, can't ventilate — I'll tell the whole team now.`** 「삽관 불가, 환기 불가 — 지금 팀 전체에 알릴게요.」 | **(ii).** (i)이면 삽관·환기 실패를 간호사가 선언한다(F4·F5). 짧게 복창하고 다음 행동(팀에 알림)을 보탠다. order 줄 2 호출로 이어진다 |

굵은 값이 권하는 값이다. 굵지 않은 (ii) 값(10·15·17·19)은 비교용이고 chunks를 확인하지 않았다.

**새 X.3의 chunks와 words**(V5·V8·V9, words가 문장에 나오는지, 고아 단어 0 확인)

| 문장 | chunks | words | B가 다시 볼 것 |
|---|---|---|---|
| 8.3 | `Let me help / with the seal / — tell me / if you still have / trouble ventilating / .` | 그대로 | 빈칸 `seal` 유지 가능. w-trouble·w-ventilate example |
| 9.3 | `Got it / — I'll change the setup / so the next attempt / works better / .` | 그대로 | 빈칸 `change` 오답 `finish`는 정답으로도 읽힌다 → 바꾼다. decoy `was close,`가 맞지 않는다. w-work·w-change example |
| 14.3 | `Which size LMA / do you want / if the tube / can't pass / ?` | w-tube·w-pass·w-lma·w-size(w-backup·w-plan 빠짐, 다른 문장에 남음) | decoy `usual size` 새로. 빈칸 `LMA` 유지 가능(오답 `bag`은 §7대로 `tray`). w-pass example |
| 16.3 | `I'm suctioning deep / right now / to get out / what he aspirated / .` | 그대로 | 빈칸 `suctioning` 유지 가능. w-aspirate example |
| 18.3 | `I'm sealing tight / — tell me / when the airway spasm / breaks / .` | 그대로 | 빈칸 정답 `spasming`이 사라져 새로. decoy `so I'm labeling` 새로. w-spasm example |
| 20.3 | `Can't intubate, / can't ventilate / — I'll tell / the whole team / now / .` | 그대로 | 빈칸 `intubate` 유지 가능. decoy `and we must` 새로. w-intubate example |

여섯 문장 모두 tag·icon·why·decoy·distractorsKo 둘을 새 문장에 맞춰 다시 쓴다. order는 줄 1의 en·ko·note와 why를 맞춘다. 8.3·9.3·14.3·16.3·18.3·20.3이 모두 줄 1이다.

**tagline을 바꾸는 상황에서 다시 볼 곳**

| 상황 | 문장·빈칸·오답 | order | 뉘앙스 |
|---|---|---|---|
| 10 | 10.4는 S2대로 바꾼다. 나머지는 그대로 | 줄 1 그대로. 줄 4는 §10대로 | slider·swap·context 그대로. swap 오답(승압제를 직접 시작)은 「준비」만 요청받았으므로 여전히 틀리다 |
| 15 | 그대로 | 그대로 | 그대로. slider cue 「산소포화도가 떨어지는 위기」는 장면 설명이라 부딪히지 않는다 |
| 17 | 17.4는 S7 그대로 쓸 수 있다(진단이 tagline에 남음). 17.4 빈칸 오답은 진단명이라 여전히 틀리다 | **줄 1을 17.3 `His pressure crashed right after the drugs.`로**(§10의 S7 문장 대신). why 「혈압이 급락했다고 알리고, 도움과 카트를 부르고, 에피네프린과 수액을 준비한 뒤, 요청받은 에피네프린을 건네요.」 | slider cue 「마취과 의사가 아나필락시스를 의심한다」와 맞다. swap은 N3대로 |
| 18 | 18.2·18.0·18.1 그대로 | 줄 1을 새 18.3으로. 줄 2 `With the seal tight, …`와 이어진다 | slider는 N8대로 cue만 |
| 19 | 그대로 | 그대로 | slider 오답 `Everything is probably fine…`은 새 tagline 뒤에도 틀리다 |
| 20 | 그대로 | 줄 1을 새 20.3으로 | 그대로 |

**이미 제안한 tagline 10·18·20 재확인**
- **10: 그대로 권한다.** `if it drops`는 조건이지 보고가 아니다. 떨어졌다는 첫 보고는 10.3이 한다.
- **18: tagline은 그대로 권하고 18.3을 바꾼다.** 처치를 한 번에 늘어놓는 것은 (다)가 아니다. 학습자가 묻거나 확인할 내용이 아니라 지시이고, 18.0~18.2는 그 지시에 「하고 있다·준비됐다」로 답한다. 산소와 약은 마취과 몫이라 요청을 빼면 묶음 9 기준에 걸린다. (다)인 부분은 `He's laryngospasming`과 옛 18.3의 겹침뿐이다.
- **20: tagline은 그대로 권하고 20.3을 바꾼다.** 앞부분의 실패 선언은 마취과가 할 말이라 남긴다.

**오답 대조**(`_reviewA_or-induction-airway_912.py` → `.txt`): 새 값을 같은 상황의 swap·slider·context 오답, 빈칸 오답과 스크립트로 대 봤고, 새 문장의 decoy 겹침은 스크립트로, distractorsKo는 눈으로 봤다. tagline 때문에 정답이 둘이 되는 곳은 없다. 9.3 빈칸 `finish` 하나만 바꿔야 한다. 새 수치와 새 임상 사실은 넣지 않았다.

**확신이 낮은 것**
- 19 (i): `Something's wrong`은 막연하다. 모니터를 보는 마취과 의사가 산소포화도를 말하지 않는 것이 조금 어색하다.
- 17 (i): 17.4(S7)는 여전히 tagline의 진단을 받아 말한다. 첫 줄이 아니고 짧은 복창이라 두었다.
- 18: tagline 하나에 지시가 넷이라 길다. K9를 질문 꼴로 고르면 `a hundred percent oxygen`을 뺄 수 있다.
- 20.3: 짧은 복창이 남는다. 되풀이를 아주 없애려면 `I'll tell the whole team we can't intubate or ventilate.`로 쓸 수 있다.

**개수 변화:** seed를 고치는 상황은 6 → **9**(0·1·2·10·15·17·18·19·20)다. (다)는 0 → **10**이고, ✓는 15 → **8**(3·4·5·6·7·11·12·13)이다. 비keyPhrase 문장이 (중) 6건(8.3·9.3·14.3·16.3·18.3·20.3) 늘어 고칠 것은 51 → **57건**, (중)은 22 → **28건**이다.

### 9-2. keyPhrase 문장 결정

63문장을 모두 판정했다. **결정이 필요한 것은 18문장이다. 바꾸기를 권하는 것이 5문장(K4~K8, 모두 중)이고, 유지를 권하는 것이 13문장(K1~K3·K9~K18)이다.** 나머지 45문장은 ✓다.

판정 기준은 지난 오너 결정이다.
- 마취과 몫(처치 방향·기구 선택·튜브 깊이·기도 계획·약 투여)을 간호사가 정하는 말은 질문·요청·복창 꼴로 바꾼다.
- 위기에서 누구나 하는 말(알리기·멈추기·도움 요청)은 둔다. 다만 도움 요청을 조건부로 미루면 바꾼다.
- 상대가 요청한 일의 수동 보고는 둔다(묶음 9, F11). 요청이 없으면 seed에서 요청을 만들거나 질문 꼴로 바꾼다.
- 어색하기만 하면 유지한다.

대안은 모두 `_reviewA_or-induction-airway_alt.py`로 확인했다(→ `.txt`). 확인 항목은 V5·V8·V9, decoy 겹침, 원래 words가 새 문장에 그대로 나오는지, blank 정답이 남는지다. 바꾸기 대안 5개는 words를 모두 남겨 단어 카드가 바뀌지 않는다. example은 B가 옮긴다.

| K | 문장 | 현재 en | 문제 | 대안 en · chunks · words · ko | 권고 | 연쇄 영향 |
|---|---|---|---|---|---|---|
| K1 | 4.0 | `Propofol is drawn up and labeled.` | 미국 수술실에서는 마취 제공자가 자기 약을 뽑는 것이 통상이다(F7). 다만 tagline 4는 복창을 요청한다. 이 문장은 이중 확인 자리에서 주사기 상태를 알리는 수동 보고라, 누가 뽑았는지 말하지 않는다. 지금 ko 「붙였어요」는 간호사가 한 일로 읽힌다 | (고를 때) `The propofol syringe is labeled and ready.` · `The propofol syringe / is labeled / and ready / .` · words에서 w-drawup이 빠진다(10.1·18.1에 남음) · 「프로포폴 주사기는 라벨이 붙어 있고 준비됐어요」 | **유지(약)** | 유지하면 ko KO1, chunks §9-3, order 4 줄 1 ko. 고르면 w-drawup example 확인(B) |
| K2 | 10.1 | `Phenylephrine is drawn up and ready.` | tagline 10은 수액과 승압제를 말하지만 페닐레프린을 뽑아 달라고 요청하지 않는다. 요청 없는 수동 보고라 간호사가 승압제를 미리 고른 것처럼 읽힌다. why에 「누가 준비하는지는 notes에 적음」이 새어 있다 | (seed를 고치지 않을 때) `Do you want phenylephrine drawn up and ready?` · `Do you want / phenylephrine / drawn up / and ready / ?` · words 그대로 · 「페닐레프린을 뽑아서 준비해 둘까요?」 | **유지(중), seed 10 수정 조건** | 유지하면 seed 10 tagline(§9-1)이 페닐레프린 준비를 요청하게 고친다. ko KO2, chunks §9-3, why 누출 제거 |
| K3 | 18.1 | `Succinylcholine is drawn up and ready.` | 묶음 9 오너 결정으로 유지한다(F11). tagline 18이 `draw up succinylcholine now`로 요청한다. why에 「오너 결정으로 유지, 누가 준비하는지는 notes에 적음」이 새어 있다 | — | **유지(결정됨)** | chunks를 결정 값 `["Succinylcholine", "is drawn up", "and ready", "."]`으로. ko KO3, why 누출 제거, order 18 줄 3 ko 순서 |
| K4 | 5.2 | `Let's secure the tube at this depth.` | 튜브를 고정할 깊이는 기도 담당자가 정한다(F6). tagline 5는 위치 확인만 요청했다. `Let's`로 간호사가 고정을 정한다 | `Do you want the tube secured at this depth?` · `Do you want / the tube / secured / at this depth / ?` · words 그대로(w-secure·w-tube·w-depth) · 「이 깊이에서 튜브를 고정할까요?」 | **바꾸기(중)** | order 5 줄 4 `With that confirmed, let's secure…` → `With that confirmed, do you want the tube secured at this depth?`. why 새로(B). 빈칸 `depth`는 남는다 |
| K5 | 8.2 | `Let's add an oral airway if it's still tight.` | 구강 기도기를 넣을지는 마취과가 정한다. why도 「기구 선택은 마취과 판단이에요」라고 적으면서 문장은 간호사가 정한다. 정본 or-difficult-airway도 같은 자리를 질문으로 바꿨다(F12) | `Do you want an oral airway if it's still tight?` · `Do you want / an oral airway / if it's / still tight / ?` · words 그대로 · 「여전히 빡빡하면 구강 기도기를 넣을까요?」 | **바꾸기(중)** | order 8 줄 4. why 새로(B) |
| K6 | 9.2 | `Let's bag him back up before you try again.` | 재시도 사이에 산소화를 이어 가는 것은 지침과 맞다(F5). 그러나 환기는 마취과가 하는 일이고, `Let's`로 간호사가 순서를 정한다. 정본 or-difficult-airway의 `can we bag him?`과 같은 자리다(F12) | `Can we bag him back up before you try again?` · `Can we / bag him / back up / before you try again / ?` · words 그대로 · 「다시 시도하기 전에 백으로 산소부터 채울까요?」 | **바꾸기(중)** | order 9 줄 2. why 새로(B) |
| K7 | 15.1 | `Let's rescue with an LMA while you reoxygenate.` | 성문상 기구로 구조할지는 마취과의 기도 계획이다(F5 Plan B). why에 「기도 계획은 마취과 판단이라 notes에 적음」이 새어 있다 | `The LMA is ready if you want to rescue and reoxygenate with it.` · `The LMA is ready / if you want / to rescue and reoxygenate / with it / .` · words 그대로(rescue는 동사 그대로라 w-rescue ko 「구조하다」·cue와 맞음) · 「후두마스크로 구조해서 산소화하실 수 있게 준비해 뒀어요」 | **바꾸기(중)** | order 15 줄 4. why 새로(B). w-rescue example. slider 14·swap 14(LMA 준비 보고)와 같은 꼴이 된다 |
| K8 | 19.2 | `Calling for help if he doesn't come up quickly.` | [사실] 산소포화도가 급히 떨어지는 장면에서 도움 요청을 조건부로 미룬다. ASA 2022는 도움 요청을 첫 항목에 두고, DAS 2015는 「early」를 쓴다(F4·F5). 같은 상황 swap 19 정답 `Calling for help now, …`와도 부딪힌다. why에 「조건을 붙인 호출은 notes에 적음」이 새어 있다 | `Calling for help now in case he doesn't come up quickly.` · `Calling for help now / in case / he doesn't come up / quickly / .` · words 그대로(w-call·w-help·w-comeup·w-quick) · 「빨리 회복되지 않을 수 있으니 지금 도움을 부를게요」 | **바꾸기(중)** | why 새로, decoy `calm down`·빈칸 오답 `fully` 새로(B). **유지하면** swap 19와 부딪힘이 남는다. 그때는 swap 19 why에 「위기에서는 조건 없이 바로 부른다」를 더해도 KP와 반대로 가르치게 된다. 그래서 유지는 권하지 않는다 |
| K9 | 18.2 | `Increasing oxygen to one hundred percent.` | 100% 산소는 후두경련의 첫 처치다(F8). 그러나 tagline 18이 요청하지 않았고, 마취기 설정은 마취과 몫이다. why에 「산소 농도는 마취과 판단이라 notes에 적음」이 새어 있다 | (seed를 고치지 않을 때) `Should I increase oxygen to one hundred percent?` · `Should I increase / oxygen / to one hundred percent / ?` · words 그대로 · 「산소를 100퍼센트로 올릴까요?」 | **유지(약), seed 18 수정 조건** | 유지하면 seed 18 tagline(§9-1)이 100% 산소를 요청하게 고친다. chunks §9-3, why 누출 제거. 질문 꼴을 고르면 order 18 줄 2도 맞춘다 |
| K10 | 18.0 | `Applying positive pressure with a tight seal.` | tagline 18이 `positive pressure and jaw thrust`를 요청한다(F11). 후두경련의 처치는 꼭 맞는 마스크로 주는 CPAP이다(F8). 「양압」과 같은 방향이다 | — | **유지** | chunks §9-3. decoy `with a clean`은 chunks에 맞춰 B가 확인 |
| K11 | 17.0 | `Stopping the suspected agent immediately.` | tagline 17이 `stop the agent`를 요청하고, 의심 약 중단은 지침의 첫 단계다(F9). 위기에서 누구나 하는 「멈추기」다. 문제는 문장이 아니라 why의 누출 「약 중단은 마취과 판단이라 notes에 적음」이다. 이 말은 사실로도 틀렸다 | — | **유지** | why 누출 제거. swap 17을 N3대로 고친다(KP와 반대로 가르침) |
| K12 | 15.2 | `Surgeon is alerted for a possible surgical airway.` | 도움 요청은 누구나 한다. 외과의를 미리 부르는 것은 DAS Plan D 대비다(F5) | — | **유지** | chunks §9-3. decoy `for a simple`은 chunks에 맞춰 B가 확인 |
| K13 | 20.1 | `The surgeon is at the head of the bed now.` | (약) 머리맡은 마취과의 자리다. 윤상갑상막절개를 하는 사람은 목 옆에 선다. 「도착했다」는 뜻은 통한다 | (고를 때) `The surgeon is here at the side of the bed now.` · `The surgeon / is here / at the side of the bed / now / .` · words 그대로(w-surgeon·w-bed) · 「외과의가 지금 침대 옆에 와 있어요」 | **유지(약)** | 고르면 빈칸 `head` 새로, order 20 줄 4. 유지하면 빈칸 오답 `side`를 `frame`으로(§7) |
| K14 | 12.0 | `Securing the tube at twenty-two centimeters.` | tagline 12에서 CRNA가 정한 수치를 복창하는 말이다. 22 cm는 성인 기준(앞니 21–23 cm) 안에 있다(F6) | — | **유지** | chunks §9-3 |
| K15 | 2.1 | `Which tube size and blade would you like?` | 학습자가 마취과에게 묻는 말이라 맞다. 그런데 지금 tagline 2가 거꾸로 간호사에게 튜브 크기를 묻는다 | — | **유지, seed 2 수정 필요** | seed 2 tagline(§9-1)을 고치지 않으면 상대가 물은 것을 학습자가 되묻는 꼴이 된다 |
| K16 | 9.1 | `Here's the video laryngoscope for the next attempt.` | tagline 9는 `switch blades`만 말한다. 그러나 실패한 뒤 다음 시도에 비디오 후두경을 쓰는 것은 DAS의 권고다(F5). 건네는 말이라 선택은 마취과에게 남는다. slider 9도 같은 말을 정답으로 가르친다 | — | **유지(약)** | chunks §9-3 |
| K17 | 10.2 | `I'm cycling the blood pressure every minute.` | 지금 tagline 10은 혈압 측정을 요청하지 않는다. 새 tagline(§9-1)의 `Watch his pressure`가 요청이 된다. 혈압을 자주 재며 알리는 것은 slider 10·swap 10 정답과 같은 방향이다 | — | **유지, seed 10 수정과 함께** | 없음 |
| K18 | 12.1 | `Cuff pressure is within the safe range.` | 저작 메모가 수치를 넣지 않은 것을 물었다. 커프 압력 범위는 출처마다 다르다(F6). 수치 없이 「안전 범위」로 보고하는 것이 맞다. tagline 12가 커프 압력 확인을 요청한다 | — | **유지** | 빈칸 오답 `Airway`를 `Wrist`로(§7) |

**KP와 반대로 가르치는 뉘앙스(유지·바꾸기와 상관없이 고칠 것).**
- swap 17 ↔ K11 → N3
- slider 16·swap 16 ↔ KP 16.1 → N1·N4
- swap 19 ↔ K8 → K8을 바꾸면 풀린다
- (약) swap 8 why ↔ KP 8.1 → N7

### 9-3. keyPhrase chunks 구 경계(보고만)

모두 V5·V8·V9와 decoy 겹침을 함수로 확인했다(`_reviewA_or-induction-airway_chunks.py` → `.txt`). 18.1의 결정 chunks `Succinylcholine / is drawn up / and ready`와 같은 자르기(주어 / 동사구 / 보어)를 4.0·10.1·3.0·3.1·14.1에도 맞췄다. 9낱말 이상은 4조각이어야 해서(V8) 7.2·11.1·13.0·19.2는 조각 하나를 더 떼었다.

| 문장 | 현재 chunks | 끊긴 곳 | 대안 chunks |
|---|---|---|---|
| 1.2 | `You're breathing perfectly / — keep it / steady` | 동사구 `keep it steady` | `["You're breathing", "perfectly", "— keep it steady", "."]` |
| 2.2 | `Stylet and backup / are within / reach` | 전치사구 `within reach` | `["Stylet", "and backup", "are within reach", "."]` |
| 3.0 | `Suction is / on / and tested` | 주어와 동사 | `["Suction", "is on", "and tested", "."]` |
| 3.1 | `The Yankauer is / right here / within reach` | 주어와 동사 | `["The Yankauer", "is right here", "within reach", "."]` |
| 4.0 | `Propofol is / drawn up / and labeled` | 주어와 동사(18.1 결정과 맞춤) | `["Propofol", "is drawn up", "and labeled", "."]` |
| 7.0 | `Suction is on / and right / at my hand` | 전치사구 `right at my hand` | `["Suction", "is on", "and right at my hand", "."]` |
| 7.2 | `Tube / and backup / are prepped for / a fast intubation` | 전치사와 목적어 | `["Tube", "and backup", "are prepped", "for a fast intubation", "."]` |
| 9.1 | `Here's the video laryngoscope / for the next / attempt` | 명사구 `the next attempt` | `["Here's", "the video laryngoscope", "for the next attempt", "."]` |
| 10.1 | `Phenylephrine is / drawn up / and ready` | 주어와 동사(18.1 결정과 맞춤) | `["Phenylephrine", "is drawn up", "and ready", "."]` |
| 11.1 | `His ear / is now / level with / the sternal notch` | 전치사와 목적어 | `["His ear", "is now", "level", "with the sternal notch", "."]` |
| 12.0 | `Securing the tube / at twenty-two / centimeters` | 수치 `twenty-two centimeters` | `["Securing", "the tube", "at twenty-two centimeters", "."]` |
| 13.0 | `I'll hold / the mask gently / and keep him / calm` | 동사구 `keep him calm` | `["I'll hold", "the mask", "gently", "and keep him calm", "."]` |
| 13.2 | `Watching his breathing / as he goes / under` | 구동사 `goes under` | `["Watching", "his breathing", "as he goes under", "."]` |
| 14.1 | `Cuff is / tested / and lubricated` | 주어와 동사 | `["Cuff", "is tested", "and lubricated", "."]` |
| 15.2 | `Surgeon is alerted / for a possible / surgical airway` | 명사구 `a possible surgical airway` | `["Surgeon", "is alerted", "for a possible surgical airway", "."]` |
| 18.0 | `Applying positive pressure / with a tight / seal` | 명사구 `a tight seal` | `["Applying", "positive pressure", "with a tight seal", "."]` |
| 18.1 | `Succinylcholine is / drawn up / and ready` | 주어와 동사 | **결정 값** `["Succinylcholine", "is drawn up", "and ready", "."]` |
| 18.2 | `Increasing oxygen / to one hundred / percent` | 수치 `one hundred percent` | `["Increasing", "oxygen", "to one hundred percent", "."]` |
| 19.0 | `Bagging with / one hundred percent oxygen / now` | 전치사와 목적어 | `["Bagging", "with one hundred percent oxygen", "now", "."]` |
| 19.2 | `Calling for help / if he doesn't / come up / quickly` | 주어와 동사 | `["Calling", "for help", "if he doesn't come up", "quickly", "."]` (K8을 받으면 K8의 chunks) |

chunks를 바꾸면 decoy가 새 조각과 겹치지 않는지 B가 다시 본다. 함수 확인에서 지금 decoy 가운데 손볼 것은 셋이다. 18.0 `with a clean`과 15.2 `for a simple`은 새 조각과 길이·꼴이 달라 바로 티가 난다. B가 `with a loose seal`·`for a planned surgical airway`처럼 맞춘다. 19.2 `calm down`은 `if he calms down`으로 맞춘다.

**구를 지키면 V8을 맞출 수 없어 그대로 두는 KP**:
- 5.0 `I see / a good / end-tidal CO2 waveform`
- 6.1 `I'll hold steady / until you / tell me / to release`
- 9.0 `… / into a better / sniffing position`
- 15.0 `I'm calling for / the difficult / airway cart / and backup`
- 20.1 `… / at the head / of the bed / now`
- 20.2 `I'm calling / for all / available help`

8.2·9.2는 K5·K6을 받으면 새 chunks를 쓴다. 3.2·12.1·0.2는 지금 자르기가 구와 맞아 그대로 둔다.

---

## 10. B에게 넘길 것(참고)

- **문장이 바뀌어 v46 필드(tag·icon·why·decoy·distractorsKo 둘·blank)를 새로 쓸 곳:**
  - 비KP 17문장(S1~S17): 7.3·10.4·12.3·13.4·15.4·16.5·17.4·17.5·20.4·18.4·18.5·19.4·9.5·4.3·5.4·7.4·1.3.
  - blank 정답이 새 문장에 없어 다시 골라야 하는 곳: 12.3·17.5·18.5·4.3·5.4.
  - KP를 바꾸면 5.2·8.2·9.2·15.1·19.2(K4~K8)도 새로 쓴다. 대안을 고르면 4.0(K1)·10.1(K2)·18.2(K9)·20.1(K13)도 새로 쓴다.
- **학습자에게 보이는 why의 저작 메모 15곳(§2 9):** 7.3·10.1·10.4·12.3·13.4·15.1·15.4·17.0·17.5·18.1·18.2·18.4·18.5·19.2·20.4.
  - 문장이 바뀌는 곳은 새 why에서 없앤다.
  - 문장을 유지하는 곳은 「…notes에 적음」 문장만 뺀다. 10.1·17.0·18.1·18.2가 그렇고, K를 받지 않으면 15.1·19.2도 그렇다.
  - 17.0의 「약 중단은 마취과 판단」은 사실로도 틀렸다(F9). 빼고 「요청받은 대로 의심 약을 바로 멈춘다」는 뜻만 남긴다.
- **chunks만 바뀌는 곳:**
  - 비KP 2.5·3.5·4.5·14.3·19.3(§5-1).
  - KP 20문장(§9-3, 오너가 받을 때). 18.1은 결정 값이다.
  - decoy가 새 조각과 같아지지 않는지, 새 조각과 꼴이 맞는지 본다(18.0 `with a clean`, 15.2 `for a simple`, 19.2 `calm down`).
- **문장 ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳:** 4.0(KO1)·10.1(KO2)·18.1(KO3)·16.1(KO4)·10.0(KO5)·2.2(KO6)·8.1(KO7).
- **빈칸 오답 가운데 정답으로도 읽히는 것 17문장(§7 마지막 표):**
  - (중): 0.3·3.2·4.0·10.1·11.4·12.1·14.3·16.0·20.1·7.1.
  - (약): 2.4·10.5·13.1·14.0·11.5·13.3·19.2.
- **order 줄:**
  - **★ 18 줄 4** `Give me a second and the succinylcholine will be in.` → S10 새 문장 `Give me a second and the succinylcholine will be in your hand.` · ko 「잠깐만요, 석시닐콜린을 곧 손에 건네 드릴게요」 · why 「…부족할 때를 대비한 약을 준비한 뒤, 곧 손에 건넨다고 알려요」. 줄 3 ko는 KO3대로 「…석시닐콜린은 뽑아 두었고 바로 쓸 수 있어요」.
  - **★ 17 줄 4** `Epinephrine is going in now.` → S8 문장 `Here's the epinephrine you asked for.` · ko 「요청하신 에피네프린 여기 있어요」.
    - 줄 1 `This looks like anaphylaxis to me.` → S7 문장 `Understood — we're treating this as anaphylaxis.` **「§9-1-2에서 바뀜」**
    - why 「아나필락시스라는 판단을 받아 복창하고, 도움과 카트를 부르고, 에피네프린과 수액을 준비한 뒤, 요청받은 에피네프린을 건네요.」 **「§9-1-2에서 바뀜」**
  - (중) 12 줄 1 → S3 문장. 줄 2 `So I'm securing…` → `With that confirmed, I'm securing the tube at twenty-two centimeters.` · ko 「확인됐으니 튜브를 22센티미터에서 고정하고 있어요」. why 「눈금을 알리고 맞는지 확인받은 뒤 그 깊이에서 고정하고…」.
  - (중) 13 줄 1 → S4 문장 · ko 「엄마가 바로 옆에 있어도 될까요?」. why 「엄마가 곁에 있어도 되는지 묻고…」.
  - (중) 10 줄 4 → S2 문장. 줄 3 ko는 KO5대로. why 「…회복되지 않을 때를 대비해 승압제를 쓸지 물어요」.
  - (중) 16 줄 4 `The airway looks clear, so let's secure it.` → S6 새 문장 `The airway looks clear now — it's your call when to secure it.` · ko 「이제 기도가 깨끗해 보여요 — 고정할 때는 정해 주세요」. 줄 2 ko는 KO4대로. why 「…깨끗해 보이면 고정할 때를 마취과에 맡겨요」.
  - (중) K에 딸린 줄: 5 줄 4(K4), 8 줄 4(K5), 9 줄 2(K6), 15 줄 4(K7), K9를 질문 꼴로 고르면 18 줄 2. 값은 §9-2.
  - (약) 5 줄 1 → S15 문장 `I'll listen to both sides to help confirm placement.` why 「위치 확인을 돕겠다고 알리고…」.
  - (약) 7 줄 4 `That means I'll press cricoid the second the drugs go in.` → `That means I'll press cricoid the second you call for it.` · ko 「그러니 말씀하시는 순간 바로 윤상연골을 누를게요」. why 「…신호에 따른 윤상연골 압박을 준비하고 신호가 오면 누른다고 해요」.
  - (약) 1 줄 3 → S17 문장 · ko 「약이 들어가면 졸린 느낌이 시작될 거예요」. why 「…약이 들어가면 졸릴 거라는 느낌을 안내한 뒤…」.
  - (약) 4 줄 4 `Once these go in, he'll be asleep in seconds.` → `I'll stay with him while these go in.` · ko 「약이 들어가는 동안 곁에 있을게요」. why 「…약이 들어가는 동안 곁에 있겠다고 알려요」. 같은 의사에게 약효를 예고하는 말을 뺀다.
  - (약) 20 줄 4 `With the kit open, the surgeon is at the head of the bed now.` — 키트가 열린 것이 외과의가 온 이유처럼 읽힌다 → `Help is here — the surgeon is at the head of the bed now.` · ko 「도움이 왔어요 — 외과의가 지금 침대 머리맡에 있어요」(K13 대안을 고르면 `at the side of the bed`).
  - ko만: 9 줄 3 「그를 위해 머리를…」 → 「다음 시도를 위해 머리를…」(`for that`을 「그 사람을 위해」로 옮긴 직역).
- **둘 다 사실문인 오답 23문장(저작 B 메모):**
  - B 검토 몫이다. 이번 교체로 7.3·17.4·17.5·20.4는 오답을 새로 쓴다.
  - 6.3·8.4·11.3·19.1은 세부 하나를 바꾼 번역 오답으로 쓸 수 있다. 15곳 이하로 줄이기를 권한다.
- **단어 example(W15):** 대안을 받으면 따라 바뀐다. 7.4를 바꾸면 w-drug의 example은 17.3으로 옮긴다.
- **같은 상황 안의 겹침(W 반복 검사):** 대안을 고를 때 같은 상황의 다른 문장·뉘앙스와 겹치지 않게 골랐다. 남은 가까운 쌍은 아래와 같다. B가 W 반복 규칙에 걸리는지만 확인한다.
  - 새 swap 17 정답 `Stopping the suspected drug now — …`와 KP 17.0: 같은 일(의심 약 중단)이다. 카드가 KP를 바르게 가르치게 하려는 의도다.
  - 새 swap 16 정답 `Suction is going and his head is to the side — …`와 KP 16.0·16.1: 같은 일을 상태 보고 꼴로 썼다.
  - 새 18.4(건넴)와 KP 18.1(준비됨), 새 17.5(건넴)와 KP 17.1(준비됨): 하는 일이 다르다.
  - 새 swap 1 정답(잠든 뒤에도 지켜봄)과 비KP 1.5(잠들 때까지 곁에 있음): 때가 다르다.
  - 새 16.5는 KP 16.2와 겹치지 않게 `ready`를 쓰지 않았다.
---

## 11. 종합

유도·기도 관리의 큰 흐름은 지침과 맞게 가르친다.
- 모니터 부착, 사전 산소화, 기구·흡인기 준비, 약물 이중 확인(복창).
- 이산화탄소 파형과 양측 호흡음으로 위치 확인, 신호에 맞춘 윤상연골 압박.
- 어려운 기도에서 도움·카트·외과의 호출, LMA 대비, 외과적 기도 키트.
- 후두경련의 jaw thrust·양압, 아나필락시스에서 의심 약 중단.

원문과 대조한 사실(F1~F12) 가운데 문장이 틀린 곳은 적다. 문제는 대부분 **간호사가 마취과의 몫을 하는 말**과 **같은 상황 안에서 서로 어긋나는 가르침**이다.
- **간호사가 약을 넣는다**(18.4 석시닐콜린, 17.5 에피네프린, ★). 18.4는 같은 상황 swap 18이 월권이라고 가르치는 바로 그 일이다.
- **뉘앙스가 KP·tagline과 반대로 가르친다.** swap 17은 요청받은 의심 약 중단을 월권으로 가르치고([사실]), slider 16·swap 16은 요청받은 체위 변경을 월권이나 되묻기로 가르친다(★).
- **학습자에게 보이는 why 15곳에 저작 메모가 새어 있다.**
- **도움 요청을 조건부로 미루는 KP 19.2**([사실], 사용자 결정 K8).
- **seed 6상황**: 0·1은 tagline이 간호사의 말이고, 2는 질문의 방향이 뒤집혔다. 10은 요청이 없고 비KP 10.4가 상대의 말이다. 18은 요청이 없고, 20은 (약) 시간이 맞지 않는다. **「§9-1-2에서 바뀜」**

그 밖에 고칠 것은 다음과 같다.
- 불쾌한 조각·오답 4개(chick, 중 hemp·bang, 약 steamy).
- 은행 안 같은 ko 1쌍과 거의 같은 ko 1쌍.
- ko를 되풀이한 cue 16개.
- (약) context 3장의 어색한 장면이 위기에 낱말 정의를 늘어놓는 말이라 너무 쉽게 골라진다.

★ 항목과 [안전]·[사실]·[범위] 항목을 고치고, §9의 사용자 결정(K4~K8, seed 0·1·2·10·18·20, chunks)을 반영한다. 그다음 다시 검사를 통과하면 내보내도 된다. **「§9-1-2에서 바뀜」**

**개수:** 고칠 것 **51건** = 단어 14(W1~W14) · 뉘앙스 7(N1~N5·N7·N8) · context 4(C1~C4) · swap ko 2(SK1·SK2) · 문장 17(S1~S17) · KP ko 7(KO1~KO7). **「§9-1-2에서 바뀜」**
- **★ 9건:** W1 · W5 · N1 · N2 · N3 · N4 · S8 · S10 · S11.
- **안전·사실 5건:** [안전] 1(S10) · [사실] 4(N3 · C4 · S1 · S11). [범위]까지 넣으면 13건이다([범위] 10: S1~S10).
- **(중) 22건:** W2 · W3 · W6 · W7 · W8 · W9 · W10 · W14 · N5 · S1~S7 · S9 · S12 · KO2~KO5. **「§9-1-2에서 바뀜」**
- **(약) 20건:** W4 · W11 · W12 · W13 · N7 · N8 · C1~C4 · SK1 · SK2 · S13~S17 · KO1 · KO6 · KO7.
- 딸린 것 2건(개수에 넣지 않음): W15(example 갱신) · N6(swap 19, K8에 딸림).
- B에게 넘길 것은 개수에 넣지 않았다(§10). order 줄(★ 2, 중 5, 약 5), why 누출 15곳, 빈칸 오답 17문장, 비KP chunks 5문장이 그렇다.

**이와 별도로 사용자 결정:**
- **KP 63문장:** 결정이 필요한 것은 18문장이다. 나머지 45문장은 ✓다.
  - 바꾸기 5건(모두 중): K4 5.2 · K5 8.2 · K6 9.2 · K7 15.1 · K8 19.2([사실]).
  - 유지 13건: K1 4.0(약) · K2 10.1(seed 10 조건) · K3 18.1(결정됨) · K9 18.2(약, seed 18 조건) · K10 18.0 · K11 17.0 · K12 15.2 · K13 20.1(약) · K14 12.0 · K15 2.1(seed 2 필요) · K16 9.1(약) · K17 10.2(seed 10과 함께) · K18 12.1.
- **seed 21상황:** 6상황을 고친다. **「§9-1-2에서 바뀜」**
  - 0·1·2는 (나)다. 10·18은 요청이 없다(10은 비KP 10.4가 tagline의 일부이기도 하다). 20은 (약)이다.
  - (가)·(다)는 없다. 15상황은 ✓다. **「§9-1-2에서 바뀜」**
  - persona는 바꾸지 않는다. brief·goals도 바꾸지 않는다.
- **KP chunks 구 경계 20건**(§9-3, 그중 18.1은 결정 값). 구를 지키면 V8을 맞출 수 없어 그대로 두는 KP는 6건이다.
