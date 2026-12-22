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
    body += _lead(268, 126, 370, 96) + _lab(374, 94, "Dr Ginwalla's inverted Y:", bold=True) + _lab(374, 106, "anterior border of ramus")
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


# ================================================================ Chapter 45
def _svg_nerve_layers():
    body = _title("Layers of a myelinated peripheral nerve (OMS Reference p959, p962)")
    body += '<circle cx="190" cy="140" r="105" fill="#fef3c7" stroke="#92400e" stroke-width="3"/>'
    for cx, cy in ((150, 105), (235, 120), (170, 185)):
        body += f'<circle cx="{cx}" cy="{cy}" r="36" fill="#fde68a" stroke="#b45309" stroke-width="2"/>'
        for dx, dy in ((-13, -9), (13, -7), (-1, 14)):
            body += f'<circle cx="{cx + dx}" cy="{cy + dy}" r="11" fill="#e0f2fe" stroke="#0369a1" stroke-width="1"/>'
            body += f'<circle cx="{cx + dx}" cy="{cy + dy}" r="5.5" fill="#ffffff" stroke="#0369a1" stroke-width="4"/>'
            body += _dot(cx + dx, cy + dy, 2.5, "#7f1d1d")
    body += _lead(262, 70, 370, 55) + _lab(374, 58, "epineurium (whole trunk)", bold=True)
    body += _lead(268, 112, 370, 95) + _lab(374, 98, "perineurium (each fascicle)", bold=True)
    body += _lead(259, 127, 370, 135) + _lab(374, 138, "endoneurium (each fibre)", bold=True)
    body += _lead(248, 113, 370, 175) + _lab(374, 178, "myelin sheath", bold=True)
    body += _lead(234, 134, 370, 215) + _lab(374, 218, "axon", bold=True)
    body += _lab(14, 265, "Sunderland: 1 conduction block, 2 axon, 3 endoneurium, 4 perineurium, 5 epineurium.")
    return _svg(640, 276, body)


def _svg_sunderland():
    body = _title("Sunderland degrees of nerve injury (OMS Reference p961-p963)")
    rows = [("1st", "conduction block only", "neuropraxia", "complete, within weeks"),
            ("2nd", "axon", "axonotmesis", "complete, up to 12 months"),
            ("3rd", "axon, endoneurium", "axonotmesis", "incomplete"),
            ("4th", "plus perineurium", "axonotmesis", "poor, neuroma in continuity"),
            ("5th", "plus epineurium", "neurotmesis", "needs surgery")]
    for i, (deg, torn, sed, out) in enumerate(rows):
        y = 34 + i * 46
        body += _lab(14, y + 20, deg, color="#0f172a", size=11, bold=True)
        body += f'<rect x="50" y="{y}" width="200" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="{1.2 if i == 4 else 2.5}"/>'
        if i >= 1:
            body += _p(f"M150 {y + 1} L150 {y + 29}", stroke="#f8fafc", width=4 + i * 5)
        body += _p(f"M55 {y + 15} L{145 - i * 8} {y + 15}", stroke="#7f1d1d", width=4)
        body += _p(f"M{155 + i * 8} {y + 15} L245 {y + 15}", stroke="#7f1d1d", width=4, dash=i >= 1)
        if i == 0:
            body += _p(f"M145 {y + 15} L155 {y + 15}", stroke="#f59e0b", width=8)
        body += _lab(266, y + 13, torn, bold=True) + _lab(266, y + 25, "Seddon: " + sed)
        body += _lab(450, y + 19, out)
    return _svg(640, 270, body)


def _svg_neuromas():
    body = _title("Traumatic neuromas (OMS Reference p964)")

    def cord(x1, x2, y):
        return _p(f"M{x1} {y} L{x2} {y}", stroke=_NRV, width=12)

    body += cord(30, 130, 70) + '<circle cx="142" cy="70" r="20" fill="#f59e0b" stroke="#92400e"/>' + cord(200, 280, 70)
    body += _lab(150, 112, "Amputation or stump: 5th degree", "middle", bold=True)
    body += cord(340, 610, 70) + '<ellipse cx="475" cy="70" rx="45" ry="17" fill="#f59e0b" stroke="#92400e"/>'
    body += _lab(475, 112, "Central: neuroma in continuity", "middle", bold=True)
    body += cord(30, 280, 180) + '<circle cx="155" cy="160" r="18" fill="#f59e0b" stroke="#92400e"/>'
    body += _lab(155, 215, "Lateral exophytic: epineurium breached", "middle", bold=True)
    body += cord(340, 470, 180) + '<circle cx="478" cy="180" r="14" fill="#f59e0b" stroke="#92400e"/>'
    for y2 in (150, 180, 212):
        body += _p(f"M486 180 Q540 {(180 + y2) / 2} 600 {y2}", stroke=_NRV, width=5)
    body += _lab(470, 236, "Stellate: two or more branches", "middle", bold=True)
    return _svg(640, 250, body)


