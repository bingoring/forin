"""OR 묶음 13 Fable 독립 리뷰 지시문 넷을 만든다(2026-12-08). 묶음 12 gen_fable.py 꼴.
    python3 gen_fable.py  → fable-<주제>-<1|2>.md
"""
import io, os

HERE = os.path.dirname(os.path.abspath(__file__))
WD = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content'
K = 'tools/wip/kp-2026-12-08'

COMMON_HEAD = """## 역할
당신은 독립적이고 적대적인 콘텐츠 리뷰어입니다. 이 값들을 쓰지 않았습니다. 작성자가 과신했다고 가정하세요. **기본값은 의심(refute)**입니다. 결함이 아니라고 확신할 수 없으면 결함으로 보고합니다. 파일은 읽기만 하고 고치지 마세요. git 커밋도 하지 마세요.

## 프로젝트 컨텍스트
forin은 한국인 간호사가 미국 병원 직무 영어를 배우는 앱입니다. 수술실(OR) 주제 `{t}`({desc})의 학습 콘텐츠를 검토합니다. 학습자는 수술실·회복실 간호사이고, 상황마다 상대(persona)가 있습니다. tagline은 상대 캐릭터가 대화 화면에서 하는 첫 대사이고, 서버 롤플레이 프롬프트에도 들어갑니다. 문장마다 학습 카드 필드가 있습니다.
- `distractorsKo` 듣고 뜻 고르기의 한국어 오답 둘
- `blank` 빈칸 채우기의 정답과 선택지 넷
- `decoy` 청크 조립 풀에 섞이는 틀린 조각 하나
- `why` 그 말을 왜 그렇게 하는지
- `tag`·`icon`
- 상황마다 `nuance`(slider·context·swap)와 `order` 순서 배열 카드(4줄)

이 값 대부분은 독립 검토(검토 B)를 거쳤습니다. 이번에 검토할 것은 다음과 같습니다.
{scope}

**이번 리뷰어가 맡는 범위: 상황 {lo}~{hi}.** 이 범위 밖의 상황은 맥락 확인용으로만 읽고 보고하지 않습니다. 다른 리뷰어가 나머지 범위를 맡습니다.

## 검토 범위 (작업 디렉터리 `{wd}`)
- 검토 대상 목록: `{k}/REVIEW-input-{t}-{n}.md`(상황 {lo}~{hi} 나눔본). 상황마다 새 seed(바뀐 필드와 옛 값), 문장의 지금 값과 검토 B가 본 옛 값, decoy를 자리마다 넣어 읽은 문장이 있습니다.
- 사실문 오답 목록: `{k}/B-facts-{t}.md`(범위 안의 상황만 봅니다)
- 최종 파일(필요하면 전체 맥락 확인): `{k}/merge/{t}.yaml`
- 결정과 근거: `{k}/BRIEF.md`, `tools/wip/icu-or-rest/prompts/batch13/owner-decisions.md`, `tools/wip/icu-or-rest/or/fix-{t}-A.md` §0(원문 대조)·§9
- 검토 제외: 오너가 결정한 keyPhrase 문장의 en 자체와 오너가 승인한 seed 값의 방향. 다만 en·seed가 사실과 다르거나 위험하면 「오너 확인」으로 따로 적어도 됩니다. 단어 은행은 아래에 적은 항목만 봅니다.

## 메인 세션이 특히 다시 봐 달라고 표시한 값
{focus}

## 기준 (리뷰어의 취향이 아니라 이 기준으로 판정)
- `tools/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절 전부(파일럿에서 배운 것, 흔한 실수 포함)
- `tools/pipeline/TASK.md`의 "B — 덧붙여 지킬 것" 절과 그 아래 실패 목록 전부. 2026-11-24 "확인·위기 문장의 오답 모양: 안전 우선, 하나는 같은 모양 목표"를 포함합니다.
- `tools/pipeline/REVIEW.md`의 "v46 보강 검토" 절 1~6·8
- 미국 병원 관행(AORN·ASA·AHRQ·NPIAP 등). 사실 판정이 원문 확인 없이 기억에 기댄 것이면 그렇게 적으세요.

## 사냥 대상 (항목마다 상황.문장 번호 인용)
- [ ] 안전: {safety}
- [ ] 역할: seed가 바뀐 상황에서 문장·why·뉘앙스(cue·scene who·swap who)·order가 새 상대와 맞는가. 상대를 그 사람 앞에서 3인칭으로 부르거나, 역할을 거꾸로 말하는가. **새 tagline을 새 상대가 학습자에게 첫마디로 할 수 있는가, 학습자의 첫 keyPhrase와 order 첫 줄로 자연스럽게 이어지는가, 학습자가 이어서 할 말을 먼저 하지 않는가.** persona의 personality·speakingStyle이 학습자를 묘사하지 않는가.{role_extra}
- [ ] 새 keyPhrase: {kp_hunt}
- [ ] 정답 둘: 오답이 정답과 같은 뜻인가(실제로 같은 행동·같은 경고를 말하면 정답 둘). 빈칸 선택지 가운데 장면에서 맞는 것이 또 있는가. decoy를 넣은 조립이 ko에 맞는 다른 문장이 되는가.
- [ ] distractorsKo ①~⑥: 틀 유지(한두 군데만 바꿈), 길이 1.25배·3자 이내, 바꾼 자리가 en에서 들림, 뜻이 분명히 다름, 뒤집기·부정 아님, 안전. 오답 둘 다 사실문이면 같은 모양으로 쓸 수 있었는지, 두 사실문이 서로 같은 말을 되풀이하지 않는지.
- [ ] decoy: 다시 자른 chunks의 어느 자리에 넣어도 모양이 맞는가, 장면과 동떨어진 말이나 같은 낱말 되풀이로 걸러지지 않는가, 넣어 읽은 문장이 위기 장면에서 처치를 대신하는 지시가 되지 않는가.
- [ ] 빈칸: 같은 품사, 같은 분야의 틀린 말, 관사·문법으로 걸러지지 않음, 새 chunks와 어긋나지 않음, 넣어 읽으면 위험한 지시가 되지 않음.
- [ ] why: 사실인가, ko를 되풀이하지 않는가, 새 문장·새 seed와 맞는가.
- [ ] order: 인접 교환(1↔2, 2↔3, 3↔4)이 모두 부자연스러워 순서가 하나로 정해지는가, 줄이 앞 줄을 가리키는 말로 묶였는가(And·Also·Then ✕), 조건·시간 묶음이 행동을 미루지 않는가.
- [ ] 사실문 오답(B-facts와 새로 쓴 사실문): 그 문장 자체가 사실인가(틀린 사실을 정답처럼 보이는 문장으로 가르치지 않는가), 위험한 행동을 권하지 않는가.
- [ ] 모양 단서: 오답 어미가 정답과 다른 계열(합쇼체·`~답니다·~랍니다`)이라 걸러지는가. {shape}

## 출력
`{k}/REVIEW-fable-{t}-{n}.md`에 저장하고, 최종 메시지에도 같은 내용을 적습니다. 사람용 인사말은 쓰지 않습니다. 한국어로 씁니다. **결과 파일은 찾은 것이 생길 때마다 이어 써서, 도중에 멈춰도 그때까지의 결과가 남게 하세요.**
- finding마다 `[SEVERITY]`(CRITICAL / HIGH / MEDIUM / LOW / NIT), `상황.문장`(또는 `order N`, `뉘앙스 N·j`, `tagline N`, `persona N`), 무엇이 왜 문제인지, 제안 값(구체적으로 — 고친 뒤에도 V20 길이 규칙과 오답 전용 어간 5회 상한을 지킬 수 있게)
- 확신하는 결함만 보고합니다. 찾아봤지만 잘 처리된 부류는 한 줄씩 남깁니다(무엇을 점검했는지 알 수 있게).
- seed가 바뀐 범위 안의 상황마다 따로 절을 두어 「tagline·persona 그대로 / 고침(제안 값)」과 「문장·뉘앙스·order 역할 맞음 / 고칠 곳」을 한 줄씩 판정합니다.
- 마지막에 "종합 판정" 한 줄.
"""


# 주제별 값(scope·safety·role_extra·kp_hunt·shape)과 FOCUS는 kp 교체 결과를 본 뒤 채운다.
ESU = None
HYPO = None
FOCUS = {}

if __name__ == '__main__':
    assert ESU and HYPO and FOCUS, '주제별 값을 먼저 채운다'
    for base, n, lo, hi in [(ESU, 1, 0, 10), (ESU, 2, 11, 20), (HYPO, 1, 0, 10), (HYPO, 2, 11, 20)]:
        t = base['t']
        text = COMMON_HEAD.format(wd=WD, k=K, n=n, lo=lo, hi=hi, focus=FOCUS[(t, n)], **base)
        io.open(os.path.join(HERE, f'fable-{t}-{n}.md'), 'w', encoding='utf-8').write(text)
        print(f'fable-{t}-{n}.md', len(text))
