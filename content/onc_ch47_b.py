# -*- coding: utf-8 -*-
"""
Chapter 47: Premalignant Lesions and Conditions, part B (OMS Reference, PDF pages 992-999)

5. OSMF: definition, etiopathogenesis and clinical features
6. OSMF: classifications and histological staging
7. OSMF: management
8. Oral lichen planus
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.onc_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "onc_ch47_osmf",
        "Oral Submucous Fibrosis: Etiopathogenesis and Clinical Features",
        "13 min read",
        [
            "Commonest premalignant condition; first described by Joshi et al. in 1950 (OMS Reference, p992).",
            "Areca nut is the main cause: arecoline, tannins, catechins and copper drive subepithelial fibrosis (p993).",
            "Affects up to 0.4% of Indians; 3rd and 4th decades; both sexes equally (p993).",
            "Starts in both buccal mucosae; blanched marble like mucosa, vertical fibrous bands, trismus (p993-p994).",
            "Histology: atrophic epithelium, loss of rete pegs, submucosal inflammation, hyalinized collagen (p994, Box 47.4).",
        ],
        "Burning with spicy food in a young areca nut chewer is the early warning, long before the mouth stops opening.",
        (
            ["Define oral submucous fibrosis. Discuss its etiopathogenesis, clinical features, classification and management."],
            ["Etiopathogenesis of OSMF.", "Clinical features of OSMF.", "Histopathology of OSMF."],
            ["Which alkaloid of areca nut is responsible?", "Which mucosa is affected first?", "Why is hearing affected?"],
        ),
        [
            ("Introduction and Definition", """(`OMS Reference` [p992-p993])

- The most common premalignant condition of the oral cavity: chronic and debilitating, with generalized submucosal inflammation and fibrosis causing progressive inability to open the mouth.
- First described by **Joshi et al. in 1950**, in a woman of Indian origin from Africa.

> **Oral submucous fibrosis:** "An insidious, chronic mucosal condition affecting any part of oral cavity and sometimes pharynx, associated with fibroelastic transformation of juxtaepithelial connective tissue layer and epithelial atrophy leading to progressive stiffness of the oral mucosa causing trismus and inability to eat." """),
            ("Etiological Factors (Box 47.2)", """(`OMS Reference` [p993])

- Areca nut chewing, for example "mawa" and "paan masala" (most probable cause).
- Tobacco abuse.
- Chilli consumption.
- Autoimmune disease.
- Genetic predisposition.
- Nutritional deficiency.
- Oral component of scleroderma.
- Idiopathic.

It is aggravated by spicy food, chillies and nutritional deficiency. Risk rises with the duration and amount of areca nut use."""),
            ("Pathogenesis (Flowchart 47.2)", """(`OMS Reference` [p993])

| Constituent | Chain of events | Result |
|---|---|---|
| **Arecoline** | Hydrolysed (with lime) to **arecaidine**, which stimulates fibroblasts and inhibits metalloproteinase: collagen production rises and breakdown falls | Increased fibrosis |
| **Tannins and catechins** | Increased cross linkage and stabilization of collagen; less degradation by collagenases | Increased fibrosis |
| **High copper content** | Raised soluble copper in saliva stimulates fibroblast growth | Increased fibrosis |

The boxes of the printed flowchart place the words "metalloproteinase" and "inhibits" separately; the reading above is the intended sense (extra note)."""),
            ("Epidemiology", """(`OMS Reference` [p993])

- Common in the Indian subcontinent; affects up to **0.4%** of the Indian population.
- Rising among the young because of easy availability and aggressive marketing of areca nut products.
- Any age, mostly **3rd and 4th decades**; both sexes equally."""),
            ("Clinical Features", """(`OMS Reference` [p993-p994])

- Long term use of areca nut, paan, gutka or related products.
- Large areas of mucosa involved: usually both buccal mucosae first, then labial, lingual and palatal; gingiva less often. Soft palate, uvula and faucial pillars in advanced cases.

