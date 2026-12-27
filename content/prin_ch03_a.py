# -*- coding: utf-8 -*-
"""
Chapter 3: Management of Medically Compromised Patients in Oral Surgery
(OMS Reference, PDF pages 58-68), part A: risk assessment, heart, blood pressure,
lungs, kidney, liver, endocrine.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_A = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "prin_ch03_asa",
        "ASA Physical Status, Risk Assessment and Stress Reduction Protocol",
        "9 min read",
        [
            "ASA physical status classification was adopted in 1962 (OMS Reference, p58).",
            "ASA I healthy; II mild; III severe, limiting; IV incapacitating, constant threat to life; V moribund, not expected to survive 24 hours; E emergency (p58).",
            "Risk depends on the medical condition, functional capacity, emotional status and the procedure (p58).",
            "Stress reduction: short morning appointments, sedation, profound local anesthesia, pain control, follow up (p58).",
            "Limit epinephrine to 0.04 mg maximum (p58).",
        ],
        "Know your patient well and do not treat a stranger.",
        (
            ["Classify the physical status of a patient and describe the stress reduction protocol."],
            ["ASA classification.", "Stress reduction protocol.", "Risk assessment before surgery."],
            ["What does ASA E mean?", "Dose of triazolam?", "Maximum epinephrine in a compromised patient?"],
        ),
        [
            ("ASA Classification", """(`OMS Reference` [p58])

> "In 1962, the American Society of Anesthesiologists (ASA) adopted the ASA physical status classification. This classification identifies the medical risk to a patient undergoing a surgical procedure."

| Class | Patient |
|---|---|
| ASA I | Without systemic disease; normal, healthy |
| ASA II | Mild systemic disease |
| ASA III | Severe systemic disease that limits activity but is not incapacitating |
| ASA IV | Severe incapacitating systemic disease that is a constant threat to life |
| ASA V | Moribund; not expected to survive 24 hours with or without surgery |
| ASA E | Emergency operation of any kind; E precedes the class number |"""),
            ("Risk Assessment", """(`OMS Reference` [p58])

The key to an uneventful procedure is thorough evaluation of risk to decide whether the patient can safely tolerate it.

- Nature, severity and stability of the medical condition
- Functional capacity
- Emotional status
- Type and magnitude of the procedure: invasive or noninvasive, length, blood loss, vasoconstrictor use

Rule: "know your patient well and do not treat a stranger"."""),
            ("Stress Reduction Protocol", """(`OMS Reference` [p58])

1. Communicate about fears and concerns
2. Short appointments
3. Morning appointments
4. Preoperative sedation with a short acting benzodiazepine: **triazolam 0.125-0.25 mg** the night before and 1 hour before
5. Intraoperative sedation: N2O and O2
6. Profound local anesthesia, with topical before injection
7. Avoid postural hypotension
8. Constant verbal contact
9. **Limit epinephrine to 0.04 mg maximum**
10. Avoid hypoglycemia and fatigue
11. Adequate postoperative pain control
12. Contact and follow up"""),
            ("Basic Protocol for Every Compromised Patient", """(`OMS Reference` [p78-p79], chapter conclusion)

- Obtain thorough knowledge of the medical background, medicines and regularity of taking them.
- Obtain a written consent from a specialist in the field before the procedure.
- Do adequate preoperative investigations.
- Explain risks and benefits; take witnessed written consent and **high risk consent** from the patient.
- Theatre and recovery room equipped with life support and an updated emergency trolley.
- The surgeon decides whether to operate, weighing surgical benefit against anesthetic risk."""),
        ],
        [("ASA III versus ASA IV", ["Feature", "ASA III", "ASA IV"],
          [["Disease", "Severe", "Severe and incapacitating"], ["Threat to life", "Not constant", "Constant"]])],
        "a five step ASA ladder with E marked as a prefix, and a box list of stress reduction measures.",
        [
            ("Year ASA classification was adopted?", "1962"),
            ("ASA II?", "Mild systemic disease"),
            ("ASA III?", "Severe disease limiting activity, not incapacitating"),
            ("ASA IV?", "Incapacitating disease, constant threat to life"),
            ("ASA V?", "Moribund, not expected to survive 24 hours"),
            ("Meaning of E?", "Emergency operation"),
            ("Best time of appointment?", "Morning"),
            ("Drug and dose for preoperative sedation?", "Triazolam 0.125-0.25 mg"),
            ("Intraoperative sedation?", "Nitrous oxide and oxygen"),
            ("Epinephrine limit?", "0.04 mg"),
            ("Name the four parts of risk assessment.", "Condition, functional capacity, emotional status, procedure"),
            ("Which consent is added for risk?", "Witnessed written high risk consent"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "prin_ch03_anticoagulants",
        "Cardiac Patients, Anticoagulant and Antiplatelet Therapy",
        "14 min read",
        [
            "Unstable angina, congestive cardiac failure, valvular septal defects and myocardial infarction increase risk fourfold (OMS Reference, p58).",
            "No need to withdraw anticoagulants for nonsurgical or minor surgical dental procedures (p59).",
            "PTR 1.5-2 and INR 2.0-3.0: do not alter; INR 2.5-3.5: may be altered; INR above 3.5: delay invasive work (p59).",
            "Oral anticoagulants block vitamin K dependent factors II, VII, IX and X (p59).",
            "Aspirin irreversibly acetylates platelet cyclo-oxygenase; platelet life is 8-10 days (p60).",
        ],
        "Confirm PTR and INR on the day of surgery, not only at the planning visit.",
        (
            ["Describe the management of a patient on anticoagulant therapy who needs an extraction."],
            ["Antiplatelet drugs and dental surgery.", "Indications for anticoagulants.", "Preoperative work up of a cardiac patient."],
            ["Name the vitamin K dependent factors.", "Normal Ivy bleeding time.", "Within how many hours can dosage be restored?"],
        ),
        [
            ("Cardiac Patients: Overview", """(`OMS Reference` [p58-p59])

