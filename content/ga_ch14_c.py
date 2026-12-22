# -*- coding: utf-8 -*-
"""Chapter 14: Pharmacology of Anesthetic Drugs, part C (OMS Reference, PDF pages 258-260)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS_C = [
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "ga_ch14_iv_agents",
        "Intravenous Induction Agents: Thiopentone, Ketamine, Propofol, Etomidate",
        "12 min read",
        [
            "IV induction is smooth and rapid with no theatre pollution; infusion gives TIVA (OMS Reference, p258).",
            "Doses: thiopentone 3 to 5, ketamine 1 to 2, propofol 1 to 2.5, etomidate 0.2 to 0.5 mg/kg (p258).",
            "Ketamine raises BP, heart rate and intracranial pressure (p258).",
            "Thiopentone is contraindicated in porphyria; propofol in egg allergy (p258).",
            "Contraindicated when the airway is obstructed or laryngoscopy impossible (p258).",
        ],
        "Never induce intravenously if you may not be able to secure the airway: ankylosis, submucous fibrosis, predicted difficult intubation.",
        (
            ["Compare the intravenous induction agents."],
            ["Propofol.", "Thiopentone sodium.", "Ketamine."],
            ["Dose of propofol?", "Which agent suppresses the adrenal cortex?", "Define TIVA."],
        ),
        [
            ("Principles", """(`OMS Reference` [p258])

- Adults are usually induced intravenously; with premedication also suitable in children.
- **Advantages:** smooth rapid induction, no theatre pollution.
- Maintenance by infusion: **total intravenous anesthesia (TIVA)**.
- **Lower doses** in premedicated, severe anemia, malnutrition, liver and kidney disease, where side effects are exaggerated.
- **Contraindications:** airway obstruction, TMJ ankylosis, submucous fibrosis, predicted difficult intubation (mouth opening inadequate for laryngoscopy)."""),
            ("Class and Dose (Table 14.4)", """(`OMS Reference` [p258])

| Agent | Class | Dose | Contraindications and side effects |
|---|---|---|---|
| Thiopentone | Thiobarbiturate | 3 to 5 mg/kg | Porphyrias, uncorrected hypovolemia |
| Ketamine | Phencyclidine | 1 to 2 mg/kg | Raised intracranial tension, hypertension, heart disease |
| Propofol | Alkyl phenol | 1 to 2.5 mg/kg | Pain on injection; egg allergy |
| Etomidate | Imidazole | 0.2 to 0.5 mg/kg | Pain on injection, adrenocortical suppression |"""),
            ("System Effects (Table 14.4)", """(`OMS Reference` [p258])

Key: up or down with 1, 2 or 3 for degree; NC = no change.

| Effect | Thiopentone | Ketamine | Propofol | Etomidate |
|---|---|---|---|---|
| Heart rate | up 2 | up 2 | NC | NC |
| Mean BP | down 2 | up 2 | down 3 | NC or down 1 |
| Ventilation | down 3 | NC or down 1 | down 3 | down 1 |
| Bronchodilation | down 1 | up 3 | NC or up 1 | NC |
| Cerebral blood flow | down 3 | up 3 | down 3 | down 3 |
| Cerebral O2 requirement | down 3 | up 1 | down 3 | down 3 |
| Intracranial pressure | down 3 | up 3 | down 3 | down 3 |

The printed CNS block has two further rows of arrows with no row labels (down 2 and down 1 for thiopentone); they are not reproduced as named effects."""),
            ("Reflexes, Saliva and Recovery (Table 14.4)", """(`OMS Reference` [p258])

