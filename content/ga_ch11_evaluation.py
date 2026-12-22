# -*- coding: utf-8 -*-
"""Chapter 11: Preanesthetic Evaluation (OMS Reference, PDF pages 220-225)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "ga_ch11_objectives_history",
        "Preanesthetic Evaluation: Objectives, A to G Mnemonic and History",
        "11 min read",
        [
            "Anesthetic administration always begins with preoperative evaluation and planning (OMS Reference, p220).",
            "Ultimate goal: reduce morbidity and mortality, improve operating room efficiency and safety (p220).",
            "The evaluation decides suitability for GA and GA versus conscious sedation (p220).",
            "Table 11.1 mnemonic A to G covers airway to grade and consent (p220).",
            "Family history may reveal malignant hyperthermia, inherited with high mortality (p221).",
        ],
        "Ask about over the counter and herbal products as well as prescriptions: ginseng interacts with general anesthetic drugs.",
        (
            ["Describe the preanesthetic evaluation of a patient posted for oral surgery under general anesthesia."],
            ["Objectives of preanesthetic evaluation.", "Mnemonic for preanesthetic assessment.", "History taking before anesthesia."],
            ["What does G stand for in the mnemonic?", "Which family disorder must be asked for?", "Name one herbal interaction."],
        ),
        [
            ("Who Needs Anesthetic Care", """(`OMS Reference` [p220])

- Most dental procedures are done in the office, usually without sedation or anesthesia.
- Complicated procedures and uncooperative or phobic patients may need anesthetic care in the operating room.
- Healthy adults can usually be managed with routine anesthetic care.
- Mentally retarded, combative or pediatric patients are a unique challenge."""),
            ("Objectives", """(`OMS Reference` [p220])

1. To obtain pertinent information about the medical history and physical and mental condition.
2. To determine the need for a medical consultation and the investigations required.
3. To identify factors that significantly increase the risk and modify the procedure.
4. To educate the patient about anesthesia, postoperative care and pain treatment, reducing anxiety and aiding recovery.
5. To choose the anesthetic plan, guided by the risk factors found.
6. To obtain informed consent.

**Ultimate goal:** reduce morbidity and mortality of anesthesia and surgery, improve operating room efficiency, patient safety through anticipation of intraoperative needs, and comfort through communication. It also decides suitability for GA and whether GA or **conscious sedation** is necessary."""),
            ("A to G Mnemonic (Table 11.1)", """(`OMS Reference` [p220])

| Letter | Item |
|---|---|
| A | Affirmative history, airway examination (oral opening, pharynx) |
| B | Blood (hemoglobin), intraoperative blood loss estimation, blood group availability, breathing |
| C | Clinical examination, comorbidity or comorbidities |
| D | Drugs taken by the patient, details of previous anesthesia or surgeries |
| E | Evaluate investigations, end point to take up the patient for surgery |
| F | Fluid status, food intake time, fasting instructions |
| G | Give physical status grade, get consent from patient or guardian |"""),
            ("History", """(`OMS Reference` [p220-p221])

Source: previous records and personal interview with the patient and/or a knowledgeable guardian.

- Current problems.
- Other systemic diseases.
- Treatment for them: dose, duration and effectiveness.
- Current medications: reason, dose, duration, effectiveness, drug interactions and side effects; include **over the counter** drugs, **herbal products** and supplements (for example ginseng interacts with general anesthetic drugs).
- Known drug allergies and previous blood transfusions.
- **Social history:** tobacco (smoking or smokeless), alcohol (frequency, quantity, duration), drug abuse.
- **Prior anesthetic exposure:** type and adverse effects, postoperative nausea and vomiting.
- **Family history:** clue to complications of GA; **malignant hyperthermia** is inherited with a high mortality rate."""),
            ("Systems Review", """(`OMS Reference` [p221])