**Categories**

- Congenital or rheumatic heart disease
- Ischemic (coronary artery) disease
- Heart disease needing prosthetic valve replacement
- Hypertension

All cardiac disease carries high risk under general anesthesia; **unstable angina, congestive cardiac failure, valvular septal defects and myocardial infarction raise it fourfold**. History of CABG, angioplasty or valve replacement is significant. Cardiac disease is not an absolute contraindication: weigh benefit against risk when choosing anesthesia."""),
            ("Investigations and Perioperative Care", """(`OMS Reference` [p59])

**Preoperative**

- Chest radiograph (PA), ECG, echocardiogram, stress test
- Lipid profile, bleeding time, clotting time, prothrombin time and INR if on long term anticoagulants

**Preoperative medication:** antibiotic prophylaxis for rheumatic heart disease or valve replacement. A patient on **injection Penidura LA every 3 weeks** is operated immediately after the scheduled dose.

**Intra and postoperative**

- Monitor with ECG, pulse oximeter, arterial line
- CVP cut down if necessary
- IV cardiac drugs until oral feeds
- Avoid fluid overload, especially in congestive failure; judge volume by CVP"""),
            ("Anticoagulants: Indications, Drugs, Action", """(`OMS Reference` [p59])

Withdrawing therapy may precipitate thromboembolism. **No need to withdraw for nonsurgical or minor surgical dental procedures.** With INR and PTR in the therapeutic range, manage minor bleeding by local measures; if not within permissible levels, shift to IV heparin.

**Indications:** deep vein thrombosis; pulmonary embolism; rheumatic heart disease and atrial fibrillation (the book prints "Arterial Fibrillation"); prosthetic valve; coronary artery disease (MI, unstable angina); stroke. Warfarin in CAD and CVA is controversial.

**Oral anticoagulants (coumarins and indandiones)**

| Drug | Strength |
|---|---|
| Acenocoumarol (Acitrom) | 1, 2, 3, 4 mg |
| Dicoumarol | 50 mg |
| Phenindione | |
| Warfarin (Uniwarfarin) | 1, 2, 5 mg |

**Action:** antagonize synthesis of vitamin K dependent factors **II, VII, IX, X** in the liver. Effect appears only after body stores are used up, and persists after withdrawal until the liver makes the factors again."""),
            ("Protocol for the Anticoagulated Patient", """(`OMS Reference` [p59-p60])

- History: dose, medical status, PTR and INR
- Proper antibiotic cover
- Schedule within 2 days once the desired range is reached

| PTR | INR | Action |
|---|---|---|
| 1.5-2 | 2.0-3.0 | Do not stop or alter the dose |
| 2.0-2.5 | 2.5-3.5 | Dose may be altered |
| Above 2.5 | Above 3.5 | Delay invasive procedure until dose is reduced |

- Consult the physician about dose change; **confirm PTR and INR on the day of surgery**
- Atraumatic technique; control bleeding by local measures
- Dose can be regulated back in **48-72 hours** with the physician"""),
            ("Antiplatelet Drugs", """(`OMS Reference` [p60])

- **Aspirin** (Colisprin, Ecosprin 75 or 150 mg), dipyridamole, **clopidogrel 75 mg**, ticlopidine 250 mg.
- **Action:** irreversibly acetylate and inhibit cyclo-oxygenase, preventing thromboxane A2; platelet aggregation and plug formation fail and bleeding time rises.
- **Used in:** post myocardial infarction, unstable angina, CVA, coronary bypass grafting.

**Screening before surgery**

| Test | Normal |
|---|---|
| Platelet Function Analyzer 100 (PFA 100) | 60-120 s |
| Ivy bleeding time | 1-6 minutes |

