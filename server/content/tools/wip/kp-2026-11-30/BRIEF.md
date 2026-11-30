# kp-2026-11-30 — OR 묶음 7 keyPhrase 교체 (중단 지점 기록)

2026-11-30 오너 결정: 검토 A 권고 **"추천대로"**(fix-*-A.md §9).
같은 날 재부팅 때문에 중단했다. 교체 에이전트 둘(Opus, 주제당 하나)은 파일을 쓰기 전에 멈췄다.
이 폴더에는 준비한 사본만 있다.

## 폴더 상태
- `kp_common.py`: kp-2026-11-24b 사본이다. MARK만 `2026-11-30`으로 바꿨다.
- `or/base-<주제>.yaml`, `or/in-<주제>.json`, `or/changes-<주제>.yaml`: `wip/icu-or-rest/or/`의 Sonnet 수정 결과(f59f4ba·226d573)를 복사했고, 아직 손대지 않았다.
- 만들 것:
  - `or/kp_<주제>.py`: base를 읽어 `or/<주제>.yaml`을 쓰는 스크립트
  - `or/_verify_kp_<주제>.py`: 정본 keyPhrases를 메모리에서 바꿔 끼워 verify_one_theme를 돌리는 스크립트
  - `merge/<주제>.yaml`: 정본에 합칠 결과
- 본보기는 `../kp-2026-11-24b/or/`의 kp_*.py, _verify_kp_*.py, _diff_kp_*.py다. **sys.path는 worktree tools 경로(`/Users/ywyeom/private/forin-2-9/server/content/tools`)로 바꾼다.** 본보기에는 메인 체크아웃 경로가 들어 있다.
- 다시 시작하는 방법: 주제당 Opus 에이전트 하나씩 병렬로 돌린다. 지시문 전문은 세션 기록 `~/.claude/projects/-Users-ywyeom-private-forin/08bd65ce-9ac3-4524-beb5-fe2081aa4df2.jsonl`의 마지막 Agent 호출 두 건에 있다. 아래는 그 요점이다.
- 정본 `server/content/nurse/topics/or.yaml`의 keyPhrases와 seed 필드는 메인 세션이 고친다. 에이전트는 바꿀 목록만 돌려준다.
  - 옛 8문장은 각자 자기 주제의 keyPhrases 줄 하나와 seed 문장 줄 하나에만 있다. 다른 주제와 겹치지 않는다(2026-11-30 확인).

## or-minimally-invasive (persona: 7·15 마취과의사, 20 외과의)
en을 바꾸는 KP는 정확히 4개다.
- K1 7.1 `Let's increase minute ventilation.` → `Should we increase minute ventilation?`
  - chunks `Should we / increase / minute ventilation / ?`
  - w-increase·w-minute·w-ventilation exKo도 맞춘다.
- K2 13.1 `Everyone knows their role if we need to convert.` → `Does everyone know their role if we need to convert?`
  - chunks `Does everyone know / their role / if we need / to convert / ?`
  - w-role exKo도 맞춘다.
- K3 15.0 `Stop insufflation and release the pneumoperitoneum.` → `Understood—stopping insufflation, and let's release the pneumoperitoneum.`
  - chunks `Understood—stopping insufflation / , and let's release / the pneumoperitoneum / .`
  - w-pneumoperitoneum exKo도 맞춘다.
- K4 20.2 `Suction and get more units in the room.` → `Do you want more suction and more units in the room?`
  - chunks `Do you want / more suction / and more units / in the room / ?`

KP chunks만 다시 자르는 문장(7):
- 1.1 `Let's / set / the insufflation pressure limit / .`
- 13.0 `Let's / review / the emergency undocking steps / .`
- 17.2 `Let's / get / another set of hands / in the room / .`
- 19.0 `There's / crepitus / up to the neck / .`
- 12.0 `The scope / is / fogging up / .`
- 16.2 `Let's prep / for open conversion / and / call for help / .`
- 5.1 `Are / all pressure points / protected / ?`