| Symptoms (Box 47.3) | Signs (Box 47.3) |
|---|---|
| Progressive reduction in mouth opening | Reduced inter-incisal distance |
| Burning sensation, intolerance to spicy food | Blanching: "marble like appearance" |
| Hypersalivation or dryness | Leathery mucosa with fibrous bands, mainly posterior buccal and labial ("elliptical rima oris") |
| Difficulty in speech, swallowing and mastication | Shrunken uvula; soft palate loses mobility |
| Hearing disturbance (fibrosis around eustachian tube opening) | Loss of tongue papillae |
| Dysphagia (fibrosis of posterior mouth, soft palate, uvula, tongue, floor, sometimes pharynx) | Loss of tongue movement from floor involvement |
| | Sometimes vesicles, erosions, ulcers, hyper or depigmentation |"""),
            ("Investigations, Histology and Differential Diagnosis", """(`OMS Reference` [p994, p996])

- Clinical features are characteristic and often need no further investigation; histology if dysplasia is suspected.

**Histological features (Box 47.4):** atrophic epithelium; loss of rete pegs; submucosal inflammatory infiltrate; hyalinization of collagen bundles; fibroblast proliferation and collagen hyperplasia.

**Differential diagnosis:** scleroderma and sideropenic dysphagia (printed "siderophenic").

**Prognosis:** progressive and worsens if the habit continues; malignant transformation about **7-13%**."""),
        ],
        [("OSMF versus scleroderma", ["Point", "OSMF", "Scleroderma"], [["Habit", "Areca nut", "Not habit related (extra)"], ["Distribution", "Oral and pharyngeal mucosa", "Systemic with skin (extra)"]])],
        "the pathogenesis flowchart: arecoline, tannins and copper each leading to fibrosis.",
        [
            ("Commonest premalignant condition?", "Oral submucous fibrosis"),
            ("Who first described it?", "Joshi et al., 1950"),
            ("Main cause?", "Areca nut"),
            ("Active alkaloid?", "Arecoline, hydrolysed to arecaidine"),
            ("Role of tannins?", "Cross link and stabilize collagen"),
            ("Role of copper?", "Stimulates fibroblast growth"),
            ("Prevalence in India?", "Up to 0.4%"),
            ("Age and sex?", "3rd-4th decade, equal"),
            ("First site involved?", "Both buccal mucosae"),
            ("Why hearing defect?", "Fibrosis around the eustachian tube"),
            ("Describe the mucosa.", "Blanched, marble like, with vertical fibrous bands"),
            ("Epithelial change?", "Atrophy with loss of rete pegs"),
            ("Transformation rate?", "About 7-13%"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "onc_ch47_osmf_staging",
        "Oral Submucous Fibrosis: Clinical and Histological Classifications",
        "13 min read",
        [
            "Desa (1957): stomatitis and vesiculation, fibrosis, sequelae (OMS Reference, p994).",
            "Pindborg (1989): stomatitis, fibrosis, sequelae; leukoplakia in more than 25% (p994).",
            "Pindborg and Sirsat (1966): very early, early, moderately advanced, advanced, on histology alone (p994-p995).",
            "Khanna and Andrade (1995): Groups I, II (26-35 mm), III (15-25 mm), IVA (under 15 mm), IVB (with leukoplakia or carcinoma) (p995-p996).",
            "In advanced histology collagen is completely hyalinized and vessels are obliterated (p995).",
        ],
        "Learn Khanna and Andrade by the ruler: 26-35, 15-25, under 15 millimetres.",
        (
            ["Classify oral submucous fibrosis."],
            ["Khanna and Andrade classification.", "Pindborg and Sirsat histological staging.", "Pindborg clinical stages."],
            ["What is group IVB?", "Which stage shows marked oedema?", "When is hyalinization complete?"],
        ),
        [
            ("Clinical Classifications", """(`OMS Reference` [p994])

**Desa JV (1957)**

