# or-sterile-field — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-sterile-field.yaml`(A·B 합본, 검사 통과). 단어 179(base 197: 18개 삭제), 상황 21(문장 105, keyPhrase 63), 뉘앙스 63(slider 20 · context 21 · swap 21 · pair 1 · reel 0). 변경 목록 61건(삭제 18 · 단어 15 · 문장 words 28).
아래는 기계가 못 보는 것만 적었다. 대상 파일·정본은 수정하지 않았다. 확인용 스크립트·출력은 같은 폴더의 `_reviewA_or-sterile-field_*`(dump·sents·nuance·mech·chunks·mock·alts·kp).

표시: **[안전]** = 그대로 따라 하면 실무에서 문제. **[사실]** = AORN·CDC·CMS 원문과 다름. **★** = 꼭 바꿀 것. **(약)** = 권장.
문장 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓰고**, 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`, order 줄도 맞춘다(항목마다 적음). 문장 `ko`만 고치면 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓰고, 그 문장을 example로 쓰는 단어의 `exKo`를 같은 ko로 맞춘다.

**판정 기준(원문 대조, 조회일 2026-12-02 — 근거는 §2-1 표):** 미국 수술실 멸균 기법은 AORN 지침(본문 유료 — AORN이 낸 공개 요약 QuickView 2024를 원문으로 읽음), 중심정맥관은 CDC 2011, 즉시 사용 증기멸균 용어는 CMS S&C 14-44(2014)를 따른다. 필드 높이 아래로 내려간 것은 오염, 손은 허리 위, 비멸균자는 필드에서 "가능한 한 멀리"·열린 필드 위로 손을 뻗지 않음, 필드는 쓰기 직전에 펴고 바로 쓰지 않으면(지연) 덮음, 물기·손상·지표 이상이면 오염, 큰 무균 파괴는 즉시 바로잡고 기록·보고, "flash"는 낡은 말이고 IUSS는 기구 재고를 대신하지 않는다.

**대화 상대(persona, 정본 or.yaml 21개 전부 읽음):** 소독간호사 8(0 Rachel Kim·1 Marcus Lee·4 Thomas Reyes·6 Angela Moss·9 Nathan Cole·13 Olivia Grant·16 Daniel Ortiz·19 Vanessa Cho), 순회간호사 12(2·3·5·7·8·10·11·12·14·15·17·18), 외과의 1(20 Robert Fields).

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 2 | 소리·철자가 닮은 말을 골랐으나 **정답으로도 맞는 오답 2**(package ↔ `parcel`, equipment ↔ `implement`), **여성 비하 속어 `chick`**(w-check 오답이자 decoyChip), ko로 정답이 둘이 되는 것 2(gown ↔ `robe` '가운', onto ↔ `over` '~위로'). **품사가 다른 오답이 60단어**(+약한 것 2, §7 표) — 소리만 맞추느라 명사 자리에 동사·형용사를 넣은 것이 많다 |
| 2 distractorsKo·다른 뜻 | 3 | 길이 위반 0. 꼴로 정답이 드러나는 것 2(steady 오답이 형용사 `헐거운·늘어진`인데 ko는 부사 `안정되게`, cover ko만 `덮다, 덮개` 두 뜻), 두 오답이 같은 뜻 3(right `이따가·나중에`, doubt `확신·자신`, within `~밖에·~너머에`) |
| 3 cue | 3 | 정답 영어 노출 0. ko 낱말을 되풀이하기만 한 cue 9(스크립트 27건 중), 품사가 어긋난 풀이 1(mark), 다듬을 것 1(indicator) |
| 4 chips·decoyChips | 3 | **`chick`(w-check)** 하나가 ★. decoy로 정답 철자를 다른 경로로 만드는 조합 0. `cheat`·`beast`는 일상어라 둠 |
| 5 뉘앙스 사실 | 4 | 오염을 닦아 쓰기·의심을 넘기기·보고 미루기·은폐 동조를 정답으로 가르치는 곳 **0**. flash는 swap 17에서 '예전 말'로만 씀. 필드 덮기·높이·거리·물기·C-arm 모두 AORN과 맞음. swap 4 note가 slider 4와 부딪히고, slider 20 why에 '먼저 바로잡기'가 빠짐 |
| 6 뉘앙스 설계 | 3 | **slider 12 정답 둘**([1] `Please watch the drape.`이 KP 12.0의 말), **slider 4 축 없음**(정답만 맞는 서로 다른 세 사실), **context 9 어색한 장면이 다른 내용**. context 0·20은 같은 동료에게 정의를 읽어 주는 장면. 위치 분포는 고름(slider 7·6·7, swap 7·7·7, context 7·7·7) |
| 7 결정 11 | 3 | 변경 61건은 대체로 타당(ko 가르기·쉬운 단어). 놓친 것: 구 헤드워드 7(full-body·head to toe·put on·at least·account for·strike-through·street clothes), 형용사 헤드워드에 부사 문장 3(safe·slow·transparent), 뜻이 다른 태그 5(cover 12.1·hold 15.1·back 13.1·risk 9.3/19.2·break 3.2), ko 3(cover·establish·step), 카드 ko를 가른 뒤 예문 ko는 옛 말 6(pack·check·section·zone·note·quickly) |

---

## 2. 사실 오류·심각한 문제

1. **★ [불쾌] w-check `chick`** — distractorsEn과 decoyChips 둘 다. 여성을 낮춰 부르는 속어(core-safety-or W19와 같은 판정). → W1.
2. **★ 정답이 둘인 단어 오답** — package ↔ `parcel`(같은 뜻 '꾸러미'), equipment ↔ `implement`('도구·기구'). → W2·W3.
3. **★ [사실] 문장 17.3** `Flash sterilizing works, but it's not our first choice.`(keyPhrase 아님) — CMS S&C 14-44가 "outmoded"라고 한 낡은 말을 문장으로 가르친다. 뒤 절(첫 선택이 아님)은 맞다. → S1.
4. **★ slider 12 정답 둘** — [1] `Please watch the drape.`은 같은 상황 KP 12.0 `Watch the sterile drape as the C-arm moves in.`이 가르치는 말이라 틀린 보기로 둘 수 없다. → N1.
5. **★ slider 4 축 없음** — `The instruments are arranged.` · `The Mayo stand is set.` · `Everything is accounted for.`는 약→강이 아니라 서로 다른 일. 게다가 swap 4 정답 note는 "accounted for는 카운트 전에 쓰기 알맞다"라 slider 4 why("세지 않았는데 파악됐다고 하면 안 된다")와 부딪힌다. → N2·N3.
6. **★ context 9** — 어색한 장면이 같은 말을 다른 사람에게 한 것이 아니라 **다른 내용**(끝없이 망설이는 말). → C1.
7. **[사실] 상황 17 tagline** `…can we flash-sterilize it, or do we open a new set?`(정본·입력 JSON) — 낡은 말. 정본이라 사용자 결정. → §9 U1.
8. **틀린 ko(keyPhrase 포함)** — 17.0 sterilize를 `소독`(멸균이 맞음), 15.0·15.3·20.3 break를 `붕괴`, 2.2·10.4 clear를 `깨끗하게`, 3.4 `Let's grab`을 명령 `집어 오세요`로. → KO1~KO4·S4.
9. **정본 persona와 keyPhrase 화자가 어긋나는 상황** — 0·2·4·10·11·12·16(+18 일부). keyPhrase 63개는 모두 간호사의 말이지만, 상대(persona)가 그 말을 들을 사람이 아니다(예: 11 `The front of your gown is contaminated.`를 멸균 가운을 입지 않는 순회간호사에게). 정본이라 사용자 결정. → §9 U2.

**keyPhrase 화자 점검 결과(63개 전부):** 간호사가 아닌 사람(상대·집도의)이 할 말은 **0**. 저작 전에 본 후보 2.2 `Let me flip it in so my gloves stay clear.`는 물품을 여는 순회간호사의 말로 성립한다(여는 사람의 장갑이 멸균 장갑이 아니어도 "필드에 닿지 않게"라는 뜻이고, AORN은 물품을 필드에 안정되게 놓거나 소독간호사에게 건네라고 한다). 다만 같은 상황의 persona가 순회간호사라 학습자도 순회간호사가 되어 역할이 섞인다(U2). 대화 상대를 그 사람 앞에서 3인칭으로 부르는 KP 0(18.0 `The observer…`의 상대는 순회간호사, 참관자 본인 앞 3인칭은 context 18이 어색한 장면으로 가르침).

### 2-1. 사실 판정 근거(원문 대조)

조회일은 모두 **2026-12-02**. 출처 약칭:
- **QV** = AORN *Guideline Essentials Quick View: Sterile Technique*(© 2024 AORN) — https://higherlogicdownload.s3.amazonaws.com/APIC/e89a6354-34aa-472d-a7b2-0a2a7483b9e3/UploadedImages/Documents/AORN/Sterile_Technique/SterileTechnique_QuickView.pdf (AORN이 만든 공개 요약을 직접 읽음. 지침 본문은 유료라 못 봄)
- **AORN-05** = 2005 AORN 권고안 초안 재수록(Infection Control Today) — https://www.infectioncontroltoday.com/view/aorns-recommended-practices-maintaining-sterile-field-review-and-public-comment-through
- **APGO** = https://tools.apgo.org/basic-clinical-skills/sterile-technique-2017/
- **AORN-기사** = https://www.aorn.org/article/what-happens-to-a-sterile-setup-during-a-procedural-delay-in-the-or · https://www.aorn.org/article/2021-12-03-Guideline-for-Sterile-Technique
- **CDC** = CDC 2011 혈관 내 카테터 감염 예방 지침 권고 요약 — https://www.cdc.gov/infectioncontrol/guidelines/bsi/recommendations.html
- **CMS** = CMS S&C 14-44-Hospital/CAH/ASC(2014-08-29) 사본 — https://ascquality.org/wp-content/uploads/2024/02/CMS_Immediate_Use_Steam_Sterilization_Memo.pdf
- **ICT-14** = https://www.infectioncontroltoday.com/view/cms-backs-sterilization-terminology-change