손대지 않는 것:
- 유지로 결정된 KP: K5 16.1, K6 15.1, K7 15.2, K8 10.1, K9 17.1, K10, K11, K12 7.0
- chunks 목록 가운데 20.2(K4로 해소), 20.0(선택), 15.1·16.1(피할 수 없음)

order 줄(15단어 이하). 검토 A의 연쇄 문구는 B 수정 전 값이라 낡았으니 아래를 기준으로 한다.
- order 7 줄 1 `To bring it down, let's increase minute ventilation.`: 질문 꼴로 바꾼다. 줄 2 `With the ventilation up, …`가 "이미 올렸다"를 전제하지 않게 함께 손본다.
- order 15 줄 1 `On that suspicion, stop insufflation and release the pneumoperitoneum.`: 간호사 자신의 말로 바꾼다. 줄 0이 간호사 자신의 call-out이므로 `Understood—`는 넣지 않는다.
  - 예: `On that suspicion, I'm stopping insufflation, and let's release the pneumoperitoneum.`
- order 20 줄 3 `With help on the way, suction and get more units in the room.`: 질문 꼴로 바꾸되 16단어를 넘으면 안 된다.
  - 예: `With help coming, do you want more suction and more units in the room?`(14단어)
- 확인할 것: w-unit 카드는 ko `유닛(단위)`이고 example이 장비(`backup unit`)다. 혈액 units에 태그해도 되는지 본다.
- 남은 작은 일로 보고만 할 것: 새 15.0과 15.5 `I'm turning off the insufflator immediately.`의 겹침, 새 20.2와 20.3 `…two more units?`의 겹침

## core-safety-or (persona: 1·9·14 외과의, 3·7·12·16 소독간호사, 나머지 순회간호사)
en을 바꾸는 KP는 정확히 4개다.
- K1 16.2 `Let's search the field and get an X-ray.` → `Let's search the field and ask for an X-ray.`
  - chunks `Let's search / the field / and ask for / an X-ray / .`
  - words `[w-search, w-field, w-ask, w-xray]`
  - ko `수술 필드를 샅샅이 찾아보고 엑스레이를 요청해요.`
  - w-xray exKo도 맞춘다.
- K2 16.1 `We can't close until it's found.` → `We shouldn't close until it's found or the X-ray is clear.`
  - chunks `We shouldn't close / until it's found / or the X-ray / is clear / .`
  - words `[w-find, w-xray]`
  - ko `찾거나 엑스레이에서 이상이 없을 때까지는 닫으면 안 돼요.`
  - w-find example·exKo도 맞춘다.
  - slider 16의 넘치는 보기 `We stay here until we find it, however long it takes.`가 새 KP와 맞는지 확인한다.
- K3 10.1 `Let's lower the oxygen and let prep dry.` → `Let's ask anesthesia to lower the oxygen and let the prep dry.`
  - chunks `Let's ask / anesthesia / to lower the oxygen / and let the prep dry / .`
  - words `[w-ask, w-lower, w-oxygen, w-prep, w-dry]`. 다만 w-ask 카드의 ko가 `묻다`라서 '요청하다'와 맞는지 판단해야 한다.
  - 지금 dK `산소를 낮추기 전에 마취과와 맞춰요.`는 새 문장에서 거의 정답이 되므로 반드시 바꾼다.
- K6 20.2 `Let's take thirty seconds to do it right.` → `Let's take a moment to do it right.`
  - chunks `Let's take / a moment / to do it / right / .`
  - ko 예: `제대로 하게 잠깐만 시간을 들여요.`
  - 지금 dK `십 초만`·`삼 분만`은 다시 쓴다.
  - w-moment 카드는 ko `순간`이라 'take a moment'(잠깐)와 뜻이 다르다. 태그하지 않는다. 그 경우 words를 무엇으로 둘지 정한다.
  - w-second는 15.3에 남는지 확인하고, swap 20의 words에는 없어야 한다.

