# -*- coding: utf-8 -*-
"""Chapter 8: Antimicrobial Therapy, part A (OMS Reference, PDF pages 159-166)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_A = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "prin_ch08_terms_classification",
        "Antimicrobials: Definitions, Classification and Mechanisms of Action",
        "9 min read",
        [
            "An antibiotic is produced by a microorganism and inhibits or kills others in dilute solution (OMS Reference, p159).",
            "A chemotherapeutic agent is made entirely by chemical synthesis, such as sulfonamides and trimethoprim (p159).",
            "Antibiotics are classified by source, family, spectrum, effect, Gram action and body system (p159).",
            "Bacteriostatic: erythromycin, tetracycline, sulfonamide; bactericidal: penicillins, cephalosporins (p159).",
            "Six mechanisms of action: cell wall, membrane, protein, genetic information, antimetabolite, viral enzyme (p160).",
        ],
        "Name the mechanism and you can predict both the combination and the resistance.",
        (
            ["Define antibiotic. Classify antimicrobial agents and describe their mechanisms of action."],
            ["Bacteriostatic and bactericidal drugs.", "Mechanisms of action of antimicrobials.", "Factors determining efficacy of antimicrobials."],
            ["Define chemotherapeutic agent.", "Name two cell wall inhibitors.", "Which antibiotics act by inhibiting protein synthesis?"],
        ),
        [
            ("Definitions", """(`OMS Reference` [p159])

Antimicrobial agents include antibacterial, antiviral and antifungal agents.

**Antibiotic**

> "An antibiotic is a chemical substance produced by a microorganism, which has the capacity, in dilute solutions, to inhibit the growth of or kill other organisms."

**Chemotherapeutic agent**

> "A chemotherapeutic agent is a drug, which is manufactured entirely by chemical synthesis, e.g. sulfonamide, trimethoprim and many of antitubercular drugs."

The term chemotherapy is now also used for drug treatment of malignant neoplasms."""),
            ("Classification", """(`OMS Reference` [p159])

| Basis | Groups |
|---|---|
| Preparation | Natural, from fungi etc. (penicillins, cephalosporins, erythromycin, tetracycline, chloramphenicol, aminoglycosides); synthetic (sulfonamides) |
| Family | Penicillins, cephalosporins, sulfonamides, tetracyclines, aminoglycosides, macrolides |
| Spectrum | Narrow (penicillins); broad (ampicillins, tetracyclines) |
| Effect | Bacteriostatic (erythromycin, tetracycline, sulfonamide); bactericidal (penicillins, cephalosporins) |
| Gram-positive action | Penicillins, cephalosporins, erythromycin, bactrim, tetracycline, gentamycin |
| Gram-negative action | Penicillin acts on gonococci |
| Urinary system | Nalidixic acid (kidney and bladder); Furadantin (bladder) |
| Skin | Neomycin, bacitracin, polymyxin |
| Local | Neomycin, streptomycin |"""),
            ("Factors Determining Efficiency (Table 8.1)", """(`OMS Reference` [p159])

1. Host defense
2. Source of infection
3. Tissue(s) affected
4. Margin of safety
5. Bacterial susceptibility or resistance to the agent"""),
            ("Mechanisms of Action (Table 8.2)", """(`OMS Reference` [p160])

