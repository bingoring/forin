# REVIEW-fable — or-hypothermia 상황 11~20 (독립 리뷰)

- 대상: `REVIEW-input-or-hypothermia-2.md`(상황 11~20), `B-facts-or-hypothermia.md`의 범위 안 5건(13.1·16.1·16.2·17.1·19.4), `merge/or-hypothermia.yaml`(길이·어간·단어 예문 확인용).
- 임상 판정은 원문을 새로 열어 보지 않았다. **기억과 `fix-or-hypothermia-A.md` §0 표에 기댄 판정**이며, 해당 항목에 「기억」이라고 적었다.
- 제안 오답의 길이는 공백 뺀 글자 수로 V20(1.25배 또는 3자 이내)을 스크립트로 확인했다. 제안에 쓴 오답 전용 어간(저산소성·오르니)은 주제 전체에서 0회, 「빠르게」는 1회라 상한 5회 안이다. slider 제안은 W20(정답이 가장 긴 보기 70% 초과)에 걸리지 않는다.

## 1. 찾은 것 (심각도순)

### HIGH

**[HIGH] 뉘앙스 19·0 slider / 19·2 swap — 「와 달라」가 새 tagline과 어긋난다**
- tagline 19는 마취과 의사가 머리 쪽에서 `Her temp's reading 30 on my screen — what are you seeing down there?`라고 **이미 환자 곁에서 묻는** 말이다. 그런데 정답이 `Come now — …`, `…— please come now.`다. 물어본 사람에게 「오라」고 답하게 되고, cue(「머리 쪽에서 모니터를 보던 마취과 의사에게 … 환자 곁으로 와 달라」)는 이 어긋남을 설명으로 덮었을 뿐이다. 수술실에서 마취과 의사 자리(머리 쪽)는 곧 환자 곁이다.
- 제안(등급 모자람·알맞음·지나침 유지, 단어 w-cold·w-heart 유지):
  - scale: `Heads up — she's cold and her heart rate is slow.` / `She's very cold and her heart rate is slow — this can't wait.` / `Emergency — she's arresting, start the code right now!` · answerAt 1 그대로
  - cue: `간호사 → 마취과 의사: 머리 쪽에서 30도를 본 마취과 의사가 환자 쪽에서 무엇이 보이는지 묻는다. 본 것을 알리고 위급하다는 것을 분명히 전한다.`
  - why 첫 문장: `심한 저체온에서 심박이 느리면 본 것과 위급함을 바로 분명히 전해야 해요.`(나머지 그대로) · example 같은 문장 · exKo `체온이 아주 낮고 심박이 느려요 — 지체할 수 없어요.`
  - swap answer·options: `She's very cold and her heart rate is slow — tell me what you need.` · notes `보인 두 가지를 짧게 알리고 지시를 청해서 마취과가 지휘를 맡는다.` · ko `체온이 아주 낮고 심박이 느려요 — 필요한 것을 말씀해 주세요` · why `…바로 마취과에 알릴 일이에요`는 그대로 써도 된다. 오답 둘(아트로핀을 혼자 = 넘침, a little cold = 줄여 말함)은 구조 그대로 유지.
- `she's very cold`가 tagline의 30도를 되풀이하는 것은 결함으로 보지 않는다. 「무엇이 보이느냐」는 물음에 만져 본 상태와 심박을 답하는 말로 읽힌다.

### MEDIUM

**[MEDIUM] 뉘앙스 18·0 slider — `I need you here`가 새 tagline과 어긋난다**
- tagline 18 `I just got back in the room — where are we with her temp?`의 답으로 「여기로 와 달라」는 어색하다. cue가 「침상 곁으로 와서」를 덧붙였지만 수술실에는 침상이 없고 마취과 의사는 머리 쪽 자리로 돌아온 참이다.
- 제안: scale[2] `Her temp keeps dropping despite everything — I need your call on next steps.` · cue `…방금 돌아온 마취과 의사가 체온을 묻는다. 본 것을 알리고 다음 방법을 정해 달라고 분명히 요청한다.` · why `본 것과 함께 다음 방법을 정해 달라는 요청까지 말해야…` · exKo `할 수 있는 건 다 하는데 체온이 계속 떨어져요 — 다음 방법을 정해 주세요.` 등급(줄여 말함·사실만·사실과 요청) 유지.

