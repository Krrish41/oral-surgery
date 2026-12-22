# -*- coding: utf-8 -*-
"""Chapter 8: Antimicrobial Therapy, part C (OMS Reference, PDF pages 172-176)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_C = [
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "prin_ch08_polyenes",
        "Antifungals: Amphotericin B and Nystatin",
        "11 min read",
        [
            "Two groups of antimycotics: polyenes (nystatin, amphotericin B) and azoles (OMS Reference, p172).",
            "Polyenes act on ergosterol; fungicidal or fungistatic by concentration (p172).",
            "Amphotericin B: nephrotoxicity, hypokalemia, anemia; IV 0.25 mg/kg/day (p172).",
            "Nystatin: topical agent for superficial Candida, tablets of 500,000 IU (p172-p173).",
            "Pastilles suit denture stomatitis but their sucrose raises caries risk (p173).",
        ],
        "Contact time is everything in topical antifungal therapy: slow forms work better than rinses.",
        (
            ["Classify antifungal agents and describe the polyenes used in oral candidiasis."],
            ["Nystatin.", "Amphotericin B.", "Topical treatment of denture stomatitis."],
            ["Target sterol of polyenes?", "Drug interaction of amphotericin B?", "Strength of nystatin suspension?"],
        ),
        [
            ("Classification", """(`OMS Reference` [p172])

Few antimycotics with minimal toxicity exist; used for forms of oral candidiasis.

1. **Polyenes:** nystatin and amphotericin B
2. **Azoles:** imidazoles and triazoles"""),
            ("Amphotericin B", """(`OMS Reference` [p172])

- Interacts with **ergosterol** (binds it better than mammalian sterols); fungicidal or fungistatic by concentration.
- Most fungi pathogenic to humans including *Candida*.
- Poorly absorbed from gut; IV or topical.
- Adverse: **nephrotoxicity** (commonest systemic), hypokalemia, mild anemia; rarely hypersensitivity and anaphylaxis.
- Potentiates nephrotoxicity of aminoglycosides and cyclosporins; with glucocorticoids, electrolyte disturbance, especially hypokalemia.
- Ointment, suspension, cream, lozenges.

| Form | Dose |
|---|---|
| Oral systemic (adult) | 100 to 200 mg 6 hourly |
| Lozenges | 8 hourly, maximum 80 mg a day |
| Oral suspension | 1 mL 8 hourly after food, held on the lesions |
| IV infusion (adults and children) | 0.25 mg/kg/day |"""),
            ("Nystatin", """(`OMS Reference` [p172-p173])

- Most popular for superficial *C. albicans*; topical, also orally for mucocutaneous infection. Similar to amphotericin B; cidal and static by concentration.
- Adverse effects, as printed: "It causes systemic toxicity."
- Creams, tablets, suspensions, rinses, gels, pastilles.
- **Ointment** for angular cheilitis; **tablets 500,000 IU** for oral candidiasis; suspension for young and noncompliant patients.
- Rinses work poorly (short contact) and their sugar raises caries risk.
- Pastilles and lozenges are sucked slowly: longer action, better compliance than suspension; ideal for **Candida associated denture stomatitis**, but sucrose raises caries risk.
- Sugar free slow release form (kept in the mouth, not swallowed): rapid improvement, more effective than pastilles, effect up to a week.

**Extra (not from the source):** nystatin is hardly absorbed from the gut; "systemic toxicity" applies to parenteral use, which is not done."""),
            ("Topical Regimens", """(`OMS Reference` [p173])

