# 묶음 11 재확인(Opus) — 메인 값·그대로 둔 값

- 대상: `or/or-latex-allergy.yaml`, `or/or-surgical-fire.yaml`(반영 뒤, cda38fab), `or/seed-*-r2.yaml`, 반영 스크립트 `_fable_or-*.py` docstring
- 기준: `lesson_author_brief.md` v46 절, `pipeline/TASK.md` B 절·실패 목록, `BRIEF.md`, DECISIONS 2026-12-03·12-04
- 파일은 읽기만 했고 이 파일만 썼다. 커밋하지 않았다.
- 검사 도구: `verify_lesson_content.length_tell`(V20)·`_ko_stems`(W19)·`check_theme_repetition`(W18~W21)을 직접 불렀다. 제안 값은 deepcopy에 넣고 주제 전체로 다시 셌다.

## 0. 기계 점검(먼저 돌린 것)

- `verify_one_theme.py or` 두 파일: 둘 다 `==> 통과`(V20 전 문장 위반 0 포함). `check_theme_repetition`: W18~W21 0건. 오답 전용 어간 5회 초과 0건(latex 상한 닿은 어간 9개: 적어·전에·물품·입구·표시·위쪽·정리·시간·수술 / fire 9개: 화재·레이·위험·있습·산소·전에·연기·기록·환자).
- 아래 제안 값을 모두 scratchpad 사본에 넣고 다시 돌려도 두 파일 `==> 통과`, W18~W21 0건, 어간 상한 초과 0건이다(어간 변화: latex 투여 0→1·수액 2→1, fire 7.3 제안 넣으면 아래 12번에 적음).
- why 안의 영어 조각이 en에 없는 곳을 스크립트로 뽑았다. 반영 때문에 새로 생긴 것은 latex 10.5 하나다(아래 「목록 밖」).

## or-latex-allergy

### 1. order 14 줄 4 `Even if you don't, I'm watching her pressure and skin closely too.` — 통과

- 인접 교환 셋 모두 막힌다.
  - 1↔2: 줄 2의 `those early signs`가 줄 1을 받는다.
  - 2↔3: 줄 3의 `including that drop`이 줄 2를 받는다.
  - 3↔4: 1·2·4·3으로 읽으면 `Even if you don't`가 받을 `you + 동사`가 줄 2(`could be`, 주어 drop)에 없다. 두 줄 위 명령문 `Watch for`를 받아 「안 지켜보더라도 나도 지켜본다」로 읽으면 `too`(너도 보고 있다는 전제)와 부딪혀 말이 안 된다.
- 메인이 리뷰어 값 `Until you do`를 버린 이유(「알려 주면/보이면 지켜보기를 멈춘다」로 읽힘)는 타당하다.
- [NIT] 생략 `don't`가 `tell me`를 받아 「말 안 해도 나도 본다」(보고를 느슨하게 함)로 읽힐 여지가 조금 있다. `If you see … / Even if you don't`의 조건절 짝이 강해 「안 보이더라도」가 먼저 읽히고, why·줄 ko도 그렇게 적었다. `Even if you see none, …`처럼 풀어 쓰면 1·2·4·3이 다시 자연스러워져(줄 1·2의 징후를 받음) 3↔4가 열리므로 지금 값이 낫다. 고치지 않는다.

### 2. 15.4 오답① 「혈압이 계속 급격히 떨어져요 — 수액을 더 가져올까요?」 — 고칠 것: [MEDIUM]

- 메인 값의 문제:
  - 새 tagline이 `open the fluids wide`를 지시했고 같은 상황 15.1·15.5 정답이 수액이다. 혈압이 계속 떨어질 때 「수액을 더 가져올까요?」는 장면에서 맞는 말이다. TASK B 「같은 상황 다른 문장의 정답(참인 다른 처치)을 오답으로 쓰면 정답 둘」에 걸린다.
  - 브리프 「바꾸면 안 되는 것: 약 이름」, 25주제 검토 「처치·약을 다른 것으로 바꾸지 않습니다」, BRIEF latex 「에피네프린 준비를 … 바꾸는 오답」에도 걸린다(에피네프린 → 수액).
