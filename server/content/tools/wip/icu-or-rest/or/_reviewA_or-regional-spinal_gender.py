"""reviewA or-regional-spinal: 환자 성별과 대명사(he/she/his/her/him) 전수 대조."""
import re, yaml, pathlib
HERE = pathlib.Path(__file__).resolve().parent
d = yaml.safe_load(open(HERE/'or-regional-spinal.yaml'))
topics = yaml.safe_load(open(HERE.parents[3]/'nurse'/'topics'/'or.yaml'))
if True:
    # find list of dicts with theme
    def walk(o):
        if isinstance(o, list):
            for x in o: yield from walk(x)
        elif isinstance(o, dict):
            if o.get('theme')=='or-regional-spinal' and 'persona' in o: yield o
            else:
                for v in o.values(): yield from walk(v)
    seeds = list(walk(topics))
F = re.compile(r"\b(she|her|hers|herself)\b", re.I)
M = re.compile(r"\b(he|his|him|himself)\b", re.I)
def texts(i, s):
    for j, se in enumerate(s['sentences']):
        yield f"{i}.{j} en", se['en']
    for k, o in enumerate(s.get('order') or []):
        t = o.get('en') if isinstance(o, dict) else str(o)
        yield f"order[{i}].{k}", t
    for n in s['nuance']:
        kd = n['kind']
        for key in ('cue','example'):
            if n.get(key): yield f"{kd}[{i}].{key}", n[key]
        for a, t in enumerate(n.get('scale') or []): yield f"{kd}[{i}].scale[{a}]", t
        for a, sc in enumerate(n.get('scenes') or []):
            yield f"{kd}[{i}].scene[{a}]", sc['en']
            if sc.get('fix'): yield f"{kd}[{i}].scene[{a}].fix", sc['fix']
        for a, t in enumerate(n.get('options') or []): yield f"{kd}[{i}].opt[{a}]", t
        for a, t in enumerate(n.get('before') or []):
            if t: yield f"{kd}[{i}].before[{a}]", t
for i, s in enumerate(d['situations']):
    seed = seeds[i] if i < len(seeds) else {}
    p = seed.get('persona', {})
    role = seed.get('role') or seed.get('counterpartRole')
    g = p.get('gender')
    tag = seed.get('tagline','')
    hits = []
    for lab, t in list(texts(i, s)) + [(f"tagline[{i}]", tag)]:
        f = F.findall(t); m = M.findall(t)
        if f or m: hits.append((lab, 'F' if f else '', 'M' if m else '', t))
    fs = sum(1 for h in hits if h[1]); ms = sum(1 for h in hits if h[2])
    print(f"=== {i} {s['title']} persona={p.get('name')} {p.get('sub')} gender={g}  F-lines={fs} M-lines={ms}")
    for h in hits:
        print(f"   {h[1]}{h[2]:1} {h[0]}: {h[3]}")
