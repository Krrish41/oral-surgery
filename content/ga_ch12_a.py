# -*- coding: utf-8 -*-
"""Chapter 12: Preanesthetic Preparation and Premedication, part A (OMS Reference, PDF pages 226-229)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS_A = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "ga_ch12_preparation_consent",
        "Preanesthetic Preparation, Counselling, Skin Test and Consent",
        "11 min read",
        [
            "Basic plan: counselling, premedication, preoperative instructions on fasting and current drugs (OMS Reference, p226).",
            "Good psychological preparation is often as effective as pharmacological preparation (p226).",
            "Box 12.1: local anesthetic toxicity begins with tingling and numbness around the lips and may reach seizures (p226).",
            "Skin test: 1 mm intradermal bleb of 1:100, then 1:10, then 1 mL undiluted subcutaneously (p226).",
            "Positive test: wheal greater than 1 cm with erythema (p227).",
        ],
        "A skin test does not exclude allergy to preservatives or additives: with known allergy use a preservative free preparation.",
        (
            ["Describe the preoperative preparation of a patient for oral surgery, including counselling and consent."],
            ["Skin sensitivity test for local anesthetic.", "Signs and symptoms of local anesthetic toxicity.", "Informed consent."],
            ["Criterion of a positive skin test?", "Who signs for a minor?", "Minimum gap between test and procedure?"],
        ),
        [
            ("Basic Plan", """(`OMS Reference` [p226])

Preoperative preparation is the beginning of the anesthetic process; it improves outcome and satisfaction and reduces adverse events.

1. Patient **counselling** or psychological preparation
2. **Premedication**
3. **Preoperative instructions** for fasting and for current medication or pre-existing drug therapy

Consider the requirements of surgery, the technique (local or general) and the underlying medical condition."""),
            ("Counselling", """(`OMS Reference` [p226])

- Most surgical patients are highly apprehensive.
- Discuss with patient and relatives the anticipated events, **risks and limitations, benefits and alternatives**.
- Answer all questions and give reassurance.
- Under LA, explain the signs of toxicity so the patient can alert the surgeon early."""),
            ("Local Anesthetic Toxicity (Box 12.1)", """(`OMS Reference` [p226])

- Tingling and numbness initially around the lips, slowly spreading to the rest of the body
- Bitter, metallic taste or sensation in the mouth
- Ringing in the ears
- Light headedness
- Tremulousness
- Dysarthria
- Confusion
- Seizures"""),
            ("Hypersensitivity and Skin Test", """(`OMS Reference` [p226-p227])

Reactions may be **allergy, anaphylaxis, toxicity or idiosyncrasy**. Allergy and idiosyncrasy are extremely rare with amides (lignocaine, bupivacaine); additives and preservatives can cause allergy, disastrous in the dental chair. All patients for LA should ideally have a skin test, at a preoperative visit or on the day, with at least **2 to 3 hours** before the procedure.

| Step | What is injected | Route |
|---|---|---|
| 1 | 1:100 dilution of additive free 1% lignocaine (0.5% bupivacaine), 1 mm bleb | Intradermal |
| 2 (20 minutes later, if uneventful) | 1:10 solution, 1 mm bleb | As above |
| 3 (if uneventful) | 1 mL undiluted lignocaine | Subcutaneous |

- **Positive:** wheal greater than **1 cm** with erythema.
- Significant flare to a drug: use an alternative.
- Each response is read after **20 minutes**.
- Does not exclude allergy to preservatives or additives; with known allergy or a positive test use a preservative free preparation."""),
            ("Consent", """(`OMS Reference` [p227])

**Written, informed, valid** consent for both anesthesia and surgery before the procedure. **Special consent** for medical problems, and for tracheostomy if a difficult airway is suspected.

