# -*- coding: utf-8 -*-
"""Chapter 12: Preanesthetic Preparation and Premedication, part C (OMS Reference, PDF pages 232-234)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS_C = [
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "ga_ch12_protocols_fasting",
        "Premedication Protocols and ASA Fasting Guidelines",
        "11 min read",
        [
            "Day surgery: atropine or glycopyrrolate 30 minutes before, diazepam 0.25 mg/kg the night before (OMS Reference, p232).",
            "Maxillofacial surgery: add pethidine 50 mg with promethazine 25 mg (p232).",
            "Children: anticholinergic is mandatory, after oral or nasal sedation (p232).",
            "Fasting: clear fluid 2 h, breast milk 4 h, other milk, formula and light meal 6 h, heavy meal 8 h (p232).",
            "All Indian foods count as heavy meals (p232).",
        ],
        "Remember 2-4-6-8: clear fluids, breast milk, light meal or other milk, heavy meal.",
        (
            ["Describe premedication for day care, maxillofacial surgery and children, with fasting guidelines."],
            ["ASA preoperative fasting guidelines.", "Premedication in children."],
            ["Fasting period for breast milk?", "Why is anticholinergic mandatory in children?", "Night-before drug in day surgery?"],
        ),
        [
            ("Outpatient Day Surgery", """(`OMS Reference` [p232])

- All patients: atropine or glycopyrrolate **30 minutes** before, and diazepam **0.25 mg/kg** orally the night before.
- Short procedure under LA: oral diazepam or midazolam 60 to 90 minutes before.
- Longer procedures (drilling): midazolam instead, 0.05 to 0.1 mg/kg IM or 0.03 to 0.05 mg/kg IV, 30 minutes before.
- Already in pain: add pethidine 1.5 mg/kg, or fentanyl "100 mg" (as printed), or pentazocine 0.5 to 0.6 mg/kg; recovery is delayed.

**Extra (not from the source):** the fentanyl figure should be 100 micrograms."""),
            ("Maxillofacial Surgery", """(`OMS Reference` [p232])

- Atropine or glycopyrrolate, plus **pethidine 50 mg and promethazine 25 mg**, 30 minutes before.
- Alternatives to pethidine: pentazocine, buprenorphine (printed 3 to 6 mg/kg; micrograms per kg are meant: extra) or fentanyl.
- Promethazine: dries secretions, sedates, antiemetic, prevents histamine release after opioids."""),
            ("Children", """(`OMS Reference` [p232])

- Vagal activity predominates and air passages are small, so secretions are harmful: **anticholinergic premedication is mandatory**.
- Most fear needles: give syrup trimeprazine or promethazine, or midazolam intranasally or orally (0.6 mg/kg).
- Once sedated, give the anticholinergic IM or IV.
- Ketamine is also popular."""),
            ("Fasting Guidelines (Table 12.4)", """(`OMS Reference` [p232])

The latest ASA guidelines, accepted universally, essentially the same for adults and children.

| Ingested material | Minimum fasting period |
|---|---|
| Clear fluids | 2 hours |
| Breast milk | 4 hours |
| Non-human milk | 6 hours |
| Infant formula feeds | 6 hours |
| Light meal | 6 hours |
| Heavy meal | 8 hours |

- **Clear fluids:** water, fruit juices without pulp, carbonated drinks, clear tea, black coffee, coconut water.
- **Non-clear:** milk (breast, formula), orange juice and the like.
- **Light meal:** toast without butter or cheese, dry biscuit, clear liquids.
- **Heavy meal:** all fried and fatty meals; all Indian foods."""),
        ],
        [("Day surgery versus maxillofacial surgery", ["Feature", "Day surgery", "Maxillofacial"],
          [["Anticholinergic", "Yes", "Yes"], ["Night before", "Diazepam", "Not specified"], ["Opioid", "Only if in pain", "Pethidine with promethazine"]])],
        "a fasting ladder of 2, 4, 6 and 8 hours with the foods on each step.",
        [
            ("Clear fluid fasting?", "2 hours"),
            ("Breast milk?", "4 hours"),
            ("Infant formula?", "6 hours"),
            ("Light meal?", "6 hours"),
            ("Heavy meal?", "8 hours"),
            ("Are Indian foods light meals?", "No, heavy"),
            ("Is coconut water a clear fluid?", "Yes"),
            ("Diazepam night-before dose?", "0.25 mg/kg"),
            ("Maxillofacial combination?", "Pethidine 50 mg and promethazine 25 mg"),
            ("Why anticholinergic in children?", "Vagal predominance and small airways"),
            ("Oral or nasal midazolam dose in children?", "0.6 mg/kg"),
            ("Effect of adding an opioid in day care?", "Delayed recovery"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "ga_ch12_concurrent_drugs",
        "Pre-existing Drug Therapy Before Anesthesia",
        "13 min read",
        [
            "Continue antihypertensives (except MAO inhibitors), angina drugs and anticonvulsants (OMS Reference, p232-p233).",
            "Lithium stops 48 to 72 hours before; MAO inhibitors 2 to 3 weeks before (p233).",
            "Levodopa is omitted 24 hours before and restarted early (p233).",
            "Oral antidiabetics stop on the day; use insulin on a sliding scale (p233).",
            "Long term steroid users need replacement cover (p233).",
        ],
        "Sudden withdrawal of antihypertensives can cause a hypertensive episode: give the morning dose with a sip of water.",
        (
            ["How will you modify pre-existing drug therapy before general anesthesia?"],
            ["Steroid cover.", "Antidiabetic drugs before surgery.", "Psychotropic drugs and anesthesia."],
            ["Which antihypertensive is stopped?", "When is lithium omitted?", "Are antibiotics safe?"],
        ),
        [
            ("Cardiovascular Drugs", """(`OMS Reference` [p232])

