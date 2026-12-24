"""Sonnet 수정 지시문을 만든다: python3 gen_fix.py → fix-<주제>.md (주제별 절은 SPEC)."""
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch15-b578c0/server/content/tools"
OTHER = {"or-anaphylaxis": "or-pacu-emergence", "or-pacu-emergence": "or-anaphylaxis"}
BDOC = {
    "or-anaphylaxis": "`fix-or-anaphylaxis-B.md`와 값을 모두 넣은 사본 `_reviewB_or-anaphylaxis_after.yaml`",
    "or-pacu-emergence": "`fix-or-pacu-emergence-B.md`와 `fix-or-pacu-emergence-B2.md`(아래 설명), 값을 모두 넣은 사본 `_reviewB2_or-pacu-emergence_after.yaml`",
}
KPEN = {
    "or-anaphylaxis": "1.1·5.0·6.1·8.1·9.1·9.2·12.1·13.2·15.0·15.1·16.0·16.1·16.2·17.2·18.2·19.0·19.1·19.2·20.1",
    "or-pacu-emergence": "2.2·6.2·8.2·9.2·11.2·16.0·18.0·18.1·20.1",
}
NEN = {"or-anaphylaxis": 19, "or-pacu-emergence": 9}
SPEC = {
"or-anaphylaxis": """
### 검토 A(`fix-or-anaphylaxis-A.md`)에서 넣을 것
- 단어 §3의 19건, slider·swap §4-1의 15건, context §4-2, 비keyPhrase 문장 §5-1(en 13문장, ko만 4문장, 1.3·2.1의 words), keyPhrase ko §5-2의 13문장, why §5-4(앞의 두 표). distractorsEn의 품사가 다른 37단어(§7)는 LOW라 넣지 않고 OR 일괄 정비로 넘깁니다.
- 값은 검토자가 남긴 데이터 `_reviewA_or-anaphylaxis_vals.py`에서 가져와도 됩니다. 표와 데이터가 다르면 표를 따르고 돌려줄 말에 적으세요.
- **17.3만 A의 값을 쓰지 않습니다**(작업 세션이 정함, 결정 요청서가 압박 시작 기준을 17.3 문장에도 넣기로 했기 때문): en `Start chest compressions if systolic is under 50, even with a pulse.` · chunks `["Start", "chest compressions", "if systolic is under 50", ", even with a pulse", "."]` · words `[w-chest, w-compression, w-pulse]` · ko 「수축기 혈압이 50 아래면, 맥박이 있어도 흉부 압박을 시작하세요.」 · goal 1 · why 「맥박이 없을 때만이 아니라, 맥박이 있어도 수축기 혈압이 50 아래면 바로 압박을 시작해요. 마취과가 부르면 바로 움직여요.」. `w-disappear`는 쓰임이 0이 되니 카드를 지우고 changes에 `word-remove`로 적습니다.
- **유지하는 17.0·4.2·15.2의 보완은 반드시 넣습니다**(결정에 붙은 조건): why는 §5-4의 첫 표, order 17·4·15는 B 사본의 값입니다. B 사본의 값에 다음이 남아 있는지 확인하고, 없으면 A §5-5의 완결 값을 넣으세요. 17은 맥박이 남은 채로 압박을 시작하는 말로 끝난다. 4에는 「피부가 깨끗해도 안심할 수 없다」가 있다. 15는 도움 요청이 맨 앞이다.
- order 15의 첫 줄은 `Anesthesia says it's anaphylactic shock — please call for help right now.` · 「마취과가 아나필락시스 쇼크래요. 지금 도움을 불러 주세요.」입니다.
- `w-line`의 예문은 8.1이 다음 단계에서 바뀌므로 지금 새 8.3으로 옮깁니다(A §11).
- A §11(교체 단계용 값)과 §5-4의 「교체 단계에서 넣는 why」는 다음 단계의 몫입니다.

### 두 검토가 겹치는 곳
- 비keyPhrase 13문장의 en·chunks·words·ko·goal·why는 A(17.3은 위 값)를, tag·icon·decoy·distractorsKo·blank는 B를 따릅니다.
- order는 B 사본의 값을 따릅니다. B가 A의 HIGH 여덟(1·3·7·14·15·17·18·20)이 풀렸다고 확인했습니다. 14의 넷째 줄은 B의 `any of those three`를 씁니다(A의 `any of them`은 3·4줄을 바꿔 읽어도 자연스러움).

### 검토 B 사본을 쓰는 법
- 사본에는 A의 문장 값(en 13문장, ko 17문장, 4.2·15.2·17.0의 why, 17.3은 위 값)과 새 v46 필드, 단어 카드 47개(예문·exKo, `w-disappear` 삭제)가 들어 있습니다. **A의 나머지 why(§5-4 둘째 표), 단어 §3, 뉘앙스 §4-1·§4-2, 1.3·2.1의 words는 사본에 없으니** A 문서에서 넣으세요.
- 사본의 변경 목록은 `_reviewB_or-anaphylaxis_changes-merged.yaml`(원래 36건 + 43건)입니다. 이 43건을 `changes-or-anaphylaxis.yaml`에 더한 뒤 A의 나머지 변경을 적으세요.
- 사본의 `anesthesia` 단어 카드 ko는 옛 값입니다. A 문서의 값으로 넣으세요.
- 되풀이 상한(W19)에 닿은 어간이 14개입니다(적으·적어·앞서·들어·바로·따로·남은·알람·두세·지금·소리·더·사람·혈압, 모두 5회). 오답을 직접 써야 하면 이 어간을 피하세요.
""",
"or-pacu-emergence": """
### 검토 A(`fix-or-pacu-emergence-A.md`)에서 넣을 것
- 단어 §3의 30건과 §3-2(예문을 가는 카드 25장, exKo만 바꾸는 카드), 뉘앙스 §4-1·§4-2, 비keyPhrase 문장 §5-1(S1~S20), keyPhrase ko §5-2의 9문장, why §5-4.
- 값은 검토자가 남긴 데이터 `_reviewA_or-pacu-emergence_s2.py`에서 가져와도 됩니다. 표와 데이터가 다르면 표를 따르고 돌려줄 말에 적으세요.
- `w-eight` 카드는 지웁니다(W30). 6.0의 words에서 빼고, changes에 `word-remove`로 적습니다.
- 18.3의 words에 `w-respiratory`를 더합니다(C1).
- why §5-4 가운데 「새 en」이라고 적힌 9문장(2.2·6.2·8.2·9.2·11.2·16.0·18.0·18.1·20.1)과 20.1의 words는 다음 단계의 몫입니다.
- §10의 제안 둘(seed 13 goals 1, seed 7 goals 2)은 넣지 않습니다.
- §3-2에서 예문을 새 keyPhrase(en이 바뀌는 9문장)로 옮기는 카드는 다음 단계의 몫입니다. 지금은 옛 예문을 둡니다. 비keyPhrase 새 문장으로 옮기는 카드는 지금 옮깁니다.

### 두 검토가 겹치는 곳
- 비keyPhrase 18문장의 en·chunks·words·ko·goal·why는 A를, tag·icon·decoy·distractorsKo·blank는 B를 따릅니다.
- order는 B2 사본의 값을 따릅니다. A의 HIGH 셋(12·15·17)은 풀렸다고 확인됐습니다.

### 검토 B가 두 문서입니다
- `fix-or-pacu-emergence-B.md`(276건)를 다른 검토자가 처음부터 다시 읽고 56건을 고쳤습니다(`fix-or-pacu-emergence-B2.md`). **같은 자리에 두 값이 있으면 B2가 우선합니다.** 값은 두 문서를 모두 넣은 사본 `_reviewB2_or-pacu-emergence_after.yaml`에서 가져오고, 앞 사본(`_reviewB_…_after.yaml`)은 쓰지 마세요.
- 사본에는 A의 문장 값(en 18문장, ko 11문장)과 why 32개, 단어 exKo 18개가 들어 있습니다. **A의 나머지 단어 값(§3·§3-2), 뉘앙스(§4-1·§4-2), 18.3의 words, `w-eight` 삭제는 사본에 없으니** A 문서에서 넣으세요. 사본의 why가 A §5-4와 다르면 A의 값을 쓰되, 7.2의 「환자가 비지 않게」를 고친 것은 B의 값입니다.
- 사본의 변경 목록은 `_reviewB2_or-pacu-emergence_verify/changes-or-pacu-emergence.yaml`(원래 46건 + 47건)입니다. 이 47건을 `changes-or-pacu-emergence.yaml`에 더한 뒤 A의 나머지 변경을 적으세요.
- **작업 세션이 정한 값 넷(사본과 다름, 이 값을 넣으세요):**
  - 17.1 오답 1: 「삽관 전에 산소를 채웁시다.」(사본의 「산소를 더 올립시다.」는 재삽관을 산소로 바꾼 말)
  - 17.4 오답 1: 「기도를 보호하면서 산소를 더 올립시다.」(지금 값은 기도 보호를 산소로 바꾼 말)
  - 19.1 오답 2: 「혈당을 재는 동안 호흡수를 셉시다.」(사본의 「혈당, 산소, 체온을 확인합시다.」는 나열 항목 하나를 옆 항목으로 바꾼 말이라 기준에서 실패)
  - 19.3 빈칸: answer `normal` · sterile / scheduled / normal / padded(지금 보기의 `low`·`high`는 "both look low"라는 거꾸로 된 보고가 됨)
  - 검사(V20·W18·W19)에 걸리면 뜻을 지키면서 다듬고, 다듬은 값을 「직접 쓴 값」에 적으세요.
- 되풀이 상한(W19)에 닿은 어간: 숨·살펴·말합·산소·반응·점점(모두 5회).
""",
}


