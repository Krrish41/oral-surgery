# -*- coding: utf-8 -*-
"""
Interactive data presets, comparison pairs, spotters, and 15-mark exam rubric for Oral and Maxillofacial Surgery Pro.
"""

CLASSIFICATION_PRESETS = {
    "la_ch09_definitions_classification_mechanism": {
        "title": "Local Anesthetic Classification Explorer: Ester, Amide & Duration",
        "types": [
            {
                "name": "Esters",
                "badge": "PABA metabolite",
                "hemodynamics": "Less stable | Plasma cholinesterase | Allergy common",
                "summary": "Benzoic acid esters (cocaine, benzocaine, butacaine, hexylcaine, piperocaine, tetracaine) and PABA esters (procaine, chloroprocaine, propoxycaine). Metabolism of most produces PABA, associated with allergic reaction (p182)."
            },
            {
                "name": "Amides",
                "badge": "ABDE LMPR",
                "hemodynamics": "Heat stable | Liver metabolism | Allergy very rare",
                "summary": "Articaine, bupivacaine, dibucaine, etidocaine, lidocaine, mepivacaine, prilocaine, ropivacaine; now more commonly used than esters (p182)."
            },
            {
                "name": "Ultra-short and short acting",
                "badge": "under 30 min / 45-75 min",
                "hemodynamics": "Procaine plain | 2% lidocaine plain | 2% lidocaine with 1:100,000 epinephrine",
                "summary": "Ultra-short under 30 min (procaine plain, 2% lidocaine plain, 4% prilocaine plain for infiltration); short 45-75 min (2% lidocaine with 1:100,000 epinephrine, 2% mepivacaine with levonordefrin, 4% prilocaine for nerve block) (p183)."
            },
            {
                "name": "Medium and long acting",
                "badge": "90-150 min / 180 min or more",
                "hemodynamics": "4% prilocaine with epinephrine | Bupivacaine | Etidocaine",
                "summary": "Medium 90-150 min (4% prilocaine with 1:200,000 epinephrine; 2% lidocaine and 2% mepivacaine with vasoconstrictor); long 180 min or more (0.5% bupivacaine with 1:200,000 epinephrine; etidocaine) (p183)."
            }
        ]
    },
    "la_ch09_pharmacology_lignocaine_vasoconstrictors_doses": {
        "title": "Vasoconstrictor Explorer: Epinephrine versus Felypressin",
        "types": [
            {
                "name": "Epinephrine (adrenaline)",
                "badge": "0.2 mg healthy / 0.04 mg cardiac",
                "hemodynamics": "Alpha + beta | Excellent hemostasis | Rebound bleeding",
                "summary": "Natural catecholamine; positive inotropic and chronotropic; rebound beta-2 vasodilatation causes late bleeding; limited to 0.04 mg in cardiac patients (p188)."
            },
            {
                "name": "Felypressin (Octapressin)",
                "badge": "0.27 IU maximum",
                "hemodynamics": "Venous action | No myocardial effect | Oxytocic",
                "summary": "Synthetic vasopressin analog with 3% prilocaine at 0.03 IU/mL; poor hemostasis; contraindicated in pregnancy (p189)."
            },
            {
                "name": "Contraindications (Box 9.3)",
                "badge": "Know the six groups",
                "hemodynamics": "CVD | Thyrotoxicosis, diabetes | Beta-blockers, MAOI, TCA",
                "summary": "Significant cardiovascular disease, uncontrolled non-cardiovascular disease, nonspecific beta-blockers, MAOIs, tricyclic antidepressants and phenothiazines, sulfite sensitivity, halogenated GA agents, pregnancy (p189)."
            }
        ]
    },
    "la_ch09_maxillary_nerve_blocks": {
        "title": "Maxillary Block Explorer",
        "types": [
            {
                "name": "PSA block",
                "badge": "16 mm, up-in-back",
                "hemodynamics": "25 G short | 30-60 s | wait 3-5 min",
                "summary": "Pulps of maxillary third, second and first molars (mesiobuccal root of the first molar inconsistent, 28%); risk of hematoma (p198-p199)."
            },
            {
                "name": "Infraorbital block",
                "badge": "about 2 mL",
                "hemodynamics": "Bicuspid or central incisor approach | pressure 1 min",
                "summary": "Central incisor to second premolar plus mesiobuccal root of the first molar; lower eyelid, lateral nose and upper lip (p200)."
            },
            {
                "name": "Greater palatine and nasopalatine",
                "badge": "0.25-0.5 mL",
                "hemodynamics": "Palatal | slow deposition | blanching",
                "summary": "Greater palatine covers the posterior hard palate to the first premolar; nasopalatine covers the anterior hard palate and is the most painful intraoral injection (p201-p202)."
            },
            {
                "name": "Extraoral maxillary (V2)",
                "badge": "22 G, 4 inch",
                "hemodynamics": "Marker 4.5 cm | 1-2 mL",
                "summary": "Used when trauma or trismus prevents intraoral access; blocks the entire maxillary nerve (p203)."
            }
        ]
    },
    "la_ch09_mandibular_nerve_blocks_ianb_gow_gates_akinosi": {
        "title": "Mandibular Block Explorer: IANB, Gow-Gates, Vazirani-Akinosi",
        "types": [
            {
                "name": "Conventional IANB",
                "badge": "Lowest height",
                "hemodynamics": "Mouth wide open | bone contact | 6-10 mm above molar plane",
                "summary": "IAN and lingual nerve, long buccal separately; onset 5-10 min (p204-p207)."
            },
            {
                "name": "Gow-Gates",
                "badge": "Highest, entire V3",
                "hemodynamics": "Wide open | lateral condylar neck | 25 mm",
                "summary": "Blocks IAN, lingual, mylohyoid, auriculotemporal and long buccal; onset 5-7 min; useful after failed IANB (p209-p210)."
            },
            {
                "name": "Vazirani-Akinosi",
                "badge": "Closed mouth",
                "hemodynamics": "Bevel away from ramus | 25-30 mm | no bone contact",
                "summary": "Useful in trismus and bifid IAN; does not block the long buccal nerve (p210-p211)."
            }
        ]
    }
}