Only if Ivy bleeding time exceeds **20 minutes** is clinically significant postoperative bleeding expected; then aspirin may be stopped for **3-5 days** so that new platelets enter the circulation. Platelet life cycle: **8-10 days**."""),
        ],
        [("Anticoagulant versus antiplatelet", ["Feature", "Anticoagulant", "Antiplatelet"],
          [["Target", "Factors II, VII, IX, X", "Platelet cyclo-oxygenase"], ["Test", "PTR, INR", "PFA 100, Ivy bleeding time"], ["Examples", "Warfarin, acenocoumarol", "Aspirin, clopidogrel"]])],
        "a three band INR scale: 2.0-3.0 continue, 2.5-3.5 may alter, above 3.5 delay.",
        [
            ("Conditions that raise cardiac risk fourfold?", "Unstable angina, CCF, valvular septal defect, MI"),
            ("Stop warfarin for a simple extraction?", "No, if INR is in range"),
            ("Alternative when INR is not in range?", "IV heparin"),
            ("Vitamin K dependent factors?", "II, VII, IX, X"),
            ("INR at which to delay surgery?", "Above 3.5"),
            ("When should appointment be fixed?", "Within 2 days of achieving the range"),
            ("Time to restore anticoagulation?", "48-72 hours"),
            ("How does aspirin act?", "Irreversibly acetylates cyclo-oxygenase"),
            ("Normal PFA 100?", "60-120 seconds"),
            ("Normal Ivy bleeding time?", "1-6 minutes"),
            ("Platelet life cycle?", "8-10 days"),
            ("How long is aspirin stopped if needed?", "3-5 days"),
            ("Timing of surgery with Penidura LA?", "Immediately after the scheduled dose"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "prin_ch03_heart_disease",
        "Congenital, Rheumatic and Ischemic Heart Disease, Myocardial Infarction and Prosthetic Valves",
        "14 min read",
        [
            "Rheumatic heart disease prophylaxis: amoxicillin 2 g 1 hour before the procedure (OMS Reference, p60).",
            "Anginal chest pain: stop, nitroglycerin 0.4 mg sublingually, up to 3 tablets in 15 minutes (p60).",
            "No routine dental care until at least six months after myocardial infarction (p61).",
            "Epinephrine 1:100,000, not more than 3 cartridges, aspirate and inject slowly (p61).",
            "Stable angina: routine care; unstable angina: only care to relieve pain or infection (p61).",
        ],
        "Never use a vasoconstrictor cord or vasopressor to control bleeding in a heart patient.",
        (
            ["Describe the dental management of a patient with ischemic heart disease."],
            ["Management of angina in the dental chair.", "Dental care after myocardial infarction.", "Prosthetic heart valve patient."],
            ["Antibiotic dose in rheumatic heart disease?", "How long after MI is routine care delayed?"],
        ),
        [
            ("Congenital Heart Disease", """(`OMS Reference` [p60])

**Potential problems**

1. Infective endarteritis
2. Prolonged bleeding after scaling or surgery. In right to left shunts from thrombocytopenia, lack of coagulation factors due to thrombosis in small vessels, or anticoagulants
3. Congestive cardiac failure: infection, cardiac arrest, dysrhythmia, breathing difficulty from pulmonary edema

**Treatment:** antibiotic prophylaxis; avoid dehydration with oral infection; test bleeding time and prothrombin time and consult the physician if prolonged."""),
            ("Rheumatic Heart Disease", """(`OMS Reference` [p60])

- **Problem:** infective endarteritis.
- **Prophylaxis:** **amoxicillin 2 g, 1 hour** before the procedure.
- Patients on daily low dose or monthly penicillin to prevent recurrent rheumatic fever continue their medication."""),
            ("Angina Pectoris", """(`OMS Reference` [p60-p61])

**Potential problems:** stress may precipitate an attack; myocardial infarction; sudden death from dysrhythmia or arrest without acute MI.

**Chest pain during treatment**

1. Stop the procedure
2. **Nitroglycerin 0.4 mg sublingually** and observe
3. If pain lasts beyond 2-3 minutes monitor vitals; up to **3 tablets within 15 minutes**
4. Pain persisting, stable patient: transfer to hospital emergency and call a physician. Unstable: call for help and be ready for CPR
5. Stable angina relieved in 2-3 minutes: continue or end as circumstances dictate

- Unstable angina relieved in 2-3 minutes: **end the appointment** and inform the physician
- End if fatigued or pulse rate or rhythm changes
- No vasopressor except epinephrine 1:100,000 or 1:200,000 in local anesthetic; none to control bleeding; no vasopressor gingival cord
- **Stable angina:** routine care. **Unstable:** only relief of pain or infection

**Management**

- Detailed history, physician referral and evaluation
- Reduce stress, warm approach, let the patient voice fears, short morning appointments
- Premedication **diazepam 5-10 mg**; prophylactic nitroglycerin 1 tablet
- N2O sedation; effective local anesthesia: **epinephrine 1:100,000 can and should be used**, aspirate, inject slowly"""),
            ("Acute Myocardial Infarction", """(`OMS Reference` [p61])

**Potential problems:** cardiac arrest; congestive failure; bleeding from anticoagulants; infective endocarditis complicating an implanted pacemaker; electrical interference with pacemaker.

**Management**

- No routine care for **at least six months** (risk of new infarction)
- Consult the physician; short morning appointments
- Stop if fatigue, breathlessness, pulse change or chest pain, and inform physician
- Local anesthetic with **epinephrine 1:100,000, not more than 3 cartridges**, aspirate, slow
- Premedication **diazepam 5-10 mg**
- Anticoagulants: physician adjusts so that PT is **twice normal or less** (takes 3-4 days); repeat PT on the day

| Drug | Caution |
|---|---|
| Digitalis | Nausea and vomiting; avoid stimulating gag reflex |
| Antisialogogues (atropine, methantheline) | Tachycardia; ask the physician |
| Antiarrhythmics (quinidine, procainamide) | Nausea and vomiting; oral ulcers may indicate agranulocytosis |
| Antihypertensives | Check BP |

Avoid ultrasonic scaler (cavitron) and electrocautery with a pacemaker."""),
            ("Prosthetic Heart Valves", """(`OMS Reference` [p61])

**Problems:** prosthetic valve endocarditis from transient bacteremia; prolonged bleeding on anticoagulants.

