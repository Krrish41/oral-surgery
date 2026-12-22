# -*- coding: utf-8 -*-
"""Chapter 11 (Preanesthetic Evaluation): diagrams, flashcards, presets, cheat rows.
Loaded at the end of ga_extras.py. Original inline SVG only."""
from content.ga_extras import (
    _add, _svg, _t, _b, _line, _title, _GRN, _BLU, _AMB, _RED, _SLT,
    GA_COMPARISONS, GA_CHEAT_KEY_POINTS, GA_CHEAT_SECTIONS,
)


def _svg_mnemonic():
    body = _title("A to G preanesthetic assessment (OMS Reference p220, Table 11.1)")
    rows = [("A", "Affirmative history, airway (oral opening, pharynx)"), ("B", "Blood, blood loss, blood group, breathing"),
            ("C", "Clinical examination, comorbidity"), ("D", "Drugs, previous anesthesia and surgery"),
            ("E", "Evaluate investigations, end point for surgery"), ("F", "Fluid status, food intake time, fasting"),
            ("G", "Give physical status grade, get consent")]
    pals = [_RED, _AMB, _BLU, _GRN, _SLT, _AMB, _RED]
    for i, ((letter, text), pal) in enumerate(zip(rows, pals)):
        y = 32 + i * 32
        body += _b(20, y, 40, 26, [letter], pal, 12)
        body += _b(70, y, 550, 26, [text], _SLT, 10)
    return _svg(640, 264, body)


def _svg_airway():
    body = _title("Airway assessment points (OMS Reference p221-p222)")
    body += ('<path d="M250 60 Q330 30 390 70 Q420 100 405 130 L425 150 L402 158 L408 178 L386 182 '
             'L396 196 Q392 220 362 218 L322 212 L318 268 L252 268 L258 200 Q220 150 250 60 Z" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>')
    body += '<path d="M330 182 Q362 170 386 184" fill="none" stroke="#b91c1c" stroke-width="7"/>'
    body += _b(456, 120, 170, 40, ["Teeth and dentures", "loose, protruding"], _RED, 9) + _line(456, 140, 408, 166)
    body += _b(456, 180, 170, 40, ["Mouth opening", "trismus, TMJ"], _AMB, 9) + _line(456, 198, 398, 186)
    body += _b(456, 232, 170, 40, ["Chin to hyoid", "short = micrognathia"], _BLU, 9) + _line(456, 246, 362, 216)
    body += _b(14, 60, 170, 40, ["Atlanto-occipital", "extension"], _GRN, 9) + _line(184, 82, 256, 110)
    body += _b(14, 160, 170, 40, ["Cervical spine", "flexion; injury in trauma"], _GRN, 9) + _line(184, 182, 262, 210)
    body += _b(14, 232, 170, 40, ["Short thick neck", "and large tongue"], _SLT, 9) + _line(184, 250, 254, 248)
    return _svg(640, 284, body)


def _svg_mallampati():
    body = _title("Mallampati classes (OMS Reference p223)")
    for i, (cls, text) in enumerate((("I", "palate, fauces, uvula, pillars"), ("II", "palate, fauces, uvula"),
                                     ("III", "palate, base of uvula"), ("IV", "hard palate only"))):
        cx = 85 + i * 157
        body += f'<ellipse cx="{cx}" cy="105" rx="62" ry="66" fill="#7f1d1d" stroke="#b91c1c" stroke-width="4"/>'
        body += f'<path d="M{cx - 58} 82 Q{cx} 26 {cx + 58} 82 Z" fill="#fecaca" stroke="#b45309" stroke-width="1.5"/>'
        if i < 3:
            body += f'<path d="M{cx - 46} 76 Q{cx} {104 if i < 2 else 96} {cx + 46} 76 Z" fill="#fca5a5"/>'
        if i < 2:
            body += f'<path d="M{cx - 7} 88 Q{cx - 9} 118 {cx} 120 Q{cx + 9} 118 {cx + 7} 88 Z" fill="#f87171" stroke="#fff" stroke-width="1"/>'
        if i == 2:
            body += f'<path d="M{cx - 8} 86 Q{cx} 100 {cx + 8} 86 Z" fill="#f87171" stroke="#fff" stroke-width="1"/>'
        if i == 0:
            body += f'<path d="M{cx - 46} 80 Q{cx - 34} 118 {cx - 40} 136 M{cx + 46} 80 Q{cx + 34} 118 {cx + 40} 136" fill="none" stroke="#fde68a" stroke-width="4"/>'
        top = (150, 138, 118, 92)[i]
        body += f'<path d="M{cx - 52} 140 Q{cx} {top - 14} {cx + 52} 140 Q{cx} 182 {cx - 52} 140 Z" fill="#fda4af" stroke="#be123c" stroke-width="1.5"/>'
        body += _t(cx, 190, "Class " + cls, 11, "#0f172a", "middle", "bold")
        body += _t(cx, 204, text, 9, "#334155", "middle")
    body += _b(70, 218, 500, 34, ["Thyromental distance below 6.5 cm strengthens the prediction (p223)"], _AMB, 10)
    return _svg(640, 262, body)


