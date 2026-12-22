# -*- coding: utf-8 -*-
"""Chapter 26 (Presurgical Orthodontic Phase): diagrams, flashcards, presets, cheat rows.
Loaded at the end of orthog_extras.py. Original inline SVG only."""
from content.orthog_extras import (
    _add, _flow, _svg, _t, _b, _line, _title, _path, _dot, _GRN, _BLU, _AMB, _RED, _SLT,
    ORTHOG_COMPARISONS, ORTHOG_CHEAT_KEY_POINTS, ORTHOG_CHEAT_SECTIONS,
)


def _arch(cx, removed_upper, removed_lower):
    """Two schematic arches of numbered teeth 1-7 per side with removed teeth shown hollow."""
    out = ""
    pos = [(12, 0), (34, 6), (54, 18), (68, 36), (78, 57), (84, 82), (86, 108)]
    for arch, (y0, sign, removed, label) in enumerate(((60, 1, removed_upper, "Upper"), (300, -1, removed_lower, "Lower"))):
        out += _t(cx, 178 + arch * 14, "", 9)
        for i, (dx, dy) in enumerate(pos, 1):
            for side in (-1, 1):
                x, y = cx + side * dx, y0 + sign * dy
                if i == removed:
                    out += f'<circle cx="{x}" cy="{y}" r="9" fill="#fee2e2" stroke="#b91c1c" stroke-width="2" stroke-dasharray="3,2"/>'
                else:
                    out += f'<circle cx="{x}" cy="{y}" r="9" fill="#ffffff" stroke="#475569" stroke-width="1.6"/>'
                out += _t(x, y + 3, str(i), 8, "#0f172a", "middle")
        out += _t(cx, y0 + sign * 50, label, 10, "#0f172a", "middle")
    return out


def _svg_extractions():
    body = _title("Surgical extraction patterns (OMS Reference p440-p442)")
    body += _arch(170, 5, 4) + _arch(470, 4, 5)
    body += _b(70, 326, 200, 46, ["Class II", "upper 5 (or none), lower 4"], _BLU, 10)
    body += _b(370, 326, 200, 46, ["Class III", "upper 4, lower 5"], _AMB, 10)
    return _svg(640, 384, body)


def _incisors(ox, oy, up_tilt, low_tilt, overjet, color):
    """Upper and lower incisor in side view; positive tilt tips the crown labially (to the right)."""
    ux, lx = ox + 20, ox + 20 - overjet
    out = _path(f"M{ux - up_tilt},{oy} L{ux + up_tilt},{oy + 62}", color, 10)
    out += _path(f"M{lx - low_tilt},{oy + 116} L{lx + low_tilt},{oy + 52}", color, 10)
    return out


def _svg_decompensation():
    body = _title("Decompensation increases the overjet (OMS Reference p442-p443)")
    for row, (name, before, after) in enumerate((("Class II", (-10, 16, 16), (8, 0, 42)), ("Class III", (16, -12, -10), (2, 2, -34)))):
        y = 40 + row * 140
        body += _t(20, y + 60, name, 12, "#0f172a", weight="bold")
        body += _incisors(130, y, before[0], before[1], before[2], "#94a3b8")
        body += _line(200, y + 58, 262, y + 58)
        body += _incisors(320, y, after[0], after[1], after[2], "#0369a1")
    body += _b(420, 62, 200, 56, ["Upper proclined", "lower uprighted", "maximum overjet"], _BLU, 9.5)
    body += _b(420, 202, 200, 56, ["Both uprighted", "maximum reverse overjet"], _AMB, 9.5)
    return _svg(640, 312, body)


def _svg_openbite():
    body = _title("Open bite: level segments separately (OMS Reference p444-p445)")
    for i, (x, y) in enumerate(((60, 96), (96, 96), (132, 96), (168, 96), (214, 66), (250, 60), (286, 60), (322, 60), (358, 66), (404, 96), (440, 96), (476, 96), (512, 96))):
        body += f'<rect x="{x}" y="{y}" width="28" height="40" rx="6" fill="#ffffff" stroke="#475569" stroke-width="1.6"/>'
        body += _dot(x + 14, y + 20, "#0369a1", 3)
    body += _path("M74 116 L182 116", "#15803d", 2.4) + _path("M228 82 L372 82", "#b45309", 2.4) + _path("M418 116 L526 116", "#15803d", 2.4)
    body += _t(128, 160, "posterior segment", 10, "#0f172a", "middle")
    body += _t(300, 126, "anterior segment (higher)", 10, "#0f172a", "middle")
    body += _t(472, 160, "posterior segment", 10, "#0f172a", "middle")
    body += _b(100, 178, 440, 36, ["Do not close the bite with elastics; segmental osteotomy corrects it"], _RED, 10)
    return _svg(640, 228, body)


def _svg_model():
    body = _title("Marking the maxillary cast (OMS Reference p448)")
    body += _path("M80 70 L560 70 L560 200 L80 200 Z", "#94a3b8", 1.6)
    body += _path("M80 100 L560 100", "#b91c1c", 2)
    body += _t(566, 104, "base line", 10, "#0f172a")
    for x, name in ((180, "first molar"), (330, "canine"), (480, "central incisors")):
        body += _path(f"M{x} 100 L{x} 232", "#0369a1", 1.8)
        body += f'<path d="M{x-20} 200 Q{x} 244 {x+20} 200" fill="#ffffff" stroke="#475569" stroke-width="1.8"/>'
        body += _t(x, 260, name, 10, "#0f172a", "middle")
    body += _t(190, 168, "25 mm", 10) + _t(340, 168, "35 mm", 10)
    body += _b(100, 272, 440, 34, ["Horizontal lines at apices and crest for interdental cuts"], _SLT, 10)
    return _svg(640, 318, body)


