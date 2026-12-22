당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 수정 담당입니다. 지시서 `ROOT/pipeline/FIX.md`(맨 위 공통 절, "v46 보강 수정" 절, 맨 아래 "한 번에 저작 수정" 절)를 읽으세요. 기준은 `ROOT/lesson_author_brief.md`의 v45 두 절, v46 절, 결정 11 절, 수정 모드 절입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`)과 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더)에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-induction-airway
- 같은 폴더에서 다른 에이전트가 동시에 다른 주제(or-regional-spinal)를 고칩니다. 새로 만드는 파일 이름에는 반드시 `or-induction-airway`를 넣고, 다른 주제의 파일과 주제 이름이 없는 공용 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 고칠 파일과 목록
- 고칠 파일: `or-induction-airway.yaml`과 `changes-or-induction-airway.yaml`. **고치기 전에 두 파일을 `or-induction-airway.pre-fix.yaml`, `changes-or-induction-airway.pre-fix.yaml`로 복사해 두고**, 스크립트 `fix_or-induction-airway.py`가 pre-fix 파일을 읽어 결과를 쓰게 하세요(다시 돌려도 같은 결과가 나오게). 새 값은 데이터 파일 `fix_or-induction-airway_data_N.yaml`에 나눠 씁니다. 저작 단계의 `fix_or-induction-airway_B_1.yaml`과 `add_*`·`_review*` 파일은 건드리지 마세요.
- YAML에서 `on`·`off`·`yes`·`no`·`true`·`false`·`null`처럼 불리언이나 빈 값으로 읽히는 낱말은 따옴표로 감싸세요. 다 고친 뒤 스크립트로 모든 목록 필드에 불리언이나 문자열 `True`·`False`·`None`이 남지 않았는지 찾으세요(`ok` 필드의 불리언은 정상입니다).
- 검토 목록 A: `fix-or-induction-airway-A.md` — 단어 W1~W15(§3), 뉘앙스 N1~N5·N7·N8·C1~C4·SK1·SK2(§4), 문장 S1~S17과 chunks만 고칠 문장(§5-1), keyPhrase ko KO1~KO7(§5-2), distractorsEn 표(§7), X.3 여섯 문장(§9-1-2), B에게 넘긴 것(§10). **§9-1-2가 앞 절보다 우선합니다.** N5는 A안을 씁니다. N6은 고칠 것이 없습니다.
- 검토 목록 B: `fix-or-induction-airway-B.md` — 207건(안전 87·정답 둘 25·기타 95). 번호 체계가 A와 다르니 상황 제목과 문장 en으로 위치를 맞추세요.
- 검토 B는 새 값을 모두 넣은 사본 `_reviewB_or-induction-airway_after.yaml`(검사 통과)을 남겼습니다. B 목록의 값은 이 사본에서 가져옵니다. 다만 사본의 v46 값은 **옛 문장·옛 ko 기준**입니다. 아래 문장은 새 문장·새 ko에 맞춰 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)를 다시 쓰세요.

### en이 바뀌는 비keyPhrase 문장 23개
- S1~S17(A §5-1 표): 7.3·10.4·12.3·13.4·15.4·16.5·17.4·17.5·20.4·18.4·18.5·19.4·9.5·4.3·5.4·7.4·1.3. en·chunks·ko는 표의 값 그대로 씁니다(V5·V8·V9 확인을 마친 값). words는 표와 §3 W15대로 합니다.
- X.3 여섯 문장. en·chunks는 아래 값 그대로이고, 20.3 말고는 ko가 A §9-1-2에 있습니다.
  - 8.3 `Let me help with the seal — tell me if you still have trouble ventilating.`
  - 9.3 `Got it — I'll change the setup so the next attempt works better.` 빈칸 오답 `finish`는 정답으로도 읽히니 바꿉니다.
  - 14.3 `Which size LMA do you want if the tube can't pass?` words는 `[w-tube, w-pass, w-lma, w-size]`입니다.
  - 16.3 `I'm suctioning deep right now to get out what he aspirated.`
  - 18.3 `I'm sealing tight — tell me when the airway spasm breaks.` 옛 빈칸 정답이 사라졌으니 새로 고릅니다.
  - 20.3은 A의 값이 아니라 `I'll tell the whole team we can't intubate or ventilate.`를 씁니다. chunks `["I'll tell", "the whole team", "we can't intubate", "or ventilate", "."]`, words는 지금 그대로, ko `삽관도 환기도 안 된다고 팀 전체에 알릴게요.`
