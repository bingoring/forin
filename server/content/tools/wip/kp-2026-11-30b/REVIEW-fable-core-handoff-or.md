# core-handoff-or — 독립 리뷰(Fable), 검토 B 뒤에 바뀐 값

대상: `REVIEW-input-core-handoff-or.md`의 문장 46개와 order 8장. 최종 파일 `or/core-handoff-or.yaml`로 상황 전체 맥락을 대조했다.
기준: `lesson_author_brief.md` v46 절, `pipeline/TASK.md` B 절과 실패 목록, `pipeline/REVIEW.md` v46 보강 검토 1~6·8, 이 묶음 `BRIEF.md`의 "새 문장·다시 자른 문장의 v46 필드 기준".
파일은 읽기만 했고 고치지 않았다. decoy는 입력 파일과 같은 시험(조각 하나를 decoy로 바꿔 읽기)으로 판정했고, 제안 값도 같은 시험으로 봤다(en·chunks에 없는 말, 들어갈 조각과 같은 모양, 바꿔 읽은 문장이 ko와 다르고 해가 없음). 제안 값은 검사기를 돌리지 않았으니 반영한 뒤 verify가 필요하다.

건수: HIGH 1 · MEDIUM 17 · LOW 10 · NIT 3. CRITICAL은 없다.

표기: **[새 값]**은 검토 B 뒤에 새로 쓴 필드, **[다시 드러남]**은 값은 B가 봤지만 chunks를 다시 자르거나 같은 상황의 다른 문장이 바뀌어 지금은 맞지 않게 된 것이다.

## HIGH

- **[HIGH] 4.4 blank [새 값]** — `glucose ← glucose / sodium / calcium / magnesium`. "Her sodium(calcium, magnesium) came back a bit high, so I noted it."가 넷 다 문법도 장면도 맞는다. 문장 안에 glucose를 정해 주는 말이 없어서 ko 없이는 정답이 넷이다(BRIEF "ko 없이도 정답이 하나"). 인계하는 검사 이름만 다른 지표로 바꾼 틀이기도 하다(TASK 실패 1번).
  - 제안: 빈칸을 `noted`로 옮긴다. `noted ← noted / counted / draped / scrubbed`(정답 칸은 지금처럼 첫째). 수술실에서 쓰는 동사지만 검사 결과에는 붙지 않고, 환자에게 하는 처치로도 읽히지 않는다.

## MEDIUM

### 다시 자른 chunks에 decoy를 맞추지 않은 것 (BRIEF "새 조각 모양과 같은 자리·같은 모양인지 다시 본다")

- **[MEDIUM] 4.3 decoy [다시 드러남]** — `was repeated`. `is` 자리는 "her potassium was repeated a little low", `a little low` 자리는 "is was repeated". 맞는 자리가 없다.
  - 제안: `from yesterday`(→ "…that her potassium is from yesterday.").
- **[MEDIUM] 4.4 decoy [다시 드러남]** — `sent it`. 옛 조각 `noted it` 자리에 맞춘 값인데 지금 조각은 `I noted it`이라 ", so sent it"이 된다.
  - 제안: `I repeated it`.
- **[MEDIUM] 5.4 decoy [다시 드러남]** — `printed it`. 옛 조각 `took it` 자리용이다. 지금은 `and who took it`이 한 조각이라 맞는 자리가 없다.
  - 제안: `and who printed it`.
- **[MEDIUM] 7.4 decoy [다시 드러남]** — `allergy`. 옛 조각 `dose` 자리용 낱말 하나다. 지금 조각은 `the pain med dose`·`the last time given`처럼 관사 붙은 구라 모양이 다르고, 넣으면 "Confirm the pain med dose and allergy."로 확인 항목(마지막 투여 시각)이 빠진다.
  - 제안: `the last time charted`(→ "Confirm the pain med dose and the last time charted.").
- **[MEDIUM] 9.4 decoy [다시 드러남]** — `the front desk`. 옛 조각 `the PACU nurse` 자리용이다. 지금은 `to the PACU nurse`가 한 조각이라 "straight the front desk"가 되고, `the key findings` 자리에 넣으면 "I'll pass the front desk straight to the PACU nurse."라는 장면 밖 문장이 된다.
  - 제안: `to the front desk`.
