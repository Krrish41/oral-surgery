# -*- coding: utf-8 -*-
"""Chapter 14 (Pharmacology of Anesthetic Drugs): diagrams, flashcards, presets,
cheat rows. Loaded at the end of ga_extras.py. Original inline SVG only."""
from content.ga_extras import (
    _add, _flow, _svg, _t, _b, _line, _title, _GRN, _BLU, _AMB, _RED, _SLT,
    GA_COMPARISONS, GA_CHEAT_KEY_POINTS, GA_CHEAT_SECTIONS,
)


def _svg_phases():
    body = _title("Phases of general anesthesia (OMS Reference p250)")
    body += '<path d="M30 190 L170 70 L450 70 L610 190" fill="none" stroke="#1e3a8a" stroke-width="3"/>'
    body += _line(30, 190, 610, 190, arrow=True)
    body += _b(30, 200, 170, 44, ["Induction", "IV or inhalation"], _GRN, 10)
    body += _b(230, 200, 180, 44, ["Maintenance", "N2O plus halogenated agent"], _BLU, 10)
    body += _b(440, 200, 170, 44, ["Recovery", "emergence"], _AMB, 10)
    body += _t(310, 60, "surgical anesthesia", 11, "#0f172a", "middle", "bold")
    body += _t(36, 84, "depth", 10, "#475569")
    return _svg(640, 256, body)


def _svg_mac():
    body = _title("Pathway of an inhaled agent (OMS Reference p251)")
    for i, (head, sub, pal) in enumerate((("Vaporizer", "oxygen through agent", _AMB), ("Machine", "mixture delivered", _SLT),
                                          ("Alveoli", "MAC measured", _GRN), ("Blood", "blood gas coefficient", _RED), ("Brain", "effect", _BLU))):
        x = 14 + i * 125
        body += _b(x, 60, 112, 56, [head, sub], pal, 9)
        if i:
            body += _line(x - 13, 88, x, 88)
    body += _b(80, 146, 480, 38, ["MAC: alveolar concentration giving no response to skin incision in 50%"], _SLT, 10)
    body += _b(80, 196, 480, 38, ["MAC: halothane 0.75 | isoflurane 1.17 | sevoflurane 1.8 | N2O 1.04"], _AMB, 10)
    return _svg(640, 246, body)


def _svg_guedel():
    body = _title("Guedel stages and planes (OMS Reference p253-p254)")
    rows = [("I Analgesia", "normal pupil", 9, _GRN), ("II Excitement", "dilated, irregular breathing", 14, _AMB),
            ("III plane 1", "conjunctival reflex lost", 9, _BLU), ("III plane 2", "corneal reflex lost", 6, _BLU),
            ("III plane 3", "light reflex lost; intubate", 11, _BLU), ("III plane 4", "apnea near", 15, _RED),
            ("IV Death", "medullary paralysis", 16, _RED)]
    body += _t(400, 34, "pupil", 10, "#0f172a", "middle", "bold")
    for i, (name, note, r, pal) in enumerate(rows):
        y = 42 + i * 36
        body += _b(20, y, 120, 30, [name], pal, 10)
        body += _b(150, y, 200, 30, [note], _SLT, 9)
        body += f'<circle cx="400" cy="{y + 15}" r="17" fill="#ffffff" stroke="#475569" stroke-width="1.4"/>'
        body += f'<circle cx="400" cy="{y + 15}" r="{r}" fill="#111827"/>'
    body += '<path d="M470 118 L610 118 L540 292 Z" fill="#fde68a" stroke="#b45309" stroke-width="2"/>'
    body += _t(540, 108, "muscle tone falls", 10, "#0f172a", "middle")
    return _svg(640, 302, body)


