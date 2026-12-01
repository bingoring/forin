# core-handoff-or — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `core-handoff-or.yaml`(A·B 합본, 검사 통과). 단어 179(base 196: 17개 삭제), 상황 21(문장 105, KP 63), 뉘앙스 63(slider 21 · context 21 · swap 21 · pair 0 · reel 0). 변경 목록 49건.
대상 파일은 수정하지 않았다. 표와 검사 스크립트: `_reviewA_core-handoff-or_dump.py`·`_reviewA_core-handoff-or_checks.py`(검사기 함수는 이 worktree의 `verify_lesson_content.py`에서 불러옴), 덤프 `_reviewA_core-handoff-or_{words,sents,nuance,order,diff}.txt`.

표시: **[안전]** = 학습자가 그대로 따라 하면 실무에서 문제가 되는 것. **[범위]** = 간호사가 다른 역할의 몫(오더·처치 결정)을 스스로 정하는 말. **[사실]** = 미국 병원 관행·용어와 다름.
**★** = 꼭 바꿀 것. 문장 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓰고**, 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`, order 줄도 맞춘다(항목마다 적음). 문장 `ko`만 고치면 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓴다.

**미국 수술 전후 인계 관행(판정 기준):** 인계는 구조화(SBAR·I-PASS)하고, 받는 사람이 되읽어(read-back) 확인하며, 질문할 기회를 준다. 환자 식별은 두 가지(이름+생년월일, Joint Commission NPSG.01.01.01). 부위·동의서·일정표가 어긋나면 멈추고 확인한다(Universal Protocol). 승압제 조절은 오더된 목표·지침 안에서 간호사가 하고, 목표 자체는 처방자가 정한다. 응급 이송 때는 핵심 항목을 먼저 넘기고 나머지는 도착 뒤 침상에서 마저 넘긴다. 약물 용량은 단위와 함께 말한다(ISMP). 인계 누락 사고는 환자 처치가 먼저, 그다음 보고. 합병증의 환자·보호자 설명은 집도의 몫.

**문장 판정 기준(지난 오너 결정과 같음):** 간호사가 처방자 몫(목표·오더·약 조절 결정)을 스스로 정하는 말은 요청·오더에 따르는 꼴로, 사실이 아닌 절대 규칙은 조건을 넣어, 지킬 수 없는 약속·시간 약속은 바꾼다. 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않는다. 표현만 어색하고 안전·사실 문제가 없으면 **유지**.

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 2 | 소리·철자가 닮은 말을 고른 것은 좋다. 그러나 **품사가 다른 오답이 66단어**(정답 동사·형용사에 명사 오답이 대부분 — §7 표), **정답으로도 맞는 오답 1개**(recur ↔ `return`), 기관·뜻에 따라 맞을 수 있는 것 2개(type and screen ↔ `type and hold`, minimal ↔ `marginal`), 술 관련 `hangover` |
| 2 distractorsKo·다른 뜻 | 3 | 길이 위반 0. 정답과 겹치는 오답 4개(sign `증상`, unstable `위독한`, section `단계`, fill `막다`), 두 오답이 같은 뜻이라 정답이 드러나는 것 6개, 약어 단어의 ko만 괄호 약어를 달아 듣고 고를 때 글자로 맞히는 것 3개(SBAR·NPO·PACU) |
| 3 cue | 4 | 정답 노출 0. ko를 되풀이한 cue 12개, w-site cue의 "좌우"가 오답 `side`에 맞음, w-line cue가 태그를 뺀 '전화 연결' 뜻을 아직 말함 |
| 4 chips·decoyChips | 4 | 자르기는 대부분 음절·형태소. 형태소를 어긴 것 10개(`thr/ough`·`spon/ge`·`es/ti/ma/ted`·`un/ex/pec/ted`·`rec/ord` 등, 약어 `SB/AR`·`PA/CU`만 쪼개고 NPO·ICU·BP는 통째) → W19. decoy로 정답을 다른 경로로 만드는 조합 0(스크립트). 화면에 나오는 조각 중 `pot`(마약 속어)·`prat`(욕)·`bar`(술집)·`fat`(약), 대문자 `True`. 조각 하나짜리 단어의 decoy(`keg`·`ape`·`hung`)는 앱이 조각 맞추기를 건너뛰어 화면에 안 나옴 |
| 5 뉘앙스 사실 | 4 | 대체로 맞음. slider 3 why "부위 확인은 가볍게만", slider 5 정답 "다른 무엇보다 먼저 기록"(환자 처치보다 앞섬), context 10 장면(카드는 기록에)과 fix(환자가 카드를 받음)가 어긋남 |
| 6 뉘앙스 설계 | 2 | **swap `ko` 21개 모두 정답이 아니라 바꾸기 전 틀린 문장의 뜻** — 화면이 "{ko} — 라고 전해야 해요"로 그려 틀린 말을 하라고 가르침. slider 4개(15·16·19·20)는 가운데 보기도 정답으로 읽히고, slider 7은 축이 없음. context 21개 모두 word가 세 장면에 있고 어색한 장면 위치 7·7·7로 고르나, 18은 어색한 장면이 뜻까지 바뀜. 정답 칸 분포는 slider·swap·context 모두 7·7·7 |
| 7 결정 11 | 3 | 변경 49건(삭제 17·ko 5·문장 태그 27)은 타당. 놓친 것: w-line ko를 바꾸고 example은 옛 '말을 맞추다' 문장, w-response ko `대응`(18.1의 response는 환자의 반응 — 문장 ko도 오역), w-bleeding 헤드워드 bleed(문장은 명사), w-report·w-mark 명·동, KP ko 오역 2(7.1 `예상 출혈량`, 0.0 `돌아오기 전에`), 6.3 "line up our stories"(입 맞추기 어감), 0.4 식별자 하나 |

---

## 2. 사실 오류·심각한 문제

1. **★ swap `ko` 21개 전부 틀린 문장의 뜻** — `ko`는 "바꾼 뒤 문장의 한국어 뜻"이고 화면이 뒤에 "— 라고 전해야 해요"를 붙인다(`mobile/src/components/lesson/SentSwap.tsx` 95행, `sent.swapKo`). 그런데 21개 모두 `before[1]`(오답 문장)의 번역이다. 화면에는 "먼저 보고하고 환자는 기다리게 해요 — 라고 전해야 해요"(19), "라벨이 거의 맞으니 그냥 보내세요 — 라고 전해야 해요"(11), "아마 괜찮을 테니 일단 진행하고 나중에 물어봐요 — 라고 전해야 해요"(13)처럼 **위험한 행동을 하라는 말**이 나온다. 형제 주제(core-safety-or·core-language-or)는 모두 정답의 뜻. → §4-3 SW1(21개 새 ko).
2. **★ [사실] 18.1 KP ko·w-response ko** — `Here's what we did and the response.`의 response는 처치에 대한 **환자의 반응**인데 문장 ko `저희가 한 일과 그 대응이에요`, 단어 ko `대응`(우리의 조치). → KO1·W2.
3. **★ 6.3 `Let's line up our stories before we go back.`** — "line up / get our stories straight"는 말을 미리 짜 맞춘다(입을 맞춘다)는 어감. 마취팀과 인계 정보를 맞추는 장면에 맞지 않고, ko `돌아가기 전에`도 오역(go back = 수술실로 들어감). → S1.
4. **★ w-line** — ko를 `라인(줄)`으로 바꿨는데 example·exKo는 그대로 `Let's line up our stories…`(이제 w-line을 태그하지 않는 문장, 다른 뜻). → W1.
5. **★ 정답이 둘인 단어 오답** — recur ↔ `return`(`signs it returns` 그대로 맞음, cue "다시 생기는 일"에도 맞음). → W3.
6. **[사실] 0.4 `I have her name confirmed against the chart.`** — 식별자를 이름 하나만 확인했다고 가르침(두 가지 식별자). w-chart의 example. → S2.
7. **[안전](약) 15.4 `Just confirm the critical drips, skip the rest for now.`** — 위기 인계에서 "나머지는 건너뛰자". 나머지는 도착 뒤 침상에서 넘긴다는 말이어야 함(저작자 지적 동의). → S3.
8. **[범위](약) 16.3 `Keep titrating the pressor until her pressure's stable.`** — 조절 목표를 간호사가 "안정될 때까지"로 정함. 목표는 오더(같은 상황 context 16 기록 장면 `per ordered blood pressure goal`과도 어긋남). → S4.
9. **[사실] KP ko 오역** — 7.1 `예상 출혈량`(estimated = 추정, w-estimated ko `추정된`과도 다름), 0.0 `돌아오기 전에`(comes back = 수술실로 들어옴). → KO2·KO3.
10. **[안전](약) KP 20.1 `Epi drip at ten, read that back to me.`** — 정확히 되읽게 하는 것이 목적인 문장에서 용량 단위가 없다. → §9 K1(사용자 결정).

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| W1 ★ | w-line `example`·`exKo`·`cue` | ko를 `라인(줄)`으로 바꿨는데 example은 그대로 6.3 `Let's line up our stories…`(이제 w-line을 태그하지 않고 뜻도 '맞추다'). cue의 "전화로 연결된 통로"도 태그를 뺀 12.0 `on the line` 뜻 | example `Here are her lines, drains, and activity orders.` · exKo `라인, 배액관, 활동 지시사항이에요.`(8.2) · cue `몸에 연결된 정맥 줄이나 모니터 선 — 인계 때 하나씩 짚어 넘기고 함부로 빼지 않는 것`. changes의 w-line `fields`에 `example` 추가 |
| W2 ★ [사실] | w-response `ko` 대응 | 18.1 `what we did and the response`의 response는 처치에 대한 **환자의 반응**. '대응'은 우리의 조치라 뜻이 반대쪽(KO1과 함께) | ko `치료 반응`(distractorsKo `[원인, 위험]` 그대로 — 4:2자, 3자 이내) · cue `처치를 한 뒤 환자 몸에 나타난 변화 — 합병증 인계에서 '무엇을 했는지' 다음에 붙여 말한다` · exKo는 KO1의 새 ko. w-reaction(`반응`)과는 서로 오답이 아니라 둘 다 둠. changes `{kind: word, id: w-response, fields: [ko]}` |
| W3 ★ | w-recur `distractorsEn` `return` | `Watch closely for signs it returns`가 그대로 맞고 cue "한 번 잡힌 문제가 다시 생기는 일"에도 맞음 → 정답 둘 | `[occur, incur]` |
| W4 (결정 11 헤드워드, A 메모 동의) | w-bleeding en `bleed`(ko 출혈되다) | 태그한 두 문장(18.0·18.3)과 context 18 word가 모두 명사 `bleeding`. 동사 카드는 문장과 다름 | en `bleeding` · ipa `/ˈbliːdɪŋ/` · ko `출혈` · chips `[[bleed, ing]]` · decoyChips `[blend, ink]` · distractorsEn `[breeding, blending]` · distractorsKo `[응고, 부종]` · cue `혈관에서 피가 새어 나오는 일을 가리키는 명사 — 수술 중 합병증으로 인계에 자주 나온다` · example 그대로(exKo는 KO5). 검사기 `word_appears`가 두 문장을 잡음(확인). changes `{kind: word, id: w-bleeding, fields: [en, ko, ipa]}` |
| W5 (약~중) | w-typescreen `distractorsEn` `type and hold` | 기관에 따라 type and screen과 거의 같은 뜻(혈액은행이 검체를 받아 혈액형을 보고 보관)으로 쓰기도 함 — 기관마다 다르고 이 검토에서 문헌으로 확인하지는 않음. 정답으로도 읽힐 여지가 있어 피하는 것이 안전 | `[type and cross, direct Coombs]`(같은 혈액은행 검사지만 다른 것, 길이 통과) |
| W6 (약) | w-minimal `distractorsEn` `marginal` | marginal도 '미미한, 아주 적은' — `blood loss was marginal`이 뜻으로 거의 맞음 | `[maximal, medial]` |
| W7 | w-site `cue` | "좌우를 틀리지 않으려 펜으로 표시해 두는 곳" — 오답 `side`(쪽)에 그대로 맞음 | `수술을 할 몸의 자리 — 펜으로 표시해 두고 동의서·일정표와 맞춰 보는 곳` |
| W8 (약) | 정답과 겹치는 distractorsKo | sign `증상`(재발 '증상'도 흔한 번역) · unstable `위독한`(불안정 환자와 거의 같은 말) · section `단계`(이 상황 goal이 "SBAR 네 단계") · fill `막다`('빈틈을 막다' = 채우다) | sign `[원인, 결과]` · unstable `[탈수된, 안정된]` · section `[쪽수, 서명란]` · fill `[비우다, 섞다]` |
| W9 (약) | 두 오답이 같은 뜻인 distractorsKo | 하나만 다른 뜻이라 듣지 않고 정답이 보임: expand `간단히 줄이다·요약해 말하다` · include `제외하다·삭제하다` · secure `해제하다·제거하다` · conflict `부합하다·동의하다` · recur `호전되다·사라지다` · manage `방치하다·포기하다` | expand `[간단히 줄이다, 다시 읽어 주다]` · include `[제외하다, 요약하다]` · secure `[해제하다, 교체하다]` · conflict `[부합하다, 반복하다]` · recur `[호전되다, 전이되다]` · manage `[방치하다, 이송하다]`(모두 길이 통과) |
| W10 (약) | 약어 단어 ko의 괄호 | 정답 ko에만 영어 약어가 붙어 듣고 뜻 고르기에서 글자로 맞힘: SBAR `인계 형식(SBAR)` ↔ 오답 괄호 없음, NPO `금식(NPO)` ↔ 없음, PACU `회복실(PACU)` ↔ 없음. ICU 오답 `수술 전 대기실(PRE)`의 PRE는 없는 약어 | SBAR `[경과 기록(SOAP), 필요시 처방(PRN)]` · NPO `[필요시 투여(PRN), 비위관 삽입(NGT)]` · PACU `[수술실(OR), 외래(OPD)]` · ICU `[수술실(OR), 응급실(ER)]`(모두 길이 통과. ICU 주제 core-handoff-icu의 `SBAR(인계 형식)`↔`SOAP(경과 기록)`과 같은 꼴) |
| W11 (약, 결정 11 ko) | 같은 ko — 저작자가 pass·tell·item에 쓴 기준을 마저 | w-receive `받다` ↔ w-take `(인계를) 받다`, w-log `기록하다` ↔ w-chart `차트(기록하다)` | take ko `(인계를) 맡다`(14.2·14.4 `take the routine transfer`에도 맞음, distractorsKo 그대로) · log ko `장부에 적다`(distractorsKo 그대로 — 5:4자) + cue `검체가 어디로 언제 나갔는지 목록에 한 줄씩 남겨 추적하게 하는 일`(옛 cue에 '장부에'가 있어 바꿈). changes `fields: [ko]`. **info·information(정보), bp·pressure(혈압), med·drug(약(물)·약물), discrepancy·mismatch(불일치·불일치하다)는 유지** — 같은 말의 줄임·구어이거나 품사가 달라 같은 ko가 맞고, 서로의 오답으로 쓰이지 않음(A 메모 판정은 §6) |
| W12 (결정 11 ko) | w-report `ko` 인계 보고 | 19.1 `then report it`·19.4 `I'll report this`는 사건 보고(동사). 카드 ko가 두 문장과 다름 | ko `보고(하다)`(distractorsKo 그대로 — 6:4자) · cue `환자 상태나 일어난 일을 맡은 사람에게 알리는 일 — 인계 한 건을 가리키기도 하고 사건을 알릴 때도 쓴다`. context 5의 `ko: 인계 보고`는 그 장면 뜻이라 그대로. changes `fields: [ko]` |
| W13 (약, 결정 11 ko) | w-mark `ko` 표시하다 | 3.1 `the mark`는 명사, 3.4 `marking`도 명사 | ko `표시(하다)`(distractorsKo 그대로 — 6:3·4자, 3자 이내). changes `fields: [ko]` |
| W14 (권장, 결정 11 헤드워드) | w-file `file`(ko (기록에) 등록되다) | 유일한 문장 4.2가 `on file`이고 ko도 구의 뜻. core-safety-or W20(out loud·speak up)과 같은 이유 | en `on file` · ipa `/ɑn ˈfaɪl/` · ko `기록에 올라 있는` · chips `[["on"], [file]]`(따옴표 없는 `on`은 불리언 — V11) · decoyChips `[in, fill]` · distractorsEn `["on hold", "on call"]` · distractorsKo `[기록에서 빠진, 결과를 기다리는]` · cue `검사나 서류가 기록 시스템에 들어가 있어 바로 찾아볼 수 있는 상태를 말하는 전치사구`. example 그대로. `word_appears` 확인. changes `fields: [en, ko, ipa]` |
| W15 (권장, 결정 11 헤드워드) | w-sure `sure`(ko 확실한) | 태그한 세 문장(0.2·2.3·11.4) 모두 `make sure`이고 형용사 '확실한'으로는 쓰이지 않음 | en `make sure` · ipa `/meɪk ʃʊr/` · ko `확실히 하다` · chips `[[make], [sure]]` · decoyChips `[made, shore]` · distractorsEn `[make sense, make way]` · distractorsKo `[짐작하다, 미루다]` · cue `내가 잘못 알아듣지 않았는지, 두 가지가 서로 맞는지 분명히 해 두려 할 때 쓰는 동사구`. example 그대로. `word_appears` 확인. changes `fields: [en, ko, ipa]` |
| W16 (약) | cue가 ko를 되풀이(스크립트로 뽑은 31개 중 뜻풀이가 ko 낱말에 기댄 12개) | tell(알려 주는) · pass(넘기는) · access(확보·정맥) · secure(확보해 둔) · hang(걸어) · unit(단위) · sponge(거즈) · rest(나머지) · schedule(일정표) · issue(문제) · repeat(다시 말하게) · until(때까지) | tell `들은 내용이나 알아야 할 것을 상대에게 말로 전하는 동사 — 인계에서 누가 무엇을 말했는지 짚을 때도 쓴다` · pass `들은 정보를 다음 담당자에게 그대로 전해 주는 일 — 합병증이 있었다면 꼭 이렇게 한다` · access `약과 수액이 들어갈 수 있게 미리 잡아 둔 혈관 통로 — 마취 전에 기도와 함께 짚는다` · secure `기도나 라인이 빠지거나 움직이지 않게 단단히 해 둔 상태 — 응급 이송 전에 짚는다` · hang `수혈 팩이나 수액 백을 폴대에 매달아 들어가게 하는 일` · unit `혈액 한 팩을 셀 때 숫자 뒤에 붙는 말 — 수혈을 몇 개 했는지 말할 때` · sponge `수술 중 피와 체액을 닦고 막는 흡수성 천 — 몸속에 남지 않도록 수를 센다` · rest `중요한 것을 먼저 다루고 남은 것들 전부 — 이송 뒤 침상에서 이어서 넘긴다` · schedule `오늘 어떤 수술을 어느 쪽에 할지 적어 둔 수술실 목록 — 동의서·표시와 맞춰 본다` · issue `따로 챙겨야 할 거리가 있는지 말할 때 쓰는 말 — 알레르기가 없을 때도 'no ○○'로 쓴다` · repeat `환자가 들은 내용을 자기 입으로 되풀이하게 해서 이해했는지 보는 일` · until `어떤 일이 끝나야 다음으로 넘어간다고 할 때 붙이는 말 — 확인 전에는 진행하지 않는다는 뜻으로 쓴다` |
| W17 (약) | decoyChips(화면에 나오는 것) | w-postop `pot`(대마 속어) · w-interpreter `prat`(영국 속어 '멍청이·엉덩이') · w-number `bar`(술집 — core-safety-or W19와 같음) · w-manufacturer `fat`(몸 비하로 읽힐 수 있음, 약) · w-future `True`(대문자 — 조각 중 혼자 대문자라 눈에 띔) | postop `[pre-, up]` · interpreter `[en, prit]` · number `[nam, bur]` · manufacturer `[men, fit]` · future `[fa, tour]` |
| W18 | distractorsEn 품사·술 | §7 표의 66단어(품사가 다른 오답), w-handoff `hangover`(숙취 — 술) | §7 표의 대안(모두 길이 통과 확인 — `_reviewA_core-handoff-or_proposals.json`). handoff `[handout, standoff]`(`handover`는 handoff의 동의어라 안 됨) |
| W19 (약) | chips 자르기(형태소) | 음절도 형태소도 아닌 자리에서 자름: through `thr/ough`·sponge `spon/ge`(한 음절 낱말) · estimated `es/ti/ma/ted`·unexpected `un/ex/pec/ted`(-ed를 `ted`로) · record `rec/ord`·reconcile `rec/on/cile`·recommendation `rec/om/mend/ation`(접두사 re-를 `rec`로) · coags `co/ags` · 약어 SBAR `SB/AR`·PACU `PA/CU`만 쪼개고 같은 주제의 NPO·ICU·BP는 통째 | through `[[through]]` · sponge `[[sponge]]`(조각 하나 — 앱이 조각 맞추기를 건너뜀) · estimated `[[es, ti, mat, ed]]` · unexpected `[[un, ex, pect, ed]]` · record `[[re, cord]]` + decoyChips `[wreck, curd]`(지금 decoy `cord`가 새 정답 조각과 같아짐) · reconcile `[[re, con, cile]]` · recommendation `[[re, com, mend, ation]]` · coags `[[coag, s]]` · SBAR `[[SBAR]]`·PACU `[[PACU]]`. 나머지 decoyChips는 새 조각과 겹치지 않음 |