| Patient | Who signs |
|---|---|
| Adult, mentally stable, well oriented, not under drugs or alcohol | Self |
| Mentally subnormal | A parent or guardian |
| Minor | A parent or guardian |
| From an orphanage | Chief of the orphanage |"""),
        ],
        [("Allergy testing limits", ["The test can", "The test cannot"],
          [["Predict susceptibility to the drug", "Exclude allergy to preservatives or additives"]])],
        "a forearm with three graded injections: intradermal 1:100, intradermal 1:10, subcutaneous undiluted, and a positive wheal over 1 cm.",
        [
            ("Three parts of the basic plan?", "Counselling, premedication, preoperative instructions"),
            ("Is psychological preparation useful?", "Often as effective as drugs"),
            ("First sign of LA toxicity?", "Tingling and numbness around the lips"),
            ("Taste change in toxicity?", "Bitter metallic taste"),
            ("Ear symptom?", "Ringing"),
            ("Severe end of toxicity?", "Seizures"),
            ("Dilution of the first test dose?", "1:100 of additive free solution"),
            ("Interval before the next dose?", "20 minutes"),
            ("Final test dose?", "1 mL undiluted subcutaneously"),
            ("Positive result?", "Wheal above 1 cm with erythema"),
            ("Gap before the dental procedure?", "At least 2 to 3 hours"),
            ("Extra consent for difficult airway?", "Tracheostomy"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "ga_ch12_premed_goals",
        "Premedication: Definition, 10 A's and Selection",
        "9 min read",
        [
            "Premedication is preliminary medication given from a couple of hours to a couple of minutes before surgery (OMS Reference, p227).",
            "Table 12.1 lists the objectives as 10 A's (p227).",
            "Selection and dose depend on age, weight, physical status, anesthesia, anxiety and medical conditions (p227).",
            "Timing depends on onset, peak, duration and route (p227).",
        ],
        "Choose the drug for the objective you actually need, then time it by its onset and route.",
        (
            ["Define premedication. Discuss its objectives and the factors deciding drug selection."],
            ["Objectives of premedication.", "Factors in selecting a premedicant."],
            ["Define premedication.", "What type of amnesia is wanted?", "What decides the timing?"],
        ),
        [
            ("Definition", """(`OMS Reference` [p227])

> **Premedication:** "Premedication can be defined as \u201cpreliminary medication\u201d, drugs with specific pharmacological actions, administered preoperatively from a couple of hours to a couple of minutes before the onset of surgery with specific goals to achieve (Table 12.1)."

> **Premedication:** "It is also the term applied to the use of drugs prior to the administration of an anesthetic agent to make anesthesia safer and more agreeable to the patient." """),
            ("Objectives: the 10 A's (Table 12.1)", """(`OMS Reference` [p227])

| No. | A | Objective |
|---|---|---|
| 1 | Anxiolysis | Relief of apprehension or anxiety, sedation |
| 2 | Analgesia | Smooth induction of GA |
| 3 | Amnesia of perioperative events | Anterograde amnesia |
| 4 | Antisialagogue effect | Reduce salivary and bronchial secretions |
| 5 | Antiemetic effect | Prevent nausea and vomiting |
| 6 | Antacid usage | Reduce stomach acidity and volume |
| 7 | Allergies | Prophylaxis |
| 8 | Antiautonomic parasympathetic and sympathetic reflexes care | Vagolytic actions |
| 9 | Anesthetic induction | Smooth facilitation |
| 10 | Antibiotic regime | Prophylactic or specific |"""),
            ("Selection and Timing", """(`OMS Reference` [p227])

**Selection and dose depend on:**

- age
- weight
- physical status and type of anesthesia
- anxiety and fear level
- pre-existing medical conditions

**Timing** depends on initial onset, peak effect, duration of action and route of administration."""),
        ],
        [("Selection versus timing factors", ["Decides the drug and dose", "Decides the timing"],
          [["Age, weight, status, anxiety, disease", "Onset, peak, duration, route"]])],
        "a clock face running from two hours to two minutes before surgery, ringed by the ten A objectives.",
        [
            ("Another meaning of premedication?", "Preliminary medication"),
            ("How long before surgery is it given?", "A couple of hours to a couple of minutes"),
            ("Aim for the patient?", "Safer and more agreeable anesthesia"),
            ("A for apprehension?", "Anxiolysis"),
            ("A for memory?", "Amnesia, anterograde"),
            ("A for secretions?", "Antisialagogue"),
            ("A for stomach acid?", "Antacid"),
            ("A for reflexes?", "Antiautonomic, vagolytic"),
            ("A for infection?", "Antibiotic regime"),
            ("Name two patient factors in selection.", "Age and weight"),
            ("What fixes timing?", "Onset, peak, duration, route"),
            ("Table that lists the 10 A's?", "Table 12.1"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "ga_ch12_routes",
        "Routes of Premedication",
        "8 min read",
        [
            "Enteral: oral, sublingual, rectal; parenteral: intranasal, IM, IV (OMS Reference, p227, Table 12.2).",
            "Oral is the commonest, easiest, safest and cheapest but cannot be titrated (p227).",
            "Sublingual and intranasal avoid first pass metabolism and need concentrated solutions (p227-p228).",
            "Rectal is very useful in young children who spit out oral drugs (p228).",
            "IM is rapid and reliable but painful and needs trained staff (p228).",
        ],
        "In a child who spits out syrup, think rectal or intranasal before reaching for a needle.",
        (
            ["Discuss the routes of administration of premedication with their merits and demerits."],
            ["Oral premedication.", "Intramuscular premedication.", "Intranasal and rectal routes."],
            ["Commonest route?", "Which routes avoid first pass effect?", "Drugs given intranasally?"],
        ),
        [
            ("Classification (Table 12.2)", """(`OMS Reference` [p227])

