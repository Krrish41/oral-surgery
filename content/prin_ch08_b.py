# -*- coding: utf-8 -*-
"""Chapter 8: Antimicrobial Therapy, part B (OMS Reference, PDF pages 164-172)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_B = [
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "prin_ch08_tetracyclines",
        "Tetracyclines",
        "16 min read",
        [
            "Broad spectrum, primarily bacteriostatic; bind the 30S ribosomal subunit (OMS Reference, p166).",
            "Chelate calcium and stain developing teeth and bone (p166-p168).",
            "Inactivated by calcium (milk), aluminium, iron, zinc and antacids (p167).",
            "Commonest antibiotic cause of superinfection (p167).",
            "Avoid in pregnancy, lactation and children (stated as under 8 and up to 12 years) (p167-p168).",
        ],
        "Never give tetracycline with milk or antacids, and never to a child or pregnant woman.",
        (
            ["Describe the tetracyclines: classification, mechanism, spectrum, uses and adverse effects."],
            ["Adverse effects of tetracyclines.", "Tetracycline and teeth.", "Tetracycline labeling of bone."],
            ["Ribosomal subunit blocked by tetracycline?", "Which tetracyclines are safe to take with food?", "Who first described tetracyclines?"],
        ),
        [
            ("History and Classification", """(`OMS Reference` [p164-p166])

- Natural products discovered by **Benjamin Minge Duggar**; world's first tetracycline, aureomycin, discovered 1945, first described and introduced 1948 as **chlortetracycline** (golden colonies of *Streptomyces aureofaciens*); then oxytetracycline and tetracycline.
- Unlike penicillin and streptomycin they were orally active and broad spectrum.
- Slightly bitter, weakly water soluble solids; hydrochlorides more soluble; aqueous solutions unstable; later ones more lipid soluble and potent.

| Basis | Groups |
|---|---|
| Chronology | Group I: tetracycline, chlortetracycline, oxytetracycline. Group II: demeclocycline, methacycline, lymecycline. Group III: doxycycline, minocycline |
| Occurrence | Natural: tetracycline, chlortetracycline, oxytetracycline, demeclocycline. Semisynthetic: doxycycline, minocycline, meclocycline, lymecycline, methacycline, rolitetracycline |"""),
            ("Mechanism and Resistance", """(`OMS Reference` [p166])

- Primarily bacteriostatic: bind the **30S** subunit, block attachment of charged aminoacyl tRNA to the mRNA-ribosome complex, stopping peptide chain growth; reversible on withdrawal.
- Susceptible cells concentrate the drug; resistant cells do not transport it in or pump it out (often plasmid controlled). Mammalian cells do not concentrate it.
- Three resistance types: **efflux, ribosomal protection, drug modification**."""),
            ("Spectrum", """(`OMS Reference` [p166])

Practically all pathogens except fungi and viruses (as printed, although *C. albicans* is in the list):

- Gram-positive and Gram-negative bacteria
- Spirochetes including *T. pallidum*
- Mycoplasmas and *M. pneumoniae*
- Rickettsiae
- *C. albicans*
- *Chlamydia trachomatis*
- *Borrelia recurrentis*
- *Yersinia pestis*, *Vibrio cholerae*, *Campylobacter fetus*, *Brucella*
- *S. pneumoniae*, *N. gonorrhoeae*"""),
            ("Pharmacokinetics", """(`OMS Reference` [p166])

- Early tetracyclines incompletely absorbed, better on an empty stomach; **doxycycline and minocycline completely absorbed irrespective of food**.
- Stable insoluble chelates with calcium, magnesium, iron; incorporated into forming bone and teeth as tetracycline-calcium orthophosphate, giving yellow teeth.
- Widely distributed; concentrated in liver and spleen; bind connective tissue of bone and teeth and mitochondria; CSF level one quarter of plasma.
- Mostly urinary excretion; reduce dose in renal failure **except doxycycline**.
- Cross placenta and into milk."""),
            ("Indications", """(`OMS Reference` [p166-p167])

