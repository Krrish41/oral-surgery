# -*- coding: utf-8 -*-
"""Chapter 6 (Asepsis and Sterilization): diagrams, flashcards, presets, cheat rows.
Loaded at the end of prin_extras.py. Original inline SVG only."""
from content.prin_extras import (
    _add, _flow, _svg, _t, _b, _line, _title, _GRN, _BLU, _AMB, _RED, _SLT,
    PRIN_COMPARISONS, PRIN_CHEAT_KEY_POINTS, PRIN_CHEAT_SECTIONS,
)


def _svg_autoclave_cycle():
    body = _title("Autoclave cycle: three phases (OMS Reference p126-p127)")
    body += _line(60, 230, 610, 230) + _line(60, 230, 60, 36)
    body += _t(590, 248, "time", 10) + _t(16, 34, "temp.", 10)
    body += ('<path d="M60 220 L85 180 L100 200 L125 150 L140 172 L165 115 L180 135 L215 80 '
             'L425 80 L470 150 L530 185 L600 215" fill="none" stroke="#b91c1c" stroke-width="2.5"/>')
    for x in (215, 425):
        body += _line(x, 40, x, 230, arrow=False, color="#94a3b8", dash=True)
    body += _b(68, 244, 140, 40, ["1 Pretreatment", "3 or more vacuum pulses"], _BLU, 9)
    body += _b(240, 244, 160, 40, ["2 Sterilizing (holding)", "121 C, 15 psi, 15 min"], _AMB, 9)
    body += _b(440, 244, 160, 40, ["3 Post-treatment", "vacuum drying"], _GRN, 9)
    body += _t(232, 72, "plateau: starts when the whole load is at temperature", 9.5)
    return _svg(640, 296, body)


def _svg_zones():
    body = _title("Operating theater zones and fumigation (OMS Reference p136, p138)")
    rings = [(14, 30, 400, 260, "#e2e8f0", "1 Outer (general access): reception, office"),
             (40, 62, 348, 208, "#e0f2fe", "2 Clean (limited access): corridors, staff room"),
             (66, 94, 296, 156, "#fef3c7", "3 Restricted: properly clothed staff, anesthetic room"),
             (92, 128, 244, 100, "#fee2e2", "4 Aseptic: operating theater")]
    for x, y, w, h, fill, label in rings:
        body += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="#475569" stroke-width="1.3"/>'
        body += _t(x + 12, y + 20, label, 9.5, "#0f172a", weight="bold")
    body += _b(140, 170, 150, 36, ["Operating table", "air in by filter, out by vents"], _SLT, 8.5)
    body += _b(428, 40, 198, 40, ["40% formalin", "30 minutes"], _BLU, 9.5)
    body += _b(428, 92, 198, 40, ["Humidity over 70%"], _GRN, 9.5)
    body += _b(428, 144, 198, 40, ["Temperature 30-40 C"], _AMB, 9.5)
    body += _b(428, 196, 198, 40, ["Formaldehyde 5 ppm or more"], _RED, 9.5)
    body += _b(428, 248, 198, 40, ["180 mL per 1000 cubic feet"], _SLT, 9.5)
    return _svg(640, 302, body)


def _svg_scrub():
    body = _title("Direction of the surgical scrub (OMS Reference p138)")
    # raised hand and forearm
    body += ('<path d="M250 262 L238 170 Q230 140 214 116 Q206 102 217 98 Q226 96 236 114 L246 128 L243 62 '
             'Q243 50 252 50 Q261 50 262 62 L266 108 L270 46 Q271 35 280 35 Q289 35 289 47 L289 108 L298 54 '
             'Q300 43 309 45 Q317 47 315 58 L310 114 L322 76 Q327 66 335 70 Q342 74 339 85 L326 150 Q322 176 308 190 '
             'L306 262 Z" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/>')
    body += _line(236, 232, 318, 232, arrow=False, color="#b91c1c", dash=True)
    body += _t(324, 236, "2 inches above the elbow (limit)", 9.5, "#b91c1c")
    body += _line(365, 60, 365, 214) + _t(375, 120, "scrub: fingertips to elbow", 10, "#0f172a", weight="bold")
    body += _t(375, 136, "nails first, then each finger and web", 9.5)
    body += _b(20, 46, 172, 40, ["1 Nails with a brush", "jewellery off"], _BLU, 9)
    body += _b(20, 100, 172, 40, ["2 Fingers, webs, hand", "then forearm"], _AMB, 9)
    body += _b(20, 154, 172, 40, ["3 About 10 minutes", "never retouch"], _SLT, 9)
    body += _b(20, 208, 172, 40, ["4 Rinse, hands UP", "water drains to elbow"], _GRN, 9)
    return _svg(640, 272, body)


