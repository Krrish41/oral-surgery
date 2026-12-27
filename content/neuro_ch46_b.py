# -*- coding: utf-8 -*-
"""
Chapter 46: Facial Nerve, part B (OMS Reference, PDF pages 977-984)

4. Evaluation, House-Brackmann grading and prognosis
5. Surgical treatment: repair, grafting, reanimation, masking and eyelids
6. Bell's palsy
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.neuro_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "neuro_ch46_evaluation",
        "Evaluation of Facial Nerve Function, House-Brackmann Grading and Prognosis",
        "11 min read",
        [
            "Acute onset on waking is typical of Bell's palsy; slow progressive paresis suggests neoplasm (OMS Reference, p977).",
            "Test forehead wrinkling, eyelid closure, forced smile and blowing, nasolabial fold and platysma (p977).",
            "Investigations: CT, MRI, EMG, evoked EMG, electroneurography, nerve excitability, transcranial magnetic stimulation (p978).",
            "House-Brackmann (1985): grade I normal to grade VI total paralysis (p978).",
            "Goals: normal appearance at rest, symmetry, sphincter control, no new functional deficit (p977).",
        ],
        "Grade III keeps some forehead movement; grade IV loses it and cannot close the eye: that is where eye protection becomes urgent.",
        (
            ["How will you evaluate a patient with facial palsy?"],
            ["House-Brackmann classification.", "Goals of treatment of facial palsy.", "Electrodiagnostic tests."],
            ["What grade is total paralysis?", "What does delayed onset palsy indicate?", "Which substances test taste?"],
        ),
        [
            ("Goals in Treatment", """(`OMS Reference` [p977])

- Normal appearance at rest.
- Symmetry with voluntary motion.
- Control of the ocular, oral and nasal sphincters.
- Symmetry with involuntary emotion and controlled balance when expressing emotion.
- No significant functional deficit from reconstructive surgery.

A totally paralysed face can never be made normal. Rehabilitation needs a neurosurgeon, neurologist, ophthalmologist, otolaryngologist, plastic surgeon, oral and maxillofacial surgeon and physiotherapist."""),
            ("History", """(`OMS Reference` [p977])

| Onset | Suggests |
|---|---|
| Acute, on awakening | Bell's palsy |
| Sudden | Infective or inflammatory (herpes zoster oticus, multiple sclerosis) |
| Progressive paresis over a long period, mild at first | Neoplasm |
| Definite history | Trauma |

- Delayed onset of palsy has a better prognosis.
- Temporal bone neoplasms may involve the 9th, 10th and 11th nerves.
- Ask about trauma, surgery, infection, rashes, and take a full otologic history."""),
            ("Examination", """(`OMS Reference` [p977])

Examine at rest and in motion, noting tone and symmetry; distinguish paresis from flaccid paralysis.

1. Forehead wrinkling: ask the patient to raise the brows.
2. Orbicularis oculi: complete eyelid closure without upward rotation and scleral exposure.
3. Forced smile and blowing: buccal and marginal mandibular branches.
4. Compare the depth of the nasolabial folds and the contraction of platysma."""),
            ("Investigations", """(`OMS Reference` [p978])

- Pure taste testing on the anterior tongue with sweet (printed "sweat"), bitter, acid and salty samples.
- CT for skull base fracture if there is a history.
- MRI for suspected intracranial lesions.
- Electromyography (EMG), evoked EMG and electroneurography.
- Nerve excitability tests in acute injury.
- Magnetic transcranial and electrical stylomastoid stimulation: differentiate lesions and central from peripheral palsy."""),
            ("Prognosis by Seddon Type", """(`OMS Reference` [p978])

| Injury | Course |
|---|---|
| Neuropraxia | Resolves promptly, mobility returns in weeks |
| Axonotmesis | Prolonged weakness, gradual return over months |
| Untreated neurotmesis | Total prolonged paralysis with little or no return |"""),
            ("House-Brackmann Classification (1985)", """(`OMS Reference` [p978])

