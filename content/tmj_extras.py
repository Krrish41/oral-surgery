# -*- coding: utf-8 -*-
"""
Support data for Section 5 (Temporomandibular Joint): original inline SVG schematics,
flashcards, classification presets, comparison pairs and cheat-sheet rows.
Imported by diagrams_data.py, interactive_data.py and cheat_sheet.py.
No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _t, _b, _line, _fc, _flow, _AMB, _RED, _BLU, _GRN, _SLT

TMJ_SCHEMATICS = {}
TMJ_FLASHCARDS = {}
TMJ_PRESETS = {}
TMJ_COMPARISONS = []
TMJ_CHEAT_KEY_POINTS = []
TMJ_CHEAT_SECTIONS = {}

_BONE = "#f5e6c8"
_DISK = "#93c5fd"
_MUS = "#fecaca"
_INK = "#475569"
_CUT = "#b91c1c"
_NERVE = "#ca8a04"


def _title(s):
    return _t(14, 18, s, 11, "#0f172a", weight="bold")


def _p(d, fill="none", stroke=_INK, width=1.6, dash=False):
    extra = ' stroke-dasharray="5,3"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{extra}/>'


def _c(x, y, r, fill="#ffffff", stroke=_INK):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'


def _lab(x, y, s, anchor="start", color="#334155", size=9, bold=False):
    return _t(x, y, s, size, color, anchor, "bold" if bold else "normal")


def _add(tid, svg, cards, preset_title, types):
    """Register one topic: schematic, flashcards and a classification explorer."""
    TMJ_SCHEMATICS[tid] = svg
    TMJ_FLASHCARDS[tid] = _fc(cards)
    TMJ_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


# ================================================================ Chapter 22
def _svg_anatomy():
    body = _title("Sagittal section of the TMJ, anterior to the left (OMS Reference p351-p355)")
    # temporal bone: eminence, fossa, postglenoid tubercle
    body += _p("M140,40 L470,40 L470,120 L420,128 C405,80 370,66 340,70 C300,76 285,130 250,132 C220,132 205,100 140,90 Z", _BONE)
    # external auditory meatus
    body += _c(455, 160, 22, "#1e293b")
    # condyle and neck
    body += _p("M300,150 C300,108 390,108 390,150 C390,170 372,178 368,190 L382,262 L320,262 L322,190 C318,178 300,170 300,150 Z", _BONE)
    # disk: anterior band, intermediate zone, posterior band
    body += _p("M250,140 C262,130 280,140 296,130 C312,104 330,84 360,82 C392,84 402,104 398,126 C386,112 372,106 352,104 C328,108 318,124 306,142 C290,156 262,154 250,140 Z", _DISK)
    # bilaminar zone
    body += _p("M398,108 C412,108 420,116 428,124", stroke=_CUT, width=2.4, dash=True)
    body += _p("M397,126 C402,142 396,158 386,166", stroke=_INK, width=2.4, dash=True)
    # lateral pterygoid
    body += _p("M120,150 L250,136 L252,146 L130,166 Z", _MUS)
    body += _p("M120,196 L304,160 L314,178 L130,214 Z", _MUS)
    # capsule
    body += _p("M232,128 C236,190 290,200 316,200", stroke="#15803d", width=2)
    body += _p("M424,128 C420,180 398,200 374,208", stroke="#15803d", width=2)
    # labels
    body += _lab(20, 80, "articular eminence") + _line(108, 80, 214, 106, False)
    body += _lab(20, 120, "anterior band 2 mm") + _line(110, 118, 262, 142, False)
    body += _lab(20, 150, "superior head,") + _lab(20, 161, "lateral pterygoid")
    body += _lab(20, 222, "inferior head to condylar neck")
    body += _lab(210, 56, "glenoid fossa (thin roof)") + _line(312, 58, 350, 68, False)
    body += _lab(488, 66, "posterior band 3 mm") + _line(486, 66, 388, 100, False)
    body += _lab(488, 96, "superior lamina (elastin)") + _line(486, 94, 420, 116, False)
    body += _lab(488, 116, "postglenoid tubercle") + _line(486, 114, 440, 124, False)
    body += _lab(488, 196, "inferior lamina (collagen)") + _line(486, 194, 396, 156, False)
    body += _lab(488, 224, "capsule") + _line(486, 221, 404, 192, False)
    body += _lab(488, 162, "ext. auditory meatus")
    body += _lab(344, 152, "condyle", "middle", bold=True)
    body += _lab(20, 250, "intermediate zone 1 mm") + _line(128, 247, 322, 114, False)
    body += _lab(20, 280, "upper space 1.2 mL: translation;  lower space 0.9 mL: rotation", bold=True)
    return _svg(640, 292, body, 640)


def _position(x, cx, cy, label, note):
    out = _p(f"M{x+8},62 C{x+40},66 {x+52},118 {x+74},118 C{x+104},118 {x+112},56 {x+142},56 C{x+170},58 {x+178},82 {x+182},96 L{x+182},40 L{x+8},40 Z", _BONE)
    out += _p(f"M{cx-26},{cy+2} C{cx-18},{cy-30} {cx+18},{cy-30} {cx+26},{cy+2} C{cx+12},{cy-14} {cx-12},{cy-14} {cx-26},{cy+2} Z", _DISK)
    out += _c(cx, cy + 12, 19, _BONE)
    out += _p(f"M{cx-9},{cy+28} L{cx-4},{cy+74} L{cx+22},{cy+74} L{cx+11},{cy+27} Z", _BONE)
    out += _lab(x + 95, 224, label, "middle", bold=True)
    out += _lab(x + 95, 238, note, "middle", size=8.5)
    return out


def _svg_movements():
    body = _title("Condyle and disk during opening (OMS Reference p356)")
    body += _position(14, 156, 90, "Closed", "condyle on intermediate zone")
    body += _position(224, 318, 128, "Early opening", "rotation, lower space")
    body += _position(434, 506, 140, "Full opening", "translation, upper space")
    body += _line(178, 180, 226, 180) + _line(388, 180, 436, 180)
    body += _p("M566,96 C556,120 546,138 532,142", stroke=_CUT, width=2, dash=True)
    body += _lab(562, 120, "retrodiskal", "start", _CUT) + _lab(562, 131, "lamina taut", "start", _CUT)
    body += _lab(320, 258, "Disk rotates posteriorly on the condyle as the complex moves forward", "middle")
    return _svg(640, 270, body, 640)


def _svg_classification():
    body = _title("TMJ disorders (OMS Reference p357-p358)")
    body += _b(235, 28, 170, 28, ["TMJ disorders"], _SLT, 10.5)
    body += _line(290, 56, 160, 76) + _line(350, 56, 480, 76)
    body += _b(30, 76, 260, 34, ["Extrinsic (extra-articular)"], _BLU, 10)
    body += _b(350, 76, 260, 34, ["Intrinsic (intra-articular)"], _AMB, 10)
    body += _line(160, 110, 160, 124) + _line(480, 110, 480, 124)
    body += _b(30, 124, 260, 62, ["Masticatory muscle", "protective splinting, spasm (MPDS),", "myositis"], _BLU, 9.5)
    body += _b(30, 194, 260, 62, ["Extrinsic trauma", "arthritis, fracture, disk derangement,", "myospasm, tendonitis, contracture"], _BLU, 9.5)
    body += _b(30, 264, 260, 46, ["Trismus = false ankylosis"], _RED, 9.5)
    body += _b(350, 124, 260, 186, [
        "Intrinsic group",
        "Trauma: dislocation, hemarthrosis,", "fracture",
        "Disk displacement: with or without", "reduction",
        "Arthritis: osteo, rheumatoid,", "juvenile, infectious",
        "Developmental condylar defects",
        "Ankylosis",
        "Neoplasms: benign, malignant"], _AMB, 9.5)
    return _svg(640, 322, body, 640)


def _side(x, cx, cy, label):
    out = _p(f"M{x},96 C{x+40},100 {x+50},146 {x+76},146 C{x+104},146 {x+118},66 {x+160},70 C{x+196},74 {x+206},100 {x+212},118 L{x+212},40 L{x},40 Z", _BONE)
    out += _c(cx, cy, 22, _BONE)
    out += _p(f"M{cx-10},{cy+20} L{cx-2},{cy+78} L{cx+28},{cy+78} L{cx+13},{cy+19} Z", _BONE)
    out += _lab(x + 106, 222, label, "middle", bold=True)
    return out


def _svg_dislocation():
    body = _title("Anterior dislocation and bimanual reduction (OMS Reference p358, p362)")
    body += _side(30, 186, 112, "Normal: condyle in fossa")
    body += _side(300, 332, 150, "Dislocated: in front of eminence")
    body += _line(332, 182, 332, 210, color=_CUT)
    body += _line(358, 174, 438, 174, color=_CUT)
    body += _line(438, 164, 450, 126, color=_CUT)
    body += _b(526, 70, 104, 40, ["1 Down", "thumbs on molars"], _RED, 9)
    body += _b(526, 118, 104, 40, ["2 Back", "clear eminence"], _AMB, 9)
    body += _b(526, 166, 104, 40, ["3 Up into fossa", "chin lifted"], _GRN, 9)
    body += _lab(320, 244, "Then barrel bandage 10-14 days, semisolid diet, analgesics 3-5 days", "middle")
    return _svg(640, 256, body, 640)


def _emin(x, title, note):
    out = _p(f"M{x+6},80 C{x+40},84 {x+52},136 {x+78},136 C{x+106},136 {x+114},66 {x+148},68 C{x+176},70 {x+186},92 {x+190},104 L{x+190},40 L{x+6},40 Z", _BONE)
    out += _c(x + 140, 112, 20, _BONE)
    out += _p(f"M{x+130},130 L{x+138},184 L{x+164},184 L{x+152},129 Z", _BONE)
    out += _lab(x + 98, 210, title, "middle", bold=True)
    out += _lab(x + 98, 224, note, "middle", size=8.5)
    return out


def _svg_recurrent():
    body = _title("Operations on the articular eminence (OMS Reference p365-p368)")
    body += _emin(14, "Dautry", "zygomatic arch cut and depressed")
    body += _p("M58,104 L96,152 L108,143 L76,100 Z", "#fde68a", _CUT)
    body += _emin(222, "Onlay graft (Mayor)", "raises height of eminence")
    body += _p("M278,134 C290,154 312,154 324,128 C312,140 292,140 278,134 Z", "#bbf7d0", "#15803d")
    body += _emin(430, "Eminectomy (Myrhaug)", "condyle returns freely")
    body += _p("M452,104 L540,94", stroke=_CUT, width=3, dash=True)
    body += _lab(470, 164, "cut at base, bur", "middle", _CUT) + _lab(470, 176, "10 degrees down", "middle", _CUT)
    body += _lab(320, 248, "First two block forward excursion; eminectomy removes the obstruction", "middle")
    return _svg(640, 260, body, 640)


def _svg_approaches():
    body = _title("Incisions to reach the TMJ, right side (OMS Reference p368-p375)")
    # mandible
    body += _p("M300,108 C300,84 340,84 340,108 L346,236 C346,266 330,276 300,278 L130,268 L128,228 L250,222 C262,196 262,150 258,122 C270,112 290,120 300,108 Z", _BONE)
    # ear and canal
    body += _p("M352,78 C420,52 452,110 424,152 C410,176 388,190 370,180 C358,168 364,140 352,130 Z", "#fde8e8")
    body += _c(362, 116, 9, "#1e293b")
    # preauricular
    body += _p("M350,66 L350,152", stroke=_CUT, width=2.4, dash=True)
    # Al-Kayat question mark
    body += _p("M278,48 C330,26 392,38 388,62 C384,72 362,70 352,76", stroke="#7c3aed", width=2.4, dash=True)
    # endaural
    body += _p("M344,70 C346,96 348,104 364,108", stroke="#0369a1", width=2.4)
    # postauricular
    body += _p("M398,66 C446,90 446,160 404,196", stroke="#15803d", width=2.4, dash=True)
    # Hind
    body += _p("M366,182 C362,214 358,240 346,262", stroke="#b45309", width=2.4, dash=True)
    # Risdon
    body += _p("M352,286 C330,298 270,296 208,288", stroke="#0f766e", width=2.4, dash=True)
    # facial nerve
    body += _c(384, 186, 4, _NERVE, _NERVE)
    body += _p("M384,186 C366,188 346,184 330,176", stroke=_NERVE, width=3)
    body += _p("M330,176 C314,142 300,96 268,66", stroke=_NERVE, width=2)
    body += _p("M330,176 C300,200 240,240 180,256", stroke=_NERVE, width=2)
    body += _lab(20, 50, "Al-Kayat and Bramley / Popowich", color="#7c3aed", bold=True) + _line(188, 47, 276, 47, False, "#7c3aed")
    body += _lab(20, 80, "temporal branch of facial nerve", color="#854d0e") + _line(172, 78, 284, 80, False, _NERVE)
    body += _lab(20, 110, "cut fascia within 0.8 cm of the canal", color=_CUT)
    body += _lab(470, 60, "Preauricular (Dingman)", color=_CUT, bold=True) + _line(466, 57, 352, 90, False, _CUT)
    body += _lab(470, 88, "Endaural: 1 cm into meatus", color="#0369a1", bold=True) + _line(466, 86, 368, 108, False, "#0369a1")
    body += _lab(470, 130, "Postauricular", color="#15803d", bold=True) + _line(466, 128, 436, 130, False, "#15803d")
    body += _lab(470, 194, "facial nerve trunk", color="#854d0e") + _line(466, 191, 390, 187, False, _NERVE)
    body += _lab(470, 236, "Hind: 1 cm behind ramus", color="#b45309", bold=True) + _line(466, 233, 362, 228, False, "#b45309")
    body += _lab(470, 288, "Risdon: 1 cm below angle", color="#0f766e", bold=True) + _line(466, 286, 350, 288, False, "#0f766e")
    return _svg(640, 308, body, 640)


_add("tmj_ch22_anatomy_capsule_ligaments_disk", _svg_anatomy(),
     [("Define the TMJ.", "Articulation between squamous temporal bone and mandibular condyle (OMS Reference [p351])."),
      ("Check ligament of the TMJ?", "Lateral temporomandibular ligament (OMS Reference [p353])."),
      ("Thickest disk zone?", "Posterior band, 3 mm (OMS Reference [p354])."),
      ("Joint space volumes?", "Upper 1.2 mL, lower 0.9 mL (OMS Reference [p354])."),
      ("Condyle covering?", "Fibrocartilage (OMS Reference [p352]).")],
     "Joint Component Explorer",
     [("Glenoid fossa", "Cranial", "Thin roof", "Partition from middle cranial fossa (p352)."),
      ("Condyle", "Mandibular", "13-25 mm by 5.5-16 mm", "Ovoid, mostly slightly convex (p352)."),
      ("Disk", "Intracapsular", "1, 2 and 3 mm zones", "Jockey cap shape, shock absorber (p354)."),
      ("Lateral ligament", "Check ligament", "Limits anterior excursion", "Prevents posterior dislocation (p353).")])

_add("tmj_ch22_nerve_supply_movements_features", _svg_movements(),
     [("Largest nerve to the TMJ?", "Auriculotemporal (OMS Reference [p355])."),
      ("Rotation occurs where?", "Lower compartment (OMS Reference [p356])."),
      ("Trigger muscle for opening?", "Lateral pterygoid (OMS Reference [p356])."),
      ("Retrusion muscle?", "Posterior fibres of temporalis (OMS Reference [p356]).")],
     "Jaw Movement Explorer",
     [("Opening", "Digastric", "Lateral pterygoid triggers", "Disk rotates posteriorly on the condyle (p356)."),
      ("Closing", "Elevators", "Masseter, medial pterygoid, temporalis", "Disk glides back and up (p356)."),
      ("Protrusion", "Both pterygoids", "Equal and simultaneous", "Forward movement (p356)."),
      ("Lateral", "Unilateral", "Pterygoids acting alternately", "Side to side excursion (p356).")])

_add("tmj_ch22_disorders_classification_trismus", _svg_classification(),
     [("Define trismus.", "Restriction of normal oral opening (OMS Reference [p357])."),
      ("Trismus is also called?", "False ankylosis (OMS Reference [p357])."),
      ("Post-block trismus muscle?", "Medial pterygoid (OMS Reference [p358])."),
      ("Intrinsic disk disorders?", "Anterior displacement with and without reduction (OMS Reference [p358]).")],
     "TMJ Disorder Explorer",
     [("Muscle disorders", "Extrinsic", "Splinting, MPDS, myositis", "Cause lies outside the capsule (p357)."),
      ("Extrinsic trauma", "Extrinsic", "Arthritis, fracture, contracture", "Function hampered (p357)."),
      ("Intrinsic trauma", "Intrinsic", "Dislocation, hemarthrosis, fracture", "Inside the capsule (p358)."),
      ("Arthritis", "Intrinsic", "Osteo, rheumatoid, infectious", "Includes juvenile rheumatoid (p358).")])

_add("tmj_ch22_acute_and_long_standing_dislocation", _svg_dislocation(),
     [("Define dislocation.", "Condyles past the articular eminence needing manual reduction (OMS Reference [p358])."),
      ("Force order in reduction?", "Downward then backward (OMS Reference [p362])."),
      ("Barrel bandage duration?", "10 to 14 days (OMS Reference [p362])."),
      ("Long-standing means?", "More than one month (OMS Reference [p362]).")],
     "Dislocation Explorer",
     [("Acute", "Complete luxation", "Manual reduction", "Anteromedial commonest (p358)."),
      ("Recurrent", "Subluxation", "Self-reducing", "Hypermobility (p363)."),
      ("Long-standing", "Over 1 month", "GA, open reduction", "Eminectomy or condylectomy if it fails (p362-p363)."),
      ("Superior", "Rare", "Blow on open mouth", "Fracture of fossa roof (p359).")])

_add("tmj_ch22_recurrent_dislocation_and_eminectomy", _svg_recurrent(),
     [("Who described five categories?", "Miller and Murphy, 1976 (OMS Reference [p365])."),
      ("First eminectomy report?", "Myrhaug, 1951 (OMS Reference [p366])."),
      ("Artery at risk?", "Middle meningeal (OMS Reference [p367])."),
      ("Ehlers-Danlos features?", "Hyperelastic and fragile skin, hypermobile joints, fragile vessels (OMS Reference [p363]).")],
     "Recurrent Dislocation Procedures",
     [("Capsule tightening", "Category 1", "Capsulorrhaphy", "Short-lived effect (p365)."),
      ("Mechanical obstacle", "Category 2", "Lindemann, Mayor, Dautry, Findlay", "Poor long-term success (p365)."),
      ("Direct restraint", "Category 3", "Fascia sling", "Questionable results (p365-p366)."),
      ("Muscle balance", "Category 4", "Temporalis scarification, pterygoid myotomy", "Restricts opening (p366)."),
      ("Remove obstacle", "Category 5", "Meniscectomy, high condylectomy, eminectomy", "Free movement (p366).")])

_add("tmj_ch22_surgical_approaches", _svg_approaches(),
     [("Most standard approach?", "Preauricular (OMS Reference [p370])."),
      ("Risdon incision level?", "1 cm below the angle (OMS Reference [p368])."),
      ("Facial nerve division point?", "1.5 to 2.8 cm below the canal (OMS Reference [p373])."),
      ("Safe distance for fascial incision?", "Not more than 0.8 cm in front of the canal (OMS Reference [p374]).")],
     "TMJ Approach Explorer",
     [("Preauricular", "Dingman 1951", "Capsule and disk", "Blair, Thoma and Al-Kayat modifications (p370-p373)."),
      ("Endaural", "Cosmetic", "1 cm into meatus", "Risk of meatal stenosis (p368)."),
      ("Postauricular", "Cosmetic", "Poor access", "Pinna paresthesia and stenosis (p368)."),
      ("Risdon", "Submandibular", "Neck and sigmoid notch", "Cannot reach the head (p369)."),
      ("Hind", "Postramal", "Neck and ramus", "Watch posterior facial vein (p370)."),
      ("Coronal", "Extensive", "Upper and middle face", "Scar in hairline (p375).")])

TMJ_COMPARISONS.extend([
    {"id": "comp_dislocation_vs_subluxation", "title": "TMJ Dislocation versus Subluxation",
     "table": [["Reduction", "Manual", "Self-reducing"], ["Extent", "Complete", "Incomplete"], ["Course", "Acute event", "Recurrent habitual"]]},
    {"id": "comp_extrinsic_vs_intrinsic_tmj", "title": "Extrinsic versus Intrinsic TMJ Disorders",
     "table": [["Site", "Outside the capsule", "Inside the capsule"], ["Examples", "Muscle spasm, trismus", "Disk displacement, arthritis, ankylosis"]]},
])

TMJ_CHEAT_KEY_POINTS.append(
    "TMJ (Ch 22): ginglymodiarthrodial joint; disk zones 2, 1, 3 mm; upper space 1.2 mL, lower 0.9 mL; dislocation reduced by downward then backward pressure, barrel bandage 10-14 days; eminence 1.5 cm in front of the meatus; incise temporal fascia within 0.8 cm of the canal (OMS Reference, p351-p375).")

TMJ_CHEAT_SECTIONS["ch22"] = {
    "title": "Temporomandibular Joint (Ch 22): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Condyle size | Mediolateral **13-25 mm**, anteroposterior **5.5-16 mm** `[p352]` |
| Condyle shape | Convex **58%**, flat **25%**, pointed **12%**, rounded **3%** `[p352]` |
| Disk zones | Anterior **2 mm**, intermediate **1 mm**, posterior **3 mm** `[p354]` |
| Joint volumes | Upper **1.2 mL**, lower **0.9 mL** `[p354]` |
| Dislocation causes | Extrinsic **60%**, intrinsic **40%** `[p359]` |
| Akinbami types | I below, II in front of, III high in front of the eminence `[p359]` |
| After reduction | Barrel bandage **10-14 days**; analgesics **3-5 days** `[p362]` |
| Long-standing | Longer than **one month** `[p362]` |
| Eminectomy | Myrhaug **1951**; eminence **1.5 cm** from meatus; bur **10 degrees** down; dressing **48-72 h** `[p366-p368]` |
| Facial nerve | Divides **1.5-2.8 cm** below the canal; temporal branch average **2 cm** (0.8-3.5) `[p373-p374]` |
| Fascial incision limit | **0.8 cm** in front of the canal `[p374]` |""",
}

# == end of chapter entries ==
