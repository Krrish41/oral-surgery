# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 12, Maxillary Sinus
Chapter 41: Management of Maxillary Sinus Afflictions (OMS Reference, PDF pages 825-847), part B

5. Acute maxillary sinusitis
6. Chronic maxillary sinusitis and surgical drainage
7. Oroantral communication and fistula: definition and etiology
8. Symptoms, signs, confirmation and sequelae
9. Management of communication and fistula
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.sinus_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "sinus_ch41_acute_sinusitis",
        "Acute Maxillary Sinusitis: Signs, Symptoms, Investigations and Management",
        "14 min read",
        [
            "May be suppurative or non-suppurative (catarrhal) inflammation of the antral mucosa (OMS Reference, p832).",
            "Pain is constant and throbbing, worse on bending down, and worse in the morning and evening (p832).",
            "Water's view (OM 15 degrees) is the most valuable radiograph (p832).",
            "Antral regimen for at least 5-7 days: rest, fluids, oral hygiene, antimicrobials, decongestants, mucolytics, analgesics (p832-p833).",
            "Erythromycin 250-500 mg 6 hourly or amoxicillin 250-500 mg 8 hourly for 5 days (p832).",
        ],
        "Treat the ostium as much as the bug: decongestant drops and steam reopen drainage.",
        (
            ["Describe the clinical features, investigations and management of acute maxillary sinusitis."],
            ["Antral regimen.", "Clinical features of acute maxillary sinusitis.", "Nasal decongestants."],
            ["Which radiograph is most valuable?", "What is the dose of amoxicillin?", "How is benzoin inhalation given?"],
        ),
        [
            ("Definition and Signs", """(`OMS Reference` [p832])

> **Acute maxillary sinusitis:** "Acute maxillary sinusitis may be suppurative or nonsuppurative (Catarrhal) inflammation of the antral mucosa."

**Extraoral**

1. Tenderness over the cheek.
2. Anaesthesia of the cheek in the infraorbital distribution.
3. Severe infection may give mild swelling of the cheek.

- Percussion of maxillary teeth related to the sinus shows tenderness.

**Intraoral**

1. Oroantral fistula with or without a polypoid mass extruding into the socket.
2. **Fetor oris**, especially when blowing the nose.
3. Pus discharging from the fistula into the mouth (prevented if polyps obstruct the opening).

**Anterior rhinoscopy:** pus draining downwards; oedema and erythema of mucosa; pus flowing onto the inferior turbinate."""),
            ("Symptoms", """(`OMS Reference` [p832])

- History of a **cold 3-4 days** before the attack; nasal blocking after rhinitis.
- Thick, mucopurulent, foul, discoloured nasal discharge.
- Postnasal discharge with constant throat clearing and cough, which may lead to **pharyngitis**.

1. Heavy feeling in the head.
2. Constant throbbing pain in the upper cheek or entire side of the face, worse on **bending down**, more severe **morning and evening**.
3. Related maxillary teeth may be painful; tooth pain often precedes cheek pain.
4. Unilateral foul nasal discharge, more profuse with the head lowered.
5. Unilateral nasal obstruction; the ostium may be occluded.
6. Mild constitutional symptoms: chills, fever, sweating, nausea, difficulty in breathing; anorexia from swallowed pus."""),
            ("Special Examinations and Radiography", """(`OMS Reference` [p832])

- **Transillumination:** confirms opacity on the affected side; sinuses full of pus do not transmit light.
- **Fiberoptic light probe:** intense light without production of heat.
- **Water's view (OM 15 degrees)** is the most valuable radiograph.
    - **Acute sinusitis:** uniform opacity, sometimes a fluid level.
    - **Chronic sinusitis:** pansinusitis, fluid level and thickened lining."""),
            ("Antral Regimen: Antimicrobials and Decongestants", """(`OMS Reference` [p832])

**Classical antral regimen:** bed rest, plenty of fluids, oral hygiene; for at least **5-7 days**.

| Antimicrobial | Dose |
|---|---|
| Macrolide: erythromycin | 250-500 mg 6 hourly for 5 days |
| Broad spectrum: amoxicillin | 250-500 mg 8 hourly for 5 days |

**Decongestants** reduce the excessive vascularity of the lateral nasal wall and so improve the opening of the ostium.

1. Nasal drops or sprays, e.g. **ephedrine sulfate 0.5-1%** in normal saline, **6 hourly**.
2. **Xylometazoline hydrochloride 0.1%.**

- They shrink swollen mucosa and reduce discharge; the ostium may open and allow free ciliary drainage.

Note: the management section for oroantral fistula later gives ephedrine drops 0.5% every 2-3 hours (p839). Both figures are from the source."""),
            ("Mucolytics, Steam Inhalation and Analgesics", """(`OMS Reference` [p833])

- **Mucolytic agents** lower viscosity: volatile oil preparations, benzoin tincture, camphor, menthol, chlorbutol, or simple steam inhalation every **8 hourly**.
- **Benzoin inhalation:** 2-3 tablespoons of benzoin tincture in a bowl of steaming water for **5-10 minutes, 3-5 times a day**, followed **10 minutes later** by 1-2 decongestant drops in each nostril.
- Purpose: maintains or improves ciliary drainage through the ostium; thins mucus and discharge; lays an antiseptic blanket over the lining.
- **NSAIDs:** aspirin, paracetamol, ibuprofen."""),
        ],
        [("Acute and chronic radiographic picture", ["Type", "OM view"], [["Acute", "Uniform opacity, may show fluid level"], ["Chronic", "Fluid level, thickened lining, polyps"]])],
        "a flow chart of the antral regimen: rest and fluids, antimicrobial, decongestant, steam inhalation, analgesic.",
        [
            ("What are the two forms of acute inflammation?", "Suppurative and non-suppurative (catarrhal)"),
            ("Which nerve distribution may be anaesthetic?", "Infraorbital"),
            ("What history precedes an acute attack?", "A cold 3-4 days before"),
            ("When is the pain worse?", "On bending down, and in the morning and evening"),
            ("What does percussion of related teeth show?", "Tenderness"),
            ("What does anterior rhinoscopy show?", "Pus draining, oedematous red mucosa, pus on the inferior turbinate"),
            ("Which radiograph is most valuable?", "Water's view, OM 15 degrees"),
            ("How long is the antral regimen?", "At least 5-7 days"),
            ("Give the erythromycin dose.", "250-500 mg 6 hourly for 5 days"),
            ("Give the amoxicillin dose.", "250-500 mg 8 hourly for 5 days"),
            ("Name two decongestants with strengths.", "Ephedrine 0.5-1% and xylometazoline 0.1%"),
            ("How is benzoin inhalation given?", "2-3 tablespoons in steaming water, 5-10 minutes, 3-5 times a day"),
            ("Why give decongestants?", "To shrink mucosa and open the ostium"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "sinus_ch41_chronic_sinusitis",
        "Chronic Maxillary Sinusitis and Surgical Drainage of the Antrum",
        "14 min read",
        [
            "Causes: persistent dental focus, chronic rhinitis, chronic frontal or ethmoidal infection, allergy (OMS Reference, p833).",
            "Cacosmia is a fetid odour with bad taste in the mouth; the condition may be silent except in acute exacerbations (p833).",
            "Transition to the chronic form occurs after 2 weeks; delay worsens the prognosis (p833).",
            "A displaced tooth or root must be retrieved before any other treatment (p833).",
            "Surgical drainage: trocar and cannula below the inferior turbinate through the thin medial wall (p834).",
        ],
        "Eradicate the dental cause as well: a socket or communication that stays infected keeps the sinusitis going.",
        (
            ["Discuss the etiology, pathology, diagnosis and management of chronic maxillary sinusitis."],
            ["Chronic maxillary sinusitis.", "Surgical drainage of the maxillary sinus."],
            ["What is cacosmia?", "Name the irreversible mucosal changes."],
        ),
        [
            ("Etiology, Pathophysiology and Clinical Features", """(`OMS Reference` [p833])

**Causes:** persistent dental focus, chronic rhinitis, chronic infection in the frontal or ethmoidal sinuses, allergic conditions and others.

**Pathophysiology**

- Mucosa may undergo **hyperplasia or atrophy**.
- Multiple **polyps**, or degeneration of epithelium with loss of cilia.
- Oedema of the ostium causes complete blocking, so drainage fails.

**Clinical features**

- Sometimes asymptomatic.
- Pain and tenderness over the antrum usually in acute exacerbations.
- Unilateral foul discharge through the posterior nares.
- **Cacosmia:** a fetid odour with bad taste in the mouth."""),
            ("Diagnosis", """(`OMS Reference` [p833])

- **History:** (1) repeated attacks of acute mucopurulent rhinitis; (2) long-standing nasal or postnasal discharge.
- **Anterior rhinoscopy:** nasal congestion, mucopurulent material in the middle meatus.
- **Oropharynx:** descending pharyngeal exudate.
- An obvious oroantral fistula may be present.
- A polypoidal mass may prolapse into the mouth as a lump.
- **Transillumination:** radiopacity on the affected side.
- **Radiography:** fluid level; thickened lining; opaque air space that may enclose polyps with mucosal thickening; outline of a tooth or root if present."""),
            ("Management", """(`OMS Reference` [p833])

- Eradicate the related dental cause. If due to chronic periapical infection, **extract the tooth and close the socket surgically and completely** (risk of oroantral fistula).
- If a communication already exists and the clot fails to organize and the socket gets infected, chronic sinusitis persists.

**Factors to consider in chronic sinusitis or oroantral fistula**

- The longer treatment is deferred, the greater the inflammatory change in the lining.
- Transition to the chronic form occurs after **2 weeks**; the condition is then curable, but late treatment worsens the prognosis.
- Irreversible changes: mucosal thickening, polyposis, **marked fibrosis, squamous metaplasia, destruction of mucus secreting elements**; the ciliated scavenger epithelium is destroyed and the antrum becomes a factory of massive mucus.
- Chronicity has grades: it is not justified to call a case irreversible unless all conservative measures have been tried; patients with familial vasomotor or allergic rhinitis are likely to develop irreversible disease.
- A foreign body (tooth or root) must be **retrieved first**; remove antral polyps too; irrigate gently and close; give antibiotic, decongestant and analgesics.
- Chronic pyogenic sinusitis after an oroantral fistula needs **surgical closure of the fistula** and removal of polyps."""),
            ("Antral Lavage before Closure", """(`OMS Reference` [p833-p834])

If the antrum is full of pus before surgery:

1. Irrigate daily **through the fistula** with warm normal saline or betadine.
2. If needed, enlarge the fistulous orifice surgically for efficient lavage.
3. When washouts are clear, repair the fistula with routine postoperative measures.

- Where there is no fistula but chronic sinusitis does not respond to conservative measures, consider **surgical drainage**."""),
            ("Procedure for Surgical Drainage (Fig. 41.9)", """(`OMS Reference` [p834])

1. Cotton wool with topical anaesthetic ointment is placed along the nasal floor against the lateral wall near the inferior turbinate.
2. A sharp **trocar and cannula** is passed along the floor of the nose **inferior to the inferior turbinate**.
3. The thin medial wall of the antrum is punctured.
4. The trocar is withdrawn and pus drained under pressure through the suction tip.
5. Irrigate daily with warm saline till symptoms settle."""),
        ],
        [("Reversible and irreversible", ["Stage", "Lining"], [["Early (under 2 weeks)", "Inflamed, recovers"], ["Chronic", "Fibrosis, squamous metaplasia, polyps, lost cilia"]])],
        "a trocar and cannula entering the antrum through the inferior meatus below the inferior turbinate.",
        [
            ("Name the causes of chronic maxillary sinusitis.", "Dental focus, chronic rhinitis, frontal or ethmoidal infection, allergy"),
            ("What mucosal changes occur?", "Hyperplasia or atrophy, polyps, loss of cilia"),
            ("What is cacosmia?", "Fetid odour with bad taste in the mouth"),
            ("When is pain felt?", "Usually only in acute exacerbations"),
            ("What does rhinoscopy show?", "Congestion and mucopus in the middle meatus"),
            ("When does the disease become chronic?", "After about 2 weeks"),
            ("Name irreversible changes.", "Fibrosis, squamous metaplasia, destruction of mucous elements, polyposis"),
            ("What must be done first with a root in the antrum?", "Retrieve the foreign body"),
            ("What is used to irrigate?", "Warm normal saline or betadine"),
            ("Where is the drainage puncture made?", "Below the inferior turbinate through the thin medial wall"),
            ("Which instrument is used?", "Sharp trocar and cannula"),
            ("How often is irrigation done?", "Daily until symptoms settle"),
            ("Who tends to get irreversible disease?", "Those with familial vasomotor or allergic rhinitis"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "sinus_ch41_oaf_definition_etiology",
        "Oroantral Communication and Fistula: Definition and Etiology",
        "13 min read",
        [
            "Perforation: unnatural communication between oral cavity and sinus; fistula: an epithelialized, pathological, unnatural communication (OMS Reference, p834).",
            "Commonest cause: inadvertent opening during extraction of a maxillary tooth (p834).",
            "Breaking the palatal root of the upper first molar most often creates the communication (p834).",
            "Solitary posterior teeth, impacted teeth, apicoectomy and blind root retrieval are high risk (p834-p835).",
            "Other causes: trauma, surgery, malignancy, osteomyelitis, syphilis, implant dentures (p834-p835).",
        ],
        "Communication is the fresh hole; fistula is the same hole once it has an epithelial lining.",
        (
            ["Define oroantral fistula. Describe its etiology, clinical features and management."],
            ["Etiology of oroantral fistula.", "Difference between oroantral communication and fistula."],
            ["What is the commonest cause?", "Which root most often causes it?"],
        ),
        [
            ("Definitions", """(`OMS Reference` [p834])

> **Oroantral perforation:** "An oroantral perforation is an unnatural communication between the oral cavity and maxillary sinus."

> **Oroantral fistula:** "An oroantral fistula is an epithelialized, pathological, unnatural communication between these two cavities."

- The proximity of the maxillary **second premolar and first molar** to the antrum is of great importance.
- The antral cavity may dip between the roots of the molars, leaving **no bone** between roots and lining."""),
            ("Causes (List)", """(`OMS Reference` [p834])

1. Extraction of teeth.
2. Destruction of part of the sinus floor by periapical lesions.
3. Perforation of floor and membrane by injudicious instrumentation.
4. Forcing a tooth or root into the sinus during attempted removal.
5. Extensive trauma to the face.
6. Surgery of the sinus; removal of large cystic lesions encroaching on it.
7. Chronic infection of the sinus, such as osteomyelitis.
8. Teratomatous destruction of the maxilla, such as **gumma** involving the palate.
9. Infected maxillary implant dentures.
10. Malignant diseases, such as malignant granuloma."""),
            ("Extractions", """(`OMS Reference` [p834-p835])

- **Most common cause:** inadvertent opening of the sinus during extraction of a maxillary tooth.
- Apices of canines, premolars and molars may be close to the floor, or intrude into the cavity, separated only by the lining.
- A root may lose its lamina dura from chronic periapical infection, leaving the apex in direct contact with the lining.
- Rarely, extraction of teeth with periapical disease (acute abscess, chronic granuloma, periapical sclerosis) risks perforation.
- Paradoxically, the **palatal root of the maxillary first molar**, broken during extraction, brings about the most frequent communication.
- A **conical maxillary third molar** grasped with forceps may slip into the antrum with fracture of the tuberosity.
- A previous history of fistula calls for careful radiological assessment of the remaining upper posterior teeth.
- Forceps extraction of **solitary isolated posterior teeth** in an edentulous arch also risks disrupting the floor."""),
            ("Surgical Removal, Instrumentation and Trauma", """(`OMS Reference` [p835])

- Surgical removal of impacted teeth (maxillary third molar, supernumerary), submerged or geminated teeth, hypercementosis or divergent roots: the likely event is **tuberosity fracture**.
- **Apicoectomy** on roots adjoining the sinus lining.
- **Blind instrumentation** without adequate exposure to retrieve retained apices may displace the root into the sinus.
- **Facial trauma:** extensive middle third injury, especially missiles or sharp objects driven through the mouth; gunshot wounds may leave huge defects."""),
            ("Surgery, Tumours and Systemic Causes", """(`OMS Reference` [p835])

**Operations leading to large fistulae**

- Partial maxillectomy for malignancy or antral neoplasm (removes alveolus, part of palate, antral and medial walls).
- Surgery of a large abscess or maxillary cyst.
- Wrong diagnosis: marsupialization of defects in the alveolar antral wall.
- Poorly planned Caldwell-Luc incision (the canine fossa opening heals if the incision lies on sound bone).
- Zygomatic complex fractures with orbital floor supported by an antral pack brought out through the buccal sulcus: the orifice may fail to heal.

**Malignant tumours** produce communication by (1) penetrating the lateral walls into the mouth, or (2) eroding the floor; tumours of the upper jaw may similarly extend into the sinus.

**Osteomyelitis** of the maxilla is rare unless (1) there is systemic disease (leukaemia, diabetes, uraemia from kidney disorders), (2) the region has been irradiated, or (3) severe osteitis with bone loss.

**Syphilis:** (1) gumma of the palate destroys bone and may give an extensive fistula; (2) congenital syphilis: secondary and tertiary lesions of the nose may extend into the mouth.

**Implant dentures** may destroy the antral floor considerably; this can be avoided by a **sinus lift** operation."""),
        ],
        [("Communication versus fistula", ["Point", "Communication (perforation)", "Fistula"], [["Lining", "Not epithelialized", "Epithelialized"], ["Age", "Fresh", "Established"], ["Hallmarks", "5 Es", "5 Ps"]])],
        "a section through an upper molar socket showing a fresh communication beside an epithelialized fistulous tract.",
        [
            ("Define oroantral perforation.", "An unnatural communication between the oral cavity and maxillary sinus"),
            ("Define oroantral fistula.", "An epithelialized, pathological, unnatural communication between the two cavities"),
            ("What is the commonest cause?", "Extraction of a maxillary tooth"),
            ("Which root most often causes it?", "Palatal root of the upper first molar"),
            ("Which teeth are of greatest importance by proximity?", "Second premolar and first molar"),
            ("How does a third molar cause it?", "A conical tooth slips into the antrum with tuberosity fracture"),
            ("Why is a solitary posterior tooth risky?", "Forceps extraction may disrupt the sinus floor"),
            ("Why does loss of lamina dura matter?", "The apex lies directly against the lining"),
            ("Name a systemic cause related to syphilis.", "Gumma of the palate"),
            ("When is maxillary osteomyelitis likely?", "Systemic disease, irradiation or severe osteitis with bone loss"),
            ("Which operation avoids floor destruction by implant dentures?", "Sinus lift"),
            ("What trauma gives the largest defects?", "Gunshot wounds"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "sinus_ch41_oaf_clinical_features",
        "Oroantral Communication and Fistula: Symptoms, Signs, Confirmation and Sequelae",
        "14 min read",
        [
            "Fresh communication, 5 Es: escape of fluids, epistaxis, escape of air, enhanced column of air, excruciating pain (OMS Reference, p835).",
            "Established fistula, 5 Ps: pain (now negligible), persistent purulent discharge, postnasal drip, possible systemic toxaemia, popping out of an antral polyp (p835-p836).",
            "Nose blowing test confirms patency; never probe a recent extraction site (p837).",
            "A perforation over 4 mm wide or a socket over 5 mm deep is likely to persist (p838).",
            "A narrow tract gives sinusitis; a wide one drains freely and may stay silent (p838).",
        ],
        "The pain disappearing is not healing: an established fistula is simply draining freely.",
        (
            ["Describe the signs, symptoms and diagnosis of oroantral communication and fistula."],
            ["5 Es of fresh oroantral communication.", "5 Ps of established oroantral fistula.", "Nose blowing test."],
            ["Why should a fresh defect not be probed?", "What is the fate of the clot?"],
        ),
        [
            ("Fresh Communication: the 5 Es", """(`OMS Reference` [p835])

1. **Escape of fluids** from mouth to nose on the side of extraction when rinsing or gargling (Fig. 41.10A: water regurgitating through the nostril).
2. **Epistaxis (unilateral):** blood in the sinus escaping through the ostium; with or without frothing at the nostril.
3. **Escape of air** from mouth to nose on sucking, inhaling, drawing on a cigarette or puffing the cheeks (inability to blow the cheeks; air passes into the mouth on sucking).
4. **Enhanced column of air:** altered vocal resonance and change in voice.
5. **Excruciating pain** around the affected sinus as local anaesthesia wears off."""),
            ("Established Fistula: the 5 Ps", """(`OMS Reference` [p835-p836])

1. **Pain:** once dominant, now negligible, as the fistula lets fluid escape freely.
2. **Persistent**, purulent or mucopurulent, foul, **unilateral** nasal discharge, especially with the head lowered; foul taste and smell.
3. **Postnasal drip:** trickling down the pharynx; swallowing gives an unpleasant taste, with nocturnal cough, hoarseness, earache or catarrhal deafness.
4. **Possible sequelae of systemic toxaemia:** fever, malaise, morning anorexia, frontal and parietal headache; in extreme cases anosmia and cacosmia.
5. **Popping out of an antral polyp:** chronic infection leads to a long-standing fistula that may be blocked by a **bluish red** polyp extruding through it (Figs 41.11A and B)."""),
            ("Fate of the Clot and Persistence", """(`OMS Reference` [p836])

- After simple extraction with penetration of the antrum, a clot occludes the oral end; it usually organizes and heals uneventfully.
- Infection of the clot (from existing periapical infection, maxillary sinusitis or alveolar osteitis) recreates the fistula: the clot disintegrates and the communication becomes patent.
- The clot may be dislodged and blown into the mouth by violent nose blowing, or washed away by vigorous rinsing.
- **Persistence** allows food, chewing gum, fluids, impression material, dressings and packs into the antrum, causing acute or subacute exacerbation of sinusitis."""),
            ("Physical Signs of a Recent Communication", """(`OMS Reference` [p836-p837])

Signs are divided into (1) those immediately after formation and (2) those of an established fistula.

- Surgery near the sinus, such as extraction of maxillary posterior teeth.
- Extraction needing more force, or even a straightforward one where **part of the bony antral floor comes away on the roots**: examine the socket for a tear of the lining.
- A molar root that **disappears** as soon as an elevator is applied: displaced into the sinus, with a coexistent communication.
- Attempted extraction of a partially erupted upper third molar, especially with conical roots, displacing it into the sinus."""),
            ("Confirming the Communication", """(`OMS Reference` [p837])

- A large fistula is seen on inspection.
- **Nose blowing test:** compress the anterior nares and ask for gentle blowing with the mouth open; the raised intranasal pressure gives a **whistling sound** as air passes, and air bubbles, blood or pus may appear at the oral orifice.
- A **wisp of cotton wool** held below the alveolar opening is deflected by the air stream.
- A suspected defect at a recent extraction site **must not be explored with an instrument**: it may break down the clot and seal and produce a fistula."""),
            ("Signs of Established Fistula and of Sinusitis", """(`OMS Reference` [p837-p838])

**Early signs** (clot disintegrated, breach stays patent): (1) from infection; (2) forceful nose blowing; (3) excessive rinsing.

**Late signs and symptoms:** (1) sinusitis and rhinitis; (2) escape of air or fluid through the nostril; (3) a lump (polyp).

**On examination:** foul pus from the orifice (occlude the nose and ask the patient to blow); pus may not descend if polyps block the sinus orifice. Careful insertion of an instrument into the antrum pushes the mass aside and pus flows on blowing.

**Signs of acute sinusitis**

- Tenderness over the maxilla, especially infraorbital.
- Mild oedema of the cheek in the infraorbital soft tissues.
- Rarely referred earache, attributed to acute otitis media.
- Pain on percussion of related premolars and molars.
- Speculum: red, shiny, swollen mucosa around the ostium.
- Pus in the middle meatus, running over the inferior concha onto the nasal floor.
- Mucopurulent discharge trickling down the posterior pharyngeal wall.

**Chronic sinusitis with oroantral fistula:** impaired smell; foul mucopus under the middle concha or in the postnasal space; mild infraorbital tenderness.

**Intraoral:** descending postnasal mucopus; polyp herniating into the middle meatus; polyp prolapsing through the fistula.

- A large oral orifice with free drainage may stay asymptomatic; a narrow tract gives acute and chronic sinusitis."""),
            ("Possible Sequelae", """(`OMS Reference` [p838])

**A new fistula is likely to persist if:**

- Healing of the orifice is disturbed by (1) instruments or probing, (2) indiscriminate packing, (3) exploring the socket, (4) vigorous rinsing, (5) careless use of caustics or (6) haemostatic agents.
- Traumatic extraction causes (1) soft tissue loss or (2) gross damage to the gingival margins.
- Secondary infection of the extraction or pre-existing sinusitis.
- The perforation is **greater than 4 mm** in diameter or the socket depth **more than 5 mm**; forcible dislodgement of an infected clot through the floor.
- A denuded root of an adjacent tooth lies in the wall of the fistula.

**Lining intact despite broken bone:** act immediately and forbid strenuous nose blowing, which may rupture the lining and make a fistula.

**Displaced root:** may be extruded into the nasal passage, nasopharynx or larynx with **pulmonary inhalation** (posture, gravity); it may be sneezed out and swallowed. Foreign bodies may also drop into the mouth through the fistula and be spat out, swallowed or aspirated."""),
        ],
        [("5 Es versus 5 Ps", ["Fresh communication (5 Es)", "Established fistula (5 Ps)"], [["Escape of fluids", "Pain (negligible)"], ["Epistaxis", "Persistent purulent discharge"], ["Escape of air", "Postnasal drip"], ["Enhanced column of air", "Possible systemic toxaemia"], ["Excruciating pain", "Popping out of antral polyp"]])],
        "a two column chart of the 5 Es and 5 Ps.",
        [
            ("Name the 5 Es.", "Escape of fluids, epistaxis, escape of air, enhanced column of air, excruciating pain"),
            ("Name the 5 Ps.", "Pain, persistent purulent discharge, postnasal drip, possible systemic sequelae, popping out of an antral polyp"),
            ("Why does pain become negligible?", "The established fistula lets fluids escape freely"),
            ("Describe the nose blowing test.", "Compress nares, gentle blow with mouth open: whistle, bubbles, blood or pus at the socket"),
            ("What other simple test helps?", "Cotton wisp deflected by the air stream"),
            ("Why not probe a fresh defect?", "It breaks the clot and seal and creates a fistula"),
            ("What colour is the extruding polyp?", "Bluish red"),
            ("What diameter and depth favour persistence?", "More than 4 mm wide or socket more than 5 mm deep"),
            ("What recreates a fistula?", "Infection or dislodgement of the clot"),
            ("What on the roots warns of communication?", "Attached piece of bony antral floor"),
            ("What does a root vanishing under an elevator mean?", "Displacement into the sinus with a communication"),
            ("Which fistulae stay silent?", "Those with a large orifice draining freely"),
            ("What is the gravest risk of a dislodged root?", "Pulmonary inhalation"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "sinus_ch41_oaf_management",
        "Management of Oroantral Communication and Fistula: Timing, Supportive and Temporary Measures",
        "14 min read",
        [
            "Aims: protect the sinus, stop escape of fluids, eliminate antral disease, establish drainage through the inferior meatus (OMS Reference, p838).",
            "Ideal for a recent communication: immediate primary closure with antibiotic prophylaxis (p838).",
            "A tract present for more than 14 days is a chronic fistula (p838).",
            "After 24 hours, defer closure until the gingival edges are sound, about 3 weeks (p840).",
            "Whitehead's varnish: benzoin, storax, balsam of tolu and iodoform in ether (p839).",
        ],
        "Within 24 hours and clean: close it now. Infected edges: wait, treat, then close.",
        (
            ["Discuss the management of oroantral fistula."],
            ["Management of a fresh oroantral communication.", "Whitehead's varnish.", "Temporary measures before surgical closure."],
            ["When is a fistula called chronic?", "What dose of penicillin V is used?"],
        ),
        [
            ("Purpose and Early Cases", """(`OMS Reference` [p838])

**Purpose of closure**

1. Protect the sinus from oral flora.
2. Prevent escape of fluids and contents across the communication.
3. Eliminate existing antral pathology.
4. Establish drainage through the inferior meatus.

- A fistulous tract present for **more than 14 days** is a **chronic fistula**.

**Early cases (recent, no fistula yet)**

- **Ideal:** (1) immediate surgical repair to achieve primary closure, with (2) simultaneous antibiotic prophylaxis (Figs 41.12 and 41.13).
- Immediate closure: simple **reduction of the buccal and palatal socket walls** so that the buccal and palatal flaps coapt over the defect.
- A protective acrylic denture or splint keeps food out.

**Results depend on:** (1) skill and experience of the clinician, (2) surgical facilities, (3) whether a tooth or root is in the sinus.

- Under **GA** in the theatre, a tooth or root can be removed through the orifice, even if it needs slight enlargement.
- Under **LA** in the dental chair it is **not advisable to explore the antrum** to recover the tooth or root, and the patient may not consent.

**Procedures:** (1) complete closure of the socket by approximating buccal and palatal margins; (2) if required, (a) reduction of alveolar bone height, (b) relieving incisions, (c) referral to an oral and maxillofacial surgeon."""),
            ("Closure Figures: Dentulous Arch and Tuberosity Defect", """(`OMS Reference` [p839])

| Step | Dentulous arch (Figs 41.12A to C) | Large tuberosity defect (Figs 41.13A to C) |
|---|---|---|
| A | Incisions around the teeth and antral opening; relaxing incision on the palate | Large defect |
| B | Flaps raised; buccal and palatal alveolar walls reduced with rongeur | Buccal and lingual walls reduced to let flaps approximate |
| C | Interrupted sutures | Flaps sutured |"""),
            ("Supportive Measures", """(`OMS Reference` [p839])

**Antibiotics** prevent infection of the wound and control antral infection; choose by **culture and sensitivity**.

- Penicillin and derivatives until symptoms begin to subside: may start IV, then oral. **Penicillin V 250-500 mg six hourly** is adequate.
- Broad spectrum antibiotic if organisms are resistant.

**Nasal decongestants** (vasoconstrictor drops, sprays, inhalations) encourage drainage of pus, do not interfere with ciliary action, shrink the mucosa and aerate the sinus.

1. **Ephedrine drops 0.5%** every **2-3 hours**, instilled recumbent with the head inclined to the affected side.
2. **Steam inhalation** once the nose is clear after drops: helps drainage, thins mucus and pus, soothes.
3. **Benzoin and menthol:** a teaspoonful to a pint of hot (not boiling) water, inhaled for **10 minutes twice a day** with the head covered.

**Analgesics (NSAIDs)**

1. Aspirin 500 mg, 1-3 tablets 4 times daily.
2. Paracetamol 500 mg three times daily.
3. Ibuprofen 400 mg three times daily.

**Extra, not from the source:** 3 tablets of 500 mg aspirin four times daily is 6 g a day, above the usual adult maximum of about 4 g. Quote the book in an exam, but check a current formulary before prescribing."""),
            ("Temporary Measures before Closure", """(`OMS Reference` [p839])

**Why immediate repair with supportive measures is ideal:** (1) success is more likely, (2) infection unlikely, (3) easier to recover a displaced tooth or root.

**Risk of delay:** a root fragment moves to a less accessible part: tuberosity, recess, inter-radicular areas of molars or between the roots of one tooth (invaginations of the floor).

**Temporary measures:** (1) Whitehead's varnish pack, (2) denture plate.

- **Pack:** strip or ribbon gauze over the socket, secured with sutures and supported superficially by a **horizontal mattress** suture.
- **Denture plate:** when repair is deferred; a barrier to food. Cover the orifice with gauze or tulle gras, then a well fitting plate entirely covering the opening.

**Whitehead's varnish**

| Ingredient | Parts | Weight |
|---|---|---|
| Benzoin | 10 | 44 g |
| Storax | 7.5 | 33 g |
| Balsam of tolu | 5 | 22 g |
| Iodoform | 10 | 44 g |
| Solvent: ether | to 1 fl oz or 100 parts | |"""),
            ("Within 24 Hours and Delayed Cases", """(`OMS Reference` [p840])

**Seen within 24 hours with clean edges:** close immediately; antibiotics, nasal drops and inhalations. Without a displaced tooth or root, close with a **buccal flap under LA**. With displacement, immediate surgery in theatre under **GA**.

**Seen after 24 hours:** margins are often infected; defer closure until the gingival edges heal soundly, about **3 weeks**.

- Antibiotics, analgesics and decongestant as prophylaxis. **Killey and Kay:** many small fistulae heal with this alone.
- If there is purulent discharge, or acute or chronic sinusitis, irrigate the sinus gently with warm normal saline.

**Long duration (more than a month):** the tract is usually well epithelialized. Surgical closure is needed when (1) the patient presents 2-3 weeks after extraction, (2) complains of foul taste, (3) pus discharges into the mouth, increased by nose blowing.

**Management:** enlarge the fistula to establish drainage, irrigate daily with saline until clear, give supportive medication, and repair when the acute condition subsides."""),
        ],
        [("Management by time", ["When seen", "Action"], [["Within 24 h, clean", "Immediate closure"], ["After 24 h", "Defer about 3 weeks"], ["More than 14 days", "Chronic fistula"], ["More than a month", "Drain through fistula, irrigate, then repair"]])],
        "a time line: within 24 hours close; after 24 hours defer 3 weeks; long duration drain, irrigate and repair.",
        [
            ("What are the aims of closure?", "Protect sinus, stop escape of fluids, remove antral disease, drain through inferior meatus"),
            ("When is a fistula chronic?", "Present for more than 14 days"),
            ("What is ideal for a recent communication?", "Immediate primary closure with antibiotic prophylaxis"),
            ("How is simple immediate closure done?", "Reduce buccal and palatal walls and approximate the soft tissue"),
            ("Should the antrum be explored under LA in the chair?", "No"),
            ("What is done after 24 hours?", "Defer about 3 weeks until edges are sound"),
            ("Give the penicillin V dose.", "250-500 mg six hourly"),
            ("How are ephedrine drops used?", "0.5% every 2-3 hours, recumbent, head to the affected side"),
            ("Name two temporary measures.", "Whitehead's varnish pack and denture plate"),
            ("What are the contents of Whitehead's varnish?", "Benzoin 10, storax 7.5, balsam of tolu 5, iodoform 10 parts in ether to 100"),
            ("Which suture supports the pack?", "Horizontal mattress"),
            ("Which flap closes an early uncomplicated case?", "Buccal flap under LA"),
            ("What irrigates an infected sinus?", "Warm normal saline"),
        ],
    ),
]
