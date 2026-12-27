# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 9, Cysts and Tumors
Chapter 38: Benign Tumors of the Jaw Bones (OMS Reference, PDF pages 692-752), part D

Essay topics in this file:
19. Keratocystic odontogenic tumor: definition, etiology, clinical and radiological features
20. KCOT: histopathology, recurrence, genetics and aspiration
21. KCOT: treatment, Carnoy's solution and recurrence data
22. Basal cell nevus (Gorlin) syndrome and future trends
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cyst_ch37_a import _topic


CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 20
    _topic(
        "cyst_ch38_kcot_features",
        "Keratocystic Odontogenic Tumor: History, Definition, Etiology, Clinical and Radiological Features",
        "13 min read",
        [
            "WHO 2005 reclassified the odontogenic keratocyst as the keratocystic odontogenic tumor (OMS Reference, p739-p740).",
            "5 to 11% of odontogenic lesions; 2nd to 4th decades; males 2:1; about 10% are part of basal cell nevus syndrome (p740).",
            "About 49% involve the mandibular angle; mostly behind the first bicuspid (p740).",
            "Grows along the medulla, so expansion is late; a missing tooth with vital neighbours should raise suspicion (p741).",
            "Radiograph: uni- or multilocular with sclerotic, sometimes scalloped margin; 25 to 40% look like a dentigerous cyst (p742).",
        ],
        "A large lesion with little expansion is the KCOT signature: it travels front to back inside the marrow before the cortex shows anything.",
        (
            ["Discuss the keratocystic odontogenic tumor: etiopathogenesis, clinical features, radiology, histology and management."],
            ["Why was the OKC reclassified as a tumor?", "Differences between KCOT and orthokeratinized odontogenic cyst.", "Radiological features of KCOT."],
            ["Who coined the term keratocyst?", "Commonest site?", "Sources of origin?"],
        ),
        [
            ("Historical Background", """(`OMS Reference` [p739])

| Year | Contributor | Contribution |
|---|---|---|
| 1876 | Mikulicz | First described it as part of a familial condition; called it "Dermoid Cyst" |
| 1926 | Hauer | Term "cholesteatoma" |
| 1945 | Robinson | Popularized "primordial cyst": from primordial odontogenic epithelium (dental lamina or remnants, basal cell hamartias, enamel organ before calcification), found in place of a tooth |
| 1956 | Philipsen | Coined "keratocyst" from the histology; ortho- and parakeratinized variants identified |
| 1963 | Pindborg and Hansen | 30 cases; described the essential features |
| 1967 | Toller | Suggested it might be a benign cystic neoplasm |
| 2005 | WHO | Reclassified as keratocystic odontogenic tumor |

Called keratocyst because the epithelium produces much keratin that fills the lumen; flattened basement membrane and palisaded basal cells are characteristic."""),
            ("Definition and the Case for a Tumor", """(`OMS Reference` [p739-p740])

> **Keratocystic odontogenic tumor:** "Benign uni or multicystic intraosseous tumor of odontogenic origin with characteristic lining of parakeratinized stratified squamous epithelium and potential for aggressive infiltrative behavior." (`OMS Reference` [p740])

WHO recommends KCOT over OKC as it reflects the neoplastic nature.

**Behaves like a tumor:** involves large areas of bone, high recurrence, distinctive histology, dysregulation of the patched (**PTCH**) gene in NBCCS and association with other abnormalities (bifid rib basal cell nevus syndrome); carcinoma arising in KCOT reported.

**Madras and Lapointe (2008):** *behavior*: locally destructive, highly recurrent, infiltrative, aggressive growth potential. *Histopathology*: basal layer budding into connective tissue, abundant suprabasal mitoses, satellite cysts, mural proliferation into cancellous bone."""),
            ("Etiology, Incidence and Site", """(`OMS Reference` [p740])

Generally considered a developmental anomaly from odontogenic epithelium (developmental or neoplastic still debated). Main sources:

- Dental lamina or its remnants.
- Basal cells of the overlying oral mucosa.
- Enamel organ, by degeneration of the stellate reticulum.

- **Incidence:** 5 to 11% of odontogenic lesions; mostly 2nd, 3rd and 4th decades; males to females 2:1.
- About **10%** represent basal cell nevus syndrome (BCNS / NBCCS).
- **Site:** mandible more than maxilla; about **49%** involve the angle, extending into ramus and body; can occur anywhere including midline; majority behind the first bicuspid; anterior maxilla, third molar and antrum also reported."""),
            ("Clinical Features", """(`OMS Reference` [p741-p742])

- Small lesions found by chance on radiographs; free of symptoms until large, even the whole ramus.
- "This is because the primordial odontogenic cystic lesion initially extends in the medullary cavity along the path of least resistance, rather than expanding the cortex and clinically observable expansion of the bone occurs late." (`OMS Reference` [p741])
- Teeth displaced; percussion of overlying teeth dull or hollow; cortex may perforate.
- A **single missing tooth** from the normal series should raise suspicion; adjoining teeth are **vital**.
- **Buccal expansion** common; lingual and palatal rare; large mandibular lesions deflect the neurovascular bundle.
- Infection with pus: **neuropraxia** with lip paresthesia or anesthesia, recovering after drainage; later pain, swelling, discharge.
- Maxillary lesions infect more (antrum) and are found earlier; large ones may displace and destroy the orbital floor with proptosis.
- Multiple KCOTs in children often reflect NBCCS.
- Most characteristic: **high recurrence** (less with orthokeratinized or mixed than parakeratinized)."""),
            ("Radiological Features", """(`OMS Reference` [p742])

- Unilocular or multilocular, almost always a **sclerotic margin**; multilocular ones can be hard to tell from ameloblastoma.
- Most unilocular lesions smooth; some **scalloped** (unequal growth).
- One large with daughter cysts gives a polycystic picture, later fusing into multilocular.
- Buccal expansion with resorption of cortex and perforation in **30% of maxillary and 50% of mandibular** lesions; lingual sometimes.
- Periapical to vital teeth it mimics a **radicular cyst**; around an impeded tooth it looks like a **dentigerous cyst** (25 to 40%).
- Larger lesions with possible perforation need CT."""),
            ("KCOT versus Orthokeratinized Odontogenic Cyst (Tables 38.7 and 38.8)", """(`OMS Reference` [p740-p741])

Cytokeratin, EMA and CEA staining differ; the less aggressive orthokeratinized lesion is named **orthokeratinized odontogenic cyst (OOC)** (Shear, 2002).

| Feature | KCOT | OOC |
|---|---|---|
| Radiolucency | Uni- or multilocular | Unilocular |
| Impacted teeth | 7 to 47% | 50 to 61% |
| Proliferative potential | Higher | Lower |
| Recurrence | High, 12 to 60% | Low, 2% |
| Multiplicity and basal cell carcinoma syndrome | Present | Not observed |
| Surface | Parakeratinized, corrugated | Orthokeratinized with stratum granulosum |
| Basal layer | Well-defined palisaded columnar cells | Cuboidal or flattened, no palisading |
| Basal cell orientation | Away from basement membrane, often intensely basophilic | No particular orientation |"""),
        ],
        [("KCOT versus ameloblastoma clinically", ["Feature", "KCOT", "Ameloblastoma"],
          [["Expansion", "Late; grows along the medulla", "Buccolingual expansion common (80%)"],
           ["Lining", "Parakeratinized, 5 to 8 cells", "Ameloblastic epithelium"],
           ["Treatment", "Enucleation with adjuncts", "Resection with margin"]])],
        "A long anteroposterior radiolucency through body, angle and ramus with little buccal expansion and a scalloped sclerotic margin.",
        [
            ("What does KCOT stand for?", "Keratocystic odontogenic tumor [p739]"),
            ("When was it reclassified and by whom?", "2005, WHO [p740]"),
            ("Who coined the term keratocyst?", "Philipsen, 1956 [p739]"),
            ("Define KCOT.", "Benign uni or multicystic intraosseous odontogenic tumor with a parakeratinized stratified squamous lining and potential for aggressive infiltrative behavior [p740]"),
            ("Which gene is dysregulated?", "PTCH (patched) [p740]"),
            ("Name three sources.", "Dental lamina remnants, oral mucosa basal cells, enamel organ (stellate reticulum degeneration) [p740]"),
            ("Commonest site?", "Mandibular angle, about 49 percent [p740]"),
            ("Why is expansion late?", "It extends first in the medullary cavity along the path of least resistance [p741]"),
            ("Proportion with a dentigerous appearance?", "25 to 40 percent [p742]"),
            ("Recurrence of OOC compared with KCOT?", "About 2 percent against 12 to 60 percent [p740]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 21
    _topic(
        "cyst_ch38_kcot_histology_recurrence",
        "KCOT: Histopathology, Malignant Change, Recurrence, Genetics and Aspiration",
        "12 min read",
        [
            "Thin wall, uniform parakeratinized stratified squamous epithelium 5 to 8 cells thick, no rete pegs, palisaded reversed-polarity basal cells (OMS Reference, p743).",
            "Satellite (daughter) cysts, weak epithelium-connective tissue interface and budding explain recurrence (p743-p744).",
            "Recurrence 2.5 to 62%, mostly in 5 to 7 years, sometimes after 10 (p743).",
            "PTCH loss lets SMO drive proliferation in the sonic hedgehog pathway; 2-hit mechanism with allelic loss at 9q22 (p744).",
            "Aspirate: thick dirty-white odourless keratin; total protein below 4 g/100 mL (p744).",
        ],
        "The aspirate looks like pus but does not smell: keratin squames on the smear and a protein below 4 g per 100 mL settle it.",
        (
            ["Describe the histopathology of KCOT and the reasons for its recurrence."],
            ["Aspiration findings in KCOT.", "Genetics of KCOT.", "Reasons for recurrence of KCOT."],
            ["How thick is the lining?", "What is the tombstone appearance?", "What is loss of heterozygosity?"],
        ),
        [
            ("Histological Features", """(`OMS Reference` [p742-p743])

Thin walled, lined by regular **keratinized stratified squamous epithelium 5 to 8 cell layers** thick, devoid of rete pegs.

- **Parakeratin** (nuclei persist) or **orthokeratin** (nuclei absent). Parakeratinized type recurs much more (the book gives "in 80 to 90% of cases"); both may occur in one cyst; maxillary lesions are generally orthokeratinized.
- Well-defined palisaded polarized basal layer of cuboidal or low columnar cells that **buds** into connective tissue, with increased mitoses.
- Polyhedral, acanthotic stratum spinosum; increased subepithelial collagenolytic activity with little inflammation.
- Infoldings into the wall (**satellite cysts**) plus loss of rete pegs account for recurrence.
- Intense inflammation: epithelium loses keratin, thickens, forms rete pegs or ulcerates.
- Enucleated lining separates easily; capsule thin, usually uninflamed, may hold odontogenic strands, nests and daughter cysts; keratin in the lumen.

**Key features:** thin, collapsed, folded wall; uniform parakeratinized epithelium; narrow corrugated parakeratin; hyperchromatic palisaded basal cells with reversed polarity (**picket fence / tombstone**); no rete ridges; weak epithelial-connective tissue interface; daughter cysts."""),
            ("WHO Criteria and Pindborg-Hansen Features (Tables 38.9 and 38.10)", """(`OMS Reference` [p743])

> **KCOT (WHO, 2001):** "The lesion is characterized by a thin fibrous capsule and a lining of keratinized stratified squamous epithelium, usually about 5-8 cells layer in thickness and generally without rete pegs." (`OMS Reference` [p743])

**Pindborg and Hansen (1963): basic histological features**

1. Thin, uniform lining with little or no rete ridge formation.
2. Palisading cuboidal or columnar hyperchromatic basal cell layer.
3. Thin spinous layer with direct transition from the basal layer.
4. Spinous layer often shows intracellular edema.
5. Keratinization predominantly parakeratotic, may be orthokeratotic.
6. Keratinized inner surface often corrugated.
7. Thin uninflamed cyst wall."""),
            ("Malignant Transformation and Recurrence", """(`OMS Reference` [p743-p744])

- MT is rare but well documented, to **squamous cell carcinoma**. Keratinization alone is nonspecific.
- **Recurrence:** first stressed by Pindborg and Hansen (1963); **2.5 to 62%**, mostly in the first 5 to 7 years, some after 10 years, so long-term follow-up is needed. With NBCCS (Gorlin Goltz) **25 to 65%**.

**Reported reasons**

- Tendency to multiplicity; satellite cysts.
- Very thin fragile lining, portions left behind.
- Intrinsic growth potential of the epithelium (clusters of epithelial islands).
- Cysts arising from basal cells of oral mucosa.
- NBCCS patients form multiple primordial type lesions.

**Brannon (1976), three mechanisms:** incomplete removal of lining; new KCOT from satellite lesions or rests left behind; new KCOT in an adjacent area interpreted as recurrence.

**Voorsmit et al (1981):** lining left behind may give a new lesion; daughter cysts, microcysts and islands in the wall; offshoots of the basal layer of oral epithelium.

Even peripheral KCOTs can recur."""),
            ("Genetics", """(`OMS Reference` [p744])

- **PTCH**, a tumor suppressor gene, is abnormal in NBCCS-associated and sporadic KCOTs.
- Normally PTCH forms a receptor complex with the oncogene **SMO (smoothened)** for the **sonic hedgehog (SHH)** ligand. PTCH binding SMO **inhibits** growth signal; SHH binding PTCH releases the inhibition. Loss of PTCH lets the proliferative effect of SMO predominate.
- **Two-hit mechanism** with allelic loss at **9q22**: first hit a mutation of one allele (dominantly inherited, no phenotypic effect); second hit loss of the other allele (**loss of heterozygosity**), leading to dysregulation of cyclin D1 and p53."""),
            ("Aspiration Biopsy", """(`OMS Reference` [p744])

- Contents: **thick, creamy, dirty-white viscoid keratin** looking like pus but **odourless**.
- Stain the smear for keratin cells.
- Electrophoresis: low protein, high albumin to globulin ratio.
- **Total protein below 4 g/100 mL**, distinguishing it from other cysts.
- Also cholesterol crystals, keratin squames, hyaluronic acid, Rushton bodies, heparin and chondroitin sulphate.
- **Keratocyst antigen (KCA)**, shown by immunofluorescence (Kuusela et al 1982), is absent from other cysts, plasma and saliva."""),
        ],
        [],
        "The KCOT lining: corrugated parakeratin, 5 to 8 cell epithelium, tombstone basal cells, flat interface and a daughter cyst.",
        [
            ("How thick is the KCOT lining?", "5 to 8 cell layers [p743]"),
            ("Are rete pegs present?", "No [p743]"),
            ("Describe the basal layer.", "Palisaded hyperchromatic cuboidal or columnar cells with reversed polarity, picket fence or tombstone [p743]"),
            ("Which keratin variant recurs more?", "Parakeratinized [p743]"),
            ("To which cancer may it transform?", "Squamous cell carcinoma, rarely [p743]"),
            ("Range of recurrence?", "2.5 to 62 percent [p743]"),
            ("Recurrence with NBCCS?", "25 to 65 percent [p744]"),
            ("Who proposed three mechanisms of recurrence?", "Brannon, 1976 [p744]"),
            ("At which locus is allelic loss?", "9q22 [p744]"),
            ("Protein level of the aspirate?", "Below 4 g per 100 mL [p744]"),
            ("What is KCA?", "Keratocyst antigen found only in KCOT fluid [p744]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 22
    _topic(
        "cyst_ch38_kcot_treatment",
        "KCOT: Treatment Modalities, Bramley's Plan, Carnoy's Solution and Recurrence Data",
        "13 min read",
        [
            "No single ideal treatment: options run from decompression and marsupialization to enucleation with adjuncts and resection (OMS Reference, p745).",
            "Bramley: enucleate regular lesions (intraoral or extraoral by access); marginally excise scalloped or small multilocular; resect large multilocular (p746).",
            "Most accepted: enucleation with cryosurgery; enucleation with Carnoy's and excision of attached mucosa; radical excision for multiple recurrences (p746).",
            "Carnoy's penetrates cancellous bone to 1.54 mm in 5 minutes; neurotoxic, protect the nerve; avoid sinus (p746-p747).",
            "Recurrence in one review: resection 0%, peripheral ostectomy with Carnoy's 0%, marsupialization 40% (p748).",
        ],
        "Take the overlying mucosa where the lining is stuck to it: offshoots of the oral basal layer are a likely source of the next KCOT.",
        (
            ["Describe the management of the keratocystic odontogenic tumor. Add a note on Carnoy's solution."],
            ["Carnoy's solution.", "Bramley's surgical guidelines.", "Role of marsupialization in KCOT."],
            ["Composition of Carnoy's solution?", "How deep does it penetrate?", "Which treatment has the lowest recurrence?"],
        ),
        [
            ("Treatment Modalities", """(`OMS Reference` [p744-p745])

The reclassification should motivate correspondingly aggressive management, although success with marsupialization argues against a tumor. Carcinoma arising in KCOT has been reported, and recurrence has even been reported **in a bone graft**. No modality is regarded as ideal:

- Decompression alone (drainage tube).
- Marsupialization alone (pouch).
- Enucleation alone.
- Enucleation with excision of overlying mucosa or soft tissue.
- Enucleation with adjuvant: mechanical curettage, chemical curettage or cryosurgery.
- Decompression then enucleation with or without curettage or adjuvant.
- Resection without continuity defect (peripheral ostectomy).
- Resection with continuity defect (segmental).
- Resection with disarticulation."""),
            ("Adjunctive Therapies and Planning", """(`OMS Reference` [p745])

**Adjuncts to enucleation**

- Chemical cauterization with **Carnoy's** or modified Carnoy's solution.
- **Electrocauterization** for buccal and lingual perforation.
- **Peripheral ostectomy** with rotary bur.
- **Cryotherapy** with liquid nitrogen.
- Carbolic acid (Sun et al 2009): **Multidisciplinary Sequential Treatment (MST):** decompression, enucleation, peripheral ostectomy, cauterizing the bone cavity with carbolic acid.

**Evaluation (Ghali et al 2003):** history, examination, radiographs, differential diagnosis; choose incisional or excisional biopsy; aspiration may help; sample several areas of large lesions; with multiple KCOTs look for basal cell nevus syndrome; CT for large or perforating lesions.

**Points to keep in mind:** size and extent (reported 2 to 15 cm), age, location and vital structures, perforation or soft tissue involvement, unilocular or multilocular, primary or recurrent, time since previous treatment."""),
            ("Marsupialization in KCOT", """(`OMS Reference` [p746])

Marsupialization is **incorrect in principle** because of the high tendency to recur. But Nakamura et al (2002): marsupialization and decompression relieve pressure and allow new bone to fill the defect, saving tooth roots, sinus and inferior alveolar canal, and reduce size before second surgery. More effective in the mandibular body than ramus; the lesion may become less aggressive meanwhile."""),
            ("Bramley's Surgical Guidelines (1971, 1974)", """(`OMS Reference` [p746])

| Lesion | Surgery |
|---|---|
| Small single, regular spherical outline, good access | Intraoral enucleation |
| Larger or less accessible, regular spherical outline | Enucleation by **extraoral** approach; remove all fragments of the thin lining |
| Unilocular with scalloped or loculated periphery; small multilocular | **Marginal excision** keeping the posterior and inferior borders; adherent mucosa or muscle excised with it; close primarily, heal secondarily or fill with hydroxyapatite, autogenous graft, corticocancellous chips or allogenous bone |
| Large multilocular with or without perforation | **Resection** with primary or secondary reconstruction: reconstruction plates (stainless steel, vitallium, titanium), mesh, iliac crest, costochondral or allogenous grafts |

**Stoelinga and Van Hoelst:** conservative approach to large lesions: enucleation, excision of attached overlying mucosa or muscle, careful Carnoy's cauterization; one recurrence in 40 cases over 10 years."""),
            ("Most Accepted Modalities and Follow-up", """(`OMS Reference` [p746])

1. **Enucleation followed by cryosurgery.**
2. **Enucleation followed by Carnoy's cauterization with excision of overlying attached mucosa.**
3. **Radical excision** reserved for multiple recurrent lesions.

Conservative methods are less popular because of the thin friable lining, limited access, surgeon skill and wish to preserve structures. Goals: eliminate recurrence while minimizing morbidity; strict follow-up allows early and smaller second surgery."""),
            ("Carnoy's Solution", """(`OMS Reference` [p746-p747])

- Introduced by **Cutler and Zollinger (1933)**.
- A fixative described as **60% ethanol, 30% chloroform, 10% glacial acetic acid**; also given as **1 g ferric chloride in 24 mL absolute alcohol, 12 mL chloroform and 4 mL glacial acetic acid**.
- Applied directly after enucleation; protein coagulation is thought to limit uptake of the toxic material.
- **Chloroform ban** (carcinogen and reproductive toxin, EPA); **reformulated** (Voorsmit, Morgan 2005): ethanol, ferric chloride, glacial acetic acid without chloroform.
- Penetrates cancellous bone to **1.54 mm in 5 minutes**.
- Used for **3 to 15 minutes** before or usually after enucleation, then washed out.
- Devitalizes and fixes remnant tumor cells by penetration and fixation.
- Recurrence: Stoelinga 2003, 7.8%; Chapelle 2004, 2.5%.
- **Eliminate all bony septa** in multilocular lesions for even application.
- **Avoid near neural structures and the maxillary sinus** (sinus wall necrosis); neurotoxic, **protect the nerve with bone wax**.
- Cure rates of modified solution not available; freshness debated (FDA: usable up to 6 months)."""),
            ("Recurrence Data and Etiology", """(`OMS Reference` [p747-p748])

Review (Kaczmarzyk et al 2012 and Sharif et al) of articles from 1956 to 2010: of 1,568 articles, 168 reached the second round, 14 the third, and two review articles the final round; **108 lesions, six modalities**.

| Treatment | Recurrence as printed |
|---|---|
| Resection | 0% |
| Marsupialization | 40% |
| Enucleation alone | 26.09% |
| Enucleation with Carnoy's solution | 50% |
| Enucleation with peripheral ostectomy (PO) | 18.18% |
| Enucleation with PO and Carnoy's | 0% |
| Overall | 23.15% |

**Possible causes (Brannon 1976; Bell and Dierks 2003; Pitak-Arnnop 2010):** incomplete removal of lining; retained microcysts, satellite cysts or epithelial islands; new lesions from offshoots of oral basal epithelium; adherence of lining to bone or soft tissue after perforation; residual remnants in dentate areas."""),
        ],
        [("Conservative versus aggressive treatment of KCOT", ["Feature", "Conservative", "Aggressive"],
          [["Methods", "Decompression, marsupialization, enucleation", "Peripheral ostectomy, resection"],
           ["Morbidity", "Lower", "Higher"],
           ["Recurrence", "Higher", "Lower"]])],
        "A treatment flow for KCOT by size and outline, from enucleation through marginal excision to resection, with Carnoy's as adjunct.",
        [
            ("Name the adjuncts used with enucleation.", "Carnoy's solution, cryotherapy, peripheral ostectomy, electrocautery, carbolic acid [p745]"),
            ("What is MST?", "Decompression, enucleation, peripheral ostectomy and carbolic acid cautery [p745]"),
            ("Treatment of a small single regular lesion?", "Intraoral enucleation [p746]"),
            ("Treatment of large multilocular lesions?", "Resection with reconstruction [p746]"),
            ("When is radical excision reserved?", "For multiple recurrent lesions [p746]"),
            ("Composition of Carnoy's solution?", "Ethanol 60 percent, chloroform 30 percent, glacial acetic acid 10 percent; ferric chloride in the clinical mixture [p746]"),
            ("Who introduced it?", "Cutler and Zollinger, 1933 [p746]"),
            ("Depth of penetration?", "1.54 mm after 5 minutes [p746]"),
            ("Why remove chloroform?", "It is a carcinogen and reproductive toxin [p746]"),
            ("How is the nerve protected?", "With bone wax [p747]"),
            ("Recurrence after resection in the review?", "0 percent [p748]"),
            ("Overall recurrence in the review?", "23.15 percent [p748]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 23
    _topic(
        "cyst_ch38_basal_cell_nevus_syndrome",
        "Basal Cell Nevus (Gorlin) Syndrome and Future Trends in KCOT",
        "8 min read",
        [
            "Autosomal dominant, equal in sexes; first reported by Jarisch (1894), detailed by Gorlin (1965) (OMS Reference, p748).",
            "Face: frontal and temporoparietal bossing, prominent supraorbital ridges, hypertelorism, mandibular prognathism (p748).",
            "Skeleton: bifid ribs, occult spina bifida, bridged sella, short metacarpals, calcified falx cerebri (p749).",
            "Skin: milia, palmar and plantar dyskeratosis, epidermal cysts, basal cell nevi and carcinomas; multiple KCOTs in about half (p749).",
            "Cyclopamine and other sonic hedgehog antagonists are proposed future treatments (p750-p751).",
        ],
        "In a child or young adult with more than one keratocystic lesion, look at the skin and ask for a chest film and a skull film before you plan jaw surgery.",
        (
            ["Describe the basal cell nevus syndrome."],
            ["Gorlin syndrome.", "Molecular treatment of KCOT."],
            ["Which skull finding is typical?", "Which rib anomaly?", "What is cyclopamine?"],
        ),
        [
            ("Basal Cell Nevus Syndrome: Introduction and Facies", """(`OMS Reference` [p748])

Multiple KCOTs may occur alone or represent the **basal cell nevus syndrome**. First reported by **Jarisch (1894)**; detailed description by **Gorlin (1965)**. Most likely genetic, **autosomal dominant**, equal in both sexes.

**Facies**

- Frontal and temporoparietal bossing.
- Prominent supraorbital ridges in men.
- Hypertelorism.
- Mandibular prognathism."""),
            ("Skeletal, Skin, Jaw and Soft Tissue Features", """(`OMS Reference` [p749-p750])

| System | Features |
|---|---|
| **Skeleton** | Bifid, fused or rudimentary ribs; occult spina bifida; bridging of the sella turcica; short metacarpals; calcification of the falx cerebri |
| **Skin** | Milia around eyes; dyskeratosis of palms and soles; epidermal cysts (mostly hands); basal cell nevi; basal cell carcinomas |
| **Jaws** | Fifty percent may show multiple KCOTs |
| **Soft tissues** | Ovarian fibromata; lipomas |"""),
            ("Future Trends", """(`OMS Reference` [p750-p751])

Genetic studies may reduce or remove the need for aggressive surgery through molecular treatment.

- **Taipale et al (2000):** **cyclopamine**, a plant steroidal alkaloid, inhibits the cellular response to SHH and blocks pathway activation caused by oncogenic mutation: a mechanism-based agent for tumors with excess SHH activity, as in KCOT.
- **Zhang et al (2006):** SHH antagonists could treat KCOT: introducing wild type PTCH, inhibiting SMO with synthetic antagonists and suppressing downstream transcription factors; intralesional injection of SMO protein antagonist has the greatest potential."""),
        ],
        [("Gorlin syndrome versus Gardner syndrome", ["Feature", "Basal cell nevus (Gorlin)", "Gardner"],
          [["Jaw lesion", "Multiple KCOTs", "Multiple osteomas and odontomas"],
           ["Skin", "Basal cell nevi and carcinomas", "Epidermal cysts, fibrous tumors"],
           ["Serious risk", "Skin carcinoma", "Colonic polyp malignancy"],
           ["Inheritance", "Autosomal dominant", "Autosomal dominant"]])],
        "A body map of Gorlin syndrome: face, falx, ribs, hands, skin and multiple jaw lesions.",
        [
            ("Who first reported the syndrome?", "Jarisch, 1894 [p748]"),
            ("Who described it in detail?", "Gorlin, 1965 [p748]"),
            ("Mode of inheritance?", "Autosomal dominant [p748]"),
            ("Name facial features.", "Frontal bossing, hypertelorism, mandibular prognathism [p748]"),
            ("Which rib anomaly is typical?", "Bifid, fused or rudimentary ribs [p749]"),
            ("Which intracranial calcification?", "Falx cerebri [p749]"),
            ("Which skin tumors?", "Basal cell nevi and carcinomas [p749]"),
            ("Which ovarian lesion?", "Ovarian fibromata [p750]"),
            ("What is cyclopamine?", "A plant steroidal alkaloid that inhibits the cellular response to sonic hedgehog [p750]"),
        ],
    ),
]