| Grade | Description |
|---|---|
| **I** | Normal function without weakness |
| **II** | Mild dysfunction, slight facial asymmetry, minor synkinesis |
| **III** | Moderate: obvious but not disfiguring asymmetry with contracture and/or hemifacial spasm, residual forehead movement |
| **IV** | Moderately severe: obvious disfiguring asymmetry, no forehead motion, incomplete eye closure |
| **V** | Severe: asymmetry at rest and only slight facial movement |
| **VI** | Total paralysis: no tone or motion |

Prognosis depends on the grade."""),
        ],
        [("House-Brackmann III versus IV", ["Point", "Grade III", "Grade IV"], [["Asymmetry", "Obvious, not disfiguring", "Obvious and disfiguring"], ["Forehead", "Residual movement", "No motion"], ["Eye closure", "Not stated as incomplete", "Incomplete"]])],
        "the six House-Brackmann grades as a ladder with the key feature of each.",
        [
            ("What does acute onset on waking suggest?", "Bell's palsy"),
            ("What does slow progression suggest?", "Neoplasm"),
            ("Which onset has a better prognosis?", "Delayed onset"),
            ("How is frontal branch function tested?", "Raise the eyebrows"),
            ("Which branches does a forced smile test?", "Buccal and marginal mandibular"),
            ("Name electrodiagnostic tests.", "EMG, evoked EMG, electroneurography, nerve excitability"),
            ("What differentiates central from peripheral palsy?", "Magnetic transcranial and stylomastoid stimulation"),
            ("What is grade I?", "Normal function"),
            ("What is grade II?", "Mild dysfunction with minor synkinesis"),
            ("What is grade IV?", "No forehead motion and incomplete eye closure"),
            ("What is grade VI?", "Total paralysis"),
            ("Who classified facial function in 1985?", "House and Brackmann"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "neuro_ch46_surgery",
        "Surgical Treatment of Facial Nerve Injury: Repair, Grafting, Reanimation and Masking",
        "16 min read",
        [
            "Immediate primary repair of an open transection gives the best result; 12 months is often the limit for facial nerve repair (OMS Reference, p978).",
            "Donors: hypoglossal, sural (30-40 cm), cervical plexus (9-12 cm, 4-5 branches), great auricular (p978-p979).",
            "Use a graft about 20% longer than the defect; no tension on the repair (p979).",
            "Two, four or six 10.0 nylon epineural sutures; end to end only immediately after sharp injury (p979).",
            "Long-standing palsy: temporalis, masseter or platysma transposition, fascia lata slings, gold weight eyelid implant (p979-p980).",
        ],
        "Past a year the muscles have atrophied: stop thinking about nerve repair and plan a muscle transfer or sling.",
        (
            ["Discuss the surgical management of facial nerve paralysis."],
            ["Facial nerve grafting.", "Reanimation procedures.", "Temporalis transposition.", "Blair's fascia lata procedure."],
            ["What is the time limit for repair?", "Why use a longer graft?", "How is the eye protected surgically?"],
        ),
        [
            ("Timing of Repair", """(`OMS Reference` [p978])

- Repair open injuries as soon as possible; **immediate primary repair** at the time of transection gives the best result.
- **Delayed primary or early secondary repair** is acceptable with a contaminated wound, compromised medical status or extensive tissue destruction.
- Distal degeneration and muscle atrophy make **12 months** often the limit."""),
            ("Neurorrhaphy and Grafting", """(`OMS Reference` [p978-p979])

- **Direct end-to-end** approximation and suture for lacerations, iatrogenic injuries and benign conditions; either epineural suture (outer sheath only) or individual perineural suture.
- With a gap and nerve loss: **autogenous nerve grafting**, including variations from the main trunk to three peripheral branches, or a single graft to the dominant division.

| Donor | Note |
|---|---|
| Hypoglossal | Very effective graft for facial reconstruction |
| Sural | Alternative; 30-40 cm can be obtained for cross-face grafting |
| Cervical plexus | Ipsilateral or contralateral, most frequently used; 9-12 cm with a main trunk and 4-5 branches, good physical match |
| Great auricular | Can be used |"""),
            ("Factors Influencing Results", """(`OMS Reference` [p979])

