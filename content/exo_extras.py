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
