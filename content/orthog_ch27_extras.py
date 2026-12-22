# -*- coding: utf-8 -*-
"""Chapter 27 (Osteotomy Procedures): diagrams, flashcards, presets, cheat rows.
Loaded at the end of orthog_extras.py. Original inline SVG only."""
from content.orthog_extras import (
    _add, _flow, _svg, _t, _b, _line, _title, _path, _dot, _GRN, _BLU, _AMB, _RED, _SLT,
    ORTHOG_COMPARISONS, ORTHOG_CHEAT_KEY_POINTS, ORTHOG_CHEAT_SECTIONS,
)

_BONE = "#475569"
_CUT = "#b91c1c"


def _mandible(dx=0, dy=0):
    """Side view of a mandible, chin to the left, condyle at the right."""
    d = (f"M{80+dx},{150+dy} L{300+dx},{150+dy} Q{330+dx},{146+dy} {340+dx},{120+dy} L{356+dx},{50+dy} "
         f"L{376+dx},{92+dy} Q{394+dx},{70+dy} {396+dx},{46+dy} Q{420+dx},{30+dy} {436+dx},{52+dy} "
         f"L{420+dx},{180+dy} Q{416+dx},{220+dy} {380+dx},{226+dy} L{110+dx},{236+dy} Q{74+dx},{232+dy} {66+dx},{204+dy} Z")
    out = _path(d, _BONE, 2.2, fill="#ffffff")
    for x in range(96, 300, 26):
        out += f'<rect x="{x+dx}" y="{128+dy}" width="20" height="22" rx="4" fill="#ffffff" stroke="{_BONE}" stroke-width="1.4"/>'
    out += f'<circle cx="{176+dx}" cy="{196+dy}" r="6" fill="none" stroke="#0369a1" stroke-width="2"/>'
    out += _path(f"M{176+dx} {196+dy} Q{300+dx} {200+dy} {384+dx} {134+dy}", "#0369a1", 1.4, dash=True)
    return out


def _maxilla(dx=0, dy=0):
    """Frontal maxilla with nasal aperture and teeth."""
    out = _path(f"M{100+dx},{60+dy} Q{150+dx},{30+dy} {230+dx},{46+dy} Q{320+dx},{20+dy} {410+dx},{46+dy} "
                f"Q{490+dx},{30+dy} {540+dx},{60+dy} L{500+dx},{190+dy} Q{320+dx},{230+dy} {140+dx},{190+dy} Z", _BONE, 2, fill="#ffffff")
    out += _path(f"M{320+dx},{54+dy} Q{274+dx},{84+dy} {284+dx},{112+dy} Q{320+dx},{128+dy} {356+dx},{112+dy} Q{366+dx},{84+dy} {320+dx},{54+dy}", _BONE, 2, fill="#f1f5f9")
    for i in range(12):
        x = 170 + i * 25 + dx
        out += f'<rect x="{x}" y="{190+dy + (8 if 2 < i < 9 else 0)}" width="21" height="28" rx="5" fill="#ffffff" stroke="{_BONE}" stroke-width="1.4"/>'
    return out


def _svg_pedicles():
    body = _title("Blood supply that permits osteotomy (OMS Reference p450)")
    body += _maxilla()
    body += _path("M110 150 Q320 176 530 150", _CUT, 2.4, dash=True)
    for x in (190, 250, 390, 450):
        body += _line(x, 252, x, 224, color="#15803d")
    body += _b(120, 258, 400, 34, ["Intact palatal and labial soft tissue pedicle keeps the segment alive"], _GRN, 9.5)
    return _svg(640, 304, body)


def _svg_body():
    body = _title("Mandibular body osteotomies (OMS Reference p452-p454)")
    body += _mandible(30, 0)
    body += _path("M170 124 L166 240", _CUT, 3, dash=True)
    body += _path("M284 124 L284 236", "#b45309", 3, dash=True)
    body += _path("M104 124 L100 240", "#15803d", 3, dash=True)
    body += _b(466, 60, 164, 44, ["Midsymphysis", "widen or narrow"], _GRN, 9.5)
    body += _b(466, 118, 164, 44, ["Anterior body", "before mental foramen"], _RED, 9.5)
    body += _b(466, 176, 164, 44, ["Posterior body", "behind mental foramen"], _AMB, 9.5)
    body += _t(206, 260, "circle: mental foramen; dashed blue: inferior alveolar canal", 9, "#0369a1", "middle")
    return _svg(640, 274, body)


