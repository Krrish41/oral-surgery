# -*- coding: utf-8 -*-
"""Chapter 7: Infection Control, part B (OMS Reference, PDF pages 147-158)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_B = [
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "prin_ch07_universal_precautions",
        "Universal Precautions, Handwashing and Personal Protection",
        "12 min read",
        [
            "Universal precautions: consider all patients infected and follow basic procedures for every one (OMS Reference, p147).",
            "Barrier technique: clinic attire, facemask, protective eyewear and gloves (p148).",
            "Masks are changed between patients, when damp or after sneezing, and worn no more than 1 hour (p148).",
            "About 80% of gloves may be perforated during surgery; change at least hourly (p149).",
            "The ADA condemns reuse of gloves (p149).",
        ],
        "A new pair of gloves for every patient, and never touch your face or drawers with them.",
        (
            ["What are universal precautions? Describe the barrier techniques used by the dental team."],
            ["Handwashing technique.", "Glove related problems.", "Facemasks."],
            ["When must hands be washed?", "Alternative gloves for latex allergy?", "Why HVE and rubber dam?"],
        ),
        [
            ("Universal Precautions", """(`OMS Reference` [p147])

> "All infected patients cannot be identified on the basis of medical history, physical examinations and laboratory investigations; hence, the philosophy is that to consider all patients to be infected with pathogenic organisms."

**Components**

1. Personal protective barriers (gown, facemask, eyewear, gloves) plus precautions against sharp injury
2. Immunization: CDC recommends hepatitis B vaccination for all exposed dental team members, with a booster after 3 years
3. Routine handwashing"""),
            ("When to Wash Hands", """(`OMS Reference` [p147-p148])

- At the beginning of each session
- Between patient contacts
- Before putting on sterile gloves
- Immediately after skin contact with blood or body fluids
- After touching inanimate objects
- Before touching eyes, nose, face or mouth
- Before leaving the clinic
- Before eating, drinking, smoking or inserting contact lenses
- After any break in routine or asepsis, such as answering the telephone or fetching an instrument

Operate soap dispensers and taps with elbows or wrists, not hands."""),
            ("Handwash Technique and Hand Care", """(`OMS Reference` [p148])

1. Remove all jewellery (watch, ring, bracelet)
2. Clean nails with a plastic or wooden stick
3. Scrub hands, nails and forearm with liquid germicidal agent
4. Rinse thoroughly with running water
5. Dry with a towel

- Wash with an antimicrobial handwash before gloving; liquid soap plus antimicrobial is better than bar soap. Remove gloves as soon as contact is over.
- Some glove "reactions" are bacterial irritation, not true allergy: **dry hands thoroughly** before gloving.
- Remove torn, cut or punctured gloves at once; cover sores and cuts with waterproof adhesive dressings.
- Staff with exudative or suppurative lesions or dermatitis stay away from patient care until healed.
- Use hand cream at session end; keep nails short and clean."""),
            ("Attire, Mask, Head Cap and Eyewear", """(`OMS Reference` [p148-p149])

| Barrier | Rules |
|---|---|
| Clinic attire | Freshly laundered uniform or high necked, long sleeved, cuffed gown; ADA: change at least daily and when soiled; not worn outside clinic areas; discard disposables before leaving |
| Facemask | All staff during patient care; change after sneezing, when damp and between patients; not more than **1 hour** (dampness degrades filtration); add a chin length face shield against splatter |
| Head cap | Hair tied; long hair below collar covered or restrained; caps if contamination expected |
| Eyewear | Solid side shields or chin length face shield when splash or splatter expected, especially with rotary cutting |"""),
            ("Gloving", """(`OMS Reference` [p149])