| # | 대상 | 원문 | 판정 | 확인 수준 |
|---|---|---|---|---|
| F1 | 가운 멸균 범위 — KP 11.1 `Only the front from chest to waist stays sterile.` | AORN-05: 앞면은 가슴에서 멸균 필드 높이까지, 소매는 팔꿈치 위 2인치에서 커프스까지. APGO: "chest to waist". QV 2024에는 범위 문구 없음 | "허리"는 흔히 가르치는 단순화이고 "앞면만"은 소매를 빼서 더 보수적 — **안전 문제 없음 → 유지(약)**(K1) | 2차 자료(현행 본문 확인 못 함) |
| F2 | 테이블 높이 — KP 1.0, 13.0, slider 1·13, w-tabletop | QV "Consider any item that falls below the level of the sterile field to be contaminated." | 맞음 | 원문 확인(QV) |
| F3 | 손 높이 — KP 1.1, 1.3, swap 1 | QV(소독팀) "Keep your hands above waist level." | 맞음 | 원문 확인(QV) |
| F4 | 필드와의 거리 — KP 10.1 `at least a foot` | QV(비멸균팀) "Stay as far from the sterile field and scrubbed team members as possible." 12인치(1피트)는 옛 최소 거리로 2차 자료에 남음 | 현행은 수치 없이 "가능한 한 멀리". "적어도 1피트"는 그보다 가까이 오라는 말이 아니고 why가 기관 정책을 붙임 → **유지**(K2) | 원문 확인(QV) · 1피트 출처는 2차 |
| F5 | 개방 시간 — 14.0~14.3, slider 14 | QV "Prepare the sterile field as close as possible to the time of the procedure." | 맞음 | 원문 확인(QV) |
| F6 | 필드 덮기 — KP 14.2, 14.4, order 14 | QV "Cover the sterile field with a drape … if the sterile field will not be used immediately (eg, procedural delay)." + 덮는 방법·시간은 기관 절차. AORN-기사도 같음 | **맞음 → 유지(강)**(K3). 저작자 A의 우려("덮지 말라")는 옛 권고(AORN-05) | 원문 확인(QV) |
| F7 | 개봉 전 점검·유효기간 — KP 3.0, 3.3, 8.0~8.4 | QV 포장 점검: "sterility… package and product integrity… the expiration date, when applicable… chemical indicator changes" | 맞음. 8.3 `Always check the date`의 "when applicable"(사건 관련 멸균)은 why의 기관 정책으로 덮임 | 원문 확인(QV) |
| F8 | 물기 — KP 6.0·6.1, 6.3, slider·context·swap 6 | QV "Consider instruments to be contaminated if debris, moisture (except when immediate use sterilization cycles are used), or damage is present." | 맞음 | 원문 확인(QV) |
| F9 | 물품 전달 — KP 2.1 `Drop it onto…`, 2.2 `flip it in`, pair 2 | QV "Present sterile items directly to the scrubbed person or place them securely on the sterile field. Present heavy or sharp items directly to the scrubbed person or place them on a separate surface." | 작은 물품을 떨어뜨리기·뒤집어 넣기는 흔한 방식이라 **KP 유지(약)**. B는 2.1 why에 "무겁거나 날카로운 것은 소독간호사에게 직접 건네요"를 보탬(K4·K5) | 원문 확인(QV) |
| F10 | C-arm — KP 12.0~12.2, 12.3·12.4 | QV: C-arm 덮개 윗면은 덮자마자 오염으로 봄, 덮은 C-arm이 환자·필드에 닿지 않게 | 맞음 | 원문 확인(QV) |
| F11 | 손 넘어감 — KP 7.0·7.1, slider 7 | QV(비멸균팀) "Avoid reaching over an uncovered sterile field." | 맞음(상대 Steven Park은 순회간호사 = 비멸균자이므로 저작자 A의 "멸균 가운이면 오염 아님" 우려는 해소) | 원문 확인(QV) |
| F12 | IUSS 용어 — KP 17.0, 17.3, swap 17, tagline 17 | CMS: "abandon the use of the term "flash" sterilization, which is now considered outmoded, and replace it with the term "Immediate Use Steam Sterilization" (IUSS)"; "IUSS is not considered an appropriate substitute for maintaining a sufficient inventory of instruments." ICT-14: 2011 AAMI 외 6개 단체 공동 성명이 IUSS를 권함 | **17.3 flash는 고침(S1)**, "첫 선택이 아님"은 맞음. tagline은 U1 | 원문 확인(CMS 사본) · 2011 성명은 2차 |
| F13 | 최대멸균장벽 — KP 5.0~5.2, slider 5, w-barrier cue | CDC 권고 4.1(IB) "Use maximal sterile barrier precautions, including the use of a cap, mask, sterile gown, sterile gloves, and a sterile full body drape, for the insertion of CVCs, PICCs, or guidewire exchange." | 맞음 | 원문 확인(CDC) |
| F14 | 무균 파괴 대응·은폐 — KP 20.0~20.2, slider 20 | QV "correct breaks and potential breaks in sterile technique immediately" · "Document major breaks in sterile technique and report the incident per facility policy and procedure." | 맞음. slider 20 why에 "먼저 바로잡기"를 보탬(N5, 약) | 원문 확인(QV) |
| F15 | 화학적 지표 — KP 16.0·16.1, w-indicator cue | QV는 "chemical indicator changes"를 점검하라고만 적음 | 색이 안 바뀌면 쓰지 않는다는 것은 맞음. cue "멸균 처리가 됐는지를 색으로"는 slider 16 why("멸균 조건이 채워졌다고 믿을 수 없다")에 맞춰 다듬기만(W19, 약) — **사실 오류로 단정하지 않음** | 지표의 뜻 자체는 확인 못 함 |
| F16 | 의심되면 오염 — KP 9.1, slider 9 | QV 장갑 교체 "when known or suspected contamination occurs", "potential breaks"도 즉시 바로잡음 | 맞음 | 원문 확인(QV, 간접) |
| F17 | 오염 처리 방식(닦기 금지) — swap 6·13·18 note | QV: 물기·이물·손상이면 오염으로 봄, 오염 기구가 나오면 세트 전체를 오염으로 봄 | 맞음(닦아 쓰기를 정답으로 가르치는 곳 0) | 원문 확인(QV) |

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

