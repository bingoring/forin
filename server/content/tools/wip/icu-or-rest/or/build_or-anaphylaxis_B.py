#!/usr/bin/env python3
"""or-anaphylaxis, half B (v46 sentence fields + order cards). Overlays add_*_B_N.yaml on base."""
import os
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
T = "or-anaphylaxis"


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    base = load(f"base-{T}.yaml")
    adds = {}
    for i in (1, 2, 3):
        for a in load(f"add_{T}_B_{i}.yaml"):
            assert a["title"] not in adds, a["title"]
            adds[a["title"]] = a
    assert set(adds) == {s["title"] for s in base["situations"]}
    n = 0
    for sit in base["situations"]:
        a = adds[sit["title"]]
        assert len(a["s"]) == len(sit["sentences"]), sit["title"]
        for sent, row in zip(sit["sentences"], a["s"]):
            tag, icon, why, decoy, d1, d2, (ans, *wrong) = row
            opts = list(wrong)
            # answer slot rotates 0,2,1,3,... so the four positions stay even
            opts.insert((n * 3 + n // 4) % 4, ans)
            sent.update(tag=tag, icon=icon, why=why, decoy=decoy,
                        distractorsKo=[d1[1], d2[1]],
                        blank={"answer": ans, "options": [{"en": o} for o in opts]})
            n += 1
        o = a["order"]
        sit["order"] = {"ko": o["ko"], "why": o["why"],
                        "lines": [{"en": l[0], "icon": l[1], "ko": l[2], "note": l[3]} for l in o["lines"]]}
    with open(os.path.join(HERE, f"{T}.B.yaml"), "w", encoding="utf-8") as f:
        yaml.safe_dump(base, f, allow_unicode=True, sort_keys=False, width=1000)
    print("sentences", n)


if __name__ == "__main__":
    main()
