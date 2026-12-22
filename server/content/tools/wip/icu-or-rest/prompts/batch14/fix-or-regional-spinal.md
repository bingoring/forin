당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 수정 담당입니다. 지시서 `ROOT/pipeline/FIX.md`(맨 위 공통 절, "v46 보강 수정" 절, 맨 아래 "한 번에 저작 수정" 절)를 읽으세요. 기준은 `ROOT/lesson_author_brief.md`의 v45 두 절, v46 절, 결정 11 절, 수정 모드 절입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`)과 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더)에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-regional-spinal
- 같은 폴더에서 다른 에이전트가 동시에 다른 주제(or-induction-airway)를 고칩니다. 새로 만드는 파일 이름에는 반드시 `or-regional-spinal`을 넣고, 다른 주제의 파일과 주제 이름이 없는 공용 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 고칠 파일과 목록
- 고칠 파일: `or-regional-spinal.yaml`과 `changes-or-regional-spinal.yaml`. **고치기 전에 두 파일을 `or-regional-spinal.pre-fix.yaml`, `changes-or-regional-spinal.pre-fix.yaml`로 복사해 두고**, 스크립트 `fix_or-regional-spinal.py`가 pre-fix 파일을 읽어 결과를 쓰게 하세요(다시 돌려도 같은 결과가 나오게). 새 값은 데이터 파일 `fix_or-regional-spinal_data_N.yaml`에 나눠 씁니다. 저작 단계의 `add_*`·`_review*` 파일은 건드리지 마세요.
- YAML에서 `on`·`off`·`yes`·`no`·`true`·`false`·`null`처럼 불리언이나 빈 값으로 읽히는 낱말은 따옴표로 감싸세요. 다 고친 뒤 스크립트로 모든 목록 필드에 불리언이나 문자열 `True`·`False`·`None`이 남지 않았는지 찾으세요(`ok` 필드의 불리언은 정상입니다).
- 검토 목록 A: `fix-or-regional-spinal-A.md` — 단어 W1~W16(§3), 뉘앙스 N1~N16·context N20~N26·swap ko N30~N33과 정답 칸 섞기(§4), 문장 S1~S13과 order O4(§5-1. O1~O3·O5~O11은 아래 order 절을 따름), keyPhrase ko KO1~KO4·KO7(§5-2), §7 표, B에게 넘긴 것(§10). **§9-1-2가 앞 절보다 우선합니다.** KO5·KO6은 오너가 K13·K17을 받아 필요 없어졌고, S14는 유지입니다.
- 검토 목록 B: `fix-or-regional-spinal-B.md` — 159건(안전 100·정답 둘 29·기타 30). 번호 체계가 A와 다르니 상황 제목과 문장 en으로 위치를 맞추세요.
- 검토 B는 새 값을 모두 넣은 사본 `_reviewB_or-regional-spinal_after.yaml`(검사 통과)을 남겼습니다. B 목록의 값은 이 사본에서 가져옵니다. 다만 사본의 v46 값은 **옛 문장·옛 ko 기준**입니다. 아래 문장은 새 문장·새 ko에 맞춰 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)를 다시 쓰세요.

### en이 바뀌는 비keyPhrase 문장 11개
S1~S11(A §5-1 표): 1.4·3.3·7.4·8.4·9.4·10.3·17.4·19.3·20.3·20.4·2.4. en·chunks·words·ko는 표의 값 그대로 씁니다(V5·V8·V9·word_appears 확인을 마친 값).
- 2.4는 옛 문장에 「마취가 고르게 되도록」이라는 틀린 이유가 있었습니다. 새 why는 「양쪽을 비교해 마취가 고르게 됐는지 본다」는 뜻으로 씁니다.
- 9.4·20.4처럼 두 도막인 문장은 오답도 같은 모양을 목표로 합니다.

### ko만 바뀌는 문장 6개
0.2(KO1)·8.2(KO2)·11.1(KO3)·16.0(KO4)·1.1(KO7)·11.3(S12). B 사본의 오답 내용은 그대로 두고 틀과 말끝만 새 ko에 맞춥니다. 내용이 새 ko와 맞지 않을 때만 다시 쓰고 이유를 적으세요. 11.1·11.3이 해요체가 되니 합쇼체 오답도 해요체로 바꿉니다. keyPhrase의 en·chunks는 그대로입니다.

### chunks만 바뀌는 비keyPhrase 문장 7개
S13: 0.3·0.4·0.5·4.4·5.3·5.4·12.3. decoy를 새 조각 자리마다 넣어 다시 읽고, 어긋나거나 위험한 문장이 되면 decoy만 고칩니다. 빈칸 정답이 새 chunks와 어긋나지 않는지도 봅니다.

### 새 tagline 때문에 지금 고칠 것
- 15.0 오답2 「…팔에 힘이 빠지고 있어요」는 새 tagline 15가 먼저 하는 말입니다. 「블록 레벨이 너무 높아요 — 혈압도 떨어지고 있어요.」를 바탕으로 정답 ko의 틀에 맞춰 바꿉니다. 하강을 감추거나 덜 급하게 들리면 안 됩니다.
- slider 2 cue는 A §9-1-2 표의 값(`Patient: "I only start to feel the cold around my belly button — is that where it's supposed to be?" …`)으로 바꿉니다.
- slider 20 cue의 환자 말은 새 tagline 20 `I can still feel my legs — does that mean you'll put me all the way to sleep now?`로 바꿉니다.

