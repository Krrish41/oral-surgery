# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 16, Implantology
Chapter 49: Dental Implants, An Overview (OMS Reference, PDF pages 1019-1045), part A

1. History, definitions and osseointegration
2. Rationale and classification by placement and bone volume
3. Bone density, prosthetic options and loading protocols
4. Implant materials and surfaces
5. Advantages and parts of an implant system
6. Patient selection and clinical examination
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.impl_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "impl_ch49_osseointegration",
        "Dental Implants: History, Definitions and Osseointegration",
        "15 min read",
        [
            "Branemark showed in 1952 that titanium could be structurally integrated into living bone and coined the term osseointegration (OMS Reference, p1019).",
            "Osseointegration (GPT 8): apparent direct attachment of osseous tissue to an inert alloplastic material without intervening connective tissue (p1019).",
            "Branemark: direct bone contact; Weiss: fibro-osseous ligament with early loading (p1020).",
            "Micromotion above a critical threshold gives fibrous encapsulation instead of osseointegration (p1020).",
            "Peri-implant collagen fibres run parallel to the implant surface and the blood supply is poorer than around teeth (p1020).",
        ],
        "A tooth hangs from fibres; an implant is held by bone. That is why it cannot move to protect itself.",
        (
            ["Define osseointegration and discuss the biology of the implant-bone interface."],
            ["Osseointegration.", "Theories of implant integration.", "History of dental implants."],
            ["Who coined osseointegration?", "What happens with excess micromotion?", "Define dental implant."],
        ),
        [
            ("History", """(`OMS Reference` [p1019])

| When | Who and what |
|---|---|
| About 3000 years ago | A copper stud nailed into an Egyptian's mouth |
| 1931 | Dr and Mrs Popenoe excavated in Honduras and found a Mayan mandible with tooth-shaped pieces of shell in sockets |
| 1809, 1886, 1887 | Magiolo, Edmunds and Harns tried various metals and shapes after post-extraction healing |
| 1940 | Dahl proposed intramucosal (button) implants |
| 1941 | Subperiosteal implants suggested |
| 1952 | Branemark showed titanium could be structurally integrated into bone |
| 1965 | First screw shaped implant placed in a patient |
| 1967 | Linkow's blade vent implants |
| 1970 | Robert and Roberts, ramus frame implants |

Branemark coined "osseointegration", probably from Latin "os" (bone) and integration. It has also been called "ankylotic bond"; the source says osteointegration would be a more logical name."""),
            ("Definitions", """(`OMS Reference` [p1019-p1020])

> **Implantation:** "insertion of any object or material, which is alloplastic in nature, either partially or completely into the body for therapeutic, experimental, diagnostic or prosthetic purpose."

> **Dental implant (GPT, 8th edition):** "It is a prosthetic device of alloplastic material(s) implanted into oral tissues beneath the mucosal and/or periosteal layer, and a substance that is placed into and/or upon the jaw bone to provide retention and support for a fixed or removable prosthesis."

> **Osseointegration:** "total integration of an implant in bone" (Branemark and co-workers, 1989).

> **Osseointegration:** "the formation of a direct interface between an implant and bone, without intervening soft tissue".

> **Osseous integration (GPT 8, 1993):** "the apparent direct attachment or connection of osseous tissue to an inert, alloplastic material without intervening connective tissue."

> **Osseointegrated implant:** "an endosteal implant containing pores into which osteoblasts and supporting connective tissue can migrate".

- Implants may be classified by silhouette (fin, screw, cylinder, blade, basket, root form) and by anchorage to bone: **epiosteal, endosteal, transosteal**.

In oral implantology: bone grown right up to the implant surface with no scar tissue, cartilage or ligament fibres between; the contact can be verified microscopically."""),
            ("Theories of Integration", """(`OMS Reference` [p1020])

| Branemark: osseointegration | Weiss: fibro-osseous integration |
|---|---|
| Bone laid very close to the implant with no connective tissue | A fibro-osseous ligament forms between implant and bone |
| Titanium oxide permanently fuses with bone | Equivalent to the periodontal ligament of the gomphosis, with collagen fibres at the interface and an osteogenic effect |
| Implant not loaded during healing | Advocates early loading |"""),
            ("The Osseointegration Process", """(`OMS Reference` [p1020])

- Metals, ceramics and polymers have been used, in particular **titanium**.
- Contact need not be 100%: the essence is **stability of fixation** more than histological degree of contact. It is clinically asymptomatic rigid fixation achieved and maintained during functional loading.
- Takes several weeks or months. First evidence after a few weeks; stronger connection over months or years.
- Prolonged adverse stimuli and overload can damage the interface and cause failure.
- **Absence of micromotion** is necessary; above a critical threshold **fibrous encapsulation** occurs.
- Branemark stated the implant should not be loaded during the healing period."""),
            ("Natural Tooth and Implant Compared (Figs 49.1, 49.3)", """(`OMS Reference` [p1020-p1022], read from the figures and captions)

| Feature | Natural tooth | Implant |
|---|---|---|
| Collagen fibres | From alveolar crest to cementum, gingiva and ligament, cross-hatched | Bundles run parallel to the surface |
| Blood supply and fibroblasts | Rich | Lesser in cervical peri-implant connective tissue |
| Bone junction | Periodontal ligament | Bone implant contact |

Levels in Fig. 49.3: gingival margin; sulcus depth down to the coronal junctional epithelium; junctional epithelium down to its apical end; connective tissue contact down to the bone (upper bone edge or bone implant contact). Biological width is marked from gingival margin to bone implant contact."""),
        ],
        [("Branemark versus Weiss", ["Point", "Branemark", "Weiss"], [["Interface", "Direct bone", "Fibro-osseous ligament"], ["Loading", "Delayed", "Early"]])],
        "a tooth and an implant side by side showing the direction of gingival and periodontal fibres.",
        [
            ("Who coined osseointegration?", "Branemark"),
            ("When was titanium integration shown?", "1952"),
            ("First screw implant placed?", "1965"),
            ("Who proposed button implants?", "Dahl, 1940"),
            ("Who introduced blade vent implants?", "Linkow, 1967"),
            ("Define osseous integration (GPT).", "Apparent direct attachment of osseous tissue to inert alloplastic material without intervening connective tissue"),
            ("What did Weiss propose?", "Fibro-osseous integration"),
            ("Most used implant material?", "Titanium"),
            ("Is 100% contact needed?", "No; stability matters more"),
            ("Effect of excess micromotion?", "Fibrous encapsulation"),
            ("Fibre direction around implant?", "Parallel to the surface"),
            ("Three anchorage types?", "Epiosteal, endosteal, transosteal"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "impl_ch49_classification",
        "Implant Rationale and Classification by Placement and Bone Volume",
        "13 min read",
        [
            "Epiosteal rests on bone, endosteal cuts one cortical plate into basal bone, transosteal passes through both (OMS Reference, p1021-p1022).",
            "Endosteal implants are root form or plate (blade) form (p1022).",
            "Misch and Judy combine Kennedy-Applegate class with bone divisions A to D (p1022).",
            "Division A: height over 10 mm, length over 5-7 mm, crown to implant ratio under 1 (p1022).",
            "Division B: width 2.5-5 mm, height over 10 mm, length over 15 mm, load within 20 degrees (p1022).",
        ],
        "Name the arch space by Kennedy, then grade the bone A to D: both halves are needed.",
        (
            ["Classify dental implants and the available bone."],
            ["Endosteal implants.", "Misch and Judy classification.", "Rationale for implant treatment."],
            ["What is a transosteal implant?", "Where is a blade implant used?", "Define division B bone."],
        ),
        [
            ("Rationale", """(`OMS Reference` [p1021])

- Aging population and longer life span.
- Age related tooth loss.
- Failure of fixed prostheses.
- Unacceptable or poorly performing removable prostheses.
- Psychological aspects of tooth loss.
- Anatomical consequences of edentulism.
- Conservation of adjacent tooth structure and bone.
- Predictable long term results."""),
            ("By Placement in the Tissues", """(`OMS Reference` [p1021-p1022])

| Type | Definition |
|---|---|
| Epiosteal | Primary support by resting on bone, for example subperiosteal implants |
| Transosteal | Penetrates both cortical plates through the whole thickness of alveolar bone |
| Endosteal | Extends into basal bone, transecting only one cortical plate |

Endosteal forms:

- **Root form:** for a vertical column of bone (printed "vertical collar"); cylindrical or press fit, screw, or combination.
- **Plate or blade form (Fig. 49.4):** for a horizontal column of bone, flat and narrow faciolingually."""),
            ("Misch and Judy: Partially Edentulous Bone Volume", """(`OMS Reference` [p1022-p1023])

Each Kennedy-Applegate class is divided into four divisions of bone volume. Class I is the example used.

| Division | Bone | Surgical options |
|---|---|---|
| A (Fig. 49.5) | Height more than 10 mm, length more than 5-7 mm, crown to implant ratio less than 1 | Root form implants and independent prosthesis |
| B (Fig. 49.6) | Moderate width 2.5-5 mm, height more than 10 mm, length more than 15 mm, ratio less than 1, load within 20 degrees of implant axis | Osteoplasty, small diameter implants, augmentation |
| C (Fig. 49.7) | Inadequate for endosteal implants: too little width (C-w), length, height (C-h) or load angulation (C-a); crown height more than 15 mm; ratio more than 1 | C-w: osteoplasty, augmentation. C-h: subperiosteal implants, augmentation. Root form after augmentation and/or nerve repositioning |
| D (Fig. 49.8) | Severely resorbed, involving basal or cortical supporting bone; ratio more than 5 (as printed) | Augmentation usually needed first (Fig. 49.9) |"""),
            ("Combined Arch Notation", """(`OMS Reference` [p1023-p1024])

The source gives the combined notation for both arches:

- Class II, division A in upper and B in lower; or C in upper and D in lower.
- Class III, A upper and B lower; or C upper and D lower.
- Class IV, A upper and B lower; or C upper and D lower."""),
        ],
        [("Endosteal forms", ["Point", "Root form", "Blade form"], [["Bone", "Vertical column", "Horizontal, narrow faciolingually"], ["Shapes", "Cylinder, screw, combination", "Plate"]])],
        "epiosteal, endosteal and transosteal implants in cross sections of the mandible.",
        [
            ("Which implant rests on bone?", "Epiosteal (subperiosteal)"),
            ("Which passes through both cortices?", "Transosteal"),
            ("How many cortices does endosteal transect?", "One"),
            ("Two endosteal forms?", "Root and plate or blade"),
            ("Who classified implant bone volume?", "Misch and Judy"),
            ("Classification it is based on?", "Kennedy-Applegate"),
            ("Division A height?", "More than 10 mm"),
            ("Division B width?", "2.5-5 mm"),
            ("Division B load angle?", "Within 20 degrees"),
            ("Division C crown height?", "More than 15 mm"),
            ("Option for C-h?", "Subperiosteal implant or augmentation"),
            ("Division D needs?", "Augmentation first"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "impl_ch49_density",
        "Bone Density, Prosthetic Options and Loading Protocols",
        "14 min read",
        [
            "Completely edentulous arch has three segments: anterior, right posterior, left posterior (OMS Reference, p1024).",
            "D1 dense cortical (oak); D2 porous cortical and coarse trabecular (white pine); D3 thin cortical, fine trabecular (balsa); D4 fine trabecular (styrofoam) (p1024).",
            "FP1 crown, FP2 crown and part of root, FP3 crown and gingiva; RP4 implant supported, RP5 implant and tissue supported (p1025).",
            "Delayed two stage loading waits 6 months before second stage surgery (p1025).",
            "Immediate loading: same session; early loading: after 48-72 hours as printed (p1026).",
        ],
        "D1 is oak and D4 is styrofoam: the softer the bone, the more gently you load it.",
        (
            ["Discuss bone density classification and loading protocols in implant dentistry."],
            ["Misch bone density.", "Prosthetic options FP1 to RP5.", "Immediate loading."],
            ["Where is D4 bone found?", "What is FP3?", "What is RP5?"],
        ),
        [
            ("Segments of the Edentulous Arch (Fig. 49.10)", """(`OMS Reference` [p1024])

Misch divided each completely edentulous arch into three segments: **anterior** (between the mental foramina in the mandible), **right posterior** and **left posterior** (the patient's right and left)."""),
            ("Bone Density (Table 49.1, Figs 49.11, 49.12)", """(`OMS Reference` [p1024-p1025])

| Density | Description | Tactile analogue | Typical site |
|---|---|---|---|
| D1 | Dense cortical | Oak or maple wood | Anterior mandible |
| D2 | Porous cortical and coarse trabecular | White pine or spruce | Anterior mandible, posterior mandible, anterior maxilla |
| D3 | Thin porous cortical and fine trabecular | Balsa wood | Anterior maxilla, posterior maxilla, posterior mandible |
| D4 | Fine trabecular | Styrofoam | Posterior maxilla |

| Type | Text description and implant advice |
|---|---|
| 1 | Dense compact bone, excellent stability |
| 2 | Dense to porous compact, coarse trabecular inside; threaded or cylinder implants |
| 3 | Porous compact, coarse trabecular (as printed); hydroxyapatite coated implants with gradual loading |
| 4 | Very low density fine trabecular, no crestal cortex; larger implant with bone graft |

Fig. 49.11 shows the four classes: dense compact with little cancellous; dense compact with coarse cancellous; thin compact with fine meshed cancellous; no compact, fine cancellous. Fig. 49.12 shows bone quality by Lekholm and Zarb (1985)."""),
            ("By Retention", """(`OMS Reference` [p1025])

- Removable prosthesis.
- Fixed prosthesis: screw retained or cement retained.
- Hybrid prosthesis."""),
            ("Prosthetic Options, Misch 1989 (Fig. 49.13)", """(`OMS Reference` [p1025])

| Option | Description |
|---|---|
| FP1 | Fixed; replaces only the crown; looks like a natural tooth |
| FP2 | Fixed; replaces crown and part of the root |
| FP3 | Fixed; replaces crown and gingiva, often denture teeth with acrylic gingiva, or metal or porcelain |
| RP4 | Removable overdenture supported completely by implants, front and back; in the mandible the bar is often cantilevered from implants between the mental foramina; maxilla uses more implants and little or no cantilever |
| RP5 | Removable, mainly anterior implant support with posterior soft tissue support; fewer implants, less grafting |"""),
            ("Loading Protocols", """(`OMS Reference` [p1025-p1026])

**Conventional, delayed or two stage:**

1. Stage one: implants placed; wait **6 months** for osseointegration.
2. Stage two: healing cap placed.
3. After about a week, when the gingival collar has formed, impressions for a cement or screw retained prosthesis.

**One stage:**

- **Immediate loading:** provisional prosthesis in the same session as surgery, either out of (shy of) occlusion or in occlusion.
- **Early loading:** prosthesis placed after a delay of **48-72 hours** (the printed text nests this under immediate loading)."""),
        ],
        [("FP versus RP", ["Point", "FP1-FP3", "RP4-RP5"], [["Removed by patient", "No", "Yes"], ["Basis", "Tissue replaced", "Support"]])],
        "cross sections of D1 to D4 bone and the three segments of an edentulous mandible.",
        [
            ("Who divided the arch into three segments?", "Misch"),
            ("Analogue of D1?", "Oak or maple"),
            ("Analogue of D4?", "Styrofoam"),
            ("Where is D1 found?", "Anterior mandible"),
            ("Where is D4 found?", "Posterior maxilla"),
            ("Implant for type 3 bone?", "Hydroxyapatite coated, gradual loading"),
            ("What is FP1?", "Replaces crown only"),
            ("What is FP3?", "Replaces crown and gingiva"),
            ("Difference between RP4 and RP5?", "Full implant support versus implant plus soft tissue"),
            ("Waiting period in two stage protocol?", "6 months"),
            ("What is immediate loading?", "Provisional at the surgical visit"),
            ("Early loading time?", "48-72 hours"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "impl_ch49_materials",
        "Implant Materials and Titanium Surfaces",
        "10 min read",
        [
            "Pure titanium (cpTi) forms a 5-20 micrometre titanium oxide layer that is almost inert, as printed (OMS Reference, p1026).",
            "Groups: metals and alloys, inert ceramics, bioactive and biodegradable ceramics, polymers (p1026).",
            "Surfaces: plasma spray, sand blasting and etching, laser roughening, hydroxyapatite coating (p1026).",
            "The neck of the implant is highly polished for a healthy gingival interface (p1026).",
            "Biologic half life of titanium is 320 days as printed (p1026).",
        ],
        "Rough below the bone crest for bone, polished at the neck for gum.",
        (
            ["Classify implant materials and discuss titanium."],
            ["Titanium as an implant material.", "Surface treatments of implants.", "Bioactive ceramics."],
            ["Why is titanium inert?", "Formula of hydroxyapatite?", "Why is the neck polished?"],
        ),
        [
            ("Metals and Alloys", """(`OMS Reference` [p1026])

| Material | Composition as printed |
|---|---|
| Titanium (pure) | 100% (cpTi) |
| Titanium alloy | Titanium 90%, chromium 2%, molybdenum 7% |
| Chromium cobalt alloy | Cobalt 66%, chromium 37%, molybdenum 7% |
| Stainless steel | Iron 70%, chromium 18%, nickel 12% |
| Tantalum, zirconium, gold, platinum | 100% pure |

Extra note: the chromium cobalt percentages add to more than 100, and the titanium alloy usually quoted elsewhere is Ti-6Al-4V (aluminium and vanadium). Check with your teacher."""),
            ("Ceramics and Polymers", """(`OMS Reference` [p1026])

| Group | Members |
|---|---|
| Inert ceramics | Aluminium oxide Al2O3 (polycrystalline, single crystal), zirconium oxide ZrO2 (zirconia), titanium oxide TiO2 |
| Calcium phosphate ceramics | Printed as CaPO4 |
| Bioactive and biodegradable | Hydroxyapatite Ca10(PO4)6(OH)2, tricalcium phosphate Ca3(PO4)2, bioglass, calcium aluminates, carbon, carbon silicone, polycrystalline glassy carbon |
| Polymers | Polymethyl methacrylate, polytetrafluoroethylene, polyethylene, polyethylene terephthalate, polypropylene, silicone rubber, polysulfone |"""),
            ("Why Titanium", """(`OMS Reference` [p1026])

- Pure titanium is highly reactive; on contact with air or body fluids it becomes **titanium oxide**, probably the most bioinert material; layer **5-20 micrometres** thick as printed.
- Some titanium is released, about **10,000 times less** than the intake from food (rough estimate), so it is not significant.
- Biologic half life **320 days**, printed as too short to accumulate to clinical levels.
- Strong against crushing and shearing loads; with osseointegration it is the closest to the ideal implant material."""),
            ("Titanium Surfaces", """(`OMS Reference` [p1026])

- Titanium plasma sprayed coating.
- Sand blasting and surface etching.
- Laser induced roughening.
- Hydroxyapatite coating.

The rough surface helps osseointegration but is unsuitable for the gingival cuff and causes inflammation like plaque and calculus. So the **neck** (above the bone crest, surrounded by gingiva) is **highly polished**."""),
        ],
        [("Implant body versus neck", ["Point", "Body", "Neck"], [["Surface", "Rough or coated", "Highly polished"], ["Tissue", "Bone", "Gingiva"]])],
        "an implant showing the rough threaded body in bone and the polished neck in gingiva.",
        [
            ("Name pure titanium.", "cpTi"),
            ("What forms on titanium in air?", "Titanium oxide"),
            ("Is the oxide reactive?", "No, almost inert"),
            ("Name inert ceramics.", "Alumina, zirconia, titanium oxide"),
            ("Formula of hydroxyapatite?", "Ca10(PO4)6(OH)2"),
            ("Formula of tricalcium phosphate?", "Ca3(PO4)2"),
            ("Name a polymer used.", "PMMA or PTFE"),
            ("Composition of stainless steel?", "Iron 70, chromium 18, nickel 12"),
            ("Name surface treatments.", "Plasma spray, sand blast and etch, laser, HA coating"),
            ("Which part is polished?", "Neck"),
            ("Why polish the neck?", "To avoid gingival inflammation"),
            ("Titanium half life printed?", "320 days"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "impl_ch49_parts",
        "Advantages of Implants and Parts of an Implant System",
        "12 min read",
        [
            "Implants maintain bone, vertical dimension, facial aesthetics, phonetics, occlusion and chewing, without cutting adjacent teeth (OMS Reference, p1027).",
            "Cover screw seals the implant during osseointegration (p1027).",
            "Healing abutment, 2-10 mm long, keeps the tissue open at second stage (p1027).",
            "Impression post transfers implant position to the cast; analog replicates the implant in it (p1028).",
            "Fixed abutments for cement retention come in 15 and 25 degrees (p1028).",
        ],
        "Fixture in bone, abutment through the gum, crown on top; the rest are tools to get from one to the next.",
        (
            ["Describe the components of a dental implant system."],
            ["Cover screw and healing abutment.", "Advantages of dental implants.", "Impression post and analog."],
            ["What is a fixture?", "What is the use of a torque wrench?", "What is an implant analog?"],
        ),
        [
            ("Advantages", """(`OMS Reference` [p1027])

- Maintains bone; prevents progress of residual ridge resorption.
- Restores and maintains occlusal vertical dimension.
- Maintains facial aesthetics and muscle tone; natural emergence profile.
- Improved phonetics, occlusion and occlusal awareness.
- Improved masticatory performance; maintains masticatory and facial muscles.
- Smaller prosthesis (no palate or flanges).
- Fixed or removable options.
- Better stability and retention through osseointegration.
- No need to alter adjacent teeth.
- More permanent replacement.
- Better psychological health and comfort."""),
            ("Components in the Mouth (Figs 49.15 to 49.18)", """(`OMS Reference` [p1027-p1028])

| Part | Also called | Function |
|---|---|---|
| Implant body | Fixture screw | Portion placed within bone |
| Cover screw | Sealing, healing or first stage cover screw | Seals the top during osseointegration; stops tissue overgrowth |
| Healing abutment | Temporary gingival cuff, healing collar or cap | Dome shaped; placed at second stage to keep the tissue opening until restoration; 2-10 mm long |
| Healing cap | Comfort cap, temporary screw, abutment healing cap | Covers a transmucosal abutment, protecting threads and interface |
| Standard abutment | Tissue or permucosal extension | Between implant and framework; support and retention for a fixed removable restoration |
| Tapered abutment | Conical, trans- or permucosal abutment | Same role between implant and restoration |"""),
            ("Instruments and Laboratory Parts (Figs 49.19 to 49.23)", """(`OMS Reference` [p1028])

| Part | Function |
|---|---|
| Hex driver | Places and removes hex screws (abutment screws, impression post, healing abutments); short for posterior, long for anterior |
| Abutment driver or seating tool | Seats abutments into implants |
| Impression post (pin, transfer pin, coping) | Transfers intraoral implant position to the cast |
| Laboratory analog (fixture replica) | Replicates the implant in the cast |
| Temporary coping or provisional abutment | Support for acrylic temporaries |
| Fixed or straight abutment | Cement retained restorations; 15 and 25 degrees |
| Plastic sleeve (waxing, castable coping) | Castable wax pattern former for an abutment |
| Gold cylinder or coping | Premachined, waxed and cast directly to the transmucosal abutment interface |
| Prosthesis retaining screw | Secures a screw retained bar or restoration to transmucosal abutments |
| Ratchet or torque wrench | Torques implant and abutment |"""),
        ],
        [("Cover screw versus healing abutment", ["Point", "Cover screw", "Healing abutment"], [["Stage", "First", "Second"], ["Purpose", "Seal during integration", "Shape the gingival cuff"]])],
        "an exploded view of fixture, cover screw, healing abutment, abutment, screw and crown.",
        [
            ("Part placed in bone?", "Implant body or fixture"),
            ("Screw placed at first stage?", "Cover screw"),
            ("Part placed at second stage?", "Healing abutment"),
            ("Healing abutment length?", "2-10 mm"),
            ("What transfers position to the cast?", "Impression post"),
            ("What replaces the implant in the cast?", "Laboratory analog"),
            ("Angles of fixed abutment?", "15 and 25 degrees"),
            ("Tool for tightening?", "Torque wrench"),
            ("Hex driver lengths?", "Short posterior, long anterior"),
            ("Does an implant need adjacent tooth preparation?", "No"),
            ("Effect on ridge resorption?", "Prevents its progress"),
            ("What is a castable sleeve for?", "Waxing an abutment"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "impl_ch49_selection",
        "Patient Selection, Contraindications and Clinical Examination",
        "14 min read",
        [
            "Indications of Adell, Zarb and Lindquist: cannot accept or control removable dentures, poor tissue tolerance or abutments, unrealistic expectations, psychology, better function and aesthetics (OMS Reference, p1028-p1029).",
            "Absolute contraindications include irradiated tissue, bisphosphonates, uncontrolled diabetes, immunocompromise and limited opening from submucous fibrosis (p1029).",
            "Relative: smoking, controlled diabetes, stable cardiac disease, anticoagulants, bruxism, chronic sinusitis (p1029).",
            "Leave 2 mm on each side between implant and adjacent teeth (p1029).",
            "Access needed for connector plus handpiece is 4 cm (p1029).",
        ],
        "Ask about bisphosphonates and radiotherapy before anything else.",
        (
            ["Discuss patient selection for dental implants."],
            ["Contraindications for implants.", "Examination of a partially edentulous patient.", "Indications for implants."],
            ["Name two relative contraindications.", "What is bone sounding?", "Space needed between tooth and implant?"],
        ),
        [
            ("Indications (Adell, Zarb and Lindquist)", """(`OMS Reference` [p1028-p1029])

Selection needs an extensive medical and dental examination.

- Patients who do not accept removable prostheses.
- Patients who lack neuromuscular control.
- Low tissue tolerance.
- Unfavourable number and location of abutments.
- Unrealistic expectations from complete dentures.
- Where implants can solve psychological problems of edentulism.
- Where they give superior function and aesthetics.

Printed at the end of the examination list, and reading as further indications: single tooth replacement, deleterious effect of complete denture on tissues, high gag reflex, long edentulous span."""),
            ("Contraindications", """(`OMS Reference` [p1029])

| Absolute | Relative |
|---|---|
| Boxers and wrestlers | Smokers (stop before and after surgery) |
| Cerebral palsy | Well controlled diabetes |
| Irradiated tissues | Stable cardiac patients |
| Psychogenic disorders | Antidepressants or anticoagulants |
| Drug or alcohol dependence | Bruxism and tongue thrust (night guard, habit breaking appliance first) |
| Immunocompromise | Treatable trismus |
| Bisphosphonate therapy | Endocrine disorders |
| Uncontrolled diabetes | Chronic sinusitis (maxillary implants may need direct or indirect sinus lift) |
| Blood dyscrasias | |
| Poor manual dexterity | |
| Ischemic heart disease | |
| Musculoskeletal disorders | |
| Limited mouth opening from oral submucous fibrosis | |"""),
            ("Examination of the Partially Edentulous Patient", """(`OMS Reference` [p1029-p1030])

- Length of edentulous span; periodontal health.
- Access: fixture mount connector plus handpiece = **4 cm**.
- **2 mm** between implant and each adjacent tooth, with enough bone volume.
- Ridge crest: buccal or lingual concavity; narrow crest may need augmentation or splitting; knife edge or uneven crest may need mild alveoloplasty.
- Mucosa: normal, atrophic, thick, dense or loose.
- **Bone mapping or sounding** for ridge width.
- Wax up to find the artificial crown position (**prosthetically driven placement**).
- Interocclusal clearance; parafunction (wear facets)."""),
            ("Occlusion and the Completely Edentulous Patient", """(`OMS Reference` [p1030])

**Occlusion**

- Freeway space and path of closure.
- Wear facets.
- Natural contacts for occlusal stability.
- Derangements or discrepancies.
- Occlusal plane and supraeruption.
- Space for abutment and prosthesis.

**Completely edentulous**

- Ridges and bone volume.
- Sharp crest or tooth remnants.
- Fibrous or flabby ridges; buccal and lingual concavities.
- Ridge relationship; interocclusal space.
- Shortcomings of previous dentures."""),
        ],
        [("Absolute versus relative", ["Point", "Absolute", "Relative"], [["Diabetes", "Uncontrolled", "Well controlled"], ["Mouth opening", "Limited by submucous fibrosis", "Treatable trismus"]])],
        "an edentulous span with 2 mm clearance marked on each side of the implant.",
        [
            ("Who listed the indications?", "Adell, Zarb and Lindquist"),
            ("Are irradiated tissues a contraindication?", "Yes, absolute"),
            ("Bisphosphonate therapy?", "Absolute contraindication"),
            ("Is smoking absolute?", "No, relative"),
            ("Well controlled diabetes?", "Relative"),
            ("Distance to adjacent tooth?", "2 mm"),
            ("Access space for instruments?", "4 cm"),
            ("What is bone sounding for?", "Ridge width"),
            ("What is prosthetically driven placement?", "Implant position decided by the planned crown"),
            ("Knife edge ridge needs?", "Mild alveoloplasty"),
            ("What is done for bruxism?", "Night guard before implant therapy"),
            ("Sinus problem affects which implants?", "Maxillary, may need sinus lift"),
        ],
    ),
]
