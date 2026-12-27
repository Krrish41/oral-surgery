# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 7, Maxillofacial Trauma
Chapter 32: Principles of Treatment of Midfacial Fractures (OMS Reference, PDF pages 561-577; p577 ends with Points to Remember and the bibliography)

Essay topics:

1. Principles of Treatment and Methods of Reduction of Midface Fractures (Manual, Instruments, Traction)
2. Conservative and Open Treatment of Midface Fractures: Fixation by LeFort Type, Incisions and Manson's Energy Table
3. Fracture of the Orbital Floor (Blow-out Fracture)
4. Treatment of Zygomatic Complex Fractures: Approaches, Gillies and Keen, Fixation and Malunion
5. Fractures of the Nasal Bones: Diagnosis, Closed Reduction, Packing and Splints
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_ch29_principles import _likely

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    {
        "id": "trauma_ch32_principles_methods_of_reduction_midface",
        "title": "Principles of Treatment of Midfacial Fractures and Methods of Reduction: Manual, Disimpaction Forceps and Elastic Traction",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "9 min read",
        "key_points": [
            "Principles: reduction and fixation of the fractured bones to one another and to the skull; restoration of occlusion is a must; restore the bony framework and buttresses; as early as possible (OMS Reference, p561).",
            "Minibone plates have largely replaced conservative methods; both methods splint both jaws when the maxillary alveolar process is involved (p561).",
            "Immobilization to the skull about 6-8 weeks; IMF 3-4 weeks; no IMF needed after miniplate osteosynthesis (p561).",
            "Manual reduction in fresh, non-impacted fractures after arch bars; the lower jaw is the template (p561).",
            "Dingman and Harding 1951: dental compound in an impression tray; Propescu and Burlibasa 1966: rubber catheters or rubber dam strips for impacted maxillae (p561).",
            "Rowe's disimpaction forceps (right and left, in pairs; one prong in the nasal floor, one on the hard palate); Hayton Williams forceps for a split palate (p561-p562).",
            "Elastic traction (intraoral or extraoral) for delayed fractures 10-14 days old (p562)."
        ],
        "clinical_pearl": "The mandible is the template for the maxilla: apply arch bars first, then reduce manually or with Rowe's forceps and check the occlusion against the lower jaw; use traction only when the fracture is 10-14 days old and no longer mobile.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the principles of treatment of midfacial fractures and the methods of reduction.",
                     "Discuss manual reduction and reduction by traction of maxillary fractures."],
                    ["Rowe's maxillary disimpaction forceps.",
                     "Hayton Williams forceps.",
                     "Reduction of the impacted maxilla by rubber catheters.",
                     "Dingman and Harding's method.",
                     "Elastic traction in delayed midface fractures."],
                    ["What is the immobilization period of midface fractures?",
                     "For how long is IMF maintained?",
                     "Why is the mandible called a template?",
                     "When is elastic traction used?",
                     "Who described the dental compound method?"])
            },
            {
                "title": "2. Principles of Treatment",
                "content": """> "The principles of treatment of midfacial fracture consist of the reduction and fixation of the fractured bones to one another and to the skull. Restoration of the occlusion is a must for the correct reduction of the dentulous jaw segments." (`OMS Reference` [p561])

- The **bony framework and buttresses** of the midface must also be repositioned or restored and fixed; **restoration of form restores function**.
- Reduction and fixation by **conservative or operative methods**, **as early as possible**: the sooner, the greater the prospect of normalcy.
- After the availability of the **minibone plate system**, conservative methods have **largely been replaced by surgical methods**. Common to both: **splinting of both jaws in all cases in which the alveolar process of the maxilla is involved**.
- Fixation must be maintained by **external or internal skeletal fixation until consolidation**: immobilization to stable skeletal segments of the skull for approximately **6-8 weeks**. **IMF is maintained until occlusal disturbances can no longer result: 3-4 weeks**. If **miniplate osteosynthesis** has been performed, **no IMF is needed** `[p561]`."""
            },
            {
                "title": "3. Manual Reduction",
                "content": """Manual reduction can be carried out in **all fresh fractures where the fragments are not impacted**. As a rule **arch bars are applied first**; the **lower jaw serves as a template** so occlusion can be checked `[p561]`.

1. **Simple manipulation by hand** in fresh fractures: the maxilla is held between the index finger and thumb and brought into normal occlusion. Another method: fix **two double wires encircling the first and second maxillary molars**, twist them individually on either side, hold both twisted ends with wire holders or hemostats and move the maxilla **downward** simultaneously to achieve normal occlusion.
2. **Dingman and Harding (1951)**: **dental compound loaded into an impression tray** to mobilise the fractured maxilla, usable where **some fibrosis has set in** from delayed treatment; when the compound sets a firm grip is taken on the maxillary arch and the **tray handle is used to rock the maxilla**.
3. **Propescu and Burlibasa (1966)**: reduction by **rubber dam sheets, long ribbon or strip gauze, or rubber catheters**; for an **impacted maxilla** when simple manual mobilization is not possible and sophisticated instruments are unavailable. A rubber catheter end is passed from the nostril into the oropharynx, grasped with a hemostat and brought out of the mouth; the same on the other side; with **all four ends** grasped and the head stabilised, the maxilla is **rocked into normal occlusion**.
4. **Special instruments**: specially constructed **disimpaction forceps** take a firm grasp of the maxilla.
    - **Rowe's maxillary disimpaction forceps**: **right and left, always used in pairs**; **two pronged**, one prong in the **nasal floor** and the other on the **hard palate**.
    - **Hayton Williams forceps**: for **anterior traction in a split palate**; applied to the **buccal aspect of the alveolar process**, with **medial compression** until the two halves of the upper jaw are approximated; a **screw top** prevents crushing of the bone. Can be combined with Rowe's forceps; the stabilised maxillary block is then **disimpacted and drawn forward** (Fig. 32.1) `[p561-p562]`."""
            },
            {
                "title": "4. Reduction by Traction",
                "content": """(`OMS Reference` [p562])

- For fractures **already partly consolidated** or when **manual reduction has failed**: elastic traction to interdigitate the fragments. Mainly in **delayed cases, fracture 10-14 days old and no longer sufficiently mobile**.
- **Intraoral elastic traction**; **extraoral elastic traction with appropriate extension bars and side bars**.
- **Intraoral intermaxillary elastic traction** in an appropriate direction restores normal occlusion; once satisfactory occlusion is achieved it is **replaced by IMF**."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Principle?** Reduction and fixation of bones to each other and to the skull; occlusion restored `[p561]`.
* **Immobilization to the skull?** About 6-8 weeks `[p561]`.
* **IMF duration?** 3-4 weeks; none after miniplates `[p561]`.
* **Template?** The lower jaw `[p561]`.
* **Dingman and Harding?** Dental compound in an impression tray, 1951, for fibrosis in delayed cases `[p561]`.
* **Propescu and Burlibasa?** Rubber catheters, 1966, impacted maxilla `[p561]`.
* **Rowe's forceps?** Paired two-pronged; nasal floor and hard palate `[p561]`.
* **Hayton Williams forceps?** Split palate; medial compression with a screw top `[p562]`.
* **Traction indicated?** 10-14 day old fractures `[p562]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Conservative methods replaced by?** *Minibone plate surgery* `[p561]`.
* **Both jaws splinted when?** *The maxillary alveolar process is involved* `[p561]`.
* **First step of manual reduction?** *Arch bars* `[p561]`.
* **Molar wire method?** *Two double wires round the first and second molars, twisted, pulled downward* `[p561]`.
* **Catheter ends?** *Four ends brought out; head stabilised; rock maxilla* `[p561]`.
* **Disimpaction forceps pairs?** *Right and left, always used in pairs* `[p561]`.
* **After traction achieves occlusion?** *Replaced by IMF* `[p562]`.
* **Extraoral traction needs?** *Extension bars and side bars* `[p562]`."""
            },
            {
                "title": "Must-Draw Diagram: Methods of Reduction of the Maxilla",
                "content": "Draw in exam: a flowchart from fresh non-impacted fracture (arch bars, manual manipulation, molar wires) to impacted (Rowe's forceps, rubber catheters, Dingman and Harding tray) to delayed 10-14 day fractures (elastic traction then IMF). View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Methods of Reducing Midface Fractures",
                "headers": ["Method", "Used when", "Key feature"],
                "rows": [
                    ["Simple manual", "Fresh, not impacted", "Maxilla held between finger and thumb; arch bars first"],
                    ["Molar double wires", "Fresh", "Twisted wires pulled downward with hemostats"],
                    ["Dingman and Harding (1951)", "Some fibrosis, delayed", "Impression compound in a tray, handle rocks the maxilla"],
                    ["Propescu and Burlibasa (1966)", "Impacted, no instruments", "Rubber catheter through the nostrils, four ends"],
                    ["Rowe and Hayton Williams forceps", "Impacted; split palate", "Paired prongs in the nasal floor and palate; buccal compression"],
                    ["Elastic traction", "Fracture 10-14 days old, partly consolidated", "Intraoral or extraoral; replaced by IMF"],
                    ["Source", "OMS Reference [p561-p562]", ""]
                ]
            }
        ],
        "must_draw": "Draw a flowchart of the reduction options by fracture age and impaction, with Rowe's and Hayton Williams forceps and the catheter method.",
        "viva_questions": [
            "State the principles of treatment of midfacial fractures. (Answer: Reduction and fixation of bones to one another and to the skull, restoring occlusion, buttresses and form, early, by conservative or operative methods. [p561])",
            "How long are immobilization and IMF maintained? (Answer: Skull fixation about 6-8 weeks; IMF 3-4 weeks; no IMF after miniplate osteosynthesis. [p561])",
            "Describe manual reduction. (Answer: In fresh non-impacted fractures after arch bars, with the lower jaw as template: hand manipulation with finger and thumb or twisted double molar wires pulled downward. [p561])",
            "Describe Dingman and Harding's method. (Answer: Dental compound in an impression tray gripped to the maxillary arch and the handle used to rock the maxilla, for fractures with fibrosis from delay. [p561])",
            "Describe the catheter method. (Answer: Propescu and Burlibasa: a rubber catheter from each nostril brought out through the mouth with a hemostat, all four ends grasped, head stabilised, the maxilla rocked into occlusion. [p561])",
            "Describe Rowe's disimpaction forceps. (Answer: Right and left two-pronged forceps used in pairs, one prong in the nasal floor and one on the hard palate. [p561])",
            "What are Hayton Williams forceps for? (Answer: Anterior traction in a split palate: applied to the buccal alveolar process with medial compression until the halves approximate, a screw top preventing crushing; combined with Rowe's forceps. [p561-p562])",
            "When is traction used? (Answer: Partly consolidated fractures or failed manual reduction, mainly fractures 10-14 days old, intraorally or extraorally, then IMF once occlusion is right. [p562])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 2
    {
        "id": "trauma_ch32_conservative_open_treatment_midface",
        "title": "Conservative and Open Treatment of Midface Fractures: Fixation by LeFort Type, Incisions and Manson's Energy Table",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "10 min read",
        "key_points": [
            "Conservative treatment when surgery is not possible (poor general condition) or with extensive comminution and tissue loss; also supplementary to surgery (OMS Reference, p562).",
            "Supervised spontaneous healing: slight mobility with undisturbed occlusion; avoid chewing 2-3 weeks, liquid or semisolid diet (p562).",
            "Monomaxillary fixation: arch bar or palatal acrylic plate; maintained 6 weeks; IMF 3-4 weeks (p562).",
            "LeFort I: zygomatic arch suspension (plus piriform aperture if needed); LeFort II: zygomatic arch or frontal bone suspension, intraosseous wiring at infraorbital margins; LeFort III: intraosseous wiring at the zygomaticofrontal sutures and bilateral frontomalar suspension (p562-p563).",
            "Open reduction: endotracheal anesthesia with nasal intubation; intraoral vestibular incision first molar to first molar; osteotome in old fractures; temporary IMF; intraosseous wiring or minibone plates (p563).",
            "Bicoronal incision for extensive high-level fractures; nine incisions listed (p563).",
            "Manson's table (maxillary fractures): low energy 9%, medium 85%, high 6% (p563)."
        ],
        "clinical_pearl": "Choose the suspension point by fracture level: arch for LeFort I, arch or frontal bone for LeFort II, frontomalar and zygomaticofrontal wiring for LeFort III, and add intraosseous wiring at the infraorbital margin when a step deformity exists.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the conservative and open management of LeFort I, II and III fractures.",
                     "Discuss the techniques of internal skeletal wire suspension for midface fractures."],
                    ["Indications of conservative treatment of midface fractures.",
                     "Monomaxillary fixation.",
                     "Internal skeletal wire suspension.",
                     "Open reduction of a LeFort I fracture: technique.",
                     "Incisions for exposure of the midface skeleton.",
                     "Manson's classification of maxillary fractures by energy."],
                    ["When is supervised spontaneous healing adequate?",
                     "For how long is monomaxillary fixation maintained?",
                     "Which incision gives access in extensive high-level midface fractures?",
                     "Name five incisions for the midface skeleton.",
                     "What anesthesia and intubation are used for open reduction?"])
            },
            {
                "title": "2. Conservative Treatment",
                "content": """> "Reduction and fixation of the fractured midface is indicated in cases, where surgery is not possible on account of poor general condition of the patient or where there is extensive comminution with tissue loss, making internal skeletal fixation impossible. It may be used also as a supplementary measure with the surgical treatment of midfacial fracture." (`OMS Reference` [p562])

| Method | Detail `[p562]` |
|---|---|
| **Supervised spontaneous healing** | Fixation dispensed with when mobility is **only slight** and **occlusion is not disturbed**; healing supervised; **avoid chewing for the first 2-3 weeks**, **liquid or semisolid diet** |
| **Monomaxillary fixation** | When the **tooth bearing section of the maxilla is not fractured** and serves as the fixation point; **arch bar or palatal acrylic plates**; for **unilateral maxillary fractures** or **higher fractures without occlusal discrepancies**; maintained **6 weeks** |
| **IMF** | Maintained **3-4 weeks**; then IMF wires and lower arch bars are removed |
| **Internal skeletal wire suspension** | In addition to IMF, extra support; **craniomaxillary or craniomandibular suspension** from a **stable point above the fracture line**, chosen by the **level of the fracture line**; a minor surgical procedure |

**Steps of suspension** `[p562]`: application of arch bars; **closed reduction with occlusion checked**; **fixation of the midface to the base of the skull by suspension wires**; **fixation by tightening the suspensory wires and IMF**. For **edentulous patients**, available prosthesis or **Gunning splint**."""
            },
            {
                "title": "3. Fixation According to the LeFort Level",
                "content": """(`OMS Reference` [p562-p563])

| Fracture | Fixation |
|---|---|
| **LeFort I** | IMF fixation by **zygomatic arch suspension**; if necessary additional suspension at the **piriform aperture** |
| **LeFort II** | **Zygomatic arch suspension or frontal bone suspension**; **intraosseous wiring at the infraorbital margins** may be done |
| **LeFort III** | **Intraosseous wiring at the zygomaticofrontal sutures and bilateral frontomalar suspension** after arch bars; intraosseous wiring at the **infraorbital margin if step deformity exists** (Figs 32.2A to C) |"""
            },
            {
                "title": "4. Open Reduction",
                "content": """(`OMS Reference` [p563])

1. **Endotracheal anesthesia with nasal intubation**.
2. **Intraoral vestibular incision from the first molar to the first molar region** on either side.
3. **Mucoperiosteal flap** reflected to expose the fracture line.
4. In **old fractures**, an **osteotome** is inserted to mobilise the fragment.
5. **Disimpaction forceps** used; the fragment is brought into normal occlusion by manipulation.
6. **Temporary IMF**.
7. Fracture fragments are fixed **under direct vision** by **intraosseous wiring or minibone plates with screws** (Figs 32.3 to 32.6).

For **extensive high-level fractures** of the midface a **bicoronal incision** can be taken.

**Various incisions for exposure of the midface skeleton (Fig. 32.7)** `[p563]`: 1 supraorbital eyebrow; 2 subciliary; 3 median lower eyelid; 4 infraorbital; 5 transconjunctival; 6 zygomatic arch; 7 transverse nasal; 8 vertical nasal; 9 medial orbital."""
            },
            {
                "title": "5. Manson's Categories of Maxillary Fractures by Impact Energy (Table 32.1)",
                "content": """Manson et al. (1990) described maxillary fractures in relation to impact energy and suggested treatment for each category `[p563]`. (The table's row labels are not printed; entries are given by column as listed.)

| Category | Low energy | Medium energy | High energy |
|---|---|---|---|
| Frequency | **9%** | **85%** | **6%** |
| Description | Simple "buckle" in the posterior or medial aspect of the maxillary sinus | Anterior and posterior wall and pterygoid plate fracture, often LeFort I and II fracture patterns; direct impact influences the associated fracture | Comminution and extreme displacement; associated components severely fractured; most unstable and a challenge to repair |
| Pterygoid plates and anterior walls | Uninvolved; malocclusion | | |
| Movement | No maxillary movement | | |
| Treatment | **IMF and elastics** | **ORIF** | |

Abbreviations: IMF, intermaxillary fixation; ORIF, open reduction and internal fixation `[p563]`. (Compare the zygomatic energy figures of the same author in Chapter 31, `OMS Reference` [p553-p554].)"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Conservative treatment indicated?** Poor general condition, extensive comminution with tissue loss, or as an adjunct to surgery `[p562]`.
* **Spontaneous healing advice?** No chewing for 2-3 weeks; liquid or semisolid diet `[p562]`.
* **Monomaxillary fixation?** Arch bar or palatal acrylic plate for 6 weeks `[p562]`.
* **IMF?** 3-4 weeks `[p562]`.
* **Edentulous patient?** Prosthesis or Gunning splint `[p562]`.
* **LeFort I fixation?** Zygomatic arch suspension (plus piriform aperture) `[p562]`.
* **LeFort III fixation?** ZF intraosseous wiring and bilateral frontomalar suspension `[p562]`.
* **Open reduction incision?** Vestibular, first molar to first molar `[p563]`.
* **Old fracture?** Osteotome to mobilise `[p563]`.
* **Extensive high-level?** Bicoronal incision `[p563]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Suspension site depends on?** *Level of the fracture line* `[p562]`.
* **LeFort II suspension?** *Zygomatic arch or frontal bone; infraorbital intraosseous wiring* `[p562]`.
* **Step deformity?** *Intraosseous wiring at the infraorbital margin* `[p563]`.
* **Anesthesia?** *Endotracheal with nasal intubation* `[p563]`.
* **Fixation under direct vision?** *Intraosseous wiring or minibone plates* `[p563]`.
* **Low energy?** *9%, buckle, IMF and elastics* `[p563]`.
* **Medium energy?** *85%, ORIF* `[p563]`.
* **High energy?** *6%, comminution, most unstable* `[p563]`.
* **Number of listed incisions?** *Nine* `[p563]`."""
            },
            {
                "title": "Must-Draw Diagram: Fixation by LeFort Level and Open Reduction Incisions",
                "content": "Draw in exam: three midface outlines with the suspension points for LeFort I (zygomatic arch, piriform aperture), II (arch or frontal bone, infraorbital wiring) and III (zygomaticofrontal wiring, frontomalar suspension), plus the nine facial incisions. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Conservative Methods",
                "headers": ["Method", "Indication", "Duration"],
                "rows": [
                    ["Supervised healing", "Slight mobility, undisturbed occlusion", "No chewing 2-3 weeks"],
                    ["Monomaxillary fixation", "Unilateral or higher fractures, tooth-bearing segment intact", "6 weeks"],
                    ["IMF", "Occlusal control", "3-4 weeks"],
                    ["Wire suspension", "Added support above the fracture line", "Skull fixation about 6-8 weeks"],
                    ["Source", "OMS Reference [p561-p562]", ""]
                ]
            }
        ],
        "must_draw": "Draw the suspension points for LeFort I, II and III and the nine incisions for exposing the midface skeleton.",
        "viva_questions": [
            "When is conservative treatment indicated? (Answer: Poor general condition, extensive comminution with tissue loss making internal fixation impossible, or as a supplement to surgery. [p562])",
            "Describe supervised spontaneous healing. (Answer: With slight mobility and undisturbed occlusion fixation is dispensed with; avoid chewing for 2-3 weeks on a liquid or semisolid diet. [p562])",
            "What is monomaxillary fixation? (Answer: Using the intact tooth-bearing maxilla as the fixation point with an arch bar or palatal acrylic plate for unilateral fractures or higher fractures without occlusal discrepancy, for 6 weeks. [p562])",
            "Describe internal skeletal wire suspension. (Answer: Craniomaxillary or craniomandibular suspension from a stable point above the fracture, after arch bars and closed reduction with occlusion checked, then tightening of the wires and IMF; minor surgery. [p562])",
            "How is an edentulous patient managed? (Answer: With the available prosthesis or a Gunning splint. [p562])",
            "Give the fixation for LeFort I, II and III. (Answer: I: zygomatic arch suspension, piriform aperture if needed. II: arch or frontal bone suspension with infraorbital intraosseous wiring. III: zygomaticofrontal intraosseous wiring and bilateral frontomalar suspension, plus infraorbital wiring for step deformity. [p562-p563])",
            "Describe open reduction of the midface. (Answer: Nasal endotracheal anesthesia, vestibular incision first molar to first molar, mucoperiosteal flap, osteotome in old fractures, disimpaction forceps, temporary IMF, intraosseous wires or minibone plates under direct vision; bicoronal incision for extensive high-level fractures. [p563])",
            "List the incisions for the midface skeleton. (Answer: Supraorbital eyebrow, subciliary, median lower eyelid, infraorbital, transconjunctival, zygomatic arch, transverse nasal, vertical nasal, medial orbital. [p563])",
            "State Manson's energy categories of maxillary fractures. (Answer: Low 9% buckle fracture treated by IMF and elastics; medium 85% with posterior wall and pterygoid fracture, often LeFort I and II, treated by ORIF; high 6% comminuted, extreme displacement, most unstable. [p563])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 3
    {
        "id": "trauma_ch32_blowout_orbital_floor_fracture",
        "title": "Fracture of the Floor of the Orbit (Blow-out Fracture): Mechanism, Diagnosis and Treatment",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "5 min read",
        "key_points": [
            "True blow-out fracture: direct trauma to the orbit by an object larger than the globe (cricket ball); hydraulic pressure rise in the orbit plus forces on the bone (OMS Reference, p564).",
            "The orbital floor gives way into the maxillary sinus; orbital fat and sometimes inferior rectus and inferior oblique prolapse like a hernia; the infraorbital rim remains intact (p564).",
            "May go unnoticed because of edema, hematoma and the intact rim; enophthalmos, restricted extraocular movement, diplopia (p564).",
            "Diagnosis: forced duction test; hanging drop appearance on the PA Waters view; CT (p564).",
            "Treatment: surgical exploration and reconstruction of the floor with silastic sheet or bone graft; otherwise balloon support or ribbon gauze packing in the sinus (p564)."
        ],
        "clinical_pearl": "A blow-out fracture hides behind periorbital edema and a clinically intact infraorbital rim: confirm with the forced duction test and a hanging drop shadow on the Waters view or CT, and reconstruct the floor with silastic or bone graft.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the mechanism, clinical features, diagnosis and treatment of a blow-out fracture of the orbit.",
                     "Discuss the management of an orbital floor fracture with diplopia."],
                    ["Blow-out fracture: hydraulic theory.",
                     "Hanging drop sign.",
                     "Reconstruction of the orbital floor.",
                     "Forced duction test in blow-out fractures."],
                    ["Define a true blow-out fracture.",
                     "Which muscles may prolapse into the sinus?",
                     "Which radiograph shows the hanging drop?",
                     "Is the infraorbital rim broken in a blow-out fracture?",
                     "What materials reconstruct the floor?"])
            },
            {
                "title": "2. Blow-out Fracture",
                "content": """> "True blow-out fracture occurs as a result of direct trauma to the orbit with an object larger than the globe size (cricket ball injury) (Fig. 32.8)." (`OMS Reference` [p564])

**Mechanism** `[p564]`: primarily an **increase in hydraulic pressure within the orbit** from compression of the orbital contents; in addition, **forces acting on the bone** play a part. The fractured **orbital floor gives way into the maxillary sinus**; **orbital fatty tissue and sometimes muscles (inferior rectus and inferior oblique) prolapse into the sinus like a hernia**.

**Features** `[p564]`: the **infraorbital rim remains intact**. The fracture may go unnoticed because of **orbital and periorbital edema, hematoma and the clinically intact infraorbital ridge**. **Enophthalmos with restriction of extraocular movements** and at times **diplopia** may be present.

**Diagnosis** `[p564]`: confirmed by the **forced duction test**, by the **hanging drop appearance in the PA view, Water's position radiograph** (Figs 32.9 and 32.10; trapdoor deformity and hanging drop in the maxillary sinus on CT) or by **CT scan**.

**Treatment** `[p564]`: **surgical exploration of the orbital floor and reconstruction by silastic sheet or bone graft**, whenever necessary. Otherwise **balloon support or ribbon gauze packing** in the maxillary sinus."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **True blow-out cause?** Direct trauma by an object larger than the globe (cricket ball) `[p564]`.
* **Mechanism?** Raised hydraulic pressure in the orbit plus bone forces `[p564]`.
* **What prolapses?** Orbital fat, sometimes inferior rectus and inferior oblique `[p564]`.
* **Infraorbital rim?** Intact `[p564]`.
* **Why missed?** Edema, hematoma, intact rim `[p564]`.
* **Confirm by?** Forced duction test; hanging drop on Waters view; CT `[p564]`.
* **Treatment?** Explore and reconstruct with silastic sheet or bone graft; balloon or gauze pack alternative `[p564]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Hernia into?** *Maxillary sinus* `[p564]`.
* **Signs?** *Enophthalmos, restricted eye movement, diplopia* `[p564]`.
* **Radiograph?** *PA view, Waters position* `[p564]`.
* **Sinus support?** *Balloon or ribbon gauze* `[p564]`."""
            },
            {
                "title": "Must-Draw Diagram: Blow-out Fracture",
                "content": "Draw in exam: a coronal section of the orbit with the object larger than the globe, the fractured floor, orbital fat and inferior rectus prolapsing into the maxillary sinus (hanging drop) and the intact infraorbital rim. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Blow-out Fracture: Features and Management",
                "headers": ["Aspect", "Detail"],
                "rows": [
                    ["Cause", "Object larger than the globe (cricket ball)"],
                    ["Mechanism", "Hydraulic pressure rise and bone forces; floor gives way"],
                    ["Prolapse", "Orbital fat, inferior rectus, inferior oblique"],
                    ["Rim", "Infraorbital rim intact"],
                    ["Diagnosis", "Forced duction; hanging drop on Waters view; CT"],
                    ["Treatment", "Exploration and silastic or bone graft; balloon or gauze pack"],
                    ["Source", "OMS Reference [p564]"]
                ]
            }
        ],
        "must_draw": "Draw a coronal orbit with a blow-out fracture, prolapse into the maxillary sinus and the hanging drop sign.",
        "viva_questions": [
            "Define a true blow-out fracture. (Answer: Fracture of the orbital floor from direct trauma to the orbit by an object larger than the globe, such as a cricket ball. [p564])",
            "What is the mechanism? (Answer: Raised hydraulic pressure in the orbit from compression of its contents plus forces on the bone, so the floor gives way into the maxillary sinus. [p564])",
            "What prolapses into the sinus? (Answer: Orbital fat and sometimes the inferior rectus and inferior oblique, like a hernia. [p564])",
            "Why may it be missed? (Answer: Orbital and periorbital edema, hematoma and a clinically intact infraorbital rim. [p564])",
            "What are the clinical features? (Answer: Enophthalmos, restriction of extraocular movements, sometimes diplopia. [p564])",
            "How is it diagnosed? (Answer: Forced duction test, hanging drop on the PA Waters view, CT scan. [p564])",
            "How is it treated? (Answer: Surgical exploration and floor reconstruction with silastic sheet or bone graft; alternatively balloon support or ribbon gauze packing in the sinus. [p564])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 4
    {
        "id": "trauma_ch32_zygomatic_fracture_treatment_approaches",
        "title": "Treatment of Zygomatic Complex Fractures: Approaches (Gillies, Keen), Fixation Sites, Orbital Floor and Rim, Coronoid and Malunion",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "14 min read",
        "key_points": [
            "Early operation is advisable unless ophthalmic or cranial complications exist; with gross periorbital edema postpone 3-5 days but not more than 2 weeks (OMS Reference, p564).",
            "Stable fractures: simple elevation sufficient; unstable fractures need open reduction with transosseous wiring or plating (p564).",
            "Approaches: temporal fossa (Gilles et al. 1927), buccal sulcus (Keen 1909), lateral coronoid (Quinn 1977), percussion hook or Carroll-Girard screw, intranasal transantral, towel clip (Todd and Carter 2005), endoscopic (2008), modified Gillies (Swanson 2012), coronal (p565-p567).",
            "Gillies: 2-2.5 cm incision at 45 degrees to the zygomatic arch in the temporal region; Bristow's elevator between temporal fascia and muscle; snap sound on reduction (p567-p568).",
            "Keen: intraoral vestibular incision in the first and second molar region behind the zygomatic buttress; Monks' curved elevator (p568).",
            "Zygomaticofrontal separation: extraoral incision 1 cm above the outer canthus; holes 0.5 cm from the fracture ends; 26-gauge double wire or two-hole miniplate (p570-p571).",
            "Malunion: cosmetic, neurological (observe 6-12 months), antral, masticatory, ophthalmic (p572-p573)."
        ],
        "clinical_pearl": "For a depressed zygoma without gross frontozygomatic separation the Gillies temporal approach (elevator between temporal fascia and muscle, with a gauze pad protecting the skull) usually suffices; a snap on reduction and a 5-7 day period of no pressure on the cheek complete the treatment.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the treatment of fractures of the zygomatic complex: timing, approaches and fixation.",
                     "Describe the Gillies temporal approach and Keen's intraoral approach for reduction of the zygomatic complex."],
                    ["Gillies temporal approach.",
                     "Keen's approach.",
                     "Fixation of the zygomaticofrontal suture.",
                     "Treatment of the comminuted orbital floor and the displaced orbital rim.",
                     "Malunion of the zygomaticomaxillary complex."],
                    ["Name the approaches for reduction of a zygomatic fracture.",
                     "Which plane is used in the Gillies approach?",
                     "When is operation postponed?",
                     "Which instrument is passed in Gillies' approach?",
                     "What is done for a coronoid process detached after zygomatic reduction?"])
            },
            {
                "title": "2. Timing and Stable versus Unstable Fractures",
                "content": """(`OMS Reference` [p564])

- In the majority of cases **early operation is advisable**, provided there are **no ophthalmic or cranial complications**. With **gross periorbital edema and ecchymosis**, operation can be **postponed 3-5 days**, but **not more than 2 weeks**.
- **Stable fractures**: **simple elevation** is sufficient because of high stability from the **integrity of the temporal fascia and interdigitation of the fracture lines**; **no additional fixation** is required after reduction. **Type 1**: no treatment; **Type 2**: unless vertically displaced; **Types 3 and 4(a)**: open reduction may be required and transosseous wiring is advisable.
- **Unstable fractures** need **open reduction and transosseous wiring or bone plating**: **Type 4(b)**; **Types 5, 6, 7, 8**. (Types refer to Rowe and Killey, Chapter 31, `OMS Reference` [p552].)"""
            },
            {
                "title": "3. Operative Approaches",
                "content": """**Reduction of the zygomatic fracture by** `[p565-p567]`:

1. **Temporal fossa approach (Gilles et al., 1927)**.
2. **Buccal sulcus approach (Keen, 1909)**.
3. **Lateral coronoid approach (Quinn, 1977)**.
4. **Percutaneous approach**: a **hook** or **Carroll-Girard bone screw** (Crow 1952; Ginestat and Dautrey 1960; Poswillo 1976).
5. **Intranasal transantral approach**.
6. **Towel clip reduction (Todd and Carter, 2005)**.
7. **Endoscopic management (Harold Hopkins, 2008)**.
8. **Modified Gilles approach (Swanson, 2012)** with bicoronal exposure.
9. **Coronal/bicoronal approach**.

The approach of **Gillies, Kilner and Stone (1927)** is popular for reduction of zygoma fractures `[p567]`."""
            },
            {
                "title": "4. Gillies Temporal Approach",
                "content": """(`OMS Reference` [p567-p568])

- The **temporal fascia** attaches to the zygomatic arch; the **temporal muscle** passes downward medial to the fascia to the **coronoid process**; between them is a **natural space** into which an instrument can be inserted to **elevate the displaced zygoma or arch**.

**Technique:**

1. **Shave the hair** from the temporal scalp; **plug the external auditory meatus with cotton** to keep out fluid or blood.
2. **Incision 2-2.5 cm long, inclined forward at 45 degrees to the zygomatic arch**, well in the temporal region; **avoid the superficial temporal vessels**.
3. Expose the **temporal fascia (white glistening)**; incise it; the fibres of the **temporalis muscle** appear.
4. Pass a **long Bristow's periosteal elevator below the fascia and above the muscle**, downward and forward; adjust its tip **medial to the displaced fragment**.
5. Place a **thick gauze pad on the lateral aspect of the skull** to protect it from the elevator's pressure (do not press on the lateral skull surface, to avoid a depressed skull fracture).
6. The operator grasps the elevator handle with **both hands** and the assistant stabilises the head; the tip is manipulated **upward, forward and outward**; a **snap sound** signals completion.
7. Withdraw the elevator and **close in layers**.
8. **No pressure on the area for at least 5-7 days** until the bone consolidates; the patient **sleeps supine or not on the operated side** (Figs 32.14A to G).

Many operators have modified elevators; the tip direction can be changed with the fracture type, and the operator keeps **palpating the external contour** while the tip rests on the medial surface of the zygomatic bone `[p568]`."""
            },
            {
                "title": "5. Intraoral and Other Methods",
                "content": """**Keen's approach (1909)** `[p568]`: **intraoral buccal vestibular incision in the first and second molar region behind the zygomatic buttress**; a **pointed curved elevator (Monks' pattern)** is passed **supraperiosteally up beneath the zygomatic bone**; the depressed bone is elevated with an **upward, forward and outward** movement (Figs 32.15, 32.16).

**Alternatives** `[p568-p570]`: **intranasal elevation via intranasal antrostomy** or **oroantral elevation** by opening at the **inferior meatus** with a **curved urethral sound**, applying firm upward and downward pressure; **direct extraoral elevation** by inserting a **sharp curved hook directly through the skin** below and above the prominence of the zygomatic bone (Figs 32.17, 32.18); **towel clip** reduction (Fig. 32.18).

**Temporary support after reduction**: **antral pack or inflatable balloon** `[p570]`.

**Approaches to the infraorbital rim for direct plate fixation** `[p570]`: 1 existing skin laceration; 2 infraorbital rim incision; 3 subtarsal incision; 4 subciliary or blepharoplasty incision; 5 transconjunctival incision. **Lateral orbital rim**: **eyebrow incision or upper lid incision**. **Complex associated panfacial fractures**: **coronal or bicoronal exposure**."""
            },
            {
                "title": "6. Fixation of Specific Types",
                "content": """**Gross separation of the zygomaticofrontal suture [Types 4(a), 4(b), 5(a), (b) and (c)]** `[p570-p571]`: **extraoral incision in the wrinkles 1 cm above the outer canthus**, or along the outer aspect of the eyebrow; **holes drilled approximately 0.5 cm away from the fracture ends** of the frontal and zygomatic bones; a **periosteal elevator on the medial aspect protects the eye**; a **26 gauge double wire** is passed through both holes and twisted after approximating the fragments; **2-hole miniplates** can replace wire; close in layers (Figs 32.20, 32.21).

**Comminution of the orbital floor [Type 6(a)]** `[p571]`: **antral pack or balloon catheter** (described earlier) (Figs 32.22A to G).

**Comminution and displacement of the orbital rim (Type 7)** `[p571]`: **direct figure of eight intraosseous wiring** through an **extraoral infraorbital incision**, or a **semilunar orbital bone plate** (Figs 32.23A to E).

**Associated coronoid fractures** `[p572]`: **no separate treatment**; but if the coronoid process is **completely detached and limits mouth opening after reduction**, it is **excised through an intraoral incision**."""
            },
            {
                "title": "7. Malunion of the Zygomaticomaxillary Complex",
                "content": """Signs and symptoms are **cosmetic, neurological, antral, masticatory, ophthalmic** `[p572]`.

| Problem | Detail and management (`OMS Reference` [p572-p573]) |
|---|---|
| **Cosmetic** | Loss of contour or prominence of the cheek; **surgical refracturing** or **camouflage by onlay bone grafting or alloplastic material such as hydroxylapatite blocks** |
| **Neurological** | **Paresthesia, dysesthesia or anesthesia**; observe infraorbital nerve recovery for **6-12 months**, otherwise **surgical exploration** |
| **Antral** | **Persistent sinusitis** from loose necrotic bone or a foreign body: removal by **Caldwell-Luc operation** |
| **Masticatory** | Depressed zygomatic arch **impinging on the coronoid process**, limiting movement and opening; in extensive fractures expose the arch by **coronal incision, refracture and stabilise by direct fixation**; **osteotomy and bone grafting** if required |
| **Ophthalmic** | Change of ocular level, diplopia, enophthalmos, oculorotatory restriction: **residual deformities difficult to correct secondarily**; exploration and surgical correction may be attempted |"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Timing?** Early; postpone 3-5 days for gross edema, not over 2 weeks `[p564]`.
* **Stable fracture treatment?** Simple elevation, no fixation `[p564]`.
* **Unstable?** Open reduction with transosseous wiring or plates `[p564]`.
* **Gillies plane?** Between temporal fascia and temporalis muscle, using a Bristow's elevator `[p567-p568]`.
* **Gillies incision?** 2-2.5 cm at 45 degrees to the arch, avoiding superficial temporal vessels `[p567-p568]`.
* **Sign of reduction?** A snap `[p568]`.
* **After Gillies?** No pressure 5-7 days; do not sleep on the operated side `[p568]`.
* **Keen's approach?** Intraoral vestibular incision behind the buttress, Monks' elevator `[p568]`.
* **ZF wiring?** 26-gauge double wire or two-hole miniplate; holes 0.5 cm from the ends `[p571]`.
* **Orbital rim type 7?** Figure-of-eight wire or semilunar plate `[p571]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Gillies year?** *1927 (Gillies, Kilner and Stone)* `[p565, p567]`.
* **Keen year?** *1909* `[p565]`.
* **Quinn?** *1977, lateral coronoid approach* `[p565]`.
* **Percutaneous?** *Hook or Carroll-Girard screw* `[p567]`.
* **Towel clip?** *Todd and Carter, 2005* `[p567]`.
* **Endoscopic?** *Harold Hopkins, 2008* `[p567]`.
* **Swanson?** *2012 modified Gillies with bicoronal exposure* `[p567]`.
* **Ear protection?** *Cotton plug in the external auditory meatus* `[p567]`.
* **Skull protection?** *Thick gauze pad* `[p568]`.
* **Temporary support?** *Antral pack or balloon* `[p570]`.
* **ZF incision?** *1 cm above the outer canthus in the wrinkles* `[p570]`.
* **Neurological malunion?** *Observe 6-12 months* `[p573]`.
* **Sinusitis in malunion?** *Caldwell-Luc* `[p573]`."""
            },
            {
                "title": "Must-Draw Diagram: Gillies Temporal Approach",
                "content": "Draw in exam: a coronal section of the temple showing the zygomatic arch, temporal fascia, temporalis muscle and the plane between them with a Bristow's elevator under the displaced zygoma, the 45 degree incision and the protecting gauze pad. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Gillies versus Keen Approach",
                "headers": ["Feature", "Gillies (1927)", "Keen (1909)"],
                "rows": [
                    ["Route", "Extraoral temporal incision", "Intraoral buccal vestibular incision behind the zygomatic buttress"],
                    ["Incision", "2-2.5 cm at 45 degrees to the arch", "First and second molar region"],
                    ["Plane and instrument", "Between temporal fascia and muscle; Bristow's elevator", "Supraperiosteal; Monks' pointed curved elevator"],
                    ["Movement", "Upward, forward and outward; snap on reduction", "Upward, forward and outward"],
                    ["Aftercare", "No pressure 5-7 days; not on the operated side", "Temporary antral pack or balloon support"],
                    ["Source", "OMS Reference [p567-p568]", "OMS Reference [p568, p570]"]
                ]
            }
        ],
        "must_draw": "Draw the Gillies plane between the temporal fascia and the temporalis muscle with the elevator under the zygoma, and the Keen intraoral route.",
        "viva_questions": [
            "What is the timing of zygomatic fracture treatment? (Answer: Early unless ophthalmic or cranial complications exist; with gross edema postpone 3-5 days but not beyond 2 weeks. [p564])",
            "How do stable and unstable fractures differ in treatment? (Answer: Stable: simple elevation without fixation (types 1, 2, 3, 4a as listed); unstable (4b, 5, 6, 7, 8): open reduction with transosseous wiring or plating. [p564])",
            "List the approaches to reduce a zygomatic fracture. (Answer: Temporal fossa (Gilles), buccal sulcus (Keen), lateral coronoid (Quinn), percutaneous hook or Carroll-Girard screw, intranasal transantral, towel clip, endoscopic, modified Gillies, coronal or bicoronal. [p565-p567])",
            "Describe the Gillies approach. (Answer: Shave the temporal area, plug the ear, a 2-2.5 cm incision at 45 degrees to the arch, expose the temporal fascia, pass a Bristow's elevator between fascia and muscle medial to the fragment, protect the skull with a gauze pad, lift upward, forward and outward until a snap, close in layers. [p567-p568])",
            "What precautions follow Gillies? (Answer: No pressure on the area for 5-7 days; sleep supine or not on the operated side. [p568])",
            "Describe Keen's approach. (Answer: Intraoral vestibular incision in the first and second molar region behind the zygomatic buttress, a Monks' curved elevator passed supraperiosteally under the zygoma, elevated upward, forward and outward. [p568])",
            "What other elevation methods exist? (Answer: Intranasal antrostomy or oroantral elevation at the inferior meatus with a curved urethral sound; extraoral sharp hook through the skin; towel clip. [p568-p571])",
            "How is the reduction supported? (Answer: Antral pack or an inflatable balloon. [p570])",
            "Which approaches expose the infraorbital rim? (Answer: Existing laceration, infraorbital rim, subtarsal, subciliary or blepharoplasty, and transconjunctival incisions; the lateral rim by eyebrow or upper lid incision. [p570])",
            "How is a zygomaticofrontal separation fixed? (Answer: Extraoral incision 1 cm above the outer canthus, holes 0.5 cm from the fracture ends, elevator protecting the eye, a 26 gauge double wire twisted or a two-hole miniplate, layered closure. [p570-p571])",
            "How are orbital floor comminution and orbital rim displacement treated? (Answer: Floor: antral pack or balloon catheter; rim: direct figure-of-eight wiring through an infraorbital incision or a semilunar orbital plate. [p571])",
            "What is done for a detached coronoid process? (Answer: No separate treatment unless completely detached and limiting opening after reduction, then excision intraorally. [p572])",
            "List the problems of malunion and their treatment. (Answer: Cosmetic (refracture or onlay grafting), neurological (observe 6-12 months then explore), antral (Caldwell-Luc), masticatory (coronal exposure, refracture, direct fixation), ophthalmic (difficult secondary correction). [p572-p573])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 5
    {
        "id": "trauma_ch32_nasal_bone_fractures_treatment",
        "title": "Fractures of the Nasal Bones: Types, Diagnosis, Closed Reduction (Walsham's and Asche's Forceps), Packing and Splints",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "11 min read",
        "key_points": [
            "Incidence is high because of the prominent position of the nose; usually direct injury; repair within 7-10 days; children treated conservatively with closed reduction (OMS Reference, p574, p576).",
            "Anterior (smash) injuries: nasal bones, frontal process of the maxilla, lacrimal bones, septum; telecanthus; lateral injuries: 'open book' fracture (p574-p575).",
            "Diagnosis: history, bleeding, pain, swelling, obstruction, loss of smell, depressed bridge; X-rays: lateral nasal bones, 15 or 30 degree occipitomental, small dental film; CT for higher fractures (p576).",
            "Closed reduction under local anesthesia with or without sedation or GA, never intravenous sedation alone (laryngeal spasm risk) (p576).",
            "Instruments: Walsham's forceps (nasal bones), Asche's septal forceps, Howarth's periosteal elevator (p576).",
            "Internal pack: half inch ribbon gauze with antibiotic ointment, both nostrils, removed after 3-4 days; external splint 5-7 days (p576-p577).",
            "In associated maxillofacial injuries, treat the nose after stabilising other fractures with miniplates so IMF is not required (p577)."
        ],
        "clinical_pearl": "Never reduce a nasal fracture under intravenous sedation alone: bleeding trickling near the glottis can provoke dangerous laryngeal spasm; use local anesthesia with a posterior nasal pack (with a retrieval suture) or general anesthesia, and reduce bone first, then the septum.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the clinical features, diagnosis and management of fractures of the nasal bones.",
                     "Describe the technique of closed reduction of a nasal fracture, with the instruments used."],
                    ["Anterior and lateral injuries of the nose ('open book' fracture).",
                     "Walsham's and Asche's forceps.",
                     "Nasal packing and external splints.",
                     "Radiographs for nasal fractures.",
                     "Nasal fractures in children."],
                    ["Within how many days should nasal fractures be reduced?",
                     "Why is intravenous sedation alone contraindicated?",
                     "Name three external splints.",
                     "For how long is the nasal pack kept?",
                     "What is the open book fracture?"])
            },
            {
                "title": "2. Introduction and Types of Nasal Injury",
                "content": """(`OMS Reference` [p574-p575])

- **Incidence is quite high** because of the **prominent position of the nose**; usually **direct injury**; isolated or combined with other facial fractures. Fractures of the nasal bones and septal cartilage cause **cosmetic deformity and functional disturbance**. Early treatment prevents functional disturbance; if delayed, **malunion requires more extensive surgical repair**. **Children**: generally **conservative, closed reduction**, because of growth potential. Nasal fractures are **often overlooked** in multiple facial injuries. **Nasal symmetry, appearance and an adequate nasal airway** are important (Figs 32.24 to 32.28).

**Anterior injuries** `[p574-p575]`: direct, violent, anterior force may cause **smash fractures of the nasal bones, the frontal process of the maxilla, the lacrimal bones and the septum**. Comminuted fragments may be driven **laterally into the orbit or upward into the ethmoid region**. **Splayed** nasal fractures may be associated with damage to the **nasolacrimal ducts, perpendicular plate of the ethmoid, ethmoid sinuses, cribriform plate and orbital parts of the frontal bone**. **Widening of the intercanthal distance is traumatic telecanthus**; **buckling of the septum** may be seen.

**Lateral injuries** `[p575]`: force from the side may involve **only one nasal bone with medial displacement**, but most commonly in adults a violent side blow fractures **both nasal bones and the septum with lateral shifting of the entire bony framework: the "open book" fracture**. In the most severe injuries the **septum may be fractured or displaced from the maxillary crest, the vomerine groove or the anterior nasal spine**, into the adjacent airway. **Septal fractures occur in the vertical plane**; **telescoping or overlapping** may be seen."""
            },
            {
                "title": "3. Diagnosis of Nasal Fractures",
                "content": """(`OMS Reference` [p576])

- A **good history and careful clinical examination with radiographic evaluation** is mandatory and medicolegally helpful. Ask about **previous nasal deformity, trauma, surgery or breathing difficulty**, and the **nature and direction of the trauma**.
- **Complaints**: **nasal bleeding, pain, swelling, difficulty in nasal breathing**; **sense of smell may be lost or diminished**.
- **Clinical**: **depressed bridge, flattening or deviation of the nasal bone** (Figs 32.25A to D); in fresh fractures **edema, hematoma, lacerations, subconjunctival hemorrhage**; **nasal obstruction** from edema, clots, mucosal swelling, dislocated bone or cartilage; **subcutaneous emphysema** from repeated nose blowing; **circumorbital ecchymosis**; **CSF rhinorrhea** may be present; on palpation **crepitation and tenderness**. **Active bleeding or epistaxis** is dealt with immediately.

**Radiographic evaluation** `[p576]`: **lateral views of the nasal bones**, **15 or 30 degree occipitomental projections**; a **lateral view with a small dental film against the side of the nose** gives excellent detail; **CT scan** for higher level fractures."""
            },
            {
                "title": "4. Management: Closed Reduction",
                "content": """(`OMS Reference` [p576-p577])

- **Closed reduction is the treatment of choice** for most nasal bone and/or septal fractures, **repaired within 7-10 days**.
- Under **local anesthesia with or without sedation, or general anesthesia**; **never under intravenous sedation alone**: reduction provokes bleeding and **blood trickling near the glottis may provoke dangerous laryngeal spasm**.
- With local anesthesia and sedation, **protect the airway** by packing **ribbon or strip gauze soaked in local anesthetic plus vasoconstrictor** in the **posterior nose with a suture attached for retrieval**; then inject local anesthetic with vasoconstrictor intranasally.

**Instruments**: **Asche's and Walsham's forceps** (and a long, flat, narrow instrument such as **Howarth's periosteal elevator**).

**Steps:**

1. **Bony fractures are reduced first**, followed by septal fractures or dislocation from the maxillary groove.
2. **Inferiorly or medially displaced nasal bones** are lifted **upward and laterally** with **Howarth's elevator**.
3. **Laterally displaced nasal bones** are brought into position with **Walsham's forceps or digital pressure**: the **unpadded blade inside the nasal cavity deep to the nasal bones and the other padded blade externally on the skin**; manipulate until adequate mobility; **anterior traction and medial rotation, then lateral rotation** (Fig. 32.26); the operator checks the external contour by palpation.
4. **Asche's septal forceps** are introduced on either side of the septum along the floor of the nose to realign the septal cartilage in the groove of the vomer, iron out deflection of the perpendicular plate of the ethmoid or vomer, and slowly bring it **upward and forward** to elevate the nasal bridge.
5. Remove the previous nasal pack with its suture.
6. **Internal stabilization**: **nasal packing with half inch ribbon gauze saturated with antibiotic ointment**, placed **under direct vision in the superior nasal vault first, then inferiorly**; **both nostrils packed** to support the septum; **pack removed after 3-4 days**.
7. **External dressing**: padding with cotton wool or gauze, stabilised with adhesive tape in a **"butterfly" manner** secured to the forehead and crossing the nasal bridge.
8. **External splints**: **dental impression compound mold, plaster of Paris, metal splints, lead plates, acrylic or prefabricated splints such as the Denver splint** (Figs 32.27, 32.28), usually **left 5-7 days**; they support the nasal bones and prevent hematoma and edema.
9. Nasal fractures with maxillofacial injuries are treated **after stabilising other fractures with the miniplate system**, so **IMF is not required** and the oral airway is available while the nostrils are packed for 3-4 days.
10. **Extensive unstable fractures**: open reduction by an **open sky or bicoronal approach**, with bone grafting and direct fixation `[p577]`."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Why are nasal fractures frequent?** The nose is prominent `[p574]`.
* **Children?** Conservative closed reduction `[p574]`.
* **Open book fracture?** Lateral blow fracturing both nasal bones and septum with lateral shift of the framework `[p575]`.
* **Septal fracture plane?** Vertical `[p575]`.
* **Time to reduce?** Within 7-10 days `[p576]`.
* **Contraindicated anesthesia?** Intravenous sedation alone `[p576]`.
* **Airway protection?** Posterior pack soaked in local anesthetic with vasoconstrictor, suture attached `[p576]`.
* **Instruments?** Walsham's, Asche's, Howarth's elevator `[p576]`.
* **Order of reduction?** Bones first, then septum `[p576]`.
* **Pack and splint duration?** Pack 3-4 days; splint 5-7 days `[p576-p577]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Anterior force fractures?** *Nasal bones, frontal process of the maxilla, lacrimal bones, septum* `[p574]`.
* **Telecanthus?** *Widened intercanthal distance* `[p575]`.
* **Walsham's blades?** *Unpadded inside, padded outside* `[p576]`.
* **Medially or inferiorly displaced bones?** *Howarth's elevator upward and laterally* `[p576]`.
* **Asche's forceps?** *Septal realignment, upward and forward* `[p576]`.
* **Pack material?** *Half inch ribbon gauze with antibiotic ointment, both nostrils* `[p576]`.
* **Dressing?** *Butterfly adhesive tape to the forehead* `[p576]`.
* **Splints?** *Impression compound, plaster of Paris, metal, lead plate, acrylic, Denver* `[p576-p577]`.
* **X-rays?** *Lateral nasal bones, 15 or 30 degree occipitomental, dental film; CT* `[p576]`.
* **Open reduction?** *Open sky or bicoronal approach* `[p577]`."""
            },
            {
                "title": "Must-Draw Diagram: Closed Reduction of the Nasal Fracture",
                "content": "Draw in exam: a frontal view of the nose with Walsham's forceps (padded blade outside, unpadded inside), Howarth's elevator and Asche's septal forceps, plus a flowchart from diagnosis to reduction, packing and splint. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Anterior versus Lateral Nasal Injuries",
                "headers": ["Feature", "Anterior injuries", "Lateral injuries"],
                "rows": [
                    ["Force", "Direct, violent, anterior", "From the side"],
                    ["Bones", "Nasal bones, frontal process of maxilla, lacrimal bones, septum; fragments into orbit or ethmoid", "One nasal bone medially, or both nasal bones and septum with lateral shift ('open book')"],
                    ["Associated", "Nasolacrimal ducts, ethmoid, cribriform plate; telecanthus; septal buckling", "Septum displaced from the maxillary crest, vomerine groove or anterior nasal spine; vertical septal fractures"],
                    ["Source", "OMS Reference [p574-p575]", "OMS Reference [p575]"]
                ]
            },
            {
                "title": "Instruments for Nasal Fracture Reduction",
                "headers": ["Instrument", "Use"],
                "rows": [
                    ["Walsham's forceps", "Laterally displaced nasal bones: unpadded blade in the nose, padded blade on the skin"],
                    ["Howarth's periosteal elevator", "Inferiorly or medially displaced bones lifted upward and laterally"],
                    ["Asche's septal forceps", "Realign the septum in the vomer groove; elevate the nasal bridge"],
                    ["Source", "OMS Reference [p576]"]
                ]
            }
        ],
        "must_draw": "Draw Walsham's forceps blades, Howarth's elevator and Asche's septal forceps with the sequence of reduction, packing and splinting.",
        "viva_questions": [
            "Why is the incidence of nasal fractures high and how are they overlooked? (Answer: The nose is prominent; they are often overlooked in multiple facial injuries. [p574])",
            "Describe anterior nasal injuries. (Answer: Smash fractures of the nasal bones, frontal process of the maxilla, lacrimal bones and septum with fragments driven into the orbit or ethmoid, possible nasolacrimal, ethmoid and cribriform damage, telecanthus and septal buckling. [p574-p575])",
            "What is the open book fracture? (Answer: A side blow fracturing both nasal bones and septum with lateral shift of the entire bony framework. [p575])",
            "How is a nasal fracture diagnosed? (Answer: History of prior deformity and trauma, complaints of bleeding, pain, swelling, obstruction and loss of smell, depressed or deviated bridge, edema, hematoma, emphysema, CSF rhinorrhea, crepitus; lateral nasal, occipitomental and dental film radiographs; CT for higher fractures. [p576])",
            "When should reduction be done and under what anesthesia? (Answer: Within 7-10 days under local with or without sedation or general anesthesia, never intravenous sedation alone because of laryngeal spasm. [p576])",
            "How is the airway protected? (Answer: A posterior nasal ribbon gauze pack soaked in anesthetic and vasoconstrictor with a retrieval suture. [p576])",
            "Describe the reduction. (Answer: Bones first: Howarth's elevator for inferior or medial displacement, Walsham's forceps or digital pressure for lateral displacement with traction and rotation; then Asche's forceps for the septum, upward and forward. [p576])",
            "How is the reduction stabilised? (Answer: Both nostrils packed with half inch ribbon gauze and antibiotic ointment, superior vault first, removed after 3-4 days; butterfly tape dressing and an external splint for 5-7 days. [p576-p577])",
            "List the external splints. (Answer: Dental impression compound mold, plaster of Paris, metal splints, lead plates, acrylic or prefabricated splints such as the Denver splint. [p576-p577])",
            "How are nasal fractures in maxillofacial injury managed? (Answer: After stabilising other fractures with miniplates so IMF is not needed and the oral airway is available; extensive unstable fractures by open sky or bicoronal approach with grafting and direct fixation. [p577])"
        ]
    }
]
