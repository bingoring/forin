# or-surgical-fire 독립 리뷰(Fable) 1 — 상황 0~10

- 대상: `merge/or-surgical-fire.yaml` 상황 0~10(문장 55, 뉘앙스 33, order 11), `B-facts-or-surgical-fire.md`의 0~10 항목, 새 seed 10개(0~9).
- 방법: 빈칸 넷 넣어 읽기, decoy 자리별 조립, order 인접 교환 세 가지(0~9, 제안 줄을 넣은 것 포함), V20 길이(`verify_lesson_content.length_tell`), 오답 전용 어간 빈도(`_ko_stems`, 주제 21상황 전체)를 스크립트로 뽑아 한 줄씩 판정했다. 오답 제안 값은 같은 함수로 길이와 어간 상한을 확인했다.
- 사실 판정의 근거: 검토 A §0(F1~F12) 원문 대조를 따랐다. 「기억 기반」이라고 적은 곳은 이번에 원문을 다시 열지 않았다.
- 건수: CRITICAL 0 · HIGH 1 · MEDIUM 10 · LOW 11 · NIT 3.

## 1. 고칠 것

### HIGH

- **[HIGH] 7.4 decoy `before the case`** — 정답 둘. 마지막 자리에 넣으면 `Let's make sure nothing is wet before the case.`가 되고, ko 「시작 전에 젖은 곳이 없는지 확인합시다.」에 그대로 맞는다(`before we start`와 같은 뜻). 조립 문제에서 맞게 조립하고도 틀린다. 옛 chunks(`before we / start`)에서는 들어갈 자리가 없던 decoy인데, `before we start`를 한 조각으로 다시 자르면서 그 자리를 그대로 대신하게 됐다.
  - 제안: decoy `nothing is kinked`(`nothing is wet` 자리, 같은 모양·같은 분야·다른 뜻). 주제 안에 같은 decoy 없음.

### MEDIUM

- **[MEDIUM] 9.1 오답② 「레이저 전에 산소를 낮춰 달라고 마취과에 말할까요?」** — 정답 「레이저를 쏘기 전에 산소를 낮출 수 있을까요?」와 같은 요청이다. 새 seed에서 상대가 순회간호사라, 스크럽이 순회에게 하는 `Can we lower the oxygen…?`의 실제 뜻이 바로 「마취과에 말해 달라」다(정답에 한 단계를 더한 말 = 정답 둘). 오답①이 사실문이라 같은 틀 오답도 없다.
  - 제안: ② 「레이저를 쏘기 전에 산소 수치를 볼 수 있을까요?」(묻는 항목 산소는 그대로, 동사만 앞 단계로. `lower`에서 들림. 길이 통과, 새 어간 수치 2회·볼 0회).

- **[MEDIUM] 5.3 오답 둘 다 정답과 뜻이 겹침**(확신 중간, 검토 B 통과 값) — `I'll point out the extinguisher`의 ko 「소화기 위치를 짚어 드릴게요」에 대해 ① 「소화기 위치를 팀에 전할게요」 ② 「소화기 위치를 크게 말해 드릴게요」는 둘 다 「위치를 알려 준다」는 같은 일이다. point out은 말로 알려 주는 것도 포함한다. 바꾼 자리(짚다/전하다/말하다)가 en에서 갈리지 않는다.
  - 제안: ① 「들어오면서 비상구 위치를 짚어 드릴게요.」 ② 「들어오면서 경보기 위치를 짚어 드릴게요.」(`extinguisher` 자리에서 들림, 예방 장면이라 해 없음, 길이 통과, 새 어간 비상 2회·경보 0회).

- **[MEDIUM] order 9 — 1↔2 교환이 자연스럽다.** 줄 2 `Now can we lower the oxygen before the laser fires?`의 `Now`는 어느 줄 앞에도 붙는다(And·Then과 같은 부류). 2 → 1 → 3(`With that done`) → 4로 읽어도 말이 되고, 물품과 산소 사이에는 임상 순서도 없다.
  - 제안: 줄 2 `With those ready, can we lower the oxygen before the laser fires?`(12단어, `those`가 줄 1의 드레이프·튜브를 가리킴). ko 「그게 준비되면 레이저를 쏘기 전에 산소를 낮출 수 있을까요?」 줄 2만 고치면 1 → 3 → 2가 아직 읽히므로(줄 3 `With that done`이 줄 1에도 붙음) 줄 3도 `While anesthesia adjusts that, let's put on eye protection before it fires.`(12단어, `that`·`it`이 줄 2의 산소·레이저를 가리킴. ko 「마취과에서 맞추는 동안 쏘기 전에 눈 보호 장비를 착용합시다」)로 함께 바꾼다.

