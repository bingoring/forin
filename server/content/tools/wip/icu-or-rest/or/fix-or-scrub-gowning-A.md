# or-scrub-gowning — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-scrub-gowning.yaml`(A·B 합본). 단어 215, 상황 21(문장 126, keyPhrase 63), 뉘앙스 63(slider 21 · context 21 · swap 21 · pair 0 · reel 0).
검사기는 이미 통과(경고 0, keyPhrase 63/63, 변경 목록 69건). 아래는 기계가 못 보는 것만 적었다. 대상 파일·정본·`in-or-scrub-gowning.json`은 수정하지 않았다. 확인용 스크립트는 `_reviewA_or-scrub-gowning_*.py`(덤프·기계 확인·대안 검증)로만 만들었다.

표시: **[안전]** = 학습자가 그대로 따라 하면 실무에서 문제가 되는 것. **[범위]** = 간호사 업무 범위 밖(노출원 검사 동의·검사 지시와 노출 후 예방약은 직원 건강팀·의사, 손 상처로 스크럽에 들어갈지는 기관 정책·담당자 판단). **[사실]** = 지침·미국 수술실 관행과 다름.
**★** = 꼭 바꿀 것. **(약)** = 바꾸면 좋지만 두어도 학습이 틀어지지 않는 것. 문장 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓰고**, 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`, order 줄도 맞춘다(항목마다 적음). 문장 `ko`만 고치면 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓴다. 문장 X.0은 19개 상황에서 정본 `tagline`과 같은 문자열이라(0·2 제외), X.0을 바꾸면 정본 tagline도 함께 바꾼다.

## 0. 판정 기준과 원문 대조(조회일 2026-12-02)

확인 수준: **원문 확인** = 지침·법령 원문(PDF·웹)을 직접 읽음. **2차 자료** = 기관 자체 요약(Quick View)·기관 정책·기사로만 확인(AORN 지침 본문은 유료라 공개 요약만 봄). **확인 못 함** = 찾았으나 근거를 못 찾음 — **오류로 단정하지 않고** 유지를 권한다.

| # | 사실 | 판정에 쓴 내용 | 출처(URL) | 확인 수준 |
|---|---|---|---|---|
| F1 | 자상·베인 상처 처치 | 비누와 물로 씻는다. **"짜내는 것이 감염 위험을 더 줄인다는 근거는 없다"**. 소독제는 금기 아님, 표백제 같은 부식성 약품은 권하지 않음. 점막은 물로 세척. 노출은 즉시 보고 | CDC MMWR 2001;50(RR-11) https://www.cdc.gov/mmwr/PDF/rr/rr5011.pdf | 원문 확인 |
| F2 | 같은 내용(직원용 소책자) | 짜내기가 위험을 줄인다는 근거 없음, 노출 후 예방약은 "가능하면 몇 시간 안에" | CDC "Exposure to Blood" https://stacks.cdc.gov/view/cdc/6853/cdc_6853_DS1.pdf | 원문 확인 |
| F3 | NIOSH 현행 안내 | "Wash needlestick or sharp punctures and cuts with soap and water." / 눈은 깨끗한 물·생리식염수·멸균 세척액으로 세척 | https://www.cdc.gov/niosh/healthcare/risk-factors/bloodborne-infectious-diseases.html (Wayback 2026-11-22 사본으로 읽음) | 원문 확인 |
| F4 | 반대 근거 | CDC REACH 직무 보조 자료는 "필요하면 부드럽게 짜낸다"고 적음 → 짜내기는 **금지가 아니라 효과가 입증되지 않은 것**. 그래서 "피를 짜내는 중"을 정답 처치로 가르치는 것을 고치되, "짜내면 안 된다"고 가르치지도 않는다 | https://reach.cdc.gov/sites/default/files/job-aids-resources/Blood_and_Body_Fluid_Exposure_508_0.pdf | 원문 확인 |
| F5 | 노출 후 예방약(HIV oPEP, 2025 USPHS) | 가능한 한 빨리(72시간 안) 시작, 즉시 직원 건강팀에 보고, 노출된 직원과 **함께 정하는(shared decision-making)** 평가. 수술 중 노출은 "promptly scrub out … seek immediate medical evaluation". 2013 Kuhar 지침을 대체 | https://stacks.cdc.gov/view/cdc/258795/cdc_258795_DS1.pdf | 원문 확인 |
| F6 | 노출원 환자 검사 | 고용주가 노출원을 확인·기록하고, 노출원 혈액은 **동의를 받은 뒤** 가능한 한 빨리 검사한다(현장 간호사가 "검사 결과를 꺼내는" 일이 아님) | OSHA 29 CFR 1910.1030(f)(3) https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1030 | 원문 확인 |
| F7 | 수술 중 장갑 교체 | 순환간호사가 오염된 장갑을 벗기되 **소맷부리를 끌어내리지 않는다("the cuff is not considered sterile")** → 멸균인 다른 사람이 끼워 주는 **보조 착용(assisted gloving)**. 보조 착용이 안 되면 **가운과 장갑을 벗고** 재가운 후 폐쇄식, 그다음 개방식. 즉 **"폐쇄식으로 다시 끼기"는 가운을 그대로 둔 채로는 하지 않는다**(2026-12-03에 PDF 본문을 다시 추출해 IX.4 A~D 문장 확인) | AST Standards of Practice for Gowning and Gloving (2014) IX.4 https://www.ast.org/uploadedFiles/Main_Site/Content/About_Us/Standard_%20Gowning_and_Gloving.pdf | 원문 확인 |
| F8 | 같은 내용(AORN) | 보조 착용을 먼저, 다음 개방식. 손이 소맷부리를 지나면 소맷부리는 오염된 것으로 본다 | AORN 2005 권고 초안 소개 기사(Infection Control Today) | 2차 자료(AORN 현행 본문 확인 못 함) |
| F9 | 가운의 멸균 범위 | 가슴 앞~허리(필드 높이), 소매는 팔꿈치 위 5cm~소맷부리. **등은 랩어라운드여도 멸균으로 보지 않는다** | AST 같은 문서 I.2~I.4 | 원문 확인 |
| F10 | 이중 장갑·교체 주기 | 스크럽 역할이면 **수술 종류와 관계없이** 이중 장갑 + 천공 지시 장갑. 장갑은 60~150분마다, 오염·천공 의심 때 교체. 비멸균자는 필드 위로 손을 뻗지 않는다 | AORN Sterile Technique Quick View(2024) https://higherlogicdownload.s3.amazonaws.com/APIC/e89a6354-34aa-472d-a7b2-0a2a7483b9e3/UploadedImages/Documents/AORN/Sterile_Technique/SterileTechnique_QuickView.pdf · AST 같은 문서 XI(모든 수술 이중 장갑, 색 있는 안쪽 장갑) | 2차 자료(AORN 요약) · 원문 확인(AST) |
| F11 | 안쪽 장갑을 반 치수 크게 | AORN·AST에서 근거를 못 찾음. 2026 국제 합의(Enz 외, J Hosp Infect)에서도 이 항목은 합의 실패(30%) | https://www.molnlycke.com/globalassets/local/anz/campaigns/ors-and-gloves/enz-et-al-2026-hands-deserve-better-global-clinical-consensus.pdf | 확인 못 함(틀렸다고도 못 함) |
| F12 | 장신구·손톱·피부 | 손과 **손목** 장신구 모두 제거, 손톱 2mm 이하, 스크럽 역할은 매니큐어·젤·딥 금지, 손·팔에 손상된 피부·병변이 있으면 활동 제한, 손을 팔꿈치보다 높게 | AORN Hand Hygiene Quick View(2022) https://higherlogicdownload.s3.amazonaws.com/APIC/e89a6354-34aa-472d-a7b2-0a2a7483b9e3/UploadedImages/Documents/AORN/HH/HandHygiene_QuickView_2022.pdf | 2차 자료(AORN 요약) |
| F13 | 같은 내용(AST·CDC) | AST: 피부를 살펴 손상이 있으면 **스크럽할 수 있는지 판단**(III.2), 손끝→팔꿈치 위 5cm(VII.3.C), 장신구는 손·아래팔 / CDC 2002: 반지·시계·팔찌 빼기, 손톱 1/4인치 미만 / CDC 1987: 삼출성 병변은 나을 때까지 직접 환자 처치 삼가기 | https://www.ast.org/uploadedFiles/Main_Site/Content/About_Us/Standard_Surgical_Attire_Surgical_Scrub.pdf · https://www.ast.org/uploadedFiles/Main_Site/Content/About_Us/Standard%20Wearing%20Jewelry.pdf · https://www.cdc.gov/mmwr/preview/mmwrhtml/rr5116a1.htm · https://www.cdc.gov/mmwr/preview/mmwrhtml/00023587.htm | 원문 확인 |
| F14 | 손씻기 중 수도꼭지 접촉 | AORN·AST에서 "처음부터 다시"라는 근거를 못 찾음. 한 대학병원 정책은 **닿은 부위를 다시 씻기** | UIC 정책 OR-IC 1.03 https://chicago.medicine.uic.edu/medical-education/wp-content/uploads/sites/8/2023/11/Surgical-Hand-and-Antisepsis-Hand-Scrub-OR-IC-1.03.pdf | 2차 자료(기관 정책) — "처음부터 다시"는 확인 못 함(오류로 보지 않음) |
| F15 | 손 말리기 "누르기 vs 문지르기" | 근거를 못 찾음(위 UIC 정책은 둥글게 문지르기) | 같은 UIC 정책 | 확인 못 함 |
| F16 | 소매 오염 → 소매 덮개 vs 재가운 | 근거를 못 찾음 | — | 확인 못 함 |
| F17 | 필드 오염 회복 | 오염된 물품을 치운다. "덮어서 고친다"·"전부 새로 차린다"는 근거 못 찾음 | AORN 웹 Q&A https://www.aorn.org/article/4-sterile-technique-questions-answered | 2차 자료 |
| F18 | "break scrub"의 뜻 | 멸균 필드를 떠나 가운·장갑을 벗는 것으로 쓰임(장갑만 바꾸는 일보다 큼) | AST Guidelines for Establishing the Sterile Field https://www.ast.org/uploadedFiles/Main_Site/Content/About_Us/Guidelines%20Establishing%20the%20Sterile%20Field.pdf | 원문 확인(쓰임새에서 추론) |
| F19 | 이중 장갑(외과의 협회) | 천공 지시 장갑과 함께 이중 장갑을 권함("모든 수술"이라는 말은 없음) | ACS Statement on Needlestick and Sharps Safety https://www.facs.org/about-acs/statements/statement-on-needlestick-and-sharps-safety/ | 원문 확인 |
| F20 | 폐쇄식 장갑의 두 번째 장갑 | 교재 술기는 **장갑을 낀 첫 손으로** 두 번째 장갑을 집어 반대쪽 소매 위에 놓는다 | AST 같은 문서는 IX.3에 "closed gloving method is the recommended method"만 있고 단계 설명이 없음(2026-12-03 본문 추출로 확인) | 확인 못 함(그래서 swap 2는 (약)으로만 권함) |

**문장 판정 기준(묶음 4~9와 같음):** 노출 사고 처치는 F1~F3대로 "비누와 물로 씻기·눈은 물/식염수로 세척·즉시 보고"를 정답으로 하고, 짜내기는 정답 처치로 가르치지 않는다(F4 때문에 "짜내지 마라"도 가르치지 않음). 노출원 검사와 예방약은 직원 건강팀·의사의 몫이라 간호사의 말은 "호출·연결·요청"으로 둔다(F5·F6). 손 상처로 스크럽에 들어갈지는 "정책·담당자 판단"으로 둔다(F12·F13). 수술 중 장갑 교체는 "보조 착용"(F7)이 정답이고, "break scrub"은 장갑 교체보다 큰 일(F18)이라 장갑 한 짝을 바꾸는 장면의 말로 쓰지 않는다. 확인 못 한 것(F11·F14~F16)은 유지한다. 대화 상대를 3인칭으로 부르지 않는다.

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 2 | 소리·철자는 닮게 골랐지만 **품사가 다른 오답이 98단어**(215단어의 거의 절반, §7 표). **정답으로도 맞는 오답 4개**(nothing ↔ `anything` ★, someone ↔ `anyone`, should ↔ `could`, clean ↔ `clear`; (약) drag ↔ `draw`도 뜻이 가까움). 불쾌한 오답 5개(nitrile `nipple`, check `chick`(비하 속어), wide `wine`, help `hemp`, allergic `alcoholic`) |
| 2 distractorsKo·다른 뜻 | 3 | 길이 위반 0. **두 오답이 같은 뜻이라 정답이 드러나는 것 5개**(show `가리다·숨기다`, bare `덮인·감싼`, unsterile `무균의·멸균의`, contaminate `소독하다·멸균하다`, contamination `소독·멸균`). 정답의 다른 뜻을 쓴 오답 1개(margin `경계선` — cue에도 그 말이 나옴). **틀린 ko 1개**(breach `위반` — 장갑이 뚫린 일은 '파손') |
| 3 cue | 4 | 정답 노출 없음. 문장과 어긋난 cue 2개(nothing "손목 아래를 비워 둘 때" ↔ 4.3 `past the wrist`, breach "규칙이나 막이 깨져서") |
| 4 chips·decoyChips | 3 | **다른 경로로 정답을 만드는 조합 2개**(restart = `rest`+`art`, recover = `rec`+`over`). 술 조각 `gin` 3개(allergic·again·surgical)·`lager`(large), 약한 것 `cuss`·`come` 2개. `pot`은 유지 |
| 5 뉘앙스 사실 | 4 | 뉘앙스 자체는 대체로 맞게 가르친다(17 slider·swap "비누와 물로 씻고 바로 보고", 6·15 swap "물러나서 다시 끼기") — 그래서 **같은 상황의 keyPhrase(17.1 짜내기, 6.2·13.2 폐쇄식 재착용, 6.0·15.0 break scrub)와 서로 어긋난다**. swap 7 오답 "닿은 손가락만 다시"는 기관 정책에 따라 맞는 처치일 수 있음(F14). slider 16·9 why 보강 필요 |
| 6 뉘앙스 설계 | 3 | 위치 분포 좋음(slider·swap·context 모두 0:7·1:7·2:7), context 21개 모두 word가 세 장면에 있고 어색한 장면은 모두 듣는 사람이 안 맞는 꼴. 다만 context 3·19는 기본어를 정의하는 억지 장면, context 7·8·12 why가 장면에 없는 말을 인용(12는 non-intact를 '손상되지 않은'으로 거꾸로 옮김), slider 15 why가 척도에 없는 보기를 설명, slider 10은 [1]도 정답이 됨 |
| 7 결정 11 | 4 | 변경 69건(삭제 13 · 단어 10(헤드워드 1·ko 8·예문만 1) · 문장 태그 46)은 타당. 놓친 것: breach `위반`, KP ko '공여'(16.2·17.3 — w-source ko는 '원천'으로 고치고 문장 ko는 그대로), `당신`(5.4·11.3·20.2·20.4), 구동사의 `out` 태그(권장) |

**keyPhrase 화자(이 주제의 가장 큰 문제):** 21상황 중 **15상황에서 정본 seed(persona·tagline·brief·goals)와 keyPhrase의 화자가 맞지 않는다.** (가) 5상황(1·2·3·5·12)은 keyPhrase가 상대(persona)의 목소리, (나) 10상황(0·4·6·7·11·15·16·17·19·20)은 tagline(상대의 첫 말)이 학습자의 목소리다. §9-1.

---

## 2. 사실 오류·심각한 문제

1. **[사실]★ 자상을 짜내는 처치를 정답으로 가르침** — KP 17.1 `Sharps injury, I'm bleeding it out under water now.`, 비KP 17.4 `Let's bleed it out under water and page occupational health now.`, w-bleed 예문, order 17 줄 1(`washing it under water`는 괜찮음). CDC는 비누와 물로 씻으라 하고 **짜내는 것이 위험을 더 줄인다는 근거가 없다**고 적는다(F1·F2·F3 원문 확인). 같은 상황의 slider 17·swap 17·context 17은 이미 "비누와 물로 씻고 바로 보고"를 가르쳐 **keyPhrase와 뉘앙스가 서로 어긋난다.** → K1(§9)·S1.
2. **[사실]★ 수술 중 장갑 교체를 "폐쇄식으로 다시 끼기"로 가르침** — KP 6.2 `Open me a new glove and I'll reglove closed.`, KP 13.2 `I'll open a fresh pair and you reglove closed.`, order 6 줄 2·13 줄 3, w-reglove 예문. 이미 가운을 입은 사람의 소맷부리는 멸균으로 보지 않아 **멸균 동료가 끼워 주는 보조 착용**이 먼저다(F7 AST 원문 확인, F8 AORN 2차). → K2·K3.
3. **[사실]★ 가운 등을 멸균 부위로 가르침** — 14.0(=tagline) `…so let's regown before we lose the sterile back.`, 14.4 `Grab a bigger gown before we lose the sterile back again.`. 랩어라운드 가운이어도 **등은 멸균으로 보지 않는다**(F9 AST 원문 확인). KP 14.1 `that's a sterility gap`은 "앞을 덮지 못해 생기는 틈"으로 읽혀 유지. → S2.
4. **[범위] 노출원 검사를 간호사가 꺼내거나 요구함** — KP 17.3 `Page occupational health and pull the source labs.`, order 17 줄 3 `Pull the source patient's labs for them.`, KP 16.2 `We need source patient labs and the exposure form.`. 노출원 검사는 고용주(직원 건강팀)가 **동의를 받아** 진행한다(F6 원문 확인). ko `공여 환자`는 '기증자'라 뜻도 틀림. → K5(17.3 바꾸기 약하게)·16.2 유지·KO2·KO3.
5. **[범위]★ "덮으면 스크럽해도 된다"로 읽히는 손 상처 판단** — KP 12.2 `Cover it, or you may need to sit this case out.`, 비KP 12.4 `If you can't cover the cut, you should sit this case out.`(= order 12 줄 4). 손·팔의 손상된 피부·병변은 활동을 제한하고 **스크럽할 수 있는지는 정책·담당자가 판단**한다(F12 2차, F13 AST·CDC 원문 확인). 같은 상황의 뉘앙스는 "정책부터 확인"을 가르쳐 어긋남. → K4·S4.
6. **[사실](중) 장갑 한 짝 교체를 "break scrub"이라 함** — 6.0(=tagline) `…let's break scrub and reglove me now.`, 6.4 `Let's break scrub now and get a fresh pair.`, 15.0(=tagline) `…break scrub and get me a new pair now.`, order 15 줄 1 `so I'm breaking scrub`. break scrub은 필드를 떠나 가운·장갑을 벗는 큰 일(F18)이고, 같은 상황의 swap 6·15·slider 15는 "물러나서 다시 끼기"를 정답으로 가르친다. → S3.
7. **화자 불일치 15상황(seed)** — (가) 1·2·3·5·12: keyPhrase 전부가 상대의 말. (나) 0·4·6·7·11·15·16·17·19·20: tagline(상대의 첫 말)이 학습자의 말이고, 몇 상황은 persona의 mood·personality도 학습자를 묘사(16 anxious·17 pain·11 worried 등). 개별 KP 2개(15.2 상대에게 물러서라고 함, 19.3 메스를 달라고 함 — 집도의의 말). → seed는 §9-1, K6·K7은 §9-2.
8. **정답이 둘이 되는 것** — decoyChips restart `rest`+`art`, recover `rec`+`over`(W1·W2), nothing 오답 `anything`(ko '아무것도' = not anything, 묶음 7 W3과 같은 꼴, W3), swap 7 오답 `Scrub only the fingers that you touched the faucet with.`(기관 정책에 따라 맞는 처치, F14, N1), slider 10 [1](N5).
9. **틀린 ko** — breach `위반`(W4)과 그 KP ko 15.3 `이 장갑 위반은`(KO1), `공여`(KO2·KO3), 4.3 `손목 위쪽으로는`(KO4 — en은 손부터 손목 너머까지), context 12 why의 `손상되지 않은 피부`(non-intact의 반대말, C5).
10. **불쾌한 조각** — 오답 `nipple`·`chick`·`wine`·`hemp`·`alcoholic`, decoyChips `gin` 3개·`lager`(W8~W14).

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