| No. | Action | Agents |
|---|---|---|
| 1 | Inhibition of cell wall synthesis | Penicillins, cephalosporins, bacitracin, vancomycin |
| 2 | Inhibition of the cytoplasmic membrane | Polymyxin, colistin, polyene antifungals |
| 3 | Inhibition of protein synthesis and ribosome function | Aminoglycosides, tetracyclines, chloramphenicol, macrolides, lincomycin |
| 4 | Interference with transcription or translation of genetic information | Quinolones, metronidazole |
| 5 | Antimetabolite action | Sulfonamides, trimethoprim |
| 6 | Binding viral enzymes essential for DNA synthesis | Vidarabine, acyclovir |"""),
        ],
        [("Antibiotic versus chemotherapeutic agent", ["Feature", "Antibiotic", "Chemotherapeutic agent"],
          [["Source", "Produced by a microorganism", "Wholly synthetic"], ["Examples", "Penicillin, erythromycin", "Sulfonamide, trimethoprim"]])],
        "a bacterial cell with six arrows showing the sites of action: wall, membrane, ribosome, DNA, folate pathway and viral enzyme.",
        [
            ("Define antibiotic.", "Substance made by a microorganism that in dilute solution inhibits or kills other organisms"),
            ("Define chemotherapeutic agent.", "Drug made entirely by chemical synthesis"),
            ("Two synthetic antimicrobials?", "Sulfonamide and trimethoprim"),
            ("A narrow spectrum drug?", "Penicillin"),
            ("Two broad spectrum drugs?", "Ampicillin and tetracycline"),
            ("Is erythromycin bactericidal or static?", "Bacteriostatic"),
            ("Is cephalosporin cidal?", "Yes, bactericidal"),
            ("Cell wall inhibitors?", "Penicillins, cephalosporins, bacitracin, vancomycin"),
            ("How do quinolones act?", "Interfere with genetic information"),
            ("How do sulfonamides act?", "Antimetabolite"),
            ("Which drugs disrupt the membrane?", "Polymyxin, colistin, polyenes"),
            ("Name two factors determining efficiency.", "Host defense and bacterial susceptibility"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "prin_ch08_selection",
        "Principles of Antibiotic Therapy: Selection of the Drug",
        "11 min read",
        [
            "Confirm a susceptible infection; never use antibiotics as nonspecific antipyretics (OMS Reference, p160).",
            "Take pus, saliva, blood and urine for culture and sensitivity whenever possible (p160).",
            "Safe in pregnancy: penicillins, cephalosporins, erythromycin (not estolate), lincomycin, clindamycin, azithromycin, probably short-term sulfonamides (p160).",
            "Bactericidal drugs are essential in infective endocarditis and immunocompromise (p160).",
            "Narrow spectrum drugs lower the risk of superinfection (p160).",
        ],
        "Antimicrobial therapy never replaces removal of the source.",
        (
            ["Discuss the principles of antibiotic therapy in oral surgery."],
            ["Selection of antibiotics.", "Antibiotics in pregnancy.", "Renal and non-renal excretion of antimicrobials."],
            ["Antibiotic of choice for penicillin resistant staphylococcal osteomyelitis?", "Which drug is avoided in infants?", "When is a bactericidal drug essential?"],
        ),
        [
            ("Diagnosis and Culture", """(`OMS Reference` [p160])

- **Clinical evaluation and diagnosis:** make sure the infection is due to organisms susceptible to available drugs. Using antibiotics as nonspecific antipyretics is disapproved.
- **Culture and sensitivity:** sample pus, saliva, blood, urine whenever possible; culture and test against a range of antibiotics. Success depends on the organism and its sensitivity; for example, penicillin resistant *Staphylococcus aureus* osteomyelitis may be treated with **flucloxacillin or a cephalosporin**."""),
            ("Patient Factors", """(`OMS Reference` [p160])

- **Age:** chloramphenicol can be seriously toxic in infants; do not use.
- **Pregnancy and neonatal period:** many drugs cross the placenta; use only when really necessary. Safe: penicillins, cephalosporins, erythromycin (**except estolate, hepatotoxic**), lincomycin, clindamycin, azithromycin and probably short-term sulfonamides.
- **Severity:** generally treat established orofacial infections. Empirically a bacteriostatic agent should be used; severe infections may need a combination with wider spectrum.
- **Allergy history:** review previous allergic and toxic reactions; use an alternative if allergic."""),
            ("Drug Factors", """(`OMS Reference` [p160])