- Level of injury; biologic condition of the wound; repair technique.
- Tissue damage or loss, scar, vascular supply, patient age and general health.
- The graft must lie in a healthy, vascular, scar-free bed.
- No tension on the neurorrhaphies.
- Because grafts shrink, use about **20% longer** than the defect.
- In long-standing paralysis resect fibrotic tissue and any proximal stump neuroma.
- Use the minimum number of small diameter sutures."""),
            ("Technique of Nerve Grafting", """(`OMS Reference` [p979])

1. In primary or early secondary reconstruction the stump can be directly identified and prepared.
2. In secondary microsurgical repair explore the lesion and stumps; identification at the **stylomastoid foramen** is best.
3. Identify at least a **2 mm** thick stump with a nerve stimulator.
4. Repair main trunk and small distal branches with **epineural sutures** (easier, less trauma to inner structures), **two, four or six 10.0 nylon** sutures by diameter.
5. End-to-end anastomosis only immediately after a sharp injury."""),
            ("Reanimation", """(`OMS Reference` [p979-p980])

- Hypoglossal and/or contralateral facial nerve anastomosis, or redirection of the accessory nerve into the degenerate seventh nerve, restores some muscle function.
- **Cross-face grafting (Fisch technique):** an intact buccal branch of the normal side is joined to the paralysed stem with a **sural** graft passed over the upper lip."""),
            ("Masking Procedures", """(`OMS Reference` [p979-p980])

For long-standing palsy, where muscle atrophy makes micronerve reconstruction unfavourable.

- **Regional muscle transposition:** temporalis, masseter or platysma, passed through incisions in the lip and cheek groove and sutured to the dermis. Temporalis slings go to upper and lower eyelids, lips, nasolabial fold and commissure through tunnels (extended preauricular incision).
- **Fascia lata strips:** looped through the cheek, anchored to temporal and parotid fascia and to the angle of mouth and lips.
- **Blair's four strips:** upper lip, lower lip, just external to the angle of the mouth, and the nasolabial fold.
- **Prosthesis:** rim on a denture distends the lateral vestibule in front of the zygomatic process to support the cheek and improve appearance."""),
            ("Eyelid Correction", """(`OMS Reference` [p980-p981])

