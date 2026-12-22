# -*- coding: utf-8 -*-
"""
Support data for Section 1 (Principles of Oral Surgery): original inline SVG
schematics, flashcards, classification presets, comparison pairs and
cheat-sheet rows. Imported by diagrams_data.py, interactive_data.py and
cheat_sheet.py. No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _fc, _flow, _t, _b, _line, _GRN, _BLU, _AMB, _RED, _SLT

PRIN_SCHEMATICS = {}
PRIN_FLASHCARDS = {}
PRIN_PRESETS = {}
PRIN_COMPARISONS = []
PRIN_CHEAT_KEY_POINTS = []
PRIN_CHEAT_SECTIONS = {}


def _add(tid, svg, cards, preset_title, types):
    PRIN_SCHEMATICS[tid] = svg
    PRIN_FLASHCARDS[tid] = _fc(cards)
    PRIN_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


def _title(s):
    return _t(14, 18, s, 11, "#0f172a", weight="bold")


# ================================================================ Chapter 1
def _svg_scope():
    body = _title("Scope of oral and maxillofacial surgery (OMS Reference p21-p22)")
    spokes = [
        (14, 34, "Dentoalveolar", "impacted teeth, extractions", _AMB), (230, 34, "Implants", "and preprosthetic surgery", _AMB),
        (446, 34, "Pathology", "benign, premalignant, cancer", _RED), (14, 94, "Trauma", "Le Fort, jaws, eye socket", _RED),
        (446, 94, "Orthognathic", "jaw correction, sleep apnea", _BLU), (14, 154, "Cleft, craniofacial", "lip, palate, synostosis", _BLU),
        (446, 154, "TMJ and pain", "derangement, ankylosis", _GRN), (14, 214, "Salivary and sinus", "gland and antral disease", _GRN),
        (230, 214, "Infections", "life threatening spread", _RED), (446, 214, "Neurology, cosmetic", "neuralgia, facelift", _SLT),
    ]
    for x, y, head, sub, pal in spokes:
        body += _line(320, 140, x + 90, y + 20, arrow=False, color="#94a3b8")
        body += _b(x, y, 180, 40, [head, sub], pal, 9)
    body += _b(230, 112, 180, 56, ["ORAL AND", "MAXILLOFACIAL", "SURGERY"], _SLT, 10)
    return _svg(640, 268, body)


def _svg_refer():
    body = _title("The undergraduate decision: treat or refer (OMS Reference p23)")
    body += _b(230, 32, 180, 30, ["History and examination"], _SLT, 10)
    body += _line(320, 62, 320, 78)
    body += _b(200, 78, 240, 30, ["Critical analysis and diagnostic aids"], _SLT, 10)
    body += _line(320, 108, 320, 124)
    body += _b(230, 124, 180, 36, ["Sound diagnosis", "is it within my ability?"], _AMB, 10)
    body += _line(230, 142, 130, 180) + _line(410, 142, 510, 180)
    body += _t(150, 166, "yes", 10, "#15803d") + _t(474, 166, "no", 10, "#b91c1c")
    body += _b(30, 180, 210, 58, ["Treat under local anesthesia", "simple extraction, fractured root", "abscess drainage, biopsy"], _GRN, 9.5)
    body += _b(400, 180, 210, 58, ["Refer appropriately", "ethical and legal duty", "to the specialist"], _RED, 9.5)
    return _svg(640, 252, body)


_add("prin_ch01_definition_scope", _svg_scope(), [
    ("Define oral and maxillofacial surgery (AOMSI)", "Surgical branch correcting diseases, injuries and defects of head, neck, face, jaws"),
    ("Father of Dental Surgery (as printed)", "Andre Fouchard"),
    ("Postgraduate duration after BDS", "3 years"),
    ("Undergraduate minor procedures", "Apicoectomy, alveoloplasty"),
], "Scope Explorer", [
    ("Undergraduate", "BDS", "Simple exodontia | office emergencies", "Simple extractions, their complications, apicoectomy and alveoloplasty (p21)."),
    ("Postgraduate", "MDS, 3 years", "Outpatient and ward", "From complicated exodontia to face and jaw pathology (p22)."),
    ("Fellowships", "After MDS", "Subspecialty", "Head and neck oncology, cleft, cosmetic, craniofacial and pediatric, trauma (p22)."),
])
_add("prin_ch01_training_team", _svg_refer(), [
    ("Goal of undergraduate training", "Exodontia and minor oral surgery under LA"),
    ("Duty when not qualified", "Refer appropriately"),
    ("Distraction osteogenesis", "Bone elongation by gradual callus distraction"),
], "Team Approach Explorer", [
    ("Cleft team", "Lip and palate", "Plastic, pediatric surgeon, orthodontist, pedodontist, speech therapist", "Primary and secondary closure and later deformity correction (p24)."),
    ("Craniofacial core group", "Crouzon, Goldenhar", "Neurosurgeon, plastic, ENT", "Syndromic craniofacial abnormalities (p24)."),
    ("Polytrauma unit", "Trauma", "Orthopedic, general, plastic", "Shared care of the injured patient (p24)."),
])

PRIN_COMPARISONS.extend([
    {"id": "comp_prin_ug_vs_pg", "title": "Undergraduate versus Postgraduate Oral Surgery",
     "table": [["Cases", "Simple exodontia, minor surgery", "Face and jaw pathology"], ["Setting", "Dental chair", "Outpatient and ward"]]},
])
PRIN_CHEAT_KEY_POINTS.append(
    "Introduction (Ch 1): one of 9 dental specialties in India; MDS 3 years after BDS; a graduate who is not qualified to treat must refer (OMS Reference, p21-p23).")
PRIN_CHEAT_SECTIONS["ch01"] = {
    "title": "Introduction (Ch 1): Names",
    "content": """| Item | Fact (`OMS Reference`) |
