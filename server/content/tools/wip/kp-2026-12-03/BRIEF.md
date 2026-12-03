# kp-2026-12-03 — OR 묶음 10 keyPhrase·seed 교체

2026-12-03 오너 결정: 요청서 `../icu-or-rest/prompts/batch10/owner-decisions.md`(0ddaa96)의 권고 전부 **「추천대로」**(중재자 경유).
근거와 대안 원문: `../icu-or-rest/or/fix-or-sterile-field-A.md` §9, `../icu-or-rest/or/fix-or-scrub-gowning-A.md` §9.
seed 기준(DECISIONS 초안, 중재자가 붙임): tagline이 학습자 대사와 겹치면 keyPhrase는 두고 seed의 역할·persona를 고친다.

## 폴더
- `kp_common.py`: kp-2026-12-01 사본이다. 머리말과 MARK만 묶음 10으로 바꿨다.
- `or/base-<주제>.yaml`, `or/in-<주제>.json`, `or/changes-<주제>.yaml`: `wip/icu-or-rest/or/`의 Sonnet 수정 결과를 복사한다.
- 만들 것:
  - `or/kp_<주제>.py`: base를 읽어 `or/<주제>.yaml`을 쓰는 스크립트
  - `or/_verify_kp_<주제>.py`: 정본 keyPhrases와 seed를 메모리에서 바꿔 끼워 verify_one_theme를 돌리는 스크립트
  - `or/_diff_kp_<주제>.py`: base와 결과를 비교하는 스크립트
  - `merge/<주제>.yaml`: 정본에 합칠 결과(메인 세션이 둔다)
- 본보기는 `../kp-2026-12-01/or/`의 kp_*.py, _verify_kp_*.py, _diff_kp_*.py다. **TOOLS와 sys.path는 이 worktree의 tools 경로(`/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools`)로 바꾼다.** 본보기에는 묶음 9 worktree 경로(`2-9-or-batch9-10c051`)가 들어 있다.
- 정본 `server/content/nurse/topics/or.yaml`의 keyPhrases·persona·tagline·brief·goals는 메인 세션이 고친다. 에이전트는 lesson 파일(`or/<주제>.yaml`)과 `or/in-<주제>.json`만 고치고, 정본에 바꿀 목록을 돌려준다.
- 수정 단계에서 문장·order·nuance·words가 이미 바뀌었다. **검토 A가 적은 옛 값이 아니라 지금 base의 값을 기준으로** 바꾼다.

## or-sterile-field

keyPhrase en은 바꾸지 않는다(63문장 모두 유지).

keyPhrase chunks만 다시 자르는 문장(검토 A §9 그대로). 먼저 지금 base의 en과 join_chunks가 같은지 본다.
- 6.0 `["There's a wet spot", "— that's", "strike-through contamination", "."]`
- 10.0 `["Please step back", "from", "the sterile field", "."]`
- 13.1 `["Don't pick it", "back up", "onto", "the sterile area", "."]`
- 15.0 `["We have", "a major break", "in", "the sterile field", "."]`
- 17.0 `["Can we", "immediate-use steam sterilize", "this one", "?"]`
- 19.1 `["Give me", "a second", "to keep", "this field sterile", "."]`
- 19.2 `["Rushing now", "risks", "a serious infection", "later", "."]`
- 2.0 `["I'll peel", "the pack open", "away", "from the field", "."]`
- 5.1 `["Cap, mask,", "sterile gown,", "gloves,", "and a full-body drape", "."]`
- 5.0 `["We need", "maximal", "sterile barrier precautions", "for this line", "."]`(어느 쪽으로 잘라도 구가 끊김 — 이 안을 쓴다)
- 18.1 `["I", "need you", "to step back", "out of the sterile zone", "."]`(같음)