| Feature | Thiopentone | Ketamine | Propofol | Etomidate |
|---|---|---|---|---|
| Laryngeal reflexes | Activated | Preserved in lighter plane | Depression | not stated |
| Salivation | Less | High | Less | not stated |
| Recovery | Slow, somnolence | Emergence delirium, PONV | Rapid and clear | Rapid and clear |"""),
        ],
        [("Haemodynamic choice", ["Agent", "Blood pressure"],
          [["Ketamine", "Raised"], ["Propofol", "Marked fall"], ["Thiopentone", "Fall"], ["Etomidate", "Most stable"]])],
        "four columns, one per agent, with class, dose and main caution.",
        [
            ("Class of thiopentone?", "Thiobarbiturate"),
            ("Class of propofol?", "Alkyl phenol"),
            ("Class of etomidate?", "Imidazole"),
            ("Dose of thiopentone?", "3 to 5 mg/kg"),
            ("Dose of etomidate?", "0.2 to 0.5 mg/kg"),
            ("Contraindication of thiopentone?", "Porphyria"),
            ("Agent raising ICP?", "Ketamine"),
            ("Agent contraindicated in egg allergy?", "Propofol"),
            ("Adrenal suppression?", "Etomidate"),
            ("Slow recovery?", "Thiopentone"),
            ("High salivation?", "Ketamine"),
            ("TIVA means?", "Total intravenous anesthesia"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "ga_ch14_muscle_relaxants",
        "Muscle Relaxants and Reversal",
        "14 min read",
        [
            "Relaxants aid intubation and surgery; they give paralysis only, not anesthesia (OMS Reference, p258).",
            "Harold Griffith first used refined curare in 1942 (p258).",
            "Suxamethonium: depolarizing, 1.5 to 2 mg/kg, 5 to 10 minutes, no reversal agent (p259).",
            "Nondepolarizers are competitive antagonists reversed by anticholinesterases (p259-p260).",
            "Neostigmine 0.05 to 0.07 mg/kg with atropine (p260).",
        ],
        "A paralysed patient may be fully awake: relaxants never replace anesthesia.",
        (
            ["Classify muscle relaxants and describe their mechanism and reversal."],
            ["Suxamethonium.", "Atracurium.", "Reversal of neuromuscular block."],
            ["Which relaxant is safe in liver and kidney disease?", "Why give atropine with neostigmine?", "Factors prolonging nondepolarizers?"],
        ),
        [
            ("Role", """(`OMS Reference` [p258-p259])

- Facilitate tracheal intubation and provide surgical relaxation.
- **Harold Griffith, 1942**, used refined **curare** (South American arrow poison).
- Produce paralysis only: **no unconsciousness, amnesia or analgesia**.
- Block transmission at the neuromuscular junction; mechanical ventilation must be available."""),
            ("Two Classes (Flowchart 14.4)", """(`OMS Reference` [p259])

| Feature | Depolarizing | Nondepolarizing |
|---|---|---|
| Action | Resembles acetylcholine, binds the receptor and depolarizes; not broken down by acetylcholinesterase, so action persists | Competitive antagonist; stops acetylcholine binding, no end plate potential |
| Ending | Metabolized by pseudocholinesterase in blood | Reversed by anticholinesterases |
| Examples | Suxamethonium (Scoline): onset 30 seconds, duration 5 minutes | Atracurium, vecuronium, rocuronium, pancuronium |
| Reversal agent | Not required | Required |

**Nondepolarizer action is prolonged** by acidosis, hypokalemia, hypocarbia, hypothermia, aminoglycoside antibiotics and myasthenia gravis."""),
            ("Doses (Table 14.5)", """(`OMS Reference` [p259])

| Drug | Intubating mg/kg | Maintenance mg/kg | Duration min | Remarks |
|---|---|---|---|---|
| Suxamethonium | 1.5 to 2 | | 5 to 10 | Hyperkalemia, muscle pain, raised ICT, prolonged block |
| Pancuronium | 0.1 to 0.12 | 0.01 | 60 to 120 | Tachycardia, hypertension; avoid in renal failure |
| Vecuronium | 0.1 to 0.12 | 0.01 | 45 to 90 | Bradycardia; avoid in renal and liver disease |
| Atracurium | 0.5 | 0.1 | 30 to 45 | Histamine release; Hofmann elimination; safe in liver and kidney disease |
| Rocuronium | 0.8 to 1.2 | 0.15 | 35 to 75 | Rapid onset, faster intubation |"""),
            ("Reversal", """(`OMS Reference` [p260])

- "The only component of anesthesia that is truly reversible at the conclusion of general anesthesia is the effect of the nondepolarizing muscle relaxant."
- If the last dose is near the end of surgery, allow time before reversal.
- **Neostigmine sulfate 0.05 to 0.07 mg/kg** stops acetylcholine breakdown.
- Muscarinic effects (bradycardia, salivation, bronchospasm) are blocked by **atropine sulfate**.
- Check block with a **peripheral nerve stimulator**."""),
        ],
        [("Depolarizing versus nondepolarizing", ["Feature", "Depolarizing", "Nondepolarizing"],
          [["Receptor action", "Agonist", "Competitive antagonist"], ["Reversal", "Not needed", "Neostigmine with atropine"]])],
        "a neuromuscular junction showing suxamethonium activating and a nondepolarizer blocking the receptor.",
        [
            ("Who introduced curare?", "Harold Griffith"),
            ("Year?", "1942"),
            ("Do relaxants anesthetize?", "No"),
            ("Depolarizing relaxant?", "Suxamethonium"),
            ("Trade name?", "Scoline"),
            ("Enzyme that ends its action?", "Pseudocholinesterase"),
            ("Onset and duration in flowchart?", "30 seconds, 5 minutes"),
            ("Longest acting in the table?", "Pancuronium"),
            ("Hofmann elimination?", "Atracurium"),
            ("Fastest nondepolarizer for intubation?", "Rocuronium"),
            ("Neostigmine dose?", "0.05 to 0.07 mg/kg"),
            ("Device to check block?", "Peripheral nerve stimulator"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "ga_ch14_fluids_recovery",
        "Balanced Anesthesia, Fluids, Sedation Doses, Emergence and Recovery",
        "11 min read",
        [
            "Balanced anesthesia involves monitoring and positioning: supine, lateral, prone, sitting (OMS Reference, p259).",
            "Deficit replacement 4, 2 and 1 mL/kg/h by weight bands (p259).",
            "Table 14.6 gives initial sedation and analgesia doses (p260).",
            "Emergence: agents off, relaxant reversed, breathing, waking, stable (p260).",
            "Postoperative care in PACU or surgical intensive care (p260).",
        ],
        "Remember 4-2-1: the fluid rule for the hours the patient was fasting.",
        (
            ["Describe emergence from anesthesia and postoperative management, including fluid therapy."],
            ["Fluid management during anesthesia.", "Emergence.", "Post anesthesia care unit."],
            ["Maintenance fluid for the first 10 kg?", "Fluid rate for minor procedures?", "Sedation dose of midazolam?"],
        ),
        [
            ("Balanced Anesthesia Heading", """(`OMS Reference` [p259])