길이 규칙(1.25배 또는 3자 안)은 아래 대안 전부를 스크립트로 확인했다(`_reviewA_or-sterile-field_alts.py`).

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| W1 ★ | w-check `distractorsEn` `[chick, cheek]` · `decoyChips` `[chick]` | `chick`은 여성 비하 속어(오답·조각 두 곳). `cheek`은 명사(품사 다름) | dEn `[chuck, chase]` · decoyChips `[chock]` |
| W2 ★ | w-package `distractorsEn` `parcel` | `parcel`은 '꾸러미' 그 자체 — ko `포장`·cue에 그대로 맞음 | `[passage, baggage]` |
| W3 ★ | w-equipment `distractorsEn` `implement` | '도구·기구' — cue "방에 들여와 쓰는 큰 기계와 기구 전체"에 걸침 | `[equation, shipment]` |
| W4 | w-gown `distractorsEn` `robe` | 한국어로 robe도 '가운'(목욕 가운) — ko로 영어 고르기에서 정답 둘 | `[gauze, crown]` |
| W5 | w-onto `distractorsEn` `over` | `Drop it over the sterile field`도 말이 되고 ko `~위로`에 맞음 | `[into, off]` |
| W6 | w-steady `distractorsKo` `[헐거운, 늘어진]` | 오답 둘은 형용사 꼴(-ㄴ), ko는 부사 `안정되게` — 꼴만 보고 정답이 보임 | `[느슨하게, 비스듬하게]` |
| W7 [결정 11 ko·태그] | w-cover `ko` `덮다, 덮개` | 다른 카드는 모두 뜻 하나라 쉼표 두 뜻이 정답을 드러냄. 12.1 `the equipment cover`는 명사 '덮개'(다른 뜻), 14.2·14.4·20.1은 동사 | ko `덮다` · 12.1 `words`에서 w-cover 빼기 · example `We'll cover the tray until we're ready again.`(14.4) · exKo `다시 준비될 때까지 트레이를 덮어 둘게요.` · cue `필드나 기구 위에 시트를 씌워 가린다는 동사 — 지연될 때 열린 필드에 이렇게 한다`. 20.1 `covering this up`(은폐)은 한국어 '덮다'도 같은 쓰임이라 태그 둠. 상황 12 뉘앙스는 w-cover를 안 씀(V15 확인). changes `{kind: word, id: w-cover, fields: [ko, example]}` + 문장 12.1 `words` |
| W8 [결정 11 ko] | w-establish `ko` `재확립하다` | 헤드워드는 establish, '재-'는 문장의 `re-` | ko `확립하다`(distractorsKo 그대로, 길이 통과) |
| W9 [결정 11 헤드워드] | 구로 쓰이는 헤드워드 7 | 문장은 모두 구로 쓰고 ko도 구의 뜻(core-safety-or의 out loud·speak up과 같음). 검사기 `word_appears`가 일곱 구를 모두 잡음(함수로 확인) | **full** → en `full-body`, ipa `/ˌfʊl ˈbɑdi/`, chips `[[full], [body]]`, decoyChips `[fall]`, dEn `[full-time, full-scale]` · **toe** → en `head to toe`, ipa `/ˌhɛd tə ˈtoʊ/`, chips `[[head], [to], [toe]]`, decoyChips `[tow]`, dEn `[hand to hand, back to back]`, ko `머리부터 발끝까지`, dKo `[손부터 팔꿈치까지, 가슴부터 허리까지]`, cue `몸 전체를 위아래 끝까지 빠짐없이 — 전신 멸균포로 덮는 범위를 말할 때` · **put** → en `put on`, ipa `/pʊt ɑn/`, chips `[[put], ["on"]]`(YAML 예약어 따옴표), decoyChips `[pit]`, dEn `[put off, put up]` · **least** → en `at least`, ipa `/ət ˈlist/`, chips `[[at], [least]]`, decoyChips `[east]`, dEn `[at last, at most]` · **account** → en `account for`, ipa `/əˈkaʊnt fɔr/`, chips `[[ac, count], [for]]`, decoyChips `[mount]`, dEn `[allow for, answer for]` · **strike** → en `strike-through`, ipa `/ˈstraɪk θru/`, chips `[[strike], [through]]`, decoyChips `[stroke]`, dEn `[breakthrough, walk-through]`, ko `습윤 관통` · **street** → en `street clothes`, ipa `/strit kloʊz/`, chips `[[street], [clothes]]`, decoyChips `[strait]`, dEn `[street signs, street corners]`, dKo `[수술복, 근무복]`, 그리고 **w-clothes 삭제**(10.3 태그 빼기 — 쉬운 말 '옷'이고 street clothes와 겹침. 목록 밖 판단 삭제 8 → 9, 상한 10 안). example은 모두 그대로. changes `{kind: word, id: …, fields: [en, ipa]}`(ko 바꾼 toe·strike는 `ko`도), `{kind: word-remove, id: w-clothes}` |
| W10 [결정 11 헤드워드] | w-safe `safe`(ko `안전하게`) · w-slow `slow`(ko `느리게`) · w-transparent `transparent`(ko `투명한`) | 형용사 헤드워드에 부사 문장(10.2 `safely`·12.4 `slowly`·20.2 `transparently`). safe·slow의 다른 태그 19.4는 비교급 형용사(`safer`·`slower`) | **safe** → en `safely`, ipa `/ˈseɪfli/`, chips `[[safe], [ly]]`, dEn `[softly, sadly]`, 19.4 태그 빼기 · **slow** → en `slowly`, ipa `/ˈsloʊli/`, chips `[[slow], [ly]]`, dEn `[lowly, slyly]`, 19.4 태그 빼기 · **transparent** → en `transparently`, ipa `/trænsˈpɛrəntli/`, chips `[[trans], [par], [ent], [ly]]`, dEn `[transiently, translucently]`, ko `투명하게`, dKo `[은밀하게, 간략하게]`. decoyChips는 그대로. example 셋 다 이미 부사 문장 |
| W11 [결정 11 태그] | 뜻이 다른 태그 | **hold** 15.1 `Hold the case`는 '보류하다'(카드 ko `잡다`, cue가 두 뜻을 묶음) · **back** 13.1 `pick it back up`은 '다시'(카드 ko `뒤로`) · **risk** 9.3 `than risk an infection`·19.2 `risks a serious infection`은 동사 '무릅쓰다'(카드 ko `위험`, example도 9.3 동사) · **break** 3.2 `is broken`은 형용사(카드 ko `깨짐`, A가 명사로 맞춤) | 태그 빼기: 15.1 w-hold · 13.1 w-back · 9.3·19.2 w-risk · 3.2 w-break. 뉘앙스 함께: **swap 13 `words`에서 w-back, swap 9 `words`에서 w-risk 빼기**. w-hold cue `손으로 움직이지 않게 붙들어 줄 때`. w-risk example `Prolonged exposure raises the contamination risk.`(14.1) · exKo `장기간 노출은 오염 위험을 높여요.` 모의 반영으로 V3(상황마다 서로 다른 단어 12개 이상)·V15·고아 단어 0 확인 |
| W12 (약) [결정 11 ko] | w-step `ko` `물러서다` | step 혼자는 '물러서다'가 아님(step back = w-step + w-back, 18.3 `Step out`은 '나가다') | ko `걸음을 옮기다` · dKo `[뛰어오르다, 주저앉다]`(길이 통과) · cue `발을 떼어 한 걸음 옮기는 동작 — back·out과 붙어 물러서거나 나가 달라고 할 때` |
| W13 (약) [결정 11 ko] | w-clear `ko` `비켜 있는` | 네 문장(0.2·0.4·2.2·10.4)이 모두 '닿지 않게 떨어진'. 2.2 `my gloves stay clear`에 '비켜 있는'은 어색(A 메모도 지적) | ko `떨어져 있는`(dKo 그대로, 길이 통과) |
| W14 (약) [결정 11 ko] | 카드 ko를 가른 뒤 예문 ko가 옛 말 | pack(`포장`→`멸균 팩`, 예문 2.0 ko `포장을`) · check(`확인하다`→`점검하다`, 예문 2.3 `확인할게요`) · section(`구역`→`부분`, 예문 7.2 `그 구역을`) · zone(`구역`→`영역`, 예문 18.1 `멸균 구역`) · note(`기록하다`→`적어 두다`, 예문 13.2 `기록할게요`) · quickly(`빠르게`→`신속히`, 예문 11.4 `빠르게` — 이제 w-fast의 ko). exKo가 옛 말이면 듣고 뜻 고르기에서 가른 보람이 없음 | 예문 문장의 ko만 고침 → §5 S4(2.3·11.4)·KO5~KO8(2.0·7.2·13.2·18.1). exKo도 같은 ko로 |
| W15 | distractorsEn 품사 | 품사가 다른 오답 60단어 | §7 표의 대안 |
| W16 (약) | 두 오답이 같은 뜻인 distractorsKo | w-right `[이따가, 나중에]` · w-doubt `[확신, 자신]` · w-within `[~밖에, ~너머에]` — 듣지 않고 남은 하나가 정답 | right `[이따가, 천천히]` · doubt `[확신, 기대]` · within `[~밖에, ~옆에]` |
| W17 (약) | cue가 ko를 되풀이만 함(스크립트 27건 중 다른 단서가 없는 9) | layout(…놓았는지의 **배치**) · section(…한 **부분**) · floor(…서는 **바닥**) · zone(…구분해 둔 **영역**) · package(…**포장**의 겉모습) · together(둘이 **함께**) · fast(**빠르게** 해낼 때) · aside(**따로** 빼서) · second(**잠깐** 기다려) | layout `물품과 기구를 어디에 어떻게 놓았는지 한눈에 보이는 짜임 — 시작 전에 팀과 나눈다` · section `필드나 포를 나눠 볼 때 그중 한 군데 — 오염이 닿은 자리만 가리킬 때` · floor `필드 아래로 한참 내려가 있는, 사람이 딛고 서는 면 — 여기 닿은 것은 다시 쓰지 않는다` · zone `필드 둘레처럼 출입을 따로 정해 둔 구간 — 비멸균자는 이 밖에 선다` · package `멸균 물품을 싸 놓은 겉싸개 전체 — 찢기거나 젖었는지 볼 때` · together `한 사람이 아니라 둘 이상이 같이 — 카운트를 맞출 때` · fast `오래 걸리지 않고 짧은 시간에 — 걸리는 시간을 물을 때` · aside `쓰지 않으려고 한쪽으로 빼 둔다는 뜻 — set과 붙어 쓴다` · second `아주 짧은 시간 — 기다려 달라고 할 때 a와 함께 쓴다` |
| W18 (약) | w-mark `cue` `경계를 눈에 띄게 나타내 주는 것` | ko는 동사 `표시하다`인데 cue는 명사 풀이 | `경계를 눈에 띄게 나타낸다는 동사 — 테이블 가장자리가 멸균 경계를 이렇게 한다` |
| W19 (약) | w-indicator `cue` `멸균 처리가 됐는지를 색으로 알려 주는 표지` | slider 16 why("멸균 조건이 채워졌다고 믿을 수 없다")와 결을 맞춤(F15 — 사실 오류로 단정하지 않음) | `멸균 조건을 제대로 거쳤는지 색 변화로 보여 주는 표지` |
| W20 (약, 선택) | decoyChips `cheat`(w-chest) · `beast`(w-least) | 비속어는 아니나 '속이다'·'짐승' | chest `chess` · least는 W9에서 `east` |

**보고만(손대지 않음):**
- w-reach — ko `닿는 거리`(명사)인데 7.0 `You just reached across`는 동사. 뜻이 같고 context 7 `words`가 w-reach라 7.0 태그를 빼면 V15가 깨짐 → 둠.
- w-turn — 17.1 `turn it around`. 구 헤드워드 `turn around`는 목적어가 끼어 `word_appears`가 못 잡음(함수로 확인) → 둠.
- w-flash 삭제(A 판단) — **타당.** CMS가 낡은 말로 정했고, 카드로 남기면 그 말을 어휘로 가르치게 됨. 17.3을 S1로 고치면 문장에도 안 남음.
- 간호사가 이미 아는 말이 은행에 남음: open·keep·table·need·start·team·use·date·say·give·find·get·move·stop·floor·color·change·first·back·out·even. 목록 밖 판단 삭제가 W9로 9/10이라 이번에는 더 빼지 않는 것이 맞음.

---

## 4. 고칠 것 — 뉘앙스

