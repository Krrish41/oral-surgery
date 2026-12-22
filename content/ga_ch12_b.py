# -*- coding: utf-8 -*-
"""Chapter 12: Preanesthetic Preparation and Premedication, part B (OMS Reference, PDF pages 229-231)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS_B = [
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "ga_ch12_other_sedatives",
        "Droperidol, Phenothiazines, Antihistamines and Ketamine",
        "11 min read",
        [
            "Droperidol is mainly an antiemetic; IV or IM 2.5 to 7.5 mg (OMS Reference, p229).",
            "Phenothiazines are sedative, anticholinergic and antiemetic (p229).",
            "Promethazine 10 to 25 mg is especially useful in children (p229).",
            "Ketamine is analgesic, keeps airway reflexes, but raises heart rate, BP and salivation (p229).",
            "Give a vagolytic with ketamine to control secretions (p229).",
        ],
        "Emergence delirium after ketamine is commoner in adults and females, which is why it suits children.",
        (
            ["Describe ketamine as a premedicant with its advantages, disadvantages and doses."],
            ["Ketamine.", "Promethazine.", "Phenothiazines in premedication."],
            ["Lytic cocktail?", "IM dose of ketamine?", "Which antihistamine reduces shivering?"],
        ),
        [
            ("Butyrophenones", """(`OMS Reference` [p229])

**Droperidol**: mainly an antiemetic; also sedates and calms, but may cause dysphoria and restlessness. Dose IV or IM **2.5 to 7.5 mg**."""),
            ("Phenothiazines and Antihistamines", """(`OMS Reference` [p229])

Sedative, anticholinergic and antiemetic; always used with opioid analgesics (promethazine, perphenazine, chlorpromazine).

**Lytic cocktail** (now abandoned): pethidine 50 mg, promethazine 25 mg, chlorpromazine 10 mg.

| Drug | Dose | Points |
|---|---|---|
| Promethazine (Phenergan) | 10 to 25 mg oral; similar IM or IV | Antisialagogue, antihistaminic, antiemetic, sedative; useful in children; powerful tranquilizer |
| Trimeprazine tartrate (Vallergan) | 3 to 4 mg/kg, 2 hours before | Syrup for children; largely replaced by benzodiazepines |
| Diphenhydramine | 50 mg oral, lasts 3 to 6 hours | Blocks histamine receptors; sedative, antiemetic; for known allergies; reduces postoperative shivering |"""),
            ("Ketamine: Actions", """(`OMS Reference` [p229])

- A **phencyclidine derivative**; potent IV induction agent with **analgesia**.
- Rarely depresses respiration at clinical doses; upper airway reflexes intact.
- Stimulates the cardiovascular system: **tachycardia and hypertension**.
- Disadvantages: **increased salivation**, **emergence delirium** (more in adults and females), so discouraged in day care.
- Very popular premedicant in anxious children and for parental separation; combine with a **vagolytic** agent."""),
            ("Ketamine: Dose", """(`OMS Reference` [p230])

| Route | Dose |
|---|---|
| Oral | 8 to 10 mg/kg |
| Intramuscular | 4 to 5 mg/kg |
| Intravenous | 0.5 to 1 mg/kg |
| Rectal | 1 to 1.5 mg/kg |"""),
        ],
        [("Ketamine versus benzodiazepine", ["Feature", "Ketamine", "Benzodiazepine"],
          [["Analgesia", "Yes", "No"], ["Heart rate and BP", "Raised", "Moderate depression possible"], ["Secretions", "Increased", "Not increased"]])],
        "a child figure with the four ketamine dose routes and arrows for raised heart rate and salivation.",
        [
            ("Main use of droperidol?", "Antiemetic"),
            ("Droperidol dose?", "2.5 to 7.5 mg IV or IM"),
            ("Contents of lytic cocktail?", "Pethidine, promethazine, chlorpromazine"),
            ("Trade name of promethazine given?", "Phenergan"),
            ("Trimeprazine dose?", "3 to 4 mg/kg"),
            ("Diphenhydramine oral dose?", "50 mg"),
            ("Ketamine chemical class?", "Phencyclidine derivative"),
            ("Airway reflexes under ketamine?", "Kept intact"),
            ("Cardiovascular effect of ketamine?", "Tachycardia and hypertension"),
            ("Psychic adverse effect?", "Emergence delirium"),
            ("Oral ketamine dose?", "8 to 10 mg/kg"),
            ("Drug combined with ketamine?", "A vagolytic"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "ga_ch12_opioids",
        "Opioid Premedicants",
        "10 min read",
        [
            "Opioids sedate and relieve pain rather than relieve anxiety (OMS Reference, p230).",
            "Common effects: respiratory depression, nausea and vomiting, cardiovascular depression (p230).",
            "Spasm of the sphincter of Oddi can cause upper quadrant pain (p230).",
            "Fentanyl is 50 to 125 times as potent as morphine (p230).",
            "Naloxone (Narcan) is the reversal agent (p230).",
        ],
        "Fast or excess fentanyl can cause chest rigidity, apnea and bradycardia: give it with caution.",
        (
            ["Discuss the use of opioids in premedication."],
            ["Fentanyl.", "Morphine.", "Side effects of opioids."],
            ["Reversal agent for opioids?", "Potency of pethidine?", "Onset of fentanyl?"],
        ),
        [
            ("General Actions", """(`OMS Reference` [p230])

