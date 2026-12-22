# -*- coding: utf-8 -*-
"""
Support data for Section 13 (Orofacial Infections): original inline SVG schematics,
flashcards, classification presets, comparison pairs and cheat-sheet rows.
Imported by diagrams_data.py, interactive_data.py and cheat_sheet.py.
No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _flow, _fc

INF_SCHEMATICS = {}
INF_FLASHCARDS = {}
INF_PRESETS = {}
INF_COMPARISONS = []
INF_CHEAT_KEY_POINTS = []
INF_CHEAT_SECTIONS = {}

_P = "inf_ch42_"


def _add(tid, flow_title, steps, cards, preset_title, types):
    """Register one topic: flow diagram, flashcards and a classification explorer."""
    INF_SCHEMATICS[tid] = _flow(flow_title, steps)
    INF_FLASHCARDS[tid] = _fc(cards)
    INF_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


# ================================================================ Chapter 42
_add(
    _P + "etiology_classification_pathways_abscess_cellulitis",
    "Odontogenic infection: sources, forms and course (OMS Reference p851-p855)",
    [
        ("Sources", "pulp disease, periodontal disease, infected cyst or odontome, root fragment, residual infection, pericoronal infection"),
        ("Pulp pathway", "decay, necrosis, anaerobic reservoir, egress into alveolar bone"),
        ("Abscess", "thick-walled pus cavity; staphylococci and anaerobes; coagulase; fluctuant, small"),
        ("Cellulitis", "diffuse, doughy; streptococci; streptokinase, hyaluronidase; no large pus"),
        ("Mylohyoid rule", "apices of 2nd and 3rd molars below: submandibular; premolars and 1st molar above: sublingual"),
        ("Chronic stage", "sinus with puckered scar; osteomyelitis; actinomycosis"),
    ],
    [
        ("Commonest source of orofacial infection?", "Odontogenic (OMS Reference [p851])."),
        ("Define an abscess.", "A circumscribed collection of pus in a pathological tissue space; a thick-walled cavity (OMS Reference [p852])."),
        ("Organism and enzymes of cellulitis?", "Streptococci: streptokinase, hyaluronidase, streptodornase (OMS Reference [p852])."),
        ("Which line decides the space involved?", "The mylohyoid line relative to the root apices (OMS Reference [p853])."),
        ("Pulp in periapical versus periodontal abscess?", "Necrotic and infected versus vital (OMS Reference [p854])."),
    ],
    "Odontogenic Infection Explorer",
    [
        ("Abscess", "Table 42.1", "Staphylococci | Anaerobic", "Fluctuant, small, localized, chronic phase, pus present (p852)."),
        ("Cellulitis", "Table 42.1", "Streptococci | Aerobic", "Doughy to indurated, diffuse borders, large, acute phase, no pus (p852)."),
        ("Periapical abscess", "Table 42.2", "Necrotic pulp", "Over the apex, mobility later, arises from pulp (p854)."),
        ("Periodontal abscess", "Table 42.2", "Vital pulp", "Over the gingival third, mobility early, arises from the pocket (p854)."),
    ],
)

_add(
    _P + "microbiology_and_antibiotic_therapy_of_odontogenic_infection",
    "Microbiology and antibiotic therapy (OMS Reference p855-p856, p863-p864)",
    [
        ("Aerobes", "viridans streptococci, about 80%: S. milleri, sanguis, salivarius, mutans"),
        ("Anaerobes", "peptococci; Porphyromonas, Prevotella; Fusobacterium is the most virulent"),
        ("Resistance", "25% to penicillin V; nearly 50% to cephalexin; Fusobacterium resistant to erythromycin"),
        ("No antibiotic", "healthy patient, well localized abscess: drainage and dental therapy"),
        ("Antibiotic needed", "acute onset, diffuse, compromised host, fascial space, severe pericoronitis, osteomyelitis"),
        ("Selection", "empirical then culture; Gram stain; bactericidal; narrowest spectrum; add metronidazole"),
    ],
    [
        ("Share of alpha-hemolytic streptococci among aerobes?", "About 80% (OMS Reference [p855])."),
        ("Two groups of Bacteroides?", "Oropharyngeal (Porphyromonas, Prevotella) and enteric (OMS Reference [p855])."),
        ("Most virulent genus?", "Fusobacterium, with S. milleri in deep neck and mediastinal spread (OMS Reference [p855])."),
        ("What supplements penicillin?", "Metronidazole, since beta-lactamase producing Bacteroides are insensitive (OMS Reference [p856])."),
        ("Avoid in immunocompromised patients?", "Macrolides and tetracyclines (OMS Reference [p864])."),
    ],
    "Odontogenic Microbiology Explorer",
    [
        ("Aerobes", "80%", "Viridans streptococci", "S. milleri, S. sanguis, S. salivarius, S. mutans (p855)."),
        ("Bacteroides", "Two groups", "Oropharyngeal | Enteric", "Porphyromonas and Prevotella are oral; B. fragilis group is enteric (p855)."),
        ("Fusobacterium", "Most virulent", "Penicillin sensitive", "Frequently resistant to erythromycin (p855)."),
        ("Antibiotic choice", "Empiric first", "Culture and sensitivity", "Bactericidal and narrow spectrum preferred (p863)."),
    ],
)

_add(
    _P + "spread_of_orofacial_infection_lymph_nodes_barriers",
    "Spread of orofacial infection (OMS Reference p857-p859)",
    [
        ("Routes", "direct continuity; lymphatics to nodes; bloodstream (emissary veins to cavernous sinus)"),
        ("Submandibular nodes", "all maxillary teeth and mandibular teeth except incisors"),
        ("Submental nodes", "mandibular incisors, tip of tongue, midline floor of mouth, chin"),
        ("Barriers", "alveolar bone first, periosteum (better in the mandible), then muscle and fascia"),
        ("Maxilla", "incisors and canines: labial sulcus; molars: buccal vestibule; palatal rare (long roots)"),
        ("Mandible", "incisors: labial sulcus or submental; third molar: buccal, masticator, parapharyngeal"),
    ],
    [
        ("Three routes of spread?", "Direct continuity, lymphatics, bloodstream (OMS Reference [p857])."),
        ("First local barrier?", "Alveolar bone (OMS Reference [p858])."),
        ("Which node group drains all maxillary teeth?", "Submandibular (OMS Reference [p857])."),
        ("What is focal osteomyelitis?", "Chronic periapical infection with a well demarcated corticated radiolucency (OMS Reference [p858])."),
        ("Why is palatal spread of a molar infection uncommon?", "The palatal roots are long (OMS Reference [p859])."),
    ],
    "Spread of Infection Explorer",
    [
        ("Routes", "Three", "Continuity | Lymph | Blood", "Cavernous sinus via emissary veins is rare (p857)."),
        ("General factors", "Host and bug", "Humoral | Cellular | Virulence", "Necrotizing fasciitis with beta-hemolytic streptococci spreads fast (p858)."),
        ("Barriers", "Three", "Bone | Periosteum | Muscle and fascia", "Periosteum is better developed in the mandible (p858)."),
        ("Muscle attachments", "Buccinator", "Mylohyoid", "Decide where the abscess points (p859)."),
    ],
)

_add(
    _P + "evaluation_of_patient_with_orofacial_infection_imaging",
    "Evaluation of the patient with orofacial infection (OMS Reference p859-p863)",
    [
        ("Immediate hospital", "toxic, CNS changes, airway compromise: aggressive medical and surgical treatment"),
        ("History", "onset, toothache, chills, hospitalization, trauma, recurrence, swelling rate, airway"),
        ("Examination", "vital signs; pulse up 10 per degree; trismus; uvula deviation; ducts; eye signs"),
        ("Signs", "rubor, tumor, calor, dolor, functio laesa; fever 97.7-99.5 F normal"),
        ("Imaging", "periapical, OPG, lateral oblique mandible, AP and lateral neck; CT is the gold standard"),
        ("CT in masticator space", "no pus: no drainage; osteomyelitis: subperiosteal; multiple spaces; pus: intraoral"),
    ],
    [
        ("Triad for immediate hospitalization?", "Toxic, CNS changes, airway compromise (OMS Reference [p859])."),
        ("Pulse rise per degree of fever?", "10 beats per minute (OMS Reference [p860])."),
        ("Acute lymph node feel?", "Soft, tender, enlarged with edema; chronic nodes are firm and nontender (OMS Reference [p860-p861])."),
        ("Gold standard imaging?", "CT (OMS Reference [p861])."),
        ("Normal submandibular node size on CT?", "Not more than 1.5 cm, homogeneous and nonenhancing (OMS Reference [p862])."),
    ],
    "Infection Evaluation Explorer",
    [
        ("Toxicity", "Signs", "Pallor | Rapid pulse | Diaphoresis", "Fever, shivering, lethargy (p861)."),
        ("CNS changes", "Meningeal", "Headache | Stiff neck | Vomiting", "Decreased consciousness; eyelid edema (p861)."),
        ("Radiographs", "Four", "IOPA | OPG | Lateral oblique | AP and lateral neck", "Neck film for retropharyngeal infection (p861)."),
        ("CT findings", "Abscess", "Hypodense | Enhancing wall", "Also gas, fluid, myositis and fasciitis (p861)."),
    ],
)

_add(
    _P + "principles_of_management_incision_drainage_hiltons_method",
    "Management of acute extensive infection (OMS Reference p856-p866)",
    [
        ("Three pillars", "hospitalize; aggressive medical treatment; aggressive surgery with airway"),
        ("Hilton's method", "ethyl chloride; stab at fluctuation; sinus forceps; open parallel to vital structures; drain 24 hours"),
        ("Admission", "fever over 101 F, dehydration, airway threat, deep space, GA, systemic disease"),
        ("Airway", "trismus under 30 mm: difficult intubation; SpO2 under 96%; awake fiberoptic; needle decompression"),
        ("Incisions", "dependent, in skin creases, not through thin shiny skin; avoid frena; remove the cause"),
        ("Postoperative", "swelling falls by 48-72 hours; discharge afebrile 24 hours with drains out"),
    ],
    [
        ("Aims of incision and drainage?", "Remove toxic pus, decompress edema, improve perfusion, increase oxygenation (OMS Reference [p856])."),
        ("Anesthesia for Hilton's method?", "Topical ethyl chloride spray (OMS Reference [p856])."),
        ("How long is a drain left?", "At least 24 hours; usually 2-7 days in infected wounds (OMS Reference [p857])."),
        ("Trismus cut-off for difficult intubation?", "Below 30 mm (OMS Reference [p864])."),
        ("Fluid need in fever?", "Plus 300 mL per degree per day; calories plus 5-8% per degree (OMS Reference [p866])."),
    ],
    "Infection Management Explorer",
    [
        ("Hilton's method", "Steps", "Stab | Forceps | Drain", "Does not damage nearby vessels or nerves (p856-p857)."),
        ("Airway", "Seven options", "Tracheotomy | Fiberoptic | Jet ventilation", "Secure the airway first (p864)."),
        ("Needle decompression", "Before intubation", "14-18 gauge", "For pterygomandibular, peritonsillar, lateral pharyngeal (p865)."),
        ("Review", "Early | Late", "48-72 hours", "Malaise is the earliest sign of recovery (p866)."),
    ],
)

_add(
    _P + "fascial_spaces_cervical_fascia_classification",
    "Fascial spaces and cervical fascia (OMS Reference p867-p869)",
    [
        ("Cervical fascia", "superficial; deep: superficial, pretracheal, prevertebral layers"),
        ("Space 3", "pretracheal: mediastinitis, empyema, pericardial effusion"),
        ("Space 3A", "viscera-vascular, Lincoln's Highway: carotid sheath"),
        ("Space 4", "danger space: alar to prevertebral fascia, skull base to diaphragm"),
        ("Primary spaces", "maxillary: canine, buccal, infratemporal; mandibular: submental, buccal, submandibular, sublingual"),
        ("Secondary spaces", "masseteric, pterygomandibular, temporal, lateral pharyngeal, retropharyngeal, prevertebral, parotid"),
    ],
    [
        ("Who defined fascial spaces?", "Shapiro: potential spaces between layers of fascia (OMS Reference [p867])."),
        ("Layers of deep cervical fascia?", "Superficial, pretracheal, prevertebral (OMS Reference [p867])."),
        ("Danger space limits?", "Between alar and prevertebral fascia, skull base to the diaphragm (OMS Reference [p868])."),
        ("Level of spread from retropharyngeal to danger space?", "C6 to T4 (OMS Reference [p868])."),
        ("Space of Burns?", "The suprasternal space (OMS Reference [p868])."),
    ],
    "Fascial Space Explorer",
    [
        ("Grodinsky and Holyoke", "1938", "Spaces 1, 2, 3, 3A, 4", "Potential spaces of the neck (p867-p868)."),
        ("Danger space", "Space 4", "Alar | Prevertebral", "Direct route to the posterior mediastinum (p868)."),
        ("Primary spaces", "Direct", "Maxillary | Mandibular", "Odontogenic infection arrives directly (p869)."),
        ("Clinical groups", "Four", "Face | Suprahyoid | Infrahyoid | Total neck", "Classification by clinical significance (p869)."),
    ],
)

_add(
    _P + "primary_maxillary_spaces_lip_canine_palatal_buccal_infratemporal",
    "Maxillary spaces (OMS Reference p869-p876)",
    [
        ("Upper lip", "vestibular abscess; valveless veins to the cavernous sinus; Melkersson-Rosenthal in the differential"),
        ("Canine space", "canine, premolar, mesiobuccal root of first molar; nasolabial fold lost; drain above caninus"),
        ("Palatal abscess", "palatal roots or lateral incisor; AP incision to bone; greater palatine nerve and vessels"),
        ("Buccal space", "between buccinator and masseter; gum boil or cheek swelling; horizontal mucosal incision"),
        ("Infratemporal", "trismus, temporalis bulge, proptosis; intraoral opposite second and third molars or temporal incision"),
        ("Serious spread", "pterygoid plexus and emissary veins to the cavernous sinus"),
    ],
    [
        ("Why does an upper lip infection reach the cavernous sinus?", "Superior labial, anterior facial and ophthalmic veins have no valves (OMS Reference [p869])."),
        ("Sign of canine fossa abscess?", "Obliterated nasolabial fold and lower eyelid edema (OMS Reference [p870])."),
        ("Buccal space contents?", "Buccal pad of fat, Stenson's duct, facial artery and vein (OMS Reference [p872])."),
        ("Another name for the infratemporal space?", "Retrozygomatic space (Sicher) (OMS Reference [p872])."),
        ("If trismus persists after infratemporal infection?", "Temporalis myotomy or excision of the coronoid process (OMS Reference [p876])."),
    ],
    "Maxillary Space Explorer",
    [
        ("Canine space", "Infraorbital", "Nasolabial fold | Eyelid", "Mosquito forceps above caninus (p870)."),
        ("Palatal", "Circumscribed", "AP incision", "Avoid greater palatine vessels (p871)."),
        ("Buccal", "Buccinator and masseter", "Gum boil | Cheek", "Differential: Haemophilus cellulitis, erysipelas, Crohn's (p872)."),
        ("Infratemporal", "Retrozygomatic", "Trismus | Proptosis", "Pterygoid plexus; E of Vesalius (p872-p876)."),
    ],
)

_add(
    _P + "primary_mandibular_spaces_submental_submandibular_sublingual",
    "Mandibular spaces (OMS Reference p876-p881)",
    [
        ("Submental", "six anterior teeth; taut board-like skin; transverse incision below the symphysis"),
        ("Submandibular", "between digastric bellies; molars; incision 1.5-2 cm, 2 cm below the border"),
        ("Sublingual", "V-shaped trough; apices above mylohyoid; tongue raised; incision lateral to the plica"),
        ("Midline", "submandibular and sublingual infection cross the midline"),
        ("Communication", "submandibular and sublingual around the posterior mylohyoid"),
        ("Differential", "secondary deposits, lymphoma, TB lymphadenitis"),
    ],
    [
        ("Contents of the submental space?", "Submental nodes and anterior jugular veins (OMS Reference [p876])."),
        ("Where is the submandibular incision?", "1.5-2 cm long, 2 cm below the lower mandibular border in a skin crease (OMS Reference [p878])."),
        ("Sublingual intraoral incision?", "Close to the lingual plate, lateral to the sublingual plica (OMS Reference [p880])."),
        ("What lies medial to the plica?", "Wharton's duct, sublingual vessels and the lingual nerve (OMS Reference [p880])."),
        ("Which muscle separates sublingual and submental spaces?", "Mylohyoid, a complete diaphragm (OMS Reference [p880])."),
    ],
    "Mandibular Space Explorer",
    [
        ("Submental", "Anterior teeth", "Taut skin", "Drain through a transverse incision below the symphysis (p877)."),
        ("Submandibular", "Molars", "Below mylohyoid", "Extraoral drainage lingual to the mandible below the mylohyoid (p878)."),
        ("Sublingual", "Premolars", "Above mylohyoid", "Floor of mouth raised; airway risk (p880)."),
        ("Spread", "Midline", "Parapharyngeal", "Tunnel under the superior constrictor (p880)."),
    ],
)

_add(
    _P + "secondary_spaces_temporal_parotid_masticatory_submasseteric",
    "Secondary spaces (OMS Reference p882-p886)",
    [
        ("Temporal", "superficial and deep pouches; incision above the hairline at 45 degrees to the arch"),
        ("Parotid", "blood-borne or via Stenson's duct; tight fascia; retromandibular incision"),
        ("Masticatory", "pterygomandibular, submasseteric, superficial and deep temporal; ramus divides lateral and medial"),
        ("Submasseteric", "third molar; angle tenderness; trismus; no fluctuation"),
        ("Bone effect", "low-grade osteomyelitis with sequestrum of the lateral cortical plate"),
        ("Drainage", "intraoral vertical incision anterior ramus; extraoral behind the angle by Hilton's method"),
    ],
    [
        ("Temporal pouches?", "Superficial (temporal fascia to temporalis) and deep (deep to temporalis) (OMS Reference [p882])."),
        ("Why is parotid involvement rare?", "The gland is tightly bound to the parotid fascia (OMS Reference [p882])."),
        ("Parotid drainage?", "Retromandibular external incision (OMS Reference [p884])."),
        ("Source of submasseteric abscess?", "Lower third molar pericoronitis or distal subperiosteal periapical spread (OMS Reference [p885])."),
        ("Late bone change?", "Low-grade osteomyelitis with sequestrum (OMS Reference [p886])."),
    ],
    "Secondary Space Explorer",
    [
        ("Temporal", "Two pouches", "Superficial | Deep", "Pain and trismus (p882)."),
        ("Parotid", "Fascia bound", "Ear lobe lifted", "Pus from Stenson's duct (p884)."),
        ("Masticatory", "Four spaces", "Lateral | Medial", "Divided by the ramus (p884)."),
        ("Submasseteric", "Masseter", "Trismus", "Cannot elicit fluctuation (p885)."),
    ],
)

_add(
    _P + "pterygomandibular_lateral_pharyngeal_retropharyngeal_peritonsillar",
    "Pterygomandibular and parapharyngeal spaces (OMS Reference p886-p890)",
    [
        ("Pterygomandibular", "third molar pericoronitis, IANB needle; extreme trismus; vertical 1.5 cm intraoral incision"),
        ("Lateral pharyngeal", "cone, styloid divides; carotid sheath behind; extraoral along sternocleidomastoid or 3-5 cm above hyoid"),
        ("Compartments", "anterior: trismus, tonsil shifted; posterior: septicemia, little trismus"),
        ("Retropharyngeal", "midline; continuous to T6; suprahyoid and infrahyoid drainage"),
        ("Peritonsillar", "quinsy: hot potato voice, uvula pushed; guarded knife at the soft palate"),
        ("Table 42.4", "trismus: extreme, moderate, some; external swelling: little, none, none"),
    ],
    [
        ("Hallmark of pterygomandibular infection?", "Extreme trismus with little external swelling (OMS Reference [p886-p887])."),
        ("Lateral pharyngeal space shape?", "Cone with base at the skull base and apex at the greater horn of the hyoid, divided by the styloid process (OMS Reference [p887])."),
        ("Lincoln's highway of the neck?", "Spread down the carotid sheath towards the mediastinum, named by Mosher (OMS Reference [p889])."),
        ("Retropharyngeal continuation?", "Retroesophageal space to the sixth thoracic vertebra (OMS Reference [p889])."),
        ("Quinsy voice?", "Muffled hot potato in mouth (OMS Reference [p890])."),
    ],
    "Pharyngeal Space Explorer",
    [
        ("Pterygomandibular", "Extreme trismus", "Little external swelling", "Intraoral drainage at the anterior ramus (p886-p887)."),
        ("Lateral pharyngeal", "Moderate trismus", "No external swelling", "Carotid sheath relation; upward to skull base (p887-p889)."),
        ("Retropharyngeal", "Midline", "To T6", "Unilateral cervical adenitis (p889-p890)."),
        ("Peritonsillar", "Some trismus", "Quinsy", "Ruptures through the anterior pillar in 3-5 days (p890)."),
    ],
)

_add(
    _P + "pericoronitis_pericoronal_abscess",
    "Pericoronitis (OMS Reference p890-p891)",
    [
        ("Definition", "inflammation of the soft tissue covering the crown of a partially erupted or unerupted tooth"),
        ("Etiology", "impacted or malpositioned, mostly mandibular third molars; trauma from opposing cusps"),
        ("Stages", "acute, subacute, chronic; suppurative or ulcerative (Vincent's)"),
        ("Acute signs", "red tender pad, pus, fetor, cusp indentations, trismus, tender nodes, fever"),
        ("Bilateral", "infectious mononucleosis or Vincent's infection"),
        ("Spread", "vestibular abscess, buccal, submandibular, pterygomandibular, submasseteric spaces"),
    ],
    [
        ("Define pericoronitis.", "Inflammation of the soft tissue covering the crown of partially erupted or unerupted teeth (OMS Reference [p890])."),
        ("Commonest etiology?", "Trauma to the gingiva by opposing cusps with bacterial invasion (OMS Reference [p891])."),
        ("Classical ulcerative pericoronitis is due to?", "Vincent's infection (OMS Reference [p891])."),
        ("Stages?", "Acute, subacute, chronic (OMS Reference [p891])."),
    ],
    "Pericoronitis Explorer",
    [
        ("Acute", "Pyrexia", "Trismus | Pus | Fetor", "Tender submandibular nodes (p891)."),
        ("Subacute", "Dull pain", "Gum pad | Pus", "Difficulty in oral opening (p891)."),
        ("Chronic", "Recurrent", "Asymptomatic | Bad taste", "Acute exacerbations (p891)."),
        ("Spread", "Spaces", "Buccal | Submandibular | Pterygomandibular", "Rarely through skin behind depressor anguli oris (p891)."),
    ],
)

_add(
    _P + "ludwigs_angina_definition_etiology_microbiology_clinical_features",
    "Ludwig's angina: definition to fate (OMS Reference p891-p895)",
    [
        ("Definition", "bilateral submandibular, sublingual and submental brawny cellulitis; toxic; rarely fluctuant"),
        ("History", "von Ludwig 1836; term by Camerer 1837; angere means to choke; three Fs"),
        ("Etiology", "odontogenic about 90%: mandibular second and third molars; needle, fracture, sialadenitis, cancer"),
        ("Pathology", "hyaluronidase and fibrinolysins; streptococci; later anaerobic"),
        ("Features", "board-like swelling to clavicles, raised tongue, drooling, stridor; death in 10-24 hours"),
        ("Fate", "asphyxia, septic shock, mediastinitis; mortality 75% down to 4%"),
    ],
    [
        ("Define Ludwig's angina.", "Massive brawny cellulitis of the submandibular, sublingual and submental spaces bilaterally (OMS Reference [p891])."),
        ("Who coined the name?", "Camerer, 1837, after von Ludwig's description of 1836 (OMS Reference [p891])."),
        ("Alarming sign of glottic edema?", "Stridor (OMS Reference [p893])."),
        ("Three Fs?", "To be feared, rarely fluctuant, often fatal (OMS Reference [p891])."),
        ("Mortality now versus before?", "About 4% from almost 75% (OMS Reference [p895])."),
    ],
    "Ludwig's Angina Explorer",
    [
        ("Spaces", "Bilateral", "Submandibular | Sublingual | Submental", "Only this pattern is classical (p891)."),
        ("Etiology", "Odontogenic 90%", "Mandibular molars", "Apices below the mylohyoid (p892)."),
        ("Pathology", "Cellulitis", "Hyaluronidase | Fibrinolysin", "Streptococci always associated (p892)."),
        ("Spread", "Four routes", "Epiglottis | Parapharyngeal | Mediastinum | Cavernous sinus", "Along the sublingual artery to the laryngeal inlet (p894)."),
    ],
)

_add(
    _P + "ludwigs_angina_principles_of_treatment_airway_drainage_antibiotics",
    "Ludwig's angina: treatment (OMS Reference p895-p898)",
    [
        ("Five principles", "early diagnosis; airway; prolonged antibiotics; extract; decompress"),
        ("Airway", "awake fiberoptic nasoendotracheal; no blind intubation; cricothyroidotomy over tracheostomy"),
        ("Anesthesia", "2% lidocaine with adrenaline infiltration; avoid sedatives"),
        ("Decompression", "bilateral submandibular and submental incisions; divide deep fascia and mylohyoid; through-and-through drain"),
        ("Antibiotics", "penicillin G 2-4 million units IV; metronidazole 400 mg; clindamycin 300-600 mg; gentamicin 80 mg"),
        ("Protocol", "airway and risk review; hydration; irrigation with bacitracin in H2O2 and saline"),
    ],
    [
        ("Five components of treatment?", "Early diagnosis, airway, intense antibiotics, extraction, drainage (OMS Reference [p895])."),
        ("Why avoid emergency tracheostomy?", "Lost landmarks, spread of infection, pneumonia, tracheal stenosis in 25-50% (OMS Reference [p896])."),
        ("Anesthesia for the incisions?", "2% lidocaine with adrenaline infiltration (OMS Reference [p896])."),
        ("Key to successful surgery?", "Bilateral and complete decompression (OMS Reference [p897])."),
        ("First line antibiotic?", "Aqueous penicillin G 2-4 million units IV 4-6 hourly (OMS Reference [p897])."),
    ],
    "Ludwig's Angina Treatment Explorer",
    [
        ("Airway", "Awake", "Fiberoptic | Nasoendotracheal", "Cricothyroidotomy preferred over tracheostomy (p895-p896)."),
        ("Decompression", "Surgical", "Submandibular | Submental", "Divide the mylohyoid (p897)."),
        ("Antibiotics", "Combination", "Penicillin + metronidazole or gentamicin", "Change after 48-72 hours without response (p897)."),
        ("Support", "Hydration", "Cold gauze", "Hydrotherapy, Steward Mead 1939 (p898)."),
    ],
)

_add(
    _P + "complications_carotid_sheath_brain_abscess_meningitis_mediastinitis_cavernous_sinus",
    "Life-threatening complications (OMS Reference p898-p903)",
    [
        ("Carotid sheath", "herald bleeds; IX, X, XII palsies; Horner's; vascular control before dissection"),
        ("Brain abscess", "headache; IV chloramphenicol, steroids, mannitol; drainage"),
        ("Meningitis", "commonest neurological; Kernig and Brudzinski; chloramphenicol plus penicillin G"),
        ("Mediastinitis", "40% mortality; DNM; male to female 5:1; hyperbaric oxygen"),
        ("Cavernous sinus", "external route fast, internal pterygoid route slow; no valves"),
        ("Cavernous treatment", "chloramphenicol 1 g 6 hourly; heparin; mannitol; neurosurgical consult"),
    ],
    [
        ("Most ominous carotid sheath sign?", "Herald bleeds from the nose or pharynx (OMS Reference [p899])."),
        ("Commonest neurological complication?", "Meningitis (OMS Reference [p899])."),
        ("Mortality of mediastinitis in the antibiotic era?", "About 40% (OMS Reference [p899])."),
        ("Two venous routes to the cavernous sinus?", "External via facial and angular veins; internal via the pterygoid plexus (OMS Reference [p901])."),
        ("Heparin dose?", "20,000 units in 1,500 mL of 5% dextrose (OMS Reference [p903])."),
    ],
    "Infection Complication Explorer",
    [
        ("Carotid sheath", "Herald bleeds", "IX | X | XII | Horner", "Control the carotid first (p898-p899)."),
        ("Meningitis", "Kernig", "Brudzinski", "Cloudy CSF, high protein, low glucose (p899)."),
        ("Mediastinitis", "40%", "DNM", "Widened mediastinum and gas on films (p899-p900)."),
        ("Cavernous sinus", "Two routes", "External | Internal", "Valveless facial veins (p901-p902)."),
    ],
)

INF_COMPARISONS.extend([
    {
        "id": "comp_cellulitis_vs_abscess",
        "title": "Cellulitis versus Abscess (Table 42.1)",
        "table": [
            ["Palpation", "Doughy to indurated", "Fluctuant"],
            ["Pus", "No", "Yes"],
            ["Bacteria", "Aerobic (streptococci)", "Anaerobic or mixed (staphylococci)"],
            ["Seriousness", "Greater", "Less"],
        ],
    },
    {
        "id": "comp_periapical_vs_periodontal_abscess",
        "title": "Acute Periapical versus Acute Periodontal Abscess (Table 42.2)",
        "table": [
            ["Pulp", "Necrotic and infected", "Vital"],
            ["Swelling", "Usually over the apex", "Gingival third of the alveolar process"],
            ["Mobility", "Later stages", "Early stage"],
            ["Origin", "Arises from pulp", "Arises from the periodontal pocket"],
        ],
    },
    {
        "id": "comp_pterygomandibular_vs_lateral_pharyngeal_vs_peritonsillar",
        "title": "Pterygomandibular versus Lateral Pharyngeal versus Peritonsillar Space (Table 42.4)",
        "table": [
            ["Limitation of opening", "Extreme (pterygomandibular)", "Moderate (lateral pharyngeal)"],
            ["External swelling", "Little", "None"],
            ["Anatomy", "Between mandible and medial pterygoid", "Between medial pterygoid and superior constrictor"],
        ],
    },
    {
        "id": "comp_external_vs_internal_cavernous_route",
        "title": "External versus Internal Route to the Cavernous Sinus",
        "table": [
            ["Veins", "Facial, angular, nasofrontal to superior ophthalmic", "Pterygoid plexus to inferior ophthalmic"],
            ["Course", "Very rapid, fulminating", "Slower, small twisting passages"],
        ],
    },
])

INF_CHEAT_KEY_POINTS.extend([
    "Orofacial infections (Ch 42): second and third molar apices lie below the mylohyoid line (submandibular), premolars and first molars above it (sublingual); Hilton's method; drain 24 hours to 2-7 days; admission if fever over 101 F; trismus under 30 mm means difficult intubation; Ludwig's angina is bilateral submandibular, sublingual and submental (OMS Reference, p851-p903).",
])

INF_CHEAT_SECTIONS["ch42"] = {
    "title": "Orofacial and Neck Infections (Ch 42): Numbers and Rules",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Aerobes in odontogenic infection | Viridans streptococci, about **80%** of aerobes `[p855]` |
| Bacteroides resistance | **25%** to penicillin V, nearly **50%** to cephalexin `[p855]` |
| Pulse rise with fever | **10 beats/minute** per degree `[p860]` |
| Normal oral temperature | **97.7 to 99.5 degrees F** `[p860]` |
| Submandibular node size on CT | Not more than **1.5 cm** `[p862]` |
| Hospital admission | Fever over **101 degrees F**, dehydration, impending airway compromise, deep cervical or masticator space, GA, systemic disease `[p864]` |
| Difficult intubation | Interincisal opening below **30 mm**; SpO2 below **96%** on room air `[p864]` |
| Needle for USG decompression | **14 to 18 gauge** cannula `[p865]` |
| Fever fluid and calories | **300 mL** per degree per day; **5 to 8%** per degree; IV **100 mL/hour** `[p866]` |
| Drain duration | At least **24 hours**; infected wounds **2 to 7 days** `[p857]` |
| Submandibular incision | **1.5-2 cm**, **2 cm** below the mandibular border `[p878]` |
| Infratemporal fever | Up to **104 degrees F** `[p874]` |
| Ludwig's angina | von Ludwig **1836**; Camerer **1837**; odontogenic about **90%**; death in **10-24 hours**; mortality **75% to 4%** `[p891-p895]` |
| Tracheal stenosis after tracheostomy | **25-50%** `[p896]` |
| Penicillin G | **2-4 million units** IV 4-6 hourly; metronidazole **400 mg** 8 hourly; clindamycin **300-600 mg** IV 8 hourly; gentamicin **80 mg** IM BD `[p897]` |
| Mediastinitis | Mortality **40%**; male to female **5:1**; third to fifth decade `[p899-p900]` |
| Cavernous sinus treatment | Chloramphenicol **1 g** 6 hourly; heparin **20,000 units** in **1,500 mL** 5% dextrose `[p903]` |""",
}


