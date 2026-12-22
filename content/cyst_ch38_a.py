# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 9, Cysts and Tumors
Chapter 38: Benign Tumors of the Jaw Bones (OMS Reference, PDF pages 692-752), part A

Essay topics in this file:
1. Definitions and classification of benign jaw tumors
2. Clinical evaluation of a jaw lesion: history, examination, imaging and biopsy
3. Principles of surgical management and enucleation
4. Marginal resection and peripheral osteotomy
5. Segmental resection and disarticulation
6. Maxillectomy
7. Reconstruction after resection
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cyst_ch37_a import _topic


CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "cyst_ch38_definitions_classification",
        "Benign Jaw Tumors: Definitions and Classifications (Odontogenic and Nonodontogenic)",
        "12 min read",
        [
            "Tumor or neoplasm is an abnormal new, uncoordinated growth from excessive, autonomous, purposeless proliferation of cells that continues even after the stimulus stops (OMS Reference, p692).",
            "A benign tumor grows slowly, is usually encapsulated, enlarges by peripheral expansion, pushes structures away and does not metastasize, but may be locally aggressive (p692).",
            "Benign jaw tumors are odontogenic or nonodontogenic (p692).",
            "Odontogenic origins: ectodermal (dental lamina rests of Serres, enamel organ or reduced enamel epithelium, HERS) and mesenchymal (dental papilla, dental sac) (p692).",
            "Classifications: Thoma and Goldman 1946; Pindborg and Clausen 1958 modified by Gorlin 1961; Kramer, Pindborg and Shear 1992; WHO 2005 histological, which renamed the OKC as keratocystic odontogenic tumor (p693).",
        ],
        "Learn one classification by its three groups first (epithelium alone, epithelium with ectomesenchyme, ectomesenchyme with or without epithelium); every other list in the chapter is a variation on those three.",
        (
            ["Define tumor. Classify benign odontogenic tumors of the jaws.",
             "Classify the tumors of the jaw bones, odontogenic and nonodontogenic."],
            ["WHO 2005 classification of odontogenic tumors.", "Origin of odontogenic tumors.", "Differences between benign and malignant tumors."],
            ["Define tumor.", "What is a hamartoma?", "Who redesignated the OKC as a tumor, and when?", "Name two mixed odontogenic tumors."],
        ),
        [
            ("Definitions: Tumor, Benign and Malignant", """(`OMS Reference` [p692])

> **Tumor:** "Tumor or neoplasm is an abnormal new, uncoordinated growth in the body, which results from excessive, autonomous, purposeless proliferation of cells, which continues its growth, even after cessation of stimuli (Tumor-swelling)." (`OMS Reference` [p692])

Tumors are broadly divided into **benign** and **malignant**, depending on behavior pattern and cellular structure.

| Feature | Benign tumor | Malignant tumor |
|---|---|---|
| Cells | Resemble those normally present but arranged atypically and behave abnormally | |
| Growth | Slow; enlarges by **peripheral expansion**, pushes away adjoining structures | Rapidly **infiltrates** surrounding tissues including vital structures |
| Capsule | Usually **encapsulated** | |
| Metastasis | None (may still be locally aggressive) | Distant spread, usually by lymph and blood |
| Effect on host | The term benign implies mild and nonprogressive | Endangers the life of its host |

The benign jaw tumors are divided into **odontogenic** and **nonodontogenic** tumors."""),
            ("Odontogenic Lesions: Origin and Terms", """(`OMS Reference` [p692])

Odontogenic structures are formed by **inductive interactions between epithelium and mesenchyme**. Formation begins in the **5th and 6th week of intrauterine life** and continues till about the **16th year** after birth, so lesions (malformations, hamartomas, neoplasms) can develop from these tissues during this long period. The three forms should be distinguished on clinical and histologic study.

- **Malformation:** not neoplastic, but can cause a functional or esthetic problem because of its size or anatomical site.
- **Hamartoma:** a benign lesion composed of a new growth of mature cells on existing blood vessels (a lesion resulting from faulty development of the embryo).
- **Odontogenic tumors:** "A group of neoplasm or tumor like malformations arising from cells of odontogenic apparatus or their remnants. The abnormal tissue in each of these tumors often can be correlated with similar tissue in normal odontogenesis."
- **A benign odontogenic cyst or self-limiting tumor** may show an aggressive or malignant transformation (MT). Therefore management is always surgical; the modality varies with biological behavior and growth potential.

**Table 38.1A: origin of odontogenic tumors**

| Ectodermal (epithelial) origin | Mesenchymal (connective tissue) origin |
|---|---|
| Dental lamina: epithelial rests of Serres | Dental papilla |
| Enamel organ: reduced enamel epithelium | Dental sac |
| Hertwig's epithelial root sheath (HERS) | |"""),
            ("History of the Classifications", """(`OMS Reference` [p693])

Odontogenic tumors are not all neoplasms in the strict sense; some are hamartomatous or malformation-like.

- **Thoma and Goldman, 1946:** based on tissue cell of origin and the induction effect of epithelium on mesenchyme. Three groups: (1) primarily derived from **epithelium**, (2) predominantly from **mesenchyme**, (3) a **mixed** group.
- **Pindborg and Clausen, 1958**, modified by **Gorlin, 1961** (Table 38.3): embryologic principles.
- **Kramer, Pindborg, Shear, 1992** (Table 38.1B): embryonal inductive influence of one tissue on another; tissues derived from ectoderm (enamel organ) or mesenchyme proper (mesoderm); introduced the principle of **ectomesenchyme** (cells of the neural crest during an early phase of embryogenesis).
- **WHO, 2005** (Table 38.2): histological classification; the odontogenic keratocyst (OKC), earlier considered a primordial cystic lesion, is redesignated **keratocystic odontogenic tumor (KCOT)**."""),
            ("Kramer, Pindborg and Shear 1992 (Table 38.1B)", """(`OMS Reference` [p693])

| Group | Tumors |
|---|---|
| **A. Odontogenic epithelium without odontogenic ectomesenchyme** | 1. Ameloblastoma; 2. Calcifying epithelial odontogenic tumor (CEOT, Pindborg tumor); 3. Clear cell odontogenic tumor; 4. Squamous odontogenic tumor |
| **B. Odontogenic epithelium with odontogenic ectomesenchyme, with or without dental hard tissue formation** | 1. Ameloblastic fibroma; 2. Ameloblastic fibrodentinoma (dentinoma); 3. Odontoameloblastoma; 4. Adenomatoid odontogenic tumor (AOT); 5. Complex odontome; 6. Compound odontome |
| **C. Odontogenic ectomesenchyme with or without inclusion of odontogenic epithelium** | 1. Odontogenic fibroma; 2. Myxoma (odontogenic myxoma, myxofibroma); 3. Benign cementoblastoma (true cementoma) |"""),
            ("WHO Histological Classification 2005 (Table 38.2)", """(`OMS Reference` [p693])

**Classification of benign odontogenic tumors**

**A. Odontogenic epithelium with mature, fibrous stroma without odontogenic ectomesenchyme**

1. Ameloblastoma, solid/multicystic type
2. Ameloblastoma, extraosseous/peripheral type
3. Ameloblastoma, desmoplastic type
4. Ameloblastoma, unicystic type
5. Squamous odontogenic tumor
6. Calcifying epithelial odontogenic tumor (CEOT)
7. Adenomatoid odontogenic tumor (AOT)
8. Keratocystic odontogenic tumor (KCOT)

**B. Odontogenic epithelium with odontogenic ectomesenchyme, with or without hard tissue formation (mixed odontogenic tumors)**

1. Ameloblastic fibroma
2. Ameloblastic fibrodentinoma
3. Ameloblastic fibro-odontoma
4. Odontoma
5. Odontoma, complex type
6. Odontoma, compound type
7. Odonto-ameloblastoma
8. Calcifying cystic odontogenic tumor
9. Dentinogenic ghost cell tumor

**C. Mesenchyme and/or odontogenic ectomesenchyme with or without odontogenic epithelium**

1. Odontogenic fibroma
2. Odontogenic myxoma/myxofibroma/fibromyxoma
3. Cementoblastoma"""),
            ("Gorlin's Modification (Table 38.3)", """(`OMS Reference` [p694])

**1. Epithelial odontogenic tumors**

| Sub-group | Tumors |
|---|---|
| **A. Minimal inductive change in connective tissue (ectodermal origin)** | Ameloblastoma; adenomatoid odontogenic tumor; calcifying epithelial odontogenic tumor (CEOT) |
| **B. Marked inductive change in connective tissue (mixed origin)** | Ameloblastic fibroma; ameloblastic odontoma; odontoma; complex odontoma; compound odontoma |

**2. Mesodermal odontogenic tumors**

1. Odontogenic myxoma
2. Odontogenic fibroma
3. Cementoma: (a) periapical cemental dysplasia (PCD); (b) benign cementoblastoma; (c) cementifying fibroma; (d) familial multiple (gigantiform) cementoma (florid osseous dysplasia, FOD)"""),
            ("Nonodontogenic Tumors (Tables 38.4 and 38.5)", """(`OMS Reference` [p693-p694])

Nonodontogenic tumors of the jaw include a wide spectrum of lesions from different tissues.

**Table 38.4: nonodontogenic tumors and fibro-osseous lesions of the jaw bones**

| A. Nonodontogenic tumors | B. Fibro-osseous lesions |
|---|---|
| 1. Central fibroma; 2. Myxofibroma; 3. Ossifying fibroma; 4. Osteoma; 5. Osteoid osteoma; 6. Benign osteoblastoma; 7. Chondroma; 8. Giant cell granuloma; 9. Central hemangioma; 10. Benign tumors of nerve tissue | 1. Fibrous dysplasia of bone; 2. Cherubism (inherited fibro-osseous bone disease); 3. Ossifying fibroma; 4. Central giant cell granuloma |

**Table 38.5: WHO classification of nonodontogenic tumors of the jaws**

- **I. Osteogenic neoplasms:** cemento-ossifying fibroma
- **II. Nonneoplastic bone lesions:** (1) fibrous dysplasia of the jaws; (2) cemento-osseous dysplasias: periapical, focal, florid (gigantiform)
- **III. Other cemento-osseous dysplasias:** (a) cherubism; (b) central giant cell granuloma"""),
            ("Points to Remember (Chapter Checklist)", """(`OMS Reference` [p751])

- Odontogenic and nonodontogenic tumor classifications.
- General principles of management of a jaw lesion and clinical examination.
- Principles of surgical management of jaw tumors.
- Odontogenic tumors of various origins, including those from odontogenic ectomesenchyme with or without odontogenic epithelium.
- Nonodontogenic lesions of the jaws and nonneoplastic bone lesions.
- Keratocystic odontogenic tumor."""),
        ],
        [("Benign versus malignant tumor", ["Feature", "Benign", "Malignant"],
          [["Growth", "Slow, peripheral expansion", "Rapid infiltration"],
           ["Capsule", "Usually encapsulated", "Infiltrates surrounding tissue"],
           ["Metastasis", "Absent", "Present, by lymph and blood"],
           ["Neighbouring structures", "Pushed away", "Invaded, including vital structures"]])],
        "The three-group tree of odontogenic tumors (Kramer, Pindborg, Shear 1992) with the members of each group.",
        [
            ("Define tumor.", "Abnormal new, uncoordinated growth from excessive, autonomous, purposeless cell proliferation that continues after the stimulus stops [p692]"),
            ("Name the two broad categories of benign jaw tumors.", "Odontogenic and nonodontogenic [p692]"),
            ("What is a hamartoma?", "A benign lesion composed of a new growth of mature cells on existing blood vessels, from faulty embryonic development [p692]"),
            ("What is a malformation?", "Not neoplastic, but causes a functional or esthetic problem because of its size or site [p692]"),
            ("Which ectodermal tissues give rise to odontogenic tumors?", "Dental lamina rests of Serres, enamel organ or reduced enamel epithelium, Hertwig's epithelial root sheath [p692]"),
            ("Which mesenchymal tissues?", "Dental papilla and dental sac [p692]"),
            ("Which 1992 classification introduced ectomesenchyme?", "Kramer, Pindborg and Shear [p693]"),
            ("From where is ectomesenchyme derived?", "Cells of the neural crest during an early phase of embryogenesis [p693]"),
            ("What did WHO 2005 rename the OKC?", "Keratocystic odontogenic tumor (KCOT) [p693]"),
            ("Who modified the 1958 Pindborg and Clausen classification?", "Gorlin, in 1961 [p693]"),
            ("Name an osteogenic neoplasm in the WHO nonodontogenic list.", "Cemento-ossifying fibroma [p694]"),
            ("Which other name has the CEOT?", "Pindborg tumor [p693]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "cyst_ch38_evaluation_biopsy",
        "Clinical Evaluation of a Jaw Lesion: History, Examination, Imaging and Biopsy",
        "12 min read",
        [
            "Duration: prolonged may be congenital; long duration without pain suggests benign; short duration with rapid growth suggests malignancy (OMS Reference, p694).",
            "Inspection and palpation are the main methods; percussion is only for the dentition and auscultation for suspected vascular lesions; large lesions are palpated bimanually (p695).",
            "A pulsatile lesion indicates a large vascular component: feel the thrill, listen for the bruit (p695).",
            "Aspirate any fluid-containing or intraosseous lesion before surgery with an 18-G needle and 5/10 cc syringe at the most fluctuant point (p696).",
            "Incisional biopsy: representative wedge including normal tissue, avoid necrotic areas, do not crush, place at once in 10% formalin (p696).",
        ],
        "Never open a jaw swelling before you have aspirated it: straw fluid, pus, air or bright blood each change the plan, and blood that enters the syringe without pulling the piston warns of a vascular lesion.",
        (
            ["Describe the general principles of management of a jaw lesion: history, clinical examination, imaging and biopsy."],
            ["Aspiration biopsy.", "Incisional biopsy and its rules.", "Fine needle aspiration cytology.", "Palpation of a jaw swelling."],
            ["What does a bloody aspirate suggest?", "When is excisional biopsy used?", "Why is exfoliative cytology limited?", "Which fixative is used?"],
        ),
        [
            ("History of the Lesion", """(`OMS Reference` [p694-p695])

**Duration**

| Duration | Suggests |
|---|---|
| Prolonged duration | May be congenital |
| Long duration without pain | Benign neoplasm |
| Short duration, rapid growth | Malignant growth |

- **Mode of onset and progress:** history of trauma may be obtained in many bone lesions like osteogenic sarcoma. Spontaneous, rapidly growing swelling may be malignant; a very slowly growing lesion may be benign.
- **Exact site and shape:** essential in a huge swelling, to know the origin.
- **Progress:** slow or stationary for a long time (benign); growing again after a stationary period of months or years (MT in a benign lesion); continuously increasing (malignant).
- **Change in character:** ulceration, fluctuation, softening; a painless swelling becoming painful suggests secondary infection.
- **Associated symptoms:** pain, abnormal sensations, anesthesia, paresthesia, dysphasia, nasal obstruction and breathing difficulty, tenderness, lymphadenopathy.
- **Trismus:** from involvement of the pterygoid plates.
- **Similar swelling elsewhere:** multiple involvement due to metastasis.
- **Loss of body weight:** malignant growth.
- **Recurrence** after previous surgery.
- **Habits:** smoking, tobacco chewing."""),
            ("Clinical Examination: Inspection and Palpation", """(`OMS Reference` [p695])

Examine the lesion, the whole oral cavity, the external facial area and all regional lymph nodes, with a quick general physical examination. **Inspection and palpation** are used for the lesion; percussion only for the dentition; auscultation for suspected vascular lesions; large lesions by **bimanual palpation** for intra- and extraoral extent.

**Inspection**

- Number (single or multiple), size, site (palatal swellings may be of salivary gland and not odontogenic origin).
- Shape: ovoid, spherical, localized, diffuse.
- Color: red or purple (hemangioma), blue (ranula).
- Surface: smooth, lobulated (benign) or irregular, ulcerated, fungating (malignancy).
- Pedunculated or sessile.
- Skin over swelling: red, hot skin suggests secondary infection.

**Palpation** (gentle and systematic)

- **Consistency:** soft (lipoma), firm (fibroma), bony hard (osteoma), hard or indurated, cystic; uniform or variable; egg shell crackling; fluctuation.
- **Pulsations:** a large vascular component; feel the **thrill**; auscultation may reveal a **bruit**.
- **Fixity** to skin, mucosa or underlying structures.
- **Lymph nodes:** systematic palpation."""),
            ("Imaging", """(`OMS Reference` [p695])

Plain radiographs, CT and CT three-dimensional reconstruction show the **site, size, shape, intralesional calcifications, cystic degeneration, inclusion of vital structures, tooth displacement, root resorption and extent** (confined to bone or extended into soft tissue).

- **Bone scan / scintigraphy:** distant metastasis in malignancy.
- **MRI:** soft tissue extension and lymphadenopathy.
- **Angiography:** vascular tumors.
- **Confirmatory diagnosis:** histopathology following biopsy."""),
            ("Biopsy Techniques", """(`OMS Reference` [p695-p696])

Biopsy: tissue obtained from a living person and sent for histopathological examination. The technique depends on the nature, access, extent and tissue of the lesion: **exfoliative cytology, aspiration biopsy, incisional biopsy, excisional biopsy**. Intraoperative **frozen section** can show the extent of surgery needed. It may be done under LA, sedation or GA.

- **Exfoliative cytology:** no role in a closed jaw lesion; in suspected jaw malignancy an initial screening by scraping; false negatives are common, so it is not a substitute for biopsy.
- **Aspiration biopsy** (needle and syringe):

| Aspirate | Meaning |
|---|---|
| Cannot aspirate fluid or air | Solid lesion |
| Straw colored fluid | Cystic lesion |
| Pus | Infected lesion |
| Air | Traumatic bone cavity |
| Bright red blood without pulling the piston | Vascular lesion |
| Bloody aspirate | Aneurysmal bone cyst, central giant cell granuloma |

Do it for all fluid-containing or intraosseous lesions before surgery: **18-G needle, 5/10 cc syringe**, most fluctuant point. Send material for (1) pathological examination, (2) chemical analysis or (3) microbiologic culture.

- **FNAC:** deep lesions such as salivary gland neoplasms, neck masses, soft tissue tumors in bone. With **Silverman needle** a strip of intact tissue **1.5 mm wide and about 1.5 cm long** can be obtained. A negative result is often unreliable; adjunct only.
- **Excisional biopsy:** complete removal with some normal tissue; smaller lesions that can be excised without much mutilation."""),
            ("Incisional Biopsy and its Rules", """(`OMS Reference` [p696])

For larger lesions a small wedge representing the entire lesion is taken.

- Choose the site after completing clinical and radiological examination.
- Always try aspiration before incisional biopsy.
- Plan the incision keeping the final surgical procedure in view.
- Incise representative areas in a wedge fashion.
- Include some normal tissue.
- Avoid ulcerated and necrotic areas.
- Avoid injury to nerves, teeth and blood vessels.
- Obtain sufficient tissue and do not crush it.
- Prefer deeper to superficial biopsies.
- Achieve hemostasis before closure.
- A **nonresorbable tissue barrier** may be placed over the bony entrance to stop fluid or lesional cells escaping into uninvolved tissue.
- Orient and mark the specimen.
- Immerse completely and immediately in **10% formalin**."""),
        ],
        [],
        "A flow chart from history to inspection and palpation, imaging, aspiration and biopsy.",
        [
            ("What does long duration without pain suggest?", "Benign neoplasm [p694]"),
            ("What does short duration with rapid growth suggest?", "Malignant growth [p694]"),
            ("When is auscultation used?", "For suspected vascular lesions [p695]"),
            ("What colour are a hemangioma and a ranula?", "Red or purple, and blue [p695]"),
            ("What does a pulsatile lesion indicate?", "A large vascular component; thrill and bruit may be found [p695]"),
            ("What does air on aspiration suggest?", "Traumatic bone cavity [p696]"),
            ("Which needle and syringe for aspiration?", "18-G needle with 5 or 10 cc syringe at the most fluctuant point [p696]"),
            ("What size of tissue can a Silverman needle give?", "1.5 mm wide and about 1.5 cm long [p696]"),
            ("Which biopsy is used for small lesions?", "Excisional biopsy with some normal tissue [p696]"),
            ("In what is a biopsy specimen fixed?", "10% formalin, completely immersed [p696]"),
            ("Why place a barrier over the bony window after incisional biopsy?", "To prevent fluid or lesional cells escaping into uninvolved tissue [p696]"),
            ("Which study shows soft tissue extension best?", "MRI [p695]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "cyst_ch38_surgical_principles_enucleation",
        "Principles of Surgical Management of Jaw Tumors, Resection Terminology and Enucleation",
        "11 min read",
        [
            "Goals: complete eradication, preservation of normal tissue, excision with least morbidity, restoration of tissue, form and function, and long-term follow-up (OMS Reference, p696-p697).",
            "Gold, Upton and Marx 1991 terms: enucleation, curettage, marsupialization, recontouring, resection without continuity defect, resection with continuity defect, disarticulation (p697).",
            "Partial, total and composite resection; disarticulation when the condylar head is removed (p697).",
            "Factors: location, aggressiveness, size and confinement, vital structures, maxilla or mandible, reconstruction method (p697).",
            "Enucleation suits tumors that grow by expansion with a distinct, often corticated separation from bone (p698).",
        ],
        "Match the operation to the biology, not to the size alone: an expansile encapsulated lesion is shelled out, an infiltrating one is cut out with a margin of normal bone.",
        (
            ["Describe the principles of surgical management of benign jaw tumors and the factors that decide the operation."],
            ["Resection with and without continuity defect.", "Indications for enucleation.", "Factors evaluated before tumor surgery."],
            ["What is disarticulation?", "What is composite resection?", "Which maxillary tumors have poorer prognosis and why?"],
        ),
        [
            ("Goals and Planning", """(`OMS Reference` [p696-p697])

**Goals of treatment:** (1) complete eradication of the lesion; (2) preservation of normal tissue as permissible; (3) excision with least morbidity; (4) restoration of tissue loss, form and function; (5) long-term follow-up for recurrence.

Before planning, the surgeon discusses biological behavior, histologic pattern and recurrence rate with the pathologist and correlates clinical, radiological and histopathological findings."""),
            ("Surgical Terminology (Gold, Upton and Marx, 1991)", """(`OMS Reference` [p697])

All excisions of jaw bone lesions can be described as: **enucleation, curettage, marsupialization, recontouring, resection without continuity defect (RsCD), resection with continuity defect (RcwCD), disarticulation.**

| Term | Meaning |
|---|---|
| Enucleation with or without curettage, marsupialization | Mainly for cystic lesions; also many small nonaggressive tumors that grow by expansion rather than infiltration |
| Resection without continuity defect (**marginal resection, en bloc**) | For locally invasive or aggressive tumors, including some normal tissue to lessen recurrence |
| Resection with continuity defect | More extensive lesions, including resection of the inferior border of the mandible |
| **Partial resection** | Full-thickness portion of the jaw removed; from a small continuity defect or segmental resection to hemimandibulectomy |
| **Disarticulation** | Condylar head included in the resection: hemimandibulectomy with disarticulation (if the head is retained for rehabilitation: without disarticulation) |
| **Total resection** | Removal of the involved bone: maxillectomy or mandibulectomy |
| **Composite resection** | For malignant tumors: wider margins, with neck and lymph node dissection; radiotherapy or chemotherapy alone or added according to tumor type |"""),
            ("Factors to be Evaluated before Surgery", """(`OMS Reference` [p697-p698])

1. **Anatomical location:** access affects prognosis. Small benign lesions in inaccessible areas (infratemporal region, pterygomaxillary fissure) are harder to treat. Aggressive anterior mandibular tumors are more accessible with better prognosis. Intraosseous tumors are more difficult than extraosseous ones.
2. **Aggressiveness:** locally invasive tumors need wider resection to prevent recurrence.
3. **Size and confinement to bone:** important especially in the mandible. If the inferior border is uninvolved, marginal resection without continuity defect is possible. If cortices are perforated and soft tissue invaded, wider resection with more soft tissue is needed.
4. **Proximity to vital structures:** preserve neurovascular structures and teeth, but sacrifice them if the tumor is aggressive.
5. **Maxilla or mandible:** maxillary tumors have **poorer prognosis**; nearness to sinus, nasal cavity, orbit, cranial fossa and nasopharynx lets them grow silently to a large size with late symptoms.
6. **Rehabilitation and reconstruction:** much easier in the mandible. Continuity is kept with reconstruction plates; bone graft primary or secondary; smaller defects with bone grafts, alloplastic or synthetic material or combinations; after maxillectomy an obturator denture improves speech and mastication; microvascular surgery and later dental implants complete rehabilitation."""),
            ("Enucleation with or without Curettage: Indications", """(`OMS Reference` [p698])

- Tumors that grow by **expansion rather than infiltration**.
- Lesions in bone with a **distinct separation** from surrounding bone.
- Often a **cortical margin** of bone delineates the tumor or cyst.

| Group | Tumors treated by enucleation |
|---|---|
| **Odontogenic tumors** | Odontoma, ameloblastic fibroma, ameloblastic fibrodontoma, adenomatoid odontogenic tumor, cementoblastoma |
| **Fibro-osseous lesions and nonodontogenic tumors** | Ossifying fibroma, cherubism, central giant cell granuloma, osteoblastoma |
| **Other lesions** | Hemangioma, eosinophilic granuloma, neurofibroma, neurilemmoma, pigmented neuroectodermal tumor |

The surgical procedure of enucleation is described with the cysts (Chapter 37)."""),
        ],
        [("Levels of resection", ["Level", "What is removed", "Continuity"],
          [["Enucleation / curettage", "The lesion only", "Kept"],
           ["Marginal (en bloc) resection", "Lesion with a rim of normal bone", "Kept"],
           ["Segmental / partial resection", "Full thickness segment", "Lost"],
           ["Disarticulation", "Segment with the condylar head", "Lost"],
           ["Composite resection", "Jaw with neck dissection (malignant)", "Lost"]])],
        "A lateral view of the mandible showing enucleation, marginal resection, segmental resection and disarticulation lines.",
        [
            ("State the first goal of jaw tumor surgery.", "Complete eradication of the lesion [p696]"),
            ("Who standardised the surgical terminology, and when?", "Gold, Upton and Marx, 1991 [p697]"),
            ("What is another name for marginal resection?", "En bloc resection, resection without continuity defect [p697]"),
            ("What is disarticulation?", "Resection that includes the condylar head [p697]"),
            ("What is total resection?", "Removal of the involved bone, maxillectomy or mandibulectomy [p697]"),
            ("Which tumors need composite resection?", "Malignant tumors [p697]"),
            ("Which tumors have poorer prognosis, maxillary or mandibular?", "Maxillary, because they grow silently towards sinus, orbit and cranium [p697]"),
            ("When can the inferior border be preserved?", "When it is not involved in the lesion [p697]"),
            ("When is enucleation indicated?", "Tumors growing by expansion with a distinct, often corticated separation from bone [p698]"),
            ("Name three odontogenic tumors treated by enucleation.", "Odontoma, ameloblastic fibroma, adenomatoid odontogenic tumor (also ameloblastic fibrodontoma, cementoblastoma) [p698]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "cyst_ch38_marginal_resection_peripheral_osteotomy",
        "Marginal (En Bloc) Resection and Peripheral Osteotomy: Intraoral and Extraoral",
        "11 min read",
        [
            "Indicated for benign lesions prone to recur, incompletely encapsulated or growing beyond the apparent capsule, and for recurrence after enucleation (OMS Reference, p698).",
            "Jaw continuity is retained, so deformity and secondary cosmetic and prosthetic surgery are avoided (p698).",
            "Intraoral: extract one tooth on each side, cut vertically through the sockets buccal to lingual, join with a horizontal cut through normal bone (p698-p699).",
            "Extraoral peripheral osteotomy relies on the fact that the inferior border, posterior ramus border and condyle are generally spared (p699).",
            "If the lesion is perforated, sacrifice the overlying mucosa with the tumor (p698).",
        ],
        "A thin rim of cortex at the lower and back border is enough for bone to regenerate, especially in young patients, so do not sacrifice continuity that the tumor has not reached.",
        (
            ["Describe the indications and technique of marginal resection of the mandible for a benign tumor."],
            ["Extraoral peripheral osteotomy.", "Intraoral marginal resection.", "Which tumors are treated by en bloc resection?"],
            ["Why is one tooth extracted on each side?", "What is done if the lesion perforates?", "Which parts of the mandible are usually spared?"],
        ),
        [
            ("Indications", """(`OMS Reference` [p698])

Enucleation of a locally aggressive lesion is **not safe** and makes recurrence almost inevitable. En bloc or marginal resection is indicated:

- in benign lesions with a **known propensity for recurrence**;
- in lesions **incompletely encapsulated** or tending to grow beyond their surgically apparent capsule;
- for **recurrent** lesions previously treated by enucleation alone.

**Lesions treated by this method:** ameloblastoma, calcifying epithelial odontogenic tumor (CEOT), myxoma, ameloblastic odontoma, squamous odontogenic tumor, benign chondroblastoma, hemangioma.

**Advantage:** complete excision while the **continuity of the jaw is retained**, avoiding deformity, disfigurement and the need for secondary cosmetic surgery and prosthetic rehabilitation."""),
            ("Intraoral Marginal Resection: Procedure", """(`OMS Reference` [p698-p699])

1. **Circumgingival incision**, with releasing incisions into the buccal mucosa on either side of the lesion, leaving at least one or two adjacent teeth on either side.
2. Reflect the **full thickness mucoperiosteal flap**; take care not to perforate the lesion. If perforated, **sacrifice the overlying mucosa** with the tumor.
3. **Extract the tooth next to the tumor on each side.**
4. **Vertical osteotomies** through the extraction sockets with bur or saw, from buccal to lingual cortex.
5. Join them with a **horizontal cut** well beyond the tumor including normal bone, through both cortices.
6. Remove the tumor with normal bone using an **osteotome**; involved teeth come out with the block in toto.
7. Smooth sharp margins with round bur or bone file.
8. Trim the excess flap and suture.

Local anesthesia with sedation for smaller lesions, or general anesthesia."""),
            ("Extraoral Peripheral Osteotomy: Rationale and Indication", """(`OMS Reference` [p699])

Complete resection involving the horizontal and ascending rami, or disarticulation, causes considerable disability. Peripheral osteotomy allows complete removal and is less debilitating. It is based on the observation that the **cortical inferior border of the body, the posterior border of the ascending ramus and the condyle are generally not involved** in the benign tumor process. Bone regenerates from these areas even when only a thin rim is preserved, especially in young patients, restoring much of the jaw anatomy.

**Indication:** large lesions involving the posterior mandible."""),
            ("Extraoral Peripheral Osteotomy: Operative Steps", """(`OMS Reference` [p699])

1. Dentulous: **crevicular incision** buccally and lingually; reflect the flap and separate buccinator and mylohyoid. Edentulous: no intraoral incision needed.
2. **Extraoral submandibular incision**; expose the inferior border and, if needed, the posterior border of the ramus. The osteotomy site is decided beforehand from CT or radiographs.
3. **Drill holes** in healthy bone around the lesion and connect them until the tumor is separated from the thin span of bone to be retained.
4. Detach **masseter and buccinator** with care to avoid the facial nerve branches.
5. Elevate the alveolar mucoperiosteum, turn the specimen outwards and detach **mylohyoid and internal pterygoid**.
6. Sever **temporalis** above the coronoid.
7. Identify the **inferior alveolar nerve and vessels**, grasp with a hemostat, ligate and cut.
8. Inspect remaining bone; close the intraoral wound **water tight**.
9. Immediate bone graft may be inserted through the extraoral wound and fixed with intraosseous wires or plates.
10. Close in layers with a small **rubber drain** and apply an **external pressure bandage**. Long-term follow-up is mandatory."""),
        ],
        [("Intraoral versus extraoral marginal resection", ["Feature", "Intraoral", "Extraoral peripheral osteotomy"],
          [["Access", "Crevicular and releasing incisions", "Submandibular incision, with intraoral incision if dentulous"],
           ["Best for", "Accessible, smaller lesions", "Large posterior mandibular lesions"],
           ["Bone cut", "Vertical cuts through sockets plus horizontal cut", "Connected drill holes around the lesion"],
           ["Anesthesia", "LA with sedation or GA", "As planned for a major procedure"]])],
        "Marginal resection of a mandibular tumor: vertical cuts through the sockets joined by a horizontal cut, with the lower border left intact.",
        [
            ("When is marginal resection indicated?", "Lesions prone to recur, incompletely encapsulated, or recurrent after enucleation [p698]"),
            ("What is its main advantage?", "Continuity of the jaw is retained [p698]"),
            ("Name three lesions treated by it.", "Ameloblastoma, CEOT, myxoma (also ameloblastic odontoma, squamous odontogenic tumor, chondroblastoma, hemangioma) [p698]"),
            ("What is done if the lesion is perforated during reflection?", "The overlying mucosa is sacrificed with the tumor [p698]"),
            ("Through what are the vertical cuts made?", "The sockets of the extracted adjacent teeth [p699]"),
            ("Which parts of the mandible are usually spared by benign tumors?", "Inferior border of the body, posterior border of the ramus and the condyle [p699]"),
            ("Which muscles are detached on the outer surface, and what is at risk?", "Masseter and buccinator; branches of the facial nerve [p699]"),
            ("Which muscles are detached on the inner surface?", "Mylohyoid and internal pterygoid [p699]"),
            ("What is done to the inferior alveolar bundle?", "It is ligated and cut [p699]"),
            ("Why is a drain used?", "To prevent a hematoma [p699]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "cyst_ch38_segmental_resection_disarticulation",
        "Segmental Resection of the Mandible: Intraoral and Extraoral Approach, Disarticulation and Midline Resection",
        "13 min read",
        [
            "Indications: infiltrative or recurrence-prone lesions, lesions near borders, sinus or nasal cavity, malignancy, recurrent odontogenic tumors, maxillary ameloblastoma, risk of pathologic fracture (OMS Reference, p699).",
            "Posterior to the mental foramen, ligate the inferior alveolar bundle above the lingula before resection (p700).",
            "Intraoral disadvantages: contamination, no dependent drainage, difficult posterior access, maxillary artery risk, 30% infection and graft loss with immediate grafting (p700).",
            "Disarticulation: combined postramal (Hinds) and submandibular (Risdon) incision at least 2 cm below the borders; reconstruction plate with condylar prosthesis (p700-p701).",
            "Anterior resection: suture genioglossus forward to the soft tissues or plate to stop the tongue falling back (p700, p702).",
        ],
        "Whenever the front of the mandible comes out, secure the genioglossus before you detach it: a tongue that falls back is an airway emergency, not a cosmetic problem.",
        (
            ["Describe segmental resection of the mandible: indications, approaches, procedure and precautions.",
             "Describe hemimandibulectomy with disarticulation."],
            ["Advantages and disadvantages of the intraoral approach to resection.", "Resection across the mandibular midline.", "Ligation of the inferior alveolar bundle."],
            ["Which incisions are combined for disarticulation?", "How is airway obstruction prevented?", "Why stabilize segments before removing the specimen?"],
        ),
        [
            ("Indications and Preoperative Assessment", """(`OMS Reference` [p699-p700])

- Lesions that are **infiltrative** or tend to **recur**.
- Lesions extending close to the inferior or posterior border of the mandible, the maxillary sinus or nasal cavity.
- Malignant lesions with high recurrence potential.
- Recurrent odontogenic tumors difficult to examine and access.
- **Maxillary ameloblastomas** with high recurrence rate.
- Lesions close to jaw borders with possibility of **postoperative pathologic fracture**.

Carry out thorough clinical, radiographic and histologic assessment."""),
            ("Intraoral Approach: Advantages and Disadvantages", """(`OMS Reference` [p700])

| Advantages | Disadvantages |
|---|---|
| Excision of involved overlying mucosa is facilitated | Contamination of the wound by oral flora |
| Easy access for arch bars, extraction of involved teeth, ligation of the inferior alveolar bundle, closure of maxillary sinus, forward stability of tongue | No dependent drainage of dead space |
| External scar avoided | Difficult access to the most posterior mandible |
| Extraoral tissues preserved for later reconstruction | Risk to branches of the internal maxillary artery deep in the wound |
| | Immediate bone graft by oral route has higher infection and graft loss (**30%**) |

The patient must be informed and prepared psychologically for the facial and functional deformity and the reconstruction."""),
            ("Intraoral Approach: Procedure", """(`OMS Reference` [p700])

1. Lesion posterior to the mental foramen: **ligate the inferior alveolar neurovascular bundle before resection**.
2. Incision exposes facial and lingual aspects, with or without overlying tissue in the specimen.
3. Extend it posteriorly through buccal mucosa about **7 mm lateral and parallel to the anterior border of the ramus** and external oblique ridge.
4. Blunt dissection over buccinator to the periosteum of the external oblique ridge; incise periosteum and elevate lingually to expose retromolar area, internal oblique ridge and medial ramus **up to the lingula**.
5. Pass a **curved aneurysmal needle** with a ligature around the bundle and ligate it **above the lingula**.
6. Reflect buccal and lingual flaps to the inferior margin.
7. Outline anterior and posterior cuts; complete with bur or saw, buccal to lingual. In tooth-bearing areas remove one or two teeth and cut through an empty socket.
8. Separate with an osteotome; section the bundle **below the ligature**.
9. In anterior resection hold the **genioglossus** with a hemostat before separation and suture it forward to the chin soft tissue or reconstruction plate to prevent airway obstruction from tongue fall.
10. Primary closure; **intermaxillary fixation or reconstruction plate** to preserve alignment.

**Extraoral approach** may be needed for difficult access; the procedure is as for marginal resection."""),
            ("Segmental Resection Including the Condyle (Disarticulation)", """(`OMS Reference` [p700-p701])

1. Combined **postramal (Hinds)** and **submandibular (Risdon)** incision at least **2 cm** below and parallel to the inferior and posterior borders.
2. Through skin, subcutaneous tissue and platysma; dissect deep to platysma along the investing fascia to the inferior border.
3. Divide the **pterygomasseteric sling** and periosteum; reflect masseter subperiosteally to expose coronoid, sigmoid notch and condylar neck.
4. Determine and dissect the anterior limit; avoid intraoral communication (in tooth-bearing areas an intraoral incision is unavoidable); complete the osteotomy.
5. Swing the specimen laterally and free its medial attachments subperiosteally.
6. Detach **temporalis** from the coronoid and **lateral pterygoid** from the condylar head; protect the maxillary artery.
7. Irrigate; smooth the proximal segment to prevent intraoral perforation.
8. **Reconstruction plate with condylar prosthesis** fixed to the stump with screws; close in layers after hemostasis."""),
            ("Segmental Resection Involving the Mandibular Midline", """(`OMS Reference` [p701-p702])

1. Incision at least **2 cm** below the inferior border: skin, subcutaneous tissue, undermine at platysma, cut it sharply, through the investing layer of deep cervical fascia to the periosteum.
2. Detach **digastric and mylohyoid** subperiosteally on both sides.
3. Locate **genioglossus and geniohyoid**, pass a suture around them and detach from the genial tubercles.
4. Expose the buccal surface; identify and protect the **mental nerves**.
5. In a dentulous jaw define the lateral extent by extraction and cut through the sockets.
6. Raise an intraoral mucoperiosteal flap to free the specimen.
7. **Before removing the specimen**, stabilize the segments with temporary intermaxillary fixation; contour the reconstruction plate before excision and fix it with screws immediately after. This prevents collapse of segments, allows jaw function until final reconstruction and prevents scar contraction.
8. Close oral mucosa with **horizontal mattress** sutures for a watertight seal.
9. Pull genioglossus and geniohyoid forward with the suture and secure to the plate; close the extraoral wound in layers."""),
        ],
        [("Three kinds of mandibular segmental resection", ["Feature", "Body segment (intraoral)", "With condyle", "Across midline"],
          [["Incision", "Intraoral, extended along anterior ramus", "Hinds plus Risdon", "Submandibular, 2 cm below border"],
           ["Key structure", "Inferior alveolar bundle", "Maxillary artery, lateral pterygoid", "Genioglossus, geniohyoid, mental nerves"],
           ["Stabilization", "IMF or reconstruction plate", "Plate with condylar prosthesis", "IMF, then pre-contoured plate"]])],
        "Segmental resection lines on the mandible: body segment, disarticulation and anterior (midline) resection with the reconstruction plate.",
        [
            ("Give two indications for segmental resection.", "Infiltrative or recurrent lesions; lesions near the borders with risk of pathologic fracture [p699]"),
            ("Name an advantage of the intraoral approach.", "No external scar [p700]"),
            ("What is the graft loss with immediate grafting by the oral route?", "30 percent [p700]"),
            ("Where is the inferior alveolar bundle ligated?", "Above the lingula [p700]"),
            ("Which needle passes the ligature?", "A curved aneurysmal needle [p700]"),
            ("How is tongue fall prevented?", "Genioglossus is secured forward to chin soft tissue or the reconstruction plate [p700]"),
            ("Which incisions are combined for disarticulation?", "Postramal (Hinds) and submandibular (Risdon) [p700]"),
            ("Which muscle is detached from the condylar head?", "Lateral pterygoid [p701]"),
            ("Why is the plate contoured before excision in midline resection?", "To stabilize segments, prevent collapse and scar contraction and allow function [p702]"),
            ("Which suture closes the oral mucosa watertight?", "Horizontal mattress suture [p702]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "cyst_ch38_maxillectomy",
        "Maxillectomy for Jaw Tumors: Weber-Fergusson Access, Bone Cuts, Obturator and Modifications",
        "11 min read",
        [
            "Access is by the classic Weber-Fergusson incision with temporary tarsorrhaphy; tattoo the vermilion with methylene blue for accurate closure (OMS Reference, p702).",
            "Bone cuts: palate near the midline, frontal process, below the infraorbital rim into the zygoma, and pterygoid plate separation with a pterygoid chisel (p703).",
            "Split thickness skin graft over the defect, impression compound and a prefabricated surgical obturator wired to the teeth (p703).",
            "Orbital floor is removed if the tumor reaches the sinus roof; exenteration if orbit or ethmoid is invaded; premaxilla spared for posterior tumors (p703-p704).",
            "Obturator removed after 15 days; antibiotics 5 to 7 days; long-term follow-up (p704).",
        ],
        "Retain the palatal mucosa wherever oncology allows: turning it over the medial bone cut gives a lined, comfortable margin for the obturator to sit on.",
        (
            ["Describe the surgical procedure of maxillectomy for a benign aggressive tumor and its postoperative care."],
            ["Weber-Fergusson incision.", "Modifications of maxillectomy.", "Role of the surgical obturator."],
            ["Which sutures protect the eye?", "When is orbital exenteration needed?", "When is the obturator removed?"],
        ),
        [
            ("Access: Weber-Fergusson Incision", """(`OMS Reference` [p702])

- Classic **Weber-Fergusson incision**.
- Eyelids closed temporarily with **tarsorrhaphy** sutures.
- Tattoo the **vermilion border** and other points on both sides with **methylene blue**, to be matched at closure.
- Typical incision splits the **midline of the upper lip**; better cosmesis by incising along the **philtral ridges** and offsetting at the vermilion border.
- Turns laterally at the base of the columella, around the alar base and along the side of the nose to within **2 mm of the medial canthus**.
- Intraorally: down through the gingival margin, joined to a horizontal incision at the depth of the labiobuccal vestibule back to the tuberosity; then medially across the posterior edge of the hard palate; turns **90 degrees** anteriorly several millimetres to the proximal side of the midline, if possible to cross the gingival margin once again."""),
            ("Flap, Bone Cuts and Removal", """(`OMS Reference` [p702-p703])

1. Carry the incision to bone, except beneath the lower eyelid where **orbicularis oculi is preserved**.
2. Reflect the cheek flap back to the tuberosity.
3. Extract the **central incisor** on the involved side; elevate gingival and palatal mucosa to the midline.
4. Deepen the nasal incision into the nasal cavity.
5. Divide the **palatal bone near the midline** with saw or bur.
6. Separate the basal bone from the **frontal process of maxilla** with an osteotome.
7. Retract orbicularis oculi superiorly and extend the cut across the maxilla just **below the infraorbital rim into the zygoma**.
8. If the posterior wall of the sinus is not invaded, separate it from the **pterygoid plates with a pterygoid chisel**.
9. Sever remaining attachments with a large curved scissors behind the maxilla and remove the specimen."""),
            ("Hemostasis, Lining and Obturator", """(`OMS Reference` [p703])

- Brisk bleeding is expected: control with **packing and electrocautery**; maxillary artery branches in the pterygomaxillary fissure may need **ligation**.
- While packed, inspect the specimen to confirm the whole tumor is out; trim sharp bony projections.
- Turn the retained **palatal mucosa flap** up to cover the medial bony margin.
- Suture a **split thickness skin graft** to the wound margins to cover the defect; hold it with a softened **impression compound** ball.
- Place the **prefabricated surgical obturator** to seal the defect and support packing; fix it to remaining teeth by interdental wiring.
- Turn back the cheek flap and close in layers."""),
            ("Modifications", """(`OMS Reference` [p703-p704])

| Extent of tumor | Modification |
|---|---|
| Up to the roof of the maxillary sinus without invading it | Include the **orbital floor** in the resection |
| Invades sinus roof, orbit or ethmoid sinuses | **Orbital exenteration** is mandatory |
| Confined to the posterior sinus | More conservative resection that **spares the premaxilla** |"""),
            ("Postoperative Management", """(`OMS Reference` [p704])

- Intensive care for the first one or two days: cardiovascular monitoring, fluid and electrolyte balance.
- Liquid diet; oral hygiene instructions.
- Prophylactic antibiotics for **5 to 7 days**.
- Surgical obturator removed after **15 days**; irrigate with warm saline and hydrogen peroxide; remove excess graft and debris.
- **Long-term follow-up** is necessary."""),
        ],
        [],
        "The Weber-Fergusson incision on the face with its lip, alar and infraorbital limbs.",
        [
            ("Which incision gives access for maxillectomy?", "Weber-Fergusson [p702]"),
            ("Why tarsorrhaphy?", "To close the eyelids temporarily and protect the eye [p702]"),
            ("What is used to tattoo the vermilion border?", "Methylene blue [p702]"),
            ("How close to the medial canthus does the incision go?", "Within 2 mm [p702]"),
            ("Which tooth is extracted?", "The central incisor on the involved side [p703]"),
            ("Which instrument separates the pterygoid plates?", "Pterygoid chisel [p703]"),
            ("What lines the defect?", "Split thickness skin graft [p703]"),
            ("When is orbital exenteration mandatory?", "When the tumor invades the sinus roof, orbit or ethmoid sinuses [p704]"),
            ("When is the obturator removed?", "After 15 days [p704]"),
            ("How long are antibiotics given?", "5 to 7 days [p704]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "cyst_ch38_reconstruction_after_resection",
        "Reconstruction after Jaw Resection: Need, Timing, Immediate and Delayed",
        "8 min read",
        [
            "Hemimandibulectomy causes deviation, altered movements and facial asymmetry (OMS Reference, p704).",
            "Need: movement and equilibrium, occlusal plane and floor of mouth and tongue position, mastication, esthetics and speech, social acceptance (p704).",
            "Immediate reconstruction: single stage, early function, minimal esthetic compromise; risk of recurrence in the graft and loss from infection (p704, p706).",
            "Third route for immediate work: extract involved teeth first, wait 6 to 8 weeks, then operate entirely extraorally (p706).",
            "Delayed reconstruction: hold the fragments with IMF or a reconstruction plate; usually wait 6 months for recurrence (p706-p707).",
        ],
        "The enemy of delayed reconstruction is scar and muscle pull: a plate or IMF placed at the first operation decides how easy the second one will be.",
        (
            ["Discuss reconstruction of the mandible after tumor resection: need, timing and methods."],
            ["Immediate versus delayed reconstruction.", "Need for reconstruction after resection."],
            ["How long is the usual waiting period before delayed reconstruction?", "Name one disadvantage of immediate grafting."],
        ),
        [
            ("Need for Reconstruction", """(`OMS Reference` [p704])

After resection with continuity defect there is facial disfigurement; after hemimandibulectomy, **deviation of the mandible, altered movements and facial asymmetry**.

- Restore movements and equilibrium of the mandible.
- Maintain the normal occlusal plane and the anatomical position of floor of mouth and tongue.
- Restore near normal feeding and mastication.
- Acceptable esthetics and function; establish speech.
- More favorable social acceptance."""),
            ("Immediate Reconstruction", """(`OMS Reference` [p704-p706])

| Advantages | Disadvantages |
|---|---|
| Single stage surgery | Possible recurrence in grafted bone |
| Early return of function | Loss of graft from infection |
| Minimal compromise of esthetics | |

**Three ways**

1. Surgical excision and grafting both by the **intraoral** approach.
2. Excision using **intraoral and extraoral** approaches: first obtain a watertight oral closure, then graft through the extraoral approach.
3. **Extract involved teeth first**, wait **6 to 8 weeks** for oral healing, then do the complete procedure by an **extraoral** approach to avoid oral communication of the graft."""),
            ("Delayed (Second Stage) Reconstruction", """(`OMS Reference` [p706-p707])

- Keep the residual mandibular fragments in their normal relationship with **intermaxillary fixation** or a **reconstruction plate**.
- This avoids **cicatricial and muscular deformation** and displacement of the segments, and aids secondary reconstruction.
- Usually a **6 months** waiting period is observed for recurrence."""),
        ],
        [("Immediate versus delayed reconstruction", ["Feature", "Immediate", "Delayed"],
          [["Stages", "Single", "Second stage"],
           ["Function", "Early return", "Later"],
           ["Risk", "Recurrence in graft, graft infection", "Scar and muscle displacement unless fragments are held"],
           ["Condition", "Soft tissue cover and clear margins", "Usually after 6 months without recurrence"]])],
        "A mandibular continuity defect bridged by a reconstruction plate with bone graft.",
        [
            ("What happens after hemimandibulectomy?", "Deviation of the mandible, altered movements and facial asymmetry [p704]"),
            ("Give two advantages of immediate reconstruction.", "Single stage, early return of function (also minimal esthetic compromise) [p704]"),
            ("Give two disadvantages.", "Possible recurrence in grafted bone and graft loss from infection [p706]"),
            ("How long to wait after extracting teeth before extraoral surgery?", "6 to 8 weeks [p706]"),
            ("How are fragments held for delayed reconstruction?", "Intermaxillary fixation or reconstruction plate [p706]"),
            ("What usual waiting period is observed for recurrence?", "6 months [p707]"),
        ],
    ),
]
