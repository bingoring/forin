# kp-2026-11-30b — OR 묶음 8 keyPhrase 교체

2026-11-30 오너 결정: 검토 A 권고 **"추천대로"**(fix-*-A.md §9, 중재자 경유).
바꿈 4문장, 유지 16문장, seed 3곳(상황 7·19, handoff 상황 6), keyPhrase chunks 다시 자르기 37문장(anxiety 22·handoff 15).

## 폴더
- `kp_common.py`: kp-2026-11-30 사본이다. 머리말과 MARK만 묶음 8로 바꿨다.
- `or/base-<주제>.yaml`, `or/in-<주제>.json`, `or/changes-<주제>.yaml`: `wip/icu-or-rest/or/`의 Sonnet 수정 결과를 복사한다(수정이 끝난 뒤).
- 만들 것:
  - `or/kp_<주제>.py`: base를 읽어 `or/<주제>.yaml`을 쓰는 스크립트
  - `or/_verify_kp_<주제>.py`: 정본 keyPhrases를 메모리에서 바꿔 끼워 verify_one_theme를 돌리는 스크립트
  - `merge/<주제>.yaml`: 정본에 합칠 결과
- 본보기는 `../kp-2026-11-30/or/`의 kp_*.py, _verify_kp_*.py, _diff_kp_*.py다. **sys.path는 이 worktree의 tools 경로(`/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools`)로 바꾼다.** 본보기에는 옛 worktree 경로(`forin-2-9`)가 들어 있다.
- 정본 `server/content/nurse/topics/or.yaml`의 keyPhrases와 seed 필드는 메인 세션이 고친다. 에이전트는 바꿀 목록만 돌려준다. 옛 4문장은 각자 자기 주제의 keyPhrases 줄 하나와 seed 문장 줄 하나, 같은 주제 은행의 example에만 있다(2026-11-30 확인).

## or-preop-anxiety (persona: 환자, 상황 12는 소아)
en을 바꾸는 KP는 정확히 3개다.
- K1 7.1 `Modern anesthesia is very safe and carefully controlled.` → `Your anesthesia team can explain how they keep you safe.`
  - chunks `["Your anesthesia team", "can explain", "how", "they keep you safe", "."]`
  - words `[w-anesthesia, w-team, w-explain, w-keep, w-safe]`
  - ko `마취팀이 어떻게 안전하게 지켜 드리는지 직접 설명해 드릴 수 있어요.`
  - 연쇄: w-modern·w-carefully가 고아면 은행에서 지운다(changes에 word-remove). w-safe example·exKo를 새 7.1로. order 7 줄 3(`That's why modern anesthesia…`, 수정 단계에서 바뀌었으면 지금 값 기준)도 맞춘다.
- K2 7.2 `Waking up smoothly is exactly what they're trained to ensure.` → `They're trained to help you wake up as smoothly as possible.`
  - chunks `["They're trained", "to help you", "wake up", "as smoothly as possible", "."]`
  - words `[w-train, w-help, w-wake, w-smoothly]`
  - ko `그분들은 최대한 순조롭게 깨어나시도록 돕는 훈련을 받았어요.`
  - 연쇄: w-exactly·w-ensure가 고아면 은행에서 지운다. w-smoothly·w-train example·exKo를 새 7.2로. order 7 줄 4.
- K3 4.2 `As soon as you're in recovery, we'll bring him to see you.` → `Once you're settled in recovery, we'll bring him to see you.`
  - chunks `["Once you're settled", "in recovery", ", we'll bring him", "to see you", "."]`
  - words `[w-recovery, w-bring]`(w-soon 빠짐)
  - ko `회복실에서 안정되시면 남편분을 모셔 올게요.`
  - 연쇄: w-bring example·exKo, order 4 줄 4. w-soon이 고아면 지운다.
- 상황 7·4의 단어가 상황마다 서로 다른 8개(V3) 이상인지 확인한다.

