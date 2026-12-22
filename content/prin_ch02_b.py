# -*- coding: utf-8 -*-
"""
Chapter 2 (OMS Reference, PDF pages 34-49), part B: specialized imaging and investigations.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_B = [
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "prin_ch02_ct",
        "Tomography, CT, 3D CT and DentaScan",
        "14 min read",
        [
            "Conventional tomography: tube and film move in opposite directions about a fixed fulcrum; the fulcrum layer is sharp (OMS Reference, p34).",
            "Hounsfield's first practical scanner was used clinically in 1971 (p34).",
            "CT is considered the gold standard today: no superimposition and high soft tissue discrimination (p35).",
            "Axial acquisition: 5 mm slices with 4 mm feed from mandibular angle to squamous temporal bone, gantry at zero degrees (p35).",
            "Coronal sections match the clinical angle of view but cost extra time and dose (p35).",
            "DentaScan (Schwarz et al, 1987): curved multiplanar reconstruction, 1:1 size, standard before implants (p36, p38).",
        ],
        "In a Dental CT the metal artifacts stay in the occlusal plane, so the jaw bone is not distorted.",
        (
            ["Describe computed tomography and its uses in maxillofacial surgery."],
            ["Conventional tomography.", "3D CT.", "DentaScan.", "Advantages and disadvantages of CT."],
            ["What does tomography mean?", "Which CT plane is standard?"],
        ),
        [
            ("Tomography", """(`OMS Reference` [p34])

> "Tomography is the term used to refer to all types of body sectional radiographic techniques."

Two categories: **conventional** and **computed**.

- **Conventional:** the tube moves in one direction, the film in the opposite, the fulcrum is stationary. The fulcrum level is the layer of interest in sharp focus; points above and below blur.
- Used mostly for TMJs, occasionally orbit and other facial structures.
- Tube motions employed: circular, spiral, hypocycloidal."""),
            ("Computed Tomography: Basics", """(`OMS Reference` [p34])

- Introduced in the mid 1970s. Produces digital data on X-ray transmission, converted to a density scale and reconstructed into an image.
- Theory began 70 to 80 years earlier. **1971:** Hounsfield's first practical scanner in clinical use. **1973:** first USA scanner gave brain scans. From **1975** rapid improvement allowed second, third and newer generations.
- X-rays come from a tube inside a square machine, the **gantry**; the part scanned goes into the hole.
- Standard format is the **axial** plane.
- Tomo = slice, graphy = picture. A landmark technique giving cross sections of soft tissue and bone.

**Techniques:** plain studies without contrast; simple or high resolution; contrast enhanced; coronal and sagittal reconstructions.

**Newer software:** 3D CT with or without disarticulation of bones and rotation at any angle; multiplanar real time reconstruction; spiral CT (ultrafast electron gun CT); CT angiography; Dental CT (DentaScan, CBCT)."""),
            ("Advantages and Disadvantages", """(`OMS Reference` [p34])

**Advantages over plain films**

- No special patient preparation
- Very fast, less motion artifact; scan under 1 minute, transfer in seconds, display in 5 minutes
- Exact contiguity of images
- Very helpful in emergencies, trauma, children, oncology
- Better visualization in minute levels and planes; greater geometric precision; 3D view
- Discriminates small density differences, such as blood and fat or blood and CSF
- Better paranasal and orbital detail; exact localization and extent

**Disadvantages**

- Needs a cooperative patient
- Respiratory or body motion degrades the image
- Medical radiation burden
- Allergy to contrast medium"""),
            ("Acquisition and Planes", """(`OMS Reference` [p35])

- Very young patients are lightly sedated; body strapped.
- High resolution axial scans: **5 mm slices with 4 mm feed**, angle of mandible to squamous temporal bone, gantry untilted (**zero degrees**). Covers the whole maxillofacial area.
- Records kept on 14 x 17 sheets of film by multiformat camera, 20 images on one; mark name, age, date.

**Why axial is not optimal**

- Sections lie parallel to much of the surface of interest and can miss areas
- Surfaces exposed at surgery are never oriented axially
- Images have no direct resemblance to clinical or operative findings and need a radiologist

**Coronal** sections are better, matching the clinical angle of vision, but need more scan time and dose. **Sagittal** sections are taken when indicated.

**Fig. 2.5 legend (masticator or MIF region), read from the page image [p35]**

- Structures: hyoid, mylohyoid, mandible, medial pterygoid, masseter, lateral pterygoid, temporalis, parotid gland.
- Regions and spaces: masseteric, medial pterygoid, superficial temporal, deep temporal, parotid space, parapharyngeal, sublingual, submandibular, adipose tissue lateral to masseter."""),
            ("3D Imaging", """(`OMS Reference` [p35-p36])

