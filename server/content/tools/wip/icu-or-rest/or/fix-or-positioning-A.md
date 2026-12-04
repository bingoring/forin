# or-positioning — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-positioning.yaml`(A·B 합본). 단어 136(base 147에서 11개 삭제), 상황 21(문장 124, keyPhrase 63), 뉘앙스 63(slider 21 · context 21 · swap 21 · pair 0 · reel 0).
검사기는 이미 통과했다(keyPhrase 63/63, 변경 목록 45건). 검사기 함수(`check_word_v45`·`check_sentence_v46`·`check_nuance`·`check_order`)를 직접 불러도 0건이다(`_reviewA_or-positioning_vcheck.py`). 아래에는 기계가 보지 못하는 것만 적었다. 대상 파일·정본·`in-or-positioning.json`은 수정하지 않았다. 확인용 스크립트는 `_reviewA_or-positioning_*.py`(덤프·뉘앙스 보기·기계 확인·검사기 직접 호출·대안 검증·모의 반영·tagline 대조, `_pos` 품사 표 대안의 길이·불쾌 낱말, `_tagwrong` 제안 tagline과 같은 상황 오답 나란히 보기)로만 만들었고, 출력은 같은 이름의 `.txt`에 있다.

표시:
- **[안전]** 학습자가 그대로 따라 하면 실무에서 문제가 되는 것.
- **[범위]** 간호사 업무 범위 밖. 이 주제에서는 기도와 기관 튜브, 혈압 처치(수액·승압제), 앙와위로 되돌릴지 정하는 일이 마취과 몫이다. 수술 중 다리를 내리거나 체위를 바꾸는 일은 집도의·마취과와 함께 정한다. 간호사는 알리고, 묻고, 준비하고, 눌린 곳은 바로 풀어 준다.
- **[사실]** 지침 원문과 다른 것.
- **★** 꼭 바꿀 것. **(중)** 바꾸기를 권함. **(약)** 바꾸면 좋지만 두어도 학습이 틀어지지 않는 것.

문장의 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓴다**. 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`와 order 줄도 함께 맞춘다.

## 0. 판정 기준과 원문 대조(조회일 2026-12-04)

확인 수준:
- **원문 확인** 지침·기관 문서 원문(PDF·웹)을 직접 읽었다. PDF는 `pdftotext`로 텍스트를 뽑아 읽었다.
- **2차 자료** 학회 요약·기사·검색 결과 요약으로만 확인했다. ASA 2018 권고 본문(pubs.asahq.org)은 리디렉트·403으로 열지 못했고, NCBI는 로봇 확인 화면이 떠서 열지 않았다.
- **확인 못 함** 근거를 찾지 못했다. **오류로 단정하지 않고**, 유지하거나 B에게 확인을 넘긴다.

| # | 사실 | 판정에 쓴 내용 | 출처(URL) | 확인 수준 |
|---|---|---|---|---|
| F1 | AORN 체위 포켓 카드(Guideline for Patient Positioning, 2022) | **모든 체위:** 머리 중립, 팔을 받침대에 펼 때 "place the arms in a **supinated position (ie, palms facing up)**", 받침대는 패딩하고 매트리스 높이에 맞춤, "do not abduct the arms **more than 90 degrees**", "maintain the arms and wrists in **neutral alignment**", 팔꿈치 굽힘·과신전 피하기. **앙와위:** "Place the safety strap approximately **2 inches (5 cms) above the knees**", 무릎 5~10도 굽힘, "**Elevate the patient's heels off the underlying surface**". **트렌델렌버그:** 팔은 시트로 몸 옆에 감싸거나 arm guard로 고정, 미끄럼은 폼·젤 overlay나 진공 고정 기구로 막음, "**Do not use shoulder braces**", 손목 둘레 억제대 금지. **복와위:** 쇄골~장골능 가슴 받침 둘, "**Have a stretcher readily accessible**". **쇄석위:** 억제대를 가슴·배 위에 두지 않음, 고관절 과굴곡·회전·외전 피함, 다리가 거치대 기둥(post)에 닿지 않게, "Place the patient's legs into the leg holders slowly and **simultaneously**, with at least one person positioning each leg", 내릴 때도 두 단계로 동시에. **측와위:** "Place an axillary roll under the patient's **dependent thorax, distal to the axillary fold, at the level of the seventh to ninth rib**", 두 팔은 90도 미만, 억제대는 엉덩이 위로. | https://www.aorn.org/docs/globalsurgicalconferenceexpolibraries/expo-2023/digital-bag/AORN-Positioning-Pocket-Card-042723.pdf | 원문 확인 |
| F2 | AORN Journal 2021 Spruce L, "Back to Basics 2.0: Positioning the Patient"(AORN J 114(1), DOI 10.1002/aorn.13442) | 받침대의 팔은 "palms-up position with **neutral alignment of the wrists and arms**", 90도 넘게 벌리지 않음. 몸 옆에 감싼 팔은 손바닥이 몸을 향하게. 안전대 "approximately 2 inches above the patient's knees". 트렌델렌버그에서 "personnel **should not use shoulder braces** because these can cause acromial compression resulting in a brachial plexus injury"(사례: 부서에서 지지대를 없앰). 트렌델렌버그·복와위 뒤에는 **마취 담당자가 기도를 확인**한다. 쇄석위: 수술 전 huddle에서 **수술 중 재배치 간격을 팀이 정한다**("eg, completely remove the patient's legs from the leg holders every four hours, lower the patient's legs in the leg holders every four hours"), 구획증후군 위험. 사례 문항: 간호사가 사지의 이상을 팀에 알렸는데 집도의가 "한 시간이면 끝난다"며 넘긴 것을 실무 위반으로 본다(간호사는 알리고 팀이 정한다). 복와위 환자는 빠르게 앙와위로 돌릴 침대·카트를 곁에 둔다. | https://www.aorn.org/docs/default-source/aorn/essentials/positioning-the-patient/files/aorn-journal---2021---spruce---positioning-the-patient.pdf | 원문 확인 |
| F3 | ASA 수술 중 말초신경병증 예방 실무 권고(Anesthesiology 2018;128(1):11–26, DOI 10.1097/ALN.0000000000001937) | 앙와위 팔 외전은 가능하면 90도까지. 받침대 위 팔은 **뒤침(supination) 또는 중립 전완 자세**로 척골 고랑 압박을 줄임(둘을 다른 선택지로 둠). 몸 옆에 감싼 팔은 중립 전완. 측와위에서 chest roll, 비골두 패딩. "When possible, **avoid the use of shoulder braces in a steep head-down position**". 수술 뒤 신경 기능 확인, 주기적 재평가. | https://speciality.medicaldialogues.in/prevention-of-perioperative-peripheral-neuropathies-asa-guideline · https://www.patientsafetysolutions.com/docs/January_2_2018_Preventing_Perioperative_Nerve_Injuries.htm (원문 https://pubs.asahq.org/anesthesiology/article/128/1/11/18818/ 은 열지 못함) | 2차 자료 |
| F4 | 체위 변경 때 누가 구령을 맡는가 | VUMC Open Manual of Surgery "Prone Position": "One person must clearly be in charge, **usually the anesthetist**, who will control the airway as the patient is moved." "With the anesthetist controlling the head and commanding the team…". LHSC 인공호흡 환자 복와위 절차: "**the person responsible for the airway provides the team direction regarding when to turn**", 최소 5명, 기도 담당은 머리 쪽. RCH(멜버른 아동병원) Log Roll 지침: 머리를 잡는 사람이 "in control of the roll as team leader", "the verbal initiator for any rolls/movement", 4~5명, "one, two, three, roll". → **기도·머리를 맡은 사람이 구령을 이끄는 것이 보통**이다(절대 규칙은 아님). AORN 문서에서 구령 담당을 다룬 글은 찾지 못했다. | https://www.vumc.org/global-surgical-atlas/sites/default/files/public_files/PDF/Prone%20Position.pdf · https://www.lhsc.on.ca/critical-care-trauma-centre/procedure-turning-a-ventilated-patient-prone · https://rch.org.au/rchcpg/hospital_clinical_guideline_index/Log_Roll | 원문 확인(AORN 쪽은 확인 못 함) |
| F5 | 안전대 밑 손가락 두 개 여유 | 교재 미리보기 검색 요약에 "enough space to slide two fingers comfortably under the belt"가 있다. F1·F2에는 손가락 기준이 없다. → **조임을 확인하는 방법**이지 **채우는 위치**가 아니다. | https://elsevier.health/en-US/preview/patient-positioning (검색 요약) | 2차 자료 |

**판정 기준(이 주제):**
- **위치·각도 수치.** 안전대는 무릎 위 약 2인치(F1·F2 원문). 팔 외전은 90도 미만(F1·F2·F3). 손바닥은 위(뒤침)이고, 팔과 손목은 **따로** 중립 정렬로 둔다(F1·F2). 손바닥을 위로 하는 것을 "중립 자세"라고 부르지 않는다(F3은 뒤침과 중립 전완을 다른 선택지로 둔다). 겨드랑이 롤은 겨드랑이 안이 아니라 그보다 아래 가슴 밑이다(F1).
- **트렌델렌버그.** 미끄럼은 미끄럼 방지 overlay·진공 기구와 팔 고정으로 막는다. **어깨 지지대는 쓰지 않는 것이 권고**다(F1·F2 원문, F3 2차).
- **구령.** 기도·머리를 맡은 사람이 구령을 이끄는 것이 보통이다(F4). 팀이 정하면 다른 사람이 할 수도 있다. 같은 장면에서 두 사람이 "제 구령에"라고 말하면 안 된다.
- **간호사의 말.** 혈압이 떨어지면 알리고 무엇이 필요한지 묻는다. 수액·승압제는 마취과가 정한다. 다리를 내리거나 앙와위로 되돌리는 것은 걱정을 알리고 함께 정한다(F2). 눌린 팔다리는 **바로 풀어 준다**. 위기에 도움을 부르는 것은 누구나 한다.

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 3 | 소리·철자가 닮은 말로 골랐다. 그러나 **정답으로도 맞는 오답이 2개**다(slide `glide`, displaced `misplace`). **품사가 다른 오답이 48단어에 걸쳐 약 65개**다(§7). 드문 말이 넷(flinger·abduce·timidness·reedy), 불쾌한 오답이 하나(`chick`) 있다 |
| 2 distractorsKo·다른 뜻 | 4 | 길이 위반은 없다. **정답과 거의 같은 오답 1개**(board `거치대` — 받침대와 같은 뜻), 정답 단어의 다른 뜻을 쓴 오답 2개(case `상자`, line `전선`) |
| 3 cue | 4 | 정답 영어 노출 0. **ko를 그대로 말한 cue 1개**(axillary `겨드랑이와 관련된 … 형용사`), ko를 되풀이한 cue 7개(sat·stirrup·post·anesthesia·place·unit·tube), 약한 되풀이 7개 |
| 4 chips·decoyChips | 3 | 다른 경로로 정답을 만드는 조합 0. 그러나 **불쾌한 조각이 셋**이다(w-recheck `chick`, w-prominence `nance` — 남성 동성애자를 낮잡는 속어, (약) w-injury `jerry` — 독일인을 낮잡는 옛 속어). `nance`·`jerry`는 스크립트 목록에 없어 눈으로 찾았다 |
| 5 뉘앙스 사실 | 3 | **slider 9 정답·context 9 기록·swap 9 why가 어깨 지지대를 쓰는 것으로** 가르친다(F1·F2). slider 15는 수액을 시작하는 말을 "더 센 말"로만 다루고 정답을 "알리기만"으로 둔다. slider 17은 도움 요청을 지나친 말로 가르친다. slider 19는 눌린 팔을 풀기 전에 허락을 구하는 축이 섞였다 |
| 6 뉘앙스 설계 | 3 | **정답 위치가 cue·example·why와 어긋난 slider 3개**(1·5·19). slider 13은 막연한 질문을 정답으로 둬 slider 0·1의 가르침과 어긋나고, slider 15 정답은 KP 15.0·swap 15 정답과 어긋난다. slider 10은 [0]·[1]이 같은 범위다. 비KP 3.3·5.4·16.5가 **같은 상황 swap 오답과 같은 뜻**이다. 위치 분포는 셋 다 7/7/7, context word 21/21, swap before 21/21은 좋다 |
| 7 결정 11 | 3 | 변경 45건(삭제 11·ko 11·문장 태그 23)은 모두 타당하다. 놓친 것: `noticed`(활용형 헤드워드), roll과 move의 같은 ko `이동시키다`, frame과 brace의 같은 ko `지지대`, roll·position·support의 ko 품사, w-line이 `in line`(일직선)에 붙은 태그, w-pad가 `anti-slip pad`(매트)에 붙은 태그 |

**seed(§9-1): 21상황 모두 고칠 것.** 18상황(1·2·4·6~20)은 tagline이 학습자 문장 X.3과 같은 문자열이고, 0·3·5도 학습자가 할 말을 먼저 한다. 1은 안전대 위치가 틀렸고, 3은 tagline이 KP 3.1과 반대 방법을 말한다. 상대의 말투(speakingStyle)가 학습자를 묘사하는 곳이 9상황(4·8·10·11·13·14·16·18·20)이다. keyPhrase가 상대의 목소리인 곳((가))은 없다.

---

## 2. 사실 오류·심각한 문제

1. **★ [사실] 안전대 위치가 같은 상황 안에서 둘이다.** KP 1.0 `The safety strap goes about two inches above the knees.`는 F1·F2 원문과 같다. 그런데 tagline 1과 같은 문자열인 비KP 1.3 `I'll place the safety strap two fingers above the knees — can you hold his leg?`는 "무릎 위 손가락 두 마디"다. 손가락 두 개는 조임을 재는 방법이지 위치가 아니다(F5). 1.3의 ko와 distractorsKo 둘도 `손가락 두 마디쯤`이다 → S1 · §9-1 상황 1.
2. **★ [사실] 트렌델렌버그에서 어깨 지지대를 쓰는 것으로 가르친다.** AORN은 "Do not use shoulder braces"(F1), Spruce는 그 이유가 견봉 압박으로 인한 상완신경총 손상이라고 쓴다(F2). ASA도 가능하면 피하라고 한다(F3). 지금은 다음 여덟 곳이 지지대를 쓰는 것을 전제로 한다.
   - KP 9.2 `Watch his shoulders — no pressure on the braces.` → §9-2 K2.
   - 비KP 9.4 `Let's pad the shoulder braces so they don't press too hard.` → S5.
   - slider 9 정답 `Secured, padded shoulders, pad snug: tilt?`와 example·why(`어깨 지지대`) → N3.
   - context 9 기록 `…anti-slip pad and padded shoulder braces.` → C1.
   - swap 9 why `…미끄럼 방지 패드와 어깨 지지를 확인해요.` → N9.
   - seed 9 goals[1] `어깨 지지대의 과압박을 방지한다`, order 9 줄 3 `…no pressure on the braces.` → §9-1 · §10.