- **Nature:** bactericidal preferred but not essential; **essential in infective endocarditis and immunocompromised patients**.
- **Resistance:** if staphylococci are penicillin resistant, give an alternative.
- **Toxicity:** generally safe but warn of side effects; risk rises with hepatic or renal damage.
- **Cost:** newer drugs are usually dearer but not necessarily better.
- **Narrow spectrum:** lower risk of superinfection by resistant organisms."""),
            ("Clearance of Drugs (Table 8.3)", """(`OMS Reference` [p160])

| Renal excretion | Non-renal excretion |
|---|---|
| Penicillins | Erythromycin |
| Cephalosporins (except cefoperazone) | Doxycycline, chloramphenicol |
| Fluoroquinolones | |
| Aminoglycosides | |
| Amphotericin B | |"""),
        ],
        [("Renal versus hepatic elimination", ["Feature", "Renal", "Hepatic"],
          [["Examples", "Aminoglycosides, vancomycin", "Erythromycin, doxycycline"], ["In renal failure", "Change drug or reduce dose", "Usually normal dose"]])],
        "a decision chart for choosing an antibiotic: diagnosis, culture, age and pregnancy, severity, allergy, organ function, cost and spectrum.",
        [
            ("Should antibiotics be used as antipyretics?", "No"),
            ("Samples for culture?", "Pus, saliva, blood, urine"),
            ("Drug for penicillin resistant staphylococcal osteomyelitis?", "Flucloxacillin or cephalosporin"),
            ("Drug to avoid in infants?", "Chloramphenicol"),
            ("Which erythromycin salt to avoid in pregnancy?", "Estolate"),
            ("Is azithromycin safe in pregnancy?", "Yes, as listed"),
            ("Is clindamycin safe in pregnancy?", "Yes, as listed"),
            ("When are bactericidal drugs essential?", "Infective endocarditis and immunocompromise"),
            ("Two routes of drug clearance?", "Renal and non-renal"),
            ("Cephalosporin not cleared renally?", "Cefoperazone"),
            ("Benefit of narrow spectrum?", "Less superinfection"),
            ("Two parts of the allergy history?", "Previous allergic and toxic reactions"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "prin_ch08_combinations_dosing",
        "Combinations, Prophylaxis, Dosage, Duration and Orofacial Organisms",
        "14 min read",
        [
            "Routine combination of 2 to 3 antimicrobials is not recommended (OMS Reference, p161).",
            "A bacteriostatic drug added to a bactericidal one may antagonize it (p161).",
            "Courses run at least 4 to 5 days, judged at 48 to 72 hours, continued 48 to 72 hours after resolution (p162).",
            "All sources of infection must be dealt with: extraction or endodontics, drainage, removal of sequestra (p161).",
            "Septicemia and Ludwig's angina are treated empirically, then reviewed with culture results (p162).",
        ],
        "Do not switch antibiotics before 48 to 72 hours unless there is a reason to.",
        (
            ["Discuss antimicrobial combinations, prophylaxis and principles of administration."],
            ["Indications and risks of antibiotic combinations.", "Antimicrobial prophylaxis.", "Organisms in orofacial infections."],
            ["Which combination is antagonistic?", "How does clavulanic acid help ampicillin?", "Minimum duration of a course?"],
        ),
        [
            ("Why and When to Combine", """(`OMS Reference` [p161])

1. Additive or synergistic effect against an organism
2. Mixed infections with different sensitivities
3. Delay development of resistance
4. Reduce adverse reactions by lowering the dose of each drug
5. Severe infection, poor defence and difficult diagnosis (then narrow once diagnosed)
6. Reduce superinfection: tetracycline with an antifungal against *Monilia*
7. Reduce cost: co-trimoxazole can be cheaper than amoxicillin or a cephalosporin"""),
            ("Interactions Between Drug Classes", """(`OMS Reference` [p161])