- Mandatory for all patient care and all staff in contact with blood, saliva, mucosa.
- Bare hands keep organisms, saliva and blood under nails for days; unprotected staff contract HSV, HBV, possibly HIV; gloves also reduce needlestick injury.
- Disposable latex or polyvinyl. **Sterile** gloves for surgery, non-sterile otherwise. Over gloves or paper towels to open drawers.
- Avoid pushing glasses, touching face, hair, nose or mask; use a barrier or change gloves.
- Perforation destroys the barrier; buy quality assured gloves.
- About **80%** of gloves may be perforated in surgery and half become permeable to bacteria after several hours: change **at least hourly** in long procedures.
- New pair for each patient and for any treatment with blood or saliva contamination.
- The ADA condemns reuse of gloves.
- Allergy to latex (polyisoprene) or antioxidants such as mercaptobenzothiazole: use **polyurethane or vinyl** gloves; skin creams, spray microfilm or cotton liners may help.
- Drawbacks: (1) handling small instruments such as endodontic ones; (2) loss of fine touch; (3) inflammable near open flames; (4) possible effect on setting time of some impression materials.

**Note:** Chapter 6 gives glove puncture as 20 to 30% by the end of an operation (p138); this chapter gives about 80% perforated in surgery. Quote the page you use."""),
            ("Refreshments and Contamination", """(`OMS Reference` [p149])

- No eating, drinking or cosmetics in clinical areas or labs.
- No uncovered jewellery; a wristwatch under the gown cuff is acceptable.
- Clean and disinfect contaminated pens and pencils.
- No food or drink in patient care, lab or sterilization areas.
- Minimize droplets, splatter and aerosols; use **rubber dam** and **high volume evacuation (HVE)**."""),
        ],
        [("Sterile versus non-sterile gloves", ["Feature", "Sterile", "Non-sterile"], [["Use", "Surgical procedures", "Other procedures"]])],
        "a dental operator figure labelled with gown, mask, eye protection, head cap and gloves, with the changing rule next to each.",
        [
            ("Define universal precautions.", "Treat all patients as infected and use basic infection control for all"),
            ("Components of universal precautions?", "Barriers, immunization, handwashing"),
            ("Maximum time to wear a mask?", "1 hour"),
            ("When is a mask changed?", "Between patients, when damp, after sneezing"),
            ("How often should gloves be changed in long surgery?", "At least hourly"),
            ("Gloves perforated during surgery?", "About 80 percent"),
            ("Glove material for latex allergy?", "Polyurethane or vinyl"),
            ("Antioxidant that causes glove allergy?", "Mercaptobenzothiazole"),
            ("How are taps operated?", "With elbows or wrists"),
            ("Is a wristwatch allowed?", "Only under the gown cuff"),
            ("Two devices that cut aerosols?", "Rubber dam and high volume evacuation"),
            ("Sterile gloves are needed when?", "In surgical procedures"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "prin_ch07_surfaces_equipment",
        "Surface Disinfection, Sharps, Dental Unit Water and Specimens",
        "13 min read",
        [
            "Intermediate level (tuberculocidal) disinfectants are for surfaces soiled by patient material (OMS Reference, p150).",
            "Chlorine 500 to 800 ppm on cleaned surfaces; 70% alcohol and quats are inadequate for surface disinfection (p150).",
            "Spray-wipe-spray leaves the final spray for 10 minutes (p150).",
            "Dental unit water should contain no more than 200 CFU/mL (p152).",
            "Rubber dam reduces aerosols, droplets and splatter (p152).",
        ],
        "Never pass an uncapped needle hand to hand.",
        (
            ["Describe the disinfection of dental operatory surfaces and equipment."],
            ["Spray-wipe-spray technique.", "Dental unit water system biofilm.", "Handling sharps.", "Transport of biopsy specimens."],
            ["Which zone surrounds the patient?", "Concentration of chlorine for surfaces?", "How long do gonococci survive on a swab?"],
        ),
        [
            ("Spills and Environmental Disinfection", """(`OMS Reference` [p149-p150])

**Spills**

- Remove gross inorganic material with absorbent, using a glove, then disinfect.
- Blood on the floor: disposable impervious shoe covers.
- Do not spray directly onto a spill (splatter).

