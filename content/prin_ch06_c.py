# -*- coding: utf-8 -*-
"""Chapter 6: Asepsis and Sterilization, part C (OMS Reference, PDF pages 135-141)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_C = [
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "prin_ch06_operating_room",
        "Operating Room Protocol: Dress, Fumigation, Barriers and Zones",
        "10 min read",
        [
            "Operation theaters are disinfected by fumigation with 40% formalin for 30 minutes (OMS Reference, p135-p136).",
            "Effective fumigation: humidity over 70%, temperature 30 to 40 degrees C, formaldehyde 5 ppm or more (p136).",
            "About 180 mL of formalin for a room of 1,000 cubic feet (p136).",
            "Four zones: outer, clean, restricted and aseptic (p138).",
            "Backs of gowned staff and areas below the waist are nonsterile; mask and cap are not sterile (p135).",
        ],
        "Once gowned, keep your hands above the waist and never touch your own mask or cap.",
        (
            ["Describe the operating room protocol for asepsis."],
            ["Fumigation of the operation theater.", "Zones of the operation theater.", "Personal protective equipment."],
            ["Why wear conductive shoes?", "Dose of formalin for fumigation?", "Which parts of a gown are nonsterile?"],
        ),
        [
            ("Theater Access and Dress", """(`OMS Reference` [p135])

- Ceiling, walls and floors are regularly disinfected, especially after a contaminated case. Operating rooms should have **two sets of doors**.
- The theater should be safe, efficient, user friendly and as free of bacterial contamination as possible.
- Access to theater and recovery is restricted to theater personnel, who don a **scrub suit** (pants, skirt or pyjama with shirt or blouse), a **surgical cap** covering all hair, a **mask** over nose and mouth, and **theater shoes or shoe covers**.
- **Conductive shoes** prevent build up of static electricity, whose spark could explode volatile anesthetic gases; they also lessen the chance of patient electrocution.
- One tenth of a milliampere of a 60 cycle current can produce ventricular fibrillation (Arbeit et al. 1972); with conductive shoes the surgeon becomes an alternative path for aberrant currents."""),
            ("Conduct at the Table", """(`OMS Reference` [p135])

- After preparing and draping, only those scrubbed, gowned and gloved work at the surgical site.
- **Backs of gowned persons are nonsterile**, as are areas **below the waist** unless gowns are long and back gowns are worn. Keep arms above the waist when not operating.
- Mask and cap are **not sterile**; do not touch them.
- Some operating light handles are detachable and sterilizable for the surgeon; other lights are adjusted by nonscrubbed staff."""),
            ("Fumigation", """(`OMS Reference` [p135-p136])

- By fumigators, or by the **potassium permanganate reaction** technique.
- Started after setting up the instrument (STERI-TRAX). Chemical: **40% formalin**; fumigator set for **30 minutes**.

| Sl. No. | Parameter (Table 6.2) | Optimum level |
|---|---|---|
| 1 | Relative humidity | Over 70% |
| 2 | Temperature | 30 to 40 degrees C |
| 3 | Formaldehyde level | 5 ppm or more |

- **Humidity** is a major factor: minimum 70%; the higher, the better the disinfection. Water in the fumigator with formalin helps maintain it.
- **Temperature:** evaporation of fumigant rises with temperature; a fumigator, which forms mist, makes this less important.
- **Dose:** decided by room size, about **180 mL formalin for 1,000 cubic feet** (10 x 10 x 10 feet)."""),
            ("Masks, Eye, Hair and Foot Protection", """(`OMS Reference` [p136-p137])

- **Masks:** disposable synthetic fiber masks with filters of polyester (Bard Vigilon) or polypropylene (Filtron) are better. Surgical antifog masks with flexible nosebands follow facial contours and filter efficiently. They protect the wearer against blood-borne viruses as part of universal precautions; full-face visors protect better.
- **Eye protection:** for any procedure likely to generate droplets of blood or body fluids; lightweight antifog goggles, glasses or visors that do not obstruct vision.
- **Hair or beard:** long hair tied up and all hair covered by a close fitting synthetic cap; beards completely covered.
- **Footwear:** little evidence that the floor matters for hospital infection; wear clean, comfortable, **anti-slip and antistatic** shoes that fit well, avoid a "bellows effect" and are robust against sharp injury."""),
            ("Antiseptic Environment: Zones and Airflow", """(`OMS Reference` [p138])