2D slices stacked **layer upon layer** form a 3D matrix; images can be rotated, split, anatomic structures separated and tissue types displayed. Data come from high resolution axial CT; reconstruction takes about 20 minutes; four contours (frontal, rear, both laterals). Rotating the data 0 to 90 degrees gives oblique views of otherwise inaccessible regions.

**Features**

- Surgeons read complex relations easily: images look like dissections
- Delineates abnormal bony morphology
- True size, position, relations, unilateral or bilateral involvement
- Easy interpretation and storage; preselected views generated automatically
- Facilitates planning and reduces operating time
- Lesion documented and quantified (true life size)
- Quantitative postoperative evaluation and follow up
- Good communication and teaching tool
- Radiation not more than conventional radiography (pencil beam, minimum secondary radiation)"""),
            ("DentaScan", """(`OMS Reference` [p36, p38])

- "Dental CT" or **DentaScan**, developed by **Schwarz et al in 1987**, using curved multiplanar reconstructions of the jaw.
- It is not a separate modality but an **investigation protocol**: highest resolution axial scans with curved and orthoradial multiplanar reconstructions.
- Established for jaw imaging **before implant placement**.
- Metal artifacts stay in the occlusal plane, so jaw bone is undistorted (unlike medical CT).
- Shows vertical and **buccolingual** dimensions at **1:1 life size**, ridge anatomy, bone quality and quantity, vertical height and horizontal width, choice of implant length and diameter, life sized cross sectional and panoramic images."""),
        ],
        [("Conventional tomography versus CT", ["Feature", "Conventional", "Computed"],
          [["Principle", "Tube and film move about a fulcrum", "Digital density reconstruction"], ["Main use", "TMJ, orbit", "Trauma, pathology, implants"], ["Image", "One sharp layer", "Contiguous slices, 3D"]])],
        "the tomography fulcrum diagram, and the three CT planes on a head.",
        [
            ("What does tomo mean?", "Slice"),
            ("What stays stationary in tomography?", "The fulcrum"),
            ("Main use of conventional tomography?", "TMJ imaging"),
            ("Who built the first practical CT scanner?", "Hounsfield, used clinically in 1971"),
            ("Standard CT plane?", "Axial"),
            ("Axial slice and feed?", "5 mm slices, 4 mm feed"),
            ("Gantry angle for maxillofacial axial scan?", "Zero degrees"),
            ("Why are coronal sections better?", "They match the clinical angle of view"),
            ("Scan time of CT?", "Less than 1 minute"),
            ("Who developed DentaScan and when?", "Schwarz et al, 1987"),
            ("Main use of Dental CT?", "Assessment before implant placement"),
            ("Scale of DentaScan images?", "1:1 life size"),
            ("Name a disadvantage of CT.", "Radiation burden"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "prin_ch02_mri_usg",
        "Magnetic Resonance Imaging and Ultrasonography",
        "14 min read",
        [
            "MRI uses radiofrequency radiation in controlled magnetic fields; no ionizing radiation (OMS Reference, p39).",
            "MRI has superseded CT for TMJ and tumors of nasopharynx, parapharyngeal area, salivary glands, tongue and oropharynx (p39).",
            "TMJ disk deformities are its best application; usual plane sagittal (p39).",
            "MRI cannot image cortical bone (p39).",
            "Ultrasonography uses the echo principle; good for fluid, solid versus cystic masses and guided aspiration (p41-p42).",
            "Ultrasound is operator dependent and bone does not transmit sound (p42).",
        ],
        "Bone and emergencies: think CT. Soft tissue and disk: think MRI. Fluid and neck swelling at the bedside: think ultrasound.",
        (
            ["Describe magnetic resonance imaging and its applications in the maxillofacial region. Compare it with CT."],
            ["Ultrasonography.", "MRI versus CT.", "Limitations of MRI."],
            ["Who first used MRI for medical imaging?", "Modality of choice for TMJ disk?", "Why is ultrasound useless for bone?"],
        ),
        [
            ("MRI: History and Principle", """(`OMS Reference` [p38])

- Introduced into clinical practice in the **1980s**. Unquestionably the best modality for lesions of the central nervous, musculoskeletal and cardiovascular systems.
- A computer based tomographic technique developed to image tissues "using positron emission from isotopes, or signals derived from the nuclear magnetic resonance properties of protons in the tissue water" (as printed).
- **1946:** Block and Purcell described magnetic resonance; Nobel Prize 1952.
- **1972:** Lauterbur first used it for medical imaging.
- Innovative, noninvasive; a cornerstone of medical imaging.

**Extra (not from the source):** MRI itself does not use positron emission (that is PET); answer with "protons in tissue water". The physicist is usually spelled Bloch."""),
            ("Features of MRI", """(`OMS Reference` [p39])