- 리뷰어 값 「에피네프린을 더 뽑아 둘까요?」를 버린 메인 판단은 타당하다. 이 상황에서 tagline `get me epinephrine`에 학습자가 15.0 `Epinephrine is drawn up and ready.`로 답한다. 장면 안에서 get ≈ draw up이라 정답 둘이다.
- 제안: ① 「혈압이 계속 급격히 떨어져요 — 에피네프린을 더 투여하셨어요?」
  - 2026-12-02 허용 꼴 ①(묻는 항목 「에피네프린 더」는 그대로, 묻는 길만 바꿈)이다. `should I get`에서 들리고(가져오겠다는 제안 ↔ 투여했는지 물음), 질문 꼴이라 정답 모양을 지킨다. 투여 결정은 상대에게 남고 약·용량·시점을 바꾸지 않는다.
  - V20: 27자(정답 26자), ②가 25자로 정답 이하. W19: 새 어간 `투여` 0→1, `수액` 2→1.
- 남는 약점(제안 값도 규칙에서 깨끗하지 않다):
  - 「더 투여하셨어요?」는 학습자의 에피네프린 준비 제안을 투여 여부를 묻는 질문으로 바꾼다. 위에서 메인 값에 댄 BRIEF latex 줄 「에피네프린 준비를 늦추거나 확인·기록으로 바꾸는 오답」의 「확인으로 바꾸는」 쪽에 닿는다.
  - 약·용량·시점은 그대로이고 결정도 상대에게 남아 해는 없다고 보지만, 규칙에서 자유로운 값이 아니라 찾은 것 가운데 덜 나쁜 값이다. 메인이 받을지 정한다.
  - 이 문장의 안전한 같은 모양 오답은 이것 말고 찾기 어렵다. 다른 후보는 모두 걸렸다.
  - 「가져올게요」: 어미만 다름(실패 5).
  - 「가져오라고 할까요」: 사람을 바꿈(실패 2).
  - 「용량·시점을 물음」: 약·용량·시점을 바꿈(금지).
  - 「도움을 더 불러올까요」: 15.1 정답 행동이라 정답 둘.
  - 「주사기를 더 가져올까요」: 에피네프린 준비를 다른 물건 준비로 바꿈.

### 3. 18.5 빈칸 `his` → `its` — 통과(정답 하나는 해결), [LOW] 선택 제안

- `her ← its/my/your`에서 장면에 맞는 것은 `her`뿐이다. ko 「환자 혈압」에 성별이 없어 `his`도 맞던 문제는 풀렸다.
- 약점: `its`는 사람에게 쓰지 않는 말이고, `my`·`your`도 읽자마자 걸러진다(실패 6의 「관사·수 일치로 걸러지는」 쪽에 가깝다). 대명사는 이 문장이 가르치는 말도 아니다.
- 선택 제안: 빈칸을 `blood`(words의 w-blood)로 옮긴다. options `airway`·`blood`·`venous`·`pulse`(정답 칸 둘째 그대로).
  - `cycle`은 NIBP 커프를 다시 재는 말이라 airway·venous·pulse pressure와 어울리지 않는다. 같은 분야(압력)의 틀린 말이고, 넣어 읽어도 위험한 지시가 되지 않는다(기억에 기댄 판정).
  - W18: 셋 다 주제에서 1회.

### 4. 20.5 빈칸 `him`·`them` → `you`·`us` — 고칠 것: [LOW]

- `you`(상대 마취과 의사)와 `us`는 장면에서 틀려 받은 값으로는 통과다.
- 남은 `it`이 문제다. 빈칸 카드 머리의 문장 ko 「이 케이스가 끝날 때까지 계속 지켜볼게요」에 목적어가 없다. `I'll watch it for the rest of this case.`는 「그것(반응·혈압)을 지켜보겠다」로 그대로 읽힌다. tagline `She's stable again — what do we change for the rest of this case?` 뒤라서 더 그렇다. BRIEF 「ko 없이도 정답이 하나」에 걸리고, ko로도 갈리지 않는다.
- 대명사 자리에서는 고칠 수 없다. 남는 후보는 me·you·us인데 `me`는 재귀형이 필요해 문법으로 걸러진다.
- 제안: 빈칸을 `rest`(words의 w-rest)로 옮긴다. options `start`·`rest`·`prep`·`setup`(정답 칸 둘째 그대로).
  - 모두 케이스 단계를 가리키는 같은 분야의 말이다. 반응 뒤 케이스 중반이라 시작·준비·셋업은 이미 지나 틀린다. 넣어 읽어도 위험하지 않다.
  - W18: 셋 다 1회.

### 5. 19.4 빈칸 `Appendicitis`·`Hernia` → `Pneumothorax`·`Atelectasis` — 통과