| Disinfectant level | Examples and use |
|---|---|
| Intermediate ("hospital disinfectant", tuberculocidal) | Phenolics, iodophors, chlorine compounds; surfaces soiled by patient material. Fresh sodium hypochlorite made daily is cheap and effective: **500 to 800 ppm** chlorine on cleaned surfaces; corrodes metals, especially aluminum |
| Low level (not tuberculocidal) | Quaternary ammonium compounds; floors, walls, general cleaning |

- Intermediate and low level agents are **not** for reprocessing critical or semicritical instruments.
- Disinfect all surfaces between patients and at start and end of day; 70% alcohol, quats or antiseptics are considered **inadequate** for surfaces.
- Cover surfaces with disposable impermeable barriers (plastic wrap, aluminum foil).
- Hard to clean: light handles and controls, chair switches, evacuation controls, 3-way syringe, saliva ejector. Clean floor daily.
- Wear heavy duty puncture resistant gloves, mask and eyewear while cleaning.

**Extra (not from the source):** the chapter warns that chlorine corrodes aluminum yet also allows aluminum foil as a barrier cover; the warning applies to the solution, not to dry foil."""),
            ("Spray-Wipe-Spray", """(`OMS Reference` [p150])

1. Spray the surface and equipment with cleaner-disinfectant (cleaning stage)
2. Wipe dry with paper towel and discard
3. Spray again and leave for **10 minutes** (disinfecting stage)
4. Set up for the next procedure
5. Clean the chair with soap and water

- Posters and boards: easy to clean, outside the splatter zone.
- No patient charts or radiographs in operating areas; write after gloves off and hands washed."""),
            ("Sharps and Patient Management", """(`OMS Reference` [p150-p151])

- Needles, blades and wires contaminated with blood or saliva are potentially infective; dispose in puncture resistant containers. Orthodontic wires and bands count as sharps.
- No unsheathed needles on tray or field; never pass an uncapped needle and syringe between assistant and surgeon.
- Treat all patients as infection risk (universal precautions).
- **0.2% chlorhexidine** rinse before and after treatment; rubber dam and HVE whenever possible."""),
            ("Screening for Risk", """(`OMS Reference` [p151])

- Take and update medical history at every visit: medications, recurrent illness, hepatitis status, unintentional weight loss, lymphadenopathy, oral soft tissue lesions, other infections.
- Ask every patient about TB history and symptoms. **No elective care** with active or strongly suspected pulmonary TB until compliant treatment is documented.
- Suspect TB with productive cough over **3 weeks**, bloody cough, fever, fatigue, chills, night sweats.
- In the patient's presence: open sterile trays and handpiece, fit suction tips and saliva ejector, place the paper cup.
- Discourage family members in the operatory."""),
            ("Handpieces and Dental Unit Water", """(`OMS Reference` [p151-p152])

- Handpiece interiors collect blood and debris which are expelled in the next mouth; **surface disinfection is not adequate**.
- Non-autoclavable handpieces: wrap in gauze soaked in recommended disinfectant in a sealed bag for the set time; rinse residue with sterile water or wipe with alcohol.
- **Disinfectant sleeves:** alcohol plus two synthetic phenols, sealed for 10 minutes.
- **Handpiece condom:** thin disposable latex sheath over the handpiece.

**Dental unit water systems**

- Tubes to high speed handpiece, air-water syringe and scaler harbor bacteria, fungi, protozoa.
- Negative pressure when switched off retracts water; organisms colonize inner tubing as **biofilms**, a reservoir; heating water adds to it; neglected lines give odor and visible particles.
- ADA: **no more than 200 CFU/mL** in unfiltered output.
- Marais and Brozel (1999): distilled water ineffective; electrochemically activated water effective.
- Remedies: **antiretraction (one way check) valves**, **bacterial filters** on lines, **chemical flushing** (for example sodium hypochlorite); some units have built in disinfection.
- **Aspirators:** clean and flush after every patient, disinfectant flush at day end; liquid waste into drains."""),
            ("Zones, Specimens and Aerosols", """(`OMS Reference` [p152])

