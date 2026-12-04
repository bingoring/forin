# or-latex-allergy — 독립 리뷰(Fable) 결과

- 대상: `REVIEW-input-or-latex-allergy.md`(문장 104·뉘앙스 49·order 15), `B-facts-or-latex-allergy.md`, `merge/or-latex-allergy.yaml`
- 기준: `lesson_author_brief.md` v46 절, `pipeline/TASK.md` B 절과 실패 목록, `pipeline/REVIEW.md` v46 1~6·8, `BRIEF.md`, `owner-decisions.md`, `fix-or-latex-allergy-A.md` §0·§9
- 사실 판정: 원문을 새로 조회하지 않았다. 검토 A §0의 F1~F10을 인용한 것은 그렇게 적었고, 나머지는 **기억에 기댄 판정**이다.
- 제안한 distractorsKo는 모두 `verify_lesson_content.length_tell`(V20)과 `_ko_stems`(W19)로 확인했다. 교체 뒤 오답 전용 어간 5회 초과 0건이고, 문장마다 오답 하나는 정답 길이 이하다. 제안 decoy는 주제 안 중복 0, 그 문장 en에 없음. 새 en을 제안한 두 곳(10.5·18.4)과 order 줄은 검사기를 돌리지 않은 초안이다.
- 파일은 읽기만 했고, 이 결과 파일만 썼다. 커밋하지 않았다.

## 1. Findings

### HIGH

**[HIGH] order 15 — 새 tagline과 어긋나고, 요청받은 에피네프린을 셋째 줄에서 「지시를 기다린다」고 말한다**
- 새 tagline은 `Her pressure's tanking — get me epinephrine and open the fluids wide!`다. 상대가 에피네프린과 수액을 이미 지시했다.
- 지금 order는 ① 증상·아나필락시스 알림 → ② 도움·노출원 제거 → ③ `Epinephrine is drawn up and ready for your order.`(ko 「…지시를 기다려요」) → ④ 감시·기록이다.
  - 지시가 이미 나왔는데 셋째 줄에서 「지시를 기다린다」고 한다. why도 「마취과 지시에 맞춰 에피네프린을 준비해 두고」다.
  - 요청받은 1차 약 보고가 관찰 보고와 노출원 제거 뒤로 밀린다(사냥 대상 「에피네프린 준비를 늦추기」).
  - 요청받은 수액이 네 줄 어디에도 없다. 검토 A §9-1은 새 tagline의 목적을 「15.0·15.1이 응답이 되게」라고 적었는데 order는 그 응답 순서를 따르지 않는다.
- 제안(줄마다 앞 줄을 가리키는 말로 묶음, 인접 교환 3개 모두 막힘):
  - ko 머리말은 그대로. why: `요청받은 에피네프린이 준비됐다고 먼저 알리고, 수액을 열며 도움을 부르고, 도움이 오는 동안 노출원을 치운 뒤, 다 치우면 계속 지켜봐요.`
  - 1 `Epinephrine is drawn up and ready.` | 에피네프린을 뽑아 올려 준비했어요 | 준비
  - 2 `With that ready, I'm opening fluids wide and calling for help.` | 그게 준비됐으니 수액을 활짝 열고 도움을 부를게요 | 조치
  - 3 `While help comes, I'm removing all latex from the field.` | 도움이 오는 동안 필드에서 라텍스를 전부 제거할게요 | 제거
  - 4 `Once it's all off, I'll keep her pressure and skin in view.` | 다 치우면 혈압과 피부를 계속 볼게요 | 감시

**[HIGH] 16.2 decoy `all nitrile items` — 조립하면 위기 장면에서 안전한 물품을 빼고 라텍스를 남기는 말이 된다**
- decoy@1 `I'll pull all nitrile items off the field.`는 정답의 반대 방향이다. 브리프 「decoy를 반대말로 만들기」, BRIEF 「위기 장면에서 처치를 대신하는 조립이 되어도 안 된다」에 걸린다.
- 물건 자리(`all latex items`)에 들어가는 decoy는 무엇이든 노출원 제거를 다른 일로 바꾼다. 장소 자리로 옮기는 것이 안전하다.
- 제안: decoy `out of the room`. `I'll pull all latex items out of the room.`은 ko(필드에서)와 어긋나고, 읽어도 해가 없다. `off the field`와 같은 모양이다.

