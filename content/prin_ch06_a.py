# -*- coding: utf-8 -*-
"""Chapter 6: Asepsis and Sterilization, part A (OMS Reference, PDF pages 121-132)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_A = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "prin_ch06_definitions_classification",
        "Asepsis and Sterilization: History, Definitions and Instrument Classification",
        "7 min read",
        [
            "Sterilization is the process of destruction or removal of all microbial forms (OMS Reference, p121).",
            "Asepsis is the avoidance of pathogenic organisms; antisepsis inhibits their growth on contact without necessarily giving sterility (p121).",
            "Disinfection reduces viable pathogens to an acceptable level but may not inactivate some viruses and endospores (p121).",
            "Instruments are critical, semicritical or noncritical according to the tissue they contact (p121-p122).",
            "Most postoperative infections are blamed on faulty surgical technique, inadequate asepsis and disinfection (p121).",
        ],
        "Sterilize what penetrates, high-level disinfect what touches mucosa, clean and disinfect what touches skin.",
        (
            ["Define asepsis, antisepsis, disinfection and sterilization. Classify dental instruments by their sterilization requirement."],
            ["Critical, semicritical and noncritical instruments.", "Difference between disinfectant and antiseptic.", "Lister and antisepsis."],
            ["Who laid down the general principles of asepsis?", "Define cleaning.", "Which agent did Lister use?"],
        ),
        [
            ("Historical Background", """(`OMS Reference` [p121])

- General principles of asepsis were laid down in the early 1850s by **Ignaz Semmelweis** (Hungarian obstetrician) in Europe and **Oliver Holmes** in the USA.
- The principles were accepted after **Joseph Lister's** studies on prevention of wound infection (**1865 to 1891**).
- Lister used **phenol (dilute carbolic acid)** first on contaminated wounds, later on all surgical wounds, and nebulized it in the operating room.
- Later additions: steam sterilization, surgical masks, sterile gloves, sterile gowns and sterile drapes.
- Despite new methods, organisms still reach surgical sites. Most postoperative infections are attributed to **faulty surgical technique, inadequate asepsis and disinfection**.
- Success depends on the aseptic technique of all personnel doing invasive procedures, the sterility of all items directly concerned and disinfection of all surfaces and items nearby."""),
            ("Definitions", """(`OMS Reference` [p121])

**Cleaning**

> "It is a process, which removes visible contamination but does not necessarily destroy microorganisms. It is a necessary prerequisite for effective disinfection or sterilization."

**Asepsis**

> "It is the avoidance of pathogenic organisms. It is the term used to describe methods, which prevent contamination of wounds and other sites, by ensuring that only sterile objects and fluids come into contact with them, and that the risk of airborne contamination is minimized."

**Aseptic technique**

> "It aims at excluding all microorganisms. Surgical technique is aseptic when sterile instruments and clothing and \u201cno touch technique\u201d are employed."

**Antisepsis**

> "It is the procedure or application of an antiseptic solution or an agent, which inhibits the growth of microorganisms, while remaining in contact with them, but does not necessarily imply sterility."

Examples: scrubbing up and preparation of operative sites.

**Antiseptic**

> "It is a chemical applied to living tissues, such as skin or mucous membrane, to reduce the number of microorganisms present by inhibition of their activity or by destruction."

**Disinfection**

> "It is a process, which reduces the number of viable pathogenic microorganisms to an acceptable level but may not inactivate some viruses and bacterial endospores."

**Disinfectant**

> "It is a chemical substance, which causes disinfection. It is used on nonvital objects to kill surface vegetative pathogenic organisms but not necessarily spore forms or viruses."

**Sterilization**

> "It is the process of destruction or removal of all microbial forms."

A second wording is given under methods of sterilization (p124):

> **Sterilization:** "Sterilization can be defined as the use of a physical or chemical procedure to destroy all forms of microorganisms including bacteria, spores, fungi and viruses." """),
            ("Classification of Instruments", """(`OMS Reference` [p121-p122])

| Class | Definition | Examples | Processing |
|---|---|---|---|
| **Critical** | Penetrate mucous membrane or contact bone, the bloodstream or other normally sterile internal tissues | Surgical instruments, scalpel, blades, surgical dental burs, needles, periodontal scalers | Sterilize; use single use sterile disposables whenever applicable |
| **Semicritical** | Contact mucous membrane but do not penetrate soft tissues | Mouth mirrors, dental handpieces | Heat sterilize, or use high-level disinfectant |
| **Noncritical** | Contact intact skin | X-ray heads, face bows, pulse oximeter, blood pressure cuff | Clean and disinfect with low or intermediate level disinfectant |"""),
            ("The Reprocessing Cycle", """(`OMS Reference` [p122])