영어 대안은 `_reviewA_or-scrub-gowning_check.py`로 길이 규칙(1.25배·3자)·정답과 같지 않음·decoyChips 다른 경로 없음을, 한국어 대안(W4·W16·W17)은 길이 규칙과 다른 단어의 ko와 겹치지 않음을 확인했다. **뜻이 통하는지(정답으로도 맞지 않는지)는 스크립트가 못 보므로 ko·문장에 대어 눈으로 봤다** — 조동사·전치사·부사 자리(too·may·should·up·through 등)는 B가 한 번 더 문장에 대 본다.

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| W1 ★ | w-restart decoyChips `['rest','art']` | `rest`+`art` = restart — 진짜 조각(`re`·`start`) 없이 정답이 만들어짐 | `['red','smart']` (다른 경로 없음 확인) |
| W2 ★ | w-recover decoyChips `['rec','over']` | `rec`+`over` = recover | `['ray','cave']` (다른 경로 없음 확인) |
| W3 ★ | w-nothing distractorsEn `['anything','nobody']`, cue | ko `아무것도`는 부정문의 anything(not anything)과 같은 뜻이라 영어 고르기에서 정답이 둘(묶음 7 W3과 같은 꼴). cue `하나도 없다는 뜻으로 손목 아래를 비워 둘 때`는 4.3 `past the wrist`(손목 너머까지)와 방향이 어긋남 | dEn `['something','nobody']`. cue `하나도 없다는 뜻으로, 손과 손목에 아무것도 끼우지 말라고 할 때` |
| W4 ★ | w-breach ko `위반`, cue, dKo | 이 주제의 breach는 **장갑이 뚫린 일**(glove breach)이라 '규칙 위반'은 틀린 뜻. cue `지켜야 할 규칙이나 막이 깨져서 생긴 구멍`도 규칙을 섞음 | ko `파손`, cue `장갑 같은 보호막이 뚫리거나 찢어져 막는 힘이 깨진 일`, dKo `['변색','얼룩']`(같은 명사, 길이 확인). 예문 15.3의 exKo는 KO1과 같이 `이 장갑 파손은 기록해야 해요.` |
| W5 (약) | w-someone distractorsEn `['everyone','anyone']` | `anyone start the exposure protocol`·`Get anyone to relieve me`도 통해 정답이 둘로 읽힘. `everyone`도 16.0 명령문에 붙음 | `['nobody','something']` |
| W6 (약) | w-should distractorsEn `['shoulder','could']` | `shoulder`는 명사(품사). `could`는 12.0 `whether you could scrub in`에 그대로 맞고 뜻도 거의 같음 | `['would','might']`(`shall`은 '~해야 한다'로도 읽혀 뺌) |
| W7 (약) | w-clean distractorsEn `['clear','clan']` | `Fast but clear`도 19.1에 붙어 뜻이 통함. `clan`은 명사 | `['clammy','clumsy']` |
| W8 | w-nitrile distractorsEn `['nitrate','nipple']` | `nipple` — 신체 부위, 불쾌하게 읽힘(품사도 다름) | `['nitrate','nitride']` |
| W9 | w-check distractorsEn `['chick','cheek']` | `chick`은 여성 비하 속어로도 쓰임, 둘 다 명사(check는 동사) | `['chuck','cheer']` |
| W10 | w-wide distractorsEn `['wise','wine']` | 술 | `['wise','wild']` |
| W11 | w-help distractorsEn `['held','hemp']` | `hemp`(대마), `held`는 과거형 | `['yelp','heal']` |
| W12 (약) | w-allergic distractorsEn `['energetic','alcoholic']` | `alcoholic`(알코올 중독자) — 환자 맥락에서 불쾌 | `['energetic','analgesic']` |
| W13 | decoyChips `gin` 3개 | 술 | allergic `['alt','gin']` → `['all','logic']` · again `['gin','ago']` → `['grain','ago']` · surgical `['sir','gin']` → `['sir','gift']` (모두 다른 경로 없음 확인) |
| W14 | w-large decoyChips `['lager']` | 맥주 | `['lark']` |
| W15 (약) | decoyChips `cuss`(cuff), `come`(compromise·comfort) | 욕하다 / 성적 속어로 읽힘 | cuff `['cusp']` · compromise `['comb','pry']` · comfort `['comb','form']`. `pot`(put)은 일상어라 유지 |
| W16 (약) | 두 오답이 같은 뜻인 distractorsKo 5개 | 두 오답을 함께 지우면 정답이 드러남 | show `['가리다','숨기다']` → `['가리다','지우다']`(`기록하다`는 w-document의 ko라 뺌) · bare `['덮인','감싼']` → `['덮인','젖은']` · unsterile `['무균의','멸균의']` → `['멸균의','일회용의']` · contaminate `['소독하다','멸균하다']` → `['소독하다','포장하다']` · contamination `['소독','멸균']` → `['소독','포장']` |
| W17 (약) | w-margin dKo `['경계선','한가운데']`, cue | `경계선`은 margin의 다른 뜻(가장자리)이고 cue `경계선 바깥에 …`에도 그대로 나와 오답이 정답처럼 보임 | dKo `['통로','한가운데']`, cue `필드 가장자리 바깥으로 안전하게 남겨 두는 여유 폭` |
| W18 | 품사가 다른 distractorsEn 98단어 | v45 규칙(같은 품사) 위반 | §7 표의 대안으로. B가 바꿀 때 길이·정답과 같지 않음은 확인됨 |
| W19 (권장) | 구동사 속 `out` 태그 9문장 | w-out ko `밖으로`·cue `바깥 쪽으로 나와 있다`가 `swap out`(10.3)·`sit … out`(12.2·12.4)·`bleed it out`(17.1·17.4)·`call(ed) out`(18.1·18.4·19.2·19.4)의 뜻과 다름(저작자 A는 1할 상한으로 남김) | 이 9문장의 `words`에서 w-out을 빼고 5.0·5.4(`hands out`)만 남김. 모의 반영: 상황별 단어 최소 11, V15 위반 0, 고아 0 |

