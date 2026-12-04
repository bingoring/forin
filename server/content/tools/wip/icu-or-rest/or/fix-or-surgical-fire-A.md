# or-surgical-fire — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-surgical-fire.yaml`(A·B 합본). 단어 162(base 176에서 14개 삭제), 상황 21(문장 105, keyPhrase 63), 뉘앙스 63(slider 21 · context 21 · swap 21 · pair 0 · reel 0).
검사기는 이미 통과했다(keyPhrase 63/63, 변경 목록 50건). 아래에는 기계가 보지 못하는 것만 적었다. 대상 파일·정본·`in-or-surgical-fire.json`은 수정하지 않았다. 확인용 스크립트는 `_reviewA_or-surgical-fire_*.py`(덤프·뉘앙스 보기·기계 확인·대안 검증)로만 만들었고, 출력은 같은 이름의 `.txt`에 있다.

표시:
- **[안전]** 학습자가 그대로 따라 하면 실무에서 문제가 되는 것.
- **[범위]** 간호사 업무 범위 밖. 산소 농도 조절, 기관 튜브 제거, 기도 재확보, 삽관 결정은 마취과 의사가 한다. 간호사는 위험을 말하고, 확인을 요청하고, 소화를 돕는다.
- **[사실]** 지침 원문과 다른 것.
- **★** 꼭 바꿀 것. **(약)** 바꾸면 좋지만 두어도 학습이 틀어지지 않는 것.

문장의 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓴다**. 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`와 order 줄도 함께 맞춘다.

## 0. 판정 기준과 원문 대조(조회일 2026-12-04)

확인 수준:
- **원문 확인** 지침 원문(PDF·웹)을 직접 읽었다.
- **2차 자료** 기관 요약·기사·검색 결과 요약으로만 확인했다(AORN 지침 본문은 유료라 공개 기사만 봤고, FDA 원문 페이지는 404였다).
- **확인 못 함** 근거를 찾지 못했다. **오류로 단정하지 않고**, 유지하거나 B에게 확인을 넘긴다.

| # | 사실 | 판정에 쓴 내용 | 출처(URL) | 확인 수준 |
|---|---|---|---|---|
| F1 | ASA 실무 권고의 판과 고위험 정의 | **2013 개정판(Anesthesiology 2013;118:271–90)이 최신**이다. 2024년 이후 개정판은 검색에서 나오지 않았다(Guideline Central은 2023-06-22 갱신으로 표시). 고위험 수술은 **발화원이 산화제가 많은 공기(산소·아산화질소) 가까이 오는 수술**이다. 예시는 편도절제, 기관절개, 후두 유두종, 눈 수술, 천공술, 머리·목·얼굴 병변 제거다. | https://www.asahq.org/~/media/sites/asahq/files/public/resources/standards-guidelines/practice-advisory-for-the-prevention-and-management-of-operating-room-fires.pdf (PDF를 텍스트로 뽑아 읽음) · https://pubmed.ncbi.nlm.nih.gov/23287706/ · https://guidelinecentral.com/guideline/8838 | 원문 확인(최신판 여부는 2차) |
| F2 | ASA 예방 | ① 모든 수술: 인화성 소독제는 **드레이프를 덮기 전에 말린다**. 드레이프는 **산소가 아래에 고이거나 수술 부위로 흐르지 않게** 배치한다. 발화원 근처 거즈는 적신다. ② 고위험 수술: 팀이 계획과 역할을 합의한다. 발화원을 쓰기 전에 **쓰겠다고 알린다**. **산소는 저산소를 피할 최소로 낮추고 잠시 기다린다**(알고리즘 각주 "e.g., 1-3 min", 본문 "a few minutes"). FiO2는 **임상적으로 가능한 만큼 낮게, 산소포화도를 보며** 조절한다(마취과). 산소가 고이는 것은 **공기 주입이나 흡인으로 수술 필드를 scavenge해** 줄일 수 있다. 레이저 수술에는 레이저 저항 튜브를 쓴다. 집도의는 발화원을 쓰기 전에 마취과에 알린다. | 같은 PDF 5~7쪽, 그림 1(Operating Room Fires Algorithm) | 원문 확인 |
| F3 | ASA 기도 화재 | 가능한 한 빨리 ① **기관 튜브 제거** ② **모든 기도 가스 흐름 중단** ③ 기도에서 타는 물질 제거 ④ **생리식염수나 물을 환자의 기도에 붓기**. 각주: 튜브 제거와 가스 중단(Y자 연결부에서 회로 분리)을 동시에 하는 것이 이상적이다. 다만 서로 기다리느라 늦어지면 안 된다. 불이 꺼진 뒤에는 **마스크로 환기를 다시 확보**(보충 산소 피하기), **튜브를 살펴 조각이 남았는지 확인**, 기관지경 고려, 상태 평가와 계획 순서다. | 같은 PDF 8~9쪽 | 원문 확인 |
| F4 | ASA 기도 밖 화재·확산 | ① 기도 가스 중단(전문가는 동의, 회원은 중립) ② **드레이프와 타는 물질을 모두 환자에게서 치움** ③ **생리식염수·물·덮기로 끔**. 처음에 안 꺼지면 **CO2 소화기**를 쓴다. 그래도 타면 **경보 → 대피 → 문 닫기 → 방 의료가스 공급 차단(대피 뒤)** 순서다. 불이 확실하면 **즉시 알리고 수술을 멈춘다**. 정해진 일은 **서로 기다리지 않고** 바로 한다. 기도 밖 화재 뒤 삽관하지 않은 환자는 **흡입 손상을 평가**한다. | 같은 PDF 8~9쪽 | 원문 확인 |
| F5 | TJC 경보 SEA 68(2023-10-18, 2003년판 대체) | 화재 위험 평가 질문은 넷이다. 알코올 소독제를 쓰는가 / 개방 산소·아산화질소를 쓰거나 **수술 부위가 검상돌기보다 위(예: head, neck, chest)·구인두인가** / 전기소작·레이저·광원을 쓰는가 / 다른 발화원을 쓰는가. 점수로 고·중·저를 나눈다. 그 밖에 다음을 권한다. ① 국소 산소는 **가능하면 30% 미만** ② 두경부·상흉부 수술은 소작 전 **적어도 1분** 산소를 끊거나 최소로 줄인다 ③ 쓰지 않는 소작기는 **비전도성 holster**에 둔다 ④ 개방 산소를 쓰면 머리 쪽 드레이프를 **산소가 자유롭게 흘러 고이지 않게** 배치한다 ⑤ "**the anesthesiologist bears primary responsibility for halting an airway fire by stopping the flow of oxygen**" ⑥ 위험이나 불의 징후를 보면 **팀 누구나 즉시 말한다**. | https://digitalassets.jointcommission.org/api/public/content/dc76118bcbf649c2851f38d3ebf276d7 (PDF 텍스트 추출. 머리말은 Issue 68, 바닥글은 Issue 67로 찍힘) | 원문 확인 |
| F6 | FDA 권고(2018-05-29) | 수술마다 화재 위험을 평가한다. 산소는 최소 농도로 적정하고, **30%를 넘게** 줘야 하면 다른 방법을 고려한다. 발화원은 **환자 몸이나 드레이프 위가 아닌 정해진 곳**에 둔다. **소독제가 마를 시간을 주고 고이지 않게** 하며, 드레이프 전에 고인 곳이 없는지 본다. 불이 나면 발화원과 가스 흐름을 멈추고, 식염수·물·CO2 소화기로 끈다. **기도 화재는 회로를 분리하고 튜브를 뺀다.** | FDA 원문 페이지는 404. PSQH 기사(2018-06-06) https://psqh.com/news/fda-issues-recommendations-to-prevent-surgical-fires · AHA(2018-06-01) https://www.aha.org/news/headline/2018-06-01-fda-issues-recommendations-reduce-surgical-fires | 2차 자료 |
| F7 | AORN(2023) | 세 질문(알코올 소독제 / 개방 산소이고 머리·목·가슴·구인두 / 발화원)과 대응을 짝짓는다. 소독제는 **완전히 마르게** 하고 **고인 것은 흡수해 없앤다**. 드레이프는 **산소가 흘러 고이지 않게** 한다. 발화원을 쓰기 전에 **마취과에 알린다**. **안전 holster**를 쓴다. **물·식염수와 소화기를 준비**한다. 숫자로 된 건조 시간은 없다. 2009 Silverstein 점수(검상돌기 위 절개·개방 산소·발화원에 1점씩, 3점이면 고위험)는 2009년 기사로만 봤다. | https://aorn.org/article/3-risks-for-fire-in-the-or-interventions-you-need · https://www.aorn.org/outpatient-surgery/article/2009-October-fire-risk-assessment-a-score-for-patient-safety | 2차 자료(AORN 지침 본문 확인 못 함) |
| F8 | 드레이프를 텐트처럼 세우기 | FDA 발표 자료 "Tent drapes to allow anesthesia gases to dissipate"는 검색 요약으로만 봤다. TJC·ASA·AORN은 "산소가 자유롭게 흘러 고이지 않게 배치"라고만 쓴다. → **텐트로 세우는 것은 권장 쪽**이다. 텐트 모양을 **산소를 가두는 결함**으로 가르치는 근거는 찾지 못했다. | 검색 요약(FDA 발표 자료, 원문 미열람) · F5 · F2 · F7 | 2차 자료 |
| F9 | 알코올 소독제 건조 시간 | ChloraPrep 라벨은 털 없는 피부에 **최소 3분, 털이 있으면 최대 1시간**이다. 완전히 마르기 전에는 덮거나 발화원을 쓰지 않는다. → 3분은 최솟값이지 늘 충분한 시간이 아니다. | FDA 라벨(검색 요약) https://www.accessdata.fda.gov/drugsatfda_docs/label/2014/020832Orig1s034,%20021555Orig1s019lbl.pdf · BD 제품 안내 | 2차 자료 |
| F10 | CO2 소화기 | CO2 소화기에는 **압력 게이지가 없고 무게로 충전 상태를 본다**. | https://www.cmu.edu/ehs/Fire-Safety/monthly-fire-extinguisher-inspection-checklist.pdf (검색 요약) | 2차 자료 |
| F11 | 협착음(stridor) | stridor는 상기도가 좁아져 나는 높은 소리다. 쌕쌕거림(wheeze)과는 다른 말로 쓰인다. 이번에 출처를 조회하지 않았다. | — | 확인 못 함(B에게 확인만 넘김) |
| F12 | 화재의 이른 징후 | ASA 알고리즘 각주 5: "Unexpected flash, flame, smoke or heat, unusual sounds (e.g., a 'pop,' snap or 'foomp') or odors, unexpected movement of drapes, discoloration of drapes or breathing circuit, unexpected patient movement or complaint." 징후를 보면 시술을 멈추고 팀에 알린다 | F1과 같은 PDF, 그림 1 각주 5 | 원문 확인 |

**판정 기준(이 주제):**
- **기도 화재.** F3 순서를 정답으로 한다. 튜브 제거, 가스 중단, 회로 분리, 기도 재확보는 마취과 의사의 일이다(F5 ⑤). 생리식염수는 **기도에** 붓는다. 수술 필드에 붓지 않는다.
- **드레이프·가운 화재.** F4대로 알리고 → 드레이프·타는 물질을 치우고 → 식염수·덮기로 끈다. 경보와 대피는 처음 시도로 꺼지지 않을 때 한다. 방 가스 공급 차단은 대피 뒤다.
- **간호사의 말.**
  - 산소에 대해서는 묻고, 확인하고, 요청하는 꼴이 맞다. 이전 묶음 결정 "ask anesthesia to lower the oxygen", 9.1 유지와 같다.
  - 위기에 팀 누구나 불을 알리고 말하는 것은 맞다(F5 ⑥).
  - 마취과 의사 앞에서 그 사람의 처치를 명령하는 꼴은 이 주제의 뉘앙스(swap 16·18)도 오답으로 가르친다. 그래서 KP가 그 꼴이면 뉘앙스와 서로 어긋난다(§2).
- **수치.** 저작 B가 새로 쓴 수치는 없다. 내용 안의 수치는 11.2의 "a minute" 하나다. F5 "적어도 1분"과 F2 "1~3분"에 들어맞는다. tagline 2의 "three minutes"는 seed에 있는 값이다(F9 최솟값). §9-1에서 tagline을 바꾸면서 뺀다.
- **고위험 부위.** "검상돌기 위"는 F5 원문 그대로다. 13.0 `above the chest`는 F5 예시(head, neck, chest)보다 좁다. 틀리지는 않고 덜 정확할 뿐이다(§9-2).
- **RACE·PASS.** 내용에 나오지 않는다. 대피·소화기 문장(19.0·19.1·5.0)은 F4 순서와 맞는다.

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 3 | 소리·철자가 닮은 말로 골랐다. 그러나 **정답으로도 맞는 오답이 4개**다(alarm `alert`, flame `flare`, circuit `circuitry`, holster `holder`). 뜻이 가까운 것도 넷 있다(reinstate·complemental·urgency·numeral). **품사가 다른 오답이 약 50개**로 많다(§7). 없는 말·드문 말이 셋(hoster·later-safe·distinguisher), 불쾌한 오답이 하나(`chick`) 있다 |
| 2 distractorsKo·다른 뜻 | 3 | 길이 위반은 없다. **정답과 거의 같은 오답 1개**(ignition `점화 장치`), **정답 단어의 다른 뜻을 쓴 오답 6개**(원소·상자·집중력·해결책·면적·휴식 시간), 약한 것 둘(순번·숫자 표기) |
| 3 cue | 4 | 정답 영어 노출 0. 뜻 없는 꼬리 1(cautery `이 말을 쓸 때가 많다`), ko를 되풀이한 cue 11개 |
| 4 chips·decoyChips | 3 | 다른 경로로 정답을 만드는 조합 0. 그러나 모욕하는 조각이 많다(`fool`·`oaf`·`troll`, `lo`+`ser`=`loser`). `cow` 셋과 `gin`(술) 둘, `pork`도 있다 |
| 5 뉘앙스 사실 | 3 | **slider 15가 "알리기만"을 정답으로 가르쳐** KP·swap·context·ASA와 어긋난다. **slider 4 cue가 텐트를 결함으로** 가르친다. slider 17은 팀을 부르는 말을 지나치다고 가르친다. context 12 fix는 스크럽이 소작기를 쓰는 꼴이다. context 16·17 fix는 간호사가 사건을 공개한다. context 18은 `at the source`를 쓴다 |
| 6 뉘앙스 설계 | 3 | **같은 상황 안 모순이 여섯 곳**이다. swap 18 오답 = KP 18.0, swap 10 오답 = 10.4, swap 16 오답 ≈ KP 16.1, slider 15 [1]·[2] ≈ 15.0, slider 6 [1] ≈ swap 6 정답, slider 18 [1] ≈ swap 18 정답. slider 8은 역할이 틀렸고 slider 12는 축이 흐리다. 위치 분포는 셋 다 7/7/7로 좋고, context word 21/21, 어색한 장면은 모두 듣는 사람이 다르다 |
| 7 결정 11 | 4 | 변경 50건(삭제 14·ko 4·문장 태그 32)은 모두 타당하다. 놓친 것: w-right(삭제), loud·speak(구 헤드워드), transport·clear(ko 품사) |

**seed(§9-1): 20상황 고칠 것(10은 ✓).** tagline이 학습자의 말이거나 학습자의 다음 말을 먼저 한다. 15상황은 학습자와 상대가 같은 직군이고, 16·18은 학습자에게 마취과 처치를 "수행"하게 한다.

---

## 2. 사실 오류·심각한 문제

1. **★ [사실]·[안전] 기도 화재에서 생리식염수를 수술 필드에 붓게 한다.** ASA 원문은 "Pour saline or water into the patient's airway"다(F3). 수술 필드가 아니다. 같은 잘못이 세 곳에 있다.
   - KP 16.1 `Remove the tube and flood the field with saline.` → §9-2 K2(바꾸기 강).
   - 비KP 16.4 `Let's flood the field with saline right away.` → S8.
   - order 16 줄 2 `Meanwhile, flood the field with saline as the tube comes out.` → §10(B).
