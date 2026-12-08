# or-hypothermia — Fable 독립 리뷰 1 (상황 0~10)

- 대상: `REVIEW-input-or-hypothermia-1.md`(상황 0~10), `B-facts-or-hypothermia.md`의 범위 안 11줄, `merge/or-hypothermia.yaml`(맥락·빈도 계산).
- 기준: `lesson_author_brief.md` v46 절, `pipeline/TASK.md` B 절과 실패 목록, `pipeline/REVIEW.md` v46 보강 검토 1~6·8, `fix-or-hypothermia-A.md` §0 원문 대조.
- 사실 판정: §0(F1~F9)에 있는 것은 그 확인 수준을 따랐다. §0에 없는 판정은 **기억에 기댄 것**이라고 항목에 적었다. 웹 원문은 이번에 새로 열지 않았다.
- 제안 값은 모두 스크립트로 V20(길이)과 W18·W19(되풀이)를 `merge/or-hypothermia.yaml`에 대어 확인했다. 제안한 distractorsKo 7개는 V20 통과, 새 어간은 모두 4회 이하다. 제안한 decoy·빈칸 낱말은 주제 안에서 0~1회다.
- 보지 않은 것: 단어 은행(지시문에 범위 0~10의 단어 항목이 따로 적혀 있지 않다. `w-every`의 `very`·`seven`, `w-ready`의 `heady`는 값만 확인했고 판정하지 않았다). 상황 11~20.

## 고칠 것

### MEDIUM

**[MEDIUM] 5.3 빈칸 보기 `high`** — 넣어 읽으면 「Your temperature reads high, but let's still get you warm.」이 된다. `but … still`의 양보 관계가 `high`와 가장 잘 맞아서(열이 있는데도 데우겠다) 문장 안 논리로는 걸러지지 않고, 고열 환자를 데운다는 틀린 처치를 말이 되는 문장으로 보여 준다. `low`·`cold`는 「낮지만 그래도 데운다」가 되어 양보 관계가 깨지므로 논리로 걸러진다.
- 제안: `high` → `borderline`. 「reads borderline, but let's still…」도 「경계라서 데운다」가 자연스러워 양보가 어긋나므로 `low`와 같은 쪽으로 걸러진다. 혹시 말이 된다고 읽혀도 경계 체온 환자를 데우는 것은 틀린 처치가 아니다. 보기: low · normal · borderline · cold.

**[MEDIUM] 5.3 distractorsKo ① 「재 보니 체온은 조금 낮지만, 그래도 따뜻하게 해 드릴게요.」** — 「낮지만, 그래도 따뜻하게」는 앞뒤가 양보로 이어지지 않는다(낮으면 데우는 것이 당연). 듣지 않고 한국어만 읽어도 걸러진다. 안전은 문제없다(덜 안심되는 쪽).
- 제안: 「재 보니 체온은 정상이지만, 그래도 의사 선생님께 알려 둘게요.」(27자, 정답 25자. 바뀐 자리 `get you warm`이 들린다. 아래 「예방 장면의 옆 일」 기준으로 해가 없다.) ② 「…그래도 다시 한 번 재 볼게요.」는 뜻이 통하고 안전해서 그대로 둔다.

**[MEDIUM] 6.2 distractorsKo ① 「15분마다 체온 차트를 열게요.」** — ko가 「기록할게요」에서 「추이를 볼게요」로 바뀌면서 뜻이 겹쳤다. 15분마다 체온 차트를 여는 것이 곧 추이를 보는 일이라 정답 둘로 읽힌다(옛 ko에서는 「기록」 대 「열기」로 갈렸다).
- 제안: 「15분마다 울리게 알림을 맞출게요.」(16자, 정답 14자. `every fifteen minutes`는 남고 `trend her temperature`가 바뀌어 들린다. 바로 앞 단계라 안전하다.)
- 같은 말이 0.3 ② 「지금 바로 체온 차트를 열게요.」에도 있다(정답 「지금 바로 체온을 확인할게요.」). 차트를 여는 것도 체온을 확인하는 길이라 뜻이 겹친다. 다만 0.3은 지금 값을 재는 말이고 차트는 적힌 값이라 6.2보다 덜 겹쳐 **LOW**로 본다(검토 B를 거친 값). 제안: 「지금 바로 체온 화면을 켤게요.」(12자, 정답 13자).

