# or-anaphylaxis — A 검토

> **1단계와 2단계를 모두 썼다(2026-12-22).** 1단계(§0·§5-2·§9)는 저작 전 원본(`base-or-anaphylaxis.yaml`)과 seed만 보고 썼다. 2단계(§1~§8·§10~§13)는 A·B를 합친 `or-anaphylaxis.yaml`을 전수로 보고 썼다.
> - **대상:** 단어 187(base 196에서 9개 삭제), 상황 21(문장 105, keyPhrase 63), 뉘앙스 63(slider·context·swap 21장씩), order 21.
> - **전제:** keyPhrase·seed는 `prompts/batch15/owner-decisions.md`에서 정한 값이다. §9는 1단계의 권고라 다를 수 있고, 다르면 요청서가 맞다. 지금 다른 것은 **7.2(유지)** 하나다.
> - **적용 단계:** 따로 적지 않은 값은 수정 단계에 넣는다. 새 keyPhrase en에 기대는 값은 §11에 모았다. **17.0·4.2·15.2의 why는 §5-4, order는 §5-5에 있다.**
> - 확인 스크립트(모두 읽기 전용): `_reviewA_or-anaphylaxis_vals.py`(이 문서의 2단계 값), `_alt2.py`(두 단계 상태 검증, 출력 `.txt`), `_vcheck.py`·`_checks.py`·`_changes.py`(원본 검사), `_ctxlabel.py`(context 이름표), 1단계의 `_alt.py`·`_tagchk.py`. 정본과 대상 파일은 고치지 않았다.

표시: **[안전]** 그대로 따라 하면 실무에서 문제가 된다 · **[범위]** 간호사 몫이 아니다 · **[사실]** 지침·원문과 다르다. §9의 강약은 강 / 중 / 약이고, 2단계 절은 CRITICAL / HIGH / MEDIUM / LOW로 적었다.

---

## 0. 판정 기준과 원문 대조(조회일 2026-12-22)

확인 수준은 셋으로 나눴다.
- **원문 확인**: PDF 본문을 텍스트로 뽑아 직접 읽었다.
- **요약 확인**: 웹 페이지나 초록을 도구가 요약한 것으로 읽었다. 본문을 직접 보지는 않았다.
- **검색 요약**: 검색 결과의 요약만 봤다.

확인하지 못한 것은 오류로 단정하지 않았다.

**출처**

| 기호 | 출처 | 확인 수준 |
|---|---|---|
| SEM | Stanford Emergency Manual V4.4(2022, 미국 수술실 위기 대응 매뉴얼) Anaphylaxis #5, Crisis Resource Management — https://web.stanford.edu/dept/anesthesia/em/epic-manual.pdf | 원문 확인 |
| ANZ | ANZCA·ANZAAG 주술기 아나필락시스 지침 배경 문서 2022 — https://www.anzca.edu.au/resources/professional-documents/endorsed-guidelines/anaphylaxis-guideline-bp-2022.pdf · 성인 즉시 대응 카드 — https://anzca.edu.au/getattachment/e041035a-d4c7-40f6-a2ef-02b1e2f36171/Adult-Immediate-Management | 원문 확인 |
| N6-M | NAP6 대응·결과·권고(BJA 2018 수락 원고) — https://eprints.whiterose.ac.uk/132988/7/NAP6_no_5_management_outcomes_recomendations.pdf | 원문 확인 |
| N6-C | NAP6 역학·임상 양상(BJA 2018 수락 원고) — https://eprints.whiterose.ac.uk/132989/8/NAP6_no_4_epidemiology_and_clin_features.pdf | 원문 확인 |
| N6-D | NAP6 방법(등급 표) — https://eprints.whiterose.ac.uk/132987/8/NAP6_no_3_methods.pdf | 원문 확인 |
| AANA | AANA 「CRNA의 임상 권한과 책임」(2025, 앨라배마 간호위원회 게시본) — https://www.abn.alabama.gov/wp-content/uploads/2026/08/Clinical-Privileges-and-Other-Responsibilities-of-CRNAs-Feb-2025-1.pdf | 원문 확인 |
| CA | 캘리포니아 간호위원회 CRNA 요약 — https://rn.ca.gov/pdfs/crna.pdf | 원문 확인 |
| ASATT | 마취 테크 업무 범위(2023-09) — https://www.asatt.org/assets/docs/23_ASATT_Scope_of_Practice.pdf | 원문 확인 |
| AORN | 「What Happens When Your Patient Experiences Anaphylaxis in the OR?」(2023-08-30) — https://www.aorn.org/article/what-happens-when-your-patient-experiences-anaphylaxis-in-the-or | 요약 확인 |
| OA | OpenAnesthesia 주술기 알레르기 — https://www.openanesthesia.org/keywords/perioperative-allergies-and-anaphylaxis/ | 요약 확인 |
| FR | Frontiers in Allergy 2022 총설 — https://www.frontiersin.org/journals/allergy/articles/10.3389/falgy.2022.903161/full | 요약 확인 |
| BI | 이상성 반응 메타분석(PMID 25680923) 초록 — https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:25680923&resultType=core&format=json | 요약 확인 |

**사실 표**