### 4-1. slider·pair·swap

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| N1 ★ | 상황 12 slider [1] `Please watch the drape.` | 같은 상황 KP 12.0 `Watch the sterile drape as the C-arm moves in.`이 가르치는 말 — 틀린 보기로 두면 정답이 둘 | [1] `Try not to bump anything.`(25자, 막연한 주의). scale `["Just be careful here.", "Try not to bump anything.", "Please hold the drape steady."]`, answerAt `2` 그대로. why `움직이는 장비 곁에서는 '조심해요'·'건드리지 마요' 같은 막연한 주의보다 무엇을 하면 되는지 구체적인 동작을 말해야 서로 같은 일을 해요.` |
| N2 ★ | 상황 4 slider | `The instruments are arranged.`·`The Mayo stand is set.`·`Everything is accounted for.` — 약→강 축이 아니라 서로 다른 세 사실 | 진행 정도 축: scale `["I've started on the instruments.", "The instruments are arranged.", "Everything is accounted for."]`(32·29·28자), answerAt `1`. why `방금 끝낸 일만 정확히 말해요. 막 시작했다고만 하면 정리가 끝났는지 모르고, 아직 세지 않았는데 '모두 파악됐다'고 하면 동료가 확인까지 끝난 줄 알아요.` words 그대로 |
| N3 ★ | 상황 4 swap 정답 note | `목록과 맞춰 하나하나 확인했다는 뜻이라 카운트 전에 쓰기 알맞다` — slider 4("세지 않았는데 파악됐다고 하면 안 된다")와 부딪힘 | note `하나하나 세어 목록과 맞췄다는 뜻이라, 수를 다 맞춘 뒤 보고할 때 알맞다.` · who `스크럽 → 순회간호사 · 시작 전 확인`의 `시작 전 확인`은 그대로 둬도 됨(카운트는 시작 전에 함) |
| N4 (약) | 상황 19 slider [2] `Give me a long time.` | 부자연스러운 영어 | [2] `Give me as long as it takes.`(27자). answerAt 0 그대로 |
| N5 (약) [사실] | 상황 20 slider why | 기록·보고만 말하고 '먼저 바로잡기'가 빠짐(QV "correct breaks … immediately", F14) | `무균이 깨졌다면 먼저 바로잡고(다시 덮기·교체), 정해진 절차대로 기록하고 보고해요. 덮자는 말에 동조하지 않되, 건물 전체에 알리듯 크게 키울 필요도 없어요.` |

**slider 20개 축 판정:** 단조 축이 서는 것 18(0 준비 단계 · 1 멸균이라는 주장의 정도 · 3 확인한 범위 · 5 갖춘 장벽 · 6·7·9·13·14·15·16 판정의 단호함 · 8 오염 단정의 정도 · 10 거리 · 11·18 직접성 · 17 묻는 말의 분명함 · 19 요청하는 시간 · 20 대응 강도). 깨진 것 2(4 축 없음 N2, 12 정답 둘 N1). 오답이 정답으로도 읽히는 것은 12뿐.
**pair 2(무균 개봉)** — 왼쪽 2 × (오른쪽 2 + decoy 1) = 6조합: `peel the pack open`✓ · `peel the contents onto the field`✗ · `peel the gloves on`✗ · `drop the pack open`✗ · `drop the contents onto the field`✓ · `drop the gloves on`✗. 정답 하나. pair가 1개뿐인 것은 STEP 1 최솟값을 slider 20개가 채우므로 문제 없음.

### 4-2. context — 핸드오프 모양(v46 7번)

21개 모두 `word`가 세 장면 `en`에 있다(2 `peeled`, 7 `reached`, 13 `contaminated`처럼 활용형 포함). 어색한 장면이 **무례·협박인 곳은 0** — 모두 말투·용어가 듣는 사람에게 안 맞는 꼴이다. 어색한 장면의 듣는 사람: 처음 온 학생·견학 학생 10(2·3·6·8·10·13·14·15·16·19), 이송 직원 1(5), 참관자 본인 1(18 — 그 사람 앞 3인칭), **같은 동료 9**(0·1·4·7·9·11·12·17·20). 같은 동료 9개 중 1·4·7·11·12·17은 같은 내용을 문서·정책 문체로 말한 것이라 core-handoff 검토 기준(같은 동료에게 뜻은 같고 문체만 어색하면 허용)으로 **둠**. 0·20은 정의를 읽어 주는 장면, 9는 다른 내용이라 고친다. **핸드오프 모양 18개, 고칠 것 3개(9·0·20), 작은 것 2개.**

| # | word | 문제 | 고칠 것 |
|---|---|---|---|
| C1 ★ | 9 sure | 어색한 장면 `I'm honestly not sure, and I keep going back and forth on whether my glove touched the edge, and I just can't decide.`(동료)는 같은 말을 다른 사람에게 한 것이 아니라 **끝없이 망설이는 다른 내용**(or-specimen 검토 기준과 같음) | 장면(자리 0 그대로, ok:false) who `스크럽 → 처음 온 학생`, icon `me`, en `Not sure it's sterile, so it's out.` · fix `I'm not sure this stayed sterile while I opened it, so I'm opening a new one.` · why `뜻은 셋 다 '확신하는'이에요. 동료와 기록에는 짧게 써도 통하지만, 처음 온 학생에게 'it's out'처럼 줄여 말하면 무엇이 왜 못 쓰게 됐는지 몰라요. 학생에게는 무엇이 의심스러워 새것을 여는지 풀어 말해요.` |
| C2 | 0 sterile | 어색한 장면 `Sterile means free of every living microorganism, so please do not approach the sterile drapes.`(동료) — 같은 동료에게 정의를 읽어 주는 것이라 듣는 사람이 OK 장면과 같고, 내용도 '정의 + 금지'로 바뀜 | 장면(자리 1 그대로) who `스크럽 → 처음 온 학생`, en `Sterile drapes are open, so maintain clearance from the field.` · fix `These drapes are sterile, which means germ-free, so please stay back from the table.` · why `뜻은 셋 다 '멸균된'이에요. 같은 팀 동료에게는 짧게 알리면 되지만, 처음 온 학생에게 'maintain clearance'나 'field' 같은 말만 하면 어디까지 물러서야 하는지 몰라요. 학생에게는 멸균이 무슨 뜻이고 어떻게 하면 되는지 쉬운 말로 알려 줘요.` |
| C3 | 20 report | 어색한 장면 `To report means to inform the appropriate people about an event, which is why I am going to report it right now.`(동료) — C2와 같은 꼴 | 장면(자리 1 그대로) who `순회간호사 → 처음 온 학생`, en `Sterility break, so I'll report it per policy.` · fix `Something touched the sterile area, so I need to report it and write it down.` · why `뜻은 셋 다 '보고하다'예요. 동료와 기록에는 '정책대로 보고'면 충분하지만, 처음 온 학생에게 'sterility break'·'per policy'라고 하면 무슨 일이 있었고 왜 알리는지 몰라요. 학생에게는 무엇이 일어났고 그래서 보고한다고 쉬운 말로 해요.` |
| C4 (약) | 2 peel | 어색한 장면 `Peel it, drop it, don't touch the edge, then you stand back.`은 학생에게 벗겨 열라고 시키는 말로 읽힘(학생은 물품을 열지 않음) | en `Peeling and dropping now — stay off the edge.` · fix 그대로 |
| C5 (약) | 7 reach | 어색한 장면 `Breach of the sterile field by unscrubbed reach, noted.` — `unscrubbed reach`가 어색한 영어 | en `Noted: an unscrubbed arm reached over the open field.` |

### 4-3. swap `ko`·이어 읽기

21개 swap 모두 `before[0]`+선택지+`before[2]`를 이어 읽으면 문법이 맞고(문장 통째 고르기 5: 0·7·10·13·17, 빈칸 16), `before[1]`은 모두 오답 보기 안에 있으며 정답은 하나. ko는 정답 문장 뜻과 맞는다 — 고칠 것은 둘(+약 1):
- **swap 10** `물러서서 필드를 깨끗하게 유지해 주셔서 감사해요` — clear는 '깨끗하게'가 아니라 '비워 둔·닿지 않게'. → `물러서서 필드 주변을 비워 주셔서 감사해요`(10.4 문장 ko와 같이, S4)
- **swap 11** `새 가운을 빠르게 입혀 드릴게요` — quickly 카드 ko가 `신속히`로 바뀜(W14). → `새 가운을 신속히 입혀 드릴게요`
- (약) **swap 0** `멸균된 테이블 쪽에서 떨어져 있어 주세요` — '멸균된 테이블'의 '쪽'으로 읽힘. → `테이블의 멸균된 쪽에서 떨어져 있어 주세요`(KO9와 같이)

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장

