# or-preop-meds — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-preop-meds.yaml`(A·B 합본, 검사 통과 — `verify_one_theme.py or` 다시 돌려 `==> 통과`, 경고 0). 단어 169(base 186: 17개 삭제), 상황 21(문장 106), 뉘앙스 63(slider 21 · context 21 · swap 21 · pair 0 · reel 0). 변경 목록 60건. 대상 파일·정본은 수정하지 않았다.

표시: **[안전]** = 학습자가 그대로 따라 하면 환자에게 해가 갈 수 있는 것. **[범위]** = 간호사가 처방자·마취과·집도의 몫(약 중단·계속·용량·브릿징·역전제·수술 진행 여부)을 정하는 말. **[사실]** = 미국 병원 관행·약리와 다름. **[3인칭]** = 대화 상대(정본 persona)를 그 앞에서 3인칭으로 부름. **★** = 꼭 바꿀 것.
문장 `en`을 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓰고**, 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`, order 줄도 맞춘다(항목마다 적음). 문장 `ko`만 고치면 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓴다.

**판정 기준(수술 전 투약 확인):** 수술 전 약 중단·계속·용량 조정·브릿징 여부는 처방자(집도의·마취과·심장내과 등)가 정하고, 간호사는 복용 여부·마지막 복용 시각·용량을 확인해 기록하고 보고한다. 약을 주는 말은 오더·프로토콜을 따르거나 묻는 꼴. 저혈당으로 의식이 떨어진 환자에게는 입으로 주지 않고 정맥 포도당(지시·프로토콜). 와파린 출혈 역전(비타민 K·PCC)은 지시로 투여. 장기 스테로이드 복용자는 HPA 축 억제로 스트레스 용량이 필요할 **수 있고** 판단은 처방. DOAC 중단 기간은 신기능(크레아티닌 청소율)과 출혈 위험에 따른다. 메트포르민 자체는 신독성이 없고, 조영제로 신기능이 떨어지면 메트포르민이 쌓여 젖산산증 위험이 생긴다(ACR). 최근 약물방출 스텐트에서 이중 항혈소판제를 둘 다 끊으면 스텐트 혈전증 위험이 커진다. 침상 번호는 위치를 말하는 말이지 환자 식별자가 아니다(NPSG.01.01.01 — 식별은 이름+생년월일).

**정본 persona(대화 상대):** 0~13·20 환자, 14 Dr. Alan Reyes(마취과), 15 Dr. Priya Nair(마취과), 16 Dr. Mark Ellison(마취과), 17 Jordan Blake(순회간호사), 18 Dr. Susan Lang(마취과), 19 Dr. Kevin Ortiz(외과 — 집도의).

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 2 | 소리·철자가 닮은 말로 고른 것은 일관되나 **품사가 다른 오답이 57단어에 하나 이상**(+약 1)(§7 표 — tell→`tall`, check→`cheek`·`chick`, hold→`hole`·`hood` 등). **정답으로도 맞는 오답 5**(adjust↔`adapt`, hard↔`harsh`, go in↔`get in`, go back↔`go over`, ketone↔`acetone`), 상표명 대문자로 정답이 드러나는 것 1(warfarin↔`Plavix`·`Eliquis`) |
| 2 distractorsKo·다른 뜻 | 3 | 길이 위반 0, 정답의 다른 뜻을 쓴 오답 0. **D50 ko에 영어 답 `(D50)`**, 두 오답이 같은 뜻이라 정답이 보이는 것 5(start `끝내다·중지하다` 등), reversal `응고제`가 PCC와 겹침 |
| 3 cue | 4 | 정답 영어·파생형 노출 0. ko를 되풀이 2(timing·order), 태그된 문장과 어긋난 cue 2(help·take) |
| 4 chips·decoyChips | 3 | **anesthesia decoy `ana`로 대체 철자 `anaesthesia`가 조립됨**(or-preop-anxiety와 같은 결함). 술·속어·무기 조각 3(`rye`·`dump`·`axe`). 금칙어 목록·조합 걸림 0 |
| 5 뉘앙스 사실 | 4 | why·notes 대부분 맞음(스트레스 용량은 처방, D50 정맥, DOAC 시점·신기능, INR, DES·DAPT, 보조제 출혈). context 17 why가 '주입 직후 재측정'을 가르침(KP 17.1은 몇 분 뒤). slider 17 오답 '의식 저하 환자에게 입으로 주스'는 why가 틀렸다고 풀어 주지만 지시서가 v46 오답에서 금한 처치라 N4에서 함께 뺌 |
| 6 뉘앙스 설계 | 2 | **context 21개 중 18개가 '같은 뜻·안 맞는 자리'가 아니라 같은 듣는 사람에게 겁주기·무시·단정·빈정대기(다른 내용)** — 형제 or-preop-anxiety C1~C13·core-family-or N7~N14 기준. **slider 21개 중 6개가 약함→강함 축이 깨짐**(1·10·15·17·18·19), 1개는 축이 흐림(9). 정답 칸·장면 위치 분포는 7·7·7로 좋음 |
| 7 결정 11 | 3 | 변경 60건(삭제 17·ko 7·문장 태그 36)은 타당. 놓친 것: go back ko `돌아가다`(문장은 수술실로 들어감), full `가득 찬`(a full dose), ask `묻다`(asked you to do), D50 ko 영어, bleed 헤드워드(6문장 모두 bleeding), reversal 단독 헤드워드(15.1의 reversal agent), stay `머무르다` |

---

## 2. 사실 오류·심각한 문제

1. **[설계] context 18개가 핸드오프 모양이 아님** — 어색한 장면이 모두 OK 장면과 **같은 듣는 사람**(환자↔환자, 간호사→마취과↔간호사→마취과)에게 `(겁주듯)`·`(가볍게 넘기며)`·`(빈정대며)`·`(진단하듯)` 같은 다른 내용을 말한다. "그 말을 듣는 사람에게 맞지 않게 쓴 곳"(TASK 9)이 아니라 어디서 해도 틀린 말이다. 형제 검토와 같은 기준으로 **같은 뜻을 차트·의료진 말투로 환자에게 한 장면**으로 다시 쓴다. → C1~C18.
2. **[설계] slider 6개 축이 깨짐(1·10·15·17·18·19)** — 정답이 가운데여야 할 말이 끝에 있거나(10·15·19), 두 보기가 같은 쪽이라 축이 없음(18). 17은 축이 '지켜보기 < D50 < 입으로 주스'로 깨졌고, 오답 `Let's give her juice by mouth right away.`는 지시서가 v46 오답에서 금한 처치("의식 저하 환자에게 입으로 당")라 함께 뺌. → N1~N6.
3. **[사실] 문장 8.3 `Metformin and contrast dye together can be hard on your kidneys.`** — 메트포르민은 신독성이 없다. 조영제가 신장에 부담이 되고, 신기능이 떨어지면 메트포르민이 쌓여 젖산산증 위험이 생기는 것이 근거(ACR). 학습자가 '메트포르민이 신장을 해친다'로 배운다. w-hard·w-together example, order 8 줄 3도 같은 말. → S1.
4. **[3인칭] 문장 14.4 `I'll report this to the surgeon and anesthesia right now.`** — 상황 14의 대화 상대는 마취과 의사(Dr. Reyes). 마취과 앞에서 '마취과에 보고하겠다'. order 14 줄 3도 같은 말. KP 19.2(상대가 집도의인데 `…and the surgeon`)도 같은 꼴 → §9 K1.
5. **[사실·흐름] 문장 18.3 `Tell me exactly when the stent was placed.`** — 대화 상대는 마취과 의사이고, 바로 앞 KP 18.0에서 간호사가 이미 "두 달 전에 넣었다"고 보고했다. 동료에게 하는 말로도, 환자에게 하는 말(the stent)로도 맞지 않음(저작자 A 지적 동의). → S3.
6. **정답이 둘인 단어 오답** — adjust↔`adapt`(`so the team can adapt the plan safely`), hard↔`harsh`(`can be harsh on your kidneys`), go in↔`get in`(`before we get in`), go back↔`go over`(`before you go over to surgery`), ketone↔`acetone`(아세톤은 케톤체 셋 중 하나). → W1~W4·W7.
7. **anesthesia 조각 `ana` + `es` + `the` + `sia` = `anaesthesia`**(영국식 맞는 철자) — 정답을 다른 경로로 조립. → W6.
8. **D50 ko `포도당 주사(D50)`** — 듣고 뜻 고르기에서 보기에 영어 답이 그대로 있음(오답도 `(IV)`·`(NS)`). → W5.
9. **[사실] KP 12.2 ko `제 곁에 계세요`**(오역) — "Stay with me"를 환자에게 '곁에 있어 달라'로 옮겨 역할이 뒤집힘(TASK 7번이 이 사례를 그대로 듦). ko만 고침 → KO1.
10. **[범위] KP 19.1 `That's too high to proceed safely today.`** — 간호사가 집도의에게 진행 불가를 판정(저작자 A·B 지적). 같은 주제 swap 19·slider 14·19가 '진행 여부는 의사가 정한다'를 가르치는 것과 어긋남 → §9 K2.

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

