"""A 검토(or-esu-grounding) 대안 검증 — 읽기 전용. 대안 en·chunks·words, 단어 오답 길이, 뉘앙스 새 보기를 검사기 함수로 확인한다."""
import sys, pathlib, yaml, difflib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-esu-grounding.yaml'))
W = {w['id']: dict(w) for w in D['words']}
BY = {w['en']: w for w in D['words']}

ALT = [
 # K (keyPhrase 대안)
 ('K1 8.1', "I'll bump up the suction so we capture the plume.", ["I'll bump up", "the suction", "so we capture", "the plume", "."], ['w-bump', 'w-suction', 'w-capture', 'w-plume']),
 ('K2 9.0', "An adult pad that doesn't fit a child can concentrate the current.", ["An adult pad", "that doesn't fit", "a child", "can concentrate", "the current", "."], ['w-adult', 'w-pad', 'w-fit', 'w-child', 'w-concentrate', 'w-current']),
 ('K3 16.1', "Can we switch to bipolar or use short bursts?", ["Can we switch", "to bipolar", "or use", "short bursts", "?"], ['w-switch', 'w-bipolar', 'w-short', 'w-burst']),
 ('K4 17.1', "I'll ask anesthesia to turn down the oxygen — remove the fuel source.", ["I'll ask anesthesia", "to turn down", "the oxygen", "— remove", "the fuel source", "."], ['w-anesthesia', 'w-turn', 'w-oxygen', 'w-remove', 'w-fuel', 'w-source']),
 ('K5 17.2', "Have saline ready — I'll grab the fire extinguisher.", ["Have saline ready", "—", "I'll grab", "the fire extinguisher", "."], ['w-saline', 'w-ready', 'w-grab', 'w-fire', 'w-extinguisher']),
 ('K6 19.1', "Should we suspend ICD therapy with a magnet or programming?", ["Should we suspend", "ICD therapy", "with a magnet", "or programming", "?"], ['w-suspend', 'w-icd', 'w-therapy', 'w-magnet', 'w-programming']),
 # S (비KP)
 ('S 1.3C', "Let's confirm your cut and coag settings before we start.", ["Let's confirm", "your cut and coag settings", "before we start", "."], ['w-confirm', 'w-cut', 'w-coag', 'w-setting']),
 ('S 1.4', "The lowest setting that still works is the safest.", ["The lowest setting", "that still works", "is the safest", "."], ['w-low', 'w-setting', 'w-work']),
 ('S 5.4', "The nozzle should sit right where the smoke rises.", ["The nozzle", "should sit", "right where", "the smoke rises", "."], ['w-nozzle', 'w-smoke', 'w-rise']),
 ('S 10.5', "Check that the linens under her are dry too.", ["Check", "that the linens", "under her", "are dry too", "."], ['w-check', 'w-dry']),
 ('S 11.3', "For this delicate tissue, the surgeon wants bipolar set up instead of monopolar.", ["For this delicate tissue,", "the surgeon wants", "bipolar set up", "instead of monopolar", "."], ['w-delicate', 'w-tissue', 'w-surgeon', 'w-set', 'w-bipolar', 'w-monopolar']),
 ('S 11.5', "Let's confirm with the surgeon which mode fits this tissue.", ["Let's confirm", "with the surgeon", "which mode", "fits this tissue", "."], ['w-confirm', 'w-surgeon', 'w-mode', 'w-fit', 'w-tissue']),
 ('S 15.4', "Let's document this and ask the surgeon about wound care.", ["Let's document this", "and ask", "the surgeon", "about wound care", "."], ['w-document', 'w-surgeon', 'w-wound', 'w-care']),
 ('S 16.4', "Let's alert the surgeon now, before we start.", ["Let's alert", "the surgeon", "now,", "before we start", "."], ['w-alert', 'w-surgeon']),
 ('S 19.3', "She has an ICD — should we disable therapy before we use cautery?", ["She has an ICD", "— should we disable", "therapy", "before we use", "cautery", "?"], ['w-icd', 'w-disable', 'w-therapy', 'w-cautery']),
 ('S 19.5', "I'll keep the magnet ready in case you need it.", ["I'll keep", "the magnet", "ready", "in case you need it", "."], ['w-keep', 'w-magnet', 'w-ready']),
 # 9-3 keyPhrase 다시 자르기(en 그대로)
 ('R 0.0', "Pick a spot with good muscle, like the thigh.", ["Pick a spot", "with good muscle,", "like the thigh", "."], None),
 ('R 1.1', "I'll set it and read it back to you.", ["I'll set it", "and", "read it back", "to you", "."], None),
 ('R 3.2', "Everything reads normal, we're good to go.", ["Everything", "reads normal,", "we're good to go", "."], None),
 ('R 5.2', "Surgical smoke is a real inhalation hazard.", ["Surgical smoke", "is", "a real inhalation hazard", "."], None),
 ('R 7.0', "Place the pad so current avoids the implant.", ["Place the pad", "so", "current avoids", "the implant", "."], None),
 ('R 7.1', "Metal can concentrate the current and burn tissue.", ["Metal", "can concentrate", "the current", "and burn tissue", "."], None),
 ('R 8.0', "The evacuator nozzle needs to be right at the tip.", ["The evacuator nozzle", "needs to be", "right at the tip", "."], None),
 ('R 9.2', "Confirm full skin contact on smaller anatomy.", ["Confirm", "full skin contact", "on smaller anatomy", "."], None),
 ('R 12.1', "Check for a lifted edge or a loose cable.", ["Check", "for a lifted edge", "or a loose cable", "."], None),
 ('R 14.2', "If it shifted, we replace it, not press it back.", ["If it shifted,", "we replace it,", "not", "press it back", "."], None),
 ('R 15.2', "We need photos, wound care, and an incident report.", ["We need photos,", "wound care,", "and an incident report", "."], None),
 ('R 19.0', "Cautery could trigger an inappropriate ICD shock.", ["Cautery", "could trigger", "an inappropriate ICD shock", "."], None),
 ('R 19.2', "Keep external defib pads on and ready.", ["Keep", "external defib pads", "on and ready", "."], None),
 # 비KP 다시 자르기
 ('r 7.3', "She has a hip implant, so let's watch the current path.", ["She has a hip implant,", "so", "let's watch", "the current path", "."], None),
 ('r 13.4', "A clean, dry site helps the pad seat evenly.", ["A clean, dry site", "helps", "the pad", "seat evenly", "."], None),
 ('r 20.4', "Let's assess the full extent of this electrical injury.", ["Let's assess", "the full extent", "of this electrical injury", "."], None),
 ('r 3.4', "We're good to go once the alarm checks out.", ["We're good to go", "once", "the alarm", "checks out", "."], None),
 ('r 4.3', "When it's not in use, park it in the holster.", ["When", "it's not in use,", "park it", "in the holster", "."], None),
 ('r 13.5', "Let's check the skin is ready before we apply it.", ["Let's check", "the skin is ready", "before", "we apply it", "."], None),
 ('r 19.5keep', "Keep the magnet ready in case we need it.", ["Keep the magnet", "ready", "in case", "we need it", "."], None),
]
print('## 대안 문장 검증')
for key, en, ch, words in ALT:
    fl = []
    if not V.assembles_to(ch, en): fl.append('V5')
    m, need = V.meaningful_chunks(ch), V.min_chunks_for(en)
    if m < need: fl.append(f'V8({m}<{need})')
    if V.dangling_chunks(ch): fl.append(f'V9{V.dangling_chunks(ch)}')
    for w in words or []:
        if w not in W: fl.append(f'NO-WORD:{w}'); continue
        if not V.word_appears(en, W[w]['en']): fl.append(f'WORD-MISS:{w}')
    print(f"{key}: {'OK' if not fl else fl}  meaningful={m} min={need}  | {' / '.join(ch)}")