### MEDIUM

**[MEDIUM] order 14 — 3↔4를 바꿔도 자연스럽다(순서가 하나로 정해지지 않음)**
- 줄 4 `I'm watching her pressure and skin closely right now.`에는 앞 줄을 가리키는 말이 없다.
- 1·2·4·3 순서(`…early signs. / I'm watching her pressure and skin closely right now. / If you see any of them, including that drop, tell me immediately.`)가 그대로 읽힌다. 줄 3의 `them`·`that drop`은 줄 1·2를 가리켜서 줄 4가 사이에 끼어도 풀린다.
- 옛 seed에서는 줄 4가 상대의 요청에 대한 응답이라 끝자리가 자연스러웠지만, 새 seed에서는 학습자의 덧붙임이라 자리가 풀렸다.
- 제안: 줄 4 `Until you do, I'm watching her pressure and skin closely with you.` | 그때까지 저도 함께 혈압과 피부를 가까이서 지켜볼게요 | 보고. why 끝 구절은 `알릴 때까지 나도 함께 지켜본다고 말해요`.
- 이렇게 고치면 아래 14.5 goal 지적(보고를 끌어내는 말로 이어짐)도 함께 약해진다.

**[MEDIUM] 15.4 distractorsKo 둘 다 — 보고하는 활력징후만 다른 지표로 바꿨다**
- 정답 「혈압이 계속 급격히 떨어져요 — 에피네프린을 더 가져올까요?」에 오답은 「맥박이 계속 급격히 빨라져요 — …」「호흡이 계속 급격히 거칠어져요 — …」다.
- TASK B 실패 1 「확인·감시 대상만 다른 지표로 바꾼 오답」에 그대로 해당하고, 둘이 같은 꼴이다. 「맥박이 빨라진다 → 에피네프린을 더」는 약리 방향도 어색하다(기억에 기댐).
- 제안:
  - ① 「혈압이 계속 급격히 떨어져요 — 에피네프린을 더 뽑아 둘까요?」(정답과 같은 질문 꼴, get ↔ draw up이 들림, 투여 결정은 여전히 상대 몫)
  - ② 「혈압이 계속 급격히 떨어져요 — 방금 잰 값이 화면에 떴어요.」

**[MEDIUM] 19.5 distractorsKo — 둘 다 사실문이고 서로 거의 같은 말이다(메인 표시)**
- 「기관지 확장제는 기관 튜브로 뿌려 넣어요」「기관지 확장제는 보통 호흡 회로로 들어가요」는 같은 투여 경로를 두 번 말한다. 사실 자체는 틀리지 않다(흡입 기관지 확장제를 회로 어댑터나 기관 튜브로 넣음 — 기억에 기댐).
- 정답은 건네며 알리는 말이라 안전하게 같은 모양으로 쓸 수 있었다(2026-11-24 「하나는 같은 모양」). 지금은 정답만 「여기 있어요」 꼴이라 모양으로 걸러진다. 「보통」은 오답 전용 어간 상한(5회)에 닿아 있다.
- 제안: ① 「기관지 확장제 여기 있어요, 어댑터도 끼워 뒀어요.」 ② 「기관지 확장제는 기관 튜브로 뿌려 넣어요.」(그대로)