모든 대안 오답은 `verify_lesson_content.length_tell`로 길이(1.25배·3자)를 확인했다(걸림 0).

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| W1 ★ | w-adjust `distractorsEn` `adapt` | `so the team can adapt the plan safely`가 자연스럽고 뜻도 거의 같음 — 정답 둘 | `[adjoin, adjourn]` |
| W2 ★ | w-hard `distractorsEn` `harsh` | `can be harsh on your kidneys`가 그대로 맞음, cue "몸이나 장기에 부담이 되어 견디기 어려운 것"에도 맞음 | `[hardy, hasty]` |
| W3 ★ | w-goin `distractorsEn` `get in` | `before we get in` = 들어가다. cue "수술방 안으로 들어갈 때"에 맞음 | `[go on, give in]` |
| W4 ★ | w-goback `distractorsEn` `go over` · `ko` 돌아가다 | `before you go over to surgery`(수술실로 건너가다)가 자연스러움 — 정답 둘. ko `돌아가다`는 미국식 'go back(수술방 안쪽으로)'을 '되돌아가다'로 옮겨 태그된 두 문장 ko(`수술실로 들어가시기 전에`·`들어가시기 전에`)·cue와 어긋남. `들어가다`로 하면 w-goin과 같은 ko | dEn `[go out, go ahead]` · ko `수술실로 가다`(distractorsKo `[나가다, 기다리다]` 그대로 — 길이 통과). changes `{kind: word, id: w-goback, fields: [ko]}` |
| W5 ★ | w-d50 `ko` 포도당 주사(D50) · `distractorsKo` | 듣고 뜻 고르기 보기에 영어 답 `(D50)`이 그대로 있음, 오답도 `(IV)`·`(NS)`로 모양이 같아 괄호만 보고 고름 | ko `고농도 포도당 주사` · dKo `[인슐린 정맥 주사, 생리식염수 주사]` · cue(지금 cue에 새 ko가 그대로 들어 있어 함께 바꿈) `저혈당이 위험할 때 정맥으로 급히 밀어 넣는 진한 당 용액 — 의식이 떨어진 환자에게 입 대신 쓴다`. changes `fields: [ko]`. exKo(17.1 문장 ko)는 그대로. (이 검토가 낸 새 ko·헤드워드 W4·W5·W12~W16 모두 cue에 ko가 되풀이되지 않음 — 스크립트 확인) |
| W6 ★ | w-anesthesia `decoyChips` `ana` | `ana`+`es`+`the`+`sia` = `anaesthesia`(영국식 맞는 철자) — 정답을 다른 경로로 조립(형제 or-preop-anxiety와 같은 결함, 스크립트로 확인) | `[amn, thy]`(amnesia 오답과 이어지고 어느 조합도 맞는 철자가 안 됨 — 확인함) |
| W7 ★ [사실] | w-ketone `distractorsEn` `acetone` | 아세톤은 케톤체 셋(아세토아세트산·베타하이드록시부티르산·아세톤) 중 하나 — `with acetone`도 사실로 읽힘 | `[ketamine, keratin]` |
| W8 | w-warfarin `distractorsEn` `Plavix`·`Eliquis` | 오답만 대문자 상표명, 정답은 소문자 일반명 — 모양으로 고름 | `[clopidogrel, apixaban]`(일반명. apixaban은 cue "혈액검사 수치를 보며 용량을 맞춘다"로 갈림) |
| W9 | w-stat `distractorsEn` `star`·`slat` | 둘 다 명사, 장면과 동떨어짐 | `[PRN, routine]`(같은 분야 — 필요시·정기 검사) |
| W10 | w-check `distractorsEn` `chick` | 명사이고 여성 비하 속어(core-safety-or W19에서 decoy로 걸린 말) | `[cheat, chuck]`(§7 표와 같음) |
| W11 | distractorsEn 품사 · (약) push `rush` | 57단어(+약 1)에서 오답이 정답과 품사가 다름. push의 `rush`는 `rush the D50`(빨리 가져오다)로 읽혀 cue '빠르게 밀어 넣다'에 걸침 | **§7 표의 대안 그대로**(push `[pull, pour]`) |
| W12 [사실] | w-full `ko` 가득 찬 | 태그된 유일한 문장 14.1 `a full dose`는 '전체 용량'(문장 ko도 `전체 용량`). `가득 찬`은 그릇이 찬 것 | ko `전체의`(distractorsKo `[절반의, 가벼운]` 그대로 — 길이 통과). changes `fields: [ko]` |
| W13 | w-ask `ko` 묻다 | 태그된 유일한 문장 3.2 `what your doctor asked you to do`는 '하라고 한 것(요청)'. 오답 `지시하다`는 새 ko와 겹침 | ko `요청하다` · dKo `[대답하다, 거절하다]`. changes `fields: [ko]` |
| W14 (결정 11 헤드워드) | w-bleed `en` bleed · ko 출혈되다 | 태그된 6문장 모두 `bleeding`(11.1·13.2·13.4·19.3은 명사 '출혈', 15.0·15.3은 진행형). `출혈되다`는 어색한 한국어이고 cue("…새어 나오는 일")·context 15 `word: bleeding`·ko `출혈`도 명사 | en `bleeding` · ipa `/ˈbliːdɪŋ/` · ko `출혈` · chips `[[bleed, ing]]` · decoyChips `[breed]` · dEn `[breeding, blending]` · dKo `[응고, 염증]` · example·exKo 그대로(11.1). 6문장 모두 `word_appears`로 잡힘(확인). id는 그대로. changes `fields: [en, ko, ipa]` |
| W15 (결정 11 헤드워드) | w-reversal `en` reversal · ko 역전제 / w-agent | `reversal`은 15.1 `reversal agent` 한 곳뿐이고 ko `역전제`는 agent(제)까지 포함한 뜻. 따로 있는 w-agent(약제)는 같은 구의 반쪽. by heart·right away처럼 구 헤드워드로. dKo `응고제`는 PCC(응고인자 복합체)·비타민 K와 겹쳐 읽힘 | w-reversal: en `reversal agent` · ipa `/rɪˈvɜːrsəl ˈeɪdʒənt/` · ko `역전제` · chips `[[re, ver, sal], [a, gent]]` · decoyChips `[verse]` · dEn `[reducing agent, relaxing agent]` · dKo `[이완제, 진통제]` · cue `항응고제 같은 약이 낸 효과를 거꾸로 되돌리는 약 — 출혈 중 응고를 빨리 되찾아야 할 때 찾는다`. w-agent: 15.1 `words`에서 빼고 은행에서 삭제(다른 문장 없음), swap 15 `words`에서도 뺌. changes `{kind: word, id: w-reversal, fields: [en, ipa]}`·`{kind: sentence, situation: 항응고제 미중단 응급 출혈, index: 1, fields: [words]}`·`{kind: word-remove, id: w-agent}`. 상황 15 단어 19 → 18 |
| W16 (약) | w-stay `ko` 머무르다 | 태그된 12.2 `Stay with me`(정신 놓지 말라)·15.2 `stay on it`(계속 챙기다) 어느 쪽도 '머무르다'가 아님 | ko `계속 있다`(dKo `[떠나다, 돌아오다]` 그대로 — 길이 통과) · cue `손을 놓거나 자리를 뜨지 않고 그대로 이어 갈 때 — 정신을 놓지 말라거나 일을 계속 챙긴다고 할 때`. exKo는 KO1 새 ko. changes `fields: [ko]` |
| W17 (약) | 두 오답이 같은 뜻인 distractorsKo | start `[끝내다, 중지하다]` · match `[어긋나다, 달라지다]` · right away `[잠시 후에, 나중에]` · exact `[비슷한, 대략적인]` · first `[나중에, 마지막으로]` — 둘이 같은 뜻이라 남는 하나가 정답으로 보임 | start `[끝내다, 미루다]` · match `[어긋나다, 대신하다]` · right away `[잠시 후에, 정기적으로]` · exact `[대략적인, 평범한]` · first `[나중에, 함께]`(모두 길이 통과) |
| W18 (약) | cue | help "부담을 덜도록 곁에서 거들 때"인데 문장은 `That helps me know`(정보가 도움이 됨) · take "약을 입으로 먹는다"인데 3.0·3.1은 인슐린 · timing·order가 ko(`시점`·`지시`)를 되풀이 · bed "번호로 부르기도 한다"가 침상 번호를 환자 부르는 말로 읽힘 | help `어떤 정보나 행동이 일을 쉽게 해 줄 때 — 그러면 알 수 있다고 할 때` · take `약을 먹거나 맞는다고 말할 때 — 처방대로 쓰는 일` · timing `언제 하느냐의 문제 — 약을 끊은 때와 수술 사이의 간격` · order `의사가 약이나 검사를 하라고 공식으로 내려 차트에 남는 것` · bed `환자마다 배정된 누워 있는 자리 — 위치를 말할 때 번호를 붙이지만 환자 확인은 이름·생년월일로 한다` |
| W19 (약) | decoyChips | contrast dye `rye`(호밀 위스키 — 술) · pump `dump`(배변 속어) · ask `axe`(무기) — core-safety-or가 술·속어 조각을 바꾼 기준 | `dew` · `lump` · `ash` |
| W20 (약) | w-yesterday `chips` `[yest, er, day]` | `yest`는 형태소가 아님 | `[[yester, day]]` |

**결정 11에서 고치지 않고 보고만:** w-bloodthinner ko `혈액 희석제`와 문장 ko(0.0 `혈액 희석제` · 7.0·7.3·14.0 `항응고제`)가 갈리지만, 카드 ko는 환자 말(일상어)이고 문장 ko는 장면에 맞춘 번역이라 둘 다 틀리지 않음(4.0만 KO3). w-hold ko `보류하다`는 태그 4문장 중 셋이 약 중단이나 '잠시 멈춰 둔다'는 뜻이라 둠. w-herbal ko `한약의`는 좁지만 상황 제목(한약·보조제)과 맞춤. w-sugar ko `당`은 혈당 문장에 붙지만 w-bloodsugar(`혈당`)와 가르려는 값이라 둠. ipa 일부가 영국식 모음(`/ʃɒt/`·`/stɒp/`·`/rɪˈdjuːs/` 등 base 값) — 이 검토 범위(결정 11 목록) 밖이라 보고만.

---

## 4. 고칠 것 — 뉘앙스

### 4-1. slider·swap