Clearing used instruments from the operatory and preparing them for reuse has **five steps**:

1. Transfer or transport of used items
2. Cleaning and disinfection
3. Preparation and packing
4. Sterilization
5. Storage

Correct cleaning, packaging, sterilizer loading, sterilization or high-level disinfection are needed to ensure patient safety."""),
        ],
        [("Antisepsis, disinfection and sterilization", ["Feature", "Antisepsis", "Disinfection", "Sterilization"],
          [["Applied to", "Living tissue", "Inanimate objects and surfaces", "Instruments only, never skin"],
           ["Spores", "Not necessarily killed", "May survive", "Destroyed"],
           ["Result", "Growth inhibited", "Pathogens reduced to an acceptable level", "All microbial forms destroyed or removed"]])],
        "a three column chart of critical, semicritical and noncritical instruments with two examples and the processing level of each.",
        [
            ("Define sterilization.", "The process of destruction or removal of all microbial forms"),
            ("Define asepsis.", "Avoidance of pathogenic organisms"),
            ("Define antisepsis.", "Application of an antiseptic that inhibits growth while in contact, not necessarily sterile"),
            ("Define disinfection.", "Reduction of viable pathogens to an acceptable level, may not inactivate some viruses and endospores"),
            ("Define cleaning.", "Removal of visible contamination without necessarily destroying organisms"),
            ("What makes surgical technique aseptic?", "Sterile instruments, clothing and the no touch technique"),
            ("Two examples of antisepsis?", "Scrubbing up and preparation of operative sites"),
            ("Who introduced antiseptic wound care with phenol?", "Joseph Lister"),
            ("Who laid down principles of asepsis in Europe and the USA?", "Semmelweis and Oliver Holmes"),
            ("Give two critical items.", "Scalpel blades and surgical burs"),
            ("Is a mouth mirror critical?", "No, semicritical"),
            ("Is a blood pressure cuff critical?", "No, noncritical"),
            ("Can skin be sterilized?", "No, only antisepsis can be achieved"),
            ("How many steps in instrument reprocessing?", "Five"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "prin_ch06_instrument_processing",
        "Instrument Processing: Transport, Cleaning, Packaging and Storage",
        "12 min read",
        [
            "Cleaning is the most effective stage of any decontamination procedure and must precede sterilization (OMS Reference, p123).",
            "Glutaraldehyde or another high-level disinfectant is not recommended as a holding solution (p122).",
            "Washer disinfectors are the safest, most reliable option; an ultrasonic bath is the alternative (p123).",
            "Autoclave packaging must be porous; closed containers and aluminum foil cannot be used (p124).",
            "Sterile packs are stored at least 8 inches off the floor and 18 inches from the ceiling, in date order (p132).",
        ],
        "Sterile does not mean safe and clean: a dirty sterilized instrument still carries endotoxin.",
        (
            ["Describe the processing of contaminated instruments from the operatory to storage."],
            ["Ultrasonic cleaning.", "Packaging of instruments for autoclaving.", "Storage of sterile goods."],
            ["Why are pins and staples not used on packs?", "What is a sterility assurance level?", "Why are instruments presoaked?"],
        ),
        [
            ("Transport of Used Items", """(`OMS Reference` [p122])

- Disposables go into a suitable container; **syringes are destroyed**; **needles are burnt, cut** and discarded into a separate **sharps container**.
- Other used instruments are carried in a **separate tray** from the operatory to the cleaning area.
- Dental Health Care Workers (DHCWs) can be exposed by percutaneous injury, contact with nonintact skin of the hands, or splash to the mucosa of eye, nose or mouth. Handle contaminated instruments carefully."""),
            ("Instrument Processing Area", """(`OMS Reference` [p122])

A dedicated separate area, for quality control and safety, with these sections:

1. Receiving, cleaning and decontamination
2. Preparation and packing
3. Sterilization
4. Storage

- Ideally partitions separate the sections to control traffic and contain contamination from cleaning.
- Space must suit the volume of work; DHCWs need ongoing training and regular monitoring."""),
            ("Receiving, Cleaning and Decontamination", """(`OMS Reference` [p122])

