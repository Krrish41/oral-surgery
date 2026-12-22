# -*- coding: utf-8 -*-
"""
Chapter 48: Oral Cancer, part B (OMS Reference, PDF pages 1007-1016)

5. Surgical resection: margins, approaches, mandibulectomy, locally advanced disease
6. Reconstruction
7. Neck lymph nodes: examination, levels and management
8. Neck dissection: classification and incisions
9. Adjuvant therapy, prognosis and the dental practitioner
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.onc_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "onc_ch48_resection",
        "Surgical Resection: Margins, Approaches, Mandibulectomy and Composite Resection",
        "15 min read",
        [
            "Margin at least 1 cm in all dimensions; under 0.5 cm is compromised (OMS Reference, p1007).",
            "Approaches: peroral, lip split, pull through, median or paramedian mandibulotomy (p1007).",
            "Marginal mandibulectomy: 0.5-1 cm bone margin, keep at least 1 cm of mandible (p1007).",
            "Contraindicated in edentulous or irradiated mandible and gross paramandibular spread (p1007).",
            "Inoperability: fixed nodes, recent trismus, skull base involvement, extensive soft tissue, distant metastasis (p1011).",
        ],
        "Leave at least a centimetre of mandible behind after a marginal cut, or it breaks later.",
        (
            ["Describe the surgical management of oral cancer."],
            ["Marginal mandibulectomy.", "Composite resection.", "Approaches to the oral cavity.", "Criteria of inoperability."],
            ["What is an adequate margin?", "Why is an edentulous mandible a contraindication?", "What is a pull through approach?"],
        ),
        [
            ("Resection of Early Cancers", """(`OMS Reference` [p1007])

- **Margin:** at least **1 cm** in all dimensions (mucosa and soft tissue) when feasible; less than **0.5 cm** is compromised.
- **Modality:** cautery, CO2 laser or knife, with equal cancer control; some report better healing with laser.
- Jaw resection with neck dissection when required (Figs 48.7, 48.8)."""),
            ("Approaches to the Oral Cavity", """(`OMS Reference` [p1007])

| Approach | Use |
|---|---|
| Peroral | Small anterior lesions only |
| Lip split | Raises a cheek flap for posterior gingivobuccal lesions and marginal mandibulectomy |
| Pull through | Tongue and floor lesions, particularly when the posterior margin is a problem perorally |
| Mandibulotomy (median or paramedian) | Tongue and floor lesions close to the mandible, to get a lateral margin |"""),
            ("Marginal Mandibulectomy", """(`OMS Reference` [p1007])

- Removal of the rim of the mandible for lesions reaching close to but not grossly involving it; judiciously for superficial bone erosion in selected cases.
- Bone margin **0.5-1 cm**; preserve at least **1 cm** of mandible to prevent postoperative fracture.

| Type | Indication |
|---|---|
| Horizontal mandibulectomy or alveolectomy | Gingivobuccal cancer close to the mandible |
| Lingual plate excision | Floor of mouth or tongue lesions |
| Buccal plate excision | Gingivobuccal lesions with minimal paramandibular spread |

**Contraindications (Table 48.4):** edentulous mandible (reduced height), post-radiotherapy setting, gross paramandibular spread."""),
            ("Locally Advanced Disease (Flowchart 48.1)", """(`OMS Reference` [p1011])

| Group | Management |
|---|---|
| Operable III and IVA | Surgery followed by radiotherapy with or without chemotherapy |
| Inoperable IVB and IVC | Palliative chemotherapy or radiotherapy, palliative RT or CT, symptomatic care |

**Criteria suggesting inoperability (Table 48.5):** fixed neck nodes; recent trismus (gross infratemporal fossa invasion); skull base involvement; extensive soft tissue involvement; distant metastasis."""),
            ("Composite Resection", """(`OMS Reference` [p1011-p1012])

- The procedure for most locally advanced oral cancers. Margin at least **1 cm** on mucosa, soft tissue and bone; under **0.5 cm** compromised.
- Removes:
    1. The entire lesion with involved mucosa, skin and mandible.
    2. Neck nodes, usually in continuity.

**Segmental resections of the mandible**