slider 21개를 하나씩 축으로 읽었다(§8). 약→강이든 강→약이든 한 축으로 단조로 읽히면 통과로 보고(4·7·13·16은 강→약), **가운데 정답이 끝에 있거나 두 보기가 같은 쪽이라 축이 없는 것**만 고친다. 새 보기 길이는 모두 셌다(정답이 혼자 가장 긴 것 0).

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| N1 ★ | 상황 1 slider | `[0]* narrow it down with your last meal` · `[1] just guess the hour` · `[2] be certain and give me the minute` — 정밀도 축으로는 '찍기 < 좁히기 < 분 단위 확신'이라 정답이 끝에 있으면 깨짐 | 정답 칸 0을 지키고 압박 축으로: scale `["Let's narrow it down with your last meal.", "Try hard to remember the exact hour for me.", "Please be certain and give me the minute."]`(41·43·41), answerAt `0`. why `확실하지 않은 환자에게 정확한 시각을 떠올려 내라고 몰거나 분 단위까지 확신하라고 하면 부담만 커지고 틀린 기록이 남기 쉬워요. 식사나 일과 같은 다른 단서로 시각을 좁혀 가며 기억하는 만큼만 정확히 적어요.`('아무 시각이나'는 swap 1이 가르침) |
| N2 ★ | 상황 10 slider | `[0]* tell the team; they'll decide` · `[1] don't need anything extra` · `[2] definitely need a stress dose` — '필요 없다 < 팀이 정한다 < 꼭 필요하다'라 정답이 가운데여야 함 | scale `["You don't need anything extra today.", "I'll tell the team; they'll decide.", "You definitely need a stress dose."]`(36·35·34), answerAt `1`. why 그대로 |
| N3 ★ | 상황 15 slider | `[0] watch and mention later` · `[1] give a reversal agent on my own` · `[2]* draw a stat coag panel and get orders` — '미룸 < 검사·오더 받기 < 지시 없이 투여'라 정답이 가운데여야 함 | scale `["I'll watch it and mention it to you later on.", "I'll draw a stat coag panel and get orders.", "I'll give a reversal agent on my own now."]`(45·43·41), answerAt `1`. why 그대로 |
| N4 ★ | 상황 17 slider | 축이 '지켜보기 < D50 < 주스'로 깨짐(정답이 가운데에 있는데 [2]가 더 센 말이 아님). 덧붙여 `[2] Let's give her juice by mouth right away.`는 지시서가 v46 오답(뜻·빈칸·decoy)에서 금한 바로 그 처치("의식 저하 환자에게 입으로 당")라, 축을 고치는 김에 빼기를 권함 — slider 오답은 why가 틀렸다고 풀어 주므로 이 주제의 다른 slider·swap 오답(9 `turn it off`, 15 `reversal agent on my own`)처럼 안전 결함으로 세지는 않음 | scale `["Someone could look in on her soon.", "Let's recheck her sugar again in a while.", "Can we push D50 and recheck her sugar?"]`(34·41·38), answerAt `2`. why `혈당 38에 반응이 거의 없으면 누가 들여다보거나 나중에 다시 재기를 기다릴 때가 아니에요. 바로 정맥 포도당(D50)을 지시나 프로토콜에 따라 요청하고, 주입 뒤 혈당을 다시 재요. 반응이 떨어진 환자에게는 입으로 먹이지 않아요.` |
| N5 ★ | 상황 18 slider | `[0] stop both as planned and move right on`과 `[1] keep going and see how it goes`가 같은 쪽(그대로 진행) — 축이 없음 | scale `["Let's stop both as planned and keep going.", "Let's ask him if his cardiologist agreed.", "Let's loop in cardiology before we go on."]`(42·41·41 — 확인의 깊이: 없음 < 환자 말 < 심장내과), answerAt `2`. why 끝에 `환자 말만 듣고 넘어가지도 않아요.` 더함 |
| N6 ★ | 상황 19 slider | `[0]* telling now` · `[1] mention at the end of the day` · `[2] cancel the case by myself` — '미룸 < 보고 < 혼자 취소'라 정답이 가운데여야 함 | 정답 칸 0을 지키고 지연 축으로: scale `["I'm telling anesthesia and the surgeon now.", "I'll tell them once this next case is done.", "I'll mention it to someone at the end of the day."]`(43·43·49), answerAt `0`. why 그대로('취소는 의사가 정한다'는 swap 19·slider 14가 가르침). K1을 바꾸면 `words`에서 w-surgeon을 뺌(상황 19 문장에 surgeon이 없어짐 — V15) |
| N7 (약) | 상황 9 slider `[1] Change it however you think is best.` | 끄기·그대로 사이의 '바꾸는 정도' 축에서 [1]은 누가 정하느냐의 말이라 축이 흐림 | `[1]` → `Turn the basal down a little for now.`(37) — '끄기 > 줄이기 > 그대로'. answerAt `2` 그대로. why 끝에 `기저 주입률을 줄이라고 하는 것도 간호사가 정하지 않아요.` 더함 |
| N8 (약) [3인칭] | 상황 14 slider cue `Colleague: "Bed 4 took his full dose…"` | 정본 persona는 마취과 의사(Dr. Reyes)라 정답 `I'll tell the surgeon and anesthesia now.`가 상대를 3인칭으로 부름. cue가 침상 번호로 환자를 부름 | cue `Preop nurse: "The patient in bed 4 took his full dose of apixaban this morning; the hold order wasn't followed."`(정답·why 그대로). S2를 반영하면 `words`에서 w-anesthesia를 뺌(V15) |
| N9 (약) | 상황 0 slider `[2]* I need the exact name before you go.` | `before you go`는 '가시기(떠나시기) 전에'로 읽힘 | `I need the exact name before surgery.`(37) |
| N10 (약) | swap `words` | swap 17 `[w-need, w-respond]` — w-respond는 보기 어디에도 없음 · swap 13 `[w-increase, w-bleed, w-need, w-supplement]` — w-supplement는 보기에 없음 | swap 17 `[w-need]` · swap 13 `[w-increase, w-bleed, w-need]`. W15를 반영하면 swap 15 `[w-get, w-vitamin, w-reversal]` |

### 4-2. context — 핸드오프 모양(v46 7번)

21개 모두 `word`가 세 장면 `en`에 있다(`word_appears` 21/21, W14 0). 어색한 장면 칸 0:7 · 1:7 · 2:7. 그러나 **21개 모두 어색한 장면의 듣는 사람이 OK 장면 하나와 같다**(환자에게 ↔ 환자에게 (겁주듯), 간호사 → 마취과 ↔ 간호사 → 마취과 (모호하게)). 이 가운데 **같은 뜻을 말투만 맞지 않게 한 것은 3개**(1 `last` 줄여 몰아붙이기, 15 `bleeding` 의료진에게 흐리기, 17 `recheck` 응급에 돌려 말하기 — 형제 or-preop-anxiety가 통과시킨 '서두르며 줄임말·다그침'과 같은 꼴)이고, **18개는 겁주기·무시·단정·빈정대기·진단처럼 다른 내용(어디서 해도 틀린 말)**이다. 형제 or-preop-anxiety C1~C13·core-family-or N7~N14와 같은 기준으로, 어색한 장면을 **같은 뜻을 차트·의료진 말투로 환자에게 한 말**로 다시 쓴다(칸 위치는 그대로 — 분포 7·7·7 유지). 새 장면 18개 모두 `word_appears` 확인, 바꾼 `fix`는 같은 뜻을 쉬운 말로 한 것.