**[MEDIUM] order 20 줄 2 — 1↔2 교환이 자연스러워졌다**
- 옛 줄 `I'm flagging it to the team right now.`는 `it`이 줄 1을 가리켰다. 새 줄 `I'm letting anesthesia know right now.`에는 앞 줄을 가리키는 말이 없어 「알리고 있어요. 너무 과했어요 — 체온이 … / As I tell them…」 순서도 읽힌다.
- 제안: `I'm letting anesthesia know about that right now.` · ko `그걸 지금 바로 마취과에 알리고 있어요`. (상대가 순회간호사라 `anesthesia` 3인칭은 맞다. 알리기와 줄이기가 동시라 처치를 미루지도 않는다.)

**[MEDIUM] 20.1 오답① 「가온을 줄인 뒤 다시 잽시다.」 — 정답 행동을 품은 오답(TASK 실패 4)**
- 정답 「지금 능동 가온을 줄입시다.」의 행동(가온 줄이기)에 「~뒤 다시 재기」를 붙인 꼴이라 정답 둘로 읽힌다. 오답 전용 표지 「~뒤」도 는다.
- 고칠 값의 조건: 「~뒤」 없이, 정답 행동을 품지 않고, 처치를 다른 처치로 바꾸지 않는다(실내 온도·수액 가온으로 바꾸는 꼴은 처치 바꿔치기라 쓰지 않는다). 조건을 모두 채우는 같은 모양 값을 찾지 못했다. 후보 하나는 `지금 능동 가온을 멈춥시다.`(`reduce`가 들리는 자리, 길이 12 = 12, 38.5도에서 해 없음)인데, 줄이기와 멈추기가 이 장면에서 둘 다 바른 행동이라 메인 세션이 정답 둘 여부를 판정해야 한다. 그것도 안 되면 「~뒤」를 뺀 사실문으로 두되 오답②와 같은 말을 되풀이하지 않게 한다.

**[MEDIUM] 20.3 오답① 「체온이 아까부터 너무 높으니 가온을 늦춥시다.」 — 뜻이 갈리지 않는다**
- 아까부터 높았다면 지금도 높다. 상태도 행동도 정답과 같고 시간 부사 하나만 다르다(④ 「반만 다르고 뜻은 같은 말」).
- 제안: `체온이 지금 빠르게 오르니 가온을 늦춥시다.`(수준 ↔ 속도, `way too high`가 들리는 자리, 덜 안심되는 쪽, 행동은 그대로라 안전. 길이 19 대 18).

**[MEDIUM] 20.3 빈칸 `now` ← later·soon·today — 정답 둘 하나, 문법으로 걸러지는 것 둘**
- `…is way too high today, so let's back off.`는 말이 된다. `later`·`soon`은 현재형 `is`와 맞지 않아 읽기만 해도 걸러진다.
- 제안: 빈칸을 `high`로 옮긴다(en에 한 번). options `['steady', 'high', 'normal', 'stable']`(정답 칸은 base와 같은 둘째). 넣어 읽으면 모두 문법은 맞고 같은 분야이며, `way too steady/normal/stable … back off`는 뜻이 맞지 않아 장면에서 틀리고 위험한 지시도 아니다. `low`는 방향 뒤집기라 쓰지 않는다.