- Hemimandibulectomy.
- Segmental mandibulectomy: posterior segmental, or middle third."""),
        ],
        [("Marginal versus segmental mandibulectomy", ["Point", "Marginal", "Segmental"], [["Continuity", "Kept", "Lost"], ["Use", "Lesion close to bone", "Bone grossly involved (extra)"], ["Reconstruction", "Soft tissue", "Often bone"]])],
        "horizontal, lingual plate and buccal plate marginal mandibulectomy cuts on a mandible cross section.",
        [
            ("Adequate margin?", "At least 1 cm"),
            ("Compromised margin?", "Less than 0.5 cm"),
            ("Which modality controls cancer better?", "None; cautery, laser and knife are equal"),
            ("Name approaches.", "Peroral, lip split, pull through, mandibulotomy"),
            ("Peroral approach is for?", "Small anterior lesions"),
            ("How much mandible is preserved?", "At least 1 cm"),
            ("Name types of marginal mandibulectomy.", "Horizontal, lingual plate, buccal plate"),
            ("Contraindications?", "Edentulous, irradiated, gross paramandibular spread"),
            ("Signs of inoperability?", "Fixed nodes, recent trismus, skull base, extensive soft tissue, metastasis"),
            ("What does composite resection remove?", "Primary with mucosa, skin, mandible and neck nodes"),
            ("Types of segmental mandibulectomy?", "Posterior and middle third"),
            ("Operable locally advanced treatment?", "Surgery then radiotherapy with or without chemotherapy"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "onc_ch48_reconstruction",
        "Reconstruction After Oral Cancer Surgery",
        "8 min read",
        [
            "Reconstruct every excised tissue with similar tissue (OMS Reference, p1012).",
            "Objectives: primary healing, oral competence, swallowing, no aspiration, speech (p1012, Table 48.6).",
            "Fibular osteocutaneous flap is the workhorse, used in over 90% of cases, up to 25 cm of bone (p1012).",
            "Anterior mandibular defects need free osteocutaneous flaps (p1012).",
            "Lateral defects usually need only soft tissue, for example pectoralis major, with guide bite prosthesis (p1012).",
        ],
        "The front of the mandible must be rebuilt in bone; the side can often be managed with soft tissue and a guide flange.",
        (
            ["Discuss reconstruction after resection for oral cancer."],
            ["Fibular free flap.", "Reconstruction of mandibular defects.", "Objectives of reconstruction."],
            ["Which flap is preferred for the mandible?", "How are mucosal defects closed?", "What prosthesis is used after lateral resection?"],
        ),
        [
            ("Principles and Objectives", """(`OMS Reference` [p1012])

Reconstruct all excised tissues with similar tissue (mucosa, skin, soft tissue, bone) after composite resection, to restore function and cosmesis.

**Objectives (Table 48.6):** achieve primary healing; maintain oral competence; facilitate swallowing; prevent aspiration; preserve speech."""),
            ("Mucosal Defects", """(`OMS Reference` [p1012])

- Leave raw to granulate.
- Primary closure.
- Split thickness skin graft.
- Microvascular reconstruction."""),
            ("Mandibular Defects", """(`OMS Reference` [p1012])

- Options: external material (plates, silastic implants), allografts (cadaveric bone), autografts. **Autografts by microvascular free tissue transfer** are preferred.
- **Anterior defects:** free osteocutaneous flaps from fibula (preferred), radius, scapula or iliac crest.
- **Fibula:** more than **90%** of cases; reliable, long bone (up to **25 cm**), minimal or no donor morbidity, easy contouring due to segmental and dual blood supply.
- **Lateral defects:** usually soft tissue replacement with myocutaneous flaps (pectoralis major), with a guide bite prosthesis and isometric exercises."""),
        ],
        [("Anterior versus lateral defect", ["Point", "Anterior", "Lateral"], [["Bone needed", "Yes", "Usually not"], ["Flap", "Fibula free flap", "Pectoralis major"], ["Adjunct", "Microvascular anastomosis", "Guide bite prosthesis"]])],
        "a mandible showing anterior and lateral defects with the fibula contoured in segments for the anterior one.",
        [
            ("State the principle of reconstruction.", "Replace like with like"),
            ("Name the objectives.", "Healing, oral competence, swallowing, no aspiration, speech"),
            ("Options for mucosal defects?", "Granulation, primary closure, skin graft, microvascular flap"),
            ("Preferred mandibular graft?", "Autograft by microvascular transfer"),
            ("Workhorse flap?", "Fibular osteocutaneous"),
            ("Bone length of fibula?", "Up to 25 cm"),
            ("Other bone flaps?", "Radial, scapular, iliac"),
            ("Why is the fibula easy to contour?", "Segmental blood supply"),
            ("Lateral defect flap?", "Pectoralis major myocutaneous"),
            ("Adjunct after lateral resection?", "Guide bite prosthesis and isometric exercises"),
            ("External materials used?", "Plates, silastic implants"),
            ("What is an allograft here?", "Cadaveric bone"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "onc_ch48_neck",
        "Neck Lymph Nodes: Examination, Levels and Management",
        "14 min read",
        [
            "Palpate from behind, seated, starting at the base of the posterior triangle (OMS Reference, p1012).",
            "Levels IA submental, IB submandibular, II to IV upper, middle, lower jugular, V posterior, VI central, VII upper mediastinal (p1013-p1014).",
            "Oral cavity primaries spread early to levels I, II and III (p1014).",
            "Extracapsular spread: skin invasion, fixation, cranial nerve paralysis (p1013).",
            "Elective dissection when the primary predicts a significant risk of micrometastasis (p1014).",
        ],
        "A clinically negative neck is not a safe neck: thickness over 4 mm already argues for dissection.",
        (
            ["Discuss the management of the neck in oral cancer."],
            ["Levels of cervical lymph nodes.", "Management of N0 neck.", "Factors affecting nodal metastasis."],
            ["Which nerve divides level II?", "What is the boundary between III and IV?", "When is elective dissection preferred?"],
        ),
        [
            ("Clinical Examination", """(`OMS Reference` [p1012-p1013])

