# -*- coding: utf-8 -*-
"""
Support data for Section 17 (Medical Emergencies): original inline SVG
schematics, flashcards, classification presets, comparison pairs and
cheat-sheet rows. Imported by diagrams_data.py, interactive_data.py and
cheat_sheet.py. No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _fc, _flow, _t, _b, _GRN, _BLU, _AMB, _RED, _SLT
from content.onc_extras import _title, _p, _lab, _lead

EMERG_SCHEMATICS = {}
EMERG_FLASHCARDS = {}
EMERG_PRESETS = {}
EMERG_COMPARISONS = []
EMERG_CHEAT_KEY_POINTS = []
EMERG_CHEAT_SECTIONS = {}


def _add(tid, svg, cards, preset_title, types):
    EMERG_SCHEMATICS[tid] = svg
    EMERG_FLASHCARDS[tid] = _fc(cards)
    EMERG_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


def _arrow(d, color="#475569", width=1.6):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" marker-end="url(#trArr)"/>'


# ---------------------------------------------------------------- Chapter 50 schematics
def _svg_cascade():
    body = _title("Coagulation cascade (OMS Reference p1051)")
    body += _t(150, 40, "INTRINSIC (PTT)", 10, "#0369a1", "middle", "bold")
    body += _t(490, 40, "EXTRINSIC (PT)", 10, "#b91c1c", "middle", "bold")
    body += _b(70, 48, 160, 26, ["XII to XIIa (contact)"], _BLU, 9)
    body += _b(70, 90, 160, 26, ["XI to XIa"], _BLU, 9)
    body += _b(50, 132, 200, 26, ["IX to IXa + VIIIa, Ca, PL"], _BLU, 9)
    body += _arrow("M150 74 L150 88") + _arrow("M150 116 L150 130")
    body += _b(400, 90, 180, 40, ["Tissue factor + VII", "VII to VIIa, Ca"], _RED, 9)
    body += _b(250, 180, 140, 28, ["X to Xa"], _AMB, 11)
    body += _arrow("M150 158 L150 194 L248 194") + _arrow("M490 130 L490 194 L392 194")
    body += _b(190, 226, 260, 28, ["Prothrombin to THROMBIN (Va, Ca, PL)"], _AMB, 9)
    body += _b(230, 272, 180, 28, ["Fibrinogen to FIBRIN"], _GRN, 10)
    body += _b(230, 318, 180, 28, ["Stabilized fibrin"], _GRN, 10)
    body += _arrow("M320 208 L320 224") + _arrow("M320 254 L320 270") + _arrow("M320 300 L320 316")
    body += _lab(420, 312, "XIII to XIIIa with Ca")
    body += _lab(14, 368, "Thrombin also activates V, VIII and XIII and aggregates platelets. PL = phospholipid.")
    return _svg(640, 378, body)


def _svg_carotid():
    body = _title("External carotid artery and its ligation sites (OMS Reference p1056-p1057)")
    body += _p("M300 340 L300 250", stroke="#b91c1c", width=14)
    body += _p("M300 250 Q270 210 265 60", stroke="#b91c1c", width=9)
    body += _p("M300 250 Q330 210 335 60", stroke="#b91c1c", width=9)
    body += _lab(314, 320, "Common carotid")
    body += _lab(314, 334, "divides at upper border of thyroid cartilage")
    body += _lab(256, 62, "Internal: no branches", "end", bold=True)
    body += _lab(366, 57, "External carotid", bold=True)
    for y, name in ((224, "Superior thyroid (anterior)"), (190, "Lingual (anterior)"), (158, "Facial (anterior)")):
        body += _p(f"M330 {y} L392 {y - 8}", stroke="#b91c1c", width=4)
        body += _lab(398, y - 5, name)
    for y, name in ((172, "Occipital (posterior)"), (126, "Posterior auricular (posterior)")):
        body += _p(f"M332 {y} L232 {y - 6}", stroke="#b91c1c", width=3)
        body += _lab(226, y - 3, name, "end")
    body += _p("M331 206 L292 198", stroke="#b91c1c", width=2)
    body += _lab(226, 201, "Ascending pharyngeal (medial)", "end")
    body += _p("M335 80 L396 72", stroke="#b91c1c", width=5) + _lab(402, 75, "Maxillary (terminal)")
    body += _p("M335 64 L360 38", stroke="#b91c1c", width=4) + _lab(366, 36, "Superficial temporal")
    body += _p("M316 232 L348 232", stroke="#1e293b", width=4) + _lab(354, 236, "Site 1: above superior thyroid", bold=True)
    body += _p("M320 100 L352 100", stroke="#1e293b", width=4) + _lab(358, 104, "Site 2: retromandibular fossa", bold=True)
    body += _lab(14, 364, "Anastomoses across the midline: one-sided ligation does not give a bloodless field.")
    return _svg(640, 374, body)


def _svg_hemostasis():
    return _flow("Four steps of hemostasis and the types of bleeding (OMS Reference p1049-p1050)", [
        ("1 Vasoconstriction", "spasm of the vessel wall reduces flow"),
        ("2 Platelet plug", "primary hemostasis, within seconds"),
        ("3 Coagulation", "fibrin clot: secondary hemostasis, several minutes"),
        ("4 Organization", "fibrous organization or clot retraction"),
        ("By vessel", "arterial bright and pulsatile; venous dark, even; capillary oozing"),
        ("By time", "primary; intermediate within 8 hours; secondary after 24 hours"),
    ])


def _svg_screening():
    return _flow("Screening tests for a bleeding patient (OMS Reference p1052)", [
        ("Bleeding time", "platelet function; over 10 minutes is risk"),
        ("Platelet count", "150,000-450,000; surgery above 80,000-100,000"),
        ("Prothrombin time", "extrinsic; 12-14 seconds"),
        ("Partial thromboplastin time", "intrinsic; under 45 seconds; long in hemophilia"),
    ], cols=4)


def _svg_local():
    return _flow("Local mechanical and thermal hemostasis (OMS Reference p1052-p1054)", [
        ("Pressure", "gauze for at least 5 minutes; Foley no. 20 for nasopharynx"),
        ("Hemostat and ligature", "3-0 silk large artery; 3-0 catgut small"),
        ("Embolization", "femoral route; coils, foam, spheres"),
        ("Electrosurgery", "small vessels only"),
        ("Cryosurgery", "-20 to -180 degrees C; hemangiomas"),
        ("Argon beam", "vessels under 3 mm; gas embolism risk"),
        ("Lasers", "coagulate while cutting"),
        ("Clips", "titanium Ligaclips"),
        ("Vessel sealer", "up to 7 mm"),
    ])


def _svg_agents():
    return _flow("Chemical and systemic hemostatic agents (OMS Reference p1054-p1055)", [
        ("Styptics", "Monsel solution, tannic acid, Mann, silver nitrate, ferric chloride"),
        ("Bone wax", "plugs bony canals"),
        ("Thrombin, fibrin glue", "make fibrin directly"),
        ("Gelfoam", "gelatin scaffold, moist"),
        ("Oxycel", "dry; not on epithelium"),
        ("Surgicel", "dry or with thrombin; allows epithelium"),
        ("Adrenaline", "1:1,000 topical; 1:80,000-1:200,000 injected"),
        ("Blood products", "whole blood, platelets, FFP, cryoprecipitate"),
        ("Drugs", "adrenochrome, ethamsylate: doubtful"),
    ])


def _svg_hemophilia():
    return _flow("Surgery in the hemophiliac (OMS Reference p1057-p1059)", [
        ("1 Type and level", "A factor VIII, B factor IX; under 1% severe"),
        ("2 Admit and replace", "VIII 50-75% for major surgery; IX 30-50%"),
        ("3 Dose", "units = rise in % x kg / 2"),
        ("4 Block only after cover", "risk of dissecting hematoma"),
        ("5 Local hemostasis", "thrombin, Surgicel, Gelfoam, 5% tranexamic acid"),
        ("6 Avoid", "aspirin and NSAIDs"),
    ])


def _svg_vwd():
    return _flow("Von Willebrand disease and acquired defects (OMS Reference p1059-p1060)", [
        ("Type I, about 70%", "low quantity: desmopressin"),
        ("Type II", "bad quality: IIA, IIB, IIM, IIN; IIB no desmopressin"),
        ("Type III", "severe lack: concentrate, FFP, cryoprecipitate"),
        ("Vitamin K lack", "II, VII, IX, X: 10 mg for 1-3 days"),
        ("Liver disease", "low factors and platelets: FFP"),
        ("All", "local measures; no NSAIDs"),
    ])


def _svg_inr():
    body = _title("Extraction in a patient on oral anticoagulant (OMS Reference p1060-p1061)")
    body += _b(220, 30, 200, 36, ["Check INR", "consult physician"], _SLT, 10)
    body += _b(60, 110, 220, 40, ["INR below 3.5", "simple extraction, no change"], _GRN, 10)
    body += _b(360, 110, 220, 40, ["Higher or major surgery", "individual assessment"], _RED, 10)
    body += _b(60, 190, 220, 40, ["Local measures +", "5% tranexamic mouthwash"], _GRN, 10)
    body += _b(360, 190, 220, 40, ["Stop oral drug, bridge", "with heparin, then operate"], _RED, 10)
    body += _arrow("M290 66 L170 108") + _arrow("M350 66 L470 108") + _arrow("M170 150 L170 188") + _arrow("M470 150 L470 188")
    body += _lab(14, 256, "Antiplatelets: do not stop for extractions. Target INR 2.0-3.0; mechanical valve 3.0-4.5.")
    return _svg(640, 266, body)


def _svg_shock():
    body = _title("Vicious cycle of hypovolemic shock (OMS Reference p1061)")
    boxes = ((250, 30, "Blood or fluid loss"), (440, 90, "Low venous return, low output"),
             (440, 190, "Low arterial pressure"), (250, 250, "Myocardial and vasomotor depression"),
             (40, 190, "Sluggish flow, acidosis"), (40, 90, "Capillary leak, more volume lost"))
    for i, (x, y, s) in enumerate(boxes):
        body += _b(x, y, 170, 34, [s], (_RED, _AMB)[i % 2], 8.5)
    body += _arrow("M420 47 Q500 55 520 88") + _arrow("M525 124 L525 188") + _arrow("M520 224 Q500 262 422 267")
    body += _arrow("M250 267 Q150 262 130 226") + _arrow("M125 190 L125 126") + _arrow("M130 90 Q160 55 248 47")
    body += _lab(335, 140, "Unchecked: irreversible shock", "middle", bold=True)
    body += _lab(335, 156, "Break it: supine, legs raised, warm,", "middle")
    body += _lab(335, 170, "crystalloid, blood, urine over 40 mL/h", "middle")
    return _svg(640, 296, body)


def _svg_shock_types():
    return _flow("Types of shock: fault and first treatment (OMS Reference p1061-p1063)", [
        ("Hypovolemic", "volume lost: fluids and blood"),
        ("Cardiogenic", "pump failure: volume, dopamine 5-10"),
        ("Septic", "infection: fluids, vasopressor, antibiotic, drain"),
        ("Neurogenic", "tone lost: lay supine"),
    ], cols=4)


def _setup50():
    _add("emerg_ch50_types_hemostasis", _svg_hemostasis(),
         [("Define hemorrhage.", "Escape of blood from a blood vessel"), ("Secondary bleeding time?", "After 24 hours to several days"),
          ("Commonest cause?", "Infection"), ("Primary hemostasis?", "Platelet plug")],
         "Types of hemorrhage",
         [("Arterial", "vessel", "Pulsatile, bright red", "Brisk."), ("Venous", "vessel", "Dark, even stream", "Valveless facial veins."),
          ("Capillary", "vessel", "Oozing", "Gauze pressure."), ("Secondary", "time", "After 24 hours", "Usually infection.")])
    _add("emerg_ch50_coagulation", _svg_cascade(),
         [("PTT screens?", "Intrinsic limb"), ("PT screens?", "Extrinsic limb"), ("Meeting point?", "Factor X"), ("Fibrin stabilizer?", "Factor XIII")],
         "Coagulation pathways",
         [("Intrinsic", "PTT", "VIII, IX, XI, XII", "Contact phase."), ("Extrinsic", "PT", "Tissue factor and VII", "Initiation."),
          ("Common", "PT and PTT", "X, V, II, I, XIII", "Fibrin formed.")])
    _add("emerg_ch50_evaluation", _svg_screening(),
         [("Normal PT?", "12-14 seconds"), ("Normal PTT?", "Under 45 seconds"), ("Spontaneous bleed count?", "Below 20,000"), ("BT risk?", "Over 10 minutes")],
         "Screening tests",
         [("BT", "platelet function", "Over 10 minutes risky", "Ivy, Duke, template."), ("Platelets", "count", "150,000-450,000", "Surgery above 80,000."),
          ("PT", "extrinsic", "12-14 s", "Warfarin."), ("PTT", "intrinsic", "Under 45 s", "Hemophilia.")])
    _add("emerg_ch50_local_mechanical", _svg_local(),
         [("Pressure time?", "At least 5 minutes"), ("Foley size?", "No. 20"), ("Sealer limit?", "7 mm"), ("Argon limit?", "Under 3 mm")],
         "Local methods",
         [("Mechanical", "press and tie", "Pressure, ligature, embolization", "First line."), ("Thermal", "heat or cold", "Cautery, cryo, argon, laser", "Small vessels."),
          ("Chemical", "local drugs", "Styptics and dressings", "Oozing.")])
    _add("emerg_ch50_agents", _svg_agents(),
         [("Monsel?", "Ferric subsulfate"), ("Surgicel on epithelium?", "Yes"), ("Platelet unit rise?", "7,000-10,000"), ("FFP volume?", "150 mL")],
         "Hemostatic agents",
         [("Gelfoam", "gelatin", "Scaffold, pressure", "Apply moist."), ("Oxycel", "cellulose", "Artificial clot", "Apply dry."),
          ("Surgicel", "cellulose", "Gelatinous mass", "Epithelium safe."), ("Fibrin glue", "biologic", "Thrombin, fibrinogen, XIII, aprotinin", "Adhesive.")])
    _add("emerg_ch50_arteries", _svg_carotid(),
         [("Facial artery ligation point?", "Lower border anterior to masseter"), ("Lesser's triangle nerve?", "Hypoglossal"),
          ("ECA branchless?", "No, the internal carotid is"), ("Palatal pack time?", "24-48 hours")],
         "Arteries and ligation",
         [("Lingual", "Lesser's triangle", "Through hyoglossus", "Submandibular incision."), ("Facial", "mandible border", "Anterior to masseter", "Protect marginal mandibular."),
          ("Maxillary", "deep", "Transantral", "Pack first."), ("External carotid", "two sites", "Triangle or fossa", "Last resort.")])
    _add("emerg_ch50_hemophilia", _svg_hemophilia(),
         [("Hemophilia A factor?", "VIII"), ("Severe level?", "Under 1%"), ("Factor IX half-life?", "32 hours"), ("Avoid?", "Aspirin, NSAIDs")],
         "Severity of hemophilia",
         [("Severe", "under 1%", "Spontaneous bleeds", "Joints and muscles."), ("Moderate", "1-5%", "Less severe", "Episodes."),
          ("Mild", "over 5%", "After trauma", "Surgery reveals it.")])
    _add("emerg_ch50_vwd_acquired", _svg_vwd(),
         [("VWD inheritance?", "Autosomal dominant"), ("Commonest type?", "Type I"), ("Vitamin K factors?", "II, VII, IX, X"), ("Liver disease replacement?", "FFP")],
         "VWD types",
         [("Type I", "70%", "Low quantity", "Desmopressin."), ("Type II", "quality", "IIA, IIB, IIM, IIN", "IIB fails."),
          ("Type III", "severe", "Near absent", "Blood products.")])
    _add("emerg_ch50_anticoagulants", _svg_inr(),
         [("Normal INR?", "1.0"), ("Extraction limit?", "INR below 3.5"), ("Stop aspirin?", "No"), ("Valve INR?", "3.0-4.5")],
         "INR targets",
         [("Normal", "1.0", "No anticoagulant", "Baseline."), ("Venous and MI", "2.0-3.0", "Standard", "DVT, PE, valve disease."),
          ("Mechanical valve", "3.0-4.5", "High", "Do not stop casually.")])
    _add("emerg_ch50_shock", _svg_shock(),
         [("Urine target?", "Over 40 mL/h"), ("Position?", "Supine, legs raised"), ("First fluid?", "Crystalloid"), ("Severe loss?", "Over 40%")],
         "Blood loss grades",
         [("Mild", "under 20%", "Postural hypotension", "Cool moist skin."), ("Moderate", "20-40%", "Supine hypotension", "Thirst, oliguria."),
          ("Severe", "over 40%", "Agitated, confused", "Deep rapid breathing.")])
    _add("emerg_ch50_shock_other", _svg_shock_types(),
         [("Dopamine dose, cardiogenic?", "5-10 microgram/kg/min"), ("Septic lactate?", "Over 2 mEq/L"), ("Syncope first step?", "Supine"), ("Wedge pressure?", "Over 18 mm Hg")],
         "Other shock types",
         [("Cardiogenic", "pump", "Wedge over 18", "Inotropes."), ("Septic", "sepsis", "MAP under 60", "Highest mortality."),
          ("Neurogenic", "tone", "Bradycardia, hypotension", "Syncope.")])


_setup50()

EMERG_CHEAT_KEY_POINTS.append(
    "Hemorrhage and shock (Ch 50): press 5 minutes; platelets above 80,000-100,000 for minor surgery; "
    "simple extraction with INR below 3.5; urine output above 40 mL/h in shock (OMS Reference, p1049-p1063).")

EMERG_CHEAT_SECTIONS["ch50"] = {
    "title": "Hemorrhage and Shock (Ch 50): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Intermediate and secondary bleeding | Within **8 hours**; after **24 hours** to several days `[p1049]` |
| Platelet count | **150,000-450,000**; spontaneous bleeding below **20,000** `[p1052]` |
| PT and PTT | **12-14 s**; under **45 s** `[p1052]` |
| Factor VIII dose | (desired - initial %) x kg / 2 `[p1058]` |
| Tranexamic acid | **5%** mouthwash; **10 mg/kg** IV `[p1058]` |
| Desmopressin | **0.3 microgram/kg** over 30 minutes `[p1059]` |
| INR | Normal **1.0**; 2.0-3.0; mechanical valve 3.0-4.5 `[p1060]` |
| Shock grades | Under 20%, 20-40%, over 40% `[p1062]` |
| Dopamine | **5-10 microgram/kg/min** in cardiogenic shock `[p1062]` |""",
}