**Management**

- Antibiotic prophylaxis for **all dental procedures**
- For scaling or surgery the physician reduces anticoagulant so PT is **twice normal or less** on the day"""),
        ],
        [("Stable versus unstable angina", ["Feature", "Stable", "Unstable"],
          [["Dental care", "Routine", "Pain or infection relief only"], ["After relief by NTG", "Continue or terminate", "Terminate and inform physician"]])],
        "an angina chairside flowchart from stop, nitroglycerin, monitor, to transfer or CPR.",
        [
            ("Commonest listed problem in RHD?", "Infective endarteritis"),
            ("Prophylaxis dose?", "Amoxicillin 2 g one hour before"),
            ("First step in chest pain?", "Stop the procedure"),
            ("NTG dose and limit?", "0.4 mg sublingual, 3 tablets in 15 minutes"),
            ("Care in unstable angina?", "Only to relieve pain or infection"),
            ("Premedication dose?", "Diazepam 5-10 mg"),
            ("Delay after MI?", "At least six months"),
            ("Maximum cartridges with 1:100,000?", "3"),
            ("Target PT for surgery on anticoagulants?", "Twice normal or less"),
            ("Instruments avoided with pacemaker?", "Cavitron and electrocautery"),
            ("Digitalis patient: avoid?", "Stimulating the gag reflex"),
            ("Prophylaxis with prosthetic valve?", "For all dental procedures"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "prin_ch03_hypertension",
        "Hypertension: Classification and Management in Oral Surgery",
        "12 min read",
        [
            "Hypertension is blood pressure above 140/90 mm Hg (OMS Reference, p61).",
            "Stage II (160/100 or more): recheck in 5 minutes, noninvasive care only; emergency care only below 180/110 (p62).",
            "Hypertensive crisis above 220/120: no dental therapy until corrected (p62).",
            "Give the morning antihypertensive with sips of water (p62).",
            "Epinephrine must not be used in any form with pargyline or other MAOI (p63).",
        ],
        "Uncontrolled pressure means both anesthetic risk and a bleeding field.",
        (
            ["Classify hypertension and describe the management of a hypertensive patient for oral surgery."],
            ["JNC 7 classification.", "Lifestyle modifications for hypertension.", "Drug interactions in hypertensives."],
            ["Define hypertension.", "What is a hypertensive crisis?"],
        ),
        [
            ("Definition and Effects", """(`OMS Reference` [p61-p62])

> **Hypertension:** "Hypertension is considered to be the elevation of the blood pressure greater than 140/90 mm of mercury."

Uncontrolled hypertension:

- Reflects cardiac status and increases anesthetic risk
- Causes excessive bleeding at the operation site and blood loss"""),
            ("Tables 3.1 and 3.2 Classification and Dental Care", """(`OMS Reference` [p62], after JNC 7; highest category decides)

| Class | Systolic | Diastolic | Dental management |
|---|---|---|---|
| Normal | below 120 | below 80 | Regular care |
| Prehypertension | 120-139 | 80-89 | Regular care; advise of BP status; lifestyle changes |
| Stage I | 140-159 | 90-99 | Regular care; physician consultation; stress reduction |
| Stage II | 160 or more | 100 or more | Recheck in 5 min; noninvasive care only; definitive emergency care only if below 180/110; refer for immediate follow up; stress reduction |
| Hypertensive crisis | above 220 | above 120 | Recheck in 5 min; no routine or emergency dental therapy until corrected; manage emergency with antibiotics and analgesics; hospitalize and lower at once if organ damage, otherwise immediate physician follow up |"""),
            ("Table 3.3 Lifestyle Modifications", """(`OMS Reference` [p62])

- Maintain normal weight; smaller meal and snack portions; limit calorie containing drinks
- Reduce saturated and total fat
- More fruit, vegetables and low fat dairy (rich in K and Ca)
- Salt below **6.0 g NaCl** a day
- Less sedentary time; daily aerobic activity
- Alcohol: no more than two drinks a day (0.5 ounce ethanol each) for most men; one for women or lighter persons"""),
            ("Investigations and Perioperative Care", """(`OMS Reference` [p62-p63])

**Preoperative**

- Chest radiograph (PA) for cardiac enlargement, ECG, USG of kidneys
- Ophthalmic check for papilledema and retinal hemorrhage
- BUN, creatinine, electrolytes

Control pressure before surgery; morning dose with sips of water.

**Intra and postoperative**

- Continuous BP; ECG and pulse oximeter
- Continue antihypertensives
- Patients on diuretics: IV potassium supplements after surgery
- Under local anesthesia use solution **without adrenaline, or bupivacaine** (as printed, "which does not have any significant effect on the cardiac status")

**Extra (not from the source):** bupivacaine is cardiotoxic in overdose; keep within the maximum dose."""),
            ("Potential Problems", """(`OMS Reference` [p63])

1. Stress may raise BP and precipitate MI or CVA
2. Very high BP: excessive bleeding after surgery or scaling
3. On antihypertensives: nausea and vomiting, hypertension or postural hypotension
4. Excess vasopressor: dangerous rise
5. Many antihypertensives potentiate barbiturate sedation
6. Sedatives with some antihypertensives cause hypotensive episodes"""),
            ("Management and Drug Considerations", """(`OMS Reference` [p63])