- Patient seated with head and shoulders at anatomical rest; palpate from behind.
- Start at the base of the posterior triangles and move up to the superior nuchal line; then anterior triangles up to the lower border of the mandible.
- Then displace sternocleidomastoid posterolaterally, with the other hand flexing and rotating the cervical spine; the accessory group lies deep to the middle third.
- **Order:** supraclavicular, posterior triangle, jugulo-omohyoid, jugulodigastric, submandibular, submental, preauricular, postauricular, occipital.
- Note location, size, consistency and number.

**Signs of extracapsular spread:** invasion of overlying skin; fixation to deeper tissues; cranial nerve paralysis.

**Assessment of the clinically negative neck:** ultrasound guided FNA, contrast CT, gadolinium MRI."""),
            ("Lymph Node Levels (AJCC 1998)", """(`OMS Reference` [p1013-p1014])

| Level | Nodes | Boundaries |
|---|---|---|
| IA | Submental | Submental triangle |
| IB | Submandibular | Submandibular triangle |
| II | Upper deep jugular | Skull base to carotid bifurcation; IIA posterosuperior and IIB anteroinferior to the spinal accessory nerve as printed |
| III | Middle jugular | Carotid bifurcation to omohyoid |
| IV | Lower jugular | Omohyoid to clavicle |
| V | Posterior triangle | |
| VI | Anterior triangle (central compartment) | |
| VII | Upper mediastinal | |

Extra note on IIA and IIB: standard anatomy places IIA in front of and below the spinal accessory nerve and IIB behind and above it, the reverse of the printed wording. Check with your teacher before quoting it.

- Oral cavity primaries: highest early risk in **levels I, II and III**; with a clinically negative neck, IV and V are generally not considered for micrometastasis."""),
            ("Factors in Nodal Metastasis", """(`OMS Reference` [p1014])

- Site, size, T stage and histomorphology.
- Tongue and floor lesions carry more risk than hard palate.
- Risk rises with T stage at any site.
- Endophytic more than exophytic.
- Poorly differentiated more than well differentiated."""),
            ("Management of the Neck", """(`OMS Reference` [p1014-p1015])

Depends on neck stage, primary T size and type of treatment for the primary. Minimal or micrometastasis may be controlled by radiotherapy alone. Comprehensive surgical clearance of enlarged nodes gives accurate histology.

**Node negative (Flowchart 48.2)**

- **Early (T1, T2):** observation or elective neck dissection (the printed box reads "Elective neck dissection = observe"). Dissection preferred if: T2; poor follow up; poor prognostic variables (poorly differentiated, perineural or lymphovascular invasion); tumour thicker than **4 mm**; removal of the primary needs a cheek flap.
- **Locally advanced (T3, T4):** neck treatment mandatory (high chance of metastasis; primary usually excised by raising a cheek flap). Selective (I-III) or modified radical (I-V); **never a radical neck dissection**.

**Node positive (Flowchart 48.3)**