| Zone | Area |
|---|---|
| Outer or general access | Patient reception, general office |
| Clean or limited access | Between reception and general office, dispersal area, corridors, staff room |
| Restricted access | Properly clothed theater personnel, anesthetic room |
| Aseptic or operating | The operating theater |

- Air may be **filtered** or passed by an **ultraviolet** device to lower bacterial counts.
- Two airflows: **conventional** and **unidirectional**. Normal turbulent flow maintains humidity, temperature and circulation; an increased rate of air change reduces contaminated particles over the patient.
- Air is pumped in through a filter, leaves by vents at the periphery and **does not return** to the room."""),
        ],
        [("Restricted versus aseptic zone", ["Feature", "Restricted", "Aseptic"],
          [["Who", "Properly clothed theater staff", "Scrubbed team around the table"], ["Area", "Anesthetic room and similar", "Operating theater"]])],
        "four concentric zones of the theater from outer to aseptic, with the fumigation parameters beside them.",
        [
            ("Concentration of formalin for fumigation?", "40 percent"),
            ("Duration of fumigation?", "30 minutes"),
            ("Minimum relative humidity?", "70 percent"),
            ("Temperature for fumigation?", "30 to 40 degrees C"),
            ("Formaldehyde level required?", "5 ppm or more"),
            ("Formalin for 1,000 cubic feet?", "About 180 mL"),
            ("Alternative to a fumigator?", "Potassium permanganate reaction"),
            ("Why conductive shoes?", "Prevent static sparks and reduce electrocution risk"),
            ("Current that can cause ventricular fibrillation?", "0.1 mA at 60 cycles per second"),
            ("Is the surgical mask sterile?", "No"),
            ("Name the four zones.", "Outer, clean, restricted, aseptic"),
            ("Two types of theater airflow?", "Conventional and unidirectional"),
            ("How many sets of doors in an operating room?", "Two"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "prin_ch06_hand_scrub_gloving",
        "Surgical Hand Scrub, Hand Disinfection and Gloving",
        "9 min read",
        [
            "Hand scrub is the first step of aseptic technique and the most important method of controlling hospital infection (OMS Reference, p138).",
            "20 to 30% of surgeons' gloves are punctured by the end of an operation (p138).",
            "Scrub from fingertips to 2 inches above the elbows for about 10 minutes; rinse with arms raised (p138).",
            "Residual soap gives about 3 hours of antibacterial action (p138).",
            "Scrub preparations: 4% chlorhexidine, 7.5% povidone-iodine, 3% PCMX (p138).",
        ],
        "Water must always run from fingertips to elbows: keep the hands higher than the elbows.",
        (
            ["Describe the technique of surgical hand scrubbing and gloving."],
            ["Hand scrub technique.", "Types of surgical gloves.", "Hand disinfectants."],
            ["Purpose of hand scrub?", "What percentage of skin bacteria are inaccessible?", "What is the advantage of double gloving?"],
        ),
        [
            ("Why Scrub", """(`OMS Reference` [p138])

- Hand scrub is the first step toward aseptic technique and, in several studies, the single most important and successful method of controlling spread of infection in hospital.
- **20 to 30%** of surgeons' gloves are punctured by the end of operation (Wise 1959); bacteria from the hands pour into the wound through punctures (Cole and Bernard 1964). Wires and instruments puncture gloves, so clean hands inside are essential.
- **Two purposes:** remove superficial contaminants and loose epithelium (mechanical action of the brush), and reduce the bacterial count on the skin.
- Iodophor scrubs reduce surface count (Selwyn and Ellis 1972). About **20%** of skin bacteria are inaccessible in follicles, crevices and lipids. Residual antiseptic keeps the count low."""),
            ("Scrub Technique Step by Step", """(`OMS Reference` [p138])