3. **★ [범위] 마취과 의사·집도의 앞에서 그 사람이 정할 일을 간호사가 정한다.** 상대 앞에서 상대를 3인칭으로 부르기도 한다.
   - 15.2(KP) `I'll grab fluids and let anesthesia know.` — 상대가 마취과 의사인데 수액을 간호사가 정하고, 그 사람에게 "마취과에 알리겠다"고 한다. swap 15 오답 `I'll start a fluid bolus now, don't worry about it.`과 결이 같다 → K3.
   - 15.4 `Let's tell anesthesia his pressure is dropping.` — 같은 3인칭 → S8.
   - 16.2(KP) `…— let's lower the legs.`, 16.5 `I'll lower his legs and let the team know now.` — 수술 중 다리를 내리는 것은 함께 정한다(F2). **16.5는 swap 16 오답 `I'm lowering his legs now, I'll tell you after.`과 같은 뜻**이고, swap 16 why는 "간호사가 먼저 낮추겠다고 하는 말은 맞지 않아요"라고 가르친다 → K4 · S9.
   - 17.2(KP) `Be ready to turn him supine if we lose the airway.`, 17.5 `…we'll turn him supine immediately.` — 앙와위로 돌릴지는 마취과가 정한다(swap 17 why도 그렇게 가르친다) → K5 · S10.
   - B는 이 네 문장(15.2·16.5·17.2·17.5)의 why에 "이 문장은 말투 연습으로만 익혀요"라고 적었다. **카드가 스스로 내용이 틀렸다고 말하는 꼴**이다. 문장을 바꾸면 why도 새로 쓴다.
4. **★ 같은 상황 안에서 서로 어긋난다.** 한 카드가 옳다고 가르친 말을 다른 카드가 틀렸다고 가르친다.
   - **3.3 `I'll pad the heels so nothing presses against the mattress.`**는 swap 3 오답 `Let's pad the heels and lay them on the mattress.`과 같은 뜻이다. KP 3.0·F1은 발꿈치를 표면에서 **띄운다** → S2.
   - **5.4 `Nothing should have moved while we were inducing him.`**는 swap 5 오답 `He's asleep, so the position can't have changed.`과 같은 뜻이다. 간호사가 유도하는 꼴이기도 하다 → S3.
   - **16.5** ≈ swap 16 오답(위 3).
   - **tagline 3 `Let's float his heels on a pillow…`**는 발꿈치를 베개에 올리는 말로 읽힌다. KP 3.1 `Place a pillow under the calves, not the heels.`와 반대이고, swap 3 오답 `Put the pillow right under his heels.`과 같은 방법이다 → §9-1 상황 3.
   - **slider 1·5:** example이 [1]인데 정답은 [0]이다. 스크립트가 slider 1 [1] `Is it snug but not too tight?` ≈ KP 1.1(유사도 0.81), slider 5 [1] `Did anything shift during induction?` ≈ KP 5.2(0.75)를 오답으로 잡았다. slider 1 why는 막연한 말이 가장 약하다고 하면서 막연한 [0]을 정답으로 둔다 → N1 · N2.
   - **slider 19:** cue는 [2](`May I reposition it?`, 바로잡아도 되는지 묻기)를 묘사하고, example은 [0]과 다른 문장이며, 정답은 [0] `His arm was pressed.`(막연)이다. KP 19.1·swap 19 정답·context 19 fix는 **묻지 않고 바로 푼다** → N6.
   - **slider 15:** 정답 [0]은 "알리기만"이고 why는 언제 떨어졌는지를 덧붙이면 더 센 말이라고 한다. KP 15.0 `…right after the position change.`와 swap 15 정답 `…right after the turn. What do you need from me?`은 때를 함께 알린다. why 첫 문장은 주어가 뒤집혔다(`마취과 의사가 … 알려 줘요` → `마취과 의사에게`) → N4.
   - **slider 13:** 정답 `Is his neck all right?`(막연)이다. slider 0·1 why는 "괜찮아요?" 같은 막연한 질문을 약한 쪽으로 가르치고, context 13 OK 장면은 `Is his neck still in a neutral range…?`다 → N5.
   - **slider 17 [2]** `Tube shifted, sats falling. I'm calling for help.`을 "한꺼번에 얹은" 지나친 말로 가르친다. KP 17.1 `I need everyone to help stabilize the head.`, order 17 줄 1 `…I need help now.`과 어긋난다. 위기에 도움을 부르는 것은 맞다 → N7.
5. **(중) [사실] 2.1(KP) `Palm up, so the arm is in a neutral position.`** — 손바닥을 위로 하면 팔이 "중립 자세"가 된다고 가르친다. AORN은 손바닥 위(뒤침)와 팔·손목의 중립 정렬을 따로 쓴다(F1 "supinated position (ie, palms facing up)" · "neutral alignment", F2 "palms-up position with neutral alignment"). ASA는 뒤침과 중립 전완을 다른 선택지로 둔다(F3). seed 2 goals[1] `손바닥을 위로 한 중립 자세로`, order 2 줄 2도 같다 → K1.
6. **(중) [범위]·[사실] 구령을 한 장면에서 두 사람이 맡는다.**
   - 20: 상대(정형외과 의사) tagline `…we log-roll as one unit on my count.`과 학습자 20.2(KP) `Move only on my count.`·20.3·20.5가 모두 "제 구령"이다. 척추 손상 환자는 머리를 잡은 사람이 구령을 이끄는 것이 보통이다(F4). 20.3의 distractorsKo 하나가 이미 `통나무 굴리기에서는 머리 쪽을 맡은 사람이 보통 구령을 말해요.`라고 적어 문장과 어긋난다. swap 20 정답은 `who's calling the count and who has the head?`다 → K6 · S12 · S13.
   - 4: 상대(순회간호사) tagline `On my count, we'll roll him together…`과 말투 `명확히 구령한다`가 학습자 KP 4.0 `Let's move on my count…`과 부딪힌다. seed 4의 goals가 학습자의 구령을 목표로 두므로 상대 쪽(seed)을 고친다. 4.0은 유지한다(§9-2) → §9-1 상황 4.
7. **seed 21상황에서 tagline이 학습자의 말이거나 학습자의 다음 말을 먼저 한다** → §9-1.
8. **불쾌한 조각과 오답:** distractorsEn w-check `chick`(여성 비하 속어, 묶음 11 W21과 같음). decoyChips w-recheck `chick`, w-prominence `nance`(남성 동성애자를 낮잡는 속어), (약) w-injury `jerry` → W1 · W2.
9. **정답이 둘이 되는 오답과 같은 ko:** w-slide `glide`(미끄러지듯 움직이다), w-displace `misplace`(잘못 두다 — 튜브가 misplaced면 같은 말이 된다), w-board dKo `거치대`(받침대). 다른 뜻 dKo: w-case `상자`, w-line `전선`. 은행 안 같은 ko: w-frame `지지대(틀)`·w-brace `지지대`, w-roll `굴리다/이동시키다`·w-move `이동시키다` → W3~W9.
10. **(약)** 10.3·order 10 줄 1 `He's a big guy`(환자를 가리키는 허물없는 말), 10.4 `the bariatric bed`(수술실에서는 수술대), 19.4 `I noticed … right away.`(알리는 말이 아니라 자기 평가), 8.5 `I'll pad the axillary roll so it isn't pressing on the nerve.`(롤은 패딩하는 것이 아니라 겨드랑이를 누르지 않게 놓는 것) → S4 · S6 · S7 · S11.

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

새 distractorsEn·distractorsKo는 모두 `length_tell`로 길이를 확인했고, 새 decoyChips는 다른 경로로 정답을 만드는 조합과 불쾌한 조합이 없는지 스크립트로 확인했다(`_reviewA_or-positioning_mock.py` → `.txt`). 태그를 빼거나 더한 뒤 상황별 단어 수(V3)·뉘앙스 words(V15)·고아 단어도 같은 스크립트로 모의 반영해 봤다(§8).

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| W1 ★ | w-check `distractorsEn` `[chick, chuck]` | `chick`은 여성을 낮잡는 속어다(묶음 11 W21과 같음) | `[chase, chuck]` |
| W2 ★ | decoyChips | w-recheck `[ra, chick]`(같은 속어) · w-prominence `[pram, nance]`(`nance`는 남성 동성애자를 낮잡는 속어) · (약) w-injury `[un, jerry]`(`jerry`는 독일인을 낮잡는 옛 속어) | recheck `[ra, cheek]` · prominence `[pram, nince]` · injury `[un, jary]`(셋 다 다른 경로·불쾌 조합 0 확인. injury에 `jury`를 쓰면 `in`+`jury`로 정답이 되므로 피함) |
| W3 ★ | w-slide `distractorsEn` `[slice, glide]` | `glide`는 '미끄러지듯 움직이다'로 ko `미끄러져 내려가다`에 그대로 맞는다 | `[slice, stride]` |
| W4 ★ | w-displace `distractorsEn` `[disgrace, misplace]` | `misplace`는 '잘못된 자리에 두다'로, 튜브가 misplaced면 displaced와 같은 말이 된다. 헤드워드(`displaced`)와 꼴도 다르다 | `[disgraced, dispersed]` |
| W5 ★ | w-board `distractorsKo` `[거치대, 쿠션]` | `거치대`는 정답 `받침대`와 거의 같은 뜻이다(w-stirrup ko에도 `다리 거치대`가 있음) | `[덮개, 쿠션]` |
| W6 | w-case `distractorsKo` `[원인, 상자]` | `상자`는 case의 다른 뜻이다(묶음 11 W8과 같음) | `[원인, 병실]` |
| W7 (약) | w-line `distractorsKo` `[전선, 붕대]` | `전선`은 line의 다른 뜻(전깃줄)이다 | `[붕대, 시트]` |
| W8 ★ (결정 11, 같은 ko·품사) | w-roll ko `굴리다/이동시키다` · w-move ko `이동시키다` | ① 두 단어의 ko에 `이동시키다`가 겹쳐 듣고 뜻 고르기에서 정답이 둘이 된다. ② roll은 8문장 중 5문장(6.0·6.3·8.0·8.3·8.5 `chest rolls`·`axillary roll`)과 slider 8·swap 6이 **명사(롤 받침)**다. ③ move는 10문장 중 6문장이 자동사(`Let's move`·`Don't move`·`Move only`·`have moved`·`move together`·`We move`)라 `이동시키다`(타동)와 맞지 않는다 | roll ko `롤(굴리다)`, distractorsKo `[패드(덧대다), 띠(묶다)]`, cue 그대로(이미 "둘둘 만 받침"을 말함) · move ko `움직이다`, distractorsKo 그대로 `[멈추다, 고정하다]`. changes `{kind: word, fields: [ko]}` |
| W9 (중, 같은 ko) | w-frame ko `지지대(틀)` · w-brace ko `지지대` | 핵심어가 같다. 짝 맞추기에서 둘이 한 화면에 나오면 가를 수 없다 | **K2와 S5를 받으면 w-brace가 고아가 되어 word-remove로 풀린다**(§9-2). K2를 유지하면 brace ko `어깨 받침`, distractorsKo `[덮개, 손잡이]` |
| W10 ★ (결정 11 헤드워드) | w-notice `noticed` | 과거형 헤드워드다. 결정 11의 "활용형은 원형으로"에 걸린다. 유일한 쓰임 19.4 | en `notice`, ipa `/ˈnoʊtɪs/`, chips `[[no], [tice]]`, decoyChips `[na, tissue]` 그대로, distractorsEn `[nudge, nourish]`(동사, 길이 확인), ko `알아차리다` 그대로. example은 S11의 새 19.4(`word_appears` 확인). changes `{kind: word, fields: [en, ipa, example]}` |
| W11 (약, 결정 11 ko 품사) | w-concern `concerned` ko `우려하다` · w-worry `worried` ko `걱정하다` · w-displace `displaced` ko `이탈되다` | 세 단어 모두 문장에서 형용사(`I'm concerned`·`I'm worried`·`looks displaced`)다 | concern ko `우려하는`, distractorsKo `[확신하는, 무시하는]` · worry ko `걱정되는`, distractorsKo `[안심되는, 확신하는]` · displace ko `이탈된`, distractorsKo `[삽입된, 고정된]` |
| W12 (약, 결정 11 ko 품사) | w-position ko `자세를 잡다` · w-support ko `지지하다` | position은 10문장 중 6문장이 명사(`positioning`·`position change`·`lateral position`·`this position`·`position check`·`neutral position`)다. support는 5문장 중 3문장이 명사(`supports`·`enough support`)다 | position ko `자세(자세를 잡다)`, distractorsKo `[방향(방향을 틀다), 간격(간격을 두다)]` · support ko `지지하다(받침)`, distractorsKo `[내려놓다(바닥), 감추다(덮개)]`(길이 확인) |
| W13 (약, 형식) | w-count ko `구령/세다` · w-shift ko `밀리다/움직이다` | 다른 단어는 모두 `뜻(보충)` 꼴인데 둘만 빗금을 쓴다 | count ko `구령(세다)`, distractorsKo `[측정(재다), 표시(적다)]` · shift ko `밀리다(움직이다)`, distractorsKo `[고정되다(굳다), 가라앉다(잠기다)]`(지금 `녹아내리다`는 새 ko와 길이가 어긋나 함께 바꿈) |
| W14 ★ (결정 11, 뜻이 다른 태그) | w-line(`라인(관)`)이 20.1(KP) `Keep his head, neck, and spine in line.`·20.5 `…to keep his spine in line.`에 태그됨 | `in line`은 '일직선으로'이지 수액 라인이 아니다. 태그만 빼면 상황 20이 7단어가 되어 V3(8개)에 걸린다(모의 반영으로 확인) | **새 단어 w-inline**(`word-add`): en `in line`, ipa `/ɪn laɪn/`, ko `일직선으로`, tag `자세·정렬`, icon `compass`, chips `[[in], [line]]`, decoyChips `[en, lane]`, distractorsEn `[in time, in turn]`, distractorsKo `[비스듬히, 차례대로]`, cue `머리와 목과 척추가 꺾이지 않고 한 줄로 이어지게 — 통나무 굴리기 내내 지킨다`, example `Keep his head, neck, and spine in line.`, exKo `머리, 목, 척추를 일직선으로 유지하세요.`(20.1 ko). 20.1·20.5 words에서 w-line을 빼고 w-inline을 넣는다(changes `{kind: sentence, fields: [words]}` 둘). 상황 20은 그대로 8단어. 다른 경로·불쾌 조합 0, 길이 확인 |
| W15 (중, 결정 11, 뜻이 다른 태그) | w-pad(`패딩하다`)가 9.0(KP) `Let's check the anti-slip pad is under him.`·9.5 `I'll double-check the pad is secure…`에 태그됨 | 여기의 pad는 '미끄럼 방지 매트'(명사)다. 덧대어 감싸는 동작이 아니다 | 9.0·9.5 words에서 w-pad를 뺀다. 그러면 상황 9 문장에 w-pad가 남지 않으므로(S5로 9.4도 바뀜) **swap 9 words를 `[w-confirm, w-slip, w-tilt]`로** 줄인다(N9). 상황 9는 10~12단어(모의 반영) |
| W16 ★ cue | ko를 그대로 말하거나 되풀이한 cue | axillary `겨드랑이와 관련된 부위를 가리키는 형용사`(답을 그대로 말함) · sat `…산소포화도 수치를 줄여 부르는 말` · stirrup `…말 등자 모양 거치대`(ko `등자(다리 거치대)`의 두 말을 다 씀) · post `…받치는 기둥` · anesthesia `…없애는 마취 — 또는 그 일을 맡은 팀` · place `…바로 그 자리나 위치` · unit `…하나로 묶여…` · tube `…가는 관` | axillary `팔이 몸통에 붙는 안쪽 오목한 곳의 — 측와위에서는 그보다 조금 아래 가슴 밑에 롤을 괸다` · sat `모니터에 뜨는, 피 속 산소가 얼마나 찼는지 보여 주는 수치를 줄여 부르는 말` · stirrup `쇄석위에서 발과 종아리를 올려 거는 받침 — 말 탈 때 발을 거는 고리에서 온 이름` · post `다리 받침을 수술대에 세워 붙드는 세로 막대 — 다리가 닿으면 신경이 눌린다` · anesthesia `수술 중 아픔과 의식을 없애는 일, 또는 그 일을 맡은 의료진` · place `물건이 있어야 할 바로 그 위치 — 패딩이 여기서 벗어나면 다시 댄다` · unit `여럿이 떨어지지 않고 한 덩어리로 묶인 것 — 척추 손상 환자는 몸 전체를 이렇게 돌린다` · tube `기도에 넣어 숨길을 확보하는 가늘고 긴 통로 — 체위를 바꿀 때 가장 조심한다`. degree(`도`)는 스크립트가 잘못 잡은 것이라 그대로 둔다 |
| W17 (약) cue | ko 동사를 되풀이한 cue | check `살펴볼 때` · watch `지켜볼 때` · concern `우려를 말할 때` · worry `걱정이 될 때` · stabilize `안정된 상태로` · sedate `진정시켜` · firm `단단하고 확실하게` | check `이상이 없는지 눈과 손으로 하나하나 짚어 볼 때` · watch `눈을 떼지 않고 계속 주의를 기울이고 있을 때` · concern `문제가 생길까 마음에 걸려 의료진에게 그 위험을 꺼낼 때` · worry `나쁜 일이 생길까 마음이 놓이지 않을 때` · stabilize `흔들리거나 움직이지 않게 꼭 붙잡아 자리를 지키게 할 때` · sedate `약을 써서 의식이 흐리고 몸에 힘이 풀린 상태` · firm `흔들림 없이 꽉 쥐어 놓치지 않는 상태` |
| W18 | example·exKo | 문장 en·ko를 바꾸면 따라 바꿀 것(그 문장을 example로 쓰는 단어): 1.3 → w-leg·w-hold(S1) · 2.1 → w-palm(K1) · 3.3 → w-pad(S2) · 5.4 → w-induce(S3) · 9.2 → w-brace(K2, 받으면 삭제) · 15.2 → w-grab·w-fluid·w-anesthesia(K3, anesthesia는 삭제) · 16.2 → w-concern·w-compartment·w-syndrome·w-lower(K4) · 17.2 → w-lose(K5) · 19.4 → w-notice(S11·W10) · 20.3 → w-injury(S12) · 8.0 ko → w-axillary·w-down exKo(KO1) | 새 문장 en·ko와 같게 |
| W19 ★ (K를 받으면) | 고아 단어 | K2(9.2)·S5(9.4)를 받으면 w-brace, K3(15.2)·S8(15.4)을 받으면 w-anesthesia가 어느 문장에도 남지 않는다(모의 반영) | `{kind: word-remove, id: w-brace}` · `{kind: word-remove, id: w-anesthesia}`. swap 15 words에서도 w-anesthesia를 뺀다(N10) |
| W20 (권장) | 품사가 다른 distractorsEn(48단어, 약 65개) | §7 표 | §7의 대안 |