**[MEDIUM] 뉘앙스 7·0 slider(cue·정답·why)** — 새 tagline 7과 어긋난다.
- tagline은 「곧 세척액이 필요하니 병을 열어 달라」이다. 아직 필드에 병이 없고, 병을 가져와 여는 사람은 학습자(순회간호사)다. cue는 「더 열어 달라」「필드에 먼저 올라간 병」이라는 tagline에 없는 사실을 넣었다.
- 정답 `Are the irrigation bottles warmed already?`는 가온 캐비닛을 만질 수 없는 손 씻은 스크럽테크에게 데웠는지를 묻는다. 데운 병을 가져오는 일은 학습자 몫이고(검토 A §9-1의 4·7 판정), keyPhrase 7.0·7.2도 학습자가 데우고 준비한다고 말한다. why의 「상대가 이미 병을 다루는 중이면」도 tagline과 맞지 않는다.
- 제안(answerAt 0 유지, 약한 것부터, 길이 비슷):
  - cue: `간호사 → 스크럽테크: 스크럽테크가 세척액 병을 열어 달라고 한다. 데운 병으로 가져오겠다고 흐름을 끊지 않게 가볍게 알린다.`
  - scale: `Let me get you warmed bottles first.` / `Hold on, I have to get warmed ones.` / `Nothing gets opened until I say so.`
  - why: `셋 다 데운 병을 쓰겠다는 뜻은 같고 말의 세기만 달라요. 부탁받은 병을 데운 것으로 가져오겠다고 가볍게 알리면 상대의 흐름이 끊기지 않아요. 퉁명스럽게 기다리라고 하거나 내 허락 없이는 못 연다고 하면 협조가 깨져요. 가온 방법은 기관 정책과 제조사 사용 설명을 따라요.`
  - example `Let me get you warmed bottles first.` · exKo `먼저 데운 병으로 가져다드릴게요.`