The printed table has columns headed Enteral and Parenteral with these entries:

| Enteral | Parenteral |
|---|---|
| Oral, sublingual, rectal | Intranasal, intramuscular (IM), intravenous (IV) |"""),
            ("Oral", """(`OMS Reference` [p227])

Commonest route, popular in children: tablets, capsules, syrups, linctuses, gels, lozenges.

| Advantages | Disadvantages |
|---|---|
| Easiest, safest, most economical and convenient | Depends on patient compliance |
| No syringes, needles or trained personnel | Long delay to effect |
| | Erratic and incomplete gut absorption |
| | Cannot titrate drug level |
| | Cannot alter sedation on demand |
| | May be prolonged |"""),
            ("Sublingual, Rectal and Intranasal", """(`OMS Reference` [p227-p228])

| Route | Points | Drugs named |
|---|---|---|
| Sublingual | Vascular mucosa, rapid absorption, avoids first pass effect, concentrated solutions | |
| Rectal | Very valuable to sedate young children; a loaded rectum is cumbersome and absorption erratic | Midazolam, ketamine |
| Intranasal | Rapid absorption from vascular mucosa, avoids first pass, concentrated solutions | Midazolam, ketamine, fentanyl |"""),
            ("Intramuscular", """(`OMS Reference` [p228])

| Advantages | Disadvantages |
|---|---|
| Onset within a few minutes | Prolonged action |
| More reliable absorption than enteral | Needs trained personnel |
| Helpful in anxious children with difficult IV access | All risks of injection |
| Most premedicants can be given | Needle phobia in many children and some adults |"""),
        ],
        [("Oral versus intramuscular", ["Feature", "Oral", "IM"],
          [["Onset", "Slow", "Few minutes"], ["Absorption", "Erratic", "Reliable"], ["Staff", "Not needed", "Trained personnel"]])],
        "a head and body figure with arrows for oral, sublingual, intranasal, rectal, intramuscular and intravenous routes, split into enteral and parenteral.",
        [
            ("Three enteral routes?", "Oral, sublingual, rectal"),
            ("Three parenteral routes as listed?", "Intranasal, intramuscular, intravenous"),
            ("Commonest route?", "Oral"),
            ("Name three oral formulations.", "Syrup, tablet, lozenge"),
            ("Main oral drawback in a child?", "Compliance"),
            ("Can oral drugs be titrated?", "No"),
            ("Why is sublingual rapid?", "Vascular mucosa"),
            ("What do sublingual and nasal routes avoid?", "First pass effect"),
            ("Drugs given rectally?", "Midazolam and ketamine"),
            ("Drugs given intranasally?", "Midazolam, ketamine, fentanyl"),
            ("IM onset?", "Within a few minutes"),
            ("Commonest fear with IM?", "Needle phobia"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "ga_ch12_benzodiazepines",
        "Premedicant Groups, Benzodiazepines, Flumazenil and Barbiturates",
        "13 min read",
        [
            "Benzodiazepines are anxiolytic, sedative and amnestic but not analgesic (OMS Reference, p228).",
            "Midazolam is water soluble, 3 to 5 times as potent as diazepam and causes no phlebitis (p228).",
            "Diazepam is the gold standard; organic solvent makes injection painful (p228-p229).",
            "Flumazenil 0.1 to 0.5 mg reverses benzodiazepines and is short acting (p229).",
            "Barbiturates give no analgesia, may be antianalgesic and are avoided in porphyria (p229).",
        ],
        "Flumazenil wears off before the benzodiazepine does, so the patient can become sedated again.",
        (
            ["Classify premedicant drugs and describe the benzodiazepines in detail."],
            ["Midazolam.", "Diazepam.", "Barbiturates as premedicants."],
            ["Antagonist of benzodiazepines?", "Why does diazepam hurt on injection?", "Barbiturates are contraindicated in which disease?"],
        ),
        [
            ("Premedicant Drugs (Table 12.3)", """(`OMS Reference` [p228])