def _svg_n2o():
    body = _title("Nitrous oxide: diffusion hypoxia and zones (OMS Reference p257-p258)")
    body += '<circle cx="130" cy="110" r="66" fill="#e0f2fe" stroke="#0369a1" stroke-width="3"/>'
    body += _t(130, 92, "alveolus", 11, "#0f172a", "middle", "bold") + _t(130, 112, "O2 diluted", 10, "#b91c1c", "middle")
    body += _line(250, 130, 180, 124, color="#b91c1c") + _t(280, 134, "N2O floods out of blood", 10, "#b91c1c")
    body += _b(300, 40, 320, 40, ["Give supplemental oxygen at the end"], _GRN, 10)
    for i, (rng, name, pal) in enumerate((("6-25%", "moderate analgesia", _GRN), ("26-45%", "dissociative", _BLU),
                                          ("46-65%", "analgesic anesthesia", _AMB), ("66-80%", "light anesthesia", _RED))):
        body += _b(20 + i * 152, 200, 146, 46, [rng, name], pal, 9.5)
    return _svg(640, 258, body)


def _svg_nmj():
    body = _title("Neuromuscular junction and relaxants (OMS Reference p259-p260)")
    body += '<path d="M200 36 Q200 110 320 110 Q440 110 440 36 Z" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>'
    body += _t(320, 66, "nerve ending releases acetylcholine", 10, "#14532d", "middle", "bold")
    body += '<path d="M150 160 L220 160 L232 182 L246 160 L300 160 L312 182 L326 160 L380 160 L392 182 L406 160 L490 160 L490 210 L150 210 Z" fill="#fecaca" stroke="#b91c1c" stroke-width="2.5"/>'
    body += _t(320, 200, "motor end plate receptors", 10, "#7f1d1d", "middle", "bold")
    for x in (260, 300, 340, 376):
        body += f'<circle cx="{x}" cy="134" r="6" fill="#facc15" stroke="#a16207"/>'
    body += _b(14, 120, 160, 56, ["Suxamethonium", "mimics acetylcholine,", "depolarizes"], _AMB, 9) + _line(174, 150, 228, 170)
    body += _b(466, 100, 160, 56, ["Nondepolarizer", "competitive block,", "no end plate potential"], _BLU, 9) + _line(466, 140, 396, 172)
    body += _b(100, 222, 440, 34, ["Reversal: neostigmine 0.05-0.07 mg/kg with atropine"], _GRN, 10)
    return _svg(640, 266, body)


