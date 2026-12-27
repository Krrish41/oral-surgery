# -*- coding: utf-8 -*-
"""Chapter 14: Pharmacology of Anesthetic Drugs, part B (OMS Reference, PDF pages 254-257)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS_B = [
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "ga_ch14_halothane",
        "Halothane, Halothane Hepatitis and Malignant Hyperthermia",
        "13 min read",
        [
            "Halothane: 2-bromo-2-chloro-1,1,1-trifluoroethane, first synthesized 1951 (OMS Reference, p254).",
            "MAC 0.75%; induction 2 to 4%, maintenance 0.5 to 1.5% (p254).",
            "Sensitizes the myocardium to catecholamines: arrhythmias (p255).",
            "Halothane hepatitis after repeated exposure; avoid repeating within 3 months (p255).",
            "Malignant hyperthermia: rapid temperature rise, high oxygen use and CO2 output (p255).",
        ],
        "Keep adrenaline no stronger than 1 in 100,000 and avoid hypoxia and hypercapnia under halothane.",
        (
            ["Describe halothane with its advantages, disadvantages and complications."],
            ["Halothane hepatitis.", "Malignant hyperthermia.", "Halothane and adrenaline."],
            ["Stabilizer of halothane?", "Why amber bottles?", "Drug that reverses halothane bradycardia?"],
        ),
        [
            ("Properties", """(`OMS Reference` [p254])

- **Halothane (Fluothane)**, the prototype; synthesized 1951.
- Volatile, stable, **nonflammable**, colorless, pleasant, nonirritant.
- Goldman vaporizer, or an agent specific vaporizer such as Fluotec.
- Most potent inhalational agent; MAC **0.75%**; boiling point 50 deg C.
- Decomposed by light: amber 250 mL bottles with **thymol 0.01%**.
- Induction **2 to 4%**, maintenance **0.5 to 1.5%**; given with oxygen or oxygen and nitrous oxide.
- Blood gas coefficient 2.5 (printed "low", induction relatively rapid).
- 60 to 80% eliminated unchanged; 20% retained 24 hours and metabolized; 20% metabolized in liver by oxidation.
- **Indication:** induction and maintenance."""),
            ("Advantages", """(`OMS Reference` [p255])

- Potent, smooth rapid induction and recovery
- Not flammable or explosive; sweet, nonirritant
- Not hepatotoxic in children, so suited to inhalation induction in them
- Little salivary and bronchial secretion
- Pharyngeal and laryngeal reflexes, bronchodilatation (as printed)
- Adequate (moderate) muscle relaxation, less relaxant needed
- No renal toxicity
- Low incidence of nausea and vomiting
- Controlled hypotension
- Inhibits intestinal and uterine contraction"""),
            ("Disadvantages", """(`OMS Reference` [p255])

- Progressive respiratory depression; tachypnea with low tidal volume and alveolar ventilation
- Weak analgesic: given with N2O or opioids
- Lower mucociliary function: sputum retention
- Bronchodilatation; hypoxia, acidosis or apnea in deep planes
- Hypotension and bradycardia (atropine reverses); myocardial relaxation
- Dilates skin and muscle vessels
- **Sensitizes the myocardium to catecholamines**, serious with adrenaline and hypercapnia; strong depressant and vagomimetic. Avoid hypoxemia, hypercapnia and adrenaline above 1 in 100,000
- Reduces gut motility
- Postoperative nausea and vomiting are **uncommon**, as the advantage above says (the page also prints "severe")
- Shivering raises oxygen need and causes hypoxemia"""),
            ("Halothane Hepatitis", """(`OMS Reference` [p255])

Possibility of hepatitis: 1 in 10,000.

| Type | Features |
|---|---|
| Type 1 | Mild; deranged liver tests; metabolite from reductive (anaerobic) biotransformation |
| Type 2 | Uncommon, fulminant: severe jaundice, fever, hepatic necrosis |

- Repeated use over a short period implicated; mortality **30 to 70%**.
- Ask about unexplained jaundice or fever after earlier halothane.
- Avoid repeat exposure **within 3 months**."""),
            ("Malignant Hyperthermia", """(`OMS Reference` [p255])

A dreaded complication with:

1. rapid rise in body temperature
2. massive increase in oxygen consumption
3. increased carbon dioxide production

