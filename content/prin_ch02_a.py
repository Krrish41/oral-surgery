# -*- coding: utf-8 -*-
"""
Chapter 2: Art of Diagnosis and Diagnostic Imaging (OMS Reference, PDF pages 25-57), part A:
history, extraoral and intraoral examination, imaging principles and plain radiography.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_A = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "prin_ch02_history",
        "Diagnostic Sequence and History Taking",
        "10 min read",
        [
            "Five levels of diagnosis: history, clinical examination, radiological analysis, laboratory investigations, interpretation and final diagnosis (OMS Reference, p25).",
            "The first four give the clinical database; the fifth interprets it (p25).",
            "Preoperative assessment decides anesthesia, fitness for GA and surgery, health problems to correct, premedication and treatment plan (p25).",
            "History: general information, chief complaint, medical history, personal and family history (p25-p26).",
            "Trauma history adds unconsciousness, vomiting, bleeding from mouth, ear, nose or throat and amnesia (p25-p26).",
        ],
        "Let the patient narrate in his or her own words and in order, then fill the gaps with gentle questions.",
        (
            ["Describe the diagnostic sequence and the method of history taking in an oral surgical patient."],
            ["Aims of preoperative assessment.", "Chief complaint.", "Medical history in oral surgery."],
            ["Name the five levels of diagnosis.", "Which antibiotic interaction concerns a woman on oral contraceptives?", "What is recorded in an epileptic?"],
        ),
        [
            ("Diagnostic Sequence and Aims", """(`OMS Reference` [p25])

The first step in treating any patient is a correct diagnosis. The diagnostic sequence has **five levels**:

1. History taking
2. Clinical examination
3. Radiological analysis
4. Laboratory investigations
5. Interpretation and final diagnosis

The first four steps give a clinical database, which the clinician interprets to reach the final diagnosis.

**Aims of preoperative assessment: to decide**

1. The choice of anesthesia
2. Whether the patient can withstand general anesthesia
3. Whether the patient can withstand the trauma of surgery
4. Any abnormalities in general health to be taken care of before surgery
5. Choice of premedication
6. The treatment plan that will suit and benefit the patient most"""),
            ("Art of History Taking", """(`OMS Reference` [p25])

- **Aim:** a correct account of the problems, considering symptoms, general condition, lifestyle and socioeconomic background.
- Establish **rapport** by eye contact and positive body language.
- Let the patient narrate in his or her own words, if possible in chronological order.
- Help with a few gentle questions, for example "Is there a change in the swelling during the course of the day?" or "Does the pain spread to any adjoining area?"

**General information:** name, age, sex, marital status, address, race and occupation."""),
            ("Chief Complaints", """(`OMS Reference` [p25-p26])

The chief complaint is the principal reason why the patient seeks medical attention. Record:

- All symptoms, chronologically, in the patient's own words
- Onset, duration and progress of each
- Treatment taken earlier and the response to it
- Previous similar symptoms, the treatment taken and the outcome
- **In trauma:** unconsciousness, vomiting, bleeding from mouth, ear, nose or throat, retrograde or anterograde amnesia"""),
            ("Medical History", """(`OMS Reference` [p26])

Obtain a detailed picture of general medical status, whether or not it bears on the chief complaint.

| System | What to record |
|---|---|
| Cardiovascular | Myocardial infarction, ischemic heart disease, rheumatic heart disease, angina, valvular septal defect, hypertension, congestive cardiac failure; all medicines including anticoagulants and antihypertensives |
| Respiratory | COPD, bronchial asthma, pneumonia, pleuritis, bronchitis, upper respiratory infection; bronchodilators, antihistaminics, steroids. These significantly affect anesthetic management |
| Sleep apnea | History from relatives; common with severe mandibular retrusion secondary to bilateral TMJ ankylosis |
| Neurologic | Epilepsy, hemiplegia or paraplegia, past head injury, medicines. In epilepsy record the last seizure and frequency |
| Endocrine | Thyroid disorders, diabetes, adrenal pheochromocytoma, multiple endocrine neoplasia and medicines. In diabetes record latest blood sugar and whether oral drugs or insulin |
| Hematological | Anemia, leukemia, hemophilia, platelet abnormalities; last available blood reports |
| Infectious | Tuberculosis, syphilis, viral hepatitis, herpes, other sexually transmitted diseases |
| Reproductive | Pregnancy, lactation, last menstrual cycle, number of children, abortions, oral contraceptives |
| Gastric | Peptic ulcer, acidity, vomiting, diarrhea |
| Renal | Glomerulonephritis, nephrotic syndrome, renal failure, dialysis |
| Liver | Cirrhosis, alcoholic liver disease, hepatitis |
| Autoimmune | Systemic lupus erythematosus, scleroderma needing long term corticosteroids |
| Psychiatric | Ailments and treatment |
| Digestive | Loss of appetite, loss of weight, polydipsia, polyuria |