**[MEDIUM] 18.3·18.5 빈칸이 대명사 — 낱장만 보면 `His`·`his`도 정답이다(메인 표시)**
- 18.3 `___ pressure's bottoming out — I'm calling for help now.`에서 `His`는 문법으로도 임상으로도 맞다. 18.5 `I'll cycle ___ blood pressure every single minute.`의 `his`도 같다.
- 장면에서는 tagline `Her pressure's bottoming out`이 여성 환자로 정해 주지만, BRIEF 기준은 「ko 없이도 정답이 하나」다. 이번에 18.5 ko가 「그녀의」→「환자」로 바뀌어 ko에도 성별 단서가 없어졌다. 대명사는 이 문장이 가르치는 말도 아니다.
- 제안:
  - 18.3: answer `out`, options `out`·`up`·`off`·`over`(구동사 `bottom out`의 조각 — 19.2와 같은 꼴, 넣어 읽어도 지시가 되지 않음)
  - 18.5: 깔끔한 후보를 찾지 못했다. `pressure`는 18.2의 빈칸과 겹치고, `minute`는 간격을 늘리는 선택지가 되고, `cycle`은 기록·음소거 같은 동사가 들어가고, `blood` 자리는 장면과 동떨어진 말만 남는다. 메인이 고르거나, 장면에서 정해진다는 이유로 유지할지 정한다.
- 같은 꼴인 20.5 `her ← him/her/them/it`은 검토 B를 거친 값이지만 같은 이유로 함께 보기를 권한다(LOW).

**[MEDIUM] 10.5 빈칸 `vial ← bracelet/tape/clamp` — 새 문장에서는 `tape`·`clamp`도 말이 된다**
- 선택지는 옛 문장 `I'll remove the ___ before I spike the bag`(stopper)용이었다. 새 문장 `This ___ is latex-free, so I'll add it to the bag.`에서는 `This tape is latex-free, so I'll add it to the bag`이 물품 봉투에 넣는다는 뜻으로 그대로 성립한다.
- 원인은 en이다. `add it to the bag`의 `it`이 약병이라 「약을 수액백에 섞는다」가 영어만으로는 드러나지 않는다.
- 제안(비KP라 en을 고칠 수 있음): en `This vial is latex-free, so I'll add the dose to the bag.`, chunks `This vial / is latex-free, / so I'll add the dose / to the bag / .`, ko는 그대로. 이러면 `tape`·`clamp`·`bracelet`이 `the dose`와 맞지 않아 정답이 하나가 된다. `w-dose`는 은행에 있다(18.0). 받으면 kp 스크립트의 V2·V3 확인이 필요하다.

**[MEDIUM] 18.4 — keyPhrase 18.1과 내용·오답이 겹친다(메인 표시)**
- 18.1 `Fluids are wide open through the large-bore line.`과 18.4 `The fluid bolus is running wide open through the large-bore line.`은 같은 보고다. 오답 ①도 둘 다 「대구경 라인으로 … 천천히 들어가…」다. 한 상황 6문장 가운데 2문장이 같은 연습이 된다.
- 안전 결함은 아니다. 18.4 decoy `the warmer`는 통과다(`…through the warmer`는 ko의 「대구경 라인」과 어긋나고 해가 없음).
- 제안: 18.4를 수액의 다음 단계를 묻는 말로 바꾼다. en `This first liter is almost in — should I hang another?`, ko 「첫 1리터가 거의 다 들어갔어요 — 하나 더 걸까요?」, tag 「알리고 묻기」. 양을 정하지 않고 묻는 꼴이다. v46 필드는 새로 써야 한다. 유지하려면 적어도 18.4 오답 ①을 18.1과 다른 말로 바꾼다(예: 「대구경 라인으로 수액 볼루스를 방금 새 백으로 바꿨어요.」, V20 통과).

**[MEDIUM] persona 16 speakingStyle `감별 과정을 짚어 말한다` — 상대가 학습자의 감별을 먼저 말할 위험이 있다(메인 표시)**
- goals 첫 줄 「술중 반응의 원인으로 라텍스를 감별한다」는 학습자 몫(16.3·16.4·16.0)이다. 감별 과정을 짚는 말투의 마취과 의사는 롤플레이에서 「약, 라텍스, 소독제…」를 스스로 늘어놓기 쉽다. 새 tagline이 라텍스를 빼 둔 효과가 persona 말투로 되돌아간다.
- DECISIONS 2026-12-04(persona 말투가 학습자를 묘사하지 않게)와 같은 기준이다. 오너가 「persona 그대로」로 승인한 값이라 **오너 확인**으로 올린다.
- 제안: speakingStyle `약물부터 의심하며 의견을 묻는다`(personality `분석적이고 침착함`은 그대로).

