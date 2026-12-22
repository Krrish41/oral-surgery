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
    body += _lab(346, 46, "External carotid", bold=True)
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

# --- chapter 51 onwards is appended below ---
