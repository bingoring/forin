# kp-2026-12-04 — OR 묶음 11 keyPhrase·seed 교체

2026-12-04 오너 결정: 요청서 `../icu-or-rest/prompts/batch11/owner-decisions.md`(a662cb5a)의 권고 전부 **「권고대로」**(중재자 경유).
근거와 대안 원문: `../icu-or-rest/or/fix-or-latex-allergy-A.md` §9, `../icu-or-rest/or/fix-or-surgical-fire-A.md` §9.
seed 기준: DECISIONS 2026-12-03(tagline이 학습자 대사와 겹치면 keyPhrase는 두고 seed를 고친다)·2026-12-04(persona만 바꾸는 상황도 tagline을 새 상대가 할 수 있는 말로).

## 폴더
- `kp_common.py`: kp-2026-12-03 사본이다. 머리말과 MARK만 묶음 11로 바꿨다.
- `_apply_canon.py`: kp-2026-12-03 사본이다. THEMES와 머리말만 묶음 11로 바꿨다. 메인 세션이 정본에 keyPhrase(`kp`)와 seed(`seed`)를 적용할 때 쓴다.
- `or/base-<주제>.yaml`, `or/in-<주제>.json`, `or/changes-<주제>.yaml`: `wip/icu-or-rest/or/`의 Sonnet 수정 결과를 복사한다.
- 만들 것:
  - `or/kp_<주제>.py`: base를 읽어 `or/<주제>.yaml`을 쓰는 스크립트
  - `or/_verify_kp_<주제>.py`: 정본 keyPhrases와 seed를 메모리에서 바꿔 끼워 verify_one_theme를 돌리는 스크립트
  - `or/_diff_kp_<주제>.py`: base와 결과를 비교하는 스크립트
  - `or/seed-<주제>.yaml`: 메인 세션이 정본에 적용할 seed 변경 목록(situation·field·old·new)
  - `merge/<주제>.yaml`: 정본에 합칠 결과(메인 세션이 둔다)
- 본보기는 `../kp-2026-12-03/or/`의 `kp_or-scrub-gowning.py`·`_verify_kp_or-scrub-gowning.py`·`_diff_kp_or-scrub-gowning.py`(keyPhrase en과 seed를 함께 바꾼 주제)와 `kp_or-sterile-field.py`(seed 맞춤)다. **TOOLS와 sys.path는 이 worktree의 tools 경로(`/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools`)로 바꾼다.** 본보기에는 묶음 10 worktree 경로(`2-9-or-batch10-ff4f44`)가 들어 있다.
- 정본 `server/content/nurse/topics/or.yaml`의 keyPhrases·persona·tagline·brief·goals는 메인 세션이 고친다. 에이전트는 lesson 파일(`or/<주제>.yaml`)과 `or/in-<주제>.json`만 고치고, 정본에 바꿀 목록(seed 파일)을 돌려준다.
- 수정 단계에서 문장·order·nuance·words가 이미 바뀌었다. **검토 A가 적은 옛 값이 아니라 지금 base의 값을 기준으로** 바꾼다.

## or-latex-allergy

en을 바꾸는 keyPhrase는 정확히 4개다(검토 A §9-2). 대안 chunks는 검토자가 V5·V8·V9 함수로 확인했다.
- K1 10.1 `Let's use a latex-free vial or remove the stopper.` → `Let's use a latex-free vial or check with pharmacy.`
  - chunks `["Let's use", "a latex-free vial", "or check", "with pharmacy", "."]` · words `[w-use, w-latex, w-free, w-vial, w-check]`(은행에 없는 id는 빼고 V2·V3 확인) · ko `라텍스 프리 약병을 쓰거나 약제부에 확인합시다.`
  - 연쇄: w-remove의 example이 10.1이면 15.2 `Removing all latex from the field now.`(exKo `지금 필드에서 라텍스를 전부 제거하고 있어요.`)로 옮긴다. w-stopper는 10.0·10.3에 남는다. order 10 줄 2는 그대로 맞는다. 수정 단계에서 10.5가 `This vial is latex-free, so I'll add it to the bag.`로 바뀌었으니 새 10.1과 겹치지 않는지 본다.
- K2 19.1 `Increasing oxygen to one hundred percent.` → `Should we increase oxygen to one hundred percent?`
  - chunks `["Should we increase", "oxygen", "to one hundred percent", "?"]` · words `[w-increase, w-oxygen, w-percent]` · ko `산소를 백 퍼센트로 올릴까요?`
  - 연쇄: w-increase·w-oxygen·w-percent의 example이 19.1이면 exKo를 새 ko로. seed goals 19 둘째 줄 `기관지 확장제와 산소를 신속히 준비한다` → `기관지 확장제를 준비하고 산소는 마취과와 확인한다`.