Also record:

- Allergy to any drug
- Childhood illness or birth trauma
- Previous hospitalization, blood transfusions and surgeries
- Past or present radiation therapy
- Current or past medicines: NSAIDs for chronic inflammatory lesions, aspirin, anticoagulants, anti-Koch's therapy, steroids for autoimmune disorders

Many common antibiotics interact with **oral contraceptives**, making them ineffective: advise another method of birth control for that period. Any of these conditions can alter the response to surgery, anesthetic and surgical management, recovery and wound healing."""),
            ("Personal and Family History", """(`OMS Reference` [p26])

- **Habits:** chewing tobacco, quicklime, areca nut, pan masala, gutkha, chronic alcoholism, chronic smoking, drug abuse, frequent exposure to commercial sex workers.
- **Family:** age, health, ailments of immediate family; cause and age at death of any deceased member.
- Of particular importance: **epilepsy, cardiac disorders, diabetes, bleeding disorders, tuberculosis**."""),
        ],
        [("Parts of the history", ["Part", "Content"],
          [["General information", "Name, age, sex, marital status, address, race, occupation"], ["Chief complaint", "Onset, duration, progress, prior treatment"], ["Medical", "System by system, drugs, allergy"], ["Personal and family", "Habits and hereditary disease"]])],
        "a five step ladder: history, examination, radiology, laboratory, final diagnosis, with a bracket over the first four marked clinical database.",
        [
            ("Name the five levels of diagnosis.", "History, clinical examination, radiology, laboratory, interpretation and final diagnosis"),
            ("Which steps form the clinical database?", "The first four"),
            ("First aim of preoperative assessment?", "To choose the anesthesia"),
            ("What is the chief complaint?", "The principal reason the patient seeks care"),
            ("What extra history in trauma?", "Unconsciousness, vomiting, bleeding, amnesia"),
            ("Why ask about sleep apnea?", "Common with mandibular retrusion from bilateral TMJ ankylosis"),
            ("What is recorded in an epileptic?", "Last seizure and frequency"),
            ("What is recorded in a diabetic?", "Latest sugar values and oral drug or insulin"),
            ("Antibiotics and oral contraceptives?", "May make the contraceptive ineffective"),
            ("Name three habits to record.", "Tobacco, areca nut, alcohol"),
            ("Family diseases of importance?", "Epilepsy, cardiac, diabetes, bleeding, tuberculosis"),
            ("Why record medicines?", "They alter anesthesia, surgery and healing"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "prin_ch02_extraoral",
        "Extraoral Examination: Inspection, Palpation, Lymph Nodes and Auscultation",
        "14 min read",
        [
            "Vital signs first: blood pressure, pulse, temperature, respiratory rate (OMS Reference, p27).",
            "Four aspects: inspection, palpation, percussion, auscultation; percussion is least important in the face (p27).",
            "Infective swelling: soft, fluctuant, warm, tender; cystic or neoplastic: firm to bony hard with cortical expansion (p28).",
            "Lingual expansion suggests ameloblastoma; equal expansion in all directions suggests ossifying or cementifying fibroma (p28).",
            "Submandibular nodes are best felt from behind with the head flexed forward (p29).",
            "Oral opening is the distance between the incisal edges of the upper and lower central incisors (p29).",
        ],
        "Inspect an asymmetric face from below and from above and behind, not only from the front.",
        (
            ["Describe the extraoral examination of a patient with a maxillofacial swelling or injury."],
            ["Interpretation of skin colour.", "Palpation of the facial skeleton.", "Lymph node examination."],
            ["How is an abscess felt?", "Significance of eggshell crackling.", "Where are the TMJs palpated?"],
        ),
        [
            ("General Plan", """(`OMS Reference` [p27])

