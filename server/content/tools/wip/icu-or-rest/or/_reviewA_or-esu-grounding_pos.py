"""A 검토(or-esu-grounding) §7 표 — 품사가 다른 distractorsEn와 대안의 길이·불쾌 낱말 확인. 읽기 전용."""
import sys, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-esu-grounding.yaml'))
BY = {w['en']: w for w in D['words']}
# 단어: (바꿀 오답, 대안)
ALT = {
 'thigh': (['thin'], ['thing']), 'skin': (['skim', 'skip'], ['skit', 'kin']), 'keep': (['keen'], ['peep']),
 'close': (['cloth', 'chose'], ['cross', 'coarse']), 'surgical': (['surgeon'], ['surreal']), 'bone': (['born'], ['cone']),
 'place': (['plane', 'plate'], ['pace', 'plead']), 'pad': (['paid'], ['pod']), 'whole': (['hole', 'hall'], ['holy', 'hollow']),
 'touch': (['tough', 'torch'], ['teach', 'tow']), 'carry': (['cherry'], ['curry']), 'well': (['wall', 'wheel'], ['wholly', 'weakly']),
 'back': (['black', 'pack'], ['aback', 'barely']), 'low': (['law', 'load'], ['slow', 'loud']), 'safe': (['save'], ['sane']),
 'work': (['word'], ['wake']), 'flat': (['float', 'flap'], ['flaky', 'fat']), 'evenly': (['eventful'], ['eagerly']),
 'check': (['cheek'], ['chase']), 'power': (['tower'], ['cower']), 'active': (['actor'], ['native']),
 'document': (['doctor'], ['decorate']), 'idle': (['idol'], ['irate']), 'leave': (['leaf'], ['heave']),
 'loose': (['lose', 'loop'], ['lousy', 'lofty']), 'fire': (['fine'], ['fiber']), 'hazard': (['haphazard'], ['buzzard']),
 'breathe': (['breeze'], ['breed']), 'hold': (['hole', 'hood'], ['hoard', 'fold']), 'rise': (['rice'], ['ride']),
 'avoid': (['android'], ['annoy']), 'conduct': (['conducive'], ['construct']), 'better': (['bitter', 'butter'], ['bigger', 'bolder']),
 'bony': (['bonus', 'bowl'], ['bossy', 'phony']), 'metal': (['mental'], ['petal']), 'concentrate': (['concentric'], ['consecrate']),
 'hip': (['hop'], ['hut']), 'far': (['fur'], ['faint']), 'right': (['write', 'ride'], ['bright', 'rigid']),
 'capture': (['capsule', 'culture'], ['puncture', 'caption']), 'nobody': (['nowhere'], ['nothing']), 'tighten': (['tighter'], ['frighten']),
 'move': (['mood'], ['prove']), 'adult': (['adopt', 'adapt'], ['adept', 'adroit']), 'child': (['chill', 'chide'], ['chili', 'chord']),
 'weight': (['wait'], ['freight']), 'range': (['arrange'], ['rank']), 'full': (['fool', 'fall'], ['foul', 'fuzzy']),
 'pediatric': (['pediatrician'], ['pedantic']), 'wet': (['web', 'wit'], ['wry', 'weak']), 'fully': (['fool', 'fuel'], ['fondly', 'foully']),
 'delicate': (['delegate', 'dedicate'], ['desolate', 'dedicated']), 'choose': (['choke', 'cheese'], ['chime', 'chase']), 'fit': (['fat'], ['fib']),
 'mean': (['men'], ['moan']), 'poor': (['pour', 'power'], ['pure', 'pale']), 'reactivate': (['reactive'], ['relocate']),
 'safely': (['safety'], ['sadly']), 'shave': (['shaven'], ['shove']), 'wipe': (['wine', 'white'], ['whip', 'wire']),
 'moisture': (['moisten'], ['posture']), 'apply': (['apple'], ['ally']), 'reposition': (['proposition'], ['repossess']),
 'shift': (['shaft'], ['shirk']), 'press': (['price'], ['prize']), 'file': (['fine'], ['foil']), 'short': (['shirt', 'sort'], ['sharp', 'shy']),
 'magnet': (['magnify'], ['magpie']), 'rhythm': (['rhythmic'], ['ritual']), 'deactivate': (['deactivation'], ['deviate']),
 'remove': (['remote', 'removal'], ['remodel', 'revoke']), 'fuel': (['foul'], ['feud']), 'saline': (['salient'], ['salon']),
 'smell': (['small'], ['smile']), 'worse': (['worth', 'worry'], ['wiser', 'worn']), 'reach': (['rich', 'teach'], ['ranch', 'peach']),
 'electrode': (['electric'], ['electorate']), 'secure': (['severe'], ['seclude']), 'trigger': (['tiger', 'trimmer'], ['trudge', 'tinker']),
 'suspend': (['suspense'], ['spend']), 'defib': (['defrost', 'deflate'], ['debit', 'debris']), 'plan': (['plank'], ['plead']),
 'expect': (['expert', 'except'], ['expel', 'exert']), 'electrical': (['electorate'], ['elective']),
}
OFF = set(x.lower() for x in V.OFFENSIVE_CHIPS)
EXTRA = {'bang','abort','lick','choke','ginger','cull','chick','nance','jerry','hag','slut','fag','homo','queer','crap','damn','hell','kill','die','dead','sex','porn','drug','booze','gin','rum','beer','wine','loser','fool','idiot','dumb','retard','bitch','whore','pussy','dick','cock','ass','tit','nig','jap','chink','gook','spic','kike','wop','paki','dyke','tranny','twat','prick','shag','screw','hump','knob','cow','addict','maggot'}
bad = 0; miss = []; n_words = 0; n_bad = 0
bank = set(BY)
for en, (old, alts) in ALT.items():
    w = BY.get(en)
    if not w: miss.append(en); continue
    cur = w['distractorsEn']
    notin = [o for o in old if o not in cur]
    tells = [a for a in alts if V.length_tell(en, a)]
    inbank = [a for a in alts if a in bank]
    keep = [c for c in cur if c not in old]
    dup = [a for a in alts if a in keep]
    bad += len(tells); n_words += 1; n_bad += len(old)
    print(f"{en:12} {w['id']:16} 지금 {cur} 바꿀 {old}{' (없음:'+str(notin)+')' if notin else ''} → 대안 {alts} 길이위반 {tells} 단어장에있음 {inbank} 남는오답과중복 {dup}")
print('단어 없음', miss)
print(f'단어 {n_words}개 · 바꿀 오답 {n_bad}개 · 길이 위반 합계 {bad}')
hits = [(en, a) for en, (o, alts) in ALT.items() for a in alts if a.lower() in OFF or a.lower() in EXTRA]
print('불쾌 목록 걸림', hits)
