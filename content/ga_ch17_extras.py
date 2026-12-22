# -*- coding: utf-8 -*-
"""Chapter 17 (Tracheal Intubation): diagrams, flashcards, presets, cheat rows.
Loaded at the end of ga_extras.py. Original inline SVG only."""
from content.ga_extras import (
    _add, _flow, _svg, _t, _b, _line, _title, _GRN, _BLU, _AMB, _RED, _SLT,
    GA_COMPARISONS, GA_CHEAT_KEY_POINTS, GA_CHEAT_SECTIONS,
)


def _svg_tube():
    body = _title("Tube depth and cuff (OMS Reference p275)")
    body += '<path d="M60 70 C220 60 300 90 330 150 L360 232" fill="none" stroke="#64748b" stroke-width="30" stroke-linecap="round" opacity="0.3"/>'
    body += '<path d="M60 70 C220 60 300 90 330 150 L352 210" fill="none" stroke="#1d4ed8" stroke-width="9" stroke-linecap="round"/>'
    body += '<ellipse cx="343" cy="185" rx="18" ry="24" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2.5" transform="rotate(-20 343 185)"/>'
    body += '<line x1="90" y1="50" x2="90" y2="96" stroke="#b45309" stroke-width="5"/>'
    body += _t(92, 112, "incisors", 10, "#0f172a")
    body += _b(400, 44, 224, 44, ["At incisors: male about 23 cm", "female about 21 cm"], _GRN, 10)
    body += _b(400, 102, 224, 44, ["Proximal cuff just below", "the vocal cords"], _BLU, 10)
    body += _b(400, 160, 224, 44, ["Tip about 4 cm", "above the carina"], _AMB, 10)
    body += _b(70, 240, 500, 34, ["Too far: endobronchial. Too shallow: accidental extubation"], _RED, 10)
    return _svg(640, 286, body)


def _svg_submental():
    body = _title("Submental tunnel (OMS Reference p275-p276)")
    for i, (head, sub, pal) in enumerate((("Skin incision", "1.5 to 2 cm", _AMB), ("Subcutaneous", "blunt dissection", _SLT),
                                          ("Mylohyoid", "artery forceps", _BLU), ("Submucosa, mucosa", "lateral to ducts", _GRN))):
        y = 34 + i * 50
        body += _b(30, y, 260, 36, [head, sub], pal, 9.5)
        if i:
            body += _line(160, y - 14, 160, y)
    body += _b(340, 46, 280, 40, ["Pull pilot balloon first, then tube"], _RED, 10)
    body += _b(340, 100, 280, 40, ["Reattach connector; bilateral air entry"], _GRN, 10)
    body += _b(340, 154, 280, 40, ["Note mark at skin exit; suture"], _BLU, 10)
    body += _b(340, 208, 280, 34, ["Tube in sublingual sulcus"], _AMB, 10)
    return _svg(640, 256, body)


def _svg_retromolar():
    body = _title("Retromolar intubation (OMS Reference p277)")
    body += '<path d="M150 236 C150 40 390 40 390 236" fill="none" stroke="#cbd5e1" stroke-width="34" stroke-linecap="round"/>'
    for x, y in ((150, 214), (153, 180), (162, 146), (270, 67), (378, 146), (387, 180), (390, 214)):
        body += '<circle cx="%d" cy="%d" r="13" fill="#ffffff" stroke="#475569" stroke-width="2.5"/>' % (x, y)
    body += '<path d="M270 40 C330 120 420 170 420 214 C420 262 360 262 330 232" fill="none" stroke="#1d4ed8" stroke-width="9" stroke-linecap="round"/>'
    body += '<ellipse cx="383" cy="214" rx="24" ry="14" fill="none" stroke="#b91c1c" stroke-width="2.5"/>'
    body += _b(440, 72, 190, 44, ["Flexometallic tube", "behind last erupted molar"], _BLU, 9.5)
    body += _b(440, 130, 190, 44, ["Figure of eight tie to", "first or second molar"], _RED, 9.5)
    body += _b(440, 188, 190, 44, ["Teeth can be occluded", "for temporary fixation"], _GRN, 9.5)
    return _svg(640, 270, body)