- Examination begins as the patient enters: **gait, composure, speech** reflect general and psychological status.
- After history, record **vital signs**: blood pressure, pulse, temperature, respiratory rate.
- **Four aspects:** inspection, palpation, percussion, auscultation. Percussion has least importance in the maxillofacial region.
- Extraoral examination is **frontal and profile**, covering: face, skin and soft tissue, skull, bony skeleton, TMJs, lymphatic system, salivary glands, eyes."""),
            ("Inspection: Face, Skull, Eyes", """(`OMS Reference` [p27])

- **Face:** asymmetry and swelling; proportion of upper, middle and lower thirds; facial morphology: dolichocephalic, mesencephalic or brachycephalic.
- **Skull:** begin at cranium and frontal bone and proceed downwards. Abnormal size or shape suggests a congenital abnormality. In trauma, edema, laceration, swelling or depression of the vault or frontal bone indicate head injury.
- **Eyes:** soft tissue injury of cornea or conjunctiva. **Pallor:** anemia. **Icterus:** jaundice. **Exophthalmos without trauma:** thyroid disorder.
- **Orbital injury** shows any one or a combination of: subconjunctival hemorrhage, circumorbital ecchymosis or edema, enophthalmos, exophthalmos, change in the level of orbital contents, increased intercanthal distance."""),
            ("Table 2.1 Skin Colour and Texture", """(`OMS Reference` [p27])

| Colour or texture | Interpreted etiology |
|---|---|
| Pallor | Temporary: shock, hemorrhage, intense emotion. Also persistent anemia |
| Abnormal redness | Overheating, extreme exertion, sunburn, febrile exanthematous and inflammatory skin diseases |
| Local redness | Telangiectasia, especially on the face |
| Cyanosis | Defective oxygenation of the blood, excessive decrease in hemoglobin level |
| Subicteric, lemon yellow, daffodil tints | Pernicious anemia, acholuric jaundice |
| Yellow, orange or dark olive green | Obstructive jaundice |
| Palms orange yellow | Carotenemia: excess lipid soluble yellow pigments in plasma; unlike jaundice it does not stain the conjunctiva |
| Absence of pigmentation | Generalized: albinism. Localized: piebaldism |
| Patches of white and darkly pigmented skin | Vitiligo |
| Pale skin with diminished pigmentation | Hypopituitarism or hypogonadism |
| Brown to dark brown pigmentation of affected parts | Addison's disease |
| Dry, scaly skin | Protein deficiency |"""),
            ("Nose, Malar Region, Ears, Lips", """(`OMS Reference` [p28])

**Nose**

- Depressed nasal bridge and deviated septum: nasal bone fractures.
- Obliteration of the lateral wall and deviated septum: tumors of maxilla, maxillary sinus, nose.
- In cleft lip: alar base width, columella, deviation of the nose.
- Record discharge, epistaxis, partial or complete loss of smell.

**Malar and paranasal regions**

- Swelling from a cystic or tumorous maxillary lesion.
- Hypoplasia: true, or **pseudohypoplasia** secondary to mandibular prognathism.
- Trauma: "dimpling" along the zygomatic arch or depression of the zygomaticomaxillary complex, best seen from a **bird's eye view** (above and behind).

**Whole face:** asymmetry, swelling, draining sinuses, scars, skin colour and texture, ecchymosis, hemorrhage, lacerations, abrasions. Inspect asymmetry from below or above and behind.

**Profile** best shows paranasal area, frontal bone, nasal projection, chin, mandibular plane; very important before orthognathic surgery.

**Ears**

- Close to the TMJs. Frank bleeding from one or both ears indicates condylar fracture.
- Goldenhar syndrome: external ear may be missing with ear tags only.
- Look for infection or pus; record tinnitus or hearing impairment.

**Lips:** clefts, ulcerative and nonulcerative growths, angular cheilitis, herpes infections."""),
            ("Palpation of the Skeleton and TMJ", """(`OMS Reference` [p28])