2. **★ [범위] 간호사가 마취과 의사 앞에서 그 사람의 처치를 명령하거나 맡는다.** 기도 화재를 멈추는 일차 책임은 마취과에 있다(F5 ⑤). 산소 농도 조절도 마취과 몫이다(F2).
   - KP 16.0~16.2(가스 중단·회로 분리·튜브 제거·기도 재확보), 18.0(산소 차단) → §9-2 K1~K4.
   - seed 16·18의 brief·goals가 학습자에게 "환기 중단과 회로 분리를 수행한다", "산소 공급을 즉시 차단한다"를 목표로 준다 → §9-1.
   - 비KP 10.4 `I'll manage the FiO2 carefully during this case.`(간호사가 FiO2를 관리) → S2. 16.3·18.3(tagline과 같은 문자열, 상대인 마취과 의사가 할 명령이 학습자 문장에 들어감) → S3·S4. 6.4는 상대(마취과 의사) 앞에서 마취과를 3인칭으로 부른다 → S5.
   - order 16 줄 1 `Airway fire! Anesthesia, stop the gas and disconnect the circuit!`, order 18 줄 1 `Anesthesia, cut the oxygen — shut off the source now!` → §10(B).
3. **★ 같은 상황 안에서 서로 어긋난다.** 한 카드가 옳다고 가르친 말을 다른 카드가 틀렸다고 가르친다.
   - **swap 18 오답이 KP 18.0과 같은 문자열**이다. note는 "마취과 의사에게 명령하는 모양이다"라고 한다 → K4.
   - **swap 16 오답 `Please remove the tube and flood the airway with saline.`이 KP 16.1과 거의 같다**(유사도 0.85). 사실은 오답 쪽(airway)이 맞다 → K2.
   - **swap 10 오답이 비KP 10.4와 같은 문자열**이다 → S2.
   - **slider 15 정답은 "알리기만"**(`Fire on the drape — team, hear me!`)이다. why는 행동을 함께 담으면 첫 신호가 묻힌다고 한다. 그런데 KP 15.0·swap 15 정답·context 15 fix는 "알리고 식염수"(`Fire on the drapes — pour saline now!`)를 정답으로 가르친다. ASA도 알리면서 바로 끈다(F4) → N1.
   - **slider 18 [1] `Say out loud — is the gas off now?`가 swap 18 정답 `Is the gas off? Say it out loud.`과 거의 같은데 오답**이다 → N2.
   - **slider 6 [1] `Can we plan the oxygen before cautery?`가 swap 6 정답 `Before cautery, what's your plan for the oxygen?`과 같은 뜻인데 오답**이다 → N6.
   - **텐트:** slider 4 cue(`드레이프가 텐트처럼 올라와 산소가 갇힐 수 있다`)와 비KP 4.4(`check the drapes for any tenting`)는 텐트를 **결함**으로 가르친다. KP 4.0(`Let's tent the drapes to prevent oxygen pooling.`)과 context 4 기록(`Drapes tented; no oxygen pooling noted.`)·context 14는 텐트를 **해결책**으로 가르친다. 권장 쪽은 해결책이다(F8) → N3·S1.
4. **[사실](중) `at the source`를 벽 배관 밸브로 읽게 한다.** KP 18.0 ko `근원에서`와 18.0·18.1·18.2의 distractorsKo(`산소 배관 밸브는 벽에 붙습니다` 등)가 그렇다. ASA에서 방의 의료가스 공급을 끊는 것은 **대피 뒤 마지막 단계**다. 첫 단계는 환자에게 가는 가스를 멈추는 것이다(F4) → K4·C3·§10.
5. **seed 20상황에서 tagline이 학습자의 말이거나 학습자의 다음 말을 먼저 한다**(10은 약해 ✓). 15상황은 학습자와 상대가 같은 직군이다 → §9-1.
6. **정답이 둘이 되는 단어 오답:** w-alarm `alert`, w-flame `flare`, w-circuit `circuitry`, w-holster `holder`, w-ignition ko 오답 `점화 장치`. 정답 단어의 다른 뜻을 쓴 오답도 6개다(`원소`·`상자`·`집중력`·`해결책`·`면적`·`휴식 시간`) → W1~W12.
7. **[범위](중) 누가 소작기를 켜는가.** 소작기는 집도의가 켠다. 그런데 slider 8과 비KP 8.3(`I'll wait to hear it's safe before I start.`)은 순회간호사가 소작을 "시작"하는 꼴이다. 12.3(`before I activate it`)도 스크럽이 켜는 꼴이다 → N5·S6·S7.
8. **불쾌한 조각과 오답.**
   - distractorsEn: w-check `chick`(여성 비하 속어), w-wear `swear`(약).
   - decoyChips: w-careful `fool`, w-off `oaf`, w-control `troll`, `cow`(w-cautery·w-cautious·w-precaution), `gin`(w-oxygen·w-surgeon, 술), w-transport `pork`(약).
   - 조합: w-laser·w-lasersafe의 decoy `lo`와 정답 조각 `ser`를 이으면 `loser`가 된다.
   - → W20·W21.

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

새 distractorsEn·distractorsKo는 모두 `length_tell`로 길이를 확인했고, 새 decoyChips는 다른 경로로 정답을 만드는 조합과 불쾌한 조합이 없는지 스크립트로 확인했다(`_reviewA_or-surgical-fire_wfix.py` → `.txt`).

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| W1 ★ | w-alarm `distractorsEn` `[alert, arm]` | `alert`는 명사로 '경보'다. ko `경보(알람)`에 그대로 맞아 정답이 둘이다 | `[harm, arm]` |
| W2 ★ | w-flame `distractorsEn` `[frame, flare]` | `flare`는 '확 타오르는 불길'이다. 수술 화재에서 거의 같은 뜻이다(묶음 7 W7과 같음) | `[frame, fluke]` |
| W3 ★ | w-circuit `distractorsEn` `[circle, circuitry]` | `circuitry`도 '회로'다 | `[circle, circus]` |
| W4 ★ | w-holster `distractorsEn` `[holder, hoster]` | `holder`는 cue "쓰지 않는 기구를 꽂아 두는 전용 집"에 그대로 맞는다. `hoster`는 없는 말이다 | `[bolster, lobster]` |
| W5 ★ | w-ignition `distractorsKo` `[점화 장치, 연소 속도]` | `점화 장치`는 정답 `발화원`과 거의 같은 뜻이다(ignition의 뜻이기도 함) | `[가연물, 연소 속도]`(화재 삼각의 다른 요소라 같은 분야이면서 틀림) |
| W6 (중) | w-reestablish `distractorsEn` `[reestimate, reinstate]` | `reinstate`는 '되살리다·복구하다'로 ko `재확보하다`에 걸친다 | `[reestimate, reassemble]` |
| W7 | w-element `distractorsKo` `[원소, 측정]` | `원소`는 element의 다른 뜻(화학 원소)이다 | `[원인, 측정]` |
| W8 | w-case `distractorsKo` `[원인(까닭), 상자(보관함)]` | `상자`는 case의 다른 뜻이다 | `[원인(까닭), 병실(입원실)]` |
| W9 | w-concentration `distractorsKo` `[집중력, 수축]` | `집중력`은 concentration의 다른 뜻이다 | `[유량, 수축]` |
| W10 | w-solution `distractorsKo` `[처방, 해결책]` | `해결책`은 solution의 다른 뜻이다 | `[처방, 분말]` |
| W11 | w-area `distractorsKo` `[면적(넓이), 경계(테두리)]` | `면적`은 area의 다른 뜻이다 | `[자세(체위), 경계(테두리)]` |
| W12 | w-timeout `distractorsKo` `[휴식 시간, 종료 보고]` | `휴식 시간`은 time-out의 다른 뜻(운동 경기)이다(묶음 7 W8과 같음) | `[회복 관찰, 종료 보고]` |
| W13 (약) | 뜻이 가까운 오답 셋 | w-second dKo `순번`(second '두 번째'의 뜻) · w-number dEn `numeral`과 dKo `숫자 표기`(ko `수치`, cue "화면에 뜬 숫자"에 걸침) · w-emergency dEn `urgency`('긴급') | second dKo `[시간대, 분]` · number dEn `[lumber, member]`, dKo `[경고음, 기호]` · emergency dEn `[agency, efficiency]` |
| W14 ★ (결정 11) | w-right `right` · ko `올바른(오른쪽)` | 쉬운 말이다. 유일한 쓰임 9.2 `the right eye protection`에서 ko의 `오른쪽`이 "오른쪽 눈 보호 장비"로 잘못 읽힌다 | **word-remove.** 상황 9는 남은 단어 13개로 V3을 지킨다. 뉘앙스 words에 w-right가 없다(모의 반영으로 확인). 9.2 words에서 빼고 changes `{kind: word-remove, id: w-right}` + 9.2 `{kind: sentence, fields: [words]}` |
| W15 (권장, 결정 11 헤드워드) | w-loud `loud`(ko `큰 소리로`) · w-speak `speak`(ko `말하다`) | 묶음 7 W20과 같다. loud의 유일한 쓰임 18.2는 `out loud`, speak의 유일한 쓰임 8.4는 `speak up`이다. 단독 loud(시끄러운)·speak(말하다)와 뜻이 다르다 | **loud** → en `out loud`, ipa `/aʊt ˈlaʊd/`, ko `소리 내어`, chips `[[out], [loud]]`, decoyChips `[owl, load]`, distractorsEn `[out cold, out back]`, distractorsKo `[속으로, 글로]`, cue `속으로 하지 않고 남들이 듣게 소리를 내서 — 가스가 꺼졌는지 이렇게 확인받는다`. **speak** → en `speak up`, ipa `/spik ʌp/`, ko `목소리를 내다`, chips `[[speak], [up]]`, decoyChips `[peak, op]`, distractorsEn `[speed up, sneak up]`, cue `걱정을 속에 두지 않고 팀이 듣게 입 밖으로 꺼낸다는 구동사`. example 그대로. changes `{kind: word, fields: [en, ipa, ko]}` |
| W16 (약, 결정 11 ko) | w-transport ko `이송하다` | 유일한 쓰임 20.3 `before transport`는 명사다 | ko `이송(옮겨 감)`, distractorsKo `[보관(쌓아 둠), 교육(가르침)]`. w-transfer ko `이송`과 핵심어가 같아지므로 괄호로 가른다(서로의 오답으로는 쓰지 않음) |
| W17 (약, 결정 11 ko) | w-clear ko `치우다(비우다)` | 3문장 중 12.2 `keep … clear of the tip`·12.4 `the field is clear`가 형용사다. 동사는 19.2 `clear the room` 하나다 | ko `치워진(비우다)`, distractorsKo `[채워진(가득 넣다), 표시된(표를 하다)]`, cue `걸리적거리는 것 없이 비어 있는, 또는 그렇게 비우는 — 소작기 팁 주변은 늘 이래야 한다` |
| W18 | cue | w-cautery `열이나 전기로 … 막는 기구 — 이 말을 쓸 때가 많다` — 꼬리가 뜻 없는 말이다. ko를 그대로 되풀이한 cue 11개: w-step(단계)·w-supply(물품)·w-low(낮은)·w-possible(가능한)·w-surgery(수술)·w-incision(절개)·w-ventilation(환기)·w-alarm(경보)·w-help(도움)는 스크립트가 잡았고, (약) w-airflow(`…흐름`)·w-surgeon(`집도하는`)은 눈으로 봤다 | cautery `열이나 전기로 조직을 지지거나 출혈을 막는 기구 — 쓰지 않을 때는 전용 집에 꽂아 둔다` · step `절차를 차례로 나눈 한 토막 — 서두르면 이 부분을 건너뛰게 된다` · supply `수술에 쓰려고 갖춰 둔 드레이프·튜브·거즈 같은 것들` · low `수치가 아래쪽에 머무는 — 산소 농도는 안전한 한도 안에서 이렇게 둔다` · possible `할 수 있는 한도 안에 드는 — '안전한 한도 안에서 최대한'이라고 할 때 쓴다` · surgery `몸을 열어 치료하는 일 — 가슴 위쪽에서 하면 화재 위험이 높다` · incision `수술하려고 칼로 피부를 가른 자리` · ventilation `폐로 공기를 드나들게 하는 호흡 지원, 또는 공기를 바꿔 주는 일` · alarm `위험을 건물 전체에 알리려고 울리는 시끄러운 장치` · help `손이 모자랄 때 다른 사람에게 청하는 손길` · airflow `공기가 한쪽에서 다른 쪽으로 움직이는 것 — 드레이프 아래 산소를 빼낸다` · surgeon `수술을 직접 맡아 하는 의사` |
| W19 | exKo | 문장 ko를 고치면 따라 바꿀 것: w-return·w-cautery·w-holster(3.0 → KO2, 지금 `드레이프가 아니라 holster`) · w-tent(4.0 → KO3) · w-step 외 넷(2.2 → KO5, 지금 exKo에 `단계`가 없음) · w-check 외 셋(1.3 → S10, 지금 `확인…확인`) | 새 문장 ko와 같게 |
| W20 | decoyChips | w-careful `fool` · w-off `oaf` · w-control `troll`(모욕하는 말) · `cow`(w-cautery·w-cautious·w-precaution) · `gin`(w-oxygen·w-surgeon, 술) · w-laser·w-lasersafe `lo`(정답 조각 `ser`와 이으면 `loser`) · (약) w-transport `pork` | careful `[core, fill]` · off `[aff]` · control `[can, trail]` · cautery `[caw, tar]` · cautious `[caw, tius]` · precaution `[pri, caw]` · oxygen `[ex, jen]` · surgeon `[sir, jun]` · laser `[le, sir]` · lasersafe `[le, sir-]` · transport `[tran, part]`(모두 다른 경로·불쾌 조합 0 확인) |
| W21 | 불쾌한 distractorsEn | w-check `chick`(여성 비하 속어) · (약) w-wear `swear`(욕하다) | check `[choke, chuck]` · wear `[weave, tear]` |
| W22 (권장) | 품사가 다른 distractorsEn 약 50개 | §7 표 | §7의 대안 |