- **쉬운 단어(참고):** arm·leg·knee·finger·shoulder·table·blood·ready가 남았다. 목록 밖 판단분 삭제가 이미 9개라 상한(10)에 닿는다. 바꾸지 않는다.

---

## 4. 고칠 것 — 뉘앙스

### 4-1. slider·swap (pair 없음)

이 주제의 slider 축은 대부분 "막연함 → 짚어 묻기 → 한꺼번에 늘어놓기"다. 고친 scale은 이 축을 지키거나, 세기 축(조임 정도·간호사가 처치를 맡는 정도·풀기를 미루는 정도)을 약→강으로 세웠다. 새 정답 위치와 "정답이 가장 긴 것" 개수는 `_reviewA_or-positioning_alt.py`로 셌다.

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| N1 ★ | 상황 1 slider. scale `["Is the strap on all right?", "Is it snug but not too tight?", "Is it snug, and is the skin clear?"]` · answerAt 0 · example `Is it snug but not too tight?` | 정답이 막연한 [0]인데 why는 막연한 말이 가장 약하다고 하고, example은 [1]이다. [1]은 KP 1.1과 거의 같은데(0.81) 오답이 된다 | scale `["Is it snug but not too tight?", "Is it tight enough that he can't move?", "Pull it as tight as it goes, okay?"]` · answerAt **0** · example 그대로 · why `안전대는 꼭 맞되 지나치게 조이지 않아야 해요. 못 움직일 만큼 조이자거나 끝까지 당기자고 하면 피부와 신경에 압박이 가요. 조임 정도를 짚어 묻는 첫 문장이 이 장면에 맞아요.` · cue·words 그대로 |
| N2 ★ | 상황 5 slider. answerAt 0 `Does he look the same as before?` · example `Did anything shift during induction?` | cue는 "유도 중에 자세가 밀렸는지를 확인"하고 example은 [1]인데 정답은 막연한 [0]이다. [1]은 KP 5.2와 거의 같은데(0.75) 오답이 된다 | answerAt **1** · why `유도 뒤에는 근육이 풀려 자세가 밀릴 수 있어요. 전과 같아 보이냐고 막연히 물으면 어디를 볼지 흐리고, 머리·팔·엉덩이를 다 늘어놓으면 이 장면의 짧은 확인을 넘어요. 유도 중에 밀린 게 있는지 짚는 가운데 문장이 맞아요.` · scale·cue·example 그대로 |
| N3 ★ [사실] | 상황 9 slider [2] `Secured, padded shoulders, pad snug: tilt?`(정답) · example `Secured, shoulders padded, pad snug: ready to tilt?` · why `…고정·어깨 지지대·패드를 한꺼번에 확인한 뒤…` | 어깨 지지대를 쓰는 것을 정답으로 가르친다(F1·F2, §2 2) | [2] `Secured, arms tucked, pad under him: tilt?` · example `Secured, arms tucked, pad under him: ready to tilt?` · exKo `고정했고 팔도 몸 옆에 붙였고 패드도 깔았어요. 기울일까요?` · why `가파른 트렌델렌버그에서는 환자가 머리 쪽으로 미끄러질 수 있어서, 기울이기 전에 고정·팔·미끄럼 방지 패드를 함께 확인해요. 어깨 지지대는 어깨 신경을 누를 수 있어 권장되지 않아요.` · answerAt 2 그대로 |
| N4 ★ | 상황 15 slider. scale `["His pressure just dropped.", "Pressure dropped after we repositioned.", "Pressure dropped after the turn: level the table?"]` · answerAt 0 | 정답이 "알리기만"이다. KP 15.0·swap 15 정답은 **언제 떨어졌는지**를 함께 알린다. 축이 처치를 누가 맡는지를 다루지 않는다. why 첫 문장 주어가 뒤집혔다(`마취과 의사가 … 알려 줘요`) | cue `마취과 의사와: 자세를 바꾼 직후 혈압이 떨어진 것을, 언제 떨어졌는지까지 짧게 알린다.` · scale `["His pressure dropped right after we repositioned.", "Pressure dropped after the turn — I'll start fluids.", "Pressure's crashing — I'm putting him flat and running fluids wide."]` · answerAt **0** · example `His pressure dropped right after we repositioned.` · exKo `자세를 바꾼 직후에 혈압이 떨어졌어요.` · why `자세를 바꾼 직후라는 때를 함께 알리면 마취과 의사가 원인을 바로 짐작해요. 수액을 시작하겠다거나 눕히고 수액을 빨리 넣겠다고 하면 마취과가 정할 처치를 간호사가 먼저 정하는 말이 돼요.` · words 그대로(모두 상황 15 문장에 있음) |
| N5 (중) | 상황 13 slider. scale `["Is his neck all right?", "Is his neck in a neutral range?", "Neck and shoulder neutral, no over-extension?"]` · answerAt 0 | 막연한 `all right?`을 정답으로 가르친다. slider 0·1 why와 어긋나고, context 13 OK 장면은 기준(`neutral range`)을 짚는다 | cue `마취과 의사와: 환자의 목이 중립 범위 안에 있는지 기준을 짚어 확인한다.` · scale `["Is his neck in a neutral range?", "Neck neutral, shoulders down, arms under 90?", "Let's recheck every joint from head to toe."]` · answerAt **0** · example `Is his neck in a neutral range from where you are?` · exKo `거기서 보시기에 목이 중립 범위 안에 있나요?` · why `목 하나를 확인하는 장면이라 중립 범위라는 기준을 짚어 묻는 첫 문장이 맞아요. 어깨와 팔까지 늘어놓거나 온몸을 처음부터 다시 보자고 하면 지금 묻는 범위를 넘어요.` · words 그대로 |
| N6 ★ | 상황 19 slider. cue `…바로 알리면서 자세를 바로잡아도 되는지 묻는다.` · scale `["His arm was pressed.", "His arm slipped and was compressed.", "Arm slipped, compressed. May I reposition it?"]` · answerAt 0 · example `His arm was pressed against the rail.` | cue는 [2]를, 정답은 [0]을, example은 둘 다 아닌 문장을 가리킨다. 눌린 팔을 풀기 전에 허락을 구하는 [2]는 KP 19.1·swap 19 정답(바로 푼다)과 어긋난다. why `자세를 바로잡는 일은 팀과 함께 해요`도 같은 쪽으로 흐린다 | cue `마취과 의사와: 팔이 받침대에서 빠져 눌린 것을 발견하고, 무슨 일이 있었는지 짚어 알리며 바로 풀어 준다.` · scale `["His arm slipped off the board and was compressed.", "Arm's compressed — should I wait to move it?", "Arm's compressed — let's leave it till we close."]` · answerAt **0** · example `His arm slipped off the board and was compressed.` · exKo `팔이 받침대에서 빠져서 눌려 있었어요.` · why `눌린 것을 발견하면 무엇이 어떻게 눌렸는지 짧게 알리고 바로 압박을 풀어요. 옮겨도 되는지 기다리거나 수술이 끝날 때까지 두면 그동안 신경이 계속 눌려요.` · words 그대로 |
| N7 (중) [범위] | 상황 17 slider [2] `Tube shifted, sats falling. I'm calling for help.` · why `…마지막은 도움 요청까지 한꺼번에 얹어요.` | 도움을 부르는 말을 지나친 말로 가르친다. KP 17.1, order 17 줄 1(`I need help now`)과 어긋난다 | [2] `Tube shifted, sats falling — I'll re-tape the tube.` · why `산소포화도가 떨어지는 위기에서는 본 것을 짧게 사실로 알려야 마취과가 바로 대응해요. 가운데 문장이 본 것을 정확히 전해요. 막연히 이상하다고만 하면 어디를 볼지 모르고, 튜브를 직접 다시 고정하겠다고 하면 마취과의 기도 처치를 간호사가 맡는 말이 돼요.` · answerAt 1 그대로 |
| N8 (약) | 상황 10 slider. scale `["Do we have enough people?", "Do we have extra staff for this move?", "Extra staff and rated equipment, set?"]` · answerAt 0 | [0]과 [1]이 같은 범위(사람 수)라 cue `사람 수만 먼저 확인한다`에 둘 다 맞는다 | scale `["Do we have enough people?", "Enough people, and a table rated for him?", "Staff, rated table, straps, and lift: all set?"]` · answerAt 0 · why·example 그대로 |
| N9 ★ [사실] | 상황 9 swap why `…미끄럼 방지 패드와 어깨 지지를 확인해요.` · words `[w-confirm, w-slip, w-pad, w-tilt]` | 어깨 지지대(§2 2). words의 w-pad는 W15를 받으면 상황 9 문장에 남지 않는다(V15) | why `가파른 트렌델렌버그 전에는 미끄럼 방지 패드와 고정을 먼저 확인해요. 기울이는 정도와 시점은 집도의·마취과와 함께 정해요.` · words `[w-confirm, w-slip, w-tilt]`(W15를 받을 때) |
| N10 | 상황 15 swap words `[w-grab, w-fluid, w-anesthesia, w-drop]` | K3·S8을 받으면 w-anesthesia가 상황 15 문장에서 사라진다(V15). 정답 문장에도 anesthesia가 없다 | words `[w-grab, w-fluid, w-drop]`(정답에 `dropped` 있음). K3을 유지해도 그대로 써도 된다 |

**K를 유지할 때 고칠 뉘앙스:** K4를 유지하면 swap 16 why `간호사가 먼저 낮추겠다고 하는 말은 맞지 않아요`가 KP 16.2 `let's lower the legs`와 부딪힌다. why 끝을 `다리를 낮추자는 말도 집도의의 답을 듣고 함께 해요.`로 누그러뜨린다. K5를 유지하면 swap 17 why `…앙와위로 돌릴지는 마취과가 결정해요.`와 17.2가 부딪히지만 17.2를 "준비" 문장으로 읽을 수 있어 그대로 둔다.

**분포:** slider `answerAt`은 지금 0:7 · 1:7 · 2:7이다. N1~N8을 반영하면 0:6 · 1:8 · 2:7이 된다(N2만 위치가 바뀜). 정답이 혼자 가장 긴 slider는 반영 뒤 8/21로 기준(0.7) 안이다. swap 정답 칸은 0:7 · 1:7 · 2:7 그대로다.

### 4-2. context — 핸드오프 모양(v46 7번)

21개 모두 `word`가 세 장면 `en`에 있다. 어색한 장면은 21개 모두 듣는 사람이나 자리가 다른 두 장면과 다르다(유도 전 환자 14 · 깨어 있는 환자 1 · 회복실 환자 1 · 위기 중 동료에게 용어를 풀어 주기 5). 무례한 장면은 없다. 위기 다섯 장면(15·16·17·18·19)은 `Doctor, X means …` 꼴로 위기 순간에 동료에게 뜻을 풀어 준다. 장황하고 조금 가르치려 드는 말이지만, 묶음 11의 "불이 난 순간 동료에게 장황하게"와 같은 자리 차이로 본다(유지). 다만 15·16·17 fix가 같은 카드의 OK 장면과 글자까지 같아, 바로잡은 말이 새로 보여 주는 것이 없다(약, 바꾸지 않아도 됨). 어색한 장면 위치는 0:7 · 1:7 · 2:7이다. **핸드오프 모양 19개, 고칠 것 2건.**

| # | word | 문제 | 고칠 것 |
|---|---|---|---|
| C1 ★ [사실] | 9 Trendelenburg | 기록 장면 `Placed in steep Trendelenburg with anti-slip pad and padded shoulder braces.` — 어깨 지지대(§2 2) | `Placed in steep Trendelenburg with anti-slip pad; arms tucked at sides.` |
| C2 (약) | 4 count | 어색한 장면 fix `We'll turn you together, slowly, and I'll tell you before we start.` — 이 체위 변경은 기도·라인을 확보한 뒤(잠든 뒤)에 하므로 "시작 전에 말씀드리겠다"는 지킬 수 없는 약속이다 | fix `Once you're asleep, we'll turn you together, slowly and carefully.` |