- Modified radical neck dissection (I-V).
- Radical neck dissection only if internal jugular vein, sternocleidomastoid and spinal accessory nerve are grossly involved."""),
        ],
        [("N0 versus N positive neck", ["Point", "N0", "N positive"], [["Early T1-T2", "Observe or elective dissection", "MRND I-V"], ["Advanced T3-T4", "SND I-III or MRND", "MRND; RND if structures involved"]])],
        "a side view of the neck with levels I to VI marked against the sternocleidomastoid, omohyoid and carotid bifurcation.",
        [
            ("Name level IA and IB.", "Submental and submandibular"),
            ("Upper limit and lower limit of level II?", "Skull base to carotid bifurcation"),
            ("Level III?", "Carotid bifurcation to omohyoid"),
            ("Level IV?", "Omohyoid to clavicle"),
            ("Level V?", "Posterior triangle"),
            ("Levels at highest risk from oral cancer?", "I, II, III"),
            ("From which side is the neck palpated?", "From behind"),
            ("Signs of extracapsular spread?", "Skin invasion, fixation, cranial nerve palsy"),
            ("Which lesions are more prone, endophytic or exophytic?", "Endophytic"),
            ("Tumour thickness favouring dissection?", "Over 4 mm"),
            ("Is radical neck dissection done for N0?", "Never"),
            ("When is RND done?", "When IJV, SCM and SAN are grossly involved"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "onc_ch48_neck_dissection",
        "Neck Dissection: Classification and Skin Incisions",
        "9 min read",
        [
            "Radical: levels I-V with spinal accessory nerve, sternocleidomastoid and internal jugular vein sacrificed (OMS Reference, p1014).",
            "Modified radical: levels I-V, one or more non-lymphatic structures; the preserved ones are named (p1014).",
            "Selective: preserves one or more node groups and SAN, IJV, SCM; SND (I-III) stages oral cancer (p1015).",
            "Extended: additional groups or structures such as external carotid artery or level VI (p1015).",
            "Incisions: MacFee, triradiate, Hayes Martin (p1015).",
        ],
        "The old MRND Type I, II and III names are gone: say what you preserved.",
        (
            ["Classify neck dissections."],
            ["Radical neck dissection.", "Modified radical neck dissection.", "Selective neck dissection."],
            ["Which structures are removed in RND?", "What is SND (I-III)?", "Name neck incisions."],
        ),
        [
            ("Radical Neck Dissection", """(`OMS Reference` [p1014])

Removal of all cervical lymphatics and nodes of **levels I-V** with sacrifice of the **spinal accessory nerve, sternocleidomastoid muscle and internal jugular vein**."""),
            ("Modified Radical Neck Dissection", """(`OMS Reference` [p1014-p1015])

- Removal of nodes of levels I-V with one or more of the non-lymphatic structures: spinal accessory nerve, internal jugular vein, sternocleidomastoid. In the source's nomenclature the structures **preserved** are named with the operation, for example "MRND (preserving the IJV and the SAN)". The printed sentence says "along with one or more of the non lymphatic structures mentioned", while its naming example refers to what is preserved.
- The earlier names MND Type I, II and III are no longer used."""),
            ("Selective and Extended Dissection", """(`OMS Reference` [p1015])

- **Selective (SND):** preserves one or more node groups routinely removed in MRND, along with the SAN, IJV and SCM. Groups removed depend on the metastatic pattern of the primary. Mainly for **staging**, rarely therapeutic. Named "SND (levels)": for oral cavity, **SND (I-III)**.
- **Extended:** removes groups or non-lymphatic structures beyond those of RND, for example external carotid artery or level VI nodes."""),
            ("Skin Incisions (Figs 48.15A to C)", """(`OMS Reference` [p1015])