# ---------------------------------------------------------------- Chapter 51 schematics
def _svg_cric():
    body = _title("Cricothyrotomy landmarks (OMS Reference p1077-p1078)")
    body += _p("M150 40 L190 80 L230 40 L250 130 Q190 150 130 130 Z", "#e2e8f0", "#475569", 2)
    body += _p("M140 150 Q190 165 240 150 L238 172 Q190 188 142 172 Z", "#fecaca", "#b91c1c", 2)
    body += _p("M138 196 Q190 214 242 196 L242 224 Q190 242 138 224 Z", "#e2e8f0", "#475569", 2)
    body += _p("M150 240 L150 300 M230 240 L230 300", stroke="#475569", width=2)
    for y in (252, 270, 288):
        body += _p(f"M150 {y} Q190 {y + 9} 230 {y}", stroke="#475569", width=4)
    body += _p("M168 169 L212 169", stroke="#1e293b", width=4)
    body += _lead(248, 90, 330, 70) + _lab(336, 72, "Thyroid cartilage", bold=True)
    body += _lead(212, 169, 330, 130) + _lab(336, 128, "Cricothyroid membrane: horizontal", bold=True)
    body += _lab(336, 142, "incision 1-1.5 cm in lower third")
    body += _lead(240, 215, 330, 200) + _lab(336, 202, "Cricoid cartilage", bold=True)
    body += _lead(230, 272, 330, 260) + _lab(336, 262, "Trachea", bold=True)
    body += _lab(14, 322, "Vertical midline skin incision, open with nasal speculum or scalpel handle, tube 4-4.5; or 13 G needle.")
    return _svg(640, 332, body)


