# -*- coding: utf-8 -*-
"""Chapter 8 (Antimicrobial Therapy): diagrams, flashcards, presets, cheat rows.
Loaded at the end of prin_extras.py. Original inline SVG only."""
from content.prin_extras import (
    _add, _flow, _svg, _t, _b, _line, _title, _GRN, _BLU, _AMB, _RED, _SLT,
    PRIN_COMPARISONS, PRIN_CHEAT_KEY_POINTS, PRIN_CHEAT_SECTIONS,
)


def _svg_targets():
    body = _title("Where antimicrobials act (OMS Reference p160, Table 8.2)")
    body += '<rect x="190" y="60" width="260" height="170" rx="70" fill="none" stroke="#15803d" stroke-width="7"/>'
    body += '<rect x="204" y="74" width="232" height="142" rx="58" fill="#f0fdf4" stroke="#b45309" stroke-width="2.5"/>'
    body += '<path d="M245 140 Q270 100 300 140 Q330 180 355 135" fill="none" stroke="#1e3a8a" stroke-width="3"/>'
    for cx, cy in ((385, 120), (395, 165), (262, 182)):
        body += f'<ellipse cx="{cx}" cy="{cy}" rx="12" ry="9" fill="#cbd5e1" stroke="#475569" stroke-width="1.4"/>'
    body += _b(14, 34, 164, 46, ["1 Cell wall", "penicillins, cephalosporins,", "bacitracin, vancomycin"], _GRN, 9)
    body += _line(178, 60, 236, 62)
    body += _b(462, 34, 164, 46, ["2 Membrane", "polymyxin, colistin,", "polyenes"], _AMB, 9)
    body += _line(462, 66, 434, 92)
    body += _b(462, 140, 164, 56, ["3 Protein synthesis", "aminoglycosides,", "tetracycline, macrolide,", "lincomycin, chloramphenicol"], _SLT, 8.5)
    body += _line(462, 165, 408, 165)
    body += _b(14, 126, 164, 46, ["4 Genetic information", "quinolones, metronidazole"], _BLU, 9)
    body += _line(178, 148, 248, 140)
    body += _b(120, 244, 190, 40, ["5 Antimetabolite", "sulfonamides, trimethoprim"], _RED, 9)
    body += _b(334, 244, 210, 40, ["6 Viral DNA enzymes", "vidarabine, acyclovir"], _BLU, 9)
    return _svg(640, 298, body)


def _svg_course():
    body = _title("Timing of an antibiotic course (OMS Reference p162)")
    body += _line(40, 130, 610, 130)
    for x, head, sub, pal in ((60, "Start", "empirical if urgent", _AMB), (210, "48-72 hours", "judge; change if failing", _BLU),
                              (370, "4-5 days", "minimum course", _GRN), (520, "Resolution", "+48-72 hours", _RED)):
        body += f'<circle cx="{x}" cy="130" r="7" fill="{pal[1]}"/>'
        body += _b(x - 55, 54, 120, 44, [head, sub], pal, 9)
        body += _line(x, 98, x, 122, arrow=False)
    body += _b(60, 168, 520, 36, ["Remove the source: extract or root treat, drain pus, remove sequestra and foreign bodies"], _SLT, 9.5)
    return _svg(640, 218, body)


def _svg_betalactam():
    body = _title("Beta-lactam nucleus and beta-lactamase (OMS Reference p162-p163)")
    body += '<rect x="230" y="90" width="80" height="80" fill="#fef3c7" stroke="#b45309" stroke-width="3"/>'
    body += '<path d="M310 90 L380 78 L412 132 L372 180 L310 170 Z" fill="#e0f2fe" stroke="#0369a1" stroke-width="3"/>'
    body += _t(270, 134, "beta-lactam", 10, "#0f172a", "middle", "bold")
    body += _t(362, 134, "second ring", 10, "#0f172a", "middle")
    body += _b(14, 60, 170, 44, ["Beta-lactamase", "breaks the ring here"], _RED, 9.5) + _line(184, 90, 236, 122)
    body += _b(14, 180, 170, 44, ["Clavulanic acid", "blocks the enzyme"], _GRN, 9.5) + _line(100, 180, 100, 108)
    body += _b(456, 100, 170, 56, ["Acts on the growing", "cell wall: bactericidal"], _BLU, 9.5) + _line(412, 132, 456, 128)
    return _svg(640, 240, body)