- **[MEDIUM] 11.3 decoy [다시 드러남]** — `and towels twice`. 정답 조각 `twice`를 그대로 품고 있어 낱말 되풀이로 걸러진다. `twice` 자리에 넣으면 "We counted the sponges and needles and towels twice."라는 맞는 문장이 되는데, 정답 행위에 하나를 더한 말이라 정답 둘에 가깝다.
  - 제안: `out loud`(→ "We counted the sponges and needles out loud.").

### 새로 쓴 decoy

- **[MEDIUM] 6.3 decoy [새 값]** — `about the plan`. 조각 넷(`Let's get` / `on the same page` / `before` / `we go back`) 어느 것과 바꿔도 문법이 깨져서 모양만으로 걸러진다. 화면이 조각을 덧붙여 놓는 것도 받는다면 "Let's get on the same page about the plan before we go back."이 ko("서로 내용을 맞춰 둡시다")에 그대로 맞는 문장이 된다(브리프 파일럿 5번의 `for the chart`와 같은 꼴).
  - 제안: `we call the surgeon`(→ "before we call the surgeon", `we go back` 자리와 같은 모양, ko와 다름, 해 없음).
- **[MEDIUM] 6.4 decoy [새 값]** — `for the patient`. 6.3과 같다. `I'll note` / `the plan` / `so` / `our records match` 어느 것과도 바꿀 수 없고, 덧붙이면 "I'll note the plan for the patient so our records match."가 ko에 맞는다.
  - 제안: `the start time`(→ "I'll note the start time so our records match.", `the plan` 자리).
- **[MEDIUM] 20.1 decoy [새 값]** — `to myself`. "read that back to myself"는 명령문에서 문법이 틀려(yourself여야 함) 문법만으로 걸러진다. `to me`와 낱말도 겹친다.
  - 제안: `to the team`. 20.4의 `to the room`(B 통과)과 같은 틀이다. ko에 "저에게"가 없어 받는 사람이 ko로는 갈리지 않으니, 20.3처럼 ko를 "저에게 되읽어 주세요"로 쓸지는 오너가 정한 ko라 따로 확인이 필요하다.
- **[MEDIUM] 16.3 decoy [새 값]** — `to the family`. "Keep titrating the pressor to the family."는 장면과 동떨어져 뜻만으로 걸러진다. 같은 문자열이 20.3에도 있고, family가 든 decoy가 주제에 넷이다(6.2 `for the family`, 15.4 `with the family`, 16.3, 20.3). 그 가운데 15.4와 16.3이 이번에 새로 쓴 값이다.
  - 제안: 옛 값 `on the pump`로 되돌린다(→ "Keep titrating the pressor on the pump.", B가 통과시킨 값, 해 없음). 조절 지시문이라 약·기준을 바꾸지 않는 대체 구가 이것 말고는 마땅치 않다.
- **[MEDIUM] 14.0 decoy [새 값]** — `on paper`. `first` 자리에 넣으면 "The unstable patient's handoff goes on paper."가 된다. 불안정한 환자의 말 인계를 글로 바꾸는 문장이다. 옛 값 `is on paper`도 같은 결과였다. 7.2와 달리 해 없는 대안이 있어서 등급을 올려 적는다.
  - 제안: `to the ICU`(→ "…handoff goes to the ICU.").
- **[MEDIUM] 4.1 decoy [다시 드러남]** — `Sodium and potassium`. 첫 자리에 넣으면 "Sodium and potassium are within range."가 된다. 4.3이 "potassium is a little low"로 바뀌면서, 같은 상황에서 낮다고 표시한 바로 그 수치를 정상이라고 말하는 문장(잘못된 안심)이 됐다.
  - 제안: `Sodium and creatinine`.

### 새로 쓴 빈칸

- **[MEDIUM] 20.1 blank [새 값]** — `read ← sew / glue / tape / read`. 셋 다 장면과 동떨어진 말이라 읽기만 해도 걸러진다(브리프 파일럿 2번, TASK 실패 6번). 옛 값 pass·bring이 되읽기를 다른 동작으로 바꿔서 뺀 것은 맞지만, 대신 넣은 말이 반대쪽 실패다.
  - 제안: `drape / scrub / gown / read`. 수술실 동사지만 "that back to me"와 붙지 않아 다른 전달 동작으로도, 에피 라인을 만지는 처치로도 읽히지 않는다.
