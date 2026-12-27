# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 18, Recent Advances
Chapter 53: Recent Advances in Oral and Maxillofacial Surgery
(OMS Reference, PDF pages 1089-1109), part A

1. Radiology and imaging: CT, MRI, PET and PET/CT
2. 3D surface imaging, rapid prototyping, surgical guides and custom implants
3. Intraoperative navigation and robotic surgery
4. Minimally invasive surgery and endoscopes
5. Tissue engineering and regeneration
6. Advances in local anesthesia
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.adv_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "adv_ch53_imaging",
        "Advances in Imaging: Digital Radiography, CT, MRI, PET and PET/CT",
        "11 min read",
        [
            "CT shows bone better than soft tissue; DICOM data can build 3D models (OMS Reference, p1089).",
            "MRI uses no ionizing radiation and gives excellent soft tissue detail (p1089).",
            "FDG is the most widely used PET tracer; it is trapped as 2-deoxyglucose-6-phosphate (p1089).",
            "PET/CT combines metabolic and anatomic information on one device (p1090).",
            "Benign causes such as tuberculous cervical nodes may mimic malignancy on PET (p1090).",
        ],
        "PET lights up glucose use, not cancer: infection and inflammation glow too.",
        (
            ["Write about the recent advances in imaging in oral and maxillofacial surgery."],
            ["PET/CT in head and neck cancer.", "MRI in maxillofacial surgery.", "CT and 3D reconstruction."],
            ["Which tracer is commonest in PET?", "Why is MRI radiation free useful?", "What is DICOM?"],
        ),
        [
            ("Digital Radiography, CT and MRI", """(`OMS Reference` [p1089])

**Digital radiography:** images instantly, less ionizing radiation; easy storage, manipulation and retrieval.

**CT**

- Invaluable for craniofacial morphology; better for bone than soft tissue.
- Multislice scanners capture all three planes in seconds.
- **CT angiograms** show vascular anatomy in vascular lesions.
- **DICOM** (digital imaging and communication in medicine) files can build actual 3D models.

**MRI**

- Faster machines; no long stay in closed chambers.
- **No ionizing radiation**, excellent soft tissue detail.
- Head and neck malignancies, TMJ pathology, vascular lesions.
- MR angiograms help differentiate **high flow from low flow** vascular malformations.
- MRI DICOM data can also produce stereolithographic models."""),
            ("PET: Principle", """(`OMS Reference` [p1089-p1090])

> **PET:** "The PET is used to study in vivo metabolic processes by using physiologically active compounds labeled with short-acting positron emitting isotopes."

- Tracers: **oxygen-15, nitrogen-13, fluorine-18** bound to metabolic molecules.
- **Fluorodeoxyglucose (FDG)** is the most widely used.

1. Given IV, FDG is trapped in cells as 2-deoxyglucose-6-phosphate.
2. The unstable fluorine nucleus emits a **positron**.
3. The positron travels a millimetre or less and meets an electron: **annihilation**.
4. Two **gamma photons** are released at about **180 degrees**.
5. Detectors build three dimensional images of glucose uptake.

Malignant cells are detected because of **increased glucose metabolism**."""),
            ("PET/CT: Advantages and Uses", """(`OMS Reference` [p1090])

- PET alone correlates poorly with anatomy, so it is read with CT or MRI; **PET/CT on one device** gives excellent localization.

**Uses**

1. Early detection before morphological change.
2. Staging, response to nonsurgical therapy, early recurrence.
3. Metastatic or recurrent disease and **occult primary** of unknown origin.
4. Demarcating tumor margins where clinical assessment is hard.
5. Separating recurrence from changes after surgery or radiotherapy.
6. Whether enlarged nodes are involved or reactive; small foci.
7. Whole body in one step with much lower dose than whole body CT.
8. TMJ growth abnormalities such as **condylar hyperplasia**."""),
            ("Limitations", """(`OMS Reference` [p1090])

- Benign causes and artifacts can simulate FDG uptake, for example **tuberculous cervical lymph nodes**.
- Radiologists and nuclear medicine physicians must know head and neck uptake patterns."""),
        ],
        [("CT versus MRI versus PET/CT", ["Feature", "CT", "MRI", "PET/CT"],
          [["Best for", "Bone", "Soft tissue", "Metabolic activity with anatomy"], ["Radiation", "Ionizing", "None", "Ionizing"], ["Typical use", "Trauma, 3D models", "TMJ, tumors, vessels", "Staging, recurrence"]])],
        "the PET principle: FDG trapped, positron emitted, annihilation, two photons at 180 degrees.",
        [
            ("Which tissue does CT show better?", "Bone"),
            ("What is DICOM?", "Digital imaging and communication in medicine"),
            ("Main advantage of MRI?", "No ionizing radiation and excellent soft tissue detail"),
            ("How does MRI angiography help vascular lesions?", "Separates high flow from low flow"),
            ("Commonest PET tracer?", "Fluorodeoxyglucose"),
            ("Trapped form of FDG?", "2-deoxyglucose-6-phosphate"),
            ("Angle between annihilation photons?", "About 180 degrees"),
            ("Why do tumors show on PET?", "Increased glucose metabolism"),
            ("Weakness of PET alone?", "Poor anatomical correlation"),
            ("A benign mimic on PET?", "Tuberculous cervical lymph node"),
            ("TMJ use of PET/CT?", "Condylar hyperplasia"),
            ("Name three positron tracers.", "Oxygen-15, nitrogen-13, fluorine-18"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "adv_ch53_models_guides",
        "3D Surface Imaging, Rapid Prototyping, Stereolithography, Surgical Guides and Custom Implants",
        "10 min read",
        [
            "Stereophotogrammetry and laser surface scanning capture the face in 3D, accurate to 0.5 mm (OMS Reference, p1090).",
            "Rapid prototyping creates physical models from medical scan data, layer by layer (p1091).",
            "Stereolithography is the most used technology: a laser solidifies ultraviolet sensitive resin (p1091).",
            "Surgical guides reproduce the virtual plan and reduce operating time (p1092).",
            "Mirror imaging of the normal side guides reconstruction (p1092).",
        ],
        "Plan on the screen, rehearse on the model, bend the plate before the incision.",
        (
            ["Describe the applications of rapid prototyping and computer assisted planning in maxillofacial surgery."],
            ["Stereolithography.", "Surgical guides.", "Stereophotogrammetry."],
            ["What is rapid prototyping?", "Name the technologies used.", "How is a mirror image useful?"],
        ),
        [
            ("3D Surface Imaging", """(`OMS Reference` [p1090-p1091])

| Technique | How it works |
|---|---|
| **Stereophotogrammetry** | Two or three cameras linked to a computer capture a stereo image by triangulation |
| **Laser surface scanning** | Light and camera record the exact position of surface points |

- Accuracy up to **0.5 mm**.
- Diagnosis, planning, comparing outcomes; orthognathic surgery, orthodontics, craniofacial deformities.
- Soft tissue photographs can be superimposed on CT or CBCT bone data, allowing 3D cephalometry."""),
            ("Rapid Prototyping", """(`OMS Reference` [p1091])

> "Rapid prototyping is the process of creation of physical models from medical scan data."

- Built in layers; reproduces internal and external anatomy.
- Data from CT, CBCT or MRI.

**Technologies (industrial in origin)**

1. Stereolithography (most common).
2. Selective laser sintering.
3. 3D printing.
4. Fused deposition modeling.
5. Digital light processing.
6. Polyjet modeling."""),
            ("Uses of Stereolithographic Models", """(`OMS Reference` [p1091])

- Stereolithography selectively solidifies an **ultraviolet sensitive liquid medical resin** with a laser.
- Diagnosis, surgical planning, teaching.
- Custom implants and prosthetic devices.
- Wax replacement of avulsed structures or mirror image structures.
- **Prebending osteosynthesis plates**, fabricating templates, choosing stock alloplasts.
- Surgical guides and tissue engineering scaffolds."""),
            ("Surgical Guides and Custom Implants", """(`OMS Reference` [p1091-p1092])

- CT or CBCT data becomes a virtual 3D model.
- Virtual planning for orthognathic surgery, distraction osteogenesis, implants.
- Produces surgical guides, stents, customized implants; operation follows the plan with **less operating time**.
- Implant templates transfer the planned position and avoid errors and injury to the **inferior alveolar nerve canal**.
- Osteotomy, distractor placement and occlusal wafer guides.
- Guides are a reliable **physical alternative to computer guided navigation**.
- Mirror image of the normal side guides reconstruction; prototyping makes patient-specific implants."""),
        ],
        [("Surgical guide versus navigation", ["Feature", "Surgical guide", "Navigation"],
          [["Nature", "Physical template", "Real time tracking"], ["Made", "Before surgery by prototyping", "Uses scans and fiducial markers"]])],
        "a workflow: CT or CBCT, DICOM, virtual plan, printed model or guide, surgery.",
        [
            ("Two 3D surface imaging methods?", "Stereophotogrammetry and laser surface scanning"),
            ("Principle of stereophotogrammetry?", "Triangulation with two or three cameras"),
            ("Accuracy of surface images?", "Up to 0.5 mm"),
            ("Define rapid prototyping.", "Creation of physical models from medical scan data"),
            ("Commonest technology?", "Stereolithography"),
            ("Material in stereolithography?", "Ultraviolet sensitive liquid resin"),
            ("What cures it?", "A laser beam"),
            ("Use of models for plates?", "Prebending"),
            ("Guides for orthognathic surgery?", "Osteotomy, distractor and occlusal wafer guides"),
            ("Nerve protected by implant templates?", "Inferior alveolar"),
            ("Use of mirror imaging?", "Reconstruct the abnormal side from the normal"),
            ("Scan sources for models?", "CT, CBCT or MRI"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "adv_ch53_navigation_robotics",
        "Intraoperative Navigation and Robotic Surgery",
        "8 min read",
        [
            "Image guided surgery allows smaller incisions, direct access and less invasive procedures (OMS Reference, p1093).",
            "Fiducial markers are stable landmarks identified on both the virtual and actual patient (p1093).",
            "Tracking uses optical or electromagnetic transmitters, one on the patient and one on the instrument (p1093).",
            "Robotic surgery: the surgeon controls a robotic arm from a distance (p1093).",
            "Transoral robotic surgery (da Vinci based) means less blood loss, scarring and hospital stay (p1093).",
        ],
        "Navigation tells the surgeon where the instrument is; a robot moves it.",
        (
            ["What is image guided surgery? Describe intraoperative navigation and robotic surgery."],
            ["Fiducial markers.", "Transoral robotic surgery."],
            ["Define fiducial markers.", "Which tracking sources are used?", "Advantages of TORS."],
        ),
        [
            ("Why Navigation", """(`OMS Reference` [p1092-p1093])

- Cranial surgery has complex anatomy, high-risk structures and high functional and esthetic demands.
- Conventionally the surgeon transfers the plan by spatial sense and experience.
- Image guided surgery integrates preoperative 3D imaging with intraoperative manipulation and navigation in sensitive areas.

**Benefits:** smaller incisions, direct access to targets, less invasive procedures; control in difficult areas and fewer human errors."""),
            ("Components and Principle", """(`OMS Reference` [p1093])

1. A **virtual patient** is generated from preoperative scans.
2. Stable landmarks are identified on both virtual and actual patient: **fiducial markers**.
3. Tracking by **transmitters** using an optical or electromagnetic source: one on the patient, one on the instrument.
4. The computer integrates actual and virtual data using the fiducials and locates patient and instrument in space.

Also used in neurosurgery, endoscopic sinus surgery and some orthopedic procedures."""),
            ("Robotic Surgery", """(`OMS Reference` [p1093])

- A **robotic arm controlled by the surgeon**, sitting away from the table, performs the procedure.
- Great precision in difficult areas through minimal access.
- **TORS** (transoral robotic system, da Vinci arm) for difficult head and neck surgery.

**Benefits of TORS:** less invasive, fewer complications, shorter stay, less blood loss, little scarring, fewer temporary and permanent effects such as loss of speech or swallowing, greater precision, less pain and nerve damage."""),
        ],
        [("Conventional versus image guided surgery", ["Feature", "Conventional", "Image guided"],
          [["Plan transfer", "Surgeon's spatial sense", "Computer integration"], ["Incision", "Larger", "Smaller"], ["Error", "More dependent on skill", "Reduced"]])],
        "the navigation loop: scan, virtual patient, fiducials, trackers on patient and instrument, live position.",
        [
            ("Benefits of image guided surgery?", "Smaller incisions, direct access, less invasive"),
            ("What are fiducial markers?", "Stable landmarks on virtual and actual patient used as tracking guides"),
            ("Two tracking sources?", "Optical and electromagnetic"),
            ("How many transmitters?", "Two"),
            ("Where are they placed?", "One on the patient, one on the instrument"),
            ("Other specialties using it?", "Neurosurgery, sinus surgery, orthopedics"),
            ("Who controls a surgical robot?", "The surgeon, from a distance"),
            ("Expand TORS.", "Transoral robotic system"),
            ("Robot named in the chapter?", "da Vinci"),
            ("Two functions spared better by TORS?", "Speech and swallowing"),
            ("Effect on hospital stay?", "Shorter"),
            ("Effect on blood loss?", "Less"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "adv_ch53_endoscopy",
        "Minimally Invasive Surgery and Endoscopy in the Maxillofacial Region",
        "9 min read",
        [
            "First endoscopic application was sinus surgery; functional endoscopic sinus surgery is standard of care (OMS Reference, p1093).",
            "Uses: synostosis, brow lift, frontal sinus fracture, orbital decompression, osteotomies, condylar fractures (p1093).",
            "Endoscopic condylar fixation: limited transoral incision, invisible scar, minimal facial nerve risk (p1094).",
            "Sialoendoscopy removes stones without open surgery and is advised when the stone is not seen radiologically (p1094).",
            "Fiberoptic assisted intubation helps in difficult airways (p1094).",
        ],
        "A small incision moves the difficulty from the tissues to the surgeon's eye and hands.",
        (
            ["Discuss the role of endoscopes in oral and maxillofacial surgery."],
            ["Sialoendoscopy.", "Endoscopic assisted reduction of condylar fractures."],
            ["First endoscopic surgical application?", "Why is the facial nerve safer?", "Uses of sialoendoscopy?"],
        ),
        [
            ("Development and Applications", """(`OMS Reference` [p1093])

- Improved optics and instruments; **flexible endoscopes** changed many fields.
- First applied in sinus surgery; **functional endoscopic sinus surgery** is now standard of care.

**Craniomaxillofacial uses**

- Cranial synostosis correction.
- Brow lift and forehead contouring.
- Frontal sinus fracture repair.
- Orbital decompression.
- Osteotomies and fracture repair including the mandibular condyle.
- Commonly assists trauma, orthognathic, sialoendoscopy and TMJ surgery."""),
            ("Advantages", """(`OMS Reference` [p1093])

- Teaching: anatomy shown and manoeuvres instructed on a monitor without obstructing the view; others can watch.
- Deep areas reached through small incisions: less morbidity and shorter stay."""),
            ("Condylar Fractures, TMJ and Salivary Glands", """(`OMS Reference` [p1094])

- Flexible endoscopes for **TMJ arthroscopy** and **salivary gland endoscopy**.
- **Condylar fractures:** endoscopically assisted open reduction and internal fixation through a limited transoral incision: invisible scars and minimal facial nerve risk.

**Sialoendoscopy**

- Nonsurgical removal of stones; used for obstructive sialadenitis.
- Recommended whenever a stone is not seen radiologically.
- Balloon dilation of ductal strictures, basket retrieval of stones, washing out mucus plugs.

**Airway:** fiberoptic assisted intubation for difficult airways."""),
        ],
        [("Open versus endoscopic condylar fixation", ["Feature", "Extraoral open", "Endoscopic transoral"],
          [["Scar", "Visible", "Invisible"], ["Facial nerve risk", "Present", "Minimal"], ["Incision", "Larger", "Limited"]])],
        "a list diagram of endoscopic applications from skull to salivary duct.",
        [
            ("First use of endoscopic surgery?", "Sinus surgery"),
            ("Standard of care mentioned?", "Functional endoscopic sinus surgery"),
            ("Cranial use?", "Synostosis correction"),
            ("Orbital use?", "Decompression"),
            ("Scar with endoscopic condylar fixation?", "Invisible"),
            ("Nerve protected?", "Facial nerve"),
            ("Glandular endoscopy name?", "Sialoendoscopy"),
            ("Main indication?", "Obstructive sialadenitis"),
            ("Duct stricture treatment?", "Balloon dilation"),
            ("Stone retrieval tool?", "Basket"),
            ("Endoscope aid for anesthetists?", "Fiberoptic intubation"),
            ("Educational benefit?", "Shared monitor view"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "adv_ch53_tissue_engineering",
        "Tissue Engineering and Regeneration: BMP, Stem Cells and Scaffolds",
        "12 min read",
        [
            "Three key components: stem cells, resorbable scaffolds and bioactive molecules such as growth factors (OMS Reference, p1094).",
            "rhBMP-2 is approved as an alternative to autograft for sinus augmentation and extraction socket ridge defects (p1095).",
            "Two stem cell types: adult and embryonic; clinical cells are currently autologous adult cells (p1095).",
            "Marrow and adipose cells are seeded on CAD/CAM resorbable scaffolds (p1095).",
            "The central problem is generating a blood supply within the construct (p1095-p1096).",
        ],
        "Cells, scaffold, signal: and then blood. A graft that cannot be perfused cannot fight infection or remodel.",
        (
            ["What is tissue engineering? Describe its components and applications in maxillofacial reconstruction."],
            ["Bone morphogenetic proteins.", "Stem cells in oral surgery.", "Dental sources of stem cells."],
            ["Name the triad of tissue engineering.", "What is a construct?", "What limits bone engineering?"],
        ),
        [
            ("Need and Definition", """(`OMS Reference` [p1094])

- Missing tissue after ablative surgery, trauma or congenital defects; autogenous bone, regional and free flaps are the mainstay but cause donor and recipient morbidity.

> **Tissue engineering:** "Tissue engineering is an interdisciplinary field comprising of cell biologists, biochemists, material scientists, engineers, and clinicians, and an understanding of the complex role of the various components with the aim to create limitless and readily available supply of off-the-shelf tissue regenerates."

- Three components: **stem cells, resorbable scaffolds, bioactive molecules** (growth factors).
- Scaffold plus cells is a **construct**, which may be made ex vivo and implanted."""),
            ("Growth Factors and BMPs", """(`OMS Reference` [p1095])

- **BMPs:** osteoinductive polypeptides that stimulate adult mesenchymal cells to become osteoblasts. The cells come from periosteum and paraperiosteal connective tissue.
- **rhBMP-2** (Infuse): approved as an alternative to autogenous graft for **sinus augmentation** and **localized ridge defects of extraction sockets**; also used for mandibular continuity defects.
- Very costly, but no harvest, so lower surgery cost and hospital stay narrow the difference."""),
            ("Stem Cells", """(`OMS Reference` [p1095])

| Type | Features |
|---|---|
| **Adult** | Autologous cells used clinically; for bone from **marrow and adipose tissue** |
| **Embryonic** | Pluripotent, from the inner cell mass of blastocysts; research use only in some countries |

- Problems before embryonic cells can be used: culture without animal proteins, avoiding **teratoma** formation and immune rejection.
- Marrow and fat harvest is not morbid; mesenchymal cells become osteoblasts, then osteocytes laying lamellar bone.
- The source uses the word dedifferentiate for this step; the usual term is **differentiate** (extra)."""),
            ("Scaffold, Stimulation and Limits", """(`OMS Reference` [p1095-p1096])

- Cells seed a **resorbable CAD/CAM scaffold** of the exact size of the missing segment.
- Stimulation: magnetic or galvanic, ultrasound, hypoxic or hyperoxic gradients, **TGF beta-1, BMPs, VEGF**.

**Limitations**

- No adequate **blood supply** inside the construct; without it bone regeneration cannot be the method of choice.
- Mandibular reconstruction reported but very expensive and experimental."""),
            ("Dental Stem Cell Sources", """(`OMS Reference` [p1096])

- Dental pulp of developing teeth, **shed deciduous teeth** and **dental follicle**: adult epithelial and mesenchymal stem cells.
- **Third molar removal** yields follicular cells, cementoblast-like cells and pulp stem cells.
- Hope for synthetic bone, skin, cartilage and muscle needs many disciplines combined."""),
        ],
        [("Adult versus embryonic stem cells", ["Feature", "Adult", "Embryonic"],
          [["Source", "Marrow, fat, dental tissues", "Blastocyst inner mass"], ["Clinical use", "Yes, autologous", "Research only"], ["Risk", "Low", "Teratoma, rejection"]])],
        "the tissue engineering triad of cells, scaffold and growth factors forming a construct.",
        [
            ("Three components of tissue engineering?", "Stem cells, scaffolds, bioactive molecules"),
            ("What is a construct?", "Scaffold combined with cells"),
            ("Action of BMPs?", "Turn mesenchymal cells into osteoblasts"),
            ("Source of adult mesenchymal cells?", "Periosteum and paraperiosteal tissue"),
            ("Approved uses of rhBMP-2?", "Sinus augmentation and extraction socket ridge defects"),
            ("Main drawback of rhBMP-2?", "Cost"),
            ("Two types of stem cells?", "Adult and embryonic"),
            ("Source of embryonic cells?", "Inner cell mass of blastocyst"),
            ("Tumor risk of embryonic cells?", "Teratoma"),
            ("Autologous cell sources for bone?", "Bone marrow and adipose tissue"),
            ("Central problem in bone constructs?", "Blood supply"),
            ("Dental sources of stem cells?", "Pulp, shed deciduous teeth, follicle"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "adv_ch53_local_anesthesia",
        "Advances in Local Anesthesia: Articaine, Phentolamine Reversal and Delivery Devices",
        "10 min read",
        [
            "Articaine: aminoamide, FDA approved 2000, 4% with 1:100,000 or 1:200,000 epinephrine (OMS Reference, p1096).",
            "Maximum dose of 4% articaine 7 mg/kg; as efficient as 2% lidocaine (p1096).",
            "Its extra ester group allows metabolism in plasma as well as liver (p1096).",
            "Phentolamine mesylate (FDA 2009) reverses soft tissue anesthesia; not below 6 years or under 15 kg (p1096).",
            "VibraJect, DentalVibe, Accupal and CompuDent use vibration to reduce injection pain (p1097).",
        ],
        "Articaine is an amide with an ester side chain: that one detail answers the metabolism question.",
        (
            ["Describe the recent advances in local anesthesia."],
            ["Articaine.", "Phentolamine mesylate.", "Newer local anesthetic delivery devices."],
            ["Maximum dose of articaine?", "How does phentolamine act?", "Why does articaine penetrate bone well?"],
        ),
        [
            ("Context", """(`OMS Reference` [p1096])

- Local pain management is the most critical aspect of patient care.
- Better agents and delivery systems are the most significant advances of the last decade; today's agents are safe, effective, reversible, with minimal allergy risk."""),
            ("Articaine", """(`OMS Reference` [p1096])

- New **aminoamide** local anesthetic; FDA approval **2000**.
- **4%** with 1:100,000 or 1:200,000 epinephrine.
- Ring structure: the source says a **thiopentone ring** in place of benzene, giving more lipid solubility and better tissue penetration and diffusion than lidocaine.
- **Buccal infiltration alone** can anesthetize the palatal and anterior lingual sides.
- **Additional ester group:** biotransformation in plasma as well as liver.
- Lower systemic toxicity and wide therapeutic range allow a higher concentration than other amides.
- **Maximum 7 mg/kg.**
- 4% articaine is as efficient as 2% lidocaine.

**Source error (extra, not from the source):** the ring is **thiophene**, not thiopentone."""),
            ("Reversal of Soft Tissue Anesthesia", """(`OMS Reference` [p1096])

- Lingering numbness for hours may be undesirable, especially in children.
- **Phentolamine mesylate (OraVerse)**, FDA approval **2009**.
- Adults and children; **not below 6 years or under 15 kg**.
- **Alpha-adrenergic antagonist:** vasodilatation speeds diffusion of the anesthetic into the vessels.
- Injected in the **same volume** as the local anesthetic."""),
            ("Delivery Devices", """(`OMS Reference` [p1096-p1097])

- Fear of the needle and injection pain are the main problems.
- New devices reduce pain and failure and give a more precise anesthetized area.
- Vibration technology: **VibraJect, DentalVibe, Accupal**; the source also lists **CompuDent** (vibrotactile group)."""),
        ],
        [("Articaine versus lidocaine", ["Feature", "Articaine", "Lidocaine"],
          [["Strength used", "4%", "2%"], ["Ring", "Thiophene", "Benzene"], ["Metabolism", "Plasma and liver", "Liver"], ["Diffusion in bone", "Better", "Less"]])],
        "a comparison chart of articaine and lidocaine, and the reversal step with phentolamine.",
        [
            ("Class of articaine?", "Aminoamide"),
            ("Year of FDA approval of articaine?", "2000"),
            ("Concentration available?", "4%"),
            ("Vasoconstrictor strengths?", "1:100,000 or 1:200,000"),
            ("Maximum dose?", "7 mg/kg"),
            ("Why metabolized in plasma?", "Extra ester group"),
            ("Equivalent lidocaine strength?", "2%"),
            ("Reversal agent?", "Phentolamine mesylate"),
            ("Its trade name?", "OraVerse"),
            ("Action of phentolamine?", "Alpha blockade with vasodilatation"),
            ("Age and weight limit?", "Not under 6 years or 15 kg"),
            ("Volume injected?", "Same as the local anesthetic"),
            ("Principle of DentalVibe?", "Vibration reduces injection pain"),
        ],
    ),
]
