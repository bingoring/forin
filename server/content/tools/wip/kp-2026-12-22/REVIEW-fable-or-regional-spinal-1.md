# or-regional-spinal — Fable 독립 리뷰 1 (상황 0~10)

- 대상: `REVIEW-input-or-regional-spinal-1.md`, `B-facts-or-regional-spinal.md`(범위 안), `merge/or-regional-spinal.yaml`(상황 8·10 전체와 단어 카드 대조용)
- 기계 확인(스크립트): 상황 0~10 문장 56개의 distractorsKo 길이(V20)는 위반 0, 문장마다 오답 하나는 정답 길이 이하. 주제 전체 오답 전용 어간은 최대 5회(「동의」), 빈칸 오답은 최대 3회, decoy는 최대 2회. 아래 제안 값도 같은 스크립트로 길이·어간을 다시 쟀다(모두 통과, 새 어간은 최대 4회 → 5회 이하).
- 건수: HIGH 1 · MEDIUM 6 · LOW 11 · NIT 4 · 오너 확인 3
- 빈칸 오답은 한 가지 선으로 봤다(검토 B 「판정 기준」): 수술실에서 쓰는 낱말이고 그 자리에서 분명히 틀리면 통과(1.0·2.2·5.2·5.3·7.1·10.1), 분야와 상관없는 낱말이라 읽기만 해도 걸러지면 지적(1.4 감각 동사, 10.3 감정 낱말), 넣어 읽으면 다른 처치로 읽히면 지적(7.4 clamping).

## 1. 고칠 것

### HIGH

- **[HIGH] 9.4 오답①** 「가만히 계세요 — 또 느껴지면 바로 말씀해 주세요.」
  - 정답은 「지금 바로 마취과에 알리고 있어요」인데, 이 오답은 알리기를 빼고 「다시 느껴지면 말해 달라」로 바꿨다. 지시문 사냥 목록의 「증상 알리기를 빼거나 다시 재 보기로 바꾸기」에 그대로 해당한다.
  - 같은 상황 slider 9가 `Let's wait and see if it happens a second time.`을 틀린 말로 가르치는데, 이 오답이 같은 태도다.
  - 한편 order 9 줄 3(`…let me know right away if that feeling returns.`)과 keyPhrase 9.0이 거의 같은 말을 맞는 말로 쓴다. 학습자는 같은 상황에서 맞다고 배운 말을 여기서 오답으로 만난다.
  - 제안: 「말씀 잘하셨어요 — 지금 바로 마취과에 알리고 있어요.」(23자, 정답 22자, 오답②가 22자라 하나는 정답 길이 이하). 알리기를 남기고 앞 절만 바꾼다. `Stay still`이 들리는 자리에서 갈리고, 몸을 움직이게 하는 말도 결과를 안심시키는 말도 아니다. 「손을 잡으세요」처럼 움직임을 부르는 앞 절은 바늘이 들어가 있는 장면이라 쓰지 않는다.

### MEDIUM

- **[MEDIUM] order 7 줄 3·4** `Besides the ephedrine, I'll grab atropine…` / `With both drugs ready, I'll watch the numbers…`
  - 줄 2가 질문(`Do you want fluids, and should I have ephedrine ready?`)으로 바뀌었는데, 줄 3은 답을 듣기도 전에 에페드린 준비를 전제한다. 저작 지시서의 「앞 질문의 답을 '예'로 전제한 order 줄」에 해당한다.
  - 줄 4는 아무도 요청하지 않은 아트로핀까지 넣어 「두 약이 준비됐다」고 말한다. BRIEF 공통 선 3(마취과의 약을 「준비됐다」고 하는 말은 요청이 있을 때만)에 걸린다.
  - 제안:
    - 줄 3 `Whatever you decide on those, I'll grab atropine in case the rate keeps dropping.` · ko 「어느 쪽으로 정하시든, 맥박수가 계속 떨어질 때를 대비해 아트로핀을 챙길게요」
    - 줄 4 `With the atropine in reach, I'll watch the numbers and call out any change.` · ko 「아트로핀을 손 닿는 곳에 두고 수치를 지켜보며 변화가 있으면 말씀드릴게요」
    - why 「수치 변화를 보고하고, 수액과 약을 쓸지 묻고, 어느 쪽으로 정하든 아트로핀을 챙기겠다고 한 뒤, 그것을 곁에 두고 수치 변화를 알리겠다고 말하는 순서예요.」
    - 인접 교환: 2↔3은 `those`가 가리킬 것이 없고, 3↔4는 `the atropine`이 `I'll grab atropine`보다 먼저 나와 둘 다 부자연스럽다. 두 줄 모두 15단어 이하.