**[MEDIUM] 10.3 decoy `right now`** — decoy@2 「Let's run the blood through the warmer right now.」는 자연스러운 맞는 문장이고 ko 「혈액도 가온기를 거쳐 보냅시다.」와 「도」 하나만 다르다(사실상 정답 둘). decoy@1 「Let's run the blood right now too.」는 대량 수혈 장면에서 가온기를 뺀 지시가 된다. 검토 B를 거친 값이지만 seed가 바뀐 상황이라 함께 봤다. 같은 꼴(끝의 부사 조각을 다른 부사구로 바꿔도 맞는 문장)이 1.3 `with the warm one`(decoy@1, 「얼른」만 빠짐)과 5.1 `from the cart`(decoy@2, 「곧바로」만 빠짐)에도 있다. 그 둘은 가온·담요가 그대로 남고 어느 자리에 넣어도 처치가 빠지지 않아 **LOW**로 본다(바꾼다면 1.3 `any paperwork`, 5.1 `a warm towel`). 10.3만 MEDIUM인 까닭은 ko와 뜻이 사실상 같고 decoy@1이 가온기를 빼기 때문이다.
- 제안: `Let's run the saline`(첫 조각 자리. 「Let's run the saline through the warmer too.」는 ko의 「혈액」과 어긋나고, 가온기는 그대로 남는다).

**[MEDIUM] 2.4 distractorsKo ① 「수액 온도를 확인하면 주입할게요.」** — 정답 「주입 전에 수액 온도를 확인할게요.」와 같은 행동(확인한 뒤 주입)을 조건절로만 바꿔 말했다(TASK 실패 5번, 정답 둘). 오답에만 남은 「~면」 표지이기도 하다. 검토 B를 거친 값이다.
- 제안: 「수액 온도는 가온기 표시창에 나와요.」(16자, 정답 15자. ②가 같은 행동 모양이라 사실문 하나는 허용된다. 가온기에 온도 표시가 있다는 것은 **기억에 기댄 사실**이다.)

**[MEDIUM] 0.0 distractorsKo ① 「수술마다 심부 체온을 지속적으로 감시합시다.」** — ko에서 「그녀의」를 빼면서 이 오답이 정답 문장 전체에 「수술마다」만 덧붙인 꼴이 됐다. 정답 행동을 그대로 품고 있고(TASK 실패 4번), 덧붙인 자리는 영어에서 들리지 않는다.
- 제안: 「심부 체온 탐침을 먼저 연결합시다.」(15자, 정답 16자. 바로 앞 단계, 표지 없음.)

### LOW

**[LOW] 2.1 decoy `over time`(그대로 둔 값)** — decoy@3 「Cold fluids drop the core temperature over time.」은 참인 문장이다. ko의 「빠르게」와 어긋나므로 정답 둘은 아니다. 다만 `fast`의 반대 쪽으로 경고를 누그러뜨리는 조각이고(빈칸의 `slowly`와 같은 대비), 바로 앞 상황 1.1에도 같은 decoy가 있다(주제 2회, W18 한도 안).
- 바꾼다면: `the room temperature`(「Cold fluids drop the room temperature fast.」 — 같은 자리·같은 모양, 장면에서 틀린 말).

**[LOW] 0.5 decoy `politely`** — 장면과 상관없는 태도 부사이고 5.4·8.2 빈칸에도 나와 낱말만 보고 걸러진다. 넣어서 문장이 되는 자리는 decoy@1 「I'll flag it politely if the trend keeps dropping.」 하나인데, ko의 「팀에」가 빠져 정답 둘은 아니다. 0.5 빈칸(printer·monitor·cart)은 알릴 대상을 사람으로 바꾸지 않으려고 물건을 쓴 것이라 그대로 둔다.
- 제안: `the reading keeps jumping`(마지막 조각 자리. 「I'll flag it to the team if the reading keeps jumping.」은 ko의 「추세가 내려가면」과 어긋나고, 알리는 대상과 행동은 그대로다).

**[LOW] 9.2 빈칸 보기 `loudly`·`quietly`·`hourly`** — `quietly`는 넣어도 문법과 뜻이 통하지만(「Let's pre-warm him quietly, while he's still awake.」) ko 「일찍」과 달라 정답 둘은 아니고 해도 없다. `hourly`는 장면과 어긋나 걸러지고 위험하지 않다(메인 세션의 교체는 맞다). 남는 문제는 `loudly`가 장면과 동떨어진 말이고, `loudly`·`quietly` 묶음이 바로 앞 상황 8.2 빈칸과 같다는 점이다.
- 제안: `loudly` → `twice`(주제에서 1회).

**[LOW] 5.2 distractorsKo ① 「수술 동안 보호자분도 편안하시도록 힘쓸게요.」** — 결과 보장은 아니다(「힘쓸게요」). 다만 「도」가 「환자분과 함께」를 전제해 정답에 덧붙인 말처럼 읽힌다.
- 제안: 「수술 동안 보호자분이 편안하시도록 힘쓸게요.」(20자, 정답 19자).

**[LOW] 5.2 빈칸 보기 `busy`** — confident·quiet·busy 가운데 넣어서 맞는 말은 없다(정답 둘 아님). `busy`는 장면과 동떨어져 읽기만 해도 걸러진다.
- 제안: `busy` → `awake`(「keep you warm and awake during surgery」 — 같은 분야에서 틀린 말).

**[LOW] 9.5 distractorsKo ② 「환자가 도착하기 전에 가온용 이불을 입구 옆에 놓아 둘게요.」** — 가온 준비의 한 예라 정답(가온이 준비됐는지 확인)과 뜻이 약하게 겹친다. 「이불」 어간은 주제에서 이미 5회(한도)다.
- 제안: 「환자가 도착하기 전에 이송 침대 자리를 비워 둘게요.」(22자, 정답 23자).

**[LOW] order 5 줄 3·줄 4** — 줄 3 en은 새 keyPhrase와 맞다. ko 「그걸 덮고, 수술 동안 따뜻하게 해 드리려고 힘쓸게요」는 「덮고」의 주어(환자)와 「힘쓸게요」의 주어(간호사)가 섞인다. 줄 4 `I'll come check on you again soon.`에는 앞 줄을 가리키는 말이 없어 3↔4를 바꿔도 읽힌다.
- 제안: 줄 3 ko 「그걸 덮으신 채로, 수술 동안에도 따뜻하시도록 힘쓸게요」, 줄 4 `Before then, I'll come check on you again.` / 「그 전에 다시 와서 확인할게요」.

**[LOW] 다시 자른 문장의 빈칸 오답이 소리만 닮거나 동떨어짐** — 0.1 `inward`·`forward`(downward와 운만 맞음), 3.1 `hearing`·`speech`(「the patient's hearing loss」). TASK 실패 6번. 검토 B를 거친 값이다.
- 제안: 0.1 `inward`·`forward` → `stable`·`flat`. 3.1 `hearing`·`speech` → `fluid`·`weight`.

**[LOW] 0.2 decoy `the risk`** — decoy@2 「Keeping her normothermic is the risk.」는 ko에 맞지 않아 정답 둘은 아니다. 다만 목표를 위험이라고 뒤집은 틀린 사실문이 된다(반대말 decoy).
- 제안: `the hard part`.

### NIT

- **0.1·0.2·1.2 decoy** — 세 문장 모두 decoy가 같은 문장 빈칸의 오답 낱말로 만든 조각이다(`any weekly trend`·`the risk`·`the previous temperature`). 같은 함정을 두 번 본다. 0.1 `weekly`는 수술 중 장면과 동떨어진다(바꾼다면 `any overall trend`). 1.2 decoy@2 「I'll set it to the previous temperature.」는 ko에 맞지 않고 위험한 지시는 아니다.
- **상황 1 용어** — 1.0 ko·slider exKo는 「강제 온풍식 가온기」, swap 1 why는 「강제공기 가온기」다. 한쪽으로 맞추면 좋다.
- **order 1 줄 1** `…before she loses heat.` — 새 tagline이 이미 「덮이지 않았다」고 하므로 `before she loses more heat`가 더 맞다.
- **tagline 0·8** — 둘 다 「anything you … before we …?」 틀이다. 같은 문장은 아니다.

## 메인 세션이 표시한 값 판정

- 5.3 오답 둘: ① 고칠 것(MEDIUM, 논리로 걸러짐), ② 통과. 빈칸 `high`: 고칠 것(MEDIUM). `low`·`cold`: 통과.
- 9.2 빈칸: `hourly` 통과(걸러지고 안전), `quietly` 정답 둘 아님, `loudly` LOW. 9.2 오답 둘: 통과(같은 모양, 16·18자, 깨어 있는 환자에게 해 없는 옆 일). decoy `Let's chart him`: 통과(decoy@0만 문장이 되고 ko와 다르다).
- 재절단 decoy: 0.1 NIT, 0.2 LOW, 1.2 NIT, 3.1 `the staff's heat loss` 통과(같은 자리·같은 모양, ko의 「환자의」와 어긋남), 5.0 `we start your IV` 통과(decoy@3은 ko 「들어가기 전에」와 어긋나고 해 없음), 10.0 `all the instruments` 통과(장면에서 틀린 말, ko와 어긋남). 2.1 `over time`: 정답 둘 아님, LOW.
- context 1 장면 1 「Let's get the blanket on her now.」: 통과(tagline의 「덮이지 않음」과 맞고 `blanket`이 세 장면에 있다).
- slider 2 cue: 통과(tagline의 「걸 준비」와 맞다). 2.3 ① 「수액 가온기는 수액을 체온 가까이 데워요.」: 사실(F1의 37°C와 맞음), ②가 청유 모양이라 문형만으로 정답이 드러나지 않는다. 통과.
- 4.3 ① 「수술 부위만 표시하면 돼요.」: 통과(tagline의 prepping과 겹치지 않고 해 없음).
- slider 7 cue: 고칠 것(MEDIUM). 7.0 ① 「먼저 세척액을 섞읍시다.」: 통과(뜻이 분명히 다르고 정답 둘 아님. 「예방 장면의 옆 일」 기준으로 해 없음. tagline의 「열어 달라」와도 겹치지 않는다).
- 10.0 빈칸 `spin`: 통과(옛 `hang`은 tagline과 겹쳐 정답 둘이었다. `spin`은 다소 동떨어지지만 해 없음).
- 0.0 오답: ① 고칠 것(MEDIUM), ② 통과. 1.4 오답: 통과(「가온기 호스」로 말만 통일, 뜻·안전 그대로). 1.0 오답: 통과(① 피부 살피기는 참인 앞 단계, ② 사실). 6.2 오답: ① 고칠 것(MEDIUM), ② 통과.
- 3.5 오답: 통과. 「방이 추울수록 수액 백도 더 식어요」는 물리적으로 참이다(**기억·상식 판정**). ①②가 서로 다른 말이고 정답도 사실문이라 모양이 같다. 9.5 오답: ① 통과, ② LOW.
- 2 personality `성실하고 손이 빠름`: 통과(상대를 묘사하고 tagline의 「이미 꽂아 걸 준비」와 맞다).
- 2·7 tagline → 첫 keyPhrase: 2.0 `Let's warm the IV fluids before infusing.`, 7.0 `Let's warm the irrigation fluid first.`가 바로잡는 말로 자연스럽게 이어진다. swap 2·7의 오답(그냥 걸자·보관 상태 그대로)은 계속 오답이다.
- 1 tagline과 1.x·order 1: 이어진다(1.0·1.3이 「무엇을 덮을까」의 답). order 1 줄 1만 NIT.
- 새 tagline 10개: 장면에 없는 새 수치·임상 사실 없음(10의 `I've called for more units`는 swap 10의 「혈액제제 요청은 마취과 결정」과 맞는다). 범위 안에서 같은 문장을 돌려쓴 곳 없음(0·8 틀만 비슷, NIT).

## 사실문 오답(B-facts, 범위 안 11줄)

- 1.3·2.0·4.0·5.0·8.1·8.2·10.3: 해 없는 준비 동작이다. 통과.
- 6.1 「가온 조치마다 쓰는 법이 달라요」, 7.3 「세척액은 보온 캐비닛에서 데워요」(F1), 9.0 「노인 환자는 마취 회복이 더 느려요」, 9.1 「유도 직후 혈압이 떨어져요」: 사실이고 위험한 행동을 권하지 않는다. 9.0·9.1은 **기억에 기댄 판정**이다. 통과.

## 찾아봤지만 잘 처리된 부류

- **오답의 안전 기준(범위 0~10에 똑같이 적용):** 위기가 아닌 예방 장면에서는 정답 처치를 해 없는 옆 일·바로 앞 단계로 바꾼 오답을 허용했다(TASK 「허용되는 틀」). 4.3 ①, 5.3 ②, 7.0 ①, 9.2 ①②가 여기에 든다. 고칠 것으로 올린 오답은 모두 다른 이유다(정답과 뜻이 겹침, 논리로 걸러짐, 정답에 덧붙임).
- chunks만 바뀐 문장: 0.5 빈칸 그대로 맞음. 6.3 decoy `as a team`은 decoy@1에서만 문장이 되고 ko와 다르며, 빈칸 draping·prepping·clipping은 같은 분야의 틀린 말이다. 통과.
- 다시 자른 keyPhrase(범위 안 0.1·0.2·1.2·2.1·3.1·5.0·10.0): chunks가 모두 구 경계에서 끊기고 빈칸 정답이 한 조각 안에 있다. 빈칸은 0.2(risk·problem·cost)·1.2(previous·average·different)·2.1(slowly·rarely·gently)·5.0(weight·height·bracelet)이 같은 품사이고 ko로 갈린다. 0.1·3.1 빈칸만 LOW.
- 5.3 decoy `Your blanket`: decoy@0만 문장 모양이 되고 뜻이 통하지 않는다. 통과.
- 단어 예문 연쇄: `w-comfortable`·`w-during`·`w-surgery`의 example·exKo가 새 5.2와 같고, `w-normal`이 새 5.3과 같다. 옛 5.2·5.3·9.2 en을 쓰는 예문은 남아 있지 않다.
- 「~는지 물어볼게요」로 확인을 남에게 넘기는 오답: 범위 안 0건.

- 안전: 범위 안 오답·빈칸·decoy에서 방향 뒤집기(내려감 ↔ 올라감), 가온 끄기·미루기, 호스 직접 불기는 swap의 오답 설명 밖에는 없다. 5.3 `high`만 예외.
- 환자(5): 쉬운 말이고 `Honey`·결과 보장은 오답으로만 나온다. 5.2 why·tag가 새 en과 맞다. 5.2 오답 ②는 참이고 덜 안심되는 쪽이다.
- 3인칭: 4·7·8·10의 문장과 뉘앙스 보기가 상대를 그 사람 앞에서 3인칭으로 부르지 않는다.
- why: 1.0·5.2·5.3·6.2·9.2의 새 why는 사실이고 ko를 되풀이하지 않는다. 6.2의 「간격은 기관 정책」은 §0 판정과 맞다.
- slider 3(새 cue·scale, answerAt 0)·slider 10(모자람·알맞음·지나침)·swap 3·6·9·10의 ko: 장면·tagline과 맞다.
- order 0·1·2·3·4·6·7·8·9·10: 줄마다 앞 줄을 가리키는 말로 묶였고 임상 순서가 맞다(9는 도착 전 → 유도 전 → 유도 뒤). order 6은 ko만 바뀌었다.
- 되풀이: W18 4회 이상 0건, V20 0건. 오답 전용 어간 최대 5회(수술·피부·가져·다시·봅시·느려·혈압·이불) — 새 오답을 쓸 때 이 여덟 어간은 더 쓰면 한도를 넘는다.
- 모양 단서: 정답이 행동·청유인데 오답 둘 다 사실문인 문장은 범위 안에서 찾지 못했다. 오답 둘 다 사실문인 3.5·7.4 등은 정답도 사실문이다. 합쇼체·`~답니다` 어미 0건.

## 상황별 판정

### 0
- tagline·persona: 그대로.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳 0.0 ①(MEDIUM), 0.3 ②·0.5 decoy·0.2 decoy·0.1 빈칸(LOW).

### 1
- tagline·persona: 그대로.
- 문장·뉘앙스·order: 역할 맞음. 1.3 decoy(LOW), 용어 통일과 order 줄 1(NIT).

### 2
- tagline·persona(`성실하고 손이 빠름` 포함): 그대로.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳 2.4 ①(MEDIUM), 2.1 decoy(LOW).

### 3
- tagline·persona: 그대로.
- 문장·뉘앙스·order: 역할 맞음. 3.1 빈칸(LOW)뿐.

### 4
- tagline·persona: 그대로.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳 없음.

### 5
- tagline·persona: 바뀌지 않음(keyPhrase만). 그대로.
- 문장·뉘앙스·order: 환자에게 맞는 말. 고칠 곳 5.3 빈칸 `high`·오답 ①(MEDIUM), 5.2 오답 ①·빈칸 `busy`·order 줄 3~4·5.1 decoy(LOW).

### 6
- tagline·persona: 그대로.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳 6.2 ①(MEDIUM).

### 7
- tagline·persona: 그대로.
- 문장·뉘앙스·order: 문장·swap·order는 맞음. 고칠 곳 slider 7(MEDIUM, tagline·역할과 어긋남).

### 8
- tagline·persona: 그대로(0과 틀이 비슷, NIT).
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳 없음.

### 9
- tagline·persona: 그대로.
- 문장·뉘앙스·order: 역할 맞음. 고칠 곳 9.2 빈칸·9.5 ②(LOW).

### 10
- tagline·persona: 그대로.
- 문장·뉘앙스·order: 상대를 3인칭으로 부르지 않음. 고칠 곳 10.3 decoy(MEDIUM). 「간호사의 일」 단정은 오너 확인 참고.

## 오너 확인

- 범위 안의 오너 결정 keyPhrase(5.2)와 승인된 seed 방향에서 사실과 다르거나 위험한 것을 찾지 못했다.
- 참고(결함으로 세지 않음): 뉘앙스 10·0 cue·why와 10·2 why가 「가온기를 거치게 하는 일은 간호사가 맡는다」「간호사의 일이에요」라고 단정한다. 오너 결정 4의 근거(제제 가온은 간호사 몫)와 같은 방향이라 고칠 것으로 올리지 않는다. 다만 미국 수술실에서는 수술 중 수혈과 수액 가온기를 마취과가 직접 다루는 곳도 많다(**기억에 기댄 말, 원문 확인 없음**). 기관마다 다르다는 여지를 두고 싶으면 「이 방에서는 간호사가 맡았다」처럼 장면의 약속으로 쓸 수 있다.

## 종합 판정

CRITICAL·HIGH 0, MEDIUM 7(5.3 빈칸 `high`, 5.3 ①, 6.2 ①, slider 7, 10.3 decoy, 2.4 ①, 0.0 ①), LOW 12, NIT 4 — seed 10개와 tagline은 그대로 써도 되고, MEDIUM 7건을 고치면 상황 0~10은 통과다.