- **[MEDIUM] order 6 — 1↔2 교환이 자연스럽다**(3↔4도 약하게). 줄 1 `Airway cases carry a high fire risk with oxygen.`과 줄 2 `Can we titrate the FiO2 down before cautery?`에 서로를 가리키는 말이 없다. 요청 뒤에 이유를 대는 순서(2 → 1)도 자연스럽다. 줄 4 `With that settled`는 줄 2 바로 뒤에도 붙는다.
  - 제안: 줄 2 `With that risk, can we titrate the FiO2 down before cautery?`(11단어), 줄 4 `Once the surgeon knows, let's be extra careful with every cautery use.`(12단어, ko 「집도의가 알고 나면 소작할 때마다 각별히 조심합시다」).

- **[MEDIUM] 3.3 오답 둘**(메인 표시 값)
  - ① 「집어 들 때마다 보비를 홀스터에서 꺼낼게요.」 — 두 자리(내려놓다 ↔ 집어 들다, 넣다 ↔ 꺼내다)를 모두 반대말로 뒤집었다. 아무도 하지 않을 말이라 듣지 않고 걸러진다(⑤). 검토 B 때부터 있던 꼴이다.
  - ② 「보비 출력은 말씀하시는 대로 맞출게요.」 — 3인칭은 빠졌지만, 새 seed의 학습자는 스크럽이다. 소작기 본체의 출력은 멸균 구역 밖에 있어 순회간호사가 맞춘다(기억 기반). 스크럽이 「맞출게요」라고 하면 역할이 어긋난다.
  - 제안: ① 「내려놓을 때마다 보비 선을 정리할게요.」(`holster` 자리에서 들림, 해 없음) ② 「보비 출력은 말씀하시는 대로 전할게요.」(맞추다 → 전하다 한 낱말). 둘 다 길이 통과, 새 어간은 모두 2회 이하.

- **[MEDIUM] 4.4 빈칸 오답 `sealed`**(검토 B를 거치지 않은 값, 기억 기반·확신 중간) — `I'll check that the drapes are sealed before we start.`는 이 장면에서 맞는 말로 읽힐 수 있다. 두경부 절개를 드레이프 아래 산소와 떼어 놓으려고 접착 드레이프로 절개 부위를 밀봉하는 것은 권고되는 방법이다(ECRI 수술 화재 예방 권고, 기억 기반). 정답 둘 위험.
  - 제안: `sealed` → `wrinkled`(같은 분야, 장면에서 틀림, 주제 안 빈칸 오답으로 0회). `flattened`·`soaked`는 그대로 둬도 된다.

- **[MEDIUM] 6.4 오답① 「소작 전에 이 계획을 집도의와 함께 점검합시다.」**(검토 B를 거치지 않은 값, 확신 중간) — 집도의와 계획을 함께 점검하면 계획을 나눈 것이다. `share the plan with the surgeon`과 뜻이 겹친다(정답 둘).
  - 제안: ① 「절개 전에 이 계획을 집도의와 함께 나눕시다.」(`before cautery` 자리에서 들림, 더 이른 시점이라 해 없음, 길이 통과, 새 어간 절개 1회). ② 「이 결과를」은 그대로.

- **[MEDIUM] 8.4 decoy `so the front desk`** — chunks를 `Let's speak up / so / the whole team hears`로 다시 자른 뒤 decoy가 어느 자리에도 맞지 않는다(옛 chunks는 `so the whole team / hears`였다. 지금은 `so`가 따로 조각이 됐고 decoy에는 동사가 없다). 세 자리 어디에 넣어도 문장이 되지 않아 모양으로 걸러진다. 장면과도 동떨어졌다.
  - 제안: decoy `the whole floor hears`(`the whole team hears` 자리, ko 「팀 전체」와 다른 뜻).

- **[MEDIUM] 뉘앙스 8·2 swap 선택지 `The monitor looked fine earlier, so I'll start.`** — 화자가 순회간호사인데 「내가 (소작을) 시작한다」고 말한다. order 8 줄 4는 같은 이유로 `We'll wait…before cautery starts.`로 고쳤는데 여기는 빠졌다.
  - 제안: `The monitor looked fine earlier, so we can start.`(options와 notes 키를 함께 바꿈. note 내용은 그대로 맞음).

