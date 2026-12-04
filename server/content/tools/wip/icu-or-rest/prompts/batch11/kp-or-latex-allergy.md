당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 keyPhrase 교체 담당입니다. 오너가 결정한 keyPhrase 교체 4문장, keyPhrase chunks 다시 자르기 19문장, seed(persona·tagline·brief·goals) 변경에 맞춘 정리를 주제 하나(or-latex-allergy)에 반영합니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools`
- 작업 폴더 = `ROOT/wip/kp-2026-12-04/` (주제 파일은 `or/` 아래)
- 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요. 본보기 스크립트의 TOOLS·sys.path에 들어 있는 묶음 10 worktree 경로(`2-9-or-batch10-ff4f44`)는 반드시 ROOT로 바꿉니다.
- 정본(`ROOT/../nurse/...`)은 읽기만 하세요. 정본의 keyPhrases·persona·tagline·brief·goals는 부르는 쪽(메인 세션)이 고칩니다. git 커밋도 하지 마세요.
- 같은 폴더에서 or-surgical-fire 담당이 동시에 일합니다. 새 파일 이름에는 반드시 `or-latex-allergy`를 넣고, 다른 주제 파일과 `kp_common.py`, `_apply_canon.py`, `BRIEF.md`는 고치지 마세요.

## 먼저 읽을 것
1. `ROOT/wip/kp-2026-12-04/BRIEF.md`의 머리말, 「폴더」, 「or-latex-allergy」, 「새 문장·다시 자른 문장의 v46 필드 기준」, 「검증과 그 뒤 순서」 절. 바꿀 4문장의 새 en·chunks·words·ko와 연쇄, 다시 자를 19문장의 chunks, 손대지 않을 목록, seed 목록이 모두 여기에 있습니다.
2. 근거와 seed 값: `ROOT/wip/icu-or-rest/or/fix-or-latex-allergy-A.md` §9-1(seed 표와 상황별 새 값), §9-2(K1~K4), §9-3(chunks), §10.
3. 본보기: `ROOT/wip/kp-2026-12-03/or/`의 `kp_or-scrub-gowning.py`, `_verify_kp_or-scrub-gowning.py`, `_diff_kp_or-scrub-gowning.py`(keyPhrase en과 seed를 함께 바꾼 주제), `kp_or-sterile-field.py`(seed 맞춤 예), `seed-or-scrub-gowning.yaml`(seed 파일 꼴). 도우미는 `ROOT/wip/kp-2026-12-04/kp_common.py`를 씁니다(MARK가 이번 묶음 값).
4. 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절, `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락까지).

## 입력과 출력
- 입력: `or/base-or-latex-allergy.yaml`(Sonnet 수정 결과, 검사 통과), `or/in-or-latex-allergy.json`, `or/changes-or-latex-allergy.yaml`. 정본 값은 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-latex-allergy`인 항목으로 확인합니다(읽기만).
- 수정 단계에서 문장·order·nuance·words가 이미 바뀌었습니다(예: 10.5는 `This vial is latex-free, so I'll add it to the bag.`, 12.3은 `Latex gloves were used in this room for the last case.`, 15.4·18.3·18.4·19.3·19.5 등). **검토 A가 적은 옛 값이 아니라 지금 base의 값**을 기준으로 바꾸세요.
- 만들 것
  - `or/kp_or-latex-allergy.py`: base를 읽어 `or/or-latex-allergy.yaml`을 쓰고, in-json의 keyPhrases 4줄과 seed(아래)를 바꾸고, changes에 `kp_common.append_changes`로 이어 적습니다.
  - `or/_verify_kp_or-latex-allergy.py`: 정본 keyPhrases 4줄을 메모리에서 바꿔 끼워 verify_one_theme를 돌립니다.
  - `or/_diff_kp_or-latex-allergy.py`: base와 결과를 비교합니다.
  - `or/seed-or-latex-allergy.yaml`: 메인 세션이 정본에 적용할 seed 변경 목록입니다. 항목마다 `situation`(0부터), `field`(`tagline`·`brief`·`goals`·`persona.sub`·`persona.mood`·`persona.personality`·`persona.speakingStyle`), `old`(지금 정본 값 그대로), `new`를 적습니다. goals는 목록 전체를 old·new로 적습니다. 정본에서 읽은 old가 정확한지 스크립트로 대조하세요.