**[MEDIUM] 16.1 distractorsKo ① 「케이스가 끝날 때까지 새 약물은 보류할까요?」 — 보류 기간을 바꾼 오답(메인 표시)**
- 질문 꼴이고 결정은 상대에게 남아 직접 해는 작다. 그래도 브리프의 「바꾸면 안 되는 것: 처치 시점」 자리를 바꿨고, 원인을 찾는 동안만이라는 정답의 핵심을 넓힌다. 「케이스」는 오답 전용 어간 상한(5회)에 닿아 있다.
- 같은 질문 꼴로 안전하게 바꿀 세부가 없다. 기간을 바꾸면 처치 시점이 바뀌고, 「보류」를 다른 동사로 바꾸면 보류를 묻는 말이 사라진다(TASK B 실패 3). 이 문장은 오답 둘 다 사실문을 허용하는 경우로 본다.
- 제안: ① 「조사한 내용은 마취 기록에 함께 남겨요.」 ②는 그대로(수술 중 아나필락시스의 흔한 원인이 근이완제·항생제라는 것은 사실 — 기억에 기댐).

**[MEDIUM] 사실문 오답 3.2(B-facts) 「성분을 알아낸 뒤 빼 둔 건 돌려놓을게요.」 — 결과와 상관없이 돌려놓는 말로 읽힌다**
- 성분을 알아낸 결과가 라텍스 함유여도 돌려놓는다는 뜻이 된다. 같은 상황 swap 3·2가 「선반에 되돌리기」를 오답으로 가르치는 것과도 부딪힌다.
- 제안: 「성분을 알아낸 뒤 빼 둔 건 알려 드릴게요.」

### LOW

