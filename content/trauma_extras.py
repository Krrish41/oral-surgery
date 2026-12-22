# -*- coding: utf-8 -*-
"""
Support data for Section 7 (Maxillofacial Trauma): original inline SVG schematics,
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
        f'<defs><marker id="trArr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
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
    m = ' marker-end="url(#trArr)"' if arrow else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.5"{d}{m}/>'


_AMB = ("#fef3c7", "#b45309")
_RED = ("#fee2e2", "#b91c1c")
_BLU = ("#e0f2fe", "#0369a1")
_GRN = ("#dcfce7", "#15803d")
_SLT = ("#e2e8f0", "#475569")


def _b(x, y, w, h, lines, pal=_AMB, size=10):
    return _box(x, y, w, h, lines, pal[0], pal[1], size)


def _fc(pairs):
    return [{"q": q, "a": a} for q, a in pairs]


TRAUMA_SCHEMATICS = {}
TRAUMA_FLASHCARDS = {}
TRAUMA_PRESETS = {}
TRAUMA_COMPARISONS = []
TRAUMA_CHEAT_KEY_POINTS = []
TRAUMA_CHEAT_SECTIONS = {}


# ================================================================ Chapter 29
def _svg_priorities():
    body = _t(14, 18, "Priorities in the injured patient (OMS Reference p505-p508)", 11, "#0f172a", weight="bold")
    body += _b(14, 30, 190, 36, ["Immediate general evaluation", "then systemic evaluation"], _SLT, 9.5)
    body += _line(204, 48, 236, 48)
    body += _b(236, 30, 190, 36, ["Set priorities", "do not rush, do not delay"], _SLT, 9.5)
    body += _line(426, 48, 458, 48)
    body += _b(458, 30, 168, 36, ["Soft tissue repair 6-8 h", "fracture fixation first"], _GRN, 9.5)
    ladder = [("A", "Airway patency", _RED), ("B", "Bleeding control", _AMB), ("C", "Consciousness and circulation", _BLU), ("D", "Otherwise death follows", _SLT)]
    for i, (k, v, pal) in enumerate(ladder):
        body += _b(14, 84 + i * 40, 250, 32, [k + ": " + v], pal, 10)
    body += _b(300, 84, 326, 32, ["Three principles of treatment"], _GRN, 10)
    for j, s in enumerate(["1 Preservation of life", "2 Maintenance of function", "3 Restoration of appearance (esthetics)"]):
        body += _t(316, 138 + j * 15, s, 9.5)
    body += _b(300, 190, 326, 54, ["Nasal packing (adrenaline 1:1,000 gauze)", "catheter through nostril to mouth > pack tied to oral end", "> pulled up into the nose > pack in situ"], _AMB, 8.5)
    return _svg(640, 256, body, 640)


def _svg_airway():
    body = _t(14, 18, "Airway obstruction and its relief (OMS Reference p506-p508)", 11, "#0f172a", weight="bold")
    body += f'<ellipse cx="110" cy="130" rx="86" ry="70" fill="#fff" stroke="#475569" stroke-width="1.5"/>'
    body += f'<path d="M60,150 Q110,196 160,150" fill="#fecaca" stroke="#b91c1c"/>'
    body += _t(110, 214, "Head, lateral view (schematic)", 8.5, "#334155", "middle")
    body += _t(110, 100, "Soft palate pushed back", 8.5, "#b91c1c", "middle")
    body += _t(110, 176, "Tongue falls back", 8.5, "#b91c1c", "middle")
    rows = [("Blood, vomit, saliva, teeth, dentures", "Position, toilet, suction", _AMB),
            ("Bilateral parasymphysis fracture", "Tongue suture or towel clip; wire teeth", _BLU),
            ("Retroposed fractured maxilla", "Disimpaction; nasopharyngeal tubes", _GRN),
            ("Edema, bleeding, CNS or lung failure", "Tracheostomy; 12-G or 14-G needle", _RED)]
    for i, (c, r, pal) in enumerate(rows):
        y = 34 + i * 50
        body += _b(230, y, 190, 40, [c], pal, 8.5)
        body += _line(420, y + 20, 450, y + 20)
        body += _b(450, y, 176, 40, [r], pal, 8.5)
    body += _t(230, 244, "Signs: restlessness, tachypnea, stridor, retraction, cyanosis", 8.5)
    return _svg(640, 254, body, 640)


def _svg_wounds():
    body = _t(14, 18, "Soft tissue wounds and the repair pathway (OMS Reference p509-p512)", 11, "#0f172a", weight="bold")
    items = [("Abrasion", "saline, brush, ointment", _AMB), ("Contusion", "ice pack, find fracture", _BLU), ("Hematoma", "drain if persistent", _BLU), ("Lacerated", "layered closure", _AMB),
             ("Incised", "primary closure", _GRN), ("Punctured", "X-ray, deceptive", _RED), ("Crushed", "devitalised, shattered", _RED), ("Gunshot", "penetrating, perforating, avulsive", _RED)]
    for i, (n, d, pal) in enumerate(items):
        x = 12 + (i % 4) * 156
        y = 30 + (i // 4) * 58
        body += _b(x, y, 146, 48, [n, d], pal, 8.5)
    steps = ["Clean", "Foreign bodies", "Debride", "Hemostasis", "Layered closure", "Dressing", "Infection and pain", "Follow-up"]
    for i, s in enumerate(steps):
        x = 12 + i * 78
        body += _b(x, 160, 70, 34, [s], _SLT, 8)
        if i < len(steps) - 1:
            body += _line(x + 70, 177, x + 78, 177)
    body += _t(14, 218, "Drain out 2-4 days; dressing change 48 h; sutures out day 5-7; tetanus toxoid 1 mL booster or antitoxin 1,500 units weekly x 3", 8.5)
    return _svg(640, 230, body, 640)


TRAUMA_SCHEMATICS.update({
    "trauma_ch29_general_care_principles_abc": _svg_priorities(),
    "trauma_ch29_airway_maintenance_tracheostomy": _svg_airway(),
    "trauma_ch29_soft_tissue_injuries_wound_management": _svg_wounds(),
})

TRAUMA_FLASHCARDS.update({
    "trauma_ch29_general_care_principles_abc": _fc([
        ("Three basic principles of treatment?", "Preservation of life, maintenance of function, restoration of appearance (esthetics) (OMS Reference [p505])."),
        ("ABCD?", "Airway patency, Bleeding control, Consciousness restoration and circulation maintenance; otherwise Death will follow (OMS Reference [p506])."),
        ("Time for soft tissue treatment?", "Within 6-8 hours or sooner; fracture reduction and fixation first (OMS Reference [p505])."),
        ("Early fatality causes?", "Hemorrhage, shock, spinal cord injury, cardiac arrest, airway obstruction (OMS Reference [p505])."),
        ("Nasal bleeding?", "Ribbon gauze soaked in 1:1,000 adrenaline; postnasal and anterior packing if needed (OMS Reference [p508])."),
        ("Shock management?", "Venipuncture or cut down, cross matching, IV fluids, blood transfusion, monitor pulse, respiration, BP (OMS Reference [p508])."),
    ]),
    "trauma_ch29_airway_maintenance_tracheostomy": _fc([
        ("Airway depends on?", "No mechanical barrier, laryngeal reflex, adequate ventilation, integrity of the respiratory center (OMS Reference [p506])."),
        ("Causes of obstruction?", "Inhaled blood, vomit, saliva, teeth, dentures; tongue fall in bilateral parasymphysis fracture; soft palate after maxillary retroposition (OMS Reference [p506])."),
        ("Disimpaction of the maxilla?", "Index and middle finger behind the soft palate, thumb on incisor alveolus, counter pressure on forehead, strong anterior and downward traction, then nasopharyngeal tubes (OMS Reference [p507])."),
        ("Tongue control?", "Tongue suture or towel clip to the shirt collar (OMS Reference [p507])."),
        ("Tracheostomy indications?", "No tongue control, gross middle third retroposition, pharyngeal or glottic edema, uncontrollable bleeding, respiratory inadequacy (OMS Reference [p507])."),
        ("Emergency oxygen?", "12-G or 14-G needle into the tracheal lumen for a short time (OMS Reference [p507-p508])."),
    ]),
    "trauma_ch29_soft_tissue_injuries_wound_management": _fc([
        ("Repair within?", "6-8 hours; safe primary repair even after 1 or 2 days (OMS Reference [p508-p509])."),
        ("Never shave?", "The eyebrows (OMS Reference [p509])."),
        ("Gunshot subtypes?", "Penetrating, perforating, avulsive (OMS Reference [p511])."),
        ("High velocity bullet wound?", "Small entry, large ragged exit; bone and teeth as secondary missiles (OMS Reference [p512])."),
        ("Drain, dressing, sutures?", "Drain out 2-4 days, dressing 48 h, sutures 5th to 7th day (OMS Reference [p512])."),
        ("Tetanus?", "Booster 1 mL toxoid; antitoxin 1,500 units weekly until three doses (OMS Reference [p512])."),
    ]),
})

TRAUMA_PRESETS.update({
    "trauma_ch29_general_care_principles_abc": {
        "title": "General Care and Priorities Explorer",
        "types": [
            {"name": "Principles", "badge": "Three", "hemodynamics": "Life | Function | Appearance",
             "summary": "Preservation of life, maintenance of function, restoration of esthetics; assess promptly, treat life threats first, involve specialities (p505)."},
            {"name": "ABCD", "badge": "Life support", "hemodynamics": "Airway | Bleeding | Circulation",
             "summary": "A airway patency, B bleeding control, C consciousness and circulation, otherwise D death (p506)."},
            {"name": "Bleeding and nasal packing", "badge": "B", "hemodynamics": "Compression | Clamp | Adrenaline 1:1,000",
             "summary": "Digital compression, dressings, clamp or ligate vessels, pack deep wounds; nasal ribbon gauze with 1:1,000 adrenaline (p508)."},
            {"name": "Shock and supportive care", "badge": "C", "hemodynamics": "IV fluids | Blood | Antibiotics",
             "summary": "Venipuncture, cross match, IV fluids, transfusion, monitor vitals, IV antibiotics and analgesics, tetanus cover, nutrition (p508)."},
        ],
    },
    "trauma_ch29_airway_maintenance_tracheostomy": {
        "title": "Airway Maintenance Explorer",
        "types": [
            {"name": "Causes of obstruction", "badge": "Three", "hemodynamics": "Inhalation | Tongue | Soft palate",
             "summary": "Inhaled debris, tongue fall after bilateral parasymphysis fracture, soft palate against oropharynx after maxillary retroposition (p506)."},
            {"name": "Signs of distress", "badge": "Clinical", "hemodynamics": "Stridor | Retraction | Cyanosis",
             "summary": "Restlessness, tachypnea, nasal alae fluttering, stridor, intercostal and suprasternal retraction, progressive cyanosis (p506)."},
            {"name": "Nonsurgical measures", "badge": "First line", "hemodynamics": "Position | Suction | Disimpaction",
             "summary": "Positioning, toilet, suction, tongue traction, disimpaction, mandibular wiring, airways, intubation (p507)."},
            {"name": "Tracheostomy", "badge": "Surgical", "hemodynamics": "Five indications | 12-G needle",
             "summary": "Lack of tongue control, middle third retroposition, edema, uncontrollable bleeding, respiratory inadequacy; 12-G or 14-G needle in dire emergency (p507-p508)."},
        ],
    },
    "trauma_ch29_soft_tissue_injuries_wound_management": {
        "title": "Soft Tissue Injury Explorer",
        "types": [
            {"name": "Wound cleansing", "badge": "Prerequisite", "hemodynamics": "Betadine | Saline | No eyebrow shaving",
             "summary": "Betadine gauze, warm saline, dilute cetavlon or peroxide, foreign body removal, saline irrigation, conservative debridement (p509)."},
            {"name": "Abrasion, contusion, hematoma", "badge": "Closed or superficial", "hemodynamics": "Brush | Ice | Drain",
             "summary": "Saline and ointment; ice pack and search for fracture; hematoma usually reabsorbed, drained if persistent (p509-p510)."},
            {"name": "Lacerated, incised, punctured, crushed", "badge": "Open", "hemodynamics": "Layered | Primary | X-ray",
             "summary": "Layered closure of lacerations, primary closure of incised wounds, X-ray of deceptive punctures, contaminated crush wounds (p510-p511)."},
            {"name": "Gunshot", "badge": "Three types", "hemodynamics": "Penetrating | Perforating | Avulsive",
             "summary": "High velocity: small entry, large ragged exit; low velocity: distortion and comminution (p511-p512)."},
        ],
    },
})

TRAUMA_COMPARISONS.append({
    "id": "comp_high_low_velocity_projectile",
    "title": "High Velocity versus Low Velocity Projectile Wounds",
    "table": [
        ["Wound", "Small entry, large ragged exit", "Distortion on resistance, comminution"],
        ["Secondary effect", "Teeth and bone fragments act as secondary missiles", "Crushing around the track; devitalised muscle is a nidus for infection"],
    ],
})

TRAUMA_CHEAT_KEY_POINTS.extend([
    "Maxillofacial trauma (Ch 29): three principles (life, function, appearance); ABCD; soft tissue repair within 6-8 hours; nasal pack with adrenaline 1:1,000 (OMS Reference, p505-p508).",
    "Airway (Ch 29): maxillary disimpaction, tongue suture or towel clip, tracheostomy indications, 12-G or 14-G needle in emergency (p506-p508).",
])

TRAUMA_CHEAT_SECTIONS["ch29"] = {
    "title": "Maxillofacial Trauma Principles (Ch 29): Numbers and Rules",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Treatment principles | Preservation of life; maintenance of function; restoration of appearance `[p505]` |
| ABCD | Airway; Bleeding; Consciousness and circulation; Death `[p506]` |
| Soft tissue timing | **6-8 hours**; safe primary repair even after **1 or 2 days** `[p505, p509]` |
| Nasal bleeding | Ribbon gauze soaked in **1:1,000 adrenaline** `[p508]` |
| Emergency oxygen | **12-G or 14-G** needle into the tracheal lumen `[p507-p508]` |
| Drain removal | **2-4 days** `[p512]` |
| Dressing change | **48 hours** `[p512]` |
| Suture removal | **5th to 7th day** `[p512]` |
| Tetanus | Booster **1 mL** toxoid; antitoxin **1,500 units** weekly until 3 doses `[p512]` |
| Hb for cyanosis | May be present with Hb **less than 5 g** `[p506]` |""",
}


# ================================================================ Chapter 30
def _svg_facial_thirds():
    body = _t(14, 18, "Facial thirds, causes of injury and the Glasgow coma scale (OMS Reference p513-p514)", 11, "#0f172a", weight="bold")
    body += '<ellipse cx="90" cy="130" rx="60" ry="90" fill="#fff" stroke="#475569" stroke-width="1.5"/>'
    body += '<line x1="30" y1="88" x2="150" y2="88" stroke="#b45309" stroke-dasharray="4,3"/><line x1="30" y1="150" x2="150" y2="150" stroke="#b45309" stroke-dasharray="4,3"/>'
    body += _t(90, 72, "Upper third: frontal bone", 8.5, "#334155", "middle") + _t(90, 122, "Middle third", 8.5, "#334155", "middle") + _t(90, 190, "Lower third: mandible", 8.5, "#334155", "middle")
    body += _b(190, 30, 200, 54, ["Direct violence", "fights, blows, fall, RTA, occupation,", "iatrogenic"], _AMB, 8.5)
    body += _b(190, 94, 200, 54, ["Indirect violence", "fall from height, counter coup,", "muscle contraction (coronoid)"], _BLU, 8.5)
    body += _b(190, 158, 200, 54, ["Predisposing", "cysts, osteomyelitis, tumors, third molars,", "systemic bone disease"], _SLT, 8.5)
    body += _b(410, 30, 216, 40, ["Glasgow coma scale", "E 4-1   M 6-1   V 5-1"], _RED, 9)
    for j, s in enumerate(["E: spontaneous, voice, pain, none", "M: obeys, localizes, withdraws, flexor,", "extensor, none", "V: oriented, confused, words, sounds, none"]):
        body += _t(412, 92 + j * 15, s, 8.5)
    return _svg(640, 236, body, 640)


def _svg_exam_sequence():
    body = _t(14, 18, "Examination sequence and CSF detection (OMS Reference p514-p517)", 11, "#0f172a", weight="bold")
    steps = ["History (who, when, where, how, AMPLE)", "Extraoral inspection", "Extraoral palpation", "Intraoral inspection and palpation", "Radiographs (OPG, occipitomental, Towne)"]
    for i, s in enumerate(steps):
        y = 30 + i * 44
        body += _b(14, y, 300, 34, [s], _GRN if i % 2 == 0 else _BLU, 9)
        if i < len(steps) - 1:
            body += _line(164, y + 34, 164, y + 44)
    body += _b(350, 30, 276, 30, ["CSF rhinorrhea (LeFort II, III)"], _RED, 10)
    for j, s in enumerate(["Ring (halo) and tram line pattern", "Does not stiffen a handkerchief", "Salty taste; Dextrostix glucose positive", "Sugar without mucin", "Semirecumbent, no nose blowing", "Antibiotics 48 h after the leak stops (not penicillin)"]):
        body += _t(356, 82 + j * 18, s, 9)
    return _svg(640, 250, body, 640)


def _svg_fracture_treatment():
    body = _t(14, 18, "Principles of fracture treatment (OMS Reference p518-p520)", 11, "#0f172a", weight="bold")
    body += _b(14, 30, 120, 34, ["Reduction"], _AMB, 10) + _b(260, 30, 120, 34, ["Fixation"], _BLU, 10) + _b(506, 30, 120, 34, ["Immobilization"], _GRN, 10)
    body += _line(134, 47, 260, 47) + _line(380, 47, 506, 47)
    body += _b(14, 80, 120, 40, ["Closed", "manipulation or traction"], _AMB, 8.5) + _b(14, 130, 120, 40, ["Open", "visualization"], _AMB, 8.5)
    body += _b(260, 80, 120, 40, ["Direct", "external, internal"], _BLU, 8.5) + _b(260, 130, 120, 40, ["Indirect", "arch bars, IML, splint"], _BLU, 8.5)
    body += _b(506, 80, 120, 70, ["Maxilla 3-4 weeks", "Mandible 4-6 weeks", "Condyle 2-3 weeks"], _GRN, 8.5)
    body += _t(14, 196, "Traction: observe 12-24 h; if occlusion is not satisfactory at 48 h, open reduction. Occlusion guides reduction.", 8.5)
    return _svg(640, 210, body, 640)


