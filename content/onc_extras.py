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


# ================================================================ Chapter 48
def _svg_subsites():
    body = _title("Subsites of the oral cavity (OMS Reference p1001-p1002)")
    body += _mouth(210, 40)
    items = [(320, 46, "upper lip mucosa", 180, 40, "end"), (262, 62, "upper alveolar ridge", 180, 72, "end"),
             (232, 140, "buccal mucosa", 180, 120, "end"), (246, 182, "retromolar trigone", 180, 165, "end"),
             (320, 82, "hard palate", 460, 66, "start"), (336, 150, "anterior 2/3 tongue", 460, 112, "start"),
             (318, 214, "floor (under tongue)", 460, 158, "start"), (366, 222, "lower alveolar ridge", 460, 204, "start")]
    for px, py, name, tx, ty, anchor in items:
        body += f'<circle cx="{px}" cy="{py}" r="4" fill="#9f1239"/>'
        if anchor == "end":
            body += _lead(px, py, tx + 4, ty) + _lab(tx, ty + 3, name, "end", bold=True)
        else:
            body += _lead(px, py, tx - 4, ty) + _lab(tx, ty + 3, name, bold=True)
    return _svg(640, 255, body)


def _svg_nodes_spread():
    return _flow("First echelon nodes by primary (OMS Reference p1003)", [("Tongue, floor, ridges", "ipsilateral submandibular, jugulodigastric, middle deep cervical"), ("Retromolar trigone", "submandibular, jugulodigastric, upper and middle deep cervical"), ("Lip and tongue", "submental and submandibular"), ("Midline lesions", "both sides"), ("Deep jugular chain", "downwards node to node"), ("Finally", "towards mediastinal nodes")])


def _svg_tnm():
    body = _title("Stage grouping, M0 (OMS Reference p1005)")
    cols = ["N0", "N1", "N2", "N3"]
    rows = [("Tis", ["0", "-", "-", "-"]), ("T1", ["I", "III", "IVA", "IVB"]), ("T2", ["II", "III", "IVA", "IVB"]),
            ("T3", ["III", "III", "IVA", "IVB"]), ("T4a", ["IVA", "IVA", "IVA", "IVB"]), ("T4b", ["IVB", "IVB", "IVB", "IVB"])]
    fill = {"0": "#f1f5f9", "I": "#dcfce7", "II": "#bbf7d0", "III": "#fef3c7", "IVA": "#fed7aa", "IVB": "#fecaca", "-": "#f8fafc"}
    for i, c in enumerate(cols):
        body += _lab(175 + i * 110, 40, c, "middle", "#0f172a", 11, True)
    for r, (t, vals) in enumerate(rows):
        y = 50 + r * 30
        body += _lab(100, y + 19, t, "middle", "#0f172a", 11, True)
        for i, v in enumerate(vals):
            x = 125 + i * 110
            body += f'<rect x="{x}" y="{y}" width="100" height="26" rx="4" fill="{fill[v]}" stroke="#64748b"/>'
            body += _lab(x + 50, y + 18, v, "middle", "#0f172a", 11, True)
    body += _lab(14, 252, "Any T, any N, M1 = stage IVC. T1 2 cm or less; T2 over 2 and under 4; T3 over 4 cm.", bold=True)
    return _svg(640, 264, body)


def _svg_margins():
    body = _title("Marginal mandibulectomy cuts (OMS Reference p1007)")

    def section(x):
        return _p(f"M{x + 40} 60 Q{x + 90} 40 {x + 110} 80 Q{x + 130} 170 {x + 95} 210 Q{x + 60} 230 {x + 40} 200 Q{x + 20} 140 {x + 40} 60 Z", "#f5e6c8", "#92400e", 2)

    body += section(20) + _p("M45 110 L140 110", stroke="#b91c1c", width=3, dash=True)
    body += section(230) + _p("M320 60 L300 160 L355 160", stroke="#b91c1c", width=3, dash=True)
    body += section(440) + _p("M490 50 L505 160 L455 160", stroke="#b91c1c", width=3, dash=True)
    body += _lab(95, 245, "Horizontal (alveolectomy)", "middle", bold=True)
    body += _lab(305, 245, "Lingual plate excision", "middle", bold=True)
    body += _lab(515, 245, "Buccal plate excision", "middle", bold=True)
    body += _lab(14, 268, "Cross sections, lingual side to the right (schematic). Keep at least 1 cm of mandible; bone margin 0.5-1 cm.")
    return _svg(640, 280, body)


