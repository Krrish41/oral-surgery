# -*- coding: utf-8 -*-
"""Chapter 13 (Anesthetic Equipment): diagrams, flashcards, presets, cheat rows.
Loaded at the end of ga_extras.py. Original inline SVG only."""
from content.ga_extras import (
    _add, _flow, _svg, _t, _b, _line, _title, _GRN, _BLU, _AMB, _RED, _SLT,
    GA_COMPARISONS, GA_CHEAT_KEY_POINTS, GA_CHEAT_SECTIONS,
)


def _svg_machine():
    body = _title("Continuous flow anesthesia machine (OMS Reference p235)")
    body += _b(20, 40, 120, 50, ["Gas supply", "pipeline and", "cylinders"], _SLT, 9)
    body += _b(170, 40, 110, 50, ["Flow meters", "one per gas"], _BLU, 9)
    body += _b(310, 40, 110, 50, ["Vaporizer", "agent specific"], _AMB, 9)
    body += _b(450, 40, 110, 50, ["Breathing", "system"], _GRN, 9)
    body += _b(470, 130, 90, 40, ["Patient"], _SLT, 10)
    body += _line(140, 65, 170, 65) + _line(280, 65, 310, 65) + _line(420, 65, 450, 65) + _line(505, 90, 505, 130)
    body += _line(80, 90, 80, 120, arrow=False, color="#b91c1c") + _line(80, 120, 480, 120, arrow=False, color="#b91c1c") + _line(480, 120, 480, 92, color="#b91c1c")
    body += _t(250, 136, "Oxygen flush: high flow oxygen bypass", 10, "#b91c1c", "middle", "bold")
    body += _b(90, 190, 460, 34, ["Hazard: hypoxic mixture (less oxygen than air); alarm on newer machines"], _RED, 10)
    return _svg(640, 236, body)


def _svg_circle():
    body = _title("Closed circle system (OMS Reference p236-p237)")
    body += _b(40, 100, 130, 60, ["Fresh gas", "low flow from", "the machine"], _SLT, 9)
    body += _b(470, 100, 130, 60, ["Patient", "mask or tube"], _GRN, 10)
    body += _b(250, 36, 140, 42, ["Inspiratory limb"], _BLU, 10)
    body += _b(250, 196, 140, 42, ["Expiratory limb", "expiratory valve"], _AMB, 9)
    body += _line(170, 112, 250, 62) + _line(390, 58, 500, 100) + _line(500, 160, 390, 216) + _line(250, 216, 176, 196)
    body += _b(120, 176, 100, 44, ["CO2", "absorber"], _RED, 10)
    body += _line(146, 176, 112, 162)
    body += '<ellipse cx="320" cy="134" rx="46" ry="30" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.5"/>'
    body += _t(320, 132, "Reservoir bag", 9, "#0f172a", "middle", "bold") + _t(320, 144, "1.5 to 2 L", 9, "#334155", "middle")
    body += _line(214, 186, 276, 148, arrow=False)
    return _svg(640, 250, body)


def _svg_blades():
    body = _title("Curved and straight blade tip positions (OMS Reference p238-p239)")
    for i, (name, note) in enumerate((("Curved (MacIntosh)", "tip in front of epiglottis"), ("Straight (Magill)", "tip behind epiglottis, lifts it"))):
        x = 20 + i * 310
        body += f'<path d="M{x + 20} 100 Q{x + 120} 60 {x + 190} 130 L{x + 200} 200 L{x + 40} 200 Q{x + 90} 150 {x + 20} 100 Z" fill="#fda4af" stroke="#be123c" stroke-width="2"/>'
        body += _t(x + 80, 180, "tongue", 10, "#7f1d1d")
        body += f'<path d="M{x + 196} 160 Q{x + 236} 130 {x + 226} 100" fill="none" stroke="#b45309" stroke-width="9" stroke-linecap="round"/>'
        body += _t(x + 240, 98, "epiglottis", 9, "#92400e")
        if i == 0:
            body += f'<path d="M{x + 30} 52 Q{x + 160} 60 {x + 188} 146" fill="none" stroke="#475569" stroke-width="8" stroke-linecap="round"/>'
        else:
            body += f'<path d="M{x + 30} 52 L{x + 226} 146" fill="none" stroke="#475569" stroke-width="8" stroke-linecap="round"/>'
        body += _t(x + 130, 228, name, 11, "#0f172a", "middle", "bold")
        body += _t(x + 130, 244, note, 10, "#334155", "middle")
    return _svg(640, 256, body)