def _svg_wiring():
    body = _t(14, 18, "Dental wiring techniques and the Erich arch bar (OMS Reference p521-p525)", 11, "#0f172a", weight="bold")
    items = [("Essig", "40 cm; 3 teeth from fracture", _AMB), ("Gilmer", "20 cm; direct IMF", _BLU), ("Risdon", "25 cm; second molars", _GRN), ("Ivy eyelet", "loop twisted thrice", _AMB), ("Stout", "4 quadrants; solder wire", _BLU)]
    for i, (n, d, pal) in enumerate(items):
        x = 12 + i * 125
        body += _b(x, 30, 118, 44, [n, d], pal, 8.5)
        for k in range(5):
            body += f'<rect x="{x+12+k*20}" y="86" width="14" height="22" rx="3" fill="#fff" stroke="#475569"/>'
        body += f'<path d="M{x+10},96 Q{x+59},{108+ (i%2)*6} {x+112},96" fill="none" stroke="#b91c1c" stroke-width="1.6"/>'
    body += _t(14, 134, "All 26-G stainless steel wire, cut on a bevel, prestretched about 10%", 8.5)
    body += _b(14, 146, 300, 50, ["Erich arch bar", "hooks up on the maxilla, down on the mandible", "26-G ligature twisted clockwise"], _SLT, 8.5)
    body += _b(330, 146, 296, 50, ["Advantages", "thin wire, stable with missing teeth, flat hooks,", "can be divided in displaced body fractures"], _GRN, 8.5)
    return _svg(640, 210, body, 640)


def _svg_gunning():
    body = _t(14, 18, "Gunning splint and its wiring (OMS Reference p526-p528)", 11, "#0f172a", weight="bold")
    body += f'<path d="M60,70 Q160,20 260,70" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>'
    body += f'<path d="M60,150 Q160,200 260,150" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>'
    body += _t(160, 54, "Upper splint: peralveolar wires (canine grooves)", 8.5, "#0f172a", "middle")
    body += _t(160, 196, "Lower splint: circumferential wires (canine grooves)", 8.5, "#0f172a", "middle")
    body += f'<rect x="60" y="86" width="40" height="46" fill="#fef3c7" stroke="#b45309"/><rect x="220" y="86" width="40" height="46" fill="#fef3c7" stroke="#b45309"/>'
    body += _t(80, 112, "bite", 8, "#334155", "middle") + _t(240, 112, "bite", 8, "#334155", "middle")
    body += _t(160, 112, "anterior gap for feeding", 8.5, "#334155", "middle")
    for j, s in enumerate(["Impressions, casts, base plates", "Posterior bite blocks only; heat cure acrylic", "Buccal hooks; canine grooves", "Peralveolar: Kelsey-Fry awl, 26-G wire", "Circumferential: Obwegeser, needle or awl,", "26-G or 28-G wire, under GA"]):
        body += _t(330, 40 + j * 18, s, 9)
    return _svg(640, 220, body, 640)


def _svg_fixation_methods():
    body = _t(14, 18, "Methods of fixation (OMS Reference p528-p536)", 11, "#0f172a", weight="bold")
    cols = [("No fixation", ["Minimal displacement", "Green stick", "Elderly edentulous, high risk"], _SLT), ("Intraoral alone", ["Dentoalveolar", "Unilateral maxilla", "Mandibular body"], _GRN),
            ("External", ["Plaster head cap", "Head frame, Halo (Crewe 1943)", "Craniomaxillary", "Craniomandibular"], _AMB), ("Internal", ["Suspension (Adams 1943)", "Circumzygomatic (Lesney 1953)", "Transosseous wiring", "Transfixation, antral pack, balloon"], _BLU)]
    for i, (h, items, pal) in enumerate(cols):
        x = 12 + i * 156
        body += _b(x, 30, 146, 28, [h], pal, 10)
        for j, s in enumerate(items):
            body += _t(x + 4, 78 + j * 16, s, 8.5)
    body += _t(14, 170, "Suspension sites: pyriform fossa, zygomatic buttress, zygomatic arch, infraorbital rim, zygomatic process of frontal bone.", 8.5)
    body += _t(14, 186, "Antral pack: not more than 2 weeks. Foley no. 16 or 18, 20 mL saline, 1-2 weeks.", 8.5)
    return _svg(640, 198, body, 640)


def _svg_miniplates():
    body = _t(14, 18, "Champy's ideal osteosynthesis lines (OMS Reference p538-p540)", 11, "#0f172a", weight="bold")
    body += '<path d="M40,60 L440,60 Q470,60 470,90 L470,150 Q440,170 400,170 L90,170 Q50,170 40,140 Z" fill="#fff" stroke="#475569" stroke-width="1.5"/>'
    body += '<path d="M60,148 L430,148" fill="none" stroke="#0369a1" stroke-width="3" stroke-dasharray="6,3"/>'
    body += _t(250, 142, "inferior alveolar canal", 8.5, "#0369a1", "middle")
    body += '<rect x="150" y="82" width="130" height="8" fill="#b45309"/><rect x="150" y="110" width="130" height="8" fill="#b45309"/>'
    body += _t(215, 78, "subapical miniplate (tension line)", 8.5, "#b45309", "middle")
    body += _t(215, 130, "second plate 4.5 mm below (torsion, anterior only)", 8.5, "#b45309", "middle")
    body += '<circle cx="330" cy="125" r="6" fill="#fecaca" stroke="#b91c1c"/>' + _t(330, 112, "mental foramen", 8.5, "#b91c1c", "middle")
    body += '<rect x="410" y="72" width="40" height="8" fill="#b45309"/>' + _t(430, 66, "angle: external oblique line, high", 8, "#b45309", "middle")
    for j, s in enumerate(["Miniplate 2 cm x 0.9 mm x 6 mm", "Thread 10/10; three turns in 3.3 mm cortex", "Forces: 60 DaN molar, 100 DaN incisor", "Complications 5% to 15%"]):
        body += _t(14, 196 + j * 14, s, 8.5)
    return _svg(640, 256, body, 640)


TRAUMA_SCHEMATICS.update({
    "trauma_ch30_etiology_preliminary_examination_history": _svg_facial_thirds(),
    "trauma_ch30_clinical_examination_radiology": _svg_exam_sequence(),
    "trauma_ch30_fracture_signs_principles_of_treatment": _svg_fracture_treatment(),
    "trauma_ch30_dental_wiring_arch_bars": _svg_wiring(),
    "trauma_ch30_splints_peralveolar_circumferential_wiring": _svg_gunning(),
    "trauma_ch30_methods_of_fixation_external_internal_suspension": _svg_fixation_methods(),
    "trauma_ch30_bone_plate_osteosynthesis_miniplates": _svg_miniplates(),
})

TRAUMA_FLASHCARDS.update({
    "trauma_ch30_etiology_preliminary_examination_history": _fc([
        ("Facial skeleton thirds?", "Upper: frontal bone; middle: frontal bone to upper teeth/alveolus; lower: mandible (OMS Reference [p513])."),
        ("Glasgow coma scale?", "Eye opening 4-1, motor 6-1, verbal 5-1 (OMS Reference [p514])."),
        ("Retrograde amnesia?", "Inability to recall events leading up to the accident (OMS Reference [p514])."),
        ("Anterograde amnesia?", "Failure to remember events immediately following the accident (OMS Reference [p514])."),
        ("AMPLE?", "Allergies, Medications, Past illness, Last meal, Events related to the injury (OMS Reference [p515])."),
        ("Fit and fall on the chin?", "Midline mandibular fracture with possible condylar neck fracture (OMS Reference [p514])."),
    ]),
    "trauma_ch30_clinical_examination_radiology": _fc([
        ("Battle's sign?", "Bruising behind the ear suggesting a skull fracture (OMS Reference [p515])."),
        ("CSF rhinorrhea occurs in?", "LeFort II and III fractures through a dural tear at the cribriform plate (OMS Reference [p516])."),
        ("Ring test?", "Blood and CSF form a central circle rimmed by blood (halo, tram line) (OMS Reference [p516])."),
        ("Traumatic telecanthus?", "Widened medial intercanthal distance from naso-orbitoethmoid injury (OMS Reference [p516])."),
        ("Maxillary mobility?", "Head steadied at the forehead, maxilla grasped and rocked (OMS Reference [p517])."),
        ("Condylar view?", "Towne's view (OMS Reference [p517])."),
    ]),
    "trauma_ch30_fracture_signs_principles_of_treatment": _fc([
        ("Define fracture.", "A sudden break in the continuity of bone, complete or incomplete (OMS Reference [p517])."),
        ("Principles of treatment?", "Reduction, fixation, immobilization (OMS Reference [p518])."),
        ("When open reduction after traction?", "If occlusion is unsatisfactory at 48 hours (OMS Reference [p519])."),
        ("Immobilization periods?", "Maxilla 3-4 weeks; mandible 4-6 weeks; condyle 2-3 weeks (OMS Reference [p520])."),
        ("Who revived intermaxillary wiring?", "Gilmer, 1887 (OMS Reference [p520])."),
        ("Closed reduction drawback?", "No absolute stability, long IMF, hygiene and nutrition problems (OMS Reference [p518])."),
    ]),
    "trauma_ch30_dental_wiring_arch_bars": _fc([
        ("Wire for dental wiring?", "26-G stainless steel, 20 cm, cut on a bevel, prestretched about 10% (OMS Reference [p521])."),
        ("Gilmer disadvantage?", "All wires must be removed to open the mouth in emergency; tooth extrusion with few teeth (OMS Reference [p522])."),
        ("Risdon anchorage?", "Second molars, horizontal base wire (OMS Reference [p522])."),
        ("Ivy eyelet advantage?", "Elastics or wires replaced singly without disturbing the main wiring (OMS Reference [p523])."),
        ("Erich arch bar hooks?", "Upward on the maxilla, downward on the mandible (OMS Reference [p524])."),
        ("Arch bar ligature twist?", "Clockwise, so removal is anticlockwise (OMS Reference [p524])."),
    ]),
    "trauma_ch30_splints_peralveolar_circumferential_wiring": _fc([
        ("Custom splint indications?", "Wiring inadequate, edentulous jaws, mixed dentition, pregnant or mentally challenged patients (OMS Reference [p525])."),
        ("Lateral compression splint wire?", "19-G reinforcing wire (OMS Reference [p526])."),
        ("Gunning splint features?", "Posterior bite blocks, anterior feeding gap, buccal hooks, canine grooves (OMS Reference [p527])."),
        ("Peralveolar introducer?", "Kelsey-Fry bone-awl with 26-G wire (OMS Reference [p527])."),
        ("Obwegeser method?", "Circummandibular wiring under GA, two wires in the canine region (OMS Reference [p527])."),
        ("Cast metal splint?", "28-G sheet wax pattern, expensive, time consuming, cemented (OMS Reference [p528])."),
    ]),
    "trauma_ch30_methods_of_fixation_external_internal_suspension": _fc([
        ("Halo frame?", "Devised by Crewe in 1943, screw pins in the skull cortex (OMS Reference [p529])."),
        ("Adams' suspension?", "Internal wire suspension described in 1943 from stable points above the fracture (OMS Reference [p532])."),
        ("Circumzygomatic wiring?", "Lesney 1953; 26-G 10 inch wire around the zygomatic arch to arch bars (OMS Reference [p533-p535])."),
        ("Transosseous wiring drawbacks?", "IMF needed, no 3-D stability, delayed healing (OMS Reference [p531])."),
        ("Antral pack duration?", "Not more than two weeks (OMS Reference [p535])."),
        ("Balloon catheter?", "Foley no. 16 or 18, 20 mL saline, 1-2 weeks (OMS Reference [p535-p536])."),
    ]),
    "trauma_ch30_bone_plate_osteosynthesis_miniplates": _fc([
        ("Minimum screws?", "Two on each side of the fracture line (OMS Reference [p536])."),
        ("AO plate gap and healing?", "Gap under 0.8 mm; primary healing without callus in 3-4 weeks (OMS Reference [p537])."),
        ("Miniplate originators?", "Michelet 1973, Champy 1975 (OMS Reference [p537])."),
        ("Miniplate size?", "2 cm long, 0.9 mm thick, 6 mm wide (OMS Reference [p539])."),
        ("Second plate gap?", "4.5 mm below the first, anterior region (OMS Reference [p539])."),
        ("Complication rate?", "5% to 15% (OMS Reference [p540])."),
    ]),
})

TRAUMA_PRESETS.update({
    "trauma_ch30_etiology_preliminary_examination_history": {
        "title": "Etiology and History Explorer",
        "types": [
            {"name": "Facial thirds", "badge": "Three", "hemodynamics": "Frontal | Middle | Mandible",
             "summary": "Upper third frontal bone, middle third to the upper teeth or alveolus, lower third mandible (p513)."},
            {"name": "Etiology", "badge": "Direct and indirect", "hemodynamics": "RTA | Fights | Counter coup",
             "summary": "Direct violence, indirect violence, crush injuries, high velocity missiles; local and systemic predisposing causes (p513)."},
            {"name": "Glasgow coma scale", "badge": "E4 M6 V5", "hemodynamics": "Eye | Motor | Verbal",
             "summary": "Eye opening 4-1, best motor response 6-1, best verbal response 5-1 (p514)."},
            {"name": "History", "badge": "AMPLE", "hemodynamics": "Who | When | Where | How | What",
             "summary": "Identity, time, surroundings and tetanus status, mode of injury, earlier treatment; AMPLE medical history (p514-p515)."},
        ],
    },
    "trauma_ch30_clinical_examination_radiology": {
        "title": "Clinical Examination Explorer",
        "types": [
            {"name": "Extraoral inspection and palpation", "badge": "Sequential", "hemodynamics": "Battle's sign | Step deformity",
             "summary": "Edema, ecchymosis, CSF or blood, cranial nerves II to VII, bilateral palpation from the back of the head to the zygomatic arch (p515)."},
            {"name": "CSF rhinorrhea", "badge": "LeFort II and III", "hemodynamics": "Ring test | Glucose | 48 h antibiotics",
             "summary": "Dural tear at the cribriform plate; halo sign, salty taste, Dextrostix, semirecumbent, no nose blowing (p516)."},
            {"name": "Intraoral", "badge": "Occlusion", "hemodynamics": "Step deformity | Rocking maxilla",
             "summary": "Gagging of occlusion, sublingual hematoma, bimanual mandibular palpation, maxillary mobility test (p517)."},
            {"name": "Radiographs", "badge": "Minimum views", "hemodynamics": "Occipitomental | OPG | Towne",
             "summary": "Midface: occipitomental, submentovertex, PA and lateral skull, Waters; mandible: OPG, obliques, PA, Towne (p517)."},
        ],
    },
    "trauma_ch30_fracture_signs_principles_of_treatment": {
        "title": "Fracture Principles Explorer",
        "types": [
            {"name": "Signs", "badge": "Classical", "hemodynamics": "Pain | Mobility | Crepitus",
             "summary": "History, pain, abnormal mobility, bleeding, crepitus, deformity, ecchymosis, loss of function, X-ray (p517-p518)."},
            {"name": "Reduction", "badge": "Closed or open", "hemodynamics": "Manipulation | Traction",
             "summary": "Closed by manipulation (fresh) or traction with elastics; open if occlusion is unsatisfactory at 48 hours (p518-p519)."},
            {"name": "Fixation", "badge": "Direct, indirect", "hemodynamics": "Plates | Arch bars",
             "summary": "Direct external or internal skeletal fixation; indirect through the denture-bearing area (p519)."},
            {"name": "Immobilization", "badge": "Weeks", "hemodynamics": "3-4 | 4-6 | 2-3",
             "summary": "Maxilla 3-4 weeks, mandible 4-6 weeks, condyle 2-3 weeks (p520)."},
        ],
    },
    "trauma_ch30_dental_wiring_arch_bars": {
        "title": "Wiring and Arch Bar Explorer",
        "types": [
            {"name": "Essig and Gilmer", "badge": "Wiring", "hemodynamics": "40 cm | 20 cm",
             "summary": "Essig: base wires three teeth from the fracture; Gilmer: direct IMF around single teeth (p521-p522)."},
            {"name": "Risdon", "badge": "Horizontal", "hemodynamics": "25 cm | Second molars",
             "summary": "Twisted base wire from each second molar, secured to each tooth by interdental wires (p522)."},
            {"name": "Ivy and Stout", "badge": "Eyelets", "hemodynamics": "Loop x3 | Four quadrants",
             "summary": "Ivy eyelet embraces two teeth; Stout multiloop uses four posterior quadrants and a solder wire (p522-p524)."},
            {"name": "Erich arch bar", "badge": "Arch bar", "hemodynamics": "Hooks up (max) | down (mand)",
             "summary": "Flat malleable bar with hooks, ligated with 26-G wire twisted clockwise; stable across edentulous gaps (p524-p525)."},
        ],
    },
    "trauma_ch30_splints_peralveolar_circumferential_wiring": {
        "title": "Splint Explorer",
        "types": [
            {"name": "Indications", "badge": "Custom splint", "hemodynamics": "Edentulous | Mixed dentition",
             "summary": "Inadequate wiring, horizontal splinting, edentulous jaws, children, pregnant or mentally challenged patients (p525)."},
            {"name": "Lateral compression splint", "badge": "Mandible", "hemodynamics": "19-G wire | Self-cure acrylic",
             "summary": "Cut cast reassembled in occlusion, reinforced acrylic flanges, fixed by interdental or circummandibular wiring (p525-p526)."},
            {"name": "Gunning splint", "badge": "Edentulous", "hemodynamics": "Bite blocks | Hooks | Grooves",
             "summary": "Heat cure acrylic with posterior bite blocks, feeding gap, hooks and canine grooves (p527)."},
            {"name": "Wiring procedures", "badge": "Peralveolar, circumferential", "hemodynamics": "Kelsey-Fry | Obwegeser",
             "summary": "Peralveolar wire in the canine region; Obwegeser circummandibular wire under GA; cast metal splint rarely used (p527-p528)."},
        ],
    },
    "trauma_ch30_methods_of_fixation_external_internal_suspension": {
        "title": "Fixation Methods Explorer",
        "types": [
            {"name": "No fixation and intraoral", "badge": "Simple", "hemodynamics": "Green stick | Dentoalveolar",
             "summary": "No fixation for minimal displacement; intraoral fixation for dentoalveolar, unilateral maxilla and body fractures (p528-p529)."},
            {"name": "External", "badge": "Skull anchored", "hemodynamics": "Head cap | Halo",
             "summary": "Plaster head cap, head frames and the Halo frame; craniomaxillary and craniomandibular fixation (p529-p530)."},
            {"name": "Internal suspension", "badge": "Adams, Lesney", "hemodynamics": "Five sites | Zygomatic arch",
             "summary": "Wires from stable points above the fracture to arch bars; circumzygomatic wiring (p530-p535)."},
            {"name": "Direct support", "badge": "Orbital floor", "hemodynamics": "Antral pack | Foley",
             "summary": "Caldwell-Luc antral pack up to two weeks; Foley balloon with 20 mL saline for 1-2 weeks (p535-p536)."},
        ],
    },
    "trauma_ch30_bone_plate_osteosynthesis_miniplates": {
        "title": "Osteosynthesis Explorer",
        "types": [
            {"name": "Indications and precautions", "badge": "Rigid fixation", "hemodynamics": "No IMF | Two screws per side",
             "summary": "Where IMF is contraindicated or early function is needed; same metal, perpendicular drill, asepsis (p536)."},
            {"name": "AO compression plate", "badge": "DCP, EDCP", "hemodynamics": "Gap < 0.8 mm | 2.7 mm screw",
             "summary": "Rigid fixation with compression, primary bone healing in 3-4 weeks, bulky stainless steel (p537)."},
            {"name": "Champy miniplate", "badge": "Monocortical", "hemodynamics": "Tension side | Ideal lines",
             "summary": "Michelet 1973, Champy 1975; stability without compression along the line of tension (p537-p539)."},
            {"name": "Ideal lines and complications", "badge": "Mandible", "hemodynamics": "4.5 mm | 5-15%",
             "summary": "Subapical plate, angle on the external oblique line, second plate near the lower border; complications 5% to 15% (p539-p540)."},
        ],
    },
})

