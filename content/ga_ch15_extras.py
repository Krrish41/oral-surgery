# -*- coding: utf-8 -*-
"""Chapter 15 (Sedation Techniques for Dentistry): diagrams, flashcards, presets,
cheat rows. Loaded at the end of ga_extras.py. Original inline SVG only."""
from content.ga_extras import (
    _add, _flow, _svg, _t, _b, _line, _title, _GRN, _BLU, _AMB, _RED, _SLT,
    GA_COMPARISONS, GA_CHEAT_KEY_POINTS, GA_CHEAT_SECTIONS,
)


def _svg_levels():
    body = _title("Levels of sedation (OMS Reference p261)")
    for i, (name, resp, air, pal) in enumerate((("Minimal", "responds normally", "airway own", _GRN),
                                                 ("Moderate", "purposeful to voice", "airway own", _BLU),
                                                 ("Deep", "repeated or pain", "may need help", _AMB),
                                                 ("General", "not arousable", "needs help", _RED))):
        x = 16 + i * 154
        h = 56 + i * 40
        body += _b(x, 230 - h, 148, h, [name, resp, air], pal, 9.5)
    body += _line(30, 246, 610, 246) + _t(320, 264, "increasing depression of consciousness", 10, "#0f172a", "middle")
    return _svg(640, 276, body)


def _svg_iv():
    body = _title("Titrating midazolam to the endpoint (OMS Reference p262)")
    body += _line(50, 200, 610, 200) + _line(50, 200, 50, 40)
    body += '<path d="M50 200 H130 V170 H210 V140 H290 V110 H370 V90 H600" fill="none" stroke="#1e3a8a" stroke-width="3"/>'
    body += _line(50, 90, 600, 90, arrow=False, color="#b91c1c", dash=True)
    body += _t(380, 78, "endpoint: slow replies, slurred speech", 10, "#b91c1c", weight="bold")
    body += _t(330, 220, "time (small increments)", 10, "#334155", "middle") + _t(56, 36, "sedation", 10, "#334155")
    body += _b(120, 232, 400, 30, ["Usually 0.03-0.05 mg/kg; about 45 minutes"], _SLT, 10)
    return _svg(640, 272, body)


def _svg_mask():
    body = _title("Inhalational sedation set-up (OMS Reference p264-p265)")
    body += _b(20, 50, 110, 44, ["Oxygen", "5 L per min"], _GRN, 10) + _b(20, 110, 110, 44, ["Nitrous oxide", "10% upward"], _BLU, 10)
    body += _b(190, 72, 140, 60, ["Fail safe mixer", "never 100% N2O"], _SLT, 10)
    body += _line(130, 72, 190, 92) + _line(130, 132, 190, 112)
    body += '<circle cx="520" cy="110" r="46" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>'
    body += '<path d="M488 102 Q470 120 494 134 L512 112 Z" fill="#e0f2fe" stroke="#0369a1" stroke-width="3"/>'
    body += _line(330, 102, 480, 112) + _t(548, 112, "patient", 10, "#0f172a", "middle")
    body += '<ellipse cx="396" cy="166" rx="30" ry="40" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>'
    body += _t(396, 170, "bag", 10, "#0f172a", "middle") + _line(396, 110, 396, 126, arrow=False)
    body += _b(450, 184, 160, 40, ["Scavenging nasal hood", "vent gas outside"], _AMB, 9) + _line(500, 146, 520, 184)
    body += _b(60, 232, 520, 30, ["End with 100% oxygen for at least 3 to 5 minutes"], _RED, 10)
    return _svg(640, 272, body)


def _svg_score():
    body = _title("Discharge scores (OMS Reference p266, Tables 15.1 and 15.2)")
    for x, head, items, pal in ((30, "Modified Aldrete", ["Activity", "Respiration", "Circulation", "Consciousness", "O2 saturation"], _BLU),
                                (340, "PADSS", ["Vital signs", "Ambulation", "Nausea, vomiting", "Pain", "Surgical bleeding"], _GRN)):
        body += _b(x, 34, 270, 30, [head], pal, 11)
        for i, it in enumerate(items):
            body += _b(x, 70 + i * 32, 190, 28, [it], _SLT, 10) + _b(x + 196, 70 + i * 32, 74, 28, ["0 1 2"], pal, 10)
    body += _b(160, 240, 320, 32, ["Discharge when total is 9 or more"], _RED, 11)
    return _svg(640, 282, body)