def _svg_ett():
    body = _title("Cuffed endotracheal tube (OMS Reference p239-p241)")
    body += '<path d="M60 90 Q260 80 380 120 Q470 150 560 200" fill="none" stroke="#bfdbfe" stroke-width="20"/>'
    body += '<path d="M60 90 Q260 80 380 120 Q470 150 560 200" fill="none" stroke="#1e3a8a" stroke-width="2"/>'
    body += '<path d="M548 184 L590 204 L556 214 Z" fill="#bfdbfe" stroke="#1e3a8a" stroke-width="2"/>'
    body += '<ellipse cx="480" cy="158" rx="30" ry="24" fill="#fde68a" stroke="#b45309" stroke-width="2.5" transform="rotate(28 480 158)"/>'
    body += '<rect x="30" y="76" width="36" height="28" rx="4" fill="#cbd5e1" stroke="#475569" stroke-width="2"/>'
    body += '<path d="M476 150 Q360 120 250 170" fill="none" stroke="#475569" stroke-width="2.5"/>'
    body += '<ellipse cx="232" cy="178" rx="24" ry="13" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>'
    body += _t(48, 66, "connector", 10, "#0f172a", "middle") + _t(232, 208, "pilot balloon", 10, "#0f172a", "middle")
    body += _t(486, 120, "cuff", 10, "#0f172a", "middle", "bold") + _t(584, 234, "bevel", 10, "#0f172a", "middle", "bold")
    body += _t(330, 190, "inflating line", 10, "#334155", "middle")
    body += _b(60, 232, 420, 30, ["Size = internal diameter in mm (2 to 10.5)"], _SLT, 10)
    return _svg(640, 274, body)


def _svg_airways():
    body = _title("Where the airways end (OMS Reference p241-p242)")
    body += '<path d="M180 50 Q300 30 340 80 L372 116 L346 126 L352 142 Q300 150 300 150 L330 164 L320 196 L272 200 L270 270 L214 270 L218 200 Q140 150 180 50 Z" fill="#fef3c7" stroke="#b45309" stroke-width="2.5"/>'
    body += '<path d="M360 116 Q290 108 248 122 Q224 134 228 186" fill="none" stroke="#0369a1" stroke-width="7" stroke-linecap="round"/>'
    body += '<path d="M360 148 Q330 134 280 140 Q246 148 244 186" fill="none" stroke="#b91c1c" stroke-width="7" stroke-linecap="round"/>'
    body += '<path d="M330 156 Q280 150 258 196 Q290 184 330 164 Z" fill="#fda4af" stroke="#be123c"/>'
    body += _b(420, 60, 200, 48, ["Nasal airway", "7.0-7.5 male, 6.5-7.0 female", "bevel to septum"], _BLU, 9) + _line(420, 86, 364, 114)
    body += _b(420, 140, 200, 48, ["Oral airway", "sizes 1 to 4", "rotate 180 degrees"], _RED, 9) + _line(420, 162, 364, 150)
    body += _b(14, 196, 180, 44, ["Tip below tongue base,", "above epiglottis"], _SLT, 9) + _line(194, 210, 232, 188)
    return _svg(640, 282, body)


def _svg_lma():
    body = _title("Laryngeal mask airway and Magill forceps (OMS Reference p242-p243)")
    body += '<path d="M40 50 Q160 60 200 160" fill="none" stroke="#0369a1" stroke-width="14" stroke-linecap="round"/>'
    body += '<ellipse cx="216" cy="190" rx="34" ry="52" fill="#fde68a" stroke="#b45309" stroke-width="5" transform="rotate(-28 216 190)"/>'
    body += _t(216, 262, "cuff seals around laryngeal inlet", 10, "#0f172a", "middle")
    body += _t(150, 56, "tube at 30 degrees", 10, "#0f172a")
    body += '<path d="M360 60 L450 80 L520 190 M370 90 L440 100 L500 200" fill="none" stroke="#475569" stroke-width="6" stroke-linecap="round"/>'
    body += '<circle cx="356" cy="58" r="14" fill="none" stroke="#475569" stroke-width="5"/><circle cx="366" cy="96" r="14" fill="none" stroke="#475569" stroke-width="5"/>'
    body += _t(500, 228, "Magill forceps: L shaped, no catch", 10, "#0f172a", "middle")
    body += _b(100, 276, 440, 30, ["LMA: no laryngoscopy, but no protection against aspiration"], _RED, 10)
    return _svg(640, 316, body)


