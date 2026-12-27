# -*- coding: utf-8 -*-
"""Chapter 28: Distraction Osteogenesis in Oral and Maxillofacial Surgery (OMS Reference, PDF pages 482-502)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.orthog_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "orthog_ch28_phases",
        "Distraction Osteogenesis: Definition, History and Phases",
        "14 min read",
        [
            "DO lengthens bone by moving osteotomized ends apart so new regenerate forms between them; soft tissues regenerate too (OMS Reference, p482).",
            "Three phases: latency (3-5 days), distraction, consolidation (6-12 weeks) (p482).",
            "Rate usually 1 mm in 24 hours (0.5-1.3 mm), in 2-4 increments (p482).",
            "Too slow: early consolidation; too fast: fibrous union (p482).",
            "Ilizarov is the pioneer; McCarthy (1992) first used it on the human mandible (p482).",
        ],
        "Remember the three L-D-C numbers: wait 3 to 5 days, move 1 mm a day, hold 6 to 12 weeks.",
        (
            ["Define distraction osteogenesis. Describe its phases and biological principles."],
            ["Latency phase.", "Rate and rhythm of distraction.", "History of distraction osteogenesis."],
            ["Define DO.", "What is rhythm?", "What happens if distraction is too fast?"],
        ),
        [
            ("Definition", """(`OMS Reference` [p482])

> **Distraction osteogenesis (DO):** "Distraction osteogenesis (DO) is the technique of bone lengthening in which osteotomized bone is moved apart and there is neo bone regenerate between the two separated bony ends."

- As defined by **Ilizarov**, osteodistraction uses the body's **own repair mechanism** to generate new bone.
- Soft tissues also regenerate (skin, mucosa, muscle, neurovascular tissue), so it is sometimes called **distraction histogenesis**."""),
            ("Phases", """(`OMS Reference` [p482])

After osteotomy and fixation of a suitable distraction device:

| Phase | What happens | Time |
|---|---|---|
| Latency | Repair cells initiate and form callus at the osteotomy | Usually 3 to 5 days; 1 day in infants and young; up to 7 days in older and irradiated patients |
| Distraction | Callus is distracted apart by the device | Until the desired length |
| Consolidation | Callus mineralizes and gains strength | 6 to 12 weeks by length of regenerate |

When the regenerate is strong enough the device is removed and the bone slowly loaded to normal activity."""),
            ("Rate and Rhythm", """(`OMS Reference` [p482])

- **Rhythm:** the frequency of activation of the device.
- Aim for **slow continuous** distraction, usually **1 mm in 24 hours** (rate); may vary **0.5 to 1.3 mm/day** with age and judgement.
- Usually given in **2 to 4 increments of 0.5 to 0.25 mm** each.
- **Too slow:** early consolidation. **Too fast:** fibrous union."""),
            ("History", """(`OMS Reference` [p482-p483])