**[MEDIUM] 뉘앙스 20·0 slider 칸 3 `Stop all warming and uncover her completely!` — 「가온 끄기」가 여전히 오답 칸에 묶여 있다**
- 38.5도에서 가온을 모두 끄는 것은 바른 행동이다(§0 F2 「치료 목표에 이르면 조절하거나 중단」). why가 「줄이거나 끄고」라고 받쳐 주지만, 학습자가 보는 오답 문장의 앞 절반은 바른 행동이다. 「모두 벗기면 체온이 반대로 떨어진다」는 이유도 약하다. 실제로 넘는 것은 능동 냉각을 간호사가 혼자 정하는 일이다(기억).
- 제안: 칸 3 `Rip all the covers off and pack her in ice right now!` · why 해당 문장 `얼음으로 급히 식히는 것은 마취과가 정할 일이고, 모두 벗기면 환자가 노출돼요.` swap 20의 `I'll uncover her completely to cool her down fast.`는 「끄기」를 품지 않아 그대로 둔다.
- 같은 why의 「마취 중에 체온이 **계속 오르면** 마취과에도 … 알려요」는 새 brief(「마취과에 알리며」)보다 늦다. → `마취 중에는 마취과에도 수치와 추세를 바로 알려요.` [LOW]

**[MEDIUM · 오너 확인] goals 20[0] 「…마취과에 알린다」를 가르치는 문장 낱장이 없다**
- 20.0~20.4 어디에도 마취과에 알리는 말이 없다(goal 1 문장은 20.0·20.3). order 20 줄 2와 slider·swap의 why에만 있다. 롤플레이가 goals[0]으로 채점하면 keyPhrase 셋을 다 말해도 목표를 못 채운다. 방향은 오너 승인이므로 확인만 청한다. 고친다면 비KP 20.3을 `Her temperature is way too high now, so I'm telling anesthesia.` 꼴로 바꾸는 길이 있다(단어 연결은 따로 확인 필요).
- 함께: 20.0 `We've overshot`은 seed에서 뺀 원인 단정(`We overdid the warming`)을 학습자 첫 keyPhrase로 남긴다. why가 「과가온만이 아닐 수 있어」로 받쳤고 오너가 유지를 골랐으므로 결함으로 세지 않는다. slider 20 cue의 「가온이 지나쳐」도 같은 단정이다. → `가온 중 체온이 높게 오르고 있다.`로 줄이면 seed와 맞는다. [LOW]

**[MEDIUM] 19.0 오답① 「저체온성 부정맥 위험이 높아요.」 — 참이고, 경고를 낮춘다**
- 이 상황의 19.2 why가 「차가운 심장은 … 부정맥이 생기기 쉬워요」라고 가르친다. 곧 오답①은 장면 안의 참인 말이고, 심정지를 부정맥으로 낮춰 「더 안심되는 쪽」이다(2026-12-02 ④와 반대). 듣기에서는 `cardiac arrest`로 갈리지만, 위기 문장에서 참이면서 더 가벼운 경고를 오답으로 두면 정답 둘로 다투게 된다.
- 제안: `저산소성 심정지 위험이 높아요.`(`hypothermic`이 들리는 자리, 무게 같음, 길이 14 = 14). 오답②는 그대로.

**[MEDIUM] 19.0 decoy `a minor rash` — 장면과 동떨어진 말**
- `She's at high risk for a minor rash.`는 모양은 맞지만 심정지 직전 장면에서 우스운 말이라 읽기만 해도 걸러진다(파일럿 2).
- 제안: `a pressure injury`(같은 자리·같은 모양, 같은 분야, ko와 다른 뜻, 처치 지시 아님).

**[MEDIUM] 14.1 decoy `infection for adults` — 정답 낱말 되풀이, 조립문이 ko의 반**
- 조각 풀에 `infection`이 든 조각이 둘이라 낱말만 보고 걸러진다. `Normothermia lowers infection for adults.`는 참이고 ko(감염과 출혈 위험) 앞 절반과 겹친다.
- 제안: `the room temperature`(같은 자리 명사구, `Normothermia lowers the room temperature.`는 문법은 맞고 뜻이 틀림, en에 없는 말).