def _svg_monitor():
    body = _title("Monitoring under anesthesia (OMS Reference p244-p246)")
    body += '<path d="M40 130 h40 l8 -10 l8 10 h12 l8 -60 l10 90 l8 -30 h20 l14 -18 l14 18 h30" fill="none" stroke="#15803d" stroke-width="2.5"/>'
    body += _t(140, 190, "ECG: rate, rhythm, ST segment", 10, "#0f172a", "middle", "bold")
    body += '<path d="M250 160 h30 l8 -68 h70 l8 68 h40 l8 -68 h70 l8 68 h30" fill="none" stroke="#0369a1" stroke-width="2.5"/>'
    body += _t(386, 190, "Capnogram: expired CO2", 10, "#0f172a", "middle", "bold")
    body += _b(540, 70, 86, 90, ["SpO2", "finger", "toe", "ear lobe"], _AMB, 10)
    body += _b(60, 214, 520, 34, ["Also: blood pressure (NIBP or arterial) and respiratory gas monitor"], _SLT, 10)
    return _svg(640, 260, body)


def _svg_oxygen():
    body = _title("Oxygen delivered by each device (OMS Reference p247)")
    for i, (name, pct, flow, pal) in enumerate((("Nasal prongs", "24-28%", "1-2 L", _GRN), ("Poly mask", "max 35%", "3-6 L", _BLU),
                                                 ("Reservoir bag", "up to 65%", "10-15 L", _AMB), ("With valves", "up to 90%", "10-15 L", _RED))):
        x = 20 + i * 152
        h = 56 + i * 34
        body += _b(x, 214 - h, 146, h, [name, pct, flow + " per min"], pal, 9.5)
    body += _b(100, 224, 440, 30, ["Cylinder: black with white shoulder; venti mask works by Venturi"], _SLT, 10)
    return _svg(640, 264, body)