KP chunks만 다시 자르는 문장(22, 검토 A §9 그대로):
- 0.1 `["First", "we'll take you back", ", then the anesthesia team", "will get you comfortable", "."]`
- 0.2 `["You'll wake up", "in the recovery room", "when", "it's all done", "."]`
- 2.0 `["It sounds like", "a lot", "is on your mind", "right now", "."]`
- 2.2 `["I'm right here", ", and", "you can tell me", "whatever you're feeling", "."]`
- 3.0 `["Let's take", "a slow breath in", "together", "through your nose", "."]`
- 3.1 `["Now breathe out gently", ", like", "you're blowing out", "a candle", "."]`
- 3.2 `["You're doing great", "— let's", "do that", "a few more times", "."]`
- 5.1 `["A nurse will be watching you", "closely", "as", "the anesthesia wears off", "."]`
- 8.0 `["That sounds", "like", "a really frightening experience", "last time", "."]`
- 8.2 `["We'll listen to you", "closely", "and stay ahead of your pain", "this time", "."]`
- 10.1 `["Let me focus", "on what matters most", "for you", "today", "."]`
- 10.2 `["Your surgeon", "can answer", "the more detailed", "medical questions", "."]`
- 11.2 `["I'm here", "whenever", "you feel like talking", "."]`
- 12.0 `["The sleepy air smells", "a little funny", ", but", "it doesn't hurt at all", "."]`
- 12.1 `["You", "can hold", "your teddy bear", "the whole time", "."]`
- 13.0 `["I'm going to bring", "an interpreter", "so we understand each other", "clearly", "."]`
- 13.1 `["Please take", "your time", "— we're", "in no rush", "."]`
- 13.2 `["I want to", "make sure", "you feel", "safe and informed", "."]`
- 16.0 `["It's your right", "to change your mind", ", and", "I'll respect that", "."]`
- 16.2 `["I'll let your surgeon know", "so", "we can talk it through", "together", "."]`
- 17.0 `["I'm really glad", "you told me", "how", "you're feeling", "."]`
- 18.2 `["The tingling", "will ease", "as", "your breathing settles", "."]`
- 7.1은 K1으로 해소된다.
- 수정 단계에서 chunks가 이미 바뀐 문장이 있으면 지금 en과 맞는지 먼저 본다(join_chunks == en).

seed(정본, 메인 세션이 고침. 에이전트는 nuance·order·why가 새 seed와 어긋나지 않는지만 본다):
- 상황 7 brief `마취의 안전성을 구체적으로 설명해 각성 두려움을 안심시키세요.` → `마취팀이 계속 지켜본다는 것을 알리고, 위험에 대한 질문은 마취팀에 연결해 각성 두려움을 덜어 주세요.`
- 상황 7 goals[0] `마취 감시의 안전성을 구체적으로 설명한다` → `마취팀이 계속 지켜본다는 사실을 쉬운 말로 알린다`
- 상황 7 goals[1] `각성에 대한 두려움을 현실적으로 안심시킨다` → `위험에 대한 질문은 마취팀에 연결한다`
- 상황 7 skills `마취 안전 설명` → `마취팀 연결`
- 상황 19 brief `마취 유도 중 극도로 저항하는 환자를 안정시키세요.` → `마취 유도 중 마스크를 거부하는 환자 곁에서 두려움을 듣고, 거부 의사를 마취팀에 알리세요.`
- 상황 19 goals[1] `저항 속에서 안전을 확보한다` → `거부 의사를 마취팀에 알리고 곁에서 두려움을 듣는다`
- 문장 `goal` 번호가 바뀐 goals와 맞는지(상황 7·19) 본다.

손대지 않는 것(유지 11): 19.1, 9.0, 1.1, 12.0 en, 15.0·15.2·19.0, 6.1, 14.0, 4.0·4.1, 7.0·8.2·17.2·20.2 en(ko는 수정 단계에서 이미 고침).

## core-handoff-or (persona: 상황마다 동료 — 정본 persona 참고)
en을 바꾸는 KP는 정확히 1개다.
- K1 20.1 `Epi drip at ten, read that back to me.` → `Epi drip at ten micrograms a minute, read that back to me.`
  - chunks `["Epi drip", "at ten micrograms a minute", ", read that back", "to me", "."]`
  - words `[w-epi, w-drip, w-read]`(그대로, 지금 words와 다르면 지금 값 기준으로 맞춤)
  - ko `에피 점적은 분당 10마이크로그램이에요, 되읽어 주세요.`
  - 연쇄: w-epi example·exKo, context 20의 동료 장면과 fix(이 문장을 쓰면), order 20 줄.

