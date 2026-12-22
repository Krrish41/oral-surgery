# -*- coding: utf-8 -*-
"""
Support data for Section 14 (Facial Neuropathology): original inline SVG schematics,
flashcards, classification presets, comparison pairs and cheat-sheet rows.
Imported by diagrams_data.py, interactive_data.py and cheat_sheet.py.
No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _t, _b, _line, _fc, _flow, _AMB, _RED, _BLU, _GRN, _SLT

NEURO_SCHEMATICS = {}
NEURO_FLASHCARDS = {}
NEURO_PRESETS = {}
NEURO_COMPARISONS = []
NEURO_CHEAT_KEY_POINTS = []
NEURO_CHEAT_SECTIONS = {}

_INK = "#475569"
_NRV = "#d9a520"
_SKIN = "#fde6d2"
_CUT = "#b91c1c"


def _title(s):
    return _t(14, 18, s, 11, "#0f172a", weight="bold")


def _p(d, fill="none", stroke=_INK, width=1.6, dash=False):
    extra = ' stroke-dasharray="5,3"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{extra}/>'


def _lab(x, y, s, anchor="start", color="#334155", size=9, bold=False):
    return _t(x, y, s, size, color, anchor, "bold" if bold else "normal")


def _lead(x1, y1, x2, y2):
    return _line(x1, y1, x2, y2, arrow=False, color="#64748b")


def _dot(x, y, r=5, fill=_CUT):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'


def _face(x, y):
    """Front view of a face, about 180 wide and 220 high, top-left at (x, y)."""
    out = _p(f"M{x + 90} {y} Q{x + 182} {y + 5} {x + 172} {y + 100} Q{x + 165} {y + 195} {x + 90} {y + 220} "
             f"Q{x + 15} {y + 195} {x + 8} {y + 100} Q{x - 2} {y + 5} {x + 90} {y} Z", _SKIN)
    for cx in (55, 125):
        out += _p(f"M{x + cx - 18} {y + 82} Q{x + cx} {y + 70} {x + cx + 18} {y + 82} Q{x + cx} {y + 94} {x + cx - 18} {y + 82} Z", "#ffffff")
        out += _dot(x + cx, y + 82, 5, "#334155")
        out += _p(f"M{x + cx - 22} {y + 64} Q{x + cx} {y + 54} {x + cx + 22} {y + 64}")
    out += _p(f"M{x + 90} {y + 86} L{x + 80} {y + 132} Q{x + 90} {y + 140} {x + 100} {y + 132}")
    out += _p(f"M{x + 62} {y + 165} Q{x + 90} {y + 152} {x + 118} {y + 165} Q{x + 90} {y + 182} {x + 62} {y + 165} Z", "#fecaca")
    return out


def _add(tid, svg, cards, preset_title, types):
    """Register one topic: schematic, flashcards and a classification explorer."""
    NEURO_SCHEMATICS[tid] = svg
    NEURO_FLASHCARDS[tid] = _fc(cards)
    NEURO_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


# ================================================================ Chapter 44
def _svg_root():
    body = _title("Root entry zone compression (OMS Reference p943-p944)")
    body += _p("M70 50 Q180 40 180 130 Q180 230 80 240 Z", "#e2e8f0")
    body += _lab(112, 140, "pons", "middle", "#0f172a", 11, True)
    body += _p("M178 135 L360 135", stroke=_NRV, width=16)
    body += _p("M205 70 Q250 110 225 140 Q205 170 240 200", stroke=_CUT, width=8)
    body += _p("M355 135 Q395 90 425 135 Q395 185 355 135 Z", "#fef3c7", "#b45309")
    body += _p("M420 120 Q500 70 580 62", stroke=_NRV, width=7)
    body += _p("M425 137 L582 137", stroke=_NRV, width=7)
    body += _p("M420 152 Q500 200 580 218", stroke=_NRV, width=7)
    body += _lab(588, 66, "V1") + _lab(588, 141, "V2") + _lab(588, 222, "V3")
    body += _lead(228, 85, 300, 55) + _lab(304, 56, "superior cerebellar artery loop", bold=True)
    body += _lead(212, 143, 275, 225) + _lab(280, 232, "root entry zone")
    body += _lead(392, 162, 415, 205) + _lab(418, 215, "ganglion in", "middle") + _lab(418, 227, "Meckel's cave", "middle")
    body += _lab(14, 262, "Also: aneurysm, tumour, AV malformation, venous loop, multiple sclerosis plaque.")
    return _svg(640, 274, body)


def _svg_trigger():
    body = _title("Trigger zones by division (OMS Reference p945)")
    body += _face(230, 35)
    body += _dot(285, 98) + _lead(285, 98, 190, 80) + _lab(186, 80, "V1: supraorbital ridge", "end", bold=True)
    body += _dot(306, 168) + _lead(306, 168, 190, 150) + _lab(186, 150, "V2: ala nasi, upper lip,", "end", bold=True) + _lab(186, 162, "cheek, upper gums", "end")
    body += _dot(302, 209) + _lead(302, 209, 190, 222) + _lab(186, 222, "V3: lower lip, teeth,", "end", bold=True) + _lab(186, 234, "lower gums (commonest)", "end")
    body += _p("M236 104 Q320 122 404 104", dash=True) + _p("M262 188 Q320 204 378 188", dash=True)
    body += _lab(450, 100, "Female 58%") + _lab(450, 116, "Right side 60%") + _lab(450, 132, "5th or 6th decade")
    body += _lab(450, 148, "4 per 100,000") + _lab(450, 164, "No attacks in sleep")
    return _svg(640, 265, body)


def _svg_hartel():
    body = _title("Hartel's three points (OMS Reference p954-p955)")
    body += _p("M170 60 Q300 20 390 80 Q440 140 400 225 L330 260 Q260 265 215 235 Q185 215 195 185 L170 170 L195 150 Q165 100 170 60 Z", _SKIN)
    body += _p("M215 112 Q232 100 250 112 Q232 122 215 112 Z", "#ffffff")
    body += _p("M200 195 Q220 190 238 196")
    body += _p("M352 130 Q382 130 380 165 Q365 190 350 165 Z", "#f8d0b8")
    body += _p("M256 40 L256 262", stroke="#0369a1", dash=True)
    body += _dot(256, 112) + _dot(256, 198) + _dot(330, 140)
    body += _line(256, 198, 330, 140, arrow=False, color=_CUT)
    body += _lead(256, 112, 150, 100) + _lab(146, 100, "1: lateral orbital rim", "end", bold=True)
    body += _lead(256, 198, 150, 215) + _lab(146, 215, "2: lateral to mouth angle,", "end", bold=True) + _lab(146, 227, "point of penetration", "end")
    body += _lead(330, 140, 440, 115) + _lab(444, 112, "3: TMJ level, 2.5 cm", bold=True) + _lab(444, 124, "from centre of meatus")
    body += _lead(292, 170, 440, 195) + _lab(444, 195, "line 2-3: plane of elevation") + _lab(444, 207, "vertical when supine")
    body += _lab(14, 282, "Needle: to anterior border of ramus, medial to it, up in the pupillary plane to the foramen ovale.")
    return _svg(640, 292, body)


def _svg_ginwalla():
    body = _title("Incisions for peripheral neurectomy (OMS Reference p950-p951)")
    body += _p("M40 200 L235 200 L262 70 L282 50 L300 70 L310 120 L325 72 L345 90 L330 230 L280 250 L40 245 Z", "#f5e6c8")
    for i in range(6):
        x = 55 + i * 28
        body += _p(f"M{x} 200 L{x} 182 Q{x + 11} 172 {x + 22} 182 L{x + 22} 200 Z", "#ffffff")
    body += _p("M281 95 L250 175 L225 196", stroke=_CUT, width=3.5)
    body += _p("M250 175 L268 205", stroke=_CUT, width=3.5)
    body += '<circle cx="112" cy="222" r="6" fill="#d9a520" stroke="#92400e"/>'
    body += _p("M92 205 Q112 196 134 205", stroke=_CUT, width=3)
    body += _lead(262, 140, 370, 140) + _lab(374, 138, "Dr Ginwalla's inverted Y:", bold=True) + _lab(374, 150, "anterior border of ramus")
    body += _lead(112, 230, 112, 268) + _lab(112, 280, "mental foramen and second incision", "middle")
    body += _p("M430 195 Q490 170 550 195", stroke=_CUT, width=3.5)
    body += _lab(490, 215, "Caldwell-Luc U incision", "middle", bold=True) + _lab(490, 228, "infraorbital neurectomy", "middle")
    body += '<circle cx="490" cy="165" r="6" fill="#d9a520" stroke="#92400e"/>' + _lab(490, 152, "infraorbital foramen", "middle")
    return _svg(640, 292, body)


def _setup():
    _add("neuro_ch44_etiology", _svg_root(),
         [("Coined Tic Douloureux?", "Andre 1756"), ("Fothergill's year?", "1773"), ("Commonest vessel?", "Superior cerebellar artery"), ("Devor's idea?", "Ignition hypothesis")],
         "Causes by level",
         [("Peripheral", "nerve", "Dental, Ratner cavities, neuroma, infection", "Injury to the nerve may initiate."),
          ("Root", "compression", "Artery, vein, aneurysm, tumour", "Jannetta: vascular compression is common."),
          ("Central", "plaque", "Multiple sclerosis", "Plaque at the root entry zone.")])
    _add("neuro_ch44_clinical", _svg_trigger(),
         [("Commonest division?", "V3"), ("V1 frequency?", "About 5%"), ("Attacks in sleep?", "No"), ("Trigger of V1?", "Supraorbital ridge")],
         "Trigger zones",
         [("V1", "rare", "Supraorbital ridge", "About 5%."),
          ("V2", "common", "Upper lip, ala, cheek, upper gums", "Maxillary."),
          ("V3", "commonest", "Lower lip, teeth, gums", "Tongue rarely.")])
    _add("neuro_ch44_diagnosis",
         _flow("Diagnostic algorithm (Scrivani and Mathews, OMS Reference p946)", [("1 Criteria", "if not met, consider other diagnoses"), ("2 Imaging", "abnormal: symptomatic TN, neurosurgery consult"), ("3 Classical TN", "normal imaging: trial of one AED"), ("4 Relief", "yes: maintenance medication"), ("5 No relief", "add a second AED"), ("6 Still none", "recheck criteria, then consider surgery")]),
         [("Sweet criteria number?", "Five"), ("Attack length (ICHD)?", "Up to 2 minutes"), ("First test injection?", "0.5 cc saline"), ("Age warning?", "Under 35")],
         "Types of TN",
         [("Classical", "ICHD-II", "No lesion, no deficit", "Idiopathic."),
          ("Symptomatic", "ICHD-II", "Causative lesion shown", "Other than vascular compression.")])
    _add("neuro_ch44_medical",
         _flow("Drug ladder (OMS Reference p947-p948)", [("Carbamazepine", "100 mg TDS, titrate over 1-5 weeks"), ("Monitor", "CBC, platelets, liver at 0, 1 and every 3-4 months"), ("Inadequate", "add valproate, amitriptyline, phenytoin or baclofen"), ("Contraindicated", "clonazepam 1.5 mg/day"), ("Two AEDs fail", "a third rarely helps"), ("Next", "re-evaluate, then surgery")]),
         [("Carbamazepine dose?", "100 mg TDS"), ("Worst toxicity?", "Aplastic anemia"), ("Gum overgrowth drug?", "Phenytoin"), ("Oxcarbazepine side effect?", "Hyponatremia")],
         "Drug classes and doses",
         [("Carbamazepine", "first", "100 mg TDS titrated", "Highly specific for TN."),
          ("Phenytoin", "older", "100 mg TDS", "Gingival hypertrophy."),
          ("Baclofen", "add-on", "10 mg tds", "Fatigue, vomiting."),
          ("Clonazepam", "alternative", "1.5 mg/day", "When carbamazepine is contraindicated.")])
    _add("neuro_ch44_peripheral", _svg_ginwalla(),
         [("Ginwalla incision shape?", "Inverted Y"), ("Alcohol strength?", "95%"), ("Cryo temperature?", "Below -60 C"), ("Braun window?", "3 cm")],
         "Peripheral procedures",
         [("Alcohol", "chemical", "0.5-2 mL of 95%", "Relief 6-12 months or less."),
          ("Neurectomy", "avulsion", "Infraorbital, inferior alveolar, lingual", "Numbness and neuroma."),
          ("Cryotherapy", "cold", "Three freeze and thaw cycles", "Axons regenerate."),
          ("Radiofrequency", "heat", "65-75 C, 1-2 minutes", "20% per year recurrence.")])
    _add("neuro_ch44_gasserian", _svg_hartel(),
         [("Foramen used?", "Ovale"), ("Balloon catheter?", "4FG Fogarty"), ("RF temperature?", "65-75 C"), ("Glycerol volume?", "0.5-0.75 mL")],
         "Ganglion procedures",
         [("Glycerol", "chemical", "16 gauge needle, CSF seen", "About 80% relief."),
          ("RF thermocoagulation", "heat", "30-90 seconds", "Spares motor function."),
          ("Balloon", "mechanical", "1 minute, pear shape", "General anesthesia.")])
    _add("neuro_ch44_intracranial",
         _flow("Sites of surgical control, periphery to cortex (OMS Reference p949)", [("Periphery", "neurectomy, neurolysis"), ("Ganglion", "block, ganglionolysis"), ("Sensory root", "retrogasserian rhizotomy, MVD"), ("Medulla", "medullary tractotomy"), ("Midbrain", "midbrain tractotomy"), ("Thalamus and cortex", "thalamotomy, leukotomy")]),
         [("MVD author?", "Jannetta"), ("MVD mortality?", "2%"), ("Extradural section author?", "Frazier 1901"), ("For frail patients?", "RF lesion or gamma knife")],
         "Current choices",
         [("RF lesioning", "percutaneous", "Over 85% success", "Elderly and frail."),
          ("MVD", "open", "75-80% pain free at 5 years", "Young and fit."),
          ("Gamma knife", "radiation", "Long-term results not established", "Old and frail.")])


_setup()

NEURO_COMPARISONS.extend([
    {"id": "comp_neuro_classical_vs_symptomatic", "title": "Classical versus Symptomatic Trigeminal Neuralgia",
     "table": [["Cause", "Not attributed to another disorder", "Lesion other than vascular compression"], ["Aching between attacks", "Not part of criteria", "May persist"]]},
    {"id": "comp_neuro_rfl_vs_mvd", "title": "Radiofrequency Lesioning versus Microvascular Decompression",
     "table": [["Invasiveness", "Percutaneous, day care", "Craniotomy"], ["Best for", "Elderly and frail", "Young and fit"]]},
])

NEURO_CHEAT_KEY_POINTS.append(
    "Trigeminal neuralgia (Ch 44): paroxysmal lancinating pain, trigger zones, normal sensation, V3 commonest; "
    "Sweet criteria; carbamazepine 100 mg TDS first; then neurectomy, gasserian procedures or microvascular "
    "decompression (OMS Reference, p943-p958).")

NEURO_CHEAT_SECTIONS["ch44"] = {
    "title": "Trigeminal Neuralgia (Ch 44): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Incidence and age | **4 in 100,000**, 5th or 6th decade `[p944]` |
| Female, right side | **58%**, **60%** `[p944]` |
| Attack duration (ICHD-II) | Fraction of a second to **2 minutes** `[p945]` |
| Carbamazepine | **100 mg TDS**, titrate 1-5 weeks `[p948]` |
| Alcohol block | **95%**, 0.5-2 mL `[p949]` |
| Cryotherapy | Below **-60 degrees C**, 3 cycles `[p953]` |
| Glycerol | **0.5-0.75 mL** `[p955]` |
| RF thermocoagulation | **65-75 degrees C**, 30-90 s `[p956-p957]` |
| Balloon | **4FG** Fogarty, 0.75 mL, 1 minute `[p957]` |
| MVD | Jannetta; **75-80%** pain free 5 years; mortality **2%** `[p957]` |""",
}