| Preparation | Use |
|---|---|
| Dissolved vaginal pessaries (100,000 IU) | One pastille four times a day |
| Ointment or cream | To commissures three times daily |
| Oral suspension 100,000 units/mL | Four times daily, continued several days after healing |"""),
        ],
        [("Amphotericin B versus nystatin", ["Feature", "Amphotericin B", "Nystatin"],
          [["Use", "Topical and systemic", "Mainly topical"], ["Key toxicity", "Kidney", "Little on topical use"]])],
        "a fungal cell membrane with ergosterol and a polyene forming a pore that leaks potassium.",
        [
            ("Two groups of antimycotics?", "Polyenes and azoles"),
            ("Target of polyenes?", "Ergosterol"),
            ("Main toxicity of amphotericin B?", "Nephrotoxicity"),
            ("Electrolyte disturbance?", "Hypokalemia"),
            ("IV dose of amphotericin B?", "0.25 mg/kg/day"),
            ("Lozenge limit of amphotericin?", "80 mg a day"),
            ("Nystatin tablet strength?", "500,000 IU"),
            ("Nystatin suspension strength?", "100,000 units per mL"),
            ("Best form for denture stomatitis?", "Pastille"),
            ("Drawback of pastilles?", "Sucrose raises caries risk"),
            ("Use of nystatin ointment?", "Angular cheilitis"),
            ("Why are rinses weak?", "Short contact time"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "prin_ch08_azoles",
        "Azole Antifungals",
        "14 min read",
        [
            "Imidazoles (clotrimazole, miconazole, ketoconazole and others) and triazoles (fluconazole, itraconazole) (OMS Reference, p173).",
            "Azoles inhibit cytochrome P450 enzymes of fungal membrane synthesis (p173).",
            "Fluconazole is the drug of choice for oropharyngeal candidiasis in HIV (p173-p174).",
            "Itraconazole is the drug of choice for fluconazole resistant Candida (p174).",
            "All azoles are fungistatic and may be hepatotoxic (p174).",
        ],
        "Azoles raise warfarin effect: check the INR.",
        (
            ["Describe the azole antifungals used in oral candidiasis."],
            ["Fluconazole.", "Ketoconazole.", "Miconazole lacquer.", "Disadvantages of azoles."],
            ["Drug of choice in HIV candidiasis?", "Strength of miconazole lacquer?", "Adult dose of itraconazole?"],
        ),
        [
            ("Groups and Action", """(`OMS Reference` [p173])

| Group | Members |
|---|---|
| Imidazoles | Clotrimazole, econazole, fenticonazole, isoconazole, ketoconazole, miconazole, sulconazole, tioconazole |
| Triazoles | Fluconazole, itraconazole |

- Inhibit cytochrome P450 enzymes involved in fungal cell membrane synthesis.
- Local: clotrimazole, econazole, fenticonazole, isoconazole, miconazole, sulconazole, tioconazole. Miconazole also orally (oral and gut). Ketoconazole, fluconazole, itraconazole local and systemic."""),
            ("Clotrimazole and Miconazole", """(`OMS Reference` [p173])

**Clotrimazole**

- Mainly fungistatic; anticandidal and antistaphylococcal; superficial infections of mouth, skin, vagina; cream useful in angular cheilitis (dual action).
- Mild, rare adverse effects: skin irritation, nausea, vomiting.
- **1% cream three times daily; 10 mg lozenges five times a day.**

**Miconazole**

- Broad, including *C. albicans* and staphylococci; useful in angular cheilitis; topical, IV or intrathecal; all types of oral candidiasis. Systemic use replaced by less toxic drugs.
- Rare effects topically; IV thrombophlebitis; azoles enhance warfarin.
- Tablets, oral gel, IV, topical and vaginal; cream for angular cheilitis.
- **Lacquer (Dumicoat 50 mg/g)** for denture stomatitis: one bottle on the cleaned dried upper surface of the upper denture, repeated twice at one week intervals; a single application to the fitting surface lowers *Candida* for a long time."""),
            ("Ketoconazole", """(`OMS Reference` [p173-p174])

- Wide spectrum including *Candida*; readily absorbed orally unlike other imidazoles.
- Main indication: secondary oral candidiasis such as chronic mucocutaneous candidiasis.
- Adverse: nausea, vomiting; rarely hepatotoxicity; lowers testosterone synthesis (painful gynecomastia, loss of libido, sometimes hair loss); potential teratogen.
- Interactions: terfenadine, astemizole (arrhythmia, tachycardia); cyclosporin (profound immunosuppression, renal failure); rifampicin lowers ketoconazole.
- Tablets, suspension, cream. **2% cream three times a day** to commissures in chronic hyperplastic candidiasis; **systemic 200 to 400 mg daily**."""),
            ("Fluconazole", """(`OMS Reference` [p174])

- Water soluble, no low gastric pH needed, poorly protein bound, renal elimination (about **80% unchanged**), excellent oral absorption.
- Drug of choice for candidiasis in HIV disease, in **200 mg weekly** doses.
- Well tolerated: nausea, headache, GI discomfort; raised liver enzymes, rash. Avoid in pregnancy (embryotoxic).
- Interactions fewer but similar: do not give with terfenadine or astemizole; raises levels of many drugs (cyclosporin: immunosuppression, leukopenia, renal dysfunction); with phenytoin, warfarin, hypoglycemics gives toxic levels and prolonged prothrombin time.
- Capsule and IV. **Oropharyngeal: 50 mg daily 7 to 14 days; esophageal: 50 mg daily 14 to 30 days.**"""),
            ("Itraconazole and Drawbacks of Azoles", """(`OMS Reference` [p174])

