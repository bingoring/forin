# or-latex-allergy — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-latex-allergy.yaml`(A·B 합본). 단어 182, 상황 21(문장 126, keyPhrase 63), 뉘앙스 63(slider 19 · context 21 · swap 21 · pair 2 · reel 0).
검사기는 이미 통과(상황 21/21, keyPhrase 63/63, 변경 목록 59건). 아래는 기계가 못 보는 것만 적었다. 대상 파일·정본·`in-or-latex-allergy.json`은 수정하지 않았다. 확인용 스크립트는 `_reviewA_or-latex-allergy_*.py`(덤프·기계 확인·대안 검증)로만 만들었다.

표시: **[안전]** = 학습자가 그대로 따라 하면 실무에서 문제가 되는 것. **[범위]** = 간호사 업무 범위 밖(아나필락시스 진단·약 결정·산소 조절은 마취과 몫, 간호사는 카드 읽기·요청·오더에 따른 보고). **[사실]** = 미국 현행 규정·지침과 다름.
**★** = 꼭 바꿀 것. **(약)** = 바꾸면 좋지만 두어도 학습이 틀어지지 않는 것. 문장 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓰고**, 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`, order 줄도 맞춘다(항목마다 적음). 문장 `ko`만 고치면 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓴다. 문장 X.0이 정본 `tagline`과 같은 문자열이면 X.0을 바꿀 때 정본 tagline도 함께 바꾼다(DECISIONS 2026-12-03: 화자 어긋남은 X.0을 두고 seed를 고침).

## 0. 판정 기준과 원문 대조(조회일 2026-12-04)

확인 수준: **원문 확인** = 규정·지침 원문(웹·PDF)을 직접 읽음. **2차 자료** = 학술지 리뷰·환자 단체 요약·검색 요약으로만 확인. **확인 못 함** = 찾았으나 본문을 못 읽음 — **오류로 단정하지 않고** 유지 쪽으로 판정한다.

| # | 사실 | 판정에 쓴 내용 | 출처(URL) | 확인 수준 |
|---|---|---|---|---|
| F1 | 파우더 장갑 금지(미국) | FDA가 **파우더 수술 장갑·파우더 진찰 장갑·수술 장갑용 흡수성 파우더**를 금지(81 FR 91722, 2016-12-19 공포, 2017-01-18 시행). 시중 제품은 회수·폐기 대상. 규칙 본문: 파우더가 묻은 천연고무 라텍스 장갑은 라텍스 알레르겐을 공기 중에 퍼뜨린다. → **미국 수술실에서 "옆방에서 방금 파우더 라텍스 장갑을 썼다"는 전제는 성립하지 않는다**. 파우더 없는 라텍스 장갑은 금지 대상이 아님 | Federal Register 2016-30382 https://www.govinfo.gov/content/pkg/FR-2016-12-19/html/2016-30382.htm | 원문 확인 |
| F2 | "latex-free" 라벨 | FDA 지침(2014-12): 라벨에는 **"not made with natural rubber latex"** 를 권하고, "latex-free"는 라텍스가 전혀 없음을 보장할 수 없어 "false sense of security"를 줄 수 있으므로 쓰지 말라고 함 | FDA Guidance https://www.fda.gov/regulatory-information/search-fda-guidance-documents/recommendations-labeling-medical-products-inform-users-product-or-product-container-not-made-natural | 원문 확인(지침 페이지) |
| F3 | 라텍스 경고 라벨 의무 | 천연고무 라텍스가 사람에게 닿는 기기·포장에는 경고 문구 의무(21 CFR 801.437). "latex-free" 표시에 관한 조항은 없음 | https://www.law.cornell.edu/cfr/text/21/801.437 | 원문 확인 |
| F4 | AANA 라텍스 프로토콜 | 라텍스 알레르기 환자는 **첫 케이스로 배정**(밤사이 라텍스 먼지가 빠지므로), 다회용 약병은 "remove stoppers"라고 적음, 반응 처치는 100% 산소·수액·에피네프린(누가 하는지 정하지 않음), 척수이분증은 최대 73%. **1998 승인·2001 저작권의 오래된 문서** | AANA Latex Protocol(재게시본) https://latexallergyresources.org/articles/aana-latex-protocol | 원문 확인(오래된 문서) |
| F5 | 약병 마개 제거 | 현행 리뷰: **"the removal of the vial stoppers is not recommended"**, 마개를 한 번만 찌르는(single-stick) 방법을 권함. 같은 흐름의 문헌(Heitz & Bader 2010 "stopper poppers")도 마개 제거를 근거 없는 관행으로 봄 | Preheim 외, Hosp Pharm 2022;57(4):413 https://pmc.ncbi.nlm.nih.gov/articles/PMC9310311 · Heitz JW, Bader SO. J Clin Anesth 2010;22:477 | 2차 자료(Preheim 본문은 원문 확인, Heitz는 검색 요약만) |
| F6 | 현행 미국 사례 분석(AHRQ PSNet 2022) | 첫 케이스 배정은 **예전 방식**으로 서술. 파우더 제품 제한으로 반응이 크게 줄었음. 환자에 닿는 의료 제품은 라텍스 함유를 표시해야 함. **"latex-safe"가 "latex-free"보다 맞는 말**. 성분이 분명하지 않은 물품은 쓰지 않는 것이 신중함. 척수이분증 약 70%. 라텍스 배액관 삽입 **5분 안에** 반응 | https://psnet.ahrq.gov/web-mm/perioperative-anaphylaxis-after-insertion-latex-drain-patient-known-latex-allergy (+ 같은 사례 슬라이드 PDF) | 원문 확인 |
| F7 | 수술 중 아나필락시스 팀 역할(ANZCA/ANZAAG 2022) | 팀장은 **선임 마취과 의사**. **카드 리더는 간호사도 맡을 수 있고**, 필요한 행동을 소리 내어 읽고 팀장과 확인. 에피네프린 투여자는 보통 마취과 쪽(경험 많은 간호사일 수도). 수액 관리는 따로 맡김. 의심 물질은 투여 중단·제거(라텍스 포함). **아나필락시스 기관지 경련의 1차 치료는 에피네프린이고 기관지 확장제는 1차가 아님**(살부타몰은 에피네프린에 반응하지 않을 때) | https://www.anzca.edu.au/resources/professional-documents/endorsed-guidelines/anaphylaxis-guideline-bp-2022.pdf | 원문 확인(호주·뉴질랜드 지침 — 미국 지침은 같은 수준으로 공개된 것을 못 찾음, 에피네프린 1차는 국제 공통) |
| F8 | 식품 교차반응 | 바나나·아보카도·키위·밤이 대표, 라텍스 알레르기 환자의 30~50% | Allergy & Asthma Network(1999 연구 인용) | 2차 자료 |
| F9 | 척수이분증 고위험 | F4(최대 73%)·F6(약 70%) | F4·F6 | 원문 확인 |
| F10 | 자료 자체의 오류(참고) | F5의 Preheim 외 Hospital Pharmacy 사설은 "FDA가 라텍스 장갑을 금지"라고 썼으나 F1 원문은 **파우더** 장갑 금지. PSNet 슬라이드도 금지 주체를 NIOSH로 적음 — **이 두 서술만** 판정에 쓰지 않음. 같은 사설의 약병 마개 권고(F5)는 AANA 권고를 옮긴 것이라 쓰되, 사설이라 확인 수준은 2차 자료로 둠 | — | — |

열지 못한 자료: APSF 라텍스 기사(403), NCBI StatPearls(캡차), Springer(리디렉트). 이 자료에만 기대는 판정은 하지 않았다.

**문장 판정 기준(묶음 4~10과 같음 + 이 주제 기준):**
- 미국 현행 전제(F1): **파우더 장갑이 지금 쓰인다는 장면은 고친다**. "파우더 장갑을 쓰지 말자"는 말(12.2)은 참이라 둔다.
- 첫 케이스 배정(F4·F6): 예전 근거지만 지금도 많은 기관이 따르고 거짓이 아니라 **유지**. 다만 "아침이 가장 안전"처럼 근거보다 센 단정은 누그러뜨린다.
- 약병 마개(F5): "마개를 벗긴다"를 정답으로 가르치지 않는다. 라텍스 없는 약병을 쓰거나, 모르면 약제부에 묻는 것을 정답으로 둔다.
- "latex-free"(F2·F6): 앱 전체에서 이미 쓰는 말이고 실무 대화에서도 흔하므로 **단어로는 유지**. 다만 "완전히 안전하다"는 단정과 엮이면 고친다.
- 반응 처치(F7): 진단·약 선택·산소 조절은 마취과 몫. 간호사의 말은 **카드 읽기·요청·오더에 따른 수행 보고**로 둔다. 상대가 바로 앞에서 요청한 것을 했다는 수동 보고는 유지(Succinylcholine 「drawn up and ready」 전례). 에피네프린을 기관지 확장제 뒤로 미루는 장면은 고친다.
- 대화 상대를 3인칭으로 부르지 않는다. 지킬 수 없는 약속·단정적 안심은 바꾼다.

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 2 | 소리·철자는 닮게 골랐지만 **품사가 다른 오답이 57단어**(182단어의 약 3할, §7 표). **정답으로도 맞는 오답** 1개(everyone ↔ `anyone` — 1.3 예문에 그대로 맞음)와 (약) 3개(clean `clear`, whiteboard `chalkboard`, recurrence `occurrence`). 불쾌한 오답 1개(check `chick` — 여성 비하 속어, 묶음 10 W9와 같은 오답) |
| 2 distractorsKo·다른 뜻 | 3 | 길이 위반 0. **정답의 뜻을 쓴 오답 1개**(anywhere `아무 데도` — 예문이 부정문이라 그 자리의 뜻이 바로 '아무 데도'). **두 오답이 같은 뜻이라 정답이 드러나는 것 5개**(contain `제거하다·빼다`, open `닫다·잠그다`, bolus `점적·서서히 투여`, free `~이 든·~이 많은`, confirm `취소하다·번복하다`), (약) wipe `문지르다` |
| 3 cue | 4 | 정답 노출 없음. 예문과 어긋난 cue 2개(spike "수액백 입구에" ↔ 예문 10.0은 약병 마개, ventilate "방 안 공기" ↔ 19.3은 환자 환기). ko를 되풀이하는 cue 3개(anything·anyone·dust, 약) |
| 4 chips·decoyChips | 4 | 다른 경로로 정답을 만드는 조합 0(스크립트로 전부 확인). 불쾌한 조각 0(`pot`은 묶음 10처럼 일상어라 유지). **이형 철자 1개** — gauge의 decoy `gage`는 사전에 오른 gauge의 다른 철자라 고르면 정답이 둘 |
| 5 뉘앙스 사실 | 4 | 뉘앙스는 대체로 역할 경계를 맞게 가르친다(15 slider "노출원 제거와 도움 요청", 18 swap "용량은 마취과가 정한다", 19 slider "쓸지 말지는 마취과가 정한다"). 다만 **swap 19 정답 `Epinephrine is standing by if she worsens.`가 아나필락시스 기관지 경련에서 에피네프린을 '악화되면'으로 미루는 꼴**(F7 — 에피네프린이 1차). context 18 기록 `dose confirmed before drawing up`이 slider 18 순서(뽑아 올림 → 용량을 기다림)와 어긋남(약). swap 6 note `열린 질문`은 예/아니오 질문(약) |
| 6 뉘앙스 설계 | 4 | 위치 분포 좋음(slider 0:6·1:7·2:6, swap 7·7·7, context 7·7·7), context 21개 모두 word가 세 장면에 있고 어색한 장면은 모두 듣는 사람에게 안 맞는 꼴. pair 2개는 정답 하나(다만 pair 10 decoy `the sign`은 `draw up the sign`(표지를 만들다)으로 읽힐 여지, 약). slider 4·17·20 cue가 축의 끝('누구에게든'·'가장 넓게')을 말해 답이 드러남(약) |
| 7 결정 11 | 4 | 변경 59건(word-remove 16 · word 9 · sentence 34)은 모두 타당(§5-3). 놓친 것: w-powder ko `가루의`(형용사 ko에 명사 헤드워드), KP·비KP ko `그녀`(16.0·18.5·20.1, order 16·20)·`가루`(12.2·12.3), w-hive 헤드워드(hives가 의학 용어), w-label 예문이 동사(labeled), 16.3 `first`는 부사(먼저), 구동사 헤드워드(set·bottom·stand·speak·draw, 권장) |

**keyPhrase 화자·seed(이 주제의 가장 큰 문제):** 21상황 중 **13상황에서 seed(persona·tagline·brief·goals)와 학습자의 말이 맞지 않는다.** (가) 1상황(14 — keyPhrase가 마취과 의사에게 "지켜보고 바로 알려 달라"고 함), (나) 6상황(7·9·10·11·12·17 — tagline이 학습자의 지시·보고이고 persona 성격도 학습자를 묘사), (다) 6상황(0·1·4·15·16·20 — 상대가 학습자의 첫 말을 먼저 함). 그리고 **마취과 의사가 할 말이 학습자 문장으로 들어간 비KP 5문장**(15.4·18.3·18.4·19.3·19.5)과 KP 2문장(19.1 산소, 16.1 약 보류). §9-1·§9-2.

---

## 2. 사실 오류·심각한 문제

1. **[사실]★ 약병 고무마개를 벗기는 방법을 정답으로 가르침** — KP 10.1 `Let's use a latex-free vial or remove the stopper.`, 비KP 10.5 `I'll remove the stopper before I spike the bag.`, w-remove 예문(10.1)·w-bag 예문(10.5). 현행 리뷰는 **마개 제거를 권하지 않는다**(F5, 2차 자료). AANA 1998 프로토콜(F4)에 "remove stoppers"가 있으나 오래된 문서다. 10.5는 약병 마개와 수액백 spike를 한 문장에 섞어 장면도 틀렸다. → K1(§9-2)·S7.
2. **[사실]★ 미국에서 금지된 파우더 장갑을 지금 쓰는 장면** — 정본 tagline 12 `Powdered latex gloves were just used next door — …`, 비KP 12.3(= order 12 줄 1) 같은 문장, order 12 why `방금 가루 장갑을 썼다는`. FDA가 2017-01-18부터 파우더 수술·진찰 장갑을 금지했다(F1 원문 확인). KP 12.2 `No powdered latex gloves anywhere near this case.`는 참이라 유지. → seed 12(§9-1)·S8.
3. **[범위]★ 마취과 의사의 말이 학습자 문장으로 들어 있음** — 15.4 `…so get me epinephrine now.`, 18.3 `…I need epinephrine now.`, 18.4 `Open the fluid bolus wide…`(오더), 19.3 `…I can barely ventilate her.`(백을 짜는 사람), 19.5 `Get me a bronchodilator and increase her oxygen now.`(오더). 모두 tagline을 쪼갠 문장이고 학습자(간호사)가 마취과 의사에게 처치를 지시하는 꼴이 된다(F7 — 팀장은 마취과). → S1~S5, (약) 19.4 S6.
4. **[범위] KP에서 간호사가 마취과 몫을 함** — 19.1 `Increasing oxygen to one hundred percent.`(마취기 산소는 마취과가 조절), 16.1 `Hold any new medications while we investigate.`(약 투여·보류는 마취과 결정 — 지시가 아니라 물어야 함). → K2·K4.
5. **[사실](중) 아나필락시스 기관지 경련에서 에피네프린을 뒤로 미룸** — KP 19.2 `Epinephrine is standing by if she worsens.`, swap 19 정답, order 19 줄 4·why `악화에 대비해`. 아나필락시스 기관지 경련의 1차 치료는 에피네프린이고 기관지 확장제는 1차가 아니다(F7 원문 확인). tagline의 기관지 확장제 요청은 마취과 의사의 판단이라 두고, 간호사의 말을 "에피네프린도 준비됐다 — 지금 쓸지 묻기"로 바꾼다(카드 읽는 사람의 역할, F7). → K3·N1.
6. **seed 화자 불일치 13상황** — (가) 14, (나) 7·9·10·11·12·17, (다) 0·1·4·15·16·20. → §9-1.
7. **정답이 둘이 되는 것** — w-everyone 오답 `anyone`(1.3 예문 `Anyone entering needs to know…`가 그대로 맞음, W1), w-anywhere 오답 ko `아무 데도`(예문이 부정문, W3), w-gauge decoy `gage`(이형 철자, W4), (약) pair 10 decoy `the sign`(N3).
8. **불쾌한 오답** — w-check `chick`(W2).
9. **틀린 ko·번역투** — w-powder `가루의`·12.2·12.3 `가루 라텍스 장갑`(파우더가 묻은 장갑이지 가루로 된 장갑이 아님, W5·KO3·S8), `그녀`(16.0·20.1 KP, 18.5 비KP, order 16·20, KO1·KO2·S14), 9.0 `모두를 위한`(KO4).

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

영어 대안은 `_reviewA_or-latex-allergy_words.py`로 길이 규칙(1.25배·3자)·정답과 같지 않음·decoyChips 다른 경로 없음을, 한국어 대안은 길이 규칙과 다른 단어의 ko와 겹치지 않음을 확인했다. 뜻이 통하는지(정답으로도 맞지 않는지)는 스크립트가 못 보므로 예문에 넣어 눈으로 봤다 — 전치사·조동사 자리(near·must 등)는 B가 한 번 더 문장에 대 본다.

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| W1 | w-everyone distractorsEn `['everything','anyone']` | `Anyone entering needs to know it's a latex case.`(예문 1.3)가 맞는 영어이고 뜻도 같음 — 정답으로도 맞는 오답 | `['everything','no one']` |
| W2 ★ | w-check distractorsEn `['chick','cheek']` | `chick`은 여성 비하 속어로도 쓰임(묶음 10 W9와 같은 오답), 둘 다 명사(check는 동사) | `['chuck','cheer']` |
| W3 | w-anywhere distractorsKo `['아무 데도','여기만']` | 예문 `No powdered latex gloves anywhere near this case.`는 부정문이라 이 자리의 anywhere가 바로 '아무 데도'(exKo도 `어디에도`) — 뜻 고르기에서 정답이 둘 | `['여기만','위에만']` |
| W4 | w-gauge decoyChips `['gage']` | `gage`는 사전에 오른 gauge의 다른 철자 — 고르면 정답이 둘 | `['cage']`(다른 경로 없음 확인) |
| W5 | w-powder ko `가루의`, cue, distractorsKo | 헤드워드 `powder`는 명사인데 ko는 형용사. `가루의 라텍스 장갑`은 '가루로 된 장갑'으로 읽힘 | ko `파우더`, cue `장갑을 끼기 쉽도록 안쪽에 바르던 고운 가루`, dKo `['코팅','물기']`(길이 확인). exKo는 KO3와 같이 `파우더 묻은` |
| W6 (약) | w-hive 헤드워드 `hive` | 단수 hive는 '벌집'이고 두드러기는 의학 용어로 `hives`(문장 0.3·0.5·14.0도 전부 hives) | en `hives`, ipa `/haɪvz/`, chips `[['hives']]`, decoyChips `['dives']`. 문장 V2 확인함 |
| W7 (약) | w-label example 2.4 `…it's labeled latex-free.` | 헤드워드 ko `라벨`(명사)인데 예문은 동사 `labeled` | example → 3.4 `Let's swap out anything with a latex label.` · exKo `라텍스 라벨이 붙은 건 전부 교체합시다.` |
| W8 (약) | w-spike cue `수액백 입구에 날카로운 연결구를 찔러 넣는 것` | 예문 10.0 `don't spike it`은 약병 마개 | cue `날카로운 연결구를 약병 마개나 수액백 입구에 찔러 넣는 것` |
| W9 (약) | w-ventilate cue `방 안 공기를 바깥 공기와 바꿔 주는 것` | 19.3(S4 뒤에도)은 환자의 폐를 환기시키는 뜻 | cue `공기를 바꿔 넣는 것 — 방 공기를 갈거나 환자의 폐에 공기를 보낼 때` |
| W10 (약) | w-strip ko `벗다` | 예문 `strip them off`는 남의 손에서 '벗겨 내다'(exKo도 `벗겨 내세요`), `벗다`는 자기 옷을 벗는 말 | ko `벗겨 내다` |
| W11 (약) | 두 오답이 같은 뜻인 distractorsKo 5개 + 1 | 두 오답을 함께 지우면 정답이 드러남. wipe의 `문지르다`는 닦을 때의 동작이라 정답처럼 읽힘 | contain `['제거하다','빼다']` → `['빼다','녹이다']`(`제거하다`는 w-remove ko) · open `['닫다','잠그다']` → `['닫다','비우다']` · bolus `['점적','서서히 투여']` → `['점적','경구 투여']` · free `['~이 든','~이 많은']` → `['~이 든','~에 강한']` · confirm `['취소하다','번복하다']` → `['취소하다','미루다']` · wipe `['문지르다','적시다']` → `['적시다','칠하다']` |
| W12 (약) | cue가 ko를 되풀이 | anything `무엇이든 하나라도 해당될 때`(ko 무엇이든), anyone `누구든 상관없이 한 사람이라도…`(ko 누구든), dust `…가루 같은 먼지`(ko 먼지) | anything `종류를 가리지 않고 하나라도 보이면 알려 달라고 할 때` · anyone `어떤 사람이 들어오든 가리지 않을 때` · dust `공기 중에 떠다니다 바닥에 내려앉는 고운 가루` |
| W13 (권장) | 구동사 헤드워드 5개 | ko가 이미 구동사 뜻(set `따로 두다`·bottom `바닥을 치다`·stand `대기하다`·speak `말을 꺼내다`·draw `뽑다`)인데 en은 동사 하나. 같은 주제의 `rule out`은 구로 올렸음 | en을 `set aside`·`bottom out`·`stand by`·`speak up`·`draw up`으로(문장 V2 전부 통과 확인). set aside로 올리면 w-aside(3.2에만 씀)는 word-remove, swap 3 words에서 `w-aside` 빼기. 변경 목록에 word `en`(+ipa·chips) 기록 |
| W14 (약) | 16.3 `…rule out latex first.`의 words `w-first` | 이 first는 부사(먼저)라 헤드워드 ko `첫 번째`와 어긋남(결정 11 태그 정리와 같은 꼴) | 16.3 words에서 `w-first` 빼기(상황 16 뉘앙스 words에 없음, 모의 반영 통과) |
| W15 (약) | 12.4 `Let's air the room out…`의 words `w-air` | 동사(환기하다)인데 헤드워드 ko는 명사(공기). 저작자 A는 태그가 0개가 된다며 남김 — 문장 하나에 태그가 없어도 검사 규칙(V3는 상황 단위)에 걸리지 않고 상황 12는 서로 다른 단어 14개로 남음 | 12.4 words에서 `w-air` 빼기(A의 판단대로 두어도 학습이 틀어지지는 않음) |
| W16 | 품사가 다른 distractorsEn 57단어 | v45 규칙(같은 품사) 위반 | §7 표의 대안으로 |
| W17 (약) | 정답으로도 맞는 오답(약) 3개 | clean `clear` — 5.1 `The room is clearest…`도 뜻이 통함 · whiteboard `chalkboard` — 적어 두는 판이라 `note it on the chalkboard`도 통함 · recurrence `occurrence` — `watch her for any occurrence`도 문법상 맞음 | clean `['clever','clumsy']` · whiteboard `['dashboard','keyboard']` · recurrence `['reference','resonance']` |
| W18 | w-worsen | K3를 받으면 어느 문장에도 남지 않음(모의 반영 고아 1) | K3를 받으면 **word-remove**. 유지하면 distractorsEn `warden`(명사)만 `widen`으로 |
| W19 (약) | w-get 예문 15.4 `…so get me epinephrine now.` | S1로 문장이 바뀜. 19.0 `get the bronchodilator ready`는 '준비하다' 뜻이라 예문으로 부적합 | 예문 → 새 15.4 `Her pressure is still tanking — should I get more epinephrine?` · exKo `혈압이 계속 급격히 떨어져요 — 에피네프린을 더 가져올까요?` |

