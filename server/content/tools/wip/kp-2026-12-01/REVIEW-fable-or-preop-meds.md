# or-preop-meds — 독립 리뷰 (Fable, 검토 B 뒤에 바뀐 값)

대상: `REVIEW-input-or-preop-meds.md`의 문장 36개와 order 5장. 최종 파일 `or/or-preop-meds.yaml`로 상황 전체·nuance를 대조했다.
판정 원칙: 검토 B가 볼 수 없었던 것만 결함으로 센다(바뀐 값, 또는 chunks를 다시 잘라 새로 생긴 조립). 옛 chunks에서도 같은 조립이 나오던 decoy는 결함으로 세지 않고 아래 "점검하고 넘긴 것"에 적었다.

CRITICAL 0 · HIGH 0 · MEDIUM 2 · LOW 6 · NIT 3

## 고칠 것

### MEDIUM

- `[MEDIUM]` **10.4 decoy `at home`** — 옛 문장에서는 `today` 자리에 들어갔다(Missing a stress dose **at home** could…). 새 chunks `If you need / a stress dose / , missing it / could put you / at risk`에는 그 자리가 없다. 모양이 맞는 곳은 `at risk`뿐인데 "could put you at home"은 말이 안 돼서 모양만 보고 걸러진다(TASK B 실패 7 "어느 조각 자리에도 맞지 않는 장소 구"). `at home`은 5.4 decoy와도 겹친다.
  - 제안: `a test dose` → "If you need a test dose, missing it could put you at risk."(`a stress dose`와 같은 자리·같은 모양, ko의 '스트레스 용량'과 다름, 그대로 말해도 해 없음)

- `[MEDIUM]` **15.2 decoy `a stat CBC`** — `and`가 홀로 선 조각이 되면서 새 조립이 생겼다: "I'll draw a stat coag panel **and a stat CBC**." 옛 chunks(`and stay / on it`)에서는 못 만들던 문장이다. 출혈 장면에서 문법도 임상도 맞는 말이라(TASK B 실패 7 "다른 행동의 맞는 문장이 되는 decoy"), 학습자가 장면에 맞는 영어를 만들고 틀린다. 틀리는 방향도 `stay on it`(계속 지켜보기)을 빼는 쪽이다.
  - 제안: `I'll print` → "I'll print a stat coag panel and stay on it."(첫 조각 자리에만 맞고, 이 장면에서 맞는 행동이 아니며, 이 문장 빈칸 선택지 draw·read·spin·wipe와 겹치지 않음). 명사구 decoy는 무엇이든 `and` 뒤에 올 수 있어 같은 문제가 남는다.

### LOW

- `[LOW]` **18.3 distractorsKo ①** `스텐트를 정확히 언제 넣었는지 확인한 건 적을게요.` — 정답 행동(확인)을 품고 '적기'를 덧붙인 모양이라 정답 둘에 가깝고(브리프 "정답 행위에 하나를 더한 말", TASK B 실패 4), "확인한 건 적을게요"는 한국어로도 어색하다.
  - 제안: `스텐트를 언제 넣었는지 확인하기 전에 기록을 열게요.`(공백 뺀 23자/정답 20자, 정답 동사를 종속절에 남긴 앞 단계. '확인하기'는 오답 전용 4회 → 5회로 상한에 닿는다)

- `[LOW]` **19.2 distractorsKo ①** `보고한 시간은 차트에 남길게요.` — 14.4 오답 ①(`집도의께 보고한 내용은 기록에 남길게요.`, 검토 B 때 그대로)과 "보고한 … 남길게요" 틀이 같다. 둘 다 보고 문장의 오답이 기록으로 옮겨 간 모양이다(TASK B 실패 3). 보고를 이미 한 것으로 전제하므로 그대로 말해도 해는 없다. 보고 대상·시점을 건드리지 않는 같은 모양의 대안을 확인된 값으로 내지 못해 제안 값은 없다. 둘 중 하나를 다른 틀로 바꾸면 되풀이는 풀린다.

- `[LOW]` **8.3 distractorsKo ②** `조영제는 엑스선 검사 영상을 더 선명하게 보이게 해 줘요.` — 같은 상황 8.1의 오답 ①(`조영제는 영상을 선명하게 보이게 해 줘요.`)과 뜻이 같다. 8.1에서 오답으로 본 말이라 듣지 않고 걸러진다.
  - 제안: `조영제가 들어갈 때 몸이 잠깐 따뜻해질 수 있어요.`(공백 뺀 21자/정답 26자 = 1.24배, 정맥 조영제의 흔한 느낌이라 사실)

