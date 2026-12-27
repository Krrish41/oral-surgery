# -*- coding: utf-8 -*-
"""
Chapter 2 (OMS Reference, PDF pages 49-57), part C: biopsy and screening.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_C = [
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "prin_ch02_biopsy",
        "Biopsy: Definition, Aims, Indications and Suspicion of Malignancy",
        "12 min read",
        [
            "Biopsy: removal of representative tissue from a living subject for histological microscopic evaluation and diagnosis (OMS Reference, p49).",
            "Biopsy a lesion persisting more than 15 days without cause, or an inflammatory lesion not responding in 10-14 days (p50).",
            "Red flags: erythroplasia, ulceration, duration over 15 days, rapid growth, bleeding, induration, fixation (p50).",
            "Tobacco is responsible for 80-90% of oral cancers; heavy alcohol with heavy tobacco raises risk up to 100 fold (p50).",
            "Yearly oral check above 40 years, once in 3 years from 20 to 39 (p50).",
        ],
        "A screening test never replaces a scalpel biopsy.",
        (
            ["Define biopsy. Describe its indications, types and principles."],
            ["Lesions suspicious of malignancy.", "Indications for biopsy.", "Guidelines for evaluating oral lesions."],
            ["What does the word biopsy mean?", "Who introduced the concept of biopsy?"],
        ),
        [
            ("Definition and History", """(`OMS Reference` [p49])

> **Biopsy:** "The term biopsy most often indicates the removal of suitably representative tissue from a living subject for histological microscopic evaluation and analysis to obtain diagnosis."

- Greek: **bios** = life, **opsy** = to look.
- As printed: "Ruge and Johamvert in 1870, in Berlin, first introduced a concept of biopsy. In 1889, Emarch emphasized on the confirmation of the diagnosis via biopsy." (**Extra:** Emarch is usually spelled Esmarch.)
- In evidence based medicine the use of biopsy cannot be overemphasized."""),
            ("Aims and Steps", """(`OMS Reference` [p49])

**Aims**

- Establish diagnosis; grade the tumor; detect receptors
- Mass screening in community detection programs
- Detect enzymes and antigens
- Monitor treatment, recurrence and prognosis; research
- Microbiological studies; medicolegal purpose

**Steps**

1. Detailed health history
2. History of the lesion
3. Thorough clinical examination
4. Radiological examination
5. Laboratory investigations
6. Choosing the method to obtain the specimen"""),
            ("Indications", """(`OMS Reference` [p50])

- Lesion persisting **more than 15 days** with no apparent cause
- Inflammatory lesion not responding to local treatment after **10-14 days**
- Persistent hyperkeratotic surface change
- Persistent visible or palpable swelling beneath relatively normal tissue
- Persistent inflammatory change of unknown cause
- Lesions interfering with local function
- Bone lesions not identified clinically or radiographically
- Any lesion with characteristics of malignancy"""),
            ("Suspicion of Malignancy", """(`OMS Reference` [p50])

| Sign | Description |
|---|---|
| Erythroplasia | Totally red or speckled red |
| Ulceration | Ulcerated or presents as an ulcer |
| Duration | More than 15 days |
| Growth rate | Rapid growth |
| Bleeding | Bleeds on gentle manipulation or without it |
| Induration | Lesion and surrounding tissue firm |
| Fixation | Attached to adjacent structures or base |"""),
            ("Oral Cancer Facts and Screening", """(`OMS Reference` [p50])

- Oral cancer is the **6th** most common cancer. As printed, with early detection "the survival rate is around 5 years in 76%".
- Tobacco: **80-90%** of oral cancers. A pack of cigarettes a day: **4.5 times** risk. Six drinks a day: **3.3 times**; 7 to 9 drinks: 15 times. Heavy alcohol plus heavy tobacco: up to **100 fold**.
- Take the history of risk factors and motivate the patient to reduce them.
- **Yearly** check above 40 years; **once in 3 years** at 20-39.
- Late cancers are easily detected, early ones are not. More than half have metastasis at diagnosis, and only 50% of these have 5 year survival."""),
            ("Guidelines for Evaluating Oral Lesions", """(`OMS Reference` [p50])