def _svg_cpr():
    return _flow("Basic life support in the dental clinic (OMS Reference p1071-p1073)", [
        ("1 Unresponsive", "not breathing normally: shout, call, ask for AED"),
        ("2 Pulse", "carotid, 5 to 10 seconds"),
        ("3 Compressions", "centre of chest, 2 inches, 100-120 per minute"),
        ("4 Airway", "head tilt and chin lift"),
        ("5 Breaths", "two of 1 second; ratio 30:2"),
        ("6 AED", "pads right infraclavicular and left lateral; resume CPR"),
    ])


def _setup51():
    _add("emerg_ch51_preparedness", _flow("Preventing and preparing for emergencies (OMS Reference p1065)", [
        ("History", "medical, drug, allergy, by the dentist"), ("Vital signs", "pulse, pressure, breathing, temperature"),
        ("ASA grade", "III and IV: consult physician"), ("Anxiety", "stress reduction, sedation"),
        ("Kit", "crash cart, checked drugs"), ("Team", "BLS, ACLS, mock drills")]),
         [("Define medical emergency.", "Sudden unexpected condition needing urgent care"), ("High risk ASA?", "III and IV"),
          ("All staff need?", "BLS"), ("Anxious patient risk?", "Syncope, hyperventilation")],
         "Readiness",
         [("Recognize", "history", "ASA and vital signs", "Modify plan."), ("Equip", "kit", "Drugs and devices", "Ready."),
          ("Train", "team", "BLS and drills", "Know roles.")])
    _add("emerg_ch51_drug_kit", _flow("Emergency kit: drug and indication (OMS Reference p1066)", [
        ("Adrenaline", "anaphylaxis, arrest"), ("Pheniramine", "allergy"), ("Nitroglycerin", "angina"),
        ("Ephedrine", "hypotension"), ("Atropine", "bradycardia"), ("Salbutamol", "bronchospasm"),
        ("Hydrocortisone", "allergy"), ("Glucose, dextrose, glucagon", "hypoglycemia"), ("Diazepam", "seizure"),
        ("Aspirin", "infarction"), ("Naloxone", "opioid"), ("Flumazenil", "benzodiazepine")]),
         [("Allergy antihistamine?", "Pheniramine"), ("Angina drug?", "Nitroglycerin"), ("Bradycardia drug?", "Atropine"), ("Seizure drug?", "Diazepam")],
         "Essential and optional drugs",
         [("Essential", "every clinic", "Ten items", "Table 51.1."), ("Optional", "advanced training", "Eight items", "Table 51.2.")])
    _add("emerg_ch51_equipment", _flow("Emergency equipment (OMS Reference p1066-p1069)", [
        ("AED", "ventricular fibrillation"), ("Oxygen", "E cylinder, 6 L/min about 2 hours"), ("Masks and Ambu bag", "positive pressure"),
        ("Oral and nasal airways", "keep patency"), ("Laryngoscope, tubes, Magill", "tube 7 or 8"), ("Laryngeal mask", "3 or 4, blind"),
        ("Oximeter, glucometer, monitor", "measure"), ("Suction, stethoscope, BP", "assess and clear"), ("IV set and cricothyrotomy", "access and airway")]),
         [("Adult tube?", "7 or 8"), ("Adult laryngeal mask?", "3 or 4"), ("Cylinder type?", "E"), ("Cannula sizes?", "18-22 G")],
         "Equipment groups",
         [("Circulation", "heart", "AED, IV", "Shock and fluids."), ("Airway", "breathing", "Oxygen, bag, tubes", "Ventilate."),
          ("Monitoring", "measure", "Oximeter, glucometer", "Diagnose.")])
    _add("emerg_ch51_drugs_first", _flow("Adrenaline and oxygen doses (OMS Reference p1069-p1070)", [
        ("Arrest", "1 mg IV every 3-5 min, flush 20 mL"), ("Low output", "2-10 microgram/min"), ("Asthma, allergy", "0.3 mg IM 1:1,000"),
        ("Nasal prongs", "25-40% at 1-4 L/min"), ("Face mask", "35-70% at 4-15 L/min"), ("Target", "saturation above 90%")]),
         [("Arrest adrenaline?", "1 mg IV"), ("Mask flow?", "4-15 L/min"), ("Atropinizing dose?", "3 mg"), ("Nitroglycerin dose?", "0.4 mg")],
         "Routes",
         [("IV", "fast", "Adrenaline, diazepam, atropine", "Titrate."), ("IM", "muscle", "Adrenaline, pheniramine", "Reliable."),
          ("Inhaled", "airway", "Salbutamol, oxygen", "Repeatable."), ("Sublingual", "mouth", "Nitroglycerin", "Not swallowed.")])
    _add("emerg_ch51_drugs_second", _flow("Reversal and rescue drugs (OMS Reference p1071)", [
        ("Opioid", "naloxone 0.4 mg"), ("Benzodiazepine", "flumazenil 0.2 mg, max 1 mg"), ("Low sugar", "dextrose 50% or glucagon 1 mg"),
        ("Infarction", "aspirin 150-300 mg chewed"), ("Syncope", "aromatic ammonia"), ("Tachycardia, high BP", "esmolol"),
        ]),
         [("Opioid antidote?", "Naloxone"), ("Benzodiazepine antidote?", "Flumazenil"), ("Glucagon dose?", "1 mg"), ("Ammonia use?", "Syncope")],
         "Antidotes",
         [("Naloxone", "opioid", "0.4 mg/mL", "Re-sedation possible."), ("Flumazenil", "benzodiazepine", "0.1 mg/mL", "Observe an hour."),
          ("Glucagon", "glucose", "1 mg", "Needs glycogen.")])
    _add("emerg_ch51_bls", _svg_cpr(),
         [("Sequence?", "C-A-B"), ("Ratio?", "30:2"), ("Adult depth?", "At least 2 inches"), ("Commonest arrest rhythm?", "Ventricular fibrillation")],
         "Life support levels",
         [("BLS", "all staff", "CPR and AED", "Start at once."), ("ACLS", "surgeon", "Drugs and airway", "Advanced.")])
    _add("emerg_ch51_syncope", _flow("Syncope and hyperventilation (OMS Reference p1073-p1074)", [
        ("Syncope", "anxiety, vagal bradycardia, pale, faint"), ("Treat", "supine, legs up, ammonia, oxygen"),
        ("Overbreathing", "PaCO2 under 35, alkalosis"), ("Cycle", "catecholamines and anxiety"),
        ("Treat", "reassure, cupped hands, no oxygen"), ("Refractory", "diazepam or midazolam")]),
         [("Syncope pulse?", "Slow and feeble"), ("Position?", "Supine, legs raised"), ("PaCO2 limit?", "Below 35 mm Hg"), ("Oxygen in overbreathing?", "No")],
         "Fainting and overbreathing",
         [("Syncope", "vagal", "Bradycardia, hypotension", "Lay flat."), ("Hyperventilation", "anxiety", "Hypocapnea", "Raise CO2.")])
    _add("emerg_ch51_asthma_anaphylaxis", _flow("Anaphylaxis: order of action (OMS Reference p1075)", [
        ("1 Adrenaline", "0.3 mg IM 1:1,000"), ("2 Airway and oxygen", "monitor"), ("3 Saline", "25-30 mL/kg"),
        ("4 Hydrocortisone", "100 mg once stable"), ("5 Obstructed", "cricothyrotomy"), ("6 After", "name the allergen")]),
         [("Anaphylaxis drug?", "Adrenaline"), ("Route?", "IM"), ("Asthma position?", "Upright"), ("Mild allergy drug?", "Pheniramine")],
         "Allergic emergencies",
         [("Mild", "skin", "Slow onset", "Antihistamine."), ("Anaphylaxis", "type I", "Hypotension, airway", "Adrenaline."),
          ("Asthma", "airway", "Wheeze", "Salbutamol.")])
    _add("emerg_ch51_glycemic", _flow("Low or high sugar (OMS Reference p1075-p1076)", [
        ("Hypoglycemia", "sudden; cold wet skin; confusion"), ("Conscious", "sugar by mouth"), ("Unconscious", "dextrose 25-50 mL IV or glucagon 1 mg IM"),
        ("Hyperglycemia", "slow; flushed dry skin; fruity breath"), ("Clinic", "supportive only"), ("Then", "shift to hospital")]),
         [("Commonest cause of low sugar?", "Missed meal"), ("Cold wet skin?", "Hypoglycemia"), ("Fruity breath?", "Ketoacidosis"), ("Glucagon dose?", "1 mg")],
         "Diabetic events",
         [("Hypoglycemia", "common", "Sudden, dangerous", "Give glucose."), ("Hyperglycemia", "rare here", "Days to weeks", "Refer.")])
    _add("emerg_ch51_chest_pain", _flow("Chest pain in the chair (OMS Reference p1076)", [
        ("Stop and oxygen", "reduce demand, raise supply"), ("Nitroglycerin", "0.4 mg, every 5 min, max 3 in 15"), ("No relief", "think infarction"),
        ("Aspirin", "150-325 mg chewed"), ("Transfer", "cardiologist early"), ("Arrest", "CPR and AED")]),
         [("Angina duration?", "Within 5 minutes"), ("Contraindication to nitrate?", "Hypotension"), ("Aspirin dose?", "150-325 mg"), ("Damage in infarction?", "Permanent")],
         "Cardiac pain",
         [("Angina", "reversible", "Brief, effort related", "Nitroglycerin."), ("Infarction", "clot", "Persistent, damaging", "Aspirin and transfer.")])
    _add("emerg_ch51_seizure_overdose", _flow("Seizure and overdose (OMS Reference p1076-p1077)", [
        ("Protect", "on side, pad head"), ("Never", "restrain, gag or ventilate in the fit"), ("Status", "diazepam 10 mg IV over 2 min"),
        ("Lidocaine early", "agitation, tinnitus, tremor"), ("Lidocaine late", "low pressure, slow heart, arrest"), ("Lidocaine care", "no antidote: support")]),
         [("Status drug?", "Diazepam"), ("Active seizure length?", "1-2 minutes"), ("Lidocaine antidote?", "None"), ("Opioid antidote?", "Naloxone")],
         "Neurological emergencies",
         [("Epilepsy", "seizure", "Tonic-clonic", "Protect."), ("Local anesthetic", "toxicity", "Excite then depress", "Support.")])
    _add("emerg_ch51_foreign_body", _svg_cric(),
         [("Narrowest adult airway?", "Glottis"), ("Child under 5?", "Subglottis"), ("Infant manoeuvre?", "Back slaps, chest thrusts"), ("Incision?", "1-1.5 cm horizontal")],
         "Choking",
         [("Mild", "coughing", "Air moves", "Encourage cough."), ("Severe", "silent", "No speech or breath", "Thrusts."),
          ("Failed", "surgical", "Obstruction persists", "Cricothyrotomy.")])
    _add("emerg_ch51_bp", _flow("Blood pressure emergencies (OMS Reference p1078-p1079)", [
        ("Low with slow pulse", "supine, atropine 0.5 mg to 3 mg"), ("Low, normal pulse", "saline, ephedrine 25 mg, phenylephrine"), ("Postural", "raise chair slowly"),
        ("High, no symptoms", "time out, usual drug"), ("High with symptoms", "esmolol 0.5 mg/kg"), ("Stroke signs", "do not lower pressure")]),
         [("Hypotension level?", "Systolic below 90"), ("Nifedipine sublingual?", "Not recommended"), ("Stroke and high BP?", "Do not lower"), ("Atropine maximum?", "3 mg")],
         "Pressure problems",
         [("Vasovagal", "slow pulse", "Atropine", "Supine first."), ("Hypovolemic", "fasting", "Fluids", "Saline."),
          ("Hypertensive", "symptoms", "Esmolol", "Titrate.")])
    _add("emerg_ch51_stroke", _flow("Stroke and TIA (OMS Reference p1079)", [
        ("Who", "old, hypertensive, diabetic, atherosclerotic"), ("TIA", "slurred speech, weakness; gone within 24 h"), ("Stroke", "consciousness, speech, face, one side"),
        ("Act", "urgent hospital transfer"), ("Meanwhile", "position, suction, monitor, oxygen"), ("Avoid", "lowering blood pressure")]),
         [("TIA duration?", "Usually under 24 hours"), ("TIA referral?", "Neurologist at once"), ("Lower pressure?", "No"), ("Oxygen?", "Yes")],
         "Cerebral events",
         [("TIA", "transient", "Recovers", "Warning."), ("Stroke", "persisting", "Deficit", "Transfer.")])


