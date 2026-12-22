# -*- coding: utf-8 -*-
"""Chapter 16 (Short Anesthesia in a Dental Chair): diagrams, flashcards, presets,
cheat rows. Loaded at the end of ga_extras.py. Original inline SVG only."""
from content.ga_extras import (
    _add, _flow, _svg, _t, _b, _line, _title, _GRN, _BLU, _AMB, _RED, _SLT,
    GA_COMPARISONS, GA_CHEAT_KEY_POINTS, GA_CHEAT_SECTIONS,
)


def _svg_position():
    body = _title("Semisupine position and mouth pack (OMS Reference p269)")
    body += '<path d="M60 130 L250 190 L470 200" fill="none" stroke="#64748b" stroke-width="10" stroke-linecap="round"/>'
    body += '<path d="M112 120 L250 168 L440 180" fill="none" stroke="#1e3a8a" stroke-width="22" stroke-linecap="round"/>'
    body += '<circle cx="86" cy="100" r="28" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>'
    body += '<path d="M72 96 Q86 84 100 96" fill="none" stroke="#b91c1c" stroke-width="4"/>'
    body += '<path d="M98 94 Q130 74 140 90" fill="none" stroke="#475569" stroke-width="3"/>'
    body += _t(146, 86, "pack tail stays outside", 10, "#0f172a")
    body += _b(270, 40, 350, 36, ["Head slightly extended; mandible horizontal"], _GRN, 10)
    body += _b(270, 84, 350, 36, ["Pack: partition from lower airway; tongue not pushed back"], _AMB, 9.5)
    body += _b(60, 224, 520, 34, ["Chair must go flat or head low at once (manual release)"], _RED, 10)
    return _svg(640, 270, body)


def _svg_laryngospasm():
    body = _title("Management of laryngospasm (OMS Reference p271)")
    for i, (head, pal) in enumerate((("Stop surgery, suction the pharynx", _AMB), ("Give 100% oxygen", _GRN),
                                     ("Deepen (IV propofol), positive pressure ventilation", _BLU),
                                     ("Unresolved: suxamethonium 0.5 mg/kg, ventilate", _RED), ("Still unresolved: intubate", _RED))):
        y = 32 + i * 46
        body += _b(110, y, 420, 32, [head], pal, 10)
        if i:
            body += _line(320, y - 14, 320, y)
    return _svg(640, 262, body)


def _svg_faint():
    body = _title("Fainting in the dental chair (OMS Reference p272)")
    for i, (head, sub, pal) in enumerate((("Fear, pain", "limbic cortex", _SLT), ("Vagal surge", "bradycardia, sweating", _AMB),
                                          ("Vasodilatation", "venous return falls", _BLU), ("Low output", "hypotension, unconscious", _RED))):
        x = 14 + i * 156
        body += _b(x, 50, 140, 56, [head, sub], pal, 9)
        if i:
            body += _line(x - 16, 78, x, 78)
    body += _b(70, 140, 500, 34, ["Treat: head low or legs up to restore venous return"], _GRN, 10)
    body += _b(70, 188, 500, 34, ["Danger: held upright and unrecognized, brain damage or death"], _RED, 10)
    return _svg(640, 236, body)