| # | 물음(문장) | 원문 내용(요약) | 판정에 쓰는 방식 | 확인 수준 |
|---|---|---|---|---|
| F1 | 「마취간호사」는 누구인가(12상황) | 미국 수술실에서 마취를 맡는 간호사는 CRNA다. 마취제와 보조 약, 수액을 **스스로 골라 투여하고**, 생리 반응과 합병증을 관리하고, 소생술을 시작하고 이끈다(AANA). 캘리포니아는 의사가 마취를 오더하면 감독 없이 투여할 수 있다고 적는다(CA) | **CRNA 12상황은 마취과 의사 8상황과 같은 선으로 판정한다.** 약·수액·기도는 CRNA의 몫이고 순회간호사가 지시할 상대가 아니다. 정본은 같은 사람을 or-induction-airway에서 `CRNA`(2), or-malignant-hyperthermia에서 `마취간호사`(14)로 쓴다 | 원문 확인(AANA·CA) |
| F1-2 | CRNA가 순회간호사에게 에피네프린을 **투여하라고 지시**할 수 있나 | 미국 원문을 찾지 못했다. ANZ는 에피네프린을 주는 사람을 보통 두 번째 마취과 의사, 마취과 전공의, **경험 많은 간호사**로 둔다. AORN 사례에서는 마취과 의사와 CRNA가 주었다 | 판정을 이 답에 걸지 않는다. 「간호사가 투여를 지시하는 말」만 문제로 본다 | **확인 못 함**(미국) / 원문 확인(ANZ) |
| F2 | 등급(12.0·12.1) | 링·메스머 등급을 쓰는 ANZ는 **2등급 = 피부 증상 + 저혈압이나 기관지 경련(중등도)**, **3등급 = 심한 저혈압이나 심한 기관지 경련(생명 위협)**, 4등급 = 심정지로 둔다. NAP6도 2등급에 「심하지 않은 저혈압」, 3등급에 「심한 저혈압」을 둔다(N6-D 표 1). OA도 저혈압을 2등급에 넣는다. 다만 등급 체계마다 경계가 다르고, 저혈압을 모두 4등급으로 둔 분류(2010)도 있다(N6-D) | 12.0은 맞다. **12.1 「저혈압이니 최소 3등급」은 틀리다.** 심한 저혈압이어야 3등급이다 | 원문 확인(ANZ·NAP6) / 요약 확인(OA) |
| F3 | 등급이 에피네프린 용량과 경로를 정하나(12.2) | ANZ: 용량은 등급에 따른다. 1등급은 에피네프린이 필요 없고, 2등급은 적은 정맥 용량(근육 주사도 대안), 3등급은 더 많은 정맥 용량이다. SEM은 등급을 쓰지 않고, 정맥로가 없으면 근육 주사로 둔다 | 용량은 맞다. 경로는 정맥로와 감시 여부가 더 크게 정한다. 오류로 보지는 않는다. **미국 매뉴얼(SEM)에는 등급 단계가 없다** | 원문 확인 |
| F4 | 등급부터 매기고 치료하나(12.3) | N6-M 권고 15: 에피네프린은 아나필락시스가 의심되면 **바로** 준다. 권고 16: 감별 중이라도 치료를 바로 시작한다 | 12.3은 치료를 늦추는 말로 읽힌다 **[안전]**. keyPhrase가 아니므로 2단계에서 고친다. 새 tagline 12가 「등급부터」를 말하지 않게 한다 | 원문 확인 |
| F5 | 흔한 원인(1.0·10.0) | 미국은 항생제(세파졸린)가 가장 흔하고, 유럽 본토·호주·뉴질랜드는 근이완제가 가장 흔했다(FR). NAP6(영국)은 항생제 47%, 근이완제 33%다(N6-C) | 1.0 「top triggers」, 10.0 「a leading cause」는 둘 다 맞다. 순위를 말하지 않는다 | 원문 확인(N6-C) / 요약 확인(FR) |
| F6 | 라텍스가 지금도 흔한 원인인가(1.1) | NAP6에는 라텍스 사례가 **0건**이다(N6-C). OA는 라텍스가 예전보다 덜 흔하다고 적는다. 미국 단일 기관 자료(Cleveland Clinic)에는 18%도 있다. SEM은 지금도 치울 물질 목록에 라텍스를 넣는다 | 「still a common cause」는 지금 추세와 맞지 않는다. 「덜 흔하지만 위험은 남아 있다」가 맞다 | 원문 확인(N6-C·SEM) / 요약 확인(OA) / 검색 요약(Cleveland Clinic) |
| F7 | 라텍스·조영제의 속도(11.1·11.3) | 라텍스·클로르헥시딘·청색 염료는 늦게 시작할 수 있다(N6-C). OA는 라텍스가 노출 뒤 30~60분을 넘겨 나타나는 일이 많다고 적는다. 30분 안에 나타난 보고도 있다(CDC). 조영제의 즉시형 반응은 1시간 안이다. **둘을 직접 견준 자료는 찾지 못했다** | 11.1 `often`은 맞다. 유지한다. 11.3 `much faster`는 2단계에서 본다 | 원문 확인(N6-C) / 요약 확인(OA) / 검색 요약(CDC·조영제) |
| F8 | 이상성 반응의 시기(14.0·14.3) | 메타분석: 중앙값 11시간, 범위 0.2~72시간. 처음에 저혈압이 있었으면 위험이 높다(BI). SEM: 적어도 6시간 감시하고, 심했으면 중환자실에서 12~24시간. ANZ: 가볍거나 빨리 가라앉은 2등급도 최소 6시간. NAP6에는 이상성 반응이 0건이었다(N6-M) | 14.0 「몇 시간 뒤에」와 14.1 「서두르지 말라」는 맞다 | 원문 확인(SEM·ANZ·N6-M) / 요약 확인(BI) |
| F9 | 라인을 통째로 바꾸나(8.1·8.3) | N6-M 권고 20: 콜로이드를 주던 중이면 멈추고 **수액 세트를 교체**한다. SEM: 굵은 정맥로가 제대로 듣는지 확보한다. 주입을 멈추되 정맥로는 유지하라는 간호 자료가 여럿이다 | 바꾸는 것은 수액 세트(튜빙)이고 정맥로는 지킨다. `swap the line`은 정맥로를 빼는 말로도 읽힌다 **[안전]** | 원문 확인(N6-M·SEM) / 검색 요약(간호 자료) |
| F10 | 라텍스 치우기(8.2·11.2) | SEM: 치울 물질에 항생제·근이완제·클로르헥시딘·라텍스·조영제가 모두 있다. AORN: 라텍스가 의심되면 라텍스 도뇨관 같은 노출을 찾아 바로 없앤다 | 간호사의 일이 맞다 | 원문 확인(SEM) / 요약 확인(AORN) |
| F11 | 에피네프린의 반복(16.1) | SEM: 2분마다 좋아질 때까지 용량을 올린다. ANZ: 1~2분마다, 세 번을 넘기면 지속 주입 | `every few minutes`는 맞다. 반복을 정하는 사람은 마취과다 | 원문 확인 |
| F12 | 폐쇄루프(16.2) | ANZ: 오더하는 사람·뽑는 사람·투여하는 사람 사이의 의사소통 실패가 에피네프린 오류의 원인이다. 강도와 경로가 둘씩이라 위험이 크다 | 용량을 되읽고 시각을 적는 것은 간호사가 할 말이다. 지시를 받은 쪽이 되읽는다 | 원문 확인 |
| F13 | 글루카곤(19.1) | N6-M 권고 22와 ANZ: 베타차단제를 쓰는 환자는 글루카곤을 고려한다. OA도 같다 | 사실은 맞다. 약을 고르는 것은 마취과의 몫이다 | 원문 확인(ANZ·NAP6) / 요약 확인(OA) |
| F14 | 압박을 시작하는 때(17.0·17.3) | **SEM·ANZ·N6-M이 모두 같다. 맥박이 없거나 수축기 혈압이 50 미만이면 압박을 시작한다.** ANZ는 마취된 환자에게서 맥박을 손으로 짚는 것은 믿기 어렵다고 적는다 | 17.3 「맥박이 사라지면 시작」은 늦다 **[안전]**(2단계). 17.0은 「준비」까지만 말해 오류는 아니지만 단점이 있다 | 원문 확인 |
| F15 | 산소 100%(5.0·15.1) | SEM·ANZ 카드: 100% 산소. 산소 농도는 마취기에서 마취 제공자가 정한다 | 사실은 맞다. 지시의 주체가 문제다 | 원문 확인 |
| F16 | 호기말 이산화탄소(3.1) | 낮은 호기말 이산화탄소는 심한 반응을 가려내는 데 도움이 된다(후향 연구). NAP6에서 첫 징후였던 비율은 2.3%, 경과 중에는 32.7%다(N6-C) | 볼 항목으로 맞다. 「가장 먼저 오는 징후」라고 가르치지는 않는다 | 원문 확인(N6-C) / 검색 요약(후향 연구) |
| F17 | 피부가 첫 단서인가(4.2) | NAP6: 첫 징후는 저혈압 46%, 기관지 경련·높은 기도압 18%다. **발진은 첫 징후인 일이 드물고**, 경과 중에는 56%에서 보였다. 수술포에 가려 놓치기도 하고, 가장 심한 환자에게서 특히 드물다(N6-C). ANZ: 심한 반응에서는 소생 뒤에야 피부 징후가 나타나기도 한다. SEM도 피부 소견이 없을 수 있다고 적는다. AORN 글은 피부 부종과 피부 변화를 이른 징후로 든다 | `can be`라 오류는 아니다. 단점을 적어 유지한다. why에서 「피부가 깨끗해도 아나필락시스일 수 있다」를 밝힌다 | 원문 확인 / 요약 확인(AORN) |
| F18 | 간호사가 등급 카드를 읽나(12) | ANZ: 카드를 읽는 사람은 간호사도 할 수 있고, 줄이거나 건너뛰지 않고 읽는다. SEM도 큰 소리로 읽는 역할(reader)을 둔다 | 12.0~12.2는 **카드를 읽어 주는 말**로 살릴 수 있다 | 원문 확인 |
| F19 | 순회간호사가 위기에서 하는 일 | AORN: 도움을 더 부를지 묻기, 수술포를 걷어 가슴이 보이게 하기, 응급 카트 가져오기, 활력과 피부를 계속 보기 | 4.1·15.2·17·18.1은 간호사 사이에 할 수 있는 말이다 | 요약 확인 |
| F20 | 마취 테크가 하는 일(5) | 마취기 점검을 하고, 기도 처치와 어려운 기도 상황을 돕는다. **마취 제공자의 지시를 받아** 일한다(ASATT) | 5의 상대로 쓸 수 있다. 순회간호사가 시키는 꼴이 되므로 tagline에 마취과가 보냈다고 밝힌다 | 원문 확인 |
| F21 | `pressure lines`(13.2) | SEM 저혈압 쪽은 정맥 수액을 `pressure bag`(가압백)으로 빠르게 넣으라고 적는다. `pressure line`이 같은 뜻으로 쓰이는지, 동맥관 감시 줄만 뜻하는지는 확인하지 못했다 | `pressure bag`이 분명한 말이다. 지금 문장을 오류로 단정하지는 않는다 | 원문 확인(`pressure bag`) / **확인 못 함**(`pressure line`) |
| F22 | 수술 전 항생제를 누가 거는가(8·9·K6) | 찾아 둔 자료에 없다 | seed 8은 누가 걸었는지 말하지 않는다. seed 9와 K6은 간호사가 맡았다는 전제에 서므로 단점으로 적었다 | **확인 못 함** |
| F23 | 유도 전에 에피네프린을 미리 뽑아 두는가(2.1) | 찾아 둔 자료에 없다 | 상대가 요청하는 장면으로 두고 단점으로 적었다 | **확인 못 함** |
| F24 | 조영제 즉시형 반응이 시작되는 때(11.3) | 투여 뒤 1시간 안을 즉시형으로 본다. 약 70%가 5분 안에, 생명을 위협하는 반응은 거의 모두 20분 안에 시작한다는 총설이 검색에 나왔다(후보 https://pmc.ncbi.nlm.nih.gov/articles/PMC9138609 · https://pmc.ncbi.nlm.nih.gov/articles/PMC6537532, 어느 글의 문장인지는 가리지 못했다). ESUR 2025 지침(https://link.springer.com/article/10.1007/s00330-025-11675-1)도 1시간으로 둔다. Merck 매뉴얼에는 시각이 없다 | 「빠를 수 있다」는 뒷받침되지만 「라텍스보다 훨씬 빠르다」를 말한 자료는 없다. 수치를 문장이나 why에 쓰지 않는다 | 검색 요약(**원문 미확인**) / 요약 확인(Merck) |
| F9-2 | 항생제를 멈춘 뒤 줄과 정맥로(8.1·8.3) | American Nurse의 주입 반응 글은 2등급에서 약이 든 줄을 완전히 분리하고 **정맥로를 유지하라**고 적는다(https://www.myamericannurse.com/hypersensitivity-infusion-reaction-management/). 새 수액 세트로 바꾸라는 말은 없다. Johns Hopkins 간호 글도 주입을 멈추고 정맥로를 유지하라고 한다(https://nursing.jhu.edu/magazine/articles/2011/04/acute-hypersensitivity-reactions-what-nurses-need-to-know, 접속이 막혀 검색 요약만). **NAP6 권고 20의 세트 교체는 콜로이드를 주던 중일 때로 한정된다** | 「정맥로는 지킨다」는 분명하다. 「세트를 바꾼다」는 방향이 같지만 항생제에 대한 지침 원문은 없다(§10) | 요약 확인(American Nurse) / 검색 요약(JHU) / 원문 확인(N6-M) |

**한계:** 등급과 용량, 글루카곤의 근거는 영국·호주·뉴질랜드 지침이다. 직접 읽은 미국 임상 원문은 SEM 하나다. AAAAI·ACAAI 실무 지침과 ASA 문서의 본문은 읽지 않았다.

**2단계로 넘긴 사실**(keyPhrase 아님, §5-1에서 판정했다): 12.3(F4), 17.3(F14), 8.3 `Switch to a fresh IV line`(F9), 16.3·19.3·19.4·7.4(약을 정하는 말), 11.3(F7), 14.4(감시 시간), 9.4(원인 단정), 6.4(아나필락시스로 보는 말), 3.3 `Tell me`의 상대.

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 3 | 소리·철자가 닮은 말로 골랐다. **뜻이 가까워 정답이 둘이 되는 오답이 둘**이다(onset `outset`, sign `symptom`). 약이 아닌 말(NMBA `MRSA`)과 쓰이지 않는 약 이름(norepi `neostig`)이 하나씩 있다. **품사가 다른 오답이 37단어**에 있다(§7) |
| 2 distractorsKo·다른 뜻 | 4 | 길이 위반과 같은 ko는 0이다. 문장 ko와 어긋난 단어 ko가 셋이다(iv `정맥주사`, anesthesia `마취(과)`, drive `결정하다`). `일시적인`이 네 단어, `마지막의`가 세 단어에 되풀이된다 |
| 3 cue | 4 | 정답 영어가 드러난 cue는 없다. ko를 되풀이한 cue가 5개다(liter·second·figure·set·likely) |
| 4 chips·decoyChips | 3 | 다른 경로로 정답을 만드는 조합은 없다. **불쾌한 조각이 셋이다**(chart `shart`, check `chick`, push `pus`). 검사기 목록에는 셋 다 없다 |
| 5 뉘앙스 사실 | 3 | **slider 17 why가 맥박이 약하면 「계속 확인해요」라고 해 압박을 미루게 가르친다 [안전].** 나머지 62장에서는 틀린 사실을 찾지 못했다 |
| 6 뉘앙스 설계 | 3 | 위치 분포는 셋 다 7/7/7로 좋다. **context 21장이 모두 이름표만 보고 풀린다**(14장은 환자·보호자, 7장은 「위기 중」 같은 꾸밈말). swap 14가 slider 14와 정답이 같다. 새 상대와 거꾸로인 청자가 셋이다(slider 1·swap 10·swap 20) |
| 7 결정 11 | 4 | 변경 36건은 모두 타당하고 목록 누락은 0이다(§5-3). 빠진 태그가 셋 있다(1.3 fast, 2.1 draw, 6.4 fit) |

**문장·order 요약.** 비KP 42문장 가운데 **13문장의 en을 바꾼다**(CRITICAL 2 · HIGH 5 · MEDIUM 6). why는 그 밖에 24문장을 고친다(1문장은 교체 단계). order는 **21장 모두 새 tagline·상대와 부딪힌다**. 10만 첫 줄이 답이 된다.

---

## 2. 사실 오류·심각한 문제

1. **17.3 `Start chest compressions if the pulse disappears.` [안전]** 맥박이 사라져야 압박을 시작한다고 가르친다. 지침 셋은 맥박이 있어도 수축기 혈압이 50 미만이면 시작한다(F14). → S10
2. **slider 17 why와 order 17 넷째 줄 [안전]** 같은 오류를 되풀이한다(「계속 확인해요」, `ready to compress if her pulse goes`). 17.3만 고치면 두 곳이 반대로 가르친다. → N1, §5-5
3. **12.3 `Let's grade this reaction before we treat it.` [안전]** 등급을 매기느라 치료를 늦춘다. 의심되면 바로 치료한다(F4). → S7
4. **8.3 `Switch to a fresh IV line immediately.`와 order 8의 `fresh line` [안전]** 정맥로를 빼는 말로 들린다. 바꾸는 것은 수액 세트다(F9). → S3, §5-5
5. **order 7·14·20의 첫 줄 [안전]** 새 tagline의 물음에 거꾸로 답한다. 「괜찮아요?」에 `Yes`, 「퇴실 서류를 시작해도 돼요?」에 `Agreed`, 「PACU에 자리를 부탁할까요?」에 `Sure`다. → §5-5
6. **7.4·16.3·19.3·19.4 [범위]** 간호사가 약을 정하거나 투여를 지시한다. → S2·S8·S12·S13
7. **11.3 `Contrast reactions usually happen much faster.` [사실]** 라텍스와 견준 근거를 찾지 못했다(F7·F24). → S6
8. **8.1의 새 en `… swap the IV tubing.`(결정 1)은 근거가 1단계에 적은 것보다 약하다. [사실]** 요청서는 NAP6 원문을 근거로 들었는데, 다시 보니 그 권고(20)의 수액 세트 교체는 **콜로이드를 주던 중일 때**로 한정된다. 항생제에 대해 세트를 바꾸라고 정한 지침 원문은 찾지 못했다. 「약이 든 줄을 분리하고 정맥로는 지킨다」는 간호 자료로 뒷받침된다. 틀린 말은 아니어서 en을 바꾸자고 하지 않는다. why에 「지침이 정한 단계」라고 쓰지 않는다(F9·F9-2, §10).
9. **17.0·4.2·15.2는 유지하되 why를 반드시 고친다.** 완결된 문구와 order 값은 §5-4 첫 표와 §5-5에 있다.

---

## 3. 고칠 것 — 단어

187단어(base 196에서 9개 삭제)의 뜻·품사·ko·ipa·chunks·오답·예문·exKo·태그를 모두 봤다. 아래 값을 넣은 상태로 `check_word_v45`를 돌려 지적 0건을 확인했다.

| 번호 | 심각도 | 단어 | 필드: 지금 → 새 값 | 이유 |
|---|---|---|---|---|
| W1 | HIGH | chart | decoyChips: shart · cart → **chert · cart** | `shart`는 비속어 |
| W2 | MEDIUM | check | decoyChips: chek · chick → **chek · chack** | `chick`은 여성을 낮춰 부르는 속어 |
| W3 | MEDIUM | onset | distractorsEn: outset · offset → **upset · offset** | `outset`은 「시작」이라 뜻이 겹친다 |
| W4 | MEDIUM | sign | distractorsEn: symptom · sigh → **design · sigh** | `symptom`은 「징후」로도 옮겨 정답 둘 |
| W5 | MEDIUM | IV | ko: 정맥주사 → **정맥 라인**<br>distractorsKo: 근육 주사 · 피하 주사 → **동맥 라인 · 배액 라인**<br>cue: 혈관에 직접 들어가는 길을 줄여 부르는 말 → **수액과 약이 들어가게 팔 혈관에 넣어 둔 관을 줄여 부르는 말** | 문장 8.3·13.0의 ko가 「정맥 라인」이고, 바꾸는 것(수액 세트)과 지키는 것(정맥 라인)을 가르치는 상황이다 |
| W6 | MEDIUM | drive | ko: 결정하다 → **좌우하다**<br>cue: 무엇이 결정 방향을 끌고 갈 때 → **하나가 다른 것을 이끌어 달라지게 할 때** | 12.2 새 ko·why와 맞춘다. 「결정하다」는 등급이 정한다고 들린다 |
| W7 | MEDIUM | anesthesia | ko: 마취(과) → **마취과**<br>distractorsKo: 진통(과) · 회복(실) → **영상의학과 · 회복실** | 새 문장(7.4·15.0·15.1·17.2·20.1)에서 모두 부서다. `진통(과)`는 없는 말 |
| W8 | LOW | set | ko: (장비를) 차려 두다 → **(장비를) 갖춰 두다**<br>cue: 장비를 바로 쓸 수 있게 차려 둘 때 → **장비를 바로 쓸 수 있게 해 둘 때** | 「차려 두다」는 상차림처럼 들리고 cue가 ko를 되풀이한다 |
| W9 | LOW | trip | ko: 이송 여정 → **이동(이송)**<br>distractorsKo: 대기 시간 · 체류 기간 → **대기(시간) · 체류(기간)** | 「이송 여정」이 어색하다. 20.2 새 ko와 맞춘다 |
| W10 | LOW | timing | ko: 시간 관계 → **시점**<br>distractorsKo: 용량 관계 · 온도 변화 → **용량 · 경로** | 9.0 새 ko 「시점을 보면」과 맞춘다 |
| W11 | LOW | norepi | distractorsEn: neostig · naloxone → **nitro · naloxone** | `neostig`는 쓰이는 약 이름이 아니다(글자 조각이 아니라 뜻을 고르는 보기라 실재하는 말이어야 한다) |
| W12 | LOW | NMBA | distractorsEn: NSAID · MRSA → **NSAID · MAOI** | `MRSA`는 약이 아니라 균 |
| W13 | LOW | liter | distractorsKo: 밀리그램 · 데시벨 → **그램 · 미터**<br>cue: 천 밀리리터를 묶은 부피 단위 → **큰 수액 백 하나에 흔히 드는 양의 단위** | cue의 「밀리리터」에 답이 들어 있고 「데시벨」은 장면 밖 |
| W14 | LOW | reaction | distractorsKo: 감염 · 증상 → **감염 · 예방** | 「증상」도 cue(몸이 보인 것)에 맞는다 |
| W15 | LOW | alongside | distractorsEn: outside · alongshore → **outside · inside** | `alongshore`는 거의 쓰이지 않는 말 |
| W16 | LOW | push | decoyChips: pash · pus → **pash · posh** | `pus`(고름)는 학습 화면에 어울리지 않는다 |
| W17 | LOW | second | cue: 순서상 두 번째 → **첫 것 바로 다음에 오는** | cue가 ko를 되풀이 |
| W18 | LOW | figure | cue: 따져서 알아낼 때 → **이것저것 따져서 답을 찾을 때** | cue가 ko를 되풀이 |
| W19 | LOW | likely | cue: 그럴 가능성이 높아 보일 때 → **확실하지는 않지만 그럴 것 같을 때** | cue가 ko를 되풀이 |

**기록만 하는 것.** ipa에 영국식 `ɒ`(19단어)와 미국식 `ɑː`가 섞여 있다. base부터 그런 값이라 이번에 고치지 않는다. 태그 `기록·시점`의 discharge·transport, `응급 장비`의 drape·bedside는 뜻과 조금 멀다. dK `일시적인`(sudden·abnormal·life-threatening·refractory)과 `마지막의`(first·second·leading)가 되풀이된다. wave `파동`은 14.0의 새 ko(「다시 올 수 있어요」)에 그대로 나오지 않지만 단어 뜻으로는 맞다.

**예문과 exKo — 수정 단계.** 문장을 고치면 그 문장을 예문으로 쓰는 카드도 새 en·ko로 맞춘다.
- en이 바뀌어 `example`과 `exKo`를 모두 바꾸는 카드: 6.4 pattern · 7.4 bronchodilator, anesthesia · 8.3 switch · 9.3 write, begin · 9.4 likely · 12.3 treat · 16.3 react · 17.3 chest, disappear · 18.4 plan · 19.3 low
- `exKo`만 바꾸는 카드: 0.0 read, induction · 0.2 flag · 2.0 epi, need, fast · 2.1 syringe, label · 3.4 abnormal, reading, report, immediately · 7.2 bronchospasm, escalate · 8.2 remove, contact · 9.0 timing, point · 10.1 onset, fit, picture · 12.2 grade, drive, route · 14.0 wave, hit, later · 14.2 bedside, stay · 14.3 biphasic, happen · 20.2 bring, transport, trip
- 2.2의 새 ko 「응급 카트」는 cart 카드의 지금 `exKo`와 이미 같다.

교체 단계에서 바꾸는 카드는 §11에 따로 적었다.

---

## 4. 고칠 것 — 뉘앙스

아래 값을 모두 넣은 상태로 `check_nuance`를 돌려 지적 0건이다. slider·context·swap의 정답 위치는 7/7/7 그대로다.

### 4-1. slider·swap (pair 없음)

| 번호 | 심각도 | 카드·필드 | 지금 | 새 값 | 이유 |
|---|---|---|---|---|---|
| N1 | HIGH | slider 17 why | 약하게 잡히는 것과 안 잡히는 것은 대응이 달라져요. 느낀 그대로 말하고 계속 확인해요. | **느낀 그대로 바로 말해야 마취과가 혈압과 함께 판단해요. 맥이 약하게 남아 있어도 마취과가 부르면 바로 압박을 시작해요.** | **[안전]** 「약하게 잡히는 것과 안 잡히는 것은 대응이 달라져요 … 계속 확인해요」가 압박을 미루게 한다(F14). 17.0·17.3과 반대로 가르친다 |
| N2 | MEDIUM | slider 1 cue | 순회간호사 → 마취간호사: 아직 아무 반응이 없어요. 방금 준 약이 반응을 일으킬 가능성을 말할 때, 얼마나 단정할까요? | **순회간호사 → 신규 간호사: 아직 아무 반응이 없어요. 방금 들어간 약이 반응을 일으킬 가능성을 말할 때, 얼마나 단정할까요?** | 마취간호사에게 마취 약의 원인 가능성을 설명하는 꼴이다. 새 상대가 신규이므로 청자를 바꾸면 자연스럽다 |
| N3 | MEDIUM | swap 10 who | 마취과 의사에게 · 투여 약 확인 | **기록을 맡은 신규 간호사에게 · 투여 약 확인** | 약을 준 사람에게 약 이름을 알려 준다. 새 상대가 신규이고 order 10에서 기록을 맡긴다 |
| N4 | MEDIUM | swap 20 who | 마취간호사에게 · 이송 전 확인 | **동료 간호사에게 · 이송 준비** | 마취간호사가 더 잘 아는 감시 수준을 간호사가 정해 주는 꼴이다. 새 상대가 동료다 |
| N5 | MEDIUM | swap 20 why | 이송 계획에서는 필요한 감시 수준을 분명하고 정중한 말로 해요. | **어디서 얼마나 지켜봐야 하는지 분명히 말해야 자리와 장비가 맞게 준비돼요.** | 문장에 `please`도 없고 「정중한 말」과 상관이 없다. 누구에게 왜 필요한지로 고친다 |
| N6 | LOW | swap 1 who | 마취간호사에게 · 약이 들어가는 순간 | **팀에게 · 항생제가 들어가는 순간** | 수술 전 항생제는 마취 쪽이 주는 곳도 있어 그 사람에게 알리는 꼴이 된다(F22, 확인 못 함). `팀에게`면 누가 주든 맞다 |
| N7 | LOW | slider 7 why | 확실하지 않은 소리는 확실하지 않다고 말해야 의사가 직접 들어 확인해요. 기관지 경련이라는 판단은 앞서가요. | **확실하지 않은 소리는 확실하지 않다고 말해야 의사가 직접 들어 확인해요. 기관지 경련이라고 단정하는 것은 앞서가요.** | KP 7.2가 `looks like bronchospasm`이라고 한다. 「판단은 앞서가요」면 7.2도 틀린 말이 된다. 단정만 짚는다 |
| N8 | LOW | slider 11 cue | 순회간호사 → 수술 팀원: 라텍스 반응이 의심되는데 한 팀원이 아직 라텍스 장갑을 끼고 수술 부위 곁에 있어요. | **순회간호사 → 수술 팀원: 라텍스 반응이 의심되는데 한 팀원이 아직 라텍스 장갑을 끼고 수술 부위 곁에 있어요. 얼마나 분명하게 말할까요?** | 물음이 없어 무엇을 고르는지 흐리다 |
| N9 | LOW | slider 12 cue | 순회간호사 → 마취간호사: 등급을 매기려 해요. 근거가 될 소견을 얼마나 구체적으로 말할까요? | **순회간호사 → 마취간호사: 마취간호사가 등급을 정하려고 본 것을 물어요. 소견을 얼마나 구체적으로 말할까요?** | 등급을 매기는 사람이 간호사로 읽힌다. 새 tagline 12는 마취간호사가 등급을 묻는 장면이다 |
| N10 | LOW | swap 12 ko | 등급 판단에는 피부 변화와 저혈압이 있어요. | **등급을 정할 소견은 피부 변화와 저혈압이에요.** | 직역투이고 `For the grading`의 뜻(등급을 정할 근거)이 흐리다 |
| N11 | LOW | slider 14 cue | 순회간호사 → PACU 간호사: 환자는 지금 좋아 보여요. 수술실에서 있었던 일을 얼마나 구체적으로 넘길까요? | **순회간호사 → 신규 회복실간호사: 환자는 지금 좋아 보여요. 수술실에서 있었던 일을 얼마나 구체적으로 넘길까요?** | 새 상대 이름과 맞춘다 |
| N12 | LOW | slider 15 cue | 순회간호사 → 방 밖 동료: 아나필락시스 쇼크가 선언됐고 손이 더 필요해요. | **순회간호사 → 방 밖 동료: 아나필락시스 쇼크가 선언됐고 손이 더 필요해요. 얼마나 급하게 부를까요?** | 물음이 없다 |
| N13 | LOW | slider 18 cue | 순회간호사 → 마취과 의사: 입술과 혀가 빠르게 붓고 목소리가 거의 안 나와요. | **순회간호사 → 마취과 의사: 입술과 혀가 빠르게 붓고 목소리가 거의 안 나와요. 얼마나 급하게 알릴까요?** | 물음이 없다 |
| N14 | MEDIUM | swap 14 전체 | 정답 `had anaphylaxis` | 아래 | slider 14와 묻는 것·정답이 같다. 14.1의 단점(누가 정하나)을 여기서 채운다 |
| N15 | LOW | swap 15 options·answer·notes·ko | `Jenny` · 「Jenny 선생님, 도움을 더 불러 주세요!」 | options `Somebody` · `Steven` · `Anybody`, answer `Steven`, notes의 `Jenny` 키를 `Steven`으로(글은 그대로), ko 「Steven 선생님, 도움을 더 불러 주세요!」 | 이 상황의 상대 이름이 Steven이다. 상대에게 말하면서 다른 이름을 부르지 않게 한다 |

**N14의 새 값(swap 14)**

- words: w-discharge
- who: 신규 회복실간호사에게 · 퇴실 시점
- before: `Discharge waits until ` + `she feels like leaving` + `.`
- options: `she feels like leaving` · `anesthesia clears her` · `the paperwork is done` — answer `anesthesia clears her`(가운데 자리 그대로)
- notes: `she feels like leaving` 「지금 괜찮은 느낌만으로는 다시 올 수 있는 반응을 막지 못해요.」 · `anesthesia clears her` 「누가 정하는지가 분명해서 신규 간호사가 혼자 앞서가지 않아요.」 · `the paperwork is done` 「서류가 끝난 것과 환자가 안전한 것은 달라요.」
- why: 좋아 보여도 퇴실 시점은 환자의 느낌이나 서류가 아니라 병원 기준과 마취과 지시로 정해요.
- ko: 마취과가 괜찮다고 해야 퇴실할 수 있어요.

### 4-2. context

| 번호 | 심각도 | 장면·필드 | 지금 | 새 값 | 이유 |
|---|---|---|---|---|---|
| C2 | LOW | context 2 「팀에게」 en | The epi is on the anesthesia cart. | **The epi is in the top drawer of the code cart.** | swap 2·order 2·KP 2.2는 에피가 응급 카트에 있다고 한다. 여기만 마취 카트다 |
| C3 | LOW | context 5 「동료 간호사에게」 who | 동료 간호사에게 | **마취 테크에게** | 호흡 회로를 가져오는 사람은 새 상대(마취 테크)다 |
| C4 | LOW | context 14 「PACU 간호사에게」 who | PACU 간호사에게 | **신규 회복실간호사에게** | 새 상대 이름과 맞춘다 |
| C5 | LOW | context 16 「투여 순간 마취간호사에게」 fix | Closed-loop: I heard epi. | **Closed-loop: say the dose and I'll repeat it.** | `I heard epi`에는 용량이 없어 되말하기가 되지 않는다(F12) |
| C6 | LOW | context 18 「동료 간호사에게」 who | 동료 간호사에게 | **마취 테크에게** | 어려운 기도 카트를 가져오는 사람은 새 상대(마취 테크)다 |

**C1 (MEDIUM) 이름표가 답을 드러낸다.** 21장 모두 이름표만 보고 어색한 장면을 고를 수 있다. 14장은 환자·보호자가 답이고, 나머지 7장은 「위기 중」·「직전」 같은 꾸밈말이 붙은 장면이 답이다. 다음 7장의 `who`에서 꾸밈말을 뺀다. 그러면 「환자·보호자가 답」인 규칙도 7장에서 깨진다. 16은 다른 두 장면도 `시작 전 팀에게` → `팀에게`, `신규 간호사 교육` → `신규 간호사에게`로 맞춘다.

| 상황 | 지금 who | 새 who |
|---|---|---|
| 8 | 위기 중 마취간호사에게 | **마취간호사에게** |
| 15 | 쇼크 대응 중 동료 간호사에게 | **동료 간호사에게** |
| 16 | 투여 순간 마취간호사에게 | **마취간호사에게** |
| 17 | 압박 직전 마취과 의사에게 | **마취과 의사에게** |
| 18 | 기도 응급 중 마취과 의사에게 | **마취과 의사에게** |
| 19 | 쇼크 대응 중 동료 간호사에게 | **동료 간호사에게** |
| 20 | 이송 직전 동료 간호사에게 | **동료 간호사에게** |

- 14장의 환자·보호자 쏠림은 묶음 14(or-induction-airway 21장 가운데 15장)와 정본 여러 주제에도 있다. 이 주제만 고치지 않고 기록한다.
- (약) 이 7장은 낱말의 정의를 늘어놓는 말이라 쉽게 골라진다. 묶음 14 C1~C3과 같은 성격이다. 값은 바꾸지 않았다.
- 세 장면에 `word`가 모두 있는 것은 21/21장이다.

### 4-3. 새 상대와 청자 — 63장 판정

묶음 14의 원칙을 따랐다. 청자가 새 sub와 달라도 같은 장면 안의 사람이면 둔다. 마취과와 말하는 상황이 20개에서 8개로 줄어, 마취과에 보고하는 연습은 뉘앙스가 채운다.

| 판정 | 카드 |
|---|---|
| **바꾼다**(마취과에 하면 거꾸로인 말) | slider 1(기초 지식 설명) · swap 10(약을 준 사람에게 약 이름) · swap 20(감시 수준 정해 주기) · swap 1(누가 주는지 모름, LOW) |
| **이름만 맞춘다** | slider 14 · swap 14 · context 5·14·18 |
| **둔다 — 본 것·한 일을 마취과에 보고하는 말** | slider 3·4·5·7·8·10·13·17·18·20, swap 3·4·5·7·8·13·17·18 |
| **둔다 — 상대가 그대로인 상황** | slider 0·2·6·9·12·16·19, swap 2·6·9·11·12·16·19 |
| **둔다 — 청자가 이미 동료·팀원·환자** | slider 11·15, swap 0·15 |

새 tagline 때문에 정답이 둘이 되는 뉘앙스는 없다. keyPhrase와 반대로 가르치는 카드는 slider 17(17.0·17.3)과 slider 7 why(7.2)이고 둘 다 위에서 고쳤다. 내용이 겹치는 짝은 slider 9·swap 9(시간 관계), slider 19·swap 19(에피 뒤 저혈압)다. 묻는 방식이 달라 그대로 둔다.

### 4-4. 저작자 질문 — slider의 축

앱은 물음을 「이 말에 맞는 세기는?」, 양 끝을 「약함·완곡 ↔ 강함·직설」로 고정해 보여 준다(`mobile/src/i18n/catalog/ko.ts`). 이 이름표 아래에서 읽히는지로 판정했다.

| slider | 저작자의 축 | 판정 |
|---|---|---|
| 11 | 분명함 | **맞다.** 막연한 암시에서 직접 요청으로 가므로 「완곡 ↔ 직설」 그대로다. cue에 물음만 더한다(N8) |
| 14 | 구체성 | **맞다.** 막연한 말에서 이름과 시각을 대는 말로 가서 「완곡 ↔ 직설」로 읽힌다 |
| 8 | 진행 정도 | **둘 수 있다(약).** 이름표에 「진행」은 없다. 다만 「봤다 → 치우는 중 → 다 치웠다」는 주장이 강해지는 순서와 같고, cue가 「진행 상태를 맞게 말하려면?」이라고 묻는다. 5·13도 같은 꼴이다 |
| 9 | 확신의 정도, 약한 칸이 정답 | **맞다.** 확실한 것은 순서뿐이고 원인은 확정되지 않았다. 정답이 늘 가운데나 강한 칸이 아니라는 점에서도 좋다 |

---

## 5. 고칠 것 — 문장·ko·why·order

**적용 단계.** 이 절의 값은 따로 적지 않으면 **수정 단계**(옛 keyPhrase가 있는 `or-anaphylaxis.yaml`)에 넣는다. 「교체 단계」라고 적은 값은 새 KP en과 함께 넣어야 맞는다. 두 상태를 모두 메모리에서 만들어 확인했다(`_reviewA_or-anaphylaxis_alt2.py` → `.txt`).

### 5-1. 비KP 문장 — en을 바꾸는 13문장

chunks는 V5·V8·V9와 words(V2)를 통과했다. goal 번호는 그대로다. en이 바뀌면 그 문장의 distractorsKo·blank·decoy·tag·icon은 검토 B의 몫이다(§12에 자리 상태를 적었다).

**S1. 6.4 — MEDIUM** · `until proven otherwise`는 진단하고 치료하는 사람의 방침이다. 뉘앙스 6도 이 말을 의료진의 판단 방식이라고 가르친다. 관찰은 두고 할 일을 묻는다.

- 옛 en: `This pattern fits early anaphylaxis until proven otherwise.` · 옛 ko: 달리 밝혀지기 전까지는 이 양상이 초기 아나필락시스에 들어맞아요.
- **새 en:** `This pattern fits early anaphylaxis — should I get the epi?`
- chunks: `This pattern fits` / `early anaphylaxis` / `— should I` / `get the epi` / `?`
- words: w-pattern, w-fit, w-anaphylaxis, w-early, w-epi (더함: w-fit, w-epi) · goal 1
- **새 ko:** 이 양상은 초기 아나필락시스와 맞아요, 에피를 가져올까요?
- **새 why:** fits로 본 것이 어디에 맞는지만 말하고, 할 일은 should I로 물어요. 판단은 마취과에 남기면서 준비는 늦추지 않아요.

**S2. 7.4 — HIGH** · **[범위]** 간호사가 약을 정하고, 마취과 의사 앞에서 `call anesthesia`라고 한다. 새 상대는 방 밖의 선임 순회간호사라 `anesthesia`는 이제 맞다. 약을 마취과의 요청으로 전하고, 새 goal 7-2 「도움을 더 부른다」에 맞춘다.

- 옛 en: `Let's give a bronchodilator and call anesthesia.` · 옛 ko: 기관지 확장제를 주고 마취과에 알립시다.
- **새 en:** `Anesthesia wants a bronchodilator — can you bring one in?`
- chunks: `Anesthesia wants` / `a bronchodilator` / `— can you` / `bring one in` / `?`
- words: w-anesthesia, w-bronchodilator, w-bring (뺌: w-give, w-call) (더함: w-bring) · goal 2
- **새 ko:** 마취과가 기관지 확장제를 달라고 해요. 하나 가져다주시겠어요?
- **새 why:** 누가 무엇을 찾는지 먼저 말하면 동료가 되묻지 않고 움직여요. 어떤 약을 쓸지는 마취과가 정하고, 간호사는 그 요청을 전해요.

**S3. 8.3 — HIGH** · **[안전]** `a fresh IV line`은 정맥로를 새로 잡으라는 말로 들린다. 지키는 것은 정맥로, 바꾸는 것은 수액 세트다(F9). 새 8.1이 「교체」를 말하므로 이 문장은 「지킨다」를 앞에 둬 겹치지 않게 했다.

- 옛 en: `Switch to a fresh IV line immediately.` · 옛 ko: 즉시 새 정맥 라인으로 바꾸세요.
- **새 en:** `Leave her IV line in, and switch only the tubing.`
- chunks: `Leave` / `her IV line in` / `, and switch` / `only the tubing` / `.`
- words: w-switch, w-iv, w-line (뺌: w-immediately) · goal 1
- **새 ko:** 정맥 라인은 그대로 두고 수액 세트만 바꾸세요.
- **새 why:** 바꾸는 것은 약이 남아 있는 수액 세트예요. 정맥로까지 빼면 에피와 수액이 들어갈 길을 잃어요.

**S4. 9.3 — MEDIUM** · 의사에게 받아 적으라고 시킨다. 기록은 간호사의 일이다. 새 9.1 `I'm … noting`과 같은 꼴로 맞춘다.

- 옛 en: `Write down exactly when the reaction began.` · 옛 ko: 반응이 정확히 언제 시작됐는지 적어 두세요.
- **새 en:** `I'm writing down exactly when the reaction began.`
- chunks: `I'm writing down` / `exactly when` / `the reaction began` / `.`
- words: w-write, w-reaction, w-begin · goal 1
- **새 ko:** 반응이 정확히 언제 시작됐는지 적고 있어요.
- **새 why:** exactly when으로 대략이 아니라 정확한 시각을 남긴다고 알려요. 적는 사람이 있으면 의사는 치료에 집중할 수 있어요.

**S5. 9.4 — MEDIUM** · 원인을 단정한다. slider 9 why 「원인 판단은 의사가 하고」, 9.0 `points to`와 반대다.

- 옛 en: `This antibiotic is the most likely cause.` · 옛 ko: 이 항생제가 가장 유력한 원인이에요.
- **새 en:** `Do you think this antibiotic is the most likely cause?`
- chunks: `Do you think` / `this antibiotic` / `is the most likely` / `cause` / `?`
- words: w-antibiotic, w-likely, w-cause · goal 1
- **새 ko:** 이 항생제가 가장 유력한 원인이라고 보세요?
- **새 why:** Do you think로 원인 판단을 의사에게 물어요. 간호사는 시간 관계를 알리고, 확정은 나중 평가에서 해요.

**S6. 11.3 — MEDIUM** · **[사실]** `usually … much faster`는 라텍스와 견준 말인데 직접 비교한 자료를 찾지 못했다(F7·F24). 의사에게 약리 지식을 말하는 꼴이기도 하다. 묻는 말로 바꾸면 둘 다 풀린다.

- 옛 en: `Contrast reactions usually happen much faster.` · 옛 ko: 조영제 반응은 대개 훨씬 빠르게 일어나요.
- **새 en:** `Can a contrast reaction happen this fast?`
- chunks: `Can` / `a contrast reaction` / `happen` / `this fast` / `?`
- words: w-contrast, w-reaction, w-happen, w-fast · goal 1
- **새 ko:** 조영제 반응이 이렇게 빨리 일어나기도 하나요?
- **새 why:** Can…?으로 단정하지 않고 의사에게 물어요. 빠르기만으로 라텍스와 가려낼 수는 없어서 노출 시각도 함께 봐요.

**S7. 12.3 — CRITICAL** · **[안전]** 등급부터 매기고 치료하자는 말이다. 의심되면 바로 치료한다(F4). 새 tagline 12(카드의 등급을 읽어 달라)와 맞게, 읽는 일과 치료가 함께 가는 말로 바꾼다.

- 옛 en: `Let's grade this reaction before we treat it.` · 옛 ko: 치료하기 전에 이 반응의 등급을 매겨요.
- **새 en:** `I'll keep reading the grades while you treat the reaction.`
- chunks: `I'll keep reading` / `the grades` / `while you treat` / `the reaction` / `.`
- words: w-grade, w-reaction, w-treat · goal 1
- **새 ko:** 치료하시는 동안 등급을 계속 읽을게요.
- **새 why:** while you treat으로 읽는 일과 치료가 동시에 간다고 말해요. 아나필락시스가 의심되면 등급이 정해지기 전이라도 치료를 시작해요.

**S8. 16.3 — HIGH** · **[범위]** 마취간호사에게 재투여를 지시한다(F1). 새 16.1이 이미 `Do you want to repeat…?`이므로 묻는 말을 또 쓰지 않고 본 것을 알리는 말로 바꿨다.

- 옛 en: `Give another dose if she's still reacting.` · 옛 ko: 여전히 반응 중이면 한 번 더 투여하세요.
- **새 en:** `She's still reacting after that last dose.`
- chunks: `She's still` / `reacting` / `after that last dose` / `.`
- words: w-react, w-dose (뺌: w-give) · goal 2
- **새 ko:** 방금 용량이 들어간 뒤에도 아직 반응 중이에요.
- **새 why:** 본 것을 그대로 알려 다음 용량을 정할 근거를 줘요. 더 줄지는 투여하는 마취과가 정해요.

**S9. 16.4 — MEDIUM** · 마취간호사에게 확인을 지시한다. 함께 확인하겠다는 말로 바꾼다.

- 옛 en: `Confirm the route before every dose.` · 옛 ko: 투여할 때마다 경로를 확인하세요.
- **새 en:** `I'll confirm the route with you before every dose.`
- chunks: `I'll confirm` / `the route` / `with you` / `before every dose` / `.`
- words: w-confirm, w-route, w-dose · goal 1
- **새 ko:** 투여할 때마다 경로를 함께 확인할게요.
- **새 why:** with you로 혼자 보는 확인이 아니라 함께 맞추는 확인이라고 말해요. before every dose는 처음만이 아니라 매번이라는 뜻이에요.

**S10. 17.3 — CRITICAL** · **[안전]** 맥박이 사라져야 압박을 시작한다고 가르친다. 맥박이 남아 있어도 수축기 혈압이 50 미만이면 바로 시작한다(F14). 마취된 환자의 맥박은 손으로 짚는 것만으로 믿기 어렵다.

- 옛 en: `Start chest compressions if the pulse disappears.` · 옛 ko: 맥박이 사라지면 흉부 압박을 시작하세요.
- **새 en:** `Don't wait for the pulse to disappear to start chest compressions.`
- chunks: `Don't wait` / `for the pulse to disappear` / `to start` / `chest compressions` / `.`
- words: w-chest, w-compression, w-pulse, w-disappear · goal 1
- **새 ko:** 맥박이 사라질 때까지 기다리지 말고 흉부 압박을 시작하세요.
- **새 why:** 맥박이 없거나, 맥박이 있어도 수축기 혈압이 50 아래면 바로 압박을 시작해요. 마취과가 부르면 바로 움직여요.

**S11. 18.4 — MEDIUM** · 새 18.2 `… in case we can't intubate.`와 끝이 같아진다(코디네이터 지적). 때를 「첫 시도 전」으로 옮겼다. 기도 계획은 마취과가 정한다고 why에 넣었다.

- 옛 en: `Have a backup plan ready in case we can't intubate.` · 옛 ko: 삽관이 안 될 경우를 대비해 대안 계획을 준비하세요.
- **새 en:** `Have the backup plan ready before the first attempt.`
- chunks: `Have` / `the backup plan` / `ready` / `before the first attempt` / `.`
- words: w-plan, w-ready, w-first (뺌: w-intubate) (더함: w-first) · goal 2
- **새 ko:** 첫 시도 전에 대안 계획을 준비해 두세요.
- **새 why:** before the first attempt로 안 된 뒤가 아니라 시작 전에 챙기자고 해요. 어떤 방법을 쓸지는 마취과가 정해요.

**S12. 19.3 — HIGH** · **[범위]** 의사에게 승압제 시작과 용량을 지시한다. 지시를 되말하고 빠진 속도를 묻는 말로 바꿨다(F12). 19.0이 이미 `do you want…?`라 꼴도 달라진다.

- 옛 en: `Start the norepi drip at a low dose.` · 옛 ko: 낮은 용량으로 노르에피 지속 점적을 시작하세요.
- **새 en:** `Copy, norepi drip at a low dose — what rate?`
- chunks: `Copy` / `, norepi drip` / `at a low dose` / `— what rate` / `?`
- words: w-norepi, w-drip, w-low, w-dose (뺌: w-start) · goal 1
- **새 ko:** 네, 노르에피 지속 점적을 낮은 용량으로요. 속도는 얼마로 할까요?
- **새 why:** Copy로 들은 지시를 되말하고, 빠진 속도를 물어 맞춰요. 약과 용량은 마취과가 정해요.

**S13. 19.4 — HIGH** · **[범위]** 둘째 승압제를 간호사가 정한다. 첫 절(관찰)은 두고 뒤만 묻는 말로 바꿨다.

- 옛 en: `She's not responding, let's add a second pressor.` · 옛 ko: 반응이 없어요, 두 번째 승압제를 추가합시다.
- **새 en:** `She's not responding — do you want a second pressor?`
- chunks: `She's` / `not responding` / `— do you want` / `a second pressor` / `?`
- words: w-respond, w-second, w-pressor · goal 1
- **새 ko:** 반응이 없어요, 두 번째 승압제를 쓸까요?
- **새 why:** 본 것을 먼저 말하고, 약을 더할지는 do you want로 물어요. 결정은 마취과에 남겨 둬요.

**en은 두고 ko만 고치는 문장(LOW)**

| 문장 | 지금 ko | 새 ko | 이유 |
|---|---|---|---|
| 3.4 | 비정상적인 측정값은 즉시 보고돼요. | 비정상적인 측정값은 즉시 보고해요. | 「보고돼요」는 저절로 되는 말로 들린다 |
| 6.3 | 그녀의 혈압을 다시 확인해요. | 혈압을 다시 확인해요. | 「그녀」가 어색하다(0.0과 같은 이유) |
| 7.3 | 그녀의 기도압이 숨쉴 때마다 계속 오르고 있어요. | 환자의 기도압이 숨 쉴 때마다 계속 오르고 있어요. | 위와 같고 띄어쓰기를 고친다 |
| 14.3 | 이상성 반응은 좋아 보인 뒤에도 일어날 수 있어요. | 이상성(두 단계) 반응은 좋아 보인 뒤에도 일어날 수 있어요. | 「이상성」이 「비정상」으로 읽힌다 |

**words만 더하는 문장(LOW).** 문장에 나오는데 태그가 빠졌다. 1.3 + w-fast, 2.1 + w-draw(`drawn up`). 6.4는 S1에 w-fit을 넣었다. 2상황은 단어가 8개에서 9개가 된다.

**보고 en을 그대로 둔 문장(기록만).** 바꿀 만한 흠이 있지만 뜻이 통하고, 바꾸면 검토 B가 쓴 오답·빈칸이 헛일이 된다.
- 2.3 `Keep the epi within reach`(마취간호사 자신의 약을 두라는 말), 14.4(14.1과 겹침), 13.4(13.0과 겹침), 10.4(10.2와 겹침), 20.4(20.2와 겹침).
- 13.3 `a second large-bore line`은 13.0 `both IVs`와 부딪혀 보이지만, 지금 있는 둘 가운데 굵은 관이 하나일 수 있어 틀리지 않다.
- 17.4 `get the cart ready`는 새 tagline(카트가 왔다)과 맞는다. 온 카트를 열어 준비하라는 말로 읽힌다.
- 0.3·0.4·1.3·1.4·2.4·3.3·4.3·4.4·5.3·5.4·8.4·10.3·11.4·12.4·15.3·15.4·18.3·20.3은 새 상대에게 할 수 있는 말이다. 12.4는 why만 고친다.

### 5-2. keyPhrase 문장의 ko만

en은 그대로 두고 ko만 고친다. 결정 없이 할 수 있다. ko를 바꾸면 그 문장의 `distractorsKo` 둘을 새 ko에 맞춘다. §9-2에서 en을 바꾸는 문장의 ko는 여기에 넣지 않았다.

| 문장 | 지금 ko | 새 ko | 이유 |
|---|---|---|---|
| 0.0 | 유도 전에 그녀의 알레르기를 다시 읽어 확인해요. | 유도 전에 환자의 알레르기를 다시 읽어 확인해요. | 「그녀」는 우리말에서 어색하다 |
| 0.2 | 이걸 모두를 위해 방에 표시해 둘게요. | 모두가 알 수 있게 이 알레르기를 방에 표시해 둘게요. | 직역투이고 「이걸」이 무엇인지 드러나지 않는다 |
| 2.0 | 급하게 필요하면 에피가 어디 있나요? | 급하게 필요할 때 쓸 에피는 어디에 있나요? | 「필요하면 어디 있나요」는 뜻이 어긋난다 |
| 2.1 | 주사기를 미리 뽑아 표시해 둡시다. | 주사기에 미리 뽑아 두고 라벨을 붙여 둡시다. | `draw up` 「뽑아 두다」. 지금은 주사기를 뽑는 말로 읽힌다 |
| 2.2 | 코드 카트는 문 바로 밖에 있어요. | 응급 카트는 문 바로 밖에 있어요. | 공통 용어 |
| 7.2 | 기관지 경련 같아요, 단계를 높입시다. | 기관지 경련 같아요, 대응 단계를 높입시다. | 2단계에서 더했다. 무엇의 단계인지 드러나지 않는다 |
| 8.2 | 라텍스도 접촉에서 모두 제거하세요. | 환자에게 닿는 라텍스도 모두 치우세요. | 직역투 |
| 9.0 | 시간 관계가 항생제를 가리켜요. | 시점을 보면 항생제가 의심돼요. | 직역투. `points to`는 단정이 아니라 의심이다 |
| 10.1 | 유도 직후 발현은 이 양상과 들어맞아요. | 유도 직후에 시작된 점이 이 양상과 들어맞아요. | 「발현」이 어렵다 |
| 12.2 | 등급이 에피 용량과 경로를 결정해요. | 등급에 따라 에피 용량과 경로가 달라져요. | 정하는 사람은 마취과다(F3) |
| 14.0 | 두 번째 파동이 몇 시간 뒤에 닥칠 수 있어요. | 반응이 몇 시간 뒤에 다시 올 수 있어요. | `second wave`의 직역 |
| 14.2 | 에피와 수액을 침상 곁에 두세요. | 에피와 수액을 침상 곁에 계속 두세요. | (약) `stay`의 뜻 |
| 20.2 | 이송 여정을 위해 에피와 이송용 모니터를 가져오세요. | 이송할 때 쓸 에피와 이송용 모니터를 챙겨 오세요. | 「이송 여정」이 어색하다 |

18.1 「어려운 기도 카트」는 정본의 다른 주제가 쓰는 말과 같아 그대로 둔다. 7.2의 en은 요청서에서 유지로 정해 여기에 ko만 넣었다. 심각도는 2.1·2.2·9.0·12.2·14.0이 MEDIUM, 나머지가 LOW다.

### 5-3. 변경 목록(`changes-or-anaphylaxis.yaml`, 36건) 판정

- base와 합본을 필드별로 대조했다(`_reviewA_or-anaphylaxis_changes.py`). **목록에 없는 변경 0, 목록에만 있는 변경 0**이다.
- **word-remove 9건은 모두 타당하다**(room·door·know·time·see·arm·hour·minute·small). 저작자가 물은 door·small·arm도 맞다. 간호사가 이미 아는 말이고, 빼도 상황마다 단어가 8개 이상이다.
- **word 13건도 타당하다.** flushing·leading처럼 문장의 모습으로 바꾼 헤드워드, 같은 ko를 가른 것(confirm·document·react·set)이 모두 문장과 맞는다. 다만 anesthesia의 새 ko `마취(과)`는 한 번 더 고친다(W7), set은 어색하다(W8).
- **sentence 14건(words)** 은 지운 단어의 태그를 뺀 것으로, 빠짐이 없다.
- 이 문서의 값을 넣으면 변경 목록에 더할 것: 문장 en·chunks·ko·words(§5-1), KP ko(§5-2), 단어 필드(§3).

### 5-4. why

#### 유지하는 세 문장(17.0·4.2·15.2)의 why — 반드시 넣는다

교체 단계 BRIEF가 가리키는 값이다. order 값은 §5-5의 order 17·4·15다.

| 문장 | 심각도 | 새 why | 근거 |
|---|---|---|---|
| **17.0** | HIGH [안전] | 소견을 먼저 말하고 할 일을 붙여 왜 준비하는지 바로 들려요. 맥박이 없거나, 맥박이 있어도 수축기 혈압이 50 아래면 준비에서 멈추지 말고 바로 압박을 시작해요. | F14(SEM·ANZ·N6-M 원문) |
| **4.2** | HIGH [안전] | can be로 단정하지 않으면서 살펴볼 이유를 알려요. 피부가 깨끗해도 아나필락시스일 수 있고, 혈압이나 기도압이 먼저 변하는 일이 더 많아요. | F17(N6-C·ANZ·SEM 원문) |
| **15.2** | HIGH [안전] | Call for help를 맨 앞에 두어 사람부터 부르게 해요. 도움은 쇼크라는 말을 들은 순간 부르고, 알고리즘은 마취과의 지휘에 맞춰 따라가요. | F18·F19 |

**수치 규칙과의 충돌.** 저작·검토 B 지시문은 why에 수치를 새로 쓰지 말라고 한다. 17.0과 17.3의 「50 아래」만 예외로 둔다. 요청서와 BRIEF가 17.0 why에 시작 기준을 넣으라고 정했고, 원문 셋이 같은 값을 적기 때문이다. slider 17 why에는 수치를 넣지 않았다. order 17 넷째 줄의 `under fifty`는 마취과가 부른 값을 전하는 대사다.

#### 나머지 keyPhrase·비KP의 why (수정 단계)

§9-2 표의 「유지할 때 고칠 것」을 문장별 완결된 문구로 옮겼다. en은 그대로다.

| 문장 | 심각도 | 새 why |
|---|---|---|
| 1.0 | MEDIUM | top triggers는 흔한 쪽이라는 뜻이지 순위를 매기는 말은 아니에요. 지역에 따라 항생제가 더 흔한 곳도, 근이완제가 더 흔한 곳도 있어요. |
| 1.2 | LOW | these는 앞에서 말한 근이완제와 항생제를 가리켜요. right after로 언제 눈을 떼지 말아야 하는지 콕 집어 말해요. |
| 3.0 | LOW | Call out은 혼잣말이 아니라 방 안이 다 듣게 말하라는 표현이에요. 마취과도 함께 보고 있지만, 먼저 본 사람이 바로 말해요. |
| 3.1 | LOW | 볼 지표를 이름으로 말하면 화면의 어디를 볼지 바로 정해져요. 마취과와 함께 보는 값이고, 이것만으로 판단하지는 않아요. |
| 4.0 | LOW | Look for 뒤에 모양을 나열하면 무엇을 찾을지 구체적으로 전해져요. wheals는 두드러기에서 볼록하게 부푼 자국을 가리켜요. |
| 4.1 | MEDIUM | the drapes are hiding으로 눈에 안 띄는 부위를 콕 집어 말해요. 들추기 전에 무균 영역이 깨지지 않게 스크럽 간호사와 맞춰요. |
| 7.0 | LOW | 마취과가 들은 소리와 화면의 변화를 함께 전하면 근거 두 가지가 한 번에 들려요. |
| 7.1 | LOW | getting으로 지금도 나빠지는 중이라는 흐름이 보여요. 환기가 힘든지는 마취과의 말과 기도압 경보로 알아요. |
| 8.0 | MEDIUM | whatever we just started는 이름을 따지기 전에 방금 것부터 멈추라는 말이에요. 멈추는 것은 약이고, 정맥로는 그대로 지켜요. |
| 9.0 | MEDIUM | points to는 확정이 아니라 근거가 가리키는 쪽을 말하는 표현이에요. 원인은 나중에 검사로 확인해요. |
| 11.1 | MEDIUM | often으로 늘 그렇다고 단정하지 않아요. 빠르게 시작되는 예도 있어서 느리다는 것만으로 가려내지는 않아요. |
| 12.0 | MEDIUM | 두 등급을 나란히 놓고 차이를 대비해 말해요. 2등급은 그 사이의 중등도, 4등급은 심정지예요. |
| 12.2 | MEDIUM | drives는 여기서 '좌우하다'라는 뜻이에요. 등급에 맞춰 용량과 경로를 정하는 사람은 마취과예요. |
| 12.4 | MEDIUM | faster, stronger처럼 비교급 둘을 겹쳐 차이를 분명히 해요. 등급이 낮으면 치료를 미뤄도 된다는 뜻은 아니에요. |
| 13.0 | LOW | wide open은 조절기를 끝까지 연다는 현장 표현이라 짧게 통해요. 얼마나 빠르게 넣을지는 마취과의 지시를 따라요. |
| 13.1 | LOW | not milliliters를 덧붙여 평소와 다른 규모라는 걸 대비시켜요. 실제 양은 마취과가 반응을 보며 정해요. |
| 14.1 | LOW | don't rush를 붙여 좋아 보여도 서둘러 보내지 말자고 해요. 얼마나 볼지는 병원 기준과 마취과 지시를 따라요. |
| 14.4 | LOW | several more hours로 지금까지에 더해 이어 가자는 뜻을 분명히 해요. 언제까지일지는 병원 기준과 마취과 지시를 따라요. |
| 18.0 | LOW | 마취과가 본 소견을 전하는 말이에요. edematous는 부었다는 임상어라 의료진끼리 짧게 통해요. |
| 20.0 | LOW | 정해진 계획을 동료에게 전하는 말이에요. ICU-level monitoring으로 필요한 감시 수준이 바로 들려요. |

#### 교체 단계에서 넣는 why

| 문장 | 심각도 | 새 why |
|---|---|---|
| 12.1 | MEDIUM | so this is로 소견에서 등급으로 넘어가요. severe가 붙어서 3등급이고, 심하지 않은 저혈압은 2등급이에요. 등급 체계마다 경계는 조금 달라요. |

en이 바뀌는 나머지 18개 keyPhrase의 why는 교체 단계가 새로 쓴다. 지금 why 가운데 옮기면 안 되는 것은 셋이다. 1.1 「still을 넣으면…」, 9.2 「함께 움직이자」, 19.1 「Consider는 결정을 남겨 두는 동사」. 새 en에 그 말이 없거나 꼴이 달라졌다.

**메모 누출:** 105문장의 why와 63장의 notes·why에서 「notes에」「저작」「검토」를 찾았고 0건이다.

### 5-5. order와 새 tagline

**수정 단계**에 넣는다(tagline은 교체 단계에 바뀌지만 order는 새 tagline 기준으로 쓴다). 21장 모두 네 줄이 학습자의 말이고 한 줄 15낱말 이하인지 셌다.

#### 완결 값 — order 17·4·15·14

17·4·15는 유지하는 세 문장의 보완이고 14는 안전 문제다. 검토 B는 네 장을 이 값에 맞췄고 icon까지 골라 두었다(`_reviewB_or-anaphylaxis_after.yaml`, 21:36 저장본). **다만 15의 첫 줄은 그 뒤에 바꿨으므로 아래 값을 쓰고, icon만 B 것을 쓴다.** 값을 다듬더라도 다음은 꼭 남아야 한다. 17은 맥박이 남은 채로 압박을 시작하는 말로 끝난다. 4는 「피부가 깨끗해도 안심할 수 없다」가 있다. 15는 도움 요청이 첫 줄이다. 14는 퇴실에 동의하지 않는다.

**order 17 — HIGH** · **[안전]** 넷째 줄 `ready to compress if her pulse goes`가 맥박이 없어질 때까지 기다리게 한다(F14). 새 tagline은 카트가 왔다고 말하는데 둘째 줄이 또 가져온다. 첫 줄은 `where do you want me?`에 답하지 않는다. 맥박이 남은 채로 압박을 시작하는 장면으로 끝맺는다.

- ko: 맥박 약화에 움직이기
- why: 코드를 부르는 일이 맨 앞이에요. 맥박이 남아 있어도 마취과가 낮은 혈압을 알리면 바로 압박으로 넘어가요. 그 말이 더 일찍 나오면 패드나 발판보다 압박이 먼저예요.

| 줄 | en | ko | note |
|---|---|---|---|
| 1 | `Right here — call the code while I open the pads.` | 여기요, 제가 패드를 여는 동안 코드를 불러 주세요. | 호출 |
| 2 | `Pads are open, so help me get them on her chest.` | 패드를 열었으니 가슴에 붙이는 걸 도와주세요. | 부착 |
| 3 | `With the pads on, get up on the step stool beside her.` | 패드를 붙였으니 옆 발판에 올라서 주세요. | 배치 |
| 4 | `You're up, and anesthesia says her pressure's under fifty, so start compressions now.` | 올라섰고 마취과가 혈압이 50 아래라고 하니, 지금 압박을 시작하세요. | 압박 |

**order 4 — MEDIUM** · 새 상대(신규)는 무엇을 볼지 묻는데 첫 줄이 들추는 동작만 말한다. 「피부가 깨끗해도」(4.2의 단점)도 여기 넣었다. `please look`은 보고 있는 상대에게 하는 말이다.

- ko: 수술포 아래 피부 살피기
- why: 살필 것을 답하면서 피부가 깨끗해도 안심할 수 없다고 먼저 알려요. 스크럽 간호사와 맞춰 들어 보고, 새로 보이는 것을 바로 마취과에 알려요.

| 줄 | en | ko | note |
|---|---|---|---|
| 1 | `Redness, hives or raised bumps, but clear skin doesn't rule it out.` | 붉은 기, 두드러기, 부푼 자국이요. 피부가 깨끗해도 안심할 수는 없어요. | 살필 것 |
| 2 | `The drapes hide those, so I'll ask the scrub to lift this edge.` | 수술포에 가려지니 스크럽 간호사에게 이 가장자리를 들어 달라고 할게요. | 요청 |
| 3 | `With it lifted, her chest and belly look red to me.` | 들어 보니 가슴과 배가 붉어 보여요. | 관찰 |
| 4 | `That's new since prep, so let's tell anesthesia right now.` | 준비할 때는 없던 거니 지금 마취과에 알려요. | 알림 |

**order 15 — HIGH** · 새 상대는 방금 들어온 동료라 `Anaphylactic shock, copy`가 답이 되지 않는다. 15.2의 단점(도움 요청이 늦다)을 첫 줄에서 메우고, 쇼크라는 판단은 마취과의 말로 전하고(새 15.0·새 goal 1과 같음), 에피가 알고리즘 읽기보다 먼저 가게 했다.

- ko: 쇼크를 알리고 움직이기
- why: 사람을 부르는 일이 맨 먼저예요. 도움을 기다리지 않고 카트와 에피를 마취과에 잇고, 들어가는 동안 다음 단계를 읽어요.

| 줄 | en | ko | note |
|---|---|---|---|
| 1 | `Anesthesia says it's anaphylactic shock — please call for help right now.` | 마취과가 아나필락시스 쇼크래요. 지금 도움을 불러 주세요. | 호출 |
| 2 | `With help on the way, bring the code cart to anesthesia.` | 도움이 오는 동안 응급 카트를 마취과 쪽으로 가져와 주세요. | 준비 |
| 3 | `Cart's here, so hand anesthesia the epi they're asking for.` | 카트가 왔으니 마취과가 찾는 에피를 건네주세요. | 전달 |
| 4 | `While they give it, read us the next step on the algorithm.` | 넣는 동안 알고리즘의 다음 단계를 읽어 주세요. | 진행 |

**order 14 — HIGH** · **[안전]** 퇴실 서류를 시작해도 되느냐는 물음에 `Agreed`로 답해 동의하는 말이 된다. 환자에게 알리는 말도 상대가 곁에서 돌보는 사람이므로 맡기는 말로 바꿨다.

- ko: 재발 살피는 회복실 순서
- why: 좋아 보여도 퇴실 준비로 넘어가지 않고 감시부터 이어 둬요. 알릴 증상을 환자에게 말해 두고, 퇴실 시점은 병원 기준과 마취과 지시를 따라요.

| 줄 | en | ko | note |
|---|---|---|---|
| 1 | `Not yet — keep her on the monitor, because it can come back.` | 아직이요, 반응이 다시 올 수 있으니 모니터를 계속 달아 두세요. | 유지 |
| 2 | `While she's on it, tell her which symptoms to report.` | 달아 둔 동안 알려야 할 증상을 환자에게 말해 주세요. | 교육 |
| 3 | `Those include itching, tight breathing, or feeling faint again.` | 가려움, 숨 답답함, 다시 어지러움 같은 거예요. | 증상 |
| 4 | `If she mentions any of them, call anesthesia right away.` | 그중 하나라도 말하면 바로 마취과에 연락하세요. | 연락 |

#### 방향과 en 예시 — 나머지 17장(값은 B를 우선한다)

예시는 낱말 수만 확인했다. ko·note·why·icon은 쓰지 않았다.

- **order 0 — LOW** 첫 줄 `Sure,`가 `anything we should go over first?`의 답이 아니다. 짚을 것이 무엇인지 먼저 말한다.
  - 예: `Yes, her allergies — I have her band and chart right here.` / (2줄 그대로) / (3줄 그대로) / (4줄 그대로)
- **order 1 — HIGH** `those three`는 옛 tagline을 가리켜 뜻이 없다. 묻는 사람은 신규이므로 네 줄이 원인을 알려 주는 말이 돼야 한다.
  - 예: `Mostly the drugs we give at induction, like relaxants and antibiotics.` / `On top of those, latex matters today because she's allergic to it.` / `That's why I've set out latex-free gloves and supplies.` / `With latex covered, watch her skin with me as each drug goes in.`
- **order 2 — MEDIUM** `Good idea`가 물음의 답이 아니다. 자리를 확인하고 알리는 순서는 그대로 쓸 수 있다.
  - 예: `Let me check the code cart by the door first.` / `Found it, the epi is in the top drawer.` / (3줄 그대로) / (4줄 그대로)
- **order 3 — HIGH** 역할이 거꾸로다. 신규가 무엇을 볼지 묻는데 학습자가 감시를 맡겠다고 답한다.
  - 예: `Start with three: her pressure, her pulse and her end-tidal CO2.` / `Right now all three are steady, so that's our baseline.` / `If any of them moves off that, say it out loud right away.` / `When you do, I'll make sure anesthesia heard you.`
- **order 5 — MEDIUM** 마취 테크에게 `whenever you want it`은 맞지 않는다. 테크와 나눠 하고 마취과에 알린다.
  - 예: `High-flow oxygen first, so let's check the wall supply.` / `It's flowing well, so can you connect the circuit and bag?` / `With those connected, please squeeze the bag to check for leaks.` / `No leaks, so I'll tell anesthesia the oxygen is ready.`
- **order 6 — MEDIUM** 수치를 묻는데 `I see it too`로 답한다. 첫 줄에 수치와 방향이 나와야 한다. 수치는 예시 환자의 값이라 새 사실이 아니다.
  - 예: `Her pressure just fell to seventy, and her pulse is 130.` / `Given those numbers, I'm calling for an extra nurse.` / `Help's coming, so tell me what you need opened.` / `Fluids wide open, copy, I'm opening that line now.`
- **order 7 — HIGH** 「괜찮아요?」에 `Yes`로 답해 괜찮다는 말로 들린다 **[안전]**. `No`로 시작하고 도움을 부른다. 약 지시는 마취과에게서 받는다.
  - 예: `No, her airway pressures are up and anesthesia hears a wheeze.` / `That's why I need another pair of hands in here.` / `While you get someone, I'll bring the cart with the inhaled meds.` / `With the cart here, I'll read anesthesia's orders back.`
- **order 8 — MEDIUM** `fresh line`이 정맥로를 새로 잡는 말로 들린다 **[안전]**. 신규에게 시키고 함께 하는 말로 바꾼다. 쓰던 백을 검사용으로 남기는 관행은 출처를 찾지 못했다(확인 못 함). 병원 기준에 따른다.
  - 예: `Clamp that bag right now, and I'll get new tubing.` / `With it clamped, let's swap the tubing and keep her IV in.` / `Once the new tubing's running, set the old bag aside.` / `Label that bag so we can keep it for the workup.`
- **order 9 — MEDIUM** `Agreed`가 `what went in right before this?`의 답이 아니다. 약 이름이 첫 낱말로 나와야 한다.
  - 예: `The cefazolin — I've just stopped it and disconnected it.` / (2줄 그대로) / (3줄 그대로) / (4줄 그대로)
- **order 10 — LOW** 첫 줄은 새 tagline에도 답이 된다. 다만 신규에게 `you`로 되읽어 준다는 넷째 줄은 상대가 마취과일 때의 말이다.
  - 예: (1줄 그대로) / (2줄 그대로) / `Help's on the way, so could you be our recorder?` / `As recorder, read each drug and time back to anesthesia.`
- **order 11 — MEDIUM** `what else could it be?`에 후보(라텍스·조영제)가 나오지 않는다.
  - 예: `Latex or contrast — I'm swapping out anything with latex first.` / (2줄 그대로) / (3줄 그대로) / (4줄 그대로)
- **order 12 — MEDIUM** 카드를 읽어 달라는데 소견부터 말한다. 등급을 읽고, 소견을 대고, 판단을 묻는다. 2등급을 넣어 12.0의 빈 곳도 메운다.
  - 예: `Sure — grade two is moderate, grade three is life-threatening.` / `Here's what I see to match that: hives and low pressure.` / (3줄 그대로) / (4줄 그대로)
- **order 13 — MEDIUM** 동료가 어떻게 도울지 묻는데 학습자가 혼자 한다. 한 라인을 맡긴다.
  - 예: `You take the left line and open it all the way.` / (2줄 그대로) / `Now that both flow, let's put pressure bags on them.` / (4줄 그대로)
- **order 16 — MEDIUM** 이미 에피를 든 사람에게 주사기를 건넨다. 기록을 맡겠다고 답하고 용량을 되읽는다. 반복할지는 새 16.1이 묻는다.
  - 예: `That's me — say the dose and I'll read it back.` / `That matches what I wrote, so tell me as it goes in.` / `It's in, and I'm marking the time.` / (4줄 그대로)
- **order 18 — HIGH** 마취 테크에게 마취 테크를 부르겠다고 한다. 첫 줄에 무슨 일인지와 가져올 것(카트)이 함께 나와야 늦지 않는다 **[안전]**.
  - 예: `Her airway's swelling shut, so bring the difficult airway cart.` / `While you get it, I'll call for more anesthesia help.` / `Open the cart here, by anesthesia's right hand.` / `They'll call the tube size, and I'll call out her saturation.`
- **order 19 — LOW** `Agreed`보다 `On it`이 `help me get the next step ready`의 답이다. 약과 속도를 묻는 순서는 그대로 맞다.
  - 예: `On it — I'm getting two infusion pumps now.` / `Pumps are here, so tell me the drug and rate.` / `Copy, I'll read those back and label the lines.` / `The drip's running, and I'm watching the arterial line.`
- **order 20 — HIGH** PACU에 자리를 부탁할지 묻는데 `Sure`로 받아 PACU로 가는 말이 된다 **[안전]**. 행선지는 마취과의 계획으로 전한다(간호사가 정하지 않는다).
  - 예: `Anesthesia wants her in the ICU, so please call the charge nurse there.` / `They have a bed, so I'm packing the transport gear.` / (3줄 그대로) / `Everything's on board, so I'll ask anesthesia if we can go.`

---

## 6. 저작자 메모 판정

| 메모 | 지적 | 판정 |
|---|---|---|
| A·B | 상대에게 내리는 지시로 읽히는 keyPhrase | **맞다.** 상대 13상황과 en 19문장을 바꿔 대부분 풀린다(§9). 유지하는 문장은 why에서 역할을 밝힌다(§5-4) |
| A·B | tagline이 시킨 일을 되시킴(3·4·5·8), 상황 되풀이 | **맞다.** 새 tagline으로 풀린다. order 첫 줄이 새 tagline과 어긋나는 문제가 새로 생겨 §5-5에 적었다 |
| A·B | 간호사가 약을 정하거나 넣는 말(7.4·12.2·13.1·15.1·16.x·19.x) | 7.4·16.3·19.3·19.4는 en을 바꾼다(S2·S8·S12·S13). 12.2·13.1은 why로 푼다. 15.1·16.0·16.1·19.0·19.1은 교체 단계가 바꾼다 |
| A·B | 의사 앞에서 `anesthesia`(7.4) | 새 상대가 선임 순회간호사라 이제 맞다. 문장은 약 결정 때문에 바꾼다 |
| A·B | 사실: 1.0·10.0·1.1·11.1·11.3·12.0~12.3·14 | §0 F2~F8에서 판정했다. 틀린 것은 1.1·12.1(교체 단계)과 12.3(S7), 근거가 없는 것은 11.3(S6)이다. 1.0·11.1·12.0은 why로 보탠다. 10.0·14.0·14.3은 맞다 |
| A | 9.4 원인 단정 | **맞다** → S5 |
| A·B | 2.2 「코드 카트」 | **맞다** → §5-2 |
| A | 17.4 「카트를 준비하세요」는 문제없음 | 맞다. 새 tagline 17과도 맞는다 |
| A | door·small·arm 태그를 뺌 | **맞다**(§5-3) |
| A | slider 8·11·14 축, slider 9 약한 칸 정답 | 모두 둘 수 있다(§4-4) |
| B | 오답 둘 다 사실문 26문장, 「앞/뒤 단계」 꼴 | 검토 B의 범위다. en이 바뀌는 6.4·7.4·9.4·11.3·12.3·16.3·17.3·19.3은 새로 쓰게 되므로 수가 달라진다 |

---

## 7. 표 — distractorsEn 품사, 정답으로도 맞는 오답, 불쾌한 오답

**정답으로도 맞거나 불쾌한 것**은 §3의 W1~W4·W11·W12·W14·W16에 값을 적었다.

**품사가 다른 distractorsEn 37단어(LOW).** 품사는 이 주제의 문장에서 쓰인 꼴로 판정했다. 이 앱의 distractorsEn은 소리·철자가 닮은 말을 고르게 하는 보기라 품사가 달라도 오류는 아니다. 고칠 여유가 있을 때 쓰는 값이다. 모두 넣은 상태로 `check_word_v45`를 돌려 지적 0건이다.

| 단어 | 지금 | 대안 |
|---|---|---|
| need | knead · seed | knead · heed |
| label | ladle · level | level · libel |
| call | cull · wall | cull · curl |
| buy | bye · bay | bury · pay |
| tell | tall · sell | sell · spell |
| reading | leading · heading | heading · bedding |
| check | chuck · cheek | chuck · chase |
| first | fist · thirst | fifth · worst |
| percent | precept · perfect | precept · permit |
| climb | clamp · climate | clamp · cling |
| open | oven · pen | omit · oppose |
| start | stare · smart | stare · startle |
| hard | herd · heart | sharp · hasty |
| switch | stitch · swatch | stitch · twitch |
| point | paint · joint | paint · pinch |
| write | right · wrist | wipe · rinse |
| fit | fix · fig | fix · sit |
| figure | finger · fixture | finger · fidget |
| treat | trait · treble | tread · retreat |
| high | height · deep | deep · dry |
| strong | string · stung | strange · stern |
| both | bath · boat | each · most |
| later | latter · letter | mainly · rather |
| rush | rash · brush | brush · crush |
| happen | happy · hasten | hasten · hamper |
| help | held · heap | heap · yelp |
| move | mauve · mood | mow · mope |
| follow | hollow · fellow | fold · allow |
| back | bake · bank | ahead · aside |
| fade | feed · fate | feed · fake |
| prep | prop · pep | prop · peep |
| close | cloze · clothe | clothe · choose |
| surgical | surface · cervical | cervical · cyclical |
| secure | obscure · severe | obscure · assure |
| low | law · lot | loud · raw |
| bring | brink · wring | wring · brim |
| leave | leaf · live | live · heave |

---

## 8. 기계적 전수 확인 결과

- **검사기 함수 직접 호출**(`_reviewA_or-anaphylaxis_vcheck.py`): 단어 187, 문장 105, 뉘앙스 63, order 21 — 지적 0건.
- **변경 목록**: 누락 0(§5-3).
- **chunks `/` 출력**: 105문장을 눈으로 봤다. 구 중간에서 끊긴 keyPhrase는 §9-3에 있다. 비KP의 끊긴 곳은 en을 바꾸는 12.3·18.4에서 함께 풀린다.
- **chips로 다른 정답을 만드는 조합** 0. **예문에 단어 없음** 0. **distractorsKo 길이 위반**(단어·문장) 0. **같은 ko** 0. **쓰임 0인 단어** 0.
- **swap 정답과 카드 words**: 12장(3·4·7·9·10·11·12·14·15·17·18·19)은 정답 조각에 words가 없다. before 틀에 있는 것을 확인했다. 정답이 문장 일부인 카드라 문제가 아니다.
- **상황별 서로 다른 단어 수**: 지금 최소 8(2상황). 수정 단계 뒤 최소 9, 교체 단계 뒤 최소 9.
- **goal 번호**: 105문장을 새 goals(8상황)와 대조했다. 고칠 것은 16.2 하나다(§11). 수정 단계에서는 바꾸지 않는다.
- **교체 단계에서 지우거나 더할 단어**: 없다. BRIEF 데이터의 `wordsGone`(8.1·13.2 line, 19.0 need)은 태그만 빠지고, 두 단어 모두 다른 문장에 남는다.
- **빈칸 보기 길이 차이**(1.25배·3자 넘음)가 있는 문장 18개(참고, B 범위): 0.1·1.1·2.0·3.2·4.2·4.4·6.3·7.1·7.2·7.4·8.3·10.0·12.1·12.3·13.0·13.3·17.0·19.0.

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정

keyPhrase는 학습자(수술실 순회간호사)의 말이고, tagline은 상대의 첫 말이다. 상대가 할 말을 학습자가 하거나, 상대가 먼저 한 말을 학습자가 되풀이하면 결함으로 봤다.

**권고 기호**
- **A**: 상대(persona)와 tagline을 함께 바꾼다. keyPhrase는 살아난다.
- **B**: 상대는 두고 tagline(과 말투)만 바꾼다.
- **C**: keyPhrase의 en을 바꾼다. 자세한 것은 §9-2의 K번호에 있다.
- **✓**: 고칠 것이 없다.

**전체 판정: ✓ 0 · A 13(1·3·4·5·7·8·10·13·14·15·17·18·20) · B 8(0·2·6·9·11·12·16·19). 이 가운데 C도 함께 권하는 상황은 14다.**

**왜 이렇게 많은가.** 원인은 둘이다.
1. tagline이 21개 모두 학습자가 이어서 할 말을 먼저 한다. 상대가 지식·지시·관찰을 다 말해 버린다.
2. 마취간호사 12상황과 마취과 의사 8상황에서 학습자가 마취 제공자에게 약·산소·기도·감시를 지시한다. 마취간호사(CRNA)는 약을 스스로 골라 투여하는 사람이라(F1) 마취과 의사와 같은 선으로 봤다.

**A를 고른 기준.** keyPhrase 셋의 다수가 간호사끼리 할 수 있는 지시·설명·상황 전달이면 A다. A 13상황에서 상대를 그대로 두고 문장으로만 풀려면 **적어도 22문장**을 바꿔야 한다(1.2, 3.0, 3.1, 4.0, 4.1, 5.0, 5.1, 7.2, 8.1, 10.2, 13.0, 13.2, 15.0~15.2, 17.0~17.2, 18.1, 18.2, 20.1, 20.2). 1.0·10.0처럼 전문가에게 기초 지식을 설명하는 문장은 그렇게 해도 풀리지 않는다.

| 상황 | persona(sub) | tagline의 목소리 | 학습자의 첫 keyPhrase | 판정 | 권고 |
|---|---|---|---|---|---|
| 0 알레르기 재확인 | 마취간호사 | 학습자의 제안을 먼저 한다. 0.3과 거의 같은 문장이다 | 0.0 다시 읽어 확인하자 | 되풀이 | **B 중** |
| 1 흔한 원인 약물 | 마취간호사 | 원인 셋을 먼저 다 말한다 | 1.0 근이완제·항생제 | 되풀이 + 마취 제공자에게 기초 지식 설명 | **A 중** + K1 |
| 2 에피네프린 위치 | 마취간호사 | 위치를 확인하자고 먼저 말한다 | 2.0 에피가 어디 있나 | 되풀이 | **B 중** |
| 3 활력 급변 감시 | 마취간호사 | 모니터를 보라고 학습자에게 시킨다 | 3.0 떨어지면 알려라 | 역할이 거꾸로다. 모니터를 맡은 사람에게 보라고 시킨다 | **A 강** |
| 4 피부 발진 관찰 | 마취간호사 | 수술포를 들추고 홍조·두드러기를 보라고 시킨다 | 4.0 홍조·두드러기를 찾아라 | 받은 지시를 그대로 되돌려 시킨다 | **A 강** |
| 5 산소 공급 준비 | 마취간호사 | 산소를 준비하자고 한다 | 5.0 100% 산소 준비 | 마취기 준비를 마취 제공자에게 지시한다 | **A 중** + K2 |
| 6 저혈압·빈맥 초기 | 마취간호사 | 혈압·빈맥과 「초기 반응」을 다 말한다 | 6.0 혈압은 떨어지고 심박수는 오른다 | 되풀이(6.0·6.2) | **B 강** + K3 |
| 7 기관지 경련 감시 | 마취과 의사 | 쌕쌕거림·기도압·기관지 경련을 다 말한다 | 7.0 쌕쌕거림과 기도압 상승 | 세 문장이 모두 되풀이 | **A 강** + K4 |
| 8 원인 물질 중단 | 마취간호사 | 항생제를 멈추라고 시킨다 | 8.0 방금 시작한 것을 멈춰라 | 받은 지시를 되돌려 시킨다 | **A 강** + K5 |
| 9 항생제 유발 반응 | 마취과 의사 | 시점과 원인을 결론까지 말한다 | 9.0 시점이 항생제를 가리킨다 | 되풀이 + 의사에게 지시 | **B 강** + K6·K7 |
| 10 근이완제 반응 | 마취과 의사 | 로쿠로늄 직후라고 말한다 | 10.0 근이완제는 주된 원인 | 되풀이 + 의사에게 기초 지식 설명 | **A 강** |
| 11 조영제·라텍스 감별 | 마취과 의사 | 조영제와 라텍스 둘을 다 말한다 | 11.0 조영제인가 라텍스인가 | 되풀이 | **B 중** |
| 12 중증도 등급 | 마취간호사 | 등급을 매기자고 한다(12.3과 같은 말) | 12.0 1등급·3등급의 뜻 | 되풀이 + 마취 제공자에게 등급 설명 | **B 중** + K8 |
| 13 수액 부하 | 마취간호사 | 두 라인을 활짝 열자고 한다 | 13.0 두 라인을 활짝 열어라 | 같은 말을 되돌려 시킨다 | **A 강** + K9 |
| 14 이상성 반응 | PACU 간호사 | 이상성 반응을 지켜보자고 한다 | 14.0 몇 시간 뒤 다시 온다 | 되풀이 | **A 중** |
| 15 아나필락시스 쇼크 | 마취과 의사 | 쇼크라고 선언하고 알고리즘을 시작한다 | 15.0 아나필락시스 쇼크다 | 의사의 선언을 의사에게 되풀이하고 지시한다 | **A 강** + K10·K11 |
| 16 에피네프린 투여 | 마취간호사 | **학습자에게 투여를 지시한다** | 16.0 에피를 넣고 적어라 | 투여자가 누구인지 뒤집혀 있다 | **B 강** + K12·K13·K14 |
| 17 CPR 준비 | 마취과 의사 | 맥박 소실·카트·압박 준비를 다 말한다 | 17.0 맥박이 약해진다, 압박 준비 | 되풀이 + 의사에게 지시 | **A 강** + K15 |
| 18 기도 부종 폐쇄 | 마취과 의사 | 기도가 부어 막힌다고 말한다 | 18.0 기도가 부어 닫힌다 | 되풀이 + 의사에게 장비 지시 | **A 강** + K16 |
| 19 난치성 쇼크 승압 | 마취과 의사 | 에피에 반응이 없으니 승압제를 시작하자고 한다 | 19.0 난치성, 지속 점적이 필요하다 | 되풀이 + 의사에게 약을 정해 준다 | **B 중** + K17·K18·K19 |
| 20 중환자 이송 | 마취간호사 | 중환자실 이송을 준비하자고 한다 | 20.0 중환자실 수준의 감시 | 되풀이 | **A 중** + K20 |

**A·B 전체에 걸리는 단점**(결정 전에 볼 것)
- **마취과와 말하는 연습이 준다.** 상대가 마취과 의사나 마취간호사인 상황이 20에서 8로 준다. 남는 8상황(0·2·6·9·11·12·16·19)은 묻기·보고·복창이라 실무에는 맞다. 그래도 「마취과에 바로 알리는 말」은 비keyPhrase나 뉘앙스에서 채워야 한다.
- **경험이 적은 상대가 많아진다.** 신규 순회간호사 5(1·3·4·8·10), 신규 회복실간호사 1(14)이다. 1·3·4가 붙어 있어 비슷하게 느껴질 수 있다. 나머지는 선임 순회간호사 1(7), 동료 간호사 4(13·15·17·20), 마취 테크 2(5·18)로 나눴다.
- **신규인데 40대인 사람이 생긴다.** 연령을 그대로 두면 10(Teresa Vance)이 40대 신규 순회간호사가 된다. 정본에도 40대 신규 순회간호사가 4명 있어 고치지 않았다. 나머지 신규 다섯은 30대다.
- **`마취 테크`는 정본 or.yaml에 없는 새 값이다.** 받지 않으면 5는 상대를 두고 K2를 질문 꼴로, 18은 `동료 간호사`로 간다(각 상황에 적었다).
- **새 tagline은 대부분 「한마디 — 질문?」 모양이다.** 21개가 비슷하게 읽힌다. 학습자의 첫 문장을 질문에 대한 답으로 만들려다 생긴 모양이다.
- **저작물에 연쇄가 있다.** 지금 저작 중인 뉘앙스의 청자와 order 첫 줄은 옛 상대를 기준으로 쓰였을 수 있다. A를 받으면 그 상황의 뉘앙스 청자·why를 2단계에서 다시 본다.
- **선택 사항(약):** 상대를 그대로 두는 0·2·6·12·16의 sub `마취간호사`를 `CRNA`로 맞출 수 있다. or-induction-airway는 `CRNA`, or-malignant-hyperthermia는 `마취간호사`를 쓴다. 바꾸지 않아도 틀리지 않다.

이름·성별·연령은 21상황 모두 그대로 둔다. 적지 않은 항목(제목·skills·mood 등)도 그대로다.

#### 상황 0~4

**0 알레르기 재확인 — B 중**
- tagline: `Before induction, let's reconfirm every allergy on her band and chart.` → `I'm about to take her back — anything we should go over first?`
- speakingStyle: `항목을 짚어 확인한다` → `출발 전에 빠진 것이 없는지 묻는다`
- 이유: 지금 tagline은 0.3과 세 단어 이상 겹치고 0.0의 제안을 먼저 한다. 지금 말투도 학습자의 일을 묘사한다. 마취 제공자에게 알레르기를 묻고 함께 읽는 것은 간호사의 말로 맞다.
- 버린 선택지: A(신규 간호사)는 버렸다. 0.1 `Any reaction to antibiotics or latex?`는 환자를 면담한 마취 제공자에게 물어야 자연스럽다.
- 단점: 환자가 깨어 옆에 있는 시점인데 둘이 환자를 `her`로 부른다. 실제로는 환자에게 직접 다시 묻는 것이 먼저다. why나 context에서 짚어야 한다.

**1 흔한 원인 약물 인지 — A 중** (**K1을 받으려면 seed 1도 받아야 한다**)
- sub: `마취간호사` → `신규 순회간호사`
- personality: `지식을 나누길 좋아함` → `배우려는 태도`
- speakingStyle: `요점을 정리해 말한다` → `궁금한 점을 하나씩 묻는다`
- tagline: `The usual triggers here are muscle relaxants, antibiotics, and latex, so let's stay alert.` → `I've never seen anaphylaxis in the OR — what usually sets it off?`
- brief: `마취 중 아나필락시스의 흔한 원인 약물을 인지하세요.` → `신규 동료에게 마취 중 아나필락시스의 흔한 원인을 짚어 주고, 투여 직후를 잘 보게 하세요.`
- 이유: 1.0~1.2는 모두 가르치는 말이다. 그 지식을 더 잘 아는 마취 제공자에게 설명하고 있다. tagline은 원인 셋을 먼저 말해 1.0·1.1을 되풀이로 만든다.
- 버린 선택지: B. 마취간호사가 `What do you tell new staff to watch for?`라고 묻게 할 수 있으나, 1.2의 지시가 여전히 마취 제공자를 향한다.
- 단점: 상대가 배우는 사람이라 학습자가 틀린 내용을 말해도 바로잡아 줄 사람이 없다. 1.1의 사실 문제(K1)가 더 무거워진다.
- 한쪽만 받을 때: K1만 받으면 지금 tagline이 라텍스를 「흔한 원인」으로 꼽은 바로 뒤에 학습자가 「이제 덜 흔하다」고 말해 어긋난다. seed만 받으면 대화는 되지만 틀린 추세를 신규에게 가르친다.

**2 epinephrine 위치 확인 — B 중** (**2.1과 함께 정한다**)
- tagline: `Let's confirm where the epinephrine is before we induce.` → `I want epi ready to go before we induce — anything you need to know?`
- speakingStyle: `준비 상태를 확인한다` → `준비해 둘 것을 말하고 궁금한 점을 받는다`
- 이유: 지금 tagline은 2.0의 질문을 먼저 한다. 새 tagline은 에피네프린을 준비해 달라는 **요청**을 넣는다. 그래서 2.1 `Let's have a syringe drawn up and labeled.`가 요청에 응하는 말이 된다(기준 선 ③).
- 버린 선택지: A(신규 간호사). 2.0은 위치를 묻는 말이라 신규에게 묻는 것이 어색하고, 약을 뽑는 결정도 마취과 쪽에 있어야 한다.
- 단점: 유도 전에 에피네프린을 미리 뽑아 두는 것이 흔한 일인지는 확인하지 못했다(F23).
- 한쪽만 받을 때: seed를 고치지 않으면 2.1은 요청받지 않은 약 준비가 된다. 그때는 §9-2 유지 항목의 대안 `Do you want a syringe drawn up and labeled?`로 바꾼다.

**3 활력 급변 감시 — A 강**
- sub: `마취간호사` → `신규 순회간호사`
- personality: `집중력이 높음` → `성실하지만 경험이 적음`
- speakingStyle: `수치를 소리 내어 읽는다` → `무엇을 볼지 묻는다`
- tagline: `Keep an eye on the monitor, I want to catch any sudden vital change early.` → `There are so many numbers on that monitor — what do I need to catch?`
- brief: `마취 중 활력징후의 급변을 감시하세요.` → `신규 동료와 함께 마취 중 활력징후를 지켜보며, 놓치면 안 되는 변화를 짚어 주세요.`
- goals 1: `활력징후의 급변을 조기에 감지한다` → `먼저 봐야 할 활력징후 변화를 짚어 준다`
- 이유: 모니터를 계속 보고 수치를 부르는 일은 마취 제공자의 몫이다. 학습자가 그 사람에게 3.0·3.1을 시키면 역할이 거꾸로다. or-latex-allergy 「노출 초기 증상 감시」도 같은 문제를 신규 순회간호사로 풀었다.
- 버린 선택지: C. 3.0을 `Want me to call out any sudden drop in pressure?`로 바꿀 수 있으나 3.1·3.2까지 세 문장이 바뀐다.
- 단점: 감시의 책임이 순회간호사에게 있는 것처럼 보일 수 있다. why에서 「마취과가 보고 있고 우리는 한 번 더 본다」를 밝혀야 한다. 상황 1과 이어서 신규 간호사가 나온다.

**4 피부 발진 관찰 — A 강**
- sub: `마취간호사` → `신규 순회간호사`
- personality: `관찰이 세심함` → `성실하지만 경험이 적음`
- speakingStyle: `발견을 바로 알린다` → `무엇을 찾아야 하는지 묻는다`
- tagline: `Lift the drape edge and check her skin for any flushing or hives.` → `Anesthesia asked me to check her skin — what am I looking for?`
- brief: `마취 중 피부 발진을 관찰하세요.` → `피부를 보러 가는 신규 동료에게 어떤 변화를 어디서 찾을지 알려 주세요.`
- 이유: 지금은 상대가 시킨 일(홍조·두드러기 보기)을 학습자가 그대로 되돌려 시킨다. 새 tagline에서는 마취과가 요청했다는 사실이 남고 4.0·4.1이 답이 된다. 수술포를 걷어 살피는 것은 순회간호사의 일이다(F19).
- 버린 선택지: B. 마취간호사로 두면 4.0 「찾아보세요」가 계속 지시로 남는다.
- 단점: 4.1대로 신규가 수술포 밑을 들추면 무균 영역을 건드릴 수 있다. 스크럽과 먼저 맞춘다는 말을 why나 뉘앙스에 넣어야 한다.

#### 상황 5~9

**5 산소 공급 준비 — A 중** (seed만 받아도 된다)
- sub: `마취간호사` → `마취 테크`(**새 값**)
- personality `준비성이 철저함`은 그대로 둔다.
- speakingStyle: `준비물을 점검한다` → `무엇을 준비할지 묻는다`
- tagline: `Let's have high-flow oxygen ready in case her airway reacts.` → `Anesthesia sent me in to help set up — what do you want ready for her?`
- 이유: 회로와 백(5.1)은 마취기의 부품이다. 점검은 마취 제공자나 마취 테크가 한다(F20). 순회간호사가 마취간호사에게 이것을 점검하라고 시키는 말은 어색하다. 마취 테크는 그 일을 실제로 하는 사람이다.
- 버린 선택지: 신규 순회간호사로 바꾸는 안은 버렸다. 순회간호사가 마취 회로를 점검한다고 가르치게 된다. 상대를 두고 C로 푸는 안은 문장 둘이 바뀐다(아래).
- 단점: 마취 테크는 마취 제공자의 지시를 받는다(F20). 순회간호사가 시키는 꼴이 완전히 사라지지는 않는다. 그래서 tagline에 「마취과가 보냈다」를 넣었다. 마취 테크가 없는 병원도 있다.
- 새 값을 받지 않으면: 상대는 두고 B + C로 간다. tagline은 `I want to be ready in case her airway reacts — can you give me a hand?`, 5.0은 `Are we set up for 100 percent oxygen in case we need it?`, 5.1은 `Are the circuit and the bag ready?`로 한다.

**6 저혈압·빈맥 초기 — B 강** (K3과 따로 정할 수 있다)
- tagline: `Her pressure's dropping and she's tachycardic, this could be an early reaction.` → `I'm tied up at her airway — what are her numbers doing?`
- speakingStyle: `수치와 판단을 함께 전한다` → `손이 묶여 수치를 불러 달라고 한다`
- 이유: 혈압·심박수는 간호사가 알려도 되는 관찰이다. 기준 선 ④에 따라 tagline에서 뺐다. 「초기 반응」도 6.2의 질문이 먼저 묻게 비워 두었다.
- 버린 선택지: A(동료 간호사). 6.1의 수액과 6.2의 질문은 마취과 쪽에 해야 뜻이 있다.
- 단점: 마취간호사가 모니터를 바로 앞에 두고 수치를 묻는 셈이다. 그래서 기도에 손이 묶였다는 이유를 넣었다. 수치 보고를 늘 순회간호사가 하는 것은 아니다.

**7 기관지 경련 감시 — A 강** (seed만 받아도 된다)
- sub: `마취과 의사` → `선임 순회간호사`
- personality: `청진 소견에 민감함` → `상황 판단이 빠름`
- speakingStyle: `소견을 단호히 전한다` → `방을 살피며 필요한 것을 묻는다`
- mood: `worried` → `neutral`(약. 아직 상황을 모르는 사람이다)
- tagline: `I'm hearing wheeze and the peak pressures are up, watch for bronchospasm.` → `Just checking on your room — is everything okay in here?`
- goals 2: `환기 저항 증가를 보고하고 대응을 시작한다` → `환기 저항 증가를 알리고 도움을 더 부른다`
- 이유: 청진과 백의 저항은 마취과만 느끼는 소견에 가깝다. 순회간호사도 기도압 경보와 마취과의 말로 상황을 안다. 그것을 방 밖의 선임에게 전하고 도움을 더 부르는 일은 간호사의 몫이다. 세 문장이 그대로 이어진다.
- 버린 선택지: 의사를 두고 7.1을 `Is it getting hard to ventilate her?`, 7.2를 `I'm worried about bronchospasm — should we escalate?`로 바꾸는 안. 마취과와 말하는 연습은 남지만 keyPhrase 둘이 바뀌고, 7.0은 여전히 의사가 이미 들은 소리를 알리는 말이 된다.
- 단점: 마취과에 직접 말하는 장면이 하나 준다. 7.1은 직접 환기하는 사람의 말처럼 들린다. 비keyPhrase 7.4 `call anesthesia`는 마취과가 이미 방에 있는 장면과 맞지 않아 2단계에서 고친다.

**8 원인 물질 중단 — A 강** (K5와 따로 정할 수 있다)
- sub: `마취간호사` → `신규 순회간호사`
- personality: `즉각 행동함` → `경험이 적어 당황함`
- speakingStyle: `명령형으로 지시한다` → `본 것을 다급하게 알리고 할 일을 묻는다`
- tagline: `Stop the antibiotic infusion now, it may be the trigger.` → `She turned red right after that bag went up, and anesthesia knows — what do I do?`
- brief: `아나필락시스가 의심되면 원인 물질을 즉시 중단하세요.` → `아나필락시스가 의심되는 순간, 당황한 신규 동료에게 원인 물질부터 중단하게 하세요.`
- 이유: 지금은 「항생제를 멈춰라」를 들은 학습자가 그 사람에게 「멈춰라」를 되돌려 말한다. 멈추기는 누구나 하는 말이라 8.0은 살린다. 새 tagline은 약 이름을 말하지 않아서 8.0 `whatever we just started`와 8.1이 새 정보가 된다.
- 버린 선택지: B. 마취간호사로 두면 8.1(잠그고 교체)과 8.2(라텍스 치우기)가 지시로 남는다.
- 단점: 백을 누가 걸었는지는 tagline에서 말하지 않았다. 수술 전 항생제를 마취과와 간호사 가운데 누가 거는지 확인하지 못했기 때문이다(F22). tagline이 길다. 「마취과도 안다」를 빼면 짧아지지만, 마취과에 알리지 않은 채 간호사끼리 처리하는 장면이 된다.

**9 항생제 유발 반응 — B + C 강** (**9.1·9.2와 함께 정하는 편이 좋다**)
- tagline: `She reacted right after the cefazolin, let's treat this as antibiotic anaphylaxis.` → `She was fine a minute ago — what went in right before this?`
- personality: `인과를 빠르게 추론함` → `직전에 들어간 약부터 따짐`
- speakingStyle: `판단 근거를 밝힌다` → `무엇이 들어갔는지 짧게 묻는다`
- goals 2: `원인을 중단하고 대응 경로를 시작한다` → `주입을 멈추고, 대응 경로를 시작할지 묻는다`
- 이유: 지금은 의사가 결론까지 내려 9.0이 되풀이가 된다. 새 tagline은 순회간호사가 가장 잘 아는 것, 곧 방금 무엇이 들어갔는지를 묻는다.
- 버린 선택지: A(신규 간호사). 8과 장면이 같아지고, 9.2의 「경로 시작」을 신규와 정하는 꼴이 된다.
- 단점: 상대가 의사로 남아서 9.1·9.2를 바꾸지 않으면 의사에게 지시하는 말이 그대로 남는다. 마취과 의사가 직전에 들어간 약을 묻고 9.1이 간호사가 주입을 멈추는 말이라, 간호사가 항생제를 맡았다는 전제에 선다. 그 전제는 확인하지 못했다(F22).

#### 상황 10~14

**10 근이완제 반응 — A 강**
- sub: `마취과 의사` → `신규 순회간호사`
- personality: `약물 반응에 밝음` → `배우려는 태도`
- speakingStyle: `감별 논리를 설명한다` → `들은 말이 맞는지 이유를 묻는다`
- tagline: `This started seconds after the rocuronium, so suspect an NMBA reaction.` → `Anesthesia thinks it was the muscle relaxant — can that really do this?`
- brief: `근이완제(NMBA) 유발 반응을 감별하고 대응하세요.` → `근이완제(NMBA)가 왜 의심되는지 신규 동료에게 설명하고, 약과 시각을 기록하게 하세요.`
- goals 1: `근이완제를 유력한 원인으로 감별한다` → `근이완제가 의심되는 이유를 설명한다`
- 이유: 마취과 의사에게 「근이완제는 주된 원인이에요」라고 설명하는 것은 거꾸로다. 새 tagline은 의심한 사람이 마취과라는 점을 남긴다. 진단은 마취과가, 설명과 기록은 간호사가 한다.
- 버린 선택지: B. 의사가 `What did we give right before this?`라고 물어도 10.0은 답이 되지 않는다. C는 10.0·10.1 둘을 새로 써야 한다.
- 단점: 위기 중에 신규에게 설명하는 장면이라 여유로워 보인다. 원인을 확정하는 것은 나중의 검사다. why에서 「의심」이라고 밝혀야 한다.

**11 조영제·라텍스 감별 — B 중**
- tagline: `We gave contrast and there's latex in the room, let's work out which is the culprit.` → `None of my drugs explain this — what else could it be?`
- speakingStyle: `가능성을 따져 말한다` → `약을 하나씩 빼 보고 다른 노출을 묻는다`
- 이유: 지금 tagline은 11.0의 두 후보를 먼저 다 말한다. 조영제와 라텍스는 수술 필드 쪽 노출이라 순회간호사가 마취과보다 잘 알 수 있다. 11.0은 그 정보를 질문으로 내놓는다.
- 버린 선택지: A. 원인을 함께 좁히는 상대는 의사여야 한다.
- 단점: 11.1은 의사에게 지식을 말하는 문장으로 남는다. `often`이 있고 새 정보로 들릴 수 있어 유지를 권한다. 새 tagline은 마취 약을 모두 배제한 것처럼 들린다. 실제로는 이 시점에 배제하기 어렵다.

**12 중증도 등급 사정 — B + C 중** (**tagline과 12.3은 2단계에서 함께 본다**)
- tagline: `Let's grade this reaction so we match the treatment to the severity.` → `My hands are full — can you read me the grading off the card?`
- speakingStyle: `등급 기준을 짚는다` → `카드를 읽어 달라고 하고 판단은 직접 한다`
- goals 1: `반응의 중증도를 등급으로 사정한다` → `카드의 등급 기준을 읽어 중증도를 맞춰 본다`
- 이유: 등급의 뜻을 마취 제공자에게 설명하는 말이, 카드를 읽어 주는 사람의 말이 된다(F18). 간호사가 맡을 수 있는 역할이다. 지금 tagline은 12.3과 세 단어 이상 같고, 「등급부터」라는 순서도 치료를 늦춘다(F4).
- 버린 선택지: A(신규 간호사)로 바꾸면 간호사끼리 등급과 용량을 정하는 장면이 된다.
- 단점: 미국 매뉴얼(SEM)에는 등급 단계가 없다(F3). 등급표가 붙은 카드는 영국·호주 쪽에 가깝다. 미국 병원을 배경으로 하면 낯설 수 있다. 12.1은 카드 읽기를 넘어 판단을 말한다.

**13 수액 부하 대응 — A 강** (K9와 따로 정할 수 있다)
- sub: `마취간호사` → `동료 간호사`
- personality `신속하게 움직임`은 그대로 둔다.
- speakingStyle: `행동을 재촉한다` → `도우러 와서 할 일을 묻는다`
- tagline: `She needs volume, let's bolus fluids wide open through both lines.` → `Anesthesia wants fluids in fast — how can I help?`
- 이유: 지금은 「두 라인을 활짝 열자」에 「두 라인을 활짝 열어라」로 답한다. 새 tagline에는 마취과의 오더가 있어서 13.0·13.2가 오더를 나눠 실행하는 말이 된다.
- 버린 선택지: C. 13.0을 `Both IVs are wide open.`으로 바꾸면 보고가 되지만, 13.1이 마취 제공자에게 하는 설명으로 남는다.
- 단점: 13.0은 「빨리 넣어라」를 「두 라인 모두 끝까지 열어라」로 넓힌다. 오더의 범위를 넘는다는 지적이 나올 수 있다. 13.3(굵은 라인 추가)도 같은 기준으로 2단계에서 본다.

**14 이상성 반응 감시 — A 중**
- sub: `PACU 간호사` → `신규 회복실간호사`
- personality: `재발을 경계함` → `환자가 좋아져 마음을 놓음`
- speakingStyle: `주의사항을 강조한다` → `다음 단계로 가도 되는지 묻는다`
- mood: `worried` → `neutral`(약)
- tagline: `She looks better now, but let's watch closely for a biphasic rebound.` → `She looks great now — can I start her discharge paperwork?`
- 이유: 지금은 상대가 「이상성 반응」을 먼저 말해 14.0·14.1이 되풀이가 된다. 새 tagline의 질문에는 14.0(이유)과 14.1(답)이 바로 이어진다.
- 버린 선택지: B. 경험 있는 PACU 간호사로 두고 같은 질문을 하게 하면 상대가 기본을 모르는 사람이 된다.
- 단점: 퇴실은 간호사 둘이 정하는 일이 아니다. 마취과의 감시 시간 지시(SEM 최소 6시간)가 있어야 한다. why나 뉘앙스에서 밝힌다. 심한 반응 뒤라면 회복실이 아니라 중환자실로 가는 일이 많다(F8).

#### 상황 15~20

**15 아나필락시스 쇼크 — A + C 강** (**15.0·15.1은 seed와 함께 정한다**)
- sub: `마취과 의사` → `동료 간호사`
- personality: `위기에서 지휘함` → `침착하게 손을 보탬`
- speakingStyle: `짧고 강하게 지시한다` → `상황을 짧게 묻고 바로 움직인다`
- mood: `panic` → `worried`(약)
- tagline: `She's in anaphylactic shock, call it, we're running the algorithm now.` → `I'm here for your break — what's going on in here?`
- goals 1: `아나필락시스 쇼크를 선언하고 알고리즘을 시작한다` → `마취과가 선언한 아나필락시스 쇼크를 동료에게 알리고 알고리즘을 시작하게 한다`
- 이유: 지금은 의사가 선언한 쇼크를 학습자가 의사에게 다시 선언하고 에피와 산소를 지시한다. 막 들어온 동료에게는 상황 알리기, 멈추기, 도움 요청이 모두 자연스럽다.
- 버린 선택지: 의사를 두고 셋을 모두 바꾸는 안. 15.0 `Should I get the epi drawn for anaphylactic shock?`, 15.1 `I'm stopping all triggers — are we at 100 percent oxygen?`, 15.2 `I'm calling for help and starting the algorithm.` 대화는 되지만 keyPhrase 셋이 모두 바뀐다.
- 단점: 위기에 교대하러 온 동료라는 설정이 한가로워 보인다. 지휘하는 마취과 의사가 화면에서 사라진다. 15.2의 도움 요청이 세 번째에 나와 늦어 보인다.

**16 epinephrine 투여 — B + C 강** (**16.0과 함께 정한다**)
- tagline: `Give epinephrine now and let's titrate to her response.` → `I've got the epi, and I need someone to keep track for me.`
- speakingStyle: `용량을 복창한다` → `투여할 때마다 짧게 알린다`
- brief: `epinephrine를 투여하고 반응에 맞춰 조정하세요.` → `epinephrine 투여를 복창하고 기록하며, 반복 투여 여부를 확인하세요.`
- goals 1: `epinephrine를 정확한 용량과 경로로 투여한다` → `투여 용량과 시각을 복창하고 기록한다`
- goals 2: `반응에 따라 반복 투여를 조정한다` → `반응이 없으면 반복 투여할지 묻는다`
- skills: `epi 투여`·`용량 조정` → `투여 기록`·`반복 투여 확인`(`폐쇄루프 확인`은 그대로)
- 이유: 지금은 마취간호사가 학습자에게 투여를 시키고, 학습자는 다시 `Push epi`라고 시킨다. 누가 넣는지 알 수 없다. 새 seed는 약을 마취간호사의 손에 두고 학습자를 기록자로 정한다. 복창은 학습자의 몫이라 지금의 speakingStyle은 학습자를 묘사하고 있었다.
- 버린 선택지: A. 동료 간호사에게 `Push epi`라고 시키는 장면은 더 나쁘다. 학습자가 직접 넣는 안은 미국에서 가능한 범위를 확인하지 못해 버렸다(F1-2).
- 단점: 제목이 「epinephrine 투여」인데 학습자는 투여하지 않는다. 투여하는 말을 배우려던 학습자에게는 약해 보일 수 있다.

**17 순환 허탈 CPR 준비 — A 강** (seed만 받아도 된다. K15는 seed가 있어야 한다)
- sub: `마취과 의사` → `동료 간호사`
- personality: `결단이 빠름` → `행동이 빠름`
- speakingStyle: `역할을 지정한다` → `맡을 일을 묻는다`
- tagline: `She's losing her pulse, get the code cart and be ready to start compressions.` → `The code cart's here — where do you want me?`
- 이유: 지금은 의사가 맥박·카트·압박을 다 말하고 학습자가 되돌려 시킨다. 압박 준비와 패드 부착은 간호사끼리 나누는 일이다.
- 버린 선택지: 의사를 두고 셋을 모두 바꾸는 안. 17.0 `Pulse is fading, I'm ready to start compressions.`, 17.1 `I'm getting the defibrillator pads on now.`, 17.2 `Can you assign roles and say who owns the airway?`
- 단점: **맥박이 사라지기를 기다리는 장면으로 남는다 [안전].** 세 지침이 모두 수축기 혈압 50 미만이면 압박을 시작하라고 한다(F14). 제목·brief·goals의 「대비·준비」는 두되, why·뉘앙스와 17.3에서 시작 기준을 밝혀야 한다. 역할 배정은 원래 리더의 몫이다.

**18 기도 부종 폐쇄 — A 강** (K16과 따로 정할 수 있다)
- sub: `마취과 의사` → `마취 테크`(**새 값**). 새 값을 받지 않으면 `동료 간호사`로 한다. tagline과 나머지는 그대로 쓸 수 있다.
- personality: `기도 위기에 숙련됨` → `장비를 빨리 찾아옴`
- speakingStyle: `필요한 장비를 지시한다` → `상황을 묻고 가져올 것을 받아 적는다`
- mood: `panic` → `anxious`(약)
- tagline: `Her airway is swelling shut, we need to secure it before we lose it.` → `I can grab whatever you need — what's going on with her?`
- 이유: 18.0은 의사가 방금 본 소견을 되풀이하고, 18.1은 의사에게 카트를 가져오라고 시킨다. 어려운 기도 카트를 가져오는 사람에게 하면 셋이 모두 맞는다.
- 버린 선택지: 의사를 두면 18.1 `I'm getting the difficult airway cart and a smaller tube.`, 18.2 `Do you want a surgical airway set up in case we can't intubate?`로 둘을 바꿔야 하고 18.0은 되풀이로 남는다.
- 단점: 「기도가 부어 닫힌다」는 마취과가 본 소견이다. 학습자는 전하는 사람인데 직접 본 것처럼 들린다. 더 작은 튜브를 고르는 것도 마취과의 결정이다.

**19 난치성 쇼크 승압 — B + C 중** (K17~K19와 함께 정하는 편이 좋다)
- tagline: `She's not responding to epi, let's start a vasopressor infusion.` → `I'm still pushing epi — help me get the next step ready.`
- speakingStyle: `다음 수를 지시한다` → `다음 준비를 맡긴다`
- brief: `난치성(refractory) 쇼크에 승압제로 대응하세요.` → `난치성(refractory) 쇼크에 쓸 승압제를 확인하고 준비를 도우세요.`
- goals 1: `난치성 쇼크를 인지하고 승압제 지속 투여를 시작한다` → `난치성 쇼크를 인지하고 어떤 승압제를 지속 투여할지 묻는다`
- goals 2: `병용 약물과 수액을 함께 조율한다` → `병용 약물이 필요한지 묻고 수액을 이어 간다`
- 이유: 지금 tagline은 19.0의 두 요점(반응 없음, 지속 투여)을 먼저 말하고 19.4와도 세 단어가 같다. 새 tagline은 다음 준비를 요청해서 19.0~19.2의 묻기와 보고가 요청에 응하는 말이 된다.
- 버린 선택지: A. 약을 고르는 말은 간호사끼리 할 수 없다.
- 단점: 상대가 결정을 미루는 것처럼 들린다. 실제로는 의사가 승압제를 바로 지정하는 일이 많다. 문장만 바꾸고 tagline을 두어도 대화는 된다. 그래서 seed의 강약은 중이다.

**20 위기 후 중환자 이송 — A 중** (seed만 받아도 된다. K20은 seed가 있어야 한다)
- sub: `마취간호사` → `동료 간호사`
- personality `이송을 꼼꼼히 챙김`은 그대로 둔다.
- speakingStyle: `준비물을 확인한다` → `다음 할 일을 묻는다`
- tagline: `She's stabilized but fragile, let's set up a safe transfer to the ICU.` → `Her pressure's been holding — should I call PACU for a spot?`
- 이유: 지금 tagline은 중환자실 이송을 먼저 말해 20.0이 되풀이가 된다. 새 질문에는 20.0이 바로잡는 답이 되고, 20.1·20.2가 준비를 나누는 말이 된다.
- 버린 선택지: 마취간호사를 두고 20.1 `I'll keep the drips running while you keep the airway secured.`, 20.2 `I'll bring epi and the transport monitor for the trip.`로 바꾸는 안. 둘이 바뀌고 20.0은 마취 제공자에게 행선지를 정해 주는 말로 남는다.
- 단점: 행선지는 마취과와 집도의가 정한다. 학습자가 정한 것처럼 들릴 수 있어 why에서 「정해진 계획을 전한다」를 밝힌다.

### 9-2. keyPhrase 문장 결정

바꾸기를 권하는 문장은 **20개**다. **강 5**(K6·K8·K12·K13·K17) · **중 10**(K1·K3·K4·K5·K7·K10·K11·K14·K18·K19) · **약 5**(K2·K9·K15·K16·K20).

- 대안 en·chunks는 `verify_lesson_content.py`의 V5·V8·V9 함수를 모두 통과했다. words는 `word_appears`로 확인했다(`_reviewA_or-anaphylaxis_alt.txt`).
- 모든 K에 공통인 연쇄: 그 문장의 정본 keyPhrases·why·distractors, 문장을 그대로 쓴 단어 예문(아래에 id로 적음), 그 문장을 쓴 뉘앙스가 함께 바뀐다. 저작 중인 A·B 파일은 열지 않아서 뉘앙스 쪽 연쇄는 세지 못했다.

#### 바꾸기를 권하는 문장

**K1 · 1.1 — 바꾸기, 중 [사실]** (**seed 1을 받을 때만 쓴다**)
- 지금: `Latex is still a common cause in the OR.`
- 문제: 라텍스는 예전보다 덜 흔하고 NAP6에서는 0건이었다(F6). 「여전히 흔하다」는 지금 추세와 맞지 않는다.
- 대안: `Latex is a less common cause now, but still a risk.`
- chunks: `Latex is` / `a less common cause` / `now` / `, but still a risk` / `.` · words: latex·common·cause(그대로)
- ko: 라텍스는 이제 덜 흔한 원인이지만 여전히 위험해요.
- 단점: 미국 단일 기관 자료에는 18%도 있다(검색 요약). 기관에 따라 여전히 흔할 수 있다. 문장이 길어지고 힘이 빠진다.
- 연쇄: w-common·w-cause 예문. 1.2의 `these`가 라텍스까지 가리키는 듯 들릴 수 있는데, 이것은 지금도 같다.

**K2 · 5.0 — 바꾸기, 약** (seed 5를 받지 않으면 질문 꼴로)
- 지금: `Set up for 100 percent oxygen if needed.`
- 문제: `if needed`는 「필요해지면 준비하라」로 읽힌다. 미리 준비하는 말은 `in case`다.
- 대안: `Set up for 100 percent oxygen in case we need it.`
- chunks: `Set up` / `for 100 percent oxygen` / `in case` / `we need it` / `.` · words: 그대로
- ko: 필요할 때를 대비해 100퍼센트 산소를 준비해 두세요.
- 단점: 현장에서는 지금 문장도 잘 통한다. 뜻을 또렷하게 할 뿐이다.
- 연쇄: w-set·w-percent 예문. seed 5를 두면 `Are we set up for 100 percent oxygen in case we need it?`로 한다.

**K3 · 6.1 — 바꾸기, 중 [범위]**
- 지금: `Let's open the fluids and tell the surgeon.`
- 문제: 수액을 여는 결정을 간호사가 마취 제공자 앞에서 정한다. 집도의에게 알리는 것은 간호사가 바로 할 일이다.
- 대안: `I'll tell the surgeon — want me to open the fluids?`
- chunks: `I'll tell` / `the surgeon` / `— want me` / `to open the fluids` / `?` · words: 그대로
- ko: 집도의에게는 제가 알릴게요. 수액을 열까요?
- 단점: 위기에서 한 박자 느려진다. `Let's`는 제안이라 지금 문장도 심한 월권은 아니다.
- 연쇄: w-open·w-fluid·w-surgeon 예문.

**K4 · 7.2 — 바꾸기, 중 [범위]** → **요청서에서 유지로 정했다. 아래 새 en은 쓰지 않는다.** ko는 §5-2.
- 지금: `This looks like bronchospasm, let's escalate.`
- 문제: 진단은 마취과의 말이다. 원인을 말할 때는 걱정이나 질문으로 한다는 기준에 걸린다.
- 대안: `I'm worried about bronchospasm, let's escalate.`
- chunks: `I'm worried` / `about bronchospasm` / `, let's escalate` / `.` · words: 그대로
- ko: 기관지 경련이 걱정돼요, 도움을 더 부릅시다.
- 단점: `looks like`도 이미 추정이라 차이가 크지 않다.
- 연쇄: w-bronchospasm·w-escalate 예문. 의사를 상대로 두면 뒷부분을 `— should we escalate?`로 한다.

**K5 · 8.1 — 바꾸기, 중 [안전]**
- 지금: `Clamp the antibiotic and swap the line.`
- 문제: `swap the line`은 정맥로를 빼고 새로 잡는 말로도 읽힌다. 바꿀 것은 약이 든 수액 세트다. 정맥로는 에피네프린과 수액을 넣을 길이라 지켜야 한다(F9).
- 대안: `Clamp the antibiotic and swap the IV tubing.`
- chunks: `Clamp the antibiotic` / `and swap` / `the IV tubing` / `.` · words: clamp·antibiotic·swap·iv(line을 빼고 iv를 더한다. line은 4번 더 쓰인다)
- ko: 항생제를 잠그고 수액 세트를 교체하세요.
- 단점: `line`을 튜빙까지 넓게 부르는 사람도 많다. 병원에 따라서는 틀린 말이 아니다.
- 연쇄: w-clamp·w-swap·w-line 예문. 8.3 `Switch to a fresh IV line`도 같은 문제라 2단계에서 함께 고친다.

**K6 · 9.1 — 바꾸기, 강 [범위]** (seed 9와 함께가 좋다)
- 지금: `Stop the infusion and note the dose and time.`
- 문제: 주입을 멈추고 적는 것은 간호사 자신의 일인데 의사에게 시킨다.
- 대안: `I'm stopping the infusion and noting the dose and time.`
- chunks: `I'm stopping` / `the infusion` / `and noting` / `the dose and time` / `.` · words: 그대로
- ko: 주입을 멈추고 용량과 시각을 기록할게요.
- 단점: 마취과가 건 약이면 마취과가 멈춘다. 이 문장은 간호사가 항생제를 맡았을 때 맞고, 누가 거는지는 확인하지 못했다(F22). 의사에게 시키는 지금 문장은 어느 쪽이든 문제다.
- 연쇄: w-infusion·w-note·w-dose 예문.

**K7 · 9.2 — 바꾸기, 중 [범위]** (seed 9와 함께가 좋다)
- 지금: `Let's start the anaphylaxis pathway.`
- 문제: 진단을 내리고 치료 경로를 시작하는 것은 마취과의 결정이다.
- 대안: `Should we start the anaphylaxis pathway?`
- chunks: `Should we` / `start` / `the anaphylaxis pathway` / `?` · words: 그대로
- ko: 아나필락시스 대응 경로를 시작할까요?
- 단점: 바로 시작해야 하는 순간에 질문이 된다. 위기 매뉴얼을 쓰자고 묻는 것은 SEM도 권하는 말이라 약점은 작다.
- 연쇄: w-pathway 예문.

**K8 · 12.1 — 바꾸기, 강 [사실]**
- 지금: `She has hypotension, so this is at least grade three.`
- 문제: 저혈압만으로는 2등급이다. 3등급은 **심한** 저혈압이다(F2).
- 대안: `She has severe hypotension, so this is at least grade three.`
- chunks: `She has` / `severe hypotension` / `, so this is` / `at least grade three` / `.` · words: 그대로
- ko: 심한 저혈압이 있으니 최소 3등급이에요.
- 다른 안: `She has hypotension, so this is at least grade two.`(chunks `She has hypotension` / `, so this is` / `at least` / `grade two` / `.`). 사실은 맞지만 12.0이 1등급과 3등급만 말해서 2등급이 갑자기 나온다.
- 단점: 등급 체계마다 경계가 다르다. 「심한」의 기준 수치는 문장에 없다. 등급을 매기는 것은 마취과의 판단이라, 카드 기준에 맞춰 보는 말이라는 설명이 why에 있어야 한다.
- 연쇄: w-hypotension 예문. ko의 「심한」에 맞춰 distractorsKo도 바꾼다.

**K9 · 13.2 — 바꾸기, 약**
- 지금: `Squeeze the bags and get pressure lines ready.`
- 문제: 빠르게 넣는 도구의 이름은 `pressure bag`이다. `pressure lines`는 동맥관 감시 줄로도 읽힌다(F21).
- 대안: `Squeeze the bags and get pressure bags ready.`
- chunks: `Squeeze the bags` / `and get` / `pressure bags ready` / `.` · words: squeeze·bag·pressure·ready(line이 빠진다. 4번 더 쓰인다)
- ko: 백을 짜고 가압백을 준비하세요.
- 단점: `bags`가 두 번 나와 어색하다. `pressure lines`가 틀렸다고 확인한 것은 아니다.
- 연쇄: w-squeeze 예문.

**K10 · 15.0 — 바꾸기, 중 [범위]** (**seed 15와 함께 정한다**)
- 지금: `This is anaphylactic shock, get the epi drawn.`
- 문제: 간호사가 쇼크를 선언하고 약을 뽑으라고 지시한다. or-malignant-hyperthermia에서 같은 꼴을 `Anesthesia has declared malignant hyperthermia — …`로 바꾼 전례가 있다.
- 대안: `Anesthesia says it's anaphylactic shock — get the epi drawn.`
- chunks: `Anesthesia says` / `it's anaphylactic shock` / `— get` / `the epi drawn` / `.` · words: anaphylactic·shock·epi·draw + anesthesia
- ko: 마취과에서 아나필락시스 쇼크라고 해요. 에피를 뽑아 두세요.
- 단점: 용량과 농도가 없는 약 준비 지시라는 점은 남는다. 문장이 길어져 위기의 힘이 약해진다.
- 연쇄: w-anaphylactic·w-shock·w-draw 예문. **seed 15를 고치지 않으면 쓰면 안 된다.** 의사에게 「마취과가 쇼크래요」라고 말하게 된다.

**K11 · 15.1 — 바꾸기, 중 [범위]** (**seed 15와 함께 정한다**)
- 지금: `Stop all triggers and go 100 percent oxygen.`
- 문제: 산소 농도는 마취기에서 마취 제공자가 정한다(F15). `go 100 percent oxygen`은 줄인 말이라 어색하기도 하다.
- 대안: `Stop all triggers while anesthesia goes to 100 percent oxygen.`
- chunks: `Stop` / `all triggers` / `while anesthesia goes` / `to 100 percent oxygen` / `.` · words: 그대로 + anesthesia
- ko: 마취과가 100퍼센트 산소로 올리는 동안 유발 요인을 모두 중단하세요.
- 단점: 문장이 길어진다. 동료가 멈출 수 있는 것은 간호사 쪽 약과 라텍스뿐이다.
- 연쇄: 예문은 없다. seed 15를 고치지 않으면 쓰면 안 된다.

**K12 · 16.0 — 바꾸기, 강 [범위·안전]** (**seed 16과 함께 정한다**)
- 지금: `Push epi and note the dose and time.`
- 문제: 순회간호사가 마취 제공자에게 용량 없이 에피네프린을 넣으라고 시킨다. 누가 넣고 누가 적는지도 섞여 있다.
- 대안: `Tell me when you push epi, and I'll note the dose and time.`
- chunks: `Tell me` / `when you push epi` / `, and I'll note` / `the dose and time` / `.` · words: 그대로 + tell
- ko: 에피를 넣을 때 말해 주세요. 용량과 시각을 기록할게요.
- 단점: 투여를 배우려던 문장이 기록하는 문장이 된다.
- 연쇄: 예문은 없다. w-push는 남는다.

**K13 · 16.1 — 바꾸기, 강 [범위]**
- 지금: `Repeat every few minutes if she doesn't respond.`
- 문제: 반복 투여를 간호사가 정한다.
- 대안: `Do you want to repeat it every few minutes if she doesn't respond?`
- chunks: `Do you want` / `to repeat it` / `every few minutes` / `if she doesn't respond` / `?` · words: 그대로
- ko: 반응이 없으면 몇 분마다 반복할까요?
- 단점: 지침의 간격은 1~2분이라(F11) `every few minutes`는 느슨하다. 문장이 길다.
- 연쇄: w-repeat·w-minute·w-respond 예문.

**K14 · 16.2 — 바꾸기, 중**
- 지금: `Read the dose back so we're closed-loop.`
- 문제: 되읽는 쪽은 듣는 사람, 곧 기록하는 학습자다. 투여하는 사람에게 되읽으라고 하면 순서가 뒤집힌다(F12).
- 대안: `I'll read the dose back so we're closed-loop.`
- chunks: `I'll read` / `the dose back` / `so we're closed-loop` / `.` · words: 그대로
- ko: 폐쇄루프가 되도록 제가 용량을 되읽을게요.
- 단점: `closed-loop`는 교육에서 쓰는 말이라 현장에서는 덜 말한다. 이 점은 지금도 같다.
- 연쇄: w-back·w-closedloop 예문.

**K15 · 17.2 — 바꾸기, 약** (seed 17을 받을 때만 쓴다)
- 지금: `Assign roles, someone owns the airway.`
- 문제: 수술실에서 기도는 이미 마취과가 맡고 있다. `someone`이라고 하면 정해지지 않은 것처럼 들린다. 역할 배정은 리더의 몫이라 동료에게 명령하기도 어색하다.
- 대안: `Let's assign roles — anesthesia owns the airway.`
- chunks: `Let's assign roles` / `— anesthesia` / `owns the airway` / `.` · words: 그대로 + anesthesia
- ko: 역할을 나눕시다. 기도는 마취과가 맡아요.
- 단점: 압박과 기록을 누가 맡는지는 여전히 없다.
- 연쇄: w-assign·w-role·w-own 예문. 의사를 상대로 두면 `Can you assign roles and say who owns the airway?`로 한다.

**K16 · 18.2 — 바꾸기, 약**
- 지금: `Be ready for a surgical airway if we can't intubate.`
- 문제: K2와 같다. 미리 준비하는 말에는 `in case`가 맞다.
- 대안: `Be ready for a surgical airway in case we can't intubate.`
- chunks: `Be ready` / `for a surgical airway` / `in case` / `we can't intubate` / `.` · words: 그대로
- ko: 삽관이 안 될 때를 대비해 외과적 기도 확보를 준비하세요.
- 단점: 비keyPhrase 18.4 `Have a backup plan ready in case we can't intubate.`와 끝이 같아진다. 18.4를 2단계에서 다르게 써야 한다.
- 연쇄: w-surgical·w-intubate 예문.

**K17 · 19.0 — 바꾸기, 강 [범위]** (seed 19와 함께가 좋다)
- 지금: `She's refractory, we need an epi or norepi drip.`
- 문제: 난치성이라는 판단과 약 선택을 간호사가 의사에게 정해 준다.
- 대안: `If she's refractory, do you want an epi or norepi drip?`
- chunks: `If she's refractory` / `, do you want` / `an epi` / `or norepi drip` / `?` · words: refractory·epi·norepi·drip(need가 빠진다. 6번 더 쓰인다)
- ko: 난치성이면 에피와 노르에피 중 어느 것을 지속 점적할까요?
- 단점: 약을 둘로 좁혀 묻는다. 바소프레신을 쓰는 곳도 있다.
- 연쇄: w-refractory·w-norepi·w-drip 예문. 지금 tagline과 함께 쓰면 「난치성이면」이 의사가 막 한 말을 되풀이한다.

**K18 · 19.1 — 바꾸기, 중 [범위]**
- 지금: `Consider glucagon if she's on beta blockers.`
- 문제: 내용은 맞지만(F13) 의사에게 약을 고려하라고 시키는 말이다.
- 대안: `Should we consider glucagon if she's on beta blockers?`
- chunks: `Should we` / `consider` / `glucagon` / `if she's on beta blockers` / `?` · words: 그대로
- ko: 베타차단제를 쓰고 있다면 글루카곤을 고려할까요?
- 단점: `Consider …`는 위기 매뉴얼을 읽어 주는 말투로는 맞다. 매뉴얼을 읽는 장면이라면 그대로 둘 수 있다.
- 연쇄: w-consider·w-glucagon·w-betablocker 예문.

**K19 · 19.2 — 바꾸기, 중**
- 지금: `Keep the fluids running alongside the pressor.`
- 문제: 수액을 이어 가는 것은 간호사도 할 수 있는 일인데 의사에게 시킨다. 묶음 14에서 `Get suction and oxygen ready.`를 `I'm getting …`으로 바꾸도록 권한 것과 같은 꼴이다.
- 대안: `I'll keep the fluids running alongside the pressor.`
- chunks: `I'll keep` / `the fluids running` / `alongside the pressor` / `.` · words: 그대로
- ko: 승압제를 쓰는 동안 수액은 제가 계속 흘려보낼게요.
- 단점: 수액량을 정하는 것은 마취과다. 오더 없이 이어 간다고 들릴 수 있다.
- 연쇄: w-alongside·w-pressor 예문.

**K20 · 20.1 — 바꾸기, 약** (seed 20을 받을 때만 쓴다)
- 지금: `Keep the drips running and the airway secured.`
- 문제: 기도를 지키는 것은 마취과의 몫인데 동료 간호사에게 함께 시킨다.
- 대안: `Keep the drips running while anesthesia keeps the airway secured.`
- chunks: `Keep` / `the drips running` / `while anesthesia` / `keeps the airway secured` / `.` · words: 그대로 + anesthesia
- ko: 마취과가 기도를 지키는 동안 지속 점적을 유지하세요.
- 단점: 지속 점적도 이송 중에는 마취과가 관리하는 곳이 많다. `keep`이 두 번 나온다.
- 연쇄: 예문은 없다. 마취간호사를 상대로 두면 `I'll keep the drips running while you keep the airway secured.`로 한다.

#### 유지를 권하지만 단점이 있는 문장

en은 그대로 둔다. 「유지할 때 고칠 것」은 2단계나 저작 수정에서 할 일이다.

| 문장 | 지금 en | 알려진 단점 | 유지하는 이유 | 유지할 때 고칠 것 |
|---|---|---|---|---|
| 0.2 | `I'll flag these in the room for everyone.` | `these`가 앞 문장 없이는 무엇인지 모른다 | 간호사의 일이고 0.0·0.1 뒤에서는 뜻이 통한다 | ko(§5-2) |
| 1.0 | `NMBAs and antibiotics are top triggers.` | 미국에서는 항생제가 먼저다(F5). 순서를 순위로 들을 수 있다 | 순위를 말하지 않아 틀리지 않다 | why에 지역에 따라 1위가 다르다고 밝힌다 |
| 1.2 | `Watch closely right after we give these.` | 라텍스 뒤에 오면 `these`가 모호하다 | 투여 직후를 보라는 내용이 맞다 | why에 근이완제와 항생제를 가리킨다고 적는다 |
| **2.1** | `Let's have a syringe drawn up and labeled.` | 마취과 몫의 약 준비를 간호사가 먼저 말한다 | **seed 2를 받으면** 요청에 응하는 말이 된다 | seed 2를 받지 않으면 `Do you want a syringe drawn up and labeled?`(chunks `Do you want` / `a syringe` / `drawn up` / `and labeled` / `?`)로 바꾼다. ko는 §5-2 |
| 3.0·3.1 | `Call out any sudden drop…` · `Watch the heart rate and end-tidal CO2.` | 감시의 주된 책임은 마취과다. 호기말 이산화탄소가 첫 징후인 일은 드물다(F16) | 신규 간호사에게 하는 말로는 맞다(seed 3) | why에 마취과와 함께 본다고 밝힌다. 가장 먼저 오는 징후라고 쓰지 않는다 |
| 4.0 | `Look for flushing, hives, or wheals.` | 두드러기와 팽진은 거의 같은 것이라 겹친다 | 틀린 말이 아니고 단어 카드가 셋으로 갈려 있다 | why에서 팽진은 두드러기의 부푼 자국이라고 구분한다 |
| 4.1 | `Check areas the drapes are hiding.` | 무균 영역을 건드릴 수 있다 | 가려진 피부를 놓치는 것이 실제 문제다(F17) | why에 스크럽과 맞춘 뒤 본다고 적는다 |
| **4.2** | `Skin signs can be the first clue.` | 발진이 첫 징후인 일은 드물고 심한 반응에서 특히 드물다(F17). 피부가 깨끗하면 안심할 위험이 있다 **[안전]** | `can be`라 틀리지 않다 | why에 「피부가 깨끗해도 아나필락시스일 수 있다」를 반드시 넣는다. 더 확실히 하려면 `Skin signs can be the first clue, or never show.`가 있다 |
| 5.1 | `Check the circuit and the bag are ready.` | 마취기 점검은 순회간호사의 일이 아니다 | 마취 테크에게 하는 말로는 맞다(seed 5) | seed 5를 받지 않으면 `Are the circuit and the bag ready?`로 바꾼다 |
| 7.0·7.1 | `There's wheezing…` · `It's getting hard to ventilate her.` | 청진과 백의 저항은 마취과가 느끼는 소견이다. 직접 환기하는 사람처럼 들린다 | 방 밖의 동료에게 상황을 전하는 말로는 맞다(seed 7) | why에 마취과의 말과 기도압 경보로 안다고 적는다. seed 7을 받지 않으면 7.1을 `Is it getting hard to ventilate her?`로 바꾼다 |
| 8.0 | `Stop whatever we just started.` | 멈추면 안 되는 약까지 멈출 수 있다 | 멈추기는 누구나 바로 하는 말이다 | why에 정맥로는 지킨다고 적는다 |
| 8.2 | `Remove any latex from contact too.` | `from contact`가 어색하다 | 뜻이 통하고 내용이 맞다(F10). 바꾸면 w-contact의 쓰임이 0이 된다 | ko(§5-2) |
| 9.0 | `The timing points to the antibiotic.` | 원인을 짚는 말이라 단정으로 들릴 수 있다 | `points to`는 의심이고 시각 정보는 간호사가 갖고 있다 | why에 확정은 나중의 검사라고 밝힌다. ko(§5-2) |
| 10.0·10.1 | `NMBAs are a leading cause…` · `Onset right after induction…` | 의사에게 하면 기초 지식 설명이다. `fits the picture`는 감별하는 말투다 | 신규에게 하는 설명으로는 맞다(seed 10) | seed 10을 받지 않으면 두 문장을 새로 써야 한다 |
| 11.1 | `Latex reactions often build more slowly.` | 의사에게 지식을 말한다. 조영제와 직접 견준 자료는 찾지 못했다(F7) | `often`이 있어 맞다 | why에 빠르게 오는 예도 있다고 적는다 |
| 12.0 | `Grade one is skin only, grade three is life-threatening.` | 2등급과 4등급이 빠져 12.1을 스스로 가려내기 어렵다 | 내용이 맞다(F2) | why에 2등급과 4등급을 한 줄로 보탠다 |
| **12.2** | `The grade drives the epi dose and route.` | 경로는 정맥로와 감시 여부가 더 크게 정한다(F3). 등급을 쓰지 않는 미국 매뉴얼도 있다. `drives`가 「결정한다」로 들린다 | 등급에 따라 용량이 달라지는 것은 맞다 | why에 정하는 사람은 마취과라고 밝힌다. ko(§5-2). 더 좁히려면 `The grade helps guide the epi dose.`가 있으나 w-drive의 쓰임이 0이 된다 |
| 13.0 | `Run both IVs wide open.` | 속도를 정하는 것은 마취과다. 심장이 약한 환자에게는 다르다 | 마취과의 오더를 나누는 말로는 맞다(seed 13) | seed 13을 받지 않으면 `Both IVs are wide open.`으로 바꾼다 |
| 13.1 | `She may need liters, not milliliters.` | 양을 넘겨짚는 말처럼 들린다 | `may`가 있고 SEM도 여러 리터가 필요할 수 있다고 적는다 | why에 양은 반응을 보며 마취과가 정한다고 적는다 |
| 14.1 | `Keep her monitored and don't rush the discharge.` | 얼마나 볼지가 없다 | 방향이 맞다(F8) | why에 병원 기준과 마취과 지시를 따른다고 적는다 |
| 14.2 | `Have epi and fluids stay at the bedside.` | `have … stay`가 어색하다. `Keep epi and fluids at the bedside.`가 자연스럽다 | 뜻이 통하고 w-stay를 가르친다 | chunks(§9-3), ko(§5-2) |
| **15.2** | `Call for help and start the algorithm.` | 도움 요청이 세 번째에 나와 늦다 **[안전]**. 알고리즘을 시작하는 것은 마취과다 | 도움 요청은 누구나 하는 말이다 | order에서 도움 요청이 뒤로 밀리지 않게 한다(2단계). seed 15를 받지 않으면 `I'm calling for help and starting the algorithm.` |
| **17.0** | `Pulse is fading, prep for compressions.` | **압박을 미루는 말로 들릴 수 있다 [안전].** 맥박이 남아 있어도 수축기 혈압이 50 미만이면 바로 시작한다(F14) | 「준비」까지는 맞고 동료를 움직이는 말로 짧고 분명하다 | why·뉘앙스에 시작 기준을 넣고 17.3을 고친다. 더 확실히 하려면 `Pulse is fading, get on the chest for compressions.`가 있으나 w-prep의 쓰임이 0이 된다 |
| 17.1 | `Get the defibrillator pads on now.` | 의사에게 하면 지시다 | 패드를 붙이는 것은 간호사의 일이고 지침과 맞는다 | seed 17을 받지 않으면 `I'm getting the defibrillator pads on now.` |
| 18.0 | `The airway is edematous and closing.` | 마취과가 본 소견이다. 직접 본 것처럼 단정한다 | 카트를 가져올 사람에게 상황을 전하는 말로는 맞다(seed 18) | why에 마취과의 소견을 전한다고 적는다 |
| 18.1 | `Get the difficult airway cart and a smaller tube.` | 튜브 크기는 마취과가 고른다 | 카트를 부르는 것은 누구나 바로 한다 | seed 18을 받지 않으면 `I'm getting the difficult airway cart and a smaller tube.` |
| 20.0 | `She needs ICU-level monitoring after this.` | 행선지를 정하는 것은 마취과와 집도의다 | 계획을 동료에게 전하는 말로는 맞고 지침과도 맞는다(F8) | why에 정해진 계획을 전한다고 적는다 |
| 20.2 | `Bring epi and the transport monitor for the trip.` | 이송 약을 챙기는 것은 마취과인 곳이 많다. `trip`이 가볍다 | 준비물을 나누는 말로 맞다 | ko(§5-2). seed 20을 받지 않으면 `I'll bring epi and the transport monitor for the trip.` |

en에 단점이 없는 keyPhrase: 0.0, 0.1, 2.0, 2.2, 3.2, 5.2, 6.0, 6.2, 10.2, 11.0, 11.2, 14.0. 이 가운데 0.0·2.0·2.2·14.0은 ko만 고친다(§5-2).

### 9-3. keyPhrase chunks 구 경계

en은 그대로 두고 자르는 자리만 바꾼다. 결정 없이 할 수 있다. 아래 대안은 모두 V5·V8·V9 함수를 통과했다(`_reviewA_or-anaphylaxis_alt.txt`의 「chunks만」). 마침표·물음표 토막은 표에서 뺐다. K로 en을 바꾸는 문장은 §9-2의 chunks를 쓴다.

**구를 끊은 것(고친다) — 6개**

| 문장 | 지금 | 대안 | 이유 |
|---|---|---|---|
| 2.2 | `The code cart` / `is right outside` / `the door` | `The code cart` / `is` / `right outside the door` | `outside the door`가 갈라졌다 |
| 6.0 | `Pressure's falling` / `and heart rate's` / `climbing` | `Pressure's` / `falling` / `and heart rate's climbing` | 주어와 동사가 갈라졌다 |
| 7.0 | `There's wheezing` / `and rising` / `airway pressures` | `There's` / `wheezing` / `and rising airway pressures` | `rising`이 꾸미는 말과 갈라졌다 |
| 7.1 | `It's getting hard` / `to ventilate` / `her` | `It's getting` / `hard` / `to ventilate her` | 목적어가 떨어졌다 |
| 8.0 | `Stop` / `whatever we` / `just started` | `Stop` / `whatever` / `we just started` | 주어와 동사가 갈라졌다 |
| 14.2 | `Have epi` / `and fluids stay` / `at the bedside` | `Have` / `epi and fluids` / `stay` / `at the bedside` | `epi and fluids`가 갈라졌다 |

**약한 것(고치면 좋다) — 6개**

| 문장 | 지금 | 대안 | 이유 |
|---|---|---|---|
| 2.0 | `Where's the epi` / `if we need it` / `fast` | `Where's` / `the epi` / `if we need it fast` | `fast`가 혼자 남는다 |
| 3.2 | `Early recognition` / `buys us` / `time` | `Early recognition` / `buys` / `us time` | `time`이 혼자 남는다. 대안도 아주 자연스럽지는 않다 |
| 4.1 | `Check areas` / `the drapes` / `are hiding` | `Check` / `areas` / `the drapes are hiding` | 꾸미는 절이 갈라졌다 |
| 5.1 | `Check the circuit` / `and the bag` / `are ready` | `Check` / `the circuit and the bag` / `are ready` | 주어 둘이 갈라졌다 |
| 17.1 | `Get the defibrillator pads` / `on` / `now` | `Get` / `the defibrillator pads` / `on now` | `on`이 혼자 남는다 |
| 18.0 | `The airway is` / `edematous` / `and closing` | `The airway` / `is edematous` / `and closing` | 동사와 보어가 갈라졌다. 지금도 뜻은 통한다 |

**K를 받지 않을 때만 고친다 — 5개**

| 문장 | 지금 | 대안 |
|---|---|---|
| 16.1 | `Repeat every few minutes` / `if she` / `doesn't respond` | `Repeat` / `every few minutes` / `if she doesn't respond` |
| 16.2 | `Read the dose back` / `so we're` / `closed-loop` | `Read` / `the dose back` / `so we're closed-loop` |
| 18.2 | `Be ready` / `for a surgical airway` / `if we can't` / `intubate` | `Be ready` / `for a surgical airway` / `if` / `we can't intubate` |
| 19.1 | `Consider glucagon` / `if she's` / `on beta blockers` | `Consider` / `glucagon` / `if she's on beta blockers` |
| 20.1 | `Keep the drips running` / `and the airway` / `secured` | `Keep` / `the drips running` / `and the airway secured` |

나머지 keyPhrase의 자르기는 구와 맞는다.

### 9-4. 함께 정해야 하는 짝

| 짝 | 한쪽만 받으면 |
|---|---|
| **K1 ↔ seed 1** | K1만 받으면 tagline(라텍스가 흔한 원인)과 학습자 말(이제 덜 흔함)이 어긋난다 |
| **2.1 유지 ↔ seed 2** | seed를 받지 않으면 2.1은 요청받지 않은 약 준비다. 질문 꼴로 바꿔야 한다 |
| **K10·K11 ↔ seed 15** | K만 받으면 마취과 의사에게 「마취과가 쇼크래요」라고 말한다. seed만 받으면 대화는 되지만 간호사가 쇼크를 선언한다 |
| **K12 ↔ seed 16** | K만 받으면 「지금 넣으세요」라는 지시에 「넣을 때 말해 주세요」로 답한다. seed만 받으면 기록할 사람을 찾는 상대에게 투여를 지시한다 |
| **K15 ↔ seed 17** | K만 받으면 마취과 의사 앞에서 「기도는 마취과가」라고 3인칭으로 말한다 |
| **K20 ↔ seed 20** | K만 받으면 마취간호사 앞에서 「마취과가 기도를」이라고 3인칭으로 말한다 |
| K6·K7 ↔ seed 9(함께가 좋다) | K만 받으면 의사가 이미 정한 경로를 「시작할까요?」라고 묻는다. seed만 받으면 의사에게 지시하는 말이 남는다 |
| K17~K19 ↔ seed 19(함께가 좋다) | K만 받으면 「난치성이면」이 되풀이로 들린다. seed만 받으면 간호사가 약을 정한다 |
| K2 ↔ seed 5, K4 ↔ seed 7 | seed를 받지 않으면 K는 질문 꼴(각 K의 연쇄 줄)로 써야 한다 |

나머지(K3·K5·K8·K9·K13·K14·K16)는 seed와 따로 정할 수 있다.

### 9-5. 21상황 이어 읽기 — `tagline → X.0 → X.1 → X.2`

제안 tagline과 대안 en을 다 쓴 뒤 처음부터 끝까지 이어 읽었다. 전문은 `_reviewA_or-anaphylaxis_tagchk.txt`에 상황마다 「둘 다 · seed만 · 문장만」으로 있다. 기호는 ○ 이어진다 · △ 되지만 흠이 있다 · ✗ 이어지지 않거나 문제가 남는다.

| 상황 | 둘 다 받을 때 | 한쪽만 받을 때 |
|---|---|---|
| 0 | ○ 출발 전 짚을 것 → 알레르기 읽기 → 항생제·라텍스 묻기 → 방에 표시 | K 없음. seed를 받지 않으면 상대의 제안을 되풀이한다 |
| 1 | ○ 무엇이 일으키나 → 근이완제·항생제 → 라텍스는 덜 흔함 → 투여 직후 보기. `these`가 조금 모호하다 | seed만 △(틀린 추세가 남음) · 문장만 ✗(tagline과 어긋남) |
| 2 | △ 에피를 준비하고 싶다 → 어디 있나 → 뽑아 두고 라벨 → 카트는 문밖. 에피의 위치를 물은 학습자가 카트 위치를 스스로 말해, 사이에 상대의 답이 있어야 자연스럽다. 지금도 같다 | K 없음. seed를 받지 않으면 ✗(2.0 되풀이, 2.1 요청 없음) |
| 3 | ○ 무엇을 봐야 하나 → 혈압 급락 → 심박수·이산화탄소 → 일찍 알면 시간을 번다 | K 없음. seed를 받지 않으면 ✗ |
| 4 | ○ 무엇을 찾나 → 홍조·두드러기 → 수술포 밑 → 첫 단서일 수 있다 | K 없음. seed를 받지 않으면 ✗ |
| 5 | ○ 무엇을 준비할까 → 100% 산소 → 회로와 백 → 흡인기 | seed만 ○ · 문장만 △(`in case`가 두 번 나오고 지시가 남음) |
| 6 | ○ 수치가 어떤가 → 떨어지고 오른다 → 집도의에게 알리고 수액을 물음 → 아나필락시스인가 | seed만 ○(수액은 제안 꼴) · 문장만 ✗(6.0·6.2 되풀이) |
| 7 | ○ 방은 괜찮나 → 쌕쌕거림·기도압 → 환기가 힘들다 → 걱정된다, 도움을 부르자 | seed만 ○ · 문장만 ✗(셋 다 되풀이) |
| 8 | ○ 백이 걸린 직후 붉어졌다 → 멈춰라 → 잠그고 수액 세트 교체 → 라텍스 치우기 | seed만 △(정맥로를 빼는 말로 들림) · 문장만 ✗(지시를 되돌림) |
| 9 | ○ 직전에 무엇이 들어갔나 → 시점은 항생제 → 멈추고 기록 → 경로를 시작할까 | seed만 △(의사에게 지시) · 문장만 ✗(이미 정한 것을 물음) |
| 10 | ○ 근이완제가 정말 그럴 수 있나 → 주된 원인 → 유도 직후라 맞다 → 약과 시각 기록 | K 없음. seed를 받지 않으면 ✗ |
| 11 | ○ 내 약으로는 설명이 안 된다 → 조영제인가 라텍스인가 → 라텍스는 느리다 → 치우고 시각 기록 | K 없음. seed를 받지 않으면 ✗(11.0 되풀이) |
| 12 | ○ 카드의 등급을 읽어 달라 → 1·3등급 → 심한 저혈압이니 3등급 → 용량이 달라진다 | seed만 △(사실 오류가 남음) · 문장만 △(등급부터 매기자는 말이 남음) |
| 13 | ○ 수액을 빨리, 무엇을 도울까 → 두 라인 활짝 → 리터 단위 → 가압백 | seed만 ○ · 문장만 ✗(같은 말 되돌리기) |
| 14 | ○ 퇴실 서류를 시작할까 → 몇 시간 뒤 다시 온다 → 서두르지 마라 → 에피와 수액을 곁에. 첫 답이 「아니요」 없이 이유부터 나온다 | K 없음. seed를 받지 않으면 ✗(14.0 되풀이) |
| 15 | ○ 무슨 일인가 → 마취과가 쇼크래요, 에피 → 유발 요인 중단 → 도움 요청·알고리즘. 도움 요청이 늦다 | seed만 △(간호사가 쇼크를 선언하고, 동료 간호사에게 산소 100%를 시킨다) · 문장만 ✗(의사에게 「마취과가 쇼크래요」) |
| 16 | ○ 내가 에피를 들고 있다, 기록할 사람 → 넣을 때 말해 달라 → 반복할까 → 되읽겠다 | seed만 ✗ · 문장만 ✗(16.0). 16.1·16.2만 바꾸는 것은 된다 |
| 17 | ○ 카트가 왔다, 어디 설까 → 압박 준비 → 패드 → 역할, 기도는 마취과. 압박 시작 기준이 없다 | seed만 ○ · 문장만 ✗(3인칭) |
| 18 | ○ 무슨 일인가 → 기도가 닫힌다 → 카트와 작은 튜브 → 외과적 기도 대비 | seed만 ○ · 문장만 ✗(의사에게 지시) |
| 19 | ○ 다음 준비를 도와 달라 → 에피·노르에피 중 무엇 → 글루카곤 → 수액은 내가 | seed만 ✗(간호사가 약을 정함) · 문장만 △(「난치성이면」 되풀이) |
| 20 | ○ 회복실에 자리를 잡을까 → 중환자실 감시가 필요하다 → 점적 유지, 기도는 마취과 → 에피와 모니터 | seed만 ○ · 문장만 ✗(3인칭) |

**제안 tagline과 105문장의 대조:** 세 단어가 이어서 겹치는 곳은 1(`in the OR`, 1.1의 지금 문장) 하나뿐이고, K1을 받으면 사라진다. 다른 상황의 문장과 겹치는 곳은 없다. 5는 5.0·5.3과 `set up`이 겹치지만 질문과 답이라 되풀이가 아니다. 14는 14.1과 `discharge`가 겹치는데 질문의 말을 받는 것이다.

**2단계로 넘긴 것(§4·§5에서 판정했다):** order 첫 줄 대조, 비keyPhrase 문장(§0 끝의 목록), 새 tagline이 카드 오답을 정답으로 만들지 않는지(저작 파일을 합친 뒤 확인).
---

## 10. 요청서에 없는 keyPhrase·seed 제안

**없다.** 새로 바꾸자고 할 keyPhrase en이나 seed 값은 나오지 않았다. 아래는 결과 검토에서 보라고 남기는 관찰이다.

- **8.1 `… swap the IV tubing.`의 근거가 약하다(§2의 8번).** NAP6 권고 20은 콜로이드를 주던 중일 때만 수액 세트 교체를 말한다(F9). 항생제에 그대로 적용한 지침 원문은 찾지 못했다. 간호 자료는 「약이 든 줄을 완전히 분리하고 정맥로를 유지」라고 적어 방향은 같다. 틀린 말은 아니어서 바꾸자고 하지 않는다. 교체 단계의 why에 「지침이 정한 단계」라고 쓰지 않으면 된다.
- **17.3의 새 en에는 시작 기준의 수치가 없다.** 요청서는 기준을 「why와 비keyPhrase 17.3에 넣는다」고 했다. 이 문서는 17.3의 **why**에 넣는 것으로 읽었다. en `Don't wait for the pulse to disappear to start chest compressions.`만 읽으면 혈압과 상관없이 바로 압박하라는 말로 들릴 수 있다. 독립 리뷰가 볼 곳이다.
- **17.0·4.2·15.2는 why와 order로 보완했다.** 보완 뒤에도 압박이나 도움 요청이 늦어지는 말로 읽히는지는 독립 리뷰가 따로 판정한다(요청서). 대안 en은 §9-2 유지 표에 있다.

---

## 11. 교체 단계용 값 — 새 keyPhrase en에 기대는 것

수정 단계에 넣으면 V2에 걸리거나 옛 en과 어긋난다. BRIEF의 데이터에 없는 것만 적었다.

**words** (`wordsGone` 말고 더하는 것)

| 문장 | 새 words | 더하는 단어 |
|---|---|---|
| 15.0 | w-anesthesia, w-anaphylactic, w-shock, w-epi, w-draw | w-anesthesia |
| 15.1 | w-stop, w-trigger, w-anesthesia, w-percent, w-oxygen | w-anesthesia |
| 16.0 | w-tell, w-push, w-epi, w-note, w-dose | w-tell |
| 17.2 | w-assign, w-role, w-anesthesia, w-own, w-airway | w-anesthesia |
| 20.1 | w-drip, w-run, w-anesthesia, w-airway, w-secure | w-anesthesia |

13.2와 19.0은 `wordsGone`대로 빼기만 한다. **8.1도 `w-line`을 빼기만 하고 `w-iv`는 더하지 않는 편이 낫다. BRIEF는 더하라고 적어 두 문서가 다르다.** IV 카드의 ko가 「정맥 라인」(W5)인데 여기서 `IV tubing`은 수액 세트라, 지킬 것과 바꿀 것을 가르는 8.3과 엇갈린다. w-iv는 8.3에 있어 8상황의 단어 수는 그대로다.

**빈칸**: 새 13.2 `Squeeze the bags and get pressure bags ready.`에는 `bags`가 두 번 나온다. 지금 빈칸 정답 `bags`는 쓸 수 없으니 `Squeeze`나 `ready`로 옮긴다. 5.0(`needed`)과 8.1(`line`)도 정답이 새 en에 없다.

**goal**: 16.2를 2에서 **1**로 바꾼다. 새 goals 1이 「투여 용량과 시각을 복창하고 기록한다」이고 16.2가 복창하는 말이다. 바꾼 뒤 16은 1번 셋(16.0·16.2·16.4), 2번 둘(16.1·16.3)이 된다. en이 바뀌는 16.3은 2가 맞다. 19.4(`a second pressor`)는 1(어떤 승압제를 쓸지 묻는다)로 두었다. 새 goal 2의 「병용 약물」로도 볼 수 있지만 그 말은 글루카곤(19.1)을 가리킨다고 읽었다.

**예문·exKo를 새 en·ko로 바꾸는 카드**

1.1 common, cause · 5.0 set, percent · 6.1 open, fluid, surgeon · 8.1 clamp, swap · 9.1 infusion, note, dose · 9.2 pathway · 12.1 hypotension · 13.2 squeeze · 15.0 anaphylactic, shock, draw · 16.1 repeat, respond · 16.2 back, closed-loop · 17.2 assign, role, own · 18.2 surgical, intubate · 19.0 refractory, norepi, drip · 19.1 consider, glucagon, beta blocker · 19.2 alongside, pressor

- **line 카드는 예문을 옮긴다.** 새 8.1에 `line`이 없다. S3의 새 8.3 `Leave her IV line in, and switch only the tubing.` · 「정맥 라인은 그대로 두고 수액 세트만 바꾸세요.」를 쓴다. 이 값은 수정 단계에서 먼저 넣어도 된다.

**why**: 12.1(§5-4의 교체 단계 표).

---

## 12. 검토 B에 넘길 것

B 문서는 21상황을 다 썼다(21:36 저장본). B의 사본 위에 이 문서의 값을 얹어 다시 검사했다(`_reviewA_or-anaphylaxis_withB.py`).

**en이 바뀌는 비KP 13문장.** B는 이 가운데 11문장의 distractorsKo·blank·decoy를 **옛 en** 기준으로 고쳤다(8.3·12.3은 고친 것이 없다). 13문장 모두 새 en으로 다시 써야 한다. B가 17.3에 쓴 why도 옛 en의 `if`를 설명하므로 S10의 값을 쓴다.

| 문장 | 빈칸 정답이 새 en에 남는가 | decoy 자리가 남는가 | distractorsKo |
|---|---|---|---|
| 6.4 | 남는다(early) | 남는다 | 물음 꼴로 새로 |
| 7.4 | **없다**(call) | **없다** | 새로 |
| 8.3 | 남는다(IV) | **없다** | 새로. 정맥로를 빼거나 새로 잡는 말 금지 |
| 9.3 | 남는다(began) | 남는다 | 「~고 있어요」 꼴로 |
| 9.4 | 남는다(cause) | 남는다 | 물음 꼴로 |
| 11.3 | **없다**(faster) | **없다** | 물음 꼴로 |
| 12.3 | **없다**(grade → grades) | **없다** | 새로. 치료를 미루는 말 금지 |
| 16.3 | 남는다(reacting) | 남는다 | 새로. 안심 쪽 말 금지 |
| 16.4 | 남는다(route) | 남는다 | 「~할게요」 꼴로 |
| 17.3 | 남는다(pulse) | **없다** | 새로. 압박을 미루는 말 금지 |
| 18.4 | 남는다(backup) | **없다** | 「첫 시도 전」을 뒤집지 않기 |
| 19.3 | 남는다(drip) | 남는다 | 복창 + 물음 꼴로. 약·용량 바꾸기 금지 |
| 19.4 | 남는다(responding) | 남는다 | 물음 꼴로 |

**B의 값을 얹은 뒤 남는 V18·V20 지적**
- 수정 단계: 7.4·11.3·12.3은 빈칸 정답이 새 en에 없다(V18). 7.4·8.3·9.4·17.3·19.3은 오답 ko의 길이가 어긋난다(V20). 모두 위 13문장 안이다.
- 교체 단계에서 더해지는 것: V18은 5.0·8.1·13.2, V20은 5.0·6.1·15.0·15.1·16.0·18.2·20.1이다.
- keyPhrase ko만 바꾼 문장(0.2·2.1·7.2·10.1)과 6.3은 B의 새 오답으로 풀린다. 오답에 남은 「그녀의」도 B의 사본에는 없다. **B의 값을 빼고 A의 ko만 넣으면 다시 걸린다.**

**why가 겹치는 곳**: B도 4.2·8.0·12.2의 why를 이 문서와 같은 값으로 적었다. 다른 것은 17.3 하나다.

---

## 13. 종합

| 절 | 개수 | CRITICAL | HIGH | MEDIUM | LOW |
|---|---|---|---|---|---|
| 문장 en(§5-1) | 13 | 2 | 5 | 6 | 0 |
| 문장 ko(§5-1 끝) | 4 | 0 | 0 | 0 | 4 |
| words 태그(§5-1 끝) | 2 | 0 | 0 | 0 | 2 |
| keyPhrase ko(§5-2) | 13 | 0 | 0 | 5 | 8 |
| why(§5-4) | 24 | 0 | 3 | 9 | 12 |
| order(§5-5) | 21 | 0 | 8 | 10 | 3 |
| 단어(§3) | 19 | 0 | 1 | 6 | 12 |
| slider·swap(§4-1) | 15 | 0 | 1 | 5 | 9 |
| context(§4-2) | 6 | 0 | 0 | 1 | 5 |
| **합계** | **117** | **2** | **18** | **42** | **55** |

context의 C1은 7장을 묶어 하나로 셌다. §7의 품사 표 37단어(LOW)와 §11의 교체 단계용 값은 개수에 넣지 않았다.

**확인하지 못한 것**
- 조영제와 라텍스 반응의 속도를 직접 견준 자료(F7), 조영제 반응 시각의 원문(F24).
- 항생제를 멈춘 뒤 수액 세트를 바꾸라고 정한 지침 원문(F9). 콜로이드와 간호 자료만 있다.
- 수술 전 항생제를 누가 거는지(F22), 유도 전에 에피네프린을 미리 뽑아 두는지(F23).
- 쓰던 약 백을 검사용으로 남기는 관행(order 8).
- 미국에서 CRNA가 순회간호사에게 투여를 지시할 수 있는지(F1-2).

**검증한 것과 하지 않은 것.** 수정 단계 뒤와 교체 단계 뒤 두 상태에서 V2·V5·V8·V9, 단어·뉘앙스·order 검사, 고아 단어, 같은 ko를 확인했다. B의 사본에 얹은 상태에서도 같다. 남는 지적은 §12의 B 몫(V18·V20)뿐이다. 영어의 자연스러움과 임상 판단은 읽어서 본 것이고 원어민이나 임상가의 확인은 받지 않았다. order 17장의 en 예시는 낱말 수만 셌다.
