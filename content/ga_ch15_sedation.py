# -*- coding: utf-8 -*-
"""Chapter 15: Sedation Techniques for Dentistry (OMS Reference, PDF pages 261-266)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "ga_ch15_levels",
        "Indications and Levels of Sedation",
        "10 min read",
        [
            "Sedation serves uncooperative children, phobic adults, medically compromised and gagging patients (OMS Reference, p261).",
            "Only ASA I and II patients should be considered for sedation, as for GA (p261).",
            "Levels: conscious, minimal, moderate, deep sedation, then general anesthesia (p261).",
            "Moderate sedation: purposeful response to verbal command, airway unaided (p261).",
            "Deep sedation: response only to repeated or painful stimulation; airway may need help (p261).",
        ],
        "Sedation is a continuum: be ready to rescue the level below the one you intended.",
        (
            ["Define the levels of sedation and give the indications for sedation in dentistry."],
            ["Conscious sedation.", "Deep sedation versus general anesthesia."],
            ["Define minimal sedation.", "Which ASA grades are suitable?", "Name medical conditions that benefit from sedation."],
        ),
        [
            ("Indications", """(`OMS Reference` [p261])

- Uncooperative children
- Adults with genuine fear and phobia of dental treatment
- Medically compromised: cardiovascular disease, asthma, chronic epilepsy, spasticity, Parkinsonism
- Persistent fainting attacks or gagging

Printed: "As for general anesthesia, only patients who satisfy The American Society of Anesthesiologists (ASA) I and II criteria should be considered for sedation."

Early work: **Langa** (nitrous oxide) and **Jorgensen** (intravenous agents)."""),
            ("Conscious and Minimal Sedation", """(`OMS Reference` [p261])

> **Conscious sedation:** "It basically consists of a minimally depressed level of consciousness that retains the patient's ability to independently and continuously maintain an airway and respond appropriately to physical stimulation or verbal command and that is produced by a pharmacological or non-pharmacological method or a combination of both."

> **Minimal sedation:** "It comprises of a minimally depressed level of consciousness produced by a pharmacological method that retains the patient's ability to independently and continuously maintain an airway and respond normally to tactile stimulation and verbal command. Although cognitive function and coordination may be modestly impaired, ventilatory and cardiovascular functions are unaffected." """),
            ("Moderate and Deep Sedation", """(`OMS Reference` [p261])

> **Moderate sedation:** "It is a drug-induced depression of consciousness during which patients respond purposefully to verbal commands either alone or accompanied by light tactile stimulation. No interventions are required to maintain a patent airway, and spontaneous ventilation is adequate. Hemodynamic stability is usually maintained."

> **Deep sedation:** "Deep sedation is a drug-induced depression of consciousness during which patients cannot be easily aroused but respond purposefully following repeated or painful stimulation. The ability to independently maintain ventilatory function may be impaired. Patients may require assistance in maintaining a patent airway, and spontaneous ventilation may be inadequate. Hemodynamic stability is usually maintained." """),
            ("General Anesthesia", """(`OMS Reference` [p261])