_add("orthog_ch26_principles", _flow("Three phases (OMS Reference p440)", [
    ("Presurgical orthodontics", "3 to 12 months; decompensate"),
    ("Surgery", "3 to 8 days in hospital; 3 to 8 weeks with surgeon"),
    ("Postsurgical detailing", "3 to 6 months"),
]), [
    ("Reversed orthodontics", "Presurgical orthodontics"),
    ("Malocclusion before surgery", "Deliberately worsened"),
    ("Presurgical duration", "3 to 12 months"),
], "Treatment Phase Explorer", [
    ("Phase 1", "Orthodontics", "Decompensation", "p440."),
    ("Phase 2", "Surgery", "Reposition jaws", "p440."),
    ("Phase 3", "Detailing", "Settle occlusion", "p447."),
])
_add("orthog_ch26_extractions", _svg_extractions(), [
    ("Surgical class II", "Lower first premolars, upper second or none"),
    ("Surgical class III", "Upper first, lower second premolars"),
    ("Extraction threshold", "Over 6 mm deficiency"),
], "Extraction Pattern Explorer", [
    ("Class II", "Upper 5 or none", "Lower 4", "p440-p441."),
    ("Class III", "Upper 4", "Lower 5", "p441."),
])
_add("orthog_ch26_ap_transverse", _svg_decompensation(), [
    ("Class II elastics for decompensation", "Class III elastics"),
    ("Expansion limit per side", "2 to 3 mm"),
    ("Isolated skeletal narrowness", "SARPE"),
], "Decompensation Explorer", [
    ("Class II", "Maximize overjet", "Advance mandible", "p442."),
    ("Class III", "Maximize reverse overjet", "Set back mandible", "p442."),
    ("Transverse", "Relative or absolute", "Casts decide", "p444."),
])
_add("orthog_ch26_vertical", _svg_openbite(), [
    ("Step behind maxillary canine", "VME with open bite"),
    ("Short face deep bite", "Do not level lower curve of Spee"),
    ("Stabilizing wire", "At least 3 weeks before surgery"),
], "Vertical Problem Explorer", [
    ("Open bite", "Do not close", "Segmental levelling", "p444."),
    ("Short face deep bite", "Level upper only", "Extrude later", "p445."),
    ("Long face deep bite", "Level by intrusion", "Before surgery", "p445."),
])
_add("orthog_ch26_postsurgical", _flow("After surgery (OMS Reference p447)", [
    ("4 to 6 weeks", "rest and consolidation"), ("Remove", "splint and stabilizing wires"),
    ("Settle", "light wires, box elastics"), ("Retain", "prevent relapse"),
], cols=4), [
    ("Rest period", "4 to 6 weeks"),
    ("Elastic pattern", "Box or rectangular"),
    ("Last phase", "Retention"),
], "Postsurgical Explorer", [
    ("Healing", "4-6 weeks", "No movement", "p447."),
    ("Settling", "Light wires", "Elastics", "p447."),
    ("Retention", "Muscles", "Stability", "p447."),
])
_add("orthog_ch26_model_surgery", _svg_model(), [
    ("Base line at canine", "35 mm"),
    ("Base line at first molar", "25 mm"),
    ("Splint", "Acrylic wafer 2 to 3 mm"),
], "Model Surgery Explorer", [
    ("Hand articulation", "Plan", "Find segments", "p447."),
    ("Mock cuts", "Simulate", "Avoid roots", "p448."),
    ("Wafer splint", "Guide", "Class I mounting", "p448."),
])

ORTHOG_COMPARISONS.append({"id": "comp_orthog_decompensation", "title": "Surgical preparation in class II and class III", "table": [
    ["Feature", "Skeletal class II", "Skeletal class III"],
    ["Compensation", "Lower proclined, upper retroclined", "Upper proclined, lower retroclined"],
    ["Extraction", "Upper 5 or none, lower 4", "Upper 4, lower 5"],
    ["Elastics", "Class III", "Class II"],
    ["Surgical aim", "Maximum advancement", "Maximum set back"],
]})
ORTHOG_CHEAT_KEY_POINTS.append("Presurgical orthodontics: decompensate (3-12 months); class II lower 4s, class III upper 4s and lower 5s; no open bite closure; stabilizing wire 3 weeks before surgery; wafer 2-3 mm.")
ORTHOG_CHEAT_SECTIONS["ch26"] = {"title": "Ch 26: Presurgical Orthodontics", "content": """| Item | Value |
|---|---|
| Extract if deficiency | Over 6 mm (first premolar gives 7 mm) |
| Stripping | 0.25 mm per surface, 3 mm total |
| Slot | .022 preadjusted edgewise |
| Expansion limit | 2-3 mm per side |
| Segmental lateral movement | 5 to 8 mm |
| Space for segmental cut | 3 to 4 mm |
| Stabilizing wire | At least 3 weeks before |
| Rest after surgery | 4 to 6 weeks |
| Base line | 35 mm canine, 25 mm molar |"""}