def _svg_subapical():
    body = _title("Anterior subapical osteotomy (OMS Reference p455)")
    body += _path("M140 90 Q320 40 500 90 L470 250 Q320 290 170 250 Z", _BONE, 2.2, fill="#ffffff")
    for i in range(8):
        x = 216 + i * 26
        body += f'<rect x="{x}" y="{78 - (8 if 1 < i < 6 else 0)}" width="22" height="34" rx="5" fill="#ffffff" stroke="{_BONE}" stroke-width="1.5"/>'
        body += _path(f"M{x+6} {108} L{x+11} 150 L{x+16} 108", _BONE, 1.2)
    body += _path("M212 60 L212 170 L426 170 L426 60", _CUT, 3, dash=True)
    body += _line(319, 150, 319, 170, arrow=False, color="#0369a1")
    body += _b(436, 130, 180, 40, ["About 5 mm", "below the apices"], _BLU, 9.5)
    body += _b(30, 130, 160, 40, ["Vertical cuts at", "premolar sockets"], _AMB, 9.5)
    body += _b(160, 292, 320, 30, ["Close in two layers; miniplate fixation"], _SLT, 9.5)
    return _svg(640, 334, body)


def _svg_genio():
    body = _title("Sliding augmentation genioplasty (OMS Reference p457-p458)")
    body += _path("M160 40 L330 40 L338 150 Q356 180 342 216 L322 250 Q260 268 210 250 L170 160 Z", _BONE, 2.2, fill="#ffffff")
    body += _path("M232 40 Q250 110 280 146", _BONE, 2)
    body += _path("M196 184 L352 184", _CUT, 3, dash=True)
    body += _path("M212 190 L392 190 Q402 214 374 252 Q310 270 244 256 Z", "#15803d", 2.4, dash=True)
    body += _line(300, 226, 370, 226, color="#15803d")
    body += _t(282, 150, "canine apex", 9, "#0f172a", "middle")
    body += _b(420, 60, 200, 44, ["Cut 4 to 5 mm below", "canine apices"], _RED, 9.5)
    body += _b(420, 118, 200, 44, ["Advance up to", "8 to 12 mm"], _GRN, 9.5)
    body += _b(420, 176, 200, 44, ["Pedicle: geniohyoid,", "lingual periosteum"], _BLU, 9.5)
    body += _b(420, 234, 200, 34, ["Two wires or two miniplates"], _SLT, 9.5)
    return _svg(640, 282, body)


def _svg_subsigmoid():
    body = _title("Extraoral ramus cuts (OMS Reference p461-p463)")
    body += _mandible(0, 10)
    body += _path("M388 68 L386 234", _CUT, 3, dash=True)
    body += _path("M390 74 L424 168", "#15803d", 3, dash=True)
    body += _path("M388 70 Q396 116 340 122", "#b45309", 3, dash=True)
    body += _dot(372, 138, "#0f172a", 5)
    body += _b(462, 56, 168, 40, ["Vertical: to lower", "border before angle"], _RED, 9.5)
    body += _b(462, 106, 168, 40, ["Oblique: to", "posterior border"], _GRN, 9.5)
    body += _b(462, 156, 168, 40, ["C-shaped: to", "anterior border"], _AMB, 9.5)
    body += _b(462, 206, 168, 40, ["Dot: Behrman's bump", "cut behind foramen"], _SLT, 9.5)
    return _svg(640, 260, body)


def _svg_ivro():
    body = _title("IVRO set back (OMS Reference p464)")
    body += _mandible(0, 10)
    body += _path("M386 68 Q396 150 380 236", _CUT, 3, dash=True)
    body += _line(250, 108, 300, 108, color="#15803d")
    body += _b(462, 70, 168, 44, ["Sigmoid notch to", "angle region"], _RED, 9.5)
    body += _b(462, 128, 168, 44, ["Proximal segment", "lies lateral"], _BLU, 9.5)
    body += _b(462, 186, 168, 44, ["IMF with splint,", "intraosseous wire"], _GRN, 9.5)
    return _svg(640, 260, body)