| # | 문장 | 문제 | 고칠 것 | 딸린 것 |
|---|---|---|---|---|
| S1 ★ [사실] | 17.3 `Flash sterilizing works, but it's not our first choice.` | CMS S&C 14-44가 "outmoded"라고 한 말을 문장으로 가르침(F12). ko `순간멸균`도 같은 말. 뒤 절(첫 선택이 아님)은 맞음 — IUSS는 기구 재고를 대신하지 않음 | en `Immediate-use sterilization works, but it's not our first choice.`(QV의 "immediate use sterilization cycles"와 같은 말) · ko `즉시 사용 멸균도 되지만 첫 선택은 아니에요.` · chunks `["Immediate-use sterilization", "works,", "but it's not", "our first choice", "."]`(V5·V8·V9 함수로 확인) · words `[w-immediate, w-work, w-first, w-choice]`(w-sterilize는 `word_appears`가 sterilization에서 못 잡아 뺌 — 17.0에 남음, 상황 17 뉘앙스 V15 확인) | **B가 v46 필드 새로**(지금 blank `choice`·decoy `very fast`·why "지금 용어는 IUSS…"). w-work·w-first·w-choice의 `example`·`exKo`를 새 문장으로. order 17은 17.3을 안 씀. changes `fields: [en, ko, chunks, words]` |
| S2 (약) | 16.4 `We'll pull a verified set before the next case.` | 지표가 실패한 이번 트레이를 바꾸는 장면인데 "다음 케이스 전에"로 읽혀 대체를 미루는 듯함(A 메모 동의) | en `We'll pull a verified set right away.` · ko `검증된 세트를 바로 꺼낼게요.` · chunks `["We'll pull", "a verified set", "right away", "."]`(확인) · words `[w-pull, w-verify]`(w-case 빠짐 — 15.1·17.4에 남음, 상황 16 단어 12개) | B가 v46 필드 새로(지금 blank `next`). 이 문장을 example로 쓰는 단어 없음. en을 그대로 두면 chunks만 `["We'll pull", "a verified set", "before", "the next case", "."]`(구 경계, 확인) |
| S3 | chunks 구 경계(비KP) | 1.4 `marks the sterile / boundary` · 7.3 `over the sterile / side` · 19.4 `than a fast, / contaminated one`(명사구를 끊음) · (약) 2.3 `before I peel / it open`(동사와 목적어를 끊음) | 1.4 `["The edge", "of the table", "marks", "the sterile boundary", "."]` · 7.3 `["I saw", "your hand cross", "over", "the sterile side", "."]` · 19.4 `["A slower, sterile start", "is safer", "than", "a fast, contaminated one", "."]` · 2.3 `["I'll check", "the seal", "before", "I peel it open", "."]`(모두 V5·V8·V9 확인) | changes `fields: [chunks]`. 지금 decoy(`of the door`·`your badge`·`a calm, quiet one`·`while I hold`)는 새 청크와 겹치지 않음 |
| S4 | 문장 ko(비KP) | 15.3 `이건 큰 붕괴라서…` · 20.3 `그 붕괴를 봤으니…`(break는 '무균이 깨짐', A·B 메모 동의) · 10.4 `필드를 깨끗하게 유지해 주셔서`(clear는 '비워 둔') · 3.4 `교체품을 집어 오세요`(`Let's grab`을 명령으로, B 메모 동의) · (약) 2.3 `확인할게요`·11.4 `빠르게`(W14) | 15.3 `무균이 크게 깨졌으니 지금 바로 멈춥니다.` · 20.3 `무균이 깨진 걸 봤으니 뭔가 말해야 해요.` · 10.4 `물러서서 필드 주변을 비워 주셔서 감사해요.` · 3.4 `손상돼 보이는 게 있으면 교체품을 챙겨 옵시다.` · 2.3 `벗겨 열기 전에 밀봉 상태를 점검할게요.` · 11.4 `새 가운을 신속히 입혀 드릴게요.` | 문장마다 distractorsKo 둘 다시. exKo 맞출 것(스크립트로 뽑음): w-stop·w-right(15.3) · w-grab·w-replacement·w-damage(3.4) · w-check·w-seal(2.3) · w-quick(11.4). 20.3·10.4는 example 아님. swap 10·11 ko도 같이(§4-3). changes `fields: [ko]` |

### 5-2. keyPhrase 문장의 ko만 (en·chunks 그대로, changes에 `fields: [ko]`)

| # | 문장(KP) | 문제 | 새 ko | 딸린 것 |
|---|---|---|---|---|
| KO1 | 2.2 `Let me flip it in so my gloves stay clear.` | `깨끗하게 유지되도록` — clear는 '닿지 않게'(A·B 메모 동의) | `제 장갑이 필드에 닿지 않게 뒤집어서 넣을게요.` | distractorsKo 둘 다시(지금 `제 소매가 깨끗하게…`·`제 장갑이 젖지 않도록…`). exKo w-flip·w-glove. **w-stay** example은 새 ko에 `유지되다`가 없으므로 9.0 `I'm not sure it stayed sterile during opening.` / `개봉하는 동안 멸균이 유지됐는지 확신이 없어요.`로 옮김(changes w-stay `fields: [example]`) |
| KO2 | 17.0 `Can we immediate-use steam sterilize this one?` | `즉시멸균 증기로 소독할` — en은 맞고 ko 오역: sterilize는 '멸균'인데 '소독'으로 옮김. 용어 순서도 어색(A·B 메모 동의) | `이걸 즉시 사용 증기멸균할 수 있을까요?`(swap 17 ko와 같음) | distractorsKo 둘 다시. exKo w-immediate·w-steam·w-sterilize. order 17 줄 1 ko도(§10) |
| KO3 | 15.0 `We have a major break in the sterile field.` | `큰 붕괴` | `멸균 필드의 무균 상태가 크게 깨졌어요.` | distractorsKo 둘 다시, exKo w-major. order 15 줄 1 ko(§10) |
| KO4 | 19.1 `Give me a second to keep this field sterile.` | `유지할 잠깐만 주세요` 비문(B 메모 동의) | `이 필드를 멸균 상태로 지키게 잠깐만 시간을 주세요.` | distractorsKo 둘 다시(지금 `이 스탠드를 … 유지할 잠깐만 주세요.`도 비문). exKo w-give·w-second |
| KO5 (약) | 2.0 `I'll peel the pack open away from the field.` | `포장을` — w-pack ko를 `멸균 팩`으로 가른 뒤 예문 ko가 옛 말(W14) | `필드에서 멀리 떨어져서 멸균 팩을 벗겨 열게요.` | distractorsKo 둘 다시, exKo w-peel·w-pack |
| KO6 | 7.2 `Let's re-check that section for contamination.` | `그 구역을 오염 여부로` — 번역투이고 w-section ko는 `부분`(W14) | `그 부분이 오염됐는지 다시 확인합시다.` | distractorsKo 둘 다시, exKo w-section. (en은 §9 K6) |
| KO7 (약) | 13.2 `I'll open a sterile replacement and note it in the count.` | `기록할게요` — w-note ko `적어 두다`(W14), `기록하다`는 w-document 쪽 | `멸균 교체품을 열고 카운트에 적어 둘게요.` | distractorsKo 둘 다시, exKo w-note |
| KO8 (약) | 18.1 `I need you to step back out of the sterile zone.` | `멸균 구역` — w-zone ko `영역`(구역은 w-area, W14) | `멸균 영역 밖으로 물러서 주세요.` | distractorsKo 둘 다시, exKo w-out·w-zone |
| KO9 (약) | 0.4 `Please keep clear of the sterile side of the table.` | `멸균된 테이블 쪽` — '멸균된 테이블'의 쪽으로 읽힘 | `테이블의 멸균된 쪽에서 떨어져 있어 주세요.` | distractorsKo 둘 다시, exKo w-side·w-table, swap 0 ko(§4-3) |

### 5-3. 변경 목록(`changes-or-sterile-field.yaml`, 61건) 판정
- **word-remove 18:** 공통 목록 10(now·patient·body·hand·head·know·go·see·come·good) + 목록 밖 판단 8(here·everything·everyone·something·thank·later·up·flash). 상한 10 안. **flash 삭제 타당**(§3 보고). W9로 clothes를 빼면 판단분 9.
- **word 15:** ko 14(need·check·assume·section·zone·pack·grab·pick·note·document·quick·break·turn·cover) + quick en(`quickly`) — 같은 ko가 겹치던 쌍(확인·구역·포장·집다·기록·빠르게)을 가른 것이라 **타당.** 다만 ① cover는 두 뜻을 한 ko에 묶음(W7) ② 가른 뒤 예문 ko가 옛 말(W14) ③ break는 명사로 맞췄는데 3.2 형용사 태그가 남음(W11). prolong·break example 바꾸기 타당.
- **sentence words 28:** 쉬운 단어 태그 빼기·w-set(set aside·세트 명사)·w-over(over here) — **타당.**
- A가 스스로 적은 "단어의 약 17%" — ko 가르기가 대부분이고 정답 둘 위험을 줄이는 변경이라 **받아들임.** 이 검토의 결정 11 추가분(W7~W14)은 헤드워드 10·태그 9·ko 4·예문 ko 6.
- 놓친 것: 구 헤드워드 7·부사 헤드워드 3(W9·W10), 뜻이 다른 태그(W11), ko(W7·W8·W12·W13).

---

## 6. 저작자 메모 판정