- `___ from the latex`에 넣으면 기흉·무기폐는 라텍스로 생기지 않아 틀린다(의학 상식, 기억에 기댄 판정).
- 장면(`can barely ventilate`)에서 환기 곤란의 감별 대상으로 실제 떠오르는 같은 분야의 말이라 좋은 오답이다. `from the latex`가 있어 정답이 되지 않는다.
- 리뷰어 후보 `Laryngospasm`은 아나필락시스의 상기도 증상과 겹쳐 정답 둘 위험이 있었는데, 메인이 피했다.
- W18: pneumonia 2·pneumothorax 1·atelectasis 1.

### 6. order 15 네 줄(리뷰어 값) — 통과, [NIT] 하나

- 인접 교환은 셋 다 막힌다.
  - 1↔2: `With that ready`가 받을 말이 없다.
  - 2↔3: 도움을 부르기 전에 `While help comes`가 온다.
  - 3↔4: `Once it's all off`의 it이 받을 라텍스가 없다.
- 새 tagline `…get me epinephrine and open the fluids wide!`에 줄 1이 바로 답한다.
- icon(pill·siren·run·monitor)은 15.0·15.1·15.2와 같고 V19를 통과했다.
- 줄 1이 keyPhrase 15.0과 같은 문장인 것은 문제가 아니다.
  - 브리프: 「줄은 그 상황 문장을 줄인 것이어도, 새 문장이어도 됩니다」.
  - 같은 파일 전례: order 14 줄 1 = 14.0, surgical-fire order 16 줄 1 = 16.0, order 19 줄 4 = 19.0.
  - order 카드는 줄 ko를 그리지 않아 같은 문장이 두 번 보이는 화면 문제도 없다.
- [NIT] 줄 ko의 시제가 en과 어긋난다. 줄 2 en `I'm opening … and calling`인데 ko는 「…열고 도움을 부를게요」이고, 줄 3 en `I'm removing`인데 ko는 「…제거할게요」다. 15.1·15.2 ko처럼 「…도움을 부르고 있어요」「…전부 제거하고 있어요」로 맞추면 된다. 화면에는 나오지 않는다.

### 7. 그대로 둔 값의 이유

- **18.4를 18.1과 같은 보고로 두고 오답①만 가른 것 — 통과.**
  - 이 주제는 keyPhrase를 비KP가 바꿔 말하는 짝이 18.1/18.4 말고도 18.2/18.5, 15.1/15.5에 있다. 18.4만 바꾸면 오히려 짝 구조가 깨진다.
  - 새 오답① 「…방금 새 백으로 바꿨어요」는 `is running wide open`에서 들리고 해가 없다. 24자(정답 23자)이고 ②가 20자로 정답 이하다.
  - 오너 확인으로 넘긴 처리도 맞다.
- **8.4 빈칸 `examined ← covered/cleaned/measured` — 고칠 것: [LOW].**
  - 둔 이유 「빈칸 카드 머리에 문장 ko 「진찰할 때」가 보임」은 BRIEF 기준 「blank: ko 없이도 정답이 하나여야」와 정면으로 어긋난다. 8.4는 en이 바뀐 문장(S12)이라 이 기준을 받는다.
  - `when they cleaned you`(병원에서 상처·피부를 닦을 때)는 장갑 접촉이 있는 맞는 말이다. `covered you`도 그럴 수 있다.
  - 제안: options `examined`·`scheduled`·`registered`·`interviewed`(정답 칸 첫째 그대로). 셋 다 진료 과정의 동사지만 장갑이 몸에 닿지 않는 일이라 장면에서 틀린다. 넣어 읽어도 위험하지 않다.
  - W18: scheduled 2(14.4에 1회 있음)·registered 1·interviewed 1. W16: 길이 차이 3자 이내.
- **17.0 decoy `every plastic item` — 고칠 것: [MEDIUM].**
  - 상황 17은 mood `panic`, tagline `She's starting to flush …`인 위기 장면이다. `Remove every plastic item from the field now.`는 문법이 맞는 다른 처치 문장이다. BRIEF 「위기 장면에서 처치를 대신하는 조립이 되어도 안 된다」에 걸린다.
  - 메인은 surgical-fire 18.3 `the supply boxes away`(반대말이 아니라 다른 물건 옮기기)를 같은 기준으로 MEDIUM 받아 고쳤다. 「반대말이 아니다」는 둘 이유가 되지 않는다.
  - 「장소 구로 바꾸면 범위가 좁아진다」는 좁히는 장소만 생각한 것이다. 넓히는 장소 구가 있다.
  - 제안: decoy `from the whole room`(`from the field` 자리, 같은 모양). 조립하면 「방 전체에서 라텍스를 치운다」가 되어 제거 행동이 남고 범위도 좁아지지 않는다. ko 「필드의」와 달라 정답 둘도 아니다. 주제 안 0회, en에 없음.