w-bleed는 K1과 S1을 둘 다 받으면 어느 문장에도 남지 않는다(모의 반영에서 고아 1) → **word-remove**로 지운다. K1을 유지하고 S1만 받으면 w-bleed는 17.1에 남는다.

---

## 4. 고칠 것 — 뉘앙스

### 4-1. slider·swap (pair 없음)

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| N1 ★ | swap 7 오답 `Scrub only the fingers that you touched the faucet with.`와 정답 note | 수도꼭지에 닿았을 때 **닿은 부위를 다시 씻는 것**을 정책으로 둔 병원이 있다(F14 2차). 오답이 기관에 따라 맞는 처치라 정답이 둘. 정답 note `오염이 생기면 일부만 다시 하지 않고 처음부터 다시 시작해야 한다`도 근거를 못 찾은 절대 규칙(F14 확인 못 함) | 오답 → `Just dry that hand off and go straight to gowning.` note `씻지 않고 말리기만 하면 오염된 손으로 가운을 입게 된다.` 정답 note → `어디까지 닿았는지 확실하지 않으면 처음부터 다시 씻는 것이 가장 안전하다.` why 끝 `서두르는 동료에게도 같은 기준으로 말해요.` 앞에 `기준은 기관 정책을 따르되` 추가 |
| N2 (약) | swap 0 정답 `Fingers first, then up toward the elbow, one hand at a time.` | 손을 팔꿈치보다 높이 든 채 씻으므로 손끝 → 팔꿈치는 **아래로** 가는 방향이다. 0.0 `work down to the elbows`·tagline `work down to the elbows`와도 방향이 반대 | 정답(=options 0) `Fingers first, then down toward the elbow, one hand at a time.` · ko `손가락부터 시작해서 팔꿈치 쪽으로 내려가요, 한 번에 한 손씩` · note 그대로 |
| N3 (약·확인 못 함) | swap 2 정답 `Now pick up the second glove through the other sleeve, like the first.` | 교재 술기는 두 번째 장갑을 **장갑 낀 첫 손으로** 집어 반대쪽 소매 위에 놓는다(F20 — 원문을 다시 찾지 못해 확인 못 함). 지금 문장은 소매 안 손으로 집는 것처럼 읽힘 | B가 원문을 확인할 수 있으면 `Now use your gloved hand to place the second glove on the other sleeve.`(ko `이제 장갑 낀 손으로 두 번째 장갑을 반대쪽 소매 위에 놓으세요`), note·why도 맞춤. 확인 못 하면 그대로 |
| N4 | slider 15 why | `조용히 넘기는 것은 위험하고`라 하지만 척도(`My glove tore, so I'm stepping back.` / `Hold everything, everyone, …!` / `Stop the whole case now, …!`)에 조용히 넘기는 보기가 없음 | why `장갑이 찢어지면 짧고 분명하게 알리고 필드에서 물러나 갈아 껴요. 모두를 멈춰 세우거나 수술 전체를 멈추라고 외치는 것은 필요보다 커요.` |
| N5 (약) | slider 10 [1] `That's latex, put it back and get the other one.` | 정중함만 조금 덜한 분명한 지시라 [0]과 함께 정답으로 읽힘(약 → 강 축이 [1]에서 안 올라감) | [1] → `No, that's latex, you should know better than that.`(꾸짖음) — [0] 정중한 멈춤 · [1] 꾸짖음 · [2] 고함. why는 그대로 맞음 |
| N6 (약)[사실] | slider 16 why `노출 뒤 약을 쓸지는 간호사가 정하지 않고 직원 건강팀과 의사가 정해요.` | 2025 USPHS 지침은 노출된 직원과 **함께 정하는(shared decision-making)** 평가(F5 원문 확인) — 본인을 빼는 말로 읽힘 | `노출 뒤 약을 쓸지는 혼자 고르지 않고, 직원 건강팀·의사의 평가를 받아 함께 정해요.` |
| N7 (약)[사실] | slider 9 why `날카로운 금속 기구가 많은 수술은 … 이중 장갑을 써요.` | 스크럽 역할이면 수술 종류와 관계없이 이중 장갑이 권고(F10 AORN 2차·AST 원문 확인) — 고위험 수술에서만 쓰는 것처럼 읽힘 | 끝에 `이중 장갑은 수술 종류와 관계없이 권장되고, 이런 수술에서는 더 빠뜨리면 안 돼요.` 추가(seed goals `수술 위험도에 따라 이중 장갑을 결정한다`도 §9-1 참고) |
| N8 (약) | slider 3 why `문지르면 피부가 자극을 받고` | 근거를 못 찾음(F15 확인 못 함) | 그 구절을 빼고 방향만: `수건이 팔꿈치에서 손 쪽으로 되돌아오면 씻은 곳이 다시 오염돼요. 빨리 말리고 싶어도 손끝에서 팔꿈치 쪽으로만 가요.` |
| N9 (약) | slider 11 why `…필드를 다시 세팅해요.` | 오염된 물품을 치우는 것이 기본이고(F17 2차) 전체 재세팅 기준은 확인 못 함 | `…오염된 범위가 분명하지 않으면 기관 정책에 따라 필드를 다시 세팅해요.` |

### 4-2. context — 핸드오프 모양(v46 7번)

21개 모두 word가 세 장면에 있고(21/21), 어색한 장면의 유형은 전문용어를 신규·이송 직원에게(0·2·4·5·7·8·12·14·15·18) 10, 가벼운 말을 기록에(1·6·10·16) 4, 아는 사람에게 뜻부터 풀기(3·9·11·13·17·19·20) 7 — 모두 "듣는 사람·자리에 안 맞는 말"이라 TASK 9 모양에 맞다. 고칠 것만 적는다.

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| C1 | context 3 [2] 순회간호사에게 `A towel is a sterile cloth for drying hands, so I'll explain how it stays sterile.` | 매일 수건을 열어 주는 사람에게 '수건'을 정의하는 말은 실제로 나올 법하지 않은 억지 장면 | `The towel has to stay sterile, so please open it without touching the inside and hold it away from your body.`(아는 사람에게 단계를 늘어놓기). fix 그대로. why `…수건을 다루는 법을 하나하나 늘어놓으면 어색해요.` |
| C2 | context 19 [0] 순회간호사에게 `Fast means we need to move quickly, so I'll explain how quickly I need the gown on.` | 같은 이유로 억지(기본어 fast를 정의) | `We need to go fast, so open the outer wrap away from you first, then the sides, then the near flap.`(응급 순간에 아는 사람에게 포장 여는 법을 설명). fix 그대로. why `…포장 여는 순서까지 설명하면 그 시간이 낭비돼요.` |
| C3 | context 8 [0] 신규 간호사에게 `Sleeve contamination at the cuff, so we have to stop and fix it.` | why는 `'소맷부리와 아래팔 경계' 같은 말`을 문제로 드는데 장면엔 그 말이 없음 | 장면 → `Sleeve breach at the cuff-forearm junction, so we have to stop and fix it.` |
| C4 | context 7 why `'표준 진료'처럼 딱딱한 말` | 장면(`Contact with a non-sterile surface requires a full scrub restart.`)에 그런 말이 없음 | `'non-sterile surface'·'full scrub restart' 같은 딱딱한 말` |
| C5 | context 12 why `'손상되지 않은 피부' 같은 딱딱한 표현` | non-intact skin은 **손상된** 피부 — 뜻을 거꾸로 옮김 | `'non-intact skin(온전하지 않은 피부)'·'preclude' 같은 딱딱한 표현` |
| C6 (약) | context 4 [1] 이송 직원에게 `Any ring is a bioburden risk, so remove it first.` | 이송 직원이 스크럽 싱크에서 반지를 뺄 일이 드물어 장면이 어색함 | who → `신규 간호사에게`, why의 `수술실 용어를 모르는 이송 직원` → `아직 용어가 낯선 신규 간호사` |
| C7 (참고·유지) | context 9·13·17 어색한 장면 끝 `so I'll explain …` | C1·C2만큼 억지는 아니라(9 double glove, 13 glove change, 17 sharps injury는 정의하는 말이 실제로 나올 수 있음) 유지 | — |

