import sys
sys.path.insert(0,'/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools')
from verify_lesson_content import assembles_to, min_chunks_for, meaningful_chunks, dangling_chunks, word_appears
alts = {
 # 비KP 새 문장·청크
 'S1 17.3': ("Immediate-use sterilization works, but it's not our first choice.", ["Immediate-use sterilization", "works,", "but it's not", "our first choice", "."]),
 'S2 16.4': ("We'll pull a verified set right away.", ["We'll pull", "a verified set", "right away", "."]),
 'S2 16.4keep': ("We'll pull a verified set before the next case.", ["We'll pull", "a verified set", "before", "the next case", "."]),
 'S3 1.4': ("The edge of the table marks the sterile boundary.", ["The edge", "of the table", "marks", "the sterile boundary", "."]),
 'S3 7.3': ("I saw your hand cross over the sterile side.", ["I saw", "your hand cross", "over", "the sterile side", "."]),
 'S3 19.4': ("A slower, sterile start is safer than a fast, contaminated one.", ["A slower, sterile start", "is safer", "than", "a fast, contaminated one", "."]),
 'S3 2.3': ("I'll check the seal before I peel it open.", ["I'll check", "the seal", "before", "I peel it open", "."]),
 # KP 대안
 'K 11.1alt': ("Only the front from chest to table level stays sterile.", ["Only the front", "from chest", "to table level", "stays sterile", "."]),
 'K 7.2alt': ("Let's treat that section as contaminated.", ["Let's treat", "that section", "as contaminated", "."]),
 'K 2.1alt': ("Place it on the sterile field without touching the edge.", ["Place it", "on the sterile field", "without touching", "the edge", "."]),
 'K 10.1alt': ("Please keep as far from the drapes as you can.", ["Please keep", "as far", "from the drapes", "as you can", "."]),
 # KP 청크 구 경계 대안
 'C 5.0': ("We need maximal sterile barrier precautions for this line.", ["We need", "maximal sterile barrier precautions", "for this line", "."]),
 'C 6.0': ("There's a wet spot — that's strike-through contamination.", ["There's a wet spot", "— that's", "strike-through contamination", "."]),
 'C 10.0': ("Please step back from the sterile field.", ["Please step back", "from", "the sterile field", "."]),
 'C 13.1': ("Don't pick it back up onto the sterile area.", ["Don't pick it", "back up", "onto", "the sterile area", "."]),
 'C 15.0': ("We have a major break in the sterile field.", ["We have", "a major break", "in", "the sterile field", "."]),
 'C 17.0': ("Can we immediate-use steam sterilize this one?", ["Can we", "immediate-use steam sterilize", "this one", "?"]),
 'C 18.1': ("I need you to step back out of the sterile zone.", ["I need you", "to step back", "out of", "the sterile zone", "."]),
 'C 19.1': ("Give me a second to keep this field sterile.", ["Give me", "a second", "to keep", "this field sterile", "."]),
 'C 19.2': ("Rushing now risks a serious infection later.", ["Rushing now", "risks", "a serious infection", "later", "."]),
 'C 2.0': ("I'll peel the pack open away from the field.", ["I'll peel", "the pack open", "away", "from the field", "."]),
 'C 5.1': ("Cap, mask, sterile gown, gloves, and a full-body drape.", ["Cap, mask,", "sterile gown,", "gloves,", "and a full-body drape", "."]),
}
for k,(en,ch) in alts.items():
    print(f"{k:12} V5={assembles_to(ch,en)} V8={meaningful_chunks(ch)}>={min_chunks_for(en)}:{meaningful_chunks(ch)>=min_chunks_for(en)} V9={dangling_chunks(ch) or 'ok'}")
print()
for en,w in [("Cap, mask, sterile gown, gloves, and a full-body drape.","full-body"),("I'll drape the patient head to toe.","head to toe"),
 ("Let's put on our gowns and gloves before we start.","put on"),("We need at least a foot of clearance from the drapes.","at least"),
 ("Everything on the field is accounted for.","account for"),("There's a wet spot — that's strike-through contamination.","strike-through"),
 ("Street clothes can't come this close to the field.","street clothes"),("How fast can we turn it around?","turn around"),
 ("You can observe from over here safely.","safely"),("We'll move it slowly so nothing brushes the drape.","slowly"),
 ("We report it and manage the risk transparently.","transparently"),("Immediate-use sterilization works, but it's not our first choice.","immediate"),
 ("Immediate-use sterilization works, but it's not our first choice.","sterilize"),("Immediate-use sterilization works, but it's not our first choice.","work"),
 ("Only the front from chest to table level stays sterile.","table"),("Only the front from chest to table level stays sterile.","level"),
 ("Everyone step back until the field is re-established.","establish"),("Let's treat that section as contaminated.","contaminate"),
 ("We'll pull a verified set right away.","verify"),("We'll pull a verified set right away.","right")]:
    print(f"{w!r:18} in {en!r}: {word_appears(en,w)}")
print()
for en,ch in [("I need you to step back out of the sterile zone.",["I need you","to step back","out of the sterile zone","."]),
              ("I need you to step back out of the sterile zone.",["I need you","to step back out","of the sterile zone","."]),
              ("We need maximal sterile barrier precautions for this line.",["We need","maximal","sterile barrier precautions","for this line","."])]:
    print(ch, assembles_to(ch,en), meaningful_chunks(ch), min_chunks_for(en), dangling_chunks(ch))