Palpate gently. Begin at the frontal bone and go downwards, **bilaterally and simultaneously**, in this order:

1. Supraorbital ridges
2. Lateral orbital rim
3. Medial orbital rim
4. Infraorbital rim
5. Bridge of nose and lateral nasal walls
6. Paranasal regions
7. Zygomatic bone and arch contour
8. TMJs
9. Posterior border of ramus
10. Angle and continuity of the inferior border of mandible

- **TMJ:** index fingers just anteroinferior to the tragus, also intrameatally; tenderness, clicking, crepitus on opening and closing; range of opening and lateral excursions.
- Palpate muscles of mastication for tenderness.
- **Trauma:** step deformity, abnormal mobility, tenderness, reduced TMJ movement indicate fracture."""),
            ("Palpation of Swellings and Salivary Glands", """(`OMS Reference` [p28])

| Swelling | Feel |
|---|---|
| Infective | Soft, fluctuant, warm, tender |
| Neoplastic or cystic | Firm to bony hard, expansion of buccal and/or lingual cortex, may or may not be tender; soft where cortex is perforated |
| Bony origin | Always bony hard |
| Vascular | Bruit or thrill |

- Thinning of buccal cortex often gives **eggshell crackling**. Examine the inferior border for expansion.
- **Lingual cortical expansion** is very characteristic of ameloblastoma.
- **Equal expansion in all directions** indicates ossifying or cementifying fibroma.
- **Parotid:** palpate preauricular, inferior auricular and postauricular regions.
- **Submandibular:** bimanual, one finger in the submandibular region and one intraorally in the floor of the mouth.
- **Eyes:** separate lids gently for injury and hemorrhage; if conscious, test vision on each side in all directions."""),
            ("Lymph Nodes and Auscultation", """(`OMS Reference` [p29-p30])

Palpate preauricular, submandibular, submental and cervical nodes for enlargement, tenderness, mobility and consistency. Submandibular nodes are best palpated **from behind**, head flexed forward and neck muscles relaxed. The figure legend also lists postauricular, jugulodigastric, jugulo-omohyoid and supraclavicular nodes.

**Table 2.2**

| Lymph nodes | Probable condition |
|---|---|
| Tender, mobile, enlarged | Acute infection |
| Nontender, mobile, enlarged | Chronic infection |
| Matted, nontender | Tuberculosis |
| Fixed, enlarged | Squamous cell carcinoma |
| Rubbery, enlarged | Lymphomas |

**Auscultation** is mainly for:

1. Vascular lesions, to hear bruits
2. TMJ pathology or joint movements

Then measure **oral opening (maximal incisal opening)** before intraoral examination: distance between the incisal edges of maxillary and mandibular central incisors."""),
        ],
        [("Lymph node feel and meaning", ["Feel", "Condition"],
          [["Tender, mobile", "Acute infection"], ["Nontender, mobile", "Chronic infection"], ["Matted, nontender", "Tuberculosis"], ["Fixed", "Squamous cell carcinoma"], ["Rubbery", "Lymphoma"]])],
        "a face showing the bilateral palpation order from supraorbital ridge to lower border of mandible, and the head and neck node groups.",
        [
            ("Name the vital signs recorded first.", "Blood pressure, pulse, temperature, respiratory rate"),
            ("Least important method of examination in the face?", "Percussion"),
            ("Three facial morphologies?", "Dolichocephalic, mesencephalic, brachycephalic"),
            ("Exophthalmos without trauma suggests?", "Thyroid disorder"),
            ("How does carotenemia differ from jaundice?", "It does not stain the conjunctiva"),
            ("Skin of Addison's disease?", "Brown to dark brown pigmentation"),
            ("Bleeding from the ear after trauma?", "Condylar fracture"),
            ("Best view for zygomatic depression?", "Bird's eye view from above and behind"),
            ("Where are the TMJs palpated?", "Just anteroinferior to the tragus and intrameatally"),
            ("Lingual cortex expansion is characteristic of?", "Ameloblastoma"),
            ("Matted nontender nodes?", "Tuberculosis"),
            ("Rubbery nodes?", "Lymphoma"),
            ("Two uses of auscultation?", "Bruits of vascular lesions and TMJ sounds"),
            ("Define maximal incisal opening.", "Distance between incisal edges of upper and lower central incisors"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "prin_ch02_intraoral",
        "Intraoral Examination and Provisional Diagnosis",
        "8 min read",
        [
            "Examine mucosa, palate, floor of mouth and tongue, retromolar region, pharynx, salivary glands and orifices, dentition and occlusion (OMS Reference, p29).",
            "Fetid odour indicates poor hygiene or infection (p29-p30).",
            "Raised floor of the mouth with abscess suggests Ludwig's angina; a hematoma there usually means fracture (p30).",
            "Vascular lesions may give a bruit or thrill on palpation (p30).",
            "After examination the tentative diagnosis is written as the provisional diagnosis, then supported by imaging and tests (p31).",
        ],
        "Palpation also tells you whether a swelling is sessile or pedunculated and whether a cortical plate is breached.",
        (
            ["Describe the intraoral examination of an oral surgical patient."],
            ["Palpation in a patient with maxillofacial trauma.", "Provisional diagnosis."],
            ["What does a raised floor of the mouth indicate?", "Which teeth and relations are recorded?"],
        ),
        [
            ("Structures and Inspection", """(`OMS Reference` [p29-p30])