- History of BP and medicines; physician referral
- Premedication, short morning appointments, concerned atmosphere, talk about fears, N2O sedation, avoid hypoxia
- Terminate if stressed
- Change chair position slowly and support when getting up (orthostatic hypotension)
- Avoid stimulating gag reflex
- Choose sedative and dose with the physician

**Drugs**

- Small concentration of vasopressor (**epinephrine 1:100,000**), **no more than 3 cartridges**, aspirate, inject slowly
- No vasopressor for local bleeding control or in gingival cord
- Reduce doses of barbiturates and other sedatives
- Avoid CNS depressants (sedatives, hypnotics, narcotics) with MAOIs
- **No epinephrine in any form** with pargyline (printed "paryline", Ecetonyl) or any MAOI"""),
        ],
        [("Stage I versus Stage II", ["Feature", "Stage I", "Stage II"],
          [["Pressure", "140-159 / 90-99", "160 / 100 or more"], ["Care", "Regular with consultation", "Noninvasive only; refer"]])],
        "a blood pressure ladder from normal to crisis with the dental action beside each rung.",
        [
            ("Define hypertension.", "BP above 140/90 mm Hg"),
            ("Prehypertension range?", "120-139 / 80-89"),
            ("Stage I range?", "140-159 / 90-99"),
            ("Stage II dental care?", "Noninvasive only"),
            ("BP limit for emergency care in stage II?", "Below 180/110"),
            ("Crisis level?", "Above 220/120"),
            ("Eye findings looked for?", "Papilledema and retinal hemorrhage"),
            ("Salt limit?", "Below 6 g a day"),
            ("Diuretic patient after surgery needs?", "IV potassium"),
            ("Cartridge limit?", "3 of 1:100,000"),
            ("Drug class where epinephrine is banned here?", "MAOIs such as pargyline"),
            ("How to prevent postural hypotension?", "Raise the chair slowly and support the patient"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "prin_ch03_respiratory_asthma",
        "Respiratory Disease and Bronchial Asthma",
        "14 min read",
        [
            "Any respiratory disease is first characterized by dyspnea (OMS Reference, p63).",
            "The key question is respiratory reserve and ability to tolerate general anesthesia (p63).",
            "Asthma is a chronic inflammatory disorder with mostly reversible obstruction; atopy is the strongest factor (p64).",
            "Elective work only if asymptomatic or well controlled; own inhaler at every visit (p64-p65).",
            "Nitrous oxide helps mild to moderate asthma and is contraindicated in severe asthma (p65).",
        ],
        "Before an asthmatic is seated: dose taken, inhaler present, oxygen ready.",
        (
            ["Describe the dental management of an asthmatic patient."],
            ["Preoperative work up in respiratory disease.", "Asthma triggers in the dental clinic.", "Oral changes in asthma."],
            ["Define asthma.", "Best appointment time?", "Which drugs for pretreatment?"],
        ),
        [
            ("Respiratory Diseases", """(`OMS Reference` [p63-p64])

- **Obstructive:** asthma, chronic bronchitis, pneumothorax, emphysema (as grouped in the book). **Infiltrative:** inflammatory changes in alveolar walls.
- Decreased pulmonary reserve is a great risk under general anesthesia. Ask about bidi or cigarette smoking, past tuberculosis, its drugs and duration.
- Under local anesthesia keep the bronchodilator inhaler ready.

**Investigations:** chest radiograph PA, pulmonary function tests, arterial blood gases, sputum for AFB and culture, bronchoscopy if required.

**Preparation:** stop smoking; treat acute infection with antibiotics; bronchodilators before, during and after; patient carries inhaler.

**Intra and postoperative:** monitor arterial blood gases; avoid fluid overload; replace blood loss with whole blood or packed cells."""),
            ("Asthma: Definition, Risk, Oral Changes", """(`OMS Reference` [p64])

> **Asthma:** "It is described as a chronic inflammatory disorder involving many cell types, manifesting with episodes of chest tightness, coughing, laboured breathing and wheezing, all of which are related to bronchiole inflammation."

- Lasts moments or days; obstruction from inflammation and spasm, mostly reversible.
- **Atopy** is the strongest identifiable factor; family history of allergy.
- **Oral changes:** more caries with reduced saliva; more mucosal changes; more gingivitis.

**Safe care depends on** pulmonary function, tendency to an acute episode, immune function, adrenal status.

**Risk factors for exacerbation:** frequency of attacks, precipitating agents, drugs used, time since last emergency treatment.

Elective work only in patients **asymptomatic or well controlled**.

**Dental materials that may exacerbate:** dentifrices, fissure sealants, enamel dust, methyl methacrylate; fluoride trays and cotton rolls."""),
            ("Immune Status and Assessment", """(`OMS Reference` [p64-p65])

- Severe asthmatics on large systemic corticosteroid doses are immunosuppressed and may have adrenal suppression: consider **antibiotic prophylaxis** and **corticosteroid replacement** to prevent adrenal crisis.

**Before treatment**

1. Assess risk by detailed history
2. Frequency and severity of acute episodes
3. Review medicines (indicator of severity)
4. Identify specific triggers"""),
            ("Preventing an Acute Attack", """(`OMS Reference` [p65])

