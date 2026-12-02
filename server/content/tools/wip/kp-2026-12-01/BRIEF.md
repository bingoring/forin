# kp-2026-12-01 — OR 묶음 9 keyPhrase 교체

2026-12-01 오너 결정: 검토 A 권고 **"추천대로"**(fix-*-A.md §9, 중재자 경유, 2026-12-02 전달).
바꿈 6문장(special-age 2·meds 4), 유지 나머지 전부, keyPhrase chunks 다시 자르기 39문장(special-age 20·meds 19), seed 바꿀 곳 없음.
14.0의 환자 이름은 예시대로 「Mr. Hayes」. special-age 16.1 「Succinylcholine is drawn up and ready.」 유지 결정은 or-induction-airway의 같은 문장에도 그대로 쓴다(README에 기록).

## 폴더
- `kp_common.py`: kp-2026-11-30b 사본이다. 머리말과 MARK만 묶음 9로 바꿨다.
- `or/base-<주제>.yaml`, `or/in-<주제>.json`, `or/changes-<주제>.yaml`: `wip/icu-or-rest/or/`의 Sonnet 수정 결과(special-age는 메인 손질 `_main_or-preop-special-age.py`까지)를 복사했다.
- 만들 것:
  - `or/kp_<주제>.py`: base를 읽어 `or/<주제>.yaml`을 쓰는 스크립트
  - `or/_verify_kp_<주제>.py`: 정본 keyPhrases를 메모리에서 바꿔 끼워 verify_one_theme를 돌리는 스크립트
  - `or/_diff_kp_<주제>.py`: base와 결과를 비교하는 스크립트
  - `merge/<주제>.yaml`: 정본에 합칠 결과(메인 세션이 둔다)
- 본보기는 `../kp-2026-11-30b/or/`의 kp_*.py, _verify_kp_*.py, _diff_kp_*.py다. **sys.path·TOOLS는 이 worktree의 tools 경로(`/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools`)로 바꾼다.** 본보기에는 묶음 8 worktree 경로(`charming-maxwell-cf577d`)가 들어 있다.
- 정본 `server/content/nurse/topics/or.yaml`의 keyPhrases는 메인 세션이 고친다. 에이전트는 바꿀 목록만 돌려준다.
- 수정 단계에서 문장·order·nuance·words가 이미 바뀌었다. **검토 A가 적은 옛 값이 아니라 지금 base의 값을 기준으로** 바꾼다(예: special-age w-positive는 헤드워드가 `positive pressure`로 바뀜, order 16은 검토 B가 다시 씀).

## or-preop-special-age (상황 16·17 persona: 마취과 의사)
en을 바꾸는 KP는 정확히 2개다.
- K1 16.0 `I'll apply positive pressure and jaw thrust now.` → `I'm ready to help with positive pressure and jaw thrust.`
  - chunks `["I'm ready", "to help", "with positive pressure", "and jaw thrust", "."]`
  - words `[w-ready, w-help, w-positive, w-jaw, w-thrust]`(w-positive의 헤드워드가 수정 단계에서 `positive pressure`로 바뀌어 w-pressure는 따로 태그하지 않는다 — 지금 16.0도 w-positive만 씀. 다섯 id 모두 은행에 있음, 2026-12-02 확인)
  - ko `양압 환기와 턱 밀어올리기를 도울 준비가 됐어요.`
  - 연쇄: positive pressure·jaw·thrust 카드의 example·exKo를 새 16.0으로. w-apply가 14.2에만 남으면 ko를 `적용되다`로 되돌린다(검토 A W18, changes에 word ko). 상황 16 nuance(slider·context·swap)의 example·보기·why에 옛 16.0이나 "간호사가 양압 환기를 적용한다"는 뜻이 남지 않게 한다. order 16(지금 base 값)이 새 16.0과 어긋나지 않는지 본다.
- K2 17.2 `I want anesthesia to weigh in on this plan.` → `I want the whole team to weigh in on this plan.`
  - chunks `["I want", "the whole team", "to weigh in", "on this plan", "."]`
  - words `[w-team, w-plan]`(w-anesthesia는 다른 상황에 남음, 은행에 w-team이 없으면 words에서 빼고 V2·V3를 확인)
  - ko `이 계획에 팀 전체의 의견을 듣고 싶어요.`
  - 연쇄: w-plan example·exKo, slider 17 example·exKo(지금 17.2를 쓰면), order 17(지금 줄 4 `What's your view on that plan?`은 그대로 둬도 됨 — 새 17.2와 어긋나는지만 본다).

