# -*- coding: utf-8 -*-
"""
Chapter 44: Trigeminal Neuralgia, part B: surgical treatment (OMS Reference, PDF pages 949-958)

5. Peripheral nerve procedures
6. Gasserian ganglion procedures
7. Open intracranial procedures and current choices
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.neuro_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "neuro_ch44_peripheral",
        "Surgical Treatment of Trigeminal Neuralgia: Peripheral Injections, Neurectomy, Cryotherapy and Radiofrequency",
        "15 min read",
        [
            "Alcohol block: 95% absolute alcohol 0.5-2 mL; relief 6-12 months or less (OMS Reference, p949).",
            "Peripheral neurectomy is the oldest and most effective peripheral destructive technique; infraorbital, inferior alveolar, mental, rarely lingual (p950).",
            "Infraorbital: Caldwell-Luc U incision or Braun's transantral approach (1977) with a 3 cm antral window (p950).",
            "Dr Ginwalla's incision: inverted Y along the anterior border of the ascending ramus for inferior alveolar neurectomy (p951).",
            "Cryotherapy colder than -60 degrees C: 1-2 minute freeze, 3 minute thaw, three times (p953).",
            "Peripheral radiofrequency: 65-75 degrees C for 1-2 minutes; 80% remission, 20% per year recurrence (p953).",
        ],
        "Neurectomy trades pain for numbness and the pain often returns with neuroma formation: cauterize or redirect the stump and plug the foramen.",
        (
            ["Discuss the surgical management of trigeminal neuralgia."],
            ["Peripheral neurectomy.", "Infraorbital neurectomy.", "Inferior alveolar neurectomy (Ginwalla).", "Alcohol injection.", "Cryoneurolysis."],
            ["What concentration of alcohol is used?", "What is Braun's approach?", "At what temperature is cryotherapy done?"],
        ),
        [
            ("Peripheral Nerve Injections", """(`OMS Reference` [p949])

- Destructive substances injected into peripheral branches produce anesthesia in the trigger zones; relief usually lasts as long as the anesthesia persists.
- Avoid intravascular injection.
- Successful when there is a well localized trigger area.

**Long-acting anesthetic agents**

- Bupivacaine without adrenaline, with or without corticosteroids, at the most proximal possible site.
- Selective blocks can be an emergency measure for severe suffering; the pain free period is very short and the injection can be repeated.

**Alcohol injections**

- Intraoral injection of **95% absolute alcohol**, **0.5-2 mL**, anesthetizes the region of that branch.
- Avoid repeated injections: local tissue toxicity, inflammation, fibrosis and **burning alcohol neuritis**.
- Results are variable: relief for **6-12 months**, or pain returns almost immediately.
- Extraoral injections into the maxillary and mandibular divisions at the base of the skull can also be given.
- Peripheral blocks used: infraorbital, mental, inferior alveolar."""),
            ("Peripheral Neurectomy (Nerve Avulsion): Features", """(`OMS Reference` [p950])

- Oldest and most effective peripheral nerve destructive technique.
- Simple, repeatable and relatively reliable.
- Acts by interrupting a significant number of afferent impulses to the central trigeminal apparatus.
- **Indicated** where craniotomy is contraindicated: age, debility, significant systemic disease, limited life expectancy.
- Performed mostly on infraorbital, inferior alveolar and mental, rarely lingual nerves.
- **Disadvantage:** full anesthesia or deep hypoesthesia; eventual return of pain with amputated nerve stump neuromas.

**To get better results**

- Always avulse the nerve from both bone and soft tissues.
- Cauterize the cut end, or redirect and suture it into viable muscle, periosteum or bone, to prevent neuroma.
- Plug the bony foramen with non-absorbable material or bone.
- Carry out under general anesthesia to ensure successful avulsion."""),
            ("Infraorbital Neurectomy", """(`OMS Reference` [p950-p951])

**1. Intraoral conventional approach**

1. U-shaped **Caldwell-Luc incision** in the upper buccal vestibule in the canine fossa region.
2. Reflect the mucoperiosteal flap superiorly to locate the infraorbital foramen.
3. Hold all peripheral branches with a hemostat and avulse them from the skin surface intraorally.
4. Hold the entire trunk at its exit from the foramen and remove it by winding it around a hemostat and pulling it out.
5. Plug the foramen with a polyethylene plug and close with interrupted sutures.