- **[MEDIUM] decoy가 장면과 동떨어진 말(묶음)** — 0~10의 55개 가운데 19개가 병원 건물·사무 낱말이라 읽기만 해도 걸러진다: 0.0 `our coat hooks`, 0.3 `of our lockers`, 1.1 `the elevators`, 1.4 `the ceiling tiles`, 2.0 `in the cafeteria`, 2.4 `for the room number`, 5.1 `The wall clock`, 5.4 `the room number`, 6.1 `the gift shop down`, 6.4 `for the invoice`, 7.3 `under the vending machine`, 8.0 `the ice machine`, 8.1 `the hallway lights`, 8.4 `so the front desk`, 9.0 `and a parking pass`, 9.2 `the right room number`, 9.3 `for the wall clock`, 9.4 `the mop bucket`, 10.0 `The staff lounge`. 같은 낱말도 주제 전체에서 되풀이된다(room number 3, wall clock 2, elevators 3, front desk 3, parking 3, vending machine 2, gift shop 2, cafeteria 2, coat hooks 2 — 문자열이 달라 W18에는 안 걸림).
  - 이번에 새로 쓴 것부터 고치기를 권한다. 5.1 `The wall clock`(대문자라 첫 자리로 드러나기도 함) → `our fire drill dates`. 9.2 `the right room number` → `the right lead apron`. 6.4 `for the invoice` → `with the family`. 나머지는 검토 B 통과 값이라 한 번에 손볼지 메인이 정한다.

### LOW