**[MEDIUM] 17.4 오답 둘 — 둘 다 「~도 …할게요」, 둘 다 「약물 문의」를 다른 일로 바꿈**
- 정답에는 없는 「~도」가 오답 둘에만 있어 모양으로 걸러진다(①은 B가 본 값, ②가 새로 같은 꼴이 됐다). 둘 다 처방 요청(알리기)을 감시·확인으로 바꿨다(TASK 실패 3, 위기 장면의 옆 일).
- 제안(최소): ② `산소포화도를 면밀히 지켜보고 센서 위치를 확인할게요.`(「도」 뺌, 길이 24 = 24). ①도 「체온을 다시 잴게요」로 「도」를 뺀다.
- ①을 같은 모양(묻는 행동 유지)으로 다시 쓴다면 조건: 묻는 대상을 산소(17.2의 정답)·가온(17.1의 정답)·다른 약이나 검사로 바꾸지 않는다. 이 조건을 채우는 값은 찾지 못해 값은 내지 않는다.
- 빈칸 보기 samples·photos·reports는 장면과 동떨어졌다 [LOW]. 제안: `visitors`·`transport`·`discharge`(회복실 분야, 이 순간엔 틀림, 위험한 지시 아님).
- decoy `at the monitor`, why, tag는 통과.

**[MEDIUM] order 15 줄 3·4 — 수 불일치와 범위 넓어짐**
- 줄 3 `Whatever you order, I'll run it through the warmer.` 다음 줄 4가 `As those go in`이다(`it` ↔ `those`). `Whatever`는 약까지 포함해 「지시한 건 무엇이든 가온기로」가 된다. 약은 가온기를 거치지 않는다.
- 제안: 검토 B가 본 값으로 되돌린다 `Any products you order, I'll run through the warmer.` · ko `지시하시는 제제는 모두 가온기를 거치게 할게요`. 줄 2 `As I make that call…`과 새 15.0(`may be`)은 부딪히지 않는다(order에 원인 단정 없음).

**[MEDIUM] 15·16 — 새 tagline이 「본 것」을 뺐는데 문장·order 첫 줄은 그것을 전제한다**
- 15: 옛 tagline의 `starting to ooze everywhere`가 빠졌다. 새 tagline은 `how's the field looking?`인데 order 줄 1 `I'll alert the team about the bleeding risk.`도 15.0도 수술 부위가 어떤지 답하지 않고 출혈을 전제한다. 제안: order 줄 1 `She's oozing more, so I'll alert the team about the bleeding risk.`(12단어) · ko `피가 더 스며 나와서 출혈 위험을 팀에 알릴게요`.
- 15.3 `Her coagulation is worse now that she's cold.`는 이제 대화에서 간호사가 마취과 의사에게 하는 유일한 단정이다(15.0은 `may be`로 낮췄다). 제안 [LOW]: `Her coagulation seems worse now that she's cold.` · ko `체온이 떨어져서 응고 기능이 더 나빠진 것 같아요.`(words 그대로. 고치면 오답 둘의 어미도 맞춘다.)
- 16: 옛 tagline의 `Her rhythm's getting irregular`가 빠졌다. order 줄 1 `…could be causing this arrhythmia.`의 `this arrhythmia`를 아무도 말한 적이 없다. 제안: `Her rhythm just changed — her low temperature could be causing this arrhythmia.`(12단어) · ko `리듬이 방금 바뀌었어요 — 낮은 체온이 원인일 수 있어요`.

**[MEDIUM] 뉘앙스 16·0 slider — 칸 0과 칸 1이 둘 다 cue에 맞는다**
- cue는 「본 두 가지를 원인으로 단정하지 않고 함께 알린다」다. 칸 1 `Her rhythm is irregular and she's cooling.`도 두 사실을 단정 없이 말한다(오히려 `as`가 없어 더 중립). B와 같은 값이지만 새 tagline(`let me know if anything changes`)에서 둘 다 그대로 답이 된다.
- 제안: 칸 1 `Her rhythm is irregular — I think it's the cold.`(보고 → 원인 짐작 → 원인 단정과 지시의 3단).