1. Confirm the last scheduled dose was taken
2. Own metered dose inhaler at every visit; if none used routinely, give one from the emergency kit
3. Late morning or late afternoon appointment
4. Bronchodilator and oxygen available
5. Prophylactic dose of "B2 antagonist bronchodilator" (as printed) may prevent loss of lung function
6. An H1 antihistamine pretreatment blunts bronchoconstriction; promethazine and diphenhydramine are also antiemetic and sedative
7. Anxiety is a trigger: confirm medication and use the stress reduction protocol

**Extra (not from the source):** item 5 must be a beta-2 **agonist** (such as salbutamol). A beta-2 antagonist would provoke bronchospasm.

**Nitrous oxide (Malamed):** prevents symptoms in mild to moderate asthma; contraindicated in severe asthma (airway irritation)."""),
            ("Points for the Oral Health Professional", """(`OMS Reference` [p65])

- Long term NSAIDs mask infection and inflammation
- Current or recent long term corticosteroids: may need steroid replacement
- They are more prone to bacterial infection: antibiotic prophylaxis
- Poor suction tip position, fluoride trays or cotton rolls can trigger a reaction
- Use rubber dam judiciously
- Prolonged supine position, bacterial aerosols and ultrasonically nebulized water can trigger
- Aeroallergens such as enamel dust"""),
        ],
        [("Nitrous oxide in asthma", ["Severity", "Use"],
          [["Mild to moderate", "Helps prevent attacks"], ["Severe", "Contraindicated"]])],
        "a chairside asthma checklist: dose, inhaler, time, oxygen, triggers.",
        [
            ("First symptom of respiratory disease?", "Dyspnea"),
            ("What matters most to the surgeon?", "Respiratory reserve"),
            ("Define asthma.", "Chronic inflammatory disorder with episodic wheeze, cough, tightness and laboured breathing"),
            ("Strongest factor?", "Atopy"),
            ("Oral changes?", "Caries, reduced saliva, mucosal changes, gingivitis"),
            ("Which asthmatics get elective care?", "Asymptomatic or well controlled"),
            ("Appointment time?", "Late morning or late afternoon"),
            ("Dental material trigger example?", "Methyl methacrylate"),
            ("Antihistamines that also sedate?", "Promethazine and diphenhydramine"),
            ("Nitrous oxide in severe asthma?", "Contraindicated"),
            ("Why NSAIDs complicate care?", "They mask infection and inflammation"),
            ("Steroid user needs?", "Replacement therapy and antibiotic cover"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "prin_ch03_renal_hepatic",
        "Renal and Hepatic Disease",
        "11 min read",
        [
            "Renal disease disturbs acid base balance, calcium, phosphorus, fluid and electrolytes; with hypertension and anemia (OMS Reference, p65).",
            "Renal patients: washed packed cells, avoid potassium overload (p65).",
            "Recommended antibiotics in renal disease: amoxicillin, doxycycline, minocycline (p65).",
            "Liver disease: avoid halothane; correct clotting with vitamin K and fresh frozen plasma (p66).",
            "Maximum occupational risk in practice is from hepatitis B or C carriers (p66).",
        ],
        "Kidney: watch potassium and drug excretion. Liver: watch clotting and anesthetic metabolism.",
        (
            ["Describe the management of patients with renal and hepatic disease for oral surgery."],
            ["Renal disease and oral surgery.", "Hepatitis carrier in oral surgery."],
            ["Which anesthetic gas is avoided in liver disease?", "Name safe antibiotics in renal disease."],
        ),
        [
            ("Renal Diseases", """(`OMS Reference` [p65])

Renal failure, acute glomerulonephritis and nephrotic syndrome carry significant surgical risk: changes in acid base balance, serum calcium and phosphorus, fluid retention and electrolytes; postoperative sepsis; hypertension from fluid retention, and anemia.

**Investigations**

- BUN, creatinine, electrolytes; creatinine clearance
- Calcium and phosphorus
- Urine physical and microscopic
- USG and Doppler of kidneys; radionuclide clearance scan

**Intra and postoperative**

- Monitor fluid, acid base and electrolytes; renal profile during and after
- Replace blood with **washed packed cells**
- Avoid potassium overload
- Broad spectrum antibiotic cover; most are renally excreted and only a few are proved safe: **amoxicillin, doxycycline, minocycline**"""),
            ("Hepatic Diseases", """(`OMS Reference` [p66])

- Suspect silent liver disease with chronic alcohol, substance abuse, repeated transfusions, viral hepatitis.
- Liver biotransforms drugs and anesthetic gases and synthesizes with vitamin K.
- Protect theatre staff and patients from hepatitis; risk depends on carrier type A, B, C or D; maximum from **B or C**.

**Investigations:** SGOT, SGPT; total, direct, indirect bilirubin; albumin; alkaline phosphatase; bleeding and clotting time; PT, plasma thromboplastin time, INR; USG liver; Australia antigen.

**Intra and postoperative**

