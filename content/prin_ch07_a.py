# -*- coding: utf-8 -*-
"""Chapter 7: Infection Control, part A (OMS Reference, PDF pages 142-147)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_A = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "prin_ch07_cross_infection",
        "Infection, Cross Infection and the Chain of Infection",
        "9 min read",
        [
            "Infection is the deposition of organisms in the tissues and their growth resulting in a host reaction (OMS Reference, p142).",
            "Cross infection is transmission of infectious agents among patients and staff within a clinical environment (p142).",
            "Six pathways of cross infection link patient, practitioner, clinic, family and community (p142-p143).",
            "Chain of infection: pathogen, exposure portal and susceptible host must all be present (p143).",
            "The likely source is a prodromal or carrier patient who looks healthy (p143).",
        ],
        "Treat every patient as infectious: the dangerous ones usually look well.",
        (
            ["Define cross infection. Describe its pathways, routes of transmission and the chain of infection in dental practice."],
            ["Chain of infection.", "Types of carriers.", "Objectives of infection control."],
            ["Define infective dose.", "What is colonization?", "Name the major transmission route of HBV."],
        ),
        [
            ("Objective of Infection Control", """(`OMS Reference` [p142])

- Recommendations and guidelines are reviewed regularly; policy and standard operating procedures need knowledge of risks and practical measures from best practice guidelines and government health departments.
- Clinicians must protect patients, staff and themselves.
- **Main objective:** elimination or reduction in spread of infection from all types of microorganisms.
- The practitioner must care for all patients, including those with infectious disease, protect other patients and ensure safe practice by the team.
- Sir William Osler: "Soap and water and common sense are the best disinfectants"."""),
            ("Definitions", """(`OMS Reference` [p142])

**Infection**

> "Infection is the deposition of organisms in the tissues and their growth resulting in a host reaction."

- If the host response is minimal or nil it is **colonization**: for example *Staphylococcus aureus* carried in the anterior nares without reaction; the same strain may cause angular cheilitis in that person.

**Infective dose:** the number of organisms required to cause an infection; depends on virulence, host susceptibility, and age, pre-existing disease and drug therapy.

**Infection control** has two basic factors:

1. Prevention of spread of microorganisms from their hosts (patients and clinicians)
2. Killing or removal of microorganisms from objects and surfaces

**Cross infection**

> "Cross infection is defined as the transmission of infectious agents among patients and staffs, within a clinical environment."

**Sources in dentistry:** patients with infectious disease, patients in the prodromal stage, healthy carriers."""),
            ("Pathways, Carriers and Sources", """(`OMS Reference` [p142-p143])

**Six pathways**

1. Patient to practitioner
2. Practitioner to patient
3. Patient to patient
4. Clinic to community
5. Clinic to practitioner's family
6. Community to patients

- The acutely ill rarely attend; the usual source is a **prodromal** patient who appears healthy while saliva and blood are infectious. Measles, mumps and chickenpox spread this way.

| Carrier | Features |
|---|---|
| Convalescent | Apparently recovers from acute illness; blood and secretions remain a reservoir; identified by past history |
| Asymptomatic | Subclinical infection, unaware, no history; hard to diagnose; organisms in saliva and blood |

- Classic example of both: **hepatitis B**."""),
            ("Routes of Transmission and Chain of Infection", """(`OMS Reference` [p143])

**Routes in the dental surgery**

1. Direct contact of tissues with blood and oral secretions
2. Indirect contact with contaminated instruments, equipment or surfaces
3. Inhalation of aerosolized droplets or particles
4. Direct inoculation into cuts and abrasions of skin or mucosa by contaminated sharps

**Chain of infection (all three needed)**

1. **Pathogen:** sufficient infectivity and dose
2. **Exposure portal** of entry into the host
3. **Susceptible host**

**Organisms of concern**

