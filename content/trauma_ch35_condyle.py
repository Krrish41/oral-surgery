# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 7, Maxillofacial Trauma
Chapter 35: Fractures of the Condylar Process of Mandible and its Management (OMS Reference, PDF pages 606-617; p617 ends with the bibliography, p618 is blank and p619 is the Section 8 divider)

Essay topics:

1. Incidence and Classification of Condylar Fractures: Unilateral or Bilateral, Rowe and Killey, MacLennan and Wassmund
2. Comprehensive and Other Classifications: Lindhal, Thoma, and Spiessel and Schroll
3. Etiology and Mechanism of Condylar Fractures
4. Diagnostic Findings and Clinical Features of Condylar Fractures
5. Nonsurgical Management of Condylar Fractures
6. Surgical Correction of Condylar Fractures: Indications, Approaches and Fixation
7. Malunion (Dysarthrosis, Meta-arthrosis) and Pseudoarthrosis
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_ch29_principles import _likely

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    {
        "id": "trauma_ch35_incidence_and_classification_of_condylar_fractures",
        "title": "Incidence and Classification of Condylar Fractures: Unilateral or Bilateral, Rowe and Killey, MacLennan and Wassmund",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "9 min read",
        "key_points": [
            "Condylar fractures are reported in 5% to 8% of all mandibular fractures and may result from direct or indirect impact (OMS Reference, p606).",
            "Classification 1: unilateral or bilateral; classification 2 (Rowe and Killey): simple, compound, and comminuted fracture associated with zygomatic arch fractures (p606).",
            "Rowe and Killey (1968): intracapsular (high) fractures, extracapsular (low or subcondylar) fractures, fractures with injury to capsule, ligaments and meniscus, and fractures involving adjacent bone such as the glenoid fossa roof or the tympanic plate (p606).",
            "MacLennan (1952): no displacement, deviation, displacement, dislocation; in dislocation the fragment is pulled anteriorly and medially by the lateral pterygoid (p606).",
            "Wassmund (1934): Type I 10-45 degrees with spontaneous reduction; Type II 45-90 degrees with medial capsule tear; Type III fragments not in contact, head medially and forward, capsule torn, open reduction advocated; Type IV head on or forward of the articular eminence; Type V vertical or oblique through the head, rare (p607)."
        ],
        "clinical_pearl": "Classify by level (intracapsular, neck, subcondylar) and by the relation of the head to the fossa: the lateral pterygoid pulls the fragment anteriorly and medially in dislocation, and a Wassmund Type III fracture with the head out of the capsule is the one in which open reduction is advocated.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Classify fractures of the condylar process of the mandible. Describe the classifications of Rowe and Killey, MacLennan and Wassmund.",
                     "Discuss the incidence and classification of condylar fractures with their clinical significance."],
                    ["Wassmund's classification of condylar fractures.",
                     "MacLennan's clinical classification.",
                     "Intracapsular versus extracapsular condylar fractures.",
                     "Rowe and Killey classification of condylar fractures.",
                     "Incidence of condylar fractures."],
                    ["What is the incidence of condylar fractures among mandibular fractures?",
                     "Define a subcondylar fracture.",
                     "What is dislocation in MacLennan's classification?",
                     "Which Wassmund type advocates open reduction?",
                     "What angle between head and ramus defines Wassmund Type I?"])
            },
            {
                "title": "2. Incidence and Basic Classification",
                "content": """(`OMS Reference` [p606])

- **Incidence** of condylar fracture in the literature **varies from 5% to 8% among all mandibular fractures**. Condylar fractures may result from **direct or indirect impact**.

**Classification** `[p606]`

1. **Unilateral or bilateral** condylar fractures (Figs 35.1A and B).
2. **Rowe and Killey's classification:**

    - **Simple** fractures of the condyle
    - **Compound** fractures of the condyle
    - **Comminuted fracture associated with zygomatic arch fractures.**"""
            },
            {
                "title": "3. Rowe and Killey's Classification (1968) (Figs 35.2A and B)",
                "content": """(`OMS Reference` [p606])

- **Intracapsular fractures or high condylar fractures** (Figs 35.3A and B):

    - **Fractures involving the articular surface (rare)**
    - **Fractures above or through the anatomical neck, which do not involve the articular surfaces.**

- **Extracapsular or low condylar or subcondylar fractures:** the fracture runs **from the lowest point of curvature of the sigmoid notch, obliquely downwards and backwards below the surgical neck of the condyle to the posterior aspect of the upper part of the ramus.**
- **Fractures associated with injury to the capsule, ligaments and meniscus.**
- **Fractures involving the adjacent bone**, e.g. fracture of the **roof of the glenoid fossa** or the **tympanic plate of the external auditory meatus.**"""
            },
            {
                "title": "4. Clinical Classification by MacLennan (1952) (Figs 35.4A to E)",
                "content": """(`OMS Reference` [p606])

- **No displacement:** a **crack fracture** is seen **without alteration of the normal relationship of the condylar head to the glenoid fossa or of the neck of the condyle to the ramus.**
- **Deviation:** **simple angulation** exists between the condylar neck and the ramus.
- **Displacement:** **overlap** occurs between the condylar process and the ramus. The **obliquely fractured condylar fragment lies lateral to the ramus.**
- **Dislocation:** **disruption** takes place between the **condylar head and the glenoid fossa**. The condylar fragment is **pulled anteriorly and medially by the lateral pterygoid muscle.**"""
            },
            {
                "title": "5. Wassmund's Classification (1934)",
                "content": """(`OMS Reference` [p607])

- **Type I:** fracture of the neck of the condyle with **slight displacement of the head**. The **angle between the head and the axis of the ramus varies from 10 to 45 degrees.** These fractures **tend to reduce spontaneously.**
- **Type II:** an angle of **45 to 90 degrees** between the head and the ramus. There is **tearing of the medial portion of the joint capsule.**
- **Type III:** the **fragments are not in contact.** The head is **displaced medially and forward due to the pull of the lateral pterygoid muscle and spasm.** The fragment is generally **confined within the area of the glenoid fossa.** The **capsule is torn and the head is outside the capsule.** **Open reduction is advocated.**
- **Type IV:** the **fractured head articulates on or forwards to the articular eminence.**
- **Type V:** **vertical or oblique fracture through the head of the condyle: rare.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Incidence?** 5% to 8% of mandibular fractures `[p606]`.
* **Rowe and Killey simple classification?** Simple, compound, comminuted with zygomatic arch fracture `[p606]`.
* **Intracapsular fractures?** High condylar fractures: articular surface (rare) or above or through the anatomical neck `[p606]`.
* **Subcondylar fracture line?** From the lowest point of the sigmoid notch, obliquely down and back below the surgical neck to the posterior upper ramus `[p606]`.
* **MacLennan categories?** No displacement, deviation, displacement, dislocation `[p606]`.
* **Dislocation pull?** Anteriorly and medially by the lateral pterygoid `[p606]`.
* **Wassmund I angle?** 10 to 45 degrees; tends to reduce spontaneously `[p607]`.
* **Wassmund II?** 45 to 90 degrees; medial capsule tear `[p607]`.
* **Wassmund III?** Fragments not in contact; head medial and forward, outside the torn capsule; open reduction `[p607]`.
* **Wassmund IV?** Head on or forward of the articular eminence `[p607]`.
* **Wassmund V?** Vertical or oblique through the head; rare `[p607]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Other Rowe and Killey groups?** *Injury to capsule, ligaments, meniscus; adjacent bone such as glenoid roof or tympanic plate* `[p606]`.
* **Crack fracture is which MacLennan type?** *No displacement* `[p606]`.
* **Deviation means?** *Simple angulation between neck and ramus* `[p606]`.
* **Displacement means?** *Overlap; fragment lies lateral to the ramus* `[p606]`.
* **Year of Wassmund?** *1934* `[p607]`.
* **Year of MacLennan?** *1952* `[p606]`.
* **Rowe and Killey year?** *1968* `[p606]`."""
            },
            {
                "title": "Must-Draw Diagram: Levels and Types of Condylar Fractures",
                "content": "Draw in exam: a lateral mandible with the condylar process divided into head (intracapsular), neck and subcondylar levels, the capsule attachment, and the Wassmund Types I to V angles; add MacLennan's four categories as small sketches. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Wassmund's Classification of Condylar Fractures",
                "headers": ["Type", "Angle or position", "Features and management"],
                "rows": [
                    ["I", "10-45 degrees between head and ramus axis", "Neck fracture, slight displacement; tends to reduce spontaneously"],
                    ["II", "45-90 degrees", "Medial capsule torn"],
                    ["III", "Fragments not in contact", "Head medial and forward by lateral pterygoid; outside the torn capsule; open reduction advocated"],
                    ["IV", "Head on or forward of the articular eminence", "Dislocated beyond the fossa"],
                    ["V", "Vertical or oblique through the head", "Rare"],
                    ["Source", "OMS Reference [p607]", ""]
                ]
            },
            {
                "title": "MacLennan's Clinical Classification",
                "headers": ["Type", "Definition"],
                "rows": [
                    ["No displacement", "Crack fracture; normal head-fossa and neck-ramus relationship"],
                    ["Deviation", "Simple angulation between condylar neck and ramus"],
                    ["Displacement", "Overlap between condylar process and ramus; fragment lateral to the ramus"],
                    ["Dislocation", "Disruption between head and glenoid fossa; fragment pulled anteriorly and medially by the lateral pterygoid"],
                    ["Source", "OMS Reference [p606]"]
                ]
            }
        ],
        "must_draw": "Draw the levels of the condylar process with Wassmund Types I to V and MacLennan's four categories.",
        "viva_questions": [
            "What is the incidence of condylar fractures? (Answer: 5% to 8% of all mandibular fractures, from direct or indirect impact. [p606])",
            "Give the basic classification of condylar fractures. (Answer: Unilateral or bilateral; Rowe and Killey: simple, compound, and comminuted with zygomatic arch fractures. [p606])",
            "Describe Rowe and Killey's 1968 classification. (Answer: Intracapsular (high), extracapsular (low or subcondylar), fractures with injury to capsule, ligaments and meniscus, and fractures involving adjacent bone such as the glenoid roof or tympanic plate. [p606])",
            "What are intracapsular condylar fractures? (Answer: High fractures involving the articular surface (rare) or above or through the anatomical neck without involving the articular surfaces. [p606])",
            "Define the extracapsular or subcondylar fracture. (Answer: The line runs from the lowest point of curvature of the sigmoid notch, obliquely downward and backward below the surgical neck to the posterior aspect of the upper ramus. [p606])",
            "Describe MacLennan's classification. (Answer: No displacement (crack), deviation (simple angulation), displacement (overlap, fragment lateral to the ramus), and dislocation (head disrupted from the fossa and pulled anteriorly and medially by the lateral pterygoid). [p606])",
            "Describe Wassmund Type I. (Answer: Neck fracture with slight head displacement; angle between head and ramus axis 10 to 45 degrees; tends to reduce spontaneously. [p607])",
            "Describe Wassmund Type II. (Answer: Angle of 45 to 90 degrees between head and ramus with tearing of the medial portion of the joint capsule. [p607])",
            "Describe Wassmund Type III. (Answer: Fragments not in contact; head displaced medially and forward by the lateral pterygoid and spasm, usually within the glenoid fossa area, capsule torn and head outside; open reduction advocated. [p607])",
            "Describe Wassmund Types IV and V. (Answer: IV: fractured head articulates on or forward of the articular eminence; V: vertical or oblique fracture through the head, rare. [p607])",
            "Which structures may be injured with condylar fractures beyond the bone? (Answer: Capsule, ligaments, meniscus, and adjacent bone such as the roof of the glenoid fossa or the tympanic plate of the external auditory meatus. [p606])",
            "Which condylar fractures associate with the zygomatic arch? (Answer: Comminuted fractures in Rowe and Killey's classification. [p606])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 2
    {
        "id": "trauma_ch35_lindhal_thoma_spiessel_classifications",
        "title": "Comprehensive and Other Classifications of Condylar Fractures: Lindhal, Thoma, and Spiessel and Schroll",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "8 min read",
        "key_points": [
            "Lindhal (1977) comprehensive classification needs radiographs in two planes at right angles; it describes fracture level, relationship of the fragment to the mandible and relationship of the head to the fossa (OMS Reference, p607-p608).",
            "Fracture level: condylar head (intracapsular: vertical, compression with mushroom expansion, comminuted), condylar neck (radioconstriction corresponding to the inferior capsule attachment), subcondylar (below the neck down to the sigmoid notch) (p607-p608).",
            "Fragment relation: undisplaced, deviated, displaced with medial or lateral overlap, anteroposterior overlap (infrequent), without contact (p608).",
            "Head-fossa relation: no displacement, displacement with increased joint space (slight or moderate), and injury to the meniscus (torn, ruptured or herniated) (p608).",
            "Thoma (1945) classified by direction of displacement, including greenstick, intracapsular, extracapsular, lateral, medial, forward, backward, overriding, dislocation, and old fractures with pseudoarthrosis or ankylosis (p608).",
            "Spiessel and Schroll (1972): nondisplaced; low neck with displacement; high neck with displacement; low neck with dislocation; high neck with dislocation; head fracture (p609)."
        ],
        "clinical_pearl": "Lindhal's system needs two radiographic planes at right angles: a single view can hide medial or lateral overlap and misjudge the head-fossa relation, which decides between conservative care and open reduction.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the comprehensive classification of condylar fractures by Lindhal and the classifications of Thoma and Spiessel and Schroll.",
                     "Discuss the classification of condylar fractures by level of fracture and relation of the fragment to the mandible and the fossa."],
                    ["Lindhal's classification of condylar fractures.",
                     "Thoma's classification of condylar fractures.",
                     "Spiessel and Schroll classification.",
                     "Condylar head (intracapsular) fractures and their types.",
                     "Relationship of the condylar head to the fossa."],
                    ["How many radiographic planes does Lindhal's system require?",
                     "Name the types of condylar head fracture.",
                     "What is a deviated condylar fragment?",
                     "Define pseudoarthrosis in Thoma's list.",
                     "How many categories does Spiessel and Schroll list?"])
            },
            {
                "title": "2. Lindhal's Comprehensive Classification (1977)",
                "content": """(`OMS Reference` [p607-p608])

> **Comprehensive classification:** "Proposed by Lindhal (1977), this required radiographs in two planes at right angles to each other." (`OMS Reference` [p607])

To describe a condylar fracture under this system, the following details must be noted:

**1. Fracture level** (Fig. 35.5) `[p607-p608]`

- **A. Condylar head fracture (intracapsular):** by definition a condylar head fracture is **within the capsule and therefore termed intracapsular**.

    - **Vertical** (anteroposterior sagittal split)
    - **Compression** (producing a mushroom type of expansion)
    - **Comminuted**
    - A **horizontal subdivision would be difficult to differentiate from the next category.**

- **B. Condylar neck:** the **radioconstriction representing the condylar neck corresponds anatomically to the region of inferior attachment of the joint capsule.**
- **C. Subcondylar:** the region **below the neck, extending down to the most inferior part of the sigmoid notch anteriorly**, while its **posterior limits are situated more inferiorly, corresponding to the point of maximum curvature of the natural concavity of the posterior border of the mandible** in that region.

**2. Relationship of the condylar fragment to the mandible** (Fig. 35.6A) `[p608]`

- **Undisplaced (or fissure fracture)**
- **Deviated:** a **simple angulation of the condylar process in relation to the main mandibular fragment without overlap**
- **Displaced with medial overlap** of the condylar fragment
- **Displaced with lateral overlap** of the condylar fragment
- **Anteroposterior overlap is possible, but infrequent**
- **Without contact between the fragments.**

**3. Relationship of the condylar head to the fossa** (Fig. 35.6B) `[p608]`

- **No displacement:** the joint space appears normal.
- **Displacement:** the joint space is increased, but the condyle is still related to the glenoid fossa. **Lindhal subdivided this into slight displacement and moderate displacement, but quantification is difficult.**
- **Injury to the meniscus:** it may be **torn, ruptured or herniated in a forwards or backwards direction.**"""
            },
            {
                "title": "3. Thoma's Classification (1945)",
                "content": """(`OMS Reference` [p608])

Thoma classified fractures in a simple way, **taking into consideration the direction of displacement.**

- **Condylar fractures**

    - **i. Without displacement of the condyle:** greenstick fracture; intracapsular; extracapsular.
    - **ii. With displacement of the condyle:** lateral; medial; forwards; backwards.
    - **iii. With overriding of fragments.**
    - **iv. With dislocation in lateral or medial direction:** intracapsular; complete fracture dislocation; complete dislodgement of the condyle; dislocation of the fractured part of the head of the condyle.
    - **v. With dislocation in forward direction:** anteriorly from the articular eminence; posteriorly from the articular eminence; with dislocation and displacement of the meniscus; with comminution.
    - **vi. Old fracture with deformities:** pseudoarthrosis; ankylosis.

- **Subcondylar fractures:** without displacement of fragment; with displacement of fragment.

**Terminology note** `[p608]`: a fracture line **extending through the head, base or neck of the condyle has been called condylar fracture by Thoma, whereas in a subcondylar fracture the line runs transversely over the ascending ramus.**"""
            },
            {
                "title": "4. Spiessel and Schroll Classification (1972) (Figs 35.7A to F)",
                "content": """(`OMS Reference` [p609])

- **Nondisplaced fracture**
- **Low neck fracture with displacement**
- **High neck fracture with displacement**
- **Low neck fracture with dislocation**
- **High neck fracture with dislocation**
- **Head fracture.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Lindhal year and requirement?** 1977; radiographs in two planes at right angles `[p607]`.
* **Three details of Lindhal?** Fracture level, fragment relation to mandible, head relation to fossa `[p607-p608]`.
* **Head fracture subtypes?** Vertical, compression (mushroom), comminuted `[p607]`.
* **Condylar neck corresponds to?** Inferior attachment of the joint capsule `[p607]`.
* **Subcondylar region?** Below the neck down to the inferior sigmoid notch; posterior limit at the maximum concavity of the posterior border `[p608]`.
* **Deviated fragment?** Simple angulation without overlap `[p608]`.
* **Overlap forms?** Medial, lateral, anteroposterior (infrequent), or no contact `[p608]`.
* **Joint space in displacement?** Increased but condyle still related to the fossa `[p608]`.
* **Meniscus injury?** Torn, ruptured or herniated forward or backward `[p608]`.
* **Thoma year?** 1945; direction of displacement `[p608]`.
* **Thoma old fractures?** Pseudoarthrosis and ankylosis `[p608]`.
* **Spiessel and Schroll year and groups?** 1972; six groups `[p609]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Intracapsular means?** *Within the joint capsule* `[p607]`.
* **Mushroom expansion?** *Compression type head fracture* `[p607]`.
* **Horizontal head fracture problem?** *Hard to differentiate from a neck fracture* `[p607]`.
* **Fissure fracture?** *Undisplaced* `[p608]`.
* **Quantification of displacement?** *Difficult* `[p608]`.
* **Thoma dislocation directions?** *Lateral, medial, forward (anterior or posterior to the eminence)* `[p608]`.
* **Spiessel and Schroll last category?** *Head fracture* `[p609]`."""
            },
            {
                "title": "Must-Draw Diagram: Lindhal's Three Descriptors",
                "content": "Draw in exam: three panels for Lindhal's system: fracture levels (head, neck, subcondylar), fragment relation to the mandible (undisplaced, deviated, medial overlap, lateral overlap, no contact), and head-fossa relation (normal joint space, increased joint space, meniscus injury). View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Lindhal versus Thoma versus Spiessel and Schroll",
                "headers": ["Author (year)", "Basis", "Categories"],
                "rows": [
                    ["Lindhal (1977)", "Level, fragment-mandible relation, head-fossa relation; two-plane radiographs", "Head (vertical, compression, comminuted), neck, subcondylar; undisplaced, deviated, overlap, no contact; no displacement, displacement, meniscus injury"],
                    ["Thoma (1945)", "Direction of displacement", "Without or with displacement, overriding, dislocation (lateral, medial, forward), old fractures; subcondylar fractures"],
                    ["Spiessel and Schroll (1972)", "Neck level and displacement or dislocation", "Nondisplaced; low or high neck with displacement; low or high neck with dislocation; head fracture"],
                    ["Source", "OMS Reference [p607-p608]", "OMS Reference [p608-p609]"]
                ]
            }
        ],
        "must_draw": "Draw Lindhal's three descriptors and a table of Spiessel and Schroll's six groups.",
        "viva_questions": [
            "State Lindhal's comprehensive classification. (Answer: 1977; requires radiographs in two planes at right angles; describes fracture level, relationship of the condylar fragment to the mandible and relationship of the head to the fossa. [p607-p608])",
            "What are the types of condylar head fracture in Lindhal's system? (Answer: Vertical (anteroposterior sagittal split), compression (mushroom expansion) and comminuted; a horizontal subdivision is difficult to separate from the neck. [p607])",
            "How is the condylar neck defined radiographically? (Answer: The radioconstriction representing the neck, which corresponds to the inferior attachment of the joint capsule. [p607])",
            "Define the subcondylar region. (Answer: Below the neck, extending down to the most inferior part of the sigmoid notch anteriorly, with the posterior limit at the point of maximum curvature of the natural concavity of the posterior mandibular border. [p608])",
            "List the relations of the condylar fragment to the mandible. (Answer: Undisplaced (fissure), deviated (angulation without overlap), displaced with medial or lateral overlap, anteroposterior overlap (infrequent), and without contact. [p608])",
            "How is the head-fossa relation described? (Answer: No displacement with normal joint space; displacement with increased joint space but still related to the fossa (slight or moderate, hard to quantify); and meniscus injury: torn, ruptured or herniated. [p608])",
            "State Thoma's classification. (Answer: 1945, by direction of displacement: without displacement (greenstick, intracapsular, extracapsular), with displacement (lateral, medial, forwards, backwards), overriding, dislocation lateral or medial or forward, old fractures with pseudoarthrosis or ankylosis; plus subcondylar fractures. [p608])",
            "What did Thoma mean by a condylar versus a subcondylar fracture? (Answer: A line through the head, base or neck is a condylar fracture; in a subcondylar fracture the line runs transversely over the ascending ramus. [p608])",
            "List Thoma's dislocation types in the forward direction. (Answer: Anteriorly from the articular eminence, posteriorly from the eminence, with dislocation and displacement of the meniscus, and with comminution. [p608])",
            "State the Spiessel and Schroll classification. (Answer: 1972: nondisplaced; low neck with displacement; high neck with displacement; low neck with dislocation; high neck with dislocation; head fracture. [p609])",
            "Why are two radiographic planes needed in Lindhal's system? (Answer: The system requires radiographs in two planes at right angles to describe the fracture. [p607])",
            "What deformities of old fractures does Thoma list? (Answer: Pseudoarthrosis and ankylosis. [p608])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 3
    {
        "id": "trauma_ch35_etiology_and_mechanism_of_condylar_fractures",
        "title": "Etiology and Mechanism of Condylar Fractures",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "6 min read",
        "key_points": [
            "Etiology: intentional trauma (interpersonal violence, fist fight) and unintentional trauma (vehicular accidents, fall on the chin, sports, industrial mishaps) (OMS Reference, p609).",
            "A lateral facial blow: the zygomatic arch protects the condyle and coronoid, but may fracture and be associated with fracture or dislocation of the condyle (p610).",
            "Position of the fractured condyle depends on direction and degree of force, point of application, occlusion at impact, and dentate or edentulous state (p610).",
            "Little or no displacement when adequate natural or artificial molar support exists and teeth are in occlusion; variable displacement if teeth are separated or force is lateral; fracture dislocation if mouth wide open or inadequate molar support (p610).",
            "A blow on the chin travels upward and backward; a great force could drive the head through the glenoid fossa into the middle cranial fossa, usually prevented because the slender neck fractures (p610).",
            "A central chin blow gives bilateral neck fractures plus a symphysis fracture (countercoup), seen in epileptic patients or soldiers falling on parade (p610)."
        ],
        "clinical_pearl": "Ask whether the teeth were together and whether the mouth was open at impact: an occluding patient with molar support (or a denture) usually gets a minor, undisplaced fracture, while an open mouth or missing molar support transmits the full force to the condyles and causes fracture dislocation.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Discuss the etiology and mechanism of condylar fractures of the mandible and the factors that determine displacement of the fractured condyle.",
                     "Why do condylar fractures often accompany symphysis fractures? Explain the mechanism."],
                    ["Etiological factors of condylar fractures.",
                     "Role of occlusion and molar support in condylar fractures.",
                     "Countercoup fractures of the mandible.",
                     "Protective role of the condylar neck for the middle cranial fossa.",
                     "Effect of a lateral blow on the zygomatic arch and condyle."],
                    ["Name two intentional and four unintentional causes of condylar fractures.",
                     "Which patients commonly sustain countercoup fractures?",
                     "What protects the middle cranial fossa from a chin blow?",
                     "What does the zygomatic arch protect?",
                     "When is displacement minimal?"])
            },
            {
                "title": "2. Etiological Factors",
                "content": """(`OMS Reference` [p609])

- **Intentional trauma:** interpersonal violence, fist fight, etc.
- **Unintentional trauma:** motor vehicular accidents, fall on the chin, sports injuries, industrial mishaps, etc."""
            },
            {
                "title": "3. Mechanism and Factors Deciding the Fragment Position",
                "content": """(`OMS Reference` [p610])

- Whenever a **blow is received on the lateral side of the face, the zygomatic arch protects the condyle and coronoid process.** Under these circumstances the **arch may fracture** and may be associated with **fracture or dislocation of the condyle** (Figs 35.8 and 35.9).
- When a blow results in fracture of the mandibular condyle, the **position of the fractured condyle in relation to the remainder of the ramal stump** depends on:

    - **The direction and degree of force**
    - **The precise point of application of force**
    - **Whether the teeth were in occlusion at the time of injury**
    - **Whether the patient is partially or fully edentulous** (Fig. 35.10).

- **Fracture with little or no displacement** occurs when **adequate natural or artificial molar support exists and the teeth are in occlusion at the time of impact.**
- **A variable degree of displacement** takes place **if the teeth are separated or the force is received from a lateral direction.** The **full force of impact is transmitted to the condyles**, resulting in a variable degree of **fracture dislocation, if the mouth is widely open or there is inadequate molar support at the time of injury.**
- If a **hard blow is received on the mandible, the force is transmitted on the teeth in occlusion.** When the blow on the face results **during posterior or lateral movements**, the **indirect stress results in fracture of the slender neck of the condyle.**
- If the patient receives a **blow on the chin**, the force of impact is transmitted **upwards and backwards along the length of the mandible.** If delivered with great force, it would **force the condylar head through the glenoid fossa, into the middle cranial fossa.** This calamity is **prevented in the majority of cases because the slender neck of the condyle fractures due to the impact and prevents the condyles from entering the middle cranial fossa.**
- When the **blow is received in the center of the chin**, the force is distributed **equally to both condyles**, resulting in **bilateral indirect fractures through the necks, accompanied by a direct fracture at the symphysis (countercoup type of fractures).** This type of injury is **more often seen in epileptic patients or soldiers who fall on the face during parade.**
- If the patient is **wearing a denture or has the posterior teeth in occlusion at the time of injury**, the contact between upper and lower teeth **minimizes the consequences of the impact**; if such protection is not possible, the patient may sustain a **severe fracture dislocation of one or both condyles.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Intentional causes?** Interpersonal violence, fist fight `[p609]`.
* **Unintentional causes?** Vehicular accidents, fall on the chin, sports, industrial mishaps `[p609]`.
* **Lateral blow?** Zygomatic arch protects condyle and coronoid; may fracture with condylar fracture or dislocation `[p610]`.
* **Factors deciding position?** Direction and degree of force, point of application, occlusion, edentulous state `[p610]`.
* **Minimal displacement when?** Adequate molar support and teeth in occlusion `[p610]`.
* **Fracture dislocation when?** Mouth wide open or inadequate molar support `[p610]`.
* **Chin blow force path?** Upward and backward along the mandible `[p610]`.
* **Cranial protection?** Slender condylar neck fractures first `[p610]`.
* **Central chin blow?** Bilateral neck fractures plus symphysis fracture; countercoup `[p610]`.
* **Who gets countercoup fractures?** Epileptic patients, soldiers falling on parade `[p610]`.
* **Denture effect?** Occlusal contact minimizes the consequences `[p610]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Posterior or lateral movement blow?** *Indirect stress fractures the slender condylar neck* `[p610]`.
* **Force at a central chin blow?** *Equal to both condyles* `[p610]`.
* **Teeth separated at impact?** *Variable displacement* `[p610]`.
* **Hard blow to the mandible with teeth in occlusion?** *Force transmitted through the teeth* `[p610]`."""
            },
            {
                "title": "Must-Draw Diagram: Mechanism of Condylar and Symphysis Fractures",
                "content": "Draw in exam: a frontal view of the mandible with a central chin blow, the equal force vectors to both condylar necks and the symphysis countercoup fracture, plus a side view showing the force path upward and backward toward the glenoid fossa and the middle cranial fossa. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Effect of Occlusion and Molar Support at Impact",
                "headers": ["Condition at impact", "Result"],
                "rows": [
                    ["Molar support (natural or artificial) and teeth in occlusion", "Little or no displacement"],
                    ["Teeth separated, or force from the side", "Variable displacement"],
                    ["Mouth wide open or inadequate molar support", "Full force to the condyles: fracture dislocation"],
                    ["Denture worn or posterior teeth in occlusion", "Upper-lower contact minimizes consequences"],
                    ["Source", "OMS Reference [p610]"]
                ]
            }
        ],
        "must_draw": "Draw the force vectors for a central chin blow, causing bilateral neck fractures and a symphysis fracture.",
        "viva_questions": [
            "Classify the etiological factors of condylar fractures. (Answer: Intentional trauma (interpersonal violence, fist fight) and unintentional trauma (motor vehicular accidents, fall on the chin, sports, industrial mishaps). [p609])",
            "What is the role of the zygomatic arch in a lateral blow? (Answer: It protects the condyle and coronoid process but may itself fracture, with associated condylar fracture or dislocation. [p610])",
            "What decides the position of the fractured condyle? (Answer: Direction and degree of force, precise point of application, whether teeth were in occlusion, and whether the patient is partially or fully edentulous. [p610])",
            "When is displacement minimal? (Answer: With adequate natural or artificial molar support and the teeth in occlusion at impact. [p610])",
            "When does fracture dislocation occur? (Answer: When the mouth is wide open or molar support is inadequate, so the full force reaches the condyles. [p610])",
            "How does a chin blow cause condylar fracture? (Answer: Force travels upward and backward along the mandible; the slender neck fractures instead of the head entering the middle cranial fossa. [p610])",
            "Explain the countercoup pattern. (Answer: A central chin blow distributes force equally to both condyles, giving bilateral neck fractures with a direct symphysis fracture. [p610])",
            "Who are commonly affected by countercoup fractures? (Answer: Epileptic patients or soldiers who fall on the face during parade. [p610])",
            "How does a denture or occlusion protect the condyle? (Answer: Contact between upper and lower teeth minimizes the consequences of the impact. [p610])",
            "What happens in a blow during posterior or lateral movements? (Answer: Indirect stress fractures the slender neck of the condyle. [p610])",
            "What happens if teeth are separated at impact? (Answer: A variable degree of displacement. [p610])",
            "Why does the condylar neck protect the cranium? (Answer: It fractures and prevents the condylar head being driven through the glenoid fossa into the middle cranial fossa. [p610])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 4
    {
        "id": "trauma_ch35_diagnostic_findings_of_condylar_fractures",
        "title": "Diagnostic Findings and Clinical Features of Condylar Fractures",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "8 min read",
        "key_points": [
            "Findings: facial trauma over the mandible and symphysis, pain and swelling at the TMJ, limited opening, deviation on opening toward the involved side, posterior open bite on the contralateral side, ipsilateral occlusal shift with possible cross bite, blood in the external auditory canal, pain on palpation, lack of condylar movement, difficult lateral excursion and protrusion (OMS Reference, p611).",
            "Bilateral subcondylar fractures give an anterior open bite with posterior gagging of the occlusion (p611).",
            "Persistent CSF leak through the ear (otorrhea) indicates an associated middle cranial fossa fracture (p611).",
            "Diagnosis is usually clinical and confirmed radiographically (p611).",
            "Facial asymmetry on the involved side with mandibular deviation; premature occlusion on the involved side from the upward pull of the elevators: a class I lever with the fulcrum on the molars of the involved side (p611).",
            "Bilateral fractures below the lateral pterygoid attachment: unable to protrude; unilateral at that level: unable to make lateral movement to the opposite side (p611).",
            "Fractures above the lateral pterygoid insertion are not displaced; teeth separate on the affected side from hemarthrosis; in children active early mobilization is a must because of the risk of TMJ ankylosis (p611)."
        ],
        "clinical_pearl": "Deviation of the chin toward the injured side on opening, with a posterior open bite on the opposite side, is the classic unilateral condylar sign; bilateral subcondylar fractures give an anterior open bite with posterior gagging; and any ear bleeding or persistent CSF otorrhea demands a search for a middle cranial fossa fracture.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the clinical features and diagnosis of unilateral and bilateral condylar fractures of the mandible.",
                     "How will you diagnose a fracture of the mandibular condyle? Explain the occlusal changes with muscle action."],
                    ["Diagnostic findings of condylar fractures.",
                     "Anterior open bite in bilateral subcondylar fractures.",
                     "Deviation of the mandible in a unilateral condylar fracture.",
                     "Condylar fractures in children and the risk of ankylosis.",
                     "Significance of blood or CSF in the external auditory canal."],
                    ["Why does the mandible deviate to the affected side on opening?",
                     "What does persistent CSF otorrhea indicate?",
                     "What lever system explains premature occlusion on the involved side?",
                     "Why are fractures above the lateral pterygoid insertion not displaced?",
                     "Why is early mobilization needed in children?"])
            },
            {
                "title": "2. Diagnostic Findings",
                "content": """(`OMS Reference` [p611])

- **Evidence of facial trauma, especially in the area of the mandible and symphysis**
- **Localized pain and swelling in the region of the TMJ**
- **Limitation in mouth opening**
- **Deviation, upon opening, towards the involved side**
- **Posterior open bite on the contralateral side**
- **Shift of occlusion towards the ipsilateral side with possible cross bite**
- **Blood in the external auditory canal**
- **Pain on palpation over the fracture site**
- **Lack of condylar movement upon palpation**
- **Difficulty in lateral excursions as well as protrusion**
- **Anterior open bite with bilateral subcondylar fractures**, associated with **posterior gagging of the occlusion**
- **Persistent cerebrospinal fluid leak through the ear is indicative of an associated fracture of the middle cranial fossa (otorrhea).**

The **diagnosis of fracture of the condyle is usually made on clinical examination and confirmed by radiographic findings.**"""
            },
            {
                "title": "3. Clinical Features Explained: Muscle Action and Occlusion",
                "content": """(`OMS Reference` [p611])

- Clinically there is **asymmetry of the face on the involved side** due to **shifting of the mandible posteriorly and laterally towards the affected side (deviation of the mandible).**
- **Premature occlusion on the involved side** is caused by the **upward pull of the elevator muscles of the mandible.** This results in a **class I lever with the fulcrum on the molar teeth on the involved side** (Figs 35.11A to C).
- An **open bite deformity anteriorly and on the opposite side** of the mandible is noted.
- **Bilateral condylar fractures:** the patient has **anterior open bite deformity with premature contact only on the posterior teeth.** This is caused by **upward displacement of the ramus and telescoping of the fractured fragments, due to contractions of the lateral pterygoid muscles.**
- In **bilateral condylar fracture occurring below the attachment of the lateral pterygoid muscles, the patient is unable to protrude the mandible.** In **unilateral fractures at the same level, the patient is unable to perform lateral movements to the opposite side**, as the lateral pterygoid is out of function on the affected side (Figs 35.12 and 35.13).
- **Fractures above the level of the lateral pterygoid insertion do not exhibit displacement**, as there is **absence of contracting muscle attached to the proximal segment.** The patient may complain of **severe pain in the TMJ**, and the **teeth are separated and do not come into occlusion on the affected side because of the hemarthrosis in the joint, which forces the condyles downwards.** It may be **a few weeks before the teeth come into their normal occlusal relationship.**
- In this type of fracture, **especially in children, active early mobilization of the joint is a must; the parents should be warned about the possibility of the development of ankylosis of the TMJ if proper treatment is not initiated.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Deviation on opening?** Toward the involved side `[p611]`.
* **Contralateral occlusion?** Posterior open bite `[p611]`.
* **Ear sign?** Blood in the external auditory canal; persistent CSF otorrhea means middle cranial fossa fracture `[p611]`.
* **Bilateral subcondylar fractures?** Anterior open bite, posterior gagging `[p611]`.
* **Premature contact on the involved side?** Elevator pull, class I lever with fulcrum on the molars `[p611]`.
* **Cannot protrude?** Bilateral fractures below the lateral pterygoid attachment `[p611]`.
* **Cannot move laterally to the opposite side?** Unilateral fracture at the same level `[p611]`.
* **High fracture above the pterygoid insertion?** No displacement; hemarthrosis separates the teeth on that side `[p611]`.
* **Children?** Early active mobilization; warn parents about ankylosis `[p611]`.
* **Diagnosis?** Clinical, confirmed radiographically `[p611]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Facial asymmetry cause?** *Mandible shifted posteriorly and laterally to the affected side* `[p611]`.
* **Telescoping of fragments?** *Upward ramus displacement and lateral pterygoid contraction* `[p611]`.
* **Hemarthrosis effect?** *Forces the condyles downward; teeth not in occlusion on that side* `[p611]`.
* **Return to normal occlusion?** *May take a few weeks* `[p611]`.
* **Lateral excursions?** *Difficult* `[p611]`.
* **Condylar movement on palpation?** *Lacking* `[p611]`."""
            },
            {
                "title": "Must-Draw Diagram: Clinical Signs of Condylar Fractures",
                "content": "Draw in exam: a unilateral fracture with deviation toward the affected side and contralateral posterior open bite, and a bilateral subcondylar fracture with anterior open bite and posterior gagging, marking the class I lever with the fulcrum on the molars. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Unilateral versus Bilateral Condylar Fracture: Clinical Findings",
                "headers": ["Feature", "Unilateral", "Bilateral (subcondylar)"],
                "rows": [
                    ["Occlusion", "Premature contact on the involved side; posterior open bite on the contralateral side; ipsilateral shift, possible cross bite", "Anterior open bite with premature contact only on the posterior teeth (posterior gagging)"],
                    ["Mandibular movement", "Deviation toward the involved side on opening; cannot move laterally to the opposite side (below the pterygoid attachment)", "Cannot protrude (below the pterygoid attachment)"],
                    ["Mechanism", "Elevator pull: class I lever on the molars of the involved side", "Upward ramus displacement and lateral pterygoid telescoping"],
                    ["Source", "OMS Reference [p611]", "OMS Reference [p611]"]
                ]
            }
        ],
        "must_draw": "Draw the occlusal findings of unilateral and bilateral condylar fractures with the class I lever.",
        "viva_questions": [
            "List the diagnostic findings of a condylar fracture. (Answer: Facial trauma over the mandible and symphysis, pain and swelling at the TMJ, limited opening, deviation on opening to the involved side, contralateral posterior open bite, ipsilateral occlusal shift with possible cross bite, blood in the external auditory canal, pain on palpation, lack of condylar movement, and difficulty in lateral excursion and protrusion. [p611])",
            "What occlusal finding occurs with bilateral subcondylar fractures? (Answer: Anterior open bite with posterior gagging of the occlusion. [p611])",
            "What does a persistent CSF leak from the ear indicate? (Answer: An associated fracture of the middle cranial fossa (otorrhea). [p611])",
            "How is the diagnosis made? (Answer: Usually clinically, confirmed by radiographic findings. [p611])",
            "Why does the face look asymmetrical? (Answer: The mandible shifts posteriorly and laterally toward the affected side. [p611])",
            "Why does premature occlusion occur on the involved side? (Answer: Upward pull of the elevator muscles acting as a class I lever with the fulcrum on the molar teeth on the involved side. [p611])",
            "Why does anterior open bite occur in bilateral fractures? (Answer: Upward displacement of the ramus and telescoping of the fragments by lateral pterygoid contraction, with contact only on the posterior teeth. [p611])",
            "What movement is lost in a bilateral fracture below the lateral pterygoid attachment? (Answer: Protrusion of the mandible. [p611])",
            "What movement is lost in a unilateral fracture at that level? (Answer: Lateral movement to the opposite side, because the lateral pterygoid on the affected side is out of function. [p611])",
            "Why are fractures above the pterygoid insertion not displaced? (Answer: No contracting muscle is attached to the proximal segment. [p611])",
            "Why are the teeth separated on the affected side in high fractures? (Answer: Hemarthrosis in the joint forces the condyle downward; it may take a few weeks for normal occlusion to return. [p611])",
            "What must be done in children with such fractures? (Answer: Active early mobilization of the joint, with parents warned about ankylosis of the TMJ if proper treatment is not started. [p611])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 5
    {
        "id": "trauma_ch35_nonsurgical_management_of_condylar_fractures",
        "title": "Nonsurgical Management of Condylar Fractures",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "5 min read",
        "key_points": [
            "Management is nonsurgical or surgical; because of the complexity of functional anatomy there is controversy and the decision varies with age, type of fracture, concomitant injuries and associated anatomical findings (OMS Reference, p611).",
            "Most condylar fractures are best managed nonsurgically, avoiding the morbidity and complications of surgery (p612).",
            "Conservative treatment ranges from no fixation to various fixation devices (p612).",
            "No or minimal displacement without much occlusal disturbance and with functional range of motion: no active treatment; restrict movement and semisolid soft diet for 10-15 days, then active movements (p612).",
            "Deviation on opening without much occlusal discrepancy: muscle training in front of a mirror; class II elastic traction on the involved side and vertical elastics on the normal side (p612).",
            "Overriding with altered ramus height and malocclusion: elastic traction to correct the malocclusion, then IMF for 2-3 weeks (p612).",
            "Early mobilization in young children to avoid TMJ ankylosis (p612)."
        ],
        "clinical_pearl": "Most condylar fractures need no surgery: minimal displacement and a good range of motion get a soft diet and movement restriction for 10-15 days, deviation is retrained with mirror exercises and elastics, and overriding with malocclusion gets elastic traction then IMF for only 2-3 weeks, with early mobilization to protect children from ankylosis.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the nonsurgical management of condylar fractures of the mandible and the factors that influence the choice of treatment.",
                     "Discuss the management of a unilateral condylar fracture with deviation on opening."],
                    ["Conservative treatment of condylar fractures.",
                     "Role of elastic traction and IMF in condylar fractures.",
                     "Management of condylar fractures in children.",
                     "Muscle training in condylar fracture management.",
                     "Factors deciding the treatment of condylar fractures."],
                    ["For how long is a soft diet advised in undisplaced condylar fractures?",
                     "For how long is IMF maintained in overriding fractures?",
                     "What elastic traction is used on the involved side?",
                     "Why is early mobilization advised in children?",
                     "Why is nonsurgical management preferred?"])
            },
            {
                "title": "2. Principles of Treatment and Nonsurgical Management",
                "content": """(`OMS Reference` [p611-p612])

- The management of condylar fractures is divided into **(1) nonsurgical and (2) surgical treatment.** Because of the **complexity of the functional anatomy** of this region there is **a lot of controversy related to specific treatment modalities.** The decision varies with **the age of the patient, the type of fracture, concomitant injuries and associated anatomical findings** `[p611]`.
- **Most cases of condylar fractures are best managed through nonsurgical means.** The obvious advantage is **avoidance of the morbidity and complications associated with surgery** `[p612]`.
- The **conservative method varies from no fixation to employing various fixation devices** `[p612]`:

    - **Without displacement or with minimum displacement, without much occlusal disturbance and with functional range of motion:** do **not require any active treatment.** The patient is asked to **restrict movements and take a semisolid soft diet for 10-15 days, followed by active movements.**
    - **Deviation on mouth opening without much occlusal discrepancy:** **simple muscle training in front of a mirror** is adequate. On the involved side **class II elastic traction** and on the normal side **vertical elastic forces** may be beneficial.
    - **Condylar fragment overriding with alteration in ramus height producing malocclusion:** initially **elastic traction** is given to correct the malocclusion, followed by **intermaxillary fixation (IMF) for 2-3 weeks.**
    - **Early mobilization** is advocated in **young children to avoid ankylosis of the TMJ.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Most condylar fractures?** Best managed nonsurgically `[p612]`.
* **Advantage?** Avoids surgical morbidity and complications `[p612]`.
* **Undisplaced or minimally displaced?** Restrict movement, semisolid soft diet 10-15 days, then active movements `[p612]`.
* **Deviation on opening?** Mirror muscle training; class II elastics on the involved side; vertical elastics on the normal side `[p612]`.
* **Overriding with malocclusion?** Elastic traction then IMF for 2-3 weeks `[p612]`.
* **Children?** Early mobilization to avoid ankylosis `[p612]`.
* **Factors in decision?** Age, type of fracture, concomitant injuries, associated anatomical findings `[p611]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Conservative range?** *From no fixation to various fixation devices* `[p612]`.
* **Diet?** *Semisolid soft diet* `[p612]`.
* **Duration of movement restriction?** *10-15 days* `[p612]`.
* **IMF after elastics?** *2-3 weeks* `[p612]`.
* **Why controversy?** *Complex functional anatomy* `[p611]`."""
            },
            {
                "title": "Must-Draw Diagram: Nonsurgical Management of Condylar Fractures",
                "content": "Draw in exam: a flowchart from undisplaced fracture (soft diet 10-15 days, then movement), deviation on opening (mirror training, class II and vertical elastics), overriding with malocclusion (elastic traction then IMF 2-3 weeks) to children (early mobilization). View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Nonsurgical Management by Situation",
                "headers": ["Situation", "Treatment", "Duration"],
                "rows": [
                    ["No or minimum displacement, little occlusal disturbance, functional movement", "No active treatment; restrict movements, semisolid soft diet; then active movements", "10-15 days"],
                    ["Deviation on opening, little occlusal discrepancy", "Muscle training before a mirror; class II elastics on the involved side; vertical elastics on the normal side", "Not stated"],
                    ["Overriding with altered ramus height and malocclusion", "Elastic traction, then IMF", "IMF 2-3 weeks"],
                    ["Young children", "Early mobilization to avoid ankylosis", "Not stated"],
                    ["Source", "OMS Reference [p612]", ""]
                ]
            }
        ],
        "must_draw": "Draw a flowchart of nonsurgical management by degree of displacement and age.",
        "viva_questions": [
            "Why are most condylar fractures managed nonsurgically? (Answer: It avoids the morbidity and complications of surgery. [p612])",
            "What factors decide the treatment of a condylar fracture? (Answer: Age, type of fracture, concomitant injuries and associated anatomical findings, with controversy because of the complex functional anatomy. [p611])",
            "Describe the management of an undisplaced condylar fracture. (Answer: No active treatment; restrict movements and take a semisolid soft diet for 10-15 days, then active movements. [p612])",
            "How is deviation on opening managed? (Answer: Muscle training in front of a mirror; class II elastic traction on the involved side and vertical elastics on the normal side. [p612])",
            "How is an overriding fragment with malocclusion managed? (Answer: Elastic traction to correct the malocclusion, then IMF for 2-3 weeks. [p612])",
            "What is done in young children? (Answer: Early mobilization to avoid ankylosis of the TMJ. [p612])",
            "What is the range of conservative treatment? (Answer: From no fixation to various fixation devices. [p612])",
            "Why must the parents of a child with a high condylar fracture be warned? (Answer: Of the possibility of ankylosis of the TMJ if proper treatment is not initiated. [p611])",
            "What are the residual problems of conservative treatment? (Answer: Ankylosis, malocclusion, continued pain and dysfunction. [p612])",
            "What is the aim of elastic traction in condylar fractures? (Answer: To correct the malocclusion before IMF. [p612])",
            "What diet and activity advice is given? (Answer: Semisolid soft diet and restricted movements for 10-15 days. [p612])",
            "For how long is IMF used after elastic traction in overriding fractures? (Answer: 2-3 weeks. [p612])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 6
    {
        "id": "trauma_ch35_surgical_correction_of_condylar_fractures",
        "title": "Surgical Correction of Condylar Fractures: Indications, Approaches and Fixation by Wiring or Miniplates",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "10 min read",
        "key_points": [
            "Residual difficulties with conservative management: ankylosis, malocclusion, continued pain, dysfunction (OMS Reference, p612).",
            "Absolute indications: fracture dislocations into the auditory canal or middle cranial fossa (rare), anterior dislocation with restricted movement, bilateral condylar fractures with a comminuted LeFort III type craniofacial dysjunction (p612).",
            "Relative indications: subcondylar fracture with overriding and anterior open bite, anterior and medial displacement, delayed treatment with pain and dysfunction from malunion, fractures with loss of posterior teeth, and a fragment position interfering with function (p613).",
            "Approaches: modified preauricular incision for high fractures and postramal approach for subcondylar; the preauricular approach historically has a high facial nerve involvement, avoided through a subtemporal fascial-periosteal envelope (p613).",
            "Fixation: transosseous wiring or miniplating; threaded pins, Kirschner wire or lag screw from the inferior aspect into the head (p613).",
            "Wiring: 26-G double wire, condylar retractor, hole through the outer cortex to the inner; IMF temporary; immobilization 15-20 days; miniplate: small four-hole or two-hole plate with monocortical self-tapping screws; condylectomy when replantation is not possible (p613-p616)."
        ],
        "clinical_pearl": "Reserve open treatment for the absolute indications (dislocation into the auditory canal or middle fossa, anterior dislocation with restricted movement, bilateral fractures with a comminuted LeFort III) and for relative indications where the fragment blocks function; put arch bars on beforehand to cut surgical time and remove temporary IMF before extubation.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Discuss the indications and technique of open reduction and fixation of condylar fractures of the mandible, with the surgical approaches.",
                     "Describe the transosseous wiring and miniplate fixation of a condylar fracture."],
                    ["Absolute and relative indications for open surgery in condylar fractures.",
                     "Surgical approaches to the condyle.",
                     "Transosseous wiring of a condylar fracture.",
                     "Miniplate fixation of a condylar fracture.",
                     "Condylectomy in condylar fractures."],
                    ["Name the absolute indications for open surgery of condylar fractures.",
                     "Which approach is better for subcondylar fractures?",
                     "Which nerve is at risk in the preauricular approach?",
                     "What wire is used in condylar fixation?",
                     "For how long is immobilization kept after wiring?"])
            },
            {
                "title": "2. Indications for Open Surgery",
                "content": """(`OMS Reference` [p612-p613])

Many times **ankylosis, malocclusion, continued pain and dysfunction** are residual difficulties associated with conservative management of condylar fractures `[p612]`.

**Absolute indications** `[p612]`

- **Fracture dislocations in the auditory canal or middle cranial fossa (rare)**
- **Anterior dislocation with restricted mandibular movements**
- **Bilateral condylar fractures associated with a comminuted LeFort III type with craniofacial dysjunction.**

**Relative indications** (Figs 35.8 to 35.13) `[p613]`

- **Subcondylar fractures with overriding of the fragments with anterior open bite**
- **Anterior and medial displacement of the condylar fragment**
- **In case of delayed treatment, where there is pain and dysfunction associated with malunited fracture**
- **Unilateral or bilateral fractures with loss of the posterior teeth**, in either the upper jaw or both jaws
- **Cases in which the position of the condylar fragment interferes with normal function of the jaws.**"""
            },
            {
                "title": "3. Surgical Approach to the Condyle",
                "content": """(`OMS Reference` [p613])

- The **preauricular approach historically has had a relatively high incidence of facial nerve involvement.** **Modifications** include an approach to the joint region **through a subtemporal fascial-periosteal envelope**, which **avoids the facial nerve branches by staying first posterior and then deep to the nerve.**
- **Postramal approach is better for subcondylar fractures.**
- Access to the TMJ is done **for a high condylar fracture via a modified preauricular incision and for subcondylar via the postramal approach.**"""
            },
            {
                "title": "4. Methods of Fixation and Preparation of the Patient (Figs 35.14 and 35.15)",
                "content": """(`OMS Reference` [p613])

- Fixation can be done by **transosseous wiring** or **bone plating with the miniplating system.**
- **Various methods using threaded pins** have also been described. **One of the simplest** is a **Kirschner wire or lag screw passed from the inferior aspect upwards into the condylar head.**
- **Prior to surgery, upper and lower arch bars or any other type of wiring should be fixed, so that the actual surgical time is cut down.**

**Preparation of the patient**

- The **temporal region is shaved, preferably the day before surgery.** The skin of the **preauricular region and the ear** is prepared in the usual manner.
- The patient is placed so that the **sagittal plane of the head is parallel with the table**; this often requires that the **shoulder be raised with a flat sandbag.** **Sandbags** also maintain the head in the correct position."""
            },
            {
                "title": "5. Operative Procedure: Transosseous Wiring",
                "content": """(`OMS Reference` [p613-p615])

1. **Blunt retractors** are inserted and the **zygomatic arch is located.** The **depression in the inferior border of the arch denotes the location of the mandibular joint.** The mandible at this point may be moved by the assistant, which may produce movement of the fragments and **helps in locating them.**
2. As one proceeds, the **transverse facial artery and vein may be encountered, cut and tied.** An **inverted L-shaped incision** is taken **from the lower border of the zygomatic arch to the outer surface of the ramus.**
3. The procedure depends on whether the **condyle is displaced laterally or medially, determined from the radiographs.**
4. **If the condyle is laterally displaced:** the **periosteum of the neck of the condyle is stripped off with a periosteal elevator.** The **condylar retractor** is inserted **from the posterior border going medially to protect the vital structures** (Figs 35.16A to F). A **hole is drilled through the outer cortex till the inner cortex.** A **26-G double wire** is passed through the hole and **grasped with a hemostat from the medial aspect.**
5. The **mandibular fragment is located next**, since the fragment is under the condyle. (If a submandibular or postramal approach is taken, a **small hole is made at the angle at the inferior border of the mandible**, through which the double wire is passed and grasped with a hemostat.) The wire is **pulled downwards** for better access to the condylar fragment and ramus.
6. Using the **periosteal elevator and special condylar retractor, another hole is drilled in the ramal fragment.** The wire previously placed in the condylar fragment is **drawn through from the fracture surface by inserting a looped wire in the hole from the outer surface of the ramus.**
7. The **fracture is reduced under direct vision and temporary IMF is done intraorally by the assistant.** The wire **ends are twisted together, cut off and bent over close to the bone.**
8. **In cases where the condyles are medially displaced, the procedure is reversed:** first the mandibular fragment is located by manipulation and the same procedure repeated.
9. After fixation, the **wound is closed in layers and a dressing is given.** At the end of the operation **temporary IMF should be removed to facilitate extubation and replaced next day.** **Immobilization is kept for 15-20 days.**"""
            },
            {
                "title": "6. Minibone Plating and Replantation or Condylectomy",
                "content": """(`OMS Reference` [p615-p616])

- **Minibone plating can be done instead of intraosseous wiring** (Figs 35.17 to 35.20). The fracture is reduced as described, then a **small four-hole or two-hole bone plate** is adapted to the **external cortex and fixed with monocortical self-tapping screws** `[p615-p616]`.
- If a **high condylar fragment is displaced too anteromedially**, it is located by **depressing the ramal fragment and catching it with a hemostat.** If it can be **fixed back as a free graft to the ramal stump, the attempt should be done** (Figs 35.21 and 35.22). **But many times condylectomy is recommended, because replantation is not possible** `[p616]`."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Absolute indications?** Dislocation into the auditory canal or middle cranial fossa; anterior dislocation with restricted movement; bilateral fractures with comminuted LeFort III `[p612]`.
* **Relative indications?** Subcondylar overriding with open bite; anterior and medial displacement; delayed malunion with pain; loss of posterior teeth; fragment interfering with function `[p613]`.
* **Preauricular approach drawback?** High incidence of facial nerve involvement; avoid with a subtemporal fascial-periosteal envelope `[p613]`.
* **Better for subcondylar?** Postramal approach `[p613]`.
* **Simplest pin method?** Kirschner wire or lag screw from below into the head `[p613]`.
* **Before surgery?** Arch bars or wiring in place `[p613]`.
* **Incision?** Inverted L from the lower border of the zygomatic arch to the outer ramus `[p613]`.
* **Vessels met?** Transverse facial artery and vein: cut and tied `[p613]`.
* **Wire?** 26-G double wire `[p614]`.
* **Immobilization?** 15-20 days; temporary IMF off before extubation, back next day `[p615]`.
* **Miniplate?** Four-hole or two-hole, monocortical self-tapping screws `[p616]`.
* **If replantation is impossible?** Condylectomy `[p616]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Landmark for the joint?** *Depression in the inferior border of the zygomatic arch* `[p613]`.
* **Retractor protecting vital structures?** *Condylar retractor from the posterior border going medially* `[p614]`.
* **Hole drilled through?** *Outer cortex to inner cortex* `[p614]`.
* **Medially displaced condyle?** *Reverse the procedure: locate the mandibular fragment first* `[p615]`.
* **Wire ends?** *Twisted, cut and bent close to the bone* `[p615]`.
* **Closure?** *In layers with a dressing* `[p615]`.
* **Patient position?** *Sagittal plane parallel to the table; shoulder raised with a flat sandbag* `[p613]`.
* **Temporal region?** *Shaved preferably the day before* `[p613]`."""
            },
            {
                "title": "Must-Draw Diagram: Open Reduction of a Condylar Fracture",
                "content": "Draw in exam: the preauricular and postramal incisions with the facial nerve branches, the zygomatic arch and joint depression, the inverted L incision, the two drill holes with the crossed wire (or a four-hole miniplate), and the condylar retractor protecting the medial structures. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Absolute versus Relative Indications for Open Surgery of the Condyle",
                "headers": ["Group", "Indications"],
                "rows": [
                    ["Absolute", "Fracture dislocation in the auditory canal or middle cranial fossa (rare); anterior dislocation with restricted movement; bilateral fractures with a comminuted LeFort III and craniofacial dysjunction"],
                    ["Relative", "Subcondylar overriding with anterior open bite; anterior and medial displacement; delayed treatment with painful malunion; loss of posterior teeth; fragment interfering with function"],
                    ["Source", "OMS Reference [p612-p613]"]
                ]
            },
            {
                "title": "Approaches and Fixation Methods for Condylar Fractures",
                "headers": ["Item", "Option", "Note"],
                "rows": [
                    ["Approach", "Modified preauricular (high fractures)", "Subtemporal fascial-periosteal envelope avoids the facial nerve"],
                    ["Approach", "Postramal (subcondylar)", "Better for subcondylar fractures"],
                    ["Fixation", "Transosseous 26-G double wire", "Temporary IMF; immobilization 15-20 days"],
                    ["Fixation", "Miniplate: four-hole or two-hole", "Monocortical self-tapping screws"],
                    ["Fixation", "Kirschner wire or lag screw", "From the inferior aspect into the head"],
                    ["Last resort", "Condylectomy", "When replantation of the high fragment is not possible"],
                    ["Source", "OMS Reference [p613-p616]", ""]
                ]
            }
        ],
        "must_draw": "Draw the approaches to the condyle with the facial nerve and the wire or miniplate fixation.",
        "viva_questions": [
            "List the absolute indications for open surgery of condylar fractures. (Answer: Fracture dislocations in the auditory canal or middle cranial fossa (rare), anterior dislocation with restricted mandibular movements, and bilateral condylar fractures with a comminuted LeFort III type craniofacial dysjunction. [p612])",
            "List the relative indications. (Answer: Subcondylar overriding with anterior open bite, anterior and medial displacement, delayed treatment with painful malunion, loss of posterior teeth, and fragment position interfering with function. [p613])",
            "What are the residual problems of conservative treatment? (Answer: Ankylosis, malocclusion, continued pain and dysfunction. [p612])",
            "Discuss the approaches to the condyle. (Answer: Modified preauricular incision for high fractures through a subtemporal fascial-periosteal envelope that stays posterior then deep to the facial nerve; postramal approach for subcondylar fractures. [p613])",
            "What are the methods of fixation? (Answer: Transosseous wiring, miniplating, and threaded pins, Kirschner wire or lag screw from the inferior aspect into the head. [p613])",
            "How is the patient prepared and positioned? (Answer: Temporal region shaved, preauricular skin and ear prepared, head with the sagittal plane parallel to the table using a shoulder sandbag; arch bars or wiring placed beforehand to cut surgical time. [p613])",
            "Describe the incision and exposure. (Answer: Blunt retractors, zygomatic arch located, the depression in its lower border marks the joint, transverse facial vessels cut and tied, inverted L incision from the lower arch border to the outer ramus. [p613])",
            "Describe wiring of a laterally displaced condyle. (Answer: Strip the neck periosteum, insert the condylar retractor from posterior to medial, drill through the outer to inner cortex, pass a 26-G double wire and grasp it medially, locate the mandibular fragment, drill the ramal hole, draw the wire through, reduce under direct vision with temporary IMF and twist the ends. [p614-p615])",
            "How is a medially displaced condyle handled? (Answer: The procedure is reversed: the mandibular fragment is located first by manipulation and the same steps repeated. [p615])",
            "What is done at the end of the operation? (Answer: Layered closure and dressing; temporary IMF removed for extubation and replaced next day; immobilization 15-20 days. [p615])",
            "Describe miniplate fixation. (Answer: Reduce, adapt a small four-hole or two-hole plate to the external cortex and fix with monocortical self-tapping screws. [p615-p616])",
            "When is condylectomy recommended? (Answer: When a high anteromedially displaced fragment cannot be replanted as a free graft to the ramal stump. [p616])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 7
    {
        "id": "trauma_ch35_malunion_dysarthrosis_meta_arthrosis_pseudoarthrosis",
        "title": "Malunion (Dysarthrosis, Meta-arthrosis) and Pseudoarthrosis of the Mandibular Condyle",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "4 min read",
        "key_points": [
            "Dysarthrosis: morphological change in an unreduced fracture dislocation producing a nonarticulating deformed condyle; the malunion disturbs anatomy and function with pain and limitation of movement (OMS Reference, p616).",
            "Meta-arthrosis: healed fracture in malposition producing no symptoms; anatomically altered, transformed, modified joints that are functionally acceptable (p616).",
            "Pseudoarthrosis: a false joint, very painful during normal excursions; condylectomy may be required (p616).",
            "Points to remember: classification and etiology, diagnostic findings, treatment of condylar fractures (p616)."
        ],
        "clinical_pearl": "Dysarthrosis hurts and limits movement, meta-arthrosis is a healed malposition that works well and needs no treatment, and pseudoarthrosis is a painful false joint that may need condylectomy: the symptoms, not the radiograph, decide whether to operate.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the complications of condylar fractures: dysarthrosis, meta-arthrosis and pseudoarthrosis.",
                     "Define malunion of the mandibular condyle and discuss the types and their management."],
                    ["Dysarthrosis.",
                     "Meta-arthrosis.",
                     "Pseudoarthrosis of the condyle.",
                     "Difference between dysarthrosis and meta-arthrosis.",
                     "Role of condylectomy in condylar fractures."],
                    ["Define dysarthrosis.",
                     "Define meta-arthrosis.",
                     "What is pseudoarthrosis?",
                     "Which condition may need condylectomy?",
                     "Which type of malunion is symptom free?"])
            },
            {
                "title": "2. Malunion (Dysarthrosis or Meta-arthrosis) and Pseudoarthrosis",
                "content": """(`OMS Reference` [p616])

> **Dysarthrosis:** "Here morphological change is seen in unreduced fracture dislocation producing nonarticulating deformed condyle. The malunion results in disturbance in anatomy as well as in function. Patient will have pain and limitation of movements of lower jaw (Figs 35.23A to E)." (`OMS Reference` [p616])

> **Meta-arthrosis:** "It is result of healed fracture in malposition, but it produces no symptoms. These are the type of joints with altered anatomy, but functionally acceptable (anatomically altered, transformed, modified joints) (Figs 35.24A to C)." (`OMS Reference` [p616])

> **Pseudoarthrosis:** "False joint, very painful during normal excursions. Condylectomy may be required." (`OMS Reference` [p616])

**Points to Remember (chapter end):** classification and etiological factors of condylar fractures; diagnostic findings of condylar fractures; treatment of condylar fractures `[p616]`."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Dysarthrosis?** Unreduced fracture dislocation with a nonarticulating deformed condyle; pain and limited movement `[p616]`.
* **Meta-arthrosis?** Healed malposition without symptoms; functionally acceptable `[p616]`.
* **Pseudoarthrosis?** False joint, very painful on excursions; condylectomy may be required `[p616]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Another name for malunion types?** *Dysarthrosis or meta-arthrosis* `[p616]`.
* **Symptom-free malunion?** *Meta-arthrosis* `[p616]`.
* **Painful nonarticulating condyle?** *Dysarthrosis* `[p616]`.
* **False joint?** *Pseudoarthrosis* `[p616]`.
* **Thoma lists pseudoarthrosis under?** *Old fractures with deformities* `[p608]`."""
            },
            {
                "title": "Must-Draw Diagram: Late Sequelae of Condylar Fractures",
                "content": "Draw in exam: three small joint sketches labelled dysarthrosis (deformed nonarticulating condyle, painful), meta-arthrosis (malposition, painless, functional) and pseudoarthrosis (false joint, painful, condylectomy). View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Dysarthrosis versus Meta-arthrosis versus Pseudoarthrosis",
                "headers": ["Feature", "Dysarthrosis", "Meta-arthrosis", "Pseudoarthrosis"],
                "rows": [
                    ["Meaning", "Morphological change in an unreduced fracture dislocation: nonarticulating deformed condyle", "Healed fracture in malposition; anatomically altered, transformed joint", "False joint"],
                    ["Symptoms", "Pain and limitation of lower jaw movement", "None; functionally acceptable", "Very painful during normal excursions"],
                    ["Treatment", "Not stated in the text", "Not stated in the text", "Condylectomy may be required"],
                    ["Source", "OMS Reference [p616]", "OMS Reference [p616]", "OMS Reference [p616]"]
                ]
            }
        ],
        "must_draw": "Draw dysarthrosis, meta-arthrosis and pseudoarthrosis with their symptoms.",
        "viva_questions": [
            "Define dysarthrosis. (Answer: Morphological change in an unreduced fracture dislocation producing a nonarticulating deformed condyle; the malunion disturbs anatomy and function, with pain and limitation of movements of the lower jaw. [p616])",
            "Define meta-arthrosis. (Answer: The result of a healed fracture in malposition that produces no symptoms; anatomically altered, transformed, modified joints that are functionally acceptable. [p616])",
            "Define pseudoarthrosis and its management. (Answer: A false joint, very painful during normal excursions; condylectomy may be required. [p616])",
            "How do dysarthrosis and meta-arthrosis differ? (Answer: Both are malunions, but dysarthrosis is painful and limits movement, while meta-arthrosis is symptom free and functionally acceptable. [p616])",
            "What causes dysarthrosis? (Answer: An unreduced fracture dislocation. [p616])",
            "Why may a malunited condyle still be acceptable? (Answer: In meta-arthrosis the altered anatomy is functionally acceptable and produces no symptoms. [p616])",
            "Where does Thoma place pseudoarthrosis? (Answer: Among old fractures with deformities, with ankylosis. [p608])",
            "What are the chapter's points to remember? (Answer: Classification and etiological factors of condylar fractures, diagnostic findings, and treatment of condylar fractures. [p616])",
            "What relative indication for surgery concerns malunion? (Answer: Delayed treatment where there is pain and dysfunction associated with a malunited fracture. [p613])",
            "What residual problems follow conservative treatment? (Answer: Ankylosis, malocclusion, continued pain and dysfunction. [p612])",
            "Which sequela needs condylectomy according to the text? (Answer: Pseudoarthrosis. [p616])",
            "Which sequela is called a transformed or modified joint? (Answer: Meta-arthrosis. [p616])"
        ]
    }
]
