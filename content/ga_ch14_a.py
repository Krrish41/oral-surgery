# -*- coding: utf-8 -*-
"""Chapter 14: Pharmacology of Anesthetic Drugs, part A (OMS Reference, PDF pages 250-254)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS_A = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "ga_ch14_phases_ideal",
        "Phases of General Anesthesia, Classification of Agents and the Ideal Agent",
        "11 min read",
        [
            "Three phases: induction, maintenance, recovery (OMS Reference, p250).",
            "Induction is usually intravenous or inhalational; IV for older children and adults, inhalation for small children (p250).",
            "Flowchart 14.1 divides agents into inhalational (gas, volatile liquids) and intravenous (p250).",
            "IV gives faster onset and avoids the excitatory phase (p251).",
            "An ideal agent serves patient, surgeon and anesthetist (p250-p251).",
        ],
        "Most dental cases are day care, so short acting drugs are preferred.",
        (
            ["Discuss the phases of general anesthesia and the properties of an ideal anesthetic agent."],
            ["Properties of an ideal anesthetic agent.", "Induction of anesthesia.", "Classification of general anesthetic agents."],
            ["Define induction time.", "Define emergence.", "When is inhalational induction preferred?"],
        ),
        [
            ("Phases", """(`OMS Reference` [p250])

| Phase | Description |
|---|---|
| Induction (induction time) | "It is the period of time which begins with the onset of administration of general anesthesia to the development of surgical anesthesia" |
| Maintenance | Sustaining the state of general anesthesia, usually nitrous oxide with halogenated hydrocarbons |
| Recovery | Agents stopped at the end of surgery and consciousness returns (recovery time), known as **emergence** |

**Steps of induction:** preoxygenation, induction, muscle relaxants, mask ventilation, intubation, confirmation of tube position."""),
            ("Routes of Induction", """(`OMS Reference` [p250])

- Usually **intravenous** or **inhalational**; in special circumstances intramuscular, oral or rectal.
- IV: older children and adults. Inhalation: smaller children scared of needles.
- Short acting drugs are commonly used in dental anesthesia (day care)."""),
            ("Classification (Flowchart 14.1)", """(`OMS Reference` [p250])

**Inhalational**

| Group | Agents |
|---|---|
| Gas | Nitrous oxide |
| Volatile liquids | Ether; halogenated: halothane, enflurane, isoflurane, desflurane, sevoflurane, methoxyflurane |

**Intravenous**

| Group | Agents |
|---|---|
| Slower acting: dissociative anesthesia | Ketamine |
| Slower acting: opioid analgesia (neurolept analgesia) | Fentanyl |
| Slower acting: benzodiazepines | Diazepam, lorazepam, midazolam |
| Inducing agents | Thiopentone sodium, methohexitone sodium, propofol, etomidate, droperidol |"""),
            ("Intravenous versus Inhalation Induction (Flowchart 14.2)", """(`OMS Reference` [p251])

| Intravenous | Inhalation |
|---|---|
| Faster onset | Where IV access is difficult |
| Avoids the excitatory phase of anesthesia | Anticipated difficult intubation |
| | Patient preference (children) |"""),
            ("Ideal Anesthetic Agent", """(`OMS Reference` [p250-p251])

**For the patient:** pleasant, nonirritating, no nausea or vomiting; fast induction and recovery without after effects.

**For the surgeon:** adequate analgesia, immobility and muscle relaxation; noninflammable and nonexplosive so cautery can be used.

**For the anesthetist:**

- easy, controllable and versatile to give
- wide margin of safety: no fall in blood pressure; heart, liver and other organs unaffected
- potent, so low concentrations suffice and oxygenation is preserved
- allows rapid change in depth
- cheap, stable, easily stored
- does not react with rubber tubing or soda lime"""),
        ],
        [("Intravenous versus inhalational induction", ["Feature", "Intravenous", "Inhalational"],
          [["Onset", "Fast", "Slower"], ["Used in", "Older children and adults", "Small children, difficult IV access"]])],
        "a time line of induction, maintenance and emergence with the drugs of each phase.",
        [
            ("Three phases?", "Induction, maintenance, recovery"),
            ("End of induction?", "Surgical anesthesia"),
            ("Recovery is also called?", "Emergence"),
            ("Usual maintenance mixture?", "Nitrous oxide with halogenated hydrocarbons"),
            ("Route for a needle scared child?", "Inhalational"),
            ("Only gaseous agent in the flowchart?", "Nitrous oxide"),
            ("Dissociative agent?", "Ketamine"),
            ("Neurolept analgesia drug?", "Fentanyl"),
            ("Ideal agent for the surgeon?", "Analgesia, immobility, relaxation, nonexplosive"),
            ("Why noninflammable?", "So cautery can be used"),
            ("Two materials it must not react with?", "Rubber tubing and soda lime"),
            ("Advantage of IV over inhalation?", "Faster, avoids excitement"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "ga_ch14_inhalation_mac",
        "Inhalational Anesthesia, MAC and Comparison of Volatile Agents",
        "13 min read",
        [
            "Inhalational induction depends on inspired concentration, alveolar ventilation, blood gas partition coefficient and cardiac output (OMS Reference, p251).",
            "Low blood solubility gives faster onset (p251).",
            "MAC: alveolar concentration that abolishes reflex response to skin incision in 50% of patients (p251).",
            "Table 14.1: MAC nitrous oxide 1.04, halothane 0.75, isoflurane 1.17, sevoflurane 1.8 (p252).",
            "Volatile agents leave mainly by the lungs with little metabolism after short exposure (p251).",
        ],
        "A lower MAC means a more potent agent; a lower blood gas coefficient means a faster one.",
        (
            ["Define MAC. Compare the commonly used inhalational anesthetic agents."],
            ["Minimum alveolar concentration.", "Properties of an ideal inhalational agent.", "Blood gas partition coefficient."],
            ["MAC of halothane?", "Which agent has the lowest blood gas coefficient in Table 14.1?", "What carries an inhalational agent?"],
        ),
        [
            ("Inhalational Induction", """(`OMS Reference` [p251])