_add("ga_ch13_machine", _svg_machine(), [
    ("Most dangerous machine hazard", "Delivery of a hypoxic gas mixture"),
    ("Continuous flow machine example", "Boyle"),
    ("Sets liquid agent concentration", "Vaporizer"),
], "Machine Explorer", [
    ("Flow meter", "Gas", "Sets flow", "Gas specific (p235)."),
    ("Vaporizer", "Liquid agent", "Sets concentration", "Agent specific (p235)."),
    ("Oxygen flush", "Safety", "High flow oxygen", "For leak or emergency (p235)."),
])
_add("ga_ch13_breathing_system", _svg_circle(), [
    ("Reservoir bag capacity", "1.5 to 2 L"),
    ("Coaxial system", "Bain"),
    ("System removing CO2", "Closed circle absorber"),
], "Circuit Explorer", [
    ("Magill", "Single tube", "Valve dependent", "p237."),
    ("Bain", "Coaxial", "Partial rebreathing", "p237."),
    ("Closed", "Two tubes", "CO2 absorbed", "Economical, little pollution (p237)."),
])
_add("ga_ch13_mask_laryngoscope", _svg_blades(), [
    ("Most popular blade", "Curved MacIntosh"),
    ("Intubation position", "Sniffing the morning air"),
    ("Handle batteries", "Two of 1.5 volt"),
], "Blade Explorer", [
    ("Curved", "Indirect lift", "Tip at tongue base", "Adults mostly (p238)."),
    ("Straight", "Direct lift", "Tip behind epiglottis", "Neonates, small children (p238-p239)."),
    ("Nasal mask", "Nose only", "Small", "Conservative dentistry (p237)."),
])
_add("ga_ch13_endotracheal_tube", _svg_ett(), [
    ("Tube for cleft palate surgery", "Oxford (L shaped)"),
    ("S shaped nasal tube", "Tehran"),
    ("Nonkinkable tube", "Armoured (flexometallic)"),
], "Tube Explorer", [
    ("RAE", "Precurved", "Circuit led away", "Oral south pole, nasal north pole (p241)."),
    ("Armoured", "Spiral reinforced", "Nonkinkable", "Stylet for oral route (p241)."),
    ("Laser resistant", "Special", "Laser surgery", "p241."),
])
_add("ga_ch13_airways", _svg_airways(), [
    ("Oral airway sizes", "1 to 4"),
    ("Nasal airway adult male", "7.0 or 7.5"),
    ("Nasal airway contraindication", "Skull base fracture or coagulopathy"),
], "Airway Explorer", [
    ("Oral", "Reflexes depressed", "Flange, bite portion", "No cervical movement (p241)."),
    ("Nasal", "Better tolerated", "Flange on tube", "Useful with loose teeth or trismus (p242)."),
    ("Wrong size", "Hazard", "Obstruction", "Too small or too large (p241)."),
])
_add("ga_ch13_lma_accessories", _svg_lma(), [
    ("LMA disadvantage", "Does not prevent aspiration"),
    ("Magill forceps shape", "L shaped with no catch"),
    ("Parts of resuscitation bag", "Self inflating bag, nonrebreathing valve, mask"),
], "Accessory Explorer", [
    ("LMA", "Supraglottic", "Low pressure seal", "Sizes 1 to 5 (p243)."),
    ("Mouth prop", "Between molars", "Stops tube biting", "p243."),
    ("Resuscitation bag", "Self inflating", "Room air ventilation", "p244."),
])
_add("ga_ch13_monitoring", _svg_monitor(), [
    ("Detects esophageal intubation", "Capnometer"),
    ("Pulse oximeter sites", "Finger, toe, ear lobe"),
    ("ECG leads range", "3 to 12"),
], "Monitor Explorer", [
    ("Cardioscope", "Electrical", "Rhythm and ST", "Warns of arrest (p244-p245)."),
    ("Pulse oximeter", "Saturation", "Heart rate too", "p245."),
    ("Capnograph", "CO2", "Waveform", "Disconnection and misplacement (p245-p246)."),
])
_add("ga_ch13_oxygen_delivery", _svg_oxygen(), [
    ("Maximum with poly mask", "35%"),
    ("Venti mask principle", "Venturi"),
    ("Oxygen cylinder colour", "Black with white shoulder"),
], "Device Explorer", [
    ("Nasal prongs", "Low flow", "24 to 28%", "p247."),
    ("Venti mask", "Fixed concentration", "Entrains air", "p247."),
    ("Reservoir mask", "High flow", "Up to 90% with valves", "p247."),
])
_add("ga_ch13_iv_equipment", _flow("Setting up an infusion (OMS Reference p247-p248)", [
    ("1 Fluid", "dextrose 5%, saline 0.9%, Ringer lactate"), ("2 Prime", "fill set, half fill Murphy chamber"),
    ("3 Cannulate", "25 G small to 16 G large"), ("4 Advance", "1 to 2 mm, then cannula only"),
    ("5 Three way", "drugs through third port"), ("6 Rate", "15 drops per mL ordinary"),
]), [
    ("Drops per mL ordinary set", "15"),
    ("Crystalloid examples", "5% dextrose, normal saline, Ringer lactate"),
    ("Colloid examples", "Haemaccel, hetastarch"),
], "Infusion Explorer", [
    ("Cannula", "Plastic", "Stays in vein", "Less counter puncture (p247)."),
    ("Scalp needle", "Steel", "Flange and tube", "p247."),
    ("Colloid", "Volume", "Blood loss", "When blood unavailable (p248)."),
])
_add("ga_ch13_video_laryngoscopes", _flow("Newer airway devices (OMS Reference p249)", [
    ("Fiberoptic", "flexible; patient may stay conscious"), ("Glide Scope", "first commercial video"),
    ("McGrath", "camera stick, light, portable"), ("Bullard", "S shaped rigid, suction channel"),
    ("C-Mac", "camera in MacIntosh blade"), ("Airtraq", "disposable optical, two channels"),
    ("Pentax AWS", "tube on blade, screen"), ("Truview", "straight blade, oxygen port"),
], cols=4), [
    ("First commercial video laryngoscope", "Glide Scope"),
    ("Disposable optical laryngoscope", "Airtraq"),
    ("Sensor in video laryngoscopes", "CMOS active pixel sensor"),
], "Scope Explorer", [
    ("Flexible", "Awake", "Difficult airway", "p249."),
    ("Video", "Screen", "Glottic view", "p249."),
    ("Optical", "Disposable", "Airtraq", "p249."),
])

GA_COMPARISONS.append({"id": "comp_ga_blades", "title": "Curved versus Straight Laryngoscope Blade",
                       "table": [["Epiglottis", "Lifted indirectly", "Picked up directly"], ["Use", "Most popular", "Neonates and small children"]]})
GA_COMPARISONS.append({"id": "comp_ga_airways", "title": "Oral versus Nasal Airway",
                       "table": [["Tolerance", "Needs depressed reflexes", "Better with reflexes"], ["Bleeding disorder", "Allowed", "Contraindicated"]]})
GA_CHEAT_KEY_POINTS.append("Equipment: hypoxic mixture is the worst machine hazard; LMA does not protect from aspiration; capnography detects esophageal intubation (p235-p246).")
GA_CHEAT_SECTIONS["ch13"] = {"title": "Ch 13: Equipment Numbers", "content": """| Item | Value |
|---|---|
| Reservoir bag | 1.5-2 L |
| Laryngoscope batteries | two 1.5 V |
| Tube sizes | 2-10.5 mm ID |
| Oral airway | 1-4 |
| LMA | 1-5 |
| Poly mask | up to 35% oxygen |"""}