**Itraconazole**

- Water insoluble, lipophilic; needs lower pH for ionization than ketoconazole; highly protein bound, biliary excretion; well absorbed.
- Oral candidiasis from *C. albicans*, *C. krusei*, *C. glabrata*; the last two resist fluconazole, so it is the choice in fluconazole resistant *Candida*.
- Well tolerated; interactions like fluconazole.
- Capsule and solution: **100 mg daily for 15 days** (oropharyngeal).

**Disadvantages of azoles**

- All fungistatic (matters in immunocompromise)
- None entirely beneficial
- Expensive
- Hepatotoxicity may be common to all; endocrine toxicity at high doses
- Resistance to triazoles, especially fluconazole, a serious problem in HIV"""),
        ],
        [("Fluconazole versus ketoconazole", ["Feature", "Fluconazole", "Ketoconazole"],
          [["Gastric acid", "Not needed", "Needed for ionization"], ["Excretion", "Renal, mostly unchanged", "Hepatic"], ["Endocrine effects", "Not stated", "Lowers testosterone"]])],
        "a comparison chart of the five named azoles with preparation and dose for oral candidiasis.",
        [
            ("Two triazoles?", "Fluconazole and itraconazole"),
            ("Mechanism of azoles?", "Inhibit cytochrome P450 in membrane synthesis"),
            ("Clotrimazole lozenge dose?", "10 mg five times a day"),
            ("Miconazole lacquer strength?", "50 mg per g"),
            ("Ketoconazole systemic dose?", "200 to 400 mg daily"),
            ("Ketoconazole endocrine effect?", "Gynecomastia from low testosterone"),
            ("Fluconazole weekly dose in HIV?", "200 mg"),
            ("Fluconazole excreted unchanged?", "About 80 percent"),
            ("Fluconazole for oropharyngeal candidiasis?", "50 mg daily 7 to 14 days"),
            ("Choice in fluconazole resistance?", "Itraconazole"),
            ("Itraconazole dose?", "100 mg daily for 15 days"),
            ("Are azoles fungicidal?", "No, fungistatic"),
            ("Azole effect on warfarin?", "Enhances anticoagulation"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 13
    _topic(
        "prin_ch08_metronidazole_clindamycin",
        "Metronidazole, Lincomycin and Clindamycin",
        "12 min read",
        [
            "Metronidazole treats anaerobic infections and ANUG, often with amoxicillin (OMS Reference, p174).",
            "Blood tests if metronidazole therapy exceeds 10 days; contraindicated with phenytoin (p175).",
            "Clindamycin is more active and less toxic than lincomycin; both bacteriostatic (p175).",
            "Both reach bone and are second line in osteomyelitis (p175).",
            "Pseudomembranous colitis means stop the drug (p175).",
        ],
        "Bloody, mucoid diarrhea after clindamycin: stop it at once.",
        (
            ["Describe metronidazole and clindamycin in oral surgery."],
            ["Metronidazole.", "Clindamycin.", "Pseudomembranous colitis."],
            ["Drug with metronidazole for orofacial infection?", "Colour of urine with metronidazole?", "Does clindamycin reach CSF?"],
        ),
        [
            ("Metronidazole: Use and Spectrum", """(`OMS Reference` [p174-p175])

- Effective in anaerobic infections and ANUG.
- With a penicillin, usually **amoxicillin**, for acute orofacial infections with an anaerobic part; with cephalosporins when penicillin is contraindicated.
- Very effective against many Gram-positive and Gram-negative bacteria including *Bacteroides*, clostridia, spirochetes.
- Also used successfully in chronic destructive periodontal disease and juvenile periodontitis."""),
            ("Metronidazole: Kinetics and Toxicity", """(`OMS Reference` [p175])

- Absorbed from gut, competes with food; widely distributed; crosses placenta and into milk.
- Urinary excretion (**red-brown urine**); delayed in hepatic or renal impairment; saliva and milk levels like plasma.
- No human carcinogenicity; teratogenicity possible.
- Blood dyscrasias: blood tests if over **10 days**; avoid with existing dyscrasia.
- CNS disease (depression, psychosis): convulsions, dizziness, vestibular symptoms, hypotension, hallucinations.
- **Contraindicated with phenytoin.**
- Enhances warfarin and prolongs coagulation: physician supervision."""),
            ("Lincomycin and Clindamycin", """(`OMS Reference` [p175])

