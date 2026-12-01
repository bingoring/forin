import yaml, sys
sys.path.insert(0, '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools')
import verify_lesson_content as v
W = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or'
d = yaml.safe_load(open(f'{W}/or-preop-meds.yaml'))
bank = {w['id']: w for w in d['words']}
# id: (answer POS, mismatched distractors with POS note, alternative pair)
rows = [
 ('w-tell', '동', 'tall(형)·till(전치사)', ['sell', 'yell']),
 ('w-need', '동', 'needle(명)', ['knead', 'heed']),
 ('w-exact', '형', 'exit(명·동)', ['extra', 'intact']),
 ('w-write', '동', 'wrist(명)', ['wrap', 'ride']),
 ('w-last', '형', 'list(명·동)', ['lost', 'least']),
 ('w-yesterday', '부', 'everyday(형)', ['weekday', 'yesteryear']),
 ('w-help', '동', 'hemp(명)·held(과거형)', ['yelp', 'heal']),
 ('w-sure', '형', 'shore(명)', ['sore', 'poor']),
 ('w-think', '동', 'thin(형)', ['thank', 'sink']),
 ('w-check', '동', 'cheek(명)·chick(명, 여성 비하 속어)', ['cheat', 'chuck']),
 ('w-correctly', '부', 'correlated(형·과거분사)', ['directly', 'concretely']),
 ('w-note', '동', 'node(명)·nose(명)', ['nod', 'vote']),
 ('w-small', '형', 'smell(동·명)·stall(명·동)', ['smart', 'stale']),
 ('w-ask', '동', 'ash(명)', ['aid', 'bask']),
 ('w-unit', '명', 'unlit(형)', ['union', 'unity']),
 ('w-give', '동', 'gift(명)', ['dive', 'live']),
 ('w-order', '명', 'older(형)', ['odor', 'border']),
 ('w-heart', '명', 'heard(동)', ['heat', 'hearth']),
 ('w-feel', '동', 'fee(명)', ['fill', 'fail']),
 ('w-number', '명', 'numb(형)', ['member', 'lumber']),
 ('w-shot', '명', 'shut(동·형)', ['shop', 'sheet']),
 ('w-long', '부', 'lung(명)·lone(형)', ['wrong', 'along']),
 ('w-hold', '동', 'hole(명)·hood(명)', ['howl', 'fold']),
 ('w-together', '부', 'tougher(형)·tether(명)', ['altogether', 'thereafter']),
 ('w-place', '동', 'plate(명)·plane(명)', ['pace', 'lace']),
 ('w-current', '형', 'cursor(명)·curtain(명)', ['concurrent', 'recurrent']),
 ('w-keep', '동', 'keen(형)', ['kneel', 'keel']),
 ('w-run', '동', 'rung(명·과거분사)', ['rub', 'ruin']),
 ('w-switch', '동', 'swatch(명)', ['swish', 'stitch']),
 ('w-talk', '동', 'tall(형)·task(명)', ['walk', 'balk']),
 ('w-let', '동', 'lot(명)·lid(명)', ['wet', 'net']),
 ('w-medicine', '명', 'medical(형)', ['medium', 'medic']),
 ('w-worry', '동', 'worth(형·명)·wore(과거형)', ['hurry', 'worsen']),
 ('w-surgeon', '명', 'surgical(형)', ['surgery', 'sturgeon']),
 ('w-stay', '동', 'stag(명)', ['stray', 'sway']),
 ('w-treat', '동', 'threat(명)', ['tread', 'retreat']),
 ('w-low', '형', 'law(명)·lace(명)', ['lax', 'loud']),
 ('w-sweaty', '형', 'sweater(명)', ['sweet', 'salty']),
 ('w-mean', '동', 'mine(대·명)', ['mend', 'moan']),
 ('w-increase', '동', 'increment(명)', ['decrease', 'encase']),
 ('w-use', '동', 'user(명)', ['urge', 'ooze']),
 ('w-bed', '명', 'bad(형)', ['pad', 'bud']),
 ('w-full', '형', 'fall(동·명)·fool(명)', ['foul', 'dull']),
 ('w-ago', '부', 'age(명)·ego(명)', ['ahead', 'again']),
 ('w-move', '동', 'movie(명)·mode(명)', ['mow', 'muse']),
 ('w-forward', '부', 'foreword(명)·forecast(명·동)', ['backward', 'afterward']),
 ('w-more', '부', 'mare(명)·mire(명)', ['less', 'most']),
 ('w-expect', '동', 'expert(명)', ['expel', 'except']),
 ('w-get', '동', 'gem(명)·gel(명)', ['jet', 'bet']),
 ('w-stat', '형·부', 'star(명)·slat(명)', ['PRN', 'routine']),
 ('w-fast', '부', 'fist(명)·fact(명)', ['past', 'slow']),
 ('w-first', '부', 'fist(명)·thirst(명)', ['forth', 'worst']),
 ('w-respond', '동', 'response(명)', ['respect', 'resound']),
 ('w-well', '부', 'wall(명)·will(조동·명)', ['ill', 'swell']),
 ('w-both', '한정사', 'bath(명)·booth(명)', ['either', 'neither']),
 ('w-high', '형', 'hike(명·동)·hid(과거형)', ['shy', 'dry']),
 ('w-try', '동', 'tray(명)', ['cry', 'pry']),
 ('w-pill', '명', '(약) pull(주로 동)', ['pail', 'pile']),
]
out = []
for wid, pos, bad, alt in rows:
    w = bank[wid]
    probs = [o for o in alt if v.length_tell(w['en'], o) or o.lower() == w['en'].lower()]
    out.append(f"| {w['en']}({pos}) | {', '.join(w['distractorsEn'])} | {bad} | `[{', '.join(alt)}]`{' LEN!' if probs else ''} |")
print(len(rows))
open(f'{W}/_reviewA_or-preop-meds_postable.txt', 'w').write('\n'.join(out) + '\n')