- Begins with the old repositioning and stabilization of fractures used by **Hippocrates**.
- **1905, Codvilla** (spelling of the source): first case report of femoral extension by distraction forces.
- **Gavric Abramovitech Ilizarov** (spelling of the source), Russian orthopedic surgeon: pioneer; devices, techniques, scientific basis and protocols still used as reference.
- **1973, Snyder:** DO in the maxillofacial complex of dogs.
- **1992, Joseph McCarthy** (New York University): first clinical DO of the human mandible.
- **1997, Polley and Figueroa:** maxillary hypoplasia with a rigid external device."""),
        ],
        [("Phases at a glance", ["Phase", "Duration", "Danger"],
          [["Latency", "3 to 5 days", "Too long lets bone unite early (extra)"], ["Distraction", "1 mm a day", "Fibrous union if fast"], ["Consolidation", "6 to 12 weeks", "Early loading of weak regenerate (extra)"]])],
        "a time line with latency 3 to 5 days, distraction at 1 mm per day and consolidation 6 to 12 weeks above a widening bone gap.",
        [
            ("Define distraction osteogenesis.", "Bone lengthening by moving osteotomized ends apart with new regenerate between them"),
            ("Whose mechanism defines it as using the body's repair?", "Ilizarov"),
            ("Why is it called distraction histogenesis?", "Soft tissues regenerate too"),
            ("Name the three phases.", "Latency, distraction, consolidation"),
            ("Usual latency?", "3 to 5 days"),
            ("Latency in infants?", "Sometimes 1 day"),
            ("Latency after radiotherapy?", "Up to 7 days"),
            ("Usual rate?", "1 mm in 24 hours"),
            ("Range of rate?", "0.5 to 1.3 mm per day"),
            ("What is rhythm?", "Frequency of activation"),
            ("Result of too slow distraction?", "Early consolidation"),
            ("Result of too fast distraction?", "Fibrous union"),
            ("Duration of consolidation?", "6 to 12 weeks"),
            ("Who first did mandibular DO in humans?", "McCarthy, 1992"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "orthog_ch28_types",
        "Types of Distraction: Monofocal, Bifocal, Trifocal and Transport Disk",
        "11 min read",
        [
            "Monofocal: one gap between two ends, for lengthening such as mandibular hypoplasia (OMS Reference, p483).",
            "Bifocal: one transport disk moved across a continuity defect (p483).",
            "Trifocal: two transport disks from both sides meeting in the centre, for midline defects (p483).",
            "TDDO reconstructs mandibular, maxillary and zygomatic defects and narrows alveolar clefts (p500).",
        ],
        "Count the transport disks: none for lengthening, one for bifocal, two for trifocal.",
        (
            ["Classify distraction osteogenesis and describe transport disk distraction."],
            ["Bifocal and trifocal distraction.", "Transport disk distraction osteogenesis."],
            ["What is a transport disk?", "Which type lengthens a hypoplastic mandible?", "Use of TDDO in cleft?"],
        ),
        [
            ("Monofocal, Bifocal, Trifocal", """(`OMS Reference` [p483])

| Type | Description | Use |
|---|---|---|
| Monofocal | After osteotomy a distraction gap is made between two bone ends | Conventional lengthening, for example severe mandibular hypoplasia lengthened sagittally |
| Bifocal | A continuity defect is filled by moving a piece of bone (**transport disk**) from one end | Mandibular reconstruction after tumour ablation |
| Trifocal | Two transport disks moved from both sides until they meet in the centre | Midline mandibular defect after tumour removal |"""),
            ("Transport Disk Distraction Osteogenesis", """(`OMS Reference` [p500])

A small segment of bone is used as a transport disk to get new bone formation.

**Uses**

- Reconstruct mandibular continuity defects and maxillary and zygomatic defects.
- Reduce alveolar cleft width in cleft lip and palate.
- In mandibular continuity defects, bifocal or trifocal DO regenerates lost bone.

Devices take guidance from a mandibular reconstruction plate; a customized distractor can be made from a three-dimensional model."""),
            ("Source Case Figures", """(`OMS Reference` [p500], caption of Fig. 28.22)