- Radiofrequency radiation in carefully controlled magnetic fields
- High quality cross sections in any plane
- Newer scanners: motion and fat suppression give faster sequences
- **Surface coils** improve resolution and shorten scan time
- Superior soft tissue contrast; easier multiplanar imaging
- Stated sensitivity and accuracy of 100% in detecting small tumors; IV contrast increases sensitivity
- Modality of choice for **nasopharynx, tongue, skull base** pathology
- Less artifact scatter than CT from fillings and metal crowns"""),
            ("Applications and Limitations", """(`OMS Reference` [p39])

**Applications:** excellent for soft tissue; has superseded CT for the TMJ and tumors of nasopharynx, parapharyngeal area, salivary glands, tongue, oropharynx. Also evaluates head and neck spaces.

- In India MRI is not very popular in maxillofacial surgery (availability and cost), but its best application is **TMJ disk deformity**; standard plane usually **sagittal**.

**Limitations**

- Cannot image bone (no signal from cortical bone)
- Needs knowledge of normal MR anatomy
- Motion artifacts from long procedures"""),
            ("Tables 2.4 and 2.5 MRI and CT", """(`OMS Reference` [p40])

**Advantages of MRI over CT**

| MRI | CT |
|---|---|
| Noninvasive, no ionizing radiation | Large radiation dose |
| Vessels shown without IV contrast | IV contrast needed for soft tissue and vessel enhancement |
| Direct, easy multiplanar imaging | Reformatting axial images needs large radiation |
| High soft tissue contrast | |
| Safe procedure | |
| Can be repeated after previous studies | |

**Advantages of CT over MRI**

| CT | MRI |
|---|---|
| Widely available | Scarce in many countries |
| No claustrophobia | Long time; claustrophobia and discomfort in closed machine |
| Less expensive | Expensive machine |
| Few restrictions | Restrictions: metal implants, pacemakers, intraocular foreign bodies, ferromagnetic clips, neurostimulator units |
| | Motion spoils the image |"""),
            ("Ultrasonography: Principle", """(`OMS Reference` [p39, p41-p42])

- A refinement of the wartime naval **sonar**. Used in CNS, cardiovascular and internal organ studies (kidney, spleen); 3D sonography and **colour Doppler** assess flow in large vessels.
- Uses high frequencies and a large transducer. The **transducer converts electrical energy into high frequency sound**; waves reflect from tissues of different densities back to the transducer and become an image on a monitor (echo principle).
- Sensitive for **fluid collection**."""),
            ("Ultrasonography: Uses and Limits", """(`OMS Reference` [p41-p42])

**Advantages:** noninvasive, economical, painless, quick, no adverse reaction, mobile (bedside), easy to repeat, low storage cost.

**Limitations:** needs detailed knowledge of sonostructure; operator dependent; bone does not transmit sound.

**Applications**

- Cervical lymph node metastasis
- Neck masses including abscesses and salivary gland disease
- Differentiating solid from cystic masses
- Guided aspiration and biopsy

**Figure legends [p41-p42]:** a parotid intraglandular cyst appears as a **sharply bordered echo free area**; MRI may show a soft tissue growth that CT reports as negative (a retromolar squamous cell carcinoma, confirmed by biopsy)."""),
        ],
        [("MRI versus CT versus ultrasound", ["Feature", "MRI", "CT", "Ultrasound"],
          [["Energy", "Radiofrequency and magnet", "X-ray", "Sound"], ["Best for", "Soft tissue, disk", "Bone, trauma", "Fluid, neck masses"], ["Weakness", "Cortical bone, cost", "Dose", "Operator dependent"]])],
        "the echo principle: transducer, sound entering tissue, reflection and monitor.",
        [
            ("Energy used in MRI?", "Radiofrequency in a magnetic field"),
            ("Nobel Prize for magnetic resonance?", "Block and Purcell, 1952"),
            ("First medical MRI?", "Lauterbur, 1972"),
            ("What improves MRI resolution?", "Surface coils"),
            ("Modality of choice for tongue and skull base?", "MRI"),
            ("Standard plane for TMJ disk?", "Sagittal"),
            ("Main limitation of MRI?", "Cortical bone gives no signal"),
            ("Name two MRI restrictions.", "Pacemaker and ferromagnetic clips"),
            ("Ultrasound principle?", "Echo of high frequency sound"),
            ("What does the transducer do?", "Converts electrical energy into sound"),
            ("Why is ultrasound limited for bone?", "Bone does not transmit sound"),
            ("Test for flow in large vessels?", "Colour Doppler"),
            ("One advantage of CT over MRI?", "Cheaper and no claustrophobia"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "prin_ch02_scintigraphy",
        "Scintigraphy (Radionuclide Bone Scan)",
        "11 min read",
        [
            "Common radiopharmaceuticals: 99mTc methylene diphosphonate and 67Gallium (OMS Reference, p42).",
            "Hot area: increased uptake and vascular activity; cold area: reduced vascularity, such as cyst or necrosis (p44).",
            "High sensitivity, low specificity; one scan covers the whole skeleton (p44).",
            "Half of the dose is deposited in bone in one hour; hydrate and image at two to four hours (p44).",
            "A free graft takes up tracer from the ends to the centre; a cold area means rejection (p45).",
        ],
        "A bone scan tells you early that something is active, not what it is.",
        (
            ["Describe radionuclide imaging and its applications in the maxillofacial region."],
            ["Bone scan.", "Hot and cold areas.", "Indications of scintigraphy."],
            ["Which isotope is used most?", "Route of excretion?", "What is SPECT?"],
        ),
        [
            ("Principle", """(`OMS Reference` [p42, p44])