- Wear **puncture resistant heavy-duty utility gloves**, mask, protective eyewear or face shield, and gown or apron.
- Scrub with detergent and water, or use an automated process (**ultrasonic cleaner or washer disinfector**) with chemical agents.
- Visible debris left behind interferes with microbial inactivation and compromises disinfection or sterilization.
- If manual cleaning is delayed, place instruments in a **puncture resistant container** with detergent, disinfectant or enzymatic cleaner so blood does not dry.
- A liquid chemical sterilant or high-level disinfectant (such as glutaraldehyde) is **not recommended** as holding solution."""),
            ("Cleansing Agents", """(`OMS Reference` [p122-p123])

**Soaps and detergents** remove debris by reducing surface tension, emulsifying contaminants which are rinsed off. Soaps are salts of fatty acids; detergents are synthetic compounds.

| Feature | Soaps | Detergents |
|---|---|---|
| Effective pH | 9 or higher | Neutral or slightly acidic |
| With calcium and magnesium | Precipitate, also in weak acid | Compatible |
| Antibacterial action | Not stated | Some act on specific Gram-positives (sodium lauryl sulfate on *Streptococcus pneumoniae*); too narrow to call them disinfectants |

**Other fat solvents:** acetone, ether, xylene. Sometimes expensive, caustic to living tissue and probably less effective overall than soaps and detergents.

**Aldehydes and phenols** are also used to clean instruments; rinse them off thoroughly because they are toxic to living tissue."""),
            ("Methods and Principles of Cleansing", """(`OMS Reference` [p123])

- Proteins and polymolecular structures, especially dried, protect organisms from the sterilizing medium (Lawrence and Block; the year is printed as 1668).
- Remove blood, saliva and necrotic material. Clean bone files and bone burs thoroughly, since particles wedge in crevices.
- Methods: (i) hand scrubbing, usually with a stiff wire brush; (ii) ultrasonic cleaning, which converts electrical energy into vibratory sound waves through a soap solution (Rubbo and Gardner, 1965).

**In a nutshell**

- "Sterile" does not mean safe and clean.
- A heavily loaded item is harder to sterilize than a lightly contaminated one.
- Reduce organic material (bio burden) before sterilization and as soon as possible after use.
- Dried material is much harder to remove than fresh; blood, with iron, acid and sodium chloride, is highly corrosive.
- Sterilized dirty instruments carry endotoxins, "the corpses of bacteria", which trigger strong inflammation.
- **Presoak** in water or enzyme solution to stop saliva and blood drying.
- Avoid scrubbing or washing in still water: it raises the microbial count.
- Washer disinfectors are the safest, most reliable option if monitored and maintained; an ultrasonic bath is the alternative.
- Use disposables once. Treat **endofiles, broaches and burs** as single use items."""),
            ("Packaging for Autoclaving", """(`OMS Reference` [p124])

- Packing prevents contamination after sterilization until opening. Instruments must be **clean but not necessarily dry**.
- **Not usable:** closed (nonperforated) containers such as closed metal trays and capped glass vials, and **aluminum foil**: steam cannot reach inside.
- **Usable:** cassettes, drums, trays open on all sides.
- Material must be porous: fabric, sealed biofilm, paper or muslin pouches, nylon bags and tubing, sterilization wrap, paper-wrapped cassettes.
- Seal by heat or tape. **No pins, staples or paper clips**: they make holes.
- **Hinged instruments are processed open and unlocked.**
- An **internal chemical indicator** goes in every package, plus an external one (indicator tape) if the internal one cannot be seen. Unwrapped loads need an internal indicator in the tray.
- If the pack will be stored, the cycle must end with a **drying phase**, or damp storage causes tarnish, corrosion or rust."""),
            ("Marking of Packs", """(`OMS Reference` [p124])

- Autoclave tape changes color after a cycle; this **does not prove sterilization**, so use it with a cycle sterilization test.
- Label each pack with **contents, date of sterilization, autoclave number and load number** so items can be recalled."""),
            ("Storage of Sterile Goods", """(`OMS Reference` [p132])