> **General anesthesia:** "General anesthesia is a drug-induced loss of consciousness during which patients are not arousable even by painful stimulation. The ability to independently maintain ventilator function is often impaired. Patients require assistance in maintaining a patent airway, and positive pressure ventilation may be required because of depressed spontaneous ventilation or drug-induced depression of neuromuscular function. Cardiovascular function may be impaired." """),
        ],
        [("The continuum", ["Level", "Response", "Airway", "Ventilation", "Circulation"],
          [["Minimal", "Normal to voice and touch", "Unaffected", "Unaffected", "Unaffected"],
           ["Moderate", "Purposeful to voice or light touch", "No help", "Adequate", "Usually maintained"],
           ["Deep", "Purposeful to repeated or painful stimulus", "May need help", "May be inadequate", "Usually maintained"],
           ["GA", "Not arousable", "Needs help", "Often impaired", "May be impaired"]])],
        "a four step staircase from minimal sedation to general anesthesia marked with response, airway and ventilation.",
        [
            ("Two early workers named?", "Langa and Jorgensen"),
            ("ASA grades suitable?", "I and II"),
            ("Airway in conscious sedation?", "Maintained independently"),
            ("Can conscious sedation be non drug?", "Yes"),
            ("Response in minimal sedation?", "Normal to tactile and verbal"),
            ("Functions unaffected in minimal sedation?", "Ventilatory and cardiovascular"),
            ("Response in moderate sedation?", "Purposeful to verbal command"),
            ("Airway help in moderate sedation?", "Not required"),
            ("Arousal in deep sedation?", "Repeated or painful stimulation"),
            ("Ventilation in deep sedation?", "May be inadequate"),
            ("Arousal in GA?", "None, even with pain"),
            ("Ventilation support in GA?", "Positive pressure may be needed"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "ga_ch15_iv_sedation",
        "Intravenous Sedation and Midazolam Titration",
        "12 min read",
        [
            "Jorgensen's regime used dilute pentobarbitone, pethidine and hyoscine (OMS Reference, p261).",
            "Midazolam replaced diazepam: more potent and short acting (p262).",
            "Endpoint: delayed response and slurred speech, verbal contact kept; usually 0.03 to 0.05 mg/kg for about 45 minutes (p262).",
            "Oxygen by nasal cannula 1 to 2 L per minute with pulse oximetry (p262).",
            "Only persons trained in anesthesiology should give IV sedation (p262).",
        ],
        "Midazolam gives no analgesia: local anesthetic is still needed for anything painful.",
        (
            ["Describe intravenous sedation in dentistry with its advantages and disadvantages."],
            ["Midazolam sedation.", "Advantages of intravenous sedation."],
            ["Endpoint of midazolam titration?", "Antagonist available?", "Why was diazepam replaced?"],
        ),
        [
            ("Evolution", """(`OMS Reference` [p261-p262])

- First accepted regime: **Professor Jorgensen** of California; dilute **pentobarbitone, pethidine and hyoscine** slowly IV for mentally handicapped patients; effective but deep, slow recovery.
- Then small increments of **methohexitone** (Brevital) after a loading dose, giving ultralight anesthesia; comfort at the expense of breathing and circulation.
- **Diazepam** was long preferred; active metabolites, recirculation and painful injection with venous damage led to **midazolam**."""),
            ("Midazolam Technique", """(`OMS Reference` [p262])

- Anxiolytic with powerful **anterograde amnesia**.
- Titrate slowly to the endpoint: **delayed response** to questions and commands, some **slurring**; keep verbal contact.
- Usually **0.03 to 0.05 mg/kg**, about **45 minutes** of sedation.
- No analgesia. Minimal cardiovascular but possibly marked respiratory depression: monitor, pulse oximetry, oxygen by cannula **1 to 2 L/min**.
- Meet recovery criteria before discharge, escort home by a responsible adult; give in the morning, normal activity next day.
- **Flumazenil** reverses overdose."""),
            ("Advantages and Disadvantages", """(`OMS Reference` [p262])

| Advantages | Disadvantages |
|---|---|
| Highly effective, smooth induction | Venipuncture needed |
| Rapid onset | Infiltration, hematoma, thrombophlebitis |
| Titratable | More intensive monitoring |
| Patent vein is a safety factor | Delayed recovery possible |
| Salivary control | Escort needed |
| Less nausea and vomiting | |
| Gag reflex reduced | |
| Motor disturbances (epilepsy, cerebral palsy) reduced | |"""),
            ("Drugs Commonly Available", """(`OMS Reference` [p262])