---

## 4. 고칠 것 — 뉘앙스

### 4-1. slider·swap (pair 없음)

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| N1 ★ [사실] | 상황 15 slider. cue `스크럽 → 팀: 드레이프에서 불이 난 첫 순간이다. 무엇보다 팀 전체가 일단 알아듣게 한다.` · scale `["Fire on the drape — team, hear me!", "Fire on the drape — saline, please!", "Fire on the drape — saline and smother!"]` · answerAt 0 | 정답이 "알리기만"이고 why는 할 일을 함께 말하면 첫 신호가 묻힌다고 가르친다. KP 15.0·swap 15·context 15는 "알리고 식염수"가 정답이다. ASA는 알리면서 바로 끄고, 정해진 일은 서로 기다리지 않는다(F4) | cue `스크럽 → 팀: 드레이프에서 불이 난 첫 순간이다. 알리면서 바로 끄게 한다.` · scale `["Um, is the drape smoking a bit?", "Fire on the drape — pour saline on it!", "Fire! Everyone out of the room now!"]` · answerAt **1** · why `불이 난 첫 순간에는 무엇이 어디서 났는지와 할 일을 함께 짧게 외쳐요. 머뭇거리며 물으면 몇 초를 잃고, 처음부터 모두 나가라고 하면 끌 수 있는 불을 두고 떠나게 돼요. 대피는 처음 시도로 꺼지지 않고 번질 때 해요.` · example `Fire on the drape — pour saline on it!` · exKo `드레이프에 불이야 — 식염수 부어요!` · words 그대로 |
| N2 ★ [범위] | 상황 18 slider. cue `…불이 난 것 같지만 아직 확실하지 않다. 먼저 짧게 가스가 아직 나오는지 확인을 구한다.` · scale `["Is the gas still on at the machine?", "Say out loud — is the gas off now?", "Tell me right now: is the gas off?!"]` · answerAt 0 | [1]이 swap 18 정답(`Is the gas off? Say it out loud.`)과 거의 같은데 오답이다. 상황 18은 불이 난 장면인데 cue는 "아직 확실하지 않다"고 한다. 축도 셋 다 질문이라 세기가 흐리다 | cue `순회간호사 → 마취과 의사: 드레이프 아래에서 불길이 보인다. 가스가 꺼졌는지 확인을 구하고, 팀이 듣게 답해 달라고 한다.` · scale `["Is the gas off? Please say it out loud.", "Turn the gas off and say so — now!", "Turn it off now, or I'm calling it in!"]` · answerAt 0 · why `가스를 끊는 일은 마취과 의사가 해요. 간호사는 꺼졌는지 묻고, 팀이 모두 듣게 소리 내어 답해 달라고 해요. 명령하거나 보고하겠다고 압박하면 역할을 넘고 팀이 흔들려요.` · example `Is the gas off? Please say it out loud.` · exKo `가스 꺼졌나요? 소리 내어 말해 주세요.` · words `[w-gas, w-off, w-loud]`(셋 다 상황 18 문장과 example에 있음, 함수로 확인) |
| N3 ★ [사실](2차) | 상황 4 slider cue `순회간호사 → 스크럽: 드레이프가 텐트처럼 올라와 산소가 갇힐 수 있다. 시작 전에 틈을 남기자고 부탁한다.` | 텐트를 산소를 가두는 **결함**으로 가르친다. KP 4.0과 context 4·14는 텐트를 **해결책**으로 가르친다. 권장 쪽은 해결책이다(F8) | cue `순회간호사 → 스크럽: 드레이프가 얼굴 쪽에 바짝 덮여 산소가 갇힐 수 있다. 시작 전에 틈을 남기자고 부탁한다.` scale·정답·why는 그대로 둔다 |
| N4 (중) [사실] | 상황 17 slider [2] `The gown's burning — smother it, call everyone!` · why `…한꺼번에 많은 것을 덧붙이면 첫 행동이 늦어져요.` | 팀을 부르는 것을 지나친 말로 가르친다. 불을 보면 즉시 알리고 사람을 부르는 것은 옳다(F4·F5 ⑥) | [2] `The gown's burning — everybody out now!` · why `환자 몸에 붙은 불은 즉시 덮어 꺼야 해요. 상황만 말하면 누가 무엇을 할지 모르고, 끄기도 전에 모두 나가라고 하면 환자 곁의 불을 그대로 두게 돼요.` |
| N5 (중) [범위] | 상황 8 slider. cue `순회간호사 → 수술팀: …안전하다는 말을 먼저 들을 때까지 시작하지 않겠다고 분명히 한다.` · scale `["I'm ready to start whenever you are.", "Please tell me when the oxygen's okay.", "I'll hold off until I hear it's safe."]` · answerAt 2 | 순회간호사가 소작을 "시작"하는 사람처럼 말한다. 소작기는 집도의가 켠다 | cue `순회간호사 → 수술팀: 소작을 시작하기 전에 산소가 안전하다는 말을 먼저 듣고 시작하자고 분명히 한다.` · scale `["Go ahead and start whenever you're ready.", "Please tell us when the oxygen's okay.", "Let's wait to hear it's safe, then start."]` · answerAt 2 · why `소작은 산소가 안전하다는 말을 팀이 함께 들은 뒤에 시작해야 해요. 바로 시작하라고 하거나 알려 달라고만 하면 확인이 빠질 수 있어요. 들을 때까지 기다리자고 해야 확인이 남아요.` · example `Let's wait to hear it's safe, then start.` · exKo `안전하다는 말을 듣고 나서 시작해요.` · words 그대로(`w-safe`·`w-start`·`w-wait`, 함수로 확인) |
| N6 (약) | 상황 6 slider [1] `Can we plan the oxygen before cautery?` | swap 6 정답 `Before cautery, what's your plan for the oxygen?`과 같은 뜻인데 slider에서는 오답이다 | [1] `We need the oxygen down before cautery.`(정답 [0]보다 세고 [2]보다 약한 요구) |
| N7 (약) | 상황 12 slider scale `["Cautery going active now.", "Cautery going active — keep clear, team.", "Cautery active — everyone eyes on the field."]` · answerAt 0 | [1]·[2]도 틀리지 않은 고지라 길이 말고는 오답 이유가 없다. 축이 흐리다 | scale `["Cautery going active now.", "Cautery going active — everyone stop what you're doing.", "Everyone freeze — cautery's going active!"]` · answerAt 0. 평상시 고지에 모두 멈추라고 하면 지나치다는 축이 생긴다. why는 그대로 |
| N8 (약) | 상황 6 swap `words` `[w-fio2, w-titrate, w-surgeon]` | 정답 `Before cautery, what's your plan for the oxygen?`에 세 단어가 하나도 없다 | words `[w-cautery, w-oxygen]`(둘 다 상황 6 문장에 있음). S5를 받으면 `w-plan`도 더한다 |

**K를 유지할 때만 고칠 뉘앙스**(§9-2에 적음): swap 16 오답(K2 유지 시), swap 18 오답과 note(K4 유지 시), swap 18 note의 "명령하는 모양"(K1 유지 시).

**분포:** slider `answerAt`은 지금 0:7 · 1:7 · 2:7이다. N1을 반영하면 0:6 · 1:8 · 2:7이 된다. slider 정답이 혼자 가장 긴 것은 지금 7/21, N1·N2·N4~N7 반영 뒤 9/21로 기준(0.7) 안이다. swap 정답 칸 0:7 · 1:7 · 2:7.

### 4-2. context — 핸드오프 모양(v46 7번)

21개 모두 `word`가 세 장면 `en`에 있다. 어색한 장면은 21개 모두 듣는 사람이나 자리가 다른 두 장면과 다르다(환자 14 · 가족·보호자 4 · 불이 난 순간 동료에게 장황하게 3). 무례한 장면은 없다. 어색한 장면의 위치 분포는 0:7 · 1:7 · 2:7이다. **핸드오프 모양 17개, 고칠 것 3건(context 4개: 12·16·17·18, 모두 약).** 가족·보호자 장면의 나머지 둘도 공개 기준으로 봤다. 6 fix(수술 전, 화재 예방을 설명)와 20 fix `She may have breathed in smoke or heat, so we're watching her breathing closely.`(무엇을 지켜보는지만 말함)는 원인·결과를 단정하거나 사건을 공개하지 않아 **유지**한다(묶음 7의 "확인 중이고 알려 드리겠다" 유지와 같은 기준).

| # | word | 문제 | 고칠 것 |
|---|---|---|---|
| C1 (약) [범위] | 12 cautery | fix `I'm going to use a small heated tool — you may smell something, which is normal.` — 스크럽이 소작기를 직접 쓰겠다고 한다. 소작기는 집도의가 쓴다 | fix `The surgeon is going to use a small heated tool — you may smell something, which is normal.` |
| C2 (약) [범위] | 16 airway fire · 17 smother | 두 fix 모두 간호사가 가족에게 사건을 직접 공개하는 꼴이다. 16 `We want to tell you what happened and what comes next.`, 17 `We put it out and are checking her skin carefully.` 사건 공개와 경과 설명은 의사가 이끈다(묶음 7 C2와 같은 기준) | 16 fix `There was a fire near your wife's breathing tube during surgery. Her doctors will talk with you about what happened and what comes next.` · 17 fix `Her gown caught fire during surgery. It was put out, and her surgeon will talk with you about it.` · why 끝 문장을 `…가족에게는 무슨 일이 있었는지만 쉬운 말로 하고, 자세한 경과는 의사가 설명해요.`로 맞춘다 |
| C3 (약) [사실] | 18 shut off | OK 장면 `Is the oxygen shut off at the source?`와 기록 `Oxygen shut off at the source; gas confirmed off.`가 `at the source`를 쓴다. 이 상황의 distractorsKo는 이 말을 벽 밸브로 읽게 한다(§2 4) | OK 장면 `Is the oxygen to the patient shut off?` · 기록 `Oxygen to the patient shut off; gas confirmed off.` · 어색한 장면 `…whether the oxygen supply to the patient has been shut off, since…`. K4를 받든 안 받든 권한다 |

### 4-3. swap `ko`

21개 모두 `before[0]`·`before[2]`가 빈 문자열이고 `before[1]`은 오답 보기 안에 있다. ko는 21개 모두 정답 문장의 뜻과 맞는다. 고칠 것은 아래 셋이고 모두 (약)이다.

| # | swap | 지금 ko | 고칠 것 |
|---|---|---|---|
| SK1 (약) | 0 | `산화제, 발화원, 가연물이 어디 있는지 같이 확인합시다` — `어디 있는지`는 영어에 없다 | `산화제, 발화원, 가연물을 같이 짚어 봅시다` |
| SK2 (약) | 3 | `쓰지 않을 때는 소작기를 holster에 돌려놓읍시다` — 영어 holster가 섞임, `between uses`와 결이 다름 | `쓰는 사이사이에는 소작기를 홀스터에 돌려놓읍시다`(KO2와 같게) |
| SK3 (약) | 16 | `기도 화재예요 — 지금 바로 오세요` — `I need you`가 이미 옆에 있는 마취과 의사에게 오라는 말로 옮겨짐 | `기도 화재예요 — 지금 바로 도와주세요` |

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장

대안 en·chunks·words는 모두 `verify_lesson_content.py` 함수(V5·V8·V9·`word_appears`)로 확인했다(`_reviewA_or-surgical-fire_alt.txt`). 접속사와 그 절의 주어를 가르지 않게 다시 나눈 것(S2·S3·S4·S7·S9 19.4·K2)은 `_reviewA_or-surgical-fire_rechunk.txt`에 있다. 바뀐 문장의 v46 필드(tag·icon·why·decoy·distractorsKo 둘·blank)는 **B가 새로 쓴다**. changes는 `{kind: sentence, fields: [en, ko, chunks, words]}`로 적는다.

