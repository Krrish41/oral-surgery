# -*- coding: utf-8 -*-
"""Chapter 6: Asepsis and Sterilization, part B (OMS Reference, PDF pages 129-135)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_B = [
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "prin_ch06_dry_heat",
        "Dry Heat, Glass Bead, Boiling Water and Hot Oil",
        "9 min read",
        [
            "Dry heat kills by dehydration and oxidation and keeps cutting edges sharp (OMS Reference, p128-p129).",
            "Hot air oven: 160 degrees C takes 60 to 120 minutes; forced air at 190 degrees C takes 12 minutes wrapped and 6 unwrapped (p128).",
            "Glass bead sterilizer: 220 degrees C, 10 seconds for clean small instruments (p129).",
            "Boiling water (100 degrees C) is not recommended for tissue penetrating instruments (p131).",
            "Hot oil: 175 degrees C for 15 minutes; poor sporicidal action and a fire hazard (p131).",
        ],
        "Sharp chisels go to dry heat; autoclaving blunts and rusts them.",
        (
            ["Describe dry heat sterilization with its temperature and time relations."],
            ["Hot air oven.", "Glass bead sterilizer.", "Why is boiling not sterilization?"],
            ["Temperature of a glass bead sterilizer?", "Spore test organism for dry heat?", "Can paper packs go in a hot air oven?"],
        ),
        [
            ("Principle, Advantages and Disadvantages", """(`OMS Reference` [p128-p129])

Heated air transfers heat to the instruments. It is an alternative method, **particularly for sharp instruments**. Action: **dehydration and oxidation** of organisms. Less penetrating and less effective than moist heat.

| Advantages | Disadvantages |
|---|---|
| No rusting if instruments are dried before loading | Time consuming |
| Relatively low cost equipment | High temperature may damage material |
| Keeps sharp edges of cutting instruments such as chisels | Long cycle because air conducts heat poorly and penetrates poorly (Kelsey 1969) |

- Custer and Coyle (1970): carbon steel instruments could lose their hardness because of dry heat."""),
            ("Types", """(`OMS Reference` [p128])

| Type | Detail |
|---|---|
| Dry heat oven (static air) | Coils; heat rises within 60 to 120 minutes at 320 degrees F (160 degrees C) |
| Rapid heat transfer (forced air, high velocity) | 375 degrees F (190 degrees C): within 12 minutes for wrapped items, 6 minutes for unwrapped |"""),
            ("Hot Air Oven", """(`OMS Reference` [p128-p130])

- For items not damaged by high temperature: laboratory glassware, glass syringes, instruments.
- Hot air is a poor conductor with poor penetration: it does not penetrate **grease, oil and powders**.
- Do not sterilize **fabrics** (damaged), **rubber or plastic** (melt).
- Wrapping: clean, dry, heat resistant wrap; aluminum foil, metal and glass containers allowed; wrap loosely so sharps do not puncture; **avoid paper and cloth** (they char). Keep wrapped items sterile until used.
- Spore test weekly with *Bacillus atrophaeus*.
- Temperatures vary within the sterilizer; a **warm-up of at least 20 minutes** is advised (Oliet et al. 1958).

**Temperature and time (Table 6.1, p130, as printed)**

| Temperature in degrees C | Temperature in degrees F | Time in minutes |
|---|---|---|
| 160 | 320 | 120/60 |
| 170 | 340 | 60 |
| 150 | 300 | 150 |
| 140 | 205 | 180 |

**Extra (not from the source):** 140 degrees C is about 284 degrees F, so the printed 205 is an error."""),
            ("Handpieces in Dry Heat", """(`OMS Reference` [p130])

