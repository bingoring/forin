# or-preop-anxiety — A 검토 (v45 1~7 + 기계적 전수 확인 + v46 7번 context·swap ko)

대상: `or-preop-anxiety.yaml`(A·B 합본, 검사 통과). 단어 195(base 210: 16개 삭제·1개 추가), 상황 21(문장 109), 뉘앙스 63(slider 21 · context 21 · swap 21 · pair 0 · reel 0). 변경 목록 64건.
대상 파일은 수정하지 않았다. 판정에 쓴 스크립트·표: `_reviewA_or-preop-anxiety_{dump,checks,decoy,chunkcheck,mock}.py`, 출력 `_reviewA_or-preop-anxiety_{words,sents,nuance,checks,decoy}.txt`.

표시: **[안전]** = 학습자가 그대로 따라 하면 환자에게 해가 되거나 환자의 거부를 무시하게 되는 것. **[범위]** = 간호사 몫 밖(마취 위험 설명·증상 원인 단정은 마취과·의사). **[약속]** = 지킬 수 없는 약속·시간 약속·결과 보장. **[사실]** = 미국 병원 관행·용어와 다름.
**★** = 꼭 바꿀 것. 문장 `en`·`ko`를 바꾸면 그 문장의 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)는 **B가 새로 쓰고**, 그 문장을 `example`로 쓰는 단어의 `example`·`exKo`, order 줄도 맞춘다(항목마다 적음). 문장 `ko`만 고치면 그 문장의 `distractorsKo` 둘을 새 ko에 맞춰 다시 쓴다.

**판정 기준(지난 오너 결정과 같음):** 간호사가 마취과·의사의 몫(마취 위험 설명, 증상 원인 단정, 예후)을 하는 말은 연결·요청 꼴로. 지킬 수 없는 약속·시간 약속·결과 보장·단정적 위로는 바꾼다. 통역은 설명할 사람이 통역을 통해 직접 말하고 통역사가 설명하지 않는다. 대화 상대를 그 앞에서 3인칭으로 부르지 않는다. 표현만 어색하거나 안전·사실 문제가 없으면 유지.
**판정에 쓴 미국 실무:** 수술 전 대기실 간호사는 환자를 수술실 팀에 넘긴다(“내내 곁에”는 못 지킴). 성인 마취 유도는 보통 정맥 유도라 마스크는 산소 전산소화용이고, 소아 마스크 유도는 아이가 잠든 뒤 정맥로를 잡는다. 깨어 있는 성인 환자가 유도 직전 “싫다·떼어 달라”고 하면 그것은 거부 의사이고 마취팀이 멈추고 판단한다. 영어가 서툰 환자에게는 자격 있는 의료 통역사(전화·화상 포함)를 쓰고 가족 통역은 피한다. 이해 확인은 예/아니오 질문이 아니라 자기 말로 말하게 하는 teach-back. 자해·죽음을 바라는 말은 비밀로 하지 않고 곁에 머문 채 팀에 알린다. 회복실 면회 시점·방식은 병원·환자 상태에 따라 다르다. 수술 전 교육에서 “깨어날 때 멍하고 졸릴 수 있다”는 실제로 하는 정직한 안내다.

---

## 1. 점수

| 항목 | 점수 | 근거 |
|---|---|---|
| 1 distractorsEn | 3 | 소리·철자가 닮은 같은 분야 말로 잘 고름. 정답으로도 맞는 오답 0. 그러나 **품사가 다른 오답이 67개 단어에 걸쳐 있고**(그중 두 오답 모두 다른 것 31개, §7), w-check 오답 `chick`(속어·여성 비하로 쓰임) |
| 2 distractorsKo·다른 뜻 | 3 | **정답 단어의 다른 뜻·같은 것을 쓴 오답 2**(walk `이동하다`, candle `향초`), **ko·오답에 영어로 답이 드러난 것 4**(`회복실(PACU)`·`즉시(right away)`·`당연히(of course)`·`잡다(got you)`), 두 오답이 같은 뜻이라 정답이 보이는 것 8 |
| 3 cue | 4 | 정답 영어 노출 0, 사실 오류 0. ko를 되풀이만 한 cue 11 |
| 4 chips·decoyChips | 3 | **decoy로 정답의 다른 철자를 조립할 수 있는 것 1**(`ana`+`es`+`the`+`sia` = 영국식 `anaesthesia`), 비속어 조각 `fanny`(funny: `fan`+`ny`)·`tiddy`(teddy: `tid`+`dy`), 약한 것 `cur` 2곳. 단어 100개는 조각이 하나라 앱이 조각 맞추기를 건너뜀 |
| 5 뉘앙스 사실 | 3 | **context 5 어색한 장면이 정직한 수술 전 안내(“멍하고 기억이 없을 수 있다”)**, **slider 3 why가 근거 없는 주장으로 KP 3.2·자기 example과 어긋남**, **swap 13 정답이 예/아니오 이해 확인**(같은 상황 slider cue “yes, yes”와 부딪힘), slider 12 why가 KP 12.0과 부딪혀 보임, swap 18 note 과장 |
| 6 뉘앙스 설계 | 2 | **slider 21개 중 9개가 약함→강함 순서가 깨졌거나 축이 없거나 정답이 둘**(3·6·7·12·13·17·18·19·20). **context 21개 중 13개가 ‘같은 뜻·안 맞는 말투’가 아니라 무례·협박·거절·다른 내용**(형제 core-family-or N7~N14와 같은 기준). swap 4 `who`가 보호자인데 정답이 남편을 3인칭으로. 남성 환자 상황 7곳에 she/her. 위치 분포는 좋음(0:7·1:7·2:7 셋 다) |
| 7 결정 11 | 3 | 변경 64건(삭제 16·추가 1·ko 3·문장 태그 44)은 대체로 타당. 놓친 것: **w-breath를 새로 만들고도 같은 낱말 breath에 w-breathe 태그를 남김**(3문장 이중, 명사 2문장), feeling 동사 용법 4문장, 뜻이 다른 태그 6(10.0 tell·done, 10.4 point, 1.2 back 등), **틀린 ko** closely `가까이서`·scared `무서운`·other `서로`(each other를 둘로 쪼갬) |

---

## 2. 사실 오류·심각한 문제

1. **[안전] 문장 19.3** `You don't have to fight it, just let it happen.` — 환자가 “No — take it off, I don't want the mask on my face!”라고 거부하는 장면에서 “맞서지 말고 그냥 흘러가게 두라”고 한다. 깨어 있는 성인의 거부를 꺾는 말이고, “just let it happen”은 강요를 떠올리게 하는 말투다. 같은 상황 slider 19가 가르치는 것(곁에 머물고 마취팀이 이끌게)과도 어긋난다. 저작자 메모에 없음. → S1.
2. **[사실] context 5 어색한 장면** `You'll wake groggy and confused, and you might not remember a thing.`(ok:false, who “환자에게 (겁먹지 않게)”) — 깨어날 때 멍하고 기억이 흐릴 수 있다는 것은 수술 전 교육에서 실제로 하는 정직한 안내다. 이것을 ‘어색한 말’로 가르치면 예상되는 경험을 숨기라는 뜻이 된다. `who` 꼬리표도 나쁜 장면에 “(겁먹지 않게)”가 붙어 헷갈림. → C3.
3. **[설계·사실] slider 3** — 정답이 [2] `Yes, keep going until you feel steadier`인데 [1] `Try a couple more, then we'll see how you feel`도 맞고, why의 “횟수를 못 박아 두면 환자가 기준에 맞추려 애써요”는 근거가 없으며 KP 3.2 `…let's do that a few more times.`와 자기 `example`(`…let's do that a few more times.`)을 오답 쪽으로 만든다. → N1.
4. **[사실] swap 13 정답** `Do you understand everything so far?` — 예/아니오 질문이라 영어가 서툰 환자는 “yes”로 답하기 쉽다(같은 상황 slider cue가 바로 “yes, yes”만 하는 환자). 이해 확인은 자기 말로 말하게 하는 teach-back. → N10.
5. **[사실] 문장 13.3** `The interpreter will explain everything in your language.` — 통역사는 설명하지 않고 말한 사람의 말을 옮긴다(core-language-or 결정). → S3.
6. **[범위] 문장 18.3** `Your fingers tingle because you're breathing fast.` — 원인을 단정하는 진단성 말(저작자 지적 동의). 같은 상황 slider는 이미 “can cause”로 씀. → S2.
7. **[범위] 문장 7.3** `Not waking up is extremely rare with modern monitoring.` — 마취 위험의 크기 설명은 마취과 몫(저작자 지적 동의). → S4. 같은 상황 KP 7.1·7.2는 §9.
8. **[설계] slider 9개** — 6·12·18·19는 세 보기가 약함→강함 순서로 놓이지 않음(가운데여야 할 정답이 끝 칸에 있거나, 더 센 보기가 가운데에 있음), 13·17은 세 보기가 한 축 위에 없음, 20은 [2] `Your doctors can explain your options and odds again`이 오너 기준(의사에게 연결)에 맞는 말이라 정답이 둘(why 끝 문장도 그 말을 지지), 7은 [1]·[2] 순서가 뒤바뀜(약). → N1~N9.
9. **[설계] context 13개가 ‘같은 뜻·안 맞는 말투’가 아님** — 2·4·8·9·10·11·14·15·16·17·19·20은 어색한 장면이 무례·거절·협박·떠넘김(어디서 해도 틀린 말)이고, 5는 정직한 안내. 형제 core-family-or 검토가 같은 모양 11개를 고칠 것으로 낸 기준(N7~N14)대로 말투(차트·규정·임상어)로 다시 쓴다. → C1~C13.
10. **정답과 같은 뜻의 오답** — w-walk 오답 `이동하다`는 walk의 기본 뜻이라 듣고 뜻 고르기에서 오히려 그쪽이 정답처럼 보임, w-candle 오답 `향초`는 초의 한 종류. → W1·W2.
11. **틀린 ko** — w-closely `가까이서`(watch/listen closely = 주의 깊게), w-scared `무서운`(= scary; 형제 core-family-or D15와 같음), w-other `서로`(other 혼자로는 ‘다른’; each other를 두 카드로 쪼갬). → W3·W9·W8.
12. **ko에 영어 정답이 드러남** — 영어 고르기 카드에 ko가 보이므로 `회복실(PACU)`·`즉시(right away)`·`당연히(of course)`는 답을 그대로 보여 주고 `잡다(got you)`도 거의 보여 줌. → W4~W7.
13. **decoy로 정답의 다른 철자** — w-anesthesia decoy `ana`로 `anaesthesia`(영국식 맞춤법)를 조립할 수 있어 조각 맞추기에서 정답이 둘. 소아 단어 decoy가 비속어 `fanny`·`tiddy`를 만듦. → W20~W22.

---