- Stored in drawers or containers, in packs or sterile trays; sterility during transport and storage is of utmost importance.
- Keep wrapped until ready for use; handle sterile packs as little as possible.
- Cool packs before storing, or condensation forms inside.
- Pest control against rodents, ants and cockroaches.
- At least **8 inches off the floor** and **18 inches from the ceiling**.
- Store and issue in correct date order, preferably in lockable drums; preset trays and cassettes organize instruments by procedure."""),
        ],
        [("Soaps versus detergents", ["Feature", "Soap", "Detergent"],
          [["Chemistry", "Salt of fatty acid", "Synthetic"], ["pH", "9 or higher", "Neutral or slightly acidic"], ["Hard water ions", "Precipitates", "Compatible"]])],
        "a flowchart: transport, clean and decontaminate, pack with indicator, sterilize, store, with one key rule written under each box.",
        [
            ("Most effective stage of decontamination?", "Thorough cleaning before sterilization"),
            ("How are used needles discarded?", "Burnt, cut and put into a sharps container"),
            ("Name the four sections of a processing area.", "Receiving and decontamination, preparation and packing, sterilization, storage"),
            ("Gloves for instrument cleaning?", "Puncture resistant heavy-duty utility gloves"),
            ("Recommended holding solution to avoid?", "Glutaraldehyde or other high-level disinfectant"),
            ("pH at which soaps work?", "9 or higher"),
            ("Principle of ultrasonic cleaning?", "Electrical energy converted to vibratory sound waves through soap solution"),
            ("What are endotoxins called?", "The corpses of bacteria"),
            ("Can aluminum foil be used in an autoclave pack?", "No, steam cannot penetrate"),
            ("How are hinged instruments processed?", "Open and unlocked"),
            ("Why not staple a pack?", "Holes let microorganisms pass through"),
            ("What must be written on a pack?", "Contents, date, autoclave number, load number"),
            ("Minimum height of storage from floor and from ceiling?", "8 inches and 18 inches"),
            ("Does a color change of autoclave tape prove sterility?", "No"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "prin_ch06_autoclave",
        "Moist Heat Sterilization: The Autoclave",
        "12 min read",
        [
            "Saturated steam under pressure is the most practical, quickest, safest, effective and economic method (OMS Reference, p126).",
            "Three factors: pressure, temperature and time (p127).",
            "At 15 psi steam reaches 121 degrees C and kills all organisms in 15 minutes; 126 degrees C needs 10 and 134 degrees C needs 3 minutes (p127).",
            "Three phases: pretreatment (at least three vacuum pulses), holding time, post-treatment drying (p126-p127).",
            "Disadvantages: blunting and corrosion of sharp instruments, damage to some rubber goods (p126).",
        ],
        "Holding time starts only when every part of the chamber and load has reached the sterilizing temperature.",
        (
            ["Classify methods of sterilization. Describe the principle, types, cycle and monitoring of an autoclave."],
            ["Autoclave.", "Why is moist heat superior to dry heat?", "Sterility assurance level."],
            ["Temperature and pressure of standard autoclaving?", "Name the two types of steam sterilizer.", "What is holding time?"],
        ),
        [
            ("Methods of Sterilization and SAL", """(`OMS Reference` [p124-p126])

- The term sterilization applies only to **instruments, not skin**, where only antisepsis is possible.
- General principle: all items that penetrate soft tissue or bone, or enter or contact blood or other sterile tissue, should be sterilized and be sterile at the point of use.
- **Sterility assurance level (SAL):** the theoretical probability of a living organism on an object after the process is equal to or less than one in a million.

**Extra (not from the source):** the book prints this as "SAL = 10\u00b0", a misprint for 10^-6.

**Sterility is achieved by** (i) heat, (ii) chemicals and (iii) ionizing radiation.

**Most commonly used methods**

1. Steam (moist heat) at raised atmospheric pressure in an autoclave
2. Dry heat or hot air at normal pressure in a dry oven
3. Ethylene oxide
4. Low temperature steam and formaldehyde (LTSF)
5. Irradiation"""),
            ("Principles of Sterilization", """(`OMS Reference` [p126])

- Clean all used instruments and remove all blood and debris first.
- The agent (heat, steam, gas) must touch every surface for the specified time at the specified temperature.
- Sterilizers are regularly serviced by qualified engineers; test temperature, humidity, pressure and gas content as appropriate, and prove elimination of bacteria and spores.
- Follow the manufacturer's instructions strictly.
- Heat is the most common, simple and effective method; transmitted through air, water or oil; used as **moist heat** and **dry heat**."""),
            ("Principle, Advantages and Disadvantages", """(`OMS Reference` [p126])

Water is heated to steam in a closed chamber (autoclave); moist heat kills rapidly, with mass heat transfer as steam condenses. Saturated steam has (i) high penetrating capacity and (ii) gives up much **latent heat** to the surface where it condenses.

| Advantages | Disadvantages |
|---|---|
| Consistently good and reliable results | Blunting and corrosion of sharp instruments |
| Instruments can be wrapped first | Damage to certain rubber goods |
| Time efficient | |
| Good penetration | |"""),
            ("Types and Phases", """(`OMS Reference` [p126-p127])

