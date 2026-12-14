"""A 검토(or-regional-spinal) §7 표 — distractorsEn 품사가 다른 것·은행 단어와 겹치는 것. 읽기 전용. 대안은 _alt.py NEW_DEN(길이·불쾌·은행 확인 끝)."""
import re, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
D = yaml.safe_load(open(HERE / 'or-regional-spinal.yaml')); W = {w['id']: w for w in D['words']}
src = open(HERE / '_reviewA_or-regional-spinal_alt.py').read()
NEW_DEN = eval(re.search(r"NEW_DEN = (\{.*?\n\})", src, re.S).group(1))
ANS = dict(back='명', hold='동', same='형', block='명', even='형', track='동', heart='명', everything='대', through='전', percent='명',
  together='부', slow='형', fluid='명', drop='동', far='부', down='부', after='전', too='부', full='형', interval='명', worse='형',
  okay='형', drift='동', local='명', switch='동', comfort='명', both='한정', grab='동', where='부', possible='형', steady='형')
ANS['while'] = '명·접'; ANS['twitch'] = '동'
OLD = dict(black='형', hood='명', some='한정', ever='부', seven='수', tract='명', heard='동 과거', everywhere='부', thorough='형', throw='동',
  perfect='형', tougher='형', tether='명·동', slot='명', fluent='형', drug='명, 은행 단어', fair='형', fur='명', dawn='명', town='명', white='형',
  alter='동', offer='동', two='수', tool='명', fool='명, 놀림말', internal='형', nurse='명', ocean='명', thrift='명', vocal='형', loyal='형',
  swatch='명', twitch='동, 은행 단어', comfit='명, 드문 말', comport='동, 드문 말', crack='동·명, 속어 뜻', either='한정, either side = 양쪽', grasp='동, 같은 뜻',
  wherever='부, 비슷한 뜻', plausible='형, 비슷한 뜻', sturdy='형, 비슷한 뜻', blank='형·명', foul='형', precinct='명', hearth='명', everyone='대',
  pack='명', fold='동', sane='형', each='한정', grind='동', there='부', positive='형', shady='형', slim='형', flood='명', drip='동', wheel='명', worth='형', oval='형', draft='명·동',
  interview='명', switch='동, 은행 단어', twist='동')
bank = {w['en'].lower() for w in D['words']}
over = [(w['en'], o) for w in D['words'] for o in w['distractorsEn'] if o.lower() in bank]
rows = []
for wid, new in NEW_DEN.items():
    en = W[wid]['en']; old = W[wid]['distractorsEn']
    olds = ' · '.join(f"{o}({OLD.get(o, '?')})" if o not in new else o for o in old)
    rows.append(f"| {en}({ANS[en]}) | {olds} | {' · '.join(new)} |")
out = '\n'.join(rows) + f"\n\n{len(rows)} rows\n은행 단어와 겹치는 지금 오답: {over}\n"
open(HERE / '_reviewA_or-regional-spinal_pos.txt', 'w').write(out); print(out)