seed(메인 세션이 정본에서 고침, 에이전트는 lesson이 새 seed와 맞는지 본다):
- 상황 17 tagline: `We need this instrument back fast — can we use immediate-use steam sterilization, or do we open a new set?`
- persona(`name`은 그대로):
  - 0 Rachel Kim: sub `소독간호사` → `순회간호사`
  - 4 Thomas Reyes: sub `소독간호사` → `순회간호사`, personality `꼼꼼히 확인한다`, speakingStyle `배치를 묻고 확인한다`(지금 값은 배치를 하는 학습자를 묘사)
  - 2 Diane Foster: sub `순회간호사` → `소독간호사`, speakingStyle `짧게 확인하며 받는다`
  - 11 Sandra Ruiz: sub `순회간호사` → `소독간호사`, speakingStyle `지적을 받으면 바로 따른다`
  - 12 Derek Hansen: sub `순회간호사` → `소독간호사`, personality `필드를 지키는 데 예민하다`, speakingStyle `필드 상태를 짧게 알린다`
  - 10 Brian Walsh: sub `순회간호사` → `견학자`(평상복 차림 방문자), personality `호기심이 많다`, speakingStyle `가까이 와서 묻는다`
- 에이전트 확인: 상황 0·2·4·10·11·12·17의 nuance(context 장면의 who·en, swap who·note, slider cue·why), order 줄·why, 문장 why·오답을 **모두 읽고**, 바뀐 상대를 그 사람 앞에서 3인칭으로 부르거나 역할을 거꾸로 말하는 곳을 고친다(lesson 파일만).
- 유지 조건 확인: 2.1 why 끝에 「무겁거나 날카로운 것은 떨어뜨리지 말고 소독간호사에게 직접 건네요.」가 있는지(수정 단계에서 넣음).

## or-scrub-gowning

en을 바꾸는 keyPhrase는 정확히 7개다(검토 A §9-2). 대안 chunks는 검토자가 V5·V8·V9 함수로 확인했다.
- K1 17.1 `Sharps injury, I'm bleeding it out under water now.` → `Sharps injury, I'm washing it with soap and water now.`
  - chunks `["Sharps injury,", "I'm washing it", "with soap and water", "now", "."]` · words `[w-injury]`(은행에 w-wash·w-soap·w-water가 있으면 태그) · ko `날카로운 물품에 다쳤어요, 지금 비누와 물로 씻고 있어요.`
  - 연쇄: 수정 단계에서 17.4(S1)를 이미 「wash it with soap and water」로 바꿨다면 w-bleed가 어느 문장에도 남지 않는다 → word-remove(V3 확인). order 17 줄 1을 새 17.1에 맞춤.
- K2 6.2 `Open me a new glove and I'll reglove closed.` → `Open me a new glove so someone sterile can glove me.`
  - chunks `["Open me", "a new glove", "so someone sterile", "can glove me", "."]` · words `[w-open, w-glove, w-someone, w-sterile]`(은행에 없는 id는 빼고 V2·V3 확인) · ko `새 장갑을 열어 주세요, 멸균 상태인 사람이 끼워 줄 수 있게요.`
  - 연쇄: w-reglove 예문을 6.3으로(exKo `제가 장갑을 다시 낄 때까지 필드를 만지지 마세요.`), order 6 줄 2.
- K3 13.2 `I'll open a fresh pair and you reglove closed.` → `I'll open a fresh pair, and someone sterile can glove you.`
  - chunks `["I'll open", "a fresh pair,", "and someone sterile", "can glove you", "."]` · words `[w-open, w-fresh, w-pair, w-someone, w-sterile, w-glove]` · ko `새 장갑을 열어 드릴 테니 멸균 상태인 사람이 끼워 줄 거예요.`
  - 연쇄: order 13 줄 3.
- K4 12.2 `Cover it, or you may need to sit this case out.` → `With an open cut, you may need to sit this case out.`
  - chunks `["With an open cut,", "you may need", "to sit", "this case out", "."]` · words `[w-cut, w-may, w-need, w-sit, w-case, w-out]` · ko `손에 열린 상처가 있으면 이번 케이스는 빠지셔야 할 수도 있어요.`
  - 연쇄: w-may·w-sit 예문 exKo. 12.4·order 12는 수정 단계 값을 보고 새 12.2와 어긋나지 않는지 본다.
- K5 17.3 `Page occupational health and pull the source labs.` → `Page occupational health about testing the source patient.`
  - chunks `["Page occupational health", "about testing", "the source patient", "."]` · words `[w-page, w-occupational, w-health, w-source]` · ko `노출원 환자 검사 건으로 산업보건팀을 호출해 주세요.`
  - 연쇄: order 17 줄 3 → `They'll arrange testing for the source patient.`(ko `노출원 환자 검사는 그쪽에서 진행할 거예요`), order why의 「공여 환자 검사 결과를 준비하고」 → 「노출원 환자 검사는 산업보건팀에 맡기고」. seed goals 17은 메인 세션이 고친다.