print('\n## 단어 오답 대안 길이(length_tell)')
WALT = {
 # en 오답
 'alternate': ('en', ['altered', 'alternator']), 'incident': ('en', ['incidence', 'instant']), 'seat': ('en', ['seed', 'sear']),
 'alarm': ('en', ['aroma', 'arm']), 'setting': ('en', ['seating', 'settling']), 'bump': ('en', ['bomb', 'dump']),
 'normal': ('en', ['formal', 'neural']), 'clean': ('en', ['glean', 'lean']), 'run': ('en', ['rid', 'ram']),
 'park': ('en', ['bark', 'mark']), 'grab': ('en', ['grub', 'grade']), 'extend': ('en', ['extract', 'attend']),
 'holster': ('en', ['bolster', 'hostel']), 'nozzle': ('en', ['nuzzle', 'muzzle']), 'pacemaker': ('en', ['peacemaker', 'papermaker']),
 'prosthesis': ('en', ['prognosis', 'synthesis']), 'dry': ('en', ['dim', 'shy']), 'extinguisher': ('en', ['exterminator', 'extractor']),
 # ko 오답
 'case': ('ko', ['일정', '장비']), 'pass': ('ko', ['반납하다', '교체하다']), 'remove': ('ko', ['더하다', '덮어 두다']),
 'return': ('ko', ['출발(내보내는)', '분기(갈라지는)']), 'plume': ('ko', ['연기 냄새', '탄 자국']),
 'turn': ('ko', ['당겨 빼다·떼다', '눌러 붙이다·막다']), 'switch': ('ko', ['손잡이를 돌리다·조이다', '전원을 연결하다·꽂다']),
 'surgeon': ('ko', ['마취과 의사', '내과 의사']), 'prep': ('ko', ['마취제', '보습제']), 'evacuator': ('ko', ['환기구', '가습기']),
 'implant': ('ko', ['배액관', '봉합사']), 'ignition': ('ko', ['냉각', '소화']), 'far': ('ko', ['가까운', '바로 옆의']),
}
KO_NEW = {'clip': ('짧게 자르다', ['뿌리째 뽑다', '녹여 없애다']), 'practical': ('가능한(현실적인)', ['이상적인', '임시의']),
          'fresh': ('새로운(쓰지 않은)', ['오래된', '젖은']), 'breathe': ('숨 쉬다', ['삼키다', '기침하다']), 'area': ('곳(부위)', ['깊이', '방향'])}
