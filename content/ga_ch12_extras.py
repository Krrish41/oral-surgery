# -*- coding: utf-8 -*-
"""Chapter 12 (Preanesthetic Preparation and Premedication): diagrams, flashcards,
presets, cheat rows. Loaded at the end of ga_extras.py. Original inline SVG only."""
from content.ga_extras import (
    _add, _flow, _svg, _t, _b, _line, _title, _GRN, _BLU, _AMB, _RED, _SLT,
    GA_COMPARISONS, GA_CHEAT_KEY_POINTS, GA_CHEAT_SECTIONS,
)


def _svg_skin_test():
    body = _title("Local anesthetic skin sensitivity test (OMS Reference p226-p227)")
    body += '<path d="M30 150 Q200 112 420 128 Q520 134 610 120 L610 190 Q500 204 400 196 Q200 186 30 212 Z" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>'
    for x, r in ((130, 9), (290, 11), (450, 15)):
        body += f'<circle cx="{x}" cy="164" r="{r}" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/>'
    body += _b(60, 36, 140, 52, ["Step 1", "1:100, 1 mm bleb", "intradermal"], _GRN, 9) + _line(130, 88, 130, 150)
    body += _b(220, 36, 140, 52, ["Step 2 after 20 min", "1:10, 1 mm bleb"], _AMB, 9) + _line(290, 88, 290, 148)
    body += _b(380, 36, 140, 52, ["Step 3", "1 mL undiluted", "subcutaneous"], _RED, 9) + _line(450, 88, 450, 144)
    body += _b(90, 226, 460, 34, ["Positive: wheal over 1 cm with erythema; each read at 20 minutes"], _SLT, 10)
    return _svg(640, 272, body)