| Zone | Content |
|---|---|
| A, high contamination | Around the patient: dental unit, waste bag, instruments, materials; assistant stays within |
| B, low contamination | Rest of clinic |

**Biopsy specimens and swabs**

- Sturdy leak proof container with secure lid; label clearly; keep exterior clean (change container if contaminated).
- Appropriate transport medium and refrigeration; avoid delay.
- Hemolytic streptococci on a dry swab may survive only **30 minutes**; gonococci only seconds. Ask the microbiologist about urgency; hepatitis specimens need special care.
- Rotate swab while sampling; put into the container without contaminating the rim.

**Rubber dam** reduces aerosols and droplets and eliminates splatter. Aerosols come from high speed handpieces, air-water syringes, ultrasonic scalers."""),
        ],
        [("Intermediate versus low level disinfectant", ["Feature", "Intermediate", "Low"],
          [["Tuberculocidal", "Yes", "No"], ["Use", "Soiled surfaces", "Floors and walls"], ["Instrument reprocessing", "Not for critical", "Not for critical"]])],
        "a plan view of the surgery showing zone A around the chair and zone B, with the spray-wipe-spray steps written beside it.",
        [
            ("Level of disinfectant for soiled surfaces?", "Intermediate, tuberculocidal"),
            ("Chlorine strength for cleaned surfaces?", "500 to 800 ppm"),
            ("Is 70 percent alcohol adequate for surfaces?", "No"),
            ("Contact time of the final spray?", "10 minutes"),
            ("Are orthodontic wires sharps?", "Yes"),
            ("Mouth rinse before and after treatment?", "0.2 percent chlorhexidine"),
            ("Cough duration suspicious of TB?", "More than 3 weeks"),
            ("ADA limit for dental unit water?", "200 CFU per mL"),
            ("Valve that stops water retraction?", "Antiretraction one way check valve"),
            ("What grows in water lines?", "Biofilm"),
            ("Survival of gonococci on a dry swab?", "Seconds"),
            ("Survival of hemolytic streptococci?", "About 30 minutes"),
            ("Zone A?", "High contamination area around the patient"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "prin_ch07_needlestick_pep",
        "Needlestick Injury and Postexposure Prophylaxis",
        "12 min read",
        [
            "Wash with soap and water, do not scrub, encourage bleeding and protect the wound (OMS Reference, p153).",
            "HIV risk: about 0.4% needlestick, 0.04% mucosal exposure; HBV seroconversion 6 to 30% (p155).",
            "Unvaccinated staff exposed to HBV need HBIg within 48 hours and a vaccine course (p153).",
            "Antibody titer above 100 mU/mL within the last year needs no further action (p153).",
            "PEP regimens run for 28 days: basic zidovudine plus lamivudine, expanded adds a third drug (p155-p156).",
        ],
        "The baseline HIV test is immediate; a negative result today says nothing about today's exposure.",
        (
            ["Describe the prevention and management of a needlestick injury in the dental clinic."],
            ["Postexposure prophylaxis for HIV.", "Management of HBV exposure.", "Prevention of sharp injuries."],
            ["First aid after a prick?", "When is the HIV test repeated?", "Dose of zidovudine in basic PEP?"],
        ),
        [
            ("Prevention", """(`OMS Reference` [p152-p153])

- Sheath or cover needles and blades when not in use.
- Keep full control and concentration with sharps.
- Keep gloved fingers behind blade and elevator edges and probe or needle points.
- Retract tissue with instruments.
- Put needles in the sharps box.
- Take care when clearing sharps and wires.
- Over gloving or double gloving when indicated."""),
            ("Immediate Management", """(`OMS Reference` [p153])

1. Remove gloves; wash the site under running water with soap.
2. Do not scrub; encourage bleeding, then protect.
3. Antiseptics (spirit, povidone-iodine) are controversial; some advise against them because effects on local defence are unknown.
4. Inform the patient.
5. Take blood of patient and injured person for HBV and HIV.
6. The practitioner should be evaluated immediately by a physician.