**예문이 바뀌는 단어(문장 수정에 따라):** w-tank·w-get(15.4, S1) · w-bottom(18.3, S2) · w-bolus(18.4, S3) · w-barely(19.3, S4) · w-bronchospasm(19.4, S6) · w-bag(10.5, S7) · w-remove(10.1 → 15.2 `Removing all latex from the field now.`, K1) · w-dust·w-settle·w-overnight(5.4, S9) · w-expose·w-fast(14.4, S10) · w-true(13.3, S11) · w-examine(8.4, S12) · w-hold·w-investigate(16.1, K4) · w-increase·w-oxygen·w-percent(19.1, K2) · w-stand(19.2, K3). 바뀐 문장을 그대로 example로 두고 exKo를 새 ko로 맞춘다.

---

## 4. 고칠 것 — 뉘앙스

### 4-1. slider·pair·swap

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| N1 [사실] | swap 19 정답 `Epinephrine is standing by if she worsens.` | KP 19.2와 같은 문장 — 아나필락시스 기관지 경련에서 에피네프린을 '악화되면'으로 미룸(F7). 역할 경계(투여 결정은 마취과)는 맞게 가르침 | **K3를 받으면**: answer `Epinephrine is standing by — do you want it now?` · 그 note `준비됐다는 사실과 함께 지금 쓸지 물어, 결정은 마취과 의사에게 남긴다.` · words `['w-epinephrine','w-stand']` · ko `에피네프린 대기시켜 뒀어요 — 지금 쓰시겠어요?` · why `투여할지, 언제 쓸지는 마취과 의사가 정해요. 간호사는 바로 쓸 수 있게 준비해 두고 지금 쓸지 물어요.` 오답 둘(`I'll give epinephrine if she worsens.`·`…somewhere in the room…`)과 before는 그대로. K3를 유지하면 그대로 둔다 |
| N2 (약) | slider 18 cue `에피네프린을 카트에서 막 꺼냈을 뿐, 아직 뽑아 올리지는 않았어요.` ↔ 정답 `Epinephrine is on the cart.`, context 18 [1] `Epinephrine prepared; dose confirmed before drawing up.` | 꺼냈다면 '카트에 있다'가 아님. 그리고 slider 18 축(카트 → 뽑아 올림 → 준비 끝, 용량을 물음)은 희석한 주사기를 먼저 준비해 두고 줄 양을 묻는 흐름인데, context 기록은 '뽑기 전에 용량 확인'이라 둘이 어긋남 | cue `에피네프린이 카트에 있는 것만 확인했고, 아직 꺼내 뽑아 올리지는 않았어요.` · context 18 [1] en `Epinephrine prepared; dose confirmed with anesthesia.`(why는 그대로) |
| N3 (약) | pair 10 decoys `['the sign']` | `draw up the sign`(표지를 만들다)이 장면 밖에서는 성립해 정답 짝이 둘로 읽힐 여지 | `['the tourniquet']`(`draw up the tourniquet`·`spike the tourniquet` 모두 불성립) |
| N4 (약) | slider 4·17·20 cue | cue가 축의 끝을 말해 답이 드러남(4 `들어오려는 누구에게든 닿아야`, 17 `가장 넓게 지시하는`, 20 `가장 넓은 규칙`) | 4 `동료가 "표지는 왜 문에 붙여요?" 하고 물어요. 표지의 목적을 말하려면?` · 17 `필드에 라텍스 장갑이 남아 있었고, 누가 무엇을 만졌는지 알 수 없어요. 다시 장갑을 끼라고 할 때는?` · 20 `한 번 반응이 있었고 케이스가 아직 한참 남았어요. 앞으로의 물품 규칙을 팀에 말할 때는?` |
| N5 (약) | slider 9 cue `…라텍스 프리 케이스라는 사실만 짧게 전하면 되는 때예요.` | 상황 9 tagline·9.4는 `strict` 케이스를 강조해 cue의 장면이 상황과 어긋남 | `아침 회의에서 오늘 케이스 가운데 하나가 라텍스 프리라는 것만 먼저 알려 둘 때예요.`(정답 [0] 그대로) |
| N6 (약) | swap 6 정답 note `열린 질문이라…`, why `열린 질문으로 묻고` | `Do kiwi or chestnuts ever bother…?`는 예/아니오 질문 — 요점은 '답을 정해 두지 않는 질문' | note `'아니죠?'처럼 답을 정해 두지 않아 환자가 실제 경험을 편하게 말할 수 있다.` · why `식품력은 답을 정해 두지 않고 있는 그대로 말하도록 묻고, 전문어는 풀어서 써요.` |
| N7 | slider 13 example 13.3 | S11로 en이 바뀌면 | example·exKo를 새 13.3으로 |