def _svg_mapping():
    body = _title("Mapping the sensory deficit (OMS Reference p964-p966)")
    body += _face(60, 32)
    body += _p("M150 215 L205 215 L198 246 L150 250 Z", "none", _CUT, 2)
    for x in (164, 178, 192):
        body += _p(f"M{x} 215 L{x - 2} 248", stroke=_CUT, width=1)
    for y in (227, 239):
        body += _p(f"M150 {y} L201 {y}", stroke=_CUT, width=1)
    body += _lead(205, 228, 300, 228)
    for i, s in enumerate(["1 Brush from normal skin towards affected skin", "2 Mark the change with eyebrow pencil, make grids",
                           "3 Static light touch: Semmes-Weinstein filaments", "4 Brush direction: (00) camel hair over 1 cm",
                           "5 Two-point: 2 of 3 correct", "6 Pin: no response at 100 g = anesthesia", "7 Thermal: ethyl chloride swab"]):
        body += _lab(300, 60 + i * 24, s, bold=True)
    return _svg(640, 265, body)


def _setup45():
    _add("neuro_ch45_terminology", _svg_nerve_layers(),
         [("Allodynia?", "Pain from a non-painful stimulus"), ("Dysesthesia?", "Painful abnormal sensation"), ("IAN injury rate?", "1.0-7.1%"), ("Lingual?", "0.02-0.06%")],
         "Sensory terms",
         [("Anesthesia", "loss", "All sensation lost", "Total numbness."),
          ("Paresthesia", "altered", "Tingling, crawling, burning", "Not pleasant."),
          ("Dysesthesia", "painful", "Spontaneous or evoked", "Burning, stabbing, phantom pain."),
          ("Hypoesthesia", "reduced", "Decreased sensitivity", "Partial.")])
    _add("neuro_ch45_classification", _svg_sunderland(),
         [("Seddon's three?", "Neuropraxia, axonotmesis, neurotmesis"), ("Sunderland degrees?", "Five"), ("Neuroma in continuity?", "4th degree"), ("Surgery indicated most in?", "5th degree")],
         "Seddon types",
         [("Neuropraxia", "1st degree", "Block, no degeneration", "Within 4 weeks."),
          ("Axonotmesis", "2nd to 4th", "Wallerian degeneration, sheath intact", "Months."),
          ("Neurotmesis", "5th", "Complete severance", "No recovery without surgery.")])
    _add("neuro_ch45_neuroma", _svg_neuromas(),
         [("Stump neuroma follows?", "5th degree"), ("Refractory painful neuromas?", "80%"), ("Vitamins for neuritis?", "B1, B6, B12"), ("Toxic neuritis?", "Arsenic, lead, mercury, alcohol")],
         "Neuroma types",
         [("Stump", "amputation", "Proximal stump only", "Knobby mass."),
          ("Central", "in continuity", "Fusiform", "4th or 5th degree."),
          ("Lateral exophytic", "eccentric", "Epineurium breached", "Knob on intact nerve."),
          ("Stellate", "eccentric", "Branched", "Epineurium intact.")])
    _add("neuro_ch45_evaluation", _svg_mapping(),
         [("First step?", "Map the area"), ("Light touch filaments?", "Semmes-Weinstein"), ("Anesthesia on pin test?", "No response at 100 g"), ("Thermal agent?", "Ethyl chloride")],
         "Neurosensory tests",
         [("Static light touch", "filament", "Calibrated nylon", "Point to the spot."),
          ("Brush direction", "moving touch", "(00) brush", "Name direction."),
          ("Two-point", "discrimination", "Anesthesiometer", "2 of 3."),
          ("Pin pressure", "nociception", "15-150 g gauge", "100 g cut off.")])
    _add("neuro_ch45_management",
         _flow("Microneurosurgical repair (OMS Reference p966-p967)", [("1 Expose", "remove scar, bone, foreign body"), ("2 Neurolysis", "open epineurium if scarred"), ("3 Excise neuroma", "1 mm sections to viable fascicles"), ("4 Mobilize", "lingual gap 1-1.5 cm closes"), ("5 Suture", "10-0 epineurial, no tension"), ("6 Wider gap", "graft: great auricular or sural; conduit 1-3 cm")]),
         [("Anesthesia: operate after?", "3 months"), ("Dysesthesia: after?", "4 months"), ("Suture?", "10-0"), ("Donors?", "Great auricular, sural")],
         "Repair options",
         [("Neurorrhaphy", "direct", "Tension free", "10-0 epineurial."),
          ("Graft", "gap", "Autogenous nerve", "Great auricular, sural."),
          ("Conduit", "guided", "PTFE, PGA, collagen, vein", "1-3 cm gaps.")])