# ================================================================ Chapter 43
_Q = "inf_ch43_"

_add(
    _Q + "osteomyelitis_definition_predisposing_pathogenesis_microbiology",
    "Osteomyelitis of the jaws: definition to microbiology (OMS Reference p904-p907)",
    [
        ("Definition", "inflammation beginning in the medullary cavity and haversian systems, extending to the periosteum; Nelaton 1834"),
        ("Predisposing", "host resistance, vascular perfusion, virulence; diabetes, leukemia, irradiation, Paget's"),
        ("Etiology", "odontogenic; trauma is second; periostitis, nodes, peritonsillar abscess; hematogenous"),
        ("Mandible", "myeloid cavity; inferior alveolar artery plus periosteal supply; maxilla spared"),
        ("Pathogenesis", "pus, raised pressure, ischemia, sequestrum; involucrum; cloacae"),
        ("Microbiology", "streptococci, Peptostreptococci, Fusobacteria, Bacteroides; polymicrobial"),
    ],
    [
        ("Who coined osteomyelitis?", "Nelaton, 1834 (OMS Reference [p904])."),
        ("Which craniofacial bones have a myeloid compartment?", "The mandible and the calvarium (OMS Reference [p905])."),
        ("Why is the maxilla spared?", "Extensive collateral supply, porous bone, thin cortical plates and abundant medullary spaces (OMS Reference [p906])."),
        ("What is a cloaca?", "A channel through the involucrum through which pus escapes (OMS Reference [p906])."),
        ("Second leading cause of jaw osteomyelitis?", "Trauma: compound fracture and iatrogenic surgery (OMS Reference [p905])."),
    ],
    "Osteomyelitis Pathogenesis Explorer",
    [
        ("Predisposing", "Three", "Host | Vascular | Virulence", "Hudson 1993 adds noncompliance and inaccessibility (p904)."),
        ("Blood supply", "Mandible", "Inferior alveolar | Periosteal", "Coronoid from temporalis vessels (p905-p906)."),
        ("Sequestrum", "Dead bone", "Involucrum | Cloacae", "Pus travels haversian canals under the periosteum (p906)."),
        ("Microbes", "Polymicrobial", "Streptococci | Anaerobes", "S. aureus not primary in tooth-bearing bone (p906)."),
    ],
)

