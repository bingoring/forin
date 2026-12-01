#!/usr/bin/env python3
"""or-preop-anxiety A(단어·뉘앙스): base에 v45 필드와 nuance를 얹고 결정 11 정리를 한다."""
import glob, os, re, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
THEME = 'or-preop-anxiety'
BASE = os.path.join(HERE, f'base-{THEME}.yaml')
OUT = os.path.join(HERE, f'{THEME}.A.yaml')
CHG = os.path.join(HERE, f'changes-{THEME}.yaml')

REMOVE_COMMON = ['w-time', 'w-minute', 'w-come', 'w-room', 'w-family', 'w-nurse', 'w-body',
                 'w-hand', 'w-know', 'w-see', 'w-today', 'w-good']
REMOVE_JUDGE = {
    'w-take': '가벼운 동사(take your time·take a breath·take care)가 대부분이라 헤드워드 ko(데려가다)와 맞는 문장이 하나뿐이다. 간호사가 이미 아는 말',
    'w-make': 'make sure·make a decision·make that easier처럼 쓰임이 갈려 헤드워드 ko(만들다)와 맞는 문장이 적고, 간호사가 이미 아는 말',
    'w-operation': 'w-surgery와 ko(수술)가 같아 듣고 뜻 고르기에서 정답이 둘이 되고, 쉬운 말',
    'w-little': 'w-bit과 ko(조금)가 같아 듣고 뜻 고르기에서 정답이 둘이 되고, 쉬운 말',
}
REMOVED = REMOVE_COMMON + list(REMOVE_JUDGE)

KO_FIX = {
    'w-shift': ('(일정이) 밀리다', 'w-change와 ko(바뀌다)가 같아 듣고 뜻 고르기에서 정답이 둘이 된다. 문장은 일정이 밀렸다는 뜻'),
    'w-while': ('한동안', 'w-during과 ko(동안)가 같아 정답이 둘이 된다. 문장은 for a while(한동안)'),
    'w-say': ('(말을) 하다', 'w-tell과 ko(말하다)가 같아 정답이 둘이 된다. 문장은 say anything(말을 하다)'),
}

# 문장 태그 변경: (상황 제목, index) → (뺄 id, 더할 id, 이유)
SENT_TAG = {
    ('과호흡 진정 요구', 3): ([ 'w-fast' ], [], "'breathing fast'의 fast는 빠르게(부사)라 헤드워드 ko(금식하다)와 맞지 않아 태그를 뺀다"),
    ('과호흡 진정 요구', 4): ([], ['w-breath'], "새 단어 w-breath(one breath at a time)를 태그한다 — w-fast를 빼면 8개가 모자란다"),
    ('심호흡 이완 유도', 5): ([], ['w-breath'], "새 단어 w-breath(Each breath)를 태그한다"),
    ('극심한 공황 발작', 4): ([], ['w-breath'], "새 단어 w-breath(each breath out)를 태그한다"),
}

NEW_WORDS = [{
    'id': 'w-breath', 'en': 'breath', 'ipa': '/brɛθ/', 'ko': '숨', 'icon': 'monitor',
    'example': "Let's slow everything down, one breath at a time.",
    'cue': '한 번 들이쉬었다 내쉬는 공기의 오고감, 숨 한 번 한 번', 'tag': '호흡·이완',
    'e': ['breadth', 'birth'], 'k': ['맥박', '기침'], 'ch': [['breath']], 'd': ['bath'],
}]


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()


def load_words():
    data = {}
    for fn in sorted(glob.glob(os.path.join(HERE, f'add_{THEME}_A_words_*.yaml'))):
        d = yaml.safe_load(open(fn, encoding='utf-8'))
        for k, v in d.items():
            if k in data:
                sys.exit(f'duplicate word data {k}')
            data[k] = v
    return data