- Avoid gases metabolized in the liver, such as **halothane**
- Correct coagulation with IV vitamin K and fresh frozen plasma
- Manage blood volume, cardiac output, urine volume and composition
- Potassium supplement in fluid replacement
- Sterilization precautions against transmission"""),
        ],
        [("Renal versus hepatic precautions", ["Feature", "Renal", "Hepatic"],
          [["Main danger", "Electrolytes, sepsis", "Bleeding, drug metabolism"], ["Blood product", "Washed packed cells", "Fresh frozen plasma"], ["Potassium", "Avoid overload", "Supplement"]])],
        "two columns, kidney and liver, each with tests and precautions.",
        [
            ("Name three renal conditions of surgical risk.", "Renal failure, glomerulonephritis, nephrotic syndrome"),
            ("Why hypertension in renal disease?", "Fluid retention"),
            ("Blood for renal patient?", "Washed packed cells"),
            ("Electrolyte to avoid overloading?", "Potassium"),
            ("Safe antibiotics listed?", "Amoxicillin, doxycycline, minocycline"),
            ("History suggesting silent liver disease?", "Alcohol, abuse, transfusions, hepatitis"),
            ("Gas to avoid in liver disease?", "Halothane"),
            ("Correct clotting with?", "Vitamin K and fresh frozen plasma"),
            ("Which hepatitis carriers are riskiest?", "B and C"),
            ("Test for hepatitis B?", "Australia antigen"),
            ("Imaging of liver?", "Ultrasound"),
            ("Potassium in liver disease fluids?", "Supplement"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "prin_ch03_diabetes",
        "Diabetes Mellitus in Oral Surgery",
        "12 min read",
        [
            "Absolute or relative insulin deficiency; type 1 and type 2 (OMS Reference, p66).",
            "Surgical groups: diet and oral drugs, insulin, and brittle diabetes (p66).",
            "Oral hypoglycemic users are shifted to insulin on the day; at least 200 g carbohydrate with covering insulin (p66).",
            "Unconscious hypoglycemic: 50% glucose IV (5-10 min) or glucagon 1 mg IM (15 min) (p67).",
            "Sliding scale: 80-120 plain 5% dextrose; 300 and above 14 units in normal saline (p67).",
        ],
        "When in doubt between hypo and hyperglycemia in a collapsing diabetic, glucose acts fastest.",
        (
            ["Describe the pre, intra and postoperative management of a diabetic patient for oral surgery."],
            ["Signs and treatment of hypoglycemia.", "Diabetic ketoacidosis.", "Sliding insulin scale."],
            ["What is brittle diabetes?", "Carbohydrate requirement under GA?"],
        ),
        [
            ("Basics", """(`OMS Reference` [p66])

> **Diabetes mellitus:** "Diabetes mellitus is caused by an absolute or relative deficiency of insulin in the body."

- **Type 1** (insulin dependent) more in the young; **type 2** (noninsulin dependent) in adults.
- The book classes a patient as diabetic when fasting glucose is constantly above **140 mg/dL**.

**Extra (not from the source):** current diagnostic threshold is fasting glucose 126 mg/dL or more. Quote the textbook figure and mention this if asked.

**Problems for the surgeon**

- Keep optimal sugar during and after to prevent hypo or hyperglycemia and ketoacidosis
- Infection prone: preoperative and postoperative broad spectrum antibiotics
- Renal failure, cardiac, eye and vascular complications"""),
            ("Surgical Grouping", """(`OMS Reference` [p66])

1. Controlled by diet and oral hypoglycemics
2. Controlled by insulin
3. **Brittle diabetes:** usually juvenile onset, labile needs, long standing sequelae (renal failure, retinopathy, vascular disease)

Elective surgery is usually uncomplicated in groups 1 and 2; group 3 needs more rigid control."""),
            ("Investigations and Preparation", """(`OMS Reference` [p66-p67])

- Chest radiograph, ECG
- Fasting and postprandial sugar, glucose tolerance test, BUN, creatinine, electrolytes
- Urine sugar and acetone
- Oral hypoglycemics changed to **insulin on the day**; under GA give at least **200 g carbohydrate** with insulin to cover
- Morning of surgery: blood and urine sugar by strips or glucometer"""),
            ("Intra and Postoperative: Table 3.4 Sliding Scale", """(`OMS Reference` [p67])

| Sugar (mg%) | Insulin |
|---|---|
| 80-120 | Plain 5% dextrose |
| 120-180 | 4 units in 5% dextrose |
| 180-250 | 8 units in 5% dextrose |
| 250-300 | 14 units in 5% dextrose |
| 300 and above | 14 units in normal saline |

- Antibiotic cover; monitor blood and urine sugar; prevent ketoacidosis and hypoglycemia
- Return to oral feeds and usual drugs as early as possible"""),
            ("Hypoglycemia and Ketoacidosis", """(`OMS Reference` [p67])