- Bacteria: staphylococci, streptococci, *M. tuberculosis*
- Viruses: HSV-1, HSV-2, CMV, HBV, HCV, HIV
- Others, especially upper respiratory tract agents"""),
            ("Transmission Routes (Table 7.1)", """(`OMS Reference` [p143])

| Organism | Major transmission route |
|---|---|
| *Neisseria gonorrhoeae* | Inoculation |
| *Treponema pallidum* | Inoculation |
| *Mycobacterium tuberculosis* | Inoculation, inhalation, ingestion |
| *Streptococcus pyogenes* | Inhalation |
| Cytomegalovirus | Inhalation |
| Hepatitis B, C, D | Inoculation |
| HSV-1 and HSV-2 | Inoculation |
| HIV | Inoculation |
| Measles, mumps | Inhalation |
| Influenza, rhinovirus, adenovirus | Inhalation |
| Rubella | Inhalation |"""),
        ],
        [("Convalescent versus asymptomatic carrier", ["Feature", "Convalescent", "Asymptomatic"],
          [["Past illness", "Yes, apparently recovered", "No history"], ["Detection", "Past history", "Difficult"]])],
        "a chain of three linked rings (pathogen, portal of entry, susceptible host) with the four routes of transmission feeding into it.",
        [
            ("Define infection.", "Deposition of organisms in tissues and their growth causing a host reaction"),
            ("What is colonization?", "Organisms present with minimal or no host response"),
            ("Define cross infection.", "Transmission of infectious agents among patients and staff in a clinical environment"),
            ("What is infective dose?", "Number of organisms needed to cause infection"),
            ("How many pathways of cross infection?", "Six"),
            ("Three links of the chain of infection?", "Pathogen, exposure portal, susceptible host"),
            ("Likely source in a dental clinic?", "A prodromal patient or healthy carrier"),
            ("Two types of healthy carriers?", "Convalescent and asymptomatic"),
            ("Classic carrier disease?", "Hepatitis B"),
            ("Route of measles?", "Inhalation"),
            ("Route of HBV?", "Inoculation"),
            ("Routes of TB?", "Inhalation, ingestion, inoculation"),
            ("Two basic factors of infection control?", "Prevent spread from hosts and remove organisms from objects"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "prin_ch07_bacterial_viral",
        "Infections of Concern: Bacteria, Herpes Group and Other Viruses",
        "12 min read",
        [
            "M. tuberculosis is highly resistant to heat and disinfectants because of its thick lipid coat (OMS Reference, p144).",
            "Legionella multiplies in dental unit water lines; flush before and after use (p144).",
            "90% of orolabial herpes is HSV-1 and 10% HSV-2; herpetic whitlow is the dental worker's risk (p144).",
            "Rubella and CMV are the hazards for nonimmune staff of child bearing age (p145).",
            "Gloves and masks protect against most of these agents (p144-p145).",
        ],
        "A painful vesicular finger in a dentist is herpetic whitlow until proven otherwise.",
        (
            ["Describe the infectious diseases of concern in dental practice and their control."],
            ["Herpetic whitlow.", "Tuberculosis and the dentist.", "Legionellosis and dental unit water.", "Rubella in dental staff."],
            ["Drug for early herpetic lesions?", "Which virus causes glandular fever?", "Disease caused by HHV-6?"],
        ),
        [
            ("Tuberculosis, Syphilis, Gonorrhea", """(`OMS Reference` [p143-p144])

| Disease | Organism | Dental relevance and protection |
|---|---|---|
| Tuberculosis | *M. tuberculosis* | Inhalation, ingestion, inoculation; two main infections seen: tuberculous cervical lymphadenitis and pulmonary infection. BCG covers dental staff; gloves and masks; treat inhalation, sedation and anesthesia equipment with high-level disinfectant. Highly resistant due to thick lipid coat |
| Syphilis | *Treponema pallidum* | Transmission in dental set up not reported (organism highly labile); gloves protect |
| Gonorrhea | *N. gonorrhoeae* | Common sexually transmitted disease; no reported dental transmission; gloves protect |"""),
            ("Legionellosis", """(`OMS Reference` [p144])