- **[LOW] 7.0 오답① 「환자 아래와 옆에 소독제가 고여 있습니다.」** — 정답에 장소 하나를 더한 말이라 정답을 품는다(「하나를 더한 말은 정답 둘」). 확신 중간, 검토 B 통과 값. 제안: 「환자 아래 세척액이 고여 있습니다.」(`prep` 자리에서 들림, 길이 통과, 새 어간 0회).
- **[LOW] 0.1 오답② 「고농도 산소, 보비, 알코올 소독제가 이 자리의 주된 화재 위험입니다.」** — 같은 꼴(정답 나열에 항목 하나를 더함)이고 내용도 참이다. 확신 낮음, 검토 B 통과 값. 고친다면 「고농도 산소와 레이저가 이 자리의 주된 화재 위험입니다.」(`Bovie` 자리. 다만 어간 레이는 지금 4회라 이것으로 5회가 된다).
- **[LOW] order 7 — 2↔3 교환이 어느 정도 자연스럽다.** 1 → 3(`So let's blot it out…`) → 2(`That pooled solution can ignite…`)는 보고 → 조치 → 이유로 읽힌다. `So`는 줄 1 뒤에도 붙는다. 제안: 줄 3 `Since it can ignite, let's blot it out before we drape.`(11단어).
- **[LOW] order 1 — 2↔3, order 8 — 2↔3**(확신 낮음, 검토 B와 같은 값) — order 1은 1 → 3(`With that number, can we lower…`) → 2(`I'll check the monitor and confirm that number.`)도 읽힌다. order 8은 1 → 3(`Let's verbalize when it's safe.`) → 2 → 4도 읽힌다. 고친다면 order 1 줄 3 `With that number confirmed, can we lower the FiO2 if it's clinically safe?`(13단어), order 8 줄 3 `Either way, let's verbalize when it's safe.`
- **[LOW] 7.3 `I'll check under the patient's back for any pooling.` — 역할.** 새 seed에서 학습자는 스크럽(멸균 상태)이고, 뉘앙스 7·0은 같은 학습자가 순회간호사에게 「닦아 달라」고 부탁한다. 그런데 7.3은 스크럽이 환자 등 아래를 직접 보겠다고 한다. 눈으로 보는 것까지는 되므로 약하다. 고친다면 비KP라 `Can you check under the patient's back for any pooling?`(필드 다시 씀).
- **[LOW] 3.3·order 3 줄 3 `…every time I set it down` — 역할.** 새 tagline에서 소작기를 내려놓는 사람은 집도의인데 학습자(스크럽)가 자기가 내려놓을 때를 약속한다. 「저부터」로 체면을 살리는 말로 읽을 수 있어 약하다. 고친다면 order 줄 3 `I'll do that every time you hand it back.`과 3.3 en을 함께.
- **[LOW] 10.4 오답① 「…저는 수술 필드를 잘 닦을게요.」**(검토 B를 거치지 않은 값) — 순회간호사가 멸균 필드를 닦는다는 말이고, 지켜보는 일을 다른 일로 바꾼다. 제안: 「선생님이 모니터를 관리하시는 동안 저는 수술 필드를 잘 지켜볼게요.」(상대 쪽 절만 바꿈, 학습자의 감시는 그대로. `FiO2` 자리에서 들림, 길이 통과). ②와 같은 절을 바꾸게 되지만 낱말은 다르다.
- **[LOW] 8.3 빈칸 오답 `refuse`**(검토 B를 거치지 않은 문장) — `Let's refuse to hear it's safe…`는 아무도 하지 않을 말이라 읽기만 해도 걸러지고, 확인을 거부하는 말이다(W21 부류). 같은 자리에 넣어 분명히 틀리면서 우습지 않은 동사를 찾지 못했다(`expect`·`aim`·`ask`는 맞는 말로 읽힌다). 후보는 `offer`이고, 메인이 정한다. 8.2의 `memorize·summarize·visualize`도 소리만 닮은 묶음이다(검토 B 통과 값, 보고만).
- **[LOW] 6.0 빈칸 오답 `gauze`, decoy `a long fire risk`** — 기도 수술에서 마른 거즈는 실제 가연물이라 `…a high fire risk with gauze`가 장면에서 참으로 읽힐 수 있다(확신 낮음. ASA는 발화원 근처 거즈를 적시라고 함, F2). 제안: `gauze` → `saline`(주제 안 빈칸 오답 1회). 다시 쓴 decoy `a long fire risk`는 영어 연어가 아니라 모양으로 걸러진다. 제안: `a high fall risk`.
- **[LOW] 관형절 앞 단계 꼴 「~할 X를 챙기」가 0~10에 셋** — 2.4① 「고인 곳을 닦을 거즈를 챙깁시다」, 7.3① 「고인 곳을 닦을 수건을 챙길게요」, 9.2① 「착용할 눈 보호 장비를 알맞게 챙겨야 합니다」. 9.0① 「…튜브를 챙깁시다」까지 「챙기다」가 넷인데 활용형이 갈려 W19가 세지 못한다(챙깁·챙길·챙겨). 9.0①은 상대가 물품을 가져다주는 순회간호사라 `use`와 뜻도 가깝다. 하나만 고친다면 9.0① 「레이저 안전 드레이프와 적절한 튜브를 주문합시다.」(길이 통과, 새 어간 주문 0회)
- **[LOW] 상황 4에서 「산소 → 열」 바꾸기가 세 문장** — 4.0①(이번에 새로 씀)·4.1①·4.3①. 한 상황 안에서 「열 = 오답」이 된다. 주제 전체로는 「열」이 5번이다(4.0·4.1·4.3·16.0·17.4. 조사가 달라 어간이 갈림). 제안: 4.0① 「연기가 고이지 않도록 드레이프를 텐트처럼 세웁시다.」(길이 통과. 어간 연기는 지금 4회라 5회가 됨). 「습기」는 4.1②에 이미 있어 대안이 못 된다.

### NIT

- **[NIT] ko를 고친 것이 카드에 퍼지지 않음** — order 1 줄 2 ko 「모니터를 확인하고 그 수치를 확인할게요」(1.3 ko는 「살펴보고 … 확인」으로 고침). order 3 줄 2 ko 「그러니 쓰지 않을 때는 소작기를 holster에 돌려놓읍시다」와 뉘앙스 3·0 exKo 「소작기는 holster에 넣어 주세요」(3.0·3.3 ko와 swap 3·2 ko는 「홀스터」). order 0 줄 1 ko 「…가연물부터 확인합시다」(0.0 ko는 「하나씩 짚어 봅시다」).
- **[NIT] 6.4 ko 「이 계획을 집도의와 함께 나눕시다」** — 직역 투다(계획을 나누다). 「집도의에게도 알립시다」가 자연스럽지만, 고치면 오답 둘을 다시 써야 하니 선택 사항이다. 8.3 오답② 「농도 수치가 숫자로 계속 표시됩니다」는 말이 겹친다(「농도가 숫자로」).
- **[NIT] tagline 1·6이 학습자 문장의 앞부분과 겹침** — tagline 1 `…before the surgeon cuts?`와 1.4 `…before the surgeon starts cutting.`, tagline 6 `It's an airway case today…`와 6.3 `This is an airway case, so…`. 학습자의 판단·요청을 먼저 하지는 않으므로 결함으로 보지 않는다.