| Combination | Result |
|---|---|
| Bacteriostatic added to bactericidal | **Antagonism** if bacteria highly sensitive to the cidal drug; **additive** if relatively resistant to the static drug (e.g. penicillin with chlortetracycline is antagonistic) |
| Two bacteriostatics | May be additive, sometimes synergistic (sulfamethoxazole plus trimethoprim) |
| Two bactericidals | May be synergistic, especially with different mechanisms: penicillin plus aminoglycoside against susceptible *E. coli*, *Klebsiella*, *Proteus*, *Pseudomonas* (penicillin helps the aminoglycoside enter) |
| Ampicillin plus clavulanic acid | Synergy: clavulanic acid inhibits beta-lactamase |

**Risks:** superinfection by resistant organisms, multiple drug resistance, more adverse reactions, false security leading to incomplete evaluation, higher cost.

Do not combine unless sensitivity testing documents it and antagonism is excluded."""),
            ("Prophylaxis and Resistance", """(`OMS Reference` [p161])

**Indications**

- Preventing endocarditis after minor surgery or extraction
- Compound musculoskeletal injury, penetrating wounds, skull injuries, rhinorrhea and otorrhea
- Deep punctured wounds at high risk

- Routine prophylaxis for minor surgery is **not** necessary: indiscriminate use causes allergy, resistance and superinfection.
- Short prophylaxis is more likely to succeed; prolonged therapy breeds resistance.
- Successful prophylaxis needs pathogens sensitive to the drug (p162).

**Bacterial resistance:** natural or acquired."""),
            ("Removal of the Source", """(`OMS Reference` [p161-p162])

- Antimicrobials are **not a substitute for surgery**.
- Extract or endodontically treat the offending tooth; drain pus; remove foreign bodies and infected nonvital tissue such as sequestra.
- Empirical prescribing in outpatients and emergencies such as **septicemia or Ludwig's angina**; review as soon as culture and sensitivity return.
- Collaborate with the bacteriologist, especially in severe infection."""),
            ("Dosage, Duration and Route", """(`OMS Reference` [p162])

**Dosage:** concentration at the site must exceed that required to inhibit the organism.

- Renal failure: renally excreted drugs may need change or dose reduction (aminoglycosides, vancomycin); hepatically cleared drugs (erythromycin) usually normal dose.
- Severe infection: a loading or large initial dose is useful.

**Duration**

- At least **4 to 5 days**; longer in severe infection.
- Do not change before **48 to 72 hours** of assessment.
- After resolution, continue for **48 to 72 hours**.

**Route:** oral drugs must be acid stable and absorbed (penicillin V, amoxicillin)."""),
            ("Organisms in Orofacial Infections (Table 8.4)", """(`OMS Reference` [p162])

| Dental caries | Periodontal disease | Apical abscess | Other |
|---|---|---|---|
| *Strep. mutans* group (crown caries) | *Porphyromonas gingivalis* (adult periodontitis) | Streptococci species | *A. israelii* (actinomycosis) |
| *Strep. salivarius* (root caries) | *Prevotella intermedia* (severe gingivitis) | *Strep. intermedius*, *angiosus*, *constellatus* | *C. albicans* (candidiasis) |
| *Actinomyces* species (root caries) | *Fusobacterium* (ANUG) | *Bacteroides* species | |
| Lactobacilli | *Actinobacillus actinomycetemcomitans* (juvenile periodontitis) | | |
| | *Borrelia vincenti* | | |

