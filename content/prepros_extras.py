# -*- coding: utf-8 -*-
"""
Support data for Section 8 (Preprosthetic Surgery): original inline SVG schematics,
flashcards, classification presets, comparison pairs and cheat-sheet rows.
Imported by diagrams_data.py, interactive_data.py and cheat_sheet.py.
No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _t, _b, _line, _fc, _AMB, _RED, _BLU, _GRN, _SLT

PREPROS_SCHEMATICS = {}
PREPROS_FLASHCARDS = {}
PREPROS_PRESETS = {}
PREPROS_COMPARISONS = []
PREPROS_CHEAT_KEY_POINTS = []
PREPROS_CHEAT_SECTIONS = {}

_P = "prepros_ch36_"

_BONE = "#f5e6c8"
_MUC = "#fecaca"
_INK = "#475569"
_CUT = "#b91c1c"


def _title(s):
    return _t(14, 18, s, 11, "#0f172a", weight="bold")


def _p(d, fill="none", stroke=_INK, width=1.6, dash=False):
    extra = ' stroke-dasharray="5,3"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{extra}/>'


def _c(x, y, r, fill="#ffffff", stroke=_INK):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'


def _lab(x, y, s, anchor="middle", color="#334155", size=9, bold=False):
    return _t(x, y, s, size, color, anchor, "bold" if bold else "normal")


def _svg_overview():
    body = _title("Preprosthetic surgery: plan of procedures (OMS Reference p623, p625)")
    body += _b(220, 28, 200, 28, ["Preprosthetic surgery"], _SLT, 10)
    for x, head, items, pal in (
        (14, "Ridge correction", ["alveolectomy, alveoloplasty", "tori, genial, mylohyoid", "tuberosity, frenum, epulis"], _AMB),
        (218, "Ridge extension", ["vestibuloplasty: labial", "and lingual", "graft or secondary healing"], _BLU),
        (422, "Ridge augmentation", ["grafts, osteotomies", "sinus lift, distraction", "ridge split"], _GRN),
    ):
        body += _line(320, 56, x + 102, 76)
        body += _b(x, 76, 204, 62, [head] + items, pal, 9)
    body += _lab(14, 153, "Ideal ridge in cross-section", "start", bold=True)
    body += _p("M80,250 C80,190 100,172 125,172 C150,172 170,190 170,250 Z", _BONE)
    body += _p("M68,250 C68,184 96,160 125,160 C154,160 182,184 182,250", stroke=_CUT)
    body += _line(214, 178, 150, 172)
    body += _lab(218, 180, "firm keratinized mucosa, uniform thickness", "start")
    body += _line(214, 204, 160, 204)
    body += _lab(218, 206, "broad U-shaped bone, parallel cortices", "start")
    body += _lab(218, 232, "no undercuts, spikes, scar bands or high attachments", "start")
    return _svg(640, 262, body, 640)


def _ridge(x, top, label, sub):
    out = _p(top, _BONE)
    out += _lab(x + 66, 150, label, bold=True)
    out += _lab(x + 66, 163, sub, size=8.5)
    return out


def _svg_mercier():
    body = _title("Mercier (1995) ridge types and direction of resorption (OMS Reference p622-p623)")
    body += _ridge(14, "M40,130 L48,50 Q80,34 112,50 L120,130 Z", "Type I", "minor modelling")
    body += _ridge(166, "M192,130 L224,52 Q232,42 240,52 L272,130 Z", "Type II", "knife-edged")
    body += _ridge(318, "M344,130 L352,108 Q384,100 416,108 L424,130 Z", "Type III", "down to basal bone")
    body += _ridge(470, "M496,130 L500,114 Q536,132 572,114 L576,130 Z", "Type IV", "pencil-thin, concave")
    body += _b(30, 180, 270, 46, ["Maxilla: upward and inward", "arch becomes narrower"], _BLU, 10)
    body += _b(340, 180, 270, 46, ["Mandible: downward and outward", "4 times the maxillary loss (Tallgren)"], _AMB, 10)
    body += _line(165, 248, 165, 230, color=_CUT) + _line(465, 230, 465, 248, color=_CUT)
    body += _lab(320, 266, "EBL up to 1 mm a year; greatest in the 12 to 18 months after extraction")
    return _svg(640, 278, body, 640)


def _svg_dean():
    body = _title("Dean's intraseptal alveoloplasty, occlusal and side views (OMS Reference p626-p628)")
    body += _p("M40,190 C40,40 260,40 260,190", "#fde8e8")
    body += _p("M80,190 C80,86 220,86 220,190", "#ffffff")
    for x, y in ((62, 150), (74, 112), (100, 84), (134, 70), (168, 70), (202, 84), (228, 112), (240, 150)):
        body += _c(x, y, 9)
    body += _p("M70,132 C92,56 210,56 232,132", stroke=_CUT, width=2, dash=True)
    body += _line(52, 106, 70, 118, False, _CUT) + _line(250, 106, 232, 118, False, _CUT)
    body += _lab(150, 208, "1 septa removed canine to canine")
    body += _lab(150, 222, "2 distal vertical cuts, labial cortex only", color=_CUT)
    body += _p("M340,180 L352,70 Q372,52 388,72 L420,180 Z", _BONE)
    body += _p("M352,72 Q326,90 340,180", stroke=_CUT, width=4)
    body += _line(310, 96, 344, 96, color=_CUT)
    body += _lab(370, 198, "greenstick fracture of labial plate")
    body += _lab(440, 92, "3 fracture at canine sockets", "start")
    body += _lab(440, 108, "4 digital pressure palatally", "start")
    body += _lab(440, 124, "5 file crest, suture, splint", "start")
    body += _lab(440, 148, "Periosteum stays attached,", "start", bold=True)
    body += _lab(440, 162, "no flap, height preserved", "start", bold=True)
    return _svg(640, 232, body, 640)


def _svg_tori():
    body = _title("Removal of tori (OMS Reference p630-p633)")
    body += _p("M40,210 C30,40 250,40 240,210 Z", "#fde8e8")
    body += _p("M106,92 C90,120 100,168 140,168 C180,168 190,120 174,92 C160,76 120,76 106,92 Z", _BONE)
    body += _line(140, 70, 140, 188, False, _CUT)
    body += _p("M118,54 L140,70 L162,54 M118,204 L140,188 L162,204", stroke=_CUT)
    body += _p("M104,120 L176,120 M106,144 L174,144", stroke=_INK, dash=True)
    body += _lab(140, 226, "Palate: midline incision with Y releases;")
    body += _lab(140, 239, "section the torus, never en masse")
    body += _p("M380,70 L440,70 Q452,130 430,196 L390,196 Q368,130 380,70 Z", _BONE)
    body += _c(438, 120, 20, _BONE)
    body += _line(440, 96, 436, 146, False, _CUT)
    body += _line(486, 62, 442, 96, color=_CUT)
    body += _lab(490, 60, "osteotome in bur groove", "start")
    body += _lab(490, 122, "lingual torus", "start")
    body += _lab(490, 138, "premolar region", "start")
    body += _lab(412, 226, "Mandible: lingual flap only;")
    body += _lab(412, 239, "guard submandibular duct")
    return _svg(640, 250, body, 640)


def _svg_tuberosity():
    body = _title("Tuberosity reduction: elliptical wedge (OMS Reference p633-p634)")
    body += _p("M50,70 L250,70 C250,140 200,196 150,196 C100,196 50,140 50,70 Z", _MUC)
    body += _p("M92,70 L208,70 C206,120 180,150 150,150 C120,150 94,120 92,70 Z", _BONE)
    body += _p("M118,194 L148,154 L152,154 L182,194", "#ffffff", _CUT)
    body += _p("M118,190 C110,166 98,150 92,126 M182,190 C190,166 202,150 208,126", stroke=_CUT, dash=True)
    body += _lab(150, 100, "tuberosity bone")
    body += _lab(150, 216, "elliptical crestal incisions, wedge removed")
    body += _b(310, 60, 312, 36, ["1 PSA and greater palatine blocks", "crestal ellipse from tuberosity to premolars"], _AMB, 9)
    body += _b(310, 106, 312, 36, ["2 thin medial margins tangentially", "remove fibrous wedge to bone"], _BLU, 9)
    body += _b(310, 152, 312, 36, ["3 excess bone: chisel, mallet or bur", "trim, suture, stent"], _GRN, 9)
    body += _b(310, 198, 312, 30, ["Sinus perforation: collagen matrix"], _RED, 9)
    return _svg(640, 240, body, 640)


def _svg_frenum():
    body = _title("Frenectomy incisions and closure (OMS Reference p635-p637)")
    body += _p("M110,48 L150,110 L110,172 L70,110 Z", "#fde8e8", _CUT)
    body += _line(110, 48, 110, 172, False, _INK)
    body += _lab(110, 192, "Cross-diamond", bold=True)
    body += _lab(110, 206, "closed vertically")
    body += _p("M320,60 L320,160 M320,60 L280,92 M320,160 L360,128", stroke=_CUT, width=2)
    body += _lab(320, 192, "Z-plasty", bold=True)
    body += _lab(320, 206, "broad frenum, short vestibule")
    body += _p("M490,60 L530,116 L570,60 M530,116 L530,166", stroke=_CUT, width=2)
    body += _lab(530, 192, "V-Y", bold=True)
    body += _lab(530, 206, "localized lengthening")
    body += _lab(320, 232, "Lingual frenum: traction suture, two hemostats, protect the submandibular duct orifice")
    return _svg(640, 244, body, 640)


def _sag(x, flap, raw, head, note):
    out = _lab(x + 140, 40, head, bold=True)
    out += _p(f"M{x+120},196 C{x+100},150 {x+112},96 {x+146},92 C{x+180},96 {x+188},150 {x+170},196 Z", _BONE)
    out += _p(flap, stroke=_CUT, width=4)
    out += _p(raw, stroke="#0369a1", width=3, dash=True)
    out += _lab(x + 140, 214, note)
    return out


def _svg_vestibuloplasty():
    body = _title("Sagittal section of the anterior mandible: lip switch flaps (OMS Reference p639-p640)")
    body += _sag(0, "M146,86 C116,100 104,150 118,180", "M112,62 C80,90 82,140 112,174",
                 "Kazanjian (1924)", "flap from lip; raw area on the LIP")
    body += _sag(320, "M432,66 C404,90 402,150 438,180", "M466,86 C436,100 428,146 440,176",
                 "Clark", "flap based on lip; raw area on BONE")
    body += _p("M70,52 C40,90 46,160 96,196", _MUC)
    body += _p("M390,52 C360,90 366,160 416,196", _MUC)
    body += _lab(46, 58, "lip") + _lab(366, 58, "lip")
    body += _lab(320, 234, "Red: mucosal flap. Blue dashed: raw surface. Obwegeser (1959) grafts skin over Clark's raw periosteum")
    return _svg(640, 246, body, 640)


def _svg_lingual():
    body = _title("Lingual sulcus deepening, coronal view (OMS Reference p640-p641)")
    body += _p("M230,60 Q270,40 300,66 L320,188 Q276,214 232,188 Z", _BONE)
    body += _p("M304,96 C360,100 420,106 470,112", stroke=_CUT, width=5, dash=True)
    body += _p("M312,150 C366,142 422,128 470,112", stroke=_CUT, width=5)
    body += _lab(476, 110, "mylohyoid", "start")
    body += _lab(360, 90, "old high attachment", color=_CUT)
    body += _lab(400, 166, "lowered attachment")
    body += _c(316, 138, 8, "#e0f2fe")
    body += _lab(342, 190, "rubber tubing or stent in sulcus", "start")
    body += _p("M316,146 L316,226 M316,226 L250,226 L250,206", stroke="#0369a1")
    body += _lab(250, 244, "sutures through skin below the inferior border")
    body += _b(14, 60, 190, 34, ["Trauner", "supraperiosteal"], _AMB, 9)
    body += _b(14, 104, 190, 34, ["Caldwell", "subperiosteal + reduce ridge"], _BLU, 9)
    body += _b(14, 148, 190, 34, ["Obwegeser", "buccal + lingual + skin graft"], _GRN, 9)
    return _svg(640, 256, body, 640)


def _sec(x, y):
    return f"M{x},{y+80} L{x+8},{y+24} Q{x+40},{y-2} {x+72},{y+24} L{x+80},{y+80} Z"


def _svg_augmentation():
    body = _title("Ridge augmentation, cross-sections; blue is graft (OMS Reference p641-p646)")
    body += _p(_sec(20, 60), _BONE) + _p("M20,58 Q60,20 100,58 Q60,48 20,58 Z", "#bae6fd")
    body += _lab(60, 160, "Superior border", bold=True) + _lab(60, 174, "height < 10 mm")
    body += _p(_sec(146, 40), _BONE) + _p("M146,122 L226,122 Q186,156 146,122 Z", "#bae6fd")
    body += _lab(186, 160, "Inferior border", bold=True) + _lab(186, 174, "height < 5-8 mm")
    body += _p("M272,104 L277,70 L347,70 L352,104 Z", "#bae6fd") + _p("M272,140 L272,104 L352,104 L352,140 Z", _BONE)
    body += _p("M277,70 L280,58 Q312,36 344,58 L347,70 Z", _BONE)
    body += _lab(312, 160, "Sandwich", bold=True) + _lab(312, 174, "horizontal cut")
    body += _p(_sec(398, 60), _BONE) + _p("M398,140 L406,84 L392,80 L382,138 Z", "#bae6fd")
    body += _line(372, 110, 412, 110, False, _CUT)
    body += _lab(438, 160, "Onlay", bold=True) + _lab(438, 174, "gains width")
    body += _p("M530,140 L534,70 L564,70 L568,140 Z", _BONE) + _p("M572,112 L576,44 L602,44 L604,112 Z", _BONE)
    body += _line(618, 96, 618, 52, color=_CUT)
    body += _lab(570, 160, "Visor", bold=True) + _lab(570, 174, "lingual half up")
    body += _lab(320, 200, "Autograft resorption: 28% at 6 months, 45% at 1 year, 78% at 2 years, 89% at 3-5 years")
    return _svg(640, 212, body, 640)


def _svg_sinus():
    body = _title("Sinus lift: lateral window (OMS Reference p646-p647)")
    body += _p("M60,60 L330,60 L340,170 Q300,196 250,188 Q190,176 130,190 Q80,196 56,170 Z", _BONE)
    body += _p("M110,86 Q200,66 290,88 L280,148 Q200,164 116,148 Z", "#ffffff", _CUT, 1.8)
    body += _p("M110,86 Q200,66 290,88", stroke=_CUT, dash=True)
    body += _lab(200, 122, "trap door window")
    body += _lab(200, 46, "superior cut: bur holes only (hinge)", color=_CUT)
    body += _line(130, 162, 260, 162, False, _INK)
    body += _lab(200, 178, "inferior cut 15-20 mm, 3 mm above sinus floor")
    body += _lab(70, 216, "anterior cut near canine fossa", "start")
    body += _lab(330, 216, "posterior cut at buttress", "end")
    body += _b(384, 60, 238, 34, ["Elevate schneiderian membrane"], _AMB, 9.5)
    body += _line(503, 94, 503, 108)
    body += _b(384, 108, 238, 34, ["Pack graft below the membrane"], _BLU, 9.5)
    body += _line(503, 142, 503, 156)
    body += _b(384, 156, 238, 40, ["Implant now (iliac block) or", "after 6-9 months"], _GRN, 9.5)
    return _svg(640, 230, body, 640)


def _svg_distraction():
    body = _title("Vertical alveolar distraction and ridge split (OMS Reference p649-p652)")
    body += _p("M20,150 L20,100 L90,100 L90,130 L190,130 L190,100 L260,100 L260,150 Z", _BONE)
    body += _p("M94,62 L186,62 L186,104 L94,104 Z", _BONE, _CUT)
    body += _line(140, 130, 140, 108, color=_CUT)
    body += _p("M112,70 L112,142 M168,70 L168,142", stroke=_INK, width=3)
    body += _lab(140, 54, "transport segment")
    body += _lab(140, 120, "new bone")
    body += _lab(140, 168, "keep crestal and lingual soft tissue attached")
    body += _b(14, 182, 80, 40, ["Latency", "5-7 days"], _SLT, 9)
    body += _line(94, 202, 104, 202)
    body += _b(104, 182, 80, 40, ["Rate", "1 mm/day"], _AMB, 9)
    body += _line(184, 202, 194, 202)
    body += _b(194, 182, 80, 40, ["Consolidate", "3-4 months"], _GRN, 9)
    body += _p("M380,190 L392,66 L424,66 L424,120 L436,140 L448,120 L448,66 L480,66 L492,190 Z", _BONE)
    body += _p("M430,50 L442,50 L440,128 L432,128 Z", "#cbd5e1")
    body += _lab(436, 44, "implant")
    body += _lab(436, 208, "crestal sagittal piezo cut, plates expanded elastically,")
    body += _lab(436, 221, "gap packed with bovine hydroxyapatite")
    return _svg(640, 232, body, 640)


def _svg_nerve():
    body = _title("Mental nerve transposition and IAN repositioning (OMS Reference p652-p653)")
    body += _p("M40,70 C160,58 300,60 380,74 L380,176 C300,196 140,196 40,166 Z", _BONE)
    body += _c(150, 92, 9, "#ffffff", _CUT)
    body += _p("M380,120 C300,124 200,128 150,94", stroke="#ca8a04", width=3, dash=True)
    body += _p("M380,120 C300,140 200,160 110,128 C90,112 70,104 56,104", stroke="#ca8a04", width=4)
    body += _p("M100,104 L176,104 L182,168 L104,164 Z", "none", _CUT, 1.4, True)
    body += _lab(152, 76, "mental foramen (old)")
    body += _lab(292, 162, "repositioned 8-10 mm down and back")
    body += _lab(210, 214, "buccal cortex window only; nerve secured with gelfoam")
    body += _b(410, 66, 214, 46, ["Lateralization", "window around nerve,", "incisive branch cut at 5 mm"], _AMB, 9)
    body += _b(410, 122, 214, 46, ["Fenestration", "window behind foramen,", "vessel loop and membrane"], _BLU, 9)
    return _svg(640, 228, body, 640)


def _add(tid, svg, cards, preset_title, types):
    """Register one topic: schematic, flashcards and a classification explorer."""
    PREPROS_SCHEMATICS[_P + tid] = svg
    PREPROS_FLASHCARDS[_P + tid] = _fc(cards)
    PREPROS_PRESETS[_P + tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


_add("definition_objectives_denture_base_examination", _svg_overview(),
     [("Define preprosthetic surgery.", "Reforming soft and hard tissues to remove biological hindrances to a comfortable stable prosthesis (OMS Reference [p621])."),
      ("Ideal ridge shape?", "Broad U-shaped with parallel cortices (OMS Reference [p623])."),
      ("Routine radiographs?", "Orthopantograph and lateral cephalogram (OMS Reference [p625])."),
      ("Basic procedures are done under?", "LA, day care (OMS Reference [p625]).")],
     "Preprosthetic Procedure Explorer",
     [("Ridge correction", "Basic", "Bony | Soft tissue", "Alveoloplasty, tori, tuberosity, frenum, epulis (p625)."),
      ("Ridge extension", "Vestibuloplasty", "Labial | Lingual", "Deepens the sulcus without adding bone (p637)."),
      ("Ridge augmentation", "Advanced", "Graft | Osteotomy | DO", "Restores lost height and width (p641).")])

_add("edentulous_bone_loss_resorption_patterns", _svg_mercier(),
     [("First-year bone loss versus later years?", "10 times greater (Tallgren) (OMS Reference [p622])."),
      ("Mandible to maxilla loss ratio?", "4 to 1 (OMS Reference [p622])."),
      ("Direction of mandibular resorption?", "Downward and outward (OMS Reference [p623])."),
      ("Mercier Type II?", "Knife-edged atrophic ridge (OMS Reference [p623]).")],
     "Mercier Ridge Types",
     [("Type I", "Minor", "Adequate height and width", "Wide crest accommodating recent extraction sites (p623)."),
      ("Type II", "Knife-edge", "Deficient", "Thin pointed ridge (p623)."),
      ("Type III", "Basal bone", "Concave posterior mandible", "Sharp maxillary ridge with flabby tissue (p623)."),
      ("Type IV", "Basal resorption", "Pencil thin", "Flat concave jaw (p623).")])

_add("alveolectomy_and_alveoloplasty", _svg_dean(),
     [("Define alveoloplasty.", "Surgical recontouring of the alveolar process (OMS Reference [p625])."),
      ("Which jaw suits Dean's technique?", "Maxilla, mainly anterior (OMS Reference [p626])."),
      ("Type of labial fracture?", "Greenstick (OMS Reference [p628])."),
      ("Obwegeser's modification?", "Both labial and palatal cortices repositioned (OMS Reference [p628]).")],
     "Alveoloplasty Explorer",
     [("Simple compression", "Primary", "Digital pressure", "Immediately after extraction (p626)."),
      ("Dean", "Intraseptal", "No flap", "Septa removed, labial cortex greensticked (p626)."),
      ("Obwegeser", "1966", "Both cortices", "For gross overjet (p628)."),
      ("Secondary", "After healing", "Flap raised", "Trims knife edges and spicules (p628).")])

_add("genial_tubercle_mylohyoid_ridge_and_tori", _svg_tori(),
     [("Palatal torus incidence?", "20% females, 10% males (OMS Reference [p630])."),
      ("Mandibular torus incidence?", "8%, bilateral in 80% (OMS Reference [p630])."),
      ("Why section a palatal torus?", "Nasal floor perforation risk (OMS Reference [p631])."),
      ("Duct at risk lingually?", "Submandibular (OMS Reference [p632]).")],
     "Bony Prominence Explorer",
     [("Palatal torus", "Midline", "GP and incisive blocks", "Sectioned, stented (p630-p632)."),
      ("Mandibular torus", "Lingual premolar", "Osteotome in groove", "Watch duct and floor of mouth (p632)."),
      ("Genial tubercle", "Genioglossus", "Crestal incision canine to canine", "No labial reflection (p628)."),
      ("Mylohyoid ridge", "Posterior lingual", "Pterygomandibular block", "Protect the lingual nerve (p628).")])

_add("tuberosity_reduction_and_soft_tissue_surgery", _svg_tuberosity(),
     [("Incision for tuberosity reduction?", "Crestal ellipse (OMS Reference [p633])."),
      ("Sinus perforation?", "Collagen matrix then suture (OMS Reference [p634])."),
      ("Cause of epulis fissurata?", "Overextended or ill-fitting denture (OMS Reference [p635])."),
      ("Organism in papillary hyperplasia?", "Candida (OMS Reference [p635]).")],
     "Soft Tissue Lesion Explorer",
     [("Flabby ridge", "Crest", "Tuberosity | Retromolar pad", "Fibrous hyperplastic tissue, unstable base (p634-p635)."),
      ("Denture hyperplasia", "Palate or sulcus", "Submucosal resection", "Stop the ill-fitting denture (p635)."),
      ("Epulis fissurata", "Vestibule", "Excision", "Sharp, cautery, cryo or laser (p635)."),
      ("Papillary hyperplasia", "Palate", "Antifungal first", "Supraperiosteal electrocautery excision (p635).")])

_add("frenectomy_labial_and_lingual", _svg_frenum(),
     [("Define frenal attachment.", "Fibrous band with a few muscle fibers under mucosa (OMS Reference [p635])."),
      ("Broad frenum, short vestibule?", "Z-plasty (OMS Reference [p636])."),
      ("Block for lingual frenectomy?", "Bilateral lingual nerve (OMS Reference [p636])."),
      ("Intraoperative risks?", "Superior lingual vessels, Wharton's duct (OMS Reference [p637]).")],
     "Frenectomy Explorer",
     [("Cross-diamond", "Labial or lingual", "Hemostat guided", "Ample tissue (p635-p636)."),
      ("Z-plasty", "Broad frenum", "Lengthens", "Also deepens vestibule (p636)."),
      ("V-Y", "Localized", "Lengthens", "Localized area (p636)."),
      ("Semilunar", "Premolar-molar", "Supraperiosteal", "Stent and secondary epithelialization (p636).")])

_add("vestibuloplasty_labial_buccal_techniques", _svg_vestibuloplasty(),
     [("Relapse after secondary epithelization?", "About 50% (OMS Reference [p637])."),
      ("Mouth mirror test is for?", "Adequacy of mucosa for submucosal vestibuloplasty (OMS Reference [p637])."),
      ("Bone height for lip switch?", "15 mm or more (OMS Reference [p639])."),
      ("Who added a skin graft to Clark's method?", "Obwegeser, 1959 (OMS Reference [p640]).")],
     "Vestibuloplasty Explorer",
     [("Submucosal", "1967", "Tunnel and stent", "Needs good bone and mucosa (p637-p638)."),
      ("Kazanjian", "1924", "Raw lip", "Oldest; lip scarring (p639)."),
      ("Godwin", "1947", "Longer lip flap", "Periosteum incised and sutured (p639-p640)."),
      ("Clark", "Lip based", "Raw periosteum", "Better success (p640)."),
      ("Pocket inlay", "Maxilla", "Skin graft on flanges", "Wired for one week (p638).")])

_add("lingual_vestibuloplasty_floor_of_mouth_lowering", _svg_lingual(),
     [("Lingual problem muscles?", "Mylohyoid and genioglossus (OMS Reference [p640])."),
      ("Trauner's plane?", "Supraperiosteal (OMS Reference [p640])."),
      ("Caldwell reduces?", "Mylohyoid ridge and genial tubercle (OMS Reference [p640])."),
      ("Obwegeser combines?", "Buccal and lingual vestibuloplasty (OMS Reference [p641]).")],
     "Lingual Deepening Explorer",
     [("Trauner", "Posterior", "Supraperiosteal", "Mylohyoid detached and lowered (p640)."),
      ("Caldwell", "Molar to molar", "Mucoperiosteal", "Bone reduced, tubing (p640-p641)."),
      ("Obwegeser", "Whole ridge", "Flaps tied below mandible", "Skin graft and wired stent (p641).")])

_add("ridge_augmentation_mandibular_and_maxillary", _svg_augmentation(),
     [("Superior border graft height limit?", "Under 10 mm (OMS Reference [p641])."),
      ("Inferior border graft gain?", "11 to 17 mm, 5% resorption (OMS Reference [p643])."),
      ("Visor osteotomy by?", "Harle 1975 (OMS Reference [p644])."),
      ("Autograft resorption at 1 year?", "45% (OMS Reference [p648]).")],
     "Augmentation Explorer",
     [("Superior border", "Davis 1970", "Two ribs", "Kerfed rib wired on top (p641-p642)."),
      ("Inferior border", "Marx and Saunders", "Cadaver tray plus iliac graft", "Extraoral approach (p642-p643)."),
      ("Sandwich", "Danielson and Nemarich", "Horizontal osteotomy", "Anterior mandible (p643)."),
      ("Onlay", "Width", "HA or block graft", "Perforate cortex, use membrane (p643-p644)."),
      ("Modified visor", "1977", "Vertical and horizontal cuts", "80% height at 3-5 years (p644-p646).")])

_add("sinus_lift_orthognathic_augmentation_pmso", _svg_sinus(),
     [("Membrane lifted in sinus lift?", "Schneiderian (OMS Reference [p647])."),
      ("Inferior cut level?", "3 mm above the sinus floor (OMS Reference [p646])."),
      ("Delay before implants?", "6 to 9 months (OMS Reference [p647])."),
      ("PMSO cut height?", "5 mm above apices (OMS Reference [p648]).")],
     "Posterior Maxilla Explorer",
     [("Sinus lift", "Implants", "Trap door window", "Graft under the membrane (p646-p647)."),
      ("Le Fort I with grafts", "Atrophy", "Interposition", "Implants may be placed at once (p648)."),
      ("PMSO", "Clearance", "Miniplates", "Superior repositioning of the segment (p648-p649).")])

_add("distraction_osteogenesis_and_ridge_split", _svg_distraction(),
     [("Latency of alveolar DO?", "5 to 7 days (OMS Reference [p650])."),
      ("Rate?", "1 mm/day (OMS Reference [p650])."),
      ("Consolidation?", "3 to 4 months (OMS Reference [p650])."),
      ("Ridge split instrument?", "Piezoelectric saw (OMS Reference [p652]).")],
     "Ridge Gain Explorer",
     [("Vertical DO", "Height", "1 mm/day", "Transport segment on distractor (p649-p650)."),
      ("Horizontal DO", "Interarch", "After Le Fort I", "For Class III ridge relation (p650)."),
      ("Ridge split", "Width", "Same stage implant", "Elastic expansion of cortices (p651-p652).")])

_add("mental_nerve_and_inferior_alveolar_nerve_repositioning", _svg_nerve(),
     [("Normal mental foramen position?", "1.5 cm from crest, 3 cm from midline (OMS Reference [p652])."),
      ("Displacement of the nerve?", "8 to 10 mm down and distally (OMS Reference [p653])."),
      ("First IAN repositioning?", "Jensen and Nock 1987 (OMS Reference [p653])."),
      ("Neurosensory change rate?", "80% (Rosenquist) (OMS Reference [p654]).")],
     "Nerve Repositioning Explorer",
     [("Mental transposition", "Pain relief", "Buccal window", "Nerve moved down and back (p652-p653)."),
      ("Lateralization", "Implants", "Incisive branch cut", "Bicortical fixation (p653)."),
      ("Fenestration", "Implants", "Vessel loop", "Membrane over implants (p653).")])

PREPROS_COMPARISONS.extend([
    {"id": "comp_alveolectomy_vs_alveoloplasty", "title": "Alveolectomy versus Alveoloplasty",
     "table": [["Meaning", "Removal or trimming of the alveolar process", "Surgical recontouring of the alveolar process"],
               ["Aim", "Remove sharp margins", "Best contour for denture support with maximum preservation"]]},
    {"id": "comp_palatal_vs_mandibular_torus", "title": "Palatal versus Mandibular Torus",
     "table": [["Incidence", "20% female, 10% male", "8%, equal sexes"], ["Removal", "Sectioned", "Cleaved with osteotome"],
               ["Main risk", "Oronasal fistula", "Floor of mouth hemorrhage"]]},
    {"id": "comp_kazanjian_vs_clark", "title": "Kazanjian versus Clark Vestibuloplasty",
     "table": [["Raw surface", "Lip", "Periosteum on bone"], ["Result", "Poor long term", "Better success"]]},
])

PREPROS_CHEAT_KEY_POINTS.extend([
    "Preprosthetic surgery (Ch 36): correct, extend or augment the ridge; EBL up to 1 mm/year, mandible 4 times maxilla; Dean's intraseptal alveoloplasty needs no flap; lip switch needs 15 mm bone; superior border graft under 10 mm, inferior under 5-8 mm; alveolar distraction 5-7 days latency, 1 mm/day, 3-4 months consolidation (OMS Reference, p621-p654).",
])

PREPROS_CHEAT_SECTIONS["ch36"] = {
    "title": "Preprosthetic Surgery (Ch 36): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Edentulous bone loss | Up to **1 mm/year**; first year **10 times** later years; mandible **4 times** maxilla `[p622]` |
| Ridge classification | **Mercier (1995)** Types I to IV `[p623]` |
| Alveoloplasty in severe periodontitis | **4 to 6 weeks** after extractions `[p626]` |
| Dean's alveoloplasty | Maxilla; no flap; greenstick labial cortex `[p626-p628]` |
| Tori incidence | Palatal **20% F, 10% M**; mandibular **8%**, bilateral **80%** `[p630]` |
| Relapse, secondary epithelization | About **50%** `[p637]` |
| Submucosal vestibuloplasty | MacIntosh and Obwegeser **1967** `[p637]` |
| Lip switch bone height | **15 mm** or more; Kazanjian **1924**, Godwin **1947** `[p639]` |
| Superior border graft | Height under **10 mm**; ribs **5th to 9th** `[p641]` |
| Inferior border graft | Under **5-8 mm**; gain **11-17 mm**, **5%** resorption `[p642-p643]` |
| Autograft resorption | **28%** 6 months, **45%** 1 year, **78%** 2 years, **89%** 3-5 years `[p648]` |
| Sinus lift | Cut **15-20 mm**, **3 mm** above floor; wait **6-9 months** `[p646-p647]` |
| PMSO | **5 mm** above apices `[p648]` |
| Distraction | Latency **5-7 days**, **1 mm/day**, consolidation **3-4 months** `[p650]` |
| Mental nerve | Foramen **1.5 cm** from crest; move **8-10 mm** `[p652-p653]` |""",
}