| Group | Drugs |
|---|---|
| Benzodiazepines | Diazepam, midazolam |
| Barbiturates | Thiopentone, methohexitone |
| Nonbarbiturate hypnotics | Propofol, ketamine, etomidate |
| Antihistaminics | Promethazine |
| Narcotic agonists | Pethidine, pentazocine, fentanyl |"""),
        ],
        [("Midazolam versus diazepam for sedation", ["Feature", "Midazolam", "Diazepam"],
          [["Potency", "Higher", "Lower"], ["Duration", "Short", "Prolonged by metabolites"], ["Injection", "Comfortable", "Painful"]])],
        "a titration graph with small increments of midazolam rising to the sedation endpoint.",
        [
            ("Who devised the first accepted IV regime?", "Jorgensen"),
            ("Its three drugs?", "Pentobarbitone, pethidine, hyoscine"),
            ("Trade name of methohexitone?", "Brevital"),
            ("Current IV agent of choice?", "Midazolam"),
            ("Signs of endpoint?", "Delayed response and slurred speech"),
            ("Dose usually needed?", "0.03 to 0.05 mg/kg"),
            ("Duration of sedation?", "About 45 minutes"),
            ("Oxygen flow?", "1 to 2 L per minute"),
            ("Main risk of midazolam?", "Respiratory depression"),
            ("Antagonist?", "Flumazenil"),
            ("When to give the agent?", "In the morning"),
            ("Who may administer IV sedation?", "Persons trained in anesthesiology"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "ga_ch15_propofol_ketamine",
        "Propofol and Ketamine for Sedation",
        "12 min read",
        [
            "Propofol infusion is titratable with rapid recovery whatever its length (OMS Reference, p262).",
            "Propofol is antiemetic at low dose; orientation in 5 to 10 minutes (p262).",
            "Ketamine gives dissociative anesthesia with intense analgesia and keeps the airway open (p262-p263).",
            "Avoid ketamine in hypertension and ischemic heart disease; it raises intracranial and intraocular pressure (p263).",
            "Ketamine sedation: 0.1 to 0.5 mg/kg IV or 2 to 4 mg/kg IM (p263).",
        ],
        "A benzodiazepine before ketamine blunts both the pressor response and the dreams.",
        (
            ["Describe the use of propofol and ketamine for sedation in dentistry."],
            ["Propofol sedation.", "Ketamine in dentistry.", "Emergence phenomenon."],
            ["Why is propofol suited to day care?", "Half life of ketamine?", "What is Fergusson's gag used for here?"],
        ),
        [
            ("Propofol", """(`OMS Reference` [p262])

- Recent IV agent for induction, maintenance and sedation with local anesthesia.
- Continuous infusion: titratable, rapid recovery irrespective of duration.
- Amnesia at infusion rates above **30 micrograms/kg/min**.
- Against midazolam: equal or better control, faster onset and offset.
- Printed sedative dose **1 to 2 mg/kg/min**.
- Antiemetic at low dose, no hangover, orientation in **5 to 10 minutes**.

**Extra (not from the source):** the printed rate is far above usual sedation rates (about 25 to 75 micrograms/kg/min)."""),
            ("Ketamine: Properties", """(`OMS Reference` [p262-p263])

- Phencyclidine derivative, nonbarbiturate hypnotic, **dissociative anesthesia**: sedation, amnesia, intense analgesia.
- Wide safety margin; no vein irritation.
- Tongue muscles do not relax, so the airway stays open; obstruction is mechanical (saliva, pressure on the jaw).
- Despite retained reflexes, aspiration occurs; sedative premedication raises it, especially at anesthetic doses (1 to 2 mg/kg IV, 8 to 10 mg/kg IM)."""),
            ("Ketamine: Adverse Effects", """(`OMS Reference` [p263])

- Marked rise in heart rate and BP, modified by midazolam **0.05 to 0.07 mg/kg IV**.
- Avoid in **hypertension and ischemic heart disease**.
- Transient, insignificant respiratory depression.
- Raises **intracranial and intraocular pressure**; nausea and vomiting.
- Purposeless limb movements, myoclonus, athetoid mouth and tongue movement; jaw rigidity may need **Fergusson's mouth gag**.
- **Emergence phenomena** (vivid dreams, hallucinations, illusions); 0 to 5% in children; reduced by IV benzodiazepine before induction.
- Elimination half life **2 to 3 hours**: delayed recovery."""),
            ("Low Dose Use and Combination", """(`OMS Reference` [p263])