- Gram-negative bacteria in warm stagnant water; life-threatening pneumonia in the elderly.
- Most infections subclinical; a minority cause **Legionnaire's disease** (pneumonia) or **Pontiac fever** (flu-like).
- Waterborne, spread by aerosols; may spread in **dental unit water systems**, where *Legionella* multiplies when unused for days.
- Flush the water system with fresh water before and after use, especially before the first patient of the morning. Staff should know the long term risk."""),
            ("Herpes Viruses and Herpes Simplex", """(`OMS Reference` [p144])

- At least six: HSV-1, HSV-2, varicella-zoster (VZV), Epstein-Barr (EBV), cytomegalovirus (CMV), HHV-6. DNA viruses: one exposure suffices, often lifelong latency.
- **HSV is the commonest herpes virus transmitted to dental staff.**
- Primary infection: fever, malaise, cervical lymphadenopathy, ulcerative gingivostomatitis.
- Recurrence (herpes labialis): discomfort, then clusters of small vesicles that rupture and coalesce into a large ulcer.
- **90% of orolabial lesions HSV-1, 10% HSV-2.**
- **Herpetic whitlow:** painful finger infection with vesicles preceding skin breakdown and crusting, from a lesion or infected saliva.
- Immunocompromised patients (HIV, immunosuppression, cancer therapy) have more frequent, longer episodes and are a common source.
- Spread by direct contact of abraded skin or intact mucosa with lesions or secretions.
- **Acyclovir** at premonitory signs lessens symptoms, shedding and possibly recurrences. Gloves protect adequately."""),
            ("VZV, CMV, EBV, HHV-6", """(`OMS Reference` [p144-p145])

| Virus | Disease | Spread and protection |
|---|---|---|
| Varicella-zoster | Chickenpox (primary, mild, children) and shingles (reactivation from sensory ganglia, painful especially with the trigeminal ganglion) | Chickenpox is highly contagious, airborne; nonimmune staff at risk from an incubating patient; masks and gloves give some protection |
| Cytomegalovirus | Latent; serious in fetus, preterm neonates, immunocompromised; congenital CMV syndrome with encephalitis, microcephaly, mental retardation | Body fluids, especially saliva; most shedders healthy; no documented spread to dental staff; women of child bearing age take note; gloves and masks |
| Epstein-Barr | Glandular fever (infectious mononucleosis) in young adults; latent in oropharyngeal or salivary epithelium | Mainly kissing, also blood; no risk to dental staff stated; masks and gloves |
| HHV-6 | Exanthema subitum (generalized rash) | In saliva of some people; no occupational hazard reported |"""),
            ("Respiratory Viruses, Rubella, Coxsackie, HTLV-1", """(`OMS Reference` [p145])