**[MEDIUM] order 17 줄 3·4 — 3↔4 교환이 읽히고, 줄 4가 청한 적 없는 처방을 전제한다**
- 줄 4 `Once the orders are in, I'll reassess his shivering and chart it.`에는 앞 줄을 가리키는 말이 없고 줄 3도 `as he warms`뿐이라 1·2·4·3 순서도 읽힌다. 앞 줄 어디서도 처방을 청하지 않았는데 재평가를 처방 뒤로 묶는다.
- 제안: 줄 4 `With all of that going, I'll ask for orders and reassess his shivering.`(13단어) · ko `그렇게 하면서 처방을 요청하고 떨림을 다시 평가할게요` · order why 끝 `처방을 요청하며 다시 평가하는 순서예요`. `all of that`이 가온과 산소를 함께 가리켜 순서가 하나로 정해진다.
- 줄 3 `Let's increase his oxygen…`은 회복실 간호사끼리 프로토콜 안에서 하는 말로 보아 통과(기억).

### LOW

- **[LOW] order 18 줄 1** `…so I'm calling for help.` — 방금 돌아와 묻는 마취과 의사가 바로 그 도움이다. 제안: `Despite maximal warming, her temp keeps falling, so I need your help.` · ko `최대한 가온해도 떨어져서 도움이 필요해요`.
- **[LOW] 뉘앙스 18·2 swap** — 정답 `…I need you to look at her.`는 방에 있는 사람에게도 맞아 그대로 둔다. notes `와 달라고 요청한다` → `직접 봐 달라고 요청한다`, ko `…와서 봐 주세요` → `…직접 봐 주세요`.
- **[LOW] order 19 줄 1** — `what are you seeing down there?`에 본 것을 답하지 않는다. 제안: `Her pulse is slow, so I'm calling for help — she's at high risk for arrest.`(15단어, 상한에 닿음). 줄 4는 새 19.2와 맞다.
- **[LOW] 11.3 decoy `on the wall`** — 새 chunks(절 / until / 절)의 어느 자리에도 모양이 맞지 않는다(세 조립 모두 비문). 제안: `the case ends`(`I'll keep monitoring until the case ends.` — 문법 맞음, ko와 다름, 감시를 줄이지 않음).
- **[LOW] 15.2 오답① 「출혈 위험을 알린 뒤 기록할게요.」** — 정답 행동 + 「~뒤」(TASK 실패 4). B가 본 값이지만 분명한 규칙 위반이다. 고칠 값의 조건: 「알리다」를 남긴 같은 모양, 「~뒤」 없음, 알릴 사람은 그대로, 오답②가 이미 사실문이므로 사실문으로 바꾸지 않는다(오답 전용 「체온」도 이미 7회다). 조건을 채우는 값은 찾지 못해 값은 내지 않는다.
- **[LOW · 오너 확인] 12.0·12.1, order 12 줄 1·2** — 새 seed에서 학습자가 마취과 의사에게 열 재분포를 설명한다(옛 persona가 「원리를 짚어 설명」하던 내용). keyPhrase en은 검토 제외라 확인만 청한다. 16.2 `Keep the crash cart close by.`(간호사가 마취과 의사에게 명령형)와 order 19 줄 4(지휘하는 의사에게 `cold hearts are irritable`을 풀이)도 같은 갈래이고 오너가 이미 유지를 골랐다.

### NIT

- 11.2 빈칸 `reprint`: tagline의 `the count` 때문에 `recount`를 뺀 것은 맞다. relabel·restock·reprint 셋 다 장면 밖 사무 동사인 점은 B 때와 같다.
- 뉘앙스 15·0 slider why 「와 달라는 요청」 → 정답은 `please look now`이니 「봐 달라는 요청」.
- order 19 줄 3 `next to the bed` — 수술대다. B가 본 값.
- order 13 줄 3의 note가 `온풍`으로 남았다. ko를 「가온기」로 통일했으니 `가온`으로 맞춘다.
- 19.2 오답② 「차가운 손은 감각이 둔하니까요」 — 누구 손인지 흐리다. 안전·길이는 통과.