### 4-3. swap `ko`

21개 모두 `before[0]`·`before[2]`가 빈 문자열이고 `before[1]`은 오답 보기 안에 있다. ko는 21개 모두 정답 문장의 뜻과 맞는다. 고칠 것은 아래 둘이고 모두 (약)이다.

| # | swap | 지금 ko | 고칠 것 |
|---|---|---|---|
| SK1 (약) | 11 | `돌리는 동안 튜브와 기도를 잡고 계신가요` — `기도를 잡다`가 어색하다 | `돌리는 동안 튜브와 기도를 맡아 주시나요?` |
| SK2 (약) | 20 | `옮기기 전에 누가 구령을 붙이고 누가 머리를 잡을지 정해요` — en은 질문인데 ko는 평서문이다 | `옮기기 전에, 구령은 누가 붙이고 머리는 누가 잡나요?` |

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장

대안 en·chunks·words는 모두 `verify_lesson_content.py` 함수(V5·V8·V9·`word_appears`)로 확인했다(`_reviewA_or-positioning_alt.txt`). 접속사와 그 절의 주어를 가르지 않게 나눴다. 바뀐 문장의 v46 필드(tag·icon·why·decoy·distractorsKo 둘·blank)는 **B가 새로 쓴다**. changes는 `{kind: sentence, fields: [en, ko, chunks, words]}`로 적는다. 모든 S는 §9의 K 결정과 상관없이 맞게 썼다(K를 유지해도 같은 상황 안에서 부딪히지 않음).

| # | 문장 | 문제 | 고칠 것(en · chunks · words · ko) | 딸린 것 |
|---|---|---|---|---|
| S1 ★ [사실] | 1.3 `I'll place the safety strap two fingers above the knees — can you hold his leg?`(= tagline 1) | 위치가 "무릎 위 손가락 두 마디"다. KP 1.0·F1·F2는 약 2인치(§2 1) | `I'll place the safety strap above the knees — can you hold his leg?` · `["I'll place", "the safety strap", "above the knees", "— can you", "hold his leg", "?"]` · `[w-strap, w-knee, w-leg, w-hold]` · `무릎 위에 안전대를 채울게요 — 다리 좀 잡아 주시겠어요?` | order 1 줄 1과 같은 뜻이 된다. w-finger는 1.2에 남는다. w-leg·w-hold example·exKo를 새 문장으로. distractorsKo 둘(`손가락 두 마디쯤`)을 B가 새로 |
| S2 ★ [사실] | 3.3 `I'll pad the heels so nothing presses against the mattress.` | swap 3 오답과 같은 뜻이다. 발꿈치는 패딩해 매트리스에 두는 것이 아니라 띄운다(F1, §2 4) | `I'll pad under his calves so his heels stay off the mattress.` · `["I'll pad", "under his calves", "so", "his heels stay off", "the mattress", "."]` · `[w-pad, w-calf, w-heel, w-mattress]` · `종아리 밑을 패딩해서 발꿈치가 매트리스에 닿지 않게 할게요.` | w-pad example·exKo를 새 문장으로(w-pad가 남아 context 3 words의 V15도 지킴, 모의 반영). w-press는 3.3에서 빠져도 다른 상황에 남는다 |
| S3 ★ | 5.4 `Nothing should have moved while we were inducing him.` | swap 5 오답 `He's asleep, so the position can't have changed.`과 같은 뜻이다. 확인을 청하는 말이 아니고, 간호사가 유도하는 꼴이다 | `His muscles relax after he's induced, so let's check his pressure points.` · `["His muscles relax", "after he's induced,", "so", "let's check", "his pressure points", "."]` · `[w-induce, w-check, w-pressure, w-point]` · `유도 뒤에는 근육이 풀리니 압력점을 확인해요.` | 꼴만 고치면(`Let's make sure nothing moved while he was being induced.`) KP 5.2 `Let's confirm nothing shifted during induction.`과 같은 말이 된다. 그래서 이유(근육이 풀림)와 seed goals[0]의 압력점을 담았다. 부위를 늘어놓지 않아 slider 5 [2]의 가르침(머리·팔·엉덩이를 다 늘어놓으면 넘친다)과도 부딪히지 않는다. swap 5 오답(`…can't have changed`)을 바로 반박한다. w-induce example·exKo를 새 문장으로. 5.4에서 w-move가 빠지지만 상황 5 뉘앙스 words에 없다(모의 반영 V15 0, 상황 5는 14단어). **지금 5.4 distractorsKo `유도하는 동안 근육에서 점점 힘이 빠져요.`는 새 문장과 뜻이 겹치니 B가 버린다** |
| S4 (약) [사실] | 8.5 `I'll pad the axillary roll so it isn't pressing on the nerve.` | 롤은 패딩하는 물건이 아니라 겨드랑이보다 아래 가슴 밑에 괴어 아래쪽 어깨·겨드랑이의 압박을 덜어 주는 받침이다(F1) | `I'll make sure the axillary roll isn't pressing into his armpit.` · `["I'll make sure", "the axillary roll", "isn't pressing", "into his armpit", "."]` · `[w-axillary, w-roll, w-press]` · `겨드랑이 롤이 겨드랑이 안을 누르지 않는지 확인할게요.` | w-pad·w-nerve는 상황 8 다른 문장에 남는다. 이 문장을 example로 쓰는 단어 없음 |
| S5 ★ [사실] | 9.4 `Let's pad the shoulder braces so they don't press too hard.` | 어깨 지지대를 쓰는 것을 전제로 한다(F1·F2, §2 2) | `Let's make sure his arms are secured at his sides before we tilt.` · `["Let's make sure", "his arms", "are secured", "at his sides", "before we tilt", "."]` · `[w-arm, w-secure, w-tilt]` · `기울이기 전에 양팔이 몸 옆에 고정됐는지 확인해요.` | F1 트렌델렌버그 1번(팔을 몸 옆에 감싸거나 arm guard로 고정)을 따른다. K2를 유지해도 둘 수 있다. example로 쓰는 단어 없음 |
| S6 (약) | 10.3 `He's a big guy — let's get extra hands and the right supports before we position him.`(= tagline 10) | 환자를 가리키는 허물없는 말이다(저작 A 메모) | `He's a larger patient — let's get extra hands and the right supports before we position him.` · `["He's a larger patient", "— let's get", "extra hands", "and the right supports", "before we position him", "."]` · words 그대로 `[w-support, w-position]` · `체구가 큰 환자분이니 자세를 잡기 전에 손과 맞는 지지대를 더 챙겨요.` | order 10 줄 1도 같은 말로(§10) |
| S7 (중) | 10.4 `Let's use the bariatric bed so we can distribute his weight evenly.` | 수술실에서 환자를 눕히는 것은 수술대다(저작 A 메모). order 10 줄 3도 같다 | `Let's use the bariatric table so we can distribute his weight evenly.` · `["Let's use", "the bariatric table", "so we can distribute", "his weight evenly", "."]` · `[w-bariatric, w-table, w-distribute, w-weight]` · `체중을 고르게 분산하려면 고체중용 수술대를 써요.` | order 10 줄 3(§10). example로 쓰는 단어 없음 |
| S8 ★ [범위] | 15.4 `Let's tell anesthesia his pressure is dropping.` | 상대가 마취과 의사인데 마취과를 3인칭으로 부른다(§2 3) | `Let's tell the surgeon his pressure is dropping.` · `["Let's tell", "the surgeon", "his pressure", "is dropping", "."]` · `[w-pressure, w-drop]` · `집도의에게 혈압이 떨어지고 있다고 알려요.` | K3도 받으면 w-anesthesia 삭제(W19)와 swap 15 words(N10) |
| S9 ★ [범위] | 16.5 `I'll lower his legs and let the team know now.` | swap 16 오답과 같은 뜻이다. 다리를 내리는 것은 함께 정한다(F2, §2 3) | `Once you give the okay, we'll lower his legs together.` · `["Once you give the okay,", "we'll lower", "his legs", "together", "."]` · `[w-lower, w-leg]` · `선생님이 괜찮다고 하시면 다리를 같이 낮출게요.` | example로 쓰는 단어 없음 |
| S10 ★ [범위] | 17.5 `If we lose the airway, we'll turn him supine immediately.` | 앙와위 전환을 간호사가 정하는 꼴이다(swap 17 why와 어긋남) | `If we lose the airway, we'll turn him supine on your call.` · `["If we lose", "the airway,", "we'll turn him supine", "on your call", "."]` · `[w-lose, w-airway, w-turn, w-supine]` · `기도를 잃으면 선생님 지시에 맞춰 앙와위로 돌릴게요.` | 복와위에서 침대를 곁에 두는 것은 간호 몫이다(F1·F2). example로 쓰는 단어 없음 |
| S11 (중) | 19.4 `I noticed the pressure on his arm right away.` | 알리는 말이 아니라 "제가 바로 알아챘어요"라는 자기 평가다(저작 A 메모). ko `팔에 눌린 압력을 바로 알아챘어요`도 번역투다 | `I just noticed the pressure on his arm.` · `["I just noticed", "the pressure", "on his arm", "."]` · `[w-notice, w-pressure, w-arm]` · `방금 팔이 눌린 걸 발견했어요.` | w-notice example·exKo(W10과 함께) |
| S12 (중) [범위] | 20.3 `He's got a possible spine injury — we log-roll as one unit on my count.`(= tagline 20) | 학습자가 "제 구령"을 맡는다. 머리를 잡은 사람이 구령을 이끄는 것이 보통이다(F4, §2 6). 이 문장의 distractorsKo 하나가 그렇게 말한다 | `He's got a possible spine injury — we log-roll as one unit on the count.` · `["He's got a possible spine injury", "— we log-roll", "as one unit", "on the count", "."]` · words 그대로 `[w-spine, w-injury, w-logroll, w-unit, w-count]` · `척추 손상 가능성이 있어요 — 구령에 맞춰 한 몸처럼 통나무 굴리듯 옮겨요.` | w-injury exKo를 새 ko로. K6을 유지해도 둘 수 있다 |
| S13 (중) [범위] | 20.5 `We move only on my count to keep his spine in line.` | S12와 같다. `in line`에 w-line 태그(W14) | `We move only on the count to keep his spine in line.` · `["We move only", "on the count", "to keep his spine", "in line", "."]` · `[w-move, w-count, w-spine, w-inline]` · `척추를 일직선으로 유지하려고 구령에 맞춰서만 움직여요.` | W14(w-inline) |
| S14 (약) | 비KP chunks 구 경계 6문장 | 1.5 `once the legs / are positioned` · 6.4 `before we turn / him prone` · 8.4 `has enough / support` · 14.5 `and who checked / it` · 16.4 `before it / gets worse` · 18.5 `before we / transfer him` | 1.5 `["I'll check", "the strap again", "once", "the legs are positioned", "."]` · 6.4 `["Make sure", "we have enough staff", "before", "we turn him prone", "."]` · 8.4 `["Let's check", "that", "the down arm", "has enough support", "."]` · 14.5 `["I'll record", "what we corrected", "and", "who checked it", "."]` · 16.4 `["Let's watch", "for any swelling", "before", "it gets worse", "."]` · 18.5 `["Everybody needs", "a firm hold", "before", "we transfer him", "."]`(모두 V5·V8·V9 확인) | changes `fields: [chunks]`. B는 decoy가 새 청크와 같지 않은지만 본다 |

**X.3 = tagline 판정(18문장):** 1.3·2.3·4.3·6.3~20.3이 tagline과 같은 문자열이다. 모두 학습자가 할 수 있는 말이다(설정·보고·제안). 고칠 것은 내용 때문인 셋(1.3 위치 S1, 10.3 표현 S6, 20.3 구령 S12)뿐이다. 저작 A 메모가 상대의 말이라고 의심한 15.3·16.3·17.3·19.3은 학습자가 하는 보고와 제안이라 **유지**한다. 19.3 `…let's reposition it now`는 KP 19.1과 같은 즉시 조치다. 바꿀 것은 tagline 쪽이다(§9-1).

### 5-2. keyPhrase 문장의 ko만 (en·chunks 그대로, changes에 `fields: [ko]`)

| # | 문장(KP) | 문제 | 새 ko | 딸린 것 |
|---|---|---|---|---|
| KO1 (약) [사실] | 8.0 `Place the axillary roll just below the down shoulder.` | `겨드랑이 롤은 아래쪽 어깨 바로 밑에 놓으세요` — `바로 밑`이 어깨 아래 겨드랑이 안으로 읽힌다. 롤은 겨드랑이 주름보다 아래, 7~9번 갈비뼈 높이에 둔다(F1). en `just below`(발 쪽으로 조금)는 그대로 둘 수 있다 | `겨드랑이 롤은 아래쪽 어깨보다 살짝 발 쪽에 놓으세요.` | distractorsKo 둘 다시. w-axillary·w-down exKo. order 8 줄 1 ko. why `just below로 위치를 아주 가깝게 정해요`도 `어깨에서 조금 내려간 곳`으로 |
| KO2 (약) | 15.1 `Let's bring the table back to neutral.` | `테이블을 다시 중립으로 되돌릴게요` — `Let's`(함께)가 `할게요`(혼자)로 옮겨졌다 | `테이블을 다시 중립으로 되돌려요.` | distractorsKo 둘의 말끝 |
| KO3 (약, K4를 유지할 때만) | 16.2 `I'm concerned about compartment syndrome — let's lower the legs.` | `다리를 낮출게요` — 같은 이유로 혼자 낮추는 말이 된다 | `구획증후군이 걱정돼요 — 다리를 낮춰요.` | distractorsKo 둘의 말끝 |

### 5-3. 변경 목록(`changes-or-positioning.yaml`, 45건) 판정

내역을 스크립트로 셌다: word-remove 11 · word ko 11 · sentence words 23 = 45.

- **word-remove 11건:** 공통 목록 2(head·hand) + 판단분 9(face·eye·neck·chest·skin·bed·team·side·extra). 판단분은 목록 밖 상한(10) 안이고 모두 간호사가 이미 아는 말이다. **타당.** 삭제 뒤 상황마다 서로 다른 단어 8개 이상(V3)도 지킨다.
- **word ko 11건:** check `살펴보다(점검하다)`(confirm `확인하다`와 가름) · record `적어 두다`(document `기록하다`와 가름) · concern `우려하다`(worry `걱정하다`와 가름) · grab `움켜잡다`(hold `붙잡다`와 가름) · slip `미끄러지다(끼워 넣다)`·slide `미끄러져 내려가다`(서로 가름) · hang `걸쳐지다(늘어지다)` · extend `펴다(신전시키다)` · tight `팽팽한(너무 조인)` · blood `혈액` · bag `빈백`. **모두 타당.** concern·worry는 품사만 더 맞추면 좋다(W11).
- **sentence words 23건:** 쉬운 단어 태그를 빼고, 9.1 `tilt the table down`의 부사 down에서 w-down을 뺐다. 묶음 11의 "뜻이 다른 태그 빼기"와 같은 기준이라 **타당.**
- **놓친 것:**
  - roll·move의 같은 ko `이동시키다`, roll의 명사 쓰임 → W8.
  - frame·brace의 같은 ko `지지대` → W9.
  - `noticed`(활용형 헤드워드) → W10.
  - w-line이 `in line`에, w-pad가 `anti-slip pad`에 붙은 태그 → W14·W15.
  - concern·worry·displace·position·support의 ko 품사, count·shift의 빗금 → W11~W13.