- **[LOW] order 19 why**(메인 표시): 줄 순서는 상대가 요청한 기관지 확장제에 응답한 뒤 에피네프린을 지금 쓸지 묻는 흐름이라 F7(에피네프린이 1차)과 정면으로 어긋나지 않는다. 인접 교환은 `So`·`While help comes`·`too`로 셋 다 막힌다. 다만 줄 4의 `too`가 에피네프린을 덧붙이는 약처럼 읽히게 하고 why가 1차 약임을 말하지 않는다. 제안: why 끝 구절을 `에피네프린이 1차 약이라 미루지 않고 지금 쓸지 물어요`로. 문장 19.1(산소)이 order에 없는 것은 결함이 아니다.
- **[LOW] 19.3 distractorsKo ①** 「맥박이 겨우 잡히네요 — 도움을 부를게요.」: 보고 지표 바꾸기(TASK B 실패 1)이고 맥박이 거의 없는 장면이 된다. 제안: 「환기가 겨우 되고 있네요 — 백이 뻑뻑해요.」(정답 길이 이하)
- **[LOW] 사실문 오답 17.5(B-facts)** 「닦은 물품은 다 마르면 다시 써요.」: 라텍스에 닿은 물품을 닦아 다시 쓴다는 것을 사실처럼 말한다. 근거를 확인하지 못했다(기억에 기댐 — 닦는 것으로 알레르겐이 충분히 없어지는지 불확실). 제안: 「닦은 물품은 한쪽에 모아 둘게요.」
- **[LOW] 15.4 decoy `The room is cold,`**: 옛 청크(`Her pressure is tanking,`)용이다. 새 청크 어느 자리에도 모양이 맞지 않고 장면과도 동떨어진다(실패 7). 제안: `is still cycling`(`Her pressure is still cycling — should I get more epinephrine?`, 같은 자리·같은 분야의 틀린 말).
- **[LOW] 13.3 decoy `is a spinal`**: 옛 청크용이다. 형용사에서 끊긴 조각이라 새 청크 어느 자리에도 맞지 않는다. 제안: `on the morning list`(`…puts her on the morning list`, `at high risk` 자리).
- **[LOW] 8.4 decoy `your throat`**: 명사구 자리에 넣으면 `Were they wearing your throat…`가 되어 읽기만 해도 걸러진다. 제안: `a paper mask`.
- **[LOW] 8.4 빈칸 `examined ← covered/cleaned/measured`**: 옛 문장용 선택지다. 새 문장에서는 `when they cleaned you`도 말이 된다. 장면(tagline `after they examined me`)으로는 정해진다. 같은 분야에서 틀린 동사 셋을 찾지 못해 대안은 적지 않는다. 유지할지 메인이 정한다.
- **[LOW] 19.5 decoy `is out of date`**: 주어가 `help`인 자리에만 들어가 뜻이 없는 문장이 된다. 제안: `is on the phone`.
- **[LOW] 20.5 decoy `is stable`**: 새 청크(`I'll / watch her / for the rest / of this case`) 어느 자리에도 맞지 않는다. 제안: `of this shift`.
- **[LOW] 17.1 decoy `at the sink`**: 다시 자른 청크에서는 `with latex-free gloves` 자리를 통째로 대신해 `Everyone re-glove at the sink.`가 깔끔히 조립된다. 「라텍스 프리」가 빠지고 사람을 싱크대로 보내는 말이다. 실패 7이 든 예 그대로이기도 하다. 제안: `with clean hands`.
- **[LOW] 17.0 decoy `every plastic item`**(검토 B 통과분): 16.2와 같은 물건 자리 바꾸기다(`Remove every plastic item from the field now.`). 반대말은 아니라 급하지 않다. 장소 구로 바꾸면 제거 범위를 좁히는 말이 되기 쉬워 대안은 적지 않는다. 16.2와 기준을 맞출지 메인이 정한다.
- **[LOW] 19.1 decoy `the room lights`**(메인 표시): 안전하고 벽 산소 조립도 피했다. 다만 장면과 동떨어져 읽기만 해도 걸러지고, 빈칸 오답 `brightness`와 같은 우스개 계열이다. 제안: `the suction`.
- **[LOW] 19.2 빈칸 `by ← down/out/up`**(메인 표시): 통과로 본다. 정답은 하나다(`standing out`·`standing up`은 뜻이 없고, `standing down`은 뒤의 `do you want it now?`와 맞지 않음). `Epinephrine is standing down`은 지시가 아니라 자기모순 문장이라 위험한 처치를 보이는 선택지는 아니다. 약점은 실질적인 오답이 `down` 하나뿐이라는 것이다. 유지해도 된다.
- **[LOW] 14.5 goal 2**(메인 표시): `I'm watching her pressure and skin closely right now.`는 학습자 자신의 감시 보고라 새 goal 2 「변화가 보이면 바로 보고하게 한다」와 딱 맞지 않는다(goal 1 「짚어 준다」도 아님). 문장 en을 바꾸면 swap 14·2와 단어 예문까지 따라 바뀌니 두고, order 14 줄 4를 위 제안처럼 보고를 기다리는 말로 묶는 것으로 충분하다.
- **[LOW] 뉘앙스 14·0·14·1·14·2의 청자**: 세 장 모두 「간호사 → 마취과 의사」로 남아 상황 14의 새 상대(신규 순회간호사)와 다르다. 따로 선 장면이라 모순은 없다. 제안: slider cue 첫머리에 `신규 동료가 알려 온 것을 마취과 의사에게 전해요.` 한 구절을 넣어 상황과 잇는다.
- **[LOW] 뉘앙스 4·0 slider cue**: 새 cue는 「표지는 왜 문에 붙여요? … 목적을 말하려면?」인데 scale 세 줄은 이유가 아니라 명령문(`Tell the nurse…`·`Post it where…`)이다. 제안 cue: `동료가 "누구한테까지 알려야 해요?" 하고 물어요. 들어오는 사람까지 닿게 하려면?`
- **[LOW · 오너 확인] tagline 6**: 새 tagline이 `my latex allergy`라고 말해 환자가 이미 라텍스 알레르기로 정해진다. 그런데 6.2 `This helps us gauge your latex allergy risk.`·6.4 `…raises your latex allergy risk.`는 위험을 가늠하는 단계다. 제안: `Bananas and avocado make my mouth itch — could that have anything to do with latex?`
- **[LOW] 15.3·19.4 빈칸 오답 `appendicitis`·`hernia`**(검토 B 통과분): 장면과 동떨어진 진단명이다. 19.4는 문장이 바뀌었으니 `Laryngospasm`·`Vasospasm`처럼 같은 분야 말로 바꾸기를 권한다.