- Medical protection of the cornea (ointment, taping) often fails.
- **Tarsorrhaphy** (including McLaughlin's), magnetic implants and springs may be associated with infection.
- **Gold weight implant** in the upper eyelid has been tried."""),
            ("Postoperative and Supportive Care", """(`OMS Reference` [p982])

- Protect the repair during recovery from anesthesia and the first days.
- No talking or solid food for **48 hours**, then minimal facial movement for **5 days**.
- Tarsorrhaphy or eye patch and **methylcellulose** drops when closure is inadequate.
- Heat, massage and facial exercises keep tone and prevent atrophy.
- Serial electrodiagnostic studies until reinnervation, then intensive physiotherapy.
- Follow up for at least **3 years**."""),
        ],
        [("Repair options by timing", ["Situation", "Option"], [["Fresh sharp cut", "Immediate end-to-end"], ["Gap", "Autogenous graft"], ["Long-standing", "Muscle transfer, slings"], ["Eye exposed", "Tarsorrhaphy or gold weight"]])],
        "cross-face sural nerve grafting from the normal buccal branch over the upper lip, and temporalis slings to eyelids and mouth.",
        [
            ("Best time for repair?", "Immediately at the time of transection"),
            ("Time limit often quoted?", "12 months"),
            ("Name facial nerve graft donors.", "Hypoglossal, sural, cervical plexus, great auricular"),
            ("Sural graft length?", "30-40 cm"),
            ("Cervical plexus graft length?", "9-12 cm with 4-5 branches"),
            ("How much longer should a graft be?", "About 20%"),
            ("Which sutures?", "10.0 nylon, epineural, two to six"),
            ("Where is the stump best identified?", "At the stylomastoid foramen"),
            ("What is the Fisch technique?", "Cross-face grafting with sural nerve"),
            ("Which muscles are transposed?", "Temporalis, masseter, platysma"),
            ("What is Blair's procedure?", "Four fascia lata strips"),
            ("Name eyelid procedures.", "Tarsorrhaphy, gold weight implant, springs, magnets"),
            ("Minimum follow up?", "3 years"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "neuro_ch46_bells",
        "Bell's Palsy and Ramsay-Hunt Syndrome",
        "16 min read",
        [
            "Definition: idiopathic paresis or paralysis of the facial nerve of sudden onset (OMS Reference, p982).",
            "Incidence 15-40 per lakh; 3.3 times commoner in pregnancy, especially third trimester and first week postpartum (p982).",
            "Bell's sign: on attempted closure the eyeball rolls up and only sclera shows (p983).",
            "85% begin to recover within 3 weeks; the rest may take up to 6 months (p983).",
            "Prednisolone 1 mg/kg/day for 10-14 days with tapering, if seen within 2-3 weeks; useless after 3-4 weeks (p983).",
        ],
        "Steroids are a race against time: start within the first two to three weeks, and tape or lubricate the eye the same day.",
        (
            ["Define Bell's palsy. Discuss its etiology, clinical features and management."],
            ["Ramsay-Hunt syndrome.", "Bell's sign.", "Hypotheses of Bell's palsy.", "Botulinum toxin in facial palsy."],
            ["Who gave the name?", "What is the dose of prednisolone?", "When is decompression recommended?"],
        ),
        [
            ("Definition and Epidemiology", """(`OMS Reference` [p982])

> **Bell's palsy:** "It is defined as an idiopathic paresis or paralysis of the facial nerve of sudden onset (unilateral lower motor neuron paralysis of sudden onset, not related to any other disease elsewhere in the body)."

- Named after **Sir Charles Bell**, who in **1821** demonstrated the separation of motor and sensory innervation of the face.

| Feature | Value |
|---|---|
| Incidence | 15-40 per lakh |
| Sex | Women more than men; **3.3 times** commoner in pregnancy, especially third trimester or first postpartum week |
| Age | Any, more in middle age; 31% of patients with recurrent palsy are diabetic |
| Side | Right and left equally; bilateral in 1% |
| Family history | About 8% |"""),
            ("Etiology: Five Hypotheses", """(`OMS Reference` [p982])

Idiopathic by definition, with many theories from abnormal immune response to reactivated herpes simplex in the geniculate ganglion. A combination may act.

1. **Rheumatic** (Berard 1936): rheumatic swelling presses the nerve against the fallopian canal walls (obsolete).
2. **Cold** (Charles Bell): exposure to extreme cold or a cold draught.
3. **Ischemic:** ischemia from disturbed circulation in the vasoneurosis. Vasospasm factors: cold, anoxia, CO2 excess, vasomotor instability, injury, toxic, allergic and hormonal influences.
4. **Immunological:** gained acceptance; similarity with Guillain-Barre syndrome, with in vivo lymphocyte sensitization to peripheral nerve myelin giving a cell mediated autoimmune response.
5. **Viral:** subclinical herpes zoster or herpes simplex, supported by high viral antibody titres and interferon levels."""),
            ("Ramsay-Hunt Syndrome", """(`OMS Reference` [p982])

- The combination of facial paralysis and herpes. Herpetic eruptions may occur on skin, ear, tympanic membrane, palate, fauces, soft palate and tongue.
- Eighth nerve involvement gives vertigo, deafness, vomiting and tinnitus.
- Figure legend: **Ramsay-Hunt (1907)** described herpes zoster oticus with lower motor facial paralysis, with or without deafness, tinnitus and vertigo, due to **geniculate ganglionitis**; vesicles over the concha and external auditory meatus."""),
            ("Histology", """(`OMS Reference` [p983])

Thickened oedematous perineurium with normal blood vessels, diffuse small round inflammatory cells between nerve bundles and myelin degeneration, throughout the bony course."""),
            ("Clinical Features", """(`OMS Reference` [p983])

- Sudden onset, often noticed on waking.
- Unilateral involvement of the whole side of the face; abrupt loss of muscular control.
- Cannot smile, close the eye, wink or raise the eyebrow.
- Whistling impossible.
- Drooping mouth corner with drooling.
- **Bell's sign:** attempted closure rolls the eyeball up, covering the pupil and showing only white sclera.
- Cannot wrinkle the forehead or elevate the upper or lower lip.
- Watering eye, wide palpebral fissure, loss of blink reflex.
- Obliterated nasolabial fold; distorted mask-like face.
- Slurred speech; occasional loss or alteration of taste."""),
            ("Course and Prognosis", """(`OMS Reference` [p983])

- Weakness worsens over **2-3 days**, maximum in about **2 weeks**.
- Remission begins within **3 weeks** in **85%**; the rest may take **6 months**.
- Spontaneous recovery is known. Differentiate from palsy of other causes."""),
            ("Management", """(`OMS Reference` [p983])

**Physiotherapy** as early as possible against atrophy: galvanic electrical stimulation, gentle massage, facial exercises.

**Medication**

- Seen within **2-3 weeks**: **prednisolone 1 mg/kg/day for 10-14 days** with gradual tapering.
- Example for 60 kg, using 10 mg tablets: 3 tablets twice daily for 4 days, 2 twice daily for 4 days, 1 twice daily for 4 days, 1 daily for 4 days, then stop.
- Vitamins **B1, B6, B12** may be given.
- After **3-4 weeks** steroid therapy is of no use.

**Workup and eye care:** audiogram; consider CT or MRI and EMG. For incomplete closure use lubrication, taping, a spring, gold weight or tarsorrhaphy against exposure keratitis; baseline ophthalmic examination helps."""),
            ("Chronic Sequelae, Decompression and Anastomosis", """(`OMS Reference` [p983-p984])

**Hyperkinesia:** denervate the offending muscles or use botulinum toxin. Clostridium botulinum toxin (Botox) temporarily interferes with acetylcholine release at motor end plates; effect lasts **4-6 months**. It weakens the normal side to centre the mouth, improve smile symmetry and treat hypertrophic platysmal bands.

**Hypokinesia:** nerve transfer, muscle transfer or static slings.

**Facial nerve decompression:** recommended if electroneurography shows **more than 90% loss** of compound action potential within the first **2 weeks**; later surgery is not beneficial.

- **Internal decompression:** expose the nerve in the fallopian canal, relieve pressure, open the epineural sheath to see fibres and release adhesions or re-establish continuity.
- **External decompression:** release the sheath from scar, bone or foreign body.
- **Anastomosis (reanimation):** central end of hypoglossal or spinal accessory to the distal facial nerve.
- **Nerve grafting** when there is neuroma or loss of a segment."""),
        ],
        [("Bell's palsy versus Ramsay-Hunt syndrome", ["Point", "Bell's palsy", "Ramsay-Hunt"], [["Cause", "Idiopathic", "Herpes zoster, geniculate ganglionitis"], ["Vesicles", "Absent", "Concha, meatus, palate"], ["Eighth nerve", "Not described", "Vertigo, deafness, tinnitus"]])],
        "a face with right lower motor neuron palsy: smooth forehead, open eye with upturned globe, flat nasolabial fold and drooping mouth.",
        [
            ("Define Bell's palsy.", "Idiopathic sudden unilateral lower motor neuron paralysis of the facial nerve"),
            ("Who was it named after?", "Sir Charles Bell, 1821"),
            ("Incidence?", "15-40 per lakh"),
            ("Which group has 3.3 times risk?", "Pregnant women"),
            ("How often bilateral?", "1%"),
            ("Name the five hypotheses.", "Rheumatic, cold, ischemic, immunological, viral"),
            ("What is Bell's sign?", "Upward rolling of the eyeball on attempted closure"),
            ("When does maximum weakness occur?", "About 2 weeks"),
            ("What proportion start to recover within 3 weeks?", "85%"),
            ("Prednisolone dose?", "1 mg/kg/day for 10-14 days, tapered"),
            ("When is steroid useless?", "After 3-4 weeks"),
            ("Criterion for decompression?", "Over 90% loss of compound action potential within 2 weeks"),
            ("How long does botulinum toxin last?", "4-6 months"),
            ("What is Ramsay-Hunt syndrome?", "Herpes zoster oticus with lower motor facial palsy"),
        ],
    ),
]