def _svg_site():
    body = _title("Skin preparation: center outward (OMS Reference p139-p140)")
    body += '<ellipse cx="200" cy="160" rx="92" ry="112" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/>'
    body += '<path d="M106 120 Q200 10 294 120 Q200 76 106 120 Z" fill="#bae6fd" stroke="#0369a1" stroke-width="1.5"/>'
    body += '<path d="M90 268 Q200 232 310 268 L310 296 L90 296 Z" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>'
    for r in (16, 34, 54):
        body += f'<circle cx="200" cy="190" r="{r}" fill="none" stroke="#b91c1c" stroke-width="1.4" stroke-dasharray="5 4"/>'
    body += '<circle cx="200" cy="190" r="3" fill="#b91c1c"/>'
    body += _line(200, 190, 262, 214, color="#b91c1c")
    body += _b(330, 44, 290, 34, ["Sterile head cover; eyes lubricated and covered"], _BLU, 9.5)
    body += _b(330, 92, 290, 34, ["Plug external auditory meatus if bleeding near"], _SLT, 9.5)
    body += _b(330, 140, 290, 46, ["Scrub concentrically, center outward", "cetavlon and povidone-iodine"], _AMB, 9.5)
    body += _b(330, 200, 290, 34, ["Intraoral: 0.2% chlorhexidine rinse"], _RED, 9.5)
    body += _b(330, 248, 290, 34, ["Second towel over chest and shoulders"], _GRN, 9.5)
    return _svg(640, 306, body)