| # | 상황·word(칸) | 지금 어색한 장면 | 새 `who` · `en` | `fix` | 새 why |
|---|---|---|---|---|---|
| C1 | 0 need([0]) | `You need to remember the name right now, or we can't go on.`(압박·협박) | `환자에게 (차트 투로)` · `You need anticoagulant reconciliation completed before OR transfer.` | 그대로 | `뜻은 셋 다 '필요하다'예요. 차트에는 짧게 적어도 되지만, 환자에게 '항응고제 대조(reconciliation)·수술실 이송' 같은 말로 하면 무엇이 필요한지 알아듣기 어려워요. 정확한 이름이 필요하다고 쉬운 말로 하고, 약병이나 목록을 같이 찾아봐요.` |
| C2 | 2 skip([2]) | `You skipped the pills? I hope that didn't ruin everything.`(겁주기) | `환자에게 (차트 투로)` · `You skipped your oral hypoglycemics this AM per preop instructions.` | 그대로 | `뜻은 셋 다 '약을 걸렀다'예요. 차트에는 '경구 혈당강하제·AM'처럼 줄여 적지만, 환자에게 그대로 말하면 무슨 약 얘기인지 알아듣기 어려워요. 당뇨약이라고 쉬운 말로 하고, 말해 줘서 고맙다고 한 뒤 지시와 맞춰 봐요.` |
| C3 | 3 dose([0]) | `Your dose was wrong. You gave yourself too little, plain and simple.`(대조 전 단정) | `환자에게 (의료진 말투로)` · `Your dose needs reconciliation against the perioperative insulin order.` | 그대로 | `뜻은 셋 다 '용량'이에요. 차트와 팀에는 '감량·오더 대조' 같은 말로 짧게 적어요. 하지만 환자에게 '수술 전후 인슐린 오더와 대조(reconciliation)' 같은 말을 쓰면 무엇을 하려는지 몰라 불안해요. 맞은 양을 같이 보고 지시와 비교해 보자고 쉬운 말로 해요.` |
| C4 | 4 aspirin([1]) | `Oh, just an aspirin? That barely counts.`(틀린 내용) | `환자에게 (약리 설명 투로)` · `Aspirin irreversibly inhibits platelet aggregation for the platelets' lifespan.` | 그대로 | `뜻은 셋 다 '아스피린'이에요. 차트에는 복용 사실과 마지막 시각을 짧게 적어요. 하지만 환자에게 '혈소판 응집을 비가역적으로 억제한다' 같은 약리 설명을 하면 알아듣기 어렵고 겁만 나요. 소량도 중요해서 마지막으로 드신 때를 적는다고 쉬운 말로 해요.` |
| C5 | 5 number([2]) | `Your number is not good. Your number is scary.`(겁주기·다른 내용) | `환자에게 (의료진 말투로)` · `Your number is a point-of-care glucose within the reference range.` · (약) 차트 장면 `Pre-op number documented and reported to the team.`는 차트에 'number'를 끼워 넣은 말 → 장면[1] `who: 간호사 → 마취과`, `icon: speech`, `en: Her pre-op number came back within range.` | 그대로 | `뜻은 셋 다 '측정 수치'예요. 마취과에는 짧게 전해도 되지만, 환자에게 '현장 검사 혈당·참고 범위' 같은 말로 결과를 알리면 좋은 건지 나쁜 건지 알기 어려워요. 수치를 알려 주고 무슨 뜻인지 쉬운 말로 풀어 줘요.` |
| C6 | 6 shot([0]) | `Did you miss a shot? That could be a big problem.`(겁주기) | `환자에게 (의료진 말투로)` · `When was your last subcutaneous heparin shot per the bridging protocol?` | `When did you give yourself your last shot? Tell me what you remember.` | `뜻은 셋 다 '자가 주사'예요. 차트와 팀에는 정확한 말로 적어요. 하지만 환자에게 '피하·브릿징 프로토콜' 같은 말로 물으면 무엇을 묻는지 몰라 답하기 어려워요. 배에 놓던 주사를 마지막으로 언제 놓았는지 쉬운 말로 물어요.` |
| C7 | 7 timing([1]) | `The timing is everything, and yours may be off — that could be a disaster.`(겁주기) | `환자에게 (의료진 말투로)` · `The timing of your DOAC hold depends on your creatinine clearance.` | 그대로 | `뜻은 셋 다 '복용 시점'이에요. 차트와 팀에는 'DOAC·크레아티닌 청소율' 같은 말로 정확히 적어요. 하지만 환자에게 그대로 말하면 무슨 뜻인지 몰라 불안만 커져요. 신장 때문에 시점이 중요하다고 쉬운 말로 하고 마취팀과 확인한다고 해요.` |
| C8 | 8 flag([2]) | `Red flag! Metformin with dye is a huge problem, so everything is on hold.`(틀린 단정) | `환자에게 (의료진 말투로)` · `I'll flag your metformin for lactic acidosis risk with iodinated contrast.` | 그대로 | `뜻은 셋 다 '팀에 짚어 알리다'예요. 차트와 팀에는 정확한 말로 적지만, 환자에게 '젖산산증·요오드 조영제' 같은 말을 쓰면 무섭게 들리고 무슨 뜻인지도 알기 어려워요. 팀에 알려서 팀이 정한다고 쉬운 말로 해요.` |
| C9 | 9 pump([0]) | `Is that pump even working? Those pumps break all the time.`(근거 없는 불안) | `환자에게 (의료진 말투로)` · `What's the basal infusion on your CSII pump, and where's the cannula?` | 그대로 | `뜻은 셋 다 '인슐린 펌프'예요. 차트에는 기저 주입률과 부위를 적지만, 환자에게 'CSII·기저 주입·캐뉼라' 같은 말로 물으면 답하기 어려워요. 펌프가 어디 있고 어떻게 설정됐는지 쉬운 말로 물어요.` |
| C10 | 10 steroid([1]) | `Steroids? Those are dangerous, you shouldn't be on them.`(처방약 깎아내리기 — 멋대로 끊게 할 수 있음) | `환자에게 (의료진 말투로)` · `Chronic steroid use can cause HPA axis suppression, so stress dosing may be indicated.` | `Since you've taken steroids a long time, your body may need extra today — I'll tell the team.` | `뜻은 셋 다 '스테로이드'예요. 차트에는 장기 복용 사실을 적어요. 하지만 환자에게 'HPA 축 억제·스트레스 용량' 같은 말을 쓰면 알아듣기 어렵고 겁이 나요. 오래 드셔서 오늘 추가가 필요할 수 있다고 쉬운 말로 하고, 정하는 것은 팀이라고 알려요.` |
| C11 | 11 worry([2]) | `Don't worry, there's nothing to worry about, you'll be totally fine.`(결과 보장) | `환자에게 (차트 투로)` · `Your worry about the antiplatelet hold is noted for the cardiology consult.` | 그대로 | `뜻은 셋 다 '걱정'이에요. 차트에는 걱정을 말했다고 적지만, 환자에게 '기록됨·자문' 같은 말로 답하면 감정을 서류로 다루는 것처럼 들려요. 걱정이 당연하다고 먼저 인정하고 심장내과와 확인하겠다고 해요.` |
| C12 | 12 shaky([0]) | `You're shaky because you're nervous about surgery; it's nothing.`(넘겨짚기) | `환자에게 (의료진 말투로)` · `Shaky and diaphoretic — possible hypoglycemia, so I'm getting a POC glucose.` | 그대로 | `뜻은 셋 다 '떨림'이에요. 차트와 팀에는 '발한·저혈당 의심·현장 혈당 검사'처럼 줄여 말해도 되지만, 환자에게 그대로 말하면 알아듣기 어렵고 겁이 나요. 떨리고 땀나는 게 혈당이 낮아서일 수 있으니 바로 재 보겠다고 쉬운 말로 해요.` |
| C13 | 13 herbal([1]) | `Herbal stuff is basically junk. Why would you take that?`(깎아내리기) | `환자에게 (의료진 말투로)` · `Some herbal supplements have antiplatelet effects that raise perioperative bleeding risk.` | `Some herbal products can make you bleed more, so I'd like to write each one down.` | `뜻은 셋 다 '한약·식물성의'예요. 차트에는 이름과 양을 적어요. 하지만 환자에게 '항혈소판 효과·수술 전후 출혈 위험' 같은 말로 설명하면 알아듣기 어려워요. 일부는 피가 더 나게 할 수 있어 하나씩 적겠다고 쉬운 말로 해요.` |
| C14 | 14 order([2]) | `So the guy in bed 4 ignored the order again. Typical.`(빈정대기). fix `Bed 4 didn't hold…`는 침상 번호로 환자를 부름 | `환자에게 (보고 말투로)` · `Your anticoagulant hold order wasn't followed; I'm escalating to anesthesia.` · (약) 장면[0] `who` `간호사 → 집도의` → `간호사 → 마취과`(persona) | `It looks like your blood thinner wasn't stopped as ordered, so I'm letting your anesthesia team know.` | `뜻은 셋 다 '의사의 지시'예요. 동료와 차트에는 지시와 실제가 어떻게 다른지 사실만 짧게 전해요. 하지만 환자에게 '지시 미이행·상부 보고' 같은 보고 말투를 쓰면 꾸중을 듣는 것처럼 들려요. 약이 계획대로 중단되지 않았다고 쉬운 말로 하고, 마취팀에 알린다고 해요.` |
| C15 | 16 DKA([1]) | `It's DKA. Hold the surgery. I've decided.`(진단·결정 — 다른 내용) | `환자에게 (의료진 말투로)` · `Your glucose and ketones suggest DKA, so your case may be held.` | `Your sugar is very high, so your team wants to check you closely before surgery.` | `뜻은 셋 다 'DKA가 의심된다'예요. 마취과에는 걱정된다고 전하고 차트에는 '의심'이라고 적어요. 하지만 환자에게 'DKA·케톤·수술 보류' 같은 말을 그대로 하면 무슨 일인지 모른 채 겁만 나요. 진단과 수술 일정은 팀이 설명하고, 간호사는 혈당이 아주 높아 팀이 살핀다고 쉬운 말로 해요.` |
| C16 | 18 stent([0]) | `Just a stent, nothing major — his antiplatelets can come off, right?`(위험 가리기) | `환자에게 (의료진 말투로)` · `With a DES this recent, holding DAPT raises your risk of stent thrombosis.` | `Your stent is recent, so we're checking with your heart doctor before stopping any of your heart pills.` | `뜻은 셋 다 '스텐트'예요. 마취과와 차트에는 'DES·DAPT·스텐트 혈전증'처럼 정확히 말해요. 하지만 환자에게 그대로 말하면 알아듣지 못하고 겁만 나요. 최근에 넣은 스텐트라 약을 끊기 전에 심장내과에 확인한다고 쉬운 말로 해요.` |
| C17 | 19 INR([1]) | `INR is whatever, probably just a lab thing, so we can still go.`(무시·진행 단정) | `환자에게 (의료진 말투로)` · `Your INR is 4.8 — supratherapeutic, so the case may be delayed.` | `Your blood test shows your blood is thinner than expected, so I'm telling your surgery team now.` | `뜻은 셋 다 'INR'이에요. 차트와 마취과에는 수치를 그대로 전해요. 하지만 환자에게 '치료 범위 초과' 같은 말로 하면 무슨 뜻인지 알 수 없어 불안해요. 피가 예상보다 묽게 나왔고 수술팀에 바로 알린다고 쉬운 말로 해요.` |
| C18 | 20 alarm([2]) | `That alarm is probably nothing; they go off all the time.`(확인 없이 넘김) | `환자에게 (의료진 말투로)` · `Pump alarm with hyperglycemia — rule out occlusion and impending DKA.` | 그대로 | `뜻은 셋 다 '펌프 경보'예요. 차트와 팀에는 '폐색·DKA 배제'처럼 줄여 말해도 되지만, 걱정하는 환자에게 그대로 말하면 무슨 뜻인지 모른 채 겁만 커져요. 무엇이 떴는지 묻고 팀에 전한다고 쉬운 말로 해요.` |
| C19 (약) [사실] | 17 recheck(모양은 통과) | fix `Let's recheck her sugar right after we give the D50.`·why "주입 직후라고 시점을 분명하게" — KP 17.1은 `in a few minutes`, 저혈당 프로토콜도 처치 뒤 일정 시간(보통 15분)에 재측정 | — | `Let's recheck her sugar a few minutes after we give the D50.` | why 끝 문장 `주입하고 몇 분 뒤라고 시점을 분명하게 말해요.`(S5와 같이) |

**덧붙임(고칠 것 아님):** context `word`가 대부분 일반어(need·last·skip·dose·number·shot·timing·flag·worry·order 등)인 것은 core-safety-or·or-preop-anxiety와 같은 판단으로 **유지 권고**(세 장면이 같은 말을 자연스럽게 공유하면 허용, TASK 9). 15 `word: bleeding`은 W14를 반영하면 헤드워드와 같아짐.

### 4-3. swap `ko`
21개 모두 `before[0]`·`before[2]`가 빈 문자열(문장 통째 고르기)이고 `before[1]`은 오답 보기 안에 있다(21/21). 정답은 모두 하나. ko는 21개 모두 정답 문장의 뜻과 맞는다. 고칠 것은 5 `수치가 좋아 보이네요 — 뭔지 말씀드릴게요`(KO2와 같이 `몇인지`)뿐. 정답 보기가 대부분 그 상황 문장을 그대로 쓴 것은 형제 OR 주제와 같아 결함으로 세지 않음.

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장

대안 chunks는 모두 `assembles_to`(V5)·`meaningful_chunks ≥ min_chunks_for`(V8)·`dangling_chunks`(V9)로 확인했다. 단어 태그를 바꾼 상황은 모의로 셌다(§8 끝).