- **뉘앙스 14 세 장의 청자(마취과 의사) — 통과.** 세 장 모두 who·cue에 청자가 적힌 따로 선 장면이다. 바뀐 상대(신규 순회간호사)를 3인칭으로 부르거나 역할을 거꾸로 말하는 곳이 없다.
- **15.3 빈칸 `anaphylaxis ← pneumonia/appendicitis/hernia` — 고칠 것: [LOW](근거가 리뷰를 일부 잘못 읽음).**
  - 리뷰어는 「15.3·19.4 빈칸 오답 appendicitis·hernia」를 한 항목으로 「장면과 동떨어진 진단명」이라 했다. 19.4만 「문장이 바뀌었으니」 바꾸라고 권한 것이지, 15.3을 통과시킨 것이 아니다.
  - 메인이 19.4를 같은 분야 말로 고쳤으니, 같은 결함(TASK 실패 6)이 15.3에 남는다.
  - 제안: `appendicitis` → `hypothermia`, `hernia` → `pneumothorax`(제자리). 둘 다 수술 중 합병증 분야라 같은 분야이고, 홍조·쌕쌕거림과 맞지 않아 틀린다(기억에 기댄 판정).
  - W18: hypothermia 1·pneumothorax 2(19.4와 합쳐).

### 8. seed r2 persona 16 speakingStyle 「약물부터 의심하며 의견을 묻는다」 — 값은 통과, 근거·절차는 고칠 것: [LOW]

- 값:
  - 이미 오너가 승인한 tagline `…my first guess is one of the drugs.`와 같은 방향이다.
  - 「의견을 묻는다」가 학습자 몫인 라텍스 감별(16.3·16.4·16.0)을 끌어낸다.
  - 옛 값 「감별 과정을 짚어 말한다」는 롤플레이 AI가 「약, 라텍스, 소독제…」를 스스로 늘어놓게 할 수 있어 새 값이 낫다.
  - 남는 위험은 작다. 약을 의심하는 AI가 「새 약은 멈추죠」라고 16.1(K4)을 먼저 말할 수 있지만, tagline이 이미 약을 의심하므로 말투가 위험을 더하지는 않는다.
- 근거 인용이 정확하지 않다.
  - 스크립트 docstring과 r2 주석은 「DECISIONS 2026-12-04 기준(persona 말투가 학습자를 묘사하지 않게)」라고 적었다. 그런데 persona 기준은 2026-12-03 결정의 「persona(sub·personality·mood·speakingStyle)가 **학습자를 묘사하면** 상대에 맞게 바꾼다」이고, 12-04는 tagline 기준(「학습자가 이어서 묻거나 확인할 내용을 상대가 먼저 말하지 않는다」)이다.
  - 옛 값은 학습자를 묘사하지 않는다. 학습자 몫을 먼저 할 수 있는 상대의 말투다. 그래서 이 변경은 12-04 tagline 기준을 speakingStyle로 넓힌 해석이고, 결정 문구에 직접 들어 있지 않다.
- 절차:
  - 오너는 검토 A §9-1 16의 「persona 그대로」를 포함해 「권고대로」 승인했다(`icu-or-rest/or/fix-or-latex-allergy-A.md` 400행).
  - 메인은 같은 리뷰의 오너 확인 항목 가운데 tagline 6은 넘기고 persona 16은 적용했다. 처리가 엇갈린다.
- 제안: 값은 두되 r2 주석의 근거를 「DECISIONS 2026-12-03(persona)·12-04(상대가 학습자 몫을 먼저 말하지 않음)을 speakingStyle로 넓혀 적용」으로 고친다. PR 결과 검토에서 tagline 6과 함께 **오너가 승인한 값을 바꾼 항목**으로 따로 알린다.
- tagline 6을 넘긴 것: 통과.

## or-surgical-fire

### 9. 19.1 decoy `in the hall`을 둔 것 — 고칠 것: [LOW]

