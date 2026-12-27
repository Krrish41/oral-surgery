# -*- coding: utf-8 -*-
"""
Chapter 30 (part A): Injuries of the Maxillofacial Skeleton (OMS Reference, PDF pages 513-520)
Topics 1-3: etiology and history; local clinical examination; fractures of the jaw bones and principles of treatment.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_ch29_principles import _likely

TOPICS = [
    # ------------------------------------------------------------------ TOPIC 1
    {
        "id": "trauma_ch30_etiology_preliminary_examination_history",
        "title": "Maxillofacial Skeletal Injuries: Etiology, Preliminary Examination and History Taking",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "10 min read",
        "key_points": [
            "Facial skeleton in three parts: upper third (frontal bone), middle third (frontal bone to upper teeth or upper alveolus if edentulous), lower third (mandible) (OMS Reference, p513).",
            "Fractures of the middle third and/or mandible are 'maxillofacial skeletal injuries' (p513).",
            "Causes: direct violence, indirect violence, crush injuries (RTA, aeroplane crashes, mining accidents), high velocity missiles; predisposing local causes (cysts, osteomyelitis, tumors, third molars) and systemic bone diseases (p513).",
            "Glasgow coma scale: eye opening (E) 4 to 1, best motor response (M) 6 to 1, best verbal response (V) 5 to 1 (Table 30.2, p514).",
            "Retrograde amnesia: inability to recall events leading up to the accident; anterograde amnesia: failure to remember events immediately following the accident (p514).",
            "History: who, when, where, how, what treatment; AMPLE mnemonic: Allergies, Medications, Past illness, Last meal, Events related to the injury (p514-p515).",
            "Neurosurgical clearance should be obtained before general anesthesia (p515)."
        ],
        "clinical_pearl": "An unconscious patient with facial fractures is not always head-injured: epilepsy, cerebral or cardiovascular events, alcohol or drugs, hypoglycemia or hyperglycemia can cause it, and a fall on the chin after a fit or faint suggests a midline mandibular fracture with possible condylar neck fracture.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Discuss the etiology of maxillofacial injuries and the preliminary examination and history of a patient with facial trauma.",
                     "Describe how you would evaluate a patient with maxillofacial injury and head injury, including the Glasgow coma scale."],
                    ["Etiology of maxillofacial injuries (direct and indirect violence).",
                     "Glasgow coma scale.",
                     "History taking in facial trauma (who, when, where, how, AMPLE).",
                     "Trauma team in maxillofacial injuries.",
                     "Retrograde and anterograde amnesia."],
                    ["Divide the facial skeleton into three parts.",
                     "What is the AMPLE mnemonic?",
                     "Name safety measures for road traffic accidents.",
                     "Define retrograde amnesia.",
                     "What are the maximum and minimum Glasgow coma scores for each component?"])
            },
            {
                "title": "2. Introduction and Divisions of the Facial Skeleton",
                "content": """> "Because of the complex bony structure of the maxillofacial region, any treatment for the extensive injury is quite challenging. Proper attention should be paid towards the restoration of function as well as esthetics." (`OMS Reference` [p513])

**The facial skeleton is divided into three parts** `[p513]`:

1. **Upper third**: formed by the frontal bone.
2. **Middle third**: from the frontal bone to the level of the upper teeth, or the upper alveolus if the patient is edentulous.
3. **Lower third**: the mandible.

> **Maxillofacial skeletal injuries:** Fractures of the middle-third of the facial skeleton and/or the mandible are known as "maxillofacial skeletal injuries" and they can be associated with varying degrees of injuries of the soft tissues. (`OMS Reference` [p513])

Injuries vary from a **simple crack to major fractures of the entire facial skeleton**. Incidence is ever increasing due to the fast pace of life, increased violence and rapid modes of transportation `[p513]`."""
            },
            {
                "title": "3. Etiology of Maxillofacial Injuries (Table 30.1)",
                "content": """(`OMS Reference` [p513])

| Group | Causes |
|---|---|
| **Typical causes: direct violence** | 1. Altercation, battery, interpersonal fights. 2. Fist fight, blows due to stick, metal rods, bricks, etc. 3. Fall. 4. Road traffic accidents. 5. Occupation hazards (athletic injury, industrial mishaps). 6. **Iatrogenic causes**, during dental treatment: fracture of a tooth, alveolus, maxillary tuberosity, fracture of mandible, etc. |
| **Typical causes: indirect violence** | 1. Fall from a height. 2. **Counter coup fractures**. Also **due to excessive muscle contraction (fracture of coronoid process)** |
| **Crush injuries** | Automobile accidents / road traffic accidents (RTA), aeroplane crashes, mining accidents |
| **High velocity missile injuries** | |
| **Predisposing: local causes** | Presence of cysts, osteomyelitis, tumors, third molars, etc. |
| **Predisposing: systemic causes** | Systemic diseases affecting the formation of the structure of the bone |

**Road traffic accidents** `[p513]`: most severe injuries are caused by RTA, when the driver suddenly brakes and the head hits the dashboard, steering wheel or windshield. Safety measures: **seat belts, dashboard padding, telescoping steering wheel, push-away windshield, dashboards with recessed or absent knobs**. Seat belts are available for front and back seat passengers; there is legislation for **compulsory seat belts in cars and crash helmets for motorcyclists**."""
            },
            {
                "title": "4. Preliminary Examination: Head Injury and Level of Consciousness",
                "content": """After initial steps for preservation of life are taken satisfactorily and the patient is stabilised, a **full examination** is carried out to detect associated important injuries `[p513]`.

**Head injury** `[p513-p514]`: to assess the level of consciousness the **Glasgow coma scale** is used. It relates clinical observations for motor response, verbal response and eye examination and its responses (Table 30.2). The skull or cranium should be examined for lacerations or fractures.

**Table 30.2: Glasgow coma scale** `[p514]`

| Component | Score and response |
|---|---|
| **Eye opening (E)** | 4 opens eyes spontaneously; 3 opens eyes to voice; 2 opens eyes to pain; 1 no eye opening |
| **Best motor response (M)** | 6 obeys commands; 5 localizes to pain; 4 withdraws to pain; 3 abnormal flexor response; 2 abnormal extensor response; 1 no movement |
| **Best verbal response (V)** | 5 appropriate and oriented; 4 confused conversation; 3 inappropriate words; 2 incomprehensible sounds; 1 no sounds |