def _svg_timeline():
    body = _title("Complications by time (OMS Reference p279-p280)")
    for i, (head, sub, pal) in enumerate((("Extubation", "difficulty, collapse", _AMB), ("0 to 24 h", "spasm, edema, sore throat", _RED),
                                          ("24 to 72 h", "infection", _BLU), ("Beyond 72 h", "granuloma, webs, stenosis", _SLT))):
        x = 10 + i * 158
        body += _b(x, 60, 146, 66, [head, sub], pal, 8.6)
        if i:
            body += _line(x - 12, 93, x, 93)
    body += _b(70, 156, 500, 34, ["Glottic edema is commoner in children"], _GRN, 10)
    return _svg(640, 204, body)


_add("ga_ch17_overview", _flow("Why intubate (OMS Reference p273)", [
    ("Shared airway", "anesthetist and surgeon"), ("Debris", "blood, broken teeth, fillings"), ("Stomach", "regurgitation and aspiration"),
    ("Duration", "long surgery"), ("Who", "children, uncooperative, extensive surgery"), ("Cuff", "secures, seals, protects"),
]), [
    ("Definition of intubation", "Placement of a specially fabricated tube into the trachea"),
    ("Definition of extubation", "Removal of the tube once ventilator help is not needed"),
    ("Jobs of the cuff", "Secure, seal and prevent aspiration"),
], "Intubation Indication Explorer", [
    ("Multiple extractions", "One sitting", "Shared airway", "p273."),
    ("Child", "Pediatric", "Airway protection", "p273."),
    ("Major surgery", "Long", "All extensive cases", "p273."),
])
_add("ga_ch17_armamentarium", _flow("Ready before laryngoscopy (OMS Reference p273-p274)", [
    ("History", "past difficult intubation"), ("Laryngoscope", "straight or curved, four sizes"), ("Tubes", "no. 0 to 11"),
    ("Suction", "functioning, many catheters"), ("Machine", "circuits checked for leaks"), ("Oxygen", "100% by tight mask"),
]), [
    ("Laryngoscope blade sizes", "Four"),
    ("Tube size range", "No. 0 to 11"),
    ("Oxygen before laryngoscopy", "100% by mask and reservoir bag"),
], "Armamentarium Explorer", [
    ("Armored tube", "Flexo-metallic", "Fig. 17.1A", "p274."),
    ("North pole", "Nasal cuffed", "Fig. 17.1B", "p274."),
    ("South pole", "Oral plain", "Fig. 17.1C", "p274."),
])
_add("ga_ch17_procedure", _svg_tube(), [
    ("Atlanto-occipital extension", "15 degrees"),
    ("Tube ID for most women and men", "7.0 mm and 8.0 mm"),
    ("Longest attempt", "30 seconds"),
], "Intubation Step Explorer", [
    ("Preoxygenate", "3 minutes", "Apnea reserve", "p274."),
    ("Position", "35 and 15 degrees", "Axis of vision", "p274."),
    ("Confirm", "Auscultation", "Equal air entry", "p275."),
])
_add("ga_ch17_submental", _svg_submental(), [
    ("Submental incision length", "1.5 to 2 cm"),
    ("Preferred side", "Right"),
    ("Time needed", "5 to 10 minutes"),
], "Submental Explorer", [
    ("Indication", "Trauma", "Occlusion and nose free", "p275."),
    ("Tube", "Flexometallic", "Resists kinking", "p276."),
    ("Closure", "Vicryl 3-0 or 4-0", "Intraoral", "p277."),
])
_add("ga_ch17_retromolar", _svg_retromolar(), [
    ("Retromolar space", "Behind the last erupted molars"),
    ("Tube fixation", "Figure of eight to first or second molar"),
    ("May replace", "Tracheostomy and submental intubation"),
], "Retromolar Explorer", [
    ("Children", "Space present", "Suitable", "p277."),
    ("Adults", "Selected", "Third molar removal", "p277."),
    ("Fixation", "Wires", "Occlusion possible", "p277."),
])
_add("ga_ch17_awake", _flow("Preparing for awake intubation (OMS Reference p277)", [
    ("Explain", "gain cooperation"), ("Dry", "atropine or glycopyrrolate"), ("Nose", "gauze or lignocaine jelly"),
    ("Pharynx, larynx", "gargle, spray, nebulizer"), ("Trachea", "cricothyroid puncture"), ("Sedate lightly", "keep breathing"),
]), [
    ("Topical lignocaine strength", "4 to 10%"),
    ("Antisialagogues", "Atropine or glycopyrrolate"),
    ("Nerve blocks", "Maxillary, glossopharyngeal, superior laryngeal"),
], "Awake Intubation Explorer", [
    ("TMJ ankylosis", "No mouth opening", "Awake route", "p277."),
    ("Large tumor", "Larynx hidden", "Awake route", "p277."),
    ("Small mandible", "Hypoplasia", "Awake route", "p277."),
])
_add("ga_ch17_blind_fiberoptic", _flow("Fiberoptic steps (OMS Reference p278)", [
    ("Cord", "straight and taut"), ("Oxygen", "any route"), ("Landmark 1", "epiglottis"),
    ("Landmark 2", "tracheal rings"), ("Landmark 3", "carina"), ("Rail-road", "tube with rotation"),
]), [
    ("Gold standard of awake intubation", "Fiberoptic"),
    ("Key guide in blind nasal", "Breath sounds"),
    ("Access needed for retrograde", "Cricothyroid membrane"),
], "Awake Technique Explorer", [
    ("Blind nasal", "Breath sounds", "Bleeding risk", "p278."),
    ("Retrograde", "Cricothyroid", "Catheter or wire", "p278."),
    ("Fiberoptic", "Under vision", "Gold standard", "p278."),
])
_add("ga_ch17_injuries", _flow("Severity ladder, Table 17.1 (OMS Reference p281)", [
    ("Minor", "sore throat, lips, teeth"), ("Potentially serious", "rhythm, BP, hypoxia"), ("More serious", "laryngospasm, perforation"),
    ("Also serious", "aspiration, emphysema"), ("Life threatening", "unseen esophageal tube"), ("Permanent", "cords, nerve, abscess"),
]), [
    ("Dental complication incidence", "1 in 1000"),
    ("Unrecognised esophageal intubation", "Death from cerebral and cardiac anoxia"),
    ("Pyriform fossa tear", "Surgical emphysema"),
], "Injury Explorer", [
    ("Teeth", "Chip or luxation", "1 in 1000", "p281."),
    ("Nose", "Epistaxis", "Suction, pack", "p280."),
    ("Eye", "Corneal rub", "Ointment, tape", "p281."),
])
_add("ga_ch17_timing", _svg_timeline(), [
    ("Early recovery window", "0 to 24 hours"),
    ("Intermediate phase problem", "Infection"),
    ("Commonest benign sequel", "Sore throat"),
], "Phase Explorer", [
    ("Early", "0 to 24 h", "Laryngospasm", "p279."),
    ("Intermediate", "24 to 72 h", "Infection", "p279."),
    ("Late", "Beyond 72 h", "Stenosis", "p280."),
])

