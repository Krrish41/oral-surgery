# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 17, Management of Medical Emergencies
Chapter 52: Cardiopulmonary Resuscitation (OMS Reference, PDF pages 1080-1086)

1. Cardiac arrest and CPR: definition, pathophysiology, causes and diagnosis
2. Basic life support: airway and foreign body obstruction
3. Basic life support: breathing
4. Basic life support: external cardiac compression
5. Advanced cardiac life support and drug therapy
6. Other drugs, complications and outcome
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.emerg_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "emerg_ch52_arrest",
        "Cardiac Arrest and CPR: Definition, Pathophysiology, Causes and Diagnosis",
        "10 min read",
        [
            "Cardiac arrest can be broadly defined as inability of the heart to sustain an effective output (OMS Reference, p1080).",
            "Immediate CPR with defibrillation within 3-5 minutes of sudden VF arrest dramatically improves survival (p1080).",
            "Brain damage after about 4 minutes without flow; irreversible after about 7 minutes (p1080).",
            "Absent carotid or femoral pulse, no breathing, no heart sounds, dilated sluggish pupils, pallor or cyanosis, unresponsive (p1080-p1081).",
            "Hospital care is BLS plus ACLS plus post-resuscitation life support, called CPCR (p1081).",
        ],
        "Diagnose arrest with your eyes and one hand: unresponsive, not breathing normally, no central pulse. Do not wait for an ECG.",
        (
            ["Define cardiac arrest. Describe its etiology, diagnosis and the principles of cardiopulmonary resuscitation."],
            ["Causes of cardiac arrest.", "Diagnosis of cardiac arrest.", "Pathophysiology of CPR."],
            ["Define CPR.", "After how long is brain damage irreversible?", "What is ROSC?"],
        ),
        [
            ("Definitions", """(`OMS Reference` [p1080])

**Cardiopulmonary resuscitation**

> "Cardiopulmonary resuscitation, is an emergency procedure performed in an effort to manually preserve intact brain function until further measures are taken to restore spontaneous blood circulation and breathing in a person who is in cardiac arrest."

**Cardiac arrest**

> "In cardiac arrest, circulation ceases or stops and vital organs are deprived of oxygen. It can be broadly defined as 'inability of the heart to sustain an effective output.'"

- Cardiac arrest is the most serious complication faced by medical personnel.
- **Indication for CPR:** unresponsive with no breathing or abnormal breathing.
- Continued until **return of spontaneous circulation (ROSC)** or death is declared.
- CPR preserves the body for defibrillation and advanced life support."""),
            ("Pathophysiology", """(`OMS Reference` [p1080])

- CPR oxygenates blood and keeps a cardiac output by generating a **pressure gradient** between arterial and venous beds, through multiple mechanisms.

| Time without blood flow | Effect |
|---|---|
| About 4 minutes | Brain may sustain damage |
| About 7 minutes | Irreversible damage |
| 1-2 hours | Body cells die |

- CPR is in general effective only if performed within **seven minutes**.
- The heart rapidly loses the ability to keep a normal rhythm.
- **Low body temperature** (near drowning) prolongs brain survival.
- Effective CPR delays brain stem death and keeps the heart responsive to defibrillation."""),
            ("Etiology", """(`OMS Reference` [p1080])

1. **Cardiac disease:** coronary artery disease, valvular lesion, cardiomyopathies, heart blocks.
2. **Hypoxia:** respiratory obstruction or disease.
3. **Hypotension:** massive blood loss.
4. **Hypoglycemia:** diabetics, or children and adults from preoperative conditions.
5. **Fainting:** most common during anesthesia in the dental chair.
6. **Drugs:** intravascular injection of adrenaline, sensitivity to local anesthetic.
7. **Electrolyte changes:** IV calcium, raised potassium in diabetic acidosis or renal failure.
8. **Vagal reflex:** during intubation, surgical stimuli provoking bradycardia.
9. **Terminal stages of disease:** diabetic coma, malignancy."""),
            ("Diagnosis", """(`OMS Reference` [p1080-p1081])

| Check | Finding |
|---|---|
| Pulse | Absent in major vessels (carotid, femoral) |
| Respiration | Cessation; no breath sounds |
| Auscultation of heart | No heart sounds |
| Pupils | May be dilated, sluggish or no light reaction |
| Skin | Pallor or cyanosis |
| General condition | Unconscious, not responding to stimuli |"""),
            ("Who Does What", """(`OMS Reference` [p1081])

- CPR is most effective when started immediately, by **any person present**.
- Management depends on in-hospital or out-of-hospital arrest and on one or two rescuers.
- **Outside hospital:** basic life support (BLS).
- **Inside hospital:** BLS, **ACLS** and post-resuscitation life support, together called cardiac pulmonary cerebral resuscitation (**CPCR**)."""),
        ],
        [("BLS versus ACLS", ["Feature", "BLS", "ACLS"],
          [["Setting", "Anywhere", "Hospital set-up"], ["Tools", "Hands, breaths, simple devices", "ECG, defibrillation, IV access, drugs, intubation"], ["Aim", "Maintain oxygenation", "Restore spontaneous circulation"]])],
        "a time line of brain injury after arrest, with the causes of arrest listed beside it.",
        [
            ("Define cardiac arrest.", "Inability of the heart to sustain an effective output"),
            ("When is CPR indicated?", "Unresponsive with absent or abnormal breathing"),
            ("What is ROSC?", "Return of spontaneous circulation"),
            ("Brain damage starts after?", "About 4 minutes"),
            ("Irreversible brain damage?", "About 7 minutes"),
            ("Defibrillation window for VF?", "3-5 minutes"),
            ("What prolongs brain survival?", "Low body temperature"),
            ("Commonest fainting setting in the source?", "Anesthesia in the dental chair"),
            ("Electrolyte causes?", "IV calcium, raised potassium"),
            ("Pulses checked in diagnosis?", "Carotid or femoral"),
            ("Pupils in arrest?", "Dilated, sluggish or unreactive"),
            ("What is CPCR?", "Cardiac pulmonary cerebral resuscitation"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "emerg_ch52_airway",
        "Basic Life Support: Airway Management and Foreign Body Obstruction",
        "10 min read",
        [
            "BLS aims to keep lungs, brain and heart oxygenated by rescue breathing and compression before ACLS (OMS Reference, p1081).",
            "Triple maneuver: open the mouth and clear the airway, head tilt and chin lift, jaw thrust (p1081).",
            "Victim supine on a firm flat surface; rescuer at the side, a body width away, level with the shoulder (p1081).",
            "Unconscious patients obstruct from the tongue base and pharyngeal soft tissue (p1081).",
            "Back blows 4 times; Heimlich 6-10 times; finger sweep for the unconscious (p1082).",
        ],
        "The tongue is tied to the mandible: move the jaw forward and the airway opens.",
        (
            ["Describe the airway management in basic life support."],
            ["Triple airway maneuver.", "Jaw thrust.", "Foreign body airway obstruction."],
            ["What obstructs the airway in the unconscious?", "Why supine?", "How many back blows?"],
        ),
        [
            ("Aim and Sequence", """(`OMS Reference` [p1081])

> "The major objective of BLS is to maintain oxygenation in lungs, brain and heart with rescue breathing and cardiac compression by which oxygen is transported to tissues before the ACLS."

- This chapter gives the sequence **airway, breathing, circulation (ABC)**; each part begins with an assessment of response, pulse and respiration.

**Extra (not from the source):** current AHA guidance uses **C-A-B**, which Chapter 51 of the same book states (p1071)."""),
            ("Positioning", """(`OMS Reference` [p1081])

- **Victim:** supine on a firm flat surface. A head higher than the feet may reduce brain flow; airway management is easier supine.
- **Rescuer:** at the victim's side, at a distance equal to the width of the victim's body, level with the shoulder."""),
            ("Triple Maneuver", """(`OMS Reference` [p1081])

1. Open the mouth and clear the airway.
2. Head tilt and chin lift.
3. Jaw thrust.

In unconsciousness muscle tone is lost and the **base of the tongue and pharyngeal soft tissue** block the pharynx. The tongue is attached to the lower jaw, so moving the jaw forward lifts it away.

**Head tilt and chin lift**

- One hand on the forehead, firm backward pressure.
- Fingers of the other under the bony chin.
- Lift the chin forward and support the jaw.

**Jaw thrust**

- Grasp the angles of the mandible with both hands and displace it forward while tilting the head back.
- Remove foreign material or vomitus quickly."""),
            ("Dentures and Airway Adjuncts", """(`OMS Reference` [p1082])

- Beware of **loose dentures** in mouth-to-mouth breathing.
- If available: **Guedel's or Safar's airway**, laryngeal mask airway, esophageal gastric tube."""),
            ("Foreign Body Airway Obstruction", """(`OMS Reference` [p1082])

| Method | How |
|---|---|
| **Back blows** | On the middle of the back, 4 times, to produce a cough impulse |
| **Heimlich maneuver** | Manual thrust in a breathing patient; rescuer behind, compressing 6-10 times (the source says chest) |
| **Finger sweep** | Unconscious patient with foreign body; adults and children |

**Extra (not from the source):** the Heimlich maneuver is usually described as an **abdominal** thrust, and blind finger sweeps are no longer advised."""),
        ],
        [("Head tilt-chin lift versus jaw thrust", ["Feature", "Head tilt-chin lift", "Jaw thrust"],
          [["Hands", "Forehead and chin", "Both angles of the mandible"], ["Movement", "Head back, chin forward", "Mandible forward"]])],
        "side views of the airway: tongue blocking the pharynx, then relieved by head tilt and chin lift.",
        [
            ("Aim of BLS?", "Maintain oxygenation of lungs, brain and heart"),
            ("Three parts of the triple maneuver?", "Open mouth, head tilt chin lift, jaw thrust"),
            ("What obstructs the pharynx?", "Tongue base and soft tissue"),
            ("Why does jaw thrust work?", "The tongue is attached to the mandible"),
            ("Rescuer position?", "At the side, level with the shoulder"),
            ("Victim position?", "Supine on a firm flat surface"),
            ("Hazard in mouth-to-mouth?", "Loose dentures"),
            ("Name two oral airways.", "Guedel's and Safar's"),
            ("Number of back blows?", "Four"),
            ("Number of Heimlich thrusts?", "6-10"),
            ("Method for the unconscious?", "Finger sweep"),
            ("Why remove vomitus quickly?", "To keep the airway clear"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "emerg_ch52_breathing",
        "Basic Life Support: Breathing and Expired Air Resuscitation",
        "9 min read",
        [
            "Look, listen and auscultate: ear at the mouth, chest movement, breath sounds (OMS Reference, p1082).",
            "Expired air methods: mouth to mouth, mouth to nose, mouth to airway (p1082).",
            "Two slow breaths of half to 2 seconds per puff give expansion and reduce gastric distension (p1082).",
            "Mouth to nose when the mouth cannot be opened or sealed (p1082).",
            "Mouth to mask allows two hands to make the seal and may take oxygen (p1082).",
        ],
        "Slow breaths go to the lungs; fast forceful ones go to the stomach.",
        (
            ["Describe the methods of expired air resuscitation."],
            ["Mouth-to-mouth breathing.", "Mouth to mask ventilation.", "Barrier devices."],
            ["When is mouth to nose used?", "Why give slow breaths?", "What does the one-way valve do?"],
        ),
        [
            ("Assessing Breathing", """(`OMS Reference` [p1082])

1. Ear near the victim's mouth or nose.
2. Look for chest wall movement.
3. Auscultate for breath sounds."""),
            ("Mouth to Mouth", """(`OMS Reference` [p1082])

A quick, effective way to give oxygen from the rescuer's expired air.

1. Open the airway with the triple maneuver.
2. Close the nostrils with thumb and index finger.
3. Deep breath; seal the lips around the victim's mouth; exhale.
4. **Two slow breaths** (of half to 2 seconds per puff): good chest expansion, less gastric distension."""),
            ("Mouth to Nose and Mouth to Airway", """(`OMS Reference` [p1082])

**Mouth to nose:** when the mouth cannot be opened or a seal cannot be formed.

1. Tilt the head back with a hand on the forehead.
2. Close the victim's mouth.
3. Lift the lower jaw with the other hand.
4. Deep breath; seal lips around the nose; blow.
5. Let the victim exhale.

**Mouth to airway:** triple maneuver, close the nostrils, seal around the mouth, two slow breaths as above."""),
            ("Barrier Devices and Mouth to Mask", """(`OMS Reference` [p1082-p1083])

- **Barrier devices:** masks and face shields. Most masks have a **one-way valve** so exhaled air does not reach the rescuer. They should have **low resistance** or the rescuer tires.
- Cover mouth and nose with an airtight seal; same sequence and rate.

**Mouth to mask:** transparent mask with one-way valve mouthpiece, some with an oxygen adapter; reliable because **both hands** make the seal.

1. Place the mask around mouth and nose for an airtight seal.
2. Seal with the heel and thumb of each hand along the border.
3. Place the remaining mask along the bony margin of the jaw.
4. Lift the jaw while tilting the head.
5. Follow the mouth-to-mouth sequence."""),
        ],
        [("Mouth to mouth versus mouth to mask", ["Feature", "Mouth to mouth", "Mouth to mask"],
          [["Barrier", "None", "Mask with one-way valve"], ["Oxygen enrichment", "No", "Possible with adapter"], ["Seal", "Lips", "Both hands"]])],
        "the three expired air routes and the mask held with both hands.",
        [
            ("Three ways to check breathing?", "Listen at mouth, watch chest, auscultate"),
            ("Three expired air methods?", "Mouth to mouth, nose, airway"),
            ("How are nostrils closed?", "Thumb and index finger"),
            ("Number of initial breaths?", "Two"),
            ("Duration per puff in this chapter?", "Half to 2 seconds"),
            ("Why slow breaths?", "Good expansion and less gastric distension"),
            ("Indication for mouth to nose?", "Mouth cannot be opened or sealed"),
            ("Examples of barrier devices?", "Masks and face shields"),
            ("Role of the one-way valve?", "Stops exhaled air reaching the rescuer"),
            ("Property a barrier needs?", "Low resistance to gas flow"),
            ("Advantage of mouth to mask?", "Two hands make the seal"),
            ("Can oxygen be added?", "Yes, with an oxygen adapter"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "emerg_ch52_compression",
        "Basic Life Support: Circulation Check and External Cardiac Compression",
        "11 min read",
        [
            "The carotid is most easily felt between the trachea and large strap muscles (OMS Reference, p1083).",
            "Compress the lower half of the sternum with the heel of one hand over the other, elbows locked, shoulders over hands (p1083-p1084).",
            "Adult depth about 2 to 2.4 inches; release fully after each compression (p1084).",
            "The chapter prints two rates, 100-200 (p1083) and 80-100 (p1084) per minute; the current standard is 100-120.",
            "Optimal compression produces an adequate carotid pulse (p1084).",
        ],
        "Locked elbows and shoulders over the sternum: compress with body weight, not with arm muscles.",
        (
            ["Describe the technique of external cardiac compression."],
            ["External cardiac massage.", "One rescuer and two rescuer CPR."],
            ["Where are the hands placed?", "How deep should compression be in an adult?", "Why release after each compression?"],
        ),
        [
            ("Circulation Check", """(`OMS Reference` [p1083])

- The **carotid artery** is the most easily palpable, in the groove between the trachea and the large strap muscles; it may be felt when other pulses are not.
- No pulse: start external cardiac compression."""),
            ("Mechanism and Rate", """(`OMS Reference` [p1083])

- Pressure over the **lower half of the sternum**.
- Circulation results from a generalized rise in intrathoracic pressure from direct compression of the heart between sternum and vertebrae.
- With rescue breathing the blood carries oxygen.

| Where printed | Rate per minute |
|---|---|
| p1083 | 100-200 |
| p1084 | 80-100 |

**[WARNING] Source conflict (extra, not from the source):** neither is the current figure. AHA 2015 gives **100-120 per minute**. Answer 100-120."""),
            ("Hand Position and Posture", """(`OMS Reference` [p1083-p1084])

1. Victim supine on a firm surface.
2. Locate the lower margin of the rib cage.
3. Locate the lower sternum by running the fingers along the rib margin to the notch in the centre.
4. Heel of one hand on the lower half of the sternum, other hand on top; long axis of the hand along the long axis of the sternum.
5. Fingers interlocked.
6. **Elbows locked**, arms straight, **shoulders directly over the hands** so the thrust is straight down.
7. Depress an adult sternum about **2 to 2.4 inches** with body weight.
8. Release after each compression to let blood fill the chest and heart.
9. Compression takes **50%** of the compression-release cycle."""),
            ("Assessment During CPR", """(`OMS Reference` [p1084])

| Method | Look for |
|---|---|
| Inspection | Chest rise, depth of compression, hand position |
| Palpation | Return of pulse, peripheral pulse |
| Auscultation | Breath sounds, heart sounds |"""),
            ("One and Two Rescuer CPR", """(`OMS Reference` [p1084])

**One rescuer, as printed**

1. Determine unconsciousness and the position of the victim's spine.
2. Open the airway and give slow breaths.
3. Perform **18 compressions** to two ventilations.
4. Re-evaluate after **5 cycles**.
5. Check the carotid pulse; if absent, resume CPR.

**Two rescuers:** ratio of compression to ventilation **5:1**.

**[WARNING] Outdated (extra, not from the source):** current adult BLS uses **30:2** for one and two rescuers, as Chapter 51 states (p1072)."""),
        ],
        [("Ratios printed in the book", ["Chapter", "One rescuer", "Two rescuers"],
          [["Ch 51 (p1072)", "30:2", "Not stated separately"], ["Ch 52 (p1084)", "18:2", "5:1"]])],
        "the rescuer's posture over the chest with the hand position on the lower half of the sternum.",
        [
            ("Most easily palpable pulse?", "Carotid"),
            ("Site of compression?", "Lower half of the sternum"),
            ("Hand used to press?", "Heel, with the other on top"),
            ("Elbow position?", "Locked, arms straight"),
            ("Shoulder position?", "Directly over the hands"),
            ("Adult depth?", "2 to 2.4 inches"),
            ("Why release fully?", "To let blood return to chest and heart"),
            ("Share of cycle spent compressing?", "50%"),
            ("Current recommended rate (extra)?", "100-120 per minute"),
            ("Current ratio (extra)?", "30:2"),
            ("Sign of optimal compression?", "Adequate carotid pulse"),
            ("How is CPR checked by inspection?", "Chest rise, depth and hand position"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "emerg_ch52_acls",
        "Advanced Cardiac Life Support: Surveys and Drug Therapy",
        "13 min read",
        [
            "ACLS adds ECG monitoring, arrhythmia recognition, defibrillation, IV access and drugs (OMS Reference, p1084).",
            "Primary survey: airway, breathing, circulation, defibrillation; secondary: intubation, ventilation, circulatory support, differential diagnosis (p1084-p1085).",
            "Drugs are secondary to airway, ventilation, compression and defibrillation (p1085).",
            "Adrenaline is the drug of choice: 10 microgram/kg repeated every 5 minutes (p1085).",
            "Lignocaine 1 mg/kg then 0.5 mg/kg then infusion, maximum 3 mg/kg, for VT and ventricular premature contractions (p1085).",
        ],
        "Shock before syringe: compressions and defibrillation restore circulation, drugs only support them.",
        (
            ["Describe advanced cardiac life support and the drugs used in cardiac arrest."],
            ["Adrenaline in CPR.", "Sodium bicarbonate in cardiac arrest.", "ABCD of ACLS."],
            ["Which arrhythmias does lignocaine treat?", "Side effects of sodium bicarbonate?", "Action of adrenaline in arrest?"],
        ),
        [
            ("Definition of the Stage", """(`OMS Reference` [p1084])

- BLS helps restore circulation; **ACLS** evaluates and restores spontaneous circulatory function.
- Adds adjunctive equipment available in hospital: **ECG monitoring** with arrhythmia recognition, **defibrillation**, **IV access** and drug therapy."""),
            ("ACLS Surveys", """(`OMS Reference` [p1084-p1085])

Continue the ABC of BLS and **defibrillate first**.

| Letter | First ABCD | Second ABCD |
|---|---|---|
| A | Airway | Endotracheal intubation |
| B | Breathing | Assist ventilation |
| C | Circulation | Circulatory support, IV access, monitor, rhythm, blood pressure, medication |
| D | Defibrillation | Differential diagnosis: find and treat the cause |"""),
            ("Adrenaline", """(`OMS Reference` [p1085])

- Drug therapy is **secondary** to airway, ventilation, compression and defibrillation.
- Drugs: adrenaline, atropine, xylocaine, calcium, sodium bicarbonate.
- Vasopressors are the only drugs uniformly accepted for CPR since 1940; adrenaline is still the drug of choice.
- **Action:** alpha-adrenergic: raises peripheral resistance, aortic diastolic pressure, coronary perfusion pressure and myocardial blood flow.
- **Dose:** empirical **10 microgram/kg**, repeated every **5 minutes**."""),
            ("Atropine", """(`OMS Reference` [p1085])

- **Action:** vagolytic; enhances sinus node automaticity and atrioventricular conduction.
- **Indications:** asystole; bradycardia with hypotension.
- **Dose as printed:** adults 0.5 mg IV every 3-5 minutes up to a total of **0.4 mg per kg**; children 0.2 mg per kg, minimum 0.1 mg per kg to a maximum of 0.5 mg per kg.

**[WARNING] Source error (extra, not from the source):** the standard adult total is **0.04 mg/kg (about 3 mg)**, and the standard paediatric dose is **0.02 mg/kg, minimum 0.1 mg, maximum 0.5 mg** per dose. Atropine is no longer used for asystole."""),
            ("Lignocaine, Calcium and Sodium Bicarbonate", """(`OMS Reference` [p1085-p1086])

**Lignocaine (Xylocaine)**

- Ventricular tachycardia and ventricular premature contraction.
- **1 mg/kg**, then **0.5 mg/kg**, then infusion; maximum **3 mg/kg**.

**Calcium**

- Indications printed: hypocalcemia, hypercalcemia, calcium channel blocker overdose.
- **10 mg/kg**.

**Extra (not from the source):** "hypercalcemia" is an error; calcium is given for **hyperkalemia** and hypocalcemia.

**Sodium bicarbonate**

- Indications: metabolic acidosis, prolonged arrest, hyperkalemia.
- Side effects: hyperosmolarity, hypernatremia, hypercapnea, paradoxical intracellular acidosis.
- Dose: **1 mg/kg** as printed, half dose every 10 minutes; with blood gases, **0.3 x base deficit x weight in kg**.

**Extra (not from the source):** bicarbonate is dosed in **mEq**: 1 mEq/kg."""),
        ],
        [("Adrenaline versus atropine in arrest", ["Feature", "Adrenaline", "Atropine"],
          [["Class", "Alpha and beta agonist", "Vagal blocker"], ["Use", "All arrests", "Bradycardia with hypotension"], ["Printed dose", "10 microgram/kg 5 minutely", "0.5 mg 3-5 minutely"]])],
        "the two ABCD surveys of ACLS as a ladder with the five drugs beside them.",
        [
            ("What does ACLS add to BLS?", "ECG, defibrillation, IV access, drugs, airway equipment"),
            ("D in the first survey?", "Defibrillation"),
            ("D in the second survey?", "Differential diagnosis"),
            ("Drug of choice in arrest?", "Adrenaline"),
            ("Adrenaline dose per kg?", "10 microgram"),
            ("Which adrenergic action helps?", "Alpha: raises coronary perfusion pressure"),
            ("Indications of lignocaine?", "VT and ventricular premature contractions"),
            ("Maximum lignocaine?", "3 mg/kg"),
            ("Calcium dose?", "10 mg/kg"),
            ("Indications for bicarbonate?", "Acidosis, prolonged arrest, hyperkalemia"),
            ("Formula for bicarbonate?", "0.3 x base deficit x weight"),
            ("Paradoxical effect of bicarbonate?", "Intracellular acidosis"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "emerg_ch52_outcome",
        "Other CPR Drugs, Post-Arrest Complications and Outcome of Resuscitation",
        "8 min read",
        [
            "Dopamine 5-10 and dobutamine 2-5 microgram/kg (OMS Reference, p1086).",
            "CPR complications: rib fractures, gastric laceration or rupture, splenic rupture, pneumothorax (p1086).",
            "Ischemic injury affects kidney, brain, liver and others (p1086).",
            "Arrest under 6 minutes with CPR under 15 minutes gives a satisfactory outcome (p1086).",
            "Beyond those limits survival is almost nil (p1086).",
        ],
        "Remember the pair 6 and 15: arrest time and CPR time.",
        (
            ["What are the complications and outcome of cardiopulmonary resuscitation?"],
            ["Complications of CPR.", "Vasopressors and vasodilators in resuscitation."],
            ["Which factors decide outcome?", "Name two visceral injuries from CPR.", "What arrest time gives a good outcome?"],
        ),
        [
            ("Other Drugs as Printed", """(`OMS Reference` [p1086])

| Group | Drug | Dose per kg body weight |
|---|---|---|
| Other | Dopamine | 5-10 microgram |
| Other | Dobutamine | 2-5 microgram |
| Other | Calcium chloride | 5-10 microgram |
| Other | Amrinone | 0.75 microgram |
| Vasopressor | Norepinephrine (infusion) | 0.1 microgram |
| Vasopressor | Phenylephrine | 50-200 microgram |
| Vasodilator | Nitroglycerine (infusion) | 0.25-0.5 microgram |
| Vasodilator | Sodium nitroprusside | 0.25-0.5 microgram |

The page prints no time unit; infusions of these drugs are ordinarily per minute.

**[WARNING] Source errors (extra, not from the source):** calcium chloride is dosed in **mg/kg** (not microgram), the amrinone loading dose is **0.75 mg/kg**, and the usual phenylephrine bolus is 50-200 microgram **in total**, not per kg."""),
            ("Complications", """(`OMS Reference` [p1086])

**Complications of CPR**

- Rib fractures.
- Gastric laceration or rupture.
- Splenic rupture.
- Pneumothorax.

**Ischemic injury:** renal, cerebral, hepatic and others."""),
            ("Outcome", """(`OMS Reference` [p1086])

- Depends on age, cause, witnessed or unwitnessed arrest, rhythm and ischemia time.
- Neurological recovery is **50%**.

| Arrest time and CPR time | Outcome |
|---|---|
| Arrest under 6 minutes and CPR under 15 minutes | Satisfactory |
| Arrest over 6 minutes and CPR over 15 minutes | Chances of survival almost nil |"""),
        ],
        [("Good versus poor prognosis", ["Factor", "Good", "Poor"],
          [["Arrest time", "Under 6 minutes", "Over 6 minutes"], ["CPR time", "Under 15 minutes", "Over 15 minutes"]])],
        "a chart of complications of CPR by organ, with the 6 and 15 minute outcome rule.",
        [
            ("Dopamine dose?", "5-10 microgram/kg"),
            ("Dobutamine dose?", "2-5 microgram/kg"),
            ("Norepinephrine infusion?", "0.1 microgram/kg"),
            ("Two vasodilators listed?", "Nitroglycerine and sodium nitroprusside"),
            ("Skeletal complication of CPR?", "Rib fractures"),
            ("Abdominal injuries?", "Gastric and splenic rupture"),
            ("Lung complication?", "Pneumothorax"),
            ("Organs with ischemic injury?", "Kidney, brain, liver"),
            ("Factors affecting outcome?", "Age, cause, witnessed, rhythm, ischemia time"),
            ("Neurological recovery?", "50%"),
            ("Good arrest time?", "Less than 6 minutes"),
            ("Good CPR time?", "Less than 15 minutes"),
        ],
    ),
]