**Extra (not from the source):** the specific treatment is dantrolene."""),
        ],
        [("Type 1 versus type 2 hepatotoxicity", ["Feature", "Type 1", "Type 2"],
          [["Severity", "Mild", "Fulminant"], ["Frequency", "Commoner", "Uncommon"], ["Signs", "Deranged tests", "Jaundice, fever, necrosis"]])],
        "the halothane formula with arrows to heart (arrhythmia), liver (hepatitis) and muscle (hyperthermia).",
        [
            ("Year synthesized?", "1951"),
            ("MAC?", "0.75%"),
            ("Induction concentration?", "2 to 4%"),
            ("Maintenance?", "0.5 to 1.5%"),
            ("Stabilizer?", "Thymol 0.01%"),
            ("Bottle?", "Amber, 250 mL"),
            ("Analgesic strength?", "Weak"),
            ("Heart rate effect?", "Bradycardia"),
            ("Dangerous interaction?", "Adrenaline"),
            ("Frequency of hepatitis?", "1 in 10,000"),
            ("Mortality of hepatitis?", "30 to 70%"),
            ("Interval before reuse?", "3 months"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "ga_ch14_isoflurane_sevoflurane",
        "Isoflurane and Sevoflurane",
        "10 min read",
        [
            "Isoflurane is an isomer of enflurane; induction 1.5 to 3%, maintenance 1 to 2% (OMS Reference, p255-p256).",
            "Isoflurane does not sensitize the myocardium; pungent, so used for maintenance (p256).",
            "Sevoflurane is the agent of choice for inhalation induction (p256).",
            "Sevoflurane releases fluoride ions; about 5% is metabolized (p256).",
            "Sevoflurane does not produce carbon monoxide with dry soda lime (p256).",
        ],
        "Sevoflurane for gas induction in a child, isoflurane for quiet cardiovascular maintenance.",
        (
            ["Compare isoflurane and sevoflurane."],
            ["Sevoflurane.", "Isoflurane."],
            ["Which is preferred in neurosurgery?", "Why is isoflurane not used for induction?", "Toxicity concern of sevoflurane?"],
        ),
        [
            ("Isoflurane: Properties and Actions", """(`OMS Reference` [p255-p256])

- Isomer of enflurane (1-chloro-2,2,2-trifluoroethyl difluoromethyl ether); halogenated ether.
- Colorless, pungent, stable, no preservative.
- Induction **1.5 to 3%**, maintenance **1 to 2%**, by special vaporizer.

| System | Effect |
|---|---|
| Respiratory | Dose dependent depression |
| Cardiovascular | Myocardial depressant (in vitro versus clinical), coronary vasodilatation, no catecholamine sensitization |
| Uterus | Relaxation |
| Brain | Cerebral blood flow up, metabolism down |
| Muscle | Dose dependent relaxation |"""),
            ("Isoflurane: Merits and Demerits", """(`OMS Reference` [p256])

| Advantages | Disadvantages |
|---|---|
| Rapid induction and recovery | Pungent, irritant: maintenance only |
| Little hepatic or renal toxicity | Coronary vasodilatation |
| Stable heart: no arrhythmias, less depression | Volatile anesthetic (as listed) |
| Little nausea and vomiting | Needs a special vaporizer |
| Adequate muscle relaxation | Respiratory depression |
| Noncardiotoxic, nonhepatotoxic, non nephrotoxic | |
| Very stable, little metabolism | |
| No pupil dilatation or loss of light reflex in deep planes | |
| No seizures; preferred in neurosurgery | |"""),
            ("Sevoflurane", """(`OMS Reference` [p256])

- New, nonflammable, pleasant, stable; MAC **2%** (Table 14.1 gives 1.8).
- Commonest agent for inhalation induction as it irritates less.
- Metabolized by liver releasing **fluoride ions**, so like enflurane may be nephrotoxic.
- Rapidly eliminated, rapid awakening.
- Respiration: nonirritant, may depress. CVS: as isoflurane, slightly less. CNS: as halothane and isoflurane. Relaxation: as isoflurane.

**Advantages:** fast onset and offset; nonirritating, good for children; tolerated at high concentration, the **agent of choice for inhalational induction**; fastest induction (low blood gas coefficient); sensitizes the heart less than halothane; no carbon monoxide with dry soda lime.

