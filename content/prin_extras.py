# -*- coding: utf-8 -*-
"""
Support data for Section 1 (Principles of Oral Surgery): original inline SVG
schematics, flashcards, classification presets, comparison pairs and
cheat-sheet rows. Imported by diagrams_data.py, interactive_data.py and
cheat_sheet.py. No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _fc, _flow, _t, _b, _line, _GRN, _BLU, _AMB, _RED, _SLT

PRIN_SCHEMATICS = {}
PRIN_FLASHCARDS = {}
PRIN_PRESETS = {}
PRIN_COMPARISONS = []
PRIN_CHEAT_KEY_POINTS = []
PRIN_CHEAT_SECTIONS = {}


def _add(tid, svg, cards, preset_title, types):
    PRIN_SCHEMATICS[tid] = svg
    PRIN_FLASHCARDS[tid] = _fc(cards)
    PRIN_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


def _title(s):
    return _t(14, 18, s, 11, "#0f172a", weight="bold")


# ================================================================ Chapter 1
def _svg_scope():
    body = _title("Scope of oral and maxillofacial surgery (OMS Reference p21-p22)")
    spokes = [
        (14, 34, "Dentoalveolar", "impacted teeth, extractions", _AMB), (230, 34, "Implants", "and preprosthetic surgery", _AMB),
        (446, 34, "Pathology", "benign, premalignant, cancer", _RED), (14, 94, "Trauma", "Le Fort, jaws, eye socket", _RED),
        (446, 94, "Orthognathic", "jaw correction, sleep apnea", _BLU), (14, 154, "Cleft, craniofacial", "lip, palate, synostosis", _BLU),
        (446, 154, "TMJ and pain", "derangement, ankylosis", _GRN), (14, 214, "Salivary and sinus", "gland and antral disease", _GRN),
        (230, 214, "Infections", "life threatening spread", _RED), (446, 214, "Neurology, cosmetic", "neuralgia, facelift", _SLT),
    ]
    for x, y, head, sub, pal in spokes:
        body += _line(320, 140, x + 90, y + 20, arrow=False, color="#94a3b8")
        body += _b(x, y, 180, 40, [head, sub], pal, 9)
    body += _b(230, 112, 180, 56, ["ORAL AND", "MAXILLOFACIAL", "SURGERY"], _SLT, 10)
    return _svg(640, 268, body)


def _svg_refer():
    body = _title("The undergraduate decision: treat or refer (OMS Reference p23)")
    body += _b(230, 32, 180, 30, ["History and examination"], _SLT, 10)
    body += _line(320, 62, 320, 78)
    body += _b(200, 78, 240, 30, ["Critical analysis and diagnostic aids"], _SLT, 10)
    body += _line(320, 108, 320, 124)
    body += _b(230, 124, 180, 36, ["Sound diagnosis", "is it within my ability?"], _AMB, 10)
    body += _line(230, 142, 130, 180) + _line(410, 142, 510, 180)
    body += _t(150, 166, "yes", 10, "#15803d") + _t(474, 166, "no", 10, "#b91c1c")
    body += _b(30, 180, 210, 58, ["Treat under local anesthesia", "simple extraction, fractured root", "abscess drainage, biopsy"], _GRN, 9.5)
    body += _b(400, 180, 210, 58, ["Refer appropriately", "ethical and legal duty", "to the specialist"], _RED, 9.5)
    return _svg(640, 252, body)


_add("prin_ch01_definition_scope", _svg_scope(), [
    ("Define oral and maxillofacial surgery (AOMSI)", "Surgical branch correcting diseases, injuries and defects of head, neck, face, jaws"),
    ("Father of Dental Surgery (as printed)", "Andre Fouchard"),
    ("Postgraduate duration after BDS", "3 years"),
    ("Undergraduate minor procedures", "Apicoectomy, alveoloplasty"),
], "Scope Explorer", [
    ("Undergraduate", "BDS", "Simple exodontia | office emergencies", "Simple extractions, their complications, apicoectomy and alveoloplasty (p21)."),
    ("Postgraduate", "MDS, 3 years", "Outpatient and ward", "From complicated exodontia to face and jaw pathology (p22)."),
    ("Fellowships", "After MDS", "Subspecialty", "Head and neck oncology, cleft, cosmetic, craniofacial and pediatric, trauma (p22)."),
])
_add("prin_ch01_training_team", _svg_refer(), [
    ("Goal of undergraduate training", "Exodontia and minor oral surgery under LA"),
    ("Duty when not qualified", "Refer appropriately"),
    ("Distraction osteogenesis", "Bone elongation by gradual callus distraction"),
], "Team Approach Explorer", [
    ("Cleft team", "Lip and palate", "Plastic, pediatric surgeon, orthodontist, pedodontist, speech therapist", "Primary and secondary closure and later deformity correction (p24)."),
    ("Craniofacial core group", "Crouzon, Goldenhar", "Neurosurgeon, plastic, ENT", "Syndromic craniofacial abnormalities (p24)."),
    ("Polytrauma unit", "Trauma", "Orthopedic, general, plastic", "Shared care of the injured patient (p24)."),
])

PRIN_COMPARISONS.extend([
    {"id": "comp_prin_ug_vs_pg", "title": "Undergraduate versus Postgraduate Oral Surgery",
     "table": [["Cases", "Simple exodontia, minor surgery", "Face and jaw pathology"], ["Setting", "Dental chair", "Outpatient and ward"]]},
])
PRIN_CHEAT_KEY_POINTS.append(
    "Introduction (Ch 1): one of 9 dental specialties in India; MDS 3 years after BDS; a graduate who is not qualified to treat must refer (OMS Reference, p21-p23).")
PRIN_CHEAT_SECTIONS["ch01"] = {
    "title": "Introduction (Ch 1): Names",
    "content": """| Item | Fact (`OMS Reference`) |
|---|---|
| Definition body | **AOMSI** `[p21]` |
| Father of Dental Surgery | **Andre Fouchard** as printed `[p21]` |
| Asepsis; anesthesia; orthognathic; fractures | Lister; Wells; Bell; Gillie and Champy `[p21]` |
| Newer advance | Distraction osteogenesis `[p24]` |""",
}