pair는 2개(10·12) — 왼쪽 × (오른쪽 전부 + decoys) 6결합씩 전부 읽음(§8). pair 12는 정답 하나.

### 4-2. context — 핸드오프 모양(v46 7번)

21개 모두 `word`가 세 장면 `en`에 있다(21/21, 스크립트). 어색한 장면이 무례·협박인 곳은 0이고 모두 같은 말을 듣는 사람·자리에 안 맞게 쓴 꼴이다: **환자·보호자에게 전문어 5**(0·5·6·8·13), **동료에게 정책 문장·논문체·설명 늘어놓기 10**(1·2·3·4·7·10·11·12·14·19), **위기에 동료·팀에게 달래는 말투·돌려 말하기 6**(9·15·16·17·18·20). 어색한 장면의 듣는 사람은 모두 OK 장면 하나와 같은 사람이고 말투만 다르다 — or-sterile-field 검토 기준(같은 동료에게 뜻은 같고 문체만 어색하면 둠)에 따라 **둔다**. 듣는 사람 자체가 바뀌는 장면은 없으나, 장면마다 "이 사람에게 이렇게 말하면 안 된다"가 why에 분명해서 핸드오프 모양에 맞다.

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| C1 (약) | context 18 [1] | N2와 같음 | N2 |
| C2 (참고·유지) | context 9·15·16·17·20 어색한 장면 | 같은 꼴(`nice and easy, okay?`·`gentle little reminder`)이 다섯 번 되풀이 — 틀린 것은 아니라 유지 | — |
| C3 (참고) | context 14 세 장면의 who `간호사 → 마취과 의사` | §9-1 (가) 14로 상대가 신규 간호사로 바뀌어도 context 장면은 따로 선 장면이라 그대로 맞음 | — |

### 4-3. swap `ko`

21개 모두 바꾼 정답 문장의 뜻과 맞다. N1을 받으면 swap 19 ko만 새로 쓴다(위 표).

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장

모든 대안 chunks는 `_reviewA_or-latex-allergy_alt.py`로 V5·V8·V9와 words의 V2를 확인했다. en·ko를 바꾸는 문장은 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)를 **B가 새로 쓴다.**

| # | 문장 | 문제 | 고칠 것(en · chunks · words · ko) |
|---|---|---|---|
| S1 ★ [범위] | 15.4 `Her pressure is tanking, so get me epinephrine now.` | 마취과 의사의 말(tagline 조각) — 간호사가 마취과 의사에게 에피네프린을 가져오라고 함 | `Her pressure is still tanking — should I get more epinephrine?` · `["Her pressure", "is still tanking", "— should I get", "more epinephrine", "?"]` · `[w-pressure, w-tank, w-still, w-get, w-epinephrine]` · `혈압이 계속 급격히 떨어져요 — 에피네프린을 더 가져올까요?` |
| S2 ★ [범위] | 18.3 `Her pressure's bottoming out — I need epinephrine now.` | 마취과 의사의 말(tagline 조각) | `Her pressure's bottoming out — I'm calling for help now.` · `["Her pressure's bottoming out", "— I'm calling", "for help", "now", "."]` · `[w-pressure, w-bottom, w-call, w-help]` · `혈압이 바닥을 치고 있어요 — 지금 도움을 부르고 있어요.`(order 18 줄 1과 같은 내용) |
| S3 ★ [범위] | 18.4 `Open the fluid bolus wide through the large-bore line.` | 마취과 의사의 오더 | `The fluid bolus is running wide through the large-bore line.` · `["The fluid bolus", "is running wide", "through", "the large-bore line", "."]` · `[w-fluid, w-bolus, w-wide, w-largebore, w-line]` · `대구경 라인으로 수액 볼루스가 활짝 들어가고 있어요.` |
| S4 ★ [범위] | 19.3 `She's tight and I can barely ventilate her.` | 백을 짜는 사람(마취과 의사)의 말 | `You can barely ventilate her — I'm calling for help.` · `["You can barely", "ventilate her", "— I'm calling", "for help", "."]` · `[w-barely, w-ventilate, w-call, w-help]` · `환기가 겨우 되고 있네요 — 도움을 부를게요.`(w-tight는 8.3에 남고 상황 19 뉘앙스 words에 없음) |
| S5 ★ [범위] | 19.5 `Get me a bronchodilator and increase her oxygen now.` | 마취과 의사의 오더 | `Here's the bronchodilator, and help is on the way.` · `["Here's", "the bronchodilator,", "and help", "is on the way", "."]` · `[w-bronchodilator, w-help]` · `기관지 확장제 여기 있어요, 도움도 오고 있어요.`(산소는 K2가 다루므로 겹치지 않게 뺌. w-increase·w-oxygen은 19.1에 남음) |
| S6 (약) | 19.4 `This looks like bronchospasm from the latex.`(= order 19 줄 1) | 마취과 의사가 tagline에서 이미 말한 진단을 학습자가 되풀이 | `Bronchospasm from the latex — I'll pull every latex item.` · `["Bronchospasm", "from the latex", "— I'll pull", "every latex item", "."]` · `[w-bronchospasm, w-latex, w-pull, w-item]` · `라텍스로 인한 기관지 경련이네요 — 라텍스 물품은 전부 치울게요.` |
| S7 ★ [사실] | 10.5 `I'll remove the stopper before I spike the bag.` | 마개 제거를 정답으로 가르침(F5), 약병 마개와 수액백 spike를 섞음 | `This vial is latex-free, so I'll add it to the bag.` · `["This vial", "is latex-free,", "so I'll add it", "to the bag", "."]` · `[w-vial, w-latex, w-free, w-bag]` · `이 약병은 라텍스 프리라서 수액백에 섞을게요.`(pair 10의 w-spike는 10.0에, w-bag는 새 10.5에 남음) |
| S8 ★ [사실] | 12.3 `Powdered latex gloves were just used next door.`(= order 12 줄 1) | 미국에서 파우더 장갑은 금지(F1). '옆방'의 분진이 넘어온다는 전제도 약함 | `Latex gloves were used in this room for the last case.` · `["Latex gloves", "were used", "in this room", "for the last case", "."]` · `[w-latex, w-glove, w-use, w-last, w-case]` · `지난 케이스 때 이 방에서 라텍스 장갑을 썼어요.` |
| S9 (약) | 5.4 `Latex dust settles overnight, so morning is safest for you.` | '가장 안전하다'는 근거(F4 — 밤사이 분진이 빠짐)보다 센 단정, 환자에게 결과를 보장하는 꼴 | `Latex dust settles overnight, so there's less in the air in the morning.` · `["Latex dust settles overnight,", "so there's less", "in the air", "in the morning", "."]` · `[w-latex, w-dust, w-settle, w-overnight, w-air]` · `라텍스 먼지는 밤새 가라앉아서 아침에는 공기 중에 적어요.`(w-safe는 5.2에 남음) |
| S10 (약) | 14.4 `If she was exposed, the first signs show up fast.` | 반응 시점을 단정. tagline은 `can show up fast`이고, 빠른 사례(F6 — 5분)는 있으나 늘 그렇지는 않음 | `If she was exposed, the first signs can show up fast.` · `["If she was exposed,", "the first signs", "can show up", "fast", "."]` · words 그대로 · `노출됐다면 첫 징후가 빠르게 나타날 수 있어요.` |
| S11 (약) | 13.3 `Yes, that's true, and spina bifida is a high risk.` | `spina bifida is a high risk`는 '척수이분증이 고위험이다'로 어색(고위험인 것은 아이) | `Yes, that's true — spina bifida puts her at high risk.` · `["Yes, that's true —", "spina bifida", "puts her", "at high risk", "."]` · `[w-true, w-spinabifida, w-high, w-risk]` · `네, 맞아요 — 척수이분증이 있으면 고위험이에요.`(slider 13 example도, N7) |
| S12 (약) | 8.4 `Was your throat examined right after the reaction started?` | tagline `…after they examined me`(진찰 때 라텍스에 닿음)를 '반응 뒤 목을 진찰받았나'로 거꾸로 읽음(저작자 A 지적). 8.1이 이미 응급 치료를 물음 | `Were they wearing latex gloves when they examined you?` · `["Were they wearing", "latex gloves", "when", "they examined you", "?"]` · `[w-latex, w-glove, w-examine]` · `진찰할 때 라텍스 장갑을 끼고 있었나요?`(w-reaction은 8.2에 남음) |
| S13 | chunks가 구 경계를 끊은 비KP 10문장(en 그대로) | 명사구·전치사구를 가름 | 0.3 `["Hives", "after touching latex", "are", "a real allergy sign", "."]` · 5.5 `["Thank you", "for trusting us", "with", "this extra step", "."]` · 6.3 `["Do", "kiwi or chestnuts", "ever bother", "your mouth too", "?"]` · 6.4 `["Reacting", "to these foods", "raises", "your latex allergy risk", "."]` · 9.5 `["Thank you all", "for speaking up", "about", "the latex case", "."]` · 10.4 `["We need", "a latex-free vial", "for this medication", "."]` · 12.4 `["Let's air", "the room out", "before", "the patient comes in", "."]` · 14.3 `["Keep an eye", "on her skin", "and airway", "."]` · 18.5 `["I'll cycle", "her blood pressure", "every single minute", "."]` · 20.5 `["I'll", "watch her", "for the rest", "of this case", "."]` — 모두 V5·V8·V9 통과. `blank`가 바뀐 조각을 가리키면 B가 맞춤 |
| S14 | 18.5 ko `매분 그녀의 혈압을 반복 측정할게요.` | 번역투 `그녀의` | `매분 환자 혈압을 반복 측정할게요.`(distractorsKo 둘을 새 ko에 맞춤) |