## 2. 점검했고 잘 처리된 것

- **5.2**는 범위(11~20) 밖이라 보고하지 않는다.
- **단어 은행(검토 A 단어 21건, W21 영어 오답 62단어)은 검토하지 않았다.** 나눔본에 단어 값이 실려 있지 않고 상황 범위로는 나눌 수 없었다. 본 것은 15.0·19.2를 예문으로 쓰는 단어 6건의 example·exKo뿐이다.
- **15.0**(`may be`): 오답① 「약 대사가 늦어지는 것일 수 있어요」는 참이지만 `coagulation`이 들리는 자리에서 뜻이 갈리고 행동을 바꾸지 않아 정답 둘 아님. 오답②는 참(기억), 길이 17 대 20 통과. 빈칸 digestion·vision·hearing은 문법 맞고 위험 없음(장면과는 조금 멂). decoy `the suction`은 소문자라 셋째 자리에만 맞고 ko와 다름. why가 원인 판단을 의사에게 둠. w-impair·w-coagulation 예문·exKo 일치.
- **19.2**: 오답 둘은 행동(부드럽게 다루기)을 남기고 이유만 바꿔 안전. 빈칸 `warm`은 넣어도 위험한 지시가 되지 않고 장면(30도)에서 분명히 틀림. decoy `with both hands` 통과. why 사실(기억). order 19 줄 4·단어 예문 4건 일치.
- **재절단 decoy**: 11.1 `our documentation`(셋째 자리, ko와 다름), 12.2 `we start charting`(`…before we start charting`은 때가 달라 ko와 다르고 가온을 늦추지 않음), 12.0 `at the bedside`, 14.0 `on the board`, 18.1 `an easy answer`, 18.2 `extra supply carts` — 모두 한 자리에 모양이 맞고 ko와 다른 문장이며 처치를 대신하는 지시가 아니다.
- **why 보강** 11.2·14.0·17.1·17.2·20.0: 간격·처치를 옳다고 단정하지 않는다(「기관 정책」「프로토콜과 처방」「마취과와 함께」).
- **ko만 바꾼 keyPhrase** 12.2·13.2: 오답은 낱말만 따라 바뀌었고 길이·안전 통과.
- **B 사실문**(사실·안전만): 13.1 「따뜻한 이불을 두 장 챙깁시다」 해 없음. 16.1 「재가온 중에는 혈압도 흔들릴 수 있어요」 참(기억). 17.1 「떨림에 쓰는 약물은 의사가 정해요」 참. 16.2·19.4는 사실문이 아니라 「~면 …해 줘요」 요청 꼴이고 카트 준비를 상대에게 넘기지만, 틀린 사실이나 위험한 처치는 아니다.
- **mood·persona**: 11·16·20 `neutral`, 16 `침착함`은 새 tagline과 맞고 학습자를 묘사하지 않는다. speakingStyle·personality 가운데 학습자의 판단을 먼저 말하는 것은 없다.
- **3인칭**: 마취과 의사가 상대인 12·15·16·18·19의 학습자 말·오답·order 줄에 `anesthesia`·「마취과에」가 없다(why·notes·기록 장면에만 있다). swap 15는 `telling you now`.
- **order 인접 교환**: 11·12·13·14·16·18·19는 줄마다 앞 줄을 가리키는 말이 있어 순서가 하나다(19의 3↔4는 줄 3 `To prep`이 줄 2에 붙고 줄 4 `all that`이 카트까지 가리켜 약하게나마 정해진다). 15는 줄 3·4의 수 불일치, 17은 3↔4, 20은 1↔2를 위에 적었다.
- **order 16 줄 4** `While we rewarm, I'll keep the crash cart close in case that rhythm changes.`: 의사에게 하던 명령형이 없어졌고 `While we rewarm`·`that rhythm`이 줄 3에 묶인다. 통과. **order 13 줄 3**(ko만 바뀜) 통과. **order 14 줄 1**은 `what's our temp target for her today?`에 이유부터 답하고 줄 2가 `for every case`지만 틀린 말이 아니고 순서가 하나라 그대로 둔다.
- **slider 20 칸 2** `Who left the warming on this high? Turn it down.`: 틀린 까닭이 탓하는 말투이고 why도 그렇게 말해, 가온 줄이기를 틀렸다고 가르치지 않는다. 통과.
- **20.1 오답②** 「능동 가온은 대개 가온기를 써요.」 참이고 해 없음. **context 19(C1)**: 보호자 장면으로 바뀐 값과 fix, 마취과 의사 장면 `…I'm getting the cart.` 모두 새 tagline과 맞는다.
- **검토 B 뒤에 바뀐 뉘앙스**(12·0/1/2, 13·0, 14·0/2, 15·2, 20·1/2): exKo·ko의 「그녀」 정리, context 12 fix, slider 13 칸 1, `the whole case`, context 20 fix(원인 단정 뺌), swap 20 why(마취과에 바로 알림) 모두 통과.
- **slider 제안과 W20**: 제안을 넣어도 정답이 가장 긴 보기인 slider는 21개 가운데 12개(57%)로 그대로다.
- **tagline 대조**: 새 tagline이 말한 물건·처치를 정답으로 만드는 빈칸·오답은 11~20에 없다(11.2 recount, 15.0 `in the field`는 이미 바뀌었다).
- **모양 단서**: 11~20의 오답 전용 표지는 「~면」 5칸(16.2·17.2·19.4·20.2·20.4), 「~뒤」 2칸(15.2·20.1), 「~았/었으면」 1칸(19.1)이다. 「~답니다」류, 「~는지 물어볼게요」 꼴은 없다. 위 제안을 따르면 「~뒤」 2칸이 없어진다.

