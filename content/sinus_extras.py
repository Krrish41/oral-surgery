# -*- coding: utf-8 -*-
"""
Support data for Section 12 (Maxillary Sinus): original inline SVG schematics,
flashcards, classification presets, comparison pairs and cheat-sheet rows.
Imported by diagrams_data.py, interactive_data.py and cheat_sheet.py.
No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _t, _b, _line, _fc, _flow, _AMB, _RED, _BLU, _GRN, _SLT

SINUS_SCHEMATICS = {}
SINUS_FLASHCARDS = {}
SINUS_PRESETS = {}
SINUS_COMPARISONS = []
SINUS_CHEAT_KEY_POINTS = []
SINUS_CHEAT_SECTIONS = {}

_AIR = "#e0f2fe"
_BONE = "#f5e6c8"
_GUM = "#fecdd3"
_INK = "#475569"
_CUT = "#b91c1c"
_PUS = "#d9a520"
_BLUE = "#1d4ed8"


def _title(s):
    return _t(14, 18, s, 11, "#0f172a", weight="bold")


def _p(d, fill="none", stroke=_INK, width=1.6, dash=False):
    extra = ' stroke-dasharray="5,3"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{extra}/>'


def _lab(x, y, s, anchor="start", color="#334155", size=9, bold=False):
    return _t(x, y, s, size, color, anchor, "bold" if bold else "normal")


def _lead(x1, y1, x2, y2):
    return _line(x1, y1, x2, y2, arrow=False, color="#64748b")


def _tooth(x, y, w=26, h=26):
    """Upper tooth: roots point up, crown below; (x, y) is the root tip level."""
    return (_p(f"M{x} {y + h} L{x + w * 0.22} {y} L{x + w * 0.45} {y + h * 0.8} L{x + w * 0.55} {y + h * 0.8} "
               f"L{x + w * 0.78} {y} L{x + w} {y + h} Z", "#ffffff")
            + _p(f"M{x} {y + h} Q{x - 2} {y + h + 18} {x + w / 2} {y + h + 14} "
                 f"Q{x + w + 2} {y + h + 18} {x + w} {y + h} Z", "#ffffff"))


def _add(tid, svg, cards, preset_title, types):
    """Register one topic: schematic, flashcards and a classification explorer."""
    SINUS_SCHEMATICS[tid] = svg
    SINUS_FLASHCARDS[tid] = _fc(cards)
    SINUS_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


def _svg_anatomy():
    body = _title("Coronal section through nose and antrum (OMS Reference p825-p826)")
    body += _p("M70 70 Q140 45 250 60 L270 100 L70 100 Z", _SLT[0])
    body += _p("M430 70 Q500 45 570 60 L570 100 L430 100 Z", _SLT[0])
    body += _p("M270 55 L370 55 L400 250 L240 250 Z", "#ffffff")
    body += _p("M320 55 L320 250")
    body += _p("M70 108 L255 108 Q262 180 240 248 Q150 262 90 230 Q55 170 70 108 Z", _AIR, width=2)
    body += _p("M570 108 L385 108 Q378 180 400 248 Q490 262 550 230 Q585 170 570 108 Z", _AIR, width=2)
    for x in (110, 150, 190, 430, 470, 510):
        body += _tooth(x, 262, 22, 20)
    body += _p("M250 122 L272 128", stroke="#f8fafc", width=8)
    body += _p("M370 122 Q340 138 332 160 Q356 156 376 140 Z", _GUM)
    body += _p("M392 195 Q352 205 338 232 Q372 232 396 214 Z", _GUM)
    body += _p("M270 122 Q298 138 308 160 Q284 156 264 140 Z", _GUM)
    body += _p("M248 195 Q288 205 302 232 Q268 232 244 214 Z", _GUM)
    body += _lab(160, 165, "maxillary sinus", "middle", "#0f172a", 10, True)
    body += _lab(160, 90, "orbit", "middle")
    body += _lab(480, 90, "orbit", "middle")
    body += _lead(262, 126, 180, 130) + _lab(176, 133, "ostium (3-6 mm)", "end")
    body += _lead(298, 150, 340, 40) + _lab(343, 40, "middle concha and meatus")
    body += _lead(280, 222, 248, 300) + _lab(248, 312, "inferior concha and meatus", "middle")
    body += '<circle cx="470" cy="108" r="6" fill="#fde68a" stroke="#b45309" stroke-width="1.5"/>'
    body += _lab(480, 170, "infraorbital canal", "middle") + _lead(478, 160, 470, 112)
    body += _lab(150, 325, "molar roots near floor", "middle")
    return _svg(640, 335, body)


def _svg_roots():
    body = _title("Closeness of roots to the sinus floor (OMS Reference p826)")
    body += _p("M40 40 L600 40 L600 90 Q500 150 420 120 Q340 160 250 135 Q160 110 40 90 Z", _AIR, width=2)
    body += _lab(320, 70, "maxillary sinus", "middle", "#0f172a", 10, True)
    teeth = [("canine", "6"), ("1st premolar", "5"), ("2nd premolar", "4"), ("1st molar", "2"), ("2nd molar", "1"), ("3rd molar", "3")]
    tips = [190, 168, 158, 148, 142, 152]
    for i, ((name, rank), tip) in enumerate(zip(teeth, tips)):
        x = 60 + i * 92
        if i < 3:
            body += _p(f"M{x} {212} L{x + 23} {tip} L{x + 46} {212} Z", "#ffffff")
            body += _p(f"M{x} 212 Q{x - 2} 232 {x + 23} 228 Q{x + 48} 232 {x + 46} 212 Z", "#ffffff")
        else:
            body += _tooth(x, tip, 46, 212 - tip)
        body += _lab(x + 23, 250, name, "middle")
        body += _lab(x + 23, 268, rank, "middle", _CUT, 13, True)
    body += _lab(14, 292, "Rank 1 is closest. Usual gap in adults about 1-1.25 cm; large sinuses dip between the roots.", size=9, bold=True)
    return _svg(640, 302, body)


def _antrum(x, y, level=None, tilt=0):
    out = _p(f"M{x} {y} L{x + 110} {y} Q{x + 118} {y + 60} {x + 70} {y + 100} Q{x + 10} {y + 90} {x} {y} Z", "#1e293b", width=2)
    if level is not None:
        g = _p(f"M{x + 8} {level} L{x + 108} {level} Q{x + 100} {y + 75} {x + 70} {y + 96} Q{x + 22} {y + 86} {x + 8} {level} Z", "#cbd5e1", "#cbd5e1")
        g += _line(x + 4, level, x + 114, level, arrow=False, color="#f59e0b")
        out += g
    return f'<g transform="rotate({tilt} {x + 58} {y + 50})">{out}</g>' if tilt else out


def _svg_om():
    body = _title("Occipitomental view: fluid level (OMS Reference p830)")
    body += _antrum(40, 60)
    body += _antrum(200, 60, 108)
    body += _lab(95, 185, "normal: radiolucent", "middle", bold=True)
    body += _lab(255, 185, "fluid level (pus)", "middle", bold=True)
    body += _p("M460 55 L545 75 Q540 140 488 165 Q435 140 440 90 Z", "#1e293b", width=2)
    body += _p("M444 120 L541 120 Q525 148 488 162 Q455 145 444 120 Z", "#cbd5e1", "#cbd5e1")
    body += _line(436, 120, 548, 120, arrow=False, color="#f59e0b")
    body += _lab(492, 185, "head tilted: level stays horizontal", "middle", bold=True)
    body += _lab(14, 212, "Needs air above the fluid. Very viscous pus may not give a straight line.")
    return _svg(640, 224, body)


def _svg_spread():
    body = _title("Periapical abscess to antrum (OMS Reference p831-p832)")
    body += _p("M150 40 L470 40 L470 130 Q310 170 150 130 Z", _AIR, width=2)
    body += _p("M150 130 Q310 170 470 130 L470 215 L150 215 Z", _BONE)
    body += _tooth(276, 170, 68, 50)
    body += f'<circle cx="291" cy="166" r="14" fill="{_PUS}" stroke="#92400e" stroke-width="1.4"/>'
    body += _line(291, 152, 291, 110, color=_CUT)
    body += _lab(380, 70, "antrum", "middle", "#0f172a", 10, True)
    body += _p("M150 62 L150 82", stroke="#f8fafc", width=8)
    body += _lead(152, 72, 120, 72) + _lab(116, 70, "ostium sits high", "end") + _lab(116, 81, "on the medial wall", "end")
    body += _lead(276, 168, 130, 178) + _lab(126, 181, "apical abscess", "end")
    body += _lab(478, 150, "severe pain while confined") + _lab(478, 164, "eases after 12-24 h")
    body += _lab(478, 90, "foul pus down the nostril")
    return _svg(640, 255, body)


def _svg_trocar():
    body = _title("Surgical drainage through the inferior meatus (OMS Reference p834)")
    body += _p("M330 50 L560 60 Q575 160 520 215 Q420 235 345 200 Z", _AIR, width=2)
    body += _p("M350 185 Q430 175 535 188 Q500 224 420 222 Q370 215 350 185 Z", _PUS, "#92400e")
    body += _p("M330 50 L345 200", width=4)
    body += _p("M330 130 Q270 135 240 172 Q295 180 334 158 Z", _GUM)
    body += _p("M90 232 L345 232", width=4)
    body += _line(100, 222, 420, 180, color=_BLUE)
    body += _p("M100 222 L345 189", stroke=_BLUE, width=5)
    body += _lead(280, 145, 180, 90) + _lab(178, 86, "inferior turbinate", "end")
    body += _lead(150, 215, 130, 160) + _lab(128, 155, "trocar and cannula", "middle", _BLUE, 9, True)
    body += _lab(450, 110, "maxillary sinus", "middle", "#0f172a", 10, True)
    body += _lab(450, 207, "pus", "middle")
    body += _lab(215, 248, "floor of nose", "middle")
    body += _lab(14, 268, "Puncture the thin medial wall, withdraw the trocar, drain, then irrigate with warm saline daily.", bold=True)
    return _svg(640, 280, body)


def _svg_definition():
    body = _title("Communication versus fistula (OMS Reference p834)")
    for dx, label, sub, lined in ((0, "oroantral communication", "fresh opening, not lined", False),
                                  (320, "oroantral fistula", "epithelialized tract", True)):
        body += _p(f"M{40 + dx} 40 L{280 + dx} 40 L{280 + dx} 100 L{40 + dx} 100 Z", _AIR, width=2)
        body += _p(f"M{40 + dx} 100 L{280 + dx} 100 L{280 + dx} 180 L{40 + dx} 180 Z", _BONE)
        body += _p(f"M{143 + dx} 99 L{177 + dx} 99 L{170 + dx} 181 L{150 + dx} 181 Z", "#7f1d1d" if not lined else "#ffffff")
        if lined:
            body += _p(f"M{143 + dx} 99 L{150 + dx} 181", stroke="#db2777", width=6)
            body += _p(f"M{177 + dx} 99 L{170 + dx} 181", stroke="#db2777", width=6)
        body += _p(f"M{40 + dx} 180 L{145 + dx} 180 M{175 + dx} 180 L{280 + dx} 180", stroke="#e11d48", width=5)
        body += _lab(90 + dx, 75, "sinus", "middle") + _lab(90 + dx, 200, "oral cavity", "middle")
        body += _lab(160 + dx, 222, label, "middle", "#0f172a", 10, True)
        body += _lab(160 + dx, 236, sub, "middle")
    return _svg(640, 250, body)


def _svg_es_ps():
    body = _title("Signs: 5 Es when fresh, 5 Ps when established (OMS Reference p835-p836)")
    es = ["Escape of fluids to nose", "Epistaxis (one side)", "Escape of air", "Enhanced column of air (voice)", "Excruciating pain"]
    ps = ["Pain now negligible", "Persistent foul discharge", "Postnasal drip", "Possible systemic toxaemia", "Popping out of antral polyp"]
    body += _b(30, 34, 280, 28, ["FRESH: 5 Es"], _RED, 11) + _b(330, 34, 280, 28, ["ESTABLISHED: 5 Ps"], _BLU, 11)
    for i, (e, p) in enumerate(zip(es, ps)):
        y = 70 + i * 36
        body += _b(30, y, 280, 30, [e], _AMB, 9.5) + _b(330, y, 280, 30, [p], _GRN, 9.5)
    return _svg(640, 256, body)


def _svg_fistula_flap():
    body = _title("Buccal advancement flap (OMS Reference p840-p841)")
    for dx in (0, 320):
        body += _p(f"M{40 + dx} 215 Q{60 + dx} 130 {160 + dx} 125 Q{260 + dx} 130 {280 + dx} 215 L{250 + dx} 225 "
                   f"Q{230 + dx} 165 {160 + dx} 160 Q{90 + dx} 165 {70 + dx} 225 Z", _GUM)
        body += _p(f"M{40 + dx} 45 L{280 + dx} 45 L{280 + dx} 215 Q{260 + dx} 130 {160 + dx} 125 Q{60 + dx} 130 {40 + dx} 215 Z", "#fde8d7")
    body += '<circle cx="160" cy="142" r="11" fill="#7f1d1d" stroke="#b91c1c" stroke-width="2"/>'
    body += _p("M145 140 L112 66 M175 140 L208 66", stroke=_CUT, width=2.2)
    body += _p("M118 78 L202 78", stroke=_BLUE, width=2, dash=True)
    body += _lead(118, 78, 60, 62) + _lab(44, 58, "periosteal release high up", color=_BLUE)
    body += _lead(192, 100, 225, 100) + _lab(227, 103, "2.5 cm cuts")
    body += _lab(160, 245, "excise tract 3-4 mm outside orifice; divergent cuts", "middle", bold=True)
    body += _p("M470 166 L432 66 M490 166 L528 66", stroke=_INK, width=1.5)
    for y in (78, 100, 122, 144):
        off = (y - 66) * 0.38
        body += _line(432 + off - 6, y, 432 + off + 6, y, arrow=False, color=_BLUE)
        body += _line(528 - off - 6, y, 528 - off + 6, y, arrow=False, color=_BLUE)
    for x in (464, 480, 496):
        body += _line(x, 160, x, 174, arrow=False, color=_BLUE)
    body += _lab(480, 245, "base wide, flap advanced to palate, no tension", "middle", bold=True)
    return _svg(640, 255, body)


def _svg_palatal():
    body = _title("Palatal rotation advancement flap, Ashley (OMS Reference p842-p843)")
    body += _p("M140 290 Q140 45 320 40 Q500 45 500 290 Z", _GUM, width=2)
    for x, y in ((170, 120), (152, 165), (146, 210), (146, 255), (455, 120), (472, 165), (478, 255)):
        body += _p(f"M{x} {y} h18 v24 h-18 Z", "#ffffff")
    body += '<circle cx="470" cy="215" r="10" fill="#7f1d1d" stroke="#b91c1c" stroke-width="2"/>'
    body += _p("M335 270 C322 160 335 78 388 78 C440 80 438 165 462 207", stroke=_CUT, width=2.4)
    body += _p("M420 262 Q378 200 386 105", stroke=_BLUE, width=2, dash=True)
    body += '<circle cx="420" cy="262" r="5" fill="#1d4ed8"/>'
    body += ('<path d="M405 66 Q500 80 484 192" fill="none" stroke="#0f172a" stroke-width="1.5" '
             'marker-end="url(#trArr)"/>')
    body += _lead(420, 262, 260, 268) + _lab(261, 271, "greater palatine vessels", "end", _BLUE)
    body += _lead(336, 130, 260, 120) + _lab(256, 118, "flap outline", "end", _CUT)
    body += _lead(478, 215, 530, 215) + _lab(533, 212, "fistula, excised") + _lab(533, 223, "2 mm from edge")
    body += _lab(508, 115, "rotate to buccal bone")
    body += _lab(320, 312, "Suture line on sound bone; raw palate under iodoform pack; Kruger V excision stops kinking.", "middle", bold=True)
    return _svg(640, 324, body)


def _svg_caldwell():
    body = _title("Caldwell-Luc: incision and window (OMS Reference p844)")
    body += _p("M120 45 Q320 30 520 45 L540 215 L100 215 Z", _BONE, width=2)
    body += '<circle cx="270" cy="75" r="8" fill="#fde68a" stroke="#b45309" stroke-width="1.5"/>'
    body += _lead(262, 73, 116, 60) + _lab(112, 60, "infraorbital foramen", "end")
    body += '<ellipse cx="330" cy="130" rx="42" ry="30" fill="#7f1d1d" stroke="#b91c1c" stroke-width="2"/>'
    body += _lead(372, 122, 530, 98) + _lab(534, 96, "window: size of") + _lab(534, 107, "index finger")
    for i, x in enumerate((150, 196, 242, 288, 334, 380, 426)):
        body += _p(f"M{x + 6} 232 L{x + 19} 186 L{x + 32} 232", stroke="#94a3b8", dash=True)
        body += _p(f"M{x} 232 Q{x - 2} 252 {x + 19} 248 Q{x + 40} 252 {x + 38} 232 Z", "#ffffff")
    body += _p("M110 216 L530 216 L532 232 L108 232 Z", _GUM, width=1.2)
    body += _p("M200 192 Q310 222 428 192", stroke="#1d4ed8", width=3)
    body += _lead(428, 192, 540, 180) + _lab(544, 178, "semilunar incision,", color=_BLUE) + _lab(544, 189, "canine to 2nd molar", color=_BLUE)
    body += _lab(215, 260, "canine", "middle") + _lab(399, 260, "2nd molar", "middle")
    body += _lab(320, 280, "Keep the window clear of root apices; protect the infraorbital nerve; close with 3-0 silk.", "middle", bold=True)
    return _svg(640, 290, body)


def _setup():
    _add("sinus_ch41_anatomy_physiology", _svg_anatomy(),
         [("Antrum of Highmore volume?", "15-30 mL"), ("Ostium opens into?", "Middle meatus"), ("Lining?", "Schneiderian membrane: pseudostratified ciliated columnar"), ("Venous drainage?", "Anterior facial vein then pterygoid plexus")],
         "Walls of the maxillary sinus",
         [("Roof", "orbit", "Thin orbital plate", "Carries the infraorbital canal."),
          ("Floor", "teeth", "Alveolus and lateral hard palate", "Roots of premolars and molars."),
          ("Posterior", "fossae", "Infratemporal surface", "Pierced by posterior superior alveolar nerves."),
          ("Anterior", "access", "Facial surface", "Canine fossa lies here.")])
    _add("sinus_ch41_applied_anatomy", _svg_roots(),
         [("Closest root to floor?", "Second molar"), ("Puncture route in adults?", "Inferior meatus"), ("Puncture route in children?", "Middle meatus"), ("Unilateral epistaxis after extraction suggests?", "Breach of the lining")],
         "Tumour spread from the antrum",
         [("Roof", "eye", "Infraorbital anaesthesia, proptosis, diplopia", "As good as orbital floor involvement."),
          ("Floor", "mouth", "Palatal or sulcus swelling", "Teeth loosen and lose vitality."),
          ("Posterior", "nerves", "Molar gingiva and teeth numb", "Posterior superior alveolar nerves destroyed."),
          ("Anterolateral", "cheek", "Cheek swelling", "Thin walls erode early.")])
    _add("sinus_ch41_examination_radiology", _svg_om(),
         [("Best view for fluid level?", "OM 15 degrees"), ("Posterior walls?", "Submentovertex"), ("Normal lining thickness?", "1-2 mm"), ("Pansinusitis view?", "Occipitofrontal")],
         "Radiographs of the antrum",
         [("Occipitomental", "extraoral", "Fluid level and haziness", "Water's and Waldron, 1915."),
          ("Submentovertex", "extraoral", "Posterior walls", "With OM and lateral skull shows most margins."),
          ("Orthopantograph", "extraoral", "Odontogenic and mucosal cysts", "Routine detection."),
          ("Periapical and occlusal", "intraoral", "Roots and foreign bodies", "Separate intra-antral but extramucosal apices.")])
    _add("sinus_ch41_odontogenic_sinusitis", _svg_spread(),
         [("Commonest oral source?", "Periapical abscess, 15-20%"), ("Sinusitis of all sinuses?", "Pansinusitis"), ("Pain falls after?", "12-24 hours"), ("Extraction risk?", "Perforation and fistula")],
         "Causes of maxillary sinusitis",
         [("Infection", "1", "Periapical abscess, cold", "Commonest route from teeth."),
          ("Trauma", "2", "Fracture of floor and walls", "Blood and debris in the antrum."),
          ("Communication", "3", "Oroantral fistula", "Oral flora enters."),
          ("Foreign body", "4", "Displaced tooth or root", "Must be retrieved.")])
    _add("sinus_ch41_acute_sinusitis",
         _flow("Antral regimen, at least 5-7 days (OMS Reference p832-p833)", [("Rest and fluids", "bed rest, oral hygiene"), ("Antimicrobial", "erythromycin 6 hourly or amoxicillin 8 hourly, 5 days"), ("Decongestant", "ephedrine 0.5-1% or xylometazoline 0.1%"), ("Mucolytic", "benzoin steam inhalation"), ("Analgesic", "aspirin, paracetamol, ibuprofen"), ("Goal", "open ostium, ciliary drainage")]),
         [("Most valuable view?", "Water's view"), ("Amoxicillin dose?", "250-500 mg 8 hourly, 5 days"), ("Xylometazoline strength?", "0.1%"), ("Pain worse on?", "Bending down")],
         "Drugs in acute sinusitis",
         [("Antimicrobial", "5 days", "Erythromycin or amoxicillin", "250-500 mg."),
          ("Decongestant", "ostium", "Ephedrine, xylometazoline", "Shrink mucosa."),
          ("Mucolytic", "secretions", "Benzoin, menthol, camphor, steam", "8 hourly."),
          ("Analgesic", "pain", "NSAIDs", "Aspirin, paracetamol, ibuprofen.")])
    _add("sinus_ch41_chronic_sinusitis", _svg_trocar(),
         [("Cacosmia?", "Fetid odour with bad taste"), ("Chronic after?", "2 weeks"), ("Drainage route?", "Inferior meatus"), ("Root in antrum: first step?", "Retrieve it")],
         "Mucosal change in chronic sinusitis",
         [("Reversible", "early", "Oedema, thickening", "Recovers with conservative care."),
          ("Irreversible", "late", "Fibrosis, squamous metaplasia", "Cilia and mucous cells destroyed."),
          ("Polyposis", "late", "Multiple polyps", "Remove at operation.")])
    _add("sinus_ch41_oaf_definition_etiology", _svg_definition(),
         [("Fistula definition keyword?", "Epithelialized, pathological, unnatural"), ("Commonest cause?", "Extraction"), ("Commonest root?", "Palatal root of upper first molar"), ("Implant denture damage avoided by?", "Sinus lift")],
         "Causes of oroantral fistula",
         [("Extraction", "commonest", "Teeth near the floor", "Palatal root, third molar, lone molar."),
          ("Trauma", "force", "Middle third injury, gunshot", "May leave huge defects."),
          ("Surgery", "iatrogenic", "Maxillectomy, cyst, Caldwell-Luc", "Incision must lie on sound bone."),
          ("Disease", "destructive", "Malignancy, osteomyelitis, gumma", "Bone is destroyed.")])
    _add("sinus_ch41_oaf_clinical_features", _svg_es_ps(),
         [("Five Es: voice change is?", "Enhanced column of air"), ("Test for patency?", "Nose blowing test"), ("Polyp colour?", "Bluish red"), ("Persistence size?", "Over 4 mm wide or over 5 mm deep")],
         "Stage of the communication",
         [("Fresh", "5 Es", "Fluids, air, blood, voice, pain", "Seen as LA wears off."),
          ("Established", "5 Ps", "Discharge, drip, toxaemia, polyp", "Pain is now slight."),
          ("Silent", "wide", "Free drainage", "No sinusitis symptoms.")])
    _add("sinus_ch41_oaf_management",
         _flow("Management by time since injury (OMS Reference p838-p840)", [("Within 24 hours", "clean edges: close at once"), ("Displaced root", "surgery under GA"), ("After 24 hours", "defer about 3 weeks, antibiotics"), ("Discharge", "irrigate with warm saline"), ("Over 14 days", "chronic fistula"), ("Over 1 month", "enlarge, irrigate, then repair")]),
         [("Chronic fistula after?", "14 days"), ("Deferred closure after?", "About 3 weeks"), ("Penicillin V dose?", "250-500 mg 6 hourly"), ("Varnish pack named?", "Whitehead's")],
         "Temporary and definitive measures",
         [("Whitehead pack", "temporary", "Gauze over socket, mattress suture", "Benzoin, storax, tolu, iodoform."),
          ("Denture plate", "temporary", "Cover over gauze", "When repair is deferred."),
          ("Primary closure", "definitive", "Reduce walls and suture", "Ideal if recent.")])
    _add("sinus_ch41_buccal_flap", _svg_fistula_flap(),
         [("Buccal flap author?", "Von Rehrmann, 1936"), ("Excision margin?", "3-4 mm"), ("Modified flap de-epithelialization?", "1-2 mm"), ("Suture removal?", "7-10 days")],
         "Buccal flap variants",
         [("Rehrmann", "1936", "Advance with periosteal release", "Single layer."),
          ("Modified Rehrmann", "double", "De-epithelialized edge tucked under palate", "Vertical mattress then interrupted sutures.")])
    _add("sinus_ch41_palatal_flap", _svg_palatal(),
         [("Palatal flap author?", "Ashley, 1939"), ("Pedicle?", "Greater palatine artery"), ("Kruger modification?", "V excision of lesser curvature"), ("Combined flaps for?", "Large or failed defects")],
         "Choice of flap",
         [("Buccal", "usual", "Simple, broad base", "May shallow the sulcus in theory."),
          ("Palatal", "vascular", "Thick flap", "Spares vestibule, may kink."),
          ("Combined", "large", "Two layers", "For failed repair.")])
    _add("sinus_ch41_caldwell_luc", _svg_caldwell(),
         [("Entry point?", "Canine fossa"), ("Incision span?", "Canine to second molar"), ("Window size?", "Index finger"), ("Pack removal?", "5th day")],
         "Indications for Caldwell-Luc",
         [("Foreign body", "retrieval", "Root, tooth, antrolith", "Direct vision."),
          ("Infection", "lining", "Chronic polypoid sinusitis", "Lining sent for histology."),
          ("Trauma", "support", "Haematoma, ZMC with orbital floor", "Pack through the window."),
          ("Lesions", "removal", "Cysts, benign growths, impacted teeth", "Also with fistula closure.")])
    _add("sinus_ch41_fess",
         _flow("Anand and Panje types of FESS (OMS Reference p846)", [("Type I", "endoscopy and uncinectomy"), ("Type II", "plus bulla ethmoidectomy and frontal recess"), ("Type III", "plus maxillary antrostomy via natural ostium"), ("Type IV", "plus posterior ethmoidectomy"), ("Type V", "plus sphenoidectomy and stripping"), ("Aim", "restore mucociliary function")]),
         [("Aim of FESS?", "Restore mucociliary function"), ("1978 pioneers?", "Messerklinger and Wigand"), ("Type III adds?", "Antrostomy via natural ostium"), ("First step?", "Reflect middle turbinate medially")],
         "Anand and Panje types",
         [("Type I", "limited", "Uncinectomy", "Infundibular disease."),
          ("Type II", "anterior", "Bulla ethmoidectomy, frontal recess", "Anterior ethmoid disease."),
          ("Type III", "maxillary", "Antrostomy via natural ostium", "Maxillary sinusitis."),
          ("Type IV", "posterior", "Posterior ethmoidectomy", "Total ethmoid disease."),
          ("Type V", "pansinus", "Sphenoidectomy", "Sphenoid sinusitis, pansinusitis.")])


_setup()

SINUS_COMPARISONS.extend([
    {"id": "comp_sinus_communication_vs_fistula", "title": "Oroantral Communication versus Fistula",
     "table": [["Lining", "Not epithelialized", "Epithelialized"], ["Signs", "5 Es", "5 Ps"]]},
    {"id": "comp_sinus_buccal_vs_palatal", "title": "Buccal Advancement versus Palatal Rotation Flap",
     "table": [["Author", "Von Rehrmann 1936", "Ashley 1939"], ["Blood supply", "Broad base", "Greater palatine artery"]]},
])

SINUS_CHEAT_KEY_POINTS.append(
    "Maxillary sinus (Ch 41): 15-30 mL, ostium 3-6 mm in middle meatus; OAF 5 Es fresh and 5 Ps established; "
    "chronic fistula after 14 days; close within 24 hours or defer about 3 weeks; Rehrmann buccal flap, Ashley "
    "palatal flap, Caldwell-Luc through canine fossa (OMS Reference, p825-p847).")

SINUS_CHEAT_SECTIONS["ch41"] = {
    "title": "Maxillary Sinus (Ch 41): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Size and volume | **3.5 x 3.2 x 2.5 cm**, **15-30 mL** `[p825]` |
| Ostium | **3-6 mm**, middle meatus `[p825]` |
| Floor to root apices | About **1-1.25 cm**; closest **second molar** `[p826]` |
| Lining thickness | **1-2 mm**, up to **10-15 times** in sinusitis `[p831]` |
| Antral regimen | At least **5-7 days** `[p832]` |
| Chronic sinusitis | After **2 weeks** `[p833]` |
| Chronic fistula | More than **14 days** `[p838]` |
| Likely to persist | Over **4 mm** wide or **5 mm** deep `[p838]` |
| Delayed closure | After about **3 weeks** `[p840]` |
| Buccal flap | Von Rehrmann **1936** `[p840]` |
| Palatal flap | Ashley **1939** `[p843]` |
| Caldwell-Luc | **1893** and **1897** `[p843-p844]` |
| FESS types | Anand and Panje **I-V** `[p846]` |""",
}