- Sedation and analgesia: **0.1 to 0.5 mg/kg IV** or **2 to 4 mg/kg IM**; infusion **10 to 20 micrograms/kg/min** is better than boluses.
- **Propofol with ketamine:** ketamine 10 to 30 micrograms/kg/h added to propofol 0.5 to 1.5 mg/kg/h (as printed): titratable sedation, analgesia, stability, less respiratory depression, few psychic effects."""),
        ],
        [("Propofol versus ketamine", ["Feature", "Propofol", "Ketamine"],
          [["Analgesia", "Not stated", "Intense"], ["Recovery", "Rapid and clear", "Delayed"], ["Blood pressure", "Falls (Ch 14)", "Rises"], ["Vomiting", "Antiemetic", "Increased"]])],
        "two columns for propofol and ketamine showing airway, blood pressure, recovery and vomiting.",
        [
            ("Why is propofol titratable?", "Continuous infusion"),
            ("Infusion rate giving amnesia?", "Above 30 micrograms per kg per minute"),
            ("Orientation returns in?", "5 to 10 minutes"),
            ("Extra property at low dose?", "Antiemetic"),
            ("Type of anesthesia with ketamine?", "Dissociative"),
            ("Why is the airway maintained?", "Tongue muscles do not relax"),
            ("Drug to blunt pressor response?", "Midazolam"),
            ("Pressures raised?", "Intracranial and intraocular"),
            ("Half life of ketamine?", "2 to 3 hours"),
            ("Emergence reactions in children?", "0 to 5%"),
            ("IV sedative dose of ketamine?", "0.1 to 0.5 mg/kg"),
            ("IM sedative dose?", "2 to 4 mg/kg"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "ga_ch15_drug_combinations",
        "Fentanyl, Neurolept Analgesia and Pethidine with Promethazine",
        "8 min read",
        [
            "Fentanyl acts for 30 to 45 minutes and suits outpatients (OMS Reference, p263).",
            "Sedative dose 1 to 2 micrograms/kg IV with another hypnotic (p263).",
            "Neurolept analgesia: droperidol with fentanyl (Innovar) (p263).",
            "Neurolept analgesia is too long acting for dental outpatients and is discouraged (p263).",
            "Pethidine with promethazine is of historical interest only (p263).",
        ],
        "In neurolept analgesia the patient is indifferent and still but can obey commands.",
        (
            ["Write a note on neurolept analgesia."],
            ["Neurolept analgesia.", "Fentanyl in dental sedation."],
            ["Components of Innovar?", "Duration of droperidol?", "Why was pethidine with promethazine given up?"],
        ),
        [
            ("Fentanyl Combination", """(`OMS Reference` [p263])

- Short acting narcotic (**30 to 45 min**), ideal for outpatient dentistry; does not cause hypotension.
- Higher doses: bradycardia, respiratory depression, nausea, vomiting, muscle rigidity.
- Sedation: **1 to 2 micrograms/kg IV** with midazolam, methohexitone or propofol."""),
            ("Neurolept Analgesia", """(`OMS Reference` [p263])

> **Neurolept analgesia:** "The term describes a state of indifference and immobilization where patient becomes pain free (analgesic), deeply sedated and partially or wholly amnesic, but yet remains capable of obeying commands and answering simple questions."

- Produced by **Innovar** (droperidol and fentanyl).
- Droperidol: tranquilizer and powerful antiemetic, up to 6 hours; fentanyl at most 45 minutes.
- Unsuitable for outpatient dentistry and discouraged in modern anesthesia."""),
            ("Pethidine and Promethazine", """(`OMS Reference` [p263])