Sedative and analgesic more than anxiolytic; more side effects than benzodiazepines:

- respiratory depression, postoperative nausea and vomiting
- cardiovascular depression
- spasm of the **sphincter of Oddi**, giving upper quadrant pain
- flushing, dizziness, **miosis**"""),
            ("Morphine", """(`OMS Reference` [p230])

- Well absorbed IM; analgesia begins in 15 to 30 minutes, peaks at 45 to 90 minutes, lasts 4 hours.
- Orthostatic hypotension, pruritus, respiratory depression, nausea and vomiting.
- Habit forming and addictive."""),
            ("Fentanyl", """(`OMS Reference` [p230])

- **50 to 125 times** more potent than morphine; high incidence of respiratory depression.
- Dose printed "1 to 2 mgm/kg".
- Onset 30 to 60 seconds; duration 30 to 60 minutes.
- Intranasal, oral and transdermal patches.
- Overdose or rapid injection: respiratory depression, apnea, rigidity, bradycardia; untreated, respiratory arrest, circulatory depression or cardiac arrest.
- **Reversal:** Narcan (naloxone).

**Extra (not from the source):** the usual unit is micrograms per kg (1 to 2 µg/kg)."""),
            ("Pethidine, Pentazocine and Buprenorphine", """(`OMS Reference` [p230])

| Drug | Dose | Potency to morphine | Points |
|---|---|---|---|
| Pethidine | 50 to 100 mg IM or IV; 2 to 4 hours | 1/10 | Raises heart rate, orthostatic hypotension |
| Pentazocine | not stated here | 1/30 | Rarely respiratory depression; raises heart rate and BP |
| Buprenorphine | printed "3 to 6 mg/kg" IM or IV | Highly potent | Respiratory depression very common |

**Extra (not from the source):** buprenorphine doses are in micrograms per kg."""),
        ],
        [("Potency against morphine", ["Drug", "Relative potency"],
          [["Fentanyl", "50 to 125 times"], ["Morphine", "1"], ["Pethidine", "1/10"], ["Pentazocine", "1/30"]])],
        "a potency ladder with fentanyl, morphine, pethidine and pentazocine, and naloxone blocking the receptor.",
        [
            ("Are opioids mainly anxiolytic?", "No, sedative and analgesic"),
            ("Commonest dangerous effect?", "Respiratory depression"),
            ("Biliary effect?", "Spasm of sphincter of Oddi"),
            ("Pupil effect?", "Miosis"),
            ("Morphine peak after IM?", "45 to 90 minutes"),
            ("Duration of morphine analgesia?", "4 hours"),
            ("Fentanyl potency?", "50 to 125 times morphine"),
            ("Fentanyl onset?", "30 to 60 seconds"),
            ("Pethidine dose?", "50 to 100 mg"),
            ("Pethidine potency?", "One tenth of morphine"),
            ("Pentazocine potency?", "One thirtieth of morphine"),
            ("Antagonist?", "Naloxone"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "ga_ch12_anticholinergics",
        "Anticholinergic Premedicants: Atropine, Glycopyrrolate and Scopolamine",
        "11 min read",
        [
            "Actions: vagolytic, antisialagogue, sedation and amnesia (OMS Reference, p230).",
            "Atropine is the most effective at raising heart rate; glycopyrrolate the longer drying agent (p230).",
            "Glycopyrrolate does not cross the blood brain barrier (p230).",
            "Drying takes 20 to 30 minutes, so give 30 minutes before (p230).",
            "Avoid anticholinergic premedication in fever (p231).",
        ],
        "Choose by pulse: a slow pulse favours atropine, a pulse above 100 favours glycopyrrolate.",
        (
            ["Describe anticholinergic drugs used in premedication and compare atropine with glycopyrrolate."],
            ["Atropine.", "Glycopyrrolate.", "Antisialagogues."],
            ["Which anticholinergic does not sedate?", "Side effect relevant in glaucoma?", "Choice in an elderly patient?"],
        ),
        [
            ("Vagolytic Action", """(`OMS Reference` [p230])