- **Antihypertensives:** all except MAO inhibitors continue till the day of surgery; morning dose with a sip of water, resume with orals. If oral route unavailable, give another route or drug in consultation with the physician. Sudden withdrawal can cause a hypertensive episode.
- **Angina drugs:** continue, or ischemia may follow. If no oral route, a glyceryl trinitrate transdermal patch on chest or forehead, lasting almost 24 hours."""),
            ("Psychotropic and Neurological Drugs", """(`OMS Reference` [p232-p233])

| Drug | Problem | Action |
|---|---|---|
| Psychotropics, major tranquilizers, tricyclics | Potentiate anesthetics; anticholinergic effects; with catecholamines, ventricular tachyarrhythmia | Continue till the day of surgery with extreme caution; avoid adrenaline in local infiltration |
| Lithium | Potentiates muscle relaxants | Omit 48 to 72 hours before; change drug with psychiatrist |
| MAO inhibitors | React with opioids; cardiovascular instability | Stop 2 to 3 weeks before; change with psychiatrist |
| Levodopa | Ventricular arrhythmia, orthostatic hypotension | Omit 24 hours before; restart early (Parkinson symptoms, aspiration risk) |
| Anticonvulsants | Withdrawal convulsions | Continue; change to injections if needed |
| Phenobarbitone, Eptoin | Potentiate sedation; enzyme induction speeds anesthetic and relaxant metabolism | Keep in mind |"""),
            ("Alcohol, Antidiabetics, Antituberculous, Antibiotics, Steroids", """(`OMS Reference` [p233])

- **Alcohol:** stop before surgery; withdrawal may occur afterwards, give a good benzodiazepine dose; enzyme induction speeds anesthetic metabolism.
- **Oral antidiabetics:** stop on the day; restart with orals; otherwise crystalline insulin on a sliding scale.
- **Insulin dependent diabetes:** omit the morning dose; IV insulin on a sliding scale, with the physician.
- **Antituberculous therapy:** aminoglycosides potentiate muscle relaxants; may continue, with care.
- **Antibiotics:** all can safely be given.
- **Long term steroids:** replace with hydrocortisone (short acting) or dexamethasone (long acting); IV on the day and immediately after; resume oral doses when fit."""),
            ("Concurrent Drug Therapy (Table 12.5)", """(`OMS Reference` [p233])

| To be continued | To be discontinued | To be modified |
|---|---|---|
| Antiarrhythmics, antiasthmatics, aspirin (antiplatelet), statins | Diuretics, on the morning of surgery | Insulin sliding scale, oral anticoagulants, heparin dose modification |
| Antibiotics, antiepileptics, antihypertensives, antipsychotics | Oral antidiabetic on the morning; aspirin or clopidogrel depending on BT, CT, PTT | Steroid cover: dose and route |
| Beta blockers | | |
| Calcium channel blockers | MAO inhibitor, 1 week prior | ARBs and ACE inhibitors: stop on the day and replace |
| Cardiac drugs, diuretics | | |
| Eye drops (printed "timodal") | Oral contraceptive pills, 1 month cycle | |
| Sedatives, tranquilizers, anxiolytics | | |
| Immunosuppressants | | |