- **질문으로 바뀌는 문장(7.3·10.4·12.3·13.4·14.3·15.4)은 오답 둘도 질문으로 씁니다.** 평서문을 두면 문형만 보고 걸러집니다. 9.5·16.5·17.4·20.4처럼 두 도막인 문장은 오답도 같은 모양을 목표로 합니다.

### ko만 바뀌는 keyPhrase 문장 7개
4.0·10.1·18.1·16.1·10.0·2.2·8.1(A §5-2). B 사본의 오답 내용은 그대로 두고 틀과 말끝만 새 ko에 맞춥니다. 내용이 새 ko와 맞지 않을 때만 다시 쓰고 이유를 적으세요. en·chunks는 그대로입니다.

### 학습자에게 보이는 why의 저작 메모
why에 「…notes에 적음」이 새어 든 곳이 15곳입니다(A §2 9번, §10). 문장이 바뀌는 곳은 새 why에서 없애고, 10.1·17.0·18.1·18.2는 그 문장만 뺍니다. 17.0은 「약 중단은 마취과 판단」도 사실로 틀렸으니 빼고 「요청받은 대로 의심 약을 바로 멈춘다」는 뜻만 남깁니다. 15.1·19.2는 다음 단계가 새로 쓰니 메모만 지웁니다. 끝나면 파일 전체에서 `notes에`를 찾아 0인지 확인하세요. 새 why에 「이 문장은 말투 연습으로만 익혀요」 같은 단서를 넣지 마세요.

### order — A와 B가 겹치는 장은 아래대로 합니다
B 사본의 order를 바탕으로 하고, 아래 줄만 다르게 넣습니다. **A §10의 order 줄 가운데 아래에 없는 것(예: 10 줄 4, 15 줄 4, 16 줄 4, 20 줄 4)은 쓰지 않습니다.** 바꾼 뒤에는 21장 모두 이웃한 두 줄을 바꿔 읽어도 자연스러운지 다시 읽고, note와 why를 새 줄에 맞추세요. 아래 값이 앞뒤 줄과 어긋나면 고치지 말고 이유와 함께 돌려줄 말에 적으세요.
- 1: 줄 3은 S17 문장.
- 4: 줄 1 ko는 KO1, 줄 4는 `I'll stay with him while these go in.` · 「약이 들어가는 동안 곁에 있을게요」.
- 5: 줄 1은 S15 문장. 줄 3·4는 B 값(줄 4는 다음 단계가 바꿉니다).
- 7: 줄 1은 `Suction is on and right at my hand.` · 「흡인기는 켜져 있고 바로 제 손에 있어요」. 줄 4는 `That means I'll press cricoid the second you call for it.` · 「그러니 말씀하시는 순간 바로 윤상연골을 누를게요」.
- 8: 줄 1은 새 8.3. 줄 3은 en은 B 값이고 ko·note·why의 「턱을 들어」 「턱 들기」를 KO7에 맞춰 「턱을 앞으로 밀어 올려」 「턱 밀어 올리기」로 바꿉니다(jaw thrust는 턱 들기가 아님). 줄 4는 다음 단계가 바꿉니다.
- 9: 줄 1은 새 9.3. 줄 3·4는 B 값. 줄 2는 다음 단계가 바꿉니다.
- 10: 네 줄 모두 B 값(새 tagline 10과 맞음). 줄 3 ko는 KO5의 「최대 속도」, 줄 4 ko는 KO2의 「뽑아 두었고」에 맞춥니다.
- 12: 줄 1은 S3 문장, 줄 2는 `With that confirmed, I'm securing the tube at twenty-two centimeters.` · 「확인됐으니 튜브를 22센티미터에서 고정하고 있어요」, 줄 3·4는 B 값.
- 13: 줄 1은 S4 문장, 줄 2~4는 B 값.
- 14: 줄 1은 새 14.3. 옛 줄 2(사이즈가 두 개 있다)는 질문과 순서를 바꿔도 자연스러우니 뒤를 이렇게 바꿉니다.
  - 줄 2 `The size you asked for is ready and checked, with the cuff tested.` · 「말씀하신 사이즈는 준비되고 확인됐고 커프도 확인했어요」 · 확인
  - 줄 3 `Besides that one, I've got a second size here just in case.` · 「그것 말고도 만약을 대비해 한 사이즈 더 여기 뒀어요」 · 예비
  - 줄 4 `I'll have either one in your hand the moment you need it.` · 「필요한 순간에 어느 쪽이든 바로 손에 쥐어 드릴게요」 · 건넴
