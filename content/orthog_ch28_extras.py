# -*- coding: utf-8 -*-
"""Chapter 28 (Distraction Osteogenesis): diagrams, flashcards, presets, cheat rows.
Loaded at the end of orthog_extras.py. Original inline SVG only."""
from content.orthog_extras import (
    _add, _flow, _svg, _t, _b, _line, _title, _path, _dot, _GRN, _BLU, _AMB, _RED, _SLT,
    ORTHOG_COMPARISONS, ORTHOG_CHEAT_KEY_POINTS, ORTHOG_CHEAT_SECTIONS,
)


def _bar(x, y, w, fill="#ffffff"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="6" fill="{fill}" stroke="#475569" stroke-width="1.8"/>'


def _svg_phases():
    body = _title("Phases of distraction (OMS Reference p482)")
    for i, (name, sub, gap, pal) in enumerate((("Latency", "3 to 5 days, callus", 6, _AMB), ("Distraction", "1 mm per day", 44, _RED), ("Consolidation", "6 to 12 weeks", 44, _GRN))):
        x = 14 + i * 210
        fill = "#fde68a" if i < 2 else "#cbd5e1"
        body += _bar(x, 56, 70) + _bar(x + 70 + gap, 56, 70)
        body += f'<rect x="{x+70}" y="60" width="{gap}" height="26" fill="{fill}"/>'
        if i == 1:
            body += _line(x + 150, 42, x + 196, 42)
        body += _b(x + 4, 112, 188, 40, [name, sub], pal, 9.5)
    return _svg(640, 166, body)


def _svg_types():
    body = _title("Monofocal, bifocal, trifocal (OMS Reference p483)")
    body += _t(14, 58, "Monofocal", 10, "#0f172a", weight="bold")
    body += _bar(130, 40, 200) + _bar(366, 40, 200) + '<rect x="330" y="44" width="36" height="26" fill="#fde68a"/>'
    body += _line(380, 90, 430, 90)
    body += _t(14, 138, "Bifocal", 10, "#0f172a", weight="bold")
    body += _bar(130, 120, 110) + '<rect x="240" y="124" width="60" height="26" fill="#fde68a"/>' + _bar(300, 120, 70, "#bae6fd") + _bar(490, 120, 80)
    body += _line(380, 137, 470, 137)
    body += _t(14, 218, "Trifocal", 10, "#0f172a", weight="bold")
    body += _bar(130, 200, 70) + _bar(240, 200, 60, "#bae6fd") + _bar(400, 200, 60, "#bae6fd") + _bar(500, 200, 70)
    body += _line(304, 217, 342, 217) + _line(396, 217, 358, 217)
    body += _t(320, 256, "blue: transport disk; yellow: regenerate", 9, "#0f172a", "middle")
    return _svg(640, 270, body)


def _svg_regenerate():
    body = _title("Zones of the regenerate (OMS Reference p483-p484)")
    body += '<rect x="40" y="50" width="130" height="90" fill="#e2e8f0" stroke="#475569" stroke-width="1.8"/>'
    body += '<rect x="470" y="50" width="130" height="90" fill="#e2e8f0" stroke="#475569" stroke-width="1.8"/>'
    body += '<rect x="170" y="50" width="90" height="90" fill="#bbf7d0" stroke="#15803d"/>'
    body += '<rect x="380" y="50" width="90" height="90" fill="#bbf7d0" stroke="#15803d"/>'
    body += '<rect x="260" y="50" width="120" height="90" fill="#fef3c7" stroke="#b45309"/>'
    for y in (66, 82, 98, 114, 128):
        body += _path(f"M180 {y} L460 {y}", "#64748b", 0.9, dash=True)
    body += _b(30, 160, 150, 34, ["Bone end"], _SLT, 9.5)
    body += _b(190, 160, 130, 46, ["Primary", "mineralization front"], _GRN, 9.5)
    body += _b(330, 160, 130, 46, ["Central fibrous", "interzone"], _AMB, 9.5)
    body += _b(470, 160, 150, 46, ["Blood flow up", "8 to 10 times"], _RED, 9.5)
    return _svg(640, 220, body)


def _svg_distractor():
    body = _title("Distractor: nut, bolt and rod (OMS Reference p484)")
    body += '<rect x="60" y="120" width="220" height="70" rx="10" fill="#ffffff" stroke="#475569" stroke-width="2"/>'
    body += '<rect x="360" y="120" width="220" height="70" rx="10" fill="#ffffff" stroke="#475569" stroke-width="2"/>'
    body += '<rect x="280" y="128" width="80" height="54" fill="#fde68a"/>'
    body += _path("M190 92 L470 92", "#0f172a", 7)
    for x in range(286, 356, 9):
        body += _path(f"M{x} 85 L{x+5} 99", "#f8fafc", 2)
    for x in (190, 230, 410, 450):
        body += _path(f"M{x} 92 L{x} 150", "#334155", 3) + _dot(x, 150, "#334155", 5)
    body += '<rect x="470" y="80" width="26" height="24" rx="4" fill="#b45309"/>'
    body += _line(540, 92, 502, 92, color="#b91c1c")
    body += _b(470, 46, 150, 26, ["Activation screw"], _AMB, 9.5)
    body += _b(60, 208, 250, 34, ["External: vector can change"], _BLU, 9.5)
    body += _b(330, 208, 250, 34, ["Internal: vector fixed"], _SLT, 9.5)
    return _svg(640, 254, body)


_add("orthog_ch28_phases", _svg_phases(), [
    ("Latency", "3 to 5 days"),
    ("Rate", "1 mm per day"),
    ("Consolidation", "6 to 12 weeks"),
], "Phase Explorer", [
    ("Latency", "3-5 d", "Callus", "p482."),
    ("Distraction", "1 mm/d", "2 to 4 increments", "p482."),
    ("Consolidation", "6-12 wk", "Mineralization", "p482."),
])
_add("orthog_ch28_types", _svg_types(), [
    ("Bifocal", "One transport disk"),
    ("Trifocal", "Two transport disks"),
    ("Monofocal", "Simple lengthening"),
], "Type Explorer", [
    ("Monofocal", "Lengthening", "No disk", "p483."),
    ("Bifocal", "Defect", "One disk", "p483."),
    ("Trifocal", "Midline defect", "Two disks", "p483."),
])
_add("orthog_ch28_biology", _svg_regenerate(), [
    ("Ossification", "Membranous"),
    ("Blood flow", "8 to 10 times"),
    ("Nerve regeneration", "1 to 3 mm a day"),
], "Biology Explorer", [
    ("Front", "Mineralizing", "Next to cuts", "p483."),
    ("Interzone", "Fibrous", "Central", "p483."),
    ("Factors", "FGF, IGF, BMP, VEGF", "Tension stress", "p484."),
])
_add("orthog_ch28_devices", _svg_distractor(), [
    ("Mechanism", "Nut and bolt"),
    ("Vector change possible", "External"),
    ("Removal under GA", "Internal"),
], "Device Explorer", [
    ("External", "Visible", "Multivector", "p485."),
    ("Internal", "Semi-buried", "Fixed vector", "p485."),
    ("Tooth borne", "Hyrax", "Midsymphysis", "p484."),
])
_add("orthog_ch28_indications", _flow("Where distraction is used (OMS Reference p485-p486)", [
    ("Mandible", "advancement beyond 10 mm, ramus height, widening"), ("Maxilla", "advancement beyond 8 mm, cleft"),
    ("Alveolus", "height and width before implants"), ("Defects", "transport disk after tumour or trauma"),
    ("Cranium", "craniosynostosis"), ("Gain", "minimal relapse, no graft"),
]), [
    ("Mandible threshold", "10 mm"),
    ("Maxilla threshold", "8 mm"),
    ("Graft need", "None"),
], "Indication Explorer", [
    ("Mandible", ">10 mm", "BSSO unstable", "p486."),
    ("Maxilla", ">8 mm", "Relapse", "p486."),
    ("Alveolus", "Implant site", "Height and width", "p486."),
])
_add("orthog_ch28_mandibular", _flow("Mandibular distraction (OMS Reference p486-p494)", [
    ("Growth deficiency", "syndromic and non-syndromic"), ("Occlusal cant", "Le Fort I distraction or MMF"),
    ("Airway", "sleep apnea, Pierre Robin"), ("Crowding", "midline widening"),
    ("Orthodontics", "from planning stage"), ("Growing child", "asymmetry may recur"),
]), [
    ("Airway effect", "Pharyngeal space increases"),
    ("Cant correction level", "Le Fort I"),
    ("Recurrence cause", "Opposite condyle growth"),
], "Mandibular Use Explorer", [
    ("Asymmetry", "Unilateral", "With maxilla", "p487."),
    ("Airway", "Advance", "Infants", "p490."),
    ("Widening", "Midline", "Crowding", "p490."),
])
_add("orthog_ch28_maxillary", _flow("Midface distraction (OMS Reference p490)", [
    ("Cleft", "severe maxillary hypoplasia"), ("Syndromes", "Crouzon, Apert"), ("Over 8 mm", "more stable than surgery"),
    ("RED", "Le Fort I, II, III, monoblock"),
]), [
    ("Work horse", "Rigid external distractor"),
    ("Threshold", "8 mm"),
    ("Syndromes", "Crouzon and Apert"),
], "Midface Explorer", [
    ("Le Fort I", "Maxilla", "Cleft", "p490."),
    ("Le Fort III", "Midface", "Crouzon", "p497."),
    ("Monoblock", "Forehead and face", "RED", "p495."),
])
_add("orthog_ch28_cranial", _flow("Cranial distraction (OMS Reference p501)", [
    ("Fused sutures", "vault cannot grow"), ("Raised pressure", "copper beaten skull, herniation"),
    ("Osteotomy", "parallel to fused sutures"), ("Distract", "vault volume increases"),
], cols=4), [
    ("Skull sign", "Copper beaten"),
    ("Herniation", "Arnold Chiari"),
    ("Cuts", "Parallel to sutures"),
], "Cranial Explorer", [
    ("Frontal", "Coronal synostosis", "Forehead", "p501."),
    ("Posterior", "Vault", "Volume", "p501."),
    ("Monoblock", "Midface retruded", "Advance", "p501."),
])

ORTHOG_COMPARISONS.append({"id": "comp_orthog_do_devices", "title": "External and internal distractors", "table": [
    ["Feature", "External", "Internal"],
    ["Visibility", "Visible", "Buried, port only"],
    ["Vector", "Changeable, multivector", "Fixed once placed"],
    ["Removal", "Outpatient under LA", "Admission and GA"],
    ["Problems", "Bulk, scars, pin track infection", "Difficult removal"],
]})
ORTHOG_CHEAT_KEY_POINTS.append("Distraction: latency 3-5 days, 1 mm/day in 2-4 increments, consolidation 6-12 weeks; for mandible over 10 mm and maxilla over 8 mm; membranous ossification.")
ORTHOG_CHEAT_SECTIONS["ch28"] = {"title": "Ch 28: Distraction Osteogenesis", "content": """| Item | Value |
|---|---|
| Latency | 3-5 days (up to 7) |
| Rate | 0.5 to 1.3 mm/day |
| Consolidation | 6 to 12 weeks |
| Too fast | Fibrous union |
| Blood flow | 8 to 10 times |
| Mandible threshold | 10 mm |
| Maxilla threshold | 8 mm |
| Pioneer | Ilizarov |
| First human mandible | McCarthy 1992 |"""}
