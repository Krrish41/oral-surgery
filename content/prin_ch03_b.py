# -*- coding: utf-8 -*-
"""
Chapter 3 (OMS Reference, PDF pages 68-79), part B: neurological and blood disorders,
immunocompromise, HIV, radiotherapy, chemotherapy and pregnancy.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_B = [
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "prin_ch03_neuro_blood",
        "Neurological Disorders, Blood Disorders and the Hemophiliac",
        "14 min read",
        [
            "Neurological aim: adequate cerebral perfusion and seizure control (OMS Reference, p68).",
            "Anticonvulsant is continued till the morning of surgery, with sips of water (p68).",
            "Factor VIII is raised to at least 50-70% before surgery in a hemophiliac (p69-p70).",
            "Hemophilia A is factor VIII, B is factor IX deficiency; sex linked recessive (p69).",
            "Avoid block anesthesia in hemophilia; use infiltration (p70).",
            "Operate a leukemic patient in remission (p69).",
        ],
        "In a bleeding disorder never go blindly into a deep tissue space.",
        (
            ["Describe the management of a hemophiliac patient requiring extraction."],
            ["Seizure disorder and oral surgery.", "Preoperative investigations in blood disorders.", "Coagulation factors."],
            ["Which factor is deficient in Christmas disease?", "Preferred source of factor VIII?"],
        ),
        [
            ("Neurological Disorders", """(`OMS Reference` [p68])

- Groups: cerebrovascular, seizure and chronic respiratory disorders, head injury.
- Keep adequate cerebral perfusion and control seizures.
- Seizure patients are usually not a great problem, except in "status asthmaticus" (as printed), which can be life threatening.
- **Cerebellar infarcts, aneurysms and arteriovenous malformations:** very high risk and printed as **absolute contraindications** for surgical procedures.

**Extra (not from the source):** in a seizure patient the life threatening state meant is status **epilepticus**.

**Investigations:** skull radiographs PA and lateral, CT or MRI brain, EEG, liver function tests.

**Care:** control seizures before; anticonvulsant till the morning, with sips of water; IV anticonvulsant during surgery; return to normal dose early; avoid hypotension and hypoxia."""),
            ("Hemopoietic Disorders and Flowchart 3.1", """(`OMS Reference` [p68-p69])

Groups: **anemias** (iron deficiency, thalassemia, sickle cell), **leukocyte disorders** (leukocytosis, agranulocytosis), **coagulation factor abnormalities** (hemophilia).

**Coagulation factors listed:** fibrinogen, prothrombin, thromboplastin, calcium ions, proaccelerin, proconvertin, antihemophilic factor, Christmas factor (plasma thromboplastin component), Stuart factor, plasma thromboplastin antecedent, Hageman factor, fibrin stabilizing factor.

**Flowchart 3.1 (read from the page image)**

| Pathway | Sequence |
|---|---|
| Intrinsic | XII to XIIa, then XI to XIa, then IX to IXa |
| With VIII | IXa and VIII act on X to give Xa |
| Extrinsic | Tissue factor with VII (VIIa) acts on X |
| Common | Xa with factor V converts prothrombin to thrombin |

**Consequences**

- Prolonged bleeding not controlled by routine hemostatics
- Severe internal bleeding from blunt injury at intubation, life threatening if unnoticed
- Leukemics and thalassemics with repeated transfusion may have liver disorder from hemosiderin
- High postoperative infection and delayed healing, especially agranulocytosis, leukemia, anemia"""),
            ("Investigations and Care", """(`OMS Reference` [p69])

**Investigations:** complete blood count, bleeding and clotting time, PT and INR, PTT, factor assay, platelets, hemoglobin, liver function.

- Build counts to normal with whole blood, packed cells, plasma or components and clotting factors
- Hemophiliac: factor VIII to **at least 50-70%**; then treat as normal for surgical bleeding; cross match blood
- Leukemic: operate **in remission**; antibiotics before and after

**Intra and postoperative**

- Avoid tissue trauma and blind entry into deep spaces
- Complete hemostasis before closure; transfuse if necessary
- Monitor hemoglobin, counts, pulse and BP; maintain volume without cardiac overload
- "Systemic oral coagulants like vitamin K for 3-5 days"; antibiotics
- Avoid drugs that worsen the condition, especially in agranulocytosis

Donor blood is compulsorily tested for HIV, hepatitis B and hepatitis C; transfusion is still decided judiciously."""),
            ("Management of a Hemophiliac", """(`OMS Reference` [p69-p70])

