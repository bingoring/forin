"""or-sterile-field는 keyPhrase en을 바꾸지 않으므로 정본 seed(nurse/topics/or.yaml)의 keyPhrases를 그대로 써서 verify_one_theme를 돌린다.
(검사기는 seed에서 keyPhrases만 읽고 persona·tagline은 읽지 않는다 — 새 seed 값은 메인 세션이 정본에서 고친다.)
    python3 _verify_kp_or-sterile-field.py or/or-sterile-field.yaml"""
import sys, yaml
TOOLS = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools'
sys.path.insert(0, TOOLS)
import verify_one_theme as vot
assert vot.__file__.startswith(TOOLS + '/'), vot.__file__

KP = {'or-sterile-field': {}}  # 바꿔 넣을 keyPhrase 없음(63문장 유지)

theme = yaml.safe_load(open(sys.argv[1]))['theme']
assert theme in KP, theme
rc = vot.main('or', sys.argv[1])
print(f'  (메모리에서 바꿔 넣은 keyPhrase 0/{len(KP[theme])}건 — 이 주제는 keyPhrase en을 바꾸지 않음, 정본 keyPhrases 그대로 V4 대조)')
sys.exit(rc)
