# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 5, Temporomandibular Joint
Chapter 22 (OMS Reference, PDF pages 351-375), part B

Essay topics in this file:
4. Acute and long-standing dislocation of the TMJ
5. Chronic recurrent dislocation (subluxation) and eminectomy
6. Surgical approaches to the mandibular condyle and TMJ
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.tmj_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "tmj_ch22_acute_and_long_standing_dislocation",
        "Dislocation of the TMJ: Classification, Acute Dislocation, Reduction and Long-standing Dislocation",
        "14 min read",
        [
            "Dislocation is displacement of the condyles past the articular eminence, which must be manually reduced; subluxation is the self-reducing form (OMS Reference, p358).",
            "Anterior (anteromedial) dislocation is the commonest: acute, chronic recurrent (habitual) and long-standing (p358-p359).",
            "Causes of acute dislocation: extrinsic or iatrogenic in 60%, intrinsic or self-induced in 40% (p359).",
            "Unilateral: chin deviates to the opposite side; bilateral: open mouth, protruding chin, anterior open bite, molar gagging, preauricular hollows (p360-p361).",
            "Reduction: thumbs wrapped in gauze on lower molars, fingers below chin, push down then back; barrel bandage 10 to 14 days (p362).",
        ],
        "Downward pressure first, backward pressure second: the condyle has to clear the articular eminence before it can go back into the fossa.",
        (
            ["Define and classify dislocation of the temporomandibular joint. Describe the etiology, clinical features and management of acute dislocation."],
            ["Manual reduction of TMJ dislocation.", "Long-standing dislocation of the TMJ.", "Akinbami classification of dislocation.", "Clinical features of bilateral acute dislocation."],
            ["Define dislocation and subluxation.", "When is a dislocation called long-standing?", "What is Awang's method?", "Best imaging modality for dislocation?"],
        ),
        [
            ("Definitions and History", """(`OMS Reference` [p358])

> **Dislocation:** "Dislocation is defined as displacement of the condyles past the articular eminence, which must be manually reduced." (`OMS Reference` [p358])

> **Subluxation:** "Subluxation refers to self-reducing displacement of the condyles out of the mandibular fossa and past the articular eminence" (`OMS Reference` [p358])

- On normal unstrained opening the condyles translate to a position under the apices of the eminences; at maximum opening many normal individuals reach the anterior slope. Excursion beyond these limits is abnormal and is termed dislocation.
- Unlike a fracture-dislocation, the **intact** condylar head is displaced out of the fossa, far anterior to the eminence, but **remains within the capsule**.
- As printed in the source: Hippocrates first reported a mandibular dislocation as far back as 3,000 BC in Egypt, and his method of reduction is still used.
- Condylar dislocation is uncommon: **3.1%** of all reported dislocated joints.
- **Luxation** is also used for acute dislocation; subluxation, hypermobility or habitual chronic recurrent dislocation is used for recurrent incomplete (partial) dislocation."""),
            ("Classification", """(`OMS Reference` [p358-p359])

Dislocation can be unilateral or bilateral, partial or complete. **Anterior** mandibular dislocation is commoner and is classified as:

- Acute dislocation (complete luxation).
- Chronic recurrent (habitual) subluxation.
- Long-standing or chronic protracted dislocation.

**Anteromedial** acute dislocation is the most common; superior, lateral or posterior dislocation is rare.

**Table 22.1: Types of dislocation** `[p359]`

| Type | Reports and mechanism as printed |
|---|---|
| Acute dislocation, complete luxation | 79 cases reported |
| Chronic recurrent subluxation | 311 cases reported |
| Chronic protracted or long-standing | 35 cases reported |
| Unilateral; bilateral | 4 cases reported; 421 cases reported |
| Anterior dislocation, most common | 79 cases reported; masseter and temporalis elevate the mandible before the lateral pterygoid relaxes; spasm of all these muscles |
| Superior or central | Rare, 8 cases; direct blow to a partially open mouth; fracture of the roof of the glenoid fossa with dislocation into the middle skull base |
| Medial | 11 cases; sustained pull of the lateral pterygoid on the affected side |
| Lateral or posterior | 2 cases; associated with mandibular fracture |

**Table 22.2: Akinbami (2011) clinico-radiological types** `[p359]`

| Type | Position of condylar head |
|---|---|
| **I** | Directly below the tip of the articular eminence |
| **II** | In front of the tip of the eminence |
| **III** | High up in front of the base of the eminence |"""),
            ("Causes and Predisposing Factors of Acute Dislocation", """(`OMS Reference` [p359-p360])

In acute anterior dislocation the normal relations are completely disrupted and the condyle is fixed anterior to the eminence; it does not relocate voluntarily. It may be a single event or recur.

**Extrinsic or iatrogenic (60% of cases)**

- Trauma to the joint, such as a blow on the chin with the mouth open.
- Injudicious use of a mouth gag during GA.
- Excessive pressure on the mandible during dental extraction.
- It may be post-traumatic, spontaneous or associated with psychiatric illness.

**Intrinsic or self-induced (40% of cases)**

- Excessive yawning, vomiting, singing loudly, blowing wind instruments, laughing loudly.
- Opening too wide to eat, hysterical fits, seizures.

Spasm of the lateral pterygoid and other muscles of mastication locks the condylar head anteriorly in the **infratemporal fossa**, so unassisted reduction becomes impossible.

**Predisposing factors:** altered structure of the TMJ, laxity of ligaments and capsule, abnormal skeletal form; previous injuries and occlusal disharmony (capsular laxity); flattened eminence and shallow fossa; systemic disease such as Parkinson's disease, epilepsy and Ehlers-Danlos syndrome; **antipsychotic drugs** causing extrapyramidal reactions."""),
            ("Clinical Features", """(`OMS Reference` [p360-p361])

Dislocation is a dramatic event, unilateral or bilateral; the history may be diagnostic.

| Feature | Unilateral acute | Bilateral acute |
|---|---|---|
| Function | Difficulty in mastication and swallowing, difficult speech, profuse drooling early | Pain, inability to close the mouth, difficulty in speech and swallowing, excessive salivation and drooling |
| Chin | Deviates to the **contralateral** side | Protrudes; mandible postured forward, movements restricted |
| Occlusion | Lateral cross bite and open bite on the contralateral side | Gagging of the molars with **anterior open bite** |
| Preauricular region | Affected condyle not palpable; depression in front of the tragus (may be masked in the obese) | Distinct hollowness on both sides |
| Other | Mouth partly open | Tense masticatory muscles; pain in the **temporal region** rather than the joint; apprehension; muscle spasm fixes the condyles |"""),
            ("Diagnosis", """(`OMS Reference` [p362])

- Clinical history and examination are very important.
- Confirmatory aids: plain TMJ views, plain and contrast CT, i-CAT scans, MRI, linear and rotational digital tomograms, to assess the position of the condyle.
- **3D CT is the best imaging modality.**"""),
            ("Principles of Management", """(`OMS Reference` [p362])

Treatment ranges from bimanual relocation to invasive surgery; conservative therapy comes first. The major problem is overcoming **severe muscle spasm**, so first reduce tension, anxiety and spasm by:

1. Reassuring the patient.
2. Tranquillizer or sedative drugs.
3. Pressure and massage to the area.
4. Manipulation.

The longer the delay, the more difficult the reduction.

**Manipulation may be done**

- Without any anesthesia.
- With local anesthesia.
- Under GA or sedation with muscle relaxants.

**Table 22.3: Treatments for acute dislocation** `[p362]`

| Treatment |
|---|
| Manual reduction without anesthesia |
| Manual reduction with local anesthesia plus sedation |
| Reduction with gag reflex induced on the soft palate (Awang's method) |
| Manual reduction with general anesthesia |
| Assisted open reduction with general anesthesia |"""),
            ("Manipulation Procedure: Step by Step", """(`OMS Reference` [p362])

The procedure is the same whatever the anesthesia.

1. **Position:** under LA the patient sits in a dental chair; under GA the patient lies supine on the operation table.
2. **Assure** the patient and ask them to relax completely.
3. A few drops of **local anesthetic into the glenoid fossa** may abolish pain and allow spontaneous reduction by eliminating the neural reflex (dislocation is normally maintained by spasm secondary to capsular pain).
4. Otherwise the operator **stands in front** of the patient and grasps the mandible with both hands.
5. **Thumbs covered with gauze** (sudden reduction can trap them between the teeth) are placed on the **occlusal surfaces of the lower molars**, fingertips **below the chin**.
6. With full body pressure give **downward pressure** on the posterior teeth while the fingertips give **upward pressure** under the chin.
7. Downward pressure overcomes spasm and brings the condyle below the eminence; then **backward pressure** pushes the whole mandible posteriorly into the fossa.
8. Close the mouth and ask the patient to keep opening restricted.
9. **Immobilise with a barrel bandage for 10 to 14 days**; semisolid diet.
10. **Anti-inflammatory and analgesic drugs for 3 to 5 days.**
11. Warn the patient to avoid wide opening and to support the chin while yawning.

**Awang (1987):** rapid method, inducing the **gag reflex** by probing the soft palate, which produces a reflex neuromuscular action and reduction."""),
            ("Long-standing (Chronic Protracted) Dislocation", """(`OMS Reference` [p362-p363])

- The term **"long-standing"** applies to cases that remain dislocated for **longer than one month**.
- Frequently follows extraction or tonsillectomy under GA with the jaw forced open; it may go unnoticed if the patient is not examined postoperatively, or be passively accepted by the patient.
- With time, further muscle spasm and fibrotic change in ligaments and muscles increase severity.

**Management ladder**

1. Conservative reduction.
2. Reduction under GA.
3. **Open reduction** as last resort: the joint is opened through a **preauricular incision** and manipulated under direct vision.
4. If this fails, **eminectomy or condylectomy** to prevent future locking.

**Table 22.4: Treatment of chronic protracted or long-standing dislocation** `[p363]`

| Aim | Procedures |
|---|---|
| Conservative treatments of Table 22.3 tried first, along with | Elastic traction followed by intermaxillary fixation; traction with bone hook; mandibular guidance therapy; immobilisation after reduction for 10 to 14 days (barrel bandage, Barton bandage, MMF or cervical collar) |
| Reposition the condyle in the fossa where TMJ movement is much restricted | Temporalis myotomy; high condylotomy |
| Correct fusion and restore the joint where movement is completely restricted | Low condylotomy; condylectomy for chronic lateral or posterior dislocation; gap arthroplasty for superior dislocation |
| Maintain the new joint and correct occlusion | Horizontal subsigmoid osteotomy; vertical or oblique osteotomy; inverted L-shaped osteotomy; bilateral sagittal split osteotomy |"""),
        ],
        [("Dislocation versus Subluxation", ["Feature", "Dislocation (luxation)", "Subluxation (hypermobility)"],
          [["Reduction", "Must be manually reduced", "Self-reducing"], ["Extent", "Complete", "Incomplete or partial"],
           ["Course", "Single acute event or recurrent", "Recurrent habitual episodes"]])],
        "normal position of condyle under the fossa beside the dislocated condyle anterior to the eminence, with arrows showing downward then backward movement in bimanual reduction.",
        [
            ("Define dislocation.", "Displacement of the condyles past the articular eminence, which must be manually reduced (OMS Reference [p358])."),
            ("Define subluxation.", "Self-reducing displacement of the condyles past the articular eminence (p358)."),
            ("Share of all joint dislocations?", "3.1% (p358)."),
            ("Commonest direction of acute dislocation?", "Anteromedial (p358)."),
            ("Akinbami Type II?", "Condylar head in front of the tip of the eminence (p359)."),
            ("Proportion of extrinsic versus intrinsic causes?", "60% and 40% (p359)."),
            ("Which drugs predispose to dislocation?", "Antipsychotics, through extrapyramidal reactions (p360)."),
            ("Deviation in unilateral dislocation?", "Chin towards the contralateral side (p360)."),
            ("Occlusion in bilateral dislocation?", "Molar gagging with anterior open bite (p361)."),
            ("Best imaging modality?", "3D CT (p362)."),
            ("Where do the thumbs go in reduction?", "On the occlusal surfaces of the lower molars, wrapped in gauze (p362)."),
            ("Order of forces in reduction?", "Downward first, then backward (p362)."),
            ("Duration of barrel bandage?", "10 to 14 days (p362)."),
            ("What is Awang's method?", "Reduction by inducing the gag reflex on the soft palate (p362)."),
            ("When is dislocation long-standing?", "When it persists longer than one month (p362)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "tmj_ch22_recurrent_dislocation_and_eminectomy",
        "Chronic Recurrent (Habitual) Dislocation of the TMJ: Etiology, Management and Eminectomy",
        "13 min read",
        [
            "Recurrent subluxation: the condyle moves forward and back over the eminence unassisted, or the patient manipulates it back (OMS Reference, p363).",
            "Triad: ligamentous and capsular flaccidity, eminential erosion and flattening, and trauma (p363).",
            "Ehlers-Danlos syndrome: hyperelastic skin, fragile skin, hypermobile joints, fragile blood vessels (p363).",
            "Miller and Murphy (1976) surgical categories: capsule tightening, mechanical obstacle, direct restraint, new muscle balance, removal of mechanical obstacle (p365).",
            "Eminectomy (Myrhaug 1951) removes the eminence so the condyle moves freely without opening the joint; eminence lies about 1.5 cm anterior to the external auditory meatus (p366-p367).",
        ],
        "Eminectomy works by the opposite logic of an obstacle operation: instead of stopping the condyle going forward, it lets it come back freely.",
        (
            ["Discuss the etiology, clinical features and management of recurrent (chronic habitual) dislocation of the temporomandibular joint."],
            ["Eminectomy.", "Sclerosing agents and autologous blood in TMJ hypermobility.", "Miller and Murphy classification of procedures.", "Ehlers-Danlos syndrome."],
            ["Define hypermobility of the TMJ.", "What is Dautry's procedure?", "Name the artery at risk in eminectomy.", "Who first reported eminectomy?"],
        ),
        [
            ("Definition and Clinical Picture", """(`OMS Reference` [p363])

The term is reserved for repeated dislocation with **abnormal anterior excursion of the condyles beyond the articular eminence**, where the patient can manipulate it back; the condylar head moves unassisted, forward and backward over the eminence.

> **Hypermobility or chronic subluxation of the TMJ:** "This recurrent, incomplete, self-reducing, habitual dislocation is termed as hypermobility or chronic subluxation of the TMJ." (`OMS Reference` [p363])

- **Genesis (triad):** ligamentous and capsular flaccidity; eminential erosion and flattening; trauma.
- **Precipitated** by yawning, vomiting and laughing. Also seen in severe epilepsy, dystrophia myotonica and Ehlers-Danlos syndrome, and in teachers, speakers and musicians; it is embarrassing in public.
- **Vicious cycle:** each episode stretches the capsular ligament further and leads to more recurrence.

**Classification patterns of condylar mobility at maximal mouth opening** (from the legend of Fig. 22.17 `[p364]`)

| Type | Position of condyle relative to the articular eminence |
|---|---|
| **I** | Behind the eminence |
| **II** | Just under the eminence |
| **III** | Anterior to the eminence |

**Disk in subluxation** (legend of Fig. 22.16 `[p364]`): at rest the head and disk relate normally; at maximum translation the disk rotates posteriorly; in subluxation the disk is trapped forward and the disk space collapses above the head. The condition is self-reducing.

**Ehlers-Danlos syndrome:** a rare inherited connective tissue disorder with recurrent TMJ dislocation. Four cardinal features: hyperelasticity of skin; fragility of skin; hypermobility of joints; fragility of blood vessels.

**Chronic subluxation with pain:** excessive movement of the condyle is not necessarily painful, but some patients get sudden sharp severe pain on wide opening, sometimes enough to make them reluctant to chew.

Over at least 100 years many procedures have been described; the number shows the problem is difficult, and most have proved less than successful over time."""),
            ("Non-surgical Management", """(`OMS Reference` [p364-p365])

**Intermaxillary fixation or limiting opening with elastics**

- Total immobilisation for **3 to 4 weeks** rests the joint; liquid diet.
- Prefabricated splints on both arches with elastic guidance restrict opening.
- A cooperative patient restricts opening voluntarily, eating with a spoon or in small morsels.

**Injections into the joint space and capsule**

| Agent | Comment |
|---|---|
| Sodium psylliate | Gave consistently best results; no longer available |
| Sodium morrhuate | Failed to produce good results |
| Sodium tetradecyl sulfate | Developed for sclerosing varicose veins and hemorrhoids; use with caution (allergy, anaphylaxis) |
| Platelet rich plasma or autologous blood | Becoming popular, to produce fibrosis of joint and capsule |
| Botulinum toxin type A (intramuscular) | Short-lived results |

Sclerosing solutions cause capsular fibrosis, but the results are short lived, so their use is **not recommended**. When pain persists with no effective sclerosant and conservative treatment fails, it becomes a surgical problem."""),
            ("Surgical Categories (Miller and Murphy, 1976)", """(`OMS Reference` [p365-p366])

**1. Capsule tightening** (effective only over a short period)

- Capsulorrhaphy: remove a section of capsule and suture it tight.
- Vertical incision in the capsule, then overlap and suture the edges.
- Reinforce the capsule with a turned-down strip of temporal fascia.

**2. Creation of a mechanical obstacle** near the eminence

| Author | Method |
|---|---|
| Lindemann | Osteotomy of the eminence, turned down in front of the condyle |
| Mayor | Graft from the zygoma over the eminence to increase size and height |
| Silastic block or vitallium mesh | Adds height to the eminence |
| Dautry | Osteotomy of the zygomatic arch, depressed in front of the condyle |
| Findlay | L-shaped pins in the zygomatic process of temporal bone, projecting anterior to the condyle; small L-shaped miniplates are now used |

All mechanical restraining devices have long-term disadvantages and poor success, so they are not often used.

**3. Direct restraint of the condyle** (complicated, questionable long-term results)

- Temporalis fascia turned down and sutured to the lateral capsule.
- Fascia lata threaded through holes in the zygomatic arch and condyle, tightened until **half the preoperative opening** remains.

**4. Creation of a new muscle balance**

- **Scarification of the temporalis tendon:** through an intraoral incision from the coronoid tip to the retromolar area, divide temporalis tendon and periosteum at and below the coronoid tip, partly elevate masseter from the lateral ramus, and suture the vertical wound tightly in a horizontal manner; repeat on the other side. Scarring restricts opening.
- **Medial pterygoid myotomy:** shortens the muscle.

**5. Removal of mechanical obstacles** (meniscus, condylar head, eminence)

- **Meniscectomy:** once popular, but caused protracted pain, grating, roughening of the condyle and occasional ankylosis.
- **High condylectomy:** excise the superior condylar head **above the attachment of the lateral pterygoid**, keeping muscle balance; the shortened head is less likely to lock.
- **Eminectomy:** first reported by **Myrhaug (1951)**; removes the eminence so the condyle moves forward and back without obstruction."""),
            ("Eminectomy: Indications and Advantages", """(`OMS Reference` [p367])

**Indications**

- Recurrent episodes of dislocation.
- Chronic hypermobility with severe pain.
- Irreversible TMJ pain with clicking or grating.

**Advantages:** relatively simple; the main joint cavity is not opened, so meniscus and capsule are not injured; can be done under **local anesthesia bilaterally** with gratifying results."""),
            ("Eminectomy: Step-by-Step Technique", """(`OMS Reference` [p367-p368])

1. The articular eminence lies about **1.5 cm anterior to the external auditory meatus**; measure and mark it with ink before incision.
2. Undermine and turn the skin and subcutaneous flap upward, with a small horizontal incision over the zygomatic arch at the eminence, in front of the tragus.
3. Expose the eminence by a **T-shaped incision:** horizontal limb over and parallel to the arch, vertical limb to the apex of the eminence.
4. Reflect periosteum to expose the whole lateral eminence.
5. Drill a series of bur holes with a small round bur at the base of the eminence, in a line parallel to the arch, directed **downward about 10 degrees** from horizontal.
6. Connect the holes with a fissure bur as far medially as the shank permits.
7. Section and separate the eminence with a broad osteotome.
8. Smooth the base with a sharp bone file. The **foramen spinosum** is at the mesial aspect of the eminence: injury to the **middle meningeal artery** may cause major hemorrhage.
9. Irrigate and suture carefully.
10. Apply an effective pressure dressing for at least **48 to 72 hours**."""),
            ("Table 22.5: Treatment Summary", """(`OMS Reference` [p368])

| Heading | Measures |
|---|---|
| **Conservative** | Prophylactic prolonged rest of the TMJ for at least one month; intraoral or extraoral bimanual relocation |
| **Chemical capsulorrhaphy** | Alcohol; Rivanol-aethedicaine; sodium monoruate; sodium psylliate (Sylnasol); sodium tetradecyl sulfate; autologous blood; platelet rich plasma; botulinum toxin into the lateral pterygoid |
| **Restrict condylar movement** | Surgical capsulorrhaphy or restitution of ligaments; Mersilene, Dacron or Ethicon tapes, or fascia lata around the condylar neck; internal or external lateral pterygoid myotomy |
| **Mechanical obstruction along the condylar path** (mandibular condyle anchoring) | Anterior repositioning or placement of the disc; downward and inward fracture of the zygomatic arch; eminoplasty with screws or L-shaped miniplates; eminoplasty with inlay grafts (Norman procedure) or onlay grafts (Dautery procedure) |
| **Remove mechanical obstacle** | Eminectomy |
| **Rehabilitate joint function** | Open condylotomy; total joint replacement |"""),
        ],
        [("Obstacle Procedures versus Eminectomy", ["Feature", "Creating an obstacle", "Eminectomy"],
          [["Aim", "Block forward excursion", "Allow free return"], ["Examples", "Dautry, Mayor, Lindemann, Findlay", "Myrhaug 1951"],
           ["Long-term result", "Poor success", "Gratifying, joint cavity not opened"]])],
        "three sketches of the eminence: Dautry's down-fractured zygomatic arch, an onlay graft, and an eminectomy cut at the base of the eminence angled 10 degrees downward.",
        [
            ("Define hypermobility of the TMJ.", "Recurrent, incomplete, self-reducing, habitual dislocation (OMS Reference [p363])."),
            ("Triad of recurrent subluxation?", "Capsular flaccidity, eminential erosion and flattening, trauma (p363)."),
            ("Four features of Ehlers-Danlos syndrome?", "Hyperelastic skin, fragile skin, hypermobile joints, fragile vessels (p363)."),
            ("How long is total immobilisation?", "3 to 4 weeks (p364)."),
            ("Sclerosant with the best results?", "Sodium psylliate, now unavailable (p364)."),
            ("Who classified surgical procedures into five categories?", "Miller and Murphy, 1976 (p365)."),
            ("What is Dautry's procedure?", "Zygomatic arch osteotomy depressed in front of the condyle (p365)."),
            ("Limit for fascia lata tightening?", "Half the preoperative opening (p365)."),
            ("Why keep the cut above the lateral pterygoid in high condylectomy?", "So that muscle balance is not disturbed (p366)."),
            ("Who first reported eminectomy?", "Myrhaug, 1951 (p366)."),
            ("Position of the eminence?", "About 1.5 cm anterior to the external auditory meatus (p367)."),
            ("Angle of the bur in eminectomy?", "Downward about 10 degrees from horizontal (p367)."),
            ("Vessel at risk and foramen?", "Middle meningeal artery at the foramen spinosum (p367)."),
            ("How long is the pressure dressing kept?", "At least 48 to 72 hours (p368)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "tmj_ch22_surgical_approaches",
        "Surgical Approaches to the Temporomandibular Joint and Mandibular Condyle",
        "15 min read",
        [
            "Approaches: submandibular (Risdon), postramal (Hind), postauricular, endaural, preauricular (Dingman, Blair, Thoma, Popowich modification of Al-Kayat and Bramley), hemicoronal and coronal (OMS Reference, p370).",
            "Preauricular (Dingman 1951) is the most basic and standard approach (p370).",
            "Facial nerve divides 1.5 to 2.8 cm below the lowest concavity of the bony external auditory canal (p373).",
            "Temporal branches average 2 cm from the anterior concavity of the canal (range 0.8 to 3.5 cm): incise temporal fascia and periosteum not more than 0.8 cm in front of its anterior border (p374).",
            "Submandibular incision is about 1 cm below the angle and gives poor access to the condylar head (p368-p369).",
        ],
        "The number that protects the face is 0.8 cm: go through temporal fascia and periosteum no further forward than that from the anterior border of the external auditory canal.",
        (
            ["Enumerate the surgical approaches to the temporomandibular joint and describe the preauricular approach in detail, with its modifications."],
            ["Al-Kayat and Bramley incision.", "Risdon's approach.", "Endaural approach.", "Facial nerve in TMJ surgery.", "Coronal approach."],
            ["Who popularised the preauricular incision?", "What is Blair's incision?", "Disadvantage of the postauricular approach?", "Where does the facial nerve divide?"],
        ),
        [
            ("Surgical Anatomy and List of Approaches", """(`OMS Reference` [p368, p370])

Surgical access to the TMJ is exacting and needs technical skill and thorough anatomy: it lies close to the **main trunk of the facial nerve** and its temporal and facial branches, the **auriculotemporal nerve** and an abundant vascular supply.

**Table 22.6: Surgical approaches to the TMJ** `[p370]`

| No. | Approach |
|---|---|
| 1 | Submandibular (Risdon's) |
| 2 | Postramal (Hind's) |
| 3 | Postauricular |
| 4 | Endaural |
| 5 | Preauricular: Dingman's, Blair's, Thoma's, Popowich's modification of Al-Kayat and Bramley's |
| 6 | Hemicoronal |
| 7 | Coronal or bicoronal |"""),
            ("Postauricular and Endaural Approaches", """(`OMS Reference` [p368])

**Postauricular**

- Incision behind the external ear in the crease near the superior aspect of the pinna, extended to the tip of the mastoid process.
- Highly cosmetic, but: small exposure with poor access and visibility; stenosis of the external auditory canal; infection of the canal or cartilage framework or both; temporary or permanent paresthesia of the pinna; deformity of the auricle.

**Endaural**

- Short facial skin incision extending into the external auditory meatus: begins above the level of the zygomatic arch, extends down and back into the **intercartilaginous cleft between tragus and helix**, then inward along the roof of the meatus for about **1 cm**.
- Advantage: excellent cosmetics.
- Disadvantages: limited access; possible meatal stenosis or chondritis."""),
            ("Submandibular (Risdon) and Postramal (Hind) Approaches", """(`OMS Reference` [p368-p370])

**Submandibular (Risdon)**

- Incision about **1 cm below the angle** of the mandible, extending forward parallel to the lower border and curving slightly back behind the angle (planned parallel to Langer's lines).
- Sharply incise the **pterygomasseteric sling** and reflect masseter laterally to expose condylar neck and sigmoid notch.
- Poor access to the condylar head: procedures on the articular head and meniscus cannot be done.

**Postramal (Hind)**

- Indicated for the condylar neck and ramus; highly cosmetic with excellent visibility and access.
- Incision **1 cm behind the ramus**, extending 1 cm below the lobe of the ear to the angle.
- Separate the fascia communicating between sternomastoid, parotid and masseter (parotidomasseteric fascia) to expose the posterior border of the ramus, avoiding perforation of the **posterior facial vein** and injury to the facial nerve trunk.
- Incise the pterygomasseteric sling at the angle; reflect masseter and parotid up and laterally to expose the condylar neck.
- Reapproximate and suture the sling; close in layers."""),
            ("Preauricular Approach: Step by Step", """(`OMS Reference` [p370-p373])

The most basic and standard approach, popularised by **Dingman (1951)**; many modifications aim to avoid the auriculotemporal nerve and improve exposure.

1. **Preparation:** prepare and drape to expose the whole ear and lateral canthus; shaving preauricular hair is optional; antibiotic ointment on cotton may be placed in the external auditory canal.
2. **Marking:** outline at the junction of facial skin and helix, using the natural skin fold from the helix to the upper border of the tragus.
3. **Vasoconstrictor:** the area is very vascular; inject subcutaneously along the incision.
4. **Skin incision:** through skin and subcutaneous tissue to the **superficial layer of temporalis fascia**; cauterise superficial bleeders.
5. **Flap:** above the arch, blunt dissection with a periosteal elevator lets the flap be retracted forward about **1 to 1.5 cm** at the level of the superficial layer of temporalis fascia.
6. **Below the arch:** bluntly, then with scissors, along the external auditory cartilage in the **avascular plane** between it and the glenoid lobe of the parotid.
7. **Fascial incision:** oblique incision through the superficial layer of temporalis fascia from the root of the zygomatic arch, just in front of the tragus, toward the upper corner of the flap; fat globules between superficial and deep layers appear.
8. At the root of the zygoma the incision may go through fascia and periosteum; with a sharp elevator expose the lateral arch up to the articular eminence; the whole TMJ capsule is revealed.
9. **Entering the joint:** inverted L-shaped incision in the capsule; retract the flap; extend anteroposteriorly along the lateral eminence and fossa; the vertical cut to the condylar neck lets the periosteal layer be separated downward.
10. **Closure:** carry out the planned procedure, irrigate the joint, control hemorrhage and close in multiple layers."""),
            ("Modifications of the Preauricular Incision", """(`OMS Reference` [p373])

| Author | Incision | Purpose |
|---|---|---|
| **Blair and Ivy (1936)** | "Inverted hockey stick" over the zygomatic arch | Easier access, better visibility, exposure of arch with condyle |
| **Thoma (1958)** | Angulated vertical incision across the arch in the fold directly in front of the ear, ending slightly above the lobe | Avoids the main trunk of the facial nerve |
| **Al-Kayat and Bramley (1979)** | Modified preauricular approach to TMJ and arch | Respects the main branches of vessels and nerves |
| **Popowich and Crane (1982)** | Large question-mark incision, temporal extending into preauricular | Further modification of Al-Kayat and Bramley `[p375]` |"""),
            ("Facial Nerve Relations", """(`OMS Reference` [p373-p374])

- The facial nerve leaves the skull by the **stylomastoid foramen**, enters the parotid and usually divides into **temporofacial and cervicofacial** trunks.
- Al-Kayat and Bramley: it divides **1.5 to 2.8 cm below the lowest concavity of the bony external auditory canal**; use this to find and avoid the main trunk.
- Terminal branches: **temporal, zygomatic, buccal, marginal mandibular, cervical.** The temporal branches matter most in TMJ surgery.
- At the zygomatic arch the temporal branches lie within a dense fusion of periosteum, temporal fascia and superficial fascia.
- Distance from the anterior concavity of the external auditory canal: **average 2 cm**, range **0.8 cm to 3.5 cm**.
- Protection: incise through temporal fascia and periosteum down to the arch **not more than 0.8 cm in front of the anterior border** of the canal."""),
            ("Popowich and Crane Incision", """(`OMS Reference` [p375])

- Longer and wider than conventional; excellent visibility with safety.
- Question-mark skin incision begins about a **pinna's length** from the ear, just within the hairline, curves back and down well posterior to the main branches of the temporal vessels to meet the upper attachment of the ear; the rest is the routine preauricular incision.
- Temporal incision through skin and superficial fascia to temporal fascia. Facial branches run in the superficial fascia, so the full length of this fascia is reflected with the skin flap.
- Blunt dissection to about **2 cm above the arch**, where temporalis fascia splits.
- From the root of the arch, incise the superficial layer of temporalis fascia **at 45 degrees upward and forward**.
- Reflect periosteum, lateral layer of temporal fascia and superficial fascia as one layer; dissect downward to expose the capsule.

**Advantages:** less facial nerve palsy; donor site for temporalis fascia; less hemorrhage (avascular plane); better visibility and identification of fascial planes; less postoperative edema and discomfort; muscle herniation and fibrosis avoided; good cosmesis; no auriculotemporal anesthesia or paresthesia; shorter operating time."""),
            ("Hemicoronal and Coronal Approaches", """(`OMS Reference` [p375])

- **Hemicoronal** (unilateral) and **bicoronal or coronal** (bilateral) incisions: more extensive but versatile access to the upper and middle facial skeleton, including zygomatic arch and TMJ, with minimum complications.
- Most of the scar is hidden in the hairline; with preauricular extension it remains inconspicuous.
- Useful for more extensive bilateral involvement."""),
        ],
        [("Risdon versus Preauricular Approach", ["Feature", "Submandibular (Risdon)", "Preauricular (Dingman)"],
          [["Incision", "1 cm below the angle", "Skin fold in front of the ear"], ["Reaches", "Condylar neck, sigmoid notch", "Capsule, disk, condylar head"],
           ["Limitation", "Poor access to the head", "Facial and auriculotemporal nerves at risk"]])],
        "side view of the ear and mandible showing the preauricular, endaural, postauricular, Risdon, Hind and Al-Kayat and Bramley incision lines, with the facial nerve trunk and temporal branches.",
        [
            ("Enumerate the approaches to the TMJ.", "Risdon, Hind, postauricular, endaural, preauricular, hemicoronal, coronal (OMS Reference [p370])."),
            ("Most basic and standard approach?", "Preauricular (p370)."),
            ("Who popularised it?", "Dingman, 1951 (p370)."),
            ("Length of meatal extension in the endaural approach?", "About 1 cm along the roof of the meatus (p368)."),
            ("Where is Risdon's incision?", "About 1 cm below the angle of the mandible (p368)."),
            ("Limitation of Risdon's approach?", "Cannot operate on the condylar head or meniscus (p369)."),
            ("Where is Hind's incision?", "1 cm behind the ramus, to 1 cm below the ear lobe region down to the angle (p370)."),
            ("Vein at risk in Hind's approach?", "Posterior facial vein (p370)."),
            ("Blair and Ivy's incision?", "Inverted hockey stick, 1936 (p373)."),
            ("Where does the facial nerve divide?", "1.5 to 2.8 cm below the lowest concavity of the bony canal (p373)."),
            ("Average distance of temporal branches from the canal?", "2 cm, range 0.8 to 3.5 cm (p374)."),
            ("Safe limit for the fascial incision?", "Not more than 0.8 cm in front of the anterior border of the canal (p374)."),
            ("Angle of the temporalis fascia incision?", "45 degrees upward and forward (p375)."),
            ("Advantage of the coronal approach?", "Wide access with the scar hidden in the hairline (p375)."),
        ],
    ),
]
