# -*- coding: utf-8 -*-
"""
Support data for Chapter 38 (Benign Tumors of the Jaw Bones): original inline SVG
schematics, flashcards, classification presets, comparison pairs and cheat-sheet rows.
Imported by diagrams_data.py, interactive_data.py and cheat_sheet.py.
No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _b, _line, _flow, _fc, _AMB, _RED, _BLU, _GRN, _SLT
from content.prepros_extras import _title, _p, _c, _lab, _BONE, _MUC, _INK, _CUT

TUMOR_SCHEMATICS = {}
TUMOR_FLASHCARDS = {}
TUMOR_PRESETS = {}
TUMOR_COMPARISONS = []
TUMOR_CHEAT_KEY_POINTS = []
TUMOR_CHEAT_SECTIONS = {}

_LES = "#fecaca"
_LUC = "#475569"
_WHITE = "#ffffff"


def _mandible(x, y):
    """Lateral view of the right half of a mandible, about 300 x 150, chin on the left."""
    d = (f"M{x},{y+80} C{x+4},{y+104} {x+20},{y+124} {x+40},{y+128} L{x+210},{y+138} "
         f"C{x+250},{y+140} {x+272},{y+124} {x+276},{y+96} L{x+290},{y+22} "
         f"C{x+292},{y+2} {x+262},{y} {x+258},{y+18} L{x+250},{y+42} "
         f"C{x+244},{y+54} {x+234},{y+52} {x+230},{y+38} L{x+218},{y+8} "
         f"C{x+208},{y+26} {x+200},{y+60} {x+188},{y+74} L{x+16},{y+66} C{x+4},{y+68} {x},{y+72} {x},{y+80} Z")
    return _p(d, _BONE)


def _teeth(x, y, n=8, step=21, w=15, h=17):
    out = ""
    for i in range(n):
        out += _p(f"M{x+i*step},{y} h{w} v{-h} q-{w//2},-6 -{w},0 Z", _WHITE)
    return out


def _ell(cx, cy, rx, ry, fill=_LES, stroke=_CUT, width=1.6, dash=False):
    extra = ' stroke-dasharray="4,3"' if dash else ""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{extra}/>'


def _note(x, y, lines, anchor="start", bold_first=True, gap=13):
    return "".join(_lab(x, y + i * gap, s, anchor, bold=(bold_first and i == 0)) for i, s in enumerate(lines))


def _svg_classification():
    body = _title("Benign odontogenic tumors, Kramer-Pindborg-Shear 1992 (OMS Reference p693)")
    body += _b(220, 28, 200, 26, ["Odontogenic tumors"], _SLT, 10)
    for x in (112, 320, 528):
        body += _line(320, 54, x, 76)
    cols = (
        (12, ["Epithelium WITHOUT", "ectomesenchyme"], ["Ameloblastoma", "CEOT (Pindborg)", "Clear cell tumor", "Squamous tumor"], _AMB),
        (220, ["Epithelium WITH", "ectomesenchyme"], ["Ameloblastic fibroma", "Fibrodentinoma", "Odontoameloblastoma", "AOT", "Complex odontome", "Compound odontome"], _BLU),
        (428, ["Ectomesenchyme, with or", "without epithelium"], ["Odontogenic fibroma", "Myxoma", "Cementoblastoma"], _GRN),
    )
    for x, head, items, pal in cols:
        body += _b(x, 76, 200, 34, head, pal, 9.5)
        for i, s in enumerate(items):
            body += _lab(x + 100, 128 + i * 15, s)
    body += _lab(320, 232, "WHO 2005 adds: keratocystic odontogenic tumor (the former OKC)", bold=True)
    return _svg(640, 244, body, 640)


def _svg_evaluation():
    return _flow("Working up a jaw lesion (OMS Reference p694-p696)", [
        ("1 History", "duration, progress, change, pain, paresthesia, weight loss, recurrence, habits"),
        ("2 Inspection", "number, size, site, shape, colour, surface, pedunculated or sessile"),
        ("3 Palpation", "consistency, fluctuation, egg shell crackling, thrill, fixity, nodes"),
        ("4 Imaging", "plain films, CT and 3D, MRI for soft tissue, angiography if vascular"),
        ("5 Aspiration", "18-G needle: straw fluid, pus, air, blood, or nothing if solid"),
        ("6 Biopsy", "incisional for large, excisional for small; 10% formalin"),
    ], cols=3)


def _svg_levels():
    body = _title("Levels of excision (OMS Reference p697)")
    body += _mandible(40, 40) + _teeth(60, 107, 6)
    body += _ell(120, 132, 24, 17)
    body += _p("M86,100 L86,158 L158,161 L158,103", stroke=_CUT, width=2, dash=True)
    body += _p("M214,104 L214,180", stroke="#0369a1", width=2.4)
    body += _p("M268,104 L268,178", stroke="#0369a1", width=2.4)
    body += _lab(120, 194, "enucleation (red); marginal cut (dashed)", bold=True)
    body += _note(360, 52, ["Keeps continuity", "Enucleation / curettage: lesion only", "Marginal (dashed): lesion plus normal rim,", "lower border stays"])
    body += _note(360, 124, ["Loses continuity", "Segmental (blue): full-thickness segment", "Disarticulation: segment with condyle", "Total: mandibulectomy or maxillectomy", "Composite: with neck dissection (malignant)"])
    return _svg(640, 206, body, 640)


def _svg_marginal():
    body = _title("Marginal (en bloc) resection (OMS Reference p698-p699)")
    body += _mandible(40, 40) + _teeth(58, 107, 8)
    body += _ell(122, 124, 28, 20)
    body += _p("M79,82 L79,160 L165,163 L165,86", stroke=_CUT, width=2.4, dash=True)
    body += _line(330, 74, 81, 90) + _line(330, 118, 167, 130) + _line(330, 160, 130, 163)
    body += _note(336, 70, ["Vertical cut through extraction socket", "(one tooth removed on each side)"])
    body += _note(336, 114, ["Second vertical cut, buccal to lingual", "cortex, through and through"])
    body += _note(336, 156, ["Horizontal cut in normal bone;", "inferior border, ramus and condyle kept"])
    body += _lab(320, 204, "If the lesion is perforated, sacrifice the overlying mucosa with it", bold=True)
    return _svg(640, 216, body, 640)


def _svg_segmental():
    body = _title("Segmental resections (OMS Reference p699-p702)")
    body += _mandible(40, 40)
    body += _p("M110,108 L110,171", stroke=_CUT, width=2.4) + _p("M180,111 L180,175", stroke=_CUT, width=2.4)
    body += _p("M228,110 L312,126", stroke="#0369a1", width=2.4, dash=True)
    body += _p("M70,108 L70,170", stroke="#15803d", width=2.4, dash=True)
    body += _lab(145, 190, "body segment (red)", bold=True)
    body += _note(356, 46, ["Body segment (red)", "Ligate IAN bundle above the lingula,", "cut buccal to lingual, IMF or plate"])
    body += _note(356, 98, ["Disarticulation (blue)", "Hinds plus Risdon incision, 2 cm below;", "plate with condylar prosthesis"])
    body += _note(356, 150, ["Across midline (green)", "Suture genioglossus forward or the", "tongue falls back: airway risk"])
    return _svg(640, 204, body, 640)


def _svg_maxillectomy():
    body = _title("Weber-Fergusson incision for maxillectomy (OMS Reference p702)")
    body += _p("M70,40 C160,30 250,50 254,120 C256,190 210,250 160,256 C110,250 64,190 66,120 C66,70 66,44 70,40 Z", _MUC)
    for cx in (114, 206):
        body += _ell(cx, 110, 22, 9, _WHITE, _INK) + _c(cx, 110, 4, _INK)
    body += _p("M160,104 L150,164 C150,174 170,174 170,164", stroke=_INK)
    body += _p("M128,206 Q160,194 192,206 Q160,226 128,206 Z", "#fda4af")
    body += _p("M160,224 L160,198 L166,180 L148,176 C142,160 150,140 150,124", stroke=_CUT, width=2.6)
    body += _p("M150,124 C160,126 196,132 236,124", stroke=_CUT, width=2.2, dash=True)
    body += _line(330, 66, 204, 128) + _line(330, 114, 150, 150) + _line(330, 162, 162, 188) + _line(330, 210, 162, 216)
    body += _note(336, 60, ["Infraorbital extension", "tarsorrhaphy protects the eye"])
    body += _note(336, 110, ["Along side of nose to within", "2 mm of the medial canthus"])
    body += _note(336, 158, ["Round the alar base and columella"])
    body += _note(336, 206, ["Upper lip split at midline or philtral", "ridge; tattoo vermilion (methylene blue)"])
    return _svg(640, 270, body, 640)


def _svg_reconstruction():
    body = _title("Bridging a continuity defect (OMS Reference p704-p707)")
    body += _mandible(40, 40)
    body += _p("M122,108 L190,111 L190,174 L122,171 Z", "#fde68a", _CUT, dash=True)
    body += _p("M78,152 L250,162", stroke="#64748b", width=7)
    for cx, cy in ((86, 153), (106, 154), (206, 160), (232, 161)):
        body += _c(cx, cy, 3.5, _WHITE)
    body += _lab(156, 132, "bone graft") + _lab(156, 146, "(iliac or rib)")
    body += _lab(164, 196, "reconstruction plate with screws", bold=True)
    body += _note(356, 52, ["Immediate", "single stage, early function;", "needs soft tissue cover and clear margins;", "risks: recurrence in graft, infection"])
    body += _note(356, 124, ["Delayed", "hold fragments with IMF or plate;", "usually wait 6 months for recurrence"])
    return _svg(640, 208, body, 640)


def _svg_ameloblastoma():
    body = _title("Ameloblastoma on a radiograph (OMS Reference p707-p708)")
    body += _mandible(40, 40) + _teeth(60, 107, 6)
    for cx, cy, rx, ry in ((206, 130, 30, 25), (244, 122, 24, 22), (232, 152, 26, 17), (188, 146, 20, 18), (262, 96, 14, 20)):
        body += _ell(cx, cy, rx, ry, _LUC, _WHITE, 2)
    body += _line(356, 70, 252, 112) + _line(356, 122, 186, 118) + _line(356, 176, 214, 160)
    body += _note(362, 64, ["Multilocular (86%)", "soap bubble or honeycomb"])
    body += _note(362, 116, ["Roots resorbed (30%),", "teeth displaced"])
    body += _note(362, 168, ["Cortex expands buccolingually (80%);", "nerve canal pushed to lower border"])
    body += _lab(320, 208, "Molar-ramus region of mandible; mandible to maxilla 5:1; not pathognomonic", bold=True)
    return _svg(640, 220, body, 640)


def _svg_histology():
    body = _title("Ameloblastoma: two patterns (OMS Reference p708-p710)")
    body += _p("M20,34 h290 v170 h-290 Z", _MUC) + _p("M330,34 h290 v170 h-290 Z", _MUC)
    for cx, cy, r in ((92, 100, 46), (226, 140, 50)):
        body += _c(cx, cy, r, "#ede9fe", "#6d28d9")
        for k in range(16):
            import math
            a = math.tau * k / 16
            x, y = cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a)
            body += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="7" ry="3.4" fill="#6d28d9" transform="rotate({k * 22.5:.1f} {x:.1f} {y:.1f})"/>'
        body += _lab(cx, cy + 3, "stellate")
    for d in ("M346,60 C400,40 420,110 470,90 C520,70 560,120 604,90", "M346,120 C390,150 440,110 480,140 C520,170 560,140 604,170", "M420,100 C430,130 410,160 440,190", "M530,95 C520,130 548,150 540,190"):
        body += f'<path d="{d}" fill="none" stroke="#6d28d9" stroke-width="9" stroke-linecap="round"/>'
    body += _lab(165, 218, "Follicular (commoner): islands, cysts form", bold=True)
    body += _lab(475, 218, "Plexiform: interlacing strands", bold=True)
    body += _lab(320, 236, "Outer nuclei polarized away from the basement membrane. Variants: acanthomatous, basal cell, granular, desmoplastic, mural, peripheral")
    return _svg(640, 248, body, 640)


def _svg_margins():
    body = _title("Margins in ameloblastoma (OMS Reference p711-p712)")
    body += _mandible(40, 40)
    body += _ell(214, 134, 34, 26)
    body += _ell(214, 134, 60, 46, "none", "#0369a1", 1.8, True)
    body += _line(214, 134, 156, 134, color="#0369a1") + _lab(178, 128, "about 2 cm", color="#0369a1", bold=True)
    body += _note(356, 46, ["Never curettage", "recurrence 55-100% multicystic,", "18-25% unicystic"])
    body += _note(356, 98, ["Solid or multicystic", "en bloc / marginal or segmental resection;", "periosteum too if cortex breached"])
    body += _note(356, 150, ["Keep at least 1 cm of lower border", "otherwise resect; margins uncertain:", "delay reconstruction 6 months"])
    return _svg(640, 200, body, 640)


def _svg_ceot():
    body = _title("Driven snow appearance of CEOT (OMS Reference p714)")
    body += _p("M20,34 h300 v190 h-300 Z", _BONE)
    body += _ell(170, 140, 104, 70, _LUC, _WHITE, 2)
    body += _p("M146,160 h48 v-22 q-12,-14 -24,0 q-12,-14 -24,0 Z", _WHITE)
    body += _p("M152,160 C150,190 166,196 166,162 M176,162 C176,196 192,190 188,160", stroke=_WHITE, width=3)
    for cx, cy, r in ((138, 122, 3), (156, 112, 4), (184, 116, 3), (204, 130, 4), (128, 144, 3), (214, 152, 3), (170, 100, 3), (150, 130, 2), (192, 132, 2.5), (110, 126, 2), (236, 134, 2.5), (164, 122, 3)):
        body += _c(cx, cy, r, _WHITE, _WHITE)
    body += _line(344, 84, 208, 128) + _line(344, 148, 196, 158)
    body += _note(350, 66, ["Calcified flakes (driven snow),", "densest round the embedded crown;", "Liesegang rings on histology"])
    body += _note(350, 144, ["50% with an unerupted tooth", "mandibular molar region, 30-50 years"])
    body += _note(350, 190, ["Excise with a margin; recurrence 15%"])
    return _svg(640, 236, body, 640)


def _svg_aot():
    body = _title("Adenomatoid odontogenic tumor (OMS Reference p716-p717)")
    body += _p("M20,34 h300 v200 h-300 Z", _BONE)
    body += _ell(170, 144, 66, 76, _LUC, _WHITE, 2)
    body += _p("M152,160 C152,190 166,212 172,212 C178,212 192,190 190,160 Z", _WHITE)
    body += _p("M152,160 C146,134 150,104 156,72 C160,54 172,54 176,72 C188,104 196,134 190,160 Z", _WHITE)
    body += _p("M146,160 L198,160", stroke=_CUT, width=1.6, dash=True)
    for cx, cy in ((126, 170), (134, 190), (214, 166), (206, 192), (122, 146), (218, 140)):
        body += _c(cx, cy, 2.5, _WHITE, _WHITE)
    body += _line(344, 84, 196, 110) + _line(344, 140, 200, 160) + _line(344, 190, 216, 178)
    body += _note(350, 74, ["Radiolucency extends apically", "beyond the cementoenamel junction"])
    body += _note(350, 136, ["Dashed line: CE junction", "impacted canine in about 74%"])
    body += _note(350, 186, ["Snowflake calcifications;", "thick capsule, enucleate"])
    return _svg(640, 246, body, 640)


def _svg_odontoma():
    body = _title("Compound and complex odontoma (OMS Reference p717-p720)")
    for x0 in (20, 330):
        body += _p(f"M{x0},34 h290 v160 h-290 Z", _BONE)
    body += _ell(165, 112, 84, 56, _LUC, _WHITE, 2)
    for x, y in ((112, 88), (140, 100), (168, 84), (196, 96), (126, 120), (158, 126), (188, 118), (214, 116)):
        body += _p(f"M{x},{y} q6,-9 14,0 q-1,10 -4,11 l-3,14 l-3,-14 q-4,-1 -4,-11 Z", _WHITE)
    body += _ell(475, 112, 84, 56, _LUC, _WHITE, 2)
    body += _p("M430,100 C436,76 466,84 478,74 C500,66 530,88 522,108 C536,132 506,150 486,144 C460,156 428,142 438,124 C424,118 422,106 430,100 Z", _WHITE)
    body += _lab(165, 210, "Compound: tiny teeth, bag of marbles", bold=True)
    body += _lab(475, 210, "Complex: shapeless dense mass", bold=True)
    body += _lab(165, 226, "anterior jaw, canine region") + _lab(475, 226, "posterior jaw, third molar region")
    return _svg(640, 236, body, 640)


def _svg_cementoblastoma():
    body = _title("Cementoblastoma and odontogenic myxoma (OMS Reference p720-p723)")
    body += _p("M20,34 h290 v176 h-290 Z", _BONE) + _p("M330,34 h290 v176 h-290 Z", _BONE)
    body += _p("M128,92 C118,72 130,52 146,58 C158,50 172,50 184,58 C200,52 212,72 202,92 L196,118 C190,150 180,160 176,122 L156,122 C152,160 140,150 134,118 Z", _WHITE)
    body += _ell(165, 150, 52, 42, _LUC, _LUC)
    body += _ell(165, 150, 42, 33, "#e2e8f0", _INK)
    body += _lab(165, 154, "cementum mass", bold=True)
    body += _lab(165, 206, "fused to roots of a vital tooth; dark rim")
    body += _ell(475, 122, 104, 66, _LUC, _WHITE, 2)
    for x1, y1, x2, y2 in ((420, 62, 434, 182), (470, 58, 466, 186), (520, 66, 508, 180), (374, 108, 578, 100), (376, 146, 574, 150)):
        body += _line(x1, y1, x2, y2, arrow=False, color="#ffffff")
    body += _lab(475, 206, "myxoma: fine straight septa (tennis racket)")
    body += _lab(165, 228, "Enucleate with the attached tooth", bold=True)
    body += _lab(475, 228, "Unencapsulated: resect with a margin", bold=True)
    return _svg(640, 238, body, 640)


def _svg_ossifying():
    body = _title("Ossifying fibroma (OMS Reference p723)")
    body += _mandible(40, 40)
    body += _p("M110,170 C130,200 190,204 220,177", _BONE)
    body += _ell(168, 150, 44, 36, "#e2e8f0", _LUC, 5)
    body += _teeth(60, 107, 8)
    body += _line(344, 80, 200, 134) + _line(344, 166, 200, 192)
    body += _note(350, 62, ["Sharp, well circumscribed border;", "mature lesion: radiopaque with", "a thin radiolucent rim"])
    body += _note(350, 150, ["Downward bowing of the inferior", "cortex; shells out, no recurrence"])
    body += _lab(320, 222, "Females 5:1, third and fourth decades, mandibular premolar-molar", bold=True)
    return _svg(640, 232, body, 640)


def _svg_osteochondroma():
    body = _title("Condylar osteochondroma and jaw osteoma (OMS Reference p726-p729)")
    body += _mandible(40, 50)
    body += _c(314, 60, 17, _BONE)
    body += _p("M308,44 C326,36 342,52 332,70", stroke="#0369a1", width=7)
    body += _ell(150, 190, 20, 13, "#e2e8f0", _INK)
    body += _line(374, 70, 338, 58) + _line(374, 186, 172, 192)
    body += _note(380, 62, ["Cartilage cap (blue) on a bony", "outgrowth continuous with marrow:", "posterior open bite, chin deviates", "away from the affected side"])
    body += _note(380, 160, ["Peripheral osteoma: dense bony mass", "on the surface. Multiple facial", "osteomas: think of Gardner syndrome"])
    return _svg(640, 216, body, 640)


def _svg_fibrous_dysplasia():
    body = _title("Fibrous dysplasia (OMS Reference p731-p734)")
    body += _p("M20,40 h290 v180 h-290 Z", _BONE)
    for i, (r, col) in enumerate(((74, "#e7e5e4"), (60, "#d6d3d1"), (44, "#c7c2bd"))):
        body += _ell(165, 130, int(r * 1.6), r, col, col)
    for k in range(70):
        x = 92 + (k * 37) % 148
        y = 92 + (k * 23) % 78
        body += _c(x, y, 1.2, "#78716c", "#78716c")
    body += _lab(165, 212, "ground glass fading into normal bone")
    body += _p("M330,40 h290 v180 h-290 Z", _MUC)
    for d in ("M356,76 q22,-22 34,4", "M424,66 q-10,28 24,26", "M492,72 q24,0 22,28 q-2,12 -16,8", "M556,66 q30,14 6,42", "M366,128 q28,18 34,-12", "M436,120 q-2,32 30,22", "M512,136 q18,-30 44,-4", "M372,176 q10,26 36,8", "M456,170 q26,-14 24,18", "M536,170 q-8,30 30,20"):
        body += f'<path d="{d}" fill="none" stroke="#a16207" stroke-width="7" stroke-linecap="round"/>'
    body += _lab(475, 212, "C-shaped woven trabeculae (Chinese characters)")
    body += _lab(320, 238, "Shave down after growth stops; regrowth 25-50%; never irradiate", bold=True)
    return _svg(640, 250, body, 640)


def _svg_cod():
    body = _title("Periapical cemento-osseous dysplasia: three stages (OMS Reference p735)")
    for i, (x, label) in enumerate(((20, "I radiolucent, no sclerotic border"), (228, "II mixed, mottled"), (436, "III opaque with dark rim"))):
        body += _p(f"M{x},34 h184 v160 h-184 Z", _BONE)
        for dx in (48, 108):
            body += _p(f"M{x+dx},50 q14,-8 28,0 l-6,22 l-6,56 q-2,8 -4,0 l-6,-56 Z", _WHITE)
        cx = x + 92
        if i == 0:
            body += _ell(cx - 30, 146, 26, 20, _LUC, _LUC) + _ell(cx + 30, 146, 26, 20, _LUC, _LUC)
        elif i == 1:
            body += _ell(cx, 146, 46, 26, _LUC, _LUC)
            for ax, ay in ((-24, -6), (-6, 8), (14, -8), (28, 6), (4, -2), (-30, 8)):
                body += _c(cx + ax, 146 + ay, 6, "#e2e8f0", "#e2e8f0")
        else:
            body += _ell(cx, 146, 46, 28, _LUC, _LUC) + _ell(cx, 146, 34, 19, "#f1f5f9", _INK)
        body += _lab(x + 92, 210, label, bold=True)
    body += _lab(320, 228, "Teeth are vital: no treatment")
    return _svg(640, 240, body, 640)


def _svg_cherubism():
    body = _title("Cherubism: Fordyce grades (OMS Reference p736-p737)")
    for i, (x, g, note) in enumerate(((14, "Grade I", ["posterior mandible"]), (170, "Grade II", ["mandible plus", "both tuberosities"]), (326, "Grade III", ["extensive both jaws,", "eyes upturned"]), (482, "Grade IV", ["coronoid and condyle", "also involved"]))):
        body += _p(f"M{x+20},50 C{x+10},110 {x+30},150 {x+72},152 C{x+114},150 {x+134},110 {x+124},50 Z", _MUC)
        body += _c(x + 52, 74, 4, _INK) + _c(x + 92, 74, 4, _INK)
        body += _ell(x + 36, 122, 13 + i * 2, 17 + i * 2) + _ell(x + 108, 122, 13 + i * 2, 17 + i * 2)
        if i >= 1:
            body += _ell(x + 50, 100, 8 + i, 7 + i) + _ell(x + 94, 100, 8 + i, 7 + i)
        if i == 3:
            body += _ell(x + 26, 84, 7, 12) + _ell(x + 118, 84, 7, 12)
        body += _lab(x + 72, 174, g, bold=True) + _note(x + 72, 188, note, "middle", False, 12)
    body += _lab(320, 226, "Autosomal dominant; males 2:1; progresses to about 7 years, involutes after puberty")
    return _svg(640, 238, body, 640)


def _svg_kcot():
    body = _title("KCOT: long spread, little expansion (OMS Reference p740-p742)")
    body += _mandible(40, 40) + _teeth(60, 107, 5)
    body += _p("M128,130 C140,112 166,126 186,116 C200,106 216,126 236,108 C244,92 246,68 258,58 C272,50 280,62 276,84 C270,116 268,144 244,160 C222,172 204,154 184,164 C164,170 132,160 128,144 Z", _LUC, _WHITE, 2.4)
    body += _line(356, 66, 270, 70) + _line(356, 124, 220, 140) + _line(356, 178, 152, 108)
    body += _note(362, 60, ["Angle and ramus (about 49%)", "scalloped sclerotic margin"])
    body += _note(362, 118, ["Travels along the medulla first;", "buccal expansion comes late"])
    body += _note(362, 172, ["Missing tooth with vital neighbours;", "25-40% mimic a dentigerous cyst"])
    return _svg(640, 210, body, 640)


def _svg_kcot_lining():
    body = _title("KCOT lining (OMS Reference p743)")
    body += _p("M20,34 h380 v30 h-380 Z", "#f1f5f9")
    body += _p("M20,64 q19,-12 38,0 t38,0 t38,0 t38,0 t38,0 t38,0 t38,0 t38,0 t38,0 t38,0 v14 h-380 Z", "#f9a8d4")
    body += _p("M20,78 h380 v64 h-380 Z", "#fbcfe8")
    for row, y in enumerate((94, 112, 128)):
        for k in range(13):
            body += _ell(36 + k * 29 + (row % 2) * 12, y, 6, 4, "#9d174d", "#9d174d")
    for k in range(24):
        body += _ell(30 + k * 15.7, 154, 4.4, 11, "#4c1d95", "#4c1d95")
    body += _p("M20,167 h380 v60 h-380 Z", "#fde68a")
    body += _c(300, 198, 22, "#fbcfe8", "#9d174d") + _c(300, 198, 11, "#f1f5f9", "#9d174d")
    body += _lab(120, 200, "thin, uninflamed capsule")
    for y1, y2 in ((68, 68), (110, 110), (154, 154), (170, 170), (198, 198)):
        body += _line(424, y1, 404 if y1 != 198 else 326, y2)
    body += _note(430, 66, ["Corrugated parakeratin"], bold_first=False)
    body += _note(430, 106, ["Epithelium 5-8 cells", "intracellular oedema"], bold_first=False)
    body += _note(430, 148, ["Tombstone basal cells"], bold_first=False)
    body += _note(430, 174, ["Flat interface, no rete pegs"], bold_first=False)
    body += _note(430, 202, ["Daughter (satellite) cyst"], bold_first=False)
    return _svg(640, 240, body, 640)


def _svg_kcot_treatment():
    return _flow("KCOT: choosing the operation, Bramley (OMS Reference p746-p747)", [
        ("Small, spherical", "good access: intraoral enucleation"),
        ("Large or hard to reach, spherical", "extraoral enucleation; remove every fragment of lining"),
        ("Scalloped or small multilocular", "marginal excision, keep lower and posterior borders"),
        ("Large multilocular", "resection with primary or secondary reconstruction"),
        ("Adjuncts", "Carnoy's 3-15 min, cryotherapy, peripheral ostectomy; excise attached mucosa"),
        ("Carnoy's caution", "neurotoxic: bone wax over nerve; avoid sinus; reaches 1.54 mm in 5 min"),
    ], cols=3)


def _svg_gorlin():
    body = _title("Basal cell nevus (Gorlin) syndrome (OMS Reference p748-p750)")
    body += _b(226, 98, 188, 46, ["Autosomal dominant,", "both sexes equally"], _SLT, 10)
    boxes = (
        (14, 32, ["Face", "frontal bossing, hypertelorism,", "mandibular prognathism"], _AMB),
        (226, 32, ["Jaws", "multiple KCOTs", "(about half)"], _RED),
        (438, 32, ["Skull and spine", "calcified falx, bridged sella,", "spina bifida occulta"], _BLU),
        (14, 164, ["Chest and hands", "bifid or fused ribs,", "short metacarpals"], _GRN),
        (226, 164, ["Skin", "milia, palm/sole dyskeratosis,", "epidermal cysts, BCC"], _AMB),
        (438, 164, ["Soft tissue", "ovarian fibromata,", "lipomas"], _BLU),
    )
    for x, y, lines, pal in boxes:
        body += _b(x, y, 188, 52, lines, pal, 9)
        body += _line(320, 98 if y < 100 else 144, x + 94, y + 52 if y < 100 else y)
    return _svg(640, 228, body, 640)


def _add(tid, svg, cards, preset_title, types):
    """Register one topic: schematic, flashcards and a classification explorer."""
    key = "cyst_ch38_" + tid
    TUMOR_SCHEMATICS[key] = svg
    TUMOR_FLASHCARDS[key] = _fc(cards)
    TUMOR_PRESETS[key] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


_R = " (OMS Reference "


def _q(q, a, page):
    return (q, f"{a}{_R}[{page}]).")


_add("definitions_classification", _svg_classification(),
     [_q("Two categories of benign jaw tumors?", "Odontogenic and nonodontogenic", "p692"),
      _q("Who revised the classification in 1992?", "Kramer, Pindborg and Shear", "p693"),
      _q("What did WHO 2005 rename?", "OKC became keratocystic odontogenic tumor", "p693")],
     "Tumor Group Explorer",
     [("Epithelial", "Group A", "No ectomesenchyme", "Ameloblastoma, CEOT, clear cell, squamous (p693)."),
      ("Mixed", "Group B", "Epithelium and ectomesenchyme", "Ameloblastic fibroma, AOT, odontomes (p693)."),
      ("Ectomesenchymal", "Group C", "With or without epithelium", "Fibroma, myxoma, cementoblastoma (p693).")])

_add("evaluation_biopsy", _svg_evaluation(),
     [_q("Short duration with rapid growth?", "Malignant growth", "p694"),
      _q("Aspirate yields air?", "Traumatic bone cavity", "p696"),
      _q("Biopsy fixative?", "10% formalin", "p696")],
     "Biopsy Explorer",
     [("Aspiration", "Needle", "18-G", "Before surgery on fluid-containing or intraosseous lesions (p696)."),
      ("Incisional", "Wedge", "Large lesions", "Include normal tissue, avoid necrotic areas (p696)."),
      ("Excisional", "Complete", "Small lesions", "Some normal tissue included (p696).")])

_add("surgical_principles_enucleation", _svg_levels(),
     [_q("First goal of treatment?", "Complete eradication of the lesion", "p696"),
      _q("Another name for marginal resection?", "En bloc resection", "p697"),
      _q("Disarticulation means?", "The condylar head is included", "p697")],
     "Resection Explorer",
     [("Enucleation", "Conservative", "Continuity kept", "Expansile, separable lesions (p698)."),
      ("Marginal", "En bloc", "Continuity kept", "Aggressive lesions with a margin (p697)."),
      ("Segmental", "Partial", "Continuity lost", "Extensive lesions including inferior border (p697).")])

_add("marginal_resection_peripheral_osteotomy", _svg_marginal(),
     [_q("Main advantage?", "Jaw continuity is retained", "p698"),
      _q("Where are vertical cuts made?", "Through sockets of extracted adjacent teeth", "p699"),
      _q("Structures usually spared?", "Inferior border, posterior ramus, condyle", "p699")],
     "Approach Explorer",
     [("Intraoral", "Smaller", "Crevicular flap", "Sockets, vertical and horizontal cuts (p698)."),
      ("Extraoral", "Large posterior", "Submandibular", "Drill holes connected around the lesion (p699).")])

_add("segmental_resection_disarticulation", _svg_segmental(),
     [_q("Where is the IAN bundle ligated?", "Above the lingula", "p700"),
      _q("Incisions for disarticulation?", "Postramal (Hinds) and submandibular (Risdon)", "p700"),
      _q("Airway precaution anteriorly?", "Secure genioglossus forward", "p700")],
     "Segmental Resection Explorer",
     [("Body", "Intraoral", "Ligate bundle", "IMF or reconstruction plate (p700)."),
      ("With condyle", "Extraoral", "Hinds plus Risdon", "Plate with condylar prosthesis (p700-p701)."),
      ("Midline", "Extraoral", "Genial muscles", "Plate contoured before excision (p702).")])

_add("maxillectomy", _svg_maxillectomy(),
     [_q("Incision for maxillectomy?", "Weber-Fergusson", "p702"),
      _q("Pterygoid plates are separated with?", "A pterygoid chisel", "p703"),
      _q("Obturator removed after?", "15 days", "p704")],
     "Maxillectomy Modifications",
     [("Orbital floor", "Sinus roof reached", "Not invaded", "Include orbital floor (p703)."),
      ("Exenteration", "Orbit or ethmoid", "Invaded", "Orbital exenteration mandatory (p704)."),
      ("Premaxilla sparing", "Posterior sinus", "Conservative", "Spare the premaxilla (p704).")])

_add("reconstruction_after_resection", _svg_reconstruction(),
     [_q("Effect of hemimandibulectomy?", "Deviation, altered movement, asymmetry", "p704"),
      _q("Wait after extraction before extraoral grafting?", "6 to 8 weeks", "p706"),
      _q("Waiting period before delayed reconstruction?", "Usually 6 months", "p707")],
     "Reconstruction Explorer",
     [("Immediate", "Single stage", "Early function", "Risk of recurrence in graft and infection (p704-p706)."),
      ("Delayed", "Second stage", "IMF or plate", "Prevents cicatricial displacement (p706).")])

_add("ameloblastoma_clinical_radiology", _svg_ameloblastoma(),
     [_q("Who coined ameloblastoma?", "Ivy and Churchill, 1934", "p707"),
      _q("Mandible to maxilla?", "5:1", "p708"),
      _q("Typical radiograph?", "Multilocular soap bubble", "p708")],
     "Ameloblastoma Types",
     [("Solid/multicystic", "86%", "Central", "Follicular or plexiform (p707)."),
      ("Unicystic", "13%", "Central", "Luminal, intraluminal, mural (p707)."),
      ("Peripheral", "1%", "Gingiva", "Extraosseous (p707).")])

_add("ameloblastoma_histology_variants", _svg_histology(),
     [_q("Characteristic feature?", "Outer nuclei polarized away from basement membrane", "p708"),
      _q("Most aggressive variant?", "Granular cell", "p710"),
      _q("Dense collagen stroma?", "Desmoplastic type", "p710")],
     "Variant Explorer",
     [("Acanthomatous", "Follicular", "Squamous metaplasia", "Keratin pearls (p709)."),
      ("Granular cell", "Follicular", "Aggressive", "Recurs and may metastasize (p710)."),
      ("Desmoplastic", "Stroma", "Collagen", "High recurrence (p710).")])

_add("ameloblastoma_management", _svg_margins(),
     [_q("Safe margin?", "About 2 cm", "p711"),
      _q("Recurrence after curettage (multicystic)?", "55 to 100%", "p711"),
      _q("Orbital contents involved?", "Total maxillectomy with exenteration", "p712")],
     "Maxillary Extent (Jackson and Callon Forte)",
     [("Maxilla only", "Floor free", "Partial maxillectomy", "p712."),
      ("Orbital floor", "Periorbita free", "Total maxillectomy", "p712."),
      ("Skull bone", "Skull base", "Neurosurgical", "p712.")])

_add("ceot_squamous_clear_cell", _svg_ceot(),
     [_q("CEOT is also called?", "Pindborg tumor", "p714"),
      _q("Concentric calcifications?", "Liesegang rings", "p714"),
      _q("Squamous odontogenic tumor arises from?", "Rests of Malassez", "p714")],
     "Epithelial Tumor Explorer",
     [("CEOT", "Pindborg 1955", "Amyloid, calcification", "Excision with margin; recurrence 15% (p714)."),
      ("Squamous", "Pullon 1975", "No palisading", "Conservative excision (p714)."),
      ("Clear cell", "Waldron 1984", "Clear cells", "Treat radically (p715).")])

_add("mixed_tumors_aot", _svg_aot(),
     [_q("Age and sex of AOT?", "10 to 20 years, females 65%", "p716"),
      _q("Usual impacted tooth?", "Canine, about 74%", "p717"),
      _q("Ameloblastic fibroma recurrence?", "20%", "p715")],
     "Mixed Tumor Explorer",
     [("Ameloblastic fibroma", "No hard tissue", "Enucleate", "Mandibular third molar area (p715)."),
      ("Fibro-odontoma", "Enamel and dentin", "Enucleate", "Children, males 3:1 (p715)."),
      ("AOT", "Capsule", "Enucleate", "Anterior maxilla, recurrence rare (p716-p717).")])

_add("odontoma", _svg_odontoma(),
     [_q("Is it a true neoplasm?", "No", "p717"),
      _q("Bag of marbles?", "Compound odontoma", "p718"),
      _q("Large complex odontoma removal?", "Section it into pieces", "p720")],
     "Odontoma Explorer",
     [("Compound", "Anterior", "Tooth-like", "Canine region 62% (p718)."),
      ("Complex", "Posterior", "Amorphous", "Third molar region (p718).")])

_add("odontogenic_fibroma_myxoma_cementoblastoma", _svg_cementoblastoma(),
     [_q("Tooth vitality in cementoblastoma?", "Frequently vital", "p723"),
      _q("Myxoma radiograph?", "Soap bubble, honeycomb, tennis racket", "p721"),
      _q("Treatment of central odontogenic fibroma?", "Enucleation and curettage", "p720")],
     "Ectomesenchymal Tumor Explorer",
     [("Fibroma", "Not capsulated", "Enucleate", "Enucleation and curettage (p720)."),
      ("Myxoma", "Infiltrative", "Resect", "High recurrence (p722)."),
      ("Cementoblastoma", "Root fused", "Enucleate", "Extract the tooth (p723).")])

_add("ossifying_fibroma", _svg_ossifying(),
     [_q("Sex ratio?", "Female to male 5:1", "p723"),
      _q("Mandibular sign?", "Downward bowing of inferior cortex", "p723"),
      _q("Juvenile type recurrence?", "30 to 58%", "p726")],
     "Ossifying Fibroma Explorer",
     [("Conventional", "3rd-4th decade", "Enucleate", "No recurrence (p723)."),
      ("Juvenile aggressive", "Under 15", "Excise completely", "Orbit, frontal, ethmoid (p724).")])

_add("osteoma_osteoblastoma_osteochondroma", _svg_osteochondroma(),
     [_q("Gardner syndrome inheritance?", "Autosomal dominant", "p728"),
      _q("Old name of osteoblastoma?", "Giant osteoid osteoma", "p728"),
      _q("Cap of osteochondroma?", "Hyaline cartilage", "p729")],
     "Bone Tumor Explorer",
     [("Osteoma", "Mature bone", "Peripheral or endosteal", "Conservative excision (p726-p727)."),
      ("Osteoblastoma", "Over 2 cm", "Active osteoblasts", "Complete excision (p728-p729)."),
      ("Osteochondroma", "Cartilage cap", "Condyle, coronoid", "Excise; no recurrence reported (p729).")])

_add("fibrous_dysplasia", _svg_fibrous_dysplasia(),
     [_q("Commonest type?", "Monostotic, 80 to 85%", "p731"),
      _q("McCune-Albright triad?", "Polyostotic disease, cafe au lait macules, endocrinopathy", "p731"),
      _q("Contraindicated therapy?", "Radiation", "p734")],
     "Fibrous Dysplasia Explorer",
     [("Monostotic", "80-85%", "One bone", "Maxilla more than mandible (p731)."),
      ("Polyostotic", "Uncommon", "Several bones", "McCune-Albright in females (p731-p733)."),
      ("Treatment", "Contour", "After growth", "Regrowth 25 to 50% (p734).")])

_add("cemento_osseous_dysplasias", _svg_cod(),
     [_q("Pulps in periapical dysplasia?", "Vital and noninflamed", "p735"),
      _q("Focal type patient?", "White females 40 to 50", "p734"),
      _q("Avoid in florid disease?", "Extraction, biopsy and trauma", "p736")],
     "Dysplasia Explorer",
     [("Periapical", "Lower anterior", "3 stages", "No treatment (p734-p735)."),
      ("Focal", "Posterior mandible", "Curettage biopsy", "Not separable from bone (p734)."),
      ("Florid", "Bilateral", "Cotton wool", "Osteomyelitis risk (p736).")])

_add("cherubism_giant_cell_granuloma", _svg_cherubism(),
     [_q("Who coined cherubism?", "Jones, 1933", "p736"),
      _q("CGCG common site?", "Mandible 72%, anterior", "p738"),
      _q("Exclude which tumor by blood tests?", "Brown tumor of hyperparathyroidism", "p739")],
     "Giant Cell Lesion Explorer",
     [("Cherubism", "Inherited", "Bilateral", "Involutes after puberty (p737)."),
      ("CGCG nonaggressive", "Slow", "Curettage", "Painless swelling (p738)."),
      ("CGCG aggressive", "Rapid", "Resection", "Pain and root resorption (p738-p739).")])

_add("kcot_features", _svg_kcot(),
     [_q("Who coined keratocyst?", "Philipsen, 1956", "p739"),
      _q("Commonest site?", "Mandibular angle, about 49%", "p740"),
      _q("Tooth vitality nearby?", "Vital", "p741")],
     "KCOT versus OOC",
     [("KCOT", "Parakeratinized", "Recurrence 12-60%", "Uni or multilocular, syndrome link (p740)."),
      ("OOC", "Orthokeratinized", "Recurrence 2%", "Unilocular, no syndrome link (p740).")])

_add("kcot_histology_recurrence", _svg_kcot_lining(),
     [_q("Lining thickness?", "5 to 8 cell layers", "p743"),
      _q("Gene and locus?", "PTCH, loss at 9q22", "p744"),
      _q("Aspirate protein?", "Below 4 g per 100 mL", "p744")],
     "Recurrence Mechanisms (Brannon)",
     [("Incomplete removal", "Lining", "Thin and friable", "p744."),
      ("Satellite cysts", "Rests", "Left behind", "p744."),
      ("Adjacent new lesion", "Apparent", "Read as recurrence", "p744.")])

_add("kcot_treatment", _svg_kcot_treatment(),
     [_q("Composition of Carnoy's?", "60% ethanol, 30% chloroform, 10% glacial acetic acid", "p746"),
      _q("Penetration depth?", "1.54 mm in 5 minutes", "p746"),
      _q("Lowest recurrence in the review?", "Resection, or peripheral ostectomy with Carnoy's, 0%", "p748")],
     "KCOT Treatment Explorer",
     [("Enucleation", "Alone", "26.09%", "Recurrence in the quoted review (p748)."),
      ("Marsupialization", "Alone", "40%", "Recurrence in the quoted review (p748)."),
      ("Resection", "Radical", "0%", "For multiple recurrences (p746, p748).")])

_add("basal_cell_nevus_syndrome", _svg_gorlin(),
     [_q("Who described it in detail?", "Gorlin, 1965", "p748"),
      _q("Calcification seen?", "Falx cerebri", "p749"),
      _q("SHH blocking alkaloid?", "Cyclopamine", "p750")],
     "Syndrome Feature Explorer",
     [("Face", "Bossing", "Hypertelorism", "Prognathism (p748)."),
      ("Skeleton", "Ribs", "Falx", "Bifid ribs, bridged sella (p749)."),
      ("Skin", "Nevi", "Carcinoma", "Basal cell nevi and carcinomas (p749).")])

TUMOR_COMPARISONS.extend([
    {"id": "comp_ameloblastoma_vs_kcot", "title": "Ameloblastoma versus KCOT",
     "table": [["Expansion", "Buccolingual, marked", "Late, along medulla"], ["Surgery", "Resection with margin", "Enucleation with adjuncts"], ["Origin of name", "Ivy and Churchill 1934", "WHO 2005 reclassification"]]},
    {"id": "comp_compound_vs_complex_odontoma", "title": "Compound versus Complex Odontoma",
     "table": [["Form", "Tooth-like units", "Disorderly mass"], ["Site", "Anterior", "Posterior"], ["Radiograph", "Bag of marbles", "Dense mass"]]},
    {"id": "comp_ossifying_fibroma_vs_fibrous_dysplasia", "title": "Ossifying Fibroma versus Fibrous Dysplasia",
     "table": [["Border", "Sharp", "Blends with bone"], ["Histology", "Osteoblasts on bone", "C-shaped woven trabeculae"], ["Surgery", "Enucleation", "Recontouring"]]},
])

TUMOR_CHEAT_KEY_POINTS.extend([
    "Benign jaw tumors (Ch 38): ameloblastoma 18% of odontogenic tumors, mandible to maxilla 5:1, margin about 2 cm, never curette; AOT anterior maxilla with impacted canine; CEOT driven snow; myxoma tennis racket; fibrous dysplasia ground glass, no radiotherapy; CGCG check calcium and PTH; KCOT lining 5-8 cells, PTCH, Carnoy's 1.54 mm (OMS Reference, p692-p751).",
])

TUMOR_CHEAT_SECTIONS["ch38"] = {
    "title": "Benign Jaw Tumors (Ch 38): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Ameloblastoma | **1%** of oral, **18%** of odontogenic tumors; age **36**; **5:1** `[p707-p708]` |
| Curettage recurrence | Multicystic **55-100%**, unicystic **18-25%**; margin **2 cm** `[p711]` |
| Malignant change | **2-4%**, lung and long bones `[p708]` |
| CEOT | Pindborg **1955**; **1%**; recurrence **15%** `[p714]` |
| AOT | **10-20** years; females **65%**; maxilla **65%**; canine **74%** `[p716-p717]` |
| Ameloblastic fibroma | Recurrence **20%** `[p715]` |
| Myxoma | **9.2%**; recurrence **25%**, also given as **33%** `[p720, p722]` |
| Ossifying fibroma | Female **5:1**; juvenile under **15**, recurs **30-58%** `[p723-p726]` |
| Fibrous dysplasia | Monostotic **80-85%**; regrowth **25-50%** `[p731, p734]` |
| CGCG | Mandible **72%**; females **2:1**; recurrence **10-50%** or more `[p738-p739]` |
| KCOT | **5-11%**; **49%** at angle; recurrence **2.5-62%** `[p740, p743]` |
| Carnoy's solution | **60:30:10**; **3-15** min; **1.54 mm** in 5 min `[p746]` |
| Maxillectomy | Antibiotics **5-7** days; obturator out at **15** days `[p704]` |""",
}