- **[MEDIUM] 뉘앙스 7·2 swap 정답** `Fluids and ephedrine are ready if you want them.` (who 「저혈압을 보고한 뒤」)
  - 새 tagline과 7.1 아래에서는 준비할지 아직 묻는 단계인데, 정답이 요청 없이 「준비돼 있다」고 말한다. 17.1(K13)·15.2(K11)를 `is ready`에서 `I'll grab/bring`으로 바꾼 것과 같은 잣대(공통 선 3)에 걸린다.
  - 제안(가장 작게): who를 「간호사 → 마취과 의사 · 준비해 두라는 답을 들은 뒤」로 바꾼다. 그러면 정답·notes·why가 그대로 맞는다.
  - 뉘앙스 7·1 context의 `I have fluids and ephedrine ready if you want them…`과 차트 장면은 장면이 따로 서는 카드라 그대로 둬도 된다(LOW).

- **[MEDIUM] order 3 — 줄 2↔3을 바꿔도 자연스럽다**
  - 줄 1 → 줄 3(`I'm watching your blood pressure and heart rate closely.`) → 줄 2(`It's the monitor tracking your numbers — let me check them.`) → 줄 4(`Right now, both look good.`)로 읽으면 「확인해 볼게요 → 지금은 둘 다 좋아요」가 되어 오히려 더 매끄럽다. 줄 3에는 줄 2를 가리키는 말이 없다.
  - 제안: 줄 3 → `Those numbers are your blood pressure and heart rate, and I'm watching them closely.`(14단어) · ko 「그 수치는 혈압과 심박수이고, 제가 자세히 지켜보고 있어요」 · note 감시. why의 「무엇을 지켜보는지 알린 뒤」는 그대로 맞는다.
  - 그러면 2↔3은 `Those numbers`가 `your numbers`보다 먼저 나오고, 3↔4는 `both`가 가리킬 것이 없어 순서가 하나로 정해진다.

- **[MEDIUM] 3.0 오답①** 「그 삐 소리는 모니터가 맥박을 세는 소리예요 — 확인해 볼게요.」
  - 참인 말이고(맥박 산소 측정기는 박동마다 소리를 낸다 — 출처를 찾지 않고 기억에 기댄 판정), 맥박은 정답의 「수치」 가운데 하나다. `tracking your numbers`를 듣고도 「맥박을 세는」을 풀어 쓴 번역으로 고를 수 있다. 저작 지시서의 「참인 사실은 정답 둘」「반만 다르고 뜻은 같은 말」에 해당한다.
  - 제안: 「그 삐 소리는 혈압계가 수치를 재는 소리예요 — 확인해 볼게요.」(26자, 정답 28자). 기계 자리를 바꿔 `monitor`가 들리는 자리에서 갈리고, 「확인해 볼게요」가 남아 안전하다. 새 어간 「혈압」은 주제에서 4회 → 5회.
  - 오답② 「…모니터와 전극을 함께 확인해 볼게요.」는 통과.

- **[MEDIUM] 8.2 오답①** 「마취 범위를 살필 수 있게 마취과에 알릴게요.」
  - 8.2의 ko가 「마취를 보강할 수 있게…」로 바뀌면서 「범위」가 정답에서 빠졌다. 단어 카드 w-coverage의 ko는 「마취 범위」라서, `coverage`를 들은 학습자가 「마취 범위」가 적힌 오답 쪽으로 끌린다. 단어 카드의 뜻이 오답에만 남았다.
  - 제안: 오답① → 「통증을 살필 수 있게 마취과에 알릴게요.」(17자, 정답 18자). `add more coverage`가 들리는 자리이고 알리기는 그대로다. 새 어간 「통증」은 0회, 「살필」은 1회.
  - 대신 정답 ko를 「마취 범위를 넓힐 수 있게 마취과에 알릴게요.」로 되돌리는 방법도 있다(이 경우 8.4 ko도 같이 맞춘다).

