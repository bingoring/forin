#!/usr/bin/env python3
# Fix step for or-induction-airway. Reads *.pre-fix.yaml + the review-B copy + fix_..._data_N.yaml, rewrites the two outputs.
import copy, os, yaml
W = os.path.dirname(os.path.abspath(__file__)); T = 'or-induction-airway'
P = lambda n: os.path.join(W, n)
load = lambda n: yaml.safe_load(open(P(n), encoding='utf-8'))
pre = load(f'{T}.pre-fix.yaml'); B = load(f'_reviewB_{T}_after.yaml')
D1 = load(f'fix_{T}_data_1.yaml'); D2 = load(f'fix_{T}_data_2.yaml'); D3 = load(f'fix_{T}_data_3.yaml')

# the B copy must differ from pre-fix in B fields only
assert pre['words'] == B['words'] and pre['theme'] == B['theme']
for a, b in zip(pre['situations'], B['situations']):
    assert a['title'] == b['title'] and a['nuance'] == b['nuance']
    for x, y in zip(a['sentences'], b['sentences']):
        for f in ('en', 'ko', 'chunks', 'words', 'goal', 'tag'):
            assert x[f] == y[f], (a['title'], f)
d = copy.deepcopy(B); S = d['situations']

# ---- words
words = {w['id']: w for w in d['words']}
for wid, patch in D1['words'].items():
    for k, v in patch.items():
        assert k in words[wid], (wid, k)
        words[wid][k] = v

# ---- sentences
index = {}
for si, s in enumerate(S):
    for j, x in enumerate(s['sentences']):
        assert x['en'] not in index
        index[x['en']] = (si, j)
def set_blank(x, answer, wrong):
    old = x['blank']; ops = [o['en'] for o in old['options']]
    slot = ops.index(old['answer'])
    new = list(wrong); new.insert(slot, answer)
    x['blank'] = {'answer': answer, 'options': [{'en': o} for o in new]}
changed = {}   # (si, j) -> v44 fields
moved_new = set()
moved = {}     # old en -> (si, j)
for p in D2['sentences']:
    si, j = index[p['old']]; x = S[si]['sentences'][j]; o = copy.deepcopy(x)
    for k in ('en', 'ko', 'chunks', 'words', 'tag', 'icon', 'why', 'decoy'):
        if p.get(k) is not None:
            x[k] = p[k]
    if 'dk' in p: x['distractorsKo'] = p['dk']
    if 'blank' in p: set_blank(x, p['blank']['answer'], p['blank']['wrong'])
    f = [k for k in ('en', 'ko', 'chunks', 'words') if x[k] != o[k]]
    if f:
        changed[(si, j)] = f
        moved[o['en']] = (si, j)
        if x["en"] != o["en"]: moved_new.add(x["en"])
for key, wrong in D2['blanks'].items():
    si, j = map(int, key.split('.')); x = S[si]['sentences'][j]
    set_blank(x, x['blank']['answer'], wrong)

# ---- word example / exKo follow their sentence
sync = {}
for w in d['words']:
    if w['example'] in moved:
        si, j = moved[w['example']]; x = S[si]['sentences'][j]
        if w['id'] not in x['words'] and w['en'].split()[0] not in x['en'].lower():
            x = next(t for s in S for t in s['sentences'] if w['id'] in t['words'])
        w['example'], w['exKo'] = x['en'], x['ko']

# ---- nuance (A §4)
def card(si, kind):
    c = [n for n in S[si]['nuance'] if n['kind'] == kind]; assert len(c) == 1; return c[0]
def swap(si, mapping, notes=None, **kw):
    c = card(si, 'swap')
    for old, new in mapping.items():
        assert old in c['options'], old
        c['options'] = [new if v == old else v for v in c['options']]
        c['before'] = [new if v == old else v for v in c['before']]
        if c['answer'] == old: c['answer'] = new
    if notes: c['notes'] = {o: notes.get(o, c['notes'].get(o)) for o in c['options']}
    else: c['notes'] = {o: c['notes'][next((a for a, b in mapping.items() if b == o), o)] for o in c['options']}
    c.update(kw)

c = card(16, 'slider')
c['scale'][1] = "I'm suctioning, and I'll decide when he's clear to intubate."
c['why'] = "위기에서도 무엇을 하는지와 보이는 것을 짧게 알려야 팀이 같은 그림을 봐요. 삽관할 때를 정하거나 폐 치료까지 스스로 맡겠다고 하면 마취과의 판단을 넘어요."

swap(1, {"We're right here watching you the whole time.": "We're right here watching you, even after you're asleep."},
     ko="잠드신 뒤에도 저희가 바로 곁에서 지켜봐요")