## 3. 고칠 것 — 단어(v45 필드·결정 11)

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| W1 ★ | w-walk `distractorsKo` `[보고하다, 이동하다]` | `이동하다`는 walk의 기본 뜻(걷다·이동하다)이라 듣고 뜻 고르기에서 정답 `안내하다`보다 더 정답처럼 보임 | `[보고하다, 요약하다]` |
| W2 ★ | w-candle `distractorsKo` `[성냥, 향초]` | 향초는 초의 한 종류 — 정답 둘 | `[성냥, 전구]` |
| W3 ★ [사실·틀린 ko] | w-closely `ko` 가까이서 | watch/listen closely는 ‘주의 깊게·면밀히’(5.1 `watching you closely`, 8.2 `listen to you closely`). ‘가까이서’는 다른 뜻 | ko `주의 깊게`, distractorsKo `[대충, 가끔]`(4:2:2 — 3자 이내), cue `놓치는 것이 없도록 신경을 바짝 기울여 살피거나 들을 때`. exKo는 5.1 새 ko(KO3)와 같게. changes `{kind: word, id: w-closely, fields: [ko]}`. 문장 ko 5.1·8.2는 KO3·KO4, 뉘앙스 slider 5 exKo `회복실에서 간호사가 가까이서 지켜볼 거예요` → `…주의 깊게 지켜볼 거예요`, slider 5 why `가까이서 계속 관찰하지만` → `주의 깊게 계속 관찰하지만` |
| W4 ★ | w-pacu `ko` `회복실(PACU)` · distractorsKo `[응급실(ER), 중환자실(ICU)]` | 영어 고르기 카드에 ko가 보이므로 답 `PACU`가 그대로 드러남 | ko `마취 후 회복실`, distractorsKo `[응급실, 중환자실]`(6:3:4 — 3자 이내). changes `fields: [ko]` |
| W5 ★ | w-away `ko` `즉시(right away)` | 답 노출. 헤드워드 away는 혼자서 ‘즉시’가 아님(16.4 `right away`뿐) — core-safety-or가 `right away`로 바꾼 것과 같은 이유 | en `right away`, ipa `/raɪt əˈweɪ/`, chips `[[right], [a, way]]`, decoyChips `[an, wag]` 그대로, distractorsEn `[right there, far away]`, ko `즉시`, distractorsKo `[나중에, 천천히]`, cue `미루지 않고 지금 당장 — 팀에 알리는 일을 늦추지 않을 때`. example 그대로. `word_appears` 통과 확인. changes `fields: [en, ipa, ko]` |
| W6 ★ | w-course `ko` `당연히(of course)` | 답 노출. of course는 간호사가 이미 아는 말 | **word-remove** w-course, 9.0 words `[w-need, w-pray]`(상황 9 단어 12→11). changes `{kind: word-remove, id: w-course}` + `{kind: sentence, situation: 종교·문화적 요구, index: 0, fields: [words]}`. (남기려면 en `of course`, ko `물론이죠`, distractorsKo `[글쎄요, 안 돼요]`) |
| W7 | w-get `ko` `잡다(got you)` · distractorsKo `[놓치다(lost you), 보내다(sent you)]` | ko의 `got`이 답 `get`을 거의 보여 줌 | ko `붙잡다`, distractorsKo `[놓치다, 내보내다]`. changes `fields: [ko]` |
| W8 [사실·틀린 ko] | w-each `ko` 각자 · w-other `ko` 서로 | 문장은 13.0 `each other` 하나뿐인데 두 카드로 쪼갬. other 혼자는 ‘서로’가 아님 | **w-each** → en `each other`, ipa `/iːtʃ ˈʌðər/`, ko `서로`, chips `[[each], [oth, er]]`, decoyChips `[eech, ath]`, distractorsEn `[each one, every other]`, distractorsKo `[혼자, 모두]`, cue `둘 이상이 주고받는 사이를 가리키는 말 — 통역사를 두고 환자와 간호사가 이렇게 알아듣는다`. **w-other word-remove**, 13.0 words `[w-bring, w-interpreter, w-understand, w-each, w-clearly]`. `word_appears('…each other clearly', 'each other')` 통과. changes `{kind: word, id: w-each, fields: [en, ipa, ko]}`·`{kind: word-remove, id: w-other}`·13.0 `fields: [words]` |
| W9 ★ [사실·틀린 ko] | w-scared `ko` 무서운 | 무서운 = scary(무서운 영화). scared는 ‘겁먹은’ — 형제 core-family-or D15와 같은 고침 | ko `겁먹은`(distractorsKo `[화난, 지루한]` 그대로). 문장 2.3 ko `수술 전에 무서운 건 괜찮아요`는 ‘무서워하는 것’으로 읽혀 자연스러우니 둠. changes `fields: [ko]` |
| W10 ★ (결정 11) | w-breathe 태그 · example | w-breath를 새로 만들고도 같은 낱말 `breath`에 w-breathe를 남김: 3.5·15.4·18.4는 **한 낱말에 두 카드**, 3.0 `a slow breath`·19.2 `slow breaths`는 명사인데 w-breathe(동사 ‘숨쉬다’)만. w-breathe example도 3.0(명사 breath) | 3.0 `[w-slow, w-breath, w-together, w-nose]` · 3.5 `[w-relax, w-more, w-breath]` · 15.4 `[w-relax, w-breath]` · 18.4 `[w-slow, w-breath]` · 19.2 `[w-slow, w-breath]`. w-breathe example `Let's breathe together slowly, in and out.` · exKo `천천히, 들이쉬고 내쉬면서 함께 숨을 쉬어 봐요.`(15.1). 모의 반영: 상황 3·15·18·19 뉘앙스 `words`의 w-breathe는 3.1·3.4·15.1·18.1~18.3에 남아 V15 0, 상황 18 단어 8개(하한). changes 문장 5건 `fields: [words]` + w-breathe `fields: [example]` |
| W11 (결정 11) | w-feeling(ko 감정) 태그 | 6문장 중 4문장이 동사 `you're feeling`·`feeling unheard`(2.2·2.4·8.3·17.0) — 은행에 w-feel(느끼다)이 있음 | 2.2 `[w-tell, w-feel]` · 2.4 `[w-hide, w-feel]` · 8.3 `[w-surgery, w-feel]` · 17.0 `[w-glad, w-tell, w-feel]`. w-feeling은 2.1·15.2(명사)에 남음. 상황 2 뉘앙스의 w-feeling은 2.1에 있어 V15 0. `word_appears(…feeling…, 'feel')` 4문장 모두 통과. changes 4건 |
| W12 (결정 11) | 뜻이 다른 태그 | 10.0 `I can tell`(알아차리다)에 w-tell(말하다)·`you've done`(do의 과거분사)에 w-done(끝난) · 10.4 `the most important points`(요점)에 w-point(시점) · 1.2 `come right back`(돌아오다)에 w-back(안쪽으로, 저작자도 적음) · (약) 14.4 `The team is moving`(움직이다)에 w-move(옮기다) · (약) 20.0 `how much pain you're carrying`(마음의 아픔)에 w-pain(통증) | 10.0 `[w-research]` · 10.4 `[w-cover, w-most, w-important, w-together, w-first]` · 1.2 `[w-update, w-change]` · 14.4 `[w-team, w-quickly, w-safely]` · 20.0 `[w-hear, w-much, w-carry]`. 모의 반영: 상황 1 단어 9 · 10: 16 · 14: 20 · 20: 12, 뉘앙스 V15 0. changes 5건 `fields: [words]` |
| W13 (권장, 결정 11 헤드워드) | w-wear `wear` ko `(효과가) 사라지다` | ko가 `wear off`의 뜻이고 cue도 “off와 함께” — 단독 wear(입다)와 다름. core-safety-or W20(loud→out loud)과 같은 이유 | en `wear off`, ipa `/wɛr ɔf/`, chips `[[wear], ["off"]]`(따옴표 — V11), decoyChips `[bear]`, distractorsEn `[wear on, ward off]`, cue `약이나 마취의 힘이 시간이 지나며 옅어져 없어질 때 쓰는 구동사`. `word_appears('…wears off.', 'wear off')` 통과. changes `fields: [en, ipa]` |
| W14 | w-check `distractorsEn` `[cheek, chick]` | `chick`은 젊은 여성을 낮춰 부르는 속어로 쓰임(core-safety-or W19가 decoyChips에서 뺀 말). `cheek`은 명사 | `[chuck, cheer]`(둘 다 동사, cue “들러서 살펴보는 일”에 안 맞음) |
| W15 (약) | 두 오답이 같은 뜻 — 정답이 홀로 남음 | w-rare `[흔한, 잦은]` · w-exactly `[대략, 거의]` · w-let `[막다, 금지하다]` · w-hold `[던지다(내던지다), 놓다(내려놓다)]` · w-right `[의무, 책임]` · w-start `[끝나다, 멈추다]` · w-fast `[복용하다, 섭취하다]` · w-rush `[휴식, 멈춤]` | rare `[흔한, 위험한]` · exactly `[대략, 나중에]` · let `[막다, 미루다]` · hold `[던지다(내던지다), 숨기다(감추다)]` · right `[의무, 혜택]` · start `[끝나다, 줄어들다]` · fast `[복용하다, 운동하다]` · rush `[휴식, 실수]` (모두 길이 1.25배·3자 이내) |
| W16 (약) | cue가 ko를 되풀이 | watch(지켜보는)·moment(순간)·start(시작)·often(자주)·alone(혼자)·support(지지)·shake(떨리)·talk(이야기)·quickly(재빠르게)·breath(숨)·level(정도) | watch `회복실 간호사가 깨어나는 환자 곁에서 눈을 떼지 않고 하는 일` · moment `아프기 시작한 바로 그때를 짚어 말할 때 — 그때 곧바로 알려 달라고 한다` · start `통증이 처음 생겨날 때를 가리키는 동사 — 그때 바로 말해 달라고 한다` · often `통증을 한두 번이 아니라 여러 차례 되풀이해 살피겠다고 할 때` · alone `곁에 아무도 없이 홀로 견디는 처지 — 그렇지 않다고 안심시킬 때` · support `힘든 사람 곁에서 버팀목이 되어 주는 도움 — 원목·상담팀이 주는 것` · shake `긴장해서 손이 가늘게 바들바들하는 모양` · talk `말없이 있던 환자가 마음이 내킬 때 꺼내는 대화` · quickly `팀이 지체 없이 서둘러 움직이는 모양 — 안전한 범위 안에서` · breath `들이쉬고 내쉬는 한 번의 공기 — 하나씩 세며 천천히 쉰다` · level `통증이 0부터 10까지 어디쯤인지 나타내는 값` |
| W17 (약) | decoyChips `cur`(모욕어, 형제 core-family-or W4) | w-control `[cur, tral]` · w-carry `[cur, ri]` | control `[com, tral]` · carry `[kar, ri]` |
| W18 (약, 결정 11 example) | w-great·w-few·w-more `example` | `You're doing great, let's do that a few more times.`(쉼표 이음)가 KP 3.2 `You're doing great — let's do that a few more times.`와 다름 | example을 KP 글자 그대로. exKo 그대로. changes 3건 `fields: [example]` |
| W19 (S로 생기는 것) | 고아가 되는 단어 | S1로 w-fight(19.3뿐), S4로 w-extremely·w-rare(7.3뿐)가 어느 문장에도 안 쓰임 | **word-remove** w-fight·w-extremely·w-rare (changes 3건). S2·S3·S6 문장을 example로 쓰는 w-finger·w-tingle(18.3)·w-explain·w-language(13.3)·w-alone(15.3)은 example·exKo를 새 문장으로. 삭제 수: 저작자 16 + 이 검토 5(course·other·fight·extremely·rare) = 21/210(10%)로 ‘단어의 1할 안쪽이 보통’(TASK 6·결정 11)에 닿음. ‘쉬운 단어 목록 밖 판단분 10개 이하’(TASK 38행)는 저작자 4 + course 1 = 5개로 안 넘음(other는 합침, fight·extremely·rare는 문장을 고쳐 생긴 고아라 판단분이 아님). K1·K2까지 바꾸면 25/210(12%) |
| W20 ★ | w-anesthesia `decoyChips` `[ana, thy]` | `ana`+`es`+`the`+`sia` = `anaesthesia` — 영국식 맞춤법으로 **맞는 철자**라 조각 맞추기에서 정답이 둘(사전 대조 스크립트로 찾음) | `[in, thy]`(조합해도 단어가 안 됨 — `check_word_v45` 통과) |
| W21 | w-funny `decoyChips` `[fan, ni]` | `fan`+`ny` = `fanny`(영국 비속어·미국 속어) — 소아 놀이 상황 단어 | `[fon, ni]` |
| W22 (약) | w-teddy `decoyChips` `[tid, bore]` | `tid`+`dy` = `tiddy`(가슴을 뜻하는 속어로 쓰임) — 소아 놀이 상황 단어 | `[tad, bore]` |
| W23 (약) | w-ensure `decoyChips` `[in, shore]` | `in`+`sure` = `insure` — 미국 영어에서 ensure의 이형으로도 씀(정답에 가까움). K2로 단어가 빠지면 해당 없음 | `[an, shore]` |