_add(
    _Q + "classification_and_staging_of_osteomyelitis",
    "Classification and staging of osteomyelitis (OMS Reference p907-p908)",
    [
        ("Clinical course", "acute and chronic; 1 month limit"),
        ("Vibhagool", "hematogenous; contiguous focus; with or without peripheral vascular disease"),
        ("Suppurative", "acute, chronic primary and secondary, infantile"),
        ("Nonsuppurative", "chronic sclerosing, Garre's, actinomycotic, radiation, tuberculosis, syphilis"),
        ("Cierny stages", "I medullary; II superficial; III localized; IV diffuse"),
        ("Host", "A normal; B systemic Bs or local Bl; C treatment worse than disease"),
    ],
    [
        ("Time limit between acute and chronic OML?", "1 month (OMS Reference [p907])."),
        ("Stage I of the Cierny system?", "Medullary OML without cortical involvement, usually hematogenous (OMS Reference [p908])."),
        ("Host class C?", "Treatment is worse than the disease (OMS Reference [p908])."),
        ("CROML?", "Chronic refractory osteomyelitis (OMS Reference [p907])."),
    ],
    "Osteomyelitis Classification Explorer",
    [
        ("Hudson acute", "Three", "Contiguous | Progressive | Hematogenous", "Table 43.2 (p907)."),
        ("Hudson chronic", "Four", "Recurrent multifocal | Garre's | Suppurative | Diffuse sclerosing", "Table 43.2 (p907)."),
        ("Anatomic stages", "I to IV", "Medullary | Superficial | Localized | Diffuse", "Table 43.4 (p908)."),
        ("Host types", "A B C", "Bs | Bl", "Systemic and local compromise (p908)."),
    ],
)