|---|---|
| Definition body | **AOMSI** `[p21]` |
| Father of Dental Surgery | **Andre Fouchard** as printed `[p21]` |
| Asepsis; anesthesia; orthognathic; fractures | Lister; Wells; Bell; Gillie and Champy `[p21]` |
| Newer advance | Distraction osteogenesis `[p24]` |""",
}


# ================================================================ Chapter 2
_add("prin_ch02_history", _flow("Diagnostic sequence (OMS Reference p25-p26)", [
    ("1 History", "general data, complaint, medical, personal, family"), ("2 Clinical examination", "extraoral then intraoral"),
    ("3 Radiology", "plain and specialized"), ("4 Laboratory", "blood, biochemistry, urine, biopsy"),
    ("5 Final diagnosis", "interpret the database"), ("Decides", "anesthesia, fitness, premedication, plan"),
]), [
    ("Levels of diagnosis", "History, examination, radiology, laboratory, final diagnosis"),
    ("Trauma additions to history", "Unconsciousness, vomiting, bleeding, amnesia"),
    ("Family history of importance", "Epilepsy, cardiac, diabetes, bleeding, tuberculosis"),
], "History Explorer", [
    ("Chief complaint", "Onset, duration, progress", "Patient's own words", "Principal reason for attending, with earlier treatment (p25)."),
    ("Medical history", "System review", "Drugs and allergy", "Any condition may alter anesthesia, surgery and healing (p26)."),
    ("Personal and family", "Habits", "Hereditary disease", "Tobacco, areca nut, alcohol; family disorders (p26)."),
])


def _svg_nodes():
    body = _title("Lymph node groups and what their feel means (OMS Reference p29-p30)")
    body += '<path d="M150 60 Q230 40 250 110 Q262 150 232 178 L215 186 Q210 205 196 210 L196 262 L120 262 L122 205 Q90 160 96 112 Q108 60 150 60 Z" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/>'
    for x, y, n, lx, ly in ((150, 118, "Preauricular", 262, 100), (124, 140, "Postauricular", 14, 120), (222, 186, "Submental", 270, 190),
                            (192, 182, "Submandibular", 270, 166), (172, 190, "Jugulodigastric", 14, 184), (164, 226, "Jugulo-omohyoid", 14, 224), (158, 252, "Supraclavicular", 14, 254)):
        body += f'<circle cx="{x}" cy="{y}" r="5" fill="#15803d"/>'
        end = lx + 76 if lx < 100 else lx
        body += _line(x, y, end, ly - 4, arrow=False, color="#94a3b8") + _t(lx, ly, n, 9.5)
    for i, (a, b) in enumerate((("Tender, mobile", "acute infection"), ("Nontender, mobile", "chronic infection"), ("Matted, nontender", "tuberculosis"), ("Fixed", "squamous cell carcinoma"), ("Rubbery", "lymphoma"))):
        body += _b(390, 40 + i * 46, 236, 40, [a, b], [_BLU, _SLT, _AMB, _RED, _GRN][i], 9.5)
    return _svg(640, 280, body)


_add("prin_ch02_extraoral", _svg_nodes(), [
    ("Matted nontender nodes", "Tuberculosis"), ("Fixed node", "Squamous cell carcinoma"),
    ("Lingual expansion", "Ameloblastoma"), ("Equal expansion", "Ossifying or cementifying fibroma"),
], "Swelling Explorer", [
    ("Infective", "Soft, warm, tender", "Fluctuant", "Acute infective swelling on palpation (p28)."),
    ("Cystic or neoplastic", "Firm to bony hard", "Cortical expansion", "Eggshell crackling where the buccal cortex is thin (p28)."),
    ("Vascular", "Bruit or thrill", "Auscultate", "Vascular lesions (p28)."),
])
_add("prin_ch02_intraoral", _flow("Intraoral examination order (OMS Reference p29-p31)", [
    ("Hygiene", "odour: hygiene or infection"), ("Mucosa", "colour, ulcer, growth, sinus"), ("Tongue and pharynx", "size, mobility, uvula, swellings"),
    ("Floor of mouth", "hematoma: fracture; raised with abscess: Ludwig"), ("Teeth and occlusion", "caries, mobility, bite, curve of Spee"), ("Palpate", "consistency, cortex, mobility, milk glands"),
]), [
    ("Raised floor with abscess", "Ludwig's angina"), ("Floor hematoma", "Usually a fracture"), ("Tentative diagnosis", "Provisional diagnosis"),
], "Intraoral Findings", [
    ("Inspection", "Look", "Mucosa to occlusion", "Colour, texture, ulcer, sinus, teeth and ridges (p29-p30)."),
    ("Palpation", "Feel", "Consistency, extent", "Sessile or pedunculated, cortical breach, steps and mobility (p30-p31)."),
])


def _svg_films():
    body = _title("Intraoral film positions (OMS Reference p32-p33)")
    body += _t(150, 42, "IOPA: film beside the tooth", 10, "#0369a1", "middle", "bold")
    body += '<path d="M120 70 Q150 55 180 70 L170 130 Q165 200 158 130 Q150 120 142 130 Q135 200 130 130 Z" fill="#fff" stroke="#475569" stroke-width="1.6"/>'
    body += '<rect x="194" y="62" width="10" height="150" fill="#1e293b"/>' + _line(40, 140, 112, 140) + _t(40, 132, "X-ray beam", 9) + _t(210, 140, "film", 9)
    body += _t(480, 42, "Occlusal: film between the arches", 10, "#b91c1c", "middle", "bold")
    body += '<path d="M410 210 Q410 80 480 76 Q550 80 550 210" fill="none" stroke="#475569" stroke-width="14"/>'
    body += '<rect x="420" y="112" width="120" height="86" fill="none" stroke="#1e293b" stroke-width="3" stroke-dasharray="6,3"/>' + _t(480, 160, "occlusal film", 9, "#334155", "middle")
    body += _b(40, 228, 260, 38, ["Teeth, periapex, lamina dura", "not with trismus or large lesion"], _BLU, 9)
    body += _b(350, 228, 260, 38, ["Palate, floor of mouth, expansion", "submandibular duct calculus"], _RED, 9)
    return _svg(640, 278, body)


_add("prin_ch02_imaging_intraoral", _svg_films(), [
    ("ALARA", "As low as reasonably achievable"), ("Mineral change for X-ray", "30-50%"), ("Bone scan sensitivity", "5-10% change in 48 h"),
], "Imaging Groups", [
    ("Invasive", "Interventional", "Embolization, angiography", "Diagnostic, therapeutic and curative (p31)."),
    ("Noninvasive", "Diagnostic", "Film, CT, MRI, scan, USG", "Modalities used in this chapter (p31)."),
])
_add("prin_ch02_extraoral_views", _flow("Extraoral views and what they show (OMS Reference p33)", [
    ("OPG", "jaws, TMJ, sinuses, teeth"), ("Lateral oblique", "body and ramus, third molars"), ("Water's", "sinuses, FZ suture, orbital rims"),
    ("PA mandible", "body, ramus, condylar neck; not symphysis"), ("Transorbital", "condylar neck, subcondylar fracture"), ("Transcranial", "fossa, eminence, head; open and closed"),
    ("Lateral ceph", "jaw to skull relation"), ("Submentovertex", "skull base, zygomatic arch"), ("Chest PA", "trachea, heart, lungs, ribs"),
]), [
    ("Water's view", "Occipitomental"), ("Jug handle", "Submentovertex"), ("Subcondylar fracture", "Transorbital view"),
], "View Selector", [
    ("Condyle", "TMJ region", "Transorbital, transcranial, SMV", "Neck, head and fossa, orientation (p33)."),
    ("Midface", "Sinuses and rims", "Water's, lateral skull", "Maxillary sinus and middle third (p33)."),
    ("Mandible", "Body and ramus", "OPG, lateral oblique, PA", "Symphysis hidden on PA (p33)."),
])


def _svg_tomo():
    body = _title("Conventional tomography: only the fulcrum plane is sharp (OMS Reference p34)")
    body += _b(90, 36, 100, 30, ["Tube"], _AMB, 10) + _b(450, 36, 100, 30, ["Tube"], _SLT, 10)
    body += _line(196, 51, 440, 51, dash=True) + _t(320, 45, "tube moves this way", 9, "#334155", "middle")
    body += _line(140, 68, 500, 232, arrow=False, color="#b45309") + _line(500, 68, 140, 232, arrow=False, color="#94a3b8")
    body += _line(60, 150, 580, 150, arrow=False, color="#15803d", dash=True) + _t(66, 143, "fulcrum plane: sharp", 10, "#15803d")
    body += _t(66, 116, "above: blurred", 9) + _t(66, 188, "below: blurred", 9)
    body += '<circle cx="320" cy="150" r="6" fill="#15803d"/>'
    body += _b(450, 232, 100, 30, ["Film"], _AMB, 10) + _b(90, 232, 100, 30, ["Film"], _SLT, 10)
    body += _line(440, 247, 196, 247, dash=True) + _t(320, 262, "film moves the opposite way", 9, "#334155", "middle")
    return _svg(640, 272, body)


_add("prin_ch02_ct", _svg_tomo(), [
    ("Axial acquisition", "5 mm slices, 4 mm feed, gantry 0"), ("DentaScan", "Schwarz et al, 1987"), ("First practical CT", "Hounsfield, 1971"),
], "CT Planes", [
    ("Axial", "Standard", "Zero gantry tilt", "Parallel to many surfaces, can miss areas (p35)."),
    ("Coronal", "Clinical view", "Extra time and dose", "Matches the angle of clinical examination (p35)."),
    ("3D", "Stacked slices", "About 20 min", "Rotate, split and separate structures (p35-p36)."),
    ("DentaScan", "Implant planning", "1:1 size", "Curved and orthoradial reconstructions (p38)."),
])
_add("prin_ch02_mri_usg", _flow("MRI, CT and ultrasound: what to order (OMS Reference p39-p42)", [
    ("MRI", "magnet and radiofrequency; TMJ disk, tongue, skull base"), ("CT", "X-ray; bone, trauma, fast, cheaper"), ("Ultrasound", "echo of sound; fluid, neck nodes, guided aspiration"),
    ("MRI cannot", "show cortical bone"), ("CT costs", "radiation and contrast"), ("USG cannot", "pass bone; operator dependent"),
]), [
    ("TMJ disk plane", "Sagittal MRI"), ("MRI blind spot", "Cortical bone"), ("USG principle", "Echo"),
], "Modality Explorer", [
    ("MRI", "No ionizing radiation", "Soft tissue", "Superseded CT for TMJ and soft tissue tumors (p39)."),
    ("Ultrasonography", "Bedside", "Fluid", "Solid versus cystic, guided biopsy (p41-p42)."),
])
_add("prin_ch02_scintigraphy", _flow("Bone scan steps and reading (OMS Reference p42-p45)", [
    ("1 Inject", "99mTc-MDP or 67Ga IV"), ("2 Hydrate", "drink and void often"), ("3 Image", "2 to 4 hours; gamma or SPECT camera"),
    ("Hot area", "repair, growth, osteomyelitis, graft uptake"), ("Cold area", "cyst, necrosis, graft rejection"), ("Limit", "sensitive but not specific"),
]), [
    ("Hot spot", "Increased vascular and metabolic activity"), ("Cold spot", "Reduced vascularity"), ("Skeletal uptake at 1 hour", "50%"),
], "Scan Reading", [
    ("Hot", "Increased uptake", "Active bone", "Growth, repair, infection, graft uptake (p44)."),
    ("Cold", "Decreased uptake", "Poor supply", "Cyst, necrosis, radiation, vascular compromise (p44)."),
])
_add("prin_ch02_contrast_ecg", _flow("Contrast studies and ECG (OMS Reference p45)", [
    ("Sialography", "duct: stones, strictures, Sjogren"), ("Arthrography", "joint space: compartments and disk"), ("Angiography", "artery: AV malformation, embolize"),
    ("ECG", "rate, rhythm, conduction, infarct"), ("ECG advised", "over 40; heart, renal, thyroid disease"), ("Arthrography not in", "acute infection, contrast sensitivity"),
]), [
    ("Sialography diseases", "Sjogren's, Mikulicz's"), ("ECG age", "Above 40"),
], "Contrast Studies", [
    ("Sialography", "Salivary ducts", "Parotid, submandibular", "Integrity, sialoliths, fistulae, strictures (p45)."),
    ("Arthrography", "TMJ", "Upper and lower compartments", "Disk outline (p45)."),
    ("Angiography", "Vessels", "External carotid", "Feeder vessels and embolization (p45)."),
])


def _svg_dlc():
    body = _title("Differential white cell count, normal range (OMS Reference p46)")
    rows = (("Neutrophils", "50-70%", 420, _BLU), ("Lymphocytes", "25-40%", 240, _GRN), ("Monocytes", "3-8%", 48, _AMB), ("Eosinophils", "1-8%", 48, _RED), ("Basophils", "0-1%", 6, _SLT))
    for i, (n, v, w, pal) in enumerate(rows):
        y = 34 + i * 34
        body += _t(14, y + 15, n, 10, "#0f172a", weight="bold")
        body += f'<rect x="110" y="{y}" width="{w}" height="22" fill="{pal[0]}" stroke="{pal[1]}"/>'
        body += _t(116 + w, y + 15, v, 10)
    body += _t(14, 222, "Total 5,000-10,000 per mm3; platelets 150,000-400,000; Hb F 12-16, M 14-18 g%.", 9.5)
    return _svg(640, 234, body)


_add("prin_ch02_hematology", _svg_dlc(), [
    ("Platelets", "150,000-400,000 per mm3"), ("Bleeding time", "3-5 min, Duke"), ("Clotting time", "4-10 min, Lee-White"), ("PT / PTT", "12-14 s / 25-45 s"),
], "Coagulation Tests", [
    ("PT", "12-14 s", "Extrinsic and common", "Anticoagulants and liver disease prolong it (p47)."),
    ("PTT", "25-45 s", "I, II, V, VII, IX, X, XI, XII", "Heparin prolongs it (p47)."),
    ("TGT", "12 s or less", "V, VIII, IX, X, XI, XII", "Differentiates factor deficiencies (p47)."),
])
_add("prin_ch02_biochemistry", _flow("Normal values to remember (OMS Reference p47-p49)", [
    ("Renal", "BUN 10-20; creatinine 0.7-1.4 mg/dL"), ("Electrolytes", "Na 135-145; K 3.2-5.5; Cl 95-105"), ("Liver", "bilirubin under 0.8; albumin 3.5-5.0"),
    ("Mineral", "Ca 8.5-10.5; P 2.5-4.5"), ("Glucose", "fasting 65-110; after food 120-160"), ("Gases", "pH 7.35-7.45; PO2 80-95; PCO2 36-43"),
]), [
    ("Bence Jones protein", "Multiple myelomatosis"), ("HIV screening", "ELISA"), ("Hepatitis B carrier", "Australia antigen"),
], "Test Explorer", [
    ("Renal", "BUN, creatinine", "Creatinine more sensitive", "Glomerular filtration (p47)."),
    ("Specific", "ELISA, HBsAg", "Screening", "Two different positive tests confirm HIV (p48)."),
    ("Culture", "Swab, aspirate", "Disk diffusion or dilution", "Transport medium if delayed (p49)."),
])
_add("prin_ch02_biopsy", _flow("Evaluating an oral lesion (OMS Reference p50)", [
    ("Suspicious", "immediate biopsy"), ("Infective", "treat promptly"), ("Obvious cause", "palliate and observe"),
    ("Harmless, unexplained", "brush biopsy or screening"), ("Screen positive", "scalpel biopsy"), ("Red flags", "red, ulcer, 15 days, growth, bleeds, hard, fixed"),
]), [
    ("Biopsy after", "15 days with no cause"), ("Red patch", "Erythroplasia"), ("Tobacco share", "80-90%"),
], "Lesion Triage", [
    ("Suspicious", "Refer", "Immediate biopsy", "Malignant characteristics (p50)."),
    ("Infection", "Treat", "Herpes, candidiasis", "Institute treatment promptly (p50)."),
    ("Obvious cause", "Observe", "Trauma, aphthous", "Ensure resolution (p50)."),
])
_add("prin_ch02_screening", _flow("Toluidine blue technique (OMS Reference p51)", [
    ("1 Water", "rinse twice, 20 s"), ("2 Acetic acid 1%", "20 s removes ropey saliva"), ("3 TBO 1%", "20 s"),
    ("4 Acetic acid 1%", "two rinses remove excess stain"), ("5 Water", "final rinse"), ("Reading", "dark blue positive; light doubtful; none negative"),
]), [
    ("TBO positive", "Royal or navy blue"), ("VELscope abnormal", "Dark"), ("ViziLite abnormal", "White"), ("Brush biopsy layers", "All three"),
], "Screening Tools", [
    ("Cytology", "Pap", "Classes 1 to 5", "Superficial cells only (p50-p51)."),
    ("Toluidine blue", "Vital dye", "78-100%", "Picks biopsy site and margins (p51)."),
    ("Oral CDx", "2000", "Transepithelial", "Computer assisted reading (p51-p52)."),
    ("Light based", "400-460 nm", "VELscope, ViziLite", "Baseline screening (p52)."),
])


def _svg_wedge():
    body = _title("Incisional and excisional biopsy (OMS Reference p53-p55)")
    body += _t(160, 42, "Incisional wedge", 10, "#0369a1", "middle", "bold") + _t(480, 42, "Excisional", 10, "#b91c1c", "middle", "bold")
    for x in (40, 360):
        body += f'<rect x="{x}" y="90" width="240" height="90" fill="#fecdd3" stroke="#9f1239"/>'
    body += '<ellipse cx="190" cy="90" rx="70" ry="20" fill="#b45309"/>' + '<path d="M95 90 L140 160 L185 90 Z" fill="#e0f2fe" fill-opacity="0.85" stroke="#0369a1" stroke-width="2"/>'
    body += _t(140, 200, "length about 3 x width; narrow and deep", 9.5, "#334155", "middle") + _t(140, 214, "includes normal tissue", 9.5, "#334155", "middle")
    body += '<ellipse cx="480" cy="90" rx="24" ry="12" fill="#b45309"/>' + '<path d="M442 90 L480 140 L518 90 Z" fill="none" stroke="#b91c1c" stroke-width="2" stroke-dasharray="5,3"/>'
    body += _t(480, 200, "lesion under 1 cm, removed whole", 9.5, "#334155", "middle") + _t(480, 214, "2-3 mm margin; 5 mm if suspicious", 9.5, "#334155", "middle")
    return _svg(640, 226, body)


_add("prin_ch02_biopsy_methods", _svg_wedge(), [
    ("FNAC gauge", "23-26 G"), ("Punch size", "4-10 mm"), ("Excisional limit", "Under 1 cm"),
], "Biopsy Classification", [
    ("Closed indirect", "Needle or punch", "FNAC, core, punch, loop, endoscopic", "No open incision (p52)."),
    ("Image guided", "Closed", "Stereotactic, USG, CT, MRI", "Guides the needle (p52)."),
    ("Open direct", "Scalpel", "Incisional, excisional", "Diagnosis, or diagnosis and cure (p52-p54)."),
])
_add("prin_ch02_biopsy_principles", _flow("From incision to report (OMS Reference p54-p57)", [
    ("1 Consent", "written, informed"), ("2 Anesthetize", "block; never into lesion"), ("3 Excise", "scalpel, converging, no crush"),
    ("4 Orient", "silk suture at a margin"), ("5 Fix", "10% formalin, 10 times volume"), ("6 Send", "label and data sheet at once"),
]), [
    ("Fixative", "10% neutral buffered formalin"), ("EM fixative", "Glutaraldehyde"), ("Sentinel node", "First draining node"),
], "Intraoperative Tests", [
    ("Sentinel node", "Mapping", "Dye and radioactive agent", "Negative node usually spares further nodes (p56)."),
    ("Frozen section", "Rapid", "Cryostat", "Checks clear margins during surgery (p56)."),
])

PRIN_COMPARISONS.extend([
    {"id": "comp_prin_mri_vs_ct", "title": "MRI versus CT",
     "table": [["Radiation", "None", "Large dose"], ["Best for", "Soft tissue", "Bone and trauma"]]},
    {"id": "comp_prin_incisional_vs_excisional", "title": "Incisional versus Excisional Biopsy",
     "table": [["Tissue", "Part", "Whole lesion"], ["Size", "Large", "Under 1 cm"]]},
])
PRIN_CHEAT_KEY_POINTS.append(
    "Diagnosis (Ch 2): platelets 150,000-400,000; PT 12-14 s; biopsy after 15 days; 10% formalin at 10 volumes (OMS Reference, p47-p55).")
PRIN_CHEAT_SECTIONS["ch02"] = {
    "title": "Diagnosis and Imaging (Ch 2): Numbers",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Hemoglobin | F **12-16**, M **14-18 g%** `[p46]` |
| WBC; platelets | **5,000-10,000**; **150,000-400,000** per mm3 `[p46-p47]` |
| Bleeding; clotting time | **3-5 min** (Duke); **4-10 min** (Lee-White) `[p47]` |
| PT; PTT; TGT | **12-14 s**; **25-45 s**; **12 s or less** `[p47]` |
| Fasting; postprandial sugar | **65-110**; **120-160 mg/100 mL** `[p48]` |
| Biopsy indication | Lesion over **15 days** `[p50]` |
| FNAC; punch | **23-26 G**; **4-10 mm** `[p52-p53]` |
| Fixative | **10%** neutral buffered formalin, **10 volumes** `[p55]` |
| CT axial | **5 mm** slice, **4 mm** feed `[p35]` |""",
}