---

## 4. 고칠 것 — 뉘앙스

### 4-1. slider·swap(ko 말고)

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| N1 (약) [사실] | 상황 3 slider why | "서류와 표시가 모두 일치할 때는 **가볍게 확인만** 해요" — 수술 부위 확인(Universal Protocol)을 가볍게 해도 된다고 읽힘 | why `서류·표시·일정표가 모두 일치하면 셋을 소리 내어 맞춰 보는 것으로 확인이 끝나요. 확인을 줄이라는 게 아니라, 불일치가 없는데 문서를 줄마다 다시 보라거나 아무도 못 움직이게 하는 말이 과한 거예요.` |
| N2 (약) [사실] | 상황 5 slider 정답 [2] `Chart it right now, before anything else.` | "다른 무엇보다 먼저" — 환자 처치보다 기록을 앞세우는 말 | scale[2]·example `Please chart it now, while it's fresh.`(answerAt 2 그대로, 길이는 가운데가 됨) · exKo `기억이 생생할 때 지금 기록해 주세요.` · why `구두 인계는 적어 두지 않으면 사라져요. 기록이 비어 있으면 기억이 생생할 때 바로 남기자고 분명히 말해요. 여유 있을 때 하라는 말은 기록을 미루게 해요.` |
| N3 (약) | 상황 7 slider | [0] `Almost no blood loss, forget about it.`와 [2] `absolutely zero`가 둘 다 줄여 말하는 쪽이라 약함→강함 축이 없음 | [0] `There was a little blood loss, I think.`(흐림 → 추정 → 단정) · why `출혈량은 정확히 재지 못하니 estimated를 붙이고 정도를 minimal로 말해요. '그런 것 같다'고 흐리면 받는 사람이 믿을 수 없고, 전혀 없었다고 단정하면 재지 않은 것을 확실하다고 말하는 거예요.` |
| N4 | 상황 15 slider [1] `Read back the critical items only, please.` | KP 15.2에 please만 붙인 말 — 응급 이송에서도 맞는 말이라 정답 둘(why의 "돌려 말하면"에 해당하지 않음) | [1] `Could you read back the main items when you're ready?`(미루는 말) |
| N5 (약) | 상황 16 slider [1] `Please avoid disconnecting any lines.` | 정중하지만 분명한 금지 — 간호사가 이것도 맞다고 할 말 | [1] `Try not to bump the lines if you can.` |
| N6 (약) | 상황 19 slider [1] `Please watch her closely for a reaction.` | 정답 [2]와 "right now"만 다름 — 정답으로도 읽힘 | [1] `Please check her for a reaction in a bit.`(미루는 말) |
| N7 (약) | 상황 20 slider [1] `Say each number back to me before I confirm it.` | 문장 20.3 그대로이고 차분한 말이라 cue("calm, non-urgent")에도 맞음 | [1] `Read every number back to me, word for word, right now.` |
| N8 (약) | 상황 9 swap 보기 `That's the surgeon's business, not mine to hand off.` | 대화 상대가 집도의(persona Robert Shaw)인데 그 앞에서 "the surgeon"이라 부름 | 보기·`before[1]`·notes 키 `That's your business, not mine to hand off.`(note 내용 그대로) |

