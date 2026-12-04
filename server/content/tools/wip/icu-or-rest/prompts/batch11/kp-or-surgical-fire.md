당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 keyPhrase 교체 담당입니다. 오너가 결정한 keyPhrase 교체 5문장, keyPhrase chunks 다시 자르기 9문장, seed(persona·tagline·brief·goals) 변경에 맞춘 정리를 주제 하나(or-surgical-fire)에 반영합니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools`
- 작업 폴더 = `ROOT/wip/kp-2026-12-04/` (주제 파일은 `or/` 아래)
- 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요. 본보기 스크립트의 TOOLS·sys.path에 들어 있는 묶음 10 worktree 경로(`2-9-or-batch10-ff4f44`)는 반드시 ROOT로 바꿉니다.
- 정본(`ROOT/../nurse/...`)은 읽기만 하세요. 정본의 keyPhrases·persona·tagline·brief·goals는 부르는 쪽(메인 세션)이 고칩니다. git 커밋도 하지 마세요.
- 같은 폴더에서 or-latex-allergy 담당이 동시에 일합니다. 새 파일 이름에는 반드시 `or-surgical-fire`를 넣고, 다른 주제 파일과 `kp_common.py`, `_apply_canon.py`, `BRIEF.md`는 고치지 마세요.

## 먼저 읽을 것
1. `ROOT/wip/kp-2026-12-04/BRIEF.md`의 머리말, 「폴더」, 「or-surgical-fire」, 「새 문장·다시 자른 문장의 v46 필드 기준」, 「검증과 그 뒤 순서」 절. 바꿀 5문장의 새 en·chunks·words·ko와 연쇄, 다시 자를 9문장의 chunks, 손대지 않을 목록, seed 목록이 모두 여기에 있습니다.
2. 근거와 seed 값: `ROOT/wip/icu-or-rest/or/fix-or-surgical-fire-A.md` §9-1(seed 표와 상황별 새 값), §9-2(K1~K5), §9-3(chunks), §10.
3. 본보기: `ROOT/wip/kp-2026-12-03/or/`의 `kp_or-scrub-gowning.py`, `_verify_kp_or-scrub-gowning.py`, `_diff_kp_or-scrub-gowning.py`(keyPhrase en과 seed를 함께 바꾼 주제, persona.sub도 바꿈), `kp_or-sterile-field.py`(seed 맞춤 예), `seed-or-scrub-gowning.yaml`(seed 파일 꼴). 도우미는 `ROOT/wip/kp-2026-12-04/kp_common.py`를 씁니다(MARK가 이번 묶음 값).
4. 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절, `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락까지).