| 메모 | 판정 |
|---|---|
| A · KP 11.1 `chest to waist` — AORN은 테이블 높이까지·소매 포함 | **사실 지적은 맞음(2차 자료), 권고는 유지(약)** → K1. "허리"는 흔한 단순화, "앞면만"은 소매를 빼서 더 보수적 — 안전 문제 없음. 대안은 K1에 |
| A · KP 14.2·문장 14.4 필드 덮기는 AORN 방식이 아닐 수 있음 | **동의하지 않음.** 현행 AORN(QV 2024)은 바로 쓰지 않을 필드(지연)를 덮으라고 함. A의 우려는 옛 권고 → K3 유지(강). 뉘앙스가 덮기를 피한 것은 결함 아님(order 14가 덮기를 가르침) |
| A · KP 10.1 `at least a foot` — 수치 출처 | **유지** → K2. 현행은 "가능한 한 멀리", 1피트는 옛 최소 거리(2차). 더 가까이 오라는 말이 아니고 why가 기관 정책을 붙임 |
| A · KP 2.2 화자(순회간호사가 멸균 장갑?)·2.4 역할 불분명 | **KP는 간호사 말로 성립**(여는 사람의 장갑이 필드에 닿지 않게) → K5 유지, ko만 KO1. 역할이 섞인 것은 persona 문제 → U2. 2.4 `Hold the wrapper steady while I drop the contents.`도 같은 꼴(보고만) |
| A · 7.0·7.3 손 넘긴 사람이 멸균 가운이면 오염 아님 | **해소.** 상대 Steven Park은 순회간호사(비멸균) — 상대에게 하는 말이라 오염이 맞음(F11) |
| A · KP 7.2 `re-check … for contamination`이 '확인 뒤 계속 쓰기'로 번질 수 있음 | **약하게 동의** → K6 유지(약). order 7 줄 4가 "다시 확인하고 다시 덮기"로 범위 확인 뒤 덮는 흐름이라 위험은 낮음. ko만 KO6 |
| A·B · 15.0·15.3·20.0·20.3 ko `붕괴` | **동의** → KO3·S4(20.0 ko `멸균이 깨졌고`는 이미 맞음). order 15·20 줄 1(§10) |
| A·B · 17.0 ko `소독` · 17.3 flash · tagline 17 | **동의** → KO2 · S1(★) · U1 |
| A · 16.4 `before the next case` | **동의(약)** → S2 |
| A·B · 3.4 ko 명령 | **동의** → S4 |
| A · KP 18.0 참관자 3인칭 | **유지.** persona는 순회간호사 Patrick Nolan이라 상대를 3인칭으로 부르는 것이 아님. 참관자 본인 앞 3인칭은 context 18이 어색한 장면으로 가르침 |
| A · 19.1·19.3 `a second`·`one second` | **유지.** 'give me a second'는 '잠깐만'이라는 관용 — 걸리는 시간을 약속하는 말이 아님(core-safety-or 15.3과 같은 기준) |
| A · 5.3 `our gowns` 범위 모호 | **보고만.** CDC 최대멸균장벽은 시술자와 필드 안에서 돕는 사람에게 적용 — `our`를 시술팀으로 읽으면 성립. swap 5 정답이라 바꾸면 연쇄가 큼 |
| A · w-flash 삭제 | **타당**(§3 보고) |
| A · 헤드워드 hold·reach·back·clear 어긋남 | hold·back **태그 빼기**(W11), clear **ko 고침**(W13, 약), reach **둠**(§3 보고) |
| A · 17% 손댐 | **받아들임**(§5-3) |
| B · 2.2·10.4 `깨끗하게` · 19.1 ko | **동의** → KO1·S4·KO4 |
| B · 10.1 why가 수치를 새로 쓰지 않음 | **타당.** K2를 유지하면 그대로 |

---

## 7. 표 — distractorsEn 품사가 다른 것, 정답으로도 맞는 오답

★ = 꼭 바꿀 것. 나머지는 권장(W15). 대안은 소리·철자가 닮은 같은 품사로 골랐고 길이 규칙을 스크립트로 확인했다. 헤드워드가 바뀌는 것(W9·W10)은 새 헤드워드 기준.

**정답으로도 맞는 오답·불쾌한 말**

| 단어(품사) | 지금 오답 | 문제 | 대안 |
|---|---|---|---|
| ★ check(동) | chick · cheek | chick 여성 비하 속어(decoyChip에도), cheek 명사 | chuck · chase (decoy `chock`) |
| ★ package(명) | parcel | 같은 뜻 '꾸러미' | baggage |
| ★ equipment(명) | implement | '도구·기구' | shipment |
| gown(명) | robe | 한국어로도 '가운' | gauze · crown |
| onto(전) | over | `Drop it over the sterile field` — '~위로' | off |
| (약) field(명) | zone | '구역'으로 걸치나 ko `필드`로 갈림 | 그대로 |
| (약) sterile(형) · maximal(형) · bacteria(명) · safety(명) · asepsis(명) | sanitary · optimal · virus · security · antisepsis | 가까운 말이나 cue·ko로 갈림 | 그대로 |

**품사가 다른 오답(60단어 + 약 2)**

| 단어(품사) | 품사 다른 오답 | 대안 |
|---|---|---|
| complete(형) | compete · compose(동) | compact · concrete |
| edge(명) | edit(동) | wedge |
| mark(동) | market(명) | mock |
| peel(동) | pill(명) | feel |
| pack(명) | pick(동) | pact |
| touch(동) | tough(형) | tuck |
| check(동) | cheek(명) | (★ 위) |
| intact(형) | contact(명) | extinct |
| break(명) | bleak(형) | brick |
| date(명) | dare(동) | gate |
| pass(동) | past(형·전) | pause |
| damage(동) | dam(명) | dangle |
| reach(명) | teach(동) · rich(형) | ridge · speech |
| account for(동) | accent(명) · accept | allow for · answer for(W9) |
| team(명) | tame(형) | term |
| wet(형) | wit · web(명) | wide · white |
| through(부) | though(접) · thorough(형) | behind · beneath |
| pull(동) | pill(명) | poll |
| fresh(형) | flesh · fish(명) | frail · frank |
| toss(동) | tops(명) | tease |
| around(부) | abound(동) | abroad |
| over(전) | other(형) | upon |
| cross(동) | crest(명) | cruise |
| guarantee(동) | guardian · guideline(명) | garnish · gather |
| sure(형) | shore(명) | sour |
| treat(동) | trait(명) | trade |
| certain(형) | curtain(명) | sudden |
| safely(부, W10) | save(동) · sage(명) | softly · sadly |
| chest(명) | cheat(동) | crest |
| get(동) | gut · gap(명) | let · bet |
| notice(동) | novice · notion(명) | notify · nourish |
| move(동) | mood · mode(명) | mow · mop |
| guide(동) | guilt(명) | glide |
| hold(동) | hole(명) | howl |
| roll(동) | rail · rope(명) | reel · rule |
| slowly(부, W10) | slot · slope(명) | lowly · slyly |
| brush(동) | brash(형) | blush |
| below(전) | bellow · blow(동) | beyond · between |
| pick(동) | pink(형) | peck |
| note(동) | node · nose(명) | nod · vote |
| update(동) | uptake(명) | upend |
| traffic(명) | tragic(형) | tariff |
| delay(명) | deploy(동) | decoy |
| major(형) | mayor(명) | meager |
| right(부) | write(동) · rite(명) | tight · quite |
| change(동) | chance(명) | chafe |
| steam(명) | steal(동) | stem |
| fast(부) | fat(형) · fist(명) | far · last |
| find(동) | fine(형) | fend |
| out(부) | our(한정사) · oat(명) | off · about |
| affected(형) | effect(명) · afford(동) | adopted · effected |
| manage(동) | manner(명) | massage |
| even(부) | seven(수) | evenly |
| give(동) | gift · grave(명) | live · grieve |
| serious(형) | series(명) | spurious |
| transparently(부, W10) | transport(명·동) · translucent(형) | transiently · translucently |
| first(형) | fist(명) | firm |
| back(부) | black(형) · bank(명) | aback · ahead |
| at least(W9) | lease(명) · last | at last · at most |
| full-body(형, W9) | fall · fuel(명) | full-time · full-scale |
| (약) aside(부) | beside(전) | 그대로 둬도 됨 |
| (약) close(부) | loose · clean(형) | 그대로 둬도 됨(`come this close`) |

**distractorsKo**(W6·W16): steady 꼴 노출 · right·doubt·within 두 오답 같은 뜻. **정답 단어의 다른 뜻을 쓴 ko 오답은 0.**

---

## 8. 기계적 전수 확인 결과

스크립트는 모두 이 폴더의 `_reviewA_or-sterile-field_*.py`, 출력은 같은 이름의 `.txt`.