- First line: Rocky Mountain spotted fever, Q fever, psittacosis, lymphogranuloma venereum, eradicating meningococcal nasal carriage.
- Used in the 1992 plague outbreak in India; doxycycline for malaria chemoprophylaxis in travellers.

**Other uses**

- Bone growth marker: labeled bone fluoresces; growth over about 21 days; in **double labeling** a second dose 11 to 14 days after the first allows the bone formed between to be measured.
- Wildlife bait biomarker; transcriptional activation in genetic engineering; ulcers from bacterial infection; regression of advanced leukemia in mice (Harvard)."""),
            ("Cautions and Side Effects", """(`OMS Reference` [p167-p168])

- Stain developing teeth, even when taken by the mother; permanent yellow-grey-brown discolouration when taken in infancy and childhood.
- Inactivated by calcium (milk, yogurt, dairy), aluminium, iron, zinc (indigestion remedies), antacids and heartburn medicines.
- Skin photosensitivity; drug induced lupus and hepatitis; microvesicular fatty liver; tinnitus; displace methotrexate from protein binding; breathing problems and anaphylaxis.
- Allergy: rashes, urticaria, pruritus.
- Gut: epigastric pain, nausea, vomiting, diarrhea.
- **Superinfection:** commonest antibiotic cause (suppress normal flora).
- Antianabolic effect (printed as "anabolic"): large long doses raise urinary nitrogen and amino acid loss, leading to weight loss.
- Kidney: aggravate azotemia in renal impairment.
- Teeth and bone: yellow stain, defective enamel, hypoplasia, pigmentation, more caries.
- Benign intracranial hypertension in infants: bulging anterior fontanelle, headache, photophobia, papilledema.
- IV: thrombosis or thrombophlebitis; may disturb coagulation (calcium chelation), especially with bleeding tendency.
- FDA added tetracycline to the Adverse Event Reporting System in 2010 over possible Stevens-Johnson syndrome, toxic epidermal necrolysis and erythema multiforme.

**Age limits as printed:** avoid during tooth development up to **8 years** (p166-p167) and avoid in infants and children up to **12 years** (p167-p168)."""),
            ("Administration and Preparations", """(`OMS Reference` [p167])

- Capsules, half an hour before or 2 hours after food. Oral suspension and dry syrup are banned in India. Not for IM (very painful, poor absorption); slow IV only in severe cases.

| Drug | Preparation |
|---|---|
| Oxytetracycline | Terramycin 250, 500 mg |
| Tetracycline | Achromycin, hostacycline, resteclin 250, 500 mg |
| Demeclocycline | Ledermycin 150, 300 mg |
| Doxycycline | Tetradox, biodoxi, doxt, novadox 100 mg |
| Minocycline | Cynomycin 50, 100 mg |"""),
        ],
        [("Doxycycline versus tetracycline", ["Feature", "Doxycycline", "Tetracycline"],
          [["Food", "Absorption unaffected", "Better on empty stomach"], ["Renal failure", "No dose change", "Reduce dose"]])],
        "a ribosome with its 30S subunit blocked, and a tooth bud showing where tetracycline chelates calcium.",
        [
            ("Mechanism of tetracyclines?", "Bind 30S subunit and block protein synthesis"),
            ("Static or cidal?", "Bacteriostatic"),
            ("Who discovered tetracyclines?", "Benjamin Minge Duggar"),
            ("First tetracycline?", "Chlortetracycline (aureomycin), 1948"),
            ("Two tetracyclines absorbed irrespective of food?", "Doxycycline and minocycline"),
            ("Which needs no renal dose reduction?", "Doxycycline"),
            ("Why avoid milk?", "Calcium inactivates the drug"),
            ("Effect on teeth?", "Yellow-grey-brown staining and hypoplasia"),
            ("Commonest antibiotic causing superinfection?", "Tetracycline"),
            ("CSF level?", "One quarter of plasma"),
            ("Three resistance mechanisms?", "Efflux, ribosomal protection, modification"),
            ("Use in bone biology?", "Fluorescent double labeling"),
            ("Which routes are unsuitable?", "IM injection"),
            ("Dose timing with food?", "Half an hour before or 2 hours after"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "prin_ch08_erythromycin",
        "Erythromycin and the Macrolides",
        "10 min read",
        [
            "Principal macrolide; others are azithromycin and roxithromycin (OMS Reference, p168).",
            "Generally bacteriostatic protein synthesis inhibitor (p168).",
            "Estolate is linked to cholestatic hepatitis in adults (p168).",
            "Excreted in bile; about a quarter through the kidneys (p168).",
            "Dangerous interactions: astemizole, terfenadine, theophylline, carbamazepine, warfarin, midazolam, triazolam (p168-p169).",
        ],
        "Before prescribing erythromycin, check the drug chart for antihistamines and warfarin.",
        (
            ["Describe erythromycin: spectrum, preparations, adverse effects and interactions."],
            ["Drug interactions of erythromycin.", "Macrolide antibiotics."],
            ["Which salt causes cholestatic hepatitis?", "IV preparation of erythromycin?", "Is it teratogenic?"],
        ),
        [
            ("Spectrum and Action", """(`OMS Reference` [p168])