- K3 19.2 `Epinephrine is standing by if she worsens.` → `Epinephrine is standing by — do you want it now?`
  - chunks `["Epinephrine", "is standing by", "— do you want it", "now", "?"]` · words `[w-epinephrine, w-stand]` · ko `에피네프린 대기시켜 뒀어요 — 지금 쓰시겠어요?`
  - 연쇄: w-stand exKo. **w-worsen은 어느 문장에도 남지 않으면 word-remove**(V3 확인). swap 19(검토 A N1): answer `Epinephrine is standing by — do you want it now?` · 그 note `준비됐다는 사실과 함께 지금 쓸지 물어, 결정은 마취과 의사에게 남긴다.` · words `['w-epinephrine','w-stand']` · ko `에피네프린 대기시켜 뒀어요 — 지금 쓰시겠어요?` · why `투여할지, 언제 쓸지는 마취과 의사가 정해요. 간호사는 바로 쓸 수 있게 준비해 두고 지금 쓸지 물어요.`(오답 둘과 before는 지금 base 값을 보고 새 정답과 어긋나지 않으면 둔다). order 19 줄 4 → `Epinephrine is standing by too — do you want it now?`(ko `에피네프린도 대기시켜 뒀어요 — 지금 쓰시겠어요?`), order why의 `악화에 대비해 에피네프린을 대기시켜요` → `에피네프린도 준비됐다며 지금 쓸지 물어요`(지금 base 값 기준).
- K4 16.1 `Hold any new medications while we investigate.` → `Should we hold any new medications while we investigate?`
  - chunks `["Should we hold", "any new medications", "while", "we investigate", "?"]` · words `[w-hold, w-medication, w-investigate]` · ko `조사하는 동안 새 약물은 보류할까요?`
  - 연쇄: w-hold·w-investigate exKo, order 16 줄 3(같은 문장과 ko). 16.5 `I'm holding the medications…`는 이 질문에 마취과 의사가 동의한 뒤의 수행 보고로 읽혀 en을 둔다.

keyPhrase chunks만 다시 자르는 문장(검토 A §9-3, 15문장과 (약) 4문장). 먼저 지금 base의 en과 join_chunks가 같은지 본다.
- 0.4 `["I'll flag", "your chart", "as a latex allergy", "."]`
- 1.0 `["Let's stock", "only latex-free supplies", "in here", "."]`
- 1.3 `["Everyone entering", "needs to know", "it's", "a latex case", "."]`
- 2.0 `["These are", "nitrile,", "latex-free gloves", "."]`
- 3.1 `["This tourniquet", "is latex", "— let's swap it out", "."]`
- 5.2 `["This", "is", "an extra step", "to keep you safe", "."]`
- 6.2 `["This helps us", "gauge", "your latex allergy risk", "."]`
- 12.2 `["No powdered latex gloves", "anywhere near", "this case", "."]`
- 13.0 `["Yes,", "spina bifida", "raises", "her latex allergy risk", "."]`
- 13.2 `["We're taking", "every precaution", "to keep her safe", "."]`
- 16.0 `["Let's check", "what latex", "she may have contacted", "."]`
- 16.2 `["I'll pull", "all latex items", "off the field", "."]`
- 17.1 `["Everyone", "re-glove", "with latex-free gloves", "."]`
- 18.1 `["Fluids", "are wide open", "through the large-bore line", "."]`
- 20.2 `["Keep watching her", "for", "any recurrence", "."]`
- (약) 4.0 `["The latex allergy sign", "goes", "on the door", "."]`
- (약) 15.0 `["Epinephrine", "is drawn up", "and ready", "."]`
- (약) 17.2 `["Wipe down", "anything", "that touched latex", "."]`
- (약) 5.1 `["The room", "is", "cleanest", "at the start of the day", "."]`

손대지 않는 것: 15.0 en(유지, Succinylcholine 전례), 18.0·15.1·18.1·18.2·12.0~12.2·5.0~5.2·10.0·10.2·0.2·8.2·13.0~13.2·6.0~6.2·14.0~14.2·17.0~17.2·20.2의 en, 그 밖의 keyPhrase en 전부.