| Incision | Shape shown |
|---|---|
| MacFee | Two roughly parallel horizontal neck incisions |
| Triradiate | Three limbs meeting at a point |
| Hayes Martin | Double Y pattern |"""),
        ],
        [("Types of neck dissection", ["Type", "Levels", "Structures"], [["Radical", "I-V", "SAN, SCM, IJV removed"], ["Modified radical", "I-V", "One or more preserved"], ["Selective", "Some", "All three preserved"], ["Extended", "Beyond RND", "Extra structures removed"]])],
        "the MacFee, triradiate and Hayes Martin incisions on three side views of the neck.",
        [
            ("Levels removed in RND?", "I to V"),
            ("Structures sacrificed in RND?", "SAN, SCM, IJV"),
            ("How is an MRND named?", "By the structures preserved"),
            ("Are MND types I-III still used?", "No"),
            ("What is SND used for?", "Staging"),
            ("SND for oral cancer?", "Levels I-III"),
            ("What is extended neck dissection?", "Removal beyond the RND structures"),
            ("Example of extended removal?", "External carotid artery or level VI"),
            ("Which incision has two parallel limbs?", "MacFee"),
            ("Name a three limbed incision.", "Triradiate"),
            ("Which incision is double Y?", "Hayes Martin"),
            ("Which structures does SND keep?", "SAN, IJV and SCM"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "onc_ch48_adjuvant",
        "Adjuvant Therapy, Survival and the Role of the Dental Practitioner",
        "10 min read",
        [
            "High risk after surgery: T4, multiple nodes, perinodal extension, positive margins: concurrent chemoradiotherapy (OMS Reference, p1016).",
            "Cisplatin 100 mg/m2 every 3 weeks or 30-40 mg/m2 weekly; low risk: radiotherapy 57-60 Gy in 30 fractions over 6 weeks (p1016).",
            "Stage at presentation is the most important prognostic factor (p1016).",
            "Five year survival: stage I-II 31-100%, stage III-IV 7-41% by site (p1016).",
            "Before radiotherapy: prophylaxis, fluoride, extract hopeless teeth, restore carious ones (p1016).",
        ],
        "Do the extractions before the radiation: afterwards every extraction risks osteoradionecrosis (extra link to Chapter 43).",
        (
            ["What is the role of the dental surgeon in the management of oral cancer?"],
            ["Adjuvant therapy in oral cancer.", "Preoperative dental work-up.", "Dental care before radiotherapy."],
            ["Which drug is given with radiotherapy?", "What determines prognosis most?", "What is dental oncology?"],
        ),
        [
            ("Adjuvant Treatment (Flowchart 48.4)", """(`OMS Reference` [p1015-p1016])

Stage III and IV patients need adjuvant radiotherapy; high risk ones need radiotherapy with chemotherapy.

| Risk after surgery | Treatment |
|---|---|
| **High:** T4 lesion, multiple positive nodes, perinodal extension, positive cut margins | Concurrent chemoradiotherapy: **cisplatin 100 mg/m2 every 3 weeks** or **30-40 mg/m2 weekly** |
| **Low** | Radiotherapy alone, **57-60 Gy in 30 fractions over 6 weeks** |"""),
            ("Survival and Prognosis", """(`OMS Reference` [p1016])

- **Stage at presentation** is the most important factor.
- Stage I and II: 5 year survival **31-100%**.
- Stage III and IV: 5 year survival **7-41%**, depending on site."""),
            ("Role of the Dental Practitioner", """(`OMS Reference` [p1016])

**Dental oncology** combines general dentistry, oral and maxillofacial surgery, maxillofacial prosthetics, oral medicine and oral pathology.

- **Prevention and early detection:** dentists often see premalignant and early lesions; encourage tobacco cessation, refer, and examine the whole oral cavity at routine care.
- **Before radiotherapy:** oral prophylaxis, fluoride, extract hopeless teeth, restore carious teeth.
- **After radiotherapy:** educate to maintain oral health.
- **Maxillofacial prostheses:** intra and extraoral, replacing teeth, nose, ear, eye; aided by osseointegrated implants."""),
            ("Preoperative Dental Work-up", """(`OMS Reference` [p1016])

- Many patients have very poor hygiene; achieve optimum hygiene before surgery.
- Extract grossly septic teeth except those within or near the lesion.
- Oral prophylaxis.
- Postpone restorative work until after definitive surgery.
- Take impressions for a mandibular splint or obturator before surgery."""),
        ],
        [("High versus low risk", ["Point", "High risk", "Low risk"], [["Treatment", "Chemoradiotherapy", "Radiotherapy alone"], ["Features", "T4, nodes, extension, margins", "None of these"]])],
        "the adjuvant flowchart for stage III and IV after surgery.",
        [
            ("Name the high risk features.", "T4, multiple nodes, perinodal extension, positive margins"),
            ("Drug in concurrent chemoradiotherapy?", "Cisplatin"),
            ("Three weekly dose?", "100 mg/m2"),
            ("Weekly dose?", "30-40 mg/m2"),
            ("Radiotherapy dose for low risk?", "57-60 Gy, 30 fractions, 6 weeks"),
            ("Most important prognostic factor?", "Stage at presentation"),
            ("Five year survival in early stage?", "31-100%"),
            ("Five year survival in advanced stage?", "7-41%"),
            ("Dental care before radiation?", "Prophylaxis, fluoride, extractions, restorations"),
            ("Which teeth are not extracted preoperatively?", "Those within or near the lesion"),
            ("Why take impressions before surgery?", "For splint or obturator"),
            ("What enables facial prostheses?", "Osseointegrated implants"),
        ],
    ),
]