| # | 문장 | 문제 | 고칠 것(en · chunks · words · ko) | 딸린 것 |
|---|---|---|---|---|
| S1 ★ [사실](2차) | 4.4 `I'll check the drapes for any tenting before we start.` | `for any tenting`이 텐트를 찾아 없앨 결함으로 읽힌다. KP 4.0은 텐트를 세우자고 가르친다(F8, §2 3) | `I'll check that the drapes are tented before we start.` · `["I'll check", "that the drapes", "are tented", "before we start", "."]` · `[w-check, w-drape, w-tent, w-start]` · `시작 전에 드레이프가 텐트처럼 세워졌는지 확인할게요.` | 이 문장을 example로 쓰는 단어 없음. order 4 줄 2(tent·gap)를 B가 함께 본다 |
| S2 ★ [범위] | 10.4 `I'll manage the FiO2 carefully during this case.` | 상대가 마취과 의사인데 간호사가 FiO2를 관리하겠다고 한다. **swap 10 오답과 같은 문자열**이다(note: "산소 농도는 마취과 의사의 몫이다") | `I'll watch the field carefully while you manage the FiO2.` · `["I'll watch", "the field carefully", "while", "you manage the FiO2", "."]` · `[w-watch, w-field, w-carefully, w-manage, w-fio2]` · `선생님이 FiO2를 관리하시는 동안 저는 수술 필드를 잘 지켜볼게요.` | w-manage·w-carefully exKo를 새 ko로. w-case가 빠져도 상황 10 swap words(w-case)는 10.x 다른 문장에 남아 V15 문제없음(확인함) |
| S3 ★ [범위] | 16.3 `Airway fire — stop ventilation, disconnect the circuit, we need to act right now!`(= tagline) | 상대인 마취과 의사가 할 명령이 학습자 문장에 들어 있다(§9-1 16) | `I'll call for help while you stop ventilation and disconnect the circuit!` · `["I'll call for help", "while", "you stop ventilation", "and disconnect the circuit", "!"]` · `[w-call, w-help, w-stop, w-ventilation, w-disconnect, w-circuit]` · `선생님이 환기를 멈추고 회로를 분리하시는 동안 제가 도움을 부를게요!` | w-ventilation exKo를 새 ko로. K1을 받으면 w-stop·w-disconnect·w-circuit의 example도 이 문장으로 옮긴다. 19.4(`I'll call for help while you pull the alarm.`)와 꼴이 같으니 B가 W 반복 검사로 확인 |
| S4 ★ [범위] | 18.3 `Cut the oxygen — shut off the source now before this spreads!`(= tagline) | 상대(마취과 의사)의 명령이 학습자 문장에 있다. `the source`도 벽 밸브로 읽힌다(§2 4) | `While you shut off the gas, I'll pull the burning drapes away!` · `["While", "you shut off the gas", ", I'll pull", "the burning drapes away", "!"]` · `[w-shut, w-off, w-gas, w-pull, w-burn, w-drape]` · `선생님이 가스를 차단하시는 동안 제가 타는 드레이프를 치울게요!` | F4 순서(가스 중단·드레이프 치우기를 서로 기다리지 않음)를 따른다. **w-spread example → 19.3**(`This is spreading past the field — …`, exKo는 19.3 ko). w-cut·w-oxygen·w-source는 다른 문장에 남는다. 15.1·15.4의 `pull the burning drape`와 겹치니 B가 W 반복 검사로 확인 |
| S5 | 6.4 `I'll let anesthesia know before the surgeon starts.` | 상대인 마취과 의사 앞에서 마취과를 3인칭으로 부른다 | `Let's share the plan with the surgeon before cautery.` · `["Let's share", "the plan", "with the surgeon", "before cautery", "."]` · `[w-share, w-plan, w-surgeon, w-cautery]` · `소작 전에 이 계획을 집도의와 함께 나눕시다.` | **w-anesthesia example → 8.1**(`Can anesthesia adjust the FiO2 now?`), exKo는 8.1 ko. w-start는 다른 문장에 남는다 |
| S6 [범위] | 8.3 `I'll wait to hear it's safe before I start.` | 순회간호사가 소작을 "시작"하는 꼴이다(§2 7) | `Let's wait to hear it's safe before cautery starts.` · `["Let's wait", "to hear", "it's safe", "before cautery starts", "."]` · `[w-wait, w-safe, w-start, w-cautery]` · `소작을 시작하기 전에 안전하다는 말을 들을 때까지 기다립시다.` | N5와 같은 축. example로 쓰는 단어 없음 |
| S7 (약) [범위] | 12.3 `I'll call it out every time before I activate it.` | 스크럽이 소작기를 켜는 꼴이다 | §9-1에서 12 persona를 Surgeon으로 바꾸면: `I'll call it out every time before you activate it.` · `["I'll call it out", "every time", "before", "you activate it", "."]` · `선생님이 켜시기 전에 매번 소리 내어 알릴게요.` 바꾸지 않으면 chunks만 `["I'll call it out", "every time", "before", "I activate it", "."]`(구 경계) | w-call·w-activate exKo를 새 ko로 |
| S8 ★ [사실]·[안전] | 16.4 `Let's flood the field with saline right away.` | 기도 화재 상황에서 식염수를 수술 필드에 붓자고 한다(F3, §2 1) | `Let's check the tube for any missing pieces once it's out.` · `["Let's check the tube", "for any missing pieces", "once", "it's out", "."]` · `[w-check, w-tube]` · `튜브를 빼면 빠진 조각이 없는지 같이 확인해요.` | 근거는 F3(불이 꺼진 뒤 튜브 조각 확인). example로 쓰는 단어 없음. w-flood는 16.1(KP)에 남는다. K2를 받으면 w-flood가 고아가 된다(§9-2) |
| S9 (약) | 비KP chunks 구 경계 13문장 | 0.3 `throughout / the case` · 1.4 `before the surgeon / starts cutting` · 4.3 `so oxygen / can vent` · 5.3 `on my way / in` · 6.3 `, so let's be / extra careful` · 7.3 `for any / pooling` · 7.4 `before we / start` · 8.4 `so the whole team / hears` · 9.4 `before the laser / fires` · 13.4 `with the whole / team` · 14.3 `this case's / fire risk` · 19.4 `I'll call / for help` · 20.4 `for any signs / of swelling` | 0.3 `["Let's", "stay aware", "of the fire triangle", "throughout the case", "."]` · 1.4 `["We should confirm", "this", "before", "the surgeon starts cutting", "."]` · 4.3 `["Let's leave", "a small gap", "so", "oxygen can vent", "."]` · 5.3 `["I'll", "point out", "the extinguisher", "on my way in", "."]` · 6.3 `["This is", "an airway case", ", so", "let's be extra careful", "."]` · 7.3 `["I'll", "check", "under the patient's back", "for any pooling", "."]` · 7.4 `["Let's", "make sure", "nothing is wet", "before we start", "."]` · 8.4 `["Let's speak up", "so", "the whole team hears", "."]` · 9.4 `["Let's put on", "eye protection", "before", "the laser fires", "."]` · 13.4 `["Let's share", "this risk", "with the whole team", "."]` · 14.3 `["During time-out", ", let's score", "this case's fire risk", "."]` · 19.4 `["I'll", "call for help", "while", "you pull the alarm", "."]` · 20.4 `["Let's watch", "closely", "for any signs of swelling", "."]`(모두 V5·V8·V9 확인) | changes `fields: [chunks]`. B는 decoy가 새 청크와 같지 않은지만 본다 |
| S10 (약) | 문장 ko | 1.3 `모니터를 확인하고 수치를 확인할게요.`(확인이 두 번, w-check ko는 `살펴보다`) · 3.3 `…보비를 holster에 넣을게요.` · 3.4 `소작기를 holster에 넣자고…`(영어 holster가 섞임, 3.1·3.2는 `홀스터`) · 17.3 `…피부에서 불꽃을 지금 떼어 내세요!`(불꽃을 떼어 낸다는 말이 어색함, 저작 B 메모) | 1.3 `모니터를 살펴보고 수치를 확인할게요.` · 3.3 `내려놓을 때마다 보비를 홀스터에 넣을게요.` · 3.4 `소작기를 홀스터에 넣자고 서로 상기시킵시다.` · 17.3 `환자 가운에 불이 붙었어요 — 덮어 끄고, 피부에 붙은 불을 지금 떼어 내세요!` | distractorsKo 둘씩 다시(B). exKo: w-check·w-monitor·w-confirm·w-number(1.3), w-remind(3.4), w-gown(17.3). changes `fields: [ko]` |

### 5-2. keyPhrase 문장의 ko만 (en·chunks 그대로, changes에 `fields: [ko]`)

| # | 문장(KP) | 문제 | 새 ko | 딸린 것 |
|---|---|---|---|---|
| KO1 | 18.1 `Cutting the oxidizer starves the fire.` | `화재가 굶주려 꺼집니다` — 번역투(저작 A·B 메모 둘 다 지적) | `산화제를 끊으면 불이 탈 산소가 바닥나 꺼집니다.`(w-starve ko `고갈시키다`의 뜻이 남음) | distractorsKo 둘 다시. w-starve exKo |
| KO2 | 3.0 `Let's return the cautery to its holster between uses.` | ko에 en에 없는 `드레이프가 아니라`가 있고 영어 `holster`가 섞였다. `쓰지 않을 때는`은 `between uses`와 결이 다르다 | `쓰는 사이사이에는 소작기를 홀스터에 돌려놓읍시다.` | distractorsKo 둘 다시. w-return·w-cautery·w-holster exKo. swap 3 ko(SK2) |
| KO3 | 4.0 `Let's tent the drapes to prevent oxygen pooling.` | ko에 en에 없는 `수술 부위 주변에`가 있다 | `산소가 고이지 않도록 드레이프를 텐트처럼 세웁시다.` | distractorsKo 둘 다시. w-tent exKo |
| KO4 (약) | 11.2 `A minute of airflow lowers the concentration.` | `1분의 공기 흐름이` — 번역투 | `1분 동안 공기가 통하면 농도가 낮아집니다.` | distractorsKo 둘 다시(이 문장을 example로 쓰는 단어 없음) |
| KO5 (약) | 2.2 `Flammable vapors linger if we rush this step.` | `서두르면 인화성 증기가 남아 있습니다` — `this step`이 빠졌다. w-step exKo에 `단계`가 없다 | `이 단계를 서두르면 인화성 증기가 남습니다.` | distractorsKo 둘 다시. w-flammable·w-vapor·w-linger·w-rush·w-step exKo |
| KO6 (약) | 0.0 `Let's identify our oxidizer, ignition source, and fuel.` | `확인합시다`가 1.0·1.3의 confirm(`확인`)과 같은 말이 된다(저작 B 메모). w-identify ko는 `식별하다` | `산화제, 발화원, 가연물을 하나씩 짚어 봅시다.` | distractorsKo 둘 다시. w-identify·w-oxidizer·w-ignition·w-source·w-fuel exKo |
| KO7 (약) | 18.0 `Shut off the oxygen at the source immediately.` | **K4를 유지할 때만.** `근원에서`가 벽 밸브로 읽힌다 | `즉시 공급원에서 산소를 차단하세요.` | distractorsKo 둘 다시(벽 밸브 문장을 빼고). w-shut·w-off exKo |

### 5-3. 변경 목록(`changes-or-surgical-fire.yaml`, 50건) 판정

내역을 스크립트로 셌다: word-remove 14 · word ko 4 · sentence words 32 = 50.

- **word-remove 14건:** 공통 목록 7(know·minute·time·patient·head·go·room) + 판단분 7(use·need·eye·face·neck·chest·skin). 판단분은 목록 밖 상한(10) 안이고 모두 간호사가 이미 아는 말이다. **타당.** 삭제 뒤 상황마다 서로 다른 단어 8개 이상(V3)도 지킨다.
- **word ko 4건:** check(`살펴보다`, confirm `확인하다`와 가름), cut(`자르다(끊다)`, 3문장 중 2문장이 산소를 끊다), call(`call it out`·`call for help`), holster(`홀스터(에 넣다)`, 4문장 중 3문장이 동사). **모두 타당.**
- **sentence words 32건:** 쉬운 단어 태그를 빼고 뜻이 다른 태그를 뺐다. 20.0에서 w-burn을 뺀 것은 `airway burns`(명사 '화상')가 카드 ko `타다`와 뜻이 달라서다. 묶음 7의 "뜻이 다른 태그 빼기"와 같은 기준이라 **타당.**
- **놓친 것:**
  - w-right(`올바른(오른쪽)`)를 남겼다. 쉬운 말이고 ko가 유일한 쓰임 9.2 `the right eye protection`을 "오른쪽 눈"으로 잘못 읽게 한다 → W14.
  - loud·speak는 문장에서 모두 `out loud`·`speak up`이다. 묶음 7처럼 구 헤드워드로 바꾸는 것이 맞다 → W15.
  - w-transport ko `이송하다` — 유일한 쓰임 20.3 `before transport`는 명사다 → W16.
  - w-clear ko `치우다(비우다)` — 3문장 중 2문장(12.2·12.4)이 형용사다 → W17.

---

## 6. 저작자 메모 판정

**저작 A 메모(`notes-or-surgical-fire-A.md`)**

