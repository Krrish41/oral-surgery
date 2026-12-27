# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 14, Facial Neuropathology
Chapter 46: Facial Nerve and Motor Disturbances of Face and Jaws (OMS Reference, PDF pages 971-984), part A

1. Facial nerve anatomy, branches and ganglia
2. Types of facial paralysis and associated syndromes
3. Etiology, causes and iatrogenic palsy
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.neuro_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "neuro_ch46_anatomy",
        "Facial Nerve: Roots, Course, Branches and Ganglia",
        "13 min read",
        [
            "Seventh cranial nerve, nerve of the second branchial arch, with a motor and a sensory root (nervus intermedius) (OMS Reference, p971).",
            "Intrapetrous course has three parts and two bends; the first bend (genu) carries the geniculate ganglion (p972).",
            "Exits the stylomastoid foramen, about 2 cm deep to the middle of the anterior border of the mastoid process (p972).",
            "Terminal branches: temporal, zygomatic, buccal, mandibular, cervical (p973).",
            "Three ganglia: geniculate (sensory), submandibular and pterygopalatine (parasympathetic) (p973).",
        ],
        "In surgery near the parotid, the nerve enters the gland posteromedially and crosses superficial to the retromandibular vein and external carotid artery: the vein is your guide to depth.",
        (
            ["Describe the course, branches and applied anatomy of the facial nerve."],
            ["Geniculate ganglion.", "Extracranial course of the facial nerve.", "Pterygopalatine ganglion.", "Submandibular ganglion."],
            ["What is the nervus intermedius?", "Where does the facial nerve leave the skull?", "Name the terminal branches."],
        ),
        [
            ("Components", """(`OMS Reference` [p971-p972])

- **Seventh cranial nerve**; the nerve of the **second branchial arch**.
- Has a **motor** and a **sensory** root; the sensory root is the **nervus intermedius**.
- **Special visceral (branchial) efferent:** muscles of facial expression and elevation of the hyoid.
- **Motor root supplies:** muscles of face, scalp and auricle, buccinator, platysma, stapedius, stylohyoid, posterior belly of digastric.
- **General visceral efferent (parasympathetic):** preganglionic secretomotor fibres to the submandibular and sublingual glands, lacrimal gland and glands of nose, palate and pharynx.
- **Sensory root:** taste from the anterior two-thirds of the tongue via the chorda tympani, and from the soft palate via the palatine and greater petrosal nerves."""),
            ("Intracranial and Intrapetrous Course", """(`OMS Reference` [p972])

- Both roots appear at the lateral part of the lower border of the pons, just medial to the eighth nerve; motor more medial, sensory lateral next to the auditory nerve.
- They pass laterally and forward with the eighth nerve to the internal auditory meatus.
- In the meatus the motor root lies in a groove on the upper anterior surface of the auditory nerve, with the sensory root between them; the labyrinthine vessels accompany.
- At the bottom of the meatus the two roots fuse into one trunk and enter the **facial canal** in the petrous temporal bone.

**Three parts and two bends in the canal**

1. First part runs laterally above the vestibule.
2. Second part runs backwards on the medial wall of the middle ear above the promontory. The sharp first bend between them is the **genu**, with the reddish **geniculate ganglion**.
3. Third part runs vertically down behind the promontory. The gradual second bend lies between the promontory and the aditus to the mastoid antrum.

It leaves the skull through the **stylomastoid foramen**."""),
            ("Extracranial Course", """(`OMS Reference` [p972-p973])

- At its exit it lies about **2 cm deep** to the middle of the anterior border of the mastoid process.
- Crosses the lateral side of the base of the styloid process.
- Enters the **posteromedial surface of the parotid**, runs forward crossing the retromandibular vein and external carotid artery.
- Behind the neck of the mandible divides into **five terminal branches**, which emerge along the anterior border of the parotid.

The figure legend (Fig. 46.4) gives the temporofacial (TF) and cervicofacial (CF) divisions, and distances from the posterior aspect of the tragus (PAT) to marked points A of **22.5 mm** and B of **23 mm**."""),
            ("Branches", """(`OMS Reference` [p972-p973])

| Site | Branches |
|---|---|
| **A. Within the facial canal** | Greater petrosal nerve; nerve to stapedius; chorda tympani |
| **B. At exit from the stylomastoid foramen** | Posterior auricular; digastric (posterior belly); stylohyoid |
| **C. Terminal (within parotid, on face)** | Temporal, zygomatic, buccal (upper and lower), mandibular, cervical |
| **D. Communicating** | With adjacent cranial and spinal nerves (motor nerves of first, second and third arches) and with sensory nerves over its motor territory |"""),
            ("Ganglia", """(`OMS Reference` [p973-p974])

**1. Geniculate ganglion:** sensory; on the first bend, related to the medial wall of the middle ear. Taste fibres are peripheral processes of its pseudounipolar neurons.

**2. Submandibular ganglion:** parasympathetic; relays secretomotor fibres to submandibular and sublingual glands. Functionally connected to the facial nerve (chorda tympani), topographically related to the lingual nerve. Fusiform, lies on hyoglossus just above the deep part of the submandibular gland, suspended from the lingual nerve by **two roots**.

**3. Pterygopalatine (sphenopalatine) ganglion:** the **largest parasympathetic peripheral ganglion**; relay for secretomotor fibres to the lacrimal gland and mucous glands of nose, paranasal sinuses, palate and pharynx. Topographically related to the maxillary nerve, functionally to the facial nerve via the greater petrosal. Flattened, just below the maxillary nerve in the pterygopalatine fossa, close to the sphenopalatine foramen and in front of the pterygoid canal.

Branches appearing to arise from it: orbital; palatine (greater and lesser); nasal (long and short sphenopalatine); pharyngeal."""),
        ],
        [("Ganglia of the facial nerve", ["Ganglion", "Type", "Supplies"], [["Geniculate", "Sensory", "Taste cell bodies"], ["Submandibular", "Parasympathetic", "Submandibular and sublingual glands"], ["Pterygopalatine", "Parasympathetic", "Lacrimal, nasal, palatal glands"]])],
        "the facial nerve from pons to face: the three parts and genu in the canal, stylomastoid foramen and the five branches in the parotid.",
        [
            ("Which branchial arch does the facial nerve belong to?", "Second"),
            ("What is the sensory root called?", "Nervus intermedius"),
            ("Where do the roots appear?", "Lateral lower border of the pons, medial to the eighth nerve"),
            ("What is the genu?", "First sharp bend, carrying the geniculate ganglion"),
            ("Where does the nerve leave the skull?", "Stylomastoid foramen"),
            ("How deep is it at exit?", "About 2 cm deep to the middle of the anterior mastoid border"),
            ("Branches in the facial canal?", "Greater petrosal, nerve to stapedius, chorda tympani"),
            ("Branches at the foramen?", "Posterior auricular, digastric, stylohyoid"),
            ("Terminal branches?", "Temporal, zygomatic, buccal, mandibular, cervical"),
            ("Which vessels does it cross in the parotid?", "Retromandibular vein and external carotid artery"),
            ("Largest parasympathetic peripheral ganglion?", "Pterygopalatine"),
            ("Where does the submandibular ganglion lie?", "On hyoglossus, suspended from the lingual nerve"),
            ("Which nerve carries taste from the anterior two-thirds?", "Chorda tympani"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "neuro_ch46_palsy_types",
        "Facial Paralysis: Upper and Lower Motor Neuron Types, Signs and Associated Syndromes",
        "14 min read",
        [
            "Lower motor neuron lesion paralyses all facial muscles on the same side; upper motor neuron lesion paralyses only the lower face (OMS Reference, p974).",
            "In supranuclear palsy the frontalis and orbicularis oculi escape (p974).",
            "Signs: asymmetry at rest, no forehead creases, eyeball rolls up on attempted closure, mouth triangular on smiling (p974-p975).",
            "Crocodile tear syndrome: injury proximal to the geniculate ganglion misdirects fibres to the lacrimal gland; treated by dividing the greater petrosal nerve (p975-p976).",
            "Melkersson-Rosenthal syndrome: persistent lip swelling, facial paralysis and fissured tongue (p975).",
        ],
        "Ask the patient to raise the eyebrows first: a wrinkling forehead with a drooping mouth points to the brain, not the nerve.",
        (
            ["Differentiate upper and lower motor neuron facial palsy and describe the clinical features."],
            ["Supranuclear facial palsy.", "Crocodile tear syndrome.", "Melkersson-Rosenthal syndrome."],
            ["Which muscles escape in supranuclear palsy?", "What is paresis?", "Why is food retained in the cheek?"],
        ),
        [
            ("Definitions", """(`OMS Reference` [p976])

> **Paresis:** "Weakness of facial muscles to perform motor functions is called paresis (partial dysfunction)." *(OMS p976)*

> **Facial paralysis:** "Total flaccidity of facial muscles to perform motor functions is called facial paralysis." *(OMS p976)*

Either is a dreaded functional and esthetic complication.

**Problems caused**

- Difficult or clumsy drinking and mastication from loss of lip and cheek control.
- Drooling of saliva.
- Loss of corneal protection: pain, infection, reduced acuity (corneal ulceration).
- Asymmetric expression, socially embarrassing."""),
            ("Levels of Lesion", """(`OMS Reference` [p974])

Facial palsy is commonly unilateral. It may be:

1. **Peripheral:** lesion of the facial nerve.
2. **Nuclear:** destruction of the facial nucleus.
3. **Central, cerebral or supranuclear:** injury to fibres from the cortex through the internal capsule to the nucleus, or to the face area of the motor cortex.

**Motor control:** facial motor centres are in the lowest part of the motor area (foot centres are high). Cortical tracts to extraocular, masticatory, lingual, palatal, pharyngeal and facial muscles are **upper motor neurons**, travelling crossed and uncrossed to the brainstem; **lower motor neurons** then run as cranial nerves. Lower motor neurons of all cranial nerves except the trochlear do not cross the midline."""),
            ("Upper versus Lower Motor Neuron", """(`OMS Reference` [p974])

| Feature | Lower motor neuron | Upper motor neuron (supranuclear) |
|---|---|---|
| Muscles | All facial muscles on the same side | Lower facial muscles chiefly |
| Forehead and eye closure | Lost | Spared (frontalis and orbicularis oculi escape) |
| Usual association | Nerve injury | Part of hemiplegia |"""),
            ("Nuclear Paralysis", """(`OMS Reference` [p974])

Lesions vary by the point of injury:

- A lesion in the **pons** may involve the facial motor nucleus with the **abducens** nerve, because facial fibres loop around its nucleus.
- Paralysis in the **petrous temporal** bone adds loss of taste in the anterior tongue, and hearing is affected from paralysis of stapedius.
- With **fracture of the skull base** the auditory and petrosal nerves are usually involved.

The source states that the most common cause of facial palsy is injury at or after the nerve's exit from the stylomastoid foramen (Bell's palsy)."""),
            ("Clinical Features", """(`OMS Reference` [p974-p975])

- Face asymmetrical even at rest, more in the old than the young.
- Affected side of face and forehead stays motionless on voluntary or emotional movement.
- Forehead creases smoothened.
- Eyes can be shut only by hand; effort rolls the eyeball up until the cornea lies under the upper lid.
- Tip of the nose drawn towards the unaffected side.
- Nasolabial fold partly obliterated.
- Ala nasi does not move properly on respiration.
- Lips stay in contact on the paralysed side but cannot be pursed to whistle.
- On smiling, the mouth angle rises on the normal side and the mouth takes a **triangular** form.
- On mastication food collects in the cheek (buccinator paralysis) and dribbles from the lips.
- On protrusion the tongue is thrust towards the paralysed side (as printed; tongue movement is supplied by the hypoglossal nerve, so check this with your teacher, extra note)."""),
            ("Histrionic Spasm and Syndromes", """(`OMS Reference` [p975-p976])

**Histrionic spasm:** facial nerve dysfunction with almost constant uncontrollable twitching of some or all facial muscles, sometimes severe enough to embarrass the patient and disturb sleep. Tonic contraction of orbicularis oculi alone may give constant blinking.

**Melkersson-Rosenthal syndrome (orofacial granulomatosis):** non-tender persistent swelling of one or both lips, sometimes amber vesicles resembling lymphangiomas, facial paralysis and fissured tongue.

**Crocodile tear syndrome:** after injury to the facial nerve proximal to the geniculate ganglion, fibres meant for the submandibular gland are misdirected through the greater petrosal nerve to the lacrimal gland, so the patient **lacrimates while eating**. Treated by **dividing the greater petrosal nerve**."""),
        ],
        [("Nuclear and supranuclear palsy", ["Level", "Added sign"], [["Supranuclear", "Upper face spared"], ["Pons", "Abducens involvement"], ["Petrous temporal", "Taste loss and hearing change"], ["Skull base fracture", "Auditory and petrosal nerves"]])],
        "the upper motor neuron supply of upper and lower face, showing why the forehead escapes in supranuclear palsy.",
        [
            ("Define paresis.", "Partial weakness of facial muscles"),
            ("Define facial paralysis.", "Total flaccidity of the facial muscles"),
            ("Which muscles escape in supranuclear palsy?", "Frontalis and orbicularis oculi"),
            ("What does a lower motor neuron lesion paralyse?", "All facial muscles on the same side"),
            ("Which cranial nerve is involved with pontine lesions?", "Abducens"),
            ("Which muscle paralysis alters hearing?", "Stapedius"),
            ("What happens to the eyeball on attempted closure?", "It rolls upward"),
            ("Why does food collect in the cheek?", "Buccinator paralysis"),
            ("What shape does the mouth take on smiling?", "Triangular"),
            ("What is crocodile tear syndrome?", "Lacrimation while eating from misdirected fibres"),
            ("How is it treated?", "Division of the greater petrosal nerve"),
            ("Components of Melkersson-Rosenthal syndrome?", "Lip swelling, facial palsy, fissured tongue"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "neuro_ch46_etiology",
        "Etiology of Facial Paralysis, Iatrogenic Injury and Local Anesthetic Palsy",
        "12 min read",
        [
            "Three etiological groups: intracranial, intratemporal and extracranial (OMS Reference, p976).",
            "Injuries in TMJ surgery are reported from 1% to 55%, mostly temporary and resolving within 6 months (p976).",
            "Permanent motor deficit from surgery is much less than 1%, excluding intentional sacrifice (p976).",
            "Pterygomandibular block too far backwards deposits solution in the parotid and paralyses the facial nerve for the duration of anesthesia (p976).",
            "Protect the cornea with an eye patch and ointment, and tell the patient not to wear contact lenses (p976).",
        ],
        "If a patient's face droops minutes after an inferior alveolar block, the needle went too far back: cover the eye, reassure, document.",
        (
            ["Classify the causes of facial nerve palsy."],
            ["Facial palsy following inferior alveolar nerve block.", "Iatrogenic facial nerve injury.", "Causes of facial nerve palsy (Schmelzeisen)."],
            ["Why does palsy follow a block?", "Which syndrome is congenital nuclear aplasia?", "Which viral causes are listed?"],
        ),
        [
            ("Etiological Classification", """(`OMS Reference` [p976-p977])

| Intracranial (central) | Intratemporal | Extracranial |
|---|---|---|
| Vascular abnormalities | Bacterial and viral infection | Malignant parotid tumours |
| Degenerative disease of the CNS | Cholesteatoma | Trauma: lacerations, gunshot wounds |
| Intracranial tumours | Trauma: blunt temporal bone trauma, longitudinal and horizontal temporal fractures, gunshot wounds | Iatrogenic causes |
| Brain trauma | Tumours invading middle ear, mastoid and facial nerve | Primary facial nerve tumours |
| Congenital abnormalities and agenesis | Iatrogenic causes | Malignant tumours of the ramus, pterygoid region and skin |"""),
            ("Causes (Rainer Schmelzeisen et al., 1999)", """(`OMS Reference` [p977])

| Group | Causes |
|---|---|
| **Congenital** | Rare congenital nuclear aplasia (Moebius syndrome); myotonic dystrophy; Melkersson-Rosenthal syndrome plus lingua plicata; congenital cholesteatoma or congenital facial palsy |
| **Neurologic** | Myasthenia gravis, multiple sclerosis, Guillain-Barre syndrome |
| **Neoplastic** | Schwannoma, neurofibroma, neurogenic sarcoma; glomus tumours; meningioma, acoustic neuroma; parotid tumours; temporal bone or external auditory canal carcinoma |
| **Infectious** | Otitis media, mastoiditis; diphtheria, tuberculosis; herpes zoster oticus, Lyme disease, cat scratch disease, mumps, infectious mononucleosis |
| **Other** | Toxic; metabolic; idiopathic (Bell's palsy, brainstem infarction) |
| **Iatrogenic** | Parotidectomy, rhytidectomy, lateral skull base surgery |
| **Traumatic** | Temporal bone fractures, penetrating gunshot trauma, facial lacerations, high altitude palsy |"""),
            ("Iatrogenic Injury in Oral and Maxillofacial Surgery", """(`OMS Reference` [p976])

The nerve is at risk in:

- Facial trauma (lacerations, fractures).
- Orthognathic surgery.
- TMJ arthrotomy and arthroscopy.
- Parotid gland surgery.
- Facial esthetic surgery.

Reported injury in TMJ surgery ranges from **1% to 55%**; most are temporary and resolve within **6 months**. The overall risk of permanent motor deficit is **much less than 1%**, excluding cases where the nerve is sacrificed for malignancy."""),
            ("Palsy After Local Anesthetic Injection", """(`OMS Reference` [p976])

Occasionally seen after the **pterygomandibular block**.

| Mechanism | Duration |
|---|---|
| Needle too far backwards deposits solution in the parotid gland, disturbing peripheral branches | Equals the duration of anesthesia |
| Vascular reflex from the vasoconstrictor causing ischemic paralysis near the stylomastoid foramen | May be much longer, depending on nerve damage |

**Management**

1. Reassure the patient: it resolves without residual effect.
2. Eye patch to prevent corneal ulceration: topical ointment and closure with a cotton pad.
3. Avoid contact lenses until the effect wears off.
4. Record the incident in the chart.
5. Take further care in future."""),
        ],
        [("Two mechanisms of block palsy", ["Point", "Parotid deposit", "Vasoconstrictor reflex"], [["Cause", "Needle too posterior", "Ischemia near stylomastoid foramen"], ["Duration", "Same as anesthesia", "May be much longer"]])],
        "a horizontal section of the pterygomandibular space showing a needle passing behind the ramus into the parotid with the facial nerve.",
        [
            ("Name the three etiological groups.", "Intracranial, intratemporal, extracranial"),
            ("Which tumour of the middle ear area is listed as infective or destructive?", "Cholesteatoma (intratemporal)"),
            ("What is Moebius syndrome?", "Congenital facial nuclear aplasia"),
            ("Name neurologic causes.", "Myasthenia gravis, multiple sclerosis, Guillain-Barre syndrome"),
            ("Name viral causes.", "Herpes zoster oticus, mumps, infectious mononucleosis"),
            ("What are the iatrogenic causes in the list?", "Parotidectomy, rhytidectomy, lateral skull base surgery"),
            ("Range of injury in TMJ surgery?", "1% to 55%"),
            ("Risk of permanent deficit?", "Much less than 1%"),
            ("Which block causes facial palsy?", "Pterygomandibular block"),
            ("How long does parotid deposition palsy last?", "As long as the anesthesia"),
            ("First step in management?", "Reassure the patient"),
            ("How is the cornea protected?", "Eye patch, topical ointment, avoid contact lenses"),
        ],
    ),
]