**Structures to examine**

- Buccal, labial and alveolar mucosa
- Hard and soft palate
- Floor of mouth and tongue
- Retromolar region
- Posterior pharyngeal wall and faucial pillars
- Salivary glands and orifices
- Dentition and occlusion

**Inspection**

- Oral hygiene is seen first; fetid odour indicates poor hygiene or infection.
- Mucosa: colour, texture, ulceration, growth, draining sinuses.
- Tongue: size, mobility, surface. Depress it to see uvula, soft palate, lateral and posterior pharyngeal walls: uvular deviation, abnormal palate movement, mass at tongue base or posterior wall, lateral or retropharyngeal space swelling.
- Floor of mouth: inflammation, mass, **hematoma (usually a fracture)**. Raised floor with an abscess suggests **Ludwig's angina**.
- Salivary orifices: inflammation or pus."""),
            ("Dentition, Gingiva, Ridges", """(`OMS Reference` [p30])

- **Teeth:** missing, carious, mobile, restored, malposed.
- **Occlusion:** deviation from normal canine and molar relation, posterior gagging, anterior open bite, deep bite, reverse overjet, overjet; also arch form and curve of Spee.
- **Periodontium:** gingival colour and texture; recession, hyperplasia, infection.
- **Edentulous ridges:** form, soft tissue abnormality, tori and bony protuberances, remnant root pieces."""),
            ("Intraoral Palpation", """(`OMS Reference` [p30-p31])

- Similar to extraoral palpation. For an extra or intraosseous swelling record consistency and extent, **sessile or pedunculated**, breach of buccal or lingual cortex.
- Vascular lesions: bruit or thrill.
- **Trauma sequence:**

    1. Anterior maxillary region
    2. Behind the zygomatic buttress to the tuberosity
    3. Anterior border of ramus, down to the vestibule
    4. Anterior mandibular region

- Record tenderness or step. **Alveolar mobility:** hold fragments between fingers of both hands and press.
- **Maxillary mobility:** fingers of one hand at alar base, middle third of nose and nasal bridge, gentle pressure with the other on the maxillary anterior dentoalveolar segment.
- Check tooth mobility. **Milk the salivary glands** for flow and quantity."""),
            ("Provisional Diagnosis", """(`OMS Reference` [p31])

> "A tentative diagnosis is established in the clinician's mind. This is put down as the provisional diagnosis."