- K6 15.2 `Step back from the wound while I change.` → `I'll step back from the wound while I change.`
  - chunks `["I'll", "step back", "from the wound", "while I change", "."]` · words `[w-step, w-back, w-wound, w-change]` · ko `교체하는 동안 저는 상처에서 물러서 있을게요.`
  - 연쇄: w-wound 예문 exKo, order 15 줄 2(같은 문장)·줄 3 `Okay, I'm regloved, so I'm coming back in.`(ko `다시 꼈으니 다시 들어갈게요`), order why 「물러서게 하고」 → 「물러나 있고」.
- K7 19.3 `I'm gloved, hand me the blade.` → `I'm gloved, ready to pass the blade.`
  - chunks `["I'm gloved,", "ready to pass", "the blade", "."]` · words `[w-glove, w-blade]` · ko `장갑 다 꼈어요, 메스를 건넬 준비 됐어요.`
  - 연쇄: w-blade 예문 exKo, order 19 줄 3 `I'm gloved, so I'm ready to pass the blade.`(ko `장갑을 다 꼈으니 메스를 건넬 준비가 됐어요`), order why 「메스날을 달라고 하고」 → 「메스를 건넬 준비가 됐다고 하고」.

keyPhrase chunks만 다시 자르는 문장(검토 A §9-3, 12.2는 K4로 해소, 14.2는 en을 바꾸지 않는 한 고칠 수 없어 그대로):
- 1.1 `["Hold the gown", "by", "the inside shoulder seams", "only", "."]`
- 2.2 `["Grab the glove", "through", "the gown sleeve", "."]`
- 5.3 `["Now stretch", "the cuff", "over my gown sleeve", "."]`
- 8.1 `["My cuff", "touched", "a non-sterile edge", "."]`
- 8.3 `["I'll need", "a sterile sleeve cover", "or", "a regown", "."]`
- 13.3 `["Let's set", "a reminder", "for", "the next glove change", "."]`
- 15.3 `["We need", "to document", "this glove breach", "."]`
- 16.2 `["We need", "source patient labs", "and", "the exposure form", "."]`
- 17.2 `["That needle", "was", "in the surgical field", "."]`
- 6.3 `["Don't touch", "the field", "until", "I'm regloved", "."]`
- 7.2 `["There's no shortcut,", "I have to", "restart", "the scrub", "."]`
- 12.3 `["Let's check policy", "before", "you scrub in", "."]`

손대지 않는 것: 16.2 en(유지 — ko는 수정 단계에서 고침), 9.2·7.2·3.1·8.3·4.3·11.3·15.3·18.3·13.1·14.1·10.1·11.2의 en, 그 밖의 keyPhrase en 전부. 지금 tagline과 같은 문자열인 X.0 문장도 학습자의 말이므로 그대로 둔다.

seed(메인 세션이 정본에서 고침, 값은 검토 A §9-1). 에이전트는 lesson이 새 seed와 맞는지 본다.
- (가) 학습자 역할을 뒤집음: 1·2·3·5·12 — persona.sub·speakingStyle(12는 mood도)·tagline·brief·goals를 §9-1 값으로. 상황 5 제목은 중재자 답에 따른다(유지 권고).
- (나) tagline을 상대의 말로: 0·4·11·20은 tagline만, 6·7·15·16·17·19는 persona.sub·personality·mood·speakingStyle도 §9-1 값으로.
- 9 goals와 brief를 「이중 장갑 기본」으로(§9-1 끝), 17 goals 2를 「오염 경위를 보고하고 후속 검사는 산업보건팀에 연결한다」로(K5).
- 14 tagline: 수정 단계의 S2로 14.0 en이 `This gown's too small to wrap fully, so let's regown before we go any further.`로 바뀐다. 지금 tagline은 옛 14.0과 같은 문자열이라 「가운 등이 멸균」이라는 사실 오류가 남으므로, tagline도 새 14.0과 같은 문자열로 바꾼다(검토 A §5 S2, 결정 2와 별개의 사실 고침). 6·15는 S3으로 X.0 en이 바뀌지만 tagline은 (나)의 새 값을 쓴다.
- 에이전트 확인: seed가 바뀌는 15상황과 9의 nuance(context who·en, swap who·note, slider cue·why), order 줄·why, 문장 why·오답을 **모두 읽고**, 새 역할과 거꾸로 말하는 곳(예: 학습자가 장갑을 받는 쪽인데 why가 「끼워 주는 사람으로서」라고 함)이나 상대를 그 사람 앞에서 3인칭으로 부르는 곳을 고친다(lesson 파일만). 고친 곳은 모두 돌려줄 말에 적는다.