- Some handpieces can be sterilized by dry heat after careful cleaning and lubrication with special heat resistant oils.
- Others with sealed bearings, or pressure lubricated with appropriate oils, can be autoclaved.
- Follow the manufacturer's instructions for cleaning, lubrication and sterilization."""),
            ("Glass Bead Sterilizer", """(`OMS Reference` [p129-p130])

- A heat transfer device: **glass beads, molten metal or salt** in a cup or crucible at **220 degrees C**.
- Small instruments (endodontic files, burs, rotary instruments) are submerged and sterilized in **10 seconds, provided they are clean**.
- Grossman (1974) recommended **salt** media, because metal or glass clinging to an endodontic instrument may block the root canal."""),
            ("Boiling Water and Hot Oil", """(`OMS Reference` [p131])

**Boiling water**

- 100 degrees C at normal pressure; **10 minutes** kills many bacteria and some viruses, including HIV and HBV.
- Bacterial spores need **24 hours**, and even this will not kill many viruses.
- Not recommended for tissue penetrating instruments; cutting instruments lose sharpness.

**Hot oil bath**

- For metallic instruments: **175 degrees C for 15 minutes** submersion.
- Disadvantages: poor penetration, poor sporicidal activity, fire hazard, hard to remove from handpieces without recontamination.
- Not for hypodermic syringes or needles: danger of **oil embolization**."""),
        ],
        [("Autoclave versus hot air oven", ["Feature", "Autoclave", "Hot air oven"],
          [["Temperature and time", "121 degrees C, 15 minutes", "160 degrees C, 60 to 120 minutes"], ["Sharp instruments", "Blunted, corroded", "Edges preserved"],
           ["Fabric and rubber", "Fabric suitable", "Damaged"], ["Spore", "Geobacillus stearothermophilus", "Bacillus atrophaeus"]])],
        "the temperature and time table of dry heat (160, 170, 150, 140 degrees C with their minutes) beside a labelled hot air oven box showing coils and air circulation.",
        [
            ("Mechanism of dry heat?", "Dehydration and oxidation"),
            ("Hot air oven at 160 degrees C: time?", "60 to 120 minutes"),
            ("At 170 degrees C?", "60 minutes"),
            ("Forced air at 190 degrees C for wrapped items?", "12 minutes"),
            ("Forced air at 190 degrees C for unwrapped items?", "6 minutes"),
            ("Which instruments prefer dry heat?", "Sharp cutting instruments such as chisels"),
            ("What does hot air fail to penetrate?", "Grease, oil and powders"),
            ("Why avoid paper packs in dry heat?", "They char"),
            ("Glass bead temperature and time?", "220 degrees C for 10 seconds"),
            ("Why salt instead of glass beads in endodontics?", "Clinging beads may block the canal"),
            ("Boiling time to kill HIV and HBV?", "10 minutes"),
            ("Boiling time to kill spores?", "24 hours"),
            ("Hot oil cycle?", "175 degrees C for 15 minutes"),
            ("Danger of oil sterilized needles?", "Oil embolization"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "prin_ch06_eto_vapor_radiation",
        "Ethylene Oxide, Chemical Vapor and Radiation Sterilization",
        "10 min read",
        [
            "Ethylene oxide kills by alkylation; used for heat sensitive items; toxic, mutagenic, explosive (OMS Reference, p130).",
            "Chemical vapor (Harvey sterilizer or Chemiclave): 127 to 132 degrees C at 20 to 40 psi for 30 minutes, no corrosion (p130-p131).",
            "Gamma rays from cobalt-60 sterilize industrial disposables without appreciable temperature rise (p131).",
            "Ultraviolet rays purify operating room air but penetrate poorly (p131).",
            "Infrared is a form of dry heat with no penetrating ability (p131).",
        ],
        "Never use ethylene oxide where heat sterilization is possible.",
        (
            ["Describe the non heat methods of sterilization."],
            ["Ethylene oxide sterilization.", "Chemiclave.", "Sterilization by radiation."],
            ["Source of gamma rays?", "Other name of chemical vapor sterilizer?", "Why degas after ethylene oxide?"],
        ),
        [
            ("Ethylene Oxide Gas", """(`OMS Reference` [p130])

- Alkaline, noncorrosive, highly penetrating gas that infiltrates packaged devices and kills bacteria, spores and viruses.
- Mechanism: **alkylation**, with denaturation of nucleic acids.
- Toxic, flammable or explosive (**flash point -20 degrees C**); mixing with **carbon dioxide** reduces the fire danger.
- Highly toxic, irritant, mutagenic and potentially carcinogenic; blisters living tissue. **Do not use where heat sterilization is possible.**
- For items that cannot stand heat (printed: sensitive to temperatures greater than 60 degrees): plastics, optics, electricals, flexible fiber endoscopes, photographic equipment.
- Contact time depends on temperature, humidity, pressure and amount of material.
- Plastics need **1 to 7 days to degas** (Roberts and Rendell-Baker 1972); warming hastens it.
- Mainly used by industry to presterilize single use devices.

| Advantages | Disadvantages |
|---|---|
| Penetrates extremely well, even through plastics | High equipment cost |
| Low temperature | Toxicity and need for venting |
| Leaves no residue | Explosive and inflammable |
| Deodorizer | Longer aeration period |
| Comparatively nontoxic (as printed) | |
| Sterilizes heat sensitive plastic and rubber | |

**Extra (not from the source):** "comparatively nontoxic" contradicts the same page, which calls the gas highly toxic; treat it as toxic."""),
            ("Chemical Vapor Sterilization", """(`OMS Reference` [p130-p131])

- Dry saturated steam plus **formaldehyde**; kills bacteria, spores and most viruses by heat and chemical action. Formaldehyde alkylates nucleic acids.
- Takes longer than an autoclave, shorter than dry heat.
- **127 to 132 degrees C (270 degrees F) at 20 to 40 psi for 30 minutes.**
- Also called **Harvey sterilizer or Chemiclave**.
- Solution: 0.23% formaldehyde, 72.38% ethanol (ethylmethyl, ketone solution), acetone, ketone, water and other alcohols.
- Suitable for handpieces, carbon steel and diamond burs, orthodontic wires, bands and pliers.

| Advantages | Disadvantage |
|---|---|
| No corrosion of instruments | Needs adequate ventilation to expel chemical vapors at the end of the cycle |
| Shorter cycle than dry heat | |
| Sterilizes at a low temperature (printed as 73 degrees C), so suits heat sensitive items with plastic parts | |

**Extra (not from the source):** the printed 73 degrees C does not agree with the working range of 127 to 132 degrees C."""),
            ("Ionizing Radiation", """(`OMS Reference` [p131])

- X-rays, **gamma rays** and high speed electrons; for heat labile items; great penetration (Bellamy 1959).
- Used by industry for needles, syringes, swabs, culture plates, catheters in bulk, suture material, cannulas, heat sensitive pharmaceuticals, plastics, disposable heart-lung machines.
- Acts on nuclear DNA and other vital cell components; no appreciable temperature rise.
- High energy gamma rays from **cobalt-60** are used."""),
            ("Nonionizing Radiation", """(`OMS Reference` [p131])

| Feature | Ultraviolet | Infrared |
|---|---|---|
| Action | Absorbed by proteins and nucleic acids, sets up chemical reactions | A form of dry heat |
| Penetration | Low | None |
| Use | Air in operating rooms, water, contaminated surfaces; UV chambers to store sterile packs | Large numbers of syringes sealed in metal containers quickly; mostly air purification; preparing immunizing agents by attenuation |
| Caution | Serious skin burns; protect the eyes | Limited in medicine |

- Printed for UV: all bacteria and viruses are vulnerable to rays "below 3,000 atmospheric pressure".

**Extra (not from the source):** this is a misprint for wavelengths below 3,000 angstrom units."""),
        ],
        [("Ethylene oxide versus chemical vapor", ["Feature", "Ethylene oxide", "Chemical vapor"],
          [["Agent", "Alkylating gas", "Formaldehyde with saturated steam"], ["Temperature", "Low", "127 to 132 degrees C"], ["Aftercare", "Aeration for days", "Ventilate vapors"]])],
        "a comparison chart of ethylene oxide, chemical vapor and irradiation showing agent, mechanism, items suited and main hazard.",
        [
            ("Mechanism of ethylene oxide?", "Alkylation of nucleic acids"),
            ("Flash point of ethylene oxide as printed?", "Minus 20 degrees C"),
            ("Gas mixed with it to reduce flammability?", "Carbon dioxide"),
            ("Degassing time for plastics?", "1 to 7 days"),
            ("Another name for chemical vapor sterilizer?", "Harvey sterilizer or Chemiclave"),
            ("Cycle of chemical vapor?", "127 to 132 degrees C, 20 to 40 psi, 30 minutes"),
            ("Formaldehyde concentration in the solution?", "0.23 percent"),
            ("Main advantage of chemical vapor?", "No corrosion"),
            ("Source of gamma rays?", "Cobalt-60"),
            ("Which items are irradiated industrially?", "Needles, syringes, sutures, catheters"),
            ("Penetration of UV?", "Low"),
            ("Infrared belongs to which type of heat?", "Dry heat"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "prin_ch06_disinfection",
        "Disinfection: Methods and Disinfectants",
        "13 min read",
        [
            "High-level disinfection destroys all pathogens except bacterial endospores on inanimate surfaces (OMS Reference, p132).",
            "Glutaraldehyde 2% (Cidex): 20 minutes disinfects, 6 to 10 hours sterilizes (p133).",
            "Sodium hypochlorite 1:10 freshly prepared is an effective surface disinfectant (p133).",
            "70% alcohol is more effective than higher strengths because water speeds protein denaturation (p133).",
            "Debris, concentration, stability, contact time and neutralization limit every disinfectant (p133).",
        ],
        "No chemical solution replaces heat: clean first, then use the right level of disinfectant.",
        (
            ["Define disinfection. Describe the methods of disinfection and the chemical disinfectants used in oral surgery."],
            ["Glutaraldehyde.", "Chlorhexidine.", "Phenolic compounds.", "Factors affecting disinfectants."],
            ["Define low temperature steam disinfection.", "Why 70% alcohol?", "What is residual activity?"],
        ),
        [
            ("Definition and Heat Methods", """(`OMS Reference` [p132])

> **Disinfection:** "Disinfection (high-level disinfection) is the term used for destruction of all pathogenic organisms, such as vegetative forms of bacteria, mycobacteria, fungi and viruses, but not bacterial endospores, from inanimate surfaces such as walls, furnishings and equipment; and antisepsis is the term applicable to living tissues such as skin and mucous membrane."

| Method | Detail |
|---|---|
| Cleaning | Detergent and clean hot water; removes almost all pathogens including bacterial spores |
| Heat | Simple, reliable for almost anything except living tissue; hot water improves mechanical cleaning |
| Low temperature steam | **73 degrees C for 20 minutes below atmospheric pressure**; kills most vegetative organisms and viruses; coagulated protein is easily removed, making dirty instruments safe to handle before sterilization |
| Chemical agents | Disinfect patient's skin and operator's hands. No available solution will sterilize immersed instruments, and residual solution carried into a wound may damage tissue. Groups: aldehydes, diguanides, phenolics, halogen derivatives |"""),
            ("How Antiseptics and Disinfectants Act", """(`OMS Reference` [p123-p124])

**Mechanisms (Box 6.1)**

1. Coagulation of bacterial proteins
2. Alteration in properties of the bacterial cell wall
3. Binding of sulfhydryl groups essential for enzyme action
4. Competition with essential substrates for important enzymes

**Concentration and therapeutic index**

- Antiseptic effect generally rises with concentration; **alcohol is the exception, maximal at 70%**.
- Potency of a concentration is meaningful only in relation to tissue toxicity (therapeutic index).
- Debris and necrotic tissue reduce penetration; tissue proteins adsorb halogen and metallic antiseptics; anionic soaps neutralize cationic surfactants.

**Temperature and contact time**

- A limited rise in temperature and longer contact enhance activity.
- A rise of **10 degrees C doubles** chemical antibacterial activity, but raises that of **moist heat a hundredfold**."""),
            ("Limitations of Disinfectants", """(`OMS Reference` [p133])

Classified by property as **bactericidal, sporicidal, viricidal, fungicidal**; used on inanimate objects; greater efficiency goes with greater toxicity.

| Limitation | Meaning |
|---|---|
| Inactivation | Debris, blood or pus inactivate; clean first |
| Concentration | Many keep effectiveness only when concentrated, some only at certain temperatures |
| Stability | Dilute unstable agents must be freshly made, or they lose efficacy and grow bacteria and yeasts |
| Adequate contact | Needs an appropriate exposure period |
| Neutralization | Soaps and detergents may neutralize |"""),
            ("Aldehydes, Diguanides and Halogens", """(`OMS Reference` [p132-p133])

| Agent | Facts |
|---|---|
| Formaldehyde | Broad spectrum; hazardous, flammable, irritant to eye, skin, respiratory tract; used up to 50 degrees C; limited sporicidal action; for large heat sensitive equipment (ventilators, suction pumps) excluding rubber and some plastics |
| Glutaraldehyde | Toxic, irritant, allergenic; high-level disinfectant where heat cannot be used; acts on most vegetative bacteria including *M. tuberculosis*, some viruses including HIV and HBV, fungi and spores. **2% (Cidex): 20 minutes disinfection, 6 to 10 hours sterilization** |
| Chlorhexidine | Active against many bacteria including *Staphylococcus aureus* and some Gram-negatives; **not spores, fungi or viruses**; inactivated by soap, pus, plastics; cleans skin and mucosa |
| Hypochlorites | Active against bacteria, spores, fungi, viruses including HBV; readily inactivated by blood, pus, dilution; sodium hypochlorite (household bleach) **1:10, freshly prepared**, for surfaces |

**Chlorhexidine preparations**

- 0.5% in 70% alcohol, or with cetrimide (Cetavlon or Savlon)
- 4% with detergent (Hibiscrub) as preoperative scrub
- 0.2% aqueous solution or 1% gel to suppress plaque and postoperative infection"""),
            ("Alcohols (Low-level Disinfectant)", """(`OMS Reference` [p133-p134])

- Ethanol and isopropyl alcohol; act by **denaturing proteins**; some activity against Gram-positives and Gram-negatives, especially *M. tuberculosis*; **not effective against spores and viruses**.
- Maximum effect needs **10 minutes** contact (Spaulding 1939).
- **70% is more effective than higher strengths** (Lawrence and Block 1968).
- Simply wiping instruments or handpieces does not disinfect: it evaporates.
- Do not soak carbon steel (corrosion) or rubber (absorbs alcohol, later tissue reaction).
- Alcohol can dissolve instrument cements; plastics may harden or swell."""),
            ("Quaternary Ammonium and Phenolic Compounds", """(`OMS Reference` [p134])

**Aqueous quaternary ammonium compounds** (benzalkonium chloride, Zephiran)

- Used as antiseptic and disinfectant; spectrum like alcohols, mainly Gram-positive and some Gram-negative.
- Not effective against spores, viruses, *M. tuberculosis*.
- Strong surfactant: raises cell wall permeability, phosphorus and nitrogen escape; denatures intracellular proteins.
- Effect depends on strength, activity and contact time, often not achieved.
- Contaminated solutions (*Pseudomonas*, *Enterobacter*) have been implicated in nosocomial outbreaks.

**Phenolic compounds** (intermediate level, broad spectrum)

- Phenol is toxic to skin and bone marrow; derivatives are less so but still toxic.
- High concentration: protoplasmic poison, precipitates proteins and destroys cell wall.
- Act on lipophilic viruses, fungi, bacteria, **not spores**; newer synthetics seem active on hydrophilic viruses and are ADA approved for surface or immersion disinfection.
- For walls, floors, furniture; may damage some plastics; do not corrode brass, aluminum, carbon steel.
- **Residual activity:** keeps working for long after application."""),
        ],
        [("Chemical disinfectants at a glance", ["Agent", "Level or use", "Spores", "Key number"],
          [["Glutaraldehyde", "High level", "Killed", "2%, 20 min or 6 to 10 h"], ["Alcohol", "Low level", "Not killed", "70%"],
           ["Phenolics", "Intermediate", "Not killed", "Residual activity"], ["Hypochlorite", "Surfaces", "Killed", "1:10 fresh"]])],
        "a table of the chemical disinfectants with mechanism, spectrum, spore action and working strength.",
        [
            ("What does high-level disinfection not destroy?", "Bacterial endospores"),
            ("Temperature of low temperature steam disinfection?", "73 degrees C for 20 minutes"),
            ("Glutaraldehyde trade name and strength?", "Cidex, 2 percent"),
            ("Glutaraldehyde time for sterilization?", "6 to 10 hours"),
            ("Glutaraldehyde time for disinfection?", "20 minutes"),
            ("Household bleach dilution for surfaces?", "1 to 10, freshly prepared"),
            ("Why is 70 percent alcohol preferred?", "Water speeds protein denaturation"),
            ("Is chlorhexidine sporicidal?", "No"),
            ("Chlorhexidine strength for scrub?", "4 percent with detergent (Hibiscrub)"),
            ("Effect of a 10 degree rise on chemical agents?", "Doubles activity"),
            ("Benzalkonium chloride trade name?", "Zephiran"),
            ("What is residual activity?", "Phenolics keep working long after application"),
            ("Four properties used to classify disinfectants?", "Bactericidal, sporicidal, viricidal, fungicidal"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "prin_ch06_antiseptics",
        "Antiseptics and Common Disinfectants",
        "9 min read",
        [
            "Antiseptics are dilute enough for living tissue and are usually bacteriostatic at that strength (OMS Reference, p134).",
            "Ethanol 70% and isopropyl alcohol 60 to 70% v/v are used on skin; neither is reliably sporicidal or viricidal (p134).",
            "Iodophors (povidone-iodine) are the most effective antiseptics, acting in 5 to 10 minutes (p135).",
            "Hexachlorophene builds up on skin with repeated scrubs; useful in iodine sensitive patients (p135).",
            "One part 5% sodium hypochlorite with nine parts water acts in 3 minutes (p135).",
        ],
        "Iodophor releases free iodine as it is diluted, so a concentrated solution is not a stronger one.",
        (
            ["Define antiseptic. Describe the antiseptics used in oral surgery."],
            ["Iodophor compounds.", "Hexachlorophene.", "Sodium hypochlorite."],
            ["Iodine is complexed with what?", "Which alcohol is more toxic?", "Antiseptic of choice in iodine sensitivity?"],
        ),
        [
            ("Definition and List", """(`OMS Reference` [p134])

> **Antiseptic:** "An antiseptic is a chemical disinfectant (usually bacteriostatic in the concentration it is used) that can be diluted sufficiently to be safe for application to living tissues (intact skin, mucous membranes and wounds) while still retaining its antimicrobial property."

- Less toxic than disinfectants or sterilizing agents.
- Notable agents: alcohols, aqueous quaternary ammonium compounds, hexachlorophene, iodophors."""),
            ("Alcohols and Quaternary Ammonium Compounds", """(`OMS Reference` [p134])

| Feature | Ethyl alcohol | Isopropyl alcohol |
|---|---|---|
| Strength | 70% | 60 to 70% v/v |
| Character | Poor against spores, fungi, viruses | Inflammable secondary alcohol, unpleasant burning taste; about twice as toxic; slightly more germicidal; marked degreasing |

- Used for skin antisepsis before needle puncture; good organic solvents, with benefit mainly from cleansing.
- Need prolonged contact, which rapid evaporation prevents.
- As a rinse after surgical scrub, effect is solvent rather than antibacterial.
- No reliable sporicidal, viricidal or fungicidal action: **not for sterilizing instruments**.

**Benzalkonium chloride (Zephiran):** printed as the most commonly used antiseptic (p134), mainly Gram-positive, well tolerated, but not widely used because of its narrow spectrum."""),
            ("Hexachlorophene", """(`OMS Reference` [p134-p135])

- Used for years for surgical scrubs and site preparation.
- Effective on Gram-positives, less on Gram-negatives and fungi; not on viruses, spores, *M. tuberculosis*.
- Skin bacteria in crevices and follicles begin multiplying immediately after cleansing.
- Repeated scrubs build it up on skin and lower the count (Best 1950; Lowbury and Lilly 1960).
- Solutions can be contaminated by bacteria (Harber 1967).
- Apply to **dry skin**: water plus protein precipitates it (Smylie 1959).
- Valuable for patients sensitive to iodine."""),
            ("Iodophor Compounds", """(`OMS Reference` [p135])

- Intermediate level, broad spectrum; surgical scrub, soaps and surface antisepsis; can discolor surfaces and clothes; usually effective within **5 to 10 minutes**; the most effective antiseptics.
- Iodine complexed with surface active agents such as **polyvinylpyrrolidone** (Betadine, Isodine); activity depends on release of iodine. The film forming carrier prevents staining.
- Skin sensitivity is not a major problem (Boswick 1961).
- Active against most bacteria, spores, viruses and fungi; with hypochlorite the commonest surface disinfectants.
- Concentrated solutions have **less free iodine**, which is released on dilution.
- Appropriate dilution, as printed: "1 : 2: 3 parts of iodophor (Iodine-Povidone-Iodine) and distilled water respectively".
- Advantages: low toxicity, prolonged residual effect, inexpensive, odorless. Builds up with successive scrubs for long lasting action (Geraci 1963)."""),
            ("Chloride Compounds", """(`OMS Reference` [p135])

| Agent | Action |
|---|---|
| Sodium hypochlorite (household bleach) | Rapid (3 minutes) surface disinfectant; highly corrosive, strong odor; one part of 5% solution with nine parts water |
| Chlorous acid and chlorine dioxide | High-level disinfectant in 3 minutes |"""),
            ("Formalin and Common Disinfectants", """(`OMS Reference` [p141])

**Formalin disinfection** is used for seriously contaminated equipment such as anesthesia apparatus.

| Agent | Use and caution |
|---|---|
| Chlorhexidine (Hibitane) | Skin and body tissue; with isopropyl alcohol for efficiency on skin; with cetrimide for detergent action |
| Phenolics | Not for skin or tissue; areas of significant soiling; not in food preparing areas |
| Glutaraldehyde | Heat sensitive instruments such as endoscopes; not for environmental cleaning |
| Isopropyl alcohol | Skin, such as venipuncture |
| Povidone-iodine | Detergent solutions for preoperative skin preparation |
| Hypochlorites (Chloros, Domestos) | Release chlorine; inactivated by organic matter and pus; food preparation, feeding bottles, rubber teats, areas with hepatitis hazard |"""),
        ],
        [("Iodophor versus hexachlorophene", ["Feature", "Iodophor", "Hexachlorophene"],
          [["Spectrum", "Bacteria, spores, viruses, fungi", "Mainly Gram-positive"], ["Residual effect", "Prolonged", "Builds up with repeated scrubs"], ["Special use", "First choice", "Iodine sensitive patients"]])],
        "a spectrum grid of alcohol, quaternary ammonium, hexachlorophene and iodophor against Gram-positive, Gram-negative, TB, spores, viruses and fungi.",
        [
            ("Define antiseptic.", "Chemical disinfectant dilute enough to be safe on living tissue while retaining antimicrobial action"),
            ("Strength of ethanol as skin antiseptic?", "70 percent"),
            ("Strength of isopropyl alcohol?", "60 to 70 percent v/v"),
            ("Which is more toxic, ethyl or isopropyl?", "Isopropyl, about twice"),
            ("Iodine carrier in Betadine?", "Polyvinylpyrrolidone"),
            ("Time for iodophor to act?", "5 to 10 minutes"),
            ("Why dilute an iodophor?", "Free iodine is released on dilution"),
            ("Antiseptic for iodine sensitive patient?", "Hexachlorophene"),
            ("How should hexachlorophene be applied?", "To dry skin"),
            ("Hypochlorite surface solution?", "1 part of 5 percent with 9 parts water, 3 minutes"),
            ("Disinfectant for anesthesia apparatus?", "Formalin"),
            ("Which agent is not for environmental cleaning?", "Glutaraldehyde"),
        ],
    ),
]