- **[MEDIUM] 16.3 blank [새 값]** — `ordered ← typical / ordered / average / minimal`. "Keep titrating the pressor to the typical(average, minimal) goal."은 조절의 판단 기준을 오더가 아닌 것으로 바꾼 문장이다(TASK 실패 3번 "판단 기준을 바꾼", 사냥 대상의 멈춤 조건 바꾸기).
  - 제안: 빈칸을 `goal`로 옮긴다. `form / goal / sheet / set`. 오더와 붙는 명사(order form·sheet·set)지만 titrate to 뒤에는 틀리고, 기준이나 처치를 바꾼 문장으로 읽히지 않는다.
- **[MEDIUM] 15.4 blank [새 값]** — `bedside ← bedside / pharmacy / laundry / lobby`. laundry와 lobby는 장면과 동떨어진 말이다.
  - 제안: `bedside / desk / doorway / elevator`. 병동 안에서 인계가 실제로 벌어질 수 있지만 이 장면에서는 틀린 자리다.
- **[MEDIUM] 6.3 blank [새 값]** — `page ← shift / floor / page / elevator`. "Let's get on the same elevator(floor) before we go back."은 글자 그대로 자연스러운 병원 문장이다. 뒤의 go back이 이동을 뜻해서 더 그럴듯하다. ko 없이는 걸러지지 않는다.
  - 제안: `chart / form / page / list`. 기록 분야의 틀린 말이고 관용구는 page만 맞는다.
- **[MEDIUM] 6.4 blank [새 값]** — `records ← shifts / records / badges / uniforms`. "so our uniforms(badges) match"는 우스운 말이다. 옛 6.3의 오답 묶음을 그대로 옮겨 온 것이다.
  - 제안: `labels / records / consents / counts`.

## LOW

- **[LOW] 20.1 distractorsKo [새 값]** — 오답 둘 다 "…이고, (사실)" 모양이다. 정답만 "…이에요, 되읽어 주세요"로 요청 모양이라 듣지 않고 모양으로 맞힌다. 용량을 건드리지 않은 것은 옳다. 2026-11-24 기준대로 하나는 같은 행동 모양으로 쓸 수 있다.
  - 제안(오답 하나만 교체): "에피 점적은 분당 10마이크로그램이에요, 되읽기 전에 이쪽을 봐 주세요."(공백 뺀 32자, 정답 26자의 1.23배). 펌프나 차트를 보게 하는 말은 들은 대로 되읽는 폐쇄 루프와 어긋나서 피했다.
- **[LOW] 16.3 distractorsKo [새 값]** — 오답 둘 다 사실문이고 정답만 명령문이다. 세부를 바꾸면 판단 기준이 바뀌어 위험하니 바로 앞 단계 틀로 하나를 쓸 수 있다.
  - 제안(하나만 교체): "승압제를 계속 조절하기 전에 오더된 목표를 봐 주세요."(23자, 정답 20자).
  - 집계: 새로 쓴 distractorsKo 가운데 둘 다 사실문인 문장은 2개(16.3, 20.1)다. 상황 20은 B 통과분 20.0·20.2까지 합쳐 다섯 문장 중 셋이 이 모양이다.
- **[LOW] 0.4 distractorsKo [새 값]** — 첫 오답 "…확인할게요"는 정답 "…확인했어요"와 시제만 다르다(TASK 실패 5번 "말투·과거형만 다른 오답").
  - 제안: "이름과 생년월일을 일정표와 대조해서 확인했어요."(대조한 문서라는 해 없는 세부, against the chart에서 들림).
- **[LOW] 0.4 decoy [다시 드러남]** — `the door sign`. 옛 조각 `the chart` 자리용이다. 지금은 `her name` 자리에만 모양이 맞고, 넣으면 "I've confirmed the door sign and date of birth against the chart."로 식별자 자리에 식별자가 아닌 것이 들어간다.
  - 제안: `against the schedule`.