| Lesion | Action |
|---|---|
| Suspicious of malignancy | Refer for immediate biopsy |
| Due to infection (herpes, candidiasis) | Treat promptly |
| Obvious cause (trauma, aphthous ulcer) | Palliative treatment and observe until resolved |
| Looks harmless, cause unexplained | Brush biopsy or other screening |
| Positive screening | Scalpel biopsy |"""),
        ],
        [("Screening test versus biopsy", ["Feature", "Screening adjunct", "Scalpel biopsy"],
          [["Role", "Flags suspicious lesions", "Confirms diagnosis"], ["Use", "Harmless looking lesions", "Positive screen or suspicious lesion"]])],
        "a decision tree: suspicious, infective, obvious cause, or unexplained harmless lesion, each with its action.",
        [
            ("Define biopsy.", "Removal of representative tissue from a living subject for histological diagnosis"),
            ("Meaning of the word?", "Bios life, opsy to look"),
            ("Duration that mandates biopsy?", "More than 15 days"),
            ("Trial period for an inflammatory lesion?", "10-14 days"),
            ("Colour sign of malignancy?", "Erythroplasia"),
            ("Name four other red flags.", "Ulceration, induration, bleeding, fixation"),
            ("Rank of oral cancer?", "6th most common cancer"),
            ("Tobacco share in oral cancer?", "80-90%"),
            ("Alcohol and tobacco together?", "Risk up to 100 fold"),
            ("Screening interval above 40?", "Yearly"),
            ("Screening interval 20 to 39?", "Once in 3 years"),
            ("Harmless unexplained lesion?", "Brush biopsy or other screening"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 13
    _topic(
        "prin_ch02_screening",
        "Screening Adjuncts: Cytology, Toluidine Blue, Brush Biopsy and Light Based Tests",
        "14 min read",
        [
            "Exfoliative cytology (Pap smear) was introduced by Papanicolaou and Traunt for uterine cancer; five classes (OMS Reference, p50-p51).",
            "Toluidine blue: 1% for 20 s between 1% acetic acid rinses; dark blue positive, light blue doubtful (p51).",
            "TBO sensitivity and specificity 78-100% (p51).",
            "A TBO positive but unsuspicious lesion is rechecked after 10-14 days (p51).",
            "Oral CDx brush biopsy (2000) samples all three epithelial layers (p51).",
            "VELscope: blue light 400-460 nm; abnormal tissue looks darker. ViziLite: abnormal tissue looks white (p52).",
        ],
        "VELscope abnormal is dark; ViziLite abnormal is white.",
        (
            ["Discuss the adjunctive screening methods for oral cancer."],
            ["Exfoliative cytology.", "Toluidine blue test.", "Brush biopsy.", "Light based detection systems."],
            ["Composition of toluidine blue solution.", "Classes of cytology report."],
        ),
        [
            ("Mass Screening Methods", """(`OMS Reference` [p50])

Adjuncts, **not a substitute for surgical biopsy**:

- Exfoliative cytology
- Toluidine blue detection test
- Oral CDx brush biopsy
- Light based detection: VELscope, ViziLite Plus, Microlux DL"""),
            ("Exfoliative Cytology", """(`OMS Reference` [p50-p51])

> **Cytology:** "Cytology is a branch of pathology dealing with diagnosis at cellular level."

- Examination of cells removed physically and their architecture. Introduced by **Papanicolaou and Traunt** (special stain; "Pap smear") to monitor large areas for dysplasia.
- Most used to screen oral malignancy; helpful in monitoring postradiation change, herpes and pemphigus. For epithelial surface lesions.
- **Method:** scrape repeatedly with a moistened tongue depressor or spatula, smear on a slide, fix at once, stain (such as Gram stain).
- Blood, urine, CSF and aspirates can also be studied.

| Class | Report |
|---|---|
| 1 | Normal |
| 2 | Atypical: minimal atypia, no evidence of malignancy |
| 3 | Intermediate: wider atypia, may suggest cancer, not clear cut |
| 4 | Suggestive of cancer: few malignant, many borderline cells |
| 5 | Positive: obviously malignant cells |