_add("prin_ch08_terms_classification", _svg_targets(), [("Antibiotic", "Made by a microorganism"), ("Chemotherapeutic agent", "Wholly synthetic"),
     ("Cell wall inhibitors", "Penicillins, cephalosporins, bacitracin, vancomycin")], "Mechanism Explorer", [
    ("Cell wall", "Cidal", "Penicillins", "Act on growing bacteria (p160)."),
    ("Protein synthesis", "Mostly static", "Tetracycline, macrolide", "Aminoglycosides are cidal (p160, p171)."),
    ("Antimetabolite", "Static", "Sulfonamides", "Trimethoprim too (p160)."),
])
_add("prin_ch08_selection", _flow("Choosing an antibiotic (OMS Reference p160)", [
    ("1 Diagnosis", "susceptible infection; not an antipyretic"), ("2 Culture", "pus, saliva, blood, urine"), ("3 Patient", "age, pregnancy, severity, allergy"),
    ("4 Organs", "renal or non-renal clearance"), ("5 Drug", "cidal if endocarditis or immunocompromised"), ("6 Practical", "narrow spectrum, cost"),
]), [("Avoid in infants", "Chloramphenicol"), ("Essential cidal drug", "Endocarditis, immunocompromise")], "Selection Explorer", [
    ("Pregnancy", "Safe list", "Penicillin, cephalosporin, erythromycin", "Not estolate (p160)."),
    ("Renal failure", "Reduce", "Aminoglycosides", "Hepatically cleared drugs usually normal (p160, p162)."),
])
_add("prin_ch08_combinations_dosing", _svg_course(), [("Minimum course", "4 to 5 days"), ("Reassess at", "48 to 72 hours"),
     ("After resolution", "48 to 72 hours")], "Course Explorer", [
    ("Antagonism", "Static + cidal", "Penicillin + chlortetracycline", "When bacteria are very sensitive to the cidal drug (p161)."),
    ("Synergy", "Cidal + cidal", "Penicillin + aminoglycoside", "Penicillin helps entry (p161)."),
    ("Prophylaxis", "Short", "Defined indications", "Not routine for minor surgery (p161)."),
])
_add("prin_ch08_penicillins", _svg_betalactam(), [("Discovery", "1929, Penicillium notatum"), ("Observe after injection", "30 minutes"),
     ("250 mg", "About 400,000 IU")], "Penicillin Explorer", [
    ("Natural", "G and V", "G not given orally", "Penicillin V acid stable (p163)."),
    ("Semisynthetic", "Ampicillin, amoxicillin", "With clavulanate", "Wider spectrum (p163)."),
    ("Long acting", "Procaine, benzathine", "24 hour levels", "Procaine gives sustained release (p163)."),
])
_add("prin_ch08_cephalosporins", _flow("Cephalosporin generations (OMS Reference p165)", [
    ("1st", "cefazolin, cephalexin, cefadroxil"), ("2nd", "cefuroxime, cefaclor, cefoxitin"), ("3rd", "ceftriaxone, cefotaxime, ceftazidime"),
    ("4th", "cefepime, cefpirome"),
], cols=4), [("Effect", "Bactericidal"), ("Third generation", "More Gram-negative cover")], "Generation Explorer", [
    ("First", "Gram-positive", "Cephalexin", "Cocci except enterococci (p164)."),
    ("Third", "Enterobacteriaceae", "Ceftriaxone", "Less Gram-positive activity (p164)."),
])
_add("prin_ch08_tetracyclines", _flow("Tetracycline at a glance (OMS Reference p166-p168)", [
    ("Action", "30S subunit: aminoacyl tRNA blocked"), ("Resistance", "efflux, protection, modification"), ("Chelators", "Ca, Mg, Fe, Al, Zn: no milk or antacid"),
    ("Teeth, bone", "yellow stain, hypoplasia"), ("Superinfection", "commonest cause"), ("Avoid", "pregnancy, lactation, children"),
]), [("Binding site", "30S"), ("Food independent", "Doxycycline, minocycline")], "Tetracycline Explorer", [
    ("Group I", "Older", "Tetracycline", "Also chlortetracycline, oxytetracycline (p166)."),
    ("Group III", "Lipid soluble", "Doxycycline", "Also minocycline (p166)."),
])
_add("prin_ch08_erythromycin", _flow("Erythromycin interactions (OMS Reference p168-p169)", [
    ("Astemizole", "serious arrhythmia"), ("Terfenadine", "QT prolongation"), ("Theophylline", "toxicity"),
    ("Carbamazepine", "toxicity"), ("Warfarin", "bleeding"), ("Midazolam", "longer half-life"),
]), [("Hepatotoxic salt", "Estolate"), ("IV salt", "Lactobionate")], "Macrolide Explorer", [
    ("Stearate", "Oral", "Acid labile", "Give before meals (p168)."),
    ("Estolate", "Oral", "Well absorbed", "Cholestatic hepatitis in adults (p168)."),
])
_add("prin_ch08_sulfonamides_quinolones", _flow("Folate block (OMS Reference p169-p170)", [
    ("1 PABA", "raw material"), ("2 Sulfonamide block", "folic acid not made"), ("3 Folic acid", ""),
    ("4 Trimethoprim pair", "folinic acid not made"), ("5 DNA, RNA", "not made"), ("Result", "two static drugs: cidal co-trimoxazole"),
]), [("Sulfadiazine loading", "3 g"), ("Co-trimoxazole adult", "Two 80/400 tablets 12 hourly")], "Drug Explorer", [
    ("Sulfadiazine", "CSF", "Meningitis prophylaxis", "Drink 2 L a day (p169)."),
    ("Ciprofloxacin", "Cidal", "Systemic", "Fluoroquinolone (p170)."),
    ("Norfloxacin", "Low serum", "Urine and gut", "Not for systemic infection (p170)."),
])
_add("prin_ch08_antivirals", _flow("Treating herpes (OMS Reference p171)", [
    ("Prodrome", "start acyclovir now"), ("Early lesion", "200 mg 5 times a day, 7 days"), ("Immunocompromised", "treat at any stage"),
]), [("Analogue", "Guanosine"), ("Bioavailability", "15 to 30%")], "Antiviral Explorer", [
    ("Acyclovir", "HSV, VZV", "Oral, IV, topical", "Low toxicity (p171)."),
    ("Ganciclovir", "CMV", "IV", "Marrow and gonadal toxicity (p171)."),
])
_add("prin_ch08_aminoglycosides_vancomycin", _flow("Ear and kidney watch (OMS Reference p171-p172)", [
    ("Gentamycin adult", "3-7 mg/kg/day in 2-3 doses"), ("Ototoxic", "VIII nerve: tinnitus"), ("Nephrotoxic", "use beyond a week"),
    ("Never mix", "with ampicillin in one solution"), ("Vancomycin", "500 mg 6 hourly or 1 g 12 hourly"), ("Infuse slowly", "else flushing and rash"),
]), [("Gentamycin route", "IM preferred"), ("Vancomycin child dose", "Up to 44 mg/kg/day")], "Severe Infection Drugs", [
    ("Gentamycin", "Cidal", "IM", "Severe anaerobic infections (p171)."),
    ("Vancomycin", "Cidal", "Slow IV", "Penicillin allergy, endocarditis risk (p172)."),
])
_add("prin_ch08_polyenes", _flow("Polyene antifungals (OMS Reference p172-p173)", [
    ("Target", "ergosterol in the fungal membrane"), ("Amphotericin B", "IV 0.25 mg/kg/day; kidney, K loss"), ("Nystatin", "500,000 IU tablet; 100,000 IU/mL suspension"),
    ("Pastille", "denture stomatitis; sucrose"), ("Ointment", "angular cheilitis"), ("Slow release", "sugar free, up to a week"),
]), [("Polyene target", "Ergosterol"), ("Amphotericin toxicity", "Nephrotoxicity")], "Polyene Explorer", [
    ("Amphotericin B", "Broad", "IV or topical", "Poorly absorbed orally (p172)."),
    ("Nystatin", "Topical", "Pastille or suspension", "Contact time matters (p173)."),
])
_add("prin_ch08_azoles", _flow("Azoles and their doses (OMS Reference p173-p174)", [
    ("Clotrimazole", "1% cream tds; 10 mg lozenge 5x"), ("Miconazole", "gel; lacquer 50 mg/g"), ("Ketoconazole", "200-400 mg daily; 2% cream"),
    ("Fluconazole", "50 mg daily 7-14 days; HIV 200 mg weekly"), ("Itraconazole", "100 mg daily 15 days"), ("All", "fungistatic; liver"),
]), [("HIV drug of choice", "Fluconazole"), ("Fluconazole resistance", "Itraconazole")], "Azole Explorer", [
    ("Imidazole", "Local mostly", "Clotrimazole, miconazole, ketoconazole", "Ketoconazole also systemic (p173)."),
    ("Triazole", "Systemic", "Fluconazole, itraconazole", "Fewer interactions for fluconazole (p174)."),
])
_add("prin_ch08_metronidazole_clindamycin", _flow("Anaerobic cover (OMS Reference p174-p175)", [
    ("Metronidazole", "ANUG; with amoxicillin"), ("Watch", "blood if over 10 days; not with phenytoin"), ("Warfarin", "effect enhanced"),
    ("Clindamycin", "static; reaches bone"), ("Watch", "blood if over 6 days"), ("Stop if", "pseudomembranous colitis"),
]), [("Metronidazole contraindicated with", "Phenytoin"), ("Lincosamide colitis", "Stop the drug")], "Anaerobe Explorer", [
    ("Metronidazole", "Anaerobes", "Red-brown urine", "CNS caution (p175)."),
    ("Clindamycin", "Bone", "Second line osteomyelitis", "No CSF penetration (p175)."),
])
_add("prin_ch08_endocarditis_prophylaxis", _flow("Prophylaxis decision (OMS Reference p175-p176)", [
    ("1 Cardiac risk", "high or moderate: yes; negligible: no"), ("2 Procedure", "extraction, periodontal, implant, beyond apex"), ("3 Standard", "amoxicillin 2 g, 1 h before"),
    ("No oral route", "ampicillin 2 g IM/IV"), ("Allergy", "clindamycin 600 mg or azithromycin 500 mg"), ("Children", "amoxicillin 50 mg/kg"),
]), [("Standard adult", "Amoxicillin 2 g"), ("Allergy", "Clindamycin 600 mg")], "Regimen Explorer", [
    ("Standard", "Oral", "Amoxicillin 2 g", "1 hour before (p176)."),
    ("No oral", "Parenteral", "Ampicillin 2 g", "30 to 60 minutes before (p176)."),
    ("Allergic", "Oral", "Clindamycin 600 mg", "Or cephalexin 2 g, azithromycin 500 mg (p176)."),
])

