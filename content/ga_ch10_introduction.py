# -*- coding: utf-8 -*-
"""Chapter 10: Introduction to General Anesthesia and Sedation (OMS Reference, PDF pages 217-219)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "ga_ch10_definitions",
        "General Anesthesia: Definitions, Components and Balanced Anesthesia",
        "9 min read",
        [
            "Greek: an (not) + aisthesis (perception) + logia (study) (OMS Reference, p217).",
            "ASA definition: a drug induced reversible state of unconsciousness in which patients are not arousable even by painful stimulation (p217).",
            "Components: analgesia, amnesia, loss of consciousness and autonomic reflexes, skeletal muscle relaxation (p217).",
            "No single drug achieves all of them without disadvantages, so combinations are used (p217).",
            "Balanced anesthesia: multidrug approach in smaller quantities (p217).",
        ],
        "Local anesthesia controls pain without affecting brain function; general anesthesia produces controlled sleep and unconsciousness.",
        (
            ["Define general anesthesia. Describe its components and the concept of balanced anesthesia."],
            ["Balanced anesthesia.", "Components of general anesthesia."],
            ["ASA definition of general anesthesia?", "Meaning of the Greek roots of anesthesiology?", "Why are drugs combined?"],
        ),
        [
            ("Terminology and Scope", """(`OMS Reference` [p217])

- **Anesthesiology** (Greek): *an* = not, *aisthesis* = perception, *logia* = study.
- **General anesthesia** is a reversible condition in which the patient has no sensation, including pain, from the body parts.
- Local and regional anesthesia control pain for specific parts **without affecting brain function**; general anesthesia puts the patient into a state of controlled sleep and unconsciousness.
- In dentistry it is required in certain cases: to eliminate dental anxiety, relieve pain and immobilize the patient so the dentist can work faster and for longer, reducing multiple visits."""),
            ("Definitions", """(`OMS Reference` [p217])

> **General anesthesia:** "GA as a drug-induced reversible state of unconsciousness, during which patients are not arousable, even by painful physical stimulation. The ability to independently maintain ventilatory function is often impaired. Patients often require assistance in maintaining a patent airway, and positive pressure ventilation may be required, because of depressed spontaneous ventilation or drug-induced depression of neuromuscular function. Cardiovascular function may be impaired (partial or complete loss of protective reflexes)." (American Society of Anesthesiologists, ASA)

> **General anesthesia:** "an artificial state of unresponsiveness, followed by amnesia, maintained by the continuing presence of chemical agents in the brain."

> **General anesthetic agents:** "General anesthetics agents are drugs, which produce reversible loss of all sensations and consciousness. It usually involves a loss of memory and awareness with insensitivity to painful stimuli, during a surgical procedure." """),
            ("Components", """(`OMS Reference` [p217])

The state of general anesthesia usually includes:

1. **Analgesia**
2. **Amnesia**
3. **Loss of consciousness** and **autonomic reflexes**
4. **Skeletal muscle relaxation**

No single anesthetic drug used alone can achieve all of these without some disadvantages, so modern practice uses a **combination of drugs**."""),
            ("Balanced Anesthesia", """(`OMS Reference` [p217])

> **Balanced anesthesia:** "It is a term used to describe the multidrug approach (in smaller quantities) to managing the patient needs."

It includes:

- preoperative medication for **sedation and analgesia**
- **neuromuscular blocking drugs** intraoperatively
- both **intravenous and inhaled** anesthetic drugs