## 2. seed가 바뀐 상황 판정(0~9)

| 상황 | tagline·persona | 문장·뉘앙스·order의 역할 |
|---|---|---|
| 0 스크럽테크 | 그대로. 묻는 말이고 0.0·order 줄 1이 답으로 이어진다 | 맞음. 뉘앙스 청자 「수술팀」은 상대를 포함한다 |
| 1 마취과 의사 | 그대로(NIT: 1.4와 시점 구가 겹침) | 맞음. 1.4·order의 `the surgeon`은 제3자라 문제없다. order 2↔3만 약함(LOW) |
| 2 집도의 | 그대로. 서두르는 말에 2.0이 바로 제동으로 이어진다 | 맞음. 2.1 빈칸 `supervisor`, order 줄 2 `Let's blot…` 모두 상대 앞 3인칭·명령형이 없다. order 줄 3·4는 확인을 상대에게 묻지만 조건문이라 확인 없는 안심이 아니다 |
| 3 집도의 | 그대로. tagline이 3.0·order 줄 1(위험 지적)을 끌어낸다 | 고칠 곳: 3.3 오답 둘(MEDIUM), 3.3·order 줄 3의 `I set it down`(LOW), holster 표기(NIT) |
| 4 스크럽테크 | 그대로. personality 「협조적이고 세심함」은 묻는 쪽인 상대를 묘사하고 학습자를 묘사하지 않는다 | 맞음. 고칠 곳은 4.4 빈칸 `sealed`(MEDIUM)와 「열」 되풀이(LOW)로, 역할 문제는 아니다 |
| 5 스크럽테크 | 그대로. 5.0이 답으로 이어진다 | 맞음(뉘앙스의 「책임 간호사 → 팀」과 맞음). 5.3 오답 둘(MEDIUM), 5.1 decoy(묶음) |
| 6 마취과 의사 | 그대로(NIT: 6.3과 앞부분이 겹침) | 맞음. 6.2·6.4·order 줄 3의 `the surgeon`은 제3자다. 뉘앙스 6·0·6·2도 묻는 꼴로 일관된다. 고칠 곳: order 1↔2(MEDIUM), 6.4 오답①(MEDIUM) |
| 7 순회간호사 | 그대로. `are you set to drape?`에 7.0 보고가 바로 이어진다 | 고칠 곳: 7.3 역할(LOW). 그 밖의 뉘앙스 셋과 order는 「스크럽 → 순회」로 맞다 |
| 8 스크럽테크 | 그대로. `are we good to go?`에 8.0이 이어진다 | 고칠 곳: swap 8·2 선택지 `so I'll start`(MEDIUM). order 줄 4 `We'll wait…`는 맞다. 8.1 `Can anesthesia…`는 방 전체에 하는 말이라 문제없다 |
| 9 순회간호사 | 그대로. `what do you need me to bring in?`에 9.0·뉘앙스 9·0이 이어진다 | 맞음. 고칠 곳: 9.1 오답②(MEDIUM, 새 상대 때문에 뜻이 겹침), order 1↔2(MEDIUM) |

- 0~9 모두 상대를 그 사람 앞에서 3인칭으로 부르는 문장, 역할을 거꾸로 말하는 문장, 같은 직군 두 사람이 남은 곳은 없다.
- 새 tagline 10개 가운데 학습자의 판단·요청·보고를 먼저 하는 것은 없다.

## 3. 오너 확인(결정 범위 밖, 참고)

- **9.0 `Let's use laser-safe drapes and an appropriate tube.`(약)** — 레이저용 기관 튜브는 마취과 의사가 고르고 넣는다(F2). 새 tagline `what do you need me to bring in?` 뒤에서는 스크럽이 순회간호사에게 튜브를 가져오게 하는 꼴로 읽힌다. 위험하지는 않아 유지해도 된다.

## 4. 점검했고 잘 처리된 부류

