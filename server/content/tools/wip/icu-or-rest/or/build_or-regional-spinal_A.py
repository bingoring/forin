#!/usr/bin/env python3
"""or-regional-spinal A(단어·뉘앙스): base에 v45 필드와 nuance를 얹고 결정 11 정리를 한다."""
import glob, os, re, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
THEME = 'or-regional-spinal'
BASE = os.path.join(HERE, f'base-{THEME}.yaml')
OUT = os.path.join(HERE, f'{THEME}.A.yaml')
CHG = os.path.join(HERE, f'changes-{THEME}.yaml')

REMOVE_COMMON = ['w-time', 'w-now', 'w-know', 'w-go', 'w-good', 'w-head']
REMOVE_JUDGE = {
    'w-nice': 'nice deep breath의 nice는 쉬운 수식어이고 w-easy와 ko(편안한)가 겹쳐 듣고 뜻 고르기에서 정답이 둘이 된다',
    'w-then': "now and then의 then 하나뿐이고 헤드워드 ko(때때로)가 낱말 then과 맞지 않는다",
    'w-get': 'get ready·get the cart·getting worse·get a headache처럼 쓰임이 갈려 헤드워드 ko(생기다)와 맞는 문장이 하나뿐이다. 간호사가 이미 아는 말',
    'w-take': '11.0 take her anticoagulant(복용하다)와 13.1 take a breath로 쓰임이 갈린다. 간호사가 이미 아는 말',
    'w-more': 'add more coverage의 more — 쉬운 말이다',
    'w-cat': 'like a cat — 쉬운 말이고 문장 하나뿐이다',
    'w-here': 'touch here — 쉬운 말이고 문장 하나뿐이다',
    'w-every': 'every step — 쉬운 말이고 문장 하나뿐이다',
    'w-little': 'drift off a little — 쉬운 말이다',
    'w-make': 'can make the headache worse(~하게 만들다)라 헤드워드 ko(만들다)와 맞지 않고, 간호사가 이미 아는 말',
}
REMOVED = REMOVE_COMMON + list(REMOVE_JUDGE)

KO_FIX = {
    'w-pressure': ('압력(혈압·눌림)', '문장은 혈압(3.1·7.0·7.3)과 눌리는 느낌(1.1·4.1)에 두루 쓰여 한쪽 뜻만 적으면 절반이 어긋난다'),
    'w-check': ('살펴 확인하다', 'w-confirm(확인하다)과 ko가 똑같아 듣고 뜻 고르기에서 정답이 둘이 된다. 문장 ko는 그대로 「확인」이 들어간다'),
    'w-fall': ('떨어지다(하락)', 'w-drop(떨어지다)과 ko가 똑같아 정답이 둘이 된다. 문장 ko의 「떨어지고」는 그대로 들어간다'),
    'w-site': ('(수술) 부위', 'w-area(부위)와 ko가 똑같아 정답이 둘이 된다. 문장은 surgical site'),
    'w-help': ('돕다(도움)', 'call for help 같은 명사 쓰임이 문장 대부분이라 도움을 함께 적는다'),
}

# 문장 태그 변경: (상황 제목, index) → (뺄 id 목록, 이유)
SENT_TAG = {
    ('무균 준비 보조', 4): (['w-hold'], "hold still(가만히 있다)의 hold는 헤드워드 ko(붙잡다)와 맞지 않는다"),
    ('시술 중 활력 감시', 4): (['w-still'], "'아직'의 still이라 헤드워드 ko(가만히)와 맞지 않는다"),
    ('부위마취 실패 보완', 0): (['w-still'], "'아직'의 still이라 헤드워드 ko(가만히)와 맞지 않는다"),
    ('부위마취 실패 보완', 3): (['w-still'], "'아직'의 still이라 헤드워드 ko(가만히)와 맞지 않는다"),
    ('척추혈종 신경 악화', 1): (['w-still'], "'아직'의 still이라 헤드워드 ko(가만히)와 맞지 않는다"),
    ('척추혈종 신경 악화', 3): (['w-still'], "'아직'의 still이라 헤드워드 ko(가만히)와 맞지 않는다"),
    ('말초신경블록 부위 확인', 1): (['w-right'], "right shoulder(오른쪽)라 헤드워드 ko(딱 맞는·바로)와 맞지 않는다"),
    ('두통 예방 소통', 2): (['w-stay', 'w-rest'], "Staying hydrated·resting(유지하다·쉬다)이라 헤드워드 ko(그대로 있다·얹다)와 맞지 않는다"),
    ('진정 병용 감시', 4): (['w-rest'], "while you rest(쉬다)라 헤드워드 ko(얹다)와 맞지 않는다"),
}


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()