- 메인 판단의 절반은 맞다. 리뷰어 값 `and call for lunch`는 위기 장면의 우스개다. TASK 실패 7이고, BRIEF 「decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 않는다」에도 걸려 받지 않은 것이 맞다.
- 그러나 `in the hall`을 둘째 자리에 넣으면 `Pull the alarm in the hall now.`가 된다. 문법이 맞고, 도움 요청이 빠진 지시가 된다. BRIEF가 화재 대응으로 든 넷(알리기·끄기·떼어 내기·도움 요청) 가운데 하나를 비운 조립이다. 「경보가 남는다」는 이유로는 빠진 도움 요청이 메워지지 않는다.
- 제안: decoy `by phone`(셋째 자리 `now`와 같은 부사구 모양).
  - `Pull the alarm and call for help by phone.`: 두 행동이 다 남고 장면 안의 말이며, ko 「지금」과 달라 정답 둘이 아니다.
  - `Pull the alarm by phone now.`: 뜻이 서지 않아 걸러진다.
  - 첫째 자리에는 문법이 맞지 않는다.
  - 주제 안 0회, en에 없음.

### 10. 메인이 쓴 order 줄 ko와 order 6·9 why — order 9만 고칠 것: [LOW], 나머지 통과

- 바뀐 order 7개의 인접 교환 셋을 모두 다시 읽었다. 새로 열린 교환은 없다.
  - order 1: `that number`·`where it ends up`이 앞 줄을 받는다.
  - order 6: 1↔2는 `With that risk`가 막고, 3↔4는 `Once the surgeon knows`가 줄 3을 받아 막는다.
    - 2↔3은 약하게 열려 있다. 1·3·2·4로 읽으면 줄 3 `whatever level you set`이 줄 1의 `with oxygen`을 받아 「정해 주시는 산소 농도」로 읽힌다. 고치기 전 줄 2(`Can we titrate…`)에서도 같았던 상태라 이번 반영이 연 것은 아니다.
    - [LOW·선택] 줄 3을 `I'll tell the surgeon whatever level you titrate to before they start.`(12단어, ko 「낮춰 주신 농도가 얼마든 시작 전에 집도의에게 알릴게요」)로 바꾸면 `titrate to`가 줄 2의 조정을 받아 더 단단히 막힌다.
  - order 7: 1·3·2로 읽으면 줄 2가 줄 3의 이유를 되풀이해 부자연스럽다.
  - order 8: `If it's high`·`Either way`·`hear that`. 2↔3은 `Either way`가 줄 1(`confirm the oxygen level`) 뒤에서 받을 두 갈래가 없어 약하게 막히고, 고치기 전보다 나아졌다.
  - order 9: `With those ready`·`adjusts that`·`is on`.
  - order 16: 3↔4는 「기도가 확보됐다」가 「다시 확보하는 데 무엇이 필요한지」보다 앞서 모순이다.
  - order 20: `any of those`·`Either way`.
- order 1 줄 2·3, order 6 줄 2·4, order 7 줄 3, order 8 줄 3, order 9 줄 3(「마취과에서 맞추는 동안 …」), order 16 줄 3, order 20 줄 3의 ko: en과 맞는다.
  - order 1 줄 3 「그 수치가 확인되면」은 줄 2가 앞으로 확인하겠다는 말이라 「되면」이 맞다.
- order 6 why: 바뀐 줄 2(그 위험 때문에)와 줄 4(집도의가 알고 나면)의 흐름을 바르게 말한다. 「알린 뒤, 알고 나면」이 조금 겹치지만 틀리지 않는다.
- **order 9 줄 2 ko 「그게 준비됐으니 …」와 why 「…그게 준비됐으니 산소를 낮출 수 있는지 묻고」 — [LOW]**
  - 줄 1 `Let's use laser-safe drapes and an appropriate tube.`는 이제 쓰자고 정하는 말이다. tagline도 `what do you need me to bring in?`(아직 안 가져옴)이다. 그래서 `With those ready`는 「준비되면」으로 읽어야 한다. why는 「먼저 정하고」 바로 뒤에 「준비됐으니」라고 해 순서가 튄다.
  - 리뷰어 ko 「그게 준비되면」이 맞았다. 같은 꼴의 latex order 15 줄 2 「그게 준비됐으니」는 줄 1이 `is drawn up and ready`라 맞다. 메인이 두 곳을 같은 말로 맞추다가 생긴 어긋남으로 보인다.
  - 제안:
    - 줄 2 ko 「그게 준비되면 레이저를 쏘기 전에 산소를 낮출 수 있을까요?」
    - why 「레이저 안전 물품을 먼저 정하고, 그게 준비되면 산소를 낮출 수 있는지 묻고, 마취과에서 맞추는 동안 보호 장비를 착용한 뒤, 모두 착용했는지 확인하고 시작해요.」