**2. Braun's transantral approach (1977)**

For intractable V2 neuralgia because of direct access and visualization; the key is thorough anatomy. Sectioning the maxillary nerve anesthetizes its entire distribution.

1. Intraoral incision from the maxillary tuberosity to the midline in the maxillary vestibule.
2. Reflect to expose the anterior and lateral antral wall, zygoma and infraorbital nerve.
3. Make a **3 cm window** in the anterolateral wall of the maxillary sinus.
4. Use the operating microscope for the rest.
5. Excise the lining posterosuperiorly and remove bone to create a posterior window.
6. Expose the descending palatine branches of V2 and trace them up to the sphenopalatine ganglion.
7. Identify the infraorbital nerve in the sinus roof and follow it back to the trunk of V2.
8. Section V2 **posterior to the sphenopalatine ganglion**, near the foramen rotundum and close to the inferior orbital fissure.
9. Reposition and suture the flap.

**Complications:** inadvertent section of vessels in the pterygopalatine fossa; section of branches of the sphenopalatine ganglion or the vidian nerve."""),
            ("Anatomy Shown for the Maxillary Nerve Approach", """(`OMS Reference` [p950-p951])

**Contents of the pterygomaxillary fossa (Fig. 44.6 legend)**

1. Maxillary nerve.
2. Infraorbital nerve and artery.
3. Maxillary artery.
4. Posterior superior alveolar artery.
5. Palatine nerves.
6. Vidian nerve.
7. Sphenopalatine ganglion.
8. Sphenopalatine foramen.
9. Sphenopalatine artery.
10. Foramen rotundum.

**Branches labelled on the course of the maxillary nerve (Fig. 44.3):** meningeal, zygomatic (with zygomaticofacial and temporal), lacrimal communication to the lacrimal gland, pterygopalatine ganglion, posterior superior alveolar with branches to the gums, palpebral, nasal, labial and the end of the septal branch of the anterior superior alveolar nerve."""),
            ("Inferior Alveolar Neurectomy", """(`OMS Reference` [p951-p953])

The intraoral approach is preferred: simpler and more cosmetic.

**Extraoral approach**

- Through **Risdon's incision**; reflect masseter, drill a bony window in the outer cortex, lift the nerve with a nerve hook, avulse it from its superior attachment, and avulse the mental nerve anteriorly through the same approach.