Clinical examination gives the location, extent and clinical nature of the lesion. Radiology and biochemical investigations then support the provisional diagnosis."""),
        ],
        [("Provisional versus final diagnosis", ["Feature", "Provisional", "Final"],
          [["Basis", "History and clinical examination", "All investigations interpreted"], ["Status", "Tentative", "Guides treatment"]])],
        "an open mouth map with the areas to examine numbered in order.",
        [
            ("What is seen first on opening the mouth?", "Oral hygiene"),
            ("What does fetid odour indicate?", "Poor hygiene or infection"),
            ("Floor of mouth hematoma?", "Usually a fracture"),
            ("Raised floor with abscess?", "Ludwig's angina"),
            ("Which curve is recorded?", "Curve of Spee"),
            ("Swelling attachment types?", "Sessile or pedunculated"),
            ("Where does trauma palpation begin intraorally?", "Anterior maxillary region"),
            ("How is maxillary mobility tested?", "Fingers on alar base and nasal bridge while pressing the anterior segment"),
            ("How is salivary flow checked?", "By milking the gland"),
            ("Name three occlusal deviations.", "Open bite, deep bite, reverse overjet"),
            ("What is a provisional diagnosis?", "The tentative diagnosis from clinical findings"),
            ("Bony abnormalities of an edentulous ridge?", "Tori and protuberances"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "prin_ch02_imaging_intraoral",
        "Principles of Diagnostic Imaging and Intraoral Radiographs",
        "12 min read",
        [
            "Imaging identifies an abnormality (presence, site, size, nature) and gives information for treatment planning (OMS Reference, p31).",
            "Exposure is kept as low as reasonably achievable (ALARA) (p31).",
            "Noninvasive modalities: plain radiography, CT, MRI, scintigraphy, ultrasonography (p31).",
            "Plain X-ray needs at least 30-50% change in mineral content; bone scan detects a 5-10% metabolic change within 48 hours (p32).",
            "IOPA: excellent detail with minimal distortion, unusable with trismus or large lesions (p32).",
            "Occlusal view: the only view giving excellent visualization of hard palate and floor of mouth (p33).",
        ],
        "Choose the modality for the information you need, not because it is cheapest, lowest dose or nearest.",
        (
            ["Discuss the role of radiographs in oral surgical diagnosis."],
            ["ALARA principle.", "IOPA radiograph.", "Occlusal radiograph.", "X-ray versus nuclear medicine imaging."],
            ["Two roles of imaging.", "When can IOPA not be used?", "Name invasive imaging examples."],
        ),
        [
            ("Roles, Objectives and Tenets", """(`OMS Reference` [p31])

**Two roles**

1. Identification of an abnormality: presence, site, size and nature if possible
2. Information for decision and planning of surgical or other treatment

**Objectives depend on** the amount and type of information required and the time period of treatment. **Decisions** (when to image, which modality, a patient specific procedure) integrate both, to define precise extent and make a specific diagnosis.

**Fundamental tenets**

- Maximum accurate diagnostic information
- Maximum benefit to risk ratio
- The modality is not chosen just because it costs least, gives least exposure or is available nearby
- **ALARA:** as low as reasonably achievable X-ray exposure

**Selection improves:** technical image quality, lower radiation risk, better differentiation of nonosseous tissue."""),
            ("The Goal and Classification", """(`OMS Reference` [p31])

The "gold standard" of imaging aims to:

- Develop a virtual operative environment
- Preview anatomy in 2D and 3D
- Analyze and measure deviation from normal
- Simulate an optimized operative solution before surgery
- Give more accurate intraoperative navigation and measurement
- Transfer information efficiently and accurately
- Document and quantify the lesion

The facial skeleton is the most complex region, in number of parts and their geometric relations.

| Group | Use or examples |
|---|---|
| Invasive or interventional | Diagnostic, therapeutic, curative: embolization, delivery of cytotoxic drugs, calculus destruction, angiography, angioplasty |
| Noninvasive | Plain radiography, CT, MRI, radionuclide (bone scan), ultrasonography |"""),
            ("Table 2.3 X-ray versus Nuclear Medicine", """(`OMS Reference` [p32], read from the page image)

| X-ray imaging | Nuclear medicine imaging |
|---|---|
| Differential absorption of X-rays by tissue | Maps distribution of an injected radionuclide in the body |
| Depicts anatomic architecture of bone | Reflects physiologic status: viability, vascularity, metabolic activity |
| Often insensitive until pathology is well established | Detects early physiological change; 5-10% metabolic alteration within 48 hours |
| At least 30-50% change in mineral content required | |
| Detectable after 10 days to 3 weeks | |"""),
            ("Radiological Examination", """(`OMS Reference` [p32])