| 메모 | 판정 |
|---|---|
| KP 16.0~16.2 — 마취과 처치를 간호사가 지시함, 식염수는 field가 아니라 airway | **동의.** 16.1은 F3 원문으로 [사실]까지 확인 → K2(바꾸기 강). 16.0·16.2 → K1·K3(바꾸기 중) |
| KP 18.0 — 상대가 마취과 의사, tagline이 같은 지시를 먼저 함. 시설 화재 계획에 따라 간호사가 밸브를 잠그는 경우도 있음 | **동의(중)** → K4. ASA는 방의 가스 공급 차단을 **대피 뒤** 마지막에 두고, 첫 단계는 환자에게 가는 가스를 멈추는 것이다(F4). 시설 계획상 간호사가 밸브를 잠그더라도 이 장면(불이 막 남)의 첫 말은 아니다. swap 18 오답과 같은 문자열이라 어느 쪽이든 하나는 고쳐야 한다 |
| KP 20.2 — 삽관·이송은 의사 몫 | **약하게 동의** → K5(바꾸기 약). `may`로 누그러뜨려 결정 통보는 아니다 |
| KP 11.2 — 1분을 단정 | **유지(약).** F5 "적어도 1분"·F2 "1~3분" 안에 든다. ko만 KO4 |
| KP 13.0 — 위험 부위 기준이 13.3(검상돌기)과 어긋날 수 있음 | **유지(약).** F5 기준은 "검상돌기 위(예: head, neck, chest)"이고 `above the chest`는 그보다 좁을 뿐 틀리지 않다. 바꿀 경우의 대안은 §9-2 |
| KP 2.1 IFU — 맞음 | **동의(유지).** chunks 구 경계만 §9-3 |
| 6.4 — 상대 앞에서 마취과를 3인칭 | **동의** → S5 |
| 10.4 — 간호사가 FiO2를 관리 | **동의, ★** → S2. swap 10 오답과 같은 문자열이다 |
| 15.3~20.3 — tagline과 같은 문자열, 16.3·18.3은 상대가 할 말 | **동의.** §9-1에서 tagline을 모두 바꾸면 같은 문자열이 사라진다. 16.3·18.3은 문장도 고친다(S3·S4). 15.3·17.3·19.3·20.3은 학습자의 말로 읽혀 유지 |
| 2.3 `A few more minutes now can prevent a fire later.` — 시간 약속처럼 읽힘 | **유지.** 수치가 없고 "조금 더 기다리자"는 권유다. 수치가 있는 tagline 2(`three minutes`)는 §9-1에서 뺀다 |
| 18.1 ko `굶주려 꺼집니다` | **동의** → KO1 |
| 3.0·4.0 ko에 en에 없는 내용, 3.0·3.3·3.4 ko에 영어 holster | **동의** → KO2·KO3·S10 |
| 8.1 `Can anesthesia adjust the FiO2 now?` — 3인칭 | **유지.** 상대가 마취과 의사가 아니므로(지금 순회간호사, §9-1 제안은 Scrub Tech) 3인칭이 맞다. 요청 꼴이다. S5를 받으면 w-anesthesia example이 이 문장으로 온다 |
| 9.1 — 스크럽에게 산소를 묻는 말 | **유지.** 요청 꼴이고 이전 묶음 결정과 같다. §9-1 제안으로 상대가 순회간호사가 되면 "마취과에 같이 청하자"로 읽힌다 |
| 12.0·12.3·8.3 — 누가 소작기를 켜는가 | 12.0 **유지**(알리는 사람은 누구든 됨, ASA "Announce the intent"). 8.3 **동의** → S6·N5. 12.3 **약하게 동의** → S7 |
| 16.4 — 16.1과 같은 식염수 부위 문제 | **동의** → S8([사실]·[안전]) |
| 6.1·1.1 — 산소를 낮추자는 제안 | **유지.** 질문 꼴이라 9.1과 같은 기준 |
| 결정 11: 삭제 14개, ko 4건, 20.0 burn 태그, 같은 ko 쌍은 서로의 오답으로 쓰지 않음 | **모두 타당**(§5-3). 놓친 것은 W14~W17 |

**저작 B 메모(`notes-or-surgical-fire-B.md`)**

| 메모 | 판정 |
|---|---|
| 16.x·18.x·20.2·11.2·10.4 — why에서 옹호하지 않음 | 처리 방식에 **동의.** 문장 판정은 위 A 메모와 같다(K1~K5·S2~S4) |
| 6.4를 KP처럼 적음 | **바로잡음.** `in-or-surgical-fire.json` keyPhrases와 대조하면 6.4는 비KP다. 그래서 en을 지금 고칠 수 있다(S5) |
| 0.0 ko `확인`이 confirm과 겹침 | **동의(약)** → KO6 |
| 17.3 ko `불꽃을 지금 떼어 내세요` 어색 | **약하게 동의** → S10(17.3은 비KP) |
| 2.0·2.1 — 시간은 IFU·기관 정책 | **동의(유지)** |
| 3.0·3.3·3.4 holster 표기 | **동의** → KO2·S10 |
| 오답 둘 다 사실문 32문장(목표 15 안팎 초과), 관형절 앞 단계 약 30문장 | **B 검토 몫.** 다만 이 검토가 바꾸는 문장(4.4·6.4·8.3·10.4·12.3·16.3·16.4·18.3, K를 받으면 16.0~16.2·18.0·20.2)은 B가 새 문장 기준으로 다시 쓰므로 수가 줄어든다 |
| 4.1 빈칸 오답(`lowers`·`removes`)의 변별력이 낮음, 장면과 먼 빈칸 오답이 남았을 수 있음, 장소 구 decoy 15개 | **B 검토 몫**(v46 필드) |
| order 5·13 L3·L4 교환 가능성 | **B 검토 몫**(§10) |

---

## 7. 표 — distractorsEn 품사가 다른 것, 정답으로도 맞는 오답, 정답의 다른 뜻을 쓴 오답

162단어를 모두 봤다. ★ = 꼭 바꿀 것(정답이 둘). 나머지는 권장이다. 대안은 모두 길이를 확인했다(`_reviewA_or-surgical-fire_wfix.txt`).

**정답으로도 맞는 오답·정답의 다른 뜻을 쓴 오답**

| 단어(품사) | 지금 오답 | 문제 | 대안 |
|---|---|---|---|
| ★ alarm(명) | alert | 명사 '경보' — ko 그대로(W1) | harm |
| ★ flame(명) | flare | 확 타오르는 불길(W2) | fluke |
| ★ circuit(명) | circuitry | '회로'(W3) | circus |
| ★ holster(명·동) | holder · hoster | holder가 cue에 맞음, hoster는 없는 말(W4) | bolster · lobster |
| ★ ignition(명) | dKo 점화 장치 | 발화원과 거의 같은 뜻(W5) | 가연물 |
| (중) re-establish(동) | reinstate | '복구하다'로 걸침(W6) | reassemble |
| (약) supplemental(형) | complemental | '보완의'로 '보충의'에 가까움 | incremental |
| (약) emergency(명) | urgency | '긴급'(W13) | agency |
| (약) number(명) | numeral · dKo 숫자 표기 | '숫자'(W13) | lumber · dKo 경고음 |
| element(명) | dKo 원소 | 다른 뜻(W7) | 원인 |
| case(명) | dKo 상자(보관함) | 다른 뜻(W8) | 병실(입원실) |
| concentration(명) | dKo 집중력 | 다른 뜻(W9) | 유량 |
| solution(명) | dKo 해결책 | 다른 뜻(W10) | 분말 |
| area(명) | dKo 면적(넓이) | 다른 뜻(W11) | 자세(체위) |
| time-out(명) | dKo 휴식 시간 | 다른 뜻(W12) | 회복 관찰 |
| (약) second(명) | dKo 순번 | '두 번째'의 뜻(W13) | 분 |

**품사가 다른 distractorsEn(W22)**

| 단어(품사) | 지금 오답(품사) | 대안 |
|---|---|---|
| fuel(명) | full(형) | fuse |
| Bovie(명) | Bovine(형) | Bowie |
| aware(형) | beware(동) | awake |
| current(형) | currency(명) · curtain(명) | cursory · coherent |
| lower(동) | lover(명) · louder(형) | loosen · lure |
| safe(형) | save(동) | same |
| check(동) | chick(명, 속어) | choke(W21) |
| start(동) | stark(형) | stall |
| cut(동) | cup(명) · cot(명) | cue · coat |
| dry(형) | dye(명) · dray(명) | drab · dire |
| wait(동) | weight(명) | wake |
| linger(동) | finger(명) · singer(명) | lunge · hinge |
| field(명) | feel(동) · filed(동) | fold · feud |
| keep(동) | keen(형) | seep |
| leave(동) | leaf(명) | heave |
| plan(명) | plain(형) | plane |
| save(동) | safe(형) | salve |
| coordinate(동) | coordinator(명) | coagulate |
| wet(형) | west(명) · net(명) | weak · white |
| team(명) | tame(형) | theme |
| appropriate(형) | appreciate(동) | approachable |
| wear(동) | weir(명) · swear(동, 약) | weave · tear(W21) |
| supply(명) | supple(형) · apply(동) | supper · sample |
| scavenge(동) | savage(형) | scrounge |
| supplemental(형) | supplement(명) | sentimental(위 complemental과 함께 바꿈) |
| low(형) | law(명) | lone |
| manage(동) | manager(명) · manual(명) | mangle · massage |
| ventilate(동) | ventricle(명) | vindicate |
| escape(동) | scape(명, 드문 말) | escort |
| open(동) | oven(명) | omit |
| clear(형·동) | clerk(명) | cheer |
| activate(동) | activity(명) | captivate |
| high(형) | hide(동) · height(명) | shy · hind |
| stay(동) | stairs(명) | sway |
| share(동) | shore(명) | shear |
| run(동) | rug(명) | ruin |
| pour(동) | poor(형) | purr |
| smother(동) | smoother(형) · mother(명) | smolder · smear |
| burn(동) | bun(명) | churn |
| remove(동) | remote(형) | renew |
| flood(동) | blood(명) | flock |
| material(명) | maternal(형) | maternity |
| gown(명) | gone(형) | gong |
| off(형) | offer(동) | odd |
| starve(동) | starch(명) | strive |
| help(명) | held(동) · hello(감) | heap · kelp |
| soot(명) | soft(형) | soup |
| facial(형) | facet(명) | fiscal |
| transfer(명) | transform(동) | transistor |
| laser-safe(형) | later-safe(없는 말) | latex-safe |
| extinguisher(명) | distinguisher(드문 말) | distributor |
| loud · right | cloud · load · write | W15(구 헤드워드)·W14(삭제)로 해소 |

그대로 둬도 되는 것(동사로도 쓰임): tent `tense` · catch `cash`·`match` · watch `match` · spread `thread` · pour `pore`.

---

## 8. 기계적 전수 확인 결과

스크립트는 `_reviewA_or-surgical-fire_checks.py`(출력 `.txt`), 대안 확인은 `_alt.py`·`_alt2.py`·`_wfix.py`다.

- **decoyChips × chips.** 정답 조각과 decoy로 1~5조각 모든 순열을 만들어 봤다. decoy를 써서 정답 철자를 다른 경로로 만드는 조합은 **0**이다. 1~3조각 조합을 금칙어 목록(비속어·모욕·술·성적·폭력)과 대조하고 decoy 하나하나를 눈으로 봤다. 걸린 것은 W20이다(`fool`·`oaf`·`troll`·`cow`×3·`gin`×2·`lo`+`ser`=`loser`×2·`pork`).
- **단어 오답 길이(`length_tell`).** distractorsEn·distractorsKo 위반 **0**. W1~W21의 새 값도 0이다.
- **cue.** 정답 영어가 cue에 나온 것 **0**. ko를 되풀이한 cue는 스크립트가 9개, 눈으로 2개를 더 찾았다(W18). example에 단어가 없는 것 0.
- **distractorsEn 품사.** §7 표(약 50개).
- **chunks(105문장).** V5·V8·V9는 모두 통과한다. 구 경계를 끊은 것은 KP 9문장(§9-3), 비KP 13문장(S9)이다.
- **blank 보기 길이(v46).** 17문장의 blank 보기가 정답과 길이가 크게 다르다(0.0·0.1·0.3·2.1·3.3·9.3·10.1·10.2·12.3·13.0·14.0·14.1·14.2·15.1·17.3·18.1·20.3). v46 필드라 B에게 넘기고 고칠 것 개수에는 넣지 않았다(§10).
- **정답 칸·장면 위치 분포.** slider `answerAt` 0:7 · 1:7 · 2:7, swap 정답 칸 0:7 · 1:7 · 2:7, context 어색한 장면 0:7 · 1:7 · 2:7. N1을 반영하면 slider는 0:6 · 1:8 · 2:7이다. slider 정답이 혼자 가장 긴 것은 지금 7/21, 반영 뒤 9/21이다.
- **context(21개).** `word`가 세 장면에 모두 있는 것 21/21. 어색한 장면은 모두 듣는 사람·자리가 다르다(§4-2).
- **뉘앙스 보기 ↔ 같은 상황 문장 대조(유사도 0.72 이상).** 진짜 모순은 §2 3에 적은 것이다(swap 18 = 18.0, swap 10 = 10.4, swap 16 ≈ 16.1, slider 15 [1]·[2] ≈ 15.0, slider 6 [1] ≈ swap 6 정답, slider 18 [1] ≈ swap 18 정답). 모순이 아닌 것도 둘 걸렸다. swap 6 오답 ≈ 6.4(0.73)는 겉모양만 닮았다. swap 14 오답 `…with the surgeon later.` ≈ 14.4 `…with the whole team.`(0.79)는 오답이 "나중에·한 사람"으로 갈린다.
- **swap words.** 정답에 카드 words가 하나도 없는 것 1(swap 6, N8).
- **상황별 단어 수·고아.** 지금 상황마다 10~17개, 고아 0.
- **고친 뒤 확인(모의 반영, `_reviewA_or-surgical-fire_mock.py` → `.txt`).** W14(w-right 삭제), S1~S8의 en·words, N2·N8의 words, example 옮김(w-spread → 19.3, w-anesthesia → 8.1, K1을 받으면 w-stop·w-disconnect·w-circuit → 16.3)을 메모리에서 얹어 돌렸다. K1~K5 대안은 넣은 경우와 뺀 경우를 따로 돌렸다.
  - K를 넣지 않으면: 상황마다 서로 다른 단어 10~19개(V3 통과), 뉘앙스 `words`가 모두 그 상황 문장에 있음(V15 위반 0), 문장 words가 모두 그 문장에 있음, 모든 단어의 example에 그 단어가 있음, **고아 0**.
  - K1~K5를 모두 넣으면: 위와 같고, **고아는 w-flood 하나**다(16.1·16.4가 모두 바뀜). K2를 받으면 w-flood를 word-remove하거나(상황 16은 14개로 V3 통과) B가 다른 문장에 flood를 남긴다.

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정