- All three block acetylcholine at muscarinic receptors of the **SA node** and raise heart rate.
- **Atropine** is the most effective: prevents intraoperative bradycardia from vagal or carotid sinus stimulation (surgical stimulation, or drugs such as halothane, alfentanil with vecuronium).
- Atropine also prevents vasovagal attacks."""),
            ("Antisialagogue Action", """(`OMS Reference` [p230])

- Dries salivary, gastric, tracheobronchial and sweat secretions.
- **Glycopyrrolate**: more potent, longer drying, less tachycardia; better than atropine in heart disease or arrhythmia.
- **Scopolamine**: better antisialagogue than atropine.
- All need 20 to 30 minutes: give **30 minutes** before."""),
            ("Sedation and Amnesia", """(`OMS Reference` [p230])

| Drug | Crosses blood brain barrier | Effect |
|---|---|---|
| Glycopyrrolate | No | No sedation or amnesia |
| Atropine | Yes | Delirium in the elderly |
| Scopolamine | Yes | Good amnesia and sedation; not freely available yet |

In the elderly prefer glycopyrrolate."""),
            ("Side Effects", """(`OMS Reference` [p230])

- Pupillary dilatation and cycloplegia: harmful in **glaucoma**
- Tachycardia and arrhythmias
- Delirium, confusion, restlessness
- Inspissation of tracheal and bronchial secretions
- Raised body temperature"""),
            ("Dose and Choice", """(`OMS Reference` [p231])

- Atropine: printed "0.12 mg/kg or 10 to 15 µg/kg".
- Glycopyrrolate: 4 to 8 µg/kg.

| Patient | Choice |
|---|---|
| Children | Atropine |
| Elderly | Glycopyrrolate |
| Young adult, low basal pulse | Atropine |
| Young adult, pulse above 100 per minute | Glycopyrrolate |
| Fever | Avoid anticholinergic; dry with promethazine |

**Extra (not from the source):** the mg/kg figure for atropine does not match the µg/kg figure; use 10 to 20 µg/kg."""),
        ],
        [("Atropine versus glycopyrrolate versus scopolamine", ["Feature", "Atropine", "Glycopyrrolate", "Scopolamine"],
          [["Heart rate", "Most raised", "Less raised", "Raised"], ["Drying", "Good", "Strong, long", "Better than atropine"], ["Central effect", "Delirium in elderly", "None", "Sedation, amnesia"]])],
        "the SA node and salivary gland with muscarinic block, and a blood brain barrier that glycopyrrolate does not cross.",
        [
            ("Receptor blocked?", "Muscarinic"),
            ("Most effective for heart rate?", "Atropine"),
            ("Longer drying agent?", "Glycopyrrolate"),
            ("Best amnesic?", "Scopolamine"),
            ("Which does not cross the blood brain barrier?", "Glycopyrrolate"),
            ("Time needed for drying?", "20 to 30 minutes"),
            ("Eye risk?", "Cycloplegia and dilatation, harmful in glaucoma"),
            ("Temperature effect?", "Raised"),
            ("Drug of choice in heart disease?", "Glycopyrrolate"),
            ("Choice in children?", "Atropine"),
            ("Pulse favouring glycopyrrolate?", "Above 100 per minute"),
            ("Glycopyrrolate dose?", "4 to 8 µg/kg"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "ga_ch12_aspiration_antiemetics",
        "Aspiration Prophylaxis and Antiemetics",
        "12 min read",
        [
            "Aspiration prophylaxis is not routine; indicated in obesity, pregnancy, diabetes, alcoholism, steroids, ascites, hiatus hernia, reflux (OMS Reference, p231).",
            "H2 blockers raise gastric pH but not volume or emptying (p231).",
            "Metoclopramide speeds emptying and raises lower esophageal sphincter tone (p231).",
            "A clear antacid raises pH above 2.5; particulate antacids can injure the lung if aspirated (p231).",
            "Antiemetics are advised for major maxillofacial surgery because blood is swallowed (p231).",
        ],
        "The night-before H2 blocker dose matters more than a single dose on the morning of surgery.",
        (
            ["Discuss aspiration prophylaxis before general anesthesia."],
            ["H2 receptor blockers.", "Metoclopramide.", "Antiemetics in oral surgery."],
            ["Indications of aspiration prophylaxis?", "Which antacid is preferred and why?", "Commonest antiemetic?"],
        ),
        [
            ("Indications and Drug Groups", """(`OMS Reference` [p231])