| System | Ask about |
|---|---|
| Cardiovascular | Hypertension, congenital heart disease, angina, breathlessness, activity level |
| Respiratory | Cough, cold, sputum, wheezing, asthma, upper respiratory infection, tuberculosis, sleep apnea |
| Central nervous | Headache, dizziness, visual disturbance, stroke, epileptic seizures |
| Gastrointestinal | Nausea, vomiting, reflux, diarrhea, weight change |
| Renal | Abnormal function |
| Hepatic | Jaundice, hepatitis |
| Endocrine | Obesity, diabetes mellitus, thyroid dysfunction, pheochromocytoma |
| Hematologic | Excessive bleeding, anemia, blood dyscrasias |
| Musculoskeletal | Back or joint pain, arthritis, neuromuscular diseases |
| Reproductive | Menstrual history, ovarian cysts, breast feeding, pregnancy |

Pregnancy: risk of **teratogenicity** from GA drugs and a **higher risk of regurgitation and aspiration** of gastric content."""),
        ],
        [("History versus examination", ["History", "Examination"],
          [["Focuses the examination on particular organ systems", "Detects abnormalities not apparent from history"]])],
        "an A to G ladder, each rung carrying its one line item from Table 11.1.",
        [
            ("First step before any anesthetic?", "Preoperative evaluation and planning"),
            ("Ultimate goal of assessment?", "Reduce morbidity and mortality"),
            ("A in the mnemonic?", "Affirmative history and airway examination"),
            ("B in the mnemonic?", "Blood, blood loss, blood group, breathing"),
            ("D in the mnemonic?", "Drugs and previous anesthesia or surgery"),
            ("F in the mnemonic?", "Fluid status, food intake time, fasting instructions"),
            ("G in the mnemonic?", "Give physical status grade and get consent"),
            ("Herbal example that interacts?", "Ginseng"),
            ("Three points of alcohol history?", "Frequency, quantity, duration"),
            ("Inherited fatal reaction to ask for?", "Malignant hyperthermia"),
            ("Common adverse effect to ask about from earlier anesthetics?", "Postoperative nausea and vomiting"),
            ("Two pregnancy concerns?", "Teratogenicity and aspiration"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "ga_ch11_examination_airway",
        "Physical Examination, Airway Assessment and Difficult Laryngoscopy",
        "12 min read",
        [
            "Minimum examination: vital signs, airway, cardiovascular and respiratory systems and extremities (OMS Reference, p221).",
            "Airway: teeth, mouth opening, cervical flexion and atlanto-occipital extension (p221).",
            "Micrognathia, large tongue, limited TMJ or neck movement and short neck predict difficult intubation (p221).",
            "Infective trismus is usually relaxed by anesthetics; ankylotic trismus is fixed (p222).",
            "Soft tissue edema can cause life threatening airway obstruction (p222).",
        ],
        "The importance of examining the airway cannot be overemphasized: inspect for loose teeth, crowns, dentures and protruding upper incisors.",
        (
            ["Describe the examination of the airway and the causes of difficult laryngoscopy."],
            ["Causes of difficult laryngoscopy.", "Physical examination before anesthesia."],
            ["Define micrognathia.", "Which trismus is not relieved by anesthesia?", "Name syndromes with airway abnormality."],
        ),
        [
            ("Scope of Examination", """(`OMS Reference` [p221])

It includes:

1. general physical examination with vital signs
2. airway
3. cardiovascular system
4. respiratory system
5. extremities
6. neurologic examination and spine

History and examination complement each other. A healthy asymptomatic patient needs **at least** vital signs, airway, cardiovascular and respiratory systems and extremities, by **inspection, palpation, percussion and auscultation**."""),
            ("Pulse and Blood Pressure", """(`OMS Reference` [p221])

- The dentist should be aware of problems, not necessarily their causes or treatment: check the pulse for **arrhythmias**, note a history of **dyspnea**; refer to a physician if more evaluation is needed.
- Check pulse rate and BP for irregularity or deviation from normal.
- Printed normal adult values: 120 to 140 mm Hg systolic and 60 to 80 mm Hg diastolic. A hypertensive patient may need treatment and referral."""),
            ("Airway Examination", """(`OMS Reference` [p221])