_add(
    _Q + "acute_pyogenic_osteomyelitis_etiology_clinical_features",
    "Acute pyogenic osteomyelitis (OMS Reference p907-p909)",
    [
        ("Organisms", "S. aureus, S. pyogenes, Vincent's spirochetes, E. coli"),
        ("Causes", "odontogenic, trauma, peritonsillar abscess, furuncle, hematogenous, odontoma, fracture"),
        ("Early signs", "high fever; deep boring pain; lower lip paresthesia; loose tender teeth; trismus"),
        ("Children", "fulminating; necrotic tooth buds act as foreign bodies"),
        ("Established", "sinuses, fetid odor, lymphadenopathy, dehydration, acidosis, toxemia"),
        ("Laboratory", "leukocytosis, raised ESR, anemia, albuminuria; no early radiographic change"),
    ],
    [
        ("Sign that separates OML from alveolar abscess?", "Intermittent paresthesia or anesthesia of the lower lip (OMS Reference [p908])."),
        ("Why does paresthesia occur?", "Thrombosis of vasa nervorum and edema pressure in the inferior alveolar canal (OMS Reference [p908])."),
        ("Rare jaw site?", "The condyle (OMS Reference [p908])."),
        ("Radiographs in early OML?", "Changes absent initially (OMS Reference [p909])."),
    ],
    "Acute Osteomyelitis Explorer",
    [
        ("Early", "Constitutional", "Fever | Pain | Paresthesia", "Teeth tender and loose, trismus (p908)."),
        ("Established", "Sinuses", "Intraoral | Extraoral", "Fetid odor, lymphadenopathy (p909)."),
        ("Children", "Fulminating", "Tooth buds", "Necrotic buds prolong disease (p908)."),
        ("Labs", "Moderate", "WBC | ESR | Anemia | Albuminuria", "Cultures and CBC regularly (p909)."),
    ],
)