Listed under "Balance Anesthesia": **monitoring** and **position** (supine, lateral, prone, sitting), with a reference to Table 14.6."""),
            ("Fluid Management", """(`OMS Reference` [p259])

- Crystalloid versus colloid.
- **NPO (fasting) replacement:** first 10 kg 4 mL/kg/h; second 10 kg 2 mL/kg/h; 1 mL/kg/h thereafter.
- **Intraoperative:** minor procedures 1 to 3 mL/kg/h; major 4 to 6 mL/kg/h; major abdominal printed "7-10 kg/mL".

**Extra (not from the source):** the last unit should read mL/kg/h."""),
            ("Initial Doses for Sedation and Analgesia (Table 14.6)", """(`OMS Reference` [p260])

| Level | Drug | Dose |
|---|---|---|
| Minimal | Nitrous oxide | 50:50 with oxygen |
| Minimal | Midazolam | 0.1 mg/kg IV |
| Minimal | Fentanyl | 1.5 micrograms/kg IV |
| Minimal | Alfentanil | 3 to 8 micrograms/kg IV |
| Minimal | Pentobarbital | 2.5 mg/kg IV |
| Brief moderate or deep | Methohexital | 1 mg/kg IV |
| Brief moderate or deep | Propofol | 1 mg/kg IV |
| Brief moderate or deep | Etomidate | 0.15 mg/kg IV |
| Brief moderate or deep | Ketamine | 1 mg/kg IV |
| Extended moderate or deep | Propofol | 1 mg/kg then 0.5 mg/kg every 3 minutes as needed; half doses in the elderly |
| Extended moderate or deep | Ketamine | 1 mg/kg IV, with or without midazolam 0.05 mg/kg |"""),
            ("Emergence", """(`OMS Reference` [p260])

1. Turn off the inhalational or intravenous agent.
2. Reverse the muscle relaxant.
3. Return to spontaneous ventilation with adequate oxygenation; suction the upper airway.
4. Wait for the patient to wake and obey commands.
5. Keep the patient haemodynamically stable."""),
            ("Postoperative Management", """(`OMS Reference` [p260])

| Unit | Care |
|---|---|
| Post anesthesia care unit (PACU) | Oxygen, pain control, nausea and vomiting, hypertension and hypotension, agitation |
| Surgical intensive care unit (SICU) | Mechanical ventilation, haemodynamic monitoring |"""),
        ],
        [("PACU versus SICU", ["Unit", "Focus"],
          [["PACU", "Oxygen, pain, nausea, BP, agitation"], ["SICU", "Ventilation and haemodynamic monitoring"]])],
        "a flow from agent off to reversal, extubation readiness, waking and transfer to recovery.",
        [
            ("Positions listed?", "Supine, lateral, prone, sitting"),
            ("Fluid for first 10 kg?", "4 mL/kg/h"),
            ("Second 10 kg?", "2 mL/kg/h"),
            ("Above 20 kg?", "1 mL/kg/h"),
            ("Minor procedure rate?", "1 to 3 mL/kg/h"),
            ("Major procedure rate?", "4 to 6 mL/kg/h"),
            ("Minimal sedation midazolam?", "0.1 mg/kg IV"),
            ("Brief sedation etomidate?", "0.15 mg/kg IV"),
            ("Repeat propofol dose?", "0.5 mg/kg every 3 minutes"),
            ("First emergence step?", "Turn off the agent"),
            ("What must the patient do before transfer?", "Wake and follow commands"),
            ("PACU stands for?", "Post anesthesia care unit"),
        ],
    ),
]