seed(메인 세션이 정본에서 고침, 값은 검토 A §9-1). 에이전트는 seed 파일을 쓰고 lesson이 새 seed와 맞는지 본다.
- (가) 14: persona.sub `마취과 의사` → `신규 순회간호사`, personality `성실하지만 경험이 적음`, speakingStyle `무엇을 볼지 묻는다`(mood `worried` 그대로), tagline·brief·goals를 §9-1 값으로.
- (나) 7: personality·speakingStyle·tagline. 9: persona.sub `순회 간호사` → `스크럽 간호사`, personality·speakingStyle·tagline(brief·goals 그대로). 10: speakingStyle·tagline. 11: tagline만. 12: personality·speakingStyle·tagline(파우더 장갑 장면을 뺀 새 값). 17: persona.sub `순회 간호사` → `스크럽 간호사`, personality·speakingStyle·tagline(mood `panic` 그대로).
- (다) tagline만: 0·1·4·15·16·20. 20은 speakingStyle도 `다음 할 일을 묻는다`로.
- (약) 6: tagline `Bananas and avocado make my mouth itch — could that be related to my latex allergy?`
- K2 연쇄: 19 goals 둘째 줄(위).
- 그대로: 2·3·5·8·13·18, 19는 goals만.
- 에이전트 확인: seed가 바뀌는 14상황(0·1·4·6·7·9·10·11·12·14·15·16·17·20)과 19의 nuance(context 장면의 who·en·why, swap who·note, slider cue·why), order 4줄과 why, 문장 why·오답을 **모두 읽고**, 바뀐 상대를 그 사람 앞에서 3인칭으로 부르거나 역할을 거꾸로 말하는 곳을 고친다(lesson 파일만). 특히 14는 상대가 마취과 의사에서 신규 순회간호사로 바뀌어 학습자가 짚어 주는 쪽이 된다. 검토 A는 slider 14·context 14·swap 14가 따로 선 장면이라 그대로 맞는다고 했지만 다시 읽어 확인한다.

## or-surgical-fire

en을 바꾸는 keyPhrase는 정확히 5개다(검토 A §9-2).
- K1 16.0 `Airway fire — stop the gas and disconnect the circuit!` → `Airway fire — there are flames in the tube!`
  - chunks `["Airway fire", "— there are flames", "in the tube", "!"]` · words `[w-airway, w-fire, w-flame, w-tube]` · ko `기도 화재예요 — 튜브 안에 불꽃이 있어요!`
  - 연쇄: w-stop·w-disconnect·w-circuit의 example이 16.0이면 수정 단계의 새 16.3(`I'll call for help while you stop ventilation and disconnect the circuit!`, 세 단어를 모두 씀)으로 옮긴다. order 16 줄 1 `Airway fire! Anesthesia, stop the gas and disconnect the circuit!`을 새 16.0 꼴(알리기)로 바꾼다.
- K2 16.1 `Remove the tube and flood the field with saline.` → `Saline's ready for the airway once you remove the tube.`
  - chunks `["Saline's ready", "for the airway", "once", "you remove the tube", "."]` · words `[w-saline, w-airway, w-remove, w-tube]` · ko `튜브를 빼시면 바로 기도에 부을 생리식염수 준비됐어요.`
  - 연쇄: w-remove example → 새 16.1. **w-flood가 어느 문장에도 남지 않으면 word-remove**(수정 단계에서 16.4도 바뀜, 상황 16 단어 수 V3 확인). order 16 줄 2는 수정 단계에서 식염수를 기도 쪽으로 고쳤는지 보고 새 16.1과 맞춘다.
- K3 16.2 `Re-establish the airway once it's out.` → `What do you need to re-establish the airway?`
  - chunks `["What", "do you need", "to re-establish the airway", "?"]` · words `[w-reestablish, w-airway]` · ko `기도를 다시 확보하는 데 무엇이 필요하세요?`
  - 연쇄: w-reestablish example → 새 16.2. order 16 줄 3(비인칭 서술)은 지시대명사가 흐리지 않으면 둔다(검토 B S16 참고).
- K4 18.0 `Shut off the oxygen at the source immediately.` → `Is the oxygen to the patient shut off?`
  - chunks `["Is the oxygen", "to the patient", "shut off", "?"]` · words `[w-oxygen, w-shut, w-off]`(w-source는 다른 문장에 남는지 확인) · ko `환자에게 가는 산소가 차단됐나요?`
  - 연쇄: w-shut·w-off example → 새 18.0. order 18 줄 1 `Anesthesia, cut the oxygen — shut off the source now!` → `Is the oxygen to the patient shut off?` 꼴. 18.0·18.1·18.2 오답의 벽 밸브 문장은 수정 단계 값을 보고 남았으면 고친다. swap 18 오답(옛 18.0과 같은 문자열)은 이제 keyPhrase가 아니라 오답으로 둬도 된다.