1. Remove all jewellery; check nails; remove all gross subnail contamination.
2. Use prepacked soap impregnated scrubs, or reusable ones with a soap dispenser.
3. Scrub the nails first, thoroughly, with a brush.
4. Wet the arms to a few inches above the elbows.
5. Begin at the tip of one finger; scrub all surfaces of the fingers and interfinger webs until the whole hand is done.
6. Continue along the forearm to **2 inches above the elbow**.
7. Scrub the other hand and arm the same way. Never touch a scrubbed area again.
8. Total about **10 minutes** (Dunphy and Way 1973, printed "Dunphey").
9. Discard the brush; rinse with arms elevated above elbow height so water drains from fingertips down. Do not rub; remove only superficial excess soap (residual soap gives about 3 hours of action, Dobson and Shulls 1967).
10. Take the sterile towel from the scrub nurse; dry from the fingertips of one hand down the arm, then the other arm with the **opposite side** of the towel."""),
            ("Hand Disinfection", """(`OMS Reference` [p138-p139])

Preparations that are bactericidal without excessive drying:

| Preparation | Content |
|---|---|
| Hibiscrub and Phisomed | 4% chlorhexidine gluconate |
| Betadine | 7.5% povidone-iodine |
| PCMX | 3% para-chloro-meta-xylenol |
| Soaps | With disinfectants such as hexachlorophene |
| Hibisol lotion 70% | 2.5% chlorhexidine in 70% alcohol, as extra precaution |

- Washing is continued for **5 minutes in running water**, then hands and forearms are dried."""),
            ("Gloving", """(`OMS Reference` [p139])

- Use all protective barriers. Gloves protect the operator from bacteria and viruses in blood, protect the patient from blood-borne viruses and stop the surgeon's skin flora contaminating the wound.
- They may be washed, sterilized and worn again if not punctured or damaged.

| Type | Features |
|---|---|
| Latex | Clear; most common |
| Brown milled rubber | Thinner, better tactile sensation; more fragile, need more frequent change |

- Use the "hand to glove" and "glove to glove" donning techniques.
- **Double gloving** gives extra protection at the cost of sensitivity, dexterity and possible discomfort."""),
        ],
        [("Latex versus brown milled rubber gloves", ["Feature", "Latex", "Brown milled rubber"],
          [["Thickness", "Standard", "Thinner"], ["Tactile sense", "Standard", "Better"], ["Durability", "Common choice", "Fragile"]])],
        "a hand and forearm diagram with numbered arrows from fingertips to 2 inches above the elbow and the direction of water flow.",
        [
            ("Most important method of hospital infection control?", "Hand scrub"),
            ("Percentage of gloves punctured by end of surgery?", "20 to 30 percent"),
            ("Two purposes of scrubbing?", "Remove contaminants and loose epithelium, reduce bacterial count"),
            ("Percentage of skin bacteria inaccessible?", "About 20 percent"),
            ("Where does the scrub start?", "At the tip of one finger"),
            ("How far above the elbow?", "2 inches"),
            ("Duration of scrub?", "About 10 minutes"),
            ("How are arms held during rinsing?", "Raised above elbow height"),
            ("Duration of residual soap action?", "About 3 hours"),
            ("Chlorhexidine strength in Hibiscrub?", "4 percent"),
            ("Povidone-iodine strength for scrub?", "7.5 percent"),
            ("Drawback of double gloving?", "Less sensitivity and dexterity"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "prin_ch06_site_preparation",
        "Preparation of the Surgical Site, Draping and Other Precautions",
        "9 min read",
        [
            "Hair is removed just before skin scrubbing; shaving the night before causes abrasions where bacteria multiply (OMS Reference, p139).",
            "Scrub from the center of the site outward in concentric circles (p139).",
            "Antiseptic mouth preparation matters in rheumatic heart disease, prostheses, dialysis shunts, immunosuppression and debility (p140).",
            "Iodophors are by far the most effective skin preparation and do not interfere with healing (p140).",
            "Handpiece sterilization is difficult; only a few are autoclavable (p140-p141).",
        ],
        "Paint from clean to dirty: center of the incision first, periphery last.",
        (
            ["Describe the preparation of the patient for an oral surgical procedure."],
            ["Draping of the patient.", "Preoperative oral preparation.", "Sterilization of handpieces."],
            ["Which solutions are used on the skin?", "Strength of chlorhexidine mouth rinse before surgery?", "Which patients need bacteremia precautions?"],
        ),
        [
            ("Preparation of the Site", """(`OMS Reference` [p139])

