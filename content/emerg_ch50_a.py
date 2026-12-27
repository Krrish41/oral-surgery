# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 17, Management of Medical Emergencies
Chapter 50: Hemorrhage and Shock (OMS Reference, PDF pages 1049-1064), part A

1. Hemorrhage: definition, types and hemostasis
2. Coagulation factors and cascade
3. Evaluation of the bleeding patient and screening tests
4. Local hemostasis: mechanical and thermal methods
5. Chemical and systemic hemostatic agents
6. Hemorrhage from major arteries and arterial ligation
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.emerg_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "emerg_ch50_types_hemostasis",
        "Hemorrhage: Definition, Types and Steps of Hemostasis",
        "9 min read",
        [
            "Hemorrhage denotes the escape of blood from a blood vessel; the word is synonymous with bleeding (OMS Reference, p1049).",
            "By vessel: arterial (pulsatile, bright red), venous (dark, even stream), capillary (oozing, no bleeding point) (p1049).",
            "By time: primary at injury, intermediate within 8 hours of stoppage, secondary after 24 hours to several days (p1049).",
            "Four steps of hemostasis: vasoconstriction, platelet plug, clot formation, organization or retraction of clot (p1050).",
            "Primary hemostasis takes seconds; secondary hemostasis is completed in several minutes (p1050).",
        ],
        "A socket that stops bleeding and starts again two days later is secondary bleeding until proved otherwise: look for infection before reaching for another suture, because ligatures cut through softened infected tissue.",
        (
            ["Define hemorrhage. Classify it and describe the mechanism of hemostasis."],
            ["Secondary hemorrhage.", "Primary and secondary hemostasis.", "Spontaneous bleeding."],
            ["How does venous bleeding differ from arterial bleeding?", "What is intermediate bleeding?", "Why is venous flow relatively greater in the face?"],
        ),
        [
            ("Definition", """(`OMS Reference` [p1049])

> **Hemorrhage:** "Hemorrhage (Hemo + rrhage) denotes the escape of blood from a blood vessel. The word hemorrhage is synonymous with bleeding."

- Any damage to the vasculature leads to outflow of blood.
- Blood carries oxygen and nutrients to the tissues and is vital for body functions.
- Loss of blood for any reason beyond a certain point is potentially life-threatening and may lead to **exsanguination**."""),
            ("Classification by Type of Vessel", """(`OMS Reference` [p1049])

| Type | Source | Flow | Colour | Control |
|---|---|---|---|---|
| **Arterial** | Ruptured artery | Pulsatile, brisk | Bright red | As for major arteries |
| **Venous** | Vein | Even stream | Dark | Pressure or ligation |
| **Capillary** | Capillaries | Oozing; no bleeding point can be made out | Bluish bright red | Simple pressure with gauze pads |

- Veins of the facial region lack valves and communicate extensively, so there is relatively more flow from them than elsewhere in the body.
- Capillary bleeding is not severe, but **in coagulation disorders there can be extensive blood loss from capillaries**."""),
            ("Classification by Time", """(`OMS Reference` [p1049])

- **Primary bleeding:** occurs at the time of injury. Hemostatic mechanisms attempt to stop it by forming a clot.
- **Secondary bleeding:** the primary bleeding has stopped once, and the wound starts to bleed again after **24 hours to several days**.
- **Intermediate bleeding:** according to some authors, bleeding occurring **within 8 hours** after stoppage of primary bleeding.

**Causes of secondary bleeding**

1. Dislodgment of clot.
2. Secondary trauma to the wound.
3. **Infection, also the most common reason:** it softens the clot or even erodes the vessel wall. Ligating the vessel may fail because the ligature easily cuts through softened infected tissue.
4. Elevation of the patient's blood pressure enough to overcome the pressure external to the vessel (another common reason).

**Most common causes of intermediate bleeding**

- Loose foreign body in the wound, such as calculus or a broken bone piece.
- Preexisting extensive granulation tissue in the extraction socket.

The chapter heading also names **reactionary bleeding**, but the chapter text does not define it. The book's **Appendix 1** (`OMS Reference` [p1120]) does:

| Type | Definition in Appendix 1 |
|---|---|
| **Primary hemorrhage** | Hemorrhage at the time of surgery |
| **Reactionary hemorrhage** | Hemorrhage within few hours after surgery, when vasoconstriction of damaged blood vessels has ceased |
| **Secondary hemorrhage** | Hemorrhage up to 14 days postoperatively, as a result of infection |"""),
            ("Internal, External and Spontaneous Bleeding", """(`OMS Reference` [p1049-p1050])

1. **Internal or concealed bleeding:** confined within a body cavity and not apparent on the surface.
2. **External bleeding:** blood escaping through a wound in the skin or mucosa.

**Spontaneous bleeding:** bleeding without any provocation, for example in acquired (patients on oral anticoagulant agents, decreased platelet count) and hereditary coagulopathies."""),
            ("Steps of Hemostasis", """(`OMS Reference` [p1050])

1. The injured vessel **constricts** because of spasm in its wall, to reduce blood flow.
2. **Platelets are activated and form a platelet plug**: primary hemostasis.
3. The **clotting mechanism** is activated and a clot forms: completion of secondary hemostasis.
4. **Fibrous organization** of the clot, or retraction of the clot.

**Primary hemostasis**

> "Primary hemostasis is the process of platelet plug formation at the site of injury."

- Occurs within **seconds**.
- Important in stopping blood from small arterioles, venules and capillaries.
- Platelet **adhesion**, **release** of granules and **aggregation** form the primary hemostatic plug.

**Secondary hemostasis**

> "Secondary hemostasis is the activation of clotting process in plasma that ultimately results in the formation of fibrin, which strengthens the primary hemostatic plug."

- Completed in **several minutes**; important in bleeding from larger vessels.
- About **40 substances** affect clotting: **procoagulants** promote it and **anticoagulants** prevent it. They are normally balanced, so blood does not clot inside the body; injury tilts the balance towards coagulation."""),
        ],
        [("Primary versus secondary hemostasis", ["Feature", "Primary", "Secondary"],
          [["Product", "Platelet plug", "Fibrin"], ["Time", "Seconds", "Several minutes"], ["Vessels", "Small arterioles, venules, capillaries", "Larger vessels"]]),
         ("Primary, intermediate and secondary bleeding", ["Feature", "Primary", "Intermediate", "Secondary"],
          [["When", "At injury", "Within 8 hours of stoppage", "After 24 hours to several days"], ["Main cause", "The injury", "Foreign body, granulation tissue", "Infection; also clot loss, trauma, raised pressure"]])],
        "a flowchart of the four steps of hemostasis: vasoconstriction, platelet plug, coagulation and clot, organization or retraction.",
        [
            ("Define hemorrhage.", "Escape of blood from a blood vessel; synonymous with bleeding"),
            ("Colour of arterial blood?", "Bright red, pulsatile and brisk"),
            ("Colour of capillary blood?", "Bluish bright red"),
            ("Why is facial venous flow greater?", "No valves and extensive communication"),
            ("When does secondary bleeding occur?", "After 24 hours to several days"),
            ("Most common reason for secondary bleeding?", "Infection"),
            ("Why may ligation fail in infection?", "The ligature cuts through softened tissue"),
            ("What is intermediate bleeding?", "Bleeding within 8 hours after primary bleeding stops"),
            ("What is concealed bleeding?", "Internal bleeding not apparent on the surface"),
            ("What is spontaneous bleeding?", "Bleeding without any provocation"),
            ("First step of hemostasis?", "Vasoconstriction from vessel wall spasm"),
            ("Last step of hemostasis?", "Fibrous organization or retraction of the clot"),
            ("How fast is primary hemostasis?", "Within seconds"),
            ("How many substances affect clotting?", "About 40"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "emerg_ch50_coagulation",
        "Coagulation Factors and the Coagulation Cascade",
        "9 min read",
        [
            "Coagulation can be broken into four reactions: intrinsic (contact) phase, extrinsic pathway, activation of factor X, and prothrombin to thrombin (OMS Reference, p1050-p1051).",
            "PTT screens the intrinsic limb; PT screens the extrinsic limb (p1050-p1051).",
            "Extrinsic complex: factor VII, calcium and tissue thromboplastin, which activates factor X (p1051).",
            "Thrombin converts fibrinogen to fibrin, further activates factors V, VIII and XIII, and helps platelet aggregation and secretion (p1051).",
            "Vitamin K is the cofactor for factors II, VII, IX and X (p1059); the printed Table 50.1 does not agree with this and is flagged.",
        ],
        "Factor X is the meeting point: everything before it is intrinsic or extrinsic, everything after it is common. Draw the two arms first and join them at factor X.",
        (
            ["Describe the mechanism of coagulation with a diagram of the coagulation cascade."],
            ["Intrinsic pathway.", "Extrinsic pathway.", "Functions of thrombin."],
            ["Which test screens the intrinsic pathway?", "Which factors depend on vitamin K?", "What stabilizes fibrin?"],
        ),
        [
            ("The Four Reactions", """(`OMS Reference` [p1050-p1051])

| Reaction | Name | Events | Screening test |
|---|---|---|---|
| **1** | Intrinsic or contact phase | Mainly factors VIII, IX, XI, XII with calcium and plasma proteins | Partial thromboplastin time (PTT) |
| **2** | Extrinsic pathway (initiation) | Tissue thromboplastin released from injured tissue; a protease complex of factor VII, calcium and tissue thromboplastin activates factor X | Prothrombin time (PT) |
| **3** | Start of the common pathway | Factor X is activated by proteases from reactions 1 and 2 | PT and PTT together |
| **4** | Common pathway | Prothrombin becomes thrombin with factor V, calcium and phospholipids | PT and PTT together |

**Functions of thrombin**

1. Converts fibrinogen into fibrin (main role).
2. Further activates factors V, VIII and XIII.
3. Helps in platelet aggregation and secretion."""),
            ("Coagulation Cascade (Flowchart 50.1)", """(`OMS Reference` [p1051])

**Intrinsic system**

1. Factor XII on a negatively charged surface becomes factor XIIa.
2. Factor XIIa with pre-kallikrein, kininogen and kallikrein converts factor XI to XIa.
3. Factor XIa converts factor IX to IXa.
4. Factor VIII is converted to VIIIa by calcium and thrombin.
5. Factor IXa with VIIIa, calcium and phospholipid acts on factor X.

**Extrinsic system**

1. Tissue factor with factor VII: factor VII becomes VIIa, which acts on factor X.

**Final common pathway**

1. Factor X becomes factor Xa.
2. Factor V becomes Va.
3. Xa with Va, calcium and phospholipid converts **prothrombin to thrombin**.
4. Thrombin converts **fibrinogen to fibrin**.
5. Factor XIII becomes XIIIa (with calcium), giving **stabilized fibrin**."""),
            ("Table 50.1 as Printed", """(`OMS Reference` [p1050])

| No. | Factor name | Half-life | Biosynthesis | Vitamin K dependent |
|---|---|---|---|---|
| I | Fibrinogen | 1.5-6.3 days | Liver | No |
| II | Prothrombin | 2-4 days | Liver, brain | Yes |
| III | Tissue factor | Unknown | Not stated | No |
| IV | Calcium | Not stated | Not stated | No |
| V | Proaccelerin, labile | 12-24 hours | Liver, megakaryocytes | No |
| VI | Proconvertin | 1-5 hours | Liver | Yes |
| VII | Antihemophilic factor | 8-12 hours | Liver, spleen, endothelium, reticuloendothelial cells | No |
| VIII | Christmas factor | 15-24 hours | Liver | Yes |
| IX | Stuart-Prower factor | 2-9 hours | Liver | Yes |
| X | Plasma thromboplastin antecedent | 40-84 hours | Liver | No |
| XI | Hageman factor | 48-52 hours | Liver | No |
| XII | Fibrin-stabilizing factor | 4.5-12 days | Liver, megakaryocytes | No |

**Source error (extra, not from the source):** the names from VI onwards are shifted by one row. Standard nomenclature is: VII proconvertin (stable factor), VIII antihemophilic factor, IX Christmas factor, X Stuart-Prower factor, XI plasma thromboplastin antecedent, XII Hageman factor, XIII fibrin-stabilizing factor; there is no factor VI. The chapter's own text agrees: it names factor VIII deficiency as hemophilia A and factor IX deficiency as Christmas disease (p1057), and gives factors II, VII, IX and X as vitamin K dependent (p1059). In the exam and viva, use the standard names."""),
        ],
        [("Intrinsic versus extrinsic pathway", ["Feature", "Intrinsic", "Extrinsic"],
          [["Trigger", "Contact with negatively charged surface", "Tissue thromboplastin from injured tissue"], ["Main factors", "VIII, IX, XI, XII", "VII"], ["Test", "PTT", "PT"]])],
        "the coagulation cascade: intrinsic and extrinsic arms meeting at factor X, then thrombin, fibrin and factor XIII.",
        [
            ("How many reactions does the source use?", "Four"),
            ("What is reaction 1?", "Intrinsic or contact phase"),
            ("What is reaction 2?", "Extrinsic pathway"),
            ("Test for the intrinsic limb?", "Partial thromboplastin time"),
            ("Test for the extrinsic limb?", "Prothrombin time"),
            ("Components of the extrinsic complex?", "Factor VII, calcium and tissue thromboplastin"),
            ("What converts prothrombin to thrombin?", "Factor Xa with factor V, calcium and phospholipid"),
            ("Main role of thrombin?", "Fibrinogen to fibrin"),
            ("Which factor stabilizes fibrin?", "Factor XIII"),
            ("Factor I?", "Fibrinogen"),
            ("Factor IV?", "Calcium"),
            ("Vitamin K dependent factors?", "II, VII, IX and X"),
            ("Deficiency of factor VIII?", "Hemophilia A"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "emerg_ch50_evaluation",
        "Evaluation of the Bleeding Patient and Screening Tests (BT, Platelets, PT, PTT)",
        "10 min read",
        [
            "Evaluation asks whether the fault lies in the vessel wall, the platelets or coagulation; laboratory tests supplement, never supersede, history and examination (OMS Reference, p1051).",
            "Bleeding time over 10 minutes means increased risk (p1052).",
            "Normal platelet count 150,000-450,000 per cu mm; minor oral surgery is safe above 80,000-100,000 (p1052).",
            "Normal PT 12-14 seconds; normal PTT under 45 seconds (p1052).",
            "Petechiae and ecchymoses suggest vessel or platelet faults; joint hemorrhage is virtually diagnostic of severe hereditary coagulation disorder (p1052).",
        ],
        "Ask about previous extractions: an uneventful extraction is a passed hemostatic test, and prolonged bleeding after one is the history that should send you to the laboratory.",
        (
            ["How will you evaluate a patient with a bleeding tendency before oral surgery?"],
            ["Screening tests for hemostasis.", "Platelet count and its significance.", "Prothrombin time and partial thromboplastin time."],
            ["Normal platelet count?", "What prolongs bleeding time?", "What prolongs PT?"],
        ),
        [
            ("History", """(`OMS Reference` [p1051-p1052])

The evaluation seeks to place the abnormality in: (1) the vessel walls, (2) the platelets or (3) the process of coagulation.

**Questions to ask**

1. Is there a personal or family history of a bleeding tendency?
2. Has the patient had surgery or dental extractions previously?
3. Is there a history of hematuria, gastrointestinal hemorrhage, easy bruising, hemarthrosis, menorrhagia or epistaxis?
4. Is there a history of cancer or collagen vascular disease?
5. What medications is the patient taking or has taken recently?
6. Is the patient on a special diet?"""),
            ("Physical Examination", """(`OMS Reference` [p1052])

- Note any adenopathy, splenomegaly or hepatomegaly.
- Assess hepatic insufficiency: jaundice, telangiectasias, gynecomastia, testicular atrophy or any other stigma of liver disease.
- Assessment of the **skin and mucosal surface is mandatory**.

| Sign | Suggests |
|---|---|
| Small capillary hemorrhages from pinhead size (**petechiae**) to large areas (**ecchymoses**) in skin and soft tissues | Abnormality of vessels or platelets |
| Hemorrhage into **synovial joints** | Virtually diagnostic of a severe hereditary coagulation disorder |"""),
            ("Bleeding Time and Platelet Count", """(`OMS Reference` [p1052])

**Bleeding time (BT)**

- A sensitive measure of platelet function, with a usually linear relationship to platelet count.
- BT **more than 10 minutes**: increased risk of bleeding.
- Methods: **Ivy, Duke and template**.
- Needs an expert technician; small differences in technique have a big effect on the result.
- Prolonged in **thrombocytopenia, von Willebrand disease and platelet dysfunction**.

**Platelet count**

| Count per cu mm | Effect |
|---|---|
| 150,000-450,000 | Normal |
| 50,000-100,000 | Mild prolongation of BT; bleeding after severe trauma or surgery |
| Below 50,000 | Easy bruising, petechiae and ecchymoses during trauma or surgery |
| Below 20,000 | Appreciable incidence of spontaneous bleeding, which may be intracranial or other internal bleeding |

**Dental threshold:** minor oral surgery can be safely done if the count is above **80,000-100,000 per cu mm**; otherwise the patient needs transfusion of platelet-rich plasma."""),
            ("Prothrombin Time and Partial Thromboplastin Time", """(`OMS Reference` [p1052])

| Feature | Prothrombin time (PT) | Partial thromboplastin time (PTT) |
|---|---|---|
| Screens | Extrinsic limb (factors V, VII, X) and factors I, II, V of the common pathway | Intrinsic limb (factors VIII, IX, X, XI, XII) and factors I, II, V of the common pathway |
| Normal | **12-14 seconds**, read against a control | **Less than 45 seconds** |
| Prolonged in | Warfarin therapy, vitamin K deficiency, deficiency of factor V, VII, X, prothrombin or fibrinogen | Hemophiliacs |

- General guideline for dental procedures: PT should be **less than 1 to 1.5 of the control value**.
- **Both PT and PTT prolonged:** suspect deficiency of factor II, V, X or vitamin K, or liver disease.
- PTT is relatively insensitive: a **70% decrease** in factor levels may still give a normal result, so small changes may be very significant.
- Abnormal screening tests are followed by specific tests (bioassays of coagulation factors) with a hematologist."""),
        ],
        [("PT versus PTT", ["Feature", "PT", "PTT"],
          [["Pathway", "Extrinsic", "Intrinsic"], ["Normal", "12-14 seconds", "Under 45 seconds"], ["Classic cause", "Warfarin, vitamin K deficiency", "Hemophilia"]])],
        "a table-chart of the four screening tests with normal values: BT, platelet count, PT and PTT.",
        [
            ("Bleeding time measures what?", "Platelet function"),
            ("Risk level for bleeding time?", "More than 10 minutes"),
            ("Name methods of bleeding time.", "Ivy, Duke, template"),
            ("Normal platelet count?", "150,000-450,000 per cu mm"),
            ("Count for spontaneous bleeding?", "Below 20,000 per cu mm"),
            ("Safe count for minor oral surgery?", "Above 80,000-100,000 per cu mm"),
            ("Normal PT?", "12-14 seconds"),
            ("Normal PTT?", "Less than 45 seconds"),
            ("PT limit for dental procedures?", "Less than 1 to 1.5 of control"),
            ("PTT is prolonged in?", "Hemophilia"),
            ("Both PT and PTT prolonged?", "Factor II, V, X or vitamin K deficiency, or liver disease"),
            ("What does a joint bleed suggest?", "Severe hereditary coagulation disorder"),
            ("Can tests replace history?", "No, they supplement it"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "emerg_ch50_local_mechanical",
        "Local Hemostasis: Mechanical and Thermal Methods",
        "12 min read",
        [
            "Most surgical bleeding is caused by ineffective local hemostasis; direct control at the site is the best method (OMS Reference, p1052).",
            "Pressure is held firmly over a gauze pack for at least five minutes (p1053).",
            "Posterior nasopharyngeal bleeding: no. 20 Foley catheter with the balloon inflated with about 30 mL saline (p1053).",
            "Large pulsatile arteries: 3-0 black silk; the external carotid needs double transfixion sutures (p1053).",
            "Vessel sealing systems seal vessels up to 7 mm; the argon beam coagulator controls vessels under 3 mm (p1054).",
        ],
        "Press and wait five full minutes by the clock. Lifting the pack every minute to look pulls off the forming clot.",
        (
            ["Describe the local methods of controlling hemorrhage in oral surgery."],
            ["Pressure as a hemostatic method.", "Embolization.", "Electrocautery.", "Vessel sealing system."],
            ["How long should pressure be applied?", "What size Foley catheter is used for nasopharyngeal packing?", "What is the major risk of embolization?"],
        ),
        [
            ("Principles", """(`OMS Reference` [p1052-p1053])

- With normal coagulation, control depends on vessel contraction, retraction and clot formation.
- **Complete hemostasis must be achieved before closure** of the wound.
- Direct control at the site of injury is the best method.
- Surgical bleeding is mostly caused by ineffective local hemostasis.

**Hemostatic agents:** (1) local and (2) systemic.

**Local techniques:** (1) mechanical, (2) thermal, (3) chemical."""),
            ("Pressure and Packing", """(`OMS Reference` [p1053])

- Pressure counteracts the hydrostatic pressure in the vessel until a clot can occlude the opening.
- Apply firmly, directly over the bleeding site, over a gauze pack for **at least five minutes**; do not keep lifting the pack.
- Post-traumatic nasopharyngeal or pharyngeal bleeding from maxillofacial trauma: **nasal packing**.

**Posterior nasopharyngeal pack**

1. Insert a **no. 20 Foley catheter** through one nostril into the nasopharynx.
2. Inflate the balloon with about **30 mL of saline**.
3. Apply traction: the balloon lodges in the nasopharynx and tamponades the bleeding.
4. Add anterior nasal packing if the bleeding point is anterior to the pressure area.

**Fractures**

- Bleeding from the inferior dental artery in mandibular fractures usually stops spontaneously or with pressure packs.
- Severe maxillofacial bleeding from facial fractures may be tamponaded by temporary or definitive reduction and fixation."""),
            ("Hemostats, Sutures and Ligation", """(`OMS Reference` [p1053])

**Hemostat (mosquito artery) forceps**

- Designed to catch bleeding points; straight or curved.
- Curved ones are used more: versatile and easy to tie a ligature around the tip.
- Small vessels: electrosurgical thermocoagulation after catching. Large vessels: ligation.

**Ligature materials**

| Vessel | Material |
|---|---|
| Large pulsatile artery | Non-absorbable, for example **3-0 black silk** |
| Smaller vessel | **3-0 catgut** or polyglactin |
| Large pulsatile artery such as the external carotid | **Double transfixion suture** through the vessel wall, to prevent slipping |

Non-absorbable material in an infected wound can lead to extrusion or sinus tract formation."""),
            ("Embolization", """(`OMS Reference` [p1053])

**Agents:** steel coils, polyvinyl alcohol foam, gel foam, silicon spheres, methyl methacrylate.

**Technique**

1. Angiography localizes the exact bleeding point.
2. The **femoral artery** is percutaneously punctured.
3. A guidewire is inserted, followed by a **100 cm** long catheter.
4. The catheter is manoeuvred into branches of the external carotid under constant fluoroscopic control.
5. Contrast is injected and films are obtained.
6. The mapped lesion is embolized superselectively.

- Vessels usually catheterized for oral and perioral lesions: **facial, lingual, transverse facial and internal maxillary** arteries.
- **Major risk:** stray particles reaching normal territories through transcranial collaterals, including the internal carotid and vertebral systems. Careful mapping and superselective technique reduce it."""),
            ("Thermal Methods", """(`OMS Reference` [p1053-p1054])

| Method | Key facts |
|---|---|
| **Cautery** | Heat denatures proteins and coagulates tissue; heat passes by conduction. Electrocautery has replaced direct heat; without an electrosurgery unit a dental burnisher-like instrument can be heated over a flame and applied |
| **Electrosurgery** | Heating by induction from an alternating current; applied directly or touched to a hemostat holding the point; causes tissue destruction, burning smell and smoke; **cannot control large vessels** |
| **Cryosurgery** | **-20 to -180 degrees C**; cryogenic necrosis of tissues, capillaries, arterioles and venules from dehydration and denaturation of lipid molecules; specially used for superficial hemangiomas |
| **Argon beam coagulator** | Monopolar current through argon gas; controls vessels **under 3 mm** without hemostats or ligatures; tip held about **1 cm** from tissue; less carbonization; **1-2 mm eschar** that resists rebleeding; risk of **gas embolism** if the tip touches tissue |
| **Lasers** | Usually bloodless surgery: coagulate small vessels while cutting |"""),
            ("Clips, Vessel Sealing and Plasma Systems", """(`OMS Reference` [p1054])

- **Vessel ligating clips (Ligaclips):** titanium clips that permanently seal the vessel mechanically; applied with a clip applicator that compresses the clip like a staple without damaging the wall; efficient compared with tying.
- **Vessel sealing system (LigaSure, EnSeal):** electrical energy whose current is adjusted to tissue impedance; high flow current and low voltage, with computer feedback **200 times or more per second**; seals and divides vessels **up to 7 mm** without ligation.
- **Plasma coagulation and tissue management system:** radiofrequency energy makes a plasma field of ionized particles of normal saline that disrupt molecular bonds; bipolar, so current does not pass through the body; tissue temperature **40-70 degrees C**, enough for cutting and coagulation; no return current, so no burns or pacemaker problems."""),
        ],
        [("Electrosurgery versus argon beam", ["Feature", "Electrosurgery", "Argon beam"],
          [["Contact", "Direct or through hemostat", "About 1 cm away"], ["Vessel limit", "Not large vessels", "Under 3 mm"], ["Special risk", "Tissue destruction, smoke", "Gas embolism"]])],
        "a ladder of local mechanical and thermal methods: pressure, packing, hemostat, ligature, embolization, cautery, electrosurgery, cryosurgery, argon, laser, clips and sealers.",
        [
            ("Best method of hemostasis?", "Direct control at the site of injury"),
            ("Minimum time for pressure?", "Five minutes"),
            ("Foley size for nasopharyngeal packing?", "No. 20"),
            ("Saline volume in the balloon?", "About 30 mL"),
            ("Ligature for a large pulsatile artery?", "3-0 black silk"),
            ("Ligature for smaller vessels?", "3-0 catgut or polyglactin"),
            ("How is the external carotid tied securely?", "Double transfixion suture"),
            ("Access artery for embolization?", "Femoral"),
            ("Major risk of embolization?", "Stray particles through transcranial collaterals"),
            ("Temperature range of cryosurgery?", "-20 to -180 degrees C"),
            ("Vessel size for argon beam?", "Under 3 mm"),
            ("Vessel size for sealing systems?", "Up to 7 mm"),
            ("Material of ligating clips?", "Titanium"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "emerg_ch50_agents",
        "Chemical Local Hemostatics and Systemic Agents (Blood Products)",
        "13 min read",
        [
            "Monsel's solution is ferric subsulfate; Mann hemostatic is tannic acid, alum and chlorobutanol (OMS Reference, p1054).",
            "Gelfoam has no intrinsic hemostatic action; Oxycel is applied dry and inhibits epithelialization; Surgicel does not (p1054-p1055).",
            "Topical adrenaline 1:1,000 on gauze; injected 1:80,000-1:200,000 with local anesthetic (p1055).",
            "One unit of platelet-rich plasma raises the count by about 7,000-10,000 per cu mm (p1055).",
            "FFP unit 150 mL contains all coagulation factors; cryoprecipitate 15 mL contains factor VIII, fibrinogen, factor XIII and VWF (p1055).",
        ],
        "Pick the dressing by the surface: over an epithelial surface use Surgicel, not Oxycel, and keep Oxycel dry, because the acid formed on wetting inactivates thrombin.",
        (
            ["Classify hemostatic agents and describe the chemical and systemic agents used in oral surgery."],
            ["Surgicel and Oxycel.", "Gelfoam.", "Bone wax.", "Fibrin glue.", "Fresh frozen plasma and cryoprecipitate."],
            ["What is Monsel's solution?", "What does fibrin glue contain?", "How much does one unit of platelet-rich plasma raise the count?"],
        ),
        [
            ("Astringents and Styptics", """(`OMS Reference` [p1054])

| Agent | Action and use |
|---|---|
| **Monsel's solution** | Ferric subsulfate; precipitates proteins; good for capillary bleeding and post-extraction bleeding in medullary bone |
| **Tannic acid** | Precipitates proteins and causes clot formation; a home remedy or telephone advice until the patient reaches the clinician: bite on a folded **tea bag** |
| **Mann hemostatic** | Mixture of tannic acid, alum and chlorobutanol |
| **Silver nitrate, ferric chloride** | Minimal capillary bleeding |"""),
            ("Bone Wax, Thrombin and Gelfoam", """(`OMS Reference` [p1054])

**Bone wax**

- For troublesome bleeding from a bony canal where the vessel cannot be occluded.
- A small quantity acts by **mechanical occlusion** of the canal.
- Large quantities can cause **foreign body granuloma and infection**: use judiciously.

**Thrombin**

- Topical; converts fibrinogen into a fibrin clot.
- Very kind to tissues and quite effective.
- Applied by a pack, gelatin sponge or Surgicel.

**Gelfoam**

- Sponge made from **gelatin**; **no intrinsic hemostatic action**.
- Works by its large surface area in contact with blood; swells, exerts pressure and acts as a scaffold for the fibrin network.
- Absorbed by phagocytosis.
- Moisten in saline or thrombin before application and remove all air from the interstices."""),
            ("Oxycel, Surgicel and Fibrin Glue", """(`OMS Reference` [p1054-p1055])

| Feature | Oxycel | Surgicel |
|---|---|---|
| Nature | Oxidized cellulose | Sterile knitted fabric from controlled oxidation of regenerated cellulose (glucose polymer based) |
| Action | Releases cellulosic acid with marked affinity for hemoglobin, forming an artificial clot | Binds hemoglobin to oxycellulose, expands into a gelatinous mass that scaffolds and stabilizes the clot |
| Application | Dry; acid formed on wetting inactivates thrombin and other agents | Dry or soaked in thrombin |
| Epithelialization | **Inhibits it**: not for epithelial surfaces | **Does not inhibit it** |
| Removal | Not stated | Liquefaction and phagocytosis over 1 week to 1 month |

**Fibrin glue**

- Biological adhesive with **thrombin, fibrinogen, factor XIII and aprotinin**.
- Thrombin makes an unstable fibrin clot; factor XIII stabilizes it; aprotinin prevents its degradation.
- Fibroblasts move through the fibrin meshwork and form a permanent collagen framework.
- Virtually no risk of viral transmission (plasma components are pasteurized) and little or no antigenicity."""),
            ("Adrenaline", """(`OMS Reference` [p1055])

- Topical adrenaline (epinephrine) causes **vasoconstriction**.
- Gauze pack with **1:1,000** over oozing sites.
- Injected with local anesthetic at **1:80,000 to 1:200,000**.
- Extensive or undiluted application can cause systemic effects.
- **Should not be used in patients with hypertension or preexisting cardiac disease** (as stated in the source).
- The vasoconstriction is reversible: watch for recurrent bleeding when it wears off."""),
            ("Systemic Agents: Blood and Blood Products", """(`OMS Reference` [p1055])

**Whole blood**

- For excessive loss with symptoms of hypovolemic shock; also when specific components are not available. Fresh whole blood contains all coagulation factors.
- Type and cross-match; test for **hepatitis B, C and HIV**.
- Banked blood is a **poor source of platelets**. The source states factors II, VII, IX and XI are stable in banked blood.
- **Fresh whole blood:** given within **24 hours** of donation; rarely indicated now.
- One unit of platelet concentrate has more viable platelets than one unit of fresh whole blood, but is an inadequate source of factor VIII.

**Platelet-rich plasma**

- Raise platelets to **50,000-100,000 per cu mm** for continued protection.
- From donated whole blood or by plasmapheresis.
- Concentrates are viable **3 days** at room temperature; refrigeration reduces viability.
- Infuse quickly through a short IV transfusion set with no filter.
- One unit raises the count by about **7,000-10,000 per cu mm**.

**Fresh frozen plasma (FFP)**

- A unit (**150 mL**), usually from one donor: all coagulation factors, including 200 u factor VIII, 200 u factor IX and 400 mg fibrinogen.
- Stored at **-30 degrees C**; infuse within **2 hours** of thawing.

**Cryoprecipitate**

- **15 mL** vial: about 100 u factor VIII, 250 mg fibrinogen, factor XIII and von Willebrand factor.
- Stored at **-30 degrees C**.
- Each bag from a single donor, **not virally inactivated**: substantial risk of viral transmission."""),
            ("Systemic Agents: Drugs", """(`OMS Reference` [p1055])

Both are of **doubtful efficacy**.

- **Adrenochrome monosemicarbazone** (1 mg/mL injection): 2 mL 6 hourly before the surgical procedure.
- **Ethamsylate:** reduces capillary bleeding when platelet numbers are normal; probably corrects abnormal platelet adhesion."""),
        ],
        [("Gelfoam, Oxycel and Surgicel", ["Feature", "Gelfoam", "Oxycel", "Surgicel"],
          [["Base", "Gelatin", "Oxidized cellulose", "Oxidized regenerated cellulose"], ["Apply", "Moist", "Dry", "Dry or with thrombin"], ["Epithelium", "Not stated", "Inhibits", "Does not inhibit"]]),
         ("FFP versus cryoprecipitate", ["Feature", "FFP", "Cryoprecipitate"],
          [["Volume", "150 mL", "15 mL"], ["Contents", "All coagulation factors", "Factor VIII, fibrinogen, XIII, VWF"], ["Storage", "-30 degrees C", "-30 degrees C"]])],
        "a tree of hemostatic agents: local (mechanical, thermal, chemical) and systemic (whole blood, platelets, FFP, cryoprecipitate, drugs).",
        [
            ("What is Monsel's solution?", "Ferric subsulfate"),
            ("Components of Mann hemostatic?", "Tannic acid, alum, chlorobutanol"),
            ("Home measure for socket bleeding?", "Bite on a folded tea bag"),
            ("How does bone wax act?", "Mechanical occlusion of the bony canal"),
            ("Risk of excess bone wax?", "Foreign body granuloma and infection"),
            ("Does Gelfoam have intrinsic hemostatic action?", "No"),
            ("Why is Oxycel applied dry?", "Acid formed on wetting inactivates thrombin"),
            ("Which can be used on epithelium, Oxycel or Surgicel?", "Surgicel"),
            ("Contents of fibrin glue?", "Thrombin, fibrinogen, factor XIII, aprotinin"),
            ("Topical adrenaline concentration?", "1:1,000"),
            ("Platelet rise per unit?", "7,000-10,000 per cu mm"),
            ("Platelet viability at room temperature?", "3 days"),
            ("Volume of a unit of FFP?", "150 mL"),
            ("When is FFP used after thawing?", "Within 2 hours"),
            ("Which systemic drugs are of doubtful efficacy?", "Adrenochrome monosemicarbazone and ethamsylate"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "emerg_ch50_arteries",
        "Control of Hemorrhage from Major Arteries and Arterial Ligation",
        "15 min read",
        [
            "Greater palatine artery: make palatal incisions parallel to it; control with a tie-over pressure pack for 24-48 hours (OMS Reference, p1056).",
            "Lingual artery is ligated in Lesser's triangle: digastric tendon, posterior border of mylohyoid and hypoglossal nerve (p1056).",
            "Facial artery is ligated where it crosses the lower border just anterior to masseter; incision 1-2 cm below the border protects the marginal mandibular nerve (p1056).",
            "External carotid can be ligated in the carotid triangle above the superior thyroid artery, or higher in the retromandibular fossa (p1057).",
            "Unilateral ligation does not stop bleeding completely because of anastomoses across the midline (p1057).",
        ],
        "In the carotid triangle the internal carotid has no branches and the external carotid does: see a branch before you tie.",
        (
            ["Describe the surgical ligation of the external carotid artery and its indications in maxillofacial hemorrhage."],
            ["Ligation of the lingual artery.", "Ligation of the facial artery.", "Lesser's triangle.", "Greater palatine artery bleeding."],
            ["Where is the facial artery palpated?", "What are the boundaries of Lesser's triangle?", "Name the branches of the external carotid artery."],
        ),
        [
            ("General Principles", """(`OMS Reference` [p1055-p1056])

- Best control is directly at the injured site; local measures suffice in most cases.
- Always be prepared to tie off a major vessel in a planned surgical manner.
- **Vascular tumor, hemangioma or arteriovenous malformation:** expose the major feeding vessels and pass a ligature around them **before** operating, so they can be tied without delay.
- The bleeding point must be seen: good light, adequate suction, adequate anesthesia and sound knowledge of the anatomy.
- Approach bleeding with confidence. Problems mostly arise from inadequate preparation, poor visibility, poor patient cooperation and incomplete armamentarium."""),
            ("Greater Palatine and Sublingual Arteries", """(`OMS Reference` [p1056])

**Greater palatine artery**

- Runs forward from the greater palatine foramen in the submucosa of the hard palate, in a groove between the horizontal palatine process of the maxilla and the inner plate of the alveolar process.
- Make palatal incisions **parallel**, not perpendicular, to it.
- Injury bleeds copiously and clamping is difficult.
- Control: **pressure pack**, a round bolus of gauze small enough not to cause gagging, held by **tie-over sutures for 24-48 hours**; safely removed after 48 hours.

**Sublingual artery**

- Injured by a rotating disk or a slipping sharp instrument on mandibular teeth; also reported during mandibular implant placement.
- A large sublingual hematoma can **compromise the airway** and be life-threatening.
- A small artery: local clamping and electrocautery usually work.
- Variation: usually a branch of the **lingual** artery, but often a branch of the **submental** artery (from the facial). Lingual ligation may then fail and the **facial artery** must be ligated."""),
            ("Ligation of the Lingual Artery", """(`OMS Reference` [p1056])

- Second anterior branch of the external carotid; arises just below the facial artery, or as a common **linguofacial trunk**.
- Exposed in the **submandibular triangle**.

**Steps**

1. Submandibular curvilinear incision from the gonial angle to the mental region, extending inferolaterally over the hyoid.
2. Incise skin, platysma and deep fascia; expose the lower pole of the submandibular gland.
3. Lift the gland and expose the tendon of digastric.
4. Identify mylohyoid and hyoglossus, forming the floor of the digastric triangle.
5. Identify the hypoglossal nerve at the posterior border of mylohyoid.
6. In **Lesser's (lingual) triangle** (digastric tendon, posterior mylohyoid border, hypoglossal nerve), bluntly separate the vertical fibres of hyoglossus.
7. Identify the lingual artery in the gap and ligate it.

- It can also be ligated at its origin from the external carotid.
- Even external carotid ligation may not stop bleeding, because of rich venous supply and anastomoses from the opposite side.
- An expanding hematoma can compromise the airway; tracheostomy is sometimes needed."""),
            ("Ligation of Facial, Maxillary and Superficial Temporal Arteries", """(`OMS Reference` [p1056-p1057])

**Facial artery**

- Third anterior branch of the external carotid.
- Ligated where it crosses the **lower border of the mandible just anterior to masseter**; pulsation is felt when the patient clenches.
- The facial vein lies posterior to it in most cases.
- The **marginal mandibular branch** of the facial nerve crosses superficial to both: incise **1-2 cm below** the lower border.
- Cut skin, subcutaneous tissue, platysma and deep fascia; retract upwards; isolate, tie and cut the artery.

**Maxillary artery**

- Terminal branch, deep; direct ligation is difficult.
- A **transantral** approach has been described.
- At risk in TMJ surgery because it lies **medial to the condylar neck**.
- Direct pressure with packing controls most bleeding; if not, ligate the external carotid.

**Superficial temporal artery**

- Terminal branch; scalp bleeding is managed by identifying the point and electrocoagulation.
- Pulsation is felt just anterior to the ear.
- Usually met in TMJ surgery through the preauricular incision; exposed through the same incision."""),
            ("External Carotid Artery: Anatomy", """(`OMS Reference` [p1057])

- The common carotid divides at the **superior border of the thyroid cartilage**, sometimes at the hyoid or slightly higher.
- The **internal carotid is branchless** in the carotid triangle; this differentiates it from the external.

| Group | Branches |
|---|---|
| Anterior (3) | Superior thyroid, lingual, facial |
| Posterior (2) | Occipital, posterior auricular |
| Medial (1) | Ascending pharyngeal |
| Terminal (2) | Maxillary, superficial temporal |

Extensive anastomosis between branches and across the midline means **unilateral ligation will not stop hemorrhage completely** or give a bloodless field."""),
            ("Ligation of the External Carotid Artery", """(`OMS Reference` [p1057])

**Two sites:** just above the origin of the superior thyroid artery (eliminates bleeding from all branches except that one), or higher in the retromandibular fossa (bleeding only from the maxillary artery or its branches).

**In the carotid triangle**

1. Patient supine; neck extended and rotated to the opposite side with a pillow under the shoulders.
2. Incision through skin and superficial fascia at the level of the hyoid.
3. Cut platysma and the superficial layer of deep investing fascia to enter the carotid triangle.
4. Retract sternocleidomastoid back; blunt dissection to the carotid sheath; pulsations guide the direction.
5. The blue internal jugular vein covers the common carotid superficially; the yellow vagus nerve lies between and deep to them.
6. Identify the external carotid by its branching.
7. Pass umbilical tape superior to the superior thyroid artery and check the effect of occlusion.
8. If needed, pass ligatures and transfixion sutures.

**In the retromandibular fossa**

1. Retromandibular incision behind the ramus and angle, from the tip of the mastoid process to just below the angle.
2. Incise skin and platysma.
3. Section the retromandibular vein, external jugular vein and great auricular nerve branches encountered.
4. Separate the parotid from the anterior border of sternocleidomastoid and retract it.
5. Identify the posterior belly of digastric and, above it, stylohyoid.
6. Pull the mandible forward to widen the fossa; feel the pulsation.
7. Expose by blunt dissection and ligate."""),
        ],
        [("Two sites of external carotid ligation", ["Feature", "Carotid triangle", "Retromandibular fossa"],
          [["Incision", "At hyoid level", "Behind ramus, mastoid tip to below angle"], ["Indication", "Branches above superior thyroid", "Maxillary artery or its branches"], ["Landmarks", "SCM, internal jugular, vagus", "Parotid, posterior belly of digastric"]]),
         ("External versus internal carotid", ["Feature", "External", "Internal"],
          [["Branches in neck", "Present", "None"]])],
        "the external carotid with its eight branches, the two ligation sites, and Lesser's triangle for the lingual artery.",
        [
            ("Direction of palatal incisions?", "Parallel to the greater palatine artery"),
            ("How long is a palatal pressure pack kept?", "24-48 hours"),
            ("Danger of sublingual artery injury?", "Sublingual hematoma and airway compromise"),
            ("Alternative origin of the sublingual artery?", "Submental branch of the facial artery"),
            ("Boundaries of Lesser's triangle?", "Digastric tendon, posterior mylohyoid border, hypoglossal nerve"),
            ("Which muscle is split to reach the lingual artery?", "Hyoglossus"),
            ("Where is the facial artery ligated?", "Lower border of mandible anterior to masseter"),
            ("Nerve at risk there?", "Marginal mandibular branch of the facial nerve"),
            ("Incision distance below the mandible?", "1-2 cm"),
            ("Relation of maxillary artery to condyle?", "Medial to the condylar neck"),
            ("Where does the common carotid divide?", "Superior border of the thyroid cartilage"),
            ("Anterior branches of the external carotid?", "Superior thyroid, lingual, facial"),
            ("Terminal branches?", "Maxillary and superficial temporal"),
            ("How to tell internal from external carotid?", "The internal has no branches in the neck"),
        ],
    ),
]