def _svg_risk():
    body = _title("Factors placing the patient at greater risk (OMS Reference p224, Table 11.3)")
    body += _b(220, 30, 200, 60, ["Difficult airway", "sleep apnea, obesity, short neck,", "small opening, large tongue"], _RED, 9)
    body += _b(30, 170, 220, 60, ["Aspiration", "nasal or upper GI bleeding, outlet", "obstruction, slow emptying, achalasia"], _AMB, 9)
    body += _b(390, 170, 220, 60, ["Poor sedative tolerance", "tobacco, alcohol, drug abuse,", "psychiatric disease, allergy"], _BLU, 9)
    body += _line(320, 90, 160, 170, arrow=False) + _line(320, 90, 500, 170, arrow=False) + _line(250, 200, 390, 200, arrow=False)
    body += _t(320, 150, "Greater risk", 11, "#0f172a", "middle", "bold")
    return _svg(640, 244, body)


def _svg_asa():
    body = _title("ASA physical status (OMS Reference p224, Table 11.4)")
    for i, (cls, text, pal) in enumerate((("I", "healthy", _GRN), ("II", "mild to moderate disease", _GRN),
                                          ("III", "severe, limiting", _AMB), ("IV", "constant threat to life", _RED),
                                          ("V", "moribund, 24 h", _RED))):
        x = 14 + i * 124
        h = 40 + i * 30
        body += _b(x, 200 - h, 118, h, ["ASA " + cls, text], pal, 8.5)
    body += _b(14, 214, 300, 32, ["E suffix: emergency, for example III-E"], _BLU, 10)
    body += _b(326, 214, 300, 32, ["VI: brain dead organ donor"], _SLT, 10)
    return _svg(640, 256, body)


_add("ga_ch11_objectives_history", _svg_mnemonic(), [
    ("A in preanesthetic mnemonic", "Affirmative history, airway examination"),
    ("G in preanesthetic mnemonic", "Give physical status grade, get consent"),
    ("Inherited anesthetic disorder", "Malignant hyperthermia"),
], "Assessment Explorer", [
    ("History", "Interview and records", "Disease, drugs, allergy, habits", "Include herbal and over the counter drugs (p220-p221)."),
    ("Social history", "Habits", "Tobacco, alcohol, drug abuse", "Note frequency, quantity and duration (p221)."),
    ("Family history", "Inherited", "Malignant hyperthermia", "High mortality (p221)."),
])
_add("ga_ch11_examination_airway", _svg_airway(), [
    ("Micrognathia as printed", "Short distance between chin and hyoid bone"),
    ("Trismus not relieved by induction", "TMJ ankylosis"),
    ("Syndromes with airway anomalies", "Down, Pierre Robin, Treacher Collins, Marfan"),
], "Airway Explorer", [
    ("Congenital", "Syndromes", "Small mouth, large tongue", "Cleft palate may be present (p222)."),
    ("Infective trismus", "Spasm", "Masseter and medial pterygoid", "Usually relaxed by anesthetics (p222)."),
    ("Ankylosis", "Fixed", "Immobile mandible", "Not relieved by relaxants (p222)."),
])
_add("ga_ch11_airway_tests", _svg_mallampati(), [
    ("Mallampati class III", "Soft palate and base of uvula"),
    ("Mallampati class IV", "Only hard palate"),
    ("Critical thyromental distance", "6.5 cm"),
], "Mallampati Explorer", [
    ("Class I", "Full view", "Pillars, uvula, fauces, soft palate", "Easiest view (p223)."),
    ("Class II", "Partial", "Uvula, fauces, soft palate", "Pillars hidden (p223)."),
    ("Class III", "Limited", "Soft palate and base of uvula", "p223."),
    ("Class IV", "Hard palate only", "Soft palate not visible", "p223."),
])
_add("ga_ch11_systemic_risk", _svg_risk(), [
    ("Diastolic pressure with ischemia risk", "Above 110 mm Hg"),
    ("Disease behind many valve defects", "Rheumatic fever"),
    ("Petechiae suggest", "Blood dyscrasia, trauma, bacterial endocarditis"),
], "Risk Explorer", [
    ("Coronary disease", "Pain", "Angina, dyspnea", "Substernal or precordial pain (p223)."),
    ("Heart failure", "Congestion", "Neck veins, cough, ankle edema", "Dyspnea on mild exertion (p223)."),
    ("Hypertension", "Symptom", "Hypertrophy from strain", "Look for the underlying disease (p223)."),
])
_add("ga_ch11_labs_asa", _svg_asa(), [
    ("ASA III", "Severe systemic disease, not fully incapacitating"),
    ("ASA IV", "Severe disease, constant threat to life"),
    ("Extra tests above 40 years", "ECG, chest X-ray, sugar, electrolytes, creatinine, BUN"),
], "ASA Explorer", [
    ("ASA I", "Healthy", "No disease", "p224."),
    ("ASA II", "Mild to moderate", "Systemic disease", "p224."),
    ("ASA V", "Moribund", "Not expected to survive 24 hours", "p224."),
    ("ASA E", "Suffix", "Emergency", "Added to any class (p224)."),
])

GA_COMPARISONS.append({"id": "comp_ga_trismus", "title": "Trismus: infection or trauma versus TMJ ankylosis",
                       "table": [["Mechanism", "Muscle spasm", "Joint immobility"], ["Under anesthesia", "Usually relaxes", "Fixed"]]})
GA_CHEAT_KEY_POINTS.append("Preanesthetic evaluation: A to G, Mallampati I to IV, thyromental 6.5 cm, ASA I to VI with E (p220-p225).")
GA_CHEAT_SECTIONS["ch11"] = {"title": "Ch 11: ASA and Mallampati", "content": """| Class | ASA | Mallampati view |
|---|---|---|
| I | Healthy | Palate, fauces, uvula, pillars |
| II | Mild to moderate disease | Palate, fauces, uvula |
| III | Severe disease | Palate, uvula base |
| IV | Constant threat to life | Hard palate only |"""}