### why에 넣을 것(A §10)
16.1·16.4 why는 「주입을 멈추자는 말과 지질 유제를 가져오는 일은 누구나 할 수 있고, 쓸지는 마취과가 정해요」로 맞춥니다. 11.1은 「걱정의 근거를 대는 말이에요」, 15.4는 「수액 속도는 마취과 지시를 따라요」를 넣습니다. 새 why에 「이 문장은 말투 연습으로만 익혀요」 같은 단서는 넣지 마세요.

### order — A와 B가 겹치는 장은 아래대로 합니다
B 사본의 order를 바탕으로 하고, 아래 줄만 다르게 넣습니다. **A의 order 줄 가운데 아래에 없는 것은 쓰지 않습니다.** B 값은 이웃한 두 줄을 바꿔 읽는 것까지 막은 값이라 되도록 그대로 둡니다. 바꾼 뒤에는 21장 모두 이웃한 두 줄을 바꿔 읽어도 자연스러운지 다시 읽고, note와 why를 새 줄에 맞추세요.
- 3: 줄 2는 A O4 값 `It's the monitor tracking your numbers — let me check them.` · 「모니터가 수치를 추적하는 소리예요 — 확인해 볼게요」.
- 2·9·16·19·20: 네 줄 모두 B 값. A의 O3·O7·O9·O10·O11은 쓰지 않습니다. 특히 20은 줄 4 `every one of them`이 줄 3의 질문을 받으므로 A의 줄 3을 넣으면 안 됩니다. 16 줄 1 ko는 KO4의 「근육 떨림」에 맞추고, 줄 4 ko의 「씰룩거림」도 「떨림」으로 맞춥니다.
- 17: 줄 3만 `I'll put pacing pads on in case she doesn't respond to the atropine.` · 「아트로핀에 반응이 없을 때를 대비해 페이싱 패드를 붙여 둘게요」로 바꿉니다. 줄 1·4는 B 값이고 줄 2는 다음 단계가 바꿉니다.
- 14: 줄 3은 `I'll check that spot against your consent and the site mark.` · 「그 자리를 동의서와 부위 표시에 대조해 볼게요」로 바꿉니다. 줄 1·4는 B 값이고 줄 2는 다음 단계가 바꿉니다.
- 0 줄 2·1 줄 1·7 줄 2(A의 O1·O2·O5)도 다음 단계가 바꿉니다. 지금은 B 값을 둡니다.

### 빈칸
- 빈칸 선택지 순서와 정답 칸 자리는 B 사본 그대로 둡니다(26·27·27·26). 새로 쓰는 빈칸도 옛 정답 칸 자리에 정답을 둡니다.
- **분야 밖 낱말을 줄입니다.** B가 안전을 먼저 택하느라 장면과 상관없는 낱말을 넣은 빈칸이 아래 표의 8곳입니다(예: 5.2 musically·sideways·upstairs). **8곳 모두 B가 안전 실패로 비운 자리입니다.** 브리프가 실패로 꼽는 「동떨어진 말」이라 보기만 보고 걸러집니다. 수술실에서 쓰는 낱말이지만 **그 자리에서는 분명히 틀린 말**로 다시 고르세요. 넣어 읽은 문장이 그럴듯한 다른 확인·보고·처치가 되면 안전 실패이고, 장면에서 맞거나 같은 뜻이면 정답 둘입니다(B 「판정 기준」의 빈칸 항목). 그런 낱말을 찾지 못한 칸은 B 값을 두고 이유를 한 줄 적으세요. 억지로 채우지 않아도 됩니다.
  - **B가 뺀 낱말과 같은 종류의 낱말도 다시 넣지 않습니다.** B는 넣어 읽었을 때 그럴듯한 다른 지시·보고·확인 대상이 되거나 정답과 뜻이 겹쳐서 뺐습니다. 칸마다의 이유는 B 목록의 그 문장 「빈칸」 줄에 있으니 먼저 읽으세요. 다른 기구, 다른 장기, 다른 감시 항목, 다른 약, 같은 처치의 다른 단계는 대개 같은 이유로 걸립니다.
  - B 값 가운데 이미 같은 분야이고 틀린 말인 것(예: 7.3 calcium·potassium)은 두고 동떨어진 낱말만 바꿔도 됩니다.

  | 문장 | 정답 | B가 뺀 낱말(다시 넣지 않음) | 지금 B 값 |
  |---|---|---|---|
  | 5.2 | together | alone · quietly · briefly | musically · sideways · upstairs |
  | 5.3 | ordered | stocked · delivered · billed | borrowed · painted · folded |
  | 10.1 | bladder | kidney · spine · lungs | pillow · slippers · blanket |
  | 11.2 | safe | short · usual · same | loud · cheap · funny |
  | 13.0 | breathing | temperature · expression · posture | paperwork · slippers · visitors |
  | 13.4 | closely | lightly · rarely · briefly | sideways · musically · backwards |
  | 15.4 | push | chart · weigh · label | spill · paint · smell |
  | 16.4 | prepare | label · seal | freeze · wrap · paint |