| # | 문장 | 문제 | 고칠 것 | 딸린 것 |
|---|---|---|---|---|
| S1 ★ [사실] | 메트포르민 조영 병용 #3 `Metformin and contrast dye together can be hard on your kidneys.` | 메트포르민은 신독성이 없다. 조영제가 신장에 부담이 되고, 신기능이 떨어지면 메트포르민이 쌓여 젖산산증 위험이 생기는 것(ACR) — '둘이 함께 신장을 해친다'로 배움 | en `Contrast dye can be hard on your kidneys, which clear metformin.` · ko `조영제는 메트포르민을 걸러 내는 신장에 부담이 될 수 있어요.` · chunks `["Contrast dye", "can be hard", "on your kidneys", ", which clear", "metformin", "."]` · words `[w-contrastdye, w-hard, w-kidney, w-metformin]`(w-together 빠짐 — 16.4·20.0에 남음. 상황 8 단어 15 → 14) | **B가 v46 필드 새로**. w-hard example·exKo를 새 문장으로, w-together example·exKo를 20.0 `Let's look at your pump and your last blood sugar together.` / `펌프와 마지막 혈당을 함께 살펴봐요.`로. order 8 줄 3 `That's because the dye can be hard on your kidneys, which clear metformin.` · ko `조영제가 메트포르민을 걸러 내는 신장에 부담이 될 수 있어서예요`. changes `fields: [en, ko, chunks, words]`, 그리고 example을 바꾸는 단어 `{kind: word, id: w-hard, fields: [example]}`·`{kind: word, id: w-together, fields: [example]}` |
| S2 ★ [3인칭] | 약물 중단 지시 미이행 #4 `I'll report this to the surgeon and anesthesia right now.` | 대화 상대가 마취과 의사(Dr. Reyes) — 그 앞에서 '마취과에 보고하겠다' | en `I'll also report this to the surgeon right now.` · ko `집도의께도 지금 바로 보고할게요.` · chunks `["I'll also", "report this", "to the surgeon", "right now", "."]` · words `[w-report, w-surgeon]`(w-anesthesia 빠짐 — 상황 14에서 이 문장뿐. 상황 14 단어 18 → 17) | B v46 새로. slider 14 `words`에서 w-anesthesia 뺌(V15, N8). order 14 줄 3 `I'll also report this to the surgeon right now.` · ko 같이. changes `fields: [en, ko, chunks, words]` |
| S3 ★ [사실·흐름] | 이중 항혈소판 스텐트 응급 #3 `Tell me exactly when the stent was placed.` | 대화 상대는 마취과 의사이고, 간호사가 KP 18.0에서 이미 "두 달 전"이라고 보고함. 동료에게도 환자에게도(`the stent`) 맞지 않는 말(저작자 A 지적) | en `Let me confirm exactly when the stent was placed.`(앞만 바꾼 최소 수정) · ko `스텐트를 정확히 언제 넣었는지 확인해 볼게요.` · chunks `["Let me", "confirm", "exactly when", "the stent was placed", "."]` · words `[w-confirm, w-exactly, w-stent, w-place]`(w-tell 빠짐 — 다른 상황에 남음. 상황 18 단어 18 → 17) | B v46 다시 보기(blank `exactly`는 그대로 쓸 수 있음, tag `시기 질문` → `확인 약속` 등). 이 문장을 example로 쓰는 단어 없음. changes `fields: [en, ko, chunks, words]` |
| S4 (약) [단정] | 상시 스테로이드 복용 #4 `Missing a stress dose today could put you at risk.` | 스트레스 용량이 필요한지는 아직 정해지지 않았는데(10.2 `may need`) 필요하다고 전제하고 위험을 말함 — slider 10이 '꼭 필요하다'를 오답으로 가르치는 것과 어긋남(저작자 A 지적) | en `If you need a stress dose, missing it could put you at risk.` · ko `스트레스 용량이 필요한데 놓치면 위험해질 수 있어요.` · chunks `["If you need", "a stress dose", ", missing it", "could put you", "at risk", "."]` · words `[w-need, w-stress, w-dose, w-risk]` | B v46 새로. w-risk example·exKo를 새 문장으로(changes `{kind: word, id: w-risk, fields: [example]}`). order 10 줄 4는 15단어를 넘으니 B가 `That's because missing a needed stress dose could put you at risk.`처럼 줄임. changes `fields: [en, ko, chunks, words]` |
| S5 (약) [사실] | 저혈당 의식 저하 #4 `Let's recheck her sugar right after we give the D50.` | '주입 직후' 재측정 — 같은 상황 KP 17.1은 `in a few minutes`, 저혈당 프로토콜도 처치 뒤 일정 시간(보통 15분)에 다시 잼 | en `Let's recheck her sugar a few minutes after we give the D50.` · ko `D50을 주고 몇 분 뒤에 혈당을 재확인해 봐요.` · chunks `["Let's recheck", "her sugar", "a few minutes", "after we give the D50", "."]` · words 그대로 | B v46 새로(지금 blank `give`·options는 다시 볼 것). context 17 fix·why(C19). changes `fields: [en, ko, chunks]` |
| S6 | chunks 구 경계(비KP) | 0.4 `on your / medication record`(한정사와 명사를 끊음) · 5.3 `before you / go back` · 11.4 `before we / change anything`(주어와 동사를 끊음) · 19.3 `means she's / at risk of bleeding`(절을 끊음) · 20.3 `has been / showing`(동사구를 끊음) · (약) 13.3 `about any teas, oils / , or vitamins`(나열을 고르지 않게 묶음) | 0.4 `["Let me", "write that down", "on", "your medication record", "."]`(약 — 9낱말에 4조각이라 한 군데는 끊길 수밖에 없고, 한정사와 명사를 떼는 지금보다 전치사를 떼는 쪽이 덜 끊김) · 5.3 `["This is just", "a quick finger stick", "before", "you go back", "."]` · 11.4 `["I'll check back", "with your surgeon", "before", "we change anything", "."]` · 19.3 `["A number", "that high", "means", "she's at risk of bleeding", "."]` · 20.3 `["Tell me exactly", "what", "your pump alarm", "has been showing", "."]` · 13.3 `["Please tell me", "about any teas", ", oils", ", or vitamins", "you use at home", "."]`(모두 V5·V8·V9 확인) | changes `fields: [chunks]`. B는 decoy가 새 청크와 같지 않은지, 같은 자리에 맞는지만 다시 봄 |

### 5-2. 문장 ko만 (en·chunks 그대로, changes에 `fields: [ko]`)

| # | 문장 | 문제 | 새 ko | 딸린 것 |
|---|---|---|---|---|
| KO1 ★ [사실] | 금식 중 저혈당 증상 #2 (KP) `Stay with me — we'll treat this quickly if it's low.` | `제 곁에 계세요` — 환자에게 곁에 있어 달라는 말로 역할이 뒤집힘(TASK 7번이 이 사례를 그대로 듦, 저작자 A·B 지적). B의 why도 "정신을 놓지 말라고"로 이미 씀 | `정신 놓지 마세요 — 낮으면 빠르게 처치할게요.` | distractorsKo 둘 다시. w-stay·w-treat·w-quickly·w-low exKo 같은 ko로 |
| KO2 | 입실 전 혈당 측정 #2 (KP) `Your number looks good — let me tell you what it is.` | `뭔지 말씀드릴게요` — 수치를 '무엇인지'로 옮겨 어색함 | `수치가 좋아 보이네요 — 몇인지 말씀드릴게요.` | distractorsKo 둘 다시. w-number·w-look exKo, swap 5 `ko` 같이 |
| KO3 (약) | 항혈소판제 복용 확인 #0 (KP) `Do you take aspirin or any other blood-thinning pill?` | `다른 항혈소판제` — blood-thinning pill(항응고제도 포함하는 일상어)을 항혈소판제로 좁힘. w-bloodthinning 카드 ko는 `피를 묽게 하는`(저작자 B 지적의 일부) | `아스피린이나 다른 피를 묽게 하는 약을 드시나요?` | distractorsKo 둘 다시. w-aspirin·w-bloodthinning exKo, order 4 줄 1 ko |
| KO4 (약) | 항응고제 미중단 응급 출혈 #4 `Let's get blood products ready in case we need them fast.` | `준비해 둘게요` — Let's(함께 하자)를 혼자 하겠다는 말로 옮김(저작자 B 지적) | `급하게 필요할 수 있으니 혈액 제제를 준비해 두죠.` | distractorsKo 둘 다시. w-blood·w-product·w-ready·w-fast exKo, order 15 줄 4 ko `검사 결과 급히 필요할 수 있으니 혈액 제제를 준비해 두죠` |

### 5-3. 변경 목록(`changes-or-preop-meds.yaml`, 60건) 판정
- word-remove 17건: 공통 목록 14(name·morning·time·today·doctor·patient·body·hand·home·room·know·hour·minute·now) + 목록 밖 3(thing·right·new). right는 'right now'·'the right thing'에 붙어 ko(옳은)와 맞지 않았고 w-rightaway가 있어 **타당**. 1할(18.6) 안.
- ko 7건: check→`점검하다`(confirm과 가르기)·correctly→`올바르게`·shot→`주사(한 대)`·concerned→`우려되는`·stat→`긴급히` **타당**. fast `빠르게→빨리`·place `두다→놓다`는 뜻이 그대로라 가르는 효과는 없지만 해도 없음(유지). 놓친 것: go back(W4)·full(W12)·ask(W13)·D50(W5)·stay(W16), 헤드워드 bleed(W14)·reversal(W15).
- 문장 words 36건 타당(쉬운 단어 태그 빼기 33, 뜻이 다른 태그 빼기 3 — make sure·get … ready·set of hands).
- (보고만) 간호사가 이미 아는 말이 은행에 남음: have·tell·take·need·write·start·help·think·ask·give·use·look·show·talk·keep·get·set·let·try·more·well·low·high·full·first·last·small·long·people·blood·tea·month. 1할 가까이 뺐으므로 이번에는 더 빼지 않는 것이 맞음(W15를 반영하면 w-agent 삭제로 18).

---

## 6. 저작자 메모 판정

