# -*- coding: utf-8 -*-
"""Chapter 16: Short Anesthesia in a Dental Chair (OMS Reference, PDF pages 267-272)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "ga_ch16_indications",
        "Dental Anesthesia: Risk and Indications for GA in the Dental Chair",
        "10 min read",
        [
            "Local anesthesia is safer than GA; GA only for very strong indications (OMS Reference, p267).",
            "Estimated mortality: dental anesthesia 1 in 260,000 against 1 in 10,000 for GA (p267).",
            "The dental surgeon must never be operator and anesthetist at once (p267).",
            "Indications: young children, uncooperative or very apprehensive patients, acute infection, LA allergy, failed LA or sedation (p267-p268).",
            "Ludwig's angina and floor of mouth edema are exceptions (p267).",
        ],
        "Most claimed local anesthetic allergies are vasovagal faints or adrenaline effects: question carefully.",
        (
            ["Give the indications for general anesthesia in the dental chair."],
            ["Indications of dental chair anesthesia.", "Allergy to local anesthetics."],
            ["Mortality rate of dental anesthesia?", "Why does LA fail in infected tissue?", "Preservative causing allergy?"],
        ),
        [
            ("Scope and Safety", """(`OMS Reference` [p267])

- "Dental anesthesia" covers LA, sedation or GA for extractions, minor oral surgery or conservative work in surgeries, clinics or outpatient departments; extensive maxillofacial surgery is done on inpatients.
- LA is safer: encourage it. Fearful patients may respond to sympathy, behaviour management, hypnosis or simple sedation.
- Mortality: **1 : 260,000** (dental) against extrapolated **1 : 10,000** (GA), because it is short and patients are usually fit.
- Concern: deaths have mostly been in young fit patients having trivial procedures, often with nonspecialist anesthetists and poorly equipped surgeries (especially monitoring).
- Prevention: less need for GA (education, preventive dentistry) and trained anesthesiologists, proper equipment and skilled assistance.
- "The dental surgeon should never act as both operator and anesthetist at the same time."

**Role of the anesthesiologist:** protect from pain and stress and preserve homeostasis."""),
            ("Indications", """(`OMS Reference` [p267-p268])

1. **Young children**, especially multiple extractions in different quadrants, or extensive conservative work with extractions in one sitting.
2. **Uncooperative patients:** mentally subnormal or physically infirm, for example spastics.
3. **Very apprehensive** patients.
4. **Acute infection**, except with edema of the floor of the mouth or **Ludwig's angina**, and where sepsis has not caused trismus. Low tissue pH stops LA working and injection may spread infection; severe infection is treated as an inpatient.
5. **Allergy to local anesthetics:** true allergy is very rare; preservative **methylparaben** can cause it. Often the history is a vasovagal faint or adrenaline flushing and palpitation.
6. **Failure of local anesthesia.**
7. **Failure of sedation.**"""),
        ],
        [("Dental anesthesia versus general anesthesia overall", ["Feature", "Dental anesthesia", "GA overall"],
          [["Estimated mortality", "1 in 260,000", "1 in 10,000"], ["Duration", "Very short", "Longer"]])],
        "a decision ladder: local anesthesia, then behaviour management and sedation, then GA with its indications.",
        [
            ("Safer than GA for dental work?", "Local anesthetic blocks"),
            ("Mortality of dental anesthesia?", "1 in 260,000"),
            ("Extrapolated GA mortality?", "1 in 10,000"),
            ("Why lower?", "Short duration and fit patients"),
            ("Can the dentist give the GA while operating?", "No"),
            ("Commonest child indication?", "Multiple extractions in different quadrants"),
            ("Example of uncontrollable patient?", "Spastic"),
            ("Infective exception to GA in chair?", "Ludwig's angina"),
            ("Why LA fails in infection?", "Low tissue pH"),
            ("Preservative named?", "Methylparaben"),
            ("Mimics of allergy?", "Vasovagal faint, adrenaline effects"),
            ("Two failures that justify GA?", "Failed LA and failed sedation"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "ga_ch16_daystay",
        "Monitoring, Equipment, Day Stay Selection and Preparation",
        "12 min read",
        [
            "Monitor SpO2, ECG, noninvasive BP, and capnography if intubated; defibrillator always available (OMS Reference, p268).",
            "Keep two working laryngoscopes, full tube range and emergency drugs ready (p268).",
            "Day stay: ASA I or II, surgery under 1 hour, low complication risk, responsible escort (p268).",
            "Fasting: at least 6 hours even for light meals; clear sips up to 2 hours (p268).",
            "Sedative premedication is usually avoided, except in children and uncooperative patients (p269).",
        ],
        "Never switch off monitor alarms.",
        (
            ["Describe the selection and preparation of a patient for day stay dental anesthesia."],
            ["Criteria for day stay surgery.", "Minimum monitoring in dental anesthesia.", "Premedication of children."],
            ["How long may day surgery last?", "Dose of chloral hydrate?", "How many laryngoscopes are needed?"],
        ),
        [
            ("Assessment, Monitors and Equipment", """(`OMS Reference` [p268])