- Broad spectrum: most Gram-positive cocci, many penicillinase resistant staphylococci and *S. aureus*, many Gram-negatives of dental infections.
- Generally bacteriostatic, sometimes bactericidal; inhibits protein synthesis."""),
            ("Preparations and Kinetics", """(`OMS Reference` [p168])

| Form | Preparation |
|---|---|
| Oral | Stearate (acid labile, less readily absorbed than estolate as printed) or estolate (well absorbed; cholestatic hepatitis in adults) |
| IM | Erythromycin base |
| IV | Erythromycin lactobionate, slowly by infusion |

- Absorbed from the upper small intestine; food delays it: give **1 hour before meals**.
- Excreted unchanged in bile; about a quarter renally. Watch patients with liver or kidney dysfunction."""),
            ("Toxic Effects", """(`OMS Reference` [p168])

- Allergy rare (rash and skin symptoms); anaphylaxis reported.
- Nausea, vomiting, diarrhea.
- Cholestatic hepatitis in adults only, almost always with estolate."""),
            ("Interactions", """(`OMS Reference` [p168-p169])

| Drug | Effect |
|---|---|
| Astemizole | Raised levels, serious arrhythmias |
| Terfenadine | Serious QT prolongation |
| Sympathomimetics | Potential arrhythmia (combinations contraindicated) |
| High dose theophylline | Theophylline toxicity and arrhythmias; theophylline may lower erythromycin below therapeutic level |
| Carbamazepine | Risk of carbamazepine toxicity |
| Warfarin | Longer prothrombin time, bleeding |
| Benzodiazepines (midazolam, triazolam) | Longer half-life |
| Oral contraceptives | May affect action |"""),
            ("Pregnancy, Lactation and Other Antibiotics", """(`OMS Reference` [p169])