- 증상이나 약 이름이 들어가는 자리(2.0·2.3·6.0·8.0·8.3·9.0·11.0·15.0·18.0·19.0)는 다른 증상·다른 약이 거의 모두 그럴듯한 말이 되어 B가 일부러 뜻이 서지 않는 말을 골랐습니다. 그대로 둡니다.
- 같은 낱말은 주제 전체에서 3번까지만 씁니다(W18).

## 오너 결정 — 이번 단계에서 할 것과 넘길 것
오너가 결정 4~6을 「권고대로」 정했습니다(2026-12-22, `../prompts/batch14/owner-decisions.md`).
- **keyPhrase 문장의 en·chunks를 절대 바꾸지 마세요.** en 18문장(0.0·1.0·1.2·2.2·3.0·4.1·7.1·12.2·14.1·14.2·15.2·16.2·17.1·17.2·19.1·19.2·20.1·20.2) 교체, keyPhrase chunks 다시 자르기, tagline 13상황과 딸린 seed 교체는 다음 단계(Opus 교체, 다른 담당)가 그 연쇄와 함께 합니다.
- **넘기는 것(지금 건드리지 마세요):** 위 18문장의 v46 필드(B 사본 값을 그대로 넣음)와 ko, 그 문장을 example로 쓰는 단어의 example·exKo(A §10 「단어 example 옮기기」 가운데 K에 딸린 것), order 0 줄 2·1 줄 1·7 줄 2·14 줄 2·17 줄 2, N14(swap 7 words의 `w-give`), keyPhrase chunks(A §9-3). 돌려줄 말에 「넘긴 것」으로 적으세요.
- A §9-2의 「유지할 때 고칠 것」 표는 오너가 K를 모두 받아 쓰지 않습니다.
- 뉘앙스는 모두 지금 고칩니다. N9·N10·N12·N13은 오너가 K를 받는 것을 전제로 쓴 값이라 그대로 넣으면 됩니다. N15의 example은 바뀌지 않는 문장만 쓰는지 확인하고, 15.1·16.0·17.3·19.4·20.0의 지금(또는 KO4 뒤) ko를 exKo로 넣습니다.
- **새 tagline(결정 5)은 이미 정해졌으니, 새로 쓰는 오답·빈칸·order 줄이 이것과 맞아야 합니다.** 상대가 tagline에서 말한 상황을 학습자가 되풀이하지 않고, 상대가 이미 말한 것을 오답이 말해 정답이 둘이 되지 않게 하세요.
  - 2(환자) `They said you'd check how numb I am — what do I need to do?`
  - 5 `Here's the local for the spinal — can you check it with me?`
  - 6(환자) `My chest feels a little tight — is that supposed to happen?`
  - 7 `We're laying her back now — tell me how her numbers look.`
  - 9(환자) `Whoa, a weird feeling just went down my leg — is that normal?`
  - 11 `I'm about to start her spinal — can you go over her meds with me?`
  - 14(환자) `Is this where you double-check everything before the block?`
  - 15 `She says her arms feel weak now — what are you seeing?`
  - 16 `I'm still injecting — how's she doing on your side?`
  - 17 `The spinal's in — how's her heart rate doing?`
  - 18(환자) `My legs feel weak, and now my back really hurts.`
  - 19 `Something's wrong — he just stopped answering me!`
  - 20(환자) `I can still feel my legs — does that mean you'll put me all the way to sleep now?`
  - 나머지 상황의 tagline은 `in-or-regional-spinal.json`에 있는 그대로입니다.

