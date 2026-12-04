"""A 검토(or-surgical-fire) 다시 나눈 chunks 확인 — 읽기 전용(V5·V8·V9)."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
C = {
 'K2 16.1': ("Saline's ready for the airway once you remove the tube.", ["Saline's ready", "for the airway", "once", "you remove the tube", "."]),
 'S2 10.4': ("I'll watch the field carefully while you manage the FiO2.", ["I'll watch", "the field carefully", "while", "you manage the FiO2", "."]),
 'S3 16.3': ("I'll call for help while you stop ventilation and disconnect the circuit!", ["I'll call for help", "while", "you stop ventilation", "and disconnect the circuit", "!"]),
 'S4 18.3': ("While you shut off the gas, I'll pull the burning drapes away!", ["While", "you shut off the gas", ", I'll pull", "the burning drapes away", "!"]),
 'S9 19.4': ("I'll call for help while you pull the alarm.", ["I'll", "call for help", "while", "you pull the alarm", "."]),
 'S7 12.3': ("I'll call it out every time before you activate it.", ["I'll call it out", "every time", "before", "you activate it", "."]),
}
for k, (en, ch) in C.items():
    print(k, 'V5', V.assembles_to(ch, en), 'V8', V.meaningful_chunks(ch), '>=', V.min_chunks_for(en), 'V9', V.dangling_chunks(ch))