def load_nuance():
    data = {}
    for fn in sorted(glob.glob(os.path.join(HERE, f'add_{THEME}_A_nuance_*.yaml'))):
        d = yaml.safe_load(open(fn, encoding='utf-8'))
        for k, v in d.items():
            if k in data:
                sys.exit(f'duplicate nuance data {k}')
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
    wdata = load_words()
    ndata = load_nuance()
    changes = []

    # 1) 문장 태그 정리
    sent_ko = {}  # norm(en) -> ko
    for s in base['situations']:
        for i, x in enumerate(s['sentences']):
            sent_ko[norm(x['en'])] = x['ko']
            before = list(x['words'])
            after = [w for w in before if w not in REMOVED]
            drop, add, why = SENT_TAG.get((s['title'], i), ([], [], ''))
            after = [w for w in after if w not in drop] + add
            if after != before:
                removed = [w for w in before if w not in after]
                added = [w for w in after if w not in before]
                msg = []
                if removed:
                    msg.append('뺌 ' + ', '.join(removed))
                if added:
                    msg.append('더함 ' + ', '.join(added))
                changes.append({'kind': 'sentence', 'situation': s['title'], 'index': i, 'fields': ['words'],
                                'why': '; '.join(msg) + (f' — {why}' if why else ' — 너무 쉬운 단어 정리')})
                x['words'] = after
            if not x['words']:
                print('EMPTY words:', s['title'], i, x['en'])

    # 2) 단어
    words = []
    for w in base['words']:
        if w['id'] in REMOVED:
            continue
        words.append(w)
    for nw in NEW_WORDS:
        words.append({k: nw[k] for k in ('id', 'en', 'ipa', 'ko', 'icon', 'example')})
    nw = NEW_WORDS[0]
    wdata['w-breath'] = {'c': nw['cue'], 't': nw['tag'], 'e': nw['e'], 'k': nw['k'], 'ch': nw['ch'], 'd': nw['d']}

    miss = []
    for w in words:
        d = wdata.get(w['id'])
        if d is None:
            miss.append(w['id'])
            continue
        if w['id'] in KO_FIX:
            w['ko'] = KO_FIX[w['id']][0]
        ex = norm(w['example'])
        exko = sent_ko.get(ex)
        if exko is None:
            sys.exit(f"no sentence matches example of {w['id']}: {w['example']}")
        w['exKo'] = exko
        w['cue'] = d['c']
        w['tag'] = d['t']
        w['distractorsEn'] = d['e']
        w['distractorsKo'] = d['k']
        w['chips'] = d['ch']
        w['decoyChips'] = d['d']
    if miss:
        sys.exit(f'missing word data: {miss}')
    extra = set(wdata) - {w['id'] for w in words}
    if extra:
        sys.exit(f'word data for unknown/removed ids: {sorted(extra)}')

    # 3) 뉘앙스
    titles = {s['title'] for s in base['situations']}
    if set(ndata) != titles:
        sys.exit(f'nuance titles mismatch: {sorted(titles ^ set(ndata))}')
    for s in base['situations']:
        s['nuance'] = ndata[s['title']]
        ids = {w for x in s['sentences'] for w in x['words']}
        if len(ids) < 8:
            sys.exit(f"V3 floor {s['title']} {len(ids)}")

    # 4) 변경 목록
    ch = []
    for wid in REMOVE_COMMON:
        ch.append({'kind': 'word-remove', 'id': wid, 'why': f'너무 쉬움 — 공통 쉬운 단어 목록({wid[2:]}); 어느 문장도 태그하지 않게 됐다'})
    for wid, why in REMOVE_JUDGE.items():
        ch.append({'kind': 'word-remove', 'id': wid, 'why': why + '; 어느 문장도 태그하지 않게 됐다'})
    ch.append({'kind': 'word-add', 'id': 'w-breath', 'why': '문장 3개에 이미 나오는 breath — w-fast 태그를 빼면 과호흡 상황의 서로 다른 단어가 8개 밑으로 떨어진다'})
    for wid, (ko, why) in KO_FIX.items():
        ch.append({'kind': 'word', 'id': wid, 'fields': ['ko'], 'why': why})
    ch.extend(changes)
    out = {'theme': THEME, 'changes': ch}
    with open(CHG, 'w', encoding='utf-8') as f:
        yaml.dump(out, f, allow_unicode=True, sort_keys=False, width=1000)

    base['words'] = words
    with open(OUT, 'w', encoding='utf-8') as f:
        yaml.dump(base, f, allow_unicode=True, sort_keys=False, width=1000)
    print(f'words {len(words)} situations {len(base["situations"])} changes {len(ch)}')


main()