---

## 4. 고칠 것 — 뉘앙스

### 4-1. slider·swap

| # | 어디 | 문제 | 고칠 것 |
|---|---|---|---|
| N1 ★ [사실] | 상황 3 slider | 정답 [2] `keep going until you feel steadier`인데 [1] `Try a couple more, then we'll see how you feel`도 맞음. why “횟수를 못 박아 두면 환자가 기준에 맞추려 애써요”는 근거 없고, KP 3.2·이 문항 example(`…a few more times`)을 오답 쪽으로 만듦 | scale `["No, one round was plenty for now", "Maybe one more, and then let's stop", "Yes, let's do a few more together"]`(32·35·33자), answerAt `2`. why `효과가 있다는 환자에게는 몇 번 더 함께 하자고 격려해요. 여기서 멈추거나 한 번만 더 하고 끝내면 막 생긴 효과를 놓쳐요. 어지럽거나 숨이 더 가빠지면 바로 말해 달라고 해요.` example·exKo 그대로 |
| N2 ★ | 상황 6 slider | 순서 `stay tough(참으라) → I promise almost nothing(장담) → Tell us…(정답)` — 정답(가운데 말)이 끝 칸이고 축이 깨짐 | scale `["Tell us your pain level, and we'll adjust", "We'll make sure you barely feel any pain", "I promise you won't feel any pain at all"]`(41·40·40자), answerAt `0`. why `통증이 걱정인 환자에게는 아프면 말하고 그에 맞춰 조절한다는 실제 계획이 도움이 돼요. '거의 못 느끼게 하겠다', '전혀 안 아플 거라고 약속한다'는 간호사가 보장할 수 없는 약속이에요.` |
| N3 ★ | 상황 12 slider | 순서 `아프다(겁줌) → 아무것도 안 아파, 약속(장담) → 냄새·곁에(정답)` 깨짐. cue `five-year-old`는 정본 persona(Mia, 7세)와 다름. why “지킬 수 없는 ‘절대 안 아파’”가 KP 12.0 `it doesn't hurt at all`(공기 자체는 아프지 않음 — 사실)과 부딪혀 보임 | cue `A scared seven-year-old asks, "Will it hurt?"`. scale `["Yes, it hurts a lot, but you have to be brave", "It smells funny, but I'll stay with you", "No, nothing will hurt at all, and I promise"]`, answerAt `1`. why `아이에게 겁을 주지도, '아무것도 안 아파, 약속해'처럼 깨어난 뒤의 아픔까지 장담하지도 않아요. 냄새 나는 공기 자체는 아프지 않으니, 느끼게 될 것(이상한 냄새)을 쉽게 말하고 곁에 있겠다고 해요.` |
| N4 ★ | 상황 13 slider | 세 보기(통역사·크게 말하기·가족 통역)가 한 축 위에 있지 않음 | scale `["Keep going, since she keeps saying yes", "Ask a family member to translate for now", "Stop and bring in a qualified interpreter"]`(이해 확보를 얼마나 하나), answerAt `2`. why `'예, 예'만 하는 것은 알아들었다는 뜻이 아닐 수 있어요. 그대로 진행하면 이해 없이 넘어가고, 가족이 통역하면 내용이 빠지거나 바뀔 수 있어요. 멈추고 자격 있는 의료 통역사(전화·화상 포함)를 불러요.` |
| N5 ★ | 상황 17 slider | [2] `keep this just between the two of us`(비밀)는 [1]보다 ‘센’ 말이 아님 — 축 없음. 비밀 약속은 swap 17이 이미 가르침 | scale `["Everyone feels that way before surgery, and you'll feel better afterward", "I'm glad you told me. I'll stay and get help now", "That's alarming, so I'm canceling your surgery right now"]`, answerAt `1`. why `이런 말은 가볍게 넘기지 않아요. 말해 줘서 고맙다고 하고, 환자 곁에 머문 채 도움을 요청해요. '누구나 그렇다'며 넘기면 위험 신호를 놓치고, 간호사가 먼저 수술을 취소하겠다고 하면 겁을 주고 팀이 함께 판단할 일을 앞질러요.` |
| N6 ★ | 상황 18 slider | 순서 `심각하다 → 아무것도 아니다 → 정답` 깨짐 | scale `["It's nothing at all, just ignore it and it will go away", "Fast breathing can cause that; let's slow down", "That's a sign that something serious is happening to you"]`, answerAt `1`. why 그대로 |
| N7 ★ | 상황 19 slider | 순서 `곁에(정답) → 팔 누르기(신체 제압) → 단호히 말하기` — 신체 제압이 말보다 셈. 정본 persona Derek Hall은 남성인데 her | scale `["Stay beside him, speak calmly, let anesthesia lead", "Tell him firmly that he needs to stop fighting it now", "Hold his arms down firmly so the mask stays in place"]`, answerAt `0`. why 그대로. S1을 반영하면 words `[w-beside, w-stay]`(w-fight·w-let이 상황 19 문장에서 빠짐 — 모의 반영 확인) |
| N8 ★ | 상황 20 slider | [2] `Your doctors can explain your options and odds again`은 의사에게 연결하는 말이라 오너 기준으로 맞는 말 — 정답 둘. why 끝 “병의 경과와 선택지는 의사가 설명해요”가 그 보기를 지지 | scale [2] `I'd feel the same way — it really does sound hopeless`(53자). why `간호사는 예후를 풀이하거나 '이겨 낼 수 있다'고 장담하지 않고, '정말 가망 없어 보인다'며 절망에 맞장구치지도 않아요. 무게를 들어 주고 혼자가 아니라고 말해요. 병의 경과와 선택지는 의사가 설명해요.` |
| N9 (약) | 상황 7 slider | [1] `That simply can't happen here, and I promise you that for sure`(보장)이 [2] `there is truly nothing at all for you to worry about`(가볍게 넘김)보다 셈 — 순서 뒤바뀜 | [1]·[2] 자리 바꿈, answerAt `0` 그대로 |
| N10 ★ [사실] | 상황 13 swap 정답 `Do you understand everything so far?` | 예/아니오 질문 — 같은 상황 slider cue(“yes, yes”만 함)가 바로 이것이 안 되는 이유. 이해 확인은 teach-back | answer·`options[1]`·notes 키 `Can you tell me what you understand so far?` · note `환자에게 직접, 자기 말로 답하게 묻는다. '예'로 끝나지 않아 정말 이해했는지 알 수 있고, 통역사가 그대로 옮긴다.` · ko `지금까지 이해하신 걸 말씀해 주시겠어요?` · why `통역을 쓸 때도 환자를 보고 직접 말하고, 예·아니오로 끝나지 않게 물어 이해를 확인해요. 환자를 '그녀'로 부르며 통역사에게 말하면 환자가 소외돼요.` (words 그대로) |
| N11 | 상황 4 swap `who` `간호사 → 보호자 · 대기 안내` | 보기 셋이 모두 `Your husband…`·`He'll wait…`로 남편을 3인칭으로 — 듣는 사람이 보호자(남편)면 그 앞에서 3인칭. 상황은 환자(아내)가 묻는 장면이고 ko도 `남편분은…` | who `간호사 → 환자 · 남편 대기 안내` |
| N12 (약) [사실] | 상황 18 swap note `Just hold your breath for a bit.` | “안전하지도 않다”는 과장(짧은 숨 참기가 위험하다는 근거 없음) | `숨을 참으라는 말은 숨이 가쁜 사람을 더 불안하게 하고, 속도를 천천히 맞추는 방법을 알려 주지 않는다.` |
| N13 (약) | 상황 9 swap ko `물론이죠. 기도하실 수 있게 팀에 말해 둘게요` | 정답 en의 `privacy`가 빠짐 | `물론이죠. 기도하실 동안 따로 계실 수 있게 팀에 말해 둘게요` |
| N14 (약) | 남성 환자 상황의 she/her(정본 persona 성별) | 0 context 장면3 `she has no questions` · 3 context 장면3 `coaching her … ready for her` · 5 context 장면3 `She's starting to wake up … when she's ready` · 9 context 장면3 `her request` · 11 context 장면3 `She's been very quiet … on her` · 14 context 장면3 `she's been NPO` (19 slider는 N7) | 각각 he/him/his로. 13(Rosa)·15(Nicole)·2·6·8·12·20은 여성이라 그대로 |
| N15 (약) | slider 정답이 혼자 가장 짧음 | 21개 중 11개에서 정답이 가장 짧고(우연이면 7), 그중 5개는 4자 이상 차이 — 읽지 않고 ‘가장 짧은 것’으로 고를 수 있음(형제 core-family-or N25의 반대 꼴) | 1 [0] `I don't know yet; I'll update you when I do`(43 — 44·41 사이) · 14 [1] `No, it isn't — the schedule just shifted a bit`(46 — 45·46) · 16 [0] `I'll respect that, and I'll tell your surgeon now`(48), [1] `Surgery is the safest choice, so please reconsider`(50), [2] `It's too late to change your mind — we're ready`(47) · 17(N5 반영 뒤) [0] `Everyone feels that way, and you'll feel better after`(53), [1] `I'm really glad you told me. I'll stay and get help now`(55) · 18(N6 반영 뒤) [0] `It's nothing, just ignore it and it'll go away`(46), [2] `That means something serious is happening to you`(48). why는 그대로 맞음 |

### 4-2. context — 핸드오프 모양(v46 7번)

21개 모두 `word`가 세 장면 `en`에 있다(W14 0). 어색한 장면 위치 0:7 · 1:7 · 2:7. 그러나 **어색한 장면이 ‘같은 뜻을 이 듣는 사람에게 안 맞는 말투로’가 아니라 무례·거절·협박·떠넘김(어디서 해도 틀린 말)인 것이 12개, 정직한 안내를 어색하다고 한 것 1개**다. 형제 core-family-or 검토(N7~N14)와 같은 기준으로, 어색한 장면을 **같은 뜻을 차트·규정·임상 말투로 환자에게 한 말**로 다시 쓴다. `who` 꼬리표도 말투에 맞춘다(base에 뉘앙스가 없어 `who`도 새 필드). `fix`는 13개 모두 그대로 써도 된다. 모양이 맞는 것: 0(서두르며 줄임말)·1(공지 투)·3(다그침+‘과호흡’)·6(차트 투)·7(겁주는 임상어 목록)·12(아이에게 차트 투)·13(통역사에게 3인칭)·18(임상어).