- Stage I: stomatitis and vesiculation.
- Stage II: fibrosis.
- Stage III: its sequelae.

**Pindborg JJ (1989)**

- **Stage I:** stomatitis with erythematous mucosa, vesicles, ulcers, melanotic pigmentation, petechiae.
- **Stage II:** fibrosis in healing vesicles and ulcers (hallmark). Early lesions blanch; older ones have vertical and circular palpable bands in the buccal mucosa and around the mouth or lips, giving a mottled marble like appearance. Reduced opening, stiff small tongue, blanched leathery floor, fibrotic depigmented gingiva, rubbery soft palate with reduced mobility, blanched atrophic tonsils, shrunken bud like uvula, sunken cheeks out of keeping with age or nutrition.
- **Stage III:** sequelae; leukoplakia in **more than 25%**; speech and hearing deficits from tongue and eustachian tube involvement."""),
            ("Histological Classification: Pindborg and Sirsat (1966)", """(`OMS Reference` [p994-p995])

| Stage | Collagen | Fibroblasts and vessels | Inflammatory cells |
|---|---|---|---|
| Very early | Finely fibrillar, dispersed, marked oedema | Plump young fibroblasts with abundant cytoplasm; vessels dilated and congested | Mainly polymorphs, occasional eosinophils |
| Early | Juxtaepithelial early hyalinization; separate thick bundles | Moderate number of plump young fibroblasts; vessels dilated and congested | Lymphocytes, eosinophils, occasional plasma cells |
| Moderately advanced | Moderately hyalinized, thickened bundles with slight residual oedema | Less fibroblastic response; vessels normal or compressed | Lymphocytes and plasma cells |
| Advanced | Completely hyalinized smooth sheets, no oedema | Hyaline area devoid of fibroblasts; vessels obliterated or narrowed | Lymphocytes and plasma cells |"""),
            ("Khanna and Andrade (1995)", """(`OMS Reference` [p995-p996])

A clinical and histological system developed for surgical management.