PRIN_COMPARISONS.extend([
    {"id": "comp_prin_cidal_vs_static", "title": "Bactericidal versus Bacteriostatic",
     "table": [["Effect", "Kills", "Inhibits growth"], ["Examples", "Penicillins, cephalosporins", "Erythromycin, tetracycline, sulfonamide"]]},
])
PRIN_CHEAT_KEY_POINTS.append(
    "Antimicrobials (Ch 8): course at least 4-5 days; amoxicillin 2 g 1 h before for endocarditis prophylaxis; acyclovir 200 mg 5 times a day; fluconazole for HIV candidiasis (OMS Reference, p162-p176).")
PRIN_CHEAT_SECTIONS["ch08"] = {
    "title": "Antimicrobials (Ch 8): Doses",
    "content": """| Drug | Dose as printed (`OMS Reference`) |
|---|---|
| Amoxicillin prophylaxis | **2 g** (child 50 mg/kg) 1 h before `[p176]` |
| Clindamycin prophylaxis | 600 mg (child 20 mg/kg) `[p176]` |
| Sulfadiazine | 3 g loading, 1 g 6 hourly `[p169]` |
| Co-trimoxazole | 2 tablets 80/400 mg 12 hourly `[p170]` |
| Acyclovir | 200 mg 5 times a day for 7 days `[p171]` |
| Gentamycin | 3-7 mg/kg/day `[p171]` |
| Vancomycin | 500 mg 6 hourly or 1 g 12 hourly `[p172]` |
| Fluconazole | 50 mg daily 7-14 days `[p174]` |
| Itraconazole | 100 mg daily 15 days `[p174]` |""",
}
