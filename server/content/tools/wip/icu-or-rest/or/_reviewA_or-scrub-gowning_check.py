"""A 검토(or-scrub-gowning) 대안 검증: chunks V5·V8·V9, 품사 대안 길이, decoyChips 다른 경로, 모의 반영 V3·V15·고아."""
import sys, copy, itertools, yaml

ROOT = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools'
W = f'{ROOT}/wip/icu-or-rest/or'
sys.path.insert(0, ROOT)
from verify_lesson_content import (assembles_to, meaningful_chunks, min_chunks_for,
                                   dangling_chunks, length_tell, word_appears)

d = yaml.safe_load(open(f'{W}/or-scrub-gowning.yaml'))
WORDS = {w['id']: w for w in d['words']}

# (라벨, en, chunks, words|None)
CH = [
    # KP 대안
    ('K1 17.1', "Sharps injury, I'm washing it with soap and water now.", ["Sharps injury,", "I'm washing it", "with soap and water", "now", "."], ['w-injury']),
    ('K2 6.2', "Open me a new glove so someone sterile can glove me.", ["Open me", "a new glove", "so someone sterile", "can glove me", "."], ['w-open', 'w-glove', 'w-someone', 'w-sterile']),
    ('K3 13.2', "I'll open a fresh pair, and someone sterile can glove you.", ["I'll open", "a fresh pair,", "and someone sterile", "can glove you", "."], ['w-open', 'w-fresh', 'w-pair', 'w-someone', 'w-sterile', 'w-glove']),
    ('K4 12.2', "With an open cut, you may need to sit this case out.", ["With an open cut,", "you may need", "to sit", "this case out", "."], ['w-cut', 'w-may', 'w-need', 'w-sit', 'w-case', 'w-out']),
    ('K5 17.3', "Page occupational health about testing the source patient.", ["Page occupational health", "about testing", "the source patient", "."], ['w-page', 'w-occupational', 'w-health', 'w-source']),
    ('K6 15.2', "I'll step back from the wound while I change.", ["I'll", "step back", "from the wound", "while I change", "."], ['w-step', 'w-back', 'w-wound', 'w-change']),
    ('K7 19.3', "I'm gloved, open the blade onto the field.", ["I'm gloved,", "open the blade", "onto the field", "."], ['w-glove', 'w-open', 'w-blade', 'w-field']),
    ('K7b 19.3', "I'm gloved, ready to pass the blade.", ["I'm gloved,", "ready to pass", "the blade", "."], ['w-glove', 'w-blade']),
    ('O 6.2', "Open me a new glove so someone sterile can glove me.", ["Open me", "a new glove", "so someone sterile", "can glove me", "."], None),
    # 비KP 문장
    ('S1 17.4', "Let's wash it with soap and water and page occupational health now.", ["Let's wash it", "with soap and water", "and page occupational health", "now", "."], ['w-page', 'w-occupational', 'w-health']),
    ('S2 14.0', "This gown's too small to wrap fully, so let's regown before we go any further.", ["This gown's too small", "to wrap fully,", "so let's regown", "before we go", "any further", "."], ['w-gown', 'w-too', 'w-small', 'w-wrap', 'w-fully', 'w-regown']),
    ('S2 14.4', "Grab a bigger gown so the back wraps all the way around.", ["Grab a bigger gown", "so the back", "wraps", "all the way around", "."], ['w-grab', 'w-gown', 'w-back', 'w-wrap']),
    ('S3 6.0', "I felt a nick on my glove, so I'm stepping back to reglove now.", ["I felt a nick", "on my glove,", "so I'm stepping back", "to reglove", "now", "."], ['w-feel', 'w-nick', 'w-glove', 'w-step', 'w-back', 'w-reglove']),
    ('S3 6.4', "Let's step back now and get a fresh pair.", ["Let's step back", "now", "and get", "a fresh pair", "."], ['w-step', 'w-back', 'w-get', 'w-fresh', 'w-pair']),
    ('S3 15.0', "My glove just tore against the retractor, I'm stepping back, get me a new pair now.", ["My glove just tore", "against the retractor,", "I'm stepping back,", "get me", "a new pair now", "."], ['w-tear', 'w-glove', 'w-retractor', 'w-step', 'w-back', 'w-get', 'w-pair']),
    ('S4 12.4', "If the policy says no, you should sit this case out.", ["If the policy", "says no,", "you should", "sit this case out", "."], ['w-policy', 'w-should', 'w-sit', 'w-case', 'w-out']),
    ('S5 5.4', "I'll keep my hands out so I don't touch your gloves.", ["I'll keep", "my hands out", "so I don't touch", "your gloves", "."], ['w-keep', 'w-out', 'w-touch', 'w-glove']),
    # 비KP chunks
    ('S6 2.0', "I'll guide you through the closed-glove technique.", ["I'll guide you", "through", "the closed-glove technique", "."], None),
    ('S6 8.0', "The sleeve dragged the back table, so that arm isn't sterile anymore.", ["The sleeve dragged", "the back table,", "so that arm", "isn't sterile anymore", "."], None),
    ('S6 18.0', "I saw that break in technique, and we can't just cover it up.", ["I saw", "that break in technique,", "and we can't", "just cover it up", "."], None),
    ('S6 18.4', "I saw the contamination, so let's call it out and document it.", ["I saw the contamination,", "so let's", "call it out", "and document it", "."], None),
    # KP chunks 보고
    ('KC 1.1', "Hold the gown by the inside shoulder seams only.", ["Hold the gown", "by", "the inside shoulder seams", "only", "."], None),
    ('KC 2.2', "Grab the glove through the gown sleeve.", ["Grab the glove", "through", "the gown sleeve", "."], None),
    ('KC 5.3', "Now stretch the cuff over my gown sleeve.", ["Now stretch", "the cuff", "over my gown sleeve", "."], None),
    ('KC 8.1', "My cuff touched a non-sterile edge.", ["My cuff", "touched", "a non-sterile edge", "."], None),
    ('KC 8.3', "I'll need a sterile sleeve cover or a regown.", ["I'll need", "a sterile sleeve cover", "or", "a regown", "."], None),
    ('KC 12.2', "Cover it, or you may need to sit this case out.", ["Cover it,", "or", "you may need", "to sit this case out", "."], None),
    ('KC 13.3', "Let's set a reminder for the next glove change.", ["Let's set", "a reminder", "for", "the next glove change", "."], None),
    ('KC 15.3', "We need to document this glove breach.", ["We need", "to document", "this glove breach", "."], None),
    ('KC 16.2', "We need source patient labs and the exposure form.", ["We need", "source patient labs", "and", "the exposure form", "."], None),
    ('KC 17.2', "That needle was in the surgical field.", ["That needle", "was", "in the surgical field", "."], None),
    ('KC 6.3', "Don't touch the field until I'm regloved.", ["Don't touch", "the field", "until", "I'm regloved", "."], None),
    ('KC 7.2', "There's no shortcut, I have to restart the scrub.", ["There's no shortcut,", "I have to", "restart", "the scrub", "."], None),
    ('KC 12.3', "Let's check policy before you scrub in.", ["Let's check policy", "before", "you scrub in", "."], None),
    # 뉘앙스 swap 대안(문장 아님, 참고)
]