_setup51()

EMERG_CHEAT_KEY_POINTS.append(
    "Dental emergencies (Ch 51): adrenaline 0.3 mg IM for anaphylaxis; sugar for hypoglycemia; nitroglycerin 0.4 mg for angina; "
    "diazepam 10 mg IV in status epilepticus; C-A-B and 30:2 for arrest (OMS Reference, p1065-p1079).")

EMERG_CHEAT_SECTIONS["ch51"] = {
    "title": "Medical Emergencies in the Clinic (Ch 51): Drug Doses",
    "content": """| Emergency | First measures and dose (`OMS Reference`) |
|---|---|
| Syncope | Supine, legs raised, aromatic ammonia `[p1074]` |
| Hyperventilation | Reassure, cupped hands, no oxygen `[p1074]` |
| Asthma | Upright, salbutamol, oxygen 4-6 L/min `[p1074]` |
| Anaphylaxis | Adrenaline **0.3 mg IM**; saline 25-30 mL/kg `[p1075]` |
| Hypoglycemia | Oral sugar; 50% dextrose 25-50 mL; glucagon 1 mg `[p1076]` |
| Angina, infarction | Nitroglycerin **0.4 mg**; aspirin 150-325 mg `[p1076]` |
| Status epilepticus | Diazepam **10 mg IV** `[p1076]` |
| Opioid, benzodiazepine | Naloxone 0.4 mg; flumazenil 0.2 mg to 1 mg `[p1077]` |
| Hypotension with bradycardia | Atropine 0.5 mg, up to 3 mg `[p1078]` |
| Cardiac arrest | CPR 30:2, AED, adrenaline 1 mg IV `[p1069-p1073]` |""",
}