(보고만) slider 12 [1] `Ask her to confirm the surgery and site.`는 KP 12.1이지만 cue("a simple yes could be misleading")가 teach-back 쪽을 가려 정답 하나 — 유지. slider 정답이 혼자 가장 긴 것 11/21(N2 반영 뒤 10/21) — 우연(1/3)보다 조금 높으나 길이만으로 맞힐 수 없음.

### 4-2. context — 핸드오프 모양(v46 7번)

21개 모두 `word`가 세 장면 `en`에 있다(16 `titrate`는 `titrating` 활용형이라 스크립트의 글자 일치만 False — 누락 아님). 어색한 장면은 19개가 환자·보호자, 2개(18·20)가 같은 동료에게 장면에 안 맞는 말투. 위치 0·1·2 = 7·7·7. `ko`는 21개 모두 word의 뜻과 맞음. **핸드오프 모양 19개, 고칠 것 2개(18 장면·0 문법), 작은 것 2개, 연쇄 2개.**

| # | word | 문제 | 고칠 것 |
|---|---|---|---|
| C1 (약) | 18 bleeding | 어색한 장면 `Oh, the bleeding was crazy in there, but whatever.`는 "조절했다"가 빠지고 "but whatever"로 중요도를 지워 **뜻이 다름**(같은 뜻·다른 자리가 아님). who `복도 잡담`이면 그 자리에선 괜찮은 말로도 읽힘 | 장면 who `간호사 → PACU 간호사 · 인계 중` · en `Oh, the bleeding was crazy in there, but we got it under control.` · fix 그대로 · why `뜻은 셋 다 “출혈이 있었고 조절됐다”예요. 받는 간호사는 그 정보로 무엇을 지켜볼지 정하니, 인계에서는 정도와 조절 여부를 정확하고 침착하게 말해요. 'crazy' 같은 잡담 말투로는 출혈이 얼마나 됐는지 전해지지 않아요.` |
| C2 (약) | 0 NPO | 어색한 장면 `You're NPO since midnight, correct?`는 시제도 틀림(어색함이 줄임말만이 아님) | `You've been NPO since midnight, correct?` |
| C3 (약) | 7 stable | why `뜻은 셋 다 “안정적이에요”예요` | `뜻은 셋 다 “안정적이다”예요.`(뒤 그대로) |
| C4 (약) [사실] | 10 device card | 장면 셋은 "카드는 기록에 들어간다", fix는 "환자가 카드를 받는다" — 실제로는 환자가 이식물 카드를 받고 기록에는 그 정보가 남음. why가 이를 말하지 않아 둘이 어긋나 보임 | why `뜻은 셋 다 “기기 카드”예요. 동료와 차트에서는 카드 내용을 기록에 남기는 절차를 말하는 것이 자연스러워요. 마취에서 막 깬 환자에게 기록 절차를 말하면 낯설고 쓸모가 없어요. 환자에게는 이식물 카드를 받아 지니고 다니면 된다는, 환자가 할 일만 짧게 말해요.` |
| C5 (연쇄) | 16 titrate | 동료 장면이 문장 16.3 그대로 — S4를 반영하면 | 동료 장면 `Keep titrating the pressor to the ordered goal.` |
| C6 (연쇄) | 20 read | 동료 장면·fix가 KP 20.1 그대로 — K1을 바꾸기로 하면 | 둘 다 새 KP 문장으로 |