print('== chunks V5 V8 V9 / words 등장')
for lab, en, ch, ws in CH:
    ok5 = assembles_to(ch, en)
    want, got = min_chunks_for(en), meaningful_chunks(ch)
    dang = dangling_chunks(ch)
    wa = []
    if ws:
        for wid in ws:
            w = WORDS.get(wid)
            if not w:
                wa.append(f'{wid}:없음')
            elif not word_appears(en, w['en']):
                wa.append(f'{wid}:안보임')
    flag = 'OK' if ok5 and got >= want and not dang and not wa else 'XX'
    print(f'{flag} {lab}: V5={ok5} V8={got}/{want} V9={dang} words={wa or "ok"}')

# 품사 대안: (단어 en, [대안 둘])
POS = '''whole holy solo|scrub scrap strum|gown crown clown|touch teach torch|only early oddly|tie tire tip|through beneath beyond|push pull pinch|yet soon ever|grab grate drag|toss toast tote|double doable dubious|move mold mow|per near past|once until unless|reach teach reel|never ever neatly|polish pollen lotion|sink sign zinc|need knead heed|short sharp shorn|past near beside|wrist waist crest|under above after|straight slightly strictly|skin shin scalp|over under along|out down off|nick neck knack|break brake breed|think thank blink|fresh frail frank|pair peer pail|field yield shield|until unless while|get bet wet|count mount coat|drag brag dredge|anymore anyway anywhere|cover hover cower|right tight quite|sharp short sheer|bone bond cone|mean moan meet|put pat pet|large lean lax|underneath overhead underway|comfort comfit compost|show shove sow|pull push poll|free fine full|check chuck cheer|every either neither|swap swat sway|fix fax mix|bare rare base|cross crash crease|where when why|again alone ago|whether whereas whenever|should would might|may must will|lose lock lure|integrity intensity integration|after amid across|long lone low|wear weir weave|change charge channel|reminder remainder remover|next neat nice|too quite barely|small smart smelly|fully fairly falsely|close clothe cloak|sterility fertility stability|size sign site|up down out|prep prop prepay|document dominate decorate|blood flood bloom|splash splice splay|needlestick needlework nightstick|help yelp heal|surgical surreal spherical|call fall cull|safety salary safari|save shave salve|fast last past|clean clammy clumsy|quick quiet quirky|blade blame blaze|away aside ahead|give live dive|wide wise wild|around among across|inside outside insole|outside inside beside|toward beyond behind|nitrile nitrate nitride|allergic energetic analgesic|someone nobody something|nothing something nobody'''
by_en = {w['en']: w for w in d['words']}
print('\n== 품사 대안 길이·정답과 같음·지금 오답과 같음')
n = 0
for row in POS.split('|'):
    en, a1, a2 = row.split()
    w = by_en.get(en)
    if not w:
        print('  ?? 단어 없음', en); continue
    n += 1
    bad = []
    for a in (a1, a2):
        if a == en: bad.append(f'{a}=정답')
        if length_tell(en, a): bad.append(f'{a}:길이')
    if a1 == a2: bad.append('둘 같음')
    print(('XX ' if bad else '   ') + f"{w['id']}: 지금 {w['distractorsEn']} → [{a1}, {a2}] {bad or ''}")