_add(
    _Q + "chronic_osteomyelitis_radiographic_findings_and_imaging",
    "Chronic osteomyelitis and imaging (OMS Reference p909-p913)",
    [
        ("Chronic features", "minimal pain, nonhealing wounds, fistulae, wooden bone, enlargement, fracture"),
        ("Timing", "changes at 3 weeks; 30-60% mineral loss; 4-8 days minimum"),
        ("Early", "mottled: widened marrow spaces and Volkmann's canals"),
        ("Established", "moth-eaten; sequestrum dense; involucrum onion skin"),
        ("Worth 1969", "scattered destruction; sequestra with involucrum; stippled densifications"),
        ("Advanced imaging", "CT cortex; Tc-99m poor; PET positive from day 3"),
    ],
    [
        ("When do radiographic changes appear?", "About 3 weeks; 30-60% of mineral must be lost (OMS Reference [p909-p910])."),
        ("Moth-eaten appearance?", "Irregular radiolucent zones from granulation between living and dead bone (OMS Reference [p911])."),
        ("Involucrum sign?", "Laminated onion skin, fingerprint or orange-peel; marked in children, absent in adults (OMS Reference [p911])."),
        ("Earliest imaging?", "PET, within 3 days (OMS Reference [p913])."),
    ],
    "Osteomyelitis Radiology Explorer",
    [
        ("Mottled", "Early", "Marrow spaces | Volkmann's canals", "Widened and enlarged (p910)."),
        ("Moth-eaten", "Established", "Granulation tissue", "Irregular radiolucent zones (p911)."),
        ("Sequestrum", "Dense", "Calcified", "Separated by peripheral resorption (p911)."),
        ("PET", "Day 3", "Glucose | Ammonia | Fluoride", "Negative scan supports stopping antibiotics (p913)."),
    ],
)