- Screen for GA as for any procedure; anesthetist and dentist agree policies.
- **Minimum monitoring:** peripheral oxygen saturation, ECG, noninvasive BP, capnography when intubated; precordial stethoscope helpful; watch lips, mucosa, chest and reservoir bag. Alarms never off.
- **Defibrillator** available wherever GA is given.
- Full range of tracheal tubes and accessories, **two working laryngoscopes**, emergency drugs, needles, syringes and IV set.
- All anesthetists know resuscitation equipment and drugs, can intubate, and check them before induction; gas supply and storage meet regulations."""),
            ("Day Stay Surgery", """(`OMS Reference` [p268])

**Suitable (20 to 40 minutes):** multiple extractions, conservative treatment, impacted third molars, enucleation of a simple cyst.

**Advantages:** quick return home; cost saving.

**Criteria:**

1. fit, free of cardiopulmonary disease, **ASA I or II**
2. surgery not expected to exceed **1 hour**
3. no significant risk of bleeding or vomiting needing admission
4. rapid recovery and proper recovery facilities
5. a responsible adult to take them home and suitable home care

Patients with recognized risk factors are admitted."""),
            ("Preanesthetic Instructions", """(`OMS Reference` [p268-p269])

- Fasting: no light meal within **6 hours**; clear sips up to **2 hours** (especially children).
- Loose clothing at neck and waist; sleeves that roll above the elbow.
- No cosmetics or jewelry.
- Responsible escort throughout and transport home.
- Written informed consent for surgery and anesthesia.
- Empty bladder and bowels.
- Confirm identity, operation and site.
- Waterproof apron round the neck.
- Note crowns, bridges, loose teeth, dentures, soft tissue lesions; remove appliances (airway obstruction)."""),
            ("Premedication", """(`OMS Reference` [p269])

Usually avoided in ambulatory patients; may be used in children and uncooperative patients.

| Drug | Dose and route |
|---|---|
| Chloral hydrate | 50 to 100 mg/kg oral |
| Trimeprazine | 2 mg/kg oral |
| Midazolam | 0.5 to 0.75 mg/kg oral, in juice |
| Midazolam intranasal | 0.2 to 0.3 mg/kg |

