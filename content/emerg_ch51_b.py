# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 17, Management of Medical Emergencies
Chapter 51: Management of Medical Emergencies in Dental Clinic
(OMS Reference, PDF pages 1065-1079), part B

7. Vasovagal syncope and hyperventilation
8. Asthma and anaphylaxis
9. Hypoglycemia and hyperglycemia
10. Angina and myocardial infarction
11. Seizure and drug overdose
12. Foreign body aspiration and cricothyrotomy
13. Hypotension and hypertension
14. Stroke and transient ischemic attack
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.emerg_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "emerg_ch51_syncope",
        "Vasovagal Syncope and Hyperventilation",
        "11 min read",
        [
            "Syncope is sudden, transient loss of consciousness with spontaneous recovery, and the commonest emergency in dental practice (OMS Reference, p1073).",
            "Mechanism: vagus-mediated reflex bradycardia with or without peripheral vasodilatation (p1073).",
            "Treatment: supine with legs slightly raised, aromatic ammonia, airway, monitoring, oxygen (p1073-p1074).",
            "Hyperventilation lowers PaCO2 below 35 mm Hg and can raise pH to 7.55 (p1074).",
            "Hyperventilation is the only emergency where oxygen is not used; no paper bag (p1074).",
        ],
        "Both patients feel faint. The syncope patient is pale with a slow pulse; the hyperventilating patient is breathing hard with a fast pulse and tingling hands.",
        (
            ["Define syncope. Describe its pathophysiology, clinical features and management."],
            ["Vasovagal syncope.", "Hyperventilation."],
            ["Why is the pulse slow in syncope?", "How is PaCO2 raised safely?", "Which emergency does not need oxygen?"],
        ),
        [
            ("Syncope: Definition and Mechanism", """(`OMS Reference` [p1073])

> **Syncope:** "Syncope is defined as sudden, transient loss of consciousness with spontaneous recovery."

- The **most common medical emergency** in dental practice.
- Predisposing factors: extreme anxiety, fear, pain.
- Inadequate blood to the brain from **vagus-mediated reflex bradycardia**, with or without peripheral vasodilatation."""),
            ("Syncope: Features and Prevention", """(`OMS Reference` [p1073])

- Light headedness, dizziness, pallor, nausea, sweating, visual disturbance, fainting.
- Pulse **slow and feeble** (bradycardia and hypotension).
- Prevention: stress reduction protocols, good communication, reassurance."""),
            ("Syncope: Management", """(`OMS Reference` [p1073-p1074])

1. Position **supine with legs slightly raised**.
2. Aromatic ammonia as a respiratory stimulant: cerebral perfusion improves and consciousness returns quickly.
3. Assess the airway; monitor vital signs.
4. Oxygen by Ventimask or nasal cannula.
5. Nonresolving hypotension is treated as hypotension."""),
            ("Hyperventilation: Mechanism", """(`OMS Reference` [p1074])

> **Hyperventilation:** "Some patients because of extreme anxiety and fear may start to breathe rapidly and deeply. This conscious overdrive of ventilation is known as hyperventilation."

1. Excess washout of CO2: **PaCO2 below 35 mm Hg**.
2. Hypocapnea constricts cerebral vessels: light headedness and dizziness.
3. Continued overbreathing: **respiratory alkalosis**, pH up to **7.55**.
4. Catecholamine release: palpitations, tachycardia, trembling, sweating.
5. Anxiety increases breathing further: a **vicious cycle**.
6. Tingling, muscle twitching and carpopedal tetany-like features, attributed to hypokalemia and hypocalcemia."""),
            ("Hyperventilation: Management", """(`OMS Reference` [p1074])

- Break the cycle: reassure and ask the patient to breathe slowly and normally.
- **Only emergency in which oxygen is not called for.**
- **Do not use paper bag rebreathing:** dangerously high CO2.
- Most effective way to raise PaCO2: breathe through **cupped hands** over nose and mouth, or through a detached oxygen mask with holes for excess CO2 release.
- Refractory cases: **diazepam or midazolam** sedation."""),
        ],
        [("Syncope versus hyperventilation", ["Feature", "Syncope", "Hyperventilation"],
          [["Pulse", "Slow, feeble", "Fast, palpitations"], ["Breathing", "Not the primary problem", "Rapid and deep"], ["Consciousness", "Lost briefly", "Light headed, dizzy"], ["Oxygen", "May be given", "Not given"]])],
        "the hyperventilation vicious cycle, and the supine legs-raised position for syncope.",
        [
            ("Define syncope.", "Sudden transient loss of consciousness with spontaneous recovery"),
            ("Commonest dental emergency?", "Syncope"),
            ("Nerve responsible for the bradycardia?", "Vagus"),
            ("Position in syncope?", "Supine with legs slightly raised"),
            ("Stimulant used?", "Aromatic ammonia"),
            ("PaCO2 in hyperventilation?", "Below 35 mm Hg"),
            ("Acid-base change?", "Respiratory alkalosis"),
            ("Blood pH may reach?", "7.55"),
            ("Why dizziness?", "Cerebral vasoconstriction from hypocapnea"),
            ("Safe way to rebreathe?", "Cupped hands over nose and mouth"),
            ("Why no paper bag?", "Dangerously high CO2"),
            ("Drug in refractory cases?", "Diazepam or midazolam"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "emerg_ch51_asthma_anaphylaxis",
        "Asthma and Bronchospasm; Allergic Reaction and Anaphylaxis",
        "13 min read",
        [
            "Asthma is increased contractile response of small airway smooth muscle; triggers include anxiety, aerosols, aspirin and NSAIDs (OMS Reference, p1074).",
            "Seat upright, give oxygen 4-6 L/min and salbutamol puffs every minute for 5 minutes (p1074-p1075).",
            "Anaphylaxis is a type I reaction; epinephrine is the treatment of choice, 0.3 mg IM of 1:1,000 (p1075).",
            "Pheniramine maleate 22.5-45 mg IM for slow-onset, mainly skin reactions (p1075).",
            "Saline 25-30 mL/kg, hydrocortisone 100 mg after stabilization, cricothyrotomy for refractory laryngeal edema (p1075).",
        ],
        "Asthmatic sits up, anaphylactic with low pressure lies down; both get oxygen, and adrenaline is never delayed in anaphylaxis.",
        (
            ["Define anaphylaxis. Describe the clinical features and management of anaphylactic reaction in the dental clinic."],
            ["Acute asthmatic attack in the dental chair.", "Role of adrenaline in anaphylaxis."],
            ["Why IM and not subcutaneous adrenaline?", "Which analgesics provoke asthma?", "Drug of choice in mild allergy?"],
        ),
        [
            ("Asthma: Features and Prevention", """(`OMS Reference` [p1074])

> **Asthma:** "Asthma is characterized by increased contractile response of smooth muscles of small airways."

- **Extrinsic** (allergic) or **intrinsic** (nonallergic).
- Dental triggers: anxiety, aerosolized particulate matter, drugs such as **aspirin and NSAIDs**.
- Coughing, wheezing, dyspnea, air hunger.
- Ask known asthmatics to bring their inhaler; prophylactic use is advisable; keep a bronchodilator at the chairside."""),
            ("Asthma: Management", """(`OMS Reference` [p1074-p1075])

1. Seat **upright**.
2. Oxygen **4-6 L/min** by face mask (or nasal cannula).
3. Puffs from the patient's inhaler or the kit salbutamol, repeated **every minute for 5 minutes** or until better; inhaled drug is as effective as IV.
4. Status asthmaticus where inhaler fails: consider **IV salbutamol**.
5. **Hydrocortisone 100 mg IV** may prevent relapse.
6. **Epinephrine 0.3 mg IM** as a last resort or without IV access (subcutaneous is no longer thought most efficacious).
7. Monitor vital signs and keep saturation **above 90%**.

**Seek medical help:** nonresolving wheeze, cyanosis, bradycardia, slow respiratory rate, deteriorating mental state."""),
            ("Allergic Reaction and Anaphylaxis: Definition and Features", """(`OMS Reference` [p1075])

> **Allergic reaction:** "An allergic reaction is antigen and antibody reaction to a substance (allergen) to which the patient has been previously sensitized."

- Ranges from life-threatening **type I (anaphylaxis)** to **type IV** (delayed hypersensitivity).
- Common allergens here: antibiotics, local anesthetics, latex; penicillins can cause true anaphylaxis.

| System | Features |
|---|---|
| Skin (commonest) | Itching, redness, rash, urticaria |
| Lungs | Severe bronchospasm |
| Larynx | Edema and spasm: life-threatening |
| Gut and others | Nausea, vomiting, diarrhea, rhinitis, conjunctivitis |
| Circulation | Vasodilatation, hypotension, possible cardiac arrest |"""),
            ("Mild Allergy: Antihistamine", """(`OMS Reference` [p1075])

- For slow-onset, mainly cutaneous reactions, **pheniramine maleate (Avil)** is the drug of choice.
- **22.5-45 mg IM**, then **25 mg orally 3-4 times a day for 2 days**.
- IV: dilute in **10 mL distilled water** (irritates the vein)."""),
            ("Anaphylaxis: Management", """(`OMS Reference` [p1075])

- A true emergency. Bronchospasm or laryngeal edema calls for **early epinephrine**.
- Epinephrine reverses the action of histamine and blocks further release.
- **0.3 mg IM (1:1,000)**, or with venous access **1-3 mL of 1:10,000** slowly over 5 minutes, titrated closely (severe hypertension, fatal arrhythmias).
- It is the only kit drug kept **preloaded**.
- **IM, not subcutaneous:** skin vessels have only alpha receptors, so adrenaline constricts them and delays its own absorption; muscle vessels have beta-2 receptors that dilate and speed absorption.

**Supportive care at the same time**

1. Airway, vital signs, oxygen.
2. Normal saline **25-30 mL/kg** quickly (fluid shifts out of the vessels).
3. **Hydrocortisone 100 mg** once stabilized.
4. Unrelieved severe laryngeal edema and spasm: **cricothyrotomy**.
5. Tell the patient the allergen so it can be avoided."""),
        ],
        [("Asthma versus anaphylaxis", ["Feature", "Asthma", "Anaphylaxis"],
          [["Blood pressure", "Usually kept", "Falls"], ["Skin", "Usually normal", "Rash, urticaria"], ["First drug", "Salbutamol", "Adrenaline"], ["Position", "Upright", "Supportive, treat hypotension"]])],
        "an anaphylaxis flowchart: stop allergen, call help, adrenaline 0.3 mg IM, airway and oxygen, saline, hydrocortisone, cricothyrotomy if needed.",
        [
            ("What is the airway fault in asthma?", "Increased contraction of small airway smooth muscle"),
            ("Drugs that provoke asthma?", "Aspirin and other NSAIDs"),
            ("Position in asthma?", "Upright"),
            ("Oxygen flow in asthma?", "4-6 L/min"),
            ("Frequency of salbutamol puffs?", "Every minute for 5 minutes"),
            ("Type of hypersensitivity in anaphylaxis?", "Type I"),
            ("Commonest organ in allergy?", "Skin"),
            ("Drug of choice in anaphylaxis?", "Epinephrine"),
            ("IM dose?", "0.3 mg of 1:1,000"),
            ("Why not subcutaneous?", "Only alpha receptors there, absorption delayed"),
            ("Fluid volume?", "25-30 mL/kg saline"),
            ("Drug of choice in mild allergy?", "Pheniramine maleate"),
            ("Only preloaded drug?", "Epinephrine"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "emerg_ch51_glycemic",
        "Hypoglycemia and Hyperglycemia in the Dental Clinic",
        "8 min read",
        [
            "Hypoglycemia is commoner and sudden; hyperglycemia takes days or weeks to develop (OMS Reference, p1075).",
            "Hypoglycemic skin is cold and wet; hyperglycemic skin is flushed and dry (p1075).",
            "The commonest cause of hypoglycemia is a missed meal (p1076).",
            "Conscious: glucose to drink or chew; unconscious: 25-50 mL of 50% dextrose IV or 1 mg glucagon IM (p1076).",
            "Hyperglycemia: supportive care and shift to hospital (p1076).",
        ],
        "When in doubt about which it is, give sugar: the book stresses that hypoglycemia is the sudden and more dangerous one, and confirm with the glucometer.",
        (
            ["Describe the features and management of hypoglycemia in a diabetic dental patient."],
            ["Differentiate hypoglycemia from hyperglycemia.", "Hypoglycemia."],
            ["Commonest cause of hypoglycemia?", "Which skin finding suggests it?", "What is given to an unconscious patient?"],
        ),
        [
            ("Background", """(`OMS Reference` [p1075])

- Diabetics are prone to both hypoglycemic and hyperglycemic events; in dentistry hypoglycemia is commoner.
- Hypoglycemia can be **sudden and more dangerous**; hyperglycemia takes **days or weeks**.
- Lack of glucose to the brain: confusion, restlessness, headache or bizarre behaviour, then loss of consciousness.
- Loss of consciousness from hyperglycemia is extremely unlikely in a dental clinic."""),
            ("Differentiation", """(`OMS Reference` [p1075])

| Sign | Hyperglycemia | Hypoglycemia |
|---|---|---|
| Skin | Flushed and dry | Cold and wet |
| Blood pressure | Low (hypovolemia) | May be raised |
| Breath | Fruity sweet odour (ketoacidosis) | Not stated |
| Onset | Days or weeks | Sudden |

A glucometer confirms the diagnosis."""),
            ("Prevention and Management", """(`OMS Reference` [p1076])

- **Commonest cause: missed meal.** Make sure diabetics eat before and after treatment.

**Hypoglycemia**

1. Conscious: glucose or sugar to drink or chew.
2. Unconscious: **25-50 mL of 50% dextrose IV**, or **1 mg glucagon IM**.
3. Vital signs and BLS protocol as for any unconscious patient.

**Hyperglycemia**

- Supportive only; shift to a nearby hospital for definitive management."""),
        ],
        [("Hypoglycemia versus hyperglycemia", ["Feature", "Hypoglycemia", "Hyperglycemia"],
          [["Frequency in dentistry", "Common", "Less common"], ["Skin", "Cold, wet", "Flushed, dry"], ["Clinic treatment", "Sugar, dextrose, glucagon", "Support and refer"]])],
        "a decision chart: conscious versus unconscious hypoglycemia, and referral for hyperglycemia.",
        [
            ("Which is commoner in the dental clinic?", "Hypoglycemia"),
            ("Which develops over days?", "Hyperglycemia"),
            ("Skin in hypoglycemia?", "Cold and wet"),
            ("Skin in hyperglycemia?", "Flushed and dry"),
            ("Breath in ketoacidosis?", "Fruity sweet"),
            ("Why is pressure low in hyperglycemia?", "Hypovolemia"),
            ("Commonest cause of hypoglycemia?", "Missed meal"),
            ("Chairside test?", "Glucometer"),
            ("Conscious patient treatment?", "Oral glucose"),
            ("IV treatment?", "25-50 mL of 50% dextrose"),
            ("IM alternative?", "Glucagon 1 mg"),
            ("Hyperglycemia management?", "Supportive care and hospital referral"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "emerg_ch51_chest_pain",
        "Angina Pectoris and Acute Myocardial Infarction",
        "9 min read",
        [
            "Angina: chest pain from inadequate blood supply, brief, settling within 5 minutes without permanent damage (OMS Reference, p1076).",
            "Infarction: clot in a coronary artery with permanent muscle damage and irritable, arrhythmia-prone myocardium (p1076).",
            "Pain radiates to shoulders, arm, neck, jaw, upper abdomen (p1076).",
            "Nitroglycerin 0.4 mg every 5 minutes, not more than three tablets in 15 minutes; contraindicated with hypotension (p1076).",
            "Aspirin 150-325 mg chewed, then cardiologist as early as possible (p1076).",
        ],
        "Jaw pain that comes with effort and goes with rest is not a tooth.",
        (
            ["How will you manage a patient who develops chest pain in the dental chair?"],
            ["Angina pectoris.", "Acute myocardial infarction.", "Nitroglycerin."],
            ["How long does an anginal episode last?", "Dose of aspirin?", "When is nitroglycerin contraindicated?"],
        ),
        [
            ("Definitions and Features", """(`OMS Reference` [p1076])

> **Angina:** "Angina is feeling of chest pain due to inadequate blood supply to heart."

> **Acute myocardial infarction:** "Acute myocardial infarction is due to development of clot in one of the coronary arteries. There is lack of blood supply to the heart muscle with permanent damage."

- Angina is from narrowing or spasm of a coronary artery; directly related to stress, anxiety or exercise; settles within **5 minutes**.
- In both: chest pain, heaviness, shortness of breath, nausea, vomiting; radiation to **shoulders, arm, neck, jaw, upper abdomen**."""),
            ("Goals and Angina Management", """(`OMS Reference` [p1076])

- Goal: **decrease cardiac oxygen demand or increase supply**.

1. Supplemental oxygen by mask or nasal cannula.
2. **Nitroglycerin**, the single most effective vasodilator here: **0.4 mg sublingual every 5 minutes**, not more than three tablets over 15 minutes.
3. Side effects: flushing, pounding head, tachycardia, hypotension. **Contraindicated with concurrent hypotension.**"""),
            ("Myocardial Infarction and Arrest", """(`OMS Reference` [p1076])

- Out of hospital: **aspirin 150-325 mg**, for example four 75 mg tablets chewed and swallowed. The source calls aspirin antifibrinolytic here.
- Shift to a cardiologist as early as possible.
- If it progresses to cardiac arrest: **BLS and CPR with an AED**.

**Extra (not from the source):** aspirin is an **antiplatelet** drug, not an antifibrinolytic; the source's own drug section (p1071) calls it antiplatelet."""),
        ],
        [("Angina versus myocardial infarction", ["Feature", "Angina", "Myocardial infarction"],
          [["Cause", "Narrowing or spasm", "Clot"], ["Duration", "Within 5 minutes", "Persists"], ["Damage", "None permanent", "Permanent"], ["Nitroglycerin", "Relieves", "No relief"]])],
        "a chest pain algorithm: stop, oxygen, nitroglycerin, no relief means aspirin and transfer, arrest means CPR and AED.",
        [
            ("Define angina.", "Chest pain due to inadequate blood supply to the heart"),
            ("Cause of infarction?", "Clot in a coronary artery"),
            ("How long does angina last?", "Usually within 5 minutes"),
            ("Sites of radiation?", "Shoulders, arm, neck, jaw, upper abdomen"),
            ("Two goals of treatment?", "Reduce oxygen demand or raise supply"),
            ("Nitroglycerin dose?", "0.4 mg sublingual"),
            ("Repeat interval?", "Every 5 minutes"),
            ("Maximum in 15 minutes?", "Three tablets"),
            ("Contraindication to nitroglycerin?", "Hypotension"),
            ("Aspirin dose?", "150-325 mg chewed"),
            ("No relief with nitroglycerin suggests?", "Evolving infarction"),
            ("Arrest in the chair?", "CPR and AED"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "emerg_ch51_seizure_overdose",
        "Seizures and Drug Overdose Reactions (Lidocaine, Opioid, Benzodiazepine)",
        "12 min read",
        [
            "Dental causes of seizure: epilepsy (most), hypoglycemia, hypoxia, local anesthetic overdose (OMS Reference, p1076).",
            "Active seizure usually lasts 1-2 minutes; do not restrain, put nothing in the mouth, do not ventilate during it (p1076).",
            "Status epilepticus: diazepam 10 mg IV over 2 minutes; children 0.2-0.5 mg/kg (p1076).",
            "Lidocaine toxicity has no antidote; support airway and circulation (p1077).",
            "Naloxone half-life 30-90 minutes and flumazenil 40-80 minutes, so re-sedation is possible (p1077).",
        ],
        "Protect the patient from the room, not the room from the patient: turn on the side, pad the head, do not hold the limbs.",
        (
            ["Describe the management of a generalized seizure and of local anesthetic toxicity in the dental clinic."],
            ["Status epilepticus.", "Lidocaine overdose.", "Reversal of sedation overdose."],
            ["What should not be done during a seizure?", "Is there an antidote for lidocaine?", "Half-life of flumazenil?"],
        ),
        [
            ("Seizure: Definition and Features", """(`OMS Reference` [p1076])

> **Seizure or convulsions:** "Seizure or convulsions is an abnormal electrical activity of brain, resulting in attack involving changes in consciousness, motor activity or altered sensory phenomenon."

- Most patients have **epilepsy**; also hypoglycemia, hypoxia, local anesthetic overdose.
- Tonic-clonic: muscles contract, consciousness lost, apnea, cyanosis, tongue biting; clonic phase with waves of contraction and relaxation; injury risk.
- Mostly self-limiting; active seizure **1-2 minutes**; postictal drowsiness, fatigue, confusion."""),
            ("Seizure: Management", """(`OMS Reference` [p1076])

**Do not**

- Restrain the movements.
- Put any object in the mouth.
- Attempt ventilation during the active phase.

**Do**

1. Turn the patient to the side to protect the airway.
2. Place protective padding under the head.
3. Afterwards monitor airway and vital signs; oxygen by mask or cannula.
4. **Status epilepticus:** diazepam **10 mg IV over 2 minutes**; children **0.2-0.5 mg/kg IV**.
5. Refer to the neurologist for anticonvulsant dose adjustment."""),
            ("Drug Overdose: Causes and Lidocaine", """(`OMS Reference` [p1076-p1077])

- Causes: excess dose, inadvertent intravascular injection, rapid administration.
- Seen with local anesthetic; with sedation, opioids and benzodiazepines.

| Phase of lidocaine toxicity | Features |
|---|---|
| Excitatory | Restlessness, agitation, confusion, blurred vision, ringing or buzzing in ears, fasciculations, tremors, seizures |
| Depressive | Hypotension, bradycardia, respiratory and cardiac arrest |

**Management:** maintain airway and circulation, oxygen, monitor vital signs, BLS. **No antidote:** support until recovery."""),
            ("Opioid and Benzodiazepine Reversal", """(`OMS Reference` [p1077])

| Feature | Naloxone | Flumazenil |
|---|---|---|
| For | Opioid respiratory depression | Midazolam and diazepam sedation |
| Dose | 0.4 mg (1 mL) IM, IV or sublingual | 0.2 mg (2 mL) IV every 1-2 minutes, maximum 1 mg |
| Half-life | 30-90 minutes | 40-80 minutes |
| Caution | Shorter than most opioids except fentanyl: re-sedation | Shorter than most benzodiazepines; use only if they were given IV; observe 1 hour |"""),
        ],
        [("Lidocaine toxicity phases", ["Feature", "Early", "Late"],
          [["Nervous system", "Agitation, tinnitus, tremor, seizure", "Depression"], ["Circulation", "Not stated", "Hypotension, bradycardia, arrest"]])],
        "a seizure management ladder, and the two phases of lidocaine toxicity.",
        [
            ("Commonest cause of seizure?", "Epilepsy"),
            ("Dental causes besides epilepsy?", "Hypoglycemia, hypoxia, local anesthetic overdose"),
            ("Usual length of active seizure?", "1-2 minutes"),
            ("Features after a seizure?", "Drowsiness, fatigue, confusion"),
            ("Object in the mouth?", "Never"),
            ("Position during seizure?", "Turned to the side"),
            ("Diazepam in status epilepticus?", "10 mg IV over 2 minutes"),
            ("Children's diazepam dose?", "0.2-0.5 mg/kg IV"),
            ("Early sign of lidocaine toxicity in the ear?", "Ringing or buzzing"),
            ("Antidote for lidocaine?", "None"),
            ("Half-life of naloxone?", "30-90 minutes"),
            ("Observe after flumazenil for?", "One hour"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "emerg_ch51_foreign_body",
        "Choking, Foreign Body Aspiration and Cricothyrotomy",
        "11 min read",
        [
            "About 90% of swallowed objects pass without complications; sharp ones such as reamers and files need an urgent gastroenterologist (OMS Reference, p1077).",
            "Narrowest airway: glottis in adults, subglottis in children below 5 (p1077).",
            "Severe obstruction: weak cough, cannot breathe, speak or cry (p1077).",
            "Children under 1 year: back slaps and chest thrusts, head down (p1077).",
            "Cricothyrotomy: 1-1.5 cm horizontal incision in the lower third of the membrane; tube 4-4.5 (p1077).",
        ],
        "A file that is coughing the patient is in the airway; a silent swallow still needs a radiograph and a specialist if it is sharp.",
        (
            ["Describe the management of foreign body aspiration in the dental clinic, including cricothyrotomy."],
            ["Heimlich maneuver.", "Cricothyrotomy."],
            ["Narrowest part of a child's airway?", "Why is cricothyrotomy preferred to tracheostomy?", "Which needle can puncture the membrane?"],
        ),
        [
            ("Swallowed Versus Aspirated", """(`OMS Reference` [p1077])

- A dental instrument, extracted tooth or material may slip into the oropharynx.
- Usually swallowed to the stomach; about **90%** pass through the gut without complications.
- **Sharp** object (reamer, file): urgent gastroenterologist consultation.
- Rarely enters the airway: larynx at the glottis (subglottis in children under 5), or via the trachea into a bronchus.
- A foreign body in larynx or bronchus is an **acute emergency** needing urgent removal.
- Airway obstruction is a leading cause of death in children below 5."""),
            ("Mild and Severe Obstruction", """(`OMS Reference` [p1077])

| Grade | Features |
|---|---|
| Mild | Cough reflex; the object may be coughed out |
| Severe | Weak or ineffective cough; cannot breathe, speak or cry |"""),
            ("Removal", """(`OMS Reference` [p1077])

1. Object visible in the oropharynx: **Magill forceps** or high volume suction; a laryngoscope improves vision.
2. Encourage coughing and expectoration.
3. Severe obstruction: **Heimlich maneuver** and abdominal thrusts.
4. Under 1 year: **back slaps and chest thrusts**, head down.
5. If these fail: surgical airway."""),
            ("Cricothyrotomy", """(`OMS Reference` [p1077-p1078])

> "Cricothyrotomy is the procedure of making an opening in cricothyroid membrane."

The ASA recommends it as the procedure of choice for emergency airway: minimal complications compared with tracheostomy, quick, minimal equipment.

1. Vertical midline incision with a scalpel over the cricothyroid area through skin, subcutaneous tissue and deep fascia; ignore skin-edge bleeding for now.
2. Identify the cricothyroid membrane.
3. Make a **1-1.5 cm horizontal incision** in its **inferior one-third**, towards the cricoid. Air may bubble.
4. Enlarge with a nasal speculum, or insert and rotate the back end of the scalpel handle.
5. Insert a **No. 4-4.5** tracheostomy or endotracheal tube.
6. Attach oxygen and ventilate.

**Alternative:** a **13 gauge, one inch** needle through the membrane; commercial kits are recommended for the emergency kit.

Once stable, a pulmonologist removes the object. An object in one bronchus is not an acute emergency, as the patient is breathing: there is time to plan."""),
        ],
        [("Object in larynx versus one bronchus", ["Feature", "Larynx", "One bronchus"],
          [["Breathing", "Partial or complete obstruction", "Patient breathing"], ["Urgency", "Immediate", "Planned removal"]])],
        "the neck with thyroid cartilage, cricothyroid membrane and cricoid, marking the horizontal incision.",
        [
            ("Share of swallowed objects passing safely?", "About 90%"),
            ("Sharp dental object swallowed?", "Urgent gastroenterologist consultation"),
            ("Narrowest airway in adults?", "Glottis"),
            ("Narrowest airway under 5 years?", "Subglottis"),
            ("Features of severe obstruction?", "Weak cough; cannot breathe, speak or cry"),
            ("Instrument to grasp a visible object?", "Magill forceps"),
            ("Manoeuvre in adults?", "Heimlich"),
            ("Manoeuvre under 1 year?", "Back slaps and chest thrusts, head down"),
            ("Membrane opened in emergency airway?", "Cricothyroid"),
            ("Size of membrane incision?", "1-1.5 cm horizontal"),
            ("Tube size?", "4-4.5"),
            ("Needle for puncture?", "13 gauge, one inch"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 13
    _topic(
        "emerg_ch51_bp",
        "Hypotension and Hypertension in the Dental Chair",
        "10 min read",
        [
            "Hypotension is systolic below 90 mm Hg; the commonest dental cause is vasovagal syncope (OMS Reference, p1078).",
            "Orthostatic hypotension in the elderly: raise the chair slowly (p1078).",
            "Atropine 0.5 mg every 5 minutes to 3 mg for hypotension with bradycardia (p1078).",
            "Do not lower blood pressure if stroke is suspected (p1078).",
            "Sublingual nifedipine is no longer recommended; esmolol 0.5 mg/kg over 1 minute (p1079).",
        ],
        "Match the drug to the pulse: slow pulse gets atropine, normal or fast pulse gets fluids, ephedrine or phenylephrine.",
        (
            ["How will you manage hypotension and hypertensive episodes in the dental clinic?"],
            ["Postural hypotension.", "Hypertensive emergency in the dental chair."],
            ["Which drug for hypotension with bradycardia?", "Why is nifedipine avoided?", "When must blood pressure not be lowered?"],
        ),
        [
            ("Hypotension: Causes and First Aid", """(`OMS Reference` [p1078])

- **Systolic below 90 mm Hg**: inadequate cerebral perfusion and loss of consciousness.
- Commonest dental cause: **vasovagal syncope**, with pulse usually **below 50**.
- Supine with legs elevated usually restores it.
- **Hypovolemia**, particularly in fasting patients.
- **Orthostatic (postural) hypotension:** elderly patients standing after a long appointment: raise the chair slowly and let them get up slowly."""),
            ("Hypotension: Drugs", """(`OMS Reference` [p1078])

| Drug | When | Dose |
|---|---|---|
| **Atropine** | With bradycardia (vasovagal) | 0.5 mg IM or IV, every 5 minutes up to 3 mg |
| **Normal saline** | To raise pressure | Rapid infusion |
| **Ephedrine** | Normal heart | 25 mg IM or sublingual; may repeat in 5 minutes |
| **Phenylephrine** | Normal heart rate or tachycardia; alpha agonist | 10 mg/mL ampoule diluted to 0.1 mg/mL; 0.1-0.2 mg (1-2 mL) increments IV slowly |

The source spells the last drug "Phenylnephrine"."""),
            ("Hypertension", """(`OMS Reference` [p1078])

- Transient rises with pain or restlessness in long procedures; rarely need more than a time out.
- With chest pain, headache or visual disturbance, drugs may be needed.
- **If stroke is suspected** (aphasia, paresthesia, paralysis), **do not lower the blood pressure**.
- A known hypertensive who missed medication should take the usual dose."""),
            ("Esmolol and Nifedipine", """(`OMS Reference` [p1079])

- **Esmolol:** selective beta-1 blocker; brief duration (10-30 minutes); 10 mg/mL multidose vial; **0.5 mg/kg over 1 minute**, titrated with 20 mg (1-2 mL) increments every 1-2 minutes against repeated blood pressure and heart rate.
- Also useful in narrow complex and supraventricular tachycardia.
- **Sublingual nifedipine (opened capsule) is no longer recommended:** excessive fall in pressure can precipitate infarction or stroke."""),
        ],
        [("Atropine versus ephedrine", ["Feature", "Atropine", "Ephedrine"],
          [["Pulse", "Slow", "Normal heart"], ["Action", "Vagal block", "Alpha and beta agonist"], ["Dose", "0.5 mg, max 3 mg", "25 mg"]])],
        "a hypotension decision chart by pulse rate, and the rule for stroke with high blood pressure.",
        [
            ("Define hypotension.", "Systolic pressure below 90 mm Hg"),
            ("Commonest dental cause?", "Vasovagal syncope"),
            ("Pulse in vasovagal attack?", "Usually below 50"),
            ("Who gets orthostatic hypotension?", "Elderly after long appointments"),
            ("Atropine dose and maximum?", "0.5 mg, up to 3 mg"),
            ("Ephedrine dose?", "25 mg"),
            ("Action of phenylephrine?", "Alpha agonist vasoconstriction"),
            ("Usual treatment of transient hypertension?", "A time out to calm down"),
            ("Signs suggesting stroke?", "Aphasia, paresthesia, paralysis"),
            ("Lower pressure in suspected stroke?", "No"),
            ("Why is sublingual nifedipine avoided?", "Excessive fall can cause infarction or stroke"),
            ("Esmolol dose?", "0.5 mg/kg over 1 minute"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 14
    _topic(
        "emerg_ch51_stroke",
        "Cerebrovascular Accident and Transient Ischemic Attack",
        "6 min read",
        [
            "Stroke and TIA are caused by interruption of blood supply to the brain (OMS Reference, p1079).",
            "Typical patient: elderly with uncontrolled hypertension, diabetes and atherosclerosis (p1079).",
            "TIA symptoms recover spontaneously, usually within 24 hours, and warn of a major stroke (p1079).",
            "Stroke: altered consciousness, headache, vomiting, aphasia, facial paralysis, paraesthesia, hemiparesis (p1079).",
            "Management: recognize and shift urgently to hospital, with BLS measures meanwhile (p1079).",
        ],
        "A TIA that has fully recovered is still an urgent referral.",
        (
            ["How will you recognize and manage a stroke in the dental clinic?"],
            ["Transient ischemic attack.", "Cerebrovascular accident."],
            ["How soon does a TIA resolve?", "Who is at risk?", "What is done while waiting for transport?"],
        ),
        [
            ("Definition and Risk", """(`OMS Reference` [p1079])

> **Cerebrovascular accident and transient ischemic attack:** "Cerebrovascular accident (stroke) and transient ischemic attack (TIA) is caused by interruption of blood supply to brain."

- Usually elderly with uncontrolled hypertension, diabetes, atherosclerosis.
- The event may be **ischemic or hemorrhagic**."""),
            ("Transient Ischemic Attack", """(`OMS Reference` [p1079])

- Short lived; recovers spontaneously, usually within **24 hours**.
- Slurred speech; temporary numbness or paralysis of face, arm or leg; monocular diplopia; loss of balance and coordination.
- A **warning** of a major ischemic event: refer immediately to a neurologist."""),
            ("Stroke: Features and Management", """(`OMS Reference` [p1079])

**Features:** altered consciousness, headache, nausea, vomiting, inability to speak, facial paralysis, paraesthesia, hemipalsy.

**Management**

1. Recognize and shift urgently to a nearby hospital; early treatment is crucial in certain types.
2. Meanwhile BLS: position to prevent aspiration, suction to maintain the airway, monitor vital signs, give oxygen.
3. Do not lower blood pressure when stroke is suspected (p1078)."""),
        ],
        [("TIA versus stroke", ["Feature", "TIA", "Stroke"],
          [["Duration", "Recovers within about 24 hours", "Persists"], ["Action", "Immediate neurologist referral", "Urgent hospital transfer"]])],
        "a recognition chart for stroke signs with the actions taken before transfer.",
        [
            ("Cause of stroke and TIA?", "Interruption of blood supply to the brain"),
            ("Two mechanisms?", "Ischemic or hemorrhagic"),
            ("Risk factors?", "Age, uncontrolled hypertension, diabetes, atherosclerosis"),
            ("TIA recovery time?", "Usually within 24 hours"),
            ("Why is TIA important?", "It warns of a major stroke"),
            ("Visual symptom of TIA?", "Monocular diplopia"),
            ("Speech sign?", "Slurred speech or inability to speak"),
            ("First priority?", "Recognition and urgent transfer"),
            ("Why position the patient?", "To prevent aspiration"),
            ("Is oxygen given?", "Yes"),
            ("Lower blood pressure?", "Not when stroke is suspected"),
            ("Who manages TIA follow up?", "Neurologist"),
        ],
    ),
]