같은 스크립트에서 함께 처리할 남은 손질:
- 3.1 dK 둘째 `소리 내면 숫자가 남아요.`가 어색하다. 바꾸되 `거즈`·`적-`은 이미 5회라 쓰지 않는다.
- order 16 줄 2 `Whatever the recount shows, let's search the field and get an X-ray.`는 계수 결과와 상관없이 엑스레이를 찍자는 말이다. 조건을 건다.
  - 예: `If the recount is still short, let's search the field and ask for an X-ray.`(15단어)

KP chunks만 다시 자르는 문장(13):
- 1.0 `Is / the surgical site / marked / ?`
- 3.2 `The initial count / is / correct / .`
- 5.1 `Oxygen, / prep alcohol, / and cautery together / are a risk / .`
- 9.0 `Let's / re-verify / the correct side / .`
- 10.0 `This / is / a high fire-risk case / .`
- 11.0 `Let's / complete / the full safety checklist / .`
- 12.2 `I'll / document / the implant details / .`
- 18.0 `One specimen / is / unaccounted for / .`
- 20.0 `I can't / skip / this safety step / .`
- 17.0 `Fire / on the field—stop / the oxygen / .`
- 2.1 `Patient, / procedure, / and site—everyone agree / ?`
- 2.2 `Any concerns / before / we start / ?`
- 14.1 `Any concerns / before / we begin / ?`

손대지 않는 것:
- K4 17.0의 en(위 재절단만 한다), K5 7.2, K7 4.1
- 15.3·15.2·9.2·17.1·17.2·18.2·14.0
- 15.0(엠대시라 피할 수 없음)

order 줄 맞추기:
- order 10 줄 1 → `So let's ask anesthesia to lower the oxygen and let the prep dry.`
- order 20 줄 2 → `Instead, let's take a moment to do it right.`

## 새 문장 v46 필드 기준(B 검토를 거치지 않으므로 메인 세션이 다시 판정한다)
- blank: ko 없이도 정답이 하나여야 하고, 정답 칸은 base 자리에 둔다.
- decoy: chunks와 en에 없어야 하고, 끼워 넣어도 말이 되면 안 된다.
- distractorsKo
  - V20 길이 규칙을 지키고, 하나는 정답 길이 이하로 쓴다.
  - 확인·위기 문장은 '안전 우선, 하나는 같은 모양'을 따른다.
  - 정답 행동 대신 다른 일을 하는 오답과 호출 대상을 바꾸는 오답은 쓰지 않는다.
  - 대화 상대를 3인칭으로 부르지 않는다.
- 되풀이 상한: 오답에만 나오는 어간은 5회 이하로 둔다. W18·W19에도 걸리지 않게 한다.
- 바뀌는 상황의 nuance와 order는 전부 읽는다. check()는 옛 문자열만 잡는다.

## 검증과 그 뒤 순서
1. kp 스크립트를 실행한다. check()가 통과해야 한다.
2. _verify_kp를 실행한다. 위반 0·경고 0이어야 하고, 바꿔 끼운 KP가 4/4 잡혀야 한다.
3. kpcheck를 돌린다. 고친 in-json 기준으로 63/63이어야 한다.
4. base와 결과를 비교한다. KP en 변경은 정확히 8개여야 하고, KP chunks 변경은 그 8개와 재절단 20문장뿐이어야 한다.
5. 메인 세션이 새 8문장의 blank·decoy·dK를 직접 판정한다.
6. 정본 or.yaml에서 keyPhrases 8줄과 seed 필드(tagline·brief·goals·skills)를 고친다.
7. 결과를 `merge/`에 둔다. 그다음 다음 명령을 차례로 돌린다.
   - `merge_dept_lessons.py or ../kp-2026-11-30/merge --replace`
   - changes를 `changes/or/`로 복사한다. **kp-2026-11-30 산출물을 쓰고, icu-or-rest 사본은 쓰지 않는다.**
   - `go run ./cmd/gencontent`
   - `verify_lesson_content.py --dept or --baseline HEAD --changes changes/or`: 위반 0이어야 한다.
   - `go test`
8. README 묶음 7 기록(표 형식, 남은 OR 21주제)을 남긴다. 진행 기록을 쓰고 PR #45를 결과 검토로 넘긴다.