print('품사 대안 행 수', n)

# decoyChips 대안
DEC = {'w-restart': ['red', 'smart'], 'w-recover': ['ray', 'cave'], 'w-allergic': ['all', 'logic'],
       'w-again': ['grain', 'ago'], 'w-surgical': ['sir', 'gift'], 'w-large': ['lark'], 'w-cuff': ['cusp'],
       'w-compromise': ['comb', 'pry'], 'w-comfort': ['comb', 'form']}
print('\n== decoyChips 대안 다른 경로')
for wid, dec in DEC.items():
    w = WORDS[wid]
    parts = [p for wd in w['chips'] for p in wd] + dec
    ans = w['en'].replace(' ', '').lower()
    real = [p for wd in w['chips'] for p in wd]
    alts = set()
    for r in range(1, 5):
        for c in itertools.permutations(parts, r):
            if ''.join(c).lower() == ans and any(p in dec for p in c):
                alts.add('+'.join(c))
    print(wid, w['chips'], '지금', w['decoyChips'], '→', dec, '다른 경로', alts or '없음')

# 모의 반영: 문장 words 바꾸고 V3(상황별 서로 다른 단어 >= 8)·V15(뉘앙스 words ⊆ 상황 문장 words)·고아
print('\n== 모의 반영')
sim = copy.deepcopy(d)
CHG = {lab.split()[1]: ws for lab, en, ch, ws in CH if ws and lab[0] in 'KS'}
OUT_PHRASAL = ['10.3', '12.2', '12.4', '17.1', '17.4', '18.1', '18.4', '19.2', '19.4']
def apply(drop_out):
    s2 = copy.deepcopy(d)
    for si, s in enumerate(s2['situations']):
        for j, x in enumerate(s['sentences']):
            key = f'{si}.{j}'
            if key in CHG:
                x['words'] = list(CHG[key])
            if drop_out and key in OUT_PHRASAL and 'w-out' in x['words']:
                x['words'] = [t for t in x['words'] if t != 'w-out']
    return s2
for drop_out in (False, True):
    s2 = apply(drop_out)
    used = set()
    print(f'-- w-out 구동사 태그 빼기={drop_out}')
    for si, s in enumerate(s2['situations']):
        ws = set(t for x in s['sentences'] for t in x['words'])
        used |= ws
        v15 = [t for nn in s['nuance'] for t in nn.get('words', []) if t not in ws]
        if len(ws) < 8 or v15:
            print(f'   상황 {si}: 단어 {len(ws)} V15 빠짐 {v15}')
    orphan = [w for w in WORDS if w not in used]
    print('   고아 단어', orphan)
    print('   상황별 단어 수', [len(set(t for x in s['sentences'] for t in x['words'])) for s in s2['situations']])

# 한국어 대안: 길이(length_tell)와 은행의 다른 단어 ko와 겹침
KO_ALT = {
    'w-breach': ('파손', ['변색', '얼룩']),
    'w-show': (None, ['가리다', '지우다']), 'w-bare': (None, ['덮인', '젖은']),
    'w-unsterile': (None, ['멸균의', '일회용의']), 'w-contaminate': (None, ['소독하다', '포장하다']),
    'w-contamination': (None, ['소독', '포장']), 'w-margin': (None, ['통로', '한가운데']),
}
bank_ko = {w['ko']: w['id'] for w in d['words']}
print('\n== 한국어 대안 길이·은행 ko 겹침')
for wid, (newko, dko) in KO_ALT.items():
    w = WORDS[wid]; ans = newko or w['ko']
    bad = [f'{x}:길이' for x in dko if length_tell(ans, x)]
    bad += [f'{x}={bank_ko[x]}의 ko' for x in dko if x in bank_ko and bank_ko[x] != wid]
    if newko and newko in bank_ko and bank_ko[newko] != wid: bad.append(f'정답 {newko}={bank_ko[newko]}의 ko')
    if ans in dko: bad.append('정답과 같음')
    print(('XX ' if bad else 'OK ') + f'{wid}: 정답 {ans} 오답 {dko} {bad or ""}')