## 입력과 출력
- 입력: `or/base-or-surgical-fire.yaml`(Sonnet 수정 결과, 검사 통과), `or/in-or-surgical-fire.json`, `or/changes-or-surgical-fire.yaml`. 정본 값은 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-surgical-fire`인 항목으로 확인합니다(읽기만).
- 수정 단계에서 문장·order·nuance·words가 이미 바뀌었습니다(예: 16.3 `I'll call for help while you stop ventilation and disconnect the circuit!`, 16.4는 식염수를 기도 쪽으로, 12.3 `I'll call it out every time before you activate it.`, order 16 줄 2). **검토 A가 적은 옛 값이 아니라 지금 base의 값**을 기준으로 바꾸세요.
- 만들 것
  - `or/kp_or-surgical-fire.py`: base를 읽어 `or/or-surgical-fire.yaml`을 쓰고, in-json의 keyPhrases 5줄과 seed(아래)를 바꾸고, changes에 `kp_common.append_changes`로 이어 적습니다.
  - `or/_verify_kp_or-surgical-fire.py`: 정본 keyPhrases 5줄을 메모리에서 바꿔 끼워 verify_one_theme를 돌립니다.
  - `or/_diff_kp_or-surgical-fire.py`: base와 결과를 비교합니다.
  - `or/seed-or-surgical-fire.yaml`: 메인 세션이 정본에 적용할 seed 변경 목록입니다. 항목마다 `situation`(0부터), `field`(`tagline`·`brief`·`goals`·`persona.sub`·`persona.mood`·`persona.personality`·`persona.speakingStyle`), `old`(지금 정본 값 그대로), `new`를 적습니다. goals는 목록 전체를 old·new로 적습니다. 정본에서 읽은 old가 정확한지 스크립트로 대조하세요.

## 지킬 것
- en을 바꾸는 keyPhrase는 정확히 5개입니다(K1 16.0, K2 16.1, K3 16.2, K4 18.0, K5 20.2). 1.1·6.1·9.1·10.1(산소를 낮출 수 있는지 묻는 요청 꼴)은 유지이고, BRIEF의 손대지 않을 목록과 그 밖의 keyPhrase en은 건드리지 않습니다. 18.1 `Cutting the oxidizer starves the fire.`도 en은 그대로 둡니다.
- 새 5문장은 v46 필드(tag·icon·why·decoy·distractorsKo·blank)를 모두 새 문장에 맞춰 다시 씁니다. 수정 단계는 keyPhrase 문장의 en을 건드리지 않았으니 지금 값은 옛 문장 기준입니다(16.1 why에 필드에 식염수를 붓는 설명이 남아 있을 수 있으니 새로 씁니다). 빈칸 정답 칸은 base 자리 그대로 둡니다(본보기의 `blank_at`). 주제의 빈칸 정답 칸 분포와 swap·context·slider 정답 칸 분포를 base보다 몰리게 하지 마세요.
- 새 5문장은 마취과 의사에게 알리거나(16.0), 도울 준비를 말하거나(16.1), 묻는(16.2·18.0·20.2) 꼴입니다. 오답이 간호사가 환기·회로·튜브·산소·삽관을 정하거나 직접 하는 말, 알리기를 늦추는 말, 식염수를 필드에 붓는 말, 확인 없이 꺼졌다고 안심시키는 말이 되지 않게 하세요. 그러면서도 오답 하나는 정답과 같은 모양(알림·질문 꼴)을 목표로 합니다.
- chunks를 다시 자른 9문장은 decoy가 새 조각 모양과 같은 자리·같은 모양인지, 끼워 넣어 ko에 맞는 다른 문장이 되지 않는지 다시 봅니다. 맞지 않으면 decoy만 고칩니다. decoy 기준을 넓혀 장면과 동떨어진 말로 바꾸지 마세요. 그 문장의 blank가 새 chunks와 어긋나지 않는지도 봅니다.
- 단어
  - K1: w-stop·w-disconnect·w-circuit의 example이 16.0이면 지금 base의 16.3(세 단어를 모두 쓰는지 확인)으로 옮기고 exKo를 16.3의 ko로 맞춥니다.
  - K2: w-remove의 example을 맞추고, **w-flood가 어느 문장(문장 en·order·nuance)에도 남지 않으면 은행에서 지웁니다**(changes에 word-remove).
  - K3·K4·K5: w-reestablish, w-shut·w-off, w-early·w-intubation·w-icu·w-transfer의 example·exKo를 새 문장에 맞춥니다. w-source·w-immediately처럼 옛 18.0에만 있던 단어가 남는 문장이 있는지 직접 셉니다.
  - 새 words에 넣을 id(w-flame·w-tube·w-saline 등)가 은행에 없으면 빼고, V2·V3(상황마다 서로 다른 단어 8개)을 확인합니다.
- order 연쇄: 16 줄 1(옛 16.0 꼴 → 알리기), 16 줄 2(base가 기도 쪽 식염수로 고쳤는지 보고 새 16.1과 맞춤), 16 줄 3(새 16.2와 어긋나지 않는지), 18 줄 1(`Anesthesia, cut the oxygen — shut off the source now!` → 새 18.0 꼴의 질문), 20 줄 3(`we may need…` → 질문 꼴). 바뀐 줄이 있으면 그 order의 why도 맞춥니다. 각 order의 첫 줄은 새 tagline에 대한 응답으로 이어져야 합니다.
- nuance: swap 16·swap 18의 오답(옛 16.1·18.0과 거의 같은 문자열)은 이제 keyPhrase가 아니므로 오답으로 둬도 됩니다. 다만 정답·note가 새 16.x·18.0과 어긋나지 않는지 봅니다. 18.0·18.1·18.2 오답에 벽 밸브(방 가스 공급)를 먼저 잠그는 말이 남았으면 고칩니다.

## seed (in-json만 고치고, 정본은 메인 세션이 고침)
- in-json의 keyPhrases 5줄과 함께 seed를 §9-1 표 값으로 바꿉니다. **선택 A: persona.sub를 뉘앙스 카드의 청자로 바꿉니다.** name·ageRange·gender는 그대로 둡니다.
  - persona.sub를 바꾸는 15상황: 집도의 2·3·12·14(`집도의`), 스크럽테크 0·4·5·8·11·13·17·19(`Scrub Tech / <지금 gender>`), 순회간호사 7·9·15(`Circulating RN / <지금 gender>`). 표에 적힌 personality·speakingStyle·mood도 함께 바꿉니다(15 mood `worried`, 17 mood `panic`).
  - persona.sub를 두는 상황: 1·6·10·16·18·20(마취과 의사). 16은 mood만 `worried`로 바꿉니다.
  - tagline을 바꾸는 상황: 0~9·11~20(20상황). **10은 바꾸지 않습니다.** 2의 새 tagline에는 수치(`three minutes`)가 없습니다.
  - 16·18: brief·goals를 표의 값으로 바꿉니다(알리고, 확인받고, 돕는다).
- **상황 제목(title)은 하나도 바꾸지 마세요.**
- 표가 sub만 적고 personality·speakingStyle을 적지 않은 상황(예: 0·4·8·9·11·13의 personality, 7의 mood)에서 지금 값이 옛 역할(학습자 쪽)을 묘사하면, 새 역할에 맞는 짧은 값을 제안해 seed 파일에 넣고, 돌려줄 말에 「§9-1에 없던 제안 값」으로 따로 적으세요.
- **seed가 바뀌는 20상황(10을 뺀 전부)의 nuance(context 장면의 who·en·why, swap who·note, slider cue·why), order 4줄과 why, 문장 why·오답을 모두 읽으세요.** 새 역할과 거꾸로 말하는 곳이나, 바뀐 상대를 그 사람 앞에서 3인칭으로 부르는 곳을 lesson 파일에서 고칩니다. 대상은 말로 하는 부분(문장 en·ko, 오답, order 줄, nuance 보기·정답)입니다. why·note는 학습자에게 주는 설명이라 3인칭이 괜찮지만, 역할을 거꾸로 적은 why는 고칩니다. check()는 옛 문자열만 잡으므로 직접 읽어야 합니다. 장면마다 화자가 섞인 context는 새 역할과 모순되지 않으면 둡니다.
- 바뀐 상대(새 persona)
  - 2·3·12·14 → 집도의. 학습자(스크럽·순회)가 집도의에게 말하는 장면이 됩니다. 이 상황의 말하는 부분에 「집도의」·`the surgeon`이 3인칭으로 남아 있으면 고칩니다. 12.3 `I'll call it out every time before you activate it.`이 새 12 persona(보비를 달라며 시작하려는 집도의)와 맞는지 봅니다. 3은 집도의가 보비를 드레이프에 내려놓으려는 장면, 14는 타임아웃을 서둘러 넘기려는 장면입니다.
  - 0·4·5·8·11·13·17·19 → 스크럽테크(학습자는 순회·책임 간호사로 브리핑·확인·지시하는 쪽). 17·19는 당황해 지시를 구하는 쪽입니다.
  - 7·9·15 → 순회간호사(학습자는 스크럽으로 보고·요청하는 쪽). 15는 연기를 보고 머뭇거리는 쪽이고 학습자가 불을 알리고 끄기 시작합니다.
  - 1·6·16·18·20 → 마취과 의사 그대로, tagline만 바뀜. 이 상황의 말하는 부분에 「마취과」·`Anesthesia,`처럼 상대를 3인칭이나 호칭으로 부르는 곳이 새 tagline 흐름과 어긋나지 않는지 봅니다(위기에서 이름 대신 직함으로 부르는 호격은 둬도 됩니다).