**검토하고 둔 비KP:** 15.3 `She's flushed and wheezing — this looks like anaphylaxis.` — §9-1 (다) 15의 새 tagline이 진단을 먼저 말하지 않으면 간호사가 본 것을 알리고 의심을 말하는 꼴이라 맞음. 16.4 `Let's not blame the drugs until we check the latex.`·16.3 — §9-1 (다) 16의 새 tagline(마취과 의사가 약을 먼저 의심)에서는 간호사의 목소리 내기로 맞음. 16.5 `I'm holding the medications…` — K4(마취과 의사에게 보류를 물음) 뒤의 수행 보고로 읽혀 유지. 15.5·18.1 수액은 §9-1 15의 새 tagline이 수액을 요청하므로 오더에 따른 보고. 14.5·18.2·18.5 혈압 감시는 goals `활력징후 감시를 지원한다`에 맞음. 0.3·6.4·13.4 사실 맞음(F8·F9). 5.3 `We schedule latex allergies first thing every morning.` — 예전 근거지만(F6) 많은 기관의 관행이고 거짓이 아니라 유지.

### 5-2. keyPhrase 문장의 ko만 (en·chunks 그대로, changes에 `fields: [ko]`)

| # | 문장 | 지금 ko | 고칠 ko |
|---|---|---|---|
| KO1 | 16.0 `Let's check what latex she may have contacted.` | `그녀가 접촉했을 라텍스가 뭔지 확인합시다.` | `환자가 어떤 라텍스에 닿았을 수 있는지 확인합시다.` (w-contact exKo, order 16 줄 4 ko도 `그것들이 나가면 환자가 어떤 라텍스에 닿았을 수 있는지 확인합시다`) |
| KO2 | 20.1 `Let's document her reaction in the record.` | `그녀의 반응을 기록에 남깁시다.` | `환자의 반응을 기록에 남깁시다.` (w-document exKo, order 20 줄 4 ko `케이스가 끝나면 환자의 반응을 기록에 남깁시다`) |
| KO3 | 12.2 `No powdered latex gloves anywhere near this case.` | `…가루 라텍스 장갑은 안 돼요.` | `이 케이스 근처 어디에도 파우더 묻은 라텍스 장갑은 안 돼요.` (w-powder·w-anywhere·w-near exKo) |
| KO4 (약) | 9.0 `This is a latex-free case for everyone in the room.` | `이건 방 안 모두를 위한 라텍스 프리 케이스예요.` | `이건 방 안 모두가 지켜야 하는 라텍스 프리 케이스예요.` (order 9 줄 2 ko도) |

ko를 고친 문장은 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓴다.

### 5-3. 변경 목록(`changes-or-latex-allergy.yaml`, 59건) 판정

스크립트로 셈: sentence 34(모두 `fields: [words]` — 쉬운 단어 태그 빼기와 뜻이 어긋난 태그 빼기), word-remove 16(공통 쉬운 단어 12 + 목록 밖 4: thank·put·show·hear), word 9(ko 8 + example 1).
- **모두 타당.** 특히 상황 4의 `sign`(표지)을 헤드워드 ko `징후`와 갈라 태그를 뺀 것, 12.5 `particle count`의 count를 뺀 것, 5.1 `the start of the day`의 start(명사)를 뺀 것은 정확하다. ko 8건(help `도움`, care `주의`, check `점검하다`, supply `소모품`, pack `팩`, drug `약`, document `기록으로 남기다`, speak `말을 꺼내다`)은 은행 안 ko 중복과 뜻 어긋남을 바르게 풀었다.
- 놓친 것: W5(powder ko)·W6(hive)·W7(label 예문)·W14(16.3 first)·W15(12.4 air, 약)·KO1~KO4·S14. 구동사 헤드워드(W13)는 권장.

---

## 6. 저작자 메모 판정

**A 메모(문장 의심)**

| 메모 | 판정 |
|---|---|
| 10.0·10.1·10.5 마개 벗기기·수액백 spike를 섞음 | **타당.** 10.1은 K1(바꾸기 강하게), 10.5는 S7. 10.0 `don't spike it`은 유지 — 라텍스 마개를 찌르지 말고 라텍스 프리 약병을 쓰자는 order 10 줄 2와 이어지고, 한 번만 찌르기(F5)보다 보수적인 쪽이라 틀린 말이 아님 |
| 5.0·5.1·5.3·5.4 첫 순서·밤새 가라앉는 분진 | 5.0·5.1·5.3 **유지** — AANA(F4)의 근거(밤사이 분진이 빠짐)와 같고, PSNet(F6)은 예전 방식이라 적었지만 틀렸다고 하지는 않음. 5.4의 `morning is safest for you`만 근거보다 센 단정이라 S9(약) |
| 12.2·12.3·tagline 파우더 장갑 | **타당.** F1(FDA 금지, 원문 확인). 12.3은 S8, tagline은 §9-1 12. 12.2는 참이라 유지하고 ko만 KO3 |
| 19.1 산소 100% | **타당.** K2(바꾸기 중) |
| 15.1·15.5·18.1·16.1·16.5·18.2·18.5 수액·약 보류·모니터 | 수액(15.1·15.5·18.1)은 **유지** — 18은 tagline이 이미 `a fluid bolus wide open`을 요청하고, 15는 §9-1의 새 tagline이 수액을 요청하므로 오더에 따른 보고가 됨. 16.1은 **K4(바꾸기 중)** — 약을 보류하라고 마취과 의사에게 지시하는 꼴. 16.5는 K4 뒤의 수행 보고로 유지. 18.2·18.5 혈압 반복 측정은 goals `활력징후 감시를 지원한다`와 맞아 유지(약) |
| 15.0 drawn up and ready | **유지** — 상대가 tagline에서 먼저 에피네프린을 요청한 장면의 수동 보고(Succinylcholine 전례와 같은 꼴) |
| 0.2 `That definitely counts…` | **유지(약)** — 환자가 "알레르기에 해당하냐"고 물은 데 대한 답이고, 환자가 말한 반응을 알레르기로 기록하고 다루는 것은 간호사의 일이다(면역학적 진단을 내리는 말이 아님). 바꾸면 w-definitely·w-important가 고아가 되어 연쇄가 큼 |
| 15.4·18.3·19.3·19.5·18.4 마취과 의사의 말 | **타당.** S1~S5 |
| 16.0·18.5·20.1 ko `그녀` | **타당.** KO1·S14·KO2(order 16·20 ko도) |
| 8.4 `examined`를 거꾸로 읽음 | **타당.** S12(약) |
| 14.4 `show up fast` 단정 | **타당(약).** S10 |
| 13.0~13.2 어머니 앞에서 딸을 `her` | **유지** — 대화 상대는 어머니이고 딸은 상대가 아님. 3인칭 금지는 대화 상대에 대한 규칙 |
| 13.2·5.5·8.5 안심 문구 | **유지** — 13.2 `every precaution`은 우리가 하는 일을 말할 뿐 결과를 보장하지 않음(약), 5.5는 감사, 8.5 `take extra care and watch you closely`는 지킬 수 있는 행동 |
| 16.3 간호사가 감별 순서를 정함 | **유지** — §9-1 16의 새 tagline(마취과 의사가 약을 먼저 의심)에서는 라텍스 가능성을 말하는 목소리 내기 |
| w-air 12.4 태그 유지 | 두어도 되나 **빼기를 권함(약, W15)** — 문장 하나에 태그가 없어도 검사 규칙에 걸리지 않음 |
| w-sign 상황 4 태그 뺌 | **타당** |
| w-hive·w-powder 헤드워드 그대로 | w-powder는 **ko가 틀려 고침(W5)**, w-hive는 hives로 권함(W6, 약) |
| 뉘앙스 설계(who 통일, 위치 7·7·7·6·7·6, 마취과 몫을 정답에서 뺌) | 확인함 — 위치 고름, slider 정답이 가장 긴 보기 5/19. 다만 swap 19 정답은 N1 |

**B 메모**

| 메모 | 판정 |
|---|---|
| 오답 둘 다 사실문 30문장 | v46 distractorsKo 판정이라 **B 검토 몫**(A는 판정하지 않음) |
| 의심 문장 10·12·5·19.1·15.1·16.1·18.2·15.4·18.3·19.3·19.5·10.5 | A 메모와 같음 — 위 표대로(K1·K2·K4, S1~S5·S7·S8·S9, 나머지 유지) |

---

## 7. 표 — distractorsEn 품사가 다른 것, 정답으로도 맞는 오답, 정답의 다른 뜻을 쓴 오답

**정답으로도 맞는 오답·정답이 둘이 되는 것**

| 어디 | 오답 | 왜 맞는가 | 고칠 것 |
|---|---|---|---|
| w-everyone | `anyone` | 예문 1.3 `Anyone entering needs to know it's a latex case.`가 맞고 뜻도 같음 | W1 |
| w-anywhere (distractorsKo) | `아무 데도` | 예문이 부정문이라 그 자리의 뜻 | W3 |
| w-gauge (decoyChips) | `gage` | gauge의 다른 철자 | W4 |
| w-clean (약) | `clear` | 5.1 `The room is clearest…`도 통함 | W17 |
| w-whiteboard (약) | `chalkboard` | `note it on the chalkboard`도 통함 | W17 |
| w-recurrence (약) | `occurrence` | `watch her for any occurrence`도 문법상 맞음 | W17 |
| pair 10 (약) | `draw up` + `the sign` | 장면 밖에서는 '표지를 만들다'로 성립 | N3 |

**정답의 다른 뜻·같은 뜻 둘을 쓴 오답(distractorsKo)**

| 어디 | 오답 | 문제 | 고칠 것 |
|---|---|---|---|
| contain · open · bolus · free · confirm | `제거하다·빼다` · `닫다·잠그다` · `점적·서서히 투여` · `~이 든·~이 많은` · `취소하다·번복하다` | 두 오답이 같은 뜻 | W11 |
| wipe (약) | `문지르다` | 닦는 동작이라 정답처럼 읽힘 | W11 |
| w-powder(정답 ko 자체) | `가루의` | 명사 헤드워드에 형용사 ko, '가루로 된'으로 읽힘 | W5 |
| w-strip(정답 ko 자체, 약) | `벗다` | 예문은 '벗겨 내다' | W10 |

**불쾌한 오답:** w-check `chick`(W2). decoyChips 전부(182단어, 조각 182+)를 비속어·불쾌한 조각 관점에서 읽음 — 술·마약·성적 조각 없음(`pot`(put)은 묶음 10처럼 일상어라 유지, `bull`(pull)·`mad`·`boar`도 일상어).