- No teratogenic effects reported; appears in milk, no adverse effects reported in infants.
- May be less effective with penicillin and cephalosporins (different mechanism).
- Lincomycin and clindamycin appear to compete with it: do not use together."""),
        ],
        [("Erythromycin stearate versus estolate", ["Feature", "Stearate", "Estolate"],
          [["Absorption", "Less readily", "Well absorbed"], ["Hepatitis", "Not stated", "Cholestatic in adults"]])],
        "a hub chart of erythromycin interactions with each interacting drug and its effect.",
        [
            ("Class of erythromycin?", "Macrolide"),
            ("Two other macrolides?", "Azithromycin and roxithromycin"),
            ("Mechanism?", "Protein synthesis inhibition"),
            ("Salt causing cholestatic hepatitis?", "Estolate"),
            ("IV salt?", "Lactobionate"),
            ("Timing with meals?", "1 hour before"),
            ("Main excretion?", "Unchanged in bile"),
            ("Effect with warfarin?", "Raises prothrombin time, bleeding"),
            ("Effect with terfenadine?", "QT prolongation"),
            ("Effect with carbamazepine?", "Toxicity"),
            ("Is it teratogenic?", "No effects reported"),
            ("Should it be combined with clindamycin?", "No, they compete"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "prin_ch08_sulfonamides_quinolones",
        "Sulfonamides, Co-trimoxazole and Quinolones",
        "14 min read",
        [
            "Sulfonamides (1935) are bacteriostatic, inhibit folate synthesis from PABA and are inactivated by pus (OMS Reference, p169).",
            "Crystalluria is prevented by fluids and alkaline urine (p169).",
            "Co-trimoxazole: two bacteriostatic drugs make a bactericidal pair (p170).",
            "Sulfadiazine crosses the blood-brain barrier; used to prevent post-traumatic meningitis (p169).",
            "Fluoroquinolones are bactericidal, active against MRSA; most are renally excreted except pefloxacin (p170).",
        ],
        "Give at least 2 L of fluid a day with sulfadiazine to protect the kidneys.",
        (
            ["Describe the sulfonamides and quinolones used in oral surgery."],
            ["Co-trimoxazole.", "Sulfadiazine.", "Fluoroquinolones.", "Nalidixic acid."],
            ["Adult dose of co-trimoxazole?", "Loading dose of sulfadiazine?", "Which quinolone is unsuitable for systemic infection?"],
        ),
        [
            ("Sulfonamides: Action and Kinetics", """(`OMS Reference` [p169])

- Introduced **1935**; bacteriostatic; inactivated by pus; inhibit bacterial synthesis of folic acid from PABA.
- Well absorbed orally, widely distributed; cross placenta and into milk.
- Excreted by glomerular filtration with water reabsorption, so urine concentration exceeds blood: **crystalluria** and renal damage, avoided by high fluid intake and urine alkalinisation."""),
            ("Sulfonamides: Toxicity and Precautions", """(`OMS Reference` [p169])

| System | Effects |
|---|---|
| Allergy | Rash, exfoliative dermatitis, Stevens-Johnson syndrome, polyarteritis nodosa, peripheral neuritis, photosensitivity |
| Blood | Macrocytic anemia (folinic acid block); rarely marrow depression, acute hemolytic anemia, agranulocytosis, aplastic anemia |
| Kidney | Crystals: bloody urine, renal pain, reduced flow |

- Prolonged therapy: regular blood tests including differential white count.
- Pregnancy and lactation: may cause kernicterus by displacing bilirubin (printed as babies "during their initial month of intrauterine life"), more fetal malformations; in milk may cause diarrhea, rash, jaundice, kernicterus. **Not recommended.**
- May make oral contraceptives ineffective."""),
            ("Sulfadiazine", """(`OMS Reference` [p169])

- Crosses the blood-brain barrier with high CSF levels; prophylaxis against post-traumatic meningitis.
- **Loading 3 g, then 1 g 6 hourly for 7 to 10 days**; IV 1 g 6 hourly.
- Fluid at least **2 L per day**."""),
            ("Co-trimoxazole", """(`OMS Reference` [p170])

- Sulfamethoxazole plus trimethoprim (Bactrim, Septran); blocks conversion of folic to folinic acid needed for DNA and RNA.
- Active against *S. pyogenes* and most staphylococci.
- Use: acute exacerbation of postirradiation osteomyelitis secondary to osteoradionecrosis; mixed actinomycotic infections with penicillin.
- Oral. **Adult:** tablet of trimethoprim 80 mg and sulfamethoxazole 400 mg, **two tablets 12 hourly**. **Child:** 20 mg and 100 mg tablets; dissolve in water, useful with intermaxillary fixation."""),
            ("Nalidixic Acid", """(`OMS Reference` [p170])