The table lists organisms and conditions in columns; the pairing by row (for example rapidly progressing periodontitis, listed with *P. gingivalis*) is as printed."""),
        ],
        [("Antagonism versus synergy", ["Feature", "Antagonism", "Synergy"],
          [["Typical pair", "Static plus cidal drug", "Two cidal drugs of different mechanism"], ["Example", "Penicillin with chlortetracycline", "Penicillin with aminoglycoside"]])],
        "a time line of an antibiotic course: start, review at 48 to 72 hours, 4 to 5 days minimum, 48 to 72 hours after resolution.",
        [
            ("Is routine combination recommended?", "No"),
            ("Result of penicillin with chlortetracycline?", "Antagonism"),
            ("Synergistic static combination?", "Sulfamethoxazole and trimethoprim"),
            ("Why does penicillin help aminoglycosides?", "It lets them enter the cell wall"),
            ("Role of clavulanic acid?", "Inhibits beta-lactamase"),
            ("Why add an antifungal to tetracycline?", "To prevent Monilia superinfection"),
            ("Minimum antibiotic course?", "4 to 5 days"),
            ("When to judge effectiveness?", "After 48 to 72 hours"),
            ("How long after resolution?", "48 to 72 hours more"),
            ("Is prophylaxis needed for routine minor surgery?", "No"),
            ("Two emergencies treated empirically?", "Septicemia and Ludwig's angina"),
            ("Organism of juvenile periodontitis in the table?", "Actinobacillus actinomycetemcomitans"),
            ("Caries organism group?", "Streptococcus mutans"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "prin_ch08_penicillins",
        "Beta-lactam Antibiotics: Penicillins",
        "14 min read",
        [
            "Beta-lactams inhibit cell wall synthesis, mainly in the growth phase (OMS Reference, p162).",
            "Penicillin was discovered in 1929, trials 1940, from Penicillium notatum (p163).",
            "Allergy is the commonest side effect; anaphylaxis is life threatening (p163-p164).",
            "Clavulanic acid from Streptomyces clavuligerus inhibits beta-lactamase (p163).",
            "First choice antibiotic in pregnancy is amoxicillin (p164).",
        ],
        "Keep any patient on parenteral penicillin, or over 1 g orally, under watch for 30 minutes.",
        (
            ["Describe the penicillins: classification, administration, adverse effects and precautions."],
            ["Classification of penicillins.", "Penicillin anaphylaxis.", "Amoxicillin with clavulanic acid."],
            ["How many IU equal 250 mg penicillin?", "Which penicillin is preferred in lactation?", "Effect of atropine on oral absorption?"],
        ),
        [
            ("Beta-lactam Group", """(`OMS Reference` [p162-p163])

- Members: penicillins, semisynthetic penicillins, cephalosporins.
- **Structure:** nucleus of two fused rings, one the **beta-lactam ring**.
- **Activity:** inhibit cell wall synthesis; effective mainly while walls are being made.
- **Resistance:** bacterial beta-lactamase (penicillinase) destroys the ring; cephalosporins are generally more resistant to it.
- **Toxicity:** allergy; allergy to one penicillin likely extends to others.
- **Excretion:** unchanged through the kidneys."""),
            ("History and Classification", """(`OMS Reference` [p163])

- Discovered **1929**; clinical trials **1940**; from the mould *Penicillium notatum*; the first antibiotic and "still the best".

| Group | Members |
|---|---|
| Natural | Crystalline penicillin (penicillin G), phenoxymethyl penicillin (penicillin V) |
| Semisynthetic, short-acting | Ampicillin, amoxicillin, amoxicillin with clavulanic acid, piperacillin, methicillin (stable to gastric acid and resistant to beta-lactamase as printed) |
| Long-acting | Procaine penicillin, fortified procaine penicillin, benzathine penicillin |

- Procaine gives sustained release with effective levels for **24 hours**."""),
            ("Administration", """(`OMS Reference` [p163])

- Oral route is safest and commonest. IM injections only where emergencies can be handled; IV use requires hospitalization.
- After parenteral doses or oral doses over **1 g**, observe for at least **30 minutes**.
- IV gives much higher serum levels and a broader bactericidal spectrum.
- Oral penicillin G levels are unreliable and it is no longer given that way.
- Penicillin V and ampicillin: take at least **1 hour before or 3 hours after meals**.
- Amoxicillin: independent of food.
- Atropine-like premedication makes oral absorption unreliable: use parenteral route.
- Continue at least **4 to 5 days** to prevent reinfection or recurrence."""),
            ("Clavulanic Acid and Units", """(`OMS Reference` [p163])

