# or-preop-special-age — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-preop-special-age.yaml`(A·B 합본, 검사 통과). 단어 194(base 202: 8개 삭제), 상황 21(문장 106), 뉘앙스 63(slider 21 · context 21 · swap 21 · pair 0 · reel 0). 변경 목록 32건.
대상 파일은 수정하지 않았다. 판정에 쓴 스크립트·표: `_reviewA_or-preop-special-age_{dump,checks,decoy,recomb,nuance,ex,chunkcheck,mock,slidermock}.py`, 출력 `_reviewA_or-preop-special-age_{words,sents,nuance,subst}.txt`.

표시: **[안전]** = 학습자가 그대로 따라 하면 환자에게 해가 될 수 있는 것. **[범위]** = 간호사 몫 밖(기도 처치·약 투여 결정·유도 시기는 마취과, 위험·예후 설명과 동의 취득은 집도의, 대리인 자격은 서류·병원 절차). **[약속]** = 지킬 수 없는 약속·시간 약속·결과 보장. **[사실]** = 미국 병원 관행·용어와 다름.
**★** = 꼭 바꿀 것. 문장 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓰고**, 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`, order 줄도 맞춘다(항목마다 적음). 문장 `ko`만 고치면 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓴다.

**판정 기준(지난 오너 결정과 같음):** 간호사가 마취과·의사의 몫(기도 처치, 약 투여 결정, 위험·예후 설명, 동의 취득)을 하는 말은 연결·요청·오더에 따르는 꼴로. 약이 준비됐다고 알리는 말은 상대가 요청한 위기 장면이면 유지(or-emergency-open). 지킬 수 없는 약속·시간 약속·결과 보장·단정적 위로는 바꾼다. 절대 규칙처럼 읽히지만 사실이 아닌 말은 조건을 넣는다. 대화 상대를 그 앞에서 3인칭으로 부르지 않는다(정본 persona로 판정). 표현만 어색하거나 안전·사실 문제가 없으면 유지.
**판정에 쓴 미국 실무:** 소아 마취 유도 때 보호자 동반(PPIA)은 병원 방침과 마취과 판단에 따르고, 허용되면 아이가 잠들 때까지 함께 있다가 나간다. 정맥로가 없는 소아는 보통 마스크로 흡입 유도하고, 정맥로는 잠든 뒤 잡는다. 국소 마취 크림은 효과가 나기까지 30~60분 걸린다(제품마다 다름 — 몇 분이 아님). 소아 후두경련은 마취과가 100% 산소 양압(CPAP)·턱 밀어올리기·마취 심도 증가로 다루고, 풀리지 않으면 석시닐콜린을 쓴다 — FDA 라벨은 진단되지 않은 근육병 소아의 고칼륨 심정지를 박스 경고로 두고, 소아 사용을 '응급 삽관이나 후두경련처럼 즉시 기도를 확보해야 할 때'로 한정한다(DailyMed 라벨 확인). 세게 짜는 백 환기는 위 팽창을 부른다. 볼루스의 양·시작은 오더와 마취과 지시. 수술 중 사전연명의향(DNR)은 자동 보류가 아니라 환자·마취과·외과가 다시 논의한다(required reconsideration). 대리인 자격은 서류로 확인하고, 환자가 결정할 수 없는지는 의사가 판단한다. 노인에게 honey·sweetie처럼 아이 대하듯 부르는 말투는 피한다. 피부가 약한 노인의 테이프는 피부를 받치고 낮게 눕혀 천천히 뗀다.

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 3 | 소리·철자가 닮은 말로 고름. **정답으로도 맞는 오답 1**(gently ↔ `gingerly` — "move your arm gingerly"가 그대로 맞고 cue "조심스레 다루는"에도 맞음). **두 오답 모두 품사가 다른 것 19개**(tell·close·write·back·pull·fine·eat·allow·calm·soft·cancel·warm·fresh·high·shut·magic·routine·skin·own), 하나만 다른 것 45개(빠지는 단어 제외). 불쾌한 말 `grave`(아이 칭찬 단어 brave의 오답)·`shaft`·`chick` |
| 2 distractorsKo·다른 뜻 | 4 | 길이 위반 0(스크립트). 정답 둘 0. 두 오답이 같은 뜻이라 정답이 드러나는 것 5개(unstable·wrap·consent·double·immediately), page `문자 보내다`는 문자 호출과 겹침 |
| 3 cue | 4 | 정답 노출 0. **사실이 틀린 cue 1**(w-will "치료를 어디까지 받을지 미리 적어 둔 문서" — will은 유언장, 그 문서는 living will), cue가 한 문장에만 맞는 것 2(pressure 압박, anesthesia "전문 분야"), ko를 되풀이만 하는 것 3(game·fast·drink) |
| 4 chips·decoyChips | 3 | **decoy `ana`로 맞는 철자 `anaesthesia`가 조립됨**(an+es+the+sia 자리에 ana — 묶음 8 or-preop-anxiety와 같은 결함). 불쾌하거나 민감한 조각 `grave`·`shaft`·`zion`(2곳)·`ice`+`lit`·`cur`·`stud` |
| 5 뉘앙스 사실 | 4 | why 대부분 맞음(유도 동반은 마취팀 계획, 항응고제 중단은 의사 결정, DNR은 팀이 재논의, 갑작스러운 혼란은 바로 보고, 미숙아 보육기를 자주 열지 않기). 문제: **slider 13 why "바늘이 없다고 약속하지 않는다"가 KP 13.0 "no big needle"과 정면 충돌**, slider 16 why(처치는 마취과)가 KP 16.0과 충돌(why가 맞음 — K1), slider 18 example이 정답과 반대 행동(오더 없이 볼루스 준비), context 17 어색 장면이 간호사의 예후 단정 |
| 6 뉘앙스 설계 | 2 | **slider 21개 중 14개가 한 축 위의 약함→강함이 아님**(순서 깨짐 7 · 축 없음 7). **context 21개 중 14개의 어색한 장면이 '같은 뜻·이 듣는 사람에게 안 맞는 말투'가 아니라 무례·협박·과장·예후 단정**(묶음 8 기준). **persona 어긋남 3상황**(5 여자아이인데 뉘앙스가 he/his, 10 여성 환자인데 cue가 "he", 13 7세인데 "Five-year-old"). 위치 분포는 좋음(slider·swap·context 모두 0:7·1:7·2:7) |
| 7 결정 11 | 3 | 변경 32건(삭제 8·ko 7·문장 태그 17)은 모두 타당. 놓친 것: **will/living 분할(★)**, glass(안경 ≠ glass)·vital(활력징후 ≠ vital) 헤드워드, pressure ko `압박`(3문장 중 1문장만 맞음), back ko `도로`(도로=길로도 읽힘), bleed 동사 헤드워드에 명사 ko, w-quick example이 태그를 뺀 9.2 그대로. 문장 쪽 사실·범위 오류 3(9.3 크림 '몇 분', 3.4 '모든 아이', 16.4 처치 지시) |

---

## 2. 사실 오류·심각한 문제

1. **[안전·범위] ★ 16.4 `Push the succinylcholine now and bag him hard.`**(비KP) — 대화 상대(정본 persona David Cho)가 **마취과 의사**인데 간호사가 근이완제를 '지금 넣으라'고 지시하고 '세게 백 환기하라'고 한다. 사실상 마취과 대사(tagline "deepen him and get me succinylcholine now")를 간호사 문장으로 옮긴 꼴이고, 세게 짜는 환기는 위 팽창을 부른다(후두경련은 부드러운 양압 + 심도 증가). 저작자 A·B 모두 지적 → S2.
2. **[사실] ★ 9.3 `The cream needs a few minutes to start working.`**(비KP, order 9 줄 2에도) — 국소 마취 크림은 30~60분 걸린다. '몇 분'으로 배우면 크림이 듣기 전에 정맥로를 잡게 되어 아이가 아프다(저작자 지적 동의) → S1.
3. **[설계] ★ decoyChips `ana`(w-anesthesia)** — `ana`+`es`+`the`+`sia` = `anaesthesia`(영국 철자, 맞는 말). 조각 맞추기에서 정답이 둘 → W3.
4. **[사실] ★ w-will `will` = `유언장`, cue "치료를 어디까지 받을지 미리 적어 둔 문서"** — will(유언장)과 living will(사전의료지시서)은 다른 문서. `living will`을 w-living(`생전의`)·w-will(`유언장`) 두 장으로 쪼개 cue가 틀린 뜻을 가르친다 → W1.
5. **[설계] ★ w-gently 오답 `gingerly`** — "I'm going to move your arm gingerly…"가 그대로 맞고 cue "조심스레 다루는 태도"에도 맞음(정답 둘) → W2.
6. **[설계·일관성] slider** — 14개가 축이 없거나 순서가 깨졌다(N1~N14). 그중 **slider 13은 정답 쪽 why가 KP 13.0과 정면 충돌**(N11), **slider 18 example `I'll draw up a weight-based fluid bolus now.`는 정답(보고하고 수액을 묻기)과 반대 행동**(N13), slider 4 오답 `you're doing fine`은 문장 4.4·order 4가 좋은 말로 가르치는 표현(N4).
7. **[설계] context 14개** — 어색한 장면이 말투(듣는 사람)가 아니라 다그침·협박·과장·예후 단정(0·1·2·4·5·7·8·10·11·13·15·17·19·20) → C1~C14. 특히 **context 15 어색 장면이 `every minute counts`를 '재촉하는 말'로 가르치는데 문장 15.4는 같은 말을 좋은 문장으로 가르친다** → S4와 함께.
8. **[persona] 상황 5·10·13** — 5는 여자아이(tagline·문장 모두 she/her)인데 slider cue·example, context 장면 1·3, swap 보기 둘이 he/his. 10은 77세 여성 환자 본인 장면인데 slider cue가 "he". 13은 7세(Tyler)인데 slider cue "Five-year-old" → N15·N16·N11.
9. **[범위] 18.4 `Once he's bolused, recheck his vitals right away.`**(비KP, order 18 줄 4에도) — 상대가 마취과 의사인데 간호사가 활력징후를 다시 재라고 지시함 → S5. 20.4 `Grab the extra blankets…`도 같은 꼴(약) → S8.
10. **[사실] 3.4 `Every child's dose is calculated from their weight, not their age.`** — 대부분 체중 기준이지만 '모든 아이·나이가 아니라'는 단정(저작자 지적 동의) → S3.
11. **[KP] 17.2 `I want anesthesia to weigh in on this plan.`** — 대화 상대가 마취과 의사(Karen Willis)인데 그 앞에서 '마취과'를 3인칭으로 부름 → K2. **16.0 `I'll apply positive pressure and jaw thrust now.`** — 마취과가 잡고 있는 기도 처치를 간호사가 맡겠다는 말 → K1(slider 16 why도 "처치는 마취과").

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