Nuclear medicine uses radioactive compounds with affinity for particular tissues. Injected, they concentrate in the target, which is studied under dynamic and static conditions. The scans are called **scintigraphy or radionuclide scans**.

- Commonest agents: **99mTechnetium (99mTc) methylene diphosphonate** and **67Gallium (67Ga)**.
- Structures best examined: bones, salivary glands, thyroid, parathyroids."""),
            ("Hot and Cold Areas", """(`OMS Reference` [p44])

| Area | Meaning | Examples |
|---|---|---|
| Hot (increased uptake) | Increased vascular activity | Normal bone growth, bone stress, repair, osteoblastic activity, increased vascularity, new bone formation, acute osteomyelitis, vascular uptake of a graft |
| Cold (decreased uptake) | Reduced vascularity | Cyst or necrotic area; also decreased metabolic activity, metastases, infection, radiation therapy, vascular compromise |

High sensitivity and **low specificity**. Detects silent lesions not seen on radiographs; a single scan evaluates the whole skeleton."""),
            ("Procedure", """(`OMS Reference` [p44])

- First introduced by **Subramanian and Macfee, 1971**.
- Small safe IV dose of 99mTc-P or 67Gallium; highly sensitive to blood flow and metabolic activity of bone.
- **50% deposits in the skeleton in one hour**; the rest disperses in soft tissues and is **excreted by the urinary tract**.
- Patient drinks several glasses of water and voids often: less radiation, faster soft tissue clearance, better image at **two to four hours**.
- Uptake recorded with a gamma, **SPECT** (single photon emission computed tomography) or scintillation camera. SPECT detectors rotate 360 degrees, up to 128 images; 3D displays possible.
- Accuracy now compared with MRI, at very low cost."""),
            ("Indications", """(`OMS Reference` [p44-p45])

- Growth assessment of the facial skeleton (dynamic; compare paired structures)
- Early skeletal metastases; survey for occult lesions; extent of multiple osseous lesions
- Diagnosis of benign or malignant neoplasm
- Abnormal metabolism or growth in the jaws
- Cessation of growth, to time corrective surgery
- Fate of bone grafts: rejection, vascularity, viability, uptake

**Clinical applications**

- Salivary gland disorders
- Early silent bone lesions
- Early metastasis from a primary malignancy
- Spread of infections such as tuberculosis
- Postoperative graft uptake: a **free graft** takes up first at the ends then the centre; a cold area means rejection; a **vascularized graft** shows good uptake throughout immediately
- Response to treatment, for example tuberculous jaw lesions before and after
- Inflammation or infection: osteomyelitis, avascular necrosis
- Neoplasms: primary bone tumors, osteosarcoma, Ewing's sarcoma, metastasis, recurrence in the stump
- Metabolic disorders
- TMJ: condylar hyperplasia, ankylosis"""),
            ("Advantages", """(`OMS Reference` [p45])

- 99mTc easily available
- Inexpensive, noninvasive
- Low radiation dose
- No adverse effects
- Painless and safe
- High proton yield
- Short time, ideal for children
- No special preparation"""),
        ],
        [("Free versus vascularized graft on bone scan", ["Feature", "Free graft", "Vascularized graft"],
          [["Early uptake", "Ends first, then centre", "Throughout, immediately"], ["Failure", "Cold area", "Loss of uptake"]])],
        "a skeleton or jaw with one hot and one cold area labelled with their meanings.",
        [
            ("Commonest isotope?", "99mTechnetium methylene diphosphonate"),
            ("Another radiopharmaceutical?", "67Gallium"),
            ("What is a hot area?", "Increased tracer uptake and vascular activity"),
            ("What gives a cold area?", "Cyst or necrosis"),
            ("Sensitivity and specificity?", "High sensitivity, low specificity"),
            ("Who introduced radionuclide imaging?", "Subramanian and Macfee, 1971"),
            ("Skeletal deposition in one hour?", "50%"),
            ("Route of excretion?", "Urinary tract"),
            ("When is the skeletal image best?", "Two to four hours after injection"),
            ("Expand SPECT.", "Single photon emission computed tomography"),
            ("Sign of graft rejection?", "Cold area"),
            ("Why is it ideal for children?", "Short time needed"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "prin_ch02_contrast_ecg",
        "Sialography, Arthrography, Angiography and Electrocardiography",
        "8 min read",
        [
            "Sialography images ducts and acini of major salivary glands, especially parotid and submandibular (OMS Reference, p45).",
            "Arthrography outlines upper and lower TMJ compartments and the disk; contraindicated in acute infection and contrast sensitivity (p45).",
            "Angiography: contrast into the carotid or vertebral artery; used for AV malformations and embolization (p45).",
            "ECG is advised above 40 years and in known heart, renal or thyroid disorders (p45).",
        ],
        "Before arthrography ask two things: any acute infection, any contrast sensitivity.",
        (
            ["Describe the contrast radiographic techniques used in maxillofacial surgery."],
            ["Sialography.", "Arthrography.", "Angiography.", "Indications for ECG before oral surgery."],
            ["Name two autoimmune disorders diagnosed by sialography.", "Above what age is ECG advised?"],
        ),
        [
            ("Sialography", """(`OMS Reference` [p45])