- K5 20.2 `We may need early intubation and ICU transfer.` → `Do we need early intubation and ICU transfer?`
  - chunks `["Do we need", "early intubation", "and ICU transfer", "?"]` · words `[w-early, w-intubation, w-icu, w-transfer]` · ko `조기 삽관과 중환자실 이송이 필요할까요?`
  - 연쇄: 네 단어 example exKo, order 20 줄 3 `If you see those, we may need…`을 질문 꼴로.

keyPhrase chunks만 다시 자르는 문장(검토 A §9-3, 9문장):
- 2.1 `["Let's", "wait", "the full dry time", "the manufacturer recommends", "."]`
- 5.0 `["Let's confirm", "where the saline and extinguisher", "are", "."]`
- 5.1 `["Everyone", "should know", "our fire response plan", "."]`
- 6.0 `["Airway cases", "carry", "a high fire risk", "with oxygen", "."]`
- 9.1 `["Can we lower", "the oxygen", "before", "the laser fires", "?"]`
- 9.2 `["Everyone", "should wear", "the right eye protection", "."]`
- 12.0 `["Announcing:", "cautery", "is going active now", "."]`
- 13.0 `["Surgery", "above the chest", "is higher fire risk", "."]`
- 17.2 `["Cool the area", "with saline", "once", "the fire's out", "."]`

손대지 않는 것: 1.1·6.1·9.1·10.1(요청 꼴 유지, 9.1은 chunks만)·8.1·6.2·9.0·11.2·12.0(chunks만)·13.0(chunks만)·14.1·15.0~15.2·17.0~17.2(17.2는 chunks만)·18.1·18.2·19.0~19.2·20.0·20.1의 en, 그 밖의 keyPhrase en 전부.

seed(메인 세션이 정본에서 고침, 값은 검토 A §9-1 표). **선택 A: persona.sub를 뉘앙스 카드의 청자로 바꾼다.** name·ageRange·gender는 그대로 둔다. 정본 persona.sub 표기는 `역할 / 성별`(예: `Scrub Tech / Female`)이고, 외과의는 다른 OR 주제처럼 `집도의`로 쓴다.
- persona.sub를 바꾸는 15상황: 집도의 2·3·12·14, 스크럽테크 0·4·5·8·11·13·17·19(`Scrub Tech / <성별>`), 순회간호사 7·9·15(`Circulating RN / <성별>`). 표에 적힌 personality·speakingStyle·mood도 함께 바꾼다(15·16은 mood `worried`).
- tagline을 바꾸는 상황: 0~9·11~20(20상황). **10은 ✓라 바꾸지 않는다.** 2의 새 tagline에는 수치(`three minutes`)가 없다.
- 16·18: brief·goals를 표의 값으로(16 「기도 화재를 즉시 알리고, 마취과 의사가 처치하는 동안 생리식염수를 준비해 돕는다」, 18 「환자에게 가는 산소가 차단됐는지 즉시 확인받고, 타는 드레이프를 치운다」).
- 표가 sub만 적고 personality·speakingStyle을 적지 않은 상황에서 지금 값이 옛 역할(학습자 쪽)을 묘사하면, 새 역할에 맞는 짧은 값을 제안해 seed 파일에 넣고 돌려줄 말에 「§9-1에 없던 제안 값」으로 따로 적는다.
- 에이전트 확인: seed가 바뀌는 20상황 전부의 nuance(context 장면의 who·en·why, swap who·note, slider cue·why), order 4줄과 why, 문장 why·오답을 **모두 읽고**, 새 역할과 거꾸로 말하는 곳이나 바뀐 상대를 그 사람 앞에서 3인칭으로 부르는 곳(집도의 4상황에서 「집도의」, 마취과 의사 6상황에서 「마취과」)을 고친다(lesson 파일만). 특히 2·3·12·14는 상대가 집도의가 되어 학습자가 집도의에게 말하는 장면이 된다. 수정 단계의 12.3 `I'll call it out every time before you activate it.`이 새 12 persona와 맞는지도 본다.