### 4-3. swap `ko` — SW1 ★ [안전] 21개 모두 다시

21개 모두 `before[0]`·`before[2]`가 빈 문자열(문장 통째 고르기), `before[1]`은 오답 보기 안에 있어 이어 붙인 문법은 맞고 정답은 하나. 정답 칸 0·1·2 = 7·7·7. **그러나 `ko`는 21개 모두 `before[1]`(틀린 문장)의 번역**이다. 화면이 "{ko} — 라고 전해야 해요"로 그리므로(`SentSwap.tsx` 95행) 정답 문장의 뜻으로 바꾼다. 정답이 상황 문장과 같은 것은 그 문장 ko(이 검토에서 고치는 것은 새 ko)를 썼고, 핸드오프 예시처럼 끝 마침표는 뺀다.

| # | 정답 | 지금 ko(틀림) | 새 ko |
|---|---|---|---|
| SW1-0 | Let me read that back to make sure I have it. | 알겠어요, 고마워요. 되풀이할 필요 없어요. | 제가 이해한 게 맞는지 되읽어 볼게요 |
| SW1-1 | Stop me if you need me to expand any section. | 네 항목이 다 끝날 때까지 끼어들지 마세요. | 어느 항목이든 더 자세히 들어야 하면 중간에 끊어 주세요 |
| SW1-2 | She's allergic to penicillin, no latex issues. | 알레르기가 있기는 한데 뭔지 기억이 안 나요. | 페니실린에 알레르기가 있고 라텍스 문제는 없어요 |
| SW1-3 | Any discrepancy, we stop and clarify. | 표시가 조금 흐리지만 그냥 가도 괜찮아요. | 불일치가 있으면 멈추고 확인합니다 |
| SW1-4 | Let me flag that her hemoglobin is a little low. | 낮지만 별일 아닐 테니 말하지 않을게요. | 혈색소 수치가 조금 낮다는 걸 표시할게요 |
| SW1-5 | Note who gave and who received the report. | 인계가 있었다고만 적으세요. 이름은 필요 없어요. | 누가 주고 누가 받았는지 기록하세요 |
| SW1-6 | Our allergy and NPO info should match. | 제 알레르기 정보는 괜찮으니 선생님 것은 확인하지 않을게요. | 알레르기와 금식 정보가 일치해야 해요 |
| SW1-7 | Read back the drips and her last pain med. | 점적 약은 알고 있으니 되읽을 필요 없어요. | 투여 중인 약과 마지막 진통제를 되읽어 주세요 |
| SW1-8 | The activity order says ambulate with assistance today. | 혼자 걸을 수 있어서 아무도 도울 필요 없어요. | 활동 지시는 오늘 부축해서 걷는 거예요 |
| SW1-9 | I'll include that in the PACU handoff. | 그건 집도의가 할 일이지 제가 인계할 일이 아니에요. | 회복실 인계에 그 내용을 포함시킬게요 |
| SW1-10 | Note the manufacturer for future imaging. | 제조사는 빼세요. 아무도 찾아보지 않아요. | 향후 영상 촬영을 위해 제조사를 기록하세요 |
| SW1-11 | Make sure the specimen label matches the requisition. | 라벨이 거의 맞으니 그냥 보내세요. | 검체 라벨이 의뢰서와 일치하는지 확인하세요 |
| SW1-12 | Let the interpreter know we need her allergy history too. | 딸이 알레르기를 말해 줄 수 있으니 통역사는 필요 없어요. | 통역사에게도 알레르기 이력이 필요하다고 알려 주세요 |
| SW1-13 | Let's not proceed until that's clarified. | 아마 괜찮을 테니 일단 진행하고 나중에 물어봐요. | 그게 확실해질 때까지 진행하지 맙시다 |
| SW1-14 | I'll take the routine transfer so you can focus on her. | 저는 바쁘니 다른 사람이 일반 전동을 맡으세요. | 제가 일반 전동을 맡을 테니 저 환자에게 집중하세요 |
| SW1-15 | She's unstable, so we're moving now, not later. | 약간 불안정하니까 가능할 때 옮길게요. | 환자가 불안정해서 나중이 아니라 지금 바로 이동해요 |
| SW1-16 | I'll stay until you're comfortable with her. | 이게 전부니까 저는 지금 나갈게요. | 선생님이 이 환자를 맡는 게 괜찮아질 때까지 곁에 있을게요 |
| SW1-17 | We can't proceed on mismatched information. | 거의 맞으니 그냥 진행하고 나중에 고쳐요. | 정보가 불일치하는 상태로는 진행할 수 없어요 |
| SW1-18 | Tell the next nurse exactly what to watch for. | 다음 간호사에게 그냥 지켜보라고만 말하세요. | 다음 간호사에게 무엇을 지켜봐야 하는지 정확히 말해 주세요 |
| SW1-19 | Let's manage the patient first, then report it. | 먼저 보고하고 환자는 기다리게 해요. | 환자를 먼저 안정시키고 그다음 보고합시다 |
| SW1-20 | Say each number back to me before I confirm it. | 숫자는 믿고 되풀이하지 않을게요. | 제가 확인하기 전에 각 숫자를 저에게 다시 말해 주세요 |

(SW1-1·SW1-16은 KO6·KO4의 새 문장 ko를 씀. KO를 받아들이지 않으면 지금 문장 ko `어느 항목이든 더 자세히 필요하면 멈춰 세워 주세요`·`당신이 편안해질 때까지 함께 있을게요`를 쓰되, 16은 `당신`을 빼는 것을 권함.)

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장 en(사실·약속·어감) — B가 v46 필드를 새로

| # | 문장 | 문제 | 고칠 것(chunks는 V5·V8·V9 함수로 확인) | 딸린 것 |
|---|---|---|---|---|
| S1 ★ | 마취팀 인계 협조 #3 `Let's line up our stories before we go back.` | "line up our stories"(get our stories straight)는 말을 미리 짜 맞춘다(입을 맞춘다)는 어감 — 인계 정보를 맞추는 말이 아님(저작자 지적 동의). ko `돌아가기 전에`도 오역(go back = 수술실로 들어감) | en `Let's get on the same page before we go back.` · ko `수술실에 들어가기 전에 서로 내용을 맞춰 둡시다.` · chunks `["Let's get", "on the same page", "before", "we go back", "."]` · words `[w-before]`(그대로) | B v46 필드. w-line example은 W1로 이미 옮김. order 6 줄 4 `With that written, let's get on the same page before we go back.`(ko `적어 뒀으니 수술실에 들어가기 전에 서로 내용을 맞춰 둡시다`). 정본 tagline `…so our stories match.`도 같은 어감(§9 끝 보고). changes `fields: [en, ko, chunks]` |
| S2 [사실] | 수술 전 인계 수신 #4 `I have her name confirmed against the chart.` | 식별자를 이름 하나만 확인했다고 말함 — 환자 식별은 두 가지(이름+생년월일) | en `I've confirmed her name and date of birth against the chart.` · ko `이름과 생년월일을 차트와 대조해서 확인했어요.` · chunks `["I've confirmed", "her name", "and date of birth", "against the chart", "."]` · words `[w-confirm, w-chart]`(그대로) | B v46 필드. w-chart example·exKo를 새 문장으로. changes `fields: [en, ko, chunks]` |
| S3 [안전](약) | 응급 이송 신속 인계 #4 `Just confirm the critical drips, skip the rest for now.` | 위기 인계에서 "나머지는 건너뛰자" — 나머지는 도착 뒤 침상에서 마저 넘긴다는 말이어야 함(저작자 지적 동의). KP 15.2 `Read back the critical items only.`는 되읽기 범위를 좁히는 말이라 유지(§9) | en `Confirm the critical drips now, and we'll cover the rest at the bedside.` · ko `지금은 중요한 약물만 확인하고, 나머지는 침상에서 이어서 넘길게요.` · chunks `["Confirm", "the critical drips now", ", and we'll cover", "the rest", "at the bedside", "."]` · words `[w-confirm, w-critical, w-drip, w-rest]` | B v46 필드. **w-skip은 어느 문장·뉘앙스도 안 쓰게 되어 은행에서 삭제**(`{kind: word-remove, id: w-skip}`). w-rest example·exKo를 새 문장으로, cue는 W16. 상황 15 단어 18 → 17개. changes `fields: [en, ko, chunks, words]` |
| S4 [범위](약) | 불안정 환자 인계 #3 `Keep titrating the pressor until her pressure's stable.` | 조절 목표를 간호사가 "안정될 때까지"로 정함 — 목표는 오더(ICU 주제 "per the order"와 같은 기준). KP 16.0 `keep the pressor titrating`은 목표를 정하지 않고 하던 조절을 이어 가라는 말이라 유지(§9 K5) | en `Keep titrating the pressor to the ordered goal.` · ko `승압제는 오더된 목표에 맞춰 계속 조절하세요.` · chunks `["Keep titrating", "the pressor", "to the ordered goal", "."]` · words `[w-titrate, w-pressor, w-order]`(`word_appears` 확인) | B v46 필드. context 16 동료 장면(C5). w-stable·w-pressure·w-until은 다른 문장에 남음(상황 16 단어 12개, V15 위반 없음). changes `fields: [en, ko, chunks, words]` |
| S5 (약) | 마취팀 인계 협조 #4 `I'll note the plan so anesthesia and nursing match.` | 대화 상대가 마취과 의사(persona Mark Ellis)인데 그 앞에서 "anesthesia"라고 3인칭으로 부름 | en `I'll note the plan so our records match.` · ko `서로의 기록이 일치하도록 계획을 적어 둘게요.` · chunks `["I'll note", "the plan", "so", "our records match", "."]` · words `[w-note, w-plan, w-record, w-match]` | B v46 필드. **w-anesthesia example이 이 문장** → `General anesthesia, estimated blood loss was minimal.`·exKo는 KO2의 새 ko. order 6 줄 3 `I'll note it so our records match.`. 상황 6 단어 12개. changes `fields: [en, ko, chunks, words]` |

