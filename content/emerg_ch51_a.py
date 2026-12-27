# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 17, Management of Medical Emergencies
Chapter 51: Management of Medical Emergencies in Dental Clinic
(OMS Reference, PDF pages 1065-1079), part A

1. Medical emergency: definition, patient at risk and preparedness
2. Emergency drug kit
3. Emergency equipment
4. First-line emergency drugs
5. Drugs for advanced use and antidotes
6. Basic life support and the AED
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.emerg_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "emerg_ch51_preparedness",
        "Medical Emergencies in the Dental Clinic: Definition, Patient at Risk and Preparedness",
        "8 min read",
        [
            "Medical emergency is a sudden unexpected condition demanding urgent attention and treatment (OMS Reference, p1065).",
            "Thorough medical and drug history, taken by the dentist in person, is mandatory (p1065).",
            "ASA III and IV patients are at more risk of complications (p1065).",
            "Anxious patients are at risk of syncope and hyperventilation (p1065).",
            "Every team member should have completed a BLS provider course; an oral and maxillofacial surgeon should take ACLS (p1065).",
        ],
        "The cheapest emergency drug is the history: most emergencies are prevented by history, examination and a modified treatment plan.",
        (
            ["How will you prepare a dental clinic and staff to handle medical emergencies?"],
            ["Recognition of the patient at risk.", "Stress reduction protocol."],
            ["Define medical emergency.", "Which ASA grades carry more risk?", "Who can have a medical emergency in the clinic?"],
        ),
        [
            ("Definition", """(`OMS Reference` [p1065])

> **Medical emergency:** "Medical emergency is defined as a sudden unexpected condition demanding urgent attention and treatment."

- Can occur during treatment, or by chance while a patient or accompanying person is in the waiting area.
- If not recognized and managed appropriately it can cause significant morbidity and mortality.
- The clinic must be well equipped, and dentist and staff trained, including effective **basic life support (BLS)**."""),
            ("Recognition of the Patient at Risk", """(`OMS Reference` [p1065])

- Anyone can have an emergency, but recognizing risk allows the treatment plan to be modified.
- **History:** thorough medical and drug history, mandatory, taken by the dentist in person. A questionnaire or standard history sheet may be filled by patient or staff, then reviewed by the dentist with dialogue history. Aim: current health, medical treatments, **allergy risk** and drugs being taken.
- **Examination:** vital signs: pulse, blood pressure, respiration, temperature.
- **ASA physical status I, II, III, IV** is a good risk indicator; **III and IV** are at more risk and may need medical review or physician consultation.
- **Anxious and apprehensive patients:** risk of syncope and hyperventilation; recognize fear and anxiety; use a **stress reduction protocol**, including pharmacological sedation if needed."""),
            ("Training of the Team", """(`OMS Reference` [p1065])

- The emergency kit is prepared according to needs and training level.
- The team must know the equipment, dosages and routes.
- Every member should have completed a **BLS provider course**.
- Oral and maxillofacial surgeons are recommended to take **ACLS**.
- Dentist and dental nurse should be able to give **intramuscular and intravenous injections**.
- The American Heart Association, Red Cross and American Dental Association run online BLS and ACLS courses."""),
            ("Prevention and Teamwork", """(`OMS Reference` [p1079])

- Most emergencies can be prevented by thorough history, physical examination and modification of the treatment plan.
- Frequent **mock drills**; each member knows their exact role.
- Stay calm and composed; no panic.
- Periodic training, updating of skills and regular practice are the keys to a successful outcome."""),
        ],
        [("ASA grades and emergency risk", ["Grade", "Action"],
          [["ASA I and II", "Routine care with history and vital signs"], ["ASA III and IV", "Higher risk: medical review or physician consultation"]])],
        "a prevention flowchart: history, vital signs, ASA grade, physician consultation, stress reduction, ready kit and trained team.",
        [
            ("Define medical emergency.", "A sudden unexpected condition demanding urgent attention and treatment"),
            ("Who should take the medical history?", "The dentist in person"),
            ("Which vital signs?", "Pulse, blood pressure, respiration, temperature"),
            ("Which grading predicts risk?", "ASA physical status"),
            ("High risk ASA grades?", "III and IV"),
            ("Anxious patients risk?", "Syncope and hyperventilation"),
            ("Minimum course for all staff?", "BLS provider"),
            ("Course advised for the maxillofacial surgeon?", "ACLS"),
            ("Injection routes the dentist should master?", "Intramuscular and intravenous"),
            ("How is team readiness kept up?", "Frequent mock drills"),
            ("What prevents most emergencies?", "History, examination and modified treatment plan"),
            ("Where else can an emergency occur?", "In the waiting area"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "emerg_ch51_drug_kit",
        "Emergency Drug Kit: Essential and Optional Drugs with Doses",
        "9 min read",
        [
            "Keep drugs in a crash cart, or a readily transportable tray or box (OMS Reference, p1065).",
            "Essential list: adrenaline, pheniramine, nitroglycerin, ephedrine, atropine, salbutamol, hydrocortisone, glucose, saline or Ringer's lactate, distilled water (p1066).",
            "Optional list for advanced training: esmolol, naloxone, flumazenil, dextrose 50%, glucagon, aspirin, diazepam, aromatic ammonia (p1066).",
            "Adrenaline 0.3 mL of 1:1,000 IM for anaphylaxis (p1066).",
            "Glucose 50 g is for the conscious patient (p1066).",
        ],
        "Learn the kit as drug, strength, indication, dose: examiners ask one column and expect the other three.",
        (
            ["Enumerate the drugs in a dental emergency kit with their indications and doses."],
            ["Essential emergency drugs.", "Optional emergency drugs."],
            ["Dose of hydrocortisone?", "Strength of adrenaline for cardiac arrest?", "Antidote for benzodiazepine?"],
        ),
        [
            ("Storage", """(`OMS Reference` [p1065])

- Preferably in a designated **crash cart**.
- If space is short, a large tray or box that is readily available and quickly transportable."""),
            ("Table 51.1: Essential Drugs", """(`OMS Reference` [p1066])

| No. | Drug | Indication | Dosage and route (as printed) |
|---|---|---|---|
| 1 | Epinephrine 1:1,000 (1 mg/mL); 1:10,000 (0.1 mg/mL) | Anaphylaxis; cardiac arrest | 0.3 mL IM; 1 mg (10 mL) in 5 minutes; 10 mL IV 1:10,000 in cardiac arrest |
| 2 | Pheniramine maleate 22.5 mg/mL | Allergy | 1-2 mL, 45 mg IM or IV |
| 3 | Nitroglycerin 0.4 mg tablets | Angina | Sublingual over 5 minutes; maximum 3 tablets in 15 minutes; not swallowed or chewed |
| 4 | Ephedrine 50 mg/mL | Hypotension | IV 0.1-0.2 mL over 2-3 minutes, maximum 50 mg; or 0.5 mL IM or sublingual |
| 5 | Atropine 0.5 mg/mL | Bradycardia | 0.5 mg sublingual, or 0.5 mg IV over 2-3 minutes; maximum 3 mg |
| 6 | Salbutamol inhaler | Bronchospasm in asthma and allergy | 2-3 inhalations over 2 minutes; repeat as needed |
| 7 | Hydrocortisone 100 mg/mL | Allergy | 100 mg IM or IV stat |
| 8 | Glucose or sugar cubes 50 g | Hypoglycemia | Conscious patient chews or drinks |
| 9 | Normal saline or Ringer's lactate 500 mL | Hypotension | IV 25-30 mL/kg |
| 10 | Distilled water ampoules 5-10 mL | Dissolving and diluting drugs | Not applicable |"""),
            ("Table 51.2: Optional Drugs and Drugs for Advanced Clinicians", """(`OMS Reference` [p1066])

| No. | Drug | Indication | Route and dosage (as printed) |
|---|---|---|---|
| 1 | Esmolol 10 mg/mL | Hypertension, narrow complex arrhythmias, supraventricular tachycardia | 0.5 mg/kg over one minute, or 10-20 mg (1-2 mL) increments IV every 1-2 minutes, titrated |
| 2 | Naloxone 0.4 mg/mL | Opioid toxicity | 0.2-0.4 mg IV over 2-3 minutes or titrate; maximum 0.8 mg |
| 3 | Flumazenil 0.1 mg/mL | Benzodiazepine overdose reversal (IV) | 0.2 mg over 2-3 minutes; maximum 1 mg IV |
| 4 | Dextrose 50% | Hypoglycemia | 25-50 mL IV |
| 5 | Glucagon 1 mg/mL | Hypoglycemia | 1 mg IM, SC or IV |
| 6 | Aspirin 75 mg tablets | Myocardial infarction | 4 tablets chewed and swallowed |
| 7 | Diazepam 5 mg/mL | Seizure, status epilepticus | 10 mg IV over 2 minutes |
| 8 | Aromatic ammonia (granules or vaporoles) | Vasovagal syncope | Inhaled |"""),
        ],
        [("Antidotes in the kit", ["Poison or effect", "Antidote", "Maximum"],
          [["Opioid", "Naloxone", "0.8 mg (table)"], ["Benzodiazepine", "Flumazenil", "1 mg"], ["Lidocaine", "None", "Supportive care"]])],
        "a two-column chart of essential and optional drugs, each with indication and dose.",
        [
            ("Where are emergency drugs kept?", "Crash cart, or a tray or box"),
            ("Adrenaline IM dose in anaphylaxis?", "0.3 mL of 1:1,000"),
            ("Adrenaline strength for cardiac arrest?", "1:10,000"),
            ("Pheniramine strength?", "22.5 mg/mL"),
            ("Nitroglycerin tablet strength?", "0.4 mg"),
            ("Ephedrine strength?", "50 mg/mL"),
            ("Atropine maximum dose?", "3 mg"),
            ("Hydrocortisone dose?", "100 mg IM or IV"),
            ("Fluid volume in hypotension?", "25-30 mL/kg"),
            ("Naloxone strength?", "0.4 mg/mL"),
            ("Flumazenil strength?", "0.1 mg/mL"),
            ("Diazepam dose in status epilepticus?", "10 mg IV over 2 minutes"),
            ("Aspirin in the kit?", "75 mg, four tablets chewed"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "emerg_ch51_equipment",
        "Emergency Instruments and Equipment: AED, Oxygen, Airway Devices and Monitors",
        "10 min read",
        [
            "Every clinic should have an automatic external defibrillator (OMS Reference, p1066).",
            "A full E type oxygen cylinder gives 6 L/min for about 2 hours (p1066).",
            "Endotracheal tube No. 7 or 8 and laryngeal mask No. 3 or 4 for adults (p1068).",
            "Intravenous cannulae 18-22 G, four of different sizes (p1069).",
            "Surgical cricothyrotomy needs just a scalpel and a nasal speculum (p1069).",
        ],
        "A laryngeal mask goes in blind: it is the airway for the operator who cannot intubate.",
        (
            ["Describe the emergency equipment a dental clinic should have."],
            ["Automatic external defibrillator.", "Oxygen delivery devices.", "Laryngeal mask airway.", "Magill forceps."],
            ["What is an Ambu bag?", "Size of endotracheal tube in adults?", "What is a glucometer used for?"],
        ),
        [
            ("AED and Oxygen", """(`OMS Reference` [p1066-p1067])

- **Automatic external defibrillator (AED):** the most important equipment to reverse ventricular fibrillation to normal rhythm.
- **Oxygen:** the most important emergency lifesaving gas. Large hospitals: central piped supply. Small clinic: **E type cylinder** with flow meter and **Ventimask**, on wheels; a full cylinder gives **6 L/min for about 2 hours**.
- **Face masks:** various sizes; can attach to the bag-valve device.
- **Bag-valve-mask (Ambu bag):** room air positive pressure ventilation of an unconscious victim; can be enriched with oxygen.
- **Oropharyngeal and nasopharyngeal airways:** keep the airway patent during ventilation of an unconscious patient."""),
            ("Intubation and Airway Instruments", """(`OMS Reference` [p1068])

| Instrument | What it is for |
|---|---|
| **Magill forceps** | Assists oro and nasotracheal intubation; picks foreign bodies from the oropharynx |
| **Laryngoscope** | Visualizes the larynx at intubation |
| **Endotracheal tubes** | Oro or nasotracheal intubation; **No. 7 or 8** in adults |
| **Laryngeal mask airway** | Supraglottic device inserted blindly; prehospital use or when intubation skill is lacking; **No. 3 or 4** in adults |"""),
            ("Monitoring Equipment", """(`OMS Reference` [p1068-p1069])

- **Pulse oximeter:** noninvasive oxygen saturation by finger probe.
- **Glucometer:** chairside blood glucose; prick with a **26 G** needle and place a drop on the strip.
- **Vital sign monitor:** blood pressure, ECG, oxygen saturation.
- **Torch:** pupillary reflexes.
- **Suction apparatus with tips:** secretions, vomitus, foreign body.
- **Stethoscope:** breath and heart sounds; manual blood pressure.
- **Sphygmomanometer:** blood pressure."""),
            ("Access and Cricothyrotomy Set", """(`OMS Reference` [p1069])

- **Disposable syringes and needles:** IM, IV and sublingual routes.
- **Intravenous cannulae:** four, of different sizes, **18-22 G**.
- **Adhesive tape:** fixes cannula and airway.
- **Gauze and antiseptic:** skin preparation.
- **IV stand and transfusion tubing set.**
- **Cricothyrotomy set:** a commercial set is preferred (minimally invasive); can also be done surgically with a **scalpel and nasal speculum**."""),
        ],
        [("Endotracheal tube versus laryngeal mask", ["Feature", "Endotracheal tube", "Laryngeal mask"],
          [["Insertion", "Under vision with laryngoscope", "Blind"], ["Adult size", "7 or 8", "3 or 4"], ["Skill", "Higher", "Lower"]])],
        "a labelled layout of the emergency trolley: AED, oxygen, masks and bag, airways, laryngoscope and tubes, monitors, IV items, cricothyrotomy set.",
        [
            ("Most important equipment for ventricular fibrillation?", "AED"),
            ("Most important lifesaving gas?", "Oxygen"),
            ("Cylinder type for a small clinic?", "E type"),
            ("Duration at 6 L/min?", "About 2 hours"),
            ("Full name of the Ambu device?", "Bag-valve-mask device"),
            ("Use of Magill forceps?", "Intubation and foreign body removal"),
            ("Adult endotracheal tube size?", "No. 7 or 8"),
            ("Adult laryngeal mask size?", "No. 3 or 4"),
            ("Needle for glucometer prick?", "26 G"),
            ("Cannula range in the kit?", "18-22 G"),
            ("Use of the torch?", "Pupillary reflexes"),
            ("Two instruments for surgical cricothyrotomy?", "Scalpel and nasal speculum"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "emerg_ch51_drugs_first",
        "Emergency Drugs I: Adrenaline, Oxygen, Diazepam, Salbutamol, Saline, Atropine, Antihistamine, Nitroglycerin, Hydrocortisone",
        "14 min read",
        [
            "Adrenaline in cardiac arrest: 1 mg IV bolus in 10 mL, flush with 20 mL saline, repeat every 3-5 minutes (OMS Reference, p1069).",
            "Lack of oxygen is fatal within 5-6 minutes; keep saturation above 90% (p1070).",
            "Nasal prongs give 25-40% at 1-4 L/min; face mask 35-70% at 4-15 L/min, never below 4 (p1070).",
            "Nitroglycerin 0.4 mg sublingual, up to three times at 5 minute intervals; caution below 90-100 mm Hg systolic (p1070-p1071).",
            "Hydrocortisone effect is delayed for hours, so it has very little role in the acute phase but prevents relapse (p1071).",
        ],
        "Never withhold oxygen when it might be needed, with one exception taught in this chapter: the hyperventilating patient.",
        (
            ["Describe the drugs used in common dental emergencies with their doses and actions."],
            ["Adrenaline as an emergency drug.", "Oxygen therapy.", "Nitroglycerin.", "Atropine."],
            ["How often is adrenaline repeated in CPR?", "What concentration does a face mask give?", "What is the side effect of salbutamol?"],
        ),
        [
            ("Epinephrine (Adrenaline)", """(`OMS Reference` [p1069-p1070])

- A direct adrenergic agonist.
- **Indications:** cardiac arrest, symptomatic bradycardia, severe hypotension, bronchospasm, anaphylaxis.
- Outside cardiac arrest use with great caution (ventricular arrhythmias); by IV only in small titrated doses.
- Ampoule **1:1,000 (1 mg/mL)**.

| Situation | Dose |
|---|---|
| Cardiac arrest | IV bolus 1 mg (diluted in 10 mL saline, or as 1:10,000), then flush with 20 mL normal saline; repeat every **3-5 minutes** during CPR |
| Profound bradycardia or hypotension | **2-10 microgram/min** infusion, titrated |
| Intubated patient | Can be given intratracheally |
| Asthma and allergy | **0.3 mg of 1:1,000 IM** |"""),
            ("Oxygen", """(`OMS Reference` [p1070])

- Essential for metabolism; **lack is fatal within 5-6 minutes**.
- Almost no adverse effect in the acute situation: do not withhold.
- **Indications:** cardiac or respiratory arrest, angina, myocardial infarction, hypoxia of any cause.
- Monitor with pulse oximeter; keep saturation **above 90%**.

| Device | Oxygen concentration | Flow | Suited to |
|---|---|---|---|
| Intranasal prongs | 25-40% | 1-4 L/min | Mild hypoxia |
| Face mask | 35-70% | 4-15 L/min, always above 4 | Moderate hypoxia |"""),
            ("Diazepam, Salbutamol and Normal Saline", """(`OMS Reference` [p1070])

**Diazepam**

- Safe, effective first-line drug for epileptic seizure.
- Given **IV**, because IM is painful and unpredictable.
- Usual dose **0.1 mg/kg**, titrated; excess causes respiratory depression.

**Salbutamol**

- Beta-2 agonist for bronchial asthma; best inhaled (inhaler or nebulizer), as often as necessary.
- Side effects: **tachycardia, tremor, anxiety**; these set the upper limit for each patient.
- IV occasionally in severe asthma with marked obstruction.

**Normal saline 0.9%**

- 154 mmol/L sodium chloride; isotonic and iso-osmolar.
- **Fluid of choice in hypovolemia**; used to dilute drugs; 500 mL bottles."""),
            ("Atropine and Pheniramine", """(`OMS Reference` [p1070])

**Atropine**

- Blocks vagal effects on the heart; used in asystole and severe bradycardia.
- **3 mg** in an adult gives complete atropinization.
- Usual dose **0.5 mg IV bolus** in asystole and sinus bradycardia.
- Main adverse effect: sinus tachycardia, harmful in ischemic heart disease.

**Extra (not from the source):** atropine is no longer recommended for asystole in AHA cardiac arrest algorithms.

**Pheniramine maleate**

- H1 antihistamine for mild to late-onset allergy.
- **22.5-45 mg (1-2 mL)** IV or IM."""),
            ("Nitroglycerin and Hydrocortisone", """(`OMS Reference` [p1070-p1071])

**Nitroglycerin**

- Forms: long-acting oral tablets, transmucosal and transcutaneous patches, IV solution; for the dental clinic the **sublingual tablet or spray**.
- Drug of choice for chest pain with a history of angina.
- Relaxes vascular smooth muscle, dilates systemic vessels, lowers venous return and resistance, so cardiac oxygen demand falls.
- **0.4 mg** tablet or spray; may be repeated thrice at **5 minute** intervals; relief usually in **1-2 minutes**.
- No relief: think of an evolving myocardial infarction.
- Causes hypotension: caution when systolic is below **90-100 mm Hg**.

**Hydrocortisone**

- The source notes marked mineralocorticoid effects.
- Useful in asthma and anaphylaxis, but benefit is delayed several hours: very little role in the acute emergency.
- **100 mg IV**; prevents relapse."""),
        ],
        [("Nasal prongs versus face mask", ["Feature", "Nasal prongs", "Face mask"],
          [["Concentration", "25-40%", "35-70%"], ["Flow", "1-4 L/min", "4-15 L/min"], ["Hypoxia", "Mild", "Moderate"]])],
        "a chart of oxygen devices with flow and concentration, and an adrenaline dose ladder by situation.",
        [
            ("Adrenaline ampoule strength?", "1:1,000, 1 mg/mL"),
            ("IV adrenaline in cardiac arrest?", "1 mg every 3-5 minutes"),
            ("Flush after IV adrenaline?", "20 mL normal saline"),
            ("Time to death without oxygen?", "5-6 minutes"),
            ("Target saturation?", "Above 90%"),
            ("Concentration by nasal prongs?", "25-40%"),
            ("Minimum flow for a face mask?", "4 L/min"),
            ("Why is diazepam not given IM?", "Painful and unpredictable"),
            ("Sodium content of normal saline?", "154 mmol/L"),
            ("Atropinizing dose?", "3 mg"),
            ("Class of pheniramine?", "H1 antihistamine"),
            ("Time to relief with nitroglycerin?", "1-2 minutes"),
            ("Why is hydrocortisone of little acute use?", "Effect delayed several hours"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "emerg_ch51_drugs_second",
        "Emergency Drugs II: Dextrose, Esmolol, Ephedrine, Glucagon, Naloxone, Flumazenil, Aspirin, Ammonia",
        "11 min read",
        [
            "Glucagon fails if liver glycogen is depleted (OMS Reference, p1071).",
            "Naloxone 0.4 mg IM or IV reverses opioid respiratory depression (p1071).",
            "Flumazenil 0.2 mg IV every 1-2 minutes to a maximum of 1 mg (p1071).",
            "Aspirin 150-300 mg chewed and swallowed in evolving myocardial infarction (p1071).",
            "Esmolol is an ultra short acting beta blocker, half-life under 10 minutes (p1071).",
        ],
        "Both antidotes wear off before many of the drugs they reverse: watch for re-sedation.",
        (
            ["Write about the antidotes and special drugs used in dental sedation emergencies."],
            ["Flumazenil.", "Naloxone.", "Glucagon.", "Aromatic ammonia."],
            ["When does glucagon fail?", "Maximum dose of flumazenil?", "Why chew aspirin?"],
        ),
        [
            ("Dextrose, Glucagon and Distilled Water", """(`OMS Reference` [p1071])

- **Dextrose 50%:** 25-50 mL IV for hypoglycemia in an unconscious diabetic.
- **Glucagon:** raises glucose by converting liver glycogen into glucose; **will not work if liver glycogen is depleted**. For the unconscious hypoglycemic who cannot drink or chew. 1 mg powder with 1 mL distilled water, **IM or IV**; give oral sugar once conscious.
- **Distilled water:** 5-10 mL ampoules for preparing parenteral drugs."""),
            ("Esmolol and Ephedrine", """(`OMS Reference` [p1071])

**Esmolol**

- Short-acting beta blocker; half-life under **10 minutes**.
- Short-term treatment of tachycardia and hypertension.
- Available as 100 mg/mL, diluted to 10 mg/mL.
- Initial IV dose **0.25 mg/kg** (17.5 mg for 70 kg) lowers pressure by an average **11/7 mm Hg**.
- The source also gives **0.5 mg/kg** over 1 minute (Table 51.2, p1066, and p1079); both figures are kept.

**Ephedrine**

- Alpha and beta agonist that also releases endogenous norepinephrine.
- Like adrenaline, but longer acting and less powerful.
- Improves venous return and contractility: for hypotension.
- 1 mL ampoule of 50 mg/mL; **25 mg (0.5 mL) IM or sublingual**, or IV **0.1-0.2 mL every 2-3 minutes** by tuberculin syringe, titrated to blood pressure and heart rate."""),
            ("Naloxone and Flumazenil", """(`OMS Reference` [p1071])

| Feature | Naloxone | Flumazenil |
|---|---|---|
| Action | Specific opioid antagonist | Specific benzodiazepine antagonist |
| Reverses | Opioid respiratory depression | Sedation and respiratory depression |
| Where needed | Clinics using opioid sedation or general anesthesia | Clinics using benzodiazepines such as midazolam |
| Preparation | 0.4 mg/mL, single and multidose vials | 0.1 mg/mL, 5-10 mL multidose vials |
| Dose | 0.4 mg (1 mL) IM or IV | 0.2 mg (2 mL) IV every 1-2 minutes, maximum 1 mg |"""),
            ("Aspirin and Aromatic Ammonia", """(`OMS Reference` [p1071])

**Aspirin**

- Antiplatelet that lowers mortality in evolving myocardial infarction.
- **150-300 mg** chewed and swallowed for quick absorption.

**Aromatic ammonia**

- Respiratory stimulant for vasovagal syncope.
- Granules in a closed container, or vaporoles crushed and inhaled.
- Its noxious odour irritates the upper airway mucosa, stimulating the medullary respiratory and vasomotor centres, so respiration and blood pressure rise."""),
        ],
        [("Glucose by route", ["Patient", "Treatment"],
          [["Conscious", "Sugar or glucose to chew or drink"], ["Unconscious with IV access", "50% dextrose 25-50 mL"], ["Unconscious without IV", "Glucagon 1 mg IM"]])],
        "an antidote chart: opioid to naloxone, benzodiazepine to flumazenil, with doses and maximum.",
        [
            ("Volume of 50% dextrose?", "25-50 mL IV"),
            ("How does glucagon act?", "Converts liver glycogen to glucose"),
            ("Dose of glucagon?", "1 mg IM or IV"),
            ("Half-life of esmolol?", "Under 10 minutes"),
            ("Class of esmolol?", "Beta blocker"),
            ("IM dose of ephedrine?", "25 mg"),
            ("How does ephedrine differ from adrenaline?", "Longer acting and less powerful"),
            ("Naloxone dose?", "0.4 mg IM or IV"),
            ("Flumazenil maximum?", "1 mg"),
            ("Aspirin dose in infarction?", "150-300 mg chewed"),
            ("Why chew aspirin?", "Quick absorption"),
            ("How does aromatic ammonia work?", "Irritates airway and stimulates medullary centres"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "emerg_ch51_bls",
        "Basic Life Support and the Automatic External Defibrillator in the Dental Clinic",
        "10 min read",
        [
            "2015 AHA sequence is C-A-B for adults, children and infants, newborns excluded (OMS Reference, p1071).",
            "Check the carotid pulse for 5 to not more than 10 seconds (p1072).",
            "Compress at least 2 inches in adults and children, 1.5 inches in infants; ratio 30:2 (p1072).",
            "Ventricular fibrillation is the commonest cause of adult cardiac arrest (p1073).",
            "Survival falls about 10% for every minute before defibrillation (p1073).",
        ],
        "Do not drag the patient to the floor: effective compressions can be given on the dental chair.",
        (
            ["Describe basic life support for a patient who collapses in the dental chair."],
            ["Automatic external defibrillator.", "Chest compressions.", "C-A-B sequence."],
            ["What is the compression to breath ratio?", "Where are AED pads placed?", "Define defibrillation."],
        ),
        [
            ("Guidelines and Sequence", """(`OMS Reference` [p1071])

- The American Heart Association updates BLS and ACLS guidelines every **5 years**; the source cites the 2015 update.
- Sequence changed from A-B-C to **C-A-B** (chest compression, airway, breathing) for adults, children and infants (excluding newborns)."""),
            ("Steps of CPR", """(`OMS Reference` [p1072])

For a person who is **unresponsive and not breathing normally**:

1. Shout for help or activate the emergency response system and ask for an AED.
2. Check the **carotid pulse** for 5 seconds, not more than 10.
3. If a pulse is not definitely felt, start chest compressions. Patient **supine on a hard surface**; effective compressions can be given on the dental chair.
4. Heel of one hand on the centre of the chest, the other on top with fingers interlaced.
5. Compress **at least 2 inches** in adults and children, **1.5 inches** in infants, at the rate printed as **100-200 per minute**.
6. Open the airway with **head tilt and chin lift**.
7. Pinch the nose, seal the mouth, give **two 1-second breaths**, watching the chest rise.
8. Continue **30 compressions to 2 breaths** until help arrives; do not interrupt compressions for more than **10 seconds** to ventilate.

**Source error (extra, not from the source):** the 2015 AHA rate is **100-120** compressions per minute, not 100-200. Answer 100-120."""),
            ("Ventilation Devices", """(`OMS Reference` [p1072-p1073])

- Mouth to mouth can be replaced by **mouth to mask** or a **bag-valve-mask (Ambu bag)**: two breaths of 1 second each while watching for chest rise.
- A person with advanced training can secure the airway with orotracheal intubation or supraglottic devices such as the laryngeal mask."""),
            ("Automatic External Defibrillator", """(`OMS Reference` [p1073])

> **Defibrillation:** "Defibrillation is the term used to describe a controlled electric shock administered to fibrillating heart, which may restore an organized rhythm enabling it to contract effectively."

- A computerized device that analyses rhythm, decides whether a shock is needed and delivers it.
- **Ventricular fibrillation is the commonest cause of adult cardiac arrest** and can be defibrillated.
- Survival falls about **10% per minute** before defibrillation; every clinic should have one.
- Voice and visual prompts guide the rescuer; minimal training; no ECG recognition needed.
- **Pads:** one on the right of the bare chest just below the clavicle; the other to the side of the left nipple, top edge a few inches below the armpit.
- Stand clear for the shock; **resume CPR immediately** after; check pulse after **2 minutes** of CPR.
- If no shock is advised, resume CPR; after **five cycles** of 30:2 the AED reanalyses.
- Continue until the victim regains consciousness or advanced help arrives."""),
        ],
        [("A-B-C versus C-A-B", ["Feature", "Old A-B-C", "2015 C-A-B"],
          [["First action", "Airway", "Chest compressions"], ["Applies to", "Earlier guidance", "Adults, children, infants"]])],
        "the CPR flowchart from unresponsiveness to AED, with hand position and the two AED pad sites.",
        [
            ("What does C-A-B stand for?", "Chest compression, airway, breathing"),
            ("Which group is excluded from C-A-B?", "Newborns"),
            ("How long to check the pulse?", "5 to 10 seconds"),
            ("Which pulse?", "Carotid"),
            ("Depth in adults?", "At least 2 inches"),
            ("Depth in infants?", "1.5 inches"),
            ("Ratio of compressions to breaths?", "30:2"),
            ("Maximum pause for breaths?", "10 seconds"),
            ("Airway manoeuvre?", "Head tilt and chin lift"),
            ("Commonest cause of adult cardiac arrest?", "Ventricular fibrillation"),
            ("Fall in survival per minute?", "About 10%"),
            ("Right AED pad site?", "Right chest just below the clavicle"),
            ("Action after a shock?", "Resume CPR at once"),
        ],
    ),
]