- **Influenza, rhino and adenoviruses:** droplet spread; dental staff at risk, though little documentary evidence; masks and gloves.
- **Rubella (German measles):** Toga virus; damages the fetus (cataract, deafness, hepatosplenomegaly); at risk: nonimmune women staff of child bearing age; droplet spread; give **rubella vaccine (MMR)**.
- **Coxsackie:** hand, foot and mouth disease and herpangina; matter because they cause oral ulcers and may spread in the clinic; may be subclinical, occasionally myocarditis or encephalitis; in saliva, spread by contact or aerosol; gloves and masks.
- **HTLV-1:** RNA retrovirus (family of HIV), reported in IV drug users; role in adult T cell leukemia and tropical spastic paraparesis; blood, sexual, IV drugs; in dentistry via contaminated sharps and needle pricks."""),
        ],
        [("Chickenpox versus shingles", ["Feature", "Chickenpox", "Shingles"],
          [["Stage", "Primary", "Reactivation"], ["Age", "Mainly children", "Adults, painful"], ["Source", "Airborne", "Latent in sensory ganglia"]])],
        "a chart of viruses of dental concern sorted by inhalation versus inoculation, with the protective barrier for each.",
        [
            ("Why is TB resistant to disinfectants?", "Thick lipid coat"),
            ("Vaccine for dental staff against TB?", "BCG"),
            ("Is syphilis transmission reported in dentistry?", "No, organism is highly labile"),
            ("Two Legionella illnesses?", "Legionnaire's disease and Pontiac fever"),
            ("Commonest herpes virus transmitted to dental staff?", "Herpes simplex"),
            ("Proportion of orolabial herpes due to HSV-1?", "90 percent"),
            ("What is herpetic whitlow?", "Painful vesicular HSV infection of a finger"),
            ("Antiviral for herpes?", "Acyclovir at premonitory signs"),
            ("Primary disease of VZV?", "Chickenpox"),
            ("Disease of CMV in the newborn?", "Congenital CMV syndrome"),
            ("EBV disease?", "Infectious mononucleosis"),
            ("HHV-6 disease?", "Exanthema subitum"),
            ("Vaccine for rubella?", "MMR"),
            ("Coxsackie oral diseases?", "Hand, foot and mouth disease, herpangina"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "prin_ch07_hepatitis",
        "Hepatitis B and Hepatitis C",
        "8 min read",
        [
            "HBV is a DNA virus with an incubation period of 45 to 180 days, mean 75 days (OMS Reference, p145).",
            "HBsAg is the main indicator of active infection; HBeAg correlates with high infectivity (p145).",
            "All members of the dental team should be vaccinated against HBV (p145).",
            "HCV is an RNA virus, the major cause of non-A, non-B hepatitis (p145).",
            "About 80% of HCV infected people become persistent carriers (p146).",
        ],
        "HBeAg positive blood is the most infectious sharp injury you can meet.",
        (
            ["Describe hepatitis B infection, its serology, transmission and the precautions for the dental team."],
            ["Hepatitis B markers.", "Hepatitis C.", "Vaccination of dental personnel."],
            ["Mean incubation period of HBV?", "Which antigen indicates high infectivity?", "Is there a dental manifestation of HBV?"],
        ),
        [
            ("Hepatitis B Virus and Markers", """(`OMS Reference` [p145])

- DNA virus causing acute hepatitis; long incubation **45 to 180 days (mean 75)**.
- During acute infection and in carriers, particles from the liver circulate in blood.

| Marker | Meaning |
|---|---|
| HBsAg (surface antigen) | Main indicator of active infection (serology) |
| HBeAg (e antigen) | From core particles; continuing viral activity in liver; high infectivity |

**Screen (routine hepatitis profile):** history of multiple transfusions, IV drug abuse, chronic liver disease, chronic renal failure."""),
            ("Transmission and Prevention of HBV", """(`OMS Reference` [p145])

- Sexual intercourse, blood transfusion, contaminated needles and sharps, mother to child.
- No important dental or oral manifestations.
- **All dental team members vaccinated and the schedule maintained.** CDC: hepatitis B vaccine for all exposed staff with a booster dose after 3 years (p147).
- Seroconversion after needlestick with HBV infected blood: **6 to 30%** (p155)."""),
            ("Hepatitis C Virus", """(`OMS Reference` [p145-p146])