# ================================================================ Chapter 46
def _svg_course():
    body = _title("Course of the facial nerve (OMS Reference p972-p973)")
    body += _p("M14 55 Q95 50 95 130 Q95 205 20 215 Z", "#e2e8f0") + _lab(46, 135, "pons", "middle", "#0f172a", 10, True)
    body += _p("M94 125 L190 105 L255 140 L262 215", stroke=_NRV, width=9)
    body += _dot(190, 105, 11, "#f59e0b")
    body += _p("M262 215 L340 190", stroke=_NRV, width=9)
    for x2, y2, name in ((470, 60, "temporal"), (500, 105, "zygomatic"), (515, 155, "buccal"), (500, 205, "mandibular"), (455, 248, "cervical")):
        body += _p(f"M340 190 Q{(340 + x2) / 2} {(190 + y2) / 2 - 8} {x2} {y2}", stroke=_NRV, width=4)
        body += _lab(x2 + 8, y2 + 3, name, bold=True)
    body += _lead(120, 122, 90, 236) + _lab(90, 248, "internal auditory meatus", "middle")
    body += _lead(190, 94, 215, 45) + _lab(220, 42, "genu and geniculate ganglion", bold=True)
    body += _p("M190 105 L150 75", stroke=_NRV, width=3) + _lab(146, 72, "greater petrosal", "end")
    body += _p("M257 160 L215 180", stroke=_NRV, width=3) + _lab(211, 184, "n. to stapedius", "end")
    body += _p("M260 190 L215 210", stroke=_NRV, width=3) + _lab(211, 214, "chorda tympani", "end")
    body += _lead(264, 217, 275, 250) + _lab(278, 262, "stylomastoid foramen", "middle", bold=True)
    body += _lab(340, 178, "in parotid", "middle")
    body += _lab(14, 285, "At exit also: posterior auricular, posterior belly of digastric, stylohyoid.")
    return _svg(640, 296, body)


def _svg_umn():
    body = _title("Why the forehead escapes in supranuclear palsy (OMS Reference p974)")
    body += _b(60, 32, 150, 30, ["Right motor cortex"], _BLU, 10)
    body += _b(430, 32, 150, 30, ["Left motor cortex"], _GRN, 10)
    body += _lab(135, 112, "Right facial nucleus", "middle", "#0f172a", 10, True)
    body += _lab(505, 112, "Left facial nucleus", "middle", "#0f172a", 10, True)
    body += _b(70, 120, 130, 28, ["upper face part"], _AMB, 9) + _b(70, 152, 130, 28, ["lower face part"], _SLT, 9)
    body += _b(440, 120, 130, 28, ["upper face part"], _AMB, 9) + _b(440, 152, 130, 28, ["lower face part"], _SLT, 9)
    body += _line(110, 62, 82, 118, color="#0369a1") + _line(190, 62, 438, 130, color="#0369a1") + _line(170, 62, 438, 164, color="#0369a1")
    body += _line(530, 62, 558, 118, color="#15803d") + _line(450, 62, 202, 130, color="#15803d") + _line(470, 62, 202, 164, color="#15803d")
    body += _line(135, 180, 135, 213) + _line(505, 180, 505, 213)
    body += _b(40, 215, 190, 34, ["Right side of face", "lower motor neuron"], _GRN, 9)
    body += _b(410, 215, 190, 34, ["Left side of face", "lower motor neuron"], _GRN, 9)
    body += _lab(14, 272, "Upper face part is fed by both sides, lower part by the opposite side (schematic, extra).", bold=True)
    body += _lab(14, 287, "Lower motor neuron lesion: whole side. Upper motor neuron lesion: lower face only.")
    return _svg(640, 296, body)