### NIT

- **[NIT] 검토 입력 파일**: 상황 10·16·19 머리의 keyPhrases 줄이 옛 값(`…or remove the stopper.`·`Hold any new medications…`·`Increasing oxygen…`·`…if she worsens.`)이고 10.1·16.1·19.1·19.2에 `(keyPhrase)` 표시가 없다. 정본 `nurse/topics/or.yaml`과 `merge/or-latex-allergy.yaml`은 새 값으로 확인했다. 입력 생성 스크립트만의 문제다.

## 2. 점검했고 통과한 부류

- 새 keyPhrase 10.1: 빈칸 `vial ← glove/drape/catheter`는 `check with pharmacy`가 약병으로 정해 줘 정답이 하나다. 오답 ①(확인 → 반납)·②, decoy `Let's warm`, why(마개를 벗기지 않고 약제부에 확인 — F5와 맞음) 통과.
- 새 keyPhrase 19.1: 오답 ①(언제 올릴까요 — 질문 꼴 유지, 지시·통보로 바뀌지 않음)·② 사실문, why(마취기 산소는 마취과가 조절) 통과.
- 새 keyPhrase 19.2: 오답 ①(용량을 묻는 같은 꼴)·②(1차 약 — F7) 통과. 에피네프린을 「악화되면」 쓰는 약으로 되돌리는 오답 없음. swap 19·2의 정답·note·why·ko가 새 문장과 맞고, 옛 정답 문자열과 `w-worsen`은 남아 있지 않다.
- 새 keyPhrase 16.1: why, order 16 줄 3(질문 꼴), decoy `any new tubing` 통과. order 16의 인접 교환은 `While they're coming off`·`Once those are out`으로 막힌다.
- 2.0 decoy `sterile gloves`, 17.2 decoy `that touched the floor`(옛 조립과 같은 문장), 18.4 decoy `the warmer`, 18.1 decoy `are running slow`(상태 보고, 지시 아님): 통과.
- 다시 자른 19문장의 decoy 자리 맞춤: 0.4·1.0·1.3·3.1·4.0·5.1·5.2·6.2·12.2·13.0·13.2·15.0·16.0·18.1·20.2 통과(16.2·17.1은 위에 적음).
- 수정 단계 문장: 5.4(「가장 안전」 단정을 뺌 — F4·F6), 12.3(파우더 장갑 장면을 뺌 — F1), 13.3, 14.4(`can show up`), 18.3·19.3·19.4·19.5(마취과 의사의 말을 간호사의 알림·호출로)의 en·ko·why는 사실·역할 모두 맞다. keyPhrase ko 16.0·20.1·12.2·9.0·18.5의 오답도 새 ko 틀에 맞게 따라 바뀌었다.
- 사실문 오답(B-facts) 27문장·오답 31개 가운데 3.2·17.5를 뺀 나머지: 사실과 안전 통과. 12.4 「한 시간에 스무 번쯤」(수술실 최소 환기 횟수), 2.3 니트릴, 6.3, 13.5, 8.1 등 모두 기억에 기댄 판정이다.
- V20 길이: 전 문장 위반 0. 오답 전용 어간 5회 초과 0(다만 `적어`·`전에`·`물품`·`입구`·`케이`·`표시`·`위쪽`·`써요`·`정리`·`시간`·`수술`·`보통` 12개가 상한 5회에 닿아 있어 새 오답을 쓸 때 피해야 한다).
- 오답 어미: 합쇼체·`~답니다·~랍니다` 0건. `~려고`는 12.5 한 문장뿐이고 정답 ko에도 있다. 「~만·절반·일부만·못」으로 덜 된 상태를 말하는 오답 4건(11.5①·15.2①·16.5①·17.5①)은 TASK의 「상태 보고는 덜 안심되는 쪽으로」에 해당해 결함으로 보지 않았다.
- 오답 둘 다 사실문(관찰문 포함)인 문장: 손으로 세어 104문장 중 16문장(10.4·12.0·12.2·13.0·14.0·14.1·14.2·14.3·15.1·15.3·15.5·17.2·18.3·18.5·19.4·19.5). 19.5만 같은 모양이 가능했다고 판정했고, 나머지는 감시 대상·호출·노출원 제거처럼 안전하게 바꿀 세부가 없는 문장이다.
- 뉘앙스 3·2(words만 바뀜), 9·0, 10·0 pair(decoy `the tourniquet` — 전 결합에서 정답 짝만 성립), 13·0, 17·0, 18·0, 18·1, 20·0: 통과.
- 메인 표시 값 가운데 통과: context 4·1 why(「표지를 붙이면서 동료에게는 지금 하는 일만」 — 학습자가 붙이는 새 seed와 맞음), 15.0 why(「요청한 약을 마취과 의사가 바로 쓸 수 있게」 — 새 tagline의 요청과 맞음), order 14 why와 줄 4 note 「보고」(내용은 새 seed와 맞음. 줄 4의 자리 문제는 위 MEDIUM).
- order 0·1·4·6·7·9·10·11·12·17·20: 새 tagline에서 첫 줄로 이어지고, 인접 교환에 새로 생긴 문제는 없다.