Chapter 12 gives trimeprazine 3 to 4 mg/kg and intranasal midazolam 0.3 to 0.4 mg/kg."""),
        ],
        [("Suitable versus unsuitable for day stay", ["Feature", "Suitable", "Unsuitable"],
          [["ASA", "I and II", "Higher grades"], ["Duration", "Under 1 hour", "Longer"], ["Home", "Escort and care", "No escort"]])],
        "a day stay checklist: fitness, duration, complication risk, recovery facility and escort.",
        [
            ("Capnography is mandatory when?", "Intubated"),
            ("Stethoscope used?", "Precordial"),
            ("Laryngoscopes required?", "Two"),
            ("ASA for day stay?", "I and II"),
            ("Maximum expected duration?", "1 hour"),
            ("Typical duration of cases?", "20 to 40 minutes"),
            ("Clear fluids until?", "2 hours before"),
            ("Why loose sleeves?", "IV access"),
            ("Chloral hydrate dose?", "50 to 100 mg/kg"),
            ("Trimeprazine dose here?", "2 mg/kg"),
            ("Oral midazolam dose?", "0.5 to 0.75 mg/kg"),
            ("Intranasal midazolam dose?", "0.2 to 0.3 mg/kg"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "ga_ch16_position_pack",
        "Dental Chair, Patient Position and Mouth Pack",
        "9 min read",
        [
            "The chair must go horizontal or head low at once, with a manual release (OMS Reference, p269).",
            "Bourne (1957) warned of unrecognized fainting in the upright patient (p269).",
            "Supine position risks airway obstruction, soiling and regurgitation (p269).",
            "Semisupine is commonly adopted: head slightly extended, mandible horizontal (p269).",
            "Mouth pack separates operating site from lower airway and keeps a tail outside (p269).",
        ],
        "Watch the reservoir bag while the pack goes in: it shows at once if the airway is pinched.",
        (
            ["Discuss the position of the patient and airway protection during dental chair anesthesia."],
            ["Mouth pack.", "Semisupine position."],
            ["Who advised the supine position?", "Materials used for packing?", "Disadvantages of supine position?"],
        ),
        [
            ("Dental Chair", """(`OMS Reference` [p269])

Must lower to horizontal or head low immediately (manual release for power failure), with an adjustable headrest and easily removable arm rests. An operating table can be used for the supine position."""),
            ("Position", """(`OMS Reference` [p269])

- Traditionally seated upright, until **Bourne (1957)** showed the danger of unrecognized fainting at induction (hypotension, bradycardia, arrest causing brain damage or death) and advised **supine**.
- **Supine risks:** tongue and soft palate obstruct the airway; blood soiling and regurgitation; lower expiratory reserve volume.
- Printed: cardiovascular changes are not affected by posture; tachycardia and hypotension occur in both.
- Usual compromise: **semisupine**, head slightly extended, mandible horizontal and parallel to the floor with mouth open."""),
            ("Mouth Pack", """(`OMS Reference` [p269])

- **Purpose:** a diaphragm between the operating site and lower airway.
- **Materials:** Gamjee cotton wool in a Stockinette sleeve, ribbon gauze (8 cm x 120 cm) or synthetic sponge.
- Must not push the tongue back; stops debris reaching pharynx or larynx; stops mouth breathing.
- A tail always protrudes; change if soaked; remove at the end."""),
        ],
        [("Upright versus supine", ["Risk", "Upright", "Supine"],
          [["Unnoticed faint", "Yes", "Less"], ["Airway obstruction", "Less", "More"], ["Regurgitation", "Less", "More"]])],
        "a semisupine patient with the head slightly extended and a pack with its tail outside the mouth.",
        [
            ("Chair requirement in emergency?", "Horizontal or head low at once"),
            ("Why manual release?", "Power failure"),
            ("Who drew attention to fainting?", "Bourne"),
            ("Year?", "1957"),
            ("Recommended by Bourne?", "Supine position"),
            ("Common current position?", "Semisupine"),
            ("Mandible orientation?", "Horizontal, parallel to floor"),
            ("Lung volume reduced supine?", "Expiratory reserve volume"),
            ("Purpose of the pack?", "Partition from lower airway"),
            ("Ribbon gauze size?", "8 cm by 120 cm"),
            ("Why a tail?", "Alerts staff to its presence"),
            ("What to watch during placement?", "Reservoir bag"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "ga_ch16_induction_maintenance",
        "Induction, Maintenance and the Laryngeal Mask in Dental Anesthesia",
        "12 min read",
        [
            "Most patients are 3 to 8 years old; the airway is shared (OMS Reference, p269).",
            "Sevoflurane has largely replaced halothane: up to 8%, maintenance about 2% (p270).",
            "IV induction: propofol 2 to 3 mg/kg preferred; thiopentone 3 to 5 mg/kg (p270).",
            "Maintenance: at least 30% oxygen, nitrous oxide and a volatile agent by nasal mask (p270).",
            "LMA gives fewer hypoxic episodes but limits access and displaces easily (p270).",
        ],
        "Hold the mandible forward and up throughout: that is the airway.",
        (
            ["Describe induction and maintenance of anesthesia for a child undergoing extractions in the dental chair."],
            ["Inhalational induction with sevoflurane.", "Laryngeal mask in dental anesthesia."],
            ["Dose of propofol for induction?", "Why is ketamine avoided?", "What is EMLA?"],
        ),
        [
            ("Induction", """(`OMS Reference` [p269-p270])

