# -*- coding: utf-8 -*-
"""
Support data for Section 15 (Oral Malignancies): original inline SVG schematics,
flashcards, classification presets, comparison pairs and cheat-sheet rows.
Imported by diagrams_data.py, interactive_data.py and cheat_sheet.py.
No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _t, _b, _line, _fc, _flow, _AMB, _RED, _BLU, _GRN, _SLT

ONC_SCHEMATICS = {}
ONC_FLASHCARDS = {}
ONC_PRESETS = {}
ONC_COMPARISONS = []
ONC_CHEAT_KEY_POINTS = []
ONC_CHEAT_SECTIONS = {}

_INK = "#475569"
_MUC = "#fecdd3"


def _title(s):
    return _t(14, 18, s, 11, "#0f172a", weight="bold")


def _p(d, fill="none", stroke=_INK, width=1.6, dash=False):
    extra = ' stroke-dasharray="5,3"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{extra}/>'


def _lab(x, y, s, anchor="start", color="#334155", size=9, bold=False):
    return _t(x, y, s, size, color, anchor, "bold" if bold else "normal")


def _lead(x1, y1, x2, y2):
    return _line(x1, y1, x2, y2, arrow=False, color="#64748b")


def _mouth(x, y):
    """Open mouth, about 220 by 200, top-left at (x, y)."""
    out = _p(f"M{x} {y + 100} Q{x + 10} {y} {x + 110} {y} Q{x + 210} {y} {x + 220} {y + 100} "
             f"Q{x + 210} {y + 200} {x + 110} {y + 200} Q{x + 10} {y + 200} {x} {y + 100} Z", _MUC, "#9f1239", 2.5)
    out += _p(f"M{x + 60} {y + 62} Q{x + 85} {y + 40} {x + 110} {y + 62} Q{x + 135} {y + 40} {x + 160} {y + 62}", "none", "#9f1239")
    out += _p(f"M{x + 104} {y + 55} Q{x + 110} {y + 82} {x + 116} {y + 55}", "#fb7185", "#9f1239")
    out += _p(f"M{x + 60} {y + 175} Q{x + 55} {y + 95} {x + 110} {y + 95} Q{x + 165} {y + 95} {x + 160} {y + 175} Z", "#fda4af", "#9f1239")
    for i in range(7):
        out += f'<rect x="{x + 46 + i * 19}" y="{y + 14}" width="14" height="15" rx="4" fill="#ffffff" stroke="#64748b"/>'
        out += f'<rect x="{x + 46 + i * 19}" y="{y + 175}" width="14" height="13" rx="4" fill="#ffffff" stroke="#64748b"/>'
    return out


def _add(tid, svg, cards, preset_title, types):
    """Register one topic: schematic, flashcards and a classification explorer."""
    ONC_SCHEMATICS[tid] = svg
    ONC_FLASHCARDS[tid] = _fc(cards)
    ONC_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


# ================================================================ Chapter 47
def _svg_risk():
    body = _title("Malignant transformation risk (OMS Reference p987-p999)")
    rows = [("Erythroplakia", 50, "up to 50%", "#b91c1c"), ("Speckled leukoplakia", 20, "20%", "#ea580c"),
            ("Submucous fibrosis", 13, "7-13%", "#d97706"), ("Leukoplakia overall", 6, "3-6%", "#ca8a04"),
            ("Lichen planus", 0.4, "0.4%", "#15803d")]
    for i, (name, val, text, col) in enumerate(rows):
        y = 36 + i * 36
        w = max(4, val * 7.4)
        body += _lab(150, y + 16, name, "end", bold=True)
        body += f'<rect x="160" y="{y}" width="{w}" height="24" rx="4" fill="{col}"/>'
        body += _lab(170 + w, y + 16, text, bold=True)
    body += _lab(14, 232, "Lesions: leukoplakia, erythroplakia, reverse smoker's palate. Conditions: OSMF, lichen planus, EB, DLE, sideropenic dysphagia.")
    return _svg(640, 244, body)


def _svg_histology():
    body = _title("Histology grades of leukoplakia (OMS Reference p988-p989)")
    for i, (name, sub) in enumerate((("Hyperkeratosis", "thick keratin, orderly cells"), ("Dysplasia", "drop shaped pegs, mitoses"), ("Carcinoma in situ", "full change, membrane intact"))):
        x = 20 + i * 208
        body += f'<rect x="{x}" y="50" width="190" height="{26 if i == 0 else 10}" fill="#fde68a" stroke="#92400e"/>'
        top = 76 if i == 0 else 60
        pegs = f"M{x} {top} L{x + 190} {top} L{x + 190} 140"
        if i == 0:
            pegs += f" Q{x + 160} 165 {x + 130} 140 Q{x + 95} 165 {x + 60} 140 Q{x + 30} 165 {x} 140 Z"
        else:
            pegs += f" L{x + 150} 135 Q{x + 160} 185 {x + 135} 178 Q{x + 118} 165 {x + 128} 135 L{x + 70} 138 Q{x + 82} 190 {x + 52} 182 Q{x + 34} 168 {x + 50} 138 L{x} 140 Z"
        body += _p(pegs, "#fbcfe8", "#9d174d")
        for r in range(3):
            for c in range(8):
                rad = 4 if i == 0 else 3 + ((r * 3 + c * 5) % 4)
                colour = "#7c3aed" if i == 0 or (i == 1 and r == 0) else "#4c1d95"
                body += f'<circle cx="{x + 14 + c * 23 + (r % 2) * 5}" cy="{90 + r * 18}" r="{rad}" fill="{colour}"/>'
        body += _p(f"M{x} 196 L{x + 190} 196", stroke="#0f766e", width=3)
        body += _lab(x + 95, 215, name, "middle", "#0f172a", 10, True) + _lab(x + 95, 228, sub, "middle")
    body += _lab(14, 248, "Green line: basement zone. No invasion of connective tissue in any of these three.")
    return _svg(640, 258, body)


def _svg_leuko_mx():
    return _flow("Leukoplakia management (OMS Reference p990)", [("1 Cause", "stop tobacco, smooth sharp tooth or denture"), ("2 Type and site", "clinical and histological subtype"), ("3 Low risk", "homogeneous buccal or palatal: follow up"), ("4 High risk", "speckled, floor, lip, tongue, dysplasia"), ("5 Medical", "bleomycin, beta carotene, vitamin A"), ("6 Excise", "scalpel 2-4 mm, laser or cryotherapy")])


def _svg_red():
    body = _title("Commonest sites of erythroplakia (OMS Reference p992)")
    body += _mouth(210, 40)
    for cx, cy, rx, ry in ((265, 100, 16, 10), (320, 212, 30, 8), (285, 180, 11, 18), (320, 98, 18, 8)):
        body += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#dc2626" opacity="0.85"/>'
    body += _lead(320, 92, 180, 70) + _lab(176, 70, "soft palate", "end", bold=True)
    body += _lead(262, 102, 180, 110) + _lab(176, 112, "tonsillar fauces", "end", bold=True)
    body += _lead(282, 184, 180, 170) + _lab(176, 172, "ventral tongue", "end", bold=True)
    body += _lead(340, 214, 460, 214) + _lab(464, 216, "floor of mouth", bold=True)
    body += _lab(464, 90, "Bright red, velvety") + _lab(464, 106, "0.02%, 6th-7th decade") + _lab(464, 122, "Severe dysplasia or CIS")
    return _svg(640, 255, body)


def _svg_osmf_path():
    body = _title("Pathogenesis of submucous fibrosis (OMS Reference p993)")
    body += _b(230, 30, 180, 30, ["Areca nut"], _RED, 11)
    cols = [(30, "Arecoline", ["hydrolysed (lime)", "to arecaidine"], ["more collagen made,", "less broken down"]),
            (235, "Tannins, catechins", ["collagen cross linked", "and stabilized"], ["collagenase cannot", "degrade it"]),
            (440, "High copper", ["soluble copper rises", "in saliva"], ["fibroblasts grow"])]
    for x, head, mid, low in cols:
        body += _line(320, 62, x + 85, 80)
        body += _b(x, 82, 170, 28, [head], _AMB, 10) + _line(x + 85, 110, x + 85, 126)
        body += _b(x, 128, 170, 34, mid, _BLU, 9) + _line(x + 85, 162, x + 85, 178)
        body += _b(x, 180, 170, 34, low, _SLT, 9) + _line(x + 85, 214, 320, 236)
    body += _b(230, 238, 180, 30, ["Increased fibrosis"], _RED, 11)
    return _svg(640, 280, body)


def _svg_khanna():
    body = _title("Khanna and Andrade groups (OMS Reference p995-p996)")
    steps = [("I", "no limitation", "burning, stomatitis"), ("II", "26-35 mm", "marble mucosa, bands"), ("III", "15-25 mm", "trismus, pillar bands"),
             ("IVA", "under 15 mm", "severe trismus"), ("IVB", "leukoplakia or SCC", "most advanced")]
    pals = [_GRN, _BLU, _AMB, _RED, _RED]
    for i, (g, mm, note) in enumerate(steps):
        x = 14 + i * 124
        y = 40 + i * 28
        body += _b(x, y, 118, 60, ["Group " + g, mm, note], pals[i], 9)
    body += _line(20, 120, 500, 232, color="#b91c1c") + _lab(230, 205, "disease advances", bold=True)
    return _svg(640, 250, body)


def _setup():
    _add("onc_ch47_classification", _svg_risk(),
         [("WHO year?", "1972"), ("Highest risk lesion?", "Erythroplakia"), ("Overall progression?", "2.7-17.5%"), ("High risk sites?", "Floor, tongue, lip")],
         "Lesions and conditions",
         [("Lesion", "local", "Leukoplakia, erythroplakia, reverse smoker's palate", "Cancer arises in the altered tissue."),
          ("Condition", "general", "OSMF, lichen planus, EB, DLE, sideropenic dysphagia", "Raised risk anywhere in the mouth.")])
    _add("onc_ch47_leukoplakia", _svg_histology(),
         [("Commonest type?", "Homogeneous"), ("Speckled risk?", "20%"), ("Scrapable?", "No"), ("Cracked mud?", "Homogeneous")],
         "Clinical types",
         [("Homogeneous", "commonest", "Uniform white plaque", "Cracked mud look."),
          ("Verrucous", "least common", "Finger like projections", "Wrinkled surface."),
          ("Speckled", "high risk", "White nodules on red", "Burning; 20% transform."),
          ("Proliferative verrucous", "highest", "Multisite, female", "HPV and Candida.")])
    _add("onc_ch47_leukoplakia_mx", _svg_leuko_mx(),
         [("Antifungal course?", "2 weeks"), ("Excision depth?", "2-4 mm"), ("Cryo cycle?", "1.5-2 min, thaw 2 min"), ("Vitamin A prevents cancer?", "No")],
         "Treatment choices",
         [("Observe", "low risk", "Homogeneous, not at high risk site", "Habit counselling."),
          ("Medical", "adjunct", "Antioxidants, bleomycin, interferon", "Variable remission."),
          ("Excision", "definitive", "Scalpel or laser", "Gives histology."),
          ("Cryotherapy", "destructive", "No specimen", "Margin uncertain.")])
    _add("onc_ch47_erythroplakia", _svg_red(),
         [("Colour and texture?", "Bright red velvety"), ("Incidence?", "0.02%"), ("Forms?", "Homogeneous, speckled"), ("Differential?", "Atrophic candidiasis, erosive LP")],
         "Forms",
         [("Homogeneous", "velvety", "Red surface", "Uniform."),
          ("Speckled", "mixed", "White keratotic nodules", "On red base.")])
    _add("onc_ch47_osmf", _svg_osmf_path(),
         [("Main cause?", "Areca nut"), ("Metal involved?", "Copper"), ("First site?", "Buccal mucosa"), ("Transformation?", "7-13%")],
         "Areca constituents",
         [("Arecoline", "alkaloid", "Becomes arecaidine", "Stimulates fibroblasts."),
          ("Tannins and catechins", "polyphenols", "Cross link collagen", "Resists collagenase."),
          ("Copper", "metal", "Raised in saliva", "Fibroblast growth.")])
    _add("onc_ch47_osmf_staging", _svg_khanna(),
         [("Group II opening?", "26-35 mm"), ("Group III?", "15-25 mm"), ("Group IVA?", "Under 15 mm"), ("Histology staging by?", "Pindborg and Sirsat")],
         "Classification systems",
         [("Desa 1957", "clinical", "Stomatitis, fibrosis, sequelae", "Three stages."),
          ("Pindborg and Sirsat 1966", "histology", "Very early to advanced", "Four stages."),
          ("Pindborg 1989", "clinical", "Stomatitis, fibrosis, sequelae", "Three stages."),
          ("Khanna and Andrade 1995", "surgical", "I, II, III, IVA, IVB", "Interincisal distance.")])
    _add("onc_ch47_osmf_management",
         _flow("Submucous fibrosis treatment (OMS Reference p996)", [("1 Habit", "stop areca nut and tobacco, nutrition"), ("2 Early", "intralesional steroid, hyaluronidase, antioxidants"), ("3 Advanced", "excise fibrous bands"), ("4 Cover", "graft, fat pad, collagen, flaps"), ("5 Extra release", "myotomy, coronoidectomy, third molars"), ("6 After", "physiotherapy and long follow up")]),
         [("Mainstay of surgery?", "Band excision"), ("Fat used?", "Buccal fat pad"), ("Free flap?", "Radial forearm"), ("Prevent relapse?", "Physiotherapy")],
         "Interposition options",
         [("Skin graft", "graft", "Split thickness", "Simple cover."),
          ("Local flaps", "flap", "Nasolabial, tongue, palatal island, temporalis", "Vascular cover."),
          ("Buccal fat pad", "local", "Pedicled fat", "Fig. 47.9."),
          ("Collagen", "membrane", "Resorbable", "Fig. 47.8.")])
    _add("onc_ch47_lichen_planus",
         _flow("Lichen planus treatment by form (OMS Reference p999)", [("Hypertrophic, silent", "observe"), ("Mild symptoms", "5% lignocaine, benzydamine rinse"), ("Atrophic", "topical steroid in orabase, diazepam 5 mg"), ("Severe or bullous", "add prednisolone 20 mg BD 5 days, taper"), ("Stubborn", "intralesional betamethasone 4 mg/mL"), ("Refractory", "scalpel, cryoprobe or laser")]),
         [("Grinspan triad?", "HT, DM, LP"), ("Striae name?", "Wickham"), ("Trauma lesions?", "Koebner"), ("Transformation?", "0.4%")],
         "Forms",
         [("Hypertrophic", "commonest look", "White striae", "Non-scrapable."),
          ("Atrophic or erosive", "symptomatic", "Erosions, desquamative gingivitis", "More prone to cancer."),
          ("Bullous", "least common", "Bulla with striae", "Ruptures easily.")])


_setup()

ONC_COMPARISONS.extend([
    {"id": "comp_onc_leuko_vs_erythro", "title": "Leukoplakia versus Erythroplakia",
     "table": [["Colour", "White patch", "Red velvety patch"], ["Transformation", "3-6%", "Up to 50%"]]},
    {"id": "comp_onc_lp_vs_lichenoid", "title": "Lichen Planus versus Lichenoid Reaction",
     "table": [["Cause", "Unknown, immunologic", "Drug, metal, flavouring"], ["After removal", "Persists", "Resolves"]]},
])

ONC_CHEAT_KEY_POINTS.append(
    "Premalignancy (Ch 47): erythroplakia up to 50%, speckled leukoplakia 20%, OSMF 7-13%, leukoplakia 3-6%, "
    "lichen planus 0.4%; high risk floor of mouth, tongue, lip (OMS Reference, p987-p999).")

ONC_CHEAT_SECTIONS["ch47"] = {
    "title": "Premalignancy (Ch 47): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| WHO classification | **1972** `[p987]` |
| Leukoplakia in India | **0.2-4.9%**, 35-45 years `[p988]` |
| Excision depth | About **2-4 mm** `[p990]` |
| Erythroplakia | **0.02%**, 6th-7th decade `[p992]` |
| OSMF first described | Joshi et al. **1950** `[p992]` |
| Khanna and Andrade | **26-35**, **15-25**, **under 15 mm** `[p996]` |
| Grinspan | **1966**: hypertension, diabetes, lichen planus `[p998]` |""",
}