The table and text differ: MAO inhibitor **1 week** (table) against **2 to 3 weeks** (text). Aspirin and diuretics also appear in two columns."""),
        ],
        [("Continue or stop", ["Continue", "Stop or change"],
          [["Antihypertensives, angina drugs, anticonvulsants", "MAO inhibitors, lithium, levodopa, oral antidiabetics"]])],
        "a time line before surgery with MAO inhibitor at weeks, lithium at 48 to 72 hours, levodopa at 24 hours and oral antidiabetic on the day.",
        [
            ("Antihypertensive that is stopped?", "MAO inhibitor"),
            ("How is the morning tablet taken?", "With a sip of water"),
            ("Angina cover without oral route?", "Glyceryl trinitrate patch"),
            ("Lithium potentiates?", "Muscle relaxants"),
            ("Lithium omitted when?", "48 to 72 hours before"),
            ("MAO inhibitor in the text?", "2 to 3 weeks before"),
            ("Levodopa omitted when?", "24 hours before"),
            ("What to avoid with tricyclics?", "Adrenaline in local infiltration"),
            ("Anticonvulsants?", "Continue"),
            ("Oral antidiabetic?", "Stop on the day of surgery"),
            ("Steroid replacement drugs?", "Hydrocortisone or dexamethasone"),
            ("Which antituberculous class matters?", "Aminoglycosides"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "ga_ch12_other_instructions",
        "Hormones, Smoking and Other Preoperative Instructions",
        "8 min read",
        [
            "Stop estrogen pills at least 4 weeks before major elective surgery; continue for minor surgery (OMS Reference, p234).",
            "HRT and progesterone postponement pills need no change (p234).",
            "Ideally stop smoking 4 to 6 weeks before surgery (p234).",
            "Remove dentures, artificial eyes, contact lenses and artificial limbs; keep hearing aids (p234).",
            "Empty the bladder; a responsible adult escorts the patient (p234).",
        ],
        "Lipstick, nail varnish and mehendi hide cyanosis and disturb oxygen saturation readings.",
        (
            ["Write the preoperative instructions given to a patient before general anesthesia."],
            ["Effect of smoking and anesthesia.", "Contraceptive pills before surgery."],
            ["Which aid is kept in place?", "Why remove an artificial limb?", "Benefit of 12 to 24 hours without smoking?"],
        ),
        [
            ("Contraceptives and Hormones", """(`OMS Reference` [p234])

- **Estrogen pills:** additive effect with anesthesia on antithrombin III, can precipitate thrombosis; stop at least **4 weeks** before major elective surgery; no change for minor surgery.
- **HRT:** low hormone content, no change.
- **Progesterone (postponement) pill:** no change."""),
            ("Smoking", """(`OMS Reference` [p234])

| Stopped before surgery | Benefit |
|---|---|
| 4 to 6 weeks (ideal) | Fewer postoperative pulmonary complications |
| 1 to 2 weeks | Better ciliary activity, less sputum |
| 12 to 24 hours | Circulating nicotine and carbon monoxide eliminated |

Nicotine causes tachycardia and peripheral vasoconstriction; high carbon monoxide predisposes to hypoxia."""),
            ("Things to Remove or Keep", """(`OMS Reference` [p234])

| Item | Instruction | Reason |
|---|---|---|
| Removable dentures | Remove before induction | Aspiration or airway obstruction |
| Lipstick, nail varnish, mehendi | Avoid | Hide cyanosis or pallor, disturb oxygen saturation estimation |
| Artificial limbs | Remove | Metal may cause electrical burns |
| Artificial eyes, contact lenses | Remove | Dislodgement may injure the cornea or eye |
| Hearing aids | Keep | Communication |"""),
            ("Bladder and Escort", """(`OMS Reference` [p234])

Ensure the bladder is emptied before surgery. A **responsible adult** accompanies the patient and escorts them home, especially in ambulatory surgery."""),
        ],
        [("Remove or keep", ["Remove", "Keep"],
          [["Dentures, limbs, artificial eyes, contact lenses", "Hearing aids"]])],
        "a patient figure ready for theatre with each removable item labelled and its reason.",
        [
            ("Estrogen pill stop time?", "At least 4 weeks before major elective surgery"),
            ("Protein affected?", "Antithrombin III"),
            ("Is HRT stopped?", "No"),
            ("Ideal smoking cessation?", "4 to 6 weeks before"),
            ("Benefit at 1 to 2 weeks?", "Better cilia and less sputum"),
            ("Two effects of nicotine?", "Tachycardia and vasoconstriction"),
            ("Risk of carbon monoxide?", "Hypoxia"),
            ("Why remove dentures?", "Aspiration and obstruction"),
            ("Why no nail varnish?", "Masks cyanosis and disturbs saturation reading"),
            ("Why remove artificial limbs?", "Electrical burns"),
            ("What is kept in?", "Hearing aid"),
            ("Who takes the patient home?", "A responsible adult"),
        ],
    ),
]