_add("ga_ch16_indications", _flow("Reaching general anesthesia (OMS Reference p267-p268)", [
    ("First", "local anesthesia"), ("Then", "behaviour management, hypnosis, sedation"), ("Child", "multiple quadrants"),
    ("Cannot cooperate", "disability or extreme fear"), ("Infection", "acute; not Ludwig's angina"), ("Failures", "LA allergy, failed LA or sedation"),
]), [
    ("Mortality of dental anesthesia", "1 in 260,000"),
    ("Exception among infections", "Ludwig's angina"),
    ("Preservative causing allergy", "Methylparaben"),
], "Indication Explorer", [
    ("Child", "Age", "Multiple extractions", "p267."),
    ("Infection", "Low pH", "LA fails", "p267."),
    ("Failure", "LA or sedation", "GA indicated", "p268."),
])
_add("ga_ch16_daystay", _flow("Day stay checklist (OMS Reference p268-p269)", [
    ("Fitness", "ASA I or II"), ("Duration", "under 1 hour"), ("Risk", "no expected bleeding or vomiting"),
    ("Recovery", "rapid, with facilities"), ("Escort", "responsible adult and home care"), ("Fasting", "6 hours; clear sips to 2 hours"),
]), [
    ("ASA grades for day stay", "I and II"),
    ("Surgical duration limit", "1 hour"),
    ("Chloral hydrate dose", "50 to 100 mg/kg"),
], "Day Stay Explorer", [
    ("Monitoring", "Minimum", "SpO2, ECG, NIBP, capnography", "p268."),
    ("Equipment", "Ready", "Two laryngoscopes", "p268."),
    ("Premedication", "Selective", "Children", "p269."),
])
_add("ga_ch16_position_pack", _svg_position(), [
    ("Position commonly adopted", "Semisupine"),
    ("Who warned about fainting", "Bourne, 1957"),
    ("Ribbon gauze size", "8 cm by 120 cm"),
], "Position Explorer", [
    ("Upright", "Traditional", "Unnoticed faint", "p269."),
    ("Supine", "Bourne", "Obstruction and soiling", "p269."),
    ("Semisupine", "Usual", "Best balance", "p269."),
])
_add("ga_ch16_induction_maintenance", _flow("Sevoflurane induction in a child (OMS Reference p270)", [
    ("Monitor", "pulse oximeter and ECG before sleep"), ("Induce", "2% steps to 8% with O2 and N2O"), ("Cannulate", "once asleep"),
    ("Protect", "mouth prop and pack"), ("Maintain", "O2 at least 30%, about 2%"), ("Airway", "hold mandible forward and up"),
]), [
    ("Maximum sevoflurane at induction", "8%"),
    ("Propofol induction dose", "2 to 3 mg/kg"),
    ("Minimum oxygen", "30%"),
], "Induction Explorer", [
    ("Sevoflurane", "Young child", "Quick and smooth", "p270."),
    ("Propofol", "Intravenous", "Clear recovery", "p270."),
    ("LMA", "Airway", "Fewer hypoxic episodes", "p270."),
])
_add("ga_ch16_endotracheal_recovery", _flow("From intubation to home (OMS Reference p270-p271)", [
    ("Intubate", "nasal preferred; avoid adenoids"), ("Reverse", "neostigmine with atropine"), ("Clear", "suction, remove pack"),
    ("Recover", "lateral, oxygen"), ("Stay", "at least 2 hours"), ("Home", "escort, written advice"),
]), [
    ("Recovery position", "Lateral"),
    ("Minimum recovery stay", "2 hours"),
    ("Rectal paracetamol", "10 to 15 mg/kg"),
], "Recovery Explorer", [
    ("Tube", "Nasal", "Access to both sides", "p270."),
    ("Relaxant", "Atracurium", "Avoid suxamethonium", "p270."),
    ("Analgesia", "Paracetamol", "Avoid opiates", "p271."),
])
_add("ga_ch16_airway_complications", _svg_laryngospasm(), [
    ("Suxamethonium for laryngospasm", "0.5 mg/kg"),
    ("Cause of laryngospasm", "Stimulus in light anesthesia, blood or saliva on cords"),
    ("CPAP level intended", "5 cm H2O"),
], "Complication Explorer", [
    ("Hypoxia", "Airway", "Jaw pressure, pack, tongue", "p271."),
    ("Laryngospasm", "Cords", "Deepen and ventilate", "p271."),
    ("Apnea", "Breathing", "Five causes", "p272."),
])
_add("ga_ch16_circulation_complications", _svg_faint(), [
    ("Dysrhythmia rate with halothane", "30%"),
    ("Fainting treatment", "Head low or legs raised"),
    ("Air changes per hour", "12 to 15"),
], "Circulation Explorer", [
    ("Faint", "Vagal", "Bradycardia", "p272."),
    ("Hypotension", "Several", "Carotid sinus pressure", "p272."),
    ("Dysrhythmia", "Catecholamines", "LA without adrenaline", "p272."),
])

GA_COMPARISONS.append({"id": "comp_ga_positions", "title": "Upright versus Supine Position in Dental Anesthesia",
                       "table": [["Unrecognized faint", "Risk", "Less risk"], ["Airway obstruction", "Less", "More"]]})
GA_CHEAT_KEY_POINTS.append("Dental chair GA: semisupine, mouth pack with tail; laryngospasm: 100% O2, propofol, suxamethonium 0.5 mg/kg (p269-p271).")
GA_CHEAT_SECTIONS["ch16"] = {"title": "Ch 16: Dental Chair Anesthesia", "content": """| Item | Value |
|---|---|
| Sevoflurane induction / maintenance | up to 8% / about 2% |
| Propofol | 2-3 mg/kg |
| Midazolam oral premedication | 0.5-0.75 mg/kg |
| Recovery stay | at least 2 hours |
| Dysrhythmia: halothane | 30% |"""}