| 메모 | 판정 |
|---|---|
| A · 2.2 (KP) `You did the right thing by skipping them.` — 지시 확인 전 단정 | **유지 권고(약)** → K5. 목표 2가 "올바른 중단이면 안심시키고"라 지시와 맞춘 뒤의 말이고, slider 2 why도 "확인한 다음 말해 줘요"로 순서를 가르침 |
| A · 3.4 `That matches the reduced dose your doctor ordered.` — 대조 뒤에만 할 말 | **유지.** 목표 2(지시와 대조)의 결과를 말하는 문장이라 장면 안에서는 대조 뒤. 감량 비율 수치를 쓰지 않은 것은 맞음 |
| A · 19.1 (KP) `That's too high to proceed safely today.` — 진행 판단은 의사 몫 | **동의** → K2(바꾸기, 약하게) |
| A · 20.2 (KP) `We'll manage this — try not to worry.` | **동의(약하게)** → K4. "We'll manage this"는 팀이 맡는다는 말이라 둬도 되고, 걸리는 것은 '걱정하지 말라' 쪽(같은 주제 뉘앙스가 "Don't worry"를 오답으로 가르침) |
| A·B · 12.2 (KP) ko `제 곁에 계세요` | **동의** → KO1(★, ko만) |
| A · 11.4 `I'll check back with your surgeon before we change anything.` — 바꾸는 주체가 간호사로 읽힘 | **유지.** `we`는 팀이고 '바꾸기 전에 집도의에게 확인'은 연결하는 말. chunks만 S6 |
| A · 10.4 `Missing a stress dose today could put you at risk.` | **동의** → S4(약) |
| A · 13.2 (KP) `Some of these can increase bleeding` | **유지.** `Some`이라 사실(은행잎·마늘·어유·비타민 E 등) |
| A · base 문장 수치(400·38·4.8·두 달·여섯 시간) | **동의.** 장면 설정이고 뉘앙스 why·notes에 중단 기간·감량 비율·혈당/INR 기준을 새로 쓰지 않은 것 확인(§8) |
| A · 17.1 (KP) `Can we push D50 …` | **유지.** 묻는 꼴이고 저혈당 프로토콜(상비 오더) 장면. slider 17 오답의 '입으로 주스'는 N4로 뺌 |
| A · 14.0 tagline의 apixaban이 문장에 없음 | 보고만(문제 없음) |
| A · 18.3 `Tell me exactly when the stent was placed.` | **동의** → S3(★) |
| A · 16.2 `Should we hold the case…` — 대상은 마취과·집도의 | **유지**(묻는 꼴) |
| A · w-hold ko `보류하다`가 "didn't hold his blood thinner"에도 | **유지.** 태그 4문장 모두 '잠시 멈춰 둔다'로 읽힘(§3 끝) |
| A · 결정 11 요약 | 타당(§5-3). 놓친 ko·헤드워드는 W4·W5·W12~W16 |
| B · 12.2 ko | KO1과 같음 |
| B · blood thinner 번역(혈액 희석제/항응고제/항혈소판제) 통일 | **일부 동의.** 4.0만 좁게 옮겨 KO3. 나머지는 카드 ko(일상어)와 장면 번역의 차이라 둠 |
| B · 15.4 ko `준비해 둘게요` | **동의** → KO4(약) |
| B · 19.1 | K2와 같음 |
| B · 5.2 (KP) `Your number looks good` — 결과 전 안심 | **유지 권고** → K6. 이 장면 결과는 정상(5.4)이라 사실인 말. 다만 B의 why "looks good은 확정이 아닌 보이는 인상"은 근거가 약함(§10) |
| B · 2.2를 order에 안 씀 | 타당 |
| B · 오답 둘 다 사실문 84/106 | B 검토 몫(보고만) |

---

## 7. 표 — distractorsEn 품사가 다른 것, 정답으로도 맞는 오답, 그 밖의 단어 오답

### 7-1. 정답으로도 맞거나 모양으로 걸러지는 오답(★ = 정답 둘)

| 단어(품사) | 지금 오답 | 문제 | 대안 |
|---|---|---|---|
| ★ adjust(동) | adapt | `adapt the plan safely` — 거의 같은 뜻(W1) | `[adjoin, adjourn]` |
| ★ hard(형) | harsh | `harsh on your kidneys` — 같은 뜻(W2) | `[hardy, hasty]` |
| ★ go in(구동) | get in | `before we get in` — 들어가다(W3) | `[go on, give in]` |
| ★ go back(구동) | go over | `go over to surgery` — 수술실로 건너가다(W4) | `[go out, go ahead]` |
| ★ ketone(명) | acetone | 아세톤도 케톤체(W7) | `[ketamine, keratin]` |
| warfarin(명) | Plavix, Eliquis | 오답만 대문자 상표명(W8) | `[clopidogrel, apixaban]` |
| (약) push(동) | rush | `rush the D50`(빨리 가져오다)로 읽혀 cue '빠르게 밀어 넣다'에 걸침 | `[pull, pour]` |
| (약) both(한정사) | bath, booth | 품사 다름 — 대안에서 `each`는 '각각'으로 both와 겹쳐 뺌 | `[either, neither]` |

### 7-2. 품사가 다른 distractorsEn — 전부(57단어 + 약 1)

정답 품사는 태그된 문장에서 쓰인 품사로 판정. 대안은 모두 같은 품사·길이 규칙 통과(스크립트 확인), 정답과 같거나 은행 단어와 뜻이 겹치는 것 없음(surgeon의 `surgery`는 지금도 쓰는 은행 단어, ko가 달라 허용).

| 단어(품사) | 지금 오답 | 품사가 다른 것 | 대안 |
|---|---|---|---|
| tell(동) | tall, till | tall(형)·till(전치사) | `[sell, yell]` |
| need(동) | knead, needle | needle(명) | `[knead, heed]` |
| exact(형) | exit, extra | exit(명·동) | `[extra, intact]` |
| write(동) | wrist, wrap | wrist(명) | `[wrap, ride]` |
| last(형) | list, lost | list(명·동) | `[lost, least]` |
| yesterday(부·명) | everyday, yesteryear | everyday(형) | `[weekday, yesteryear]` |
| help(동) | held, hemp | hemp(명)·held(과거형) | `[yelp, heal]` |
| sure(형) | shore, sore | shore(명) | `[sore, poor]` |
| think(동) | thank, thin | thin(형) | `[thank, sink]` |
| check(동) | cheek, chick | cheek(명)·chick(명, 여성 비하 속어) | `[cheat, chuck]` |
| correctly(부) | directly, correlated | correlated(형·과거분사) | `[directly, concretely]` |
| note(동) | node, nose | node(명)·nose(명) | `[nod, vote]` |
| small(형) | smell, stall | smell(동·명)·stall(명·동) | `[smart, stale]` |
| ask(동) | ash, aid | ash(명) | `[aid, bask]` |
| unit(명) | union, unlit | unlit(형) | `[union, unity]` |
| give(동) | dive, gift | gift(명) | `[dive, live]` |
| order(명) | odor, older | older(형) | `[odor, border]` |
| heart(명) | heard, heat | heard(동) | `[heat, hearth]` |
| feel(동) | fill, fee | fee(명) | `[fill, fail]` |
| number(명) | numb, member | numb(형) | `[member, lumber]` |
| shot(명) | shop, shut | shut(동·형) | `[shop, sheet]` |
| long(부) | lung, lone | lung(명)·lone(형) | `[wrong, along]` |
| hold(동) | hole, hood | hole(명)·hood(명) | `[howl, fold]` |
| together(부) | tougher, tether | tougher(형)·tether(명) | `[altogether, thereafter]` |
| place(동) | plate, plane | plate(명)·plane(명) | `[pace, lace]` |
| current(형) | cursor, curtain | cursor(명)·curtain(명) | `[concurrent, recurrent]` |
| keep(동) | keen, kneel | keen(형) | `[kneel, keel]` |
| run(동) | rub, rung | rung(명·과거분사) | `[rub, ruin]` |
| switch(동) | swish, swatch | swatch(명) | `[swish, stitch]` |
| talk(동) | tall, task | tall(형)·task(명) | `[walk, balk]` |
| let(동) | lot, lid | lot(명)·lid(명) | `[wet, net]` |
| medicine(명) | medical, medium | medical(형) | `[medium, medic]` |
| worry(동) | worth, wore | worth(형·명)·wore(과거형) | `[hurry, worsen]` |
| surgeon(명) | surgery, surgical | surgical(형) | `[surgery, sturgeon]` |
| stay(동) | stray, stag | stag(명) | `[stray, sway]` |
| treat(동) | threat, tread | threat(명) | `[tread, retreat]` |
| low(형) | law, lace | law(명)·lace(명) | `[lax, loud]` |
| sweaty(형) | sweet, sweater | sweater(명) | `[sweet, salty]` |
| mean(동) | mend, mine | mine(대·명) | `[mend, moan]` |
| increase(동) | decrease, increment | increment(명) | `[decrease, encase]` |
| use(동) | user, urge | user(명) | `[urge, ooze]` |
| bed(명) | bad, bid | bad(형) | `[pad, bud]` |
| full(형) | fall, fool | fall(동·명)·fool(명) | `[foul, dull]` |
| ago(부) | age, ego | age(명)·ego(명) | `[ahead, again]` |
| move(동) | movie, mode | movie(명)·mode(명) | `[mow, muse]` |
| forward(부) | foreword, forecast | foreword(명)·forecast(명·동) | `[backward, afterward]` |
| more(부) | mare, mire | mare(명)·mire(명) | `[less, most]` |
| expect(동) | expert, expel | expert(명) | `[expel, except]` |
| get(동) | gem, gel | gem(명)·gel(명) | `[jet, bet]` |
| stat(형·부) | star, slat | star(명)·slat(명) | `[PRN, routine]` |
| fast(부) | fist, fact | fist(명)·fact(명) | `[past, slow]` |
| first(부) | fist, thirst | fist(명)·thirst(명) | `[forth, worst]` |
| respond(동) | respect, response | response(명) | `[respect, resound]` |
| well(부) | wall, will | wall(명)·will(조동·명) | `[ill, swell]` |
| both(한정사) | bath, booth | bath(명)·booth(명) | `[either, neither]` |
| high(형) | hike, hid | hike(명·동)·hid(과거형) | `[shy, dry]` |
| try(동) | cry, tray | tray(명) | `[cry, pry]` |
| pill(명) | pull, pail | (약) pull(주로 동) | `[pail, pile]` |

**품사는 같지만 약한 것(보고만):** take `tape`·`tack`, dose `doze`, matter `master`·`batter`, people `purple`, show `snow`, flag `flaw`는 명사·동사를 겸하는 말이라 둠. 오답 대부분이 소리만 닮은 일상어(TASK 3번이 권하는 '같은 분야에서 헷갈리는 말'은 약물·검사 단어에서만)인 것은 이번 범위에서 고치지 않음.