- Oral cavity: caries, crowns, loose teeth, dentures, **protruding upper incisors**.
- Extent of **mouth opening**, with **flexion of the cervical spine** and **extension of the atlanto-occipital joint**.
- Difficulty in endotracheal intubation is suggested by **micrognathia** ("a short distance between the chin and the hyoid bone"), large tongue, limited TMJ or cervical spine movement, short neck.
- In trauma patients consider **cervical spine injury**."""),
            ("Anatomical Causes of Difficult Laryngoscopy", """(`OMS Reference` [p221-p222])

- Short muscular neck
- Large breasts in females
- Gross obesity
- Protruding incisors (buck teeth)
- Long and high arched palate
- Receding lower jaw
- Poor mobility of mandible
- Increased anterior depth of mandible
- Increased posterior depth of mandible (reduces jaw opening, needs radiographs)
- Decreased atlanto-occipital distance (reduces neck extension, needs radiographs)

These may be normal variations, or congenital, developmental or acquired deformities."""),
            ("Congenital and Acquired Causes", """(`OMS Reference` [p222])

**Congenital:** Down, Pierre Robin, Treacher Collins and Marfan syndromes (small mouth, large tongue, cleft palate).

**Acquired** (affect jaw opening, neck movement or the airway; reduced jaw movement is a common cause):

| Cause | Point |
|---|---|
| Trauma and infection | Reflex spasm of masseter and medial pterygoid (trismus), as in dental abscess and mandibular fracture; usually relaxed by anesthetics |
| TMJ ankylosis | Fixed trismus, not relieved by induction agents or relaxants |
| Local soft tissue swelling or mass | Reduces jaw movement |
| Edema from abscess, infection, drug hypersensitivity, trauma | Distortion with life threatening airway obstruction |
| Foreign bodies, tumors, scarring after infection, burns, radiotherapy | Difficult laryngoscopy |"""),
        ],
        [("Trismus: infection or trauma versus ankylosis", ["Feature", "Infection or trauma", "TMJ ankylosis"],
          [["Mechanism", "Reflex muscle spasm", "Joint immobility"], ["Under anesthesia", "Usually relaxes", "Stays fixed"]])],
        "a head and neck profile marking teeth, mouth opening, chin to hyoid distance, tongue and atlanto-occipital extension.",
        [
            ("Minimum examination in a healthy patient?", "Vitals, airway, CVS, respiratory system, extremities"),
            ("Four examination methods?", "Inspection, palpation, percussion, auscultation"),
            ("Define micrognathia as printed.", "A short distance between the chin and the hyoid bone"),
            ("Joints assessed for neck position?", "Cervical spine and atlanto-occipital joint"),
            ("Special concern in trauma?", "Cervical spine injury"),
            ("Which teeth matter most?", "Protruding upper incisors and loose teeth"),
            ("Two causes needing radiographs?", "Increased posterior mandibular depth and decreased atlanto-occipital distance"),
            ("Name four syndromes.", "Down, Pierre Robin, Treacher Collins, Marfan"),
            ("Muscles in trismus?", "Masseter and medial pterygoid"),
            ("Trismus not relieved by anesthesia?", "TMJ ankylosis"),
            ("Danger of facial soft tissue edema?", "Airway obstruction"),
            ("Printed normal diastolic range?", "60 to 80 mm Hg"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "ga_ch11_airway_tests",
        "Mallampati Grading and Thyromental Distance (Patil's Test)",
        "9 min read",
        [
            "Mallampati: pharyngeal view at maximal mouth opening and tongue protrusion (OMS Reference, p222).",
            "Patient sits, head neutral, and does not phonate (p222-p223).",
            "Classes I to IV run from full view of pillars to only hard palate (p223).",
            "Difficult laryngoscopy is more likely if the posterior pharyngeal wall is not seen (p223).",
            "Thyromental distance below 6.5 cm strengthens the prediction (p223).",
        ],
        "Do not let the patient say 'ah': phonation lifts the soft palate and gives a falsely better class.",
        (
            ["Describe the clinical tests used to predict difficult laryngoscopy."],
            ["Mallampati classification.", "Patil's test."],
            ["What is seen in class III?", "From which points is thyromental distance measured?", "Position for Mallampati test?"],
        ),
        [
            ("Mallampati Test: Method", """(`OMS Reference` [p222-p223])