### 5-2. 비KP 문장 chunks(구 경계) — en 그대로, B는 decoy가 새 청크와 같지 않은지만 확인

| # | 지금 | 새 chunks(모두 V5·V8·V9 함수로 확인) |
|---|---|---|
| S6 | 1.4 `needs the most / detail`(명사구를 끊음) | `["Let me know", "which section", "needs", "the most detail", "."]` |
| | 3.4 `what's on / the schedule`(전치사구를 끊음) | `["The site marking", "has to match", "what's", "on the schedule", "."]` |
| | 4.3 `is a little / low`(형용사구를 끊음) | `["Let me flag", "that her hemoglobin", "is", "a little low", "."]` |
| | 4.4 `, so I / noted it`(주어와 동사를 끊음) | `["Coags came back", "a bit prolonged", ", so", "I noted it", "."]` |
| | 5.4 `and who / took it`(주어와 동사를 끊음) | `["I'll write down", "who gave", "the report", "and who took it", "."]` |
| | 7.4 `Confirm the pain med / dose / and the last / time given`(명사구 둘을 끊음) | `["Confirm", "the pain med dose", "and", "the last time given", "."]` |
| | 9.4 `straight to / the PACU nurse`(전치사구를 끊음) | `["I'll pass", "the key findings", "straight", "to the PACU nurse", "."]` |
| | 10.4 `for the permanent / record`(명사구를 끊음) | `["I'll", "chart", "the implant size", "for the permanent record", "."]` |
| | 12.3 `Let the interpreter / know we need`(let … know를 끊음) | `["Let the interpreter know", "we need", "her allergy history", "too", "."]` |
| | 14.3 `The most unstable / patient's report`(명사구를 끊음) | `["The most unstable patient's report", "goes", "first", ", always", "."]` |
| | 18.4 `what to watch / for`(watch for를 끊음) | `["Tell the next nurse", "exactly", "what", "to watch for", "."]` |
| | 19.4 `so we can / fix`(조동사와 동사를 끊음) | `["I'll report this", "so", "we can fix", "the process", "."]` |
| | (약) 11.3 `the sponges / and needles twice` | `["We counted", "the sponges and needles", "twice", "."]` |
| | (약) 20.3 `before I confirm / it` | `["Say each number", "back to me", "before", "I confirm it", "."]` |

changes `fields: [chunks]`(14문장).

### 5-3. 문장 ko만(en·chunks 그대로, changes에 `fields: [ko]`, distractorsKo 둘을 새 ko에 맞춰 다시)

| # | 문장 | 문제 | 새 ko | 딸린 것 |
|---|---|---|---|---|
| KO1 ★ [사실] | 술중 합병증 인계 #1 (KP) `Here's what we did and the response.` | `저희가 한 일과 그 대응이에요` — response는 처치에 대한 환자의 반응 | `저희가 한 처치와 그에 대한 반응이에요.` | w-response exKo(W2) |
| KO2 [사실] | OR→PACU 인계 #1 (KP) `General anesthesia, estimated blood loss was minimal.` | `예상 출혈량`은 미리 예측한 양 — estimated blood loss(EBL)는 `추정 출혈량`(w-estimated ko `추정된`, slider 7 exKo `추정 출혈량`과도 맞춤) | `전신마취였고 추정 출혈량은 최소였어요.` | exKo: w-general·w-estimated·w-blood·w-loss·w-minimal(S5를 받으면 w-anesthesia도) |
| KO3 [사실] | 수술 전 인계 수신 #0 (KP) `Give me the SBAR before she comes back.` | `돌아오기 전에` — 수술실 말로 "comes back"은 대기실에서 수술실로 들어온다는 뜻(tagline `before we bring her back`도 같음) | `수술실로 들어오기 전에 SBAR로 말씀해 주세요.` | w-sbar exKo |
| KO4 | 불안정 환자 인계 #2 (KP) `I'll stay until you're comfortable with her.` | `당신이 편안해질 때까지` — '당신'은 동료에게 쓰지 않는 말이고, comfortable with her는 '이 환자를 맡는 게 괜찮다' | `선생님이 이 환자를 맡는 게 괜찮아질 때까지 곁에 있을게요.` | exKo: w-stay·w-comfortable. order 16 줄 3·4의 `당신`(B) |
| KO5 (B 메모 동의) | 술중 합병증 인계 #0 (KP) `We had significant bleeding that we controlled.` | 18.3과 ko가 글자까지 같음(`출혈이 심했지만 조절했어요.`) — 듣고 뜻 고르기·노트에서 두 문장이 구별되지 않음 | `상당한 출혈이 있었지만 조절했어요.`(18.3은 그대로) | exKo: w-significant·w-bleeding, slider 18 exKo |
| KO6 (약) | SBAR 구조 인계 #2 (KP) `Stop me if you need me to expand any section.` | `멈춰 세워 주세요` 번역투 | `어느 항목이든 더 자세히 들어야 하면 중간에 끊어 주세요.` | exKo: w-stop·w-need·w-expand, SW1-1 |
| KO7 (약) | 응급 이송 신속 인계 #1 (KP) `Active drips, secured airway, two units hung.` | `두 팩이 걸려 있어요` — 무엇이 두 팩인지 빠짐(혈액 두 단위) | `점적 약물이 들어가고 있고, 기도는 확보됐고, 혈액 두 팩을 걸었어요.` | exKo: w-active·w-secure·w-unit·w-hang |
| SK1 (B 메모 동의) | 인계 오류 환자 위험 #3 `Her chart says one thing and you're telling me another.` | `차트에는 다르게 적혀 있는데 다르게 말씀하시네요` — '다르게'가 두 번 | `차트에는 이렇게 적혀 있는데 다르게 말씀하시네요.` | slider 17 exKo 같게 |
| SK2 | 불안정 환자 인계 #4 `Don't disconnect any lines while she's this unstable.` | `라인을 빼지 마세요` — disconnect는 '연결을 끊다·분리하다'(w-disconnect ko). '빼다'는 제거(pull out) | `이렇게 불안정한 동안에는 어떤 라인도 분리하지 마세요.` | slider 16 exKo `불안정한 동안에는 어떤 라인도 분리하지 마세요.` |

### 5-4. 변경 목록(`changes-core-handoff-or.yaml`, 49건) 판정
- **word-remove 17건**: 공통 쉬운 목록 9(minute·name·now·nurse·patient·time·today·know·go) + 목록 밖 8(ago·another·else·get·have·only·thing·thirty). 1할(base 196의 8.7%) 안. **타당.**
- **ko 5건**: chart `차트(기록하다)`(명·동 함께 — 타당), pass·tell·item(give·say·section과 ko가 같아 가름 — 타당), line `라인(줄)`(타당하나 **example을 안 바꿈** → W1). 같은 기준을 receive·take, log·chart에는 적용하지 않음 → W11.
- **문장 words 27건**: 쉬운 단어 태그 빼기 25 + 뜻이 다른 line 태그 빼기 2(6.3 line up · 12.0 on the line). **타당.**
- **놓친 것**: w-line example(W1), w-response ko(W2), w-bleeding 헤드워드(W4), w-report·w-mark 명·동(W12·W13), w-file·w-sure 구 헤드워드(W14·W15), KP ko 오역 7.1·0.0(KO2·KO3), 18.0·18.3 같은 ko(KO5).
- (보고만) 간호사가 이미 아는 말이 은행에 남음: say·ask·read·need·give·take·tell·stop·first·last·before·when·each·part·list·change·call·fill·stay·move·later·air·blood·pain·card·size·type·number·plan·key·case. 1할 상한에 가까워 이번에는 빼지 않는 것이 맞음. `air`는 7.3에서 `room air`(임상어 RA)로만 쓰여 헤드워드를 `room air`로 바꿀 만하나 권장도 하지 않음.

---

## 6. 저작자 메모 판정