keyPhrase는 학습자(수술실 간호사)가 하는 말이다. tagline은 상대(persona)가 대화 화면에서 처음 하는 말이고, 서버 롤플레이 프롬프트에도 들어간다. 21상황마다 아래를 나란히 놓고 대조했다.
- 정본 seed의 persona·tagline·brief·goals
- 첫 keyPhrase(X.0)와 order 첫 줄
- 뉘앙스 카드가 적은 화자 → 청자(slider cue·swap who·context 장면 who)

tagline과 문장·order 줄은 유사도로도 대조했다(`_reviewA_or-surgical-fire_tagsim.txt`). 같은 문자열은 6개다(15.3·16.3·17.3·18.3·19.3·20.3). 거의 같은 것은 다섯이다: 14.3 0.86 · 13.3 0.82 · 11.3 0.76 · 10.3 0.75 · 1.4 0.70.

| 상황 | persona(상대) | tagline의 목소리 | brief·goals가 말하는 학습자 | 첫 KP(X.0) | order 첫 줄 | 뉘앙스의 학습자 → 청자 | 판정 |
|---|---|---|---|---|---|---|---|
| 0 화재 삼각 | 순회간호사, `차분히 브리핑한다` | **학습자의 브리핑**(세 요소를 먼저 다 짚음) | 세 요소를 팀과 짚는 쪽 | `Let's identify our oxidizer, ignition source, and fuel.` | 0.0과 같음 | 순회 → 수술팀 | **(나)+(다)**, 역할 겹침 |
| 1 산소 농도 | 마취과 의사 | **학습자의 질문**(자기 기계의 FiO2를 간호사에게 묻는 꼴, 1.4와 0.70) | 농도를 묻는 쪽 | `What's the current oxygen concentration?` | 1.0과 같음 | 순회 → 마취과 | **(나)** |
| 2 소독제 건조 | 스크럽테크, `또박또박 확인한다` | **학습자의 말**(2.0·2.1의 "다 마를 때까지 기다리자"에 seed 수치 `three minutes`) | 건조 시간을 지키는 쪽 | `The prep needs to be fully dry before draping.` | `Let's check for any pooling before we do anything else.` | 스크럽 → 집도의 | **(다)**, 역할 겹침 |
| 3 holster | 수술기사, `간결하게 상기시킨다` | **학습자의 말**(3.0 내용 그대로) | holster를 상기시키는 쪽 | `Let's return the cautery to its holster between uses.` | `An active tip on the drapes is a fire risk.` | 스크럽 → 집도의 | **(다)+(나)** |
| 4 드레이프 산소 | 순회간호사, `팀에 제안하듯 말한다` | **학습자의 말**(4.0 내용 그대로) | 드레이프를 조정하는 쪽 | `Let's tent the drapes to prevent oxygen pooling.` | `Trapped oxygen under the drapes raises the fire risk.` | 순회 → 스크럽 | **(다)**, 역할 겹침 |
| 5 소화 도구 | 책임 간호사, `팀에게 확인 질문을 던진다` | **학습자의 질문**(5.0과 0.64) | 위치 확인을 이끄는 쪽 | `Let's confirm where the saline and extinguisher are.` | `Everyone should know our fire response plan.` | 책임 → 팀 | **(다)+(나)**, 역할 겹침 |
| 6 기도 수술 산소 | 마취과 의사, `위험을 짚으며 조율한다` | **학습자의 요청**(산소를 낮추자 = 6.1) | 산소를 낮추자고 청하는 쪽 | `Airway cases carry a high fire risk with oxygen.` | 6.0과 같음 | 순회 → 마취과 | **(나)** |
| 7 고인 소독제 | 스크럽테크, `즉시 알린다` | **학습자의 보고**(7.0과 0.66) | 고인 것을 알리고 닦는 쪽 | `There's prep pooling under the patient.` | 7.0과 같음 | 스크럽 → 순회 | **(나)**, 역할 겹침 |
| 8 소작 전 산소 | 순회간호사, `팀에 명확히 요청한다` | **학습자의 확인**(8.0 내용) | 확인을 요청하는 쪽 | `Before cautery, let's confirm the oxygen level.` | 8.0과 같음 | 순회 → 수술팀 | **(다)+(나)**, 역할 겹침 |
| 9 레이저 | 수술기사, `항목별로 확인한다` | **학습자의 말**(물품 교체 9.3, 산소 낮추기 9.1) | 물품을 준비하는 쪽 | `Let's use laser-safe drapes and an appropriate tube.` | 9.0과 같음 | 스크럽 → 순회 | **(다)**, 역할 겹침 |
| 10 두경부 산소 | 마취과 의사, `조심스럽게 조율한다` | 상대의 말이지만 학습자 문장 10.3을 먼저 함(0.75) | 위험을 말하는 쪽 | `Oxygen near the face raises the fire risk here.` | `This is a head and neck case near the oxygen source.` | 순회 → 마취과 | **✓**(약한 (다): 상대의 말이고 10.3과 0.75로 닮았을 뿐이다. 바꾼다면 아래 제안 값) |
| 11 환기 | 순회간호사, `팀에 차분히 제안한다` | **학습자의 제안**(11.3과 0.76) | 환기를 제안하는 쪽 | `Let's ventilate under the drapes before we start.` | `Trapped oxygen needs a path to escape.` | 순회 → 스크럽 | **(다)**, 역할 겹침 |
| 12 발화원 고지 | 스크럽테크, `목소리 크고`·`팀에 크게 알린다` | **학습자의 고지** | 고지하는 쪽 | `Announcing: cautery is going active now.` | `Let's keep oxygen and fuel clear of the tip.` | 스크럽 → 수술팀 | **(나)**(persona도 학습자를 묘사), 역할 겹침 |
| 13 고위험 부위 | 순회간호사, `위험을 짚어 알린다` | **학습자의 말**(13.3과 0.82) | 위험을 짚는 쪽 | `Surgery above the chest is higher fire risk.` | `This incision's above the xiphoid, so we're in a high-risk zone.` | 순회 → 수술팀 | **(나)+(다)**, 역할 겹침 |
| 14 타임아웃 평가 | 책임 간호사, `체크리스트를 짚는다` | **학습자의 말**(14.3과 0.86) | 평가를 이끄는 쪽 | `Let's run our fire risk assessment now.` | 14.0과 같음 | 책임 → 수술팀 | **(다)+(나)**, 역할 겹침 |
| 15 드레이프 발화 | 스크럽테크 panic, `다급하게 지시한다` | **학습자의 말**(=15.3). 불을 먼저 알리고 끄기 시작함 | 바로 끄는 쪽 | `Fire on the drapes — pour saline now!` | `Fire on the drapes — call it out so the whole team responds!` | 스크럽 → 팀 | **(다)**: 15.0이 지시에 대한 응답이 아니라 같은 지시를 되풀이함. 역할 겹침 |
| 16 기도 화재 | 마취과 의사 panic | 상대의 명령(=16.3) | **환기 중단·회로 분리를 "수행한다"**(마취과 일) | `Airway fire — stop the gas and disconnect the circuit!` | `Airway fire! Anesthesia, stop the gas and disconnect the circuit!` | 순회 → 마취과 | **(가)**(KP가 마취과 처치를 지시, §9-2 K1~K3) **+(다)** |
| 17 가운 불 | 순회간호사 panic, `큰 소리로 지시한다` | **학습자의 말**(=17.3) | 불을 끄는 쪽 | `Smother the flames on the patient immediately.` | 17.0과 같음 | 순회 → 스크럽 | **(나)+(다)**, 역할 겹침 |
| 18 산소 차단 | 마취과 의사 panic | 상대의 명령(=18.3, order 첫 줄과 0.72) | **"산소 공급을 즉시 차단한다"**(마취과 일) | `Shut off the oxygen at the source immediately.` | `Anesthesia, cut the oxygen — shut off the source now!` | 순회 → 마취과 | **(가)**(§9-2 K4) **+(다)** |
| 19 확산·대피 | 책임 간호사 panic, `결단력 있게 지시한다` | **학습자의 질문**(=19.3). 지휘하는 사람이 학습자에게 결정을 물음 | 판단·지휘하는 쪽 | `If we can't control it, we evacuate the patient.` | `This is spreading past the field!` | 책임 → 팀 | **(나)**(persona가 학습자를 묘사), 역할 겹침 |
| 20 화재 후 평가 | 마취과 의사 worried | 상대의 말이지만 학습자의 평가 제안(20.0)을 먼저 함(=20.3) | 평가를 청하는 쪽 | `Let's assess for airway burns and inhalation injury.` | `The fire's out — now let's assess for airway burns…` | 순회 → 마취과 | **(다)** |

**패턴 — 학습자와 상대의 직군이 겹친다(15상황).** 마취과 6상황(1·6·10·16·18·20)을 뺀 15상황에서 뉘앙스 카드는 학습자를 **persona와 같은 직군**으로 적었다. 0·4·8·11·13·17은 순회 ↔ 순회, 2·3·7·9·12·15는 스크럽 ↔ 스크럽·수술기사, 5·14·19는 책임 ↔ 책임이다. 4·7·9·11·17은 뉘앙스의 청자도 persona가 아니다. 예를 들어 7은 뉘앙스가 「스크럽 → 순회간호사」인데 persona는 Scrub Tech다. persona의 speakingStyle·personality도 학습자를 묘사한다(0 `차분히 브리핑한다`, 7 `즉시 알린다`, 12 `팀에 크게 알린다`, 13 `위험을 짚어 알린다`, 14 `체크리스트를 짚는다`, 19 `결단력 있게 지시한다`). 저작 단계의 seed가 상대 자리에 학습자의 말과 성격을 넣은 꼴이다.

**맞추는 방향(권고): persona.sub를 뉘앙스의 청자로 바꾼다.** 뉘앙스 who는 45장(slider cue·swap who·context 장면)에 걸쳐 있어서 고치기 무겁다. seed는 상황마다 한 줄이라 가볍고, DECISIONS 12-03·12-04(keyPhrase는 두고 seed를 고친다)와도 같은 길이다. 아래 제안 tagline 21개(10은 선택)는 모두 이 방향의 새 persona가 하는 말로 썼다. persona.sub를 두고 tagline만 바꾸는 길을 고르더라도 tagline은 그대로 쓸 수 있다. 다만 그 경우 같은 직군 두 사람이 남는다. 0·4·8·11·13·17은 순회간호사가 둘, 5·14·19는 책임 간호사가 둘이다. 이 겹침은 (약)으로 남는다.

**persona.sub 표기:** 정본 or.yaml의 이 주제 값은 `역할 / 성별`(예: `Circulating RN / Female`)이다. 제안 값도 같은 꼴로 쓰고, 성별은 지금 persona의 `gender`를 그대로 둬 `name`·`gender`를 바꾸지 않아도 되게 했다. 외과의는 이 주제에 영어 표기가 없어, 다른 OR 주제(or-timeout·or-count 등)가 쓰는 `집도의`로 적었다. 환자 성별은 상황 안 문장과 맞췄다(6·10 남성, 7·16·17·20 여성, 그 밖은 `the patient`).

**새 tagline의 원칙:**
- 새 수치나 새 임상 사실을 넣지 않는다. 2의 `three minutes`는 뺀다.
- 상황끼리 같은 문장을 돌려쓰지 않는다.
- 학습자의 첫 keyPhrase와 order 첫 줄이 **응답·보고**로 이어지게 한다.
- 16·18은 KP를 유지할 때와 바꿀 때(§9-2) 모두 이어지게 썼다.