**Level of consciousness** `[p514]`:

1. Fully conscious.
2. **Drowsy** patient with disorientation, but responds rationally to spoken questions.
3. **Semiconscious** patient, responding irrationally to spoken questions.
4. Unconscious patient, but responds to painful stimuli (**semi coma**).
5. Unconscious with no response to painful stimuli (**coma**).

The degree and duration of loss of consciousness is an important indication of the severity of the cerebral damage.

> **Retrograde amnesia:** "It is an inability to recall events leading up to the accident." (`OMS Reference` [p514])

> **Anterograde amnesia:** "It is the failure to remember events immediately following the accident." (`OMS Reference` [p514])

**Unconsciousness may not be due to head injury** `[p514]`: sudden loss of consciousness may follow **epileptic fits or cerebral and cardiovascular disasters**; the level may also be influenced by **alcohol or other drugs, hypoglycemia or hyperglycemia**. Check the **eyes, spine, limbs, abdomen and chest**; seek **neurologist, ophthalmologist and general surgeon** consultation in extensive injuries."""
            },
            {
                "title": "5. Trauma Team and Records",
                "content": """**Trauma team** `[p514]`: general, cardiothoracic, vascular, orthopedic surgeons, neurosurgeon, anesthesiologist, ophthalmologist, urologists, ENT surgeons, plastic surgeons, maxillofacial surgeons and paramedical staff.

The complete record of the detailed examination of maxillofacial injuries, **preserved for evidence in medicolegal cases**, has these steps `[p514]`:

1. History of the injury to the patient.
2. General condition on admission.
3. Extraoral examination.
4. Intraoral examination.
5. Radiological examination."""
            },
            {
                "title": "6. History of the Injury to the Patient",
                "content": """A proper history is mandatory for proper diagnosis of facial injuries; obtain it from the patient if rational and cooperative, otherwise from relatives, an accompanying person or a witness `[p514]`.

| Question | What to ascertain `[p514]` |
|---|---|
| **Who** | Identity: name, age, sex, address, phone number |
| **When** | Date and time of injury; fresh or old; early treatment gives better prognosis |
| **Where** | Surroundings: possibility and degree of bacterial or chemical contamination; **tetanus prophylaxis** history; whether early care was received elsewhere |
| **How** | Mode of injury, type of violence and direction of force; medicolegal cases such as child abuse, husband or relatives hitting a lady, RTA |
| **What** | Type of treatment provided earlier, if the patient comes from another center |

If the patient gives a history of an **epileptic fit and subsequent fall on the chin**, or a **soldier fainting on parade**, suspect **midline fracture of the mandible with possible fracture of the condylar neck** `[p514]`.

**General health: AMPLE mnemonic** `[p515]`: **A** Allergies; **M** Medications; **P** Past illness; **L** Last meal; **E** Events related to the injury.