| Group | Clinical | Histology |
|---|---|---|
| **I (very early)** | Burning, acute ulceration, recurrent stomatitis; no limitation of opening | Fine fibrillar collagen with marked oedema, dilated vessels, plump young fibroblasts, polymorphs with few eosinophils; epithelium normal |
| **II (early)** | Mottled marble like buccal mucosa, widespread fibrous bands; interincisal **26-35 mm** | Juxtaepithelial hyalinization; thickened separate bundles; dilated congested vessels; moderate young fibroblasts; polymorphs, few eosinophils, occasional plasma cells; flattened or shortened rete pegs, varying keratinization |
| **III (moderately advanced)** | Trismus, interincisal **15-25 mm**; pale mucosa fixed to deeper tissue; vermilion atrophy; vertical bands at soft palate, pterygomandibular raphe, anterior pillars | Juxtaepithelial hyalinization, thick bundles, residual oedema, constricted vessels, mature fibroblasts with scanty cytoplasm and spindle nuclei; lymphocytes and plasma cells; marked epithelial atrophy with loss of rete pegs |
| **IVA (advanced)** | Severe trismus, under **15 mm**; thickened pillars, shrunken uvula, restricted tongue, circular band around lips and mouth | Not separately described |
| **IVB (advanced)** | Most advanced; hyperkeratotic leukoplakia and/or squamous cell carcinoma | Hyalinized collagen, extensive fibrosis, obliterated vessels, total loss of rete pegs, mild to moderate atypia, extensive muscle degeneration |"""),
        ],
        [("Khanna and Andrade groups", ["Group", "Interincisal distance", "Key feature"], [["I", "Not limited", "Burning, stomatitis"], ["II", "26-35 mm", "Marble mucosa, bands"], ["III", "15-25 mm", "Trismus"], ["IVA", "Under 15 mm", "Severe trismus"], ["IVB", "Not stated", "Leukoplakia or carcinoma"]])],
        "a ladder of Khanna and Andrade groups with the interincisal distance on each step.",
        [
            ("Who gave three stages in 1957?", "Desa"),
            ("Hallmark of Pindborg stage II?", "Fibrosis"),
            ("Leukoplakia frequency in stage III?", "More than 25%"),
            ("Who classified on histology in 1966?", "Pindborg and Sirsat"),
            ("Features of very early stage?", "Oedema, plump fibroblasts, polymorphs"),
            ("Features of advanced stage?", "Complete hyalinization, no fibroblasts, obliterated vessels"),
            ("Who gave a surgical classification in 1995?", "Khanna and Andrade"),
            ("Group I opening?", "Not limited"),
            ("Group II opening?", "26-35 mm"),
            ("Group III opening?", "15-25 mm"),
            ("Group IVA opening?", "Less than 15 mm"),
            ("Group IVB?", "Leukoplakia and/or squamous cell carcinoma"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "onc_ch47_osmf_management",
        "Management of Oral Submucous Fibrosis",
        "8 min read",
        [
            "Early disease: conservative and medical; advanced disease: surgery plus long term physiotherapy (OMS Reference, p996).",
            "Stop areca nut and tobacco, give nutritional support (p996).",
            "Intralesional steroid, placental extract, hyaluronidase, interferon gamma, pentoxifylline, chymotrypsin, collagenase and antioxidants give only short term relief (p996).",
            "Excision of fibrous bands is the mainstay of surgery, with interposition (p996).",
            "Temporalis myotomy, coronoidectomy and third molar removal add mouth opening (p996).",
        ],
        "Surgery without vigorous physiotherapy just builds a new scar: relapse is the rule when exercises stop.",
        (
            ["Discuss the management of oral submucous fibrosis."],
            ["Medical management of OSMF.", "Surgical options in OSMF.", "Buccal fat pad in OSMF."],
            ["Name drugs injected in OSMF.", "Which flaps are used?", "What prevents relapse?"],
        ),
        [
            ("Principles", """(`OMS Reference` [p996])

- Depends on severity. Early cases: conservative and medical therapy. Advanced disease: surgery with long term postoperative physiotherapy and follow up."""),
            ("Conservative and Medical Management", """(`OMS Reference` [p996])

1. Education and motivation to stop areca nut and tobacco.
2. Nutritional support.
3. Drug therapy:
    - Short term improvement in opening and burning from **intralesional steroids, placental extract, hyaluronidase, gamma interferon, pentoxifylline, chymotrypsin, collagenase** and **antioxidants**; none gives long lasting relief.
    - Topical anesthetics and steroids may help.
    - Long term antioxidants may improve the condition."""),
            ("Surgical Management", """(`OMS Reference` [p996-p997])

**Excision of fibrous bands** is the mainstay. Options:

- Simple excision of bands.
- Excision with interposition in the defect using:
    - Split thickness skin graft.
    - Nasolabial flap.
    - Buccal fat pad (Fig. 47.9).
    - Collagen membrane (Fig. 47.8).
    - Tongue flaps.
    - Palatal island flap.
    - Temporalis fascial flap.
    - Free flap (radial forearm).

May be combined with **temporalis myotomy, coronoidectomy and third molar removal** to improve opening."""),
            ("After Surgery", """(`OMS Reference` [p996])

