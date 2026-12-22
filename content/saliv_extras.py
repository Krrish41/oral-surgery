# -*- coding: utf-8 -*-
"""
Support data for Section 10 (Salivary Gland Disorders): original inline SVG
schematics, flashcards, classification presets, comparison pairs and cheat-sheet rows.
Imported by diagrams_data.py, interactive_data.py and cheat_sheet.py.
No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _t, _b, _line, _fc, _flow, _AMB, _RED, _BLU, _GRN, _SLT

SALIV_SCHEMATICS = {}
SALIV_FLASHCARDS = {}
SALIV_PRESETS = {}
SALIV_COMPARISONS = []
SALIV_CHEAT_KEY_POINTS = []
SALIV_CHEAT_SECTIONS = {}

_GLAND = "#fde68a"
_MUS = "#fecaca"
_INK = "#475569"
_NERVE = "#ca8a04"
_ART = "#b91c1c"
_DUCT = "#15803d"


def _title(s):
    return _t(14, 18, s, 11, "#0f172a", weight="bold")


def _p(d, fill="none", stroke=_INK, width=1.6, dash=False):
    extra = ' stroke-dasharray="5,3"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{extra}/>'


def _lab(x, y, s, anchor="start", color="#334155", size=9, bold=False):
    return _t(x, y, s, size, color, anchor, "bold" if bold else "normal")


def _add(tid, svg, cards, preset_title, types):
    """Register one topic: schematic, flashcards and a classification explorer."""
    SALIV_SCHEMATICS[tid] = svg
    SALIV_FLASHCARDS[tid] = _fc(cards)
    SALIV_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


def _svg_parotid():
    body = _title("Parotid gland, lateral view (OMS Reference p756-p758)")
    # ramus and angle of mandible
    body += _p("M300,70 L345,70 L350,200 C350,222 335,232 315,232 L170,232 L170,200 L285,196 Z", "#f5e6c8")
    # masseter
    body += _p("M235,100 L315,92 L305,212 L225,205 Z", _MUS)
    # gland
    body += _p("M300,62 C340,52 400,62 402,100 C404,140 392,200 358,218 C332,232 312,214 310,190 C306,160 262,150 262,126 C262,100 275,70 300,62 Z", _GLAND, "#b45309", 1.8)
    # buccinator and second molar
    body += _p("M120,110 L170,104 L176,196 L124,190 Z", _MUS)
    body += _p("M128,160 h22 v20 h-22 Z", "#ffffff")
    # duct
    body += _p("M300,108 C260,102 210,108 172,116 C150,120 146,140 138,156", stroke=_DUCT, width=3)
    # facial nerve trunk and branches
    body += _p("M420,126 L372,134", stroke=_NERVE, width=3.2)
    for end in ("300,48", "230,76", "190,128", "190,160", "250,240"):
        ex, ey = end.split(",")
        body += _p(f"M372,134 C345,130 320,120 {ex},{ey}", stroke=_NERVE, width=1.8, dash=True)
    # ear
    body += _p("M412,58 C448,46 462,92 440,108 C430,118 416,108 412,100 Z", "#ffffff")
    body += _lab(462, 70, "external ear")
    body += _lab(428, 130, "facial nerve trunk", color=_NERVE, bold=True)
    body += _lab(428, 142, "stylomastoid foramen")
    body += _lab(296, 40, "temporal branch", color=_NERVE)
    body += _lab(232, 68, "zygomatic", "end", _NERVE)
    body += _lab(186, 128, "buccal", "end", _NERVE)
    body += _lab(186, 222, "marginal mandibular", "end", _NERVE)
    body += _lab(250, 254, "cervical branch (at apex)", "middle", _NERVE)
    body += _lab(20, 80, "Stensen duct: 4-6 cm, 1-5 mm", color=_DUCT, bold=True) + _line(150, 84, 216, 108, False)
    body += _lab(20, 94, "1.5 cm below zygomatic arch")
    body += _lab(20, 150, "opens opposite") + _lab(20, 161, "max. 2nd molar") + _line(92, 158, 126, 168, False)
    body += _lab(146, 214, "pierces buccinator", "middle")
    body += _lab(264, 196, "masseter", "middle")
    body += _lab(428, 190, "parotid (serous, 15-30 g)", bold=True) + _line(426, 188, 390, 172, False)
    body += _lab(428, 204, "80% on masseter and mandible")
    body += _lab(428, 216, "20% retromandibular")
    body += _lab(14, 276, "Facial nerve divides the gland into superficial and deep lobes, joined by an isthmus.", bold=True)
    return _svg(640, 288, body, 640)


_add("saliv_ch39_parotid_anatomy", _svg_parotid(), [
    ("Parotid duct opening?", "Opposite the maxillary second molar"),
    ("Deep lobe bed mnemonic?", "VANS: vein, arteries, nerves, styloid"),
    ("Capsule source?", "Investing layer of deep cervical fascia"),
    ("Parotid abscess incision?", "Vertical in skin, horizontal through fascia"),
], "Parotid Lobes", [
    ("Superficial lobe", "Lateral", "Swelling on face", "Lies lateral to the facial nerve"),
    ("Deep lobe", "Medial", "Pharyngeal bulge", "Lies on VANS structures in the retromandibular space"),
])


def _svg_submandibular():
    body = _title("Submandibular and sublingual glands, seen from the lingual side (OMS Reference p759-p760)")
    # mylohyoid
    body += _p("M80,120 L360,112 L372,130 L84,140 Z", _MUS)
    body += _lab(200, 130, "mylohyoid", "middle")
    # superficial part below, deep part above, wrapping the posterior border
    body += _p("M300,142 C350,132 430,130 440,170 C448,212 380,228 330,212 C296,200 280,156 300,142 Z", _GLAND, "#b45309", 1.8)
    body += _p("M352,140 C352,100 372,88 372,100 C374,116 410,104 416,134", _GLAND, "#b45309", 1.8)
    body += _lab(378, 182, "superficial part", "middle", bold=True)
    body += _lab(420, 108, "deep part", bold=True)
    # sublingual gland
    body += _p("M110,86 C130,66 200,66 214,88 C204,108 130,108 110,86 Z", _GLAND, "#b45309", 1.8)
    body += _lab(162, 90, "sublingual", "middle", bold=True)
    for x in (130, 150, 170, 190):
        body += _line(x, 74, x - 4, 58, False, "#b45309")
    body += _lab(150, 50, "ducts of Rivinus (8-20)", "middle")
    # Wharton duct
    body += _p("M390,112 C340,96 260,104 190,104 C140,104 100,70 74,52", stroke=_DUCT, width=3)
    body += _lab(20, 42, "papilla", color=_DUCT, bold=True)
    body += _lab(150, 176, "Wharton duct: 5 cm, 2-4 mm", "middle", _DUCT, bold=True) + _line(176, 164, 206, 108, False)
    # lingual nerve looping under the duct
    body += _p("M470,66 C420,70 350,80 310,96 C292,108 270,122 250,108 C234,96 220,80 200,70", stroke=_NERVE, width=2.6)
    body += _lab(476, 68, "lingual nerve", color=_NERVE, bold=True)
    body += _lab(476, 80, "lateral, inferior, medial")
    # hypoglossal
    body += _p("M470,160 C420,150 330,152 180,134", stroke=_NERVE, width=2.2, dash=True)
    body += _lab(476, 160, "hypoglossal nerve", color=_NERVE)
    body += _lab(476, 172, "below, parallel to duct")
    # facial artery
    body += _p("M520,236 C460,230 450,200 430,178 C414,160 440,120 480,112", stroke=_ART, width=2.6)
    body += _lab(524, 232, "facial artery", color=_ART, bold=True)
    body += _lab(20, 236, "Submandibular: mixed, mainly serous, 7-15 g, J-shaped")
    body += _lab(20, 250, "Sublingual: 3-4 g, mainly mucous, no capsule")
    return _svg(640, 264, body, 640)


_add("saliv_ch39_submandibular_sublingual_minor", _svg_submandibular(), [
    ("Nerve looping under Wharton's duct?", "Lingual nerve"),
    ("Gland with no capsule?", "Sublingual"),
    ("Serous minor glands?", "Ebner's glands"),
    ("Share of resting saliva from the submandibular?", "Over 60%"),
], "Major and Minor Glands", [
    ("Submandibular", "Mixed", "7-15 g", "Mainly serous; Wharton's duct"),
    ("Sublingual", "Mucous", "3-4 g", "Rivinus and Bartholin ducts; no capsule"),
    ("Minor", "Mucous", "800-1000", "Junction of hard and soft palate; own simple duct"),
])


def _svg_secretomotor():
    body = _title("Secretomotor pathways (OMS Reference p761)")
    rows = [
        (34, "Parotid (CN IX)", ["Inferior salivary nucleus", "Lesser petrosal nerve", "Otic ganglion", "Auriculotemporal nerve", "Parotid"], _BLU),
        (104, "Submandibular and sublingual (CN VII)", ["Superior salivary nucleus", "Chorda tympani, lingual n.", "Submandibular ganglion", "Postganglionic fibres", "Both glands"], _GRN),
        (174, "Sympathetic (vasomotor)", ["T1-T3 segments", "Preganglionic fibres", "Superior cervical ganglion", "Along arteries", "All glands"], _AMB),
    ]
    for y, head, steps, pal in rows:
        body += _lab(14, y + 2, head, bold=True)
        for i, s in enumerate(steps):
            words = s.split()
            if len(s) > 17 and len(words) > 1:
                cut = (len(words) + 1) // 2
                lines = [" ".join(words[:cut]), " ".join(words[cut:])]
            else:
                lines = [s]
            x = 12 + i * 125
            body += _b(x, y + 10, 112, 40, lines, pal, 8.5)
            if i < 4:
                body += _line(x + 112, y + 30, x + 124, y + 30)
    body += _lab(14, 246, "Parasympathetic: abundant watery saliva. Sympathetic: scant, viscous, enzyme-rich saliva.", bold=True)
    body += _lab(14, 262, "Spine of sphenoid: chorda tympani medial, auriculotemporal lateral.")
    return _svg(640, 272, body, 640)


_add("saliv_ch39_physiology_saliva", _svg_secretomotor(), [
    ("Parotid relay?", "Otic ganglion"),
    ("Submandibular relay?", "Submandibular ganglion"),
    ("Daily output?", "1 to 1.5 litres"),
    ("Pain-killer in saliva?", "Opiorphin"),
], "Autonomic Effects", [
    ("Parasympathetic", "Watery", "Abundant flow", "Interruption causes atrophy"),
    ("Sympathetic", "Viscous", "Scant flow", "Interruption causes no significant change"),
])


def _svg_saliv_classification():
    return _flow("Classification of salivary gland diseases (OMS Reference p764)", [
        ("A. Developmental", "aplasia, atresia, aberrancy, hyperplasia, congenital fistula"),
        ("B. Inflammatory enlargement", "viral, bacterial, fungal, allergic, sarcoid, obstructive"),
        ("B. Non-inflammatory", "Sjogren, Mikulicz, cirrhosis, diabetes, nutrition, HIV"),
        ("C. Cysts", "extravasation, retention, ranula"),
        ("D. Benign tumours", "pleomorphic, Warthin, basal cell, myoepithelioma, canalicular, papilloma"),
        ("D. Malignant tumours", "mucoepidermoid, adenoid cystic, malignant pleomorphic"),
        ("E. Sialometaplasia", "necrotizing"),
        ("F. Dysfunction", "xerostomia, sialorrhea"),
    ], cols=4)


_add("saliv_ch39_classification_sialorrhea_xerostomia", _svg_saliv_classification(), [
    ("Define xerostomia.", "Subjective sensation of dry mouth"),
    ("Drug for dry mouth and dose?", "Pilocarpine 5-10 mg, 3-4 times daily"),
    ("Drug for drooling?", "Atropine"),
    ("Caries in xerostomia?", "Cervical and root caries"),
], "Salivary Dysfunction", [
    ("Sialorrhea", "Excess", "Drooling", "Rabies, heavy metals, lithium, cholinergics, cerebral palsy"),
    ("Xerostomia", "Dry", "Foamy ropy saliva", "Drugs, radiation, Sjogren's, ageing, mouth breathing"),
])


def _svg_stone_formation():
    return _flow("Sialolith formation and effects (OMS Reference p765-p766)", [
        ("1. Stasis", "dehydration, fasting, drugs, tortuous uphill duct"),
        ("2. Organic nidus", "epithelial cells, bacteria, foreign body, mucin"),
        ("3. Calcification", "laminated calcium phosphate, about 1 mm a year"),
        ("4. Obstruction", "raised pressure, meal time pain and swelling"),
        ("5. Infection", "acute suppurative or chronic recurrent sialadenitis"),
        ("6. Late", "sialoangiectasis, mucocele, rarely atrophy"),
    ])


_add("saliv_ch39_sialolithiasis", _svg_stone_formation(), [
    ("Commonest site of stones?", "Submandibular, 80-94%"),
    ("Systemic cause of calculi?", "Gout"),
    ("Film for Wharton's duct stone?", "Mandibular occlusal"),
    ("Parotid stones on film?", "50-80% radiolucent"),
], "Stone Sites", [
    ("Submandibular", "80-94%", "Mostly radio-opaque", "Alkaline mucinous saliva, long uphill duct"),
    ("Parotid", "5-18%", "Mostly radiolucent", "Multiple in 60%"),
    ("Sublingual", "2% or less", "Rare", "Short ducts"),
])


def _svg_sialolithotomy():
    body = _title("Transoral sialolithotomy of the submandibular duct (OMS Reference p768)")
    # floor of mouth with tongue retracted
    body += _p("M150,230 C150,90 250,40 320,40 C390,40 490,90 490,230", "#fecdd3")
    body += _p("M250,44 C270,110 370,110 390,44", "#fda4af")
    body += _lab(320, 62, "tongue lifted with gauze", "middle")
    # teeth arc
    for x, y in ((160, 200), (166, 165), (180, 132), (200, 104), (440, 104), (460, 132), (474, 165), (480, 200)):
        body += _p(f"M{x-8},{y-8} h16 v16 h-16 Z", "#ffffff")
    # duct
    body += _p("M306,108 C290,150 250,180 210,215", stroke=_DUCT, width=4)
    body += _lab(312, 108, "papilla")
    # stone
    body += '<ellipse cx="258" cy="170" rx="13" ry="9" fill="#fef08a" stroke="#854d0e" stroke-width="1.6"/>'
    # mucosal and duct incision
    body += _p("M282,146 L232,192", stroke=_ART, width=1.8, dash=True)
    # stay suture behind the stone
    body += _p("M222,188 L244,212", stroke="#1d4ed8", width=2.6)
    body += _lab(20, 176, "stone") + _line(48, 174, 244, 170, False)
    body += _lab(20, 216, "suture behind stone", color="#1d4ed8", bold=True) + _line(118, 214, 224, 198, False)
    body += _lab(20, 140, "incision parallel to duct,", color=_ART) + _lab(20, 152, "longitudinal over stone", color=_ART)
    body += _line(140, 146, 272, 154, False)
    body += _lab(498, 150, "protect:") + _lab(498, 162, "lingual nerve,") + _lab(498, 174, "sublingual gland")
    body += _lab(14, 254, "Probe the anterior duct for patency; suture at mucosal level. Done under local anaesthesia.", bold=True)
    return _svg(640, 266, body, 640)


_add("saliv_ch39_stone_management", _svg_sialolithotomy(), [
    ("Milking limit?", "Stone no further than 2 cm from the opening"),
    ("Cannula duration?", "2 to 4 weeks"),
    ("First shock wave report?", "Marmary, 1986"),
    ("Endoscopic size limit for simple removal?", "5 mm"),
], "Stone Removal Options", [
    ("Milking", "Peripheral", "Within 2 cm", "Lacrimal probes or dilators"),
    ("Ductotomy", "Anterior", "Under LA", "Transoral sialolithotomy"),
    ("Lithotripsy", "No open surgery", "ESWL or endoscopic", "Fragments flushed or retrieved"),
    ("Sialadenectomy", "Posterior or multiple", "Under GA", "Extraoral gland removal"),
])


def _svg_sialadenitis():
    return _flow("Mumps against bacterial parotitis (OMS Reference p769-p770)", [
        ("Mumps cause", "paramyxovirus, droplets"),
        ("Mumps picture", "75% bilateral, ear lobe raised, no pus"),
        ("Mumps tests and care", "raised amylase; symptomatic; MMR vaccine"),
        ("Bacterial cause", "Staph. aureus, streptococci, stasis"),
        ("Bacterial picture", "unilateral tense red tender gland, pus at duct"),
        ("Bacterial care", "antibiotics, hydration, sialogogues, drainage"),
    ])


_add("saliv_ch39_sialadenitis_mumps_bacterial", _svg_sialadenitis(), [
    ("Mumps virus?", "Paramyxovirus"),
    ("Mumps incubation?", "2 to 3 weeks"),
    ("Sign of bacterial parotitis?", "Pus from Stensen's duct"),
    ("Chronic disease infusion?", "Erythromycin or tetracycline"),
], "Sialadenitis Types", [
    ("Mumps", "Viral", "No pus", "Self-limiting, bilateral"),
    ("Acute bacterial", "Suppurative", "Pus", "Unilateral, leucocytosis"),
    ("Chronic bacterial", "Recurrent", "Low virulence", "May atrophy; excise if intractable"),
])


def _svg_mucocele_ranula():
    body = _title("Mucocele types and plunging ranula (OMS Reference p771-p775)")
    # extravasation
    body += _p("M30,70 L190,70", stroke=_INK, width=2.4)
    body += '<ellipse cx="110" cy="112" rx="52" ry="34" fill="#bfdbfe" stroke="#b45309" stroke-width="3" stroke-dasharray="3,3"/>'
    body += _p("M110,146 L92,190", stroke=_DUCT, width=3)
    body += _p("M70,200 C60,180 110,172 112,196 C110,218 78,218 70,200 Z", _GLAND, "#b45309")
    body += _lab(110, 115, "spilled mucin", "middle")
    body += _lab(110, 236, "Extravasation: torn duct,", "middle", bold=True)
    body += _lab(110, 250, "granulation wall, no epithelium", "middle")
    # retention
    body += _p("M230,70 L390,70", stroke=_INK, width=2.4)
    body += _p("M310,190 C308,160 260,150 260,116 C262,80 358,80 360,116 C360,150 314,160 312,190 Z", "#bfdbfe", _DUCT, 2.6)
    body += '<ellipse cx="311" cy="96" rx="10" ry="7" fill="#fef08a" stroke="#854d0e" stroke-width="1.5"/>'
    body += _p("M278,200 C268,180 340,172 342,196 C338,218 284,220 278,200 Z", _GLAND, "#b45309")
    body += _lab(326, 98, "block")
    body += _lab(310, 236, "Retention: blocked duct,", "middle", bold=True)
    body += _lab(310, 250, "ductal epithelium lining", "middle")
    # plunging ranula, coronal floor of mouth
    body += _p("M430,70 C480,30 570,30 620,70", "#fda4af")
    body += _lab(525, 58, "tongue", "middle")
    body += _p("M420,130 C480,150 570,150 630,130", stroke=_ART, width=3)
    body += _lab(626, 122, "mylohyoid", "end", _ART)
    body += _p("M450,84 C500,70 530,100 505,128 C500,150 520,160 530,178 C540,212 470,214 468,180 C466,158 488,152 486,138 C440,130 432,96 450,84 Z", "#bfdbfe", "#1d4ed8", 1.8)
    body += _lab(466, 106, "ranula")
    body += _lab(499, 196, "neck", "middle")
    body += _lab(525, 236, "Plunging ranula:", "middle", bold=True)
    body += _lab(525, 250, "through mylohyoid into neck", "middle")
    return _svg(640, 264, body, 640)


_add("saliv_ch39_mucocele_ranula", _svg_mucocele_ranula(), [
    ("Commoner mucocele?", "Extravasation"),
    ("Lining of extravasation cyst?", "None, granulation tissue"),
    ("Meaning of rana?", "Frog"),
    ("Simple ranula treatment?", "Remove the sublingual gland"),
], "Salivary Cysts", [
    ("Extravasation", "Trauma", "No epithelium", "Lower lip, young"),
    ("Retention", "Obstruction", "Ductal epithelium", "Palate, cheek, floor, sinus"),
    ("Ranula", "Floor of mouth", "Non-pitting", "Marsupialise or remove sublingual gland"),
])


def _svg_tumor_distribution():
    body = _title("Salivary tumours by gland and behaviour (OMS Reference p775)")
    rows = [("Parotid", 75, 80, "80% benign"), ("Submandibular", 15, 50, "50% benign, 50% malignant"),
            ("Sublingual and minor", 10, 35, "60-70% malignant")]
    for i, (name, share, benign, note) in enumerate(rows):
        y = 40 + i * 52
        body += _lab(14, y + 17, name, size=10, bold=True)
        w = share * 5
        body += f'<rect x="150" y="{y}" width="{w}" height="26" fill="#dcfce7" stroke="#15803d"/>'
        bw = w * benign / 100
        body += f'<rect x="{150 + bw}" y="{y}" width="{w - bw}" height="26" fill="#fee2e2" stroke="#b91c1c"/>'
        body += _lab(150 + w + 8, y + 12, f"{share}% of all tumours", size=9, bold=True)
        body += _lab(150 + w + 8, y + 24, note)
    body += _lab(150, 208, "green: benign part; red: malignant part of each bar")
    body += _lab(14, 232, "Pleomorphic adenoma: over 50% of all, 90% of benign; 90% in the parotid.", bold=True)
    return _svg(640, 244, body, 640)


_add("saliv_ch39_benign_tumors", _svg_tumor_distribution(), [
    ("Commonest salivary tumour?", "Pleomorphic adenoma"),
    ("Is it radiosensitive?", "No"),
    ("Warthin's other name?", "Papillary cystadenoma lymphomatosum"),
    ("Smoking-linked tumour?", "Warthin's tumour"),
], "Benign Tumours", [
    ("Pleomorphic adenoma", "Mixed", "Female, 4th-6th decade", "Encapsulated, mobile; excise with margins"),
    ("Warthin's tumour", "Parotid", "Male, 5th decade", "May be bilateral; excise"),
])


def _svg_malignant():
    return _flow("Malignant salivary tumours and their mimic (OMS Reference p776-p779)", [
        ("Mucoepidermoid, low grade", "nearly benign, very good prognosis"),
        ("Mucoepidermoid, high grade", "pain, ulcer, palsy; nodes, lung, bone, brain"),
        ("Adenoid cystic", "cylindroma; perineural invasion; radical excision; radioresistant"),
        ("Other carcinomas", "radical excision followed by irradiation"),
        ("Sialometaplasia", "ischaemia, ulcer on palate, mimics cancer"),
        ("Its course", "biopsy, peroxide or saline, gentian violet, heals 6-8 weeks"),
    ])


_add("saliv_ch39_malignant_sialometaplasia", _svg_malignant(), [
    ("Perineural spread?", "Adenoid cystic carcinoma"),
    ("Mucocele mimic?", "Intraoral mucoepidermoid carcinoma"),
    ("Cancer-like self-healing ulcer?", "Necrotizing sialometaplasia"),
    ("Its healing time?", "6 to 8 weeks"),
], "Malignant and Mimic", [
    ("Mucoepidermoid", "3 grades", "Children too", "More radical than for pleomorphic adenoma"),
    ("Adenoid cystic", "Perineural", "Radioresistant", "Radical excision"),
    ("Sialometaplasia", "Benign", "Self-limiting", "Conservative care"),
])


def _svg_sjogren():
    body = _title("Sjogren syndrome (OMS Reference p779-p782)")
    body += _b(30, 40, 160, 44, ["Dry eyes", "lacrimal hypofunction"], _BLU)
    body += _b(240, 40, 160, 44, ["Dry mouth", "salivary hypofunction"], _BLU)
    body += _b(450, 40, 160, 44, ["Connective tissue disease", "RA, SLE, PAN"], _RED, 9)
    body += _line(110, 84, 180, 116) + _line(320, 84, 240, 116) + _line(530, 84, 470, 116)
    body += _b(110, 118, 200, 36, ["Primary: eyes and mouth"], _GRN)
    body += _b(360, 118, 220, 36, ["Secondary: both plus disease"], _AMB)
    body += _line(310, 136, 358, 136)
    body += _lab(14, 182, "Eye tests (2 of 3 abnormal = dry eyes):", bold=True)
    body += _b(14, 190, 198, 46, ["Schirmer", "normal 15 mm in 5 min", "Sjogren under 5 mm"], _SLT, 9)
    body += _b(222, 190, 190, 46, ["Rose Bengal", "damaged cornea"], _SLT, 9)
    body += _b(422, 190, 204, 46, ["Tear break-up time", "slit lamp, dry spot"], _SLT, 9)
    body += _lab(14, 258, "Women over 40, F:M 10:1. Sialogram: cherry blossom or branchless fruit laden tree.", bold=True)
    return _svg(640, 270, body, 640)


_add("saliv_ch39_sialadenosis_sjogren", _svg_sjogren(), [
    ("Sex ratio?", "Female to male 10:1"),
    ("Schirmer in Sjogren's?", "Under 5 mm in 5 minutes"),
    ("Sialogram?", "Cherry blossom"),
    ("Sialadenosis is?", "Non-inflammatory non-neoplastic swelling"),
], "Sjogren and Sialadenosis", [
    ("Primary Sjogren", "Two features", "Parotid enlargement", "Dry eyes and dry mouth"),
    ("Secondary Sjogren", "With disease", "Rheumatoid arthritis", "Also SLE, polyarteritis nodosa"),
    ("Sialadenosis", "Painless", "Bilateral parotid", "Hormonal, metabolic, nutritional, HIV"),
])


def _svg_sialograms():
    body = _title("Sialogram patterns to draw (OMS Reference p779-p782)")

    def branch(x, y):
        out = _p(f"M{x},{y+120} L{x},{y+60} M{x},{y+95} L{x-30},{y+62} L{x-42},{y+40} M{x-30},{y+62} L{x-44},{y+66}"
                 f" M{x},{y+80} L{x+28},{y+52} L{x+40},{y+30} M{x+28},{y+52} L{x+44},{y+56} M{x},{y+60} L{x-12},{y+28}"
                 f" M{x},{y+60} L{x+10},{y+22}", stroke=_INK, width=2)
        return out

    def dot(cx, cy, r):
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#475569"/>'

    # tree in winter
    body += branch(70, 34)
    body += _lab(70, 172, "Tree in winter", "middle", bold=True) + _lab(70, 184, "normal parotid", "middle")
    # filling defect
    body += _p("M160,150 L196,112", stroke=_INK, width=6) + _p("M212,96 C226,82 238,70 252,66", stroke=_INK, width=10)
    body += _line(232, 128, 208, 108)
    body += _lab(205, 172, "Filling defect", "middle", bold=True) + _lab(205, 184, "calculus, dilated behind", "middle")
    # sausage
    body += _p("M290,150 L304,128", stroke=_INK, width=3)
    for cx, cy, rx in ((316, 112, 16), (336, 86, 18), (352, 58, 14)):
        body += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="11" fill="#475569" transform="rotate(-55 {cx} {cy})"/>'
    body += _lab(325, 172, "Sausage string", "middle", bold=True) + _lab(325, 184, "sialodochitis", "middle")
    # cherry blossom
    body += branch(450, 34)
    for cx, cy in ((408, 74), (406, 100), (420, 50), (438, 62), (460, 56), (478, 62), (494, 84), (482, 108), (426, 110), (470, 122), (436, 92), (466, 92), (448, 46), (500, 60)):
        body += dot(cx, cy, 5)
    body += _lab(450, 172, "Cherry blossom", "middle", bold=True) + _lab(450, 184, "Sjogren syndrome", "middle")
    # ball in hand
    body += '<circle cx="570" cy="92" r="30" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>'
    body += _p("M560,154 L556,134 C526,124 522,70 556,54 M556,134 C590,132 616,100 602,62 M556,134 C540,110 532,100 534,86", stroke=_INK, width=2.2)
    body += _lab(572, 172, "Ball in hand", "middle", bold=True) + _lab(572, 184, "tumour or cyst", "middle")
    body += _lab(14, 210, "Also: bush in winter = normal submandibular; pruning of tree = sialadenitis.", bold=True)
    return _svg(640, 222, body, 640)


_add("saliv_ch39_sialography", _svg_sialograms(), [
    ("Ball in hand?", "Tumour or cyst"),
    ("Sausage pattern?", "Sialodochitis"),
    ("Contraindications?", "Contrast allergy, acute infection, pending thyroid tests"),
    ("Phases?", "Ductal, acinar, postevacuation"),
], "Sialogram Patterns", [
    ("Tree in winter", "Normal", "Parotid", "Main duct 1-2 mm"),
    ("Bush in winter", "Normal", "Submandibular", "Main duct 3-4 mm"),
    ("Cherry blossom", "Disease", "Sjogren", "Punctate sialectasis"),
    ("Ball in hand", "Mass", "Tumour or cyst", "Ducts curve round it"),
])


def _svg_retromandibular():
    body = _title("Axial CT sign: the retromandibular vein marks the facial nerve plane (OMS Reference p787)")
    for ox, label, deep in ((0, "Superficial mass", False), (320, "Deep mass", True)):
        body += _p(f"M{60+ox},60 C{140+ox},30 {250+ox},60 {260+ox},130 C{262+ox},190 {200+ox},215 {110+ox},200 C{70+ox},190 {40+ox},110 {60+ox},60 Z", _GLAND, "#b45309")
        body += _lab(ox + 20, 232, "medial") + _lab(ox + 262, 232, "lateral")
        vx = 160 + ox if deep else 112 + ox
        mx = 110 + ox if deep else 200 + ox
        body += _p(f"M{140+ox},50 C{150+ox},100 {140+ox},160 {150+ox},206", stroke=_NERVE, width=2, dash=True)
        body += f'<circle cx="{mx}" cy="124" r="26" fill="#fecaca" stroke="#b91c1c" stroke-width="1.6"/>'
        body += f'<circle cx="{vx}" cy="140" r="9" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.6"/>'
        body += _lab(ox + 150, 232, label, "middle", bold=True)
        note = "vein pushed laterally: lesion medial to nerve" if deep else "vein unmoved or medial: lesion lateral to nerve"
        body += _lab(ox + 150, 246, note, "middle")
    body += _lab(150, 44, "plane of facial nerve", color=_NERVE)
    body += _lab(14, 266, "Blue: retromandibular vein. Red: the mass. Dashed yellow: facial nerve plane.")
    return _svg(640, 276, body, 640)


_add("saliv_ch39_imaging_other", _svg_retromandibular(), [
    ("Scintigraphy isotope?", "Technetium 99m pertechnetate"),
    ("CT slices?", "5 mm continuous"),
    ("MRI contrast?", "Gadolinium-DTPA"),
    ("Ultrasound blind spot?", "Anterior deep lobe"),
], "Imaging Choices", [
    ("Plain film", "Calcification", "30% mineral change", "Occlusal, lateral oblique, intrabuccal"),
    ("Ultrasound", "First line", "No radiation", "Almost 90% benign versus malignant"),
    ("CT", "Stones, abscess", "Retromandibular vein sign", "5 mm slices"),
    ("MRI", "Soft tissue", "Facial nerve seen", "Perineural spread"),
])


def _svg_exam_algorithm():
    return _flow("Working up a salivary swelling (OMS Reference p789-p790)", [
        ("1. History", "onset, pain, relation to meals, growth rate"),
        ("2. Inspection", "red warm skin, tense parotid, facial weakness"),
        ("3. Palpation", "bimanual; tenderness; consistency; whole gland or part"),
        ("4. Duct", "express saliva; pus means bacterial infection"),
        ("5. Mobility", "free: adenoma, schwannoma, node; fixed: abscess, cancer"),
        ("6. Tests", "films, sialography, imaging, sialochemistry, biopsy"),
    ])


_add("saliv_ch39_examination_dd_sialochemistry", _svg_exam_algorithm(), [
    ("Meal-related swelling?", "Sialolith"),
    ("Rapid painless growth?", "High grade malignancy"),
    ("Sialometry?", "Measurement of salivary flow"),
    ("IgA rises in?", "Sjogren's syndrome"),
], "Swelling Patterns", [
    ("Inflammatory", "Painful", "Whole gland", "Red warm skin"),
    ("Obstructive", "Meal related", "Remissions", "Stone"),
    ("Benign tumour", "Slow", "Mobile", "No palsy"),
    ("Malignant tumour", "Rapid", "Fixed, hard", "Ulcer, palsy"),
])


def _svg_nerve_landmarks():
    body = _title("Finding the facial nerve trunk, antegrade (OMS Reference p792)")
    # ear and Y incision
    body += _p("M210,48 C262,34 288,96 252,124 C238,136 220,124 214,110 Z", "#ffffff")
    body += _p("M206,48 C196,90 196,120 210,140 C200,170 150,180 112,214 L70,222", stroke=_ART, width=2.2, dash=True)
    body += _p("M210,140 C244,146 268,128 272,92", stroke=_ART, width=2.2, dash=True)
    body += _lab(70, 240, "Y-shaped incision, forward to hyoid", color=_ART, bold=True)
    # tragal pointer
    body += _p("M330,70 L372,84 L346,104 Z", "#e2e8f0")
    body += _lab(386, 74, "tragal (Conley's) pointer", bold=True) + _line(384, 72, 358, 84, False)
    # digastric posterior belly
    body += _p("M300,188 L460,130 L470,150 L310,208 Z", _MUS)
    body += _lab(470, 190, "posterior belly of digastric") + _line(468, 186, 420, 162, False)
    # nerve
    body += _p("M392,130 C366,138 340,140 316,142", stroke=_NERVE, width=4)
    for ex, ey in ((270, 108), (262, 146), (280, 178)):
        body += _p(f"M316,142 L{ex},{ey}", stroke=_NERVE, width=2)
    body += _lab(482, 130, "facial nerve trunk", color=_NERVE, bold=True)
    body += _lab(482, 142, "from stylomastoid foramen")
    body += _line(346, 106, 346, 136)
    body += _lab(352, 118, "1-1.5 cm deep and inferior")
    body += _lab(316, 224, "nerve: 1 cm deep to upper border of digastric")
    body += _lab(316, 238, "proximal marker: tympanomastoid fissure")
    body += _lab(14, 262, "Retrograde option: from marginal mandibular or buccal branches (10% more nerve injury).", bold=True)
    return _svg(640, 274, body, 640)


_add("saliv_ch39_parotidectomy_facial_nerve", _svg_nerve_landmarks(), [
    ("Antegrade landmark?", "Tragal pointer"),
    ("Retrograde start?", "Marginal mandibular or buccal branches"),
    ("Incision shape?", "Y-shaped"),
    ("Drain after superficial parotidectomy?", "Corrugated rubber drain"),
], "Parotid Operations", [
    ("Superficial parotidectomy", "Lateral lobe", "Nerve preserved", "Pleomorphic adenoma"),
    ("Total parotidectomy", "Both lobes", "ECA ligated", "Nerve may be lost in cancer"),
])


def _svg_smg_excision():
    body = _title("Submandibular gland excision (OMS Reference p793-p795)")
    body += _p("M60,50 L560,50 C570,90 540,104 500,104 L120,92 C90,90 66,76 60,50 Z", "#f5e6c8")
    body += _lab(300, 74, "lower border of mandible", "middle")
    body += _p("M220,120 C290,104 420,116 418,166 C412,208 300,214 240,192 C200,176 194,132 220,120 Z", _GLAND, "#b45309", 1.8)
    body += _lab(312, 164, "gland held with Allis forceps", "middle", bold=True)
    body += _p("M150,222 C260,238 380,238 480,214", stroke=_ART, width=2.4, dash=True)
    body += _lab(484, 218, "skin crease incision", color=_ART, bold=True)
    body += _lab(484, 230, "4-5 cm, 2.5-5 cm below")
    body += _p("M430,230 C420,190 440,150 400,128 C380,116 390,100 420,86", stroke=_ART, width=3)
    body += _lab(446, 152, "facial artery", color=_ART) + _lab(446, 164, "ligated twice")
    body += _p("M370,96 C300,110 250,118 190,112 C170,110 150,100 130,104", stroke=_NERVE, width=2.6)
    body += _lab(50, 120, "lingual nerve", color=_NERVE, bold=True)
    body += _p("M236,146 C200,140 160,132 110,136", stroke=_DUCT, width=3.4)
    for x in (178, 196):
        body += _line(x, 128, x, 146, False, "#1d4ed8")
    body += _lab(50, 156, "duct cut between", color=_DUCT, bold=True) + _lab(50, 168, "two ligatures", color=_DUCT)
    body += _p("M110,190 C170,196 230,210 290,214", stroke=_NERVE, width=2, dash=True)
    body += _lab(50, 186, "hypoglossal nerve", color=_NERVE)
    body += _lab(14, 262, "Protect the marginal mandibular branch; vacuum drain; close in layers.", bold=True)
    return _svg(640, 274, body, 640)


_add("saliv_ch39_submandibular_excision_complications", _svg_smg_excision(), [
    ("Incision level?", "2.5 to 5 cm below the mandible"),
    ("Drain?", "Vacuum drain"),
    ("Frey's syndrome?", "Gustatory sweating and flushing"),
    ("Sialocele drug?", "Botulinum toxin type A"),
], "Complications", [
    ("Nerve injury", "Commonest", "Lingual, facial", "Informed consent"),
    ("Frey's syndrome", "Rare", "Gustatory sweating", "Dermal graft to prevent"),
    ("Fistula or sialocele", "Uncommon", "Saliva under flap", "Aspiration, compression, botulinum toxin"),
])


SALIV_COMPARISONS.extend([
    {"id": "comp_extravasation_vs_retention_mucocele", "title": "Extravasation versus Retention Mucocele",
     "table": [["Cause", "Duct laceration", "Duct obstruction"], ["Lining", "Granulation tissue", "Ductal epithelium"]]},
    {"id": "comp_mumps_vs_bacterial_parotitis", "title": "Mumps versus Acute Bacterial Parotitis",
     "table": [["Side", "75% bilateral", "Unilateral"], ["Pus at duct", "Absent", "Present"]]},
])

SALIV_CHEAT_KEY_POINTS.append(
    "Salivary glands (Ch 39): 1-1.5 L a day; stones 80-94% submandibular; 75% of tumours parotid, 80% of those benign; "
    "pleomorphic adenoma 90% of benign tumours, radioresistant; nerve trunk 1-1.5 cm deep and inferior to the tragal pointer "
    "(OMS Reference, p755-p796).")

SALIV_CHEAT_SECTIONS["ch39"] = {
    "title": "Salivary Gland Diseases (Ch 39): Numbers and Names",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Gland weights | Parotid **15-30 g**, submandibular **7-15 g**, sublingual **3-4 g** `[p756-p760]` |
| Ducts | Stensen **4-6 cm**, 1-5 mm; Wharton **5 cm**, 2-4 mm `[p758-p759]` |
| Daily saliva | **1-1.5 L**; parotid 45%, submandibular 45% `[p761]` |
| Stones | Submandibular **80-94%**, parotid 5-18%; grow **1 mm a year** `[p765-p766]` |
| Pilocarpine | **5-10 mg** 3-4 times daily `[p765]` |
| Mumps | Incubation **2-3 weeks**; orchitis **20%** `[p769]` |
| Tumour share | Parotid **75%** (80% benign); minor **60-70%** malignant `[p775]` |
| Sjogren | F:M **10:1**; Schirmer **under 5 mm** `[p780-p781]` |
| Sialography | Carpy **1902**; **0.76-1.0 mL** parotid, **0.5-0.75 mL** submandibular `[p783, p785]` |
| Nerve landmark | **1-1.5 cm** deep and inferior to tragal pointer `[p792]` |""",
}