### 4-3. swap `ko`

21개 모두 정답(answer) 뜻을 옮겼다. (약) swap 15 ko `필드에서 물러나 있을 테니 지금 새 장갑을 주세요` → `필드에서 물러날게요, 지금 새 장갑이 필요해요`(정답은 요청이 아니라 상태 알림). N2를 받으면 swap 0 ko도 바꾼다(N2에 적음).

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장

모든 대안 chunks는 V5(이으면 en)·V8(조각 수)·V9(관사·of로 끝나는 조각 없음) 함수로, words는 `word_appears`로 확인했다. en·ko가 바뀌는 문장은 **B가 v46 필드(tag·icon·why·decoy·distractorsKo 둘·blank)를 새로 쓴다.**

- **S1 [사실]★ 17.4** `Let's bleed it out under water and page occupational health now.` → `Let's wash it with soap and water and page occupational health now.` · chunks `["Let's wash it", "with soap and water", "and page occupational health", "now", "."]` · words `[w-page, w-occupational, w-health]`(w-bleed·w-out·w-under 뺌, water는 삭제된 단어) · ko `비누와 물로 씻고 지금 산업보건팀을 호출합시다.` · 근거 F1~F3. 연쇄: order 17 줄 1 `…so I'm washing it under water now.`는 짜내기가 없어 유지해도 되지만 `…so I'm washing it with soap and water now.`로 맞추면 좋음(ko `…지금 비누와 물로 씻고 있어요`).
- **S2 [사실]★ 14.0(=tagline)** `This gown's too small to wrap fully, so let's regown before we lose the sterile back.` → `This gown's too small to wrap fully, so let's regown before we go any further.` · chunks `["This gown's too small", "to wrap fully,", "so let's regown", "before we go", "any further", "."]` · words `[w-gown, w-too, w-small, w-wrap, w-fully, w-regown]` · ko `이 가운은 너무 작아서 완전히 감쌀 수 없으니, 더 진행하기 전에 재가운합시다.` · **정본 tagline도 같은 문자열로**. 연쇄: w-too·w-small·w-wrap·w-fully 예문·exKo.
  **14.4** `Grab a bigger gown before we lose the sterile back again.` → `Grab a bigger gown so the back wraps all the way around.` · chunks `["Grab a bigger gown", "so the back", "wraps", "all the way around", "."]` · words `[w-grab, w-gown, w-back, w-wrap]` · ko `뒤가 끝까지 감싸지도록 더 큰 가운을 가져오세요.` · 근거 F9(등은 멸균 아님). w-lose·w-sterile은 상황 14에서 빠지지만 다른 상황에 남고 상황 14 뉘앙스 words에 없음(V15 위반 0).
- **S3 [사실](중) break scrub → 물러나기** — 근거 F18 + 같은 상황 swap 6·15·slider 15의 정답과 맞춤.
  - **6.0(=tagline)** → `I felt a nick on my glove, so I'm stepping back to reglove now.` · chunks `["I felt a nick", "on my glove,", "so I'm stepping back", "to reglove", "now", "."]` · words `[w-feel, w-nick, w-glove, w-step, w-back, w-reglove]` · ko `장갑에서 흠집이 느껴져서, 지금 물러나 장갑을 다시 낄게요.` · 정본 tagline도. 연쇄: w-break 예문이 6.0이라 18.3 `We need to break scrub and document it.`(exKo `스크럽을 중단하고 기록해야 해요.`)로, w-feel·w-nick 예문·exKo.
  - **6.4** → `Let's step back now and get a fresh pair.` · chunks `["Let's step back", "now", "and get", "a fresh pair", "."]` · words `[w-step, w-back, w-get, w-fresh, w-pair]` · ko `지금 물러나서 새 장갑을 받읍시다.` · 연쇄: w-get 예문·exKo.
  - **15.0(=tagline)** → `My glove just tore against the retractor, I'm stepping back, get me a new pair now.` · chunks `["My glove just tore", "against the retractor,", "I'm stepping back,", "get me", "a new pair now", "."]` · words `[w-tear, w-glove, w-retractor, w-step, w-back, w-get, w-pair]` · ko `견인기에 장갑이 찢어졌어요, 물러날 테니 지금 새 장갑을 주세요.` · 정본 tagline도. 연쇄: w-retractor 예문·exKo, order 15 줄 1 `…so I'm breaking scrub.` → `…so I'm stepping back.`(ko `…찢어져서 물러나요`).
  - 상황 6 뉘앙스 words에 w-break·w-scrub이 없어 V15 위반 0(모의 반영).
- **S4 [범위]★ 12.4(= order 12 줄 4)** `If you can't cover the cut, you should sit this case out.` → `If the policy says no, you should sit this case out.` · chunks `["If the policy", "says no,", "you should", "sit this case out", "."]` · words `[w-policy, w-should, w-sit, w-case, w-out]` · ko `규정상 안 된다고 하면 이번 케이스는 빠지셔야 해요.` · 근거 F12·F13. 연쇄: order 12 줄 4 같은 문장·why `…덮을 수 없으면 빠지라고 해요` → `…규정이 안 된다고 하면 빠지라고 해요`.
- **S5 5.4** `I'll keep my hands out so I don't touch your skin.` → `I'll keep my hands out so I don't touch your gloves.` · chunks `["I'll keep", "my hands out", "so I don't touch", "your gloves", "."]` · words `[w-keep, w-out, w-touch, w-glove]` · ko `손을 앞으로 내밀고 있을 테니 장갑에는 닿지 않게 할게요.` · 문제: 장갑을 끼워 주는 사람은 이미 장갑을 껴서 피부가 드러나 있지 않음 — 지켜야 할 것은 **착용자의 맨손이 멸균 장갑에 닿지 않는 것**(5.2 `don't touch my skin`과 방향도 반대, 저작자 A 지적). `당신` 표현도 없어짐.
- **S6 비KP chunks 구 경계(보고 — B가 고칠 때 함께)**
  - 2.0 `through the closed-glove / technique`(명사구를 끊음) → `["I'll guide you", "through", "the closed-glove technique", "."]`
  - 8.0(=tagline) `so that arm isn't / sterile anymore` → `["The sleeve dragged", "the back table,", "so that arm", "isn't sterile anymore", "."]`
  - 18.0(=tagline) `I saw that break / in technique`(break in technique를 끊음) → `["I saw", "that break in technique,", "and we can't", "just cover it up", "."]`
  - 18.4 `so let's call / it out`(call it out을 끊음) → `["I saw the contamination,", "so let's", "call it out", "and document it", "."]`

### 5-2. keyPhrase 문장의 ko만 (en·chunks 그대로, changes에 `fields: [ko]`)

- **KO1 15.3** `이 장갑 위반은 기록해야 해요.` → `이 장갑 파손은 기록해야 해요.` (W4와 함께) · 같은 말의 비KP 15.4 ko `새 장갑을 가져와서 바로 위반 사항을 기록합시다.` → `새 장갑을 가져와서 바로 파손을 기록합시다.`, order 15 줄 4 ko `그 뒤에 이 장갑 위반을 기록해야 해요` → `…파손을…`. 연쇄: w-document·w-breach exKo.
- **KO2 16.2** `공여 환자 검사 결과와 노출 양식이 필요해요.` → `노출원 환자 검사와 노출 보고 양식이 필요해요.` ('공여'는 기증자. w-source ko는 결정 11로 이미 '원천') · 연쇄: w-source·w-lab·w-form exKo, order 16의 '공여'.
- **KO3 17.3**(K5를 유지할 때) `산업보건팀을 호출하고 공여 검사 결과를 꺼내 주세요.` → `산업보건팀을 호출하고 노출원 환자 검사 결과를 꺼내 주세요.` · 연쇄: w-page·w-occupational·w-health exKo, order 17 줄 3 ko·why의 '공여'.
- **KO4 4.3** `손목 위쪽으로는 아무것도 없어야 해요.` → `손부터 손목 너머까지 아무것도 없어야 해요.` (en `Nothing on your hands past the wrist.` — 손과 손목·그 너머까지. F12·F13: 손과 손목 장신구 모두 제거) · 연쇄: w-nothing·w-past·w-wrist exKo, W3 cue.
- **KO5 11.3** `당신이 스친 자리를 다시 회복시킬게요.` → `스친 자리는 저희가 다시 무균 상태로 되돌릴게요.` (`당신`을 빼고, '회복시키다'를 무균 맥락으로) · 연쇄: w-recover·w-where exKo.
- **KO6 (약) 20.2** `당신이 만진 건 무엇이든 이제 오염된 거예요.` → `만지신 건 무엇이든 이제 오염된 거예요.` · 비KP 20.4 ko `지금 물러서세요, 당신이 만진 건 오염된 거예요.` → `지금 물러서세요, 만지신 건 오염된 거예요.`

ko를 바꾼 문장은 B가 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓴다.

### 5-3. 변경 목록(`changes-or-scrub-gowning.yaml`, 69건) 판정

- **word-remove 13** — 공통 8(time·hand·now·patient·room·hour·see·come)과 판단 5(new: fresh와 겹침 · big: large와 ko 같음 · please · two · water) 모두 타당. 상위 1할 상한 안.
- **word 10** — immediate → immediately 헤드워드(15.1이 부사), ko 8(drag 끌려 닿다 · cut 베인 상처 · change 갈다 · touch 만지다 · lab 검사 · source 원천 · pair 한 켤레 · cover 덮다 + 예문 8.4), double 예문 9.0 — 모두 타당. 다만 source를 '원천'으로 고쳤으면 그 예문 ko(16.2·17.3)의 '공여'도 함께 고쳤어야 함(KO2·KO3). '원천'보다 노출 사고에서 쓰는 '노출원'이 더 자연스러움(w-source ko `노출원`도 검토 — 다만 cue·dKo 조정이 따름, (약)).
- **문장 태그 46** — 헤드워드 ko와 다른 뜻으로 쓰인 자리를 뺀 것(doubles back · open cut · crash open · sharps injury · break in technique 등) 타당. 놓친 것: 구동사 속 out(W19, 권장).

---

## 6. 저작자 메모 판정

**A 메모(`notes-or-scrub-gowning-A.md`)**