## 3. seed가 바뀐 15상황 판정

| 상황 | tagline·persona | 문장·뉘앙스·order 역할 |
|---|---|---|
| 0 문진 | 그대로 | 맞음 |
| 1 환경 준비 | 그대로 | 맞음 |
| 4 경고 표지 | 그대로 | 맞음. slider 4·0 cue만 손보기(LOW) |
| 6 교차반응 | 고침 권고(LOW·오너 확인): `…could that have anything to do with latex?` | 맞음(tagline의 `my latex allergy`와 6.2·6.4의 「위험 가늠」이 살짝 어긋남) |
| 7 기구 대체 | 그대로 | 맞음 |
| 9 팀 공지 | 그대로 | 맞음 |
| 10 약병 마개 | 그대로 | 10.5 빈칸 고칠 곳(MEDIUM). 나머지 맞음 |
| 11 지혈대·튜브 | 그대로 | 맞음 |
| 12 분진 | 그대로 | 맞음 |
| 14 초기 증상 | 그대로 | order 14 줄 4 고칠 곳(MEDIUM). 뉘앙스 3장 청자·14.5 goal은 LOW |
| 15 아나필락시스 | 그대로 | order 15 고칠 곳(HIGH). 15.4 오답 둘(MEDIUM)·decoy(LOW) |
| 16 원인 미상 | tagline 그대로. persona speakingStyle 고침 권고(MEDIUM·오너 확인): `약물부터 의심하며 의견을 묻는다` | 16.2 decoy(HIGH), 16.1 오답 ①(MEDIUM). 나머지 맞음 |
| 17 노출원 제거 | 그대로 | 맞음. 17.1·17.0 decoy(LOW), 17.5 사실문 오답(LOW) |
| 19 기관지 경련 | 그대로(goals 새 값 맞음) | 19.5 오답(MEDIUM). 19.3 오답 ①·order 19 why·decoy 둘(LOW) |
| 20 재노출 방지 | 그대로 | 맞음. 20.5 decoy·대명사 빈칸(LOW) |

- 새 tagline 14개(19는 goals만 바뀜) 모두 새 상대가 첫마디로 할 수 있는 말이고, 학습자의 첫 keyPhrase로 이어진다. 학습자가 이어서 할 말을 먼저 하는 tagline은 없다.
- persona의 personality·speakingStyle이 학습자를 묘사하는 곳은 16 하나다.
- 상대를 그 사람 앞에서 3인칭으로 부르거나 역할을 거꾸로 말하는 문장·why는 찾지 못했다.

## 종합 판정

HIGH 2건(order 15, 16.2 decoy)과 MEDIUM 9건을 고친 뒤 내보낼 수 있다. 새 keyPhrase 4문장의 en과 seed 방향에는 사실 오류나 위험이 없고, 오너 확인으로 올린 것은 persona 16 말투와 tagline 6 두 건이다.