- Historical. Pethidine 50 mg and promethazine 25 mg in one syringe, diluted to 5 mg/mL and 2.5 mg/mL.
- 1 to 2 mL IV at a time to effect; sedation 60 to 90 minutes, drowsy for hours.
- Abandoned for shorter, titratable drugs."""),
        ],
        [("Old and current combinations", ["Combination", "Status"],
          [["Droperidol and fentanyl", "Discouraged"], ["Pethidine and promethazine", "Abandoned"], ["Fentanyl with midazolam", "In use"]])],
        "a time line showing fentanyl ending at 45 minutes while droperidol continues to 6 hours.",
        [
            ("Duration of fentanyl?", "30 to 45 minutes"),
            ("Sedative dose?", "1 to 2 micrograms per kg"),
            ("High dose effect on muscle?", "Rigidity"),
            ("Does fentanyl lower BP?", "No"),
            ("Innovar contains?", "Droperidol and fentanyl"),
            ("Droperidol duration?", "Up to 6 hours"),
            ("Droperidol's second action?", "Antiemetic"),
            ("Can the patient obey commands?", "Yes"),
            ("Why unsuitable for outpatients?", "Prolonged action"),
            ("Pethidine dose in the mixture?", "50 mg"),
            ("Promethazine dose in the mixture?", "25 mg"),
            ("Duration of that sedation?", "60 to 90 minutes"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "ga_ch15_inhalation_sedation",
        "Inhalational Sedation: Relative Analgesia",
        "12 min read",
        [
            "Langa popularized the term relative analgesia in 1966 (OMS Reference, p264).",
            "Three elements: low to moderate nitrous oxide (0 to 70%), reassuring suggestion, fail safe equipment (p264).",
            "Pain control should come from local anesthesia; nitrous oxide only supplements it (p264).",
            "Contraindicated in nasal obstruction, URTI, serious psychiatric disorder, COPD, first trimester (p264).",
            "Acceptable surgery level of nitrous oxide is about 50 ppm (p264).",
        ],
        "In COPD, oxygen rich gas can remove the hypoxic drive and cause apnea.",
        (
            ["Describe inhalational sedation with nitrous oxide: indications, contraindications, merits and demerits."],
            ["Relative analgesia.", "Contraindications of nitrous oxide sedation."],
            ["Three elements of relative analgesia?", "Why is it unsafe in COPD?", "How is staff exposure reduced?"],
        ),
        [
            ("Concept", """(`OMS Reference` [p264])

**Three elements:**

1. low to moderate concentration of nitrous oxide in oxygen (**0 to 70%**)
2. reassuring, semi hypnotic suggestion as it acts
3. **fail safe equipment**, especially preventing 100% nitrous oxide

- Sevoflurane 0.1 to 0.3% with 40% N2O in oxygen has been used for conscious sedation in children.
- "Relative analgesia" is misleading: Langa thought 20 to 30% N2O enough without LA, but pain control should be by LA, so "**inhalational sedation**" is better."""),
            ("Indications and Contraindications", """(`OMS Reference` [p264])

| Indications | Contraindications |
|---|---|
| Uncooperative children of reasoning age | Extreme anxiety |
| Mildly apprehensive adults | Nasal obstruction, sinus problem, cold, habitual mouth breathing |
| Medically compromised | Upper respiratory infection |
| Gagging | Serious psychiatric disorder |
| | COPD |
| | First trimester of pregnancy |

**COPD:** carbon dioxide is chronically high and low oxygen drives breathing; oxygen rich gas removes the drive and causes apnea."""),
            ("Advantages and Disadvantages", """(`OMS Reference` [p264])

| Advantages | Disadvantages |
|---|---|
| Rapid onset | Expensive special equipment |
| Pleasant nonirritating odor | Staff exposure without scavenging; higher abortion rate in female dental assistants |
| No hangover | Risky in pregnancy, especially first trimester |
| Fast recovery | |
| Breath to breath titration | |
| Wide safety margin | |
| Cardiorespiratory stability | |
| Spontaneous breathing | |"""),
            ("Reducing Exposure", """(`OMS Reference` [p264])