### 11. 16.4 `Once the tube is out, let's check it for any missing pieces.` — 통과, [NIT] 둘

- chunks `Once / the tube is out / , let's check it / for any missing pieces / .`는 join이 en과 같다(스크립트 assert). 쉼표로 시작하는 조각은 같은 주제 19.0 `, we evacuate`, 20.1 `, stridor`에 전례가 있다.
- `it`이 튜브 하나로 정해져 옛 `once it's out`의 흐림이 풀렸다.
- 빈칸 `pieces ← sponges/labels/needles`: 튜브에서 빠진 것을 찾는 자리라 정답이 하나다.
- 메인 why: 사실이고 ko를 되풀이하지 않는다. 「불이 꺼진 뒤에는 튜브를 살펴 조각이 남았는지 확인」은 검토 A §0 F3(ASA, 원문 확인)과 맞다. 이 판정은 기억이 아니라 F3 원문 표기에 기댔다.
- [NIT] ko 「튜브를 빼면 …」은 주어가 없어 「제가/우리가 빼면」으로도 읽힌다. 같은 상황 16.1은 같은 상대에게 「빼시면」이다. 튜브 제거는 마취과 몫이라는 K 변경의 취지와 맞추려면 「튜브를 빼시면 떨어져 나간 조각이 없는지 같이 확인해요.」가 낫다. 24자이고 오답 20·21자로 V20 통과, 어간 변화 없음, 이 문장을 예문으로 쓰는 단어 없음.
- [NIT] decoy `for the label`(옛 값 그대로)을 넷째 자리에 넣으면 `…let's check it for the label.`이 된다. 조각 확인을 라벨 확인으로 바꾼 문장이다. 옛 chunks에도 같은 자리가 있어 이번에 생긴 결함은 아니다. 리뷰 2 NIT 24의 label 되풀이와 함께 OR 일괄 decoy 정비로 넘겨도 된다.

### 12. 그대로 둔 값의 이유

- **7.3 `I'll check under the patient's back for any pooling.` 역할 — 고칠 것: [LOW](둔 이유가 성립하지 않음).**
  - docstring의 이유 「스크럽이 눈으로 보는 것」은 「환자 등 아래」에는 맞지 않는다. 등 아래는 환자를 들거나 손을 넣지 않으면 보이지 않는다.
  - 멸균 가운·장갑 상태의 스크럽은 비멸균인 환자 아래에 손대지 않는다(멸균 기법 기본, 기억에 기댄 판정).
  - 같은 상황의 slider 7(「스크럽 → 순회간호사: … 닦아 달라고 부탁한다」)과 swap 7은 바른 역할을 가르쳐 7.3과 어긋난다.
  - 해는 없어 LOW다. en을 바꾸면 v46 필드를 다시 써야 한다는 비용 판단은 수긍한다. 다만 둔다면 이유를 「역할이 조금 어긋나지만 해가 없고, 같은 상황 slider·swap이 바른 역할을 가르침」으로 고쳐 적는다.
  - 고친다면(scratchpad 사본에서 V16 변경 항목을 넣고 `verify_one_theme` 통과, W18~W21 0건, 어간 상한 초과 0건):
    - en `Can you check under the patient's back for any pooling?`
    - chunks `Can you / check / under the patient's back / for any pooling / ?`(join 확인)
    - ko 「환자 등 아래 고인 곳이 없는지 확인해 주실래요?」
    - tag 「점검 부탁」, icon·words·goal·blank(`back ← head/knee/arm`)·decoy는 그대로
    - distractorsKo
      - ① 「환자 등 아래 고인 곳을 바로 닦아 주실래요?」: `check`에서 들리는 바로 뒤 단계이고, 비위기 장면이라 해가 없다. 리뷰 1이 짚은 「~할 X를 챙기」 꼴 하나가 줄어든다.
      - ② 「환자 등 아래 고인 곳은 눈에 잘 안 띄어요.」(그대로)
      - V20: 정답 20자, 오답 18·17자.
      - 어간: 닦을 2→1, 챙길 1→0, 수건 2→1, 바로 1→2, 닦아 1→2.
    - why 「Can you check ...?로 멸균 가운을 입은 스크럽이 손댈 수 없는 환자 등 아래를 순회간호사에게 부탁해요. under the patient's back처럼 눈에 안 띄는 곳을 짚어 고인 곳을 놓치지 않게 해요.」
    - changes: sentence(상황 7, index 3) fields en·ko·chunks. 이 문장을 예문으로 쓰는 단어는 없다.