- The biggest challenge is the **shared airway**. Most patients are 3 to 8 years; adults mainly for an abscessed tooth or mental handicap.
- Inhalation or IV: inhalation for younger children (hard access); older children and adults accept a needle; older children may choose.
- Inhalation: hold the nasal mask near the face, then seal round nose and lips.
- **Sevoflurane** (with a parent present) has largely replaced halothane: 2% increments every 2 to 3 breaths to **8%**, oxygen 6 to 8 L/min with nitrous oxide (60:40), maintenance about **2%** with 2 to 4 L/min. Without sevoflurane, halothane is preferred to irritant isoflurane.
- Pulse oximeter and ECG before sleep; cannula once asleep for all but the briefest anesthetic.
- IV: **propofol 2 to 3 mg/kg** (clear head, antiemetic); thiopentone 3 to 5 mg/kg; ketamine better avoided (slow recovery, dysphoria).
- **EMLA** cream makes cannulation painless but needs one hour."""),
            ("Maintenance", """(`OMS Reference` [p270])

- After mouth prop and pack, longer cases use a nasal mask: **oxygen at least 30%**, nitrous oxide, low volatile concentration.
- Prime duty: clear airway by holding the mandible forward and up.
- Hypoxia (and some hypercarbia) is common in children with a nasal mask.
- Large adenoids, tonsils or soft palate obstruct the nose; mouth breathers are hard to keep deep; a nasopharyngeal airway may be essential."""),
            ("LMA and Monitoring", """(`OMS Reference` [p270])