**Disadvantages:** not very reliable (false positives); trained cytologists not available everywhere; only superficial cells obtained."""),
            ("Toluidine Blue: Dye and Uses", """(`OMS Reference` [p51])

- **Tolonium chloride (TBO):** blue, cationic (basic), thiazine, metachromatic vital dye with high affinity for acidic tissue components; stains DNA and RNA rich tissue. Nucleic acids royal blue, polysaccharides purple.
- Also used in histology (mast cell granules, mucin, cartilage), chromosome staining, forensic work, neuropathy; binds negatively charged mitochondrial membranes.
- Highlights mucosal dysplasia: chooses biopsy site, judges margins at excision, finds satellite tumors.

**Solution: 100 mL of 1% TBO**

| Constituent | Amount |
|---|---|
| TBO powder | 1 g |
| 1% acetic acid | 10 mL |
| Absolute alcohol | 4.19 mL |
| Distilled water | 86 mL (pH 4.5) |"""),
            ("Toluidine Blue: Method and Reading", """(`OMS Reference` [p51])

Apply by cotton swab for obvious lesions, or as a rinse when none is detected.

1. Rinse twice with water for 20 s (debris)
2. 1% acetic acid for 20 s (ropey saliva)
3. 1% TBO for 20 s
4. Two rinses with 1% acetic acid (mechanically retained stain)
5. Rinse with water

| Colour | Reading |
|---|---|
| Dark blue (royal or navy) | Positive |
| Light blue | Doubtful |
| No colour | Negative |

Sensitivity and specificity **78-100%**.

