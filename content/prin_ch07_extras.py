# -*- coding: utf-8 -*-
"""Chapter 7 (Infection Control): diagrams, flashcards, presets, cheat rows.
Loaded at the end of prin_extras.py. Original inline SVG only."""
from content.prin_extras import (
    _add, _flow, _svg, _t, _b, _line, _title, _GRN, _BLU, _AMB, _RED, _SLT,
    PRIN_COMPARISONS, PRIN_CHEAT_KEY_POINTS, PRIN_CHEAT_SECTIONS,
)


def _svg_chain():
    body = _title("Chain of infection (OMS Reference p143)")
    for x, head, sub, pal in ((60, "Pathogen", "infectivity and dose", _RED), (240, "Portal of entry", "exposure", _AMB), (420, "Susceptible host", "", _BLU)):
        body += f'<ellipse cx="{x + 80}" cy="84" rx="96" ry="44" fill="{pal[0]}" stroke="{pal[1]}" stroke-width="2.2"/>'
        body += _t(x + 80, 82, head, 11, "#0f172a", "middle", "bold")
        body += _t(x + 80, 98, sub, 9.5, "#334155", "middle")
    for i, (a, b) in enumerate((("Direct contact", "blood, secretions"), ("Indirect contact", "instruments, surfaces"),
                                ("Inhalation", "aerosols"), ("Inoculation", "sharps into cuts"))):
        x = 14 + i * 155
        body += _b(x, 186, 148, 42, [a, b], _SLT, 9.5)
        body += _line(x + 74, 186, 320, 134)
    return _svg(640, 240, body)


def _svg_ppe():
    body = _title("Barrier protection of the dental operator (OMS Reference p148-p149)")
    body += '<circle cx="320" cy="92" r="42" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/>'
    body += '<path d="M276 76 Q320 26 364 76 Z" fill="#bae6fd" stroke="#0369a1" stroke-width="1.6"/>'
    body += '<rect x="288" y="78" width="64" height="16" rx="6" fill="#e2e8f0" stroke="#475569" stroke-width="1.5"/>'
    body += '<path d="M290 104 L350 104 L344 128 L296 128 Z" fill="#dcfce7" stroke="#15803d" stroke-width="1.5"/>'
    body += '<path d="M270 138 L370 138 L396 280 L244 280 Z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>'
    body += '<circle cx="236" cy="230" r="16" fill="#fecaca" stroke="#b91c1c" stroke-width="1.6"/>'
    body += '<circle cx="404" cy="230" r="16" fill="#fecaca" stroke="#b91c1c" stroke-width="1.6"/>'
    for y, lab, sub, ay in ((40, "Head cap", "hair covered", 60), (94, "Eyewear", "side shields or face shield", 86),
                            (148, "Mask", "max 1 hour; change if damp", 116)):
        body += _b(14, y, 190, 40, [lab, sub], _BLU, 9.5) + _line(204, y + 20, 284, ay)
    body += _b(436, 130, 190, 40, ["Gown", "long sleeved; change daily"], _SLT, 9.5) + _line(436, 150, 372, 170)
    body += _b(436, 210, 190, 46, ["Gloves", "new pair per patient", "hourly in long surgery"], _RED, 9.5) + _line(436, 232, 422, 230)
    return _svg(640, 290, body)


def _svg_zones_surgery():
    body = _title("Surgery zones and surface decontamination (OMS Reference p150, p152)")
    body += '<rect x="14" y="30" width="370" height="250" rx="8" fill="#e2e8f0" stroke="#475569"/>'
    body += _t(24, 48, "Zone B: rest of clinic (low contamination)", 10, "#0f172a", weight="bold")
    body += '<circle cx="190" cy="170" r="98" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="6 4"/>'
    body += _t(190, 96, "Zone A: high contamination", 10, "#b91c1c", "middle", "bold")
    body += _b(140, 140, 100, 56, ["Patient", "and chair"], _AMB, 10)
    body += _b(108, 208, 80, 30, ["Unit, instruments"], _SLT, 8.5) + _b(196, 208, 76, 30, ["Waste bag"], _SLT, 8.5)
    for i, (head, sub) in enumerate((("1 Spray", "clean the surface"), ("2 Wipe", "paper towel, discard"),
                                      ("3 Spray", "leave 10 minutes"), ("4 Chair", "soap and water"))):
        y = 34 + i * 62
        body += _b(410, y, 216, 44, [head, sub], _BLU if i % 2 == 0 else _GRN, 10)
        if i < 3:
            body += _line(518, y + 44, 518, y + 62)
    return _svg(640, 290, body)