- 15: B 값(줄 4 `Until the surgeon gets here, I'm holding the LMA ready for you.`). A §10의 줄 4는 쓰지 않습니다.
- 16: 줄 1은 새 16.3, 줄 2 ko는 KO4의 「고개를 옆으로 돌리」 쪽, 줄 3·4는 B 값.
- 17: 줄 1은 17.3 `His pressure crashed right after the drugs.`, 줄 4는 S8 문장, why는 A §9-1-2 표의 값.
- 18: 줄 1은 새 18.3, 줄 2·3은 B 값(줄 2·3의 ko·note와 why의 「턱 들기」는 8과 같이 「턱 밀어 올리기」로, 줄 3 ko의 뒷부분은 KO3대로 「석시닐콜린은 뽑아 두었고 바로 쓸 수 있어요」), 줄 4는 S10 문장.
- 20: 줄 1은 새 20.3, 줄 2는 `As I tell them, I'm calling for all available help.` · 「알리면서 동원 가능한 도움을 전부 부르고 있어요」, 줄 3·4는 B 값.

### 빈칸
- 빈칸 선택지 순서와 정답 칸 자리는 B 사본 그대로 둡니다(32·32·31·31). 새로 쓰는 빈칸도 옛 정답 칸 자리에 정답을 둡니다.
- **분야 밖 낱말을 줄입니다.** B가 안전을 먼저 택하느라 장면과 상관없는 낱말을 넣은 빈칸이 아래 표의 22곳입니다(예: 13.1 musical·wooden·paper, 12.1 Water·Budget). 브리프가 실패로 꼽는 「동떨어진 말」이라 보기만 보고 걸러집니다. 수술실에서 쓰는 낱말이지만 **그 자리에서는 분명히 틀린 말**(예: 약에 대해 inflated, 튜브에 대해 injected)로 다시 고르세요. 넣어 읽은 문장이 그럴듯한 다른 지시나 보고가 되면 안전 실패이고, 장면에서 맞거나 같은 뜻이면 정답 둘입니다(A §7 마지막 표와 B 「판정 기준」의 빈칸 항목). 그런 낱말을 찾지 못한 칸은 B 값을 두고 이유를 한 줄 적으세요. 같은 낱말은 주제 전체에서 3번까지만 씁니다(W18).
  - **B가 뺀 낱말과 같은 종류의 낱말도 다시 넣지 않습니다.** B는 넣어 읽었을 때 그럴듯한 다른 지시·보고·확인 대상이 되거나 정답과 뜻이 겹쳐서 뺐습니다. 칸마다의 이유는 B 목록의 그 문장 「빈칸」 줄에 있으니 먼저 읽으세요. 다른 기구, 다른 장기, 다른 감시 항목, 다른 약, 같은 처치의 다른 단계는 대개 같은 이유로 걸립니다.
  - B 값 가운데 이미 같은 분야이고 틀린 말인 것(예: 10.3 extubation·discharge, 18.1 flushed·shaken)은 두고 동떨어진 낱말만 바꿔도 됩니다.

  | 문장 | 정답 | B가 뺀 낱말(다시 넣지 않음) | 지금 B 값 |
  |---|---|---|---|
  | 2.0 | laryngoscope | stethoscope · ventilator · monitor | consent · wristband · schedule |
  | 2.2 | backup | gauze · forceps · tubing | consent · billing · schedule |
  | 3.0 | tested | labeled · covered · drained | billed · scheduled · recycled |
  | 3.2 | throughout | before · after · without | beneath · despite · against |
  | 4.0 | labeled | capped · shaken · warmed | mailed · framed · painted |
  | 4.2 | induction | pain · allergy | travel · home · holiday |
  | 7.0 | Suction | Monitor · Pump | Light · Music · Laundry |
  | 10.1 | ready | labeled · capped | folded · boxed · warmed |
  | 10.3 | induction | incision · transfer | billing · discharge · extubation |
  | 10.5 | recheck | record · reduce | borrow · print · relax |
  | 12.1 | Cuff | Circuit · Airway | Water · Budget · Chest |
  | 12.2 | draping | turning · moving · lifting | extubating · billing · suturing |
  | 12.4 | cuff | tube · line | water · cap · tire |
  | 12.5 | secure | loose · torn · wet | white · cheap · striped |
  | 13.1 | pediatric | sterile · clean · plastic | musical · wooden · paper |
  | 14.0 | checked | cleaned · opened · sealed | priced · framed · boxed |
  | 16.0 | airway | tube · lungs · stomach | pillow · blanket · elbow |
  | 17.3 | drugs | fluids | music · tests · scan |
  | 18.1 | ready | diluted | shaken · painted · flushed |
  | 19.1 | tube | tray · tape · cart | menu · song · weather |
  | 20.0 | ready | counted | painted · cleaned · dated |
  | 20.1 | head | side | foot · price · corner |

