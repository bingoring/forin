"""A 검토(or-positioning) §7 표 — 품사가 다른 distractorsEn 대안의 길이 확인. 읽기 전용."""
import sys, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-positioning.yaml'))
BY = {w['en']: w for w in D['words']}
ALT = {
 'straight': ['strictly', 'slightly'], 'hang': ['hug', 'haul'], 'supine': ['supple', 'sublime'],
 'drape': ['drip', 'scrape'], 'knee': ['knot', 'niece'], 'snug': ['smug', 'snide'], 'tight': ['tidy', 'trite'],
 'finger': ['fringe', 'figure'], 'hold': ['fold', 'hoard'], 'abduct': ['adduct', 'induct'], 'board': ['beard', 'boar'],
 'secure': ['seclude', 'sever'], 'mattress': ['matrix', 'actress'], 'bony': ['bossy', 'phony'], 'move': ['prove', 'mope'],
 'watch': ['match', 'wash'], 'shift': ['sift', 'shove'], 'free': ['fresh', 'frail'], 'prone': ['proud', 'prime'],
 'turn': ['burn', 'churn'], 'flex': ['flick', 'fix'], 'rotate': ['relate', 'donate'], 'down': ['dull', 'damp'],
 'bag': ['bug', 'badge'], 'tilt': ['till', 'tint'], 'weight': ['height', 'freight'], 'pull': ['pool', 'poll'],
 'call': ['coil', 'crawl'], 'elbow': ['elder', 'eyebrow'], 'extend': ['expand', 'attend'], 'limb': ['lamb', 'lime'],
 'document': ['dominate', 'decorate'], 'blood': ['bloom', 'flood'], 'drop': ['drip', 'prop'], 'grab': ['grub', 'grade'],
 'fluid': ['flurry', 'fluke'], 'concerned': ['conceited', 'concrete'], 'lower': ['cower', 'lure'], 'worried': ['wordy', 'weary'],
 'lose': ['loose', 'lease'], 'firm': ['fine', 'foamy'], 'lock': ['look', 'lack'], 'sedated': ['seated', 'sedentary'],
 'sign': ['sigh', 'scene'], 'notice': ['nudge', 'nourish'], 'noticed': ['nodded', 'knotted'], 'heel': ['hill', 'hall'],
 'pad': ['pat', 'pack'], 'reposition': ['repossess', 'reorganize'], 'check': ['chase', 'chuck'], 'slide': ['slice', 'stride'],
 'displaced': ['disgraced', 'dispersed'],
}
bad = 0
for en, alts in ALT.items():
    w = BY.get(en)
    cur = w['distractorsEn'] if w else '(없음)'
    tells = [a for a in alts if V.length_tell(en, a)]
    bad += len(tells)
    print(f"{en:12} {w['id'] if w else '-':16} 지금 {cur} → 대안 {alts} 길이위반 {tells}")
print('길이 위반 합계', bad)
OFF = set(x.lower() for x in V.OFFENSIVE_CHIPS)
EXTRA = {'bang','abort','lick','choke','ginger','cull','chick','nance','jerry','hag','slut','fag','homo','queer','crap','damn','hell','kill','die','dead','sex','porn','drug','booze','gin','rum','beer','wine','loser','fool','idiot','dumb','retard','bitch','whore','pussy','dick','cock','ass','tit','nig','jap','chink','gook','spic','kike','wop','paki','dyke','tranny','twat','prick','shag','screw','hump','knob'}
hits = [(en, a) for en, alts in ALT.items() for a in alts if a.lower() in OFF or a.lower() in EXTRA]
print('불쾌 목록 걸림', hits)