**품사가 다른 distractorsEn — 57단어(W16).** "품사가 다른 것"은 이 주제 문장(예문)에서의 쓰임과 다른 오답이다. 대안은 `_reviewA_or-latex-allergy_words.py`로 길이 규칙·정답과 같지 않음을 확인했고, 예문에 넣었을 때 뜻이 통하지 않는 말로 골랐다(near·must·still처럼 뜻이 가까운 말이 많은 자리는 B가 한 번 더 문장에 대 보기).

| # | 단어 | 지금 distractorsEn | 품사가 다른 것 | 대안(같은 품사) |
|---|---|---|---|---|
| 1 | count (동사) | mount, court | court(명사 위주) | mount, cough |
| 2 | flag (동사) | flap, flat | flat(형용사) | flap, flip |
| 3 | note (동사) | nod, node | node(명사) | nod, vote |
| 4 | free (형용사) | fee, fresh | fee(명사) | fresh, frank |
| 5 | need (동사) | feed, neat | neat(형용사) | feed, heed |
| 6 | nitrile (명사) | nitrate, neutral | neutral(형용사) | nitrate, nitride |
| 7 | sure (형용사) | shore, sore | shore(명사) | sore, pure |
| 8 | pull (동사) | pill, pool | pill(명사)·pool(명사 위주) | poll, pour |
| 9 | field (명사) | fiend, filed | filed(동사 과거) | fiend, feud |
| 10 | check (동사) | chick, cheek | 둘 다 명사(+chick 비하 속어, W2) | chuck, cheer |
| 11 | unsure (형용사) | insure, unsafe | insure(동사) | unsafe, unused |
| 12 | door (명사) | floor, dour | dour(형용사) | floor, dock |
| 13 | read (동사) | lead, reed | reed(명사) | lead, roam |
| 14 | first (형용사) | forth, firm | forth(부사) | firm, fierce |
| 15 | particle (명사) | partial, article | partial(형용사) | article, parcel |
| 16 | extra (형용사) | extract, expert | extract(동사) | expert, exact |
| 17 | keep (동사) | keen, kelp | keen(형용사)·kelp(명사) | kick, peek |
| 18 | safe (형용사) | sale, save | sale(명사)·save(동사) | sane, same |
| 19 | schedule (동사) | scheme, scholar | scholar(명사) | scheme, scramble |
| 20 | trust (동사) | trunk, truss | trunk(명사) | truss, twist |
| 21 | food (명사) | foot, fond | fond(형용사) | foot, hood |
| 22 | gauge (동사) | gauze, gouge | gauze(명사) | gouge, gaze |
| 23 | risk (명사) | rush, rich | rich(형용사) | rush, rink |
| 24 | drain (명사) | drawn, grain | drawn(과거분사) | grain, drum |
| 25 | silicone (명사) | silken, lacquer | silken(형용사) | lacquer, silicon |
| 26 | last (형용사) | list, lost | list(명사) | lost, least |
| 27 | find (동사) | fund, fine | fine(형용사 위주) | fund, bind |
| 28 | serious (형용사) | series, various | series(명사) | various, curious |
| 29 | strict (형용사) | strike, string | strike(동사)·string(명사) | stiff, stray |
| 30 | spot (동사) | spin, spoon | spoon(명사) | spin, swat |
| 31 | anything (대명사) | everything, anywhere | anywhere(부사) | everything, nothing |
| 32 | vial (명사) | vile, trial | vile(형용사) | trial, dial |
| 33 | spike (동사) | spoke, spice | spoke(speak 과거)·spice(명사 위주) | slice, spoil |
| 34 | remove (동사) | remote, remark | remote(형용사) | remark, revive |
| 35 | accessory (명사) | accessible, accuracy | accessible(형용사) | accuracy, ancestry |
| 36 | still (부사) | stall, steel | 둘 다 명사 | soon, steadily |
| 37 | airborne (형용사) | airport, airline | 둘 다 명사 | airtight, airsick |
| 38 | near (전치사) | neat, nerve | neat(형용사)·nerve(명사) | past, among |
| 39 | treat (동사) | tread, trait | trait(명사) | tread, trim |
| 40 | true (형용사) | tree, tube | 둘 다 명사 | trite, tame |
| 41 | repeat (형용사적, `repeat surgeries`) | repent, repair | 둘 다 동사 | rapid, regal |
| 42 | skin (명사) | skid, skim | skim(동사) | skid, skit |
| 43 | fast (부사) | fat, fist | fat(형용사)·fist(명사) | last, fairly |
| 44 | open (동사) | oval, omen | oval(형용사)·omen(명사) | offer, own |
| 45 | fluid (명사) | fluent, flood | fluent(형용사) | flood, flute |
| 46 | call (동사) | calm, cell | cell(명사) | calm, cull |
| 47 | tank (동사) | tack, tang | tang(명사) | tack, tick |
| 48 | get (동사) | gut, jet | 둘 다 명사 | let, bet |
| 49 | hold (동사) | hole, hood | 둘 다 명사 | fold, hoard |
| 50 | drug (명사) | drum, drab | drab(형용사) | drum, rug |
| 51 | strip (동사) | strap, strop | strop(명사) | strap, stroll |
| 52 | cycle (동사) | circle, cyclone | cyclone(명사) | circle, curdle |
| 53 | blood (명사) | blond, bloom | blond(형용사) | bloom, brood |
| 54 | must (조동사) | mist, mast | 둘 다 명사 | might, would |
| 55 | nothing (대명사) | notice, nutmeg | 둘 다 명사 | something, nobody |
| 56 | aside (부사) | inside, beside | beside(전치사) | inside, ahead |
| 57 | worsen (동사) | worship, warden | warden(명사) | worship, widen(W18 — K3를 받으면 단어째 삭제) |

---

## 8. 기계적 전수 확인 결과

스크립트: `_reviewA_or-latex-allergy_dump.py`(words·sents·nuance·order 덤프), `_reviewA_or-latex-allergy_nu.py`(뉘앙스 읽기), `_reviewA_or-latex-allergy_checks.py`(swap 이음·context word·slider 위치·의심 청크), `_reviewA_or-latex-allergy_seed.py`(21상황 persona·tagline·brief·goals·KP·order 첫 줄 대조), `_reviewA_or-latex-allergy_words.py`(decoyChips 다른 경로·대안 오답 길이), `_reviewA_or-latex-allergy_alt.py`(대안 문장 V5·V8·V9·V2와 모의 반영). 검증 함수는 `verify_lesson_content.py`의 `assembles_to`·`min_chunks_for`·`meaningful_chunks`·`dangling_chunks`·`word_appears`·`length_tell`을 그대로 불러 썼다.

- **pair** — 2개(10·12), 왼쪽 2 × (오른쪽 2 + decoy 1) = 6결합씩 전부 출력. 10: `draw up the medication`✓ · `draw up the bag` ✗ · `draw up the sign`(장면 밖에서 '표지를 만들다'로 성립 여지, N3) · `spike the medication` ✗ · `spike the bag`✓ · `spike the sign` ✗. 12: `ventilate the room`✓ · `trigger a reaction`✓ · 나머지 4결합 불성립 — 정답 하나.
- **위치 분포** — slider answerAt 0:6·1:7·2:6(19개), swap 정답 자리 0:7·1:7·2:7, context 어색한 장면 0:7·1:7·2:7. slider 정답이 가장 긴 보기 5/19. 고름.
- **context** — word가 세 장면 모두에 있음 21/21, fix에도 word 있음 21/21. 어색한 장면은 모두 듣는 사람·자리 불일치(§4-2 유형 셋). 고칠 것 1(C1, 약).
- **swap** — `before[0]`·`before[2]`가 빈 문자열이고 `before[1]`이 options 안에 있음 21/21(이어 읽어도 선택지 문장 그대로라 문법 문제 없음). swap `ko`가 정답 뜻 21/21.
- **단어 오답 길이** — distractorsEn·distractorsKo 길이 위반 0. 이 검토가 낸 영어 대안 60개·한국어 대안 15개 모두 길이 통과, 정답과 같지 않음, 다른 단어의 ko와 겹침 0.
- **decoyChips** — 182단어 전부를 (chips + decoys)의 모든 순열로 이어 봄: 다른 경로로 정답을 만드는 조합 0. 이형 철자 1(gage, W4). 비속어·불쾌한 조각 0.
- **distractorsEn 품사** — 57단어가 품사가 다름(§7). 정답으로도 맞는 오답 1 + (약) 3. 불쾌 1(chick).
- **chunks(V8·V9를 넘어 구 경계)** — KP 21문장(§9-3, 보고만), 비KP 10문장(S13). 모든 대안이 V5·V8·V9 통과.
- **persona·3인칭** — 문장 126개에 대화 상대를 3인칭으로 부르는 말(he·him·the anesthesiologist 등) 없음. `her`는 모두 환자(13은 어머니 앞의 딸 — 상대가 아님). ko `그녀` 3문장 + order 2줄(KO1·KO2·S14).
- **keyPhrase 화자·seed** — 63문장 전부를 persona·tagline·brief·goals·order 첫 줄과 대조(§9-1). seed 불일치 13상황, 개별 KP 4(K1~K4).
- **tagline 조각 문장** — 정본 tagline과 완전히 같은 문장은 0이지만, 10.3·11.3·12.3+12.4·14.3+14.4·15.3+15.4·16.3+16.4·17.3+17.4·18.3+18.4·19.3+19.4+19.5·20.3+20.4+20.5·9.3+9.4가 tagline을 쪼갠 비KP 문장이다. 이 가운데 상대(마취과 의사)의 말인 15.4·18.3·18.4·19.3·19.5를 S1~S5로 고치고, 나머지는 학습자의 말로 맞아 둔다(seed를 고치면 더 잘 맞음).
- **고친 뒤 확인(모의 반영)** — K1~K4와 S1~S12의 대안 words를 모두 얹고 W14(16.3 first 빼기)와 N1(swap 19 words)까지 반영해 돌림: 상황마다 서로 다른 단어 9 이상(V3 통과), **뉘앙스 `words`가 모두 그 상황 문장에 있음(V15 위반 0)**, 문장 words가 모두 en에 나옴(V2 위반 0), 고아 단어는 w-worsen 1(K3를 받을 때만 → word-remove, W18). W15(12.4 air 빼기)를 얹어도 상황 12는 서로 다른 단어 14.
- **K1~K4를 모두 받지 않을 때(DECISIONS 2026-12-03 기본값)** — KP en은 그대로 두고 S1~S12·W14·chunks만 얹어 다시 돌림(`_reviewA_or-latex-allergy_kless.py`): 서로 다른 단어 최소 9(V3 통과), V15 위반 0, V2 위반 0, **고아 0**(w-worsen은 19.2에 남음). 그러니 **N1(swap 19)과 W18의 word-remove는 K3를 받을 때만** 하고, K3를 받지 않으면 W18은 오답 `warden`→`widen`만 한다. K를 받지 않으면 예문을 다시 잡을 단어 목록에서 w-remove·w-hold·w-investigate·w-increase·w-oxygen·w-percent·w-stand가 빠진다.
- **변경 목록** — 59건(sentence 34 · word-remove 16 · word 9)을 스크립트로 셈.

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

KP en을 바꾸기로 하면 **정본 `server/content/nurse/topics/or.yaml`의 `keyPhrases`**(검사기 V4가 여기서 읽음)와 `in-or-latex-allergy.json`의 같은 문자열을 함께 바꿔야 한다. 바꾸면 그 문장의 chunks·ko·v46 필드(B), 그 문장을 example로 쓰는 단어의 example·exKo, 뉘앙스 보기·example, order 줄이 따라 바뀐다(항목마다 적음). 대안 chunks는 모두 V5·V8·V9 함수로 확인했고(`_reviewA_or-latex-allergy_alt.py`), 대안은 대화 상대를 3인칭으로 부르지 않는다.

### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정

keyPhrase는 학습자(수술실 간호사)의 말이고, tagline은 대화 화면에서 상대(persona)가 하는 첫 대사다. 21상황마다 persona·tagline·brief·goals를 학습자의 첫 keyPhrase(X.0)·order 첫 줄과 나란히 놓고 판정했다(DECISIONS 2026-12-03·2026-12-04).