---

## 6. 저작자 메모 판정

**저작 A 메모(`notes-or-positioning-A.md`)**

| 메모 | 판정 |
|---|---|
| KP 1.0 — tagline(=1.3) `two fingers above the knees`와 값이 다름, 원문 판정 필요 | **1.0이 맞다.** F1·F2 원문이 "약 2인치(5cm) 위"다. 손가락 두 개는 조임을 재는 방법이다(F5, KP 1.2). 틀린 쪽은 1.3·tagline이다 → S1 · §9-1 상황 1. 1.0은 유지 |
| KP 2.1 — 뒤침을 중립이라 부르는 것이 맞는지 | **동의(중) [사실]** → K1. F1·F2는 손바닥 위와 중립 정렬을 따로 쓰고, F3은 둘을 다른 선택지로 둔다 |
| KP 4.0(4.3·4.5), 20.2(20.3·20.5) — 구령을 누가 하는지 | 4.0 **유지(약)**. 상황 4는 seed goals가 학습자의 구령을 목표로 둔다. F4의 "머리 쪽이 보통 구령"은 척추 손상 log-roll의 관행이라 일반 체위 변경에 절대 규칙은 아니다. context 4도 "누가 구령할지 정하자"를 가르친다. 그래서 상대의 `On my count`(seed)를 고친다(§9-1). 4.5는 4.0과 같은 사람의 말이라 둔다. **20.2는 바꾸기(중)** → K6. 20.3·20.5는 비KP라 고친다 → S12·S13 |
| KP 11.0 — 상대(마취과 간호사)가 같은 질문을 tagline으로 함 | **유지(약).** 학습자가 묻는 말로도 맞다. 같은 질문인 tagline을 바꾼다(§9-1 상황 11) |
| KP 15.2(15.4) — 마취과 3인칭, 수액을 간호사가 정함 | **동의** → K3(바꾸기 중) · S8 |
| KP 15.1 — 테이블을 되돌리는 결정은 집도의·마취과와 정할 일 | **유지(약).** `Let's`로 함께 하자는 제안이다. 누가 정하는지 원문으로 확인하지 못했다. ko만 `Let's`에 맞춘다 → KO2 |
| KP 16.2(16.5) — 다리를 내리는 결정 | **동의** → K4(바꾸기 중) · S9. 16.5는 swap 16 오답과 같은 뜻이라 ★ |
| KP 17.2(17.5) — 앙와위 전환은 마취과 몫 | **동의** → K5(바꾸기 중) · S10 |
| tagline과 같은 1.3·2.3·4.3·6.3~20.3, 그중 15.3·16.3·17.3·19.3·20.3은 상대가 할 말 | **부분 동의.** tagline을 모두 바꾸면 같은 문자열이 사라진다(§9-1). 문장은 모두 학습자가 할 수 있는 말이라 유지한다. 20.3만 구령 때문에 고친다(S12). 1.3·10.3은 다른 이유로 고친다(S1·S6). §5-1 X.3 판정 |
| 19.4 — 알리는 말이 아니라 자기 평가 | **동의(중)** → S11 |
| 10.4 — bed가 아니라 table | **동의(중)** → S7. order 10 줄 3도(§10) |
| 10.3 `He's a big guy` | **동의(약)** → S6. order 10 줄 1도(§10) |
| 5.4 — 평서문이고 간호사가 유도하는 꼴 | **동의, ★** → S3. swap 5 오답과 같은 뜻이기도 하다 |
| 정리: 삭제 11, ko 11, 9.1 w-down 태그 빼기 | **모두 타당**(§5-3). 놓친 것은 W8~W15 |

**저작 B 메모(`notes-or-positioning-B.md`)**

| 메모 | 판정 |
|---|---|
| 둘 다 사실문 11문장(1.1·2.0·2.1·2.5·6.1·8.3·12.2·17.4·18.3·19.2·20.5) | **B 검토 몫.** 이 검토가 2.1(K1)·20.5(S13)를 바꾸면 B가 새 문장 기준으로 다시 쓴다 |
| 설계 쟁점(1.0 위치·2.1·4.0/20.2 구령·15.2·16.2/16.5·17.2/17.5·15.3~20.3) | 판정은 위 A 메모와 같다. 다만 B는 이 네 문장(15.2·16.5·17.2·17.5)의 why에 `이 문장은 말투 연습으로만 익혀요` 꼴의 단서를 달았다. **카드가 스스로 틀렸다고 말하는 꼴**이라, 문장을 고치면 why를 새로 쓴다(§2 3·§10) |
| 마취과 페르소나에게 3인칭 `마취과에`를 쓰지 않음 | B가 쓴 필드에는 맞다. 그러나 **문장 ko 15.2·15.4 `마취과에 알릴게요`가 그대로 남아 있다** → K3·S8 |
| (메모 밖) 20.3 distractorsKo `통나무 굴리기에서는 머리 쪽을 맡은 사람이 보통 구령을 말해요` | 사실문으로는 맞지만 **문장(제 구령)과 어긋난다.** S12를 받으면 둘이 맞는다. 안 받으면 이 dKo를 다른 세부로 바꾼다(§10) |
| (메모 밖) 1.3 ko·distractorsKo `손가락 두 마디쯤` | S1과 함께 다시 쓴다 |

---

## 7. 표 — distractorsEn 품사가 다른 것, 정답으로도 맞는 오답, 정답의 다른 뜻을 쓴 오답

136단어를 모두 봤다. ★ = 꼭 바꿀 것(정답이 둘이거나 불쾌한 말). 나머지는 권장이다. 대안은 모두 `length_tell`로 길이를 확인하고 `OFFENSIVE_CHIPS`와 비속어·성적·폭력·민감 낱말 목록에 대 봤다(`_reviewA_or-positioning_pos.py` → `.txt`, 길이 위반 0, 걸림 0). 처음 고른 `bang`(성적 속어)·`abort`(의료 앱에서 민감)·`lick`·`ginger`(머리 색 비하로 쓰임)·`choke`·`cull`은 눈으로 보고 뺐다. 품사는 이 주제의 문장에서 쓰인 꼴로 판정했다.

**정답으로도 맞는 오답·정답의 다른 뜻을 쓴 오답·불쾌한 오답**

| 단어(품사) | 지금 오답 | 문제 | 대안 |
|---|---|---|---|
| ★ check(동) | chick | 여성을 낮잡는 속어(W1) | chase |
| ★ slide(동) | glide | ko `미끄러져 내려가다`에 그대로 맞음(W3) | stride |
| ★ displaced(형) | misplace · disgrace | 튜브가 misplaced면 같은 말. 둘 다 원형이라 헤드워드 꼴과도 다름(W4) | disgraced · dispersed |
| ★ board(명) | dKo 거치대 | 받침대와 거의 같은 뜻(W5) | 덮개 |
| case(명) | dKo 상자 | case의 다른 뜻(W6) | 병실 |
| (약) line(명) | dKo 전선 | line의 다른 뜻(W7) | 시트(`[붕대, 시트]`) |

**품사가 다른 오답(권장)**

| 단어(품사) | 지금 오답 | 대안 |
|---|---|---|
| straight(부·형) | strait(명) · stranger(명) | strictly · slightly |
| hang(동) | hand(명) | haul |
| supine(형) | supply(명·동) | sublime |
| drape(동) | grape(명) | scrape |
| knee(명) | need(동) · knit(동) | knot · niece |
| snug(형) | snack(명) | snide |
| tight(형) | tide(명) · title(명) | tidy · trite |
| finger(명) | flinger(드문 말) | figure |
| hold(동) | hole(명) · hood(명) | fold · hoard |
| abduct(동) | abduce(드문 말) | induct |
| board(명) | bold(형) | boar |
| secure(동) | secret(명·형) · sure(형) | seclude · sever |
| mattress(명) | maltreat(동) | actress |
| bony(형) | bonus(명) | phony |
| move(동) | mode(명) · mood(명) | prove · mope |
| watch(동) | watt(명) | wash |
| shift(동) | shaft(명) · swift(형) | sift · shove |
| free(형) | tree(명) · freeze(동) | fresh · frail |
| prone(형) | prune(명·동) · phone(명) | proud · prime |
| turn(동) | term(명) | churn |
| flex(동) | flax(명) · flux(명) | flick · fix |
| rotate(동) | rotary(형) | donate |
| down(형, `the down arm`) | dawn(명) · gown(명) | dull · damp |
| bag(명) | beg(동) | badge |
| tilt(동) | tile(명) | tint |
| weight(명) | wait(동) | freight |
| pull(동) | pill(명) | poll |
| call(동) | cell(명) · (약) cull(가축을 솎아 죽이다) | crawl · coil |
| elbow(명) | below(전치사) | eyebrow |
| extend(동) | extent(명) | attend |
| limb(명) | limp(동·형) | lime |
| document(동) | doctrine(명) | decorate |
| blood(명) | blond(형) | flood |
| drop(동) | drug(명) | prop |
| grab(동) | crab(명) | grade |
| fluid(명) | fluent(형) | fluke |
| concerned(형) | concert(명) | conceited |
| lower(동) | lover(명) · louder(형) | cower · lure |
| worried(형) | worth · worse(비교급) | wordy · weary |
| lose(동) | lone(형) | lease. `loose`는 흔히 헷갈리는 짝이라 둬도 된다(약) |
| firm(형) | farm(명) · form(명) | fine · foamy |
| lock(동) | luck(명) | lack |
| sedated(형) | secrete(동) · senate(명) | seated · sedentary |
| sign(명, `nerve signs`) | sing(동) | scene |
| noticed → notice(동) | novice(명) · notion(명) | W10을 받으면 nudge · nourish, 안 받으면 nodded · knotted |
| heel(명) | heal(동) | hall |
| pad(동) | pod(명) | pack |
| reposition(동) | repetition(명) · supposition(명) | repossess · reorganize |

그대로 둬도 되는 것: tightness `timidness`·ready `reedy`(드문 말이지만 같은 품사, 약), log-roll `log-in`·`log-out`(꼴이 같은 하이픈 낱말, 약).

---

## 8. 기계적 전수 확인 결과

스크립트는 `_reviewA_or-positioning_checks.py`(출력 `.txt`), 검사기 함수 직접 호출은 `_vcheck.py`, 대안 확인은 `_alt.py`·`_pos.py`, 고친 뒤 모의 반영은 `_mock.py`, tagline 대조는 `_tagsim.py`다. 모두 읽기 전용이다.

- **검사기 함수 직접 호출(`_vcheck.py`).** `check_word_v45`·`check_sentence_v46`·`check_nuance`·`check_order`와 V3·V5·V8·V9·V15를 지금 파일에 돌렸다. **위반 0.**
- **decoyChips × chips.** 정답 조각과 decoy로 1~5조각 모든 순열을 만들어 봤다. 정답 철자를 다른 경로로 만드는 조합은 **0**이다. 1~3조각 조합을 `OFFENSIVE_CHIPS`·금칙어 목록과 대조하고 decoy 하나하나를 눈으로 봤다. 스크립트가 `chick`(w-recheck)을, 눈으로 `nance`(w-prominence)·`jerry`(w-injury, 약)를 찾았다(W2). distractorsEn에서는 `chick`(w-check, W1).
- **단어 오답 길이(`length_tell`).** distractorsEn·distractorsKo 위반 **0**. W1~W20과 §7의 새 값도 0이다.
- **cue.** 정답 영어가 cue에 나온 것 **0**. ko를 되풀이한 cue는 스크립트가 9개를 잡았다. degree(`도`)는 잘못 잡은 것이라 8개다. 눈으로 7개(약)를 더 찾았다(W16·W17). example에 단어가 없는 것 0.
- **단어 쓰임.** 문장 words가 그 문장에 없는 것 0, example에 그 단어가 없는 것 0, 고아 0. 상황마다 서로 다른 단어 8~18개(4·20이 8개로 V3 하한).
- **chunks(124문장).** V5·V8·V9 모두 통과한다. 구 경계를 끊은 것은 KP 13문장(+약 3, §9-3), 비KP 6문장(S14)이다. 이 검토가 낸 대안 chunks도 모두 함수로 확인했다(`_alt.txt`).
- **decoy(v46).** decoy를 넣어 다른 경로로 문장을 만드는 조합 0.
- **blank(v46).** 모든 오답이 정답과 길이가 크게 다른 문장(W17) **0**. 오답 일부(하나, 10.2·13.1·13.3은 둘)만 길이가 다른 것은 14문장(0.1·3.4·5.0·5.3·10.2·11.3·13.1·13.3·15.0·16.1·17.1·18.2·19.1·19.2)이다. **오답이 그 자리에 들어가도 말이 되는 것(정답이 둘)**을 눈으로 찾았다 → B에게(§10).
  - 3.4 `Let's check the [pressure] points…` 오답 `pulse` — `pulse points`도 맞는 말이다.
  - 5.3 `Let's recheck his [alignment]…` 오답 `breathing`·`pulse` — 둘 다 유도 뒤 다시 확인할 만한 것이라 문장이 된다.
  - (약) 0.1 `…all lined up [straight]?` 오답 `knees` — 꼴은 어색하지만 `lined up knees`로 읽힐 여지.
  - (약) 11.3 `who's got the [ET tube]` 오답 `chest tube` — 흉관이 있는 환자라면 맞는 말이다.
  - (약) 15.0 `His blood [pressure] dropped` 오답 `flow` — `blood flow dropped`도 문장이 된다.
- **정답 칸·장면 위치 분포.** slider `answerAt` 0:7 · 1:7 · 2:7, swap 정답 칸 0:7 · 1:7 · 2:7, context 어색한 장면 0:7 · 1:7 · 2:7. N2(5 → 1)를 반영하면 slider는 0:6 · 1:8 · 2:7이다(N1·N4·N5·N6은 0 → 0).
- **context(21개).** `word`가 세 장면에 모두 있는 것 21/21. 어색한 장면은 모두 듣는 사람·자리가 다르다(§4-2).
- **swap before + option 이어 읽기.** 21/21 자연스럽다.
- **뉘앙스 보기 ↔ 같은 상황 문장 대조(유사도 0.72 이상).**
  - slider 1 [1] ≈ KP 1.1(0.81), slider 5 [1] ≈ KP 5.2(0.75) — 오답이 KP와 같다 → N1·N2.
  - slider 18 [1] `He's sliding toward the edge.` ≈ KP 18.0(0.76) — 오답 이유가 "주의만 끌고 무엇을 할지 빠졌다"라 KP 18.0(`Watch that side — …`)과 갈린다. **유지(약).**
  - swap 3 오답 ≈ KP 3.0(0.75) — 겉모양만 닮았다(띄우기 ↔ 매트리스에 두기). 다만 3.3이 이 오답과 **같은 뜻**이다 → S2.
  - 유사도로 안 걸린 뜻 겹침을 눈으로 찾았다: 5.4 ≈ swap 5 오답(S3), 16.5 ≈ swap 16 오답(S9), slider 15·17·19 정답·오답과 KP(§2 4).