- **LMA** after inhalational or IV induction gives fewer hypoxic episodes; good for a small flap or unerupted teeth; may limit access; fix carefully as it displaces.
- Use a tracheal tube for certain patients, long surgery or expected persistent bleeding.
- Watch lip and mucosa colour and the reservoir bag; pulse felt on the facial artery under a child's mandible (printed as "carotid pulse"); adults also need ECG, BP and saturation."""),
        ],
        [("Inhalational versus intravenous induction here", ["Feature", "Sevoflurane", "Propofol"],
          [["Age", "Younger children", "Older children and adults"], ["Dose", "Up to 8%", "2 to 3 mg/kg"]])],
        "a child with nasal mask, mouth prop and pack, and the hand supporting the mandible forward.",
        [
            ("Usual age group?", "3 to 8 years"),
            ("Common adult indication?", "Acutely abscessed tooth"),
            ("Agent of choice for gas induction?", "Sevoflurane"),
            ("Maximum inspired sevoflurane?", "8%"),
            ("Maintenance concentration?", "About 2%"),
            ("Second choice volatile?", "Halothane"),
            ("Propofol induction dose here?", "2 to 3 mg/kg"),
            ("Thiopentone dose?", "3 to 5 mg/kg"),
            ("Minimum oxygen in maintenance?", "30%"),
            ("How long for EMLA?", "One hour"),
            ("Advantage of LMA?", "Fewer hypoxic episodes"),
            ("Drawback of LMA?", "Limits surgical access, displaces"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "ga_ch16_endotracheal_recovery",
        "Endotracheal Anesthesia, Recovery, Analgesia and Instructions",
        "11 min read",
        [
            "Intubate the mentally challenged, surgery beyond 15 to 20 minutes, obstructed nose or difficult airway (OMS Reference, p270).",
            "Nasotracheal tube preferred; avoid it with known adenoids (p270).",
            "Avoid suxamethonium in ambulant patients because of muscle pain (p270).",
            "Recover in the lateral position, at least 2 hours before discharge (p271).",
            "Analgesia: paracetamol 10 to 15 mg/kg rectally; avoid opioids (p271).",
        ],
        "Before the child leaves theatre, confirm the throat pack is out.",
        (
            ["Describe recovery and discharge after dental chair anesthesia."],
            ["Recovery and discharge criteria.", "Nasotracheal intubation for dental surgery."],
            ["Position during recovery?", "Why avoid suxamethonium?", "Minimum stay in recovery?"],
        ),
        [
            ("Endotracheal Anesthesia", """(`OMS Reference` [p270-p271])

- **Indications:** mentally challenged, surgery beyond 15 to 20 minutes, nasal obstruction, difficulty keeping the airway.
- Intubate under inhalation anesthesia, or IV induction plus **atracurium or vecuronium**. Avoid **suxamethonium** in ambulant patients (muscle pains).
- **Nasotracheal** tube preferred: access to both sides without moving it, more secure packing. In children it may disrupt adenoids and bleed, so avoid with known adenoids.
- Reverse with **neostigmine and atropine**.
- Opioids raise nausea, vomiting and respiratory depression: titrate.
- Suction the mouth, remove the throat pack, ensure free breathing before transfer."""),
            ("Recovery", """(`OMS Reference` [p271])

- Remove the mouth prop; new packs with long threads stay on bleeding sockets.
- **Lateral position**.
- Saturation can fall after even short procedures: residual depression, inadequate reversal, obstruction or nitrous oxide diffusion.
- Monitor airway and breathing, suction blood; oxygen until the eyes open and packs are expelled."""),
            ("Discharge", """(`OMS Reference` [p271])

At least **2 hours** in recovery, then with a responsible adult when:

1. fully conscious, alert and oriented, no hangover
2. vital signs stable
3. stands and walks unaided
4. no bleeding from the site
5. minimal nausea, vomiting and pain

Use a discharge score (Chapter 15)."""),
            ("Analgesia and Instructions", """(`OMS Reference` [p271])

- Mild oral analgesics such as liquid paracetamol; rectal **paracetamol 10 to 15 mg/kg** before waking; oral liquids after recovery.
- IM NSAIDs are painful; opiates are unnecessarily strong in day care and best avoided.
- Written instructions: no driving or machinery for the rest of the day; no alcohol."""),
        ],
        [("Nasal mask, LMA and tracheal tube", ["Device", "Best for"],
          [["Nasal mask", "Very short extractions"], ["LMA", "Small flaps, unerupted teeth"], ["Tracheal tube", "Long surgery, bleeding, difficult airway"]])],
        "a nasotracheal tube with throat pack, then a child in the lateral recovery position.",
        [
            ("Surgery length needing intubation?", "Beyond 15 to 20 minutes"),
            ("Relaxants used?", "Atracurium or vecuronium"),
            ("Relaxant avoided?", "Suxamethonium"),
            ("Why?", "Postoperative muscle pain"),
            ("Preferred tube route?", "Nasal"),
            ("Contraindication to nasal tube?", "Adenoids"),
            ("Reversal drugs?", "Neostigmine and atropine"),
            ("Recovery position?", "Lateral"),
            ("Minimum recovery stay?", "2 hours"),
            ("Rectal paracetamol dose?", "10 to 15 mg/kg"),
            ("Injections to avoid?", "IM NSAIDs"),
            ("Activity ban?", "No driving for the rest of the day"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "ga_ch16_airway_complications",
        "Airway Complications: Hypoxia, Laryngospasm, Mouth Breathing, Soiling and Apnea",
        "11 min read",
        [
            "Hypoxia can occur even with 30% oxygen unless the airway is perfect (OMS Reference, p271).",
            "Laryngospasm: stop surgery, suction, 100% oxygen, deepen, ventilate; suxamethonium 0.5 mg/kg if persistent (p271).",
            "Mouth breathing dilutes the gases: seal with the pack (p271).",
            "Teeth, crowns and fillings have been inhaled: protect the airway (p271).",
            "Apnea: obstruction, breath holding, deep anesthesia, severe hypoxia, cardiovascular depression (p272).",
        ],
        "Laryngospasm drill: stop, suck, oxygen, deepen, ventilate, then suxamethonium.",
        (
            ["Discuss the airway complications of dental anesthesia and their management."],
            ["Laryngospasm.", "Hypoxia during dental anesthesia."],
            ["Dose of suxamethonium for laryngospasm?", "Causes of apnea?", "How is mouth breathing controlled?"],
        ),
        [
            ("Hypoxia", """(`OMS Reference` [p271])

- Likely even with 30% oxygen unless the airway is perfect; pressure on the lower jaw during extraction needs constant repositioning.
- Obstruction: misplaced pack, tongue fall, large tonsils and adenoids.
- Difficult nasal airway: soft lubricated nasopharyngeal airway.
- Raise FiO2; in resistant cases CPAP printed as "5 mm Hg of H2O" (read as 5 cm H2O)."""),
            ("Laryngospasm", """(`OMS Reference` [p271])

**Causes:** surgical stimulus in light anesthesia; blood or saliva on the vocal cords.

1. Stop surgery; suction the pharynx.
2. 100% oxygen.
3. Deepen (preferably IV propofol) and give positive pressure ventilation.
4. If unresolved, **suxamethonium 0.5 mg/kg**, continue 100% oxygen ventilation.
5. Intubate if it still does not correct."""),
            ("Mouth Breathing and Contamination", """(`OMS Reference` [p271-p272])

- **Mouth breathing** dilutes the gases, the patient lightens and struggles: seal with the pack; a nasopharyngeal airway may help.
- **Contamination of trachea:** complete obstruction is catastrophic; teeth, crowns and filling pieces have been retrieved. Aspiration may be more likely semisupine; regurgitation more likely supine, needing an artificial airway."""),
            ("Apnea", """(`OMS Reference` [p272])

- Respiratory obstruction
- Breath holding in light anesthesia
- Deep anesthesia
- Severe hypoxia
- Grave cardiovascular depression needing resuscitation"""),
        ],
        [("Light versus deep anesthesia problems", ["Depth", "Problem"],
          [["Too light", "Laryngospasm, breath holding, struggling"], ["Too deep", "Apnea, cardiovascular depression"]])],
        "a flow chart for laryngospasm from stopping surgery to intubation.",
        [
            ("Oxygen given that may still be inadequate?", "30%"),
            ("Surgical cause of obstruction?", "Pressure on the lower jaw"),
            ("Device for difficult nasal airway?", "Nasopharyngeal airway"),
            ("First step in laryngospasm?", "Stop surgery and suction"),
            ("Oxygen concentration?", "100%"),
            ("Preferred deepening agent?", "IV propofol"),
            ("Suxamethonium dose?", "0.5 mg/kg"),
            ("Last resort?", "Intubation"),
            ("Effect of mouth breathing?", "Dilutes gases and lightens anesthesia"),
            ("Objects retrieved from airway?", "Teeth, crowns, filling portions"),
            ("Apnea in light anesthesia?", "Breath holding"),
            ("CPAP value intended?", "5 cm of water"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "ga_ch16_circulation_complications",
        "Fainting, Hypotension, Dysrhythmias, Vomiting and Pollution",
        "11 min read",
        [
            "Fainting: parasympathetic bradycardia and vasodilatation; head low or legs raised (OMS Reference, p272).",
            "Unrecognized fainting in the chair can cause brain damage or death (p272).",
            "Halothane gives dysrhythmia in 30%; enflurane and isoflurane about 10% (p272).",
            "LA without adrenaline infiltrated after induction prevents cardiac disturbances (p272).",
            "Ventilation of 12 to 15 air changes per hour with scavenging (p272).",
        ],
        "A dysrhythmia during extraction usually stops when the pull on the tooth stops.",
        (
            ["Describe the cardiovascular complications of dental anesthesia."],
            ["Fainting in the dental chair.", "Cardiac dysrhythmias during dental surgery.", "Postoperative nausea and vomiting."],
            ["Which volatile agent causes most dysrhythmia?", "Causes of hypotension?", "How is fainting treated?"],
        ),
        [
            ("Fainting", """(`OMS Reference` [p272])

- Fear, anxiety or pain: sympathetic overactivity (labile BP, tachycardia) and parasympathetic overactivity (bradycardia, sweating).
- Triggered emotionally through limbic cortex and hypothalamus: reflex vasodilatation, mainly in muscle.
- Bradycardia and low venous return give a fall in cardiac output, severe hypotension and rapid loss of consciousness.
- **Treatment:** head low or legs raised.
- In the chair the patient cannot fall: unrecognized fainting causes brain damage or death; monitor pulse and BP."""),
            ("Hypotension", """(`OMS Reference` [p272])

- Induction in the dental chair (inhalational or IV)
- Pressure on the **carotid sinus** while supporting the jaw
- Vagal reflex from surgery (bradycardia and hypotension)
- Severe hypoxia"""),
            ("Dysrhythmias", """(`OMS Reference` [p272])

- Common: nodal rhythm, unifocal and multifocal ectopics, tachycardia over 120/min during extraction (especially children), parasympathetic responses.
- Causes: preoperative catecholamines, surgery under light anesthesia, obstruction with hypoxia; worse with hypoxia and hypercarbia.
- **Halothane** 30% (sensitizes the heart); enflurane and isoflurane about 10%.
- **Prevention:** infiltrate LA **without adrenaline** after induction; it lowers the depth needed and gives some pain relief.
- Usually transient; settle when pulling on the tooth stops."""),
            ("Nausea, Vomiting and Theatre Pollution", """(`OMS Reference` [p272])

- High after oral procedures: reduce by preparation, propofol, avoiding opioids and anticholinesterases, prophylactic metoclopramide or ondansetron.
- Dental surgeries are heavily contaminated with gases: ventilation **12 to 15 air changes per hour** and scavenging."""),
        ],
        [("Dysrhythmia rate by agent", ["Agent", "Incidence"],
          [["Halothane", "30%"], ["Enflurane and isoflurane", "About 10%"]])],
        "a flow from fear to vagal bradycardia, vasodilatation, fall in output and unconsciousness, with head low treatment.",
        [
            ("Autonomic cause of bradycardia?", "Parasympathetic overactivity"),
            ("Brain areas involved?", "Limbic cortex and hypothalamus"),
            ("Vessels that dilate?", "In muscles"),
            ("Treatment of faint?", "Head low or legs raised"),
            ("Why dangerous in chair?", "May go unrecognized"),
            ("Jaw support hazard?", "Carotid sinus pressure"),
            ("Tachycardia level common?", "Over 120 per minute"),
            ("Halothane dysrhythmia rate?", "30%"),
            ("Isoflurane rate?", "About 10%"),
            ("Infiltration to prevent dysrhythmia?", "LA without adrenaline"),
            ("Two antiemetics?", "Metoclopramide and ondansetron"),
            ("Air changes per hour?", "12 to 15"),
        ],
    ),
]