- **[LOW] 7.2 decoy [새 값]** — `her last antibiotic`. 마지막 자리에 넣으면 "Read back the drips and her last antibiotic."로 되읽을 항목이 바뀐다. 옛 값 `antibiotic`도 같은 조립 결과였고 B가 통과시켰다. 확인 문장이라 어떤 대체 구를 써도 항목이 바뀌므로 깔끔한 대안은 없다. 유지 여부는 오너 판단에 맡긴다.
- **[LOW] 4.3·7.1 distractorsKo — 넘기는 값의 크기를 바꾼 오답** — 4.3 "칼륨 수치가 아주 낮다는 걸 표시할게요"[다시 드러남]는 a little을 '아주'로 키운다. 검사가 칼륨으로 바뀌어 크기 차이가 처치 급함을 가르는 값이 됐다. 7.1 "추정 출혈량은 중간이었어요"는 minimal을 moderate로 바꾼다(B가 본 값과 실질이 같고 이번엔 '예상→추정'만 바뀜). 둘 다 들리는 자리이고 뒤집기는 아니지만 인계 수치 바꾸기에 든다.
  - 제안: 4.3 "칼륨이 조금 낮은 걸 표시하기 전에 다시 볼게요."(20자, 정답 17자). 7.1 "전신마취였고 추정 출혈량은 기록지에 적었어요."(21자, 정답 18자).
- **[LOW] 4.3 blank [다시 드러남]** — `low ← low / high / late / old`. en이 hemoglobin에서 potassium으로 바뀌면서 `high`가 "her potassium is a little high"라는, 처치 방향이 반대인 멀쩡한 문장이 됐다. 브리프는 같은 분야의 반대 방향 오답을 허용하므로 실패로 단정하지는 않는다. 유지 여부는 오너 판단에 맡긴다.
- **[LOW] order 4 why [새 값]** — "그 표시 말고 다른 수치는 정상이라고 닫는"이라고 썼는데, 같은 상황 4.4가 혈당이 조금 높다고 한다. 카드 줄 자체는 혈색소와 응고만 말하므로 why만 넘친다.
  - 제안: "…그것을 표시한 뒤, 혈색소와 응고 수치는 정상 범위라고 닫는 순서예요."
- **[LOW] order 16 [B가 본 en, 이번엔 ko만 바뀜]** — 1줄이 받는 사람에게 "keep the pressor titrating"이라고 이미 시켰는데 4줄은 "When you're comfortable, you take over the titration"으로 인수를 뒤로 미룬다. 누가 조절하는지 1줄과 4줄이 어긋난다. 3줄 "While we do that"이 가리키는 것도 흐리다(1줄의 조절인지 2줄의 '분리하지 않기'인지). 인접 교환으로 순서가 뒤집히지는 않는다.
  - 제안: 4줄을 "When you're comfortable with that, I'll step out."으로 바꾼다(ko "그게 괜찮아지면 저는 나갈게요", note 마무리).
- **[LOW] order 6 4줄 [새 값]** — "With that written, let's get on the same page before we go back." 앞 세 줄이 이미 함께 확인하고 기록을 맞췄는데 닫는 줄이 다시 맞추자고 제안한다. 순서는 하나로 정해진다(With that written이 3줄에 매임).
  - 제안: "With that written, we're on the same page before we go back."(ko "적어 뒀으니 수술실에 들어가기 전에 서로 내용이 맞춰졌네요").

## NIT

- **[NIT] 15.4 ko** — "중요한 약물만"의 "만"에 해당하는 말이 지금 en에 없다(옛 en의 Just가 빠짐). 뜻은 통한다.
- **[NIT] 16.4 ko** — disconnect를 16.4와 slider는 "분리", 16.1과 order 2줄은 "연결 해제"로 옮겼다. 한 상황 안에서 하나로 맞추면 좋다.
- **[NIT] 4.4 distractorsKo** — 오답 둘이 모두 재검 이야기("재검 결과예요", "피를 다시 뽑았어요")라 정답만 다른 화제로 남는다. 규칙 위반은 아니다.

## 오너 확인

- 20.1 en "Epi drip at ten micrograms a minute"는 사실과 맞고 위험하지 않다. 성인 에피네프린 지속 주입에서 분당 10마이크로그램은 쓰이는 범위 안이고, 단위와 시간을 말로 풀어 쓴 것은 안전 관행에 맞다. 체중당 용량(mcg/kg/min)으로 오더하는 병원도 많다는 점만 알아 두면 된다. 고칠 것은 없다.

## 점검했고 문제없던 부류