A simple classification of the pharyngeal view (Fig. 11.1B).

1. Patient **sitting**.
2. Head in **neutral** position.
3. Mouth **wide open**, tongue **protruded to its maximum**.
4. Patient is **not** encouraged to phonate, which contracts and raises the soft palate and gives a wrong assessment.

The class depends on how far the base of the tongue hides the pharyngeal structures."""),
            ("Mallampati Classes", """(`OMS Reference` [p223])

| Class | Structures visible |
|---|---|
| I | Soft palate, fauces, uvula, anterior and posterior pillars |
| II | Soft palate, fauces and uvula |
| III | Soft palate and base of uvula |
| IV | Only hard palate; soft palate not visible at all |

In practice difficult laryngoscopy is more frequent if the **posterior pharyngeal wall** is not seen."""),
            ("Thyromental Distance", """(`OMS Reference` [p223])

Distance from the **thyroid cartilage prominence to the bony point of the chin** during **full head extension with the mouth closed**. Below **6.5 cm** it strengthens the predictive value of the Mallampati test.

**Table 11.2, Patil's test** (tip of thyroid to menton), units exactly as printed:

| Distance as printed | Difficulty |
|---|---|
| 6.5 mm | No problem for laryngoscopy |
| 6 to 6.5 mm | Difficult, but laryngoscopy possible |
| less than 6 mm | Very difficult or impossible laryngoscopy |

The table prints **mm**; the running text on the same page gives **6.5 cm**. Use centimetres in the exam."""),
        ],
        [("Mallampati versus Patil's test", ["Feature", "Mallampati", "Patil"],
          [["Measures", "Pharyngeal view", "Thyroid to chin distance"], ["Head position", "Neutral", "Full extension"], ["Mouth", "Wide open", "Closed"]])],
        "four open mouths showing the structures visible in Mallampati classes I to IV, and a profile with the thyromental distance.",
        [
            ("What does Mallampati assess?", "Pharyngeal view"),
            ("Patient position?", "Sitting"),
            ("Head position?", "Neutral"),
            ("Should the patient phonate?", "No"),
            ("Class I structures?", "Soft palate, fauces, uvula, anterior and posterior pillars"),
            ("Class II structures?", "Soft palate, fauces, uvula"),
            ("Class III structures?", "Soft palate and base of uvula"),
            ("Class IV?", "Only hard palate"),
            ("Landmarks of thyromental distance?", "Thyroid cartilage prominence and bony point of chin"),
            ("Head and mouth for thyromental distance?", "Full extension, mouth closed"),
            ("Critical value?", "6.5 cm"),
            ("Distance predicting very difficult laryngoscopy?", "Less than 6 cm (printed as mm in the table)"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "ga_ch11_systemic_risk",
        "Cardiovascular and Respiratory Assessment and Risk Factors",
        "11 min read",
        [
            "Cardiac diseases of concern: congenital, valvular, coronary, arrhythmias and conduction defects, congestive failure (OMS Reference, p223).",
            "Hypertension is a symptom; diastolic above 110 mm Hg raises the risk of myocardial ischemia (p223).",
            "A large share of dental office anesthetic fatalities may be due to cardiac disease (p223-p224).",
            "Respiratory disease matters because of gas exchange (p224).",
            "Table 11.3: difficult airway, aspiration risk and reduced tolerance to sedatives (p224).",
        ],
        "A history of rheumatic fever means asking carefully about exercise tolerance, since it causes many valve defects.",
        (
            ["Discuss the cardiovascular and respiratory assessment of a patient before general anesthesia."],
            ["Symptoms of congestive heart failure.", "Factors placing a patient at greater risk."],
            ["Diastolic value linked with ischemia?", "How is valvular disease recognized?", "Sign of anemia on examination?"],
        ),
        [
            ("Heart Disease", """(`OMS Reference` [p223])