A17 = "Stopping the suspected drug now — how much epinephrine do you want?"
W17 = "I'm giving the epinephrine myself right now."
swap(17, {"I'll bring epinephrine and fluids now — tell me what to stop.": A17,
          "I'm stopping the drug myself and giving epinephrine now.": W17},
     notes={"It's probably just a rash, so let's wait and watch.": "발진으로 단정하고 지켜보자는 말이라 의심 약을 멈추는 첫 단계가 늦어진다.",
            A17: "의심 약은 바로 멈췄다고 알리고, 에피네프린 용량은 마취과에 물어 준비한다.",
            W17: "에피네프린 투여를 혼자 정하는 말이라 마취과의 몫을 넘는다."},
     why="아나필락시스가 의심되면 의심 약을 바로 멈추는 것이 첫 단계예요. 간호사는 멈췄다고 알리고 에피네프린 용량을 물어 준비해요. 에피네프린 용량과 투여는 마취과 의사가 정해요. 단순 발진이라며 미루면 늦고, 직접 에피네프린을 주면 월권이에요.",
     ko="의심 약을 지금 멈추고 있어요 — 에피네프린은 얼마나 쓰실까요?")

A16 = "Suction is going and his head is to the side — it's still clearing."
W16 = "I'll start treating his lungs myself once it's clear."
swap(16, {"I'm suctioning now — tell me when you want him turned.": A16,
          "I'll turn him onto his side and start treating the lungs myself.": W16},
     notes={"Don't worry, it's probably nothing serious.": "보이는 것을 알리지 않고 별일 아니라고 넘겨 위기가 가볍게 들린다.",
            A16: "요청받은 흡인과 고개 돌리기를 하고 있다고 알리고, 아직 비워지는 중이라고 본 것을 말한다.",
            W16: "폐 치료를 혼자 시작하겠다는 말이라 마취과의 몫을 넘는다."},
     why="흡인이 일어나면 간호사는 요청받은 대로 흡인하고 고개를 옆으로 돌려 두며, 하는 일과 보이는 것을 소리 내어 알려요. 별일 아니라며 줄여 말하면 위기가 가볍게 들리고, 폐 치료를 스스로 시작하면 마취과의 판단을 넘어요.",
     ko="흡인 중이고 고개는 옆으로 돌려 뒀어요 — 아직 비워지는 중이에요")

c = card(12, 'slider')   # N5 plan A
a, mid, good = c['scale']; assert c['answerAt'] == 2 and good.startswith('Tape is holding')
c['scale'] = [a, good, mid]; c['answerAt'] = 1

card(8, 'swap')['why'] = "양손으로 마스크를 잡고 턱을 앞으로 밀어 주는 일은 간호사가 도울 수 있어요. 무엇을 도울지 구체적으로 말하면 지금 필요한 도움이 바로 이어져요. 내 일이 아니라고 물러서거나 마스크를 마음대로 바꾸면 환기가 늦어져요."
card(8, 'swap')['ko'] = "백으로 환기하시는 동안 제가 턱을 앞으로 밀어 올릴까요?"   # N7 / SK2
card(4, 'swap')['ko'] = "제가 용량을 복창할 테니 같이 확인해요"                     # SK1
card(18, 'slider')['cue'] = "유도 직후 환기가 갑자기 안 된다. 마취과 의사에게 무엇을 어떻게 보고할까?"   # N8

def context(si, new_en, old_tail=None, new_tail=None):
    c = card(si, 'context'); bad = [s for s in c['scenes'] if not s['ok']]; assert len(bad) == 1
    bad[0]['en'] = new_en
    if old_tail:
        assert c['why'].endswith(old_tail), c['why']
        c['why'] = c['why'][:-len(old_tail)] + new_tail
context(8, "I was thinking maybe, if it's okay with you, I could try holding the mask with both hands for a bit?",
        "마스크가 무엇인지 풀어 설명하면 그 시간이 아까워요.", "돌려 묻고 말을 늘이면 그 시간이 아까워요.")
context(18, "So I'm going to try my best to keep the seal on the mask tight, but I'm honestly not sure it's working yet.",
        "밀착이 무엇인지 풀어 설명하면 그 시간이 아까워요.", "망설이며 말을 늘이면 그 시간이 아까워요.")
context(20, "So I went ahead and opened the kit, and I laid out pretty much everything I could find, just in case.",
        "키트가 무엇인지 풀어 설명하면 그 시간이 아까워요.", "한 일을 길게 늘어놓으면 그 시간이 아까워요.")
context(4, "The paralytic dose is calculated from your weight.")

# ---- order
for si, o in D3['order'].items():
    card_ = S[si]['order']
    if 'why' in o: card_['why'] = o['why']
    for n, patch in o['lines'].items():
        card_['lines'][n - 1].update(patch)