길이(1.25배·3자)는 아래 대안 전부를 스크립트로 확인했다. 새 헤드워드는 `word_appears`로 태그된 문장에서 잡히는지 확인했다.

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| W1 ★ [사실] | w-will `will`(ko 유언장) · w-living `living`(ko 생전의) | `living will` 한 낱말을 두 장으로 쪼갬. will 카드의 cue "치료를 어디까지 받을지 미리 적어 둔 문서"는 will(유언장)의 뜻이 아님 — 학습자가 will = 사전의료지시서로 배움. living 카드 `생전의`도 그 구에서만 맞는 뜻 | **w-will을 구 헤드워드로**: en `living will` · ipa `/ˌlɪvɪŋ ˈwɪl/` · ko `생전 유언장`(문장 14.0 ko와 같음) · cue `살아 있는 동안 연명 치료를 어디까지 받을지 미리 적어 둔 문서 — 수술 전에 꼭 확인한다` · chips `[[liv, ing], [will]]` · decoyChips `[lev, wall]` · distractorsEn `[living trust, last will]`(재산 신탁·사후 유언 — 같은 분야, 정답 아님) · distractorsKo `[사망 진단서, 입원 약정서]` · example·exKo 그대로(14.0). **w-living은 word-remove**(어느 문장도 안 씀). 14.0 words `[w-will]`. **slider 14 `words`에서 w-living 빼기**(V15). 상황 14 단어 9개(모의 반영). changes `{kind: word, id: w-will, fields: [en, ipa, ko]}` · `{kind: word-remove, id: w-living}` · `{kind: sentence, situation: 노인 사전연명의향 확인, index: 0, fields: [words]}` |
| W2 ★ | w-gently `distractorsEn` | `gingerly`(조심스럽게) — "move your arm gingerly"가 그대로 맞고 cue "조심스레 다루는 태도"에도 맞음 | `[jointly, generally]` |
| W3 ★ | w-anesthesia `decoyChips` `ana` | `ana`+`es`+`the`+`sia` = `anaesthesia`(영국 철자, 맞는 말) — 조각 맞추기에서 정답 둘. 묶음 8 or-preop-anxiety와 같은 결함 | `[amn, thy]`(amn+es+the+sia는 말이 아님). (약) cue "…관리하는 전문 분야"는 17.2·19.2의 '마취과'에만 맞고 5.2 during anesthesia·6.2 interact with anesthesia와 어긋남 → `수술 동안 약으로 의식과 통증을 없애 두는 것 — 그 일을 맡은 팀을 부를 때도 쓴다` |
| W4 [ko·헤드워드] | w-glass `glass`(ko 안경) | glass 단수는 '유리'. 안경은 늘 복수 `glasses`(cue도 "보통 복수로 쓴다"고 실토) — 활용형이 아니라 다른 낱말 | en `glasses` · ipa `/ˈɡlæsɪz/` · chips `[[glass, es]]` · decoyChips `[gloss]`(gloss+es = glosses, 정답 아님) · distractorsEn `[classes, grasses]` · cue `눈이 잘 보이도록 얼굴에 쓰는 도구 — 섬망을 막으려고 곁에 둔다` · ko·dKo·example 그대로. changes `fields: [en, ipa]` |
| W5 [ko·헤드워드] | w-vital `vital`(ko 활력징후) | vital 형용사는 '필수적인'. 활력징후는 복수 명사 `vitals`(18.4·19.1 모두 vitals) | en `vitals` · ipa `/ˈvaɪtəlz/` · chips `[[vi, tals]]` · decoyChips `[vee, tells]` · distractorsEn `[vials, vitamins]` · ko·cue 그대로. changes `fields: [en, ipa]` |
| W6 [ko] | w-pressure ko `압박`, cue "몸의 한 자리가 오래 눌려 조직이 상할 수 있는 힘" | 태그된 세 문장 중 2.1(pressure points)에만 맞음. 16.0 positive pressure(양압)·19.0 blood pressure(혈압)는 '압력' | ko `압력` · cue `어떤 면을 누르는 힘 — 오래 눌린 피부, 혈관 속, 기도로 넣는 공기를 말할 때 두루 쓴다` · dKo `[마찰, 습기]` 그대로. changes `fields: [ko]` |
| W7 | w-quick `example` | 저작자가 9.2를 w-quickly로 바꿔 태그했는데 w-quick example은 9.2(`as quickly…`) 그대로 — 헤드워드 quick(빠른)과 예문의 부사가 어긋남(스크립트: example 문장에 태그 없음) | example `She might feel a quick pinch, but it won't last long.`(9.4) · exKo `따끔할 수 있지만 오래가지는 않을 거예요.` changes `fields: [example]` |
| W8 (약) [헤드워드] | w-bleed `bleed`(ko 출혈) | 저작자가 ko만 `출혈`로 바꿔 동사 카드에 명사 뜻이 붙음(문장은 bleeding risk) | en `bleeding` · ipa `/ˈbliːdɪŋ/` · chips `[[bleed, ing]]` · decoyChips `[blend]`(blend+ing = blending) · distractorsEn `[breeding, blending]` · ko 그대로. changes `fields: [en, ipa]` |
| W9 (약) [ko] | w-back ko `도로` | '도로(길)'로도 읽혀 듣고 뜻 고르기에서 헷갈림 | ko `뒤로·다시`(1.4 walk you back out · 5.3 push … back 둘 다). dKo `[앞으로, 위로]` 그대로(길이 통과). changes `fields: [ko]` |
| W10 (약) [ko] | w-consent ko `동의`(명사) · dKo `[거부, 철회]` | 15.0은 동사 `you can consent`. 두 오답이 모두 '거절' 쪽이라 정답이 드러남 | ko `동의하다` · dKo `[거부하다, 위임하다]`. changes `fields: [ko]` |
| W11 (약) [ko] | w-temperature ko `체온` | 20.0 `the room and warmer temperature`는 실내·보온기 온도 | ko `온도·체온`(dKo 그대로, 길이 통과). changes `fields: [ko]` |
| W12 (약) [ko·사실] | w-gas ko `마취 가스` | 20.1 `warmed fluids and gases`는 데운(가습한) 호흡 가스. cue는 이미 "호흡 회로 속 기체" | ko `호흡 가스`(dKo 그대로). changes `fields: [ko]` |
| W13 (약) | cue가 ko를 되풀이만 함 | w-game `규칙을 정해 즐겁게 하는 놀이` · w-fast `속도가 남보다 앞서 빠르게 일어나는 모양` · w-drink `물이나 음료를 입으로 마시는 일` | game `무서운 준비 과정을 아이가 즐겁게 받아들이도록 꾸민 것 — 차례와 규칙이 있다` · fast `열이 빠져나가는 속도가 예상보다 크다고 할 때 — 비교급으로 자주 쓴다` · drink `물·주스처럼 목으로 넘기는 것 — 금식을 확인할 때 먹는 것과 짝지어 묻는다` |
| W14 (약) | 불쾌·민감한 오답·조각 | w-brave `grave`(무덤 — 아이 칭찬 단어의 오답이자 decoy) · w-shift `shaft`(성적 속어, 오답이자 decoy) · w-confusion·w-decision decoy `zion`(종교·정치) · w-isolette decoy `ice`·`lit`(마약·취함 속어로도) · w-accurate decoy `cur`(욕) · w-steady decoy `stud`(속어) · w-check 오답 `chick`(여성 비하 속어 — 묶음 7 W19과 같은 판단) | brave dEn `[brash, bare]`·decoy `[brake]` · shift dEn `[sift, shrink]`·decoy `[sift]` · confusion·decision decoy `zion` → `tion`(confu+tion·deci+tion 모두 말 아님) · isolette decoy `[icy, let]` · accurate decoy `[ak, cue]` · steady decoy `[steed]` · check dEn `[chess, cheek]`. 일상어라 둠: cow·sin·bush·crab·ax(2곳)·drank·brew·flesh·spit·harm·lie·gone·shot·mount·cuz |
| W15 (약) | 두 오답이 같은 뜻이라 정답이 드러나는 distractorsKo | unstable `[안정된, 일정한]` · wrap `[풀다, 벗기다]` · double `[빠지다, 사라지다]` · immediately `[천천히, 나중에]`(consent는 W10) | unstable `[안정된, 느린]` · wrap `[풀다, 데우다]` · double `[빠지다, 바뀌다]` · immediately `[천천히, 가끔]` |
| W16 (약) | 정답과 겹치거나 동떨어진 오답 | w-bedside 오답 `beside`(은행 단어 w-beside `곁에`와 뜻이 겹치고 품사도 다름) · w-page dKo `문자 보내다`(요즘 호출은 문자로도 함) · w-isolette 오답 `omelette`(장면과 동떨어진 말) | bedside `[bedrest, bedsore]` · page dKo `[방문하다, 기다리다]` · isolette `[isolation, bassinet]`(뚜껑 없는 신생아 침대 — 같은 분야, 정답 아님) |
| W17 (권장) [결정 11 구 헤드워드] | 구 안의 낱말을 따로 카드로 만들고 ko는 구의 뜻을 붙인 것 — 묶음 7에서 loud→out loud·speak→speak up으로 바꾼 것과 같은 이유 | **w-draw**(ko 뽑아두다, 16.1·18.0 모두 draw up) · **w-heart + w-rate**(ko 심장·박동수, 18.1·18.3 모두 heart rate) · **w-own**(ko 스스로, 8.1 on your own) · (K1 유지 시) **w-positive**(ko 양압의, 16.0 positive pressure) | draw → en `draw up` · ipa `/ˌdrɔː ˈʌp/` · chips `[[draw], [up]]` · decoy `[drag]` · dEn `[dry up, drag up]` (16.1의 `drawn up`도 잡힘 — 확인). rate → en `heart rate` · ko `심박수` · ipa `/ˈhɑːrt ˌreɪt/` · chips `[[heart], [rate]]` · decoy `[heard, rare]` · dEn `[heart sound, heart rhythm]` · dKo `[호흡수, 혈압]`, **w-heart는 word-remove**(18.1·18.3 words에서 빼고 **swap 18 `words`에서도 빼기** — V15). own → en `on your own` · ipa `/ˌɑn jʊr ˈoʊn/` · chips `[["on"], [your], [own]]`(on은 따옴표 — V11) · decoy `[owe]` · dEn `[on your way, on your mark]`. positive → en `positive pressure` · ko `양압` · chips `[[pos, i, tive], [pres, sure]]` · decoy `[pas]` · dEn `[negative pressure, passive pressure]`, 16.0 words에서 w-pressure 빼기(2.1·19.0에 남음). 각각 changes `fields: [en, ipa(, ko)]` |
| W18 (조건) | w-apply ko `적용하다`(저작자가 16.0 `apply positive pressure` 때문에 바꿈) | K1로 16.0을 바꾸면 w-apply는 14.2 `how this applies`(적용되다)에만 남음 | K1을 바꾸면 ko를 `적용되다`로 되돌리고 changes의 해당 why를 고침. K1 유지면 그대로 |
| W19 (권장) | distractorsEn 두 오답 모두 품사가 다른 19개 | §7-1 | §7-1 대안 |

S2·S4·S6을 반영하면 w-bag·w-hard·w-count·w-case가 어느 문장에도 안 쓰여 word-remove(§5-1에 적음). 모두 각 상황의 뉘앙스 `words`가 쓰지 않는 단어다(모의 반영 확인).

---

## 4. 고칠 것 — 뉘앙스

### 4-1. slider·swap