**If the patient is seropositive, has AIDS or refuses testing**, the health care worker should:

- Be counselled and evaluated clinically and serologically as soon as possible; **baseline HIV test at once** (seroconversion has not yet occurred)
- Report any febrile illness within **12 weeks**
- Repeat HIV test at about **6 to 12 weeks** and periodically if seronegative
- Follow recommendations to prevent onward transmission; see HIV counsellors about domestic relations and work"""),
            ("Hepatitis B and C Exposure", """(`OMS Reference` [p153, p155])

| Clinician's status (patient HBV carrier or suspect) | Action |
|---|---|
| Never vaccinated | HB immunoglobulin (HBIg) within **48 hours** and start vaccination as soon as possible |
| Vaccinated, antibody titer over 100 mU/mL in the previous year | No further action |
| No test in the past year, or low titer | Booster dose, then retest titer |
| Non-responder to vaccine | HBIg |

- **HCV:** no prophylaxis; monitor liver function and anti-HCV; early interferon-alpha may help.
- The operator should get hepatitis prophylaxis because the risk of hepatitis after contamination from a high risk patient exceeds that of HIV."""),
            ("HIV Postexposure Prophylaxis Categories", """(`OMS Reference` [p155])

Recommended after significant exposure to material known or strongly suspected to be HIV infected: **percutaneous inoculation, broken skin, mucous membrane including eye** (UK health departments and USA).

| Exposure | Recommendation |
|---|---|
| Mucosa or damaged skin (chapped, dermatitis, abrasion, wound), small volume (few drops, short time) | Negligible risk; toxicity of PEP may outweigh benefit even if source titer is high or unknown |
| Same, larger volume (several drops, major splash, several minutes or more) | Basic PEP; expanded if source titer high |
| Percutaneous, less severe (solid needle, superficial scratch) | Basic PEP; expanded if source titer high |
| Percutaneous, severe (large bore hollow needle, deep puncture, visible blood on device, needle from artery or vein) | Expanded regimen |"""),
            ("PEP Drug Regimens (Table 7.2)", """(`OMS Reference` [p156])

| Type | Drugs | Regimen as printed |
|---|---|---|
| Basic (28 days) | Zidovudine + lamivudine | 600 mg/day (300 mg BID, 200 mg TID or 100 mg 4 hourly) + 150 mg |
| Expanded (28 days) | As above + indinavir, nelfinavir or nevirapine | 800 mg 8 hourly, 750 mg TID, or 200 mg BID |

- The 600 mg/day is the zidovudine dose and 150 mg is lamivudine (frequency not printed). The three expanded doses follow the three drugs in order: indinavir 800 mg 8 hourly, nelfinavir 750 mg TID, nevirapine 200 mg BID.

**Extra (not from the source):** this is an older regimen; current national guidelines use other drugs. Learn it for the textbook answer and follow current guidance in practice."""),
            ("Risk Figures and Need for Precautions", """(`OMS Reference` [p155])