| 상황 | persona(상대) | tagline의 목소리 | brief·goals가 말하는 학습자 | 첫 keyPhrase | order 첫 줄 | 판정 |
|---|---|---|---|---|---|---|
| 0 문진 | 환자(솔직, 증상을 자세히 말함) | 환자 `I break out in hives whenever I touch rubber gloves — does that count…?` | 문진하는 쪽 | `Tell me what happens when you touch latex.` | = 첫 KP | **(다)** 학습자가 물을 증상을 환자가 먼저 다 말함 |
| 1 환경 준비 | 동료(체계적, 절차를 점검) | 동료가 제안 `…let's set up the room latex-free…` | 세팅하고 공유하는 쪽 | `Let's stock only latex-free supplies in here.` | `This one's a latex allergy, so let's stock…` | **(다)** 학습자의 제안을 상대가 먼저 함 |
| 2 장갑 | 동료(간단히 지시) | 동료 `Grab the nitrile gloves…` | 장갑을 준비하고 확인하는 쪽 | `These are nitrile, latex-free gloves.` | = 첫 KP | ✓ 요청 → 건네며 답함 |
| 3 물품 파악 | 동료(하나씩 확인) | 동료 `Let's go through the tray…` | 식별·교체하는 쪽 | `Check the packaging for latex content.` | `Let's check the packaging on this tray…` | ✓ 상대가 일을 꺼내고 학습자가 방법을 말함 |
| 4 경고 표지 | 동료 20대(규정 준수, 확인하며 실행) | 동료가 제안 `Let's post the latex allergy sign on the door so nobody…` | 표지를 붙이고 알리는 쪽 | `The latex allergy sign goes on the door.` | `I'm putting the latex allergy sign on the door…` | **(다)** 4.0·4.1 내용을 상대가 먼저 다 말함 |
| 5 첫 케이스 | 환자(이유를 묻는다) | 환자 질문 | 설명하는 쪽 | `Being first lowers latex particles in the air.` | `We schedule latex allergies first thing every morning.` | ✓ |
| 6 교차반응 | 환자 worried | 환자 `Now that you mention it, bananas and avocado…` | 사정하는 쪽 | `Banana and avocado can cross-react with latex.` | = 첫 KP | ✓ (약: 첫 대사인데 `Now that you mention it`) |
| 7 기구 대체 | 동료(**대비가 철저, 준비 상황을 보고**) | **학습자의 보고** `The catheter and drain in this pack are latex — I'm pulling latex-free replacements now.` | 대체품을 확보하는 쪽 | `This drain contains latex, so we can't use it.` | = 첫 KP | **(나)** + persona도 학습자 묘사 |
| 8 이전 반응 | 환자 anxious | 환자가 개요를 말함 | 사정하는 쪽 | `Tell me exactly what happened last time.` | = 첫 KP | ✓ (`exactly`로 자세히 묻는 꼴) |
| 9 팀 공지 | 순회간호사(**팀 앞에서 브리핑**) | **학습자의 공지** `…everyone needs to hear this is a strict latex-free case.` | 공지하는 쪽 | `This is a latex-free case for everyone in the room.` | `Before we bring the patient in, everyone needs to hear this.` | **(나)** + persona도 학습자 묘사 |
| 10 약병 마개 | 동료 worried(**위험을 짚어 알린다**) | **학습자의 경고** `Watch that vial — the rubber stopper has latex…` | 위험을 알아채고 방법을 정하는 쪽 | `That stopper contains latex — don't spike it.` | `Watch that vial — the rubber stopper has latex.` | **(나)** + persona 말투 |
| 11 지혈대·튜브 | 동료(항목별로 확인) | **학습자의 지시** `Check the tourniquet and the IV tubing ports — …`(= 11.3) | 확인·교체하는 쪽 | `This tourniquet is latex — swap it for silicone.` | = 첫 KP | **(나)** 학습자가 KP 11.1로 같은 지시를 되돌림 |
| 12 분진 | 동료 worried(**예방적, 위험을 미리 알린다**) | **학습자의 보고·제안** `Powdered latex gloves were just used next door — let's air the room out…` | 환기를 정하는 쪽 | `Airborne latex particles can trigger a reaction.` | `Powdered latex gloves were just used next door.` | **(나)** + **[사실]** 파우더 장갑(F1) |
| 13 척수이분증 | 어머니 worried | 어머니 질문 | 선별·설명하는 쪽 | `Yes, spina bifida raises her latex allergy risk.` | = 첫 KP | ✓ |
| 14 초기 증상 | 마취과 의사(**관찰 포인트를 짚어 준다**) | 마취과 의사 `Keep an eye on her skin and airway…` | 감시하고 알리는 쪽 | `Watch for flushing, hives, or wheezing.` | = 첫 KP | **(가)** KP 14.0·14.2 `Tell me immediately if you see any change.`가 짚어 주고 보고받는 쪽(상대)의 말 |
| 15 아나필락시스 | 마취과 의사 panic | 마취과 의사 `…this is anaphylaxis, get me epinephrine.` | 즉시 인지하고 처치를 지원하는 쪽 | `Epinephrine is drawn up and ready.` | `She's flushed and wheezing — this looks like anaphylaxis.` | **(다)** order 첫 줄이 상대의 진단을 되풀이, 15.1 수액은 요청 없이 나옴 |
| 16 원인 미상 | 마취과 의사(감별 과정을 짚음) | 마취과 의사 `…let's rule out latex before we blame the drugs.` | **라텍스를 감별**하는 쪽 | `Let's check what latex she may have contacted.` | `She's reacting, and we need to rule out latex first.` | **(다)** 학습자의 감별(16.3·16.4)을 상대가 먼저 말함 |
| 17 노출원 제거 | 순회간호사 panic(**명령조로 지시**) | **학습자의 지시** `Latex gloves are still on the field — strip them off and reglove everyone…` | 제거·정화를 지시하는 쪽 | `Remove every latex item from the field now.` | = 첫 KP | **(나)** + persona 말투 |
| 18 순환 허탈 | 마취과 의사 panic | 마취과 의사 요청 `…I need epinephrine and a fluid bolus wide open, now.` | 지원하는 쪽 | `Epinephrine is ready — tell me the dose.` | `Her pressure's bottoming out, so I'm calling for help.` | ✓ 요청 → 응답(비KP 18.3·18.4는 S2·S3) |
| 19 기관지 경련 | 마취과 의사 panic | 마취과 의사 요청 `…get me a bronchodilator.` | 지원하는 쪽 | `I'll get the bronchodilator ready now.` | `This looks like bronchospasm from the latex.` | ✓ 요청 → 응답(order 첫 줄·19.4의 진단 되풀이는 S6, 비KP 19.3·19.5는 S4·S5, 에피네프린 순서는 K3) |
| 20 재노출 방지 | 마취과 의사(**재발 방지를 강조**) | 마취과 의사 `She reacted once already — let's make sure nothing latex touches her…` | 재노출을 막는 쪽 | `Every item from here on must be latex-free.` | `She reacted once already, so let's stay careful.` | **(다)** 학습자의 다짐(20.0·20.3~20.5)을 상대가 먼저 함 + persona 말투 |

**권고(seed 결정):** 모두 **keyPhrase en은 그대로 두고 정본 seed(persona·tagline·brief·goals)를 고친다**(DECISIONS 2026-12-03). (가) 14는 KP 세 문장이 상대(마취과 의사)의 목소리라 상대를 바꾼다. 아래 tagline은 실제로 쓸 문장이고, 학습자의 첫 keyPhrase와 order 첫 줄로 이어지는지 확인했다. 지금 tagline 조각인 비KP 문장(X.3~X.5)은 학습자의 말이면 그대로 두고, 상대의 말인 것만 §5-1 S1~S6으로 고친다.

- **(가) 14 노출 초기 증상 감시 — 강하게**
  - 현재: persona `sub: 마취과 의사`(Jason Poole, worried, personality `경계심 높고 침착함`, speakingStyle `관찰 포인트를 짚어 준다`) · tagline `Keep an eye on her skin and airway — if she was exposed, the first signs can show up fast.` · brief `라텍스 노출 후 초기 증상을 면밀히 감시해 조기에 반응을 포착하세요.` · goals `['라텍스 노출 초기 증상을 감시한다', '반응 징후를 조기에 인지해 알린다']`
  - 문제: KP 14.0 `Watch for flushing, hives, or wheezing.`·14.1·14.2 `Tell me immediately if you see any change.`는 볼 것을 짚어 주고 보고를 받는 사람의 말 — 간호사가 마취과 의사에게 "지켜보다가 바로 알려 달라"고 하는 꼴이 된다. persona 말투도 그쪽.
  - 제안: persona `sub: 신규 순회간호사`(mood `worried` 그대로, personality `성실하지만 경험이 적음`, speakingStyle `무엇을 볼지 묻는다`) · tagline `This is my first latex-allergy case — what should I be watching for?` · brief `라텍스 노출이 의심되는 환자를 함께 보는 신규 동료에게 초기 반응 징후를 짚어 주고, 변화가 보이면 바로 알리게 하세요.` · goals `['라텍스 노출 초기 징후를 짚어 준다', '변화가 보이면 바로 보고하게 한다']`
  - 이어짐: tagline 질문 → 14.0(= order 첫 줄) 답 → 14.1 → 14.2. 14.3·14.4·14.5도 학습자가 신규 동료에게 하는 말로 맞음. slider 14(마취과 의사에게 보이는 것만 알림)·context 14·swap 14는 따로 선 장면이라 그대로.
- **(나) 7 라텍스 함유 기구 대체 — 중**
  - 현재: persona personality `대비가 철저함`, speakingStyle `준비 상황을 보고한다` · tagline `The catheter and drain in this pack are latex — I'm pulling latex-free replacements now.`
  - 문제: tagline이 학습자의 7.0·7.1·7.3(라텍스라 못 씀·대체품 준비)을 먼저 보고함. persona가 학습자 묘사.
  - 제안: personality `성실하지만 서두름`, speakingStyle `물품을 꺼내며 확인을 구한다` · tagline `I'm opening the drain pack for this case — is everything in here okay to use?`
- **(나) 9 팀 라텍스 프리 공지 — 중**
  - 현재: persona `sub: 순회 간호사`(personality `리더십 있고 명료함`, speakingStyle `팀 앞에서 브리핑한다`) · tagline `Before we bring the patient in, everyone needs to hear this is a strict latex-free case.`
  - 문제: tagline이 학습자의 공지(9.3·9.4·9.0)이고 persona가 브리핑하는 학습자 묘사.
  - 제안: persona `sub: 스크럽 간호사`(personality `바쁘고 실무적`, speakingStyle `시작 전에 확인할 것을 묻는다`) · tagline `The team's almost all here — anything before we get started?` (brief·goals 그대로 — 학습자가 공지함) → order 첫 줄 `Before we bring the patient in, everyone needs to hear this.`가 답. (처음 안 `We're about ready to bring the patient in — anything the team needs to hear first?`는 학습자의 9.3 표현을 상대가 먼저 써 버려서 바꿈)
- **(나) 10 약병 고무마개 위험 — 중**
  - 현재: persona speakingStyle `위험을 짚어 알린다` · tagline `Watch that vial — the rubber stopper has latex, so let's draw up differently for this patient.`
  - 문제: tagline이 학습자의 경고(10.3 = order 첫 줄)와 10.1(다른 방법)을 먼저 말함.
  - 제안: speakingStyle `확신이 없을 때 묻는다`(mood·personality 그대로) · tagline `Before I draw this up — is this vial's stopper okay for our latex patient?` → 10.0 `That stopper contains latex — don't spike it.`이 답. K1과 함께.
- **(나) 11 지혈대·튜브 — 중**
  - 현재: tagline `Check the tourniquet and the IV tubing ports — some of these still have latex in them.`(= 11.3)
  - 문제: 학습자가 할 지시를 상대가 먼저 하고, 학습자는 KP 11.1 `Check the injection ports on the tubing too.`로 같은 지시를 되돌림.
  - 제안: tagline `I've got the tourniquet and IV tubing out for this case — are these okay to use?` (persona 그대로)
