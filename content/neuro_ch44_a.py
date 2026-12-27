# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 14, Facial Neuropathology
Chapter 44: Trigeminal Neuralgia and its Management (OMS Reference, PDF pages 943-958), part A

1. Definition, history, etiology and pathogenesis
2. General and clinical characteristics
3. Diagnosis, criteria and diagnostic nerve blocks
4. Medical management
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.neuro_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "neuro_ch44_etiology",
        "Trigeminal Neuralgia: Definition, History, Etiology and Pathogenesis",
        "10 min read",
        [
            "Definition: sudden, usually unilateral, severe, brief, stabbing, lancinating, paroxysmal, recurring pain in one or more branches of the 5th cranial nerve (OMS Reference, p943).",
            "Nicholaus Andre (1756) coined Tic Douloureux; John Fothergill (1773) gave a detailed description, hence Fothergill's disease (p943).",
            "Cause unknown, usually idiopathic; tumours and vascular anomalies compressing the root point to root injury as an initiating factor (p943).",
            "Superior cerebellar artery anomaly or loop at the root entry zone is the most blamed vascular cause (p943-p944).",
            "Devor's ignition hypothesis: injured hyperexcitable sensory neurons discharge together and recruit the whole population (p944).",
        ],
        "Think compression until imaging says otherwise: an artery, vein, tumour or plaque at the root entry zone can copy classic neuralgia exactly.",
        (
            ["Define trigeminal neuralgia and discuss its etiology, pathogenesis, clinical features and management."],
            ["Etiology of trigeminal neuralgia.", "Ignition hypothesis.", "Fothergill's disease."],
            ["Who coined the term Tic Douloureux?", "What are Ratner's jaw bone cavities?", "Which artery is most often blamed?"],
        ),
        [
            ("Definition and History", """(`OMS Reference` [p943])

> **Trigeminal neuralgia (TN):** "Trigeminal neuralgia (TN) is defined as sudden, usually unilateral, severe, brief, stabbing, lancinating, paroxysmal, recurring pain in the distribution of one or more branches of 5th cranial nerve."

- It is a truly agonizing condition: the patient may clutch the hand over the face, with spasmodic contractions of the facial muscles during attacks. This led to the archaic name **Tic Douloureux** (painful jerking).

| Year | Person | Contribution |
|---|---|---|
| 1677 | John Locke | First full description with its treatment |
| 1756 | Nicholaus Andre | Coined the term "Tic Douloureux" |
| 1773 | John Fothergill | Detailed description, since then called **Fothergill's disease** |

Although known for centuries, its pathogenesis remains an enigma, and many therapies are used."""),
            ("General Basis of the Disease", """(`OMS Reference` [p943])

- The cause is **unknown**; it is usually **idiopathic**.
- Benign tumours and vascular anomalies that compress the trigeminal nerve root can produce symptoms clinically indistinguishable from classic TN. This strongly implies that **injury to the nerve root** is an important initiating factor.
- **Vascular factors:** transient ischaemia and autoimmune hypersensitivity responses have been proposed as causes of demyelination of the nerve.
- **Mechanical factors:** aneurysms of the intrapetrous portion of the internal carotid artery may erode the floor of the intracranial fossa and exert a pulsatile irritation on the ventral side of the trigeminal ganglion.
- **Superior cerebellar artery anomaly:** the artery lies in contact with the sensory root; its anomaly is implicated as a cause of demyelination. Surgical elevation of the artery or decompression of the sensory root is highly successful in relieving paroxysmal pain in idiopathic TN."""),
            ("Probable Etiologic Factors", """(`OMS Reference` [p943-p944])

| Factor | What the source states |
|---|---|
| **Dental** | Westrum and Black (1976): differentiation from loss of teeth; degeneration of nerve is not restricted to peripheral parts of the ganglia but proceeds proximally to involve areas of the spinal nucleus. This partly explains affliction of the maxillary and mandibular divisions |
| **Infections** | Granulomatous and non-granulomatous infections involving the 5th cranial nerve |
| **Ratner's jaw bone cavities (1979)** | Cavities in alveolar and jaw bones; patients with neuralgia inducing cavitational osteonecrosis also can be candidates |
| **Multiple sclerosis** | Olfson (1966): sclerotic plaque at the root entry zone; usually an established diagnosis of demyelinating disease |
| **Petrous ridge (basilar) compression** | Lee (1937): compression at the dural foramen or over the petrous tip; advocated removal of the bony rim of petrous bone |
| **Post-traumatic neuralgia** | Traumatic neuromas after trauma or some dental procedures |
| **Intracranial tumours** | Epidermoid tumours, meningiomas of the cerebello-pontine angle and Meckel's cave, arteriovenous malformations, aneurysms, vascular compression; trigeminal neuromas in the middle cranial or posterior fossa |
| **Intracranial vascular abnormalities** | Jannetta: vascular compression is common and surgical decompression often alleviates symptoms. Distortion of the root entry zone at the pons by an arterial loop (usually superior cerebellar artery) or venous compression; displaced vein or artery on the retrogasserian portion; internal carotid aneurysm |
| **Viral** | Postherpetic neuralgia in elderly patients; previous varicella zoster infection may be present; viral lesions of the ganglion |"""),
            ("Ignition Hypothesis (Devor et al.)", """(`OMS Reference` [p944])

Based on the morphologic and physiologic changes following partial nerve injury:

1. A trigeminal injury induces physiologic changes.
2. A population of **hyperexcitable and functionally linked primary sensory neurons** results.
3. The discharge of any individual neuron in this group can quickly spread to activate the **entire population**.
4. This sudden synchronous discharge could underlie the sudden jolt of pain of a TN attack."""),
        ],
        [("Causes by level", ["Level", "Examples"], [["Peripheral", "Dental cause, Ratner cavities, post-traumatic neuroma, infection"], ["Root and ganglion", "Vascular loop, aneurysm, tumour, viral lesion"], ["Central", "Multiple sclerosis plaque at the root entry zone"]])],
        "the trigeminal root entry zone at the pons crossed by a loop of the superior cerebellar artery, with the ganglion in Meckel's cave and V1, V2 and V3.",
        [
            ("Define trigeminal neuralgia.", "Sudden, usually unilateral, severe, brief, stabbing, lancinating, paroxysmal, recurring pain in one or more branches of the 5th cranial nerve"),
            ("What is the archaic name?", "Tic Douloureux (painful jerking)"),
            ("Who gave the first full description?", "John Locke, 1677"),
            ("Who coined Tic Douloureux?", "Nicholaus Andre, 1756"),
            ("Why is it called Fothergill's disease?", "John Fothergill published a detailed description in 1773"),
            ("Is the cause known?", "No, usually idiopathic"),
            ("Which artery is most often implicated?", "Superior cerebellar artery"),
            ("Who proposed multiple sclerosis plaque at the root entry zone?", "Olfson, 1966"),
            ("Who described petrous ridge compression?", "Lee, 1937"),
            ("Who described jaw bone cavities?", "Ratner, 1979"),
            ("Who proposed the dental etiology?", "Westrum and Black, 1976"),
            ("What is the ignition hypothesis?", "Injured, linked, hyperexcitable neurons discharge synchronously"),
            ("Which virus is linked to postherpetic neuralgia?", "Varicella zoster"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "neuro_ch44_clinical",
        "Trigeminal Neuralgia: General and Clinical Characteristics",
        "9 min read",
        [
            "Rare: about 4 in 100,000; 5th or 6th decade; female 58%; right side 60% (OMS Reference, p944).",
            "V3 is involved more often than V2; V1 is very rare, about 5%, and only its sensory division (p944).",
            "No abnormal neurological deficit: corneal reflex, sensation and muscle power are normal (p944).",
            "Pain lasts seconds, rarely crosses the midline, has a refractory period and does not occur during sleep (p944-p945).",
            "Trigger zones: V2 upper lip, ala nasi, cheek, upper gums; V3 lower lip, teeth, gums; V1 supraorbital ridge (p945).",
        ],
        "A patient who cannot shave, wash or brush one side of the face, but has normal sensation, has told you the diagnosis. Do not extract teeth for it.",
        (
            ["Describe the clinical features and diagnosis of trigeminal neuralgia."],
            ["Trigger zones.", "Clinical characteristics of trigeminal neuralgia.", "Frozen or mask like face."],
            ["Which division is most commonly involved?", "Do attacks occur during sleep?", "What is the refractory period?"],
        ),
        [
            ("General Characteristics", """(`OMS Reference` [p944])

| Feature | Value |
|---|---|
| Incidence | Rare; about **4 in 100,000** persons |
| Age | Late middle age or later (**5th or 6th decade**) |
| Sex | Female predisposition (**58%**) |
| Side | Predilection for the **right side (60%)** |
| Division | **V3** more commonly involved than **V2**; very rarely **V1**, about **5%** of cases (only the sensory division is affected) |"""),
            ("Character of the Pain", """(`OMS Reference` [p944])

- Typically arises in persons with **no abnormal neurologic deficit** such as loss of corneal reflexes, anesthesia, paresthesia, muscular atrophy or weakness.
- Sudden, unilateral, intermittent, paroxysmal, sharp, shooting, lancinating, **shock like** pain.
- Elicited by **slight touching of superficial trigger points**, radiating from that point across the distribution of one or more branches.
- Usually confined to one part of one division (mandibular or maxillary); may occasionally spread to an adjacent division, or rarely involve all three.
- **Rarely crosses the midline.**
- Lasts a few seconds but may recur with variable frequency.
- There is a **refractory period** (complete lack of pain) between attacks, although some patients report a dull ache in between."""),
            ("During an Attack and Over Time", """(`OMS Reference` [p945])

- The patient grimaces, clutches the hands over the affected side, stops all activities and holds or rubs the face, which may redden or the eyes water until the attack subsides.
- Male patients avoid shaving.
- Oral hygiene is poor because the patient avoids brushing.
- Paroxysms occur in **cycles**, each lasting weeks or months; with time the cycles appear closer and closer.
- With each attack the pain seems more intense and unbearable.
- In extreme cases there is a motionless face: the **frozen or mask like face**.
- **More than 50%** of patients experience early remissions of **greater than 6 months** before return of active pain.
- Many patients lead a very poor quality of life."""),
            ("Trigger Points and Trigger Zones", """(`OMS Reference` [p945])

A **trigger zone** is an area of facial skin or oral mucosa where low intensity mechanical stimulation (light touch, an air puff, touching the face at a particular site, chewing, speaking, smiling, brushing, shaving, washing the face) can elicit a typical pain attack. Trigger points may be intraoral or extraoral.

| Division | Location of trigger points |
|---|---|
| **V1** | Usually over the **supraorbital ridge** of the affected side |
| **V2** | Skin of the upper lip, ala nasi or cheek, or the upper gums |
| **V3** | Most frequently involved; lower lip, teeth or gums of the lower jaw. **Tongue is rarely involved** |

- It is characteristic that attacks **do not occur during sleep**."""),
            ("Dental Relevance", """(`OMS Reference` [p945])

- It is very common for these patients to undergo **indiscriminate dental extractions** on the affected side without any relief.
- The reason: pain of the trigger zone and pain fibre distributions often mimic pain of odontogenic origin."""),
        ],
        [("Division and trigger zone", ["Division", "Trigger zone", "Frequency"], [["V1", "Supraorbital ridge", "About 5%"], ["V2", "Upper lip, ala, cheek, upper gums", "Less than V3"], ["V3", "Lower lip, teeth, gums", "Commonest"]])],
        "a face showing the three trigeminal dermatomes with the common trigger points of V1, V2 and V3 marked.",
        [
            ("What is the incidence?", "About 4 in 100,000"),
            ("Which age group?", "5th or 6th decade"),
            ("What is the sex predilection?", "Female, 58%"),
            ("Which side is commoner?", "Right, 60%"),
            ("Which division is commonest?", "V3, then V2"),
            ("How often is V1 involved?", "About 5%"),
            ("Is there a neurological deficit?", "No, the sensory examination is normal"),
            ("Does the pain cross the midline?", "Rarely"),
            ("Do attacks occur during sleep?", "No"),
            ("What is a trigger zone?", "Skin or mucosa where light stimulation provokes an attack"),
            ("Where is the V1 trigger zone?", "Over the supraorbital ridge"),
            ("What is the frozen face?", "A motionless mask like face in extreme cases"),
            ("What proportion have early remission over 6 months?", "More than 50%"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "neuro_ch44_diagnosis",
        "Diagnosis of Trigeminal Neuralgia: Criteria, Algorithm and Diagnostic Blocks",
        "12 min read",
        [
            "Sweet (White and Sweet) 5 criteria: paroxysmal, provoked by light touch, confined to trigeminal distribution, unilateral, normal sensory examination (OMS Reference, p945, Table 44.1).",
            "ICHD-II divides TN into classical idiopathic and symptomatic; attacks last a fraction of a second to 2 minutes (p945).",
            "Under 35 years of age, suspect an intracranial space occupying lesion or arteriovenous anomaly (p945).",
            "Response to carbamazepine is used as a diagnostic indicator; failure to improve questions the diagnosis (p946).",
            "Diagnostic blocks start at the surface site of pain and move proximally: saline 0.5 cc first, then 0.5 mL 2% lignocaine without adrenaline, waiting 5 minutes (p946-p947).",
        ],
        "Normal saline first: relief from saline points to psychogenic pain before any drug or blade is used.",
        (
            ["Discuss the diagnosis and differential diagnosis of trigeminal neuralgia."],
            ["Sweet's criteria.", "Diagnostic local anaesthetic nerve blocks.", "Classical versus symptomatic trigeminal neuralgia."],
            ["Which investigation localizes the compressive vessel?", "Why is carbamazepine a diagnostic test?", "What does pain relief with saline indicate?"],
        ),
        [
            ("Sweet Criteria (Table 44.1)", """(`OMS Reference` [p945])

Diagnosis rests on recognizing a distinctive series of signs and symptoms. White and Sweet articulated precise criteria, used worldwide as the **Sweet Criteria**.

**Sweet diagnostic 5 major criteria for TN**

1. The pain is paroxysmal.
2. The pain may be provoked by light touch to the face (trigger zones).
3. The pain is confined to trigeminal distribution.
4. The pain is unilateral.
5. The clinical sensory examination is normal.

The criteria were incorporated into the official research criteria by the International Association for the Study of Pain (IASP) and the International Headache Society (IHS)."""),
            ("ICHD-II Criteria (Tables 44.2 and 44.3)", """(`OMS Reference` [p945])

**Classical TN**

- Paroxysmal attacks of pain lasting from a fraction of a second to **2 minutes**, affecting one or more divisions of the trigeminal nerve and fulfilling criteria B and C.
- Pain has at least one of the following characteristics:
    - Intense, sharp, superficial or stabbing.
    - Precipitated from trigger areas or by trigger factors.
- Attacks are stereotyped in the individual patient.
- There is no clinically evident neurological deficit.
- Not attributed to another disorder.

**Symptomatic TN**

- Paroxysmal attacks lasting from a fraction of a second to 2 minutes, **with or without persistence of aching between paroxysms**, affecting one or more divisions and fulfilling criteria B and C.
- Pain has at least one of the following characteristics:
    - Intense, sharp, superficial or stabbing.
    - Precipitated from trigger areas or by trigger factors.
- Attacks are stereotyped in the individual patient.
- A **causative lesion, other than vascular compression**, has been demonstrated by special investigations and/or posterior fossa exploration."""),
            ("Clinical Workup and Differential Diagnosis", """(`OMS Reference` [p945-p946])

- Diagnosis is made from a well-taken history; the classic pattern leads to it.
- Less classic symptoms may mimic **toothache, sinusitis, stomatitis** or other inflammatory conditions, so proper clinical examination with history is mandatory.
- Neuralgic symptoms in patients **under 35 years** should alert to a possible intracranial space occupying lesion or arteriovenous anomaly.
- **Other differential diagnoses:** acoustic neurilemmoma, multiple sclerosis, postherpetic neuroma, post-traumatic neuralgias.
- All patients should ideally have **MRI** or at least a **CT** scan.
- Preoperative localization of compressive vessels at the root entry zone is done by **MRI**.
- **Carbamazepine trial:** response is universal in trigeminal neuralgia and it is not useful in other types of facial pain. Failure to improve should bring the diagnosis into question.
- Diagnostic injection of local anesthetic into the trigger zone should temporarily eliminate all pain."""),
            ("Diagnostic Algorithm (Flowchart 44.1, Scrivani and Mathews)", """(`OMS Reference` [p946])

1. Evaluation using formal diagnostic criteria.
2. Does the patient match TN criteria? **No:** consider other diagnoses and re-evaluate.
3. **Yes:** are imaging studies normal? **No:** symptomatic TN, neurology or neurosurgery consult, then consider surgical treatment.
4. **Yes:** classical TN; trial of antiepileptic (AED) medication.
5. Pain relief? **Yes:** maintenance medication.
6. **No:** add a second AED. Pain relief? **Yes:** maintenance medication.
7. **No:** does the patient truly fit the TN criteria? **Yes:** consider surgical treatment. Otherwise return to evaluation."""),
            ("Diagnostic Local Anesthetic Peripheral Nerve Blocks", """(`OMS Reference` [p946-p947])

Most patients have an extremely sensitive trigger zone in the perioral region. A standard block of the region containing the trigger often gives an immediate reduction in attacks, lets the patient talk so that a full history can be taken, and may eliminate bouts of pain for longer than the duration of the agent.

**Material required**

- Three 1 cc syringes.
- Three 25 gauge needles.
- Sterile normal saline.
- 2% lignocaine without adrenaline.
- Several alcohol wipes.

**Procedure**

1. Always begin at the surface site of pain and move proximally (for lower lip pain: lower lip, then mental nerve, then inferior alveolar nerve).
2. Inject **0.5 cc normal saline** at the test site and wait **5 minutes**. Relief: psychogenic pain is likely.
3. If pain persists, inject **0.5 mL of 2% lignocaine without adrenaline** at the surface site and wait 5 minutes. Relief: direct therapy at small nociceptor fibres.
4. If pain persists, inject a little deeper and wait 5 minutes. Relief: consider musculoskeletal origin.
5. If not relieved, inject a more proximal portion of the nerve; if relieved, direct therapy at that site.

Selective inferior alveolar, lingual, buccal, infraorbital and posterior superior alveolar blocks show which branch of the trigeminal nerve is involved."""),
        ],
        [("Classical versus symptomatic TN", ["Point", "Classical", "Symptomatic"], [["Aching between attacks", "Not part of the criteria", "With or without"], ["Neurological deficit", "None clinically evident", "Not listed as a criterion"], ["Cause", "Not attributed to another disorder", "Lesion other than vascular compression shown"]])],
        "the Scrivani and Mathews flowchart: criteria, imaging, classical or symptomatic, AED trial, second AED, surgery.",
        [
            ("Name the Sweet criteria.", "Paroxysmal, triggered by light touch, trigeminal distribution, unilateral, normal sensory examination"),
            ("How many major criteria are in the Sweet list?", "Five"),
            ("Which societies adopted them?", "IASP and IHS"),
            ("How long does an ICHD-II attack last?", "Fraction of a second to 2 minutes"),
            ("What defines symptomatic TN?", "A causative lesion other than vascular compression is demonstrated"),
            ("At what age suspect an intracranial lesion?", "Under 35 years"),
            ("Which imaging localizes compressive vessels?", "MRI"),
            ("Which drug response supports the diagnosis?", "Carbamazepine"),
            ("What is injected first in diagnostic blocks?", "0.5 cc normal saline"),
            ("What does relief with saline mean?", "Psychogenic pain likely"),
            ("Which anesthetic is used?", "0.5 mL 2% lignocaine without adrenaline"),
            ("In which direction are blocks advanced?", "From the surface site of pain proximally"),
            ("What does relief on deeper injection suggest?", "Musculoskeletal origin"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "neuro_ch44_medical",
        "Medical Management of Trigeminal Neuralgia",
        "13 min read",
        [
            "Medical treatment comes first; surgery only if it fails. Analgesics, including opiates, do not work (OMS Reference, p947).",
            "Carbamazepine 100 mg three times a day, titrated over 1-5 weeks (p948).",
            "Monitor complete blood count, platelets and liver function before treatment, after a month and every 3-4 months, especially at 1,000-1,500 mg/day (p948).",
            "Phenytoin 100 mg TDS, oxcarbazepine 1,200 mg/day, valproic acid 600 mg/day, clonazepam 1.5 mg/day, baclofen 10 mg tds (p948).",
            "If two antiepileptics fail, a third rarely helps: re-evaluate the diagnosis and consider surgery (p948).",
        ],
        "Give most of the daily carbamazepine dose at night so the blood level is high in the early morning, when pain is worst.",
        (
            ["Discuss the medical management of trigeminal neuralgia."],
            ["Carbamazepine in trigeminal neuralgia.", "Multiple drug therapy.", "Side effects of antiepileptic drugs."],
            ["What is the starting dose of carbamazepine?", "What is used when carbamazepine is contraindicated?", "Which drug causes gingival hypertrophy?"],
        ),
        [
            ("Principles", """(`OMS Reference` [p947])

- Once diagnosed, medicinal management is advocated first; surgery only if the patient does not respond.
- The medicinal line of treatment modifies the paroxysmal pain at cortical level and is the first-line approach for most patients.
- TN **does not respond to analgesics, including opiates**.
- Attacks are probably caused by a group of pathologically hyperexcitable sensory trigeminal neurons that discharge spontaneously, show abnormal after-discharges and spread excitation to adjacent primary afferents. Similar mechanisms occur in epilepsy, so **antiepileptic drugs (AEDs)** are used.
- **Bourguignon (1942)** used phenytoin; **Blom (1962)** showed a response to anticonvulsants.
- Carbamazepine is highly specific in relieving only TN, so its response is a diagnostic indicator.
- Start a single AED at a low dose and escalate over days until satisfactory relief or significant side effects. Therapy consists of titration and maintenance."""),
            ("Treatment Modalities (Flowchart 44.2)", """(`OMS Reference` [p947])

| Group | Modalities |
|---|---|
| **Medical** | Intramuscular morphine, trichloroethylene, diphenylhydantoin sodium, carbamazepine |
| **Surgical, extracranial** | Alcohol block in peripheral nerve, nerve section and avulsion, electrosurgery, cryosurgery, selective radiofrequency thermocoagulation |
| **Surgical, intracranial** | Alcohol blockade at the gasserian ganglion, RFTC at the gasserian ganglion, retrogasserian rhizotomy, medullary tractotomy, midbrain tractotomy, intracranial nerve decompression (Jannetta's and Dandy's approaches) |
| **Peripheral neurectomy** | Supraorbital, infraorbital, lingual, inferior alveolar (Ginwalla's technique) |
| **Newer approaches** | Physiologic inhibition of pain by transcutaneous neural stimulation, acupuncture |
| **Psychological** | Biofeedback, psychiatric counseling, hypnosis or autosuggestion |

The flowchart lists morphine among medical measures, while the text states that TN does not respond to opiates. Quote the text statement."""),
            ("Carbamazepine", """(`OMS Reference` [p948])

- **Trade name:** Tegretol; tablets of **100 mg, 200 mg or 400 mg**; controlled or slow release forms exist.
- **Dose:** **100 mg three times a day**, titrated over **1-5 weeks** until remission or unacceptable side effects or toxicity. Table 44.4 prints the initial dose as 100 mg **BID** with a maintenance or maximum of 1,200-2,400 mg.
- Keep the initial dose small, especially in the elderly, to avoid nausea, vomiting and gastric irritation.
- Take more of the daily dose **at night** so serum levels are adequate in the early morning, when pain most occurs.
- **Monitoring:** complete blood count with platelet count and liver function before treatment, a month after, and at 3-4 month intervals, particularly at high dose (**1,000-1,500 mg/day**).
- **Side effects:** visual blurring, dizziness, somnolence, skin rashes, ataxia; rarely hepatic dysfunction, leukopenia, thrombocytopenia and **aplastic anemia** (bone marrow suppression; monitor to avoid agranulocytosis).
- A reduction of **200 mg** often eliminates side effects.
- Once remission is achieved, keep a maintenance level or withdraw and restart if symptoms return."""),
            ("Other Drugs", """(`OMS Reference` [p948])

| Drug | Dose | Side effects or note |
|---|---|---|
| Sodium valproate | **600 mg/day** added if carbamazepine is inadequate | Irritability, tremors, confusion, hepatotoxicity, weight gain |
| Amitriptyline | Added when control is inadequate | no dose printed |
| Phenytoin (Dilantin) | **100 mg three times a day** | Slurred speech, abnormal movements, swelling of lymph glands, **gingival hypertrophy**, hirsutism, folate deficiency |
| Clonazepam | **1.5 mg/day** when carbamazepine is contraindicated | Drowsiness, fatigue, lethargy |
| Oxcarbazepine | **1,200 mg/day** | Hyponatremia, double vision |
| Mephenesin carbamate (Tolceram) | 5-15 mL, 5 times a day to every 3 hours | |
| Baclofen (Lioresal) | **10 mg tds** | Fatigue, vomiting |

Co-administration of phenytoin or baclofen with carbamazepine is also advocated.

**Other less toxic agents:** baclofen, gabapentin (Neurontin), lamotrigine, felbamate, topiramate, vigabatrin, clonazepam, levetiracetam, zonisamide."""),
            ("Table 44.4: Drug Therapy", """(`OMS Reference` [p948])

| Drug | Initial dose | Maintenance / maximum dose |
|---|---|---|
| Gabapentin | 300 mg TID | 1,800 mg |
| Baclofen | 5 mg BID-TID | 80 mg maximum dose |
| Clonazepam | 0.5 mg TID | 4 mg, maximum 20 mg |
| Lamotrigine | 50 mg QD | 300-500 mg |
| Oxcarbazepine | 300 mg BID | 1,200 mg BID |
| Topiramate (printed "Toprimate") | 50 mg QD | 200 mg BID |
| Carbamazepine | 100 mg BID | 1,200-2,400 mg |

The text and the table differ for carbamazepine (TDS in text, BID in table) and oxcarbazepine (1,200 mg/day in text, 1,200 mg BID in table). **Answer:** carbamazepine starts at 100 mg twice daily and rises to three or four doses a day; oxcarbazepine totals about 1,200 mg **a day**."""),
            ("Multiple Drug Therapy", """(`OMS Reference` [p948])

- With only partial response at doses that cause side effects, adding a **second AED** may enhance the response.
- AEDs differ in mechanism and side effect pattern, so combination is a good approach.
- If two AEDs do not satisfy, there is little chance of success with a third.
- Reappraise the case and the diagnosis; if TN is confirmed, consider **surgical intervention**."""),
        ],
        [("Carbamazepine versus phenytoin", ["Point", "Carbamazepine", "Phenytoin"], [["Dose", "100 mg TDS, titrated", "100 mg TDS"], ["Characteristic toxicity", "Marrow suppression, hepatic", "Gingival hypertrophy, hirsutism, folate deficiency"], ["Diagnostic value", "Response supports TN", "Not stated"]])],
        "the stepwise drug ladder: single AED, titrate, add second AED, re-evaluate the diagnosis, surgery.",
        [
            ("What is first-line treatment?", "Medicinal therapy with an antiepileptic drug"),
            ("Do opiates relieve TN?", "No"),
            ("What is the carbamazepine starting dose?", "100 mg three times a day (Table 44.4: BID)"),
            ("Over how long is it titrated?", "1-5 weeks"),
            ("Why give more at night?", "Pain occurs most in the early morning"),
            ("What must be monitored?", "Complete blood count with platelets and liver function"),
            ("What is the most serious toxicity?", "Aplastic anemia from marrow suppression"),
            ("What dose reduction often removes side effects?", "200 mg"),
            ("Drug if carbamazepine is contraindicated?", "Clonazepam 1.5 mg/day"),
            ("Which drug causes gingival hypertrophy?", "Phenytoin"),
            ("What are the side effects of oxcarbazepine?", "Hyponatremia and double vision"),
            ("Baclofen dose?", "10 mg tds"),
            ("Who first used phenytoin for TN?", "Bourguignon, 1942"),
            ("If two AEDs fail?", "Re-evaluate the diagnosis and consider surgery"),
        ],
    ),
]