def make(t):
    o = OTHER[t]
    return f"""당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 수정 담당입니다. 지시서 `ROOT/pipeline/FIX.md`(맨 위 공통 절, "v46 보강 수정" 절, 맨 아래 "한 번에 저작 수정" 절)를 읽으세요. 기준은 `ROOT/lesson_author_brief.md`의 v45 두 절, v46 절, 결정 11 절, 수정 모드 절입니다.

## 경로 (중요)
- ROOT = `{ROOT}`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃과 다른 worktree에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = {t}
- 같은 폴더에서 다른 에이전트가 동시에 {o}를 고칩니다. 새 파일 이름에는 반드시 `{t}`를 넣고, 다른 주제의 파일과 주제 이름이 없는 공용 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요. 하위 에이전트도 띄우지 마세요.
- 저작 단계의 `add_*`·`build_*`·`run.sh`와 검토 단계의 `_review*`를 실행하거나 고치지 마세요(옛 데이터로 덮어쓸 수 있습니다). 읽기는 괜찮습니다.

## 고칠 파일
- `{t}.yaml`과 `changes-{t}.yaml`. **고치기 전에 `{t}.pre-fix.yaml`, `changes-{t}.pre-fix.yaml`로 복사해 두고**, 스크립트 `fix_{t}.py`가 pre-fix 파일을 읽어 결과를 쓰게 하세요(다시 돌려도 결과가 같게). 새 값은 `fix_{t}_data_N.yaml`에 나눠 씁니다.
- YAML에서 `on`·`off`·`yes`·`no`·`true`·`false`·`null`처럼 다른 형으로 읽히는 낱말은 따옴표로 감싸세요. 다 고친 뒤 모든 목록 필드에 불리언이나 문자열 `True`·`False`·`None`이 없는지 스크립트로 찾으세요(`ok` 필드의 불리언은 정상).

## 목록과 우선순위
- 검토 A: `fix-{t}-A.md`(§1~§8), 검토 B: {BDOC[t]}.
- keyPhrase와 seed는 결정 요청서 `../prompts/batch15/owner-decisions.md`의 권고 값대로 확정됐습니다(중재자(자동) 결정, 2026-12-22).
- A와 B가 같은 자리에 다른 값을 냈으면 안전한 쪽을 고르고, 그다음 v46 필드(tag·icon·decoy·distractorsKo·blank·order)는 B를, 단어·뉘앙스·문장 en·ko·chunks·words·why는 A를 따릅니다. B가 why를 고친 문장에 A의 why가 없으면 B를 씁니다.
{SPEC[t].strip()}

## 이번 단계에서 하지 않는 것(다음 단계인 Opus 교체의 몫)
- **keyPhrase 문장의 en·chunks를 절대 바꾸지 마세요.** en {NEN[t]}문장({KPEN[t]}) 교체와 chunks 다시 자르기는 다음 단계가 합니다. 이 {NEN[t]}문장의 ko·why·v46 필드도 지금은 B 사본 값 그대로 둡니다.
- 그 {NEN[t]}문장을 example로 쓰는 단어의 example·exKo, seed(tagline·persona·brief·goals·skills·title).
- **새 tagline과 새 상대는 이미 정해졌습니다**(`ROOT/wip/kp-2026-12-22b/or/seed-{t}.yaml`의 `new`). 새로 쓰거나 고치는 오답·빈칸·order가 이것과 맞아야 합니다. 상대가 말한 상황을 학습자가 되풀이하지 않고, 상대가 이미 말한 것을 오답이 말해 정답이 둘이 되지 않게 하세요.

## 할 일
- 우선순위: 안전 → 사실·범위 → 역할이 어긋난 곳 → 정답 둘 → 나머지 전부. 틀렸다고 판단한 항목만 이유를 적고 건너뛰세요.
- 문장 en·ko를 바꾸면 그 문장을 example로 쓰는 단어의 example·exKo도 맞추고 `changes-{t}.yaml`에 적으세요. 이미 있는 항목과 (kind, situation, index 또는 id)가 같으면 그 항목의 fields와 why에 합치고, 없을 때만 새로 더합니다. 단어나 태그를 바꾸면 상황마다 서로 다른 단어 8개(V3), 뉘앙스 word가 문장에 있는지(V15), 쓰임 0인 단어를 확인하세요.
- 용어: `draw up`은 「뽑아 두다」, `code cart`·`crash cart`는 「응급 카트」, 부서를 가리키는 `anesthesia`는 「마취과」입니다. 정답 ko만이 아니라 오답·why·order ko·예문 ko까지 찾아 맞추세요.
- 두 검토가 값을 주지 않은 자리에 새 오답을 써야 하면, 정답과 같은 문형·어미·비슷한 길이로 쓰고 하나는 정답 길이 이하로 씁니다. 감싼 사실 청유(「~점을 기억합시다」), 도움·처치·보고를 늦추는 말, 간호사가 약·산소 농도·기도 계획·진단을 혼자 정하는 말, 확인 전 안심, 대화 상대를 그 사람 앞에서 3인칭으로 부르는 말, 출처를 모르는 새 임상 사실은 쓰지 않습니다. 오답에만 나오는 어간은 5회까지입니다(W19). 빈칸 낱말은 3회까지입니다(W18).
- 빈칸 정답 칸, swap·slider·context의 정답 위치는 B 사본(뉘앙스는 A의 값)의 자리를 그대로 둡니다.
- 장면과 동떨어진 decoy는 OR 전 주제 일괄 정비로 넘깁니다. B가 고치라고 한 것만 고치세요.
- 끝나면 `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/{t}.yaml`이 위반 0건 `==> 통과`가 될 때까지 고치고 W18~W21 경고도 0으로 맞춥니다. 이어서 `cd ROOT/wip/icu-or-rest && python3 kpcheck.py {t}`가 63/63인지 확인하세요.
- 고치기 전과 후를 필드 단위로 비교해 바뀐 것 전부를 `_fixcheck_{t}.txt`에 출력하고 목록의 항목과 하나씩 대조하세요. keyPhrase 63문장의 en·chunks 변경이 0인지도 이 스크립트로 확인하세요.

## 돌려줄 말 (한국어, 구조화)
- 반영한 항목 수(A·B 각각), 건너뛴 항목과 이유, 다음 단계로 넘긴 항목, changes 건수, 검사 결과 한 줄, kpcheck 결과
- 오답 둘 다 사실문인 문장 수, 빈칸 정답 칸 분포, 길이 규칙 위반 수, 불리언 찾기 결과, 용어(「마취팀」·「코드 카트」) 잔여 0 확인
- **두 검토의 값이 아니라 직접 쓴 값 전부**(문장 번호, 필드, 값). 독립 리뷰 범위를 정하는 데 씁니다.
- A와 B가 부딪쳐 고른 값과 이유, order에서 이웃한 두 줄을 바꿔 읽어도 자연스러운 곳이 남았으면 그 자리
"""


if __name__ == "__main__":
    for t in SPEC:
        s = make(t); io.open(os.path.join(HERE, f"fix-{t}.md"), "w", encoding="utf-8").write(s); print(t, len(s))