A 54-year-old with plexiform ameloblastoma of the anterior mandible: excision left a defect from right second premolar to left first premolar; transport disks on both sides (right with first and second molars, left with second premolar); distraction for **40 days at 0.75 mm/day**; device removed after **4 months** consolidation; tooth supported overdenture."""),
        ],
        [("Number of transport disks", ["Type", "Disks"], [["Monofocal", "None"], ["Bifocal", "One"], ["Trifocal", "Two"]])],
        "three bone bars showing monofocal, bifocal with one transport disk and trifocal with two disks, with arrows.",
        [
            ("Name the three types by foci.", "Monofocal, bifocal, trifocal"),
            ("Conventional lengthening is which type?", "Monofocal"),
            ("What is a transport disk?", "Moving segment of bone across a defect"),
            ("Disks in bifocal distraction?", "One"),
            ("Disks in trifocal distraction?", "Two"),
            ("Use of bifocal?", "Reconstruction after tumour ablation"),
            ("Use of trifocal?", "Midline mandibular defect"),
            ("Full form of TDDO?", "Transport disk distraction osteogenesis"),
            ("Which bones can TDDO reconstruct?", "Mandible, maxilla, zygoma"),
            ("Use in cleft?", "Decrease alveolar cleft width"),
            ("What guides the devices?", "Mandibular reconstruction plate"),
            ("Rate used in the ameloblastoma case?", "0.75 mm per day"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "orthog_ch28_biology",
        "Biology of Distraction Osteogenesis",
        "10 min read",
        [
            "Ossification is membranous with no endochondral component, after controlled microtrauma (OMS Reference, p483).",
            "Zones: primary mineralization fronts next to the cuts and a central fibrous interzone (p483).",
            "Blood flow rises 8-10 times during distraction, then falls in consolidation (p484).",
            "Poor stability or more than 1 mm a day gives fibrous tissue (p484).",
            "Peripheral nerves regenerate 1-3 mm a day, so stay at the lower limit (p484).",
        ],
        "Stability and rate matter as much as the osteotomy.",
        (
            ["Describe the biological aspects of distraction osteogenesis."],
            ["Growth factors in distraction.", "Factors affecting the quality of regenerate."],
            ["Type of ossification?", "Change in blood flow?", "Why stay at the lower rate?"],
        ),
        [
            ("Healing", """(`OMS Reference` [p483])

- After osteotomy a **haematoma** with red cells, inflammatory cells, fibroblasts, undifferentiated mesenchymal cells and platelets starts healing.
- Unlike fracture repair there is **controlled microtrauma** and ossification is **truly membranous**, with no endochondral component.
- **Zones:** primary mineralization fronts next to the osteotomy sites and a central **fibrous interzone**."""),
            ("Growth Factors", """(`OMS Reference` [p483-p484])

| Factor | Note |
|---|---|
| FGF1 (acidic), FGF2 (basic), FGF3 to FGF8 | Fibroblast-like growth factors in high concentration; neoangiogenesis |
| IGF-1 | Neoangiogenesis |
| TGF, BMP, PDGF, VEGF | Expressed because of the tension stress zone |

Growth factors, cytokines and matrix proteins synthesize, mineralize and mature bone in the gap; their levels vary with the phase and control histogenesis."""),
            ("Blood Flow and Physical Factors", """(`OMS Reference` [p484])

- Blood flow during distraction rises **8 to 10 times**, later falling in consolidation.
- Important: **atraumatic osteotomy**, vascular supply, **stability of the device**, **rate and rhythm**.
- Poor stability and a rate above **1 mm/day** give fibrous tissue.
- Peripheral nerves regenerate at **1 to 3 mm/day**, so stay at the lower limit.
- High rigidity and stability give the best healing."""),
        ],
        [("Distraction versus fracture healing", ["Feature", "Distraction", "Fracture (extra contrast)"],
          [["Trauma", "Controlled microtrauma", "Uncontrolled"], ["Ossification", "Membranous only", "May be endochondral"]])],
        "a regenerate showing the two bone ends, two primary mineralization fronts and a central fibrous interzone with vessels.",
        [
            ("What starts healing?", "Haematoma with cells and platelets"),
            ("Type of ossification?", "Membranous, no endochondral"),
            ("Central zone of the regenerate?", "Fibrous interzone"),
            ("Zones next to the cuts?", "Primary mineralization fronts"),
            ("Acidic FGF is?", "FGF1"),
            ("Basic FGF is?", "FGF2"),
            ("Name two other factors.", "BMP and VEGF"),
            ("What causes their expression?", "Tension stress zone"),
            ("Rise in blood flow?", "8 to 10 times"),
            ("Blood flow in consolidation?", "Decreases"),
            ("Rate above which fibrous tissue forms?", "1 mm per day"),
            ("Nerve regeneration rate?", "1 to 3 mm per day"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "orthog_ch28_devices",
        "Distraction Devices: Parts, Classification, External versus Internal",
        "11 min read",
        [
            "A distractor is a nut and bolt mechanism with a rod fixed to both sides of the osteotomy (OMS Reference, p484).",
            "Classified by relation to skin, anchorage, vector and site (p485).",
            "External: large and multivector movements, vector changeable, but scars and pin track infection (p485).",
            "Internal (semi-buried): psychosocial advantage but fixed vector and removal under general anesthesia (p485).",
        ],
        "External lets you steer; internal lets the patient live normally.",
        (
            ["Classify distraction devices and compare external and internal distractors."],
            ["External distraction devices.", "Internal (semi-buried) devices.", "Multivector distractor."],
            ["Parts of a distractor?", "Classification by anchorage?", "Why can internal removal be harder than placement?"],
        ),
        [
            ("Parts", """(`OMS Reference` [p484])