- **Hemophilia A:** factor VIII. **Hemophilia B:** factor IX. Sex linked recessive; about 50% of female offspring carriers, 50% of males affected; easy bruising and prolonged bleeding.
- Normal antihemophilic globulin **50-100%**. As printed: "for good hemostasis, the factor level must be 20% above normal, though a normal level is also acceptable."
- **Thromboplastin regeneration time** detects factor VIII deficiency and distinguishes it from factor IX.
- Factor VIII sources: blood, plasma, fresh frozen plasma, **cryoprecipitate (replacement of choice, only the deficient factor)**.

**Plan**

1. Build factor VIII to 50-70%
2. No injection into deep spaces: **no blocks, use infiltration**
3. Atraumatic extraction and surgery
4. Avoid soft tissue trauma; no suturing unless required"""),
        ],
        [("Hemophilia A versus B", ["Feature", "A", "B"],
          [["Deficient factor", "VIII", "IX"], ["Inheritance", "Sex linked recessive", "Sex linked recessive"]])],
        "the coagulation cascade with intrinsic, extrinsic and common arms.",
        [
            ("Main aim in neurological patients?", "Cerebral perfusion and seizure control"),
            ("Morning anticonvulsant dose?", "Given with sips of water"),
            ("Name anemias listed.", "Iron deficiency, thalassemia, sickle cell"),
            ("Hageman factor number?", "Factor XII"),
            ("Christmas factor?", "Factor IX"),
            ("Stuart factor?", "Factor X"),
            ("Factor VIII target before surgery?", "50-70%"),
            ("Normal antihemophilic globulin?", "50-100%"),
            ("Product of choice?", "Cryoprecipitate"),
            ("Anesthesia technique to avoid?", "Nerve blocks"),
            ("When to operate a leukemic?", "In remission"),
            ("Why liver disease in thalassemia?", "Hemosiderin from repeated transfusion"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "prin_ch03_immune_hiv_lesions",
        "Immunocompromised and Autoimmune Patients; Oral Lesions of HIV",
        "12 min read",
        [
            "Immunocompromised patients need broad spectrum antibiotic cover (OMS Reference, p70).",
            "Autoimmune patients: operate in remission, protect against adrenal insufficiency (p70).",
            "Scleroderma restricts mouth opening and chest expansion (p70).",
            "EEC workshop (Amsterdam, August 1990) grouped oral HIV lesions into three by strength of association (p71).",
            "Group 1: candidiasis, hairy leukoplakia, linear gingival erythema, necrotizing periodontal disease, Kaposi's sarcoma, non-Hodgkin's lymphoma (p71).",
        ],
        "Oral lesions are often the earliest sign of HIV infection.",
        (
            ["Classify the oral lesions associated with HIV infection."],
            ["Immunocompromised patient in oral surgery.", "Autoimmune disorders and anesthesia."],
            ["Name three group 1 lesions.", "Why is intubation difficult in some autoimmune patients?"],
        ),
        [
            ("Immunocompromised Patients", """(`OMS Reference` [p70])

**Groups**

- Deficiency of cell mediated or humoral immunity, neutrophils, complement
- On immunosuppressants: chemotherapy, steroids
- Long standing debilitating disease: diabetes, nutritional deficiency

Highly susceptible to infection: broad spectrum antibiotics.

**Investigations:** CBC, liver and renal function, serum proteins, blood sugar, urine, chest radiograph.

**Care:** depends on the condition; the cause usually cannot be corrected, so treatment is supportive; monitor vitals; antibiotics; special care against transmission with HIV."""),
            ("Autoimmune Disorders", """(`OMS Reference` [p70])

- SLE, scleroderma, collagen disorders, rheumatoid arthritis, Sjogren's syndrome, polyarteritis nodosa and others.
- May have cardiac, renal, marrow impairment that contraindicates elective surgery; operate in **remission**.
- Long term corticosteroids: prevent adrenal insufficiency.
- Stiff chest and neck joints make intubation and ventilation difficult. **Scleroderma:** restricted oral opening and chest wall expansion.
- Collagen disorders: delayed healing."""),
            ("HIV: Context", """(`OMS Reference` [p70-p71])

- The book states India has the 3rd highest number of HIV infected people (UN report).
- Two tasks: prevent further transmission; protect health care providers, dental staff in particular.
- Oral lesions are early features, linked with progression and immune suppression; almost **forty** lesions reported; may cause pain and need treatment."""),
            ("Classification of Oral Lesions (EEC Workshop 1990)", """(`OMS Reference` [p71])

**Group 1: strongly associated**

- Candidiasis: pseudomembranous, erythematous, angular cheilitis
- Hairy leukoplakia
- Linear gingival erythema
- Necrotizing ulcerative gingivitis, periodontitis, stomatitis
- Kaposi's sarcoma
- Non-Hodgkin's lymphoma