GA_COMPARISONS.append({"id": "comp_ga_intubation_routes", "title": "Submental, retromolar and nasotracheal routes", "table": [
    ["Feature", "Nasotracheal", "Submental", "Retromolar"],
    ["Invasive", "No incision", "Incision and tunnel", "No incision"],
    ["Occlusion free", "Yes", "Yes", "Yes"],
    ["Nose free", "No", "Yes", "Yes"],
    ["Typical use", "Most oral surgery", "Craniomaxillofacial trauma", "Nasal route contraindicated"],
]})
GA_CHEAT_KEY_POINTS.append("Intubation: tube ID 7.0 (women) and 8.0 (men) mm; depth 21 and 23 cm at incisors; attempt within 30 seconds; confirm by auscultating both lungs.")
GA_CHEAT_SECTIONS["ch17"] = {"title": "Ch 17: Tracheal Intubation", "content": """| Item | Value |
|---|---|
| Position | Neck flexion 35 degrees, atlanto-occipital extension 15 degrees |
| Preoxygenation | About 3 minutes |
| Tube numbers | 0 to 11 |
| Tip | 4 cm above carina |
| Submental incision | 1.5 to 2 cm, right side preferred |
| Retromolar tie | Figure of eight to first or second molar |
| Topical lignocaine | 4 to 10% |
| Fiberoptic landmarks | Epiglottis, tracheal rings, carina |
| Recovery phases | 0-24 h, 24-72 h, after 72 h |
| Dental injury | 1 in 1000 |"""}