| 상황 | 현재 값 | 문제 | 제안 값 | 권고 |
|---|---|---|---|---|
| 0 | sub `Circulating RN / Female` · tagline `Before we start, let's make sure we're all aware of the oxygen, the Bovie, and the drapes as our fire triangle.` · speakingStyle `차분히 브리핑한다` | 상대가 학습자의 브리핑을 먼저 다 함 | sub `Scrub Tech / Female` · speakingStyle `시작 전에 묻는다` · tagline `Before we start, anything we should cover on fire safety for this case?` | 중 |
| 1 | tagline `Can we confirm what FiO2 the patient's running at before the surgeon starts cutting?` | 마취과 의사가 자기 기계의 FiO2를 간호사에게 확인하자고 함 | tagline `We're almost ready to start — anything you need from me before the surgeon cuts?` | 중 |
| 2 | sub `Scrub Tech / Female` · tagline `Let's give the alcohol prep the full three minutes to dry before we drape.` | 학습자의 2.0·2.1을 상대가 먼저 함. seed 수치 `three minutes`(F9 최솟값, 털 있는 부위는 1시간까지) | sub `집도의` · personality `일을 빨리 진행하려 함` · speakingStyle `바로 다음 단계로 넘어간다` · tagline `Prep's on — let's get the drapes up.` | 중 |
| 3 | sub `Surgical Tech / Male` · tagline `When the Bovie's not in use, let's keep it in the holster, not on the drapes.` | 3.0과 같은 내용을 상대가 먼저 함 | sub `집도의` · personality `손이 빠름` · speakingStyle `편한 대로 한다` · tagline `I'll just set the Bovie down on the drape for a sec.` | 중 |
| 4 | sub `Circulating RN / Female` · tagline `Let's tent the drapes so oxygen doesn't build up around the surgical site.` | 4.0과 같은 내용 | sub `Scrub Tech / Female` · speakingStyle `배치를 묻는다` · tagline `How do you want the drapes set up around the patient's face?` | 중 |
| 5 | sub `Charge Nurse / Male` · tagline `Does everyone know where the saline and the fire extinguisher are before we start?` | 5.0(위치 확인)을 상대가 먼저 물음. persona가 학습자(이끄는 쪽)를 묘사 | sub `Scrub Tech / Male` · personality `준비성이 좋음` · speakingStyle `시작 전에 확인을 구한다` · tagline `We're all set up in here — anything to check before the patient comes in?` | 중 |
| 6 | tagline `For this airway case, can we bring the oxygen down before the surgeon uses cautery?` | 학습자의 요청(6.1)을 마취과 의사가 함 | tagline `It's an airway case today, and he'll need some oxygen — anything on your mind before we start?` | 중 |
| 7 | sub `Scrub Tech / Female` · tagline `There's some prep solution pooling under the patient's back — let's wick it out.` · speakingStyle `즉시 알린다` | 학습자의 보고(7.0·7.1)를 상대가 함 | sub `Circulating RN / Female` · personality `진행을 챙김` · speakingStyle `다음 단계를 묻는다` · tagline `Prep's done on my end — are you set to drape?` | 중 |
| 8 | sub `Circulating RN / Female` · tagline `Doctor's about to cauterize — can we confirm the oxygen's been adjusted first?` | 8.0(소작 전 확인)을 상대가 먼저 함 | sub `Scrub Tech / Female` · speakingStyle `준비됐다고 알린다` · tagline `Surgeon's ready to start cautery — are we good to go?` | 중 |
| 9 | sub `Surgical Tech / Male` · tagline `We're using the laser next — let's switch to laser-safe supplies and lower the oxygen.` | 9.3·9.1을 상대가 먼저 함 | sub `Circulating RN / Male` · speakingStyle `필요한 것을 묻는다` · tagline `Surgeon wants the laser next — what do you need me to bring in?` | 중 |
| 10 | tagline `This is a head and neck case near the oxygen source — let's manage the FiO2 carefully.` | 학습자 문장 10.3과 같은 말을 먼저 함(약함) | (선택) tagline `He'll be sedated on nasal cannula oxygen for this face case.` | ✓(바꾸지 않아도 됨) |
| 11 | sub `Circulating RN / Male` · tagline `Let's open up the drapes a bit so trapped oxygen can escape before cautery.` | 11.3·11.0을 상대가 먼저 함 | sub `Scrub Tech / Male` · speakingStyle `진행 상황을 알린다` · tagline `Drapes are all up — the surgeon's reaching for the Bovie.` | 중 |
| 12 | sub `Scrub Tech / Female` · personality `목소리 크고 소통 명확` · speakingStyle `팀에 크게 알린다` · tagline `Heads up, everyone — surgeon's activating the Bovie now, so watch the field.` | 고지(12.0)를 상대가 먼저 함. persona가 학습자를 묘사 | sub `집도의` · personality `집중하면 말이 짧음` · speakingStyle `필요한 것만 말한다` · tagline `Bovie, please — I'm ready to start.` | 중 |
| 13 | sub `Circulating RN / Male` · speakingStyle `위험을 짚어 알린다` · tagline `This incision's above the xiphoid, so we're in a high-risk zone for fire — let's be careful.` | 13.3·order 첫 줄을 상대가 먼저 함 | sub `Scrub Tech / Male` · speakingStyle `궁금한 것을 묻는다` · tagline `This one's a neck incision — anything special we should watch for?` | 중 |
| 14 | sub `Charge Nurse / Female` · speakingStyle `체크리스트를 짚는다` · tagline `During time-out, let's score this case's fire risk before we begin.` | 14.3을 상대가 먼저 함 | sub `집도의` · personality `빨리 시작하고 싶어 함` · speakingStyle `서둘러 넘어가려 한다` · tagline `Patient, site, and procedure are confirmed — anything else before we begin?` | 중 |
| 15 | sub `Scrub Tech / Male` · mood `panic` · speakingStyle `다급하게 지시한다` · tagline `The drape just caught — grab the saline, I'm smothering it now!` | 상대가 불을 먼저 알리고 끄기 시작함. 15.0이 응답이 아니라 되풀이가 됨. 15.3(=tagline)은 학습자(스크럽)의 말로 읽혀 **그대로 둔다** | sub `Circulating RN / Male` · mood `worried` · speakingStyle `머뭇거리며 묻는다` · tagline `Is that smoke coming off the drape?!` | 중~강 |
| 16 | tagline `Airway fire — stop ventilation, disconnect the circuit, we need to act right now!` · brief `기도 화재 발생 시 환기 중단과 회로 분리로 즉시 대응하세요.` · goals `['기도 화재에 즉시 대응한다', '환기 중단과 회로 분리를 수행한다']` | 학습자(순회간호사)에게 마취과 처치를 "수행"하게 함(F3·F5 ⑤). 상대가 학습자의 첫 말(16.0)을 먼저 함. 16.3(=tagline)은 상대의 말이라 §5-1 S3에서 고침 | brief `기도 화재를 보면 즉시 알리고, 마취과 의사가 처치하는 동안 생리식염수를 준비해 도우세요.` · goals `['기도 화재를 즉시 알린다', '생리식염수를 준비하고 마취과 의사의 기도 처치를 돕는다']` · mood `worried` · tagline `Did you hear that pop near the airway?!`(F12 이른 징후 "pop". KP를 유지해도 바꿔도 이어짐) | **강** |
| 17 | sub `Circulating RN / Female` · speakingStyle `큰 소리로 지시한다` · tagline `The patient's gown is burning — smother it, get the flames off the skin now!` | 17.0을 상대가 먼저 지시함. 17.3(=tagline)은 학습자(순회)의 말로 읽혀 **그대로 둔다** | sub `Scrub Tech / Female` · mood `panic` · speakingStyle `놀라 외친다` · tagline `Wait — her gown's smoking!` | 중 |
| 18 | tagline `Cut the oxygen — shut off the source now before this spreads!` · brief `화재 시 산소 공급을 즉시 차단해 확산을 막으세요.` · goals `['산소 공급을 즉시 차단한다', '화재 확산을 막는다']` | 학습자에게 산소 차단(마취과 일, F5 ⑤)을 "하게" 함. 상대가 18.0과 같은 명령을 먼저 함. 18.3(=tagline)은 §5-1 S4에서 고침 | brief `화재 때 환자에게 가는 산소가 차단됐는지 즉시 확인하고, 타는 드레이프를 치워 확산을 막으세요.` · goals `['산소 차단 여부를 즉시 확인받는다', '타는 드레이프를 치워 확산을 막는다']` · tagline `Flames under the drapes near the patient's face!` | **강** |
| 19 | sub `Charge Nurse / Female` · personality `위기 지휘에 강함` · speakingStyle `결단력 있게 지시한다` · tagline `This is spreading past the field — do we evacuate the room or can we knock it down?` | 지휘하는 사람이 학습자에게 결정을 물음. persona가 학습자(지휘하는 쪽)를 묘사. 19.3(=tagline)은 학습자의 말로 **그대로 둔다** | sub `Scrub Tech / Female` · personality `당황했지만 지시를 따름` · speakingStyle `다급하게 묻는다` · tagline `It's spreading past the field — what do we do?!` | 중 |
| 20 | tagline `The fire's out — now we need to assess her airway for inhalation injury before transport.` | 학습자의 평가 제안(20.0)을 상대가 먼저 함. 20.3(=tagline)은 학습자의 말로 **그대로 둔다** | tagline `Okay, it's out — the drapes are off now.` | 중 |

- persona.sub를 바꾸지 않는 상황(1·6·10·16·18·20)의 성격·기분은 16을 빼고 그대로 둬도 된다. 16은 상대가 아직 불을 확인하지 못한 장면이라 mood를 `worried`로 둔다. speakingStyle `명령을 빠르게 내린다`는 학습자가 알린 뒤의 대응으로 읽히니 둔다.
- 새 tagline과 이어지는지 확인했다(제안 tagline → 첫 KP):
  - 2 `Prep's on — let's get the drapes up.` → `The prep needs to be fully dry before draping.`
  - 12 `Bovie, please — I'm ready to start.` → `Announcing: cautery is going active now.`
  - 15 `Is that smoke coming off the drape?!` → `Fire on the drapes — pour saline now!`
  - 18 `Flames under the drapes near the patient's face!` → 유지 시 `Shut off the oxygen…`, K4 대안이면 `Is the oxygen to the patient shut off?`
  - 그 밖의 상황도 모두 응답·보고로 이어진다.

### 9-2. keyPhrase 문장 결정

63문장을 모두 판정했다. **바꾸기 권고는 다섯 개다(K1~K5).** 판정 기준은 지난 오너 결정이다. 마취과 몫은 요청·연결 꼴로, 사실이 틀린 처치는 바꾸기, 약하면 유지.

이 주제에는 같은 상황의 뉘앙스가 KP를 **오답으로** 가르치는 곳이 있다. swap 18 오답은 18.0과 같은 문자열이고, swap 16 오답은 16.1과 거의 같다. 그래서 K마다 **유지할 때 뉘앙스를 어떻게 고칠지**도 적었다(묶음 7 N10 꼴). 대안 chunks와 words는 모두 `verify_lesson_content.py` 함수로 확인했다(`_reviewA_or-surgical-fire_alt.txt`).

| K | 문장 | 현재 en | 문제 | 대안 en · chunks · words · ko | 권고 | 연쇄 영향 |
|---|---|---|---|---|---|---|
| K1 | 16.0 | `Airway fire — stop the gas and disconnect the circuit!` | [범위] 상대가 마취과 의사다. 그 사람 앞에서 그 사람의 처치(가스 중단·회로 분리)를 명령한다. TJC는 기도 화재를 멈추는 일차 책임이 마취과에 있다고 적는다(F5 ⑤). 같은 상황 swap 16 note는 "기도 처치를 간호사가 지시하는 모양"을, swap 18 note는 "마취과 의사에게 명령하는 모양"을 오답 이유로 가르친다. **반대 근거:** 위기에는 누구나 즉시 말하고(F5 ⑥) 서로 기다리지 않는다(F4). 묶음 7 K4 `Fire on the field—stop the oxygen.`은 유지됐다. 다만 그때 상대는 순회간호사였다 | `Airway fire — there are flames in the tube!` · `["Airway fire", "— there are flames", "in the tube", "!"]` · `[w-airway, w-fire, w-flame, w-tube]` · ko `기도 화재예요 — 튜브 안에 불꽃이 있어요!`. 무엇이 어디서 났는지 알리는 말로, slider 16 why·swap 16 정답과 같은 축이다 | **바꾸기(중)** | w-stop·w-disconnect·w-circuit의 example이 16.0이다. 새 16.3(S3, 세 단어를 모두 씀)으로 옮긴다. order 16 줄 1 `Airway fire! Anesthesia, stop the gas and disconnect the circuit!`을 새 16.0 꼴로(B). **유지하면:** swap 18 note의 "명령하는 모양" 이유를 "꺼졌는지 확인하지 않고 지나간다" 쪽으로 다시 써서 16.0과 부딪히지 않게 한다(K4와 함께) |
| K2 | 16.1 | `Remove the tube and flood the field with saline.` | **[사실]** 기도 화재에서 식염수는 **기도에** 붓는다. 수술 필드가 아니다(F3 원문 "Pour saline or water into the patient's airway"). **[범위]** 튜브 제거는 마취과 몫인데 마취과 의사에게 명령한다. swap 16 오답 `Please remove the tube and flood the airway with saline.`과 거의 같다(유사도 0.85). 그런데도 KP로 가르친다 | `Saline's ready for the airway once you remove the tube.` · `["Saline's ready", "for the airway", "once", "you remove the tube", "."]` · `[w-saline, w-airway, w-remove, w-tube]` · ko `튜브를 빼시면 바로 기도에 부을 생리식염수 준비됐어요.` | **바꾸기(강)** | w-remove example → 새 16.1. **w-flood가 고아가 된다**(16.4도 S8로 바뀜). word-remove 1건을 더하거나(상황 16 단어 수는 V3 이상), B가 다른 문장에 flood를 남긴다. order 16 줄 2 `Meanwhile, flood the field with saline as the tube comes out.`도 같은 [사실] 문제다 → `Meanwhile, I'll have saline ready for the airway as the tube comes out.` 꼴(B). **유지하면:** [사실] 문제가 KP에 남는다. swap 16 오답은 다른 말로 바꿔야 한다(예: `Airway fire — should we wait for the surgeon to decide?`, note `불 앞에서 결정을 미룬다`) |
| K3 | 16.2 | `Re-establish the airway once it's out.` | [범위] 기도 재확보는 마취과 몫인데 마취과 의사에게 명령한다. `it`이 불인지 튜브인지 흐리다. ASA는 불이 꺼진 뒤 **마스크로 환기를 다시 확보**한다고만 적는다(F3). 그래서 "새 튜브를 준비한다" 같은 기구를 못 박으면 새 임상 사실이 되므로 피했다 | `What do you need to re-establish the airway?` · `["What", "do you need", "to re-establish the airway", "?"]` · `[w-reestablish, w-airway]` · ko `기도를 다시 확보하는 데 무엇이 필요하세요?` | **바꾸기(중)** | w-reestablish example → 새 16.2. order 16 줄 3 `Once it's out, the airway has to be re-established.`(비인칭 서술)는 둬도 된다 |
| K4 | 18.0 | `Shut off the oxygen at the source immediately.` | ① **swap 18 오답과 같은 문자열**이다. note는 "마취과 의사에게 명령하는 모양이다. 간호사는 상태를 묻고 확인받는 쪽이 맞다"라고 한다. KP와 뉘앙스가 정면으로 어긋난다. ② [범위] 상대가 마취과 의사이고 산소 차단은 그 사람의 일이다(F5 ⑤). ③ **[사실](중)** `at the source`를 ko `근원에서`와 이 상황 dKo들이 **벽 배관 밸브**로 읽게 한다(18.0 `산소 배관 밸브는 벽에 붙습니다`, 18.1 `산소를 끊으려면 공급 밸브부터 닫습니다`, 18.2 `가스 밸브는 보통 벽 쪽에 모여 있습니다`). ASA에서 방의 의료가스 공급 차단은 **대피 뒤 마지막 단계**다. 첫 단계는 **환자에게 가는 가스 흐름을 멈추는 것**이다(F4) | `Is the oxygen to the patient shut off?` · `["Is the oxygen", "to the patient", "shut off", "?"]` · `[w-oxygen, w-shut, w-off]`(w-source는 0.0·10.3·12.1·14.1에 남음) · ko `환자에게 가는 산소가 차단됐나요?` | **바꾸기(중)** | w-shut·w-off example → 새 18.0. context 18의 OK 장면 `Is the oxygen shut off at the source?`·기록 `Oxygen shut off at the source; gas confirmed off.`를 `…to the patient…`로(C3). order 18 줄 1 `Anesthesia, cut the oxygen — shut off the source now!` → `Is the oxygen to the patient shut off?` 꼴(B). 18.0·18.1·18.2 dKo의 벽 밸브 문장(B). seed 18 brief·goals(§9-1). **유지하면:** swap 18 오답을 다른 명령으로 바꾼다(예: `Turn the gas off — I'm not asking twice!`). dKo의 벽 밸브 문장은 그래도 B가 고친다 |
| K5 | 20.2 | `We may need early intubation and ICU transfer.` | [범위](약) 삽관과 이송은 마취과·의사가 판단한다. `may`로 누그러뜨려 결정 통보는 아니다. 그래도 swap 20 오답 `We're intubating her now and sending her to the ICU.`과 같은 쪽의 말이다 | `Do we need early intubation and ICU transfer?` · `["Do we need", "early intubation", "and ICU transfer", "?"]` · `[w-early, w-intubation, w-icu, w-transfer]` · ko `조기 삽관과 중환자실 이송이 필요할까요?` | **바꾸기(약)**(유지해도 됨) | w-early·w-intubation·w-icu·w-transfer example → 새 20.2. order 20 줄 3 `If you see those, we may need…`은 B가 맞춤 |