**Disadvantages:** less potent than similar halogenated agents; more postoperative agitation in children than halothane; about 5% metabolized, raising serum fluoride and concern for the kidney."""),
        ],
        [("Isoflurane versus sevoflurane", ["Feature", "Isoflurane", "Sevoflurane"],
          [["Smell", "Pungent", "Pleasant"], ["Induction", "Not used", "Agent of choice"], ["Metabolism", "Little", "About 5%, fluoride"]])],
        "two columns comparing smell, induction use, heart, liver and kidney for isoflurane and sevoflurane.",
        [
            ("Isoflurane is an isomer of?", "Enflurane"),
            ("Isoflurane induction dose?", "1.5 to 3%"),
            ("Isoflurane maintenance?", "1 to 2%"),
            ("Preservative in isoflurane?", "None"),
            ("Effect on uterus?", "Relaxation"),
            ("Why maintenance only?", "Pungent and irritant"),
            ("Neurosurgery agent?", "Isoflurane"),
            ("MAC of sevoflurane in text?", "2%"),
            ("Ion released?", "Fluoride"),
            ("Fraction metabolized?", "About 5%"),
            ("Fastest inhalational induction?", "Sevoflurane"),
            ("Postoperative problem in children?", "Agitation"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "ga_ch14_nitrous_oxide",
        "Nitrous Oxide: Properties, Effects and Uses",
        "12 min read",
        [
            "Laughing gas, the only inorganic anesthetic gas; prepared by Priestley 1772 (OMS Reference, p256).",
            "Made by heating ammonium nitrate to 240 deg C; stored at 51 atm (p256).",
            "Potent analgesic, weak anesthetic; MAC 105% (p257).",
            "Second gas effect speeds halogenated agents; diffusion hypoxia at the end needs oxygen (p257).",
            "Expands closed gas spaces (p257).",
        ],
        "Give 100% oxygen at the end of nitrous oxide anesthesia to prevent diffusion hypoxia.",
        (
            ["Describe nitrous oxide with its properties, uses and hazards."],
            ["Diffusion hypoxia.", "Second gas effect.", "Nitrous oxide in dentistry."],
            ["Who prepared nitrous oxide?", "Why is it contraindicated with closed gas spaces?", "Vitamin affected?"],
        ),
        [
            ("History and Manufacture", """(`OMS Reference` [p256])

- The only **inorganic** gas used for anesthesia: "Laughing Gas".
- **Priestley** prepared it (1772); **Sir Humphry Davy** suggested its anesthetic properties (1799); **Colton** demonstrated it to **Horace Wells** (1844), who had a tooth extracted painlessly.
- Made by heating ammonium nitrate in an iron retort to **240 deg C**: NH4NO3 = 2 H2O + N2O.
- Purified and compressed to **51 atm (750 lb per sq inch)**.
- Impurities **nitric oxide and nitrogen dioxide** are toxic and can cause cardiac arrest.
- Supplied by pipeline or blue cylinders.
- Printed use: 88% of pediatric and about 58% of general dentists. Used alone with oxygen for extraction and obstetrics."""),
            ("Properties and Pharmacology", """(`OMS Reference` [p257])

- Sweet, nonirritating, colorless, tasteless, nonflammable.
- MAC **105%**; low water solubility; not metabolized.
- Potent analgesic, **weak anesthetic** (no adequate muscle relaxation); rapid onset and recovery.
- Does not depress respiration or ventilatory drive; no effect on CVS or cerebral blood flow.
- Eliminated mainly by lungs; small amounts by skin, sweat, urine, intestinal gas.
- Printed "least hepatotoxic, teratogenic, bone marrow depression"; also printed that it is teratogenic and to be **avoided in the first trimester**."""),
            ("Three Special Effects", """(`OMS Reference` [p257])

| Effect | Description |
|---|---|
| Second gas effect | Fast uptake of N2O concentrates co-administered halogenated agents in the alveoli |
| Diffusion hypoxia | Outpouring of insoluble N2O displaces alveolar oxygen; give supplemental oxygen at the end and in early recovery |
| Closed gas spaces | Diffuses in 20 times faster than it can be removed: expands pneumothorax, bowel gas, air embolism, raises pressure in cranium or middle ear |"""),
            ("Purpose, Advantages and Disadvantages", """(`OMS Reference` [p257])

**Purpose of N2O sedation:** reduce fear and anxiety; raise pain threshold; reduce fatigue; conscious patient with intact reflexes who communicates and recovers in a few minutes of oxygen; help special patients; tolerate longer visits; control defiant behaviour; printed also "control pain by replacing local anesthesia" and "replace poor techniques of behavior management".

| Advantages | Disadvantages |
|---|---|
| Noninflammable, nonirritant | Not potent alone |
| Rapid induction and recovery | Hypoxia |
| Very potent analgesic at low concentration | Inhibits methionine synthetase (DNA synthesis) |
| No nausea or vomiting | Inhibits vitamin B12 metabolism |
| Nontoxic to liver, kidney, brain | Chronic exposure toxic to staff and abusers |