## 오너 결정 — 이번 단계에서 할 것과 넘길 것
오너가 결정 1~3을 「권고대로」 정했습니다(2026-12-22, `../prompts/batch14/owner-decisions.md`).
- **keyPhrase 문장의 en·chunks를 절대 바꾸지 마세요.** en 5문장(5.2·8.2·9.2·15.1·19.2) 교체, chunks 20문장 다시 자르기, tagline 9상황 교체는 다음 단계(Opus 교체, 다른 담당)가 그 연쇄와 함께 합니다.
- **넘기는 것(지금 건드리지 마세요):** 위 5문장의 v46 필드(B 사본 값을 넣고, 15.1·19.2 why의 저작 메모만 지움), 그 문장을 example로 쓰는 단어의 example·exKo, order 5 줄 4·8 줄 4·9 줄 2, keyPhrase chunks(A §9-3)와 거기에 딸린 decoy. 돌려줄 말에 「넘긴 것」으로 적으세요. chunks만 고칠 비keyPhrase 문장(2.5·3.5·4.5·19.3)은 지금 합니다. 이 네 문장은 decoy를 새 조각 자리마다 넣어 다시 읽고, 빈칸 정답이 새 chunks와 어긋나지 않는지 봅니다.
- **새 tagline(결정 2)은 이미 정해졌으니, 새로 쓰는 오답·빈칸·order 줄이 이것과 맞아야 합니다.** 상대가 tagline에서 말한 상황을 학습자가 되풀이하지 않고, 상대가 이미 말한 처치·물건을 오답이 말해 정답이 둘이 되지 않게 하세요.
  - 0(환자) `What are all these stickers for? Is something wrong with my heart?`
  - 1(환자) `Do I really need this mask? It feels like I can't get enough air.`
  - 2 `Let's get the blade, tube, and stylet ready before we put him to sleep.`
  - 10 `Watch his pressure after induction — if it drops, open the fluids and have phenylephrine ready.`
  - 15 `I can't intubate — go to the difficult airway algorithm and call for help.`
  - 17 `This looks like anaphylaxis — get epinephrine and stop the agent.`
  - 18 `He's laryngospasming — a hundred percent oxygen, positive pressure, jaw thrust, and draw up succinylcholine.`
  - 19 `He doesn't look right — bag him with a hundred percent oxygen and let's find the problem.`
  - 20 `We can't intubate or ventilate — open the cricothyrotomy kit and get the surgeon here now.`
  - 나머지 상황의 tagline은 `in-or-induction-airway.json`에 있는 그대로입니다.