| Group | Drugs | Side effects |
|---|---|---|
| Benzodiazepine | Diazepam, midazolam, oxazepam, lorazepam | None in clinical doses |
| Opioids | Pethidine, pentazocine, morphine, fentanyl, buprenorphine | Respiratory depression, dependence |
| Barbiturates | Thiopentone, methohexitone | Prolonged action |
| Phenothiazines | Chlorpromazine, promethazine, trimeprazine | Restlessness in presence of pain, residual sedation |
| Butyrophenones | Haloperidol, droperidol | Extrapyramidal effects |
| Anticholinergics | Atropine, glycopyrrolate, scopolamine | Dry mouth, raised body temperature |
| Alpha 2 adrenoceptor agonists | Clonidine, dexmeditomide (as printed) | Hypotension, bradycardia |"""),
            ("Benzodiazepines: General", """(`OMS Reference` [p228])

- Most useful premedicants; also for intraoperative sedation.
- First introduced to treat anxiety; excellent anxiolytic and sedative.
- Rapidly absorbed after oral dose.
- Large doses may give hypnosis and unconsciousness.
- **Anterograde** amnesia in 50% of patients.
- May moderately depress circulation and respiration; may cause agitation or restlessness.
- **Not analgesic**: several drugs are needed for surgical anesthesia."""),
            ("Midazolam", """(`OMS Reference` [p228])

Sedative, anxiolytic, excellent amnestic; **water soluble**, rapidly metabolized; **3 to 5 times** as potent as diazepam. IM onset 5 to 10 minutes, peak 30 to 60 minutes; mental function normal within 4 hours. No phlebitis.

| Route | Dose |
|---|---|
| Intramuscular | 0.07 to 0.15 mg/kg |
| Intravenous | 0.03 to 0.05 mg/kg; 2 to 5 mg in 0.5 mg increments to effect |
| Intranasal | 0.3 to 0.4 mg/kg |
| Oral or sublingual (printed "Oral: Sublingual") | 0.5 to 0.7 mg/kg |
| Rectal | 0.5 to 0.75 mg/kg |"""),
            ("Diazepam", """(`OMS Reference` [p228-p229])

- The **"gold standard"** for comparison; anxiolytic, amnestic, sedative.
- 90% of an oral dose absorbed in 30 to 60 minutes in adults, 15 to 30 minutes in children.
- Hepatic microsomal enzymes form **active metabolites**.
- Dissolved in **organic solvent**: pain on IV and IM injection, unpredictable absorption.
- With opioids: respiratory and cardiovascular depression.
- Long acting, so not ideal for day care; oral dose the **night before** surgery.
- **Dose** (adults and children over 12): oral 0.2 to 0.5 mg/kg; IV 0.04 to 0.1 mg/kg.
- **Contraindications:** elderly or deranged liver function and cirrhosis; chronic renal failure or low serum albumin (both prolong effect); children below 12."""),
            ("Flumazenil", """(`OMS Reference` [p229])

Antagonizes the sedative and amnestic effects of benzodiazepines. Dose **0.1 to 0.5 mg**; short acting, so needs infusion."""),
            ("Barbiturates", """(`OMS Reference` [p229])

- Long used; cheap; oral and parenteral forms.
- **No analgesia**; in pain may worsen it (antianalgesic).
- Cardiorespiratory depression and residual effects.
- **Avoid in porphyria.** Largely replaced by benzodiazepines; unsuitable for day care.
- Secobarbital and pentobarbital: printed dose "50 to 200 g orally" (read as mg).
- Onset 15 to 20 minutes, peak 45 minutes, duration 2 to 4 hours.

**Extra (not from the source):** these doses are in milligrams; the printed gram figure would be lethal."""),
        ],
        [("Midazolam versus diazepam", ["Feature", "Midazolam", "Diazepam"],
          [["Solubility", "Water", "Organic solvent"], ["Injection", "No phlebitis", "Painful"], ["Potency", "3 to 5 times", "Reference"], ["Day care", "Suitable", "Less suitable"]])],
        "a time line comparing midazolam and diazepam, with flumazenil shown blocking the benzodiazepine effect.",
        [
            ("Are benzodiazepines analgesic?", "No"),
            ("Type of amnesia?", "Anterograde"),
            ("Midazolam potency to diazepam?", "3 to 5 times"),
            ("IM onset of midazolam?", "5 to 10 minutes"),
            ("IM midazolam dose?", "0.07 to 0.15 mg/kg"),
            ("Intranasal midazolam dose?", "0.3 to 0.4 mg/kg"),
            ("Gold standard benzodiazepine?", "Diazepam"),
            ("Oral diazepam dose?", "0.2 to 0.5 mg/kg"),
            ("Why is IV diazepam painful?", "Organic solvent"),
            ("Flumazenil dose?", "0.1 to 0.5 mg"),
            ("Disease barring barbiturates?", "Porphyria"),
            ("Effect of barbiturates in pain?", "Antianalgesic"),
        ],
    ),
]
