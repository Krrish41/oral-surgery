# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 13, Orofacial Infections
Chapter 43: Osteomyelitis and Osteoradionecrosis of the Jaw Bones (OMS Reference, PDF pages 904-939), part A

Essay topics in this file:
1. Osteomyelitis of the Jaws: Definition, Predisposing Factors, Pathogenesis, Blood Supply and Microbiology
2. Classification and Staging of Osteomyelitis (Hudson, Vibhagool, Cierny)
3. Acute Pyogenic Osteomyelitis: Etiology and Clinical Features
4. Chronic Osteomyelitis: Clinical Features, Radiographic Findings and Imaging
5. Diagnosis and Conservative Management of Osteomyelitis: Antibiotic Regimens and Complications
6. Hyperbaric Oxygen Therapy in Osteomyelitis and Osteoradionecrosis
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_ch29_principles import _likely

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    {
        "id": "inf_ch43_osteomyelitis_definition_predisposing_pathogenesis_microbiology",
        "title": "Osteomyelitis of the Jaws: Definition, Predisposing Factors, Etiology, Pathogenesis, Blood Supply and Microbiology",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "11 min read",
        "key_points": [
            "Osteomyelitis (Nelaton coined the word in 1834): an inflammatory condition of bone that begins as an infection of the medullary cavity and haversian systems of the cortex and extends to involve the periosteum (OMS Reference, p904).",
            "Predisposing factors: conditions affecting host resistance, compromised vascular integrity and perfusion of the host bone, and virulence of microorganisms (p904).",
            "Etiology: odontogenic infection (commonest), trauma (second leading cause: compound fracture, iatrogenic surgery), orofacial infections (periostitis, infected nodes, peritonsillar abscess) and hematogenous spread (p905).",
            "Only the mandible and the calvarium have myeloid compartments in the craniofacial skeleton; mandibular supply is the inferior alveolar artery, except the coronoid (temporalis vessels), plus a periosteal secondary supply (p905-p906).",
            "Maxillary osteomyelitis is rare: extensive blood supply and collateral flow, porous membranous bone, thin cortical plates and abundant medullary spaces (p906).",
            "Pus increases intramedullary pressure causing vascular collapse, venous stasis and ischemia; sequestrum is necrotic bone separated by granulation tissue, involucrum is the new bone sheath and cloacae the channels through the involucrum (p906).",
            "Established acute osteomyelitis is polymicrobial; aerobic and anaerobic streptococci, Peptostreptococci, Fusobacteria and Bacteroides predominate in tooth-bearing bone, not S. aureus (p906-p907)."
        ],
        "clinical_pearl": "The mandible is the typical site because it has a myeloid cavity and a single dominant arterial supply: pus raises intramedullary pressure, collapses the microcirculation and the ischemic bone becomes a sequestrum, whereas the well-vascularized thin-plated maxilla dissipates pus into soft tissue and sinuses.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Define osteomyelitis. Discuss the etiology, pathogenesis and microbiology of osteomyelitis of the jaws.",
                     "Why is osteomyelitis common in the mandible and rare in the maxilla? Describe the pathogenesis and the formation of sequestrum."],
                    ["Predisposing factors of osteomyelitis of the jaws.",
                     "Blood supply of the mandible and its relation to osteomyelitis.",
                     "Osteomyelitis of the maxilla.",
                     "Sequestrum, involucrum and cloacae.",
                     "Microbiology of osteomyelitis of the jaws."],
                    ["Who coined the word osteomyelitis?",
                     "Define osteomyelitis.",
                     "Which craniofacial bones have a myeloid compartment?",
                     "What is a cloaca?",
                     "Name the second leading cause of osteomyelitis."])
            },
            {
                "title": "2. Introduction, Definition and Predisposing Factors",
                "content": """(`OMS Reference` [p904])

**Word origin:** "osseus" (Latin) bony; "osteon" (Greek) bone; "myelos" marrow; "itis" inflammation. **In 1834, Nelaton first coined the word "osteomyelitis."**

> **Osteomyelitis:** "By definition osteomyelitis (OML) is an inflammation of medullary portion of bone or bone marrow or cancellous bone. However, the process is rarely confined to medulla. It involves cortical bone and periosteum as well. Therefore, OML may be defined as an inflammatory condition of bone that begins as an infection of medullary cavity and haversian systems of the cortex and extends to involve the periosteum of the affected area." (`OMS Reference` [p904])

The inflammation may be **acute, subacute or chronic; localized or involving a larger portion of bone; suppurative or nonsuppurative.** Once a common and dreaded disease (prolonged therapy, disfigurement and dysfunction from loss of jaw bone), its incidence is now less because of **newer antimicrobials, better awareness and better dental health care.** Cases still occur because of (1) **strains of organisms resistant to certain antibiotics** and (2) **more medically handicapped individuals.** It is **an opportunistic disease, as presented by the host to the pathogenic microbe.**

**Predisposing factors:** (1) **conditions affecting host resistance or defences,** (2) **compromised vascular integrity and perfusion** in the host bone (local, regional or systemic), (3) **virulence of microorganisms** (Table 43.1).

- **Conditions altering host defences:** chronic debilitating systemic diseases: **diabetes mellitus, agranulocytosis, leukemia, severe anemia, malnutrition, drug abuse, chronic alcoholism, sickle cell disease, and febrile illnesses such as typhoid.**
- **Conditions altering vascularity of bone:** **therapeutic irradiation, osteoporosis, Paget's disease, fibrous dysplasia, bone malignancy, metallic bone necrosis (mercury, bismuth, arsenic).** An intrinsic and extrinsic vascular component has a more profound influence on onset and resolution.
- **Virulence of organisms:** certain organisms precipitate **thrombi formation by destructive lysosomal enzymes** (Hudson 1993). Lysosomal and enzymatic degradation with **microvascular thrombosis** from pathogen-borne bioactive peptides and chemoattracted leukocytic purulence forms a **protective barrier for the infectious foci,** allowing organisms to proliferate in an enriched host medium protected from host immunity.

**Table 43.1: another group of risk factors (Hudson 1993)** `[p904]`: 1. **Noncompliant patients refractory to health care delivery.** 2. **Systemic, metabolically compromised individuals:** (a) age, (b) malnutrition, (c) immunosuppression, (d) congenital or acquired pathophysiology disrupting the investing soft tissue envelope. 3. **Inaccessibility to health care delivery.**"""
            },
            {
                "title": "3. Etiology and Pathogenesis",
                "content": """(`OMS Reference` [p905])

**Brodie's (sterile) abscess** of long-bone OML is the classic example of this isolational phenomenon, which can occur in OML of tooth-bearing bone to a lesser extent. The process is initiated by **invasion of bacteria into the cancellous bone,** followed by **acute inflammation, hyperemia, increased capillary permeability and infiltration of granulocytes.** **Failure of microcirculation in the cancellous bone is a critical factor.** The infection spreads along the path of least resistance; the area becomes ischemic and bone necrotic, bacteria proliferate because normal blood-borne defenses do not reach the tissue, and OML spreads until stopped by medical and surgical therapy.

**Etiology of osteomyelitis of the jaws**

- **Odontogenic infections:** primarily from **pulpal or periodontal tissues, pericoronitis, infected socket, infected cyst, tumor.**
- **Trauma: the second leading cause:** (a) especially **compound fracture,** (b) **surgery (iatrogenic).**
- **Infections of orofacial regions** from: **periostitis following gingival ulceration, lymph nodes infected from furuncles, lacerations, peritonsillar abscess.**
- **Hematogenous route:** **furuncle on the face, skin wound, upper respiratory tract infection, middle ear infection, mastoiditis, systemic tuberculosis.** The last two groups account for a small percentage.

**Pathogenesis:** initiated from a **contiguous focus of infection or by hematogenous spread.** OML is an infectious process of the **medullary myeloid cavity;** **in the craniofacial skeleton only the mandible and the calvarium have myeloid compartments.** The important factor is **compromise in the blood supply.**"""
            },
            {
                "title": "4. Blood Supply of the Mandible and Osteomyelitis in the Maxilla",
                "content": """(`OMS Reference` [p905-p906]; Figs 43.1, 43.2)

**Blood supply** `[p905-p906]`: (1) **Primary supply:** the **inferior alveolar artery,** except the **coronoid process, supplied by temporalis muscle vessels.** (2) **Secondary supply:** the **periosteal supply,** running parallel to the cortical surface, giving nutrient vessels that penetrate cortex and anastomose with branches of the inferior alveolar artery.

**Venous drainage:** two routes: (1) via the **inferior alveolar vein,** running upwards and joining the **pharyngeal plexus;** (2) running **downwards** to join the **external jugular veins.**

**Waldron (1943):** described mandibular vascular support as **multiple arterial loops from a single major vessel,** rendering a large portion of bone susceptible to necrosis with **infectious thrombosis of the major vessel.**

**Waldvogel (1970)** (as printed "Waldervogel") `[p906]`: vascular channels tend to segregate and act like **"end organs"** because of lack of terminal collateral anastomosis, leading to **vascular plugging by bacteria, microthrombi or both;** when afferent vessels anastomose with medullary channels, venous flow may fall with areas of greater turbulence; there may be reduced host immune defence associated with these channels in calcified tissue.

**Osteomyelitis in the maxilla** `[p906]`: **a true osteomyelitic process does not occur in the maxilla** despite tooth follicles or sinus cavities. It is **rare** because of: (1) **extensive blood supply and significant collateral flow in the midface,** (2) **porous nature of membranous bone,** (3) **thin cortical plates,** (4) **abundant medullary spaces,** which preclude confinement of infection within bone and permit **dissipation of edema and pus into soft tissues and paranasal air sinuses.**"""
            },
            {
                "title": "5. Mechanism of Pus, Sequestrum, Involucrum and Cloacae",
                "content": """(`OMS Reference` [p906])

The process begins with **acute inflammation, hyperemia, increased capillary permeability and granulocyte infiltration.** **Tissue necrosis** occurs as **proteolytic enzymes** are liberated; with destruction of bacteria and vascular thrombosis, **pus forms** (necrotic tissue, dead bacteria and WBCs). Accumulated pus **increases intramedullary pressure,** causing **vascular collapse, venous stasis and ischemia.** Pus travels through **haversian and nutrient canals** and accumulates **beneath the periosteum,** elevating it from the cortex and further reducing vascular supply. **Compression of the neurovascular bundle** accelerates thrombosis, ischemia and infarction, **later resulting in paresthesia and sequestrum formation.**

**Extensive periosteal elevation is seen more frequently in children** (periosteum less firmly bound). If pus continues, the periosteum is penetrated; **mucosal and cutaneous abscesses and fistulae** develop. As host defenses and therapy take effect, the process may become chronic; granulation tissue forms; **new blood vessels cause lysis of bone, separating fragments of necrotic bone (sequestrum) from viable bone.**

- Small sections may be **completely lysed;** larger ones may be isolated by granulation tissue **encased in a sheath of new bone (involucrum).**
- Sequestra may be **revascularized, remain quiescent, or continue chronically infected and require surgical removal.**
- Occasionally the involucrum is penetrated by channels, **cloacae,** through which pus escapes from the sequestrum to an epithelial surface.
- **Radiographically** the bone around the sequestrum appears **less densely mineralized than the sequestrum itself,** because vital bone's vascularity causes relative demineralization; ischemia raises CO2 which, by pH change, **attracts calcium,** so calcium deposition **increases mineralization of the sequestrum.**"""
            },
            {
                "title": "6. Microbiology",
                "content": """(`OMS Reference` [p906-p907])

In the past OML was attributed to skin bacteria: **S. aureus, to a lesser extent S. epidermidis or hemolytic streptococci.** The picture of **S. aureus as primary pathogen does not hold for OML of tooth-bearing bone;** **sinus tract culture results in the jaws are often misleading** because they are contaminated with Staphylococcus organisms.

Most cases are caused by **aerobic streptococci (beta-hemolytic streptococci, Streptococcus viridans), anaerobic streptococci, and other anaerobes such as Peptostreptococci, Fusobacteria and Bacteroides** (Peterson 1999). Sometimes **anaerobic or microaerophilic cocci, gram-negative organisms such as Klebsiella, Pseudomonas and Proteus** are found. **M. tuberculosis, T. pallidum and Actinomyces species produce their respective specific forms of OML.** Established acute OML is usually **polymicrobial:** Streptococci, Bacteroides, Peptostreptococci and Fusobacteria and other opportunistic bacteria. **Marx et al. (1992)** identified **Actinomycoses, Eikenella and Arachnia** as pathogens in some of the more refractory forms. Coccidioides, tuberculous bacilli, Treponema and Klebsiella are also implicated. **The change in bacterial pattern is not because of ecology but attributable to more sophisticated culture methods.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Who coined osteomyelitis, and when?** Nelaton, 1834 `[p904]`.
* **Three predisposing factor groups?** Host resistance, vascular integrity and perfusion, virulence of organisms `[p904]`.
* **Second leading cause?** Trauma: compound fracture and iatrogenic surgery `[p905]`.
* **Which craniofacial bones have a myeloid cavity?** Mandible and calvarium `[p905]`.
* **Coronoid blood supply?** Temporalis muscle vessels `[p905]`.
* **Why is the maxilla spared?** Rich collateral supply, porous bone, thin plates, abundant medullary spaces `[p906]`.
* **Involucrum and cloacae?** New bone sheath; channels through it for pus `[p906]`.
* **Is S. aureus the main pathogen in tooth-bearing bone?** No; streptococci and anaerobes `[p906]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Conditions altering host defences?** *Diabetes, agranulocytosis, leukemia, severe anemia, malnutrition, drug abuse, alcoholism, sickle cell disease, typhoid* `[p904]`.
* **Conditions altering bone vascularity?** *Irradiation, osteoporosis, Paget's disease, fibrous dysplasia, bone malignancy, metallic bone necrosis (mercury, bismuth, arsenic)* `[p904]`.
* **Hematogenous sources?** *Facial furuncle, skin wound, URTI, middle ear infection, mastoiditis, tuberculosis* `[p905]`.
* **Venous drainage of the mandible?** *Inferior alveolar vein to the pharyngeal plexus; downwards to the external jugular* `[p906]`.
* **Waldron 1943?** *Multiple arterial loops from a single major vessel* `[p906]`.
* **Waldvogel 1970?** *Vascular channels act as end organs* `[p906]`.
* **Paresthesia and sequestrum follow?** *Compression of the neurovascular bundle* `[p906]`.
* **Periosteal elevation more in?** *Children* `[p906]`.
* **Why is the sequestrum radiodense?** *Ischemic CO2 and pH change attract calcium* `[p906]`.
* **Misleading culture?** *Sinus tract cultures, contaminated by Staphylococcus* `[p906]`.
* **Specific forms of OML by?** *M. tuberculosis, T. pallidum, Actinomyces* `[p907]`.
* **Refractory pathogens (Marx 1992)?** *Actinomycoses, Eikenella, Arachnia* `[p907]`."""
            },
            {
                "title": "Must-Draw Diagram: Pathogenesis of Osteomyelitis",
                "content": "Draw in exam: a cross-section of the mandible showing the inferior alveolar artery and periosteal supply, the medullary pus, raised intramedullary pressure, subperiosteal pus with elevated periosteum, the sequestrum, involucrum and a cloaca. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Osteomyelitis in the Mandible versus the Maxilla",
                "headers": ["Feature", "Mandible", "Maxilla"],
                "rows": [
                    ["Myeloid compartment", "Present (with the calvarium)", "Absent; true osteomyelitis does not occur"],
                    ["Blood supply", "Inferior alveolar artery (coronoid from temporalis) plus periosteal supply; multiple loops from a single vessel", "Extensive supply with significant collateral flow"],
                    ["Bone", "Dense cortex", "Porous membranous bone, thin cortical plates, abundant medullary spaces"],
                    ["Outcome", "Pus confined, ischemia, sequestrum", "Edema and pus dissipate into soft tissue and paranasal sinuses"],
                    ["Source", "OMS Reference [p905-p906]", ""]
                ]
            }
        ],
        "must_draw": "Draw a mandibular cross-section showing medullary pus, subperiosteal elevation, sequestrum, involucrum and cloaca, with the inferior alveolar and periosteal blood supply.",
        "viva_questions": [
            "Define osteomyelitis. (Answer: An inflammatory condition of bone that begins as an infection of the medullary cavity and haversian systems of the cortex and extends to involve the periosteum of the affected area. [p904])",
            "Why do cases still occur despite antibiotics? (Answer: Resistant strains and more medically handicapped individuals; it is an opportunistic disease. [p904])",
            "List the predisposing factors. (Answer: Conditions affecting host resistance, compromised vascular perfusion of bone, and virulence of microorganisms, plus noncompliance, metabolic compromise and inaccessibility to care (Table 43.1). [p904])",
            "Which systemic conditions lower host defence and which reduce bone vascularity? (Answer: Diabetes, agranulocytosis, leukemia, anemia, malnutrition, drug abuse, alcoholism, sickle cell disease, typhoid; irradiation, osteoporosis, Paget's disease, fibrous dysplasia, bone malignancy, metallic bone necrosis. [p904])",
            "Give the etiology of osteomyelitis of the jaws. (Answer: Odontogenic infection, trauma (compound fracture, iatrogenic), orofacial infections (periostitis, infected nodes, lacerations, peritonsillar abscess) and hematogenous spread. [p905])",
            "Describe the blood supply and venous drainage of the mandible. (Answer: Inferior alveolar artery with the coronoid from temporalis vessels; secondary periosteal supply; veins to the pharyngeal plexus above and the external jugular below. [p905-p906])",
            "State the findings of Waldron and Waldvogel. (Answer: Waldron: multiple arterial loops from a single major vessel make large areas susceptible to necrosis; Waldvogel: vascular channels act as end organs, with plugging by bacteria or microthrombi. [p906])",
            "Why is osteomyelitis rare in the maxilla? (Answer: Extensive blood supply and collateral flow, porous membranous bone, thin cortical plates and abundant medullary spaces. [p906])",
            "Describe the pathogenesis of pus and sequestrum formation. (Answer: Acute inflammation, necrosis, pus, raised intramedullary pressure, vascular collapse, subperiosteal pus through haversian canals, neurovascular compression, paresthesia, sequestrum. [p906])",
            "Define sequestrum, involucrum and cloacae. (Answer: Necrotic bone separated from viable bone; new bone sheath around it; channels through the involucrum for pus escape. [p906])",
            "Why does the sequestrum look denser? (Answer: Ischemia raises CO2 and changes pH, attracting calcium that mineralizes it more than the surrounding vital bone. [p906])",
            "Describe the microbiology of jaw osteomyelitis. (Answer: Mostly aerobic and anaerobic streptococci, Peptostreptococci, Fusobacteria, Bacteroides; sometimes Klebsiella, Pseudomonas, Proteus; specific forms by M. tuberculosis, T. pallidum, Actinomyces; polymicrobial; S. aureus not primary in tooth-bearing bone. [p906-p907])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 2
    {
        "id": "inf_ch43_classification_and_staging_of_osteomyelitis",
        "title": "Classification and Staging of Osteomyelitis: Hudson, Vibhagool and Cierny Systems",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "6 min read",
        "key_points": [
            "Historically accepted classification by clinical course: acute and chronic, with an arbitrary limit of 1 month (Koorbusch, Marx, Mercuri 1992) (OMS Reference, p907).",
            "Vibhagool (1993) by vascular pathogenesis: hematogenous OML; OML secondary to a contiguous focus; OML with or without peripheral vascular disease (p907).",
            "Table 43.3: suppurative (acute, chronic primary and secondary, infantile) versus nonsuppurative (chronic sclerosing focal and diffuse, Garre's, actinomycotic, radiation OML or ORN, specific infective: tuberculosis, syphilis) (p907).",
            "Cierny and Vibhagool staging: anatomic Stages I to IV (medullary, superficial, localized, diffuse), physiological hosts A, B (Bs, Bl) and C (Table 43.4) (p908)."
        ],
        "clinical_pearl": "Anatomic stages run from medullary (Stage I) to diffuse (Stage IV); the host class (A normal, B compromised, C treatment worse than the disease) decides how aggressive treatment should be.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Classify osteomyelitis of the jaws. Describe the staging system of Cierny and Vibhagool.",
                     "Discuss the classification of osteomyelitis according to Hudson and by suppuration."],
                    ["Hudson's classification of osteomyelitis.",
                     "Suppurative and nonsuppurative osteomyelitis.",
                     "Cierny staging of osteomyelitis.",
                     "Host types in osteomyelitis staging."],
                    ["What time limit separates acute from chronic osteomyelitis?",
                     "Name the three types by vascular pathogenesis.",
                     "What is Stage IV diffuse OML?",
                     "What is a Host class C?",
                     "Name two nonsuppurative osteomyelitis types."])
            },
            {
                "title": "2. Classifications",
                "content": """(`OMS Reference` [p907])

- **Historically accepted classification (clinical course):** (A) **acute** and (B) **chronic;** the **arbitrary time limit is 1 month** (Koorbusch et al. 1992; Marx 1992; Mercuri 1992) (Table 43.2).
- **By pathogenesis of altered vascular perfusion (Vibhagool et al. 1993):** three types: **hematogenous OML; OML secondary to a contiguous focus of infection; OML associated with or without peripheral vascular disease.**
- **By presence or absence of suppuration (Table 43.3).**
- **Cierny et al. (1985) and Vibhagool (1993) classification and staging:** based on (i) **anatomic location of the infectious process,** (ii) **physiological status of the host,** (iii) **systemic or local factors affecting immune system, metabolism and local vascularity** (Table 43.4).

**Table 43.2: Hudson's classification of OML of the jaws** `[p907]`

| Group | Forms |
|---|---|
| **A. Acute forms** (suppurative or nonsuppurative) | **a. Contiguous focus:** trauma, surgery, odontogenic infections. **b. Progressive:** burns, sinusitis, vascular insufficiency. **c. Hematogenous (metastatic):** developing skeleton (children) |
| **B. Chronic forms** | **a. Recurrent multifocal:** developing skeleton (children), escalated osteogenic activity (under age 25 years). **b. Garre's:** unique proliferative subperiosteal reaction, developing skeleton (children to young adults). **c. Suppurative or nonsuppurative:** inadequately treated forms, systemically compromised forms, refractory forms (**CROML: chronic refractory OML**). **d. Diffuse sclerosing:** fastidious organisms, compromised host/pathogen interface |

**Table 43.3: suppurative and nonsuppurative OML** `[p907]`

| Suppurative OML | Nonsuppurative OML |
|---|---|
| i. Acute suppurative (pyogenic) OML | i. Chronic sclerosing OML: (a) focal sclerosing, (b) diffuse sclerosing |
| ii. Chronic suppurative (pyogenic) OML: (a) primary, (b) secondary | ii. Garre's sclerosing OML |
| iii. Infantile OML | iii. Actinomycotic OML |
| | iv. Radiation OML (ORN) |
| | v. Specific infective OML: (a) tuberculosis, (b) syphilis |"""
            },
            {
                "title": "3. Table 43.4: Cierny and Vibhagool Classification and Staging",
                "content": """(`OMS Reference` [p908])

| Category | Description |
|---|---|
| **I. Anatomic types** | |
| Stage I: **Medullary OML** | Involves medullary bone without cortical involvement; usually hematogenous |
| Stage II: **Superficial OML** | Less than 2 cm of bony defect without cancellous bone |
| Stage III: **Localized OML** | Less than 2 cm bony defect on radiograph; the defect does not appear to involve both cortices |
| Stage IV: **Diffuse OML** | The defect is less than 2 cm, with pathological fracture, infection and nonunion (as printed) |
| **II. Physiological types** | **A host:** normal host. **B host:** systemic compromise (Bs); local compromise (Bl). **C host:** treatment is worse than the disease |
| **III. Systemic or local factors affecting immune surveillance, metabolism and local vascularity** | **Systemic (Bs):** (i) malnutrition, (ii) renal or hepatic failure, (iii) diabetes mellitus, (iv) chronic hypoxia, (v) immune deficiency or suppression, (vi) malignancy, (vii) extremes of age, (viii) autoimmune disease, (ix) tobacco and alcohol abuse. **Local (Bl):** (i) chronic lymphedema, (ii) venous stasis, (iii) major vessel disease, (iv) arteritis, (v) extensive scarring, (vi) radiation fibrosis, (vii) small vessel disease, (viii) loss of local sensation |"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Acute versus chronic cut-off?** 1 month (arbitrary) `[p907]`.
* **Three vascular types (Vibhagool)?** Hematogenous, contiguous focus, with or without peripheral vascular disease `[p907]`.
* **CROML?** Chronic refractory osteomyelitis `[p907]`.
* **Garre's belongs to?** Chronic forms (proliferative subperiosteal reaction), nonsuppurative `[p907]`.
* **Stage I?** Medullary OML without cortical involvement, usually hematogenous `[p908]`.
* **Host C?** Treatment is worse than the disease `[p908]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Acute contiguous focus causes?** *Trauma, surgery, odontogenic infection* `[p907]`.
* **Progressive acute causes?** *Burns, sinusitis, vascular insufficiency* `[p907]`.
* **Recurrent multifocal OML?** *Children; escalated osteogenic activity under 25 years* `[p907]`.
* **Diffuse sclerosing?** *Fastidious organisms, compromised host/pathogen interface* `[p907]`.
* **Specific infective forms?** *Tuberculosis, syphilis* `[p907]`.
* **Stage II?** *Superficial OML, under 2 cm, no cancellous bone* `[p908]`.
* **Local compromise (Bl) examples?** *Lymphedema, venous stasis, arteritis, scarring, radiation fibrosis, loss of sensation* `[p908]`."""
            },
            {
                "title": "Must-Draw Diagram: Classification of Osteomyelitis",
                "content": "Draw in exam: a tree of acute versus chronic forms and the suppurative versus nonsuppurative split, beside a four-stage anatomic ladder (medullary, superficial, localized, diffuse) with host classes A, B (Bs, Bl) and C. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Suppurative versus Nonsuppurative Osteomyelitis (Table 43.3)",
                "headers": ["Suppurative OML", "Nonsuppurative OML"],
                "rows": [
                    ["Acute suppurative (pyogenic)", "Chronic sclerosing: focal and diffuse"],
                    ["Chronic suppurative (primary, secondary)", "Garre's sclerosing"],
                    ["Infantile", "Actinomycotic; radiation OML (ORN); specific infective (tuberculosis, syphilis)"],
                    ["Source: OMS Reference [p907]", ""]
                ]
            }
        ],
        "must_draw": "Draw the classification tree (acute and chronic; suppurative and nonsuppurative) and the four anatomic stages with host classes.",
        "viva_questions": [
            "What is the historical classification of osteomyelitis? (Answer: Acute and chronic by clinical course, with an arbitrary 1 month limit. [p907])",
            "Classify osteomyelitis by vascular pathogenesis. (Answer: Hematogenous, secondary to a contiguous focus, and associated with or without peripheral vascular disease (Vibhagool 1993). [p907])",
            "Give Hudson's acute forms. (Answer: Contiguous focus (trauma, surgery, odontogenic), progressive (burns, sinusitis, vascular insufficiency), hematogenous in children. [p907])",
            "Give Hudson's chronic forms. (Answer: Recurrent multifocal, Garre's, suppurative or nonsuppurative (including CROML), diffuse sclerosing. [p907])",
            "Classify osteomyelitis by suppuration. (Answer: Suppurative: acute, chronic primary and secondary, infantile; nonsuppurative: chronic sclerosing, Garre's, actinomycotic, radiation, specific tuberculosis and syphilis. [p907])",
            "Describe the anatomic types of the Cierny staging system. (Answer: Stage I medullary, II superficial, III localized, IV diffuse. [p908])",
            "Describe the physiological host types. (Answer: A normal; B systemic (Bs) or local (Bl) compromise; C treatment worse than the disease. [p908])",
            "List the systemic and local factors of the Cierny system. (Answer: Systemic: malnutrition, renal or hepatic failure, diabetes, chronic hypoxia, immune deficiency, malignancy, extremes of age, autoimmune disease, tobacco and alcohol; local: lymphedema, venous stasis, major vessel disease, arteritis, scarring, radiation fibrosis, small vessel disease, loss of sensation. [p908])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 3
    {
        "id": "inf_ch43_acute_pyogenic_osteomyelitis_etiology_clinical_features",
        "title": "Acute Pyogenic Osteomyelitis: Microbiology, Etiology and Clinical Features",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "8 min read",
        "key_points": [
            "Acute pyogenic (suppurative) OML may look like a typical odontogenic infection; it can be localized or widespread with extensive sequestration and possible pathological fracture (OMS Reference, p907).",
            "Commonest organisms in odontogenic OML: Staphylococcus aureus and Streptococcus pyogenes; Vincent's spirochetes and gram-negative bacilli (E. coli) may be present (p907).",
            "Etiology: odontogenic infections, local trauma, peritonsillar abscess, furunculosis, hematogenous infections, infected compounded odontoma (Romer 1955) and compound fractures (p907-p908).",
            "Early cases: high intermittent fever, deep boring pain, intermittent paresthesia or anesthesia of the lower lip (distinguishes it from alveolar abscess), loose percussion-tender teeth, trismus (p908).",
            "Established cases: purulent sinuses, fetid odor, regional lymphadenopathy; moderate leukocytosis, slightly elevated ESR, anemia, albuminuria; radiological changes absent initially (p909)."
        ],
        "clinical_pearl": "Lower lip paresthesia or anesthesia with deep boring pain and loose teeth points to osteomyelitis rather than a simple alveolar abscess, and the radiograph is still normal in the first days.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the etiology, clinical features and laboratory findings of acute osteomyelitis of the jaws.",
                     "Discuss the clinical features of early and established acute suppurative osteomyelitis and the differences in children."],
                    ["Acute suppurative osteomyelitis.",
                     "Hematogenous osteomyelitis of the jaws.",
                     "Clinical features of early osteomyelitis.",
                     "Osteomyelitis in children."],
                    ["Name two organisms of odontogenic osteomyelitis.",
                     "Which sign differentiates osteomyelitis from alveolar abscess?",
                     "Which part of the mandible is commonly involved?",
                     "What are the laboratory findings?",
                     "What complication follows long-term TMJ involvement?"])
            },
            {
                "title": "2. Microbiology and Etiology of Acute Pyogenic OML",
                "content": """(`OMS Reference` [p907-p908])

**Acute pyogenic (suppurative) OML** `[p907]`: may have the appearance of a typical odontogenic infection; it can be **localized and widespread, with extensive sequestration and possible pathological fracture.**

**Microbiology:** caused by pyogenic organisms; in the tooth-bearing area it is **polymicrobial.** The most commonly found organism in odontogenic OML is **Staphylococcus aureus,** also **Streptococcus pyogenes;** **Vincent's spirochetes** and **gram-negative bacilli (E. coli)** may be present.

**Etiology:** (1) odontogenic infections, (2) local traumatic injuries, (3) peritonsillar abscess, (4) furunculosis, (5) hematogenous infections, (6) **infected compounded odontoma (Romer, 1955),** (7) compound fractures of the jaws complicated by OML.

**Odontogenic infections (Figs 43.3A to H)** `[p908]`, the common local cause: **periapical disease secondary to pulp pathosis; periodontal disease; pericoronitis of long duration; infected odontogenic cyst; infection of an extraction wound or fracture site.**

- **Local traumatic injuries:** (a) **injuries of the gingiva,** usually insignificant but serious in patients with low resistance (Ivy and Cook 1942); (b) **instruments used for extraction of teeth.**
- **Peritonsillar abscess:** reported as a cause of OML of the **ascending ramus.**
- **Furunculosis** of skin: a rare cause (Hoenig et al. 1931).
- **Hematogenous infection:** may cause **multiple sites;** organisms enter through a minor skin wound, upper respiratory tract infection or middle ear infection. Predisposing: **undernourished children, lowered resistance, generalized diseases (diabetes, leukemia, agranulocytosis), acute illnesses (influenza, measles, scarlet fever, pertussis, pneumonia).** Blair et al. (1931) reported cases after tonsillitis, measles and diphtheria; Galli (1926) a case of OML of the maxilla with renal complication. With newer antibiotics hematogenous spread is not commonly seen."""
            },
            {
                "title": "3. Clinical Features: Early and Established Cases",
                "content": """(`OMS Reference` [p908-p909])

**Occurrence:** in adults more common in the **mandible:** alveolar process, angle, posterior ramus and coronoid process. OML of the **condyle is reportedly rare** (Linsey 1953).

**A. Early cases** `[p908]`

- **Generalized constitutional symptoms:** high intermittent fever, malaise, nausea, vomiting, anorexia.
- **Deep seated, boring, continuous intense pain** in the affected area.
- **Intermittent paresthesia or anesthesia of the lower lip,** which **helps to differentiate this from alveolar abscess.**
- **Facial cellulitis or indurated swelling** of moderate size, confined to the periosteal envelope and contents: (i) **thrombosis of inferior alveolar vasa nervorum,** (ii) **rise in pressure from edema in the inferior alveolar canal,** (iii) **teeth tender to percussion and loose,** and **trismus.**
- **In children:** (i) fulminating, (ii) severe and serious, (iii) involvement of maxilla or mandible, (iv) complicated by **unerupted developing tooth buds,** which become necrotic and act as foreign bodies, prolonging the disease.
- **Long-term TMJ involvement** can cause **ankylosis of the TMJ** and affect growth and development of the facial structures `[p909]`.
- **Laboratory studies:** mild leukocytosis (PMNL) and albuminuria.

**B. Established cases** `[p909]`

- Deep pain, malaise, fever, dehydration, anorexia.
- Teeth in the area loosen and are percussion-sensitive.
- **Purulent discharge through sinuses:** (a) intraorally around the gingival sulcus or through the buccal vestibule, (b) extraorally through cutaneous fistulae.
- **Fetid odor** often present; trismus may be present; dehydration, acidosis and toxemia; **regional lymphadenopathy** usually present.
- **Laboratory:** **moderate leukocytosis (PMNL), slightly elevated ESR, anemia, albuminuria.** Blood cultures, wound culture and sensitivity, CBC and peaks and troughs of any antimicrobial should be assessed regularly. **Radiological changes are absent initially.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Commonest organisms in odontogenic OML?** Staphylococcus aureus and Streptococcus pyogenes `[p907]`.
* **Infected compounded odontoma reported by?** Romer, 1955 `[p907]`.
* **Sign differentiating OML from alveolar abscess?** Intermittent lower lip paresthesia or anesthesia `[p908]`.
* **Why paresthesia?** Thrombosis of vasa nervorum and edema pressure in the inferior alveolar canal `[p908]`.
* **Rare site?** Condyle `[p908]`.
* **Radiological changes?** Absent initially `[p909]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Mandibular sites in adults?** *Alveolar process, angle, posterior ramus, coronoid* `[p908]`.
* **Early constitutional signs?** *High intermittent fever, malaise, nausea, vomiting, anorexia* `[p908]`.
* **Children?** *Fulminating; unerupted tooth buds become necrotic foreign bodies* `[p908]`.
* **TMJ involvement long term?** *Ankylosis and growth disturbance* `[p909]`.
* **Early labs?** *Mild leukocytosis and albuminuria* `[p909]`.
* **Established labs?** *Moderate leukocytosis, slight ESR rise, anemia, albuminuria* `[p909]`.
* **Fistulae?** *Intraoral (sulcus, vestibule) and extraoral cutaneous* `[p909]`."""
            },
            {
                "title": "Must-Draw Diagram: Etiology and Features of Acute Osteomyelitis",
                "content": "Draw in exam: a box of causes (odontogenic, trauma, peritonsillar abscess, furuncle, hematogenous, infected odontoma, compound fracture) feeding a mandible with the inferior alveolar canal, plus lists of early and established features. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Early versus Established Acute Osteomyelitis",
                "headers": ["Feature", "Early", "Established"],
                "rows": [
                    ["Pain", "Deep boring, continuous, intense", "Deep pain"],
                    ["Nerve", "Intermittent lower lip paresthesia or anesthesia", "Not listed"],
                    ["Discharge", "None; indurated swelling", "Purulent sinuses, intraoral and extraoral; fetid odor"],
                    ["Laboratory", "Mild leukocytosis, albuminuria", "Moderate leukocytosis, slight ESR rise, anemia, albuminuria"],
                    ["Radiograph", "Absent changes", "Absent initially"],
                    ["Source", "OMS Reference [p908]", "OMS Reference [p909]"]
                ]
            }
        ],
        "must_draw": "Draw a box of etiologies of acute osteomyelitis and the early and established clinical features.",
        "viva_questions": [
            "Describe acute pyogenic osteomyelitis. (Answer: May look like a typical odontogenic infection; localized or widespread with extensive sequestration and possible pathological fracture; polymicrobial, S. aureus and S. pyogenes commonest. [p907])",
            "List the etiology. (Answer: Odontogenic infection, local trauma, peritonsillar abscess, furunculosis, hematogenous infection, infected compounded odontoma, compound fractures. [p907])",
            "List the odontogenic causes. (Answer: Periapical disease from pulp pathosis, periodontal disease, long-standing pericoronitis, infected odontogenic cyst, infected extraction wound or fracture site. [p908])",
            "Describe hematogenous osteomyelitis. (Answer: Multiple sites; entry via skin wound, URTI or middle ear infection; predisposed by undernutrition, low resistance, diabetes, leukemia, agranulocytosis and acute illnesses; uncommon now. [p908])",
            "Describe the early clinical features. (Answer: High intermittent fever, malaise, nausea, vomiting, anorexia; deep boring pain; lower lip paresthesia or anesthesia; indurated swelling; tender loose teeth; trismus. [p908])",
            "How does it differ in children? (Answer: Fulminating and severe, involves maxilla or mandible, complicated by necrotic unerupted tooth buds acting as foreign bodies. [p908])",
            "What are the features of established cases? (Answer: Deep pain, fever, dehydration, loose teeth, purulent intraoral and extraoral sinuses, fetid odor, trismus, acidosis, toxemia, regional lymphadenopathy. [p909])",
            "Which laboratory studies are done? (Answer: Leukocyte count, ESR, anemia, albuminuria, blood and wound culture and sensitivity, CBC and antimicrobial levels. [p909])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 4
    {
        "id": "inf_ch43_chronic_osteomyelitis_radiographic_findings_and_imaging",
        "title": "Chronic Osteomyelitis: Clinical Features, Radiographic Findings and Imaging (CT, Radioisotope, PET)",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "10 min read",
        "key_points": [
            "Chronic OML is primary (less virulent organisms) or secondary (after acute OML that was not eradicated); pain is minimal with nonhealing wounds, draining fistulae, wooden bone, mandibular enlargement and possible pathological fracture (OMS Reference, p909).",
            "Radiographic changes appear only 3 weeks after onset; 30-60% of mineralized bone must be destroyed, requiring a minimum of 4-8 days (p909-p910).",
            "Early: widening of marrow spaces and Volkmann's canals gives a mottled appearance; established: moth-eaten appearance; later sequestrum (sclerosed, highly calcified) and involucrum (onion skin laminated, fingerprint or orange-peel) (p910-p911).",
            "Worth (1969): scattered destruction with moth-eaten appearance; sequestra with involucrum separated by radiolucency; stippled densifications by subperiosteal new bone (p911-p912).",
            "PET shows bone change as early as 3 days after onset; Tc-99m bone scanning has poor resolution; CT shows cortical disruptions (p912-p913).",
            "Diagnosis: presence of sequestra; suppuration in the tooth-bearing area not responding to debridement; regional or systemic compromise (p913)."
        ],
        "clinical_pearl": "A normal radiograph in the first week does not exclude osteomyelitis: 30-60% of the mineral must be lost before changes show, so diagnosis rests on history and clinical features, while PET detects change within 3 days.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the radiographic features of osteomyelitis of the mandible, with the role of advanced imaging.",
                     "Discuss the clinical features, diagnosis and imaging of chronic osteomyelitis of the jaws."],
                    ["Radiographic features of osteomyelitis.",
                     "Sequestrum and involucrum on radiographs.",
                     "Worth's radiographic classification.",
                     "Role of PET and bone scan in osteomyelitis.",
                     "Chronic osteomyelitis: clinical features."],
                    ["When do radiographic changes appear?",
                     "What is the moth-eaten appearance?",
                     "Describe an onion skin appearance.",
                     "What percentage of bone loss is needed for radiographic change?",
                     "Which imaging detects osteomyelitis earliest?"])
            },
            {
                "title": "2. Chronic Osteomyelitis: Types and Clinical Features",
                "content": """(`OMS Reference` [p909])

Chronic OML is (a) **primary,** resulting from **less virulent organisms,** or (b) **secondary,** occurring **after acute OML when treatment did not eliminate the infection** (Figs 43.4A and B).

**Clinical features usually limited to:** (1) **pain and tenderness: the pain is minimal;** (2) **nonhealing bony and overlying soft tissue wounds** with induration; (3) **intraoral or extraoral draining fistulae;** (4) **thickened or "wooden" character of bone;** (5) **enlargement of the mandible** from deposition of subperiosteal new bone; (6) **pathological fractures** may occur (Figs 43.5A to C); (7) **sterile abscess (Brodie's abscess), common to long bones, is rare in jaws;** (8) teeth in the area loosen and are sensitive to palpation and percussion."""
            },
            {
                "title": "3. Radiographic Findings",
                "content": """(`OMS Reference` [p909-p912])

**A. Conventional radiography:** changes occur only **3 weeks after initiation** of OML `[p909]`. **30 to 60% of mineralized bone must be destroyed** before significant radiographic change, requiring a **minimum of 4 to 8 days** after onset of acute OML; in early stages **history and clinical features are the sole data** for diagnosis `[p910]`.

| Stage | Appearance |
|---|---|
| **Early** | **Widening of marrow spaces and enlargement of Volkmann's canals,** giving a **"mottled appearance"** `[p910]` |
| **Established** | Granulation tissue between living and dead bone produces irregular radiolucent lines and zones: **"moth-eaten appearance"** `[p911]` |
| **Later** | Cortex involved; an island of cortical bone devitalized by ischemia precipitates ionized calcium; gradual resorption around the periphery of the infarcted area separates a **sequestrum,** which appears **sclerosed and highly calcified (prominent)** with large areas of destruction as radiolucent areas `[p911]` |
| **Involucrum** | Subperiosteal new bone seen as a **fine linear opacity or a series of laminated opacities like an onion skin** parallel to the cortex (lower border; best outlined on the buccal cortex by an **occlusal film**); where new bone is superimposed on jaw, a delicate **"fingerprint" or "orange-peel" appearance.** **Particularly marked in children and adolescents, absent in adults.** Substantial dead cortical fragments may be separated by radiolucent zones and displaced `[p911]` |

Sequestra are often prevented from spontaneous discharge through a sinus by the enveloping involucrum, lying in granulation tissue and pus between the involucrum and surviving mandible: **risk of pathological fracture** `[p911]`.

**Worth (1969): once OML is well established, radiographs show one of these sets** `[p911-p912]` (Figs 43.6 to 43.9):

1. **Scattered areas of bone destruction** separated by variable distances: increased radiolucency, uniform or patchy; **moth-eaten** from enlarged medullary spaces and widened Volkmann's canals.
2. **Bone destruction of varied extent with "sequestra"** having a trabecular pattern and marrow spaces; a sheath of new bone, **"involucrum,"** often separated from the sequestra by a zone of radiolucency (the radiopaque areas inside the radiolucency are unresorbed bone islands, the sequestrum).
3. **Stippled or granular densifications** of bone caused by subperiosteal deposition of new bone obscuring intrinsic bone structure, or deposition on existing trabeculae at the expense of marrow spaces (Fig. 43.10)."""
            },
            {
                "title": "4. Specialized Imaging",
                "content": """(`OMS Reference` [p912-p913])

- **Computerized tomography (CT):** a more definitive picture of calcified tissue involvement, especially **disruptions of cortical plates** `[p912]`.
- **Radioisotope scanning:** **Tc-99m methylene diphosphonate bone scanning** can identify occult areas and margins of calcified tissue involvement; because of **poor resolution** it has not proved effective `[p913]`.
- **Positron emission tomography (PET)** with radioisotopes of physiologically active compounds such as **glucose, ammonia and fluoride** shows greater promise in mapping metabolic activity. **Changes in the bone are seen as early as 3 days after onset.** Advantages: (a) confirms the diagnosis of very early OML, (b) allows early interceptive antibiotic and supportive therapy, (c) can prevent the typical fulminating disease, (d) useful in chronic OML for deciding the duration of antibiotics: **negative evidence indicates that bone activity has ceased and supports discontinuing therapy,** (e) in early symptoms suggesting relapse, a positive scan allows immediate resumption of therapy.

**Diagnosis** `[p913]` is made on: (1) **presence of sequestra,** (2) **areas of suppuration in the tooth-bearing area of the jaw not responding to debridement and conservative therapy,** (3) **regional or systemic compromise of immune response, microvascular decompensation, or both.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Primary versus secondary chronic OML?** Less virulent organisms versus after inadequately treated acute OML `[p909]`.
* **Chronic features?** Minimal pain, nonhealing wounds, fistulae, wooden bone, mandibular enlargement `[p909]`.
* **Radiographs change after?** 3 weeks; 30-60% mineral loss, 4-8 days minimum `[p909-p910]`.
* **Early sign?** Mottled appearance (widened marrow spaces, Volkmann's canals) `[p910]`.
* **Established sign?** Moth-eaten appearance `[p911]`.
* **Involucrum sign?** Onion skin laminations; fingerprint or orange-peel `[p911]`.
* **Involucrum in adults?** Absent; marked in children and adolescents `[p911]`.
* **Earliest imaging?** PET, within 3 days `[p913]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Brodie's abscess in jaws?** *Rare* `[p909]`.
* **Best view for buccal cortex new bone?** *Occlusal film* `[p911]`.
* **Sequestrum looks?** *Sclerosed, highly calcified* `[p911]`.
* **Risk when the sequestrum is trapped?** *Pathological fracture* `[p911]`.
* **Worth year?** *1969* `[p911]`.
* **CT adds?** *Cortical plate disruptions* `[p912]`.
* **Bone scan agent?** *Tc-99m methylene diphosphonate; poor resolution* `[p913]`.
* **PET compounds?** *Glucose, ammonia, fluoride* `[p913]`.
* **Negative PET means?** *Bone activity ceased; supports stopping antibiotics* `[p913]`.
* **Diagnosis rests on?** *Sequestra, nonresponding suppuration, compromised host* `[p913]`."""
            },
            {
                "title": "Must-Draw Diagram: Radiographic Evolution of Osteomyelitis",
                "content": "Draw in exam: a timeline of the mandible from normal, through mottled (widened marrow spaces), moth-eaten, sequestrum with involucrum (onion skin) and radiolucent separation, to stippled subperiosteal densifications. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Sequestrum versus Involucrum on Radiographs",
                "headers": ["Feature", "Sequestrum", "Involucrum"],
                "rows": [
                    ["Nature", "Devitalized, infarcted bone separated by resorption", "Subperiosteal new bone sheath"],
                    ["Appearance", "Sclerosed, highly calcified, prominent; trabecular pattern retained", "Fine linear opacity or laminated onion skin; fingerprint or orange-peel"],
                    ["Age", "Any age", "Marked in children and adolescents, absent in adults"],
                    ["Relation", "Lies in granulation tissue and pus", "Encloses sequestrum; separated by a radiolucent zone; may be perforated by cloacae"],
                    ["Source", "OMS Reference [p911]", ""]
                ]
            }
        ],
        "must_draw": "Draw the radiographic evolution of osteomyelitis from mottled and moth-eaten bone to sequestrum and involucrum.",
        "viva_questions": [
            "Define primary and secondary chronic osteomyelitis. (Answer: Primary from less virulent organisms; secondary after acute OML where treatment failed to eliminate infection. [p909])",
            "List the clinical features of chronic osteomyelitis. (Answer: Minimal pain, nonhealing wounds with induration, draining fistulae, wooden bone, mandibular enlargement by subperiosteal bone, pathological fracture, loose tender teeth. [p909])",
            "When do radiographic changes appear and why? (Answer: About 3 weeks; 30-60% of mineralized bone must be destroyed, at least 4-8 days after onset. [p909-p910])",
            "Describe the early and established radiographic appearances. (Answer: Early mottled from widened marrow spaces and Volkmann's canals; established moth-eaten from granulation between living and dead bone. [p910-p911])",
            "Describe the radiographic sequestrum. (Answer: An infarcted cortical island separated by peripheral resorption; sclerosed, highly calcified and prominent. [p911])",
            "Describe the involucrum. (Answer: Subperiosteal new bone seen as linear or laminated onion-skin opacities, fingerprint or orange-peel, marked in children and absent in adults. [p911])",
            "State Worth's three radiographic patterns. (Answer: Scattered moth-eaten destruction; sequestra with involucrum separated by radiolucency; stippled densifications from subperiosteal new bone. [p911-p912])",
            "What is the role of CT, radioisotope scan and PET? (Answer: CT shows cortical disruption; Tc-99m scan finds occult areas but has poor resolution; PET shows change from day 3 and guides antibiotic duration and relapse. [p912-p913])",
            "On what basis is the diagnosis of osteomyelitis made? (Answer: Sequestra, suppuration in the tooth-bearing area unresponsive to debridement, and regional or systemic immune or microvascular compromise. [p913])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 5
    {
        "id": "inf_ch43_diagnosis_conservative_management_antibiotic_regimens_complications",
        "title": "Management of Osteomyelitis: Principles, Conservative Treatment, Antibiotic Regimens and Complications",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "11 min read",
        "key_points": [
            "Goal of management: attenuate and eradicate proliferating organisms, promote healing and re-establish vascular permeability; principles: early diagnosis, culture and sensitivity, prompt adequate antibiotics, pain control, proper surgery, reconstruction (OMS Reference, p913).",
            "Marx (1992) Table 43.5: disrupt foci, debride, culture, drain and irrigate, empiric antibiotics by Gram stain, stabilize calcified tissue, adjuncts for microvascular reperfusion (trephination, decortication, vascular flaps, HBO), reconstruction (p913).",
            "Penicillin remains the time-honoured empiric choice: aqueous penicillin 2 million units IV 4-hourly or oxacillin 1 g IV 4-hourly, then penicillin V 500 mg with dicloxacillin 250 mg orally 4-hourly for 2-4 weeks after 48-72 hours asymptomatic (p914).",
            "Allergy: clindamycin 300-600 mg orally 6-hourly, cephalosporin 250-500 mg 6-hourly (cefazolin 500 mg 8-hourly or cephalexin 500 mg 6-hourly), erythromycin (p914).",
            "Complications: squamous cell carcinoma in 0.2-1.5%, discontinuity defects and progressive diffuse sclerosis (p914-p915)."
        ],
        "clinical_pearl": "Penicillin is the empirical first choice; clindamycin diffuses well into bone but is bacteriostatic and causes pseudomembranous colitis, cephalosporins give broad coverage that raises resistance and superinfection, and erythromycin is bacteriostatic with rapidly resistant strains.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Discuss the management of osteomyelitis of the jaws, with the antibiotic regimens and complications.",
                     "Describe the conservative management of acute and chronic osteomyelitis of the mandible."],
                    ["Antibiotic therapy of osteomyelitis.",
                     "Marx's treatment guidelines for osteomyelitis.",
                     "Why is clindamycin not the first choice in osteomyelitis?",
                     "Complications of osteomyelitis of the jaws.",
                     "Recovery of osteomyelitis (principles of management)."],
                    ["What are the principles of successful treatment?",
                     "Name the first-line antibiotic regimen.",
                     "What is the incidence of malignant change in chronic osteomyelitis?",
                     "How long does tuberculous and actinomycotic osteomyelitis need treatment?",
                     "Why are cephalosporins not first choice?"])
            },
            {
                "title": "2. Treatment Guidelines and Principles",
                "content": """(`OMS Reference` [p913])

**Treatment** measures are the same for acute and chronic OML. Where soft tissues cannot be closed without leaving dead space, or because of rigid fibrosis, the wound may be packed with **2-inch ribbon gauze soaked with Whitehead's varnish.** **Necrotic but unsequestrectomized bone** has a **dirty-white** cortex; living cortical bone has a **yellowish hue** and **shows tiny red bleeding spots on cut surfaces.** **Chronic external sinuses require irrigation.**

**Resection:** rarely required; when the **full thickness of a segment is involved and conservative approach has failed,** resect, elevating only the soft tissue related to the necrotic bone to avoid devitalizing the adjoining cortex. **Secondary bone grafting** when the wound has healed completely and is free of infection.

**The goal:** (i) **attenuate and eradicate proliferating pathological organisms,** (ii) **promote healing,** (iii) **re-establish vascular permeability.**

**Successful treatment principles:** (1) **early diagnosis,** (2) **bacterial culture and sensitivity testing,** (3) **adequate, appropriate and prompt antibiotic therapy,** (4) **adequate pain control,** (5) **proper surgical intervention,** (6) **reconstruction, where indicated.**

**Table 43.5: treatment guidelines for acute or chronic OML (Marx 1992)** `[p913]`

1. **Disrupt infectious foci.**
2. **Debride any foreign bodies, necrotic tissue or sequestra.**
3. **Culture and identify specific pathogens** for eventual definitive antibiotic treatment.
4. **Drain and irrigate the region.**
5. **Begin empiric antibiotics based on Gram stain.**
6. **Stabilize calcified tissue regionally.**
7. **Consider adjunctive treatments to enhance microvascular reperfusion:** (a) trephination, (b) decortication (may be done during debridement), (c) vascular flaps (muscle), (d) **hyperbaric oxygen (HBO) therapy.**
8. **Reconstruction** as necessary following resolution of infection.

**Management** comprises **(A) conservative treatment** and **(B) surgical treatment.** Surgical modalities are adjuncts to medical treatment: (1) extraction of offending teeth, (2) incision and drainage, (3) continuous or intermittent indwelling closed catheter irrigation, (4) sequestrectomy and saucerization, decortication, (5) resection with immediate or delayed bone graft reconstruction, (6) postoperative care `[p913]`."""
            },
            {
                "title": "3. Conservative Management",
                "content": """(`OMS Reference` [p913-p914])

**A. Conservative management includes:** (1) **complete bed rest,** (2) **supportive therapy,** (3) **hydration,** (4) **blood transfusion,** (5) **control of pain,** (6) **IV antimicrobial agents,** (7) **postoperative care,** (8) **hyperbaric oxygen (HBO) therapy,** (9) **special treatment for specific needs** `[p913]`.

- **Complete bed rest.**
- **Supportive therapy:** nutritional support with a **high protein, high caloric diet and adequate multivitamins.**
- **Dehydration:** hydrate orally or with IV fluids.
- **Blood transfusion** if RBCs and hemoglobin are low.
- **Control of pain** with analgesics; sedation may be used to keep the patient comfortable and allow sleep.
- **IV antimicrobial agents:** **penicillin remains the time-honoured empiric antibiotic of choice** (Vibhagool 1993), since streptococci and penicillin-sensitive anaerobes are frequently involved. Antibiotics of value: **penicillins, penicillinase-resistant penicillins, clindamycin, cephalosporins, erythromycins;** newer effective agents: **metronidazole, clindamycin, ticarcillin, clavulanic acid, cephalosporins, vancomycin in combination, fluoroquinolones.**
- Experimentally **prostaglandin-inhibiting salicylate therapy** (Dekel and Francis 1981) to diminish osteolytic destruction.
- Hudson (1993) described ways to augment host immune response at the site: (1) **intra-arterial antibiotic therapy,** (2) **local implantation of antibiotic-saturated beads** (Nakajima 1977; Goodell 1986), (3) **HBO therapy.**"""
            },
            {
                "title": "4. Recommended Antibiotic Regimens",
                "content": """(`OMS Reference` [p914])

| Regimen | Details |
|---|---|
| **Regimen I (first choice, empirical): Penicillin** | **Aqueous penicillin 2 million units IV 4-hourly,** or **oxacillin 1 g IV 4-hourly.** When asymptomatic for **48 to 72 hours,** switch to **penicillin V orally 500 mg 4-hourly with dicloxacillin 250 mg orally 4-hourly for 2 to 4 weeks** |
| **Regimen II: by culture and sensitivity** | **Penicillinase-resistant penicillins:** oxacillin, cloxacillin, dicloxacillin or flucloxacillin |
| **Penicillin allergy, in order of preference** | (i) **Clindamycin 300-600 mg orally 6-hourly;** (ii) **cephalosporin 250-500 mg orally 6-hourly:** (a) cefazolin 500 mg 8-hourly or (b) cephalexin 500 mg 6-hourly; (iii) **erythromycin 2 g IV 6-hourly, then 500 mg orally 6-hourly** |

- **Second choice, clindamycin:** effective against **penicillinase-producing staphylococci, streptococci and anaerobes including Bacteroides;** it **diffuses widely in bone.** Not first choice because it is **bacteriostatic and causes diarrhea due to pseudomembranous colitis.**
- **Third choice, cefazolin or cephalexin:** effective against most cocci including penicillinase-producing staphylococci and gram-negative aerobic bacilli (**E. coli, Klebsiella, Proteus**). Not first choice because (i) **moderately effective against anaerobes** and (ii) **broad spectrum coverage increases complications (resistance, superinfection).**
- **Fourth choice, erythromycin:** not first choice because it is (i) **bacteriostatic** and (ii) **rapidly develops resistant strains.**

Dose and duration depend on the severity and response; with **disruption of the organized foci and potent, sustained, penetrating bactericidal therapy,** most suppurative and nonsuppurative OML resolve rapidly.

**Special treatment for specific needs:** **anemia, diabetes mellitus and malnutrition** need specific treatment. **Specific infective chronic forms** (tuberculosis, syphilis, actinomycosis) are managed as chronic OML plus their appropriate medications: **tuberculosis may require therapy for up to a year, actinomycosis 2-3 months.**"""
            },
            {
                "title": "5. Complications",
                "content": """(`OMS Reference` [p914-p915])

1. **Neoplastic transformation:** with chronic OML, **neoplastic conversion of inflammatory metaplasia to squamous cell carcinoma;** the reported incidence is **0.2 to 1.5%.**
2. **Discontinuity defects:** (a) **spontaneous** or (b) **surgically induced,** necessitating **jaw reconstruction** once infection is resolved (Figs 43.11A to D).
3. **Progressive diffuse sclerosis:** involves the **medullary and cortical portions** of the maxillofacial skeleton, especially the mandible, over time.

(Other sequelae mentioned elsewhere in the chapter: pathological fracture and TMJ ankylosis `[p909, p911]`.)"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Goal of management?** Eradicate organisms, promote healing, re-establish vascular permeability `[p913]`.
* **Empiric antibiotic of choice?** Penicillin `[p914]`.
* **First regimen?** Aqueous penicillin 2 million units IV 4-hourly or oxacillin 1 g IV 4-hourly, then oral penicillin V with dicloxacillin 2-4 weeks `[p914]`.
* **Why is clindamycin not first?** Bacteriostatic; pseudomembranous colitis `[p914]`.
* **Why not cephalosporins first?** Moderate anaerobic activity, resistance and superinfection `[p914]`.
* **Malignant change?** 0.2-1.5% squamous cell carcinoma `[p914]`.
* **TB and actinomycosis duration?** Up to a year; 2-3 months `[p914]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Packing for dead space?** *2-inch ribbon gauze with Whitehead's varnish* `[p913]`.
* **Cortex colors?** *Dirty-white (necrotic) versus yellowish with bleeding spots (vital)* `[p913]`.
* **Secondary grafting when?** *Wound healed and free of infection* `[p913]`.
* **Conservative components?** *Bed rest, nutrition, hydration, transfusion, analgesia, IV antibiotics, HBO, special needs* `[p913]`.
* **Switch to oral when?** *Asymptomatic for 48-72 hours* `[p914]`.
* **Allergy order?** *Clindamycin, cephalosporin, erythromycin* `[p914]`.
* **Clindamycin dose?** *300-600 mg orally 6-hourly* `[p914]`.
* **Cefazolin and cephalexin?** *500 mg 8-hourly; 500 mg 6-hourly* `[p914]`.
* **Erythromycin?** *2 g IV 6-hourly then 500 mg orally 6-hourly* `[p914]`.
* **Experimental drug?** *Prostaglandin-inhibiting salicylates* `[p914]`.
* **Hudson immune-augmenting methods?** *Intra-arterial antibiotics, antibiotic beads, HBO* `[p914]`."""
            },
            {
                "title": "Must-Draw Diagram: Management Algorithm of Osteomyelitis",
                "content": "Draw in exam: a flow chart of Marx's eight steps (disrupt foci, debride, culture, drain, empiric antibiotics, stabilize bone, adjuncts including HBO, reconstruction) beside the antibiotic choice ladder. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Antibiotic Choice in Osteomyelitis of the Jaws",
                "headers": ["Choice", "Drug and dose", "Reason for rank"],
                "rows": [
                    ["First", "Aqueous penicillin 2 million units IV 4-hourly or oxacillin 1 g IV 4-hourly, then penicillin V 500 mg plus dicloxacillin 250 mg orally 4-hourly for 2-4 weeks", "Streptococci and penicillin-sensitive anaerobes frequent; empiric drug of choice"],
                    ["Second", "Clindamycin 300-600 mg orally 6-hourly", "Wide diffusion in bone; bacteriostatic, pseudomembranous colitis"],
                    ["Third", "Cefazolin 500 mg 8-hourly or cephalexin 500 mg 6-hourly", "Covers cocci and gram-negative bacilli; moderate anaerobic cover; resistance and superinfection"],
                    ["Fourth", "Erythromycin 2 g IV 6-hourly then 500 mg orally 6-hourly", "Bacteriostatic; rapid resistance"],
                    ["Source", "OMS Reference [p914]", ""]
                ]
            }
        ],
        "must_draw": "Draw Marx's eight-step treatment flow chart and the antibiotic choice ladder for osteomyelitis.",
        "viva_questions": [
            "What are the principles of successful treatment of osteomyelitis? (Answer: Early diagnosis, culture and sensitivity, adequate prompt antibiotics, pain control, proper surgical intervention and reconstruction where indicated. [p913])",
            "State Marx's treatment guidelines (Table 43.5). (Answer: Disrupt foci, debride, culture, drain and irrigate, empiric antibiotics by Gram stain, stabilize calcified tissue, adjuncts for reperfusion (trephination, decortication, vascular flaps, HBO), then reconstruction. [p913])",
            "How do you recognize necrotic from vital cortex? (Answer: Necrotic is dirty-white; vital is yellowish with tiny red bleeding spots when cut. [p913])",
            "List the conservative measures. (Answer: Bed rest, nutrition with high protein and multivitamins, hydration, transfusion, analgesia, IV antimicrobials, postoperative care, HBO, specific treatment for systemic needs. [p913-p914])",
            "Which antibiotics are effective in osteomyelitis? (Answer: Penicillins, penicillinase-resistant penicillins, clindamycin, cephalosporins, erythromycins; newer metronidazole, ticarcillin, clavulanic acid, vancomycin, fluoroquinolones. [p914])",
            "Describe Regimen I. (Answer: Aqueous penicillin 2 million units IV 4-hourly or oxacillin 1 g IV 4-hourly; after 48-72 hours asymptomatic, penicillin V 500 mg with dicloxacillin 250 mg orally 4-hourly for 2-4 weeks. [p914])",
            "Describe Regimen II and the penicillin-allergy options. (Answer: Penicillinase-resistant penicillins by culture; for allergy clindamycin, then cephalosporin (cefazolin or cephalexin), then erythromycin. [p914])",
            "Why are clindamycin, cephalosporins and erythromycin not first choice? (Answer: Clindamycin is bacteriostatic with pseudomembranous colitis; cephalosporins give moderate anaerobic cover and broad spectrum complications; erythromycin is bacteriostatic and resistance develops fast. [p914])",
            "Which special measures apply to specific infective forms? (Answer: Tuberculosis, syphilis and actinomycosis are treated like chronic OML plus specific drugs; tuberculosis up to a year, actinomycosis 2-3 months. [p914])",
            "List the complications of jaw osteomyelitis. (Answer: Squamous cell carcinoma in 0.2-1.5%, spontaneous or surgical discontinuity defects, progressive diffuse sclerosis; also pathological fracture and TMJ ankylosis. [p914-p915])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 6
    {
        "id": "inf_ch43_hyperbaric_oxygen_therapy_in_osteomyelitis_and_orn",
        "title": "Hyperbaric Oxygen Therapy in Osteomyelitis and Osteoradionecrosis: Principle, Protocols, Contraindications and Complications",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "9 min read",
        "key_points": [
            "HBO: intermittent, usually daily inhalation of 100% humidified oxygen above one atmosphere absolute pressure; each dive 90 minutes, 5 days/week for 30, 60 or more dives, monoplace chamber at 2.4 ATA (OMS Reference, p915).",
            "Actions: more dissolved plasma oxygen, reversal of hypoxia, angiogenesis, enhanced leukocyte killing, toxic oxygen free radicals against anaerobes, exotoxins rendered inert (p915).",
            "Hart and Mainous (1976) and Marx (1983): 2 ATA for a total of 60 sessions (120 hours) or until asymptomatic; Marx ORN protocol 30 dives, then 60, with further 20 dives 10 weeks after resection (p916).",
            "Patients with neoplastic disease should not be treated with HBO (Laskin 1999) (p916).",
            "Contraindications include pneumothorax, severe COPD, optic neuritis, acute viral infection, congenital spherocytosis, uncontrolled seizures, URTI, uncontrolled fever, pregnancy (questionable), psychiatric problems, prior thoracic or ear surgery and malignant disease (p916)."
        ],
        "clinical_pearl": "HBO acts through hypoxia reversal and angiogenesis rather than direct antibacterial action alone; it is an adjunct that often removes the need for surgery, but it is contraindicated in neoplastic disease because the raised oxygen tension stimulates cell proliferation.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Discuss hyperbaric oxygen therapy in osteomyelitis and osteoradionecrosis of the jaws.",
                     "Describe the mechanism, protocols, contraindications and complications of HBO therapy."],
                    ["Hyperbaric oxygen therapy.",
                     "Marx protocol of HBO in osteoradionecrosis.",
                     "Contraindications of hyperbaric oxygen.",
                     "Complications of HBO therapy.",
                     "Antioxidant supplementary therapy."],
                    ["Define hyperbaric oxygen therapy.",
                     "What is the usual pressure and length of a dive?",
                     "Why is HBO contraindicated in neoplastic disease?",
                     "Name two complications of HBO.",
                     "Which drugs control reperfusion injury?"])
            },
            {
                "title": "2. Principle and Mechanism",
                "content": """(`OMS Reference` [p915-p916]; Fig. 43.12)

> **Hyperbaric oxygen (HBO) therapy:** "Hyperbaric oxygen therapy involves the **intermittent, usually daily, inhalation of 100% humidified oxygen under pressure,** greater than one atmospheric absolute pressure (ATA)." `[p915]`

The patient is placed in a chamber; oxygen is given by mask or hood. **Each "dive" is 90 minutes;** treatment is given **5 days/week for 30, 60 or more dives in a monoplace chamber at 2.4 ATA for 90 minutes while breathing 100% oxygen twice daily** `[p915]`.

HBO has emerged as (i) **a potent alternative to surgical reperfusion** and (ii) **an adjunctive enhancement to the host immune response,** used in OML and **osteoradionecrosis (ORN).** It **increases the dose of oxygen dissolved in plasma and delivered to tissues,** reduces hypoxia in affected tissue and **stimulates angiogenesis** in hypovascular tissue; regular periodic elevation of oxygen **enhances the phagocytic ability of leukocytes, stimulates fibroblast growth, increases collagen formation and promotes new capillaries.**

**Five beneficial actions** `[p915]`:

1. **Enhancement of lysosomal degradation** potential of polymorphonuclear leukocytes and oxygen radicals (formation of these enzymes is decreased in hypoxic environments such as OML).
2. **Free radicals of oxygen are toxic to many pathogenic anaerobes** (bactericidal).
3. **Many exotoxins** liberated by microorganisms **are rendered inert** by elevated partial pressure of oxygen.
4. **Tissue hypoxia is intermittently reversed,** mimicking tissue level during wound healing.
5. **Positive enhancement of neoangiogenesis** in the aerobic portion of the proliferative phase of wound healing.

The beneficial effects presumably result from **an increased vascular supply, increased O2 perfusion to ischemic areas of infection, and bactericidal or bacteriostatic action of increased O2 levels** (Bornside 1967; Gottlieb and Pakman 1968). Adequate tissue oxygen tension also facilitates **fibroblast proliferation, new capillary formation (Hunt 1975), osteogenesis (Makley 1967; Penttinen 1971) and optimal PMN function (Mandell 1974).** The therapeutic and detrimental effects result from (i) **mechanical effects of increased pressure** and (ii) **physiological effects of hyperoxia** (Grim 1990); improved oxygenation comes from increased arterial oxygen tension and dissolved plasma oxygen; there is also **vasoconstriction of arteries related to the degree of pressure** (Ricci and Calogero 1988) `[p915-p916]`.

**Clinical effects** `[p916]`: aids healing of draining sinuses, improves osteogenesis in lytic areas, reduces destruction of bone and soft tissue, **sequestra undergo rapid dissolution without suppuration,** and healing frequently eliminates the need for surgery."""
            },
            {
                "title": "3. Clinical Protocols",
                "content": """(`OMS Reference` [p916])

- **Hart and Mainous (1976) and Marx (1983):** **2 ATA of O2 for a total of 60 sessions (120 hours),** or until asymptomatic and the defects are closed. Patients with **ORN receive a second course 6 months later, consisting of 22 hours daily.**
- **Mansfield et al. (1981):** a modified regimen **alternating 100% O2 with intermittent O2 followed by air** to avoid possible oxygen toxicity (Hendricks 1977).
- **Marx (1983b) protocol for ORN, three stages:**
    - **Stage 1: 30 initial dives.** If clinical improvement is definite, a **full course of 60 dives** is completed. Otherwise **sequestrectomy** is done and then **30 additional dives.**
    - If **wound dehiscence,** **resection** is done and **60 dives** are completed; then **20 additional dives 10 weeks after resection,** in preparation for **bone graft reconstruction.**
    - Patients with **pathological fracture, orocutaneous fistula and resorption of the inferior border** are given an **initial 30 dives before resection.**
- **Due to the effects of increased O2 tension on cell mitosis and proliferation, patients with known neoplastic disease should not be treated with HBO** (Laskin 1999)."""
            },
            {
                "title": "4. Antioxidant Therapy, Contraindications and Complications",
                "content": """(`OMS Reference` [p916])

**Antioxidation supplementary therapy:** Marx (1992) described cellular respiration and the **superoxide dismutase** scavenging ability of most aerobic organisms. Periods of sustained **ischemia and hypoxia followed by reperfusion** allow reperfusion injury; the **xanthine oxidase** pathway liberates superoxide radicals. Control (appreciated in soft tissue flap transfer and organ transplantation) uses **(i) allopurinol,** which blocks xanthine reduction, and **(ii) tocopherol (vitamin E)** antioxidant supplementation.

**Contraindications** (HBO Committee of the Undersea Medical Society; Fisher 1988; Marx 1985): (i) **pneumothorax,** (ii) **severe chronic obstructive pulmonary disease,** (iii) **optic neuritis,** (iv) **acute viral infection,** (v) **congenital spherocytosis,** (vi) **uncontrolled acute seizure disorders,** (vii) **upper respiratory tract infection,** (viii) **uncontrolled high fever,** (ix) **pregnancy (questionable),** (x) **psychiatric problems,** (xi) **history of prior thoracic or ear surgery,** (xii) **malignant disease.**

**Potential complications** (Gabb and Robbin 1987; Wirjosemito and Touhey 1988; Giebfried 1986): (i) Eustachian tube dysfunction, (ii) tympanic membrane rupture, (iii) **oxygen toxicity,** (iv) ear, sinus or tooth pain, (v) **decompression sickness,** (vi) **pneumothorax,** (vii) **arterial gas embolism,** (viii) **nitrogen emboli to CNS, lung or joints,** (ix) middle ear hemorrhage, (x) deafness, (xi) changes in vision, (xii) certain hemolytic anemias, (xiii) **fire hazard,** (xiv) nausea, fatigue, claustrophobia, (xv) equipment malfunction. These are **rare;** toxic effects of oxygen in the CNS, eye, liver and tracheobronchial tree are reported."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **What is HBO?** Intermittent inhalation of 100% humidified oxygen above 1 ATA `[p915]`.
* **Typical regimen?** 90-minute dives, 5 days/week, 30 to 60 or more dives, 2.4 ATA monoplace `[p915]`.
* **Hart and Mainous protocol?** 2 ATA for 60 sessions (120 hours) `[p916]`.
* **Marx ORN protocol?** 30 dives, then 60 if improving; resection with 60 dives; 20 dives 10 weeks after resection `[p916]`.
* **Why avoid in cancer?** Increased oxygen tension affects cell mitosis and proliferation `[p916]`.
* **Antioxidants?** Allopurinol and tocopherol (vitamin E) `[p916]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Dive length?** *90 minutes* `[p915]`.
* **Pressure in monoplace chamber?** *2.4 ATA* `[p915]`.
* **HBO effect on anaerobes?** *Oxygen free radicals are bactericidal* `[p915]`.
* **HBO effect on exotoxins?** *Rendered inert* `[p915]`.
* **Sequestra under HBO?** *Rapid dissolution without suppuration* `[p916]`.
* **ORN second course?** *6 months later, 22 hours daily* `[p916]`.
* **Mansfield modification?** *Alternate 100% O2 with air to avoid toxicity* `[p916]`.
* **Fracture, fistula, border resorption?** *30 dives before resection* `[p916]`.
* **Complications rare but include?** *Ear barotrauma, oxygen toxicity, decompression sickness, pneumothorax, gas embolism, fire hazard* `[p916]`."""
            },
            {
                "title": "Must-Draw Diagram: Actions and Protocol of HBO",
                "content": "Draw in exam: the five actions of HBO (leukocyte killing, free radical anaerobe kill, inert exotoxins, reversal of hypoxia, neoangiogenesis) beside the Marx ORN protocol flow (30 dives, improve then 60; fail, sequestrectomy plus 30; dehiscence, resection plus 60, then 20 before graft). View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "HBO Protocols (Hart and Mainous; Marx; Mansfield)",
                "headers": ["Protocol", "Details"],
                "rows": [
                    ["Hart and Mainous (1976), Marx (1983)", "2 ATA, 60 sessions (120 hours) or until asymptomatic; ORN: second course 6 months later, 22 hours daily"],
                    ["Marx ORN (1983b)", "30 dives; improving: 60 total; not improving: sequestrectomy then 30 more; dehiscence: resection then 60; 20 more dives 10 weeks after resection before bone graft; fracture, fistula or border resorption: 30 dives before resection"],
                    ["Mansfield (1981)", "Alternate 100% O2 with intermittent O2 followed by air to avoid toxicity"],
                    ["Source", "OMS Reference [p916]"]
                ]
            }
        ],
        "must_draw": "Draw the five actions of HBO and the Marx three-stage ORN protocol.",
        "viva_questions": [
            "Define and describe hyperbaric oxygen therapy. (Answer: Intermittent, usually daily, inhalation of 100% humidified oxygen above 1 ATA; 90-minute dives, 5 days/week, 30-60 or more dives at 2.4 ATA in a monoplace chamber. [p915])",
            "Explain the mechanism of HBO. (Answer: More dissolved plasma oxygen, reversal of hypoxia, angiogenesis, enhanced leukocyte function, fibroblast growth and collagen, bactericidal oxygen radicals, inert exotoxins. [p915])",
            "List the five beneficial aspects of HBO. (Answer: Lysosomal degradation by PMNs, toxic oxygen radicals against anaerobes, inert exotoxins, intermittent reversal of hypoxia, neoangiogenesis. [p915])",
            "What are the clinical effects in osteomyelitis? (Answer: Sinus healing, osteogenesis in lytic areas, less bone and soft tissue destruction, rapid sequestrum dissolution without suppuration, often avoiding surgery. [p916])",
            "Describe the Hart and Mainous protocol. (Answer: 2 ATA for 60 sessions (120 hours) or until asymptomatic and defects closed; ORN patients get a second course after 6 months at 22 hours daily. [p916])",
            "Describe Marx's ORN protocol. (Answer: 30 dives; if improving complete 60; otherwise sequestrectomy and 30 more; dehiscence needs resection and 60 dives, with 20 more dives 10 weeks later before grafting; fracture, fistula or border resorption get 30 dives before resection. [p916])",
            "Why should neoplastic patients not receive HBO? (Answer: Increased oxygen tension affects cell mitosis and proliferation. [p916])",
            "What is antioxidant supplementary therapy? (Answer: Allopurinol (blocks xanthine reduction) and tocopherol to control superoxide reperfusion injury. [p916])",
            "List the contraindications of HBO. (Answer: Pneumothorax, severe COPD, optic neuritis, acute viral infection, congenital spherocytosis, uncontrolled seizures, URTI, uncontrolled fever, pregnancy (questionable), psychiatric problems, previous thoracic or ear surgery, malignancy. [p916])",
            "List the complications of HBO. (Answer: Eustachian tube dysfunction, tympanic membrane rupture, oxygen toxicity, decompression sickness, pneumothorax, gas embolism, nitrogen emboli, middle ear hemorrhage, deafness, vision changes, hemolytic anemias, fire hazard, claustrophobia. [p916])"
        ]
    }
]