- **고친 뒤 확인(모의 반영, `_mock.py` → `.txt`).** W8~W15의 ko·태그, w-inline 추가, S1~S13의 en·words, N9·N10의 words, example 옮김을 메모리에서 얹어 돌렸다. K1~K6은 넣은 경우와 뺀 경우를 따로 돌렸다.
  - K를 모두 받으면: 상황별 단어 수 `[18, 12, 15, 11, 8, 14, 12, 13, 15, 10, 13, 13, 13, 13, 12, 13, 13, 14, 13, 13, 8]`(V3 통과), 뉘앙스 words V15 위반 0, 문장 words·example 위반 0. **고아는 w-brace·w-anesthesia 둘**이다 → W19 word-remove.
  - K를 모두 유지하면: 상황별 단어 수 `[18, 12, 15, 11, 8, 14, 12, 13, 15, 12, 13, 13, 13, 13, 12, 14, 13, 14, 13, 13, 8]`, 위반 0, 고아 0.
  - 상황 3은 S2 대안이 w-pad를 남겨야 context 3 words(V15)를 지킨다. 그래서 S2 대안을 `I'll pad under his calves…`로 골랐다.
- **tagline(`_tagsim.txt`).** 지금 tagline은 18개가 학습자 문장 X.3과 같은 문자열이다. §9-1 제안 tagline 21개를 같은 상황의 문장·order 줄·뉘앙스 보기와 대조했다. 최대 유사도 0.51(18 제안 ↔ swap 18 오답 `He'll be fine, so just slide him over.`)이다. 이것은 상대가 서두르는 장면을 만든 것이라 의도한 것이다. 첫 KP·order 첫 줄과 겹치는 내용어는 주제 명사(safety·stirrups·turn·prone)뿐이다.

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정

keyPhrase는 학습자(수술실 간호사)가 하는 말이다. tagline은 상대(persona)가 대화 화면에서 처음 하는 말이고, 서버 롤플레이 프롬프트에도 들어간다. 21상황마다 아래를 나란히 놓고 대조했다(`_reviewA_or-positioning_seed.txt`).
- 정본 seed(`nurse/topics/or.yaml`, `theme: or-positioning`)의 persona·tagline·brief·goals
- 첫 keyPhrase(X.0)와 order 첫 줄
- 뉘앙스 카드가 적은 청자(slider cue·swap who·context 장면 who)

**slider cue와 swap who의 청자는 21상황 모두 persona.sub와 같다.** 그래서 이 주제에는 묶음 11처럼 "뉘앙스 청자와 persona가 다른" 상황이 없다. context 장면은 상황마다 세 장면 가운데 하나(어색한 장면)는 일부러 다른 청자이고, 상황 0처럼 맞는 장면에도 persona와 다른 동료(수술 테크)가 나오는 곳이 있다.

| 상황 | persona(상대) | tagline의 목소리 | brief·goals가 말하는 학습자 | 첫 KP(X.0) | order 첫 줄 | 판정 |
|---|---|---|---|---|---|---|
| 0 앙와위 정렬 | 순회간호사, `단계를 확인하며 말한다` | **학습자의 제안**(0.3·order 첫 줄 `…supine before we drape`, 0.1의 `lined up straight`) | 정렬을 맞추고 함께 확인하는 쪽 | `Let's make sure his spine is in neutral alignment.` | `Let's get him positioned supine before we drape.` | **(나)+(다)** |
| 1 안전대 | 수술 테크, `확인차 되묻는다` | **학습자 문장 1.3과 같은 문자열**. 위치가 틀렸다(손가락 두 마디, §2 1) | 안전대를 바른 위치·강도로 채우는 쪽 | `The safety strap goes about two inches above the knees.` | `I'll place the strap above the knees — can you hold his leg?` | **(나)+(다)+[사실]** |
| 2 팔 받침대 | 순회간호사, `요점을 짚어 말한다` | **=2.3**(90도 규칙을 상대가 먼저 말함) | 외전 각도와 손바닥 방향을 맞추는 쪽 | `Keep the arm abducted less than ninety degrees.` | 2.0과 같음 | **(나)+(다)** |
| 3 발꿈치 | 수술 테크, `조용히 확인한다` | **학습자의 제안**(3.0 띄우기). `float his heels on a pillow`는 베개를 발꿈치에 대는 말로 읽혀 KP 3.1과 반대이고 swap 3 오답과 같은 방법이다 | 발꿈치를 띄우는 쪽 | `Let's float the heels off the mattress.` | 3.0과 같음 | **(나)+(다)+[사실]** |
| 4 체위 변경 구령 | 순회간호사, `리더십 있음`·`명확히 구령한다` | **=4.3 `On my count…`**. persona가 학습자(구령하는 쪽)를 묘사 | 구령으로 팀 이동을 통일하는 쪽 | `Let's move on my count — one, two, three.` | `Who's got the airway, and who's got the lines?` | **(나)+(다)** |
| 5 유도 뒤 확인 | 순회간호사, `항목별로 확인한다` | **학습자의 제안**(5.0·5.3·order 첫 줄과 같은 내용) | 유도 뒤 다시 점검하는 쪽 | `Now that he's asleep, let's recheck his positioning.` | 5.0과 같음 | **(나)+(다)** |
| 6 복와위 준비 | 마취과 의사, `체크리스트처럼 말한다` | **=6.3**(≈ order 첫 줄) | 지지대·패딩·인력을 준비하는 쪽 | `Let's position the chest rolls to keep the abdomen free.` | `Let's set up the prone frame and get our chest rolls ready.` | **(나)+(다)** |
| 7 쇄석위 | 수술 테크, `동작을 맞춰 말한다` | **=7.3**(7.0 내용) | 두 다리를 함께 올리는 쪽 | `Raise both legs into the stirrups together.` | 7.0과 같음 | **(나)+(다)** |
| 8 측와위 | 순회간호사, `경험 많음`·`침착하게 지시한다` | **=8.3**. persona가 학습자(지시하는 쪽)를 묘사 | 롤·빈백을 놓고 아래 팔을 지키는 쪽 | `Place the axillary roll just below the down shoulder.` | 8.0과 같음 | **(나)+(다)** |
| 9 트렌델렌버그 | 순회간호사, `확인을 반복한다` | **=9.3**. goals[1] `어깨 지지대의 과압박을 방지한다`는 지지대를 쓰는 것을 전제한다(§2 2) | 미끄럼 방지를 확인하는 쪽 | `Let's check the anti-slip pad is under him.` | 9.0과 같음 | **(나)+(다)+[사실]** |
| 10 고체중 | 순회간호사, `신중하고 계획적`·`인력을 조직한다` | **=10.3**(`He's a big guy`). persona가 학습자를 묘사 | 인력과 장비를 갖추는 쪽 | `Let's get extra staff before we move him.` | `He's a big guy — let's get extra hands before we position him.` | **(나)+(다)** |
| 11 관·라인 | 마취과 간호사, `역할을 지정한다` | **=11.3**. KP 11.0과 같은 질문(누가 기도를 맡나)을 상대가 먼저 함. persona가 학습자를 묘사 | 담당을 나누는 쪽 | `Who's securing the airway during the turn?` | 11.3과 같음 | **(나)+(다)** |
| 12 압력점 패딩 | 수술 테크, `항목을 따라 확인한다` | **=12.3**(12.0 내용) | 압력점을 패딩하는 쪽 | `Let's pad every bony prominence.` | `Let's pad every bony prominence before the drapes go on.` | **(나)+(다)** |
| 13 과신전 | 마취과 의사, `정확히 짚어준다` | **=13.3**. persona가 학습자(짚어 주는 쪽)를 묘사. KP 13.0~13.2가 마취과 의사에게 하는 명령문이라 (가)로 읽힐 여지(약) | 관절을 중립 범위로 지키는 쪽 | `Keep the joints in a natural, neutral range.` | 13.0과 같음 | **(나)+(다)**, (가)(약) |
| 14 장시간 재점검 | 순회간호사, `책임감 강함`·`시간을 챙긴다` | **=14.3**. persona가 학습자(시간을 챙기는 쪽)를 묘사 | 주기적으로 다시 보고 기록하는 쪽 | `It's been a while — let's reassess the pressure points.` | 14.0과 같음 | **(나)+(다)** |
| 15 혈압 급강하 | 마취과 의사, `빠르게 지시한다` | **=15.3**(학습자의 보고 + 제안) | 저혈압을 알아채고 알리는 쪽 | `His blood pressure dropped right after the position change.` | `His pressure just dropped hard after we repositioned.` | **(나)+(다)** |
| 16 구획증후군 | 외과 의사, `위험 인지가 빠름`·`우려를 분명히 말한다` | **=16.3 = order 첫 줄**(학습자의 우려). persona가 학습자를 묘사. goals[1] `다리를 낮추고 팀에 보고한다`는 간호사가 정하는 꼴([범위]) | 위험을 감시하고 알리는 쪽 | `His legs have been elevated for a long time now.` | 16.3과 같음 | **(나)+(다)+[범위]** |
| 17 복와위 기도 이탈 | 마취과 의사(panic), `짧고 급하게 지시한다` | **=17.3 = order 첫 줄**(학습자의 보고와 도움 요청) | 즉시 알리고 사람을 부르는 쪽 | `The airway looks displaced and his sats are falling.` | 17.3과 같음 | **(나)+(다)** |
| 18 낙상 위험 | 이송 담당, `순발력 있음`·`급히 외친다` | **=18.3**(학습자의 경고). persona가 학습자를 묘사 | 낙상을 막고 준비 뒤에만 옮기는 쪽 | `Watch that side — he's sliding toward the edge.` | 18.0과 같음 | **(나)+(다)** |
| 19 신경 압박 | 마취과 의사, `즉시 조치를 지시한다` | **=19.3 = order 첫 줄**(학습자의 발견 보고) | 발견하고 바로 푸는 쪽 | `His arm has been compressed against the rail.` | `His arm slipped off the board and it's been compressed.` | **(나)+(다)** |
| 20 척추 log-roll | 정형외과 의사, `절차를 분명히 지시한다` | **=20.3 `…on my count`**(학습자 문장과 같고, 구령을 두 사람이 맡음, §2 6). persona가 학습자(절차를 이끄는 쪽)를 묘사 | log-roll로 옮기고 구령으로 맞추는 쪽 | `We'll log-roll him as one unit to protect the spine.` | `He's got a possible spine injury, so we'll log-roll him as one unit.` | **(나)+(다)** |

**(가)는 없다.** 63 KP 모두 학습자(간호사)가 할 수 있는 말이다. 13.0~13.2·6.2·17.1·19.1·20.1은 의사에게 하는 명령문이지만, 제안 tagline에서 상대가 학습자에게 먼저 묻거나 확인을 청하므로 응답으로 읽힌다(§9-2 유지).

**같은 직군(순회간호사 ↔ 순회간호사) 8상황(0·2·4·5·8·9·10·14) — 선택 A·B 비교.**
- 묶음 11의 **선택 A**(persona.sub를 뉘앙스 청자로)는 여기서 **바꾸는 것이 없다.** 뉘앙스 청자가 이미 `순회간호사`다. 그래서 A와 B(sub는 두고 tagline만)는 결과가 같다.
- 직군 겹침을 정말 없애려면 sub를 다른 직군(예: 수술 테크)으로 바꾸고 **뉘앙스 문자열 23곳**(slider cue 8 · swap who 8 · context 장면 who 7, 스크립트로 셈)을 함께 고쳐야 한다. 무겁고, 체위 잡기는 실제로 순회간호사 둘이 손을 맞추는 일이 흔하다.
- **권고: sub는 두고(B), tagline과 speakingStyle·personality로 상대를 "손을 보태는 동료 순회간호사"로 만든다.** 아래 제안이 그렇게 썼다. 학습자를 묘사하던 말투(`명확히 구령한다`·`침착하게 지시한다`·`인력을 조직한다`·`시간을 챙긴다`)를 상대의 말투로 바꾼다.

**새 tagline의 원칙:**
- 새 수치나 새 임상 사실을 넣지 않는다.
- 학습자의 판단·지시·보고를 먼저 말하지 않는다. 상대는 상황을 알리거나, 묻거나, 다음 단계로 넘어가자고 한다.
- 학습자의 첫 KP와 order 첫 줄이 **응답·보고**로 이어지게 한다. K1~K6을 받든 유지하든 이어지게 썼다.
- 상황끼리 같은 문장을 돌려쓰지 않는다.
- 제안 tagline 21개를 같은 상황의 swap·slider 오답, 빈칸 보기, distractorsKo와 나란히 놓고 봤다(`_reviewA_or-positioning_tagwrong.py` → `.txt`). **tagline이 먼저 말한 처치를 오답이 말해 정답이 둘이 되는 곳은 0**이다. 7·18은 상대가 틀린 쪽(한 다리씩·그냥 옮기기)을 제안해 학습자가 바로잡는 장면을 일부러 만들었다. 그 오답(swap 7 `Just lift one leg, then the other.`, swap 18 `He'll be fine, so just slide him over.`)은 학습자가 거기에 따르는 말이라 계속 오답이다.