| 지적 | 판정 |
|---|---|
| 17.1·17.4 `bleed it out under water` — CDC는 비누와 물, 짜내기 근거 없음 | **동의.** F1~F3 원문 확인. KP 17.1은 K1(바꾸기 강하게), 17.4는 S1★ |
| 6.2·13.2 `reglove closed` — 수술 중 교체는 멸균 동료가 돕는 방식이 흔함 | **동의.** F7 AST 원문 확인(소맷부리는 멸균 아님 → 보조 착용). K2·K3(바꾸기 중) |
| 9.2 `Put a larger pair underneath for comfort.` | **유지.** 안쪽 장갑을 크게 하는 것은 근거도 반대 근거도 못 찾음(F11 확인 못 함). 틀렸다고 단정할 수 없음 |
| 4.3 `Nothing on your hands past the wrist.` ko가 흐림 | **ko만 동의**(KO4). en은 손·손목 장신구 제거와 맞음(F12) |
| 16.2·17.3 노출원 검사는 직원 건강팀 몫, ko '공여' | **동의.** F6 원문 확인. 17.3은 `pull`(간호사가 꺼냄)이라 K5(바꾸기 약하게), 16.2는 `We need`(필요를 말함)라 유지(약), ko는 둘 다 KO2·KO3 |
| 상황 1 화자 섞임 | **동의, 범위는 더 넓음.** 1.1~1.3 KP 전부가 상대(순회간호사)의 말 — §9-1 (가). 1.0·1.4도 순회간호사의 말 |
| 상황 5 화자 섞임, 5.4 `your skin` | **동의.** KP 5.1~5.3은 착용자(상대 persona)의 말 — §9-1 (가). 5.4는 S5 |
| 19.3 `I'm gloved, hand me the blade.` | **동의.** 메스를 받는 사람은 집도의 — K7(바꾸기 약하게) |
| 6.0·6.4 `break scrub` 과함 | **동의.** F18 + swap 6 정답과 어긋남 — S3(15.0·order 15 줄 1도 같은 꼴이라 함께) |
| 11.3 `recover`가 re-cover인지 회복인지, ko 어색 | **ko만 동의**(KO5). en은 '무균 상태를 되돌린다'로 읽혀 유지. 부분만 다시 덮는 것이 맞는지는 F17(오염 물품 제거)과 어긋나지 않음 — 유지 |
| 12.2·12.4 덮으면 스크럽해도 되는 것처럼 들림 | **동의.** F12·F13. KP 12.2는 K4(바꾸기 약하게), 12.4는 S4★ |
| 15.3 breach `위반` → `파손` | **동의.** W4·KO1 |
| 13.0 `We're past two hours` 수치 | **유지.** AORN 요약의 60~150분 안이라(F10 2차) 틀린 수치가 아님. 상황 설정(지금 두 시간 넘음)이지 규칙으로 말한 것이 아님 |
| 결정 11 정리(삭제 13·ko 8·헤드워드·예문·태그 46) | **타당**(§5-3). 작은말(back·out·up·over·through)을 남긴 판단도 받되 `out`만은 구동사 쓰임이 9문장이라 W19(권장) |

**B 메모(`notes-or-scrub-gowning-B.md`)** — 대부분 A 메모와 같은 지적이고 en을 바꾸지 않은 것은 맞는 처리다.

| 지적 | 판정 |
|---|---|
| 17.1·17.4 짜내기, why에서 권하지 않음 | 동의(K1·S1). 문장이 바뀌면 B가 v46 필드를 새로 씀 |
| 9.2 안쪽 장갑 크기 | 유지(위와 같음) |
| 11.3 recover ko | ko만(KO5) |
| 4.3 ko 범위 | ko만(KO4) |
| 15.3·15.4 breach `위반` | 동의(W4·KO1) |
| 16.1·16.4 노출 처치 문장 오답을 '세척할 물을 찾고' 꼴, 나머지는 사실문 | 노출 처치 문장은 정답 동사를 남긴 오답이 어렵다는 판단 받음. 다만 K1·S1로 17.1·17.4가 바뀌면 그 두 문장의 오답은 새로 씀(사실문이 정답처럼 읽히지 않게) |

---

## 7. 표 — distractorsEn 품사가 다른 것, 정답으로도 맞는 오답, 정답의 다른 뜻을 쓴 오답

**정답으로도 맞는 오답**

| 어디 | 오답 | 왜 맞는가 | 고칠 것 |
|---|---|---|---|
| w-nothing ★ | `anything` | ko `아무것도`가 not anything의 뜻 | W3 |
| w-restart ★ (decoyChips) | `rest`+`art` | 조각만으로 restart | W1 |
| w-recover ★ (decoyChips) | `rec`+`over` | 조각만으로 recover | W2 |
| swap 7 ★ | `Scrub only the fingers that you touched the faucet with.` | 기관 정책(닿은 부위 다시 씻기)에 맞음(F14) | N1 |
| w-someone (약) | `anyone` | 16.0·16.3에 그대로 붙음 | W5 |
| w-should (약) | `could` | 12.0 `whether you could scrub in` | W6 |
| w-clean (약) | `clear` | 19.1 `Fast but clear` | W7 |
| slider 10 (약) | [1] `That's latex, put it back and get the other one.` | 분명하고 무례하지 않아 [0]과 같이 맞음 | N5 |
| w-drag (약) | `draw` | '끌다'로 ko `끌려 닿다`와 뜻이 가까움(품사 문제의 `drug`과 함께) | §7 표 대안 `brag, dredge` |

**정답의 다른 뜻·같은 뜻 둘을 쓴 오답(distractorsKo)**

| 어디 | 오답 | 문제 | 고칠 것 |
|---|---|---|---|
| w-margin | `경계선` | margin의 다른 뜻(가장자리), cue에도 나옴 | W17 |
| show · bare · unsterile · contaminate · contamination | `가리다·숨기다` · `덮인·감싼` · `무균의·멸균의` · `소독하다·멸균하다` · `소독·멸균` | 두 오답이 같은 뜻 | W16 |
| w-breach(정답 ko 자체) | `위반` | 틀린 뜻 | W4 |

**품사가 다른 distractorsEn — 98단어(W18).** "품사가 다른 것"은 이 주제 문장에서의 쓰임과 다른 오답이다. 대안은 길이 규칙·정답과 같지 않음을 스크립트로 확인했고, 문장에 넣었을 때 뜻이 통하지 않는 말로 골랐다(전치사·조동사처럼 뜻이 가까운 말이 많은 자리는 B가 한 번 더 문장에 대 보기).

| # | 단어 | 지금 distractorsEn | 품사가 다른 것 | 대안(같은 품사) |
|---|---|---|---|---|
| 1 | whole | hole, while | hole, while | holy, solo |
| 2 | scrub | shrub, scrap | shrub | scrap, strum |
| 3 | gown | grown, clown | grown | crown, clown |
| 4 | touch | teach, tough | tough | teach, torch |
| 5 | only | early, oily | oily | early, oddly |
| 6 | tie | tire, tile | tile | tire, tip |
| 7 | through | though, thorough | though, thorough | beneath, beyond |
| 8 | push | pull, plush | plush | pull, pinch |
| 9 | yet | yeast, yelp | yeast, yelp | soon, ever |
| 10 | grab | grub, drag | grub | grate, drag |
| 11 | toss | toes, boss | toes, boss | toast, tote |
| 12 | double | doable, trouble | trouble | doable, dubious |
| 13 | move | mood, movie | mood, movie | mold, mow |
| 14 | per | pen, peer | pen, peer | near, past |
| 15 | once | ounce, twice | ounce, twice | until, unless |
| 16 | reach | teach, rich | rich | teach, reel |
| 17 | never | ever, newer | newer | ever, neatly |
| 18 | polish | punish, publish | punish, publish | pollen, lotion |
| 19 | sink | sing, sick | sing, sick | sign, zinc |
| 20 | need | knead, needle | needle | knead, heed |
| 21 | short | sharp, shut | shut | sharp, shorn |
| 22 | past | pest, post | pest, post | near, beside |
| 23 | wrist | wrest, waist | wrest | waist, crest |
| 24 | under | upper, other | upper, other | above, after |
| 25 | straight | strait, strict | strait, strict | slightly, strictly |
| 26 | skin | skip, skim | skip, skim | shin, scalp |
| 27 | over | oven, other | oven, other | under, along |
| 28 | out | our, oat | our, oat | down, off |
| 29 | nick | neck, sick | sick | neck, knack |
| 30 | break | brake, bleak | bleak | brake, breed |
| 31 | think | thank, thing | thing | thank, blink |
| 32 | fresh | flesh, fresco | flesh, fresco | frail, frank |
| 33 | pair | fair, peer | fair | peer, pail |
| 34 | field | filed, yield | filed | yield, shield |
| 35 | until | unless, untie | untie | unless, while |
| 36 | get | gut, jet | gut, jet | bet, wet |
| 37 | count | court, mount | court | mount, coat |
| 38 | drag | drug, draw | drug, draw (`draw`는 뜻이 가까움(끌다)) | brag, dredge |
| 39 | anymore | anyway, anyone | anyone | anyway, anywhere |
| 40 | cover | cove, clover | cove, clover | hover, cower |
| 41 | right | ripe, light | ripe, light | tight, quite |
| 42 | sharp | shape, short | shape | short, sheer |
| 43 | bone | bore, bond | bore | bond, cone |
| 44 | mean | meal, mine | meal, mine | moan, meet |
| 45 | put | pit, pat | pit | pat, pet |
| 46 | large | lunge, larva | lunge, larva | lean, lax |
| 47 | underneath | underline, undertake | underline, undertake | overhead, underway |
| 48 | comfort | comfit, comport | comport | comfit, compost |
| 49 | show | shoe, shower | shoe, shower | shove, sow |
| 50 | pull | push, pill | pill | push, poll |
| 51 | free | tree, flee | tree, flee | fine, full |
| 52 | check | chick, cheek | chick, cheek (`chick` 불쾌, W9) | chuck, cheer |
| 53 | every | very, evil | very, evil | either, neither |
| 54 | swap | swan, wasp | swan, wasp | swat, sway |
| 55 | fix | fax, six | six | fax, mix |
| 56 | bare | bore, bark | bore, bark | rare, base |
| 57 | cross | cress, crash | cress | crash, crease |
| 58 | where | were, wear | were, wear | when, why |
| 59 | again | against, agent | against, agent | alone, ago |
| 60 | whether | weather, wither | weather, wither | whereas, whenever |
| 61 | should | shoulder, could | shoulder, could (`could`는 정답 둘, W6) | would, might |
| 62 | may | mat, maybe | mat, maybe | must, will |
| 63 | lose | loose, lock | loose | lock, lure |
| 64 | integrity | integral, intensity | integral | intensity, integration |
| 65 | after | alter, afar | alter, afar | amid, across |
| 66 | long | lung, along | lung, along | lone, low |
| 67 | wear | weir, where | where | weir, weave |
| 68 | change | charge, chance | chance | charge, channel |
| 69 | reminder | remainder, reminded | reminded | remainder, remover |
| 70 | next | text, nest | text, nest | neat, nice |
| 71 | too | two, tool | two, tool | quite, barely |
| 72 | small | smell, shall | smell, shall | smart, smelly |
| 73 | fully | fairly, fuel | fuel | fairly, falsely |
| 74 | close | cloth, clove | cloth, clove | clothe, cloak |
| 75 | sterility | sterilize, fertility | sterilize | fertility, stability |
| 76 | size | sign, seize | seize | sign, site |
| 77 | up | us, upon | us, upon | down, out |
| 78 | prep | prop, prey | prey | prop, prepay |
| 79 | document | documentary, dominant | documentary, dominant | dominate, decorate |
| 80 | blood | blond, flood | blond | flood, bloom |
| 81 | splash | splice, spleen | spleen | splice, splay |
| 82 | needlestick | needless, nightstick | needless | needlework, nightstick |
| 83 | help | held, hemp | held, hemp (`hemp` 불쾌, W11) | yelp, heal |
| 84 | surgical | surgery, surgeon | surgery, surgeon | surreal, spherical |
| 85 | call | calm, fall | calm | fall, cull |
| 86 | safety | safe, salary | safe | salary, safari |
| 87 | save | sale, shave | sale | shave, salve |
| 88 | fast | fact, fist | fact, fist | last, past |
| 89 | clean | clear, clan | clear, clan (`clear`는 정답 둘, W7) | clammy, clumsy |
| 90 | quick | quit, quiet | quit | quiet, quirky |
| 91 | blade | blame, blond | blond | blame, blaze |
| 92 | away | awake, aware | awake, aware | aside, ahead |
| 93 | give | five, live | five | live, dive |
| 94 | wide | wise, wine | wine (`wine` 술, W10) | wise, wild |
| 95 | around | abound, aground | abound, aground | among, across |
| 96 | inside | outside, beside | beside (예문 1.0에서 명사) | outside, insole |
| 97 | outside | inside, upside | upside | inside, beside |
| 98 | toward | forward, onward | forward, onward | beyond, behind |