| # | 상황·word | 지금 어색한 장면 | 새 장면 `who` · `en` | 새 why |
|---|---|---|---|---|
| C1 | 2 feeling | `Your feelings are irrational; there's nothing to be scared of.`(판정·부정) | `환자에게 (차트 투로)` · `Your feelings are consistent with normal preoperative anxiety.` | `뜻은 셋 다 '감정'이에요. 팀과 차트에는 관찰한 것을 짧게 적지만, 환자에게 '수술 전 불안의 정상 범위' 같은 평가 말투로 말하면 기록을 읽어 주는 것처럼 차갑게 들려요. 감정이 이해된다고 쉬운 말로 먼저 말해요.` |
| C2 | 4 wait | `You can't wait here. Go wait in the lounge until somebody calls you.`(내쫓음) | `남편분에게 (규정 투로)` · `Per visitor policy, family must wait in the designated surgical waiting area.` | `뜻은 셋 다 '기다리다'예요. 차트에는 사실만 적지만, 걱정하는 가족에게 규정 문구를 그대로 읽듯 말하면 내쫓기는 느낌을 줘요. 갈 곳과 그곳에서 소식을 어떻게 받는지를 부드럽게 말해요.` |
| C3 ★ [사실] | 5 wake | `You'll wake groggy and confused, and you might not remember a thing.`(정직한 수술 전 안내), who `환자에게 (겁먹지 않게)` | `환자에게 (의료진 말투로)` · `You'll wake in PACU post-extubation and be monitored per protocol.` | `뜻은 셋 다 '깨어나다'예요. 의료진끼리는 시각과 상태를 정확히 말하지만, 환자에게 'PACU·발관·프로토콜' 같은 말로 설명하면 무슨 일이 일어나는지 알 수 없어 불안해요. 깨어나는 곳과 곁에 누가 있는지를 쉬운 말로 알려 줘요. 깨어날 때 멍할 수 있다는 것도 미리 알려 주면 좋아요.` |
| C4 | 8 experience | `…but that's in the past, so let's move on.`(지워 버림) | `환자에게 (차트 투로)` · `Your prior surgical experience reflects inadequate postoperative analgesia.` | `뜻은 셋 다 '경험'이에요. 차트와 팀에는 사실만 간단히 전해요. 하지만 환자에게 '부적절한 수술 후 진통' 같은 기록 말투로 말하면 겪은 일을 평가 항목처럼 다루는 거예요. 어떤 일이었는지 듣고 싶다고 말해요.` |
| C5 | 9 respect | `…we treat everyone the same here, so no special requests.`(거절) | `같은 환자에게 (규정 투로)` · `We respect patient religious preferences; accommodations are documented in the care plan.` | `뜻은 셋 다 '존중하다'예요. 동료에게는 요청을 지켜 달라고 말하면 되지만, 환자에게 '종교적 선호는 계획에 기록된다'는 식의 규정 말투로 답하면 존중이 아니라 절차로 들려요. 필요한 것을 직접 물어 도울 길을 열어요.` |
| C6 | 10 detail | `That's too much detail for me. I'm a nurse, so stop asking me.`(막음) | `같은 환자에게 (행정 말투로)` · `Procedure-specific detail on complication rates is outside nursing scope.` | `뜻은 셋 다 '세부 사항'이에요. 차트에는 요청과 조치를 적으면 되지만, 환자에게 '간호 업무 범위 밖' 같은 행정 말로 답하면 질문이 막히고 떠넘기는 느낌이에요. 질문을 인정하고 알맞은 사람에게 이어 줘요.` |
| C7 | 11 quiet | `Why are you so quiet? You need to start talking.`(압박) | `환자에게 (차트 투로)` · `You're quiet and withdrawn, which suggests moderate pre-op anxiety.` | `뜻은 셋 다 '조용한'이에요. 차트와 동료에게는 관찰한 사실을 말하지만, 환자에게 '위축됨·중등도 불안'처럼 평가를 읽어 주면 관찰당한다고 느껴 더 닫혀요. 조용해도 괜찮다고 먼저 말해요.` |
| C8 | 14 delay | `There's a delay. Nothing I can do about it, so you'll just have to wait.`(방치) | `환자에게 (수술실 말투로)` · `There's a delay — the prior case exceeded its block time, so your start time is TBD.` | `뜻은 셋 다 '지연'이에요. 차트와 마취팀에는 사실과 금식 시간을 정확히 전해요. 그러나 환자에게 '블록 시간 초과·TBD' 같은 수술실 말을 쓰면 알아듣기 어렵고 차갑게 들려요. 쉬운 말로 이유와 다음에 알려 줄 때를 말해요.` |
| C9 | 15 voice | `Your voice is shaking. Calm down right now or we'll have to stop.`(협박, voice가 환자 목소리로 바뀜) | `같은 환자에게 (임상어로)` · `Use my voice as a grounding cue to regulate your respiratory rate.` | `뜻은 셋 다 '목소리'예요. 동료에게는 상황을 급히 전하면 되지만, 공황 중인 환자에게 '그라운딩 신호·호흡수 조절' 같은 말을 하면 알아들을 여유가 없어요. 짧고 쉬운 말로 목소리를 닻처럼 쓰고 곁에 있다고 말해요.` |
| C10 | 16 decision | `That's a bad decision, and everyone here is going to be upset with you.`(압박·죄책감) | `환자에게 (법률 문서 투로)` · `Your decision constitutes a withdrawal of informed consent, which will be documented.` | `뜻은 셋 다 '결정'이에요. 차트에는 환자의 결정을 그대로 적고 집도의에게 알려요. 하지만 환자 앞에서 '사전 동의 철회에 해당한다' 같은 법률 말투로 말하면 겁을 주고 대화를 닫아요. 결정이 환자 몫임을 쉬운 말로 인정하고 다음 할 일을 말해요.` |
| C11 | 17 support | `You'll get support after surgery. Right now we need to stay on schedule.`(미룸) | `환자에게 (절차 투로)` · `Per protocol, support services will be consulted pending your risk screen.` | `뜻은 셋 다 '지지·도움'이에요. 차트와 상급자에게는 사실과 필요를 짧고 급하게 전해요. 하지만 절망을 털어놓은 환자에게 '프로토콜·위험 선별' 같은 절차 말로 답하면 사람이 아니라 사례로 다뤄진다고 느껴요. 지금 곁에서 연결해 주겠다고 쉬운 말로 말해요.` |
| C12 | 19 mask | `Hold still and keep the mask on, or we'll have to cancel.`(협박) | `환자에게 (의료진 말투로)` · `The mask is for preoxygenation before the induction agent is pushed.` | `뜻은 셋 다 '마스크'예요. 차트에는 일어난 일만 적지만, 저항하는 환자에게 '전산소화·유도제 주입' 같은 말을 하면 무엇이 일어나는지 더 무서워져요. 낯선 느낌을 인정하고 곁에 있다고 쉬운 말로 말해요.` |
| C13 | 20 support | `Support? There's a support team, and you can call them yourself after surgery.`(떠넘김) | `환자에게 (의료진 말투로)` · `Spiritual care support can be consulted per your goals-of-care documentation.` | `뜻은 셋 다 '지지·지원'이에요. 차트와 원목에게는 상황을 간단히 전해요. 하지만 울고 있는 환자에게 '영적 돌봄 자문·치료 목표 기록' 같은 말을 하면 서류 절차로 들려요. 지금 연결하고 곁에 있겠다고 쉬운 말로 말해요.` |
| C14 (약) | ko·why 어긋남 | 7 `monitor` ko `감시하다` ↔ why “뜻은 셋 다 ‘지켜보다’” · 18 `tingle` ko `저리다`(동사) ↔ 세 장면 모두 명사(`A tingle`·`That tingle`·`a tingle`), why “‘저림’” · 20 why “‘지지 지원’”(가운뎃점 빠짐) | 7 why 첫 문장 `뜻은 셋 다 '감시하다(계속 지켜보다)'예요.` · 18 context ko `저림` · 20 why `'지지·지원'` (C13 반영 시 이미 고침) | — |
| C15 (약) | 13 interpreter fix | `(Looking at her) The team will come for you soon…` — 무대 지시가 en에 들어감 | fix `The team will come for you soon. Do you have any questions?`(환자를 보고 말한다는 것은 why가 설명) | — |

**덧붙임(고칠 것 아님):** 0 `walk`는 세 장면 중 둘이 명사 `walk-through`라 word·ko(`안내하다`)가 동사와 조금 어긋나지만 why가 ‘순서를 안내하다’로 묶어 둠 — 유지. context word가 대부분 일반어(feeling·wait·pain·quiet·voice 등)인 것은 core-safety-or·core-language-or와 같은 판단으로 **유지 권고**(세 장면이 같은 말을 자연스럽게 공유하면 허용, TASK 9).

### 4-3. swap `ko`
21개 모두 `before[0]`·`before[2]`가 빈 문자열(문장 통째 고르기)이고 `before[1]`은 오답 보기 안에 있다. 정답 칸 0:7·1:7·2:7. ko는 21개 모두 정답 문장의 뜻과 맞는다 — 고칠 것은 13(N10에서 정답이 바뀜)·9(N13, privacy 빠짐)뿐. 4는 ko는 맞고 `who`만(N11).

---

## 5. 고칠 것 — 문장(keyPhrase 아닌 것)·ko

### 5-1. 비KP 문장 (대안 chunks는 모두 `verify_lesson_content`의 `chunks_join`·`meaningful_chunks`/`min_chunks_for`·`dangling_chunks`로 V5·V8·V9 확인, words는 `word_appears` 확인)

