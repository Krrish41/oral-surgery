# -*- coding: utf-8 -*-
"""
Support data for Section 16 (Implantology): original inline SVG schematics,
flashcards, classification presets, comparison pairs and cheat-sheet rows.
Imported by diagrams_data.py, interactive_data.py and cheat_sheet.py.
No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _fc, _flow
from content.onc_extras import _title, _p, _lab, _lead

IMPL_SCHEMATICS = {}
IMPL_FLASHCARDS = {}
IMPL_PRESETS = {}
IMPL_COMPARISONS = []
IMPL_CHEAT_KEY_POINTS = []
IMPL_CHEAT_SECTIONS = {}

_BONE = "#f5e6c8"
_BONE_E = "#92400e"
_GUM = "#fecdd3"
_TI = "#cbd5e1"
_TI_E = "#475569"


def _add(tid, svg, cards, preset_title, types):
    IMPL_SCHEMATICS[tid] = svg
    IMPL_FLASHCARDS[tid] = _fc(cards)
    IMPL_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


def _rect(x, y, w, h, fill, stroke=_TI_E, rx=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'


def _fixture(x, y, h=90, w=26):
    """Threaded root form implant, top centre at (x, y)."""
    out = _p(f"M{x - w / 2} {y} L{x + w / 2} {y} L{x + w / 2 - 4} {y + h - 10} Q{x} {y + h + 6} {x - w / 2 + 4} {y + h - 10} Z", _TI, _TI_E, 1.6)
    for i in range(1, int(h / 12)):
        out += _p(f"M{x - w / 2 - 3} {y + i * 12} L{x + w / 2 + 3} {y + i * 12 - 5}", stroke=_TI_E, width=1.4)
    return out


def _svg_interface():
    body = _title("Natural tooth and implant interface (OMS Reference p1020)")
    for x in (40, 370):
        body += _rect(x, 140, 230, 100, _BONE, _BONE_E, 6)
        body += _rect(x, 100, 230, 40, _GUM, "#9f1239", 6)
    body += _p("M135 50 Q155 35 175 50 L172 120 L164 220 Q155 235 146 220 L138 120 Z", "#ffffff", "#64748b", 2)
    for i in range(6):
        y = 150 + i * 12
        body += _p(f"M112 {y} L140 {y - 4} M198 {y} L170 {y - 4}", stroke="#2563eb", width=1.3)
    for i in range(4):
        body += _p(f"M106 {108 + i * 8} L138 {112 + i * 6} M204 {108 + i * 8} L172 {112 + i * 6}", stroke="#2563eb", width=1.3)
    body += _rect(468, 50, 34, 58, "#ffffff")
    body += _rect(474, 108, 22, 32, _TI)
    body += _fixture(485, 140, 88, 30)
    for dx in (-30, -22, 22, 30):
        body += _p(f"M{485 + dx} 104 L{485 + dx} 138", stroke="#2563eb", width=1.3)
    body += _lab(155, 258, "Tooth: ligament fibres cross-hatched, cementum to bone", "middle", bold=True)
    body += _lab(485, 258, "Implant: fibres parallel, bone touches titanium", "middle", bold=True)
    return _svg(640, 270, body)


def _svg_types():
    body = _title("Classification by placement (OMS Reference p1021-p1022)")
    for i, name in enumerate(("Epiosteal (subperiosteal)", "Endosteal", "Transosteal")):
        x = 30 + i * 205
        body += _p(f"M{x + 35} 90 Q{x + 80} 65 {x + 125} 90 Q{x + 140} 170 {x + 115} 200 Q{x + 80} 215 {x + 45} 200 Q{x + 20} 170 {x + 35} 90 Z", _BONE, _BONE_E, 2)
        if i == 0:
            body += _p(f"M{x + 25} 130 Q{x + 30} 72 {x + 80} 68 Q{x + 132} 72 {x + 136} 130", stroke=_TI_E, width=7)
            body += _rect(x + 74, 40, 12, 28, _TI)
        elif i == 1:
            body += _fixture(x + 80, 77, 90, 24) + _rect(x + 74, 45, 12, 32, _TI)
        else:
            body += _rect(x + 73, 45, 14, 180, _TI) + _rect(x + 45, 212, 70, 10, _TI)
        body += _lab(x + 80, 244, name, "middle", bold=True)
    body += _lab(14, 266, "Epiosteal rests on bone; endosteal cuts one cortex into basal bone; transosteal passes through both.")
    return _svg(640, 278, body)


def _svg_density():
    body = _title("Misch bone density D1 to D4 (OMS Reference p1024)")
    rows = (("D1", "oak", 4, "anterior mandible"), ("D2", "white pine", 14, "mandible, anterior maxilla"),
            ("D3", "balsa", 30, "maxilla, posterior mandible"), ("D4", "styrofoam", 52, "posterior maxilla"))
    for i, (d, wood, n, site) in enumerate(rows):
        x = 20 + i * 155
        wall = (18, 11, 5, 1.5)[i]
        body += f'<rect x="{x}" y="40" width="135" height="140" rx="30" fill="{_BONE}" stroke="{_BONE_E}" stroke-width="{wall}"/>'
        step = (24, 24, 17, 14)[i]
        r = (2.5, 4.5, 4.0, 4.6)[i]
        for yy in range(66, 162, step):
            for xx in range(x + 24, x + 118, step):
                body += f'<circle cx="{xx}" cy="{yy}" r="{r}" fill="#ffffff" stroke="{_BONE_E}" stroke-width="0.6"/>'
        body += _lab(x + 67, 200, f"{d}: {wood}", "middle", "#0f172a", 11, True)
        body += _lab(x + 67, 216, site, "middle")
    return _svg(640, 228, body)


def _svg_neck():
    body = _title("Surface design: rough body, polished neck (OMS Reference p1026)")
    body += _rect(170, 150, 300, 110, _BONE, _BONE_E, 8) + _rect(170, 108, 300, 42, _GUM, "#9f1239", 8)
    body += _fixture(320, 150, 100, 40) + _rect(304, 108, 32, 42, "#f8fafc")
    body += _rect(308, 50, 24, 58, _TI)
    body += _lead(336, 128, 490, 112) + _lab(494, 115, "polished neck in gingiva", bold=True)
    body += _lead(338, 190, 490, 190) + _lab(494, 193, "rough or coated body", bold=True)
    body += _lab(20, 190, "plasma spray") + _lab(20, 206, "sand blast, etch") + _lab(20, 222, "laser roughening") + _lab(20, 238, "HA coating")
    body += _lab(20, 80, "Ti oxide layer 5-20 um", bold=True)
    return _svg(640, 270, body)


def _svg_parts():
    body = _title("Parts of an implant system (OMS Reference p1027-p1028)")
    body += _p("M180 40 Q200 25 225 34 Q250 25 270 40 L258 85 L192 85 Z", "#ffffff", "#64748b", 2)
    body += _rect(220, 92, 10, 30, "#94a3b8")
    body += _p("M207 128 L243 128 L235 165 L215 165 Z", _TI)
    body += _fixture(225, 175, 100, 40)
    for y, s in ((55, "crown (prosthesis)"), (107, "abutment or retaining screw"), (146, "abutment"), (220, "implant body (fixture)")):
        body += _lead(275, y, 330, y) + _lab(336, y + 3, s, bold=True)
    body += _rect(60, 128, 30, 14, "#94a3b8") + _rect(68, 142, 14, 18, "#94a3b8")
    body += _lab(75, 120, "cover screw (stage 1)", "middle")
    body += _p("M52 210 Q75 190 98 210 L98 226 L52 226 Z", _TI) + _rect(68, 226, 14, 22, "#94a3b8")
    body += _lab(75, 186, "healing abutment (stage 2)", "middle")
    body += _lab(490, 146, "fixed: 15 and 25 degrees")
    return _svg(640, 288, body)


def _svg_spacing():
    body = _title("Spacing and access (OMS Reference p1029)")
    body += _rect(60, 130, 520, 80, _BONE, _BONE_E, 8)
    for x in (120, 420):
        body += _p(f"M{x} 70 Q{x + 45} 55 {x + 90} 70 L{x + 80} 130 L{x + 62} 195 L{x + 45} 140 L{x + 28} 195 L{x + 10} 130 Z", "#ffffff", "#64748b", 2)
    body += _fixture(315, 130, 70, 46)
    body += _p("M210 112 L292 112 M338 112 L420 112", stroke="#b91c1c", width=1.6, dash=True)
    body += _lab(251, 104, "2 mm", "middle", "#b91c1c", 11, True) + _lab(379, 104, "2 mm", "middle", "#b91c1c", 11, True)
    body += _lab(320, 232, "connector plus handpiece needs 4 cm of access", "middle", bold=True)
    return _svg(640, 244, body)


def _svg_order():
    return _flow("Basic treatment order (OMS Reference p1031)", [("1-2", "examination; diagnostic set up and CBCT"), ("3-4", "consent; extractions, perio, endo"), ("5-6", "provisional; surgical guide"), ("7", "surgical placement"), ("8", "time for osseointegration"), ("9-10", "prosthodontics; maintenance")])


def _svg_drills():
    body = _title("Drill sequence and limits (OMS Reference p1033, p1036)")
    body += _rect(30, 130, 580, 100, _BONE, _BONE_E, 8)
    for i, (w, name) in enumerate(((6, "round drill"), (10, "pilot"), (18, "wider"), (28, "final"))):
        x = 90 + i * 130
        depth = 30 if i == 0 else 160
        body += _rect(x - w / 2, 55, w, 55 if i == 0 else 60, _TI)
        if i == 0:
            body += f'<circle cx="{x}" cy="116" r="9" fill="{_TI}" stroke="{_TI_E}"/>'
            body += _p(f"M{x - 9} 130 Q{x} {130 + depth - 12} {x + 9} 130 Z", "#ffffff", _BONE_E)
        else:
            body += _p(f"M{x - w / 2} 115 L{x} 126 L{x + w / 2} 115 Z", _TI)
            body += _rect(x - w / 2, 130, w, 70, "#ffffff", _BONE_E, 2)
        body += _lab(x, 46, name, "middle", bold=True)
    body += _lab(14, 250, "Saline cooling. Above 47 degrees for 1 minute kills bone. Torque at least 45 Ncm.", bold=True)
    body += _lab(14, 265, "Speed: below 800 rpm (p1036) or 1,500-2,000 rpm (p1033).")
    return _svg(640, 276, body)


def _svg_incisions():
    body = _title("Flap incisions, occlusal view of the ridge (OMS Reference p1035)")

    def ridge(x, y, label):
        out = _rect(x, y, 180, 70, _GUM, "#9f1239", 18)
        for tx in (x + 10, x + 130):
            out += _rect(tx, y + 14, 40, 42, "#ffffff", "#64748b", 12)
        return out + _lab(x + 90, y + 88, label, "middle", bold=True)

    def cut(d):
        return _p(d, stroke="#b91c1c", width=2.6)

    body += ridge(30, 34, "Midcrestal") + cut("M80 69 L160 69")
    body += cut("M80 69 L74 40 M80 69 L74 98 M160 69 L166 40 M160 69 L166 98")
    body += ridge(230, 34, "Punch") + '<circle cx="320" cy="69" r="18" fill="none" stroke="#b91c1c" stroke-width="2.6"/>'
    body += ridge(430, 34, "Half punch") + cut("M480 62 L560 62") + cut("M502 62 Q520 98 538 62")
    body += ridge(30, 140, "Mesial papilla spared") + cut("M92 140 L98 175 L160 175")
    body += ridge(230, 140, "Distal papilla spared") + cut("M280 175 L342 175 L348 140")
    body += ridge(430, 140, "Double papilla spared") + cut("M492 140 L498 192 L542 192 L548 140")
    body += _lab(14, 248, "Schematic, buccal at the top, mesial at the left. Papilla: reflect at 7 mm or less, spare at 8 mm or more.")
    return _svg(640, 260, body)


def _svg_stages():
    body = _title("Two stage protocol (OMS Reference p1038)")
    labels = ("1. Cover screw, sutured", "2. Healing cap (3 or 6 months)", "3. Impression post", "4. Abutment and crown")
    for i, s in enumerate(labels):
        x = 85 + i * 157
        body += _rect(x - 68, 150, 136, 80, _BONE, _BONE_E, 6)
        body += _fixture(x, 150, 62, 26)
        if i == 0:
            body += _rect(x - 68, 132, 136, 18, _GUM, "#9f1239", 4) + _rect(x - 12, 143, 24, 7, "#94a3b8")
        else:
            body += _rect(x - 68, 118, 52, 32, _GUM, "#9f1239", 4) + _rect(x + 16, 118, 52, 32, _GUM, "#9f1239", 4)
            if i == 1:
                body += _p(f"M{x - 15} 112 Q{x} 100 {x + 15} 112 L{x + 13} 150 L{x - 13} 150 Z", _TI)
            elif i == 2:
                body += _rect(x - 8, 70, 16, 80, _TI) + _rect(x - 14, 82, 28, 8, _TI)
            else:
                body += _rect(x - 9, 105, 18, 45, _TI) + _p(f"M{x - 28} 70 Q{x} 52 {x + 28} 70 L{x + 14} 118 L{x - 14} 118 Z", "#ffffff", "#64748b", 2)
        body += _lab(x, 248, s, "middle", bold=True)
    return _svg(640, 260, body)


def _svg_nerve():
    body = _title("Protecting the mental nerve (OMS Reference p1043)")
    body += _rect(40, 60, 560, 160, _BONE, _BONE_E, 16).replace("<rect ", '<rect data-keep="" ', 1)
    body += _p("M600 180 Q440 195 300 170 Q240 160 230 130 Q232 108 258 108 Q268 85 262 60", stroke="#ca8a04", width=7)
    body += _fixture(150, 62, 110, 32) + _fixture(420, 62, 80, 32)
    body += _p("M420 142 L420 180", stroke="#b91c1c", width=2, dash=True)
    body += _lab(428, 160, "measured safety height", color="#b91c1c", bold=True)
    body += _lab(245, 236, "anterior loop before the mental foramen", "middle", bold=True) + _lead(240, 225, 235, 140)
    body += _lab(470, 210, "inferior alveolar nerve", bold=True)
    body += _lab(14, 262, "Infiltration not block; no relieving or crestal incision over the foramen; CT planning.")
    return _svg(640, 272, body)


def _svg_defects():
    body = _title("Spiekermann peri-implant bone defects (OMS Reference p1044)")
    paths = ("M30 100 L60 100 L60 130 L140 130 L140 100 L170 100 L170 220 L30 220 Z",
             "M30 100 L55 100 Q62 165 100 168 Q138 165 145 100 L170 100 L170 220 L30 220 Z",
             "M30 100 L45 100 L92 190 L108 190 L155 100 L170 100 L170 220 L30 220 Z")
    for i, (d, name) in enumerate(zip(paths, ("I: horizontal", "II: bowl shaped", "III: funnel shaped"))):
        dx = i * 215
        body += f'<g transform="translate({dx},0)">' + _p(d, _BONE, _BONE_E, 2) + _fixture(100, 90, 100, 30) + _rect(92, 50, 16, 40, _TI) + "</g>"
        body += _lab(100 + dx, 244, name, "middle", "#0f172a", 11, True)
    return _svg(640, 256, body)


def _setup():
    _add("impl_ch49_osseointegration", _svg_interface(),
         [("Who coined the term?", "Branemark"), ("First screw implant?", "1965"), ("Excess micromotion?", "Fibrous encapsulation"), ("Weiss theory?", "Fibro-osseous")],
         "Interface theories",
         [("Osseointegration", "Branemark", "Direct bone contact", "No early loading."),
          ("Fibro-osseous", "Weiss", "Ligament with collagen", "Early loading.")])
    _add("impl_ch49_classification", _svg_types(),
         [("Rests on bone?", "Epiosteal"), ("Through both cortices?", "Transosteal"), ("Division B width?", "2.5-5 mm"), ("Based on?", "Kennedy-Applegate")],
         "By placement",
         [("Epiosteal", "on bone", "Subperiosteal", "Rests on bone."),
          ("Endosteal", "in bone", "Root or blade form", "One cortex."),
          ("Transosteal", "through", "Both cortices", "Whole thickness.")])
    _add("impl_ch49_density", _svg_density(),
         [("D1 analogue?", "Oak"), ("D4 site?", "Posterior maxilla"), ("FP2?", "Crown and part of root"), ("Delayed loading wait?", "6 months")],
         "Bone density",
         [("D1", "oak", "Dense cortical", "Anterior mandible."),
          ("D2", "pine", "Porous cortical, coarse trabecular", "Mandible, anterior maxilla."),
          ("D3", "balsa", "Thin cortex, fine trabecular", "Maxilla."),
          ("D4", "styrofoam", "Fine trabecular", "Posterior maxilla.")])
    _add("impl_ch49_materials", _svg_neck(),
         [("Pure titanium?", "cpTi"), ("HA formula?", "Ca10(PO4)6(OH)2"), ("Neck finish?", "Polished"), ("Stainless steel iron?", "70%")],
         "Material groups",
         [("Metals", "alloys", "Titanium, Co-Cr, steel", "Strength."),
          ("Inert ceramics", "oxides", "Alumina, zirconia", "Inert."),
          ("Bioactive ceramics", "active", "HA, TCP, bioglass", "Bond or resorb."),
          ("Polymers", "organic", "PMMA, PTFE", "Few uses.")])
    _add("impl_ch49_parts", _svg_parts(),
         [("Fixture?", "Part in bone"), ("Cover screw?", "Seals at stage 1"), ("Healing abutment length?", "2-10 mm"), ("Analog?", "Implant replica in cast")],
         "Components",
         [("Fixture", "bone", "Implant body", "Integrates."),
          ("Abutment", "gum", "Transmucosal", "Holds restoration."),
          ("Impression post", "transfer", "To the cast", "Records position."),
          ("Analog", "laboratory", "Replica", "In the model.")])
    _add("impl_ch49_selection", _svg_spacing(),
         [("Tooth to implant?", "2 mm"), ("Access?", "4 cm"), ("Bisphosphonates?", "Absolute contraindication"), ("Smoking?", "Relative")],
         "Suitability",
         [("Indicated", "yes", "Denture intolerance", "Better function."),
          ("Relative", "caution", "Smoking, bruxism, controlled diabetes", "Correct first."),
          ("Absolute", "no", "Irradiation, bisphosphonates", "Avoid.")])
    _add("impl_ch49_imaging", _svg_order(),
         [("CBCT images?", "Up to 600"), ("Template marker?", "Barium sulfate or gutta percha"), ("Periapical limit?", "Density"), ("Panoramic shows?", "Vertical height")],
         "Films",
         [("Periapical", "local", "Single tooth", "Limited density."),
          ("Cephalogram", "anterior", "Geometry", "Vertical dimension."),
          ("Panoramic", "survey", "Height", "Landmarks."),
          ("CT or CBCT", "3D", "Width, density", "Planning software.")])
    _add("impl_ch49_principles", _svg_drills(),
         [("Critical temperature?", "47 degrees, 1 minute"), ("Torque?", "45 Ncm"), ("Coolant?", "Sterile saline"), ("Micromovement limit?", "100 micrometres")],
         "Stability tests",
         [("Torque", "insertion", "45 Ncm minimum", "At placement."),
          ("Periotest", "mobility", "Electronic", "Repeatable."),
          ("RFA", "vibration", "Resonance frequency", "Newest.")])
    _add("impl_ch49_flaps", _svg_incisions(),
         [("Usual incision?", "Midcrestal"), ("Papilla at 7 mm?", "Reflect"), ("Punch needs?", "2-3 mm keratinized"), ("Artery at risk?", "Sublingual branch")],
         "Flap designs",
         [("Punch", "flapless", "Good tissue", "Guide improves accuracy."),
          ("Half punch", "partial", "Deficient buccal", "One stage."),
          ("Midcrestal", "full flap", "Common", "Allows grafting."),
          ("Papilla preserving", "aesthetic", "Mesial, distal, double", "Keeps papilla.")])
    _add("impl_ch49_placement", _svg_stages(),
         [("Stage two mandible?", "3 months"), ("Maxilla?", "6 months"), ("Over drill?", "1 mm"), ("Sutures out?", "5-7 days")],
         "Stages",
         [("First", "insertion", "Cover screw", "Buried."),
          ("Second", "uncovering", "Healing cap", "Gingival cuff."),
          ("Prosthetic", "impression", "Post and analog", "Crown.")])
    _add("impl_ch49_complications", _svg_nerve(),
         [("Lip numbness nerve?", "Inferior alveolar or mental"), ("Deep site heat?", "Over 13 mm"), ("Exposed cover screw?", "Chlorhexidine"), ("Anesthesia near canal?", "Infiltration")],
         "Timing",
         [("Preoperative", "planning", "Space, width, opening", "Assess."),
          ("Intraoperative", "surgery", "Angulation, nerve, sinus", "Guide."),
          ("Postoperative", "healing", "Pain, exposure, mobility", "Review.")])
    _add("impl_ch49_periimplantitis", _svg_defects(),
         [("Class I?", "Horizontal"), ("Class III?", "Funnel"), ("Recall?", "4 months"), ("Explant when?", "Mobile with bone loss")],
         "Management",
         [("Nonsurgical", "first", "Cleaning, local drugs, laser", "Titanium curettes."),
          ("Resective", "surgical", "Polish and reposition", "Arkansas stone."),
          ("Regenerative", "experimental", "GBR and graft", "Membrane."),
          ("Explantation", "last", "Mobility, resistance", "Remove.")])


_setup()

IMPL_CHEAT_KEY_POINTS.append(
    "Implants (Ch 49): 47 degrees for 1 minute kills bone; torque 45 Ncm; second stage 3 months mandible, "
    "6 months maxilla (OMS Reference, p1019-p1045).")

IMPL_CHEAT_SECTIONS["ch49"] = {
    "title": "Dental Implants (Ch 49): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Thermal injury | Above **47 degrees** for over **1 minute** `[p1033]` |
| Insertion torque | **45 Ncm** minimum `[p1033]` |
| Micromovement | About **100 micrometres** `[p1033]` |
| Spacing | **2 mm** to adjacent teeth; **4 cm** access `[p1029]` |
| Misch density | D1 oak, D2 white pine, D3 balsa, D4 styrofoam `[p1024]` |
| Second stage | **3 months** mandible, **6 months** maxilla `[p1038]` |
| Spiekermann | I horizontal, II bowl, III funnel `[p1044]` |
| Recall | Every **4 months**; films **12-18 months** `[p1045]` |""",
}

IMPL_COMPARISONS.extend([
    {"id": "comp_impl_branemark_vs_weiss", "title": "Branemark versus Weiss Integration",
     "table": [["Interface", "Direct bone contact", "Ligament with collagen"], ["Loading", "Delayed", "Early"]]},
    {"id": "comp_impl_delayed_vs_immediate", "title": "Delayed versus Immediate Loading",
     "table": [["Prosthesis", "After second stage", "Same session"], ["Wait", "6 months", "None"]]},
])