- Quinolones inhibit bacterial DNA synthesis.
- Effective against Gram-negatives (*E. coli*, *Shigella*, many *Proteus*); less against *Aerobacter* and *Klebsiella*.
- Well absorbed; protein bound; renal excretion.
- Adverse: nausea, vomiting, diarrhea; pruritus, rash, urticaria, fever, eosinophilia, photosensitivity; headache, malaise, drowsiness, myalgia; overdose may convulse children.
- 250 and 500 mg tablets and syrup; **4 g daily in four doses**.
- Avoid: cerebral arteriosclerosis, Parkinsonism, hepatic or renal impairment, pregnancy, young children."""),
            ("Fluoroquinolones", """(`OMS Reference` [p170])

- Nalidixic acid relatives containing fluorine: acrosoxacin, enoxacin, cinaxon, norfloxacin, ciprofloxacin, ofloxacin, pefloxacin, lomefloxacin, sparfloxacin.
- Broad, **bactericidal**: staphylococci including MRSA, streptococci including *S. pneumoniae*, Enterobacteriaceae (*E. coli*, *Klebsiella*, *P. mirabilis*) including many resistant to penicillins, cephalosporins, aminoglycosides.
- Well absorbed; all but **pefloxacin** excreted by kidney.
- All except norfloxacin treat serious systemic infections; **norfloxacin** (low serum levels) only urinary and gut infections.
- Well tolerated: nausea, vomiting, diarrhea, anorexia, abdominal discomfort; confusion, agitation, hallucinations; allergy rare."""),
        ],
        [("Sulfonamide versus fluoroquinolone", ["Feature", "Sulfonamide", "Fluoroquinolone"],
          [["Effect", "Bacteriostatic", "Bactericidal"], ["Target", "Folate synthesis", "DNA synthesis"], ["Special hazard", "Crystalluria", "CNS effects"]])],
        "the folate pathway from PABA to DNA with the two blocks of co-trimoxazole marked.",
        [
            ("Year sulfonamides were introduced?", "1935"),
            ("Mechanism of sulfonamides?", "Block folic acid synthesis from PABA"),
            ("Effect of pus on them?", "Inactivates them"),
            ("How to prevent crystalluria?", "High fluid intake and alkaline urine"),
            ("Loading dose of sulfadiazine?", "3 g"),
            ("Use of sulfadiazine?", "Prophylaxis of post-traumatic meningitis"),
            ("Two drugs of co-trimoxazole?", "Sulfamethoxazole and trimethoprim"),
            ("Adult co-trimoxazole dose?", "Two 80/400 mg tablets 12 hourly"),
            ("Dose of nalidixic acid?", "4 g daily in four doses"),
            ("Why fluoroquinolone?", "Fluorine in structure"),
            ("Quinolone not for systemic infection?", "Norfloxacin"),
            ("Quinolone not renally excreted?", "Pefloxacin"),
            ("Kernicterus is due to?", "Displacement of bilirubin from albumin"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "prin_ch08_antivirals",
        "Antiviral Drugs",
        "9 min read",
        [
            "DNA viruses include HSV, VZV, HBV, CMV; RNA viruses include rubella, measles, dengue, HIV (OMS Reference, p170).",
            "Acyclovir is a guanosine analogue for HSV and VZV (p171).",
            "Oral dose 200 mg five times a day for 7 days; bioavailability 15 to 30% (p171).",
            "Acyclovir does not reduce postherpetic neuralgia (p171).",
            "Ganciclovir is kept for CMV in immunocompromised patients because of toxicity (p171).",
        ],
        "Start acyclovir in the prodrome: late treatment does little.",
        (
            ["Classify antiviral agents and describe acyclovir."],
            ["Acyclovir.", "Treatment of herpes infections.", "Ganciclovir."],
            ["Prodrug of acyclovir?", "Which antiviral is used for CMV?", "Adverse effects of IV acyclovir?"],
        ),
        [
            ("Viruses and Antiviral Classification", """(`OMS Reference` [p170-p171])