**slider 판정(21개, 스크립트로 세 보기·정답 칸·길이를 뽑아 한 줄씩):** 한 축 위에서 약함→강함이 성립 7(3 측정의 엄밀함 · 10 보고의 긴급함 · 11 진행 확신 · 14 요청을 얼마나 받아 주나 · 16 대응의 긴급함 · 17 침묵→말하기→혼자 결정 · 19 대응의 긴급함), **순서 깨짐 7**(0·1·4·6·9·12·18 — 지나침/모자람 사이의 정답이 끝 칸에 있음), **축 없음 7**(2·5·7·8·13·15·20 — 오답 둘이 서로 다른 차원). 아래 대안은 축을 하나로 세우면서 정답 칸·정답 길이 순위가 몰리지 않게 맞췄다: 반영 뒤 정답 칸 0:4 · 1:10 · 2:7, 정답이 가장 긺 7 · 가장 짧음 7 · 가운데 7(모의 반영, `_slidermock.py`). 지금은 칸 0:7·1:7·2:7, 가장 긺 4 · 가장 짧음 1 · 가운데·동률 16.

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| N1 ★ | 상황 0 slider | `[0]* slowly, facing` · `[1] very loudly` · `[2] exactly as before` — 모자람(그대로)이 끝 칸, 정답이 첫 칸 | scale `["Repeat it exactly as before", "Repeat it slowly, facing them", "Repeat it again, very loudly"]`(27·29·28자, 축: 말하는 방식을 얼마나 바꾸나), answerAt `1`. why `귀가 어두운 분께는 마주 보고 천천히 또박또박 다시 말하는 것이 잘 들려요. 같은 속도로 그대로 되풀이하면 또 놓치고, 소리만 크게 지르면 말소리가 뭉개지고 야단맞는 느낌을 줘요.` |
| N2 ★ | 상황 1 slider | `[0] 수술 내내, 약속` · `[1] 절대 안 됨` · `[2]* 마취팀과 확인` — 양 끝 사이의 정답이 끝 칸 | scale `["No, parents are never allowed anywhere in the OR area", "Let me confirm the plan with the anesthesia team", "Yes, you'll be there the whole surgery, I promise you"]`(53·48·53자, 축: 동반을 얼마나 허락하나), answerAt `1`. why `보호자가 어디까지 함께할 수 있는지는 병원 방침과 마취팀의 계획에 따라요. 일률적으로 거절하지도, 수술 내내 곁에 있게 해 주겠다고 약속하지도 않고 마취팀과 확인해 알려 줘요. 계획상 허용되면 '잠들 때까지'라고 안내할 수 있지만, 수술 내내 함께 있는 것은 아니에요.`(마지막 문장은 KP 1.0을 유지할 때 slider가 KP를 틀린 말로 읽히지 않게 — K4) |
| N3 ★ | 상황 2 slider | `[0] 빨리 뜯기` · `[1]* 천천히 떼기` · `[2] 더 세게 붙이기` — [2]는 떼는 속도·힘 축이 아닌 다른 행동 | scale `["Rip the tape off fast, all in one go", "Pull the tape straight up at a normal pace", "Peel it low and slow while supporting the skin"]`(36·42·46자, 축: 얼마나 조심해서 떼나), answerAt `2`. why `나이 든 약한 피부는 테이프를 빨리 떼거나 위로 잡아당기면 표피가 찢어지기 쉬워요. 한 손으로 피부를 받치고, 테이프를 피부에 낮게 눕혀 천천히 떼어 내요.` example·exKo 그대로 |
| N4 ★ | 상황 4 slider | `[0] 틀렸다, 다시` · `[1] you're doing fine, it's nothing` · `[2]* 기록해 둘게요` — 정답(가운데 말)이 끝 칸. 게다가 [1]의 `you're doing fine`은 문장 4.4·order 4 줄 4가 좋은 격려로 가르치는 말이라 오답에 두면 헷갈림 | scale `["No, that's wrong. Try again — think harder.", "That's okay. I'll note it for the team.", "Don't worry about it at all — it doesn't matter."]`(43·39·48자, 축: 틀린 답에 무게를 얼마나 두나), answerAt `1`. why `날짜를 틀려도 다그치지 않고, '아무 상관 없다'고 덮지도 않아요. 있는 그대로 적어 두어 팀이 나중에 비교하게 해요. 인지 상태를 해석하는 것은 의사의 몫이에요.` |
| N5 ★ | 상황 5 slider | `[0] 한 모금은 상관없다` · `[1]* 정확히 전하기` · `[2] 말하지 말자(숨김)` — 오답 둘이 서로 다른 차원(무시·은폐). cue가 `He had…` — 상황 5의 아이는 여자아이(N15) | cue `Parent: "She had a little apple juice an hour ago. Is that okay?"` · scale `["It's just a sip, so leave it out", "Mention she had some juice earlier", "Tell anesthesia exactly what she had and when"]`(32·34·45자, 축: 마취팀에 얼마나 정확히 넘기나), answerAt `2`. why `마지막으로 무엇을 언제 마셨는지는 마취팀이 금식이 충분한지 판단하는 핵심 정보예요. 한 모금이라고 빼거나 '조금 마셨다'고만 흐리게 전하지 않고, 무엇을 몇 시에 마셨는지 정확히 전해요. 괜찮은지는 마취팀이 판단해요.` example `I'll tell the anesthesia team exactly what she had.`(exKo 그대로) |
| N6 ★ | 상황 6 slider | `[0]* 표시하고 이름·마지막 복용 전달` · `[1] 괜찮다` · `[2] 약을 다 끊으라` — 정답(가운데 말)이 끝 칸. cue는 환자가 이름과 복용 시각을 잊었다는 장면이라 정답이 "알려 주라"만으로는 어색 | scale `["Flag it, and find its name and last dose", "Just write 'blood thinner' and move on to the next one", "Say it's probably fine for surgery, so no need to report"]`(40·54·56자, 축: 팀에 넘기는 정보가 얼마나 온전한가), answerAt `0`. why `항응고제는 이름과 마지막 복용 시각이 있어야 팀이 수술을 어떻게 할지 판단할 수 있어요. 환자가 기억하지 못하면 가져온 목록이나 가족, 약국 기록으로 찾아요. '혈액 희석제'라고만 적고 넘어가면 판단에 필요한 정보가 빠지고, 괜찮을 거라고 넘기면 출혈 위험을 놓쳐요. 계속할지 멈출지는 의사들이 정해요.`(스스로 끊으라는 오답의 가르침은 swap 6에 그대로 있음) |
| N7 ★ | 상황 7 slider | `[0] 하나도 안 아프다 약속` · `[1] 그만 울어` · `[2]* 따끔할 수 있다` — 장담과 감정 막기는 한 축이 아님 | scale `["Say nothing about it, and just keep him distracted", "Say it may pinch, and you're helping him", "Promise him it won't hurt even a little bit at all"]`(50·40·50자, 축: 아픔에 대해 얼마나 말하나), answerAt `1`. why `아무 말 없이 주의만 돌리면 갑자기 따끔할 때 더 놀라고, '하나도 안 아프다'고 약속하면 믿음이 깨져요. 쉬운 말로 솔직하게, 곁에서 돕고 있다는 말을 함께 해요.`(울음을 막는 말의 가르침은 swap 7에 있음) |
| N8 ★ | 상황 8 slider | `[0] 문간에서 지켜보기` · `[1]* 잠그고 돕기` · `[2] 서두르라` — 재촉은 돕는 정도 축이 아님 | scale `["Lock the wheels first, then help them shift over", "Just steady their arm as they shift over", "Let them shift over while you watch from the door"]`(48·40·49자, 축: 얼마나 돕나), answerAt `0`. why `낙상 위험이 큰 어르신은 혼자 옮기게 두지 않아요. 바퀴를 잠그지 않으면 팔을 잡아 줘도 침대가 밀려 넘어질 수 있어요. 바퀴부터 잠그고 곁에서 도와 옮겨요.` |
| N9 ★ | 상황 9 slider | `[0]* 따끔할 수 있다` · `[1] 하나도 안 아프다` · `[2] 많이 아프다` — 가운데 말이 첫 칸 | scale `["It won't hurt at all, I promise you, not even a little", "It may pinch for a moment; I'll help you", "It's going to hurt a lot, so you have to be brave"]`(54·40·49자), answerAt `1`. why 그대로 |
| N10 ★ | 상황 12 slider | `[0]* 지금` · `[1] 원래 춥다(안 함)` · `[2] 수술 때까지 기다림(나중)` — 지금→나중→안 함 순서가 뒤바뀜 | [1]·[2] 자리만 바꿈: scale `["Bring a warm blanket now, and tell the team", "Have them wait until surgery to warm up", "Say the OR is always cold anyway"]`, answerAt `0`. why 그대로 |
| N11 ★ [사실·일관성] | 상황 13 slider | why `간호사는 '바늘이 없다'고 약속하지 않아요`와 오답 `No needle at all, I promise you`가 **KP 13.0 `…no big needle`을 틀린 말로 만듦**. 세 보기(비밀·장담·마취과가 보여 줌)도 한 축이 아님. cue `Five-year-old` — persona Tyler는 7세 | cue `Seven-year-old: "Are you going to put me to sleep with a needle?"` · scale `["It's a secret, so I can't tell you anything", "You'll breathe sleepy air through a mask", "No needles at all today, I promise you that"]`(43·40·43자, 축: 얼마나 말하고 약속하나), answerAt `1`. why `아이들은 보통 마스크로 잠드는 공기를 마시며 잠들고, 정맥 주사는 잠든 뒤에 넣어요. 그래서 어떻게 잠드는지는 사실대로 쉽게 말하되, '오늘 바늘은 하나도 없다'고 약속하지는 않아요. 비밀이라며 얼버무리면 더 무서워져요. 마취 방법은 마취과가 정하니 계획이 다르면 마취과가 설명해요.` example `The sleepy medicine works like a magic mask, no big needle.`(13.0) · exKo는 KO1을 반영한 13.0 ko. (K5에서 13.0을 바꾸면 example도 새 13.0으로) |
| N12 ★ | 상황 15 slider | `[0]* 외과의가 먼저 설명` · `[1] 지금 서명` · `[2] 간호사가 아니라서 결정 못 함` — [2]는 터무니없는 말이라 읽지 않고 걸러지고, 축도 없음 | scale `["Hand her the form to sign now", "Say the surgeon will go over consent first", "Wait until he's well enough to sign for himself"]`(29·42·47자, 축: 서명을 언제 받나), answerAt `1`. why `응급이라도 서명부터 받지 않아요. 위험 설명과 동의 취득은 외과의의 몫이라 먼저 설명을 듣게 하고, 대리인 자격은 서류로 확인해요. 의사가 스스로 결정하기 어렵다고 본 응급 환자가 나아지기를 기다리면 수술이 늦어져요.` |
| N13 ★ | 상황 18 slider | `[0]* 보고하고 수액 묻기` · `[1] 혼자 볼루스 시작` · `[2] 괜찮다고 하기` — 정답(가운데 말)이 첫 칸. **example `I'll draw up a weight-based fluid bolus now.`는 정답과 반대 행동**(묻지 않고 준비) | scale `["Tell the family everything looks fine", "Recheck his vitals in fifteen minutes", "Report the vitals and ask about fluids now"]`(37·37·42자, 축: 얼마나 빨리 알리나), answerAt `2`. why `빠른 심박과 느린 모세혈관 재충만은 혈량이 부족하다는 신호일 수 있어요. 괜찮다고 넘기거나 15분 뒤 다시 재겠다며 미루지 않고, 바로 보고하고 수액 오더를 확인해요. 볼루스의 양과 시작은 오더와 마취과 지시에 따라요.` example `His heart rate is fast, and I'd like to review fluids with you.` · exKo `심박수가 빨라서 수액을 함께 검토하고 싶어요.`(혼자 볼루스를 시작하는 오답의 가르침은 swap 18에 그대로) |
| N14 ★ | 상황 20 slider | `[0] 기다리기` · `[1]* 지금 보온` · `[2] 보육기 열기` — [2]는 긴급함 축이 아닌 다른 행동 | scale `["Wait; swings are normal for preemies", "Recheck her temperature in half an hour", "Raise the room temperature and wrap her now"]`(36·39·43자, 축: 얼마나 빨리 대응하나), answerAt `2`. why `미숙아는 체온 조절이 미숙하고 열을 아주 빨리 잃어요. 체온이 떨어지면 기다리거나 30분 뒤 다시 재겠다고 미루지 않고, 바로 방 온도를 올리고 감싸서 보온하며 다시 확인해요. 목표 체온과 처치는 오더와 팀 지시를 따라요.`(보육기를 여는 오답의 가르침은 swap 20에 그대로) |
| N15 [persona] | 상황 5 뉘앙스 전체의 he/his | 아이는 여자아이(tagline `She had…`, 문장 5.0·5.2·5.3 she/her)인데 slider cue·example, context 장면 1 `I'll write his`, 장면 3 fix `he's thirsty … his`, swap 보기 `He can have…`·`…what he last had` | slider는 N5. context 장면 1 `…and I'll write hers on this card.` · 장면 3은 C5. swap: before[1]·보기·notes 키 `She can have whatever she wants until we call.`, 정답·보기·notes 키 `Please tell me exactly what she last had, and when.`(ko 그대로) |
| N16 [persona] | 상황 10 slider cue `Daughter: "Since yesterday he's been mixed up…"` | 상황 10은 77세 여성 환자(Nancy Ott) 본인 장면 | cue `Daughter: "Since yesterday Mom has been mixed up about where she is."`(why·example 그대로) |
| N17 | 상황 16 slider why | `…마취과가 판단하고 하고…`(어색한 되풀이). 내용은 맞고 KP 16.0과 충돌(K1) | `유도 중 포화도가 떨어지고 가슴은 움직이는데 공기가 들어가지 않으면 기다리지 않고 바로 소리 내어 알리고 도움과 기도 장비를 불러요. 양압 환기나 약 같은 처치는 마취과가 판단하고 시행하며, 간호사는 곁에서 돕는 역할이에요.` |
| N18 (약) | 상황 11 slider [2] `No, surgery is definitely cancelled` | 미국 철자는 canceled(문장·은행은 cancel 계열) | `No, surgery is definitely canceled` |
| N19 (약) | 상황 15 swap 보기 `You can't consent unless you're a doctor.` | 터무니없는 말이라 읽지 않고 걸러짐 | `I can explain the risks myself so you can sign now.` · note `위험 설명과 동의 취득은 외과의의 몫이에요. 간호사가 대신 설명하고 서명을 받으면 충분히 알고 하는 동의가 되지 않아요.` |
| N20 (약) | 상황 17 swap `who` `간호사 → 외과의` | 보기 `It's fine, the surgeon already decided.`가 듣는 사람(외과의)을 3인칭으로 부름. 상황 17 persona는 마취과 의사 | who `간호사 → 마취과 · 위험이 걱정될 때`(정답 `…Can you reassess?`도 그대로 맞음) |

### 4-2. context — 핸드오프 모양(v46 7번)

21개 모두 `word`가 세 장면 `en`에 있다(W14 0). 어색한 장면 위치 0:7 · 1:7 · 2:7. 그러나 **어색한 장면이 '같은 뜻을 이 듣는 사람에게 안 맞는 말투로'가 아니라 다그침·협박·겁주는 과장·예후 단정(어디서 해도 틀린 말)인 것이 14개**(0·1·2·4·5·7·8·10·11·13·15·17·19·20)다. 묶음 8 or-preop-anxiety(C1~C13)·core-family-or와 같은 기준으로, 어색한 장면을 **같은 뜻을 차트·규정·임상 말투로 일반인에게 한 말**(또는 13처럼 동료에게 아이 말투)로 다시 쓴다. `who` 꼬리표도 말투에 맞춘다. 0은 이 주제가 특히 볼 '노인에게 아이 대하듯 하는 말투'를 넣었다. 모양이 맞는 것: 3(백분위·BMI)·6(차트 줄임말)·9(약리 용어)·12(프로토콜 투)·14(차트 투)·16(임상 은어)·18(임상어). 같은 일반인에게 한 OK 장면과 BAD 장면이 함께 있는 꼴(0·1·2·3·4·5·8·12·14·15)은 묶음 8에서 '쉬운 말 ↔ 임상 말투' 대비로 허용했으므로 그대로 둔다.