- Slower than IV; depends on the inspired agent and concentration, **alveolar ventilation**, **blood gas partition coefficient** and **cardiac output**.
- Printed: "If solubility in blood (blood-gas partition coefficient) is less, then anesthetic agent is more potent and onset of anesthesia is faster."
- Smell should be pleasant, not pungent. Mainly used for maintenance.
- Needs a carrier gas (oxygen, or oxygen and air) and a vaporizer.
- The classical stages describe **ether**; with newer agents they are not seen because induction is so fast.

**Extra (not from the source):** low solubility speeds onset; potency is measured by MAC, not solubility."""),
            ("Minimum Alveolar Concentration", """(`OMS Reference` [p251])

> **Minimum alveolar concentration (MAC):** "The MAC of an anesthetic agent is \u201cminimum alveolar concentration\u201d in the alveoli (this in fact reflects the concentration in the brain), which produces lack of reflex response to skin incision in 50% of patients."

**Pathway (Fig. 14.1, Flowchart 14.3):** oxygen bubbled through volatile agent, vapour mixture, anesthetic machine, lungs, diffusion across the alveolar capillary membrane, blood, brain."""),
            ("Table 14.1: Physical Values", """(`OMS Reference` [p252])

| Property | Nitrous oxide | Halothane | Isoflurane | Sevoflurane |
|---|---|---|---|---|
| MAC | 1.04 | 0.75 | 1.17 | 1.8 |
| Blood gas partition coefficient | 0.46 | 2.54 | 1.46 | 0.69 |
| Boiling point (deg C) | -89 | 50.2 | 48.5 | 58.5 |"""),
            ("Table 14.1: System Effects", """(`OMS Reference` [p252])

Key: up or down 1 = increase or decrease; 2 = moderate; 3 = significant; NC = no change.

| Effect | Nitrous oxide | Halothane | Isoflurane | Sevoflurane |
|---|---|---|---|---|
| Blood pressure | NC | down 2 | down 2 | down 1 |
| Heart rate | NC | down 1 | up 1 | NC |
| Cardiac output | NC | down 1 | NC | down 1 |
| Tidal volume | down 1 | down 2 | down 2 | down 1 |
| Respiratory rate | up 1 | up 2 | up 1 | up 1 |
| Cerebral blood flow | up 1 | up 2 | up 1 | up 1 |
| Intracranial pressure | up 1 | up 2 | up 1 | up 1 |
| Cerebral metabolic rate | up 1 | down 1 | down 2 | down 2 |
| Seizures | down 1 | down 1 | down 1 | down 1 |
| Neuromuscular blockade | up 1 | up 2 | up 3 | up 2 |
| Renal blood flow, urine, GFR | down 2 | down 2 | down 2 | down 1 |
| Hepatic blood flow | down 1 | down 2 | down 1 | down 1 |"""),
            ("Table 14.1: Remarks", """(`OMS Reference` [p252])

| Agent | Remarks |
|---|---|
| Nitrous oxide | Nonirritant, analgesia, amnesia, PONV+, reduces MAC |
| Halothane | Pleasant induction, arrhythmias with adrenaline, hepatitis, myocardial depression |
| Isoflurane | Stable CVS, pungent odor, PONV+ |
| Sevoflurane | Rapid smooth induction, quick recovery, day cases, less PONV |"""),
            ("Ideal Inhalational Agent", """(`OMS Reference` [p252])