**Uses:** mass camp screening; adjunct to examination; delineate margins and biopsy site; detect multicentric or second tumor; follow up after treatment. A clinically unsuspicious but TBO positive lesion (irritation or inflammation) is re-examined after **10-14 days**; if still positive, biopsy. **Lugol's iodine** was used earlier (brown or black from iodine with glycogen)."""),
            ("Oral CDx Brush Biopsy", """(`OMS Reference` [p51-p52])

- A hybrid of FNAB and exfoliative cytology; a screening test with **computer assisted** microscopic analysis; introduced in **2000**.
- A nylon brush collects **all three layers** including basal (complete transepithelial sample), unlike older cytology.
- Reliable, noninvasive, simple, chairside, painless.
- **Method:** kit brush has two cutting surfaces (flat end and circular border); press firmly and rotate **5 to 10 or more times** clockwise according to thickness; transfer to slide; alcohol fix; send to the laboratory.
- Results: **atypical, positive, negative** with colour printout. Positive: plan scalpel biopsy."""),
            ("Light Based Detection", """(`OMS Reference` [p52])

| System | How it works | Abnormal tissue |
|---|---|---|
| VELscope (narrow emission tissue fluorescence) | Portable; blue excitation light 400-460 nm; normal mucosa gives pale green autofluorescence seen through a narrow band filter | **Darker** (less autofluorescence) |
| ViziLite Plus and Microlux DL | Rinse with 1% acetic acid, inspect with blue white light; baseline screening | **White**; normal is light blue |

The section heading also names chemiluminescence."""),
        ],
        [("Cytology versus brush biopsy", ["Feature", "Exfoliative cytology", "Oral CDx brush"],
          [["Cells", "Superficial only", "All three epithelial layers"], ["Reading", "Five classes", "Atypical, positive, negative"], ["Analysis", "Manual", "Computer assisted"]])],
        "a toluidine blue sequence: water, acetic acid, dye, acetic acid, water, with the three readings.",
        [
            ("Who introduced exfoliative cytology?", "Papanicolaou and Traunt"),
            ("Class 5 cytology?", "Positive for cancer"),
            ("Class 3 cytology?", "Intermediate"),
            ("Main drawback of cytology?", "False positives and only superficial cells"),
            ("Chemical name of toluidine blue?", "Tolonium chloride"),
            ("pH of the TBO solution?", "4.5"),
            ("Acid used in the technique?", "1% acetic acid"),
            ("Positive TBO colour?", "Dark royal or navy blue"),
            ("Recheck interval for doubtful irritation?", "10-14 days"),
            ("Layers sampled by brush biopsy?", "All three including basal"),
            ("VELscope wavelength?", "400-460 nm"),
            ("Abnormal tissue under ViziLite?", "Appears white"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 14
    _topic(
        "prin_ch02_biopsy_methods",
        "Methods of Biopsy: FNAC, Core, Punch, Incisional and Excisional",
        "14 min read",
        [
            "Three groups: closed indirect, closed image guided, open direct (OMS Reference, p52).",
            "FNAC uses a 23-26 G needle; rules out a vascular lesion before surgery (p52).",
            "Punch diameter 4 to 10 mm (p53).",
            "Incisional wedge: length about three times width; narrow deep is better than broad shallow (p53).",
            "Excisional biopsy suits lesions under 1 cm, removed with 2-3 mm of normal tissue if benign (p54).",
            "Never incise a vascular lesion for biopsy (p53).",
        ],
        "Aspirate every radiolucency before you open it.",
        (
            ["Classify biopsy techniques and describe incisional and excisional biopsy."],
            ["FNAC.", "Punch biopsy.", "Core needle biopsy.", "Incisional biopsy."],
            ["Needle gauge for FNAC.", "Which area is chosen in leukoplakia?"],
        ),
        [
            ("Classification", """(`OMS Reference` [p52])

| Group | Methods |
|---|---|
| A. Closed indirect | Fine needle aspiration cytology (FNAC); core needle; punch; loop; endoscopic (curative or diagnostic) |
| B. Closed image guided | Stereotactic (image intensifier); ultrasound, CT or MRI guided |
| C. Open direct | Incisional; excisional (marginal, wide, local, radical) |"""),
            ("FNAC", """(`OMS Reference` [p52])

A fine needle (**23-26 G**) punctures the lesion; cells, fluid and fragments are aspirated; the needle is rotated and withdrawn; smear is stained and studied. May not always be significant. Painless, speedy, inexpensive, bedside.

**Indications**

- Presence and type of fluid in a lesion
- Exploring an intraosseous lesion
- Ruling out a vascular lesion before open surgery
- Community screening of head and neck masses
- Difficult areas with ultrasound, CT or MRI guidance"""),
            ("Core Needle and Punch Biopsy", """(`OMS Reference` [p52-p53])

**Core needle (fine needle cutting) biopsy**

- Tru-cut, Abram's, Silverman's, Menghini's wide bore needles: outer needle with trocar point 8 SWG with Luer lock mount, inner square cut needle 11 SWG, stilette.
- A core of deep tissue is taken at **45 degrees**, air dried or fixed in **95% ethanol**, stained.
- Grades malignant tumors and invasiveness; image guidance shows location and depth; vacuum assisted suction gets large samples; mechanical guns.

**Punch biopsy**

- Simple, inexpensive, under local anesthesia; alternative to incisional biopsy.
- Cylindrical circular blade, **4 to 10 mm**, pushed through full thickness and rotated; base cut with curved scissors.
- For inaccessible mucosal sites and flat or mucocutaneous lesions: erythroplakia, pemphigus vulgaris, lupus erythematosus, vesicles, ulcers.
- Some crush or distortion; small punches need no suture; difficult on mobile tissue (soft palate, floor of mouth)."""),
            ("Incisional Biopsy", """(`OMS Reference` [p53-p54])

> "An incisional biopsy is a biopsy that samples only a particular portion or representative part of a lesion."

Sample more than one area if a large lesion differs in places; include normal tissue.

**Indications:** large lesions needing planning; hazardous location; great suspicion of malignancy.

**Technique**

- Wedge; **length about three times width**; narrow deep better than broad shallow
- Margins into normal tissue on the deep surface
- Avoid the necrotic centre of large tumors
- **Avoid electrocautery:** fulguration artifact (carbonized layer, thermal necrosis and damage zones) hampers interpretation
- **Never** in vascular lesions or hemangiomas (use laser or cryosurgery for ablation)

**Choice of site**

| Lesion | Site |
|---|---|
| Lichen planus, lichenoid, mucocutaneous | Nonerosive area |
| Vesiculobullous | Adjacent to the bulla, intact epithelium |
| Leukoplakia, erythroplakia | Nonhomogeneous speckled area (more dysplasia); more than one if extensive or multiple |"""),
            ("Excisional Biopsy", """(`OMS Reference` [p54])

- The entire lesion is excised in toto at one sitting: diagnostic and curative.
- **Indications:** small lesions under **1 cm** that look benign; complete excision with normal margin possible without mutilation.
- **Technique:** whole lesion with **2-3 mm** of normal looking tissue if benign.

With all investigations, the final diagnosis is reached and medical or surgical treatment decided."""),
        ],
        [("Incisional versus excisional biopsy", ["Feature", "Incisional", "Excisional"],
          [["Tissue", "Representative part", "Whole lesion"], ["Lesion", "Large or suspicious", "Under 1 cm, benign looking"], ["Purpose", "Diagnosis", "Diagnosis and cure"]])],
        "an incisional wedge with length three times width reaching into normal tissue, beside an excisional ellipse with 2 to 3 mm margin.",
        [
            ("Gauge of FNAC needle?", "23-26 G"),
            ("Why aspirate before surgery?", "To rule out a vascular lesion"),
            ("Name core biopsy needles.", "Tru-cut, Abram's, Silverman's, Menghini's"),
            ("Angle of core biopsy approach?", "45 degrees"),
            ("Punch diameters?", "4 to 10 mm"),
            ("Where is punch biopsy difficult?", "Soft palate and floor of mouth"),
            ("Incisional wedge ratio?", "Length three times width"),
            ("Which tumor tissue is avoided?", "Necrotic centre"),
            ("Why avoid cautery?", "Fulguration artifact"),
            ("Site in vesiculobullous disease?", "Adjacent to the bulla with intact epithelium"),
            ("Site in leukoplakia?", "Speckled nonhomogeneous area"),
            ("Size limit for excisional biopsy?", "Less than 1 cm"),
            ("Margin for a benign lesion?", "2-3 mm"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 15
    _topic(
        "prin_ch02_biopsy_principles",
        "Biopsy Principles, Specimen Care, Intraosseous Biopsy and Intraoperative Tests",
        "14 min read",
        [
            "Informed written consent; block anesthesia preferred; never inject into the lesion (OMS Reference, p54-p55).",
            "Margins: 2-3 mm if benign, 5 mm or more if malignant, vascular, pigmented or diffuse (p55).",
            "Fix at once in 10% neutral buffered formalin, at least ten times the specimen volume (p55).",
            "Orient the specimen with a silk suture at a known margin (p56).",
            "Aspirate any radiolucent lesion before surgical exploration (p56).",
            "Sentinel node is the first node draining a malignant tumor; frozen section gives rapid margin assessment (p56).",
        ],
        "If the report does not match your clinical impression, repeat the biopsy.",
        (
            ["Describe the principles to be followed during a biopsy procedure and the handling of the specimen."],
            ["Specimen fixation.", "Intraosseous biopsy.", "Sentinel node biopsy.", "Frozen section."],
            ["Which fixative for electron microscopy?", "When should a dentist refer for biopsy?"],
        ),
        [
            ("Consent, Anesthesia, Stabilization", """(`OMS Reference` [p54-p55])

- **Informed written consent** with indications and possible risks.
- **Block** anesthesia preferred; distant infiltration if block impossible; **never inject into the lesion** (edema or distortion artifact).
- **Stabilize** by digital pressure, special retractors or forceps, retraction sutures, towel clips."""),
            ("Hemostasis, Incision, Handling", """(`OMS Reference` [p55])

- **Hemostasis:** avoid suction; gauze compresses usually enough; gauze wrapped low volume suction if needed.
- **Incisions:** with a scalpel; converging; beyond the suspected depth; parallel to important structures.
- **Margins:** 2-3 mm of normal tissue if benign; **5 mm or more** if malignant, vascular, pigmented or diffuse.
- **Handling:** direct handling causes **crush artifact** altering cell architecture."""),
            ("Fixation", """(`OMS Reference` [p55])

- Fix to stop autolysis before reaching the laboratory: immediately into **10% neutral buffered formalin** (4% formaldehyde), completely immersed.
- Volume at least **ten times** the specimen.
- Formalin forms intermolecular bridges between proteins and crosslinks end groups.
- **Electron microscopy:** glutaraldehyde. **Cytogenetics:** universal transport medium stored at 4 degrees C.
- Send soft and bone or tooth tissue separately, or inform the pathologist. Mineralized tissue may need **decalcification**."""),
            ("Margins, Closure, Data Sheet", """(`OMS Reference` [p56])

- **Orientation:** silk suture at one known margin; illustrations help.
- **Closure:** punch wounds may be left unsutured; incisional wounds usually close primarily (undermine if needed); elliptical wounds on hard palate or attached gingiva may heal by secondary intention.
- **Data sheet and label at once:** demographics, unit and consultant, nature and appearance of lesion, site, type of procedure, provisional diagnosis, date of collection, previous reports, clinical features, intraoperative notes, radiological and laboratory findings."""),
            ("Intraosseous Biopsy", """(`OMS Reference` [p56])

**Indications:** intraosseous lesion not responding to routine dental treatment, or unrelated to the dentition.

- Palpate and compare sides. **Aspirate any radiolucent lesion before exploration:** solid, fluid filled, vascular or without contents.

**Principles**

- Mucoperiosteal flaps with adequate access; incisions over sound bone
- Consider cortical perforation in flap design; full thickness flaps
- Avoid major neurovascular structures and roots
- Submit osseous windows with the specimen; enlarge existing perforations for access
- Consistency and nature decide ease of removal; incisional biopsy removes only a section
- Irrigate thoroughly and reapproximate soft tissue"""),
            ("Results and Referral", """(`OMS Reference` [p56])

- Result not matching clinical impression: **repeat**.
- Check that an expert oral pathologist saw it.
- Malignancy reported in a doubtful case: also plan a repeat biopsy.

**Refer** when the patient's health needs special management you cannot give, when size and difficulty exceed your skill, or when you are concerned about malignancy."""),
            ("Sentinel Node, Frozen Section, Histopathology", """(`OMS Reference` [p56-p57])

**Intraoperative lymphatic mapping (sentinel node biopsy)**

> "Sentinel node is the first lymph node to receive lymphatic drainage from a malignant tumor."

A dye and a radioactive agent are injected; the nodes "light up", detected by the dye and a gamma camera. A negative sentinel node usually removes the need to take more distant nodes.

**Frozen section:** rapid histology to confirm clear margins. Unfixed tissue is frozen with CO2 in a cryostat "to -20 to -300 degrees C" (as printed) and cut at 1 micrometre, stained, read for a quick decision.

**Extra (not from the source):** cryostats usually work near -20 to -30 degrees C; the printed -300 is below absolute zero and is a misprint.

**Histopathological evaluation** is the final, confirmatory test; it needs expertise, and the clinician must plan before biopsy."""),
        ],
        [("Fixatives and media", ["Purpose", "Fixative or medium"],
          [["Routine histology", "10% neutral buffered formalin"], ["Electron microscopy", "Glutaraldehyde"], ["Cytogenetics", "Universal transport medium at 4 degrees C"]])],
        "a specimen bottle with ten volumes of formalin and a suture tagged margin on the specimen.",
        [
            ("Preferred anesthesia for biopsy?", "Block anesthesia"),
            ("Why not inject into the lesion?", "Edema and distortion artifact"),
            ("Why avoid suction?", "The source advises gauze for hemostasis and no direct suction"),
            ("Margin for suspicious lesion?", "5 mm or more"),
            ("Routine fixative?", "10% neutral buffered formalin"),
            ("Volume of fixative?", "At least ten times the specimen"),
            ("Fixative for electron microscopy?", "Glutaraldehyde"),
            ("How is the specimen oriented?", "Silk suture at a known margin"),
            ("Before opening a radiolucency?", "Aspirate it"),
            ("Report disagrees with clinical impression?", "Repeat the biopsy"),
            ("Define sentinel node.", "First lymph node draining a malignant tumor"),
            ("Use of frozen section?", "Rapid assessment of clear margins"),
        ],
    ),
]