**Types**

1. Downward (gravitation) displacement sterilizer: nonvacuum type
2. Steam sterilizer with pre and post vacuum processes: **Class B**

**Three phases**

1. **Pretreatment (heat up):** air is virtually expelled by at least three pulses of vacuum and steam, so saturated steam can act in phase two.
2. **Sterilizing (cycle):** actual sterilizing period or **holding time** starts when all parts of chamber and load reach sterilizing temperature; it stays within a specified band throughout (plateau).
3. **Post-treatment (depressurization and drying):** steam or condensed water is removed by vacuum so goods dry rapidly.

**Precautions**

- Trapped air pockets stop steam penetrating porous loads (textiles) and hollow items with long narrow lumina.
- A single vacuum pulse is inadequate for wrapped, hollow or porous loads; **at least three prevacuum pulses** are needed."""),
            ("Pressure, Temperature and Time", """(`OMS Reference` [p127])

- **Pressure:** in psi or kPa (printed: kPa = 0.145 psi, that is, 1 kPa = 0.145 psi).
- **Temperature:** reached and maintained at **121 degrees C (250 degrees F)**. Steam, lighter than air, rises and displaces air so it can penetrate the whole load.
- **Time:** wrapped loads need a minimum of **20 to 30 minutes** after full temperature and pressure.

**Extra (not from the source):** the text calls the sterilizing steam "superheated"; standard autoclaving uses saturated steam, which the same chapter states on p126.

| Temperature | Pressure | Time | Page |
|---|---|---|---|
| 121 degrees C | 15 psi | 15 minutes to kill all organisms | p127 |
| 126 degrees C | not stated | 10 minutes | p127 |
| 134 degrees C | not stated | 3 minutes | p127 |
| 121 degrees C (porous load autoclave) | 20 psi | 20 minutes | p127-p128 |
| 136 degrees C (small portable bench model) | 32 psi | 5 minutes | p127-p128 |
| 273 degrees F (unwrapped, solid, immediate use) | not stated | 3 to 10 minutes; residual air invariably stays | p128 |

- Sterilizable: dressing packs, surgical instruments, laboratory equipment, culture media, pharmaceuticals; liquids if heat does not inactivate them.
- Time also varies with amount of material and thickness of wrap (Perkins 1969 described wrapping and pack placement).
- **Porous load autoclave** items: draping towels, suture materials, cotton rolls, rubber gloves.
- In the **bench model**, steam enters the top and penetrates top to bottom."""),
            ("Why Steam Beats Hot Air", """(`OMS Reference` [p127-p128])

| Point | Moist heat | Dry heat |
|---|---|---|
| Mechanism | Denaturation and coagulation of enzymes and proteins | Destructive oxidation of cell constituents |
| Speed and temperature | Kills faster at much lower temperature | Slower, higher temperature |
| Latent heat | Condensing steam gives much heat, contracts and draws in more steam (negative pressure) | None |
| Penetration | Better: density half that of air, plus negative pressure | Poorer |"""),
            ("Preventing Corrosion", """(`OMS Reference` [p128])