# ---------------------------------------------------------------- Chapter 52 schematics
def _svg_compression():
    body = _title("External cardiac compression: posture and hand site (OMS Reference p1083-p1084)")
    body += _p("M40 230 L420 230", stroke="#475569", width=3)
    body += _p("M60 228 Q60 190 100 190 L330 190 Q370 195 372 228 Z", "#e2e8f0", "#475569", 2)
    body += '<circle cx="398" cy="208" r="22" fill="#fde68a" stroke="#475569" stroke-width="2"/>'
    body += _p("M236 184 L262 184 L262 190 L236 190 Z", "#fbbf24", "#92400e", 1.5)
    body += _p("M242 184 L246 80 M256 184 L254 80", stroke="#0369a1", width=9)
    body += _p("M250 80 L190 110 L170 200", stroke="#0369a1", width=11)
    body += '<circle cx="262" cy="56" r="18" fill="#bae6fd" stroke="#0369a1" stroke-width="2"/>'
    body += _arrow("M290 110 L290 178", "#b91c1c", 3)
    body += _lead(250, 130, 420, 80) + _lab(426, 82, "Elbows locked, arms straight", bold=True)
    body += _lead(256, 86, 420, 56) + _lab(426, 58, "Shoulders over hands", bold=True)
    body += _lead(262, 187, 420, 140) + _lab(426, 138, "Heel of hand, lower half", bold=True)
    body += _lab(426, 152, "of sternum, fingers locked")
    body += _lab(300, 130, "2 to 2.4 inches", color="#b91c1c", bold=True)
    body += _lab(14, 258, "Rate 100-120 per minute (current standard), full release, ratio 30:2.")
    return _svg(640, 268, body)