> "Sialography is a radiographic technique to detect and monitor salivary gland disease"

Examines all ducts and acini of the major glands; shows integrity and location. Used for:

- Sialoliths or foreign bodies
- Extent of ductal damage after infection
- Suspected neoplasm: location, extent, size
- Fistulae, diverticulae, strictures
- Autoimmune disorders such as Sjogren's syndrome and Mikulicz's disease"""),
            ("Arthrography", """(`OMS Reference` [p45])

> "Arthrography is the introduction of an opaque contrast material in the joint space, so as to permit evaluation of structures that would otherwise be radiographically invisible."

- Very important in TMJ imaging: upper and lower joint compartments and the articular disk (meniscus).
- **Contraindicated:** acute infection; sensitivity to contrast medium."""),
            ("Angiography", """(`OMS Reference` [p45])

- Studies intracranial and extracranial vessels.
- Radiopaque contrast injected percutaneously into the carotid artery in the neck or a vertebral artery, by catheterization of the femoral, axillary, brachial or subclavian artery.
- Films in various planes within seconds: arterial, capillary and venous circulation; distribution, size, position and lumen.
- Maxillofacial use: distribution of the **external carotid artery**; aneurysms, **AV malformations** and feeder vessels, vascular tumors.
- Coupled with **embolization** of the feeder vessel before surgery."""),
            ("Electrocardiography", """(`OMS Reference` [p45])

ECG records changes in electrical potential with contraction of the heart. It determines:

- Changes in rate and rhythm
- Changes in impulse generation and conduction
- Areas of infarction
- Valvular dysfunction (stenosis and regurgitation)
- Changes in heart size

**Advised in**

- Patients above 40 years
- Known heart ailments
- Known renal disorders
- Known thyroid disorders"""),
        ],
        [("Contrast studies", ["Study", "Contrast goes into", "Shows"],
          [["Sialography", "Salivary duct", "Ducts and acini"], ["Arthrography", "Joint space", "Compartments and disk"], ["Angiography", "Artery", "Vessels and feeders"]])],
        "three columns: duct, joint space, artery, each with what the contrast outlines.",
        [
            ("Which glands are most often studied by sialography?", "Parotid and submandibular"),
            ("Name two autoimmune diseases seen on sialography.", "Sjogren's syndrome and Mikulicz's disease"),
            ("What is arthrography?", "Opaque contrast in the joint space"),
            ("What structure of TMJ does it delineate?", "Disk and both compartments"),
            ("Contraindications of arthrography?", "Acute infection and contrast sensitivity"),
            ("Where is contrast injected in angiography?", "Carotid or vertebral artery"),
            ("Therapeutic use with angiography?", "Embolization of feeder vessels"),
            ("Vascular lesion studied?", "Arteriovenous malformation"),
            ("What does ECG record?", "Electrical potential changes with cardiac contraction"),
            ("Age for routine ECG?", "Above 40 years"),
            ("Other conditions needing ECG?", "Heart, renal and thyroid disorders"),
            ("Can ECG show heart size change?", "Yes, as listed in the source"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "prin_ch02_hematology",
        "Hematological Investigations and Coagulation Tests",
        "14 min read",
        [
            "Hemoglobin: females 12-16 g%, males 14-18 g%; below 12 g% in adults is anemia (OMS Reference, p46).",
            "WBC 5,000-10,000/mm3; children under 7 years 6,000-15,000 (p46).",
            "Differential: neutrophils 50-70%, lymphocytes 25-40%, monocytes 3-8%, eosinophils 1-8%, basophils 0-1% (p46).",
            "Platelets 150,000-400,000/mm3; ESR females 0-20, males 0-10 mm/hour (Wintrobe) (p47).",
            "Bleeding time 3-5 min (Duke); clotting time 4-10 min (Lee-White); PT 12-14 s; PTT 25-45 s (p47).",
            "PT tests the extrinsic and common pathways (p47).",
        ],
        "A low hemoglobin is a reason to refer and find the cause before surgery, not just a number to note.",
        (
            ["Describe the hematological investigations done before oral surgery."],
            ["Differential white cell count.", "Coagulation tests.", "Complete blood count."],
            ["Normal platelet count.", "Which pathway does PT measure?", "Causes of eosinophilia."],
        ),
        [
            ("Hemoglobin and CBC", """(`OMS Reference` [p46])

