"""A 검토(or-induction-airway) §7 표 — distractorsEn 품사가 다른 것·불쾌한 것 대안 검증. 읽기 전용.
대안마다 length_tell(정답과), OFFENSIVE_CHIPS + 이전 리뷰 BAD 목록, 단어 은행 헤드워드와 겹침을 본다. 기존 오답도 BAD 목록에 대 본다."""
import re, sys, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-induction-airway.yaml')); W = {w['id']: w for w in D['words']}
src = open(HERE / '_reviewA_or-hypothermia_alt.py').read()
BAD = set(V.OFFENSIVE_CHIPS) | set(re.search(r'set\("""(.*?)"""\.split\(\)\)', src, re.S).group(1).split()) | {'hemp', 'steamy', 'seedy', 'chick'}
bank = {w['en'].lower() for w in D['words']}
# 이 주제 문장에서 쓰인 꼴의 품사 / 지금 오답의 품사 / 대안
ROWS = [
 ('w-heart','명','heard(동, 과거) · hearth',['heat','hearth']),
 ('w-breathe','동','bathe · breadth(명)',['bathe','breed']),
 ('w-check','동','chuck · cheek(명)',['chuck','chase']),
 ('w-slow','형','slot(명) · slap(동·명)',['slim','slack']),
 ('w-deep','형','deck(명) · steep',['dear','steep']),
 ('w-steady','형','study(명·동) · steamy(형, 성적 함의)',['sturdy','speedy']),
 ('w-asleep','형','awake · asset(명)',['awake','ablaze']),
 ('w-size','명','seize(동) · sine',['site','sine']),
 ('w-test','동','text · tent(명)',['text','rest']),
 ('w-throughout','전','thorough(형) · throughput(명)',['without','outside']),
 ('w-vomit','동','volt(명) · comet(명)',['visit','vent']),
 ('w-fast','부','fist(명) · fact(명)',['last','past']),
 ('w-label','동','lapel(명) · libel',['ladle','libel']),
 ('w-paralytic','형','paralysis(명) · analytic',['parasitic','analytic']),
 ('w-med','명','mad(형) · mid(형·전)',['mud','mat']),
 ('w-quiet','형','quite(부) · quit(동)',['quaint','queasy']),
 ('w-under','형·부','until(접·전) · upper',['unfit','upper']),
 ('w-equal','형','equip(동) · equate(동)',['usual','eager']),
 ('w-apply','동','apple(명) · reply',['supply','reply']),
 ('w-hold','동','hole(명) · hood(명)',['fold','mold']),
 ('w-release','동','relief(명) · replace',['relieve','replace']),
 ('w-adjust','동','adjourn · adjunct(명)',['adjourn','adapt']),
 ('w-press','동','dress · price(명)',['dress','prod']),
 ('w-empty','형','empire(명) · entry(명)',['hefty','petty']),
 ('w-skip','동','skin(명) · slip',['skim','slip']),
 ('w-seal','명','seat · steal(동)',['seat','steel']),
 ('w-open','동','oven(명) · upon(전)',['own','opine']),
 ('w-tight','형','tide(명) · light',['tidy','light']),
 ('w-trouble','명','double · tremble(동)',['double','rubble']),
 ('w-help','동','held(동, 과거) · hemp(명, 대마)',['yelp','heal']),
 ('w-lift','동','left(형·동 과거) · loft',['sift','loft']),
 ('w-reposition','동','repossess · preposition(명)',['repossess','recondition']),
 ('w-attempt','명','attend(동) · attack',['accent','attack']),
 ('w-bag','동','bang(동·명, 성적 속어) · beg',['nag','beg']),
 ('w-change','동','chance(명) · charge',['chafe','charge']),
 ('w-reset','동','recess(명) · regret',['resent','regret']),
 ('w-fluid','명','fluent(형) · flood',['flute','flood']),
 ('w-run','동','rub · rung(명)',['rub','ruin']),
 ('w-place','동','plane(명) · plate(명)',['plead','glaze']),
 ('w-level','형','lever(명) · revel(동)',['legal','novel']),
 ('w-safe','형','sage · sale(명)',['sane','sage']),
 ('w-tape','명','tale · tame(형·동)',['tale','type']),
 ('w-drape','동','grape(명) · draft',['drone','draft']),
 ('w-right','형','rite(명) · light',['ripe','light']),
 ('w-calm','형','calf(명) · claim(동·명)',['balmy','cold']),
 ('w-beside','전','decide(동) · begin(동)',['below','behind']),
 ('w-drift','동','drift away(뜻 가까움) · drive off',['drift apart','drive off']),
 ('w-correct','형','collect(동) · connect(동)',['corrupt','direct']),
 ('w-pass','동','past(형·전) · pace',['pose','pace']),
 ('w-call','동','cell(명) · coal(명)',['haul','stall']),
 ('w-clear','형','clever · clerk(명)',['clever','clammy']),
 ('w-drain','동','drawn · brain(명)',['drawn','train']),
 ('w-suspect','동(분사)','suspend · prospect(명)',['suspend','inspect']),
 ('w-agent','명','angle · urgent(형)',['angle','agenda']),
 ('w-crash','동','crush · crass(형)',['crush','clash']),
 ('w-increase','동','decrease · increment(명)',['decrease','incense']),
 ('w-hit','동','hid · hip(명)',['hint','hid']),
 ('w-bed','명','bad(형) · bud',['bead','bud']),
 ('w-possible','형','passable · plausible(뜻 가까움)',['passable','portable']),
 ('w-depth','명','death(민감) · width',['dent','width']),
]
fail = 0
for wid, pos, old, new in ROWS:
    en = W[wid]['en']
    for o in new:
        prob = []
        if V.length_tell(en, o): prob.append('length')
        if o.lower() in BAD: prob.append('BAD')
        if o.lower() in bank: prob.append('bank')
        if V._same_word(en, o): prob.append('same')
        if prob: print('FAIL', wid, o, prob); fail += 1
print('rows', len(ROWS), 'fail', fail)
# 지금 오답·decoyChips 가운데 BAD에 걸리는 것
for w in D['words']:
    for o in (w.get('distractorsEn') or []) + (w.get('decoyChips') or []):
        if o.lower() in BAD: print('현재 BAD', w['id'], o)
out = '\n'.join(f"| {W[w]['en']}({p}) | {o} | {' · '.join(n)} |" for w, p, o, n in ROWS)
open(HERE / '_reviewA_or-induction-airway_pos.txt', 'w').write(out + f'\n\n{len(ROWS)} rows\n')