| # | 상황·word | 지금 어색한 장면 | 새 장면 `who` · `en` (fix는 따로 적지 않으면 그대로) | 새 why |
|---|---|---|---|---|
| C1 | 0 repeat | `Repeat after me: NPO, NPO, NPO. Got it? Say it back.`(다그침 — 게다가 '따라 하라'는 환자가 되풀이하는 것이라 OK 장면의 '내가 다시 말하다'와 뜻이 다름) | `같은 환자에게 (아이 달래듯)` · `I'll repeat that one more time, sweetie — nice and slow, okay?` | `뜻은 셋 다 '다시 말하다'예요. 마취팀에는 짧게 전해도 되지만, 귀가 어두운 어르신께 'sweetie'라고 부르며 아이 달래듯 말하면 어른 대접을 받지 못한다고 느껴요. 성함이나 존칭으로 부르고, 다시 들려드릴지 정중히 물은 뒤 마주 보고 천천히 말해요.` |
| C2 | 1 safe | `Anesthesia is never completely safe, so brace yourself.`(겁주기 + 마취 위험 설명 — 다른 내용) | `불안한 부모에게 (규정 투로)` · `Per policy, one parent may be present at induction if deemed safe by anesthesia.` · fix `If the anesthesia team says it's okay, you can stay with him until he's asleep.` | `뜻은 셋 다 '안전하다'예요. 팀끼리는 들어와도 되는지를 짧게 말하면 되지만, 불안한 부모에게 '정책상·마취과 판단 시' 같은 규정 문구를 읽듯 말하면 아이를 맡긴 사람이 아니라 서류를 받는 사람처럼 느껴요. 무엇이 가능한지 쉬운 말로 알려 줘요.` |
| C3 | 2 fragile | `Your skin is so fragile it'll tear at the slightest touch.`(겁주는 과장) | `같은 환자에게 (차트 투로)` · `Your skin is fragile, with ecchymosis and a high skin-tear risk.` | `뜻은 셋 다 '피부가 약하다'예요. 차트에는 그대로 적어도 되지만, 환자에게 '반상출혈·피부 찢김 고위험' 같은 기록 말로 말하면 무슨 뜻인지 모르고 겁이 나요. 피부가 약하니 더 조심하겠다고 쉬운 말로 해요.` |
| C4 | 4 routine | `Routine dementia screening, standard for confused patients like you.`(낙인 — 다른 내용) | `환자에게 (차트 투로)` · `Routine cognitive screen: oriented to person and place, not to date.` | `뜻은 셋 다 '일상적인'이에요. 마취팀에는 결과를 짧게 전해도 되지만, 환자 앞에서 '사람·장소는 맞고 날짜는 틀림'처럼 기록을 읽어 주면 시험 결과를 통보받는 것 같아 위축돼요. 누구에게나 하는 수술 전 질문이라고 쉬운 말로 해요.` |
| C5 | 5 cutoff | `Cutoff has passed, so no water. Next question.`(자르기), fix의 `he's`·`his`(N15) | `목말라하는 아이의 보호자에게 (의료진 말투로)` · `Her clear-liquid cutoff is per anesthesia's pediatric NPO guidelines.` · fix `I know she's thirsty. Let me check her cutoff time for clear liquids.` | `뜻은 셋 다 '금식 제한 시간'이에요. 팀에는 짧게 말해도 되지만, 목말라하는 아이의 보호자에게 '소아 NPO 지침에 따른 맑은 액체 제한'처럼 의료진 말로 답하면 알아듣기 어렵고 매정하게 들려요. 목마른 걸 알아주고, 맑은 물을 언제까지 마실 수 있는지 확인해서 쉬운 말로 알려요.` |
| C6 | 7 calm (ko `진정하다`) | `Calm down. Calm down right now.`(명령 — 게다가 구동사 calm down이라 OK 장면의 형용사 calm과 뜻·품사가 다름) | `우는 아이에게 (의료진 말투로)` · `Stay calm so we can do a smooth inhalational induction.` · context `ko` `차분한`(은행 w-calm ko와 같게) | `뜻은 셋 다 '차분한'이에요. 팀과 보호자에게는 상태를 말하면 되지만, 겁먹고 우는 아이에게 '흡입 유도가 매끄럽게 되도록 차분히 있어'라고 조건과 의료진 말을 붙이면 알아듣지 못하고 더 겁나요. 무섭다는 걸 알아주고 같이 숨 쉬자고 해요.` |
| C7 | 8 steady | `Hold steady! Don't move a muscle or you'll fall!`(소리치며 겁주기) | `같은 환자에게 (의료진 말투로)` · `You're a high fall risk, so stay steady for the two-person transfer.` | `뜻은 셋 다 '안정되게'예요. 팀에는 상태만 전해도 되지만, 겁먹은 어르신께 '낙상 고위험·2인 이동' 같은 의료진 말로 지시하면 더 긴장해 몸이 굳어요. 붙잡고 있으니 천천히 가자고 쉬운 말로 해요.` |
| C8 | 10 delirium | `You're at high risk of delirium and losing your mind after surgery.`('정신을 잃는다' — 겁주는 틀린 말) | `환자 본인에게 (위험 등급 말투로)` · `Given your history, you're at high risk for postoperative delirium.` | `뜻은 셋 다 '섬망'이에요. 팀에는 위험 요인을 짧게 전하고 가족에게는 무엇인지 풀어 설명하지만, 환자 본인에게 '병력상 수술 후 섬망 고위험'처럼 등급을 매기듯 말하면 겁만 나고 무엇을 할지 모르게 돼요. 수술 뒤 헷갈릴 수 있고 예방하려 노력한다고 쉽게 말해요.` |
| C9 | 11 infection | `You had an infection, so your lungs will get worse during surgery.`(결과 단정 — 다른 내용) | `어린 환자에게 (의료진 말투로)` · `A recent upper respiratory infection raises your perioperative airway risk.` | `뜻은 셋 다 '감염'이에요. 팀에는 요점을, 보호자에게는 왜 묻는지를 말하지만, 아이에게 '상기도 감염·수술 전후 기도 위험' 같은 말을 하면 알아듣지 못하고 무서워해요. 최근에 아팠는지만 쉽게 물어요.` |
| C10 | 13 brave | `Be brave and don't cry. Big boys don't cry.`(감정 막기·성별 낙인 — 다른 내용, 같은 아이에게 OK 장면도 있음) | 장면 `who` `간호사 → 마취과 (아이 말투로)` · icon `speech` · `Our brave little superhero is all set for his magic sleepy mask!` · fix `He's been brave and cooperative, and he's ready for mask induction.` | `뜻은 셋 다 '용감한'이에요. 아이와 보호자에게는 칭찬으로 좋지만, 마취과에 인계하면서 '꼬마 영웅·마법 마스크' 같은 아이 말투를 쓰면 필요한 정보(협조 정도, 유도 준비)가 흐려지고 전문적이지 않게 들려요. 동료에게는 사실을 짧게 전해요.`(울음을 막는 말의 가르침은 swap 7·13에 있음. 세 장면의 듣는 사람이 마취과·아이·보호자로 모두 달라짐) |
| C11 | 15 consent | `Consent is time-critical. Sign here right now, every minute counts.`(재촉 — 내용. 같은 말 `every minute counts`를 문장 15.4는 좋은 말로 가르침 → S4) | `대리인(딸)에게 (서류 말투로)` · `Surrogate consent is required; please sign as his designated proxy.` | `뜻은 셋 다 '동의'예요. 외과의에게는 서류 상태까지 정확히 보고하지만, 겁먹은 딸에게 '대리 동의 필요, 지정 대리인으로 서명'처럼 서류 문구로 말하면 설명보다 서명이 먼저인 것처럼 들려요. 외과의가 먼저 설명하고 그다음 결정한다는 순서를 쉬운 말로 말해요.` |
| C12 [범위] | 17 risk | `His risk is very high and he may not survive this.`(간호사가 가족에게 예후 단정 — 다른 내용) | `불안한 가족에게 (의료진 말투로)` · `His frailty index and ASA class put his perioperative risk well above baseline.` | `뜻은 셋 다 '위험'이에요. 의사에게는 걱정의 근거를 정확히 전하지만, 가족에게 '노쇠 지수·ASA 등급·수술 전후 위험' 같은 의료진 말로 위험을 읽어 주면 알아듣기 어렵고 겁만 나요. 위험의 크기를 설명하는 것은 의사의 몫이라, 의사들이 살펴보고 직접 이야기할 거라고 연결해요.` |
| C13 | 19 unstable | `You're unstable, and your heart rhythm is a mess.`('엉망' — 겁주는 막말) | `환자에게 (임상어로)` · `You're hemodynamically unstable, with an irregular rhythm on the monitor.` | `뜻은 셋 다 '불안정한'이에요. 마취과와 차트에는 정확한 임상어가 맞지만, 환자에게 '혈역학적으로 불안정' 같은 말을 하면 알아듣지 못하고 겁에 질려요. 더 살펴봐야 해서 팀을 부르는 중이라고 차분히 말해요.` |
| C14 | 20 temp | `Her temp tanked, and she's basically a popsicle.`(비유로 놀리기 — 다른 내용) | `불안한 부모에게 (의료진 말투로)` · `Her temp is trending down and she's hypothermic, so we're actively rewarming.` | `뜻은 셋 다 '체온'이에요. 동료와 마취과에게는 줄여서 빠르게 말해도 되지만, 부모에게 '저체온·능동 재가온' 같은 임상어로 말하면 알아듣기 어렵고 놀라요. 지금 조금 차가워서 따뜻하게 해 주고 있다고 차분히 말해요.` |
| C15 (약) | 6 flag · 14 wish | 어색한 장면 끝의 `Next.`·`Next form.`이 말투가 아니라 무례(자르기)를 더함 | 6 `Flagged: nine meds, polypharmacy, high risk.`(why의 `'약 아홉 개, 다약제, 고위험, 다음'` → `'약 아홉 개, 다약제, 고위험'`) · 14 `Pt wishes DNR per directive; code status noted.`(why의 `'DNR, 다음 서류'` → `'DNR·코드 상태 기록'`) |
| C16 (약) | 9 numb | context `ko` `무감각하게 하다`(동사) — 세 장면 모두 형용사 numb(`is numb`·`leave … numb`·`feel numb`), why도 "감각이 둔해지다" | ko `감각이 없는` · why 첫 문장 `뜻은 셋 다 '감각이 없다'예요.` |
| C17 (약) [약속] | 16 saturation fix | `He's having trouble breathing for a moment, …` — '잠깐'은 얼마나 갈지 약속하는 말 | fix `He's having trouble breathing, and the team is helping him right now.` |

**덧붙임(고칠 것 아님):** context `word`가 대부분 일반어(repeat·safe·weight·routine·calm·steady·warm·brave·wish·risk 등)인 것은 묶음 7·8과 같은 판단으로 **유지 권고**(세 장면이 같은 말을 자연스럽게 공유하면 허용, TASK 9). 위 C1~C14를 반영해도 word는 세 장면 모두에 남는다(새 장면에 word가 들어 있는지 확인함).

### 4-3. swap `ko`
21개 모두 `before[0]`·`before[2]`가 빈 문자열(문장 통째 고르기)이고 `before[1]`은 오답 보기 안에 있다(스크립트 21/21). 정답 칸 0:7·1:7·2:7. ko는 21개 모두 정답 문장의 뜻과 맞는다. 고칠 것은 (약) 14 ko `팀이 알도록 하고, 함께 논의할 거예요` — 정답 `…and they'll go over it with you`의 '환자와 함께'가 빠짐 → `팀이 꼭 알게 하고, 팀이 환자분과 함께 살펴볼 거예요`. 5는 보기의 he→she만(N15, ko는 그대로). 15·17은 보기·who만(N19·N20).

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장 (대안 chunks는 모두 `verify_lesson_content`의 `chunks_join`·`meaningful_chunks`/`min_chunks_for`·`dangling_chunks`로 V5·V8·V9 확인, words는 `word_appears` 확인, 모의 반영으로 고아 단어·상황당 8단어·V15 확인)