> "Hemoglobin (Hb) indicates the oxygen-carrying capacity of blood."

- **Normal:** females 12-16 g%; males 14-18 g%.
- Below 12 g% in adults: anemia. Commonest cause is **iron deficiency** from decreased intake of essential compounds (vitamins B1, B6, B12, iron, vitamin C). Also decreased absorption of iron and B6 (sprue, pernicious anemia), marrow depression, blood loss (bleeding piles, gastric or duodenal ulcer, heavy menstrual flow, hemoptysis, postpartum bleeding).
- Refer a low hemoglobin patient for cause and treatment before surgery.

**CBC** includes RBC count, WBC count, differential count, platelet estimate and blood smear. It helps determine nutritional status, detect infection, detect or rule out bleeding disorders and judge whether immune response is adequate for recovery."""),
            ("RBC and WBC", """(`OMS Reference` [p46])

| Test | Normal | Raised | Lowered |
|---|---|---|---|
| RBC | F 4.5-5.5, M 4.5-6.2 million/mm3 | Polycythemia, extreme dehydration | Anemia, pellagra, hemorrhage, liver disease |
| WBC | 5,000-10,000 cells/mm3; children under 7: 6,000-15,000 | Acute infection, uremia, leukemia, steroid therapy | Aplastic anemia, radiation therapy, infectious mononucleosis, malaria, AIDS, enteric fever, drug poisoning |

Physiological WBC rise: pregnancy, heat and cold, muscular exercise, emotional stress."""),
            ("Differential Count", """(`OMS Reference` [p46])

| Cell | Normal | Increased in | Decreased in |
|---|---|---|---|
| Neutrophils | 50-70% | Infections, granulocytic leukemia, after surgery, severe exercise, severe hemorrhage, burns | Aplastic anemia, viral infections, radiation, dialysis |
| Lymphocytes | 25-40% | Viral infections, tuberculosis, mononucleosis, syphilis, whooping cough, lymphocytic leukemia | Stress, uremia, steroid therapy |
| Monocytes | 3-8% | Monocytic leukemia, tuberculosis, chronic inflammation, collagen diseases (rheumatoid arthritis, SLE), subacute bacterial endocarditis, malaria, typhoid, kala-azar, protozoan infection | |
| Eosinophils | 1-8% | Allergy, parasites, collagen vascular disease, Addison's disease, malignancy | Stress, steroid therapy, ACTH excess, Cushing's syndrome |
| Basophils | 0-1% | Polycythemia, chronic myeloid leukemia | Stress, steroid therapy, acute rheumatic fever, thyrotoxicosis |

**Eosinophilia types:** parasitic (helminthiasis, filariasis); allergic (asthma, urticaria, dermatitis); skin related (scabies, eczema, pemphigus)."""),
            ("Platelets and ESR", """(`OMS Reference` [p47])

**Platelets:** 150,000-400,000 cells/mm3.

- **Raised:** malignancy, after surgery or splenectomy, rheumatoid arthritis, iron deficiency anemia, trauma, acute hemorrhage.
- **Lowered:** idiopathic thrombocytic purpura, marrow invasion or aplasia, hypersplenism, DIC, cirrhosis, massive transfusion, viral infections, infectious mononucleosis.

**ESR:** females 0-20 mm/hour, males 0-10 mm/hour (Wintrobe). Nonspecific; raised in chronic infection, infarction, trauma, inflammation. Correlate with symptoms."""),
            ("Coagulation Tests", """(`OMS Reference` [p47])

| Test | Normal and method | Meaning and causes of prolongation |
|---|---|---|
| Bleeding time | About 3-5 min, Duke (filter paper) | Lag from start of bleeding to beginning of clot; raised in thrombocytopenia, capillary wall abnormality (vitamin C lack), platelet defects, drugs (aspirin, warfarin) |
| Clotting time | About 4-10 min, Lee-White (capillary tube) | As printed: the interval from formation of platelet plug to completion of vasoconstriction and clot formation; raised in thrombocytopenia, hypersplenism, factor deficiency, anticoagulants |
| Prothrombin time | Usually 12-14 s, with control; within 2 s of control normal | **Extrinsic and common** pathways; raised in deficiency of I, II, V, VII, X, anticoagulants, cirrhosis, hepatitis, obstructive jaundice, colitis, celiac disease, sprue, salicylates |
| Partial thromboplastin time | Usually 25-45 s, with control; within 4 s normal | Raised in deficiency of I, II, V, VII, IX, X, XI, XII and heparin therapy |
| Thromboplastin generation time | 12 s or less | Differentiates specific deficiencies: V, VIII, IX, X, XI, XII |