TRAUMA_COMPARISONS.extend([
    {
        "id": "comp_closed_vs_open_reduction_rigid_fixation",
        "title": "Closed Reduction versus Open Reduction with Rigid Fixation",
        "table": [
            ["Stability", "Cannot obtain absolute stability", "Absolute stability, primary bone healing"],
            ["Jaw function and diet", "Long IMF, liquid diet, poor hygiene", "Early function, normal diet, hygiene after a few days"],
            ["Healing", "Callus; bridges small gaps", "No callus; no bridging of small defects"],
        ],
    },
    {
        "id": "comp_ao_plate_vs_champy_miniplate",
        "title": "AO Compression Plate versus Champy Miniplate",
        "table": [
            ["Concept", "Rigid fixation with compression", "Stability without compression, tension side"],
            ["Screws", "Bicortical, 2.7 mm", "Monocortical, self-tapping"],
            ["Occlusion", "Cannot be corrected later", "Adjustable as with wires"],
        ],
    },
    {
        "id": "comp_external_vs_internal_fixation",
        "title": "External Skeletal Fixation versus Internal Suspension",
        "table": [
            ["Apparatus", "Head cap or frame, bars and rods", "Wires only, minimum armamentarium"],
            ["Scalp injury", "Problematic", "Can be used"],
            ["Patient interference", "Possible", "Not possible"],
        ],
    },
])

TRAUMA_CHEAT_KEY_POINTS.extend([
    "Skeletal injuries (Ch 30): Glasgow coma scale E4 M6 V5; CSF rhinorrhea in LeFort II and III with ring test; immobilization maxilla 3-4, mandible 4-6, condyle 2-3 weeks (OMS Reference, p514-p520).",
    "Fixation (Ch 30): 26-G wire cut on a bevel and prestretched 10%; Erich arch bar hooks up on the maxilla; Halo frame (Crewe 1943); Adams suspension 1943; Lesney 1953; miniplate 2 cm x 0.9 mm x 6 mm (p521-p540).",
])

TRAUMA_CHEAT_SECTIONS["ch30"] = {
    "title": "Maxillofacial Skeletal Injuries (Ch 30): Numbers and Rules",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Glasgow coma scale | Eye opening **4-1**; best motor **6-1**; best verbal **5-1** `[p514]` |
| Minimum X-rays, mandible | OPG; right and left lateral obliques; PA mandible; Towne's view for condyles `[p517]` |
| Traction observation | **12-24 hours**; open reduction if occlusion unsatisfactory at **48 hours** `[p519]` |
| Immobilization | Maxilla **3-4 weeks**; mandible **4-6 weeks**; condyle **2-3 weeks** `[p520]` |
| Wire | **26-G** stainless steel, **20 cm** (Essig 40 cm, Risdon 25 cm), bevel cut, prestretched **10%** `[p521-p522]` |
| Arch bar | Erich; hooks **up** on the maxilla, **down** on the mandible; ligature twisted **clockwise** `[p524]` |
| Lateral compression splint wire | **19-G** `[p526]` |
| Halo frame | Crewe, **1943** `[p529]` |
| Adams suspension; Lesney wiring | **1943**; **1953** `[p532, p533-p535]` |
| Antral pack; balloon | Not more than **2 weeks**; Foley **16 or 18**, **20 mL** saline, **1-2 weeks** `[p535-p536]` |
| AO plate | Gap under **0.8 mm**; **2.7 mm** screw; healing **3-4 weeks** `[p537]` |
| Miniplate | **2 cm x 0.9 mm x 6 mm**; Michelet **1973**, Champy **1975**; second plate **4.5 mm** below; complications **5-15%** `[p537-p540]` |
| Mandibular nerve | **8-10 mm** from lower border; **4-6 mm** from outer cortex `[p538]` |
| Masticatory forces | **60 DaN** molar; **100 DaN** incisor `[p539]` |""",
}

# ================================================================ Chapter 31
def _svg_pillars():
    body = _t(14, 18, "Pillars of the maxillary skeleton and the sloping cranial base (OMS Reference p543-p545)", 11, "#0f172a", weight="bold")
    body += '<path d="M120,40 Q220,20 320,40 L340,140 Q330,200 270,210 L170,210 Q110,200 100,140 Z" fill="#fff" stroke="#475569" stroke-width="1.5"/>'
    for x, lab, col in ((150, "Anterior (canine)", "#b45309"), (215, "Middle (zygomatic)", "#0369a1"), (280, "Posterior (pterygoid)", "#15803d")):
        body += f'<line x1="{x}" y1="60" x2="{x}" y2="190" stroke="{col}" stroke-width="4"/>'
    for y, lab in ((60, "Supraorbital rims"), (110, "Infraorbital rims"), (190, "Alveolar process")):
        body += f'<line x1="110" y1="{y}" x2="330" y2="{y}" stroke="#b91c1c" stroke-width="2.5" stroke-dasharray="6,3"/>'
    body += _b(370, 30, 256, 34, ["Vertical pillars"], _AMB, 10)
    for j, s in enumerate(["Anterior: canine alveolus to frontal bone", "Middle: first molar via zygomatic crest to frontal", "Posterior: pterygoid process with palatine pyramid"]):
        body += _t(374, 82 + j * 15, s, 8.5)
    body += _b(370, 136, 256, 30, ["Horizontal pillars"], _RED, 10)
    body += _t(374, 184, "Supraorbital rims with frontal bone, infraorbital rims, alveolar process", 8.5)
    body += _t(374, 200, "Frontal bone and sphenoid body slope about 45 degrees to the occlusal plane", 8.5)
    return _svg(640, 226, body, 640)


def _svg_classifications():
    body = _t(14, 18, "Classifications of midface fractures (OMS Reference p547-p551)", 11, "#0f172a", weight="bold")
    rows = [("LeFort 1901", "I, II, III (cadaver experiments)", _AMB), ("Erich 1942", "Horizontal, pyramidal, transverse; sub- or suprazygomatic; low, mid, high", _BLU),
            ("Rowe and Williams 1985", "Without or with dentoalveolar part; central and lateral regions", _GRN), ("Marciani 1993", "I/Ia, II/IIa/IIb, III/IIIa/IIIb, IV/IVa/IVb/IVc (cranial base)", _RED)]
    for i, (a, b, pal) in enumerate(rows):
        y = 30 + i * 46
        body += _b(14, y, 170, 36, [a], pal, 9.5)
        body += _line(184, y + 18, 210, y + 18)
        body += _b(210, y, 416, 36, [b], pal, 9)
    body += _t(14, 226, "Dentoalveolar fractures: early reduction, horizontal Erich arch bar or arch wiring, check occlusion before tightening", 8.5)
    return _svg(640, 238, body, 640)


def _svg_lefort():
    body = _t(14, 18, "LeFort I, II and III (OMS Reference p548-p550)", 11, "#0f172a", weight="bold")
    for i, (lab, col, d) in enumerate((("LeFort I", "#b45309", "M40,150 L120,150"), ("LeFort II", "#0369a1", "M40,150 L50,100 L80,60 L110,100 L120,150"), ("LeFort III", "#b91c1c", "M30,80 L130,80 M30,80 L40,50 M130,80 L120,50"))):
        ox = 12 + i * 210
        body += f'<g transform="translate({ox},24)"><ellipse cx="80" cy="100" rx="62" ry="88" fill="#fff" stroke="#475569" stroke-width="1.5"/><path d="{d}" fill="none" stroke="{col}" stroke-width="3"/></g>'
        body += _t(ox + 80, 226, lab, 10, col, "middle", "bold")
    body += _t(14, 244, "I: dentoalveolar segment (cracked cup); II: pyramid (moon face, infraorbital step); III: whole middle third (panda facies, CSF leak)", 8.5)
    body += _t(14, 258, "Pterygoid laminae: I lower third and upper two-thirds junction; II about midway; III at the base", 8.5)
    return _svg(640, 270, body, 640)


def _svg_zygoma():
    body = _t(14, 18, "Zygoma, its four sutures and Rowe's axes (OMS Reference p551-p553)", 11, "#0f172a", weight="bold")
    body += '<path d="M130,40 L170,100 L240,120 L170,140 L130,200 L90,140 L20,120 L90,100 Z" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>'
    body += _t(130, 36, "Frontal process (zygomaticofrontal suture)", 8, "#334155", "middle") + _t(246, 124, "Temporal process", 8, "#334155")
    body += _t(130, 214, "Buttress (zygomaticomaxillary)", 8, "#334155", "middle") + _t(14, 114, "Orbital rim", 8, "#334155")
    body += '<line x1="130" y1="40" x2="130" y2="200" stroke="#b91c1c" stroke-dasharray="4,3"/><line x1="20" y1="120" x2="240" y2="120" stroke="#0369a1" stroke-dasharray="4,3"/>'
    body += _t(134, 70, "vertical axis", 8, "#b91c1c") + _t(180, 116, "longitudinal axis", 8, "#0369a1")
    body += _b(330, 30, 296, 30, ["Manson (1990)"], _SLT, 10)
    for j, (a, b) in enumerate((("Low-energy 18%", "incomplete, no reduction"), ("Medium-energy 77%", "ORIF, eyelid and intraoral incisions"), ("High-energy 5%", "comminuted, coronal exposure"))):
        body += _t(334, 82 + j * 18, a + ": " + b, 9)
    body += _t(334, 150, "Four sutures: zygomaticotemporal, zygomaticomaxillary,", 8.5) + _t(334, 164, "frontozygomatic, zygomaticosphenoid (tetrapod)", 8.5)
    body += _t(334, 184, "Best view: occipitomental", 8.5)
    return _svg(640, 224, body, 640)


def _svg_ocular_level():
    body = _t(14, 18, "Ocular level, Lockwood's ligament and diplopia tests (OMS Reference p546, p557-p558)", 11, "#0f172a", weight="bold")
    body += '<circle cx="130" cy="110" r="70" fill="#fff" stroke="#475569" stroke-width="1.6"/><circle cx="130" cy="110" r="24" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.6"/>'
    body += '<line x1="60" y1="110" x2="200" y2="110" stroke="#b45309" stroke-width="2.5"/>'
    body += _t(40, 112, "lacrimal bone", 8, "#334155", "end") + _t(204, 112, "Whitnall's tubercle", 8, "#334155")
    body += _t(130, 54, "Fracture above the tubercle: eye level altered, diplopia, hooding", 8.5, "#b91c1c", "middle")
    body += _t(130, 196, "Fracture below the tubercle: zygoma down, eye level unchanged", 8.5, "#15803d", "middle")
    body += _b(330, 30, 296, 40, ["Monocular", "one eye: detached lens or globe injury"], _RED, 9)
    body += _b(330, 80, 296, 40, ["Binocular (10-40%)", "edema, entrapment, fat herniation, nerve injury"], _AMB, 9)
    body += _b(330, 130, 296, 40, ["Forced duction", "inferior rectus tendon gripped; cannot rotate up = entrapment"], _BLU, 8.5)
    body += _b(330, 180, 296, 40, ["Hess chart (1 m, red-green)", "alternate days; edema 5-7 days; permanent 3-15%"], _GRN, 8.5)
    return _svg(640, 232, body, 640)


def _svg_enophthalmos():
    body = _t(14, 18, "Enophthalmos and retrobulbar hemorrhage (OMS Reference p558-p560)", 11, "#0f172a", weight="bold")
    body += _b(14, 30, 190, 30, ["Causes of enophthalmos"], _AMB, 10)
    for j, s in enumerate(["Orbital content volume loss (herniation)", "Increased bony orbit volume", "Loss of ligament support", "Fibrosis, scar contraction, fat atrophy"]):
        body += _t(18, 80 + j * 16, s, 8.5)
    body += _b(230, 30, 190, 30, ["Management"], _GRN, 10)
    for j, s in enumerate(["Early surgery (secondary is hard)", "Space-occupying material behind the globe:", "glass beads, silicone, hydroxyapatite, Teflon", "Cartilage grafts more popular"]):
        body += _t(234, 80 + j * 16, s, 8.5)
    body += _b(446, 30, 180, 30, ["Retrobulbar hemorrhage"], _RED, 10)
    for j, s in enumerate(["Proptosis, swelling, pain, dilated pupil", "Ice, sedative, bed rest, IV mannitol", "Dexamethasone 3 mg/kg every 6 h"]):
        body += _t(450, 80 + j * 16, s, 8.5)
    body += _t(14, 160, "Permanent blindness: retinal artery or optic nerve damage. Features of enophthalmos: more hooding, less anterior projection from above.", 8.5)
    return _svg(640, 176, body, 640)


TRAUMA_SCHEMATICS.update({
    "trauma_ch31_midface_applied_surgical_anatomy": _svg_pillars(),
    "trauma_ch31_classification_of_midface_fractures": _svg_classifications(),
    "trauma_ch31_lefort_fractures_signs": _svg_lefort(),
    "trauma_ch31_zygomatic_complex_fractures": _svg_zygoma(),
    "trauma_ch31_diplopia_forced_duction_hess": _svg_ocular_level(),
    "trauma_ch31_enophthalmos_blindness_retrobulbar_hemorrhage": _svg_enophthalmos(),
})

TRAUMA_FLASHCARDS.update({
    "trauma_ch31_midface_applied_surgical_anatomy": _fc([
        ("Bones of the middle third?", "Eight paired (maxillae, palatines, zygomatic, temporal processes, nasal, lacrimal, inferior conchae, pterygoid plates) and two unpaired (ethmoid, vomer) (OMS Reference [p542])."),
        ("Matchbox analogy?", "Midface cushions the cranium; fracture dissipates force and protects brain and spinal cord (OMS Reference [p543])."),
        ("Inclined plane?", "Frontal bone and sphenoid body slope about 45 degrees to the occlusal plane; downward displacement gives gagging and open bite (OMS Reference [p543])."),
        ("Vertical pillars?", "Anterior canine, middle zygomatic, posterior pterygoid (OMS Reference [p545])."),
        ("Horizontal pillars?", "Supraorbital rims with frontal bone, infraorbital rims, alveolar process (OMS Reference [p545])."),
        ("Life-threatening bleed?", "Third part of the maxillary artery or greater palatine branch; postnasal pack for 24 hours (OMS Reference [p545])."),
    ]),
    "trauma_ch31_classification_of_midface_fractures": _fc([
        ("Who described the fracture lines?", "Rene LeFort, 1901, on cadaver heads (OMS Reference [p547])."),
        ("Erich 1942?", "Horizontal, pyramidal, transverse; subzygomatic or suprazygomatic; low, mid, high (OMS Reference [p547])."),
        ("Rowe and Williams 1985?", "Fractures not involving or involving the dentoalveolar component; central and lateral regions (OMS Reference [p548, p551])."),
        ("Marciani 1993?", "LeFort I/Ia, II/IIa/IIb, III/IIIa/IIIb and IV/IVa/IVb/IVc with cranial base fracture (OMS Reference [p551])."),
        ("Dentoalveolar fracture treatment?", "Early reduction, horizontal Erich arch bar or arch wiring, occlusion checked before tightening (OMS Reference [p551])."),
    ]),
    "trauma_ch31_lefort_fractures_signs": _fc([
        ("LeFort I synonyms?", "Low-level, subzygomatic, horizontal, Guerin, floating fracture (OMS Reference [p548])."),
        ("LeFort I sign?", "Mobile dentoalveolar portion; cracked cup percussion note (OMS Reference [p548])."),
        ("LeFort II?", "Pyramidal; anterior force; moon face, black eye, medial subconjunctival hemorrhage, flat nasal bridge (OMS Reference [p548-p549])."),
        ("LeFort III?", "Transverse, high-level craniofacial disjunction; panda facies, raccoon eyes, dish face, CSF rhinorrhea, whole middle third mobile (OMS Reference [p549-p550])."),
        ("Pterygoid lamina levels?", "I lower third and upper two-thirds junction; II about midway; III at the base (OMS Reference [p548-p550])."),
        ("Midline separation?", "Palatine suture weakness with high-level impact; zygomatic fractures accompany it (OMS Reference [p550])."),
    ]),
    "trauma_ch31_zygomatic_complex_fractures": _fc([
        ("Why tetrapod?", "Four sutures disrupted: zygomaticotemporal, zygomaticomaxillary, frontozygomatic, zygomaticosphenoid (OMS Reference [p551])."),
        ("Manson classes?", "Low-energy 18%, medium-energy 77%, high-energy 5% (OMS Reference [p553-p554])."),
        ("Rowe 1985?", "A stable no intervention; B unstable reduction and fixation; C stable reduction only (OMS Reference [p553])."),
        ("Zing 1992?", "A isolated component; B classical tetrapod; C multifragment (OMS Reference [p555])."),
        ("Ogata 2013?", "Shear versus greenstick at ZF; lateral versus medial infraorbital rotation; shear needs two-point or more fixation (OMS Reference [p555])."),
        ("Best view?", "Occipitomental (OMS Reference [p556])."),
    ]),
    "trauma_ch31_diplopia_forced_duction_hess": _fc([
        ("Monocular diplopia?", "Double vision with one eye: detached lens or globe injury; ophthalmologist immediately (OMS Reference [p556])."),
        ("Binocular incidence?", "10-40% of zygomatic injuries (OMS Reference [p556])."),
        ("Fracture above Whitnall's tubercle?", "Optical axis altered and diplopia; below it the eye level is unchanged (OMS Reference [p557])."),
        ("Hess chart?", "Patient 1 m from a screen, red-green goggles, charted on alternate days (OMS Reference [p557-p558])."),
        ("Edema diplopia duration?", "Resolves in 5-7 days; permanent diplopia in 3-15% (OMS Reference [p557])."),
        ("Forced duction test?", "Grasp the inferior rectus tendon via the inferior fornix; cannot rotate the globe superiorly means entrapment (OMS Reference [p558])."),
    ]),
    "trauma_ch31_enophthalmos_blindness_retrobulbar_hemorrhage": _fc([
        ("Enophthalmos?", "Inward sinking of the eye (OMS Reference [p558])."),
        ("Causes?", "Loss of orbital content volume, enlarged bony orbit, lost ligament support, fibrosis and fat atrophy (OMS Reference [p558])."),
        ("Features?", "Accentuated upper lid hooding, reduced anterior globe projection from above (OMS Reference [p559])."),
        ("Correction?", "Early surgery with a space-occupying material or cartilage graft (OMS Reference [p559-p560])."),
        ("Retrobulbar hemorrhage treatment?", "Ice, sedative, bed rest, IV mannitol, dexamethasone 3 mg/kg every 6 hours (OMS Reference [p560])."),
        ("Permanent blindness?", "Retinal artery or optic nerve damage (OMS Reference [p560])."),
    ]),
})

TRAUMA_PRESETS.update({
    "trauma_ch31_midface_applied_surgical_anatomy": {
        "title": "Midface Anatomy Explorer",
        "types": [
            {"name": "Boundaries and bones", "badge": "10 bones", "hemodynamics": "Eight paired | Two unpaired",
             "summary": "Bounded by the zygomaticofrontal sutures above, the occlusal plane below and the sphenoethmoidal junction behind (p542)."},
            {"name": "Physical characteristics", "badge": "Matchbox", "hemodynamics": "Cushion | 45 degree slope",
             "summary": "Comminution, dish face, downward displacement with gagging and open bite, protection of the brain (p543)."},
            {"name": "Pillars", "badge": "Six", "hemodynamics": "Canine | Zygomatic | Pterygoid",
             "summary": "Three vertical pillars braced by the orbital rims and arch; horizontal pillars of the supraorbital rims, infraorbital rims, alveolus (p545)."},
            {"name": "Nerves and vessels", "badge": "V2, maxillary artery", "hemodynamics": "Infraorbital | Greater palatine",
             "summary": "Infraorbital nerve injury recovers in up to 2 years; maxillary artery bleeding needs a postnasal pack for 24 hours (p545-p546)."},
        ],
    },
    "trauma_ch31_classification_of_midface_fractures": {
        "title": "Midface Classification Explorer",
        "types": [
            {"name": "LeFort and Erich", "badge": "1901, 1942", "hemodynamics": "I II III | Horizontal Pyramidal Transverse",
             "summary": "Cadaver-based three groups; Erich by direction, zygomatic relation and level (p547)."},
            {"name": "Rowe and Williams", "badge": "1985", "hemodynamics": "Central | Lateral | Dentoalveolar",
             "summary": "Fractures without or with the teeth and alveolus, by region (p548, p551)."},
            {"name": "Marciani", "badge": "1993", "hemodynamics": "I to IV | a b c",
             "summary": "Adds nasal, NOE and cranial base components; LeFort IV with IVa, IVb, IVc (p551)."},
            {"name": "Dentoalveolar fractures", "badge": "Early reduction", "hemodynamics": "Arch bar | Occlusion",
             "summary": "Block of alveolus with two or more teeth, usually palatally driven; horizontal arch bar or wiring (p551)."},
        ],
    },
    "trauma_ch31_lefort_fractures_signs": {
        "title": "LeFort Fracture Explorer",
        "types": [
            {"name": "LeFort I", "badge": "Floating", "hemodynamics": "Mobile tooth segment | Cracked cup",
             "summary": "Dentoalveolar segment fractured above the apices; slight edema, vestibular ecchymosis, open bite (p548)."},
            {"name": "LeFort II", "badge": "Pyramidal", "hemodynamics": "Moon face | Infraorbital step",
             "summary": "Anterior force; black eye, medial subconjunctival hemorrhage, flat nose, CSF leak possible (p548-p549)."},
            {"name": "LeFort III", "badge": "Craniofacial disjunction", "hemodynamics": "Panda facies | CSF rhinorrhea",
             "summary": "Whole middle third detached; raccoon eyes, dish face, frontozygomatic separation (p549-p550)."},
            {"name": "Midline separation", "badge": "Palatal split", "hemodynamics": "Palatine suture",
             "summary": "High-level impact; zygomatic fractures follow (p550)."},
        ],
    },
    "trauma_ch31_zygomatic_complex_fractures": {
        "title": "Zygomatic Complex Explorer",
        "types": [
            {"name": "Anatomy and axes", "badge": "Tetrapod", "hemodynamics": "Four sutures | Two axes",
             "summary": "Four-pointed star articulating with frontal, sphenoid, maxillary and temporal bones; Rowe's vertical and longitudinal axes (p551-p552)."},
            {"name": "Rowe classifications", "badge": "1968, 1985", "hemodynamics": "Types I to VIII | Groups A B C",
             "summary": "Type I no displacement to VIII comminuted; modified into stable and unstable groups (p552-p553)."},
            {"name": "Manson", "badge": "1990", "hemodynamics": "18% | 77% | 5%",
             "summary": "Low, medium and high energy fractures with surgical approach (p553-p554)."},
            {"name": "Zing and Ogata", "badge": "1992, 2013", "hemodynamics": "A B C | Shear, greenstick",
             "summary": "Zing by component and fragments; Ogata by zygomaticofrontal status and infraorbital rotation (p555)."},
        ],
    },
    "trauma_ch31_diplopia_forced_duction_hess": {
        "title": "Diplopia Explorer",
        "types": [
            {"name": "Types", "badge": "Mono, binocular", "hemodynamics": "10-40% binocular",
             "summary": "Monocular: detached lens or globe injury; binocular: muscle, fat, orbital shape or nerve causes (p556)."},
            {"name": "Ocular level", "badge": "Lockwood", "hemodynamics": "Whitnall's tubercle",
             "summary": "Fractures above the tubercle alter the optical axis; below it the globe level is unchanged (p557)."},
            {"name": "Eye movement and Hess", "badge": "Nine positions", "hemodynamics": "Alternate days | 1 metre",
             "summary": "Nine gaze positions and Hess chart; edema resolves in 5-7 days, permanent in 3-15% (p557-p558)."},
            {"name": "Forced duction", "badge": "Entrapment test", "hemodynamics": "Inferior rectus tendon",
             "summary": "Inability to rotate the globe superiorly signifies entrapment in the orbital floor (p558)."},
        ],
    },
    "trauma_ch31_enophthalmos_blindness_retrobulbar_hemorrhage": {
        "title": "Enophthalmos and Blindness Explorer",
        "types": [
            {"name": "Enophthalmos causes", "badge": "Five", "hemodynamics": "Volume | Ligament | Fibrosis",
             "summary": "Loss of orbital contents, enlarged bony orbit, lost ligament support, fibrosis and fat atrophy (p558)."},
            {"name": "Features and treatment", "badge": "Early surgery", "hemodynamics": "Hooding | Graft",
             "summary": "Hooding and reduced projection; space-occupying material or cartilage graft (p559-p560)."},
            {"name": "Retrobulbar hemorrhage", "badge": "Temporary blindness", "hemodynamics": "Proptosis | Mannitol | Dexamethasone",
             "summary": "Ice, sedative, bed rest, IV mannitol, dexamethasone 3 mg/kg every 6 hours (p560)."},
            {"name": "Permanent blindness", "badge": "Nerve", "hemodynamics": "Retinal artery | Optic nerve",
             "summary": "Retinal artery or optic nerve damage (p560)."},
        ],
    },
})

TRAUMA_COMPARISONS.extend([
    {
        "id": "comp_lefort_i_ii_iii",
        "title": "LeFort I versus II versus III",
        "table": [
            ["Detached part", "Dentoalveolar segment", "Pyramidal block", "Whole middle third"],
            ["Force", "Over a wide area above the teeth", "Anterior, glabella to alveolar margin", "Lateral at orbital level"],
            ["Face", "Slight edema", "Moon face, black eye, flat nose", "Panda facies, raccoon eyes, dish face"],
        ],
    },
    {
        "id": "comp_manson_zygomatic_energy",
        "title": "Manson Low, Medium and High Energy Zygomatic Fractures",
        "table": [
            ["Frequency", "18%", "77%", "5%"],
            ["Treatment", "No reduction", "ORIF via eyelid and intraoral incisions", "Coronal exposure"],
        ],
    },
    {
        "id": "comp_monocular_binocular_diplopia",
        "title": "Monocular versus Binocular Diplopia",
        "table": [
            ["Test", "One eye closed", "Both eyes open"],
            ["Cause", "Detached lens or globe injury", "Muscle, fat, orbital shape or nerve causes"],
        ],
    },
])

TRAUMA_CHEAT_KEY_POINTS.extend([
    "Midface (Ch 31): three vertical pillars (canine, zygomatic, pterygoid); LeFort I/II/III pterygoid levels; Manson 18/77/5%; binocular diplopia 10-40%; dexamethasone 3 mg/kg every 6 hours for retrobulbar hemorrhage (OMS Reference, p542-p560).",
])

TRAUMA_CHEAT_SECTIONS["ch31"] = {
    "title": "Midface Fractures (Ch 31): Numbers and Rules",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Cranial base slope | About **45 degrees** to the occlusal plane `[p543]` |
| Postnasal pack for maxillary artery bleeding | **24 hours** `[p545]` |
| Infraorbital nerve recovery | Up to **2 years** `[p546]` |
| LeFort I pterygoid lamina | Junction of **lower third and upper two-thirds** `[p548]` |
| LeFort II pterygoid lamina | About **midway** from the base `[p549]` |
| LeFort III | Pterygoid laminae at the **base**; panda facies within **24-48 hours** `[p550]` |
| Marciani modification | **1993**; LeFort IV with cranial base `[p551]` |
| Rowe and Killey | **1968**, types I to VIII; Rowe modified **1985** groups A, B, C `[p552-p553]` |
| Manson (1990) | Low **18%**; medium **77%**; high **5%** `[p553-p554]` |
| Zing (1992); Ogata (2013) | Types A, B, C; shear versus greenstick `[p555]` |
| Best zygomatic view | **Occipitomental** `[p556]` |
| Binocular diplopia | **10-40%** of zygomatic injuries; edema resolves in **5-7 days**; permanent **3-15%** `[p556-p557]` |
| Hess test | **1 metre**, red-green goggles `[p558]` |
| Retrobulbar hemorrhage | Dexamethasone **3 mg/kg every 6 hours**, IV mannitol `[p560]` |""",
}