def _svg_bells():
    body = _title("Right lower motor neuron palsy, patient's right on your left (OMS Reference p983)")
    body += _face(230, 32)
    body += _p("M262 114 Q285 98 308 114 Q285 130 262 114 Z", "#ffffff")
    body += _dot(285, 104, 5, "#334155")
    body += _p("M292 190 Q310 210 300 215", stroke="#f8d0b8", width=6)
    body += _p("M292 197 Q322 184 348 197", stroke=_CUT, width=2)
    body += _lead(270, 78, 180, 62) + _lab(176, 62, "smooth forehead", "end", bold=True)
    body += _lead(262, 112, 180, 110) + _lab(176, 108, "eye will not close;", "end", bold=True) + _lab(176, 120, "globe rolls up (Bell's sign)", "end")
    body += _lead(300, 160, 180, 160) + _lab(176, 162, "nasolabial fold lost", "end", bold=True)
    body += _lead(292, 197, 180, 208) + _lab(176, 208, "mouth droops, drools", "end", bold=True)
    body += _lab(450, 90, "Sudden onset, on waking") + _lab(450, 108, "Worst at about 2 weeks") + _lab(450, 126, "85% improve by 3 weeks")
    body += _lab(450, 144, "Prednisolone within 2-3 weeks") + _lab(450, 162, "Protect the cornea")
    return _svg(640, 265, body)


def _setup46():
    _add("neuro_ch46_anatomy", _svg_course(),
         [("Exit foramen?", "Stylomastoid"), ("Sensory root name?", "Nervus intermedius"), ("Terminal branches?", "Temporal, zygomatic, buccal, mandibular, cervical"), ("Ganglion at genu?", "Geniculate")],
         "Branches by site",
         [("In canal", "3", "Greater petrosal, stapedius, chorda tympani", "Before the foramen."),
          ("At exit", "3", "Posterior auricular, digastric, stylohyoid", "Just outside."),
          ("Terminal", "5", "Temporal to cervical", "Within parotid.")])
    _add("neuro_ch46_palsy_types", _svg_umn(),
         [("Muscles spared in supranuclear?", "Frontalis, orbicularis oculi"), ("Crocodile tears nerve divided?", "Greater petrosal"), ("Fissured tongue syndrome?", "Melkersson-Rosenthal"), ("Partial weakness term?", "Paresis")],
         "Level of lesion",
         [("Supranuclear", "UMN", "Lower face", "With hemiplegia."),
          ("Nuclear", "pons", "With abducens", "Whole side."),
          ("Peripheral", "LMN", "All muscles same side", "Commonest.")])
    _add("neuro_ch46_etiology",
         _flow("Palsy after pterygomandibular block (OMS Reference p976)", [("Cause A", "needle too far back: solution in parotid"), ("Duration A", "as long as the anesthesia"), ("Cause B", "vasoconstrictor reflex near stylomastoid foramen"), ("Duration B", "may be much longer"), ("Care", "reassure, eye patch and ointment, no contact lenses"), ("Record", "note in chart, take care in future")]),
         [("TMJ surgery injury range?", "1-55%"), ("Permanent deficit risk?", "Much less than 1%"), ("Moebius?", "Congenital nuclear aplasia"), ("Block that causes palsy?", "Pterygomandibular")],
         "Cause groups",
         [("Intracranial", "central", "Vascular, degenerative, tumour, trauma", "Central causes."),
          ("Intratemporal", "middle", "Infection, cholesteatoma, fracture", "Within temporal bone."),
          ("Extracranial", "peripheral", "Parotid tumour, lacerations, surgery", "Outside the skull.")])
    _add("neuro_ch46_evaluation",
         _flow("House-Brackmann grades (OMS Reference p978)", [("Grade I", "normal"), ("Grade II", "mild asymmetry, minor synkinesis"), ("Grade III", "obvious, not disfiguring; forehead moves"), ("Grade IV", "disfiguring; no forehead motion, eye incomplete"), ("Grade V", "asymmetry at rest, slight movement"), ("Grade VI", "total paralysis, no tone")]),
         [("Total paralysis grade?", "VI"), ("Forehead lost from grade?", "IV"), ("Sudden on waking?", "Bell's palsy"), ("Slow progression?", "Neoplasm")],
         "Grades",
         [("I-II", "good", "Normal or mild", "Minor synkinesis in II."),
          ("III-IV", "moderate", "Obvious asymmetry", "IV cannot close the eye fully."),
          ("V-VI", "severe", "Little or no movement", "VI is total.")])
    _add("neuro_ch46_surgery",
         _flow("Choosing the operation (OMS Reference p978-p980)", [("Fresh cut", "immediate epineural repair"), ("Dirty or unfit", "delayed primary or early secondary"), ("Gap", "graft 20% longer: sural, cervical plexus, great auricular"), ("Stump unavailable", "hypoglossal, accessory or cross-face anastomosis"), ("Long-standing", "temporalis, masseter, platysma, fascia lata"), ("Eye", "tarsorrhaphy, gold weight, prosthesis for cheek")]),
         [("Time limit?", "12 months"), ("Sural graft length?", "30-40 cm"), ("Cross-face technique?", "Fisch"), ("Four fascia strips?", "Blair")],
         "Reconstruction options",
         [("Neurorrhaphy", "direct", "End to end", "Immediate sharp injury."),
          ("Graft", "gap", "Autogenous nerve", "20% longer."),
          ("Reanimation", "nerve transfer", "Hypoglossal, accessory, cross-face", "Restores some function."),
          ("Masking", "muscle and slings", "Temporalis, fascia lata", "Long-standing palsy.")])
    _add("neuro_ch46_bells", _svg_bells(),
         [("Bell's sign?", "Globe rolls up"), ("Prednisolone?", "1 mg/kg/day"), ("Incidence?", "15-40 per lakh"), ("Ramsay-Hunt virus?", "Herpes zoster")],
         "Hypotheses",
         [("Rheumatic", "obsolete", "Berard 1936", "Swelling presses nerve."),
          ("Cold", "Bell", "Cold draught", "Exposure."),
          ("Ischemic", "vascular", "Vasospasm", "Disturbed circulation."),
          ("Immunological", "autoimmune", "Like Guillain-Barre", "Gained acceptance."),
          ("Viral", "herpes", "HSV or zoster", "Raised antibody titres.")])