- Test equipment for leaks
- Vent waste gas outside
- Scavenging nasal hoods
- Air sweep (portable fan)
- Little conversation, no mouth breathing
- Infrared analyzer monitoring 2 to 3 times a year; reasonable level about **50 ppm**"""),
        ],
        [("Inhalational versus intravenous sedation", ["Feature", "Inhalational", "Intravenous"],
          [["Venipuncture", "No", "Yes"], ["Titration", "Breath to breath", "By increments"], ["Recovery", "Fast", "May be delayed"]])],
        "a nasal mask on a reclined patient with oxygen and nitrous supply, reservoir bag and scavenging line.",
        [
            ("Who popularized relative analgesia?", "Langa"),
            ("Year?", "1966"),
            ("Nitrous oxide range?", "0 to 70%"),
            ("Safety feature of equipment?", "Prevents 100% nitrous oxide"),
            ("Better name?", "Inhalational sedation"),
            ("Main pain control?", "Local anesthesia"),
            ("Nose related contraindication?", "Nasal obstruction"),
            ("Lung disease contraindication?", "COPD"),
            ("Trimester to avoid?", "First"),
            ("Occupational risk in female assistants?", "Abortion"),
            ("Acceptable ambient level?", "About 50 ppm"),
            ("Monitoring device?", "Infrared nitrous oxide analyzer"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "ga_ch15_n2o_technique",
        "Technique of Nitrous Oxide Oxygen Sedation",
        "9 min read",
        [
            "Begin and end with 100% oxygen (OMS Reference, p264).",
            "Start oxygen 5 L per minute with a fitting nasal mask (p265).",
            "Start nitrous oxide at 10% and raise slowly to sensory changes, then reduce slightly (p265).",
            "35 to 40% or less usually gives euphoria and tranquillity with local anesthesia (p265).",
            "100% oxygen for at least 3 to 5 minutes at the end (p265).",
        ],
        "Tingling of fingers or lips and tinnitus mark that you are just past the right concentration.",
        (
            ["Describe the technique of administration of nitrous oxide oxygen sedation."],
            ["Titration of nitrous oxide.", "Precautions before nitrous oxide sedation."],
            ["Starting concentration?", "Why remove contact lenses?", "Restriction after sedation?"],
        ),
        [
            ("Preparation", """(`OMS Reference` [p264])

- Follow fasting guidelines; void if necessary.
- Remove **contact lenses** (leak at the nose bridge dries the eyes) and artificial dentures.
- Review baseline vital signs; keep verbal contact; monitor vitals, pulse oximeter and ECG."""),
            ("Titration", """(`OMS Reference` [p265])

1. Recline the patient comfortably.
2. Start **oxygen 5 L/min**, fit the nasal mask (correct size), remind the patient to nose breathe.
3. Check flow: the reservoir bag stays partly inflated and moves with breathing.
4. Give **10% nitrous oxide** for a few breaths, raise slowly until tingling of fingers, toes, lips or tongue and tinnitus.
5. Reduce slightly, then inject local anesthetic.
6. **35 to 40% (or less)** usually gives the needed euphoria and tranquillity."""),
            ("Completion", """(`OMS Reference` [p265])