COMPARISON_PAIRS = [
    {
        "id": "comp_esters_amides",
        "title": "Esters vs Amides",
        "table": [
            [
                "Prototype / examples",
                "Procaine, benzocaine, cocaine, tetracaine, chloroprocaine",
                "Lignocaine, articaine, bupivacaine, mepivacaine, prilocaine, ropivacaine (`ABDE LMPR`)"
            ],
            [
                "Solution stability",
                "Less stable; shorter storage",
                "**Heat stable**; withstands autoclaving"
            ],
            [
                "Metabolism",
                "Hydrolyzed by **plasma cholinesterase**",
                "Biotransformed in **liver** (microsomal oxidases)"
            ],
            ["Allergic reaction", "Common (**PABA** metabolite)", "Very rare"],
            ["Clinical use today", "Mostly topical (benzocaine)", "Preferred injectable agents"]
        ]
    },
    {
        "id": "comp_epinephrine_felypressin",
        "title": "Epinephrine vs Felypressin",
        "table": [
            ["Origin", "Natural catecholamine", "Synthetic **vasopressin (ADH)** analog"],
            [
                "Receptors / target",
                "`alpha` & `beta` (`beta` predominant)",
                "Direct vascular smooth muscle (**venous** > arteriolar)"
            ],
            [
                "Myocardial effect",
                "Positive inotropic & chronotropic; arrhythmogenic",
                "**None directly**"
            ],
            [
                "Hemostasis",
                "**Excellent** (arteriolar `alpha` constriction)",
                "**Poor** (venous action)"
            ],
            ["Pregnancy", "Caution (Box 9.3)", "**Contraindicated** (oxytocic)"],
            [
                "Max cardiac dose",
                "**`0.04 mg`** / appt (`2` of `1:100,000`)",
                "**`0.27 IU`** / appt (`4.5` of `0.03 IU/mL`)"
            ]
        ]
    },
    {
        "id": "comp_ianb_gg_va",
        "title": "Conventional IANB vs Gow-Gates vs Vazirani-Akinosi",
        "table": [
            [
                "Mouth position",
                "**Wide open**",
                "**Wide open** (+ 2–3 min post)",
                "**Closed (teeth in occlusion)**"
            ],
            [
                "Target area",
                "Medial ramus just above mandibular foramen",
                "**Lateral condylar neck** below lateral pterygoid",
                "Mid-pterygomandibular space (medial ramus)"
            ],
            ["Bone contact?", "**Yes**", "**Yes**", "**No** (arbitrary `25–30 mm`)"],
            [
                "Needle (`25G` long)",
                "`38–40 mm`",
                "`40 mm` (`~25 mm` depth)",
                "`38–40 mm` (`25–30 mm` depth)"
            ],
            ["Bevel direction", "Standard", "Standard", "**Away from ramus / toward midline**"],
            [
                "Nerves blocked",
                "IAN, lingual (+ separate long buccal)",
                "**Entire `V3`** (incl. mylohyoid, auriculotemporal, long buccal)",
                "IAN, lingual, mylohyoid (**NO long buccal**)"
            ],
            [
                "Height of injection",
                "**Lowest** (`6–10 mm` above molar plane)",
                "**Highest** (MP cusp max. 2nd molar)",
                "**Intermediate** (MGJ max. molars)"
            ],
            ["Onset", "`5–10 min`", "`5–7 min`", "Lip/tongue `40–90 sec`; surgery `<= 5 min`"],
            [
                "Unique advantage",
                "Standard, familiar",
                "Highest single-injection `V3` coverage; failed IANB",
                "**Trismus**; bifid IAN; lower aspiration"
            ]
        ]
    },
    {
        "id": "comp_infiltration_field_block",
        "title": "Infiltration vs Field Block vs Nerve Block",
        "table": [
            [
                "Site of deposition",
                "Small terminal nerve endings",
                "Larger terminal nerve branches",
                "Main nerve trunk (proximal to branch)"
            ],
            [
                "Extent",
                "Very small area (1–2 teeth / papilla)",
                "Circumscribed area above apices",
                "Large regional distribution"
            ],
            [
                "Example",
                "Interdental papilla injection",
                "Maxillary supraperiosteal/paraperiosteal",
                "PSA, IANB, infraorbital, nasopalatine"
            ]
        ]
    }
]