**Note:** Chapter 50 of the same book prints platelets 150,000-450,000 and PTT under 45 s (p1052)."""),
        ],
        [("PT versus PTT", ["Feature", "PT", "PTT"],
          [["Normal", "12-14 s", "25-45 s"], ["Allowed from control", "2 s", "4 s"], ["Monitors (source)", "Anticoagulant therapy", "Heparin therapy"]])],
        "a differential count chart with the five cells and their normal percentages.",
        [
            ("Normal male hemoglobin?", "14-18 g%"),
            ("Anemia cut off in adults?", "Below 12 g%"),
            ("Commonest cause of anemia?", "Iron deficiency"),
            ("Normal WBC count?", "5,000-10,000 per mm3"),
            ("Neutrophil percentage?", "50-70%"),
            ("Lymphocytes are raised in?", "Viral infections and tuberculosis"),
            ("Basophil percentage?", "0-1%"),
            ("Normal platelet count?", "150,000-400,000 per mm3"),
            ("ESR method quoted?", "Wintrobe"),
            ("Bleeding time and method?", "3-5 minutes, Duke"),
            ("Clotting time and method?", "4-10 minutes, Lee-White"),
            ("PT measures which pathway?", "Extrinsic and common"),
            ("PTT is prolonged by which drug?", "Heparin"),
            ("Normal thromboplastin generation time?", "12 seconds or less"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "prin_ch02_biochemistry",
        "Biochemical, Specific and Urine Investigations, Culture and Sensitivity",
        "14 min read",
        [
            "BUN 10-20 mg/100 mL; creatinine 0.7-1.4 mg/100 mL, the more sensitive index of filtration (OMS Reference, p47).",
            "Sodium 135-145, potassium 3.2-5.5, chloride 95-105 mEq/L (p47).",
            "Calcium 8.5-10.5 and phosphorus 2.5-4.5 mg/100 mL (p48).",
            "Fasting glucose 65-110, postprandial 120-160 mg/100 mL (p48).",
            "ELISA screens for HIV; two positive tests by different methods confirm (p48).",
            "Urine specific gravity 1.001-1.035, pH 4.6-8.0 (p49).",
        ],
        "Bence Jones protein in urine points to multiple myeloma.",
        (
            ["Describe the biochemical investigations relevant to a patient for oral surgery."],
            ["Renal function tests.", "Liver function tests.", "Serum calcium and phosphorus.", "Urine analysis.", "Culture and antibiotic sensitivity."],
            ["Normal serum potassium.", "Australia antigen test.", "Arterial pH."],
        ),
        [
            ("Renal Function and Electrolytes", """(`OMS Reference` [p47])

| Test | Normal | Abnormal values |
|---|---|---|
| Blood urea nitrogen | 10-20 mg/100 mL | Low: advanced liver disease, low protein diet. High: renal disorders with reduced glomerular filtration |
| Serum creatinine | 0.7-1.4 mg/100 mL | High: impaired renal function and muscle disease; **more sensitive** than BUN for filtration rate |
| Sodium | 135-145 mEq/L | Low: cirrhosis, congestive cardiac failure, adrenal insufficiency, nephritis, excess diuretics, water intoxication. High: water loss (diarrhea, vomiting, sweating), diabetes mellitus |
| Potassium | 3.2-5.5 mEq/L | High: release after surgery, crush injury, hemolysis, renal failure, acidosis. Low: fluid loss from GI or urinary tract |
| Chloride | 95-105 mEq/L | Fluctuates with sodium |"""),
            ("Liver Function, Calcium, Phosphorus", """(`OMS Reference` [p48])