- Rigorous physiotherapy to eliminate surgery induced fibrosis and relapse.
- Long term follow up of every patient for dysplasia and malignant transformation."""),
        ],
        [("Medical versus surgical treatment", ["Point", "Medical", "Surgical"], [["Stage", "Early", "Advanced"], ["Benefit", "Short term", "Releases bands"], ["Follow up", "Habit stop", "Physiotherapy essential"]])],
        "the treatment ladder: habit cessation, intralesional drugs, band excision with interposition, coronoidectomy and physiotherapy.",
        [
            ("First step in treatment?", "Stop areca nut and tobacco"),
            ("Name intralesional agents.", "Steroids, placental extract, hyaluronidase"),
            ("Is relief from drugs lasting?", "No"),
            ("Mainstay of surgery?", "Excision of fibrous bands"),
            ("Name interposition materials.", "Skin graft, nasolabial flap, buccal fat pad, collagen membrane"),
            ("Name a free flap used.", "Radial forearm"),
            ("Which muscle is cut to aid opening?", "Temporalis (myotomy)"),
            ("Which process is removed?", "Coronoid"),
            ("Which teeth are removed?", "Third molars"),
            ("Why is physiotherapy essential?", "To prevent fibrosis and relapse"),
            ("Why follow up long term?", "To detect dysplasia and malignancy"),
            ("Drug given orally or topically for burning?", "Topical anesthetics and steroids"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "onc_ch47_lichen_planus",
        "Oral Lichen Planus, Grinspan's Syndrome and Lichenoid Reaction",
        "14 min read",
        [
            "Chronic immunologic inflammatory disease of skin and mucosa; about 1% of people; 40-50% with oral lesions have skin lesions (OMS Reference, p998).",
            "4th to 6th decade, females; bilateral buccal mucosa commonest (p998).",
            "Skin: flat polygonal pruritic papules with Wickham striae; Koebner phenomenon (p998).",
            "Oral forms: hypertrophic, atrophic or erosive, bullous (p999).",
            "Grinspan's syndrome: essential hypertension, diabetes mellitus and oral lichen planus (p998).",
            "Malignant transformation about 0.4%, usually in atrophic forms (p999).",
        ],
        "Never stop systemic steroids abruptly: taper even a five day course as the source advises.",
        (
            ["Discuss the clinical features and management of oral lichen planus."],
            ["Grinspan's syndrome.", "Wickham striae.", "Lichenoid reaction.", "Forms of oral lichen planus."],
            ["What is the Koebner phenomenon?", "Which form is least common?", "Which drugs cause lichenoid reaction?"],
        ),
        [
            ("Introduction", """(`OMS Reference` [p998])

- Chronic immunologic inflammatory disease of skin and mucous membrane. Named for resemblance to lichen, a saprophyte (fungus and algae) that makes white linear patterns on rocks and wood.
- Involves about **1%** of the population; **40-50%** of those with oral lesions also have skin lesions; oral lesions may precede or follow."""),
            ("Etiology", """(`OMS Reference` [p998])

Not definitely known.

- Autoimmune response to basement membrane antigen.
- Prolonged emotional stress, diabetes and trauma as risk factors in susceptible patients.
- Hereditary tendency."""),
            ("Clinical Features", """(`OMS Reference` [p998])

- **4th to 6th decades**, females more often.
- Bilateral buccal mucosa, then labial, lingual, palatal; gingiva less.
- Roughness or thickening, burning, intolerance to spicy food; some have intense pain affecting speech, swallowing and mastication.
- **Skin lesions:** flat polygonal macules and papules on forearm, anterior leg and genitalia with fine scaling and **Wickham striae**; very pruritic, with erosions and ulceration. Trauma produces fresh lesions (**Koebner phenomenon**)."""),
            ("Forms of Oral Lichen Planus (Table 47.3)", """(`OMS Reference` [p999])

| Hypertrophic | Atrophic or erosive | Bullous |
|---|---|---|
| Different arrangements of white striae (reticular, linear, annular, lace like) | Less common | Least common |
| Sometimes plaque like lesions with very few striae | Atrophy from erosions to deep ulceration | Bulla surrounded by some striations |
| All forms non-scrapable | Usually with some striae | Ruptures easily to form ulcer |
| Pliability not lost; tongue papillae may not be lost | Tender and may bleed; may have desquamative gingivitis | Tender and may bleed |
| Sometimes with melanosis | More prone to malignant transformation | |"""),
            ("Grinspan's Syndrome", """(`OMS Reference` [p998])