---

## 8. 기계적 전수 확인 결과

스크립트: `_reviewA_or-preop-meds_dump.py`(단어·문장·뉘앙스·조합 덤프) · `_reviewA_or-preop-meds_checks.py`(위치·chunks·cue·길이·decoy·context) · `_reviewA_or-preop-meds_proposals.py`(대안 길이·chunks·word_appears·slider 길이) · `_reviewA_or-preop-meds_postable.py`(품사 표). 모두 같은 폴더.

- **pair** — 이 주제에 pair 문항이 없음(slider 21 · context 21 · swap 21). STEP 1 최솟값은 slider가 채움. 확인할 결합 0.
- **swap(21개)** — `before[0] + 보기 + before[2]`를 보기마다 출력: 21개 모두 앞뒤가 빈 문자열이라 문법은 보기 그대로, `before[1]`은 21/21 오답 보기 안에 있음. 정답 하나씩. ko는 §4-3.
- **context(21개)** — `word_appears` 21/21. 어색한 장면 칸 0:7 · 1:7 · 2:7. 어색한 장면과 같은 듣는 사람의 OK 장면이 있는 것 21/21, 그 가운데 같은 뜻·말투 문제 3(1·15·17), 다른 내용 18(C1~C18). **(보고만)** 어색한 장면 `who`에만 `(겁주듯)`·`(차트 투로)` 같은 꼬리표가 붙어 21/21 답이 드러남 — 형제 검토의 고친 장면도 같은 꼬리표를 썼으므로 이번에는 세지 않음. 앱이 `who`를 답하기 전에 보여 준다면 꼬리표를 빼는 쪽을 오너가 정할 일.
- **slider(21개) 축** — 단조 14(약→강 0·2·3·5·6·8·11·12·14·20, 강→약 4·7·13·16), 깨짐 6(1·10·15·17·18·19 → N1~N6), 흐림 1(9 → N7). 정답 칸 0:7 · 1:7 · 2:7 → **N2·N3·N4 반영 뒤 0:6 · 1:8 · 2:7**(N1·N6은 정답 칸 0을 지키도록 보기를 바꿈). 정답 길이: 혼자 가장 짧음 6(0·2·3·4·5·12), 동률 가장 짧음 3(1·8·13), 혼자 가장 김 0, 가운데 12 — 길이로 맞힐 수 없음. 반영 뒤에도 혼자 가장 긴 정답 0.
- **chunks(106문장)** — 비KP 끊김 6(S6), 새 문장 5(S1~S5) 모두 V5·V8·V9 통과. KP 끊김 19는 §9 끝.
- **decoyChips × chips** — 정답 조각·decoy의 1~5조각 순열을 정답 철자와 대조: **`ana`+`es`+`the`+`sia` = `anaesthesia`**(W6). 다른 단어로 맞는 철자가 나는 것은 오답과 같은 말이 되는 의도된 함정뿐(`con`+`form` = conform, `sit`+`ting` = sitting). 금칙어(V21 목록) 단일·2~3조각 조합 걸림 0. 눈으로 본 것: `rye`(술)·`dump`(속어)·`axe`(무기) → W19. 일상어라 둠: `mad`·`bone`·`bush`·`mug`·`kin`·`toy`·`cult`.
- **distractorsEn 품사** — §7-2 표(57 + 약 1). 정답 둘 5(§7-1).
- **길이(1.25배·3자)** — distractorsEn·distractorsKo 위반 0. 이 검토가 낸 대안 오답·새 ko 모두 `length_tell` 통과.
- **cue** — 정답 영어·파생형·라틴 문자 노출 0. ko 낱말 되풀이 3(order `지시`·timing `시점`·sugar `당`) 중 sugar는 '혈당' 안의 글자라 오탐, 나머지 2는 W18.
- **같은 ko 은행 단어** 0. 은행 단어를 오답으로 쓴 것 4(surgery↔surgeon 서로, last→`list`, D50→`DKA`) — ko가 달라 허용, list는 품사만 §7.
- **뉘앙스 why·notes의 수치** — 숫자가 나오는 곳은 cue·장면의 base 값(400·38·4.8·bed 4)뿐. 중단 기간·감량 비율·혈당/INR 기준을 새로 쓴 곳 0.
- **대화 상대(persona, 정본 or.yaml 21개 전부)** — 환자 15(0~13·20), 마취과 4(14·15·16·18), 순회간호사 1(17), 집도의 1(19). 상대를 3인칭으로 부르는 곳: **14.4**(S2)·**19.2 KP**(K1)·slider 14 정답(N8 — cue 화자를 바꿔 해소)·order 14 줄 3·order 19 줄 4(§10). 16.3 `the team`·18.2 `cardiology`·15.1 `Can we`는 상대가 포함되거나 다른 과라 맞음. **(seed 보고)** 14·19의 tagline(`Heads up — bed 4 took…`·`…I'm calling it up now`)은 간호사 동료의 말처럼 읽혀 persona(마취과·집도의)와 어긋남 — §9 끝.
- **고친 뒤 확인(모의 반영 스크립트)** — S1~S5, K1·K2·K4, W14·W15의 문장 `words`와 뉘앙스 `words`(slider 14 −w-anesthesia, slider 19 −w-surgeon, swap 15 −w-agent, swap 17·13)를 얹어 돌림: V2(태그 낱말이 문장에 있음) 실패 0, V15 실패 0, 상황마다 서로 다른 단어 8개 이상(최소 10 — 상황 2·4·5·17), 고아 단어 2(w-agent — W15에서 삭제, w-try — K4를 바꾸면 삭제). 상황 단어 수: 8 → 14 · 14 → 17 · 15 → 18 · 18 → 17 · 19 → 15 · 20 → 18.

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

KP en을 바꾸기로 하면 **정본 `server/content/nurse/topics/or.yaml`의 `keyPhrases`**(검사기 V4가 여기서 읽음)와 `in-or-preop-meds.json`의 같은 문자열을 함께 바꿔야 한다. 바꾸면 그 문장의 chunks·ko·v46 필드(B), 그 문장을 example로 쓰는 단어의 example·exKo, 뉘앙스 보기·example, order 줄이 따라 바뀐다(항목마다 적음). 대안 chunks는 모두 V5·V8·V9 함수로 확인했고, 대안 words로 모의 반영해 V2·V3·V15를 확인했다(§8). example이 바뀌는 단어(K2 w-high·K3 w-bed·K4 w-manage)는 changes에 `{kind: word, fields: [example]}`도 적는다. 판정 기준은 앞선 묶음에서 오너가 받아들인 것과 같다.

