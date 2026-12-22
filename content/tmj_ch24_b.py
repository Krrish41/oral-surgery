# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 5, Temporomandibular Joint
Chapter 24: Myofascial Pain Dysfunction Syndrome (OMS Reference, PDF pages 394-413), part B

Essay topics in this file:
4. Internal derangement of the TMJ
5. Management of MPDS: blocks, medication, physiotherapy and stress control
6. Intra-articular injection, occlusal splints and arthrocentesis
7. TMJ arthroscopy and surgical treatment
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.tmj_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "tmj_ch24_internal_derangement",
        "Internal Derangement of the TMJ: Disk Displacement with and without Reduction",
        "12 min read",
        [
            "Internal derangement is a disruption inside the TMJ with an abnormal relationship between disk and condyle, fossa and eminence (OMS Reference, p401).",
            "Etiology: microtrauma (bruxism, parafunction, hypermobility) and macrotrauma (p401).",
            "Anteromedial displacement is commonest and prevalence rises with age (p402).",
            "With reduction: reciprocal clicking, louder on opening. Without reduction: closed lock with deviation to the painful side (p402).",
            "Without reduction: limited opening, unilateral, ipsilateral excursion unrestricted (10 to 12 mm), contralateral under 8 mm, joint sounds lost (p402).",
        ],
        "A click that has stopped while the opening has become limited is not improvement: it is the change from reducing to non-reducing disk.",
        (
            ["Define internal derangement of the TMJ. Classify it and describe disk displacement with and without reduction."],
            ["Reciprocal click.", "Closed lock.", "Systemic joint diseases causing internal derangement.", "Stages of internal derangement."],
            ["Define internal derangement.", "Commonest direction of disk displacement?", "Restricted excursion in closed lock?"],
        ),
        [
            ("Definition, Associated Changes and Etiology", """(`OMS Reference` [p401])

> **Internal derangement:** "Internal derangement (ID) is a disruption of the internal aspects of the TMJ, in which an abnormal relationship exists between the disk and the condyle, fossa and articular eminence." (`OMS Reference` [p401])

**Associated changes:** synovitis; intracapsular scarring or adhesions; hemorrhage; fibrocartilaginous metaplasia; dystrophic calcification; osteoarthritis.

**Etiology (multifactorial)**

- **Microtrauma:** overloading from bruxism and other parafunctional habits; joint hypermobility.
- **Macrotrauma:** obvious history of trauma with osseous morphologic change.

Disk displacement may stretch or tear the retrodiscal tissues, which can then degenerate.

**Symptoms:** pain during function; limited oral opening; masticatory and cervical tenderness."""),
            ("Classification", """(`OMS Reference` [p402])

**A. Disk displacement**

- With reduction.
- Without reduction.

**B. Structural incompatibility of the articular surfaces**

- Adhesions.
- Alterations in form.
- Due to systemic joint disorders such as rheumatoid arthritis.

**Anteromedial** displacement is more common; prevalence increases with age. Without derangement the relation of the mid-disk to the condyle stays consistent throughout opening and closing."""),
            ("Anterior Disk Displacement with Reduction", """(`OMS Reference` [p402])

The disk lies anterior to the condylar head, giving pain during translation, with **reciprocal clicking**: a click on opening and a usually less noticeable click on closing. The clicks are not always audible but are felt on posterior joint palpation as the disk slips on and off the condyle.

- **Opening:** as the disk reduces, a click or pop occurs while the posterior part of the disk interferes with translation.
- **Closing:** the reciprocal click occurs as the condyle returns, gliding over the posterior part of the disk."""),
            ("Anterior Disk Displacement without Reduction", """(`OMS Reference` [p402])

A **closed lock:** the disk blocks condylar translation and the patient cannot open fully. On trying to open further there is pain in the affected joint and **deviation to the painful side**, because that side stays locked while the opposite side translates. If chronic, it progresses to **perforation of the disk**.

**Clinical findings** (with a positive history of sudden change in condylar movement)

| No. | Finding |
|---|---|
| 1 | Limited mandibular opening |
| 2 | Unilateral condition: one condyle cannot translate fully |
| 3 | Unrestricted **ipsilateral** eccentric movement, tested by moving the mandible to the affected side (10 to 12 mm normal) |
| 4 | Restricted **contralateral** eccentric movement, less than 8 mm |
| 5 | Loss of joint sounds, with earlier history of clicking |"""),
            ("Stages of Progression", """(`OMS Reference` [p406])

1. **First stage:** clicking with normal maximal mouth opening.
2. **Next stage:** clicking gradually stops with varying restriction of opening (**closed lock**), attributed to a nonreducible anteriorly displaced disk blocking condylar translation."""),
            ("Systemic Joint Diseases Causing Internal Derangement", """(`OMS Reference` [p403])

| Type | Conditions |
|---|---|
| **Degenerative** (articular surface pathology) | Osteoarthritis |
| **Inflammatory** | Rheumatoid arthritis, juvenile rheumatoid arthritis, ankylosing spondylitis, Reiter's syndrome, lupus erythematosus; immune disorders and hereditary factors |
| **Infective arthritis** | Bacterial and viral |"""),
        ],
        [("Disk Displacement with versus without Reduction", ["Feature", "With reduction", "Without reduction"],
          [["Clicking", "Reciprocal, on opening and closing", "Lost; history of clicking"], ["Opening", "Possible", "Limited, closed lock"],
           ["Deviation", "Not described", "Towards the painful side"], ["Contralateral excursion", "Not restricted", "Less than 8 mm"]])],
        "condyle-disk relationship in three rows: normal, anterior displacement with reduction (click on opening and closing) and without reduction (disk bunched in front of the condyle).",
        [
            ("Define internal derangement.", "Disruption with an abnormal relation between disk and condyle, fossa and eminence (OMS Reference [p401])."),
            ("Two kinds of trauma?", "Microtrauma and macrotrauma (p401)."),
            ("Three symptoms?", "Pain in function, limited opening, muscle tenderness (p401)."),
            ("Two forms of disk displacement?", "With and without reduction (p402)."),
            ("Commonest direction?", "Anteromedial (p402)."),
            ("Reciprocal click means?", "Click on opening and again on closing (p402)."),
            ("Which click is louder?", "The opening click (p402)."),
            ("Closed lock is?", "Non-reducing disk blocking translation (p402)."),
            ("Side of deviation in closed lock?", "The painful side (p402)."),
            ("Contralateral movement in closed lock?", "Less than 8 mm (p402)."),
            ("Normal ipsilateral movement?", "10 to 12 mm (p402)."),
            ("End result of chronic closed lock?", "Disk perforation (p402)."),
            ("Inflammatory causes?", "Rheumatoid, juvenile rheumatoid, ankylosing spondylitis, Reiter's, lupus (p403)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "tmj_ch24_management_medical_physiotherapy",
        "Management of MPDS: Objectives, Diagnostic Blocks, Medication, Physiotherapy and Stress Control",
        "16 min read",
        [
            "Definitive therapy always removes the underlying cause (occlusal discrepancy, stress) (OMS Reference, p403).",
            "Muscle injections must not contain a vasoconstrictor: use plain lignocaine or bupivacaine (p403).",
            "Auriculotemporal block: 27 or 26 G needle, 1 cm deep behind the condyle, 1.5 mL; joint pain should ease within 5 minutes (p403).",
            "NSAIDs for 14 to 21 days; muscle relaxants only for short periods (p404).",
            "Moist heat 15 to 20 minutes four times a day; ultrasound 0.7 to 1.0 W per sq cm for 10 minutes on alternate days; ice 20 minutes four times a day (p404).",
        ],
        "Counsel first, relieve pain second: a patient who understands the habit and feels better will accept the rest of the treatment.",
        (
            ["Discuss the management of myofascial pain dysfunction syndrome."],
            ["Physiotherapy in MPDS.", "Drug therapy in MPDS.", "Auriculotemporal nerve block.", "Stress management and biofeedback."],
            ["Why no adrenaline in trigger point injections?", "Frequency of pulse in electrogalvanic stimulation?", "What is TENS?"],
        ),
        [
            ("Objectives of Treatment and Diagnostic Blocks", """(`OMS Reference` [p403])

All theories revolve around **myospasm** of central or peripheral origin. Definitive therapy always involves eliminating the underlying cause.

- Pain is provoked by palpation or functional manipulation, so a **diagnostic local anesthetic injection** is appropriate.
- Blocking a muscle **trigger point** is very helpful when myofascial pain is suspected.
- Anesthetising the TMJ separates true joint pain from other pain.
- **Vasoconstrictor is contraindicated in muscle injections:** use lignocaine without adrenaline, or bupivacaine.
- For TMJ pain give an **auriculotemporal nerve block**, which avoids entering the joint by blocking the nerve before its fibres reach it."""),
            ("Auriculotemporal Nerve Block Technique", """(`OMS Reference` [p403])

1. Prepare the preauricular area aseptically.
2. Insert a **27 or 26 G needle** through the skin just anterior to the junction of the tragus and the ear lobe.
3. Advance behind the posterior aspect of the condyle in an **anteromedial** direction to a depth of **1 cm**.
4. Aspirate, then deposit **1.5 mL**.
5. If the joint is the source, pain goes or decreases **within 5 minutes**."""),
            ("Counselling and First Measures", """(`OMS Reference` [p403])

There is no universal agreement on treatment.

- First counsel and reassure about prognosis and plan symptomatic pain relief; after relief the patient accepts further treatment.
- Explain the nature of myofascial pain from parafunctional habits secondary to stress and anxiety; encourage **behavior modification**.
- Modify diet and give home exercises; initially a **soft diet** with medication."""),
            ("Medications", """(`OMS Reference` [p404])

| Drug | Dose as printed |
|---|---|
| Aspirin | 2 tabs 0.3 to 0.6 g, 4 hourly |
| Piroxicam | 10 to 20 mg, 3 to 4 times a day |
| Ibuprofen | 200 to 600 mg, 3 times a day |
| Pentazocine | 50 mg, 2 to 3 times a day |
| Valium or Librium | 5 to 10 mg, 2 to 3 times a day |
| Methocarbamol | 500 mg, 2 to 3 times a day |
| Amitriptyline | 10 to 25 mg, 3 times a day or at bedtime |

> **Extra, not from the source:** the printed piroxicam frequency does not agree with standard prescribing, in which piroxicam is a long-acting drug given once a day with a usual maximum of 20 mg daily. Check a current formulary before quoting or prescribing it.

- **NSAIDs:** reduce inflammation and pain in muscles and joints, for **14 to 21 days**.
- **Muscle relaxants:** only for short duration, as they cause sedation and addiction: diazepam **2 to 5 mg** or cyclobenzaprine **10 mg** at bedtime for **10 days**, or meprobamate **400 mg TDS for 7 days**.
- **Ethyl chloride spray or intramuscular local anesthetic** in affected muscles, followed by stretch exercises: 2% lignocaine or 0.05% bupivacaine."""),
            ("Physiotherapy: Heat, Ultrasound and Cold", """(`OMS Reference` [p404])

**Heat:** increases local circulation, sedative, lowers muscle tension, raises membrane permeability and metabolism. Superficial or deep: heating lamps, moist or dry pads or packs, hot moist towels for **15 to 20 minutes, 4 times a day**.

**Ultrasound:** produces deep heat; alters blood flow and metabolism; on muscles and joints **0.7 to 1.0 W per sq cm for 10 minutes every alternate day**, by a physiotherapist.

**Cryotherapy:** ice packs **4 times a day for 20 minutes**; cold lowers the skin thermal gradient and interrupts histamine accumulation; sudden cold interrupts spread of pain and raises the cutaneous pain threshold by counter-irritation."""),
            ("Physiotherapy: Massage, Sprays, Currents and Exercise", """(`OMS Reference` [p404])

| Modality | Detail |
|---|---|
| Massage with counter-irritants and vibrators | Firm friction massage gives temporary ischemia then hyperemia; inactivates trigger points |
| Vapocoolant spray | Fluoromethane or ethyl chloride on the painful area for **5 seconds**, then gentle stretching; protect eyes, nose and ears |
| Tetanizing and sinusoidal currents | Fatiguing the muscle helps recover gradual rhythmic movement |
| Electrogalvanic stimulation | Wide range of voltage; improves circulation and excitability without painful heat; **80 cycles per second for 10 minutes** then exercise for **5 minutes** |
| TENS (transcutaneous electrical nerve stimulation) | Interferes with pain sensation in the brain; increases blood flow |
| Active stretch exercises | Open and close **10 times** against resistance as warm up; restores range of motion through flexibility and strength |

Each modality helps reduce pain and increase range of motion along with medication."""),
            ("Stress Management", """(`OMS Reference` [p404])

- Managing daily stress helps restore harmony between muscles and TMJ.
- **Biofeedback** teaches relaxation; the instrument gives audio and visual output so the patient can hear and see increased muscle activity and then relax.
- Also acupressure, acupuncture, yoga, hypnosis, zen therapy, transcendental meditation and deep breathing relaxation."""),
        ],
        [("Heat versus Cold in MPDS", ["Feature", "Heat", "Cryotherapy"],
          [["Schedule", "15-20 min, 4 times a day", "20 min, 4 times a day"], ["Action", "Circulation, relaxation", "Lowers pain, counter-irritation"]])],
        "stepladder of MPDS treatment: counselling and soft diet, drugs, physiotherapy and stress management, splint, injections and arthrocentesis, arthroscopy, open surgery.",
        [
            ("Definitive therapy of MPDS?", "Elimination of the underlying cause (OMS Reference [p403])."),
            ("Vasoconstrictor in muscle injection?", "Contraindicated (p403)."),
            ("Needle for auriculotemporal block?", "27 or 26 G (p403)."),
            ("Depth and volume?", "1 cm and 1.5 mL (p403)."),
            ("First step of treatment?", "Counselling and reassurance (p403)."),
            ("Duration of NSAIDs?", "14 to 21 days (p404)."),
            ("Diazepam bedtime dose?", "2 to 5 mg (p404)."),
            ("Why limit muscle relaxants?", "Sedation and addiction (p404)."),
            ("Heat schedule?", "15 to 20 minutes, four times a day (p404)."),
            ("Ultrasound dose?", "0.7 to 1.0 W per sq cm, 10 minutes, alternate days (p404)."),
            ("Vapocoolant spray time?", "5 seconds (p404)."),
            ("Electrogalvanic pulse rate?", "80 cycles per second (p404)."),
            ("Full form of TENS?", "Transcutaneous electrical nerve stimulation (p404)."),
            ("Instrument that shows muscle activity?", "Biofeedback (p404)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "tmj_ch24_injections_splints_arthrocentesis",
        "TMJ Intra-articular Injection, Occlusal Splints and Arthrocentesis",
        "14 min read",
        [
            "Intra-articular hydrocortisone is not for routine use; selectively once a month (OMS Reference, p404).",
            "Stabilization splint: maxillary acrylic, 12 to 18 hours a day for up to 4 to 6 months, reviewed every 2 weeks (p405).",
            "Relaxation splint: on maxillary incisors, short term up to 4 weeks (p406).",
            "Arthrocentesis lavages the upper joint space with Ringer lactate through two 19 or 18 G needles, up to 200 mL (p407).",
            "80% improve in pain and opening; clicking or grating disappears in at least 50% (p408).",
        ],
        "Arthrocentesis needs no arthroscope: two needles, free outflow like a fountain, and hydrocortisone at the end.",
        (
            ["Describe the technique, indications and advantages of TMJ arthrocentesis."],
            ["Occlusal splints.", "Intra-articular injection of the TMJ.", "Arthrocentesis.", "Stabilization splint."],
            ["Uses of occlusal splints?", "Solution used for lavage?", "Medication after arthrocentesis?"],
        ),
        [
            ("Intra-articular Injections: Indication", """(`OMS Reference` [p404])

- **Hydrocortisone** treats inflammation within the joint; **0.5 cc of 2% lignocaine** can be mixed with it for pain.
- Not for routine use; selectively **once a month** with other supportive and corrective treatment."""),
            ("Intra-articular Injection Technique", """(`OMS Reference` [p404-p405])

1. Prepare the preauricular area aseptically.
2. Ask the patient to open and close while palpating the joint; place a mouth prop between the last posterior teeth to keep the mouth wide open, making the cavity accessible.
3. Use a **2 mL Luer-lok syringe** with **1 mL hydrocortisone and 0.5 mL 2% lignocaine** and a **25 G, 1.5 inch needle**.
4. With the condyle forward, direct the needle **inward, forward and upward** until it strikes the roof of the glenoid fossa at **2 to 3 cm** depth.
5. Withdraw about half a centimetre, aspirate and inject **1 mL slowly into the upper joint cavity**.
6. Redirect further downward and inject the rest into the **lower cavity**.
7. Cover with antibiotic and anti-inflammatory regime."""),
            ("Occlusal Splints: Uses", """(`OMS Reference` [p405-p406])

- Temporarily disengage the teeth.
- Create balanced joint-tooth stabilisation of the mandible.
- Reduce spasm, contracture and hyperactivity of muscles.
- Improve or restore vertical dimension.
- Serve as a safety or protective appliance.

Two types are mostly used; both are **removed while eating**."""),
            ("Stabilization and Relaxation Splints", """(`OMS Reference` [p405-p406])

**Stabilization splint**

- Used **12 to 18 hours** a day for up to **4 to 6 months**.
- Acrylic, on the maxillary teeth covering occlusal and incisal surfaces; like a Hawley plate with occlusal coverage.
- A **flat platform perpendicular to the mandibular incisors** disengages the teeth and relaxes the muscles.
- Recall at **2 week** intervals until occlusion is stable and muscles are free of tenderness; if no relief by **3 months**, re-evaluate the diagnosis.
- Reduces load on the retrodiscal area, relieving pain; can remove occlusal interferences associated with bruxism.
- Prefabricated resilient splints are available against trauma or bruxing forces.

**Relaxation splint:** disengages teeth for a short period (up to **4 weeks**); made over the maxillary incisors with a platform that disengages the mandibular anteriors."""),
            ("Arthrocentesis: Rationale, Objectives and Indication", """(`OMS Reference` [p406-p407])

Arthrocentesis (lavage or irrigation of the upper joint cavity) is a simple treatment for limited opening with severe pain. Earlier, closed lock was treated conservatively and then by surgical contouring and repositioning of the disk; later arthroscopic lysis and lavage and hydraulic pressure in the upper compartment proved effective. Simple arthrocentesis needs no arthroscope.

**Objectives:** improve disk mobility; eliminate joint inflammation; remove resistance to condylar translation and return to normal function; early physiotherapy; eliminate pain.

**Indication:** all patients refractory to conservative treatment (medication, bite appliance, physiotherapy and joint manipulation)."""),
            ("Arthrocentesis: Step by Step", """(`OMS Reference` [p407])

1. Patient supine, head turned; prepare the preauricular area.
2. Palpate movements with the index finger and mark two points over the **articular fossa** and the **eminence**.
3. Auriculotemporal block with **0.5 mL of 2% lignocaine**.
4. Ensure the mouth is fully stretched open with a **mouth prop** for the whole procedure.
5. Insert a **19 or 18 G, 1.5 inch needle** into the superior compartment at the posterior mark, about **1 inch** deep, and stabilise it.
6. Insert a second needle at the eminence mark.
7. Fill a **10 cc** syringe with **Ringer lactate**, connect to the first needle and distend the space; fluid should flow freely from the second needle **like a fountain**; adjust needles until it does.
8. Outflow is first blood tinged or turbid, then clear as up to **200 mL** is passed.
9. At the end inject **1 mL hydrocortisone**, then remove the needles."""),
            ("Hypothesis, Aftercare, Results and Advantages", """(`OMS Reference` [p407-p408])

**Hypothesis:** lavage washes out **prostaglandin E2 and leukotriene B**. Synovitis may make the disk adhere to the fossa (increased synovial fluid viscosity or a vacuum effect); distension lets the disk slide and restores maximal mouth opening.

**Aftercare:** **naproxen sodium 275 mg** three times daily and **diazepam 2.5 to 5 mg** at bedtime for **2 weeks**, with a night bite appliance; soft diet; physiotherapy from the next day. Can be repeated at **1 week** intervals at least **3 to 4 times**.

**Results:** **80%** improve in pain, opening; clicking or grating disappears in at least **50%**.

**Advantages:** simple; minimum armamentarium; less invasive; inexpensive; highly effective; therapeutic benefit."""),
        ],
        [("Stabilization versus Relaxation Splint", ["Feature", "Stabilization", "Relaxation"],
          [["Coverage", "All maxillary occlusal and incisal surfaces", "Maxillary incisors"], ["Wear", "12-18 hours a day", "Short term"],
           ["Duration", "Up to 4-6 months", "Up to 4 weeks"]])],
        "arthrocentesis set-up with two needles in the upper joint space at the fossa and eminence marks, syringe of Ringer lactate, inflow and outflow arrows.",
        [
            ("Is intra-articular steroid routine?", "No, selectively once a month (OMS Reference [p404])."),
            ("Needle for intra-articular injection?", "25 G, 1.5 inch (p405)."),
            ("Depth to the fossa roof?", "2 to 3 cm (p405)."),
            ("Which space is injected first?", "Upper joint cavity (p405)."),
            ("Daily wear of stabilization splint?", "12 to 18 hours (p405)."),
            ("When to re-evaluate diagnosis?", "No relief after 3 months (p405)."),
            ("Duration of relaxation splint?", "Up to 4 weeks (p406)."),
            ("Indication for arthrocentesis?", "Failure of conservative treatment (p407)."),
            ("Lavage solution?", "Ringer lactate (p407)."),
            ("Lavage volume?", "Up to 200 mL (p407)."),
            ("Drug instilled at the end?", "1 mL hydrocortisone (p407)."),
            ("Mediators washed out?", "Prostaglandin E2 and leukotriene B (p407)."),
            ("Postoperative NSAID?", "Naproxen sodium 275 mg three times daily (p408)."),
            ("Success figure?", "80% improvement in pain and opening (p408)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "tmj_ch24_arthroscopy_surgical_treatment",
        "TMJ Arthroscopy and Surgical Treatment of Temporomandibular Joint Dysfunction",
        "18 min read",
        [
            "Arthroscopy was popularised by Ohnishi in 1975 with a 1.7 mm needle arthroscope (OMS Reference, p408).",
            "First puncture: 10 mm anterior to the tragus and 2 mm below the canthus-tragus line; second: 20 mm anterior and 10 mm below (p410).",
            "Single puncture is for diagnosis; double puncture allows anterior space examination, lavage and surgery (p410-p411).",
            "Surgery is only for failure of all noninvasive conservative therapy; open surgery was introduced by Humphrey in 1956 (p412).",
            "Condylectomy gave mixed results with open bite, malocclusion and deviation (p413).",
        ],
        "Palpate the superficial temporal artery before the first puncture: the entry point lies right beside it.",
        (
            ["Describe TMJ arthroscopy: indications, contraindications, armamentarium, technique and complications."],
            ["Arthroscopic anatomy of the TMJ.", "Puncture points in arthroscopy.", "Surgical treatment of TMJ dysfunction.", "Disk surgery."],
            ["Who popularised TMJ arthroscopy?", "Diameter of arthroscope?", "Name two contraindications."],
        ),
        [
            ("Arthroscopy: Definition, Types, Selection and Contraindications", """(`OMS Reference` [p408])

> **TMJ arthroscopy:** "Temporomandibular joint arthroscopy consists of the insertion of a especially designed fiberoptic endoscope into a joint compartment for observation (diagnostic) and therapeutic purpose." (`OMS Reference` [p408])

Popularised by **Ohnishi (1975)** with a **1.7 mm** needle type arthroscope.

**Techniques:** single puncture (basic diagnostic); double puncture (therapeutic and surgical).

**Patient selection** (after all conservative methods fail): disk dysfunction; osteoarthrosis; synovial disease; hypomobility from disk problems; hypermobility with severe pain.

**Contraindications:** regional infection; tumor; usual medical contraindications to surgery."""),
            ("Instrumentation and Sterilization", """(`OMS Reference` [p408])

| Group | Items |
|---|---|
| Optical | Arthroscope 1.7 to 2 mm; fiberoptic light source and cables; video camera and cable; monitor; video recorder |
| Percutaneous puncture | Two cannulas; sharp trocar; blunt obturator |
| Hand instruments | Biopsy forceps (synovium or fibrocartilage); biopsy scissors (adhesions); curved blunt probe |
| Irrigation | Ringer lactate; IV delivery system with two connecting tubings; two 3-way stopcocks; Luer-Lok syringe |

**Sterilization:** arthroscope by ethylene oxide, formalin chamber or chemical sterilization; non-optical parts and accessories autoclaved."""),
            ("Anesthesia, Position and Marking", """(`OMS Reference` [p408, p410])

- **Anesthesia:** local with or without sedation for diagnosis; **general anesthesia** for therapeutic or surgical work.
- **Position:** dorsal supine, head rotated with affected side up; monitor, camera control and light source placed for direct view.
- **Distraction:** assistant's padded thumb on the lower molar occlusal surfaces, fingers along the lower border; maintain with a mouth prop.

**Marking** `[p410]`

1. Draw a line from the **mid-tragus to the lateral canthus**.
2. **First point:** **10 mm anterior** to the tragus, **2 mm inferior** to the line: maximum concavity of the glenoid fossa (check the superficial temporal artery pulse).
3. **Second point:** **20 mm anterior** to mid-tragus, **10 mm below** the line: peak of the eminence, for double puncture.

**Joint injection:** about **1 to 3 cc** local anesthetic with adrenaline into the superior space with an **18 or 19 G, 1.5 inch** needle, from inferior, posterior and lateral, aiming at the middle of the posterior slope of the eminence: anesthesia, hemostasis and distension."""),
            ("Single Puncture Technique", """(`OMS Reference` [p410-p411])

1. Sharp trocar in cannula, inserted at the first mark.
2. Keep perpendicular to the skin, directed **anterosuperiorly at 10 degrees** to the horizontal, aiming at the roof of the fossa; depth about **5 to 10 mm**.
3. When resistance ceases, withdraw the trocar, insert the blunt obturator and advance to the centre of the joint; average depth **25 to 45 mm**.
4. Remove the obturator; note backflow.
5. Lavage with **20 to 25 cc Ringer lactate** to clear blood and debris.
6. Insert the arthroscope and examine **from known to unknown:** identify a structure for orientation, then rotate, move forward and back and side to side."""),
            ("Double Puncture Technique, Instruments and Uses", """(`OMS Reference` [p411])

A second entry at the second mark takes the arthroscope, operating instruments or an outflow cannula; it allows examination of the anterior space and lavage without much extravasation. An operating arthroscope has a double channel sheath for instruments under direct vision.

**Surgical hand instruments:** probe (palpating and hooking disk, walls, loose bodies); knives (adhesions); YAG laser (burn, coagulate, vaporise); forceps (loose bodies, biopsy); motorised intra-articular shaver with suction; suturing needle (disk, synovium).

**Uses:** lavage (arthrocentesis); lysis of adhesions; improving disk mobility; sclerotherapy or disk suturing for hypermobility; retrodiscal cauterization; shaving of articular surfaces; biopsy; photographic or video documentation."""),
            ("Complications and Drawbacks", """(`OMS Reference` [p411])

- Inadequate findings.
- Costly equipment.
- Otologic: complete or sensory hearing loss and severe vertigo.
- Facial paralysis.
- Instrument breakage.
- Iatrogenic damage to the disk."""),
            ("Arthroscopic Anatomy and Postoperative Care", """(`OMS Reference` [p411-p412])

Place the scope at maximum permissible depth and withdraw gradually; horizontal sweeping shows the disk; an angled scope rotates through 360 degrees.

| Structure | Normal appearance |
|---|---|
| Synovium | Soft, folded, translucent; capillaries in a spider web pattern; a red-white line marks its junction with the disk |
| Disk | Milky white, smooth |
| Articular eminence | Rounded protuberance with highly reflective white fibrocartilage; colour and texture change in degeneration |
| Glenoid fossa | Round, concave, same fibrocartilage; bone is not seen; gray or brown denuded bone is pathological |

**Zones:** (1) anterior: synovium, anterior slope of eminence, anterior disk; (2) intermediate (avascular): cartilage of eminence and meniscus; (3) posterior: synovium and glenoid fossa. Examination **starts in the posterior zone** with the condyle forward: look for synovitis, adhesions, edema, perforation or prolapse of the disk.

**Postoperative care:** antibiotic ointment and small adhesive dressing; analgesics, anti-inflammatory and muscle relaxants; remove dressing after **24 hours** and start physiotherapy."""),
            ("Surgical Treatment of TMJ Dysfunction", """(`OMS Reference` [p412-p413])

- First introduced by **Humphrey (1956)**; only after all noninvasive conservative therapy fails.
- Some operations bypass the obstacle (high condylectomy); others remove or correct it (partial or total discectomy, disk recontouring and repositioning, eminectomy). All have had considerably high success rates.
- Condylar procedures: condylotomy, osteoplasty (condylar shave or high condylectomy). Theoretically they widen the joint space, lowering intra-articular pressure and load on the retrodiscal tissues.

| Procedure | Detail |
|---|---|
| Condylar shave and arthroplasty | Remove several millimetres of articular surface and recontour |
| Condylectomy | Excision of condyle; mixed results with open bite, malocclusion and deviation on opening |
| Eminectomy | Improves access for disk reconstruction and reduces the obstacle to translation |
| Disk surgery | After removal: dermis, temporalis fascia, myofascial flaps, auricular cartilage, or lyophilized cartilage, dura, collagen; alloplasts (Silastic, Proplast, Teflon) may fragment, causing giant cell reaction, lymphadenopathy, bone degeneration and pain |

As printed: "Success rate of open joint surgery is generally 70-80% better than disk surgery." (`OMS Reference` [p413])"""),
        ],
        [("Single versus Double Puncture", ["Feature", "Single puncture", "Double puncture"],
          [["Purpose", "Diagnosis", "Therapy and surgery"], ["Entry points", "One (10 mm, 2 mm)", "Two (adds 20 mm, 10 mm)"],
           ["Advantage", "Simple examination", "Anterior space and lavage with little extravasation"]])],
        "side view of the ear with the canthus-tragus line and the two puncture points with their measurements.",
        [
            ("Who popularised TMJ arthroscopy?", "Ohnishi, 1975 (OMS Reference [p408])."),
            ("Diameter of arthroscope?", "1.7 to 2 mm (p408)."),
            ("Contraindications?", "Regional infection, tumor, medical unfitness (p408)."),
            ("Sterilization of arthroscope?", "Ethylene oxide, formalin chamber or chemical (p408)."),
            ("Reference line for marking?", "Mid-tragus to lateral canthus (p410)."),
            ("First puncture point?", "10 mm anterior, 2 mm below (p410)."),
            ("Second puncture point?", "20 mm anterior, 10 mm below (p410)."),
            ("Angle of trocar?", "10 degrees anterosuperiorly (p410)."),
            ("Otologic complications?", "Hearing loss and vertigo (p411)."),
            ("Which laser?", "YAG (p411)."),
            ("Where does examination begin?", "Posterior zone with condyle forward (p412)."),
            ("Who introduced surgery for dysfunction?", "Humphrey, 1956 (p412)."),
            ("Complications of condylectomy?", "Open bite, malocclusion, deviation (p413)."),
            ("Problem with alloplastic disk replacement?", "Fragmentation with foreign body giant cell reaction (p413)."),
        ],
    ),
]
