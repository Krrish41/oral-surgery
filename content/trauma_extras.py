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