yaml.safe_dump(d, open(P(f'{T}.yaml'), 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)

# ---- changes list (pre-fix entries + this step)
ch = load(f'changes-{T}.pre-fix.yaml')
L = ch['changes']
base_w = {w['id']: w for w in pre['words']}
WHY_W = {'w-drawup': 'w-prep와 ko가 같아 「뽑다」로 가른다', 'w-stay': 'w-beside와 ko가 거의 같아 가른다',
         'w-rise': '문장에서 명사라 ko를 「상승」으로', 'w-wideopen': '수액 속도에 맞는 우리말로'}
for w in d['words']:
    f = [k for k in ('en', 'ko', 'ipa', 'icon', 'example') if w[k] != base_w[w['id']][k]]
    if not f: continue
    why = [WHY_W[w['id']]] if w['id'] in WHY_W else []
    if 'example' in f: why.append('예문 문장이 바뀌어 example을 맞춘다')
    why = '; '.join(why)
    e = next((c for c in L if c['kind'] == 'word' and c['id'] == w['id']), None)
    if e:
        e['fields'] = list(dict.fromkeys(e['fields'] + f)); e['why'] += ' / ' + why
    else:
        L.append({'kind': 'word', 'id': w['id'], 'fields': f, 'why': why})
for (si, j), f in sorted(changed.items()):
    title = S[si]['title']
    if (title, j) == ('후두마스크 대안 준비', 4): why = 'V15 — 뉘앙스 context 카드의 backup을 쓰던 문장이 14.3 교체로 없어져, 이 문장에 backup을 넣음(검토 목록 밖)'
    elif 'en' in f: why = '검토 A §5-1·§9-1-2 — 문장 교체(역할 범위·사실·tagline 이어짐)'
    elif 'ko' in f: why = '검토 A §5-2 — keyPhrase ko 바로잡음'
    else: why = '검토 A §5-1 — chunks를 구 경계로'
    e = next((c for c in L if c['kind'] == 'sentence' and c['situation'] == title and c['index'] == j), None)
    if e:
        e['fields'] = list(dict.fromkeys(e['fields'] + f)); e['why'] += ' / ' + why
    else:
        L.append({'kind': 'sentence', 'situation': title, 'index': j, 'fields': f, 'why': why})
yaml.safe_dump(ch, open(P(f'changes-{T}.yaml'), 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)
print('sentences with v44 changes', len(changed), '| changes entries', len(L))

# ---- self checks and field-level diff (_fixcheck_<theme>.txt)
def walk(a, b, path, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in list(dict.fromkeys(list(a) + list(b))):
            walk(a.get(k), b.get(k), f'{path}.{k}' if path else k, out)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b) and any(isinstance(v, (dict, list)) for v in a):
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, f'{path}[{x["id"] if isinstance(x, dict) and "id" in x else i}]', out)
    elif a != b:
        out.append(f'{path}\n  - {a!r}\n  + {b!r}')

kp_total = 0; kp_changed = []
kp = set()
import json, glob
src = json.load(open(glob.glob(os.path.join(W, '..', '**', f'in-{T}.json'), recursive=True)[0], encoding='utf-8'))
for s, meta in zip(pre['situations'], src['situations']):
    assert s['title'] == meta['title']
for si, (s, meta) in enumerate(zip(pre['situations'], src['situations'])):
    for j, x in enumerate(s['sentences']):
        if x['en'] in meta['keyPhrases']:
            kp_total += 1; y = d['situations'][si]['sentences'][j]
            if (x['en'], x['chunks']) != (y['en'], y['chunks']): kp_changed.append((si, j))
assert kp_total == 63 and not kp_changed, (kp_total, kp_changed)

def lists_ok(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items(): lists_ok(v, f'{path}.{k}')
    elif isinstance(o, list):
        for v in o:
            assert not isinstance(v, bool) and v not in ('True', 'False', 'None') and v is not None, (path, v)
            lists_ok(v, path)
lists_ok(d)
assert open(P(f'{T}.yaml'), encoding='utf-8').read().count('notes에') == 0
for s in d['situations']:
    for x in s['sentences']:
        a = x['blank']['answer']
        assert x['en'].count(a) == 1, (x['en'], a)
        assert x['decoy'] not in x['chunks'] and x['decoy'] not in x['en'], (x['en'], x['decoy'])
        if x['en'].endswith('?') and x['en'] in moved_new:
            assert all(v.endswith('?') for v in x['distractorsKo']), x['en']
o1, o2 = [], []
walk(pre, d, '', o1); walk(B, d, '', o2)
with open(P(f'_fixcheck_{T}.txt'), 'w', encoding='utf-8') as f:
    f.write(f'keyPhrase en/chunks checked {kp_total}, changed {len(kp_changed)}\n')
    f.write(f'\n===== result vs pre-fix ({len(o1)} fields) =====\n' + '\n'.join(o1))
    f.write(f'\n\n===== result vs review-B copy ({len(o2)} fields) =====\n' + '\n'.join(o2) + '\n')
print('diff fields vs pre-fix', len(o1), '| vs B copy', len(o2), '| KP', kp_total, 'changed', len(kp_changed))