def _setup52():
    _add("emerg_ch52_arrest", _flow("Cardiac arrest: time and diagnosis (OMS Reference p1080-p1081)", [
        ("Unresponsive", "no or abnormal breathing"), ("No central pulse", "carotid or femoral"), ("Other signs", "no heart sounds, dilated pupils, cyanosis"),
        ("4 minutes", "brain damage begins"), ("7 minutes", "irreversible damage"), ("3-5 minutes", "defibrillate VF")]),
         [("Define cardiac arrest.", "Inability of the heart to sustain effective output"), ("Irreversible damage?", "About 7 minutes"),
          ("ROSC?", "Return of spontaneous circulation"), ("Indication for CPR?", "Unresponsive, not breathing normally")],
         "Causes of arrest",
         [("Cardiac", "heart", "Coronary disease, blocks", "Commonest group."), ("Hypoxia", "airway", "Obstruction", "Ventilate."),
          ("Drugs and electrolytes", "chemical", "Adrenaline, potassium", "Correct.")])
    _add("emerg_ch52_airway", _flow("Airway in basic life support (OMS Reference p1081-p1082)", [
        ("Position", "supine on a firm surface"), ("1 Open mouth", "clear vomitus, dentures"), ("2 Head tilt, chin lift", "tongue off pharynx"),
        ("3 Jaw thrust", "lift both mandibular angles"), ("Adjuncts", "Guedel, Safar, laryngeal mask"), ("Obstructed", "back blows, thrusts, finger sweep")]),
         [("Triple maneuver?", "Open, tilt and lift, jaw thrust"), ("What obstructs?", "Tongue and pharyngeal tissue"), ("Back blows?", "Four"), ("Heimlich thrusts?", "6-10")],
         "Airway methods",
         [("Head tilt-chin lift", "two hands", "Head back", "Simple."), ("Jaw thrust", "angles", "Mandible forward", "Both hands."),
          ("Adjunct", "device", "Oral airway, mask", "If available.")])
    _add("emerg_ch52_breathing", _flow("Expired air resuscitation (OMS Reference p1082-p1083)", [
        ("Check", "listen, look, auscultate"), ("Mouth to mouth", "nose pinched, 2 slow breaths"), ("Mouth to nose", "mouth cannot be sealed"),
        ("Mouth to airway", "over an airway"), ("Barrier", "mask or face shield, one-way valve"), ("Mouth to mask", "both hands seal; oxygen port")]),
         [("Initial breaths?", "Two"), ("Mouth to nose when?", "Mouth cannot be sealed"), ("Valve purpose?", "Protect rescuer"), ("Slow breaths why?", "Less gastric distension")],
         "Ventilation routes",
         [("Mouth to mouth", "direct", "Fast", "No equipment."), ("Mouth to nose", "nasal", "Trismus", "Close mouth."), ("Mouth to mask", "barrier", "Two-hand seal", "Oxygen possible.")])
    _add("emerg_ch52_compression", _svg_compression(),
         [("Site?", "Lower half of sternum"), ("Depth?", "2 to 2.4 inches"), ("Current rate (extra)?", "100-120"), ("Elbows?", "Locked")],
         "Compression points",
         [("Position", "firm", "Supine", "On chair is acceptable."), ("Hands", "heel", "Interlocked", "Lower sternum."), ("Force", "body weight", "Straight down", "Full release.")])
    _add("emerg_ch52_acls", _flow("ACLS surveys and drugs (OMS Reference p1084-p1086)", [
        ("First ABCD", "airway, breathing, circulation, defibrillation"), ("Second ABCD", "intubate, ventilate, IV and drugs, diagnose"), ("Adrenaline", "10 microgram/kg every 5 min"),
        ("Atropine", "bradycardia with low pressure"), ("Lignocaine", "VT: 1 then 0.5 mg/kg"), ("Calcium, bicarbonate", "specific indications")]),
         [("Drug of choice?", "Adrenaline"), ("Lignocaine maximum?", "3 mg/kg"), ("Calcium dose?", "10 mg/kg"), ("D of first survey?", "Defibrillation")],
         "Arrest drugs",
         [("Adrenaline", "pressor", "All arrests", "Coronary perfusion."), ("Atropine", "vagolytic", "Bradycardia", "0.5 mg."),
          ("Lignocaine", "antiarrhythmic", "VT", "Infusion."), ("Bicarbonate", "buffer", "Acidosis", "Side effects.")])
    _add("emerg_ch52_outcome", _flow("Complications and outcome of CPR (OMS Reference p1086)", [
        ("Chest", "rib fractures, pneumothorax"), ("Abdomen", "gastric and splenic rupture"), ("Ischemia", "kidney, brain, liver"),
        ("Good", "arrest under 6 min, CPR under 15 min"), ("Poor", "both exceeded: survival almost nil"), ("Recovery", "neurological 50%")]),
         [("Rib complication?", "Fracture"), ("Good arrest time?", "Under 6 minutes"), ("Good CPR time?", "Under 15 minutes"), ("Neuro recovery?", "50%")],
         "Outcome",
         [("Favourable", "early", "Short arrest and CPR", "Satisfactory."), ("Unfavourable", "late", "Long arrest and CPR", "Poor.")])


_setup52()

EMERG_CHEAT_KEY_POINTS.append(
    "CPR (Ch 52): brain damage at 4 minutes, irreversible at 7; adult depth 2 to 2.4 inches; current rate 100-120 and ratio 30:2 "
    "(the chapter prints older figures) (OMS Reference, p1080-p1086).")