- Usually a **nut and bolt mechanism with a distraction rod** fixed on both sides of the osteotomy.
- Activation, usually by opening a screw, increases rod length.
- Design varies with purpose, site, requirement and anchorage tissue.
- **Stock** devices chosen by the surgeon, or **custom made** for a patient."""),
            ("Classification", """(`OMS Reference` [p485])

| Basis | Types |
|---|---|
| Relation to skin | Internal, external |
| Anchoring tissue | Tooth borne, bone borne, hybrid |
| Vector or direction | Unidirectional, bidirectional, multivector |
| Purpose and site | Maxillary, mandibular, alveolar and others |

**Multivector** devices manipulate the trajectory of the regenerate: linear (sagittal), angular (vertical) and transverse (coronal)."""),
            ("External and Internal Devices", """(`OMS Reference` [p485])

| Feature | External | Internal |
|---|---|---|
| Position | Outside the skin, visible | Buried under skin or mucosa; only the activation port comes out (semi-buried) |
| Advantages | Large movements, multivector, vector easily changed, rods replaceable, removed as outpatient under LA | Psychosocial advantage; prolonged consolidation possible |
| Disadvantages | Bulky, facial scars, pin track infection, special care especially in children, negative psychosocial impact | Vector cannot be changed; difficult removal needing admission and GA; sometimes harder than placement because of increased length and fibrous envelope |"""),
        ],
        [("External versus internal", ["Feature", "External", "Internal"],
          [["Vector change", "Easy", "Not possible"], ["Removal", "Outpatient, LA", "Admission, GA"], ["Scar and pin infection", "Yes", "Not listed"]])],
        "a distractor with nut and bolt rod across an osteotomy and a tree of the four classifications.",
        [
            ("Basic mechanism of a distractor?", "Nut and bolt with a distraction rod"),
            ("How is it activated?", "By opening the screw"),
            ("Classification by skin relation?", "Internal and external"),
            ("By anchorage?", "Tooth borne, bone borne, hybrid"),
            ("By vector?", "Unidirectional, bidirectional, multivector"),
            ("Which allows vector change?", "External"),
            ("Which is removed under LA as outpatient?", "External"),
            ("Infection typical of external devices?", "Pin track infection"),
            ("Another name for internal devices?", "Semi-buried devices"),
            ("Main advantage of internal?", "Psychosocial"),
            ("Anaesthesia for removing internal?", "General anaesthesia"),
            ("Why removal can be hard?", "Longer device and fibrous envelope"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "orthog_ch28_indications",
        "Indications of Distraction Osteogenesis",
        "8 min read",
        [
            "For large discrepancies that conventional orthognathic surgery cannot manage without instability or grafts (OMS Reference, p485-p486).",
            "Mandibular advancement beyond 10 mm by BSSO is unstable (p486).",
            "Maxillary advancement beyond 8 mm, especially in cleft, relapses and needs grafting (p486).",
            "DO manages these with minimal relapse and no grafts (p486).",
        ],
        "The two thresholds examiners ask: 10 mm mandible, 8 mm maxilla.",
        (
            ["Discuss the indications of distraction osteogenesis in oral and maxillofacial surgery."],
            ["Advantages of DO over conventional orthognathic surgery.", "Alveolar distraction."],
            ["Limit of stable mandibular advancement?", "Limit of maxillary advancement?", "Cranial indication?"],
        ),
        [
            ("Versus Conventional Surgery", """(`OMS Reference` [p485-p486])