---

## 8. 기계적 전수 확인 결과

스크립트: `_reviewA_or-scrub-gowning_dump.py`(덤프 `_sents.txt`·`_nuance.txt`·`_words.txt`), `_reviewA_or-scrub-gowning_mech.py`(swap·길이·decoyChips), `_reviewA_or-scrub-gowning_check.py`(대안 검증·모의 반영). 검증 함수는 `verify_lesson_content.py`의 `assembles_to`·`min_chunks_for`·`meaningful_chunks`·`dangling_chunks`·`length_tell`·`word_appears`를 그대로 불러 썼다.

- **pair** — 이 주제에는 pair가 없다(0). 해당 없음.
- **위치 분포** — slider answerAt 0:7·1:7·2:7, swap 정답 자리 0:7·1:7·2:7, context 어색한 장면 0:7·1:7·2:7. 고름.
- **context** — word가 세 장면 모두에 있음 21/21. 어색한 장면은 모두 듣는 사람·자리 불일치(§4-2 유형 셋). 억지 장면 2(C1·C2), why가 장면과 어긋남 3(C3~C5).
- **swap** — `before[0]`·`before[2]`가 빈 문자열이고 `before[1]`이 options 안에 있음 21/21. swap `ko`가 정답 뜻 21/21((약) 1 — §4-3).
- **단어 오답 길이** — distractorsEn·distractorsKo 길이 위반 0(공백 뺀 글자 수 1.25배·3자). 이 검토가 낸 한국어 대안(W4·W16·W17) 7개도 길이 통과, 다른 단어의 ko와 겹침 0(`기록하다`는 w-document ko라 `지우다`로 바꿈).
- **decoyChips** — 다른 경로로 정답을 만드는 조합 2(restart·recover, W1·W2). 금칙 조각 목록 대조: `gin` 3·`pot` 1(일상어라 유지). 눈으로 본 것: `lager`·`cuss`·`come` 2(W14·W15). 바꿀 대안 9개 모두 다른 경로 없음 확인.
- **distractorsEn 품사** — 98단어가 품사가 다름(§7). 정답으로도 맞는 오답 4(W3·W5~W7). 불쾌 5(W8~W12).
- **chunks(V8·V9를 넘어 구 경계)** — KP 13문장(§9-3), 비KP 4문장(S6). 모든 대안이 V5·V8·V9 통과.
- **persona·3인칭** — 문장 126개에 상대를 3인칭으로 부르는 말(he·she·they·the circulator 등) 없음. `당신` 4문장(KO5·KO6·S5).
- **keyPhrase 화자** — 63문장 전부를 persona·tagline·brief·goals와 대조(§9-1). seed 불일치 15상황, 개별 KP 2(K6·K7).
- **고친 뒤 확인(모의 반영)** — S1~S5와 K1~K7 대안의 words를 모두 얹어 돌림: 상황마다 서로 다른 단어 12 이상(W19까지 얹으면 최소 11 — 상황 18), **뉘앙스 `words`가 모두 그 상황 문장에 있음(V15 위반 0)**, 고아 단어는 w-bleed 1(K1과 S1을 둘 다 받을 때만 → word-remove). K4·S4로 상황 12에서 w-cover가 빠져도 8.4·18.0에 남고 상황 12 뉘앙스 words에 없음.
- **변경 목록** — 69건(word-remove 13 · word 10 · sentence 46)을 스크립트로 셈.

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

KP en을 바꾸기로 하면 **정본 `server/content/nurse/topics/or.yaml`의 `keyPhrases`**(검사기 V4가 여기서 읽음)와 `in-or-scrub-gowning.json`의 같은 문자열을 함께 바꿔야 한다. 바꾸면 그 문장의 chunks·ko·v46 필드(B), 그 문장을 example로 쓰는 단어의 example·exKo, 뉘앙스 보기·example, order 줄이 따라 바뀐다(항목마다 적음). 대안 chunks는 모두 V5·V8·V9 함수로 확인했고(`_reviewA_or-scrub-gowning_check.py`), 대안은 대화 상대를 3인칭으로 부르지 않는다.

### 9-1. keyPhrase 화자 점검(63문장 전부) — seed 결정

keyPhrase는 학습자(수술실 간호사)의 말이고 tagline은 상대(persona)의 첫 말이다. 상황마다 persona·tagline·brief·goals와 keyPhrase 세 문장의 목소리를 대조했다.

| 상황 | persona(상대) | tagline의 목소리 | brief·goals가 말하는 학습자 | KP 3문장의 목소리 | 판정 |
|---|---|---|---|---|---|
| 0 손씻기 | 신규 순회간호사(단계마다 확인을 구함) | 가르치는 쪽 `Start at the fingertips and work down…` | 손씻기를 하는/가르치는 쪽 | 가르치는 쪽(0.1~0.3) | **(나)** tagline이 학습자 목소리 |
| 1 가운 착용 | 순회간호사(동작을 미리 안내) | 순회간호사 `Let me open the gown for you…` | **가운을 입는 쪽**(brief "도움을 받아 착용") | **순회간호사**(1.1 `Hold the gown by…`·1.3 `I'll tie the back…`) | **(가)** KP가 상대 목소리 |
| 2 폐쇄식 장갑 | 스크럽테크(손 위치를 짚어 줌) | 안내하는 쪽 `…I'll guide the closed-glove technique.` | **장갑을 끼는 쪽** | **안내하는 쪽**(2.1~2.3 명령) | **(가)** |
| 3 손 말리기 | 선임 스크럽테크(방향을 강조) | 가르치는 쪽 `Blot from fingertips…` | **말리는 쪽** | **가르치는 쪽**(3.1~3.3 명령) | **(가)** |
| 4 장신구 | 신규 간호사(규정을 되묻는다) | 가르치는 쪽 `Rings, watch, and polish all come off…` | 준비시키는 쪽 | 가르치는 쪽 | **(나)** |
| 5 두 번째 착용자 | 스크럽테크(동작을 리드) | **착용자** `…open-glove me while I keep my hands out.` | **끼워 주는 쪽**(goals "개방식 장갑을 무균으로 끼워 준다") | **착용자**(5.1 `Hold the glove open…`·5.2 `don't touch my skin`·5.3 `stretch the cuff over my gown sleeve`) | **(가)** |
| 6 장갑 천공 | 스크럽테크(문제를 바로 알림) | **천공된 사람** `I felt a nick…reglove me now.` | 천공된 사람(goals "손상된 장갑을 즉시 교체한다") | 천공된 사람(6.1~6.3) | **(나)** + persona 성격도 학습자 묘사 |
| 7 손씻기 오염 | 동료 간호사(상황을 소리 내어 확인) | **오염된 사람** `My hand brushed the faucet…` | 오염된 사람(재시작을 판단) | 오염된 사람(7.1~7.3) | **(나)** |
| 8 소매 오염 | 스크럽테크(오염 부위를 짚음) | 짚어 주는 쪽 `…so that arm isn't sterile anymore.` | 가운 입은 쪽 | 가운 입은 쪽(8.1 `My cuff…`) | ✓ |
| 9 이중 장갑 | 정형외과 스크럽테크(근거를 듦) | 제안 `…so let's double glove.` | 판단하는 쪽 | 설명(9.1~9.3) | ✓ (둘 다 같은 편 — 어색하지 않음) |
| 10 라텍스 | 순회간호사(라벨 재확인) | 지시 `…pull only latex-free gloves…` | 고르는 쪽 | 확인·지시 | ✓ |
| 11 필드 접촉 | 신규 스크럽테크 worried(사과하며 지시를 구함) | **지적하는 쪽** `You reached over the sterile field…` | 지적·회복하는 쪽 | 지적하는 쪽(11.1~11.3) | **(나)** |
| 12 손 상처 | 선임 순회간호사(안전 규정을 설명) | 상처 난 사람에게 말하는 쪽 `You've got an open cut…` | 판단하는 쪽 | **상처 난 사람에게 말하는 쪽**(12.2 `Cover it, or you…`) | **(가)** 둘 다 같은 쪽 — 상처 난 사람이 없음 |
| 13 장시간 장갑 | 스크럽테크(시간을 짚음) | 스크럽 `We're past two hours…` | 교체를 관리하는 쪽 | 순회 쪽(13.2 `I'll open a fresh pair…`) | ✓ |
| 14 가운 사이즈 | 순회간호사(필요를 바로 말함) | 짚어 주는 쪽 | 가운 입은 쪽 | 가운 입은 쪽(14.2 `Grab me…`) | ✓ |
| 15 장갑 관통 | 스크럽테크(위기에 침착, 지시를 명확히) | **찢어진 사람** `My glove just tore…` | 찢어진 사람(goals "관통 즉시 장갑을 교체") | 찢어진 사람(15.1~15.3) | **(나)** + persona 성격도 학습자 묘사 |
| 16 혈액 노출 | 스크럽테크 **anxious** | **노출된 사람** `Blood splashed into my eye…` | 노출된 사람(goals "즉시 세척하고…") | 노출된 사람(16.1~16.3) | **(나)** + persona mood |
| 17 바늘 자상 | 스크럽테크 **pain**(통증에도 절차를 챙김) | **찔린 사람** `I got a needlestick…` | 찔린 사람 | 찔린 사람(17.1~17.3) | **(나)** + persona mood |
| 18 은폐 목격 | 선임 순회간호사(원칙을 굽히지 않음) | 지적 `…we can't just cover it up.` | 지적·보고하는 쪽 | 지적하는 쪽 | ✓ (상대도 같은 편이라 긴장은 약함 — 유지) |
| 19 응급 착용 | 스크럽테크(빠르고 분명하게 지시) | **입는 쪽** `…gown and glove me fast…` | 입는 쪽(brief "착용하세요") | 입는 쪽(19.1 `open my gown and gloves`) | **(나)** |
| 20 미착용자 | 이송 직원 worried(사과하며 물러섬) | **막는 쪽** `Stop, you're not sterile…` | 막는 쪽 | 막는 쪽 | **(나)** |