| Author | Addition to reduce corrosion |
|---|---|
| Crawford and Oldenburg (1967) | Ammonia |
| Accepted Dental Therapeutics (1977) | Dicyclohexylammonium nitrate, or cyclohexylamine and decylamine |
| Bertolotti and Hurst (1978) | 2% sodium nitrate |"""),
        ],
        [("Gravity displacement versus prevacuum autoclave", ["Feature", "Downward displacement", "Pre and post vacuum (Class B)"],
          [["Vacuum", "None", "Vacuum pulses before and after"], ["Air removal", "Steam pushes air down", "At least three prevacuum pulses"]])],
        "a time and temperature curve of an autoclave cycle showing the three phases: pulsed heat up, flat holding plateau, depressurization and drying.",
        [
            ("Standard temperature of autoclaving?", "121 degrees C (250 degrees F)"),
            ("Time at 121 degrees C and 15 psi to kill all organisms?", "15 minutes"),
            ("Time at 134 degrees C?", "3 minutes"),
            ("Time at 126 degrees C?", "10 minutes"),
            ("Cycle for a small bench autoclave?", "136 degrees C at 32 psi for 5 minutes"),
            ("Cycle for a porous load autoclave?", "121 degrees C at 20 psi for 20 minutes"),
            ("Minimum time for wrapped loads?", "20 to 30 minutes after reaching temperature and pressure"),
            ("Mechanism of moist heat?", "Denaturation and coagulation of proteins"),
            ("Mechanism of dry heat?", "Destructive oxidation"),
            ("Name the three autoclave phases.", "Pretreatment, sterilizing, post-treatment"),
            ("How many prevacuum pulses?", "At least three"),
            ("Two disadvantages of autoclaving?", "Blunting and corrosion of sharps, damage to rubber"),
            ("What is Class B?", "Steam sterilizer with pre and post vacuum"),
            ("What is SAL?", "Probability of a survivor, one in a million or less"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "prin_ch06_monitoring",
        "Sterilization Monitoring",
        "6 min read",
        [
            "Mechanical, chemical and biological parameters evaluate the conditions and effectiveness (OMS Reference, p128).",
            "Spore test weekly: Geobacillus stearothermophilus for the autoclave (p128).",
            "Bacillus atrophaeus is used for the dry heat sterilizer, also weekly (p129).",
            "Bowie-Dick test uses autoclave tape at 134 degrees C for 3.5 minutes for high vacuum autoclaves (p128).",
            "Correct gauge readings do not ensure sterilization; incorrect readings are the first warning (p128).",
        ],
        "Only a biological indicator tests killing; tape and gauges show exposure and conditions.",
        (
            ["Describe the methods of monitoring sterilization."],
            ["Biological indicators.", "Bowie-Dick test.", "Brown's test."],
            ["Spore used to test an autoclave?", "What color change does Brown's test show?", "How often is spore testing done?"],
        ),
        [
            ("Mechanical Monitoring", """(`OMS Reference` [p128])

- Observe cycle time, temperature and pressure on gauges or displays and note them for each lot.
- Some tabletop sterilizers print these parameters.
- Correct readings do not ensure sterilization; incorrect readings give the first indication of a problem."""),
            ("Biological Monitoring (Spore Testing)", """(`OMS Reference` [p128-p129])

| Sterilizer | Organism | Frequency |
|---|---|---|
| Autoclave | *Geobacillus stearothermophilus* strips or vials | Once a week |
| Dry heat | *Bacillus atrophaeus* strips | Once a week |"""),
            ("Physical and Chemical Tests", """(`OMS Reference` [p128])

- **Thermocouple:** thermometric test and reliable gauge of efficiency. One recording from a thermocouple inside a test pack of towels, a second from the chamber drain; comparing them shows how fast steam penetrates the load.
- **Brown's test:** ampoules of chemical indicator that change from **red through amber to green** at a specific temperature.
- **Autoclave tape:** printed with sensitive ink that changes color at a specific temperature.
- **Bowie-Dick test** (for high vacuum autoclaves): two pieces of tape on a square of paper in the middle of the test pack; at **134 degrees C for 3.5 minutes** bars develop uniformly along the whole strip, showing steam passed freely and rapidly to the center of the load."""),
            ("Indicators in Packs", """(`OMS Reference` [p124])

- Internal chemical indicator in every package.
- External indicator (tape) when the internal one cannot be seen from outside.
- Internal indicator in the tray of unwrapped loads."""),
        ],
        [("Three kinds of monitoring", ["Kind", "What is checked", "Example"],
          [["Mechanical", "Time, temperature, pressure", "Gauges, printout"], ["Chemical", "Color change at temperature", "Brown's ampoule, autoclave tape"], ["Biological", "Spore kill", "Geobacillus stearothermophilus"]])],
        "a three branch chart of sterilization monitoring: mechanical, chemical and biological, with one example and the frequency of spore testing.",
        [
            ("Three parameters groups of monitoring?", "Mechanical, chemical, biological"),
            ("Spore for autoclave?", "Geobacillus stearothermophilus"),
            ("Spore for dry heat?", "Bacillus atrophaeus"),
            ("Frequency of spore testing?", "Once a week"),
            ("Brown's test color sequence?", "Red, amber, green"),
            ("Bowie-Dick cycle?", "134 degrees C for 3.5 minutes"),
            ("Bowie-Dick is used for which autoclave?", "High vacuum"),
            ("Positive Bowie-Dick result?", "Uniform bars along the whole strip"),
            ("Where are thermocouple readings taken?", "Inside a test pack of towels and at the chamber drain"),
            ("Do correct gauge readings ensure sterility?", "No"),
            ("What does autoclave tape show?", "Color change at a specific temperature, not proof of sterility"),
            ("Where does an internal indicator go?", "Inside every package or the tray of an unwrapped load"),
        ],
    ),
]
