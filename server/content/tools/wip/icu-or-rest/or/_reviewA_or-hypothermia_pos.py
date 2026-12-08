"""A 검토(or-hypothermia) §7 표 — distractorsEn 품사가 다른 것. 읽기 전용. 대안은 _alt.py의 NEW_DEN(길이·불쾌 확인 끝)."""
import re, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
D = yaml.safe_load(open(HERE / 'or-hypothermia.yaml')); W = {w['id']: w for w in D['words']}
src = open(HERE / '_reviewA_or-hypothermia_alt.py').read()
NEW_DEN = eval(re.search(r"NEW_DEN = (\{.*?\n\})", src, re.S).group(1))
NEW_EN = {'w-gentle': 'gently'}
# 이 주제 문장에서 쓰인 꼴의 품사
ANS = dict(check='동', maximal='형', maximized='형·분사', **{'back off': '동', 'go under': '동', 'set up': '동', 'right away': '부'},
  gently='부', need='동', monitor='동', keep='동', place='동', cold='형', fast='부', cover='동', add='동', during='전',
  surgery='명', long='형', higher='형', every='한정', soon='부', close='부', begin='동', first='부', ready='형', child='명',
  lose='동', adult='명', early='부', closely='부', small='형', prone='형', arrive='동', run='동', down='부', open='형',
  abdomen='명', major='형', above='전', degree='명', lower='동', hit='동', team='명', low='형', increase='동', high='형',
  handle='동', heart='명', climb='동', exposed='형·분사', uncovered='형·분사', appropriate='형', fluid='명',
  throughout='부', target='명', shiver='동', medication='명', saturation='명', despite='전', underlying='형', arrest='명',
  sign='명', core='명사 앞', blanket='명', overheat='동')
ANS_ID = {'w-trendv': '동', 'w-trend': '명'}
OLD = dict(chick='명·속어', cheek='명', maximum='명·형, 정답과 같은 뜻', minimize='동 원형', **{'back up': '동, 정답과 겹침', 'black off': '없는 말', 'go out': '동, 의식을 잃다', 'bright day': '명사구', 'throw out': '동사구'},
  gentry='명', jungle='명', knee='명', nerd='명·놀림말', motor='명', keel='명', plane='명', plate='명', cord='명', gold='명',
  fact='명', fist='명', setback='명', coven='명, 드문 말', odd='형', dueling='동명사', surgical='형', along='전·부', hiker='명', hire='동',
  ivory='명', query='명', son='명', clone='명·동', begone='감탄사, 고어', forced='형·분사', reedy='형, 드문 말', reader='명', chide='동, 드문 말',
  loose='형', louse='명', adopt='동', adept='형', earn='동', closet='명', smell='동·명', shall='조동', phone='명', prune='명·동',
  arrow='명', rug='명', gown='명', often='부', abduct='동', abnormal='형', mayor='명', abuse='명·동, 민감', deprive='동',
  lover='명, 민감', power='명', hip='명', hat='명', tame='형·동', law='명', row='명', increment='명', hike='명·동', hi='감탄사',
  candle='명', hand='명', hurt='동', heard='동, 과거', climate='명', tender='형', exposure='명', discover='동 원형', recover='동 원형',
  tend='동', appreciate='동', fluent='형', tarnish='동', shaver='명', silver='명', medical='형', saturate='동', desktop='명',
  underline='동', arrive='동', sing='동', cure='동·명', blanker='형, 드문 말', overheard='동, 과거', surgeon='명', clear='형', cloth='명')
import sys
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
BAD = eval(re.search(r'BAD = (set\(.*?\.split\(\)\))', src, re.S).group(1))
# 남긴 오답도 품사가 달라 하나 더 바꾼 것(2차, 여기서 길이·불쾌·은행 중복 확인)
EXTRA = {'w-long': ['lone', 'lean'], 'w-rightaway': ['far away', 'rightly'], 'w-during': ['barring', 'unlike'],
         'w-soon': ['once', 'seldom'], 'w-close': ['clear', 'aloud'], 'w-first': ['worst', 'forth'],
         'w-open': ['overt', 'opaque'], 'w-despite': ['beside', 'inside']}
KEPT_POS = dict(lung='명', **{'right way': '명사구'}, daring='형', spoon='명', cloth='명', fist='명', oven='명', respite='명')
bank = {w['en'].lower() for w in D['words']}
for wid, lst in EXTRA.items():
    for o in lst:
        assert not V.length_tell(W[wid]['en'], o) and o not in BAD and o not in bank, (wid, o)
NEW_DEN.update(EXTRA)
OLD.update(KEPT_POS)
FIRST = {'w-check', 'w-maximal', 'w-maximize', 'w-gounder', 'w-backoff', 'w-need', 'w-gentle'}  # §7 첫째 표·W13
rows = []
for wid, new in NEW_DEN.items():
    if wid in FIRST: continue
    en = NEW_EN.get(wid, W[wid]['en']); old = W[wid]['distractorsEn']
    pos = ANS_ID.get(wid) or ANS[en]
    olds = ' · '.join(f"{o}({OLD[o]})" if o not in new else o for o in old)
    star = ''
    rows.append(f"| {star}{en}({pos}) | {olds} | {' · '.join(new)} |")
out = '\n'.join(rows)
open(HERE / '_reviewA_or-hypothermia_pos.txt', 'w').write(out + f'\n\n{len(rows)} rows\n')
print(out); print(len(rows))