- Remove hair preferably **just before** skin scrubbing; shaving the night before causes small abrasions where resident bacteria multiply.
- Put lubricating ointment in the patient's eyes and cover them; plug the external auditory meatus if bleeding nearby is expected.
- Scrub from the **center outward, concentrically**, to avoid contaminating the scrubbed site."""),
            ("Intraoral Preparation and Skin Solutions", """(`OMS Reference` [p139-p140])

- Iodophor or phenol-alcohol mouth rinses markedly reduce bacteremia at extraction (Zinner 1961; Scopp and Orvieto 1971; Cutcher 1971).

**These transient bacteremias matter little in normal patients but greatly in**

1. History of rheumatic heart disease; prosthetic heart valves; prosthetic hip replacement
2. Dialysis shunts
3. Immunosuppressive therapy
4. Other debilitating diseases

- Reduce the patient's own flora and hospital acquired resistant bacteria to cut postoperative infection.
- **Extraoral procedures:** presurgical scrub; skin prepared with **cetavlon and betadine**.
- **Intraoral surgery:** circumoral preparation first, to stop skin flora reaching the mouth; same solutions; mouth also disinfected with **0.2% chlorhexidine** just before surgery.
- Iodophors are by far the most effective and do not interfere with healing (Prigot and Roc 1962)."""),
            ("Draping", """(`OMS Reference` [p140])

- Purpose: isolate the field from unprepared parts of the body and nonsterile equipment.
- Drape with sterile towels; sterile head cover over the hair; another towel over chest and shoulders.
- Clip suction tubing to this towel so it does not fall or touch nonsterile surfaces.
- Preferably dry the mucosal needle puncture site and apply **chlorhexidine 0.5% or povidone-iodine**."""),
            ("Disposables and Other Precautions", """(`OMS Reference` [p140])

- Disposables come sterile (for example by gamma radiation) and are reliable if from a reputable maker with an unbroken seal. Single use blades and suture needles are recommended.
- **Preoperative gingival care:** clear embrasures of plaque and debris; scale if calculus; give oral hygiene instructions.
- **Antimicrobial mouth rinse** (diguanides such as chlorhexidine): mechanical removal plus antisepsis.
- **Antibiotic prophylaxis:** rely on asepsis and meticulous surgery; avoid antibiotics without a real, specific indication, because of resistance and superinfection."""),
            ("Handpieces", """(`OMS Reference` [p140-p141])

- Saliva, bone debris and bacteria are sucked inside during use; only a few handpieces are autoclavable.
- Autoclaving increases corrosion and makes cleaning harder; they need lubrication afterwards, which may contaminate.
- Boiling oil has been advocated, but oil retained inside ends up in surgical sites.
- **Disinfection of handpieces is not adequate.**"""),
        ],
        [("Extraoral versus intraoral preparation", ["Feature", "Extraoral surgery", "Intraoral surgery"],
          [["First step", "Presurgical scrub of the site", "Circumoral preparation"], ["Solutions", "Cetavlon, povidone-iodine", "Same, plus 0.2% chlorhexidine in the mouth"]])],
        "a face with concentric arrows showing scrubbing from the center outward and the positions of head drape and chest drape.",
        [
            ("When is hair removed?", "Just before the skin scrub"),
            ("Why not shave the night before?", "Abrasions let resident bacteria multiply"),
            ("Direction of scrubbing?", "Center outward, concentrically"),
            ("Which ear precaution is taken?", "Plug the external auditory meatus if bleeding nearby"),
            ("Skin solutions for extraoral surgery?", "Cetavlon and povidone-iodine"),
            ("Chlorhexidine rinse strength before surgery?", "0.2 percent"),
            ("Mucosal puncture site antiseptic?", "Chlorhexidine 0.5 percent or povidone-iodine"),
            ("Name two groups who need bacteremia precautions.", "Prosthetic valves and immunosuppressed patients"),
            ("Why clip suction tubing to the drape?", "So it does not touch nonsterile surfaces"),
            ("Is disinfection enough for handpieces?", "No"),
            ("Common industrial sterilization of disposables?", "Gamma radiation"),
            ("Why avoid unnecessary antibiotics?", "Resistance and superinfection"),
        ],
    ),
]