- Stop nitrous oxide; give **100% oxygen for at least 3 to 5 minutes** against diffusion hypoxia.
- Never let a sedated patient leave unescorted.
- No driving or machinery for **24 hours**."""),
        ],
        [("Flow and concentration", ["Step", "Setting"],
          [["Start", "Oxygen 5 L/min"], ["First nitrous", "10%"], ["Working", "35 to 40% or less"], ["End", "100% oxygen 3 to 5 min"]])],
        "a time line of concentration: oxygen, stepwise nitrous oxide, plateau, then oxygen flush.",
        [
            ("First and last gas?", "100% oxygen"),
            ("Oxygen flow to start?", "5 L per minute"),
            ("Mask type?", "Nasal mask"),
            ("Starting nitrous level?", "10%"),
            ("Sign of enough gas?", "Tingling and tinnitus"),
            ("Action at that point?", "Reduce slightly"),
            ("Usual working level?", "35 to 40% or less"),
            ("When is LA injected?", "After titration"),
            ("Oxygen at end?", "3 to 5 minutes"),
            ("Why?", "Prevent diffusion hypoxia"),
            ("Driving restriction?", "24 hours"),
            ("Why remove contact lenses?", "Gas leak dries the eyes"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "ga_ch15_special_situations",
        "Sedation in Cardiac Disease, Asthma, Epilepsy and Liver Disease",
        "11 min read",
        [
            "Cardiac patients do well with inhalational sedation and its oxygen rich mixture (OMS Reference, p265).",
            "Asthma: halothane or sevoflurane, propofol or ketamine; avoid isoflurane and thiopentone (p265).",
            "Epilepsy: midazolam with thiopentone or propofol; nitrous oxide is safe if hypoxia is avoided (p265).",
            "Liver disease: nitrous oxide is safe, avoid halothane, titrate IV drugs (p265).",
        ],
        "Ketamine bronchodilates and propofol blunts airway reflexes: both suit the reactive airway.",
        (
            ["How would you modify sedation for a medically compromised patient?"],
            ["Sedation in asthma.", "Sedation in epilepsy."],
            ["Which agent is avoided in asthma?", "Why is diazepam avoided in office epileptics?", "Safe gas in liver disease?"],
        ),
        [
            ("Cardiovascular Disease", """(`OMS Reference` [p265])

Angina, congestive failure, severe dysrhythmia, infarction, hypertension: **inhalational sedation** succeeds because nitrous oxide is analgesic, amnesic and sedative, lowers myocardial work and comes with extra oxygen. IV drugs may be used slowly, diluted and titrated."""),
            ("Asthma", """(`OMS Reference` [p265])

| Agent | Verdict |
|---|---|
| Halothane, sevoflurane | Recommended: pleasant and bronchodilator |
| Isoflurane | Avoid: irritant |
| Propofol | Suitable: obtunds airway reflexes |
| Ketamine | Ideal: bronchodilator |
| Thiopentone | Usually avoided: irritability and bronchospasm |

Stress can trigger an attack, particularly with manipulation in light planes."""),
            ("Epilepsy", """(`OMS Reference` [p265])

- **Midazolam** with thiopentone or propofol (antiepileptogenic).
- Diazepam and lorazepam also control seizures but are avoided in office cases (delayed recovery, respiratory depression).
- **Nitrous oxide** is not epileptogenic, provided hypoxia is avoided."""),
            ("Hepatic Dysfunction", """(`OMS Reference` [p265])