_add("prin_ch06_definitions_classification", _flow("Instrument classification (OMS Reference p121-p122)", [
    ("Critical", "penetrate mucosa or contact bone or blood: scalpel, burs, needles, scalers: STERILIZE"),
    ("Semicritical", "contact mucosa only: mirror, handpiece: heat or high-level disinfectant"),
    ("Noncritical", "contact intact skin: X-ray head, face bow, BP cuff: low or intermediate level"),
]), [("Sterilization", "Destruction or removal of all microbial forms"), ("Asepsis", "Avoidance of pathogenic organisms"),
     ("Antisepsis", "Inhibits growth on contact; not necessarily sterile")], "Instrument Classes", [
    ("Critical", "Sterilize", "Penetrates tissue", "Surgical instruments, blades, burs, needles, scalers (p121-p122)."),
    ("Semicritical", "Heat or HLD", "Touches mucosa", "Mirrors and handpieces (p122)."),
    ("Noncritical", "Clean and disinfect", "Intact skin", "X-ray heads, face bows, oximeter, BP cuff (p122)."),
])
_add("prin_ch06_instrument_processing", _flow("Instrument processing chain (OMS Reference p122-p124, p132)", [
    ("1 Transport", "separate tray; needles burnt, cut, sharps box"), ("2 Clean", "utility gloves; ultrasonic or washer disinfector"),
    ("3 Pack", "porous wrap, indicator inside, no pins"), ("4 Sterilize", "label contents, date, autoclave, load"),
    ("5 Store", "8 inches off floor, 18 from ceiling"), ("Rule", "sterile does not mean clean: clean first"),
]), [("Holding solution to avoid", "Glutaraldehyde"), ("Autoclave pack material", "Porous; never foil")], "Processing Steps", [
    ("Cleaning", "Most vital", "Detergent, ultrasonic", "Removes bio burden before sterilization (p123)."),
    ("Packaging", "Porous", "Indicator inside", "Hinged instruments open and unlocked (p124)."),
    ("Storage", "Date order", "Cool first", "Pest control; drums or cassettes (p132)."),
])
_add("prin_ch06_autoclave", _svg_autoclave_cycle(), [
    ("121 C, 15 psi", "15 minutes"), ("134 C", "3 minutes"), ("126 C", "10 minutes"), ("Bench autoclave", "136 C, 32 psi, 5 minutes"),
    ("Porous load", "121 C, 20 psi, 20 minutes"), ("Wrapped loads", "20 to 30 minutes"),
], "Autoclave Cycles", [
    ("Gravity displacement", "Nonvacuum", "Steam pushes air down", "Downward displacement sterilizer (p126)."),
    ("Class B", "Pre and post vacuum", "3 or more pulses", "For wrapped, hollow, porous loads (p126-p127)."),
    ("Bench model", "136 C", "32 psi, 5 min", "Steam enters the top (p127-p128)."),
])
_add("prin_ch06_monitoring", _flow("Monitoring sterilization (OMS Reference p128-p129)", [
    ("Mechanical", "time, temperature, pressure gauges and printout"), ("Chemical", "Brown's ampoule red-amber-green; autoclave tape; Bowie-Dick 134 C 3.5 min"),
    ("Biological", "weekly spore test: G. stearothermophilus (autoclave), B. atrophaeus (dry heat)"),
]), [("Autoclave spore", "Geobacillus stearothermophilus"), ("Dry heat spore", "Bacillus atrophaeus"), ("Bowie-Dick", "134 C for 3.5 minutes")],
    "Monitoring Explorer", [
    ("Mechanical", "Every load", "Gauges", "Incorrect readings warn; correct ones do not prove sterility (p128)."),
    ("Chemical", "Every pack", "Color change", "Indicator inside every package (p124)."),
    ("Biological", "Weekly", "Spores", "Geobacillus or Bacillus atrophaeus (p128-p129)."),
])
_add("prin_ch06_dry_heat", _flow("Dry heat and other heat methods (OMS Reference p128-p131)", [
    ("Hot air 160 C", "60-120 min"), ("170 C / 150 C / 140 C", "60 / 150 / 180 min"), ("Forced air 190 C", "12 min wrapped, 6 unwrapped"),
    ("Glass beads 220 C", "10 seconds, clean small files"), ("Boiling 100 C", "10 min; spores need 24 h"), ("Hot oil 175 C", "15 min"),
]), [("Dry heat mechanism", "Dehydration and oxidation"), ("Glass bead", "220 C, 10 s")], "Heat Methods", [
    ("Hot air oven", "160 C", "60-120 min", "Glassware, sharps; not fabric, rubber, plastic (p128-p130)."),
    ("Glass bead", "220 C", "10 s", "Endodontic files and burs (p129)."),
    ("Boiling", "100 C", "Not sterile", "Not for penetrating instruments (p131)."),
])
_add("prin_ch06_eto_vapor_radiation", _flow("Non-heat and vapor methods (OMS Reference p130-p131)", [
    ("Ethylene oxide", "alkylation; heat sensitive items; toxic, explosive"), ("Chemical vapor", "formaldehyde, 127-132 C, 20-40 psi, 30 min"),
    ("Gamma (cobalt-60)", "industrial disposables; no heat"), ("Ultraviolet", "air purification; poor penetration"),
    ("Infrared", "dry heat; no penetration"), ("Degassing", "plastics 1-7 days after ETO"),
]), [("Chemiclave", "Chemical vapor sterilizer"), ("Gamma source", "Cobalt-60")], "Cold and Vapor Methods", [
    ("Ethylene oxide", "Gas", "Alkylation", "Plastics, optics, electricals, endoscopes (p130)."),
    ("Chemiclave", "Vapor", "No corrosion", "Handpieces, burs, pliers (p131)."),
    ("Irradiation", "Gamma, UV, IR", "DNA damage", "Industry and theater air (p131)."),
])
_add("prin_ch06_disinfection", _flow("Chemical disinfectants (OMS Reference p132-p134)", [
    ("Glutaraldehyde 2%", "20 min disinfect; 6-10 h sterilize"), ("Formaldehyde", "large equipment; irritant"),
    ("Chlorhexidine", "not spores, fungi, viruses"), ("Hypochlorite 1:10", "fresh; surfaces; kills HBV"),
    ("Alcohol 70%", "low level; no spores"), ("Phenolics", "intermediate; residual activity"),
    ("Quats", "narrow; Pseudomonas risk"), ("Mechanisms", "protein coagulation, wall change, SH binding, substrate competition"),
]), [("Cidex", "2% glutaraldehyde"), ("Sporicidal time", "6 to 10 hours"), ("Alcohol strength", "70%")], "Disinfectant Explorer", [
    ("Glutaraldehyde", "High level", "2%", "Heat sensitive instruments (p133)."),
    ("Hypochlorite", "Surface", "1:10 fresh", "Inactivated by blood and pus (p133)."),
    ("Phenolics", "Intermediate", "Not sporicidal", "Walls, floors, furniture (p134)."),
])
_add("prin_ch06_antiseptics", _flow("Antiseptics (OMS Reference p134-p135)", [
    ("Ethanol 70%", "needle site; poor sporicidal"), ("Isopropyl 60-70%", "degreasing; twice as toxic"),
    ("Benzalkonium", "Gram-positive mainly"), ("Hexachlorophene", "Gram-positive; dry skin; iodine sensitive"),
    ("Iodophor", "widest: bacteria, spores, viruses, fungi; 5-10 min"), ("Hypochlorite 1:9", "3 min surface"),
]), [("Iodine carrier", "Polyvinylpyrrolidone"), ("Iodophor time", "5 to 10 minutes")], "Antiseptic Explorer", [
    ("Iodophor", "Broad", "Residual", "Most effective antiseptic (p135)."),
    ("Hexachlorophene", "Gram-positive", "Cumulative", "For iodine sensitive patients (p134-p135)."),
    ("Alcohol", "Cleansing", "Evaporates", "Not for instrument sterilization (p134)."),
])
_add("prin_ch06_operating_room", _svg_zones(), [("Fumigation chemical", "40% formalin, 30 min"), ("Humidity", "Over 70%"),
     ("Four zones", "Outer, clean, restricted, aseptic")], "Theater Explorer", [
    ("Dress", "Scrub suit, cap, mask", "Shoes antistatic", "Restricted access (p135)."),
    ("Fumigation", "40% formalin", "30-40 C, 5 ppm", "Humidity over 70% (p136)."),
    ("Airflow", "Conventional or unidirectional", "Filtered in", "Air does not return (p138)."),
])
_add("prin_ch06_hand_scrub_gloving", _svg_scrub(), [("Scrub limit", "2 inches above elbow"), ("Scrub time", "About 10 minutes"),
     ("Gloves punctured", "20 to 30%"), ("Residual soap", "About 3 hours")], "Scrub and Glove Explorer", [
    ("Hibiscrub", "4% chlorhexidine", "Scrub", "Also Phisomed (p138)."),
    ("Betadine", "7.5% povidone-iodine", "Scrub", "Surgical hand wash (p138)."),
    ("Gloves", "Latex or brown milled", "Double gloving", "Extra protection, less dexterity (p139)."),
])
_add("prin_ch06_site_preparation", _svg_site(), [("Scrub direction", "Center outward"), ("Preop rinse", "0.2% chlorhexidine"),
     ("Puncture site", "Chlorhexidine 0.5% or povidone-iodine")], "Preparation Explorer", [
    ("Extraoral", "Skin", "Cetavlon and betadine", "Presurgical scrub (p140)."),
    ("Intraoral", "Circumoral first", "0.2% chlorhexidine", "Stops skin flora entering (p140)."),
    ("At risk", "Heart valves, shunts, immunosuppressed", "Bacteremia matters", "Antiseptic mouth preparation (p140)."),
])