- **K1 · 19.2** · 현재 `I'm reporting this to anesthesia and the surgeon now.` · 문제: 정본 persona가 집도의(Dr. Kevin Ortiz) — 상대 앞에서 `the surgeon`을 3인칭으로(오너 기준 "대화 상대를 그 사람 앞에서 3인칭으로 부르지 않는다") · 대안 en `I'm reporting this to anesthesia now as well.`(집도의에게 말하고 마취과에도 알린다는 뜻) · chunks `["I'm reporting this", "to anesthesia", "now", "as well", "."]` · words `[w-report, w-anesthesia]`(`as well`의 well은 w-well(잘)과 뜻이 달라 태그하지 않음) · ko `마취팀에도 지금 이걸 보고할게요.` · **권고: 바꾸기(중간).** 다만 tagline이 간호사 동료의 말처럼 읽혀 persona 쪽이 틀렸을 수 있음 — persona를 순회·대기실 간호사로 고치기로 하면 이 KP는 유지 · 연쇄: slider 19 `words`에서 w-surgeon 뺌(N6), order 19 줄 4 같은 말로, B v46(tag·decoy `to the desk` 확인). 상황 19에서 w-surgeon이 빠짐(은행에는 11.4·14.4로 남음).
- **K2 · 19.1** · 현재 `That's too high to proceed safely today.` · 문제: 간호사가 집도의에게 진행 불가를 판정(저작자 A·B 지적). 같은 주제 swap 19·slider 14·19가 '진행 여부는 의사가 정한다'를 가르치는 것과 어긋남 · 대안 en `I'm worried that's too high to proceed safely today.` · chunks `["I'm worried", "that's too high", "to proceed safely", "today", "."]` · words `[w-worried, w-high, w-proceed, w-safely]` · ko `오늘 안전하게 진행하기에는 너무 높은 것 같아 걱정돼요.` · **권고: 바꾸기(약하게)** — 판정을 우려 전달(CUS의 Concerned)로 바꾸고 결정은 집도의에게 남김 · 연쇄: w-high example·exKo, order 19 줄 2, B v46(tag `판단 전달` → `우려 전달`, blank `safely` 그대로 가능).
- **K3 · 14.0** · 현재 `The patient in bed 4 didn't hold his blood thinner as ordered.` · 문제: 침상 번호만으로 환자를 가리킨 보고 — 동료에게 위치를 알리는 말로 흔하고 이 문장 자체가 신원 확인 절차는 아니지만, 이 보고로 특정 환자의 수술이 보류·지연되므로 SBAR 첫 줄에 이름을 함께 대는 것이 관행이고 브리프의 '침상 번호는 식별자 아님'과 이 주제가 지적한 꼴 · 대안 en `Mr. Hayes in bed 4 didn't hold his blood thinner as ordered.`(이름은 예시 — seed에 환자 이름이 없어 오너가 정함) · chunks `["Mr. Hayes", "in bed 4", "didn't hold", "his blood thinner", "as ordered", "."]` · words 그대로 `[w-bed, w-hold, w-bloodthinner, w-order]` · ko `4번 침상 헤이스 씨가 지시대로 항응고제를 중단하지 않으셨어요.` · **권고: 바꾸기(약하게).** 유지하면 B의 why(“The patient in bed 4…로 누구 이야기인지 먼저 밝히고”)를 `침상 번호로 위치를 먼저 알리되, 환자 확인은 이름과 생년월일로 따로 해요.`로 고침(§10) · 연쇄: w-bed example·exKo, context 14 장면[0], order 14 줄 1, slider 14 cue(N8), tagline `Heads up — bed 4 took…`(seed).
- **K4 · 20.2** · 현재 `We'll manage this — try not to worry.` · 문제: 같은 주제 swap 11 오답 `Don't worry, everything will be fine.`·context 11 어색한 장면·slider 20 오답·swap 20 오답이 "Don't worry…"를 틀린 말로 가르치는데 KP가 '걱정하지 말라'로 끝남(저작자 A 지적). `We'll manage this`는 결과 보장이 아니라 팀이 맡는다는 말이라 둠 · 대안 en `We'll manage this — I know it's worrying.` · chunks `["We'll manage this", "— I know", "it's worrying", "."]` · words `[w-manage, w-worry]` · ko `저희가 처리할게요 — 걱정되시는 거 알아요.` · **권고: 바꾸기(약하게)** · 연쇄: w-try가 이 문장뿐이라 은행에서 삭제(상황 20 단어 19 → 18), w-manage example·exKo, order 20 줄 4 `With the team told, we'll manage this — I know it's worrying.`, B v46(distractorsKo `…서두르지 마세요` 다시).
- **K5 · 2.2** `You did the right thing by skipping them.` · **권고: 유지(약)** — 목표 2 "올바른 중단이면 안심시키고 기록한다"의 말이고 slider 2 why가 확인 뒤에 말하라고 가르침. ko 그대로.
- **K6 · 5.2** `Your number looks good — let me tell you what it is.` · **권고: 유지** — 이 장면 결과는 정상 범위(5.4)라 사실인 말. ko만 KO2.
- **K7 · 15.1** `Can we get vitamin K and reversal agent to the room now?` · 문제: `and reversal agent`에 관사가 없음 · 대안 `Can we get vitamin K and a reversal agent to the room now?`(chunks `["Can we get", "vitamin K", "and a reversal agent", "to the room", "now", "?"]`) · **권고: 유지(약)** — 응급 구어 줄임으로 통하고 범위(가져오자고 묻는 꼴)는 맞음. W15 헤드워드 `reversal agent`는 어느 쪽이든 잡힘(확인).
- **유지 권고(검토함):** 12.2 en(ko만 KO1 — `we'll treat`은 팀·프로토콜 처치) · 15.2 `I'll draw a stat coag panel and stay on it.`(마취과 앞에서 하는 검사 제안, 오더·프로토콜 안) · 16.2·17.1·18.2(묻는 꼴) · 8.1 `We may hold it…`(가능성) · 9.2(팀이 정함) · 7.2·11.2(연결) · 10.2(`may need`) · 13.2(`Some of these`) · 14.2(보고 목적) · 3.2(지시와 비교) · 수치 문장 14.1·16.0·17.0·18.0·19.0(장면 설정).
- **KP chunks 구 경계(보고만 — 대안은 V8 조각 수를 지킴, 모두 함수로 확인)**
  - 2.0 `any of your / diabetes pills` → `["Did you take", "any", "of your diabetes pills", "this morning", "?"]`
  - 3.1 `, or a smaller / one` → `["Did you", "take your usual dose", ", or", "a smaller one", "?"]`
  - 4.0 `or any other / blood-thinning pill` → `["Do you take", "aspirin", "or", "any other blood-thinning pill", "?"]`
  - 4.1 `a daily / baby aspirin` → `["Is", "that", "a daily baby aspirin", "for your heart", "?"]`
  - 5.0 `before we / go in` → `["I'm going to check", "your blood sugar", "before", "we go in", "."]`
  - 5.1 `a quick little / poke` → `["You'll", "feel", "a quick little poke", "on your finger", "."]`
  - 6.0 `your last / warfarin dose` → `["When did you", "take", "your last warfarin dose", "?"]`
  - 6.2 `your last / injection` → `["When", "was", "your last injection", "?"]`
  - 8.2 `before we / proceed` → `["I'll flag this", "with the team", "before", "we proceed", "."]`
  - 9.1 `What's your current / basal rate` → `["What's", "your current basal rate", "set to", "?"]`
  - 10.1 `What's your usual / daily / dose` → `["What's", "your usual", "daily dose", "?"]`(5낱말에 3조각이라 명사구 하나는 끊길 수밖에 없음 — 지금보다 덜 끊김)
  - 14.1 `about six hours / ago` → `["He took", "a full dose", "about", "six hours ago", "."]`
  - 15.2 `and stay / on it` → `["I'll draw", "a stat coag panel", "and", "stay on it", "."]`
  - 17.0 `and she's not / responding / well` → `["Her blood sugar", "is 38", "and", "she's not responding well", "."]`
  - 17.2 `another set / of hands` → `["I need", "another set of hands", "right now", "."]`
  - 18.1 `of stent / thrombosis` → `["Stopping both antiplatelets", "raises", "the risk", "of stent thrombosis", "."]`
  - 20.0 `and your last / blood sugar` → `["Let's look at", "your pump", "and your last blood sugar", "together", "."]`
  - 20.2 `— try not / to worry` → `["We'll manage this", "— try", "not to worry", "."]`(K4를 바꾸면 해소)
  - (약) 3.2 `your doctor asked / you to do` → `["Let's compare that", "with what", "your doctor", "asked you to do", "."]`
- **seed 틀 보고(오너):** 14(persona 마취과)·19(persona 집도의)의 tagline이 간호사 동료가 알려 주는 말처럼 읽히고(`Heads up — bed 4 took his full dose…`·`…I'm calling it up now`), 학습자 문장은 그 내용을 다시 보고함. persona를 동료 간호사로 고치면 K1·S2의 3인칭 문제가 사라지고, persona를 그대로 두면 K1·S2를 고친다. 이 검토는 지시대로 정본 persona 기준으로 판정했다.

---

## 10. B에게 넘길 것(참고)
- **문장이 바뀌어 v46 필드를 새로 쓸 곳:** 8.3(S1)·14.4(S2)·18.3(S3)·10.4(S4)·17.4(S5). KP를 바꾸면 19.2(K1)·19.1(K2)·14.0(K3)·20.2(K4).
- **문장 ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳:** 12.2(KO1)·5.2(KO2)·4.0(KO3)·15.4(KO4).
- **chunks만 바뀐 곳(decoy가 새 청크와 같지 않은지·같은 자리에 맞는지):** 0.4·5.3·11.4·19.3·20.3·13.3(S6).
- **order:** 8 줄 3(S1과 같은 말로) · 10 줄 4(S4 — 그대로 옮기면 15단어를 넘음) · **14 줄 3 `I'll report this to the surgeon and anesthesia right now.`**(상대가 마취과 — S2와 같이) · 14 줄 1(K3) · 19 줄 2(K2) · **19 줄 4 `I'm reporting this to anesthesia and the surgeon now.`**(상대가 집도의 — order 줄은 KP가 아니므로 K1 결정과 상관없이 `I'm reporting this to anesthesia now as well.`로 바꿀 수 있음) · 20 줄 4(K4) · 4 줄 1 ko(KO3) · 15 줄 4 ko(KO4). (참고) 14 줄 4 `After I report this, let's confirm exactly when he took that dose.`는 시각 확인을 보고 뒤로 미루는 꼴(TASK 10번 시간 묶음) — 판단은 B.
- **why(문장):** 14.0 `The patient in bed 4…로 누구 이야기인지 먼저 밝히고` — 침상 번호를 환자 확인으로 정당화함(K3를 유지해도 고칠 것: `침상 번호로 위치를 먼저 알리되, 환자 확인은 이름과 생년월일로 따로 해요.`). 5.2 `looks good은 확정이 아닌 보이는 인상으로 말하는 완곡한 표현` — 근거가 약함(결과가 괜찮다는 간호사의 전달). 19.1 `too high to …로 기준을 넘었다는 판단을 전해요` — 간호사 판정을 정당화(K2와 같이).
- 저작자 B 메모의 '오답 둘 다 사실문 84/106'은 B 검토 몫.

---

## 11. 종합

수술 전 투약 확인의 바탕(복용 여부·마지막 시각을 정확히 묻기, 약 중단·용량·브릿징·진행 여부는 처방자·마취과·집도의가 정하고 간호사는 확인·기록·보고, 스트레스 용량은 '필요할 수 있다', D50은 정맥·지시대로, 보조제도 묻기)은 뉘앙스와 문장에서 맞게 가르치고, 정답 칸·장면 위치 분포(7·7·7)도 고르며, 뉘앙스에 근거 없는 수치를 새로 쓰지 않았다. 다만 **겁주기·무시를 '말투' 문제로 가르치는 context 18개, 축이 깨진 slider 6개(17은 '의식 저하 환자에게 입으로 주스' 오답도 함께 뺌), 정답이 둘인 단어 오답 5개(adapt·harsh·get in·go over·acetone)와 `anaesthesia` 조각 경로, 품사가 다른 오답 57단어, D50 ko의 영어 답, 메트포르민이 신장을 해친다고 읽히는 8.3, 대화 상대를 3인칭으로 부르는 14.4, 맥락이 맞지 않는 18.3, 'Stay with me'를 '제 곁에 계세요'로 옮긴 KP ko**를 고쳐야 한다. ★와 [사실]·[3인칭] 항목을 고친 뒤 다시 검사를 통과하면 내보내도 된다. KP 4건(K1~K4)은 오너 결정.

**개수:** 고칠 것 **59건** = 단어 20(W1~W20 — W11은 57단어 표 하나) · 뉘앙스 10(N1~N10) · context 19(C1~C19) · 문장 6(S1~S6 — S6은 6문장) · 문장 ko 4(KO1~KO4). 그중 **★ 17건**(W1~W7 · N1~N6 · S1~S3 · KO1). **사실·3인칭·단정 10건(안전 0):** [사실] W7·W12·C19·S1·S3·S5·KO1 7 · [3인칭] S2·N8 2 · [단정] S4 1. (slider 17의 '입으로 주스' 오답은 why가 틀렸다고 풀어 주는 slider 오답이라 이 주제의 다른 slider·swap 오답과 같이 안전 결함으로 세지 않고 N4에서 축과 함께 고침) (약) 표시 14건(W16~W20 · N7~N10 · C19 · S4·S5 · KO3·KO4). 이와 별도로 **KP 사용자 결정 7건**(바꾸기 4: K1 중간 · K2·K3·K4 약하게 · 유지 3: K5·K6·K7), KP chunks 보고 19건, seed 틀 보고 1건(14·19 persona), context 일반어 word·`who` 꼬리표 보고 각 1건(권고 유지).