SPOTTER_HOTSPOTS = [
    {
        "id": "spot_la_oxidized_epinephrine",
        "title": "Pink to Brown Cartridge",
        "clue": "A cartridge of local anesthetic with vasoconstrictor whose solution has turned pink to brown.",
        "diagnosis": "Oxidized epinephrine.",
        "viva_pearl": "Discard immediately; sodium metabisulfite and the 1-2 mm nitrogen bubble are there to prevent oxidation (p186-p187, p192)."
    },
    {
        "id": "spot_la_psa_hematoma",
        "title": "Swelling after a Posterior Superior Alveolar Block",
        "clue": "Rapid swelling of the cheek after a PSA injection with a needle inserted too deep.",
        "diagnosis": "Hematoma from the pterygoid venous plexus.",
        "viva_pearl": "Pressure for 2-3 min if accessible and observe for at least 12 hours; avoid PSA in hemophilia (p198, p1127)."
    },
    {
        "id": "spot_la_vazirani_bevel",
        "title": "Vazirani-Akinosi Bevel Orientation",
        "clue": "Closed-mouth block, needle to 25-30 mm along the maxillary mucogingival junction.",
        "diagnosis": "Bevel faces away from the ramus, toward the midline.",
        "viva_pearl": "No bone contact; spares the long buccal nerve; useful in trismus (p210-p211)."
    },
    {
        "id": "spot_la_cutaneous_coli",
        "title": "Premolar Still Sensitive after a Good IANB",
        "clue": "Lower premolar remains sensitive although the lip is numb.",
        "diagnosis": "Accessory innervation by the cutaneous coli nerve (C2-C3).",
        "viva_pearl": "Supplies about 20% of lower premolars; other causes are a bifid IAN and deposition below the mandibular foramen (p206)."
    },
    {
        "id": "spot_la_rebound",
        "title": "Bleeding Hours after Surgery under Epinephrine",
        "clue": "Dry field during surgery, brisk bleeding at the wound a few hours later.",
        "diagnosis": "Rebound phenomenon of epinephrine.",
        "viva_pearl": "Alpha vasoconstriction fades and beta-2 vasodilatation predominates (p188)."
    }
]

EXAM_RUBRIC_CRITERIA = [
    {
        "section": "1. Definitions, Classification & Mechanism",
        "weight": "3 Marks",
        "criteria": "Verbatim definition of local anesthesia with page, ester versus amide, duration classes, specific receptor theory."
    },
    {
        "section": "2. Pharmacology & Doses",
        "weight": "3 Marks",
        "criteria": "Lignocaine properties, cartridge composition, epinephrine and felypressin, exact maximum doses in mg/kg and cartridges."
    },
    {
        "section": "3. Anatomy & Technique",
        "weight": "4 Marks",
        "criteria": "Landmark then significance for each block; needle gauge, depth, volume and steps in order."
    },
    {
        "section": "4. Complications & Management",
        "weight": "2 Marks",
        "criteria": "Cause, prevention and management for trismus, hematoma, paresthesia, facial nerve paralysis, needle breakage."
    },
    {
        "section": "5. Comparisons & Viva Pearls",
        "weight": "1 Mark",
        "criteria": "IANB versus Gow-Gates versus Vazirani-Akinosi; exact numbers."
    },
    {
        "section": "6. Must-Draw Labelled Schematics",
        "weight": "2 Marks",
        "criteria": "Action potential with channel blockade, pterygomandibular space, three-position sequence, injection heights."
    }
]


# --- Section 4: Exodontia and Minor Oral Surgical Procedures (content/exo_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.exo_extras import EXO_PRESETS, EXO_COMPARISONS
CLASSIFICATION_PRESETS.update(EXO_PRESETS)
COMPARISON_PAIRS.extend(EXO_COMPARISONS)