**권고(seed 결정):** (가)·(나) 모두 **keyPhrase en은 그대로 두고 정본 seed(persona·tagline·brief·goals)를 고친다(선택 A).** KP를 학습자 목소리로 다시 쓰는 길(선택 B)은 (가) 15문장과 그 v46 필드·예문·뉘앙스·order가 모두 바뀌어 훨씬 무겁다. 이전 묶음의 tagline·brief·goals seed 패치와 같은 꼴이다. tagline은 seed만 바꾸고, 지금 tagline과 같은 문장 X.0은 학습자의 말이라 **그대로 둔다**((가)에서는 지금 tagline이 학습자 목소리가 되어 오히려 맞아짐).

- **(가) 1 무균 가운 착용** — persona → `sub: 스크럽테크`(가운을 입는 쪽, speakingStyle `동작을 하나씩 확인받는다`) · tagline `I'm scrubbed and dry—can you help me into my gown?` · brief `순회간호사로서 스크럽 동료가 가운을 무균으로 입도록 도우세요.` · goals `['가운의 안쪽만 잡도록 안내한다', '뒤를 묶어 앞쪽 무균을 지킨다']`. 1.0·1.4·KP 1.1~1.3이 모두 학습자(순회간호사)의 말로 맞아진다.
- **(가) 2 폐쇄식 장갑 착용** — persona → `sub: 신규 스크럽테크`(speakingStyle `단계마다 묻는다`) · tagline `This is my first time closed gloving—can you talk me through it?` · brief `신규 동료가 closed gloving으로 장갑을 끼도록 단계마다 안내하세요.` · goals `['손이 소매 밖으로 나오지 않게 안내한다', 'closed gloving 순서를 정확히 짚어 준다']`. swap 2의 who(`간호사 → 신규 간호사`)가 이미 이 구도다.
- **(가) 3 손 무균 건조** — persona → `sub: 신규 스크럽테크` · tagline `How do I dry off without contaminating my hands?` · brief `동료가 무균 수건으로 손끝에서 팔꿈치 방향으로 말리도록 안내하세요.` · goals `['손끝에서 팔꿈치 방향으로만 말리게 한다', '수건 한 면당 한 손만 쓰게 한다']`. slider 3 cue(동료가 세게 문질러도 되냐고 물음)가 이미 이 구도다.
- **(가) 5 두 번째 착용자 보조** — KP가 착용자의 말이므로 학습자를 **착용자**로: persona → `sub: 스크럽테크`(이미 가운·장갑을 낀 쪽, speakingStyle `장갑을 벌려 잡고 기다린다`) · tagline `I'm already gowned and gloved—hold your hand out and I'll glove you.` · brief `이미 무균인 동료에게 개방식으로 장갑을 끼워 달라고 하고 무균을 지키며 받으세요.` · goals `['장갑을 끼워 주는 동료에게 순서를 짚어 준다', '맨손이 동료의 멸균 장갑에 닿지 않게 한다']`. 5.0(지금 tagline)·5.4(S5 뒤)도 착용자의 말로 맞음.
- **(가) 12 손 상처·피부염** — persona → `sub: 스크럽테크`(손에 상처가 있는 쪽, mood `worried`, speakingStyle `들어가도 되는지 묻는다`) · tagline `I've got a small cut on my hand—can I still scrub in?` · brief `손에 상처가 있는 동료가 스크럽에 들어갈지 규정과 담당자 판단으로 정하도록 도우세요.` · goals `['손 상처가 무균에 미치는 위험을 설명한다', '규정을 확인하고 담당자 판단으로 연결한다']`(지금 goal 2 `참여 여부와 보호 조치를 결정한다`는 학습자가 정하는 꼴이라 F13과도 어긋남).
- **(나) tagline만(필요하면 persona 성격도) 상대 목소리로:**
  - 0 `I've never seen a full surgical scrub—can you walk me through it?`
  - 4 `Do I really have to take my ring off before I scrub?`
  - 6 persona → `sub: 순회간호사`(personality `침착하게 돕는다`, speakingStyle `필요한 것을 묻는다`) · tagline `You stopped—is something wrong with your glove?`
  - 7 persona → 서두르는 동료(swap 7 who와 같음, personality `서두름`, speakingStyle `지름길을 권한다`) · tagline `You barely touched the faucet—can't you just keep going?`
  - 11 `Oh no, I think I reached over the field before I was gloved—what do I do?`
  - 15 persona → `sub: 순회간호사`(personality `침착하게 돕는다`) · tagline `Your glove's torn—what do you need from me?`
  - 16 persona → `sub: 순회간호사`(mood `neutral`, personality `침착함`, speakingStyle `다음 할 일을 묻는다`) · tagline `Did something just splash in your eye? What do you need?`
  - 17 persona → `sub: 순회간호사`(mood `neutral`) · tagline `Did you just get stuck? Tell me what you need.`
  - 19 persona → `sub: 순회간호사`(personality `압박에도 정확함`, speakingStyle `짧게 묻는다`) · tagline `Crash open in two minutes—what do you need opened first?`
  - 20 `Sorry, I just need to drop this off by the table—is that okay?`
- (약) 9 goals `수술 위험도에 따라 이중 장갑을 결정한다` → `이중 장갑을 기본으로 하고, 위험이 큰 수술에서 빠뜨리지 않는다`(F10, N7). brief도 `…double gloving 적용을 판단하세요` → `…double gloving을 챙기세요`.

### 9-2. keyPhrase 문장 결정

- **K1 바늘 자상 17.1** `Sharps injury, I'm bleeding it out under water now.` · 문제: 짜내기를 처치로 가르침 — CDC는 비누와 물로 씻기, 짜내기가 위험을 더 줄인다는 근거 없음(F1·F2·F3 원문 확인). 같은 상황의 slider·swap·context는 "비누와 물로 씻고 바로 보고"라 KP와 뉘앙스가 어긋남. (F4 — 짜내기가 금지는 아니므로 "짜내지 마라"로 바꾸지는 않음) · 대안 `Sharps injury, I'm washing it with soap and water now.`(chunks `["Sharps injury,", "I'm washing it", "with soap and water", "now", "."]`, words `[w-injury]`, ko `날카로운 물품에 다쳤어요, 지금 비누와 물로 씻고 있어요.`) · **권고: 바꾸기(강하게).** 연쇄: w-bleed 예문(17.1) — S1과 함께면 w-bleed word-remove, w-out·w-under는 다른 문장에 남음. order 17 줄 1은 `…washing it with soap and water now.`로 맞춤(S1). seed goals 그대로 맞음.
- **K2 장갑 천공 6.2** `Open me a new glove and I'll reglove closed.` · 문제: 가운을 입은 채 수술 중 장갑을 바꿀 때 소맷부리는 멸균이 아니라 폐쇄식이 아니라 **멸균 동료가 끼워 주는 보조 착용**(F7 AST 원문 확인, F8 AORN 2차) · 대안 `Open me a new glove so someone sterile can glove me.`(chunks `["Open me", "a new glove", "so someone sterile", "can glove me", "."]`, words `[w-open, w-glove, w-someone, w-sterile]`, ko `새 장갑을 열어 주세요, 멸균 상태인 사람이 끼워 줄 수 있게요.`) · **권고: 바꾸기(중).** 연쇄: w-reglove 예문 6.2 → 6.3 `Don't touch the field until I'm regloved.`(exKo `제가 장갑을 다시 낄 때까지 필드를 만지지 마세요.`), order 6 줄 2 같은 문장·ko, 6.2에서 w-closed가 빠져도 2.0에 남음. swap 6 words(w-reglove)는 6.0·6.3에 남음.
- **K3 장시간 장갑 교체 13.2** `I'll open a fresh pair and you reglove closed.` · 문제: K2와 같음 · 대안 `I'll open a fresh pair, and someone sterile can glove you.`(chunks `["I'll open", "a fresh pair,", "and someone sterile", "can glove you", "."]`, words `[w-open, w-fresh, w-pair, w-someone, w-sterile, w-glove]`, ko `새 장갑을 열어 드릴 테니 멸균 상태인 사람이 끼워 줄 거예요.`) · **권고: 바꾸기(중).** 연쇄: order 13 줄 3 같은 문장·ko, 13에서 w-reglove·w-closed가 빠져도 다른 상황에 남고 상황 13 뉘앙스 words에 없음(V15 0).
- **K4 손 상처 12.2** `Cover it, or you may need to sit this case out.` · 문제: 상처를 덮으면 스크럽해도 되는 것처럼 들림 — 손의 손상된 피부·병변은 활동 제한, 스크럽 여부는 정책·담당자 판단(F12 2차, F13 원문 확인). 뉘앙스(slider·swap·context 12)는 "규정부터 확인"이라 어긋남 · 대안 `With an open cut, you may need to sit this case out.`(chunks `["With an open cut,", "you may need", "to sit", "this case out", "."]`, words `[w-cut, w-may, w-need, w-sit, w-case, w-out]`, ko `손에 열린 상처가 있으면 이번 케이스는 빠지셔야 할 수도 있어요.`) · **권고: 바꾸기(약하게)** — `may`로 이미 조건이 붙어 있어 강하지는 않음. 연쇄: w-may·w-sit 예문(12.2) exKo, 12.2·12.4에서 w-cover가 빠져도 8.4·18.0에 남음. 9-1 (가) 12 seed와 함께.
- **K5 바늘 자상 17.3** `Page occupational health and pull the source labs.` · 문제: 노출원 검사는 고용주(직원 건강팀)가 **동의를 받아** 진행 — 간호사가 검사 결과를 "꺼내는" 일이 아님(F6 원문 확인, F5). ko `공여`도 틀림 · 대안 `Page occupational health about testing the source patient.`(chunks `["Page occupational health", "about testing", "the source patient", "."]`, words `[w-page, w-occupational, w-health, w-source]`, ko `노출원 환자 검사 건으로 산업보건팀을 호출해 주세요.`) · **권고: 바꾸기(약하게).** 유지하면 ko만 KO3. 연쇄: w-page·w-occupational·w-health 예문 exKo, 17에서 w-pull·w-lab이 빠져도 10.0·16.2에 남음. order 17 줄 3 `Pull the source patient's labs for them.` → `They'll arrange testing for the source patient.`(ko `노출원 환자 검사는 그쪽에서 진행할 거예요`), order why `공여 환자 검사 결과를 준비하고` → `노출원 환자 검사는 산업보건팀에 맡기고`. seed goals 2 `오염 경위를 보고하고 후속 검사를 준비한다`도 `오염 경위를 보고하고 후속 검사는 산업보건팀에 연결한다`로(K5를 유지해도 (약)으로 권함 — 12 goal 2와 같은 꼴).
- **K6 장갑 관통 15.2** `Step back from the wound while I change.` · 문제: 장갑이 찢어진 사람이 상대에게 물러서라고 함 — 물러나야 하는 사람은 갈아 끼는 본인(swap 15·slider 15 정답 `I'm stepping back…`). (나) seed를 고치면 상대는 순회간호사라 애초에 상처 곁에 있지 않음 · 대안 `I'll step back from the wound while I change.`(chunks `["I'll", "step back", "from the wound", "while I change", "."]`, words `[w-step, w-back, w-wound, w-change]`, ko `교체하는 동안 저는 상처에서 물러서 있을게요.`) · **권고: 바꾸기(약하게).** 연쇄: w-wound 예문(15.2) exKo, order 15 줄 2 같은 문장·ko, 줄 3 `Okay, I'm regloved, so you can come back in.` → `Okay, I'm regloved, so I'm coming back in.`(ko `다시 꼈으니 다시 들어갈게요`), order why `물러서게 하고` → `물러나 있고`.
- **K7 응급 착용 19.3** `I'm gloved, hand me the blade.` · 문제(저작 전 후보·저작자 A): 메스를 받아 쓰는 사람은 집도의이고, 스크럽은 건네는 쪽이다 · 대안 `I'm gloved, ready to pass the blade.`(chunks `["I'm gloved,", "ready to pass", "the blade", "."]`, words `[w-glove, w-blade]`, ko `장갑 다 꼈어요, 메스를 건넬 준비 됐어요.`) — 상대가 누구든(지금 persona 스크럽테크든, 9-1 (나) 19를 받아 순회간호사든) 맞는 상태 알림이라 **seed 결정과 무관하게 쓸 수 있음** · 다른 안(9-1 (나) 19 seed를 받아 상대가 순회간호사일 때만) `I'm gloved, open the blade onto the field.`(chunks `["I'm gloved,", "open the blade", "onto the field", "."]`, words `[w-glove, w-open, w-blade, w-field]`, ko `장갑 다 꼈어요, 메스날을 필드에 열어 주세요.`) — 순회간호사가 멸균 물품을 손으로 건네지 않고 필드에 열어 준다는 것은 **일반 관행(F 행 없음, 원문 확인 못 함)** · 두 안 모두 함수 확인 · **권고: 바꾸기(약하게).** 연쇄: w-blade 예문 exKo, order 19 줄 3 `I'm gloved, so hand me the blade.` → `I'm gloved, so I'm ready to pass the blade.`(ko `장갑을 다 꼈으니 메스를 건넬 준비가 됐어요`), order why `다 끼면 메스날을 달라고 하고` → `다 끼면 메스를 건넬 준비가 됐다고 하고`.
- **K8 혈액 노출 16.2** `We need source patient labs and the exposure form.` · 문제: 노출원 검사는 직원 건강팀 몫(F6) · 대안 `We need the exposure form, and occupational health will handle source testing.`(무거움) · **권고: 유지(약하게)** — 필요한 것을 말하는 꼴이지 간호사가 지시하거나 꺼내는 말이 아님. ko만 KO2.
- **유지 권고(검토함):**
  - 9.2 `Put a larger pair underneath for comfort.` — 안쪽 장갑을 크게 하는 근거·반대 근거 모두 못 찾음(F11 확인 못 함).
  - 7.2 `There's no shortcut, I have to restart the scrub.` — "처음부터"의 근거는 못 찾았지만 틀렸다는 근거도 없음(F14). swap 7은 N1로 정답 둘만 없앰.
  - 3.1 `Blot, don't rub, …` (F15 확인 못 함) · 8.3 `…a sterile sleeve cover or a regown.` (F16 확인 못 함).
  - 4.3 `Nothing on your hands past the wrist.` — en은 손·손목 장신구 제거와 맞음(F12). ko만 KO4.
  - 11.3 `We'll recover the field where you brushed it.` — ko만 KO5.
  - 15.3 `We need to document this glove breach.` — ko만 KO1.
  - 18.3 `We need to break scrub and document it.` — 상황 18은 무균 기법 위반을 본 것이라 가운·장갑을 벗고 다시 입는 일이 맞을 수 있음(F18).
  - 13.1 `Gloves lose integrity after long wear, time to change.` — 주기적 교체(F10)와 맞음.
  - 14.1 `…that's a sterility gap.` — 앞을 다 덮지 못한다는 뜻으로 읽힘(S2와 달리 등을 멸균이라 하지 않음).
  - 10.1 `…so nitrile only.` — 라텍스 프리 장갑에는 다른 합성 재질도 있어 좁게 말한 것이지만 안전 문제 없음.
  - 11.2 `Step back and regown before you touch anything.` — 아직 가운 전이었다면 `regown`이 살짝 어긋나지만 표현 문제.
  - 0.1~0.3·1.1~1.3·2.1~2.3·3.2·3.3·4.1·4.2·5.1~5.3·6.1·6.3·8.1·8.2·9.1·9.3·10.2·10.3·11.1·12.1·12.3·13.3·14.2·14.3·15.1·16.1·16.3·17.2·18.1·18.2·19.1·19.2·20.1~20.3 — 사실·범위 문제 없음(화자는 9-1에서 seed로 처리).