| 메모 | 판정 |
|---|---|
| A: 6.3 `Let's line up our stories before we go back.` — 입을 맞춘다는 어감 | **동의** → S1(★). 정본 tagline `…so our stories match.`도 같은 어감(§9 끝) |
| A: 15.4 `…skip the rest for now.` — 위기 인계에서 위험하게 읽힘 | **동의(약하게)** → S3. "for now"가 있어도 skip이 안전 주제의 '건너뛰지 않기'와 부딪힘. 나머지를 침상에서 넘긴다고 분명히 |
| A: 16.1 `Let's not disconnect anything mid-report.` (KP) — 지킬 수 있는가 | **유지.** 약속이 아니라 인계하는 동안의 요청이고, 불안정 환자 침상 인계에서 실제로 하는 말 |
| A: 16.2 `I'll stay until you're comfortable with her.` (KP) — 지킬 수 있는가 | **유지 권고(약하게)** → K2. 끝나는 조건(받는 사람이 맡을 준비가 됨)은 인계의 정의 그 자체 — 받는 사람이 받아들일 때까지 넘기는 사람이 곁에 있는 것은 침상 인계의 기본이라 지킬 수 있는 말. ko의 `당신`·`편안해질`은 KO4 |
| A: 13.4 `Let's call and fill the gap before we proceed.` — 누구에게 전화하는지 빠짐 | **유지.** 인계를 준 병동에 묻는다는 것이 상황(병동 간호사의 인계에서 항응고제가 빠짐)으로 분명하고, 안전·사실 문제가 없음. 바꾸려면 `Let's call the floor and fill the gap before we proceed.`(chunks `["Let's call", "the floor", "and fill the gap", "before we proceed", "."]` 확인) |
| A: 8.1 `…last dose was thirty minutes ago.` (KP) — 시각 대신 간격 | **유지 권고(약하게)** → K3. 말로 하는 인계에서 "30분 전"은 흔하고 틀린 정보가 아님. 정확한 시각은 기록과 7.4 `the last time given`이 가르침 |
| A: w-bleeding 헤드워드 bleed(동사) ↔ 문장은 명사 | **동의** → W4(헤드워드 `bleeding`, ko `출혈`) |
| A: w-pressure·w-bp ko가 모두 혈압 | **유지.** 서로의 오답이 아니라 정답 둘이 되지 않고, "her pressure"는 실제로 혈압을 말함. 가르려고 `혈압(구어)`로 하면 오답 길이 규칙(2자 오답)에 걸림 |
| A: w-line ko `라인(줄)` + line up·on the line 두 문장 태그 빼기 | **타당.** 다만 example이 옛 문장 그대로 → W1(★) |
| A: context는 환자·가족에게 줄임말 쓰기 또는 위기에서 돌려 말하기로 씀 | **타당**(19 + 2). 다만 18은 어색한 장면이 뜻까지 바뀜 → C1 |
| B: 17.3 ko "다르게" 두 번 | **동의** → SK1 |
| B: 18.0·18.3 ko 같음 | **동의** → KO5(KP 18.0의 ko만 바꿈) |
| B: 오답 둘 다 사실문인 7문장, 연결어 모양 13문장, 빈칸 9.1·13.4·14.4 | B 검토 몫. 이 검토에서 문장이 바뀌는 0.4·6.3·6.4·15.4·16.3은 B가 새 문장 기준으로 다시 씀 |
| B: 15 order "이동 → 이동하는 동안 되읽기" | 타당(KP 15.2·문장 15.3과 맞음). S3 뒤에도 그대로 |

---

## 7. 표 — distractorsEn 품사가 다른 것(전부), 정답으로도 맞는 오답

★ = 정답이 둘, (약) = 기관·뜻에 따라 맞을 수 있음. 나머지는 품사만 다름. 대안은 모두 같은 품사·길이 규칙 통과(스크립트 확인). 대안이 은행 단어인 것(last·until·since·sign)은 ko가 달라 오답으로 써도 됨.

| 단어(문장에서의 품사) | 지금 오답 | 문제 | 대안 |
|---|---|---|---|
| ★ recur(동) | return | `signs it returns` — 같은 뜻(W3) | `[occur, incur]` |
| (약) type and screen(명) | type and hold | 기관에 따라 거의 같은 뜻으로 씀(W5) | `[type and cross, direct Coombs]` |
| (약) minimal(형) | marginal | '미미한'으로 거의 같은 뜻(W6) | `[maximal, medial]` |
| each(한정사) | reach(동) · ease(명) | 둘 다 | `[either, such]` |
| need(동) | nerd(명) | | `[feed, heed]` |
| expand(동) | expense(명) | | `[expect, expend]` |
| first(부) | fist(명) · forest(명) | 둘 다 | `[fast, last]` |
| give(동) | gift(명) | | `[live, dive]` |
| allergic(형) | allergen(명) | | `[allergenic, energetic]` |
| latex(명) | lateral(형) | | `[lattice, laxative]` |
| issue(명) | assure(동) | | `[tissue, issuance]` |
| since(전) | sense(명) · once(부) | 둘 다 | `[until, around]` |
| list(명) | lost(형) | | `[lift, lint]` |
| update(동) | upstate(형) · upright(형) | 둘 다 | `[upgrade, upload]` |
| knee(명) | kneel(동) · knew(동) | 둘 다 | `[knuckle, neck]` |
| clarify(동) | clarity(명) | | `[classify, calcify]` |
| hear(동) | here(부) · hair(명) | 둘 다 | `[heal, heat]` |
| flag(동) | flaw(명) | | `[flap, flash]` |
| low(형) | law(명) · flow(명) | 둘 다 | `[slow, loose]` |
| note(동 — 6문장 중 5) | nose(명) · node(명) | 둘 다 | `[vote, nod]` |
| (약) when(의문사) | then(부) | | `[where, which]` |
| sure(형 — make sure) | shore(명) | W15를 받으면 거기 대안 | `[sour, pure]` |
| airway(명) | anyway(부) | | `[hallway, airwave]` |
| access(명) | assess(동) | | `[excess, abscess]` |
| info(명) | into(전) | | `[intro, inch]` |
| stable(형) | table(명) · staple(명) | 둘 다 | `[sterile, stale]` |
| blood(명) | blond(형) | | `[flood, brood]` |
| pain(명) | plain(형) | | `[paint, pane]` |
| med(명) | mad(형) | | `[meal, mesh]` |
| breathe(동) | breeze(명) | breath·bleed는 decoyChips에 있음 | `[bathe, breed]` |
| meet(동) | meat(명) | | `[melt, meld]` |
| discharge(명) | discourage(동) | | `[discount, disclosure]` |
| order(명) | older(형) | | `[border, odor]` |
| extra(형) | exit(명) | | `[extreme, external]` |
| ambulate(동) | ambulance(명) | | `[amputate, emulate]` |
| key(형) | kit(명) | | `[keen, kind]` |
| pass(동) | past(형·전) | | `[pace, pause]` |
| implant(명) | implicit(형) | | `[import, implement]` |
| size(명) | seize(동) | | `[sign, sieve]` |
| lot(명) | lost(형) | | `[lock, slot]` |
| number(명) | nimble(형) | | `[member, lumber]` |
| device(명) | devise(동) | 헷갈림은 좋음 — decoyChips `di`+`vise`로 이미 만들어짐 | `[advice, decoy]` |
| imaging(명) | imagine(동) · damaging(형) | 둘 다 | `[staging, managing]` |
| final(형) | finish(동) | | `[fiscal, finite]` |
| correct(형) | collect(동) · connect(동) | 둘 다 | `[current, direct]` |
| label(동·명) | liable(형) | | `[level, lapel]` |
| log(동) | leg(명) | | `[lock, lag]` |
| needle(명) | needy(형) | | `[noodle, nozzle]` |
| twice(부) | twist(동) | | `[thrice, once]` |
| ask(동) | task(명) · ash(명) | 둘 다 | `[bask, mask]` |
| through(전) | though(접) · thorough(형) | 둘 다 | `[throughout, toward]` |
| hold(동) | hole(명) | | `[fold, mold]` |
| proceed(동) | procedure(명) | | `[precede, produce]` |
| until(접·전) | untie(동) · unit(명) | 둘 다 | `[since, once]`(`unless`·`while`은 정답으로도 맞아 피함) |
| call(동) | calf(명) · cell(명) | 둘 다 | `[cull, haul]` |
| routine(형) | routing(명) · roughly(부) | 둘 다 | `[rotating, remote]` |
| focus(동) | fossil(명) · locus(명) | 둘 다 | `[fuss, foster]` |
| critical(형) | critique(명) | | `[typical, clinical]` |
| move(동) | mode(명) · movie(명) | 둘 다 | `[mope, mow]` |
| later(부) | latter(형) · layer(명) | 둘 다 | `[lately, sooner]` |
| disconnect(동) | discontent(명·형) | | `[reconnect, disinfect]` |
| stay(동) | stairs(명) | | `[stray, stall]` |
| tell(동) | tall(형) · till(전) | 둘 다 | `[yell, sell]` |
| watch(동) | wrath(명) | | `[wash, wait]` |
| sign(명) | sing(동) | | `[sigh, sine]` |
| manage(동) | message(명) | | `[damage, massage]` |
| process(명) | profess(동) | | `[progress, profile]`(`practice`·`protocol`은 정답으로도 맞아 피함) |
| fix(동·명) | fox(명) | | `[mix, fax]` |
| epi(명) | epic(형) | | `[EPO, levo]`(levo = 노르에피네프린 점적의 줄임말 — 위기 장면에서 실제로 헷갈림) |
| (술) handoff(명) | hangover | 숙취 — 술 관련(품사는 같음) | `[handout, standoff]` |
| (약) before(접) | during(전) | `during we start`는 비문이나 같은 전치사로도 쓰여 둠 | 그대로 |

