# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 12, Maxillary Sinus
Chapter 41: Management of Maxillary Sinus Afflictions (OMS Reference, PDF pages 825-847), part A

1. Anatomy, blood supply, nerve supply, growth, physiology and functions
2. Applied surgical anatomy
3. Clinical examination and radiology
4. Odontogenic sinusitis
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.sinus_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "sinus_ch41_anatomy_physiology",
        "Maxillary Sinus: Anatomy, Blood and Nerve Supply, Growth, Physiology and Functions",
        "12 min read",
        [
            "Described in 1651 by Nathaniel Highmore, hence the antrum of Highmore; it is the largest paranasal sinus (OMS Reference, p825).",
            "Average 3.5 (anteroposterior) x 3.2 (height) x 2.5 cm (width); volume 15-30 mL; ostium 3-6 mm opening into the middle meatus (p825).",
            "Pyramid: base is the lateral wall of the nose, apex points into the zygomatic process of the maxilla (p825).",
            "Lining is the schneiderian membrane: mucus secreting, pseudostratified, ciliated, columnar epithelium (p826).",
            "Adult size is reached by 15 years for oroantral fistula risk (p826); Table 41.1 gives adult size at 18 years (p826).",
        ],
        "The ostium sits high on the medial wall, so the antrum drains against gravity and depends on its cilia.",
        (
            ["Describe the surgical anatomy of the maxillary sinus and add a note on its functions."],
            ["Anatomy of the maxillary sinus.", "Nerve supply of the maxillary sinus.", "Growth of the maxillary sinus.", "Functions of the paranasal sinuses."],
            ["What is the antrum of Highmore?", "Where does the ostium open?", "What is the schneiderian membrane?"],
        ),
        [
            ("Introduction and Shape", """(`OMS Reference` [p825])

- First described in **1651** by **Nathaniel Highmore**, so it is also known as the **antrum of Highmore**.
- Two in number, one on either side of the maxilla; the **largest of the paranasal air sinuses**.
- They communicate with the other paranasal sinuses through the lateral wall of the nose.
- They may be identical or asymmetrical in size and shape.
- Average dimensions: about **3.5 (anteroposterior) x 3.2 (height) x 2.5 cm (width)** (Turner 1902).
- Volume **15-30 mL**. Ostium **3-6 mm** in diameter, opening into the **middle meatus**.
- Pyramidal in shape: a **base**, an **apex** and **four sides**.
    - Base: the lateral wall of the nose.
    - Apex: projects laterally into the zygomatic process of the maxilla; may extend into the zygomatic bone when the sinus is very large."""),
            ("Walls of the Pyramid", """(`OMS Reference` [p825])

| Wall | Formed by | Surgical significance |
|---|---|---|
| Roof | Thin orbital plate (floor of orbit) | Separates it from orbital contents; the **infraorbital canal** with its vessels and nerves runs along it |
| Anterior | Facial surface of the maxilla | Route of surgical entry |
| Posterior | Infratemporal surface of the maxilla | Separates the sinus from the infratemporal and pterygopalatine fossae; pierced by the **posterior superior alveolar nerves** going to the molars |
| Floor | Alveolar process of the maxilla and lateral hard palate | Carries the roots of premolars and molars |

**Coronal section, labelled parts (Fig. 41.2):** ethmoidal air cells, middle meatus, opening of the maxillary sinus, maxillary sinus, inferior meatus, inferior concha, middle concha, bulla ethmoidalis, superior concha.

**Paranasal sinuses (Fig. 41.1):** frontal sinus, ethmoid air cells, sphenoid sinus, maxillary sinus."""),
            ("Blood Supply and Lymphatics", """(`OMS Reference` [p826])

- **Arteries** pierce the bone and come from the **facial, maxillary, infraorbital and greater palatine** arteries.
- **Veins** accompany the arteries and drain into the anterior facial vein and then to the **pterygoid plexus**.
- **Lymphatics** drain through the infraorbital foramen or through the ostium, then to the **submandibular and deep cervical** nodes."""),
            ("Nerve Supply", """(`OMS Reference` [p826])

- **Last (1959):** superior dental nerves (anterior, middle and posterior) and the **greater palatine** nerve, all branches of the **maxillary division** of the trigeminal nerve.
- Their pathways matter surgically: they can be damaged during surgery on the anterior and posterior walls of the antrum.
- **Anterior superior dental nerve:** leaves the infraorbital nerve about **15 mm from the infraorbital foramen** and courses down the anterior wall.
- **Middle superior dental nerve:** probably present in **more than 50%**; when present it arises from the lateral aspect of the infraorbital nerve.
- **Harrison (1971):** it may run in the posterior, lateral or anterior wall of the antrum.
- **Posterior superior dental nerve (Harrison):** two main offshoots.
    - The superior branch tunnels the lateral wall of the antrum and runs at the level of the malar tuberosity.
    - The larger inferior branch lies below and courses parallel to the transverse facial part of the anterior nerve."""),
            ("Embryology: Growth of the Sinus", """(`OMS Reference` [p826])

In early stages the sinus is **high in the maxilla**; it later grows downward by **pneumatization**.

**Table 41.1: Stages of growth of the maxillary sinus**

| Time | Growth | Shape |
|---|---|---|
| 3/12 IU | Outpouching in middle meatus | not given |
| Birth | Tubular: 2 cm x 1 cm x 1 cm | blank |
| (no age printed) | 3 mm per year x 2 mm x 2 mm | Tubular |
| 9 years | 60% of adult size | Ovoid |
| 12 years | Antral floor parallels nasal floor | not given |
| 18 years | Adult size | Pyramidal |

- Expansion normally **ceases after eruption of the permanent teeth**.
- Occasionally the sinus pneumatizes further after removal of maxillary posterior teeth and extends into the residual alveolar process.
- In adults the apices of posterior teeth may extend into the sinus cavity."""),
            ("Physiology and Functions", """(`OMS Reference` [p826])

> "The sinuses are lined by respiratory epithelium; namely, the mucus secreting; pseudostratified, ciliated, columnar epithelium. It is also known as schneiderian membrane."

**Mucociliary mechanism:** removes particulate matter and bacteria; cilia move mucus and debris **towards the ostium**, to be discharged in the middle meatus.

**Functions**

1. Impart resonance to the voice.
2. Increase the surface area and lighten the skull.
3. Moisten and warm the inspired air.
4. Filter debris from the inspired air.
5. Lie in front of the forebrain and olfactory region, forming **air padding** that gives thermal insulation to these tissues."""),
        ],
        [("Walls of the maxillary sinus", ["Wall", "Related structure"], [["Roof", "Orbit, infraorbital nerve and vessels"], ["Floor", "Roots of premolars and molars"], ["Posterior", "Infratemporal and pterygopalatine fossae, PSA nerves"], ["Medial (base)", "Nasal cavity, ostium in middle meatus"]])],
        "a coronal section of the antrum showing orbit floor, infraorbital canal, ostium, middle and inferior meatus, conchae and molar roots.",
        [
            ("Who first described the maxillary sinus, and when?", "Nathaniel Highmore, 1651"),
            ("What are its average dimensions?", "3.5 anteroposterior x 3.2 height x 2.5 cm width"),
            ("What is its volume?", "15-30 mL"),
            ("What is the diameter of the ostium and where does it open?", "3-6 mm, middle meatus"),
            ("What forms the base and apex?", "Lateral wall of the nose; zygomatic process of the maxilla"),
            ("What forms the roof and what runs in it?", "Orbital plate; infraorbital canal with vessels and nerve"),
            ("Which arteries supply the lining?", "Facial, maxillary, infraorbital and greater palatine"),
            ("What is the venous drainage?", "Anterior facial vein, then pterygoid plexus"),
            ("What is the lymphatic drainage?", "Via infraorbital foramen or ostium to submandibular and deep cervical nodes"),
            ("Which nerves supply the sinus?", "Anterior, middle and posterior superior dental and greater palatine nerves"),
            ("What is the lining epithelium?", "Mucus secreting pseudostratified ciliated columnar (schneiderian membrane)"),
            ("What is its size at 9 years?", "60% of adult size, ovoid"),
            ("Name its functions.", "Voice resonance, lightening the skull, warming and moistening air, filtering, thermal insulation"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "sinus_ch41_applied_anatomy",
        "Applied Surgical Anatomy of the Maxillary Sinus",
        "13 min read",
        [
            "Roots of the second molar are closest to the floor, then first molar, third molar, second premolar, first premolar and canine (OMS Reference, p826).",
            "The floor of the sinus is about 1.25 cm below the floor of the nose (p828); the antrostomy section gives about 1.5 cm (p842).",
            "Antral puncture: middle meatus in children, inferior meatus in adults (p828).",
            "Canine fossa wall is very thin: used for diagnostic aspiration and the Caldwell-Luc operation (p828).",
            "A foreign body that does not move on serial films is trapped in polyps or mucosa, or lies between lining and bone (p828-p829).",
        ],
        "Do not chase a broken upper molar root with blind force: that is how it ends up in the antrum.",
        (
            ["Discuss the applied surgical anatomy of the maxillary sinus."],
            ["Relationship of maxillary teeth to the antrum.", "Factors increasing the risk of oroantral fistula.", "Antral puncture.", "Canine fossa."],
            ["Which tooth root is closest to the sinus floor?", "Why is oroantral fistula rare in children?", "What is the effect of sinus roof involvement by tumour?"],
        ),
        [
            ("Root Apices and the Sinus Floor", """(`OMS Reference` [p826])

- In adults there is a distance of approximately **1-1.25 cm** between the floor of the sinus and the root apices of maxillary posterior teeth.
- Sometimes the floor is in close proximity with these roots; which teeth are closest varies from study to study.
- **Von Bornsdorff (1925):** roots of the **second molar** were closest to the floor; **Paatero (1939)** confirmed this.
- Order of frequency after the second molar: **first molar, third molar, second premolar, first premolar, canine**.
- Periapical films show the close proximity of upper posterior roots to the sinus floor (Figs 41.3A to C)."""),
            ("Children and Young Adults", """(`OMS Reference` [p826-p827])

- The sinus reaches its normal adult size by the age of **15 years**, so the risk of creating an oroantral fistula is **less in children and young adults**.
- In adults the roots are usually in proximity to the floor.
- Inadvertent displacement of teeth or roots into the antrum is also less in young adults (Killey and Kay 1972)."""),
            ("Circumstances with Increased Likelihood of Oroantral Fistula", """(`OMS Reference` [p827])

- **Large sinuses**
    - The floor is thinned out and may fracture when force is applied during extraction of upper posterior teeth.
    - The floor may dip between adjacent teeth and between the roots of one tooth, so apices (especially the **palatal root**) cause elevations in the antral floor.
- **Unerupted or partially erupted maxillary third molar**
    - Lies close to the sinus and may be displaced into it, especially with **conical roots** (Fig. 41.4).
    - Attempts to remove broken apices may displace them into the sinus if extreme care is not taken.
    - An unerupted third molar in the tuberosity is a **line of weakness**: extracting the adjacent second molar may fracture the tuberosity."""),
            ("Lining of the Sinus; Cracks and Fractures of the Floor", """(`OMS Reference` [p827-p828])

**Lining**

- It does not get torn unless the extraction force is undue or there is careless post-extraction manipulation in the socket.
- A breach can be confirmed by routine **occipitomental (OM) radiographs**: the sinus shows radiopacity that **persists for 10 days to 2 weeks**.
- If the lining is breached, blood collects in the sinus and may escape from the ostium as **unilateral epistaxis**.

**Cracks and fractures of the bony floor**

- Usually heal even with an accompanying tear of the lining.
- If the clot breaks down, an oroantral communication results; if not noted at extraction, it shows itself **within 10 days**, becoming an oroantral fistula with foul-smelling pus.
- Fracture of the floor may follow extraction of upper molars. These teeth are sometimes easier to extract in adults than in children aged **7-8 years**, where the three divergent roots of the first molar may be completely embedded in alveolar bone."""),
            ("Periapical Disease, Nerve Pressure and Tumours", """(`OMS Reference` [p828])

**Periapical involvement**

- Acute or chronic abscess of teeth related to the floor may secondarily involve the sinus; pus discharging into it produces a **fluid level**.
- Extracting such a tooth leaves a clot that gets infected, creating an oroantral fistula.

**Pressure on the nerves within the antrum**

- Occurs in acute sinusitis: pus cannot escape because inflamed mucosa occludes the ostium.

**Tumours of the antrum (anterior and infratemporal walls are very thin)**

| Direction of spread | Presentation |
|---|---|
| Anterolateral walls | Swelling of the cheek |
| Floor | Palatal lump or swelling in the buccal sulcus; loose teeth, pulp necrosis from lost blood supply, then acute apical abscess |
| Posterior wall | Posterior superior alveolar nerves destroyed: anaesthesia of gingiva or teeth of the molar region |
| Roof (as good as orbital floor) | Infraorbital anaesthesia; altered pupillary level, eye lifted up, proptosis |
| Orbital muscles or nerves | Strabismus with diplopia |
| Nasal side | Nostril occluded; tumour may protrude through it |"""),
            ("Paraesthesia, Mucosa, Antral Puncture and Canine Fossa", """(`OMS Reference` [p828])

**Paraesthesia of maxillary teeth after surgery on the lateral antral wall**

- Incidence varies between studies; in the larger percentage sensation gradually returns; very few permanent cases are reported.

**Infected mucous membrane**

- Left in situ, the ciliated columnar epithelium may regenerate once infection is controlled.
- If the lining is stripped, **nasal mucosa extends through the ostium**.

**Antral puncture**

- Through the **middle meatus in children** and the **inferior meatus in adults**.
- The puncture or intranasal antrostomy in the inferior meatus becomes a point of dependent drainage.
- The floor of the sinus is about **1.25 cm below the floor of the nose**.

**Canine fossa**

- The wall is very thin here. Used for (1) diagnostic aspiration and (2) the site of the **Caldwell-Luc** operation (antral exploration with or without an intraoral antrostomy)."""),
            ("Fractures and Foreign Bodies", """(`OMS Reference` [p828-p829])

**Middle third fractures**

- The thin walls fracture easily.
- Zygomatic fractures push the zygomatic buttress into the sinus.
- **Le Fort I, II and III** fractures disturb the walls of the sinus.

**Foreign bodies (tooth, root fragment, other objects)**

- They change position with movement of the head; confirm with **serial radiographs** (Figs 41.5A to C).
- If it does not move on consecutive films it is either (1) trapped in polyps or thick mucosa, or (2) lying between the lining and the bony wall.
- A root piece pushed into the sinus can be recovered through a **Caldwell-Luc** approach (Fig. 41.6)."""),
        ],
        [("Antral puncture site by age", ["Patient", "Route"], [["Child", "Middle meatus"], ["Adult", "Inferior meatus"]])],
        "the upper posterior teeth with the sinus floor above them, numbered in order of closeness.",
        [
            ("What distance usually separates the sinus floor from posterior root apices in adults?", "About 1-1.25 cm"),
            ("Which roots are closest to the floor?", "Second molar"),
            ("Give the order after the second molar.", "First molar, third molar, second premolar, first premolar, canine"),
            ("Why is oroantral fistula less common in children?", "The sinus reaches adult size only by 15 years"),
            ("Which root of a molar most often raises the floor?", "The palatal root"),
            ("Why is an unerupted third molar in the tuberosity important?", "It is a line of weakness; extracting the second molar may fracture the tuberosity"),
            ("How long does radiopacity persist after a breach of the lining?", "10 days to 2 weeks on OM views"),
            ("What nosebleed suggests a breach?", "Unilateral epistaxis"),
            ("Within how many days does an unnoticed communication declare itself?", "Within 10 days"),
            ("Where is antral puncture done in adults and in children?", "Inferior meatus in adults; middle meatus in children"),
            ("How far below the nasal floor is the sinus floor?", "About 1.25 cm (p828); 1.5 cm is given on p842"),
            ("Why is the canine fossa used surgically?", "Very thin wall: aspiration and Caldwell-Luc"),
            ("What does diplopia mean with an antral tumour?", "Orbital muscles or their nerves are involved"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "sinus_ch41_examination_radiology",
        "Clinical Examination and Radiology of the Maxillary Sinus",
        "12 min read",
        [
            "Transillumination: the affected sinus transmits less light (OMS Reference, p829).",
            "Extraoral views: OM, lateral skull, submentovertex, linear tomography, OPG and CT; intraoral views: occlusal, lateral occlusal and periapical (p829).",
            "The 15 degree OM view shows a horizontal fluid level that stays horizontal when the head is tilted (p830).",
            "Normal antral lining is 1-2 mm and may increase 10-15 times in sinusitis (p831).",
            "25-30% of asymptomatic subjects show antral abnormalities (p831).",
        ],
        "An opaque antrum is not a diagnosis: fluid, thick mucosa, blood, polyps and pus all look alike.",
        (
            ["Discuss the clinical and radiological examination of the maxillary sinus."],
            ["Water's view.", "Radiographs of the maxillary sinus.", "Transillumination."],
            ["What causes complete opacification of a sinus?", "What is the normal thickness of antral mucosa?", "Which view shows the posterior walls?"],
        ),
        [
            ("Clinical Examination", """(`OMS Reference` [p829])

- **Extraoral:** pain and tenderness, swelling over the prominence of the cheek bones.
- **Intraoral:** pain, tenderness and swelling over the maxilla between the **canine fossa and the zygomatic buttress**.
- **Transillumination:** the affected sinus shows decreased transmission of light due to fluid, debris, pus and thickened mucosa."""),
            ("Radiographic Views and the Normal Antrum", """(`OMS Reference` [p829-p830])

| Extraoral views | Intraoral views |
|---|---|
| Occipitomental (OM) | Occlusal |
| Lateral skull | Lateral occlusal |
| Submentovertex (SMV) | Periapical |
| Linear tomography | |
| Orthopantomography | |
| Computed axial tomography (CAT) | |

- A **normal antrum** is a large air-filled, radiolucent cavity surrounded by bone and the dentoalveolar component, outlined all round by a well-demarcated layer of **cortical bone**.
- Always compare with the other side.
- **Look for:** mucosal thickening on the bony walls (chronic disease), **air-fluid levels** (mucus, pus or blood) and foreign bodies.
- Root apices of posterior teeth and impacted third molars may be seen projecting into the sinus.
- In edentulous areas pneumatization may carry the sinus almost to the alveolar crest."""),
            ("Opacification, Cortical Disruption and Odontogenic Lesions", """(`OMS Reference` [p830])

**Complete opacification:** (1) mucosal hypertrophy; (2) accumulation of fluid; (3) blood after trauma; (4) neoplasia.

**Disruption of the cortical outline:** (1) trauma; (2) tumours; (3) surgical procedures on the walls.

**Odontogenic lesions** (granulomas, cysts) may produce radiolucent areas extending into the sinus. Differentiate by:

- Association with the tooth apex.
- Clinical correlation with the dental examination.
- A cortical bony margin on the radiograph."""),
            ("Individual Views", """(`OMS Reference` [p830])

**Occipitomental view**

- 15 degree OM view, first described by **Water's and Waldron (1915)**.
- Pus produces a **horizontal fluid level**, provided there is air above it.
- Confirm by repeating with the head tilted towards the side of pathology: the fluid level **remains horizontal**.
- Very viscous fluid may not give a completely straight, level surface.
- Figs 41.7A to C: Water's views and a CT showing a hazy right antrum (chronic sinusitis; one with oroantral fistula 3 months after extraction of the upper right first molar).

| View | Use |
|---|---|
| Lateral skull | Confirms fluid level and cyst; localizes a foreign body (e.g. a root) lying high in the sinus |
| Submentovertex | Shows the posterior walls; with OM and lateral views shows most of the bony margins of both antra |
| Occipitofrontal | Detects multisinusitis or pansinusitis |
| Tomography | Solid masses (osteoma, antroliths) and early erosion of walls by malignancy |
| Orthopantograph | Routine detection of odontogenic and mucosal cysts (a probe on a panoramic film shows an oroantral communication, Fig. 41.8) |"""),
            ("Intraoral Views and Interpretation", """(`OMS Reference` [p831])

**Intraoral films**

- Locate and retrieve foreign bodies (teeth, roots, bone fragments) and plan their removal.
- Show root fragments in the sinus cavity and separate apices that are **intra-antral but extramucosal**.

**Interpretation of opacities**

- Cannot be specific: transudates, exudates, blood, gross mucosal thickening, or a sinus full of blood, pus or polyps all give the same complete opacity and cannot be told apart radiologically.
- Normal lining is about **1-2 mm**; in sinusitis it may increase **10-15 times**, casting a shadow of similar density.
- Mucosal thickening is often seen in healthy, asymptomatic people: **25-30%** of such a group showed abnormalities from mucosal thickening or polyposis to cyst."""),
        ],
        [("Which view for what", ["View", "Best use"], [["OM 15 degrees", "Fluid level, haziness"], ["SMV", "Posterior walls"], ["Lateral skull", "High foreign body, cyst"], ["Occipitofrontal", "Pansinusitis"], ["OPG", "Cysts"]])],
        "an OM view schematic with a normal antrum on one side and a horizontal fluid level on the other, upright and tilted.",
        [
            ("Where do you palpate intraorally for sinus tenderness?", "Over the maxilla between canine fossa and zygomatic buttress"),
            ("What does transillumination show in an affected sinus?", "Decreased transmission of light"),
            ("Name the extraoral views.", "OM, lateral skull, SMV, linear tomography, OPG, CT"),
            ("Name the intraoral views.", "Occlusal, lateral occlusal, periapical"),
            ("Who described the OM view?", "Water's and Waldron, 1915"),
            ("How is a fluid level confirmed?", "Tilt the head towards the affected side: the level stays horizontal"),
            ("Which view shows the posterior walls?", "Submentovertex"),
            ("Which view detects pansinusitis?", "Occipitofrontal"),
            ("What shows antroliths and early malignant erosion?", "Tomography"),
            ("Give four causes of complete opacification.", "Mucosal hypertrophy, fluid, blood after trauma, neoplasia"),
            ("How thick is normal antral lining?", "About 1-2 mm"),
            ("How much can it thicken in sinusitis?", "10-15 times"),
            ("What proportion of asymptomatic people have antral abnormalities?", "25-30%"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "sinus_ch41_odontogenic_sinusitis",
        "Odontogenic Sinusitis: Etiology, Spread from Apical Abscess, Features and Management",
        "10 min read",
        [
            "Odontogenic sinusitis is inflammation of the mucosa of any paranasal sinus; all or most together is pansinusitis (OMS Reference, p831).",
            "Maxillary sinusitis is usually odontogenic because of the close relation to the teeth (p831).",
            "A blocked ostium traps mucus, and bacterial growth then produces infection (p831).",
            "Periapical abscess is the commonest oral source (15-20%) (p831-p832).",
            "Pain from a confined apical abscess eases after 12-24 hours when pus breaks into the antrum (p832).",
        ],
        "Sudden relief of a severe upper molar toothache followed by foul unilateral nasal discharge means the pus has entered the antrum.",
        (
            ["Define maxillary sinusitis. Discuss its etiology, clinical features and management."],
            ["Odontogenic sinusitis.", "Spread of infection from a periapical abscess to the maxillary sinus."],
            ["What is pansinusitis?", "Which teeth most often infect the antrum?"],
        ),
        [
            ("Definition", """(`OMS Reference` [p831])

> **Odontogenic sinusitis:** "Odontogenic sinusitis is the inflammation of mucosa of any of the paranasal sinuses. Inflammation of most or all of the paranasal air sinuses simultaneously is known as pansinusitis."

- Maxillary sinusitis is usually **odontogenic** because of its close proximity to the maxillary teeth.
- Untreated, it may spread to involve other sinuses."""),
            ("Etiology and Classification", """(`OMS Reference` [p831])

1. **Infection:** periapical abscess spreading into the sinus; also common cold, upper respiratory tract infection and others.
2. **Trauma:** fracture of the antral floor and walls.
3. **Allergy.**
4. **Neoplasms** and infected cyst of odontogenic origin.
5. **Oroantral communication and fistula.**
6. **Displaced tooth or root.**

- If the ostium is blocked, mucus from the secretory cells collects and bacterial growth produces infection.
- **Classification:** (1) acute and (2) chronic.
- **Odontogenic conditions causing sinusitis:** chronic suppuration from a granuloma, acute abscess and periodontal abscess."""),
            ("Factors That Modify Antral Inflammation", """(`OMS Reference` [p831])

- The sinus lining serves an air chamber.
- The ostium is in the middle meatus, **higher than the sinus floor**; sinusitis is aggravated when it becomes oedematous and drainage suffers.
- Vascularity of the sinus is very high.
- Close relation to the roots means symptoms may be **referred to the teeth**."""),
            ("Spread from an Apical Abscess: Clinical Features and Diagnosis", """(`OMS Reference` [p831-p832])

- The commonest cause of spread of oral infection to the antrum is a **periapical abscess (15-20%)**.
- Teeth most likely involved: **first molars, second molars** and others (studies vary); here the antral floor intrudes between the roots.

**Clinical features** (teeth involved through periapical pathology: first premolars, first molars and second molars)

1. **Severe throbbing pain** while pus is confined in apical bone; it lessens after **12-24 hours** when pus discharges into the antrum.
2. Only **slight swelling** of the cheek; foul pus running down a nostril, or an unpleasant taste or smell.
3. A periodontally involved tooth may feel loose.

**Diagnosis:** radiographs show a totally opaque sinus or a fluid level."""),
            ("Management", """(`OMS Reference` [p832])

- Extracting the offending tooth carries a risk of **perforation and persistent fistula**.
- When extracting, some authors recommend **complete soft tissue closure of the socket**, with:
    1. Antibiotic prophylaxis for at least **5 days** after operation.
    2. Decongestants as nasal inhalations and drops."""),
        ],
        [("Acute versus chronic (summary)", ["Feature", "Acute", "Chronic"], [["Radiograph", "Uniform opacity, sometimes fluid level", "Fluid level, thickened lining, polyps"], ["Pain", "Constant throbbing", "Often none except in flare"]])],
        "the path of pus from an upper molar apex through the floor into the antrum, with the ostium high on the medial wall.",
        [
            ("Define odontogenic sinusitis.", "Inflammation of mucosa of any of the paranasal sinuses (source wording)"),
            ("What is pansinusitis?", "Inflammation of most or all paranasal sinuses at once"),
            ("Why is maxillary sinusitis usually odontogenic?", "Close proximity to the maxillary teeth"),
            ("List the causes.", "Infection, trauma, allergy, neoplasms or infected cysts, oroantral communication, displaced tooth or root"),
            ("How is it classified?", "Acute and chronic"),
            ("What happens when the ostium blocks?", "Mucus collects and bacteria grow"),
            ("Why may teeth ache in sinusitis?", "Referred symptoms from the close relation to roots"),
            ("What is the commonest oral source of spread?", "Periapical abscess, 15-20%"),
            ("Which teeth are involved through periapical disease?", "First premolars, first molars and second molars"),
            ("When does the pain reduce?", "After 12-24 hours as pus discharges into the antrum"),
            ("What does the radiograph show?", "Totally opaque sinus or fluid level"),
            ("What is the risk of extracting the offending tooth?", "Perforation and persistent fistula"),
            ("How long are antibiotics given after socket closure?", "At least 5 days"),
        ],
    ),
]
