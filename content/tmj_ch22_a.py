# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 5, Temporomandibular Joint
Chapter 22: Temporomandibular Joint, Afflictions and Management (OMS Reference, PDF pages 351-375), part A

Essay topics in this file:
1. Anatomy of the TMJ: bony components, capsule, ligaments and articular disk
2. Blood supply, nerve supply, movements and distinctive features of the TMJ
3. Classification of TMJ disorders and trismus
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.tmj_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "tmj_ch22_anatomy_capsule_ligaments_disk",
        "Anatomy of the Temporomandibular Joint: Bony Components, Capsule, Ligaments and Articular Disk",
        "14 min read",
        [
            "The TMJ (craniomandibular joint) is the articulation between the squamous temporal bone and the mandibular condyle: a bilateral diarthrodial, complex joint of two synovial joints that must function together (OMS Reference, p351).",
            "Components: mandibular (glenoid) fossa, articular eminence, condyle, separating disk, fibrous capsule and extracapsular check ligaments (p351).",
            "Condyle: mediolateral 13-25 mm, anteroposterior 5.5-16 mm; 58% slightly convex, 25% flat, 12% pointed or angular, 3% rounded; covered by fibrocartilage, not hyaline cartilage (p352).",
            "Lateral (temporomandibular) ligament is the check ligament: limits anterior excursion and prevents posterior dislocation; accessory ligaments are sphenomandibular and stylomandibular (p353).",
            "Disk (Rees 1954): jockey's cap shape; posterior band 3 mm (thickest and widest), intermediate zone 1 mm (thinnest), anterior band 2 mm; upper joint space about 1.2 mL, lower about 0.9 mL (p354).",
        ],
        "The roof of the glenoid fossa is paper-thin bone separating the joint from the middle cranial fossa, and the sphenomandibular ligament is the surgical landmark with the internal maxillary artery and auriculotemporal nerve between it and the mandibular neck.",
        (
            ["Describe the anatomy of the temporomandibular joint with a neat labelled diagram.",
             "Describe the articular disk of the TMJ: shape, zones, attachments, histology and functions."],
            ["Ligaments of the TMJ.", "Articular disk (meniscus).", "Mandibular (glenoid) fossa.", "Synovial membrane and synovial fluid."],
            ["Define the TMJ.", "Which is the check ligament?", "Volume of each joint compartment?", "What is the bilaminar zone?"],
        ),
        [
            ("Definition and the Articulatory System", """(`OMS Reference` [p351])

> **Temporomandibular joint:** "The temporomandibular joint (TMJ), also known as the craniomandibular joint/articulation is peculiar to mammals. It is the articulation between the squamous part of the temporal bone and the head of the mandibular condyle." (`OMS Reference` [p351])

The mandibular articulation is a **bilateral diarthrodial (freely movable) joint**. It is also a **complex joint**, because it involves two separate synovial joints (right and left), each with an **intracapsular disk or meniscus**, and both have to function in coordination.

The articulation consists of a mandibular (glenoid) fossa, an articular eminence or tubercle, a condyle, a separating disk, a joint fibrous capsule and extracapsular check ligaments.

**The articulatory system comprises**

- Temporomandibular joint (TMJ).
- Masticatory and accessory muscles.
- Occlusion of the teeth.

Function is governed by sensory and motor branches of the **mandibular nerve** (third division of the trigeminal) and a few fibres of the facial nerve. Normally most of the masticatory force is borne by the dentition, but with **occlusal disharmony** a great deal of force can be shifted to the joint."""),
            ("Cranial Component: Mandibular (Glenoid) Fossa", """(`OMS Reference` [p351-p352])

| Structure | Description and significance |
|---|---|
| **Limits of the fossa** | Anteriorly the articular eminence or tubercle; posteriorly a small conical **postglenoid tubercle** |
| **Articular eminence** | Small prominence on the zygomatic arch; strongly convex anteroposteriorly, somewhat concave mediolaterally |
| **Postglenoid tubercle** | Separates the articular surface of the fossa laterally from the **tympanic plate**, which separates the TMJ from the bony external auditory canal |
| **Anterior articular area** | Formed by the inferior aspect of the temporal squama; smooth, oval, deeply hollowed; bone **very thin at the depth** of the fossa |
| **Roof of the fossa** | Partition between the **middle cranial fossa** and the joint; lined by dense avascular fibrocartilage |
| **Squamotympanic fissure** | Separates the fossa from the tympanic plate, which forms the posterior wall of the glenoid fossa |

In cross-section the fossa and eminence form a **"lazy S"** posteroanteriorly."""),
            ("Mandibular Component: the Condyle", """(`OMS Reference` [p352, p355])

The articular part is an **ovoid condylar process (head)** on a narrow mandibular neck, **broad laterally and narrower medially**.

| Measurement or feature | Value |
|---|---|
| Mediolateral dimension | 13 to 25 mm |
| Anteroposterior width | 5.5 to 16 mm |
| Slightly convex superiorly (radius of curvature greater than the pole-to-pole distance) | 58% |
| Flat superiorly | 25% |
| Pointed or angular | about 12% |
| Bulbous or rounded | 3% |

- The surface of the eminence that most closely approximates the condyle is consistently congruent with the condylar surface.
- The two condyles of a patient may be asymmetric; a **flat condyle on one side with a convex condyle on the other** is the most common combination.
- The articular part is covered by **fibrocartilaginous tissue, not hyaline cartilage**, unlike most joints.
- The articular surfaces of condyle and eminence are covered by **dense fibrous connective tissue**, thickest on the anterior and superior surfaces of the condyle and on the posterior slope and crest of the eminence. The absence of hyaline cartilage has been wrongly read as meaning the joint is not stress bearing.
- The **hyaline cartilage** in the condylar head is the **growth centre** of the condylar process and lies beneath the articular surface (a thin intermediate or proliferative zone). It may be indistinct in older joints, but its cells can proliferate throughout life and are important in **remodelling and repair** of the articular surface."""),
            ("Capsule, Synovial Membrane and Synovial Fluid", """(`OMS Reference` [p353, p355])

**Capsule:** a thin, funnel-shaped sleeve of fibrous tissue investing the joint completely; it blends with the periosteum of the mandibular neck and envelops the meniscus.

| Attachment of capsule | Site |
|---|---|
| Above, anteriorly | Anterior border of the articular eminence |
| Above, posteriorly | Lip of the squamotympanic fissure, anterior surface of the postglenoid process, and the circumference of the cranial articulating surface |
| Below | Neck of the condyle, laterally and medially |

**Synovium** `[p355]`

- A connective tissue membrane lining the joint spaces; it is the **innermost layer of the fibrous capsule** and secretes synovial fluid. Unlike the avascular articular tissue, it has **excellent regenerative capacity**.
- **Synovial fluid:** viscous fluid bathing both spaces; an ultrafiltrate of blood plasma plus a mucin, chiefly highly polymerised **hyaluronic acid**, which gives viscosity and absorbs tremendous shearing forces.
- **Functions besides lubrication:** nutrition, phagocytosis and immunological response.
- **Synovitis:** proliferation of synovial cells with release of prostaglandins and large quantities of collagenase, causing pain."""),
            ("Ligaments", """(`OMS Reference` [p353])

**Lateral or temporomandibular ligament** (main stabiliser, reinforces the capsule)

- Runs downward and backward from the articular eminence to the external and posterior side of the condylar neck; its posterior fibres unite with the capsular fibres.
- Collagen fibres of specific length with poor ability to stretch; maintains integrity and limits movement of the TMJ.
- Mainly **limits anterior excursion** of the jaw and **prevents posterior dislocation**, hence called the **"check ligament"** of the TMJ.
- If movements consistently function against it, the ligament elongates, changing joint biomechanics and leading to pathology.

**Accessory ligaments** (make no contribution to joint activity)

| Ligament | Course | Significance |
|---|---|---|
| **Sphenomandibular** | Flat band from the sphenoid spine and petrotympanic fissure, down and medial to the capsule, to the **lingula** | Remnant of **Meckel's cartilage**; important surgical landmark, as the **internal maxillary artery and auriculotemporal nerve** lie between it and the mandibular neck |
| **Stylomandibular** | Dense thick band of **deep cervical fascia** from the styloid process to the mandibular angle | Accessory support only |"""),
            ("Articular Disk (Meniscus)", """(`OMS Reference` [p353-p354])

The meniscus divides the articular space into two compartments; the two movements occur in separate compartments and one joint cannot operate without the other.

| Compartment | Position | Volume | Movement `[p356]` |
|---|---|---|---|
| **Lower (inferior), condylodiskal** | Between condyle and disk | about 0.9 mL | Rotation with slight translation |
| **Upper (superior), temporodiskal** | Between disk and temporal bone or glenoid fossa | about 1.2 mL | Translation of the condyle-disk complex |

- The disk is **biconcave** in sagittal section: the superior surface is concavo-convex to match the fossa, the inferior surface concave to fit over the condyle. **Rees (1954)** likened its shape to a **schoolboy's or jockey's cap** overlapping the condylar head.
- The upper joint space always extends farther anteriorly; it is larger and less well reinforced. The lower space is smaller and tightly reinforced by the disk attachments.

**Zones (Rees 1954)**

| Zone | Thickness | Note |
|---|---|---|
| Anterior band | about 2 mm | Moderately thick, narrow anteroposteriorly |
| Intermediate zone | 1 mm | Thinnest |
| Posterior band | 3 mm | Thickest and widest |

The thin intermediate zone between two thicker zones gives flexibility and lets the disk alter shape from concave to convex during forward movement.

**Attachments**

- Medially and laterally: blends with the capsule, attached to the medial and lateral poles of the condyle.
- Anteriorly: articular eminence above, articular margin of the condyle below; also confluent with the capsule and the fascia of the **superior head of the lateral pterygoid**.
- Posteriorly: posterior wall of the glenoid fossa above and distal aspect of the condylar neck below: the **posterior bilaminar zone or retrodiskal tissue**."""),
            ("Histology, Functions and the Bilaminar Zone", """(`OMS Reference` [p354])

- A meshwork of firmly woven **avascular** fibrous connective tissue, **non-innervated** except possibly at the periphery; the collagen gives flexibility.
- **Functions:** transmits forces from the condyle to the eminence; promotes lubrication, energy absorption and joint range of motion; main **shock absorber**, letting the bones move with minimum friction and heat; the pliable disk helps stabilise the condyle against the eminence.
- The disk has **very little potential for repair** after insult.

**Bilaminar zone:** two strata of fibres with loose areolar tissue between them.

| Stratum | Attachment | Composition and role |
|---|---|---|
| **Superior** | Tympanic plate | Elastin rather than collagen, with fat and blood vessels; allows the disk to translate forward with the condyle |
| **Inferior** | Posterior surface of the condyle | Fairly compact, inelastic sheets of collagen |

- The posterior attachment is **richly innervated by the auriculotemporal nerve** and richly vascular; histologically it is **not designed for loading**.
- **Vascular knee (genu vasculosa):** the very vascular region above the posterosuperior condyle, anterior to the bilaminar zone.
- The anterior extension of the disk at its attachment to the superior belly of the lateral pterygoid is also vascular."""),
        ],
        [("Upper versus Lower Joint Compartment", ["Feature", "Upper (temporodiskal)", "Lower (condylodiskal)"],
          [["Boundaries", "Disk and glenoid fossa", "Condyle and disk"], ["Volume", "about 1.2 mL", "about 0.9 mL"],
           ["Movement", "Translation", "Rotation with slight translation"], ["Reinforcement", "Larger, less reinforced", "Smaller, tightly reinforced"]])],
        "sagittal section of the TMJ showing glenoid fossa, articular eminence, condyle, anterior, intermediate and posterior bands of the disk, both joint compartments, bilaminar zone, capsule, lateral pterygoid and external auditory meatus.",
        [
            ("Define the temporomandibular joint.", "Articulation between the squamous temporal bone and the head of the mandibular condyle (OMS Reference [p351])."),
            ("Why is it called a complex joint?", "Two synovial joints, each with an intracapsular disk, which function in coordination (p351)."),
            ("What separates the fossa from the external auditory canal?", "The tympanic plate, behind the postglenoid tubercle (p352)."),
            ("Mediolateral and anteroposterior size of the condyle?", "13 to 25 mm and 5.5 to 16 mm (p352)."),
            ("Commonest condylar shape?", "Slightly convex superiorly, 58% (p352)."),
            ("What covers the articular surface of the condyle?", "Fibrocartilage, not hyaline cartilage (p352)."),
            ("Where is the growth centre of the condyle?", "Hyaline cartilage beneath the articular surface, the proliferative zone (p355)."),
            ("Which is the check ligament?", "Lateral temporomandibular ligament (p353)."),
            ("Sphenomandibular ligament is a remnant of?", "Meckel's cartilage (p353)."),
            ("Shape of the disk according to Rees?", "Jockey's cap (p354)."),
            ("Thickness of the three zones?", "Anterior 2 mm, intermediate 1 mm, posterior 3 mm (p354)."),
            ("Volume of the joint spaces?", "Upper 1.2 mL, lower 0.9 mL (p354)."),
            ("What is the genu vasculosa?", "The vascular knee above the posterosuperior condyle, anterior to the bilaminar zone (p354)."),
            ("Chief constituent of synovial fluid?", "Highly polymerised hyaluronic acid (p355)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "tmj_ch22_nerve_supply_movements_features",
        "TMJ: Blood Supply, Nerve Supply, Movements and Distinctive Features",
        "10 min read",
        [
            "Nerve supply is from the mandibular nerve: auriculotemporal (largest), masseteric and a branch of the posterior deep temporal (OMS Reference, p355).",
            "Ginglymodiarthrodial joint: rotation in the lower space, translation of the condyle-disk complex in the upper space (p356).",
            "Opening is dominated by the digastric with the lateral pterygoid as trigger; closure by masseter, medial pterygoid and temporalis (p356).",
            "Retrusion is by the posterior fibres of temporalis; protrusion needs equal simultaneous contraction of both pterygoids (p356).",
            "Classified as a complex, multiaxial, synovial, bicondylar, ginglymodiarthrodial joint, and the only joint with a rigid end point of closure (p356-p357).",
        ],
        "The lower compartment rotates and the upper compartment translates: every question on clicking, locking and dislocation starts from that one sentence.",
        (
            ["Describe the movements of the temporomandibular joint and the muscles producing each movement.",
             "Why is the temporomandibular joint a unique joint? Describe its blood and nerve supply."],
            ["Nerve supply of the TMJ.", "Blood supply of the TMJ.", "Ginglymodiarthrodial joint.", "Disk movement during mouth opening."],
            ["Largest nerve to the TMJ?", "Muscle that triggers opening?", "What limits disk movement at full opening?", "Why is the TMJ surfaced with fibrocartilage?"],
        ),
        [
            ("Blood Supply", """(`OMS Reference` [p355])

| Region | Source |
|---|---|
| Lateral aspect | Superficial temporal branch of the external carotid artery |
| Deep and posterior retrodiskal capsule (rich supply) | Deep auricular, posterior auricular and masseteric branches of the internal maxillary artery |
| Head of condyle | Vessels of the lateral pterygoid muscle, penetrating numerous nutrient foramina |

The **venous pattern** is more diffuse, forming a plentiful plexus all around the capsule."""),
            ("Nerve Supply", """(`OMS Reference` [p355])

The **mandibular nerve** (third division of the fifth cranial nerve) sends three branches to the capsule.

1. **Auriculotemporal nerve**, the largest: posterior, medial and lateral parts of the joint.
2. **Masseteric nerve.**
3. A branch from the **posterior deep temporal nerve:** anterior parts of the joint."""),
            ("Range and Determinants of Movement", """(`OMS Reference` [p355-p356])

The mandible can be **depressed, elevated, protruded or retruded**, and lateral excursions can be carried out. Normal patterns vary between individuals because of:

- Condylar head size, shape and inclination.
- Glenoid fossa depth and angulation.
- Articular eminence height and inclination.
- Length and laxity of the ligaments of the capsule.
- Degenerative joint disease from local causes or systemic disease.
- Strength, length, position and tonicity of the muscles of mastication and suprahyoid muscles.
- Neuromuscular control: afferent proprioceptor and efferent motor impulses through the fifth and seventh cranial nerves can be affected by stimuli from the hypothalamic nuclei to the cerebral cortex, and vary with the patient's emotional state."""),
            ("Ginglymoid and Diarthrodial Movement", """(`OMS Reference` [p356])

It is a **ginglymus, diarthrodial** joint: capable of rotating around more than one axis, of hinge or rotatory movement (ginglymoid) and of gliding or translatory movement (diarthrodial). Some vertical motion is possible; alternate action of the two joints allows lateral motion, and the combination of all allows **circumduction**.

- **Lower joint space** (condyle and disk): rotation and some slight translation.
- **Upper joint space:** translation of the condyle-disk complex.
- The **collateral ligaments** attach the disk to the condyle medially and laterally; they allow anteroposterior rotation of the disk on the condyle and restrict medial and lateral movement.
- **At rest** the condyle articulates on the **intermediate zone** of the disk, held by constant interarticular pressure from the elevator muscles."""),
            ("Sequence of Opening and Closing", """(`OMS Reference` [p356])

**Opening**

1. The condyle-disk complex translates down the articular eminence while the disk **rotates posteriorly** on the condyle.
2. The **superior retrodiskal lamina** (loose connective tissue and elastic fibres) lets the complex translate forward without damaging the retrodiskal tissues.
3. At full opening the superior retrodiskal tissue is fully stretched and exerts a **posterior retractive force** on the disk, limiting further sliding; the superior head of the lateral pterygoid contracts at the same time.
4. Further gliding and hinging brings the condyles into contact with the most anterior parts of the disks.

**Closing:** the movements are reversed. Each head glides back and hinges on its disk while the lateral pterygoid relaxes, letting the disk glide back and up into the fossa.

The disk and condyle move together because of **disk morphology** and **intra-articular pressure**; a change in either can alter condyle-disk movement and lead to dysfunction."""),
            ("Muscles Producing Each Movement", """(`OMS Reference` [p356])

Muscle tone coordinates jaw movement; abnormal contraction of any one muscle disrupts it. The muscles of mastication (medial and lateral pterygoid, masseter, buccinator, mylohyoid, temporalis and anterior belly of digastric) are assisted by the suprahyoid and digastric muscles, especially in opening. The tongue (hypoglossal nerve) also affects jaw movement.

| Movement | Muscles |
|---|---|
| **Opening (depression)** | Digastric dominates, assisted by suprahyoid, sternohyoid and geniohyoid; lateral pterygoid is believed to be the **"trigger"**, pulling the condyle down and forward on the eminence |
| **Closure (elevation)** | Simultaneous contraction of masseter, medial pterygoid and temporalis |
| **Protrusion** | Equal and simultaneous contracture of lateral and medial pterygoids |
| **Retrusion** | Posterior fibres of temporalis, assisted by middle and deep masseter, digastric and geniohyoid |
| **Lateral movements** | Unilateral contracture of medial and lateral pterygoid of each side, acting alternately |"""),
            ("Distinctive Characteristics of the TMJ", """(`OMS Reference` [p356-p357])

The TMJ is classified as a **complex, multiaxial, synovial, bicondylar, ginglymodiarthrodial** joint.

- Articular surfaces are covered by **avascular fibrocartilage**, not hyaline cartilage (attributed to the membranous ossification of the mandible, temporal bone and clavicle; the clavicular end of the sternoclavicular joint is also so covered).
- Right and left articulations are connected by the mandible, so movements are coupled: movement of one directly affects the other.
- The mandible is stabilised by **three functionally linked articulations:** the dentition and the two TMJs; any discrepancy of the dentition affects TMJ movement.
- Function depends on a delicate neuromuscular balance.
- It is the **only joint with a rigid end point of closure**, produced by tooth contact.
- It is close to the upper cervical spine; cervical spine, TMJ and occlusion are functionally interrelated.
- It is a **regional adaptive growth centre** for the mandible and middle third of the face, responding to the "functional matrix" of masticatory muscle and soft tissue. Restricted soft tissue stimulus (trauma, infection, congenital neuromuscular anomaly) restricts condylar growth and facial development."""),
            ("How the TMJ Differs from Other Joints in Surgery", """(`OMS Reference` [p357])

The clinician must recognise these differences when contemplating corrective or replacement surgery.

- Functional stresses on the TMJ are more subtle than on most joints, but are easily modified by extraneous factors and are more influential in determining the shape of the articular elements.
- Reconstruction of many other joints is often impossible without alloplasts; this is **not** true of the TMJ.
- The TMJ is more intimately related to vital structures than any other articulation (except portions of the vertebral column)."""),
        ],
        [("Opening versus Closing", ["Feature", "Opening", "Closing"],
          [["Disk on condyle", "Rotates posteriorly", "Glides back and up into the fossa"],
           ["Main muscles", "Digastric, lateral pterygoid", "Masseter, medial pterygoid, temporalis"],
           ["Retrodiskal lamina", "Stretched, retracts the disk", "Relaxed"]])],
        "three-position diagram of condyle and disk (closed, half open, fully open) with rotation in the lower space, translation in the upper space and stretch of the superior retrodiskal lamina.",
        [
            ("Largest nerve supplying the TMJ?", "Auriculotemporal nerve (OMS Reference [p355])."),
            ("Other nerves to the joint?", "Masseteric and a branch of the posterior deep temporal (p355)."),
            ("Arterial supply of the lateral aspect?", "Superficial temporal artery (p355)."),
            ("Which arteries supply the retrodiskal capsule?", "Deep auricular, posterior auricular and masseteric (p355)."),
            ("What movement occurs in the lower space?", "Rotation and slight translation (p356)."),
            ("What movement occurs in the upper space?", "Translation of the condyle-disk complex (p356)."),
            ("Where does the condyle rest on the disk?", "On the intermediate zone (p356)."),
            ("Muscle believed to trigger opening?", "Lateral pterygoid (p356)."),
            ("Muscles of closure?", "Masseter, medial pterygoid and temporalis (p356)."),
            ("Muscle of retrusion?", "Posterior fibres of temporalis (p356)."),
            ("What limits forward sliding of the disk at full opening?", "Posterior retractive force of the stretched superior retrodiskal tissue (p356)."),
            ("Which joint has a rigid end point of closure?", "Only the TMJ, because of tooth contact (p357)."),
            ("Full classification of the joint?", "Complex, multiaxial, synovial, bicondylar, ginglymodiarthrodial (p356)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "tmj_ch22_disorders_classification_trismus",
        "Classification of Temporomandibular Joint Disorders and Trismus",
        "8 min read",
        [
            "TMJ disorders are intra-articular (intrinsic) or extra-articular (extrinsic) in origin (OMS Reference, p357).",
            "Extrinsic: masticatory muscle disorders (splinting, MPD syndrome, myositis) and problems from extrinsic trauma (p357).",
            "Trismus is restriction of normal mouth opening from extra-articular causes; it is also called false ankylosis (p357).",
            "Classic iatrogenic trismus follows inferior alveolar nerve block: medial pterygoid hematoma and fibrosis, usually resolving in 1 to 2 weeks (p358).",
            "Intrinsic: trauma, internal disk displacement, arthritis, developmental defects, ankylosis and neoplasms (p358).",
        ],
        "When the mouth will not open, first decide whether the cause is outside the capsule (trismus, false ankylosis) or inside it (true ankylosis, disk, fracture).",
        (
            ["Classify temporomandibular joint disorders. Define trismus and discuss its causes."],
            ["Trismus.", "Extra-articular disorders of the TMJ.", "Intrinsic disorders of the TMJ.", "Trismus after inferior alveolar nerve block."],
            ["Define trismus.", "What is false ankylosis?", "What is trismus hystericus?", "Name a drug that causes trismus."],
        ),
        [
            ("Basis of Classification", """(`OMS Reference` [p357])

1. **Intra-articular origin, or intrinsic disorders:** conditions existing within the confines of the joint capsule.
2. **Extra-articular origin, or extrinsic disorders:** factors not directly associated with the TMJ.

```
TMJ disorders
  Extrinsic (outside the capsule)
    Masticatory muscle disorders
    Problems from extrinsic trauma
  Intrinsic (inside the capsule)
    Trauma, disk displacement, arthritis,
    developmental defects, ankylosis, neoplasms
```"""),
            ("Disorders due to Extrinsic Factors", """(`OMS Reference` [p357])

**Masticatory muscle disorders**

- Protective muscle splinting.
- Masticatory muscle spasm (MPD syndrome).
- Masticatory muscle inflammation (myositis).

**Problems that result from extrinsic trauma**

- Traumatic arthritis.
- Fracture.
- Internal disk derangement.
- Myositis, myospasm.
- Tendonitis.
- Contracture of elevator muscle (myofibrotic contractures).

Because of these extra-articular factors, the function of the TMJ may be hampered."""),
            ("Trismus: Definition", """(`OMS Reference` [p357])

> **Trismus:** "Whenever, there is a restriction of normal oral opening or inability to open the mouth fully, the term trismus is used." (`OMS Reference` [p357])

It is brought about by extra-articular causes and is also labelled **false ankylosis**.

> **Trismus:** "is also defined as a condition in which muscle spasm or contracture prevents opening of the mouth (due to infection or other conditions which alter muscle structure)." (`OMS Reference` [p357])"""),
            ("Causes of Trismus", """(`OMS Reference` [p357-p358])

| Cause | Details |
|---|---|
| **Infection** | Acute odontogenic infection around the joint: pericoronitis, Ludwig's angina, submasseteric and infratemporal abscess; chronic infection of the jaws such as tuberculous osteomyelitis of the ramus or body |
| **Trauma** | Zygomatic arch fracture impinging on the coronoid process; mandibular fracture (pain, tenderness, muscle spasm) |
| **Inflammation** | Myositis or muscular atrophy |
| **Myositis ossificans** | Post-traumatic hematoma within masticatory muscle, especially **masseter**, progressing to ossification and stiffness; confirmed clinically and radiographically |
| **Tetany** | Typical carpopedal spasm with trismus, from **hypocalcemia** |
| **Tetanus** | Lockjaw after acute *Clostridium tetani* infection, with other symptoms, from persistent tonic spasm |
| **Neurological** | Epilepsy, brain tumour, bulbar paralysis, embolic hemorrhage in the medulla oblongata |
| **Psychosomatic (trismus hystericus)** | Extreme fear and anxiety with hysterical fits |
| **Drug induced** | Strychnine poisoning |
| **Mechanical blockage** | Elongation, exostosis, osteoma or osteochondroma of the coronoid process |
| **Extra-articular fibrosis** | Chronic cervicofacial sepsis, post-radiation therapy, ossification of the sphenomandibular ligament, scar bands and burns of face and neck, **oral submucous fibrosis** (progressive trismus) |"""),
            ("Trismus after Inferior Alveolar Nerve Block", """(`OMS Reference` [p358])

A classical clinical example of trismus is seen occasionally after the **inferior alveolar nerve block**.

1. Needle puncture causes bleeding in the **medial pterygoid** muscle.
2. A hematoma forms, followed by fibrosis and trismus.
3. In most cases the hematoma resolves spontaneously and jaw function returns **within a week or two**.
4. In some cases, under sedation or general anesthesia, manipulation with a **jaw stretcher** is needed to break the adhesions and restore function."""),
            ("Disorders due to Intrinsic Factors", """(`OMS Reference` [p358])

| Group | Conditions |
|---|---|
| **Trauma** | Dislocation, subluxation; hemarthrosis; intracapsular and extracapsular fracture |
| **Internal disk displacement** | Anterior displacement with reduction; anterior displacement without reduction |
| **Arthritis** | Osteoarthrosis (degenerative arthritis, osteoarthritis); rheumatoid arthritis; juvenile rheumatoid arthritis; infectious arthritis |
| **Developmental defects** | Condylar agenesis or aplasia (unilateral or bilateral); bifid condyle; condylar hypoplasia; condylar hyperplasia |
| **Ankylosis** | Dealt with in Chapter 23 |
| **Neoplasms, benign** | Osteoma, osteochondroma, chondroma |
| **Neoplasms, malignant** | Chondrosarcoma, fibrosarcoma, synovial sarcoma |"""),
        ],
        [("Trismus versus True Ankylosis", ["Feature", "Trismus", "True ankylosis"],
          [["Site of cause", "Extra-articular", "Within the joint"], ["Other name", "False ankylosis", "Intracapsular ankylosis"],
           ["Typical cause", "Infection, trauma, muscle spasm, fibrosis", "Fusion of the joint surfaces (Ch 23)"]])],
        "classification tree of TMJ disorders split into extrinsic and intrinsic branches with the entries under each.",
        [
            ("Two main groups of TMJ disorders?", "Intra-articular (intrinsic) and extra-articular (extrinsic) (OMS Reference [p357])."),
            ("Define trismus.", "Restriction of normal oral opening or inability to open the mouth fully (p357)."),
            ("Other name for trismus?", "False ankylosis (p357)."),
            ("Three masticatory muscle disorders?", "Protective splinting, muscle spasm (MPD syndrome) and myositis (p357)."),
            ("Infective causes of trismus?", "Pericoronitis, Ludwig's angina, submasseteric and infratemporal abscess (p357)."),
            ("Which fracture blocks the coronoid?", "Zygomatic arch fracture (p357)."),
            ("Commonest muscle for myositis ossificans?", "Masseter (p357)."),
            ("Trismus with carpopedal spasm suggests?", "Tetany from hypocalcemia (p357)."),
            ("Organism of lockjaw?", "Clostridium tetani (p358)."),
            ("Drug-induced trismus?", "Strychnine poisoning (p358)."),
            ("Which muscle is injured in post-block trismus?", "Medial pterygoid (p358)."),
            ("Internal disk displacement types?", "Anterior with reduction and anterior without reduction (p358)."),
            ("Benign tumours of the joint listed?", "Osteoma, osteochondroma, chondroma (p358)."),
        ],
    ),
]