| Feature | Hypoglycemia | Diabetic ketoacidosis |
|---|---|---|
| Signs | Apprehensive, restless, agitated, moist pale skin, tachycardia, then coma | Vomiting, tachypnea, Kussmaul breathing (deep rapid regular), dehydration, circulatory collapse |
| Treatment | Conscious: oral carbohydrate. Unconscious: **50% glucose IV** (consciousness in 5-10 min) or **glucagon 1 mg IM** (15 min) | Insulin to normalize metabolism; restore fluids and electrolytes |"""),
        ],
        [("Hypoglycemia versus ketoacidosis", ["Feature", "Hypoglycemia", "Ketoacidosis"],
          [["Skin", "Moist, pale", "Dehydrated"], ["Breathing", "Not Kussmaul", "Kussmaul"], ["Treatment", "Glucose or glucagon", "Insulin and fluids"]])],
        "the sliding scale table and a two column comparison of hypoglycemia and ketoacidosis.",
        [
            ("Cause of diabetes?", "Absolute or relative insulin deficiency"),
            ("Type 1 is seen in?", "The young"),
            ("Fasting value used by the book?", "Constantly above 140 mg/dL"),
            ("Three surgical groups?", "Diet or oral drugs, insulin, brittle"),
            ("What is brittle diabetes?", "Labile juvenile onset diabetes with sequelae"),
            ("Change on day of surgery for oral drugs?", "Shift to insulin"),
            ("Carbohydrate under GA?", "At least 200 g"),
            ("Insulin at 180-250?", "8 units in 5% dextrose"),
            ("Fluid above 300?", "14 units in normal saline"),
            ("Sign of hypoglycemic skin?", "Moist and pale"),
            ("Glucagon dose?", "1 mg IM"),
            ("Breathing in ketoacidosis?", "Kussmaul"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "prin_ch03_thyroid_adrenal",
        "Thyroid and Adrenal Disorders",
        "12 min read",
        [
            "Euthyroid patients carry no risk; in hypo and hyperthyroidism postpone elective surgery until euthyroid (OMS Reference, p67).",
            "Thyroid storm lasts 24-48 hours with hyperpyrexia and is life threatening (p67).",
            "Untreated hypothyroid patients may pass into myxedema coma under stress (p67).",
            "Steroids for more than 2 weeks within a year before surgery: treat as adrenal insufficiency (p68).",
            "Cushing's: diabetes, sodium and water retention, hypertension, osteoporosis, poor healing, purpura (p67-p68).",
        ],
        "Ask every patient whether they took steroids in the past year.",
        (
            ["Describe the surgical management of patients with thyroid and adrenal disorders."],
            ["Thyroid storm.", "Adrenal insufficiency.", "Cushing's syndrome and oral surgery."],
            ["When is elective surgery safe in thyroid disease?", "Steroid history that matters?"],
        ),
        [
            ("Thyroid: Groups and Signs", """(`OMS Reference` [p67])

Three groups: hypothyroid, euthyroid, hyperthyroid.

| State | Features |
|---|---|
| Hypothyroidism | Water and mucopolysaccharide retention, slow metabolism: bradycardia, constipation, lethargy, hypothermia; poor response to stress, **myxedema coma** |
| Hyperthyroidism | Hypermetabolic catabolic state: tachycardia, diarrhea, heat intolerance; under stress, **thyroid storm** |

**Thyroid storm:** metabolic hyperactivity for 24-48 hours, severe exacerbation usually with hyperpyrexia; life threatening; needs control of hyperpyrexia, tachycardia and cardiac failure."""),
            ("Thyroid: Investigations and Care", """(`OMS Reference` [p67])

**Investigations:** T3, T4, TSH; electrolytes; serum proteins; radionuclide thyroid scan.

**Care**

- Monitor hormones; continuous BP, pulse, temperature
- Watch for hypo or hyperthyroid signs; monitor the heart, especially in crisis
- Infuse thyroid hormone if hypothyroid signs appear
- **Storm:** cool the patient, IV glucose and fluids, glucose and corticosteroids
- Use narcotics and anesthetics carefully in hypothyroid patients (profound depression)"""),
            ("Adrenal Disorders", """(`OMS Reference` [p67-p68])

- **Cushing's syndrome (overproduction):** diabetes, sodium and water retention, potassium loss, hypertension, fat redistribution, osteoporosis, poor wound healing, purpura. During surgery keep carbohydrates, sodium, potassium and BP optimal; postoperative bleeding and delayed healing.
- **Underproduction:** adrenal suppression from exogenous steroids, or Addison's disease. Any patient who received steroids for **more than 2 weeks within a year** before surgery is a candidate."""),
            ("Adrenal: Investigations and Care", """(`OMS Reference` [p68])

**Investigations:** renal profile, electrolytes, fasting sugar, platelet count, coagulation profile. Supplement adequate exogenous steroid before the procedure in insufficiency.

**Care:** monitor vitals; adequate IV corticosteroid to prevent **adrenal crisis**; fluid and electrolyte balance; blood sugar."""),
        ],
        [("Hypothyroid versus hyperthyroid", ["Feature", "Hypothyroid", "Hyperthyroid"],
          [["Pulse", "Bradycardia", "Tachycardia"], ["Temperature", "Hypothermia", "Heat intolerance, hyperpyrexia"], ["Crisis", "Myxedema coma", "Thyroid storm"]])],
        "a balance: hypo and hyper signs on each side with their crises.",
        [
            ("Which thyroid group is safe?", "Euthyroid"),
            ("Crisis in hypothyroidism?", "Myxedema coma"),
            ("Crisis in hyperthyroidism?", "Thyroid storm"),
            ("Duration of storm?", "24-48 hours"),
            ("First physical measure in storm?", "Cooling"),
            ("Thyroid tests?", "T3, T4, TSH"),
            ("Drug caution in hypothyroid?", "Narcotics and anesthetics"),
            ("Cushing's is over or under production?", "Overproduction"),
            ("Primary adrenal underproduction disease?", "Addison's disease"),
            ("Steroid history that counts?", "More than 2 weeks within a year"),
            ("Danger to prevent?", "Adrenal crisis"),
            ("Healing in Cushing's?", "Delayed, with bleeding and purpura"),
        ],
    ),
]