- **[MEDIUM] 10.1 decoy `a quick press`**
  - 넷째 자리에 넣으면 `Let me check your bladder with a quick press.`가 된다. 문법이 맞고, 방광을 눌러 확인한다는 실제로 있는 다른 사정 방법으로 읽힌다. 사냥 목록의 「확인 방식을 바꾸기」에 해당하고, 오답② 「아랫배를 만져 방광을 확인할게요.」와 같은 내용이 한 카드에 두 번 나온다.
  - ko(「스캔」)와는 맞지 않아 정답 둘은 아니다. 다시 자르기 전 decoy `press`도 같은 문장이 조립됐으므로 검토 B는 통과시킨 값이다.
  - 제안: decoy → `a quick note`(조립 `…with a quick note.`는 뜻이 서지 않고 해가 없다. 주제에서 0회).

### LOW

- **[LOW] 2.4 오답①** 「마취가 아직 고르지 않아 양쪽을 확인하고 있어요.」 — 정답과 둘로 읽히지는 않는다. 다만 간호사가 확인도 전에 블록이 고르지 않다고 판정해 환자에게 말하는 꼴이고(블록 판정은 마취과 몫, 환자 불안), 「고르게 됐는지」를 「고르지 않아」로 뒤집은 모양이다. 제안: 「마취가 고르게 됐는지 보려고 위쪽부터 확인하고 있어요.」(24자, 정답 23자, `both sides`가 들리는 자리).
- **[LOW] 7.1 오답①** 「수액 속도를 올릴까요, 에페드린도 준비해 둘까요?」 — 질문 꼴은 지켰다. 그러나 수액이 이미 달려 있는 수술실에서 `Do you want fluids`는 사실상 수액을 더 빨리 주느냐는 뜻이라 정답과 뜻이 가깝고, 「속도를 올릴」에 해당하는 말이 영어에서 들리지 않는다. 제안: 「수액을 쓸까요, 에페드린 유효기간도 볼까요?」(20자, 정답 19자). 오답②(라벨)와 함께 둘째 절만 갈리게 된다.
  - 오답②는 통과. 두 오답 모두 질문을 통보로 바꾸지 않았고 결정 대상도 그대로다.
- **[LOW] 7.4 빈칸 `clamping`** — `clamping fluids`는 저혈압 장면에서 수액을 잠근다는 말로 읽힌다(위험한 처치를 보기로 보여 주는 꼴). 제안: `taping`으로 바꾼다(주제에서 0회).
- **[LOW] 7.4 why** — 7.4 `I'm keeping fluids and ephedrine ready for you.`는 7.1에 「그렇게 해 달라」는 답을 들은 뒤에만 맞는 말이다(공통 선 3). 문장 낱장에는 장면 표시가 없어 요청 없이 준비됐다고 말하는 것으로도 읽힌다. swap 7은 who가 시점을 「보고한 뒤」로 못 박아 MEDIUM, 7.4는 시점이 열려 있어 LOW로 봤다. 제안 why: 「keeping ... ready는 약을 쓰자는 말이 아니라, 준비해 두라는 답을 들은 뒤 준비 상태를 알리는 말이에요. 쓸지는 마취과가 정해요.」
- **[LOW] 7.2 오답②** 「맥박수는 모니터 오른쪽 아래 숫자로 나와요.」 — 화면 배치는 기종과 설정마다 달라 사실로 가르칠 수 없다(원문 확인은 못 했다. 기억으로는 심박수가 화면 위쪽에 있는 배치가 흔하다). 제안: 「맥박수는 모니터에 숫자로 계속 나오고 있어요.」(20자, 정답 23자, 오답①도 20자).
- **[LOW] 1.4 빈칸** `feel ← see·smell·taste` — `You'll see/smell/taste a small pinch`는 수술실 낱말이 아니라 감각 동사라서 읽기만 해도 걸러진다(파일럿 갈래 2). 2.1도 같은 묶음(see·hear·taste)을 쓴다. 제안: 빈칸을 `pinch`로 옮기고 보기를 `pinch·stitch·scrub·clamp`로(셋 모두 주제 빈칸에서 0회, 관사 `a small`과 맞음).
- **[LOW] 6.1 decoy `a quick look`** — 다시 자른 chunks에서 둘째 자리에 넣으면 `Take a quick look for me — how does that feel?`이 맞는 영어 문장이 된다(옛 chunks에서는 조립되지 않았다). ko와는 맞지 않아 정답 둘은 아니지만, 가슴이 답답한 환자의 호흡 확인이 다른 말로 바뀐다. 제안: `a soft pillow`(주제에서 0회).
- **[LOW] 뉘앙스 3·0 slider why** 「먼저 수치를 보고, 그다음 소리가 무슨 뜻인지 설명해요.」 — 새 keyPhrase 3.0과 order 3 줄 2는 소리의 정체를 먼저 말하고 확인한다. 순서가 반대라 학습자가 헷갈릴 수 있다. 제안: 「소리가 모니터에서 난다고 알려 주더라도, 괜찮은지는 수치를 본 뒤에 말해요.」
- **[LOW] 10.3 빈칸** `full ← angry·proud·lucky` — 감정 낱말이라 읽기만 해도 걸러지고, 같은 묶음이 4.0·4.3·9.0에도 돈다(angry·proud 각 3회로 상한 안). 검토 B가 본 값 그대로이고, 몸 감각 낱말(tight·numb·itchy)로 바꾸면 장면에서 맞는 말이 되므로 그대로 둬도 된다.
- **[LOW] 단어 카드 w-right** — ko 「바로」가 w-far의 distractorsKo(「바로」「곧장」)에 오답으로 들어 있고, distractorsKo(「나중에」「천천히」)는 w-immediately(ko 「즉시」)와 똑같은 묶음이다. 「천천히」는 w-still에도 있다. 카드 안에서 정답이 둘이 되지는 않는다. 바꾼다면 w-right의 오답을 「대충」「멀리서」처럼 다른 묶음으로.
  - 3.4·4.3의 `right now`는 ko가 「지금」뿐이라 `right`에 해당하는 「바로」가 없다. cue가 「'지금', '여기' 앞에 붙어 힘주어 말할 때」라고 풀어 주므로 틀리지는 않는다. 6.2·9.0·9.4·4.2는 「바로」로 맞는다.