## 할 일
- 우선순위: 안전(B의 안전 항목, A S2·S5·S6·N9·N12·O4) → 사실·범위(S1·S3·S4·S9) → KP와 반대로 가르치는 카드 → 남자 환자를 she/her로 부른 곳(N4·N6·N21)과 답을 말하는 라벨(N20) → 정답 둘 → 나머지 전부. 틀렸다고 판단한 항목만 이유를 적고 건너뛰세요.
- A와 B가 같은 자리에 다른 값을 냈으면 안전한 쪽을 고르고, 그다음 v46 필드는 B, 단어·뉘앙스는 A를 따릅니다.
- slider·swap·context 정답 칸은 A §4-1 「정답 칸 섞기」의 결과 문자열과 정확히 같아야 합니다. swap은 options 순서만, context는 scenes 순서만 바꿉니다.
- 문장 en·ko를 바꾸면 그 문장을 example로 쓰는 단어의 example·exKo도 맞추고 `changes-or-regional-spinal.yaml`에 적으세요. 단어나 태그를 바꾸면 상황마다 서로 다른 단어 8개(V3)와 뉘앙스 word가 문장에 있는지(V15)를 확인하세요.
- decoy는 "청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되는가"로 보고, 위험한 지시·확인 대상 바꾸기·지연이 되는 조립도 피하세요. 장면과 동떨어진 decoy는 OR 전 주제 일괄 정비로 넘기니 그대로 둡니다.
- 확인·위기 문장의 오답은 2026-11-24 결정 "안전 우선, 하나는 같은 모양 목표"를 따릅니다. B가 오답 둘 다 사실문으로 남긴 문장(6.2·9.2)은 그대로 둡니다. 새로 쓰는 오답은 정답과 같은 문형·어미·비슷한 길이로 쓰고, 오답 둘 중 하나는 정답 길이 이하로 씁니다. B가 없앤 표지(「먼저」 오답 0, 관형절 「~할 X를」 0, 「~게/~도록」 1)를 다시 늘리지 마세요. 오답에만 나오는 어간은 5회까지이고(W19), 「확인」이 이미 상한입니다.
- 새 오답에 쓰면 안 되는 것: 증상 호소에 알리기를 빼거나 다시 재 보기로 바꾸는 말, 바늘이 들어간 환자 곁을 떠나는 말, 확인 대상·확인 방식을 바꾸는 말, 부위·좌우·약·방향을 바꾸는 말, 위기(15~19)에서 처치·도움·장비를 늦추거나 확인·기록·역할 나누기로 바꾸는 말, 간호사가 블록 레벨·추가 마취·승압제·아트로핀·지질 유제·항경련제·전신마취 전환을 혼자 정하는 말, 환자에게 확인 전 안심이나 지킬 수 없는 약속을 하는 말, 노인을 아이 대하듯 하는 말, 대화 상대를 그 사람 앞에서 3인칭으로 부르는 말, 출처를 모르는 새 임상 사실. 환자에게 말할 때 마취과 의사를 3인칭으로 부르는 것은 괜찮습니다.
- 끝나면 `ko | 오답1 | 오답2`와 오답 전용 어간 빈도를 다시 보고, `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/or-regional-spinal.yaml`로 위반 0건 `==> 통과`까지 고치세요. W18~W21 경고도 0이 목표입니다. 이어서 `cd ROOT/wip/icu-or-rest && python3 kpcheck.py or-regional-spinal`이 63/63인지 확인하세요.
- 고치기 전과 후를 필드 단위로 비교해 바뀐 것 전부를 `_fixcheck_or-regional-spinal.txt`에 출력하고, 목록의 항목과 하나씩 대조하세요. keyPhrase 63문장의 en·chunks 변경이 0인지도 이 스크립트로 확인하세요.

## 돌려줄 말 (한국어, 구조화)
- 반영한 항목 수(A·B 각각), 건너뛴 항목과 이유, 다음 단계로 넘긴 항목, changes 건수, 검사 결과 한 줄, kpcheck 결과
- 오답 둘 다 사실문인 문장 수, 정답 칸 분포(빈칸·swap·context·slider), 표지의 정답·오답 빈도, 길이 규칙 위반 수, 불리언 찾기 결과, she/her로 남은 남자 환자 0 확인
- **문장 en·ko가 바뀌어 v46 필드를 새로 쓴 17문장**과 15.0의 `ko | 오답1 | 오답2 | decoy | blank`(검토 B를 거치지 않은 값이라 부르는 쪽이 다시 판정합니다)
- 분야 밖 빈칸을 다시 고른 칸 목록(옛 보기 → 새 보기)과 B 값을 둔 칸의 이유, chunks가 바뀌어 decoy를 고친 문장
- 출처를 확인하지 않은 사실문 오답 2.2·6.2·9.2·9.4·10.3·11.3·12.3·12.4가 각각 B 값 그대로인지, 새 값으로 바뀌었는지(독립 리뷰 범위를 정하는 데 씁니다)
- order에서 위 값과 다르게 넣은 줄, 이웃한 두 줄을 바꿔 읽어도 자연스러운 곳이 남았으면 그 자리
- B 사본과 다르게 넣은 그 밖의 값과 이유