Not needed for all routine surgery. Indicated in: obesity, pregnancy, diabetes, alcoholics, long term steroid therapy, ascites, hiatus hernia, gastroesophageal reflux.

Drug groups: **H2 receptor blockers, gastrokinetic drugs, clear antacids, anticholinergics.**"""),
            ("H2 Receptor Blockers", """(`OMS Reference` [p231])

- Raise gastric pH; no effect on volume or emptying.
- Starting the night before is better than one preoperative dose; parenteral acts faster.
- Cimetidine has interactions and side effects and is largely replaced; ranitidine is equally effective, safer and longer acting.

| Drug | Dose | Points |
|---|---|---|
| Cimetidine | 150 to 300 mg oral or parenteral | 60 to 90 minutes before; repeat 8 hourly |
| Ranitidine | 50 to 100 mg oral or parenteral | Night before and 1 hour before; lasts 9 to 10 hours; prolongs midazolam sedation |
| Famotidine | 40 mg at bedtime and 40 mg on the morning | Oral; onset 1 hour; lasts 10 to 12 hours |"""),
            ("Metoclopramide", """(`OMS Reference` [p231])

- **Dopamine antagonist**: stimulates upper GI motility, raises gastroesophageal sphincter tone, relaxes pylorus and duodenum, lowers gastric volume and aspiration risk.
- May cause extrapyramidal reactions; rapid injection causes abdominal cramps.
- Oral 10 mg, 30 to 60 minutes before; parenteral 5 to 20 mg over 3 to 5 minutes, 15 to 30 minutes before."""),
            ("Antacids", """(`OMS Reference` [p231])

- A single clear antacid 15 to 30 minutes before raises gastric pH above 2.5.
- Particulate (colloid) antacids raise pH better but cause major lung injury if aspirated.
- Commonly used: 30 mL of sodium citrate solution, printed as "0.3 mg".

**Extra (not from the source):** the usual strength is 0.3 molar."""),
            ("Antiemetics", """(`OMS Reference` [p231-p232])

- Given with premedication by some, before emergence or in recovery by others.
- Not regularly needed for routine dental sedation and anesthesia.
- Advisable in **major maxillofacial surgery**: swallowed blood irritates the stomach.
- Drugs: droperidol, metoclopramide, prochlorperazine, ondansetron.
- **Prochlorperazine** is the most commonly used.
- **Ondansetron**: 5-HT (serotonin) receptor blocker; 4 to 8 mg oral or IV, sublingual forms; lasts 4 to 8 hours."""),
        ],
        [("Three ways to reduce aspiration harm", ["Drug", "pH", "Volume"],
          [["H2 blocker", "Raised", "No effect"], ["Metoclopramide", "Not the target", "Reduced"], ["Clear antacid", "Raised at once", "No reduction"]])],
        "a stomach with the lower esophageal sphincter and pylorus, marking where H2 blockers, metoclopramide and antacids act.",
        [
            ("Two indications of prophylaxis?", "Pregnancy and obesity"),
            ("Do H2 blockers reduce gastric volume?", "No"),
            ("Ranitidine timing?", "Night before and 1 hour before"),
            ("Famotidine dose?", "40 mg at bedtime and morning"),
            ("Which H2 blocker has interactions?", "Cimetidine"),
            ("Metoclopramide class?", "Dopamine antagonist"),
            ("Effect on the pylorus?", "Relaxes it"),
            ("Adverse reaction of metoclopramide?", "Extrapyramidal reaction"),
            ("Target gastric pH?", "Above 2.5"),
            ("Danger of particulate antacid?", "Lung injury if aspirated"),
            ("Most used antiemetic?", "Prochlorperazine"),
            ("Ondansetron class?", "5-HT receptor blocker"),
        ],
    ),
]