- **[LOW] 단어 카드 w-area** ko 「구역」 ↔ 1.2 문장 ko 「부위」 — 「부위」는 w-site의 ko(「(수술) 부위」)이기도 해서 두 단어의 뜻이 문장에서 겹쳐 보인다. 헷갈릴 만하다(약). 바꾼다면 w-area ko를 「부위(구역)」으로.

### NIT

- **[NIT] 2.2 오답②** 「느끼신 곳을 마취과 의사에게 그대로 전할게요.」 — 같은 상황 swap 2의 정답(`I'll tell the anesthesiologist what you feel`)과 같은 말이라, 맞다고 배운 말이 여기서는 오답으로 나온다. 영어 문장은 주어부터 달라 듣기로는 분명히 갈리고 해가 없다. 「마취과 의사가 ~할 거예요」 틀로 바꾸면(지켜볼·기록할) 모두 참인 말이 되어 더 나빠지므로 그대로 두기를 권한다. 오답① 「…설명할 거예요.」는 통과.
- **[NIT] order 2 줄 1·2** `…starting low and moving up.` / `…as I move up.` — 같은 말이 잇달아 나온다. 줄 1을 `I'll touch you with something cold, starting at your legs.`로 줄일 수 있다.
- **[NIT] w-draw** 「(주사기에 약을) 뽑다」 ↔ 5.1 「준비된」·5.4 「준비하기 전에」 — cue가 풀어 주어 헷갈릴 정도는 아니다.
- **[NIT] w-block** 「블록(신경 차단)」 ↔ 2.4 「마취」 — 환자에게 쉬운 말로 옮긴 것이라 괜찮다.

## 2. 오너 확인(keyPhrase en·seed라 고치지 않고 의견만)

- **9.0** `Tell me right away if you feel any shooting or electric feeling.` — 새 tagline은 방금 이상한 느낌이 지나갔다고 말하며 정상인지 묻는데, 첫 대답이 「앞으로 느끼면 말해 달라」라서 방금 한 호소를 받지 않는다. 첫 응답으로는 부자연스럽다. 9.1(어느 다리인지)이나 9.2(알리기) 뒤에 오는 말로는 맞다. 고친다면 `…if you feel that shooting or electric feeling again.`처럼 방금 일을 받는 꼴이 낫다. 사실·안전 문제는 아니다.
- **0.0 ↔ tagline 0** — 환자가 `Can you help me curl forward?`라고 먼저 말해, 학습자의 첫 keyPhrase 앞머리 `Curl forward`를 미리 준다(약). 요청에 방법으로 답하는 말이라 공통 선 2로 볼 수 있다.
- **5.0 ↔ tagline 5** — 의사가 `can you check it with me?`라고 청한 뒤 학습자가 `Can we confirm…?`으로 다시 청한다(약). 확인할 항목을 꼽는 말로 읽을 수 있어 그대로 둘 만하다. 5.1·slider 5 cue(이미 뽑음)와 5.4·swap 5(뽑기 전)의 시점 차이는 새 tagline(`Here's the local`)과 부딪히지 않는다.