_add(
    _Q + "diagnosis_conservative_management_antibiotic_regimens_complications",
    "Management of osteomyelitis: conservative (OMS Reference p913-p915)",
    [
        ("Principles", "early diagnosis, culture, antibiotics, pain control, surgery, reconstruction"),
        ("Marx steps", "disrupt, debride, culture, drain, empiric antibiotics, stabilize, adjuncts, reconstruct"),
        ("First choice", "aqueous penicillin 2 million units IV 4-hourly or oxacillin 1 g; then oral 2-4 weeks"),
        ("Allergy", "clindamycin 300-600 mg; cefazolin or cephalexin; erythromycin"),
        ("Why not first", "clindamycin bacteriostatic and colitis; cephalosporins resistance; erythromycin resistance"),
        ("Complications", "carcinoma 0.2-1.5%; discontinuity defects; diffuse sclerosis"),
    ],
    [
        ("Empiric antibiotic of choice?", "Penicillin (OMS Reference [p914])."),
        ("When to switch to oral therapy?", "After 48-72 hours without symptoms (OMS Reference [p914])."),
        ("Why is clindamycin not first choice?", "It is bacteriostatic and causes pseudomembranous colitis (OMS Reference [p914])."),
        ("Malignant change rate?", "0.2-1.5% squamous cell carcinoma (OMS Reference [p914])."),
    ],
    "Osteomyelitis Antibiotic Explorer",
    [
        ("Regimen I", "First choice", "Penicillin | Oxacillin", "2-4 weeks oral dicloxacillin and penicillin V (p914)."),
        ("Regimen II", "Culture", "Penicillinase-resistant", "Oxacillin, cloxacillin, dicloxacillin, flucloxacillin (p914)."),
        ("Allergy", "Order", "Clindamycin | Cephalosporin | Erythromycin", "Preference sequence (p914)."),
        ("Specific forms", "Duration", "TB up to a year | Actinomycosis 2-3 months", "Plus specific drugs (p914)."),
    ],
)

_add(
    _Q + "hyperbaric_oxygen_therapy_in_osteomyelitis_and_orn",
    "Hyperbaric oxygen therapy (OMS Reference p915-p916)",
    [
        ("Definition", "intermittent 100% humidified O2 above 1 ATA; 90-minute dives, 2.4 ATA, 30-60 dives"),
        ("Actions", "leukocyte killing, oxygen radicals vs anaerobes, inert exotoxins, hypoxia reversal, angiogenesis"),
        ("Hart and Mainous", "2 ATA, 60 sessions (120 hours)"),
        ("Marx ORN", "30 dives; improving 60; sequestrectomy plus 30; resection plus 60 and 20 more"),
        ("Contraindications", "pneumothorax, COPD, optic neuritis, viral infection, seizures, pregnancy, malignancy"),
        ("Complications", "ear barotrauma, oxygen toxicity, decompression sickness, gas embolism, fire"),
    ],
    [
        ("Usual dive length and pressure?", "90 minutes at 2.4 ATA in a monoplace chamber (OMS Reference [p915])."),
        ("Why is HBO avoided in cancer?", "Increased oxygen tension affects mitosis and proliferation (OMS Reference [p916])."),
        ("Antioxidant drugs?", "Allopurinol and tocopherol (OMS Reference [p916])."),
        ("Fracture, fistula, border resorption in ORN?", "30 dives before resection (OMS Reference [p916])."),
    ],
    "HBO Explorer",
    [
        ("Mechanism", "Five actions", "Leukocytes | Radicals | Exotoxins | Hypoxia | Angiogenesis", "Raises dissolved plasma oxygen (p915)."),
        ("Hart and Mainous", "60 sessions", "2 ATA", "ORN second course at 6 months (p916)."),
        ("Marx", "Three stages", "30 | 60 | 20", "Based on response (p916)."),
        ("Safety", "Contraindications", "Twelve", "Neoplastic disease excluded (p916)."),
    ],
)

