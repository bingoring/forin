# or-anaphylaxis — A 검토

> **1단계(2026-12-22): §0·§5-2·§9만 썼다.** 저작 전 원본(`base-or-anaphylaxis.yaml`)과 seed(`in-or-anaphylaxis.json`, 정본 persona)만 봤다. 나머지 절은 A·B를 합친 뒤 2단계에서 채운다.
> - base에는 order가 없다. **tagline과 order 첫 줄의 대조는 2단계로 넘긴다.** 여기서는 X.0~X.2로 이어지는지만 봤다.
> - 저작 중인 파일(`or-anaphylaxis.A.yaml`·`.B.yaml`, `add_*`·`build_*`)은 열지 않았다. 정본과 seed 파일은 고치지 않았다.
> - 확인 스크립트: `_reviewA_or-anaphylaxis_alt.py`(대안 en·chunks의 V5·V8·V9와 words), `_reviewA_or-anaphylaxis_tagchk.py`(제안 tagline과 105문장의 겹침). 출력은 같은 이름의 `.txt`에 있다.

표시: **[안전]** 그대로 따라 하면 실무에서 문제가 된다 · **[범위]** 간호사 몫이 아니다 · **[사실]** 지침·원문과 다르다. 강약은 강 / 중 / 약이다.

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

**한계:** 등급과 용량, 글루카곤의 근거는 영국·호주·뉴질랜드 지침이다. 직접 읽은 미국 임상 원문은 SEM 하나다. AAAAI·ACAAI 실무 지침과 ASA 문서의 본문은 읽지 않았다.

**2단계로 넘기는 사실**(keyPhrase 아님): 12.3(F4), 17.3(F14), 8.3 `Switch to a fresh IV line`(F9), 16.3·19.3·19.4·7.4(약을 정하는 말), 11.3(F7), 14.4(감시 시간), 9.4(원인 단정), 6.4(아나필락시스로 보는 말), 3.3 `Tell me`의 상대.

---

## 5-2. keyPhrase 문장의 ko만

en은 그대로 두고 ko만 고친다. 결정 없이 할 수 있다. ko를 바꾸면 그 문장의 `distractorsKo` 둘을 새 ko에 맞춘다. §9-2에서 en을 바꾸는 문장의 ko는 여기에 넣지 않았다.

| 문장 | 지금 ko | 새 ko | 이유 |
|---|---|---|---|
| 0.0 | 유도 전에 그녀의 알레르기를 다시 읽어 확인해요. | 유도 전에 환자의 알레르기를 다시 읽어 확인해요. | 「그녀」는 우리말에서 어색하다 |
| 0.2 | 이걸 모두를 위해 방에 표시해 둘게요. | 모두가 알 수 있게 이 알레르기를 방에 표시해 둘게요. | 직역투이고 「이걸」이 무엇인지 드러나지 않는다 |
| 2.0 | 급하게 필요하면 에피가 어디 있나요? | 급하게 필요할 때 쓸 에피는 어디에 있나요? | 「필요하면 어디 있나요」는 뜻이 어긋난다 |
| 2.1 | 주사기를 미리 뽑아 표시해 둡시다. | 주사기에 미리 뽑아 두고 라벨을 붙여 둡시다. | `draw up` 「뽑아 두다」. 지금은 주사기를 뽑는 말로 읽힌다 |
| 2.2 | 코드 카트는 문 바로 밖에 있어요. | 응급 카트는 문 바로 밖에 있어요. | 공통 용어 |
| 8.2 | 라텍스도 접촉에서 모두 제거하세요. | 환자에게 닿는 라텍스도 모두 치우세요. | 직역투 |
| 9.0 | 시간 관계가 항생제를 가리켜요. | 시점을 보면 항생제가 의심돼요. | 직역투. `points to`는 단정이 아니라 의심이다 |
| 10.1 | 유도 직후 발현은 이 양상과 들어맞아요. | 유도 직후에 시작된 점이 이 양상과 들어맞아요. | 「발현」이 어렵다 |
| 12.2 | 등급이 에피 용량과 경로를 결정해요. | 등급에 따라 에피 용량과 경로가 달라져요. | 정하는 사람은 마취과다(F3) |
| 14.0 | 두 번째 파동이 몇 시간 뒤에 닥칠 수 있어요. | 반응이 몇 시간 뒤에 다시 올 수 있어요. | `second wave`의 직역 |
| 14.2 | 에피와 수액을 침상 곁에 두세요. | 에피와 수액을 침상 곁에 계속 두세요. | (약) `stay`의 뜻 |
| 20.2 | 이송 여정을 위해 에피와 이송용 모니터를 가져오세요. | 이송할 때 쓸 에피와 이송용 모니터를 챙겨 오세요. | 「이송 여정」이 어색하다 |

18.1 「어려운 기도 카트」는 정본의 다른 주제가 쓰는 말과 같아 그대로 둔다.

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

**K4 · 7.2 — 바꾸기, 중 [범위]**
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

**2단계로 넘기는 것:** order 첫 줄 대조, 비keyPhrase 문장(§0 끝의 목록), 새 tagline이 카드 오답을 정답으로 만들지 않는지(저작 파일을 합친 뒤 확인).