Triad of **essential hypertension, diabetes mellitus and oral lichen planus**, first reported by **Grinspan in 1966**. The nature of the association is unclear."""),
            ("Investigations and Differential Diagnosis", """(`OMS Reference` [p998-p999])

- Hypertrophic forms can be diagnosed clinically; atrophic, erosive and bullous forms may need histology.
- Immunofluorescence differentiates from other ulcerative or bullous conditions.
- Differential diagnosis: leukoplakia, candidiasis, pemphigus, pemphigoid, DLE, erythema multiforme."""),
            ("Management", """(`OMS Reference` [p999])

Aims: symptomatic relief, general support and an attempt to cure. Stress reduction; observe asymptomatic lesions.

| Presentation | Treatment |
|---|---|
| Hypertrophic, no symptoms | Counselling and periodic observation |
| Hypertrophic, mild symptoms | Counselling, topical anesthetic (5% lignocaine, 0.15% benzydamine, Tantum oral rinse), observation |
| Plaque like | A course of antifungals |
| Atrophic, mild to moderate | Counselling, topical anesthetic; topical steroid **0.1% triamcinolone acetonide, 0.05% fluocinonide or 0.05% clobetasol** in orabase after every meal and at bedtime; **diazepam 5 mg** at bedtime for 1-2 weeks; observation |
| Bullous or atrophic with severe symptoms | As above plus systemic steroid: **prednisolone 20 mg twice daily for 5 days** or **betamethasone 0.5 mg thrice daily for 5 days**; taper, do not stop abruptly |
| Stubborn lesions | Intralesional betamethasone **4 mg/mL** |

**Surgery:** scalpel, cryoprobe or laser for stubborn lesions; recurrence may still occur."""),
            ("Course, Prognosis and Lichenoid Reaction", """(`OMS Reference` [p999])

- Unpredictable. Hypertrophic forms may stay unchanged for years; spontaneous regression may occur; rarely change to atrophic or ulcerative.
- Atrophic forms are always symptomatic and rarely regress; they need treatment. All forms may recur.
- Malignant transformation is rare, about **0.4%**, usually in atrophic forms.

**Lichenoid reaction (Box 47.5):** an oral mucosal lesion with the clinical and histological features of lichen planus, distinguished by:

- Association with a drug, contact with a metal, or food flavouring agents.
- Resolution when the causative factor is removed.
- Drug induced eruptions are commonest: NSAIDs, diuretics, antihypertensives, oral hypoglycemics, penicillamine."""),
        ],
        [("Lichen planus versus lichenoid reaction", ["Point", "Lichen planus", "Lichenoid reaction"], [["Cause", "Unknown, immunologic", "Drug, metal, flavouring"], ["On removing agent", "Persists", "Resolves"]])],
        "the reticular pattern of Wickham striae on a buccal mucosa beside erosive and bullous forms.",
        [
            ("What proportion have skin lesions?", "40-50% of those with oral lesions"),
            ("Age and sex?", "4th-6th decade, females"),
            ("Commonest oral site?", "Bilateral buccal mucosa"),
            ("What are Wickham striae?", "Fine slightly raised whitish lines"),
            ("What is Koebner phenomenon?", "New lesions produced by trauma"),
            ("Name the three oral forms.", "Hypertrophic, atrophic or erosive, bullous"),
            ("Least common form?", "Bullous"),
            ("Grinspan's triad?", "Hypertension, diabetes, lichen planus"),
            ("Topical steroid strengths?", "Triamcinolone 0.1%, fluocinonide 0.05%, clobetasol 0.05%"),
            ("Systemic prednisolone regimen?", "20 mg twice daily for 5 days then taper"),
            ("Transformation rate?", "About 0.4%"),
            ("Which investigation separates bullous diseases?", "Immunofluorescence"),
            ("Drugs causing lichenoid reaction?", "NSAIDs, diuretics, antihypertensives, oral hypoglycemics, penicillamine"),
        ],
    ),
]