EMERG_CHEAT_SECTIONS["ch52"] = {
    "title": "Cardiopulmonary Resuscitation (Ch 52): Numbers",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Brain damage | About **4** minutes; irreversible about **7** `[p1080]` |
| Defibrillation | Within **3-5 minutes** of VF `[p1080]` |
| Back blows, thrusts | **4** and **6-10** `[p1082]` |
| Depth | **2 to 2.4 inches** `[p1084]` |
| Rate | Printed 100-200 and 80-100; current standard **100-120** `[p1083-p1084]` |
| Adrenaline | **10 microgram/kg** every 5 minutes `[p1085]` |
| Lignocaine | 1 then 0.5 mg/kg; maximum **3 mg/kg** `[p1085]` |
| Outcome | Arrest under **6** and CPR under **15** minutes `[p1086]` |""",
}

# ---------------------------------------------------------------- Chapter 53 schematics
# Recent Advances (Section 18) registers into the same dictionaries so that one
# import wires Sections 17 and 18.
def _svg_pet():
    body = _title("Principle of PET with FDG (OMS Reference p1089-p1090)")
    body += _b(20, 40, 150, 40, ["FDG injected", "into a vein"], _BLU, 9)
    body += _b(200, 40, 170, 40, ["Trapped in cells as", "2-deoxyglucose-6-phosphate"], _AMB, 9)
    body += _b(400, 40, 150, 40, ["F-18 emits", "a positron"], _RED, 9)
    body += _arrow("M170 60 L198 60") + _arrow("M370 60 L398 60")
    body += '<circle cx="320" cy="170" r="14" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/>'
    body += _lab(320, 204, "annihilation with an electron", "middle", bold=True)
    body += _arrow("M302 170 L110 170", "#b45309", 2.5) + _arrow("M338 170 L530 170", "#b45309", 2.5)
    body += _arrow("M475 80 Q430 130 336 158")
    for x in (60, 530):
        body += _p(f"M{x} 135 L{x + 40} 135 L{x + 40} 205 L{x} 205 Z", "#e2e8f0", "#475569", 2)
    body += _lab(80, 224, "Detector", "middle") + _lab(550, 224, "Detector", "middle")
    body += _lab(206, 160, "two gamma photons, 180 degrees apart", "middle")
    body += _lab(14, 248, "Malignant cells use more glucose; CT fused on the same device supplies the anatomy.")
    return _svg(640, 258, body)


def _svg_delta():
    body = _title("Condylar stress lines and delta plate (OMS Reference p1101)")
    body += _p("M250 300 L250 150 Q250 95 225 70 Q215 40 245 36 Q285 34 290 66 L300 100 Q325 130 345 75 L372 68 L380 300 Z", "#f5e6c8", "#92400e", 2)
    body += _p("M254 290 Q252 150 232 66", stroke="#2563eb", width=3, dash=True)
    body += _p("M376 290 L366 90 M290 92 Q320 140 356 100", stroke="#b91c1c", width=3, dash=True)
    body += _p("M272 110 L252 215 L320 215 Z", "none", "#475569", 8)
    for x, y in ((272, 92), (272, 112), (254, 214), (320, 214)):
        body += f'<circle cx="{x}" cy="{y}" r="5" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>'
    body += _p("M272 110 L272 90", stroke="#475569", width=8)
    body += _lead(244, 180, 180, 180) + _lab(174, 176, "Compressive: posterior", "end", "#2563eb", bold=True)
    body += _lead(368, 170, 420, 170) + _lab(426, 168, "Tensile: anterior border", color="#b91c1c", bold=True)
    body += _lab(426, 182, "and below sigmoid notch", color="#b91c1c")
    body += _lead(318, 205, 420, 230) + _lab(426, 232, "Delta plate: 20 mm long,", bold=True)
    body += _lab(426, 246, "5 mm top, 12 mm base, 1 mm thick")
    return _svg(640, 312, body)


def _setup53():
    _add("adv_ch53_imaging", _svg_pet(),
         [("PET tracer?", "FDG"), ("MRI radiation?", "None"), ("CT best for?", "Bone"), ("PET mimic?", "Tuberculous node")],
         "Imaging modalities",
         [("CT", "bone", "3D, DICOM", "Models."), ("MRI", "soft tissue", "No radiation", "TMJ, tumor."),
          ("PET/CT", "metabolic", "FDG uptake", "Staging.")])
    _add("adv_ch53_models_guides", _flow("Digital planning workflow (OMS Reference p1090-p1092)", [
        ("1 Scan", "CT, CBCT or MRI: DICOM"), ("2 Virtual model", "add surface images"), ("3 Plan", "osteotomy, implant, mirror"),
        ("4 Print", "stereolithography and others"), ("5 Prepare", "prebent plate, guide, custom implant"), ("6 Operate", "shorter and exact")]),
         [("Commonest printing method?", "Stereolithography"), ("Surface accuracy?", "0.5 mm"), ("Plate use of model?", "Prebending"), ("Scan file type?", "DICOM")],
         "3D technologies",
         [("Surface imaging", "face", "Stereophotogrammetry, laser", "Soft tissue."), ("Prototyping", "model", "Layered build", "Rehearse."),
          ("Guides", "template", "From virtual plan", "Transfer.")])
    _add("adv_ch53_navigation_robotics", _flow("Navigation and robotic surgery (OMS Reference p1092-p1093)", [
        ("Virtual patient", "from preoperative scans"), ("Fiducial markers", "same points on both"), ("Trackers", "optical or electromagnetic"),
        ("Live position", "patient and instrument"), ("Robot", "surgeon controls the arm"), ("TORS", "less blood loss, scar and stay")]),
         [("Fiducials?", "Stable tracking landmarks"), ("Tracking sources?", "Optical, electromagnetic"), ("Robot?", "da Vinci"), ("TORS means?", "Transoral robotic system")],
         "Computer aided surgery",
         [("Navigation", "tracks", "Fiducial based", "Guides the hand."), ("Robotics", "moves", "Surgeon controlled", "Minimal access.")])
    _add("adv_ch53_endoscopy", _flow("Uses of the endoscope (OMS Reference p1093-p1094)", [
        ("Sinus", "functional endoscopic sinus surgery"), ("Skull and face", "synostosis, brow lift, frontal sinus"), ("Orbit", "decompression"),
        ("Condyle", "transoral fixation, no visible scar"), ("Salivary duct", "stones, strictures, plugs"), ("Airway and TMJ", "fiberoptic intubation, arthroscopy")]),
         [("First use?", "Sinus surgery"), ("Duct scope?", "Sialoendoscope"), ("Nerve spared?", "Facial"), ("Stricture therapy?", "Balloon dilation")],
         "Endoscopic fields",
         [("Sinus", "standard", "FESS", "First use."), ("Trauma", "condyle", "Transoral", "Hidden scar."), ("Gland", "duct", "Sialoendoscopy", "Gland saved.")])
    _add("adv_ch53_tissue_engineering", _flow("Tissue engineering triad (OMS Reference p1094-p1096)", [
        ("Stem cells", "marrow, fat, dental tissues"), ("Scaffold", "resorbable, CAD/CAM shaped"), ("Signals", "BMPs, TGF beta-1, VEGF"),
        ("Construct", "cells on scaffold, ex vivo"), ("Implant", "into the defect"), ("Limit", "blood supply")]),
         [("Triad?", "Cells, scaffold, signals"), ("Approved BMP?", "rhBMP-2"), ("Construct?", "Scaffold plus cells"), ("Main limit?", "Blood supply")],
         "Cell sources",
         [("Marrow and fat", "adult", "Autologous", "Clinical."), ("Dental", "adult", "Pulp, follicle", "Third molars."), ("Embryonic", "research", "Blastocyst", "Teratoma risk.")])
    _add("adv_ch53_local_anesthesia", _flow("Advances in local anesthesia (OMS Reference p1096-p1097)", [
        ("Articaine", "4% amide, 7 mg/kg, ester side chain"), ("Better diffusion", "buccal infiltration reaches palate"), ("Reversal", "phentolamine mesylate, alpha blocker"),
        ("Limits", "not under 6 years or 15 kg"), ("Devices", "VibraJect, DentalVibe, Accupal"), ("Computer", "CompuDent")]),
         [("Articaine maximum?", "7 mg/kg"), ("Reversal agent?", "Phentolamine"), ("Metabolism?", "Plasma and liver"), ("Equals which lidocaine?", "2%")],
         "Newer options",
         [("Articaine", "drug", "4% with adrenaline", "Infiltration."), ("Phentolamine", "reversal", "Vasodilator", "Shorter numbness."), ("Vibration", "device", "Gate effect", "Less pain.")])
    _add("adv_ch53_tmj", _flow("TMJ advances (OMS Reference p1097)", [
        ("Arthroscopy", "two portals: scope and probe"), ("One point", "1.2 mm scope, 18 G size"), ("Laser", "cuts through the scope"),
        ("Gap arthroplasty", "leaves dead space"), ("Buccal fat pad", "preauricular route, fills space"), ("Result", "no clot, less reankylosis")]),
         [("One point scope?", "1.2 mm"), ("Portals?", "Two"), ("Interposed tissue?", "Buccal pad of fat"), ("Fat found?", "Anteromedial to coronoid")],
         "TMJ procedures",
         [("Arthrocentesis", "lavage", "Minimal", "Office."), ("Arthroscopy", "vision", "Two portals", "Lysis."), ("Fat flap", "open", "Fills gap", "Prevents reankylosis.")])
    _add("adv_ch53_fixation_resorbable", _flow("Newer fixation: IMF and resorbable (OMS Reference p1098-p1100)", [
        ("IMF screws", "quick; avoid roots"), ("Rapid IMF", "bands and elastic chain, 3 weeks"), ("PLLA", "strong, slow"),
        ("PLDA", "weak, fast"), ("Resorption", "hydrolysis, 12-24 months"), ("SonicWeld", "ultrasonic pin welds to plate")]),
         [("Strongest polymer?", "PLLA"), ("Resorption time?", "12-24 months"), ("IMF screw risk?", "Root injury"), ("SonicWeld energy?", "Ultrasound")],
         "Fixation materials",
         [("Titanium", "metal", "Strong", "Artifact, removal."), ("PLA/PGA", "polymer", "Disappears", "Bulky."), ("PDLLA pin", "weld", "10 weeks strength", "Not load bearing.")])
    _add("adv_ch53_fixation_plates", _svg_delta(),
         [("3D plate author?", "Farmand, 1992"), ("Tensile border?", "Anterior"), ("Locking angle range?", "15 degrees either way"), ("Pore size?", "100-250 micrometres")],
         "Plate designs",
         [("Locking", "internal fixator", "Screw threads into plate", "No compression."), ("3D", "quadrangle", "Crossbars", "Shape gives stability."),
          ("Delta", "condyle", "Triangular", "High neck fractures."), ("Trapezoidal", "condyle", "Follows strain lines", "Stable.")])
    _add("adv_ch53_hemostats", _flow("Newer topical hemostats (OMS Reference p1103-p1105)", [
        ("Ostene", "soluble bone hemostat, 48 h"), ("ActCel, Gelitacel", "cellulose gauzes"), ("Chitosan", "charge traps red cells"),
        ("HemoStase", "plant powder, 24-48 h"), ("QuikClot", "activates XI and XII"), ("Floseal", "thrombin and gelatin"),
        ("Fibrin sealant", "10-14 days, dry field"), ("Artiss", "premixed, skin grafts"), ("Feracrylum", "activates thrombin, antimicrobial")]),
         [("Bone wax substitute?", "Ostene"), ("Factor independent?", "Chitosan"), ("Floseal needs?", "Fibrinogen"), ("Gelitacel absorbed?", "96 hours")],
         "Hemostats by action",
         [("Mechanical", "barrier", "Ostene, gauzes", "Physical."), ("Charge", "cells", "Chitosan", "Factor free."), ("Biological", "fibrin", "Floseal, sealants", "Potent.")])
    _add("adv_ch53_atraumatic", _flow("Atraumatic extraction tools (OMS Reference p1105-p1108)", [
        ("Luxator", "thin blade, apical force"), ("Manual periotome", "2-3 mm taps, proximal"), ("Powered periotome", "10 settings, 2-4 mm"),
        ("Piezotome", "piezosurgery tip"), ("Easy X-TRAC", "screw and lever"), ("Physics forceps", "class I lever with bumper")]),
         [("Avoid which side?", "Buccal"), ("Physics forceps fulcrum?", "Bumper"), ("Periotome principle?", "Wedge"), ("Screw reuse?", "Three times")],
         "Tools",
         [("Cut ligament", "blade", "Luxator, periotomes, piezotome", "Sever."), ("Pull", "screw", "Easy X-TRAC", "Single roots."), ("Lever", "forceps", "Physics forceps", "Loosen.")])
    _add("adv_ch53_dissection_sterilization", _flow("Dissection and sterilization (OMS Reference p1108-p1109)", [
        ("Harmonic scalpel", "25-55 kHz, less heat"), ("Plasma dissector", "bipolar, 40-70 degrees C"), ("Sterrad", "peroxide plasma, vacuum"),
        ("Conditions", "37-44 degrees C, 55-75 min"), ("By-products", "oxygen and water"), ("Not for", "cotton, linen, paper")]),
         [("Scalpel frequency?", "25-55 kHz"), ("Sterilizer temperature?", "37-44 degrees C"), ("Aeration needed?", "No"), ("Unsuitable?", "Paper and cloth")],
         "Devices",
         [("Ultrasonic", "vibration", "Cut and coagulate", "Little heat."), ("Plasma", "ionized saline", "Bipolar", "Bloodless."), ("Sterilizer", "radicals", "Low temperature", "Kills spores.")])


_setup53()

EMERG_CHEAT_KEY_POINTS.append(
    "Recent advances (Ch 53): articaine 4% maximum 7 mg/kg; PLLA strongest resorbable polymer; one point scope 1.2 mm; "
    "plasma sterilizer 37-44 degrees C (OMS Reference, p1089-p1109).")

EMERG_CHEAT_SECTIONS["ch53"] = {
    "title": "Recent Advances (Ch 53): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Surface imaging accuracy | **0.5 mm** `[p1090]` |
| Articaine | **4%**, maximum **7 mg/kg**, FDA 2000 `[p1096]` |
| Phentolamine | FDA 2009; not under 6 years or 15 kg `[p1096]` |
| One point arthroscope | **1.2 mm** `[p1097]` |
| Resorbable plates | 12-24 months; PLLA strongest `[p1098]` |
| 3D plate | Farmand, **1992** `[p1101]` |
| Porous polyethylene pores | **100-250 micrometres** `[p1103]` |
| Harmonic scalpel | **25-55 kHz** `[p1108]` |
| Plasma sterilizer | **37-44 degrees C**, 55-75 minutes `[p1108-p1109]` |""",
}