## 새 문장·다시 자른 문장의 v46 필드 기준(검토 B를 거치지 않으므로 메인 세션과 독립 리뷰가 다시 판정한다)
- blank: ko 없이도 정답이 하나여야 하고, 정답 칸은 base 자리에 둔다(주제의 빈칸 정답 칸 분포를 지킨다). 빈칸 오답은 같은 분야에서 틀린 말로(동떨어진 말·관사로 걸러지는 말 ✕), 넣어 읽으면 위험한 지시가 되지 않게.
- decoy: chunks와 en에 없어야 하고, 새 chunks의 어느 자리에 끼워도 ko에 맞는 다른 문장이 되면 안 된다. 위기 장면에서 처치를 대신하는 조립이 되어도 안 된다. chunks를 다시 자른 문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지 다시 본다. decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 않는다.
- distractorsKo
  - V20 길이 규칙을 지키고, 하나는 정답 길이 이하로 쓴다.
  - 확인·위기 문장은 「안전 우선, 하나는 같은 모양」을 따른다. 오답 어미는 정답과 같은 격식(해요체·합쇼체)으로 쓰고, 오답에만 나오는 어미·표지(합쇼체, `~답니다`·`~랍니다`, `~려고`, `~만`·`절반`)를 만들지 않는다. 관형절 앞 단계 꼴(「~할 X를 찾·따·챙기」)과 쓰레기통·서랍·사람 정하기 틀을 다시 늘리지 않는다(검토 B가 두 주제 모두 크게 줄임).
  - latex: 에피네프린 준비·도움 요청·노출원 제거를 늦추거나 확인·기록으로 바꾸는 오답, 간호사가 투여·용량·산소·수액을 정하는 오답, 약 보류를 확인으로 바꾸는 오답, 라텍스를 쓰게 하거나 확인 범위를 좁히는 오답을 쓰지 않는다.
  - surgical-fire: 화재 대응(알리기, 끄기, 타는 물질 떼어 내기, 도움 요청)을 늦추거나 준비·찾기·확인으로 바꾸는 오답, 식염수를 기도가 아닌 곳에 붓게 하는 오답, 간호사가 산소·튜브·기도를 직접 정하는 오답, 확인 없는 안심을 쓰지 않는다.
  - 호출·보고 대상, 확인 대상을 바꾸는 오답은 쓰지 않는다. 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않는다(새 persona 기준).
- 되풀이 상한: 오답에만 나오는 어간은 5회 이하. W18·W19에도 걸리지 않게 한다.
- 바뀌는 상황의 nuance와 order는 전부 읽는다. check()는 옛 문자열만 잡는다.

## 검증과 그 뒤 순서
1. kp 스크립트를 실행한다. check()가 통과해야 한다.
2. _verify_kp를 실행한다. 위반 0·경고 0이어야 하고, 바꿔 끼운 KP가 latex 4/4·surgical-fire 5/5 잡혀야 한다.
3. kpcheck를 돌린다. 고친 in-json 기준으로 63/63이어야 한다.
4. base와 결과를 비교한다. KP en 변경은 정확히 latex 4·surgical-fire 5여야 하고, KP chunks 변경은 그 문장들과 재절단 문장(latex 19·surgical-fire 9)뿐이어야 한다.
5. 메인 세션이 새 9문장의 blank·decoy·distractorsKo와 재절단 문장의 decoy를 직접 판정한다.
6. 정본 or.yaml에 `_apply_canon.py kp`와 `_apply_canon.py seed`를 적용한다.
7. 결과를 `merge/`에 둔다. 그다음 worktree의 tools에서 차례로 돌린다(메인 체크아웃 경로 금지).
   - `merge_dept_lessons.py or wip/kp-2026-12-04/merge --replace`
   - changes를 `changes/or/`로 복사한다. **kp-2026-12-04 산출물을 쓰고, icu-or-rest 사본은 쓰지 않는다.**
   - `go run ./cmd/gencontent`(롤플레이 시나리오 `scenarios/gen-or.yaml`의 persona·tagline도 다시 만들어짐 — diff로 확인)
   - `verify_lesson_content.py --dept or --baseline HEAD --changes changes/or`(정본 커밋 전)와 `--baseline origin/master`: 둘 다 위반 0이어야 한다.
   - `go test ./...`, 아이콘 테스트
8. README 묶음 11 기록(표 형식, 남은 OR 11주제)을 남긴다. 검토 B를 거치지 않은 값, **바뀐 keyPhrase와 seed(tagline·persona)가 바뀐 상황의 문장·order 전부**, 검토 B가 새로 쓴 사실 오답을 작성자와 다른 모델(Fable)로 독립 리뷰한 뒤 PR #49를 결과 검토로 넘긴다.