def _svg_needlestick():
    body = _title("After a needlestick injury (OMS Reference p153-p156)")
    body += _b(190, 30, 260, 40, ["Remove gloves, wash with soap and water", "no scrubbing; encourage bleeding"], _RED, 9.5)
    body += _line(320, 70, 320, 86)
    body += _b(190, 86, 260, 34, ["Inform patient; test both for HBV and HIV"], _SLT, 9.5)
    body += _line(250, 120, 150, 142) + _line(390, 120, 490, 142)
    body += _b(30, 142, 250, 30, ["HBV exposure"], _AMB, 10)
    body += _b(360, 142, 250, 30, ["HIV exposure"], _BLU, 10)
    body += _b(30, 182, 250, 34, ["Unvaccinated: HBIg within 48 h + vaccine"], _AMB, 9.5)
    body += _b(30, 224, 250, 34, ["Titer over 100 mU/mL: nothing more"], _GRN, 9.5)
    body += _b(30, 266, 250, 34, ["Low or old titer: booster; nonresponder: HBIg"], _AMB, 9)
    body += _b(360, 182, 250, 34, ["Basic PEP 28 days: zidovudine + lamivudine"], _BLU, 9.5)
    body += _b(360, 224, 250, 34, ["Severe or high titer: add a third drug"], _RED, 9.5)
    body += _b(360, 266, 250, 34, ["Baseline test now; repeat 6-12 weeks"], _SLT, 9.5)
    return _svg(640, 312, body)


def _svg_waste():
    body = _title("Colour coded containers, 1998 rules (OMS Reference p156-p157)")
    bins = (("#fde047", "Yellow", "Categories 1,2,3,8", "incineration or", "deep burial"),
            ("#f87171", "Red", "Categories 3,6,7", "autoclave, microwave", "or chemical"),
            ("#93c5fd", "Blue / white", "Categories 4,7", "treat, then destroy", "or shred"),
            ("#64748b", "Black", "Categories 5,9,10", "secured", "landfill"))
    for i, (col, name, cat, t1, t2) in enumerate(bins):
        x = 24 + i * 155
        body += f'<rect x="{x + 8}" y="40" width="116" height="14" rx="4" fill="{col}" stroke="#1e293b" stroke-width="1.4"/>'
        body += f'<path d="M{x + 14} 56 L{x + 118} 56 L{x + 108} 160 L{x + 24} 160 Z" fill="{col}" stroke="#1e293b" stroke-width="1.6"/>'
        body += _b(x, 170, 132, 62, [name, cat, t1, t2], _SLT, 9)
    return _svg(640, 244, body)