def _svg_recon():
    body = _title("Mandibular reconstruction (OMS Reference p1012)")
    body += _p("M80 60 Q90 190 200 215 Q320 240 440 215 Q550 190 560 60", stroke="#e7c88f", width=34)
    body += _p("M215 218 Q320 238 425 218", stroke="#f8fafc", width=36)
    for d in ("M216 217 L274 227", "M281 229 L359 229", "M366 227 L424 217"):
        body += _p(d, stroke="#b45309", width=22)
    body += _lead(320, 242, 320, 262) + _lab(320, 276, "anterior defect: free fibula in contoured segments", "middle", bold=True)
    body += _lead(100, 140, 170, 120) + _lab(176, 118, "lateral defect: soft tissue flap", bold=True)
    body += _lab(176, 131, "(pectoralis major) and guide bite")
    body += _lab(320, 60, "fibula up to 25 cm", "middle") + _lab(320, 76, "other donors: radius, scapula, ilium", "middle")
    return _svg(640, 288, body)


def _svg_levels():
    body = _title("Neck lymph node levels (OMS Reference p1013-p1014)")
    body += _p("M160 40 Q300 30 330 70 L340 100 Q420 130 470 260 L150 260 Q190 190 170 130 Q140 120 130 90 L160 40 Z", "#fde6d2")
    body += _p("M330 80 L380 100 L285 255 L235 255 Z", "#fecaca", "#b91c1c")
    body += _p("M170 130 L330 85", stroke="#475569", width=2)
    body += _p("M200 190 L420 215", stroke="#475569", width=1.5, dash=True)
    body += _p("M250 135 L380 142", stroke="#475569", width=1.5, dash=True)
    for x, y, s in ((180, 135, "IA"), (235, 122, "IB"), (318, 115, "II"), (292, 175, "III"), (262, 228, "IV"), (385, 205, "V"), (210, 215, "VI")):
        body += f'<circle cx="{x}" cy="{y}" r="13" fill="#ffffff" stroke="#0f172a"/>' + _lab(x, y + 4, s, "middle", "#0f172a", 10, True)
    body += _lead(380, 142, 470, 130) + _lab(474, 132, "carotid bifurcation (II / III)")
    body += _lead(420, 215, 480, 185) + _lab(484, 186, "omohyoid (III / IV)")
    body += _lead(360, 105, 470, 90) + _lab(474, 92, "sternocleidomastoid")
    body += _lab(14, 280, "Oral cancer: levels I-III at highest early risk. VII is upper mediastinal. IA submental, IB submandibular.")
    return _svg(640, 292, body)


def _svg_incisions():
    body = _title("Skin incisions for neck dissection (OMS Reference p1015)")
    for i, name in enumerate(("MacFee", "Triradiate", "Hayes Martin")):
        x = 20 + i * 208
        body += _p(f"M{x + 60} 40 Q{x + 140} 45 {x + 135} 100 L{x + 140} 150 Q{x + 160} 180 {x + 185} 225 L{x + 15} 225 Q{x + 50} 170 {x + 45} 130 Q{x + 15} 120 {x + 30} 85 Q{x + 30} 45 {x + 60} 40 Z", "#fde6d2")
        if i == 0:
            body += _p(f"M{x + 50} 140 Q{x + 95} 175 {x + 145} 140", stroke="#b91c1c", width=2.5)
            body += _p(f"M{x + 40} 195 Q{x + 100} 215 {x + 165} 190", stroke="#b91c1c", width=2.5)
        elif i == 1:
            body += _p(f"M{x + 45} 125 L{x + 100} 160 L{x + 150} 120 M{x + 100} 160 L{x + 105} 222", stroke="#b91c1c", width=2.5)
        else:
            body += _p(f"M{x + 45} 125 L{x + 100} 148 L{x + 150} 120 M{x + 100} 148 L{x + 100} 188 L{x + 65} 222 M{x + 100} 188 L{x + 140} 222", stroke="#b91c1c", width=2.5)
        body += _lab(x + 100, 245, name, "middle", "#0f172a", 10, True)
    return _svg(640, 256, body)