- Lincomycin described 1963, then clindamycin: more active, fewer effects; oral clindamycin has replaced oral lincomycin; lincomycin kept for parenteral use.
- Bacteriostatic protein synthesis inhibitors; most Gram-positives and many Gram-negatives including *Bacteroides*, anaerobic streptococci, clostridia.
- Well distributed including bone but not CSF; cross placenta and into milk; second line in osteomyelitis.
- Clindamycin well absorbed with or without food; lincomycin 1 hour before or 2 hours after meals; IM and IV forms.
- Renal or biliary excretion after liver metabolism; renal or hepatic disease prolongs levels."""),
            ("Toxicity of Lincosamides", """(`OMS Reference` [p175])

- Nausea, vomiting, diarrhea; candidiasis (do not use with *Candida* infection).
- Neutropenia, leucopenia, agranulocytosis, thrombocytopenic purpura; investigate if over **6 days**.
- **Pseudomembranous colitis:** diarrhea, abdominal pain, fever, blood and mucus in stool: stop the antibiotic.
- Safe in pregnancy and lactation; in lactation alternative drugs appear in lower concentration in milk."""),
        ],
        [("Metronidazole versus clindamycin", ["Feature", "Metronidazole", "Clindamycin"],
          [["Main target", "Anaerobes, ANUG", "Gram-positives and anaerobes"], ["Blood monitoring", "Over 10 days", "Over 6 days"], ["Hazard", "CNS, phenytoin, warfarin", "Pseudomembranous colitis"]])],
        "two side by side boxes of metronidazole and clindamycin with spectrum, monitoring and major warnings.",
        [
            ("Main use of metronidazole?", "Anaerobic infections and ANUG"),
            ("Partner drug of metronidazole?", "Amoxicillin"),
            ("Colour of urine?", "Red-brown"),
            ("Contraindicated drug with metronidazole?", "Phenytoin"),
            ("Blood tests after how long on metronidazole?", "Over 10 days"),
            ("Effect on warfarin?", "Enhanced, longer coagulation time"),
            ("Year lincomycin was described?", "1963"),
            ("Which is more active, lincomycin or clindamycin?", "Clindamycin"),
            ("Do they cross into CSF?", "No"),
            ("Second line use?", "Osteomyelitis"),
            ("Serious gut complication?", "Pseudomembranous colitis"),
            ("Blood tests if lincosamide exceeds?", "6 days"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 14
    _topic(
        "prin_ch08_endocarditis_prophylaxis",
        "Antibiotic Prophylaxis Against Bacterial Endocarditis",
        "14 min read",
        [
            "Standard regimen: amoxicillin 2 g (children 50 mg/kg) orally 1 hour before (OMS Reference, p176).",
            "Penicillin allergy: clindamycin or erythromycin 600 mg (children 20 mg/kg) 1 hour before (p176).",
            "High risk: prosthetic valves, previous endocarditis, complex cyanotic disease, surgical shunts (p176).",
            "Prophylaxis for extractions, periodontal procedures, implants and intraligamentary injections (p176).",
            "ADA and AAOS advise against routine prophylaxis for prosthetic joints (p175).",
        ],
        "Learn the table, then know that current guidelines restrict prophylaxis to the highest risk group.",
        (
            ["Describe antibiotic prophylaxis for infective endocarditis in dental practice."],
            ["Cardiac conditions needing prophylaxis.", "Regimens for penicillin allergic patients.", "Dental procedures needing prophylaxis."],
            ["Adult dose of amoxicillin?", "Is prophylaxis needed for suture removal?", "Is prophylaxis needed for a pacemaker?"],
        ),
        [
            ("Background", """(`OMS Reference` [p175])

- The American Heart Association and American Dental Association recently modified their endocarditis prophylaxis protocols.
- The ADA and American Academy of Orthopedic Surgeons recommend against routine prophylaxis for prosthetic joint replacements."""),
            ("Cardiac Conditions (Table 8.6)", """(`OMS Reference` [p176])

| Recommended: high risk | Recommended: moderate risk | Not recommended: negligible risk |
|---|---|---|
| Prosthetic cardiac valves | Most other congenital cardiac malformations | Isolated secundum atrial septal defect |
| Previous bacterial endocarditis | Acquired valvular dysfunction, e.g. rheumatic heart disease | Surgical repair of ASD or PDA |
| Complex cyanotic congenital heart disease | Hypertrophic cardiomyopathy | Previous coronary bypass graft |
| Surgically constructed systemic-pulmonary shunts or conduits | Mitral valve prolapse | Mitral valve prolapse without regurgitation |
| | | Physiologic or innocent murmurs |
| | | Previous Kawasaki disease |
| | | Previous rheumatic fever |
| | | Pacemakers and implanted defibrillators |