- HIV after needlestick about **0.4%**; after mucosal exposure **0.04%**. Needlestick is the commonest way health workers contract HIV.
- HIV is less infective than HBV: seroconversion **6 to 30%** for HBV against 0.4% for HIV; precautions are identical.
- Patient to patient blood-borne spread is of minimal concern with adequate equipment and universal precautions.
- HIV has a long latent period (**5 to 10 years**) and patients look healthy.
- **Window period:** antibodies not detectable despite high viremia, **4 to 12 weeks** after exposure; the patient is highly infectious.
- So consider all patients potentially infected."""),
        ],
        [("Basic versus expanded PEP", ["Feature", "Basic", "Expanded"],
          [["Drugs", "Zidovudine, lamivudine", "Plus indinavir, nelfinavir or nevirapine"], ["Duration", "28 days", "28 days"], ["For", "Less severe exposure", "Severe or high titer"]])],
        "a flowchart after a needlestick: wash, inform, test both, then HBV branch (vaccinated or not) and HIV branch (basic or expanded PEP).",
        [
            ("First step after a needle prick?", "Remove gloves and wash with soap and water"),
            ("Should you scrub the wound?", "No, encourage bleeding"),
            ("HIV risk after needlestick?", "About 0.4 percent"),
            ("HIV risk after mucosal exposure?", "About 0.04 percent"),
            ("HBV seroconversion after needlestick?", "6 to 30 percent"),
            ("HBIg time limit?", "Within 48 hours"),
            ("Protective antibody titer?", "Over 100 mU per mL within the previous year"),
            ("Duration of PEP?", "28 days"),
            ("Drugs in basic PEP?", "Zidovudine and lamivudine"),
            ("Third drug options in expanded PEP?", "Indinavir, nelfinavir or nevirapine"),
            ("When is the HIV test repeated?", "About 6 to 12 weeks"),
            ("Window period?", "4 to 12 weeks"),
            ("HIV latent period?", "5 to 10 years"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "prin_ch07_hiv_theatre",
        "Operating on an HIV Positive or High Risk Patient",
        "11 min read",
        [
            "Post the patient at the end of the operation list (OMS Reference, p153).",
            "Two pairs of disposable sterile latex gloves; double gloving cuts skin contamination about fivefold (p154).",
            "Sharps go into a kidney tray before transfer; no hand to hand passing (p154).",
            "Blood spills: 1% sodium hypochlorite for 30 minutes (p154).",
            "The theater need not be closed or fumigated; clean with 1% sodium hypochlorite (p154).",
        ],
        "Wear the larger glove inside and the smaller one over it: more comfortable double gloving.",
        (
            ["Describe the infection control protocol while operating on an HIV positive patient."],
            ["Operating theater precautions for high risk patients.", "Disinfection of reusable instruments.", "Spill management."],
            ["Why is the patient recovered in theater?", "Concentration of hypochlorite for spills?", "Fluid in suction bottles?"],
        ),
        [
            ("Theater and Personnel", """(`OMS Reference` [p153-p154])

**Theater**

- Post the patient at the **end of the list** for adequate cleaning.
- Waterproof sheet on the table.
- Patient recovers fully in the operating room to keep contamination out of recovery.

**Personnel**

- Exclude staff with lacerations or abrasions on the hands.
- Nonessential people out or kept to a minimum.
- A nurse or technician may stay outside as an extra circulator to fetch drugs and equipment.
- Those not operating: disposable foot covers, cap, mask, plastic gown, gloves, eyewear.
- Operating team additionally: usual scrub and autoclaved gown, **two pairs of single use sterile latex gloves**. Contamination of skin from perforation falls about **fivefold**; larger glove inside, smaller outside.
- Change a blood splattered mask or cap at once."""),
            ("Surgical Technique and After Surgery", """(`OMS Reference` [p154])

- "No touch" technique wherever possible.
- Scissors or cutting diathermy in preference to scalpel.
- Do not hand sharps between surgeon and assistant; place them in a receiver or kidney tray and transfer.
- Meticulous surgery and good hemostasis.

**After surgery**

- Recover in theater; transfer directly to the ward.
- Spills: mop by an experienced gloved person with old linen, towels or newspaper (to incineration in plastic bags); cover with **1% sodium hypochlorite for 30 minutes**; absorb with blotting paper into contaminated waste; wipe floor with soap and water, then 1% hypochlorite.
- Remove shoe covers and gowns before gloves; gloves go with infected waste."""),
            ("Waste, Instruments and Specimens", """(`OMS Reference` [p154])

- Disposable sharps into a rigid puncture proof labelled container for incineration (printed: needles capped after shredding).
- Nonsharp waste (gauze, IV bottles, tubing) into a large labelled bag for incineration.