_add("ga_ch15_levels", _svg_levels(), [
    ("ASA grades for sedation", "I and II"),
    ("Airway in moderate sedation", "No intervention needed"),
    ("Arousal in deep sedation", "Repeated or painful stimulation"),
], "Level Explorer", [
    ("Minimal", "Calm", "Normal response", "Ventilation and circulation unaffected (p261)."),
    ("Moderate", "Drowsy", "Purposeful response", "Airway unaided (p261)."),
    ("Deep", "Asleep", "Painful stimulus", "Airway may need help (p261)."),
    ("General", "Unconscious", "No response", "p261."),
])
_add("ga_ch15_iv_sedation", _svg_iv(), [
    ("Midazolam sedation dose", "0.03 to 0.05 mg/kg"),
    ("Endpoint", "Delayed response and slurred speech"),
    ("Antagonist", "Flumazenil"),
], "IV Explorer", [
    ("Midazolam", "Current", "Short and potent", "No analgesia (p262)."),
    ("Diazepam", "Older", "Active metabolites", "Painful injection (p262)."),
    ("Methohexitone", "Older", "Ultralight anesthesia", "Cardiorespiratory risk (p262)."),
])
_add("ga_ch15_propofol_ketamine", _flow("Propofol and ketamine (OMS Reference p262-p263)", [
    ("Propofol", "infusion, rapid clear recovery, antiemetic"), ("Ketamine", "analgesia, airway open, delayed recovery"),
    ("Ketamine risks", "BP, heart rate, ICP, eye pressure"), ("Cover", "midazolam blunts pressor and dreams"),
    ("Low dose", "0.1-0.5 mg/kg IV"), ("Together", "stable, less respiratory depression"),
]), [
    ("Half life of ketamine", "2 to 3 hours"),
    ("Propofol orientation returns", "5 to 10 minutes"),
    ("Ketamine avoided in", "Hypertension and ischemic heart disease"),
], "Sedative Explorer", [
    ("Propofol", "Hypnotic", "Titratable", "p262."),
    ("Ketamine", "Dissociative", "Analgesic", "p262-p263."),
    ("Mixture", "Balanced", "Stable", "p263."),
])
_add("ga_ch15_drug_combinations", _flow("Sedative combinations (OMS Reference p263)", [
    ("Fentanyl plus hypnotic", "1-2 micrograms per kg; 30-45 min"), ("Neurolept analgesia", "droperidol plus fentanyl; too long"),
    ("Pethidine plus promethazine", "abandoned; 60-90 min"),
]), [
    ("Innovar", "Droperidol and fentanyl"),
    ("Fentanyl duration", "30 to 45 minutes"),
    ("Abandoned mixture", "Pethidine with promethazine"),
], "Combination Explorer", [
    ("Fentanyl", "Current", "Short", "p263."),
    ("Innovar", "Discouraged", "Prolonged", "p263."),
    ("Pethidine mix", "Historical", "Slow recovery", "p263."),
])
_add("ga_ch15_inhalation_sedation", _svg_mask(), [
    ("Relative analgesia popularized by", "Langa, 1966"),
    ("Acceptable ambient nitrous oxide", "About 50 ppm"),
    ("Why unsafe in COPD", "Removes hypoxic drive"),
], "Inhalation Explorer", [
    ("Indication", "Mild anxiety", "Child of reasoning age", "p264."),
    ("Contraindication", "Airway", "Blocked nose, COPD", "p264."),
    ("Staff safety", "Scavenge", "Leak test", "p264."),
])
_add("ga_ch15_n2o_technique", _flow("Nitrous oxide titration (OMS Reference p264-p265)", [
    ("1 Prepare", "fasting, void, remove lenses"), ("2 Oxygen", "5 L per min nasal mask"), ("3 Nitrous", "10%, raise slowly"),
    ("4 Signs", "tingling, tinnitus: reduce slightly"), ("5 Treat", "local anesthetic; 35-40% or less"), ("6 End", "100% O2 3-5 min; escort"),
]), [
    ("Starting oxygen flow", "5 L per minute"),
    ("Starting nitrous concentration", "10%"),
    ("Oxygen at the end", "At least 3 to 5 minutes"),
], "Technique Explorer", [
    ("Start", "Oxygen", "5 L per minute", "p265."),
    ("Titrate", "Nitrous", "Sensory signs", "p265."),
    ("Finish", "Oxygen", "Prevent hypoxia", "p265."),
])
_add("ga_ch15_special_situations", _flow("Sedation in special situations (OMS Reference p265)", [
    ("Heart", "nitrous oxide sedation; slow IV"), ("Asthma", "sevoflurane, propofol, ketamine"),
    ("Epilepsy", "midazolam; nitrous safe without hypoxia"), ("Liver", "nitrous safe; no halothane"),
], cols=4), [
    ("Avoid in asthma", "Isoflurane and thiopentone"),
    ("Avoid in liver disease", "Halothane"),
    ("Benzodiazepine for epileptics", "Midazolam"),
], "Situation Explorer", [
    ("Cardiac", "Oxygen rich", "Less myocardial work", "p265."),
    ("Asthma", "Bronchodilator", "Ketamine ideal", "p265."),
    ("Epilepsy", "Anticonvulsant", "Midazolam", "p265."),
])
_add("ga_ch15_oversedation_discharge", _svg_score(), [
    ("Discharge score", "9 or more"),
    ("Aldrete items", "Activity, respiration, circulation, consciousness, saturation"),
    ("PADSS items", "Vitals, ambulation, nausea, pain, bleeding"),
], "Score Explorer", [
    ("Aldrete", "Recovery", "Five items", "p266."),
    ("PADSS", "Home readiness", "Five items", "p266."),
    ("Oversedation", "Warning", "Slurred, giddy, obstructed", "p265-p266."),
])

GA_COMPARISONS.append({"id": "comp_ga_sedation_route", "title": "Inhalational versus Intravenous Sedation",
                       "table": [["Venipuncture", "Not needed", "Needed"], ["Titration", "Breath to breath", "Increments"], ["Recovery", "Fast", "May be delayed"]]})
GA_CHEAT_KEY_POINTS.append("Sedation: midazolam 0.03-0.05 mg/kg to slurred speech; N2O 35-40% or less; Aldrete and PADSS 9 or more to discharge (p262-p266).")
GA_CHEAT_SECTIONS["ch15"] = {"title": "Ch 15: Levels of Sedation", "content": """| Level | Response | Airway |
|---|---|---|
| Minimal | Normal | Unaffected |
| Moderate | To voice or light touch | No help |
| Deep | To repeated or painful stimulus | May need help |
| General anesthesia | None | Needs help |"""}