| # | 문장 | 문제 | 고칠 것 | 딸린 것 |
|---|---|---|---|---|
| S1 ★ [사실] | 소아 정맥로 확보 배려 #3 `The cream needs a few minutes to start working.` | 국소 마취 크림은 30~60분 걸림(제품마다 다름). '몇 분'으로 배우면 듣기 전에 바늘을 넣어 아이가 아픔(저작자 지적 동의) | en `The cream takes a while to start working.` · ko `크림이 듣기까지 시간이 좀 걸려요.` · chunks `["The cream takes", "a while", "to start", "working", "."]` · words `[w-cream]` | **B가 v46 필드 새로**. order 9 줄 2(같은 문장) en·ko. 이 문장을 example로 쓰는 단어 없음. changes `{kind: sentence, situation: 소아 정맥로 확보 배려, index: 3, fields: [en, ko, chunks]}` |
| S2 ★ [범위·안전] | 소아 유도 중 후두경련 위험 #4 `Push the succinylcholine now and bag him hard.` | 상대(마취과 의사)에게 간호사가 근이완제 투여와 '세게' 백 환기를 지시 — 마취과 대사가 간호사 문장에 섞인 꼴, 세게 짜는 환기는 위 팽창(저작자 A·B 지적 동의) | en `Here's the succinylcholine — I'll note the time you push it.` · ko `석시닐콜린 여기 있어요 — 투여하시는 시각을 기록할게요.` · chunks `["Here's", "the succinylcholine", "—", "I'll note the time", "you push it", "."]` · words `[w-push, w-note]`(위기 때 기록 담당은 순회간호사의 실제 몫) | **B가 v46 필드 새로**. **w-bag·w-hard는 word-remove**(어느 문장도 안 씀, 상황 16 뉘앙스도 안 씀). w-push example·exKo를 새 16.4로. order 16 why `…수치가 떨어진다고 알리며 투여를 지시해요` → B. 상황 16 단어 15. changes `fields: [en, ko, chunks, words]` + word-remove 2 |
| S3 [사실] | 소아 체중 기준 준비 #4 `Every child's dose is calculated from their weight, not their age.` | '모든 아이·나이가 아니라'는 단정 — 대부분 체중 기준이지만 연령·체표면적을 쓰는 약도 있음(저작자 지적 동의, '절대 규칙에 조건 넣기' 선례) | en `Most of his doses are calculated from his weight, not his age.` · ko `아이 약 용량은 대부분 나이가 아니라 체중으로 계산해요.` · chunks `["Most of his doses", "are calculated", "from his weight", ",", "not his age", "."]` · words 그대로 | B가 v46 필드 새로. w-calculate example·exKo를 새 3.4로. changes `fields: [en, ko, chunks]` |
| S4 [약속·일관성] | 노인 응급 인지저하 동의 #4 `Every minute counts, so I'll stay right here with you.` | context 15가 바로 이 `every minute counts`를 '대리인을 재촉하는 말'로 가르치고 slider 15도 서두른 서명을 오답으로 둠 — 같은 상황에서 정반대. `I'll stay right here with you`도 간호사는 환자 준비를 해야 해서 내내 지킬 수 없음(저작자 지적 동의) | en `I'll stay with you while the surgeon explains everything.` · ko `외과의가 모두 설명하는 동안 곁에 있을게요.` · chunks `["I'll stay", "with you", "while the surgeon explains", "everything", "."]` · words `[w-stay, w-surgeon, w-explain]` | B가 v46 필드 새로. **w-count는 word-remove**(15.4에만 쓰였고 뉘앙스도 안 씀). 상황 15 단어 11. changes `fields: [en, ko, chunks, words]` + word-remove |
| S5 [범위] | 소아 급성 탈수·저혈량 #4 `Once he's bolused, recheck his vitals right away.` | 상대(마취과 의사)에게 간호사가 활력징후를 다시 재라고 지시. `he's bolused`도 은어 | en `Once the bolus is in, I'll recheck his vitals right away.` · ko `볼루스가 다 들어가면 바로 활력징후를 다시 확인할게요.` · chunks `["Once the bolus is in", ",", "I'll recheck", "his vitals", "right away", "."]` · words `[w-bolus, w-recheck, w-vital]` | B가 v46 필드 새로. w-vital·w-recheck example·exKo를 새 18.4로(W5를 반영하면 헤드워드 vitals). order 18 줄 4 → B. changes `fields: [en, ko, chunks]` |
| S6 (약) [표현·범위] | 노인 저체온 취약성 #4 `I'll keep checking your temperature throughout the case.` | 환자에게 `the case`(직원끼리 쓰는 말 — 같은 상황 context가 바로 '환자에게 사무적인 말'을 어색하다고 가르침). 수술 중 체온 감시는 마취팀이 하므로 `I'll`보다 `We'll` | en `We'll keep checking your temperature throughout your surgery.` · ko `수술 내내 체온을 계속 확인할 거예요.` · chunks `["We'll keep checking", "your temperature", "throughout your surgery", "."]` · words `[w-check, w-temperature]` | B가 v46 필드 새로. **w-case는 word-remove**. w-temperature example·exKo를 새 12.4로. order 12 줄 4 → B. 상황 12 단어 12. changes `fields: [en, ko, chunks, words]` + word-remove |
| S7 (약) [표현] | 노쇠 환자 수술 위험 재논의 #3 `His labs and function scores are worse than they look on paper.` | 검사 수치는 그 자체가 '서류 위의 숫자'라 "서류에서 보이는 것보다 나쁘다"가 말이 안 됨. 뜻은 tagline·slider cue처럼 '차트 요약보다 나쁘다' | en `His labs and function scores are worse than the chart summary suggests.` · ko `검사 수치와 기능 점수가 차트 요약에 나온 것보다 나빠요.` · chunks `["His labs", "and function scores", "are worse", "than the chart summary suggests", "."]` · words 그대로 | B가 v46 필드 새로. w-lab·w-score example·exKo를 새 17.3으로. order 17 줄 2 → B. changes `fields: [en, ko, chunks]` |
| S8 (약) [범위] | 미숙아 체온 위기 #4 `Grab the extra blankets and shut the isolette door.` | 상대(마취과 의사)에게 간호사가 명령 — 상대의 tagline 말투를 옮긴 꼴 | en `I'll grab the extra blankets and shut the isolette door.` · ko `여분의 담요를 가져오고 인큐베이터 문을 닫을게요.` · chunks `["I'll grab", "the extra blankets", "and shut", "the isolette door", "."]` · words 그대로 | B가 v46 필드 새로(지금 why·distractorsKo가 명령형). w-grab·w-shut·w-isolette example·exKo를 새 20.4로. changes `fields: [en, ko, chunks]` |
| S9 (약) [표현] | 노인 섬망 위험 선별 #4 `Your family noticing any sudden confusion is important too.` | 동명사 주어에 소유격 없이 명사를 붙인 딱딱한 문장 — 말로 하지 않는 꼴 | en `It also helps if your family tells us about any sudden confusion.` · ko `갑작스러운 혼란이 보이면 가족분들이 알려 주시는 것도 도움이 돼요.` · chunks `["It also helps", "if", "your family tells us", "about any sudden confusion", "."]` · words `[w-sudden, w-confusion]` | B가 v46 필드 새로. w-sudden·w-confusion example·exKo를 새 10.4로. order 10 줄 4 → B. changes `fields: [en, ko, chunks]` |
| S10 (약) | 비KP chunks 구 경계 10문장 | 0.4 `what we just / talked about`(주어·동사) · 0.5 `I'll write / it down`(write it down) · 1.3 `like the rest / of the team` · 1.4 `I'll walk you back / out`(back out) · 2.3 `than it / used to` · 3.3 `he was / weighed` · 7.3 `Some kids do / better holding`(do better) · 9.4 `but it / won't last long`(주어·동사) · 11.4 `know what / you told me` · 20.3 `almost a full / degree` | 0.4 `["Can you tell me", "in your own words", "what", "we just talked about", "?"]` · 0.5 `["I'll write it down", "if", "that's easier", "for you", "."]` · 1.3 `["You'll wear", "a gown and mask", "like", "the rest of the team", "."]` · 1.4 `["Once he's asleep", ",", "I'll walk you", "back out", "to the waiting area", "."]` · 2.3 `["Your skin looks", "a little thinner", "than", "it used to", "."]` · 3.3 `["Can you", "tell me", "the last time", "he was weighed", "?"]` · 7.3 `["Some kids", "do better", "holding something soft", "from home", "."]` · 9.4 `["She might feel", "a quick pinch", ",", "but", "it won't last long", "."]` · 11.4 `["I'll let", "the anesthesia team", "know", "what you told me", "."]` · 20.3 `["Her temp", "dropped", "almost a full degree", "in ten minutes", "."]`(모두 확인) | changes `fields: [chunks]`. B는 decoy가 새 청크와 같지 않은지만 확인. S8로 바뀌는 20.4·S9의 10.4는 위 새 chunks |

### 5-2. keyPhrase 문장의 ko만 (en·chunks 그대로, changes에 `fields: [ko]`, 그 문장 distractorsKo 둘을 새 ko에 맞춰 다시)

| # | 문장(KP) | 문제 | 새 ko | 딸린 것 |
|---|---|---|---|---|
| KO1 (보통) | 소아 연령별 설명법 #0 `The sleepy medicine works like a magic mask, no big needle.` | 7세 아이에게 하는 말인데 ko만 존댓말(`…없어요`) — 같은 상황 13.2~13.4와 order 13 줄은 반말. 저작자 메모도 "아이에게 하는 반말" | `잠 오는 약은 마법 마스크 같은 거야. 큰 바늘은 없어.` | distractorsKo 둘 다시. w-sleepy·w-medicine·w-magic·w-mask·w-needle exKo, slider 13 exKo(N11) |
| KO2 (보통) | 소아 연령별 설명법 #1 `You'll take a nap and wake up when it's all done.` | 같은 이유(`…있을 거예요`) | `낮잠 한숨 자고 일어나면 다 끝나 있을 거야.` | distractorsKo 둘 다시. w-nap·w-wake exKo |
| KO3 (보통) [사실] | 미숙아 체온 위기 #0 `I'm raising the room and warmer temperature now.` | `병실` — 장소는 수술실(OR 4). 수술실 온도를 올리는 것이 신생아 보온의 표준 조치 | `지금 수술실과 보온기 온도를 올리고 있어요.` | distractorsKo 둘 다시. order 20 줄 2 ko `병실과` → B. 이 문장을 example로 쓰는 단어 없음 |
| KO4 (약) | 노쇠 환자 수술 위험 재논의 #1 `Let's page the surgeon to reassess before induction.` | `외과의를 호출해서 재평가하죠`는 '우리가 재평가하자'로도 읽힘 — 재평가는 외과의가 함 | `마취유도 전에 외과의를 호출해 재평가를 부탁하죠.` | distractorsKo 둘 다시. w-page·w-reassess·w-induction exKo |
| KO5 (약) | 소아 유도 중 후두경련 위험 #1 `Succinylcholine is drawn up and ready.`(K3 유지 시) | en은 수동태(누가 뽑았는지 말하지 않음)인데 ko `뽑아뒀고`는 간호사가 뽑은 것으로 못 박음 | `석시닐콜린이 주사기에 준비돼 있어요.` | distractorsKo 둘 다시. w-draw·w-ready exKo |

### 5-3. 비KP 문장의 ko만

| # | 문장 | 문제 | 새 ko | 딸린 것 |
|---|---|---|---|---|
| KO6 (약) | 소아 분리 불안 완화 #3 `Some kids do better holding something soft from home.` | `더 나은 아이들`은 '더 나은(착한) 아이'로 읽힘. do better = 더 잘 견딘다 | `집에서 가져온 부드러운 걸 안고 있으면 더 잘 견디는 아이들도 있어요.` | distractorsKo 둘 다시. w-hold·w-soft exKo. changes `fields: [ko]` |

### 5-4. 변경 목록(`changes-or-preop-special-age.yaml`, 32건) 판정
- word-remove 8건: 공통 목록 5(name·today·morning·minute·room) + 목록 밖 3(door·arm·age) — 상한 10 안. **모두 타당**(태그를 뺀 뒤 상황당 단어 8개 이상 유지 — 4·6은 8·9).
- ko 7건: dry `탈수된`·double `중복되다`·numb `무감각하게 하다`·file `보관 기록`(w-record와 가름)·temp `체온(약어)`(w-temperature와 가름) **타당**. bleed `출혈`은 방향은 맞으나 동사 헤드워드에 명사 뜻이 붙음 → W8. apply `적용하다`는 16.0 때문인데 K1을 바꾸면 되돌림 → W18.
- 문장 words 17건: 쉬운 단어 태그 빼기 14 + quick→quickly(부사)·will(조동사) 빼기·push(몰아가다) 빼기 — **모두 타당**. 다만 quick 태그를 옮기면서 w-quick example을 그대로 둠 → W7. 6.1 `Which of these did you take this morning?`은 태그 0개가 됐는데 KP라 문장은 그대로, 상황 6 단어 9개로 V3 통과 — 문제 없음.
- 놓친 것: will/living 분할(W1 ★), glass·vital 헤드워드(W4·W5), pressure·back ko(W6·W9), gently 오답(W2), anesthesia decoy(W3).
- (보고만) 간호사가 이미 아는 말이 은행에 남음: tell·eat·drink·walk·help·team·way·move·hear·speak·write·safe·fine·cold·heart·blood·sleep. 목록 밖 판단분 상한을 감안해 이번에는 빼지 않는 것이 맞음.

---

## 6. 저작자 메모 판정