## 3. 상황별 판정

| 상황 | tagline·persona | 문장·뉘앙스·order 역할 |
|---|---|---|
| 11 | 그대로 | 맞음. 11.3 decoy만 [LOW] |
| 12 | 그대로 | 맞음. 학습자가 마취과 의사에게 생리를 설명하는 점은 오너 확인 [LOW] |
| 13 | 그대로 | 맞음. 고칠 곳 없음 |
| 14 | 그대로 | 맞음. 14.1 decoy [MEDIUM] |
| 15 | 그대로 | 고칠 곳: order 줄 1(본 것 빠짐)·줄 3(수 불일치) [MEDIUM], 15.3·15.2① [LOW] |
| 16 | 그대로(`neutral`·`침착함` 맞음) | 고칠 곳: order 줄 1, slider 칸 1 [MEDIUM] |
| 17 | 그대로 | 고칠 곳: 17.4 오답 둘·order 줄 4 [MEDIUM], 빈칸 보기 [LOW] |
| 18 | 그대로(goals[1] 맞음) | 고칠 곳: slider 칸 2·cue [MEDIUM], swap ko·notes, order 줄 1 [LOW] |
| 19 | 그대로 | 고칠 곳: slider·swap 정답 [HIGH], 19.0 오답①·decoy [MEDIUM], order 줄 1 [LOW] |
| 20 | 그대로(brief 맞음, goals[0]은 오너 확인) | 고칠 곳: order 줄 2, 20.1①, 20.3①·빈칸, slider 칸 3 [MEDIUM] |

## 종합 판정

CRITICAL 0 · HIGH 1(19 slider·swap 「와 달라」) · MEDIUM 15 · LOW 10(본문 안에 적은 4건 포함) · NIT 5. 새 seed 값은 10상황 모두 그대로 써도 되고, 위험한 처치를 가르치는 값은 없다. HIGH 1건과 MEDIUM 가운데 20(order 줄 2·20.1·20.3)·19.0·17.4·order 15·order 17을 고친 뒤 내보내기를 권한다. 20.1①·15.2①·17.4①은 조건만 적고 값을 내지 못했다.