_add(
    _Q + "surgical_management_decortication_sequestrectomy_saucerization_resection",
    "Surgical management of osteomyelitis (OMS Reference p916-p924)",
    [
        ("Rules", "antibiotics 1-2 days before; hot moist compresses; no cold; minimal trauma"),
        ("Decortication", "plates 1-2 cm beyond (Obwegeser 1960); subacute or chronic; failed conservative care"),
        ("Irrigation", "two 3-4 mm tubes, 6-10 inches; suction and antibiotic; antibiotics 2-3 months"),
        ("Sequestrectomy", "splint first; intraoral small, submandibular large; curette to healthy bone"),
        ("Saucerization", "large round bur; buccal cortex to unattached mucosa; after acute phase"),
        ("Reconstruction", "iliac crest with mesh; reconstruction plate as spacer"),
    ],
    [
        ("Who advocated decortication?", "Obwegeser, 1960 (OMS Reference [p918])."),
        ("Extent of decortication?", "1-2 cm beyond the area of involvement (OMS Reference [p918])."),
        ("What is saucerization?", "Excision of necrotic bone margins, reducing the buccal cortex to unattached mucosa (OMS Reference [p919])."),
        ("Hudson antibiotic duration in the acute healthy host?", "3-4 weeks; compromised host 6-12 weeks (OMS Reference [p924])."),
    ],
    "Osteomyelitis Surgery Explorer",
    [
        ("Drainage", "Four methods", "Pulp chamber | Fenestration | Crestal window | Angle incision", "Drain early (p918)."),
        ("Decortication", "Chisel", "One piece", "Primary closure with pressure bandage (p918)."),
        ("Sequestrectomy", "Integral", "Intraoral | Extraoral", "Iodoform and betadine pack (p919)."),
        ("Hudson plan", "Table 43.6", "3-4 | 6-12 weeks | 3-6 months", "HBO 20-40 dives at 2.5 ATA in chronic OML (p924)."),
    ],
)

_add(
    _Q + "infantile_garres_and_chronic_sclerosing_osteomyelitis",
    "Infantile, Garre's and sclerosing osteomyelitis (OMS Reference p921-p926)",
    [
        ("Infantile", "maxilla of infants; perinatal trauma, sinus, nipples; orbital cellulitis; IV antibiotics 2-4 weeks"),
        ("Infantile risks", "optic damage, tooth bud loss, cavernous sinus thrombophlebitis"),
        ("Garre's", "Carl Garre 1893; subperiosteal bone; hard nontender mandibular swelling; onion skin"),
        ("Garre's treatment", "remove infected tooth, recontour, endodontics, antibiotics if infected"),
        ("Caffey's", "infantile cortical hyperostosis; no bacteria; self-limiting"),
        ("Sclerosing", "focal: under 20, lower molars; diffuse: both jaws, painful, no pus"),
    ],
    [
        ("Where does infantile osteomyelitis occur?", "In the maxilla of infants (OMS Reference [p921])."),
        ("Radiograph of Garre's osteomyelitis?", "Laminated onion skin cortical bone (OMS Reference [p925])."),
        ("Garre's synonyms?", "Chronic nonsuppurative sclerosing OML, proliferative periostitis, periostitis ossificans (OMS Reference [p925])."),
        ("Treatment of focal sclerosing OML?", "Endodontic therapy and/or extraction (OMS Reference [p926])."),
    ],
    "Infantile and Sclerosing Osteomyelitis Explorer",
    [
        ("Infantile", "Maxilla", "Orbit | Fluctuation", "Conservative sequestrectomy (p922-p925)."),
        ("Garre's", "Periostitis", "Onion skin", "Mild irritation; mandible (p925)."),
        ("Caffey's", "Hyperostosis", "Clavicle | Ulna | Mandible", "No antibiotic response (p926)."),
        ("Sclerosing", "Focal | Diffuse", "Condensing osteitis", "Pulp infection in lower molars (p926)."),
    ],
)

_add(
    _Q + "actinomycotic_osteomyelitis_of_the_jaws",
    "Actinomycotic osteomyelitis (OMS Reference p926-p927)",
    [
        ("Definition", "chronic granulomatous and suppurative infection; soft tissue, occasionally bone"),
        ("Types", "cervicofacial (two-thirds), thoracic, abdominal"),
        ("Organism", "A. israelii; Gram-positive, non-acid-fast, not a fungus"),
        ("Features", "purplish skin masses; sulfur granules; afebrile; trismus uncommon"),
        ("Diagnosis", "culture, direct fluorescent antibody, biopsy"),
        ("Treatment", "disrupt abscesses; penicillin 10-20 million units daily 3-4 months; probenecid 0.5 g qid"),
    ],
    [
        ("Types of actinomycosis?", "Cervicofacial, thoracic, abdominal (OMS Reference [p926])."),
        ("Species in human disease?", "A. israelii (OMS Reference [p926])."),
        ("Sulfur granules are?", "Yellowish colonies of bacteria in the drainage (OMS Reference [p927])."),
        ("Penicillin dose?", "10-20 million units daily for 3-4 months, or 3 million units IV 4-hourly for 2 weeks or more (OMS Reference [p927])."),
    ],
    "Actinomycosis Explorer",
    [
        ("Cervicofacial", "Two-thirds", "Mandible | Parotid | Tongue", "Spreads without regard to fascial planes (p926)."),
        ("Species", "Three", "A. israelii | A. bovis | A. baudetti", "Human, cattle, cats and dogs (p926)."),
        ("Allergy", "Alternatives", "Minocycline 250 mg | Erythromycin 500 mg", "8-16 weeks; 6 months (p927)."),
        ("Ineffective", "Old therapy", "Iodides | Radiotherapy", "Currently ineffective (p927)."),
    ],
)

_add(
    _Q + "tuberculous_osteomyelitis_of_the_jaw_bones",
    "Tuberculous osteomyelitis: ten-point protocol (OMS Reference p927-p932)",
    [
        ("Lesions", "closed (lumpy jaw, central swelling) and open (multiple sinuses)"),
        ("Inoculation", "mucosal ulcer; socket or fracture; hematogenous or lymphatic spread"),
        ("Tests", "aspiration 18-G; Lowenstein Jensen; radiographs; scintigraphy; CT; Mantoux 5 TU; sputum; biopsy"),
        ("Closed lesion", "AFB positive: Antikoch's, review 6-8 weeks; negative: excisional biopsy"),
        ("Open lesion", "biopsy, Antikoch's, no immediate surgery to avoid miliary spread"),
        ("Antikoch's", "isoniazid, rifampicin, ethambutol, pyrazinamide; later isoniazid and rifampicin; LFT every 6 weeks"),
    ],
    [
        ("Closed tuberculous lesion is also called?", "Lumpy jaw (OMS Reference [p928])."),
        ("Culture medium and time?", "Lowenstein Jensen; 48 hours to 8 weeks (OMS Reference [p928])."),
        ("Mantoux dose?", "5 TU in 0.1 mL PPD, 27-G needle, read at 48 hours (OMS Reference [p929])."),
        ("Why no surgery first in open lesions?", "To prevent miliary spread through the blood (OMS Reference [p931])."),
    ],
    "Tuberculous Osteomyelitis Explorer",
    [
        ("Closed", "Lumpy jaw", "Central | No sinus", "Mimics parotid swelling or submasseteric abscess (p928)."),
        ("Open", "Sinuses", "Extraoral | Intraoral", "Mucopurulent discharge (p928)."),
        ("Scintigraphy", "Sensitive", "89-100%", "Whole body Tc-99m (p929)."),
        ("Antikoch's", "Four drugs", "H | R | E | Z", "Ciprofloxacin may be added (p931)."),
    ],
)