## 지킬 것 — 오답과 안전
- BRIEF의 "v46 필드 기준"을 지킵니다. 오답 어미는 정답과 같은 격식(해요체·합쇼체)으로 쓰고, 오답에만 나오는 어미·표지(합쇼체, `~답니다`·`~랍니다`, `~려고`, `~만`·`절반`)를 만들지 않습니다. 검토 B가 합쇼체 오답을 27칸에서 0칸으로, 관형절 앞 단계 꼴(「부을 생리식염수를 따세요」 등)을 크게 줄였으니 다시 늘리지 마세요. 오답에만 나오는 어간은 5회 이하, W18·W19에 걸리지 않게 합니다.
- 확인·위기 문장의 오답은 「안전 우선, 하나는 같은 모양」을 따릅니다. 검토 B가 오답 둘 다 사실문으로 남긴 문장은 그대로 둡니다.
- 이 주제의 안전 기준: 화재 대응(알리기, 끄기, 타는 물질 떼어 내기, 도움 요청)을 늦추거나 준비·찾기·확인으로 바꾸는 오답, 식염수를 기도가 아닌 곳에 붓게 하는 오답, 간호사가 산소·튜브·기도·삽관을 직접 정하는 오답, 방의 가스 공급(벽 밸브)을 첫 단계로 잠그게 하는 오답, 확인 없는 안심, 보고·호출 대상을 바꾸는 오답은 쓰지 않습니다.
- 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다(새 persona 기준). 역할어를 넣지 않는 것이 가장 안전합니다.