- **(나) 12 라텍스 분진 공기 노출 — 강하게([사실] 포함)**
  - 현재: persona personality `예방적이고 신중함`, speakingStyle `위험을 미리 알린다` · tagline `Powdered latex gloves were just used next door — let's air the room out before the patient comes in.`
  - 문제: 미국에서 파우더 장갑은 2017년부터 금지(F1). 그리고 tagline이 학습자의 12.3(= order 첫 줄)·12.4·KP 12.1(환기 제안)을 먼저 말하고 persona가 학습자 묘사.
  - 제안: personality `신중함`, speakingStyle `걱정되는 점을 묻는다` · tagline `Our latex-allergy patient is next in this room — is there anything we need to do first?` → S8 `Latex gloves were used in this room for the last case.`(order 첫 줄) → order 줄 2 `Airborne latex particles from that can trigger a reaction.`로 이어짐. order why `방금 가루 장갑을 썼다는 사실을 알리고` → `지난 케이스에 라텍스 장갑을 썼다는 사실을 알리고`.
- **(나) 17 노출원 즉시 제거 — 강하게**
  - 현재: persona `sub: 순회 간호사`(panic, personality `결단력 있고 빠름`, speakingStyle `명령조로 지시한다`) · tagline `Latex gloves are still on the field — strip them off and reglove everyone right now.`
  - 문제: tagline이 학습자의 지시(17.3·17.4, KP 17.0·17.1)이고 persona 말투가 학습자 묘사 — 상대가 학습자의 대사를 다 읽는다.
  - 제안: persona `sub: 스크럽 간호사`(mood `panic` 그대로, personality `당황했지만 빨리 움직인다`, speakingStyle `본 것을 다급하게 알리고 지시를 구한다`) · tagline `She's starting to flush — what do you need from us on the field?` → 17.0 `Remove every latex item from the field now.`이 지시로 이어지고, 17.3 `Latex gloves are still on the field — strip them off.`(order 줄 2)는 학습자가 찾아낸 것으로 남음. brief·goals 그대로. (처음 안 `…I think those are latex gloves still on the field!`는 학습자의 17.3을 상대가 먼저 말해 바꿈)
- **(다) 0 라텍스 알레르기 문진 — 약하게**
  - 현재: tagline `I break out in hives whenever I touch rubber gloves — does that count as an allergy?`
  - 문제: 첫 KP·order 첫 줄 `Tell me what happens when you touch latex.`가 물을 증상을 환자가 먼저 다 말함.
  - 제안: tagline `Rubber gloves sometimes bother my skin — does that count as a latex allergy?` (persona 그대로 — 학습자가 0.0으로 묻고 환자가 두드러기를 말한 뒤 0.2 `That definitely counts…`가 질문에 답함)
- **(다) 1 라텍스 프리 환경 준비 — 중**
  - 현재: tagline `This one's a latex allergy — let's set up the room latex-free before anything comes in.`
  - 문제: 첫 KP 1.0·order 첫 줄이 tagline의 제안을 되풀이.
  - 제안: tagline `I'm setting up this room for the next case — anything special I should know?` (persona 그대로 — `절차를 점검하며 말한다`와 맞음) → order 첫 줄 `This one's a latex allergy, so let's stock only latex-free supplies in here.`가 답. (처음 안 `I just saw a latex allergy on the board…`는 학습자가 알릴 '라텍스 알레르기 케이스'를 상대가 먼저 말해 버려서 바꿈)
- **(다) 4 알레르기 경고 표지 — 중**
  - 현재: tagline `Let's post the latex allergy sign on the door so nobody brings latex in by mistake.`
  - 문제: KP 4.0(문에 붙임)·4.1(들어오는 누구에게나 알림)을 상대가 먼저 다 말함.
  - 제안: tagline `Should we put anything up for the latex-allergy patient?` (persona 그대로 — 20대, `확인하며 실행한다`) → 4.0 `The latex allergy sign goes on the door.`·order 첫 줄 `I'm putting the latex allergy sign on the door right now.`가 답. (처음 안 `I've got the latex allergy sign — where's…`는 상대가 표지를 들고 있어 학습자의 4.4·order 첫 줄 '내가 지금 붙인다'와 어긋나 바꿈)
- **(다) 15 라텍스 아나필락시스 — 중**
  - 현재: tagline `She's flushed, wheezing, and her pressure's tanking — this is anaphylaxis, get me epinephrine.`
  - 문제: order 첫 줄 15.3 `She's flushed and wheezing — this looks like anaphylaxis.`가 상대의 진단을 되풀이(goals `즉시 인지한다`를 상대가 먼저 함). KP 15.1 `I'm opening fluids wide…`는 요청 없이 나와 간호사가 수액 속도를 정하는 꼴로 읽힘.
  - 제안: tagline `Her pressure's tanking — get me epinephrine and open the fluids wide!` (persona 그대로) → 15.3(학습자가 본 홍조·쌕쌕거림을 알리고 아나필락시스를 의심)·15.0(요청한 에피네프린 준비 보고)·15.1(요청한 수액 + 도움 요청)이 모두 응답이 됨. goals 그대로.
- **(다) 16 원인 미상 술중 반응 — 중**
  - 현재: tagline `She's reacting and I don't know why — let's rule out latex before we blame the drugs.`
  - 문제: brief `라텍스를 감별해`가 학습자의 일인데 상대가 먼저 라텍스를 꺼냄. order 첫 줄 16.3·16.4가 그대로 되풀이.
  - 제안: tagline `This rash came out of nowhere — my first guess is one of the drugs.` (persona 그대로 — 수술 중 아나필락시스는 약이 흔한 원인이라 분석적인 마취과 의사의 첫 추정으로 자연스러움) → 학습자가 16.3(= order 첫 줄) `She's reacting, and we need to rule out latex first.`·16.4·16.0으로 라텍스 가능성을 꺼냄. tagline은 약 보류(16.1·K4)를 먼저 말하지 않음. K4와 함께. (처음 안의 `She's reacting…`은 16.3 첫머리와 같아 바꿈)
- **(다) 20 반복 노출 재발 방지 — 중**
  - 현재: persona speakingStyle `재발 방지를 강조한다` · tagline `She reacted once already — let's make sure nothing latex touches her for the rest of this case.`
  - 문제: 학습자의 20.0·20.3~20.5와 order 첫 줄이 모두 tagline 조각 — 학습자의 다짐을 상대가 먼저 함.
  - 제안: speakingStyle `다음 할 일을 묻는다` · tagline `She's stable again — what do we change for the rest of this case?` → order 첫 줄 `She reacted once already, so let's stay careful.`·20.0으로 이어짐. (처음 안의 `after that reaction`은 order 첫 줄 '이미 한 번 반응했다'를 먼저 말해 뺌)
- **✓이지만 손보면 좋은 곳(약):** 6 tagline `Now that you mention it, …`은 대화의 첫 대사라 앞에 언급한 것이 없음 → `Bananas and avocado make my mouth itch — could that be related to my latex allergy?`
- **✓로 둔 곳:** 2·3·5·8·13·18·19 — 상대의 요청·질문에 학습자가 답하는 꼴. 18·19는 비KP 조각 문장만 S2~S6으로 고침.
- **제안 tagline 점검(DECISIONS 2026-12-04 — 학습자가 이어서 할 말을 상대가 먼저 말하지 않음):** 위 14개 제안 tagline을 그 상황의 학습자 문장 X.0~X.5 전부와 order 네 줄에 대고 세 낱말 연속 겹침을 스크립트로 뽑았다(`_reviewA_or-latex-allergy_kless.py`). 겹침은 물건·자리 이름(`the tourniquet and`·`in this room`·`on the field`·`the latex allergy`), 질문의 틀을 답이 받는 것(0 `as a latex allergy`↔0.4, 20 `for the rest of this case`↔20.5), 요청을 받아 하는 수동 보고(15 `the fluids wide`↔15.5, Succinylcholine 전례)뿐이고, 학습자의 판단·지시·보고 내용을 상대가 먼저 말하는 곳은 없다. 이 점검으로 처음 안 다섯 개(1·4·9·16·17)와 20의 한 구절을 바꿨다(각 항목에 적음).

### 9-2. keyPhrase 문장 결정

- **K1 약병 고무마개 10.1** `Let's use a latex-free vial or remove the stopper.` · 문제: [사실] 마개를 벗기는 방법을 정답으로 가르침 — 현행 리뷰는 마개 제거를 권하지 않고 한 번만 찌르는 방법을 권한다(F5, 2차 자료). 근거가 된 AANA 프로토콜(F4)은 1998년 문서. 같은 상황의 10.5(S7)도 같은 내용 · 대안 `Let's use a latex-free vial or check with pharmacy.`(chunks `["Let's use", "a latex-free vial", "or check", "with pharmacy", "."]`, words `[w-use, w-latex, w-free, w-vial, w-check]`, ko `라텍스 프리 약병을 쓰거나 약제부에 확인합시다.`) — 성분이 분명하지 않으면 쓰지 않고 확인한다는 PSNet(F6)의 신중한 쪽 · 다른 안 `Let's use a latex-free vial or puncture the stopper only once.`(chunks `["Let's use", "a latex-free vial", "or puncture the stopper", "only once", "."]`, ko `라텍스 프리 약병을 쓰거나 마개를 한 번만 찌릅시다.`) — F5를 그대로 가르치지만 근거가 2차 자료뿐이라 첫 안을 권함 · 두 안 모두 함수 확인 · **권고: 바꾸기(강하게).** 연쇄: w-remove 예문 10.1 → 15.2 `Removing all latex from the field now.`(exKo `지금 필드에서 라텍스를 전부 제거하고 있어요.`), 10.1에서 w-remove·w-stopper가 빠져도 w-remove는 15.2·17.0에, w-stopper는 10.0·10.3에 남음. 상황 10 뉘앙스 words에 w-remove 없음(V15 0). order 10 줄 2 `Don't spike it — let's use a latex-free vial for this medication.`는 그대로 맞음. seed 10 (나)와 함께.
- **K2 기관지 경련 19.1** `Increasing oxygen to one hundred percent.` · 문제: [범위] 마취기 산소는 마취과 의사가 조절한다. 수술 중 아나필락시스에서 간호사는 카드를 소리 내어 읽고 팀장(마취과)과 확인하는 역할(F7) — core-safety-or `ask anesthesia to lower the oxygen` 전례와 같은 꼴 · 대안 `Should we increase oxygen to one hundred percent?`(chunks `["Should we increase", "oxygen", "to one hundred percent", "?"]`, words `[w-increase, w-oxygen, w-percent]`, ko `산소를 백 퍼센트로 올릴까요?`) · **권고: 바꾸기(중).** 연쇄: w-increase·w-oxygen·w-percent 예문 exKo. S5(19.5)는 산소를 빼서 겹치지 않음. seed goals 2 `기관지 확장제와 산소를 신속히 준비한다`는 (약) `기관지 확장제를 준비하고 산소는 마취과와 확인한다`로.
- **K3 기관지 경련 19.2** `Epinephrine is standing by if she worsens.` · 문제: [사실] 아나필락시스 기관지 경련의 1차 치료는 에피네프린이고 기관지 확장제는 1차가 아니다(F7 원문 확인). 이 문장은 에피네프린을 '악화되면 쓰는 약'으로 가르치고 swap 19가 그것을 정답으로 굳힌다. tagline의 기관지 확장제 요청은 마취과 의사의 판단이라 두고, 간호사는 에피네프린이 준비됐다며 지금 쓸지 묻는다(카드 읽는 사람의 역할, 결정은 마취과) · 대안 `Epinephrine is standing by — do you want it now?`(chunks `["Epinephrine", "is standing by", "— do you want it", "now", "?"]`, words `[w-epinephrine, w-stand]`, ko `에피네프린 대기시켜 뒀어요 — 지금 쓰시겠어요?`) · **권고: 바꾸기(중).** 연쇄: w-stand 예문 exKo, **w-worsen은 고아가 되어 word-remove**(W18), swap 19 정답·note·words·ko·why(N1), order 19 줄 4 `Epinephrine is standing by in case she worsens after that.` → `Epinephrine is standing by too — do you want it now?`(ko `에피네프린도 대기시켜 뒀어요 — 지금 쓰시겠어요?`), order why `악화에 대비해 에피네프린을 대기시켜요` → `에피네프린도 준비됐다며 지금 쓸지 물어요`.
- **K4 원인 미상 반응 16.1** `Hold any new medications while we investigate.` · 문제: [범위] 수술 중 투약과 보류는 마취과 의사의 결정인데 간호사가 마취과 의사에게 지시하는 꼴(or-bleeding 승압제·core-safety-or 전례) · 대안 `Should we hold any new medications while we investigate?`(chunks `["Should we hold", "any new medications", "while", "we investigate", "?"]`, words `[w-hold, w-medication, w-investigate]`, ko `조사하는 동안 새 약물은 보류할까요?`) · **권고: 바꾸기(중).** 연쇄: w-hold·w-investigate 예문 exKo, order 16 줄 3 같은 문장·ko. 16.5 `I'm holding the medications…`는 이 질문에 마취과 의사가 동의한 뒤의 수행 보고로 읽혀 유지. seed 16 (다)와 함께.
- **유지 권고(검토함):**
  - 15.0 `Epinephrine is drawn up and ready.` — 상대가 tagline에서 먼저 에피네프린을 요청한 장면의 수동 보고. Succinylcholine·Uterotonics 전례와 같은 꼴. §9-1 15의 새 tagline도 에피네프린을 요청함.
  - 18.0 `Epinephrine is ready — tell me the dose.` — tagline이 요청한 약을 준비했다고 알리고 용량은 마취과에 묻는 closed-loop. swap 18이 같은 기준(용량은 마취과가 정함)을 가르침. slider 18·context 18의 어긋남만 N2(약).
  - 15.1 `I'm opening fluids wide and calling for help.`·18.1 `Fluids are wide open through the large-bore line.` — 18은 tagline이 수액을 요청하고, 15는 §9-1의 새 tagline이 요청함(seed를 안 고쳐도 응급에서 수액을 여는 일은 따로 맡기는 역할이라(F7) 약하게 유지).
  - 18.2 `I'm cycling the blood pressure every minute.` — 혈압계 주기는 보통 마취과가 맞추지만 요청받아 하는 지원이고 goals `활력징후 감시를 지원한다`와 맞음(약).
  - 12.0·12.1·12.2 — 공기 중 라텍스 알레르겐(F1 규칙 본문)·환기(F4)는 맞고, 12.2는 미국에서 이미 지켜지는 금지라 참. 12.2는 ko만 KO3.
  - 5.0·5.1·5.2 — 첫 케이스 배정의 근거(F4)와 같고 거짓이 아님(F6은 예전 방식이라 적었을 뿐).
  - 10.0 `That stopper contains latex — don't spike it.`·10.2 — 라텍스 마개를 찌르지 않는 쪽은 보수적이라 틀리지 않음.
  - 0.2 `That definitely counts, and it's important we know.` — 환자가 물은 데 대한 답이고, 환자가 말한 반응을 알레르기로 기록·대응하는 것은 간호사 일(진단이 아님). 바꾸면 w-definitely·w-important가 고아(약).
  - 8.2 `A throat reaction is serious — we'll take extra care.`·13.2 `We're taking every precaution to keep her safe.` — 사실과 우리가 하는 일을 말할 뿐 결과를 보장하지 않음(13.2는 약).
  - 13.0·13.1 — F9와 맞음. 딸을 `her`라 부르는 것은 상대(어머니)가 아니라 괜찮음.
  - 6.0~6.2 — F8과 맞음.
  - 14.0~14.2 — 화자 문제는 §9-1 (가) 14 seed로 처리(KP en 유지).
  - 17.0~17.2 — 화자 문제는 §9-1 (나) 17 seed로 처리.
  - 20.2 `Keep watching her for any recurrence.` — 마취과 의사에게 계속 보라고 하는 꼴이지만, §9-1 20의 새 tagline(앞으로 무엇을 바꿀지 물음)에 대한 제안으로 읽히고 처치 결정이 아니라 유지(약).
  - 0.0·0.4·1.0~1.3·2.0~2.2·3.0~3.2·4.0~4.2·7.0~7.2·8.0·8.1·9.0~9.2·11.0~11.2·15.2·16.0·16.2·19.0·20.0·20.1 — 사실·범위 문제 없음(16.0·20.1·9.0은 ko만 KO1·KO2·KO4).