def _svg_bsso():
    body = _title("Sagittal split cuts (OMS Reference p466)")
    body += _mandible(0, 10)
    body += _path("M402 126 L362 126", "#0369a1", 3, dash=True)
    body += _path("M362 126 Q334 150 262 152", _CUT, 3, dash=True)
    body += _path("M262 152 L262 240", "#b45309", 3, dash=True)
    body += _b(456, 66, 174, 44, ["1. Medial cut 2 mm", "above the bundle"], _BLU, 9.5)
    body += _b(456, 124, 174, 44, ["2. Down anterior border", "to second molar"], _RED, 9.5)
    body += _b(456, 182, 174, 44, ["3. Vertical buccal cut,", "both cortices below"], _AMB, 9.5)
    body += _t(220, 274, "set back: by second molar; major advancement: premolar region", 9, "#0f172a", "middle")
    return _svg(640, 290, body)


def _svg_posterior_max():
    body = _title("Posterior maxillary osteotomy (OMS Reference p473-p474)")
    body += _maxilla()
    body += _path("M400 150 L514 146", _CUT, 3, dash=True)
    body += _path("M400 150 L396 228", _CUT, 3, dash=True)
    body += _b(60, 252, 250, 34, ["Horizontal cut 5 mm above apices"], _RED, 9.5)
    body += _b(330, 252, 250, 34, ["Pedicle: palatal mucosa"], _GRN, 9.5)
    return _svg(640, 298, body)


def _svg_anterior_max():
    body = _title("Anterior maxillary osteotomy (OMS Reference p471)")
    body += _maxilla()
    body += _path("M242 228 L240 150 Q284 132 320 140 Q356 132 400 150 L398 228", _CUT, 3, dash=True)
    body += _line(320, 140, 320, 214, arrow=False, color="#0369a1", dash=True)
    body += _b(30, 252, 190, 44, ["Vertical cuts at", "premolar extraction site"], _AMB, 9.5)
    body += _b(230, 252, 190, 44, ["Horizontal cut 5 mm", "above canine apex"], _RED, 9.5)
    body += _b(430, 252, 190, 44, ["Midline split", "if width must change"], _BLU, 9.5)
    return _svg(640, 308, body)


def _svg_lefort():
    body = _title("Le Fort I superior repositioning (OMS Reference p477-p481)")
    body += _maxilla()
    body += _path("M128 150 Q230 164 284 120 M356 120 Q410 164 512 150", _CUT, 3, dash=True)
    body += _path("M124 130 Q230 142 282 100 M358 100 Q410 142 516 130", "#b45309", 2.4, dash=True)
    for x in (246, 394, 150, 490):
        body += f'<rect x="{x-5}" y="124" width="10" height="42" rx="3" fill="#94a3b8" stroke="#334155"/>'
    body += _line(590, 190, 590, 120, color="#15803d")
    body += _b(40, 252, 270, 44, ["Remove the strip between the cuts;", "move up, under 5 mm"], _RED, 9.5)
    body += _b(330, 252, 270, 44, ["Plates: piriform aperture and", "zygomatic buttress"], _SLT, 9.5)
    return _svg(640, 308, body)


def _svg_horseshoe():
    body = _title("Horseshoe osteotomy, palatal view (OMS Reference p481)")
    body += _path("M190 240 L190 130 C190 20 450 20 450 130 L450 240 Z", _BONE, 2.2, fill="#ffffff")
    body += _path("M236 240 L236 140 C236 70 404 70 404 140 L404 240", _CUT, 3, dash=True)
    body += _t(320, 170, "central vault and", 10, "#0f172a", "middle")
    body += _t(320, 186, "nasal floor intact", 10, "#0f172a", "middle")
    for x, y in ((206, 210), (206, 170), (212, 126), (240, 84), (320, 60), (400, 84), (428, 126), (434, 170), (434, 210)):
        body += f'<circle cx="{x}" cy="{y}" r="11" fill="#ffffff" stroke="{_BONE}" stroke-width="1.6"/>'
    body += _b(30, 90, 140, 58, ["Dentoalveolar", "horseshoe moves", "5 to 15 mm"], _RED, 9.5)
    body += _b(470, 90, 156, 58, ["Transantral cut", "only to first molar", "(palatine bundle)"], _BLU, 9.5)
    return _svg(640, 256, body)