## 할 일
- 우선순위: 불쾌한 조각(W1 `chick`, `hemp`·`bang`) → 안전(B의 안전 항목, A S8·S10) → 사실·범위(S1~S11, N3, C4) → KP와 반대로 가르치는 카드(N1·N3·N4) → 정답 둘 → 나머지 전부. 틀렸다고 판단한 항목만 이유를 적고 건너뛰세요.
- A와 B가 같은 자리에 다른 값을 냈으면 안전한 쪽을 고르고, 그다음 v46 필드는 B, 단어·뉘앙스는 A를 따릅니다. A §7의 빈칸 표보다 B 사본이 나중 값입니다.
- 문장 en·ko를 바꾸면 그 문장을 example로 쓰는 단어의 example·exKo도 맞추고 `changes-or-induction-airway.yaml`에 적으세요. 결정 11로 단어나 태그를 바꾸면 상황마다 서로 다른 단어 8개(V3)와 뉘앙스 word가 문장에 있는지(V15)를 확인하세요.
- decoy는 "청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되는가"로 보고, 위험한 지시·확인 빼기·지연이 되는 조립도 피하세요. A가 예로 든 18.0 `with a loose seal`과 15.2 `for a planned surgical airway`는 B 기준으로 안전 실패이니 쓰지 마세요. 장면과 동떨어진 decoy는 OR 전 주제 일괄 정비로 넘기니 그대로 둡니다.
- 확인·위기 문장의 오답은 2026-11-24 결정 "안전 우선, 하나는 같은 모양 목표"를 따릅니다. B가 오답 둘 다 사실문으로 남긴 문장은 그대로 둡니다. 새로 쓰는 오답은 정답과 같은 문형·어미·비슷한 길이로 쓰고, 오답 둘 중 하나는 정답 길이 이하로 씁니다. B가 줄인 표지(「~려고」 오답 2, 「~수 있어요」 오답 0, 관형절 「~할 X를」 7)를 다시 늘리지 마세요. 어간 상한(W19, 5회)에 붙은 것이 「드릴·흡인·환자·아직·나와·아래·해요·중이·약이·혈압·안」이니 새 오답에 쓰면 다시 세세요.
- 새 오답에 쓰면 안 되는 것: 흡인기를 끄거나 손에서 멀리 두는 말, 장비·약 확인을 빼거나 미루는 말, 약 이름·산소 농도·튜브 깊이를 바꾸는 말, 방향·순서를 뒤집는 말, 위기(15~20)에서 도움·카트·키트를 늦추거나 확인·기록·준비로 바꾸는 말, 머리맡을 떠나는 말, 간호사가 약·기도 계획·튜브 깊이·산소 설정·진단을 혼자 정하는 말, 환자(0·1)에게 잘못된 안심이나 지킬 수 없는 약속을 하는 말, 대화 상대를 그 사람 앞에서 3인칭으로 부르는 말, 출처를 모르는 새 임상 사실.
- 끝나면 `ko | 오답1 | 오답2`와 오답 전용 어간 빈도를 다시 보고, `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/or-induction-airway.yaml`로 위반 0건 `==> 통과`까지 고치세요. W18~W21 경고도 0이 목표입니다. 이어서 `cd ROOT/wip/icu-or-rest && python3 kpcheck.py or-induction-airway`가 63/63인지 확인하세요.
- 고치기 전과 후를 필드 단위로 비교해 바뀐 것 전부를 `_fixcheck_or-induction-airway.txt`에 출력하고, 목록의 항목과 하나씩 대조하세요. keyPhrase 63문장의 en·chunks 변경이 0인지도 이 스크립트로 확인하세요.

## 돌려줄 말 (한국어, 구조화)
- 반영한 항목 수(A·B 각각), 건너뛴 항목과 이유, 다음 단계로 넘긴 항목, changes 건수, 검사 결과 한 줄, kpcheck 결과
- 오답 둘 다 사실문인 문장 수, 정답 칸 분포(빈칸·swap·context·slider), 표지의 정답·오답 빈도, 길이 규칙 위반 수, 불리언과 `notes에` 찾기 결과
- **문장 en·ko가 바뀌어 v46 필드를 새로 쓴 30문장**의 `ko | 오답1 | 오답2 | decoy | blank`(검토 B를 거치지 않은 값이라 부르는 쪽이 다시 판정합니다)
- 분야 밖 빈칸을 다시 고른 칸 목록(옛 보기 → 새 보기)과 B 값을 둔 칸의 이유
- 출처를 확인하지 않은 사실문 오답 6.0·7.3·8.5·14.2·18.4가 각각 B 값 그대로인지, 새 값으로 바뀌었는지(독립 리뷰 범위를 정하는 데 씁니다)
- order에서 위 값과 다르게 넣은 줄, 이웃한 두 줄을 바꿔 읽어도 자연스러운 곳이 남았으면 그 자리
- B 사본과 다르게 넣은 그 밖의 값과 이유