- RNA virus; major cause of non-A, non-B hepatitis.
- Predominantly blood-borne, like HBV; common in injecting drug users and recipients of unscreened blood.
- Acute phase usually asymptomatic; only about **10%** have overt hepatitis.
- About **80%** become persistent carriers; long term risk of cirrhosis and hepatocellular carcinoma.
- **No prophylaxis** at present; after exposure monitor liver function and anti-HCV antibodies; early interferon-alpha may help (p153)."""),
        ],
        [("Hepatitis B versus hepatitis C", ["Feature", "HBV", "HCV"],
          [["Genome", "DNA", "RNA"], ["Vaccine", "Yes", "None stated"], ["Overt acute illness", "With or without symptoms", "About 10%"], ["Prophylaxis", "Vaccine and HBIg", "None"]])],
        "a timeline of hepatitis B exposure showing incubation 45 to 180 days, the two antigens and the carrier state.",
        [
            ("Type of virus in HBV?", "DNA"),
            ("Incubation period of HBV?", "45 to 180 days, mean 75"),
            ("Main indicator of active HBV?", "HBsAg"),
            ("Marker of high infectivity?", "HBeAg"),
            ("Which patients need a hepatitis profile?", "Multiple transfusions, IV drug users, chronic liver or renal disease"),
            ("Vaccine booster interval quoted?", "After 3 years"),
            ("Type of virus in HCV?", "RNA"),
            ("Proportion of HCV with overt hepatitis?", "About 10 percent"),
            ("Proportion becoming carriers in HCV?", "About 80 percent"),
            ("Late complications of HCV?", "Cirrhosis and hepatocellular carcinoma"),
            ("Is there HCV prophylaxis?", "No"),
            ("Seroconversion risk after HBV needlestick?", "6 to 30 percent"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "prin_ch07_hiv",
        "Human Immunodeficiency Virus: Disease and Oral Manifestations",
        "12 min read",
        [
            "HIV is an RNA retrovirus affecting the T helper cells (CD4) and the central nervous system (OMS Reference, p146).",
            "Group I oral lesions: candidiasis, hairy leukoplakia, HIV gingivitis, NUG, HIV periodontitis, Kaposi's sarcoma, non-Hodgkin's lymphoma (p146).",
            "Virus survives in dried blood or secretions for several days (p146).",
            "About 30 to 40% of seropositive patients develop AIDS within 7 years (p147).",
            "Universal precautions make the known HIV status irrelevant to infection control (p147).",
        ],
        "Unexplained oral candidiasis or hairy leukoplakia should prompt you to think of HIV.",
        (
            ["Describe the HIV infection, its transmission, clinical features and oral manifestations."],
            ["Classification of oral lesions in HIV.", "Early signs of HIV disease.", "Kaposi's sarcoma."],
            ["Which cell does HIV mainly infect?", "Two commonest sites of Kaposi's sarcoma in the mouth?", "Who should be tested and how?"],
        ),
        [
            ("Virus and Transmission", """(`OMS Reference` [p146])

- RNA retrovirus infecting the immune system's major cellular component (**T helper cells**, CD4 antigen) and the CNS.
- Spread like HBV: sexual contact, blood or blood products, mother to child.
- HIV-1 and HIV-2 are very similar in spread and clinical effects; progression may be slower in HIV-2.
- An infected person produces very high virus levels (printed as "10-10 virus particles per day") and is potentially infectious for life.
- At ambient temperature the virus is protected from desiccation and may persist in dried blood or secretions for several days.
- Testing should be done with a physician and with the patient's informed consent; exposed people need more frequent oral examinations.

**Extra (not from the source):** "10-10" is a misprint of an exponent range such as 10^9 to 10^10."""),
            ("Early Signs (WHO 1990)", """(`OMS Reference` [p146])

1. Unexplained weight loss of more than 10% of body weight
2. Unexplained fever for more than 1 month
3. Unexplained chronic diarrhea
4. Shingles (herpes zoster)
5. Oral thrush (*Candida albicans*)
6. Oral hairy leukoplakia
7. Persistent generalized lymphadenopathy (PGL): enlargement for more than 3 months at several sites such as neck, axilla and groins"""),
            ("Oral Manifestations: Group I and II", """(`OMS Reference` [p146])

**Group I: strongly associated**

1. Candidiasis: erythematous, hyperplastic, pseudomembranous
2. Hairy leukoplakia
3. HIV gingivitis
4. Necrotizing ulcerative gingivitis
5. HIV periodontitis
6. Kaposi's sarcoma
7. Non-Hodgkin's lymphoma