- From *Streptomyces clavuligerus*; inhibits beta-lactamase; with amoxicillin widens the spectrum to beta-lactamase producers (staphylococci, nonhemolytic streptococci including *S. faecalis*, *Haemophilus*, *E. coli*, *Klebsiella*, *Proteus*).
- Potency standardized in 1944 on crystalline sodium penicillin G, in international units.
- **250 mg penicillin is about 400,000 IU.**"""),
            ("Adverse Effects", """(`OMS Reference` [p163-p164])

- Remarkably non-toxic even in large long courses.
- Hypersensitivity: allergy, anaphylaxis; possible cross allergy to other penicillins and some cephalosporins.
- Superinfection risk as with all antibiotics.
- **Allergy** (commonest): rashes, dermatitis, serum sickness; withdraw and give antihistamines.

**Anaphylaxis:** sudden, life threatening: coughing, tonic spasms, gasping, cyanosis, weak pulse, rapid fall in blood pressure."""),
            ("Special Situations", """(`OMS Reference` [p164])

| Situation | Advice |
|---|---|
| Pregnancy | Absolute safety not established; use only for a susceptible infection; **amoxicillin first choice** |
| Lactation | Appears in milk at levels similar to serum; **phenoxymethyl penicillin** preferred (lower in milk) |
| Oral contraceptives | Penicillin may make them ineffective; ampicillin did not in limited cases |"""),
        ],
        [("Penicillin G versus penicillin V", ["Feature", "Penicillin G", "Penicillin V"],
          [["Oral", "Unreliable, not given", "Well absorbed"], ["Food", "Not applicable", "1 hour before or 3 hours after"]])],
        "the beta-lactam nucleus as two fused rings, with the site attacked by beta-lactamase and the clavulanic acid block.",
        [
            ("Which ring defines the group?", "Beta-lactam ring"),
            ("Mechanism of beta-lactams?", "Inhibit cell wall synthesis"),
            ("Year of discovery of penicillin?", "1929"),
            ("Source mould?", "Penicillium notatum"),
            ("Two natural penicillins?", "Penicillin G and V"),
            ("Two long-acting penicillins?", "Procaine and benzathine"),
            ("IU in 250 mg penicillin?", "About 400,000"),
            ("Observation time after parenteral penicillin?", "30 minutes"),
            ("Drug that inhibits beta-lactamase?", "Clavulanic acid"),
            ("Source of clavulanic acid?", "Streptomyces clavuligerus"),
            ("Commonest side effect?", "Allergy"),
            ("Signs of anaphylaxis?", "Cough, gasping, cyanosis, weak pulse, falling pressure"),
            ("First choice in pregnancy?", "Amoxicillin"),
            ("Preferred in lactation?", "Phenoxymethyl penicillin"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "prin_ch08_cephalosporins",
        "Cephalosporins",
        "9 min read",
        [
            "Cephalosporins are bactericidal cell wall inhibitors with a structure like penicillin but another source (OMS Reference, p164).",
            "Not to be used with bacteriostatic protein synthesis inhibitors (p164).",
            "An alternative when penicillin is contraindicated, including endocarditis prophylaxis (p164).",
            "Grouped into generations by spectrum; third generation is stronger against Enterobacteriaceae (p164).",
            "Table 8.5 lists cefazolin and cephalexin in the first generation and ceftriaxone in the third (p165).",
        ],
        "Cross allergy with penicillin is possible: ask about penicillin reactions first.",
        (
            ["Describe the cephalosporins with their classification."],
            ["Generations of cephalosporins.", "Cephalosporins as an alternative to penicillin."],
            ["Mode of action of cephalosporins?", "Name a fourth generation drug.", "Which drugs are cephamycins?"],
        ),
        [
            ("Mode of Action and Uses", """(`OMS Reference` [p164])