PRIN_COMPARISONS.extend([
    {"id": "comp_prin_autoclave_vs_hotair", "title": "Autoclave versus Hot Air Oven",
     "table": [["Cycle", "121 C, 15 min", "160 C, 60-120 min"], ["Sharps", "Blunted", "Edges kept"], ["Spore", "G. stearothermophilus", "B. atrophaeus"]]},
    {"id": "comp_prin_antiseptic_vs_disinfectant", "title": "Antiseptic versus Disinfectant",
     "table": [["Applied to", "Living tissue", "Nonvital objects"], ["Toxicity", "Lower", "Higher"]]},
])
PRIN_CHEAT_KEY_POINTS.append(
    "Asepsis (Ch 6): 121 C 15 psi 15 min; hot air 160 C 60-120 min; glass beads 220 C 10 s; glutaraldehyde 2% 6-10 h; fumigate with 40% formalin (OMS Reference, p127-p136).")
PRIN_CHEAT_SECTIONS["ch06"] = {
    "title": "Asepsis and Sterilization (Ch 6): Numbers",
    "content": """| Item | Exact Value (`OMS Reference`) |
|---|---|
| Autoclave | **121 C, 15 psi, 15 min**; 126 C 10 min; 134 C 3 min `[p127]` |
| Hot air oven | 160 C **60-120 min**; 170 C 60; 150 C 150; 140 C 180 `[p130]` |
| Glass bead | **220 C, 10 s** `[p129]` |
| Chemical vapor | 127-132 C, 20-40 psi, **30 min** `[p130]` |
| Glutaraldehyde 2% | 20 min disinfect; **6-10 h** sterilize `[p133]` |
| Boiling; hot oil | 10 min (spores 24 h); 175 C 15 min `[p131]` |
| Fumigation | 40% formalin, 30 min, humidity over 70%, 30-40 C `[p136]` |
| Storage | 8 inches from floor, 18 from ceiling `[p132]` |""",
}
