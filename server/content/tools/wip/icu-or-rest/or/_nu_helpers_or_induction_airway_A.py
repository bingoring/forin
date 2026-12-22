import yaml

def slider(words, cue, scale, at, why, ex_ko):
    return {'kind': 'slider', 'words': words, 'cue': cue, 'scale': scale, 'answerAt': at,
            'why': why, 'example': scale[at], 'exKo': ex_ko}

def context(words, word, ko, scenes, why):
    out = []
    for who, icon, en, ok, fix in scenes:
        d = {'who': who, 'icon': icon, 'en': en, 'ok': ok}
        if not ok:
            assert fix, en
            d['fix'] = fix
        out.append(d)
    return {'kind': 'context', 'words': words, 'word': word, 'ko': ko, 'scenes': out, 'why': why}

def swap(words, who, icon, before1, options, ai, notes, why, ko):
    assert before1 in options and options[ai] != before1
    return {'kind': 'swap', 'words': words, 'who': who, 'icon': icon,
            'before': ['', before1, ''], 'options': options, 'answer': options[ai],
            'notes': dict(zip(options, notes)), 'why': why, 'ko': ko}

def dump(D, path):
    with open(path, 'w', encoding='utf-8') as f:
        yaml.safe_dump([{'sit': s, 'items': items} for s, items in D], f, allow_unicode=True, sort_keys=False, width=200)
    print(path, len(D))