KP chunks만 다시 자르는 문장(15, 검토 A §9 그대로):
- 0.1 `["Confirm", "her NPO status", "and last vitals", "."]`
- 4.1 `["Hemoglobin and coags", "are", "within range", "."]`
- 4.2 `["Type and screen", "is", "on file", "."]`
- 7.2 `["Read back", "the drips", "and", "her last pain med", "."]`
- 9.0 `["What", "were", "the key intraoperative findings", "?"]`
- 9.1 `["Any complications", "I should", "pass along", "?"]`
- 9.2 `["I'll include", "that", "in the PACU handoff", "."]`
- 10.2 `["Note", "the manufacturer", "for future imaging", "."]`
- 14.0 `["The unstable patient's handoff", "goes", "first", "."]`
- 14.2 `["Who", "can take", "the routine transfer", "?"]`
- 17.1 `["We", "can't proceed", "on mismatched information", "."]`
- 19.2 `["We need", "a handoff process fix", "so", "this can't repeat", "."]`
- 7.0 `["Situation", ", she's", "post-op lap chole", ", extubated and stable", "."]`
- 10.1 `["The device card", "goes", "in her permanent record", "."]`
- 20.2 `["Nothing moves", "until", "each item is confirmed", "."]`

seed(정본, 메인 세션이 고침):
- 상황 6 tagline `Let's line up the nursing and anesthesia handoff so our stories match.` → `Let's line up the nursing and anesthesia handoff so we're on the same page.`

손대지 않는 것(유지 5): 16.2, 8.1, 15.2, 16.0, 20.2 en.

## 새 문장·다시 자른 문장의 v46 필드 기준(B 검토를 거치지 않으므로 메인 세션이 다시 판정한다)
- blank: ko 없이도 정답이 하나여야 하고, 정답 칸은 base 자리에 둔다(주제의 정답 칸 분포를 지킨다).
- decoy: chunks와 en에 없어야 하고, 다시 자른 chunks의 어느 자리에 끼워도 말이 되면 안 된다. chunks를 다시 자른 문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지 다시 본다.
- distractorsKo
  - V20 길이 규칙을 지키고, 하나는 정답 길이 이하로 쓴다.
  - 확인·위기 문장은 '안전 우선, 하나는 같은 모양'을 따른다.
  - 정답 행동 대신 다른 일을 하는 오답과 호출 대상을 바꾸는 오답은 쓰지 않는다.
  - 대화 상대를 3인칭으로 부르지 않는다. 간호사가 마취과 몫(위험 설명)을 하는 오답·결과 보장 오답도 쓰지 않는다.
- 되풀이 상한: 오답에만 나오는 어간은 5회 이하로 둔다. W18·W19에도 걸리지 않게 한다.
- 바뀌는 상황(anxiety 4·7, handoff 20)의 nuance와 order는 전부 읽는다. check()는 옛 문자열만 잡는다.

## 검증과 그 뒤 순서
1. kp 스크립트를 실행한다. check()가 통과해야 한다.
2. _verify_kp를 실행한다. 위반 0·경고 0이어야 하고, 바꿔 끼운 KP가 anxiety 3/3·handoff 1/1 잡혀야 한다.
3. kpcheck를 돌린다. 고친 in-json 기준으로 63/63이어야 한다.
4. base와 결과를 비교한다. KP en 변경은 정확히 4개여야 하고, KP chunks 변경은 그 4개와 재절단 37문장뿐이어야 한다.
5. 메인 세션이 새 4문장의 blank·decoy·dK와 재절단 문장의 decoy를 직접 판정한다.
6. 정본 or.yaml에서 keyPhrases 4줄과 seed 필드(상황 7 brief·goals·skills, 상황 19 brief·goals[1], handoff 상황 6 tagline)를 고친다.
7. 결과를 `merge/`에 둔다. 그다음 worktree의 tools에서 차례로 돌린다(메인 체크아웃 경로 금지).
   - `merge_dept_lessons.py or wip/kp-2026-11-30b/merge --replace`
   - changes를 `changes/or/`로 복사한다. **kp-2026-11-30b 산출물을 쓰고, icu-or-rest 사본은 쓰지 않는다.**
   - `go run ./cmd/gencontent`
   - `verify_lesson_content.py --dept or --baseline HEAD --changes changes/or`(정본 커밋 전)와 `--baseline origin/master`: 둘 다 위반 0이어야 한다.
   - `go test ./...`, 아이콘 테스트
8. README 묶음 8 기록(표 형식, 남은 OR 17주제)을 남긴다. keyPhrase 교체분은 작성자와 다른 모델로 독립 리뷰한 뒤 PR #46을 결과 검토로 넘긴다.
