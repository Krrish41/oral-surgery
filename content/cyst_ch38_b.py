# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 9, Cysts and Tumors
Chapter 38: Benign Tumors of the Jaw Bones (OMS Reference, PDF pages 692-752), part B

Essay topics in this file:
8.  Ameloblastoma: origin, clinical and radiological features
9.  Ameloblastoma: histopathology and variants
10. Ameloblastoma: management and behavior
11. CEOT, squamous and clear cell odontogenic tumors
12. Ameloblastic fibroma, fibro-odontoma, fibrodentinoma and AOT
13. Odontoma
14. Odontogenic fibroma, myxoma and cementoblastoma
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cyst_ch37_a import _topic


CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "cyst_ch38_ameloblastoma_clinical_radiology",
        "Ameloblastoma: Definition, Origin, Classification, Clinical and Radiological Features",
        "13 min read",
        [
            "Robinson: usually unicentric, nonfunctional, intermittent in growth, anatomically benign and clinically persistent (OMS Reference, p707).",
            "About 1% of oral tumors and 18% of odontogenic tumors; average age 36; no sex predilection; mandible to maxilla 5:1; molar-ramus 60% (p707-p708).",
            "Central 99% (multicystic/solid 86%, unicystic 13%), peripheral 1% (p707).",
            "Slow, painless, hard, non-tender ovoid swelling; egg-shell crackling later; not encapsulated, so it invades rather than pushes (p707-p708).",
            "Radiology: multilocular soap bubble or honeycomb radiolucency, root resorption 30%, buccolingual expansion 80%; suggestive, not pathognomonic (p708).",
        ],
        "A cyst pushes the tissues aside, an ameloblastoma replaces them: that single behavioural difference is why its margin is taken in normal-looking bone.",
        (
            ["Define ameloblastoma. Discuss its origin, clinical features, radiological features, histopathology and management."],
            ["Pathogenesis of ameloblastoma.", "Radiological features of ameloblastoma.", "Classification of ameloblastoma."],
            ["Who coined the term ameloblastoma?", "Commonest site?", "Differential diagnosis of a multilocular radiolucency?"],
        ),
        [
            ("History and Definitions", """(`OMS Reference` [p707])

One of the most significant tumors, with a long history of recognition and controversy.

| Year | Contributor | Contribution |
|---|---|---|
| 1827 | Cuzack | First recognized |
| 1879 | Falksson | Described it as follicular cystoid tumor |
| 1885 | Malassez | Used the term "Adamantinoma" |
| 1934 | Ivy and Churchill | Coined "ameloblastoma" |

> **Ameloblastoma (Robinson):** "usually unicentric, nonfunctional, intermittent in growth, anatomically benign and clinically persistent." (`OMS Reference` [p707])

> **Ameloblastoma (WHO):** "it is a true neoplasm of enamel organ type tissue, which does not undergo differentiation to a point of enamel formation." (`OMS Reference` [p707])

> **Ameloblastoma (WHO, 1992):** "a benign, but locally invasive epithelial odontogenic neoplasm, with strong tendency to recur." (`OMS Reference` [p707])"""),
            ("Pathogenesis (Origin)", """(`OMS Reference` [p707])

According to Thoma and Williams, the tumor may be derived from:

- **Late developmental sources:** cell rests of the enamel organ, remnants of dental lamina, epithelial cell rests of Malassez, remnants of Hertwig's sheath, follicular sacs.
- **Early embryonic sources:** disturbances of the developing enamel organ, dental lamina, tooth buds.
- **Basal cells** of the surface epithelium of the oral mucosa.
- **Secondary developmental sources:** epithelium of odontogenic cysts (particularly primordial, lateral periodontal, dentigerous) and odontomas.
- **Heterotropic epithelium** elsewhere in the body, especially the pituitary gland."""),
            ("Incidence, Age, Site and Classification", """(`OMS Reference` [p707-p708])

- **Incidence:** about **1%** of all oral tumors, **18%** of all odontogenic tumors.
- **Age:** first to seventh decade; overall average **36 years**.
- **Sex:** equal.
- **Site:** either jaw; mandible to maxilla **5:1**; posterior maxilla and posterior molar-ramus of mandible (**60%**). In blacks more often in the anterior maxilla.

| Jaw | Anterior | Premolar | Molar / posterior |
|---|---|---|---|
| Maxilla | 6% | 1% | 6% |
| Mandible | 10% | 11% | 66% |

**Classification**

- **Central or intraosseous: 99%** (multicystic/solid **86%**, unicystic **13%**).
- **Peripheral or extraosseous:** in gingiva and alveolar mucosa, **1%**.

**Types of central ameloblastoma**

- **Simple solid or multicystic** with histological variants: follicular, plexiform.
- **Unicystic** with variants: (1) **luminal**, the epithelial lining changes to ameloblastic epithelium, confined to the luminal surface; (2) **intraluminal**, nodules of ameloblastoma proliferate and project into the cystic lining; (3) **mural**, the fibrous wall is infiltrated by ameloblastic masses."""),
            ("Clinical Features", """(`OMS Reference` [p707-p708])

Typically asymptomatic and seldom diagnosed early; found when it causes swelling, disturbed eruption or occlusion, or on a radiograph.

- Slow growing, **painless, hard, nontender, ovoid** swelling, often large because it causes little discomfort.
- Mobile teeth, exfoliation, ill-fitting dentures, malocclusion, ulcerations, nasal obstruction, inability to occlude.
- Later nerve involvement: sensory change of the lower lip. Pain if secondarily infected.
- Large persistent lesion: **fluctuation and egg-shell crackling**.

**Without treatment:** surrounding bone thins (fluctuation, egg-shell crackling). Being **not encapsulated**, it invades neighbouring tissue by **replacing** rather than pushing. Invasion of the medullary space is first; with bone erosion it escapes into periosteum, mucosa and muscles, with facial asymmetry. **Root resorption occurs without osteoclastic activity.** It may compress vital structures, obstruct the airway, impair swallowing, erode major arteries or invade the middle cranial fossa.

**Size:** from **1 cm** up to disfiguring tumors of **16 cm**. In the maxilla it can involve sinus and nasal cavity, causing nasal obstruction and even proptosis; spread is more extensive because of cancellous bone (ethmoid sinuses, skull base)."""),
            ("Spread and Malignant Change", """(`OMS Reference` [p708])

Benign and locally invasive, but in rare or late cases spreads to distant sites. Factors: **duration, extensive local spread, multiple operations or radiotherapy, proximity to anatomical passage**.

- Transformation into a malignant form (**2 to 4%**) metastasizing to **lung and long bones**.
- Lungs are the commonest site, considered to be from **aspiration** of tumor cells during extensive manipulation; metastasis before any surgery indicates hematogenous spread.
- Other sites: regional lymph nodes, liver, spleen, kidney, long bones, skull, cranium, lumbar vertebrae, ilium."""),
            ("Radiographic Findings and Differential Diagnosis", """(`OMS Reference` [p708])

- Unilocular (monocystic) or multilocular (multicystic) radiolucency in several forms.
- **86%** multilocular with sharp borders; **13%** unicystic; 1% peripheral. Edge may be distinct or indistinct.
- Compartmentalized by bony septa: **honey comb or soap bubble** appearance (resembles fibromyxoma, giant cell lesions).
- May contain unerupted deciduous or permanent teeth and mimic a **dentigerous cyst**.
- In dentulous areas: **root resorption (30%)** and tooth displacement.
- **Buccolingual cortical expansion (80%)**, stronger tendency than a cyst.
- Neurovascular bundle often displaced to the inferior border.
- Maxillary lesions opacify the maxillary sinus.
- **Suggestive, not pathognomonic**; CT with 3D reconstruction shows the exact extent.
- The **desmoplastic** variant, most often in the anterior maxilla or mandible, looks relatively **radiopaque** because of dense connective tissue.

**Differential diagnosis (multilocular):** dentigerous cyst, OKC, cherubism, giant cell granuloma, odontogenic myxoma, aneurysmal bone cyst."""),
        ],
        [("Ameloblastoma versus a jaw cyst", ["Feature", "Ameloblastoma", "Cyst"],
          [["Effect on tissue", "Invades and replaces", "Pushes aside"],
           ["Capsule", "Not encapsulated", "Has a wall"],
           ["Cortical expansion", "Buccolingual in 80%, stronger tendency", "Weaker tendency"]])],
        "A multilocular soap bubble radiolucency at the mandibular angle with resorbed roots.",
        [
            ("Who first recognized ameloblastoma?", "Cuzack, 1827 [p707]"),
            ("Who used the term adamantinoma?", "Malassez, 1885 [p707]"),
            ("Who coined ameloblastoma?", "Ivy and Churchill, 1934 [p707]"),
            ("Quote Robinson's description.", "Usually unicentric, nonfunctional, intermittent in growth, anatomically benign and clinically persistent [p707]"),
            ("What share of odontogenic tumors is it?", "18 percent [p707]"),
            ("Mandible to maxilla ratio?", "5:1 [p708]"),
            ("What proportion is central?", "99 percent [p707]"),
            ("Name the three unicystic variants.", "Luminal, intraluminal and mural [p707]"),
            ("Which radiographic appearance is typical?", "Multilocular honeycomb or soap bubble radiolucency [p708]"),
            ("What percentage show root resorption and cortical expansion?", "30 percent and 80 percent [p708]"),
            ("What is the rate of malignant transformation?", "2 to 4 percent, spreading to lung and long bones [p708]"),
            ("Which variant appears radiopaque?", "Desmoplastic ameloblastoma [p708]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "cyst_ch38_ameloblastoma_histology_variants",
        "Ameloblastoma: Histopathology and Variants",
        "9 min read",
        [
            "Nests, strands and cords of ameloblastic epithelium in scanty fibrous stroma, with outer nuclei polarized away from the basement membrane (OMS Reference, p708).",
            "Two main patterns: follicular (more common, cysts common) and plexiform (strands like dental lamina); both may coexist (p708).",
            "Follicular variants: acanthomatous (squamous metaplasia, keratin pearls), basal cell, granular cell (more aggressive, recurs and may metastasize) (p709-p710).",
            "Desmoplastic: dense collagen stroma, high recurrence; mural (unicystic) in children and young adults; peripheral in gingiva (p710-p711).",
            "Malignant ameloblastoma: metastasis looks like the primary; ameloblastic carcinoma: obvious histological malignant change (p711).",
        ],
        "Name the two patterns first, then the variants: examiners usually follow with which one behaves worst, and the answer in this book is the granular cell type.",
        (
            ["Describe the histopathology of ameloblastoma and its variants."],
            ["Follicular and plexiform patterns.", "Malignant ameloblastoma and ameloblastic carcinoma.", "Peripheral ameloblastoma."],
            ["What is polarization of nuclei?", "Which variant is most aggressive?", "What is mural growth?"],
        ),
        [
            ("Basic Histology and the Two Patterns", """(`OMS Reference` [p708-p709])

Composed of **nests, strands and cords of ameloblastic epithelium** separated by relatively small amounts of fibrous stroma. Characteristic: the outer epithelial cell nuclei are positioned (**polarized**) away from the basement membrane.

| Pattern | Description |
|---|---|
| **Follicular** (resembles tooth follicle) | Small to large odontogenic epithelial nests (follicles) and variously shaped ameloblastomatous islands; the more common pattern; cyst formation common |
| **Plexiform** | Interlacing strands of narrow or wide trabeculae resembling dental lamina |

Both may be seen in the same tumor. Both have a **columnar or cuboidal outer layer** bordering the stroma and enclosing the inner cells."""),
            ("Variants of Follicular Ameloblastoma", """(`OMS Reference` [p709-p710])

1. **Acanthomatous:** stellate reticulum compressed into a squamoid mass with **squamous metaplasia**; sometimes keratin or epithelial pearls in the islands; usually follicular or peripheral ameloblastoma.
2. **Basal cell:** resembles basal cell carcinoma of skin; inner and outer follicular cells may look basal throughout.
3. **Granular cell:** stellate reticulum-like cells become cells with coarse granular eosinophilic cytoplasm; **more aggressive**, high chance of recurrence and metastasis."""),
            ("Other Subtypes: Desmoplastic, Mural and Peripheral", """(`OMS Reference` [p710-p711])

4. **Desmoplastic:** variant of the connective tissue stroma in solid ameloblastoma; small islands and cords in densely collagenized stroma; some calcification or hyalinization; marked desmoplasia; **high recurrence**.
5. **Mural** (another name for the unicystic lesion) in **children and young adults:** ameloblastic epithelium lines the luminal surface and may proliferate into the cyst (mural growth); budding aggregates of basal or follicular cells or plexiform strands extend into the cystic wall; microcysts and macrocysts enlarge the lumen or wall by resorbing bone.
6. **Peripheral:** from residual or displaced odontogenic tissue in gingiva or mucosa over the alveolar process. A smooth sessile lesion entirely within connective tissue, or a papillomatous type infiltrating the surface epithelium. **Not encapsulated** like the intrabony type but circumscribed by stromal connective tissue, through which it can infiltrate mucosa, penetrate periosteum and invade bone."""),
            ("Malignant Subtypes", """(`OMS Reference` [p711])

| Term | Definition |
|---|---|
| **Malignant ameloblastoma** | The metastatic tumor resembles the primary with no histological transformation |
| **Ameloblastic carcinoma** | Obvious histological malignant transformation of the epithelial component; metastasis resembles a less well differentiated carcinoma, usually epidermoid |

These are rare, aggressive variants with metastasis and poor prognosis, at times inoperable."""),
        ],
        [("Follicular versus plexiform ameloblastoma", ["Feature", "Follicular", "Plexiform"],
          [["Arrangement", "Separate nests and islands", "Interlacing strands"],
           ["Resembles", "Tooth follicle", "Dental lamina"],
           ["Frequency and change", "More common; cyst formation common", "May coexist with follicular"]]),
         ("Malignant ameloblastoma versus ameloblastic carcinoma", ["Feature", "Malignant ameloblastoma", "Ameloblastic carcinoma"],
          [["Histology", "No transformation", "Obvious malignant transformation"],
           ["Metastasis", "Resembles the primary", "Resembles a less differentiated (epidermoid) carcinoma"]])],
        "A follicle of ameloblastoma with tall polarized outer cells and central stellate reticulum, beside plexiform strands.",
        [
            ("Characteristic histological feature of ameloblastoma?", "Outer cell nuclei polarized away from the basement membrane [p708]"),
            ("Name the two main patterns.", "Follicular and plexiform [p708]"),
            ("Which pattern is more common?", "Follicular [p708]"),
            ("What happens in the acanthomatous type?", "Squamous metaplasia of the stellate reticulum, sometimes with keratin pearls [p709]"),
            ("Which variant resembles basal cell carcinoma?", "Basal cell type [p709]"),
            ("Which variant is most aggressive?", "Granular cell type [p710]"),
            ("Describe the desmoplastic type.", "Small islands and cords in densely collagenized stroma with high recurrence [p710]"),
            ("Who gets mural ameloblastoma?", "Children and young adults [p710]"),
            ("Where does peripheral ameloblastoma arise?", "Gingiva or mucosa over the alveolar process [p710]"),
            ("What is ameloblastic carcinoma?", "Ameloblastoma with obvious histological malignant transformation of the epithelium [p711]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "cyst_ch38_ameloblastoma_management",
        "Ameloblastoma: Management, Margins, Maxillary Guidelines and Recurrence",
        "10 min read",
        [
            "Curettage is never a treatment: recurrence 55 to 100% for intraosseous multicystic and 18 to 25% for unicystic lesions (OMS Reference, p711).",
            "Safe margin of uninvolved bone is about 2 cm for solid and multicystic lesions (p711).",
            "Solid/multicystic: en bloc or marginal resection, or segmental resection with continuity defect; include periosteum if cortex is perforated (p711).",
            "Under 1 cm of retained inferior border is not practical; support a thin border with a reconstruction plate (p711).",
            "Maxilla by extent: partial, total, total with exenteration, or skull base resection; multicystic recurrence up to 50% in 5 years (p712).",
        ],
        "When margins are uncertain, do not bury a graft under them: hold the space with a plate and reconstruct after at least six recurrence-free months.",
        (
            ["Discuss the management of ameloblastoma of the mandible and maxilla."],
            ["Why is curettage contraindicated in ameloblastoma?", "Guidelines for maxillary ameloblastoma."],
            ["Safe margin?", "Recurrence after curettage?", "When is immediate reconstruction allowed?"],
        ),
        [
            ("Principles of Management", """(`OMS Reference` [p711])

Successful treatment gives an acceptable prognosis with minimal disfigurement and depends on behavior and potential of the tumor, growth pattern, duration, site, extent and size, histology, age and general health.

- **Complete eradication** of the lesion.
- **Reconstruction** of the defect.
- **Curettage should never be considered**: recurrence after curettage is **55 to 100%** for intraosseous multicystic and **18 to 25%** for intraosseous unicystic lesions.
- The tumor **microscopically infiltrates bone beyond the margin seen in imaging**: a safe margin of about **2 cm** of uninvolved bone for solid and multicystic lesions, so structures such as the inferior alveolar nerve may be resected en bloc."""),
            ("Intraosseous Solid/Multicystic Ameloblastoma", """(`OMS Reference` [p711-p712])

- **En bloc resection or marginal (RsCD)**.
- **Segmental resection with continuity defect (RcwCD)**:
  - if cortical bone is resorbed and penetrated, include the periosteal layer;
  - a thin inferior border may fracture at the first procedure without a supporting reconstruction plate; retaining **less than 1 cm** of inferior border is not practical and a second procedure should be chosen;
  - if complete excision is confirmed clinically, radiographically on the specimen or by frozen section, immediate reconstruction can be done;
  - if margins are uncertain, **delay** reconstruction until no recurrence, at least **six months**.
- Adequate soft tissue cover must be available for immediate reconstruction.
- Immediate reconstruction: autogenous free bone graft (**iliac or rib**) or bank allogenic bone crib with autogenous marrow and a reconstruction plate.
- **Reconstruction plate with or without condylar prosthesis** in very old patients, when secondary reconstruction is planned, or without adequate soft tissue.
- Without enough local soft tissue: **vascularized composite pedicle graft** of bone and myocutaneous tissue."""),
            ("Ameloblastoma of the Maxilla", """(`OMS Reference` [p712])

Aggressive resection is carried out. Guidelines (Jackson and Callon Forte, 1996):

| Anatomical extent | Operation |
|---|---|
| Confined to maxilla without orbital floor involvement | Partial maxillectomy |
| Orbital floor involved, but not periorbital area | Total maxillectomy |
| Orbital contents involved | Total maxillectomy with orbital exenteration |
| Skull bone involved | With skull base resection, a neurosurgical procedure |"""),
            ("Behavior and Follow-up", """(`OMS Reference` [p712])

The multicystic ameloblastoma has a recurrence of **up to 50% during the first 5 years** postoperatively. Long-term follow-up is a must."""),
        ],
        [],
        "Resection margins of about 2 cm around a multicystic ameloblastoma of the mandibular angle.",
        [
            ("Recurrence after curettage of multicystic ameloblastoma?", "55 to 100 percent [p711]"),
            ("And of unicystic?", "18 to 25 percent [p711]"),
            ("What safe margin is advised?", "About 2 cm of uninvolved bone [p711]"),
            ("What if cortex is penetrated?", "Include the periosteum in the resection [p711]"),
            ("Minimum practical inferior border to retain?", "About 1 cm; less is not practical [p711]"),
            ("When is reconstruction delayed?", "When margins are uncertain, at least six months [p711]"),
            ("Which grafts are used for immediate reconstruction?", "Iliac or rib [p712]"),
            ("Operation when the orbital floor is involved but not periorbita?", "Total maxillectomy [p712]"),
            ("Recurrence of multicystic ameloblastoma?", "Up to 50 percent in the first 5 years [p712]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "cyst_ch38_ceot_squamous_clear_cell",
        "Calcifying Epithelial Odontogenic (Pindborg), Squamous and Clear Cell Odontogenic Tumors",
        "10 min read",
        [
            "CEOT (Pindborg 1955): locally aggressive, polyhedral cells with amyloid and concentric calcifications, 1% of odontogenic tumors, mandibular molar region (OMS Reference, p714).",
            "CEOT radiology: driven snow flakes, honeycomb, often round an embedded tooth (50%) (p714).",
            "Liesegang rings are the concentric calcifications of CEOT; recurrence about 15% (p714).",
            "Squamous odontogenic tumor (Pullon 1975): from rests of Malassez, triangular or semicircular radiolucency beside a root, conservative excision (p714).",
            "Clear cell odontogenic tumor (Waldron 1984): over 50 years, anterior mandible, ill-defined destructive lesion, treat radically (p714-p715).",
        ],
        "Snowflakes around an unerupted molar in a middle-aged mandible should bring the Pindborg tumor to mind before ameloblastoma.",
        (
            ["Describe the calcifying epithelial odontogenic tumor: clinical, radiographic, histological features and management."],
            ["Pindborg tumor.", "Squamous odontogenic tumor.", "Clear cell odontogenic tumor."],
            ["What are Liesegang rings?", "What is the driven snow appearance?", "Which tumor mimics acanthomatous ameloblastoma?"],
        ),
        [
            ("CEOT: Definition, Origin and Clinical Features", """(`OMS Reference` [p714])

First described by **Pindborg in 1955**. A locally aggressive tumor of sheets and strands of **polyhedral cells** in a stroma with no inflammatory component, often accompanied by concentrically lamellated spherical calcifications and **amyloid staining hyaline deposits**.

- **Origin:** epithelial elements of the enamel organ.
- **Incidence:** uncommon, 1% of odontogenic tumors. No sex predilection. **Age 30 to 50.**
- **Site:** mandible molar region (two thirds); one third in maxilla; marked molar predilection in both.

| Jaw | Anterior and premolar | Molar / posterior |
|---|---|---|
| Maxilla | 8% | 21% |
| Mandible | 14% | 57% |

- **50%** associated with an unerupted or embedded tooth.
- **Signs and symptoms:** painless slow growing mass; nasal stuffiness, epistaxis if the nasal cavity is encroached.
- **Varieties:** intraosseous (central; posterior maxilla or mandible) and extraosseous (peripheral; sessile gingival mass, commonly anterior)."""),
            ("CEOT: Radiology, Histology and Management", """(`OMS Reference` [p714])

**Radiographic features** vary with stage:

- Unilocular or multilocular radiolucency, well circumscribed or diffuse.
- Multilocular **honey comb**: mixed radiolucency and radiopacity with small irregular trabeculae in many directions.
- **Driven snow:** scattered flakes of calcification, more concentrated round the crown of an embedded tooth; **tree ring** pattern.
- 50% (mainly unilocular) associated with embedded tooth.

**Histopathology:** locally invasive epithelial tumor with intraepithelial amyloid-like structures that may calcify and be liberated as cells break down. Calcifications form concentric **Liesegang rings** that fuse into large complex masses.

**Recurrence 15%** and some aggressiveness.

**Management:** careful excision with a margin of normal tissue and follow-up."""),
            ("Squamous Odontogenic Tumor", """(`OMS Reference` [p714])

- Rare benign tumor, first reported by **Pullon in 1975**.
- **Pathogenesis:** presumed neoplastic transformation of epithelial **cell rests of Malassez** in the periodontal ligament on the lateral surface of an erupted tooth.
- Can be mistaken histologically for **acanthomatous ameloblastoma** or well differentiated epidermoid carcinoma.
- **Age** 11 to 67; no sex predilection.
- **Site:** maxilla and mandible equally; maxilla incisor-canine, mandible premolar-molar; may be multiple and in both jaws.
- **Symptoms:** asymptomatic; mild pain, discomfort, tooth mobility.
- **Radiograph** (nondiagnostic): semicircular or triangular radiolucency with sclerotic borders, lateral to the cervical part of a root.
- **Histology:** islands of mature squamous epithelium **without** peripheral palisaded columnar cells.
- **Treatment:** conservative local excision."""),
            ("Clear Cell Odontogenic Tumor (CCOT)", """(`OMS Reference` [p714-p715])

- Rare, slow growing central tumor, first described by **Waldron in 1984**.
- **Age** above 50; no sex predilection.
- **Site:** 70% mandible (anterior mandible most, then body and angle); 25% maxilla.
- **Radiograph:** unilocular or multilocular radiolucency with poorly defined irregular borders, bone destruction and root resorption.
- **Histology:** benign but locally invasive; sheets and islands of uniform **vacuolated and clear cells** of odontogenic epithelium.
- **Treatment:** strong potential for local aggressiveness; treat **radically**."""),
        ],
        [("Three epithelial odontogenic tumors", ["Feature", "CEOT", "Squamous odontogenic", "Clear cell odontogenic"],
          [["First described", "Pindborg 1955", "Pullon 1975", "Waldron 1984"],
           ["Usual site", "Mandibular molar", "Beside roots, either jaw", "Anterior mandible"],
           ["Radiograph", "Driven snow, honeycomb", "Triangular radiolucency", "Ill-defined destructive"],
           ["Treatment", "Excision with margin", "Conservative excision", "Radical"]])],
        "CEOT radiograph: an embedded molar with snowflake calcifications round its crown.",
        [
            ("Who described CEOT and when?", "Pindborg, 1955 [p714]"),
            ("What is found in its stroma on staining?", "Amyloid staining hyaline deposits [p714]"),
            ("Commonest site of CEOT?", "Mandibular molar region [p714]"),
            ("What is the driven snow appearance?", "Scattered flakes of calcification within the radiolucency, often round an embedded crown [p714]"),
            ("What are Liesegang rings?", "Concentric calcified rings in CEOT [p714]"),
            ("Recurrence of CEOT?", "15 percent [p714]"),
            ("From what does squamous odontogenic tumor arise?", "Cell rests of Malassez [p714]"),
            ("Its treatment?", "Conservative local excision [p714]"),
            ("Who described clear cell odontogenic tumor?", "Waldron, 1984 [p714]"),
            ("How should CCOT be treated?", "Radically, because of local aggressiveness [p715]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "cyst_ch38_mixed_tumors_aot",
        "Ameloblastic Fibroma, Fibro-odontoma, Fibrodentinoma and Adenomatoid Odontogenic Tumor",
        "12 min read",
        [
            "Ameloblastic fibroma: soft tissue mixed tumor without calcified tooth structure, first two decades, mandibular third molar, enucleation, 20% recurrence (OMS Reference, p715).",
            "Ameloblastic fibro-odontoma adds enamel and dentin; children; males 3:1; mixed radiolucent-radiopaque; enucleation (p715).",
            "Ameloblastic fibrodentinoma forms dentin only; considered a hamartoma; males 2:1 (p715-p716).",
            "AOT (Philipsen and Birn 1969): 10 to 20 years, females 65%, anterior maxilla 65%, impacted canine in about 74% (p716-p717).",
            "AOT has a thick capsule; enucleate; recurrence rare (p717).",
        ],
        "AOT is the two-thirds tumor: about two thirds female, two thirds maxillary, and mostly around an impacted canine in a teenager.",
        (
            ["Describe the adenomatoid odontogenic tumor.", "Describe the mixed odontogenic tumors of the jaws."],
            ["Ameloblastic fibroma.", "Ameloblastic fibro-odontoma.", "Adenomatoid odontogenic tumor."],
            ["Which tooth is commonly impacted with AOT?", "What does ameloblastic fibro-odontoma contain?", "Recurrence of ameloblastic fibroma?"],
        ),
        [
            ("Ameloblastic Fibroma", """(`OMS Reference` [p715])

- Rare **biphasic** benign neoplasm: odontogenic epithelium and ectomesenchyme proliferate as a combined **soft tissue** neoplasm **without calcified tooth structures**.
- **Age:** first two decades. **Sex:** equal.
- **Site:** both jaws; predilection for mandible, third molar area.

| Jaw | Anterior and premolar | Molar / posterior |
|---|---|---|
| Maxilla | 4% | 23% |
| Mandible | 4% | 69% |

- **Radiograph:** well-defined uni- or multilocular radiolucency with sclerotic border; 50% with unerupted tooth; size 1 to 8 cm.
- **Growth:** smooth expansion with cortical thinning or resorption (finger-like projections extend into bone).
- **Histology:** cell-rich mesenchymal-appearing connective tissue with dispersed odontogenic epithelium.
- **Treatment:** meticulous surgical **enucleation** with follow-up. **Recurrence 20%.**"""),
            ("Ameloblastic Fibro-odontoma", """(`OMS Reference` [p715])

- Like ameloblastic fibroma but **contains enamel and dentin**: ameloblastic fibroma plus forming complex odontoma, with the expansile growth of the former and inductive capability of the latter.
- **Age:** first and second decades. **Sex:** males 3:1.
- **Site:** mandibular premolar-molar; both jaws possible.

| Jaw | Anterior and premolar | Molar / posterior |
|---|---|---|
| Maxilla | 14% | 21% |
| Mandible | 11% | 54% |

- Jaw enlargement without symptoms.
- **Radiograph:** well-defined sclerotic border with central radiopacity (mixed); with unerupted or in place of absent teeth.
- **Histology:** cords and strands of epithelium in cell-rich mesenchyme, areas forming dental papillae and enamel organ; bizarre enamel matrix and dentin; well surrounded by capsule.
- **Treatment:** enucleation."""),
            ("Ameloblastic Fibrodentinoma", """(`OMS Reference` [p715-p716])

- Similar to ameloblastic fibroma with inductive changes that form **dentin**. Rare benign mixed tumor, considered a **hamartoma**.
- **Site:** mandible to maxilla 3:1. **Sex:** males 2:1. **Age:** 4 to 60, mostly below 30.
- Children: may be with unerupted or missing deciduous teeth, anterior jaw. Adults: posterior, permanent teeth.
- Asymptomatic swelling.
- **Radiograph:** small or extensive uni- or multilocular, well defined, dispersed radiopacity; associated teeth often deeply placed.
- **Histology:** ameloblastic fibroma format with stages of dentin induction: dentinoid, osteodentin, rarely tubular dentine, poorly mineralized.
- **Treatment:** complete excision."""),
            ("Adenomatoid Odontogenic Tumor: Clinical Features", """(`OMS Reference` [p716-p717])

- First recognized as a separate entity by **Stafne**; term coined by **Philipsen and Birn, 1969**.
- May be considered a **hamartoma**; inductive effect on ectomesenchyme with dentinoid often produced; **duct-like structures**.
- **Incidence:** 3 to 7% of odontogenic tumors. **Age:** 10 to 20 years (73%), rarely above 30. **Sex:** females 65%.
- **Site:** maxilla 65%, usually anterior.

| Jaw | Anterior | Premolar | Posterior / molar |
|---|---|---|---|
| Maxilla | 53% | 9% | 2% |
| Mandible | 27% | 7% | 2% |

- **Variants:** (1) central / intraosseous / follicular, with an unerupted tooth; (2) extraosseous / peripheral / extrafollicular, with an erupted tooth and between roots.
- Associated with impacted permanent teeth, **canine in about 74%**. Painless swelling."""),
            ("Adenomatoid Odontogenic Tumor: Radiology, Histology and Treatment", """(`OMS Reference` [p717])

- **Radiograph:** unilocular radiolucency round the crown of an impacted tooth, resembling a dentigerous cyst; may extend **apically past the CE junction**; often fine **snowflake** calcification; well defined sclerotic margin.
- **Differential diagnosis:** Pindborg tumor, calcifying cystic odontogenic tumor (Gorlin cyst), ameloblastoma.
- **Histology:** thick fibrous capsule; polyhedral or spindle epithelial cells in scanty stroma, in sheets, cords or whorls, forming **rosette-like structures** about a central space; calcifications (abortive enamel or dentinoid/cementum-like): irregular dystrophic bodies, laminated rings, large globular masses.
- **Treatment:** conservative excision or **enucleation** (possible because of the capsule). **Recurrence rare**, good prognosis."""),
        ],
        [("Mixed tumors at a glance", ["Feature", "Ameloblastic fibroma", "Fibro-odontoma", "Fibrodentinoma"],
          [["Hard tissue", "None", "Enamel and dentin", "Dentin"],
           ["Sex", "Equal", "Males 3:1", "Males 2:1"],
           ["Treatment", "Enucleation, 20% recurrence", "Enucleation", "Complete excision"]]),
         ("AOT versus dentigerous cyst on a radiograph", ["Feature", "AOT", "Dentigerous cyst"],
          [["Extent along root", "May pass apically beyond the CE junction", "Differential: the usual mimic around a crown"],
           ["Calcifications", "Fine snowflakes often seen", "AOT resembles it in outline"]])],
        "AOT around an impacted maxillary canine: radiolucency passing below the CE junction with snowflake flecks.",
        [
            ("Does ameloblastic fibroma form hard tissue?", "No, it has no calcified tooth structures [p715]"),
            ("Commonest site of ameloblastic fibroma?", "Mandible, third molar area [p715]"),
            ("Its recurrence rate?", "20 percent [p715]"),
            ("What does ameloblastic fibro-odontoma contain?", "Enamel and dentin [p715]"),
            ("What is ameloblastic fibrodentinoma considered?", "A hamartoma [p715]"),
            ("Who coined the term adenomatoid odontogenic tumor?", "Philipsen and Birn, 1969 [p716]"),
            ("Who first recognized it as a separate entity?", "Stafne [p716]"),
            ("Age and sex of AOT?", "10 to 20 years, females 65 percent [p716]"),
            ("Which tooth is usually impacted?", "Canine, in about 74 percent [p717]"),
            ("Typical histological arrangement?", "Sheets, cords and whorls with rosette-like and duct-like structures in a thick capsule [p717]"),
            ("Treatment and recurrence of AOT?", "Enucleation; recurrence rare [p717]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 13
    _topic(
        "cyst_ch38_odontoma",
        "Odontoma: Compound and Complex Composite Odontoma",
        "10 min read",
        [
            "Odontoma is a developmental, hamartomatous composite lesion with epithelial and ectomesenchymal differentiation; not a true neoplasm (OMS Reference, p717).",
            "Compound: miniature tooth-like structures (bag of marbles), more in maxilla, anterior jaw, canine region 62% (p717-p718).",
            "Complex: disorderly conglomerate of enamel and dentin, posterior jaw, third molar region; 70% mandibular first and second molar region (p718).",
            "Completely calcified odontomas are biologically inert and may be left alone (p718, p720).",
            "Large complex odontomas may be fused to bone and are sectioned; force can fracture the jaw; no recurrence (p720).",
        ],
        "A missing tooth with a radiopacity and a thin black halo in its place is an odontoma until proven otherwise; section a big one rather than levering it.",
        (
            ["Describe odontoma: types, clinical, radiographic and histological features and management."],
            ["Differences between compound and complex odontoma.", "Reasons for excising a complex odontoma."],
            ["Is odontoma a true neoplasm?", "What is the bag of marbles appearance?", "Does it recur?"],
        ),
        [
            ("Definition and Types", """(`OMS Reference` [p717])

The term refers to any tumor of odontogenic origin; a growth in which both epithelial and ectomesenchymal cells show complete or incomplete differentiation of tooth formation. It is considered more a **developmental anomaly, hamartomatous malformation** or composite lesion (more than one tissue). **It is not a true neoplasm.** Two forms radiographically and histologically: **compound** and **complex**."""),
            ("Compound Composite Odontoma", """(`OMS Reference` [p717-p718])

**Compound:** formed calcified tooth-like structures or miniature dwarfed teeth.

- **Site:** more common in maxilla; anterior jaw; **62%** in canine region.
- Generally asymptomatic; no expansion or asymmetry; often found while searching for missing teeth; may be with unerupted or impacted teeth, swelling and infection.
- **Radiograph:** radiopaque mass of calcified structures resembling teeth, in a pocket with a narrow radiolucent zone; over or beside an unerupted tooth or between roots of a deciduous tooth; **"bag of marbles"**; **prevents eruption** of the permanent tooth.
- **Histology:** connective tissue capsule; small well formed or distorted teeth with enamel, dentine, pulp and cementum.
- **Management:** completely calcified lesion is **biologically inert** and can be left alone; excise if infected."""),
            ("Complex Composite Odontoma", """(`OMS Reference` [p718-p720])

**Complex:** all dental tissues are present and individually well formed but in a **disorderly pattern**: a conglomerate of enamel and dentin with no resemblance to a tooth.

- Described as the most common type of odontogenic lesion.
- **Age:** first and second decades (10 to 70 years). **Sex:** equal.
- **Site:** both jaws; posterior, especially third molar region; 70% in mandibular first and second molar region.
- **Radiograph:** depends on stage, from complete radiolucency to mature calcified mass; densely radiopaque, smooth, irregular or ovoid, with thin radiolucent zone; often over a displaced unerupted tooth.
- **Histology:** calcified dental tissue haphazardly arranged, bound with cementum, often with a thin connective tissue capsule.
- **Management:** completely calcified lesion is inert and can be left; excise for **pressure, pain or facial asymmetry**, avoiding pathological fracture."""),
            ("Reasons for Excision and Surgical Treatment", """(`OMS Reference` [p720])

**Reasons for excision**

- The patient may be psychologically affected by the diagnosis.
- To remove the blockade of a favourably placed unerupted tooth.
- To obtain a definite diagnosis between complex odontoma and cementoblastoma, ossifying fibroma or CEOT.

**Intraoral approach:** remove adequate overlying bone. A compound odontoma with intact capsule is enucleated; if the capsule is disrupted the tooth forms are removed individually. Small complex odontomas are enucleated; **large ones may be fused to bone and very hard: cut into pieces**. Excessive force can fracture the jaw.

**Recurrence is not seen.**"""),
        ],
        [("Compound versus complex odontoma", ["Feature", "Compound", "Complex"],
          [["Structure", "Tooth-like miniature teeth", "Disorderly mass of enamel and dentin"],
           ["Site", "Anterior maxilla, canine 62%", "Posterior, especially mandibular molars"],
           ["Radiograph", "Bag of marbles with radiolucent zone", "Dense irregular or ovoid mass with thin radiolucent zone"],
           ["Removal", "Enucleate with capsule", "Enucleate small, section large"]])],
        "Compound odontoma (cluster of tiny teeth) beside complex odontoma (amorphous mass), each with a radiolucent halo.",
        [
            ("Is odontoma a true neoplasm?", "No, a developmental hamartomatous malformation [p717]"),
            ("What are the two types?", "Compound and complex [p717]"),
            ("Where is compound odontoma common?", "Anterior maxilla, 62 percent in the canine region [p718]"),
            ("What is the bag of marbles appearance?", "Multiple small malformed tooth-like structures in compound odontoma [p718]"),
            ("Where is complex odontoma common?", "Posterior jaw, third molar region [p718]"),
            ("Must a calcified odontoma be removed?", "No, it is biologically inert unless causing problems [p718]"),
            ("Why excise it for diagnosis?", "To separate it from cementoblastoma, ossifying fibroma or CEOT [p720]"),
            ("How is a large complex odontoma removed?", "Cut into pieces, avoiding force that may fracture the jaw [p720]"),
            ("Recurrence?", "Not seen [p720]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 14
    _topic(
        "cyst_ch38_odontogenic_fibroma_myxoma_cementoblastoma",
        "Odontogenic Fibroma, Odontogenic Myxoma and Benign Cementoblastoma",
        "12 min read",
        [
            "Central odontogenic fibroma: uncommon, mandible, males, mean age 37, not capsulated; enucleation and curettage (OMS Reference, p720).",
            "Myxoma: 9.2% of odontogenic tumors, locally infiltrative, gelatinous, unencapsulated; soap bubble, honeycomb or tennis racket (p720-p722).",
            "Extensive myxoma needs resection with a margin; the nerve is not sacrificed routinely; recurrence high (p722).",
            "Cementoblastoma: true neoplasm of cementum fused to the root of a vital premolar or molar, 10 to 20 years; radiopaque with radiolucent rim (p722-p723).",
            "Cementoblastoma is enucleated with the attached tooth (p723).",
        ],
        "A radiopacity fused to the root of a tooth that still tests vital, with a dark rim round it, is a cementoblastoma; the tooth goes with the tumor.",
        (
            ["Describe odontogenic myxoma: features and management.", "Describe benign cementoblastoma."],
            ["Central and peripheral odontogenic fibroma.", "Histology of odontogenic myxoma."],
            ["Which tumor has a tennis racket appearance?", "Is the tooth vital in cementoblastoma?", "Why does myxoma recur?"],
        ),
        [
            ("Central Odontogenic Fibroma", """(`OMS Reference` [p720])

An uncommon, poorly understood central benign tumor with moderately cellular fibrous stroma and variable inactive odontogenic epithelium. Found intraosseously (**central**) or on the gingiva (**peripheral**).

- Slow persistent growth, asymptomatic cortical expansion, mainly found on radiographs.
- **Site:** more in mandible; in maxilla anterior to first molar.

| Jaw | Anterior | Premolar | Molar / posterior |
|---|---|---|---|
| Maxilla | 29% | 6% | 10% |
| Mandible | 8% | 18% | 29% |

- Males more affected; mean age **37**.
- **Radiograph:** multiloculated radiolucency with sclerotic margin or ill-defined nonsclerotic border; root resorption or divergence; may be with unerupted third molars.
- **Histology:** whorled or interlacing dense collagen with fairly cellular uniform fibroblasts; narrow islands, strands or cords of cuboidal cells; some hyalinization or cementum, bone or dentinoid-like calcification; **not capsulated**.
- **Differential diagnosis:** desmoplastic fibroma, myxoma.
- **Management:** enucleation and curettage."""),
            ("Peripheral Odontogenic Fibroma", """(`OMS Reference` [p720])

- More in mandible, mostly anterior to the second premolar.
- **Size 1 to 3 cm**; on gingiva, pedunculated or sessile, normal gingival colour.
- Equal sex; 1st to 8th decade.
- **Treatment:** excision with a margin of uninvolved tissue."""),
            ("Odontogenic Myxoma: Features and Pathogenesis", """(`OMS Reference` [p720-p721])

Central benign, slowly growing, **locally infiltrative** tumor that expands bone and destroys cortex; **9.2%** of odontogenic tumors. Mostly in tooth-bearing areas; both jaws, slightly more in mandible.

| Jaw | Anterior | Premolar | Molar / posterior |
|---|---|---|---|
| Maxilla | 9% | 9% | 16% |
| Mandible | 18% | 20% | 28% |

- Usually unilateral, some cross the midline; facial asymmetry may be prominent.
- Females 1.5:1; range 11 months to 70 years, more at **20 to 40**; in children higher (not below 10 years of age, as printed).
- **Pathogenesis:** from the mesenchymal portion of the tooth germ (dental papilla or follicle) or periodontal ligament; also associated with myxomatous change of an odontogenic fibroma or residual embryonic tissue.
- **Odontogenic origin** is supported by resemblance to stellate reticulum, exclusive closeness to tooth-bearing jaw, occasional missing or unerupted tooth, presence of odontogenic epithelium and rarity elsewhere in the skeleton."""),
            ("Odontogenic Myxoma: Radiology, Histology and Treatment", """(`OMS Reference` [p721-p722])

- **Radiograph:** multilocular, small or extensive; completely radiolucent or **soap bubble, honey comb or tennis racket** with irregular scalloped margins; teeth displaced or resorbed.
- **Differential diagnosis:** ameloblastoma, hemangioma.
- **Histology:** stellate, angular or rounded mesenchymal cells in homogeneous **mucoid stroma** with few collagen fibrils; resorbs cortex and penetrates periosteum.
- **Three ultrastructural cell variants:** (1) well differentiated fibroblast (30 to 40%), spindle on longitudinal and stellate on cross section; (2) myxoblastic cell (10%), immature, many ribosomes, in amorphous matrix of acid mucopolysaccharides; (3) intermediate cell with features of both (40 to 50%).
- **Gross:** gelatinous, shiny.
- **Treatment:** infiltrative and unencapsulated, so recurrence is high (given as **25%**, and later in the same passage as **33%**). Extensive lesions: resection with or without continuity defect including a margin of tumor-free bone; **do not sacrifice the neurovascular bundle routinely**; immediate or delayed reconstruction depending on certainty of clearance; long-term follow-up."""),
            ("Benign Cementoblastoma (True Cementoma)", """(`OMS Reference` [p722-p723])

A **true neoplasm of cemental origin**.

> **True cementoma:** "It is defined by WHO as a neoplasm characterized by the formation of sheets of cementum-like tissue containing a large number of reversal lines and being unmineralized at the periphery of the mass or in the more active growth areas." (`OMS Reference` [p722-p723])

- Rare connective tissue tumor forming cementum-like calcification **fused to a tooth root**.
- **Age 10 to 20**; no sex predilection; mandible and maxilla almost equal; **always premolar or molar**. Mandibular lesions attach to a single tooth, maxillary to two or more.
- Slow expansion with facial asymmetry; sometimes cortical resorption; no pain; **tooth frequently vital**.
- **Radiograph:** well-defined round or oval **radiopaque mass with radiolucent periphery**, fused to the roots of a vital tooth; roots partly resorbed.
- **Differential diagnosis:** condensing osteitis, cementifying fibroma, osteoblastoma, odontoma.
- **Histology:** dense cementum or osteocemental mass; numerous reversal lines in a **mosaic** pattern centrally; at periphery trabeculae almost at right angles; active fibrous stroma with unmineralized fine cemental trabeculae bordered by cementoblasts, with cementoclasts farther away.
- **Management:** usually **1 to 3 cm** and separated by capsule-like tissue, so easily **enucleated**; large lesions cut into segments; **attached tooth extracted** with the lesion."""),
        ],
        [("Odontogenic fibroma, myxoma, cementoblastoma", ["Feature", "Odontogenic fibroma", "Myxoma", "Cementoblastoma"],
          [["Encapsulation", "Not capsulated", "None", "Capsule-like separation"],
           ["Radiograph", "Multilocular, sclerotic or ill-defined", "Soap bubble or tennis racket", "Radiopaque with radiolucent rim on root"],
           ["Treatment", "Enucleation and curettage", "Resection with margin if extensive", "Enucleation with tooth"]])],
        "Cementoblastoma fused to a molar root with a radiolucent halo, beside the tennis racket trabeculae of myxoma.",
        [
            ("Management of central odontogenic fibroma?", "Enucleation and curettage [p720]"),
            ("Is central odontogenic fibroma capsulated?", "No [p720]"),
            ("Frequency of myxoma among odontogenic tumors?", "9.2 percent [p720]"),
            ("Which radiographic appearances are described for myxoma?", "Soap bubble, honeycomb or tennis racket [p721]"),
            ("Gross appearance of myxoma?", "Gelatinous and shiny [p722]"),
            ("Why is recurrence high?", "It is infiltrative and unencapsulated [p722]"),
            ("Which stroma is typical?", "Homogeneous mucoid stroma with stellate cells [p722]"),
            ("Define true cementoma (WHO).", "Neoplasm forming sheets of cementum-like tissue with many reversal lines, unmineralized at the periphery or active areas [p722]"),
            ("Which teeth are involved in cementoblastoma?", "Premolars or molars, frequently vital [p723]"),
            ("Treatment of cementoblastoma?", "Enucleation with extraction of the attached tooth [p723]"),
        ],
    ),
]