| # | 문장 | 문제 | 고칠 것 | 딸린 것 |
|---|---|---|---|---|
| S1 ★ [안전] | 유도 중 극도 저항 #3 `You don't have to fight it, just let it happen.` | “just let it happen”은 강요를 떠올리게 하는 말투이고, “No — take it off”라고 하는 환자에게 ‘맞서지 말라’는 것은 그 말을 꺾는 말. 계속할지 멈출지는 마취팀이 정하고 간호사는 두려움을 인정하고 듣는다(slider 19 정답 `let anesthesia lead`와 같은 방향). (검토자 판단: 깨어 있는 성인의 ‘싫다’를 거부 의사로 봄. 같은 장면 KP 19.0 `…just look at me`는 환자에게 포기하라는 말이 아니라 시선을 모으는 그라운딩이라 유지 — K10. 상황 19 seed가 ‘저항 속에서 안전 확보’로 짜인 것은 §9 끝에 보고) | en `It's okay to be scared — tell me what's scaring you.` · ko `무서우셔도 괜찮아요 — 뭐가 무서운지 말씀해 주세요.` · chunks `["It's okay", "to be scared", "— tell me", "what's scaring you", "."]` · words `[w-okay, w-scared, w-tell]` | **B가 v46 필드 새로.** w-fight 고아 → word-remove(W19). slider 19 words `[w-beside, w-stay]`(N7). 상황 19 단어 14개 유지(모의 반영). order 19 줄 4 `You don't have to fight it, we're staying beside you the whole time.`도 B가 함께(§10). changes `fields: [en, ko, chunks, words]` |
| S2 [범위] | 과호흡 진정 요구 #3 `Your fingers tingle because you're breathing fast.` | 원인을 단정(저림은 다른 원인일 수 있음) — 저작자 지적 동의. slider 18도 `can cause` | en `Breathing fast can make your fingers tingle.` · ko `숨을 빠르게 쉬면 손가락이 저릴 수 있어요.` · chunks `["Breathing fast", "can make", "your fingers", "tingle", "."]` · words `[w-breathe, w-finger, w-tingle]` | B가 v46 필드 새로. w-finger·w-tingle example·exKo를 새 문장으로. order 18 줄 3 `…your fingers may tingle because you're breathing fast.`도 B가 `because` 단정을 덜게 |
| S3 [사실] | 통역 통한 불안 완화 #3 `The interpreter will explain everything in your language.` | 통역사는 설명하지 않고 말을 옮긴다(core-language-or 결정: 설명할 사람이 통역을 통해 직접) | en `I'll explain everything, and the interpreter will tell you in your language.` · ko `제가 모두 설명하면 통역사가 환자분 언어로 전해 드릴 거예요.` · chunks `["I'll explain", "everything", ", and the interpreter", "will tell you", "in your language", "."]` · words `[w-explain, w-interpreter, w-tell, w-language]` | B가 v46 필드 새로. w-explain·w-language example·exKo. order 13 줄 2(같은 문장)도 B가 |
| S4 [범위] | 마취 각성 못할까 두려움 #3 `Not waking up is extremely rare with modern monitoring.` | 마취 위험의 크기 설명은 마취과 몫 — 저작자 지적 동의(slider 7 why도 “위험에 대한 구체적인 설명은 마취과 의사가 해요”) | en `I can ask the anesthesia team to come talk with you about it.` · ko `마취팀이 와서 그 이야기를 직접 해 드리도록 부탁할 수 있어요.` · chunks `["I can ask", "the anesthesia team", "to come talk with you", "about it", "."]` · words `[w-ask, w-anesthesia, w-team, w-talk]` | B가 v46 필드 새로. w-extremely·w-rare 고아 → word-remove(W19). w-modern은 7.1에 남음(K1을 바꾸면 그때 고아). 상황 7 단어 19개(모의 반영) |
| S5 [약속] | 수술 절차 간단 설명 #4 `I'll be right here with you the whole time.` | 대기실 간호사는 수술실 팀에 넘기므로 ‘내내’는 못 지킴 — 저작자 지적 동의 | en `I'll be right here with you until we go back.` · ko `들어가기 전까지 제가 바로 옆에 있을게요.` · chunks `["I'll be", "right here", "with you", "until we go back", "."]` · words `[w-back]`(go back = 안쪽 수술 구역으로 — w-back ko와 맞음) | B가 v46 필드 새로. 이 문장을 example로 쓰는 단어 없음 |
| S6 (약) [약속] | 극심한 공황 발작 #3 `You're not alone, and this will pass soon.` | `soon`이 시간 약속(공황이 아닌 신체 원인일 수도) — 저작자 지적 동의. `this will pass`는 KP 15.2와 같은 말이라 둠 | en `You're not alone, and this will pass.` · ko `혼자가 아니에요, 이건 지나갈 거예요.` · chunks `["You're not alone", ", and this", "will pass", "."]` · words `[w-alone, w-pass]`(w-soon 빠짐 — 상황 15 뉘앙스가 안 씀) | B가 v46 필드 새로. w-alone example·exKo. order 15 줄 4(같은 문장)도 B가 |
| S7 | chunks 구 경계(비KP) | 0.5 `one step / at a time` · 1.4 `waiting is / the hardest part`(주어+동사 / 보어) · 3.5 `relax a little / more` · 5.4 `We'll let you / know` · 7.4 `and your / breathing`(한정사를 명사에서 뗌) · 14.4 `as they / safely can` · 15.4 `with each / breath out` · 18.4 `Let's slow / everything down / , one breath` · (약) 6.4 `something starts / to hurt` · (약) 8.4 `I'm going to check / on your pain` | 0.5 `["We'll", "take things", "one step at a time", "."]` · 1.4 `["I know", "waiting", "is the hardest part", "."]` · 3.5 `["Each breath", "will help your body", "relax", "a little more", "."]` · 5.4 `["We'll", "let you know", "each step", "as it happens", "."]` · 7.4 `["Someone", "is always watching", "your heart", "and your breathing", "."]` · 14.4 `["The team", "is moving", "as quickly", "as they safely can", "."]` · 15.4 `["Let your body", "relax", "with each breath out", "."]` · 18.4 `["Let's", "slow everything down", ", one breath", "at a time", "."]` · 6.4 `["Please tell us", "the moment", "something", "starts to hurt", "."]` · 8.4 `["I'm going to", "check on your pain", "often", "today", "."]` | changes `fields: [chunks]`. B는 decoy가 새 청크와 같지 않은지만 확인 |

### 5-2. keyPhrase 문장의 ko만 (en·chunks 그대로, changes에 `fields: [ko]`, 그 문장 distractorsKo 둘을 새 ko에 맞춰 다시)

| # | 문장(KP) | 문제 | 새 ko | 딸린 것 |
|---|---|---|---|---|
| KO1 ★ [안전] | 자해 위험 표현 #2 `I'm going to stay with you and bring in someone who can help.` | `모셔올게요`는 자리를 비우고 데려오는 것으로 읽힘 — 자해 위험 환자 곁을 떠나면 안 됨(저작자 지적 동의) | `제가 곁에 있으면서, 도와줄 수 있는 분을 이리 부를게요.` | 이 문장을 example로 쓰는 단어 없음. order 17 줄 3 ko `…도와줄 분을 모셔올게요`도 B가 같게 |
| KO2 | 나쁜 예후 인지 절망 #2 `I'd like to bring in our chaplain and support team to be with you.` | `모셔와서`는 곁을 떠나는 인상(저작자 지적 동의), `지지팀`은 어색한 말, `I'd like to`(하고 싶어요)가 `할게요`로 단정됨 | `원목님과 지원팀을 이리 불러, 곁에 함께 있게 하고 싶어요.` | w-chaplain exKo. order 20 줄 3 ko도 B가 |
| KO3 ★ | 회복 과정 설명 #1 `A nurse will be watching you closely as the anesthesia wears off.` | W3 — `가까이서`는 다른 뜻 | `마취가 풀리는 동안 간호사가 주의 깊게 계속 지켜볼 거예요.` | w-watch·w-closely·w-wear exKo |
| KO4 | 이전 나쁜 수술 경험 #2 `We'll listen to you closely and stay ahead of your pain this time.` | `가까이서 귀 기울이고`(W3), `통증보다 한발 앞서`는 번역투 | `귀 기울여 잘 듣고, 이번에는 통증이 심해지기 전에 미리 대비할게요.` | w-listen·w-ahead exKo |
| KO5 (약) | 마취 각성 못할까 두려움 #0 `The anesthesia team monitors you every second you're asleep.` | `환자님이 잠든 매초를 감시하고 있어요` 번역투 | `잠드신 동안 마취팀이 매 순간 지켜봐요.` | w-monitor·w-second·w-asleep exKo. order 7 줄 1 ko도 B가 |
| KO6 (약) | 소아 놀이 통한 안심 #0 `The sleepy air smells a little funny, but it doesn't hurt at all.` | `졸린 공기`는 ‘졸음을 느끼는 공기’로 읽힘 | `잠 오는 공기는 냄새가 좀 이상하지만, 전혀 아프지 않아요.` | w-sleepy·w-air·w-smell·w-funny exKo. order 12 줄 1 ko도 B가 |

### 5-3. 비KP 문장의 ko만

| # | 문장 | 문제 | 새 ko | 딸린 것 |
|---|---|---|---|---|
| KO7 (약) | 종교·문화적 요구 #3 `Please let me know if you'd like some privacy to pray.` | `사생활이 필요하면` — 이 자리의 privacy는 방해받지 않는 공간 | `기도하실 때 혼자 계실 공간이 필요하면 알려 주세요.` | w-privacy exKo. distractorsKo 둘 다시 |

### 5-4. 변경 목록(`changes-or-preop-anxiety.yaml`, 64건) 판정
- word-remove 16건: 공통 목록 12(time·minute·come·room·family·nurse·body·hand·know·see·today·good) + 판단분 4(take·make·operation·little) — **타당.** operation·little은 surgery·bit과 ko가 같아 뺀 것으로 정답 둘을 없앰. w-head를 `head to the OR`(구, ‘향하다’)로 남긴 것도 결정 11의 구 예외에 맞음.
- word-add 1건(w-breath): **타당하나 미완** — 같은 낱말에 w-breathe를 남김(W10).
- ko 3건: shift `(일정이) 밀리다`·while `한동안`·say `(말을) 하다` — **타당**(같은 ko 쌍을 가름).
- 문장 words 44건 — **타당**(쉬운 단어 태그 빼기).
- 놓친 것: 틀린 ko(closely·scared·other — W3·W9·W8), ko 답 노출(W4~W7), breath 이중 태그(W10), feeling 동사(W11), 뜻이 다른 태그(W12), wear off 헤드워드(W13), example 쉼표(W18). 저작자가 메모로 남긴 w-slow(`느린`인데 6문장 중 4문장이 동사 slow down)는 cue가 두 쓰임을 다 말하고 듣고 뜻 고르기에서 `느린`이 틀린 답은 아니라 **유지**. w-sure(`확실한`, 두 문장 모두 make sure)도 같은 이유로 유지(약).
- (보고만) 이 검토로 빠지는 단어 5개(course·other·fight·extremely·rare)를 더하면 base 대비 21/210 = 10%로 1할 상한에 닿음. give·big·nose·look·sit·ask·help 같은 아는 말은 이번에는 더 빼지 않는 것이 맞음.

---

## 6. 저작자 메모 판정