- `[LOW]` **order 14, 3↔4 교환** — 줄 3·4는 검토 B 때와 같지만 카드가 바뀌어 다시 봤다. 바꿔 읽으면 "He took a full dose about six hours ago. / Right after telling you, I'll let the surgeon know too. / Because of that dose, I wanted to flag this before the case moves forward."로 여전히 자연스럽다. 줄 4의 `Right after telling you … too`는 줄 3을 가리키지 않고, `that dose`는 두 줄 건너서도 풀린다.
  - 제안: 줄 4 `After flagging it to you, I'll let the surgeon know too.` / ko `선생님께 알렸으니 바로 집도의께도 알릴게요`(줄 3의 flag를 받아 순서가 하나로 정해짐, 11단어)

- `[LOW]` **5.3 decoy `a quick blood draw`** — `before`가 홀로 서면서 "This is just a quick finger stick **before a quick blood draw**."라는 말이 되는 새 조립이 생겼다(15.2와 같은 원인. ko '들어가시기 전에'와는 다르고 해는 없음). 같은 원인으로 4.0도 "Do you take **any other sleeping pill or** any other blood-thinning pill?"이 새로 만들어진다(NIT 수준, 아스피린이 빠져 ko와 다름).
  - 제안(5.3): `you go home` → "…before you go home."(`you go back` 자리에만 맞음)

- `[LOW]` **4.0 ko·distractorsKo ①·order 4 줄 1 ko** — `다른 피를 묽게 하는 약`은 '다른 피'로 먼저 읽힌다. 오답 ①의 `피를 묽게 하는 것`도 약을 '것'으로 받아 어색하다.
  - 제안: ko `아스피린이나 피를 묽게 하는 다른 약을 드시나요?`, 오답 ① `약 목록에 아스피린이나 피를 묽게 하는 다른 약이 있나요?`(공백 뺀 24자/21자), order 4 줄 1 ko도 같이.

### NIT

- `[NIT]` **5.2 why** — `let me tell you은` → `let me tell you는`(조사).
- `[NIT]` **19.2 why** — "상대를 3인칭으로 부르지 않고도"는 저작 규칙의 말이라 학습자에게는 낯설다. 제안: `as well은 지금 듣고 있는 집도의에 더해 마취팀에도 알린다는 뜻이에요. I'm reporting this…now로 …`
- `[NIT]` **nuance 14·19 (범위 밖, 정면충돌 아님)** — slider 14 정답 칸은 `I'll tell the surgeon and anesthesia now.`인데 example은 새 14.4(surgeon만)이고, slider 19 정답 칸도 `anesthesia and the surgeon`인데 example은 새 19.2다. 두 slider 모두 cue 화자가 제3자(Preop nurse·Lab)라 상대를 3인칭으로 부르는 문제는 아니다. context 19·swap 19의 `who`는 `간호사 → 마취과`인데 persona는 집도의다. 다음에 nuance를 손댈 때 맞추면 된다.

## 점검하고 넘긴 것