## 새 문장·다시 자른 문장의 v46 필드 기준(검토 B를 거치지 않으므로 메인 세션과 독립 리뷰가 다시 판정한다)
- blank: ko 없이도 정답이 하나여야 하고, 정답 칸은 base 자리에 둔다(주제의 빈칸 정답 칸 분포를 지킨다). 빈칸 오답은 같은 분야에서 틀린 말로(동떨어진 말·관사로 걸러지는 말 ✕), 넣어 읽으면 위험한 지시가 되지 않게.
- decoy: chunks와 en에 없어야 하고, 새 chunks의 어느 자리에 끼워도 ko에 맞는 다른 문장이 되면 안 된다. chunks를 다시 자른 문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지 다시 본다. decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 않는다.
- distractorsKo
  - V20 길이 규칙을 지키고, 하나는 정답 길이 이하로 쓴다.
  - 확인·위기 문장은 '안전 우선, 하나는 같은 모양'을 따른다. 오답 어미는 정답과 같은 해요체 계열로, 오답에만 나오는 어미·표지(`~답니다`·`~려고`·`~한 뒤`)를 만들지 않는다.
  - 노출 처치(17.1)는 씻기를 늦추거나 다른 처치로 바꾸는 오답, 짜내기를 정답처럼 읽히게 하는 오답을 쓰지 않는다. 장갑 교체(6.2·13.2)는 바꾸기를 미루는 오답, 멸균 아닌 사람이 끼워 주는 오답을 쓰지 않는다. 노출원 검사(17.3)는 간호사가 검사를 정하거나 꺼내는 오답을 쓰지 않는다.
  - 호출·보고 대상, 확인 대상을 바꾸는 오답은 쓰지 않는다. 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않는다(새 persona 기준).
- 되풀이 상한: 오답에만 나오는 어간은 5회 이하. W18·W19에도 걸리지 않게 한다.
- 바뀌는 상황의 nuance와 order는 전부 읽는다. check()는 옛 문자열만 잡는다.

## 검증과 그 뒤 순서
1. kp 스크립트를 실행한다. check()가 통과해야 한다.
2. _verify_kp를 실행한다. 위반 0·경고 0이어야 하고, 바꿔 끼운 KP가 sterile-field 0/0·scrub-gowning 7/7 잡혀야 한다.
3. kpcheck를 돌린다. 고친 in-json 기준으로 63/63이어야 한다.
4. base와 결과를 비교한다. KP en 변경은 정확히 7개(scrub-gowning)여야 하고, KP chunks 변경은 그 7개와 재절단 23문장(sterile-field 11·scrub-gowning 12)뿐이어야 한다.
5. 메인 세션이 새 7문장의 blank·decoy·distractorsKo와 재절단 문장의 decoy를 직접 판정한다.
6. 정본 or.yaml에서 keyPhrases 7줄과 seed(위 목록)를 고친다.
7. 결과를 `merge/`에 둔다. 그다음 worktree의 tools에서 차례로 돌린다(메인 체크아웃 경로 금지).
   - `merge_dept_lessons.py or wip/kp-2026-12-03/merge --replace`
   - changes를 `changes/or/`로 복사한다. **kp-2026-12-03 산출물을 쓰고, icu-or-rest 사본은 쓰지 않는다.**
   - `go run ./cmd/gencontent`(롤플레이 시나리오 `scenarios/gen-or.yaml`의 persona·tagline도 다시 만들어짐 — diff로 확인)
   - `verify_lesson_content.py --dept or --baseline HEAD --changes changes/or`(정본 커밋 전)와 `--baseline origin/master`: 둘 다 위반 0이어야 한다.
   - `go test ./...`, 아이콘 테스트
8. README 묶음 10 기록(표 형식, 남은 OR 13주제)을 남긴다. 검토 B를 거치지 않은 값과 **seed가 바뀐 상황의 문장·order 전부**를 작성자와 다른 모델로 독립 리뷰한 뒤 PR #48을 결과 검토로 넘긴다.