| Disease | Clues |
|---|---|
| Congenital | Retarded growth and maturation with cyanosis of lips and nail beds; clubbing may or may not be present, by severity |
| Coronary artery | Angina pectoris, coronary thrombosis, myocardial insufficiency; substernal or precordial pain, angina attacks, dyspnea |
| Valvular | Characteristic murmur; rheumatic fever causes a high percentage, so ask about ability to do normal activities without undue stress |
| Congestive failure | Dyspnea on mild exertion, prominent distended neck veins, short spells of coughing (pulmonary congestion), possibly ankle edema |

Arrhythmias and conduction defects are also of concern."""),
            ("Hypertension", """(`OMS Reference` [p223])

- "Hypertension or high BP is not a disease, but a symptom of some underlying disease."
- It may strain the heart and cause hypertrophy.
- **Diastolic above 110 mm Hg** raises the risk of myocardial ischemia.
- Gross hypertensive responses with ECG ischemia can follow noxious stimuli during anesthesia.
- Marked hypertension, ischemic ST changes and hypotension with tachycardia are associated with more **postoperative myocardial infarction**.
- Many dental office anesthetic fatalities may be due to underlying cardiac disease; the margin of error and safety is greatly reduced."""),
            ("Respiratory System", """(`OMS Reference` [p224])

- Common conditions: upper respiratory infection, bronchitis, bronchiectasis, obstruction, asthma, wheezing, pulmonary emphysema.
- Auscultate the chest for **dry or wet sounds**.
- Such patients need further evaluation by physicians."""),
            ("Skin and Mucous Membrane", """(`OMS Reference` [p224])

| Sign | Suggests |
|---|---|
| Pallor | Anemia |
| Jaundice | Impaired liver function, hepatitis |
| Petechiae | Blood dyscrasias, physical trauma, subacute bacterial endocarditis |"""),
            ("Risk Factors (Table 11.3)", """(`OMS Reference` [p224])

| Morbidity | Abnormalities |
|---|---|
| Difficult airway | Sleep apnea, obesity, short neck, reduced mouth opening, large tongue, jaw abnormalities |
| Risk of aspiration | Acute nasal or upper gastrointestinal bleeding, gastric outlet obstruction, delayed gastric emptying, achalasia |
| Reduced tolerance or paradoxical reaction to standard sedatives | Tobacco, alcohol or substance abuse, previous adverse sedation, neuropsychiatric disorders, allergies, drug reactions |"""),
        ],
        [("Cardiac disease and its leading clue", ["Disease", "Clue"],
          [["Congenital", "Cyanosis with growth retardation"], ["Coronary", "Substernal pain"], ["Valvular", "Murmur"], ["Failure", "Exertional dyspnea, neck veins, ankle edema"]])],
        "a risk triangle with difficult airway, aspiration and sedative intolerance, listing two causes at each corner.",
        [
            ("Five groups of heart disease?", "Congenital, valvular, coronary, arrhythmia or conduction, congestive failure"),
            ("Clue to congenital heart disease?", "Growth retardation with cyanosis"),
            ("Symptoms of coronary disease?", "Precordial pain, angina, dyspnea"),
            ("Sign of valvular defect?", "Murmur"),
            ("Disease causing many valve defects?", "Rheumatic fever"),
            ("Neck sign of heart failure?", "Distended neck veins"),
            ("Is hypertension a disease?", "No, a symptom"),
            ("Diastolic threshold?", "Above 110 mm Hg"),
            ("Why is respiratory disease important?", "Gas exchange"),
            ("Petechiae may indicate?", "Blood dyscrasia, trauma or bacterial endocarditis"),
            ("Two causes of aspiration risk?", "Upper GI bleeding and delayed gastric emptying"),
            ("What predicts paradoxical sedative reaction?", "Substance abuse or neuropsychiatric disorder"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "ga_ch11_labs_asa",
        "Laboratory Tests and ASA Physical Status Classification",
        "9 min read",
        [
            "Routine for all: hemoglobin and hematocrit, total and differential WBC count, urinalysis (OMS Reference, p224).",
            "Above 40 years under GA: ECG, chest X-ray, blood sugar, electrolytes, creatinine, blood urea nitrogen (p224).",
            "ASA grading of 1962 correlates with the risk of anesthesia and surgery (p224).",
            "Suffix E marks an emergency; class VI is a brain dead organ donor (p224).",
            "Every patient is assigned a class at the end of evaluation (p225).",
        ],
        "Routine tests over 40 rarely find new disease but give baseline values if complications arise.",
        (
            ["Describe the ASA physical status classification and the preoperative investigations."],
            ["ASA classification.", "Preoperative laboratory tests."],
            ["ASA class of a moribund patient?", "What does suffix E mean?", "Extra tests above 40 years?"],
        ),
        [
            ("Laboratory Tests", """(`OMS Reference` [p224])