| Test | Normal | Abnormal values |
|---|---|---|
| Alkaline phosphatase | 1.5-4.5 Bodansky units | High: hepatic obstruction; increased osteoblastic activity (Paget's disease, cherubism) |
| Serum albumin | 3.5-5.0 g/100 mL | High: dehydration. Low: nephritis, chronic glomerulonephritis, ulcerative colitis, protein losing enteropathy, Laennec's cirrhosis, hepatitis |
| Bilirubin | Total below 0.8, direct below 0.5, indirect below 0.3 mg/100 mL | Measured as direct (conjugated) and total; the difference is unconjugated |
| SGOT | 10-50 mU/mL | High: myocardial infarction, hepatitis, cirrhosis, liver neoplasm, necrosis. Low: beriberi, uncontrolled diabetes with acidosis |
| SGPT | 6-36 mU/mL | High: myocardial infarction and liver damage, more in liver damage |
| Calcium | 8.5-10.5 mg/100 mL | High: osteolysis (hyperparathyroidism, bone metastasis). Low: hypoparathyroidism, pseudohypoparathyroidism, tetany, hypoalbuminemia, acute pancreatitis, renal failure, starvation |
| Phosphorus | 2.5-4.5 mg/100 mL | High: hypoparathyroidism, pseudohypoparathyroidism, secondary hyperparathyroidism from chronic renal failure, metabolic acidosis. Low: primary hyperparathyroidism, vitamin D deficiency, malabsorption, chronic antacid use |"""),
            ("Glucose and Blood Gases", """(`OMS Reference` [p48])

- **Fasting glucose:** 65-110 mg/100 mL. **Postprandial:** 120-160 mg/100 mL.
- **High:** diabetes mellitus, Cushing's syndrome, pancreatitis, pheochromocytoma. **Low:** hypoglycemia.

**Blood gases** are measured with altered ventilation, hypoxemia, hypocapnia, hypercapnia or pH disturbance.

| Parameter | Normal |
|---|---|
| PO2 | 80-95 mm Hg |
| SaO2 | 93-98% |
| PCO2 | 36-43 mm Hg |
| Bicarbonate | 20-30 mEq/L |
| Arterial pH | 7.35-7.45 |"""),
            ("Specific Tests", """(`OMS Reference` [p48])

- **ELISA for HIV 1 and 2 antibodies:** screening test; **two positive tests by different methods** confirm infection.
- **Australia antigen test:** presence or absence of hepatitis B virus; positive indicates a carrier."""),
            ("Urine Analysis", """(`OMS Reference` [p48-p49])

Usually 100 mL of the first morning sample in a sterile container. **Normal:** straw yellow and clear (turbidity indicates cells and casts); specific gravity 1.001-1.035; pH 4.6-8.0.

| Item | Normal | Presence indicates |
|---|---|---|
| RBC | Male 0-3, female 0-5 per HPF | |
| WBC | 0-4 per HPF | |
| Epithelial cells, hyaline casts | Occasional | |
| Bacteria | None | Urinary tract infection |
| Blood | Negative | Trauma, infection, menses, renal stones, transfusion reaction |
| Bilirubin, bile pigments | Negative | Hepatitis, obstructive jaundice |
| Glucose | Negative | Diabetes, pancreatitis, shock, coronary thrombosis |
| Ketones | Negative | Pregnancy, diabetic ketoacidosis, hyperthyroidism, fever, starvation |

- **Protein:** usually 35 mg in 24 hours; albumin may normally be present. Others: globulin, Bence Jones protein, mucin, hemoglobin.
- **Bence Jones protein** (made by plasma cells): multiple myelomatosis. **Hemoglobin:** hemolysis with urinary tract bleeding.
- **Proteinuria:** prerenal (postural, severe infection and fever, cerebral injury); renal (glomerulonephritis, diabetic glomerulosclerosis); postrenal (inflammation of ureter and bladder)."""),
            ("Culture and Sensitivity", """(`OMS Reference` [p49])

- Cultures from throat, sputum, pus, urine or stool. Oral specimens: exudate, needle aspiration or swab.
- Throat or pus sample on an **autoclaved swab stick**; use **transport medium** if it cannot be inoculated at once. Suspected tuberculosis: send in **normal saline**.
- Media: blood agar, chocolate agar.
- Sensitivity testing: **agar disk diffusion** (paper discs with standard antibiotic concentrations) or **serial dilution** in tubes."""),
        ],
        [("BUN versus creatinine", ["Feature", "BUN", "Creatinine"],
          [["Normal (mg/100 mL)", "10-20", "0.7-1.4"], ["Sensitivity", "Less", "More sensitive for filtration"]])],
        "a box chart of normal values grouped as renal, electrolytes, liver, mineral, glucose and gases.",
        [
            ("Normal serum creatinine?", "0.7-1.4 mg/100 mL"),
            ("Normal sodium?", "135-145 mEq/L"),
            ("Normal potassium?", "3.2-5.5 mEq/L"),
            ("Normal calcium?", "8.5-10.5 mg/100 mL"),
            ("Normal fasting glucose?", "65-110 mg/100 mL"),
            ("Alkaline phosphatase rises in which jaw related bone conditions?", "Paget's disease and cherubism"),
            ("Normal arterial pH?", "7.35-7.45"),
            ("Normal PO2?", "80-95 mm Hg"),
            ("Screening test for HIV?", "ELISA"),
            ("Test for hepatitis B carrier?", "Australia antigen"),
            ("Bence Jones protein indicates?", "Multiple myelomatosis"),
            ("Transport of suspected TB sample?", "Normal saline"),
            ("Two sensitivity methods?", "Disk diffusion and serial dilution"),
        ],
    ),
]