## 지킬 것
- en을 바꾸는 keyPhrase는 정확히 4개입니다(K1 10.1, K2 19.1, K3 19.2, K4 16.1). 15.0 `Epinephrine is drawn up and ready.`는 유지(chunks만 다시 자름)이고, BRIEF의 손대지 않을 목록과 그 밖의 keyPhrase en은 건드리지 않습니다.
- 새 4문장은 v46 필드(tag·icon·why·decoy·distractorsKo·blank)를 모두 새 문장에 맞춰 다시 씁니다. 수정 단계는 keyPhrase 문장의 en을 건드리지 않았으니 지금 값은 옛 문장 기준입니다. 빈칸 정답 칸은 base 자리 그대로 둡니다(본보기의 `blank_at`). 주제의 빈칸 정답 칸 분포와 swap·context·slider 정답 칸 분포를 base보다 몰리게 하지 마세요.
- 새 문장 넷 가운데 셋(K2·K3·K4)은 마취과 의사에게 묻는 질문입니다. 오답이 질문을 지시·통보로 바꾸거나(간호사가 산소·투약·보류를 정함), 에피네프린을 「악화되면」 쓰는 약으로 되돌리거나, 결정 대상을 다른 사람으로 바꾸는 말이 되지 않게 하세요. 그러면서도 오답 하나는 정답과 같은 모양(질문 꼴)을 목표로 합니다.
- chunks를 다시 자른 19문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지, 끼워 넣어 ko에 맞는 다른 문장이 되지 않는지 다시 봅니다. 맞지 않으면 decoy만 고칩니다. decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 마세요. 그 문장의 blank가 새 chunks와 어긋나지 않는지도 봅니다.
- 단어
  - K1: w-remove의 example이 10.1이면 15.2 `Removing all latex from the field now.`(exKo는 15.2의 지금 ko)로 옮깁니다. w-stopper가 10.0·10.3에 남는지 셉니다.
  - K2·K4: w-increase·w-oxygen·w-percent·w-hold·w-investigate 가운데 example이 바뀐 문장인 단어는 example·exKo를 새 문장에 맞춥니다.
  - K3: w-stand exKo를 맞추고, **w-worsen이 어느 문장(문장 en·order·nuance)에도 남지 않으면 은행에서 지웁니다**(changes에 word-remove).
  - 새 words에 넣을 id(w-check·w-pharmacy 등)가 은행에 없으면 빼고, V2·V3(상황마다 서로 다른 단어 8개)을 확인합니다.
- nuance·order 연쇄(값은 BRIEF): swap 19 정답·note·words·ko·why(검토 A N1), order 19 줄 4와 why(K3), order 16 줄 3(K4). order 10 줄들은 새 10.1과 새 10.5(`This vial is latex-free, so I'll add it to the bag.`)와 어긋나지 않는지 봅니다. order 19는 줄 순서와 why가 「기관지 확장제 준비 → 산소를 올릴지 묻기 → 에피네프린 지금 쓸지 묻기」와 맞는지 확인합니다.

## seed (in-json만 고치고, 정본은 메인 세션이 고침)
- in-json의 keyPhrases 4줄과 함께 seed를 §9-1 값으로 바꿉니다.
  - (가) 14: persona.sub `마취과 의사` → `신규 순회간호사`, personality `성실하지만 경험이 적음`, speakingStyle `무엇을 볼지 묻는다`(mood `worried`와 name·ageRange·gender 그대로), tagline·brief·goals.
  - (나) 7: personality·speakingStyle·tagline. 9: persona.sub `스크럽 간호사`, personality·speakingStyle·tagline(brief·goals 그대로). 10: speakingStyle·tagline. 11: tagline. 12: personality·speakingStyle·tagline. 17: persona.sub `스크럽 간호사`, personality·speakingStyle·tagline(mood `panic` 그대로).
  - (다) tagline: 0·1·4·15·16·20. 20은 speakingStyle도 `다음 할 일을 묻는다`로.
  - (약) 6: tagline `Bananas and avocado make my mouth itch — could that be related to my latex allergy?`
  - K2 연쇄: 19 goals 둘째 줄 `기관지 확장제와 산소를 신속히 준비한다` → `기관지 확장제를 준비하고 산소는 마취과와 확인한다`.
