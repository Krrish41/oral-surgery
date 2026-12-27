# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 9, Cysts and Tumors
Chapter 38: Benign Tumors of the Jaw Bones (OMS Reference, PDF pages 692-752), part C

Essay topics in this file:
15. Ossifying fibroma, juvenile aggressive ossifying fibroma, osteoma and Gardner syndrome,
    osteoblastoma and osteochondroma
16. Fibro-osseous lesions and fibrous dysplasia
17. Cemento-osseous dysplasias
18. Giant cell lesions: cherubism and central giant cell granuloma
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cyst_ch37_a import _topic


CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 15
    _topic(
        "cyst_ch38_ossifying_fibroma",
        "Ossifying Fibroma and Juvenile Aggressive Ossifying Fibroma",
        "10 min read",
        [
            "Ossifying fibroma arises from undifferentiated cells of the periodontal ligament; third and fourth decades; females 5:1; mandibular premolar-molar (OMS Reference, p723).",
            "Well circumscribed; mostly radiolucent early, dense with a radiolucent rim when mature; downward bowing of the inferior border (p723).",
            "Focal osteoblasts on the bone deposits distinguish it from fibrous dysplasia (p723).",
            "Enucleation by intraoral approach; it separates easily; recurrence not seen (p723).",
            "Juvenile aggressive type: under 15, orbital, frontal and ethmoid bones, psammoma-like bodies, recurrence 30 to 58% (p724-p726).",
        ],
        "Ossifying fibroma shells out in one or a few pieces; fibrous dysplasia blends into bone. That operative feel matches the radiograph: sharp border against no border.",
        (
            ["Describe the ossifying fibroma: clinical, radiological, histological features and management."],
            ["Juvenile aggressive ossifying fibroma.", "Difference between ossifying fibroma and fibrous dysplasia."],
            ["Female to male ratio?", "From which cells does it arise?", "Does it recur?"],
        ),
        [
            ("Ossifying Fibroma: Origin and Clinical Features", """(`OMS Reference` [p723])

Also called **cemento-ossifying fibroma** or cementifying fibroma. Formerly considered an odontogenic tumor, now classified as an **osteogenic neoplasm**.

- **Origin:** undifferentiated cells of the periodontal ligament.
- **Age:** third and fourth decades. **Sex:** female to male **5:1**.
- **Site:** mandible most common (premolar-molar); maxilla posterior.
- Small lesions symptomless; larger ones painless, slow but persistent swelling with facial asymmetry; **no pain or paresthesia**; gradual expansion and thinning of buccal and lingual plates."""),
            ("Radiology, Histopathology and Management", """(`OMS Reference` [p723])

- **Radiograph:** well circumscribed with sharp border; most often unilocular radiolucency with varying radiopacity; mature lesion is dense radiopaque with thin regular radiolucent rim; displaces teeth, less often resorbs roots; large mandibular lesions show **downward bowing of the inferior cortex**.
- **Histology:** fibrous capsule or well demarcated; fibrous tissue with calcified bone, cementum or both; collagenous stroma with uniform spindled or stellate cells. Distinguished from fibrous dysplasia by **focal osteoblasts along the surface of bone deposits**. Calcifications: (1) trabeculae of osteoid and bone, (2) basophilic ovoid cementum-like bodies.
- **Management:** well demarcated, so separates easily in one or several large pieces; **intraoral enucleation** preferred; preserve teeth, nerve and bone; extensive lesions need resection and bone grafting. **Recurrence is not seen.**"""),
            ("Juvenile Aggressive Ossifying Fibroma", """(`OMS Reference` [p724-p726])

Uncommon, controversial lesion; also called juvenile active or aggressive psammomatoid ossifying fibroma. Distinguished by **younger age, different sites and aggressive behavior**.

- **Age:** mostly below **15 years**.
- **Site:** **orbital, frontal and ethmoid bones** most often; maxilla and paranasal sinuses more than mandible.
- **Signs:** some grow rapidly with cortical thinning and invasion; proptosis, exophthalmos, visual disturbances, nasal obstruction, facial asymmetry.
- **Radiograph:** destructive expansile lesion, often well demarcated, may erode surrounding bone; variable radiolucency and opacity.
- **Histology:** highly cellular spindled to stellate stroma with little collagen; small strands of immature cellular osteoid; laminated **ossicles or psammoma-like bodies** with osteoid rims.
- **Treatment and prognosis:** uncertain; recurrence **30 to 58%**; complete surgical excision mandatory: small accessible lesions by enucleation or peripheral osteotomy, large ones by **en bloc resection**."""),
        ],
        [("Conventional versus juvenile aggressive ossifying fibroma", ["Feature", "Conventional", "Juvenile aggressive"],
          [["Age", "Third and fourth decades", "Below 15 years"],
           ["Site", "Mandibular premolar-molar", "Orbit, frontal, ethmoid, maxilla"],
           ["Behaviour", "Slow, painless", "Rapid, invasive"],
           ["Recurrence", "Not seen", "30 to 58%"]])],
        "A well circumscribed mandibular ossifying fibroma bowing the lower border downward.",
        [
            ("From which cells does ossifying fibroma arise?", "Undifferentiated cells of the periodontal ligament [p723]"),
            ("Sex ratio?", "Female to male 5:1 [p723]"),
            ("Which mandibular sign is typical of a large lesion?", "Downward bowing of the inferior cortex [p723]"),
            ("What distinguishes it histologically from fibrous dysplasia?", "Focal osteoblasts along the surface of the bone deposits [p723]"),
            ("Preferred treatment?", "Enucleation by intraoral approach [p723]"),
            ("Age group of juvenile aggressive type?", "Below 15 years [p724]"),
            ("Its commonest bones?", "Orbital, frontal and ethmoid [p724]"),
            ("Recurrence of juvenile type?", "30 to 58 percent [p726]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 16
    _topic(
        "cyst_ch38_osteoma_osteoblastoma_osteochondroma",
        "Osteoma, Gardner Syndrome, Benign Osteoblastoma and Osteochondroma",
        "10 min read",
        [
            "Osteoma: mature compact or cancellous bone, only in the craniofacial skeleton (rarely elsewhere); periosteal or endosteal (OMS Reference, p726).",
            "Condylar osteoma shifts the occlusion with chin deviation to the unaffected side (p727).",
            "Gardner syndrome: autosomal dominant; colonic polyps, multiple osteomas, fibromas, odontomas, cysts; prophylactic colectomy (p728).",
            "Benign osteoblastoma: over 2 cm, young males under 25, osteoid with active osteoblasts and giant cells (p728).",
            "Osteochondroma: cartilage-capped exostosis, most common benign bone tumor of the body but rare in jaws; condyle involvement gives posterior open bite (p729).",
        ],
        "Multiple facial osteomas are not a dental curiosity: they can be the first visible sign of Gardner syndrome, so send the patient and family for colonic evaluation.",
        (
            ["Describe osteoma of the jaws and Gardner syndrome."],
            ["Gardner syndrome.", "Benign osteoblastoma.", "Osteochondroma of the condyle."],
            ["Types of osteoma?", "Inheritance of Gardner syndrome?", "Which occlusal change does condylar osteochondroma produce?"],
        ),
        [
            ("Osteoma", """(`OMS Reference` [p726-p727])

Benign tumors of **mature compact or cancellous bone**, found only in the craniofacial skeleton and rarely in other bones such as clavicles and long bones. Etiology unclear: some true neoplasms, others a response to trauma or infection.

- **Varieties:** (1) **peripheral or periosteal** osteoma: polypoid or sessile mass on the surface; (2) **endosteal** osteoma (enostosis): central in medullary bone.
- **Age:** young adults, 2nd to 5th decades; sex predilection not known.
- **Signs:** periosteal type a slow asymptomatic bony hard mass; maxilla or mandible, especially angle and lingual premolar-molar. **Condylar** osteoma: slowly progressive occlusal shift with chin deviation to the **unaffected** side. Large endosteal lesions enlarge the area; sinus lesions cause sinusitis, headache, eye problems.
- **Radiograph:** well circumscribed dense sclerotic radiopaque mass; periosteal type uniform sclerotic periphery with central trabecular pattern.
- **Histology:** (1) **compact:** dense lamellar bone with sparse marrow and haversian canals; (2) **cancellous:** lamellar trabeculae with fibrofatty marrow and fairly prominent osteoblastic activity.
- **Treatment:** conservative surgical excision; osteotome to separate a periosteal osteoma."""),
            ("Gardner Syndrome", """(`OMS Reference` [p728])

**Autosomal dominant**, variable expression.

- Multiple adenomatous polyps of colon and rectum.
- Multiple osteomas.
- Dermal and mesenteric fibrous tumors (fibroma); dermoid fibrous tumors of skin.
- Multiple odontomas; impacted permanent and supernumerary teeth.
- Epidermal and trichilemmal cysts.
- Some have hyperplastic changes of the **retinal pigmented epithelium**, which may precede colonic or osseous lesions.

Multiple facial osteomas are an **important early marker**; evaluate the patient and family. **Prophylactic colectomy** prevents malignant change of the polyps."""),
            ("Benign Osteoblastoma", """(`OMS Reference` [p728-p729])

First described as **giant osteoid osteoma** by Dahlin and Johnson (1954); present term **benign osteoblastoma** by Jaffe and Lichtenstein (1956).

- Uncommon in jaws; seen in long bones and vertebrae. **Size over 2 cm.**
- Vascular, osteoid and bone forming benign tumor with many actively proliferating **osteoblasts** and moderate multinucleated giant cells; a central bone tumor.
- Young patients **below 25**, definite male predilection.
- Swelling with or without expansion, weeks to years; teeth may be mobile; both jaws (mandible more), posterior.
- Was often misinterpreted as giant cell tumor.
- **Radiograph:** fairly well-defined mixed lesion; central opacity with thin radiolucent rim when more calcified; a **sun-ray** appearance may mislead to sarcoma.
- **Treatment:** complete surgical excision by intraoral approach; conservative curettage or local excision possible with follow-up for recurrence."""),
            ("Osteochondroma", """(`OMS Reference` [p729])

**Osteocartilagenous exostosis**; regarded as the most common benign bone tumor of the body (one third), but rare in jaws. Not a true neoplasm: thought developmental or hamartomatous; exophytic growth from the bone surface.

- **Jaw sites:** mandibular condyle, coronoid, symphysis, zygomatic arch, posterior maxilla.
- Asymptomatic bony hard swelling. **Condyle:** unilateral **posterior open bite**, chin deviation **away** from affected side, facial asymmetry or bowing of ramus.
- **Radiograph:** sessile or pedunculated lesion continuous with cortex and marrow; bony part trabecular; cartilaginous surface poorly mineralized.
- **Histology:** hyaline **cartilage cap** covered by thin perichondrium; deep endochondral ossification with woven bone.
- **Treatment:** complete conservative surgical excision; recurrence not reported.
- **Condylar case shown in the figures** `[p730]`: excision through an **Al Kayat and Bramley** incision, condylectomy, zygomatic arch access osteotomy, **temporalis myofascial flap** interpositioning and plate fixation of the arch."""),
        ],
        [("Three bone tumors", ["Feature", "Osteoma", "Osteoblastoma", "Osteochondroma"],
          [["Nature", "Mature bone", "Osteoid with active osteoblasts", "Cartilage capped exostosis"],
           ["Age", "2nd to 5th decade", "Below 25, males", "Not stated"],
           ["Radiograph", "Dense sclerotic mass", "Mixed, central opacity, may show sun-ray", "Continuous with cortex and marrow"]])],
        "Condylar osteochondroma: cartilage cap on a condylar exostosis with posterior open bite and chin deviation.",
        [
            ("What are the two varieties of osteoma?", "Peripheral (periosteal) and endosteal (enostosis) [p726]"),
            ("What happens with a condylar osteoma?", "Progressive occlusal shift with chin deviation to the unaffected side [p727]"),
            ("Inheritance of Gardner syndrome?", "Autosomal dominant [p728]"),
            ("Which lesion in Gardner syndrome turns malignant?", "The adenomatous polyps of colon and rectum [p728]"),
            ("What surgery is done prophylactically?", "Colectomy [p728]"),
            ("Old name of benign osteoblastoma?", "Giant osteoid osteoma [p728]"),
            ("Size criterion of osteoblastoma?", "Greater than 2 cm [p728]"),
            ("Which radiographic look can mimic sarcoma?", "Sun-ray appearance [p728]"),
            ("What caps an osteochondroma?", "Hyaline cartilage with a fibrous perichondrium [p729]"),
            ("Occlusal effect of condylar osteochondroma?", "Unilateral posterior open bite [p729]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 17
    _topic(
        "cyst_ch38_fibrous_dysplasia",
        "Fibro-osseous Lesions and Fibrous Dysplasia of the Jaws",
        "13 min read",
        [
            "Fibro-osseous lesion describes a process, not a diagnosis: normal bone replaced by fibrous tissue with newly formed mineralized bone (OMS Reference, p729).",
            "Fibrous dysplasia: self-limiting replacement of medullary bone by fibrous tissue with woven bone; monostotic 80 to 85% (p731).",
            "McCune-Albright: polyostotic disease, cafe au lait macules and endocrinopathy, chiefly precocious puberty in girls (p731-p733).",
            "Ground glass or orange peel radiograph with margins that blend into normal bone; serum calcium, phosphorus and alkaline phosphatase normal (p731-p732).",
            "Recontouring (surgical shave down) after active growth; regrowth 25 to 50%; radiotherapy contraindicated (p733-p734).",
        ],
        "You do not try to excise fibrous dysplasia; you wait for growth to settle and shave it to an acceptable contour, and you never irradiate it.",
        (
            ["Describe fibrous dysplasia of the jaws: types, clinical, radiological, histological features and management."],
            ["McCune-Albright syndrome.", "Monostotic fibrous dysplasia.", "Fibro-osseous lesions of the jaws."],
            ["What is the ground glass appearance?", "Chinese character trabeculae?", "Why is radiotherapy contraindicated?"],
        ),
        [
            ("Fibro-osseous Lesions", """(`OMS Reference` [p729-p730])

A diverse group characterized by replacement of normal bone by a **fibrous tissue matrix containing trabeculae of newly formed mineralized bone**. The term describes a process, not a specific diagnosis; it includes developmental (hamartomatous), reactive and dysplastic processes. Histology may be very similar, so the final diagnosis depends on **clinical, radiographic, operative and microscopic** features together.

**Common fibro-osseous lesions of the jaws:** fibrous dysplasia; cemento-osseous dysplasias (periapical, focal, florid)."""),
            ("Fibrous Dysplasia: History and Types", """(`OMS Reference` [p731])

First described by **von Recklinghausen (1891)**; term "fibrous dysplasia" by **Lichtenstein (1938)**. Pathogenesis not fully understood (trauma, endocrine disturbance; more recently a molecular basis).

> **Fibrous dysplasia:** "It is a self-limiting condition, in which normal medullary bone is gradually replaced by an abnormal fibrous connective tissue proliferation." (`OMS Reference` [p731])

The mesenchymal tissue contains variable osseous matrix arising by metaplasia, only **woven bone**.

| Type | Features |
|---|---|
| **Monostotic (solitary)** | 80 to 85%; one bone |
| **Polyostotic (multifocal)** | Several bones; uncommon |
| Jaffe type | Three fourths of the skeleton may be involved |
| Lichtenstein syndrome | Entire skeleton, with cutaneous melanotic pigmentation |
| Mazabraud syndrome (printed Mazabrand) | With soft tissue myxomas, usually intramuscular, next to the lesion |
| McCune-Albright syndrome | Polyostotic with endocrinopathy; more severe; commoner in females |

Skull and jaws are commonly involved in all forms. Three percent of polyostotic patients have multiple cafe au lait macules and autonomous hyperfunction of endocrine glands (precocious puberty).

**Etiology unknown:** non-neoplastic hamartomatous growth from altered mesenchymal cell activity or defective control of bone cells; focal bone expression of an endocrine disturbance (estrogen receptors in osteogenic cells); inherited basis."""),
            ("Monostotic Fibrous Dysplasia: Clinical Features", """(`OMS Reference` [p731])

- **Onset:** first or second decade; insidious, painless, slow.
- **Sex:** equal. **Site:** maxilla more than mandible; maxillary lesions extend to zygoma, sphenoid, sinus and orbital floor (**craniofacial fibrous dysplasia**); mandibular body.
- Unilateral slow enlargement with facial asymmetry, often the chief complaint.
- Fusiform, oval (low plateau), firm smooth swelling, mostly **buccal** cortical expansion; lingual rarely; may protrude at the inferior border. Growth usually **stops with skeletal growth**.
- Teeth firm but may be displaced; occlusal level may change. Aggressive forms: rapid growth, pain, nasal obstruction, exophthalmos."""),
            ("Radiology, Biochemistry and Histology", """(`OMS Reference` [p731-p732])

**Four radiographic pictures**

1. **Ground glass** or orange peel (mature): homogeneous opacity from numerous woven trabeculae.
2. Early: unilocular or multilocular radiolucencies.
3. Intermediate: radiolucency with patchy irregular opacities, like Paget's disease.
4. **Fingerprint** bone pattern with **superior displacement of the mandibular canal**.

- Maxilla: obliteration of the sinus, increased density of skull base, occipital, sphenoid, orbital roof and frontal bone.
- **Most important feature: poorly defined margins** that blend into normal bone.
- Serum calcium, phosphorus and alkaline phosphatase **normal**.
- **Histology:** proliferating fibroblasts in interlacing collagen; irregular or C-shaped trabeculae giving a **Chinese character** appearance; woven or lamellar; with maturation lamellar spicules with osteoblastic rimming.
- **Differential diagnosis:** ossifying fibroma, cementifying fibroma, Paget's disease, osteosarcoma.
- **Course:** slow growth for a decade or so, stabilization and slow return to normal; monitor occlusion during growth."""),
            ("Polyostotic Disease (McCune-Albright Syndrome)", """(`OMS Reference` [p732-p733])

- Skull and jaw involvement with facial asymmetry; both jaws with long bones.
- **Hockey stick** deformity of femur with leg length discrepancy.
- Well-defined, usually unilateral tan **cafe au lait** macules on trunk, thighs, oral mucosa, with **very irregular** margins (neurofibromatosis spots have smooth borders).
- **Sexual precocity**, mostly girls (breast development, pubic hair, menstrual bleeding in the first few years of life)."""),
            ("Management", """(`OMS Reference` [p733-p734])

Depends on extent, functional disability, danger to function, neurologic symptoms and esthetics. Separate monostotic from polyostotic disease; **bone scintigraphy** shows multiple sites. Treatment ranges from observation to radical resection.

- **Small lesions:** biopsy and follow-up.
- **Functional or esthetic problems:** transoral **osseous recontouring** with contouring round bur or osteotome (scalpel for softer lesions). Resection with bony reconstruction is often not advisable: borders are poorly defined, complete excision impossible and unnecessary in a nonneoplastic disorder.
- Recontour after active growth, in the stable phase: the **surgical shave down procedure**, reducing to an acceptable contour without attempting total removal.
- **25 to 50%** show regrowth.
- **Radiation therapy is contraindicated** (risk of bone sarcoma)."""),
        ],
        [("Ossifying fibroma versus fibrous dysplasia", ["Feature", "Ossifying fibroma", "Fibrous dysplasia"],
          [["Border", "Sharp, well circumscribed", "Poorly defined, blends with bone"],
           ["Histology", "Osteoblasts on bone deposits", "Woven C-shaped trabeculae (Chinese characters)"],
           ["Surgery", "Enucleates easily", "Recontouring only"]])],
        "Maxillary fibrous dysplasia with ground glass bone blending into normal bone, and C-shaped trabeculae in the inset.",
        [
            ("Is fibro-osseous lesion a diagnosis?", "No, it describes a process [p729]"),
            ("Who introduced the term fibrous dysplasia?", "Lichtenstein, 1938 [p731]"),
            ("Which form is commonest?", "Monostotic, 80 to 85 percent [p731]"),
            ("Components of McCune-Albright syndrome?", "Polyostotic fibrous dysplasia, cafe au lait macules and endocrinopathy [p731]"),
            ("Which jaw is more affected in monostotic disease?", "Maxilla [p731]"),
            ("Typical radiographic look of mature lesion?", "Ground glass or orange peel [p731]"),
            ("Margins on radiograph?", "Poorly defined [p732]"),
            ("Serum chemistry?", "Calcium, phosphorus and alkaline phosphatase normal [p732]"),
            ("Histological appearance of trabeculae?", "C-shaped, Chinese character pattern [p732]"),
            ("Name the femoral deformity.", "Hockey stick deformity [p732]"),
            ("Regrowth after recontouring?", "25 to 50 percent [p734]"),
            ("Why no radiotherapy?", "Risk of bone sarcoma [p734]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 18
    _topic(
        "cyst_ch38_cemento_osseous_dysplasias",
        "Cemento-osseous Dysplasias: Periapical, Focal and Florid",
        "9 min read",
        [
            "Commonest fibro-osseous lesions of tooth-bearing jaws; periapical, focal and florid are variants of one process (OMS Reference, p734).",
            "Periapical: lower anterior and premolar apices, vital teeth, postmenopausal black women 30 to 50; three stages; no treatment (p734-p735).",
            "Focal: white females 40 to 50, posterior mandible; cannot be separated from bone, unlike ossifying fibroma (p734).",
            "Florid: adult black women, bilateral symmetric, cotton wool; osteomyelitis follows extraction or biopsy (p734, p736).",
            "Florid disease needs no treatment; avoid trauma, extraction and biopsy (p736).",
        ],
        "Test the pulps first: a ring of radiolucency or opacity at the apices of vital lower incisors needs no root canal treatment and no surgery.",
        (
            ["Describe the cemento-osseous dysplasias of the jaws."],
            ["Stages of periapical cemental dysplasia.", "Florid cemento-osseous dysplasia.", "Focal cemento-osseous dysplasia."],
            ["How is periapical cemental dysplasia told from a radicular cyst?", "Which lesion is called familial gigantiform cementoma?"],
        ),
        [
            ("General Features", """(`OMS Reference` [p734])

Most common fibro-osseous lesions of the tooth-bearing areas. Cause not precisely known; possibly disordered metabolism of cells producing bone and cementum matrix. Microscopically fibrous tissue, bone and cementum-like calcification. On clinical and radiological grounds: (1) **periapical**, (2) **focal**, (3) **florid**: variants of the same process."""),
            ("Periapical Cemento-osseous Dysplasia (Table 38.6)", """(`OMS Reference` [p734-p735])

Also called periapical cemental dysplasia or periapical cementoma.

| Feature | Description (all stages) |
|---|---|
| Location | Lower anterior and premolar regions; periapical bone at the apices; often found on routine films |
| Patient | Mainly postmenopausal females, 30 to 50 years; common in black females |
| Teeth | Multiple teeth may be involved; **vital noninflamed pulps** |
| Course | Asymptomatic, self-limiting |

| Stage | Radiographic features |
|---|---|
| **I Osteolytic (radiolucent)** | Multiple round to ovoid radiolucencies within 2 cm at apices of vital teeth, **no sclerotic border**; hard to tell from periapical granuloma |
| **II Mixed** | Cyst-like radiolucency with internal calcific opacities; patchy mottled |
| **III Radiopaque** | Well-defined circular radiopacity with thin radiolucent band |

- Told from **hypercementosis** by the periodontal ligament space, which is present in periapical cemental dysplasia.
- With multiple radiolucencies, told from a **radicular cyst** by lack of widening of the periodontal ligament space.
- **Treatment:** none after diagnosis; carry out vitality testing."""),
            ("Focal Cemento-osseous Dysplasia", """(`OMS Reference` [p734])

- More in **white females**, **40 to 50** years; posterior mandible.
- Thought to fall between periapical and florid forms; commoner than the other fibro-osseous diseases.
- Asymptomatic, found on routine radiographs; from well-defined radiolucency to dense opacity.
- Often next to roots of vital teeth, or in edentulous areas; some associated with idiopathic (traumatic) bone cysts.
- Differs from **ossifying fibroma**, which separates cleanly in one or many fragments; focal dysplasia cannot be separated easily and is removed by **curettage**.
- Needs no treatment after biopsy."""),
            ("Florid Cemento-osseous Dysplasia", """(`OMS Reference` [p734, p736])

Also called **gigantiform cementoma**; a rare familial form is familial gigantiform cementoma (WHO 1992 used it as a synonym).

- Striking predilection for **adult black women**; hereditary; only in jaws.
- **Bilateral, often symmetric**, sometimes all four posterior quadrants; mandible more than maxilla.
- Found on routine films; asymptomatic or dull pain with alveolar sinus (fistula); dentulous and edentulous areas.
- **Radiograph:** mottled mixed lesions, **cotton wool** like Paget's disease, but limited to jaws; mild bilateral expansion.
- **Osteomyelitis** may follow extraction, biopsy or ill-fitting denture trauma, with pain, swelling, pus and sequestra.
- **Histology** as periapical; reactive, from periodontal ligament cells, infiltrative with indistinct margins.
- **Treatment:** none; **avoid trauma, extraction and biopsy**. Once complicated by osteomyelitis: debridement, sequestrectomy, wound care, antibiotics.
- Familial gigantiform cementoma may grow rapidly with deformity; shave down may fail because the tissue regrows."""),
        ],
        [("The three cemento-osseous dysplasias", ["Feature", "Periapical", "Focal", "Florid"],
          [["Patient", "Black postmenopausal women", "White women 40 to 50", "Adult black women"],
           ["Site", "Lower anterior apices", "Posterior mandible", "Bilateral, several quadrants"],
           ["Treatment", "None", "None after biopsy", "None; avoid trauma"]])],
        "The three stages of periapical cemento-osseous dysplasia at lower incisor apices: radiolucent, mixed, radiopaque with halo.",
        [
            ("Name the three cemento-osseous dysplasias.", "Periapical, focal and florid [p734]"),
            ("Where does periapical dysplasia occur?", "Apices of lower anterior and premolar teeth [p735]"),
            ("Are the pulps vital?", "Yes, vital and noninflamed [p735]"),
            ("Describe stage I.", "Round to ovoid radiolucencies within 2 cm with no sclerotic border [p735]"),
            ("Describe stage III.", "Circular radiopacity with a thin radiolucent band [p735]"),
            ("Treatment of periapical dysplasia?", "None; check vitality [p734]"),
            ("Who gets focal dysplasia?", "Mostly white females aged 40 to 50 [p734]"),
            ("Another name for florid dysplasia?", "Gigantiform cementoma [p734]"),
            ("Radiographic appearance of florid dysplasia?", "Cotton wool, mottled mixed, bilateral [p734]"),
            ("What should be avoided in florid dysplasia?", "Trauma, extractions and biopsy [p736]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 19
    _topic(
        "cyst_ch38_cherubism_giant_cell_granuloma",
        "Giant Cell Lesions of the Jaws: Cherubism and Central Giant Cell Granuloma",
        "13 min read",
        [
            "Cherubism: autosomal dominant, non-neoplastic, male to female 2:1, mandibular angle and rami, usual age 2 to 7 (OMS Reference, p736).",
            "Fordyce grades I to IV: posterior mandible; plus tuberosities; extensive with upturned eyes; condyle and coronoid involvement (p736).",
            "Progresses to about age 7, plateaus, regresses from puberty; treat by curettage and contouring when needed (p737-p738).",
            "Central giant cell granuloma: children and young adults, females 2:1, mandible 72%, anterior jaws; nonaggressive and aggressive types (p738).",
            "Exclude brown tumor of hyperparathyroidism with serum calcium, phosphate and PTH; recurrence 10 to 50% or more (p738-p739).",
        ],
        "Before calling any giant cell lesion a granuloma, send calcium, phosphate and parathyroid hormone: histology cannot separate it from a brown tumor.",
        (
            ["Describe cherubism.", "Describe the central giant cell granuloma and its management."],
            ["Grades of cherubism.", "Radiographic features of cherubism.", "Aggressive versus nonaggressive giant cell lesions."],
            ["Who coined cherubism?", "Differential diagnosis of CGCG by blood tests?", "When does cherubism regress?"],
        ),
        [
            ("Giant Cell Lesions", """(`OMS Reference` [p736])

Several jaw conditions show multinucleated giant cells. The benign intraosseous group includes:

- **Cherubism:** a rare inherited condition with replacement of normal bone by fibrovascular tissue containing multinucleated giant cells.

> **Central giant cell granuloma (WHO):** "an intraosseous lesion" consisting of cellular fibrous tissue that contains multiple foci of hemorrhage, aggregations of multinucleated giant cells, and trabeculae of woven bone (Pindborg 1991). (`OMS Reference` [p736])"""),
            ("Cherubism: History, Genetics and Clinical Features", """(`OMS Reference` [p736])

**Jones (1933)** reported three Jewish siblings and coined **cherubism** from the upturned "looking towards heaven" eyes and chubby face (Renaissance cherubs).

- **Autosomal dominant**, non-neoplastic; three or more generations; some spontaneous mutations.
- From as early as **1 year**; milder cases at 7 to 12; most **2 to 7 years**.
- Male to female **2:1**.
- **Site:** mandibular angle and ascending rami; mandible may be first and only bone; maxilla in severe cases.

**Grades (Fordyce, 1976)**

| Grade | Involvement |
|---|---|
| I | Mild bilateral symmetrical posterior mandibular expansion ("chubby") |
| II | Mandible plus both maxillary tuberosities |
| III | Extensive posterior and anterior mandible and maxilla; skin stretched exposing sclerae (eyes upturned to heaven) |
| IV | Extreme cases with coronoid and condylar processes also involved (normally spared) |

- Bilateral painless slow expansion; firm nontender bone; wide alveolar bone; teeth displaced, unerupted, malformed or absent; palatal vault reduced or obliterated.
- Extreme cases: grotesque appearance with problems of speech, respiration, swallowing, jaw motion, mastication; sinus obliteration; visual disturbance from globe displacement.
- **Regional lymphadenopathy** is common."""),
            ("Cherubism: Radiology, Behavior and Treatment", """(`OMS Reference` [p737-p738])

**Radiograph (virtually diagnostic):** bilateral multiloculated expansile radiolucencies, cortical expansion and thinning; coronoid may be involved with flattening of the sigmoid notch; condyles usually spared; teeth displaced, unerupted, floating in cyst-like spaces; cortical perforations common. **CT:** bone replaced by soft tissue density, buccal and lingual cortical disruption and superomedial extension.

**Behavior:** manifests at 2 to 4 years, progresses to **7**, then plateaus; earlier onset is more aggressive; static at puberty, **involutes** in late teens (maxilla before mandible); face may be almost normal by the 4th to 5th decade.

**Treatment:** hard to standardize; based on progression, extent and emotional status. Aggressive lesions with functional and psychological problems: prompt surgery by **local curettage**, defects may be packed with allogenic bone powder. Others observed. Persisting problems in adults: conservative curettage to debulking with recontouring."""),
            ("Central Giant Cell Granuloma: Clinical Features", """(`OMS Reference` [p738])

Also called giant cell lesion or tumor; termed central giant cell granuloma by **Waldron and Shafer (1966)**.

- Relatively uncommon; **children, teens, young adults**; females 2:1.
- **Mandible 72%**, maxilla 28%; anterior regions; may be multiple in both jaws.
- From slow asymptomatic swelling without perforation or root resorption to rapidly expanding, painful lesions with root resorption and high recurrence: divided into **nonaggressive** and **aggressive**."""),
            ("Central Giant Cell Granuloma: Radiology, Histology and Treatment", """(`OMS Reference` [p738-p739])

- **Radiograph:** from incidental findings to large destructive multilocular radiolucencies; **outpocketing** growth with irregular cortical resorption; septate multilocularity, ill-defined border; honey comb or soap bubble; buccal and lingual expansion, occasional perforation.
- **Histology:** spindled fibroblasts in collagenous stroma with many small vascular channels; multinucleated giant cells, small irregular with **5 to 10** nuclei or large rounded with **more than 20**, clustered round vessels. Aggressive lesions have denser, more nucleated giant cells and less fibrovascular tissue.
- **Treatment:** **aggressive curettage** then removal of peripheral bony margins (low recurrence, good prognosis); aggressive lesions need resection.
- Histology resembles the **brown tumor of hyperparathyroidism**: check serum **calcium, phosphate and parathyroid hormone**.
- **Recurrence 10 to 50% or greater**; long-term follow-up."""),
        ],
        [("Cherubism versus central giant cell granuloma", ["Feature", "Cherubism", "Central giant cell granuloma"],
          [["Nature", "Inherited, autosomal dominant", "Non-familial lesion"],
           ["Distribution", "Bilateral, angle and rami", "Usually one area, anterior jaws"],
           ["Sex", "Males 2:1", "Females 2:1"],
           ["Course", "Involutes after puberty", "Recurs 10 to 50% or more"]])],
        "Bilateral multilocular cherubism of the mandibular angles with floating molars and spared condyles.",
        [
            ("Who coined the term cherubism?", "Jones, 1933 [p736]"),
            ("Inheritance?", "Autosomal dominant [p736]"),
            ("Sex ratio of cherubism?", "Male to female 2:1 [p736]"),
            ("Describe grade II.", "Mandibular involvement plus both maxillary tuberosities [p736]"),
            ("Which parts are usually spared?", "Coronoid and condylar processes, except grade IV [p736]"),
            ("When does it stop progressing?", "Around 7 years, then static and involuting after puberty [p737]"),
            ("Treatment of aggressive cherubism?", "Local curettage, with allogenic bone powder if needed [p737]"),
            ("Who named central giant cell granuloma?", "Waldron and Shafer, 1966 [p738]"),
            ("Which jaw and region?", "Mandible 72 percent, anterior region [p738]"),
            ("How many nuclei in the giant cells?", "5 to 10 in small cells, over 20 in large cells [p738]"),
            ("Which investigations exclude brown tumor?", "Serum calcium, phosphate and parathyroid hormone [p739]"),
            ("Recommended treatment?", "Aggressive curettage with removal of peripheral bone margins [p738]"),
        ],
    ),
]