# ================================================================ Chapter 32
def _svg_reduction():
    body = _t(14, 18, "Methods of reduction of midface fractures (OMS Reference p561-p562)", 11, "#0f172a", weight="bold")
    cols = [("Fresh, not impacted", ["Arch bars first; mandible as template", "Hand manipulation", "Twisted double molar wires pulled down"], _GRN),
            ("Impacted or fibrosis", ["Dingman and Harding 1951: compound tray", "Propescu and Burlibasa 1966: rubber catheters", "Rowe forceps (nasal floor, palate)", "Hayton Williams (split palate)"], _AMB),
            ("Delayed 10-14 days", ["Intraoral elastic traction", "Extraoral traction: extension and side bars", "Replace by IMF when occlusion is right"], _BLU)]
    for i, (h, items, pal) in enumerate(cols):
        x = 12 + i * 208
        body += _b(x, 30, 200, 30, [h], pal, 9.5)
        for j, s in enumerate(items):
            body += _t(x + 4, 80 + j * 16, s, 8.5)
    body += _t(14, 170, "Immobilization to the skull about 6-8 weeks; IMF 3-4 weeks; no IMF after miniplate osteosynthesis.", 8.5)
    return _svg(640, 184, body, 640)


def _svg_lefort_fixation():
    body = _t(14, 18, "Fixation by LeFort level and Manson's energy table (OMS Reference p562-p563)", 11, "#0f172a", weight="bold")
    rows = [("LeFort I", "Zygomatic arch suspension; piriform aperture if needed", _AMB), ("LeFort II", "Arch or frontal bone suspension; infraorbital intraosseous wiring", _BLU), ("LeFort III", "ZF intraosseous wiring; bilateral frontomalar suspension; infraorbital wiring for step", _RED)]
    for i, (a, b, pal) in enumerate(rows):
        y = 30 + i * 42
        body += _b(14, y, 100, 32, [a], pal, 9.5) + _line(114, y + 16, 134, y + 16) + _b(134, y, 492, 32, [b], pal, 9)
    body += _b(14, 164, 200, 30, ["Low energy 9%"], _GRN, 9.5) + _b(224, 164, 200, 30, ["Medium energy 85%"], _AMB, 9.5) + _b(434, 164, 192, 30, ["High energy 6%"], _RED, 9.5)
    for x, s in ((18, "buckle; IMF and elastics"), (228, "often LeFort I, II; ORIF"), (438, "comminuted; most unstable")):
        body += _t(x, 208, s, 8.5)
    body += _t(14, 228, "Open reduction: nasal endotracheal anesthesia; vestibular incision first molar to first molar; bicoronal for high-level fractures.", 8.5)
    return _svg(640, 240, body, 640)


def _svg_blowout():
    body = _t(14, 18, "Blow-out fracture of the orbital floor (OMS Reference p564)", 11, "#0f172a", weight="bold")
    body += '<ellipse cx="160" cy="90" rx="100" ry="60" fill="#fff" stroke="#475569" stroke-width="1.6"/><circle cx="160" cy="80" r="26" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.6"/>'
    body += '<line x1="60" y1="130" x2="260" y2="130" stroke="#b91c1c" stroke-width="3" stroke-dasharray="8,4"/>'
    body += '<path d="M130,134 Q160,185 190,134" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>'
    body += _t(160, 176, "fat and inferior rectus prolapse (hanging drop)", 8.5, "#b45309", "middle") + _t(160, 200, "maxillary sinus", 8.5, "#334155", "middle")
    body += '<circle cx="40" cy="70" r="18" fill="#fecaca" stroke="#b91c1c"/>' + _t(40, 100, "object larger", 8, "#b91c1c", "middle") + _t(40, 110, "than the globe", 8, "#b91c1c", "middle")
    body += _b(300, 30, 326, 30, ["Rim intact; floor gives way"], _AMB, 9.5)
    for j, s in enumerate(["Hydraulic pressure rise within the orbit", "Enophthalmos, restricted movement, diplopia", "Forced duction test", "Hanging drop on the Waters view; CT", "Silastic sheet or bone graft; balloon or gauze pack"]):
        body += _t(304, 84 + j * 18, s, 9)
    return _svg(640, 214, body, 640)


def _svg_gillies():
    body = _t(14, 18, "Gillies temporal approach and Keen intraoral approach (OMS Reference p567-p568)", 11, "#0f172a", weight="bold")
    body += '<path d="M40,60 Q160,20 280,60 L280,120 Q160,100 40,120 Z" fill="#fff" stroke="#475569" stroke-width="1.5"/>'
    body += '<line x1="60" y1="84" x2="260" y2="84" stroke="#0369a1" stroke-width="3"/><line x1="60" y1="98" x2="260" y2="98" stroke="#b91c1c" stroke-width="3"/>'
    body += _t(160, 80, "temporal fascia", 8.5, "#0369a1", "middle") + _t(160, 114, "temporalis muscle", 8.5, "#b91c1c", "middle")
    body += '<path d="M60,91 L240,91" stroke="#15803d" stroke-width="5"/>' + _t(160, 142, "Bristow's elevator between fascia and muscle", 8.5, "#15803d", "middle")
    body += '<path d="M210,130 Q240,150 262,170 L262,190 L210,160 Z" fill="#fde68a" stroke="#b45309"/>' + _t(236, 204, "depressed zygoma", 8, "#334155", "middle")
    for j, s in enumerate(["Gillies 1927: shave, plug the ear, 2-2.5 cm incision at 45 degrees", "to the arch, avoid superficial temporal vessels", "Gauze pad protects the skull; lift upward, forward, outward", "Snap on reduction; no pressure 5-7 days", "Keen 1909: intraoral incision behind the buttress,", "Monks' curved elevator, upward, forward, outward"]):
        body += _t(330, 40 + j * 20, s, 9)
    return _svg(640, 216, body, 640)