| 메모 | 판정 |
|---|---|
| A · 15.0 `As his proxy, you can consent on his behalf.`(KP) — 자격 판단처럼 들림 | **유지(약)** → K6. 선례 or-preop-verification `I'll need you to sign the consent on his behalf.`(유지)와 같은 꼴이고, 같은 상황에 자격 확인(15.2·15.3)·외과의 설명(15.1)이 있음. 진짜 문제는 order 15가 이 줄을 서류 확인보다 **앞**에 둔 것(B) |
| A · 15.2 `…let's confirm your authority`(KP) — 재촉으로 읽힘 | **유지** → K7. 응급 수술의 급함을 정직하게 말하고 바로 '권한 확인'이라는 맞는 절차로 이음 |
| A · 15.4 `Every minute counts, so I'll stay right here with you.` | **동의** → S4(같은 상황 context 15가 이 말을 재촉으로 가르침) |
| A · 16.0 `I'll apply positive pressure and jaw thrust now.`(KP) | **동의** → K1(바꾸기, 중간) |
| A·B · 16.4 `Push the succinylcholine now and bag him hard.` | **동의** → S2 ★ |
| A·B · 16.1 `Succinylcholine is drawn up and ready.`(KP) — 소아에서 쓰임 제한·마취과 몫 | **유지** → K3. '소아에서 제한'은 일상적 삽관에 대한 FDA 라벨의 박스 경고 때문이고, 같은 라벨이 소아 사용을 '응급 삽관이나 후두경련처럼 즉시 기도를 확보해야 할 때'로 한정함 — 바로 이 장면. 상대가 tagline에서 "get me succinylcholine now"라고 요청했고, 수동태라 누가 뽑았는지·누가 줄지를 정하지 않음 |
| A · 17.0 `His frailty markers put him at high risk today.`(KP) | **유지** → K8. 마취과 의사에게 사정 결과를 전하는 말(SBAR의 평가)이지 환자·가족에게 위험을 설명하는 말이 아님. 상대가 먼저 같은 걱정을 꺼낸 장면 |
| A · 17.4 `I'd rather delay than push him into a bad outcome.` | **유지(약)**. 결정권자(마취과)에게 하는 옹호 발언이고, 간호사가 직접 취소하는 것이 틀렸다는 것은 같은 상황 slider·swap 17이 가르침. 바꾼다면 표현만 `…than rush him into a bad outcome.` |
| A · 18.0 `I'll draw up a weight-based fluid bolus now.`(KP) | **유지** → K9. 상대 마취과 의사가 tagline에서 "let's bolus before we induce"라고 이미 정함 — 오더에 따른 준비(or-emergency-open 꼴). 소아는 실제로 주사기로 나눠 밀어 넣는 볼루스를 많이 씀 |
| A · 18.2 `Let's hold induction until his volume improves.`(KP) | **유지** → K10. 상대가 유도 시기를 정하는 마취과 의사 본인이고 그의 계획(수액 먼저)을 되받는 말 — core-safety-or 기준(`Let's`가 문제인 것은 상대가 그 역할이 아닐 때) |
| A · 14.2 `The team will discuss how this applies during surgery.`(KP) | **유지**(저작자 판단과 같음). 수술 중 DNR 재논의(required reconsideration)가 실제 절차 |
| A · 1.0 `You can stay with him until he's asleep.`·1.2 `…the whole time.`(KP) | 1.0 **유지(약)** → K4(두 갈래 적음). 1.2 **유지** → K11(`We`는 수술팀, 결과가 아니라 노력) |
| A · 7.1 `You'll stay right beside him until he's asleep.`(KP) | 1.0과 같이 K4 |
| A · 13.0 `…no big needle`·13.2 `I'll be right here with you.`(KP) | 13.0 **유지(약)** → K5(두 갈래, slider 13은 N11로 KP와 맞춤). 13.2 **유지** → K12(수술실 순회간호사는 유도까지 곁에 있음 — 묶음 8 K10 `I'm right here with you` 유지와 같음) |
| A · 9.3 크림 `a few minutes` | **동의** → S1 ★ |
| A · 9.4 `it won't last long` | **유지**. 바늘이 들어가는 따끔함이 짧다는 일반 사실이고 결과 보장이 아님 |
| A · 9.1 `You can hold her…`(KP) | **유지** → K13. 소아 정맥로 때 보호자가 안고 있는 '편안한 자세'는 미국 소아 간호의 권장 방법 |
| A · 11.3 `A runny nose alone doesn't always mean we have to cancel.` | **유지**. `alone`·`always`로 이미 조건이 들어감 — 묶음 8 or-preop-assessment S2가 바로 이 'doesn't always mean … canceled' 꼴로 고쳤음. 판단이 마취팀 몫이라는 것은 11.4·slider·swap 11이 가르침 |
| A · 5.3 `A little juice can push her surgery time back.` | **유지**. `can`(가능성)이고 수치 없음. 주스 종류·시각은 slider 5가 다룸 |
| A · 3.4 `Every child's dose…, not their age.` | **동의** → S3 |
| A · 18.3 `heart rate over one-eighty` | **유지**. 이 아이의 측정값 보고이지 기준치가 아님. slider cue가 걸음마 아이(toddler)라 180은 연령 기준으로도 빈맥(PALS 2015 표: 깨어 있는 1~2세 98~140). 뉘앙스에 기준 수치 없음 — 저작자 판단 맞음 |
| A · 20.3 `dropped almost a full degree in ten minutes` | **유지**(환자 상태 보고) |
| A · 4.4 `You're doing fine` | **유지**. 인지 선별 중 맞고 틀림을 알리지 않는 중립적 격려는 흔한 방식. 대신 slider 4 오답에 같은 말이 있어 헷갈림 → N4 |
| A · 6.3 `Some of these can raise your bleeding risk…` | **유지**. 항응고제·진통소염제·일부 보충제가 출혈 위험을 높인다는 것은 간호사가 하는 일반 교육(`can`). 중단 결정은 slider·swap 6이 의사 몫으로 가르침 |
| A · tagline `honey` | **동의**(가르치지 않음). 덧붙여 context 0 어색한 장면을 '노인에게 sweetie'로 바꿔 이 주제가 볼 말투를 가르치게 함 → C1 |
| A · 3인칭 him/her·13의 반말 | **동의**. 다만 13.0·13.1 ko만 존댓말 → KO1·KO2 |
| A · 6.1 태그 0개 | 문제 없음(§5-4) |
| B · order 16 줄 4 `If that doesn't break the spasm, succinylcholine is drawn up and ready.` | B 몫. 마취과의 계획을 따라 말하는 조건문이라 허용. 다만 order 16 why `…투여를 지시해요`는 줄 내용과 맞지 않고, 줄 3은 K1을 따라야 함 → §10 |

---

## 7. 표 — distractorsEn 품사가 다른 것(194개 전부 판정), 정답과 겹치는 오답, 다른 뜻·불쾌

### 7-1. 두 오답 모두 품사가 다른 것(19개) — 바꾸기 권장(W19, 대안 길이·예문 넣어 읽기·조각 조립 모두 확인)

| 단어(품사) | 지금 오답 | 대안(같은 품사) |
|---|---|---|
| tell(동) | tall(형) · tale(명) | yell · spell |
| close(부, 가까이) | chose(동) · cloth(명) | apart · aside |
| write(동) | wrist(명) · white(형) | wipe · wire |
| back(부) | pack(명·동) · bake(동) | ahead · away |
| pull(동) | pill(명) · pool(명) | poll · push |
| fine(형) | fire(명) · find(동) | faint · firm |
| eat(동) | ear(명) · eight(수) | heat · seat |
| allow(동) | alloy(명) · aloud(부) | allot · avow |
| calm(형) | claim(명·동) · clam(명) | clammy · plain |
| soft(형) | sort(명) · sock(명) | sore · stiff |
| cancel(동) | cancer(명) · council(명) | conceal · counsel |
| warm(형) | worm(명) · warn(동) | worn · wary |
| fresh(형) | flesh(명) · frost(명) | frail · fierce |
| high(형) | thigh(명) · hung(동) | shy · dry |
| shut(동) | shot(명) · shirt(명) | shout · shun |
| magic(형, ko 마법 같은) | logic(명) · magnet(명) | manic · tragic |
| routine(형, ko 일상적인) | rotation(명) · routing(명) | rough · remote |
| skin(명) | skim(동) · skip(동) | skill · scan |
| own(구 on your own의 대명사, ko 스스로) | owe(동) · oven(명) | W17로 `on your own` 구 헤드워드로 바꾸면 `[on your way, on your mark]` |
(hard·living은 S2·W1로 단어가 빠짐.)

### 7-2. 오답 하나만 품사가 다른 것(45개) — (약) 그대로 둬도 됨

| 단어(품사) — 다른 오답(품사) |
|---|
| speak(동) — speck(명) · hear(동) — hair(명) · walk(동) — wall(명) · safe(형) — save(동) · wrong(형) — wring(동) · note(동) — nose(명) · date(명) — dare(동) · liquid(명) — lucid(형) |
| flag(동) — flak(명) · bring(동) — brink(명) · toy(명) — tow(동) · hold(동) — hole(명) · steady(형) — study(명·동) · lock(동) — luck(명) · shift(동) — shaft(명, W14로 바뀜) · numb(동) — number(명) |
| quick(형) — quit(동) · last(동) — lost(형) · orient(동) — ornate(형) · fever(명) — fewer(형) · recent(형) — resent(동) · affect(동) — effect(명) · heal(동) — heel(명) · lose(동) — loose(형) |
| fast(부) — fist(명) · device(명) — devise(동) · brave(형) — brace(동·명, W14로 바뀜) · wish(명) — wise(형) · apply(동) — apple(명) · change(동) — chance(명) · behalf(명) — behave(동) · ready(형) — already(부) |
| fluid(명) — fluent(형) · blood(명) — blond(형) · set(명) — sat(동) · bedside(명) — beside(전치사, W16으로 바뀜) · stretcher(명) — stretchy(형) · wrap(동) — wrath(명) · degree(명) — deprive(동) · grab(동) — crab(명) |
| heart(명) — heard(동) · page(동) — wage(명) · rate(명) — rare(형) · refill(명) — refine(동) · temp(명) — tamp(동) |

affect/effect · lose/loose · device/devise · recent/resent는 학습자가 실제로 헷갈리는 짝이라 **그대로 두기를 권함**. (count·will은 단어가 빠지거나 바뀜.) 나머지 126개는 두 오답 모두 정답과 품사가 같음(스크립트로 194개를 모두 뽑아 한 줄씩 판정).

### 7-3. 정답과 겹치거나 정답 단어의 다른 뜻을 쓴 오답 · 불쾌한 말
| 단어 | 오답 | 문제 | 대안 |
|---|---|---|---|
| ★ gently | gingerly | 정답 둘(W2) | jointly |
| ★ will | (ko·cue 자체) | will ≠ 사전의료지시서(W1) | living will |
| bedside | beside | 은행 단어 `곁에`와 뜻 겹침(W16) | bedrest |
| page | dKo 문자 보내다 | 문자 호출과 겹침(W16) | 방문하다 |
| consent | dKo 거부·철회 | 둘이 같은 쪽 뜻(W10) | 거부하다·위임하다 |
| brave | grave | 무덤 — 아이 칭찬 장면(W14) | brash · bare |
| shift | shaft | 성적 속어(W14) | sift |
| check | chick | 여성 비하 속어(W14) | chess |
| (약) juice | joist | 장면과 동떨어진 말 | 그대로 둬도 됨 |
| (약) rhythm | thyme | 소리만 닮은 일상어 | 그대로 둬도 됨 |

---

## 8. 기계적 전수 확인 결과