- **pair 2** — 6조합 중 정답 2만 성립, decoy `the gloves on`은 어디에도 안 붙음(§4-1).
- **swap 21** — 이어 읽기 문법 21/21, `before[1]`이 오답 보기 안에 있음 21/21, 정답 하나 21/21. ko 고칠 것 swap 10·11(+약 0)(§4-3).
- **context 21** — `word` 세 장면 모두 있음 21/21(활용형 포함). 어색한 장면이 무례·협박인 곳 0. 듣는 사람: 학생·견학 학생 10 · 이송 직원 1 · 참관자 본인 1 · 같은 동료 9(그중 고칠 것 9·0·20)(§4-2).
- **slider 20 약→강 축** — 성립 18, 깨짐 2(4 축 없음, 12 정답 둘)(§4-1).
- **정답 칸·장면 위치 분포** — slider `answerAt` 0:7 · 1:6 · 2:7 → **N2 반영 뒤 0:6 · 1:7 · 2:7**. swap 정답 칸 0:7 · 1:7 · 2:7. context 어색한 장면 0:7 · 1:7 · 2:7(C1~C3은 자리를 그대로 두므로 바뀌지 않음).
- **slider 정답 길이(20개)** — 혼자 가장 김 7(0·4·5·8·11·12·17) · 동률 가장 김 2(3·9) · 혼자 가장 짧음 5(1·7·10·16·19) · 동률 가장 짧음 3(6·14·20) · 가운데 3(13·15·18). 가장 긴 것이 정답일 확률 9/20로 우연(1/3)보다 조금 높으나 길이만으로 맞힐 수 없음. N2 반영 뒤 4가 가운데로 옮겨 8/20. N1·N4는 순위를 바꾸지 않음.
- **chunks(105문장)** — 비KP 구 경계 끊김 4(1.4·7.3·19.4·2.3, S3) + 16.4(S2). KP는 §9 끝 목록. 대안 chunks는 모두 `verify_lesson_content.py`의 `assembles_to`·`meaningful_chunks`·`min_chunks_for`·`dangling_chunks`로 확인(`_reviewA_or-sterile-field_chunks.txt`·`_kp.txt`).
- **decoyChips × chips** — 정답 조각과 decoy의 1~3조각 순열을 금칙어 목록(비속어·성적·술·마약·장례·폭력·무기·민족 비하)과 대조하고 decoy 179개를 하나씩 눈으로 봄. 걸린 것: **`chick`(W1)**. 일상어라 둠: sine·steal·mass·grub·lair·bare·pit·spit·pole·boss·mine(`bar`는 w-barrier 정답 조각), 약하게 cheat·beast(W20). **decoy로 정답 철자를 다른 경로로 만드는 조합 0.**
- **distractorsEn 품사** — §7 표(60 + 약 2). 정답으로도 맞는 오답 ★ 2(parcel·implement) + 권장 2(robe·over).
- **길이 규칙** — 지금 파일 위반 0. 이 검토의 대안 오답·ko 전부 통과(`_reviewA_or-sterile-field_alts.py`).
- **cue에 ko 되풀이** — 27건 중 다른 단서가 없는 9개를 W17로. 정답 영어 노출 0.
- **대화 상대(persona, 정본 21개 전부)** — §9 U2.
- **고친 뒤 확인(모의 반영, `_reviewA_or-sterile-field_mock.py`)** — W7·W9(clothes 삭제)·W10·W11의 태그 빼기, swap 9·13 `words` 정리, S1·S2의 새 words를 모두 얹어 돌림: 상황마다 서로 다른 단어 12개 이상(가장 적은 곳 9·16·20이 12, V3 통과), 뉘앙스 `words`가 모두 그 상황 문장에 있음(V15 위반 0), 고아 단어 0, 단어 178. KP 대안을 하나씩 얹은 결과는 §9 항목마다 적음(`_reviewA_or-sterile-field_kp.txt`).
- **example 연쇄(스크립트로 뽑음)** — 17.3 → w-work·w-first·w-choice / 12.1 → w-cover(옮김) / 9.3 → w-risk(옮김) / 10.3 → w-clothes(삭제) / 2.2 → w-flip·w-glove·w-stay(w-stay는 9.0으로 옮김) / 17.0 → w-immediate·w-steam·w-sterilize / 15.0 → w-major / 15.3 → w-stop·w-right / 19.1 → w-give·w-second / 3.4 → w-grab·w-replacement·w-damage / 7.2 → w-section / 13.2 → w-note / 11.4 → w-quick / 2.0 → w-peel·w-pack / 2.3 → w-check·w-seal / 18.1 → w-out·w-zone / 0.4 → w-side·w-table. 16.4·20.3·10.4·19.4는 example 아님.
- **변경 목록 내역** — 삭제 18 · 단어 15 · 문장 words 28 = 61(파일과 일치).

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

KP en을 바꾸기로 하면 **정본 `server/content/nurse/topics/or.yaml`의 `keyPhrases`**(검사기 V4가 여기서 읽음)와 `in-or-sterile-field.json`의 같은 문자열을 함께 바꿔야 한다. 바꾸면 그 문장의 chunks·ko·v46 필드(B), 그 문장을 example로 쓰는 단어의 example·exKo, 뉘앙스·order 줄이 따라 바뀐다(항목마다 적음). 대안 chunks는 모두 V5·V8·V9 함수로 확인했고, 대안을 하나씩 얹은 모의 반영(V3·V15·고아 단어)도 돌렸다. 대안은 대화 상대를 3인칭으로 부르지 않는다.

**화자 점검(63개 전부):** 간호사가 아닌 사람(상대 간호사가 할 말이 아니라 집도의·참관자·방문자가 할 말)이 섞인 KP는 **0.** 역할이 어긋나는 것은 KP가 아니라 정본 persona 쪽이다(U2).
**지난 오너 기준 대조:** 의사·마취과 몫을 간호사가 하는 말 0, 대량수혈 0, 결과 보장·비밀 약속 0, 시간 약속 0(`a second`는 관용), 상대 3인칭 0. 남는 것은 거리·멸균 범위·필드 덮기·물품 전달 사실 — 원문 대조 결과 모두 "일반적으로 가르치는 단순화이고 안전 문제 없음"이라 **바꾸기 권고 0, 전부 유지.**

- **K1 11.1** `Only the front from chest to waist stays sterile.` · 문제(저작자 A): AORN은 앞면을 가슴에서 멸균 필드(테이블) 높이까지, 소매를 팔꿈치 위 2인치에서 커프스까지로 봄(F1, 2차 자료 — 현행 본문 확인 못 함) · 대안 `Only the front from chest to table level stays sterile.`(chunks `["Only the front", "from chest", "to table level", "stays sterile", "."]`, words `[w-front, w-chest, w-table, w-level, w-stay, w-sterile]`, ko `가슴에서 테이블 높이까지의 앞면만 멸균 상태를 유지해요.` — 모의 반영 상황 11 단어 16·V15 0·고아 0, w-waist는 1.1·1.3에 남음) · **권고: 유지(약하게)** — "허리"는 흔히 가르치는 단순화(APGO 등)이고 "앞면만"은 소매를 빼서 오히려 보수적이라 안전 문제가 없음. 연쇄(바꾸면): w-chest example·exKo. 상황 11 뉘앙스·order·goals·brief·tagline은 11.1을 안 씀.
- **K2 10.1** `We need at least a foot of clearance from the drapes.` · 문제(저작자 A): 거리 수치 출처 · 원문: 현행 AORN은 비멸균자에게 "가능한 한 멀리"(F4), 12인치는 옛 최소 거리(2차) · 대안 `Please keep as far from the drapes as you can.`(chunks `["Please keep", "as far", "from the drapes", "as you can", "."]`, words `[w-keep, w-drape]`, ko `멸균포에서 되도록 멀리 떨어져 주세요.`) — **바꾸면 w-least·w-foot·w-clearance가 고아가 되어 세 카드를 지워야 함**(모의 반영) · **권고: 유지** — "적어도 1피트"는 더 가까이 오라는 말이 아니라 현행 원칙과 어긋나지 않고, why가 기관 정책을 붙임. 연쇄(바꾸면): 위 세 카드 삭제, B v46 새로. 뉘앙스·order는 10.1을 안 씀.
- **K3 14.2** `Let's minimize traffic and cover it if there's a delay.` · 문제(저작자 A): 덮기가 AORN 방식이 아닐 수 있음 · 원문: QV 2024 "Cover the sterile field … if the sterile field will not be used immediately (eg, procedural delay)", "Decrease movement around the sterile field."(F6, 원문 확인) · **권고: 유지(강하게).** 대안 없음. 비KP 14.4·order 14도 그대로.
- **K4 2.1** `Drop it onto the sterile field without touching the edge.` · 문제: QV는 "place them securely on the sterile field", 무겁거나 날카로운 것은 소독간호사에게 직접(F9) — `drop`은 작은 물품에 흔한 방식 · 대안 `Place it on the sterile field without touching the edge.`(chunks `["Place it", "on the sterile field", "without touching", "the edge", "."]`, words `[w-sterile, w-field, w-touch, w-edge]`, ko `가장자리를 건드리지 않고 멸균 필드 위에 놓아 주세요.`) — **바꾸면 pair 2 `words`에서 w-onto를 빼야 V15 통과**(모의 반영), w-drop·w-onto·w-touch example을 2.4·13.1·11.3으로 옮김 · **권고: 유지(약하게).** B는 2.1 why 끝에 `무겁거나 날카로운 것은 떨어뜨리지 말고 소독간호사에게 직접 건네요.`를 보탬.
- **K5 2.2** `Let me flip it in so my gloves stay clear.` · 화자 점검 후보 · 판정: 물품을 여는 순회간호사의 말로 성립(장갑이 멸균 장갑이 아니어도 '필드에 닿지 않게') — 간호사 아닌 사람의 말 아님. 역할이 섞인 것은 U2 · **권고: 유지.** ko만 KO1. 물품 전달 주의는 K4와 같음.
- **K6 7.2** `Let's re-check that section for contamination.` · 문제(저작자 A): 비멸균 팔이 지나간 구역은 오염으로 '간주'(7.4·9.1)하는데 '오염 여부를 다시 확인'은 눈으로 보고 계속 써도 된다는 뜻으로 읽힐 수 있음 · 대안 `Let's treat that section as contaminated.`(chunks `["Let's treat", "that section", "as contaminated", "."]`, words `[w-treat, w-section, w-contaminate]`, ko `그 부분은 오염된 것으로 처리합시다.` — 모의 반영 상황 7 단어 13·V15 0) · **권고: 유지(약하게)** — order 7 줄 4 `Then let's re-check that section and re-cover it.`처럼 범위를 확인해 덮는 흐름으로 읽히고, 같은 상황 slider 7·7.4가 '오염으로 간주'를 가르침. ko만 KO6. 연쇄(바꾸면): w-section example·exKo, order 7 줄 4 `Then let's re-cover that section.`, 7.4와 뜻이 겹침.
- **K7 17.0** `Can we immediate-use steam sterilize this one?` · 용어는 현행(F12). IUSS를 동사로 쓴 것은 어색하나 현장 구어이고 묻는 꼴 · **권고: 유지.** ko만 KO2.
- **K8 19.1** `Give me a second to keep this field sterile.` · 시간 약속인가(저작자 A) — 'a second'는 '잠깐만'이라는 관용 · **권고: 유지.** ko만 KO4.
- **K9 18.0** `The observer contaminated the field.` · 참관자 3인칭(저작자 A) — 상대는 순회간호사 Patrick Nolan · **권고: 유지.**
- **유지 권고(검토함, 한 줄씩):** 1.0 `Anything below the tabletop is considered non-sterile.`·1.2 `That edge of the drape is no longer sterile.`·13.0(F2) · 1.1(F3) · 2.0 `I'll peel the pack open away from the field.`(F9 — ko만 KO5, chunks는 아래 목록) · 3.0·3.1·3.2·8.0·8.1·8.2(F7) · 5.0·5.1·5.2(F13) · 6.0·6.1·6.2(F8) · 7.0·7.1(F11 — 상대는 비멸균 순회간호사) · 9.0·9.1·9.2(F16) · 12.0·12.1·12.2(F10) · 14.0·14.1(F5) · 15.0 `We have a major break in the sterile field.`(F14 — ko만 KO3)·15.1 `Hold the case — …`(누구든 멈춤 요청 가능)·15.2 · 16.0·16.1·16.2(F15) · 20.0·20.1·20.2(F14 — 상대 집도의에게 기록·보고를 밝히는 간호사의 말) · 18.1 `I need you to step back out of the sterile zone.`(화자 점검: 순회간호사 Patrick Nolan과 있는 자리에서 간호사가 참관자에게 하는 말 — 간호사의 말이라 유지, 한 장면에서 두 사람에게 말하는 흐름. ko만 KO8, chunks는 아래 목록)·18.2 `We'll assess and re-drape the affected area.`(F17 — 오염 구역을 다시 덮음, 닦아 쓰기 아님) · 0.0·0.3·0.4·4.0·4.1·4.2·10.0·10.2·11.0·11.2·13.1·13.2·17.1·17.2·19.0·19.2(표현·사실 문제 없음 — ko는 KO5~KO9).