def _svg_nasal():
    body = _t(14, 18, "Closed reduction of nasal fractures (OMS Reference p574-p577)", 11, "#0f172a", weight="bold")
    steps = ["Diagnose, X-ray", "Local or GA (never IV sedation alone)", "Bones first: Howarth, Walsham", "Septum: Asche's forceps", "Pack 3-4 days", "Splint 5-7 days"]
    for i, s in enumerate(steps):
        x = 12 + (i % 3) * 208
        y = 30 + (i // 3) * 54
        body += _b(x, y, 200, 40, [s], _GRN if i % 2 == 0 else _BLU, 9)
    body += _t(14, 150, "Anterior: smash fracture, telecanthus. Lateral: open book fracture. Repair within 7-10 days; children conservative.", 8.5)
    body += _t(14, 166, "Walsham: unpadded blade inside, padded blade outside. Pack: half inch ribbon gauze with antibiotic ointment, both nostrils.", 8.5)
    return _svg(640, 178, body, 640)


TRAUMA_SCHEMATICS.update({
    "trauma_ch32_principles_methods_of_reduction_midface": _svg_reduction(),
    "trauma_ch32_conservative_open_treatment_midface": _svg_lefort_fixation(),
    "trauma_ch32_blowout_orbital_floor_fracture": _svg_blowout(),
    "trauma_ch32_zygomatic_fracture_treatment_approaches": _svg_gillies(),
    "trauma_ch32_nasal_bone_fractures_treatment": _svg_nasal(),
})

TRAUMA_FLASHCARDS.update({
    "trauma_ch32_principles_methods_of_reduction_midface": _fc([
        ("Immobilization periods?", "Skull fixation about 6-8 weeks; IMF 3-4 weeks; none after miniplates (OMS Reference [p561])."),
        ("Manual reduction template?", "The lower jaw, after arch bars (OMS Reference [p561])."),
        ("Dingman and Harding?", "Dental compound in an impression tray to rock the maxilla, 1951 (OMS Reference [p561])."),
        ("Propescu and Burlibasa?", "Rubber catheters through the nostrils, four ends, 1966 (OMS Reference [p561])."),
        ("Rowe and Hayton Williams forceps?", "Rowe: pair, nasal floor and palate prongs; Hayton Williams: split palate, buccal compression (OMS Reference [p561-p562])."),
        ("Traction indicated?", "Fractures 10-14 days old, then IMF (OMS Reference [p562])."),
    ]),
    "trauma_ch32_conservative_open_treatment_midface": _fc([
        ("Conservative treatment indicated?", "Poor general condition, extensive comminution with tissue loss, or as an adjunct (OMS Reference [p562])."),
        ("Monomaxillary fixation?", "Arch bar or palatal acrylic plate for 6 weeks (OMS Reference [p562])."),
        ("LeFort I fixation?", "Zygomatic arch suspension plus piriform aperture if needed (OMS Reference [p562])."),
        ("LeFort III fixation?", "ZF intraosseous wiring and bilateral frontomalar suspension (OMS Reference [p562])."),
        ("Open reduction incision?", "Vestibular, first molar to first molar; bicoronal for high-level fractures (OMS Reference [p563])."),
        ("Manson's maxillary energies?", "Low 9%, medium 85%, high 6% (OMS Reference [p563])."),
    ]),
    "trauma_ch32_blowout_orbital_floor_fracture": _fc([
        ("True blow-out cause?", "Direct trauma by an object larger than the globe (OMS Reference [p564])."),
        ("What prolapses?", "Orbital fat, inferior rectus and inferior oblique (OMS Reference [p564])."),
        ("Infraorbital rim?", "Intact (OMS Reference [p564])."),
        ("Diagnosis?", "Forced duction, hanging drop on Waters view, CT (OMS Reference [p564])."),
        ("Treatment?", "Silastic sheet or bone graft; balloon or gauze pack (OMS Reference [p564])."),
    ]),
    "trauma_ch32_zygomatic_fracture_treatment_approaches": _fc([
        ("Timing?", "Early; postpone 3-5 days for gross edema, not over 2 weeks (OMS Reference [p564])."),
        ("Gillies plane?", "Between temporal fascia and temporalis muscle with a Bristow's elevator (OMS Reference [p567-p568])."),
        ("Gillies incision?", "2-2.5 cm at 45 degrees to the zygomatic arch (OMS Reference [p567-p568])."),
        ("Keen's approach?", "Intraoral vestibular incision behind the buttress, Monks' elevator (OMS Reference [p568])."),
        ("ZF fixation?", "Holes 0.5 cm from the ends, 26 gauge double wire or two-hole miniplate (OMS Reference [p570-p571])."),
        ("Neurological malunion?", "Observe the infraorbital nerve 6-12 months (OMS Reference [p573])."),
    ]),
    "trauma_ch32_nasal_bone_fractures_treatment": _fc([
        ("Time to reduce?", "Within 7-10 days (OMS Reference [p576])."),
        ("Avoid?", "Intravenous sedation alone: laryngeal spasm (OMS Reference [p576])."),
        ("Instruments?", "Walsham's forceps, Asche's forceps, Howarth's elevator (OMS Reference [p576])."),
        ("Pack?", "Half inch ribbon gauze with antibiotic ointment, both nostrils, 3-4 days (OMS Reference [p576])."),
        ("Splint?", "5-7 days; compound, plaster, metal, lead, acrylic or Denver (OMS Reference [p576-p577])."),
        ("Open book fracture?", "Lateral blow fracturing both nasal bones and septum with lateral shift (OMS Reference [p575])."),
    ]),
})

TRAUMA_PRESETS.update({
    "trauma_ch32_principles_methods_of_reduction_midface": {
        "title": "Midface Reduction Explorer",
        "types": [
            {"name": "Principles", "badge": "Reduce, fix", "hemodynamics": "Occlusion | 6-8 weeks | IMF 3-4",
             "summary": "Reduce and fix to each other and the skull, restoring occlusion and buttresses (p561)."},
            {"name": "Manual and compound", "badge": "Fresh", "hemodynamics": "Arch bars | Template",
             "summary": "Hand or twisted molar wires; Dingman and Harding compound tray for delayed cases (p561)."},
            {"name": "Instruments", "badge": "Impacted", "hemodynamics": "Rowe | Hayton Williams | Catheters",
             "summary": "Rowe's paired forceps, Hayton Williams split palate forceps, rubber catheters (p561-p562)."},
            {"name": "Traction", "badge": "10-14 days", "hemodynamics": "Intraoral | Extraoral",
             "summary": "Elastic traction then IMF (p562)."},
        ],
    },
    "trauma_ch32_conservative_open_treatment_midface": {
        "title": "Midface Treatment Explorer",
        "types": [
            {"name": "Conservative", "badge": "Selected", "hemodynamics": "Healing | Mono-maxillary | IMF",
             "summary": "Supervised healing, monomaxillary fixation 6 weeks, IMF 3-4 weeks, wire suspension (p562)."},
            {"name": "By LeFort level", "badge": "I II III", "hemodynamics": "Arch | Frontal | ZF",
             "summary": "Suspension points chosen by fracture level (p562-p563)."},
            {"name": "Open reduction", "badge": "ORIF", "hemodynamics": "Vestibular | Bicoronal",
             "summary": "Nasal intubation, vestibular incision, osteotome, plates or wires under vision (p563)."},
            {"name": "Manson table", "badge": "9, 85, 6%", "hemodynamics": "Low | Medium | High",
             "summary": "Energy categories of maxillary fractures with IMF or ORIF (p563)."},
        ],
    },
    "trauma_ch32_blowout_orbital_floor_fracture": {
        "title": "Blow-out Fracture Explorer",
        "types": [
            {"name": "Mechanism", "badge": "Hydraulic", "hemodynamics": "Cricket ball | Intact rim",
             "summary": "Object larger than the globe; orbital pressure rise breaks the floor (p564)."},
            {"name": "Features", "badge": "Hernia", "hemodynamics": "Enophthalmos | Diplopia",
             "summary": "Fat and inferior rectus and oblique prolapse into the sinus (p564)."},
            {"name": "Diagnosis", "badge": "Three", "hemodynamics": "Forced duction | Waters | CT",
             "summary": "Forced duction test, hanging drop and CT (p564)."},
            {"name": "Treatment", "badge": "Surgical", "hemodynamics": "Silastic | Bone graft | Balloon",
             "summary": "Explore and reconstruct; balloon or ribbon gauze pack alternative (p564)."},
        ],
    },
    "trauma_ch32_zygomatic_fracture_treatment_approaches": {
        "title": "Zygomatic Treatment Explorer",
        "types": [
            {"name": "Timing and stability", "badge": "Early", "hemodynamics": "3-5 days | 2 weeks",
             "summary": "Stable fractures need elevation only; unstable need wires or plates (p564)."},
            {"name": "Approaches", "badge": "Nine", "hemodynamics": "Gillies | Keen | Quinn",
             "summary": "Temporal, buccal sulcus, lateral coronoid, percutaneous, transantral, towel clip, endoscopic, coronal (p565-p567)."},
            {"name": "Gillies and Keen", "badge": "Elevators", "hemodynamics": "Bristow | Monks",
             "summary": "Gillies plane between temporal fascia and muscle; Keen intraoral supraperiosteal route (p567-p568)."},
            {"name": "Fixation and malunion", "badge": "ZF, orbit", "hemodynamics": "26 gauge | Caldwell-Luc",
             "summary": "ZF wire or two-hole plate; orbital floor pack; malunion problems five groups (p570-p573)."},
        ],
    },
    "trauma_ch32_nasal_bone_fractures_treatment": {
        "title": "Nasal Fracture Explorer",
        "types": [
            {"name": "Types", "badge": "Anterior, lateral", "hemodynamics": "Smash | Open book",
             "summary": "Anterior smash fractures with telecanthus; lateral open book fracture (p574-p575)."},
            {"name": "Diagnosis", "badge": "Clinical, X-ray", "hemodynamics": "Bridge | Smell | CT",
             "summary": "History, bleeding, pain, obstruction; lateral, occipitomental and dental films (p576)."},
            {"name": "Closed reduction", "badge": "7-10 days", "hemodynamics": "Walsham | Asche | Howarth",
             "summary": "Bones first, then septum; never IV sedation alone (p576)."},
            {"name": "Pack and splint", "badge": "3-4 days, 5-7 days", "hemodynamics": "Ribbon gauze | Denver",
             "summary": "Both nostrils packed; external splint 5-7 days (p576-p577)."},
        ],
    },
})

TRAUMA_COMPARISONS.extend([
    {
        "id": "comp_gillies_vs_keen_approach",
        "title": "Gillies versus Keen Approach for the Zygoma",
        "table": [
            ["Route", "Extraoral temporal incision", "Intraoral buccal vestibular incision"],
            ["Instrument", "Bristow's elevator between fascia and muscle", "Monks' curved elevator, supraperiosteal"],
        ],
    },
    {
        "id": "comp_anterior_vs_lateral_nasal_injury",
        "title": "Anterior versus Lateral Nasal Injuries",
        "table": [
            ["Force", "Anterior, violent", "From the side"],
            ["Result", "Smash fracture of nasal bones, frontal process, lacrimal bones, septum; telecanthus", "Open book fracture with lateral shift; vertical septal fracture"],
        ],
    },
])

TRAUMA_CHEAT_KEY_POINTS.extend([
    "Midface treatment (Ch 32): skull fixation 6-8 weeks, IMF 3-4 weeks; zygoma surgery postponed 3-5 days (not over 2 weeks); Gillies 1927, Keen 1909; nasal fractures reduced within 7-10 days, pack 3-4 days, splint 5-7 days (OMS Reference, p561-p577).",
])

TRAUMA_CHEAT_SECTIONS["ch32"] = {
    "title": "Treatment of Midface Fractures (Ch 32): Numbers and Rules",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Skull immobilization; IMF | About **6-8 weeks**; **3-4 weeks**; none after miniplates `[p561]` |
| Dingman and Harding; Propescu and Burlibasa | **1951** compound tray; **1966** rubber catheters `[p561]` |
| Traction for | Fractures **10-14 days** old `[p562]` |
| Monomaxillary fixation | **6 weeks** `[p562]` |
| Manson maxillary energies | Low **9%**; medium **85%**; high **6%** `[p563]` |
| Zygoma surgery timing | Postpone **3-5 days**, not more than **2 weeks** `[p564]` |
| Approaches | Gilles **1927**; Keen **1909**; Quinn **1977**; towel clip **2005**; endoscopic **2008**; Swanson **2012** `[p565-p567]` |
| Gillies incision | **2-2.5 cm**, **45 degrees** to the arch; no pressure **5-7 days** `[p567-p568]` |
| ZF wiring | Holes **0.5 cm** from the ends; **26 gauge** double wire `[p570-p571]` |
| Infraorbital nerve observation | **6-12 months** `[p573]` |
| Nasal fracture repair | Within **7-10 days**; pack **3-4 days**; splint **5-7 days** `[p576-p577]` |""",
}

# ================================================================ Chapter 33
def _svg_mandible_weakness():
    body = _t(14, 18, "Mandible: areas of weakness and trajectories (OMS Reference p578-p579)", 11, "#0f172a", weight="bold")
    # schematic lateral mandible
    body += '<path d="M40,48 L70,48 L84,150 Q110,176 150,176 L260,176 Q300,176 312,150 L312,128 L150,128 L120,48" fill="#fff" stroke="#475569" stroke-width="1.6"/>'
    body += '<path d="M60,60 Q120,150 250,150" fill="none" stroke="#0369a1" stroke-width="2" stroke-dasharray="6,3"/>'
    body += _t(190, 120, "trajectories to the condyles", 8, "#0369a1")
    body += '<circle cx="55" cy="54" r="7" fill="#fecaca" stroke="#b91c1c"/>' + '<circle cx="84" cy="150" r="7" fill="#fecaca" stroke="#b91c1c"/>' + '<circle cx="300" cy="148" r="7" fill="#fecaca" stroke="#b91c1c"/>' + '<circle cx="222" cy="168" r="7" fill="#fecaca" stroke="#b91c1c"/>' + '<circle cx="150" cy="128" r="7" fill="#fecaca" stroke="#b91c1c"/>'
    body += _t(46, 38, "condylar neck", 8.5, "#b91c1c") + _t(14, 168, "angle", 8.5, "#b91c1c") + _t(262, 196, "symphysis", 8.5, "#b91c1c") + _t(170, 196, "parasymphysis", 8.5, "#b91c1c") + _t(132, 118, "alveolar-basal junction", 8, "#b91c1c")
    rows = [("Alveolar-basal junction", "line of weakness"), ("Symphysis", "union of halves in 1st year"), ("Parasymphysis", "incisive fossa, mental foramen"), ("Angle", "thick body meets thin ramus"), ("Teeth", "impacted third molar, long canine root"), ("Condylar neck", "slender: protects middle cranial fossa")]
    for j, (a, b) in enumerate(rows):
        body += _t(340, 40 + j * 24, a + ": " + b, 9)
    body += _t(340, 190, "Angle 110-140 degrees; energy 44.6-74.4 kg/m", 8.5, "#334155")
    return _svg(640, 210, body, 640)


def _svg_muscle_pull():
    body = _t(14, 18, "Muscle pull on mandibular fragments (OMS Reference p580-p581)", 11, "#0f172a", weight="bold")
    cols = [("Elevators (ramus)", ["Masseter, medial pterygoid, temporalis", "Pull up, forward, medially", "Splint the ramus: minimum displacement"], _GRN),
            ("Depressors and suprahyoids", ["Mylohyoid, geniohyoid, genioglossus, digastric", "Centripetal: back and down, medially", "Anterior segment collapses"], _RED),
            ("Lateral pterygoid", ["Medial fossa of the condyle", "Head forward and medially", "Possible lateral rotation"], _BLU)]
    for i, (h, items, pal) in enumerate(cols):
        x = 12 + i * 208
        body += _b(x, 30, 200, 30, [h], pal, 9.5)
        for j, s in enumerate(items):
            body += _t(x + 4, 80 + j * 16, s, 8.5)
    body += _b(12, 140, 300, 34, ["Bilateral canine, oblique line", "Whole anterior section back: tongue fall, airway"], _RED, 8.5)
    body += _b(328, 140, 300, 34, ["Edentulous body, bilateral", "Bucket handle: digastric and mylohyoid; stabilize early"], _AMB, 8.5)
    body += _t(14, 196, "Facial expression muscles: no effect. Line through the anterior masseter margin: depressors in front, elevators for the ramus.", 8.5)
    return _svg(640, 210, body, 640)


def _svg_mandible_classes():
    body = _t(14, 18, "Classification of mandibular fractures (OMS Reference p581-p583)", 11, "#0f172a", weight="bold")
    regions = [("Body 38%", "symphysis 16%, rest 22%", _AMB), ("Condyle 29%", "", _BLU), ("Angle 25%", "", _RED), ("Ramus 4%", "", _SLT), ("Dentoalveolar 3%", "", _GRN), ("Coronoid 1%", "", _SLT)]
    for i, (a, b, pal) in enumerate(regions):
        x = 12 + (i % 3) * 208
        y = 28 + (i // 3) * 46
        body += _b(x, y, 200, 36, [a] + ([b] if b else []), pal, 9)
    body += _b(12, 128, 620, 28, ["Kruger: simple, compound, comminuted, complicated, impacted, greenstick, pathological"], _AMB, 9)
    body += _b(12, 164, 620, 28, ["Rowe and Killey: dentoalveolar or basal bone (single, double, bilateral, multiple). Dingman and Natvig: regions"], _BLU, 9)
    body += _t(14, 210, "Location per Olson 1982; ratio mandibular : zygomatic : maxillary = 6:2:1 (Hang 1983); male to female 3:1; age 20-30 years 35%.", 8.5)
    return _svg(640, 222, body, 640)


def _svg_favorability_ao():
    body = _t(14, 18, "Favorability, Kazanjian and Converse, AO FLOSA (OMS Reference p583-p585)", 11, "#0f172a", weight="bold")
    items = [("Horizontally favorable", "alveolar margin down and forward", _GRN), ("Horizontally unfavorable", "down and backward", _RED), ("Vertically favorable", "buccal plate back and lingually", _GRN), ("Vertically unfavorable", "lingual plate back and buccally", _RED)]
    for i, (a, b, pal) in enumerate(items):
        x = 12 + (i % 2) * 312
        y = 28 + (i // 2) * 44
        body += _b(x, y, 304, 36, [a, b], pal, 9)
    kz = [("Class I", "teeth both sides", _GRN), ("Class II", "teeth one side", _AMB), ("Class III", "both fragments edentulous", _SLT)]
    for i, (a, b, pal) in enumerate(kz):
        body += _b(12 + i * 208, 120, 200, 34, [a, b], pal, 9)
    body += _b(12, 164, 620, 34, ["AO: F number (F0-F4), L site (L1-L8), O occlusion (O0-O2), S soft tissue (S0-S4), A associated (A0-A6)", "Example F0 L1 O0 S0 A0: incomplete, precanine, normal occlusion, closed, none"], _BLU, 8.5)
    body += _t(14, 216, "Grades of severity: I and II closed; III and IV open; V open with bony defect (gunshot).", 8.5)
    return _svg(640, 228, body, 640)


TRAUMA_SCHEMATICS.update({
    "trauma_ch33_applied_anatomy_mandible": _svg_mandible_weakness(),
    "trauma_ch33_muscle_action_displacement_mandibular_fractures": _svg_muscle_pull(),
    "trauma_ch33_incidence_etiology_kruger_anatomical_classification": _svg_mandible_classes(),
    "trauma_ch33_favorability_kazanjian_ao_classification": _svg_favorability_ao(),
})

TRAUMA_FLASHCARDS.update({
    "trauma_ch33_applied_anatomy_mandible": _fc([
        ("Angle curvature and energy to fracture?", "110-140 degrees; 44.6-74.4 kg/m (OMS Reference [p578])."),
        ("Trajectories do what?", "Transmit and disperse masticatory forces to the condyles, protecting the middle cranial fossa (OMS Reference [p579])."),
        ("Why is the parasymphysis weak?", "Incisive fossa and mental foramen (OMS Reference [p579])."),
        ("Condylar neck significance?", "Safety mechanism: its fracture spares the middle cranial fossa (OMS Reference [p579])."),
        ("Atrophic mandible blood supply?", "Depends on periosteum; minimal stripping (OMS Reference [p579])."),
        ("Severed IAN recovery?", "3-12 months by regeneration (OMS Reference [p580])."),
    ]),
    "trauma_ch33_muscle_action_displacement_mandibular_fractures": _fc([
        ("Centripetal muscles?", "Mylohyoid, geniohyoid, genioglossus, anterior digastric (OMS Reference [p580])."),
        ("Condylar head displacement?", "Anterior and medial, possible lateral rotation, by lateral pterygoid (OMS Reference [p580])."),
        ("Which part is well splinted?", "The ramus, by masseter and medial pterygoid (OMS Reference [p580])."),
        ("Bilateral canine fracture danger?", "Anterior section back: tongue fall and airway obstruction (OMS Reference [p580])."),
        ("Bucket handle displacement?", "Edentulous bilateral body fractures; respiratory distress; stabilize early (OMS Reference [p581])."),
    ]),
    "trauma_ch33_incidence_etiology_kruger_anatomical_classification": _fc([
        ("Ratio of mandibular, zygomatic, maxillary fractures?", "6:2:1, Hang et al. 1983 (OMS Reference [p581])."),
        ("Sex ratio and peak age?", "About 3:1 male; 35% at 20-30 years (OMS Reference [p581])."),
        ("Commonest site (Olson)?", "Body 38%, condyle 29%, angle 25% (OMS Reference [p581])."),
        ("Commonest cause?", "Vehicular accidents 43%; assault 34% (OMS Reference [p581])."),
        ("Kruger's types?", "Simple, compound, comminuted, complicated, impacted, greenstick, pathological (OMS Reference [p582])."),
        ("Greenstick fracture?", "One cortex broken, the other bent; young children (OMS Reference [p582])."),
    ]),
    "trauma_ch33_favorability_kazanjian_ao_classification": _fc([
        ("Horizontally favorable line?", "Alveolar margin downward and forward (OMS Reference [p583])."),
        ("Vertically unfavorable line?", "Lingual plate obliquely backward and buccally; medial pterygoid pulls inward (OMS Reference [p584])."),
        ("Kazanjian and Converse?", "Class I teeth both sides; II one side; III edentulous both sides (OMS Reference [p584])."),
        ("AO letters?", "F number, L location, O occlusion, S soft tissue, A associated fractures (OMS Reference [p584])."),
        ("Grades of severity?", "I and II closed; III and IV open; V open with bony defect (OMS Reference [p585])."),
        ("Example fracture formula?", "F0 L1 O0 S0 A0: incomplete, precanine, normal occlusion, closed, none (OMS Reference [p585])."),
    ]),
})

TRAUMA_PRESETS.update({
    "trauma_ch33_applied_anatomy_mandible": {
        "title": "Mandibular Anatomy Explorer",
        "types": [
            {"name": "Structure", "badge": "Archery bow", "hemodynamics": "110-140 degrees | 44.6-74.4 kg/m",
             "summary": "Horseshoe body, cortical plates and spongiosa trajectories; strongest at the center (p578)."},
            {"name": "Weak areas", "badge": "Six", "hemodynamics": "Symphysis | Parasymphysis | Angle | Condyle",
             "summary": "Alveolar-basal junction, symphysis, parasymphysis, angle, tooth sites and condylar neck (p579)."},
            {"name": "Blood supply", "badge": "Two", "hemodynamics": "IAA | Periosteum",
             "summary": "Central and peripheral supply; atrophic jaw relies on periosteum (p579)."},
            {"name": "Nerve", "badge": "IAN", "hemodynamics": "3-12 months",
             "summary": "Lip paresthesia; recovery depends on approximation, infection, fixation, no interposition (p580)."},
        ],
    },
    "trauma_ch33_muscle_action_displacement_mandibular_fractures": {
        "title": "Muscle Displacement Explorer",
        "types": [
            {"name": "Muscle action", "badge": "Centripetal", "hemodynamics": "Mylohyoid | Geniohyoid | Genioglossus | Digastric",
             "summary": "Fragments collapse posteriorly or medially; lateral pterygoid moves the condylar head (p580)."},
            {"name": "Factors", "badge": "Six", "hemodynamics": "Force | Site | Line | Muscle | Teeth | Soft tissue",
             "summary": "Ramus splinted by masseter and medial pterygoid (p580)."},
            {"name": "Symphysis and canine", "badge": "Airway", "hemodynamics": "Straight | Oblique | Bilateral",
             "summary": "Bilateral oblique canine fractures displace the anterior segment back (p580)."},
            {"name": "Edentulous", "badge": "Bucket handle", "hemodynamics": "Digastric | Mylohyoid",
             "summary": "Downward and backward angulation; respiratory distress; early stabilization (p581)."},
        ],
    },
    "trauma_ch33_incidence_etiology_kruger_anatomical_classification": {
        "title": "Mandibular Fracture Classification Explorer",
        "types": [
            {"name": "Incidence", "badge": "6:2:1", "hemodynamics": "70% | 3:1 | 20-30 years",
             "summary": "Mandibular fractures about two-thirds of facial fractures (p581)."},
            {"name": "Location", "badge": "Olson", "hemodynamics": "Body 38 | Condyle 29 | Angle 25",
             "summary": "Also ramus 4, dentoalveolar 3, coronoid 1 percent (p581)."},
            {"name": "Kruger", "badge": "Seven", "hemodynamics": "Simple | Compound | Comminuted",
             "summary": "Plus complicated, impacted, greenstick and pathological (p582)."},
            {"name": "Anatomical", "badge": "Two systems", "hemodynamics": "Rowe and Killey | Dingman and Natvig",
             "summary": "Basal bone involvement versus anatomic region (p582-p583)."},
        ],
    },
    "trauma_ch33_favorability_kazanjian_ao_classification": {
        "title": "Favorability and AO Explorer",
        "types": [
            {"name": "Horizontal", "badge": "Lateral view", "hemodynamics": "Favorable | Unfavorable",
             "summary": "Downward and forward is favorable; downward and backward is unfavorable (p583-p584)."},
            {"name": "Vertical", "badge": "Occlusal view", "hemodynamics": "Buccal plate | Lingual plate",
             "summary": "Buccal to lingual backward is favorable; lingual to buccal is unfavorable (p584)."},
            {"name": "Kazanjian", "badge": "I II III", "hemodynamics": "Both | One | None",
             "summary": "Teeth on both, one or neither side of the fracture line (p584)."},
            {"name": "AO and grades", "badge": "FLOSA", "hemodynamics": "F L O S A | Grade I-V",
             "summary": "Number, location, occlusion, soft tissue, associated fractures; grades I-V (p584-p585)."},
        ],
    },
})

TRAUMA_COMPARISONS.extend([
    {
        "id": "comp_horizontal_vs_vertical_favorability",
        "title": "Horizontally versus Vertically Favorable Angle Fractures",
        "table": [
            ["View", "Oblique lateral radiograph", "Occlusal (from above)"],
            ["Favorable line", "Alveolar margin downward and forward", "Buccal plate obliquely backward and lingually"],
            ["Unfavorable line", "Alveolar margin downward and backward", "Lingual plate obliquely backward and buccally"],
        ],
    },
    {
        "id": "comp_simple_vs_compound_mandibular_fracture",
        "title": "Simple versus Compound Mandibular Fracture (Kruger)",
        "table": [
            ["Communication", "None with exterior or interior", "Through skin, mucosa or periodontal membrane"],
            ["Typical sites", "Condyle, coronoid process, ascending ramus", "All fractures of the tooth-bearing area"],
        ],
    },
])

TRAUMA_CHEAT_KEY_POINTS.extend([
    "Mandible anatomy and classification (Ch 33): angle 110-140 degrees; 44.6-74.4 kg/m to fracture; ratio 6:2:1 (Hang 1983); body 38%, condyle 29%, angle 25% (Olson 1982); Kruger's seven types; Kazanjian and Converse Class I-III; AO FLOSA; grades I-V (OMS Reference, p578-p585).",
])

TRAUMA_CHEAT_SECTIONS["ch33"] = {
    "title": "Mandible Anatomy and Classification of Fractures (Ch 33): Numbers and Rules",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Angle curvature; energy to fracture | **110-140 degrees**; **44.6-74.4 kg/m** `[p578]` |
| Symphysis union | **1st year of life** `[p579]` |
| Severed IAN regeneration | **3-12 months** `[p580]` |
| Incidence ratio (Hang 1983) | Mandibular : zygomatic : maxillary **6:2:1**; nearly **70%** of facial fractures `[p581]` |
| Sex ratio; peak age | **3:1** male; **35%** at **20-30 years** `[p581]` |
| Single, double, multiple | **53%**, **37%**, **10%** `[p581]` |
| Olson 1982 location | Body **38%** (symphysis **16%**, rest **22%**), condyle **29%**, angle **25%**, ramus **4%**, dentoalveolar **3%**, coronoid **1%** `[p581]` |
| Etiology | Vehicular **43%**, assault **34%**, industrial **10%**, fall **7%**, sports **4%**, pathological **2%** `[p581]` |
| Kruger types | Simple, compound, comminuted, complicated, impacted, greenstick, pathological `[p582]` |
| Kazanjian and Converse | Class **I** teeth both sides; **II** one side; **III** both edentulous `[p584]` |
| AO FLOSA | F **0-4**; L **1-8**; O **0-2**; S **0-4**; A **0-6** `[p584-p585]` |
| Grades of severity | **I, II** closed; **III, IV** open; **V** open with bony defect `[p585]` |""",
}


# ================================================================ Chapter 34
def _wrap(s, n):
    out, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        out.append(cur)
    return out


def _flow(title, steps, h=150, cols=3):
    body = _t(14, 18, title, 11, "#0f172a", weight="bold")
    pals = [_GRN, _BLU, _AMB, _RED, _SLT]
    cw = 620 // cols
    n = int((cw - 16) / 4.4)
    rows = (len(steps) + cols - 1) // cols
    y = 30
    for r in range(rows):
        chunk = steps[r * cols:(r + 1) * cols]
        wrapped = [[a] + _wrap(b, n) if b else [a] for a, b in chunk]
        bh = 12 + max(len(w) for w in wrapped) * 12
        for c, lines in enumerate(wrapped):
            body += _b(12 + c * cw, y, cw - 8, bh, lines, pals[(r * cols + c) % len(pals)], 8.5)
        y += bh + 10
    return _svg(640, y + 4, body, 640)

def _svg_ch34_children():
    return _flow("Mandibular fractures in children (OMS Reference p586)", [
        ("Greenstick or crack", "no malocclusion: no fixation; fluids, soft food 10-14 days"),
        ("Deciduous or mixed dentition", "lateral compression splint, circummandibular wiring"),
        ("Multiple displaced angle or parasymphysis", "open reduction at the lower border, avoid tooth buds"),
        ("Incidence", "under 2% before the 5th year; mandible commonest"),
        ("Why fewer fractures", "sheltered, small face, soft bone, taut periosteum"),
        ("Child's advantage", "fast healing, remodeling, adapts to tooth eruption"),
    ])


def _svg_ch34_closed_open():
    return _flow("Closed versus open reduction (OMS Reference p586-p588)", [
        ("Closed: indications", "nondisplaced favorable, comminuted, atrophic edentulous, no soft tissue cover, child buds, coronoid"),
        ("Closed: method", "arch bars or wiring, IMF about 6 weeks; Gunning splint; Risdon wiring"),
        ("Table 34.1", "1844 Erich; 1847 Buck; 1943 Gordon; 1970 Spiessel; 1973 Michelet; 1978 Champy"),
        ("Open: first choice", "displaced unfavorable, multiple, midface, condylar, IMF not possible"),
        ("Open: advantages", "direct vision; stable fixation; early work"),
        ("Open: contraindicated", "GA not advisable, severe comminution, gross infection, refusal"),
    ])


def _svg_ch34_approaches():
    return _flow("Approaches to the mandible (OMS Reference p588-p591)", [
        ("Anterior vestibular", "symphysis, parasymphysis: curvilinear, mentalis cuff, mental nerves, pressure dressing"),
        ("Transbuccal", "body, angle, ramus: 3-5 mm below the mucogingival junction, not above the occlusal plane"),
        ("Risdon's extraoral", "2 cm below the lower border in Langer's lines; ramus, angle, posterior body"),
        ("Layers in Risdon's", "skin, platysma, deep cervical fascia, facial vessels, pterygomasseteric sling"),
        ("Protect", "mental nerve, buccal fat pad, marginal mandibular branch"),
        ("Closure", "layers; one layer for the transbuccal approach"),
    ])


def _svg_ch34_wiring():
    body = _t(14, 18, "Four-hole lower border transosseous wiring (OMS Reference p593-p594)", 11, "#0f172a", weight="bold")
    body += '<path d="M40,60 L300,60 L300,140 L40,140 Z" fill="#fff" stroke="#475569" stroke-width="1.6"/>'
    body += '<line x1="170" y1="52" x2="170" y2="148" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="6,3"/>'
    pts = {"1": (132, 125), "2": (132, 92), "3": (208, 125), "4": (208, 80)}
    for k, (x, y) in pts.items():
        body += f'<circle cx="{x}" cy="{y}" r="6" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>' + _t(x - 3, y + 3, k, 8, "#1e293b")
    body += '<line x1="132" y1="125" x2="208" y2="80" stroke="#0369a1" stroke-width="1.8"/><line x1="132" y1="92" x2="208" y2="125" stroke="#15803d" stroke-width="1.8"/>'
    body += _t(40, 168, "inferior border", 8.5) + _t(120, 48, "fracture", 8.5, "#b91c1c") + _t(40, 188, "holes 0.5 cm from the fracture; hole 4 just below the inferior alveolar canal", 8.5)
    for j, s in enumerate(["26-G stainless steel, two double wires", "Wire 1 to 4 and wire 2 to 3, twisted crisscross", "Check occlusion or temporary IMF first", "Remove IMF before extubation; none at once", "Sutures out day 5-7; wire stays in bone", "Upper border: Kelsey Fry, third molar socket", "Always combined with IMF"]):
        body += _t(330, 40 + j * 20, s, 9)
    return _svg(640, 204, body, 640)


def _svg_ch34_teeth():
    return _flow("Tooth in the line of fracture (OMS Reference p594-p595)", [
        ("Old concept", "extract all teeth in the line (preantibiotic era)"),
        ("Present protocol", "retain a sound, nonsubluxated, functional tooth with antibiotics"),
        ("Retained tooth care", "IOPA, antibiotics, splint if mobile, endodontics, extract if infected"),
        ("Absolute removal", "split tooth, complete subluxation, large periapical lesion, infected line"),
        ("More removal reasons", "bad periodontal status with grade 3 mobility, functionless, advanced caries, root stump"),
        ("Third molar", "keep a functionless one if it stabilizes the fracture"),
    ])


def _svg_ch34_plating():
    body = _t(14, 18, "Miniplate osteosynthesis (OMS Reference p596-p598)", 11, "#0f172a", weight="bold")
    rows = [("Plate", "0.9 mm; 4, 6, 8-16 hole; hole 2.1 mm, 30 degree bevel"), ("Screw", "self-tapping 5-15 mm; thread 2 mm; head 2.8 mm; 1 turn = 1 mm"), ("Drill", "1.6 mm, 0.4 mm smaller than the screw"), ("Champy", "2 mm by 10 mm screws with titanium plates")]
    for i, (a, b) in enumerate(rows):
        body += _b(12, 28 + i * 34, 90, 28, [a], _AMB, 9) + _t(110, 46 + i * 34, b, 9)
    sites = [("Angle", "posterior fragment, medial to the external oblique line", _BLU), ("Canine-premolar", "concavity over the mental nerve exit", _GRN), ("Symphysis", "two plates 4-5 mm apart, lower first", _RED), ("Comminuted", "longer plate, six or more screws", _SLT)]
    for i, (a, b, pal) in enumerate(sites):
        body += _b(12 + (i % 2) * 312, 170 + (i // 2) * 44, 304, 36, [a, b], pal, 8.5)
    body += _t(14, 268, "Intraoral approach; plate passive on the cortex; at least 2 screws each side; temporary IMF in multiple fractures.", 8.5)
    return _svg(640, 280, body, 640)


def _svg_ch34_compression():
    return _flow("Compression and reconstruction plates (OMS Reference p600-p604)", [
        ("Why compression", "lower border plate opens the upper border and lingual plate"),
        ("DCP (Spiessel 1972, Schilli 1977)", "pear-shaped holes, widest near the fracture; head seats on tightening"),
        ("EDCP (Schilli)", "oblique holes direct compression to the upper border"),
        ("Drawbacks", "extraoral, lengthy; metal fatigue, plate fracture, bone-end necrosis"),
        ("Reconstruction plate", "comminuted, defect, infected, severely displaced angle; load bearing"),
        ("Rules", "accurate contour, template, 1 cm from the end, 4 screws per segment"),
    ])


def _svg_ch34_edentulous():
    return _flow("Edentulous mandibular fractures (OMS Reference p602-p604)", [
        ("Multiple facial fractures", "inside out, bottom to top; mandible first"),
        ("Problems", "resorption 4 times maxilla; poor supply; little cancellous bone"),
        ("Bucket handle", "digastric and mylohyoid pull: down and back; respiratory distress; stabilize early"),
        ("Plan 1", "closed reduction, prosthesis, circummandibular wiring"),
        ("Plan 2 and 3", "titanium mesh for nonunion; primary bone graft for severe atrophy"),
        ("Nonunion", "eburnation; elephant foot; freshen ends, clear soft tissue"),
    ])


def _svg_ch34_complications():
    return _flow("Complications of mandibular fracture management (OMS Reference p604-p605)", [
        ("Rate", "up to 40% or more reported"),
        ("Early", "infection, IAN or facial nerve damage, swallowed teeth, foreign bodies, pulpitis, periodontal"),
        ("Malunion", "improper fixation, early removal, tissue entrapment"),
        ("Delayed union", "infection; osteoporosis; nutritional deficiency"),
        ("Nonunion", "eburnation: infection, poor immobilization, entrapment, radiotherapy, pathology"),
        ("Others", "sequestration, traumatic myositis ossificans (rare), scars"),
    ])


TRAUMA_SCHEMATICS.update({
    "trauma_ch34_mandibular_fractures_in_children": _svg_ch34_children(),
    "trauma_ch34_closed_reduction_and_open_reduction_indications": _svg_ch34_closed_open(),
    "trauma_ch34_surgical_approaches_to_the_mandible": _svg_ch34_approaches(),
    "trauma_ch34_transosseous_wiring_upper_and_lower_border": _svg_ch34_wiring(),
    "trauma_ch34_teeth_in_the_line_of_fracture": _svg_ch34_teeth(),
    "trauma_ch34_bone_plating_miniplate_osteosynthesis": _svg_ch34_plating(),
    "trauma_ch34_compression_and_reconstruction_plates": _svg_ch34_compression(),
    "trauma_ch34_multiple_facial_fractures_and_edentulous_mandible": _svg_ch34_edentulous(),
    "trauma_ch34_complications_of_mandibular_fracture_management": _svg_ch34_complications(),
})

TRAUMA_FLASHCARDS.update({
    "trauma_ch34_mandibular_fractures_in_children": _fc([
        ("Facial fracture incidence before 5 years?", "Under 2%; the mandible is commonest (OMS Reference [p586])."),
        ("Greenstick fracture treatment?", "Self-retentive; no fixation if no malocclusion; fluids and soft food 10-14 days (OMS Reference [p586])."),
        ("Splint in deciduous or mixed dentition?", "Lateral compression splint with circummandibular wiring (OMS Reference [p586])."),
        ("Open reduction in a child?", "Multiple displaced angle or parasymphysis fractures; lower border; avoid tooth buds (OMS Reference [p586])."),
        ("First description of mandibular fracture?", "Egyptian papyrus 1650 BC; Hippocrates described circumdental wires (OMS Reference [p586])."),
    ]),
    "trauma_ch34_closed_reduction_and_open_reduction_indications": _fc([
        ("IMF period?", "About 6 weeks; longer in old edentulous patients (OMS Reference [p587])."),
        ("Closed reduction indications?", "Nondisplaced favorable, comminuted, atrophic edentulous, no soft tissue cover, child with buds, coronoid (OMS Reference [p587])."),
        ("Edentulous splint?", "Gunning type (OMS Reference [p587])."),
        ("Open reduction first choice?", "Displaced unfavorable, multiple, midface or condylar fractures, IMF not possible (OMS Reference [p588])."),
        ("Open reduction contraindications?", "GA inadvisable, severe comminution with soft tissue loss, gross infection, refusal (OMS Reference [p588])."),
        ("1978 Champy?", "Ideal osteosynthesis lines (OMS Reference [p587])."),
    ]),
    "trauma_ch34_surgical_approaches_to_the_mandible": _fc([
        ("Degloving incision?", "Anterior vestibular approach for symphysis and parasymphysis (OMS Reference [p588])."),
        ("Transbuccal incision level?", "3-5 mm below the mucogingival junction, not above the occlusal plane (OMS Reference [p590])."),
        ("Risdon's incision?", "2 cm below the inferior border in Langer's lines (OMS Reference [p590])."),
        ("Vessels in Risdon's approach?", "Facial artery and vein clamped, divided and ligated (OMS Reference [p591])."),
        ("Landmarks?", "Corner of the mouth and eyeglobe visible (OMS Reference [p590])."),
    ]),
    "trauma_ch34_transosseous_wiring_upper_and_lower_border": _fc([
        ("Wire for transosseous wiring?", "26-G stainless steel (OMS Reference [p591])."),
        ("Upper border wiring author?", "Sir William Kelsey Fry; through the third molar socket (OMS Reference [p592])."),
        ("Lower border first hole?", "Anterior fragment, at least 0.5 cm from the fracture, away from the IAN (OMS Reference [p594])."),
        ("Hole 4?", "As high as possible, just below the inferior alveolar canal (OMS Reference [p594])."),
        ("Sutures removed?", "5th to 7th day; wires stay in the bone (OMS Reference [p594])."),
        ("Avascular bone fragment?", "Remove, unless a gap would cause nonunion: then wire as a free graft (OMS Reference [p594])."),
    ]),
    "trauma_ch34_teeth_in_the_line_of_fracture": _fc([
        ("Present protocol?", "Retain a sound, functional, nonsubluxated tooth with antibiotics (OMS Reference [p595])."),
        ("Preantibiotic era?", "All teeth in the line were extracted (OMS Reference [p595])."),
        ("Absolute removal?", "Split tooth, complete subluxation, large periapical pathology, infected line, grade 3 mobility, functionless, advanced caries, root stump (OMS Reference [p595])."),
        ("Infected fracture with a retained tooth?", "Immediate extraction (OMS Reference [p595])."),
    ]),
    "trauma_ch34_bone_plating_miniplate_osteosynthesis": _fc([
        ("Plate thickness?", "0.9 mm (OMS Reference [p597])."),
        ("Drill versus screw?", "1.6 mm drill, 0.4 mm smaller than the screw (OMS Reference [p597])."),
        ("Screws per side?", "At least two (OMS Reference [p597])."),
        ("Symphysis plates?", "Two parallel plates 4-5 mm apart, lower first (OMS Reference [p598])."),
        ("Suture dehiscence?", "Day 4 or 8; remove sutures, 15% hydrogen peroxide, mouthwashes (OMS Reference [p600])."),
        ("Infection causes?", "Too few screws, plates off the osteosynthesis lines, near apices, screws in the tooth area, poor hygiene (OMS Reference [p600])."),
    ]),
    "trauma_ch34_compression_and_reconstruction_plates": _fc([
        ("Compression plate authors?", "Spiessel 1972; Schilli 1977 (OMS Reference [p601])."),
        ("EDCP purpose?", "Oblique holes direct compression to the upper border (OMS Reference [p601])."),
        ("Reconstruction plate indications?", "Comminuted, defect, infected, severely displaced angle fractures (OMS Reference [p604])."),
        ("Reconstruction plate rules?", "1 cm from the fragment end; four screws per segment (OMS Reference [p604])."),
    ]),
    "trauma_ch34_multiple_facial_fractures_and_edentulous_mandible": _fc([
        ("Multiple facial fractures sequence?", "Inside out and bottom to top; mandible first (OMS Reference [p602])."),
        ("Edentulous resorption?", "Four times greater than in the maxilla (OMS Reference [p602])."),
        ("Elephant foot deformity?", "Radiographic eburnation in edentulous nonunion (OMS Reference [p604])."),
        ("Edentulous treatment plan?", "Prosthesis with circummandibular wiring; titanium mesh for nonunion; primary bone graft for severe atrophy (OMS Reference [p603])."),
    ]),
    "trauma_ch34_complications_of_mandibular_fracture_management": _fc([
        ("Reported complication rate?", "As high as 40% or more (OMS Reference [p604-p605])."),
        ("Commonest nerve complication?", "Lower lip anesthesia from IAN neuropraxia or neurotmesis (OMS Reference [p605])."),
        ("Eburnation?", "Rounding off and sclerosis of the bone ends in nonunion (OMS Reference [p605])."),
        ("Malunion causes?", "Improper fixation, early removal of the device, tissue entrapment (OMS Reference [p605])."),
    ]),
})

TRAUMA_PRESETS.update({
    "trauma_ch34_mandibular_fractures_in_children": {
        "title": "Child Mandibular Fracture Explorer",
        "types": [
            {"name": "Why fewer", "badge": "Under 2%", "hemodynamics": "Soft bone | Taut periosteum",
             "summary": "Sheltered, small facial mass, pliable bone (p586)."},
            {"name": "Conservative", "badge": "10-14 days", "hemodynamics": "Greenstick | Soft diet",
             "summary": "Self-retentive; no fixation without malocclusion (p586)."},
            {"name": "Splint", "badge": "Deciduous, mixed", "hemodynamics": "Lateral compression | Circummandibular",
             "summary": "Wired to the mandibular body (p586)."},
            {"name": "Open", "badge": "Rare", "hemodynamics": "Angle | Parasymphysis | Lower border",
             "summary": "Avoid damaging tooth buds (p586)."},
        ],
    },
    "trauma_ch34_closed_reduction_and_open_reduction_indications": {
        "title": "Closed and Open Reduction Explorer",
        "types": [
            {"name": "Closed", "badge": "6 weeks", "hemodynamics": "Arch bars | IMF | Gunning",
             "summary": "Simple, low cost, noninvasive (p586-p587)."},
            {"name": "Without IMF", "badge": "Body", "hemodynamics": "Risdon | Erich | Cap splint",
             "summary": "Horizontal fixation may be enough (p587-p588)."},
            {"name": "Open indications", "badge": "First choice", "hemodynamics": "Unfavorable | Multiple | Midface | Condyle",
             "summary": "Rigid fixation, early return to work (p588)."},
            {"name": "Open contraindications", "badge": "Four", "hemodynamics": "GA | Comminution | Infection | Refusal",
             "summary": "Not advisable under these conditions (p588)."},
        ],
    },
    "trauma_ch34_surgical_approaches_to_the_mandible": {
        "title": "Mandibular Approaches Explorer",
        "types": [
            {"name": "Anterior vestibular", "badge": "Degloving", "hemodynamics": "Symphysis | Mentalis | Mental nerves",
             "summary": "Curvilinear vestibular incision with a mentalis cuff (p588-p590)."},
            {"name": "Transbuccal", "badge": "Intraoral", "hemodynamics": "3-5 mm | Occlusal plane",
             "summary": "Body, angle, ramus; one-layer closure (p590)."},
            {"name": "Risdon", "badge": "Extraoral", "hemodynamics": "2 cm | Langer's lines",
             "summary": "Protects the marginal mandibular branch (p590)."},
            {"name": "Layers", "badge": "Risdon", "hemodynamics": "Platysma | Facial vessels | Sling",
             "summary": "Vessels ligated; pterygomasseteric sling divided (p591)."},
        ],
    },
    "trauma_ch34_transosseous_wiring_upper_and_lower_border": {
        "title": "Transosseous Wiring Explorer",
        "types": [
            {"name": "Principle", "badge": "26-G", "hemodynamics": "Holes | Twist | Tuck",
             "summary": "Wire across the fracture, reduced with teeth in occlusion (p591)."},
            {"name": "Upper border", "badge": "Kelsey Fry", "hemodynamics": "Third molar socket | IMF",
             "summary": "Horizontal mattress through buccal and lingual plates (p592)."},
            {"name": "Lower border", "badge": "Four hole", "hemodynamics": "Risdon | 0.5 cm | Crisscross",
             "summary": "Holes 1 to 4 with two double wires (p593-p594)."},
            {"name": "Aftercare", "badge": "Day 5-7", "hemodynamics": "Sutures | No IMF first",
             "summary": "Wires remain in the bone (p594)."},
        ],
    },
    "trauma_ch34_teeth_in_the_line_of_fracture": {
        "title": "Tooth in the Fracture Line Explorer",
        "types": [
            {"name": "Old concept", "badge": "Extract", "hemodynamics": "Preantibiotic",
             "summary": "All teeth in the line were removed (p595)."},
            {"name": "Present protocol", "badge": "Retain", "hemodynamics": "Undamaged | Functional | Antibiotics",
             "summary": "Retain sound teeth with antibiotics (p595)."},
            {"name": "Care", "badge": "Five steps", "hemodynamics": "IOPA | Splint | RCT",
             "summary": "Extract immediately if the fracture becomes infected (p595)."},
            {"name": "Remove", "badge": "Eight", "hemodynamics": "Split | Avulsed | Infected | Stump",
             "summary": "Absolute indications for removal (p595)."},
        ],
    },
    "trauma_ch34_bone_plating_miniplate_osteosynthesis": {
        "title": "Miniplate Explorer",
        "types": [
            {"name": "Advantages", "badge": "Rigid", "hemodynamics": "No IMF | Early work",
             "summary": "Soft diet, oral hygiene, airway maintained (p595-p596)."},
            {"name": "Specifications", "badge": "0.9 mm", "hemodynamics": "2 mm screw | 1.6 mm drill",
             "summary": "Self-tapping conical screws 5-15 mm (p597)."},
            {"name": "Placement", "badge": "By site", "hemodynamics": "Angle | Mental nerve | Symphysis",
             "summary": "Two plates in the symphysis, 4-5 mm apart (p597-p598)."},
            {"name": "Complications", "badge": "Two", "hemodynamics": "Dehiscence | Infection",
             "summary": "Day 4 or 8 gap; 15% hydrogen peroxide (p598-p600)."},
        ],
    },
    "trauma_ch34_compression_and_reconstruction_plates": {
        "title": "Compression and Reconstruction Plate Explorer",
        "types": [
            {"name": "Problem", "badge": "Lower border", "hemodynamics": "Upper border opens",
             "summary": "Plate on the convex surface distorts occlusion (p600-p601)."},
            {"name": "DCP", "badge": "Spiessel", "hemodynamics": "Pear-shaped holes",
             "summary": "Head seats in the widest part on tightening (p601)."},
            {"name": "EDCP", "badge": "Schilli", "hemodynamics": "Oblique holes",
             "summary": "Compression directed to the upper border (p601)."},
            {"name": "Reconstruction", "badge": "Load bearing", "hemodynamics": "1 cm | 4 screws",
             "summary": "Comminuted, defect, infected, displaced angle fractures (p604)."},
        ],
    },
    "trauma_ch34_multiple_facial_fractures_and_edentulous_mandible": {
        "title": "Edentulous Fracture Explorer",
        "types": [
            {"name": "Sequence", "badge": "Bottom up", "hemodynamics": "Inside out | Mandible first",
             "summary": "Mandible restores facial height and arch continuity (p602)."},
            {"name": "Challenges", "badge": "Atrophy", "hemodynamics": "4x resorption | Poor supply",
             "summary": "Periosteal stripping impairs osteogenesis (p602-p603)."},
            {"name": "Bucket handle", "badge": "Unstable", "hemodynamics": "Digastric | Mylohyoid",
             "summary": "Early stabilization mandatory (p603)."},
            {"name": "Nonunion", "badge": "Elephant foot", "hemodynamics": "Eburnation",
             "summary": "Freshen ends and clear tissue (p603-p604)."},
        ],
    },
    "trauma_ch34_complications_of_mandibular_fracture_management": {
        "title": "Mandibular Fracture Complications Explorer",
        "types": [
            {"name": "Early", "badge": "Five", "hemodynamics": "Infection | IAN | Foreign body",
             "summary": "Lower lip anesthesia is commonest (p605)."},
            {"name": "Malunion", "badge": "Fixation", "hemodynamics": "Early removal | Entrapment",
             "summary": "Improper fixation or early removal (p605)."},
            {"name": "Delayed union", "badge": "Local, general", "hemodynamics": "Infection | Osteoporosis",
             "summary": "Nutritional deficiency also (p605)."},
            {"name": "Nonunion", "badge": "Eburnation", "hemodynamics": "Infection | Radiotherapy",
             "summary": "Rounding off and sclerosis of the ends (p605)."},
        ],
    },
})

TRAUMA_COMPARISONS.extend([
    {
        "id": "comp_closed_vs_open_reduction_mandible",
        "title": "Closed versus Open Reduction of Mandibular Fractures",
        "table": [
            ["Strength", "Simple, low cost, noninvasive", "Direct vision, stable fixation, no IMF needed"],
            ["Used for", "Nondisplaced favorable, comminuted, atrophic edentulous, coronoid, child with tooth buds", "Displaced unfavorable, multiple, midface or condylar fractures, IMF not possible"],
        ],
    },
    {
        "id": "comp_upper_vs_lower_border_wiring",
        "title": "Upper Border versus Lower Border Transosseous Wiring",
        "table": [
            ["Route", "Intraoral, through the third molar socket (Kelsey Fry)", "Extraoral, Risdon's incision"],
            ["Used for", "Minimally displaced angle or edentulous body fractures; always with IMF", "Unfavorable displaced angle, overriding, comminuted triangular border, edentulous, malunion, nonunion"],
        ],
    },
    {
        "id": "comp_miniplate_vs_compression_plate",
        "title": "Miniplate versus Compression Plate",
        "table": [
            ["Approach", "Intraoral", "Extraoral"],
            ["Principle", "Noncompression, monocortical self-tapping screws (Champy)", "Pear-shaped holes compress the fracture (Spiessel, Schilli); bulky, metal fatigue"],
        ],
    },
])

TRAUMA_CHEAT_KEY_POINTS.extend([
    "Mandibular fracture management (Ch 34): IMF about 6 weeks; Risdon's incision 2 cm below the lower border; 26-G transosseous wire, first hole 0.5 cm from the fracture; miniplate 0.9 mm, 2 mm screws, 1.6 mm drill; symphysis plates 4-5 mm apart; complications up to 40% (OMS Reference, p586-p605).",
])

TRAUMA_CHEAT_SECTIONS["ch34"] = {
    "title": "Management of Mandibular Fractures (Ch 34): Numbers and Rules",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Facial fractures in children | Under **2%** before the **5th year** `[p586]` |
| Greenstick diet | Fluids and soft food **10-14 days** `[p586]` |
| IMF period | About **6 weeks**; longer in old edentulous patients `[p587]` |
| Table 34.1 | Erich and Austin **1844**; Buck **1847**; Gordon **1943**; Spiessel **1970**; Michelet **1973**; Champy **1978** `[p587]` |
| Transbuccal incision | **3-5 mm** below the mucogingival junction; not above the occlusal plane `[p590]` |
| Risdon's incision | **2 cm** below the inferior border, Langer's lines `[p590]` |
| Transosseous wire | **26-G** stainless steel; first hole at least **0.5 cm** from the fracture `[p591, p594]` |
| Sutures out | **5th-7th day** `[p594]` |
| Miniplate | **0.9 mm** thick; hole **2.1 mm**, **30 degree** bevel; screws **5-15 mm**, thread **2 mm**, head **2.8 mm**; drill **1.6 mm** `[p597]` |
| Symphysis plates | Two plates **4-5 mm** apart, lower first `[p598]` |
| Suture dehiscence | Day **4 or 8**; **15%** hydrogen peroxide `[p600]` |
| Compression plates | Spiessel **1972**; Schilli **1977** `[p601]` |
| Reconstruction plate | **1 cm** from the fragment end; **four** screws per segment `[p604]` |
| Edentulous resorption | **Four times** greater than the maxilla `[p602]` |
| Complication rate | Up to **40%** or more `[p604]` |""",
}

# ================================================================ Chapter 35
def _svg_ch35_classification():
    return _flow("Classification of condylar fractures (OMS Reference p606-p607)", [
        ("Incidence", "5-8% of mandibular fractures"),
        ("Rowe and Killey 1968", "intracapsular (high); extracapsular (low, subcondylar); capsule, ligament, meniscus injury; adjacent bone"),
        ("MacLennan 1952", "no displacement; deviation; displacement; dislocation (lateral pterygoid pulls anteriorly and medially)"),
        ("Wassmund I", "10-45 degrees; reduces spontaneously"),
        ("Wassmund II and III", "45-90 degrees, medial capsule tear; III: no contact, head medial and forward: open reduction"),
        ("Wassmund IV and V", "head on or forward of the eminence; vertical or oblique through the head (rare)"),
    ])


def _svg_ch35_lindhal():
    return _flow("Lindhal, Thoma, Spiessel and Schroll (OMS Reference p607-p609)", [
        ("Lindhal 1977: level", "head (vertical, compression, comminuted); neck; subcondylar"),
        ("Lindhal: fragment", "undisplaced; deviated; medial or lateral overlap; no contact"),
        ("Lindhal: head-fossa", "normal; increased joint space; meniscus torn, ruptured or herniated"),
        ("Thoma 1945", "direction of displacement; old fractures: pseudoarthrosis, ankylosis"),
        ("Spiessel and Schroll 1972", "nondisplaced; low or high neck with displacement; low or high neck with dislocation; head"),
        ("Needs", "radiographs in two planes at right angles"),
    ])


def _svg_ch35_mechanism():
    return _flow("Mechanism of condylar fractures (OMS Reference p609-p610)", [
        ("Causes", "violence, fist fight; vehicles, falls on the chin, sports, industrial"),
        ("Lateral blow", "zygomatic arch protects condyle and coronoid; arch may fracture"),
        ("Position depends on", "force direction and degree, point of impact, occlusion, edentulous state"),
        ("Chin blow", "force up and back; slender neck fractures: spares the middle cranial fossa"),
        ("Central chin blow", "bilateral neck fractures plus symphysis (countercoup)"),
        ("Occlusion and denture", "molar support and teeth in contact minimize displacement"),
    ])


def _svg_ch35_signs():
    return _flow("Clinical signs of condylar fractures (OMS Reference p611)", [
        ("Unilateral", "deviation to the involved side; contralateral posterior open bite; ipsilateral shift, possible cross bite"),
        ("Bilateral subcondylar", "anterior open bite; posterior gagging; cannot protrude"),
        ("Muscle action", "elevators: class I lever on the molars; lateral pterygoid telescopes the ramus"),
        ("Ear", "blood in the canal; persistent CSF otorrhea means middle fossa fracture"),
        ("High fracture", "no displacement; hemarthrosis separates the teeth; children: early mobilization"),
        ("Diagnosis", "clinical, confirmed by radiographs"),
    ])


def _svg_ch35_nonsurgical():
    return _flow("Nonsurgical management of condylar fractures (OMS Reference p612)", [
        ("No or minimal displacement", "restrict movement, semisolid soft diet 10-15 days, then active movement"),
        ("Deviation on opening", "mirror muscle training; class II elastics on the involved side; vertical elastics on the normal side"),
        ("Overriding with malocclusion", "elastic traction, then IMF 2-3 weeks"),
        ("Young children", "early mobilization to avoid ankylosis"),
        ("Why conservative", "avoids surgical morbidity and complications"),
        ("Residual problems", "ankylosis, malocclusion, pain, dysfunction"),
    ])


def _svg_ch35_surgery():
    return _flow("Open treatment of condylar fractures (OMS Reference p612-p616)", [
        ("Absolute indications", "dislocation into the auditory canal or middle fossa; anterior dislocation with restricted movement; bilateral with comminuted LeFort III"),
        ("Relative indications", "overriding with open bite; anteromedial displacement; painful malunion; loss of posterior teeth"),
        ("Approaches", "modified preauricular (high); postramal (subcondylar); subtemporal envelope spares the facial nerve"),
        ("Wiring", "inverted L incision; 26-G double wire; temporary IMF; immobilization 15-20 days"),
        ("Miniplate", "four-hole or two-hole plate, monocortical self-tapping screws"),
        ("Last resort", "condylectomy if replantation is not possible"),
    ])


def _svg_ch35_sequelae():
    return _flow("Malunion and pseudoarthrosis of the condyle (OMS Reference p616)", [
        ("Dysarthrosis", "deformed nonarticulating condyle from an unreduced dislocation; pain and limited movement"),
        ("Meta-arthrosis", "healed in malposition; no symptoms; functionally acceptable"),
        ("Pseudoarthrosis", "false joint; very painful; condylectomy may be required"),
    ])


TRAUMA_SCHEMATICS.update({
    "trauma_ch35_incidence_and_classification_of_condylar_fractures": _svg_ch35_classification(),
    "trauma_ch35_lindhal_thoma_spiessel_classifications": _svg_ch35_lindhal(),
    "trauma_ch35_etiology_and_mechanism_of_condylar_fractures": _svg_ch35_mechanism(),
    "trauma_ch35_diagnostic_findings_of_condylar_fractures": _svg_ch35_signs(),
    "trauma_ch35_nonsurgical_management_of_condylar_fractures": _svg_ch35_nonsurgical(),
    "trauma_ch35_surgical_correction_of_condylar_fractures": _svg_ch35_surgery(),
    "trauma_ch35_malunion_dysarthrosis_meta_arthrosis_pseudoarthrosis": _svg_ch35_sequelae(),
})

TRAUMA_FLASHCARDS.update({
    "trauma_ch35_incidence_and_classification_of_condylar_fractures": _fc([
        ("Incidence?", "5% to 8% of mandibular fractures (OMS Reference [p606])."),
        ("MacLennan's four types?", "No displacement, deviation, displacement, dislocation (OMS Reference [p606])."),
        ("Subcondylar fracture line?", "From the lowest point of the sigmoid notch, down and back below the surgical neck (OMS Reference [p606])."),
        ("Wassmund Type I?", "10-45 degrees; tends to reduce spontaneously (OMS Reference [p607])."),
        ("Wassmund Type III?", "Fragments not in contact, head medial and forward outside the capsule; open reduction (OMS Reference [p607])."),
    ]),
    "trauma_ch35_lindhal_thoma_spiessel_classifications": _fc([
        ("Lindhal requires?", "Radiographs in two planes at right angles (OMS Reference [p607])."),
        ("Head fracture types?", "Vertical, compression (mushroom), comminuted (OMS Reference [p607])."),
        ("Neck corresponds to?", "Inferior attachment of the joint capsule (OMS Reference [p607])."),
        ("Thoma 1945?", "Classified by direction of displacement (OMS Reference [p608])."),
        ("Spiessel and Schroll 1972?", "Nondisplaced; low or high neck with displacement or dislocation; head fracture (OMS Reference [p609])."),
    ]),
    "trauma_ch35_etiology_and_mechanism_of_condylar_fractures": _fc([
        ("Chin blow path?", "Upward and backward; the slender neck fractures (OMS Reference [p610])."),
        ("Central chin blow?", "Bilateral neck fractures plus symphysis fracture, countercoup (OMS Reference [p610])."),
        ("Minimal displacement when?", "Molar support and teeth in occlusion at impact (OMS Reference [p610])."),
        ("Lateral blow?", "Zygomatic arch protects the condyle but may fracture (OMS Reference [p610])."),
    ]),
    "trauma_ch35_diagnostic_findings_of_condylar_fractures": _fc([
        ("Unilateral sign?", "Deviation to the involved side; contralateral posterior open bite (OMS Reference [p611])."),
        ("Bilateral subcondylar sign?", "Anterior open bite with posterior gagging (OMS Reference [p611])."),
        ("Persistent CSF otorrhea?", "Associated middle cranial fossa fracture (OMS Reference [p611])."),
        ("Premature contact mechanism?", "Elevator pull; class I lever, fulcrum on the molars (OMS Reference [p611])."),
        ("Children?", "Early active mobilization; ankylosis risk (OMS Reference [p611])."),
    ]),
    "trauma_ch35_nonsurgical_management_of_condylar_fractures": _fc([
        ("Minimal displacement?", "Soft diet and restricted movement 10-15 days, then movement (OMS Reference [p612])."),
        ("Deviation?", "Mirror training; class II elastics involved side; vertical elastics normal side (OMS Reference [p612])."),
        ("Overriding with malocclusion?", "Elastic traction then IMF 2-3 weeks (OMS Reference [p612])."),
        ("Most condylar fractures?", "Best managed nonsurgically (OMS Reference [p612])."),
    ]),
    "trauma_ch35_surgical_correction_of_condylar_fractures": _fc([
        ("Absolute indications?", "Dislocation into the auditory canal or middle fossa; anterior dislocation with restriction; bilateral with comminuted LeFort III (OMS Reference [p612])."),
        ("Approach for subcondylar?", "Postramal (OMS Reference [p613])."),
        ("Wire?", "26-G double wire; immobilization 15-20 days (OMS Reference [p614-p615])."),
        ("Miniplate?", "Four-hole or two-hole with monocortical self-tapping screws (OMS Reference [p616])."),
        ("If replantation impossible?", "Condylectomy (OMS Reference [p616])."),
    ]),
    "trauma_ch35_malunion_dysarthrosis_meta_arthrosis_pseudoarthrosis": _fc([
        ("Dysarthrosis?", "Nonarticulating deformed condyle; pain and limited movement (OMS Reference [p616])."),
        ("Meta-arthrosis?", "Healed malposition, symptom free, functionally acceptable (OMS Reference [p616])."),
        ("Pseudoarthrosis?", "False joint, very painful; condylectomy may be required (OMS Reference [p616])."),
    ]),
})

TRAUMA_PRESETS.update({
    "trauma_ch35_incidence_and_classification_of_condylar_fractures": {
        "title": "Condylar Fracture Classification Explorer",
        "types": [
            {"name": "Incidence", "badge": "5-8%", "hemodynamics": "Direct | Indirect",
             "summary": "Condylar fractures among all mandibular fractures (p606)."},
            {"name": "Rowe and Killey", "badge": "1968", "hemodynamics": "Intracapsular | Extracapsular",
             "summary": "High, low and associated capsule, ligament, meniscus or adjacent bone injury (p606)."},
            {"name": "MacLennan", "badge": "1952", "hemodynamics": "None | Deviation | Displacement | Dislocation",
             "summary": "Dislocation pulled anteriorly and medially by the lateral pterygoid (p606)."},
            {"name": "Wassmund", "badge": "I to V", "hemodynamics": "10-45 | 45-90 | Open reduction",
             "summary": "Type III head outside the capsule: open reduction advocated (p607)."},
        ],
    },
    "trauma_ch35_lindhal_thoma_spiessel_classifications": {
        "title": "Lindhal, Thoma and Spiessel Explorer",
        "types": [
            {"name": "Lindhal", "badge": "1977", "hemodynamics": "Level | Fragment | Head-fossa",
             "summary": "Two-plane radiographs (p607-p608)."},
            {"name": "Head fractures", "badge": "Three", "hemodynamics": "Vertical | Compression | Comminuted",
             "summary": "Intracapsular, within the capsule (p607)."},
            {"name": "Thoma", "badge": "1945", "hemodynamics": "Direction of displacement",
             "summary": "Includes old fractures with pseudoarthrosis or ankylosis (p608)."},
            {"name": "Spiessel and Schroll", "badge": "1972", "hemodynamics": "Six groups",
             "summary": "Low or high neck, displacement or dislocation, head fracture (p609)."},
        ],
    },
    "trauma_ch35_etiology_and_mechanism_of_condylar_fractures": {
        "title": "Condylar Fracture Mechanism Explorer",
        "types": [
            {"name": "Causes", "badge": "Two groups", "hemodynamics": "Intentional | Unintentional",
             "summary": "Violence versus vehicles, falls, sports, industry (p609)."},
            {"name": "Lateral blow", "badge": "Arch", "hemodynamics": "Zygomatic arch",
             "summary": "Arch protects but may fracture (p610)."},
            {"name": "Chin blow", "badge": "Neck", "hemodynamics": "Up and back",
             "summary": "Slender neck spares the middle cranial fossa (p610)."},
            {"name": "Central blow", "badge": "Countercoup", "hemodynamics": "Bilateral necks | Symphysis",
             "summary": "Epileptic patients or soldiers on parade (p610)."},
        ],
    },
    "trauma_ch35_diagnostic_findings_of_condylar_fractures": {
        "title": "Condylar Fracture Signs Explorer",
        "types": [
            {"name": "Unilateral", "badge": "Deviation", "hemodynamics": "Involved side | Open bite opposite",
             "summary": "Ipsilateral shift, possible cross bite (p611)."},
            {"name": "Bilateral", "badge": "Open bite", "hemodynamics": "Anterior | Posterior gagging",
             "summary": "Cannot protrude below the pterygoid attachment (p611)."},
            {"name": "Ear", "badge": "Otorrhea", "hemodynamics": "Blood | CSF",
             "summary": "Persistent CSF leak means middle cranial fossa fracture (p611)."},
            {"name": "High fracture", "badge": "Hemarthrosis", "hemodynamics": "No displacement",
             "summary": "Teeth separated; children need early mobilization (p611)."},
        ],
    },
    "trauma_ch35_nonsurgical_management_of_condylar_fractures": {
        "title": "Condylar Nonsurgical Management Explorer",
        "types": [
            {"name": "Minimal displacement", "badge": "10-15 days", "hemodynamics": "Soft diet | Restrict",
             "summary": "No active treatment; then active movement (p612)."},
            {"name": "Deviation", "badge": "Elastics", "hemodynamics": "Mirror | Class II | Vertical",
             "summary": "Muscle training with elastics (p612)."},
            {"name": "Overriding", "badge": "IMF 2-3 weeks", "hemodynamics": "Traction then IMF",
             "summary": "Elastic traction corrects the malocclusion first (p612)."},
            {"name": "Children", "badge": "Mobilize", "hemodynamics": "Early",
             "summary": "Avoids ankylosis (p612)."},
        ],
    },
    "trauma_ch35_surgical_correction_of_condylar_fractures": {
        "title": "Condylar Open Reduction Explorer",
        "types": [
            {"name": "Absolute", "badge": "Three", "hemodynamics": "Auditory canal | Anterior | LeFort III",
             "summary": "Fracture dislocations, anterior dislocation, bilateral with LeFort III (p612)."},
            {"name": "Approaches", "badge": "Two", "hemodynamics": "Preauricular | Postramal",
             "summary": "Subtemporal envelope spares the facial nerve (p613)."},
            {"name": "Wiring", "badge": "26-G", "hemodynamics": "Inverted L | IMF | 15-20 days",
             "summary": "Reduce under direct vision; twist and bend ends (p613-p615)."},
            {"name": "Plate or condylectomy", "badge": "Options", "hemodynamics": "Four-hole | Two-hole",
             "summary": "Condylectomy if replantation is not possible (p615-p616)."},
        ],
    },
    "trauma_ch35_malunion_dysarthrosis_meta_arthrosis_pseudoarthrosis": {
        "title": "Condylar Sequelae Explorer",
        "types": [
            {"name": "Dysarthrosis", "badge": "Painful", "hemodynamics": "Deformed | Nonarticulating",
             "summary": "Unreduced fracture dislocation (p616)."},
            {"name": "Meta-arthrosis", "badge": "Symptom free", "hemodynamics": "Malposition | Functional",
             "summary": "Transformed, modified joint (p616)."},
            {"name": "Pseudoarthrosis", "badge": "False joint", "hemodynamics": "Very painful",
             "summary": "Condylectomy may be required (p616)."},
        ],
    },
})

TRAUMA_COMPARISONS.extend([
    {
        "id": "comp_intracapsular_vs_extracapsular_condylar_fracture",
        "title": "Intracapsular versus Extracapsular (Subcondylar) Condylar Fractures",
        "table": [
            ["Level", "Articular surface or above or through the anatomical neck", "From the sigmoid notch low point, down and back below the surgical neck to the upper posterior ramus"],
            ["Name", "High condylar fracture", "Low condylar or subcondylar fracture"],
        ],
    },
    {
        "id": "comp_dysarthrosis_vs_meta_arthrosis",
        "title": "Dysarthrosis versus Meta-arthrosis",
        "table": [
            ["Condyle", "Deformed, nonarticulating", "Healed in malposition, altered anatomy"],
            ["Symptoms", "Pain and limited movement", "None; functionally acceptable"],
        ],
    },
])

TRAUMA_CHEAT_KEY_POINTS.extend([
    "Condylar fractures (Ch 35): 5-8% of mandibular fractures; Wassmund 1934 Types I-V (10-45, 45-90 degrees); MacLennan 1952; Lindhal 1977; Thoma 1945; Spiessel and Schroll 1972; soft diet 10-15 days; IMF 2-3 weeks; open reduction 26-G wire, immobilization 15-20 days (OMS Reference, p606-p616).",
])

TRAUMA_CHEAT_SECTIONS["ch35"] = {
    "title": "Fractures of the Condylar Process (Ch 35): Numbers and Rules",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Incidence | **5-8%** of mandibular fractures `[p606]` |
| Rowe and Killey; MacLennan; Wassmund | **1968**; **1952**; **1934** `[p606-p607]` |
| Wassmund Type I; Type II | **10-45 degrees**; **45-90 degrees** `[p607]` |
| Lindhal; Thoma; Spiessel and Schroll | **1977**; **1945**; **1972** `[p607-p609]` |
| Nonsurgical: undisplaced | Soft diet and restricted movement **10-15 days** `[p612]` |
| Nonsurgical: overriding | Elastic traction then IMF **2-3 weeks** `[p612]` |
| Absolute indications for open surgery | Dislocation into the auditory canal or middle fossa; anterior dislocation with restriction; bilateral with comminuted LeFort III `[p612]` |
| Wiring | **26-G** double wire; immobilization **15-20 days** `[p614-p615]` |
| Miniplate | **Four-hole or two-hole**, monocortical self-tapping screws `[p616]` |
| Sequelae | Dysarthrosis, meta-arthrosis, pseudoarthrosis `[p616]` |""",
}