- **길이(V20)**: distractorsKo가 바뀐 19문장 전부 1.25배 또는 3자 이내다(스크립트 확인, 최대 1.25배인 16.3 첫 오답은 4자 차이지만 비율로 통과).
- **chunks**: 주제 전체에서 조각을 이으면 en과 같다(스크립트 확인). 다시 자른 15개 keyPhrase 문장의 조각은 BRIEF의 목록과 같고, 관사·전치사에서 끊긴 조각은 보지 못했다.
- **옛 문자열 잔재**: "hemoglobin is a little low", "Coags came back", "line up our stories", "skip the rest", "Epi drip at ten,", "until her pressure's stable", "anesthesia and nursing match"가 문장·단어 은행·뉘앙스·order 어디에도 남아 있지 않다. 20번 context 장면과 fix, w-epi 예문도 새 문장이다.
- **같은 상황 안 모순(4번)**: 4.1 혈색소·응고 정상, 4.3 칼륨 낮음, 4.4 혈당 높음, slider·swap의 칼륨, order 4가 서로 부딪히지 않는다(위 order 4 why 한 건 빼고).
- **3인칭 호칭**: 바뀐 문장과 오답에서 대화 상대를 그 사람 앞에서 3인칭으로 부르는 곳은 없다. 6.4의 옛 "anesthesia and nursing"이 "our records"로 고쳐졌고, 18.4와 order 18의 the next nurse는 상대 다음 간호사다.
- **why**: 0.4(두 가지 식별자), 6.3(관용구), 6.4, 15.4, 16.3(오더된 목표가 기준), 20.1(단위와 시간을 함께)이 사실이고 ko를 되풀이하지 않으며 새 문장과 맞는다.
- **distractorsKo 안전**: 20.1은 약·용량·단위·속도를 건드리지 않았다. 0.0, 1.2, 6.3, 6.4, 12.3, 16.2, 16.4, 17.3, 18.1은 들리는 자리의 해 없는 세부 하나만 바꿨고 뒤집기가 아니다. 15.4는 첫 오답이 자리(at the bedside → 이송하는 동안)만 바꿨고 둘째 오답은 "라벨로도"라 확인을 대신한다는 뜻이 아니어서 통과로 봤다. 3.0 "부위 표시는 곧 할 거예요", 15.1 "혈액 두 팩을 기다리고 있어요", 18.0 "아직 조절 중이에요"는 상태를 바꾼 오답이지만 잘못된 안심 방향이 아니고 B가 통과시킨 4.2와 같은 틀이라 통과로 봤다.
- **모양이 맞는 decoy**: 0.0, 0.1, 1.2, 1.4, 3.0, 3.4, 4.2, 7.0, 7.1, 9.0, 9.1, 9.2, 10.1, 10.2, 10.4, 12.3, 14.2, 14.3, 15.1, 15.4, 16.2, 16.4, 17.1, 17.3, 18.0, 18.1, 18.4, 19.2, 19.4, 20.0, 20.2, 20.3은 새 조각 하나와 같은 자리·같은 모양이고, 넣은 문장이 ko와 다르다. 20.0 `I'll spell`은 ko "말하면"과 뜻이 갈린다고 봤다.
- **order 인접 교환**: 8장의 1↔2, 2↔3, 3↔4를 바꿔 읽었다(스크립트가 아니라 눈으로). 0, 4, 7, 18, 20은 가리키는 말(that SBAR, those, that flag, that pain med, about it, those signs, That matches, one item closed)로 순서가 하나다. 15는 2↔3(With those running)과 3↔4(On the way)는 매여 있지만 1↔2는 가리키는 말 없이 Situation 표지(SBAR 관행)로만 고정된다. 이 en은 B가 본 그대로다. And·Also·Then으로 묶은 줄은 없다. order 20은 새 20.1 문장을 그대로 실었고 임상 순서(말하기, 되읽기, 확인, 다음 항목)가 맞다.
- **tag·icon**: 15.4 "핵심 먼저"를 비롯해 바뀐 문장의 태그가 역할과 맞고 10자 이하다.
- **되풀이**: 같은 decoy 문자열이 두 번 쓰인 것은 `to the family`뿐이다(위 16.3). 빈칸 오답은 주제에서 최대 3회다.

## 종합 판정

조건부 통과 — 안전 CRITICAL은 없지만, 정답이 여럿인 4.4 빈칸(HIGH 1건)과, 어느 조각과도 바꿀 수 없거나 다시 자른 chunks에 맞추지 않은 decoy 12건·장면 밖이거나 기준을 바꾼 빈칸 오답 5건(MEDIUM 17건)을 고친 뒤에 합쳐야 한다.