**유지 권고(검토한 것):**
- 1.1 `Can we lower the FiO2 if it's clinically safe?`, 6.1 `Can we titrate the FiO2 down before cautery?`, 10.1 `Can we scavenge or lower the supplemental oxygen?`
  - 요청 꼴이라 9.1과 같은 기준으로 **유지**한다.
  - 10.1의 scavenge는 F2 원문("scavenging the operating field with suction")과 맞는다.
- 8.1 `Can anesthesia adjust the FiO2 now?`
  - 상대가 마취과 의사가 아니어서 3인칭 문제가 없다(현재 순회간호사, §9-1 제안은 Scrub Tech). 요청 꼴이라 **유지**한다.
- 6.2 `Let's coordinate the oxygen level with the surgeon.`
  - 연결 꼴이라 **유지**한다.
- 9.0 `Let's use laser-safe drapes and an appropriate tube.`
  - 튜브를 고르는 것은 마취과 몫이다. 다만 물품 준비 맥락이라 **유지(약)**.
- 11.2 `A minute of airflow lowers the concentration.`
  - F5 "적어도 1분"과 F2 "1~3분" 안에 들고, "충분하다"는 절대 규칙이 아니다. **유지(약)**, ko만 고친다(KO4).
- 12.0 `Announcing: cautery is going active now.`
  - 스크럽이 집도의 대신 알리는 꼴이다. ASA는 "Announce the intent to use an ignition source"라고 쓴다. **유지**.
- 13.0 `Surgery above the chest is higher fire risk.`
  - F5의 기준은 "검상돌기 위(예: head, neck, chest)"이고 `above the chest`는 그보다 좁다. 틀리지는 않아 **유지(약)**.
  - 바꾸려면 `Surgery above the xiphoid is higher fire risk.` · `["Surgery above the xiphoid", "is higher", "fire risk", "."]` · words에 `w-xiphoid` 추가(V5·V8·V9 확인). 13.3과 `xiphoid`가 겹친다.
- 14.1 `We have oxygen, an ignition source, and fuel — that's high risk.`
  - ASA 정의(발화원 + 산화제가 많은 공기)와 맞는다. 점수 도구의 문항(부위·개방 산소·발화원)과는 다르지만 틀리지 않다. **유지(약)**.
- 15.0~15.2 · 17.0~17.2 · 19.0~19.2
  - F4 순서(알리기 → 치우기·끄기 → 끄지 못하면 경보·대피)와 맞는다. **유지**.
  - 15.0은 스크럽이 순회에게 붓자고 하는 말이라 명령 꼴이어도 역할 문제가 없다.
- 18.1 `Cutting the oxidizer starves the fire.`
  - **유지**, ko만 고친다(KO1).
- 18.2 `Confirm the gas is off out loud.`
  - 명령문이지만 확인을 구하는 간호사의 몫이다. **유지(약)**.
- 20.0 `Let's assess for airway burns and inhalation injury.`
  - F4 "흡입 손상 평가"와 맞는다. **유지**.
- 20.1 `Watch for soot, stridor, or facial swelling.`
  - 마취과 의사에게 볼 것을 일러 주는 꼴이지만 약하다. **유지(약)**.
- 그 밖의 KP(0.0~0.2, 1.0·1.2, 2.0~2.2, 3.0~3.2, 4.0~4.2, 5.0~5.2, 6.0, 7.0~7.2, 8.0·8.2, 9.1·9.2, 10.0·10.2, 11.0·11.1, 12.1·12.2, 13.1·13.2, 14.0·14.2)
  - 학습자의 목소리이고 F2·F5~F9와 맞는다. **유지**.
  - 4.0 `tent`는 F8대로 권장 쪽이다. 어긋나는 것은 뉘앙스 쪽이다(N3).
  - ko만 고칠 것은 §5-2에 있다.

### 9-3. keyPhrase chunks 구 경계(보고만)

모두 V5·V8·V9를 함수로 확인했다.

| 문장 | 현재 chunks | 끊긴 곳 | 대안 chunks |
|---|---|---|---|
| 2.1 | `Let's wait / the full dry time / the manufacturer / recommends` | 관계절의 주어와 동사 | `["Let's", "wait", "the full dry time", "the manufacturer recommends", "."]` |
| 5.0 | `Let's confirm / where the saline / and extinguisher are` | 등위 명사구 | `["Let's confirm", "where the saline and extinguisher", "are", "."]` |
| 5.1 | `Everyone should know / our fire response / plan` | 명사구 | `["Everyone", "should know", "our fire response plan", "."]` |
| 6.0 | `Airway cases / carry a high / fire risk / with oxygen` | 명사구 `a high fire risk` | `["Airway cases", "carry", "a high fire risk", "with oxygen", "."]` |
| 9.1 | `Can we lower / the oxygen / before the laser / fires` | 부사절의 주어와 동사 | `["Can we lower", "the oxygen", "before", "the laser fires", "?"]` |
| 9.2 | `Everyone should wear / the right / eye protection` | 명사구 | `["Everyone", "should wear", "the right eye protection", "."]` |
| 12.0 | `Announcing: / cautery is going / active now` | `going active` | `["Announcing:", "cautery", "is going active now", "."]` |
| 13.0 | `Surgery above the chest / is higher / fire risk` | 명사구 `higher fire risk` | `["Surgery", "above the chest", "is higher fire risk", "."]` |
| 17.2 | `Cool the area / with saline / once the fire's / out` | `the fire's out` | `["Cool the area", "with saline", "once", "the fire's out", "."]` |

---

## 10. B에게 넘길 것(참고)

- **문장이 바뀌어 v46 필드를 새로 쓸 곳:** 4.4·6.4·8.3·10.4·12.3·16.3·16.4·18.3(S1~S8). KP를 바꾸면 16.0·16.1·16.2·18.0·20.2(K1~K5).
- **문장 ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳:** 1.3·3.3·3.4·17.3(S10), 18.1·3.0·4.0·11.2·2.2·0.0(KO1~KO6), K4를 유지하면 18.0(KO7).
- **distractorsKo 사실 확인:**
  - 5.0 `소화기는 압력 게이지가 초록색일 때 씁니다` — CO2 소화기에는 압력 게이지가 없다(F10, 2차 자료). 사실문으로 쓰려면 다른 세부로 바꾼다.
  - 20.1 `협착음은 숨 쉴 때 나는 높은 쌕쌕 소리입니다.` — stridor와 쌕쌕거림(wheeze)은 다른 말로 쓰인다. 이번에 출처를 조회하지 못했으니(F11) 확인해 달라.
  - 18.0·18.1·18.2의 벽 밸브 문장(`산소 배관 밸브는 벽에 붙습니다`·`산소를 끊으려면 공급 밸브부터 닫습니다`·`가스 밸브는 보통 벽 쪽에 모여 있습니다`) — `at the source`를 벽 밸브로 읽게 한다. 방 가스 차단은 대피 뒤 마지막 단계다(F4, §2 4).
- **order(이 검토 범위 밖, 눈에 띈 것):**
  - 16 줄 1 `Airway fire! Anesthesia, stop the gas and disconnect the circuit!` — 마취과 의사에게 처치를 명령. 새 16.0 꼴(알리기)로.
  - 16 줄 2 `Meanwhile, flood the field with saline as the tube comes out.` — [사실] field가 아니라 airway(F3). `Meanwhile, I'll have saline ready for the airway as the tube comes out.` 꼴로.
  - 16 줄 3 `Once it's out, the airway has to be re-established.` — 비인칭 서술이라 둬도 된다.
  - 18 줄 1 `Anesthesia, cut the oxygen — shut off the source now!` — 명령이고 `the source`가 벽 밸브로 읽힘. `Is the oxygen to the patient shut off?` 꼴로.
  - 20 줄 3 `If you see those, we may need…` — K5를 받으면 질문 꼴로 맞춘다.
  - 4 줄 2 `So let's tent the drapes and leave a small gap so oxygen can vent.` — 텐트를 해결책으로 쓴다. S1·N3과 같은 축이라 그대로 둔다.
  - 5·13 L3·L4 교환 가능성(저작 B 메모) — 확인해 달라.
- **blank 보기 길이 17건(v46):** 0.0·0.1·0.3·2.1·3.3·9.3·10.1·10.2·12.3·13.0·14.0·14.1·14.2·15.1·17.3·18.1·20.3.
- **W 반복 검사:** S3(16.3)은 19.4 `I'll call for help while you pull the alarm.`과, S4(18.3)는 15.1·15.4의 `pull the burning drape`와 꼴이 닮았다. `check_theme_repetition`(W18~W20)으로 확인해 달라.

---

## 11. 종합

화재 삼각, 소독제 건조, 홀스터, 발화원 고지, 고위험 부위, 드레이프·가운 화재의 "알리고 → 치우고 → 끄고 → 안 되면 대피" 순서는 ASA·TJC와 맞게 가르친다. 위치 분포도 고르다. 다만 **기도 화재(상황 16)와 산소 차단(상황 18)이 이 주제의 약점**이다.
- 식염수를 수술 필드에 붓게 한다(KP 16.1·비KP 16.4·order 16, [사실]).
- 간호사가 마취과 의사에게 그 사람의 처치를 명령하는 말을 KP·tagline·brief·goals·order로 가르친다.
- 같은 상황의 swap은 바로 그 말을 오답으로 가르친다.

그 밖에 고칠 것은 다음과 같다.
- slider 15·18·4의 모순과 사실 어긋남(N1~N3).
- 정답이 둘이 되는 단어 오답 5개(W1~W5).
- 모욕하는 decoy 조각(W20).
- seed 20상황의 화자 겹침(§9-1).

★와 [안전]·[범위]·[사실] 항목을 고치고, §9의 사용자 결정(K1~K5·seed)을 반영한 뒤 다시 검사를 통과하면 내보내도 된다.

**개수:** 고칠 것 **53건** = 단어 22(W1~W22) · 뉘앙스 8(N1~N8) · context 3(C1~C3) · swap ko 3(SK1~SK3) · 문장 10(S1~S10, S9는 13문장, S10은 4문장) · KP ko 7(KO1~KO7, KO7은 K4를 유지할 때만).
- **★ 14건:** W1~W5 · W14 · N1~N3 · S1~S4 · S8.
- **안전·범위·사실 15건:** [사실] N1·N3·N4·C3·S1·S8 6(S8은 [안전]도. N3·S1은 F8 2차 자료 근거이고, ★는 KP 4.0과의 모순만으로도 성립) · [범위] N2·N5·C1·C2·S2·S3·S4·S6·S7 9.
- **(약) 19건:** W13·W16·W17·N6·N7·N8·C1·C2·C3·SK1~SK3·S7·S9·S10·KO4~KO7. **(권장) 2건:** W15·W22. **(중) 3건:** W6·N4·N5.

**이와 별도로 사용자 결정:**
- **KP 63문장:** 바꾸기 5건(K2 강 [사실]+[범위] · K1·K3·K4 중 · K5 약), 나머지 58문장 유지(그중 유지(약) 6: 9.0·11.2·13.0·14.1·18.2·20.1). KP chunks 구 경계 보고 9건(§9-3).
- **seed 21상황:**
  - (가)+(다) 2: 16·18, **강**.
  - (나)+(다) 7: 0·3·5·8·13·14·17.
  - (나) 5: 1·6·7·12·19.
  - (다) 6: 2·4·9·11·15·20.
  - ✓ 1: 10(약한 (다), 바꾼다면 제안 tagline은 선택).
  - 권고 강약: 강 2 · 중~강 1(15) · 중 17 · ✓ 1(10).
  - persona.sub를 뉘앙스의 청자로 바꾸는 상황은 15곳이다(정본 표기 `역할 / 성별`, 외과의는 `집도의`). tagline은 20개를 바꾸고, brief·goals는 16·18을 바꾼다.