for en, (kind, alts) in WALT.items():
    w = BY[en]
    ans = w['en'] if kind == 'en' else w['ko']
    tells = [a for a in alts if V.length_tell(ans, a)]
    print(f"  {w['id']:16} {kind} 정답 {ans!r} 대안 {alts} 길이위반 {tells}")
for en, (ko, alts) in KO_NEW.items():
    tells = [a for a in alts if V.length_tell(ko, a)]
    print(f"  {BY[en]['id']:16} ko(새) {ko!r} 오답 {alts} 길이위반 {tells}")

print('\n## 뉘앙스 새 보기')
SL = {
 0: (["Want to pick a spot with good muscle together?", "Pick any spot on the thigh.", "Put it on the thigh right now."], 0, ['w-pick', 'w-spot', 'w-muscle', 'w-thigh']),
 1: (["Is it set yet?", "Is it set the way the surgeon asked?", "You did set it exactly how he said, right?"], 1, ['w-setting', 'w-cut', 'w-coag', 'w-surgeon', 'w-set']),
 3: (["Could you test the unit before the incision?", "Test the unit right now, please.", "Nobody uses the unit until it's tested."], 0, ['w-test', 'w-unit', 'w-incision', 'w-check']),
 6: (["Would a different spot work better?", "This area is bony, so shall we move it?", "That's wrong. Move the pad now."], 1, ['w-bony', 'w-scar', 'w-hairy', 'w-avoid', 'w-skin']),
 8: (["Maybe the nozzle could come closer sometime?", "Could the nozzle come a bit closer?", "Please hold the nozzle right at the tip."], 2, ['w-nozzle', 'w-tip', 'w-plume', 'w-drift']),
 14: (["Did the pad stay put after that move?", "Let's take a look at the pad later.", "Hold on, recheck the pad before we go on."], 2, ['w-reposition', 'w-recheck', 'w-pad', 'w-move']),
 15: (["Hm, the skin there looks a bit off.", "A burn at the pad site, let's hold cautery.", "Burn! Everyone stop, call for help now!"], 1, ['w-burn', 'w-pad', 'w-seat', 'w-stop', 'w-cautery']),
}
for i, (opts, at, words) in SL.items():
    ans = opts[at]
    longest = max(len(o) for o in opts) == len(ans)
    sims = []
    for j, s in enumerate(D['situations'][i]['sentences']):
        for k, o in enumerate(opts):
            if k == at: continue
            r = difflib.SequenceMatcher(None, o.lower(), s['en'].lower()).ratio()
            if r >= 0.72: sims.append((k, f'{i}.{j}', round(r, 2)))
    print(f"  slider {i}: answerAt={at} 정답최장={longest} 오답≈문장{sims}")
# 고친 뒤 분포
ans_at = {}
longest_n = 0
for i, s in enumerate(D['situations']):
    for n in s['nuance']:
        if (n.get('kind') or n.get('type')) == 'slider':
            opts, at = (SL[i][0], SL[i][1]) if i in SL else (n['scale'], n['answerAt'])
            ans_at[at] = ans_at.get(at, 0) + 1
            if max(len(o) for o in opts) == len(opts[at]): longest_n += 1
print('  고친 뒤 slider answerAt 분포', dict(sorted(ans_at.items())), '정답이 가장 긴 것', longest_n, '/ 21')
NW = [('swap 11 정답', "The surgeon wants bipolar set up for this delicate tissue.", ['w-bipolar', 'w-delicate', 'w-set']),
      ('context 11 OK', "The surgeon wants bipolar set up for this tissue.", ['w-bipolar']),
      ('context 1 BAD', "Your cut setting will be confirmed with the surgeon before we start.", ['w-setting', 'w-cut']),
      ('context 9 BAD', "In a child, an adult return electrode pad may not adhere fully, which can concentrate current and risk a thermal injury, so please reconsider the pad.", ['w-pad', 'w-child'])]
for k, en, ws in NW:
    miss = [w for w in ws if not V.word_appears(en, W[w]['en'])]
    print(f"  {k}: 단어 누락 {miss}")