- **pair** — **0개**(21상황 모두 slider·context·swap 1개씩). 결합 전수 확인 대상 없음.
- **chunks(106문장)** — 모든 문장을 `/`로 이어 출력해 판정. 비KP 끊김 10문장(S10, 대안 모두 함수로 확인) + 바뀌는 비KP 9문장(S1~S9)은 새 chunks. KP 끊김은 §9 끝 목록(보고만).
- **distractorsEn 품사** — 194개 전부 표로 판정: 두 오답 모두 다름 21 · 하나만 다름 47 · 같음 126. 이 중 S2·S4·W1로 빠지거나 바뀌는 hard·living(둘 다 다름)·count·will(하나 다름)을 뺀 19·45개를 §7-1·7-2에 실음(처음 판정에서 skin·own·rate·refill·temp를 빠뜨려 다시 뽑아 채움). **오답을 example 문장에 넣어 읽기**(`_subst.txt`, 194×2줄): 정답으로도 맞는 것은 `gently`↔`gingerly` 하나(W2). `adequate`(accurate)·`consult`(consent)·`folding`(holding)·`explore`(explain)·`analgesia`(anesthesia)·`EEG`(EKG)는 문법은 되지만 ko·cue로 갈림.
- **swap(21개)** — 21개 모두 `before[0]`·`before[2]`가 빈 문자열(문장 통째 고르기), `before[1]`이 오답 보기 안에 있음(21/21), 정답 하나. 이어 읽은 문법 21/21 통과. ko는 §4-3.
- **context(21개)** — `word`가 세 장면 `en`에 21/21(W14 0). 말투 모양 7 · 내용·무례 14(§4-2). word·ko 짝 어긋남: 7 calm `진정하다`(C6)·9 numb `무감각하게 하다`(C16). 새 장면 14개에 word가 들어 있는지 스크립트로 확인(14/14).
- **slider(21개)** — 성립 7 · 순서 깨짐 7 · 축 없음 7(§4-1). 정답 칸 지금 0:7·1:7·2:7 → 반영 뒤 0:4·1:10·2:7(W20 70% 기준 아래). 정답이 혼자 가장 긴 것 지금 4·가장 짧은 것 1·가운데/동률 16 → 반영 뒤 7·7·7. cue와 정답이 맞물리는지, 오답이 정답으로도 읽히는지 한 줄씩: 정답 둘은 없음(N6의 지금 [0]은 cue와 어긋남 — 환자가 이름·시각을 잊은 장면).
- **swap·context 위치 분포** — swap 정답 칸 0:7·1:7·2:7, context 어색 장면 0:7·1:7·2:7.
- **decoyChips × chips** — ① 정답 조각·decoy의 모든 순열에서 정답 철자를 다른 경로로 만드는 것 0. ② 정답과 다른 **맞는 철자**: `anaesthesia`(ana+es+the+sia — W3 ★). 그 밖에 만들어지는 실재 낱말(study·devise·resent·effect·reedy·backpack)은 정답과 다른 낱말이라 허용. ③ 금칙어·민감어 목록(비속어·성적·술·마약·장례·폭력·무기·종교·민족)과 1~3조각 결합 대조: `cur`·`stud`·`shaft`·`zion`(2)·`grave`·`ice`·`lit` → W14. `cow`·`sin`·`bush`·`crab`·`ax`(2)·`cuz`·`drank`·`brew`는 일상어라 둠.
- **cue** — 정답 영어 노출 0, 파생형 노출 0(검사기 경고 W13 0건). ko 되풀이 3(이 목록의 항목 W13). 사실이 틀린 cue: will(W1)·pressure(W6)·anesthesia(W3).
- **example ↔ 문장** — 194개 example을 문장과 대조: example 문장에 그 단어 태그가 없는 것 1(w-quick — W7). exKo가 그 문장 ko와 다른 것 0.
- **persona(정본 or.yaml 21개 전부)** — 환자 9(0·2·4·6·8·10·12·13·14), 보호자 7(1·3·5·7·9·11 부모, 15 딸·대리인), 동료 5(16·17·18·20 마취과 의사, 19 동료 간호사). 문장이 대화 상대를 그 앞에서 3인칭으로 부르는 곳: **17.2(KP, K2)**. 상대에게 명령하는 문장(상대 대사가 섞인 꼴): 16.4·18.4·20.4(S2·S5·S8). 뉘앙스의 성별·나이 어긋남: 5(he/his — 여자아이)·10(he — 여성 환자)·13(5세 — 7세) → N15·N16·N11.
- **약속·호칭 grep(문장·뉘앙스·order·example의 영어 전부)** — honey/sweetie/dear는 tagline 0의 `honey`(환자 대사)뿐, 가르치는 쪽에는 없음. `the whole time/way`·`right here`·`promise`·`never`·`always`가 걸린 줄을 모두 읽음: 문장 1.2·8.0·8.2·13.2(유지 — §9), 15.4(S4), 11.3(유지 — §6). 뉘앙스의 `promise`·`never`는 모두 오답 보기·어색 장면 쪽.
- **고친 뒤 확인(모의 반영)** — S1~S9·W1(+K1·K2 바꾸는 경우)을 얹어 돌림: 고아 단어 w-case·w-living·w-count·w-bag·w-hard(모두 word-remove로 적음), 상황마다 서로 다른 단어 8개 이상(최소 1·4가 8, 14는 9), 뉘앙스 `words`가 모두 그 상황 문장에 있음(slider 14에서 w-living을 빼면 V15 0), 바뀐 문장의 `words`가 모두 `word_appears` 통과. W17의 heart rate를 반영하면 swap 18 words에서 w-heart를 빼야 함.

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

KP en을 바꾸기로 하면 **정본 `server/content/nurse/topics/or.yaml`의 `keyPhrases`**(검사기 V4가 여기서 읽음)와 `in-or-preop-special-age.json`의 같은 문자열을 함께 바꿔야 한다. 바꾸면 그 문장의 chunks·ko·v46 필드(B), 그 문장을 example로 쓰는 단어의 example·exKo, 뉘앙스 example, order 줄이 따라 바뀐다(항목마다 적음). 대안 chunks는 모두 V5·V8·V9 함수로, words는 `word_appears`로, 상황당 단어 수·V15는 모의 반영으로 확인했다. 63개 KP를 스크립트로 모두 뽑아 한 줄씩 읽었다. **판정의 갈림 기준(동료 장면):** 정본 persona가 누구이고 tagline이 이미 그 일을 요청했는가 — 요청에 응한 준비·보고(16.1·18.0·20.0)는 or-emergency-open 꼴로 유지, 요청 없이 상대의 처치를 맡거나(16.0) 상대를 3인칭으로 부르면(17.2) 바꾸기.

**바꾸기 권고(2)**

- **K1 · 16.0** `I'll apply positive pressure and jaw thrust now.` · 문제: 상대(정본 persona David Cho)가 **마취과 의사**이고 그가 기도를 잡고 있는 장면에서 간호사가 양압 환기와 턱 밀어올리기를 '하겠다'고 함. tagline은 "deepen him and get me succinylcholine" — 간호사에게 기도 처치를 요청하지 않았다. 같은 상황 slider 16 why도 "양압 환기나 약 같은 처치는 마취과가… 간호사는 곁에서 돕는 역할"(오너 기준: 마취과 몫의 처치 → 돕기·요청 꼴로; core-safety-or "ask anesthesia to lower the oxygen") · 대안 `I'm ready to help with positive pressure and jaw thrust.` · chunks `["I'm ready", "to help", "with positive pressure", "and jaw thrust", "."]` · words `[w-ready, w-help, w-positive, w-pressure, w-jaw, w-thrust]` · ko `양압 환기와 턱 밀어올리기를 도울 준비가 됐어요.` · **권고: 바꾸기(중간)** · 연쇄: w-positive·w-jaw·w-thrust example·exKo를 새 16.0으로, w-apply는 14.2에만 남아 ko를 `적용되다`로 되돌림(W18), order 16 줄 3 `To buy time, I'll apply positive pressure and jaw thrust now.`과 order why는 새 16.0에 맞춰 B가 다시 씀(앞 줄과 이어지는 말로). seed brief `…기도 위기 대응을 지원하세요`·goals `…즉시 인지하고 지원한다`·`응급 기도 약물과 장비를 신속히 준비한다`는 이미 '지원' 꼴이라 그대로, tagline 그대로. 상황 16 단어 15(모의 반영). **or-induction-airway '후두경련 발생'의 KP `Applying positive pressure with a tight seal.`**은 상대 tagline이 "positive pressure and jaw thrust"라고 직접 요청하는 장면이라 조건이 다르다 — 그 주제에서는 이 결정을 그대로 옮기지 말고 요청 여부로 다시 판정하기를 권함.
- **K2 · 17.2** `I want anesthesia to weigh in on this plan.` · 문제: 상대(정본 persona Karen Willis)가 **마취과 의사**이고, tagline도 그가 먼저 위험 재논의를 꺼낸 장면 — 그 앞에서 '마취과'를 3인칭으로 부름(오너 기준) · 대안 `I want the whole team to weigh in on this plan.` · chunks `["I want", "the whole team", "to weigh in", "on this plan", "."]` · words `[w-team, w-plan]`(w-anesthesia는 다른 상황에 4번 남음) · ko `이 계획에 팀 전체의 의견을 듣고 싶어요.` · **권고: 바꾸기(중간)** · 연쇄: w-plan example·exKo, **slider 17 example·exKo(지금 17.2)**, order 17 줄 4 `I'd like anesthesia to weigh in on that plan.` → `I'd like the whole team to weigh in on that plan.`(B). seed brief·goals·tagline 그대로. 상황 17 단어 14.

**유지 권고(검토함)**

- **K3 · 16.1** `Succinylcholine is drawn up and ready.` · 문제(저작자 A·B): 마취과 몫과 겹침, 소아에서 쓰임 제한 · 판단: ① 상대 마취과 의사가 tagline에서 "get me succinylcholine now"라고 요청했고, 수동태라 누가 뽑았는지·누가 줄지를 정하지 않는다 — 준비됐다는 보고. 두 선례 중 or-emergency-open(`Uterotonics are drawn up and ready if we need them.`·`Crash cart is here and epinephrine is drawn.` — 위기 장면의 준비 보고, 유지)과 같은 꼴이고, or-tourniquet(`Anesthesia, do you need labs drawn or meds drawn up?` — 요청이 없는 장면이라 묻는 꼴로 바꿈)과는 조건이 다르다. ② '소아에서 제한'은 일상적 삽관에 대한 FDA 라벨의 박스 경고(진단 안 된 근육병의 고칼륨 심정지) 때문이고, 같은 라벨이 소아 사용을 '응급 삽관이나 후두경련처럼 즉시 기도를 확보해야 할 때'로 한정한다 — 바로 이 장면. ③ OR 전체에 같은 꼴의 KP가 이미 있음(or-latex-allergy `Epinephrine is drawn up and ready.` — tagline "get me epinephrine", or-induction-airway `Phenylephrine is drawn up and ready.`). **or-induction-airway '후두경련 발생'의 같은 문장도 tagline이 "draw up succinylcholine now"라 조건이 같아 이 결정을 그대로 쓸 수 있다** · 대안(오너가 바꾸겠다면 or-emergency-open 꼴) `Succinylcholine is drawn up and ready if you need it.` · chunks `["Succinylcholine", "is drawn up", "and ready", "if you need it", "."]` · **권고: 유지(중간)** · ko만 KO5(약). 바꾸면 연쇄: w-draw·w-ready exKo, order 16 줄 4(이미 `If that doesn't break the spasm, …`라 그대로 둬도 됨), or-induction-airway도 같이.
- **K4 · 1.0** `You can stay with him until he's asleep.` · **7.1** `You'll stay right beside him until he's asleep.` · 문제(저작자): 보호자 동반은 병원 방침·마취팀 계획에 따름 · 판단: PPIA를 허용하는 병원에서 대기실 간호사가 실제로 하는 안내이고, 상황 1 seed가 '동반 가능 여부를 안내'하는 장면이다. slider·swap 1이 경계로 삼는 것은 '수술 내내'이지 '잠들 때까지'가 아니다. 시간 약속(묶음 8 K3 `As soon as…`)이나 결과 보장과는 다르다 · **권고: 유지(약)**.
  - 유지할 때 고칠 것: slider 1 why 마지막 문장(N2 — 계획상 허용되면 '잠들 때까지'라고 안내할 수 있다), order 1 why `동반을 허락하고` → `동반을 안내하고`(허락하는 쪽은 마취팀, B). swap 1 정답·note는 그대로 맞음.
  - 바꿀 때: 1.0 `If anesthesia agrees, you can stay with him until he's asleep.` · chunks `["If anesthesia agrees", ",", "you can stay", "with him", "until he's asleep", "."]` · words `[w-anesthesia, w-stay, w-asleep]` · ko `마취팀이 괜찮다고 하면 잠들 때까지 아이 곁에 계셔도 돼요.` / 7.1 `If anesthesia agrees, you can stay right beside him until he's asleep.` · chunks `["If anesthesia agrees", ",", "you can stay", "right beside him", "until he's asleep", "."]` · words `[w-anesthesia, w-stay, w-beside, w-asleep]` · ko `마취팀이 괜찮다고 하면 잠들 때까지 바로 곁에 계실 수 있어요.` 연쇄: w-stay·w-asleep(1.0)·w-beside(7.1) example·exKo, order 1 줄 1·order 7 줄 2(B). seed 그대로.
- **K5 · 13.0** `The sleepy medicine works like a magic mask, no big needle.` · 문제(저작자): 마취 시작 방법은 마취과가 정하는데 바늘이 없다고 약속 · 판단: 정맥로가 없는 소아는 보통 마스크로 유도하고 정맥로는 잠든 뒤 잡으므로 깨어 있는 동안 '큰 바늘 없음'은 사실(묶음 8 K9 `The sleepy air … doesn't hurt at all` 유지와 같음). tagline이 "I don't want a big needle"이라 직접 답이기도 하다 · **권고: 유지(약)**.
  - 유지할 때 고칠 것: **slider 13**(N11 — 지금 why가 이 KP를 틀린 말로 만듦), ko 반말 KO1.
  - 바꿀 때: `The sleepy medicine works like a magic mask — you just breathe.` · chunks `["The sleepy medicine", "works like", "a magic mask", "—", "you just breathe", "."]` · words `[w-sleepy, w-medicine, w-magic, w-mask]` · ko `잠 오는 약은 마법 마스크 같은 거야. 그냥 숨만 쉬면 돼.` 연쇄: **w-needle 고아 → word-remove, slider 13 `words`에서 w-needle 빼기(V15)**, 상황 13 단어 10; w-sleepy·w-medicine·w-magic·w-mask example·exKo, order 13 줄 1(B); tagline의 바늘 질문에 직접 답하는 말이 사라지는 것은 감수.