Also ask `[p515]`: drug allergy, bleeding disorders, pre-existing systemic bone diseases, neoplasia with potential metastases, arthritis, related collagen disorders, nutritional and metabolic disorders, endocrine diseases; medical and psychiatric problems influencing management; previous history of trauma (medicolegal); **length of unconsciousness** (degree of head injury and referral); **neurosurgical clearance before general anesthesia**; pain, vomiting, unconsciousness, amnesia, headache, visual disturbances, confusion after the accident, malocclusion; **amount of bleeding** from extraoral wound, intraoral wound, nose, ear; routine medication (**insulin, steroids, anticoagulants**); **blood group**."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Three divisions of the facial skeleton?** Upper third (frontal bone), middle third (frontal bone to upper teeth/alveolus), lower third (mandible) `[p513]`.
* **Commonest cause of severe injury?** Road traffic accidents `[p513]`.
* **Which fracture comes from muscle contraction?** Coronoid process `[p513]`.
* **Scale for consciousness?** Glasgow coma scale: E, M, V `[p514]`.
* **Retrograde versus anterograde amnesia?** Cannot recall events before the accident; cannot remember events just after it `[p514]`.
* **AMPLE?** Allergies, Medications, Past illness, Last meal, Events `[p515]`.
* **Before general anesthesia?** Neurosurgical clearance `[p515]`.
* **Fit and fall on the chin?** Midline mandibular fracture, possible condylar neck fracture `[p514]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Iatrogenic causes?** *Tooth, alveolus, maxillary tuberosity, mandible fracture during dental treatment* `[p513]`.
* **Indirect violence?** *Fall from a height, counter coup fractures, excessive muscle contraction* `[p513]`.
* **Local predisposing causes?** *Cysts, osteomyelitis, tumors, third molars* `[p513]`.
* **Safety devices?** *Seat belts, dashboard padding, telescoping steering wheel, push-away windshield, recessed knobs; crash helmets* `[p513]`.
* **GCS eye, motor, verbal range?** *4-1, 6-1, 5-1* `[p514]`.
* **Semi coma?** *Unconscious but responds to painful stimuli* `[p514]`.
* **Coma?** *Unconscious with no response to painful stimuli* `[p514]`.
* **Causes of unconsciousness other than head injury?** *Epilepsy, cerebral or cardiovascular disaster, alcohol, drugs, hypo- or hyperglycemia* `[p514]`.
* **Why ask where the injury occurred?** *Contamination risk and tetanus prophylaxis* `[p514]`.
* **Why record carefully?** *Medicolegal evidence* `[p514]`.
* **Medications to ask?** *Insulin, steroids, anticoagulants* `[p515]`."""
            },
            {
                "title": "Must-Draw Diagram: Facial Thirds, Causes and Glasgow Coma Scale",
                "content": "Draw in exam: a side view of the face divided into upper, middle and lower thirds; beside it the direct and indirect violence causes; and a three-row Glasgow coma scale (E 4 to 1, M 6 to 1, V 5 to 1). View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Direct versus Indirect Violence (Table 30.1)",
                "headers": ["Feature", "Direct violence", "Indirect violence"],
                "rows": [
                    ["Examples", "Fights, blows, fall, RTA, occupation hazards, iatrogenic", "Fall from a height, counter coup fractures, excessive muscle contraction (coronoid process)"],
                    ["Source", "OMS Reference [p513]", "OMS Reference [p513]"]
                ]
            },
            {
                "title": "Levels of Consciousness",
                "headers": ["Level", "Features"],
                "rows": [
                    ["Fully conscious", "Normal"],
                    ["Drowsy", "Disorientation but rational answers"],
                    ["Semiconscious", "Irrational answers"],
                    ["Semi coma", "Unconscious, responds to painful stimuli"],
                    ["Coma", "Unconscious, no response to painful stimuli"],
                    ["Source", "OMS Reference [p514]"]
                ]
            }
        ],
        "must_draw": "Draw the three divisions of the facial skeleton, the direct and indirect causes, and the Glasgow coma scale table with its three components.",
        "viva_questions": [
            "How is the facial skeleton divided? (Answer: Upper third formed by the frontal bone; middle third from the frontal bone to the upper teeth or upper alveolus if edentulous; lower third the mandible. [p513])",
            "What are maxillofacial skeletal injuries? (Answer: Fractures of the middle third of the facial skeleton and/or the mandible, with varying soft tissue injury. [p513])",
            "List the causes of maxillofacial injuries. (Answer: Direct violence, indirect violence, crush injuries (RTA, aeroplane crashes, mining accidents), high velocity missiles; predisposing local and systemic causes. [p513])",
            "Name the iatrogenic causes. (Answer: Fracture of a tooth, alveolus, maxillary tuberosity or mandible during dental treatment. [p513])",
            "What safety measures reduce RTA facial injury? (Answer: Seat belts, dashboard padding, telescoping steering wheel, push-away windshield, dashboards with recessed or absent knobs, compulsory seat belts and crash helmets. [p513])",
            "Describe the Glasgow coma scale. (Answer: Eye opening 4 to 1, best motor response 6 to 1 (obeys commands to no movement), best verbal response 5 to 1 (appropriate and oriented to no sounds). [p514])",
            "Define retrograde and anterograde amnesia. (Answer: Retrograde: inability to recall events leading up to the accident. Anterograde: failure to remember events immediately following the accident. [p514])",
            "Why may an unconscious facial trauma patient not have a head injury? (Answer: Epileptic fits, cerebral or cardiovascular disasters, alcohol or drugs, hypoglycemia or hyperglycemia. [p514])",
            "Who forms the trauma team? (Answer: General, cardiothoracic, vascular, orthopedic surgeons, neurosurgeon, anesthesiologist, ophthalmologist, urologists, ENT, plastic and maxillofacial surgeons and paramedical staff. [p514])",
            "Why must the detailed record be preserved? (Answer: For evidence in medicolegal cases. [p514])",
            "Explain who, when, where, how, what in the history. (Answer: Identity; date and time (fresh or old); surroundings, contamination and tetanus prophylaxis; mode and direction of force; earlier treatment. [p514])",
            "What does AMPLE stand for? (Answer: Allergies, Medications, Past illness, Last meal, Events related to the injury. [p515])",
            "What injury is suspected after a fit and fall on the chin? (Answer: Midline mandibular fracture with possible condylar neck fracture. [p514])",
            "What must be obtained before general anesthesia? (Answer: Neurosurgical clearance. [p515])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 2
    {
        "id": "trauma_ch30_clinical_examination_radiology",
        "title": "Local Clinical Examination of Maxillofacial Injuries: Extraoral, Intraoral, CSF Leak and Radiological Examination",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "11 min read",
        "key_points": [
            "Wash the face with warm saline or water and clean the mouth before examination; examine in an organised, sequential fashion (OMS Reference, p515).",
            "Inspection: edema, ecchymosis, deformity, soft tissue wounds (measure length, breadth, depth), bleeding or CSF from nose and ear, periorbital edema, subconjunctival hemorrhage, Battle's sign (bruises behind the ear, skull fracture) (p515).",
            "Cranial nerves: II, III, IV, VI (vision, ocular level, extraocular movements, pupils), VII (facial muscles), V (mastication and facial sensation) (p515).",
            "CSF rhinorrhea in LeFort II and III fractures through a dural tear at the cribriform plate; tram line pattern, halo or ring test, salty taste, Dextrostix glucose, penicillin does not cross the blood-brain barrier (p516).",
            "Traumatic telecanthus: widened medial intercanthal distance in naso-orbitoethmoid injuries (p516).",
            "Maxillary mobility: stabilise the head with one hand on the forehead, grasp the maxilla and rock it (p517).",
            "Minimum X-rays: middle third: 15 and 30 degree occipitomental, submentovertex, PA skull, lateral skull, Waters; mandible: OPG, right and left lateral obliques, PA mandible, Towne's view for condyles (p517)."
        ],
        "clinical_pearl": "A clear fluid from the nose after midface trauma is CSF until proved otherwise: look for the ring (halo) sign, test for glucose, keep the patient semirecumbent, forbid nose blowing, and give antibiotics (not penicillin alone, as it does not cross the blood-brain barrier) for at least 48 hours after the leak stops.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the clinical and radiological examination of a patient with suspected midfacial and mandibular fractures.",
                     "Discuss CSF rhinorrhea: causes, detection and management."],
                    ["Extraoral inspection and palpation in facial trauma.",
                     "CSF rhinorrhea: ring test and other tests.",
                     "Traumatic telecanthus.",
                     "Intraoral examination in jaw fractures.",
                     "Minimum radiographs for mandibular and midfacial fractures."],
                    ["What is Battle's sign?",
                     "What is the halo sign?",
                     "Which cranial nerves are tested in the eye examination?",
                     "Which view shows fractured condyles?",
                     "How is maxillary mobility tested?"])
            },
            {
                "title": "2. Extraoral Examination: Inspection",
                "content": """**Preparation** `[p515]`: wash the face gently with warm saline or water; clean dried blood clots or scabs with cotton wool swabs; irrigate the oral cavity thoroughly; mouthwashes may be used. Evaluate the facial area in an **organised and sequential fashion**.

**Inspection reveals** `[p515]`:

- **Edema, ecchymosis and deformity**; associated soft tissue injuries, with **length, breadth and depth of the wound measured and written**.
- **Bleeding or cerebrospinal fluid leak** from nose and ear.
- **Periorbital edema, ecchymosis, subconjunctival hemorrhage**.
- **Bruises behind the ear, Battle's sign, suggest a skull fracture**.

**Neurological assessment** `[p515]`: evaluate all cranial nerves.

- **Vision, ocular level, extraocular movements, pupillary reaction to light**. Visual or pupillary changes may suggest **intracranial (cranial nerves II, III, IV and VI) or orbital trauma**. Abnormal ocular movements may indicate central neurologic problems or **mechanical obstruction of the eye muscles by fractures around the orbit**.
- If the eyes are closed by edema, **gently separate the eyelids**. Test vision in each eye; ask the patient to follow the finger without moving the head and report **diplopia**; note **pupil size** and the **light reflex**; confirm the extent of **subconjunctival ecchymosis**.
- **VII**: motor function of facial muscles. **V**: muscles of mastication and sensation of the face.
- Note **anesthesia, paresthesia or dysesthesia** of the lower lip, eyelids, nose, infraorbital areas.

**Nose** `[p515]`: inspect with a **speculum and good illumination** for intranasal laceration, septal deviation and hematomas, tip and dorsal contour changes, epistaxis and **CSF rhinorrhea**."""
            },
            {
                "title": "3. Extraoral Palpation",
                "content": """(`OMS Reference` [p515-p517])

- Start with **both hands simultaneously on each half of the external face**, gentle but firm pressure, comparing the normal side with the abnormal (Figs 30.1A to H).
- Begin at the **back of the head**: explore the cranium for wounds and bony injuries; run the fingers over the **forehead** for depression; keep the fingers in the **midline** and go sideways over the **supraorbital rims, infraorbital rims, zygomatic bones and arch**. Note **tenderness, step deformities, abnormal mobility**.
- **Nasal bridge**: palpate from the top to the nasal tip in the centre, then sideways; note any **crackling**.
- Firm digital pressure evaluates bony contours (difficult with gross edema). After intranasal cleaning, ascertain fresh bleeding or CSF leak.
- **Intercanthal distance** between the innermost portions of the medial canthi is measured. **Naso-orbitoethmoid injuries** frequently spread the nasal bones and detach the medial canthal ligaments, giving **traumatic telecanthus (widening of the medial intercanthal distance)** `[p516]`.
- **TMJ**: evaluate function with the **index fingers on the preauricular area or in the external auditory meatus**; check all movements; then palpate the **posterior and inferior border of the mandible** for tenderness and step deformity `[p516-p517]`."""
            },
            {
                "title": "4. Cerebrospinal Fluid Rhinorrhea",
                "content": """(`OMS Reference` [p516])

> "The cerebrospinal fluid rhinorrhea can be seen in LeFort II and III maxillary fractures (fracture of the ethmoid, sphenoid, frontal bones with dural tear). Here the escape of CSF into the nose is the result of a dural tear associated with the fracture of the cribriform plate of the ethmoid bone." (`OMS Reference` [p516])

| Aspect | Detail |
|---|---|
| Course | May arrest spontaneously in the first few days or after reduction of the fracture |
| Risk | Dural tear: always a risk of **meningitis**, early or after a time lapse |
| Antibiotics | Cover is important; **penicillin does not cross the blood-brain barrier**; other antibiotics continued for **at least 48 hours after the leak has ceased** |
| Detection with blood | **Tram line pattern** on the face, **halo effect** on pillow or bed sheet (**ring test**): the viscous CSF forms a central circle rimmed by blood which diffuses to the edge |
| Handkerchief | CSF **will not stiffen** a handkerchief; secretions will |
| Taste | Characteristic **salty taste** in the nasopharynx |
| Biochemical | **Dextrostix** for glucose (CSF has higher glucose); protein is low in CSF (clear fluid may be CSF or serum from a clot) |
| Mucin | Nasal secretion contains **mucin but no sugar**; CSF contains **sugar but no mucin** |
| Care | **Semirecumbent position**; do not strain, sneeze or blow the nose (to minimise rise in intracranial pressure) |"""
            },
            {
                "title": "5. Intraoral Examination",
                "content": """**Intraoral inspection** `[p517]`:

- Restriction of oral opening, **gagging of the occlusion**, lacerations, ecchymosis, damage to teeth and/or alveolus.
- Blood clots with **foetid odor**; buccal and lingual sulci for wound, ecchymosis or **sublingual hematoma**.
- Loose teeth, grossly disturbed alignment; **check occlusion**; any **break or step deformity in the dental arches**; palatal mucosa for tear or bleeding.

**Intraoral palpation** `[p517]`:

- Buccal and lingual sulci for **tenderness, alteration in contour, crepitus, tooth mobility**.
- Palpate the mandible **bimanually** to elicit **abnormal mobility**.
- **Maxillary mobility**: stabilise the head with pressure over the **forehead** with one hand; with the **thumb and forefinger** of the other hand grasp the maxilla and apply firm pressure. **"Rock" the maxillary alveolar segments** to detect alveolar fractures or a split in the palate."""
            },
            {
                "title": "6. Radiological Examination",
                "content": """After careful clinical examination, refer for radiographs, supplemented by **CT** where available `[p517]`.

| Site | Minimum X-rays required `[p517]` |
|---|---|
| **Middle third of the face** | 15 degree and 30 degree **occipitomental view**; **submentovertex view**; **cranial PA view (skull)**; **lateral skull view**; **PA view, Waters position** |
| **Zygomaticomaxillary complex** | Occipitomental 15 and 30 degrees; PA view, Waters position; submentovertex projection; **tomography or CT of the orbit** |
| **Mandibular fractures** | **Orthopantomogram (OPG)**; **right and left lateral oblique views**; **PA view of the mandible**; **Towne's view for fractured condyles** |

The **occlusal view** for mandible or maxilla and **intraoral periapical views** of individual teeth may be required `[p517]`. All suspected fractures must be radiographed; it is diagnostic and also important medicolegal evidence `[p518]`."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Battle's sign?** Bruising behind the ear, suggesting a skull fracture `[p515]`.
* **Cranial nerves for the eye?** II, III, IV, VI; VII facial muscles; V mastication and sensation `[p515]`.
* **When is CSF rhinorrhea seen?** LeFort II and III fractures with a dural tear at the cribriform plate `[p516]`.
* **Which antibiotic does not cross the blood-brain barrier?** Penicillin `[p516]`.
* **Ring (halo) test?** Blood-CSF mixture forms a central circle rimmed by blood `[p516]`.
* **Biochemical test?** Dextrostix for glucose `[p516]`.
* **Traumatic telecanthus?** Widened medial intercanthal distance in naso-orbitoethmoid injury `[p516]`.
* **Maxillary mobility test?** Head stabilised on the forehead, maxilla grasped and rocked `[p517]`.
* **View for condyles?** Towne's view `[p517]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Palpation order?** *Back of head, forehead, midline, supraorbital and infraorbital rims, zygomatic bones and arch* `[p515]`.
* **Signs sought?** *Tenderness, step deformity, abnormal mobility, crackling* `[p515]`.
* **Handkerchief test?** *CSF does not stiffen it* `[p516]`.
* **Taste?** *Salty* `[p516]`.
* **Position and advice for CSF leak?** *Semirecumbent; no straining, sneezing or nose blowing* `[p516]`.
* **Antibiotics after CSF leak?** *At least 48 hours after it stops* `[p516]`.
* **Nasal secretion versus CSF?** *Secretion has mucin, no sugar; CSF has sugar, no mucin* `[p516]`.
* **TMJ examination?** *Index fingers in the preauricular area or external auditory meatus* `[p516]`.
* **Intraoral signs?** *Gagging of occlusion, sublingual hematoma, step deformity, foetid blood clots* `[p517]`.
* **Middle third films?** *Occipitomental 15 and 30, submentovertex, PA skull, lateral skull, Waters* `[p517]`.
* **Mandible films?** *OPG, lateral obliques, PA mandible, Towne's* `[p517]`."""
            },
            {
                "title": "Must-Draw Diagram: Examination Sequence and CSF Detection",
                "content": "Draw in exam: a flow from history through extraoral inspection, palpation, intraoral examination to radiographs; with a side box of the CSF tests (ring test, glucose, handkerchief, taste). View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "CSF versus Nasal Secretion and Blood",
                "headers": ["Feature", "CSF", "Nasal secretion"],
                "rows": [
                    ["Sugar", "Present (Dextrostix positive)", "Absent"],
                    ["Mucin", "Absent", "Present"],
                    ["Protein", "Little", "Not stated in the source"],
                    ["Handkerchief", "Does not stiffen", "Stiffens (secretions do)"],
                    ["Mixed with blood", "Central circle rimmed by blood (halo, tram line)", "Not stated in the source"],
                    ["Source", "OMS Reference [p516]", "OMS Reference [p516]"]
                ]
            }
        ],
        "must_draw": "Draw the sequence of examination (history, extraoral inspection and palpation, intraoral inspection and palpation, radiographs) and a box listing the CSF tests.",
        "viva_questions": [
            "How is the face prepared for examination? (Answer: Washed gently with warm saline or water, clots and scabs cleaned with cotton swabs, mouth irrigated; examined sequentially. [p515])",
            "What does extraoral inspection reveal? (Answer: Edema, ecchymosis, deformity, soft tissue wounds (measured), bleeding or CSF from nose and ear, periorbital edema, subconjunctival hemorrhage, Battle's sign. [p515])",
            "Which cranial nerves are assessed and how? (Answer: II, III, IV, VI by vision, ocular level, extraocular movements and pupils; VII facial muscles; V mastication and facial sensation. [p515])",
            "How is diplopia tested? (Answer: The patient follows the clinician's finger without moving the head and reports double vision. [p515])",
            "What is checked in the nose? (Answer: Speculum examination for laceration, septal deviation and hematoma, contour changes, epistaxis, CSF rhinorrhea. [p515])",
            "How is extraoral palpation done? (Answer: Both hands on each half of the face from the back of the head to forehead, midline, orbital rims, zygomatic bones and arch, noting tenderness, step deformity, mobility; nasal bridge for crackling. [p515])",
            "When does CSF rhinorrhea occur and why? (Answer: LeFort II and III fractures; dural tear with fracture of the cribriform plate of the ethmoid. [p516])",
            "How is CSF leak managed? (Answer: May arrest spontaneously or after reduction; antibiotic cover (not penicillin) for at least 48 hours after cessation; semirecumbent position; no straining, sneezing or nose blowing. [p516])",
            "How is CSF identified? (Answer: Ring or halo test and tram line pattern, handkerchief not stiffening, salty taste, Dextrostix glucose, low protein, sugar without mucin. [p516])",
            "What is traumatic telecanthus? (Answer: Widening of the medial intercanthal distance from naso-orbitoethmoid injury spreading the nasal bones and detaching the medial canthal ligaments. [p516])",
            "How is the TMJ examined? (Answer: Index fingers on the preauricular area or in the external auditory meatus while movements are checked; then palpate the posterior and inferior border of the mandible. [p516-p517])",
            "What is looked for intraorally? (Answer: Restricted opening, gagging of occlusion, lacerations, ecchymosis, sublingual hematoma, loose teeth, arch step deformity, palatal tear. [p517])",
            "How is maxillary mobility tested? (Answer: Head steadied by a hand on the forehead, maxilla grasped between thumb and forefinger and rocked to detect alveolar fracture or palatal split. [p517])",
            "List the minimum radiographs for midface, zygomaticomaxillary and mandibular fractures. (Answer: Midface: 15 and 30 degree occipitomental, submentovertex, PA skull, lateral skull, Waters. ZMC: occipitomental, Waters, submentovertex, orbital CT. Mandible: OPG, lateral obliques, PA mandible, Towne's. [p517])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 3
    {
        "id": "trauma_ch30_fracture_signs_principles_of_treatment",
        "title": "Fractures of the Jaw Bones: Signs and Symptoms, Principles of Treatment, Reduction (Closed and Open) and Immobilization",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "11 min read",
        "key_points": [
            "Fracture: a sudden break in the continuity of bone, complete or incomplete (OMS Reference, p517).",
            "Principal factors: dynamic factor (blow or impact; intensity and direction) and static factor (jaw; physiological age, physical condition, predisposing causes, anatomical weakness, muscle pull) (p517).",
            "Classical signs: history of injury, pain, abnormal mobility, bleeding, crepitus, deformity, ecchymosis and edema, loss of function, radiographic evidence (p517-p518).",
            "Principles: reduction, fixation, immobilization (p518).",
            "Closed reduction by manipulation (fresh fractures) or traction (intraoral elastic from arch bars; extraoral headgear); observe 12-24 hours; at 48 hours open reduction if occlusion is unsatisfactory (p518-p519).",
            "Immobilization: maxilla 3-4 weeks, mandible 4-6 weeks, condyle 2-3 weeks (to prevent TMJ ankylosis) (p520).",
            "IMF principle formulated after 1887; Gilmer (1887) revived intermaxillary wiring (p520)."
        ],
        "clinical_pearl": "Occlusion is the guide: in tooth-bearing regions reduce until the teeth interdigitate, then fix and immobilize; condylar fractures are immobilized for only 2-3 weeks because longer IMF risks TMJ ankylosis.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the clinical features and general principles of treatment of jaw fractures: reduction, fixation and immobilization.",
                     "Compare closed reduction and open reduction with rigid internal fixation."],
                    ["Signs and symptoms of fracture of the jaws.",
                     "Closed reduction: manipulation and traction.",
                     "Advantages and disadvantages of closed reduction.",
                     "Advantages and disadvantages of open reduction with rigid internal fixation.",
                     "Immobilization periods in jaw fractures."],
                    ["Define fracture.",
                     "What are the dynamic and static factors in fracture?",
                     "What are the aims of fracture treatment?",
                     "What is the immobilization period for a condylar fracture and why?",
                     "Who revived intermaxillary wiring?"])
            },
            {
                "title": "2. Definition and Factors in Fracture",
                "content": """> **Fracture:** "A fracture may be defined as a sudden break in the continuity of bone and it may be complete or incomplete." (`OMS Reference` [p517])

**Principal factors** `[p517]`:

1. The **dynamic factor** (blow or impact): characterised by the intensity of the blow and its direction. **Light blow**: simple or incomplete fracture. **Heavy impact**: compound, comminuted fractures with displacement. **Direction** decides the location of the fracture.
2. The **static or stationary factor (jaw)**, physiological age: in **younger children** the bone is resilient and trauma may lead to **incomplete fracture**; in **athletes** heavily calcified bones resist trauma to some extent. Physical condition, predisposing causes, **anatomical weakness** and **muscle pull** on the fragments are important considerations."""
            },
            {
                "title": "3. Classical Clinical Signs and Symptoms of Fracture of the Jaws",
                "content": """(`OMS Reference` [p517-p518])

| Sign | Detail |
|---|---|
| **History of injury** | To the area |
| **Pain** | Pain on movement at the site or remote from the injury suggests fracture |
| **Abnormal mobility** | Of dental arches or jaw bones, found manually, seen in jaw movement, or complained of by the patient |
| **Bleeding** | Active hemorrhage, hematoma or ecchymosis; later history of bleeding from mouth, nose (epistaxis), ear |
| **Crepitus** | Crackling, grating sound on palpation from friction of broken bones |
| **Deformity** | Obvious facial deformity depending on the degree and direction of impact, the direction of the fracture line and muscle pull |
| **Ecchymosis and edema** | Within a few hours, extraorally or intraorally |
| **Loss of function** | Mastication interfered; in **condylar fracture loss of transmitted movements**; speech and swallowing problems |
| **Radiographic evidence** | All suspected fractures radiographed: diagnostic aid, confirmation and medicolegal evidence |

The general classification discussed under mandibular fractures applies to any jaw fracture `[p518]`."""
            },
            {
                "title": "4. Basic Principles of Treatment and Aims",
                "content": """**Principles** `[p518]`: 1. **Reduction**: reestablishment of form, function and occlusion with minimum morbidity. 2. **Fixation**. 3. **Immobilization**.

**Aims** `[p518]`: satisfactory facial form; satisfactory functional occlusion; satisfactory post-treatment range of jaw movements; **no second surgery** for facial recontouring or malocclusion; **no bone grafting**.

> **Reduction:** "Restoration of the fractured fragments to their original anatomical position." (`OMS Reference` [p518])"""
            },
            {
                "title": "5. Closed Reduction (Manipulation and Traction)",
                "content": """**Closed reduction** is alignment **without visualization of the fracture line** (Table 30.3); no surgical intervention is needed; **occlusion of the teeth is the guiding factor**, and fractures in tooth-bearing areas are reduced by checking the final occlusion `[p518]`. It is achieved by **manipulation** or **traction**.

**Reduction by manipulation** `[p518]`: when fragments are adequately mobile **without much overriding or impaction** and the patient comes immediately (**fresh fractures**), digital or hand manipulation is used. Specially designed instruments grasp the fragments (**disimpaction forceps, bone-holding forceps**). Done under **LA with sedation or GA** (Figs 30.2A and B).

**Reduction by traction** `[p518-p519]`: **intraoral** and **extraoral** methods.

- **Intraoral traction**: prefabricated **arch bars** attached to the maxillary and mandibular dental arches by **interdental wiring**; fragments are subjected to **gradual elastic traction** by elastics from upper to lower arch bars in a definite manner and direction depending on the fracture line (Figs 30.3A and B).
- **Extraoral traction**: anchorage from the **intact skull**; various **head gears** connected to the arch bars by elastics and wires.
- The patient is encouraged to **open and close slowly** so the elastic traction functions, and kept on **analgesics** for smooth traction.
- Once proper occlusion is achieved, elastics are replaced by wires for **intermaxillary fixation or ligation (IMF or IML)**, also called **maxillomandibular fixation (MMF)**.
- Observe for **12-24 hours** after elastic traction; if satisfactory occlusion is **not achieved at 48 hours, open reduction** is opted for.

**Table 30.3: Advantages and disadvantages of closed reduction** `[p518]`

| Advantages | Disadvantages |
|---|---|
| Inexpensive | Cannot obtain absolute stability (contributing to nonunion and infection) |
| Only stainless steel wires needed (usually arch bars also) | Noncompliance from the patient due to long period of IMF |
| Easy availability, convenient | Difficult (liquid) nutrition |
| Short procedure, stable | Complete oral hygiene impossible |
| Gives occlusion some "leeway" to adjust itself | Possible temporomandibular joint sequelae (MPDS) |
| Generally easy, no great operator skill needed | Muscular atrophy and stiffness |
| Conservative, no need for surgical tissue damage | Denervation of muscles; alteration in fiber types |
| No foreign object or material left in the body | Myofibrosis |
| No operating room needed in most cases, outpatient treatment | Changes in temporomandibular joint cartilage |
| Callus formation (secondary bone healing) allows bridging of small bony gaps | Weight loss |
| | Irreversible loss of bite force |
| | Decrease range of motion of mandible |
| | Impaired pulmonary function, may be problematic for patient with premorbid pulmonary condition |
| | Risks of wounds to operators manipulating wires |"""
            },
            {
                "title": "6. Open Reduction and Rigid Internal Fixation (Table 30.4)",
                "content": """> "Surgical reduction allows visual identification of fractured fragments (Table 30.4)." (`OMS Reference` [p519])

**Table 30.4: Advantages and disadvantages of open reduction with rigid internal fixation** `[p520]`

| Advantages | Disadvantages |
|---|---|
| Early return to normal jaw function | Most obvious: need for an open surgical procedure |
| Normal nutrition | Significant operating room time |
| Normal oral hygiene after a few days | Prolonged anesthesia |
| Avoidance of airway problem | Expensive hardware |
| Can get absolute stability, promotes primary bone healing | Some risk to neuromuscular structures and teeth |
| Bone fragments re-approximated exactly by visualization | Need for secondary procedure to remove hardware |
| Avoids detrimental effects to muscles of mastication | "Unforgiving procedure": the rigidity of the plate means no manipulation is permissible |
| Does not require patient's compliance or supervision | Needs much operator skill, meticulous technique |
| Permits physical therapy early postsurgically | Directly compared to maxillomandibular fixation: higher frequency of malocclusion |
| Avoids IMF for patients with occupational benefits (lawyers, teachers, sales people, seizure disorders) | Higher frequency of facial nerve palsy |
| Helpful in special nutritional requirements (diabetics, alcoholics, psychiatric disorders, pregnancy) | Scarring (extraoral and intraoral) |
| Easy oral access (for example in intensive care unit patients) | Needs sophisticated material |
| Decreased patient discomfort, greater patient satisfaction | No bridging of small bone defect (absence of callus) |
| Less myoatrophy | |
| Decreased hospital time | |
| Substantial savings in overall cost of treatment | |
| Lower risk of major complications | |
| Lower infection rates, improved overall results | |
| Lower rate of malunion/nonunion | |"""
            },
            {
                "title": "7. Fixation and Immobilization",
                "content": """**Fixation** `[p519]`: after reduction, the fragments are fixed in their normal anatomical relationship to prevent displacement; devices may be internal or external.

- **Direct skeletal fixation**: (i) **direct external skeletal fixation**: device outside the tissues but inserted into the bone percutaneously (**bone clamps or pin fixation**); (ii) **direct internal skeletal fixation**: devices totally enclosed within the tissues uniting bone ends by direct approximation (**transosseous or intraosseous wiring, bone plating system**).
- **Indirect skeletal fixation**: control of fragments via the **denture-bearing area**, by **arch bars and IML**, or a **gunning splint** if edentulous; extraoral or intraoral.

**Immobilization** `[p520]`: the fixation device is retained to stabilise the reduced fragments until **clinical bony union**. Period depends on fracture type and bone:

| Fracture | Immobilization period |
|---|---|
| **Maxillary** | **3-4 weeks** sufficient |
| **Mandibular** | **4-6 weeks** |
| **Condylar** | **2-3 weeks** only, to prevent **ankylosis of the TMJ** |

Next steps: prevention of infection and gradual rehabilitation of function `[p520]`.

**Occlusion as guide** `[p520]`: in the teeth-bearing region, reduction is guided by checking occlusion, interdigitation of mandibular against maxillary teeth, then fixation and immobilization. The primary objective is to **restore structures to a normal position of function and contour**; the normal intermaxillary relation guides repositioning of the maxillary and zygomatic complex. To stabilise, an anchoring device is applied to each dental arch and **IMF** is carried out with wires or elastic bands; main methods: **dental wiring, arch bars and splints**.

**History of IMF** `[p520]`: reports of teeth ligated to one another go back **2500 years (Hippocrates)**; the practicable principle of IMF was formulated **after 1887**; **Gilmer (1887) revived intermaxillary wiring**, still very effective as the simplest method to apply.

**Choice of anchoring device** depends on type and site of fracture, number of teeth present and their periodontal status, and availability of the device. Devices can be fitted under **LA with or without sedation** before the surgical procedure to cut operating time; in multiple fractures or an extremely uncooperative patient, under **GA** at surgery `[p520]`."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Define fracture.** A sudden break in the continuity of bone, complete or incomplete `[p517]`.
* **Dynamic factor?** Blow or impact: intensity and direction `[p517]`.
* **Static factor?** The jaw: age, condition, predisposing causes, anatomical weakness, muscle pull `[p517]`.
* **Principles of treatment?** Reduction, fixation, immobilization `[p518]`.
* **Closed reduction guided by?** Occlusion of the teeth `[p518]`.
* **When open reduction after traction?** If occlusion is unsatisfactory at 48 hours `[p519]`.
* **Immobilization periods?** Maxilla 3-4 weeks, mandible 4-6 weeks, condyle 2-3 weeks `[p520]`.
* **Who revived IMF?** Gilmer (1887) `[p520]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Light blow gives?** *Simple or incomplete fracture* `[p517]`.
* **Heavy impact gives?** *Compound, comminuted fracture with displacement* `[p517]`.
* **Children?** *Resilient bone, incomplete fractures* `[p517]`.
* **Crepitus is?** *Grating sound from broken bones rubbing* `[p517]`.
* **Condylar fracture function loss?** *Loss of transmitted movements* `[p518]`.
* **Manipulation instruments?** *Disimpaction forceps, bone-holding forceps* `[p518]`.
* **Traction types?** *Intraoral (arch bars, elastics), extraoral (headgear)* `[p518-p519]`.
* **After elastic traction?** *Observe 12-24 hours; replace by wires; MMF* `[p519]`.
* **Direct fixation?** *External (bone clamps, pins), internal (wiring, plates)* `[p519]`.
* **Indirect fixation?** *Via denture-bearing area: arch bars, IML, gunning splint* `[p519]`.
* **Hippocrates?** *Ligated teeth 2500 years ago* `[p520]`."""
            },
            {
                "title": "Must-Draw Diagram: Principles of Fracture Treatment",
                "content": "Draw in exam: a flowchart reduction (closed: manipulation, traction; open) then fixation (direct, indirect) then immobilization (3-4, 4-6, 2-3 weeks) with the 48-hour decision for open reduction. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Closed Reduction versus Open Reduction with Rigid Internal Fixation",
                "headers": ["Feature", "Closed reduction (Table 30.3)", "Open reduction, rigid internal fixation (Table 30.4)"],
                "rows": [
                    ["Visualization", "None; occlusion guides", "Direct visualization of fragments"],
                    ["Stability", "Cannot obtain absolute stability", "Absolute stability, primary bone healing"],
                    ["Jaw function and nutrition", "Long IMF; liquid diet; poor hygiene; weight loss", "Early jaw function, normal nutrition, hygiene after a few days"],
                    ["Cost and setting", "Inexpensive, outpatient, simple", "Expensive hardware, operating room, prolonged anesthesia"],
                    ["Complications", "TMJ sequelae, myofibrosis, muscle atrophy, reduced bite force", "Malocclusion, facial nerve palsy, scarring, second operation to remove hardware"],
                    ["Healing", "Callus, bridges small gaps", "No callus, no bridging of small defect"],
                    ["Source", "OMS Reference [p518]", "OMS Reference [p520]"]
                ]
            },
            {
                "title": "Immobilization Periods",
                "headers": ["Fracture", "Period", "Reason"],
                "rows": [
                    ["Maxillary", "3-4 weeks", "Sufficient for union"],
                    ["Mandibular", "4-6 weeks", "Varies with type and bone"],
                    ["Condylar", "2-3 weeks", "Prevention of TMJ ankylosis"],
                    ["Source", "OMS Reference [p520]", ""]
                ]
            }
        ],
        "must_draw": "Draw a flowchart of reduction (closed by manipulation or traction, open), fixation (direct, indirect) and immobilization, with the immobilization period for maxilla, mandible and condyle.",
        "viva_questions": [
            "Define fracture and name the principal factors. (Answer: A sudden break in the continuity of bone, complete or incomplete; the dynamic factor (blow) and the static factor (jaw). [p517])",
            "How does the dynamic factor determine the fracture? (Answer: Light blow gives simple or incomplete fracture, heavy impact gives compound comminuted displaced fracture, and direction decides the location. [p517])",
            "How does the static factor modify it? (Answer: Children have resilient bone and incomplete fractures; athletes' calcified bone resists; physical condition, predisposing causes, anatomical weakness and muscle pull matter. [p517])",
            "List the classical signs and symptoms of jaw fracture. (Answer: History of injury, pain, abnormal mobility, bleeding, crepitus, deformity, ecchymosis and edema, loss of function, radiographic evidence. [p517-p518])",
            "State the principles and aims of treatment. (Answer: Reduction, fixation, immobilization; aims: satisfactory facial form, functional occlusion, jaw movements, no second surgery, no bone grafting. [p518])",
            "Define reduction. (Answer: Restoration of the fractured fragments to their original anatomical position. [p518])",
            "What is closed reduction? (Answer: Alignment without visualization of the fracture line, without surgery, guided by occlusion; by manipulation or traction. [p518])",
            "When is manipulation used? (Answer: When fragments are adequately mobile without much overriding or impaction in fresh fractures, with disimpaction or bone-holding forceps under LA with sedation or GA. [p518])",
            "Describe intraoral and extraoral traction. (Answer: Intraoral: arch bars with interdental wiring and elastics from upper to lower arch; extraoral: head gear anchored on the intact skull connected to arch bars by elastics and wires. [p518-p519])",
            "What happens after traction? (Answer: Elastics replaced by wires for IMF once occlusion is right; observe 12-24 hours; if occlusion is unsatisfactory at 48 hours, open reduction. [p519])",
            "List the advantages and disadvantages of closed reduction. (Answer: See Table 30.3: inexpensive, simple, callus healing; but no absolute stability, long IMF, poor hygiene and nutrition, TMJ sequelae, muscle atrophy, myofibrosis, weight loss. [p518])",
            "List the advantages and disadvantages of open reduction with rigid fixation. (Answer: See Table 30.4: early function, absolute stability, normal nutrition and hygiene, lower infection and nonunion; but surgery, theatre time, expensive hardware, malocclusion, nerve palsy, scarring, second operation. [p520])",
            "Distinguish direct and indirect skeletal fixation. (Answer: Direct: external (bone clamps, pins) or internal (wiring, plates); indirect: via the denture-bearing area using arch bars, IML or gunning splint. [p519])",
            "What are the immobilization periods and why is the condylar one short? (Answer: Maxilla 3-4 weeks, mandible 4-6 weeks, condyle 2-3 weeks to prevent TMJ ankylosis. [p520])",
            "What is the history of IMF? (Answer: Teeth ligated since Hippocrates 2500 years ago; practicable principle formulated after 1887; Gilmer revived intermaxillary wiring in 1887. [p520])"
        ]
    },
]
