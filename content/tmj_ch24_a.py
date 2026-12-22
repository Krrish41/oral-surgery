# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 5, Temporomandibular Joint
Chapter 24: Myofascial Pain Dysfunction Syndrome (OMS Reference, PDF pages 394-413), part A

Essay topics in this file:
1. MPDS: definition, history, epidemiology, trigger points and etiopathogenesis
2. Symptoms, history taking and physical examination
3. Radiographic, advanced imaging and psychological evaluation
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.tmj_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "tmj_ch24_mpds_definition_etiology",
        "Myofascial Pain Dysfunction Syndrome: Definition, History, Trigger Points and Etiopathogenesis",
        "14 min read",
        [
            "MPDS is a pain disorder in which unilateral pain is referred from trigger points in myofascial structures to muscles of the head and neck; the pain is constant and dull (OMS Reference, p394).",
            "Costen 1934 (occlusal), Schwartz 1956 (pain dysfunction syndrome), Laskin 1969 (psychophysiologic theory, MPDS) (p394).",
            "At least 30% of the population is affected; female to male 3:1; target group women of 15 to 40 years (p394).",
            "Clinical characteristics: zone of reference, trigger points, occasional associated symptoms, contributing factors (p395).",
            "Etiology is multifactorial: psychologic (central), occlusal (peripheral) and intrinsic joint disorder groups (p395).",
        ],
        "Press the trigger point, watch the patient jump and ask where the pain travels: the zone of reference is often far from the sore spot.",
        (
            ["Define myofascial pain dysfunction syndrome. Discuss its etiology, pathophysiology, clinical features and management."],
            ["Trigger points and jump sign.", "Laskin's theory.", "Role of occlusion in MPDS.", "Parafunctional habits."],
            ["Who coined pain dysfunction syndrome?", "What is Costen's syndrome?", "Female to male ratio?"],
        ),
        [
            ("Introduction and Terminology", """(`OMS Reference` [p394])

- TMJ disorders are among the most misdiagnosed and mistreated maladies in medicine.
- Origin is multifactorial, and part of the confusion comes from not being able to point to exact factors and from the many terms used: **Costen's syndrome, TMJ syndrome, TMJ pain dysfunction syndrome, myofascial pain dysfunction syndrome (MPDS)**.
- The clinician must distinguish the types of TMJ dysfunction, because organic diseases, certain dental conditions and periodontal disease can mimic the symptoms."""),
            ("Definition", """(`OMS Reference` [p394])

> **MPDS:** "The MPDS is a pain disorder, in which unilateral pain is referred from the trigger points in myofascial structures, to the muscles of the head and neck. Pain is constant, dull in nature, in contrast to the sudden sharp, shooting, intermittent pain of neuralgias (chronic pain). But the pain may range from mild to intolerable." (`OMS Reference` [p394])"""),
            ("History of the Concept", """(`OMS Reference` [p394])

| Author | Contribution |
|---|---|
| **Costen (1934)** | First to indicate an **occlusal etiology**: bite overclosure from loss of posterior teeth with ear pain, sinus pain, decreased hearing, tinnitus, dizziness, burning, vertigo and occipital headache (**bite raising era**) |
| **Schwartz (1956)** | Coined TMJ **"pain dysfunction syndrome"**; blamed spasm of masticatory and perimasticatory muscles; noted altered psychologic make up; advocated muscle relaxants and restricted opening |
| **Laskin (1969)** | **Myofascial pain dysfunction syndrome**; **psychophysiologic theory**: stress leads to myospasm (tranquilizers, muscle relaxants) |
| **Mackenzie and Banks, Toller and Poswillo (1975)** | Stressed diagnosis and treatment of **intrinsic joint disorders** (disk surgeries) |

Historically the causes were placed in malocclusion, psychological status or intrinsic joint pathology."""),
            ("Significance and Epidemiology", """(`OMS Reference` [p394])

- Not life threatening, but treatment improves quality of life; painful function disturbs daily activity and body image and can impair emotional stability.
- Patients often run from pillar to post, and are dismissed because nothing shows on radiographs or visual examination.
- **At least 30%** of the population suffers; **female : male 3 : 1**; target group for therapy is **women aged 15 to 40 years**."""),
            ("Clinical Characteristics and Trigger Points", """(`OMS Reference` [p395])

**Clinical characteristics**

- A zone of reference.
- Trigger points in muscles.
- Occasional associated symptoms.
- Presence of contributing factors.

**Trigger points** are localised tender areas within taut bands of skeletal muscle. Stimulated by macrotraumatic and microtraumatic episodes, they refer a characteristic pain pattern to a distant group of muscles, the **zone of reference**. Palpating a trigger point gives a positive **"jump sign"**."""),
            ("Etiology: the Vicious Cycle", """(`OMS Reference` [p395])

Contributing factors form a vicious cycle; the starting point is hard to identify.

- Muscular hyperfunction.
- Physical disorders.
- Injuries to the tissues.
- Parafunctional habits.
- Disuse.
- Nutritional problems.
- Physiological stress.
- Sleep disturbances.

**Major groups of theories:** psychologic or **central** etiology; occlusal or **peripheral** etiology; and, more recently, **intrinsic joint disorder** etiology."""),
            ("Psychogenic Cause and Parafunctional Habits", """(`OMS Reference` [p395])

- Some psychologically unbalanced individuals perpetuate muscular disturbance by unusual habits, leading to occlusal disharmony that affects the joints.
- Muscle spasm causes **muscle fatigue**, believed related to persistent, psychologically motivated, tension relieving oral habits.
- Under emotional stress the skeletal musculature shows general sustained **hyperfunction**, making neurotic contraction and fatigue likely.

**Persistent tension relieving oral habits:** pipe smoking; sleeping on the stomach with the mandible supported by the forearm; clenching; grinding (bruxism); lip licking; jaw thrusting; nail biting; tongue thrusting; pencil or pen biting; constant chewing of tobacco or chewing gum.

**Sleep disturbances** under stress aggravate the problem and the habits through irritability."""),
            ("Occlusal Disharmony", """(`OMS Reference` [p395])

| Type | Cause |
|---|---|
| **Inherent** | Developmental deformities; gross occlusal discrepancy causes TMJ disorder through constant microtrauma |
| **Acquired** | Failure to replace lost teeth for a long period, causing drifting and occlusal imbalance |
| **Iatrogenic** | Faulty restorations with high points; unbalanced vertical dimension in dentures |

- Faulty occlusion leads to muscle spasm and changes TMJ physiodynamics, giving pain.
- **Loss of vertical dimension or deep bite shifts the condyles posteriorly**, impinging on the sensitive **bilaminar zone** and causing constant pain.
- All these lead to micro or macrotrauma and then muscle spasm."""),
            ("Pathophysiology of the Pain", """(`OMS Reference` [p395])

1. Micro or macrotrauma injures the musculoskeletal system.
2. Sensory input from the injured area increases muscle tone to stabilise the part.
3. Hypertonicity leads to muscle fatigue and accumulation of **lactic acid, prostaglandins, bradykinins, histamine and leukotrienes**.
4. These mediators **lower the threshold of pain receptors** to mechanical and chemical stimuli, producing MPDS.
5. Chronic pain often has a psychogenic component that modifies the reaction to pain and complicates treatment."""),
        ],
        [("MPDS Pain versus Neuralgia Pain", ["Feature", "MPDS", "Neuralgia"],
          [["Character", "Constant, dull", "Sudden, sharp, shooting"], ["Timing", "Continuous (chronic)", "Intermittent"],
           ["Source", "Trigger points in muscle", "Nerve"]])],
        "vicious cycle diagram: stress and habits or occlusal fault, muscle hyperactivity, fatigue, chemical mediators, pain, more spasm; with a muscle showing a trigger point and zone of reference.",
        [
            ("Who gave the occlusal etiology?", "Costen, 1934 (OMS Reference [p394])."),
            ("Who coined pain dysfunction syndrome?", "Schwartz, 1956 (p394)."),
            ("Who proposed the psychophysiologic theory?", "Laskin, 1969 (p394)."),
            ("Who stressed intrinsic joint disorders?", "Mackenzie and Banks, Toller and Poswillo, 1975 (p394)."),
            ("Prevalence and sex ratio?", "At least 30%, female to male 3 to 1 (p394)."),
            ("Age group?", "Women of 15 to 40 years (p394)."),
            ("Define a trigger point.", "Localised tender area in a taut muscle band that refers pain (p395)."),
            ("Jump sign is?", "Response to palpation of a trigger point (p395)."),
            ("Three etiological groups?", "Central, peripheral and intrinsic joint (p395)."),
            ("Name three parafunctional habits.", "Bruxism, clenching, nail biting (p395)."),
            ("Types of occlusal disharmony?", "Inherent, acquired, iatrogenic (p395)."),
            ("Effect of loss of vertical dimension?", "Condyles shift back onto the bilaminar zone (p395)."),
            ("Chemical mediators of pain?", "Lactic acid, prostaglandins, bradykinin, histamine, leukotrienes (p395)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "tmj_ch24_symptoms_history_examination",
        "MPDS: Symptoms, History Taking and Physical Examination of the Masticatory System",
        "15 min read",
        [
            "Cardinal symptoms: unexplained pain about head or neck, limited jaw motion, joint noises and tenderness of masticatory muscles, with no recent history of trauma, infection, ear, joint or sinus disease (OMS Reference, p396).",
            "Normal vertical range of motion is 40 to 50 mm; protrusion 10 mm; lateral excursion about 10 mm (p397).",
            "Early deviation on opening is lateral pterygoid spasm on the side deviated towards; gradual deviation is muscle imbalance (p397).",
            "Muscles are palpated bilaterally with firm gentle pressure for 1 to 2 minutes (p398).",
            "Seven R's of occlusal rehabilitation: remove, reshape, reposition, restore, replace, reconstruct, regulate (p396).",
        ],
        "A complete standardised history is probably the most useful diagnostic aid in this disorder.",
        (
            ["Describe the clinical examination of a patient with temporomandibular pain and dysfunction."],
            ["Symptoms of MPDS.", "Examination of muscles of mastication.", "Range of motion of the mandible.", "The seven R's of occlusal rehabilitation."],
            ["Cardinal symptoms of MPDS?", "Normal mouth opening?", "What do AROM and PROM stand for?"],
        ),
        [
            ("Symptoms", """(`OMS Reference` [p395-p396])

MPDS has varied symptoms: one patient may have all of them, another only one.

**Table 24.1: Symptoms of MPDS** `[p396]`

**Cardinal symptoms**

- Pain or discomfort of unexplained nature, anywhere about the head or neck.
- Limitation of motion of the jaw.
- Joint noises: grating, clicking, snapping and so on.
- Tenderness to palpation of the muscles of mastication.
- With a **negative** recent history of trauma, infection, ear, joint or maxillary sinus pathosis.

**Associated symptoms**

| Neurologic | Gastrointestinal | Musculoskeletal | Otologic |
|---|---|---|---|
| Tingling, numbness, blurred vision, twitches, trembling, lacrimation | Nausea, vomiting, diarrhea, constipation, indigestion, dry mouth | Fatigue, tension, shifting joint pains, tiredness, weakness | Tinnitus, ear pain, dizziness, vertigo, diminished hearing |"""),
            ("History Taking", """(`OMS Reference` [p396])

Let the patient describe the symptoms in detail; accurate diagnosis needs a complete standardised history and examination. Ask about:

- Mode of onset, duration, frequency and quality of pain; site and reference point.
- Time of day at which pain is worst.
- Occupation.
- Sleeping habits.
- Parafunctional habits.
- Previous trauma, prolonged dental work and so on.
- Family or emotional problems.
- Associated symptoms.
- What relieves and what aggravates the pain.

**Table 24.2: Three components of the history**

| Physical | Psychologic | Dental |
|---|---|---|
| General health, nutrition, age, occupation, lifestyle | Ethnic background, social customs, behavior, emotional health, personal annoyances, parafunctional stress relieving habits | Supracontacts, incorrect dynamics, improper vertical dimension |

**Seven R's for occlusal rehabilitation:** Remove (extract); Reshape (grind); Reposition (orthodontics or orthognathic surgery); Restore (conservative dentistry); Replace (prosthesis); Reconstruct (TMJ surgery); Regulate (control habit and symptoms)."""),
            ("Articular Examination: Function and Palpation", """(`OMS Reference` [p396])

Physical examination covers the whole masticatory system with head and neck: **articular, muscular, dental and cervical**.

- Amount of oral opening and the excursions.
- Extent of movement: **ROM** (range of motion), **AROM** (active), **PROM** (passive).
- Palpation for tenderness.
- Grading of click or crepitation.
- Stethoscopic auscultation if needed.

**Palpation technique:** palpate both joints simultaneously with the index finger laterally over the joint and through the external auditory canal, in open and closed movements."""),
            ("Range of Motion, Deviation, Excursions and Clicks", """(`OMS Reference` [p397])

| Parameter | Normal value or interpretation |
|---|---|
| Vertical range of motion (adult) | **40 to 50 mm** |
| Hypomobility without pain | Early indication of pathology; record maximum pain-free movement |
| Early opening deviation | Spasm of the lateral pterygoid on the side towards which it deviates |
| Gradual deviation | Muscle imbalance: stronger opening muscles overpower the opposite weaker ones |
| Protrusive movement | **10 mm** |
| Left and right lateral excursion | about **10 mm**; pain or restriction suggests joint inflammation, muscle dysfunction, anteriorly displaced disk and so on |

**AROM and PROM** separate articular from muscular restriction. As printed: "Limited AROM with pain indicates structural restriction, but PROM tests all inert structures. Restricted movements suggest all contractile elements, i.e. muscle problems" (`OMS Reference` [p397]); AROM tests all anatomic structures.

**Tenderness:** in posterior joint palpation, pain unrelated to closure or lateral palpation may indicate an ear problem or inflammation.

**Click:** note whether early, intermediate or wide-open zone; opening, closing or both; a distinct click or only crepitus and grating. Use a stethoscope and posterior joint palpation."""),
            ("Muscular Examination", """(`OMS Reference` [p398])

Systematic palpation of muscles and tendons is the best way to find subclinical and clinical dysfunction; responsive areas are **trigger points**.

- Palpate **bilaterally and simultaneously** with firm gentle pressure for **1 to 2 minutes**, mainly with the **middle finger** of each hand (adjacent fingers for large areas).

**Uses of palpation:** locate muscle pathology; assess tone; find trigger points; assess temperature change; locate swelling; identify anatomic landmarks.

Follow a set sequence, map the pain pattern precisely, ask whether it is unilateral or bilateral and mild, moderate or severe; note eye wincing or bodily withdrawal; locate the reference zone.

**Resistance tests:** primary muscle disorders respond to maximal resistance. With the head supported and the mouth open a finger breadth, the examiner gradually builds up force to move the jaw while the patient resists; stop if pain appears. A positive response reproduces the original complaint. **Biting tests** also load the muscles and joints."""),
            ("Dental and Cervical Examination", """(`OMS Reference` [p398-p399])

**Dental or occlusal**

- Gross discrepancies, prematurities, interferences.
- Anterior open bite, collapsed bite, cross bite, reduced vertical dimension.
- Attrition, wear facets, mobility, missing teeth.
- Type of malocclusion; skeletal and dentofacial deformity.

**Cervical**

- Palpate neck muscles and check neck range of motion; note posture (TMJ and cervical spine are interrelated).
- Palpate shoulder and neck muscles, which control anteroposterior and lateral head position, with the head inclined forward; look for tender points.
- **Hyoid bone palpation:** ask the patient to swallow; irregular contraction can be noted in breathing, speaking or swallowing (digastric links supra and infrahyoid muscles)."""),
        ],
        [("Early versus Gradual Opening Deviation", ["Feature", "Early", "Gradual"],
          [["Cause", "Lateral pterygoid spasm", "Muscle imbalance"], ["Direction", "Towards the spastic side", "Away from the stronger muscles"]])],
        "jaw movement chart showing straight opening, early deviation and gradual deviation, with normal values 40 to 50 mm, 10 mm and 10 mm.",
        [
            ("Four cardinal symptoms?", "Pain, limitation of motion, joint noises and muscle tenderness (OMS Reference [p396])."),
            ("What history must be negative?", "Trauma, infection, ear, joint or sinus disease (p396)."),
            ("Otologic symptoms?", "Tinnitus, ear pain, dizziness, vertigo, diminished hearing (p396)."),
            ("Three components of history?", "Physical, psychologic, dental (p396)."),
            ("The seven R's?", "Remove, reshape, reposition, restore, replace, reconstruct, regulate (p396)."),
            ("Normal vertical opening?", "40 to 50 mm (p397)."),
            ("Normal protrusion?", "10 mm (p397)."),
            ("Normal lateral excursion?", "About 10 mm (p397)."),
            ("Cause of early deviation?", "Lateral pterygoid spasm on that side (p397)."),
            ("How long is each muscle palpated?", "1 to 2 minutes (p398)."),
            ("Which finger applies main pressure?", "Middle finger (p398)."),
            ("Mouth position in the resistance test?", "Open a finger breadth (p398)."),
            ("Which muscle links supra and infrahyoid groups?", "Digastric (p399)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "tmj_ch24_imaging_psychological_evaluation",
        "MPDS and TMJ Disorders: Radiographs, Advanced Imaging and Psychological Evaluation",
        "9 min read",
        [
            "Radiographs are used judiciously according to signs and symptoms, not as a routine set (OMS Reference, p399).",
            "Transcranial views compare both joints open and closed for internal pathology and condylar range of motion (p400).",
            "Arthrography: 0.3 to 0.6 mL contrast in upper and lower spaces, withdrawn and replaced with 1.0 to 1.5 mL air (p400).",
            "CT gives the most accurate bony assessment; MRI shows the soft tissue disk without ionizing radiation (p400).",
            "Bone scintigraphy: 99Tc, imaged about 3 hours after injection with a gamma camera; SPECT shows hot spots (p400-p401).",
        ],
        "Bone scan sees change earlier than plain film but cannot say what it is: always read it against the history and examination.",
        (
            ["Discuss the investigations used in temporomandibular joint disorders."],
            ["TMJ arthrography.", "Bone scintigraphy.", "Psychological evaluation in MPDS.", "Transcranial radiograph."],
            ["Best imaging for the disk?", "Isotope used in scintigraphy?", "Name three psychological symptoms."],
        ),
        [
            ("Role of Radiographs", """(`OMS Reference` [p399])

Radiographs help diagnose **intra-articular pathology, osseous pathology and soft tissue pathology**. In MPDS they are used judiciously according to signs and symptoms rather than as a routine set."""),
            ("Conventional Views", """(`OMS Reference` [p399-p400])

| View | Use |
|---|---|
| **Panoramic** | Overall screening of both joints together; articular surfaces of condyle and fossa; other osseous deformities; evaluation of both joint spaces |
| **Tomogram** | Removes superimposition for a clear detailed picture |
| **Transcranial** | Compares both joints open and closed; detects internal joint pathology; shows range of motion of the condyle |"""),
            ("Arthrography and Computed Radiography", """(`OMS Reference` [p400])

**TMJ arthrography**

- Double contrast is more useful than single contrast.
- Invasive and uncomfortable; examines soft tissue, especially the disk.
- Inject **0.3 to 0.6 mL** contrast into upper and lower spaces to coat the surfaces, withdraw it, then reinject **1.0 to 1.5 mL air**: a thin coating shows the shape and position of the disk.

**Computed radiography (CR):** uses an imaging plate instead of film; data are stored and processed by computer; assesses soft and hard tissue."""),
            ("CT, MRI, Bone Scintigraphy and SPECT", """(`OMS Reference` [p400-p401])

| Method | Principle and value |
|---|---|
| **CT and MRI** | Noninvasive, superior images of the dense soft tissue disk and hard tissue |
| **MRI** | No ionizing radiation; uses the weak resonance energy from spinning hydrogen nuclei in a strong magnetic field |
| **CT** | Most accurate radiographic assessment of the bony components; acquired in one plane with reconstruction in others |
| **Bone scintigram** | Injection of **99Tc** (gamma emitter concentrated where bone metabolism is active); imaged with a gamma camera about **3 hours** later |
| **SPECT** | Shows active areas ("hot spots"); very sensitive, detects change much earlier than radiographs, but difficult to interpret, so read with history and findings |"""),
            ("Psychological Evaluation", """(`OMS Reference` [p401])

If the patient is apparently depressed, symptoms may be exaggerated. Involve a **psychiatrist** when there is a definite history of a stressful living environment or an emotional personality.

**Psychological symptoms:** frustration, maladaptive behavior, anxiety, pain verbalization, depression, poor sleep, hypochondriasis, poor dietary habits, anger, clenching or bruxism, fear, medication dependencies."""),
        ],
        [("CT versus MRI of the TMJ", ["Feature", "CT", "MRI"],
          [["Best for", "Bony components", "Soft tissue disk"], ["Radiation", "Ionizing", "Non-ionizing"]])],
        "chart matching each imaging method to what it shows: panoramic for screening, transcranial for open and closed movement, arthrography and MRI for the disk, CT for bone, scintigraphy for activity.",
        [
            ("Are routine radiographs ordered in MPDS?", "No, judiciously as symptoms indicate (OMS Reference [p399])."),
            ("View for overall screening?", "Panoramic radiograph (p399)."),
            ("Why tomograms?", "To remove superimposition (p400)."),
            ("View to compare condylar movement?", "Transcranial, open and closed (p400)."),
            ("Contrast volume in arthrography?", "0.3 to 0.6 mL (p400)."),
            ("Air volume in double contrast?", "1.0 to 1.5 mL (p400)."),
            ("Drawback of arthrography?", "Invasive and uncomfortable (p400)."),
            ("What replaces film in CR?", "An imaging plate (p400)."),
            ("MRI signal comes from?", "Hydrogen nuclei (p400)."),
            ("Best method for bone?", "CT (p400)."),
            ("Isotope in bone scan?", "99Tc (p400)."),
            ("Time to imaging?", "About 3 hours (p400)."),
            ("Uptake areas are called?", "Hot spots (p401)."),
            ("Whom to involve for stress history?", "A psychiatrist (p401)."),
        ],
    ),
]