**합계: 품사가 다른 오답이 있는 단어 66개**(위 표에서 ★ 1·(약) 2·술 1·before 제외). 정답으로도 맞는 오답 1(★), 맞을 수 있는 것 2(약). 영어 고르기에서 품사로 걸러지지 않게 하려면 W18로 함께 바꾼다.

---

## 8. 기계적 전수 확인 결과

- **pair** — 이 주제에는 pair가 0개. STEP 1 최솟값(V14)은 slider 21개가 채움. 결합 판정 대상 없음.
- **swap(21개)** — `before[0]`+보기+`before[2]`를 보기마다 이어 출력: 21개 모두 앞뒤가 빈 문자열이라 문장 통째 고르기이고 문법은 모두 맞음. `before[1]`은 21개 모두 오답 보기 안에 있음. 정답은 21개 모두 하나(N8의 3인칭 보기 하나만 고침). '한 단어 바꾸기'가 아니라 '문장 고르기'인 것은 형제 OR 주제와 같아 결함으로 세지 않음. **ko는 21/21이 `before[1]`의 번역**(§4-3 SW1).
- **context(21개)** — word 21/21 세 장면에 있음(16 `titrating`은 활용형), word·ko 짝 21/21 맞음. 어색한 장면 위치 0·1·2 = 7·7·7. 어색한 듣는 사람: 환자·보호자 19, 같은 동료에게 장면에 안 맞는 말투 2(18 잡담·20 위기에서 돌려 말하기). 같은 뜻인지: 20은 같은 요청이라 맞고, 18은 "조절했다"가 빠져 뜻이 바뀜(C1).
- **slider(21개) 약함→강함** — 축이 성립 20, 없음 1(7, N3). 가운데·옆 보기도 정답으로 읽히는 것 4(15·16·19·20, N4~N7) — 15[1]은 KP 15.2에 please, 20[1]은 문장 20.3 그대로. 12[1]은 KP 12.1이나 cue로 갈림(유지). `answerAt` 0·1·2 = 7·7·7(N2~N7은 칸을 옮기지 않음). 정답이 혼자 가장 긴 것 11/21(N2 뒤 10/21).
- **chunks(105문장)** — 모든 문장의 chunks를 `/`로 이어 출력해 판정. 비KP 끊김 14문장(§5-2, 그중 약 2), 비KP 재작성 5문장의 새 chunks(§5-1), KP 끊김 15문장(§9 끝, 보고만). 대안은 모두 `assembles_to`·`meaningful_chunks ≥ min_chunks_for`·`dangling_chunks` 0으로 확인.
- **distractorsEn 품사** — 179단어 전부 판정, 품사가 다른 오답이 있는 단어 66개(§7). 정답으로도 맞는 오답 1(★), 맞을 수 있는 것 2(약).
- **distractorsKo** — 길이(1.25배·3자) 위반 0(검사기 통과). 이 검토가 내놓은 대안(새 ko·en에 대한 오답 포함) 194개를 검사기 함수 `length_tell`로 돌려 위반 0(`_reviewA_core-handoff-or_len2.py`). 겹침·같은 뜻 둘은 W8·W9, 약어 괄호는 W10.
- **decoyChips × chips** — 정답 조각·decoy의 1~3조각 모든 순열을 금칙어 목록(비속어·성적·술·마약·장례·폭력·비하)과 대조하고 decoy 하나하나를 눈으로 봄. 화면에 나오는 것(조각 2개 이상인 단어) 중 걸린 것: `pot`(postop)·`prat`(interpreter)·`bar`(number)·`fat`(manufacturer, 약) → W17. 조각 하나라 앱이 건너뛰는 단어의 `keg`(key)·`ape`(epi)·`hung`(hang)은 화면에 안 나와 둠. decoy를 하나 이상 섞어 정답 철자를 만드는 조합 0(조각 수+2까지 모든 순열을 스크립트로). 조각 자르기는 179단어 전부 출력해 판정 → W19.
- **cue** — ko 낱말이 cue에 들어간 것 31개를 스크립트로 뽑아 뜻풀이가 ko에 기댄 12개만 W16(나머지는 '수술'·'두' 같은 우연한 겹침). 정답 영어 노출 0(V13 통과).
- **같은 ko(조사·괄호 뺌, 글자 일치 + 눈으로)** — 혈압(bp·pressure), 받다(receive·take), 정보(info·information), 기록하다(log ↔ chart의 괄호 안), 그리고 글자 일치로는 안 잡힌 약(물)·약물(med·drug), 불일치·불일치하다(discrepancy·mismatch). 서로의 오답으로 쓰인 것은 0 → W11(take·log만 가름, 나머지 유지)·§6.
- **example ↔ 문장 태그** — 179단어 example이 모두 상황 문장과 같고 exKo도 그 문장 ko와 같음. 예외 1: w-line example 6.3이 w-line을 태그하지 않음(W1).
- **대화 상대(persona, 정본 or.yaml 21개 전부)** — 병동 간호사 4(0·2·4·8), 순회간호사 6(1·3·5·11·12·13), 마취과 의사 1(6 Mark Ellis), PACU 간호사 4(7·17·18·19), 집도의 1(9 Robert Shaw), 스크럽테크 1(10), OR 차지널스 1(14), ICU 간호사 3(15·16·20). 상대를 그 앞에서 3인칭으로 부르는 곳: 6.4 `anesthesia`(S5), swap 9 보기 `the surgeon's business`(N8). 9.4 `the PACU nurse`(상대 집도의)·18.4 `the next nurse`(상대 PACU 간호사가 다음에 넘길 사람)는 상대가 아님.
- **고친 뒤 확인(모의 반영 `_reviewA_core-handoff-or_sim.py`)** — S1~S5의 words와 w-skip 삭제를 얹어 돌림: 상황마다 서로 다른 단어 9~20개(모두 8개 이상), 뉘앙스 `words`가 모두 그 상황 문장에 있음(V15 위반 0), 없는 id 0, 고아 단어 0.
- **변경 목록 내역(스크립트로 셈)** — word-remove 17 · word ko 5 · sentence words 27 = 49.

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

KP en을 바꾸기로 하면 **정본 `server/content/nurse/topics/or.yaml`의 `keyPhrases`**(검사기 V4가 여기서 읽음)와 `in-core-handoff-or.json`의 같은 문자열을 함께 바꿔야 한다. 바꾸면 그 문장의 chunks·ko·v46 필드(B), 그 문장을 example로 쓰는 단어의 example·exKo, 뉘앙스 장면·보기, order 줄이 따라 바뀐다(항목마다 적음). 대안 chunks는 모두 V5·V8·V9 함수로 확인했다. 대안은 대화 상대를 3인칭으로 부르지 않는다(§8 persona). KP의 ko만 고치는 것(KO1~KO7)은 결정 11 범위라 §5-3에 넣었다.