**Group 2: less commonly associated**

- Viral: herpes simplex, herpes zoster, human papilloma virus lesions (condyloma acuminata, verruca vulgaris)
- Salivary gland disease: xerostomia, swelling
- Thrombocytopenic purpura
- Recurrent aphthous ulcers
- Melanotic hyperpigmentation
- Cryptococcosis, histoplasmosis
- Mycobacterium tuberculosis infection

**Group 3: rarely seen**

- Drug reactions: erythema multiforme, ulcers, lichenoid reactions
- Tuberculous ulcers
- Neurologic: trigeminal neuralgia, facial palsy
- Cat scratch disease
- Bacterial: Actinomyces israelii, Escherichia coli, Klebsiella pneumoniae
- Fungal other than Candida: neoformans, aspergillosis, histoplasmosis"""),
        ],
        [("HIV oral lesion groups", ["Group", "Association", "Example"],
          [["1", "Strong", "Candidiasis, Kaposi's sarcoma"], ["2", "Less common", "Herpes zoster, aphthae"], ["3", "Rare", "Facial palsy, cat scratch disease"]])],
        "a three tier pyramid of HIV oral lesion groups with examples.",
        [
            ("Antibiotic policy in immunocompromise?", "Broad spectrum cover"),
            ("Treatment nature?", "Mainly supportive"),
            ("When to operate autoimmune patients?", "In remission"),
            ("Disease restricting mouth opening?", "Scleroderma"),
            ("Year and place of HIV lesion workshop?", "1990, Amsterdam"),
            ("How many oral lesions reported?", "Almost forty"),
            ("Name the candidiasis types in group 1.", "Pseudomembranous, erythematous, angular cheilitis"),
            ("Gingival lesion in group 1?", "Linear gingival erythema"),
            ("Tumors in group 1?", "Kaposi's sarcoma and non-Hodgkin's lymphoma"),
            ("Is aphthous ulcer group 1?", "No, group 2"),
            ("Which group holds trigeminal neuralgia?", "Group 3"),
            ("Why steroid precaution in autoimmune disease?", "Adrenal insufficiency"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "prin_ch03_hiv_testing_pep",
        "HIV Testing, Counseling and Postexposure Prophylaxis",
        "14 min read",
        [
            "ELISA sensitivity almost 100%, specificity 99% or more; rapid tests take 10-20 minutes (OMS Reference, p71).",
            "A positive diagnosis needs a preliminary enzyme immunoassay and a confirmatory Western blot (p72).",
            "HIV is killed at 56 degrees C for 30 minutes and by 0.5-1% sodium hypochlorite (p72).",
            "Start PEP within 2 hours; not recommended after 72 hours (p73).",
            "Basic regimen: zidovudine 600 mg a day plus lamivudine 150 mg twice a day for 4 weeks (p73).",
            "Occupational risk: 0.3% percutaneous, 0.09% mucosal, none documented via intact skin (p73).",
        ],
        "Wash, report, start: needle stick with soap and water, do not suck the finger, PEP within 2 hours.",
        (
            ["Describe the management of occupational exposure to HIV."],
            ["HIV antibody assays.", "Pre and post test counseling.", "Transfusion safety test."],
            ["Latest time to start PEP?", "Risk after a needle stick?"],
        ),
        [
            ("Antibody Assays", """(`OMS Reference` [p71-p72])

Early diagnosis controls spread and is the first step into medical care.

| Test | Principle and notes |
|---|---|
| ELISA | Antibody sandwich capture: HIV antibodies held between antigen on the well and added enzyme; colour read colorimetrically. Sensitivity almost 100%, specificity 99% or more |
| Rapid tests | Particle agglutination, lateral flow, through flow, comb or dipstick; mostly dot blot or agglutination; no instruments or special training; 10-20 min; suit small centres; most equal ELISA |
| Western blot | Viral proteins separated by molecular weight on gel, blotted to nitrocellulose, incubated with serum; bound antibody detected by colour |

Rapid tests allow same day results, fewer visits and more clients receiving results.

**Transfusion safety:** a single ERS (ELISA Rapid Simple) test is sufficient, including without electricity. As printed, in low prevalence a single ERS would give "at least 56%" false positives among positives, but more than 99.9% of negative blood is truly free: blood can be labelled safe, but a donor should not be labelled positive on it."""),
            ("Counseling", """(`OMS Reference` [p72])

**Pre test goals**

