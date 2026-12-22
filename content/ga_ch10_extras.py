# -*- coding: utf-8 -*-
"""Chapter 10 (Introduction to GA and Sedation): diagrams, flashcards, presets, cheat rows.
Loaded at the end of ga_extras.py. Original inline SVG only."""
from content.ga_extras import (
    _add, _svg, _t, _b, _line, _title, _GRN, _BLU, _AMB, _RED, _SLT,
    GA_COMPARISONS, GA_CHEAT_KEY_POINTS, GA_CHEAT_SECTIONS,
)


def _svg_components():
    body = _title("Components of general anesthesia (OMS Reference p217)")
    body += _b(230, 100, 180, 56, ["GENERAL", "ANESTHESIA", "reversible"], _SLT, 10)
    for x, y, head, sub, pal in ((20, 36, "Analgesia", "no pain", _GRN), (440, 36, "Amnesia", "no memory", _BLU),
                                 (20, 180, "Unconsciousness", "and loss of autonomic reflexes", _AMB),
                                 (440, 180, "Muscle relaxation", "skeletal muscle", _RED)):
        body += _b(x, y, 180, 40, [head, sub], pal, 9.5)
        body += _line(320, 128, x + 90, y + 20, arrow=False, color="#94a3b8")
    body += _b(230, 100, 180, 56, ["GENERAL", "ANESTHESIA", "reversible"], _SLT, 10)
    body += _b(110, 240, 420, 34, ["Balanced anesthesia: several drugs, each in smaller quantity"], _GRN, 10)
    return _svg(640, 288, body)


def _svg_depth():
    body = _title("Dose related continuum of CNS depression (OMS Reference p218)")
    body += _line(30, 60, 610, 200)
    body += _t(40, 50, "dose rising", 10, "#475569")
    for x, y, head, sub, pal in ((30, 80, "Light sedation", "conscious, calm, drowsy", _GRN),
                                 (180, 115, "Deep sedation", "asleep, arousable", _BLU),
                                 (330, 150, "Light GA", "cannot be aroused", _AMB),
                                 (480, 185, "Deeper GA", "more drug given", _RED)):
        body += _b(x, y + 20, 130, 42, [head, sub], pal, 9)
    body += _t(320, 270, "The line of consciousness is crossed between deep sedation and light GA", 10, "#0f172a", "middle")
    return _svg(640, 284, body)


def _svg_chair():
    body = _title("Shortfalls of general anesthesia in a dental chair (OMS Reference p218)")
    body += '<circle cx="300" cy="80" r="26" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>'
    body += '<path d="M290 106 L280 190 L380 196 L390 258" fill="none" stroke="#1e3a8a" stroke-width="16" stroke-linecap="round"/>'
    body += '<path d="M262 100 L262 204 L372 212" fill="none" stroke="#64748b" stroke-width="6"/>'
    body += _b(14, 34, 190, 52, ["Shared unprotected airway", "aspiration, laryngospasm", "throat pack essential"], _RED, 9)
    body += _line(204, 62, 272, 84)
    body += _b(436, 34, 190, 40, ["Trigeminal stimulation", "dysrhythmias common"], _AMB, 9)
    body += _line(436, 56, 328, 78)
    body += _b(14, 120, 190, 52, ["Sitting position", "air embolism", "low venous return"], _BLU, 9)
    body += _line(204, 146, 276, 156)
    body += _b(436, 116, 190, 52, ["Fainting or arrest", "may be unrecognized;", "CPR hard to start"], _RED, 9)
    body += _line(436, 140, 330, 120)
    body += _b(14, 214, 210, 40, ["Also: foreign body, N2O pollution", "analgesia and intubation problems"], _SLT, 9)
    return _svg(640, 272, body)


_add("ga_ch10_definitions", _svg_components(), [
    ("Greek roots of anesthesiology", "an (not), aisthesis (perception), logia (study)"),
    ("Arousability under GA (ASA)", "Not arousable, even by painful stimulation"),
    ("Balanced anesthesia", "Multidrug approach in smaller quantities"),
], "Component Explorer", [
    ("Analgesia", "Pain", "Premedication and intraoperative drugs", "Part of the state of GA (p217)."),
    ("Amnesia and unconsciousness", "Brain", "IV and inhaled agents", "With loss of autonomic reflexes (p217)."),
    ("Muscle relaxation", "Skeletal muscle", "Neuromuscular blockers", "Used intraoperatively in balanced anesthesia (p217)."),
])
_add("ga_ch10_history_choice", _svg_depth(), [
    ("First dental GA", "Horace Wells"),
    ("Ether for extraction, 1846", "William Morton"),
    ("Repopularized nitrous oxide, 1860", "Colton"),
], "Depth Explorer", [
    ("Light sedation", "Conscious", "Mood change, anxiolysis, drowsiness", "Sometimes analgesia (p218)."),
    ("Deep sedation", "Arousable", "Sleep", "Greater CNS depression (p218)."),
    ("Light GA", "Not arousable", "Consciousness lost", "Deepened by more drug (p218)."),
])
_add("ga_ch10_dental_chair", _svg_chair(), [
    ("Why a throat pack?", "Airway contaminated with blood"),
    ("Sitting position risk", "Air embolism, severe vasovagal reaction"),
    ("Dysrhythmia trigger", "Fifth cranial nerve stimulation"),
], "Hazard Explorer", [
    ("Airway", "Shared", "Aspiration, laryngospasm", "Needles and dentures can obstruct it (p218)."),
    ("Circulation", "Sitting", "Vasovagal, air embolism", "Cardiac arrest may be missed (p218)."),
    ("Discharge", "Ambulatory", "Rapid recovery", "A responsible adult must accompany (p219)."),
])

GA_COMPARISONS.append({"id": "comp_ga_depth", "title": "Deep sedation versus light general anesthesia",
                       "table": [["Consciousness", "Asleep", "Lost"], ["Arousable", "Yes", "No"]]})
GA_CHEAT_KEY_POINTS.append("GA is for pain control, not anxiety control; use it only when LA with or without sedation is not an option (p218).")
GA_CHEAT_SECTIONS["ch10"] = {"title": "Ch 10: History of Dental Anesthesia", "content": """| Person or year | Event |
|---|---|
| Horace Wells | First GA for dental extraction |
| 1846 Morton | Ether, Massachusetts |
| 1860 Colton | Nitrous oxide repopularized |
| 1884 | Local anesthetics described |
| Rowbotham and Magill | Endotracheal anesthesia |"""}