**Group II: less commonly associated**

- Atypical ulceration (oropharyngeal)
- Idiopathic thrombocytopenic purpura
- Salivary gland disease: dry mouth from low flow; unilateral or bilateral major gland swelling
- Viral infections other than EBV: CMV, HSV, human papillomavirus (condyloma acuminatum, focal epithelial hyperplasia, verruca vulgaris), VZV (herpes zoster, varicella)"""),
            ("Oral Manifestations: Group III", """(`OMS Reference` [p146])

**Possibly associated**

- Bacterial infections other than gingivitis or periodontitis: actinomycosis, *Enterobacter cloacae*, *E. coli*, *Klebsiella pneumoniae*, *Mycobacterium avium-intracellulare*, TB
- Cat-scratch disease
- Exacerbation of apical periodontitis
- Fungal infections other than candidiasis: cryptococcosis, geotrichosis, histoplasmosis, mucormycosis
- Melanotic hyperpigmentation
- Neurologic: facial palsy, trigeminal neuralgia
- Osteomyelitis
- Sinusitis
- Submandibular cellulitis
- Squamous cell carcinoma
- Toxic cell epidermolysis (as printed)"""),
            ("Late Disease (AIDS)", """(`OMS Reference` [p147])

- About **30 to 40%** of seropositives develop AIDS within 7 years; it appears when the immune system is severely damaged: **opportunistic infections** and **certain tumors**.

| Organ | Signs of opportunistic infection |
|---|---|
| Lungs | Cough, shortness of breath, chest pain |
| Gastrointestinal | Dysphagia, nausea, vomiting, abdominal pain, severe weight loss (malabsorption), chronic severe diarrhea |
| Brain | Headache, impaired mental function, fits, peripheral and central paralysis, incoordination, coma, visual defects |
| Skin and mucosa | Perioral and oral ulceration; genital and perianal ulceration |

**Kaposi's sarcoma:** generalized form often with AIDS (about 15% of AIDS patients in Africa); purple or red-brown plaques or nodules on skin and mucosa (mouth, lungs, gut); erythematous or violaceous macules or swellings, with or without ulcer; mainly **palate or gingiva**.

**Lymphoma:** risk about 100 times normal; usually non-Hodgkin's; firm, elastic, reddish or purplish swelling; commonest sites gingiva and palate.

- With universal precautions, infection control does not change for a known HBV or HIV history; refer for serology only if it helps management."""),
        ],
        [("Group I, II, III oral lesions of HIV", ["Group", "Association", "Example"],
          [["I", "Strong", "Candidiasis, hairy leukoplakia, Kaposi"], ["II", "Less common", "Atypical ulcer, ITP, salivary disease"], ["III", "Possible", "Actinomycosis, facial palsy, SCC"]])],
        "a three tier pyramid of the oral lesions of HIV, with Group I at the top and examples in each tier.",
        [
            ("Type of virus in HIV?", "RNA retrovirus"),
            ("Main target cells?", "T helper (CD4) cells and the CNS"),
            ("Weight loss considered significant?", "More than 10 percent of body weight"),
            ("Duration of unexplained fever?", "More than 1 month"),
            ("What is PGL?", "Lymph node enlargement over 3 months at several sites"),
            ("Name three Group I lesions.", "Candidiasis, hairy leukoplakia, Kaposi's sarcoma"),
            ("Is facial palsy Group I?", "No, Group III"),
            ("Is atypical ulceration Group I?", "No, Group II"),
            ("Time for 30 to 40 percent to develop AIDS?", "7 years"),
            ("Common sites of oral Kaposi's sarcoma?", "Palate and gingiva"),
            ("Lymphoma risk in AIDS?", "About 100 times normal"),
            ("Survival of HIV in dried blood?", "Several days"),
            ("What is needed before HIV testing?", "Informed consent, with a physician"),
        ],
    ),
]