| 상황 | 현재 값 | 문제 | 제안 값 | 권고 | 부딪히는 오답 |
|---|---|---|---|---|---|
| 0 | tagline `Let's get him supine and lined up straight before we drape.` | 학습자의 제안(0.3·order 첫 줄)을 상대가 먼저 함 | tagline `He's on the table and anesthesia's all set — where do you want to start?` | 중 | 없음 |
| 1 | tagline `I'll place the safety strap two fingers above the knees — can you hold his leg?` | 학습자 문장(1.3)이고 위치가 틀렸다 | tagline `Safety strap's here — where do you want it?` → 1.0 `…about two inches above the knees.` | **강** [사실] | 없음 |
| 2 | tagline `Let's keep his arm boards under ninety degrees to protect the brachial plexus.` · goals[1] `손바닥을 위로 한 중립 자세로 신경을 보호한다` | 90도 규칙(2.0)을 상대가 먼저 함. goals는 K1과 같은 문제 | tagline `I've put his arms out on the boards — how do they look to you?` · (K1을 받을 때) goals[1] `손바닥을 위로 두고 팔과 손목을 곧게 맞춰 신경을 보호한다` | 중 | 없음 |
| 3 | tagline `Let's float his heels on a pillow so they're off the table completely.` | 3.0을 상대가 먼저 하고, 방법이 KP 3.1과 반대로 읽힌다 | tagline `I've got a pillow here for his legs — where do you want it?` → 3.0·3.1 | 중~강 | 없음(swap 3 오답 `Put the pillow right under his heels.`은 계속 오답) |
| 4 | personality `리더십 있음` · speakingStyle `명확히 구령한다` · tagline `On my count, we'll roll him together — everybody ready?` | 학습자의 구령(4.0)을 상대가 먼저 함 | personality `협조적` · speakingStyle `지시를 받아 손을 맞춘다` · tagline `He's all set to turn whenever you're ready.` | 중 | 없음 |
| 5 | speakingStyle `항목별로 확인한다` · tagline `Now that he's under, let's recheck his alignment and all the pressure points.` | 5.0을 상대가 먼저 함 | speakingStyle `진행을 서두르는 편이다`(약) · tagline `Induction's done and anesthesia's happy — okay to start prepping?` | 중 | 없음(swap 5 오답 `We checked before induction, so we can skip it.`은 상대 제안에 따르는 말이라 계속 오답) |
| 6 | tagline `Let's set up the prone frame and get our chest rolls ready before we flip him.` | 학습자의 준비(6.3·order 첫 줄)를 상대가 먼저 함 | tagline `We're about to go prone — what do you need set up on your end?` | 중 | 없음 |
| 7 | tagline `Let's raise both legs into the stirrups at the same time to protect his hips.` | 7.0을 상대가 먼저 함 | tagline `Stirrups are up and locked — want me to start with his left leg?` → 7.0 `Raise both legs into the stirrups together.` | 중 | 없음(위 원칙 참고) |
| 8 | speakingStyle `침착하게 지시한다` · tagline `Let's secure him in the lateral position with the axillary roll placed correctly.` | 8.0을 상대가 먼저 함. 말투가 학습자 | speakingStyle `차분히 손을 보탠다` · tagline `He's over on his side now — what do you need from me?` | 중 | 없음 |
| 9 | speakingStyle `확인을 반복한다` · tagline `Before we go steep Trendelenburg, let's confirm he won't slide on the table.` · goals[1] `어깨 지지대의 과압박을 방지한다` | 9.0을 상대가 먼저 함. goals가 어깨 지지대를 전제한다(F1·F2) | speakingStyle `집도의 요청을 전한다` · tagline `The surgeon wants him steep head-down as soon as we're ready.` · goals[1] `팔을 몸 옆에 고정하고 머리 쪽으로 밀리지 않는지 살핀다` | 중~강 [사실] | 없음 |
| 10 | speakingStyle `인력을 조직한다` · tagline `He's a big guy — let's get extra hands and the right supports before we position him.` | 10.0을 상대가 먼저 함. 말투가 학습자 | speakingStyle `필요한 것을 묻는다` · tagline `Our next patient is much heavier than average — how do you want to set up?` | 중 | 없음 |
| 11 | speakingStyle `역할을 지정한다` · tagline `Before we turn him, who's got the ET tube and who's got the IV lines?` | KP 11.0과 같은 질문을 상대가 먼저 함 | speakingStyle `준비 상황을 묻는다` · tagline `We're about ready to turn him — anything you need first?` | 중 | 없음 |
| 12 | speakingStyle `항목을 따라 확인한다` · tagline `Let's pad the elbows, heels, and any bony point before the drapes go on.` | 12.0을 상대가 먼저 함 | speakingStyle `다음 단계를 묻는다` · tagline `He's positioned — should I start draping?` | 중 | 없음(swap 12 오답 `I padded him already, so we're done.`은 계속 오답) |
| 13 | speakingStyle `정확히 짚어준다` · tagline `Let's make sure his shoulder and neck aren't over-extended in this position.` | 13.3을 상대가 먼저 함. 말투가 학습자 | speakingStyle `손을 보태며 묻는다` · tagline `I'm adjusting his arm and neck — how do you want them?` | 중 | 없음 |
| 14 | speakingStyle `시간을 챙긴다` · tagline `We've been going a few hours now — let's recheck the pressure points and padding.` | 14.0을 상대가 먼저 함. 말투가 학습자 | speakingStyle `진행 상황을 전한다` · tagline `This one's turning into a long case — they're only about halfway done.` | 중 | 없음 |
| 15 | tagline `His pressure just dropped hard after we repositioned — let's level the table and check.` | 학습자의 보고(15.0)와 제안(15.1)을 상대가 먼저 함 | tagline `He's turned — I'm just re-securing the tube. How's he looking?` → 15.0 | 중 | 없음 |
| 16 | personality `위험 인지가 빠름` · speakingStyle `우려를 분명히 말한다` · tagline `His legs have been up in stirrups for hours — I'm worried about compartment syndrome.` · goals[1] `다리를 낮추고 팀에 보고한다` | 학습자의 우려(16.0~16.2·order 첫 줄)를 상대가 먼저 함. goals가 간호사가 다리를 낮추게 함 | personality `수술에 몰두함` · speakingStyle `수술에 집중한다` · tagline `We've still got a couple of hours to go on this one.` · goals[1] `다리를 낮출지 집도의와 정하고 팀에 알린다` | 중 | 없음 |
| 17 | tagline `The tube shifted while he's prone — his sats are dropping, I need help now.` | 학습자의 보고(17.0·order 첫 줄)를 상대가 먼저 함 | tagline `Something's off — can you get down and look at his face for me?` → 17.0 | 중 | 없음 |
| 18 | speakingStyle `급히 외친다` · tagline `He's sedated and sliding toward the edge — grab that side before he falls.` | 18.0을 상대가 먼저 함. 말투가 학습자 | speakingStyle `서두르는 편이다` · tagline `I've got the foot end — ready to slide him over?` → 18.0 | 중 | 없음(위 원칙 참고) |
| 19 | speakingStyle `즉시 조치를 지시한다` · tagline `His arm slipped off the board and it's been compressed — let's reposition it now.` | 학습자의 발견 보고와 조치(19.0·19.1)를 상대가 먼저 함 | speakingStyle `확인을 부탁한다`(약) · tagline `Can you check his arms from your side? I can't see them under the drapes.` → 19.0 | 중 | 없음 |
| 20 | speakingStyle `절차를 분명히 지시한다` · tagline `He's got a possible spine injury — we log-roll as one unit on my count.` | 학습자 문장(20.3)과 같고 구령을 두 사람이 맡는다 | speakingStyle `필요한 것을 짧게 말한다` · tagline `I need him on his side so I can check his back.` → 20.0 | 중 | 없음 |

- persona.sub·name·gender·mood는 21상황 모두 그대로 둔다. speakingStyle 13곳 가운데 9곳(4·8·10·11·13·14·16·18·20)은 학습자를 묘사해서, 4곳(5·9·12·19)은 새 tagline에 맞추려고 바꾼다. goals는 9·16 둘을 바꾸고, 2는 K1을 받을 때 바꾼다. brief는 (약) 3 하나만: `발꿈치의 압력을 완화하도록 패딩하세요.` → `발꿈치를 띄워 압력을 없애세요.`(F1과 KP 3.0은 발꿈치를 패딩하기보다 띄운다. goals[0]은 이미 `완전히 띄운다`).
- 새 tagline과 이어지는지 확인했다(제안 tagline → 첫 KP):
  - 1 `Safety strap's here — where do you want it?` → `The safety strap goes about two inches above the knees.`
  - 4 `He's all set to turn whenever you're ready.` → order 첫 줄 `Who's got the airway, and who's got the lines?` → 4.0 `Let's move on my count…`
  - 9 `The surgeon wants him steep head-down as soon as we're ready.` → `Let's check the anti-slip pad is under him.`
  - 16 `We've still got a couple of hours to go on this one.` → `His legs have been elevated for a long time now.`
  - 20 `I need him on his side so I can check his back.` → `We'll log-roll him as one unit to protect the spine.`
  - 그 밖의 상황도 모두 응답·보고로 이어진다.
- tagline을 모두 바꾸면 X.3이 tagline과 같은 문자열인 곳이 없어진다. X.3 자체는 학습자의 말이라 그대로 둔다(1.3·10.3·20.3만 다른 이유로 S1·S6·S12).

### 9-2. keyPhrase 문장 결정

63문장을 모두 판정했다. **바꾸기 권고는 여섯 개다(K2 강, K1·K3~K6 중).** 판정 기준은 지난 오너 결정이다. 마취과·집도의 몫은 요청·질문 꼴로, 원문과 다른 규칙은 바꾸기, 약하면 유지.

이 주제에도 같은 상황의 뉘앙스가 KP와 반대로 가르치는 곳이 있다. swap 16 why는 "간호사가 먼저 낮추겠다고 하는 말은 맞지 않아요", swap 17 why는 앙와위 전환이 마취과 판단이라고, swap 20 정답은 구령을 누가 붙일지 묻는 말이라고 가르친다. 그래서 K마다 **유지할 때 무엇을 고칠지**도 적었다. 대안 chunks와 words는 모두 `verify_lesson_content.py` 함수(V5·V8·V9·`word_appears`)로 확인했다(`_reviewA_or-positioning_alt.txt`).

| K | 문장 | 현재 en | 문제 | 대안 en · chunks · words · ko | 권고 | 연쇄 영향 |
|---|---|---|---|---|---|---|
| K1 | 2.1 | `Palm up, so the arm is in a neutral position.` | **[사실]** 손바닥을 위로 하면(뒤침) 팔이 "중립 자세"가 된다고 가르친다. AORN은 손바닥 위와 중립 정렬을 따로 적는다(F1 "supinated position (ie, palms facing up)"·"neutral alignment", F2 "palms-up position with neutral alignment"). ASA는 뒤침과 중립 전완을 다른 선택지로 둔다(F3). 같은 상황 2.5 `…bring it back to neutral`도 neutral을 "각도를 되돌린 상태"로 쓴다 | `Palm up, with the arm in neutral alignment.` · `["Palm up,", "with the arm", "in neutral alignment", "."]` · `[w-palm, w-arm, w-neutral, w-alignment]` · ko `손바닥은 위로, 팔은 중립 정렬로 두세요.` | **바꾸기(중)** | w-palm example·exKo → 새 2.1. order 2 줄 2 `Keep it palm up, with the arm in neutral alignment.` · ko `손바닥은 위로, 팔은 중립 정렬로 두세요`. seed 2 goals[1]도 함께(§9-1). 2.1에서 w-position이 빠지고 w-alignment가 들어간다(둘 다 다른 문장에 있음, 상황 2는 15단어 그대로). **유지하면** chunks만 §9-3, order 2 줄 2와 goals는 그대로 |
| K2 | 9.2 | `Watch his shoulders — no pressure on the braces.` | **[사실]** 어깨 지지대를 쓰는 것을 전제한다. AORN "Do not use shoulder braces"(F1, 원문 확인), 견봉 압박으로 상완신경총 손상(F2), ASA도 가능하면 피함(F3). **유지하면 무조건 고치는 ★ 다섯 곳(S5·N3·N9·C1·seed 9 goals)과 정면으로 어긋난다.** 묶음 11에서 원문으로 확인한 [사실] KP(16.1 식염수 부위)를 강으로 둔 것과 같은 기준이다 | `Watch his shoulders — he shouldn't slide toward the head.` · `["Watch his shoulders", "—", "he shouldn't slide", "toward the head", "."]` · `[w-watch, w-shoulder, w-slide]` · ko `어깨를 살피세요 — 머리 쪽으로 미끄러지면 안 돼요.` | **바꾸기(강)** | **w-brace가 고아가 된다**(S5와 함께) → word-remove(W19). 9.2에서 w-pressure도 빠지지만 다른 문장에 있다. order 9 줄 3 `As we tilt, watch his shoulders — he shouldn't slide toward the head.` · ko `기울이는 동안 어깨를 살피세요 — 머리 쪽으로 미끄러지면 안 돼요`. 9.2 distractorsKo(지지대)를 B가 새로. **유지하면** N3 why 끝 문장(`어깨 지지대는 … 권장되지 않아요`)이 KP와 부딪히므로 빼고, w-brace ko를 W9대로 `어깨 받침`으로 가른다 |
| K3 | 15.2 | `I'll grab fluids and let anesthesia know.` | **[범위]** 상대가 마취과 의사다. 그 사람 앞에서 "마취과에 알리겠다"(3인칭)고 하고, 수액을 간호사가 정한다. swap 15 오답 `I'll start a fluid bolus now, don't worry about it.`과 결이 같다. order 15 줄 3 `I'll bring whatever fluids you ask for.`는 이미 요청을 받는 꼴이다 | `Do you want me to grab some fluids?` · `["Do you want me", "to grab", "some fluids", "?"]` · `[w-grab, w-fluid]` · ko `제가 수액을 가져올까요?` | **바꾸기(중)** | w-grab·w-fluid example·exKo → 새 15.2. **w-anesthesia가 고아가 된다**(S8과 함께) → word-remove(W19), swap 15 words에서도 뺀다(N10). B는 why 단서 `말투 연습으로만`을 지운다. **유지하면** ko `수액을 가져오고 마취과에 알릴게요`의 3인칭은 en과 같아 그대로 둘 수밖에 없다 |
| K4 | 16.2 | `I'm concerned about compartment syndrome — let's lower the legs.` | **[범위]** 상대가 외과 의사이고, 수술 중 다리를 내리는 것은 함께 정한다(F2). swap 16 why는 간호사가 먼저 낮추겠다는 말을 오답으로 가르치고, slider 16·swap 16 정답·order 16 줄 2는 모두 묻는 꼴이다 | `I'm concerned about compartment syndrome — can we lower the legs?` · `["I'm concerned", "about compartment syndrome", "— can we lower", "the legs", "?"]` · words 그대로 `[w-concern, w-compartment, w-syndrome, w-lower, w-leg]` · ko `구획증후군이 걱정돼요 — 다리를 낮춰도 될까요?` | **바꾸기(중)** | w-concern·w-compartment·w-syndrome·w-lower example·exKo → 새 16.2. 반대 근거: `Let's`는 함께 하자는 제안이라 결정 통보는 아니다. **유지하면** ko만 KO3(`…다리를 낮춰요`)으로 맞추고, swap 16 why는 "먼저 낮추겠다"는 오답 쪽만 가리키니 그대로 둔다 |
| K5 | 17.2 | `Be ready to turn him supine if we lose the airway.` | **[범위]** 상대가 마취과 의사다. 앙와위로 돌릴지는 그 사람이 정하는데(swap 17 why, order 17 줄 4 `Tell us if you want him turned supine…`), 그 사람에게 준비하라고 명령한다. 반대 근거: 위기에 누구나 하는 대비 말이고, 복와위에서 침대를 곁에 두는 것은 간호 몫이다(F1·F2) | `Should we get ready to turn him supine if we lose the airway?` · `["Should we get ready", "to turn him supine", "if we lose", "the airway", "?"]` · words 그대로 `[w-ready, w-turn, w-supine, w-lose, w-airway]` · ko `기도를 잃으면 앙와위로 돌릴 준비를 할까요?` | **바꾸기(중)** | w-lose example·exKo → 새 17.2. B는 why 단서를 지운다. **유지하면** S10(`…on your call`)과 함께 두어도 부딪히지 않는다 |
| K6 | 20.2 | `Move only on my count.` | **[범위]·[사실]** 상대(정형외과 의사)의 tagline도 `on my count`라 구령을 두 사람이 맡는다. 척추 손상 log-roll은 머리를 잡은 사람이 구령을 이끄는 것이 보통이다(F4). swap 20 정답은 `who's calling the count and who has the head?`이고, 20.3 distractorsKo도 머리 쪽이 구령한다고 적는다 | `Move only on the count.` · `["Move", "only", "on the count", "."]` · `[w-move, w-count]` · ko `구령에 맞춰서만 움직이세요.` | **바꾸기(중)** | order 20 줄 3 `Everyone ready? Move only on the count.` · ko `다들 준비됐나요? 구령에 맞춰서만 움직이세요`. S12·S13과 같은 꼴이 된다. **유지하면** 학습자가 구령을 맡는 것으로 정하고, 20.3 distractorsKo(머리 쪽이 구령)를 다른 세부로 바꾸고, seed 20 tagline에서 구령을 뺀다(§9-1 제안은 이미 뺐음) |