- **3.3·order 3 줄 3 `I set it down` — 통과.**
  - 스크럽은 소작기를 건네받고 내려놓는 사람이기도 해서 「내가 내려놓을 때마다 홀스터에 넣겠다」는 역할에 맞는다.
  - 집도의 tagline에 집도의의 행동을 짚지 않고 자기 습관으로 모범을 보이는 체면 살리기로 읽힌다(order why 「내가 지키겠다고 약속하고」와 맞음).
  - 「저부터」는 화면에 나오지 않는 줄 ko에만 있다. en만으로도 같은 뜻이라 문제없다.
- **16.2 오답① 「기도를 다시 확보하는 데 누가 필요하세요?」 — 통과.** `What`에서 들리고 뜻이 분명히 다르며 해가 없다. 묻는 길만 바꾼 값은 정답과 겹친다는 리뷰어 판단과 같다.

### 13. seed r2 tagline 19 `It's getting bigger — what do we do?!` — 통과

- order 19 줄 1 `Everyone, this is spreading past the field!`로 이어진다. 상대(스크럽)의 「커지고 있어요」를 학습자가 「수술 부위를 넘었다」는 판단으로 올려 팀 전체에 알리는 흐름이다. 학습자의 판단을 상대가 먼저 말하지 않는다(DECISIONS 2026-12-04).
- 19.0 `If we can't control it, we evacuate the patient.`은 「어떻게 해요?!」에 대한 직접 답이다. `it`도 tagline의 `It`(불)을 그대로 받는다.
- 19.3 `This is spreading past the field — do we evacuate the room or can we knock it down?`의 앞 절은 이제 새 정보가 된다. 불 가까이 있는 스크럽에게 진압 가능 여부를 묻는 것도 자연스럽다.
- persona mood `panic`, speakingStyle 「다급하게 묻는다」와 맞는다. tagline이 불을 이름으로 부르지 않지만 제목 「화재 확산 대피 판단」이 시나리오 프롬프트에 함께 들어간다. tagline 20 `Okay, it's out — …`과 같은 꼴이라 문제없다.
- 절차: 근거로 든 DECISIONS 2026-12-03 「tagline이 학습자 대사와 겹치면 seed를 고친다」는 결정 문구에 직접 있다. 8번 persona 16(문구를 넓혀 적용)보다는 근거가 단단하다.
  - 그러나 같은 결정의 마지막 줄은 「고칠 범위는 오너가 … 정한다」이다. 리뷰 2도 이 값을 「seed라 오너 확인」으로 올렸다. 오너가 승인한 tagline(`It's spreading past the field — …`)을 다시 바꾼 것이기도 하다.
  - DECISIONS 2026-12-04에서도 Fable의 tagline 값(0·4)은 오너 승인을 거쳐 들어갔다.
  - 그래서 persona 16과 함께 r2 두 줄 모두 **오너가 승인한 값을 바꾼 항목**으로 PR 결과 검토에서 알린다. 값 자체는 통과다.

## 목록 밖 — 반영 때문에 새로 생긴 결함

- **[LOW] latex 10.5 why가 옛 en을 인용한다.**
  - en을 `so I'll add the dose`로 바꿨는데 why는 그대로 「…so I'll add it으로 그래서 쓰겠다고 이어요」다. 반영 스크립트의 마지막 assert(`'add it to the bag' not in raw`)가 이 문자열을 잡지 못했다.
  - 제안 why: 「This vial is latex-free를 먼저 말해 근거를 밝히고, so I'll add the dose로 그래서 약을 수액백에 넣겠다고 이어요. 라텍스 프리가 확인된 약병만 수액백에 넣어요.」
  - 두 파일 why의 영어 조각을 en과 대조한 결과, 이번 반영으로 어긋난 곳은 이것 하나다(5.5·6.4·9.5·2.1은 원래부터 있던 풀어 쓴 인용).
- **[NIT] surgical-fire 16.3·19.4 decoy가 둘 다 `until`이다.** 둘 다 `I'll call for help while you …` 틀의 `while` 자리다. W18 상한(3) 안이고 조립해도 해가 없다(「…할 때까지만 부른다」). 다만 같은 틀에 같은 decoy가 두 번 나와 낱말로 걸러질 수 있다. 다른 접속사(`before`·`after`)는 상대 처치를 기다리게 하는 조립이 되어 쓰면 안 된다. 바꾼다면 일괄 정비 때 접속사가 아닌 다른 자리에서 찾는다.
- 위에 적지 않은 반영 값(latex 16.2 decoy·18.3 빈칸·19.5 오답·order 19 why, fire 7.4 decoy·order 11·18.3 decoy·빈칸·15.0 빈칸 등)은 읽은 범위에서 새 결함을 찾지 못했다. 전수 재판정은 하지 않았다.