Radiology shows site, extent and to some extent nature, since each lesion has its presentation; it also finds silent lesions (incidental findings).

| Appearance | Suggests |
|---|---|
| Multilocular | Ameloblastoma, giant cell lesion, odontogenic myxoma |
| Mixed radiopaque and radiolucent | Fibro-osseous lesions |
| Moth eaten | Chronic osteomyelitis |

Two parts: **conventional radiography** (intraoral and extraoral views) and **specialized imaging**."""),
            ("IOPA View", """(`OMS Reference` [p32])

**Areas best seen:** teeth, periapical region, lamina dura and periodontal ligament space, supporting alveolar bone.

**Indications in oral surgery**

- Impacted third molars
- Periapical lesion, and its exact extent, especially in the maxilla
- Relation of maxillary sinus to teeth
- Fractured or remnant root pieces
- Foreign bodies in interdental or periodontal regions
- Differentiating cystic from tumorous lesions
- Trauma: dentoalveolar fractures and ruling out tooth fractures

**Advantages:** excellent view of teeth and periapical region with minimal distortion.

**Disadvantages:** cannot be used with reduced oral opening or for extensive lesions."""),
            ("Occlusal View", """(`OMS Reference` [p32-p33])

| Jaw | Areas best seen |
|---|---|
| Mandible | Floor of mouth, lingual aspect of mandible, lower arch contour and continuity |
| Maxilla | Hard palate, contour and continuity of upper arch |

**Indications**

- Impacted wisdom teeth
- Ectopic or supernumerary teeth
- Buccal or palatal cortical expansion
- Calculus in the submandibular duct
- Hard palate and its lesions (palatine tori, palatal tumors)
- Foreign bodies in soft tissues
- Tumors on the lingual aspect of the mandible, such as osteomas

**Advantages:** the only view giving excellent visualization of hard palate and floor of mouth; with periapical views it gives buccopalatal or lingual position."""),
        ],
        [("IOPA versus occlusal view", ["Feature", "IOPA", "Occlusal"],
          [["Shows", "Teeth and periapex in detail", "Palate, floor of mouth, arch"], ["Special use", "Root pieces, sinus relation", "Duct calculus, cortical expansion"], ["Limit", "Trismus, large lesions", "Used with periapical for position"]])],
        "a table of views with what each shows, and two sketches: film beside the tooth for IOPA and film in the occlusal plane for the occlusal view.",
        [
            ("What are the two roles of imaging?", "Identify an abnormality and plan treatment"),
            ("Expand ALARA.", "As low as reasonably achievable"),
            ("Give two invasive imaging examples.", "Embolization and angiography"),
            ("Name the noninvasive modalities.", "Plain film, CT, MRI, scintigraphy, ultrasonography"),
            ("Mineral change needed for X-ray?", "At least 30-50%"),
            ("Change detected by nuclear imaging?", "5-10% metabolic alteration within 48 hours"),
            ("Moth eaten appearance?", "Chronic osteomyelitis"),
            ("Multilocular lesions include?", "Ameloblastoma, giant cell lesion, odontogenic myxoma"),
            ("Disadvantage of IOPA?", "Not possible with reduced opening or extensive lesions"),
            ("View for submandibular duct calculus?", "Mandibular occlusal"),
            ("Only view showing hard palate well?", "Occlusal"),
            ("How is position of an object found?", "Occlusal correlated with periapical views"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "prin_ch02_extraoral_views",
        "Extraoral Radiographic Views and Shortfalls of Plain Films",
        "10 min read",
        [
            "OPG shows TMJ, ramus, angle, body, inferior border, pterygomaxillary fissures, tuberosity, sinuses and teeth (OMS Reference, p33).",
            "Water's (occipitomental) view shows maxillary, frontal and ethmoid sinuses, frontozygomatic suture and orbital rims (p33).",
            "PA mandible cannot show the symphysis because of the vertebral shadow (p33).",
            "Transorbital view: condylar neck and subcondylar fractures; transcranial: glenoid fossa, eminence, condyle (p33).",
            "Submentovertex (jug handle) view: skull base and zygomatic arches (p33).",
            "Plain films give a 2D record of a 3D object with superimposition (p34).",
        ],
        "Name the view by the structure the examiner asks about: condylar neck, transorbital; zygomatic arch, jug handle.",
        (
            ["Enumerate the extraoral radiographs used in oral and maxillofacial surgery and the structures each shows."],
            ["Orthopantomogram.", "Water's view.", "Submentovertex view."],
            ["View for subcondylar fracture?", "Why is the symphysis missed in PA mandible?"],
        ),
        [
            ("OPG and Lateral Oblique", """(`OMS Reference` [p33])