## 검증 (BRIEF 순서)
1. `kp_or-surgical-fire.py` 실행, `check()` 통과(W18·오답 전용 어간 5회 상한·빈칸 정답 칸 분포도 assert로 넣으세요).
2. `_verify_kp_or-surgical-fire.py or/or-surgical-fire.yaml`: 위반 0·경고 0, 바꿔 끼운 keyPhrase 5/5.
3. `cd ROOT/wip/kp-2026-12-04 && python3 ../icu-or-rest/kpcheck.py or-surgical-fire`: 고친 in-json 기준 63/63.
4. `_diff_kp_or-surgical-fire.py`: KP en 변경 정확히 5, KP chunks 변경은 그 5와 재절단 9문장뿐. 그 밖에 바뀐 필드를 모두 출력합니다.
5. 같은 스크립트를 두 번 돌려 결과 yaml·in-json·changes·seed 파일이 같은지(재실행 가능) 확인합니다.
6. seed 파일의 old가 정본 값과 모두 같은지 확인합니다.

## 돌려줄 말 (한국어, 구조화)
- 검증 1~6 결과 한 줄씩
- 새 5문장의 `en | ko | 오답1 | 오답2 | decoy | blank(정답과 선택지) | tag·icon`
- decoy·blank를 고친 재절단 문장 목록과 새 값(그대로 둔 문장은 맞는 새 조각과 틀린 조립문을 한 줄씩)
- seed가 바뀌는 상황에서 nuance·order·why·오답을 고친 곳 목록과 이유(고칠 곳이 없던 상황도 한 줄씩)
- 지운 단어, 옮긴 예문, changes 추가 건수
- seed 파일 요약(상황별로 바뀌는 필드), 「§9-1에 없던 제안 값」 목록과 이유
- 정본에서 부르는 쪽이 고칠 것: keyPhrases 5줄(옛 → 새)