1. Obtainable as a pure compound
2. Stable to light and alkali (soda lime)
3. Not metabolized; no organ toxicity
4. Nonflammable and nonexplosive with air, oxygen or nitrous oxide
5. Low blood gas partition coefficient
6. Reasonably potent, permitting high oxygen concentration
7. No long term harm at low prolonged exposure (theatre staff)
8. Decreases cerebrovascular resistance, increasing brain perfusion
9. Pleasant smell
10. Minimal cardiovascular effects
11. Analgesic as well as hypnotic
12. Readily reversible
13. Not teratogenic or carcinogenic"""),
        ],
        [("Potency and speed", ["Agent", "MAC", "Blood gas"],
          [["Nitrous oxide", "1.04", "0.46"], ["Halothane", "0.75", "2.54"], ["Isoflurane", "1.17", "1.46"], ["Sevoflurane", "1.8", "0.69"]])],
        "vaporizer to alveoli to blood to brain, with MAC and blood gas coefficient marked.",
        [
            ("Four factors in inhalational induction?", "Concentration, alveolar ventilation, blood gas coefficient, cardiac output"),
            ("Define MAC endpoint.", "No reflex response to skin incision"),
            ("In what percentage?", "50%"),
            ("Alveolar concentration reflects?", "Brain concentration"),
            ("Carrier gases?", "Oxygen or oxygen and air"),
            ("MAC of isoflurane?", "1.17"),
            ("MAC of sevoflurane?", "1.8"),
            ("Blood gas coefficient of halothane?", "2.54"),
            ("Lowest boiling point?", "Nitrous oxide, minus 89"),
            ("Agent raising heart rate?", "Isoflurane"),
            ("Greatest potentiation of neuromuscular block?", "Isoflurane"),
            ("Route of elimination of volatile agents?", "Lungs"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "ga_ch14_stages",
        "Guedel's Stages and Planes of Anesthesia",
        "13 min read",
        [
            "Stages: I analgesia, II excitement, III surgical anesthesia in four planes, IV death (OMS Reference, p253).",
            "Described with ether anesthesia (p253).",
            "Stage II: dilated pupils, divergent eyes, irregular breathing, aspiration risk (p253).",
            "Plane 3 is ideal for intubation and needs positive pressure respiration (p253).",
            "Stage IV: respiratory arrest and medullary paralysis from overdose (p253).",
        ],
        "Stage II is the dangerous stage to pass through: the patient struggles and may aspirate.",
        (
            ["Describe Guedel's stages of anesthesia with their clinical signs."],
            ["Stage of excitement.", "Surgical anesthesia planes."],
            ["Which reflex is lost in plane 2?", "Pupil size in plane 4?", "What is stage IV?"],
        ),
        [
            ("Overview", """(`OMS Reference` [p253])

| Stage | Name | Remarks |
|---|---|---|
| I | Analgesia | Good for venipuncture, labor pains, dental analgesia |
| II | Excitement | Tachycardia, tachypnea, aspiration risk |
| III, plane 1 | Surgical | Risk of aspiration |
| III, plane 2 | Surgical | Aspiration risk and airway obstruction from tongue fall |
| III, plane 3 | Surgical | Ideal to intubate; needs intermittent positive pressure respiration |
| III, plane 4 | Surgical | Respiratory arrest and cardiovascular collapse |
| IV | Death | Respiratory arrest, medullary paralysis from overdose; active CPR |"""),
            ("Eyes and Airway Reflexes (Table 14.2)", """(`OMS Reference` [p253])

N = normal.

| Stage | Eye reflex abolished | Pupil | Eye movement | Airway reflex abolished |
|---|---|---|---|---|
| I | None | N | N | None |
| II | Eyelash, eyelid | Dilated | Divergent | Swallowing |
| III plane 1 | Conjunctival | N | N | Vomiting and pharyngeal |
| III plane 2 | Corneal | N | N | Laryngeal |
| III plane 3 | Pupillary light | Dilated | None | Carinal |
| III plane 4 | All | Fully dilated | None | All |"""),
            ("Respiration, Circulation and Muscle Tone (Table 14.2)", """(`OMS Reference` [p253])

Key: up or down with 1, 2 or 3 for degree.

| Stage | Rate | Intercostal | Diaphragm | Heart rate | BP | Muscle tone |
|---|---|---|---|---|---|---|
| I | N | N | N | up 1 | N | N |
| II | Irregular | up 1 | up 1 | up 2 | up 1 | up 2 |
| III plane 1 | N | N | N | up 1 | N | up 1 |
| III plane 2 | down 1 | down 1 | N | N | down 1 | down 2 |
| III plane 3 | down 2 | down 2 | down 1 | down 1 | down 2 | down 3 |
| III plane 4 | Nil | down 3 | down 3 | up or down | down 3 | down 3 |"""),
            ("Stage Chart (Table 14.3)", """(`OMS Reference` [p254])