**1. Orthopantomogram:** TMJ, posterior and anterior border of ramus, ramus, angle and body of mandible, continuity of inferior border, pterygomaxillary fissures, maxillary tuberosity, maxillary sinuses, teeth.

**2. Lateral oblique view of mandible:** two projections are required, each showing a different area best (body and ramus).

- Body projection: premolar and molar region and inferior border.
- Ramus projection: ramus from angle to condyle.
- Third molar regions of both jaws are well seen."""),
            ("PA Views", """(`OMS Reference` [p33])

**3. Posteroanterior view or Water's position (occipitomental):**

- Maxillary sinuses
- Frontal and ethmoid sinuses
- Frontozygomatic suture
- Supraorbital and infraorbital rims
- Nasal cavity
- Position of coronoid process between maxilla and zygomatic arch

**4. PA view of mandible:** body, inferior border, anterior border of ramus, condylar neck, nasal cavity. The shadow of the vertebrae hides the **symphysis**."""),
            ("Condyle and Cephalometric Views", """(`OMS Reference` [p33])

**5. Transorbital:** mandibular condylar neck; useful for subcondylar fractures.

**6. Transcranial:** glenoid fossa, articular eminence, condylar heads and their relation. Taken in mouth open and closed positions for TMJ internal derangement, dislocation and subluxation.

**7. Lateral cephalogram:** skull, facial bones, paranasal sinuses, hard palate, nasopharyngeal tissues, soft tissue outline of face. Cephalometric points establish the relation of maxilla, mandible, skull and dental components."""),
            ("Skull, Base and Chest Views", """(`OMS Reference` [p33])

**8. PA view of skull:** skull, frontal and ethmoid sinuses, nasal fossa and orbits.

**9. Lateral skull:** skull and bones of the middle third of the face.

**10. Submentovertex (jug handle):** base of skull, position and orientation of condyles, sphenoid sinuses, curvature of inferior border of mandible, lateral wall of maxillary sinus, zygomatic arch, medial and lateral pterygoid plates, foramina at skull base.

**11. Chest X-ray (PA):** ribs, sternum, vertebral column; trachea; size, shape and position of heart and aorta; diaphragm; lung fields."""),
            ("Shortfalls of Plain Radiography", """(`OMS Reference` [p34])

- Two dimensional record of a three dimensional object
- Superimposition of structures in the X-ray path
- Requires multiple projections
- Difficult to detect subtle pathology or trauma
- Limited value; poor understanding of the relation of normal to abnormal

So conventional radiography is being replaced by newer modalities."""),
        ],
        [("Views for the condyle", ["View", "Shows"],
          [["Transorbital", "Condylar neck, subcondylar fracture"], ["Transcranial", "Fossa, eminence, condylar head, open and closed"], ["Submentovertex", "Position and orientation of condyles"]])],
        "a skull with beam directions marked for Water's, PA mandible, submentovertex and transcranial views.",
        [
            ("Another name for Water's view?", "Occipitomental projection"),
            ("Best view for maxillary sinus?", "Water's view"),
            ("How many lateral oblique projections?", "Two, body and ramus"),
            ("Symphysis hidden in which view?", "PA mandible, by the vertebral shadow"),
            ("View for subcondylar fracture?", "Transorbital"),
            ("Transcranial positions?", "Mouth open and closed"),
            ("Jug handle view is?", "Submentovertex"),
            ("View for cephalometrics?", "Lateral cephalogram"),
            ("Single film showing both jaws and TMJs?", "Orthopantomogram"),
            ("Name two shortfalls of plain films.", "Two dimensional image and superimposition"),
            ("What does chest film show near the airway?", "Position of the trachea"),
            ("Views of middle third bones?", "Lateral skull and Water's"),
        ],
    ),
]
