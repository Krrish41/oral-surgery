# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 15, Oral Malignancies
Chapter 48: Oral Cancer (OMS Reference, PDF pages 1001-1016), part A

1. Incidence, subsites and etiology
2. Spread, clinical features and biopsy
3. Imaging, FNAC and TNM staging
4. Management principles and early stage disease
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.onc_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "onc_ch48_etiology",
        "Oral Cancer: Incidence, Anatomical Subsites and Etiology",
        "14 min read",
        [
            "92% of primary oral malignancies are squamous cell carcinoma (OMS Reference, p1001).",
            "About 300,000 new cases a year worldwide, two-thirds in developing countries; 45,000 deaths a year in India (p1001).",
            "Indian oral cancer is gingivo-buccal: buccal mucosa, lower alveolus and retromolar trigone, from chewed tobacco and areca nut (p1001).",
            "Tobacco and alcohol are the two most important risk factors and act together (p1002-p1003).",
            "Nitrosamines from nicotine are the main carcinogens; 40 or more cigarettes a day gives 5-7 times risk (p1002).",
        ],
        "In India look at the gingivobuccal sulcus first: that is where the quid rests and where the cancer starts.",
        (
            ["Discuss the etiology, clinical features, staging and management of oral cancer."],
            ["Anatomical subsites of oral cancer.", "Gingivo-buccal cancer.", "Role of tobacco and alcohol.", "HPV and oral cancer."],
            ["What proportion are squamous cell carcinomas?", "Name the high risk HPV types.", "What is paan made of?"],
        ),
        [
            ("Introduction and Histological Origins", """(`OMS Reference` [p1001])

- The oral cavity is the commonest head and neck site for primary malignant tumours, and oral cancer is a leading cause of cancer morbidity and mortality in India (habits, poverty, lack of education, poor access to care).
- Malignancies may be epithelial or mesenchymal.

| Tissue of origin | Tumour |
|---|---|
| Oral epithelium and terminal salivary ducts | Squamous cell carcinoma |
| Minor salivary glands | Salivary tumours |
| Melanocytes of the basal layer | Malignant melanoma |
| Cartilage, bone, muscle, fibrous tissue, fat | Sarcomas (the source lists osteosarcoma, chondroma, chondrosarcoma) |
| Lymphoid tissue | Lymphoma |

"Oral cancer" is nearly synonymous with squamous cell carcinoma, which forms **92%** of primary oral malignancies."""),
            ("Incidence", """(`OMS Reference` [p1001])

- About **300,000** new cases a year worldwide; **two-thirds** in developing countries, mostly the Indian subcontinent, where they are up to **20%** of all cancers.
- Most present with locally advanced disease (stage III and IV), with 5 year survival of **20-50%**.
- **145,000** deaths worldwide and **45,000** in India each year.
- Two broad groups: tongue and floor of mouth cancers; buccal mucosa and alveolus cancers. The West (smoked tobacco, alcohol) sees more tongue and floor; India (chewed tobacco, areca nut) sees buccal mucosa, lower alveolus and retromolar trigone: the **gingivo-buccal cancers**, the "Indian oral cancer"."""),
            ("Anatomical Subsites (Fig. 48.1)", """(`OMS Reference` [p1001-p1002])

| Subsite | Extent |
|---|---|
| Lip mucosa | From the vermilion border; only the surface contacting the opposing lip |
| Buccal mucosa | Inner lining of cheeks and lips from the lip contact line to the alveolar ridge attachment and pterygomandibular raphe |
| Lower alveolar ridge | From the buccal gutter attachment to the free mucosa of the floor; posteriorly to the ascending ramus |
| Upper alveolar ridge | From the upper gutter attachment to the junction of the hard palate |
| Retromolar trigone | Over the ascending ramus from behind the last molar to the apex by the maxillary tuberosity |
| Floor of mouth | Semilunar, over mylohyoid and hyoglossus, from lower ridge to undersurface of tongue; posterior limit base of anterior tonsillar pillar |
| Hard palate | Semilunar area inside the upper ridge over the palatine processes |
| Anterior two-thirds of tongue | Mobile tongue in front of the circumvallate papillae to the floor junction |"""),
            ("Etiology: Tobacco and Alcohol", """(`OMS Reference` [p1002-p1003])

- Case control and cohort studies: **tobacco and alcohol** are the two most important factors.
- **Tobacco:** nitrosamines derived from nicotine are the main carcinogens. Smoking 40 or more cigarettes a day gives **5-7 times** the risk of a non-smoker. Type, curing (bidi) and method (reverse smoking) matter.
- **Paan (betel quid):** betel nut and lime in a betel leaf, with tobacco, catechu and spices; induces leukoplakia that can transform. Areca nut is implicated in oral submucous fibrosis.
- **Alcohol:** irritant or solvent that eases penetration of other carcinogens; may suppress DNA repair after nitrosamine exposure.
- **Synergism:** combined use enhances the harm of both."""),
            ("Etiology: Viruses, Dental Factors and Genetics", """(`OMS Reference` [p1003])

- **HPV-16 and HPV-18** can transform epithelial cells; predominant in oropharyngeal cancer, also implicated in oral cancer.
- **Poor hygiene and chronic trauma:** sharp teeth, ill fitting dentures, sharp crowns and bridges.
- These act through altered growth control and cell-environment interaction, leading to invasion and metastasis. Genes involved: **oncogenes, tumour suppressor genes, DNA repair genes and apoptosis genes**. Imbalance increases proliferation or reduces apoptosis; unrepaired DNA accumulates abnormalities and cancer develops."""),
        ],
        [("Indian versus Western pattern", ["Point", "India", "West"], [["Habit", "Chewed tobacco, areca nut", "Smoked tobacco, alcohol"], ["Main sites", "Buccal mucosa, lower alveolus, retromolar", "Tongue, floor of mouth"]])],
        "the eight subsites of the oral cavity on an open mouth diagram.",
        [
            ("Proportion of oral malignancies that are SCC?", "92%"),
            ("New cases per year worldwide?", "About 300,000"),
            ("Deaths per year in India?", "45,000"),
            ("What is the Indian oral cancer?", "Gingivo-buccal cancer"),
            ("Name the oral cavity subsites.", "Lip, buccal mucosa, upper and lower alveolar ridges, retromolar trigone, floor of mouth, hard palate, anterior two-thirds of tongue"),
            ("Two main etiological factors?", "Tobacco and alcohol"),
            ("Main carcinogen in tobacco?", "Nitrosamines"),
            ("Risk with 40 or more cigarettes daily?", "5-7 times"),
            ("How does alcohol act?", "Irritant and solvent; may impair DNA repair"),
            ("Which HPV types?", "16 and 18"),
            ("Name dental factors.", "Sharp teeth, ill fitting dentures, sharp crowns, poor hygiene"),
            ("Which gene groups are involved?", "Oncogenes, tumour suppressors, DNA repair, apoptosis genes"),
            ("Contents of paan?", "Betel nut, lime, betel leaf, tobacco, catechu, spices"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "onc_ch48_spread",
        "Oral Cancer: Routes of Spread, Clinical Features and Biopsy",
        "13 min read",
        [
            "Spread is by local infiltration, lymphatics and blood (OMS Reference, p1003).",
            "Tongue, floor and alveolus drain first to ipsilateral submandibular, jugulodigastric and middle deep cervical nodes (p1003).",
            "Midline tongue, lip and floor lesions metastasize bilaterally (p1003).",
            "Recent trismus suggests infratemporal fossa invasion; long standing trismus suggests submucous fibrosis (p1004).",
            "Biopsy is the minimum investigation: punch or incisional, not from the edge or necrotic area; no role for scrape cytology (p1004).",
        ],
        "A tooth that loosens without reason, or a socket that will not heal, can be alveolar carcinoma.",
        (
            ["Describe the spread and clinical features of oral squamous cell carcinoma."],
            ["Lymphatic spread of oral cancer.", "Clinical presentation of oral cancer.", "Biopsy in oral cancer."],
            ["Which nodes drain the retromolar trigone?", "Which palsy occurs in advanced tongue cancer?", "Why avoid the edge when biopsying?"],
        ),
        [
            ("Local Spread", """(`OMS Reference` [p1003])

Squamous cell carcinoma spreads by **local infiltration** into:

- Local soft tissues.
- Perineural spaces.
- Vessels (the internal jugular vein is often involved by direct spread from adjacent nodes).
- Bone."""),
            ("Lymphatic and Blood Spread", """(`OMS Reference` [p1003])

**Lindberg (1972):** tumour emboli pass from the primary into deep lymphatics and then regional nodes.

| Primary | First nodes |
|---|---|
| Tongue, floor of mouth, alveolar ridges | Ipsilateral submandibular, jugulodigastric and middle deep cervical ("submaxillary, subdigastric and midjugular" of Lindberg) |
| Retromolar trigone | Submandibular, jugulodigastric, upper and middle deep cervical |
| Lip and tongue | Submental and submandibular |
| Tongue, lip, floor near midline | Bilateral |

- Once in the deep jugular chain, spread is node to node downwards towards the mediastinum.
- Blood borne metastasis gives distant spread. The source places the drainage points above under its blood borne heading; they describe lymphatic drainage (extra note)."""),
            ("Clinical Features", """(`OMS Reference` [p1003-p1004])

- Classically a **non-healing ulcer** with varying pain and occasional bleeding, or an **exophytic growth**, present for weeks to months.
- Ulcers: irregular edge and induration of the underlying tissue.
- Exophytic: cauliflower like irregular or flat; sometimes a submucosal growth with induration.
- Advanced: pain, bleeding, fixity.
- Buccal cancer invading the infratemporal fossa: **recent trismus** (differentiate from long standing trismus of submucous fibrosis).
- Advanced tongue: **hypoglossal palsy**, restricted tongue movement, difficulty in mastication and speech, pooling of saliva, friability and bleeding.
- May present with cervical node metastasis.
- Alveolar lesions near a non-healing extraction socket may show unexplained loosening of teeth."""),
            ("Nutrition", """(`OMS Reference` [p1004])

- Cancer may prevent feeding through mass or trismus.
- Malnutrition impairs wound healing and immunity and reduces tolerance of chemotherapy, radiotherapy and surgery."""),
            ("Biopsy", """(`OMS Reference` [p1004])

- The **minimum investigation** needed for diagnosis.
- **Punch biopsy**, or **incisional** biopsy if largely submucosal.
- Do not take it from the edge (very painful) or from obviously necrotic areas.
- **Scrape cytology has no role** in diagnosing oral squamous cell carcinoma."""),
        ],
        [("Recent versus long standing trismus", ["Point", "Recent", "Long standing"], [["Meaning", "Infratemporal fossa invasion", "Submucous fibrosis"], ["Implication", "Relative inoperability", "Precancerous condition"]])],
        "the lymphatic pathways from each oral subsite to the submental, submandibular and deep cervical nodes.",
        [
            ("Name routes of spread.", "Local, lymphatic, blood"),
            ("Which vein is often invaded?", "Internal jugular"),
            ("First nodes for tongue cancer?", "Submandibular, jugulodigastric, middle deep cervical"),
            ("Which lesions spread bilaterally?", "Midline tongue, lip and floor"),
            ("Who described lymphatic tumour emboli in 1972?", "Lindberg"),
            ("Classical presentation?", "Non-healing ulcer or exophytic growth"),
            ("Sign of infratemporal involvement?", "Recent onset trismus"),
            ("Advanced tongue cancer nerve sign?", "Hypoglossal palsy"),
            ("Minimum investigation?", "Biopsy"),
            ("Type of biopsy?", "Punch or incisional"),
            ("Where not to biopsy?", "Edge and necrotic areas"),
            ("Role of scrape cytology?", "None"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "onc_ch48_staging",
        "Imaging, FNAC and TNM Staging of Oral Cancer",
        "15 min read",
        [
            "Contrast CT with puffed cheek technique is recommended for early mandibular and sinus bone invasion (OMS Reference, p1004).",
            "SPECT has the highest sensitivity (97) for bone but is expensive and not readily available (p1004-p1005).",
            "FNAC diagnoses neck node metastasis; open biopsy is never performed (p1005).",
            "T1 2 cm or less, T2 over 2 and under 4 cm, T3 over 4 cm; T4a and T4b by structures invaded (p1005).",
            "N1 single ipsilateral under 3 cm; N2 3-6 cm, multiple or contralateral; N3 over 6 cm (p1005-p1006).",
        ],
        "Never cut open a neck node to find out what it is: aspirate it, or you seed the field.",
        (
            ["Discuss the investigations and TNM staging of oral cancer."],
            ["TNM staging of oral cancer.", "Imaging for mandibular invasion.", "Role of FNAC."],
            ["Define T4b.", "Define N2c.", "Which imaging is best for tongue lesions?"],
        ),
        [
            ("Imaging: Mandibular Involvement", """(`OMS Reference` [p1004])

- Clinical examination is fairly accurate for early cancers; larger tumours need imaging, because treatment depends on the exact extent into mandible, floor, infratemporal region, tongue base and soft tissue.
- **Orthopantomogram:** shows gross bone involvement only; misses subtle erosion and is unreliable for midline lesions.
- **SPECT:** highest sensitivity, but expensive and not readily available.
- **Contrast CT with puffed cheek technique:** recommended for early mandibular invasion and paranasal sinus bone."""),
            ("Choice of Imaging (Table 48.1)", """(`OMS Reference` [p1005])

| Purpose | Modality |
|---|---|
| Mandibular involvement | Orthopantomogram or CT |
| Soft tissue spread and recurrent tumours | MRI |
| Infratemporal fossa | CT |
| Tongue lesions | MRI |

The running text states that **CT is the modality of choice for soft tissue spread** [p1005], while Table 48.1 gives MRI. **Answer: MRI for soft tissue, CT for bone.**"""),
            ("Accuracy Comparison (Table 48.2)", """(`OMS Reference` [p1005])

| Technique | Number of reports | Specificity (mean) | Sensitivity (mean) |
|---|---|---|---|
| Clinical examination | 9 | 61 | 82 |
| Plain radiography | 18 | 81 | 76 |
| Bone scintigraphy | 15 | 74 | 93 |
| SPECT | 3 | 76 | 97 |
| CT | 7 | 86 | 75 |
| Dentascan | 3 | not given | not given |
| MRI | 4 | 72 | 85 |"""),
            ("Infratemporal Fossa and FNAC", """(`OMS Reference` [p1005])

- Evaluate the infratemporal fossa closely, especially with recent trismus: involvement is a sign of **relative inoperability** because clearance is difficult.
- **FNAC** of neck nodes aids planning. **Open biopsy should never be performed**: it violates the field and can seed cancer."""),
            ("T Staging", """(`OMS Reference` [p1005])

| Stage | Definition |
|---|---|
| Tx | Primary cannot be assessed |
| T0 | No evidence of primary |
| Tis | Carcinoma in situ |
| T1 | 2 cm or less in greatest diameter |
| T2 | More than 2 cm but less than 4 cm |
| T3 | More than 4 cm |
| T4a | Invades cortical bone, deep or extrinsic tongue muscles (genioglossus, hyoglossus, printed "hypoglossus", palatoglossus, styloglossus), maxillary sinus or skin of face |
| T4b | Invades masticator space, pterygoid plates or skull base and/or encases the internal carotid artery |"""),
            ("N and M Staging", """(`OMS Reference` [p1005-p1006])

| Stage | Definition |
|---|---|
| Nx | Cannot be assessed |
| N0 | No regional node metastasis |
| N1 | Single ipsilateral node, less than 3 cm |
| N2a | Single ipsilateral node, more than 3 cm but not more than 6 cm |
| N2b | Multiple ipsilateral nodes, none more than 6 cm |
| N2c | Bilateral or contralateral nodes, none more than 6 cm |
| N3 | Node more than 6 cm |
| Mx | Distant metastasis cannot be assessed |
| M0 | No distant metastasis |
| M1 | Distant metastasis present |"""),
            ("Stage Grouping (Table 48.3)", """(`OMS Reference` [p1005])

| Stage | T, N, M |
|---|---|
| 0 | Tis N0 M0 |
| I | T1 N0 M0 |
| II | T2 N0 M0 |
| III | T3 N0, or T1-T3 N1, M0 |
| IVA (operable) | T4a, or N2, M0 |
| IVB (inoperable) | T4b, or N3, M0 |
| IVC (metastatic) | Any T, any N, M1 |

The table is printed as a shaded grid and prints "Any T any N N1" for IVC, where M1 is clearly meant; the rows above are read from the grid (extra note)."""),
        ],
        [("T4a versus T4b", ["Point", "T4a", "T4b"], [["Structures", "Cortical bone, extrinsic tongue muscles, sinus, skin", "Masticator space, pterygoid plates, skull base, carotid"], ["Operability", "Operable (IVA)", "Inoperable (IVB)"]])],
        "the TNM grid of stages with T down the side and N across the top.",
        [
            ("Recommended imaging for early mandibular invasion?", "Contrast CT with puffed cheek"),
            ("Highest sensitivity for bone?", "SPECT, 97"),
            ("Imaging for tongue lesions?", "MRI"),
            ("Why is OPG limited?", "Misses subtle erosion and midline lesions"),
            ("How are neck nodes sampled?", "FNAC"),
            ("Why no open biopsy of nodes?", "Violates the field and seeds tumour"),
            ("T1?", "2 cm or less"),
            ("T2?", "Over 2 cm, under 4 cm"),
            ("T3?", "Over 4 cm"),
            ("T4b?", "Masticator space, pterygoid plates, skull base or carotid encasement"),
            ("N2c?", "Bilateral or contralateral nodes not over 6 cm"),
            ("N3?", "Over 6 cm"),
            ("Stage IVC?", "Distant metastasis"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "onc_ch48_early",
        "Management of Oral Cancer: Principles, Early Stage, Radiotherapy and Brachytherapy",
        "13 min read",
        [
            "Stage I and II: single modality; III and IVA: combined; IVB and IVC: palliative (OMS Reference, p1006).",
            "Early cancer: surgery and radiotherapy give equal survival, but surgery is the treatment of choice (p1006).",
            "Brachytherapy suits lesions under 3 cm, superficial and away from bone; local control T1 86%, T2 80% (p1006).",
            "Radiotherapy causes xerostomia, caries and osteoradionecrosis and can usually be given only once (p1006).",
            "Postoperative neck radiotherapy: multiple nodes, extracapsular spread, perineural or vascular invasion, residual disease, skull base extension (p1006).",
        ],
        "Keep radiotherapy in reserve: it is usually a single shot, and surgery can be repeated.",
        (
            ["Discuss the principles of management of early oral cancer."],
            ["Brachytherapy.", "Surgery versus radiotherapy in early oral cancer.", "Indications for postoperative radiotherapy."],
            ["Which stages get palliative care?", "Which machines give external beam?", "Who is radiotherapy reserved for?"],
        ),
        [
            ("Principles", """(`OMS Reference` [p1006])

- Treatment affects esthetics and mastication, swallowing and speech.
- **Multimodal team:** oncosurgeons, radiotherapists, medical oncologists, with radiology, pathology, speech therapy, dentistry and physiotherapy.

| Stage | Treatment |
|---|---|
| I and II (early) | Single modality |
| III and IVA (locally advanced, operable) | Combined modality |
| IVB and IVC (inoperable or metastatic) | Palliative radiotherapy or chemotherapy, or symptomatic care if performance status is low |"""),
            ("Early Stage: Surgery or Radiotherapy", """(`OMS Reference` [p1006])

Surgery, radiotherapy or both; **no difference in survival**, though each has specific indications.

| Advantages of surgery | Disadvantages of radiotherapy |
|---|---|
| Simple | Prolonged treatment |
| Fast | Xerostomia, dental caries, osteoradionecrosis |
| No significant cosmetic or functional defects | Usually given only once |
| Repeatable | Not suitable if the lesion involves or is close to bone |
| Cost effective | |

**Surgery is the treatment of choice** for early lesions. Radiotherapy is reserved for those unwilling for surgery, when surgery would cause significant cosmetic or functional defect, or who are unfit for anesthesia."""),
            ("External Beam and Brachytherapy", """(`OMS Reference` [p1006])

- **External beam:** sources outside the patient; telecobalt (gamma rays) or linear accelerators (photons).
- **Brachytherapy:** interstitial radiation through catheters placed across the lesion; spares bone, salivary glands and spinal cord.
- Nodes are under-dosed by brachytherapy alone, so external beam is added when needed.
- Ideal lesion: **less than 3 cm**, superficially invasive, not close to bone.
- Median local control for interstitial implants: **T1 86%, T2 80%**, comparable to surgery."""),
            ("Postoperative Radiotherapy to the Neck", """(`OMS Reference` [p1006])

- Multiple positive neck nodes.
- Extracapsular extension.
- Perivascular or perineural invasion.
- Gross residual disease after surgery.
- Cranial nerve involvement or extension to the skull base, tumour emboli in lymphatics."""),
        ],
        [("External beam versus brachytherapy", ["Point", "External beam", "Brachytherapy"], [["Source", "Outside the patient", "Inside, via catheters"], ["Normal tissue", "More irradiated", "Spared"], ["Nodes", "Can be covered", "Under-dosed"]])],
        "a flowchart of stage to treatment: single modality, combined modality, palliation.",
        [
            ("Treatment of stage I and II?", "Single modality"),
            ("Treatment of III and IVA?", "Combined modality"),
            ("Treatment of IVB and IVC?", "Palliative or symptomatic"),
            ("Treatment of choice in early cancer?", "Surgery"),
            ("Is survival different between surgery and RT?", "No"),
            ("Name RT side effects.", "Xerostomia, caries, osteoradionecrosis"),
            ("External beam machines?", "Telecobalt and linear accelerator"),
            ("Ideal brachytherapy lesion?", "Under 3 cm, superficial, away from bone"),
            ("Local control for T1 and T2 implants?", "86% and 80%"),
            ("Why add external beam?", "Nodes are under-dosed"),
            ("One indication for postoperative RT?", "Extracapsular nodal spread"),
            ("Is perineural invasion an indication?", "Yes"),
        ],
    ),
]