_add("ga_ch14_phases_ideal", _svg_phases(), [
    ("Three phases", "Induction, maintenance, recovery"),
    ("Recovery is also called", "Emergence"),
    ("Inhalation induction preferred in", "Small children and difficult IV access"),
], "Phase Explorer", [
    ("Induction", "Start", "Preoxygenate to intubate", "Ends at surgical anesthesia (p250)."),
    ("Maintenance", "Sustain", "N2O with halogenated agent", "p250."),
    ("Recovery", "End", "Agents stopped", "Emergence (p250)."),
])
_add("ga_ch14_inhalation_mac", _svg_mac(), [
    ("Define MAC", "Alveolar concentration with no response to skin incision in 50%"),
    ("MAC of halothane", "0.75"),
    ("Blood gas coefficient of N2O", "0.46"),
], "Agent Explorer", [
    ("Halothane", "Potent", "MAC 0.75", "Sensitizes heart to adrenaline (p252)."),
    ("Isoflurane", "Stable CVS", "MAC 1.17", "Pungent (p252)."),
    ("Sevoflurane", "Day cases", "MAC 1.8", "Smooth induction (p252)."),
])
_add("ga_ch14_stages", _svg_guedel(), [
    ("Stage II", "Excitement"),
    ("Plane for intubation", "Stage III plane 3"),
    ("Corneal reflex lost in", "Stage III plane 2"),
], "Stage Explorer", [
    ("I", "Analgesia", "No reflex lost", "Venipuncture possible (p253)."),
    ("II", "Excitement", "Irregular breathing", "Aspiration risk (p253)."),
    ("III", "Surgical", "Four planes", "p253."),
    ("IV", "Death", "Respiratory arrest", "Resuscitate (p253)."),
])
_add("ga_ch14_ether", _flow("Ether at a glance (OMS Reference p253)", [
    ("Physical", "boiling 35 C, MAC 3.04, blood gas 15"), ("Fire", "inflammable in air, explosive with oxygen"),
    ("Airway", "irritant, salivation: give atropine"), ("Heart", "sympathetic stimulation"),
    ("Metabolic", "blood sugar and CSF pressure rise"), ("Recovery", "PONV in 50%"),
]), [
    ("MAC of ether", "3.04"),
    ("Boiling point", "35 deg C"),
    ("Essential premedication", "Atropine"),
], "Ether Explorer", [
    ("Safety", "Wide margin", "Historic only", "p253."),
    ("Fire", "Explosive", "No cautery", "p253."),
    ("Elimination", "Lungs", "85 to 90%", "p253."),
])
_add("ga_ch14_halothane", _flow("Halothane cautions (OMS Reference p254-p255)", [
    ("Heart", "bradycardia, hypotension, adrenaline arrhythmia"), ("Liver", "hepatitis 1 in 10,000; 3 month gap"),
    ("Temperature", "malignant hyperthermia"), ("Breathing", "progressive depression"),
    ("Analgesia", "weak: add N2O or opioid"), ("Storage", "amber bottle, thymol 0.01%"),
]), [
    ("MAC of halothane", "0.75%"),
    ("Stabilizer", "Thymol 0.01%"),
    ("Gap before repeat exposure", "3 months"),
], "Halothane Explorer", [
    ("Type 1 hepatitis", "Mild", "Deranged tests", "p255."),
    ("Type 2 hepatitis", "Fulminant", "Necrosis", "Mortality 30 to 70% (p255)."),
    ("Adrenaline", "Limit", "1 in 100,000", "p255."),
])
_add("ga_ch14_isoflurane_sevoflurane", _flow("Isoflurane and sevoflurane (OMS Reference p255-p256)", [
    ("Isoflurane", "pungent; maintenance only"), ("Heart", "no catecholamine sensitization"), ("Brain", "preferred in neurosurgery"),
    ("Sevoflurane", "pleasant; choice for induction"), ("Fluoride", "5% metabolized; kidney concern"), ("Children", "postoperative agitation"),
]), [
    ("Induction agent of choice by inhalation", "Sevoflurane"),
    ("Neurosurgery agent", "Isoflurane"),
    ("Ion released by sevoflurane", "Fluoride"),
], "Volatile Explorer", [
    ("Isoflurane", "1.5 to 3%", "Induction dose", "Maintenance 1 to 2% (p256)."),
    ("Sevoflurane", "Fast", "Low blood solubility", "p256."),
    ("Both", "Depressant", "Respiration", "p256."),
])
_add("ga_ch14_nitrous_oxide", _svg_n2o(), [
    ("MAC of nitrous oxide", "105%"),
    ("Cause of diffusion hypoxia", "Rapid outflow of N2O into alveoli"),
    ("Vitamin inhibited", "B12"),
], "Nitrous Explorer", [
    ("Second gas effect", "Induction", "Concentrates other agents", "p257."),
    ("Diffusion hypoxia", "Recovery", "Dilutes oxygen", "p257."),
    ("Closed spaces", "Expansion", "20 times faster", "p257."),
])
_add("ga_ch14_nitrous_practice", _flow("Keeping nitrous oxide safe (OMS Reference p257)", [
    ("Air", "inlets at ceiling, returns at floor"), ("Exchange", "more than 10 per hour"), ("Scavenge", "use a scavenging system"),
    ("Patient", "no mouth breathing or talking"), ("After", "flush with 100% oxygen"), ("Check", "soap test for leaks"),
]), [
    ("Premixed 50:50 gas", "Entonox or Nitronox"),
    ("Air exchange rate", "More than 10 per hour"),
    ("Zone 2", "Dissociative analgesia, 26 to 45%"),
], "Safety Explorer", [
    ("Ventilation", "Room", "Ceiling in, floor out", "p257."),
    ("Practice", "Operator", "Scavenging", "p257."),
    ("Premix", "Cylinder", "2000 psi maximum", "p257."),
])
_add("ga_ch14_iv_agents", _flow("Intravenous induction agents (OMS Reference p258)", [
    ("Thiopentone", "3-5 mg/kg; avoid in porphyria"), ("Ketamine", "1-2 mg/kg; raises BP and ICP"),
    ("Propofol", "1-2.5 mg/kg; pain, egg allergy"), ("Etomidate", "0.2-0.5 mg/kg; adrenal suppression"),
], cols=4), [
    ("Propofol dose", "1 to 2.5 mg/kg"),
    ("Thiopentone contraindication", "Porphyria"),
    ("Etomidate side effect", "Adrenocortical suppression"),
], "IV Agent Explorer", [
    ("Thiopentone", "Barbiturate", "BP falls", "Slow recovery (p258)."),
    ("Ketamine", "Phencyclidine", "BP rises", "Emergence delirium (p258)."),
    ("Propofol", "Phenol", "BP falls most", "Clear recovery (p258)."),
    ("Etomidate", "Imidazole", "Stable", "Clear recovery (p258)."),
])
_add("ga_ch14_muscle_relaxants", _svg_nmj(), [
    ("Depolarizing relaxant", "Suxamethonium"),
    ("Hofmann elimination", "Atracurium"),
    ("Reversal of nondepolarizer", "Neostigmine with atropine"),
], "Relaxant Explorer", [
    ("Suxamethonium", "Depolarizing", "5 to 10 min", "Hyperkalemia (p259)."),
    ("Atracurium", "Nondepolarizing", "30 to 45 min", "Safe in liver and kidney disease (p259)."),
    ("Rocuronium", "Nondepolarizing", "35 to 75 min", "Fast onset (p259)."),
])
_add("ga_ch14_fluids_recovery", _flow("Emergence sequence (OMS Reference p260)", [
    ("1", "turn off the agent"), ("2", "reverse the relaxant"), ("3", "spontaneous breathing, suction"),
    ("4", "patient wakes and obeys"), ("5", "keep haemodynamics stable"), ("6", "recovery unit or intensive care"),
]), [
    ("Fluid rule", "4, 2, 1 mL/kg/h"),
    ("Brief sedation propofol", "1 mg/kg IV"),
    ("Recovery unit", "PACU"),
], "Recovery Explorer", [
    ("PACU", "Routine", "Oxygen, pain, PONV", "p260."),
    ("SICU", "Critical", "Ventilation", "p260."),
    ("Fluids", "Deficit", "4-2-1", "p259."),
])