**Intraoral approach (Dr Ginwalla's incision)**, mainly in dentulous cases

1. Incision along the anterior border of the ascending ramus, extending lingually and buccally and ending in a fork like an **inverted Y**.
2. Deepen on the medial aspect of the ramus by blunt and sharp dissection; **split** temporalis and medial pterygoid rather than dividing them at insertion, and locate the nerve.
3. Loop two heavy black linen threads around the nerve with a nerve hook and divide between them as high as possible; cauterize the upper end and hold the lower end with a hemostat.
4. Second linear incision in the buccal vestibule over the mental foramen; reflect a flap to expose the mental nerve.
5. Tie it with heavy black linen a little away from the foramen, hold distal to the knot and divide between the two.
6. Wind the distal part around the hemostat and avulse the peripheral branches entering the mucosa (puckering of the skin is seen).
7. At the mandibular foramen, pull the held distal end until the whole canal length of nerve is avulsed.
8. If obstructed, make a window in the buccal cortex posterior to the mental foramen along the canal and lift the nerve out.
9. Close with interrupted sutures."""),
            ("Lingual Neurectomy", """(`OMS Reference` [p953])

1. Vertical incision at the inner border of the ascending ramus, from the coronoid process down to the level of the floor of the mouth.
2. Retract and dissect downwards until the lingual nerve appears at the border of the medial pterygoid.
3. In the floor of the mouth it is even more superficial, easily found between the anterior pillar of the fauces and the root of the tongue.
4. Grasp with a hemostat, then avulse or cauterize and cut.
5. Close with interrupted sutures."""),
            ("Cryotherapy (Cryoneurolysis)", """(`OMS Reference` [p953])

- Direct application of a cryoprobe colder than **-60 degrees C** produces Wallerian degeneration without destroying the nerve sheath.
- Expose the nerve as for neurectomy and freeze with a nitrous oxide cryoprobe for **1-2 minutes**, then **3 minutes thaw**, repeated **three times**.
- Pain remission follows, but axonal regeneration is expected.
- No large series compare it with other peripheral cryotherapy techniques; the procedure is relatively simple."""),
            ("Peripheral Radiofrequency Neurolysis (Thermocoagulation)", """(`OMS Reference` [p953])

- **Gregg and Small (1986)** reported radiofrequency lesions of the peripheral nerves.
- **Procedure:** topical anesthesia with mild sedation; patient grounded in the circuit; **22 gauge** lesion probe beside the nerve; paresthesias elicited to confirm proximity; tissue temperature measured by the probe thermocouple; lesion at **65-75 degrees C for 1-2 minutes**; reposition as required.
- **Result:** remission in **80%** of cases with a **20% per year** recurrence rate.
- **Advantage:** low morbidity in high risk or elderly patients.
- **Disadvantages:** needs specific electronic equipment and reasonable cooperation; fails when a trigger nerve trunk is inaccessible."""),
        ],
        [("Peripheral procedures", ["Procedure", "Key number", "Main drawback"], [["Alcohol block", "95%, 0.5-2 mL", "Fibrosis, alcohol neuritis"], ["Neurectomy", "General anesthesia", "Numbness, neuroma, recurrence"], ["Cryotherapy", "Below -60 degrees C, 3 cycles", "Axons regenerate"], ["Radiofrequency", "65-75 degrees C", "20% per year recurrence"]])],
        "the Dr Ginwalla inverted Y incision on the anterior border of the ramus, and the Caldwell-Luc U incision with the infraorbital foramen.",
        [
            ("What strength of alcohol is injected?", "95% absolute alcohol, 0.5-2 mL"),
            ("Name a complication of alcohol injection.", "Burning alcohol neuritis, fibrosis"),
            ("Which long-acting anesthetic is used?", "Bupivacaine without adrenaline"),
            ("Which is the oldest peripheral destructive technique?", "Peripheral neurectomy"),
            ("Which nerves are commonly avulsed?", "Infraorbital, inferior alveolar, mental; rarely lingual"),
            ("How is neuroma prevented?", "Cauterize or redirect the stump into muscle, periosteum or bone"),
            ("Name two approaches to the infraorbital nerve.", "Intraoral Caldwell-Luc and Braun's transantral"),
            ("Window size in Braun's approach?", "3 cm in the anterolateral antral wall"),
            ("What is Ginwalla's incision?", "Inverted Y along the anterior border of the ascending ramus"),
            ("Extraoral incision for inferior alveolar neurectomy?", "Risdon's"),
            ("Cryotherapy cycle?", "1-2 minutes freeze, 3 minutes thaw, three times"),
            ("What degeneration does cryotherapy cause?", "Wallerian, sparing the sheath"),
            ("Radiofrequency temperature?", "65-75 degrees C for 1-2 minutes"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "neuro_ch44_gasserian",
        "Gasserian Ganglion Procedures: Hartel's Points, Glycerol, Radiofrequency and Balloon Compression",
        "15 min read",
        [
            "Three percutaneous procedures: glycerol injection, thermocoagulation and balloon compression, all through the foramen ovale (OMS Reference, p953).",
            "Premedication: nil by mouth 4 hours, atropine 0.6 mg IM 1 hour before; methohexitone 1.5-2 mg/kg IV (p954).",
            "Glycerol 0.5-0.75 mL or absolute alcohol 0.5 mL in Meckel's cave through a 16 gauge needle; relief about 80% for 6 months to 2 years (p955).",
            "Radiofrequency lesion 65-75 degrees C for 30-90 seconds; preserves motor function and avoids corneal denervation (p955-p957).",
            "Balloon compression: 4FG Fogarty catheter, contrast up to 0.75 mL, pear shaped balloon for 1 minute (p957).",
        ],
        "In radiofrequency lesioning keep the patient awake for stimulation: the current must be felt exactly where the neuralgia pain is.",
        (
            ["Describe the percutaneous gasserian ganglion procedures for trigeminal neuralgia."],
            ["Hartel's three points.", "Controlled radiofrequency thermocoagulation.", "Glycerol neurolysis.", "Balloon compression."],
            ["Which foramen is used?", "What shape should the balloon take?", "What confirms the needle is in the ganglion?"],
        ),
        [
            ("History", """(`OMS Reference` [p953])

- Around **1900**: first open surgeries on the gasserian ganglion, recorded as hazardous.
- **1910**: Harris, Tapatas and Hartel separately introduced percutaneous approaches via the foramen ovale, with absolute alcohol or phenol-glycerol as the neurolytic.
- **1931**: Kirschner introduced percutaneous electrocoagulation of the ganglion (later modified by **Sweet, 1970**).
- Three main procedures now: **glycerol injection, thermocoagulation, balloon compression**.
- Needle placement is common to all. Early procedures were free hand; X-ray or image intensification now shows the foramen ovale and confirms depth and the contrast medium."""),
            ("Preparation", """(`OMS Reference` [p954])

- Admit on the day of surgery; nil by mouth at least **4 hours**.
- **Atropine 0.6 mg IM** 1 hour before, to reduce oral secretions and prevent intraoperative bradycardia.
- **Methohexitone** (Brevital), ultrashort acting barbiturate, IV **1.5-2 mg/kg** in increments, for unconsciousness during painful parts such as penetrating the foramen ovale.
- Monitor pulse oximetry, oxygen saturation, blood pressure, respiratory rate, pulse and ECG throughout.
- Duration usually **1 hour**; give intranasal oxygen and intravenous fluids."""),
            ("Hartel's Three Points and Needle Path", """(`OMS Reference` [p954-p955])

Patient lies with the neck well extended; the foramen ovale is best seen with the X-ray tube in a submentovertex position. Infiltrate skin and cheek with local anesthetic on the affected side.

1. **First point:** at the lateral orbital rim, with a perpendicular line drawn to the inferior border of the mandible.
2. **Second point:** printed as "about 15 mm (3 inches)" lateral to the angle of the mouth on that perpendicular line. This is the **point of penetration**. The two units printed do not agree, so verify this distance with your teacher (extra note).
3. **Third point:** at the level of the TMJ, **2.5 cm** from the centre of the external auditory meatus. Joined to the second point it gives the **plane of elevation**, perpendicular to the floor when the patient is supine with head extended (flat pillow under the shoulder).

**Needle path**

1. Keep a gloved finger inside the mouth to prevent penetration into the oral cavity.
2. Pass the needle along the plane of elevation to the anterior border of the ramus.
3. Turn it medial to the ramus and pass upwards to the base of the skull in the **pupillary plane** (below the orbit, medial to ramus, lateral to maxilla).
4. Confirm engagement in the foramen ovale by biplanar radiology or image intensifier.
5. Push the final position another half a centimetre."""),
            ("Glycerol Injection", """(`OMS Reference` [p955])

- Glycerol or absolute alcohol for percutaneous ganglion neurolysis, injected into **Meckel's cave** or the ganglion; it diffuses through the ventral ganglion causing low grade damage, presumably by dehydration.
- **16 gauge spinal needle** through the foramen ovale until **CSF** is obtained on withdrawing the stylet.
- Check position with contrast, evacuate it and replace with **0.5-0.75 mL pure glycerol** or **0.5 mL absolute alcohol**.
- Keep head extended for **2 hours** on the ward.
- Pain relief in around **80%**, lasting **6 months to 2 years**; repeatable; avoids gross facial sensory loss; **spares the ophthalmic division and motor root**.
- Under local anesthesia it needs patient cooperation."""),
            ("Controlled Radiofrequency Thermocoagulation: Advantages and Indications", """(`OMS Reference` [p955-p956])

**Advantages**

- Avoids denervation of the cornea.
- Lower rate of recurrence; repeatable.
- Zero mortality.
- Well tolerated by elderly and medically compromised patients.
- Preferred by patients over neurectomy, which leads to facial numbness.
- Can be done as an outpatient where facilities permit.
- Preserves trigeminal motor function.
- Simple, accurate, quick, less expensive and comfortable.

**Indications**

- Toxicity of drugs.
- Failure of other modalities.
- Lifelong drug dependence.
- Elderly patients.
- Medically compromised patients.
- Recurrence after intracranial surgery or neurectomy."""),
            ("Radiofrequency Procedure", """(`OMS Reference` [p956-p957])

1. Approach through the foramen ovale with a **22 gauge** probe under fluoroscopy, middle cranial fossa centred on the screen.
2. The probe has an insulated shaft and a bore for the radiofrequency electrode.
3. CSF should emerge on removing the stylet (may not after previous surgery or chemical injection).
4. Insert the electrode just beyond the probe tip and apply low amplitude current with a lesion generator.
5. With the patient awake, ask whether stimulation is felt (electric like impulse); adjust until it is felt where the pain was. Stimulate with square wave pulses at **50 cycles per second**, raising voltage slowly.
6. Give neurolept anesthesia and make thermal lesions of **30-90 seconds** at **65-75 degrees C**.

| Parameter | Value |
|---|---|
| Power | 25 watts |
| Voltage | 40-45 volts |
| Current | 120-140 mA |
| Electrode | 5 mm bare tip, 2 mm diameter |
| Lesion at 75 degrees C | 10 mm x 6 mm within the root |

- Heat comes from **ionic friction**, coagulating tissue. Avoid overshooting to preserve touch.
- A **facial blush** helps localize the region of root being destroyed (vasodilator system from the brainstem travelling with the nerve).
- At the end ask the patient to perform the triggering manoeuvres; when satisfied, remove the electrode."""),
            ("Balloon Compression", """(`OMS Reference` [p957])

- Under general anesthesia; mechanical partial destruction of root fibres.
- A **12 gauge** spinal needle to the foramen ovale; a **4FG Fogarty catheter** passed through it and advanced **1-2 cm** within Meckel's cave.
- Inflate with contrast up to **0.75 mL**; the balloon should take the **pear shape** of Meckel's cave and stay inflated for **1 minute**."""),
        ],
        [("Three ganglion procedures", ["Point", "Glycerol", "Radiofrequency", "Balloon"], [["Needle", "16 gauge", "22 gauge probe", "12 gauge"], ["Agent", "Glycerol 0.5-0.75 mL", "Heat 65-75 degrees C", "4FG balloon, 0.75 mL"], ["Anesthesia", "Local possible", "Awake for testing, then neurolept", "General"]])],
        "Hartel's three points on the face with the plane of elevation and the needle path to the foramen ovale.",
        [
            ("Name the three ganglion procedures.", "Glycerol injection, thermocoagulation, balloon compression"),
            ("Through which foramen?", "Foramen ovale"),
            ("Who introduced percutaneous electrocoagulation?", "Kirschner, 1931"),
            ("Why give atropine?", "Reduce secretions and prevent bradycardia"),
            ("Which barbiturate is used?", "Methohexitone 1.5-2 mg/kg IV"),
            ("Best radiographic view of foramen ovale?", "Submentovertex"),
            ("Where is Hartel's third point?", "TMJ level, 2.5 cm from the centre of the external auditory meatus"),
            ("Glycerol volume?", "0.5-0.75 mL"),
            ("What does glycerol spare?", "Ophthalmic division and motor root"),
            ("RF lesion temperature and time?", "65-75 degrees C for 30-90 seconds"),
            ("What helps localize the lesion?", "Facial blush"),
            ("Balloon catheter used?", "4FG Fogarty"),
            ("Shape of correctly placed balloon?", "Pear shaped"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "neuro_ch44_intracranial",
        "Intracranial Procedures: Microvascular Decompression, Root Section, Tractotomy and Gamma Knife",
        "10 min read",
        [
            "Microvascular decompression (Jannetta, 1967-1976) is the commonest intracranial open procedure (OMS Reference, p957).",
            "MVD: 75-80% pain free for at least 5 years, mortality 2%, usually good facial sensation (p957).",
            "Extradural root section (Frazier 1901) is historical: profound sensory loss, anesthesia dolorosa, keratitis (p958).",
            "Current choices: radiofrequency lesioning, microvascular decompression, gamma knife; relief in 80-90% (p958).",
            "Elderly or frail: radiofrequency or gamma knife; young and fit: microvascular decompression (p958).",
        ],
        "Microvascular decompression is the only option that treats a presumed cause and keeps sensation, but it needs a patient fit for craniotomy.",
        (
            ["Discuss the intracranial surgical procedures for trigeminal neuralgia."],
            ["Microvascular decompression.", "Trigeminal root section.", "Gamma knife radiosurgery.", "Trigeminal tractotomy."],
            ["Who popularized MVD?", "What is placed between artery and nerve?", "Why was extradural root section abandoned?"],
        ),
        [
            ("Microvascular Decompression (Posterior Fossa Decompression)", """(`OMS Reference` [p957])

- Popularized in **1967-1976** by **Jannetta**; the most commonly performed intracranial open procedure.
- Open craniotomy gives access to the trigeminal root entry zone and adjacent brainstem.
- Under the microscope a compressing branch of the **superior cerebellar artery** is seen medial to the nerve at the root entry zone.
- The artery is carefully separated and the space filled with **sponge or Teflon wool**.
- Patient usually retains good facial sensation without anesthetic dysfunction.
- **75-80%** are pain free for at least **5 years**.
- Overall mortality **2%**; infrequent hearing loss, vertigo, cranial nerve VII weakness.
- **Contraindicated** in elderly and medically compromised patients."""),
            ("Trigeminal Root Section", """(`OMS Reference` [p958])

| Procedure | Details |
|---|---|
| **Extradural sensory root section (Frazier, 1901)** | Subtemporal extradural retrogasserian rhizotomy; sensory root divided close to the brainstem, motor root spared. Rarely used now, historical: profound sensory loss, high incidence of **anesthesia dolorosa**, ophthalmic sensory loss leads to **keratitis** |
| **Intradural root section (Wilkins, 1966)** | Superior to extradural: less chance of damage to superior petrosal and facial nerves, less bleeding |
| **Posterior fossa surgery (Dandy, 1932)** | More difficult than Frazier's; may damage 5th, 7th or 8th nerves by retraction or manipulation, or cause vascular damage. Advantage: unsuspected tumours or vascular malformation are better delineated and handled |"""),
            ("Trigeminal (Medullary) Tractotomy", """(`OMS Reference` [p958])

- Incision of the descending trigeminal tract near the cervicomedullary junction reliably causes loss of **pain and temperature** sensation in the ipsilateral face and pharynx, and usually relieves TN.
- Helpful when pain is in both glossopharyngeal and trigeminal distributions.
- Can be used for intractable facial pain; should not be used routinely."""),
            ("Current Update", """(`OMS Reference` [p958])

Three approaches are commonly used now; all relieve symptoms in **80-90%** with a low complication rate.

| Procedure | Points | Best for |
|---|---|---|
| Percutaneous stereotactic radiofrequency thermal lesioning (RFL) | Mild injury to root sensory fibres; minimally invasive; over **85%** success; day care; sensory loss and occasional dysesthesia | Elderly and medically frail |
| Posterior fossa exploration and microvascular decompression (MVD) | More complex and invasive; treats the hypothetical cause while minimizing sensory damage | Young patients who tolerate longer surgery |
| Gamma knife radiation (GKR) to the root entry zone | Computerized stereotactic concentration of gamma radiation; widely accepted but long-term results remain to be established | Old and frail |"""),
            ("Sites of Surgical Control (Fig. 44.2)", """(`OMS Reference` [p949])

| Level | Procedure |
|---|---|
| Frontal cortex | Leukotomy |
| Posterior thalamus | Thalamotomy |
| Midbrain | Midbrain tractotomy |
| Medulla, descending tract | Medullary tractotomy |
| Sensory root | Retrogasserian rhizotomy |
| Ganglion | Ganglion block, ganglionolysis |
| Periphery | Peripheral neurectomy, neurolysis |"""),
        ],
        [("RFL versus MVD", ["Point", "RFL", "MVD"], [["Invasiveness", "Minimal, day care", "Craniotomy"], ["Sensory loss", "Yes, in treated fibres", "Minimized"], ["Patient", "Elderly, frail", "Young, fit"]])],
        "the sites of surgical control from cortex to periphery, with the procedure named at each level.",
        [
            ("Who popularized MVD?", "Jannetta, 1967-1976"),
            ("Which vessel usually compresses the root?", "Superior cerebellar artery"),
            ("What separates artery from nerve?", "Sponge or Teflon wool"),
            ("MVD success at 5 years?", "75-80% pain free"),
            ("MVD mortality?", "2%"),
            ("Who is MVD contraindicated in?", "Elderly and medically compromised"),
            ("Who described extradural root section?", "Frazier, 1901"),
            ("Why is it abandoned?", "Sensory loss, anesthesia dolorosa, keratitis"),
            ("Who described intradural root section?", "Wilkins, 1966"),
            ("What does tractotomy abolish?", "Pain and temperature sensation on the same side"),
            ("Name the three current approaches.", "RF lesioning, MVD, gamma knife"),
            ("Overall relief with these?", "80-90%"),
        ],
    ),
]