- Large skeletal discrepancies where the required movement is too large or needs bone grafts for the gap.
- Large conventional movements are unstable with high chance of relapse.
- **BSSO advancement beyond 10 mm** is unstable; **maxillary advancement beyond 8 mm**, especially in cleft lip and palate, has high relapse and needs grafting.
- DO manages these safely with **minimal relapse and no bone graft**."""),
            ("Other Indications", """(`OMS Reference` [p486])

- Increase ramus height and mandibular body length.
- Widen the maxilla and mandible.
- Regenerate alveolar bone in height and width before implants.
- Transport distraction for mandibular and maxillary continuity defects after tumour removal or trauma.
- Cranial vault in syndromic and non-syndromic **craniosynostosis**.
- Three-dimensional movement of craniofacial bones with suitable osteotomy and distractor."""),
        ],
        [("Conventional surgery versus distraction", ["Feature", "Conventional", "Distraction"],
          [["Large movement", "Relapse, grafts", "Stable, no graft"], ["Soft tissue", "Stretched at once (extra)", "Regenerates"]])],
        "a chart of indications branching to mandible, maxilla, alveolus, continuity defects and cranium.",
        [
            ("Why DO for large movements?", "Less relapse and no graft"),
            ("Unstable mandibular advancement by BSSO?", "Beyond 10 mm"),
            ("Maxillary advancement with high relapse?", "Beyond 8 mm"),
            ("Group especially affected?", "Cleft lip and palate"),
            ("Alveolar DO is for?", "Height and width before implants"),
            ("Transport distraction is for?", "Continuity defects"),
            ("Cranial indication?", "Craniosynostosis"),
            ("Dimensions controllable?", "Three"),
            ("Can ramus height increase?", "Yes"),
            ("Can the jaws be widened?", "Yes"),
            ("Is a graft needed?", "No"),
            ("Causes of continuity defects?", "Tumour removal and trauma"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "orthog_ch28_mandibular",
        "Mandibular Distraction Osteogenesis",
        "12 min read",
        [
            "Used for syndromic and non-syndromic growth abnormalities and continuity defects (OMS Reference, p486-p487).",
            "Multivector devices control the regenerate horizontally, vertically and mediolaterally (p487).",
            "For a maxillary cant, distract the maxilla at Le Fort I too, or use maxillomandibular fixation (p487).",
            "Advancement enlarges the pharyngeal airway: sleep apnea and Pierre Robin sequence (p490).",
            "Orthodontist involved from the start; large movements cause malocclusion (p494).",
        ],
        "In a growing child warn that asymmetry can return as the other condyle grows.",
        (
            ["Describe the applications of mandibular distraction osteogenesis."],
            ["DO in obstructive sleep apnea.", "Role of the orthodontist in DO.", "Correction of occlusal cant by distraction."],
            ["Which syndrome needs neonatal distraction?", "Where is the maxilla distracted for a cant?", "Use of mandibular widening?"],
        ),
        [
            ("Uses", """(`OMS Reference` [p486-p487])

- Regeneration of bone for growth abnormalities, syndromic and non-syndromic.
- Continuity defects of symphysis, body, ramus and condyle region.
- Alveolar regeneration before implants.
- **Multivector** devices control the regenerate in three planes."""),
            ("Occlusal Cant", """(`OMS Reference` [p487, p490])