**Routine for all patients having anesthesia and surgery:**

1. hemoglobin and hematocrit
2. total and differential white blood cell count
3. urinalysis

Further tests depend on age, disease, proposed surgery and drug therapy, and on organ dysfunction suggested by history and examination.

**Customary above 40 years under GA, even if asymptomatic:** ECG, chest X-ray, blood sugar, serum electrolytes, creatinine, blood urea nitrogen. The yield is small but they serve as **baseline** values."""),
            ("ASA Physical Status (Table 11.4)", """(`OMS Reference` [p224])

Introduced by the American Society of Anesthesiologists in **1962** as a simple description of physical status.

| Class | Description |
|---|---|
| ASA I | "A normally healthy individual" |
| ASA II | "A patient with mild-to-moderate systemic disease" |
| ASA III | "A patient with severe systemic disease, that is not fully incapacitating, but with some functional limitations" |
| ASA IV | "A patient with severe systemic disease, that is a constant threat to life" |
| ASA V | "A moribund patient who is not expected to survive 24 hours, irrespective of treatment" |
| ASA E | Suffix for an emergency operation of any variety, for example ASA III-E |
| ASA VI | "A declared brain dead patient, whose organs may be removed for transplant donation purpose" |"""),
            ("Advantages of the Classification", """(`OMS Reference` [p224-p225])

1. Lets anesthesiologists and others compare outcomes (complications or death) within their institutions; outcome is an important measure of care.
2. Gives a quick daily summary of physical status.

At the end of the preoperative evaluation each patient is assigned to a category."""),
        ],
        [("ASA III versus ASA IV", ["Feature", "ASA III", "ASA IV"],
          [["Disease", "Severe", "Severe"], ["Effect", "Functional limitation, not incapacitating", "Constant threat to life"]])],
        "a staircase from ASA I to ASA V with the E suffix and class VI beside it.",
        [
            ("Three routine tests?", "Hb and hematocrit, total and differential count, urinalysis"),
            ("Age for extra routine tests?", "Above 40 years"),
            ("Name the extra tests.", "ECG, chest X-ray, blood sugar, electrolytes, creatinine, BUN"),
            ("Why do them if asymptomatic?", "Baseline values"),
            ("Year of ASA grading?", "1962"),
            ("ASA I?", "Normally healthy"),
            ("ASA II?", "Mild to moderate systemic disease"),
            ("ASA III?", "Severe disease, not incapacitating"),
            ("ASA IV?", "Severe disease, constant threat to life"),
            ("ASA V?", "Moribund, not expected to survive 24 hours"),
            ("ASA VI?", "Brain dead organ donor"),
            ("Meaning of E?", "Emergency operation"),
        ],
    ),
]
