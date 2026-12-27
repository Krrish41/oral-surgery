# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 15, Oral Malignancies
Chapter 47: Premalignant Lesions and Conditions (OMS Reference, PDF pages 987-999), part A

1. Definitions, classification and incidence
2. Leukoplakia: clinical and histological features
3. Leukoplakia: management
4. Erythroplakia
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.onc_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "onc_ch47_classification",
        "Premalignant Lesions and Conditions: Definitions, WHO Classification and Risk",
        "9 min read",
        [
            "Premalignant lesion: a morphologically altered tissue in which oral cancer is more likely to occur than its apparently normal counterpart (OMS Reference, p987).",
            "Premalignant condition: a generalized state associated with significantly increased risk of cancer (p987).",
            "Progression of premalignant lesions to invasive squamous cell carcinoma: 2.7-17.5% (p987).",
            "Erythroplakia is more ominous than leukoplakia, up to 50% transformation (p987).",
            "High risk sites (Waldron): floor of mouth, tongue and lip (p987).",
        ],
        "The site changes the management: the same white patch is watched on the buccal mucosa and excised on the floor of the mouth.",
        (
            ["Classify premalignant lesions and conditions of the oral cavity and describe one in detail."],
            ["Premalignant lesion versus premalignant condition.", "High risk sites for oral cancer."],
            ["Define a premalignant condition.", "Name three premalignant lesions.", "Who classified them in 1972?"],
        ),
        [
            ("Introduction", """(`OMS Reference` [p987])

- Oral cancer, predominantly squamous cell carcinoma, is about **3% of all malignancies** and a significant health problem in India and worldwide.
- Certain white lesions (leukoplakias) and some red lesions (erythroplakias) have malignant potential. Changes of the oral mucosa that increase the risk of oral malignancy are called premalignant lesions or conditions.
- Others implicated: palatal lesion of reverse smoking, oral lichen planus, oral submucous fibrosis (OSMF), discoid lupus erythematosus (DLE), dyskeratosis congenita and epidermolysis bullosa.
- Identifying them allows carcinogenesis to be halted at this stage, avoiding the morbidity and mortality of oral cancer."""),
            ("Definitions (WHO, 1972)", """(`OMS Reference` [p987])

The WHO classified oral precancerous or potentially malignant disorders into two groups in 1972.

> **Premalignant lesion:** "a morphologically altered tissue in which oral cancer is more likely to occur than its apparently normal counterpart".

> **Premalignant condition:** "a generalized state associated with significantly increased risk of cancer"."""),
            ("Classification (Table 47.1)", """(`OMS Reference` [p987])

| Precancerous lesion | Precancerous condition |
|---|---|
| Leukoplakia | Oral submucous fibrosis |
| Erythroplakia | Lichen planus |
| Palatal lesions of reverse smokers | Epidermolysis bullosa |
| | Discoid lupus erythematosus |
| | Sideropenic dysphagia (mucosal atrophy with chronic iron deficiency anemia) |

Premalignant lesions are those in which carcinoma may develop. Premalignant conditions carry a risk of carcinoma at some site within the mouth, not necessarily marked by a pre-existing lesion."""),
            ("Incidence and Risk", """(`OMS Reference` [p987])

- Overall progression to invasive squamous cell carcinoma: **2.7-17.5%**.
- Erythroplakia is more ominous than leukoplakia, with transformation as high as **50%**.
- High risk sites for dysplasia and carcinoma in situ (Waldron and colleagues): **floor of mouth, tongue and lip**."""),
            ("Malignant Transformation at a Glance", """(`OMS Reference` [p988-p999])

| Entity | Transformation rate |
|---|---|
| Leukoplakia overall | 3-6% |
| Nodular or speckled leukoplakia | 20% |
| Erythroplakia | Up to 50% |
| Oral submucous fibrosis | About 7-13% |
| Oral lichen planus | About 0.4%, usually atrophic forms |"""),
        ],
        [("Lesion versus condition", ["Point", "Lesion", "Condition"], [["Nature", "Altered tissue at a site", "Generalized state"], ["Cancer site", "In the altered tissue", "Anywhere in the mouth"], ["Examples", "Leukoplakia, erythroplakia", "OSMF, lichen planus"]])],
        "a two column chart of precancerous lesions and precancerous conditions with transformation rates.",
        [
            ("Define premalignant lesion.", "A morphologically altered tissue in which oral cancer is more likely than in its normal counterpart"),
            ("Define premalignant condition.", "A generalized state with significantly increased risk of cancer"),
            ("Which body classified them and when?", "WHO, 1972"),
            ("Name the precancerous lesions.", "Leukoplakia, erythroplakia, palatal lesions of reverse smokers"),
            ("Name the conditions.", "OSMF, lichen planus, epidermolysis bullosa, DLE, sideropenic dysphagia"),
            ("What percentage of malignancies is oral cancer?", "About 3%"),
            ("Overall progression rate?", "2.7-17.5%"),
            ("Which lesion has the highest risk?", "Erythroplakia"),
            ("High risk sites?", "Floor of mouth, tongue, lip"),
            ("Who identified the high risk sites?", "Waldron and colleagues"),
            ("Transformation in OSMF?", "About 7-13%"),
            ("Transformation in lichen planus?", "About 0.4%"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "onc_ch47_leukoplakia",
        "Leukoplakia: Definition, Etiology, Clinical Types and Histopathology",
        "14 min read",
        [
            "WHO: a white patch or plaque that cannot be characterized clinically or pathologically as any other disease and is not associated with any physical or chemical agent except tobacco (OMS Reference, p987).",
            "Tobacco is the commonest cause; chewed forms transform more often than smoked (p987-p988).",
            "Prevalence in India 0.2-4.9%; age 35-45 years; males; buccal and vestibular mucosa (p988).",
            "Transformation 3-6% overall and 20% in nodular or speckled lesions (p988).",
            "Proliferative verrucous leukoplakia: rapid multisite, female, little tobacco, HPV and Candida, high transformation (p989).",
        ],
        "Leukoplakia is a diagnosis of exclusion: it cannot be scraped off and it is not anything else.",
        (
            ["Define leukoplakia. Discuss its etiology, clinical types, histopathology and management."],
            ["Clinical subtypes of leukoplakia.", "Proliferative verrucous leukoplakia.", "Speckled leukoplakia.", "Carcinoma in situ."],
            ["Which form is most common?", "Which signs indicate malignant change?", "What is the differential diagnosis of a white patch?"],
        ),
        [
            ("Definition", """(`OMS Reference` [p987])

The term literally means a "white patch". It is widely regarded as one of the most common precancerous lesions of the oral cavity and cannot be rubbed, dislodged or scraped off easily.

> **Leukoplakia (WHO):** a "white patch or plaque that cannot be characterized clinically or pathologically as any other disease, and which is not associated with any physical or chemical agent except the use of tobacco"."""),
            ("Etiology", """(`OMS Reference` [p987-p988])

- **Tobacco abuse** is the most common factor. Smoking causes more cases than chewing, but transformation is more frequent in chewing related leukoplakia (reported **3-6%**).
- **Local factors:** chronic trauma, alcohol, candidiasis, syphilis, human papilloma and Epstein-Barr virus, electrogalvanism (unlike restorative metals), ultraviolet radiation, xerostomia.
- **Systemic factors:** nutritional deficiency, anemia, endocrine dysfunction."""),
            ("Prevalence and Clinical Manifestations", """(`OMS Reference` [p988])

| Feature | Value |
|---|---|
| Region | Commoner in South-East Asia; India **0.2-4.9%** |
| Age | **35-45 years** |
| Sex | Males more than females |
| Site | Buccal and vestibular mucosa most (habit related); floor of mouth least |

- Mostly asymptomatic and found on routine examination; some notice a white lesion, roughness or thickening.
- **Burning sensation** is a feature of speckled leukoplakia.
- Subtypes: preleukoplakia, homogeneous (most common), verrucous (least common), nodular or speckled, proliferative verrucous (rare), erosive."""),
            ("Clinical Subtypes (Table 47.2)", """(`OMS Reference` [p989])

| Type | Features |
|---|---|
| **Preleukoplakia** | Precursor; prevalence 0.5-4.1%; low malignant potential; grey or greyish white, flat or fissured, indistinct borders |
| **Erosive** | Erosion of the superficial layer is obvious |
| **Homogeneous** | White or brownish white uniform plaque, non-scrapable, distinct borders, "cracked mud or corrugated appearance"; at tobacco contact site; few mm to extensive; loss of elasticity and pliability; loss of papillae on the dorsum of tongue |
| **Verrucous** | At tobacco contact site; white plaque with multiple finger like projections (wrinkled surface); distinct borders; non-scrapable |
| **Nodular or speckled** | At tobacco contact site; mixed red and white: small white keratotic nodules over an atrophic red patch; about 10 mm to extensive; less distinct borders; non-scrapable; higher transformation |
| **Proliferative verrucous** | Special high risk form with nodular or verrucous projections; rapid multisite involvement, female predilection, minimal tobacco association, strong association with HPV and Candida; higher transformation |"""),
            ("Progression and Signs of Malignancy", """(`OMS Reference` [p988])

Long term behaviour may be:

1. Persistence without change.
2. Spontaneous regression, especially when the habit stops.
3. Recurrence.
4. Malignant transformation: **3-6%** overall, **20%** in nodular or speckled lesions.

**Warning signs:** nodular area, ulceration, rolled margins, induration, growth. Long term follow up is essential."""),
            ("Differential Diagnosis and Investigations", """(`OMS Reference` [p988])

**Differential diagnosis:** white sponge nevus, hyperplastic candidiasis, lichen planus, leukoedema, traumatic keratosis.

**Investigations:** exfoliative cytology, brush biopsy, incisional biopsy, excisional biopsy."""),
            ("Histopathology (Box 47.1)", """(`OMS Reference` [p988-p989])

| Grade | Features |
|---|---|
| Hyperkeratosis | Increased ortho or para keratinization of the upper epithelial layer |
| Epithelial dysplasia | Abnormal stratification, drop shaped rete pegs, mitotic figures, altered nuclear-cytoplasmic ratio, pleomorphism, nuclear hyperchromatism |
| Carcinoma in situ | Malignant change within epithelium with intact basement membrane and no connective tissue invasion |

- Clinical appearance does not always predict histology. Homogeneous lesions usually show keratosis, sometimes mild dysplasia; nodular or speckled lesions show varying dysplasia and sometimes frank malignancy."""),
        ],
        [("Homogeneous versus speckled leukoplakia", ["Point", "Homogeneous", "Speckled"], [["Colour", "White, uniform", "Red and white mixed"], ["Burning", "Not typical", "Present"], ["Histology", "Usually keratosis", "Dysplasia, may be carcinoma"], ["Management", "Observe at low risk sites", "Treat"]])],
        "the clinical types of leukoplakia side by side, and the three histological grades with the basement membrane.",
        [
            ("Define leukoplakia (WHO).", "White patch or plaque not characterizable as any other disease and not associated with any agent except tobacco"),
            ("Commonest etiology?", "Tobacco"),
            ("Which tobacco form transforms more?", "Chewed"),
            ("Name local factors.", "Trauma, alcohol, candidiasis, syphilis, HPV, EBV, galvanism, UV, xerostomia"),
            ("Prevalence in India?", "0.2-4.9%"),
            ("Peak age?", "35-45 years"),
            ("Commonest site?", "Buccal and vestibular mucosa"),
            ("Commonest type?", "Homogeneous"),
            ("Type with cracked mud appearance?", "Homogeneous"),
            ("Transformation in speckled type?", "20%"),
            ("Signs of malignancy?", "Nodule, ulceration, rolled margins, induration, growth"),
            ("What is carcinoma in situ?", "Malignant change with intact basement membrane"),
            ("Who gets proliferative verrucous leukoplakia?", "Predominantly females, with little tobacco use"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "onc_ch47_leukoplakia_mx",
        "Management of Leukoplakia: Medical Therapy and Surgical Removal",
        "12 min read",
        [
            "Treatment depends on the risk of malignancy, set by clinical subtype and site (OMS Reference, p989).",
            "Homogeneous lesions away from high risk sites: habit counselling and close observation (p989).",
            "Heterogeneous, high risk site or dysplastic lesions: excise, with long term follow up (p989-p991).",
            "Excision includes a few mm of normal tissue, depth about 2-4 mm (p990).",
            "Vitamin A analogues may give remission but do not prevent dysplasia or malignant transformation (p991).",
        ],
        "Excise with a laser, do not fulgurate: the specimen may hide a focus of invasive carcinoma.",
        (
            ["Discuss the management of oral leukoplakia."],
            ["Medical management of leukoplakia.", "Cryotherapy in leukoplakia.", "Laser excision."],
            ["Which antifungal duration is used?", "What is the depth of excision?", "Name antioxidants used."],
        ),
        [
            ("Principles", """(`OMS Reference` [p989])

- Treatment is dictated by the risk of progression (clinical subtype and site).
- Homogeneous leukoplakia away from high risk sites: habit counselling and close observation.
- Heterogeneous variants and lesions at high risk sites need treatment.

**Options**

1. Patient education and motivation to stop tobacco.
2. Identify and remove predisposing factors.
3. Antifungal agents for **2 weeks** may reduce lesion size.
4. Periodic observation.
5. Increase in size or change in appearance needs biopsy and histology.
6. Dysplasia indicates excision and long term follow up."""),
            ("Algorithm (Flowchart 47.1)", """(`OMS Reference` [p990])

1. Remove the cause: stop tobacco, remove chronic irritation (sharp tooth, ill fitting denture).
2. Decide the clinical and histological subtype.
3. **Homogeneous, buccal or palatal, hyperkeratosis:** no active management, long term follow up.
4. **Speckled or nodular; floor of mouth, lip or tongue; moderate to severe dysplasia or carcinoma in situ:** watch for increase in size, erythema or histological dysplasia.
5. Surgical management, or medical therapy with bleomycin, beta carotene or vitamin A (topical or systemic) to prevent new lesions or cause remission.
6. If medical therapy fails (larger lesion or dysplasia): scalpel excision, laser or cryotherapy."""),
            ("Medical Management", """(`OMS Reference` [p991])

- **Antioxidants:** vitamin A and analogues (tretinoin, isotretinoin, etretinate), beta carotene, vitamin E, lycopene.
- Vitamin A analogues give variable clinical remission but **do not prevent dysplasia or malignant transformation**.
- **Anticancer and other agents:** bleomycin, human fibroblast interferon, fluorouracil."""),
            ("Surgical Management", """(`OMS Reference` [p990-p992])

**Indications:** heterogeneous leukoplakia; high risk sites (floor of mouth, tongue, lip); dysplasia on histopathology.

**Methods:** conventional (knife or electrocautery), laser, cryosurgery. With laser, **excise rather than fulgurate** to give tissue for examination, which may reveal invasive carcinoma.

| Feature | Scalpel excision | Cryotherapy |
|---|---|---|
| Extent or technique | A few mm of normal tissue, depth about 2-4 mm | Repeated cycles: cooling 1.5-2 minutes, thawing 2 minutes |
| Closure | Small: primary; moderate or large: transposition flaps, skin graft, collagen membrane | Not applicable |
| Advantages | Specimen for pathology | No or minimal pain, less bleeding, less scarring |
| Disadvantages | Bleeding, salivary duct or opening damage, scarring and contracture | No tissue for pathology, margin not accurate, oedema and necrosis |"""),
        ],
        [("Excision methods", ["Method", "Tissue for histology", "Note"], [["Scalpel", "Yes", "2-4 mm depth"], ["Laser excision", "Yes", "Do not fulgurate"], ["Cryotherapy", "No", "Margin uncertain"]])],
        "the management flowchart from habit cessation through subtype to observation, medical therapy or excision.",
        [
            ("What dictates treatment?", "Risk of malignancy by subtype and site"),
            ("Homogeneous at low risk site?", "Habit counselling and observation"),
            ("Antifungal duration?", "2 weeks"),
            ("When is biopsy repeated?", "Increase in size or change in appearance"),
            ("Name antioxidants used.", "Vitamin A analogues, beta carotene, vitamin E, lycopene"),
            ("Do vitamin A analogues prevent transformation?", "No"),
            ("Name anticancer agents used.", "Bleomycin, interferon, fluorouracil"),
            ("Surgical indications?", "Heterogeneous, high risk site, dysplasia"),
            ("Depth of excision?", "About 2-4 mm"),
            ("Cryotherapy cycle?", "1.5-2 minutes cooling, 2 minutes thaw"),
            ("Why excise rather than vaporize with laser?", "To obtain tissue for histology"),
            ("How is a large defect closed?", "Mucosal flaps, skin graft, collagen membrane"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "onc_ch47_erythroplakia",
        "Erythroplakia",
        "6 min read",
        [
            "Bright red velvety plaque or patch that cannot be characterized clinically or pathologically as any other disease (OMS Reference, p992).",
            "Rare, about 0.02%; 6th and 7th decade (p992).",
            "Floor of mouth, ventral tongue, soft palate and tonsillar fauces (p992).",
            "Histology ranges from severe dysplasia to carcinoma in situ (p992).",
            "Transformation may be as high as 50% (p987).",
        ],
        "A persistent velvety red patch is dysplasia or cancer until the biopsy says otherwise.",
        (
            ["Write a note on erythroplakia."],
            ["Erythroplakia.", "Differences between leukoplakia and erythroplakia."],
            ["Define erythroplakia.", "Name its two clinical forms.", "What is its differential diagnosis?"],
        ),
        [
            ("Definition and Etiology", """(`OMS Reference` [p992])

The term means a red patch.

> **Erythroplakia:** "Bright red velvety plaque or patch that cannot be characterized clinically or pathologically as any other disease".

- **Tobacco** is the single most common causative factor."""),
            ("Clinical Features", """(`OMS Reference` [p992])

- Rare, reported incidence about **0.02%**.
- Mostly in the **6th and 7th decades**.
- Commonest sites: **floor of mouth, ventral tongue, soft palate, tonsillar fauces**.
- Usually asymptomatic and found on routine examination; sometimes burning.
- Two forms: **homogeneous** (velvety surface) and **speckled** (with white keratotic nodules)."""),
            ("Histology and Differential Diagnosis", """(`OMS Reference` [p992])

- Severe dysplasia to carcinoma in situ; frank malignancy in advanced cases.
- Differential diagnosis: **atrophic candidiasis** and **erosive lichen planus**."""),
            ("Treatment", """(`OMS Reference` [p992])

1. Patient education and motivation to stop tobacco.
2. Identify and remove local irritants.
3. If the lesion persists, histological examination.
4. Dysplasia: surgical removal and long term follow up."""),
        ],
        [("Leukoplakia versus erythroplakia", ["Point", "Leukoplakia", "Erythroplakia"], [["Colour", "White", "Red velvety"], ["Age", "35-45 years", "6th-7th decade"], ["Histology", "Often hyperkeratosis", "Severe dysplasia or carcinoma in situ"], ["Transformation", "3-6%", "Up to 50%"]])],
        "the high risk sites of erythroplakia on an open mouth: floor, ventral tongue, soft palate and fauces.",
        [
            ("Define erythroplakia.", "Bright red velvety patch not characterizable as any other disease"),
            ("Commonest cause?", "Tobacco"),
            ("Incidence?", "About 0.02%"),
            ("Age group?", "6th and 7th decade"),
            ("Common sites?", "Floor of mouth, ventral tongue, soft palate, fauces"),
            ("Two forms?", "Homogeneous and speckled"),
            ("Symptoms?", "Usually none; sometimes burning"),
            ("Histology?", "Severe dysplasia to carcinoma in situ"),
            ("Differential diagnosis?", "Atrophic candidiasis, erosive lichen planus"),
            ("First step in treatment?", "Stop tobacco and remove irritants"),
            ("Persistent lesion?", "Biopsy"),
            ("Dysplasia found?", "Excise and follow up long term"),
        ],
    ),
]