def _setup48():
    _add("onc_ch48_etiology", _svg_subsites(),
         [("SCC share?", "92%"), ("Indian oral cancer?", "Gingivo-buccal"), ("Carcinogen?", "Nitrosamines"), ("HPV types?", "16, 18")],
         "Risk factors",
         [("Tobacco", "major", "Smoked and chewed", "Nitrosamines."),
          ("Alcohol", "major", "Solvent and irritant", "Synergistic."),
          ("HPV", "viral", "16 and 18", "Mainly oropharynx."),
          ("Chronic trauma", "local", "Sharp teeth, dentures", "Contributory.")])
    _add("onc_ch48_spread", _svg_nodes_spread(),
         [("Trismus of recent onset?", "Infratemporal fossa"), ("Minimum test?", "Biopsy"), ("Scrape cytology role?", "None"), ("Bilateral spread from?", "Midline lesions")],
         "Routes",
         [("Local", "infiltration", "Soft tissue, nerve, vessel, bone", "Direct."),
          ("Lymphatic", "nodes", "Submandibular and jugular", "Commonest route."),
          ("Blood", "distant", "Distant organs", "Late.")])
    _add("onc_ch48_staging", _svg_tnm(),
         [("T2 size?", "Over 2, under 4 cm"), ("N3?", "Over 6 cm"), ("IVC?", "M1"), ("Best bone sensitivity?", "SPECT")],
         "Stage groups",
         [("I-II", "early", "T1-T2 N0", "Single modality."),
          ("III-IVA", "operable", "T3, N1-N2, T4a", "Combined."),
          ("IVB-IVC", "inoperable", "T4b, N3, M1", "Palliative.")])
    _add("onc_ch48_early",
         _flow("Treatment by stage (OMS Reference p1006)", [("Stage I, II", "single modality: surgery preferred"), ("Stage III, IVA", "surgery plus radiotherapy, with or without chemotherapy"), ("Stage IVB, IVC", "palliative RT or CT"), ("Poor status", "symptomatic care"), ("Brachytherapy", "under 3 cm, superficial, away from bone"), ("PORT neck", "nodes, extracapsular, perineural, residual")]),
         [("Choice in early cancer?", "Surgery"), ("Brachytherapy size?", "Under 3 cm"), ("RT bone risk?", "Osteoradionecrosis"), ("T1 implant control?", "86%")],
         "Modalities",
         [("Surgery", "preferred", "Fast, repeatable", "Cost effective."),
          ("External beam", "outside", "Telecobalt or linac", "Prolonged."),
          ("Brachytherapy", "interstitial", "Catheters", "Spares bone and glands.")])
    _add("onc_ch48_resection", _svg_margins(),
         [("Margin?", "1 cm"), ("Keep mandible?", "1 cm"), ("Inoperable sign?", "Fixed nodes"), ("Edentulous jaw?", "Contraindication to marginal")],
         "Approaches",
         [("Peroral", "small", "Anterior lesions", "No incision outside."),
          ("Lip split", "cheek flap", "Posterior gingivobuccal", "With marginal mandibulectomy."),
          ("Pull through", "tongue", "Posterior margin issue", "Through the neck."),
          ("Mandibulotomy", "access", "Median or paramedian", "Lateral margin.")])
    _add("onc_ch48_reconstruction", _svg_recon(),
         [("Workhorse flap?", "Fibula"), ("Length?", "Up to 25 cm"), ("Lateral defect flap?", "Pectoralis major"), ("Aim?", "Like with like")],
         "Donor options",
         [("Fibula", "preferred", "Over 90% of cases", "Long, contourable."),
          ("Radius", "alternative", "Osteocutaneous", "Forearm."),
          ("Scapula", "alternative", "Osteocutaneous", "Back."),
          ("Iliac", "alternative", "Osteocutaneous", "Hip.")])
    _add("onc_ch48_neck", _svg_levels(),
         [("Submental level?", "IA"), ("III lower border?", "Omohyoid"), ("Levels at risk?", "I-III"), ("Thickness cut off?", "4 mm")],
         "Levels",
         [("I", "submental and submandibular", "IA and IB", "Floor and ridge drainage."),
          ("II-IV", "jugular chain", "Upper, middle, lower", "Skull base to clavicle."),
          ("V", "posterior", "Posterior triangle", "Less often involved."),
          ("VI-VII", "central", "Anterior and mediastinal", "Extended.")])
    _add("onc_ch48_neck_dissection", _svg_incisions(),
         [("RND sacrifices?", "SAN, SCM, IJV"), ("Oral SND?", "I-III"), ("Old MRND types?", "Not used"), ("Double Y incision?", "Hayes Martin")],
         "Types",
         [("Radical", "I-V", "All three removed", "Gross involvement."),
          ("Modified radical", "I-V", "Structures preserved and named", "N positive."),
          ("Selective", "I-III", "All preserved", "Staging."),
          ("Extended", "more", "Extra structures", "Special cases.")])
    _add("onc_ch48_adjuvant",
         _flow("Adjuvant therapy, stage III and IV after surgery (OMS Reference p1016)", [("High risk", "T4, multiple nodes, perinodal spread, positive margins"), ("Give", "concurrent cisplatin with RT"), ("Dose", "100 mg/m2 3 weekly or 30-40 weekly"), ("Low risk", "radiotherapy alone"), ("Dose", "57-60 Gy, 30 fractions, 6 weeks"), ("Dentist", "prophylaxis, fluoride, extractions before RT")]),
         [("Drug?", "Cisplatin"), ("RT alone dose?", "57-60 Gy"), ("Prognosis depends on?", "Stage"), ("Before RT?", "Extract hopeless teeth")],
         "Dentist's roles",
         [("Detect", "prevention", "Full mouth examination", "Tobacco cessation."),
          ("Prepare", "before therapy", "Prophylaxis, fluoride, extractions", "Splint impressions."),
          ("Rehabilitate", "after", "Prostheses, implants", "Oral health education.")])


_setup()
_setup48()

ONC_CHEAT_KEY_POINTS.append(
    "Oral cancer (Ch 48): 92% squamous cell; margin 1 cm; levels I-III at risk; fibula for mandible; high risk gets "
    "cisplatin chemoradiotherapy (OMS Reference, p1001-p1016).")

ONC_CHEAT_SECTIONS["ch48"] = {
    "title": "Oral Cancer (Ch 48): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Squamous cell share | **92%** `[p1001]` |
| Margin | **1 cm**; under **0.5 cm** compromised `[p1007]` |
| T1, T2, T3 | **2 cm or less**, **over 2 to under 4**, **over 4 cm** `[p1005]` |
| N1, N3 | **under 3 cm**, **over 6 cm** `[p1005-p1006]` |
| Fibula | Up to **25 cm**, over **90%** of cases `[p1012]` |
| Cisplatin | **100 mg/m2** 3 weekly or **30-40** weekly `[p1016]` |
| Adjuvant RT | **57-60 Gy**, 30 fractions `[p1016]` |
| Survival 5 year | I-II **31-100%**, III-IV **7-41%** `[p1016]` |""",
}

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