| 메모 | 판정 |
|---|---|
| 수술 절차 #4 `I'll be right here with you the whole time.`(비KP) — 내내 곁에 못 있음 | **동의** → S5 |
| 대기 시간 #1 `It should be about another thirty minutes or so.`(KP) — 시간 약속으로 들림 | **유지** → K6. `should be about … or so`로 이미 추정임을 말하고, 상황 goal 1이 “예상 대기 시간을 구체적으로 전달한다”, 같은 상황 KP #2가 “바뀌면 알려 드릴게요”로 받침. core-family-or의 회복실 면회 #2(`Usually·about`) 유지와 같은 판단 |
| 가족 면회 #2 `As soon as you're in recovery, we'll bring him to see you.`(KP) — 면회 시점은 병원·상태에 따름 | **동의(약하게)** → K3. `As soon as`가 즉시 약속(core-family-or 5.n0 `the moment…`와 같은 꼴) |
| 종교·문화 #0 `…please take the time you need to pray.`(KP) — 시간이 무한이 아님 | **유지(약)** → K5. 환자가 청한 것은 `a moment`이고, 짧은 기도 시간은 대기실에서 흔히 맞춰 줌(core-family-or 종교 #1 유지와 같음). 일정 조정은 팀 몫이라는 것은 slider·swap 9가 가르침 |
| 이전 나쁜 경험 #2 `…stay ahead of your pain this time.`(KP) — 결과 약속으로 읽힘 | **en 유지, ko만** → K7·KO4. stay ahead of pain은 통증이 심해지기 전에 미리 대응한다는 **계획**이지 결과 보장이 아님 |
| 마취 각성 #0 `monitors you every second`(KP) | **en 유지, ko만** → K8·KO5. 마취 중 자격 있는 마취 인력이 방에 늘 있는 것은 사실(ASA 기본 감시 기준) |
| 마취 각성 #1 `Modern anesthesia is very safe…`(KP) | **동의(약하게)** → K1. 마취 안전성 설명은 마취과 몫. 다만 seed brief·goal이 이 말을 요구하므로 바꾸면 brief·goals도 함께 |
| 마취 각성 #3 `…extremely rare…`(비KP) | **동의** → S4 |
| 마취 각성 #2 `…exactly what they're trained to ensure.`(KP) — ensure가 결과 보장 | **동의** → K2 |
| 소아 #0 `…it doesn't hurt at all`(KP) — 정맥로에서 따끔할 수 있음 | **유지** → K9. 주어가 `The sleepy air`이고 흡입 가스 자체는 아프지 않음(사실). 소아 마스크 유도는 아이가 잠든 뒤 정맥로를 잡음(tagline “I don't want a shot”에 맞는 답). 부딪혀 보이는 slider 12 why만 고침(N3) |
| 공황 #0 `you're safe`, #2 `this feeling will pass`(KP), #3 `will pass soon`(비KP) | #0·#2 **유지** → K10(그라운딩의 표준 말이고, 신체 원인이면 의료진을 부르라는 것은 slider 15 why가 가르침). #3 `soon`은 **동의(약)** → S6 |
| 통증 두려움 #1 `…we'll adjust the medication.`(KP) | **유지** → K11. `we`는 팀이고, 처방 범위 안의 PRN 조절은 간호 업무 |
| 과호흡 #3 `Your fingers tingle because…`(비KP) — 원인 단정 | **동의** → S2 |
| 유도 중 저항 #1 `The mask is only oxygen to help you rest.`(KP) — 마스크로 마취 가스를 줄 수 있음 | **유지(약)** → K4. 정본 persona는 42세 남성(Derek Hall) — 성인은 보통 정맥 유도라 깨어 있을 때 마스크는 산소(전산소화)라 `only oxygen`은 그 순간 사실. 대안은 K4에 |
| 나쁜 예후 — 문장이 예후를 말하지 않음 | **동의** |
| 자해 위험 #2 ko `모셔올게요` — 곁을 떠나는 인상 | **동의** → KO1(★) |
| 나쁜 예후 #2 ko `모셔와서` | **동의** → KO2 |
| 수술 취소 #0 `Your surgery isn't cancelled`(KP) — 확인 뒤에만 | **유지** → K12. 확인한 사실을 말하는 문장이고 slider 14 why가 “먼저 사실을 확인하고 말해요”를 가르침 |
| 수술 직전 거부 #4 `I need to report this to the team right away.`(비KP) | **유지** — 올바른 행동, ‘팀’은 병원 절차에 따름 |
| 가족 면회 #0 `Your husband…` 성별 가정 | **유지** — 환자가 tagline에서 “my husband”라고 물은 장면이라 가정이 아님 |
| 가족 면회 `He` 3인칭 | **유지** → K13. 대화 상대는 환자(아내)이고 남편은 제3자. 3인칭 문제는 swap 4 `who`가 ‘보호자’로 적힌 것뿐(N11) |
| 소아 #0 `The sleepy air` | **유지** — 흔한 소아 표현. ko `졸린 공기`만 KO6(약) |
| 헤드워드 정리(쉬운 단어 16 삭제, ko 3 가르기, w-breath 추가) | **타당**(§5-4). 다만 w-breath 추가 뒤 w-breathe를 남긴 것은 W10 |
| 고치지 않은 ko 어긋남 w-slow·w-feeling·w-back | slow **유지**, feeling은 **W11**(w-feel로 다시 태그), back은 **W12**(1.2 태그 빼기) |
| 태그 없는 문장 2개(수술 절차 #4, 대기 시간 #1) | 허용(검사기 통과). 수술 절차 #4는 S5로 `w-back` 태그가 생김 |
| B 메모(오답 둘 다 사실문 — 공황 3, 거부 3·4, 자해 2·3·4, 과호흡 4, 마취 각성 문장) | B 검토 몫. S1·S2·S4·S6로 바뀌는 19.3·18.3·7.3·15.3은 B가 새 문장 기준으로 다시 씀 |
| B 메모 19.1 `only oxygen` | K4와 같음 |
| B 메모 distractorsKo의 “의사 선생님” | 문제 없음 — 제3자(집도의) 지칭 |

---

## 7. 표 — distractorsEn 품사가 다른 것(전부), 정답과 겹치는 오답, 다른 뜻·노출

정답으로도 맞는 distractorsEn은 **0개**(195개 × 2를 문장에 넣어 읽음 — `familiar toy`·`moderate anesthesia`·`bunny rabbit`·`play`처럼 문법은 되는 것도 ko·cue가 갈라 줌).

### 7-1. 두 오답 모두 품사가 다른 것(31개) — 바꾸기 권장

| 단어(품사) | 지금 오답(품사) | 대안(같은 품사) |
|---|---|---|
| done(형) | dose(명) · down(부) | due · dense |
| next(형) | text(명) · nest(명) | neat · near |
| soon(부) | noon(명) · swoon(동) | once · still |
| mind(명) | mild(형) · mine(대) | mine(명, 광산) · mint |
| tell(동) | tall(형) · tale(명) | sell · yell |
| together(부) | tougher(형) · tether(동) | altogether · further |
| great(형) | grate(동) · treat(동) | grave · grim |
| few(한정) | fee(명) · dew(명) | new · free |
| more(한정·부) | mare(명) · mire(명) | mere · major |
| check(동) | cheek(명) · chick(명·속어) | chuck · cheer (W14) |
| notice(동) | novice(명) · notion(명) | notify · nourish |
| keep(동) | deep(형) · keen(형) | weep · seep |
| able(형) | apple(명) · cable(명) | ample · idle |
| enough(부) | rough(형) · tough(형) | roughly · though |
| rare(형) | rake(명) · race(명) | (S4로 단어 삭제 — 남기면 bare · rash) |
| smart(형) | smash(동) · start(동) | smug · small |
| seem(동) | seam(명) · seed(명) | seek · sweep |
| quiet(형) | quite(부) · quit(동) | **그대로(약)** — 철자 혼동의 대표 짝이라 헷갈림 값이 큼 |
| talk(동) | tank(명) · tall(형) | tack · chalk |
| big(형) | bag(명) · bug(명) | brisk · bold |
| brave(형) | brake(명) · bridge(명) | grave · brief |
| each(한정) | ever(부) · edge(명) | (W8로 `each other` — each one · every other) |
| other(대) | bother(동) · brother(명) | (W8로 삭제) |
| shift(동) | shaft(명) · shirt(명) | sift · shirk |
| glad(형) | glass(명) · gland(명) | glum · grand |
| ease(동) | easel(명) · east(명) | erase · tease |
| get(동) | gut(명) · jet(명) | set · bet |
| fight(동) | flight(명) · light(명) | (S1로 단어 삭제) |
| beside(전) | decide(동) · bedside(명) | inside · behind |
| most(부) | mist(명) · must(조동) | least · almost |
| hold(동) | hole(명) · hood(명) | fold · mold |

### 7-2. 오답 하나만 품사가 다른 것(36개) — (약) 그대로 둬도 됨, 바꾼다면 괄호

step(명)–steep(형)(→stew) · finish(동)–finger(명)(→finesse) · update(동)–uptake(명)(→upend) · change(동)–chance(명) · okay(형)–okra(명) · share(동)–shore(명)(→shave) · thank(동)–thick(형)(→thaw) · blow(동)–blue(형)(→glow) · heart(명)–heard(동)(→hearth) · awake(형)–awhile(부)(→awash) · let(동)–lot(명) · start(동)–smart(형)(→stare는 이미 decoy, →stack) · hurt(동)–heart(명)(→hunt 그대로, →hurl) · monitor(동)–minor(형)(→mentor 그대로, →mention) · safe(형)–save(동)(→same 그대로, →sane) · train(동)–trial(명)(→trail) · easy(형)–east(명)(→eerie) · focus(동)–focal(형)(→fuss 그대로, →force) · detail(명)–detain(동)(→retail 그대로, →decal) · prepare(동)–prepaid(형)(→prefer 그대로, →repair) · first(부)–firm(형) · say(동)–sad(형)(→saw 그대로, →sway) · while(명)–white(형)(→whale 그대로, →wile) · language(명)–languish(동)(→luggage 그대로, →lavage) · run(동)–rug(명)(→rub 그대로, →rue) · long(부)–lung(명) · expect(동)–expert(명)(→export 그대로, →expel) · pass(동)–past(형)(→pace 그대로, →parse) · support(명)–suppose(동)(→sport 그대로, →rapport) · hear(동)–here(부)(→heal 그대로, →heed) · face(동)–fact(명)(→fade 그대로, →faze) · much(부)–mulch(명) · alone(형)–atone(동) · better(형)–batter(명) · stable(형)–staple(명) · sure(형)–shore(명)(→sore 그대로, →sour)

### 7-3. 정답과 겹치거나 정답 단어의 다른 뜻을 쓴 오답 · ko 노출

| 단어 | 지금 | 문제 | 대안 |
|---|---|---|---|
| ★ walk | dKo 이동하다 | walk의 기본 뜻 — 정답보다 더 정답처럼 보임(W1) | 요약하다 |
| ★ candle | dKo 향초 | 초의 한 종류(W2) | 전구 |
| ★ closely | ko 가까이서 | 문장의 뜻은 ‘주의 깊게’(W3) | ko 주의 깊게 |
| ★ scared | ko 무서운 | scary의 뜻(W9) | ko 겁먹은 |
| other | ko 서로 | each other의 뜻(W8) | each other로 합침 |
| ★ PACU · right away · of course | ko에 영어 답 | 영어 고르기에서 답 노출(W4~W6) | ko 마취 후 회복실 · 즉시(헤드워드 right away) · 단어 삭제 |
| get | ko 잡다(got you) | 답이 거의 드러남(W7) | 붙잡다 |
| (약) 8개 | 두 오답이 같은 뜻 | 정답이 홀로 남음(W15) | W15 |

---

## 8. 기계적 전수 확인 결과

- **pair** — 이 주제에 pair 문항이 없음(slider 21 · context 21 · swap 21). STEP 1 최솟값은 slider가 채움. 확인할 결합 0.
- **chunks(109문장 전부 `/`로 이어 출력 — `_reviewA_or-preop-anxiety_sents.txt`)** — 비KP 끊김 10문장은 S7, 다시 쓰는 비KP 6문장은 S1~S6. KP 끊김은 §9 끝(보고만). 대안은 모두 V5·V8·V9 함수 통과(`_reviewA_or-preop-anxiety_chunkcheck.py`).
- **distractorsEn 품사** — §7(두 오답 모두 다른 것 31, 하나만 다른 것 36). 정답으로도 맞는 오답 0.
- **swap(21개) `before[0] + 선택지 + before[2]`** — 21개 모두 `before[0]`·`before[2]`가 빈 문자열이라 이어 붙인 문법은 선택지 그대로이고, `before[1]`은 모두 오답 보기 안에 있음. 정답 모두 하나(13은 정답 자체가 사실 문제 — N10). ‘한 단어 바꾸기’가 아니라 ‘문장 고르기’인 것은 형제 OR 주제와 같아 결함으로 세지 않음. ko 판정은 §4-3.
- **context(21개)** — word 21/21 세 장면 `en`에 있음. 어색한 장면이 말투 문제인 것 8, 내용·무례·협박 12, 정직한 안내 1(§4-2). ko·why 어긋남 3(C14).
- **slider(21개) 약함→강함** — 성립 12(0·1·2·4·5·8·9·10·11·14·15·16; 15는 ‘말의 양이 줄어드는’ 한 축으로 단조), 순서 깨짐 4(6·12·18·19), 축 없음 2(13·17), 정답 둘 2(3·20), 순서 뒤바뀜(약) 1(7). → N1~N9.
- **정답 칸·장면 위치 분포** — slider `answerAt` 0:7 · 1:7 · 2:7, swap 정답 칸 0:7 · 1:7 · 2:7, context 어색한 장면 0:7 · 1:7 · 2:7. **N1~N8 반영 뒤 slider는 0:7 · 1:9 · 2:5**(3을 2로, 13을 2로 두어 가운데 몰림을 줄임).
- **slider 정답 길이** — 혼자 가장 김 1(4), 혼자 가장 짧음 11(1·7·9·10·12·14·15·16·17·18·19), 동률 가장 짧음 1(13). 짧음 쪽 쏠림 → N15.
- **decoyChips × chips** — 조각이 둘 이상인 단어 95개의 정답 조각·decoy 1~3개 순열을 금칙어 목록(비속어·성적·술·약물·죽음·자해·무기·폭력·비하, 상황 17·20을 생각해 죽음·자해 낱말 포함)과 대조하고 decoy를 하나씩 눈으로 봄(`_reviewA_or-preop-anxiety_decoy.txt`). 걸린 것: `cur` 2(W17). **사전(`/usr/share/dict/words`, 23만 낱말) 대조 2차 스크립트(`_reviewA_or-preop-anxiety_decoy2.py`)로 decoy가 들어간 순열 중 낱말이 되는 것을 전부 뽑아 읽음(87줄)**: 정답의 다른 철자 `anaesthesia`(W20), 비속어 `fanny`(W21)·`tiddy`(W22), 정답에 가까운 `insure`(W23). `discovery`·`upgrade`·`filling`·`handle`·`formal`·`mentor`·`bitter`·`mutter`·`cleanly`·`protend`처럼 오답 낱말을 조립하는 것은 의도된 함정이라 둠. 정답 단어 안에서 우연히 걸린 `stab`(stable)·`hang`(change)·`anal`(alone 조각 순열)은 정답 철자라 문제 아님. 조각이 하나인 단어 100개는 앱이 조각 맞추기를 건너뛰어 decoy가 화면에 안 나옴(그래도 훑음: `chuck`·`gut`·`fist` 등 문제 없음). decoy로 정답과 같은 철자를 만드는 조합 0, 정답의 다른 맞춤법 1(W20).
- **제안한 단어 값 검사** — §3·§7-1의 대안(ko·오답·chips·decoy·cue)을 모두 단어에 얹어 `check_word_v45`(V11·V12·V13·W13·W16·V21)로 돌림(`_reviewA_or-preop-anxiety_wordcheck.py`): 전부 통과. 처음 낸 beside 대안 `besides`는 W13(같은 말의 다른 꼴 의심)이라 `behind`로 바꿈.
- **cue** — 정답 영어(파생형·약어 포함) 노출 0. 영어 조각을 쓴 cue 13개는 짝말 안내(`up과 함께`·`off와 함께`·`'I've … you'`)라 답이 아님. ko 되풀이 11(W16).
- **ko·오답에 영어** — 스크립트로 ko에 라틴 문자가 있는 단어를 뽑음: PACU·course·away·get 4개(W4~W7).
- **같은 ko 쌍** — 은행 안 같은 ko 0(저작자가 shift·while·say로 가름).
- **대명사(persona 성별, 정본 `or.yaml`)** — 뉘앙스 en의 she/her/he/him을 상황별로 뽑아 대조: 남성 환자 상황 7곳(0·3·5·9·11·14·19)에 she/her(N7·N14). 4의 he는 남편(제3자)이라 맞음.
- **대화 상대(persona, 21개 모두 환자)** — 문장이 대화 상대를 3인칭으로 부르는 곳 없음(4.1·4.4의 he/him은 남편). 뉘앙스에서는 swap 4 `who`만(N11). context 13 어색한 장면은 3인칭 호칭을 일부러 보여 주는 장면이라 맞음.
- **고친 뒤 확인(모의 반영 `_reviewA_or-preop-anxiety_mock.py`)** — W8·W10~W12·S1~S6(+K1~K3을 바꾼 경우)을 얹어 돌림: 상황마다 서로 다른 단어 8개 이상(가장 적은 곳 상황 18: 8, 상황 1: 9), 뉘앙스 `words`가 모두 그 상황 문장에 있음(V15 위반 0 — slider 19는 N7의 words로), 태그가 모두 `word_appears` 통과. 고아 단어: K 유지 시 w-fight·w-extremely·w-rare(W19), K1·K2를 바꾸면 w-modern·w-carefully·w-exactly·w-ensure도. example을 새 문장으로 바꿔야 하는 단어: w-great·w-few·w-more(W18), w-explain·w-language(S3), w-alone(S6), w-finger·w-tingle(S2), K를 바꾸면 w-bring·w-safe·w-smoothly·w-train.

---

## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)

KP en을 바꾸기로 하면 **정본 `server/content/nurse/topics/or.yaml`의 `keyPhrases`**(검사기 V4가 여기서 읽음 — `verify_one_theme.py`가 정본 상황에 주제 파일을 덮어 검사)와 `in-or-preop-anxiety.json`의 같은 문자열을 함께 바꿔야 한다. 바꾸면 그 문장의 chunks·ko·v46 필드(B), 그 문장을 example로 쓰는 단어의 example·exKo, 뉘앙스 보기·example, order 줄이 따라 바뀐다(항목마다 적음). 대안 chunks는 모두 V5·V8·V9 함수로, words는 `word_appears`로 확인했다. 21개 상황 모두 대화 상대가 환자라 대안은 환자를 3인칭으로 부르지 않는다.

**바꾸기 권고(3)**

- **K1 · 7.1** `Modern anesthesia is very safe and carefully controlled.` · 문제: 마취 안전성(=위험의 크기) 설명은 마취과 몫이고, 깨어나지 못할까 두려워하는 환자에게 간호사가 “아주 안전하다”고 단정하는 위로(오너 기준: 마취·수술 위험 설명 → 마취과에 연결, 단정적 위로 → 바꿈). 같은 상황 slider 7 why도 “위험에 대한 구체적인 설명은 마취과 의사가 해요” · 대안 `Your anesthesia team can explain how they keep you safe.` · chunks `["Your anesthesia team", "can explain", "how", "they keep you safe", "."]` · words `[w-anesthesia, w-team, w-explain, w-keep, w-safe]` · ko `마취팀이 어떻게 안전하게 지켜 드리는지 직접 설명해 드릴 수 있어요.` · **권고: 바꾸기(약하게)** — 사실이 틀린 말은 아니고 seed가 이 말을 요구해서 연쇄가 크며, K2와 함께 바꾸면 단어 삭제가 25/210(12%)으로 ‘1할 안쪽’을 넘음(W19) · 연쇄: w-modern·w-carefully 고아 → word-remove(w-modern은 S4와 함께일 때), w-safe example·exKo를 새 7.1로; order 7 줄 3 `That's why modern anesthesia is very safe and carefully controlled.`(B); **seed brief** `마취의 안전성을 구체적으로 설명해 각성 두려움을 안심시키세요.` → `마취팀이 계속 지켜본다는 것을 알리고, 위험에 대한 질문은 마취팀에 연결해 각성 두려움을 덜어 주세요.` · **goals[0]** `마취 감시의 안전성을 구체적으로 설명한다` → `마취팀이 계속 지켜본다는 사실을 쉬운 말로 알린다` · **goals[1]** `각성에 대한 두려움을 현실적으로 안심시킨다` → `위험에 대한 질문은 마취팀에 연결한다` · skills `마취 안전 설명` → `마취팀 연결` · tagline 그대로. 상황 7 단어 17개(K1·K2·S4 모두 반영 시, 모의 반영).
- **K2 · 7.2** `Waking up smoothly is exactly what they're trained to ensure.` · 문제: `ensure`(보장하다)가 순조로운 각성이라는 **결과를 보장**(저작자 지적 동의, 오너 기준: 결과 보장 → 바꿈) · 대안 `They're trained to help you wake up as smoothly as possible.` · chunks `["They're trained", "to help you", "wake up", "as smoothly as possible", "."]` · words `[w-train, w-help, w-wake, w-smoothly]` · ko `그분들은 최대한 순조롭게 깨어나시도록 돕는 훈련을 받았어요.` · **권고: 바꾸기(중간)** · 연쇄: w-exactly·w-ensure 고아 → word-remove, w-smoothly·w-train example·exKo를 새 7.2로; order 7 줄 4(같은 문장, B); seed goals는 K1과 함께. `They're`가 7.0의 마취팀을 가리키는 것은 지금 문장과 같음.
- **K3 · 4.2** `As soon as you're in recovery, we'll bring him to see you.` · 문제: `As soon as`가 즉시 면회 약속 — 회복실 면회 시점·방식은 병원 방침과 환자 상태에 따름(저작자 지적 동의, core-family-or 5.n0 `the moment…` 고침과 같은 꼴). 같은 상황 slider 4 why도 “확실하지 않은 동반을 먼저 약속하지 않고 병원 방침대로” · 대안 `Once you're settled in recovery, we'll bring him to see you.` · chunks `["Once you're settled", "in recovery", ", we'll bring him", "to see you", "."]` · words `[w-recovery, w-bring]`(w-soon 빠짐 — 상황 4 뉘앙스가 안 씀, 상황 4 단어 14) · ko `회복실에서 안정되시면 남편분을 모셔 올게요.` · (더 조심스러운 대안: `We'll let him know when he can see you in recovery.` — chunks `["We'll let him know", "when", "he can see you", "in recovery", "."]`, words `[w-let, w-recovery]`, ko `회복실에서 언제 만나실 수 있는지 남편분께 알려 드릴게요.` — 이 경우 w-bring example은 13.0으로) · **권고: 바꾸기(약하게)** · 연쇄: w-bring example·exKo, order 4 줄 4(같은 문장, B). goals·brief 그대로.

**유지 권고(검토함)**

- **K4 · 19.1** `The mask is only oxygen to help you rest.` · 문제(저작자·B): 마스크로 흡입 마취제가 나갈 수 있음 · 판단: 정본 persona는 42세 남성 — 성인은 보통 정맥 유도라 깨어 있는 동안의 마스크는 산소(전산소화)이고 `only oxygen`은 그 순간 사실. `to help you rest`가 조금 느슨할 뿐 · 대안(오너가 바꾸겠다면) `The mask gives you oxygen while you fall asleep.` · chunks `["The mask", "gives you oxygen", "while", "you fall asleep", "."]` · words `[w-mask, w-oxygen, w-asleep]` · ko `잠드시는 동안 이 마스크로 산소를 드려요.` · **권고: 유지(약)** · 바꾸면 연쇄: w-mask·w-oxygen example·exKo, order 19 줄 2, context 19 장면1 그대로(`how the team gives you oxygen`과 맞음).
- **K5 · 9.0** `Of course — please take the time you need to pray.` · 문제(저작자): 시간이 무한이 아님 · 판단: 환자가 청한 것은 `a moment`, 대기실의 짧은 기도는 흔히 맞춰 주고(core-family-or 종교 #1 유지와 같음), 일정은 팀 몫이라는 것은 slider·swap 9가 가르침. 시간을 못 박는 약속(`thirty seconds`)과 다름 · 대안 `Of course — I'll let the team know you'd like time to pray.` · chunks `["Of course", "— I'll let the team know", "you'd like time", "to pray", "."]` · words `[w-let, w-team, w-pray]` · ko `물론이죠 — 기도하실 시간을 원하신다고 팀에 알려 둘게요.` · **권고: 유지(약)** · 바꾸면 연쇄: w-need·w-pray example(→ 17.1·9.3), order 9 줄 1.
- **K6 · 1.1** `It should be about another thirty minutes or so.` · `should be about … or so`로 추정임을 밝힘, goal 1이 구체적 예상 시간을 요구, KP 1.2가 바뀌면 알리겠다고 받침 · **유지**.
- **K7 · 8.2** `We'll listen to you closely and stay ahead of your pain this time.` · stay ahead of pain은 미리 대응한다는 계획이지 결과 보장 아님 · **en 유지, ko만 KO4**.
- **K8 · 7.0** `The anesthesia team monitors you every second you're asleep.` · 마취 중 마취 인력이 늘 방에 있는 것은 사실 · **en 유지, ko만 KO5(약)**.
- **K9 · 12.0** `The sleepy air smells a little funny, but it doesn't hurt at all.` · 주어가 흡입 가스이고 그 자체는 아프지 않음, 소아 마스크 유도는 잠든 뒤 정맥로 · **유지**(slider 12 why만 N3). ko만 KO6(약).
- **K10 · 15.0** `I'm right here with you — you're safe.` · **15.2** `Focus on my voice — this feeling will pass.` · **19.0** `I've got you — you're safe, just look at me.` · 공황·저항 장면의 표준 그라운딩 말, 결과 약속 아님. 신체 원인이면 의료진을 부르라는 것은 slider 15 why가 가르침 · **유지**.
- **K11 · 6.1** `…and we'll adjust the medication.` · `we`는 팀, 처방 범위 안 PRN 조절은 간호 업무 · **유지**.
- **K12 · 14.0** `Your surgery isn't cancelled — the schedule just shifted a bit.` · 확인한 사실을 전하는 문장, slider 14 why가 확인 먼저를 가르침 · **유지**.
- **K13 · 4.0·4.1** `Your husband…` · `He'll wait…` · 환자가 “my husband”라고 물었고 남편은 제3자 · **유지**.
- **K14 · 17.2·20.2** · en은 곁에 머물며 도움을 부른다는 맞는 말 · **en 유지, ko만 KO1·KO2**.
- 그 밖에 읽고 유지: 1.2 `I'll come right back…`, 2.2, 10.2(집도의 연결 — 오너 기준에 맞음), 13.0·13.1, 16.0~16.2(거부 존중·집도의 연결), 18.2 `The tingling will ease as your breathing settles.`(조건부 말, 과호흡이 분명한 장면), 20.0·20.1.

**상황 19 seed 틀(보고만):** brief `마취 유도 중 극도로 저항하는 환자를 안정시키세요.`·goal `저항 속에서 안전을 확보한다`는 저항을 ‘달래서 진행’하는 장면으로 짜여 있다. 이 검토는 문장(S1)만 고치고 seed는 두었다. 깨어 있는 성인의 ‘싫다’를 어떻게 다룰지(멈춤·마취팀 판단)를 seed에 넣을지는 오너 결정 — 넣는다면 goal을 `거부 의사를 마취팀에 알리고 곁에서 두려움을 듣는다`로.

**KP chunks 구 경계(보고만 — 대안은 V8 조각 수를 지킴, 모두 함수로 확인)**
- 0.1 `will get you / comfortable`(get you comfortable을 끊음) → `["First", "we'll take you back", ", then the anesthesia team", "will get you comfortable", "."]`
- 0.2 `when it's all / done` → `["You'll wake up", "in the recovery room", "when", "it's all done", "."]`
- 2.0 `a lot is / on your mind` → `["It sounds like", "a lot", "is on your mind", "right now", "."]`
- 2.2 `, and you / can tell me`(주어와 동사를 끊음) → `["I'm right here", ", and", "you can tell me", "whatever you're feeling", "."]`
- 3.0 `a slow breath / in together`(breath in을 끊음) → `["Let's take", "a slow breath in", "together", "through your nose", "."]`
- 3.1 `, like you're / blowing out` → `["Now breathe out gently", ", like", "you're blowing out", "a candle", "."]`
- 3.2 `a few more / times` → `["You're doing great", "— let's", "do that", "a few more times", "."]`
- 5.1 `as the anesthesia / wears off`(wear off의 주어를 뗌) → `["A nurse will be watching you", "closely", "as", "the anesthesia wears off", "."]`
- 7.1 `and carefully / controlled` → `["Modern anesthesia", "is very safe", "and", "carefully controlled", "."]`(K1을 바꾸면 해당 없음)
- 8.0 `like a really frightening / experience`(형용사와 명사를 끊음) → `["That sounds", "like", "a really frightening experience", "last time", "."]`
- 8.2 `and stay ahead / of your pain this time`(stay ahead of를 끊음) → `["We'll listen to you", "closely", "and stay ahead of your pain", "this time", "."]`
- 10.1 `on what matters / most for you` → `["Let me focus", "on what matters most", "for you", "today", "."]`
- 10.2 `the more / detailed medical / questions` → `["Your surgeon", "can answer", "the more detailed", "medical questions", "."]`
- 11.2 `whenever you feel / like talking`(feel like를 끊음) → `["I'm here", "whenever", "you feel like talking", "."]`
- 12.0 `, but it doesn't / hurt at all` → `["The sleepy air smells", "a little funny", ", but", "it doesn't hurt at all", "."]`
- 12.1 `the whole / time` → `["You", "can hold", "your teddy bear", "the whole time", "."]`
- 13.0 `so we understand / each other clearly`(understand each other를 끊음) → `["I'm going to bring", "an interpreter", "so we understand each other", "clearly", "."]`
- 13.1 `— we're in / no rush`(in no rush를 끊음) → `["Please take", "your time", "— we're", "in no rush", "."]`
- 13.2 `I want to make / sure you feel / safe and / informed`(make sure·safe and informed를 끊음) → `["I want to", "make sure", "you feel", "safe and informed", "."]`
- 16.0 `, and I'll / respect that` → `["It's your right", "to change your mind", ", and", "I'll respect that", "."]`
- 16.2 `so we can talk / it through`(talk it through를 끊음) → `["I'll let your surgeon know", "so", "we can talk it through", "together", "."]`
- 17.0 `how you're / feeling` → `["I'm really glad", "you told me", "how", "you're feeling", "."]`
- 18.2 `as your / breathing settles`(한정사를 명사에서 뗌) → `["The tingling", "will ease", "as", "your breathing settles", "."]`

---

## 10. B에게 넘길 것(참고)

- **문장이 바뀌어 v46 필드(tag·icon·why·decoy·distractorsKo 둘·blank)를 새로 쓸 곳:** 19.3(S1)·18.3(S2)·13.3(S3)·7.3(S4)·0.4(S5)·15.3(S6). KP를 바꾸기로 하면 7.1(K1)·7.2(K2)·4.2(K3)도.
- **문장 ko만 바뀌어 distractorsKo 둘을 다시 쓸 곳:** 17.2(KO1)·20.2(KO2)·5.1(KO3)·8.2(KO4)·7.0(KO5)·12.0(KO6)·9.3(KO7).
- **chunks만 바뀌는 곳(decoy가 새 청크와 같지 않은지만):** 0.5·1.4·3.5·5.4·6.4·7.4·8.4·14.4·15.4·18.4(S7).
- **order(이 검토 범위 밖, 같은 문제가 있는 줄):**
  - 19 줄 4 `You don't have to fight it, we're staying beside you the whole time.` — S1과 같은 문제(거부를 꺾는 말). 예: `It's okay to be scared — we're staying beside you the whole time.`
  - 18 줄 3 `…your fingers may tingle because you're breathing fast.` — 원인 단정(S2).
  - 13 줄 2 `The interpreter will explain everything in your language.` — S3.
  - 15 줄 4 `…this will pass soon.` — S6.
  - 7 줄 1 ko `잠든 매초를 감시하고`(KO5)·줄 3·줄 4(K1·K2를 바꾸면).
  - 4 줄 4(K3을 바꾸면).
  - 17 줄 3 ko `…도와줄 분을 모셔올게요`(KO1, 곁을 떠나는 ko) · 20 줄 3 ko `모셔와서`와 order why `원목과 지지팀을 모셔오겠다고`(KO2) · 12 줄 1 ko `졸린 공기`와 order why(KO6) · 9 줄 3 ko `그걸 위해 사생활이 필요하면`·note `사생활`·order why `사생활이 필요하면`(KO7).
  - 5 줄(회복) ko `…거기서 간호사가 가까이서 지켜볼 거예요`(KO3·W3) · 8 줄 ko `이번에는 가까이서 귀 기울이고…`(KO4·W3).
  - 13 order why `통역사가 환자의 언어로 전부 설명한다고 말한 뒤`(S3).
  - (약) slider 9 why `사생활을 마련해 주며` → `따로 계실 자리를 마련해 주며`(KO7과 같은 이유, A 범위지만 함께 적음).
- B 메모의 “오답 둘 다 사실문” 문장 중 19.3·18.3·7.3·15.3은 문장이 바뀌므로 새 문장 기준으로 다시 씀.

---

## 11. 종합

수술 전 불안 응대의 큰 틀(감정 인정, 결과 보장 피하기, 비밀 약속 안 하기, 거부 존중과 집도의 연결, 가족 통역 피하기, 통역사에게 3인칭으로 말하지 않기, 위치 분포)은 맞게 가르친다. 다만 **decoy로 맞는 철자 `anaesthesia`가 조립되는 것, 거부하는 환자에게 “just let it happen”(19.3), 정직한 수술 전 안내를 ‘어색한 말’로 만든 context 5, 예/아니오로 이해를 확인하는 swap 13, KP와 어긋나는 slider 3, 순서·축·정답이 깨진 slider 9개, 무례·협박을 ‘말투’ 문제로 가르치는 context 12개, 정답과 겹치는 오답(walk 이동하다·candle 향초), 틀린 ko(closely·scared·other), ko에 드러난 영어 답 4개, breath 이중 태그**를 고쳐야 한다. ★와 [안전]·[범위]·[사실]·[약속] 항목을 고친 뒤 다시 검사를 통과하면 내보내도 된다. KP 3건(7.1·7.2·4.2)은 오너 결정.

**개수:** 고칠 것 **67건** = 단어 23(W1~W23) · 뉘앙스 15(N1~N15) · context 15(C1~C15) · 문장 7(S1~S7 — S7은 10문장) · 문장 ko 7(KO1~KO7). 그중 **★ 22건**(W1·W2·W3·W4·W5·W6·W9·W10·W20 · N1~N8·N10 · C3 · S1 · KO1·KO3). **안전·범위·사실·약속 14건:** [안전] S1·KO1 2 · [범위] S2·S4 2 · [사실] W3·W8·W9·N1·N10·N12·C3·S3 8 · [약속] S5·S6 2. (약)·(권장) 표시 18건(W13·W15~W18·W22·W23 · N9·N12~N15 · C14·C15 · S6 · KO5~KO7). 이와 별도로 **KP 사용자 결정 14건**(바꾸기 3: K1 약하게·K2 중간·K3 약하게 · 유지 11: K4~K14), KP chunks 보고 23건, 상황 19 seed 틀 보고 1건, context 일반어 word 1건(권고 유지).