_setup()
_setup45()
_setup46()

NEURO_CHEAT_SECTIONS["ch46"] = {
    "title": "Facial Nerve (Ch 46): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Exit depth | About **2 cm** at the anterior mastoid border `[p972]` |
| Grading | House-Brackmann **1985**, I to VI `[p978]` |
| Repair limit | Often **12 months** `[p978]` |
| Graft length | About **20%** longer than defect `[p979]` |
| Bell's incidence | **15-40 per lakh** `[p982]` |
| Recovery | **85%** begin within 3 weeks `[p983]` |
| Prednisolone | **1 mg/kg/day**, 10-14 days, within 2-3 weeks `[p983]` |
| Botulinum toxin | Lasts **4-6 months** `[p983]` |
| Decompression | More than **90%** loss within 2 weeks `[p983]` |""",
}

NEURO_CHEAT_KEY_POINTS.append(
    "Facial palsy (Ch 46): lower motor neuron lesion takes the whole side, supranuclear spares the forehead; Bell's "
    "palsy gets prednisolone 1 mg/kg/day within 2-3 weeks plus eye care (OMS Reference, p974-p983).")

NEURO_CHEAT_SECTIONS["ch45"] = {
    "title": "Sensory Disturbances (Ch 45): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| IAN and lingual injury | **1.0-7.1%** and **0.02-0.06%** `[p960]` |
| Classifications | Seddon **1943**, Sunderland **1978** `[p961]` |
| Neuropraxia recovery | Within **4 weeks** `[p961]` |
| Pin test anesthesia | No response at **100 g** `[p966]` |
| Surgery indications | Anesthesia **3 months**, dysesthesia **4 months** `[p966]` |
| Suture | **10-0** epineurial `[p967]` |
| Lingual mobilization gap | **1-1.5 cm** `[p967]` |
| Guided regeneration | **1-3 cm** `[p967]` |
| Recovery after repair | **75-80%** by 4 months `[p968]` |""",
}

NEURO_CHEAT_KEY_POINTS.append(
    "Nerve injury (Ch 45): Seddon neuropraxia, axonotmesis, neurotmesis map to Sunderland 1, 2-4, 5; operate for "
    "anesthesia beyond 3 months or dysesthesia beyond 4 months (OMS Reference, p959-p969).")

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