# ================================================================ Chapter 3
def _svg_asa():
    body = _title("ASA physical status (OMS Reference p58)")
    rows = (("ASA I", "normal, healthy", _GRN), ("ASA II", "mild systemic disease", _BLU), ("ASA III", "severe, limits activity, not incapacitating", _AMB),
            ("ASA IV", "incapacitating, constant threat to life", _RED), ("ASA V", "moribund, not expected to survive 24 hours", _SLT))
    for i, (a, b, pal) in enumerate(rows):
        body += _b(14 + i * 30, 34 + i * 38, 330, 32, [a, b], pal, 9)
    body += _b(500, 34, 126, 40, ["E prefix", "emergency operation"], _RED, 9)
    body += _t(14, 244, "Stress reduction: short morning visits, sedation, profound LA, epinephrine up to 0.04 mg, pain control, follow up.", 9.5)
    return _svg(640, 254, body)


_add("prin_ch03_asa", _svg_asa(), [
    ("ASA III", "Severe disease limiting activity"), ("Epinephrine limit", "0.04 mg"), ("Sedative", "Triazolam 0.125-0.25 mg"),
], "ASA Explorer", [
    ("ASA I and II", "Low risk", "Healthy or mild", "Routine care with ordinary precautions (p58)."),
    ("ASA III and IV", "High risk", "Severe", "Stress reduction and physician consultation (p58)."),
    ("ASA V", "Moribund", "24 hours", "Not expected to survive with or without surgery (p58)."),
])
_add("prin_ch03_anticoagulants", _flow("Anticoagulated patient: decision by PTR and INR (OMS Reference p59-p60)", [
    ("INR 2.0-3.0", "PTR 1.5-2: do not alter dose"), ("INR 2.5-3.5", "PTR 2.0-2.5: dose may be altered"), ("INR above 3.5", "PTR above 2.5: delay invasive work"),
    ("Every case", "confirm on the day; antibiotic cover"), ("Bleeding", "atraumatic technique, local measures"), ("Antiplatelet", "Ivy BT 1-6 min; stop only if over 20 min"),
]), [
    ("Vitamin K factors", "II, VII, IX, X"), ("Delay surgery at INR", "Above 3.5"), ("Platelet life", "8-10 days"),
], "Blood Thinner Explorer", [
    ("Oral anticoagulant", "Warfarin, acenocoumarol", "Factors II, VII, IX, X", "Monitor PTR and INR (p59)."),
    ("Antiplatelet", "Aspirin, clopidogrel", "Cyclo-oxygenase", "Monitor PFA 100 or Ivy bleeding time (p60)."),
])
_add("prin_ch03_heart_disease", _flow("Chest pain in the chair (OMS Reference p60-p61)", [
    ("1 Stop", "stop the procedure"), ("2 Nitroglycerin", "0.4 mg sublingual"), ("3 Over 2-3 min", "monitor vitals; up to 3 tablets in 15 min"),
    ("Relieved, stable", "continue or end"), ("Relieved, unstable", "end; inform physician"), ("Persists", "transfer; be ready for CPR"),
]), [
    ("RHD prophylaxis", "Amoxicillin 2 g, 1 hour before"), ("After MI wait", "6 months"), ("Max cartridges", "3 of 1:100,000"),
], "Cardiac Conditions", [
    ("Rheumatic", "Endarteritis", "Amoxicillin 2 g", "Continue rheumatic fever penicillin (p60)."),
    ("Angina", "Stable or unstable", "NTG 0.4 mg", "Unstable: pain and infection care only (p61)."),
    ("Prosthetic valve", "Endocarditis, bleeding", "All procedures", "Prophylaxis and PT twice normal or less (p61)."),
])
_add("prin_ch03_hypertension", _flow("Blood pressure and dental action (OMS Reference p62)", [
    ("Normal under 120/80", "regular care"), ("Pre 120-139/80-89", "care; advise lifestyle"), ("Stage I 140-159/90-99", "care; consult; reduce stress"),
    ("Stage II 160/100+", "noninvasive only; refer"), ("Crisis above 220/120", "no dental therapy"), ("Emergency limit", "stage II care only below 180/110"),
]), [
    ("Define hypertension", "Above 140/90"), ("MAOI patient", "No epinephrine"), ("Cartridges", "Up to 3"),
], "BP Explorer", [
    ("Stage I", "140-159 / 90-99", "Regular care", "Physician consultation and stress reduction (p62)."),
    ("Stage II", "160 / 100+", "Noninvasive", "Recheck in 5 minutes and refer (p62)."),
    ("Crisis", "Above 220/120", "Hospital", "No dental therapy until corrected (p62)."),
])
_add("prin_ch03_respiratory_asthma", _flow("Before treating an asthmatic (OMS Reference p64-p65)", [
    ("Controlled?", "elective only if well controlled"), ("Dose taken", "confirm last dose"), ("Inhaler", "own inhaler at each visit"),
    ("Timing", "late morning or late afternoon"), ("Ready", "bronchodilator and oxygen"), ("Triggers", "anxiety, dust, supine, cotton rolls"),
]), [
    ("Strongest factor", "Atopy"), ("Severe asthma", "No nitrous oxide"), ("Steroid user", "Replacement and antibiotic cover"),
], "Asthma Explorer", [
    ("Mild to moderate", "N2O helps", "Stress reduction", "Conscious sedation prevents symptoms (p65)."),
    ("Severe", "N2O contraindicated", "Steroids", "Airway irritation; adrenal suppression possible (p64-p65)."),
])
_add("prin_ch03_renal_hepatic", _flow("Kidney and liver precautions (OMS Reference p65-p66)", [
    ("Kidney tests", "BUN, creatinine, clearance, Ca, P"), ("Kidney care", "washed cells; no potassium overload"), ("Kidney antibiotics", "amoxicillin, doxycycline, minocycline"),
    ("Liver tests", "enzymes, bilirubin, PT, HBsAg"), ("Liver care", "vitamin K, FFP, potassium"), ("Liver avoid", "halothane"),
]), [
    ("Gas avoided in liver disease", "Halothane"), ("Renal blood product", "Washed packed cells"),
], "Organ Explorer", [
    ("Renal", "Electrolytes", "Sepsis, anemia, hypertension", "Monitor fluid and acid base balance (p65)."),
    ("Hepatic", "Clotting", "Drug metabolism, infection risk", "Protect staff from hepatitis B and C (p66)."),
])
_add("prin_ch03_diabetes", _flow("Sliding insulin scale, mg% and units (OMS Reference p67)", [
    ("80-120", "plain 5% dextrose"), ("120-180", "4 units in 5% dextrose"), ("180-250", "8 units in 5% dextrose"),
    ("250-300", "14 units in 5% dextrose"), ("300 and above", "14 units in normal saline"), ("Low sugar, unconscious", "50% glucose IV or glucagon 1 mg IM"),
]), [
    ("Glucagon", "1 mg IM"), ("Carbohydrate under GA", "200 g"), ("Ketoacidosis breathing", "Kussmaul"),
], "Glycemic Emergencies", [
    ("Hypoglycemia", "Moist, pale", "Tachycardia, coma", "Oral sugar, 50% glucose IV or glucagon (p67)."),
    ("Ketoacidosis", "Dehydrated", "Kussmaul", "Insulin, fluids, electrolytes (p67)."),
])
_add("prin_ch03_thyroid_adrenal", _flow("Endocrine crises (OMS Reference p67-p68)", [
    ("Hypothyroid", "bradycardia, cold; myxedema coma"), ("Hyperthyroid", "tachycardia, heat; thyroid storm"), ("Storm care", "cool, IV glucose, fluids, steroids"),
    ("Cushing", "excess: BP, sugar, poor healing"), ("Suppression", "steroids over 2 weeks in a year"), ("Prevent crisis", "IV corticosteroid cover"),
]), [
    ("Thyroid storm duration", "24-48 hours"), ("Steroid history", "Over 2 weeks in a year"),
], "Endocrine Explorer", [
    ("Thyroid", "Euthyroid is safe", "Postpone otherwise", "Elective surgery waits for euthyroid state (p67)."),
    ("Adrenal", "Excess or lack", "Steroid cover", "Watch sugar, sodium, potassium, pressure (p68)."),
])
_add("prin_ch03_neuro_blood", _flow("Coagulation cascade, Flowchart 3.1 (OMS Reference p68)", [
    ("Intrinsic", "XII to XIIa, XI to XIa"), ("Intrinsic", "IX to IXa with VIII"), ("Extrinsic", "tissue factor with VII"),
    ("Common", "X to Xa with V"), ("Common", "prothrombin to thrombin"), ("Hemophilia", "A: factor VIII; B: factor IX"),
]), [
    ("Factor VIII target", "50-70%"), ("Choice of replacement", "Cryoprecipitate"), ("Anesthesia", "Infiltration, no block"),
], "Bleeding Disorders", [
    ("Hemophilia A", "Factor VIII", "Sex linked recessive", "Raise to 50-70% before surgery (p69-p70)."),
    ("Hemophilia B", "Factor IX", "Christmas factor", "Distinguished by thromboplastin regeneration time (p69)."),
    ("Leukemia", "Remission", "Infection prone", "Operate in remission with antibiotics (p69)."),
])
_add("prin_ch03_immune_hiv_lesions", _flow("HIV oral lesions, EEC 1990 (OMS Reference p71)", [
    ("Group 1 strong", "candidiasis, hairy leukoplakia, LGE"), ("Group 1 strong", "necrotizing gingival disease"), ("Group 1 strong", "Kaposi sarcoma, NHL"),
    ("Group 2 less common", "herpes, HPV, salivary, aphthae"), ("Group 2 less common", "purpura, pigment, TB"), ("Group 3 rare", "drug reaction, facial palsy, cat scratch"),
]), [
    ("Lesions reported", "Almost forty"), ("Workshop", "Amsterdam 1990"),
], "Lesion Groups", [
    ("Group 1", "Strong", "Fungal, gingival, tumors", "Most suggestive of HIV (p71)."),
    ("Group 2", "Less common", "Viral, salivary", "Includes herpes zoster and aphthae (p71)."),
    ("Group 3", "Rare", "Neurologic, drug reaction", "Includes cat scratch disease (p71)."),
])
_add("prin_ch03_hiv_testing_pep", _flow("Exposure to PEP (OMS Reference p72-p73)", [
    ("1 First aid", "wash; flush; irrigate eyes"), ("2 Report", "treat as emergency"), ("3 Status code", "SC1, SC2 or unknown"),
    ("4 Start PEP", "within 2 h; not after 72 h"), ("5 Drugs 4 weeks", "zidovudine + lamivudine"), ("6 Test", "0, 6 and 12 weeks"),
]), [
    ("PEP start", "Within 2 hours"), ("Percutaneous risk", "0.3%"), ("Confirmatory test", "Western blot"),
], "PEP Explorer", [
    ("Basic", "4 weeks", "AZT 600 mg + 3TC 150 mg twice", "Standard regimen (p73)."),
    ("Expanded", "4 weeks", "Basic + protease inhibitor", "Indinavir 500 mg thrice a day (p73)."),
])
_add("prin_ch03_hiv_surgery", _flow("HIV positive patient in theatre (OMS Reference p74-p75)", [
    ("List", "last case of the day"), ("Protect", "apron, eyewear, minimum staff"), ("Spill", "1% hypochlorite 30 min"),
    ("Autoclavable", "autoclave, wash, re-autoclave"), ("Others", "glutaraldehyde 2%: 1 h then 3 h"), ("Specimen", "biohazard label, double bag"),
]), [
    ("CD4 above 500", "Any treatment"), ("CD4 below 200", "Emergency surgery only"), ("Spill", "1% hypochlorite, 30 min"),
], "CD4 Explorer", [
    ("Above 500", "Asymptomatic", "Any treatment", "Includes implant surgery (p73)."),
    ("Below 200", "Symptomatic", "Emergency only", "Prophylaxis and physician consultation (p73)."),
    ("Below 50", "Terminal", "Palliative", "Treat emergencies in hospital (p74)."),
])
_add("prin_ch03_radiotherapy", _flow("Radiotherapy complications and timing (OMS Reference p75-p77)", [
    ("Within 1 week", "saliva falls"), ("2-3 weeks", "mucositis subsides"), ("2-4 months", "taste may recover"),
    ("2-10 months", "radiation caries"), ("3-6 months", "trismus from fibrosis"), ("Months to years", "osteoradionecrosis above 6000 cGy"),
]), [
    ("Extraction before RT", "2 weeks"), ("Dentures after RT", "4-6 weeks"), ("Trismus exerciser", "Heister's jaw stretcher"),
], "Radiotherapy Phases", [
    ("Before", "Prevent", "No exposed bone", "Restore and extract early (p76)."),
    ("During", "Relieve", "Mouthwashes, exercises", "Nystatin for Candida (p76)."),
    ("After", "Protect", "Fluoride, antibiotics", "Atraumatic unavoidable extraction (p76-p77)."),
])
_add("prin_ch03_chemo_pregnancy", _flow("Pregnancy by trimester (OMS Reference p77)", [
    ("First", "abortion and teratogenicity"), ("Second", "safe under local anesthesia"), ("Third", "early labour; no GA"),
    ("Avoid", "tetracycline, salicylate, chloramphenicol"), ("Safe", "amoxicillin, ampicillin, paracetamol"), ("Lidocaine", "category B"),
]), [
    ("Safest trimester", "Second"), ("Category X", "Never"), ("Chemotherapy", "Antibiotic cover"),
], "FDA Categories", [
    ("A and B", "Low risk", "Studies show no risk", "Lidocaine, amoxicillin and paracetamol are B (p77-p78)."),
    ("C and D", "Caution", "Risk seen", "Use only when benefit justifies (p78)."),
    ("X", "Contraindicated", "Risk outweighs benefit", "Chloramphenicol in Table 3.6 (p78)."),
])

