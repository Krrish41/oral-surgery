# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 13, Orofacial Infections
Chapter 42: Orofacial and Neck Infections and their Management (OMS Reference, PDF pages 851-903), part B

Essay topics in this file:
5. Principles of Management of Acute Extensive Orofacial Infection: Airway, Admission, Drainage, Hilton's Method and Supportive Care
6. Fascial Spaces of the Head and Neck: Organization of Cervical Fascia and Classification of Spaces
7. Primary Maxillary Spaces: Upper Lip, Canine Fossa, Palatal, Buccal and Infratemporal Space Infections
8. Primary Mandibular Spaces: Submental, Submandibular and Sublingual Space Infections
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_ch29_principles import _likely

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 5
    {
        "id": "inf_ch42_principles_of_management_incision_drainage_hiltons_method",
        "title": "Principles of Management of Acute Extensive Orofacial Infection: Airway, Admission, Drainage, Hilton's Method and Supportive Care",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "13 min read",
        "key_points": [
            "Management of acute extensive infection: immediate hospitalization, aggressive medical treatment (supportive plus antibiotic) and aggressive surgical intervention including intubation and tracheostomy; surgical management is extraction of the offending tooth, incision and drainage, or both (OMS Reference, p863).",
            "Incision and drainage removes toxic pus, decompresses edematous tissue, improves perfusion with antibiotic and defensive elements and increases oxygenation (p856).",
            "Hilton's method: topical anesthesia with ethyl chloride spray, stab incision at the point of maximum fluctuation in the most dependent area along skin creases, sinus forceps pushed through deep fascia and opened parallel to vital structures, drain left at least 24 hours (p856-p857).",
            "Hospital admission criteria: fever over 101 degrees F, dehydration, impending airway compromise, threat to vital structures, deep cervical or masticator space infection, need for general anesthesia, need for inpatient control of systemic disease (p864).",
            "Trismus with an interincisal opening below 30 mm is associated with a significantly increased likelihood of difficult intubation; O2 saturation below 96% on room air in a patient without pulmonary disease signals a compromised airway (p864).",
            "Fever raises minimum daily fluid requirement by 300 mL per degree per day and caloric requirement by 5-8% per degree per day; IV infusion of 100 mL per hour is maintained (p866).",
            "Discharge after an afebrile period of 24 hours or more and adequate liquid diet; drains removed before discharge (p866)."
        ],
        "clinical_pearl": "Secure the airway first. Needle decompression of a pterygomandibular, peritonsillar or lateral pharyngeal abscess before intubation prevents a sudden discharge of pus into the airway, and an incision placed through the thin shiny skin over the abscess gives a puckered contracted scar, so place it in a dependent skin crease.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the principles of management of an acute extensive orofacial infection. Add a note on incision and drainage by Hilton's method.",
                     "A patient reports with a rapidly spreading odontogenic infection and trismus. Discuss the airway assessment, hospitalization and surgical drainage."],
                    ["Hilton's method of incision and drainage.",
                     "Drains in infected wounds.",
                     "Indications for hospital admission in orofacial infection.",
                     "Airway management in a patient with orofacial infection.",
                     "Needle decompression of an abscess.",
                     "Extraction of a tooth in the presence of an acute abscess.",
                     "Postoperative review of a patient with orofacial infection."],
                    ["Name four aims of incision and drainage.",
                     "Why is a drain placed?",
                     "How long is a drain left in an infected wound?",
                     "What is the trismus cut-off for difficult intubation?",
                     "Name three airway management techniques in an infected patient."])
            },
            {
                "title": "2. General Principles of Therapy",
                "content": """(`OMS Reference` [p863])

The management of acute odontogenic or orofacial infection comprises:

1. **Immediate hospitalization.**
2. **Aggressive medical treatment** (supportive treatment along with antibiotic therapy).
3. **Aggressive surgical intervention** (including intubation and tracheostomy).

**Surgical management** consists of: (i) **extraction of the offending tooth or teeth,** (ii) **incision and drainage,** or (iii) **a combination of both.**

**Supportive therapy** `[p864]` aids the patient's own defenses: (i) **administration of antibiotics,** (ii) **IV hydration,** (iii) **adequate nutrition, high protein intake through Ryle's tube feeding,** (iv) **analgesic,** (v) **bed rest,** (vi) **heat in the form of moist pack and/or mouth rinses,** (vii) **opening the tooth for drainage.**"""
            },
            {
                "title": "3. Assessing Severity, Location and Host Defenses; Decision on Setting of Care",
                "content": """(`OMS Reference` [p864])

**Determination of severity:** a thorough examination, including the **airway: difficulty in breathing, swallowing, speaking or handling secretions.** A **change in voice quality** indicates swelling in or near the glottis, such as in the **parapharyngeal spaces (lateral and retropharyngeal) or the epiglottis.** Findings usually indicating parapharyngeal infection:

- **Abnormal head posture or lateral deviation of the head** to position the upper airway over the deviated trachea, as in a **lateral pharyngeal space infection.**
- With increased upper airway resistance, the patient uses **accessory muscles of respiration** such as platysma and intercostals.
- **Ability to protrude the tongue past the vermilion border of the upper lip** is a fairly reliable sign that the **sublingual space is not severely involved.**

**Anatomical location:** determine the precise location and involvement of oral, fascial and cervical swellings of each superficial and deep fascial space involved.

**Evaluation of host defenses** (Flynn 2000): commonest diseases compromising the immune system are **diabetes mellitus; steroid therapy within the past 2 years** (asthma, autoimmune or inflammatory disease, organ transplant therapy); **cancer chemotherapy within the past year; renal dialysis; HIV seropositivity; primary immunodeficiencies** (Wiskott-Aldrich syndrome, Fanconi's syndrome, agammaglobulinemia, agranulocytosis). Treatment is modified: **bactericidal antibiotics such as beta-lactams, high doses of clindamycin, metronidazole, vancomycin and aminoglycosides;** avoid **macrolides and tetracyclines.**

**Decision on the setting of care:** the following criteria justify **hospital admission** (Flynn 2000): (1) **fever over 101 degrees F,** (2) **dehydration,** (3) **impending airway compromise,** (4) **threat to vital structures,** (5) **infection of the deep cervical space or masticator space,** (6) **need for general anesthesia,** (7) **need for inpatient control of systemic disease.**"""
            },
            {
                "title": "4. Anesthetic Implications and Securing the Airway",
                "content": """(`OMS Reference` [p864-p865])

- **Trismus with interincisal opening below 30 mm** is associated with a **significant increase in the likelihood of difficult intubation** (Frerk 1991); use this when communicating with the anesthesiologist. Trismus due to infection **may relax under general anesthesia** (Loughman and Allen 1985). A **ratchet-type mouth prop** is very useful to open the mouth during intubation.
- **Pulse oximeter:** in a patient with no pulmonary disease, an **O2 saturation below 96% on room air, which declines over time and rises again with oxygen,** indicates a compromised airway requiring immediate attention.
- **Secure the airway first.** Techniques appropriate for the infected patient (Flynn 2000): **tracheotomy under local anesthesia; cricothyroidotomy under local anesthesia; fiberoptic intubation; blind awake intubation; Bullard laryngoscopic intubation; transtracheal jet ventilation; inhalation induction with asleep intubation.** Each has advantages and disadvantages and must suit the individual patient.

**Needle decompression** (Figs 42.8A to D) `[p865]`: a simple technique to **prevent aspiration of infected material,** done on the abscess **before intubation.** It is especially appropriate for **pterygomandibular, peritonsillar or lateral pharyngeal abscess** that has thinned the distended overlying mucosa, which is likely to rupture during passage of the endotracheal tube. The figure caption describes **USG-guided needle aspiration** with a **14 to 18 gauge cannula** to collect pus and decompress the abscess; pus is sent for culture and sensitivity.

| | Needle decompression |
|---|---|
| **Advantages** | Reduces the likelihood of **sudden discharge of large amounts of pus into the airway**; redirects the flow of pus intraorally or extraorally where it can be suctioned; allows **immediate submission of a culture specimen**, especially if the puncture site was prepared with antiseptic |
| **Disadvantages** | Discomfort to the patient; bleeding from the puncture site |"""
            },
            {
                "title": "5. Surgical Drainage: Rationale, Incision Guidelines and CT-Guided Drainage",
                "content": """(`OMS Reference` [p865-p866])

Some authors advocate **drainage of all spaces involved by cellulitis or abscess of odontogenic origin as soon as possible after diagnosis.** The rationale for this more aggressive approach (final resolution needs further investigation):

- It is **impossible to diagnose deep space infections by clinical or radiological examination with 100% accuracy.**
- **Drainage of cellulitis seems to abort the spread** into neighboring deep fascial spaces.
- An **adequate culture specimen** can be obtained from cellulitis fluid.
- **Physical debridement and irrigation** may hasten healing by decreasing the bacterial inoculum and necrotic tissue.
- **Early drainage may prevent later colonization** by more highly antibiotic-resistant organisms.
- **Length of hospital stay may be decreased.**

**Guidelines for placement of incisions in infected cases**

- In the **most dependent areas.**
- **Parallel to the skin creases.**
- In an **esthetically acceptable site** as far as possible.
- **Supported by healthy underlying dermis and subcutaneous tissue.**
- **Not through the thin, often shiny skin directly overlying the abscess** (undermined by the abscess burrowing to the surface): this results in a **puckered contracted scar that collapses into the abscess cavity.**
- **Intraorally:** do not cross **frenal attachments;** place **parallel to nerve fibers in the region of the mental nerve.**
- **Remove the cause** (an infected tooth, necrotic bone segment, foreign body) at the time of incision and drainage if not already done.

**CT-guided percutaneous drainage:** a **CT-guided catheter** drains a **well localized abscess,** indicated for **deep neck abscesses.** It is introduced percutaneously into the abscess cavity. **Advantage:** precise location of the cavity **without extensive dissection, minimizing scarring;** performed in a radiology department. After drainage a specimen is taken for **Gram staining and culture,** and the catheter may be **left in situ as a drain.**

**Extraction of a tooth in the presence of an acute abscess** `[p865-p866]`: a **controversial** subject. One school fears **potential spread of infection by manipulation** during extraction. The other holds that **early extraction leads to early resolution** by eliminating the source and **providing a portal of drainage.** Studies suggest that **immediate extraction does not cause dissemination and may give fewer postoperative complications than later extraction,** but they are not conclusive. It is worthwhile to give **antibiotics before extraction** of the offending tooth in the acute stage."""
            },
            {
                "title": "6. Incision and Drainage of an Abscess: Aims, Technique and Hilton's Method",
                "content": """(`OMS Reference` [p856-p857]; Figs 42.4A and B)

**Incision and drainage helps** to: (i) **get rid of toxic purulent material,** (ii) **decompress the edematous tissues,** (iii) **allow better perfusion of blood containing antibiotic and defensive elements,** (iv) **increase oxygenation of the infected area.**

The abscess is drained surgically **and dental treatment is instituted simultaneously** for quick resolution. It involves **blunt exploration of the entire anatomic space or abscess cavity, opening up all tissue planes within it.** The cavity is **irrigated with betadine and saline solution.** A **drain** is inserted into the depth of the space: through a single incision, or as a **through-and-through drain** (intra- to extraoral); it is **secured to one margin of the incision with a suture** (or to itself in a through-and-through drain) and left **in situ,** in the same fascial space or through another.

> **Hilton's method:** "The method of opening an abscess ensures that no blood vessel or nerve in the vicinity is damaged and is called Hilton's method." (`OMS Reference` [p856])

**Steps of Hilton's method** `[p856-p857]`

1. **Topical anesthesia** with **ethyl chloride spray.**
2. **Stab incision** over the **point of maximum fluctuation** in the **most dependent area along the skin creases,** through skin and subcutaneous tissue.
3. If pus is not encountered, deepen the site with **sinus forceps** (to avoid damage to vital structures).
4. **Closed forceps are pushed through the tough deep fascia** and advanced towards the pus.
5. The **abscess cavity is entered and the forceps opened in a direction parallel to vital structures.**
6. **Pus flows along the sides of the beaks.**
7. **Explore the entire cavity for additional loculi.**
8. **Placement of drain:** a **soft Yeat's or corrugated rubber drain** into the depth of the cavity; the external part is secured to the wound margin with sutures.
9. **Drain left for at least 24 hours.**
10. **Dressing** over the extraoral incision **without pressure.**

**Purpose of the drain** `[p857]`: to allow discharge of tissue fluids and pus **by keeping the wound patent,** and to allow **debridement of the cavity by irrigation.** Tissue fluids flow along the **external surface of a latex drain,** so it is **not always necessary to make perforations** in the drain, which could weaken it and cause **fragmentation within the tissues.**

**Removal of drains:** remove when drainage has **nearly completely ceased.** Drains allow **ingress of skin flora along their surfaces;** some, **latex drains in particular, are irritating** and may stimulate exudate. Drains are usually left in infected wounds **for 2 to 7 days** (Flynn 2000)."""
            },
            {
                "title": "7. Medical Supportive Therapy, Postoperative Review and Rehabilitation",
                "content": """(`OMS Reference` [p866])

**Medical supportive therapy:** success of surgery and antibiotics depends on **adequate control of systemic diseases** that affect host resistance. The commonest serious immunocompromising disease is **diabetes mellitus, especially the insulin-dependent type;** good control of blood sugar affects host resistance favorably.

**Fluid and caloric needs:** fever increases metabolic requirements and fluid needs significantly. **Minimal daily fluid requirements rise by 300 mL per degree of fever per day;** **caloric requirements rise by 5 to 8% per degree of fever per day.** An **intravenous infusion of 100 mL per hour** is maintained to meet basic needs plus replacement for fever, diarrhea or other unusual losses. **Hypotonic IV solutions such as one-fourth or one-half normal saline with or without dextrose** give excess free water to replace insensible losses. If oral intake is impaired by pain, swelling, drains or endotracheal intubation, **parenteral nutrition** may be needed. In prolonged stays **monitor electrolyte balance** and supplement; this matters more in **necrotizing fasciitis, where hypocalcemia may be caused by sequestration of calcium ions in necrotic fat molecules.**

**Postoperative review and re-evaluation**

| Phase | Review |
|---|---|
| **Early** | (i) **Maintenance of airway, patency and extubation;** (ii) **monitoring local and systemic signs of recovery** |
| **Late** | (i) **Effectiveness of antibiotic therapy;** (ii) **care of the surgical wound:** frequent wound irrigation, change of dressings and removal of the drain |

- Swelling normally decreases by **48 to 72 hours** (allowing a temporary rise from surgical trauma). **Trismus and WBC count tend to reduce by 24 to 48 hours.** **Malaise is the earliest and most sensitive systemic indicator:** when the patient simply feels better, it is a good sign.
- **No improvement by 48 to 72 hours:** re-evaluate (i) **effectiveness of wound drainage,** (ii) **antibiotic therapy,** (iii) **a search for a previously undetected source of infection.** **Postoperative CT** is very useful in judging adequacy of drainage.

**Criteria for changing antibiotics postoperatively:** (1) development of **allergy or toxicity;** (2) **clinical deterioration after 48 hours of antibiotic therapy** if (a) repeat surgery has been done or (b) postoperative CT shows adequate drainage; (3) **culture and sensitivity or Gram stain indicating resistant microorganisms;** (4) **necrotizing fasciitis (use broad spectrum antibiotics).**

**Rehabilitation:** discharge after an **afebrile period of 24 hours or more** and the ability to take at least an adequate **liquid diet;** usually **all drains are removed before discharge.** Outpatient follow-up is frequent at first. A deep-seated infection may **resume draining after having stopped,** possibly from **resistant organisms;** without worsening signs, treat with a **change of antibiotic, especially a broader-spectrum one.** **Physiotherapy for trismus should be gentle** to avoid tearing inflamed masticatory muscles. Encourage immediate and regular **preventive and restorative dental care.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Three pillars of management of acute extensive infection?** Immediate hospitalization, aggressive medical treatment, aggressive surgical intervention including intubation and tracheostomy `[p863]`.
* **Aims of incision and drainage?** Remove toxic pus, decompress tissues, better perfusion, more oxygenation `[p856]`.
* **Who is Hilton's method named for, and its point?** It opens an abscess without damaging vessels or nerves nearby `[p856]`.
* **Anesthesia for Hilton's method?** Topical ethyl chloride spray `[p856]`.
* **Minimum drain time?** At least 24 hours; usually 2 to 7 days in infected wounds `[p857]`.
* **Trismus cut-off for difficult intubation?** Interincisal opening below 30 mm `[p864]`.
* **Oxygen saturation warning?** Below 96% on room air, declining over time `[p864]`.
* **Fever and fluid?** 300 mL per degree per day extra; calories 5 to 8% per degree `[p866]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Irrigation of the cavity?** *Betadine and saline* `[p856]`.
* **Types of drain route?** *Single incision, or through-and-through intra- to extraoral* `[p856]`.
* **Drain type in Hilton's method?** *Soft Yeat's or corrugated rubber* `[p857]`.
* **Do latex drains need perforation?** *Not always; fluid flows along the external surface* `[p857]`.
* **Drain disadvantages?** *Skin flora ingress; latex irritation* `[p857]`.
* **Sign that the sublingual space is not severely involved?** *Tongue can be protruded past the vermilion border of the upper lip* `[p864]`.
* **Head deviation indicates?** *Lateral pharyngeal space infection* `[p864]`.
* **Airway techniques?** *Tracheotomy or cricothyroidotomy under LA, fiberoptic, blind awake, Bullard, transtracheal jet ventilation, inhalation induction* `[p864]`.
* **Needle decompression suits which abscesses?** *Pterygomandibular, peritonsillar, lateral pharyngeal* `[p865]`.
* **Cannula for USG-guided aspiration?** *14 to 18 gauge* `[p865]`.
* **CT-guided drainage indicated for?** *Deep neck abscesses* `[p865]`.
* **Intraoral incision rules?** *Do not cross frenal attachments; parallel to the mental nerve fibers* `[p865]`.
* **Swelling expected to fall by?** *48 to 72 hours* `[p866]`.
* **Earliest systemic indicator of recovery?** *Malaise* `[p866]`.
* **Discharge criteria?** *Afebrile 24 hours, adequate liquid diet, drains out* `[p866]`."""
            },
            {
                "title": "Must-Draw Diagram: Hilton's Method and the Management Pathway",
                "content": "Draw in exam: five boxes of Hilton's method (stab incision at fluctuation, sinus forceps through deep fascia, open the beaks parallel to vital structures, explore loculi, drain secured by suture) beside a flow chart of hospital admission criteria, airway securing and postoperative review. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Early versus Late Postoperative Review",
                "headers": ["Phase", "What is reviewed"],
                "rows": [
                    ["Early", "Maintenance of airway, patency and extubation; local and systemic signs of recovery"],
                    ["Late", "Effectiveness of antibiotic therapy; wound care with frequent irrigation, dressing change and drain removal"],
                    ["No improvement at 48-72 hours", "Effectiveness of drainage; antibiotic therapy; search for an undetected source"],
                    ["Source", "OMS Reference [p866]"]
                ]
            },
            {
                "title": "Needle Decompression: Advantages versus Disadvantages",
                "headers": ["Advantages", "Disadvantages"],
                "rows": [
                    ["Reduces sudden discharge of pus into the airway", "Discomfort to the patient"],
                    ["Redirects pus intraorally or extraorally for suction", "Bleeding from the site of puncture"],
                    ["Allows immediate culture specimen", ""],
                    ["Source: OMS Reference [p865]", ""]
                ]
            }
        ],
        "must_draw": "Draw the steps of Hilton's method in five panels and a flow chart of admission criteria, airway securing and postoperative review.",
        "viva_questions": [
            "What are the general principles of therapy of acute extensive orofacial infection? (Answer: Immediate hospitalization, aggressive medical treatment with antibiotics and supportive care, aggressive surgical intervention including intubation and tracheostomy; surgery is extraction, incision and drainage or both. [p863])",
            "List the components of supportive therapy. (Answer: Antibiotics, IV hydration, high protein nutrition (Ryle's tube), analgesic, bed rest, moist heat and mouth rinses, opening the tooth for drainage. [p864])",
            "What are the aims of incision and drainage? (Answer: Remove toxic pus, decompress edematous tissue, allow better perfusion of antibiotic and defensive elements, increase oxygenation. [p856])",
            "Describe Hilton's method. (Answer: Ethyl chloride topical anesthesia; stab incision at maximum fluctuation in a dependent skin crease; sinus forceps deepen; closed forceps through deep fascia then opened parallel to vital structures; explore loculi; drain secured; dressing without pressure. [p856-p857])",
            "What is the purpose of a drain and when is it removed? (Answer: Keeps the wound patent for discharge and allows irrigation; removed when drainage nearly ceases, usually 2 to 7 days in infected wounds. [p857])",
            "Give the criteria for hospital admission. (Answer: Fever over 101 degrees F, dehydration, impending airway compromise, threat to vital structures, deep cervical or masticator space infection, need for general anesthesia, need for inpatient control of systemic disease. [p864])",
            "Which immune-compromising conditions should be recognized? (Answer: Diabetes mellitus, steroid therapy in the past 2 years, cancer chemotherapy in the past year, renal dialysis, HIV, primary immunodeficiencies. [p864])",
            "How is the airway secured in an infected patient? (Answer: Tracheotomy or cricothyroidotomy under local anesthesia, fiberoptic or blind awake intubation, Bullard laryngoscopic intubation, transtracheal jet ventilation, inhalation induction with asleep intubation. [p864])",
            "What is the significance of trismus for the anesthetist? (Answer: Interincisal opening below 30 mm raises the likelihood of difficult intubation; trismus may relax under general anesthesia; a ratchet mouth prop helps. [p864])",
            "Describe needle decompression. (Answer: Aspiration or puncture of the abscess before intubation, especially pterygomandibular, peritonsillar or lateral pharyngeal; reduces sudden discharge of pus, allows culture; discomfort and bleeding are disadvantages. [p865])",
            "State the guidelines for placing incisions in infected cases. (Answer: Dependent area, parallel to skin creases, esthetically acceptable, supported by healthy dermis, not through the thin shiny skin over the abscess; intraorally avoid frena and run parallel to mental nerve fibers; remove the cause. [p865])",
            "What is the argument about extraction in the presence of an acute abscess? (Answer: One school fears spread; the other holds early extraction removes the source and gives drainage; studies suggest immediate extraction does not disseminate infection; antibiotics before extraction are worthwhile. [p865-p866])",
            "What is the fluid and caloric requirement in fever? (Answer: Fluid up by 300 mL per degree per day, calories up by 5-8% per degree; IV infusion of 100 mL per hour with hypotonic solutions. [p866])",
            "What are the criteria for changing antibiotics postoperatively? (Answer: Allergy or toxicity; deterioration after 48 hours despite repeat surgery or adequate drainage on CT; resistant organisms on culture or Gram stain; necrotizing fasciitis. [p866])",
            "When is the patient discharged? (Answer: Afebrile for 24 hours or more, taking an adequate liquid diet, drains removed; gentle physiotherapy for trismus. [p866])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 6
    {
        "id": "inf_ch42_fascial_spaces_cervical_fascia_classification",
        "title": "Fascial Spaces of the Head and Neck: Organization of Cervical Fascia, Grodinsky and Holyoke Spaces and Classification of Spaces",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "9 min read",
        "key_points": [
            "Shapiro defined fascial spaces as potential spaces between layers of fascia, normally filled with loose connective tissue and structures; the word space is a misnomer, since none is a real space until pus forms (OMS Reference, p867).",
            "Cervical fascia: superficial fascia; deep fascia with a superficial (anterior) layer, pretracheal (middle) layer and prevertebral (posterior) layer (p867).",
            "Grodinsky and Holyoke (1938): Space 1 superficial and deep to platysma; Space 2 behind the anterior layer of deep cervical fascia; Space 3 pretracheal (mediastinitis); Space 3A viscera-vascular (Lincoln's Highway); Space 4 danger space (p867-p868).",
            "The danger space lies between the alar and prevertebral fascia and extends from the base of the skull to the posterior mediastinum, as far as the diaphragm (p868).",
            "Classification by mode of involvement: primary (maxillary and mandibular) spaces by direct involvement and secondary spaces by indirect involvement; and by clinical significance: face, suprahyoid, infrahyoid and spaces of the total neck (p869)."
        ],
        "clinical_pearl": "Infection does not spread haphazardly: it accumulates in the potential spaces around the jaws, and the danger space is a direct route from the retropharyngeal space to the posterior mediastinum, the spread occurring through the alar fascia between C6 and T4.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Classify the fascial spaces of the head and neck. Describe the organization of the cervical fascia and the spaces involved in odontogenic infection.",
                     "Describe the potential fascial spaces of the neck as described by Grodinsky and Holyoke."],
                    ["Danger space.",
                     "Viscera-vascular space (Lincoln's Highway).",
                     "Space of Burns (suprasternal space).",
                     "Classification of fascial spaces.",
                     "Layers of the cervical fascia."],
                    ["Who defined fascial spaces?",
                     "Why is the word space a misnomer?",
                     "Name the primary maxillary spaces.",
                     "Name the primary mandibular spaces.",
                     "Where does the danger space extend?"])
            },
            {
                "title": "2. Potential Spaces and the Cervical Fascia",
                "content": """(`OMS Reference` [p866-p867]; Fig. 42.9)

Odontogenic infections can often be managed by **tooth extraction, endodontic therapy and surgical treatment including drainage with adequate antibiotic coverage,** but they may spread through the fascial planes of the head and neck to compromise vital structures or involve distant structures: reports exist of **intracranial, orbital and mediastinal** involvement. The **more commonly involved region is the airway,** at presentation or secondary to **postsurgical edema.** New antibiotics and diagnostic techniques have reduced morbidity and mortality dramatically; in an acute life-threatening condition, adhere to sound surgical principles and protocols.

> **Fascial spaces (Shapiro):** "potential spaces between the layers of fascia. These spaces are normally filled with loose connective tissues and various anatomical structures like veins, arteries, glands, lymph nodes, etc. (The word 'space' is a misnomer. There are no voids in the tissues in actual reality)." (`OMS Reference` [p867])

**Organization of the cervical fascia** `[p867]`

- **Superficial fascia.**
- **Deep fascia:** **superficial layer (anterior); pretracheal fascia (middle layer); prevertebral fascia (posterior deep layer).**

**Pus accumulates in these regions, the tissue spaces, none of which is an actual space until pus is formed.** Some are compartments containing the **submandibular salivary glands, the buccal pad of fat or groups of lymph nodes,** surrounded by loose connective tissue that can be stripped by finger pressure to produce a cavity. **Pus destroys the loose connective tissue and separates the anatomical boundaries** as its volume increases, creating an abscess cavity bounded by muscle, tissue and bone. Infection does not spread haphazardly but **accumulates in these potential spaces around the jaws;** detailed knowledge of their **boundaries and related structures** facilitates planning of drainage. Many communicate with each other. Pus, once collected, **penetrates the fascial and muscle barriers and eventually reaches the overlying skin.**

**Muscle and bone** `[p867]`: a muscle is attached to bone by **Sharpey's fibers,** mostly strong and tendinous, but a muscle may be attached partly mainly to the periosteum so that both are readily stripped from the bone: a **potential space deep to the muscle.** Pus **elevates the periosteum** to form an abscess cavity until limited by the more tendinous part of the muscle. The **narrow interval between muscles** also holds loose connective tissue permitting independent movement, where pus can accumulate to form an anatomically defined cavity."""
            },
            {
                "title": "3. Grodinsky and Holyoke (1938): Potential Spaces of the Neck",
                "content": """(`OMS Reference` [p867-p868]; Figs 42.10 and 42.11)

| Space | Description |
|---|---|
| **Space 1** | The potential space **superficial and deep to the platysma muscle** |
| **Space 2** | The space **behind the anterior layer of deep cervical fascia** |
| **Space 3: pretracheal** | Lies **anterior to the trachea.** Infection leads to **mediastinitis.** The fascia **fuses with the pericardium and the parietal pleura,** explaining **empyema and pericardial effusion** in mediastinitis |
| **Space 3A: viscera-vascular space** ("**Lincoln's Highway**", coined by Mosher) | The **carotid sheath** from the jugular foramen and carotid canal at the base of the skull to the pericardium or middle mediastinum. Infection is usually associated with **internal jugular vein thrombophlebitis or carotid artery erosion** |
| **Space 4: danger space** | A potential space **between the alar and prevertebral fascia,** from the **base of the skull to the posterior mediastinum, as far as the diaphragm.** Oropharyngeal infection enters the posterior mediastinum via the **retropharyngeal space to the danger space,** continuous with the posterior mediastinum. Spread from the retropharyngeal space occurs mostly at the **fusion of the alar and visceral fascia between C6 and T4 by rupturing through the alar fascia** |

**Space of Burns: suprasternal space** (Fig. 42.9) `[p868-p869]`: the **superficial fascia splits below the level of the hyoid bone** to form two spaces:

1. The lower part of the roof of the **posterior triangle:** the fascia splits into two layers, both attached to the **clavicle.**
2. The lower part of the roof of the **anterior triangle:** the fascia splits to form the **suprasternal space or space of "Burns".** The layers are attached one to the **anterior,** the other to the **posterior border of the manubrium sterni.**

Between these layers: the **sternal head of the sternocleidomastoid muscle, the communication between the anterior jugular veins, lymph glands, and the interclavicular ligament.**"""
            },
            {
                "title": "4. Classification of Fascial Spaces",
                "content": """(`OMS Reference` [p869])

**Based on the mode of involvement**

- **Direct involvement: primary spaces:** (a) maxillary spaces, (b) mandibular spaces.
- **Indirect involvement: secondary spaces.**

**Spaces involved in odontogenic infections**

| Group | Spaces |
|---|---|
| **Primary maxillary spaces** | **Canine, buccal and infratemporal** spaces |
| **Primary mandibular spaces** | **Submental, buccal, submandibular and sublingual** spaces |
| **Secondary fascial spaces** | **Masseteric, pterygomandibular, superficial and deep temporal, lateral pharyngeal, retropharyngeal, prevertebral spaces, parotid space** |

**Based on clinical significance**

| Region | Spaces |
|---|---|
| **Face** | Buccal, canine, masticatory, parotid |
| **Suprahyoid** | Sublingual, submandibular (submaxillary, submental), pharyngomaxillary (lateral pharyngeal), peritonsillar |
| **Infrahyoid** | Anterovisceral (pretracheal) |
| **Spaces of total neck** | Retropharyngeal, space of the carotid sheath |"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Who defined fascial spaces?** Shapiro: potential spaces between layers of fascia `[p867]`.
* **Layers of deep cervical fascia?** Superficial (anterior), pretracheal (middle), prevertebral (posterior) `[p867]`.
* **Space 3 infection leads to?** Mediastinitis, empyema and pericardial effusion `[p867-p868]`.
* **Lincoln's Highway?** The viscera-vascular space: carotid sheath, with internal jugular thrombophlebitis or carotid erosion `[p868]`.
* **Danger space limits?** Between alar and prevertebral fascia, skull base to diaphragm `[p868]`.
* **Level of spread from retropharyngeal to danger space?** C6 to T4 `[p868]`.
* **Space of Burns?** Suprasternal space in the anterior triangle `[p868]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Grodinsky and Holyoke year?** *1938* `[p867]`.
* **Space 1?** *Superficial and deep to the platysma* `[p867]`.
* **Space 2?** *Behind the anterior layer of deep cervical fascia* `[p867]`.
* **Space 3?** *Pretracheal; fuses with pericardium and parietal pleura* `[p867-p868]`.
* **Who coined Lincoln's Highway?** *Mosher* `[p868]`.
* **Space of Burns contents?** *Sternal head of sternocleidomastoid, anterior jugular vein communication, lymph glands, interclavicular ligament* `[p869]`.
* **Primary maxillary spaces?** *Canine, buccal, infratemporal* `[p869]`.
* **Primary mandibular spaces?** *Submental, buccal, submandibular, sublingual* `[p869]`.
* **Infrahyoid space?** *Anterovisceral (pretracheal)* `[p869]`.
* **Spaces of the total neck?** *Retropharyngeal, carotid sheath* `[p869]`.
* **Which muscle covering true fascia in mastication?** *Outer surface of masseter and inner surface of medial pterygoid* `[p884]`."""
            },
            {
                "title": "Must-Draw Diagram: Fascial Spaces of the Neck",
                "content": "Draw in exam: a sagittal section of the neck showing the pretracheal space, the retropharyngeal space, the alar fascia and the danger space, with the viscera-vascular carotid sheath and the C6 to T4 level, and a second box of the classification of spaces. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Primary versus Secondary Fascial Spaces in Odontogenic Infection",
                "headers": ["Group", "Spaces"],
                "rows": [
                    ["Primary maxillary (direct)", "Canine, buccal, infratemporal"],
                    ["Primary mandibular (direct)", "Submental, buccal, submandibular, sublingual"],
                    ["Secondary (indirect)", "Masseteric, pterygomandibular, superficial and deep temporal, lateral pharyngeal, retropharyngeal, prevertebral, parotid"],
                    ["Source", "OMS Reference [p869]"]
                ]
            }
        ],
        "must_draw": "Draw a sagittal neck section with the pretracheal space, retropharyngeal space, alar fascia, danger space and carotid sheath, with the classification boxes.",
        "viva_questions": [
            "How did Shapiro define fascial spaces? (Answer: Potential spaces between layers of fascia, normally filled with loose connective tissue and structures; the word space is a misnomer. [p867])",
            "Describe the organization of the cervical fascia. (Answer: Superficial fascia and deep fascia, with superficial (anterior), pretracheal (middle) and prevertebral (posterior) layers. [p867])",
            "How does an abscess cavity form in a fascial space? (Answer: Pus destroys loose connective tissue and separates the anatomical boundaries as its volume increases, giving a cavity bounded by muscle, tissue and bone. [p867])",
            "Name the potential spaces of Grodinsky and Holyoke. (Answer: Space 1 around platysma; Space 2 behind the anterior layer of deep cervical fascia; Space 3 pretracheal; Space 3A viscera-vascular; Space 4 danger space. [p867-p868])",
            "Why does pretracheal space infection lead to mediastinitis with empyema? (Answer: The fascia fuses with the pericardium and parietal pleura. [p867-p868])",
            "What is the viscera-vascular space? (Answer: Lincoln's Highway: the carotid sheath from the jugular foramen and carotid canal to the pericardium; internal jugular thrombophlebitis or carotid erosion. [p868])",
            "Describe the danger space. (Answer: Between alar and prevertebral fascia, from the base of the skull to the posterior mediastinum as far as the diaphragm; infection passes from the retropharyngeal space through the alar fascia between C6 and T4. [p868])",
            "Describe the space of Burns. (Answer: Suprasternal space formed by splitting of the superficial fascia in the anterior triangle, attached to the front and back of the manubrium; contains the sternal head of sternocleidomastoid, anterior jugular communication, lymph glands and interclavicular ligament. [p868-p869])",
            "Classify fascial spaces by mode of involvement. (Answer: Primary spaces by direct involvement (maxillary and mandibular) and secondary spaces by indirect involvement. [p869])",
            "List the primary spaces. (Answer: Maxillary: canine, buccal, infratemporal; mandibular: submental, buccal, submandibular, sublingual. [p869])",
            "List the secondary spaces. (Answer: Masseteric, pterygomandibular, superficial and deep temporal, lateral pharyngeal, retropharyngeal, prevertebral, parotid. [p869])",
            "Classify the spaces by clinical significance. (Answer: Face (buccal, canine, masticatory, parotid); suprahyoid (sublingual, submandibular, pharyngomaxillary, peritonsillar); infrahyoid (anterovisceral); total neck (retropharyngeal, carotid sheath). [p869])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 7
    {
        "id": "inf_ch42_primary_maxillary_spaces_lip_canine_palatal_buccal_infratemporal",
        "title": "Primary Maxillary Spaces: Upper Lip, Canine Fossa, Palatal, Buccal and Infratemporal Space Infections",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "13 min read",
        "key_points": [
            "Upper lip abscess from incisors or canines forms on the oral side of orbicularis oris (vestibular); infection can reach the cavernous sinus via the superior labial venous plexus, anterior facial vein and ophthalmic veins, which lack valves (OMS Reference, p869).",
            "Canine fossa (infraorbital space): from maxillary canines, premolars and sometimes the mesiobuccal root of the first molar; nasolabial fold obliterated, lower eyelid edema; drainage through the buccal vestibule above the caninus attachment (p869-p870).",
            "Palatal abscess: well-defined fluctuant swelling to one side of the palate; AP incision down to bone keeping in mind the greater palatine nerve and vessels (p871).",
            "Buccal space lies between buccinator and masseter; contents are the buccal pad of fat, Stenson's duct, facial artery and vein; gum boil if pus is medial to the muscle and extraoral swelling if lateral (p871-p872).",
            "Infratemporal space (retrozygomatic space of Sicher): trismus, temporalis bulge, proptosis; extraoral incision at the upper posterior edge of temporalis within the hairline; risk of cavernous sinus spread via the pterygoid plexus (p872-p876)."
        ],
        "clinical_pearl": "Infection of the upper lip, incisor and canine region can reach the cavernous sinus because the superior labial, anterior facial and ophthalmic veins have no valves; an infratemporal space infection is likewise always a serious event because of the pterygoid plexus.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the surgical anatomy, clinical features and drainage of the canine space and the buccal space infections.",
                     "Discuss infratemporal space infection: its causes, boundaries, clinical features, drainage and spread."],
                    ["Canine fossa infection.",
                     "Buccal space abscess.",
                     "Palatal abscess and its drainage.",
                     "Infratemporal space infection.",
                     "Differential diagnosis of upper lip swelling.",
                     "Cavernous sinus thrombophlebitis from odontogenic infection."],
                    ["Name the boundaries of the buccal space.",
                     "Which teeth cause canine space infection?",
                     "What is the E of Vesalius?",
                     "Name two differential diagnoses of buccal space swelling.",
                     "Why does upper lip infection reach the cavernous sinus?"])
            },
            {
                "title": "2. Upper Lip Infection and Differential Diagnosis of Upper Lip Swelling",
                "content": """(`OMS Reference` [p869])

**Upper lip.** An abscess in the upper incisor or canine region leads to infection of the base of the upper lip. It forms **on the oral side of the orbicularis oris muscle** and is therefore a **vestibular abscess,** pointing in the vestibule. The direction is guided by the **origin of orbicularis oris beneath the anterior nasal spine,** so the abscess points **towards the apex of the lateral incisor.** It rarely points in the floor of the nose, where it can be mistaken for a **boil of the nose.** Involvement of the upper lip on the **outer surface of orbicularis oris** occurs due to skin infections such as **furuncle.**

Infections of the upper lip, incisor and canine area may give **orbital cellulitis or cavernous sinus thrombophlebitis.** The path: **superior labial venous plexus to the anterior facial vein, then retrograde via the ophthalmic veins to the cavernous sinus,** facilitated by the **absence of valves in these veins.**

**Treatment:** antibiotic therapy; incision and drainage; extraction of the offending tooth or root canal treatment.

**Differential diagnosis of swellings of the upper lip** `[p869]`

| Cause | Features |
|---|---|
| Trauma to the upper lip | Can produce a considerable swelling |
| Trauma to an upper incisor | Swelling of the lip; starts to subside after 48 hours |
| Hypersensitivity reactions | **Allergic swelling** with local application of substances from toothpaste to lipstick; soft, nontender; reduces with **antihistaminics** |
| Other edematous swellings: **Melkersson-Rosenthal syndrome** (as printed: Merkerson-Rosenthal) | **Swollen lip, fissured tongue and facial palsy.** Lip biopsy shows **noncaseating Langhan's giant cell granulomas:** with neuropathy, likely **sarcoidosis;** with granulomatous bowel disease, **Crohn's disease** |
| Cysts | Cysts of the jaws produce vestibular swelling enlarging the lip, such as **nasopalatine cyst** or any odontogenic cyst in the upper incisor region |
| **Nasolabial cyst** | Prominent swelling in the region of the nasolabial fold, lying against bone between the ala of the nose and upper lip |
| Neoplasms | **Pleomorphic adenoma or mucoepidermoid carcinoma** may arise in labial tissues; usually firm |"""
            },
            {
                "title": "3. Canine Fossa (Infraorbital Space) Infection",
                "content": """(`OMS Reference` [p869-p870]; Figs 42.12 to 42.14)

**Causes:** odontogenic infections; nasal infections (less frequent). A periapical abscess of cuspids usually presents as **labial sulcus swelling,** less commonly as palatal swelling. A periapical abscess discharging buccally from an upper canine or first premolar may lead to pus in the **canine fossa, deep to the muscles of facial expression moving the upper lip.**

**Teeth involved:** **maxillary canines and premolars, and sometimes the mesiobuccal root of the first molars.** The abscess discharges buccally **superior to the origin of the caninus muscle** and pus accumulates in the canine fossa.

**Boundaries (Fig. 42.12)**

- **Superiorly:** levator labii superioris alaeque nasi, levator labii superioris and zygomaticus minor muscles.
- **Inferiorly:** caninus muscle.
- **Anteriorly:** orbicularis oris.
- **Posteriorly:** buccinator muscle.
- **Medially:** anterolateral surface of the maxilla.

**Canine with a short root:** pus from a periapical abscess emerges and points in the **upper buccal sulcus,** as the buccinator has no attachment to bone anterior to the first molar. **Canine with a long root:** the apex is **above the origin of the canine muscle but below the origin of the quadratus muscle;** pus may emerge above the origin of levator anguli oris, escaping to the space between **levator labii superioris and levator labii superioris alaeque nasi** (containing branches of the **infraorbital nerve and blood vessels**). It may spread **anteriorly** through the gap between the angular and infraorbital heads of the quadratus muscle and emerge under the skin **just below the inner corner of the eye,** or **posteriorly** between the infraorbital and zygomatic heads, emerging just **below the outer corner of the eye.**

**Clinical features (Figs 42.13, 42.14)** `[p870]`

- **Swelling of cheek and upper lip** (vestibular abscess); **obliteration of the nasolabial fold** (pus in the canine fossa); **drooping of the angle of the mouth;** **edema of the lower eyelid** (pointing below the medial corner).
- **Early phase** (first or second day): inflammatory enlargement of the upper lip, drooping angle of the mouth, obliterated nasolabial fold, periorbital edema.
- **Late phase** (second or third day): marked periorbital edema forcing the eyelid to close; redness and marked tenderness of facial tissues.
- **Chronic stage:** a **chronic fistula** in the cleft between **levator labii superioris alaeque nasi and zygomaticus minor** near the **medial canthus.**
- **Intraoral:** the offending tooth is **mobile and tender to percussion.**

**Incision and drainage:** through the **mucosa of the buccal vestibule in the region of the lateral incisor and canine.** A **curved mosquito forceps** is inserted **superior to the attachment of the caninus muscle** and the infraorbital space is entered; pus is evacuated; a drain is inserted and secured to one margin with a suture."""
            },
            {
                "title": "4. Palatal Abscess",
                "content": """(`OMS Reference` [p871]; Figs 42.15A to D)

**Involvement:** **periodontal abscesses from palatal pockets** and **apical abscesses from the palatal roots of posterior teeth.** Occasionally the **lateral incisor** is the frequent cause, as infection can migrate **posteriorly as far as the soft palate** owing to the more palatal orientation of its roots.

**Boundaries:** the **cortical plate of the hard palate inferiorly,** the overlying **periosteum and mucosa superiorly,** and **laterally the alveolar process of the maxilla and the teeth.**

**Clinical features:** a **well-defined, circumscribed fluctuant swelling** confined to one side of the palate adjacent to the offending tooth. Discoloration may not be present. The offending tooth is **tender to percussion.**

**Incision and drainage:** an **AP (anteroposterior) incision** through the mucosa **down to the bone,** keeping in mind the course of the **greater palatine nerve and vessels.** A curved mosquito forceps is inserted and pus evacuated; a **small piece of rubber drain** is inserted and secured with a suture. (Fig. 42.15B: plan the incision **along the medial border of the swelling** to avoid damage to the palatine arteries; the offending tooth should be extracted or treated endodontically.)"""
            },
            {
                "title": "5. Buccal Space Infection",
                "content": """(`OMS Reference` [p871-p872]; Figs 42.16 to 42.18)

> **Buccal space:** "Buccal space is the potential space **between buccinator and masseter muscle.**" (`OMS Reference` [p871])

**Boundaries:** anteromedially, **buccinator;** posteromedially, **masseter overlying the anterior border of the ramus;** laterally, **forward extension of deep fascia from the parotid capsule and platysma;** inferiorly, **attachment of the deep fascia to the mandible and depressor anguli oris;** superiorly, the **zygomatic process of the maxilla and zygomaticus major and minor.**

**Contents:** **buccal pad of fat, Stenson's (parotid) duct, facial artery and vein.**

**Teeth commonly involved:** maxillary and mandibular premolars and molars. The **position of the root tip relative to the origin of the buccinator** decides spread **intraorally into the vestibule or deep into the buccal space.** In **pericoronitis of the lower third molar,** pus can travel forward along the channel formed by the muscle attached to the **sloping external oblique ridge** and the body of the mandible, pooling intraorally opposite the first or second molars; if pus **penetrates the muscle in the retromolar area,** it is directed **laterally into the buccal space.**

**Clinical features** (Figs 42.18A to C): pus on the **oral side** of the muscle gives a **"gum boil"** in the vestibule. Pus **lateral to the muscle** gives a prominent extraoral swelling from the **lower border of the mandible to the infraorbital margin** and from the **anterior margin of masseter to the corner of the mouth;** sometimes lower eyelid edema.

**Spread:** continuation with the **pterygomandibular space to the infratemporal space along the fascia accompanying Stenson's duct;** to the **submasseteric space** if infection tracks backwards and penetrates the **parotidomasseteric fascia.**

**Incision and drainage:** **horizontal incision through the oral mucosa of the cheek in the premolar-molar region.** If pus is lateral to the muscle, penetrate the muscle with curved mosquito forceps to enter the buccal space. Drain placed and secured with a suture.

**Differential diagnosis**

- **Cellulitis (Haemophilus influenzae):** usually in infants and children **under 3 years;** high fever for at least 24 hours before the clinical manifestations.
- **Erysipelas:** rapid onset, **dark red swelling,** frequently associated **otitis media.**
- **Crohn's disease (recurrent buccal space abscess):** segmental transmural intestinal disease with intermittent abdominal pain, fever, weight loss and diarrhea; inflammatory granulomas along the whole GI tract from mouth to anus; granulomatous lesions and ulcerations can progress to buccal space abscess."""
            },
            {
                "title": "6. Infratemporal Fossa Space Infection",
                "content": """(`OMS Reference` [p872-p876]; Figs 42.19 and 42.20)

**Other name:** **"retrozygomatic space"** (Sicher), partly situated behind the zygomatic bone. It is continuous with the upper part of the **pterygomandibular space** anteriorly but **separated from it by the lateral pterygoid muscle** posteriorly; it forms the **upper extremity of the pterygomandibular space.**

**Involvement:** infection of the **buccal roots of the maxillary second and third molars,** particularly **unerupted third molars;** **local anesthesia injections with contaminated needles in the tuberosity area;** spread from other spaces.

**Boundaries** `[p873]`

- **Laterally:** ramus of the mandible, temporalis muscle and its tendon.
- **Medially:** medial pterygoid plate, lateral pterygoid muscle, medial pterygoid muscle, lower part of the temporal fossa of the skull and lateral wall of the pharynx.
- **Superiorly:** infratemporal surface of the greater wing of the sphenoid and the zygomatic arch.
- **Inferiorly:** lateral pterygoid muscle (floor); its lower head marks the border between the pterygomandibular and infratemporal spaces.
- **Anteriorly:** infratemporal surface of the maxilla.
- **Posteriorly:** parotid gland.

**Contents:** origins of the **medial and lateral pterygoid muscles;** the **pterygoid venous plexus;** traversed by the **internal maxillary artery, mandibular nerve and middle meningeal artery.**

**Clinical features** (Figs 42.20A to F) `[p874]`: **Extraoral:** (i) **trismus,** marked limitation of oral opening; (ii) **bulging of the temporalis muscle;** (iii) **marked swelling of the face on the affected side in front of the ear,** over the TMJ area, behind the zygomatic process; (iv) the **eye is often closed and proptosed.** **Intraoral:** swelling in the **tuberosity area;** temperature **up to 104 degrees F.**

**Incision and drainage** `[p875-p876]`

- **Intraoral approach** (trismus not marked, fluctuation detected early): incision in the **buccal vestibule opposite the second and third molars;** explore **medial to the coronoid process and temporalis muscle, upwards and backwards,** with a sinus forceps or curved hemostat; a small **corrugated rubber drain** secured to the mucosa with a suture.
- **Extraoral approach** (severe intractable infection; the only method): incision at the **upper and posterior edge of the temporalis muscle, within the hairline;** sinus forceps directed **upwards and medially;** drain secured to the skin; dressing.
- Despite prompt treatment, the condition resolves slowly; **restriction of mouth opening persists for weeks** and improves with **active jaw physiotherapy.** If it fails: **temporalis myotomy** and **excision of the coronoid process.**

**Spread** `[p876]`: upwards to the **temporal space;** inferiorly perforating the lateral pterygoid to the **pterygomandibular space.** Infratemporal space infection is **always a serious event** because of the **pterygoid plexus of veins,** from which infection can track to the **cavernous sinus** via (i) **deep facial veins** or (ii) **emissary veins,** and directly via foramina to the middle cranial fossa. Emissary veins connect through the **sphenoidal emissary foramen (E of Vesalius), foramen lacerum, foramen spinosum and foramen ovale.** Rarely it involves the CNS: **headache, irritability, photophobia, vomiting and drowsiness.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Why does an upper lip infection reach the cavernous sinus?** Veins without valves: superior labial plexus to anterior facial vein to ophthalmic veins `[p869]`.
* **Sign of canine fossa abscess?** Obliterated nasolabial fold, lower eyelid edema `[p870]`.
* **Where is the canine space drained?** Buccal vestibule, curved mosquito forceps superior to caninus attachment `[p870]`.
* **Palatal incision caution?** Greater palatine nerve and vessels `[p871]`.
* **Buccal space contents?** Buccal pad of fat, Stenson's duct, facial artery and vein `[p872]`.
* **Gum boil means?** Pus on the oral side of buccinator `[p872]`.
* **Infratemporal space synonym?** Retrozygomatic space (Sicher) `[p872]`.
* **Trismus relief failing?** Temporalis myotomy, coronoid excision `[p876]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Upper lip abscess lies relative to orbicularis oris?** *Oral side (vestibular)* `[p869]`.
* **Mistaken for a boil of the nose?** *Abscess pointing in the floor of the nose* `[p869]`.
* **Melkersson-Rosenthal triad?** *Swollen lip, fissured tongue, facial palsy* `[p869]`.
* **Nasolabial cyst site?** *Between the ala of the nose and upper lip* `[p869]`.
* **Canine boundaries?** *Levator labii superioris alaeque nasi (above), caninus (below), orbicularis oris (front), buccinator (behind), maxilla (medial)* `[p870]`.
* **Late phase of canine space infection?** *Second or third day: eyelid closed, redness, tenderness* `[p870]`.
* **Chronic fistula of canine fossa infection?** *Near the medial canthus* `[p870]`.
* **Palatal abscess incision?** *AP incision to bone; rubber drain* `[p871]`.
* **Buccal space limits?** *Buccinator and masseter* `[p871]`.
* **Cellulitis of the buccal space in infants?** *Haemophilus influenzae, under 3 years* `[p872]`.
* **Erysipelas?** *Dark red swelling, otitis media* `[p872]`.
* **Infratemporal features?** *Trismus, temporalis bulge, proptosis, tuberosity swelling, temperature to 104 degrees F* `[p874]`.
* **Intraoral infratemporal incision?** *Vestibule opposite second and third molars* `[p875]`.
* **Emissary foramina?** *Sphenoidal emissary (E of Vesalius), lacerum, spinosum, ovale* `[p876]`."""
            },
            {
                "title": "Must-Draw Diagram: Maxillary Spaces and Their Drainage",
                "content": "Draw in exam: a lateral face showing the canine fossa, buccal space and infratemporal space with their boundaries and the incisions (vestibular for canine and buccal, upper posterior temporalis for infratemporal), plus the valveless venous route from the lip to the cavernous sinus. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Canine Space versus Buccal Space versus Infratemporal Space Infection",
                "headers": ["Feature", "Canine space", "Buccal space", "Infratemporal space"],
                "rows": [
                    ["Teeth", "Maxillary canines, premolars, mesiobuccal root of first molar", "Maxillary and mandibular premolars and molars", "Buccal roots of maxillary second and third molars, unerupted third molars; contaminated tuberosity injection"],
                    ["Key features", "Obliterated nasolabial fold; lower eyelid edema; drooping of mouth angle", "Gum boil intraorally; swelling from mandibular border to infraorbital margin", "Trismus; temporalis bulge; proptosis; tuberosity swelling; temperature up to 104 degrees F"],
                    ["Drainage", "Buccal vestibule at lateral incisor and canine; mosquito forceps above caninus", "Horizontal mucosal incision in premolar-molar region; penetrate buccinator if lateral", "Intraoral opposite second and third molars, or extraoral above hairline at upper posterior temporalis"],
                    ["Serious spread", "Chronic fistula near medial canthus", "Pterygomandibular, infratemporal, submasseteric", "Temporal, pterygomandibular spaces; cavernous sinus via pterygoid plexus"],
                    ["Source", "OMS Reference [p869-p870]", "OMS Reference [p871-p872]", "OMS Reference [p872-p876]"]
                ]
            }
        ],
        "must_draw": "Draw a lateral face with the canine, buccal and infratemporal spaces, their drainage incisions and the valveless venous route to the cavernous sinus.",
        "viva_questions": [
            "Why does an upper lip abscess point in the vestibule? (Answer: It forms on the oral side of orbicularis oris, guided by the origin of the muscle beneath the anterior nasal spine, pointing towards the lateral incisor apex. [p869])",
            "Describe the route of spread from the upper lip to the cavernous sinus. (Answer: Superior labial venous plexus to anterior facial vein, then retrograde via ophthalmic veins; no valves in these veins. [p869])",
            "Give the differential diagnosis of upper lip swelling. (Answer: Trauma to the lip or incisor, allergic swelling, Melkersson-Rosenthal syndrome, nasopalatine or odontogenic cysts, nasolabial cyst, pleomorphic adenoma or mucoepidermoid carcinoma. [p869])",
            "Which teeth cause canine space infection and what are its boundaries? (Answer: Canines, premolars and mesiobuccal root of first molars; boundaries: levator labii superioris alaeque nasi and others above, caninus below, orbicularis oris front, buccinator behind, maxilla medially. [p869-p870])",
            "Describe the clinical features of canine fossa infection. (Answer: Swelling of cheek and upper lip, obliterated nasolabial fold, drooping of angle of mouth, lower eyelid edema, periorbital edema forcing eyelid closed in the late phase, tender mobile tooth. [p870])",
            "How is the canine space drained? (Answer: Through the buccal vestibule at the lateral incisor and canine with curved mosquito forceps passed superior to the caninus attachment; drain secured by suture. [p870])",
            "What causes a palatal abscess and how is it drained? (Answer: Palatal pockets and palatal roots, sometimes lateral incisor; AP incision to bone avoiding the greater palatine nerve and vessels, rubber drain. [p871])",
            "Define the buccal space and list its boundaries and contents. (Answer: Between buccinator and masseter; bounded by buccinator, masseter, parotid fascia and platysma, depressor anguli oris and zygomaticus muscles; contains buccal pad of fat, Stenson's duct, facial artery and vein. [p871-p872])",
            "What decides whether infection forms a gum boil or buccal space abscess? (Answer: The position of the root tip relative to the origin of buccinator. [p872])",
            "How is buccal space infection drained? (Answer: Horizontal incision through cheek mucosa in the premolar-molar region, penetrating buccinator with curved mosquito forceps if pus is lateral; drain secured. [p872])",
            "Give the differential diagnosis of buccal space infection. (Answer: Haemophilus influenzae cellulitis in children under 3, erysipelas with otitis media, Crohn's disease with recurrent buccal abscess. [p872])",
            "What are the causes and boundaries of infratemporal space infection? (Answer: Buccal roots of maxillary second and third molars, contaminated tuberosity injections; bounded by ramus, temporalis, pterygoids, sphenoid greater wing, zygomatic arch, maxilla and parotid. [p872-p873])",
            "Describe the clinical features and drainage of infratemporal space infection. (Answer: Trismus, bulging temporalis, swelling before the ear, proptosed closed eye, tuberosity swelling, fever to 104 degrees F; intraoral vestibular incision medial to coronoid or extraoral incision at the upper posterior temporalis within the hairline. [p874-p876])",
            "How may infratemporal infection reach the cavernous sinus? (Answer: Pterygoid plexus via deep facial veins or emissary veins through the sphenoidal emissary foramen, foramen lacerum, spinosum and ovale. [p876])",
            "What can be done if trismus persists after infratemporal infection? (Answer: Active physiotherapy; if it fails, temporalis myotomy and excision of the coronoid process. [p876])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 8
    {
        "id": "inf_ch42_primary_mandibular_spaces_submental_submandibular_sublingual",
        "title": "Primary Mandibular Spaces: Submental, Submandibular and Sublingual Space Infections",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "11 min read",
        "key_points": [
            "Submental space is involved most frequently from the six anterior mandibular teeth perforating below the mentalis origin labially and the mylohyoid lingually; board-like taut skin and midline swelling; transverse skin incision below the symphysis (OMS Reference, p876-p877).",
            "Submandibular space lies between the anterior and posterior bellies of digastric, is involved most frequently from mandibular molars (pus through the lingual plate below the mylohyoid attachment); incision 1.5-2 cm long, 2 cm below the lower border of the mandible in skin creases (p877-p878).",
            "Sublingual space is a V-shaped trough lateral to tongue muscles, involved by incisors, canines, premolars and sometimes first molars (apices above mylohyoid); raised floor of mouth and protrusion of the tongue affected (p879-p880).",
            "Sublingual intraoral incision is made close to the lingual plate lateral to the sublingual plica; Wharton's duct, sublingual vessels and the lingual nerve lie medial (p880).",
            "Sublingual and submandibular infection crosses the midline and can reach the pterygomandibular and parapharyngeal spaces (p878-p880)."
        ],
        "clinical_pearl": "Teeth whose apices lie above the mylohyoid (incisors, canines, premolars, first molars) send pus to the sublingual space, and those below (molars) to the submandibular space; in sublingual drainage stay lateral to the sublingual plica, since the lingual nerve, Wharton's duct and the sublingual vessels lie medial.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the surgical anatomy, clinical features and surgical drainage of submandibular and sublingual space infections.",
                     "Discuss infections of the submental space and their management."],
                    ["Submental space abscess.",
                     "Submandibular space infection and its drainage.",
                     "Sublingual space abscess.",
                     "Differential diagnosis of submandibular swelling.",
                     "Intraoral drainage of sublingual space."],
                    ["Name the boundaries of the submental space.",
                     "Which structures lie in the sublingual space?",
                     "Where is the skin incision for submandibular space drainage?",
                     "Which muscle separates the sublingual and submental spaces?",
                     "Where do the submandibular and sublingual spaces communicate?"])
            },
            {
                "title": "2. Submental Space",
                "content": """(`OMS Reference` [p876-p877]; Figs 42.21 to 42.23)

**Involvement:** most frequently from infections of the **six anterior mandibular teeth,** perforating the cortical plate **below the origin of mentalis labially and of mylohyoid lingually.** The space can be involved secondarily through **submental lymph nodes** after lymphatic spread from **lower incisors, lower lip, skin over the chin, anterior floor of the mouth, tip of the tongue and sublingual tissues.**

**Boundaries (Fig. 42.21):** **lateral:** lower border of the mandible and the **anterior bellies of digastric;** **superior:** mylohyoid muscle; **inferior:** the suprahyoid portion of the investing layer of deep cervical fascia, covered by platysma, superficial fascia and skin.

**Contents:** **submental lymph nodes and anterior jugular veins.** The nodes lie embedded in adipose tissue, so **submental abscesses tend to remain well circumscribed.**

**Clinical features** `[p877]`: **extraoral:** distinct firm **midline swelling beneath the chin;** overlying skin **board-like and taut;** fluctuation may be present. **Intraoral:** anterior teeth nonvital, fractured or carious; the offending tooth may be tender and mobile; **discomfort on swallowing.**

**Incision and drainage** (Figs 42.23A and B): **transverse skin incision below the symphysis of the mandible;** blunt dissection with **Kelly's or sinus forceps upward and backward;** a small **corrugated rubber drain** secured to one margin of the wound with a suture.

**Spread:** (i) **posteriorly to the submandibular space,** or (ii) discharge **on the face in the submental region.**"""
            },
            {
                "title": "3. Submandibular Space",
                "content": """(`OMS Reference` [p877-p879]; Figs 42.24 to 42.27)

> **Submandibular space:** "The space lies **between the anterior and posterior bellies of digastric muscles.**" (`OMS Reference` [p877])

Its upper part lies beneath the inferior border of the mandible and its lower part deep to the investing layer of deep cervical fascia. The submandibular spaces are considered **anterior extensions of the parapharyngeal space.**

**Involvement:** most frequently from **mandibular molars;** pus **perforates the lingual cortical plate inferior to the mylohyoid attachment** and passes directly into the space. Also: infection of the **submandibular salivary gland** via lymphatics to the submandibular nodes; extension from the **submental space** or submental nodes; the **posterior part of the sublingual space;** the **middle third of the tongue, posterior floor of the mouth, maxillary teeth, cheek, maxillary sinus and palate.**

**Boundaries (Fig. 42.24)** `[p878]`

- **Anteromedially:** floor formed by **mylohyoid,** covered by loose areolar tissue and fat.
- **Posteromedially:** **hyoglossus.**
- **Superolaterally:** medial surface of the mandible below the mylohyoid ridge.
- **Anterosuperiorly:** anterior belly of digastric.
- **Posterosuperiorly:** posterior belly of digastric, stylohyoid and stylopharyngeus.
- **Laterally:** platysma, superficial fascia and skin.

**Contents:** **superficial lobe of the submandibular salivary gland, submandibular lymph nodes, facial artery and vein.**

**Clinical features** (Figs 42.25A and B) `[p878]`: **extraoral:** firm swelling in the submandibular region below the lower border of the mandible, generalized constitutional symptoms, some tenderness, redness of the skin. **Intraoral:** teeth sensitive to percussion, teeth mobile, **dysphagia, moderate trismus.**

**Incision and drainage** (Figs 42.26A and B): an incision **1.5 to 2 cm long, 2 cm below the lower border of the mandible, in the skin creases;** incise skin and subcutaneous tissues; a **sinus forceps** is inserted **superiorly and posteriorly on the lingual side of the mandible below the mylohyoid** to release pus; **corrugated rubber drain** secured with a suture and dressing. (Fig. 42.26B: an intraoral incision is also shown.)

**Spread** `[p878-p879]`

- **No major anatomic barriers** between the two submandibular spaces and the submental space; infection extends into the submental space.
- No barriers, so infection **crosses the midline** to the contralateral submandibular space.
- **Communicates with the sublingual space around the posterior border of the mylohyoid** (Fig. 42.27).
- **Backwards to the parapharyngeal spaces.**
- By **direct continuity,** influenced by the **mylohyoid attachment relative to the level of the mandibular root apices.**

**Differential diagnosis** `[p879]`: **secondary deposits of a malignant neoplasm;** **lymphoma** in upper neck nodes (may necrose and present as a fluctuant swelling); **TB lymphadenitis.** Neoplastic infiltration produces swelling and induration resembling cellulitis, but **redness of the skin and tenderness are less marked.** Incision would reveal **fragments of necrotic tissue with liquefied neoplasm;** **biopsy establishes the diagnosis.**"""
            },
            {
                "title": "4. Sublingual Space",
                "content": """(`OMS Reference` [p879-p881]; Figs 42.28 to 42.30)

> **Sublingual space:** "This space is a **V-shaped trough lying lateral to muscles of tongue,** including hyoglossus, genioglossus and geniohyoid." (`OMS Reference` [p879])

**Involvement:** **mandibular incisors, canines, premolars and sometimes first molars;** their apices are **superior to the mylohyoid.** The infection perforates the lingual cortical plate **below the level of the mucosa of the floor of the mouth** into the sublingual space. It is a **paired space; the two sides communicate anteriorly;** it communicates with the submandibular space around the posterior border of mylohyoid.

**Boundaries (Fig. 42.28)** `[p880]`: **superiorly** only the **mucosa of the floor of the mouth;** **inferiorly** the mylohyoid; **laterally** the medial side of the mandible above the mylohyoid; **medially** hyoglossus, genioglossus and geniohyoid; **posteriorly** the hyoid bone.

**Contents:** geniohyoid and genioglossus, the hyoglossus muscle complex; **deep part of the submandibular salivary gland and its duct anteriorly, the sublingual salivary gland, the lingual nerve and the hypoglossal nerve.**

**Clinical features** (Figs 42.29A to G) `[p880]`: **extraoral:** little or no swelling; lymph nodes may be enlarged and tender; pain on deglutition; speech may be affected. **Intraoral:** firm painful swelling in the floor of the mouth on the affected side; **the floor of the mouth is raised; the tongue may be pushed superiorly, causing airway obstruction;** the **ability to protrude the tongue beyond the vermilion border of the upper lip is affected.**

**Incision and drainage** (Fig. 42.30) `[p880]`

- **Intraorally:** incision **close to the lingual cortical plate, lateral to the sublingual plica,** because the **sublingual nerve is deeply placed** and less likely to be damaged. The other important structures lie **medial to the plica:** **Wharton's duct, sublingual artery and veins and the lingual nerve.** Sinus forceps are inserted and opened to evacuate pus.
- **Extraorally:** when both submental and sublingual spaces contain pus, drain via a **skin incision in the submental region,** pushing a **closed sinus forceps through the mylohyoid.** When the submandibular space is involved, a sublingual abscess is approached through an incision over the submandibular space, **via the submandibular space.**
- Through-and-through intra- to extraoral drainage (Fig. 42.30).

**Spread** `[p880-p881]`

- Infection **always crosses the midline** and can affect the opposite side.
- From the **posteroinferior part,** it can spread around the **submandibular gland into the submandibular space,** and posteriorly via the **tunnel under the superior constrictor for the styloglossus** into the **pterygomandibular and parapharyngeal spaces.**
- Via lymphatics to the **submental or submandibular nodes.**
- The sublingual space is separated from the submental space by the **mylohyoid, which forms a complete diaphragm** in the floor of the mouth; spread to the submental region occurs most often by **lymphatic spread to the submental nodes.** In some patients infection can spread to the submental space through **apertures in the muscle formed by perforating arteries** (anastomosis between the sublingual and submandibular arteries, accompanying the nerves to the mylohyoid)."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Skin of the submental abscess?** Board-like and taut `[p877]`.
* **Incision for submental space?** Transverse skin incision below the symphysis; Kelly's or sinus forceps `[p877]`.
* **Submandibular space lies between?** Anterior and posterior bellies of digastric `[p877]`.
* **Submandibular incision?** 1.5-2 cm, 2 cm below the lower border of the mandible, in skin creases `[p878]`.
* **Differential diagnosis of submandibular swelling?** Secondary deposits, lymphoma, TB lymphadenitis `[p879]`.
* **Sublingual space shape?** V-shaped trough lateral to the tongue muscles `[p879]`.
* **Airway danger in the sublingual space?** Tongue pushed superiorly `[p880]`.
* **Intraoral incision site?** Lateral to the sublingual plica `[p880]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Submental contents?** *Submental lymph nodes and anterior jugular veins* `[p876]`.
* **Why is a submental abscess circumscribed?** *Nodes embedded in adipose tissue* `[p876]`.
* **Submental spread?** *Posteriorly to the submandibular space or onto the face* `[p877]`.
* **Submandibular as extension of?** *Parapharyngeal space (anterior extensions)* `[p877]`.
* **Contents of the submandibular space?** *Superficial lobe of the gland, nodes, facial artery and vein* `[p878]`.
* **Submandibular intraoral signs?** *Percussion sensitivity, mobility, dysphagia, moderate trismus* `[p878]`.
* **Crosses the midline?** *Submandibular (no barriers) and sublingual (always)* `[p878-p880]`.
* **Sublingual contents?** *Deep submandibular gland and duct, sublingual gland, lingual and hypoglossal nerves* `[p880]`.
* **Complete diaphragm of the floor of the mouth?** *Mylohyoid* `[p880]`.
* **Tunnel to the pterygomandibular space?** *Under the superior constrictor for the styloglossus* `[p880]`.
* **Perforating arteries?** *Sublingual and submandibular anastomosis through the mylohyoid* `[p881]`."""
            },
            {
                "title": "Must-Draw Diagram: Mylohyoid and the Mandibular Spaces",
                "content": "Draw in exam: a coronal section of the mandible with the mylohyoid sling, the sublingual space above it and the submandibular space below, the root apices of the molars and premolars, and the three incisions (submental transverse, submandibular 2 cm below the border, sublingual lateral to the plica). View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Submental versus Submandibular versus Sublingual Space Infection",
                "headers": ["Feature", "Submental", "Submandibular", "Sublingual"],
                "rows": [
                    ["Source", "Six anterior mandibular teeth; submental nodes", "Mandibular molars (below mylohyoid); gland, nodes, other spaces", "Incisors, canines, premolars, sometimes first molars (above mylohyoid)"],
                    ["Extraoral", "Firm midline swelling; board-like taut skin", "Firm swelling below the mandibular border, redness, constitutional symptoms", "Little or no swelling; tender nodes"],
                    ["Intraoral", "Nonvital or fractured anterior teeth; discomfort on swallowing", "Percussion sensitive, mobile teeth; dysphagia; moderate trismus", "Raised floor of mouth; tongue pushed up; airway obstruction"],
                    ["Drainage", "Transverse incision below symphysis; Kelly or sinus forceps", "1.5-2 cm skin crease incision 2 cm below the border; forceps lingual to the mandible below mylohyoid", "Intraoral lateral to the sublingual plica; or through submental or submandibular route"],
                    ["Source", "OMS Reference [p876-p877]", "OMS Reference [p877-p879]", "OMS Reference [p879-p881]"]
                ]
            }
        ],
        "must_draw": "Draw a coronal section of the mandible with the mylohyoid, sublingual and submandibular spaces, the root apices and the three drainage incisions.",
        "viva_questions": [
            "Which teeth involve the submental space and how? (Answer: The six anterior mandibular teeth, perforating below the origin of mentalis labially and mylohyoid lingually; also lymphatic spread to the submental nodes. [p876])",
            "Give the boundaries and contents of the submental space. (Answer: Lateral lower border of mandible and anterior bellies of digastric, superior mylohyoid, inferior investing fascia with platysma; contents submental nodes and anterior jugular veins. [p876])",
            "Describe the clinical features and drainage of the submental space abscess. (Answer: Firm midline swelling with taut board-like skin; transverse incision below the symphysis, blunt dissection with Kelly's forceps upward and backward, corrugated drain. [p877])",
            "Define the submandibular space and list its boundaries. (Answer: Between the anterior and posterior bellies of digastric; mylohyoid and hyoglossus floor, medial mandible, digastric, stylohyoid, stylopharyngeus, platysma and skin. [p877-p878])",
            "Which sources involve the submandibular space? (Answer: Mandibular molars, submandibular gland, submental space or nodes, posterior sublingual space, middle third of tongue, posterior floor of mouth, maxillary teeth, cheek, sinus and palate. [p877-p878])",
            "Describe drainage of the submandibular space. (Answer: 1.5-2 cm skin crease incision 2 cm below the mandibular border, sinus forceps superiorly and posteriorly on the lingual side below the mylohyoid, corrugated drain. [p878])",
            "How does submandibular space infection spread? (Answer: To the submental space, across the midline, to the sublingual space around the posterior mylohyoid, to the parapharyngeal spaces, and by direct continuity. [p878-p879])",
            "Give the differential diagnosis of a submandibular swelling. (Answer: Secondary deposits of a malignant neoplasm, lymphoma, TB lymphadenitis; neoplastic infiltration gives less redness and tenderness; biopsy confirms. [p879])",
            "Describe the sublingual space. (Answer: A V-shaped trough lateral to hyoglossus, genioglossus and geniohyoid, paired and communicating anteriorly, and with the submandibular space around the posterior mylohyoid. [p879-p880])",
            "Which teeth involve the sublingual space and why? (Answer: Incisors, canines, premolars and sometimes first molars, because the apices lie superior to the mylohyoid. [p879])",
            "List the contents of the sublingual space. (Answer: Geniohyoid, genioglossus, hyoglossus complex, deep part of submandibular gland and duct, sublingual gland, lingual nerve, hypoglossal nerve. [p880])",
            "Describe the clinical features of sublingual space infection. (Answer: Little extraoral swelling, tender nodes, painful deglutition, altered speech; raised floor of mouth, tongue pushed superiorly with airway obstruction, tongue protrusion beyond the upper lip affected. [p880])",
            "How is the sublingual space drained intraorally and why there? (Answer: Incision close to the lingual plate lateral to the sublingual plica; Wharton's duct, sublingual vessels and the lingual nerve lie medial. [p880])",
            "How is the sublingual space drained extraorally? (Answer: Through a submental skin incision pushing closed sinus forceps through the mylohyoid, or via the submandibular space. [p880])",
            "How does sublingual infection spread? (Answer: Across the midline, around the submandibular gland to the submandibular space, through the tunnel under the superior constrictor to the pterygomandibular and parapharyngeal spaces, by lymphatics to submental or submandibular nodes, and to the submental space through the mylohyoid perforating artery apertures. [p880-p881])"
        ]
    }
]