def _svg_ten_a():
    body = _title("Objectives of premedication: 10 A's (OMS Reference p227, Table 12.1)")
    names = ["Anxiolysis", "Analgesia", "Amnesia", "Antisialagogue", "Antiemetic",
             "Antacid", "Allergy prophylaxis", "Antiautonomic", "Anesthetic induction", "Antibiotic"]
    pals = [_GRN, _BLU, _AMB, _RED, _SLT]
    for i, n in enumerate(names):
        x = 20 + (i % 2) * 430
        y = 34 + (i // 2) * 44
        body += _b(x, y, 170, 36, [f"{i + 1}. {n}"], pals[(i // 2) % 5], 9.5)
        body += _line(320, 130, x + (170 if i % 2 == 0 else 0), y + 18, arrow=False, color="#94a3b8")
    body += '<circle cx="320" cy="130" r="62" fill="#ffffff" stroke="#475569" stroke-width="3"/>'
    body += _t(320, 124, "Given 2 hours to", 10, "#0f172a", "middle", "bold")
    body += _t(320, 138, "2 minutes before", 10, "#0f172a", "middle", "bold")
    return _svg(640, 262, body)


def _svg_routes():
    body = _title("Routes of premedication (OMS Reference p227, Table 12.2)")
    body += _b(250, 30, 140, 30, ["Premedication"], _SLT, 11)
    body += _line(290, 60, 160, 86) + _line(350, 60, 480, 86)
    body += _b(80, 86, 160, 30, ["Enteral"], _GRN, 11) + _b(400, 86, 160, 30, ["Parenteral"], _BLU, 11)
    for i, (a, b) in enumerate((("Oral", "commonest; cannot titrate"), ("Sublingual", "no first pass"), ("Rectal", "young children"))):
        body += _b(60, 128 + i * 44, 200, 38, [a, b], _GRN, 9)
    for i, (a, b) in enumerate((("Intranasal", "no first pass"), ("Intramuscular", "rapid, reliable, painful"), ("Intravenous", "listed in Table 12.2"))):
        body += _b(380, 128 + i * 44, 200, 38, [a, b], _BLU, 9)
    return _svg(640, 264, body)


def _svg_bzd():
    body = _title("Benzodiazepines: midazolam and diazepam (OMS Reference p228-p229)")
    body += _b(20, 40, 280, 80, ["Midazolam", "water soluble, no phlebitis", "3 to 5 times as potent", "IM onset 5-10 min, peak 30-60 min"], _GRN, 10)
    body += _b(340, 40, 280, 80, ["Diazepam (gold standard)", "organic solvent, painful injection", "active metabolites, long acting", "oral dose the night before"], _AMB, 10)
    body += _b(200, 160, 240, 40, ["Sedation, anxiolysis,", "anterograde amnesia; no analgesia"], _BLU, 10)
    body += _line(160, 120, 270, 160) + _line(480, 120, 370, 160)
    body += _b(200, 232, 240, 38, ["Flumazenil 0.1-0.5 mg", "antagonist, short acting"], _RED, 10)
    body += _line(320, 232, 320, 204, color="#b91c1c", dash=True)
    return _svg(640, 280, body)


def _svg_ketamine():
    body = _title("Ketamine premedication (OMS Reference p229-p230)")
    body += _b(230, 110, 180, 50, ["KETAMINE", "phencyclidine derivative"], _SLT, 10)
    for x, y, head, sub in ((20, 40, "Oral", "8 to 10 mg/kg"), (440, 40, "Intramuscular", "4 to 5 mg/kg"),
                            (20, 110, "Intravenous", "0.5 to 1 mg/kg"), (440, 110, "Rectal", "1 to 1.5 mg/kg")):
        body += _b(x, y, 180, 40, [head, sub], _BLU, 9.5)
        body += _line(230 if x < 200 else 410, 135, x + (180 if x < 200 else 0), y + 20)
    body += _b(30, 196, 270, 44, ["Good: analgesia, airway reflexes intact,", "rarely respiratory depression"], _GRN, 9.5)
    body += _b(340, 196, 270, 44, ["Bad: heart rate and BP up, salivation,", "emergence delirium"], _RED, 9.5)
    return _svg(640, 252, body)


def _svg_opioid():
    body = _title("Opioid potency against morphine (OMS Reference p230)")
    for i, (name, text, w, pal) in enumerate((("Fentanyl", "50 to 125 times", 470, _RED), ("Morphine", "1", 180, _AMB),
                                              ("Pethidine", "1/10", 110, _BLU), ("Pentazocine", "1/30", 80, _GRN))):
        y = 36 + i * 40
        body += _t(20, y + 19, name, 11, "#0f172a", weight="bold")
        body += _b(110, y, w, 30, [text], pal, 10)
    body += _b(110, 204, 470, 34, ["Antagonist: naloxone (Narcan)"], _SLT, 11)
    body += _t(20, 260, "Schematic bar lengths, not to scale", 9, "#64748b")
    return _svg(640, 272, body)


def _svg_anticholinergic():
    body = _title("Anticholinergic premedicants (OMS Reference p230-p231)")
    body += _b(20, 40, 190, 70, ["Atropine", "best for heart rate", "crosses blood brain barrier", "delirium in elderly"], _AMB, 9.5)
    body += _b(225, 40, 190, 70, ["Glycopyrrolate", "longer, stronger drying", "does not cross barrier", "4 to 8 micrograms per kg"], _GRN, 9.5)
    body += _b(430, 40, 190, 70, ["Scopolamine", "better drying than atropine", "amnesia and sedation", "not freely available"], _BLU, 9.5)
    body += _line(115, 110, 270, 156) + _line(320, 110, 320, 156) + _line(525, 110, 370, 156)
    body += _b(230, 158, 180, 40, ["Muscarinic block", "SA node and glands"], _SLT, 10)
    body += _b(60, 220, 520, 36, ["Give 30 minutes before; pulse low: atropine; pulse over 100: glycopyrrolate; fever: avoid"], _RED, 9.5)
    return _svg(640, 268, body)


def _svg_aspiration():
    body = _title("Aspiration prophylaxis (OMS Reference p231)")
    body += '<path d="M290 40 L290 96 Q214 110 236 180 Q262 240 350 212 Q410 190 404 150 L456 160 L456 136 L390 122 Q362 92 318 96 L318 40 Z" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>'
    body += _b(20, 44, 200, 44, ["Lower esophageal sphincter", "metoclopramide raises tone"], _GRN, 9) + _line(220, 66, 288, 90)
    body += _b(20, 150, 180, 52, ["Acid secretion", "H2 blockers raise pH;", "volume unchanged"], _BLU, 9) + _line(200, 176, 244, 170)
    body += _b(440, 60, 186, 40, ["Pylorus", "metoclopramide relaxes it"], _GRN, 9) + _line(500, 100, 444, 142)
    body += _b(420, 196, 206, 52, ["Stomach content", "clear antacid: pH above 2.5", "particulate harms the lung"], _RED, 9) + _line(420, 214, 360, 200)
    return _svg(640, 262, body)


def _svg_fasting():
    body = _title("ASA preoperative fasting (OMS Reference p232, Table 12.4)")
    for i, (hrs, head, sub, pal) in enumerate((("2 h", "Clear fluids", "water, black coffee", _GRN), ("4 h", "Breast milk", "", _BLU),
                                               ("6 h", "Light meal", "formula, other milk", _AMB), ("8 h", "Heavy meal", "fried, all Indian", _RED))):
        x = 20 + i * 152
        h = 50 + i * 36
        lines = [hrs, head] + ([sub] if sub else [])
        body += _b(x, 218 - h, 146, h, lines, pal, 9.5)
    body += _t(320, 244, "Minimum fasting period before anesthesia", 10, "#0f172a", "middle")
    return _svg(640, 256, body)


def _svg_drug_timeline():
    body = _title("When to stop pre-existing drugs (OMS Reference p233)")
    body += _line(30, 140, 610, 140)
    for x, head, sub, pal, up in ((80, "2-3 weeks", "MAO inhibitor", _RED, True), (230, "48-72 hours", "lithium", _AMB, False),
                                  (370, "24 hours", "levodopa", _BLU, True), (500, "Day of surgery", "oral antidiabetic", _GRN, False)):
        y = 56 if up else 176
        body += f'<circle cx="{x}" cy="140" r="7" fill="{pal[1]}"/>'
        body += _b(x - 66, y, 132, 44, [head, sub], pal, 9.5)
        body += _line(x, 100 if up else 176, x, 132 if up else 148, arrow=False)
    body += _t(590, 130, "surgery", 10, "#0f172a", "middle", "bold")
    body += _b(50, 236, 540, 34, ["Continue: antihypertensives (not MAOI), angina drugs, anticonvulsants, psychotropics with caution"], _SLT, 9.5)
    return _svg(640, 282, body)


_add("ga_ch12_preparation_consent", _svg_skin_test(), [
    ("Positive skin test", "Wheal above 1 cm with erythema"),
    ("First test dilution", "1:100 additive free solution"),
    ("Consent for a minor", "Parent or guardian"),
], "Preparation Explorer", [
    ("Counselling", "Psychological", "Risks, benefits, alternatives", "Often as effective as drugs (p226)."),
    ("Skin test", "Allergy screen", "1:100, 1:10, undiluted", "At least 2 to 3 hours before (p226)."),
    ("Consent", "Legal", "Written, informed, valid", "Special consent for tracheostomy (p227)."),
])
_add("ga_ch12_premed_goals", _svg_ten_a(), [
    ("Define premedication", "Preliminary medication given before surgery with specific goals"),
    ("Number of objectives", "10 A's"),
    ("Amnesia type", "Anterograde"),
], "Objective Explorer", [
    ("Anxiolysis", "Calm", "Relief of apprehension", "First of the 10 A's (p227)."),
    ("Antisialagogue", "Dry", "Saliva and bronchial secretion", "p227."),
    ("Antacid", "Stomach", "Acidity and volume", "p227."),
])
_add("ga_ch12_routes", _svg_routes(), [
    ("Commonest route", "Oral"),
    ("Routes avoiding first pass", "Sublingual and intranasal"),
    ("Drugs given rectally", "Midazolam, ketamine"),
], "Route Explorer", [
    ("Oral", "Enteral", "Slow, erratic", "Cheapest and safest (p227)."),
    ("Intranasal", "Mucosal", "Rapid", "Midazolam, ketamine, fentanyl (p228)."),
    ("Intramuscular", "Injection", "Rapid and reliable", "Needle phobia (p228)."),
])
_add("ga_ch12_benzodiazepines", _svg_bzd(), [
    ("Midazolam IV dose", "0.03 to 0.05 mg/kg"),
    ("Flumazenil dose", "0.1 to 0.5 mg"),
    ("Barbiturates avoided in", "Porphyria"),
], "Sedative Explorer", [
    ("Midazolam", "Short acting", "Water soluble", "IM 0.07 to 0.15 mg/kg (p228)."),
    ("Diazepam", "Long acting", "Organic solvent", "Oral 0.2 to 0.5 mg/kg (p229)."),
    ("Barbiturate", "No analgesia", "Antianalgesic in pain", "Largely replaced (p229)."),
])
_add("ga_ch12_other_sedatives", _svg_ketamine(), [
    ("Ketamine IM dose", "4 to 5 mg/kg"),
    ("Droperidol dose", "2.5 to 7.5 mg IV or IM"),
    ("Lytic cocktail", "Pethidine 50, promethazine 25, chlorpromazine 10 mg"),
], "Agent Explorer", [
    ("Ketamine", "Analgesic", "Raises HR and BP", "Popular in children (p229)."),
    ("Promethazine", "Phenothiazine", "Antisialagogue, antiemetic", "10 to 25 mg (p229)."),
    ("Diphenhydramine", "Antihistamine", "Sedative", "Known allergies, shivering (p229)."),
])
_add("ga_ch12_opioids", _svg_opioid(), [
    ("Fentanyl potency", "50 to 125 times morphine"),
    ("Opioid antagonist", "Naloxone"),
    ("Biliary effect", "Sphincter of Oddi spasm"),
], "Opioid Explorer", [
    ("Morphine", "IM", "Onset 15-30 min", "Analgesia 4 hours (p230)."),
    ("Fentanyl", "Potent", "Onset 30-60 s", "Rigidity and apnea in overdose (p230)."),
    ("Pethidine", "50-100 mg", "Raises heart rate", "Lasts 2 to 4 hours (p230)."),
])
_add("ga_ch12_anticholinergics", _svg_anticholinergic(), [
    ("Does not cross blood brain barrier", "Glycopyrrolate"),
    ("Best amnesic", "Scopolamine"),
    ("Time to dry secretions", "20 to 30 minutes"),
], "Anticholinergic Explorer", [
    ("Atropine", "Heart rate", "Most effective", "Preferred in children (p230-p231)."),
    ("Glycopyrrolate", "Drying", "Long acting", "Preferred in elderly and heart disease (p230-p231)."),
    ("Scopolamine", "Central", "Amnesia", "Not freely available (p230)."),
])
_add("ga_ch12_aspiration_antiemetics", _svg_aspiration(), [
    ("Target gastric pH", "Above 2.5"),
    ("Metoclopramide class", "Dopamine antagonist"),
    ("Commonest antiemetic", "Prochlorperazine"),
], "Prophylaxis Explorer", [
    ("H2 blocker", "pH", "No effect on volume", "Start the night before (p231)."),
    ("Metoclopramide", "Emptying", "Raises sphincter tone", "10 mg orally (p231)."),
    ("Ondansetron", "5-HT blocker", "4 to 8 mg", "Lasts 4 to 8 hours (p232)."),
])
_add("ga_ch12_protocols_fasting", _svg_fasting(), [
    ("Clear fluid fasting", "2 hours"),
    ("Heavy meal fasting", "8 hours"),
    ("Children's oral or nasal midazolam", "0.6 mg/kg"),
], "Protocol Explorer", [
    ("Day surgery", "Simple", "Anticholinergic plus diazepam", "0.25 mg/kg the night before (p232)."),
    ("Maxillofacial", "Major", "Pethidine and promethazine", "50 mg and 25 mg (p232)."),
    ("Children", "Vagal", "Anticholinergic mandatory", "Sedate first, then inject (p232)."),
])
_add("ga_ch12_concurrent_drugs", _svg_drug_timeline(), [
    ("Lithium omitted", "48 to 72 hours before"),
    ("Levodopa omitted", "24 hours before"),
    ("Antihypertensive stopped", "MAO inhibitor"),
], "Drug Therapy Explorer", [
    ("Continue", "Cardiac", "Antihypertensives, angina drugs", "Sip of water (p232)."),
    ("Stop", "Psychiatric", "Lithium, MAOI", "With the psychiatrist (p233)."),
    ("Modify", "Endocrine", "Insulin, steroids", "Sliding scale and cover (p233)."),
])
_add("ga_ch12_other_instructions", _flow("Before going to theatre (OMS Reference p234)", [
    ("Hormones", "estrogen pill stop 4 weeks before major surgery"), ("Smoking", "stop 4 to 6 weeks before"),
    ("Remove", "dentures, lenses, artificial eyes and limbs"), ("Cosmetics", "no lipstick, varnish, mehendi"),
    ("Keep", "hearing aid"), ("Last", "empty bladder; responsible escort"),
]), [
    ("Estrogen pill", "Stop 4 weeks before major elective surgery"),
    ("Ideal smoking cessation", "4 to 6 weeks"),
    ("Aid kept in place", "Hearing aid"),
], "Instruction Explorer", [
    ("Dentures", "Remove", "Airway obstruction", "p234."),
    ("Artificial limb", "Remove", "Electrical burns", "p234."),
    ("Nail varnish", "Avoid", "Hides cyanosis", "p234."),
])

GA_COMPARISONS.append({"id": "comp_ga_midazolam_diazepam", "title": "Midazolam versus Diazepam",
                       "table": [["Solubility", "Water", "Organic solvent"], ["Injection", "No phlebitis", "Painful"], ["Duration", "Short", "Long"]]})
GA_COMPARISONS.append({"id": "comp_ga_atropine_glyco", "title": "Atropine versus Glycopyrrolate",
                       "table": [["Blood brain barrier", "Crosses", "Does not cross"], ["Heart rate", "Raises more", "Raises less"], ["Drying", "Shorter", "Longer"]]})
GA_CHEAT_KEY_POINTS.append("Premedication: 10 A's; fasting 2, 4, 6, 8 hours; lithium off 48-72 h, levodopa 24 h (p227-p233).")
GA_CHEAT_SECTIONS["ch12"] = {"title": "Ch 12: Premedication Doses", "content": """| Drug | Dose as given |
|---|---|
| Midazolam IM / IV | 0.07-0.15 / 0.03-0.05 mg/kg |
| Diazepam oral | 0.2-0.5 mg/kg |
| Ketamine oral / IM | 8-10 / 4-5 mg/kg |
| Glycopyrrolate | 4-8 microgram/kg |
| Metoclopramide oral | 10 mg |
| Ondansetron | 4-8 mg |"""}