_add("orthog_ch27_history", _svg_pedicles(), [
    ("Splitting bone", "Osteotomy"),
    ("Removing bone", "Ostectomy"),
    ("Biological basis by", "Bell"),
], "Milestone Explorer", [
    ("1849", "Hullihen", "Anterior mandibular osteotomy", "p449."),
    ("1897", "Blair", "St Louis operation", "p449."),
    ("1955", "Obwegeser", "Sagittal split", "p449."),
])
_add("orthog_ch27_protocol", _flow("Three families of osteotomy, Table 27.2 (OMS Reference p451)", [
    ("Mandibular body", "anterior, posterior, midsymphysis, subapical, genioplasty"),
    ("Mandibular ramus", "subcondylar (extraoral, intraoral, arching), sagittal split"),
    ("Maxilla", "segmental and Le Fort I"),
]), [
    ("Distance from apices", "4 to 5 mm"),
    ("Irrigant", "Normal saline"),
    ("Risdon's incision", "Submandibular"),
], "Incision Explorer", [
    ("Degloving", "Intraoral", "Body and chin", "p450."),
    ("Risdon", "Submandibular", "Ramus", "p451."),
    ("Hind", "Postramal", "Cosmetic", "p451."),
])
_add("orthog_ch27_body", _svg_body(), [
    ("Anterior body", "Anterior to mental foramen"),
    ("Posterior body", "Posterior to mental foramen"),
    ("Midsymphysis", "Changes arch width"),
], "Body Osteotomy Explorer", [
    ("Anterior", "Prognathism", "Premolar site", "p453."),
    ("Posterior", "Uncommon", "Spare bundle", "p453."),
    ("Midsymphysis", "Width", "Between incisors", "p454."),
])
_add("orthog_ch27_subapical", _svg_subapical(), [
    ("Horizontal cut", "About 5 mm below apices"),
    ("Nerve stretch tolerated", "3 to 6 mm"),
    ("Popular type", "Anterior subapical"),
], "Subapical Explorer", [
    ("Anterior", "Popular", "Proclination, curve of Spee", "p454."),
    ("Posterior", "Rare", "Uprighting", "p455."),
    ("Total", "Below canal", "Whole segment", "p456."),
])
_add("orthog_ch27_genioplasty", _svg_genio(), [
    ("Cut below canine apices", "4 to 5 mm"),
    ("Possible advancement", "8 to 12 mm"),
    ("Pedicle", "Geniohyoid"),
], "Genioplasty Explorer", [
    ("Augment", "Slide or graft", "More projection", "p457."),
    ("Reduce", "Wedge", "Less height or projection", "p458."),
    ("Straighten", "Shift", "Asymmetry", "p461."),
    ("Lengthen", "Graft", "Short face", "p461."),
])
_add("orthog_ch27_subsigmoid", _svg_subsigmoid(), [
    ("Behrman's bump", "Over lingula and foramen"),
    ("Set back limit", "More than 10 mm"),
    ("Contraindication", "Keloid tendency"),
], "Ramus Cut Explorer", [
    ("Vertical", "Caldwell-Letterman", "1954", "p461."),
    ("Oblique", "Robinson and Hinds", "Posterior border", "p462."),
    ("C-shaped", "Arching", "Anterior border", "p463."),
])
_add("orthog_ch27_ivro", _svg_ivro(), [
    ("Described by", "Winstanley 1968"),
    ("Saw", "120 degree bevelled reciprocating"),
    ("Proximal segment", "Lateral"),
], "IVRO Explorer", [
    ("Indication", "Set back", "Mandibular excess", "p464."),
    ("Advantage", "Nerve", "Less injury", "p464."),
    ("Fixation", "Wire and IMF", "Splint", "p464."),
])
_add("orthog_ch27_bsso", _svg_bsso(), [
    ("Medial cut height", "About 2 mm above bundle"),
    ("Buccal cut added by", "Dal Pont"),
    ("Medial cut shortened by", "Hunsuck"),
], "BSSO Modification Explorer", [
    ("Dal Pont", "1961", "Buccal vertical cut", "p465."),
    ("Hunsuck", "1968", "Short medial cut", "p465."),
    ("Epker", "1977", "Less stripping", "p465."),
])
_add("orthog_ch27_segmental", _svg_posterior_max(), [
    ("Described posterior maxillary", "Schuchardt"),
    ("Horizontal cut", "5 mm above apices"),
    ("Single tooth criterion", "Root space"),
], "Segmental Explorer", [
    ("Single tooth", "Ankylosis", "Malposition", "p467."),
    ("Interdental", "Diastema", "Kole", "p467."),
    ("Posterior", "Open bite", "Supraeruption", "p473."),
])
_add("orthog_ch27_anterior_maxillary", _svg_anterior_max(), [
    ("First set back", "Cohn Stock 1921"),
    ("Cut above canine apex", "5 mm"),
    ("Splint duration", "3 to 4 weeks"),
], "Anterior Maxillary Explorer", [
    ("Wassmund", "1935", "Palatal tunnelling", "p469."),
    ("Wunderer", "1962", "Transverse palatal", "p469."),
    ("Epker", "1980", "Vestibular premolar to premolar", "p470."),
])
_add("orthog_ch27_lefort_indications", _flow("Le Fort I movements (OMS Reference p474-p476)", [
    ("Advance", "cleft, hypoplasia, trauma, severe prognathism"), ("Inferior", "VMD, cleft palate; needs bone graft"),
    ("Superior", "vertical maxillary excess"), ("Level", "canted plane; move mandible too in adults"),
    ("Widen or narrow", "midpalatal split"), ("Segment", "multiple pieces on soft tissue pedicle"),
]), [
    ("Unique feature", "Three plane correction"),
    ("Graft needed", "Inferior positioning"),
    ("Adult levelling", "Move mandible too"),
], "Movement Explorer", [
    ("Advancement", "AP", "Forward", "p474."),
    ("Inferior", "Vertical", "Graft", "p474."),
    ("Levelling", "Cant", "Two jaw", "p475."),
])
_add("orthog_ch27_lefort_technique", _svg_lefort(), [
    ("External reference", "K wire at nasal bridge"),
    ("Fixation sites", "Piriform and buttress"),
    ("Entire maxilla limit", "Under 5 mm"),
], "Le Fort I Step Explorer", [
    ("Incision", "Circumvestibular", "Buttress to buttress", "p477."),
    ("Dysjunction", "Curved osteotome", "Behind tuberosity", "p479."),
    ("Fixation", "Wire or plates", "Piriform, buttress", "p481."),
])
_add("orthog_ch27_horseshoe", _svg_horseshoe(), [
    ("Movement range", "5 to 15 mm"),
    ("Spared", "Nasal floor"),
    ("Transantral cut ends", "First molar"),
], "VME Planning Explorer", [
    ("Total impaction", "No mandible surgery", "Autorotation", "p481."),
    ("Plus advancement", "Ramus osteotomy", "Class II", "p481."),
    ("Adjunct", "Genioplasty", "Chin", "p481."),
])