def load(kind):
    data = {}
    for fn in sorted(glob.glob(os.path.join(HERE, f'add_{THEME}_A_{kind}_*.yaml'))):
        d = yaml.safe_load(open(fn, encoding='utf-8'))
        for k, v in d.items():
            if k in data:
                sys.exit(f'duplicate {kind} data {k}')
            data[k] = v
    return data


SPECIAL = {'y', 'n', 'on', 'off', 'yes', 'no', 'true', 'false', 'null', '~'}


def str_rep(dumper, s):
    if s.lower() in SPECIAL:
        return dumper.represent_scalar('tag:yaml.org,2002:str', s, style='"')
    return dumper.represent_scalar('tag:yaml.org,2002:str', s)


yaml.add_representer(str, str_rep)


def main():
    base = yaml.safe_load(open(BASE, encoding='utf-8'))
    wdata = load('words')
    ndata = load('nuance')
    changes = []

    sent_ko = {}
    for s in base['situations']:
        for i, x in enumerate(s['sentences']):
            sent_ko[norm(x['en'])] = x['ko']
            before = list(x['words'])
            drop, why = SENT_TAG.get((s['title'], i), ([], ''))
            after = [w for w in before if w not in REMOVED and w not in drop]
            if after != before:
                removed = [w for w in before if w not in after]
                for d in drop:
                    if d not in before:
                        sys.exit(f'SENT_TAG drop {d} not in {s["title"]} {i}')
                if drop:
                    changes.append({'kind': 'sentence', 'situation': s['title'], 'index': i, 'fields': ['words'],
                                    'why': '뺌 ' + ', '.join(w for w in removed if w in drop) + (
                                        '; ' + ', '.join(w for w in removed if w not in drop) + ' 정리' if any(w not in drop for w in removed) else '') + f' — {why}'})
                else:
                    changes.append({'kind': 'sentence', 'situation': s['title'], 'index': i, 'fields': ['words'],
                                    'why': '뺌 ' + ', '.join(removed) + ' — 너무 쉬운 단어 정리'})
                x['words'] = after
            if not x['words']:
                print('EMPTY words:', s['title'], i, x['en'])

    words = []
    for w in base['words']:
        if w['id'] in REMOVED:
            continue
        words.append(w)
    miss = []
    for w in words:
        d = wdata.get(w['id'])
        if d is None:
            miss.append(w['id']); continue
        if w['id'] in KO_FIX:
            w['ko'] = KO_FIX[w['id']][0]
        exko = sent_ko.get(norm(w['example']))
        if exko is None:
            sys.exit(f"no sentence matches example of {w['id']}: {w['example']}")
        w['exKo'] = exko
        w['cue'] = d['c']; w['tag'] = d['t']
        w['distractorsEn'] = d['e']; w['distractorsKo'] = d['k']
        w['chips'] = d['ch']; w['decoyChips'] = d['d']
    if miss:
        sys.exit(f'missing word data: {miss}')
    extra = set(wdata) - {w['id'] for w in words}
    if extra:
        sys.exit(f'word data for unknown/removed ids: {sorted(extra)}')

    titles = {s['title'] for s in base['situations']}
    if set(ndata) != titles:
        sys.exit(f'nuance titles mismatch: {sorted(titles ^ set(ndata))}')
    for s in base['situations']:
        s['nuance'] = ndata[s['title']]
        ids = {w for x in s['sentences'] for w in x['words']}
        if len(ids) < 8:
            sys.exit(f"V3 floor {s['title']} {len(ids)}")
        for n in s['nuance']:
            for wid in n['words']:
                if wid not in ids:
                    sys.exit(f"nuance word {wid} not in {s['title']}")

    ch = []
    for wid in REMOVE_COMMON:
        ch.append({'kind': 'word-remove', 'id': wid, 'why': f'너무 쉬움 — 공통 쉬운 단어 목록({wid[2:]}); 어느 문장도 태그하지 않게 됐다'})
    for wid, why in REMOVE_JUDGE.items():
        ch.append({'kind': 'word-remove', 'id': wid, 'why': why + '; 어느 문장도 태그하지 않게 됐다'})
    for wid, (ko, why) in KO_FIX.items():
        ch.append({'kind': 'word', 'id': wid, 'fields': ['ko'], 'why': why})
    ch.extend(changes)
    with open(CHG, 'w', encoding='utf-8') as f:
        yaml.dump({'theme': THEME, 'changes': ch}, f, allow_unicode=True, sort_keys=False, width=1000)
    base['words'] = words
    with open(OUT, 'w', encoding='utf-8') as f:
        yaml.dump(base, f, allow_unicode=True, sort_keys=False, width=1000)
    print(f'words {len(words)} situations {len(base["situations"])} changes {len(ch)}')


main()