**정본(KP 아님) 사용자 결정**
- **U1 상황 17 tagline**(정본 or.yaml·`in-or-sterile-field.json`) `We need this instrument back fast — can we flash-sterilize it, or do we open a new set?` · 문제: CMS가 낡은 말로 정함(F12) · 대안 `We need this instrument back fast — can we use immediate-use steam sterilization, or do we open a new set?` · **권고: 바꾸기(중간).** 상대의 말로 읽으면 현장에서 아직 들리는 말이고 swap 17이 '예전 말'이라고 가르치므로 유지할 근거도 있음. 연쇄 없음(KP·문장 아님).
- **U2 persona 역할(`persona.sub`)이 KP 화자와 어긋남** — 롤플레이에서 상대 AI가 그 말을 들을 사람이 아니게 됨.
  - 0 Rachel Kim `소독간호사` — KP 0.4 `Please keep clear of the sterile side of the table.`·swap 0(`스크럽 → 순회간호사`)은 비멸균자에게 하는 말 → `순회간호사` **(바꾸기)**
  - 4 Thomas Reyes `소독간호사` — KP 4.0~4.2는 소독간호사(학습자)의 보고, swap 4 `스크럽 → 순회간호사` → `순회간호사` **(바꾸기)**
  - 11 Sandra Ruiz `순회간호사` — KP 11.0 `The front of your gown is contaminated.`·11.2는 멸균 가운을 입은 사람에게(swap 11 `순회간호사 → 스크럽`) → `소독간호사` **(바꾸기)**
  - 12 Derek Hansen `순회간호사` — KP 12.0·12.2 `… hold the drape steady.`는 C-arm을 미는 순회간호사가 소독간호사에게(slider 12 cue `스크럽에게`) → `소독간호사` **(바꾸기)**
  - 2 Diane Foster `순회간호사` — KP 2.0·2.2는 여는 사람(순회간호사), 2.1은 여는 사람에게 하는 지시 → 셋 중 둘에 맞게 `소독간호사` **(약하게 바꾸기)** — 2.1은 그래도 어긋남
  - 10 Brian Walsh `순회간호사` — KP 10.0·10.2 `You can observe from over here safely.`는 일상복 차림 방문자·견학자에게(slider 10 cue, context 10) → 방문자·견학자 persona **(약하게 바꾸기)**
  - 보고만: 16(persona `소독간호사`는 swap 16 `순회간호사 → 스크럽`과 맞음. 다만 16.2 `Stop using it and pull a verified set.`은 순회간호사가 상대 소독간호사에게 세트를 꺼내라고 시키는 꼴 — 세트를 꺼내는 것은 보통 순회간호사 자신), 18(18.1은 참관자에게 — 한 장면에서 두 사람에게 말하는 것은 흔함), 비KP 15.4 `I'll lead the re-gowning while you reset the table.`(멸균 테이블 정리를 순회간호사에게 맡김)

**KP chunks 구 경계(보고만 — 대안은 V5·V8·V9 함수로 확인)**
- 6.0 `— that's strike-through / contamination` → `["There's a wet spot", "— that's", "strike-through contamination", "."]`
- 10.0 `from the sterile / field` → `["Please step back", "from", "the sterile field", "."]`
- 13.1 `onto the sterile / area` → `["Don't pick it", "back up", "onto", "the sterile area", "."]`
- 15.0 `in the sterile / field` → `["We have", "a major break", "in", "the sterile field", "."]`
- 17.0 `immediate-use steam / sterilize this one` → `["Can we", "immediate-use steam sterilize", "this one", "?"]`
- 19.1 `to keep this / field sterile` → `["Give me", "a second", "to keep", "this field sterile", "."]`
- 19.2 `risks a serious / infection later` → `["Rushing now", "risks", "a serious infection", "later", "."]`
- (약) 2.0 `away from / the field` → `["I'll peel", "the pack open", "away", "from the field", "."]`
- (약) 5.1 `gloves, and / a full-body drape`(and로 끝남) → `["Cap, mask,", "sterile gown,", "gloves,", "and a full-body drape", "."]`
- (피할 수 없음) 5.0 `maximal sterile barrier / precautions` — V8이 조각 4개를 요구해 명사구를 어딘가 끊어야 함. 고르자면 `["We need", "maximal", "sterile barrier precautions", "for this line", "."]`
- (피할 수 없음) 18.1 `out of the sterile / zone` — `out of`를 떼면 V9(of로 끝남), 붙이면 V8 조각 부족. 고르자면 `["I", "need you", "to step back", "out of the sterile zone", "."]`

---

## 10. B에게 넘길 것(참고)
- 문장이 바뀌어 v46 필드를 새로 쓸 곳: **17.3(S1)**, 16.4(S2, 약). KP를 바꾸면 11.1·10.1·2.1·7.2.
- 문장 ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳: 15.3·20.3·10.4·3.4·2.3·11.4(S4), 2.2·17.0·15.0·19.1·2.0·7.2·13.2·18.1·0.4(KO1~KO9). 지금 19.1의 distractorsKo `이 스탠드를 … 유지할 잠깐만 주세요.`는 원문 ko의 비문을 그대로 따라 씀.
- chunks만 바뀌는 곳: 1.4·7.3·19.4·2.3(S3) — decoy가 새 청크와 겹치지 않는지만 확인(지금은 안 겹침).
- 2.1 why에 무겁거나 날카로운 물품 단서(K4).
- order(이 검토 범위 밖, 눈에 띈 것): 4 줄 3 `With that done, everything on the field is accounted for.` — 배열·스탠드 정리만으로 '파악됐다'고 함(slider 4·N2와 부딪힘, 예 `Once we count, everything on the field is accounted for.`) · 15 줄 1 ko `큰 붕괴`·20 줄 1 ko `그 붕괴를` → `무균이 크게 깨졌어요`·`무균이 깨진 걸` · 17 줄 1 ko `즉시멸균 증기로 소독할` → `즉시 사용 증기멸균할` · 10 줄 4 ko `필드를 깨끗하게 유지해` → `필드 주변을 비워` · 0 줄 3 ko는 KO9에 맞춰 `테이블의 멸균된 쪽`이 자연스러우면 함께.

---

## 11. 종합

멸균 기법의 바탕(필드 높이 아래는 오염, 손은 허리 위, 비멸균자는 멀리·필드 위로 뻗지 않기, 물기·손상·지표 이상이면 쓰지 않기, 지연되면 덮기, 큰 파괴는 바로잡고 기록·보고, 최대멸균장벽 구성)은 AORN·CDC 원문과 맞고, 오염을 닦아 쓰기·의심 넘기기·보고 미루기·은폐 동조를 정답으로 가르치는 곳은 없다. 위치 분포도 고르다. 다만 **w-check의 비하 속어 `chick`, 정답이 둘인 오답 2개(parcel·implement), 낡은 말 flash를 가르치는 17.3, 정답이 둘인 slider 12, 축이 없는 slider 4와 부딪히는 swap 4 note, 다른 내용으로 쓴 context 9**를 고쳐야 하고, 품사가 다른 오답이 60단어로 많아 함께 손보면 좋다. ko에서는 sterilize를 '소독'으로, break를 '붕괴'로, clear를 '깨끗하게'로 옮긴 곳을 고친다. ★와 [사실] 항목을 고친 뒤 다시 검사를 통과하면 내보내도 된다.

**개수:** 고칠 것 **43건** = 단어 20(W1~W20) · 뉘앙스 5(N1~N5) · context 5(C1~C5) · 문장 4(S1~S4 — S3는 4문장, S4는 6문장) · KP ko 9(KO1~KO9). 그중 **★ 8건**(W1·W2·W3·N1·N2·N3·C1·S1). **안전·사실 2건:** [안전] 0 · [사실] S1(★)·N5(약) 2 — 이와 별도로 정본 tagline 17의 [사실]은 U1(사용자 결정)로 셈. 이와 별도로 불쾌한 말 1(W1, ★). (약)·(선택) 표시 17건(W12·W13·W14·W16~W20·N4·N5·C4·C5·S2·KO5·KO7·KO8·KO9). KP 사용자 결정 9건 검토 — **바꾸기 권고 0, 유지 9**(K3 강하게, K1·K4·K6 약하게, K2·K5·K7·K8·K9). 정본 사용자 결정 2건(U1 tagline 바꾸기 중간 · U2 persona 바꾸기 4·약하게 2·보고만 3). KP chunks 보고 11건(그중 피할 수 없음 2).