**유지 권고(57문장):**
- **4.0 `Let's move on my count — one, two, three.`** — **유지(약).** 상황 4는 일반 체위 변경이고 seed goals가 학습자의 구령을 목표로 둔다. F4의 "머리 쪽이 구령"은 척추 손상 log-roll의 관행이다. 부딪히는 것은 상대의 `On my count`라 seed를 고친다(§9-1). 4.3·4.5도 같은 사람의 말이라 둔다.
- **8.0 `Place the axillary roll just below the down shoulder.`** — **유지(약).** en `just below`는 F1(겨드랑이 주름보다 아래)과 어긋나지 않는다. ko만 KO1.
- **11.0 `Who's securing the airway during the turn?`** — **유지(약).** 학습자가 묻는 말로도 맞다. 같은 질문인 tagline을 바꾼다(§9-1 상황 11).
- **15.1 `Let's bring the table back to neutral.`** — **유지(약).** `Let's`로 함께 하자는 제안이다. 누가 정하는지 원문으로 확인하지 못했다. ko만 KO2.
- **1.0·1.1·1.2** — F1·F2(2인치 위, 꼭 맞되 지나치지 않게)와 맞다. 1.2(손가락 두 개)는 F5 2차 자료이고 why가 기관 지침이라고 적는다. **유지**. 틀린 쪽은 1.3·tagline이다(S1).
- **2.0·2.2** — F1·F2·F3(90도 미만, 상완신경총)과 맞다. **유지**.
- **3.0·3.1·3.2** — F1(발꿈치를 띄우고 베개는 종아리 밑)과 맞다. **유지**. 어긋나는 것은 3.3·tagline이다(S2·§9-1).
- **6.2 · 13.0~13.2 · 17.1 · 19.1 · 20.1** — 의사에게 하는 명령문이다. 6.2·13.x는 제안 tagline에서 상대가 학습자에게 먼저 묻는다. 17.1(도움 요청)·19.1(눌린 팔을 바로 풂)은 위기에 누구나 즉시 하는 말이다. 20.1은 log-roll에 함께 손을 댄 모두에게 하는 말이다. **유지**.
- **9.0** — 미끄럼 방지 패드 확인은 F1과 맞다. 태그만 W15. **유지**.
- **17.0** — 본 것을 그대로 알리는 말. **유지**(chunks만 §9-3, 약).
- 그 밖의 KP(0.0~0.2, 4.1·4.2, 5.0~5.2, 6.0·6.1, 7.0~7.2, 8.1·8.2, 9.1, 10.0~10.2, 11.1·11.2, 12.0~12.2, 14.0~14.2, 15.0, 16.0·16.1, 18.0~18.2, 19.0·19.2, 20.0) — 학습자의 목소리이고 F1~F4와 맞다. **유지**. chunks는 §9-3.

### 9-3. keyPhrase chunks 구 경계(보고만)

모두 V5·V8·V9를 함수로 확인했다(`_alt.txt`의 `R` 줄). 두 덩어리로만 나누면 V8(의미 덩어리 3개 이상)에 걸려서, 12.0·13.0·13.2·14.2는 동사를 따로 떼었다.

| 문장 | 현재 chunks | 끊긴 곳 | 대안 chunks |
|---|---|---|---|
| 0.0 | `Let's make sure / his spine / is in neutral / alignment` | 명사구 `neutral alignment` | `["Let's make sure", "his spine", "is in", "neutral alignment", "."]` |
| 1.0 | `The safety strap / goes about / two inches / above the knees` | `about two inches` | `["The safety strap", "goes", "about two inches", "above the knees", "."]` |
| 2.1(K1을 유지할 때) | `Palm up, / so the arm / is in a neutral / position` | 명사구 `a neutral position` | `["Palm up,", "so", "the arm", "is in a neutral position", "."]` |
| 4.2 | `Everyone ready / before we / roll` | 부사절의 주어와 동사 | `["Everyone ready", "before", "we roll", "?"]` |
| 6.1 | `We need / enough hands / before we flip / him prone` | `flip him prone` | `["We need", "enough hands", "before", "we flip him prone", "."]` |
| 9.1 | `Confirm / he's secured / before we tilt / the table down` | `tilt the table down` | `["Confirm", "he's secured", "before", "we tilt the table down", "."]` |
| 12.0 | `Let's pad / every bony / prominence` | 명사구 `every bony prominence` | `["Let's", "pad", "every bony prominence", "."]` |
| 13.0 | `Keep the joints / in a natural, / neutral range` | 명사구 `a natural, neutral range` | `["Keep", "the joints", "in a natural, neutral range", "."]` |
| 13.2 | `Support the limb / so it doesn't / hang` | `doesn't hang` | `["Support", "the limb", "so it doesn't hang", "."]` |
| 14.0 | `It's / been a while / — let's reassess / the pressure points` | `It's been` | `["It's been a while", "—", "let's reassess", "the pressure points", "."]` |
| 14.2 | `I'll document / the position / check` | 명사구 `the position check` | `["I'll", "document", "the position check", "."]` |
| 18.1 | `Don't move / until we all / have a firm / hold` | `have` / `a firm hold` | `["Don't move", "until", "we all have", "a firm hold", "."]` |
| 18.2 | `Lock the bed / and the table / before we / transfer` | 부사절의 주어와 동사 | `["Lock the bed", "and the table", "before", "we transfer", "."]` |
| (약) 6.2 | `Protect the face / and eyes / with proper padding` | 등위 명사구 | `["Protect", "the face and eyes", "with proper padding", "."]` |
| (약) 15.2(K3을 유지할 때) | `I'll grab fluids / and let / anesthesia know` | `let anesthesia know` | `["I'll grab fluids", "and", "let anesthesia know", "."]` |
| (약) 17.0 | `The airway looks / displaced / and his sats / are falling` | `looks displaced` | `["The airway", "looks displaced", "and his sats", "are falling", "."]` |

13건 + (약) 3건 = 16건. 2.1·15.2는 K를 유지할 때만 쓴다. K1·K3을 받으면 대안 문장의 chunks(§9-2)가 대신한다.

---

## 10. B에게 넘길 것(참고)

- **문장이 바뀌어 v46 필드(tag·icon·why·decoy·distractorsKo 둘·blank)를 새로 쓸 곳:** 1.3·3.3·5.4·8.5·9.4·10.3·10.4·15.4·16.5·17.5·19.4·20.3·20.5(S1~S13). KP를 바꾸면 2.1·9.2·15.2·16.2·17.2·20.2(K1~K6).
- **chunks만 바뀌는 곳:** 1.5·6.4·8.4·14.5·16.4·18.5(S14). KP는 §9-3(오너가 받을 때). decoy가 새 청크와 같아지지 않는지만 본다.
- **문장 ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳:** 8.0(KO1)·15.1(KO2), K4를 유지하면 16.2(KO3).
- **why의 단서 지우기:** 15.2·16.5·17.2·17.5의 `이 문장은 말투 연습으로만 익혀요` 꼴. 카드가 스스로 내용이 틀렸다고 말하는 꼴이다. 문장을 바꾸면 why를 새로 쓰고, K를 유지하는 문장은 오너 결정에 맞춰 단서 없이 쓴다.
- **distractorsKo 사실 확인:**
  - 1.3의 `손가락 두 마디쯤`(ko와 dKo) — 위치가 틀렸다(S1과 함께 다시).
  - 9.2·9.4의 지지대 문장 — 어깨 지지대를 쓰는 것을 전제한다(K2·S5와 함께 다시).
  - 20.3 `통나무 굴리기에서는 머리 쪽을 맡은 사람이 보통 구령을 말해요.` — S12를 받으면 문장과 맞는다. 안 받으면 문장(제 구령)과 어긋나니 다른 세부로.
  - 2.1 — K1을 받으면 `중립 자세` 관련 dKo를 새 문장 기준으로.
- **order 줄:**
  - 2 줄 2 `Keep it palm up, so the arm is in a neutral position.` → `Keep it palm up, with the arm in neutral alignment.` · ko `손바닥은 위로, 팔은 중립 정렬로 두세요`(K1).
  - 9 줄 3 `As we tilt, watch his shoulders — no pressure on the braces.` → `As we tilt, watch his shoulders — he shouldn't slide toward the head.` · ko `기울이는 동안 어깨를 살피세요 — 머리 쪽으로 미끄러지면 안 돼요`(K2).
  - 10 줄 1 `He's a big guy — let's get extra hands before we position him.` → `He's a larger patient — let's get extra hands before we position him.`(S6). ko `체구가 크시니`는 둬도 된다.
  - 10 줄 3 `Let's use the bariatric bed…` → `Let's use the bariatric table so we can distribute his weight evenly.` · ko `체중을 고르게 분산하려면 고체중용 수술대를 써요`(S7). order 10 why의 `침대`도 `수술대`로.
  - 20 줄 3 `Everyone ready? Move only on my count.` → `Everyone ready? Move only on the count.` · ko `다들 준비됐나요? 구령에 맞춰서만 움직이세요`(K6).
  - 8 줄 1 ko `겨드랑이 롤은 아래쪽 어깨 바로 밑에 놓으세요` → `…아래쪽 어깨보다 살짝 발 쪽에 놓으세요`(KO1).
  - 15 줄 2 ko `바로 테이블을 수평으로 맞출게요` — en은 `Let's`다. KO2와 같은 이유로 `맞춰요`(약).
- **blank 오답이 그 자리에 들어가도 말이 되는 곳(§8):** 3.4 `pulse` · 5.3 `breathing`·`pulse` · (약) 0.1 `knees` · 11.3 `chest tube` · 15.0 `flow`. 오답 일부만 길이가 다른 14문장도 함께 봐 달라(0.1·3.4·5.0·5.3·10.2·11.3·13.1·13.3·15.0·16.1·17.1·18.2·19.1·19.2).
- **둘 다 사실문 11문장(저작 B 메모):** B 검토 몫. 2.1·20.5가 바뀌면 새 문장 기준으로.
- **W 반복 검사:** S5 9.4 `…before we tilt.`는 9.1 `…before we tilt the table down.`과, S12 20.3은 20.0 `…log-roll him as one unit…`과, S3 5.4 `…let's check…`는 5.0·5.3(`let's recheck`)과 꼴이 닮았다. `check_theme_repetition`(W18~W20)으로 확인해 달라.

---

## 11. 종합

앙와위 정렬, 안전대 위치(2인치), 팔 외전 90도 미만, 발꿈치 띄우기와 종아리 베개, 쇄석위 두 다리 동시 거상과 비골신경, 측와위 롤·빈백, 유도 뒤·장시간 재점검, 위기에 알리고 받치고 바로 푸는 흐름은 AORN·ASA와 맞게 가르친다. 위치 분포(7/7/7)와 context 장면 설계도 좋다. 다만 다음이 이 주제의 약점이다.
- **어깨 지지대를 쓰는 것으로 가르친다**(KP 9.2·9.4·slider 9 정답·context 9·swap 9 why·seed 9 goals·order 9, [사실]).
- **같은 상황 안에서 서로 어긋난다.** 3.3·5.4·16.5가 swap 오답과 같은 뜻이고, tagline 1·3이 KP와 다른 위치·방법을 말하고, slider 1·5·19는 정답 위치가 cue·example과 다르다.
- **마취과 의사·집도의 앞에서 그 사람이 정할 일을 간호사가 정한다**(15.2·15.4·16.2·16.5·17.2·17.5, 구령 20). B는 그 문장들의 why에 "말투 연습으로만"이라는 단서를 달아 카드가 스스로 틀렸다고 말한다.
- **seed 21상황 모두**에서 tagline이 학습자의 말을 먼저 한다(18상황은 X.3과 같은 문자열).

그 밖에 고칠 것은 다음과 같다.
- 정답이 둘이 되는 단어 오답 3개(glide·misplace·거치대)와 불쾌한 오답·조각 3개(chick ×2·nance, 약 jerry).
- 결정 11에서 놓친 것: `noticed` 헤드워드, roll·move와 frame·brace의 같은 ko, `in line`·`anti-slip pad`에 붙은 뜻이 다른 태그.

★와 [사실]·[범위] 항목을 고치고, §9의 사용자 결정(K1~K6·seed)을 반영한 뒤 다시 검사를 통과하면 내보내도 된다.

**개수:** 고칠 것 **51건** = 단어 20(W1~W20) · 뉘앙스 10(N1~N10) · context 2(C1·C2) · swap ko 2(SK1·SK2) · 문장 14(S1~S14, S14는 6문장) · KP ko 3(KO1~KO3, KO3은 K4를 유지할 때만).
- **★ 24건:** W1~W5 · W8 · W10 · W14 · W16 · W19 · N1~N4 · N6 · N9 · C1 · S1~S3 · S5 · S8~S10.
- **안전·범위·사실 14건:** [안전] 0 · [사실] 8(N3·N9·C1·S1·S2·S4·S5·KO1) · [범위] 6(N7·S8·S9·S10·S12·S13).
- **(중) 8건:** W9·W15·N5·N7·S7·S11·S12·S13. **(약) 15건:** W7·W11·W12·W13·W17·N8·C2·SK1·SK2·S4·S6·S14·KO1~KO3. **(권장) 1건:** W20. 표시 없음 3건: W6·W18(딸린 것)·N10(딸린 것).

**이와 별도로 사용자 결정:**
- **KP 63문장:** 바꾸기 6건(K1 2.1 [사실] · K2 9.2 [사실] · K3 15.2 [범위] · K4 16.2 [범위] · K5 17.2 [범위] · K6 20.2 [범위]. K2 강, 나머지 중). 나머지 57문장 유지(그중 유지(약) 4: 4.0·8.0·11.0·15.1). K2·K3을 받으면 w-brace·w-anesthesia를 word-remove(W19). KP chunks 구 경계 보고 16건(13 + 약 3, §9-3).
- **seed 21상황:**
  - (가) 0. 13은 KP가 마취과 의사에게 하는 명령문이라 (가)로 읽힐 여지가 약하게 있으나 tagline으로 푼다.
  - (나)+(다) 17: 0·2·4·5·6·7·8·10·11·12·13·14·15·17·18·19·20.
  - (나)+(다)+[사실] 3: 1(안전대 위치)·3(발꿈치 베개)·9(goals 어깨 지지대). (나)+(다)+[범위] 1: 16(goals 다리 낮추기).
  - 권고 강약: 강 1(1) · 중~강 2(3·9) · 중 18.
  - tagline 21개를 바꾸고, speakingStyle 13곳(4·5·8·9·10·11·12·13·14·16·18·19·20), personality 2곳(4·16), goals 3곳(9·16, K1을 받으면 2), brief 1곳(3, 약)을 바꾼다. **persona.sub·name·gender는 바꾸지 않는다.**
  - 같은 직군 8상황(0·2·4·5·8·9·10·14): 뉘앙스 청자가 이미 persona.sub와 같아 선택 A와 B가 같다. sub를 다른 직군으로 바꾸면 뉘앙스 23곳을 고쳐야 하므로 **sub는 두고 tagline·말투로 "손을 보태는 동료 순회간호사"로 만드는 것을 권한다.**