| Type | Examples |
|---|---|
| DNA viruses | Herpes simplex, varicella zoster, smallpox, hepatitis B, human cytomegalovirus |
| RNA viruses | Rubella, measles, dengue, HIV |

**Antiviral classes**

1. Interfering with nucleic acid synthesis: idoxuridine, acyclovir
2. Thiosemicarbazones: methisazone
3. Natural substances: interferon
4. Miscellaneous: amantadine, antiviral antibiotics, gamma globulin"""),
            ("Acyclovir", """(`OMS Reference` [p171])

- Cyclovir, Zovirax: **guanosine analogue**, potent, low toxicity.
- For HSV types I and II and VZV; inhibits viral DNA synthesis in herpes zoster; **does not reduce postherpetic neuralgia**.
- **Oral 200 mg five times a day for 7 days**, or IV infusion.
- Start soon after lesions appear or in the prodrome.
- Oral bioavailability **15 to 30%**.

| Patient | When to treat |
|---|---|
| Immunocompetent | Early or widespread lesions |
| Immunocompromised | At any stage (risk of dissemination) |"""),
            ("Adverse Effects and Forms", """(`OMS Reference` [p171])

- Generally well tolerated. IV: thrombophlebitis, raised urea and creatinine, CNS toxicity (delirium, tremor, abnormal EEG, psychiatric disturbance).
- Avoid in pregnancy.
- Cream, 3% eye ointment, tablets, infusion powder."""),
            ("Valacyclovir, Famciclovir, Ganciclovir", """(`OMS Reference` [p171])

- **Valacyclovir and famciclovir:** prodrugs of cyclovir and pencyclovir, used similarly.
- **Ganciclovir:** guanine analogue, virustatic, IV; limited to immunocompromised CMV infection; neutropenia, thrombocytopenia, gastrointestinal and gonadal toxicity."""),
        ],
        [("Acyclovir versus ganciclovir", ["Feature", "Acyclovir", "Ganciclovir"],
          [["Target", "HSV, VZV", "CMV"], ["Toxicity", "Low", "Marrow, gonad"], ["Route", "Oral, IV, topical", "IV"]])],
        "a time line of a herpes lesion showing prodrome, vesicles and crust, with the window for starting acyclovir.",
        [
            ("Acyclovir is an analogue of?", "Guanosine"),
            ("Viruses it treats?", "HSV and VZV"),
            ("Oral dose?", "200 mg five times a day for 7 days"),
            ("Oral bioavailability?", "15 to 30 percent"),
            ("Does it reduce postherpetic neuralgia?", "No"),
            ("Prodrug for cyclovir?", "Valacyclovir"),
            ("Prodrug for pencyclovir?", "Famciclovir"),
            ("Drug for CMV?", "Ganciclovir"),
            ("IV toxicity of acyclovir?", "Thrombophlebitis, raised urea and creatinine, CNS"),
            ("Is it safe in pregnancy?", "Avoid"),
            ("Name a thiosemicarbazone.", "Methisazone"),
            ("Two RNA viruses?", "Measles and HIV"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "prin_ch08_aminoglycosides_vancomycin",
        "Aminoglycosides and Vancomycin",
        "11 min read",
        [
            "Bactericidal protein synthesis inhibitors effective against Gram-negatives; given parenterally (OMS Reference, p171).",
            "Toxic to the VIII cranial nerve and kidneys (p171).",
            "Gentamycin adult dose 3 to 7 mg/kg/day in 2 to 3 doses (p171).",
            "Gentamycin is destroyed in solution with ampicillin (p171).",
            "Vancomycin 500 mg 6 hourly or 1 g 12 hourly by slow IV infusion (p172).",
        ],
        "Infuse vancomycin slowly: fast infusion causes flushing and rash.",
        (
            ["Describe the aminoglycosides and vancomycin."],
            ["Gentamycin.", "Toxicity of aminoglycosides.", "Vancomycin."],
            ["Why give gentamycin IM?", "Dose of vancomycin?", "Toxic serum level of gentamycin as printed?"],
        ),
        [
            ("Aminoglycoside Group", """(`OMS Reference` [p171])