## 사실 판정의 근거

- 원문 확인 표기에 기댄 것: 11번(F3, `fix-or-surgical-fire-A.md` §0).
- 기억에 기댄 것: 3번(cycle은 NIBP), 5번(라텍스로 기흉·무기폐가 생기지 않음), 7번 15.3(저체온·기흉은 홍조·쌕쌕거림과 맞지 않음), 12번 7.3(멸균 상태의 스크럽은 환자 아래에 손대지 않음), 12번 3.3(스크럽이 소작기를 건네받고 내려놓기도 함).
- 언어 판단(원문 대조 대상 아님): 2번 get ≈ draw up은 같은 상황의 tagline과 15.0의 짝으로 판단했다.
- 작업 중 `git status`에 보인 수정 파일 셋(`09-lesson-four-steps.md`, `icu-or-rest/README.md`, `_fable_or-surgical-fire.py`)은 메인 세션이 같은 때에 고친 것이고 이 재확인과 관계없다. `_fable_or-surgical-fire.py`는 docstring 한 줄(decoy 16곳 → 15곳)만 바뀌어 판정에 영향이 없다.

## 종합 판정

메인 값과 둔 값 가운데 고칠 것은 MEDIUM 2건(15.4 오답① 수액 = 같은 상황의 참인 처치·약 바꾸기, 17.0 decoy = 위기 장면의 다른 처치 조립)과 LOW 8건(20.5 빈칸 `it`, 8.4 빈칸 근거, 15.3 빈칸, persona 16 근거·절차, 19.1 decoy, order 9 ko·why, 7.3 둔 이유, 목록 밖 10.5 why)이다. 고치면 내보낼 수 있다. order 14 줄 4, 19.4·18.5 빈칸, order 15, tagline 19 값은 통과다. 다만 seed r2 두 줄(persona 16·tagline 19)은 오너가 승인한 값을 바꾼 것이라 PR 결과 검토에서 오너에게 알린다.

## 2차 확인 — latex 15.4 오답①(2026-12-04, 같은 재확인자)

메인 세션이 위 2번 제안(「…에피네프린을 더 투여하셨어요?」)을 받지 않고 넣은 값을 같은 재확인자에게 다시 물었다. 이 절은 재확인자의 답을 메인 세션이 옮겨 적은 것이다(재확인자는 파일을 고치지 않음).

- 넣은 값: 「에피네프린은 혈관을 좁혀서 떨어진 혈압을 다시 올려 줘요.」(공백 뺀 25자, 정답 26자). 처음 값 「에피네프린은 혈관을 좁혀 혈압을 올려 줘요.」(19자)는 V20에 걸려 늘렸다.
- 받지 않은 이유: 재확인자가 2번에 적은 약점(준비 제안을 확인으로 바꿈)이 남아, TASK B의 「같은 모양 오답을 안전하게 찾지 못하면 장면에 맞는 사실문」을 따랐다.
- 판정: **통과.**
  - en과 뜻이 분명히 다르다. en은 혈압이 계속 떨어진다고 알리고 에피네프린을 더 가져올지 묻는 말이고, 오답①은 약이 어떻게 듣는지 설명하는 말이다.
  - 의학적으로 틀린 말이 아니다. 아나필락시스 저혈압에서 에피네프린은 주로 α1 작용으로 혈관을 좁혀 혈압을 올린다(β1 작용으로 심박출량도 늘림). 원문을 보지 않고 기억으로 판단했다.
  - 행동을 지시하지 않아 처치를 바꾸거나 늦추는 조립이 되지 않는다. BRIEF의 latex 금지 목록에도 걸리지 않는다.
  - 기계 확인: V20 길이 단서 없음(오답 둘 다 25자). 새로 생긴 어간(다시·줘요·좁혀·혈관·올려)은 주제 전체에서 많아야 2회다.
- 받아들인 비용: 오답 둘이 모두 평서문이라 15.4는 정답만 물음표로 끝난다. 이 주제에서 그런 문장은 16.1과 함께 둘이다. TASK B가 안전하게 바꿀 세부가 없는 문장에서 허용하고 그 수를 세라고 한 경우라, 고칠 것이 아니라 결과 검토의 「둘 다 사실문」 문장 수에 넣는다.