# --- Section 7: Maxillofacial Trauma (content/trauma_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import TRAUMA_PRESETS, TRAUMA_COMPARISONS
CLASSIFICATION_PRESETS.update(TRAUMA_PRESETS)
COMPARISON_PAIRS.extend(TRAUMA_COMPARISONS)


# --- Section 13: Orofacial Infections (content/inf_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.inf_extras import INF_PRESETS, INF_COMPARISONS
CLASSIFICATION_PRESETS.update(INF_PRESETS)
COMPARISON_PAIRS.extend(INF_COMPARISONS)


# --- Section 8: Preprosthetic Surgery (content/prepros_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prepros_extras import PREPROS_PRESETS, PREPROS_COMPARISONS
CLASSIFICATION_PRESETS.update(PREPROS_PRESETS)
COMPARISON_PAIRS.extend(PREPROS_COMPARISONS)


# --- Section 9: Cysts and Tumors (content/cyst_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cyst_extras import CYST_PRESETS, CYST_COMPARISONS
CLASSIFICATION_PRESETS.update(CYST_PRESETS)
COMPARISON_PAIRS.extend(CYST_COMPARISONS)


# --- Chapter 38: Benign Tumors (content/cyst_ch38_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cyst_ch38_extras import TUMOR_PRESETS, TUMOR_COMPARISONS
CLASSIFICATION_PRESETS.update(TUMOR_PRESETS)
COMPARISON_PAIRS.extend(TUMOR_COMPARISONS)


# --- Section 5: Temporomandibular Joint (content/tmj_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.tmj_extras import TMJ_PRESETS, TMJ_COMPARISONS
CLASSIFICATION_PRESETS.update(TMJ_PRESETS)
COMPARISON_PAIRS.extend(TMJ_COMPARISONS)

# --- Section 10: Salivary Gland Disorders (content/saliv_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.saliv_extras import SALIV_PRESETS, SALIV_COMPARISONS
CLASSIFICATION_PRESETS.update(SALIV_PRESETS)
COMPARISON_PAIRS.extend(SALIV_COMPARISONS)


# --- Section 11: Orofacial Clefts (content/cleft_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cleft_extras import CLEFT_PRESETS, CLEFT_COMPARISONS
CLASSIFICATION_PRESETS.update(CLEFT_PRESETS)
COMPARISON_PAIRS.extend(CLEFT_COMPARISONS)


# --- Section 12: Maxillary Sinus (content/sinus_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.sinus_extras import SINUS_PRESETS, SINUS_COMPARISONS
CLASSIFICATION_PRESETS.update(SINUS_PRESETS)
COMPARISON_PAIRS.extend(SINUS_COMPARISONS)

# --- Section 14: Facial Neuropathology (content/neuro_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.neuro_extras import NEURO_PRESETS, NEURO_COMPARISONS
CLASSIFICATION_PRESETS.update(NEURO_PRESETS)
COMPARISON_PAIRS.extend(NEURO_COMPARISONS)

# --- Section 15: Oral Malignancies (content/onc_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.onc_extras import ONC_PRESETS, ONC_COMPARISONS
CLASSIFICATION_PRESETS.update(ONC_PRESETS)
COMPARISON_PAIRS.extend(ONC_COMPARISONS)

# --- Section 16: Implantology (content/impl_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.impl_extras import IMPL_PRESETS, IMPL_COMPARISONS
CLASSIFICATION_PRESETS.update(IMPL_PRESETS)
COMPARISON_PAIRS.extend(IMPL_COMPARISONS)

# --- Section 17: Medical Emergencies (content/emerg_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.emerg_extras import EMERG_PRESETS, EMERG_COMPARISONS
CLASSIFICATION_PRESETS.update(EMERG_PRESETS)
COMPARISON_PAIRS.extend(EMERG_COMPARISONS)

# --- Section 1: Principles of Oral Surgery (content/prin_extras.py) ---
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_extras import PRIN_PRESETS, PRIN_COMPARISONS
CLASSIFICATION_PRESETS.update(PRIN_PRESETS)
COMPARISON_PAIRS.extend(PRIN_COMPARISONS)

# --- Section 3: General Anesthesia and Sedation (content/ga_extras.py) ---
from content.ga_extras import GA_PRESETS, GA_COMPARISONS
CLASSIFICATION_PRESETS.update(GA_PRESETS)
COMPARISON_PAIRS.extend(GA_COMPARISONS)

# --- Section 6: Orthognathic Surgery (content/orthog_extras.py) ---
from content.orthog_extras import ORTHOG_PRESETS, ORTHOG_COMPARISONS
CLASSIFICATION_PRESETS.update(ORTHOG_PRESETS)
COMPARISON_PAIRS.extend(ORTHOG_COMPARISONS)