_add("prin_ch07_cross_infection", _svg_chain(), [("Cross infection", "Transmission among patients and staff in a clinic"),
     ("Chain of infection", "Pathogen, portal, susceptible host"), ("Pathways", "Six")], "Chain of Infection", [
    ("Convalescent carrier", "After illness", "History helps", "Blood and secretions stay infective (p143)."),
    ("Asymptomatic carrier", "No history", "Hard to detect", "Organisms in saliva and blood (p143)."),
    ("Prodromal patient", "Looks well", "Infectious", "Measles, mumps, chickenpox (p143)."),
])
_add("prin_ch07_bacterial_viral", _flow("Agents and barriers (OMS Reference p143-p145)", [
    ("TB", "BCG, gloves, masks, high-level disinfection"), ("Legionella", "flush water lines"), ("Herpes simplex", "gloves; whitlow; acyclovir"),
    ("VZV", "airborne; masks"), ("CMV / rubella", "women of child bearing age; MMR"), ("Coxsackie, influenza", "masks and gloves"),
]), [("Commonest herpes to staff", "HSV"), ("HHV-6 disease", "Exanthema subitum")], "Agent Explorer", [
    ("Tuberculosis", "Lipid coat", "Resistant", "Inhalation, ingestion, inoculation (p143-p144)."),
    ("Herpes simplex", "Latent", "Whitlow risk", "90% HSV-1 orolabial (p144)."),
    ("Rubella", "Droplet", "Fetal damage", "MMR for staff (p145)."),
])
_add("prin_ch07_hepatitis", _flow("Hepatitis B and C (OMS Reference p145-p146)", [
    ("HBV", "DNA; incubation 45-180 days"), ("HBsAg", "active infection"), ("HBeAg", "high infectivity"),
    ("HBV prevention", "vaccinate all staff"), ("HCV", "RNA; 80% carriers"), ("HCV late", "cirrhosis, carcinoma"),
]), [("Incubation of HBV", "45 to 180 days"), ("Marker of infectivity", "HBeAg")], "Hepatitis Explorer", [
    ("HBV", "DNA", "Vaccine", "Mean incubation 75 days (p145)."),
    ("HCV", "RNA", "No vaccine", "10% overt, 80% carriers (p145-p146)."),
])
_add("prin_ch07_hiv", _flow("Oral lesions of HIV (OMS Reference p146)", [
    ("Group I strong", "candidiasis, hairy leukoplakia, HIV gingivitis, NUG, periodontitis, Kaposi, NHL"),
    ("Group II less common", "atypical ulcer, ITP, salivary disease, CMV, HSV, HPV, VZV"),
    ("Group III possible", "bacterial and fungal infections, facial palsy, sinusitis, SCC"),
]), [("Target cell", "T helper (CD4)"), ("Early weight loss", "More than 10%"), ("PGL", "Over 3 months")], "Lesion Groups", [
    ("Group I", "Strong", "Seven lesions", "Candidiasis to lymphoma (p146)."),
    ("Group II", "Less common", "Viral and salivary", "Atypical ulcers, ITP (p146)."),
    ("Group III", "Possible", "Miscellaneous", "Facial palsy, osteomyelitis (p146)."),
])
_add("prin_ch07_universal_precautions", _svg_ppe(), [("Universal precautions", "Treat all patients as infected"),
     ("Mask limit", "1 hour"), ("Gloves in long surgery", "Change at least hourly")], "Barrier Explorer", [
    ("Gown", "Daily change", "Clinic only", "High necked, long sleeves (p148)."),
    ("Mask", "1 hour", "Between patients", "Change when damp (p148)."),
    ("Gloves", "Sterile for surgery", "No reuse", "Latex or vinyl (p149)."),
])
_add("prin_ch07_surfaces_equipment", _svg_zones_surgery(), [("Chlorine for surfaces", "500 to 800 ppm"), ("Water line limit", "200 CFU/mL"),
     ("Final spray time", "10 minutes")], "Surface Explorer", [
    ("Intermediate", "Tuberculocidal", "Soiled surfaces", "Phenolics, iodophors, chlorine (p150)."),
    ("Low level", "Quats", "Floors, walls", "Not for instruments (p150)."),
    ("Water lines", "Biofilm", "200 CFU/mL", "Antiretraction valves, filters, flushing (p152)."),
])
_add("prin_ch07_needlestick_pep", _svg_needlestick(), [("HIV needlestick risk", "0.4%"), ("HBIg window", "48 hours"), ("PEP duration", "28 days")],
     "Exposure Explorer", [
    ("HBV", "6-30%", "HBIg and vaccine", "Titer over 100 mU/mL protects (p153)."),
    ("HIV", "0.4%", "PEP 28 days", "Zidovudine plus lamivudine basic (p156)."),
    ("HCV", "No prophylaxis", "Monitor", "Liver function and anti-HCV (p153)."),
])
_add("prin_ch07_hiv_theatre", _flow("Theater protocol for high risk patients (OMS Reference p153-p154)", [
    ("1 List", "last case; waterproof sheet"), ("2 Team", "double gloves, eyewear, gown"), ("3 Technique", "no touch; kidney tray for sharps"),
    ("4 Spill", "1% hypochlorite 30 min"), ("5 Instruments", "autoclave before washing; 2% glutaraldehyde"), ("6 Room", "1% hypochlorite; no fumigation"),
]), [("Spill disinfectant", "1% hypochlorite, 30 min"), ("Specimen fixative", "10% formalin")], "Protocol Explorer", [
    ("Personnel", "Minimum", "No cuts on hands", "Double gloves (p154)."),
    ("Technique", "No touch", "Scissors or diathermy", "Good hemostasis (p154)."),
    ("Clean up", "1% hypochlorite", "Incinerate waste", "Theater not fumigated (p154)."),
])
_add("prin_ch07_waste_disposal", _svg_waste(), [("Key to waste management", "Segregation"), ("Yellow bag", "Incineration or deep burial"),
     ("Sharps solution", "1% sodium hypochlorite")], "Waste Explorer", [
    ("Yellow", "1,2,3,8", "Incinerate", "Deep burial also allowed (p157)."),
    ("Red", "3,6,7", "Autoclave", "Or microwave, chemical (p157)."),
    ("Black", "5,9,10", "Landfill", "Solid waste (p157)."),
])

PRIN_COMPARISONS.extend([
    {"id": "comp_prin_hbv_vs_hcv", "title": "Hepatitis B versus Hepatitis C",
     "table": [["Genome", "DNA", "RNA"], ["Vaccine", "Yes", "None stated"], ["Carriers", "Occur", "About 80%"]]},
])
PRIN_CHEAT_KEY_POINTS.append(
    "Infection control (Ch 7): universal precautions for all; HIV needlestick 0.4%, HBV 6-30%; HBIg within 48 h; PEP 28 days; segregate waste by colour (OMS Reference, p147-p157).")
PRIN_CHEAT_SECTIONS["ch07"] = {
    "title": "Infection Control (Ch 7): Numbers",
    "content": """| Item | Exact Value (`OMS Reference`) |
|---|---|
| HBV incubation | **45-180 days**, mean 75 `[p145]` |
| HSV-1 share of orolabial lesions | **90%** `[p144]` |
| AIDS within 7 years | 30-40% of seropositives `[p147]` |
| Mask wear; glove change | 1 hour `[p148]`; hourly `[p149]` |
| Surface chlorine | **500-800 ppm** `[p150]` |
| Water line limit | **200 CFU/mL** `[p152]` |
| Needlestick risk | HIV 0.4%, mucosa 0.04%, HBV 6-30% `[p155]` |
| HBIg; protective titer | within 48 h; over 100 mU/mL `[p153]` |
| Spill | 1% sodium hypochlorite 30 min `[p154]` |""",
}