## 3. seed가 바뀐 상황별 판정

### 0. 척추마취 체위 보조
- tagline·persona: 그대로(위 오너 확인의 약한 의견 하나).
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳 없음.
  - 0.0 decoy `, like a snail`: 넷째 자리 조립이 맞는 영어지만 ko(새우)와 달라 정답 둘이 아니고 해가 없다. 통과.
  - 0.0 오답① 「공처럼」: 동작은 같아도 `shrimp`가 들리는 자리라 통과(0.3의 「강아지처럼」과 같은 꼴).
  - 0.0 오답②(B-facts) 「침대 끝에 앉아 발을 받침대에 올려 보세요.」: 사실이고 안전하다.
  - 0.2 새 오답 둘, 0.5 decoy `into the bed`, order 0 줄 2: 통과.

### 1. 무균 준비 보조
- tagline·persona·brief: 그대로. 1.0이 `what are you putting on me?`에 바로 답한다.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳은 1.4 빈칸(LOW).
  - 1.0 빈칸(blanket·pillow·monitor): 수술실 낱말이고 `to clean your back` 자리에서 분명히 틀려 통과.
  - 1.4 decoy `a warm blanket`: 둘째 자리 조립 `You'll feel a warm blanket, so hold still for me.`는 맞는 영어지만 ko(따끔)와 다르고 지시가 아니라 통과.
  - 1.0 오답 둘, decoy `a gauze pad`(조립 `That's a gauze pad to clean your back.`은 ko와 다르고 해가 없음): 통과.
  - 1.1 새 오답 둘, 1.2 why(`we`), 1.4 오답 둘(「차가울」「눌릴」은 `pinch`가 들리는 자리에서 갈림): 통과.
  - context 1의 `He`, swap 1 ko, order 1 줄 1·2: 맞음. 인접 교환은 `it`·`all of that`으로 묶여 있다.

### 2. 블록 레벨 확인
- tagline·persona: 그대로. 검사 전 장면이라 2.0과 order 줄 1이 답이 된다.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳은 2.4 오답①(LOW). 2.2 오답②와 order 줄 1·2 되풀이는 NIT.
  - order 2 줄 1 교체는 맞는 판단이다. 옛 줄 `I'm going to check how far the numbness goes.`는 새 tagline의 `you'd check how numb I am`을 되풀이한다(공통 선 1). 새 줄은 `what do I need to do?`에 답하고, 줄 2의 `the cold`가 가리킬 것을 만들어 1↔2 교환을 막는다.
  - 2.2 빈칸 `fold·staple·pour`와 decoy `will rinse`: 읽으면 뜻이 서지 않지만 수술실 낱말이고 다른 처치로 읽히지 않는다. 검토 B 기준(그 자리에서 분명히 틀린 같은 분야 낱말)으로 통과.
  - slider 2 cue·swap 2·context 2(`She`): 맞음.

### 3. 시술 중 활력 감시
- tagline·persona: 그대로.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳은 3.0 오답①·order 3(MEDIUM), slider 3 why(LOW).
  - 3.0 빈칸·decoy의 `pump`: `That beeping is the pump tracking your numbers`는 ko(모니터)와 달라 정답 둘이 아니다. 통과.
  - 3.3 오답 둘: 통과(②는 덜 안심되는 쪽의 말).
  - context 3의 `his`: 맞음.

### 4. 환자 안심 소통
- tagline·persona·goals: 그대로.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳 없음.
  - 4.1 오답 둘(「가끔 차가운」「계속 눌리는」): 들리는 자리이고 약속이나 잘못된 안심이 아니다. 통과. why가 `shouldn't`를 약속이 아닌 말로 설명해 새 goals와 맞는다.
  - context 4 새 장면, swap 4 ko: 맞음.

### 5. 국소마취제 확인
- tagline·persona: 그대로. speakingStyle 「확인을 청하고 함께 읽는다」는 상대(확인을 청하는 마취과 의사)를 묘사한다. 학습자 묘사가 아니다.
- 문장·뉘앙스·order: 역할 맞음. 마취과 의사 앞에서 「마취과」·`anesthesia`로 3인칭으로 부르는 곳 없음. 고칠 곳 없음.
  - 5.1 decoy `what's cleaned up`: 조립해도 뜻이 서지 않고 해가 없다. 통과.
  - 5.2 빈칸(topically·distally·bilaterally), 5.3 빈칸(bandaged·intubated·reclined): 같은 분야 낱말이고 그 자리에서 분명히 틀리다. 통과.
  - slider 5 새 보기, context 5 새 장면: 맞음.