_add(
    _Q + "osteoradionecrosis_radiation_effects_definition_etiopathology_clinical_features",
    "Osteoradionecrosis: causes and features (OMS Reference p932-p936)",
    [
        ("Definition", "exposed nonviable, nonhealing, nonseptic irradiated bone; hypocellular, hypovascular, hypoxic"),
        ("Incidence", "mandible 2-3%; extraction trigger 60-89%; maxilla rare; mean 7.5 years"),
        ("Marx Three H", "hypocellularity, hypovascularity, hypoxia"),
        ("Mechanism", "endothelial death, obliterative endarteritis, fibrosis, osteocyte loss"),
        ("Clinical", "boring pain, sinuses, exposed bone, trismus, fetor, fracture"),
        ("Radiology", "little early change; moth-eaten; sequestra late or absent"),
    ],
    [
        ("Define osteoradionecrosis.", "An exposure of nonviable, nonhealing, nonseptic lesion in irradiated bone that fails to heal without intervention (OMS Reference [p932])."),
        ("Marx's Three H?", "Hypocellularity, hypovascularity, hypoxia (OMS Reference [p933])."),
        ("Commonest trigger?", "Tooth extraction, 60-89% (OMS Reference [p932])."),
        ("Why the mandible and not the maxilla?", "The mandible depends on the inferior alveolar artery; the maxilla has multiple supply (OMS Reference [p933])."),
    ],
    "Osteoradionecrosis Explorer",
    [
        ("Three H", "Marx 1983", "Cells | Vessels | Oxygen", "Chronic nonhealing wound (p933)."),
        ("Incidence", "2-3%", "Extraction 60-89%", "Latency mean 7.5 years (p932)."),
        ("Radiation effects", "Oral", "Xerostomia | Caries | Mucositis", "Salivary flow down 83% or more (p932)."),
        ("Features", "Painful", "Sinuses | Exposed bone | Fracture", "Slow sequestration of a large piece (p934)."),
    ],
)

_add(
    _Q + "osteoradionecrosis_treatment_staging_algorithm_and_prevention",
    "Osteoradionecrosis: treatment and prevention (OMS Reference p936-p938)",
    [
        ("Approach", "conservative versus radical; salvage viable tissue; HBO and free flaps"),
        ("Intraoral surgery", "sequestrectomy and resection preferably intraoral; fracture: excise ends and graft"),
        ("Stage I", "30 HBO; responders 10 more; nonresponders to Stage II"),
        ("Stages II and III", "debridement plus 10 HBO; 30 HBO then resection; III R graft plus 10 HBO"),
        ("Preirradiation", "extract in the beam 10-14 days before; trim margins; fluoride; chlorhexidine 0.2%"),
        ("Postirradiation", "no dentures for 1 year; saliva substitutes; 1-2 atraumatic extractions with antibiotics"),
    ],
    [
        ("Why do antibiotics not work well in ORN?", "No circulation in necrotic bone (OMS Reference [p936])."),
        ("Delay of irradiation after extractions?", "10-14 days (OMS Reference [p938])."),
        ("Dentures after irradiation?", "Avoid for 1 year (OMS Reference [p938])."),
        ("When is the ORN risk highest?", "First 4-12 months after RT, but it persists for life (OMS Reference [p938])."),
    ],
    "ORN Treatment Explorer",
    [
        ("Stage I", "30 HBO", "Review", "10 more if responding (p937)."),
        ("Stage II", "Debridement", "10 HBO", "Induce fresh bleeding (p937)."),
        ("Stage III", "30 HBO", "Resection", "External fixation or IMF (p937)."),
        ("Prevention", "Dental care", "Fluoride | Chlorhexidine | Extractions", "Beumer: extractions 26.5% (p938)."),
    ],
)

INF_COMPARISONS.extend([
    {
        "id": "comp_mandible_vs_maxilla_osteomyelitis",
        "title": "Osteomyelitis in the Mandible versus the Maxilla",
        "table": [
            ["Myeloid compartment", "Present", "Absent; true osteomyelitis does not occur"],
            ["Blood supply", "Inferior alveolar artery plus periosteal supply", "Extensive collateral supply"],
            ["Outcome of pus", "Confined: ischemia and sequestrum", "Dissipates into soft tissue and sinuses"],
        ],
    },
    {
        "id": "comp_sequestrum_vs_involucrum",
        "title": "Sequestrum versus Involucrum",
        "table": [
            ["Nature", "Necrotic bone separated from vital bone", "New bone sheath around the sequestrum"],
            ["Radiograph", "Sclerosed, highly calcified", "Onion skin laminations; fingerprint or orange-peel"],
        ],
    },
    {
        "id": "comp_closed_vs_open_tuberculous_lesion",
        "title": "Closed versus Open Tuberculous Lesion of the Jaw",
        "table": [
            ["Presentation", "Lumpy jaw: central swelling, no sinus", "Multiple extraoral and intraoral sinuses"],
            ["Sampling", "Aspiration (18-G)", "Incisional biopsy of the sinus tract"],
            ["Surgery", "After Antikoch's review at 6-8 weeks, or excisional biopsy if AFB negative", "Not immediately; Antikoch's first"],
        ],
    },
    {
        "id": "comp_garres_vs_caffeys",
        "title": "Garre's Osteomyelitis versus Caffey's Disease",
        "table": [
            ["Age", "Children and young adults", "Young infants"],
            ["Course", "Persists until the source is removed", "Self-limiting; no antibiotic response"],
        ],
    },
])

INF_CHEAT_KEY_POINTS.extend([
    "Osteomyelitis and ORN (Ch 43): Nelaton 1834; acute versus chronic limit 1 month; radiographic change after 3 weeks and 30-60% mineral loss; penicillin first choice; decortication 1-2 cm (Obwegeser 1960); HBO 90 minutes at 2.4 ATA; Antikoch's four drugs; ORN mandible 2-3%, extraction trigger 60-89%, Marx Three H (OMS Reference, p904-p938).",
])

INF_CHEAT_SECTIONS["ch43"] = {
    "title": "Osteomyelitis and Osteoradionecrosis (Ch 43): Numbers and Rules",
    "content": """| Item | Exact Value / Fact (`OMS Reference`) |
|---|---|
| Name of the disease coined | Nelaton, **1834** `[p904]` |
| Acute versus chronic | Arbitrary limit of **1 month** `[p907]` |
| Cierny stages | I medullary, II superficial, III localized, IV diffuse; defect **under 2 cm** `[p908]` |
| Radiographic change | After **3 weeks**; **30-60%** mineral loss; **4-8 days** minimum `[p909-p910]` |
| PET | Changes from **3 days** `[p913]` |
| Penicillin regimen | Aqueous penicillin **2 million units IV** 4-hourly or oxacillin **1 g IV** 4-hourly; oral penicillin V **500 mg** with dicloxacillin **250 mg** 4-hourly for **2-4 weeks** `[p914]` |
| Clindamycin | **300-600 mg** orally 6-hourly `[p914]` |
| Malignant change in chronic OML | **0.2-1.5%** `[p914]` |
| HBO | **90-minute** dives, **2.4 ATA**, 5 days/week, **30-60** dives `[p915]` |
| Marx ORN protocol | **30** dives, then **60**; resection plus **60** and **20** more `[p916]` |
| Decortication | **1-2 cm** beyond the involvement; Obwegeser **1960** `[p918]` |
| Irrigation tubes | **3-4 mm**, **6-10 inches**; antibiotics **2-3 months** after disease ceases `[p918]` |
| Hudson antibiotic durations | Acute healthy **3-4 weeks**; compromised **6-12 weeks**; chronic **3-6 months** `[p924]` |
| Actinomycosis penicillin | **10-20 million units** daily for **3-4 months**; probenecid **0.5 g** qid `[p927]` |
| Tuberculosis | Culture **48 hours to 8 weeks**; Mantoux **5 TU** in **0.1 mL**, **27-G**, positive over **5-10 mm**; scintigraphy **89-100%** `[p928-p929]` |
| Antikoch's | Isoniazid, rifampicin, ethambutol, pyrazinamide; LFT every **6 weeks** `[p931]` |
| ORN incidence | Mandible **2-3%**; extraction trigger **60-89%**; mean latency **7.5 years**, up to **20** `[p932]` |
| ORN HBO stages | Stage I **30** then **10**; Stage II **10**; Stage III **30**; III R **10** plus **10** `[p937]` |
| Prevention | RT delay **10-14 days**; no dentures for **1 year**; fluoride gel **15 minutes** twice daily for **2 weeks** `[p938]` |""",
}