- Nitrous oxide is not biotransformed: no added risk.
- **Avoid halothane**.
- Titrate IV drugs, mostly metabolized by the liver."""),
        ],
        [("Choice by disease", ["Disease", "Prefer", "Avoid"],
          [["Cardiac", "Nitrous oxide sedation", "Rapid IV boluses"], ["Asthma", "Sevoflurane, propofol, ketamine", "Isoflurane, thiopentone"], ["Liver", "Nitrous oxide", "Halothane"]])],
        "a four box grid: heart, lungs, brain and liver with preferred and avoided agents.",
        [
            ("Best sedation in angina?", "Inhalational nitrous oxide"),
            ("Benefit to myocardium?", "Less workload and more oxygen"),
            ("How are IV drugs given in cardiac patients?", "Slowly, diluted, titrated"),
            ("Volatile agent to avoid in asthma?", "Isoflurane"),
            ("Induction agents for asthma?", "Propofol and ketamine"),
            ("Why avoid thiopentone?", "Bronchospasm"),
            ("Ketamine's airway action?", "Bronchodilation"),
            ("Benzodiazepine for epileptics?", "Midazolam"),
            ("Why avoid diazepam in office?", "Delayed recovery, respiratory depression"),
            ("Is nitrous oxide epileptogenic?", "No"),
            ("Condition with nitrous in epilepsy?", "Avoid hypoxia"),
            ("Agent to avoid in liver disease?", "Halothane"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "ga_ch15_oversedation_discharge",
        "Oversedation and Discharge Scores (Aldrete and PADSS)",
        "10 min read",
        [
            "Oversedation shows as deep sedation or agitation, obstruction, sluggish or incoherent behaviour (OMS Reference, p265-p266).",
            "Modified Aldrete: activity, respiration, circulation, consciousness, oxygen saturation (p266).",
            "PADSS: vitals, ambulation, nausea and vomiting, pain, surgical bleeding (p266).",
            "Each item scores 0 to 2; a total of 9 or more allows discharge (p266).",
        ],
        "Score the patient, do not guess: the scores exist so that oversedation is not missed.",
        (
            ["Describe the discharge criteria after sedation."],
            ["Modified Aldrete score.", "Post anesthesia discharge scoring system.", "Signs of oversedation."],
            ["Minimum score for discharge?", "Five items of Aldrete?", "Name two signs of oversedation."],
        ),
        [
            ("Clinical Indicators of Oversedation", """(`OMS Reference` [p265-p266])

- Too deeply sedated or agitated
- Obstructed airway and breathing
- Sluggish response to command
- Uncooperative
- Laughs, cries or feels giddy
- Uncoordinated movements
- Incoherent talk"""),
            ("Modified Aldrete Score (Table 15.1)", """(`OMS Reference` [p266])

| Criterion | 2 | 1 | 0 |
|---|---|---|---|
| Activity (moves voluntarily or on command) | Four extremities | Two | None |
| Respiration | Deep breathes and coughs freely | Dyspnea, shallow or limited | Apneic |
| Circulation (BP against preanesthetic) | Within 20 mm | 20 to 50 mm | 50 mm or more |
| Consciousness | Fully awake | Arousable on calling | Not responding |
| Oxygen saturation | 92% or more on room air | Needs oxygen to stay above 90% | Below 90% even with oxygen |

**A total of 9 or more is required for discharge.** The text spells it "Aldrette"."""),
            ("Post Anesthesia Discharge Scoring System (Table 15.2)", """(`OMS Reference` [p266])

| Criterion | 2 | 1 | 0 |
|---|---|---|---|
| Vitals (pulse and BP) | Within 20% of preoperative | 20 to 40% | More than 40% |
| Ambulation | Steady gait, no dizziness | With assistance | None or dizzy |
| Nausea and vomiting | Minimal | Moderate | Severe |
| Pain | Minimal | Moderate | Severe |
| Surgical bleeding | Minimal | Moderate | Severe |

A score of **9 or more** is acceptable."""),
        ],
        [("Aldrete versus PADSS", ["Feature", "Aldrete", "PADSS"],
          [["Focus", "Recovery of functions", "Fitness to go home"], ["Includes pain and bleeding", "No", "Yes"], ["Pass mark", "9", "9"]])],
        "two five item score cards side by side with the pass mark of 9.",
        [
            ("Two scores named?", "Modified Aldrete and PADSS"),
            ("Maximum of each?", "10"),
            ("Pass mark?", "9 or more"),
            ("Aldrete items?", "Activity, respiration, circulation, consciousness, saturation"),
            ("Score for moving two limbs?", "1"),
            ("Score for apnea?", "0"),
            ("Saturation for full score?", "92% or more on room air"),
            ("BP within 20 mm scores?", "2"),
            ("PADSS items?", "Vitals, ambulation, nausea, pain, bleeding"),
            ("Vitals within 20 to 40%?", "1"),
            ("Is pain in Aldrete?", "No"),
            ("One emotional sign of oversedation?", "Laughing or crying"),
        ],
    ),
]