- **상황 제목(title)은 하나도 바꾸지 마세요.**
- §9-1이 적지 않은 persona 필드가 옛 역할(학습자 쪽)을 묘사하면 새 역할에 맞는 짧은 값을 제안해 seed 파일에 넣고, 돌려줄 말에 「§9-1에 없던 제안 값」으로 따로 적으세요. name·ageRange·gender는 그대로 둡니다.
- **seed가 바뀌는 15상황(0·1·4·6·7·9·10·11·12·14·15·16·17·19·20)의 nuance(context 장면의 who·en·why, swap who·note, slider cue·why), order 4줄과 why, 문장 why·오답을 모두 읽으세요.** 새 역할과 거꾸로 말하는 곳이나, 바뀐 상대를 그 사람 앞에서 3인칭으로 부르는 곳을 lesson 파일에서 고칩니다. 대상은 말로 하는 부분(문장 en·ko, 오답, order 줄, nuance 보기·정답)입니다. why·note는 학습자에게 주는 설명이라 3인칭이 괜찮지만, 역할을 거꾸로 적은 why는 고칩니다. check()는 옛 문자열만 잡으므로 직접 읽어야 합니다. 장면마다 화자가 섞인 context는 새 역할과 모순되지 않으면 둡니다.
- 바뀐 상대(새 persona)
  - 14 → 첫 라텍스 케이스를 맡은 신규 순회간호사(학습자가 볼 징후를 짚어 주고 보고를 받는 쪽). 검토 A는 slider 14·context 14·swap 14가 따로 선 장면이라 그대로 맞는다고 했지만, 다시 읽어 확인합니다.
  - 9 → 스크럽 간호사(시작 전에 확인할 것을 묻고, 학습자가 팀에 공지함)
  - 17 → 당황한 스크럽 간호사(지시를 구하고, 학습자가 제거·재착용을 지시함)
  - 7 → 서두르며 확인을 구하는 동료, 10 → 확신이 없어 묻는 동료, 12 → 걱정되는 점을 묻는 동료
  - 0·1·4·6·11·15·16·20은 persona 그대로, tagline만 상대가 할 말로 바뀜. 15의 새 tagline은 마취과 의사가 에피네프린과 수액을 요청하는 말, 16은 마취과 의사가 약을 먼저 의심하는 말입니다.

## 지킬 것 — 오답과 안전
- BRIEF의 "v46 필드 기준"을 지킵니다. 오답 어미는 정답과 같은 해요체 계열로 쓰고, 오답에만 나오는 어미·표지(합쇼체, `~답니다`·`~랍니다`, `~려고`, `~만`·`절반`)를 만들지 않습니다. 검토 B가 앞 단계 꼴을 28칸에서 5칸으로 줄였으니 다시 늘리지 마세요. 오답에만 나오는 어간은 5회 이하, W18·W19에 걸리지 않게 합니다.
- 확인·위기 문장의 오답은 「안전 우선, 하나는 같은 모양」을 따릅니다. 검토 B가 오답 둘 다 사실문으로 남긴 문장은 그대로 둡니다.
- 이 주제의 안전 기준: 에피네프린 준비·도움 요청·노출원 제거를 늦추거나 확인·기록으로 바꾸는 오답, 간호사가 투여·용량·산소·수액을 정하는 오답, 약 보류를 확인으로 바꾸는 오답, 라텍스를 쓰게 하거나 확인·제거 범위를 좁히는 오답, 약병 마개를 벗기게 하는 오답, 보고·호출 대상을 바꾸는 오답, 환자·보호자에게 하는 잘못된 안심은 쓰지 않습니다.
- 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다(새 persona 기준). 역할어를 넣지 않는 것이 가장 안전합니다.

## 검증 (BRIEF 순서)
1. `kp_or-latex-allergy.py` 실행, `check()` 통과(W18·오답 전용 어간 5회 상한·빈칸 정답 칸 분포도 assert로 넣으세요).
2. `_verify_kp_or-latex-allergy.py or/or-latex-allergy.yaml`: 위반 0·경고 0, 바꿔 끼운 keyPhrase 4/4.
3. `cd ROOT/wip/kp-2026-12-04 && python3 ../icu-or-rest/kpcheck.py or-latex-allergy`: 고친 in-json 기준 63/63.
4. `_diff_kp_or-latex-allergy.py`: KP en 변경 정확히 4, KP chunks 변경은 그 4와 재절단 19문장뿐. 그 밖에 바뀐 필드를 모두 출력합니다.
5. 같은 스크립트를 두 번 돌려 결과 yaml·in-json·changes·seed 파일이 같은지(재실행 가능) 확인합니다.
6. seed 파일의 old가 정본 값과 모두 같은지 확인합니다.

## 돌려줄 말 (한국어, 구조화)
- 검증 1~6 결과 한 줄씩
- 새 4문장의 `en | ko | 오답1 | 오답2 | decoy | blank(정답과 선택지) | tag·icon`
- decoy·blank를 고친 재절단 문장 목록과 새 값(그대로 둔 문장은 맞는 새 조각과 틀린 조립문을 한 줄씩)
- seed가 바뀌는 상황에서 nuance·order·why·오답을 고친 곳 목록과 이유(고칠 곳이 없던 상황도 한 줄씩)
- 지운 단어, 옮긴 예문, changes 추가 건수
- seed 파일 요약(상황별로 바뀌는 필드), 「§9-1에 없던 제안 값」 목록과 이유
- 정본에서 부르는 쪽이 고칠 것: keyPhrases 4줄(옛 → 새)