Maxillary cant, as in unilateral or bilateral **TMJ ankylosis** deformity and **hemifacial microsomia**, is corrected by simultaneous **Le Fort I distraction** of the maxilla, either with a separate distractor after osteotomy or by **maxillomandibular fixation** during mandibular distraction. Vertical movement of the unaffected maxilla is prevented by fixing that side with wire or plate. Facial asymmetry improves significantly."""),
            ("Airway and Widening", """(`OMS Reference` [p490])

- Mandibular advancement increases the **pharyngeal airway**: helpful in **obstructive sleep apnea** from micrognathia.
- Relieves airway obstruction in **Pierre Robin syndrome** in neonates and infants.
- The mandible can be **widened** (midsymphysis, tooth borne device) to treat anterior crowding."""),
            ("Orthodontics and Follow-up", """(`OMS Reference` [p488, p490, p494])

- Large movements cause severe dental malocclusion needing long active orthodontic treatment.
- The orthodontist should join at preoperative planning; some patients benefit from **predistraction orthodontics** as in orthognathic surgery.
- Source case (Fig. 28.8): a 12-year-old boy's asymmetry reappeared after **18 months** because of active growth of the opposite condyle; a second phase was done at 19 years."""),
        ],
        [("Mandibular indications", ["Problem", "Distraction answer"],
          [["Micrognathia with airway block", "Advancement"], ["Asymmetry with cant", "Unilateral mandible plus Le Fort I"], ["Crowding", "Midline widening"], ["Defect", "Transport disk"]])],
        "a mandible with bilateral ramus or body distractors and an arrow showing the airway widening behind the tongue.",
        [
            ("Name two syndromic-type uses.", "Hemifacial microsomia and Pierre Robin syndrome"),
            ("Planes controlled by multivector devices?", "Horizontal, vertical, mediolateral"),
            ("Cause of maxillary cant here?", "TMJ ankylosis or hemifacial microsomia"),
            ("Level of maxillary distraction?", "Le Fort I"),
            ("Alternative to a maxillary distractor?", "Maxillomandibular fixation during mandibular distraction"),
            ("How is unaffected maxilla held?", "Wire or bone plate"),
            ("Effect on airway?", "Pharyngeal airway increases"),
            ("Use in neonates?", "Pierre Robin airway obstruction"),
            ("Why widen the mandible?", "Anterior crowding"),
            ("When should the orthodontist be involved?", "From preoperative planning"),
            ("Why long orthodontics?", "Large movements create malocclusion"),
            ("Why can asymmetry recur in a child?", "Growth of the other condyle"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "orthog_ch28_maxillary",
        "Maxillary and Midface Distraction Osteogenesis",
        "7 min read",
        [
            "Revolutionized severe maxillary hypoplasia in cleft lip and palate and Crouzon and Apert syndromes (OMS Reference, p490).",
            "More stable than orthognathic surgery when discrepancy exceeds 8 mm (p490).",
            "Rigid external distractor is the work horse at Le Fort I, II, III and monoblock (p490).",
        ],
        "Cleft maxilla over 8 mm short: think rigid external distractor.",
        (
            ["Discuss maxillary distraction osteogenesis."],
            ["Rigid external distractor."],
            ["Which syndromes benefit?", "At what discrepancy is DO more stable?", "Osteotomy levels used with RED?"],
        ),
        [
            ("Indications", """(`OMS Reference` [p490])

- Severe skeletal maxillary hypoplasia of **cleft lip and palate**.
- Syndromic cases such as **Crouzon** and **Apert**.
- These usually have a sagittal maxillomandibular discrepancy from poor maxillary growth; above **8 mm**, distraction gives more stable results than orthognathic surgery."""),
            ("Devices", """(`OMS Reference` [p490, p495])

- **Rigid external distractor (RED)** is the work horse for the midface at **Le Fort I, II, III** and **monoblock advancement**.
- Internal devices are gaining popularity.
- Cases shown include cleft hypoplasia stable at 4 years, post-traumatic deformity, hypoplasia over 2.5 cm combined with mandibular sagittal split set back, and Le Fort III distraction for sleep apnea in Crouzon syndrome."""),
        ],
        [("Orthognathic surgery versus DO in the maxilla", ["Feature", "Le Fort I advancement", "Distraction"],
          [["Over 8 mm", "Relapse, graft needed", "More stable"], ["Device", "Plates", "RED or internal"]])],
        "a skull with a rigid external distractor frame pulling the midface forward at Le Fort I.",
        [
            ("Main cleft indication?", "Severe maxillary hypoplasia"),
            ("Two syndromes?", "Crouzon and Apert"),
            ("Discrepancy favouring DO?", "More than 8 mm"),
            ("Full form of RED?", "Rigid external distractor"),
            ("Why is maxilla hypoplastic in cleft?", "Poor growth potential"),
            ("Levels treated with RED?", "Le Fort I, II, III and monoblock"),
            ("Are internal devices used?", "Yes, increasingly"),
            ("Who first reported maxillary DO with a rigid external device?", "Polley and Figueroa, 1997"),
            ("Result versus orthognathic surgery?", "More stable above 8 mm"),
            ("Which plane is mainly deficient?", "Sagittal"),
            ("Airway use of Le Fort III distraction?", "Obstructive sleep apnea in syndromic cases"),
            ("Can mandibular set back be combined?", "Yes, by sagittal split"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "orthog_ch28_cranial",
        "Cranial Distraction in Craniosynostosis",
        "7 min read",
        [
            "Increases cranial vault volume in syndromic and non-syndromic craniosynostosis (OMS Reference, p501).",
            "Fused sutures raise intracranial pressure: copper beaten skull and Arnold Chiari malformation (p501).",
            "Osteotomies parallel to the fused sutures with distractors across them (p501).",
            "Less complex, no grafts, less time and blood replacement (p501).",
        ],
        "Craniosynostosis with raised pressure is urgent.",
        (
            ["Discuss cranial distraction osteogenesis."],
            ["Cranial distraction."],
            ["What is copper beaten skull?", "Where are the cuts placed?", "Advantages over conventional surgery?"],
        ),
        [
            ("Problem", """(`OMS Reference` [p501])

- Fusion of cranial sutures stops growth of the vault, raising **intracranial pressure** (printed "IPC" in the source).
- The brain grows rapidly in infants: cranial deformation, **copper beaten skull** from raised pressure, and herniation through the foramen magnum (**Arnold Chiari** malformation, printed "Chiary").
- These are life threatening and need urgent intervention."""),
            ("Technique and Advantages", """(`OMS Reference` [p501])

- Osteotomies **parallel to the fused sutures**; cranial distractors across them move the segments apart.
- Devices shown: frontal distraction for coronal synostosis, monoblock advancement if the midface is retruded, posterior cranial distraction, temporal and cranio-orbital distractors.
- **Advantages:** less complex, no bone grafts, less time and less blood replacement than conventional surgery, so often preferred in complex syndromic cases."""),
        ],
        [("Cranial DO versus conventional", ["Feature", "Distraction", "Conventional"],
          [["Grafts", "None", "Needed (extra)"], ["Time and blood", "Less", "More"]])],
        "a skull with a fused coronal suture, parallel osteotomies and distractors increasing vault volume.",
        [
            ("Aim of cranial DO?", "Increase vault volume"),
            ("Cause of the problem?", "Fusion of cranial sutures"),
            ("Pressure effect?", "Raised intracranial pressure"),
            ("Radiographic skull appearance?", "Copper beaten"),
            ("Brain herniation through foramen magnum is called?", "Arnold Chiari malformation"),
            ("Orientation of osteotomies?", "Parallel to fused sutures"),
            ("Grafts needed?", "No"),
            ("Blood replacement?", "Less than conventional"),
            ("Is it urgent?", "Yes, life threatening"),
            ("Distraction for coronal synostosis?", "Frontal distraction"),
            ("If midface also retruded?", "Monoblock advancement"),
            ("Types of craniosynostosis treated?", "Syndromic and non-syndromic"),
        ],
    ),
]