PRIN_COMPARISONS.extend([
    {"id": "comp_prin_hypo_vs_dka", "title": "Hypoglycemia versus Ketoacidosis",
     "table": [["Skin", "Moist, pale", "Dehydrated"], ["Treatment", "Glucose or glucagon", "Insulin and fluids"]]},
    {"id": "comp_prin_hemophilia", "title": "Hemophilia A versus B",
     "table": [["Factor", "VIII", "IX"], ["Inheritance", "Sex linked recessive", "Sex linked recessive"]]},
])
PRIN_CHEAT_KEY_POINTS.append(
    "Compromised patient (Ch 3): INR above 3.5 delays surgery; no routine care 6 months after MI; PEP within 2 hours; second trimester safest (OMS Reference, p59-p77).")
PRIN_CHEAT_SECTIONS["ch03"] = {
    "title": "Medically Compromised Patients (Ch 3): Numbers",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Epinephrine limit | **0.04 mg** `[p58]` |
| Delay surgery | INR above **3.5** `[p59]` |
| Prophylaxis (RHD) | Amoxicillin **2 g**, 1 hour before `[p60]` |
| Nitroglycerin | **0.4 mg**, 3 tablets in 15 min `[p60]` |
| After MI | **6 months** `[p61]` |
| Stage II BP | **160/100** or more `[p62]` |
| Glucagon | **1 mg** IM `[p67]` |
| Factor VIII | **50-70%** before surgery `[p69]` |
| PEP | Within **2 h**, not after **72 h** `[p73]` |
| Radiation threshold | **6,000 cGy** `[p76]` |""",
}