ORTHOG_COMPARISONS.append({"id": "comp_orthog_ramus", "title": "Ramus osteotomies compared", "table": [
    ["Feature", "Extraoral subsigmoid", "IVRO", "BSSO"],
    ["Incision", "Submandibular or postramal", "Intraoral", "Intraoral"],
    ["Movement", "Set back (over 10 mm, asymmetric)", "Set back", "Set back or advancement"],
    ["Scar", "External", "None", "None"],
    ["Nerve injury", "Foramen left on distal segment", "Lower than SSRO", "Higher skill needed"],
]})
ORTHOG_CHEAT_KEY_POINTS.append("Osteotomy: cuts 4-5 mm from apices; BSSO medial cut 2 mm above bundle; extraoral ramus for set back over 10 mm; Le Fort I under 5 mm, horseshoe 5-15 mm; genioplasty cut 4-5 mm below canine apices.")
ORTHOG_CHEAT_SECTIONS["ch27"] = {"title": "Ch 27: Osteotomy Procedures", "content": """| Procedure | Key fact |
|---|---|
| Anterior body | Premolar site, anterior to mental foramen |
| Anterior subapical | Cut 5 mm below apices |
| Total subapical | Nerve stretches 3 to 6 mm |
| Genioplasty | Advance up to 8-12 mm |
| Extraoral subsigmoid | Set back over 10 mm |
| IVRO | Winstanley 1968 |
| BSSO | Dal Pont, Hunsuck, Epker modifications |
| Anterior maxillary | Cut 5 mm above canine apex |
| Le Fort I | Entire maxilla under 5 mm |
| Horseshoe | 5 to 15 mm, nasal floor intact |"""}
