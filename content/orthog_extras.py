# -*- coding: utf-8 -*-
"""
Support data for Section 6 (Orthognathic Surgery): original inline SVG
schematics, flashcards, classification presets, comparison pairs and
cheat-sheet rows. Imported by diagrams_data.py, interactive_data.py and
cheat_sheet.py. No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _fc, _flow, _t, _b, _line, _GRN, _BLU, _AMB, _RED, _SLT

ORTHOG_SCHEMATICS = {}
ORTHOG_FLASHCARDS = {}
ORTHOG_PRESETS = {}
ORTHOG_COMPARISONS = []
ORTHOG_CHEAT_KEY_POINTS = []
ORTHOG_CHEAT_SECTIONS = {}


def _add(tid, svg, cards, preset_title, types):
    ORTHOG_SCHEMATICS[tid] = svg
    ORTHOG_FLASHCARDS[tid] = _fc(cards)
    ORTHOG_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


def _title(s):
    return _t(14, 18, s, 11, "#0f172a", weight="bold")


def _path(d, color="#334155", width=2.2, fill="none", dash=False):
    extra = ' stroke-dasharray="5,4"' if dash else ""
    return (f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round"{extra}/>')


def _dot(x, y, color="#b91c1c", r=3.4):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'


def _profile(ox, oy, jaw=0, mx=0, color="#334155", dash=False):
    """Soft tissue profile facing right. jaw shifts lower lip and chin, mx the upper lip and nose base."""
    d = (f"M{ox},{oy} C{ox+26},{oy+14} {ox+34},{oy+40} {ox+30},{oy+52} "
         f"L{ox+24},{oy+64} L{ox+58},{oy+104} L{ox+34+mx},{oy+112} "
         f"Q{ox+46+mx},{oy+122} {ox+42+mx},{oy+132} L{ox+32+mx},{oy+136} "
         f"Q{ox+44+jaw},{oy+140} {ox+38+jaw},{oy+150} Q{ox+22+jaw},{oy+158} {ox+30+jaw},{oy+168} "
         f"Q{ox+42+jaw},{oy+184} {ox+18+jaw},{oy+194} L{ox-22+jaw//2},{oy+196} L{ox-30},{oy+228}")
    return _path(d, color, 2.4, dash=dash)


# ================================================================ Chapter 25
def _svg_mandible_profiles():
    body = _title("Mandibular excess and deficiency (OMS Reference p418)")
    body += _profile(110, 36, jaw=20)
    body += _profile(420, 36, jaw=-24)
    body += _b(30, 276, 260, 62, ["Excess: concave profile", "prominent chin, obtuse gonial angle", "class III, reverse overjet"], _BLU, 9.5)
    body += _b(350, 276, 260, 62, ["Deficiency: convex profile", "weak chin, acute gonial angle", "class II, increased overjet"], _AMB, 9.5)
    return _svg(640, 350, body)


def _svg_vme_vmd():
    body = _title("Vertical maxillary excess and deficiency (OMS Reference p418-p420)")
    body += '<ellipse cx="160" cy="150" rx="70" ry="112" fill="none" stroke="#334155" stroke-width="2.2"/>'
    body += '<ellipse cx="480" cy="150" rx="88" ry="82" fill="none" stroke="#334155" stroke-width="2.2"/>'
    for cx, ey in ((160, 108), (480, 118)):
        body += _dot(cx - 26, ey, "#334155", 4) + _dot(cx + 26, ey, "#334155", 4)
    body += _path("M154 118 L150 160 L170 160", "#334155", 1.8)
    body += _path("M134 188 Q160 178 186 188 L186 206 Q160 214 134 206 Z", "#b91c1c", 2)
    body += '<rect x="146" y="186" width="28" height="12" fill="#ffffff" stroke="#475569"/>'
    body += _path("M474 130 L470 158 L490 158", "#334155", 1.8)
    body += _path("M448 186 Q480 182 512 186", "#b91c1c", 3)
    body += _path("M452 208 Q480 196 508 208", "#475569", 1.8)
    body += _b(30, 276, 260, 62, ["VME: long lower third", "gummy smile, gap over 4 mm", "narrow alar base"], _RED, 9.5)
    body += _b(350, 276, 260, 62, ["VMD: short square face", "overclosed lips, no tooth show", "knobby chin, deep fold"], _BLU, 9.5)
    return _svg(640, 350, body)


def _svg_asymmetry():
    body = _title("Condylar hyperplasia, front view (OMS Reference p423-p425)")
    for ox in (60, 370):
        body += _path(f"M{ox+105},40 L{ox+105},236", "#64748b", 1.4, dash=True)
    # elongation: right of the drawing is the affected side, chin pushed to the other side
    body += _path("M90 70 L98 150 L120 196 Q136 214 160 214 L212 176 L244 52", "#0369a1", 3)
    body += _dot(90, 70) + _dot(244, 52)
    # hyperplasia: affected side bowed down with a step at the symphysis
    body += _path("M400 70 L408 152 L438 186 Q458 200 475 196 L475 214 Q528 244 548 176 L548 68", "#b91c1c", 3)
    body += _dot(400, 70) + _dot(548, 68, "#b91c1c", 7)
    body += _b(30, 252, 270, 58, ["Elongation: long condylar neck", "chin to unaffected side"], _BLU, 9.5)
    body += _b(340, 252, 280, 58, ["Hyperplasia: whole half enlarged", "bowed border, step at symphysis"], _RED, 9.5)
    return _svg(640, 322, body)


def _svg_thirds():
    body = _title("Frontal proportions (OMS Reference p427)")
    body += '<ellipse cx="200" cy="170" rx="96" ry="132" fill="none" stroke="#334155" stroke-width="2.2"/>'
    for y, name in ((66, "Hairline"), (128, "Glabella"), (200, "Subnasale"), (296, "Soft tissue menton")):
        body += _path(f"M70 {y} L340 {y}", "#b45309", 1.4, dash=True)
        body += _t(348, y + 4, name, 10, "#0f172a")
    for x in (162, 238):
        body += f'<ellipse cx="{x}" cy="146" rx="18" ry="7" fill="none" stroke="#334155" stroke-width="1.8"/>' + _dot(x, 146, "#334155", 3)
    body += _path("M194 150 L188 190 Q200 200 212 190", "#334155", 1.8)
    body += _path("M174 228 Q200 220 226 228 Q200 240 174 228", "#b91c1c", 1.8)
    body += _path("M56 228 L174 228", "#64748b", 1.2, dash=True)
    body += _t(48, 98, "1/3", 11, "#0f172a") + _t(48, 168, "1/3", 11, "#0f172a") + _t(48, 252, "1/3", 11, "#0f172a")
    body += _t(70, 222, "upper 1/3", 9) + _t(70, 268, "lower 2/3", 9)
    body += _line(180, 146, 220, 146, arrow=False, color="#0369a1")
    body += _b(460, 90, 170, 44, ["Intercanthal", "32 +/- 3 mm"], _BLU, 9.5)
    body += _b(460, 146, 170, 44, ["Interpupillary", "65 +/- 3 mm"], _GRN, 9.5)
    body += _b(460, 202, 170, 44, ["Upper lip 22 (M)", "20 (F) +/- 2 mm"], _AMB, 9.5)
    return _svg(640, 316, body)


def _svg_soft_landmarks():
    body = _title("Soft tissue landmarks (OMS Reference p429)")
    body += _profile(200, 30)
    for px, py, name, ty in ((230, 76, "Glabella", 66), (224, 94, "Soft tissue nasion", 92), (234, 142, "Subnasale", 134),
                             (245, 152, "Labiale superius", 156), (240, 174, "Labiale inferius", 178),
                             (232, 208, "Soft tissue pogonion", 202), (218, 224, "Soft tissue menton", 224),
                             (178, 227, "Angle of throat", 250)):
        body += _dot(px, py)
        body += _path(f"M{px} {py} L352 {ty}", "#94a3b8", 1)
        body += _t(358, ty + 4, name, 10, "#0f172a")
    body += _path("M230 76 L234 142", "#0369a1", 1.6, dash=True)
    body += _path("M234 142 L232 208", "#15803d", 1.6, dash=True)
    body += _b(20, 84, 150, 46, ["Upper facial", "contour plane"], _BLU, 9.5)
    body += _b(20, 162, 150, 46, ["Lower facial", "contour plane"], _GRN, 9.5)
    return _svg(640, 272, body)


def _svg_tracing():
    body = _title("Lateral tracing for the 10 measurements (OMS Reference p431)")
    pts = {"S": (150, 70), "N": (330, 56), "A": (332, 166), "B": (316, 226), "Pg": (322, 262), "Me": (302, 280), "Go": (170, 238)}
    body += _path("M150 70 L330 56", "#0f172a", 1.8)
    body += _path("M330 56 L332 166", "#0369a1", 1.8)
    body += _path("M330 56 L316 226", "#b91c1c", 1.8)
    body += _path("M170 238 L302 280", "#15803d", 2)
    body += _path("M170 90 L170 238", "#334155", 2)
    body += _path("M332 56 L322 262", "#b45309", 1.4, dash=True)
    body += _path("M190 196 L350 196", "#64748b", 1.6, dash=True)
    body += _path("M252 140 L336 146 Q326 158 332 166 Q340 182 344 192", "#334155", 1.6)
    body += _path("M340 202 Q316 214 316 226 Q316 244 322 262 Q318 280 302 280", "#334155", 1.6)
    for name, (x, y) in pts.items():
        dx, dy = {"Me": (-22, 14), "B": (-16, 5)}.get(name, (8, -4))  # beside the lines, not on them
        body += _dot(x, y) + _t(x + dx, y + dy, name, 11, "#0f172a", weight="bold")
    body += _t(356, 200, "OP", 10) + _t(206, 274, "MP", 10) + _t(234, 54, "SN plane", 10)
    body += _b(420, 56, 200, 40, ["SNA 81.5, SNB 79", "ANB 2.5 (Indian)"], _BLU, 9.5)
    body += _b(420, 106, 200, 40, ["SN/MP 31.3 degrees"], _GRN, 9.5)
    body += _b(420, 156, 200, 40, ["Wit's: AO to BO on OP", "F 0 mm, M -1 mm"], _AMB, 9.5)
    body += _b(420, 206, 200, 40, ["Chin angle NPg to TH", "87.5 degrees"], _SLT, 9.5)
    return _svg(640, 300, body)


def _svg_case():
    body = _title("Planned movements in the case (OMS Reference p434-p435)")
    body += _profile(180, 40, jaw=26, mx=-8, color="#94a3b8", dash=True)
    body += _profile(180, 40, jaw=2, mx=6)
    body += _line(206, 150, 206, 122, color="#15803d") + _line(206, 150, 240, 150, color="#15803d")
    body += _line(258, 214, 224, 214, color="#b91c1c")
    body += _b(330, 70, 290, 56, ["Le Fort I: up 8 to 10 mm", "forward 4 mm"], _GRN, 10)
    body += _b(330, 140, 290, 56, ["Sagittal split: back about 5 mm", "with clockwise rotation"], _RED, 10)
    body += _b(330, 210, 290, 40, ["Chin normal: no genioplasty"], _SLT, 10)
    body += _t(40, 100, "dashed: before", 10, "#64748b") + _t(40, 118, "solid: planned", 10, "#0f172a")
    return _svg(640, 280, body)


_add("orthog_ch25_deformity", _flow("Options for skeletal deformity (OMS Reference p425)", [
    ("Growth modification", "child with growth left; headgear, myofunctional appliance"),
    ("Camouflage", "borderline deformity; dental compensation"),
    ("Orthognathic surgery", "severe discrepancy after growth has ceased"),
]), [
    ("Population affected", "20%, severe skeletal in 5%"),
    ("Camouflage is for", "Borderline skeletal deformities"),
    ("Objective of surgery", "Best function, esthetics and stability"),
], "Treatment Options", [
    ("Growth modification", "Child", "Few millimetres", "p425."),
    ("Camouflage", "Borderline", "Dental compensation", "p425."),
    ("Surgery", "Severe", "After growth", "p425."),
])
_add("orthog_ch25_mandible_types", _svg_mandible_profiles(), [
    ("Profile in prognathism", "Concave"),
    ("Profile in retrognathism", "Convex"),
    ("Extreme deficiency", "Bird face deformity"),
], "Mandibular Deformity", [
    ("Excess", "Class III", "Concave, obtuse gonial angle", "p418."),
    ("Deficiency", "Class II", "Convex, acute gonial angle", "p418."),
])
_add("orthog_ch25_maxilla_types", _svg_vme_vmd(), [
    ("Long face syndrome", "Vertical maxillary excess"),
    ("Gap in VME", "More than 4 mm"),
    ("VMD bite", "Deep overbite"),
], "Maxillary Vertical", [
    ("VME with open bite", "Two-thirds", "Posterior vertical growth", "p418."),
    ("VME without open bite", "Compensated", "Incisor over eruption", "p418."),
    ("VMD", "Short face", "Overclosure", "p420."),
])
_add("orthog_ch25_combination", _flow("Combination deformities (OMS Reference p420-p421)", [
    ("Bimaxillary protrusion", "convex, incompetent thick lips, tongue thrust"),
    ("Hypoplasia with prognathism", "flat sunken midface, no incisor show"),
    ("Hypoplasia with cleft", "pseudoprognathism, constricted arch, nasal twang"),
]), [
    ("Pseudoprognathism", "Mandible only appears prognathic"),
    ("Habit in bimaxillary protrusion", "Tongue thrusting"),
    ("Cross bites in hypoplasia", "Anterior and posterior"),
], "Combination", [
    ("Bimaxillary", "Convex", "Incisor protrusion", "p420."),
    ("With prognathism", "Sunken", "Cross bites", "p421."),
    ("With cleft", "Class III", "Pseudoprognathism", "p421."),
])
_add("orthog_ch25_asymmetry", _svg_asymmetry(), [
    ("Chin in elongation", "Moves to the unaffected side"),
    ("Hyperplasia ends at", "The symphysis"),
    ("Active growth test", "Scintigraphy"),
], "Condylar Hyperplasia", [
    ("Elongation", "Neck and ramus", "Chin deviates away", "p423."),
    ("Hyperplasia", "Three dimensional", "Bowed lower border", "p423."),
])
_add("orthog_ch25_planning", _flow("Phases of planning, Table 25.9 (OMS Reference p426)", [
    ("Phase I", "database, problem list, diagnosis, conference"),
    ("Phase II", "priorities, tentative then definitive plan"),
    ("Phase III", "preparatory, orthodontic and surgical treatment"),
    ("Phase IV", "maintenance"),
], cols=4), [
    ("Best timing", "After growth is over"),
    ("Definitive plan in", "Phase II"),
    ("Last phase", "Maintenance"),
], "Planning Phases", [
    ("Phase I", "Data", "Problem list", "p426."),
    ("Phase II", "Plan", "Conference", "p426."),
    ("Phase III", "Treat", "Monitor", "p426."),
    ("Phase IV", "Keep", "Maintenance", "p426."),
])
_add("orthog_ch25_esthetics", _svg_thirds(), [
    ("Intercanthal distance", "32 +/- 3 mm"),
    ("Interpupillary distance", "65 +/- 3 mm"),
    ("Incisor show at rest", "2.5 +/- 1.5 mm"),
], "Esthetic Norms", [
    ("Facial contour angle", "8 to 11 deg", "Convexity", "p427."),
    ("Nasolabial", "100-120 deg", "Sex dependent", "p428."),
    ("Chin to throat", "51 +/- 6 mm", "Long in prognathism", "p428."),
])
_add("orthog_ch25_cephalometry", _svg_soft_landmarks(), [
    ("Most prominent forehead point", "Glabella"),
    ("Lower facial contour plane", "Subnasale to soft tissue pogonion"),
    ("PA cephalogram use", "Asymmetry"),
], "Cephalogram", [
    ("Lateral", "2D", "Profile and relations", "p428."),
    ("Posteroanterior", "Symmetry", "Midline and verticals", "p430."),
    ("NHP", "1 to 2 deg", "Mirror gaze", "p433."),
])
_add("orthog_ch25_quickceph", _svg_tracing(), [
    ("ANB -5", "True mandibular prognathism"),
    ("Jarabak ratio norm", "65%"),
    ("Wit's in males", "-1 mm"),
], "Quick Ceph", [
    ("Skeletal", "1 to 7", "SNA to chin angle", "p431."),
    ("Soft tissue", "8", "Nasolabial angle", "p431."),
    ("Dental", "9 and 10", "IMPA, SN, interincisal", "p431."),
])
_add("orthog_ch25_case", _svg_case(), [
    ("Maxilla in the case", "Le Fort I up and forward"),
    ("Mandible in the case", "Sagittal split set-back"),
    ("Genioplasty", "Not needed"),
], "Case Plan", [
    ("Phase I", "Orthodontics", "Decompensate incisors", "p434."),
    ("Phase II", "Surgery", "Bimaxillary", "p435."),
    ("Phase III", "Detailing", "Retention", "p435."),
])
_add("orthog_ch25_vsp", _flow("Virtual surgical planning (OMS Reference p435-p437)", [
    ("CBCT", "DICOM skeletal and dental data"), ("3D photograph", "stereophotogrammetry"), ("Image fusion", "photorealistic model"),
    ("Virtual surgery", "osteotomies, interferences in mm"), ("Soft tissue", "simulation"), ("CAD/CAM splint", "3D printed"),
]), [
    ("Imaging for VSP", "CBCT"),
    ("Software example", "Dolphin Imaging"),
    ("Splint method", "Stereolithographic CAD/CAM"),
], "VSP Steps", [
    ("Acquire", "CBCT and photo", "Fusion", "p435."),
    ("Plan", "Software", "Virtual cuts", "p436."),
    ("Make", "3D printer", "Splint", "p436."),
])

ORTHOG_COMPARISONS.append({"id": "comp_orthog_jaw_deformities", "title": "Mandibular excess, deficiency, VME and VMD", "table": [
    ["Feature", "Mandibular excess", "Mandibular deficiency", "VME", "VMD"],
    ["Face or profile", "Concave", "Convex", "Long lower third", "Short, square"],
    ["Molar class", "III", "II", "II", "I or II"],
    ["Signature sign", "Prominent chin", "Bird face if severe", "Gummy smile", "Overclosure"],
]})
ORTHOG_CHEAT_KEY_POINTS.append("Orthognathic norms: intercanthal 32, interpupillary 65, upper lip 22 (M) 20 (F), incisor show 2.5 mm; Indian SNA 81.5, SNB 79, ANB 2.5; Jarabak 65%; Wit's 0 (F), -1 mm (M).")
ORTHOG_CHEAT_SECTIONS["ch25"] = {"title": "Ch 25: Orthognathic Diagnosis and Planning", "content": """| Item | Value |
|---|---|
| Deformity incidence | 20% of population; 5% severe skeletal |
| Options | Growth modification, camouflage, surgery |
| Facial thirds | Equal; lower third split 1:2 |
| Nasolabial angle | 100-110 (M), 110-120 (F) |
| Facial contour angle | 8 to 11 degrees |
| Jarabak ratio | 55-65% open bite; 65-80% deep bite |
| SN/MP | 31.3 (Indian), 32 (Caucasian) |
| Interincisal | 122 (Indian), 131 (Caucasian) |
| PA cephalogram | Asymmetry |
| Active condylar growth | Scintigraphy |"""}


# Chapter files are loaded below, in textbook order.
import content.orthog_ch26_extras  # noqa: E402,F401
import content.orthog_ch27_extras  # noqa: E402,F401
import content.orthog_ch28_extras  # noqa: E402,F401