- 맞춤법: 0.0① 「떼어 놓읍시다」, 3.0 ko 「돌려놓읍시다」, 3.0① 「닦아 놓읍시다」, 7.1① 「찾읍시다」, 8.4② 「닫읍시다」, 1.2① 「읽읍시다」 모두 바른 꼴이다.
- ko를 고쳐 새로 쓴 오답: 0.0, 1.3, 2.2, 3.0, 3.4, 4.0은 틀 유지·들리는 자리·뜻 구분·안전 모두 통과(4.0①은 「열」 되풀이만 LOW). 3.3만 고칠 것이다.
- 2.1 빈칸 `supervisor`: 상대(집도의)를 3인칭으로 부르지 않고, 넷 중 장면에서 맞는 것은 `manufacturer`뿐이다.
- order 2 줄 2, order 8 줄 4: 새 상대에게 명령형·1인칭 시작이 아니고 인접 교환도 묶여 있다.
- 사실문 오답(B-facts 0.0·0.3·1.1·3.4·4.0·4.3·6.1·7.1·8.1·8.2·9.1·10.1)과 5.0② 「소화기는 쓰기 전에 안전핀부터 뽑습니다.」: 틀린 사실이나 위험한 권고가 없다. 4.0②(산소가 공기보다 조금 무겁다)와 5.0②(핀 먼저)는 기억 기반으로 참이다. 5.0의 옛 오답(압력 게이지 초록색, F10과 어긋남)은 잘 빠졌다.
- 안전: 0~10은 예방 장면이라 불을 키우거나 대응을 늦추는 오답·빈칸·decoy는 없다. 간호사가 산소를 직접 정하는 말은 뉘앙스의 오답 선택지(6·2, 10의 swap)로만 나오고 note가 바로잡는다. 시각 decoy 7.1 `before we scrub`·8.3 `before I scrub`은 조치를 늦추지 않는다.
- V20 길이: 0~10 위반 0건. 오답 전용 어간: 5회 넘는 것 0건. 다만 화재·소독·위험·있습·산소·전에·기록·환자·있어가 정확히 5회라, 고칠 때 이 어간을 더하면 넘는다(4.4의 「기록해 둘게요」가 기록의 다섯 번째다).
- 오답 둘 다 사실문인 문장: 0~10에서 0건. 오답 어미(`~답니다·~랍니다·~려고`): 0건.
- 빈칸 55문장 × 선택지 넷: 위에 적은 4.4 `sealed`·6.0 `gauze`·8.3 `refuse`·8.2 묶음 말고는 품사가 같고, 관사·문법으로 걸러지는 것이 없고, 장면에서 정답이 둘인 것도 없다. 주제 전체에서 4번 이상 쓴 빈칸 오답도 없다(3번이 최대).
- order 인접 교환: 0·2·3·4·5는 세 교환 모두 앞 줄을 가리키는 말(`Of those`·`any of that`·`So`+`do that`·`With that gap`·`It says`·`both of them`)로 묶여 순서가 하나다. 1·6·7·8·9는 위에 적었다.
- 다시 자른 chunks 자체: 0.3·1.4·2.1·4.3·5.0·5.1·5.3·6.0·6.3·7.3·7.4·8.4·9.1·9.2·9.4·10.4 모두 구 경계에서 끊겼다. 다시 자르지 않은 keyPhrase 2.2 `linger if we rush / this step`, 8.2 `when the oxygen / is safe`는 경계가 어색한 채 남았다(보고만).
- 다시 자른 chunks와 빈칸·decoy의 어긋남: 8.4만 어긋난다. 0.3·1.4·2.1·4.3·5.0·5.3·6.0·7.3·9.1·9.2·9.4·10.4는 decoy가 들어갈 자리가 있다. 9.1 `the music`은 장면 안의 틀린 말로 좋은 예다.
- 새 문장의 why·tag·icon(4.4·6.4·8.3·10.4): 사실이고 ko 되풀이가 아니며 새 seed와 맞는다.
- 뉘앙스 0~9의 cue·scene who·swap who: 새 상대와 화자·청자가 맞는다(8·2 선택지 하나만 예외).
- 10: 10.4의 빈칸·decoy·why는 문제없다(오답①만 LOW). 10.1 사실문 오답 둘은 참이고 안전하다.

## 종합 판정

CRITICAL 없음. HIGH 1건(7.4 decoy 정답 둘)과 MEDIUM 10건을 고치면 상황 0~10은 내보낼 수 있다. seed 10개(0~9)의 tagline·persona는 모두 그대로 써도 된다.
