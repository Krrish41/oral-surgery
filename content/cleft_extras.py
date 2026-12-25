# -*- coding: utf-8 -*-
"""
Support data for Section 11 (Orofacial Clefts): original inline SVG schematics,
flashcards, classification presets, comparison pairs and cheat-sheet rows.
Imported by diagrams_data.py, interactive_data.py and cheat_sheet.py.
No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _t, _b, _line, _fc, _flow, _AMB, _RED, _BLU, _GRN, _SLT

CLEFT_SCHEMATICS = {}
CLEFT_FLASHCARDS = {}
CLEFT_PRESETS = {}
CLEFT_COMPARISONS = []
CLEFT_CHEAT_KEY_POINTS = []
CLEFT_CHEAT_SECTIONS = {}

_SKIN = "#fde8d7"
_LIP = "#f9a8b4"
_PAL = "#fecdd3"
_INK = "#475569"
_CUT = "#b91c1c"
_GAP = "#7f1d1d"


def _title(s):
    return _t(14, 18, s, 11, "#0f172a", weight="bold")


def _p(d, fill="none", stroke=_INK, width=1.6, dash=False):
    extra = ' stroke-dasharray="5,3"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{extra}/>'


def _lab(x, y, s, anchor="start", color="#334155", size=9, bold=False):
    return _t(x, y, s, size, color, anchor, "bold" if bold else "normal")


def _dot(x, y, r=3, fill=_CUT):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'


def _add(tid, svg, cards, preset_title, types):
    """Register one topic: schematic, flashcards and a classification explorer."""
    CLEFT_SCHEMATICS[tid] = svg
    CLEFT_FLASHCARDS[tid] = _fc(cards)
    CLEFT_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


def _svg_risk():
    body = _title("Recurrence risk and side ratio (OMS Reference p800)")
    rows = [("One affected child", "4%", 4), ("One affected parent", "2-4%", 4), ("Two affected children", "9%", 9),
            ("One child and one parent", "14-17%", 17)]
    for i, (name, val, w) in enumerate(rows):
        y = 36 + i * 34
        body += _lab(14, y + 15, name, size=10, bold=True)
        body += f'<rect x="180" y="{y}" width="{w * 22}" height="22" fill="#fee2e2" stroke="#b91c1c"/>'
        body += _lab(180 + w * 22 + 8, y + 15, val, size=10)
    body += _b(14, 188, 190, 36, ["Left : right : bilateral", "6 : 3 : 1"], _AMB)
    body += _b(224, 188, 190, 36, ["Male : female", "3 : 2"], _BLU)
    body += _b(434, 188, 192, 36, ["Overall incidence", "1 : 700 live births"], _GRN)
    return _svg(640, 236, body, 640)


_add("cleft_ch40_incidence_etiology", _svg_risk(), [
    ("Overall incidence?", "1:700 live births"),
    ("Side ratio left, right, bilateral?", "6:3:1"),
    ("Risk with one affected child?", "4%"),
    ("Viral teratogen?", "Rubella"),
], "Etiological Groups", [
    ("Genetic", "Syndromic", "Over 400 syndromes", "Single gene or sex-linked transmission"),
    ("Chromosomal", "Aberration", "Trisomies", "Part of wider malformation"),
    ("Teratogenic", "First trimester", "Drugs, rubella, radiation", "Avoidable exposures"),
    ("Mechanical", "Obstruction", "Amniotic rupture, crowding", "Uterine causes"),
])


def _svg_embryo():
    body = _title("Facial processes and the palate (OMS Reference p801-p802)")
    body += _p("M70,60 C90,30 230,30 250,60 C255,95 210,105 160,105 C110,105 65,95 70,60 Z", "#e0f2fe")
    body += _lab(160, 56, "frontonasal prominence", "middle", bold=True)
    for x in (118, 178):
        body += _p(f"M{x},92 C{x},140 {x+24},140 {x+24},92 Z", "#fef3c7")
    body += _p("M94,96 C80,120 90,140 112,136 C112,120 108,104 104,96 Z", "#dcfce7")
    body += _p("M226,96 C240,120 230,140 208,136 C208,120 212,104 216,96 Z", "#dcfce7")
    body += _p("M40,128 C60,108 100,130 112,156 C90,178 45,168 40,128 Z", "#fecaca")
    body += _p("M280,128 C260,108 220,130 208,156 C230,178 275,168 280,128 Z", "#fecaca")
    body += _p("M62,188 C110,226 210,226 258,188 C262,230 58,230 62,188 Z", "#e2e8f0")
    body += _lab(160, 152, "MNP", "middle", bold=True) + _lab(100, 122, "LNP", "middle", size=8) + _lab(220, 122, "LNP", "middle", size=8)
    body += _lab(68, 152, "MXP", "middle", bold=True) + _lab(252, 152, "MXP", "middle", bold=True)
    body += _lab(160, 208, "mandibular arch", "middle")
    # palate from below
    body += _p("M370,190 C370,80 420,42 480,42 C540,42 590,80 590,190 Z", _PAL)
    body += _p("M430,54 L480,112 L530,54 C512,44 448,44 430,54 Z", "#fde68a", "#b45309")
    body += _line(480, 112, 480, 190, False, _INK)
    body += _dot(480, 112, 5, "#ffffff") + '<circle cx="480" cy="112" r="5" fill="none" stroke="#475569" stroke-width="1.4"/>'
    body += _lab(480, 66, "primary palate", "middle", bold=True)
    body += _lab(430, 150, "palatine", "middle") + _lab(430, 161, "shelf", "middle")
    body += _lab(530, 150, "palatine", "middle") + _lab(530, 161, "shelf", "middle")
    body += _lab(590, 108, "incisive") + _line(586, 106, 488, 112, False)
    body += _lab(590, 120, "foramen")
    body += _lab(14, 252, "Shelves appear week 6, turn horizontal and fuse week 7; primary and secondary palate join weeks 7-10.", bold=True)
    return _svg(640, 264, body, 640)


_add("cleft_ch40_embryology", _svg_embryo(), [
    ("Weeks of face development?", "4th to 8th"),
    ("Philtrum comes from?", "Median nasal processes"),
    ("Shelves fuse when?", "7th week"),
    ("Border of primary palate?", "Incisive foramen"),
], "Embryonic Contributions", [
    ("Median nasal", "MNP", "6th week", "Philtrum, premaxilla, primary palate, columella"),
    ("Lateral nasal", "LNP", "Alae", "Failure to meet MNP causes cleft lip"),
    ("Maxillary", "MXP", "90% of palate", "Cheek, maxilla, zygoma, secondary palate"),
])


def _svg_striped_y():
    body = _title("Kernahan's striped Y (OMS Reference p805)")
    blocks = [
        ("1", "M180,40 h50 v40 h-50 Z", 205, 64), ("2", "M180,80 h50 v40 h-50 Z", 205, 104),
        ("3", "M180,120 L230,120 L320,160 L320,200 C250,200 180,170 180,120 Z", 232, 160),
        ("4", "M410,40 h50 v40 h-50 Z", 435, 64), ("5", "M410,80 h50 v40 h-50 Z", 435, 104),
        ("6", "M460,120 L410,120 L320,160 L320,200 C390,200 460,170 460,120 Z", 408, 160),
        ("7", "M295,200 h50 v30 h-50 Z", 320, 220), ("8", "M295,230 h50 v30 h-50 Z", 320, 250),
        ("9", "M295,260 h50 v34 h-50 Z", 320, 282),
    ]
    for n, d, x, y in blocks:
        body += _p(d, "#fde68a", "#b45309")
        body += _lab(x, y, n, "middle", "#0f172a", 12, True)
    body += '<circle cx="320" cy="200" r="6" fill="#ffffff" stroke="#475569" stroke-width="1.5"/>'
    body += _lab(150, 64, "lip", "end", bold=True) + _lab(150, 104, "alveolus", "end", bold=True)
    body += _lab(150, 150, "hard palate before", "end") + _lab(150, 161, "incisive foramen", "end")
    body += _lab(360, 232, "hard palate behind the foramen (7, 8)")
    body += _lab(360, 282, "soft palate (9)")
    body += _lab(320, 56, "incisive foramen", "middle") + _line(320, 62, 320, 190)
    body += _lab(205, 34, "Right", "middle", bold=True) + _lab(435, 34, "Left", "middle", bold=True)
    body += _lab(14, 316, "Shade the blocks involved. Millard added nasal floor triangles; Elsahy added pharynx (12) and premaxilla (13).", bold=True)
    return _svg(640, 328, body, 640)


_add("cleft_ch40_classification_syndromes", _svg_striped_y(), [
    ("Blocks for lip?", "1 and 4"),
    ("Soft palate block?", "9"),
    ("Veau group III?", "Complete unilateral cleft"),
    ("Commonest syndrome?", "Van der Woude's"),
], "Veau Groups", [
    ("Group I", "Soft palate", "Secondary", "Cleft of soft palate only"),
    ("Group II", "Hard and soft", "Secondary", "Up to the incisive foramen"),
    ("Group III", "Unilateral", "Complete", "Uvula to foramen, then one side of alveolus"),
    ("Group IV", "Bilateral", "Complete", "Bilateral alveolar cleft"),
])


def _svg_problems():
    return _flow("What the cleft disturbs (OMS Reference p806-p808)", [
        ("Lip and nose", "lost orbicularis sphincter; flared low ala; short columella"),
        ("Feeding", "no negative pressure; spoon feed upright and burp"),
        ("Hearing", "tube fails to open; otitis media 22-88%"),
        ("Speech", "velopharyngeal incompetence; p b t d k g"),
        ("Teeth", "missing, extra, malposed; cleft between lateral and canine"),
        ("Growth", "hypoplastic maxilla, pseudoprognathism"),
    ])


_add("cleft_ch40_problems_feeding_speech", _svg_problems(), [
    ("Why ear infections?", "Levator and tensor cannot open the auditory tube"),
    ("Cause of nasal speech?", "Velopharyngeal incompetence"),
    ("Preferred feeding?", "Spoon feeding, upright"),
    ("Pierre Robin features?", "Cleft palate, micrognathia, glossoptosis"),
], "Problem Areas", [
    ("Feeding", "Sucking", "Swallow normal", "Special nipples or spoon"),
    ("Speech", "VPI", "Hypernasal", "Early therapy"),
    ("Hearing", "Middle ear", "22-88%", "Ear tubes"),
    ("Dental", "Alveolus", "Lateral-canine", "Orthodontics and grafting"),
])


def _svg_timeline():
    return _flow("Cleft care by age (OMS Reference p808-p809)", [
        ("16 weeks in utero", "ultrasound diagnosis"),
        ("Birth to 3 months", "counselling, hearing test, NAM"),
        ("10-12 weeks", "lip repair and tip rhinoplasty"),
        ("Before 6-12 months", "palate repair, veloplasty, ear tubes"),
        ("3-6 years", "speech therapy, fistula repair"),
        ("5-7 years", "lip and nose revision, pharyngeal surgery"),
        ("Mixed dentition", "expansion, protraction, bone graft"),
        ("After growth", "orthognathic surgery, implants; rhinoplasty after 21"),
    ], cols=4)


_add("cleft_ch40_management_protocol", _svg_timeline(), [
    ("Lip repair age?", "10-12 weeks (3-6 months in India)"),
    ("Palate repair age?", "Before 6-12 months"),
    ("Orthognathic surgery when?", "End of growth"),
    ("Final rhinoplasty?", "After 21 years"),
], "Stages of Care", [
    ("Infancy", "0-1 year", "NAM, lip, palate", "Primary surgery"),
    ("Childhood", "3-7 years", "Speech, revision", "Secondary care"),
    ("Mixed dentition", "7-12 years", "Expansion, graft", "Orthodontics"),
    ("Adulthood", "After growth", "Jaw surgery, implants", "Final revision"),
])


def _svg_nam():
    body = _title("Nasoalveolar moulding appliance (OMS Reference p809-p810)")
    body += _p("M150,220 C150,90 230,56 320,56 C410,56 490,90 490,220 L440,220 C440,130 390,104 320,104 C250,104 200,130 200,220 Z", _PAL)
    body += _p("M284,56 L306,56 L312,106 L292,108 Z", _GAP, _GAP)
    body += _p("M176,220 C176,112 240,82 320,82 C400,82 464,112 464,220", stroke="#1d4ed8", width=12)
    # nasal stent
    body += _p("M292,80 C280,60 272,48 278,34 C284,24 298,28 296,40", stroke="#1d4ed8", width=5)
    # tapes
    body += _p("M230,104 L96,70", stroke="#15803d", width=4) + _p("M414,104 L548,70", stroke="#15803d", width=4)
    body += _lab(20, 58, "adhesive tape to cheek", color="#15803d", bold=True)
    body += _lab(548, 58, "tape to cheek", "middle", "#15803d")
    body += _lab(356, 34, "nasal stent from labial flange", color="#1d4ed8", bold=True) + _line(354, 34, 300, 36, False)
    body += _lab(20, 140, "alveolar segment") + _line(104, 137, 206, 128, False)
    body += _lab(516, 160, "clear resin plate,", color="#1d4ed8") + _lab(516, 172, "modified weekly") + _line(512, 158, 462, 160, False)
    body += _lab(320, 130, "alveolar cleft", "middle") + _line(312, 120, 302, 108, False)
    body += _lab(14, 244, "Ideal in the first 2-3 months. Bilateral: place premaxilla first, then add two stents and a prolabial band.", bold=True)
    return _svg(640, 256, body, 640)


_add("cleft_ch40_nam", _svg_nam(), [
    ("Who introduced NAM?", "Grayson et al., 1993"),
    ("Ideal period?", "First 2-3 months"),
    ("Bilateral columella gain?", "From 0-2 mm to 4-7 mm"),
    ("Review interval?", "Weekly"),
], "NAM Aims", [
    ("Unilateral", "Alignment", "Alar base", "Less tension, less dissection"),
    ("Bilateral", "Lengthening", "Premaxilla", "Columella and prolabium elongated"),
])


def _svg_graft():
    body = _title("Secondary alveolar bone graft (OMS Reference p810-p812)")
    body += _p("M80,80 C200,52 440,52 560,80 L540,150 C430,130 210,130 100,150 Z", "#f5e6c8")
    body += _p("M414,60 L452,63 L444,143 L420,141 Z", "#bbf7d0", "#15803d")
    for x in (114, 156, 198, 240, 282, 328, 376, 462, 506):
        body += _p(f"M{x},146 h30 v34 h-30 Z", "#ffffff")
    body += '<ellipse cx="478" cy="100" rx="12" ry="26" fill="#ffffff" stroke="#b91c1c" stroke-width="2" transform="rotate(16 478 100)"/>'
    body += _lab(496, 94, "unerupted", color=_CUT, bold=True) + _lab(496, 106, "canine, root") + _lab(496, 118, "1/3 to 1/2")
    body += _lab(320, 104, "iliac crest graft", "middle", "#15803d", 10, True) + _line(366, 104, 424, 104)
    body += _lab(14, 208, "Age 9-12 years. Expansion done 6 months before; extractions 6 weeks before.", bold=True)
    body += _lab(14, 224, "Review 15 days, 1 month, 3 months; orthodontics from 6 weeks; retain 6-12 months.")
    return _svg(640, 236, body, 640)


_add("cleft_ch40_alveolar_graft_orthodontics", _svg_graft(), [
    ("Ideal age?", "9-12 years"),
    ("Donor?", "Iliac crest"),
    ("Primary grafting problem?", "Restricts maxillary growth"),
    ("Tooth guiding timing?", "Permanent canine"),
], "Graft Timing", [
    ("Primary", "Before 3 years", "Growth restriction", "Given up"),
    ("Secondary", "9-12 years", "Canine eruption", "Current protocol"),
])


def _lip_base(body):
    body += _p("M80,60 C140,40 210,48 232,66 C240,100 238,130 224,152 C190,142 150,150 100,200 C70,190 60,110 80,60 Z", _SKIN)
    body += _p("M300,64 C330,46 400,44 430,66 C460,110 450,190 420,200 C370,168 320,156 286,158 C296,130 298,100 300,64 Z", _SKIN)
    body += _p("M100,200 C150,150 190,142 224,152 C228,162 224,170 216,176 C180,168 140,190 118,214 Z", _LIP)
    body += _p("M286,158 C320,156 370,168 420,200 L404,214 C368,188 326,176 292,180 C284,174 282,166 286,158 Z", _LIP)
    return body


def _svg_millard():
    body = _title("Millard's rotation advancement: markings (OMS Reference p812-p814)")
    body = _lip_base(body)
    body += _p("M194,149 C206,120 204,96 176,82", stroke=_CUT, width=2.4)
    body += _p("M300,156 C296,126 294,104 306,86 C318,74 340,70 352,78", stroke=_CUT, width=2.4)
    for x, y, lab, dx, dy in ((142, 162, "2", -10, -4), (168, 152, "1", -2, -8), (194, 149, "3", 8, -6),
                              (176, 82, "4", -12, -2), (300, 156, "3'", -17, -4), (306, 86, "4'", 10, 4), (352, 78, "5'", 8, 4)):
        body += _dot(x, y)
        body += _lab(x + dx, y + dy, lab, "middle", "#0f172a", 11, True)
    body += _lab(208, 92, "C", "middle", "#1d4ed8", 14, True)
    body += _lab(150, 232, "medial side: rotate down", "middle", bold=True)
    body += _lab(372, 232, "lateral side: advance", "middle", bold=True)
    body += _lab(468, 66, "2-1-3: Cupid's bow") + _lab(468, 84, "3 to 4: rotation incision")
    body += _lab(468, 102, "3'-4': advancement flap") + _lab(468, 120, "4'-5': mobilises flap")
    body += _lab(468, 138, "3-4 equals 3'-4'", bold=True) + _lab(468, 156, "C: lengthens columella", color="#1d4ed8")
    body += _lab(14, 256, "Close mucosa, muscle (orbicularis oris) and skin; key stitch puts the flap into the backcut.", bold=True)
    return _svg(640, 268, body, 640)


_add("cleft_ch40_unilateral_lip_repair", _svg_millard(), [
    ("Rule of 10?", "10 weeks, 10 g Hb, 10 lb"),
    ("Flap C?", "Lengthens the columella"),
    ("Critical muscle?", "Orbicularis oris"),
    ("Skin suture?", "6/0 ethilon"),
], "Repair Elements", [
    ("Rotation", "Medial", "Downwards", "Level the Cupid's bow"),
    ("Advancement", "Lateral", "Medially", "Fills the rotation gap"),
    ("Flap C", "Columella", "Backcut", "Adds length and nostril sill"),
])


def _svg_bilateral():
    body = _title("Bilateral cleft lip: parts and marking points (OMS Reference p815-p817)")
    body += _p("M90,58 C130,44 180,48 204,70 C212,110 210,140 196,158 C160,150 120,160 90,196 C70,170 68,90 90,58 Z", _SKIN)
    body += _p("M550,58 C510,44 460,48 436,70 C428,110 430,140 444,158 C480,150 520,160 550,196 C570,170 572,90 550,58 Z", _SKIN)
    body += _p("M278,52 C300,44 340,44 362,52 C378,100 376,136 360,156 C340,166 300,166 280,156 C264,136 262,100 278,52 Z", _SKIN)
    body += _p("M280,156 C300,150 340,150 360,156 C356,172 340,180 320,176 C300,180 284,172 280,156 Z", _LIP)
    body += _p("M90,196 C120,160 160,150 196,158 C198,170 190,178 180,182 C150,178 124,194 106,212 Z", _LIP)
    body += _p("M550,196 C520,160 480,150 444,158 C442,170 450,178 460,182 C490,178 516,194 534,212 Z", _LIP)
    body += _p("M292,60 C286,96 288,132 296,154", stroke=_CUT, width=2, dash=True)
    body += _p("M348,60 C354,96 352,132 344,154", stroke=_CUT, width=2, dash=True)
    body += _dot(320, 156) + _lab(320, 148, "C", "middle", "#0f172a", 11, True)
    body += _dot(340, 154) + _lab(344, 144, "B", "middle", "#0f172a", 11, True)
    body += _dot(196, 76) + _lab(186, 74, "A", "middle", "#0f172a", 11, True)
    body += _dot(194, 156) + _lab(186, 148, "B", "middle", "#0f172a", 11, True)
    body += _lab(320, 100, "prolabium", "middle", bold=True)
    body += _lab(258, 120, "forked", "end", _CUT) + _lab(258, 131, "flap", "end", _CUT) + _line(260, 122, 290, 122)
    body += _lab(320, 200, "central premaxilla behind: unattached to either maxilla", "middle")
    body += _lab(14, 232, "Prolabium gives the central height; vermilion ridge comes from the sides; B is 3 mm lateral to C.", bold=True)
    body += _lab(14, 248, "Bank forked flaps in the nostril floor; lengthen the columella at 2-3 years.")
    return _svg(640, 260, body, 640)


_add("cleft_ch40_bilateral_lip_repair", _svg_bilateral(), [
    ("Central lip height from?", "Prolabium"),
    ("Flap C rule?", "Never cross the columellar midline"),
    ("Forked flaps used when?", "2-3 years"),
    ("Staged second side?", "3-4 months later"),
], "Bilateral Repair Methods", [
    ("Straight line", "Simple", "Satisfactory", "Least dissection"),
    ("Veau", "Older", "Lateral lip repair", "Once popular"),
    ("Millard", "Rotation", "More pleasing", "Flap C kept on its side"),
])


def _svg_palate():
    body = _title("Palatal repair on greater palatine flaps (OMS Reference p819-p820)")
    for ox, closed in ((0, False), (320, True)):
        body += _p(f"M{60+ox},236 C{60+ox},90 {100+ox},42 {160+ox},42 C{220+ox},42 {260+ox},90 {260+ox},236 Z", _PAL)
        for x, y in ((70, 190), (74, 154), (86, 118), (106, 86), (214, 86), (234, 118), (246, 154), (250, 190)):
            body += _p(f"M{x+ox-5},{y-7} h10 v14 h-10 Z", "#ffffff")
        if not closed:
            body += _p(f"M{150+ox},72 C{136+ox},130 {130+ox},190 {134+ox},236 L{186+ox},236 C{190+ox},190 {184+ox},130 {170+ox},72 C{166+ox},64 {154+ox},64 {150+ox},72 Z", _GAP, _GAP)
            body += _p(f"M{150+ox},62 C{112+ox},90 {94+ox},150 {98+ox},206", stroke=_CUT, width=2, dash=True)
            body += _p(f"M{170+ox},62 C{208+ox},90 {226+ox},150 {222+ox},206", stroke=_CUT, width=2, dash=True)
            body += _dot(112 + ox, 192, 5, "#b91c1c") + _dot(208 + ox, 192, 5, "#b91c1c")
            body += _lab(160 + ox, 256, "cleft, incisions, palatine vessels", "middle", bold=True)
        else:
            body += _line(160 + ox, 66, 160 + ox, 232, False, _INK)
            for y in range(78, 232, 17):
                body += _line(152 + ox, y, 168 + ox, y, False, "#1d4ed8")
            body += _p(f"M{98+ox},120 C{90+ox},150 {92+ox},180 {98+ox},206", stroke="#ea580c", width=5)
            body += _p(f"M{222+ox},120 C{230+ox},150 {228+ox},180 {222+ox},206", stroke="#ea580c", width=5)
            body += _lab(160 + ox, 256, "midline closure, raw areas granulate", "middle", bold=True)
    body += _lab(14, 280, "Three layers: nasal mucosa, muscle, oral mucosa. Pushback 1-2 cm. Never give up length for closure.", bold=True)
    return _svg(640, 292, body, 640)


_add("cleft_ch40_palate_repair", _svg_palate(), [
    ("Flap vessels?", "Greater palatine"),
    ("Four flap repair?", "Wardill"),
    ("Pushback distance?", "1-2 cm"),
    ("Diet after surgery?", "Strained liquids for 10 days"),
], "Palatoplasty", [
    ("Langenbeck", "Flaps", "Greater palatine", "Lateral releasing incisions"),
    ("Veau", "1931", "Pushback", "Modified Langenbeck"),
    ("Wardill", "Four flap", "1933-37", "Lengthens the palate"),
])


CLEFT_COMPARISONS.extend([
    {"id": "comp_cleft_unilateral_vs_bilateral", "title": "Unilateral versus Bilateral Cleft Deformity",
     "table": [["Columella", "Deviated to non-cleft side", "Extremely short"], ["Premaxilla", "Deviated", "Protruding"]]},
    {"id": "comp_lip_vs_palate_timing", "title": "Cleft Lip versus Cleft Palate Repair",
     "table": [["Age", "10-12 weeks", "Before 6-12 months"], ["Key muscle", "Orbicularis oris", "Levator palatini"]]},
])

CLEFT_CHEAT_KEY_POINTS.append(
    "Cleft lip and palate (Ch 40): 1:700; left:right:bilateral 6:3:1; rule of 10 (10 weeks, 10 g, 10 lb); "
    "palate before 6-12 months; NAM in the first 2-3 months; alveolar graft 9-12 years from iliac crest (OMS Reference, p799-p821).")

CLEFT_CHEAT_SECTIONS["ch40"] = {
    "title": "Cleft Lip and Palate (Ch 40): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Incidence | **1:700** non-syndromic; Vellore **1:639** `[p800]` |
| Recurrence risk | Child **4%**, two children **9%**, child and parent **14-17%** `[p800]` |
| Palate development | Shelves **6th** week, fuse **7th** week `[p802]` |
| Classifications | Davis and Ritchie **1922**, Veau **1931**, Rome **1967**, Kernahan Y `[p804-p805]` |
| Commonest syndrome | **Van der Woude's** `[p806]` |
| NAM | Grayson **1993**; first **2-3 months** `[p809]` |
| Rule of 10 | **10 weeks, 10 g Hb, 10 lb** `[p812]` |
| Lip technique | Millard rotation advancement **1955** `[p813]` |
| Palate | Langenbeck, Veau **1931**, Wardill **1933-37** `[p819]` |
| Alveolar graft | **9-12 years**, iliac crest `[p810-p812]` |""",
}