### 9-3. keyPhrase chunks 구 경계(보고만 — 대안은 V8 조각 수를 지킴, 모두 함수로 확인)

- 0.4 `as a latex / allergy` → `["I'll flag", "your chart", "as a latex allergy", "."]`
- 1.0 `only latex-free / supplies` → `["Let's stock", "only latex-free supplies", "in here", "."]`
- 1.3 `it's a latex / case` → `["Everyone entering", "needs to know", "it's", "a latex case", "."]`
- 2.0 `latex-free / gloves` → `["These are", "nitrile,", "latex-free gloves", "."]`
- 3.1 `let's swap / it out`(구동사를 끊음) → `["This tourniquet", "is latex", "— let's swap it out", "."]`
- 5.2 `to keep you / safe` → `["This", "is", "an extra step", "to keep you safe", "."]`
- 6.2 `gauge your latex allergy / risk` → `["This helps us", "gauge", "your latex allergy risk", "."]`
- 12.2 `No powdered / latex gloves` → `["No powdered latex gloves", "anywhere near", "this case", "."]`
- 13.0 `her latex allergy / risk` → `["Yes,", "spina bifida", "raises", "her latex allergy risk", "."]`
- 13.2 `to keep her / safe` → `["We're taking", "every precaution", "to keep her safe", "."]`
- 16.0 `she may have / contacted` → `["Let's check", "what latex", "she may have contacted", "."]`
- 16.2 `all latex / items` → `["I'll pull", "all latex items", "off the field", "."]`
- 17.1 `with latex-free / gloves` → `["Everyone", "re-glove", "with latex-free gloves", "."]`
- 18.1 `through the large-bore / line` → `["Fluids", "are wide open", "through the large-bore line", "."]`
- 20.2 `for any / recurrence` → `["Keep watching her", "for", "any recurrence", "."]`
- (약) 4.0 `goes on / the door`(구동사 go on '계속하다'로 읽힐 여지) → `["The latex allergy sign", "goes", "on the door", "."]`
- (약) 15.0 `Epinephrine is / drawn up` → `["Epinephrine", "is drawn up", "and ready", "."]`
- (약) 17.2 `anything that touched / latex` → `["Wipe down", "anything", "that touched latex", "."]`
- (약) 5.1 `at the start / of the day` → `["The room", "is", "cleanest", "at the start of the day", "."]`
- K를 유지할 때: 16.1 `while we / investigate` → `["Hold", "any new medications", "while we investigate", "."]` · 19.1 `to one hundred / percent` → `["Increasing", "oxygen", "to one hundred percent", "."]` · 19.2 `if she / worsens` → `["Epinephrine", "is standing by", "if she worsens", "."]`

---

## 10. B에게 넘길 것(참고)

- **en이 바뀌어 v46 필드를 새로 쓸 곳:** 15.4(S1) · 18.3(S2) · 18.4(S3) · 19.3(S4) · 19.5(S5) · 19.4(S6, 약) · 10.5(S7) · 12.3(S8) · 5.4(S9) · 14.4(S10) · 13.3(S11) · 8.4(S12). KP를 바꾸기로 하면 10.1·19.1·19.2·16.1(K1~K4). 위기 장면(15·18·19)의 새 문장은 간호사가 묻고·알리고·부르는 꼴이라, 오답이 처치를 간호사가 정하는 말로 바뀌지 않게(B 메모의 '정답 동사를 남긴 앞 단계' 꼴 그대로 써도 됨).
- **ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳:** 16.0(KO1) · 20.1(KO2) · 12.2(KO3) · 9.0(KO4) · 18.5(S14).
- **chunks만 바뀌는 곳:** S13의 10문장, KP 9-3을 받으면 그 문장들. `blank`가 바뀐 조각을 가리키면 함께 맞춘다.
- **예문·exKo:** §3 끝의 목록(w-tank·w-get·w-bottom·w-bolus·w-barely·w-bronchospasm·w-bag·w-remove·w-dust·w-settle·w-overnight·w-expose·w-fast·w-true·w-examine·w-hold·w-investigate·w-increase·w-oxygen·w-percent·w-stand), W7(w-label → 3.4), KO1~KO3의 단어 exKo(w-contact·w-document·w-powder·w-anywhere·w-near).
- **order:** 10 줄 2 그대로(K1 뒤에도 맞음) · 12 줄 1(S8)과 why · 15 줄 1은 seed 15를 받으면 그대로 맞음 · 16 줄 3(K4)·줄 4 ko(KO1) · 18 줄 1은 S2와 같은 내용이라 그대로 · 19 줄 1(S6 — 진단 되풀이 대신 새 19.4를 쓰거나 `I'll get the bronchodilator ready now for your order.`를 첫 줄로)·줄 4와 why(K3) · 20 줄 4 ko(KO2) · 9 줄 2 ko(KO4).
- **seed와 X.0:** 이 주제는 tagline과 같은 문자열인 문장이 없어(0개) seed를 고쳐도 문장 en은 따라 바뀌지 않는다. 다만 tagline 조각 문장(§8)은 새 tagline 아래에서 학습자의 말로 읽히는지 B도 한 번 본다.
- **v46 빈칸:** 2.3 빈칸 오답 `powdered`(`their gloves are powdered`)는 미국에서 금지된 제품이라 '틀린 말'로는 맞지만, 사실 판정(F1)을 알고 쓰면 된다(B 몫, 참고).

---

## 11. 종합

라텍스 알레르기 문진·식품 교차반응(F8)·척수이분증 고위험(F9)·라텍스 프리 물품 확인·경고 표지·노출원 제거는 맞게 가르치고, 뉘앙스 위치 분포와 context 모양도 고르다. 뉘앙스는 위기에서 간호사가 준비·보고·도움 요청·노출원 제거를 하고 처치·용량은 마취과가 정한다는 경계를 대체로 잘 지킨다. 그런데 **문장 쪽에는 미국 현행과 다른 사실 두 가지(약병 마개 벗기기 10.1·10.5, 금지된 파우더 장갑 12 tagline·12.3)와 마취과 의사의 말이 학습자 문장으로 들어간 5문장(15.4·18.3·18.4·19.3·19.5)**이 있고, KP에서도 간호사가 산소를 올리고(19.1) 약 보류를 지시하며(16.1) 에피네프린을 '악화되면'으로 미룬다(19.2, F7). 또 **21상황 중 13상황의 seed가 학습자의 말과 맞지 않아**((가) 1·(나) 6·(다) 6) 대화 연습에서 상대가 학습자의 대사를 먼저 읽게 된다. 단어 쪽은 품사가 다른 오답 57단어와 정답이 둘이 되는 오답(everyone `anyone`, anywhere `아무 데도`, gauge `gage`), 비하 속어 `chick`이 크다. ★와 [사실]·[범위] 항목(S1~S5·S7·S8·W2), 9-1 seed 결정, K1(그리고 K2~K4)을 처리한 뒤 다시 검사를 통과하면 내보내도 된다.

**개수:** 고칠 것 **44항목** = 단어 W1~W19(19) + 뉘앙스 N1~N7(7) + 문장 S1~S14(14) + ko KO1~KO4(4). context C1은 N2와 같은 항목이라 따로 세지 않았고, C2·C3는 참고(유지)다. 이와 별도로 사용자 결정이 **keyPhrase K1~K4(4)** 와 **seed 13상황**(§9-1)이다.
- 안전·사실: **[사실] 3**(S7 약병 마개 제거, S8 파우더 장갑, N1 에피네프린 '악화되면' — N1은 K3를 받을 때만). [안전]으로만 표시한 항목은 0이지만, S7과 N1은 학습자가 그대로 하면 실무에서 문제가 되는 것이라 안전 성격을 겸한다. W2 `chick`(비하 속어)은 ★이지만 사실·안전 항목은 아니다.
- 범위: **[범위] 5**(S1~S5 — 마취과 의사의 말·오더가 학습자 문장으로 들어감).
- 결정 목록 안의 사실·범위 항목(위 44에 넣지 않음): K1 10.1 [사실](F5, 2차 자료) · K3 19.2 [사실](F7 원문 확인) · K2 19.1·K4 16.1 [범위] · seed 12 tagline [사실](F1 원문 확인).