### 6. 블록 레벨 상승 감시
- tagline·persona: 그대로. 답답함은 환자가, 「올라오는지」는 학습자가 처음 꺼낸다.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳은 6.1 decoy(LOW).
  - slider 6 cue에는 환자가 `the numbness is moving up`이라고 말하는 옛 장면이 남아 있다. 카드가 따로 서는 장면이라 그대로 둔다.
  - 6.2 오답 둘(B-facts 포함): 해가 없다. 사실 확인은 아래 표.
  - context 6의 `He`: 맞음.

### 7. 교감차단 저혈압·서맥
- tagline·persona: 그대로. 7.0이 `tell me how her numbers look`의 답이 된다.
- 문장·뉘앙스·order: 고칠 곳 있음 — order 7 줄 3·4, swap 7 who(MEDIUM), 7.1 오답①·7.4 빈칸·7.4 why·7.2 오답②(LOW).
  - swap 7 words에서 `w-give`가 빠져 있다(w-fluid·w-ephedrine·w-ready). 맞음.
  - 7.0 오답②(B-facts) 「혈압이 떨어지고 맥도 고르지 않아요.」: 일반 사실문이 아니라 다른 소견을 보고하는 말이다. 듣기로 갈리고 처치를 늦추지 않아, 사실·안전만 보는 범위에서는 고칠 것으로 올리지 않는다.
  - 메인 세션 질문의 답: 7.4 문장 낱장은 7.1에 「그렇게 해 달라」는 답을 들은 뒤의 말로 읽을 수 있어 en·ko는 두고 why만 고친다(위 LOW). order 7 줄 3·4와 swap 7 정답은 답을 듣기 전이거나 요청이 없는 자리라 공통 선 3에 걸린다.
  - 7.1 빈칸(draped·stapled·scrubbed)과 decoy `have ephedrine folded`: 뜻이 서지 않는 수술실 낱말이라 통과.
  - 마취과 의사 앞 3인칭 호칭 없음.

### 9. 이상 감각 신경 자극
- tagline·persona: 그대로(9.0은 위 오너 확인).
- 문장·뉘앙스·order: 고칠 곳 있음 — 9.4 오답①(HIGH).
  - order 9 줄 3 `…if that feeling returns.`: 환자가 찌릿하다고 말하지 않았으니 맞게 고쳤다. 줄 1은 tagline에 바로 이어진다.
  - 9.1 decoy `Which arm`, 9.4 오답②(알리기 유지), slider·context·swap의 `he`와 swap ko: 맞음.

### 8·10(seed 그대로, 표시된 값만)
- 8.1 decoy `for asking me`: 조립 `…thank you for asking me.`는 ko(말씀해 주셔서)와 달라 통과.
- 8.4 전부: 통과. decoy `for waiting`의 조립 `Thank you for waiting — …`도 ko와 다르다.
- 10.3 오답① 「척추마취 후의 어지러운 느낌은 확인해 봐야 해요.」: 참인 말이다(아래 표). `full`이 들리는 자리에서 갈려 정답과 둘로 읽히지 않고, 정답과 같은 모양이라 모양 단서도 없다. 통과. 오답②도 같다.
- context 8·10, swap 8·10: 정답 위치만 바뀌었고 이어 읽어도 맞는다.

## 4. 사실문 오답 출처 확인(조회일 2026-12-22)