- **K6 · 15.0** `As his proxy, you can consent on his behalf.` · 문제(저작자): 대리인 자격 판단처럼 들림 · 판단: 오너 선례 or-preop-verification `I'll need you to sign the consent on his behalf.`(유지)와 같은 꼴. 같은 상황에 자격 확인(15.2·15.3)과 외과의 설명(15.1)이 있다. 문제는 **order 15가 이 줄을 서류 확인보다 앞에 둔 것**(B) · **권고: 유지(약)**.
  - 유지할 때 고칠 것: order 15 줄 순서 — 권한 확인 → 서류 → 동의 가능 안내 → 외과의 설명 꼴로(B). B의 15.0 why에 '대리인 자격은 서류로, 환자가 결정할 수 없는지는 의사가 판단'을 담기.
  - 바꿀 때: `Once we confirm you're his proxy, you can consent on his behalf.` · chunks `["Once we confirm", "you're his proxy", ",", "you can consent", "on his behalf", "."]` · words `[w-confirm, w-proxy, w-consent, w-behalf]` · ko `대리인이신 게 확인되면 환자분을 대신해 동의하실 수 있어요.` 연쇄: w-proxy·w-consent·w-behalf example·exKo, order 15 줄 1(B). seed 그대로.
- **K7 · 15.2** `We need to move quickly, so let's confirm your authority.` · 응급의 급함을 정직하게 말하고 맞는 절차(권한 확인)로 이음 · **유지**.
- **K8 · 17.0** `His frailty markers put him at high risk today.` · 마취과 의사에게 사정 결과를 전하는 말(SBAR의 평가), 환자·가족에게 위험을 설명하는 말이 아님. 상대가 먼저 같은 걱정을 꺼냄 · **유지**.
- **K9 · 18.0** `I'll draw up a weight-based fluid bolus now.` · 상대 마취과 의사가 tagline에서 "let's bolus before we induce"라고 정함 — 오더에 따른 준비 · **유지**. (slider 18 example에서는 뺌 — N13, 그 slider의 정답은 '오더 없는 장면에서 보고하고 묻기')
- **K10 · 18.2** `Let's hold induction until his volume improves.` · 상대가 유도 시기를 정하는 마취과 의사 본인이고 그의 계획을 되받는 말 · **유지**.
- **K11 · 1.2** `We'll help him feel safe the whole time.` · `We`는 수술팀, 결과가 아니라 노력 · **유지**.
- **K12 · 13.2** `You're being so brave — I'll be right here with you.` · 수술실 순회간호사는 유도까지 곁에 있음(묶음 8 K10과 같음) · **유지**.
- **K13 · 9.1** `You can hold her and help keep her calm.` · 소아 정맥로 때 보호자가 안는 '편안한 자세'는 권장 방법 · **유지**.
- **K14 · 13.1** `You'll take a nap and wake up when it's all done.` · 소아 마취 설명에서 '보통 잠과 다른 특별한 잠'이라고 하라는 권고가 있지만(밤잠을 무서워할까 봐) 안전·사실 문제는 아님 · **유지(약)**, ko만 KO2.
- **K15 · 8.0** `I've got the side rails up and I'm right here with you.` · 이송 중 들것 난간을 올리는 것은 표준 낙상 예방, 곁에 있는 것은 이송 동안 지킬 수 있음 · **유지**.
- **K16 · 20.0·20.1·20.2** · 상대 마취과 의사가 tagline에서 보온기 온도 올리기·감싸기를 요청, `Let's … warmed fluids and gases`는 결정권자에게 하는 제안, `every few minutes`는 지킬 수 있는 감시 간격 · **유지**. 20.0 ko만 KO3.
- **K17 · 19.1·19.2** · 불안정한 환자의 새 활력징후·심전도는 간호 프로토콜, 호출은 동료가 요청한 일 · **유지**.
- **K18 · 17.1** `Let's page the surgeon to reassess before induction.` · 연결·요청 꼴 · **en 유지**, ko만 KO4.
- **K19 · 14.2** `The team will discuss how this applies during surgery.` · required reconsideration · **유지**.
- **K20 · 9.0** `We'll use numbing cream before the IV.` · 계획을 알리는 말(크림이 듣는 시간은 S1) · **유지**.
- **K21 · 18.1** `His heart rate and cap refill say he's dry.` · 마취과 의사에게 하는 사정 보고(진단을 내리는 말이 아니라 근거를 대는 말), `dry`는 의료진끼리 통하는 말이고 상대 tagline도 같은 판단 · **유지**. (W17 heart rate를 반영하면 words만 바뀜)
- 그 밖에 읽고 유지: 0.0·0.1·0.2, 1.1, 2.0·2.1·2.2, 3.0·3.1·3.2, 4.0·4.1·4.2, 5.0·5.1·5.2, 6.0·6.1·6.2(약은 표시해 전달 — 오너 기준에 맞음), 7.0·7.2, 8.1·8.2, 9.2, 10.0·10.1·10.2, 11.0·11.1·11.2(최근 감염이 마취 안전에 영향 — 사실), 12.0·12.1·12.2, 14.0·14.1, 15.1(집도의 연결 — 오너 기준 그대로), 16.2, 19.0.

**KP chunks 구 경계(보고만 — 대안은 V8 조각 수를 지킴, 모두 함수로 확인)**
- 1.1 `I'll walk you / through what / to expect`(walk you through·what to expect를 끊음) → `["I'll", "walk you through", "what to expect", "in the room", "."]`
- 2.0 `for any fragile / or bruised areas` → `["I'm checking", "your skin", "for", "any fragile or bruised areas", "."]`
- 5.1 `Clear liquids / and solids have`(주어 명사구를 끊고 동사에 붙임) → `["Clear liquids and solids", "have", "different cutoff times", "."]`
- 6.0 `Let's go / through each / medication`(go through·each medication) → `["Let's", "go through", "each medication", "one at a time", "."]`
- 6.2 `any that could / interact` → `["I'll flag", "any", "that could interact", "with anesthesia", "."]`
- 7.0 `his favorite / toy` → `["We", "can bring", "his favorite toy", "into the room", "."]`
- 7.1 `You'll stay right / beside him`(right beside를 끊음) → `["You'll stay", "right beside him", "until he's asleep", "."]`
- 7.2 `a calm / , / safe game` → `["Let's make this", "feel like", "a calm, safe game", "for him", "."]`
- 10.1 `the risk / of delirium` → `["We'll", "take steps", "to lower", "the risk of delirium", "."]`
- 10.2 `nearby helps`(부사와 동사를 한 조각으로) → `["Keeping", "your glasses and hearing aids", "nearby", "helps", "."]`
- 13.1 `when it's / all done` → `["You'll take a nap", "and wake up", "when", "it's all done", "."]`
- 14.0 `about your / living will`(한정사를 명사에서 뗌) → `["Thank you", "for telling me", "about", "your living will", "."]`
- 14.1 `are on / the record` → `["Let's make sure", "your wishes", "are", "on the record", "for today", "."]`
- 16.1 `Succinylcholine is / drawn up`(조동사를 주어에 붙임) → `["Succinylcholine", "is drawn up", "and ready", "."]`
- 16.2 `the difficult airway / cart` → `["I'm calling", "for backup", "and", "the difficult airway cart", "."]`
- 17.2 `on this / plan`(K2를 바꾸면 해당 없음) → `["I want", "anesthesia", "to weigh in", "on this plan", "."]`
- 18.2 `until his volume / improves` → `["Let's hold", "induction", "until", "his volume improves", "."]`
- 19.1 `a fresh set / of vitals` → `["I'm getting", "a fresh set of vitals", "and", "an EKG", "."]`
- 20.0 `the room and warmer / temperature now` → `["I'm raising", "the room and warmer temperature", "now", "."]`
- 20.1 `warmed fluids / and gases`(warmed가 둘 다 꾸밈) → `["Let's", "wrap her", "and use", "warmed fluids and gases", "."]`

---

## 10. B에게 넘길 것(참고)

- **문장이 바뀌어 v46 필드(tag·icon·why·decoy·distractorsKo 둘·blank)를 새로 쓸 곳:** 9.3(S1)·16.4(S2)·3.4(S3)·15.4(S4)·18.4(S5)·12.4(S6)·17.3(S7)·20.4(S8)·10.4(S9). KP를 바꾸기로 하면 16.0(K1)·17.2(K2), 갈래에 따라 1.0·7.1(K4)·13.0(K5)·15.0(K6)·16.1(K3)도.
- **문장 ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳:** 13.0(KO1)·13.1(KO2)·20.0(KO3)·17.1(KO4)·16.1(KO5)·7.3(KO6).
- **chunks만 바뀌는 곳(decoy가 새 청크와 같지 않은지만):** 0.4·0.5·1.3·1.4·2.3·3.3·7.3·9.4·11.4·20.3(S10).
- **order(이 검토 범위 밖, 같은 문제가 있는 줄):**
  - 16 줄 3 `To buy time, I'll apply positive pressure and jaw thrust now.` — K1을 따름. order 16 why `…수치가 떨어진다고 알리며 투여를 지시해요`는 줄 내용(보고·호출·처치·준비)과 맞지 않고 간호사가 투여를 지시한다는 말이 됨.
  - 18 줄 4 `Once he's bolused, recheck his vitals right away.` — S5와 같은 문제(마취과 의사에게 지시). order why `…다시 확인하라고 해요`도.
  - 17 줄 2(S7)·줄 4 `I'd like anesthesia to weigh in on that plan.`(K2).
  - 15 줄 1 `As his proxy, you can consent on his behalf.`가 권한·서류 확인(줄 2·3)보다 앞 — 확인 뒤로(K6). order why `대리 동의가 가능하다고 알리고`도.
  - 9 줄 2 `The cream needs a few minutes to start working.`(S1 — 사실 오류, 같은 문장).
  - 12 줄 4 `…throughout the case.`(S6) · 10 줄 4(S9) · 20 줄 2 ko `병실과`(KO3).
  - 1 why `동반을 허락하고`(K4 — 허락하는 쪽은 마취팀) · 7 줄 2(K4를 바꾸면).
- B 메모의 16.1·16.4 판단은 이 검토 §6과 같음(K3 유지·S2 바꾸기).

---

## 11. 종합

수술 전 노인·소아 준비의 큰 틀(청력 저하 환자와 마주 보고 천천히 말하기, 체중으로 재서 확인, 금식 사실을 마취팀에 정확히 전하기, 항응고제 중단은 의사 결정, 섬망 신호 즉시 보고, 보온, DNR 재논의, 대리 동의는 외과의 설명 뒤, 위기 때 알리고 도움 부르기)과 위치 분포는 맞게 가르친다. 다만 **마취과 의사에게 근이완제 투여와 '세게' 백 환기를 지시하는 16.4, 마취 크림이 '몇 분'이면 듣는다는 9.3, 맞는 철자 `anaesthesia`가 조립되는 decoy, will을 사전의료지시서로 가르치는 카드, 정답이 둘인 `gingerly`, 축이 없거나 순서가 깨진 slider 14개(그중 KP 13.0과 정면 충돌하는 slider 13, 정답과 반대 행동을 예문으로 든 slider 18), 무례·협박·예후 단정을 '말투' 문제로 가르치는 context 14개, 성별·나이가 persona와 어긋난 뉘앙스 3상황, 마취과 의사에게 지시하는 18.4·20.4**를 고쳐야 한다. ★와 [안전]·[범위]·[사실]·[약속] 항목을 고친 뒤 다시 검사를 통과하면 내보내도 된다. KP는 2건(16.0·17.2) 바꾸기 권고, 나머지는 유지 권고 — 오너 결정.

**개수:** 고칠 것 **72건** = 단어 19(W1~W19) · 뉘앙스 20(N1~N20) · context 17(C1~C17) · 문장 10(S1~S10 — S10은 10문장) · 문장 ko 6(KO1~KO6). 그중 **★ 19건**(W1·W2·W3 · N1~N14 · S1·S2). **안전·범위·사실·약속 13건:** [안전·범위] S2 1 · [범위] S5·S6·S8·C12 4 · [사실] W1·W12·N11·S1·S3·KO3 6 · [약속] S4·C17 2. (약)·(권장)·(조건) 표시 26건(W8~W17·W18·W19 · N18~N20 · C15~C17 · S6~S10 · KO4~KO6). 이와 별도로 **KP 사용자 결정 21건**(바꾸기 2: K1 중간·K2 중간 · 유지 19: K3 중간, K4·K5·K6·K14 약, 나머지 유지 — 63개 KP 모두 K 줄이나 '그 밖에 읽고 유지'에 있음), KP chunks 보고 20건, context 일반어 word 1건(권고 유지). **or-induction-airway로 넘어가는 결정:** 같은 KP `Succinylcholine is drawn up and ready.`는 그 주제도 tagline이 약을 요청하는 장면이라 K3(유지)을 그대로 쓸 수 있고, 그 주제의 `Applying positive pressure with a tight seal.`은 상대가 직접 요청하는 장면이라 K1과 따로 판정.