- Gentamycin, vancomycin (listed here), streptomycin, kanamycin, neomycin, tobramycin.
- Bactericidal, similar structure, active against many Gram-negatives especially penicillin resistant; toxic, parenteral; severe infections.
- Toxic to **vestibular and cochlear VIII nerve and kidneys**, from accumulation in renal impairment.
- Act by inhibiting protein synthesis.

**Extra (not from the source):** vancomycin is usually classed as a glycopeptide acting on the cell wall (the book's Table 8.2 lists it as a cell wall inhibitor)."""),
            ("Gentamycin", """(`OMS Reference` [p171-p172])

- Preferably IM for better absorption control and no high serum peaks; IV by infusion.
- Wide Gram-positive and Gram-negative spectrum including penicillinase resistant staphylococci; with ampicillin covers a wide range.
- **Give ampicillin and gentamycin separately:** in one solution gentamycin is destroyed.
- Orofacial use: severe anaerobic infections; formerly mainly endocarditis prophylaxis.

| Group | Dose |
|---|---|
| Adult | 3 to 7 mg/kg/day in 2 to 3 divided doses |
| Child | 1 to 3 mg/kg/day in 2 to 3 divided doses |

- Ototoxic if serum exceeds "10 mg/mL" (printed), transient tinnitus; nephrotoxic if used over a week; allergy: stop and change.
- Safety in pregnancy not established; not recommended in lactation.

**Extra (not from the source):** the toxic level is normally quoted as about 10 micrograms per mL; the printed unit is wrong. The printed child dose is lower than usual paediatric dosing; check a formulary."""),
            ("Vancomycin", """(`OMS Reference` [p172])

- Properties like gentamycin; bactericidal against most Gram-positives including many streptococci and some Gram-negatives.
- **Indications:** severe orofacial infections; penicillin allergy; endocarditis risk.
- Slow intermittent IV infusion. **Adult: 500 mg 6 hourly or 1 g 12 hourly. Child: up to 44 mg/kg/day** in divided doses.
- Adverse: allergy including anaphylaxis, deafness, tinnitus, hypotension, injection site irritation; rapid infusion: pruritus, generalized flushing, erythematous macular rash.
- Pregnancy: not recommended unless benefit outweighs risk; excreted in milk, not recommended in nursing."""),
        ],
        [("Gentamycin versus vancomycin", ["Feature", "Gentamycin", "Vancomycin"],
          [["Main action against", "Wide, Gram-negative included", "Gram-positive"], ["Route", "IM preferred", "Slow IV"], ["Key toxicity", "Ear and kidney", "Flushing on rapid infusion, deafness"]])],
        "an ear and a kidney marked as targets of aminoglycoside toxicity, with the gentamycin dose beside them.",
        [
            ("Are aminoglycosides cidal?", "Yes"),
            ("Two organs of toxicity?", "VIII nerve and kidneys"),
            ("Preferred route of gentamycin?", "IM"),
            ("Adult gentamycin dose?", "3 to 7 mg/kg/day in 2 to 3 doses"),
            ("Child gentamycin dose as printed?", "1 to 3 mg/kg/day"),
            ("Why separate ampicillin and gentamycin?", "Gentamycin is destroyed in the solution"),
            ("Nephrotoxicity after how long?", "Use beyond a week"),
            ("Vancomycin adult dose?", "500 mg 6 hourly or 1 g 12 hourly"),
            ("Vancomycin child dose?", "Up to 44 mg/kg/day"),
            ("Use in penicillin allergy?", "Vancomycin"),
            ("Reaction to rapid infusion?", "Pruritus, flushing, macular rash"),
            ("Is vancomycin safe in lactation?", "Not recommended"),
        ],
    ),
]