> **Chronic exposure:** "Long-term (chronic) exposure to nitrous oxide in sufficient concentrations can produce irreversible, toxic changes, and should be a concern for dental personnel working in environments in which nitrous oxide is administered to patients." """),
        ],
        [("Analgesia versus anesthesia with nitrous oxide", ["Property", "Strength"],
          [["Analgesia", "Potent"], ["Anesthesia", "Weak"], ["Relaxation", "None adequate"]])],
        "alveolus showing nitrous oxide leaving blood at the end of anesthesia and diluting oxygen.",
        [
            ("Nickname?", "Laughing gas"),
            ("Prepared by?", "Priestley"),
            ("Year?", "1772"),
            ("Source compound?", "Ammonium nitrate"),
            ("Heating temperature?", "240 deg C"),
            ("Cylinder pressure?", "51 atm or 750 psi"),
            ("MAC?", "105%"),
            ("Metabolism?", "None"),
            ("Effect on other agents?", "Second gas effect"),
            ("Hazard at end of anesthesia?", "Diffusion hypoxia"),
            ("Vitamin affected?", "B12"),
            ("Enzyme inhibited?", "Methionine synthetase"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "ga_ch14_nitrous_practice",
        "Nitrous Oxide in the Operatory: Safety, Premixed Gas and Zones",
        "9 min read",
        [
            "Fresh air inlets at the ceiling, return vents at floor level, more than 10 air changes an hour (OMS Reference, p257).",
            "Scavenging, daily equipment check, 100% oxygen flush after use (p257).",
            "Entonox or Nitronox: 50:50 premixed gas through a demand valve (p257).",
            "Four zones: moderate analgesia, dissociative analgesia, analgesic anesthesia, light anesthesia (p258).",
            "Dissociative analgesia is 26 to 45% (p258).",
        ],
        "Ask the patient not to mouth breathe or talk: it pollutes the surgery.",
        (
            ["How is nitrous oxide pollution controlled and what are the zones of nitrous oxide anesthesia?"],
            ["Zones of nitrous oxide anesthesia.", "Entonox."],
            ["Required air exchange rate?", "Composition of Entonox?", "Concentration range of light anesthesia?"],
        ),
        [
            ("Controlling Pollution", """(`OMS Reference` [p257])

| Area | Measures |
|---|---|
| Ventilation | Fresh air inlets at ceiling; return vents at floor; correct exhaust location; air exchange above 10 per hour |
| Work practices | Inspect equipment daily; scavenging; no mouth breathing or talking; bag should collapse and expand with breathing; flush with 100% oxygen after use |
| Maintenance | Test for leaks (soap); document results and actions; repairs by authorized dealers |"""),
            ("Premixed Gas", """(`OMS Reference` [p257])

Nitrous oxide and oxygen **50:50**, maximum cylinder pressure **2000 lb per sq inch**: **Entonox or Nitronox**, through a **demand valve** inhaler. Used in dental anesthesia, obstetric analgesia and painful wound dressing."""),
            ("Zones of Nitrous Oxide Anesthesia", """(`OMS Reference` [p258])

| Zone | Concentration | Features |
|---|---|---|
| 1. Moderate analgesia | 6 to 25% | Printed: 25% is more potent than 10 mg morphine |
| 2. Dissociative analgesia | 26 to 45% | At 30% psychological symptoms and poor concentration, worse at 45% |
| 3. Analgesic anesthesia | 46 to 65% | Near complete analgesia; may respond to commands |
| 4. Light anesthesia | 66 to 80% | Complete analgesia and amnesia; cannot communicate |"""),
        ],
        [("Zones at a glance", ["Zone", "Range"],
          [["Moderate analgesia", "6 to 25%"], ["Dissociative", "26 to 45%"], ["Analgesic anesthesia", "46 to 65%"], ["Light anesthesia", "66 to 80%"]])],
        "a bar of nitrous oxide concentration from 6 to 80% split into the four zones.",
        [
            ("Where are fresh air inlets?", "Ceiling"),
            ("Where are return vents?", "Floor level"),
            ("Air exchange rate?", "More than 10 per hour"),
            ("How are leaks tested?", "Soap"),
            ("End of procedure step?", "Flush with 100% oxygen"),
            ("Premixed ratio?", "50:50"),
            ("Apparatus names?", "Entonox, Nitronox"),
            ("Delivery device?", "Demand valve inhaler"),
            ("Zone 1 range?", "6 to 25%"),
            ("Zone 2 range?", "26 to 45%"),
            ("Zone 3 range?", "46 to 65%"),
            ("Zone 4 range?", "66 to 80%"),
        ],
    ),
]