KP chunks만 다시 자르는 문장(검토 A §9 그대로, 17.2는 K2로 해소):
- 1.1 `["I'll", "walk you through", "what to expect", "in the room", "."]`
- 2.0 `["I'm checking", "your skin", "for", "any fragile or bruised areas", "."]`
- 5.1 `["Clear liquids and solids", "have", "different cutoff times", "."]`
- 6.0 `["Let's", "go through", "each medication", "one at a time", "."]`
- 6.2 `["I'll flag", "any", "that could interact", "with anesthesia", "."]`
- 7.0 `["We", "can bring", "his favorite toy", "into the room", "."]`
- 7.1 `["You'll stay", "right beside him", "until he's asleep", "."]`
- 7.2 `["Let's make this", "feel like", "a calm, safe game", "for him", "."]`
- 10.1 `["We'll", "take steps", "to lower", "the risk of delirium", "."]`
- 10.2 `["Keeping", "your glasses and hearing aids", "nearby", "helps", "."]`
- 13.1 `["You'll take a nap", "and wake up", "when", "it's all done", "."]`
- 14.0 `["Thank you", "for telling me", "about", "your living will", "."]`
- 14.1 `["Let's make sure", "your wishes", "are", "on the record", "for today", "."]`
- 16.1 `["Succinylcholine", "is drawn up", "and ready", "."]`
- 16.2 `["I'm calling", "for backup", "and", "the difficult airway cart", "."]`
- 18.2 `["Let's hold", "induction", "until", "his volume improves", "."]`
- 19.1 `["I'm getting", "a fresh set of vitals", "and", "an EKG", "."]`
- 20.0 `["I'm raising", "the room and warmer temperature", "now", "."]`
- 20.1 `["Let's", "wrap her", "and use", "warmed fluids and gases", "."]`
- 먼저 지금 base의 en과 join_chunks가 같은지 본다(수정 단계에서 en이 바뀐 KP는 없다).

손대지 않는 것: 16.1 en(유지 — or-induction-airway도 같음), 1.0·7.1 en(보호자 동반), 13.0 en(no big needle), 15.0 en(proxy), 그 밖의 KP en 전부.

## or-preop-meds (상황 14 persona: 마취과 의사, 상황 19 persona: 집도의)
en을 바꾸는 KP는 정확히 4개다.
- K1 19.2 `I'm reporting this to anesthesia and the surgeon now.` → `I'm reporting this to anesthesia now as well.`
  - chunks `["I'm reporting this", "to anesthesia", "now", "as well", "."]`
  - words `[w-report, w-anesthesia]`(as well의 well은 w-well(잘)과 뜻이 달라 태그하지 않음)
  - ko `마취팀에도 지금 이걸 보고할게요.`
  - 연쇄: 상황 19에서 w-surgeon이 빠짐(은행에는 다른 상황에 남음, slider 19 words에 w-surgeon이 남아 있으면 뺀다 — V15). order 19 줄 4(지금 `Given that bleeding risk, I'm calling anesthesia now too.`)는 그대로 둬도 됨.
- K2 19.1 `That's too high to proceed safely today.` → `I'm worried that's too high to proceed safely today.`
  - chunks `["I'm worried", "that's too high", "to proceed safely", "today", "."]`
  - words `[w-worried, w-high, w-proceed, w-safely]`(은행에 w-worried가 없으면 지금 은행의 worry 계열 id로, 없으면 빼고 V3 확인)
  - ko `오늘 안전하게 진행하기에는 너무 높은 것 같아 걱정돼요.`
  - 연쇄: w-high example·exKo, 19.1 why(지금 값은 간호사 판정을 정당화 — '판단은 집도의에게 남기고 우려를 전한다'로), tag `판단 전달` → `우려 전달`, order 19 줄 2.
- K3 14.0 `The patient in bed 4 didn't hold his blood thinner as ordered.` → `Mr. Hayes in bed 4 didn't hold his blood thinner as ordered.`
  - chunks `["Mr. Hayes", "in bed 4", "didn't hold", "his blood thinner", "as ordered", "."]`
  - words 그대로 `[w-bed, w-hold, w-bloodthinner, w-order]`
  - ko `4번 침상 헤이스 씨가 지시대로 항응고제를 중단하지 않으셨어요.`
  - 연쇄: w-bed example·exKo, order 14 줄 1(지금 옛 14.0 그대로), context 14 장면, slider 14 cue, 14.0 why(이름과 침상을 함께 대 누구 이야기인지 밝힘). seed tagline `Heads up — bed 4 took…`는 상대(마취과 의사)의 말이라 그대로 둔다.
- K4 20.2 `We'll manage this — try not to worry.` → `We'll manage this — I know it's worrying.`
  - chunks `["We'll manage this", "— I know", "it's worrying", "."]`
  - words `[w-manage, w-worry]`
  - ko `저희가 처리할게요 — 걱정되시는 거 알아요.`
  - 연쇄: w-try가 이 문장뿐이면 은행에서 지움(changes에 word-remove, 상황 20 단어 수 V3 확인), w-manage example·exKo, order 20 줄 4가 옛 문장을 쓰면 맞춤.