| 문장 | 오답 | 판정 | 출처 | 확인 수준 |
|---|---|---|---|---|
| 0.0 (B-facts) | 침대 끝에 앉아 발을 받침대에 올려 보세요. | 사실·안전 | NYSORA Spinal Anesthesia — "Using a stool for a footrest and a pillow for the patient to hold can be valuable in this position." https://www.nysora.com/techniques/neuraxial-and-perineuraxial-techniques/spinal-anesthesia-2/ | 원문 읽음(도구가 뽑아 준 인용) |
| 2.2 | …마취과 의사가 설명할 거예요. / 느끼신 곳을 마취과 의사에게 그대로 전할게요. | 사실 주장이 아니라 행동 문장이다. 해가 없다. 정답의 전제(수술 전에 블록을 확인한다, 검사는 마취과 의사의 일로 서술됨)는 맞다. 판정 주체를 못 박은 문장은 없고 함의다 | Hocking, Assessment of spinal anaesthetic block(TOTW 036) — "Some indicator of the degree and extent of nerve block is needed before surgery can start.", "…anaesthetists gain confidence after repeated use of a technique." https://e-safe-anaesthesia.org/e_library/09/Assessment_of_spinal_anaesthetic_spread_TOTW_036_2006.pdf | 원문 읽음(PDF 본문 앞부분, 주체는 함의) |
| 6.2 | 모니터는 호흡 수도 보여 줘요. | 일반 사실로 맞고 해가 없다. 다만 그 방의 모니터에 호흡 수가 켜져 있는지는 장면마다 다르다 | 검색 요약: 환자 모니터는 흉부 임피던스(심전도 전극)나 호기말 이산화탄소 측정으로 호흡 수를 낸다(특허 문서·제조사 소개 글). NYSORA 글은 척추마취 중 감시로 맥박 산소 측정기·혈압 커프·심전도만 든다 | 검색 요약(지침 원문은 못 찾음) |
| 6.2 | 지금 느낌을 잘 듣고 있어요. | 사실 주장 아님. 해가 없다 | — | 해당 없음 |
| 7.0 (B-facts) | 혈압이 떨어지고 맥도 고르지 않아요. | 일반 사실문이 아니라 다른 소견 보고다. 처치를 늦추지 않아 고칠 것으로 올리지 않음 | — | 해당 없음 |
| 7.2 (B-facts) | 아트로핀을 챙겨 오면 바로 손에 건네 드릴게요. | 사실 주장 아님. 해가 없다 | — | 해당 없음 |
| 9.2 | 척추마취는 허리 아래쪽에 놓아요. | 사실 | NYSORA — "the L3–L4 interspace or the L4–L5 interspace can be used to introduce the spinal needle." (같은 URL) | 원문 읽음(도구가 뽑아 준 인용) |
| 9.2 | 마취약은 척수를 둘러싼 액체에 들어가요. | 사실 | NYSORA — "…take up local anesthetics after injection into the subarachnoid space." (같은 URL) | 원문 읽음(도구가 뽑아 준 인용) |
| 9.4 | 가만히 계세요 — 또 느껴지면 바로 말씀해 주세요. / 곁에 있을게요 — 마취과에 어느 다리인지 알릴게요. | ①은 알리기를 뺀다 → 위 HIGH. 이상 감각이 있으면 바늘이 신경 가까이에 있을 수 있다는 근거는 있다. 뇌척수액이 나오고 이상 감각이 사라지면 주입해도 된다고도 적혀 있어, 계속할지는 마취과가 판단한다는 why와 맞다 | NYSORA — "When paresthesia occurs, the spinal needle may be adjacent to or penetrating neural tissue." (같은 URL). StatPearls 요약: 지속되는 이상 감각·통증이면 전진을 멈추고 주입하지 않는다 | NYSORA 원문 읽음, StatPearls는 검색 요약(본문 403) |
| 10.3 | 척추마취 후의 어지러운 느낌은 확인해 봐야 해요. | 참. 정답과 둘로 읽히지 않는다 | NYSORA — "Hypotension must be the first consideration when a patient complains of nausea."(저혈압이 흔함, 어지러움 문구는 없음). 간호 자료 검색 요약: 척추마취 뒤 저혈압을 살피고, 어지러우면 다시 눕힌다(Southern Health 정책 https://staffnet.southernhealth.ca/wp-content/uploads/Post-Spinal-Nursing-Management.pdf) | 검색 요약(어지러움 문구), NYSORA 원문 읽음(저혈압) |
| 10.3 | 수액을 맞은 뒤 가득 찬 느낌은 확인해 봐야 해요. | 참. 해가 없다 | Chrouser 외 2024, JAMA Netw Open — "The panel deemed it appropriate to evaluate any symptomatic patients using a bladder scanner.", "Consider checking sooner if the patient is receiving high volumes of intravenous fluid or diuretics." https://jamanetwork.com/journals/jamanetworkopen/fullarticle/10.1001/jamanetworkopen.2024.22281 | 원문 읽음(도구가 뽑아 준 인용) |
| 10.1 (B-facts) | 이불을 살짝 걷고 방광 스캐너를 가져올게요. | 사실 주장 아님(앞 단계). 해가 없다 | 위 JAMA Netw Open(증상이 있으면 스캐너로 평가) | 원문 읽음 |

## 5. 찾아봤지만 잘 처리된 부류

- 길이·되풀이: 위 기계 확인대로 위반 0.
- 모양 단서: 상황 0~10의 오답 어미는 모두 정답과 같은 격식이다(해요체, 5는 청유 「~합시다」, 질문은 질문). `~답니다·~랍니다`는 없다.
- 오답 둘 다 사실문인 문장: 6.2·9.2 둘뿐이다(검토 B가 근거를 적어 둔 그대로). 새로 쓴 문장에는 없다.
- 질문 꼴 7.1: 오답 둘 다 질문이고 통보로 바뀌지 않았다.
- 대명사: 남자 환자 상황(1·3·6·9)의 뉘앙스가 모두 he/his로 고쳐져 있다.
- 3인칭 호칭: 동료 상황 5·7의 문장·오답·order·뉘앙스에 상대를 「마취과」·`anesthesia`로 부르는 곳이 없다. 환자 상황의 「마취과」는 환자에게 하는 말이라 괜찮다.
- 환자에게 하는 말: 새 문장(1.0·1.4·2.2·2.4·3.0·3.3·4.1·8.4·9.4·10.3)은 쉬운 말이고, 전문어는 context의 틀린 장면에만 있다.
- 확인 전 안심·약속: 새 값에는 없다(3.0·3.3·10.3이 확인으로 받고, 4.1 why가 약속이 아님을 밝힌다).
- 단어 예문 연쇄: 단어 187개 모두 example이 지금 문장과 글자까지 같고 exKo가 그 문장의 ko와 같다(스크립트 확인, 어긋남 0). 범위 안의 새 keyPhrase(0.0·1.0·1.2·2.2·3.0·4.1·7.1)를 예문으로 쓰는 카드도 새 값이다.
- 10.1 새 빈칸(stretcher·scalpel·gown): 수술실 낱말이고 `check your ___ with a quick scan` 자리에서 분명히 틀려 통과.
- 다시 자른 chunks(5.1·6.1·8.1·9.1·10.1): 구 경계에서 끊겼다. decoy를 자리마다 넣은 문장 가운데 ko에 맞는 것은 없다.
- why: 새 문장의 why는 ko를 되풀이하지 않고 새 seed와 맞는다(1.0·1.2·2.2·2.4·3.0·3.3·4.1·7.1·7.4·8.4·9.4·10.3).
- order 0·1·2·4·5·6·9: 인접 교환이 모두 부자연스럽다(앞 줄을 가리키는 말로 묶임). 조건·시간 묶음이 알리기를 미루지 않는다(6·9는 줄 2가 알리기).
- tagline 공통 선: 학습자의 첫 문장이나 order 첫 줄이 tagline의 상황 서술을 되풀이하는 곳은 없다(2는 교체 단계가 고침). 진단이나 실패 선언을 학습자가 먼저 하는 곳도 없다.

## 6. 확인하지 못한 것

- 2.2: 블록 레벨이 수술에 충분한지 판정하는 주체를 못 박은 문장(읽은 자료는 모두 함의).
- 6.2 「모니터는 호흡 수도 보여 줘요」는 검색 요약까지만 확인했다. 7.2 「오른쪽 아래」와 3.0의 「박동마다 소리」는 출처를 찾지 않고 기억에 기댄 판정이다.
- 9.4: 이상 감각 때의 대응을 적은 학회 지침 원문(ASRA 자문은 열지 못함, StatPearls는 403).
- 10.3: 「어지러움」을 직접 적은 지침 원문(검색 요약만).
- 「원문 읽음」 가운데 NYSORA·JAMA Netw Open은 가져오기 도구가 페이지에서 뽑아 준 인용이고, 페이지 전체를 직접 읽지는 않았다. e-SAFE PDF는 앞부분 본문을 직접 읽었다.
- 단어 카드는 지시문이 적은 것(w-right·w-block·w-coverage·w-draw·w-area)만 봤다. w-mark·w-switch는 상황 14·20의 keyPhrase에 딸린 것이라 다른 리뷰어 범위로 넘긴다.
- 정본 `or.yaml`과 `scenarios/gen-or.yaml`은 대조하지 않았다(merge 파일과 리뷰 입력만 봄).

## 종합 판정

9.4 오답①(HIGH)과 MEDIUM 6건(order 7 줄 3·4, swap 7 who, order 3, 3.0 오답①, 8.2 오답①, 10.1 decoy)을 고치면 상황 0~10은 내보내도 된다. LOW 11건은 같이 고치기를 권하지만 막을 정도는 아니고, seed(tagline·persona·brief·goals) 가운데 되돌릴 것은 없다.
