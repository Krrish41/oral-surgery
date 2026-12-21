# -*- coding: utf-8 -*-
"""
Support data for Section 4 (Exodontia and Minor Oral Surgical Procedures): original inline SVG schematics,
flashcards, classification presets, comparison pairs and cheat-sheet rows.
Imported by diagrams_data.py, interactive_data.py and cheat_sheet.py.
No textbook images, no Unicode emojis.
"""

# ---------------------------------------------------------------- SVG helpers
_FONT = "font-family:Segoe UI,Arial,sans-serif;"


def _svg(w, h, body, max_w=None):
    mw = max_w or w
    return (
        f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" '
        f'style="width:100%;max-width:{mw}px;display:block;margin:8px auto;{_FONT}">'
        f'<defs><marker id="exoArr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="#475569"/></marker></defs>'
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#f8fafc" stroke="#cbd5e1" rx="6"/>{body}</svg>'
    )


def _t(x, y, s, size=10, fill="#334155", anchor="start", weight="normal"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'


def _box(x, y, w, h, lines, fill="#fef3c7", stroke="#b45309", size=10, tcolor="#1e293b", bold_first=True):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>']
    n = len(lines)
    lh = size + 3
    y0 = y + h / 2 - (n - 1) * lh / 2 + size / 3
    for i, ln in enumerate(lines):
        wt = "bold" if (i == 0 and bold_first) else "normal"
        out.append(_t(x + w / 2, round(y0 + i * lh, 1), ln, size, tcolor, "middle", wt))
    return "".join(out)


def _line(x1, y1, x2, y2, arrow=True, color="#475569", dash=False):
    d = ' stroke-dasharray="5,4"' if dash else ""
    m = ' marker-end="url(#exoArr)"' if arrow else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.5"{d}{m}/>'


_AMB = ("#fef3c7", "#b45309")
_RED = ("#fee2e2", "#b91c1c")
_BLU = ("#e0f2fe", "#0369a1")
_GRN = ("#dcfce7", "#15803d")
_SLT = ("#e2e8f0", "#475569")


def _b(x, y, w, h, lines, pal=_AMB, size=10):
    return _box(x, y, w, h, lines, pal[0], pal[1], size)


# ---------------------------------------------------------------- Chapter 18 schematics
def _svg_contra():
    body = _b(260, 10, 140, 34, ["Contraindications", "to extraction"], _SLT)
    body += _line(300, 44, 150, 70) + _line(360, 44, 510, 70)
    body += _b(70, 70, 160, 30, ["Systemic"], _BLU) + _b(430, 70, 160, 30, ["Local"], _BLU)
    body += _line(150, 100, 90, 128) + _line(150, 100, 215, 128)
    body += _line(510, 100, 470, 128) + _line(510, 100, 560, 128)
    body += _b(10, 128, 150, 28, ["Relative"], _AMB) + _b(165, 128, 150, 28, ["Absolute"], _RED)
    body += _b(400, 128, 130, 28, ["Relative"], _AMB) + _b(535, 128, 115, 28, ["Absolute"], _RED)
    body += _t(10, 172, "Cardiac, blood dyscrasias, uncontrolled DM / HTN,", 8.5)
    body += _t(10, 183, "renal, hepatic, bleeding disorders, epilepsy,", 8.5)
    body += _t(10, 194, "asthma / TB / COPD, steroids, chemotherapy", 8.5)
    body += _t(10, 208, "Physiologic: pregnancy, menstruation, old age", 8.5, "#92400e", weight="bold")
    body += _t(165, 172, "Irradiated area 6 mo to 1 yr; MI under 6 mo;", 8.5, "#991b1b")
    body += _t(165, 183, "hemangioma / AV malformation / aneurysm;", 8.5, "#991b1b")
    body += _t(165, 194, "pregnancy 1st and last trimester;", 8.5, "#991b1b")
    body += _t(165, 205, "site of malignant tumor", 8.5, "#991b1b")
    body += _t(400, 172, "Acute generalized periodontitis / ANUG,", 8.5)
    body += _t(400, 183, "acute dentoalveolar abscess / cellulitis,", 8.5)
    body += _t(400, 194, "acute pericoronitis", 8.5)
    body += _t(10, 224, "Source: OMS Reference p288-p289", 8, "#64748b")
    return _svg(660, 232, body, 660)


def _svg_forceps():
    body = _t(14, 18, "Extraction forceps anatomy", 11, "#0f172a", weight="bold")
    # maxillary: straight line
    body += _t(14, 40, "Maxillary: handles and beaks at 180 degrees", 9.5, "#0369a1", weight="bold")
    body += '<line x1="30" y1="62" x2="300" y2="62" stroke="#334155" stroke-width="7" stroke-linecap="round"/>'
    body += '<circle cx="170" cy="62" r="7" fill="#fbbf24" stroke="#92400e" stroke-width="1.5"/>'
    body += '<line x1="258" y1="62" x2="316" y2="62" stroke="#b45309" stroke-width="7" stroke-linecap="round"/>'
    body += _t(60, 86, "Handles (crosshatched)", 9) + _t(150, 50, "Hinge joint", 9) + _t(262, 86, "Beaks", 9)
    # mandibular: right angle
    body += _t(14, 120, "Mandibular: handles and beaks at a right angle", 9.5, "#0369a1", weight="bold")
    body += '<line x1="30" y1="150" x2="170" y2="150" stroke="#334155" stroke-width="7" stroke-linecap="round"/>'
    body += '<line x1="170" y1="150" x2="170" y2="205" stroke="#b45309" stroke-width="7" stroke-linecap="round"/>'
    body += '<circle cx="170" cy="150" r="7" fill="#fbbf24" stroke="#92400e" stroke-width="1.5"/>'
    body += _t(50, 140, "Handles", 9) + _t(184, 150, "Hinge", 9) + _t(184, 190, "Beaks (point down)", 9)
    # patterns
    body += _t(350, 40, "Design patterns", 10, "#0f172a", weight="bold")
    body += _b(350, 50, 150, 36, ["American pattern", "hinge horizontal"], _AMB, 9.5)
    body += _b(350, 94, 150, 36, ["English pattern", "hinge vertical"], _BLU, 9.5)
    body += _t(350, 154, "Beaks: below CEJ (mandibular),", 9) + _t(350, 166, "above CEJ (maxillary);", 9)
    body += _t(350, 178, "concave, serrated, sharp, wedge-shaped", 9)
    body += _t(14, 226, "Source: OMS Reference p289-p291", 8, "#64748b")
    return _svg(560, 236, body, 560)


def _svg_principles():
    body = _t(14, 18, "Mechanical principles of elevators and forceps", 11, "#0f172a", weight="bold")
    # lever
    body += _t(14, 40, "1. Lever (first order)", 10, "#0369a1", weight="bold")
    body += '<line x1="20" y1="100" x2="190" y2="100" stroke="#334155" stroke-width="6"/>'
    body += '<polygon points="120,104 108,126 132,126" fill="#fbbf24" stroke="#92400e"/>'
    body += _line(40, 70, 40, 94) + _t(26, 62, "Effort", 9) + _line(180, 94, 180, 70, True) + _t(160, 62, "Load", 9)
    body += _t(100, 140, "Fulcrum between", 9) + _t(100, 151, "effort and load", 9)
    body += _t(20, 172, "Effort arm longer than load arm", 8.5)
    # wedge
    body += _t(230, 40, "2. Wedge", 10, "#0369a1", weight="bold")
    body += '<polygon points="250,125 330,125 330,70" fill="#fde68a" stroke="#b45309" stroke-width="1.5"/>'
    body += _line(290, 52, 290, 82) + _t(296, 60, "Effort at base", 9)
    body += _t(232, 142, "Mechanical advantage 2.5", 9, "#92400e", weight="bold")
    body += _t(232, 154, "(slope length / width)", 8.5)
    body += _t(232, 172, "Sharper angle, less effort", 8.5)
    # wheel and axle
    body += _t(430, 40, "3. Wheel and axle", 10, "#0369a1", weight="bold")
    body += '<circle cx="490" cy="95" r="38" fill="none" stroke="#334155" stroke-width="3"/>'
    body += '<circle cx="490" cy="95" r="9" fill="#fbbf24" stroke="#92400e" stroke-width="1.5"/>'
    body += _line(528, 95, 528, 125, True) + _t(536, 112, "Effort at rim", 9)
    body += _t(446, 152, "Axle = fulcrum", 9) + _t(430, 172, "Mechanical advantage 4.6", 9, "#92400e", weight="bold")
    body += _t(430, 184, "(crossbar, Cryer's elevators)", 8.5)
    body += _t(14, 204, "Source: OMS Reference p293-p295", 8, "#64748b")
    return _svg(640, 214, body, 640)


def _svg_steps():
    body = _t(14, 18, "Six steps of simple (intra-alveolar) extraction", 11, "#0f172a", weight="bold")
    items = [
        (["1. Sever attachment", "Moon's probe,", "desmotome"], _AMB),
        (["2. Luxate (optional)", "straight elevator,", "mesial side"], _BLU),
        (["3. Adapt forceps", "lingual beak first,", "parallel to root"], _AMB),
        (["4. Major movements", "apical, buccal,", "lingual, figure of 8"], _BLU),
        (["5. Traction", "gentle delivery of", "the tooth"], _AMB),
        (["6. Compress socket", "check, curette,", "pack"], _GRN),
    ]
    x = 12
    for i, (ln, pal) in enumerate(items):
        row = i // 3
        col = i % 3
        bx = 12 + col * 200
        by = 34 + row * 80
        body += _b(bx, by, 170, 58, ln, pal, 9.5)
        if col < 2:
            body += _line(bx + 170, by + 29, bx + 198, by + 29)
    body += _t(14, 205, "Force from shoulder and upper arm, wrist locked. Major force toward thinnest bone.", 9)
    body += _t(14, 220, "Source: OMS Reference p299-p300", 8, "#64748b")
    return _svg(610, 232, body, 610)


def _svg_compl():
    body = _b(240, 8, 160, 30, ["Complications of extraction"], _SLT)
    xs = [10, 170, 330, 490]
    heads = [("Intraoperative", _RED), ("Postoperative", _AMB), ("Late", _BLU), ("Systemic", _GRN)]
    for x, (h, pal) in zip(xs, heads):
        body += _line(320, 38, x + 70, 58)
        body += _b(x, 58, 140, 26, [h], pal)
    lists = [
        ["Failure to luxate", "Fractures: tooth, alveolus,", "mandible, tuberosity", "Soft-tissue tears, punctures", "Adjacent tooth injury", "Root into sinus / pouch", "Aspiration", "Nerve injury", "Primary hemorrhage", "TMJ dislocation"],
        ["Reactionary and secondary", "hemorrhage", "Pain", "Dry socket", "Edema, swelling", "Hematoma, ecchymosis", "Infection", "Trismus"],
        ["Chronic osteomyelitis /", "osteoradionecrosis", "Nerve damage:", "anesthesia, paresthesia", "Chronic pain"],
        ["Syncope", "Fits", "Respiratory obstruction", "Hyperventilation", "Myocardial infarction"],
    ]
    for x, items in zip(xs, lists):
        for j, s in enumerate(items):
            body += _t(x + 4, 102 + j * 12, s, 8.5)
    body += _b(330, 150, 300, 56, ["Hemorrhage types", "Primary: at surgery. Reactionary: within hours.", "Secondary: up to 14 days (infection)"], _AMB, 8.5)
    body += _t(10, 236, "Source: OMS Reference p300-p301, p1120", 8, "#64748b")
    return _svg(640, 244, body, 640)


EXO_SCHEMATICS = {
    "exo_ch18_techniques_indications_contraindications": _svg_contra(),
    "exo_ch18_forceps_elevators_mechanical_principles": _svg_forceps() + _svg_principles(),
    "exo_ch18_simple_extraction_procedure": _svg_steps(),
    "exo_ch18_complications_post_extraction_care": _svg_compl(),
}


# ---------------------------------------------------------------- Flashcards
def _fc(pairs):
    return [{"q": q, "a": a} for q, a in pairs]


EXO_FLASHCARDS = {
    "exo_ch18_techniques_indications_contraindications": _fc([
        ("Howe's ideal extraction?", "The painless removal of the whole tooth/root with minimum trauma to the investing tissues (hard and soft), so that the wound heals uneventfully (OMS Reference [p287])."),
        ("Three techniques of extraction?", "Intra-alveolar (closed/simple), transalveolar (open/complex) and Stobie technique (OMS Reference [p287])."),
        ("Two commonest indications and their percentages?", "Severe caries 49% and severe periodontal disease 41% (OMS Reference [p287])."),
        ("Absolute contraindications?", "Recent irradiated area (6 months to 1 year), within 6 months of MI, central hemangioma/AV malformation/aneurysm, pregnancy first and last trimester, site of malignant tumor (OMS Reference [p289])."),
        ("Relative local contraindications?", "Acute generalized periodontitis/ANUG, acute dentoalveolar abscess/cellulitis, acute pericoronitis (OMS Reference [p289])."),
        ("Why left lateral position in the third trimester?", "To prevent supine hypotension syndrome and allow venous return (OMS Reference [p288])."),
        ("Which teeth are extracted for LeFort I, sagittal split and anterior subapical osteotomy?", "Upper third molars, lower third molars and premolars (OMS Reference [p288])."),
        ("When is a tooth in the fracture line extracted?", "Only if it is a source of infection or root fracture, or interferes with reduction or healing (OMS Reference [p287])."),
    ]),
    "exo_ch18_forceps_elevators_mechanical_principles": _fc([
        ("American versus English pattern?", "American: hinge horizontal with the handles; English: hinge vertical to the handles (OMS Reference [p289])."),
        ("Handle-beak angle in maxillary and mandibular forceps?", "Maxillary 180 degrees; mandibular a right angle (OMS Reference [p290-p291])."),
        ("Beak position relative to the CEJ?", "Below the CEJ in mandibular teeth, above the CEJ in maxillary teeth (OMS Reference [p289])."),
        ("Right-sided maxillary molar forceps?", "Pointed beak to the left of the operator (OMS Reference [p290-p291])."),
        ("Parts of an elevator?", "Handle, shank, blade (OMS Reference [p292])."),
        ("Mechanical advantage of wedge and wheel and axle?", "2.5 and 4.6 (OMS Reference [p294-p295])."),
        ("Cryer's, Winter's, Winter Cryer's principles?", "Lever and wedge; wheel and axle; wheel and axle and wedge (OMS Reference [p293])."),
        ("Never use as a fulcrum?", "The adjacent tooth (unless it is also to be extracted) or the buccal/lingual plate (OMS Reference [p296])."),
        ("Dangers of elevators?", "Adjacent tooth loosened, fracture of alveolar process/mandible, root into the sinus, soft-tissue injury, root into the lingual pouch (OMS Reference [p296])."),
    ]),
    "exo_ch18_simple_extraction_procedure": _fc([
        ("Chair angle for maxillary and mandibular extraction?", "Maxillary occlusal plane 45-60 degrees; mandibular parallel to floor or 10 degrees (OMS Reference [p297])."),
        ("Chair height?", "Maxillary occlusal level 8 cm below the shoulder; mandibular 16 cm below the elbow (OMS Reference [p297])."),
        ("Operator position for right mandibular molars?", "Behind the patient at 11 o'clock (OMS Reference [p297])."),
        ("Six steps of simple extraction?", "Sever attachment, elevator luxation (optional), adapt forceps, major movements, traction, compress socket (OMS Reference [p299-p300])."),
        ("Which beak first?", "Lingual beak first, then buccal (OMS Reference [p299])."),
        ("Why apical pressure first?", "It moves the center of rotation apically and decreases the chance of apical root fracture (OMS Reference [p299-p300])."),
        ("When is the figure of 8 used?", "For single/conical roots, by the wheel and axle principle (OMS Reference [p300])."),
        ("Reasons for tooth breakage?", "Wrong forceps, faulty grip, jerky or inadequate movements, gripping the crown, uncooperative patient (OMS Reference [p300])."),
    ]),
    "exo_ch18_complications_post_extraction_care": _fc([
        ("Primary, reactionary and secondary hemorrhage?", "At surgery; within a few hours; up to 14 days from infection (OMS Reference [p1120])."),
        ("Mechanism of dry socket?", "Trauma and infection release tissue activators; plasminogen becomes plasmin; clot dissolves and kinins are released (OMS Reference [p1123])."),
        ("Dry socket prophylaxis?", "Metronidazole from the day of extraction for 3-4 days (OMS Reference [p1123])."),
        ("Nose-blowing test?", "Gentle blowing against closed nostrils: bubbling with blood or deflected cotton wool shows an oroantral communication (OMS Reference [p1115])."),
        ("Oroantral communication thresholds?", "Under 2 mm clot organizes; over 2 mm hemostatic agent and suture, then flap; sinus regimen (OMS Reference [p1116, p1120])."),
        ("Root fragment rule?", "Below the apical third or under 5 mm with vital pulp in a healthy patient may be left; over 5 mm with necrotic pulp or radiolucency should be removed (OMS Reference [p1114])."),
        ("Post-extraction instructions?", "Pressure pack 30 minutes, no spitting/gargling/smoking, avoid hot food and alcohol 24 hours, soft diet (OMS Reference [p301])."),
        ("Reduction of a dislocated TMJ?", "Push the mandible downwards and backwards, rotating the chin upwards; diazepam 5-10 mg or LA to the lateral pterygoid if resistant (OMS Reference [p1119-p1120])."),
    ]),
}


# ---------------------------------------------------------------- Classification presets
EXO_PRESETS = {
    "exo_ch18_techniques_indications_contraindications": {
        "title": "Extraction Techniques and Contraindication Explorer",
        "types": [
            {"name": "Intra-alveolar (closed)", "badge": "Simple extraction", "hemodynamics": "Forceps + elevators | No bone removal",
             "summary": "Traditional method with forceps and elevators; not for root deformities, hypercementosis, grossly decayed or brittle or endodontically treated teeth (p287)."},
            {"name": "Transalveolar (open)", "badge": "Complex extraction", "hemodynamics": "Flap | Bone removal | Sectioning",
             "summary": "Surgical flap with alveolar bone removal and tooth/root sectioning (p287). Stobie technique is the elevator method for multiple mandibular anterior teeth."},
            {"name": "Absolute contraindications", "badge": "Five groups", "hemodynamics": "Irradiated area | MI under 6 months | Hemangioma | Pregnancy | Malignancy",
             "summary": "Recent irradiated area (6 months to 1 year), within 6 months of MI, central hemangioma/AV malformation/aneurysm, pregnancy first and last trimester, site of malignant tumor (p289)."},
            {"name": "Relative contraindications", "badge": "Systemic and local", "hemodynamics": "Cardiac, blood, diabetes, BP | ANUG, abscess, pericoronitis",
             "summary": "Systemic conditions modifiable by medication, physiologic states (pregnancy, menstruation, old age) and acute local infections (p288-p289)."},
        ],
    },
    "exo_ch18_forceps_elevators_mechanical_principles": {
        "title": "Forceps, Elevators and Principles Explorer",
        "types": [
            {"name": "Maxillary forceps", "badge": "180 degrees", "hemodynamics": "Beaks above CEJ | Right and left molar pairs",
             "summary": "Straight line handles and beaks: anterior, premolar, molar (rounded + pointed beak), cowhorn, root, bayonet, third molar forceps (p290-p291)."},
            {"name": "Mandibular forceps", "badge": "Right angle", "hemodynamics": "Beaks below CEJ | Rivet joint anterior",
             "summary": "Anterior, premolar, molar, cowhorn and root forceps with handles and beaks at right angles (p291-p292)."},
            {"name": "Elevators", "badge": "Handle, shank, blade", "hemodynamics": "Straight | Cryer's | Apexo | Winter",
             "summary": "Straight (Coupland, Miller, Pott), hockey stick, Apexo, Cryer's, Winter's crossbar and Winter Cryer's elevators (p292-p293)."},
            {"name": "Mechanical principles", "badge": "Lever, wedge, wheel and axle", "hemodynamics": "MA 2.5 wedge | MA 4.6 wheel and axle",
             "summary": "First-order lever (effort arm longer), wedge (slope length divided by width), wheel and axle (larger wheel, greater advantage) (p293-p295)."},
        ],
    },
    "exo_ch18_simple_extraction_procedure": {
        "title": "Simple Extraction Step Explorer",
        "types": [
            {"name": "Steps 1 and 2", "badge": "Prepare and luxate", "hemodynamics": "Moon's probe | Straight elevator",
             "summary": "Sever soft-tissue attachment with a probe or desmotome; optional elevator luxation in the interdental space (p299)."},
            {"name": "Step 3", "badge": "Adapt forceps", "hemodynamics": "Lingual beak first | Parallel to long axis",
             "summary": "Beaks below the CEJ as far apically as possible on the root, firm grip, handles held at the ends, wrist locked (p299)."},
            {"name": "Step 4", "badge": "Major movements", "hemodynamics": "Apical | Buccal | Lingual | Figure of 8",
             "summary": "Apical pressure first, then buccal/labial and lingual/palatal pressure; rotation for conical roots; major force to the thinnest bone (p299-p300)."},
            {"name": "Steps 5 and 6", "badge": "Deliver and compress", "hemodynamics": "Traction last | Compress socket",
             "summary": "Gentle traction after sufficient expansion, then compression of the socket (p300)."},
        ],
    },
    "exo_ch18_complications_post_extraction_care": {
        "title": "Extraction Complications Explorer",
        "types": [
            {"name": "Hemorrhage", "badge": "Primary, reactionary, secondary", "hemodynamics": "Pressure | Suture | Bone wax | Gelfoam",
             "summary": "Primary at surgery; reactionary within hours; secondary up to 14 days (infection). Control by pressure, cautery, suturing, hemostatic sponges, bone wax (p1120-p1122)."},
            {"name": "Dry socket", "badge": "Fibrinolytic alveolitis", "hemodynamics": "Plasminogen to plasmin | Metronidazole",
             "summary": "Acute pain with denuded socket walls; irrigation, loose medicated dressing, antibiotics, analgesics (p1123-p1124)."},
            {"name": "Oroantral communication", "badge": "2 mm threshold", "hemodynamics": "Nose-blowing test | Sinus regimen",
             "summary": "Under 2 mm clot organizes; over 2 mm hemostatic agent and suture, then buccal flap; no nose blowing 10-14 days, antibiotics 7 days (p1116, p1120)."},
            {"name": "Nerve injuries", "badge": "IAN, lingual, mental", "hemodynamics": "Regeneration 2-6 months",
             "summary": "Record sensory loss at each visit; decompression or microsurgery when needed; refer (p1124-p1125)."},
        ],
    },
}


# ---------------------------------------------------------------- Comparison pairs
EXO_COMPARISONS = [
    {
        "id": "comp_closed_open_extraction",
        "title": "Closed versus Open Extraction",
        "table": [
            ["Method", "Forceps and elevators only", "Flap, bone removal, sectioning"],
            ["Other names", "Intra-alveolar, simple, conventional", "Transalveolar, complex"],
            ["Not suitable for", "Root deformities, hypercementosis, brittle or endodontically treated tooth", "Used for these"],
        ],
    },
    {
        "id": "comp_maxillary_mandibular_forceps",
        "title": "Maxillary versus Mandibular Forceps",
        "table": [
            ["Handle-beak angle", "180 degrees", "Right angle"],
            ["Beaks relative to CEJ", "Above", "Below"],
            ["Beaks point", "Superiorly", "Downwards"],
        ],
    },
    {
        "id": "comp_primary_reactionary_secondary",
        "title": "Primary versus Reactionary versus Secondary Hemorrhage",
        "table": [
            ["Timing", "At surgery", "Within hours", "Up to 14 days"],
            ["Cause", "Vessel, granulation, crush", "Vasoconstriction ceased", "Infection"],
        ],
    },
]


# ---------------------------------------------------------------- Cheat sheet rows
EXO_CHEAT_KEY_POINTS = [
    "Exodontia: Howe's ideal extraction, indications (caries 49%, periodontal 41%) and absolute contraindications (OMS Reference, p287-p289).",
    "Forceps: maxillary 180 degrees, mandibular right angle; elevator wedge MA 2.5, wheel and axle MA 4.6; apical pressure first (p289-p300).",
    "Extraction complications: hemorrhage types, dry socket (metronidazole 3-4 days), oroantral communication (2 mm threshold), pressure pack 30 minutes (p301, p1120-p1124).",
]

EXO_CHEAT_SECTIONS = {
    "ch18": {
        "title": "Exodontia (Ch 18): Numbers, Positions, Principles & Complications",
        "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Indications by frequency | **Severe caries 49%**, **severe periodontal disease 41%** `[p287]` |
| Absolute contraindications | Irradiated area **6 months to 1 year**; **MI within 6 months**; central hemangioma/AV malformation/aneurysm; pregnancy 1st and last trimester; malignant tumor site `[p289]` |
| Forceps geometry | Maxillary **180 degrees**; mandibular **right angle** `[p290-p291]` |
| Beak position | Below CEJ (mandibular); above CEJ (maxillary) `[p289]` |
| Mechanical advantage | Wedge **2.5**; wheel and axle **4.6** `[p294-p295]` |
| Chair for maxillary teeth | Occlusal plane **45-60 degrees**; occlusal level **8 cm** below shoulder `[p297]` |
| Chair for mandibular teeth | Plane parallel or **10 degrees**; **16 cm** below elbow; elbow angle **120 degrees** `[p297]` |
| Operator position | Front and right; **11 o'clock** behind for right mandibular molars; **8 o'clock** for mandibular anteriors `[p297]` |
| Simple extraction steps | Sever attachment, elevator luxation (optional), adapt forceps, major movements, traction, compress socket `[p299-p300]` |
| Hemorrhage types | Primary at surgery; reactionary within hours; secondary up to **14 days** `[p1120]` |
| Dry socket | Plasminogen to plasmin; metronidazole **3-4 days**; dressing changed 24 h, alternate days, then every 3-4 days `[p1123]` |
| Oroantral communication | **2 mm** threshold; no nose blowing **10-14 days**; antibiotics **7 days** `[p1116]` |
| Root fragment rule | Under **5 mm** (less than apical third), vital pulp, healthy patient: may be left `[p1114]` |
| TMJ dislocation | Diazepam **5-10 mg** IV/IM if reduction fails `[p1119]` |
| Post-extraction pack | Moist pressure pack at least **30 minutes**; avoid hot food/alcohol **24 hours** `[p301]` |""",
    },
}


# ================================================================ Chapter 19 (minor oral surgery principles)
def _svg_principles_oral():
    body = _t(14, 18, "Principles of oral surgery (OMS Reference p302)", 11, "#0f172a", weight="bold")
    names = ["1 Surgical diagnosis", "2 Basic necessities", "3 Aseptic technique", "4 Incision planning", "5 Flap design",
             "6 Tissue handling", "7 Hemostasis", "8 Dead space", "9 Decontamination / debridement", "10 Suturing",
             "11 Edema control", "12 Infection control", "13 Nutrition, follow-up"]
    for i, n in enumerate(names):
        col, row = i % 4, i // 4
        pal = _AMB if i % 2 == 0 else _BLU
        body += _b(12 + col * 158, 30 + row * 44, 148, 34, [n], pal, 9)
    body += _b(12, 172, 300, 36, ["Three basic principles", "Access, unimpeded path of removal, controlled force"], _GRN, 9)
    body += _b(330, 172, 300, 36, ["Purpose of surgery", "Eliminate / prevent disease, remove tissue, function and esthetics"], _SLT, 8.5)
    body += _t(12, 226, "Minor oral surgery: completed by a dentist in not more than 30 minutes", 9, "#92400e", weight="bold")
    return _svg(640, 236, body, 640)


def _svg_postage():
    body = _t(14, 18, "Postage stamp technique of transalveolar extraction", 11, "#0f172a", weight="bold")
    labels = ["A. Flap and bur holes", "B. Holes joined into a window", "C. Roots exposed", "D. Crown and roots sectioned", "E. Roots delivered with elevator"]
    for i, lb in enumerate(labels):
        x = 12 + i * 122
        body += f'<rect x="{x}" y="34" width="112" height="110" rx="6" fill="#fff" stroke="#cbd5e1"/>'
        body += f'<rect x="{x+10}" y="44" width="92" height="30" fill="#fde68a" stroke="#b45309"/>'
        if i == 0:
            for k in range(6):
                body += f'<circle cx="{x+20+k*14}" cy="100" r="3.5" fill="#475569"/>'
        elif i == 1:
            body += f'<rect x="{x+14}" y="92" width="84" height="16" fill="#e2e8f0" stroke="#475569" stroke-dasharray="3,2"/>'
        elif i == 2:
            body += f'<rect x="{x+14}" y="84" width="84" height="40" fill="#e2e8f0" stroke="#475569"/>'
            body += f'<path d="M{x+36},86 L{x+30},122 M{x+76},86 L{x+82},122" stroke="#b45309" stroke-width="5" fill="none"/>'
        elif i == 3:
            body += f'<rect x="{x+14}" y="84" width="84" height="40" fill="#e2e8f0" stroke="#475569"/>'
            body += f'<path d="M{x+36},86 L{x+30},122 M{x+76},86 L{x+82},122" stroke="#b45309" stroke-width="5" fill="none"/>'
            body += f'<line x1="{x+22}" y1="104" x2="{x+90}" y2="104" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,3"/>'
        else:
            body += f'<rect x="{x+14}" y="84" width="84" height="40" fill="#e2e8f0" stroke="#475569"/>'
            body += f'<line x1="{x+56}" y1="132" x2="{x+56}" y2="96" stroke="#334155" stroke-width="5"/>'
            body += _line(x + 56, 96, x + 56, 66)
        body += _t(x + 56, 158, lb, 8, "#334155", "middle")
    body += _t(14, 190, "Controlled bone removal, controlled sectioning, no uncontrolled fracture of the alveolar process", 9)
    body += _t(14, 206, "Source: OMS Reference p305", 8, "#64748b")
    return _svg(640, 214, body, 640)


def _svg_flaps():
    body = _t(14, 18, "Types of mucoperiosteal flaps", 11, "#0f172a", weight="bold")
    titles = ["A. Envelope", "B. Two-sided triangular", "C. Three-sided rhomboid", "D. Semilunar"]
    for i, ttl in enumerate(titles):
        x = 12 + i * 158
        body += f'<rect x="{x}" y="30" width="148" height="150" rx="6" fill="#fff" stroke="#cbd5e1"/>'
        body += _t(x + 74, 46, ttl, 9, "#0369a1", "middle", "bold")
        for k in range(5):
            body += f'<rect x="{x+12+k*25}" y="58" width="18" height="26" rx="5" fill="#f1f5f9" stroke="#64748b"/>'
        body += f'<line x1="{x+8}" y1="88" x2="{x+140}" y2="88" stroke="#b45309" stroke-width="2"/>'
        if i == 1:
            body += f'<line x1="{x+140}" y1="88" x2="{x+128}" y2="150" stroke="#b45309" stroke-width="2"/>'
        elif i == 2:
            body += f'<line x1="{x+140}" y1="88" x2="{x+128}" y2="150" stroke="#b45309" stroke-width="2"/>'
            body += f'<line x1="{x+8}" y1="88" x2="{x+20}" y2="150" stroke="#b45309" stroke-width="2"/>'
            body += _t(x + 74, 168, "base wider than apex", 8, "#475569", "middle")
        elif i == 3:
            body = body.replace(f'<line x1="{x+8}" y1="88" x2="{x+140}" y2="88" stroke="#b45309" stroke-width="2"/>', "")
            body += f'<path d="M{x+22},118 Q{x+74},150 {x+126},118" fill="none" stroke="#b45309" stroke-width="2"/>'
            body += _t(x + 74, 168, "at least 5 mm from margin", 8, "#475569", "middle")
        if i == 0:
            body += _t(x + 74, 168, "most common", 8, "#475569", "middle")
        if i == 1:
            body += _t(x + 74, 168, "one vertical release", 8, "#475569", "middle")
    body += _t(14, 200, "Flap length no more than twice the width of the base; sutures over solid healthy bone", 9)
    body += _t(14, 214, "Source: OMS Reference p307-p309", 8, "#64748b")
    return _svg(640, 222, body, 640)


def _svg_hemostasis():
    body = _t(14, 18, "Hemostasis methods and dead space avoidance", 11, "#0f172a", weight="bold")
    items = [("Pressure", "20-30 s small; 5-10 min large"), ("Electrocautery", "dry area, avoid burning"), ("Suture ligation", "nonabsorbable linen"),
             ("Compression dressing", "tie-over sutures, 2-3 days"), ("Hemostatic agents", "epinephrine, thrombin, Gelfoam")]
    for i, (a, b) in enumerate(items):
        y = 32 + i * 34
        body += _b(12, y, 120, 28, [a], _AMB, 9)
        body += _t(140, y + 18, b, 9)
    # wound cross-section
    body += _t(380, 40, "Dead space closed by layers", 10, "#0369a1", weight="bold")
    body += '<rect x="380" y="50" width="220" height="90" fill="#fde68a" stroke="#b45309"/>'
    for k, (yy, lab) in enumerate([(70, "Layer 1 (deep)"), (95, "Layer 2"), (120, "Layer 3 (surface)")]):
        body += f'<line x1="390" y1="{yy}" x2="590" y2="{yy}" stroke="#b91c1c" stroke-width="2" stroke-dasharray="6,3"/>'
        body += _t(396, yy - 4, lab, 8.5)
    body += _t(380, 160, "Also: pressure dressing 12-18 h,", 8.5) + _t(380, 172, "packing, suction / nonsuction drains", 8.5)
    body += _t(14, 214, "Source: OMS Reference p309-p310", 8, "#64748b")
    return _svg(640, 224, body, 640)


EXO_SCHEMATICS.update({
    "exo_ch19_principles_surgical_diagnosis_necessities": _svg_principles_oral(),
    "exo_ch19_transalveolar_extraction_assessment_postage_stamp": _svg_postage(),
    "exo_ch19_incisions_flap_design": _svg_flaps(),
    "exo_ch19_tissue_handling_hemostasis_dead_space_debridement": _svg_hemostasis(),
})

EXO_FLASHCARDS.update({
    "exo_ch19_principles_surgical_diagnosis_necessities": _fc([
        ("First dictum of medicine and surgery?", "Primum Non Nocere: first do no harm (OMS Reference [p302])."),
        ("Define minor oral surgery by time.", "Procedures a dentist can comfortably complete in not more than 30 minutes (OMS Reference [p302])."),
        ("Basic purpose of surgery?", "Elimination of disease, prevention of disease, removal of damaged or redundant tissue, improvement of function and esthetics (OMS Reference [p302])."),
        ("Three basic principles of surgical extraction?", "Adequate access, unimpeded path of removal, controlled force (OMS Reference [p305-p306])."),
        ("Why call the oral cavity a barometer?", "It reflects general systemic health; oral abnormalities can manifest systemic disease (OMS Reference [p302])."),
        ("What does adequate visibility depend on?", "Access, light source and a clean field free from excessive bleeding (OMS Reference [p306])."),
        ("Surgeon and assistant precautions?", "Eye glasses, mask, surgical cap, gloves (OMS Reference [p306])."),
    ]),
    "exo_ch19_transalveolar_extraction_assessment_postage_stamp": _fc([
        ("Define transalveolar extraction.", "Method for recovering roots fractured during routine extraction: remove some investing bone if required, then use forceps or elevators (OMS Reference [p303])."),
        ("Order of multiple extractions?", "Maxillary posteriors except first molar, anteriors except canines, first molar, canine; then mandibular in the same order (OMS Reference [p304])."),
        ("Handling a broken root?", "Reposition, visualize, irrigate, suction, probe with explorer/endo file/Apexo elevator; may leave a very small tip if the patient is informed (OMS Reference [p304])."),
        ("Postage stamp technique advantages?", "Controlled bone removal, judicious elevator/forceps use, controlled sectioning instead of apical root fracture (OMS Reference [p305])."),
        ("Radiographs are indicated when?", "Difficult history, resistant tooth, proximity to sinus/canal/mental nerve, trauma, unerupted or heavily restored teeth, bone disease (OMS Reference [p303])."),
        ("What happens with a properly planned surgical extraction?", "It is always less traumatic and gives fewer surprises (OMS Reference [p304])."),
    ]),
    "exo_ch19_incisions_flap_design": _fc([
        ("Define an incision.", "A cut or wound deliberately made in skin or mucosa with a sharp instrument so the underlying structures can be exposed (OMS Reference [p306])."),
        ("Extraoral incisions follow?", "Langer's lines (OMS Reference [p306])."),
        ("Most common flap?", "Envelope flap, raised to the apical one-third of the tooth (OMS Reference [p308])."),
        ("Semilunar flap distance?", "At least 5 mm from the free gingival margin (OMS Reference [p307, p309])."),
        ("Flap length to base?", "Length no more than twice the width of the base (OMS Reference [p307])."),
        ("Flap complications?", "Tearing, necrosis and dehiscence (OMS Reference [p307-p308])."),
        ("Where to avoid incisions?", "Canine prominence, mental nerve region (vertical), palate near greater palatine vessels, incisive papilla, bony lesions, freni, lingual mandible vertical (OMS Reference [p307])."),
    ]),
    "exo_ch19_tissue_handling_hemostasis_dead_space_debridement": _fc([
        ("Why hemostasis?", "Less blood loss, better visibility, faster surgery, less hematoma (OMS Reference [p309])."),
        ("Pressure duration?", "20-30 seconds for tiny vessels; 5-10 minutes continuous for large vessels (OMS Reference [p309])."),
        ("Compression dressing?", "Cotton pad or ribbon gauze with tie-over sutures, left 2-3 days (OMS Reference [p309])."),
        ("Define dead space.", "Area devoid of tissue after wound closure, usually filled with hematoma (OMS Reference [p309])."),
        ("Avoiding dead space?", "Multilayer suturing, pressure dressing 12-18 hours, packing, drains (OMS Reference [p310])."),
        ("Why is a hematoma harmful?", "It decreases vascularity, raises tension and acts as culture media (OMS Reference [p309])."),
        ("Extensive intraoral wound feeding?", "Ryle's tube until healed (OMS Reference [p310])."),
    ]),
})

EXO_PRESETS.update({
    "exo_ch19_principles_surgical_diagnosis_necessities": {
        "title": "Principles of Oral Surgery Explorer",
        "types": [
            {"name": "Purpose and definition", "badge": "30 minutes", "hemodynamics": "Primum Non Nocere",
             "summary": "Minor oral surgery is completed by a dentist in not more than 30 minutes; purposes are eliminating or preventing disease, removing tissue, improving function and esthetics (p302)."},
            {"name": "Surgical diagnosis", "badge": "History + lesion", "hemodynamics": "Clinical characteristics | Systemic link",
             "summary": "Identify the problem, reason logically, relate the problems, gather examination, laboratory and imaging data and the history of the lesion (p302-p303)."},
            {"name": "Three basic principles", "badge": "Access, path, force", "hemodynamics": "Visibility | Light | Dry field",
             "summary": "Adequate access, unimpeded path of removal and controlled force (p305-p306)."},
            {"name": "Preparation", "badge": "Patient, equipment, assistant", "hemodynamics": "Consent | Sterile kit | Four-handed",
             "summary": "Comfort and informed consent, sterilized kit, light and suction, skilled assistant, universal precautions (p306)."},
        ],
    },
    "exo_ch19_transalveolar_extraction_assessment_postage_stamp": {
        "title": "Transalveolar Extraction Explorer",
        "types": [
            {"name": "Indications", "badge": "Ten groups", "hemodynamics": "Resistant | Retained roots | Brittle | Impacted",
             "summary": "Resistant teeth, retained roots, failed extraction, root-filled brittle teeth, hypercementosis/ankylosis, geminated/dilacerated teeth, sclerosis, pathology, impacted teeth (p303)."},
            {"name": "Radiographic assessment", "badge": "Vital structures, roots, bone", "hemodynamics": "Sinus | IAN | Mental nerve",
             "summary": "Relation to sinus, inferior alveolar canal, mental nerve and adjacent roots; root number, width, curvature, length; bone density (p303-p304)."},
            {"name": "Multiple extractions", "badge": "Fixed order", "hemodynamics": "Envelope flap | Alveoloplasty",
             "summary": "Posteriors except first molar, anteriors except canines, first molar, canine; maxilla then mandible (p304)."},
            {"name": "Postage stamp technique", "badge": "Controlled", "hemodynamics": "Bur holes | Window | Sectioning",
             "summary": "Bur holes joined into a window with controlled sectioning to avoid alveolar or apical root fracture (p305)."},
        ],
    },
    "exo_ch19_incisions_flap_design": {
        "title": "Flap Design Explorer",
        "types": [
            {"name": "Envelope flap", "badge": "Most common", "hemodynamics": "Gingival margin | Apical one-third",
             "summary": "Incision along the free gingival margin including papillae; raised to the apical one-third of the tooth (p308)."},
            {"name": "Two-sided triangular", "badge": "One release", "hemodynamics": "Obtuse angle | Interproximal",
             "summary": "Envelope plus one vertical releasing incision, never directly on the facial aspect of the tooth (p308-p309)."},
            {"name": "Three-sided rhomboid", "badge": "Two releases", "hemodynamics": "Base wider than apex",
             "summary": "Second vertical incision in the opposite direction to improve access (p309)."},
            {"name": "Semilunar", "badge": "5 mm", "hemodynamics": "Periapical surgery",
             "summary": "Curved incision at least 5 mm from the free gingival margin; spares papilla but often lies on the bony defect (p309)."},
        ],
    },
    "exo_ch19_tissue_handling_hemostasis_dead_space_debridement": {
        "title": "Hemostasis and Dead Space Explorer",
        "types": [
            {"name": "Pressure and cautery", "badge": "Hemostasis", "hemodynamics": "20-30 s | 5-10 min",
             "summary": "Intermittent pressure for tiny vessels 20-30 seconds, large vessels 5-10 minutes; electrocautery on a dried field (p309)."},
            {"name": "Ligation and dressing", "badge": "Large vessels", "hemodynamics": "Linen | Tie-over 2-3 days",
             "summary": "Nonabsorbable linen ligature for a severed vessel; compression dressing with tie-over sutures for oozing (p309)."},
            {"name": "Dead space", "badge": "Hematoma", "hemodynamics": "Multilayer | 12-18 h pressure",
             "summary": "Avoid by multilayer closure, pressure dressing, packing and drains (p309-p310)."},
            {"name": "Debridement", "badge": "Decontamination", "hemodynamics": "Irrigation | Antibiotic prophylaxis",
             "summary": "Irrigate during and at the end of surgery, remove necrotic tissue and foreign bodies, medicated mouthwash after meals (p310)."},
        ],
    },
})

EXO_CHEAT_KEY_POINTS.append(
    "Minor surgery (Ch 19): 30-minute rule, order of multiple extractions, flap length no more than twice the base, semilunar flap 5 mm, hemostasis pressure 20-30 s and 5-10 min (OMS Reference, p302-p310)."
)

EXO_CHEAT_SECTIONS["ch19"] = {
    "title": "Minor Oral Surgery (Ch 19): Principles, Incisions, Flaps & Hemostasis",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| First dictum | **Primum Non Nocere** `[p302]` |
| Minor oral surgery | Completed in **not more than 30 minutes** `[p302]` |
| Three basic principles | **Access, unimpeded path of removal, controlled force** `[p305-p306]` |
| Order of multiple extractions | Max posteriors except first molar, anteriors except canines, first molar, canine; then mandible `[p304]` |
| Extraoral incision lines | **Langer's lines** `[p306]` |
| Grasps | **Pen grasp** intraoral; **table knife grasp** extraoral `[p306]` |
| Flap length rule | **Length no more than twice the base width** `[p307]` |
| Semilunar flap | Incision at least **5 mm** from the free gingival margin `[p307, p309]` |
| Most common flap | **Envelope flap**, raised to apical one-third of the tooth `[p308]` |
| Palatal pedicled flap | Based on the **greater palatine artery** `[p308]` |
| Hemostasis by pressure | **20-30 s** tiny vessels; **5-10 min** large vessels `[p309]` |
| Compression dressing | Tie-over sutures, **2-3 days** `[p309]` |
| Pressure dressing for dead space | **12-18 hours** `[p310]` |
| Extensive intraoral wound feeding | **Ryle's tube** until healing `[p310]` |""",
}


# ================================================================ Chapter 20 (impacted teeth)
def _svg_causes():
    body = _t(14, 18, "Causes of impaction (OMS Reference p313-p314)", 11, "#0f172a", weight="bold")
    body += '<line x1="20" y1="120" x2="520" y2="120" stroke="#334155" stroke-width="3"/>'
    body += _b(520, 100, 110, 40, ["Impacted", "tooth"], _RED, 10)
    tops = [(100, "Local causes"), (250, "Systemic causes"), (400, "Theories")]
    for x, hd in tops:
        body += f'<line x1="{x+40}" y1="120" x2="{x}" y2="62" stroke="#475569" stroke-width="1.6"/>'
        body += _b(x - 50, 36, 110, 26, [hd], _AMB, 9.5)
    y0 = 158
    body += _t(20, y0, "Local: adjacent tooth, dense bone, crowding or supernumerary teeth, ankylosis, retained primary teeth, cysts, tumors", 8.5)
    body += _t(20, y0 + 14, "Systemic: heredity, rickets, anemia, TB, syphilis, malnutrition, endocrine, Down's, cleidocranial dysostosis, Gardner", 8.5)
    body += _t(20, y0 + 28, "Theories: Durbeck (small jaw), Phylogenic 1943 / Disuse (soft diet), Mendelian (small jaw + large teeth)", 8.5)
    body += _t(20, y0 + 50, "Most significant: insufficient space distal to the second molar", 9, "#92400e", weight="bold")
    return _svg(640, 236, body, 640)


def _svg_supernumerary():
    body = _t(14, 18, "Supernumerary teeth: positions (OMS Reference p312)", 11, "#0f172a", weight="bold")
    body += '<path d="M60,170 Q320,-10 580,170" fill="none" stroke="#94a3b8" stroke-width="22" stroke-linecap="round"/>'
    for i in range(7):
        x = 215 + i * 35
        body += f'<rect x="{x}" y="42" width="14" height="22" rx="4" fill="#fff" stroke="#475569"/>'
    body += '<circle cx="320" cy="76" r="8" fill="#fbbf24" stroke="#b45309" stroke-width="2"/>'
    body += _t(320, 100, "Mesiodens", 9.5, "#92400e", "middle", "bold") + _t(320, 112, "between / behind central incisors", 8.5, "#334155", "middle")
    body += '<circle cx="118" cy="132" r="8" fill="#bfdbfe" stroke="#0369a1" stroke-width="2"/>'
    body += _t(132, 140, "Paramolar", 9.5, "#0369a1", "start", "bold") + _t(60, 164, "buccal / palatal to molars", 8.5)
    body += '<circle cx="540" cy="146" r="8" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/>'
    body += _t(548, 172, "Distomolar", 9.5, "#15803d", "end", "bold") + _t(548, 184, "distal to third molars", 8.5, "#334155", "end")
    body += _t(14, 204, "Order of frequency: mesiodens, upper central incisors, premolars, upper lateral incisors, fourth molars", 9)
    body += _t(14, 218, "Prevalence 0.1-3.8% permanent; single 76-86%; male 2:1; premaxilla 79.0-88.9%", 9)
    return _svg(640, 228, body, 640)


def _svg_pericoronitis():
    body = _t(14, 18, "Pericoronitis around a partially erupted lower third molar", 11, "#0f172a", weight="bold")
    body += '<rect x="30" y="120" width="300" height="60" fill="#fde68a" stroke="#b45309"/>'
    body += '<rect x="120" y="70" width="46" height="60" rx="10" fill="#fff" stroke="#475569" stroke-width="2"/>'
    body += '<g transform="translate(205,98) rotate(-25)"><rect x="-22" y="-28" width="44" height="56" rx="10" fill="#fff" stroke="#475569" stroke-width="2"/></g>'
    body += '<path d="M170,86 Q215,60 240,94 L232,112 Z" fill="#fca5a5" stroke="#b91c1c" stroke-width="1.5"/>'
    body += _t(238, 62, "Operculum", 9.5, "#b91c1c", weight="bold") + _line(236, 66, 222, 84)
    body += _t(30, 62, "Second molar", 9) + _t(250, 134, "Food entrapment", 9, "#92400e", weight="bold")
    body += _t(350, 50, "Clinical features", 10, "#0369a1", weight="bold")
    for k, s in enumerate(["Pain, tenderness, redness", "Retromolar swelling", "Trismus, difficulty chewing", "Halitosis, radiating pain", "Lymphadenopathy, fever"]):
        body += _t(350, 66 + k * 13, s, 8.5)
    body += _t(350, 148, "Spread: abscess, cellulitis, Ludwig's angina", 8.5, "#b91c1c", weight="bold")
    body += _t(350, 164, "Treat: antibiotics, irrigation, chlorhexidine / H2O2,", 8.5) + _t(350, 176, "operculectomy, extraction if recurrent", 8.5)
    body += _t(14, 204, "Frequency by type: vertical 23%, mesioangular 15%, distoangular 8%, horizontal 3%", 9)
    body += _t(14, 218, "Source: OMS Reference p316", 8, "#64748b")
    return _svg(640, 226, body, 640)


def _svg_winter_classes():
    body = _t(14, 18, "Winter's angulations and Pell and Gregory classes", 11, "#0f172a", weight="bold")
    names = [("Mesioangular", -35), ("Horizontal", -90), ("Vertical", 0), ("Distoangular", 35), ("Transverse", 0), ("Inverted", 180)]
    for i, (n, ang) in enumerate(names):
        cx = 60 + i * 100
        body += f'<rect x="{cx-44}" y="26" width="88" height="96" rx="6" fill="#fff" stroke="#cbd5e1"/>'
        body += f'<rect x="{cx-30}" y="58" width="20" height="40" rx="6" fill="#f1f5f9" stroke="#64748b"/>'
        if n == "Transverse":
            body += f'<ellipse cx="{cx+14}" cy="78" rx="20" ry="9" fill="#fde68a" stroke="#b45309" stroke-width="2"/>'
            body += f'<text x="{cx+14}" y="82" font-size="7" fill="#334155" text-anchor="middle">buccolingual</text>'
        else:
            body += f'<g transform="translate({cx+14},78) rotate({ang})"><rect x="-10" y="-22" width="20" height="44" rx="6" fill="#fde68a" stroke="#b45309" stroke-width="2"/></g>'
        body += _t(cx, 116, n, 8.5, "#0369a1", "middle", "bold")
    body += _t(14, 146, "Depth: A at/above occlusal line; B below occlusal plane, above cervical level; C below cervical level of second molar", 8.5)
    body += _b(14, 158, 190, 40, ["Class I", "sufficient ramus space"], _GRN, 9)
    body += _b(224, 158, 190, 40, ["Class II", "space less than crown width"], _AMB, 9)
    body += _b(434, 158, 190, 40, ["Class III", "embedded in the ramus"], _RED, 9)
    body += _t(14, 216, "Source: OMS Reference p317-p318 (Winter 1926; Pell and Gregory 1933)", 8, "#64748b")
    return _svg(640, 224, body, 640)


def _svg_winter_lines():
    body = _t(14, 18, "Winter's lines (OMS Reference p328)", 11, "#0f172a", weight="bold")
    body += '<rect x="40" y="70" width="40" height="70" rx="8" fill="#fff" stroke="#475569" stroke-width="2"/>'
    body += '<rect x="100" y="70" width="40" height="70" rx="8" fill="#fff" stroke="#475569" stroke-width="2"/>'
    body += '<g transform="translate(205,120) rotate(-30)"><rect x="-22" y="-30" width="44" height="60" rx="9" fill="#fde68a" stroke="#b45309" stroke-width="2"/></g>'
    body += '<rect x="30" y="140" width="320" height="50" fill="#e2e8f0" stroke="#94a3b8"/>'
    body += '<line x1="30" y1="68" x2="320" y2="68" stroke="#64748b" stroke-width="3"/>' + _t(326, 72, "White: occlusal plane", 9, "#334155")
    body += '<line x1="96" y1="142" x2="320" y2="142" stroke="#d97706" stroke-width="3"/>' + _t(326, 146, "Amber: bone level", 9, "#b45309", weight="bold")
    body += '<line x1="205" y1="142" x2="205" y2="108" stroke="#dc2626" stroke-width="3"/>' + _t(212, 160, "Red: perpendicular to the", 9, "#b91c1c", weight="bold") + _t(212, 172, "point of elevator application", 9, "#b91c1c")
    body += _t(380, 70, "Red line over 5 mm: difficult", 9.5, "#92400e", weight="bold")
    body += _t(380, 86, "Each extra mm: 3 times harder", 9) + _t(380, 100, "Over 9 mm: below the apices of 2nd molar", 9)
    body += _t(380, 124, "Difficulty index (Table 20.5)", 9.5, "#0369a1", weight="bold")
    for k, s in enumerate(["7-10 very difficult", "5-7 moderately difficult", "3-4 minimally difficult"]):
        body += _t(380, 140 + k * 13, s, 9)
    body += _t(380, 188, "Example: 4 + 2 + 2 = 8 (very difficult)", 9, "#b91c1c", weight="bold")
    return _svg(640, 206, body, 640)


def _svg_flap_bone():
    body = _t(14, 18, "Flap, collar and sectioning: lower third molar", 11, "#0f172a", weight="bold")
    body += '<rect x="30" y="40" width="330" height="120" rx="8" fill="#fef9c3" stroke="#b45309"/>'
    for k in range(3):
        body += f'<rect x="{50+k*34}" y="70" width="26" height="40" rx="7" fill="#fff" stroke="#475569"/>'
    body += '<rect x="160" y="66" width="34" height="46" rx="8" fill="#fde68a" stroke="#b45309" stroke-width="2"/>'
    body += '<path d="M56,60 L56,40" stroke="#b91c1c" stroke-width="2.5"/>'
    body += '<path d="M56,60 L200,60 L230,90" fill="none" stroke="#b91c1c" stroke-width="2.5"/>' + '<path d="M230,90 L260,50" stroke="#b91c1c" stroke-width="2.5"/>'
    body += _t(64, 52, "anterior release", 8.5, "#b91c1c") + _t(236, 50, "distal release (buccal side, over", 8.5, "#b91c1c") + _t(236, 61, "external oblique ridge)", 8.5, "#b91c1c")
    body += '<path d="M150,118 Q177,134 204,118" fill="none" stroke="#0369a1" stroke-width="3"/>' + _t(130, 148, "Buccal gutter (collar)", 8.5, "#0369a1", weight="bold")
    body += '<line x1="177" y1="66" x2="177" y2="112" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,3"/>'
    body += _t(380, 50, "Do NOT take the distal incision lingually:", 9, "#b91c1c", weight="bold") + _t(380, 63, "lingual nerve above crest in about 17%", 8.5)
    body += _t(380, 86, "Bur: no 7/8 round, 702/703 fissure,", 8.5) + _t(380, 98, "12,000-20,000 rpm, copious saline", 8.5)
    body += _t(380, 118, "Sectioning: 1/2 to 3/4 with bur, rest", 8.5) + _t(380, 130, "with elevator; top segment larger", 8.5)
    body += _t(380, 150, "Closure: 3-0 black silk, 7 days,", 8.5) + _t(380, 162, "suture distal to 2nd molar first", 8.5)
    body += _t(14, 188, "Source: OMS Reference p330-p337", 8, "#64748b")
    return _svg(640, 196, body, 640)


def _svg_coronectomy():
    body = _t(14, 18, "Coronectomy (intentional partial odontectomy)", 11, "#0f172a", weight="bold")
    for i, ttl in enumerate(["Before: roots near the IAN canal", "Crown cut 45 degrees below CEJ", "Roots 2-4 mm below the crest"]):
        x = 14 + i * 208
        body += f'<rect x="{x}" y="30" width="196" height="150" rx="6" fill="#fff" stroke="#cbd5e1"/>'
        body += f'<rect x="{x+10}" y="60" width="176" height="90" fill="#fde68a" stroke="#b45309"/>'
        body += f'<path d="M{x+10},138 Q{x+98},150 {x+186},138" fill="none" stroke="#2563eb" stroke-width="6"/>'
        if i == 0:
            body += f'<rect x="{x+70}" y="40" width="60" height="42" rx="10" fill="#fff" stroke="#475569" stroke-width="2"/>'
            body += f'<path d="M{x+80},82 L{x+84},128 M{x+120},82 L{x+116},128" stroke="#475569" stroke-width="7" fill="none"/>'
        elif i == 1:
            body += f'<g transform="translate({x+100},60) rotate(-45)"><rect x="-40" y="-26" width="80" height="26" rx="8" fill="#fca5a5" stroke="#b91c1c" stroke-width="2"/></g>'
            body += f'<line x1="{x+60}" y1="86" x2="{x+142}" y2="64" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,3"/>'
            body += f'<path d="M{x+80},84 L{x+84},128 M{x+120},84 L{x+116},128" stroke="#475569" stroke-width="7" fill="none"/>'
        else:
            body += f'<path d="M{x+80},68 L{x+84},128 M{x+120},68 L{x+116},128" stroke="#475569" stroke-width="7" fill="none"/>'
        body += _t(x + 98, 170, ttl, 8.5, "#334155", "middle")
    body += _t(14, 204, "Healthy patients 40 years and above. Special consent: infection risk, root walkout, root migration (14-81%)", 9)
    body += _t(14, 218, "Source: OMS Reference p338, p342 (blue = IAN canal)", 8, "#64748b")
    return _svg(640, 226, body, 640)


EXO_SCHEMATICS.update({
    "exo_ch20_impaction_definitions_etiology": _svg_causes(),
    "exo_ch20_supernumerary_teeth_frequency": _svg_supernumerary(),
    "exo_ch20_indications_pericoronitis_risk_benefit": _svg_pericoronitis(),
    "exo_ch20_classification_impacted_teeth": _svg_winter_classes(),
    "exo_ch20_radiology_difficulty_indices": _svg_winter_lines(),
    "exo_ch20_surgical_removal_technique": _svg_flap_bone(),
    "exo_ch20_germectomy_coronectomy_complications": _svg_coronectomy(),
})

EXO_FLASHCARDS.update({
    "exo_ch20_impaction_definitions_etiology": _fc([
        ("WHO definition of an impacted tooth?", "A tooth unable to fully erupt in its normal functional occlusion/location by its expected age of eruption, blocked by overlying soft tissue, bone or another tooth (OMS Reference [p311])."),
        ("Meaning of impaction?", "Latin impactus, wedged (OMS Reference [p311])."),
        ("Most significant cause of third molar impaction?", "Insufficient space distal to the second molar (OMS Reference [p313])."),
        ("Three theories of impaction?", "Durbeck orthodontic, Phylogenic (Nodine 1943)/Disuse, Mendelian (OMS Reference [p313])."),
        ("Hellman's theory?", "Female jaws stop growing when third molars begin to erupt; male jaws keep growing (OMS Reference [p313])."),
        ("Dodson 2012?", "12% disease and symptomatic; 0.6% symptomatic no disease; 51% asymptomatic with disease; 37% asymptomatic no disease (OMS Reference [p314])."),
        ("Systemic causes?", "Heredity, rickets, anemia, TB, syphilis, malnutrition, endocrine disorders, syndromes such as Down's and cleidocranial dysostosis (OMS Reference [p314])."),
    ]),
    "exo_ch20_supernumerary_teeth_frequency": _fc([
        ("Mesiodens?", "Supernumerary tooth between or just posterior to the central incisors (OMS Reference [p312])."),
        ("Paramolar and distomolar?", "Buccal or palatal to molars; distal to third molars (OMS Reference [p312])."),
        ("Most accepted theory?", "Epithelial remnants of the dental lamina (OMS Reference [p312])."),
        ("Sex and site?", "Males 2:1; premaxilla 79.0-88.9% (OMS Reference [p312])."),
        ("Order of impacted supernumeraries?", "Mesiodens, upper central incisors, premolars, upper lateral incisors, fourth molars (OMS Reference [p312-p313])."),
        ("Incidence of impacted mandibular third molars and maxillary canines?", "17-32% and 3.58-8.80% (OMS Reference [p313])."),
    ]),
    "exo_ch20_indications_pericoronitis_risk_benefit": _fc([
        ("Define pericoronitis.", "Inflammation/infection of the gingiva (operculum) around the crown of a partially erupted tooth (OMS Reference [p314, p316])."),
        ("Pericoronitis by angulation?", "Vertical 23%, mesioangular 15%, distoangular 8%, horizontal 3% (OMS Reference [p316])."),
        ("Microbes?", "Peptostreptococcus, Fusobacterium, Bacteroides (Porphyromonas) (OMS Reference [p316])."),
        ("Pericoronitis treatment?", "Antibiotics, anti-inflammatory drugs, irrigation, chlorhexidine or hydrogen peroxide gargles; operculectomy or extraction of the impinging maxillary third molar; surgical removal if recurrent (OMS Reference [p316])."),
        ("When before sagittal split are lower third molars removed?", "At least 1 to 2 months before (OMS Reference [p315])."),
        ("Cyst and tumor chance?", "Cystic change 1-5%; tumors 0.1-0.2% from the follicle under 40 years (OMS Reference [p315])."),
        ("Major risks of intervention?", "Altered sensation, vital organ infection, mandibular or tuberosity fracture, litigation (OMS Reference [p316])."),
    ]),
    "exo_ch20_classification_impacted_teeth": _fc([
        ("Winter's angulations?", "Mesioangular, horizontal, vertical, distoangular, transverse, inverted (OMS Reference [p317])."),
        ("Winter depth positions?", "A at/above the occlusal line; B below the occlusal plane but above the cervical level; C below the cervical level of the second molar (OMS Reference [p318])."),
        ("Pell and Gregory classes?", "I sufficient space; II less than crown width; III totally embedded in the ramus (OMS Reference [p318])."),
        ("Quek angulation ranges?", "Vertical 10 to -10; mesioangular 11-79; horizontal 80-100; distoangular -11 to -79; others 111 to -80 degrees (OMS Reference [p319])."),
        ("SA and NSA?", "Sinus approximation: no or thin bone; no sinus approximation: 2 mm or more bone (OMS Reference [p319])."),
        ("Maxillary canine classes?", "I palatal, II labial, III both, IV between incisors and first premolar, V edentulous maxilla (OMS Reference [p319-p322])."),
        ("Modified AAOMS classes?", "Soft-tissue, partial bony, complete bony, complete bony with unusual complication (OMS Reference [p317])."),
    ]),
    "exo_ch20_radiology_difficulty_indices": _fc([
        ("Winter's three lines?", "White (occlusal plane), amber (bone level), red (perpendicular to the point of elevator application) (OMS Reference [p328])."),
        ("Red line rule?", "Over 5 mm is difficult; each extra millimeter makes removal three times more difficult (OMS Reference [p328])."),
        ("Difficulty index grades?", "7-10 very difficult; 5-7 moderately difficult; 3-4 minimally difficult (OMS Reference [p328])."),
        ("Which imaging shows the IAN exactly?", "CBCT (OMS Reference [p322])."),
        ("Signs of IAN risk?", "Darkening, narrowing, deflection of the root; loss of tram lines; hour-glass or diverted canal (OMS Reference [p324])."),
        ("WHARFE and Parant?", "WHARFE: MacGregor 1985; Parant: levels I forceps only to IV complex with root section (OMS Reference [p328-p329])."),
        ("Factors making removal easier?", "Large follicular sac, fused conical roots, young pliable bone (OMS Reference [p322, p326])."),
    ]),
    "exo_ch20_surgical_removal_technique": _fc([
        ("Who first described surgical access?", "John Tomes, 1849 (OMS Reference [p330])."),
        ("Why no lingual distal incision?", "The lingual nerve may lie at or above the crest in about 17% (OMS Reference [p330-p331])."),
        ("Burs and speed?", "No 7/8 round or 702/703 fissure carbide bur; 12,000-20,000 rpm with copious saline (OMS Reference [p332])."),
        ("Moore Gillbe collar?", "Buccal gutter in cancellous bone to the cervical level, distal aspect cleared, lingual plate not cut (OMS Reference [p333])."),
        ("Lingual split technique?", "Sir William Kelsey Fry 1933, popularized by Ward; saucerization reduces the blood clot (OMS Reference [p334])."),
        ("Sectioning rule?", "Bur one-half to three-fourths then elevator; top segment bigger than bottom; 1.5 mm fissure bur (OMS Reference [p335])."),
        ("Closure?", "3-0 black silk, interrupted, 7 days; distal suture first and watertight (OMS Reference [p336-p337])."),
        ("Most difficult impaction?", "Distoangular (OMS Reference [p336])."),
    ]),
    "exo_ch20_germectomy_coronectomy_complications": _fc([
        ("Germectomy?", "Removal of an unerupted wisdom tooth with under one-third root formation at 9-16 years; lateral trephination by Bowdler Henry (OMS Reference [p337])."),
        ("Coronectomy?", "Intentional partial odontectomy for lower third molars near the IAN, healthy patients 40 and above (OMS Reference [p338])."),
        ("Coronectomy technique?", "Bur at 45 degrees below the CEJ; roots reduced 2-4 mm below the cortical crest (OMS Reference [p338])."),
        ("Who proposed coronectomy?", "Ecuyer and Debien, 1984 (OMS Reference [p338])."),
        ("Special consent?", "New method, infection risk, root walkout needing removal with nerve injury risk (OMS Reference [p342])."),
        ("Root migration?", "14-81% in some studies; 3% migrate away from the IAN within 24 months (OMS Reference [p338, p342])."),
    ]),
})

EXO_PRESETS.update({
    "exo_ch20_impaction_definitions_etiology": {
        "title": "Impaction Etiology Explorer",
        "types": [
            {"name": "Definitions", "badge": "WHO, Durbeck, Archer", "hemodynamics": "Blocked eruption | Eruption potential lost",
             "summary": "Impaction (Latin impactus, wedged) means failure to erupt in normal position by the expected age because of a barrier (p311)."},
            {"name": "Theories", "badge": "Three theories", "hemodynamics": "Orthodontic | Phylogenic | Mendelian",
             "summary": "Durbeck orthodontic; Phylogenic (Nodine 1943) with disuse; Mendelian (small jaw, large teeth) (p313)."},
            {"name": "Local causes", "badge": "Archer 1975", "hemodynamics": "Space | Bone | Ankylosis",
             "summary": "Adjacent tooth, dense bone, crowding, supernumerary teeth, ankylosis, overretained primary teeth, cysts, tumors (p314)."},
            {"name": "Systemic causes", "badge": "Prenatal, postnatal, endocrine", "hemodynamics": "Syndromes | Rickets | Hypothyroidism",
             "summary": "Heredity, rickets, anemia, TB, syphilis, malnutrition, endocrine disorders and syndromes with multiple impacted teeth (p314)."},
        ],
    },
    "exo_ch20_supernumerary_teeth_frequency": {
        "title": "Supernumerary Teeth Explorer",
        "types": [
            {"name": "Mesiodens", "badge": "Premaxilla", "hemodynamics": "Between central incisors",
             "summary": "Most frequent impacted supernumerary; often between or just posterior to the central incisors (p312)."},
            {"name": "Paramolar and distomolar", "badge": "Molar region", "hemodynamics": "Buccal/palatal | Distal",
             "summary": "Paramolars erupt buccally or palatally to molars; distomolars lie distal to the third molars (p312)."},
            {"name": "Shapes", "badge": "Conical, tuberculate", "hemodynamics": "Peg | Barrel | Eumorphic",
             "summary": "Conical is peg shaped, tuberculate barrel shaped; eumorphic extra teeth are supplementary (p312)."},
            {"name": "Epidemiology", "badge": "0.1-3.8%", "hemodynamics": "Male 2:1 | Single 76-86%",
             "summary": "Prevalence 0.1-3.8% in permanent dentition; premaxilla 79.0-88.9% (p312)."},
        ],
    },
    "exo_ch20_indications_pericoronitis_risk_benefit": {
        "title": "Third Molar Removal and Pericoronitis Explorer",
        "types": [
            {"name": "Pericoronitis", "badge": "27-34%", "hemodynamics": "Operculum | Food entrapment",
             "summary": "Acute infection of the gingiva over a partially erupted third molar; Peptostreptococcus, Fusobacterium, Bacteroides (p316)."},
            {"name": "Indications", "badge": "Recurrent infection, caries, resorption", "hemodynamics": "5 mm pocket | Cyst 1-5%",
             "summary": "Pericoronitis, periodontal defect, caries 3-28%, resorption 7-24%, cysts and tumors, orthognathic and orthodontic planning (p314-p315)."},
            {"name": "Risks of intervention", "badge": "Transient, permanent, major", "hemodynamics": "Nerve | Alveolitis | Fracture",
             "summary": "Sensory alteration, alveolitis, trismus; periodontal, adjacent tooth and TMJ injury; major nerve, infection, fracture (p316)."},
            {"name": "Treatment ladder", "badge": "Medical then surgical", "hemodynamics": "Antibiotics | Operculectomy | Extraction",
             "summary": "Antibiotics, irrigation, gargles, operculectomy or maxillary third molar extraction, surgical removal if recurrent (p316)."},
        ],
    },
    "exo_ch20_classification_impacted_teeth": {
        "title": "Impaction Classification Explorer",
        "types": [
            {"name": "Winter", "badge": "1926", "hemodynamics": "Angulation | Depth A, B, C",
             "summary": "Six angulations (mesioangular, horizontal, vertical, distoangular, transverse, inverted) and depth positions A to C (p317-p318)."},
            {"name": "Pell and Gregory", "badge": "1933", "hemodynamics": "Class I, II, III",
             "summary": "Space between the ramus and the second molar: sufficient, less than crown width, absent (p318)."},
            {"name": "Quek", "badge": "2003", "hemodynamics": "Protractor degrees",
             "summary": "Vertical 10 to -10; mesioangular 11-79; horizontal 80-100; distoangular -11 to -79; others 111 to -80 (p319)."},
            {"name": "Canines and maxillary third molars", "badge": "Class I to V; SA/NSA", "hemodynamics": "Palatal | Labial | Sinus",
             "summary": "Maxillary canine Class I palatal to Class V edentulous; third molar sinus approximation versus 2 mm or more bone (p319-p322)."},
        ],
    },
    "exo_ch20_radiology_difficulty_indices": {
        "title": "Surgical Difficulty Explorer",
        "types": [
            {"name": "Winter's lines", "badge": "White, amber, red", "hemodynamics": "Red over 5 mm",
             "summary": "White occlusal plane, amber bone level, red perpendicular to the elevator point; over 5 mm difficult, each mm three times harder (p328)."},
            {"name": "Difficulty index", "badge": "3-4, 5-7, 7-10", "hemodynamics": "Angulation + depth + ramus",
             "summary": "Distoangular 4 + Level B 2 + Class II 2 = 8, very difficult (p328)."},
            {"name": "Scales", "badge": "Pell, WHARFE, Pederson, Parant, Malik", "hemodynamics": "1933 | 1985 | 1988 | 1974 | 2016",
             "summary": "Several scoring systems, each with limits; combine clinical and radiological data (p328-p330)."},
            {"name": "IAN signs", "badge": "Table 20.4", "hemodynamics": "Root | Canal changes",
             "summary": "Root darkening, narrowing, deflection; loss of tram lines; hour-glass and diverted canal (p324)."},
        ],
    },
    "exo_ch20_surgical_removal_technique": {
        "title": "Surgical Removal Technique Explorer",
        "types": [
            {"name": "Flap", "badge": "No 15 blade", "hemodynamics": "Anterior release | Sulcular | Distal release",
             "summary": "Distal incision over the external oblique ridge, never lingual; avoid very high extension (p330-p331)."},
            {"name": "Bone removal", "badge": "Bur or chisel", "hemodynamics": "Moore Gillbe collar | Lingual split",
             "summary": "No 7/8 round or 702/703 fissure bur with irrigation; buccal gutter; Fry's lingual split technique (p332-p334)."},
            {"name": "Sectioning", "badge": "Odontectomy", "hemodynamics": "Top segment larger",
             "summary": "Bur one-half to three-fourths then elevator; method differs by impaction type (p335-p336)."},
            {"name": "Closure", "badge": "3-0 black silk", "hemodynamics": "7 days | Distal suture first",
             "summary": "Interrupted sutures, watertight distal to the second molar, few sutures, papilla sutured for palatal canines (p336-p337)."},
        ],
    },
    "exo_ch20_germectomy_coronectomy_complications": {
        "title": "Germectomy, Coronectomy and Complications Explorer",
        "types": [
            {"name": "Germectomy", "badge": "9-16 years", "hemodynamics": "Under one-third root | S-shaped incision",
             "summary": "Bowdler Henry lateral trephination of the wisdom tooth crypt with a round bur (p337-p338)."},
            {"name": "Coronectomy", "badge": "Age 40 and above", "hemodynamics": "45 degrees | 2-4 mm below crest",
             "summary": "Crown removed, vital roots left to avoid IAN injury; Ecuyer and Debien 1984 (p338)."},
            {"name": "Intraoperative complications", "badge": "By stage", "hemodynamics": "Incision | Bone | Elevation | Debridement",
             "summary": "Vessel and nerve injury, bur breakage, fractures, tooth displacement, elevator breakage, TMJ dislocation (p342)."},
            {"name": "Postoperative complications", "badge": "Pain to fistula", "hemodynamics": "Trismus | Hypoesthesia | Fistula",
             "summary": "Pain, swelling, trismus, hypoesthesia, hemorrhage, infection, pocket, sinus tract, oroantral and oronasal fistula (p342)."},
        ],
    },
})

EXO_COMPARISONS.extend([
    {
        "id": "comp_pell_gregory_classes",
        "title": "Pell and Gregory Class I versus II versus III",
        "table": [
            ["Space between ramus and second molar", "Sufficient", "Less than crown width", "Absolute lack"],
            ["Third molar", "Crown accommodated", "Distal crown covered by ramus bone", "Totally embedded in ramus"],
        ],
    },
    {
        "id": "comp_germectomy_coronectomy",
        "title": "Germectomy versus Coronectomy",
        "table": [
            ["Aim", "Early removal of the tooth germ", "Avoid IAN injury"],
            ["Stage", "Under one-third root, 9-16 years", "Healthy impacted molar, 40 years and above"],
            ["Procedure", "S-shaped incision, trephine crypt", "Crown cut at 45 degrees, roots left 2-4 mm below crest"],
        ],
    },
])

EXO_CHEAT_KEY_POINTS.append(
    "Impacted teeth (Ch 20): WHO definition, Winter and Pell and Gregory classes, Winter's lines (red over 5 mm), index 7-10/5-7/3-4, coronectomy at 45 degrees (OMS Reference, p311-p342)."
)

EXO_CHEAT_SECTIONS["ch20"] = {
    "title": "Impacted Teeth (Ch 20): Classifications, Indices, Technique & Coronectomy",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Impaction origin | Latin **impactus** (wedged) `[p311]` |
| Third molar impaction | **16.7% to 68.6%** (Queck 2003) `[p311]` |
| Eruption of mandibular third molar | **17 to 25 years** `[p313]` |
| Dodson 2012 | 12% / 0.6% / **51%** / 37% `[p314]` |
| Pericoronitis | **27-34%** of patients; vertical 23%, mesioangular 15%, distoangular 8%, horizontal 3% `[p314, p316]` |
| Winter angulations | Mesioangular, horizontal, vertical, distoangular, transverse, inverted `[p317]` |
| Winter depth | **A** at/above occlusal line; **B** below plane above cervical; **C** below cervical `[p318]` |
| Pell and Gregory | **I** sufficient space; **II** less than crown width; **III** in ramus `[p318]` |
| Quek angles | Vertical **10 to -10**; mesioangular **11-79**; horizontal **80-100**; distoangular **-11 to -79** `[p319]` |
| Maxillary third molar | **SA** no/thin bone; **NSA** 2 mm or more bone `[p319]` |
| Winter's lines | **White** occlusal plane; **amber** bone level; **red** to elevator point; over **5 mm** difficult `[p328]` |
| Difficulty index | **7-10** very; **5-7** moderate; **3-4** minimal `[p328]` |
| Painting solutions | Povidone-iodine **5%** skin, **1%** mucosa; chlorhexidine **7.5%** skin, **0.2%** rinse `[p330]` |
| Flap blade | **No 15** `[p330]` |
| Lingual nerve | Above crest in about **17%**; normally **2 mm** below crest, **0.5 mm** lingual `[p330-p331]` |
| Bur and speed | No 7/8 round or **702/703** fissure; **12,000-20,000 rpm** `[p332]` |
| Lingual split | **Kelsey Fry 1933**, popularized by Ward `[p334]` |
| Sectioning | **1/2 to 3/4** with the bur; fissure bur **1.5 mm**, head at least **7 mm** `[p335]` |
| Closure | **3-0 black silk**, **7 days**; needle 21 or 22 mm half circle `[p336]` |
| Germectomy | Under **one-third** root, **9-16 years**, Bowdler Henry `[p337]` |
| Coronectomy | **45 degrees** below CEJ; roots **2-4 mm** below crest; age **40+**; Ecuyer and Debien **1984** `[p338]` |
| Difficult extractions in studies | **4.1 to 44.5%** `[p327]` |""",
}


# ================================================================ Chapter 21 (surgical endodontics)
def _svg_endo_indications():
    body = _t(14, 18, "Surgical endodontics: indications and contraindications (OMS Reference p343)", 11, "#0f172a", weight="bold")
    body += _b(230, 28, 180, 30, ["Surgical endodontics"], _SLT)
    heads = [(14, "Failed nonsurgical treatment", _AMB), (224, "Biopsy", _BLU), (434, "Corrective surgery", _GRN)]
    for x, h, pal in heads:
        body += _line(320, 58, x + 96, 78)
        body += _b(x, 78, 190, 26, [h], pal, 9.5)
    L = [["Irretrievable filling or post", "Apical anomaly, open apex,", "resorption", "Instrument fragment, ledge,", "perforation", "Overfilling, sealer beyond apex", "Apical third fracture"],
         ["Periapical granuloma / cyst", "Draining sinus not responding", "to RCT", "Patient not available", "for follow-up"],
         ["Root resorptive defects,", "root caries", "Root resection", "Hemisection / bicuspidization", "Teeth with ceramic crowns"]]
    for (x, h, pal), items in zip(heads, L):
        for j, s in enumerate(items):
            body += _t(x + 4, 120 + j * 12, s, 8.5)
    body += _b(14, 214, 612, 40, ["Contraindications", "Leukemia, uncontrolled diabetes, anemia, thyrotoxicosis; non-restorable tooth; deep pockets with grade III mobility; uncorrectable traumatic occlusion; short root; unresponsive acute infection; roots near mental nerve, IAN or sinus"], _RED, 8.5)
    return _svg(640, 266, body, 640)


def _svg_apico():
    body = _t(14, 18, "Apicoectomy and retrograde filling (OMS Reference p344-p346)", 11, "#0f172a", weight="bold")
    labels = ["A. Semilunar incision", "B. Flap reflected", "C. Bur window", "D. Apex exposed", "E. Root tip cut (bevel 0-10 deg)", "F. Curettage", "G. Retrograde cavity", "H. Suturing"]
    for i, lb in enumerate(labels):
        col, row = i % 4, i // 4
        x = 12 + col * 156
        y = 28 + row * 100
        body += f'<rect x="{x}" y="{y}" width="146" height="84" rx="6" fill="#fff" stroke="#cbd5e1"/>'
        body += f'<rect x="{x+14}" y="{y+10}" width="118" height="20" fill="#fde68a" stroke="#b45309"/>'
        body += f'<path d="M{x+56},{y+10} L{x+60},{y+54} L{x+72},{y+54} L{x+76},{y+10}" fill="#fff" stroke="#475569" stroke-width="1.5"/>'
        if i == 0:
            body += f'<path d="M{x+30},{y+40} Q{x+73},{y+66} {x+116},{y+40}" fill="none" stroke="#b91c1c" stroke-width="2"/>'
        elif i == 1:
            body += f'<path d="M{x+30},{y+40} Q{x+73},{y+66} {x+116},{y+40}" fill="none" stroke="#b91c1c" stroke-width="2"/>'
            body += f'<path d="M{x+36},{y+42} L{x+112},{y+42} L{x+100},{y+70}" fill="#fecaca" stroke="#b91c1c"/>'
        elif i == 2:
            body += f'<circle cx="{x+54}" cy="{y+58}" r="3" fill="#475569"/><circle cx="{x+66}" cy="{y+62}" r="3" fill="#475569"/><circle cx="{x+78}" cy="{y+58}" r="3" fill="#475569"/>'
        elif i == 3:
            body += f'<rect x="{x+50}" y="{y+50}" width="32" height="22" fill="#e2e8f0" stroke="#475569" stroke-dasharray="3,2"/>'
        elif i == 4:
            body += f'<line x1="{x+50}" y1="{y+50}" x2="{x+84}" y2="{y+46}" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,3"/>'
        elif i == 5:
            body += f'<rect x="{x+48}" y="{y+52}" width="36" height="20" fill="#fde68a" stroke="#475569" stroke-dasharray="3,2"/>'
        elif i == 6:
            body += f'<rect x="{x+60}" y="{y+46}" width="12" height="9" fill="#475569"/>'
        else:
            body += f'<line x1="{x+30}" y1="{y+40}" x2="{x+116}" y2="{y+40}" stroke="#b91c1c" stroke-width="2"/>'
        body += _t(x + 73, y + 80, lb, 8, "#334155", "middle")
    body += _t(14, 236, "Root tip cut 30-45 deg from perpendicular (current concept: bevel horizontal, at most 10 deg). Aim of root end filling: apical seal.", 8.5)
    return _svg(640, 246, body, 640)


EXO_SCHEMATICS.update({
    "exo_ch21_surgical_endodontics_indications_contraindications": _svg_endo_indications(),
    "exo_ch21_apicoectomy_technique_retrograde_filling": _svg_apico(),
})

EXO_FLASHCARDS.update({
    "exo_ch21_surgical_endodontics_indications_contraindications": _fc([
        ("Define surgical endodontics.", "Removal of pathologic tissues, other than the contents of the root canal, to retain a tooth with pulpal/periapical involvement (OMS Reference [p343])."),
        ("Synonyms?", "Apicoectomy, apical surgery, endodontic surgery, root resection, root amputation, periradicular surgery (OMS Reference [p343])."),
        ("Objective?", "A proper seal between the periodontium and the root canal foramina (OMS Reference [p343])."),
        ("Indication groups?", "Failed nonsurgical treatment, biopsy, corrective surgery (OMS Reference [p343])."),
        ("Contraindications?", "Leukemia, uncontrolled diabetes, anemia, thyrotoxicosis; non-restorable tooth; deep pockets with grade III mobility; uncorrectable occlusion; short root; unresponsive acute infection; roots near nerves or sinus (OMS Reference [p343])."),
        ("Three accepted procedures?", "Immediate apicoectomy after root filling; apicoectomy after an earlier root filling; redo faulty filling then root amputation and curettage (OMS Reference [p343])."),
    ]),
    "exo_ch21_apicoectomy_technique_retrograde_filling": _fc([
        ("Root tip sectioning angle?", "30-45 degrees from the perpendicular to the long axis facing buccally; current concept horizontal or at most 10 degrees (OMS Reference [p345])."),
        ("Ochsenbein-Luebke flap?", "Submarginal envelope flap with a scalloped incision below the attached gingiva and one or two releasing incisions; for esthetic margins; contraindicated in periodontal breakdown, large lesion, short root (OMS Reference [p345])."),
        ("Bony window technique?", "Round bur holes joined with a tapered fissure bur, avoiding adjoining roots (OMS Reference [p345])."),
        ("Retropreparation?", "Ultrasonic tip; gutta-percha at the base recondensed with a 0.5 mm microplugger (OMS Reference [p345])."),
        ("Aim of root end filling?", "Apical seal inhibiting leakage of residual irritants (OMS Reference [p345])."),
        ("Retrograde materials?", "Gutta-percha, amalgam, gold foil, titanium screws, GIC, ZOE, Cavit, composite, polycarboxylate, silver points, MTA (OMS Reference [p345])."),
        ("Bleeding control?", "Adrenaline pack 1:1,000, pressure pack or Gelfoam (OMS Reference [p346])."),
        ("Postoperative complications?", "Abscess, fenestration, sinus tract, increased tooth mobility (OMS Reference [p346])."),
    ]),
})

EXO_PRESETS.update({
    "exo_ch21_surgical_endodontics_indications_contraindications": {
        "title": "Surgical Endodontics Explorer",
        "types": [
            {"name": "Definition and objective", "badge": "Apical seal", "hemodynamics": "Pathologic tissue removal | Retain the tooth",
             "summary": "Removal of pathologic tissues other than the canal contents to retain a tooth; objective is a proper seal between periodontium and root canal foramina (p343)."},
            {"name": "Failed nonsurgical treatment", "badge": "Indication", "hemodynamics": "Filling or post | Anomaly | Procedural error",
             "summary": "Irretrievable filling or post, apical anomalies, instrument fragmentation, ledging, perforation, overfilling, apical third fracture (p343)."},
            {"name": "Biopsy and corrective surgery", "badge": "Indication", "hemodynamics": "Cyst | Sinus tract | Hemisection",
             "summary": "Granuloma or cyst, draining sinus unresponsive to RCT, root resorption, root resection, hemisection/bicuspidization, ceramic crowns (p343)."},
            {"name": "Contraindications", "badge": "Seven", "hemodynamics": "Systemic | Periodontal | Anatomical",
             "summary": "Systemic disease, non-restorable tooth, grade III mobility, uncorrectable occlusion, short root, unresponsive acute infection, roots near nerves or sinus (p343)."},
        ],
    },
    "exo_ch21_apicoectomy_technique_retrograde_filling": {
        "title": "Apicoectomy Explorer",
        "types": [
            {"name": "Flaps", "badge": "Semilunar, submarginal", "hemodynamics": "Ochsenbein-Luebke | Envelope",
             "summary": "Envelope flap extended one tooth on either side; Ochsenbein-Luebke scalloped submarginal incision for esthetic margins (p345)."},
            {"name": "Bony window and resection", "badge": "30-45 degrees", "hemodynamics": "Round bur holes | Fissure bur | Bevel 0-10",
             "summary": "Window over the apex; root tip cut at 30-45 degrees, current concept horizontal or at most 10 degrees (p345)."},
            {"name": "Retropreparation", "badge": "Ultrasonic tip", "hemodynamics": "0.5 mm microplugger | Apical seal",
             "summary": "Ultrasonic retropreparation, gutta-percha recondensed, root end filling to seal the apex (p345)."},
            {"name": "Complications", "badge": "Intra and post", "hemodynamics": "Bleeding | Sinus | Abscess",
             "summary": "Bleeding, neighboring root damage, sinus or canal entry; abscess, fenestration, sinus tract, tooth mobility (p346)."},
        ],
    },
})

EXO_COMPARISONS.append({
    "id": "comp_semilunar_ochsenbein_luebke",
    "title": "Semilunar versus Ochsenbein-Luebke Flap",
    "table": [
        ["Incision", "Curved, away from the margin", "Scalloped, below the attached gingiva, one or two releases"],
        ["Indication", "Periapical surgery", "Esthetic gingival margin (maxillary teeth with crowns)"],
        ["Contraindication", "Often lies on the bony defect", "Periodontal breakdown, large lesion, short root"],
    ],
})

EXO_CHEAT_KEY_POINTS.append(
    "Surgical endodontics (Ch 21): apicoectomy objective is an apical seal; root tip cut at 30-45 degrees (current bevel 0-10); Ochsenbein-Luebke flap; adrenaline pack 1:1,000 (OMS Reference, p343-p346)."
)

EXO_CHEAT_SECTIONS["ch21"] = {
    "title": "Surgical Endodontics (Ch 21): Indications, Flaps & Apicoectomy",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Surgical endodontics | Removal of pathologic tissues other than canal contents to retain a tooth `[p343]` |
| Synonyms | Apicoectomy, apical surgery, endodontic surgery, root resection, root amputation, periradicular surgery `[p343]` |
| Objective | Proper seal between periodontium and root canal foramina `[p343]` |
| Indication groups | Failed nonsurgical treatment; biopsy; corrective surgery `[p343]` |
| Anesthesia | **Infiltration** `[p345]` |
| Ochsenbein-Luebke flap | **Scalloped submarginal** incision below attached gingiva, 1-2 releases; esthetics; not with periodontal breakdown, large lesion, short root `[p345]` |
| Bony window | Round bur holes joined with tapered fissure bur `[p345]` |
| Root tip cut | **30-45 degrees** from perpendicular facing buccal; current concept **horizontal or max 10 degrees** `[p345]` |
| Retropreparation | **Ultrasonic tip**; **0.5 mm** microplugger for gutta-percha `[p345]` |
| Periapical bone defect | **Hydroxylapatite** packing `[p345]` |
| Bleeding | **Adrenaline pack 1:1,000**, pressure pack, Gelfoam `[p346]` |
| Postoperative complications | Abscess, fenestration, sinus tract, increased mobility `[p346]` |""",
}