KP chunks만 다시 자르는 문장(검토 A §9 그대로, 20.2는 K4로 해소):
- 2.0 `["Did you take", "any", "of your diabetes pills", "this morning", "?"]`
- 3.1 `["Did you", "take your usual dose", ", or", "a smaller one", "?"]`
- 3.2 `["Let's compare that", "with what", "your doctor", "asked you to do", "."]`
- 4.0 `["Do you take", "aspirin", "or", "any other blood-thinning pill", "?"]`
- 4.1 `["Is", "that", "a daily baby aspirin", "for your heart", "?"]`
- 5.0 `["I'm going to check", "your blood sugar", "before", "we go in", "."]`
- 5.1 `["You'll", "feel", "a quick little poke", "on your finger", "."]`
- 6.0 `["When did you", "take", "your last warfarin dose", "?"]`
- 6.2 `["When", "was", "your last injection", "?"]`
- 8.2 `["I'll flag this", "with the team", "before", "we proceed", "."]`
- 9.1 `["What's", "your current basal rate", "set to", "?"]`
- 10.1 `["What's", "your usual", "daily dose", "?"]`
- 14.1 `["He took", "a full dose", "about", "six hours ago", "."]`
- 15.2 `["I'll draw", "a stat coag panel", "and", "stay on it", "."]`
- 17.0 `["Her blood sugar", "is 38", "and", "she's not responding well", "."]`
- 17.2 `["I need", "another set of hands", "right now", "."]`
- 18.1 `["Stopping both antiplatelets", "raises", "the risk", "of stent thrombosis", "."]`
- 20.0 `["Let's look at", "your pump", "and your last blood sugar", "together", "."]`

손대지 않는 것: 2.2·5.2·15.1 en(유지), 그 밖의 KP en 전부. 12.2·5.2·4.0의 ko는 수정 단계에서 이미 고쳤다.

## 새 문장·다시 자른 문장의 v46 필드 기준(검토 B를 거치지 않으므로 메인 세션과 독립 리뷰가 다시 판정한다)
- blank: ko 없이도 정답이 하나여야 하고, 정답 칸은 base 자리에 둔다(주제의 정답 칸 분포 27·27·26·26을 지킨다). 빈칸 오답은 같은 분야에서 틀린 말로(동떨어진 말·관사로 걸러지는 말 ✕), 넣어 읽으면 위험한 지시가 되지 않게.
- decoy: chunks와 en에 없어야 하고, 새 chunks의 어느 자리에 끼워도 ko에 맞는 다른 문장이 되면 안 된다. chunks를 다시 자른 문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지 다시 본다. decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 않는다.
- distractorsKo
  - V20 길이 규칙을 지키고, 하나는 정답 길이 이하로 쓴다.
  - 확인·위기 문장은 '안전 우선, 하나는 같은 모양'을 따른다. 오답 어미는 정답과 같은 해요체 계열로(meds 검토 B가 `~답니다·~랍니다`를 없앰).
  - 정답 행동 대신 다른 일을 하는 오답, 호출·보고 대상을 바꾸는 오답, 확인 대상을 바꾸는 오답은 쓰지 않는다.
  - 대화 상대를 3인칭으로 부르지 않는다(상황 14·16·17은 마취과 의사, 19는 집도의). 간호사가 의사·마취과 몫(처치·진행 판정)을 하는 오답, 결과 보장 오답도 쓰지 않는다.
- 되풀이 상한: 오답에만 나오는 어간은 5회 이하. W18·W19에도 걸리지 않게 한다.
- 바뀌는 상황(special-age 16·17, meds 14·19·20)의 nuance와 order는 전부 읽는다. check()는 옛 문자열만 잡는다.

## 검증과 그 뒤 순서
1. kp 스크립트를 실행한다. check()가 통과해야 한다.
2. _verify_kp를 실행한다. 위반 0·경고 0이어야 하고, 바꿔 끼운 KP가 special-age 2/2·meds 4/4 잡혀야 한다.
3. kpcheck를 돌린다. 고친 in-json 기준으로 63/63이어야 한다.
4. base와 결과를 비교한다. KP en 변경은 정확히 6개(주제별 2·4)여야 하고, KP chunks 변경은 그 6개와 재절단 37문장(special-age 19·meds 18)뿐이어야 한다.
5. 메인 세션이 새 6문장의 blank·decoy·distractorsKo와 재절단 문장의 decoy를 직접 판정한다.
6. 정본 or.yaml에서 keyPhrases 6줄을 고친다(seed는 그대로).
7. 결과를 `merge/`에 둔다. 그다음 worktree의 tools에서 차례로 돌린다(메인 체크아웃 경로 금지).
   - `merge_dept_lessons.py or wip/kp-2026-12-01/merge --replace`
   - changes를 `changes/or/`로 복사한다. **kp-2026-12-01 산출물을 쓰고, icu-or-rest 사본은 쓰지 않는다.**
   - `go run ./cmd/gencontent`
   - `verify_lesson_content.py --dept or --baseline HEAD --changes changes/or`(정본 커밋 전)와 `--baseline origin/master`: 둘 다 위반 0이어야 한다.
   - `go test ./...`, 아이콘 테스트
8. README 묶음 9 기록(표 형식, 남은 OR 15주제, or-induction-airway로 넘길 결정)을 남긴다. 검토 B를 거치지 않은 값은 작성자와 다른 모델로 독립 리뷰한 뒤 PR #47을 결과 검토로 넘긴다.