- **안전(오답·빈칸·decoy)**: 새로 쓴 오답 11문장(4.0·5.2·8.3·12.2·14.0·15.4·17.4·18.3·19.1·19.2·20.2)에서 잘못된 안심, 곁 떠나기, 보고 늦추기, 호출·보고 대상 바꾸기, 의사 몫 하기, 결과 보장은 없다. 19.1 오답 ①(`빠르게`)은 우려 전달 모양을 그대로 두고 진행을 판정하지 않는다. 17.4 오답 ①(혈당기 켜 두기)은 정답 동사를 남긴 앞 단계다.
- **옛 chunks에서도 같은 조립이 나오던 decoy(새 결함 아님)**: 2.0 `last night`, 5.0 `your sugar log`, 6.0·6.2, 8.2 `we start the dye`(장면에서 맞는 말이지만 옛 `start the dye`와 같은 조립), 8.3 `on the pump`(이 장면에 펌프는 없지만 옛 문장에서도 `on your kidneys` 자리에 들어감), 9.1, 10.1, 11.4 `with your dentist`, 14.1, 17.0, 17.2, 17.4 `her temperature`, 18.1, 19.3, 20.0, 20.3. 참고로 12.2 `with juice`(chunks·decoy 그대로, 범위 밖)는 금식 환자에게 "주스로 처치"가 조립되므로 다음 손질 때 볼 만하다.
- **새 decoy 조립이 ko에 맞는 다른 문장이 되는가**: 0.4·3.1·3.2·4.0·4.1·14.0·14.4·18.3 `exactly why`·19.1 `in clinic`·19.2 `by phone`·20.2 `it's beeping` 모두 ko와 뜻이 갈린다. 정답 둘 없음.
- **빈칸**: 10.4 `missing`(대소문자만 바뀜), 17.4 `give`, 18.3 `exactly`, 19.1·19.2·20.2·14.0·14.4·8.3 — 품사 같고 정답이 하나로 정해지며 넣어 읽어 위험한 지시가 되는 선택지는 없다. 주제 전 문장에서 answer가 새 chunks의 조각 하나 안에 들어 있다(스크립트 확인, 어긋남 0).
- **distractorsKo ①~⑥·길이**: 검사기 V20 기준(공백 뺀 글자 수, 1.25배 넘고 3자 넘게 차이)으로 바뀐 문장 모두 통과한다. ko가 줄어든 14.4도 15자 대 18·15자로 통과하고 하나가 정답 길이 이하다. 위 제안 값도 같은 기준으로 확인했다. 뒤집기·부정 없음. 어미는 모두 해요체(`~답니다·~랍니다` 없음). 15.4는 정답 `두죠`에 맞춰 오답 ①도 `드리죠`다. 오답 둘 다 사실문인 문장은 8.3·14.0 둘이고 둘 다 정답도 사실·보고문이라 모양으로 갈리지 않는다.
- **되풀이(스크립트로 셈)**: decoy 중복은 최대 2회, 빈칸 오답 중복은 최대 3회(W18 안쪽). 오답 전용 낱말은 `목록` 5·`켜다` 5·`메모` 5·`차트` 4로 상한 안쪽이다(새 값이 늘린 것은 `차트` 1, `남길게요` 1). '적다' 4문장·'적히다' 3문장은 검토 B 때와 같은 수다.
- **why**: 8.3(메트포르민은 신장으로 배설, 조영제의 신장 부담), 10.4(조건·가능성 표현), 14.0(이름 먼저, 침상은 위치), 14.4, 17.4(처치 뒤 몇 분 뒤 재측정), 18.3, 19.1(판정은 집도의 몫), 20.2 모두 사실이고 ko를 되풀이하지 않는다.
- **tag·icon**: 18.3 `확인 약속`·check, 19.1 `우려 전달`·faceWorried, 20.2 `안심·공감`(10자 이하) 맞음.
- **order**: 4(1↔2·2↔3·3↔4 모두 부자연), 8(줄 3 `That's because the dye…`가 줄 2를, 줄 4 `Given that risk`가 줄 3을 받음, 13단어), 10(`Over that time`·`That's because`), 17(`Because of that`·`While help comes`·`after we give the D50`, 처치를 미루는 조건 없음) 순서가 하나로 정해진다. persona·brief·goals와 맞다. 14는 위 LOW.
- **goal 번호**: 바뀐 문장 모두 goals와 맞다. 8.3은 위험 설명이라 goals[1]에 더 가깝지만, 이 주제는 21상황 모두 네 번째 문장이 goal 1인 구조이고 검토 B 때와 같은 값이라 결함으로 세지 않았다.
- **대화 상대 3인칭**: 14.0·14.4(마취과 의사 앞에서 surgeon만 3인칭), 19.1·19.2(집도의 앞에서 anesthesia만 3인칭), order 14 줄 4 `telling you` 모두 맞다. 오답에도 상대를 3인칭으로 부르는 말은 없다.
- **옛 문자열 잔존**: `The patient in bed 4`·`try not to worry`·`right after we give`·`Tell me exactly when the stent`·`Metformin and contrast dye together`·`stress dose today`는 파일 어디에도 없다. context 17 fix는 새 17.4로 맞춰져 있다.
- **오너 확인으로 올릴 en**: 없음(19.2·19.1·14.0·20.2 모두 사실·안전에 문제없음).

## 종합 판정

조건부 통과 — 환자 안전에 걸리는 결함(CRITICAL·HIGH)은 없고, MEDIUM 2건(10.4·15.2 decoy)은 머지 전에 고치기를 권하며 LOW·NIT 9건은 재량이다.

## 재확인 (2026-12-02, 같은 리뷰어)
- 반영: MEDIUM 2·LOW 5·NIT 2(`or/_fable_or-preop-meds.py`). 그대로: 19.2 오답①(제안 값 없음·해 없음), 4.0 decoy 새 조립(NIT), nuance 14·19 듣는 사람(범위 밖 — README 남은 작은 일).
- 제안과 다르게 넣은 값 셋 → 모두 **통과**.
  1. 18.3 오답① `스텐트를 언제 넣었는지 확인하려고 기록을 열게요.`(제안의 `~기 전에`는 W19 `전에` 6회) — 정답 동사를 종속절에 남긴 앞 단계, 22자 대 20자, `~려고` 오답 1·정답 0.
  2. 4.0 오답① `약 목록에 아스피린이나 피를 묽게 하는 다른 약도 있나요?`(제안의 `약이`는 W19 6회) — 24자 대 21자, 뜻 그대로.
  3. 19.2 why `as well은 지금 듣고 있는 집도의께 더해 마취팀에도 알린다는 뜻이에요. …` — 사실, ko 되풀이 없음.
