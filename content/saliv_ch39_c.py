# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 10, Salivary Gland Disorders
Chapter 39: Diseases of the Salivary Glands (OMS Reference, PDF pages 755-796), part C

12. Sialography
13. Plain radiography, radionuclide imaging, CT, MRI and ultrasound
14. Clinical examination, differential diagnosis and sialochemistry
15. Parotidectomy and identification of the facial nerve
16. Submandibular gland excision and complications of salivary surgery
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.saliv_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "saliv_ch39_sialography",
        "Sialography: Indications, Contraindications, Technique and Interpretation",
        "17 min read",
        [
            "First performed by Carpy in 1902 with mercury; used mainly for parotid and submandibular glands (OMS Reference, p783).",
            "Contraindicated in iodine or contrast allergy, acute infection and before thyroid function tests (p783).",
            "Three phases: ductal, acinar, postevacuation (p783-p784).",
            "Contrast: 0.76-1.0 mL parotid, 0.5-0.75 mL submandibular (p785).",
            "Normal parotid is tree in winter, normal submandibular bush in winter (p779-p780).",
        ],
        "Name the pattern and you have the diagnosis: sausage, ball in hand, pruned tree, cherry blossom.",
        (
            ["Define sialography. Describe its indications, contraindications, technique and interpretation."],
            ["Phases of sialography.", "Contrast media for sialography.", "Sialographic appearances in disease."],
            ["Appearance in Sjogren's syndrome?", "Why is sialography contraindicated in acute infection?", "Dye volume for the parotid?"],
        ),
        [
            ("Definition and History", """(`OMS Reference` [p783])

> **Sialography:** "It is a specialized radiographic procedure performed for detection of disorders of the major salivary glands (usually parotid and submandibular glands)."

- First performed by **Carpy in 1902**, using **mercury** as contrast.
- Examines both parenchymal (acinar) and ductal abnormalities.
- The duct is cannulated and filled with a water or oil based radio-opaque agent, showing the internal architecture, location and integrity of the gland."""),
            ("Indications", """(`OMS Reference` [p783])

- Calculi or foreign bodies, obstruction, dilatation or narrowing of the duct.
- Extent of gland destruction secondary to obstruction.
- Fistulae, diverticula, strictures.
- Recurrent swelling, inflammatory processes, abscess cavity.
- Tumour: size, location, origin, extraglandular mass.
- Selecting a biopsy site.
- Outlining the plane of the facial nerve before biopsy or dissection.
- Residual stone or tumour, fistula, stenosis or retention cyst after lithotomy or other surgery."""),
            ("Contraindications", """(`OMS Reference` [p783])

- **Allergy to iodine or other contrast media.** Ask every patient about reactions: marked urticaria, dyspnoea, asthmatic attacks, anaphylaxis.
- **Acute inflammation or infection** (e.g. acute suppurative sialadenitis): contrast irritates; risk of duct rupture and extravasation into an inflamed gland; retrograde dissemination of pyogenic organisms.
- **Forthcoming thyroid function tests:** absorbed iodine may interfere; defer sialography or do the tests first."""),
            ("Phases", """(`OMS Reference` [p783-p784])

**1. Ductal phase:** begins with retrograde injection and ends when the parenchyma starts to become hazy. Normal parotid ducts look like a **leafless tree** with progressive tapering. Accessory parotid ducts often fill now. Spot films: AP, puffed cheek AP, lateral.

- Wharton's duct has a **vertical or superficial segment** below mylohyoid and a **horizontal or deep segment** above it; the deep segment joins the sublingual (Bartholin's) duct before entering the mouth.
- Its normal system shows **abrupt** changes of calibre, unlike the orderly branching in the parotid.
- Submandibular films: horizontal portion, AP, lateral oblique, intraoral occlusal or submentovertex (deep segment).

**2. Acinar phase:** from completion of ductal filling until generalised density of the gland. Parotid: AP and lateral. Submandibular: AP and oblique lateral.

**3. Evacuation phase:** assesses secretory function and brings out ductal pathology. Subphase 1, about **60 seconds**, unstimulated clearing. Subphase 2, clearing after a sialogogue (lemon juice), only if clearing was incomplete.

**Causes of incomplete clearing:** sialolith or stricture; extraductal or extravasated contrast; collection in abscess cavities; underlying physiological abnormality."""),
            ("Contrast Media", """(`OMS Reference` [p784])

| Feature | Lipid soluble (oil based) | Water soluble |
|---|---|---|
| Iodine | **37%** (e.g. Ethiodol) | **28-38%** (Hypaque 50%, Hypaque M 75%, Renografin 60 and 76%, Sinografin, Isopaque, Triosil, Dionosil) |
| Viscosity | High; needs higher injection pressure | Low viscosity and surface tension; mixes with saliva |
| Opacification | Optimal for acini and ducts; not diluted or absorbed | Poorer; diluted by saliva and rapidly absorbed, peripheral ducts and acini poorly shown |
| Discomfort | Greater pain | Little pain |
| Calculus | May be pushed backwards | Coats and outlines calculi better |
| Extravasation | Not readily resorbed; spray artifacts on later CT; foreign body reaction, inflammation, granuloma | Residual contrast absorbed and excreted by the kidney |"""),
            ("Equipment and Procedure", """(`OMS Reference` [p784-p785])

**Equipment:** polyethylene tubing with a blunt metal tip with **side holes** for the parotid; similar tubing with an **end hole** for the submandibular; 5-10 mL syringe; lacrimal dilator; contrast; lemon slices or lemon extract.

1. **Find the orifice.** Parotid: at the base of the papilla opposite the maxillary first and second molars; dry the mucosa and press over the gland to express saliva. Submandibular: summit of the papilla beside the lingual frenum.
2. **Probe the duct** with a lacrimal probe. Parotid: evert the cheek to avoid penetrating the duct at its angles. Submandibular: pass to the posterior border of mylohyoid, about **5 cm**. The probe should slide and rotate freely.
3. **Cannulate:** enlarge the orifice slightly and insert the cannula so tissue grips it (no reflux); tape the tubing or have the patient bite on it in a sponge.
4. **Inject slowly**, ideally under fluoroscopy; the patient reports when the gland feels tight or full. About **0.76-1.0 mL** parotid, **0.5-0.75 mL** submandibular. Stop on mild discomfort, extravasation or when full.
5. After the last views remove the cannula; stimulate with gum, lemon or **1% citric acid**, rinse, and repeat lateral jaw, lateral oblique or AP views **5 minutes** after removal."""),
            ("Radiographic Projections", """(`OMS Reference` [p785])

| Projection | Use |
|---|---|
| Lateral oblique | Best for the submandibular gland (image below the ramus) |
| Lateral | Ductal pattern |
| Occlusal | Stone in the anterior part of Wharton's duct |
| AP | Medial and lateral gland structures. Parotid: mouth open to see the deep part. Submandibular: chin raised so the lower border and skull base are level |
| Panoramic | During filling: easy to expose, relatively low dose, satisfactory bony detail |"""),
            ("Normal Interpretation", """(`OMS Reference` [p779-p780, p785])

**Parotid (tree in winter):** main duct of even diameter **1-2 mm**, completely and uniformly filled; branches uniform, tapering to the periphery. On AP, parenchyma and ducts opacify; superficial and deep parts joined by the isthmus, where ducts are normally **stretched** (not pathology). Stensen's duct **5-6 cm** long, **3 mm** wide, **2 cm** from the lateral border of the mandible; lateral displacement suggests a mass. An accessory gland may lie above the duct. Ducts are finer in children.

**Submandibular (bush in winter):** main duct **3-4 mm**, uniformly filled; uniform branching and tapering; gland slightly shorter than the parotid. Wharton's duct **5-6 cm** long, **2-4 mm** wide, with a narrow orifice.

A sialogram shows duct distribution, uniformity of calibre and filling or non-filling of acini; dye reaches only areas continuous with intact ducts."""),
            ("Appearances in Disease", """(`OMS Reference` [p779-p782, p785-p786])

| Condition | Appearance (Table 39.4) | Details (Table 39.5) |
|---|---|---|
| Sialolithiasis of main duct | Filling defect | Ductal dilatation proximal to the stone; contrast retained behind it in the emptying phase |
| Sialodochitis | **Sausage like** | Segmented sacculation or dilatation; strictures of main duct; associated calculi or stenosis |
| Sialadenitis | **Pruning of tree** | Dots or blobs of contrast (sialectasis); main duct usually normal |
| Sjogren's syndrome | **Branchless fruit laden tree, snowstorm, cherry blossom** | Widespread punctate sialectasis; considerable retention on emptying; main duct usually normal |
| Tumour or cyst | **Ball in hand** | Under-filled area from duct compression; duct displacement |

**Sialectasis** (contrast blobs): **punctate** (small spherical), **globular** (large spherical), **cavitatory** (largest, non-spherical).

- Calculi, strictures and other obstructions appear as **radiolucent** areas `[p785]`.
- Sjogren's: many large dye-filled spaces; the dye may pass through the weakened duct `[p785-p786]`.
- Tumours: the source states sialography is **not useful** for salivary tumours, although adenomas displace the gland and curve the collecting ducts (hand holding the ball) `[p786]`."""),
            ("Integrity of Architecture by Phase (Table 39.6)", """(`OMS Reference` [p786])

| Phase | Calculus | Sialodochitis | Sialadenitis | Sjogren's syndrome |
|---|---|---|---|---|
| Filling | Filling defect, segmental strictures from repeated passage of stones | Segmental constriction secondary to inflammation and fibrosis | Acinar and terminal ductal ectasia, mildly dilated ducts from flattened epithelium | Acinar ectasia and extravasation from acinar atrophy; thin few ductules as myoepithelial hyperplasia obliterates the lumen |
| Emptying | Large amount retained | Small residue | Small residue | Residue only in acini |
| Advanced | Secondary infection, pseudodiverticulum, abscess, fistula | Combined sialadenitis and adenitis, abscess, fistula | Irregular cystic formation, sialadenitis and adenitis, abscess, fistula | Pseudocystic formation, cavitations, superimposed infection |"""),
            ("Architecture in Tumours and Cysts (Table 39.7)", """(`OMS Reference` [p786])

| Lesion | Filling phase | Emptying phase |
|---|---|---|
| Extrinsic tumour | Architecture preserved but displaced; acini compressed, ducts intact | Ducts empty normally; parenchyma functions |
| Intrinsic solid encapsulated tumour | Architecture intact, but the nodule impinges on ducts causing **localised narrowing**; surrounding acini may be lacking from atrophy | **Trapping of contrast distal to the narrowing** is characteristic |
| Intrinsic encapsulated inflammatory cyst | Large cyst **stretches** adjacent ducts; no localised narrowing, as pressure is uniform | No localised obstruction; contrast almost completely evacuated |
| Intrinsic invasive tumour | Ducts destroyed, replaced by bizarre puddling and pooling | Pattern unchanged apart from further diffusion; secretory function lost |"""),
        ],
        [("Parotid versus Submandibular Sialogram", ["Feature", "Parotid", "Submandibular"],
          [["Normal pattern", "Tree in winter", "Bush in winter"], ["Main duct", "1-2 mm", "3-4 mm"], ["Dye volume", "0.76-1.0 mL", "0.5-0.75 mL"], ["Cannula tip", "Side holes", "End hole"]])],
        "panel of five sialogram patterns: tree in winter, filling defect, sausage string, cherry blossom and ball in hand.",
        [
            ("Who first did sialography?", "Carpy, 1902, with mercury (OMS Reference [p783])."),
            ("Name the three phases.", "Ductal, acinar, postevacuation (p783)."),
            ("Normal parotid appearance?", "Tree in winter (p779)."),
            ("Normal submandibular appearance?", "Bush in winter (p779)."),
            ("Iodine in oil based agent?", "37% (p784)."),
            ("Iodine in water soluble agents?", "28 to 38% (p784)."),
            ("Dye volume for parotid?", "0.76 to 1.0 mL (p785)."),
            ("Sialogogue used at the end?", "Gum, lemon or 1% citric acid (p785)."),
            ("Sausage like pattern?", "Sialodochitis (p779)."),
            ("Ball in hand?", "Tumour or cyst (p779)."),
            ("Pruning of tree?", "Sialadenitis (p779)."),
            ("Three sizes of sialectasis?", "Punctate, globular, cavitatory (p782)."),
            ("Why defer before thyroid tests?", "Absorbed iodine interferes (p783)."),
            ("Characteristic of an intrinsic tumour on emptying?", "Contrast trapped distal to the narrowing (p786)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 13
    _topic(
        "saliv_ch39_imaging_other",
        "Salivary Imaging: Plain Films, Scintigraphy, CT, MRI and Ultrasound",
        "13 min read",
        [
            "Plain radiographs show change only after 30% of mineral content is lost (OMS Reference, p783).",
            "Radionuclide imaging uses technetium 99m pertechnetate with a gamma camera; three phases (p786-p787).",
            "CT: displacement of the retromandibular vein shows whether a parotid mass is medial or lateral to the facial nerve (p787).",
            "MRI shows the facial nerve directly and early perineural spread; contrast gadolinium-DTPA (p787-p788).",
            "Ultrasound is the cheap first-line test and separates malignant from benign in almost 90% (p788).",
        ],
        "Retromandibular vein pushed outwards: the mass is deep to the facial nerve.",
        (
            ["Enumerate the imaging modalities for salivary gland disease and discuss their uses."],
            ["Salivary scintigraphy.", "Ultrasonography of salivary glands.", "CT and MRI in parotid masses."],
            ["Isotope for salivary scan?", "Region poorly seen on ultrasound?", "Film for a Stensen's duct stone?"],
        ),
        [
            ("Modalities and Disease Groups", """(`OMS Reference` [p782-p783])

Conventional radiography, sialography, ultrasonography, computed tomography, radionuclide imaging, magnetic resonance imaging.

Abnormalities are grouped as developmental, inflammatory, autoimmune, metabolic, traumatic and neoplastic."""),
            ("Conventional Radiography", """(`OMS Reference` [p783])

- Widely available; detects **calcification** within glands and metastasis to the glands.
- Not useful for the extent of rapid destructive invasive lesions: changes appear only after **30% of mineral** is removed.
- Views: posteroanterior, lateral, lateral oblique, frontal.
- **Parotid:** head turned **10 degrees** to the opposite side. **Intrabuccal view:** periapical film against the buccal mucosa near the Stensen's duct opening, for duct calculi.
- **Submandibular duct stones:** occlusal and lateral oblique views."""),
            ("Radionuclide Salivary Imaging", """(`OMS Reference` [p786-p787])

- Evaluates physiology and pathology of the major glands.
- Particularly for suspected **obstructive sialadenitis** when contrast sialography is contraindicated or technically impossible.
- Differentiates acute obstructive from non-obstructive sialadenitis; shows masses **over 1 cm** and identifies specific tumour types.
- **Procedure:** IV **10-20 microcurie** of technetium 99m pertechnetate, gamma camera; time-activity curves and images. The dose unit is quoted as printed (extra: clinical scintigraphy doses are normally stated in millicuries, so check before quoting).

| Phase | Timing | Curve and image |
|---|---|---|
| Flow | About **15-25 seconds** | Positive slope (submaximal accumulation); bolus in great vessels |
| Concentration | Starts **44-60 seconds**, runs 10 minutes | Horizontal line; rising activity in major glands and oral cavity |
| Excretory (washout) | After sialogogue (lemon juice) on the tongue | Marked fall in normal glands within **3-5 minutes**; transient rise in oral activity |

It does **not** allow volumetric measurement of actual salivary flow."""),
            ("Gallium Scanning", """(`OMS Reference` [p787])

- **Gallium-67 citrate**, for inflammatory and neoplastic processes.
- Imaged at **24, 48 and 72 hours** after IV **3-5 microcurie** (unit as printed).
- Increased uptake: salivary tumours, lymphoma, acute and chronic inflammation, post-irradiation sialadenitis, abscess, active sarcoid. Sarcoid often shows raised lacrimal uptake."""),
            ("Computed Tomography", """(`OMS Reference` [p787])

Excellent soft tissue detail: lesions and involvement of adjacent structures.

- Inflammatory processes, with sialoliths readily seen.
- Better definition of cyst walls: true cyst versus sialocele versus abscess.
- Contrast CT: enhancing wall of an abscess.
- Focal bony erosion or sclerosis.
- Palpable parotid masses and their relation to the facial nerve, which decides the surgical approach.

**Retromandibular vein rule (axial CT):** **lateral** displacement of the vein indicates a lesion arising **medial** to the facial nerve; no displacement or **medial** displacement indicates a lesion **lateral** to the nerve.

**Technique:** continuous **5 mm** slices (thinner for more detail), usually true axial; semiaxial or direct coronal possible; with or without IV contrast.

| Non-enhanced images show | Enhanced images assess |
|---|---|
| Radiodense sialoliths, enlargement, focal masses, altered texture, lost tissue planes, masses in adjacent structures, adenopathy | Normal enhancement, abnormal enhancing masses (tumour, abscess wall), nodal enhancement |"""),
            ("Magnetic Resonance Imaging", """(`OMS Reference` [p787-p788])

- No ionising radiation; magnetic field and radiofrequency energy.
- **Direct axial, sagittal and coronal** images.
- Visualises the **facial nerve directly** and early **perineural spread**; better soft tissue definition.
- **T2:** highly cellular masses (high grade malignancy) are low to intermediate intensity; less cellular masses (benign or low grade malignant) are **bright**.
- IV contrast **gadolinium-DTPA** shows extent of neoplasm and helps separate benign from malignant.
- Fine needle aspiration can be done under CT guidance."""),
            ("Ultrasonography", """(`OMS Reference` [p788])

- Non-invasive, cheap, accurate, accessible **first-line** test with no ionising radiation; differentiates malignant from benign in almost **90%**; distinguishes stones, cystic and non-cystic disease.
- High resolution suits the submandibular gland and most of the parotid.
- **Blind area:** anterior part of the deep lobe of the parotid, hidden by the ramus.
- Separates intraglandular from extraglandular masses; shows solid, cystic, complex masses and stones; with **FNAC or core biopsy** helps diagnose major gland disease."""),
        ],
        [("CT versus MRI versus Ultrasound", ["Feature", "CT", "MRI", "Ultrasound"],
          [["Radiation", "Yes", "No", "No"], ["Best for", "Stones, abscess, bone", "Facial nerve, perineural spread, soft tissue", "First line, superficial masses"], ["Limit", "Facial nerve inferred from the vein", "Not discussed", "Deep lobe behind ramus"]])],
        "axial section of the parotid showing the retromandibular vein as a marker of the facial nerve plane, with a superficial and a deep mass.",
        [
            ("Mineral loss needed before radiographs change?", "30% (OMS Reference [p783])."),
            ("Head position for parotid film?", "Turned 10 degrees to the opposite side (p783)."),
            ("Film for Stensen's duct stone?", "Intrabuccal periapical film (p783)."),
            ("Isotope used?", "Technetium 99m pertechnetate (p786)."),
            ("Three phases of scintigraphy?", "Flow, concentration, excretory (p787)."),
            ("When is washout expected?", "Within 3 to 5 minutes of stimulation (p787)."),
            ("Gallium imaging times?", "24, 48 and 72 hours (p787)."),
            ("CT slice thickness?", "5 mm continuous (p787)."),
            ("Lateral displacement of retromandibular vein means?", "Lesion medial to the facial nerve (p787)."),
            ("Bright on T2 suggests?", "Benign or low grade lesion (p787)."),
            ("MRI contrast agent?", "Gadolinium-DTPA (p788)."),
            ("Accuracy of ultrasound for benign versus malignant?", "Almost 90% (p788)."),
            ("Ultrasound blind spot?", "Anterior part of the deep lobe (p788)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 14
    _topic(
        "saliv_ch39_examination_dd_sialochemistry",
        "Clinical Examination, Differential Diagnosis and Sialochemistry of Salivary Swellings",
        "13 min read",
        [
            "Sudden painful onset suggests acute inflammation; relation to eating suggests a stone (OMS Reference, p789).",
            "Slow mobile lobulated painless swelling suggests pleomorphic adenoma; sudden rapid painless growth suggests high grade malignancy (p790).",
            "Palpate bimanually, express the duct and check mobility (p790).",
            "Pain on palpation means inflammation; no pain in neoplasms (p790).",
            "Sialometry measures flow; parotid Na, K and IgA rise in Sjogren's syndrome (p789).",
        ],
        "Inflammation makes the whole gland hard; a malignancy usually hardens only part of it.",
        (
            ["How will you examine and differentiate a swelling of the parotid or submandibular region?"],
            ["Sialochemistry.", "Differential diagnosis of salivary swellings.", "Bimanual palpation."],
            ["What is sialometry?", "Feature of a sialolith swelling?", "Parotid saliva change in cirrhosis?"],
        ),
        [
            ("History: Duration, Nature and Rate of Growth", """(`OMS Reference` [p789-p790])

| History | Suggests |
|---|---|
| Sudden onset, painful | Acute inflammatory lesion such as mumps |
| Long duration, related to eating, remissions and exacerbations | Obstruction by a sialolith; sometimes recurrent salivary colic |
| Slow growing swelling recurring periodically | Cyst of the salivary gland |
| Slow steady growth; long-standing painless mobile lobulated | Pleomorphic adenoma (true neoplasms may be inactive for periods but do not regress) |
| Sudden painless swelling growing rapidly | High grade malignant tumour |

For sialolith the source prints "painful swelling 60%, painless swelling 30%, pain only 12%" (they total more than 100%; quoted as printed)."""),
            ("Inspection and Palpation", """(`OMS Reference` [p790])

- Skin over an inflammatory lesion is red and oedematous. Parotid swellings are tense, confined by fascia.
- Look for facial muscle changes if malignancy is suspected.
- **Bimanual palpation:** one finger on the lesion, the other in the mouth. It separates lesions of adjacent structures (branchial cleft cyst, dermoid cyst, lymph nodes). The uninvolved gland feels normal. Intraoral palpation helps with duct pathology. If the intraoral finger can displace the lesion and the outside finger feels it, it is **lateral to the muscles of the mouth**.
- Press the gland and duct and examine the secretion: **pus** means bacterial infection.
- **Pain on palpation** indicates inflammation; neoplasms are painless."""),
            ("Fixation and Consistency", """(`OMS Reference` [p790])

| Readily movable | Not readily movable |
|---|---|
| Pleomorphic adenoma, schwannoma, inflammatory lymph nodes | Acute inflammation, abscess, malignant neoplasm, metastatic lymph nodes |

- An indurated hard lesion suggests malignancy. An inflamed parotid may also be hard, but the **whole gland** is involved, whereas malignancy usually involves a **portion**."""),
            ("Neighbouring Lesions That Mimic", """(`OMS Reference` [p790])

- Lymph nodes beside the parotid or submandibular gland enlarged from inflammation or neoplasm.
- Separated by radiographs: osteoma; odontogenic tumours such as ameloblastoma; odontogenic keratocyst; lesions of the angle or ramus; Garre's osteomyelitis; metastatic carcinoma."""),
            ("Diagnostic Features (Table 39.9)", """(`OMS Reference` [p790])

| Lesion | Features |
|---|---|
| Sialolith | Relation with food, remission and exacerbation |
| Acute sialadenitis | Red erythematous surrounding area, warm tender gland, pus from the duct |
| Mucocele | Blue, fluctuant, history of recurrence |
| Ranula | Soft, blue, floor of the mouth |
| Associated with AIDS | Multiple bilateral cysts |
| Pleomorphic adenoma | Slow growing, mobile, painless, nodular, no ulceration, no facial paralysis, periods of inactivity |
| Warthin's tumour | Elderly male, softer, cystic consistency |
| Malignant tumour | Rapid growth, surface ulceration, fixity, induration, facial paralysis |"""),
            ("Sialochemistry: Scope", """(`OMS Reference` [p789])

Examination of the electrolyte composition of saliva gives much information, though its diagnostic use is not fully known. Whole mixed saliva and secretions collected from the parotid, submandibular and sublingual glands (special cups) are used.

Applications: total salivary flow; rate of flow (**sialometry**, the measure of salivary flow); parotid saliva Na and K, phosphate, sodium and chloride; salivary IgA; amylase; potassium; calcium; protein; immunoglobulins.

Na and K normally change with flow rate; changes in electrolyte concentration indicate gland disease. Saliva is also being explored for exfoliative cytology, virus isolation, immunoglobulins and taste dysfunction."""),
            ("Salivary Analysis (Table 39.8)", """(`OMS Reference` [p789])

| Investigation | Observation | Condition |
|---|---|---|
| Total salivary flow | Decreased; increased | Xerostomia; sialorrhea |
| Rate of flow | Reduced; increased | Sjogren's syndrome; cirrhosis enlargement |
| Parotid Na | Increased | Inflammation, Sjogren's syndrome |
| Parotid K | Increased | Sialadenosis, cirrhosis enlargement |
| Salivary IgA | Increased | Sjogren's syndrome |
| Parotid phosphate | Reduced | Sjogren's syndrome |
| Parotid calcium | Increased | Cirrhosis enlargement |
| Parotid protein | Increased | Cirrhosis enlargement |
| Amylase | Increased | Cirrhosis enlargement |"""),
        ],
        [("Inflammatory versus Malignant Parotid Swelling", ["Feature", "Inflammatory", "Malignant"],
          [["Onset", "Sudden, painful", "Sudden or rapid, often painless"], ["Extent of hardness", "Entire gland", "A portion of the gland"], ["Skin", "Red, oedematous, warm", "Ulceration may occur"], ["Facial nerve", "Spared", "Paralysis may occur"]])],
        "algorithm for a salivary swelling: history of onset and eating, bimanual palpation, duct secretion, mobility, then imaging and biopsy.",
        [
            ("Swelling related to meals suggests?", "Obstruction by a sialolith (OMS Reference [p789])."),
            ("Sudden painless rapid growth suggests?", "High grade malignancy (p790)."),
            ("Define sialometry.", "Measure of salivary flow (p789)."),
            ("Why bimanual palpation?", "To separate gland lesions from adjacent structures (p790)."),
            ("Pus from the duct means?", "Bacterial infection (p790)."),
            ("Pain on palpation means?", "Inflammation (p790)."),
            ("Three readily movable swellings?", "Pleomorphic adenoma, schwannoma, inflammatory node (p790)."),
            ("Multiple bilateral cysts suggest?", "AIDS association (p790)."),
            ("Parotid phosphate in Sjogren's?", "Reduced (p789)."),
            ("Salivary IgA in Sjogren's?", "Increased (p789)."),
            ("Parotid K rises in?", "Sialadenosis and cirrhosis enlargement (p789)."),
            ("Soft blue floor of mouth swelling?", "Ranula (p790)."),
            ("Jaw lesions that mimic gland swellings?", "Ameloblastoma, keratocyst, osteoma, Garre's osteomyelitis (p790)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 15
    _topic(
        "saliv_ch39_parotidectomy_facial_nerve",
        "Parotidectomy: Indications, Incisions, Facial Nerve Identification and Steps",
        "16 min read",
        [
            "Commonest indication for superficial parotidectomy is pleomorphic adenoma (OMS Reference, p790).",
            "Extraoral Y-shaped incision; close the fascial sheath, corrugated drain, pressure dressing (p791).",
            "Facial nerve trunk: 1-1.5 cm deep and inferior to the tip of the tragal (Conley's) pointer (p792).",
            "Retrograde dissection has a 10% higher incidence of nerve injury (p792).",
            "In total parotidectomy the external carotid artery and posterior facial vein are ligated (p792).",
        ],
        "Find the trunk before you touch the tumour: tragal pointer, posterior belly of digastric, tympanomastoid fissure.",
        (
            ["Describe superficial parotidectomy. How is the facial nerve identified and preserved?"],
            ["Identification of the facial nerve.", "Total parotidectomy.", "Parotid bed."],
            ["Commonest indication for superficial parotidectomy?", "What is Conley's pointer?", "Why close the parotid fascia?"],
        ),
        [
            ("Superficial Parotidectomy: Indications and Approaches", """(`OMS Reference` [p790])

**Indications**

- **Tumour:** the commonest is pleomorphic adenoma.
- "Massive" (printed as a one-word item).
- **Enlargement secondary to:** Sjogren's syndrome; calculus in the hilum (the calculus is removed without removing the gland); chronic infection.

**Approaches:** preauricular, submandibular, or both combined.

**Preauricular** (for a big stone in the posterior part of the parotid duct)

1. Incise the skin; dissect platysma and superficial fascia.
2. Identify the duct at the anterior border of the gland.
3. Follow it back through the gland until the calculus is found and recovered."""),
            ("Protection, Closure and Incision", """(`OMS Reference` [p790-p791])

- Extreme care for facial nerve branches, particularly the **lower zygomatic branch**, which lies on the duct just below the accessory parotid.
- **Close the fascial sheath completely** to stop saliva leaking into the tissues.
- Place a **corrugated rubber drain**, close over it in layers, apply a **pressure dressing**.
- Incision for superficial parotidectomy: **extraoral, Y-shaped**."""),
            ("Identifying the Facial Nerve", """(`OMS Reference` [p792])

Follow sternocleidomastoid superiorly to find the main trunk. If this fails, find a peripheral branch, usually the **marginal mandibular**, and trace it proximally. The source announces three methods and lists five points:

1. **Direct identification of the main trunk** at the stylomastoid foramen (Lathrop 1949). **Antegrade approach:** trace the inferior part of the cartilaginous canal (**tragal pointer, Conley's pointer**). The nerve is **1-1.5 cm deep and inferior** to its tip, or **1 cm deep to the upper border of the posterior belly of digastric**; its exit is immediately superior to it. A reliable proximal marker is the **tympanomastoid fissure** (Bushey et al.).
2. **Retrograde approach** from the mandibular branch where it crosses the retromandibular vein (Byars 1952), or from the peripheral branches beside the parotid duct (State 1949). Nerve injury is **10% higher**, but most injuries recover after **12 months**.
3. **Supravital staining:** blue normal gland against unstained tumour and gleaming white nerve fibres.
4. **Nerve stimulator** to identify branches during dissection.
5. **Magnifying loupes** to help prevent injury."""),
            ("Complete Excision of the Parotid", """(`OMS Reference` [p792-p793])

The prime concern is to conserve the facial nerve and its branches; in malignancy this may not be possible and the deformity must be explained to the patient.

1. **Y-shaped incision:** from the superior attachment of the pinna down and forward towards the angle and forward to the hyoid; second limb behind the pinna.
2. Retract the ear lobe upwards; raise the cheek skin flap.
3. Identify the facial nerve with an electrical stimulator; follow the trunk and free the **superficial lobe**.
4. Locate, **ligate and cut Stensen's duct**.
5. Approach the **deep lobe** by retracting the ear lobe posterosuperiorly.
6. Ligate the **external carotid artery** and the **posterior facial vein**.
7. Carefully elevate the facial nerve from the deep portion.
8. Divide the retromandibular vein from its inferior and superior branches and ligate the stumps.
9. Dissect the deep portion out of the retromandibular space; it rests on the styloid process and the stylohyoid, styloglossus and digastric muscles.
10. For a very bulky tumour, **divide and reflect the ascending ramus**, then rewire the mandible.
11. Close in layers with a drain (soft rubber Penrose drains in the upper and lower parts)."""),
            ("Parotid Bed After Total Parotidectomy", """(`OMS Reference` [p792], Fig. 39.24 legend)

- Auriculotemporal nerve.
- Styloid process and stylohyoid muscle.
- External and internal carotid arteries.
- Glossopharyngeal, vagus, accessory and hypoglossal nerves.
- "Ascending pharyngeal nerve" as printed (extra: the structure of this name is an artery).
- External jugular vein.
- Posterior belly of digastric.
- Facial nerve."""),
            ("Specialty Considerations", """(`OMS Reference` [p758, p794-p795])

- The plane of cleavage between superficial and deep parts is defined by tracing the nerve **from behind forwards** `[p758]`.
- Take informed consent: most complications come from nerve damage `[p794]`.
- Dermal grafts over the defect reduce Frey's syndrome `[p795]`."""),
        ],
        [("Antegrade versus Retrograde Nerve Dissection", ["Feature", "Antegrade", "Retrograde"],
          [["Starting point", "Trunk at stylomastoid foramen", "Marginal mandibular or buccal branches"], ["Landmark", "Tragal pointer, digastric, tympanomastoid fissure", "Retromandibular vein, parotid duct"], ["Injury", "Less", "10% higher, mostly recovers after 12 months"]])],
        "Y-shaped incision round the ear, and the facial nerve trunk found below and deep to the tragal pointer above the posterior belly of digastric.",
        [
            ("Commonest indication?", "Pleomorphic adenoma (OMS Reference [p790])."),
            ("Three approaches?", "Preauricular, submandibular, combined (p790)."),
            ("Branch at risk on the duct?", "Lower zygomatic branch (p790-p791)."),
            ("Why close the fascia completely?", "To stop saliva leaking into tissues (p791)."),
            ("Shape of the incision?", "Y-shaped, extraoral (p791)."),
            ("Distance of nerve from the tragal pointer?", "1 to 1.5 cm deep and inferior (p792)."),
            ("Depth relative to the digastric?", "1 cm deep to the upper border of the posterior belly (p792)."),
            ("Proximal bony marker?", "Tympanomastoid fissure (p792)."),
            ("Who described the mandibular branch method?", "Byars, 1952 (p792)."),
            ("Extra injury with retrograde approach?", "10% higher (p792)."),
            ("Vessels ligated for the deep lobe?", "External carotid artery and posterior facial vein (p792)."),
            ("Access for a bulky deep lobe tumour?", "Divide and reflect the ascending ramus, then rewire (p793)."),
            ("Muscles under the deep lobe?", "Stylohyoid, styloglossus, digastric (p793)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 16
    _topic(
        "saliv_ch39_submandibular_excision_complications",
        "Submandibular Gland Excision and Complications of Salivary Gland Surgery",
        "14 min read",
        [
            "Skin crease incision 4-5 cm long, about 2.5-5 cm below the submandibular border (OMS Reference, p793).",
            "Facial artery is ligated and the lingual nerve dissected off the upper pole; the duct is divided between two ligatures (p794).",
            "Most complications are from nerve damage: take informed consent (p794).",
            "Frey's syndrome: sweating and flushing over the auriculotemporal area on salivary stimulation (p794).",
            "Facial nerve paresis starts 1-3 hours after surgery and usually recovers in days to months (p795).",
        ],
        "Tie the duct in front of nothing infected: both ligatures sit short of the diseased segment so it cannot seep into the wound.",
        (
            ["Describe excision of the submandibular salivary gland and the complications of salivary gland surgery."],
            ["Frey's syndrome.", "Submandibular sialadenectomy.", "Salivary fistula."],
            ["Which nerves are at risk?", "Treatment of sialocele?", "Grafts used to prevent Frey's syndrome?"],
        ),
        [
            ("Extraoral Excision: Incision and Exposure", """(`OMS Reference` [p793-p794])

For biopsy or excision of the gland.

1. **Incision 4-5 cm long** in the submandibular region, in or parallel to the skin creases, about **2.5-5 cm below** the submandibular border.
2. Deepen through **platysma and deep fascia**.
3. Identify, mobilise and retract branches of the facial nerve.
4. Identify and **ligate the facial vein**."""),
            ("Mobilising and Removing the Gland", """(`OMS Reference` [p794])

1. Grasp the exposed lower pole with **Allis forceps** and turn it upwards and forwards.
2. Retract the posterior belly of digastric and stylohyoid down and back to expose the **facial artery** deep to the gland; ligate and divide it.
3. Separate the gland from the lower border of the mandible; here the facial artery lies lateral to the gland and is **divided and ligated again**.
4. Turn the gland backwards to expose the attachment to the posterior border of mylohyoid; bring the gland down to display the **lingual nerve**, related to the upper pole from the point where the duct emerges. Scarring from a stone may make the nerve adherent.
5. Dissect the lingual nerve free, identify the duct and retract mylohyoid.
6. Pass a ligature **anterior to the ductal pathology**, then a second behind the first but still anterior to the pathology, and **section the duct between them** (stops infected material seeping into the wound).
7. Excise the deep part, preferably with ligation and division.
8. Place a **vacuum drain** and suture in layers."""),
            ("Complications by Approach", """(`OMS Reference` [p794])

Most complications result from **nerve damage**; explain them and take informed consent.

| Intraoral approach | Extraoral approach |
|---|---|
| Anaesthesia or paraesthesia from lingual nerve damage | Weakness of facial expression from facial nerve branch damage (meticulous dissection; resection must be judicious in malignancy) |
| Damage to Wharton's duct | Weakness of the upper eyelid muscles: patch the eye to prevent corneal abrasion |
| | Auriculotemporal nerve or Frey's syndrome |
| | Numbness of the ear from severance of the greater auricular nerve |"""),
            ("Frey's (Auriculotemporal) Syndrome", """(`OMS Reference` [p794-p795])

> "It is a condition wherein sweating and sometimes flushing of the skin in the area of distribution of the auriculotemporal nerve occurs, which is caused by a stimulus to secretion of saliva."

- Thought to result from damage to the auriculotemporal nerve: postganglionic **parasympathetic** fibres from the **otic ganglion** unite with **sympathetic** fibres from the superior cervical ganglion supplying the sweat glands of the skin.
- The anatomy section describes it instead as secretomotor fibres of the auriculotemporal nerve joining the **greater auricular nerve** `[p758]`.
- The source states it **rarely occurs and has no treatment** (the fistula section separately lists botulinum toxin for salivary collections).
- **Follows:** parotid surgery, TMJ surgery, injuries to the area, injections into the region.
- **Minimising it:** cover the defect after parotid excision with porcine dermal collagen (Permacol) or human derived grafts (DermaMatrix, AlloDerm) `[p795]`."""),
            ("Facial Nerve Paralysis", """(`OMS Reference` [p795])

- Transient weakness is common, mainly of the **marginal mandibular** branch, also the **zygomatic** (depressor of the lip and orbicularis oculi).
- Onset usually **1-3 hours** after surgery.
- Supportive care to protect the cornea.
- Full recovery usually within **days to months**."""),
            ("Salivary Fistulae and Sialoceles", """(`OMS Reference` [p795])

- Uncommon: saliva collects under the skin flap and drains through the wound.
- **Treatment:** aspiration, compression dressings, removal of salivary stimulants.
- Currently the most used treatment is **botulinum neurotoxin type A** and systemic **hyoscine** or **propantheline bromide**.
- Usually resolves gradually."""),
        ],
        [("Nerves at Risk by Operation", ["Operation", "Nerves"],
          [["Transoral duct surgery", "Lingual nerve"], ["Submandibular excision", "Marginal mandibular branch, lingual, hypoglossal"], ["Parotidectomy", "Facial nerve, auriculotemporal, greater auricular"]])],
        "submandibular excision field with the crease incision below the mandible, ligated facial artery and vein, lingual nerve above and hypoglossal nerve below the duct.",
        [
            ("Length of the incision?", "4 to 5 cm (OMS Reference [p793])."),
            ("How far below the border?", "About 2.5 to 5 cm (p793)."),
            ("Layers opened?", "Skin, platysma, deep fascia (p793)."),
            ("Instrument to hold the gland?", "Allis forceps (p794)."),
            ("How many times is the facial artery ligated?", "Twice: behind the gland and at the mandibular border (p794)."),
            ("Nerve at the upper pole?", "Lingual nerve (p794)."),
            ("Why two ligatures on the duct?", "Divide between them without seepage of infected material (p794)."),
            ("Drain used?", "Vacuum drain (p794)."),
            ("Define Frey's syndrome.", "Sweating and flushing in the auriculotemporal area on salivary stimulation (p794)."),
            ("Ear numbness is from?", "Severed greater auricular nerve (p794)."),
            ("Onset of facial paresis?", "1 to 3 hours after surgery (p795)."),
            ("Branch most often affected?", "Marginal mandibular (p795)."),
            ("Drugs for salivary fistula?", "Botulinum toxin A, hyoscine or propantheline (p795)."),
        ],
    ),
]