**Extra (not from the source):** this table matches the older (1997) scheme. The 2007 AHA guideline, cited in the chapter bibliography, restricts prophylaxis to the highest risk patients."""),
            ("Regimens (Table 8.7)", """(`OMS Reference` [p176])

| Situation | Drug | Regimen |
|---|---|---|
| Standard | Amoxicillin | Adult 2.0 g; child 50 mg/kg orally 1 hour before |
| Cannot take oral | Ampicillin | Adult 2.0 g IM/IV; child 50 mg/kg IM/IV within 30 to 60 minutes before |
| Cannot take oral | Cefazolin or ceftriaxone | Adult 1.0 g IM/IV; child 50 mg/kg IM/IV |
| Penicillin allergy | Clindamycin or erythromycin | Adult 600 mg; child 20 mg/kg orally 1 hour before |
| Penicillin allergy | Cephalexin or cefadroxil | Adult 2.0 g; child 50 mg/kg orally 1 hour before |
| Penicillin allergy | Azithromycin or clarithromycin | Adult 500 mg; child 15 mg/kg orally 1 hour before |
| Allergic and cannot take oral | Clindamycin or ceftriaxone | Adult 600 mg; child 15 to 20 mg/kg IV 1 hour before |
| Allergic and cannot take oral | Cefazolin | Adult 1.0 g; child 50 mg/kg IM/IV within 30 minutes before |

**Extra (not from the source):** cephalosporins should not be used after anaphylaxis, angioedema or urticaria to penicillin; current guidelines also no longer advise clindamycin for this purpose."""),
            ("Procedures (Box 8.1)", """(`OMS Reference` [p176])

**Prophylaxis recommended**

- Dental extractions
- Periodontal procedures: surgery, scaling and root planing, probing, recall maintenance
- Implant placement and reimplantation of avulsed teeth
- Endodontic instrumentation or surgery only beyond the apex
- Subgingival antibiotic fibres or strips
- Initial placement of orthodontic bands (not brackets)
- Intraligamentary local anesthetic injections
- Prophylactic cleaning of teeth or implants where bleeding is expected
- Restorative dentistry (extensive fillings, crown and bridge) with or without retraction cord

**Prophylaxis not recommended**

- Restorative dentistry (operative and prosthodontics) with or without retraction cord
- Non-intraligamentary local anesthetic injections
- Intracanal endodontics, post placement and build up
- Rubber dam placement
- Postoperative suture removal
- Placement of removable prostheses or orthodontic appliances
- Oral impressions, fluoride treatments, oral radiographs
- Orthodontic appliance adjustment
- Shedding of primary teeth

**Note:** restorative dentistry appears in both lists as printed; the recommended entry is for extensive work, the excluded entry for ordinary operative work."""),
        ],
        [("Oral versus parenteral regimen", ["Feature", "Oral", "Parenteral"],
          [["Standard drug", "Amoxicillin 2 g", "Ampicillin 2 g"], ["Allergy", "Clindamycin 600 mg", "Clindamycin 600 mg IV"], ["Timing", "1 hour before", "30 to 60 minutes before"]])],
        "a flowchart: cardiac risk, then procedure type, then oral ability and penicillin allergy, ending in the regimen.",
        [
            ("Standard adult regimen?", "Amoxicillin 2 g orally 1 hour before"),
            ("Child dose of amoxicillin?", "50 mg/kg"),
            ("Ampicillin IM/IV adult dose?", "2 g within 30 to 60 minutes before"),
            ("Clindamycin adult dose?", "600 mg"),
            ("Azithromycin adult dose?", "500 mg"),
            ("Cephalexin adult dose?", "2 g"),
            ("Two high risk conditions?", "Prosthetic valve and previous endocarditis"),
            ("Is a pacemaker an indication?", "No"),
            ("Is previous rheumatic fever alone an indication?", "No"),
            ("Extraction needs prophylaxis?", "Yes, in at risk patients"),
            ("Suture removal?", "No"),
            ("Intraligamentary injection?", "Yes"),
            ("Orthodontic brackets?", "No, only initial band placement"),
        ],
    ),
]