- Informed choice; explore knowledge and correct it
- Assess potential exposure; explain the testing
- Prepare for the result and its issues
- Behaviour change to prevent transmission
- Referral for medical and nonmedical care

"HIV positive" means exposure to the virus with **two positive tests: preliminary enzyme immunoassay and confirmatory Western blot**.

**Post test aims:** understand and cope; give further information; immediate, short and long term plans; decide about disclosure to partners.

**Reproductive health:** pregnant or child bearing women referred to reproductive services; infected pregnant women to **PPTCT**. Transmission in pregnancy, delivery or breastfeeding; 25-30% chance for the child; more than 2% of India's cases. Prevented by low cost short term drugs, safe delivery, counseling and safe feeding."""),
            ("Susceptibility of the Virus", """(`OMS Reference` [p72])

HIV is very fragile.

- Heat: **56 degrees C for 30 minutes**, or boiling for a few seconds
- Sodium hypochlorite 0.5-1%, ethanol 70%, glutaraldehyde 2%, acetone, ether, beta propiolactone 1:400, sodium hydroxide 40 mmol/L"""),
            ("Immediate Steps and Reporting", """(`OMS Reference` [p72-p73])

Risk depends on the amount of blood, the source viral load and whether PEP was taken in time.

**First aid**

- Needle stick or cut: wash with soap and water
- Splash to nose, mouth, skin: flush with water
- Eyes: irrigate with clean water, saline or sterile irrigant
- Do not put a pricked finger into the mouth

Report to the authority and treat as emergency. **Start PEP within 2 hours**; initiating after **72 hours** is not recommended."""),
            ("Status Code, Regimens, Follow Up", """(`OMS Reference` [p73])

| Source | HIV status code |
|---|---|
| HIV negative | No PEP required |
| Positive, low titer exposure | SC1 |
| Positive, high titer exposure | SC2 |
| Status or source unknown | SC unknown |

- **Basic:** zidovudine 600 mg in divided doses (300 mg twice or 200 mg thrice a day) plus lamivudine 150 mg twice a day, **4 weeks**
- **Expanded:** basic plus indinavir 500 mg thrice a day or another protease inhibitor
- **Testing:** at exposure, 6 weeks and 12 weeks
- Antiretrovirals in 2nd and 3rd trimester usually cause no serious side effects
- Side effects: nausea, vomiting, tiredness, headache"""),
            ("Risk of Transmission", """(`OMS Reference` [p73])

- Percutaneous exposure to infected blood: **0.3%**
- Mucosal exposure: **0.09%**
- Intact skin: no documented case
- Patient to professional risk is greater than professional to patient
- **Fig. 3.1 risk groups (read from the page image):** nurses 42.1%, laboratory workers 33.3%, physicians 10.5%, others 7.0%, surgical technicians 3.5%, housekeeping and maintenance 3.5%"""),
        ],
        [("Basic versus expanded PEP", ["Feature", "Basic", "Expanded"],
          [["Drugs", "Zidovudine and lamivudine", "Plus indinavir or a protease inhibitor"], ["Duration", "4 weeks", "4 weeks"]])],
        "a time line: first aid, report, PEP within 2 hours, cut off 72 hours, tests at 0, 6 and 12 weeks.",
        [
            ("ELISA sensitivity?", "Almost 100%"),
            ("Time for a rapid test?", "10-20 minutes"),
            ("Confirmatory test?", "Western blot"),
            ("Expand PPTCT.", "Prevention of parent to child transmission"),
            ("Parent to child risk?", "25-30%"),
            ("Heat that kills HIV?", "56 degrees C for 30 minutes"),
            ("First aid for needle stick?", "Wash with soap and water"),
            ("PEP should start within?", "2 hours"),
            ("Not recommended after?", "72 hours"),
            ("Duration of PEP?", "4 weeks"),
            ("Follow up testing?", "At exposure, 6 and 12 weeks"),
            ("Percutaneous risk?", "0.3%"),
            ("Mucosal risk?", "0.09%"),
            ("Profession with most exposures in the figure?", "Nurses"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "prin_ch03_hiv_surgery",
        "Treating the HIV Positive Patient: Dental Protocol and Operating Theatre Precautions",
        "14 min read",
        [
            "CD4 count predicts dental complications better than clinical stage (OMS Reference, p73).",
            "CD4 above 500 and asymptomatic: any treatment including implants; symptomatic below 200: emergency surgery only, with prophylaxis (p73).",
            "Post the patient at the end of the operating list (p74).",
            "Spillage: cover with 1% sodium hypochlorite for 30 minutes (p75).",
            "Non autoclavable instruments: 2% glutaraldehyde 1 hour, clean, then soak 3 hours (p75).",
        ],
        "Sodium hypochlorite must not be used on stainless steel.",
        (
            ["Describe the protocol for surgery in an HIV positive patient."],
            ["CD4 count and dental treatment.", "Theatre precautions for HIV.", "Disinfectants and their contact times."],
            ["CD4 level for implant surgery?", "Disinfectant for spills?"],
        ),
        [
            ("CD4 Based Decisions", """(`OMS Reference` [p73])

Two main considerations: **CD4 T lymphocyte count or percentage** and **viral load**.

| Patient | Treatment |
|---|---|
| Asymptomatic, CD4 above 500 cells/mm3 | Any dental treatment, including oral or implant surgery |
| Symptomatic, CD4 below 200 cells/mm3 | Only emergency surgery, after antibiotic prophylaxis and assessment of hemostasis, opportunistic infections and drugs; physician consultation mandatory |"""),
            ("Care in AIDS", """(`OMS Reference` [p73-p74])

Patients with AIDS (below 200 or 14% CD4, clinical categories C1 to C3):

- Periodic examination; plaque control and phase 1 periodontal therapy every 3 to 6 months
- Caries removal, restorations, regular fluoride; simple prostheses (RPD or complete denture)
- Supra and subgingival scaling; postpone complex periodontal (regenerative) work
- Evaluate hemostasis: with thrombocytopenic purpura or liver problems postpone oral surgery
- Assess septicemia risk (antibiotic prophylaxis)
- Remove septic foci, abscess, cellulitis: prophylaxis and physician consultation
- Diagnose and treat fungal, bacterial and viral oral lesions
- Xerostomia and glossodynia: more fluids, oral hygiene; lubricate lips and commissures with damp cotton and gauze; xylitol gum; avoid tobacco and alcohol; fluoride
- Recurrent viral ulcers: consult physician
- Denture cleaning: "benzal chloride 1:7.5 + water + antiseptic soap + 1% hypochlorite"; 0.1% chlorhexidine gluconate
- **Terminal phase (CD4 below 50):** pain control, limit infection, plaque removal and cleansing; do not operate in emergencies, treat in hospital; systemic antimicrobials and analgesics for acute buccal or gingival infection; consult physician
- Psychiatrist, psychologist or nurse for depression or anxiety"""),
            ("WHO 2013 Antiretroviral Recommendations", """(`OMS Reference` [p74])

- Earlier, safer, simpler therapy; expected to prevent an additional 3 million deaths and 3.5 million new infections up to 2025; 9.7 million on therapy at end of 2012
- Start in adults at CD4 **500 cells/mm3 or less**
- Treat irrespective of CD4: children under 5, pregnant and breastfeeding women, HIV positive partners of uninfected persons, those with active tuberculosis or hepatitis B
- Single fixed dose pill once daily: **tenofovir + lamivudine (or emtricitabine) + efavirenz**"""),
            ("Theatre and Personnel", """(`OMS Reference` [p74-p75])

Protocol headings: theatre, personnel, spillage, instruments, sharps, laboratory specimens, radiation therapy patients.

**Theatre**

- Post at the **end of the list** with time to clean
- Induce and fully recover GA in the same theatre
- Remove nonessential items; waterproof sheet on table
- Keep disinfectant ready: fresh 2% glutaraldehyde or 1% sodium hypochlorite
- Plastic apron under gowns; eye protection
- Specimen bottles labelled "bio-hazard" in an outer plastic bag
- Linen and plastic bags for linen and instruments
- Clean room and equipment with hot soapy water and hypochlorite (not on stainless steel)

**Personnel:** minimum inside; extra nurse and technician outside the door to fetch items."""),
            ("Spillage, Instruments, Sharps, Specimens", """(`OMS Reference` [p75])

- **Spillage:** cover with **1% sodium hypochlorite for 30 minutes**, mop with gloves and old linen or paper (newspaper), bag and incinerate.
- **All instruments:** clean with hot soapy water and hypochlorite before sterilizing staff.
- **Autoclavable:** autoclave, cool, wash in soapy water, rinse, re-autoclave.
- **Non autoclavable:** 2% glutaraldehyde 1 hour, discard solution, clean in warm water and detergent, rinse in 2% glutaraldehyde and soak 3 hours.
- **Suction bottles:** empty, fill with 30 mL 2% glutaraldehyde or 60 mL 2% sodium hypochlorite, rinse, autoclave.
- **Anesthetic tubes and masks:** running water 5 minutes, then 2% glutaraldehyde 6 hours.
- **Sharps:** decontaminate needles before disposal.
- **Specimens:** clearly labelled and double bagged."""),
            ("Table 3.5 Disinfectants", """(`OMS Reference` [p75])

| Disinfectant | Concentration and time |
|---|---|
| Fresh sodium hypochlorite | 1% for 30 min |
| Glutaraldehyde | 2% for 60 min |
| Formaldehyde | 5% for 60 min |
| Ethyl alcohol | 70% for 60 min |
| Isopropyl alcohol | 50% for 60 min |
| Lysol | 1% for 60 min |
| Fresh hydrogen peroxide | 5% for 60 min |"""),
        ],
        [("Autoclavable versus non autoclavable", ["Feature", "Autoclavable", "Non autoclavable"],
          [["First step", "Autoclave", "Glutaraldehyde 2% 1 h"], ["Last step", "Re-autoclave", "Soak 3 h"]])],
        "the theatre flow for an HIV positive case from posting to disinfection.",
        [
            ("Better predictor than clinical stage?", "CD4 count"),
            ("CD4 for implant surgery?", "Above 500"),
            ("Below 200 and symptomatic?", "Emergency surgery only with prophylaxis"),
            ("Periodontal recall in AIDS?", "Every 3 to 6 months"),
            ("Terminal phase CD4?", "Below 50"),
            ("When is the case listed?", "End of the list"),
            ("Spill disinfectant and time?", "1% sodium hypochlorite, 30 minutes"),
            ("Where is hypochlorite not used?", "Stainless steel"),
            ("Anesthetic tubes soak?", "2% glutaraldehyde for 6 hours"),
            ("WHO 2013 adult start threshold?", "CD4 500 or less"),
            ("WHO fixed dose pill?", "Tenofovir, lamivudine or emtricitabine, efavirenz"),
            ("Ethyl alcohol in Table 3.5?", "70% for 60 minutes"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 13
    _topic(
        "prin_ch03_radiotherapy",
        "The Patient Undergoing Radiation Therapy",
        "14 min read",
        [
            "Mucositis subsides in 2-3 weeks; taste recovers in 2-4 months, usually never above 6,000 cGy (OMS Reference, p75).",
            "Salivation falls within a week; radiation caries starts 2 to 10 months after (p76).",
            "Osteoradionecrosis mainly above 6,000 cGy, mandible and floor of mouth; about 30% of osteomyelitis within 6 months (p76).",
            "Trismus from fibrosis appears 3 to 6 months after (p76).",
            "Extraction before radiotherapy: ideally 2 weeks earlier with no bone exposed (p76).",
            "Dentures, if needed, at 4 to 6 weeks after radiotherapy (p77).",
        ],
        "No bone should be exposed in the mouth when radiotherapy begins.",
        (
            ["Describe the oral complications of radiotherapy and the dental management before, during and after it."],
            ["Radiation caries.", "Osteoradionecrosis.", "Extractions and radiotherapy."],
            ["Interval between extraction and radiotherapy?", "When to give dentures?"],
        ),
        [
            ("Mucositis, Taste, Saliva", """(`OMS Reference` [p75-p76])

- **Mucositis:** when the field includes mucosa; depends on type, dose, duration; discomfort and dysphagia; subsides in **2 to 3 weeks**.
- **Loss of taste (hypogeusia):** taste bud damage, also xerostomia; recovery in **2 to 4 months**; above **6,000 cGy** usually permanent.
- **Xerostomia:** salivary gland damage (naso and oropharyngeal tumors); secretion falls within a week, saliva becomes thick; some returns after months. Predisposes to periodontal disease, caries, Candida, acute ascending sialadenitis."""),
            ("Radiation Caries and Dental Effects", """(`OMS Reference` [p76])

- Softer cariogenic diet, cariogenic flora shift, direct tooth damage with hypersensitivity and difficult hygiene.
- **Rampant caries**, including incisal edges and cervical margins; begins **2 to 10 months** after; crowns may break off; dentition may be destroyed within a year.
- **Dental defects:** irradiated developing teeth show hypoplasia and retarded eruption."""),
            ("Osteoradionecrosis and Trismus", """(`OMS Reference` [p76])

- **Osteoradionecrosis and osteomyelitis:** bone death, mostly mandible, from irradiation endarteritis. Healthy covering tissue may mean no consequence, but infection, often after extraction, gives intractable osteomyelitis. Denture ulceration can precipitate it.
- Less frequent with megavoltage than orthovoltage therapy. Mainly above **6,000 cGy**, floor of mouth and mandible. Months or years later; about **30% within 6 months**.
- **Trismus:** progressive endarteritis and fibrosis of masticatory muscles; apparent at **3 to 6 months**; permanent limitation."""),
            ("Planning and Before Radiation", """(`OMS Reference` [p76])

- Plan carefully: oral hygiene, preventive care, restorations; these reduce caries.
- Not always necessary to extract all teeth: the patient may be too old or ill or the prognosis poor, or teeth and hygiene very good.
- Timing is a compromise. **No bone left exposed** at the start. Many advise at least **2 weeks** between extraction and radiotherapy, not always essential."""),
            ("During Radiotherapy", """(`OMS Reference` [p76])

- Warm normal saline mouthwash; lignocaine viscous 2%
- Discourage smoking and alcohol
- 0.2% chlorhexidine mouthwash; benzydamine rinse or saliva substitute (carboxymethyl cellulose)
- Trismus: jaw opening exercise with **Heister's jaw stretcher three times a day**
- **Nystatin** suspension 100,000 U/mL as mouthwash or pastilles four times a day"""),
            ("After Radiotherapy", """(`OMS Reference` [p76-p77])

- Continue hygiene and prevention; manage mucositis as above
- Unavoidable extraction: minimal trauma and periosteal elevation, remove sharp bone, careful suturing, **prophylactic antibiotics for 2 to 3 weeks**
- Daily topical fluoride (sodium fluoride rinse, stannous fluoride gel or acidulated phosphate fluoride gel)
- Full cover acrylic splints (Coffin's caps) sometimes
- Avoid sweets; saccharin or aspartame
- Sodium bicarbonate rinse dissolves stringy saliva
- Some forbid dentures, especially full lower; if needed fit at **4 to 6 weeks**, when mucositis subsides and fibrosis is early"""),
        ],
        [("Before, during, after radiotherapy", ["Phase", "Main task"],
          [["Before", "Restore, extract early, no exposed bone"], ["During", "Mucositis, trismus, Candida care"], ["After", "Fluoride, atraumatic extraction, antibiotics"]])],
        "a radiation time line with mucositis, xerostomia, caries, trismus and osteoradionecrosis.",
        [
            ("When does mucositis subside?", "2 to 3 weeks"),
            ("Dose causing permanent taste loss?", "Above 6,000 cGy"),
            ("Onset of radiation caries?", "2 to 10 months"),
            ("Unusual caries sites?", "Incisal edges and cervical margins"),
            ("Jaw most prone to ORN?", "Mandible"),
            ("Underlying vascular change?", "Endarteritis"),
            ("Trismus appears when?", "3 to 6 months"),
            ("Interval after extraction?", "At least 2 weeks"),
            ("Trismus exerciser?", "Heister's jaw stretcher"),
            ("Antifungal and strength?", "Nystatin 100,000 U/mL"),
            ("Antibiotics after unavoidable extraction?", "2 to 3 weeks"),
            ("When to fit dentures?", "4 to 6 weeks after radiotherapy"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 14
    _topic(
        "prin_ch03_chemo_pregnancy",
        "Chemotherapy, Pregnancy, Lactation and FDA Drug Categories",
        "14 min read",
        [
            "Chemotherapy causes leukocytopenia: all procedures under antibiotic cover (OMS Reference, p77).",
            "Local anesthesia procedures are safe in the second trimester (p77).",
            "General anesthesia is contraindicated in the third trimester unless life saving (p77).",
            "Avoid tetracyclines, salicylates, chloramphenicol; amoxicillin, cloxacillin, ampicillin, paracetamol are safe (p77).",
            "FDA categories A, B, C, D, X (p78).",
        ],
        "First trimester: abortion and teratogenicity. Third: early labour. Second: the window.",
        (
            ["Describe the management of a pregnant patient requiring oral surgery, including drug prescribing."],
            ["FDA categories of drugs.", "Chemotherapy patient.", "Safe drugs in pregnancy."],
            ["Which trimester is safest?", "Category of lidocaine?"],
        ),
        [
            ("Chemotherapy", """(`OMS Reference` [p77])

Immunosuppressant drugs cause **leukocytopenia**: do all procedures under antibiotic coverage."""),
            ("Pregnancy and Lactation", """(`OMS Reference` [p77])

- Ask every woman of child bearing age about pregnancy or missed periods.
- Two patients: mother and fetus.

| Trimester | Risk and advice |
|---|---|
| First | Stress related abortion and teratogenicity |
| Second | Safe to operate under local anesthesia |
| Third | Stress induced early labour; general anesthesia contraindicated unless life saving |

- Avoid fetal anoxia in first and second trimesters; weigh risk and benefit; explain to the mother.
- **Avoid:** tetracyclines, salicylates, chloramphenicol. **Safe:** amoxicillin, cloxacillin, ampicillin, paracetamol."""),
            ("FDA Categories", """(`OMS Reference` [p78])

| Category | Meaning |
|---|---|
| A | Controlled human studies show no apparent risk; risk remote |
| B | Animal studies show no risk; well controlled human studies failed to show a risk |
| C | Animal studies show adverse effect, no controlled human studies; benefit may make use acceptable |
| D | Evidence of human risk; use may be acceptable in some circumstances |
| X | Risk clearly outweighs benefit |"""),
            ("Table 3.6 Analgesics and Antibiotics", """(`OMS Reference` [p77-p78], read from the page images)

| Drug | FDA | Pregnancy | Nursing | Possible effect |
|---|---|---|---|---|
| Acetaminophen | B | Yes | Yes | Not reported |
| Aspirin | C | Not in 3rd trimester | No | Postpartum hemorrhage |
| Ibuprofen | B | Not in 3rd trimester | Yes | Delayed labor |
| Naproxen | B/D* | Not in 2nd half | Yes | Delayed labor |
| Codeine | C | With caution | Yes | Multiple birth defects |
| Oxycodone | B | With caution | With caution | NRD |
| Hydrocodone | C/D* | With caution | With caution | NRD |
| Morphine | B | Yes | Yes | Respiratory depression |
| Propoxyphene | C | With caution | Yes | Not reported |
| Meperidine | B | Yes | Yes | Not reported |
| Pentazocine | C | With caution | With caution | Not reported |
| Amoxicillin | B | Yes | Yes | Not reported |
| Metronidazole | B | Yes | Yes | Not reported |
| Erythromycin | B | Yes | Yes | Not reported |
| Penicillin V | B | Yes | Yes | Not reported |
| Cephalosporins | B | Yes | Yes | Not reported |
| Gentamycin | C | Yes | Yes | Fetal ototoxicity |
| Clindamycin | B | Yes | Yes | Not reported |
| Tetracycline | D | No | No | Discoloration of teeth |
| Chloramphenicol | X | No | No | Maternal toxicity, fetal death |
| Chlorhexidine | B | No data | No data | Not reported |

D* = caution if used for a prolonged period or in high doses. NRD = neonatal respiratory depression."""),
            ("Table 3.6 Antifungals, Local Anesthetics, Others", """(`OMS Reference` [p78])

| Drug | FDA | Pregnancy | Nursing | Possible effect |
|---|---|---|---|---|
| Nystatin | B | Yes | Yes | Not reported |
| Clotrimazole | B | Yes | Yes | Not reported |
| Fluconazole | C | With caution | With caution | Not reported |
| Ketoconazole | C | With caution | No | Fetal toxicity |
| Lidocaine | B | Yes | Yes | Not reported |
| Mepivacaine | C | With caution | Yes | Fetal bradycardia |
| Prilocaine | B | Yes | Yes | Not reported |
| Bupivacaine | C | With caution | Yes | Fetal bradycardia |
| Etidocaine | B | Yes | Yes | Not reported |
| Prednisolone | B | Yes | Yes | Not reported |
| Nitrous oxide | Not assigned | Not in 1st trimester | Yes | Spontaneous abortion |
| Barbiturates | D | Avoid | No | NRD |
| Benzodiazepines | D | No | No | Cleft lip and palate |

**Extra (not from the source):** the FDA replaced these letter categories with narrative labelling in 2015; examiners still ask them."""),
        ],
        [("Lidocaine versus mepivacaine in pregnancy", ["Feature", "Lidocaine", "Mepivacaine"],
          [["FDA category", "B", "C"], ["Use", "Yes", "With caution"], ["Effect", "Not reported", "Fetal bradycardia"]])],
        "three trimester boxes with the risk in each and the safe window marked.",
        [
            ("Blood change from chemotherapy?", "Leukocytopenia"),
            ("Safest trimester?", "Second"),
            ("Risk in third trimester?", "Early labour"),
            ("GA in third trimester?", "Contraindicated unless life saving"),
            ("Three drugs to avoid?", "Tetracycline, salicylates, chloramphenicol"),
            ("Safe analgesic?", "Paracetamol"),
            ("Category X means?", "Risk outweighs any benefit"),
            ("Tetracycline category and effect?", "D, discoloration of teeth"),
            ("Chloramphenicol category?", "X"),
            ("Lidocaine category?", "B"),
            ("Bupivacaine fetal effect?", "Fetal bradycardia"),
            ("Benzodiazepine effect?", "Cleft lip or palate"),
            ("Gentamycin effect?", "Fetal ototoxicity"),
        ],
    ),
]