- **Respiration:** normal in stage I, irregular (both intercostal and diaphragmatic) in II, intercostal fails progressively through stage III, apnea in IV.
- **Eye movement:** voluntary in I, active in II to plane 1, none from plane 2.
- **Pupil (no premedication):** normal in I, large in II, moderate in plane 1, small in plane 2, enlarging in plane 3, large in plane 4 and IV.
- **Reflexes:** lid lost in II, corneal in planes 1 to 2, pupillary light by planes 3 to 4.
- **Muscle tone:** tense struggle in II, falls through III, flaccid in IV.
- **Response to skin incision:** lost in the surgical stage.
- Table 14.3 calls stage IV "imminent death"."""),
        ],
        [("Stage II versus plane 3", ["Feature", "Stage II", "Plane 3"],
          [["Breathing", "Irregular", "Depressed, needs IPPR"], ["Muscle tone", "Raised", "Markedly reduced"], ["Intubation", "Unsafe", "Ideal"]])],
        "the Guedel chart: four stages down the side and respiration, pupil, eye reflexes and muscle tone across.",
        [
            ("Who described the stages?", "Guedel"),
            ("With which agent?", "Ether"),
            ("Stage I name?", "Analgesia"),
            ("Stage II name?", "Excitement"),
            ("Planes in stage III?", "Four"),
            ("Reflex lost in plane 1?", "Conjunctival"),
            ("Reflex lost in plane 2?", "Corneal"),
            ("Reflex lost in plane 3?", "Pupillary light"),
            ("Airway reflex lost in plane 2?", "Laryngeal"),
            ("Ideal plane for intubation?", "Plane 3"),
            ("Pupils in plane 4?", "Fully dilated"),
            ("Cause of stage IV?", "Overdose, medullary paralysis"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "ga_ch14_ether",
        "Ether (Diethyl Ether)",
        "7 min read",
        [
            "Prepared in 1540 by Valerius Cordus as sweet oil of vitriol (OMS Reference, p253).",
            "Boiling point 35 deg C, blood gas coefficient 15, MAC 3.04 (p253).",
            "Inflammable in air, explosive with oxygen: no cautery (p253).",
            "Stimulates sympathetic system and salivation; atropine is essential (p253).",
            "Wide margin of safety but only of historic importance now (p253).",
        ],
        "Ether raises blood sugar and CSF pressure: two exam favourites.",
        (
            ["Write the properties and actions of ether."],
            ["Ether anesthesia."],
            ["Why can cautery not be used with ether?", "MAC of ether?", "Why give atropine?"],
        ),
        [
            ("Physical Properties", """(`OMS Reference` [p253])

| Property | Value |
|---|---|
| Formula | CH3CH2-O-CH2CH3 |
| First prepared | 1540, Valerius Cordus ("sweet oil of vitriol") |
| Appearance | Colorless volatile liquid |
| Molecular weight | 74 |
| Specific gravity | 0.719 |
| Boiling point | 35 deg C |
| Blood gas partition coefficient | 15 |
| MAC | 3.04 |

Vapour is **inflammable in air and explosive with oxygen**, so cautery cannot be used. Largely unaltered; 85 to 90% leaves by the lungs."""),
            ("Actions", """(`OMS Reference` [p253])

- Stimulates the sympathetic system: heart rate rises, vagus depressed; BP falls in deep planes; an intact sympathetic system is needed to hold BP.
- Respiration first stimulated, then depressed.
- **Salivation** raised, so atropine premedication is essential.
- Vapour irritates the airway: cough and laryngeal spasm.
- Induction: analgesia, then excitement, then anesthesia.
- Raises CSF pressure and **blood sugar** (caution in diabetes).
- Postoperative nausea and vomiting in 50%.
- Given by open ether, face mask or endotracheal tube; wide margin of safety; **no longer used**."""),
        ],
        [("Ether versus halothane", ["Feature", "Ether", "Halothane"],
          [["Flammability", "Explosive with oxygen", "Nonflammable"], ["Airway", "Irritant, secretions", "Nonirritant"], ["MAC", "3.04", "0.75"]])],
        "a box of ether's properties: boiling point, MAC, blood gas coefficient and the flame warning.",
        [
            ("Other name of ether?", "Diethyl ether"),
            ("Old name?", "Sweet oil of vitriol"),
            ("Who prepared it?", "Valerius Cordus"),
            ("Year?", "1540"),
            ("Boiling point?", "35 deg C"),
            ("Blood gas coefficient?", "15"),
            ("MAC?", "3.04"),
            ("Cautery?", "Not allowed"),
            ("Effect on saliva?", "Increased"),
            ("Effect on blood sugar?", "Raised"),
            ("Incidence of PONV?", "50%"),
            ("Current status?", "Historic only"),
        ],
    ),
]