| Item | Treatment |
|---|---|
| Autoclavable instruments | Autoclave before washing, cool, wash with soap and brush, rinse, re-autoclave |
| Non-autoclavable instruments | 2% glutaraldehyde 1 hour; discard, clean with warm water and detergent, rinse, soak in 2% glutaraldehyde 3 hours |
| Suction bottles | 30 mL of 2% glutaraldehyde or 60 mL of 1% sodium hypochlorite; empty, rinse, autoclave |
| Ventilator tubes | Rinse under tap 5 minutes, then 2% glutaraldehyde 2 hours |
| Laboratory specimens | 10% formalin in leak proof jar, in a sealed bag labelled biohazard |
| Operating room | No closure or fumigation needed; clean table, floor, walls with 1% sodium hypochlorite |
| Hard to disinfect equipment | Cover with aluminum foil or disposable plastic |"""),
            ("Universal Precautions in Theater", """(`OMS Reference` [p154-p155])

- Proper handwashing
- Theater surgical attire
- Waterproof or disposable sheet on the table
- Apply all the above to **every** case, whatever the HIV status."""),
        ],
        [("Routine case versus HIV case", ["Feature", "Routine", "HIV or high risk"],
          [["List position", "Any", "Last"], ["Gloves", "Single pair", "Double"], ["Recovery", "Recovery room", "In the theater"]])],
        "a flowchart of the theater protocol: list last, double glove, no touch technique, kidney tray transfer, spill treatment, waste bags.",
        [
            ("Where is an HIV patient on the list?", "At the end"),
            ("How many glove pairs?", "Two"),
            ("Reduction in contamination with double gloves?", "About fivefold"),
            ("Which glove is larger?", "The inner one"),
            ("Preferred cutting method?", "Scissors or cutting diathermy"),
            ("How are sharps passed?", "Through a kidney tray"),
            ("Spill disinfectant and time?", "1 percent sodium hypochlorite for 30 minutes"),
            ("Glutaraldehyde for ventilator tubes?", "2 percent for 2 hours"),
            ("Fixative for specimens?", "10 percent formalin"),
            ("Must the theater be fumigated afterwards?", "No"),
            ("Disinfectant for theater surfaces?", "1 percent sodium hypochlorite"),
            ("Suction bottle additive?", "30 mL of 2 percent glutaraldehyde or 60 mL of 1 percent hypochlorite"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "prin_ch07_waste_disposal",
        "Biomedical Waste Disposal",
        "10 min read",
        [
            "Aims: disinfection, volume reduction, making waste unrecognizable and recyclables unusable (OMS Reference, p156).",
            "Segregation is the key to hospital waste management (p156).",
            "Colour coding under the Biomedical Waste Rules 1998: yellow, red, blue or white translucent, black (p156-p157).",
            "Infected waste is incinerated or buried deep with bleaching powder or lime (p157).",
            "Sharps go into puncture resistant containers with 1% sodium hypochlorite (p157).",
        ],
        "Sort at the point of use: once mixed, all waste becomes infectious waste.",
        (
            ["Describe the segregation and disposal of biomedical waste."],
            ["Colour coding of waste.", "WHO classification of waste.", "Disposal of sharps."],
            ["Colour bag for soiled waste in a clinic?", "Is a matrix band biohazardous?", "Name the key to waste management."],
        ),
        [
            ("Aims and Classification", """(`OMS Reference` [p156])

**Aims**

1. Disinfection
2. Reduction in bulk
3. Making surgical waste unrecognizable
4. Making dangerous recyclables unusable

**WHO classification**

1. General nonhazardous
2. Sharps
3. Chemical and pharmaceutical
4. Infectious
5. Other hazardous medical wastes"""),
            ("Biohazardous and Non-biohazardous", """(`OMS Reference` [p156])

| Biohazardous | Non-biohazardous (as listed) |
|---|---|
| Blood or secretion soaked items | Matrix band (but into the sharps container) |
| Waste able to cause infection or poisoning | Masks, caps, gloves, napkins |
| Human tissue from surgery | Impression materials |
| Teeth and incidental tissue | X-ray packets |
| Blood soaked cotton rolls, gauze, pellets | Surface covers |
| Bloody gloves | |"""),
            ("Segregation and Colour Coding", """(`OMS Reference` [p156-p157])

