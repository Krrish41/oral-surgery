# -*- coding: utf-8 -*-
"""
Support data for Section 9 (Cysts and Tumors): original inline SVG schematics,
flashcards, classification presets, comparison pairs and cheat-sheet rows.
Imported by diagrams_data.py, interactive_data.py and cheat_sheet.py.
No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _b, _line, _flow, _fc, _AMB, _RED, _BLU, _GRN, _SLT
from content.prepros_extras import _title, _p, _c, _lab, _BONE, _MUC, _INK, _CUT

CYST_SCHEMATICS = {}
CYST_FLASHCARDS = {}
CYST_PRESETS = {}
CYST_COMPARISONS = []
CYST_CHEAT_KEY_POINTS = []
CYST_CHEAT_SECTIONS = {}

_FLUID = "#e0f2fe"


def _tooth(x, y, fill="#ffffff", crown_down=False):
    """Simple tooth outline, crown at the top unless crown_down."""
    if crown_down:
        d = f"M{x},{y} C{x-4},{y+24} {x+4},{y+40} {x+10},{y+62} C{x+16},{y+40} {x+24},{y+24} {x+20},{y} Z"
    else:
        d = f"M{x},{y} C{x-6},{y+16} {x},{y+26} {x+4},{y+28} L{x+10},{y+62} L{x+16},{y+28} C{x+20},{y+26} {x+26},{y+16} {x+20},{y} Z"
    return _p(d, fill)


def _box3(y, items, w=200):
    out = ""
    for i, (lines, pal) in enumerate(items):
        out += _b(14 + i * (w + 6), y, w, 46, lines, pal, 9)
    return out


def _svg_classification():
    body = _title("Cysts of the jaws and soft tissues (OMS Reference p657-p658)")
    body += _b(230, 28, 180, 26, ["Cysts"], _SLT, 10)
    body += _line(300, 54, 165, 70) + _line(340, 54, 505, 70)
    body += _b(70, 70, 190, 26, ["Intraosseous"], _AMB, 10) + _b(410, 70, 190, 26, ["Soft tissue"], _BLU, 10)
    body += _line(165, 96, 110, 112) + _line(165, 96, 320, 112)
    body += _b(14, 112, 190, 26, ["Epithelial (true)"], _GRN, 10) + _b(224, 112, 190, 26, ["Nonepithelial (pseudo)"], _RED, 10)
    for i, s in enumerate(["Odontogenic developmental:", "primordial, dentigerous,", "lateral periodontal, Gorlin", "Inflammatory: radicular, residual", "Fissural: median, globulomaxillary", "Incisive canal cyst"]):
        body += _lab(18, 156 + i * 14, s, "start", bold=(i == 0))
    for i, s in enumerate(["Solitary bone cyst", "Stafne's bone cavity", "Aneurysmal bone cyst", "Antrum: surgical ciliated,", "benign mucosal cyst"]):
        body += _lab(228, 156 + i * 14, s, "start")
    body += _line(505, 96, 505, 112)
    for i, s in enumerate(["Gingival (adult, newborn)", "Median lingual, nasolabial", "Mucocele, ranula", "Dermoid, epidermoid", "Branchial, thyroglossal", "Cystic hygroma", "Parasitic, heterotopic"]):
        body += _lab(430, 128 + i * 14, s, "start")
    return _svg(640, 246, body, 640)


def _svg_enlargement():
    body = _title("How a cyst enlarges (OMS Reference p659-p660)")
    body += _p("M20,40 L320,40 L320,240 L20,240 Z", _BONE)
    body += _p("M170,62 C260,62 290,100 290,140 C290,190 240,218 170,218 C100,218 50,190 50,140 C50,100 80,62 170,62 Z", "#fde68a")
    body += _p("M170,80 C244,80 270,110 270,140 C270,180 232,200 170,200 C108,200 70,180 70,140 C70,110 96,80 170,80 Z", _FLUID, _CUT)
    body += _lab(170, 130, "lumen: desquamated cells,") + _lab(170, 144, "protein, high osmolarity")
    body += _lab(170, 160, "about 70 cm water pressure")
    for x1, y1, x2, y2 in ((34, 140, 66, 140), (306, 140, 274, 140), (170, 232, 170, 204)):
        body += _line(x1, y1, x2, y2, color="#0369a1")
    body += _lab(170, 56, "capsule (semipermeable) and lining")
    body += _b(340, 44, 284, 34, ["Water drawn in by osmosis"], _BLU, 9.5)
    body += _b(340, 86, 284, 34, ["Mural growth of epithelium"], _AMB, 9.5)
    body += _b(340, 128, 284, 40, ["PGE2, PGI2, leukotrienes, OAF", "stimulate osteoclasts"], _RED, 9.5)
    body += _b(340, 176, 284, 40, ["Thin cortex: egg shell crackling,", "then fluctuation, then salty taste"], _GRN, 9.5)
    return _svg(640, 250, body, 640)


def _svg_primordial():
    body = _title("Primordial cyst (OMS Reference p660-p662)")
    body += _p("M20,70 L200,70 C220,70 236,50 240,30 L290,34 L278,150 C270,170 250,176 220,176 L20,176 Z", _BONE)
    body += _tooth(52, 40) + _tooth(84, 40)
    body += _p("M140,96 C160,82 190,104 214,90 C250,70 270,100 254,132 C236,164 150,166 136,136 C128,118 130,104 140,96 Z", _FLUID, _CUT)
    body += _lab(196, 128, "cyst at angle") + _lab(158, 62, "third molar absent")
    body += _p("M350,80 L620,80 L620,150 L350,150 Z", "#fde68a")
    for i in range(18):
        body += _p(f"M{356+i*15},126 L{364+i*15},126 L{364+i*15},146 L{356+i*15},146 Z", "#fecaca", _CUT, 1)
    body += _lab(485, 72, "keratinized surface, 5-8 cell layers, no rete pegs")
    body += _lab(485, 166, "basal cells: picket fence (tombstone)")
    body += _lab(320, 204, "Bramley: enucleate, marginal excision or resection by size and outline; recurrence 5-62%", bold=True)
    return _svg(640, 218, body, 640)


def _dent(x, path, label):
    out = _p(path, _FLUID, _CUT)
    out += _tooth(x + 60, 80)
    out += _lab(x + 70, 176, label, bold=True)
    return out


def _svg_dentigerous():
    body = _title("Dentigerous cyst: three patterns (OMS Reference p662-p663)")
    body += _dent(20, "M78,108 C50,90 56,42 90,40 C124,42 130,90 102,108 Z", "Circumferential")
    body += _p("M80,106 L100,106", stroke=_CUT, width=3)
    body += _dent(220, "M298,82 C340,64 360,120 300,110 Z", "Lateral")
    body += _dent(420, "M480,80 C452,40 528,40 500,80 Z", "Central (coronal)")
    body += _lab(320, 196, "Lining attaches at the cementoenamel junction; follicle width over 3-4 mm is a cyst")
    return _svg(640, 208, body, 640)


def _svg_periodontal_group():
    body = _title("Cysts beside vital teeth and on the ridge (OMS Reference p664-p665, p677-p678)")
    body += _p("M20,100 L300,100 L300,180 L20,180 Z", _BONE)
    for x in (50, 110, 170, 230):
        body += _tooth(x, 70)
    body += _c(96, 132, 13, _FLUID, _CUT)
    for dx, dy in ((0, 0), (13, 6), (4, 15), (-9, 9)):
        body += _c(212 + dx, 126 + dy, 8, _FLUID, _CUT)
    body += _c(154, 96, 8, _FLUID, _CUT)
    body += _lab(96, 196, "lateral periodontal") + _lab(216, 196, "botryoid (grapes)") + _lab(154, 58, "adult gingival")
    body += _p("M350,190 C350,40 610,40 610,190 Z", _MUC)
    body += _p("M480,82 L480,190", stroke=_INK, dash=True)
    for y in (110, 134, 160):
        body += _c(480, y, 5, "#ffffff")
    for x, y in ((384, 130), (404, 96), (556, 96), (576, 130)):
        body += _c(x, y, 5, "#ffffff")
    body += _lab(480, 208, "Epstein's pearls: midpalatine raphe")
    body += _lab(480, 222, "Bohn's nodules: buccal or lingual ridge")
    return _svg(640, 232, body, 640)


def _svg_gorlin():
    body = _title("Calcifying odontogenic cyst lining (OMS Reference p667)")
    body += _p("M20,40 L360,40 L360,190 L20,190 Z", "#fde68a")
    for i in range(20):
        body += _p(f"M{26+i*16},156 L{36+i*16},156 L{36+i*16},184 L{26+i*16},184 Z", "#fecaca", _CUT, 1)
        body += _c(31 + i * 16, 162, 3, "#475569")
    for x, y in ((70, 70), (100, 80), (84, 100), (220, 66), (250, 86), (236, 108), (320, 90)):
        body += _c(x, y, 14, "#ffffff")
        body += _c(x, y, 5, "#f1f5f9", "#cbd5e1")
    for x, y in ((140, 92), (158, 100), (146, 112), (284, 130)):
        body += _c(x, y, 7, "#64748b")
    body += _lab(376, 70, "ghost cells: nucleus lost, pale hole", "start")
    body += _lab(376, 104, "calcification (radiopaque flecks)", "start")
    body += _lab(376, 138, "6-8 cell lining, stellate zone", "start")
    body += _lab(376, 176, "basal cells with reversed polarity", "start")
    return _svg(640, 204, body, 640)


def _svg_radicular():
    body = _title("Radicular cyst: from dead pulp to cyst (OMS Reference p667-p668)")
    for i, (r, label) in enumerate(((0, "caries, necrotic pulp"), (10, "periapical granuloma"), (26, "cyst: lining and fluid"))):
        x = 100 + i * 220
        body += _p(f"M{x-70},80 L{x+70},80 L{x+70},180 L{x-70},180 Z", _BONE)
        body += _tooth(x - 10, 48)
        body += _c(x, 62, 6, "#475569")
        if r:
            body += _c(x, 110 + r, r, "#fecaca" if i == 1 else _FLUID, _CUT)
        body += _lab(x, 200, label, bold=True)
        if i:
            body += _line(x - 140, 130, x - 80, 130)
    body += _lab(320, 222, "Lining from cell rests of Malassez; tooth nonvital; margin continuous with lamina dura")
    return _svg(640, 234, body, 640)


def _svg_fissural():
    body = _title("Sites of developmental cysts, palatal view (OMS Reference p669-p672, p678)")
    body += _p("M80,230 C60,20 380,20 360,230 Z", "#fde8e8")
    for x, y in ((92, 180), (100, 142), (116, 106), (142, 78), (178, 60), (216, 60), (262, 60), (298, 78), (324, 106), (340, 142), (348, 180)):
        body += _c(x, y, 13)
    body += _c(198, 92, 14, _FLUID, _CUT)
    body += _c(198, 160, 17, _FLUID, _CUT)
    body += _c(278, 86, 12, _FLUID, _CUT)
    body += _c(130, 62, 12, "#fde68a", _CUT)
    body += _line(400, 60, 214, 88) + _lab(406, 62, "nasopalatine (heart-shaped)", "start")
    body += _line(400, 160, 218, 160) + _lab(406, 162, "median palatal", "start")
    body += _line(400, 100, 292, 88) + _lab(406, 104, "globulomaxillary (2-3 region)", "start")
    body += _line(130, 40, 130, 50, False) + _lab(130, 36, "nasolabial (soft tissue)")
    body += _lab(406, 200, "All teeth vital", "start", bold=True)
    return _svg(640, 244, body, 640)


def _svg_pseudocysts():
    body = _title("Solitary bone cyst versus Stafne cavity (OMS Reference p672-p674)")
    body += _p("M30,70 L540,70 C570,70 590,40 596,30 L620,36 L608,170 C600,190 560,196 520,196 L30,196 Z", _BONE)
    body += _p("M40,150 C200,144 420,146 600,110", stroke="#ca8a04", width=6)
    for x in (110, 150, 190, 230):
        body += _tooth(x, 40)
    body += _p("M104,128 C100,100 132,90 140,108 C150,84 168,84 176,108 C186,84 208,86 214,108 C224,90 262,100 256,128 C240,146 120,146 104,128 Z", _FLUID, _CUT)
    body += _p("M430,178 C430,160 500,160 500,178 C500,194 430,194 430,178 Z", _FLUID, _INK, 3)
    body += _lab(180, 164, "solitary bone cyst: above canal, scalloped")
    body += _lab(350, 128, "inferior alveolar canal")
    body += _lab(465, 212, "Stafne: below canal, corticated")
    return _svg(640, 224, body, 640)


def _svg_abc():
    body = _title("Aneurysmal bone cyst: blown out cortex (OMS Reference p674-p677)")
    body += _p("M20,90 L140,90 C170,30 300,30 330,90 L440,90 L440,140 L330,140 C300,210 170,210 140,140 L20,140 Z", _BONE)
    for x, y, r in ((190, 82, 22), (240, 74, 26), (284, 96, 20), (178, 128, 22), (228, 130, 30), (284, 142, 22)):
        body += _c(x, y, r, "#fca5a5", _CUT)
    body += _lab(232, 204, "blood filled spaces with septa (soap bubble)")
    body += _b(460, 52, 164, 36, ["Curettage", "first choice"], _GRN, 9.5)
    body += _b(460, 98, 164, 36, ["Embolize, then resect", "large recurrences"], _AMB, 9.5)
    body += _b(460, 144, 164, 36, ["No radiotherapy", "sarcoma risk"], _RED, 9.5)
    return _svg(640, 218, body, 640)


def _svg_ranula():
    body = _title("Coronal floor of mouth: ranula (OMS Reference p679)")
    body += _p("M60,70 Q160,30 260,70 Q250,100 160,102 Q70,100 60,70 Z", _MUC)
    body += _p("M20,60 Q10,150 50,180 L76,176 Q48,140 52,66 Z", _BONE) + _p("M300,60 Q310,150 270,180 L244,176 Q272,140 268,66 Z", _BONE)
    body += _p("M60,140 Q160,168 196,152 M220,142 L262,136", stroke=_CUT, width=4)
    body += _c(214, 116, 20, _FLUID, "#0369a1")
    body += _p("M212,136 C198,160 210,196 236,192 C262,188 254,160 226,140", _FLUID, "#0369a1")
    body += _lab(160, 66, "tongue") + _lab(116, 172, "mylohyoid")
    body += _line(330, 108, 238, 112) + _lab(336, 110, "superficial ranula: bluish dome", "start")
    body += _line(330, 182, 256, 182) + _lab(336, 184, "plunging: passes through mylohyoid", "start")
    body += _lab(336, 146, "cure: remove sublingual gland", "start", bold=True)
    return _svg(640, 210, body, 640)


def _svg_neck():
    body = _title("Midline and lateral developmental cysts (OMS Reference p679-p681)")
    body += _p("M100,40 C220,40 260,70 250,110 C240,120 200,118 196,140 L196,240 L80,240 C90,200 80,170 60,150 C30,120 40,40 100,40 Z", "#fde8e8")
    body += _p("M90,100 Q150,80 210,100", stroke=_INK, width=2)
    body += _p("M104,128 L214,122", stroke=_CUT, width=4) + _p("M110,142 L206,142", stroke=_CUT, width=3, dash=True)
    body += _c(168, 112, 10, _FLUID, "#0369a1") + _c(160, 156, 11, _FLUID, "#0369a1")
    body += _p("M128,92 C140,130 150,170 176,196", stroke="#15803d", width=2, dash=True)
    body += _c(176, 196, 9, "#dcfce7", "#15803d")
    body += _line(300, 82, 132, 90) + _lab(306, 84, "foramen cecum: thyroglossal duct starts", "start")
    body += _line(300, 112, 180, 112) + _lab(306, 114, "dermoid above geniohyoid: tongue raised", "start")
    body += _line(300, 156, 173, 156) + _lab(306, 158, "dermoid below: submental double chin", "start")
    body += _line(300, 196, 188, 196) + _lab(306, 198, "thyroglossal cyst: moves with tongue", "start")
    body += _lab(306, 226, "Branchial: angle of mandible, front of sternocleidomastoid", "start")
    return _svg(640, 250, body, 640)


def _svg_diagnosis():
    return _flow("Work up of a jaw cyst (OMS Reference p682-p684)", [
        ("1 History and signs", "swelling, missing or tilted tooth, egg shell crackling, fluctuation"),
        ("2 Vitality tests", "all related teeth, before and after surgery"),
        ("3 Radiographs", "periapical, occlusal, OPG, PA mandible, Water's, CT, contrast"),
        ("4 Aspiration", "18 gauge, 5 or 10 mL; no fluid suggests solid tumor"),
        ("5 Biopsy", "large or doubtful lesions; plan incision for later flap"),
        ("6 Assessment", "size, bone loss, fracture risk, nerves, sinus, teeth, syndrome"),
    ], cols=3)


def _svg_marsupialization():
    body = _title("Marsupialization (Partsch I) and second stage (OMS Reference p684-p687)")
    for i, label in enumerate(("cyst under pressure", "window, lining sutured to mucosa", "smaller cavity, bone fill")):
        x = 14 + i * 210
        body += _p(f"M{x},70 L{x+192},70 L{x+192},180 L{x},180 Z", _BONE)
        if i == 0:
            body += _p(f"M{x+40},100 C{x+40},60 {x+152},60 {x+152},100 C{x+166},176 {x+26},176 {x+40},100 Z", _FLUID, _CUT)
        elif i == 1:
            body += _p(f"M{x+72},70 C{x+60},90 {x+30},96 {x+40},130 C{x+46},170 {x+146},170 {x+152},130 C{x+162},96 {x+132},90 {x+120},70", "#ffffff", _CUT, 2.5)
            body += _p(f"M{x+60},146 Q{x+96},128 {x+132},146 Q{x+96},164 {x+60},146", "#fde68a", "#b45309")
            body += _lab(x + 96, 112, "ribbon gauze pack")
        else:
            body += _p(f"M{x+66},70 Q{x+96},124 {x+126},70", "#ffffff", _CUT, 2.5)
        body += _lab(x + 96, 198, label, bold=True)
    body += _lab(320, 220, "Window 1 cm or more, 0.5-1 cm from gingival margin; pack 7-14 days; then enucleate (Waldron, Partsch II)")
    return _svg(640, 232, body, 640)


def _svg_enucleation():
    body = _title("Enucleation: intraoral flap and extraoral incision (OMS Reference p687-p690)")
    body += _p("M20,100 L300,100 L300,200 L20,200 Z", _BONE)
    for x in (60, 100, 140, 180, 220):
        body += _tooth(x, 72)
    body += _p("M52,100 L244,100 M52,100 L30,190 M244,100 L272,190", stroke=_CUT, width=3, dash=True)
    body += _c(150, 162, 28, _FLUID, _CUT)
    body += _p("M198,196 Q190,180 172,184", stroke="#0369a1", width=4)
    body += _lab(150, 218, "three sided flap, releasing cuts on sound bone")
    body += _lab(150, 232, "curette: concave face toward lining")
    body += _p("M350,60 L560,100 C590,110 600,80 604,50 L626,56 L616,160 C606,180 570,184 540,180 L360,150 Z", _BONE)
    body += _c(548, 134, 24, _FLUID, _CUT)
    body += _p("M392,190 Q500,224 612,190", stroke=_CUT, width=3, dash=True)
    body += _line(486, 172, 486, 204, False, _INK)
    body += _lab(470, 220, "incision 1.5-2 cm below lower border")
    body += _lab(470, 234, "protect marginal mandibular nerve")
    return _svg(640, 244, body, 640)


def _add(tid, svg, cards, preset_title, types):
    """Register one topic: schematic, flashcards and a classification explorer."""
    key = "cyst_ch37_" + tid
    CYST_SCHEMATICS[key] = svg
    CYST_FLASHCARDS[key] = _fc(cards)
    CYST_PRESETS[key] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


_add("definition_and_classification_of_cysts", _svg_classification(),
     [("Define a cyst.", "A pathologic cavity containing fluid, semisolid or gas, not always epithelium lined (OMS Reference [p657])."),
      ("Pseudocyst?", "No epithelial lining (OMS Reference [p657])."),
      ("WHO 2005 moved which two cysts to tumors?", "Keratocyst and calcifying odontogenic cyst (OMS Reference [p657])."),
      ("Origin of dentigerous cyst?", "Reduced enamel epithelium (OMS Reference [p659]).")],
     "Cyst Classification Explorer",
     [("Odontogenic developmental", "Intraosseous", "Epithelial", "Primordial, dentigerous, lateral periodontal, calcifying (p658)."),
      ("Odontogenic inflammatory", "Intraosseous", "Epithelial", "Radicular, residual, paradental (p658)."),
      ("Fissural", "Nonodontogenic", "Epithelial", "Median mandibular, median palatal, globulomaxillary (p658)."),
      ("Pseudocysts", "No lining", "Bone", "Solitary bone cyst, Stafne cavity, ABC (p658).")])

_add("initiation_enlargement_bone_resorption_regression", _svg_enlargement(),
     [("Pressure inside a cyst?", "About 70 cm of water (OMS Reference [p659])."),
      ("First expansion theory?", "Harris 1974 (OMS Reference [p659])."),
      ("Bone resorbing prostanoids?", "PGE2 and PGI2 (OMS Reference [p660])."),
      ("How does a cyst regress?", "Removal of stimulus or marsupialization (OMS Reference [p660]).")],
     "Cyst Growth Explorer",
     [("Osmotic", "Volume", "Protein and water", "Autolysis raises osmolarity (p659-p660)."),
      ("Mural growth", "Surface area", "Epithelial division", "Keratocysts grow multicentrically (p660)."),
      ("Resorption", "Space", "Osteoclasts", "Prostaglandins, leukotrienes, OAF (p659-p660).")])

_add("primordial_cyst", _svg_primordial(),
     [("Who popularized the term?", "Robinson 1945 (OMS Reference [p660])."),
      ("Lining thickness?", "5 to 8 cells (OMS Reference [p661])."),
      ("Recurrence rate?", "5 to 62% (OMS Reference [p661])."),
      ("Is marsupialization used?", "No, incorrect in principle (OMS Reference [p661]).")],
     "Bramley Management Explorer",
     [("Small spherical", "Intraoral", "Enucleation", "Good access (p661)."),
      ("Large spherical", "Extraoral", "Enucleation", "Avoid a blind procedure (p661)."),
      ("Scalloped or small multilocular", "Marginal", "Excision", "Keep lower and posterior borders (p662)."),
      ("Large multilocular", "Resection", "Reconstruction", "Plates and grafts (p662).")])

_add("dentigerous_cyst", _svg_dentigerous(),
     [("Who coined the term?", "Paget 1863 (OMS Reference [p662])."),
      ("Attachment?", "Cementoenamel junction (OMS Reference [p662])."),
      ("Follicle width for diagnosis?", "Over 3 to 4 mm (OMS Reference [p663])."),
      ("Child with large cyst?", "Marsupialization (OMS Reference [p664]).")],
     "Dentigerous Patterns",
     [("Circumferential", "Around", "Whole follicle", "Crown and neck surrounded (p663)."),
      ("Lateral", "Side", "One aspect", "Lateral follicular expansion (p663)."),
      ("Central", "Coronal", "Over crown", "Crown projects into lumen (p663).")])

_add("lateral_periodontal_botryoid_glandular_gingival_cysts", _svg_periodontal_group(),
     [("Vitality with lateral periodontal cyst?", "Vital (OMS Reference [p664])."),
      ("Botryoid means?", "Bunch of grapes (OMS Reference [p665])."),
      ("Glandular cyst recurrence?", "30% (OMS Reference [p665])."),
      ("Newborn palatal cysts?", "Epstein's pearls (OMS Reference [p677]).")],
     "Gingival and Periodontal Cyst Explorer",
     [("Lateral periodontal", "0.7%", "Vital teeth", "Enucleate (p664-p665)."),
      ("Botryoid", "Variant", "Multicompartment", "1-2 cell lining with plaques (p665)."),
      ("Glandular", "Aggressive", "30% recurrence", "May need en bloc resection (p665)."),
      ("Gingival", "Soft tissue", "Excision or none", "Adult excised; newborn rupture (p677-p678).")])

_add("calcifying_odontogenic_gorlin_cyst", _svg_gorlin(),
     [("Only calcifying cyst?", "Calcifying odontogenic cyst (OMS Reference [p665])."),
      ("Characteristic cells?", "Ghost cells (OMS Reference [p667])."),
      ("Peak age?", "Second decade (OMS Reference [p665])."),
      ("Recurrence after enucleation?", "Never for the simple cyst (OMS Reference [p667]).")],
     "Ghost Cell Lesion Groups",
     [("Group I", "Simple", "CEOC", "Simple cyst (p665)."),
      ("Group II", "With hamartoma or tumor", "CCOT", "Associated neoplasm (p665)."),
      ("Group III", "Solid benign", "Dentinoid", "Similar cells (p665)."),
      ("Group IV", "Malignant", "Carcinoma", "Ghost cell odontogenic carcinoma (p665).")])

_add("radicular_residual_paradental_and_multiple_cysts", _svg_radicular(),
     [("Share of jaw cysts that are radicular?", "75% (OMS Reference [p667])."),
      ("Source of lining?", "Rests of Malassez (OMS Reference [p668])."),
      ("Hyaline bodies?", "Rushton's (OMS Reference [p668])."),
      ("Cyst left after extraction?", "Residual cyst (OMS Reference [p668]).")],
     "Inflammatory Cyst Explorer",
     [("Periapical", "Apical", "Nonvital", "RCT and apicoectomy or extraction, enucleation (p668)."),
      ("Lateral radicular", "Side of root", "Nonvital", "Accessory canal or perforation (p668)."),
      ("Residual", "Edentulous", "Maxilla more", "Preserve ridge contour (p669)."),
      ("Paradental", "Third molar", "Pericoronitis", "Extract and enucleate (p669).")])

_add("fissural_nasopalatine_nasolabial_cysts", _svg_fissural(),
     [("Heart-shaped cyst?", "Nasopalatine duct cyst (OMS Reference [p671])."),
      ("Pear-shaped between 2 and 3?", "Globulomaxillary (OMS Reference [p671])."),
      ("Normal fossa width?", "Under 6 mm (OMS Reference [p671])."),
      ("Soft tissue fissural cyst under ala?", "Nasolabial (OMS Reference [p678]).")],
     "Developmental Cyst Explorer",
     [("Nasopalatine", "1% of people", "Heart-shaped", "Palatal flap enucleation (p671-p672)."),
      ("Globulomaxillary", "2 and 3", "Inverted pear", "Roots diverge (p671)."),
      ("Median palatal", "Midpalate", "Occlusal view", "Enucleation (p670-p671)."),
      ("Nasolabial", "Soft tissue", "Under ala", "Intraoral removal (p678).")])

_add("solitary_bone_cyst_and_stafne_cavity", _svg_pseudocysts(),
     [("Scalloped between roots?", "Solitary bone cyst (OMS Reference [p673])."),
      ("Below the canal?", "Stafne cavity (OMS Reference [p674])."),
      ("Treatment of solitary bone cyst?", "Exploration and curettage (OMS Reference [p673])."),
      ("Treatment of Stafne cavity?", "Observe (OMS Reference [p674]).")],
     "Pseudocyst Explorer",
     [("Solitary bone cyst", "10-20 years", "Above canal", "Bleeding after curettage heals it (p673)."),
      ("Stafne cavity", "Over 40", "Below canal", "No surgery (p674).")])

_add("aneurysmal_bone_cyst", _svg_abc(),
     [("Who described ABC?", "Jaffe and Lichtenstein 1942 (OMS Reference [p674])."),
      ("Aspirate?", "Dark venous blood (OMS Reference [p675])."),
      ("First choice treatment?", "Curettage (OMS Reference [p676])."),
      ("Contraindicated?", "Radiotherapy (OMS Reference [p676]).")],
     "ABC Treatment Explorer",
     [("Curettage", "First choice", "26-53% recurrence if incomplete", "Cryotherapy lowers recurrence (p676)."),
      ("Calcitonin and steroid", "Injection", "Unpredictable", "Long repeated course (p676)."),
      ("Embolization", "Preoperative", "Glue", "Then resect and reconstruct (p676-p677).")])

_add("antral_cysts_mucocele_and_ranula", _svg_ranula(),
     [("Ranula source gland?", "Sublingual (OMS Reference [p679])."),
      ("Unlined mucocele?", "Extravasation type (OMS Reference [p678])."),
      ("Commonest mucocele site?", "Lower lip (OMS Reference [p679])."),
      ("Cyst after maxillary surgery?", "Surgical ciliated cyst (OMS Reference [p676]).")],
     "Mucous and Antral Cyst Explorer",
     [("Mucocele", "Minor gland", "Excise gland", "Enucleation alone recurs (p679)."),
      ("Ranula", "Floor of mouth", "Remove sublingual gland", "Marsupialization recurs (p679)."),
      ("Surgical ciliated", "Iatrogenic", "Enucleate", "Ciliated columnar lining (p676)."),
      ("Antral mucosal", "Dome opacity", "Observe or Caldwell-Luc", "Treat only if symptomatic (p677).")])

_add("dermoid_branchial_thyroglossal_hygroma_parasitic", _svg_neck(),
     [("Cyst moving on tongue protrusion?", "Thyroglossal (OMS Reference [p681])."),
      ("Cyst with skin appendages?", "Dermoid (OMS Reference [p679])."),
      ("Transilluminant infant swelling?", "Cystic hygroma (OMS Reference [p681])."),
      ("Lymphoid tissue in wall?", "Branchial cyst (OMS Reference [p680]).")],
     "Neck Cyst Explorer",
     [("Dermoid", "Midline floor", "Dough-like", "Excision (p679-p680)."),
      ("Branchial", "Lateral neck", "Fluctuant", "Complete excision (p680)."),
      ("Thyroglossal", "Midline", "Moves", "Excise tract and hyoid centre (p681)."),
      ("Hygroma", "Infant", "Transilluminates", "Early excision (p681).")])

_add("diagnosis_aspiration_biopsy_assessment", _svg_diagnosis(),
     [("Aspiration needle?", "18 gauge (OMS Reference [p684])."),
      ("Creamy white aspirate?", "Keratocyst (OMS Reference [p683])."),
      ("View for anterior antral cysts?", "Water's (OMS Reference [p683])."),
      ("Both cortices expanded?", "Suggests not a cyst (OMS Reference [p682]).")],
     "Aspirate Explorer",
     [("Dentigerous", "Straw", "Protein over 4 g", "Cholesterol crystals (p683)."),
      ("Keratocyst", "Creamy", "Protein under 5 g", "Parakeratinized cells (p683)."),
      ("Periodontal", "Straw", "Protein 5-11 g", "Cholesterol crystals (p683)."),
      ("Vascular", "Blood", "Pulsatile if AVM", "Stop and investigate (p683).")])

_add("marsupialization_partsch_and_modifications", _svg_marsupialization(),
     [("Define marsupialization.", "A window in the cyst wall with evacuation (OMS Reference [p684])."),
      ("Partsch II by?", "Waldron 1941 (OMS Reference [p686])."),
      ("Pack time?", "7 to 14 days (OMS Reference [p686])."),
      ("Main drawback?", "Pathologic tissue left (OMS Reference [p685]).")],
     "Marsupialization Explorer",
     [("Partsch I", "Window", "Pack and plug", "Lining sutured to mucosa (p685-p686)."),
      ("Partsch II", "Two stage", "Later enucleation", "All tissue examined (p686)."),
      ("Into antrum or nose", "Primary oral closure", "Antrostomy", "Respiratory lining (p686-p687).")])

_add("enucleation_complications_follow_up", _svg_enucleation(),
     [("Enucleation indications?", "Primordial and recurrent cysts (OMS Reference [p687])."),
      ("Incision level extraorally?", "1.5 to 2 cm below the border (OMS Reference [p688])."),
      ("Peripheral bone removal?", "1 to 2 mm (OMS Reference [p689])."),
      ("IML after reconstruction?", "4 to 6 weeks (OMS Reference [p690]).")],
     "Enucleation Explorer",
     [("With packing", "Infected", "Open healing", "Also for dehiscence (p687-p688)."),
      ("Primary closure", "Intraoral", "Interdental sutures", "Lining removed whole (p688)."),
      ("Extraoral", "Large", "Drain 48-72 h", "Beyond 4-5 cm (p689-p690)."),
      ("With reconstruction", "Border lost", "Plate or graft", "IML 4-6 weeks (p690).")])

CYST_COMPARISONS.extend([
    {"id": "comp_marsupialization_vs_enucleation", "title": "Marsupialization versus Enucleation",
     "table": [["Lining", "Left in place", "Removed"], ["Healing", "Slow and open", "Primary and rapid"], ["Histology", "Window only", "Whole lining"]]},
    {"id": "comp_solitary_vs_stafne", "title": "Solitary Bone Cyst versus Stafne Cavity",
     "table": [["Relation to canal", "Above", "Below"], ["Age", "10-20", "Over 40"], ["Treatment", "Curettage", "Observation"]]},
    {"id": "comp_radicular_vs_dentigerous", "title": "Radicular versus Dentigerous Cyst",
     "table": [["Tooth", "Nonvital, erupted", "Unerupted or impacted"], ["Attachment", "Apex", "Cementoenamel junction"], ["Origin", "Rests of Malassez", "Reduced enamel epithelium"]]},
])

CYST_CHEAT_KEY_POINTS.extend([
    "Cysts (Ch 37): radicular 75% of jaw cysts; dentigerous 20% of epithelial cysts, follicle over 3-4 mm; primordial recurs 5-62%; pressure 70 cm water; aspirate with 18 gauge needle; marsupialize children, debilitated and near vital structures; glandular cyst recurs 30%, ABC 26-53% (OMS Reference, p657-p690).",
])

CYST_CHEAT_SECTIONS["ch37"] = {
    "title": "Cysts of the Jaws (Ch 37): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Hydrostatic pressure | About **70 cm water** `[p659]` |
| Primordial cyst | **5-10%**; lining **5-8** cells; recurrence **5-62%** `[p661]` |
| Dentigerous cyst | Paget **1863**; **20%**; follicle over **3-4 mm** `[p662-p663]` |
| Lateral periodontal / adult gingival | **0.7%** / **0.5%** of oral cysts `[p664, p677]` |
| Glandular odontogenic cyst | Recurrence **30%** `[p665]` |
| Radicular cyst | **75%** of jaw cysts; 3rd-4th decade `[p667]` |
| Normal incisive fossa | Under **6 mm** (Kay 1972) `[p671]` |
| Aneurysmal bone cyst | Recurrence **26-53%**; no radiotherapy `[p676]` |
| Thyroglossal cyst | Remove central **1-2 cm** of hyoid `[p681]` |
| Aspiration | **18 gauge**, 5 or 10 mL `[p684]` |
| Aspirate protein | Dentigerous over **4**, keratocyst under **5**, periodontal **5-11** g/100 mL `[p683]` |
| Marsupialization | Window **1 cm**; pack **7-14 days** `[p685-p686]` |
| Extraoral incision | **1.5-2 cm** below border; adrenaline **1:300,000** `[p688]` |
| Primordial follow up | Up to **8 years** `[p690]` |""",
}
