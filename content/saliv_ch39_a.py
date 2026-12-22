# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 10, Salivary Gland Disorders
Chapter 39: Diseases of the Salivary Glands (OMS Reference, PDF pages 755-796), part A

1. Parotid gland: surgical anatomy, duct and clinical considerations
2. Submandibular, sublingual and minor salivary glands
3. Physiology: innervation, saliva composition, functions and ageing
4. Classification of salivary gland diseases, sialorrhea and xerostomia
5. Sialolithiasis: etiopathogenesis, clinical features, investigations, complications
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.saliv_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "saliv_ch39_parotid_anatomy",
        "Parotid Gland: Surgical Anatomy, Stensen's Duct and Facial Nerve Relations",
        "13 min read",
        [
            "Parotid is the largest salivary gland: serous, 15-30 g, 6 cm x 3 cm, preauricular, pyramidal (OMS Reference, p756).",
            "80% overlies masseter and mandible below the external auditory canal; 20% is retromandibular (p756).",
            "The facial nerve divides it into superficial and deep lobes joined by an isthmus (p756).",
            "Stensen's duct: 4-6 cm long, 1-5 mm wide, 1.5 cm below the zygomatic arch, opens opposite the maxillary second molar (p757-p758).",
            "Parotid abscess: the skin incision can be vertical but the deeper incision through parotid fascia must be horizontal (p758).",
        ],
        "The fascia is tight, so parotid swellings are tense, hard and very painful; the facial nerve inside it rules every incision.",
        (
            ["Describe the surgical anatomy of the parotid gland and its duct. Add a note on the applied anatomy."],
            ["Stensen's duct.", "Relations of the parotid gland.", "Applied anatomy of the parotid gland."],
            ["Where does Stensen's duct open?", "Which nerve divides the gland into two lobes?", "What is the parotid capsule derived from?"],
        ),
        [
            ("Salivary Glands: Grouping", """(`OMS Reference` [p755])

- **Major glands (paired):** (1) parotid, (2) submandibular, (3) sublingual.
- **Minor glands:** numerous, widely distributed in the oral cavity.
- **By type of secretion:** (1) serous, (2) mucous, (3) mixed.

| Gland | Type of secretion |
|---|---|
| Parotid | Serous |
| Minor glands | Mucous |
| Sublingual | Serous and mucous, predominantly mucous |
| Submandibular | Mixed, predominantly serous |

Serous secretions are high in **alpha amylase** (digests starch). Mucous secretions are high in **sialomucin** (neutral and acid) and glycoproteins, which give a lubricating film on the oral mucosa. Parotid secretions are more concentrated than those of the other salivary glands."""),
            ("Gross Features and Surfaces", """(`OMS Reference` [p756])

- Largest salivary gland; secretion serous. The source calls it "paired and unilobular"; surgically it is described as two lobes (below).
- Weight **15-30 g**; size **6 cm x 3 cm**; shape **pyramidal**.
- Preauricular, inferomedial to the external auditory meatus, between the mandible and sternocleidomastoid.
- **80%** overlies the masseter and mandible below the level of the external auditory canal; **20%** is in the retromandibular region.

**Apex:** towards the angle of the mandible, overlapping the posterior belly of digastric. Passing through the apex: (1) cervical branch of the facial nerve, (2) anterior division of the retromandibular vein, (3) formation of the external jugular vein.

**Base (concave):** related to the external auditory meatus and the posterior part of the TMJ. At the base: (1) temporal branch of the facial nerve, (2) superficial temporal vessels, (3) auriculotemporal nerve.

**Anteriorly** it reaches the buccal pad of fat; **posteriorly** it encircles the posterior border of the mandible.

**Anteromedial surface** (deeply grooved by the posterior border of the ramus): posteroinferior part of masseter; insertion of medial pterygoid; outer lip with branches of the facial nerve; inner lip with the internal maxillary artery, medial to the neck of the condyle.

**Posteromedially** the gland extends into the retromandibular area through the stylomastoid tunnel into the parapharyngeal space. Relations: mastoid process with sternocleidomastoid; tympanic part of the temporal bone; posterior belly of digastric; styloid process with its muscle attachments; the facial nerve, which emerges from the stylomastoid foramen and pierces the gland."""),
            ("Lobes and the Deep Lobe Bed", """(`OMS Reference` [p756])

- The facial nerve, running forwards from the stylomastoid foramen to the muscles of facial expression, divides the gland into the **superficial lobe** and the **deep lobe**.
- The lobes are connected by an **isthmus** at the posterior part of the gland (stylomandibular tunnel, isthmus of parotid).

**The deep lobe lies on (VANS):**

| Letter | Structures |
|---|---|
| V | Internal jugular vein |
| A | External and internal carotid arteries |
| N | Glossopharyngeal, vagus, spinal accessory and hypoglossal nerves |
| S | Styloid process, styloglossus and stylohyoid muscles |"""),
            ("Capsule", """(`OMS Reference` [p756])

- Own capsule, continuous with the superficial layer of the **deep cervical fascia** (investing layer).
- The fascia invests the whole gland and suspends it from the zygomatic arch.
- **Superficial thick lamina:** adherent to the gland and sends septa into it.
- **Deep thin lamina:** attached to the styloid process and tympanic plate; forms the **stylomandibular ligament**, which separates the parotid from the submandibular gland."""),
            ("Parotid (Stensen's) Duct", """(`OMS Reference` [p756-p758])

1. Arises from the anterior part of the gland, **1.5 cm inferior to the zygomatic arch**.
2. Follows a line from the external auditory meatus to a point just above the commissure; lies inferior to the transverse facial artery.
3. Passes horizontally across and superficial to the masseter, between the **upper and lower buccal branches** of the facial nerve.
4. Pierces the buccal pad of fat, buccopharyngeal fascia and buccinator, turning at a right angle to reach the oral cavity.
5. Opens as a papilla in the buccal mucosa **opposite the maxillary second molar**.

| Measurement | Value |
|---|---|
| Length | 4-6 cm `[p758]` (the sialography section gives 5-6 cm `[p785]`) |
| Diameter | 1-5 mm `[p758]` (the sialography section gives 3 mm width `[p785]`) |

- An **accessory parotid gland** may extend along the duct into the buccal space (20% have an accessory gland and duct)."""),
            ("Relations to Vessels, Blood Supply and Lymphatics", """(`OMS Reference` [p758])

- The **external carotid artery** divides at the inferior level of the gland into the superficial temporal and internal maxillary arteries, near the retromandibular vein and the facial nerve.
- The facial nerve emerges from the stylomastoid foramen and branches out from the anterior and inferior margins of the gland.
- **Blood supply:** terminal branches of the external carotid and internal maxillary arteries.
- **Venous drainage:** external jugular vein.
- **Lymphatic drainage:** superficial and deep cervical nodes via the parotid nodes."""),
            ("Clinical Considerations", """(`OMS Reference` [p758])

- Inflammatory swelling is **tense, hard and very painful** because of the adherent fibrous fascia.
- The duct is **wider some distance before its opening**, so saliva is stored there; epithelial cells and organic matter lodge and cause obstruction and stones. The **right angle turn** also causes stagnation.
- The facial nerve's close association is the key surgical consideration.
- **Parotid abscess:** the skin incision for drainage can be vertical, but through the parotid fascia the deeper incision must be **horizontal**, to protect the branches.
- **Frey's (auriculotemporal) syndrome:** damage to the autonomic innervation with inappropriate regeneration of parasympathetic fibres. Secretomotor fibres of the auriculotemporal nerve join the greater auricular nerve, so salivary stimulation also stimulates the sweat glands of the overlying skin.
- Viral parotitis (mumps) characteristically **does not suppurate**.
- Tumours of the **deep portion** may extend into the lateral pharyngeal space and bulge the lateral pharyngeal wall.
- A mixed parotid tumour is a slow-growing, lobulated, painless mass without facial nerve involvement. **Signs of malignant change:** pain, rapid growth, fixity with hardness, facial nerve involvement and enlarged cervical nodes.
- At parotidectomy the facial nerve is preserved by removing the superficial and deep parts separately; the **plane of cleavage** is defined by tracing the nerve from behind forwards."""),
        ],
        [("Superficial versus Deep Lobe", ["Feature", "Superficial lobe", "Deep lobe"],
          [["Relation to facial nerve", "Lateral to the nerve", "Medial to the nerve"],
           ["Tumour sign", "Swelling on the face", "Bulge of the lateral pharyngeal wall"]])],
        "horizontal section or lateral view of the parotid showing apex, base, superficial and deep lobes, facial nerve, Stensen's duct crossing masseter and piercing buccinator opposite the maxillary second molar.",
        [
            ("Largest salivary gland?", "Parotid (OMS Reference [p756])."),
            ("Weight and size of the parotid?", "15 to 30 g; 6 cm by 3 cm (p756)."),
            ("How much of it is retromandibular?", "20% (p756)."),
            ("Structures at the apex?", "Cervical branch of facial nerve, anterior division of retromandibular vein, formation of external jugular vein (p756)."),
            ("Structures at the base?", "Temporal branch of facial nerve, superficial temporal vessels, auriculotemporal nerve (p756)."),
            ("What does VANS stand for?", "Internal jugular vein, carotid arteries, cranial nerves IX to XII, styloid and its muscles (p756)."),
            ("What separates parotid from submandibular gland?", "Stylomandibular ligament (p756)."),
            ("Distance of the duct below the zygomatic arch?", "1.5 cm (p757)."),
            ("Muscle the duct pierces?", "Buccinator (p758)."),
            ("Opening of the duct?", "Opposite the maxillary second molar (p758)."),
            ("How common is an accessory parotid gland?", "20% (p758)."),
            ("Which incision for a parotid abscess?", "Vertical skin incision, horizontal deep incision (p758)."),
            ("Signs of malignant change in a mixed tumour?", "Pain, rapid growth, fixity, hardness, facial nerve palsy, nodes (p758)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "saliv_ch39_submandibular_sublingual_minor",
        "Submandibular, Sublingual and Minor Salivary Glands: Surgical Anatomy",
        "12 min read",
        [
            "Submandibular gland: mixed, predominantly serous; 7-15 g; J-shaped around the posterior border of mylohyoid (OMS Reference, p758-p759).",
            "Wharton's duct: 2-4 mm wide, 5 cm long, opens at the sublingual papilla; the lingual nerve winds round it lateral, then inferior, then medial (p759).",
            "Sublingual gland: 3-4 g, predominantly mucous, no capsule; ducts of Rivinus (8-20) and Bartholin's duct (p760).",
            "800 to 1,000 or more minor glands, mostly at the hard and soft palate junction; Ebner's glands are serous (p760).",
            "Incision for submandibular gland excision is placed well below the mandible to spare the marginal mandibular branch (p759, p793).",
        ],
        "Long tortuous uphill duct plus thick alkaline saliva: the submandibular gland is built to make stones.",
        (
            ["Describe the surgical anatomy of the submandibular gland and its duct with its applied importance."],
            ["Wharton's duct.", "Sublingual salivary gland.", "Minor salivary glands."],
            ["Which nerve loops under Wharton's duct?", "What are the ducts of Rivinus?", "Name the serous minor glands."],
        ),
        [
            ("Submandibular Gland: Position, Size and Parts", """(`OMS Reference` [p758-p759])

- **Secretion:** both serous and mucous.
- **Location:** submandibular space in the digastric (submandibular) triangle, formed by the anterior and posterior bellies of digastric and the inferior margin of the mandible; wedged between the body of the mandible, extending down to the digastric and up to the mylohyoid, back to the angle and forward to the middle of the body.
- **Size:** about that of a walnut. **Weight:** 7-15 g.
- **Shape:** roughly J-shaped, indented by the posterior border of mylohyoid, which divides it into a large **superficial part** and a small **deep part**. The two are connected round that border.
- The deep part extends up to the posterior end of the sublingual gland, deep to the posterior border of mylohyoid and superficial to hyoglossus and styloglossus."""),
            ("Surfaces and Relations", """(`OMS Reference` [p759])

Four surfaces are described: inferior, medial, lateral and posterior.

| Surface or part | Relations |
|---|---|
| Inferior | Skin, superficial fascia, platysma, deep fascia, cervical branch of facial nerve, facial vein, submandibular lymph nodes |
| Medial, anterior part | Mylohyoid muscle, nerve and vessels, deep lingual vein |
| Middle part | Hyoglossus, styloglossus, lingual nerve, submandibular ganglion, hypoglossal nerve |
| Lateral | Submandibular fossa of the mandible, insertion of medial pterygoid, facial artery |
| Posterior | Styloglossus, stylohyoid ligament, ninth nerve, wall of pharynx |

- Closely associated with the facial artery, facial vein, chorda tympani, the branch of the facial nerve and the lingual nerve.
- **Blood supply:** facial artery; drains into the common facial or lingual vein.
- **Lymph:** submandibular nodes."""),
            ("Submandibular (Wharton's) Duct", """(`OMS Reference` [p759])

1. Starts from the deep part of the gland.
2. Turns sharply at the posterior border of the superior surface of mylohyoid, between the lingual and hypoglossal nerves.
3. Runs anteriorly and superiorly across hyoglossus.
4. Opens through a punctum at the **sublingual papilla** beside the frenulum; right and left ducts open a few millimetres apart.

- **Lingual nerve:** winds round the duct, first **lateral**, then **inferior**, finally **medial**.
- **Hypoglossal nerve:** runs inferior and parallel to the duct.
- **Diameter** about 2-4 mm, **length** 5 cm (the sialography section gives 5-6 cm `[p785]`)."""),
            ("Clinical Considerations: Submandibular", """(`OMS Reference` [p759-p760])

- Gland and duct lie **lower than the oral cavity**, so they are prone to retrograde infection; the **constricted punctum** limits reflux of bacteria-laden fluid.
- The duct is wider before the papilla (stagnation of saliva and organic matter).
- The long tortuous course also causes stagnation.
- The **sharp bend** at the posterior border of mylohyoid causes stasis and favours stone formation.
- **Sialolithiasis is the most frequent reason** for submandibular gland resection.
- The incision for excision is taken **5 cm below the angle of the jaw** to avoid the marginal mandibular branch `[p759]`; the operative section gives **2.5-5 cm below the submandibular border** `[p793]`. Both are as printed.
- **Bimanual palpation** differentiates an enlarged gland from a mass of submandibular lymph nodes.
- The submandibular glands produce **over 60% of resting saliva**, so preserving them where possible reduces xerostomia after radiation.
- It is routinely excised in neck dissection although it contains no nodes; recent literature says that unless there is gross disease the nodes can usually be cleared without sacrificing the gland, which rarely harbours occult tumour."""),
            ("Sublingual Gland", """(`OMS Reference` [p760])

- Smallest of the three; weighs about **3-4 g**; predominantly **mucous**.
- In the sublingual space, beneath the oral mucosa, in contact with the sublingual fossa of the mandible, above mylohyoid, lateral to genioglossus, in the sublingual folds; divided into anterior and posterior parts; many small ducts. **No capsule.**
- **Ducts of Rivinus (8-20):** those of the posterior part open through the sublingual folds into the floor of the mouth. Ducts of the anterior part may join into **Bartholin's duct**, which opens at the sublingual papilla or joins Wharton's duct.
- **Blood supply (artery and vein):** sublingual branch of lingual and submental branch of facial.
- **Lymphatics:** submandibular nodes.
- **Clinical:** sialography is not possible; involved in **ranula**, treated by complete excision of the gland.
- **At risk during dissection:** submandibular duct, lingual nerve, and the sublingual artery and vein on its medial aspect."""),
            ("Minor Salivary Glands", """(`OMS Reference` [p760])

- More than **800-1,000** glands in groups scattered over the mouth, mostly at the **junction of hard and soft palate**; also lips, cheeks, floor of mouth, retromolar area.
- Also elsewhere in the upper aerodigestive tract: tongue, oropharynx, larynx, trachea and paranasal sinuses.
- Secrete **mucous** saliva, except **Ebner's glands**, serous glands in the circumvallate papillae.
- Each gland is a unit with its own simple duct.

**Clinical considerations:** sublingual and minor glands have short ducts, so stasis and **obstructive lesions do not occur** in them. Minor glands lie superficially, so traumatic lesions such as **mucoceles** commonly affect them."""),
        ],
        [("Wharton's Duct versus Stensen's Duct", ["Feature", "Wharton's", "Stensen's"],
          [["Gland", "Submandibular", "Parotid"], ["Length", "5 cm", "4-6 cm"], ["Diameter", "2-4 mm", "1-5 mm"],
           ["Opening", "Sublingual papilla", "Opposite maxillary second molar"], ["Sharp turn", "Posterior border of mylohyoid", "Right angle at buccinator"]])],
        "submandibular gland hooked round the posterior border of mylohyoid, Wharton's duct crossing hyoglossus with the lingual nerve looping under it and the hypoglossal nerve below, and the sublingual gland in front.",
        [
            ("Shape of the submandibular gland?", "J-shaped (OMS Reference [p759])."),
            ("What divides it into two parts?", "Posterior border of mylohyoid (p759)."),
            ("Weight of the submandibular gland?", "7 to 15 g (p759)."),
            ("Length and width of Wharton's duct?", "5 cm; 2 to 4 mm (p759)."),
            ("Course of the lingual nerve round the duct?", "Lateral, then inferior, then medial (p759)."),
            ("Arterial supply?", "Facial artery (p759)."),
            ("Commonest reason for submandibular resection?", "Sialolithiasis (p759)."),
            ("Share of resting saliva?", "Over 60% (p759)."),
            ("Weight of the sublingual gland?", "3 to 4 g (p760)."),
            ("Number of ducts of Rivinus?", "8 to 20 (p760)."),
            ("Name of the main anterior sublingual duct?", "Bartholin's duct (p760)."),
            ("Is sialography possible for the sublingual gland?", "No (p760)."),
            ("Where are most minor glands?", "Junction of hard and soft palate (p760)."),
            ("Serous minor glands?", "Ebner's glands of the circumvallate papillae (p760)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "saliv_ch39_physiology_saliva",
        "Salivary Physiology: Secretomotor Pathways, Composition and Functions of Saliva",
        "13 min read",
        [
            "Secretion is under neural control, mainly parasympathetic (OMS Reference, p760-p761).",
            "Parotid path: inferior salivary nucleus, IX, lesser petrosal nerve, otic ganglion, auriculotemporal nerve (p761).",
            "Submandibular and sublingual path: VII, chorda tympani, lingual nerve, submandibular ganglion (p761).",
            "Daily output 1-1.5 L (1 cc/min): parotid 45%, submandibular 45%, sublingual and minor 5% each; 98-99.5% water (p761).",
            "Resting pH about 6-7, active secretion about 8 (p755).",
        ],
        "Parasympathetic gives plenty of watery saliva; sympathetic gives a little thick enzyme-rich saliva.",
        (
            ["Describe the secretomotor nerve supply of the major salivary glands and the composition and functions of saliva."],
            ["Functions of saliva.", "Composition of saliva.", "Secretomotor pathway to the parotid gland."],
            ["What is the daily salivary output?", "What is opiorphin?", "Why does injury to the spine of sphenoid cause dry mouth?"],
        ),
        [
            ("Control and Stimuli", """(`OMS Reference` [p760-p761])

Secretion is under neural control, mainly by parasympathetic signals from the **superior and inferior salivary nuclei**. The nuclei are excited by:

- Taste and tactile stimuli from the tongue, mouth and pharynx.
- Stimuli from the oesophagus and stomach (vagal afferents, **unconditional reflex**).
- Higher centres: sight, smell or thought of food (**conditional reflex**)."""),
            ("Autonomic Innervation", """(`OMS Reference` [p761])

Both arms increase amylase outflow and volume flow. Parasympathetic stimulation gives **abundant watery saliva**, with less amylase in saliva and more in serum. Interrupting the parasympathetic supply causes **atrophy**; interrupting the sympathetic causes no significant change. Increased sympathetic activity reduces gland blood flow and secretion, giving a **scant, viscous, enzyme-rich** saliva.

**Parotid (glossopharyngeal, CN IX)**

1. Inferior salivary nucleus.
2. Preganglionic fibres via the **lesser petrosal nerve** to the **otic ganglion**.
3. Postganglionic fibres via the **auriculotemporal nerve** (V3) to the parotid.

**Submandibular and sublingual (facial, CN VII)**

1. Superior salivary nucleus.
2. Sensory root of the facial nerve, geniculate ganglion, facial nerve, **chorda tympani**, lingual nerve.
3. **Submandibular ganglion**; postganglionic fibres enter the gland.

The source's sentence on the parotid ("from both inferior salivary nucleus and auriculotemporal branch of V3") is loosely worded; the pathway above follows the relay it then describes `[p761]`.

**Sympathetic (vasomotor):** preganglionic fibres from **T1-T3** synapse in the **superior cervical ganglion**; postganglionic fibres travel with the arteries. It regulates all the glands by vasoconstriction and gives scant viscous saliva, rich in solutes, with more amylase in saliva and no change in serum amylase.

Arteries carrying these fibres, as printed `[p761]`: external carotid for the parotid, **lingual** for the submandibular, **facial** for the sublingual. The anatomy pages name the facial artery for the submandibular gland `[p759]` and the sublingual and submental arteries for the sublingual gland `[p760]`."""),
            ("Applied Anatomy: Spine of Sphenoid", """(`OMS Reference` [p761])

- **Chorda tympani** (secretomotor to submandibular and sublingual glands) lies **medial** to the spine of sphenoid.
- **Auriculotemporal nerve** (secretomotor to parotid) is related to the **lateral** aspect.
- Injury to the spine may involve both, with loss of secretion from all three major glands."""),
            ("Production and Contents", """(`OMS Reference` [p755-p756, p761])

- Normal daily production **1-1.5 litres** (1 cc/min): **45%** parotid, **45%** submandibular, **5%** sublingual, **5%** minor glands.
- Low basal rate through the day; flow rises **10-fold** during meals.
- **98-99.5% water.**
- Contains water, electrolytes, urea, ammonia, glucose, fats, proteins and other substances. Saliva can be used for diagnostic testing.
- pH of resting saliva about **6-7**; active secretion about **8**.

**Table 39.1B: Composition of saliva** `[p756]`

| Organic | Inorganic |
|---|---|
| Proteins | Sodium |
| Urea, uric acid | Potassium |
| Lysozymes | Chloride |
| IgA | Bicarbonate |
| Amylase | Calcium and phosphate |

- **Antibacterial:** immunoglobulins, lysozyme, lactoferrin, sialoperoxidase, histamine and many other proteins, mucopolysaccharides and glycoproteins.
- **Mucosal integrity and wound healing:** epithelial growth factor, nerve growth factor and somatostatin (printed "stomatostatin").
- **Digestive enzymes:** salivary amylase, lipase.
- **Opiorphin:** a newly researched pain-killing substance found in human saliva."""),
            ("Functions of Saliva", """(`OMS Reference` [p755, p761])

**Table 39.1A** `[p755]`

- Moistens and lubricates the oral mucosa; helps speech.
- Moistens and cools food; helps mastication and swallowing.
- Assists taste; medium for dissolved food.
- Buffer: bicarbonate (HCO3) acts as buffer.
- Digestive (amylase, lipase).
- Antibacterial and immunological (lysozyme, IgA, peroxidase, flow).
- Mineralisation.
- Protective pellicle.

Its protective functions are cleansing, lubrication, maintaining mucosal integrity and immunity."""),
            ("Whole Saliva and Functions by Constituent", """(`OMS Reference` [p762])

**Flowchart 39.1: Sources of whole saliva**

| Source | Contribution |
|---|---|
| Salivary glands | Water, proteins, electrolytes, small organic molecules |
| Blood and blood derivatives | Intraoral bleeding (serum and cells), gingival crevicular fluid (serum exudate and inflammatory cells) |
| Microbiota | Oral bacteria (enzymes and bacterial products), viruses, fungi |
| Extrinsic substances | Food debris, toothpaste and mouthrinse components |
| Lining cells | Epithelial keratins |
| Other fluids | Bronchial and nasal secretions |

**Flowchart 39.2: Functions in relation to constituents**

| Function | Constituents |
|---|---|
| Bolus formation | Mucins, water |
| Taste | Gustin (carbonic anhydrase), Zn2+, water |
| Digestion | Amylase, protease, lipase, DNAse, RNAse |
| Buffer | Bicarbonate, phosphate, proteins |
| Protection against demineralisation | Mucins, Ca2+, phosphate |
| Remineralisation | PRPs, statherin, Ca2+, phosphate |
| Lubrication | Mucins, PRG |
| Antibacterial | Lysozyme, lactoferrin, calprotectin, lactoperoxidase, immunoglobulins, chromogranin A, cystatins, histatins, VEGh, SLPI |
| Antifungal | Histatins, chromogranin A, immunoglobulins |
| Antiviral | Cystatins, mucins, immunoglobulins, SLPI |"""),
            ("Effects of Ageing and Calculus", """(`OMS Reference` [p762])

- **Ageing:** total salivary flow is independent of age, although acinar cells degenerate with age. The submandibular gland is more sensitive to metabolic and physiological change. Unstimulated flow is more affected by physiological change.
- **Calculus on teeth:** several salivary proteins influence it. **Statherins** inhibit calculus by preventing crystallisation of supersaturated calcium phosphate in ductal saliva and oral fluids. **Phytate and magnesium** also inhibit apatite crystallisation by chelating ionised calcium."""),
        ],
        [("Parasympathetic versus Sympathetic Stimulation", ["Feature", "Parasympathetic", "Sympathetic"],
          [["Saliva", "Abundant, watery", "Scant, viscous, rich in solutes"], ["Serum amylase", "Increased", "No change"], ["Interruption", "Gland atrophy", "No significant change"]])],
        "two secretomotor flowcharts: inferior salivary nucleus to otic ganglion to parotid, and superior salivary nucleus to submandibular ganglion to submandibular and sublingual glands.",
        [
            ("Daily salivary production?", "1 to 1.5 litres (OMS Reference [p761])."),
            ("Contribution of the parotid?", "45% (p761)."),
            ("Water content?", "98 to 99.5% (p761)."),
            ("Rise in flow during meals?", "Ten-fold (p761)."),
            ("Resting and active pH?", "6 to 7 and about 8 (p755)."),
            ("Parotid secretomotor relay ganglion?", "Otic ganglion (p761)."),
            ("Nerve carrying preganglionic fibres to the otic ganglion?", "Lesser petrosal nerve (p761)."),
            ("Relay for the submandibular gland?", "Submandibular ganglion, via chorda tympani (p761)."),
            ("Sympathetic segments?", "T1 to T3, superior cervical ganglion (p761)."),
            ("Nerve medial to the spine of sphenoid?", "Chorda tympani (p761)."),
            ("Pain-killing substance in saliva?", "Opiorphin (p761)."),
            ("Salivary protein that inhibits calculus?", "Statherin (p762)."),
            ("Remineralising constituents?", "PRPs, statherin, calcium, phosphate (p762)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "saliv_ch39_classification_sialorrhea_xerostomia",
        "Classification of Salivary Gland Diseases, Sialorrhea and Xerostomia",
        "14 min read",
        [
            "Two classifications are given: a simple one (Table 39.3) and a general plus etiological one (Table 39.2) (OMS Reference, p762-p764).",
            "Sialorrhea is excessive salivation: rabies, heavy metals, lithium, cholinergic agonists, cerebral palsy (p764).",
            "Sialorrhea is treated conservatively; atropine; botulinum toxin A worked for only 2 months (p764).",
            "Xerostomia is a subjective sensation of dry mouth, commoner in women and the elderly (p764).",
            "Systemic pilocarpine 5-10 mg 3 or 4 times daily; bromhexine 8 mg three times daily in adults (p765).",
        ],
        "A dry mouth shows itself on the teeth: rampant cervical and root caries, plus candidiasis.",
        (
            ["Classify diseases of the salivary glands. Discuss xerostomia and its management."],
            ["Sialorrhea.", "Xerostomia.", "Classification of salivary gland diseases."],
            ["Define xerostomia.", "Drugs causing dry mouth?", "Dose of pilocarpine?"],
        ),
        [
            ("Classification (Simple)", """(`OMS Reference` [p764], Table 39.3)

**A. Developmental and congenital:** aplasia (absence of the gland); atresia (absence of the duct); aberrancy (ectopic gland); hyperplasia; congenital fistula.

**B. Enlargement of the gland**

- **Inflammatory, acquired:** viral (mumps, coxsackie virus A, CMV, echovirus, parainfluenza virus I, influenza virus); bacterial and fungal; allergic; sarcoidosis; obstructive.
- **Non-inflammatory:** autoimmune (Sjogren's syndrome and Mikulicz's disease); alcoholic cirrhosis; diabetes mellitus; nutritional deficiency; HIV associated.

**C. Cysts:** extravasation cysts; retention cysts; ranula.

**D. Tumours**

- **Benign:** pleomorphic adenoma, Warthin's tumour, basal cell adenoma, myoepithelioma, canalicular adenoma, ductal papilloma.
- **Malignant:** mucoepidermoid carcinoma, adenoid cystic carcinoma, malignant pleomorphic adenoma.

**E. Necrotizing sialometaplasia.**

**F. Salivary gland dysfunction:** xerostomia; sialorrhea."""),
            ("General Classification, Groups 1 to 5", """(`OMS Reference` [p763], Table 39.2 A)

1. **Developmental anomalies:** aplasia or agenesis; atresia of ducts; hypoplasia; congenital fistula; aberrancy; accessory ducts and lobes.
2. **Inflammatory (sialadenitis):** bacterial (acute, chronic, recurrent parotitis of childhood); specific infections; allergic; viral (mumps, salivary inclusion disease); post-irradiation; sialadenitis of minor glands.
3. **Obstructive and traumatic:** papillary obstruction of duct; obstruction of duct lumen (e.g. sialolithiasis); obstruction from changes in and around the duct wall (strictures, stenosis, ductal atresia); salivary duct fistula; Frey's syndrome; mucocele (mucous extravasation cyst, mucous retention cyst, ranula: superficial, deep, plunging).
4. **Changes in secretion and composition in disease:** functional disorders; factors influencing flow rate; xerostomia.
5. **Ptyalism (sialorrhea):** acute inflammation (abscess, herpes, aphthae); tooth eruption; mental retardation; parkinsonism; schizophrenia; epilepsy; mercury poisoning; acrodynia; rabies; familial dysautonomia."""),
            ("General Classification, Group 6: Tumours (Revised WHO)", """(`OMS Reference` [p763], Table 39.2)

**Benign adenomas:** pleomorphic adenoma; myoepithelioma (myoepithelial adenoma); basal cell adenoma; Warthin tumour (adenolymphoma); oncocytoma (oncocytic adenoma); canalicular adenoma; sebaceous adenoma; ductal papilloma (inverted ductal papilloma, intraductal papilloma, sialadenoma papilliferum); cystadenoma (papillary, mucinous).

**Carcinomas:** acinic cell; mucoepidermoid; adenoid cystic (cylindroma); polymorphous low grade adenocarcinoma (terminal duct adenocarcinoma); epithelial-myoepithelial; basal cell; sebaceous; papillary cystadenocarcinoma; mucinous adenocarcinoma; oncocytic; salivary duct; adenocarcinoma not otherwise specified; malignant myoepithelioma; carcinoma in pleomorphic adenoma; squamous cell; small cell; undifferentiated; other carcinomas.

**Non-epithelial tumours:** angioma, lipoma, neural tumours. **Malignant lymphomas. Secondary tumours. Unclassified tumours.**

**Tumour-like lesions:** sialadenosis; oncocytosis; necrotizing sialometaplasia; benign lymphoepithelial lesion; salivary gland cysts; chronic sclerosing sialadenitis of submandibular gland (Kuttner tumour); cystic lymphoid hyperplasia in AIDS."""),
            ("General Classification, Groups 7 to 9 and Etiological Classification", """(`OMS Reference` [p763])

7. **Autoimmune disorders:** Sjogren's syndrome; benign lymphoepithelial lesions (Godwin's, Mikulicz disease).
8. **Degenerative disorders:** (a) hormonal: diabetes, acromegaly, gynaecomastia, pregnancy, menopause; (b) neurohumoral: cardiac spasm, gastric spasm, bronchial asthma; (c) dysenzymatic sialosis (hepatogenic); (d) sialosis: metabolic, drugs, hormonal, hypoglycaemic, malnutrition; (e) Sjogren's syndrome: primary, secondary, aggressive; (f) lymphoepithelial lesions (currently Mikulicz disease: Sjogren's syndrome; Mikulicz syndrome: mostly lymphomas).
9. **Age changes and oncocytosis.**

**Etiological classification (Table 39.2 B)**

| Factors | Examples |
|---|---|
| Affecting the salivary centre | Emotions (fear, excitement, depression); neurosis (endogenous depression); organic disease (brain tumour); drugs (atropine) |
| Affecting the autonomic outflow pathway | Encephalitis; brain tumour; trauma to the autonomic system; neurosurgical operation; drugs (atropine) |
| Affecting gland function | Aplasia; Sjogren's syndrome; obstruction; infection; irradiation; excision |
| Changing fluid and electrolyte balance | Dehydration; diabetes insipidus; cardiac failure; uraemia; oedema |
| Ptyalism | Abscess, herpes, aphthae; tooth eruption; mental retardation; parkinsonism; schizophrenia; epilepsy; mercury poisoning; acrodynia; rabies; familial dysautonomia |"""),
            ("Sialorrhea (Ptyalism)", """(`OMS Reference` [p764])

> **Sialorrhea or ptyalism:** "It is excessive salivation seen in affected patients."

- Mild, intermittent or continuous profuse drooling; can cause choking and social embarrassment. Not common.
- **Minor sialorrhea:** local irritation (aphthous ulcer, ill-fitting denture).
- **Idiopathic paroxysmal sialorrhea:** short episodes of **2-5 minutes**.
- **Profuse salivation:** rabies, heavy metal poisoning, lithium and cholinergic agonists.
- Also mentally retarded children, neurologically disabled persons (cerebral palsy), and after mandibular resection (poor neuromuscular control).

**Treatment:** conservative; anticholinergic (atropine); behaviour modification; physical therapy.

**Suggested surgical treatment**

- Submandibular gland resection.
- Transposition of parotid duct.
- Parotid duct ligation.
- Botulinum neurotoxin type A into the major glands (Tiigimae-Saar et al., 2012) to produce xerostomia: reduced drooling but needed GA and lasted only **2 months**."""),
            ("Xerostomia: Causes and Features", """(`OMS Reference` [p764])

> **Xerostomia:** "This is a subjective sensation of a dry mouth."

- Affects women more than men; commoner in older people (age-related fall in secretion and medications).
- **Drugs:** antihistamines, decongestants, antidepressants, antipsychotics, antihypertensives, anticholinergics.
- **Other causes:** salivary gland aplasia, ageing, excessive smoking, mouth breathing, local radiation therapy, Sjogren's syndrome, HIV infection.

**Clinical features**

- Dry mouth with foamy, thick, ropy saliva.
- Leathery, fissured tongue with atrophy of filiform papillae.
- Oral candidiasis (loss of cleansing and antimicrobial action).
- Rampant decay, with more cervical and root caries."""),
            ("Xerostomia: Management", """(`OMS Reference` [p765])

- Conservative treatment and maintenance of oral hygiene.
- Sialogogues (pilocarpine): **systemic pilocarpine 5-10 mg, 3 or 4 times daily**.
- Sugarless chewing gum.
- Topical fluoride to the teeth.
- **Bromhexine 8 mg three times daily** in adults.
- Modification of medications in elderly patients."""),
        ],
        [("Sialorrhea versus Xerostomia", ["Feature", "Sialorrhea", "Xerostomia"],
          [["Complaint", "Drooling", "Dry mouth"], ["Typical drug cause", "Lithium, cholinergic agonists", "Antihistamines, anticholinergics"], ["Drug treatment", "Atropine", "Pilocarpine, bromhexine"]])],
        "tree classification with the branches developmental, enlargement (inflammatory and non-inflammatory), cysts, tumours, necrotizing sialometaplasia and dysfunction.",
        [
            ("Define sialorrhea.", "Excessive salivation (OMS Reference [p764])."),
            ("Define xerostomia.", "Subjective sensation of a dry mouth (p764)."),
            ("Define aberrancy.", "Ectopic salivary gland (p764)."),
            ("What is atresia in Table 39.3?", "Absence of the duct (p764)."),
            ("What is Kuttner tumour?", "Chronic sclerosing sialadenitis of the submandibular gland (p763)."),
            ("Another name for Warthin tumour?", "Adenolymphoma (p763)."),
            ("Another name for adenoid cystic carcinoma?", "Cylindroma (p763)."),
            ("Episode length of idiopathic paroxysmal sialorrhea?", "2 to 5 minutes (p764)."),
            ("Drug for sialorrhea?", "Atropine (p764)."),
            ("How long did botulinum toxin last?", "2 months (p764)."),
            ("Dose of systemic pilocarpine?", "5 to 10 mg, 3 or 4 times daily (p765)."),
            ("Dose of bromhexine?", "8 mg three times daily in adults (p765)."),
            ("Caries pattern in xerostomia?", "Rampant cervical and root caries (p764)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "saliv_ch39_sialolithiasis",
        "Sialolithiasis: Etiopathogenesis, Clinical Features, Investigations and Complications",
        "14 min read",
        [
            "Sialolithiasis: formation of salivary stones causing mechanical obstruction of flow; over 50% of major gland disease (OMS Reference, p765).",
            "Sites: submandibular 80-94%, parotid 5-18%, sublingual 2% or less; males slightly more (4:3); 3rd to 5th decades (p765).",
            "Gout is the only systemic disease known to cause salivary calculi (uric acid) (p765).",
            "Meal time syndrome: pain and swelling during and after eating (p766).",
            "80-90% of submandibular stones are radio-opaque; 50-80% of parotid stones are radiolucent (p766).",
        ],
        "Swelling that comes with food and goes with rest is a duct stone until proved otherwise.",
        (
            ["Define sialolithiasis. Discuss the etiology, clinical features, investigations and management of submandibular sialolithiasis."],
            ["Sialolith.", "Meal time syndrome.", "Why are stones common in the submandibular gland?"],
            ["Commonest site of a sialolith?", "Which systemic disease causes salivary stones?", "View for a Wharton's duct stone?"],
        ),
        [
            ("Definition and Epidemiology", """(`OMS Reference` [p765])

> **Sialolithiasis:** "Sialolithiasis is the formation of sialolith (salivary calculi, salivary stone) in the salivary duct or the gland resulting in the mechanical obstruction of the salivary flow."

- A sialolith is a calcareous substance in the parenchyma or duct of major or minor glands.
- Accounts for **more than 50%** of diseases of the major glands and is the **most common cause of acute and chronic infections** of the salivary glands.
- **3rd to 5th decades**; slightly more in males (**4:3**).
- **Submandibular duct or gland 80-94%**, parotid **5-18%**, sublingual **2% or less**.
- Simultaneous stones in more than one gland are rare, as is bilateral involvement; **multiple stones in one duct or gland are common**."""),
            ("Etiology and Predisposing Factors", """(`OMS Reference` [p765])

The exact pathogenesis is **unknown**. Factors thought responsible:

- Dehydration (more viscous, concentrated saliva).
- Reduced food intake, fasting, anorexia (less demand, stasis).
- Drugs that lower saliva: antihistamines, antihypertensives, antipsychotics, antidepressants, anticholinergics, diuretics.
- Lack of saliva from ageing, inflammation, local irritation, Sjogren's xerostomia, tobacco smoking, hypercalcaemia, head and neck radiotherapy.

Stagnation builds an **organic nidus**, which calcifies. **Gout is the only systemic disease known to cause salivary calculi**, composed of uric acid.

**Predisposing factors**

- Alkaline pH of saliva.
- Long tortuous duct lying lower than its orifice.
- Neurohumoral condition causing stagnation.
- A nidus or matrix for calculus formation.
- A metabolic mechanism favouring precipitation of salts into the matrix with coexisting inflammation."""),
            ("Why the Submandibular Gland", """(`OMS Reference` [p765])

- More **alkaline, mucinous, thicker** secretion.
- **Tortuous** duct with an **uphill** course against gravity; **dependent** gland.
- **Wider lumen** with a **smaller, tighter orifice**.
- Long curved duct traps organic debris.
- Secretion **higher in calcium and phosphate**."""),
            ("The Sialolith", """(`OMS Reference` [p765-p766])

- Calcified mass with **laminated** inorganic layers round a central nidus, from crystallisation of salivary solutes; inorganic at the periphery.
- Minerals: forms of calcium phosphate such as **hydroxyapatite** and **octacalcium phosphate**.
- **Nidus:** desquamated epithelial cells, bacteria, foreign particles, bacterial products, glycoproteins, mucopolysaccharides.
- Reported foreign bodies: toothbrush bristles, fingernail sliver, wood splinter, hair, blade of grass (printed "blade of glass"), fish bones.
- Grows about **1 mm a year**; yellowish white; single or multiple; round, ovoid or elongated; may reach 2 cm or more.
- Commonly **1-10 mm**; giant stones over **3.5 cm** occur (Ledesma-Montes et al. reported only 16 giant sialoliths of 1.5-7 cm)."""),
            ("Clinical Features", """(`OMS Reference` [p766])

- Any age; common in the middle aged. **Most common salivary disease in adults** and second most common in children (after mumps).
- Major cause of **unilateral** diffuse (or focal, in the duct) parotid or submandibular swelling.
- **Meal time syndrome:** moderate to severe pain with psychic stimulation of flow; pain and swelling during and after eating. The swelling may be diffuse and resemble cellulitis, then subsides at rest and recurs with stimulation, until complete obstruction or infection sets in.
- Obstruction raises pressure and causes severe pain; secondary infection often supervenes with **fever**.
- Tenseness, tenderness, trismus, reduced or absent flow, purulent discharge at the orifice.
- **Bimanual palpation** of the floor of the mouth along the duct may find the stone; saliva cannot be milked from the orifice.
- Occasionally symptomless: only a firm palpable mass in the peripheral duct or gland."""),
            ("Investigations", """(`OMS Reference` [p766])

- **Radiographs:** AP, lateral and lateral oblique mandibular views for a stone in the hilum or gland substance; **mandibular occlusal view** for a stone in Wharton's duct.
- **Submandibular stones:** 80-90% radio-opaque; 30% multiple; "20-43% radiolucent" is also printed. The two radio-density figures do not add up and are quoted as they stand.
- **Parotid stones:** 50-80% radiolucent; 60% multiple.
- Small intraglandular stones may be missed because they are radiolucent; they are removed by sialadenectomy.
- 15-20% of sialoliths appear as elongated smooth cylindrical radio-opacities in the duct, and round or oval in the gland.
- **Xeroradiography** for radiolucent stones.
- **Scintigraphy, MRI** in selected cases.
- **Ultrasonography:** operator dependent, detects stones larger than 2 mm, inexpensive and non-invasive.
- **Sialography:** locates the calculus.
- **CT:** for chronic problems with gland enlargement."""),
            ("Complications", """(`OMS Reference` [p766])

- Bacterial infection from long obstruction: chronic recurrent and acute suppurative sialadenitis.
- **Sialoangiectasis:** dilatation of the gland and duct system from stasis (stone, stricture or chronic infection).
- Retention of saliva forming mucoceles (mucous retention phenomenon).
- Rarely, **atrophy** of the gland from complete obstruction."""),
        ],
        [("Submandibular versus Parotid Stones", ["Feature", "Submandibular", "Parotid"],
          [["Frequency", "80-94%", "5-18%"], ["Radiodensity", "80-90% radio-opaque", "50-80% radiolucent"], ["Multiple", "30%", "60%"], ["Best plain view", "Mandibular occlusal, lateral oblique", "Intrabuccal periapical film"]])],
        "flowchart from stasis and organic nidus to laminated calcification, obstruction, meal time swelling and infection.",
        [
            ("Define sialolithiasis.", "Formation of sialolith in the duct or gland causing mechanical obstruction of salivary flow (OMS Reference [p765])."),
            ("Share of major gland disease?", "More than 50% (p765)."),
            ("Sex ratio?", "Male to female 4:3 (p765)."),
            ("Commonest gland?", "Submandibular, 80 to 94% (p765)."),
            ("Systemic disease causing calculi?", "Gout, uric acid stones (p765)."),
            ("Minerals in a sialolith?", "Hydroxyapatite, octacalcium phosphate and other calcium phosphates (p765)."),
            ("Rate of growth?", "About 1 mm a year (p766)."),
            ("Usual size?", "1 to 10 mm; giant over 3.5 cm (p766)."),
            ("What is meal time syndrome?", "Pain and swelling during and after eating from duct obstruction (p766)."),
            ("Proportion of radio-opaque submandibular stones?", "80 to 90% (p766)."),
            ("Smallest stone seen on ultrasound?", "Over 2 mm (p766)."),
            ("View for Wharton's duct stone?", "Mandibular occlusal (p766)."),
            ("What is sialoangiectasis?", "Dilatation of gland and duct system from stasis (p766)."),
        ],
    ),
]