GA_COMPARISONS.append({"id": "comp_ga_relaxants", "title": "Depolarizing versus Nondepolarizing Relaxants",
                       "table": [["Action", "Acetylcholine mimic", "Competitive antagonist"], ["Reversal", "Not required", "Neostigmine with atropine"]]})
GA_COMPARISONS.append({"id": "comp_ga_iso_sevo", "title": "Isoflurane versus Sevoflurane",
                       "table": [["Smell", "Pungent", "Pleasant"], ["Inhalation induction", "No", "Yes"]]})
GA_CHEAT_KEY_POINTS.append("Anesthetic drugs: MAC halothane 0.75, sevoflurane 1.8, N2O 105%; propofol 1-2.5 mg/kg; neostigmine 0.05-0.07 mg/kg (p251-p260).")
GA_CHEAT_SECTIONS["ch14"] = {"title": "Ch 14: Induction and Relaxant Doses", "content": """| Drug | Dose |
|---|---|
| Thiopentone | 3-5 mg/kg |
| Ketamine | 1-2 mg/kg |
| Propofol | 1-2.5 mg/kg |
| Etomidate | 0.2-0.5 mg/kg |
| Suxamethonium | 1.5-2 mg/kg |
| Atracurium | 0.5 mg/kg |
| Rocuronium | 0.8-1.2 mg/kg |"""}