- Segregation sorts categories into different containers or bags. Advantages: lower treatment cost, general waste does not become infectious, lower risk to health workers, compliance with guidelines.
- Label bags with the international biohazard symbol.

**Table 7.3 (Bio-medical Waste Rules, 1998)**

| Colour | Container | Waste categories | Treatment (schedule 1) |
|---|---|---|---|
| Yellow | Plastic bag | 1, 2, 3 and 8 | Incineration or deep burial |
| Red | Disinfected container or plastic bag | 3, 6 and 7 | Autoclaving, microwaving or chemical treatment |
| Blue or white translucent | Plastic bag or puncture proof container | 4 and 7 | Autoclaving, microwaving or chemical treatment, then destruction or shredding |
| Black | Plastic bag | 5, 9 and 10 (solid) | Secured landfill |

**Extra (not from the source):** the rules were replaced in 2016 with different colour allotments; quote 1998 only as the textbook answer."""),
            ("Disposal Procedure", """(`OMS Reference` [p156-p157])

- Household noninfective waste: thick polythene bags or plastic cans, like household waste.
- Staff must be trained and aware of the risks.

**Clinic**

- Collect in a small bag, seal after the procedure; disposed in **yellow** plastic trash bags.
- Other waste (gloves, masks, paper towels and barriers) into **blue** bags.
- Sharps into puncture proof containers for incineration.
- Liquid waste into a drain, flushed with water.

**Hospital**

- Infected items (instruments, dressings, syringes, bloodstained bedding and clothing, gloves, masks, caps used with infected or isolated patients) into **orange** bags, **two bags**, to a special chilled infection store, then incinerator.
- Sharps: puncture resistant containers with **1% sodium hypochlorite**, sealed; needles and syringes disinfected and destroyed mechanically first.
- Infected waste from wards, theater, OPD, labs: metallic containers decontaminated by autoclaving, then to the hospital garbage site and daily to municipal sites; clean and disinfect the containers."""),
            ("Methods by Waste Type (Table 7.4)", """(`OMS Reference` [p157])

| Waste | Method |
|---|---|
| Liquid waste, bloody body fluids, suction fluids, excretions and secretions | Deep pit, covered with bleaching powder and lime |
| Solid wastes and dressings | Incineration |
| Laboratory and pathology waste | Deep burial |

**Infected waste:** incineration (a sophisticated burning method) or deep burial with bleaching powder or lime."""),
        ],
        [("Yellow versus red container", ["Feature", "Yellow", "Red"],
          [["Categories", "1, 2, 3, 8", "3, 6, 7"], ["Treatment", "Incineration or deep burial", "Autoclave, microwave, chemical"]])],
        "four colour labelled containers (yellow, red, blue or white, black) with their categories and treatment.",
        [
            ("Aims of waste treatment?", "Disinfect, reduce bulk, make unrecognizable, make recyclables unusable"),
            ("Key to waste management?", "Segregation"),
            ("Yellow bag treatment?", "Incineration or deep burial"),
            ("Red container treatment?", "Autoclaving, microwaving or chemical"),
            ("Black bag destination?", "Secured landfill"),
            ("Blue or white container holds?", "Categories 4 and 7, for shredding after treatment"),
            ("Which rules set the colours?", "Bio-medical Waste Rules, 1998"),
            ("Disinfectant inside a sharps container?", "1 percent sodium hypochlorite"),
            ("Disposal of extracted teeth?", "Biohazardous waste"),
            ("Orange bags hold what?", "Infected hospital waste, double bagged"),
            ("Liquid waste disposal?", "Deep pit with bleaching powder and lime, or drain in a clinic"),
            ("WHO waste groups?", "General, sharps, chemical and pharmaceutical, infectious, other hazardous"),
        ],
    ),
]
