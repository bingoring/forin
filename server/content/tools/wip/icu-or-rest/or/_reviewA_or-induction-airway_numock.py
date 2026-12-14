"""A 검토(or-induction-airway) 뉘앙스 대안 모의 반영 — 읽기 전용. 고친 카드를 check_nuance로 다시 보고, 정답에 카드 words가 있는지 본다."""
import sys, copy, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-induction-airway.yaml'))
W = {w['id']: w for w in D['words']}
def card(i, kind):
    return next(n for n in D['situations'][i]['nuance'] if n['kind'] == kind)
def setswap(n, answer, wrong, notes, why, ko, before_wrong):
    n['options'] = [o if o != n['answer'] else answer for o in n['options']]
    for old, new in wrong.items():
        n['options'] = [new if o == old else o for o in n['options']]
    n['answer'] = answer; n['notes'] = notes; n['why'] = why; n['ko'] = ko
    n['before'] = ['', before_wrong, '']
# N1 slider 16
c = card(16, 'slider')
c['scale'][1] = "I'm suctioning, and I'll decide when he's clear to intubate."
c['why'] = '위기에서도 무엇을 하는지와 보이는 것을 짧게 알려야 팀이 같은 그림을 봐요. 삽관할 때를 정하거나 폐 치료까지 스스로 맡겠다고 하면 마취과의 판단을 넘어요.'
# N2 swap 1
c = card(1, 'swap')
a = "We're right here watching you, even after you're asleep."
c['options'] = [a if o == c['answer'] else o for o in c['options']]
c['notes'] = {k if k != c['answer'] else a: v for k, v in c['notes'].items()}; c['answer'] = a
c['ko'] = '잠드신 뒤에도 저희가 바로 곁에서 지켜봐요'
# N3 swap 17
c = card(17, 'swap')
ans = "Stopping the suspected drug now — how much epinephrine do you want?"
w1 = "I'm giving the epinephrine myself right now."
w2 = "It's probably just a rash, so let's wait and watch."
c['options'] = [w1, ans, w2]; c['answer'] = ans
c['notes'] = {w1: '에피네프린 용량과 투여는 마취과 의사가 정한다. 간호사가 직접 주겠다고 하면 월권이다.',
              ans: '요청받은 대로 의심 약을 멈췄다고 알리고, 에피네프린을 준비해 건넨다.',
              w2: '단순 발진이라며 지켜보자는 말이라 처치가 늦어진다.'}
c['before'] = ['', w2, '']
c['why'] = '아나필락시스가 의심되면 의심 약을 바로 멈추는 것이 첫 단계예요. 간호사는 멈췄다고 알리고 에피네프린을 준비해 건네요. 에피네프린 용량과 투여는 마취과 의사가 정해요. 단순 발진이라며 미루면 늦고, 직접 에피네프린을 주면 월권이에요.'
c['ko'] = '의심 약을 지금 멈추고 있어요 — 에피네프린은 얼마나 쓰실까요?'
# N4 swap 16
c = card(16, 'swap')
ans = "Suction is going and his head is to the side — it's still clearing."
old_ans = c['answer']; old_w = "I'll turn him onto his side and start treating the lungs myself."
new_w = "I'll start treating his lungs myself once it's clear."
c['options'] = [ans if o == old_ans else new_w if o == old_w else o for o in c['options']]
c['answer'] = ans
c['notes'] = {ans: '요청받은 흡인과 고개 돌리기를 하면서 하는 일을 알린다.',
              "Don't worry, it's probably nothing serious.": '별일 아니라고 안심시키는 말이라 위기 상황을 축소한다.',
              new_w: '폐 치료를 혼자 정하는 말이라 마취과의 몫을 넘는다.'}
c['why'] = '흡인이 일어나면 간호사는 요청받은 대로 흡인하고 고개를 옆으로 돌려 기도를 비우며, 하는 일을 소리 내어 알려요. 별일 아니라며 줄여 말하면 위기가 가볍게 들리고, 폐 치료를 스스로 시작하면 마취과의 판단을 넘어요.'
c['ko'] = '흡인하면서 기도가 비워지도록 고개를 옆으로 돌리고 있어요'
# N5 slider 12 순서
c = card(12, 'slider')
import os
if os.environ.get('N5B'):
    c['scale'][1] = "The tape looks like it's on from here."
else:
    s = c['scale']; c['scale'] = [s[0], s[2], s[1]]; c['answerAt'] = 1
# C1~C3 context 8·18·20, C4 context 4
def ctx(i, idx, who, en, fix, why):
    c = card(i, 'context'); c['scenes'][idx].update(who=who, en=en, fix=fix, icon='me'); c['why'] = why
def ctx2(i, idx, en, why):
    c = card(i, 'context'); c['scenes'][idx]['en'] = en; c['why'] = why
ctx2(8, 0, "I was thinking maybe, if it's okay with you, I could try holding the mask with both hands for a bit?",
     '뜻은 셋 다 마스크예요. 환기가 어려운 순간에는 마취과 의사에게 짧고 분명한 말이 필요해요. 돌려 묻고 말을 늘이면 그 시간이 아까워요.')
ctx2(18, 0, "So I'm going to try my best to keep the seal on the mask tight, but I'm honestly not sure it's working yet.",
     '뜻은 셋 다 마스크가 얼굴에 틈 없이 닿는 밀착이에요. 후두경련 중에는 마취과 의사에게 짧고 분명한 말이 필요해요. 망설이며 말을 늘이면 그 시간이 아까워요.')
ctx2(20, 1, "So I went ahead and opened the kit, and I laid out pretty much everything I could find, just in case.",
     '뜻은 셋 다 열어 둔 외과적 기도 키트예요. 기록에는 정확히 적고, 위기 순간 동료에게는 짧고 분명하게 말해요. 한 일을 길게 늘어놓으면 그 시간이 아까워요.')
c = card(4, 'context'); c['scenes'][0]['en'] = 'The paralytic dose is calculated from your weight.'
n = 0
for i, s in enumerate(D['situations']):
    used = {w for t in s['sentences'] for w in t['words']}
    for r in V.check_nuance(s['nuance'], used, True):
        print('NU', i, r); n += 1
    sw = next(x for x in s['nuance'] if x['kind'] == 'swap')
    if not any(V.word_appears(sw['answer'], W[w]['en']) for w in sw['words']): print('swap 정답에 words 없음', i)
    for x in s['nuance']:
        if x['kind'] == 'context':
            for sc in x['scenes']:
                if not V.word_appears(sc['en'], x['word']): print('context word 없음', i, sc['en'])
sl = [x['answerAt'] for s in D['situations'] for x in s['nuance'] if x['kind'] == 'slider']
print('slider 분포', {k: sl.count(k) for k in (0, 1, 2)}, '| findings', n)