- **K1 · 20.1** `Epi drip at ten, read that back to me.` · 문제: 정확히 되읽게 하는 것이 목적인 폐쇄 루프 문장에서 용량 **단위가 없다**(ISMP — 단위 없는 숫자는 오류를 부르는 표기). "10"이 mcg/min인지 mcg/kg/min인지 mL/h인지 되읽어도 확인되지 않음 · 대안 en `Epi drip at ten micrograms a minute, read that back to me.` · chunks `["Epi drip", "at ten micrograms a minute", ", read that back", "to me", "."]` · words `[w-epi, w-drip, w-read]`(그대로) · ko `에피 점적은 분당 10마이크로그램이에요, 되읽어 주세요.` · **권고: 바꾸기(약하게)** — ICU 주제에서 "two-hourly" 같은 모호한 표현을 분명히 바꾼 것과 같은 기준이고, 이 문장은 숫자 확인이 전부라 더 걸림 · 연쇄: w-epi example·exKo, context 20 동료 장면과 fix(둘 다 이 문장, C6), order 20 줄 `Epi drip at ten, read that back to me.`. seed brief·goals·tagline은 영향 없음.
- **K2 · 16.2** `I'll stay until you're comfortable with her.` · 문제(저작자): 지킬 수 있는 약속인가 · 판정: 끝나는 조건(받는 사람이 환자를 맡을 준비가 됨)은 침상 인계가 끝나는 조건 그 자체이고, 받는 사람이 받아들일 때까지 넘기는 사람이 곁에 있는 것은 불안정 환자 인계의 기본 — 시간을 못 박거나 결과를 장담하는 약속이 아님 · **권고: 유지(약하게).** ko는 KO4로 고침(`당신`·`편안해질`). 바꾸기로 하면 대안 `I'll stay until you're comfortable taking her.`(chunks `["I'll stay", "until you're comfortable", "taking her", "."]`) — 뜻을 '이 환자를 맡는 것'으로 좁힘 · 연쇄: w-stay·w-comfortable example, swap 16 정답·보기, order 16 줄 3.
- **K3 · 8.1** `Pain's controlled, last dose was thirty minutes ago.` · 문제(저작자): 인계는 시각(clock time)으로 · 판정: 말로 하는 인계에서 "30분 전"은 흔하고 틀린 정보가 아님. 정확한 투여 시각은 기록과 같은 주제 7.4 `Confirm the pain med dose and the last time given.`이 가르침 · **권고: 유지(약하게).** 바꾸기로 하면 대안 `Pain's controlled, last dose was at two-fifteen.`(chunks `["Pain's controlled", ", last dose", "was at two-fifteen", "."]`, words 그대로, ko `통증은 조절되고 있고 마지막 투여는 2시 15분이었어요.`) · 연쇄: w-control exKo, order 8 줄 `Since then, pain's controlled, last dose was thirty minutes ago.`.
- **K4 · 15.2** `Read back the critical items only.` · 응급 이송에서 되읽기를 핵심 항목으로 좁히는 것은 실제 관행이고, 나머지는 도착 뒤 침상에서 넘김(비KP 15.4는 그렇게 고침 — S3) · **권고: 유지.**
- **K5 · 16.0** `Her pressure's labile, keep the pressor titrating.` · 승압제 조절은 처방자 몫인가 · 판정: 목표를 정하지 않고 하던 조절(오더된 지침 안)을 이어 가라는 간호사 사이 인계라 범위 문제가 아님. 비KP 16.3은 "안정될 때까지"로 목표를 간호사가 정해서 고침(S4) — 같은 기준(목표를 누가 정하나)으로 둘을 가름 · **권고: 유지(약하게).** 일관되게 "per the order"를 넣기로 하면 대안 `Her pressure's labile, keep titrating the pressor per the order.`(chunks `["Her pressure's labile", ", keep titrating", "the pressor", "per the order", "."]`, ko `혈압이 불안정하게 변동하니 오더대로 승압제를 계속 조절하세요.`) · 연쇄: w-pressure·w-labile·w-pressor·w-titrate example, order 16 줄 1.
- **K6 · 20.2** `Nothing moves until each item is confirmed.` · 절대 규칙처럼 읽히고, 상황 15(지금 이동하며 핵심만 되읽기)와 반대로 보임 · 판정: 폐쇄 루프에서 "확인되기 전에는 그 항목을 실행하지 않는다"는 사실이고, 상황 20은 "every item gets a read-back"인 위기 이송이라 15와 장면이 다름. slider 20 why도 이 말을 "정말 위기일 때 쓰는 강한 말"로 가르침 · **권고: 유지(약하게).** '환자가 움직이지 않는다'로 읽힐 것이 걸리면 대안 `We act on each item only once it's confirmed.`(chunks `["We act", "on each item", "only once", "it's confirmed", "."]`, words `[w-each, w-item, w-confirm]` — w-move·w-until이 상황 20에서 빠지나 상황 20 뉘앙스가 둘을 쓰지 않아 V15 문제 없음(상황 20 단어 11 → 9개), ko `각 항목은 확인된 뒤에만 실행해요.`) · 연쇄: slider 20 [2]·why.
- **유지 권고(검토함):** 16.1 `Let's not disconnect anything mid-report.`(요청, 약속 아님) · 13.1 `When was the last dose held?`(dose held가 조금 어색하나 '언제부터 중단했나'로 통함) · 10.1 `The device card goes in her permanent record.`(카드 내용은 기록에도 남음 — C4로 why 보강) · 2.1 `NPO since midnight…`(ASA 지침은 맑은 물 2시간 전까지 허용하지만 '자정부터 금식' 오더는 여전히 흔함) · 6.2 `Tell me the anesthetic plan for my notes.`(마취과 의사에게 직접 요청 — slider 6이 정답으로 씀) · 3.2 `Any discrepancy, we stop and clarify.`(Universal Protocol 그대로) · 11.0 `…correct, times two.` · 19.1 `Let's manage the patient first, then report it.` · 14.0 `The unstable patient's handoff goes first.` · 0.1·5.0~5.2·12.0~12.2·17.0~17.2·19.0·19.2.
- **정본 tagline(KP 아님, 보고만):** 상황 6 tagline `Let's line up the nursing and anesthesia handoff so our stories match.` — S1과 같은 '입 맞추기' 어감. 고치려면 `…so we're on the same page.`. 상황 13 tagline `…let's fill that gap before we proceed.`는 문제 없음.
- **KP chunks 구 경계(보고만 — 대안은 V8 조각 수를 지킴, 모두 함수로 확인)**
  - 0.1 `Confirm her / NPO status`(소유 한정사를 명사구에서 뗌) → `["Confirm", "her NPO status", "and last vitals", "."]`
  - 4.1 `are within / range` → `["Hemoglobin and coags", "are", "within range", "."]`
  - 4.2 `is on / file` → `["Type and screen", "is", "on file", "."]`
  - 7.2 `and her last / pain med` → `["Read back", "the drips", "and", "her last pain med", "."]`
  - 9.0 `the key intraoperative / findings` → `["What", "were", "the key intraoperative findings", "?"]`
  - 9.1 `I should pass / along`(구동사를 끊음) → `["Any complications", "I should", "pass along", "?"]`
  - 9.2 `that in the PACU / handoff` → `["I'll include", "that", "in the PACU handoff", "."]`
  - 10.2 `for future / imaging` → `["Note", "the manufacturer", "for future imaging", "."]`
  - 14.0 `The unstable patient's / handoff` → `["The unstable patient's handoff", "goes", "first", "."]`
  - 14.2 `the routine / transfer` → `["Who", "can take", "the routine transfer", "?"]`
  - 17.1 `on mismatched / information` → `["We", "can't proceed", "on mismatched information", "."]`
  - 19.2 `so this / can't repeat`(주어와 동사를 끊음) → `["We need", "a handoff process fix", "so", "this can't repeat", "."]`
  - (약) 7.0 `she's post-op / lap chole` → `["Situation", ", she's", "post-op lap chole", ", extubated and stable", "."]`
  - (약) 10.1 `goes in / her permanent record` → `["The device card", "goes", "in her permanent record", "."]`
  - (약) 20.2 `until each item / is confirmed` → `["Nothing moves", "until", "each item is confirmed", "."]`

---

## 10. B에게 넘길 것(참고)
- **문장 en이 바뀌어 v46 필드를 새로 쓸 곳:** 0.4(S2), 6.3(S1), 6.4(S5), 15.4(S3), 16.3(S4). KP를 바꾸면 20.1(K1)(·8.1·16.0·20.2).
- **문장 ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳:** KP 0.0·1.2·7.1·15.1·16.2·18.0·18.1(KO1~KO7), 비KP 16.4·17.3(SK1·SK2).
- **chunks만 바뀌어 decoy가 새 청크와 같지 않은지 볼 곳:** 1.4·3.4·4.3·4.4·5.4·7.4·9.4·10.4·11.3·12.3·14.3·18.4·19.4·20.3(S6).
- **order(이 검토 범위 밖, 연쇄):** 6 줄 3 `I'll note it so our records match.`·줄 4 `With that written, let's get on the same page before we go back.`(S5·S1, ko의 `돌아가기 전에`도), 15 줄 2 ko `두 팩이 걸려 있어요`(KO7을 받으면), 16 줄 3·4 ko의 `당신`(KO4), 20 줄 `Epi drip at ten…`(K1을 받으면), 8 줄 `…thirty minutes ago.`(K3을 받으면).

---

## 11. 종합

인계의 바탕(SBAR 구조, 되읽기, 불일치 때 멈춤, 이상 수치 표시, 이식물·검체 대조, 처치 먼저·보고 나중, 폐쇄 루프)은 맞게 가르치고, slider·swap·context의 정답 칸은 모두 7·7·7로 고르며 context는 21개 모두 word가 세 장면에 있다. 다만 **swap `ko` 21개가 모두 틀린 문장의 뜻이라 화면이 "먼저 보고하고 환자는 기다리게 해요 — 라고 전해야 해요"처럼 위험한 말을 하라고 가르치는 것(SW1)**, 18.1·w-response의 오역(KO1·W2), 입 맞추기 어감의 6.3(S1), example이 옛 뜻인 w-line(W1), 정답이 둘인 recur 오답(W3)을 반드시 고쳐야 한다. 품사가 다른 오답이 66단어로 많아(§7) 영어 고르기가 품사로 풀리는 것도 함께 바꾸기를 권한다. ★와 [안전]·[범위]·[사실] 항목을 고친 뒤 다시 검사를 통과하면 내보내도 된다.

**개수:** 고칠 것 **49건** = 단어 19(W1~W19 — W18은 §7 표 66단어) · 뉘앙스 8(N1~N8) · context 6(C1~C6, 그중 C5·C6은 S4·K1에 딸린 연쇄) · swap ko 1(SW1 — 21개) · 문장 6(S1~S5 + S6 chunks 14문장) · 문장 ko 9(KO1~KO7 KP · SK1~SK2 비KP). 그중 **★ 6건**(W1·W2·W3·SW1·S1·KO1). **안전·범위·사실 11건:** [안전] SW1·S3 2 · [범위] S4 1 · [사실] W2·N1·N2·C4·S2·KO1·KO2·KO3 8. (약)·(권장) 표시 28건. 이와 별도로 **KP 사용자 결정 6건(바꾸기 약하게 1: K1 · 유지 5: K2~K6)**, KP chunks 보고 15건, 정본 tagline 보고 1건(상황 6).