It takes advantage of each drug's beneficial effects, minimizes adverse qualities and gives the anesthesiologist greater control."""),
        ],
        [("Local versus general anesthesia", ["Feature", "Local or regional", "General"],
          [["Brain function", "Not affected", "Controlled sleep and unconsciousness"], ["Extent", "Specific parts", "Whole body"]])],
        "a box of general anesthesia split into analgesia, amnesia, unconsciousness with loss of autonomic reflexes, and muscle relaxation, fed by several drugs.",
        [
            ("What does 'an aisthesis' mean?", "Not perception"),
            ("Who gives the standard definition used here?", "American Society of Anesthesiologists"),
            ("Are patients arousable under GA?", "No, not even by painful stimulation"),
            ("What may happen to ventilation?", "It is often impaired and may need positive pressure ventilation"),
            ("What may happen to cardiovascular function?", "It may be impaired"),
            ("Name the components of GA.", "Analgesia, amnesia, loss of consciousness and autonomic reflexes, muscle relaxation"),
            ("Can one drug give all components?", "Not without disadvantages"),
            ("What is balanced anesthesia?", "Multidrug approach in smaller quantities"),
            ("Which drugs does balanced anesthesia include?", "Premedication, neuromuscular blockers, IV and inhaled agents"),
            ("Advantage of balanced anesthesia?", "Benefits of each drug with fewer adverse effects and better control"),
            ("Does local anesthesia affect brain function?", "No"),
            ("Why is GA used in dentistry?", "Anxiety, pain relief and immobilization in selected cases"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "ga_ch10_history_choice",
        "History of Dental Anesthesia, Choice of Technique and Depth of Sedation",
        "11 min read",
        [
            "Horace Wells is credited with the first general anesthetic for a dental extraction (OMS Reference, p217).",
            "1846: William Morton showed ether for dental extraction in Massachusetts (p218).",
            "1860: Colton repopularized nitrous oxide; 1884: first scientific description of local anesthetics (p218).",
            "GA is for pain control, not for anxiety control, and only when LA with or without sedation is not an option (p218).",
            "CNS depression is a dose related continuum from light sedation to general anesthesia (p218).",
        ],
        "All general anesthetics carry risk: perform every potentially painful treatment under local anesthesia if at all possible.",
        (
            ["Trace the history of anesthesia in dentistry and discuss the choice of pain and anxiety control methods."],
            ["History of general anesthesia.", "Continuum of sedation and general anesthesia."],
            ["Who first showed ether for dental extraction?", "Who pioneered endotracheal anesthesia for maxillofacial surgery?", "When does light general anesthesia begin?"],
        ),
        [
            ("History", """(`OMS Reference` [p217-p218])

Dentistry and anesthesia have a long association, as some early anesthetics were used for extractions.

| Person or year | Contribution |
|---|---|
| Horace Wells | Credited with the first general anesthetic for a dental extraction |
| Stanley Rowbotham and Ivan Magill (Britain) | Endotracheal anesthesia; pioneers for maxillofacial and major oral surgery |
| Mid 1800s | General anesthesia was absent until then |
| 1846, William Morton | Showed ether to facilitate dental extraction in Massachusetts |
| 1860, Colton | Repopularized nitrous oxide for dentistry |
| 1884 | Local anesthetics first scientifically described |
| 1990 | Safe provision of dental GA outside the hospital set up available |

Ether is no longer used, yet is considered the first "ideal" anesthetic agent."""),
            ("Choice of Technique", """(`OMS Reference` [p218])

- Most dental procedures are done in the office under **local anesthesia**, which is inherently safe.
- Complications occurred when dental chair anesthesia was common; new agents and better understanding have reduced morbidity and mortality.
- Techniques for pain and anxiety control: local anesthetics, and combinations of sedative and general anesthetic agents.

**The choice depends on:**

1. nature, severity and duration of the procedure
2. age of the patient
3. physical and psychological status
4. level of fear and anxiety

Dental patients are **ambulatory**, procedures short, depth often less; fear rather than the procedure frequently dictates use."""),
            ("Principle of Use", """(`OMS Reference` [p218])

- GA should **not** be used for anxiety control but for **pain control**, because more specific methods (LA with or without conscious sedation, behaviour management) exist for anxiety.
- All general anesthetics carry some risk.
- GA is strictly limited to patients and situations where LA (with or without sedation) is not an option."""),
            ("Continuum of CNS Depression", """(`OMS Reference` [p218])

| Level (dose rising) | State |
|---|---|
| Light sedation (small dose) | Conscious; altered mood, anxiolysis, drowsiness, sometimes analgesia |
| Deeper sedation | Sleep from which the patient can be aroused |
| Light general anesthesia | Consciousness lost; cannot be aroused |
| Deeper general anesthesia | Produced by further drug administration |

Office based anesthesia allows care that could not be given under ordinary clinical conditions."""),
        ],
        [("Deep sedation versus light general anesthesia", ["Feature", "Deeper sedation", "Light GA"],
          [["Consciousness", "Sleep", "Lost"], ["Arousable", "Yes", "No"]])],
        "a sloping dose line marking light sedation, deeper sedation, light general anesthesia and deeper anesthesia.",
        [
            ("Who is credited with the first dental GA?", "Horace Wells"),
            ("Who demonstrated ether in 1846?", "William Morton"),
            ("Where was the ether demonstration?", "Massachusetts"),
            ("Who repopularized nitrous oxide in 1860?", "Colton"),
            ("When were local anesthetics first described?", "1884"),
            ("Who developed endotracheal anesthesia linked with maxillofacial surgery?", "Rowbotham and Magill"),
            ("First ideal anesthetic agent?", "Ether"),
            ("Is GA an anxiety control method?", "No, it is for pain control"),
            ("When is GA justified?", "When LA with or without sedation is not an option"),
            ("What do small doses of sedatives produce?", "Light sedation"),
            ("What separates deep sedation from GA?", "The patient cannot be aroused in GA"),
            ("What frequently dictates GA or sedation in dental patients?", "Fear and apprehension"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "ga_ch10_dental_chair",
        "Shortfalls of Dental Chair General Anesthesia and Ambulatory Surgery",
        "8 min read",
        [
            "The unprotected airway is shared between anesthetist and surgeon (OMS Reference, p218).",
            "Aspiration of blood or mucus can cause laryngospasm; a good throat pack is essential (p218).",
            "Sitting position increases air embolism and worsens a vasovagal attack through reduced venous return (p218).",
            "Dysrhythmias are common from stimulation of the 5th cranial nerve (p218).",
            "An ambulatory patient fit for discharge must be accompanied by a responsible adult (p219).",
        ],
        "In the sitting patient fainting from cerebral hypoxia or cardiac arrest may go unrecognized.",
        (
            ["Discuss the problems of general anesthesia in a dental chair."],
            ["Shortfalls of dental chair anesthesia.", "Ambulatory anesthesia in dentistry."],
            ["Why is a throat pack essential?", "Which nerve stimulation causes dysrhythmia?", "Who should accompany the discharged patient?"],
        ),
        [
            ("Airway Problems", """(`OMS Reference` [p218])

- The **unprotected airway** is shared between anesthetist and surgeon or dentist.
- Aspiration of blood or mucus can cause **laryngospasm**.
- The airway is contaminated with blood; **good throat packing** is essential.
- **Foreign body obstruction** by needles or dentures, needing removal by bronchoscopy.
- **Anticipated difficult intubation** in maxillofacial surgery."""),
            ("Position and Circulation Problems", """(`OMS Reference` [p218])

- Sitting position: increased chance of **air embolism**.
- Reduced venous return, so a **more severe vasovagal reaction** to pain.
- Fainting from **cerebral hypoxia or cardiac arrest** may be unrecognized.
- Difficulty in starting **cardiopulmonary resuscitation** after cardiac arrest.
- **Dysrhythmias** are common because of stimulation of the **5th cranial nerve**."""),
            ("Other Problems", """(`OMS Reference` [p218])

- The patient is anxious before surgery.
- Atmospheric pollution by **N2O** may be severe.
- Difficulty in giving **postoperative analgesia**."""),
            ("Ambulatory Surgery", """(`OMS Reference` [p219])

- Dental procedures are brief, so most patients can be managed on an **ambulatory** basis.
- Modern drugs permit rapid recovery of consciousness and early discharge.
- When the anesthetist judges the patient ready for discharge, a **responsible adult** must accompany them."""),
        ],
        [("Dental chair problem and consequence", ["Problem", "Consequence"],
          [["Blood or mucus aspirated", "Laryngospasm"], ["Sitting position", "Air embolism, severe vasovagal reaction"],
           ["Trigeminal stimulation", "Dysrhythmia"], ["Lost needle or denture", "Airway obstruction, bronchoscopy"]])],
        "a seated patient with the shared airway, throat pack, pooled venous blood in the legs and the trigeminal nerve labelled with their risks.",
        [
            ("Who shares the airway in dental GA?", "Anesthetist and surgeon"),
            ("What causes laryngospasm here?", "Aspirated blood or mucus"),
            ("What protects a contaminated airway?", "A good throat pack"),
            ("Embolism risk of the sitting position?", "Air embolism"),
            ("Why is a vasovagal attack more severe when sitting?", "Reduced venous return"),
            ("Why may fainting be missed?", "Cerebral hypoxia or cardiac arrest goes unrecognized"),
            ("Cranial nerve causing dysrhythmias?", "Fifth"),
            ("Gas that pollutes the surgery?", "Nitrous oxide"),
            ("Foreign bodies named?", "Needles or dentures"),
            ("How may they need removal?", "Bronchoscopy"),
            ("Why is ambulatory care possible?", "Brief procedures and rapid recovery"),
            ("Discharge condition?", "Accompanied by a responsible adult"),
        ],
    ),
]