- Bactericidal: inhibit cell wall synthesis in growing bacteria.
- Do not combine with bacteriostatic protein synthesis inhibitors (tetracycline, erythromycin, lincomycin).
- Effective against most staphylococci and streptococci except some *S. faecalis*.
- Alternative when penicillin is contraindicated; bactericidal, so an option for infective endocarditis prophylaxis.

**Note:** the text first says except some *S. faecalis*, then says effective against most division III streptococci (enterococci). Both are on p164."""),
            ("Generations as Described", """(`OMS Reference` [p164])

| Generation | Spectrum | Named examples |
|---|---|---|
| First | Gram-positive, most cocci except enterococci; MRSA and *S. epidermidis* printed in the same sentence; also *E. coli*, *Klebsiella pneumoniae*, *Proteus mirabilis* | Cephalothin, cephalexin |
| Second | Greater activity against Gram-positives than first (as printed) | Cefotaxime (as printed) |
| Third | Less Gram-positive activity than first, more against Enterobacteriaceae including beta-lactamase producers | |

**Extra (not from the source):** cefotaxime is a third generation drug (the book's own Table 8.5 says so). Usually MRSA is not covered by first generation cephalosporins; the printed sentence is garbled."""),
            ("Generation Table (Table 8.5)", """(`OMS Reference` [p165])

| Generation | Drugs |
|---|---|
| First | Cefacetrile, cefadroxil, cefalexin, cefaloridine, cefalotin, cefapirin, cefatrizine, cefazedone, cefazolin, cefradine, cefroxadine, ceftezole |
| Second | Cefaclor, cefamandole, cefmetazole**, cefminox**, cefonicid, ceforanide, cefotetan**, cefotiam, cefoxitin**, cefprozil, cefuroxime, loracarbef |
| Third | Cefdinir, cefditoren*, cefetamet pivoxil, cefixime, cefmenoxime, cefodizime, cefoperazone, cefotaxime, cetpimizole, cefpiramide, cefpodoxime, cefsulodin, ceftazidime, ceftibuten, ceftizoxime, ceftriaxone, latamoxef |
| Fourth | Cefditoren*, cefepime, cefpirome |

(&ast;) Cefditoren has many characteristics of both third and fourth generations.

(&ast;&ast;) Cephamycins: more resistant to Gram-negative beta-lactamases than true second generation drugs."""),
        ],
        [("First versus third generation", ["Feature", "First", "Third"],
          [["Gram-positive", "Good", "Less"], ["Enterobacteriaceae", "Limited", "More, including beta-lactamase producers"]])],
        "a four step ladder of generations with two drugs on each step and the direction of Gram-negative activity.",
        [
            ("Mode of action of cephalosporins?", "Inhibit cell wall synthesis, bactericidal"),
            ("Should they be given with tetracycline?", "No"),
            ("Use when penicillin is contraindicated?", "Yes, as an alternative"),
            ("Two first generation drugs?", "Cephalexin and cefazolin"),
            ("Two second generation drugs?", "Cefuroxime and cefaclor"),
            ("Two third generation drugs?", "Ceftriaxone and cefotaxime"),
            ("Two fourth generation drugs?", "Cefepime and cefpirome"),
            ("What are cephamycins?", "Cefmetazole, cefminox, cefotetan, cefoxitin group"),
            ("Which generations is cefditoren?", "Third and fourth characteristics"),
            ("Third generation against Gram-positives?", "Less than first"),
            ("Alternative drug for endocarditis prophylaxis?", "Cephalosporin"),
            ("Source structure?", "Similar to penicillin but different source"),
        ],
    ),
]
