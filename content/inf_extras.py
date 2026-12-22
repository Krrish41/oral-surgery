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