### 9-3. keyPhrase chunks 구 경계(보고만 — 대안은 V8 조각 수를 지킴, 모두 함수로 확인)

- 1.1 `by the inside / shoulder seams`(명사구를 끊음) → `["Hold the gown", "by", "the inside shoulder seams", "only", "."]`
- 2.2 `through the gown / sleeve` → `["Grab the glove", "through", "the gown sleeve", "."]`
- 5.3 `over my gown / sleeve` → `["Now stretch", "the cuff", "over my gown sleeve", "."]`
- 8.1 `a non-sterile / edge` → `["My cuff", "touched", "a non-sterile edge", "."]`
- 8.3 `a sterile sleeve / cover` → `["I'll need", "a sterile sleeve cover", "or", "a regown", "."]`
- 13.3 `for the next / glove change` → `["Let's set", "a reminder", "for", "the next glove change", "."]`
- 15.3 `this glove / breach` → `["We need", "to document", "this glove breach", "."]`
- 16.2 `source / patient labs` → `["We need", "source patient labs", "and", "the exposure form", "."]`
- 17.2 `in the surgical / field` → `["That needle", "was", "in the surgical field", "."]`
- 12.2(K4를 유지할 때) `to sit / this case out`(구동사를 끊음) → `["Cover it,", "or", "you may need", "to sit this case out", "."]`
- (약) 6.3 `until I'm / regloved` → `["Don't touch", "the field", "until", "I'm regloved", "."]`
- (약) 7.2 `I have / to restart`(have to를 끊음) → `["There's no shortcut,", "I have to", "restart", "the scrub", "."]`
- (약) 12.3 `before you / scrub in` → `["Let's check policy", "before", "you scrub in", "."]`
- (피할 수 없음) 14.2 `the next size / up` — 합치면 조각이 2개라 V8(6낱말 → 3)에 걸림. en을 바꾸지 않는 한 그대로.

---

## 10. B에게 넘길 것(참고)

- **en이 바뀌어 v46 필드를 새로 쓸 곳:** 17.4(S1) · 14.0·14.4(S2) · 6.0·6.4·15.0(S3) · 12.4(S4) · 5.4(S5). KP를 바꾸기로 하면 17.1·6.2·13.2·12.2·17.3·15.2·19.3(K1~K7). 노출 처치 문장(17.1·17.4)의 오답은 사실문이 정답처럼 읽히지 않게(B 메모의 '세척할 물을 찾고' 꼴처럼).
- **ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳:** 15.3·15.4(KO1) · 16.2(KO2) · 17.3(KO3, K5 유지 때) · 4.3(KO4) · 11.3(KO5) · 20.2·20.4(KO6).
- **chunks만 바뀌는 곳:** 2.0·8.0·18.0·18.4(S6), KP 9-3을 받으면 그 문장들. `blank`가 바뀐 조각을 가리키면 함께 맞춘다.
- **예문·exKo:** w-break(6.0 → 18.3), w-feel·w-nick(6.0), w-get(6.4), w-retractor(15.0), w-too·w-small·w-wrap·w-fully(14.0), w-bleed(17.1 — K1·S1이면 삭제), w-reglove(6.2 → 6.3, K2), w-may·w-sit(12.2, K4), w-page·w-occupational·w-health(17.3), w-wound(15.2), w-blade(19.3), w-document·w-breach(15.3), w-source·w-lab·w-form(16.2), w-nothing·w-past·w-wrist(4.3), w-recover·w-where(11.3).
- **tagline = X.0 문장:** S2·S3으로 6.0·14.0·15.0이 바뀌면 정본 tagline도 같은 문자열로 — 단 9-1 (나)의 seed 고침(6·15)을 받으면 그쪽 tagline이 우선이고 X.0은 학습자의 말로 남는다.
- **order:** 6 줄 2(K2) · 12 줄 4와 why(S4) · 13 줄 3(K3) · 15 줄 1(S3)·줄 2·3과 why(K6)·줄 4 ko(KO1) · 16 '공여'(KO2) · 17 줄 1(S1)·줄 3과 why(K5/KO3) · 19 줄 3과 why(K7).
- **확인 못 한 것:** swap 2의 두 번째 장갑 집는 법(N3, F20) — B가 원문을 볼 수 있으면 판정, 못 보면 그대로.

---

## 11. 종합

손씻기 순서·손을 팔꿈치보다 높게·장신구와 손톱·이중 장갑과 천공 지시 장갑·장갑 손상과 노출을 미루지 않고 바로 알리기는 맞게 가르치고, 뉘앙스 위치 분포와 context 모양도 고르다. 뉘앙스는 노출 처치(비누와 물·바로 보고)와 장갑 교체(물러나서 다시 끼기)를 맞게 가르친다. 그런데 **같은 상황의 문장이 그와 어긋난다 — 자상을 짜내는 17.1·17.4, 수술 중 폐쇄식 재착용 6.2·13.2, 장갑 한 짝에 break scrub 6.0·6.4·15.0, 가운 등을 멸균이라 하는 14.0·14.4, 노출원 검사를 꺼내는 17.3, 덮으면 스크럽해도 되는 듯한 12.2·12.4.** 또 **21상황 중 15상황의 seed(persona·tagline·brief·goals)가 keyPhrase의 화자와 맞지 않아** 대화 연습에서 상대가 학습자의 대사를 읽게 된다. 단어 쪽은 품사가 다른 오답 98단어와 정답이 둘이 되는 decoyChips(restart·recover)·오답(anything)이 크다. ★와 [사실]·[범위] 항목, 9-1 seed 결정, K1~K3을 처리한 뒤 다시 검사를 통과하면 내보내도 된다.

**개수:** 고칠 것 **46건** = 단어 19(W1~W19) · 뉘앙스 9(N1~N9) · context 6(C1~C6) · 문장 6(S1~S6 — S2는 2문장, S3은 3문장, S6은 chunks 4문장) · KP ko 6(KO1~KO6). 그중 **★ 8건**(W1~W4 · N1 · S1 · S2 · S4). **안전·범위·사실 6건:** [사실] S1·S2·S3·N6·N7 5 · [범위] S4 1. (약)·(권장) 17건(W5~W7·W12·W15~W17·W19·N2·N3·N5~N9·C6·KO6).
**사용자 결정:** seed 화자 15상황((가) 1·2·3·5·12 — seed 고치기 권고, (나) 0·4·6·7·11·15·16·17·19·20 — tagline(·persona) 고치기 권고) + (약) 9 goals. keyPhrase 8건 — 바꾸기 7(강하게 K1 · 중 K2·K3 · 약하게 K4·K5·K6·K7) · 유지 1(K8, ko만). 유지 검토 12문장(9.2·7.2·3.1·8.3·4.3·11.3·15.3·18.3·13.1·14.1·10.1·11.2). KP chunks 보고 14건(피할 수 없음 1 포함).
