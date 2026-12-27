# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 9, Cysts and Tumors
Chapter 37: Cysts of the Jaws and Oral/Facial Soft Tissues (OMS Reference, PDF pages 657-690), part A

Essay topics in this file:
1. Definition and classification of cysts
2. Cyst initiation, enlargement, bone resorption and regression
3. Primordial cyst
4. Dentigerous cyst
5. Lateral periodontal, botryoid, glandular odontogenic and gingival cysts
6. Calcifying odontogenic (Gorlin) cyst
7. Radicular, residual, paradental and multiple cysts
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prepros_ch36_a import _topic as _base

CATEGORY = "Cysts and Tumors"


def _topic(*args):
    ch = _base(*args)
    ch["category"] = CATEGORY
    return ch


CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "cyst_ch37_definition_and_classification_of_cysts",
        "Cysts of the Jaws and Soft Tissues: Definition, Classification and Cells of Origin",
        "8 min read",
        [
            "A cyst is a pathologic cavity or sac in hard or soft tissue that may contain fluid, semifluid, semisolid or gas and is not always lined by epithelium (OMS Reference, p657).",
            "Epithelium-lined cysts are true cysts; those without epithelial lining are pseudocysts; pus appears only after secondary infection (p657).",
            "Classification follows a modification of Shear (1983); WHO 2005 moved the odontogenic keratocyst (KCOT) and calcifying odontogenic cyst (CCOT) to tumors (p657).",
            "Cysts are commoner in the jaws than in any other bone because of the numerous rests of odontogenic epithelium left after tooth formation (p657).",
            "Cells of origin: bud/cap stage epithelium (primordial), reduced enamel epithelium (dentigerous), rests of Serres (keratocyst), rests of Malassez (lateral periodontal) (p659).",
        ],
        "Fix the two divisions first: intraosseous versus soft tissue, then epithelial (odontogenic developmental or inflammatory, and fissural) versus nonepithelial; every named cyst has one home.",
        (
            ["Define a cyst. Classify cysts of the jaws, oral and facial soft tissues."],
            ["Classification of odontogenic cysts.", "Cells of origin of odontogenic cysts.", "True cyst versus pseudocyst."],
            ["Define a cyst.", "Which cysts did WHO 2005 reclassify as tumors?", "Name the nonepithelial cysts."],
        ),
        [
            ("Definition", """(`OMS Reference` [p657])

> **Cyst:** "A cyst is a pathologic cavity or sac within the hard or soft tissues that may contain fluid, semifluid/semisolid or gas and not always lined by epithelium (It may be lined by epithelium, fibrous tissue or occasionally even by neoplastic tissue.)." (`OMS Reference` [p657])

It is a space occupying lesion with an outer wall of definite fibrous connective tissue around a central cavity, the **cyst lumen**; on the inner aspect there is an epithelial lining, most commonly **stratified squamous.**

- Cysts with epithelial lining are **true cysts**; those without are **pseudocysts.**
- Cyst fluid is secreted by the lining cells or derived from surrounding tissue fluid.
- Cysts do not initially contain pus; pus develops after secondary infection.
- They may arise in any soft or hard orofacial tissue; odontogenic cysts are centrally located in the jaw bone."""),
            ("Classification (Flowchart 37.1 and Table 37.1)", """(`OMS Reference` [p657-p658])

Classifications since the late 19th century were clinical and radiologic; this one is a slight modification of **Shear (1983).**

**Intraosseous cysts**

- **Epithelial, odontogenic, developmental:** primordial; dentigerous (follicular); lateral periodontal (lateral botryoid odontogenic); calcifying odontogenic (Gorlin).
- **Epithelial, odontogenic, inflammatory:** radicular (apical/lateral periodontal); residual.
- **Epithelial, nonodontogenic, fissural:** median mandibular; median palatal; globulomaxillary.
- **Incisive canal** (nasopalatine duct or median anterior maxillary) cyst.
- **Nonepithelial (pseudocysts):** solitary (traumatic) bone cyst; Stafne's bone cavity; aneurysmal bone cyst.
- **Cysts of the maxillary antrum:** surgical ciliated cyst of maxilla; benign mucosal cyst of the antrum.

**Soft tissue cysts**

- **Odontogenic:** gingival cysts (adult, newborn).
- **Nonodontogenic:** anterior median lingual; nasolabial (nasoalveolar).
- **Retention (salivary):** mucocele; ranula.
- **Developmental/congenital:** dermoid and epidermoid; lymphoepithelial (cervical/intraoral); thyroglossal duct; cystic hygroma.
- **Parasitic:** hydatid; cysticercosis.
- **Heterotopic:** oral cysts with gastric or intestinal epithelium."""),
            ("Newer Classification of Odontogenic Cysts (Table 37.2)", """(`OMS Reference` [p657-p658])

**WHO 2005** reclassified the odontogenic keratocyst as **keratocystic odontogenic tumor** (discussed with benign tumors) and the calcifying odontogenic cyst (ghost cyst, Gorlin's cyst) as **calcifying cystic odontogenic tumor (CCOT).**

| Group | Members |
|---|---|
| Inflammatory | Radicular (apical, periapical, lateral apical); residual; paradental |
| Developmental | Dentigerous; lateral periodontal (botryoid, gingival cyst of adult, glandular odontogenic); orthokeratinized odontogenic; gingival cyst of newborn |
| Neoplastic | Keratocystic odontogenic tumor; calcifying cystic odontogenic tumor |"""),
            ("Cells of Origin (Table 37.3)", """(`OMS Reference` [p658-p659])

Tissues with potential to form a cyst: tooth germ (enamel organ); dental lamina and its remnants; extensions of basal cells from oral epithelium; reduced enamel epithelium; cell rests of Malassez.

| Source | Cyst |
|---|---|
| Bud/cap stage odontogenic epithelium | No tooth development: **primordial cyst** |
| Reduced enamel epithelium | After crown formation: **dentigerous cyst** |
| Remnant of dental lamina (rests of Serres) | **Odontogenic keratocyst** |
| Hertwig's root sheath (rests of Malassez) | After root formation: **lateral periodontal cyst** |"""),
            ("Points to Remember (textbook list)", """(`OMS Reference` [p690])

Cyst formation; classification of orofacial cysts; theories of initiation, enlargement, bone resorption and regression; intraosseous cysts; soft tissue cysts; general principles of treatment; complications of cyst surgery."""),
        ],
        [("True Cyst versus Pseudocyst", ["Feature", "True cyst", "Pseudocyst"],
          [["Lining", "Epithelium", "No epithelium"], ["Examples", "Radicular, dentigerous, fissural", "Solitary bone cyst, Stafne cavity, aneurysmal bone cyst"], ["Source", "OMS Reference [p657-p658]", ""]])],
        "the classification tree of cysts: intraosseous (epithelial odontogenic developmental and inflammatory, fissural, nonepithelial, antral) and soft tissue.",
        [
            ("Define a cyst.", "A pathologic cavity or sac in hard or soft tissue containing fluid, semifluid or gas, not always lined by epithelium. [p657]"),
            ("What is the cyst lumen?", "The central cavity surrounded by the fibrous wall. [p657]"),
            ("Commonest lining?", "Stratified squamous epithelium. [p657]"),
            ("What is a pseudocyst?", "A cyst without epithelial lining. [p657]"),
            ("When does a cyst contain pus?", "After secondary infection. [p657]"),
            ("Why are cysts commoner in jaws?", "Numerous rests of odontogenic epithelium remain after tooth formation. [p657]"),
            ("On whose classification is this based?", "Shear 1983, slightly modified. [p657]"),
            ("What did WHO 2005 rename the keratocyst?", "Keratocystic odontogenic tumor. [p657]"),
            ("Name the inflammatory odontogenic cysts.", "Radicular, residual, paradental. [p658]"),
            ("Name the fissural cysts.", "Median mandibular, median palatal, globulomaxillary. [p658]"),
            ("Origin of dentigerous cyst?", "Reduced enamel epithelium. [p659]"),
            ("Origin of primordial cyst?", "Odontogenic epithelium at bud or cap stage, before tooth formation. [p659]"),
            ("What are rests of Malassez derived from?", "Hertwig's root sheath. [p659]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "cyst_ch37_initiation_enlargement_bone_resorption_regression",
        "Cyst Initiation, Enlargement Theories, Bone Resorption and Regression",
        "9 min read",
        [
            "Two phases: initiation (epithelial proliferation and small cavity) and enlargement or expansion (OMS Reference, p657).",
            "Hydrostatic pressure in the lumen is about 70 cm of water, higher than capillary pressure; bone resorption by PGE2 and PGE3 (p659).",
            "Harris (1974) first postulated cyst expansion theory; theories: mural growth, osmotic pressure, bone resorption, accumulation (p659).",
            "Volume rises by secretion, transudation and exudation, and hyperosmolarity (Toller); the wall acts as a semipermeable membrane (p659-p660).",
            "Thinned cortex gives egg shell crackling, then fluctuation; perforation gives a salty taste; regression follows removal of the stimulus or marsupialization (p660).",
        ],
        "A cyst grows like an osmometer in a rigid box: protein breakdown raises osmolarity, water follows, pressure and prostaglandins resorb bone.",
        (
            ["Describe the pathogenesis of cyst formation and the theories of cyst enlargement."],
            ["Theories of cyst expansion.", "Role of osmosis in cyst enlargement.", "Egg shell crackling.", "Cyst regression."],
            ["Hydrostatic pressure inside a cyst?", "Which prostaglandins resorb bone?", "Who postulated cyst expansion theory?"],
        ),
        [
            ("Cyst Initiation and Formation", """(`OMS Reference` [p657-p659])

**Phases:** (1) **cyst initiation:** proliferation of epithelial lining and a small cavity; (2) **enlargement or expansion.**

The stimulus for initiation is unknown except in **inflammatory odontogenic cysts**, where infection precipitates it; in others some individuals may be predisposed to form cysts from developing odontogenic epithelium. Initiation differs for each cyst group but enlargement is probably similar for all epithelial lined cysts; little is known about bone cysts.

**Formation:** the cavity becomes lined by stratified squamous epithelium; blood supply is rich peripherally and central cells lack nutrition, so they **desquamate into the centre**, producing fluid of increased osmolarity surrounded by epithelium."""),
            ("Sequence and Theories of Enlargement", """(`OMS Reference` [p659])

Proliferation of lining and fibrous capsule with central degeneration and liquefaction; fluid accumulation with raised **hydrostatic luminal pressure (about 70 cm of water, higher than the capillary bed)**; expansion; **osteoclastic bone resorption with release of PGE2 and PGE3.**

**Harris (1974)** first postulated the theory of expansion.

| Theory | Mechanism |
|---|---|
| Mural growth | Epithelial division raises mural pressure: (1) peripheral cell division, (2) accumulated contents |
| Osmotic pressure | Keratin and protein accumulate intraluminally, raising osmotic pressure and fluid inflow. Hydrostatic pressure from (1) secretion, (2) transudation and exudation, (3) raised osmolarity |
| Bone resorption | Peripheral release of bone resorption factors (BRFs) from the lining |
| Accumulation | Contents accumulating in the lumen |

**Mechanisms forwarded:** increase in volume of contents; increase in surface area of the sac (epithelial proliferation); resorption of surrounding bone and at times displacement of soft tissues. The periosteum lays down new subperiosteal bone."""),
            ("Increase in Volume of Contents", """(`OMS Reference` [p659-p660])

- **Secretion:** mucus secreting lining accumulates mucus.
- **Transudation and exudation:** in inflammatory or infected cysts, capsule cells release cofactors; lymphocytes release lymphokine **osteoclast activating factor (OAF)** and monocytes release **interleukin-1**, which stimulates fibroblasts to release prostaglandins. Desquamated cells autolyse into many small molecules, raising osmolarity (**Toller**).
- **Hyperosmolarity:** raises internal hydrostatic pressure, attracts external fluid and retains fluid.
- Osmotic difference from serum relates to proteins: **globulins, albumin, fibrinogen and fibrin degradation products.**
- **Hydrostatic pressure** draws in more fluid because the wall is a **semipermeable membrane**; depends on lining type, permeability and autolysis products; transmitted to adjacent bone. Acute inflammation makes capillaries highly permeable (protein rich exudate).
- The semipermeable membrane governs access and prevents escape; Toller showed large molecules cannot escape for lack of lymphatic access."""),
            ("Epithelial Proliferation and Bone Resorption", """(`OMS Reference` [p660])

**Mural growth** by peripheral cell division or accumulation of contents:

- Multicentric growth by local groups of cells, as in **keratocysts.**
- **Collagenase activity** in primordial and radicular cysts (increased collagenolysis).
- High mitotic value of some linings (keratocysts).
- Low grade infection stimulates rests of Malassez to proliferate into **arcades**; layer number depends on cell viability, maturation and desquamation.

**Bone resorption:** capsule releases factors stimulating osteoclasts, for example **prostanoids PGE2 and PGI2 and certain leukotrienes**; size differences may reflect their quantity. Raised pressure is transmitted to bone. Thinned cortex develops microcracks giving **egg shell crackling**; later the cortex resorbs, the lining lies under mucosa giving **fluctuation**; perforation lets fluid escape with a **salty taste.**"""),
            ("Cyst Regression", """(`OMS Reference` [p660])

Any process leading to involution of the epithelium (extraction of the necrotic tooth, conversion of the lining to oral mucosa, reduction of intracystic pressure as in **marsupialization**) may let the capsule regress and the cavity fill with bone or scar."""),
        ],
        [("Theories of Cyst Expansion", ["Theory", "Driving force"],
          [["Mural growth", "Epithelial proliferation"], ["Osmotic pressure", "Intraluminal protein and fluid inflow"], ["Bone resorption", "Factors released by lining"], ["Accumulation", "Contents collecting in lumen"], ["Source", "OMS Reference [p659]"]])],
        "a cyst in bone showing lining, semipermeable wall, lumen with protein, water inflow, pressure arrows and osteoclasts resorbing cortex.",
        [
            ("Name the two phases of cyst development.", "Initiation and enlargement. [p657]"),
            ("Known stimulus for initiation?", "Infection, in inflammatory odontogenic cysts. [p658]"),
            ("Why do central cells desquamate?", "They lack nutrition away from the peripheral blood supply. [p659]"),
            ("Hydrostatic pressure in a cyst?", "About 70 cm of water. [p659]"),
            ("Prostaglandins in bone resorption?", "PGE2, PGE3 and PGI2, with certain leukotrienes. [p659-p660]"),
            ("Who first postulated expansion theory?", "Harris, 1974. [p659]"),
            ("Who studied osmolarity of cyst fluid?", "Toller. [p659]"),
            ("What is OAF?", "Osteoclast activating factor released by lymphocytes. [p659]"),
            ("Which proteins raise osmotic pressure?", "Globulins, albumin, fibrinogen, fibrin degradation products. [p660]"),
            ("Why can large molecules not escape?", "No lymphatic access. [p660]"),
            ("Cause of egg shell crackling?", "Microcracks in a thinned cortex. [p660]"),
            ("Cause of salty taste?", "Cyst fluid escaping into the mouth. [p660]"),
            ("Name a process causing regression.", "Extraction of necrotic tooth or marsupialization. [p660]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "cyst_ch37_primordial_cyst",
        "Primordial Cyst: Clinical, Radiographic and Histological Features, Recurrence and Bramley's Management",
        "8 min read",
        [
            "Robinson (1945) popularized the term: a cyst from primordial odontogenic epithelium before calcified structures form, found in place of a tooth (OMS Reference, p660).",
            "About 5-10% of odontogenic cysts; 2nd to 4th decades; mandible, half at the angle extending into ramus and body (p661).",
            "Aspirate is thick, granular, yellowish; lining is regular keratinized stratified squamous, 5-8 cells, no rete pegs, picket fence or tombstone basal cells (p661).",
            "Recurrence 5-62%, mostly in the first 5 years (Pindborg and Hansen 1963): multiplicity, satellite cysts, fragile lining (p661).",
            "Marsupialization is wrong in principle; follow Bramley: enucleation, marginal excision or resection according to size and outline (p661-p662).",
        ],
        "A tooth missing from the normal series with an otherwise silent, anteroposteriorly spreading mandibular radiolucency should suggest a primordial cyst.",
        (
            ["Describe the primordial cyst under incidence, clinical features, radiology, histopathology, recurrence and treatment."],
            ["Primordial cyst.", "Reasons for recurrence of primordial cyst.", "Bramley's management of primordial cysts."],
            ["Who popularized the term primordial cyst?", "Why is marsupialization not used?", "Recurrence rate?"],
        ),
        [
            ("Definition, Incidence and Site", """(`OMS Reference` [p660-p661]; Fig. 37.1)

**Robinson (1945)** first popularized the term for cysts arising from primordial odontogenic epithelium (dental lamina or its remnants, odontogenic basal cell hamartias or enamel organ) **before formation of calcified structures**, so it is found **in place of a tooth** (normal or supernumerary).

- **Incidence:** about **5 to 10%** of odontogenic cysts; 2nd, 3rd and 4th decades, any age possible; slight male predilection.
- **Site:** mandible much more than maxilla; about **one half involve the angle** with extension into ramus and body; anywhere including midline, mostly posterior to the first premolars."""),
            ("Clinical and Radiological Features", """(`OMS Reference` [p661])

- Small cysts are found on radiographs; patients are **remarkably symptom free** even with the whole ramus involved, because it first extends in the medullary cavity and expansion is late.
- Displacement of teeth; dull or hollow percussion note; **a single missing tooth** should raise suspicion; adjoining teeth vital.
- **Buccal expansion common; lingual and palatal rare.** Large mandibular cysts deflect the neurovascular bundle; acute infection causes neuropraxia with labial paresthesia or anesthesia, which recovers when tension is relieved.

**Radiology:** usually **unilocular**, sometimes scalloped (apparently multilocular); hyperostotic borders; tooth usually missing; adjacent teeth displaced or diverged; maxillary cysts smaller. Periapically on vital teeth it mimics a radicular cyst; it may impede eruption and simulate a dentigerous cyst."""),
            ("Pathogenesis, Aspirate and Histopathology", """(`OMS Reference` [p661])

Developmental anomaly from odontogenic epithelium: dental lamina or its remnant; basal cells from overlying oral mucosa; enamel organ by degeneration of stellate reticulum.

**Aspirate:** thick, granular, yellowish material.

**Histology:** thin wall lined by **regular keratinized stratified squamous epithelium, usually 5 to 8 cells thick, without rete pegs**; basal cells in **picket fence** or **tombstone** pattern; lining separates easily from connective tissue; capsule thin, usually free of inflammation, may contain dental lamina-like strands, cell nests and **daughter cysts.**"""),
            ("Recurrence", """(`OMS Reference` [p661])

Pronounced tendency to recur, first reported by **Pindborg and Hansen (1963)**: **5 to 62%**, mostly within **5 years.** Reasons: tendency to multiplicity; satellite cysts; very thin fragile lining, portions of which may be left behind."""),
            ("Treatment (Bramley 1971, 1974)", """(`OMS Reference` [p661-p662])

Base treatment on clinical assessment, diagnosis and aspirate tests. **Marsupialization is incorrect in principle.**

| Lesion | Management |
|---|---|
| Small single, regular spherical | Enucleation, intraoral if access good |
| Larger or less accessible, regular | Extraoral enucleation (intraoral would be blind); remove all fragments |
| Unilocular with scalloped/loculated margin; small multilocular | **Marginal excision** keeping posterior and inferior borders; excise adherent mucosa or muscle too; primary closure, secondary healing, or fill with hydroxyapatite, autogenous or allogenous bone |
| Large multilocular with or without perforation | **Resection** with primary or secondary reconstruction: stainless steel, vitallium or titanium plates, mesh; iliac crest, costochondral or allogenous grafts |

Assess each case individually and review over a long follow up."""),
        ],
        [("Primordial versus Dentigerous Cyst", ["Feature", "Primordial", "Dentigerous"],
          [["Tooth", "In place of a missing tooth", "Encloses crown of unerupted tooth"], ["Lining", "Keratinized, 5-8 cells", "Nonkeratinized, 2-3 cells"],
           ["Aspirate", "Thick granular yellowish", "Clear yellowish, cholesterol"], ["Recurrence", "5-62%", "Only if epithelium remains"], ["Source", "OMS Reference [p661-p664]", ""]])],
        "a mandible with a cyst at the angle where the third molar is missing, and the lining with palisaded basal cells.",
        [
            ("Who popularized the term primordial cyst?", "Robinson, 1945. [p660]"),
            ("From what does it arise?", "Primordial odontogenic epithelium before calcified tissue forms. [p660]"),
            ("Incidence?", "5 to 10% of odontogenic cysts. [p661]"),
            ("Commonest site?", "Mandibular angle and ramus. [p661]"),
            ("Why symptom free for long?", "It extends first in the medullary cavity; expansion is late. [p661]"),
            ("Which expansion is rare?", "Lingual and palatal. [p661]"),
            ("Percussion note over it?", "Dull or hollow. [p661]"),
            ("Aspirate?", "Thick granular yellowish material. [p661]"),
            ("Lining thickness?", "5 to 8 cell layers, no rete pegs. [p661]"),
            ("Basal cell pattern?", "Picket fence or tombstone. [p661]"),
            ("Recurrence rate and timing?", "5 to 62%, mostly in first 5 years. [p661]"),
            ("Why is marsupialization wrong?", "High recurrence tendency. [p661]"),
            ("Treatment of small multilocular lesions?", "Marginal excision keeping posterior and inferior borders. [p662]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "cyst_ch37_dentigerous_cyst",
        "Dentigerous (Follicular) Cyst: Features, Radiographic Types, Treatment and Prognosis",
        "9 min read",
        [
            "Enlargement of the follicular space of an impacted or unerupted crown, enclosing it at the cementoenamel junction; Paget (1863) coined the term (OMS Reference, p662).",
            "Commonest developmental odontogenic cyst, about 20% of epithelium lined jaw cysts; 1st to 3rd decades; lower third molar first (p662).",
            "Radiology: unilocular radiolucency around a crown with sclerotic margin; circumferential, lateral and central types; higher tendency to root resorption (p662-p663).",
            "Pericoronal width over 3-4 mm is considered a cyst; aspirate clear yellow fluid with cholesterol crystals; lining 2-3 layers of nonkeratinized reduced enamel epithelium (p663).",
            "Treatment: marsupialization (children) or enucleation with the tooth (adults); neoplastic potential: ameloblastoma, squamous cell and mucoepidermoid carcinoma (p664).",
        ],
        "The cyst is attached at the cementoenamel junction: that single point separates a dentigerous cyst from a radiolucency that merely overlaps a crown.",
        (
            ["Define dentigerous cyst. Describe its clinical and radiographic features, pathogenesis, histology and management."],
            ["Radiographic types of dentigerous cyst.", "Marsupialization in a child with dentigerous cyst.", "Complications and neoplastic potential of dentigerous cyst."],
            ["Who coined the term?", "Commonest teeth involved?", "When is a follicle considered cystic?"],
        ),
        [
            ("Definition, Incidence and Site", """(`OMS Reference` [p662])

> **Dentigerous cyst:** "A dentigerous cyst is one that results because of the enlargement of the follicular space of the whole or part of the crown of an impacted or unerupted tooth and it encloses the crown of an unerupted/impacted tooth at the cementoenamel junction." (`OMS Reference` [p662])

**Paget (1863)** coined the term. Teeth of the adult dentition or occasionally supernumeraries.

- **Incidence:** more common than primordial, less than apical cysts (second commonest cyst); commonest developmental odontogenic cyst, about **20%** of epithelium lined jaw cysts. **1st to 3rd decades**; equal sexes (some slight male), whites more than blacks.
- **Site:** mandible more than maxilla. In descending order: **lower third molars, upper cuspids, upper third molars, lower bicuspids**; also mandibular second premolars. Rarely deciduous; occasionally supernumerary teeth or odontomas."""),
            ("Clinical Features", """(`OMS Reference` [p662])

- May grow large: **facial asymmetry** or **ill fitting dentures** bring the patient; pain if infected.
- A tooth is missing (unless a supernumerary is the cause); adjacent teeth may fail to erupt, tilt or be out of line.
- Smooth, hard, painless prominence; then thinned bone can be indented; then fragmented shell gives **egg shell crackling** (also in other large odontogenic cysts); later **fluctuation.**"""),
            ("Radiological Features", """(`OMS Reference` [p662-p663]; Figs 37.2 to 37.5)

Unilocular radiolucency around the crown of an unerupted or impacted tooth; multilocular effect if irregular with persisting trabeculae; **well defined sclerotic margin** (poorly defined if infected). The tooth may be pushed away: lower third molar to inferior border or ramus; upper canine or incisor into the sinus, nasal floor or orbital floor. **Higher tendency to resorb adjacent roots** than other jaw cysts.

**Three patterns of follicular expansion:** (1) **circumferential**, (2) **lateral**, (3) **central or coronal.**"""),
            ("Pathogenesis, Aspirate and Histology", """(`OMS Reference` [p663-p664])

Fluid accumulates between reduced enamel epithelium or within the enamel organ after complete odontogenesis. **A pericoronal width of more than 3 to 4 mm is considered a cyst.** Another view: early degeneration of stellate reticulum, likely with enamel hypoplasia.

**Aspirate:** clear yellowish fluid, possibly with cholesterol crystals; purulent if infected.

**Histology:** noninflamed: loose fibrous wall with much glycosaminoglycan ground substance and inactive odontogenic rests; mural thickenings may show ameloblastic change. Lining of reduced enamel epithelium, **2 to 3 layers** of flat or nonkeratinizing cuboidal cells, attached at the cementoenamel junction; rarely keratin by metaplasia; sebaceous, mucous or ciliated cells (metaplasia), hyaline bodies, cholesterol clefts, discontinuities with inflammation. A small cyst is hard to distinguish microscopically from a follicle; exclude keratocyst or ameloblastoma."""),
            ("Treatment, Behaviour and Prognosis", """(`OMS Reference` [p664])

Intraoral or extraoral approach according to size, access and whether the tooth is to be saved.

- **Marsupialization (Partsch surgery):** children with very large cysts where teeth are to be kept; the tooth may erupt or be brought into occlusion orthodontically.
- **Enucleation** with the involved tooth in adults (low eruption potential).
- **Salvage in children:** separate lining from the neck with a scalpel when root formation is complete (low risk of dislodgement).

**Behaviour:** ameloblastomas are widely believed to arise in dentigerous cysts ("preameloblastic"); recurrence if epithelium remains. **Neoplastic potential:** ameloblastoma, squamous cell carcinoma, mucoepidermoid carcinoma."""),
        ],
        [("Management by Age", ["Feature", "Child", "Adult"],
          [["Usual procedure", "Marsupialization or lining separation", "Enucleation with tooth"], ["Aim", "Allow eruption", "Remove lesion and tooth"], ["Source", "OMS Reference [p664]", ""]])],
        "circumferential, lateral and central dentigerous cysts around a mandibular third molar with attachment at the cementoenamel junction.",
        [
            ("Define dentigerous cyst.", "Cyst from enlargement of the follicular space of an unerupted or impacted crown, enclosing it at the cementoenamel junction. [p662]"),
            ("Who coined the term?", "Paget, 1863. [p662]"),
            ("Share of jaw epithelial cysts?", "About 20%. [p662]"),
            ("Commonest teeth?", "Lower third molar, upper canine, upper third molar, lower premolar. [p662]"),
            ("Peak decades?", "1st to 3rd. [p662]"),
            ("What is egg shell crackling?", "Sound and sensation of a fragmented thin bony shell on palpation. [p662]"),
            ("Three radiographic types?", "Circumferential, lateral, central (coronal). [p663]"),
            ("Root resorption tendency?", "Higher than in other jaw cysts. [p663]"),
            ("Follicular width indicating cyst?", "More than 3 to 4 mm. [p663]"),
            ("Aspirate?", "Clear yellowish fluid with cholesterol crystals. [p663]"),
            ("Lining?", "2 to 3 layers of nonkeratinized reduced enamel epithelium. [p663]"),
            ("Eponym for marsupialization?", "Partsch surgery. [p664]"),
            ("Tumors that may arise?", "Ameloblastoma, squamous cell and mucoepidermoid carcinoma. [p664]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "cyst_ch37_lateral_periodontal_botryoid_glandular_gingival_cysts",
        "Lateral Periodontal, Botryoid, Glandular Odontogenic and Gingival Cysts (Adult and Newborn)",
        "9 min read",
        [
            "Lateral periodontal cyst lies lateral to roots of vital teeth, inflammatory and collateral primordial causes excluded; 0.7% of oral cysts (OMS Reference, p664).",
            "Botryoid odontogenic cyst (Weathers and Waldron 1973): grape-like multicompartment variant, cuspid-premolar mandible (p665).",
            "Glandular odontogenic cyst: middle aged and older, anterior mandible, multilocular over 1 cm, duct-like structures, 30% recurrence (p665).",
            "Gingival cyst of adult: 0.5% of oral cysts, 5th-6th decade, mandibular canine-premolar attached gingiva; excision curative (p677).",
            "Gingival cysts of newborn: Bohn's nodules (ridges) and Epstein's pearls (midpalatine raphe); no treatment (p677-p678).",
        ],
        "All of these sit beside vital teeth; the aggressive one is the glandular odontogenic cyst, the harmless one the newborn gingival cyst that bursts on its own.",
        (
            ["Describe the lateral periodontal cyst and its variants."],
            ["Lateral periodontal cyst.", "Botryoid odontogenic cyst.", "Glandular odontogenic cyst.", "Gingival cysts of adults.", "Bohn's nodules and Epstein's pearls."],
            ["Are teeth vital in a lateral periodontal cyst?", "Why botryoid?", "Recurrence of glandular odontogenic cyst?"],
        ),
        [
            ("Lateral Periodontal Cyst", """(`OMS Reference` [p664-p665])

> "Lateral periodontal cysts are found lateral to the roots of one or two vital teeth, and in which an inflammatory etiology or a collateral primordial cyst has been excluded on clinical and histological evidence." (`OMS Reference` [p664])

- **Incidence:** chiefly adults, rare; **0.7% of oral cysts.**
- **Site:** mandible more than maxilla; mandibular canine, premolar and third molar roots, then anterior maxilla.
- **Clinical:** usually silent, found radiographically; teeth vital; gingival swelling buccally or lingually (differentiate from gingival cyst). Lingual type at the lower third molar is commoner and if infected can spread severely into the submandibular space.
- **Radiology:** well defined round or ovoid radiolucency with sclerotic margin, lamina dura destroyed, mostly **under 1 cm**, between cervical margin and apex; at third molar roots in the bifurcation or distal.
- **Origin:** reduced enamel epithelium, remnants of dental lamina or rests of Malassez.
- **Aspirate:** serous caseous.
- **Histology:** nonkeratinized stratified squamous lining with localized plaques; wall may be inflamed.
- **Treatment:** enucleation, keeping the tooth; recurrence rare if ever."""),
            ("Botryoid Odontogenic Cyst", """(`OMS Reference` [p665])

Recognized by **Weathers and Waldron (1973)**, from odontogenic rests; probably a **variant of the lateral periodontal cyst.** The largest lesion looked like a **bunch of grapes.** Mandibular canine-premolar region; polycystic radiograph.

**Microscopy:** multiple compartments with very thin septa; lining **1 to 2 cells** of nonkeratinizing squamous epithelium with plaque-like clear cell buds, which may form microcysts. **Behaviour:** the lateral periodontal cyst does not tend to recur (as printed)."""),
            ("Glandular Odontogenic Cyst", """(`OMS Reference` [p665])

Not all experts accept it as a variant of the lateral periodontal cyst because it behaves much more aggressively; few cases reported.

- Middle aged and older, equal sexes; anterior mandible, sometimes maxillary anteriors; may be large.
- **Radiology:** multilocular, well circumscribed, usually **over 1 cm.**
- **Histology:** nonkeratinizing epithelium of varying thickness with focal thickenings, superficial ciliated cuboidal cells, mucous and clear cells forming intraepithelial **duct-like or gland-like structures** (hence the name).
- **Treatment:** enucleation; **recurrence 30%**; some recommend en bloc resection. Transformation to central mucoepidermoid carcinoma reported."""),
            ("Gingival Cyst of the Adult", """(`OMS Reference` [p677])

- **Etiology:** dental lamina remnants (rests of Serres); traumatic implantation; enamel organ or surface epithelial islands; cystic degeneration of deep surface projections; glandular elements.
- **Incidence:** **0.5%** of oral cysts, 5th or 6th decade, no sex predilection.
- **Site:** mandible more; canine-premolar region.
- **Clinical:** attached gingiva or interdental papilla labially; painless, slow, smooth, normal or bluish, soft fluctuant; teeth vital; large ones may erode cortex superficially.
- **Histology:** stratified squamous lining with fluid, like lateral periodontal cyst but in gingiva.
- **Treatment:** excision curative, no recurrence."""),
            ("Gingival Cyst of Infants and Newborn", """(`OMS Reference` [p677-p678])

- **Bohn's nodules:** buccal or lingual aspects of the dental ridges. **Epstein's pearls:** along the midpalatine raphe, considered nonodontogenic.
- Arise from epithelial remnants of dental lamina; frequent in neonates, rare after **3 months.**
- Discrete white swellings, single or multiple, like a mucocele.
- Thin stratified squamous lining, possibly parakeratinized, with desquamated keratin.
- **No treatment:** rupture spontaneously as teeth erupt."""),
        ],
        [("Bohn's Nodules versus Epstein's Pearls", ["Feature", "Bohn's nodules", "Epstein's pearls"],
          [["Site", "Buccal or lingual aspect of dental ridge", "Midpalatine raphe"], ["Origin", "Dental lamina remnants", "Considered nonodontogenic"], ["Treatment", "None", "None"], ["Source", "OMS Reference [p677]", ""]])],
        "positions of lateral periodontal cyst, botryoid cyst, adult gingival cyst and the newborn nodules on the ridge and raphe.",
        [
            ("Define lateral periodontal cyst.", "Cyst lateral to roots of vital teeth with inflammatory and collateral primordial causes excluded. [p664]"),
            ("Share of oral cysts?", "0.7%. [p664]"),
            ("Usual size?", "Less than 1 cm. [p664]"),
            ("Dangerous variety?", "Lingual lower third molar type, spreading to submandibular space if infected. [p664]"),
            ("Treatment?", "Enucleation keeping the tooth. [p665]"),
            ("Who recognized the botryoid cyst?", "Weathers and Waldron, 1973. [p665]"),
            ("Meaning of botryoid?", "Like a bunch of grapes. [p665]"),
            ("Why is the glandular cyst so named?", "Duct-like and gland-like structures in the epithelium. [p665]"),
            ("Recurrence of glandular odontogenic cyst?", "30%. [p665]"),
            ("Share of gingival cyst of adult?", "0.5% of oral cysts. [p677]"),
            ("Rests of Serres are remnants of?", "Dental lamina. [p677]"),
            ("Where are Epstein's pearls?", "Along the midpalatine raphe. [p677]"),
            ("Treatment of newborn gingival cysts?", "None; they rupture on eruption. [p678]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "cyst_ch37_calcifying_odontogenic_gorlin_cyst",
        "Calcifying Odontogenic Cyst (Gorlin's Cyst): Classification, Ghost Cells and Treatment",
        "7 min read",
        [
            "Described by Gorlin and associates (1962, 1964); WHO 2005 reclassified it as a cystic neoplasm, the ghost cell tumor (OMS Reference, p665).",
            "Children and young adults, peak 2nd decade; anterior mandible; usually central, sometimes peripheral on gingiva (p665).",
            "The only cyst that may produce calcifications: mixed radiolucent/radiopaque (p665).",
            "Lining 6-8 cells with ameloblast-like basal cells and ghost cells that calcify (p667).",
            "Simple enucleation is never followed by recurrence; wider excision if with another tumor such as ameloblastic fibroma (p667).",
        ],
        "Do not confuse Gorlin's cyst (calcifying odontogenic cyst) with the cyst of Gorlin's syndrome, which is the keratocyst.",
        (
            ["Describe the calcifying odontogenic cyst."],
            ["Gorlin's cyst.", "Ghost cells.", "Classification of odontogenic ghost cell lesions."],
            ["Which cyst shows calcifications?", "Peak age?", "What are ghost cells?"],
        ),
        [
            ("Nomenclature and Classification", """(`OMS Reference` [p665])

**Calcifying epithelial odontogenic cyst (Gorlin's cyst).** WHO 2005 reclassified it as a cystic neoplasm, the **ghost cell tumor.** A developmental odontogenic lesion resembling the **calcifying epithelioma of Malherbe**, first described by **Gorlin and associates (1962, 1964).** Not to be confused with the keratocyst of Gorlin's syndrome.

**Classification of odontogenic ghost lesions**

| Group | Lesion |
|---|---|
| I | Simple cysts: calcifying epithelial odontogenic cyst (CEOC) |
| II | Cysts associated with odontogenic hamartomas or benign neoplasms: CCOT |
| III | Solid benign odontogenic neoplasms with similar cells and dentinoid |
| IV | Malignant odontogenic neoplasms like dentinogenic ghost cell tumor: ghost cell odontogenic carcinoma |"""),
            ("Incidence, Site and Clinical Features", """(`OMS Reference` [p665]; Figs 37.7A, B)

Very few cases; no sex predilection; wide age range, commoner in children and young adults, **peak 2nd decade.** Either jaw, most often **anterior mandible**; central, also peripheral gingival lesions.

Often symptomless; **swelling** is the commonest complaint, rarely pain. Central lesions give hard bony expansion, lingual and palatal expansion may occur; cysts near periosteum cause a saucer-shaped depression; teeth may be displaced."""),
            ("Radiology and Pathogenesis", """(`OMS Reference` [p665-p667]; Figs 37.7C to E)

**The only cyst that may produce calcifications**, so mixed radiolucent/radiopaque. Small ones lie between roots; margins defined or irregular; uni or multilocular; cortical perforation possible; irregular specks to large calcified areas; may be associated with **complex odontoma** or unerupted tooth; root resorption may occur.

**Origin:** remnants of dental lamina, stellate reticulum, reduced enamel epithelium. The lining can induce dental tissue, so odontoma, dentinoid, or ameloblastoma, odontoameloblastoma, ameloblastic fibroma or fibro-odontoma may be in the wall."""),
            ("Histopathology", """(`OMS Reference` [p667]; Fig. 37.7F)

Unique and pathognomonic. Odontogenic stratified squamous lining **6 to 8 cells** thick with columnar or cuboidal basal cells showing **reversal of polarity** like ameloblasts. Patches of swollen eosinophilic cells lose their nuclei leaving a clear hole: **ghost cells**, which fuse and calcify (the radiographic opacities), separated by intercellular oedema. Irregular dentin or osteodentin; sometimes melanin; foreign body giant cell reaction; odontogenic strands in wall. The solid form is the **ghost cell tumor.**"""),
            ("Treatment", """(`OMS Reference` [p667])

- **Simple enucleation is never followed by recurrence.**
- With another odontogenic tumor such as ameloblastic fibroma: **wider excision.** With complex odontoma: conservative removal.
- The noncystic solid variant (odontogenic/dentinogenic ghost cell tumor) and a rare malignant **odontogenic ghost cell carcinoma** are known."""),
        ],
        [("Gorlin's Cyst versus Keratocyst of Gorlin's Syndrome", ["Feature", "Gorlin's cyst", "Syndrome keratocyst"],
          [["Hallmark", "Ghost cells, calcification", "Keratinizing lining, multiple cysts"], ["Radiology", "Mixed radiolucent/opaque", "Radiolucent"], ["Source", "OMS Reference [p665-p667]", ""]])],
        "the cyst lining with palisaded ameloblast-like basal cells, stellate layer, ghost cells and calcifications.",
        [
            ("Who described it?", "Gorlin and associates, 1962 and 1964. [p665]"),
            ("WHO 2005 name?", "A cystic neoplasm: ghost cell tumor, CCOT. [p665]"),
            ("Which lesion does it resemble in skin?", "Calcifying epithelioma of Malherbe. [p665]"),
            ("Peak age?", "Second decade. [p665]"),
            ("Commonest site?", "Anterior mandible. [p665]"),
            ("Commonest complaint?", "Swelling. [p665]"),
            ("Only cyst with calcifications?", "Calcifying odontogenic cyst. [p665]"),
            ("Associated lesion often?", "Complex odontoma or unerupted tooth. [p666]"),
            ("Lining thickness?", "6 to 8 cells. [p667]"),
            ("What are ghost cells?", "Swollen eosinophilic cells that lost their nuclei and tend to calcify. [p667]"),
            ("Recurrence after enucleation?", "Never for the simple cyst. [p667]"),
            ("Malignant counterpart?", "Odontogenic ghost cell carcinoma. [p667]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "cyst_ch37_radicular_residual_paradental_and_multiple_cysts",
        "Radicular Cyst, Residual Cyst, Paradental Cyst and Multiple Cysts",
        "11 min read",
        [
            "Radicular cyst: inflammatory cyst from pulpal infection; commonest odontogenic cyst, 75% of jaw cysts; anterior maxilla; 3rd and 4th decades; tooth nonvital (OMS Reference, p667).",
            "Lining from cell rests of Malassez: initiation (granuloma), cyst formation, enlargement (p668).",
            "Aspirate straw or brownish with cholesterol clefts; stratified squamous lining up to 5 mm with inflammation and Rushton's hyaline bodies (p668).",
            "Treatment: RCT with apicoectomy or extraction, enucleation with primary closure; large ones near antrum, nerve or nose may be marsupialized (p668).",
            "Residual cyst remains after the causative tooth is removed; paradental cyst lies distal to a third molar or buccal to a molar with enamel extension (p668-p669).",
        ],
        "Vitality testing decides it: a periapical cyst demands a nonvital tooth; a radiolucency around a vital apex is something else.",
        (
            ["Describe the radicular cyst under pathogenesis, clinical and radiographic features, histology and management."],
            ["Radicular cyst.", "Residual cyst.", "Paradental cyst.", "Multiple jaw cysts."],
            ["Commonest cyst of the jaws?", "Source of the lining?", "What are Rushton's bodies?"],
        ),
        [
            ("Definition, Incidence and Site", """(`OMS Reference` [p667]; Fig. 37.8)

> **Radicular cyst:** "The radicular cyst is an inflammatory cyst which results due to infection extending from the pulp into surrounding periapical tissues." (`OMS Reference` [p667])

Apical: **periapical radicular cyst**; on the side of the root of a pulpless tooth: **lateral radicular cyst** (distinguish from the developmental lateral periodontal cyst of a vital tooth).

- **Commonest** odontogenic cyst, **75% of all jaw cysts**; males more; rare in 1st decade, **peak 3rd and 4th.**
- **Site:** anterior maxilla most (incisors prone to caries, trauma, developmental pulp death, irritating restorations); maxilla **3 times** the mandible, 60 to 70% (as printed). In the mandible posterior teeth; separate small cysts may arise from each apex.
- Figure caption (Fig. 37.8): periodontal cysts: apical **70%**, lateral **20%**, residual **10%.**"""),
            ("Clinical Features", """(`OMS Reference` [p667-p668])

Frequently symptomless; slowly enlarging swelling; pain with suppuration. Bony hard, then springy and fluctuant. Maxilla: buccal and palatal, or only palatal from lateral incisor or palatal root; mandibular lingual expansion very rare. Mucosa normal, then dilated vessels, then **dark bluish.** Sinus discharging pus or brownish fluid if infected. Tooth **nonvital**, discolored, fractured, heavily restored or failed root canal; may be tender to percussion, mobile or displaced. Deciduous or permanent. Temporary paresthesia with infection; pathologic fracture possible."""),
            ("Radiology and Pathogenesis", """(`OMS Reference` [p668])

Round, pear or ovoid radiolucency with a narrow radiopaque margin continuous with the lamina dura; line lost when very large or infected; root resorption rare. Lateral cyst with accessory canal or lateral perforation.

**Lining from epithelial cell rests of Malassez**, in three phases:

1. **Initiation:** chronic low grade invasion from necrotic pulp forms a **periapical granuloma**, activating rests into strands, arcades or rings.
2. **Cyst formation:** cavity lined by stratified squamous epithelium: central cells die as size increases and nutrients and oxygen fall; central cells desquamate while others orient to the nourishing connective tissue; or cells orient peripherally to isolate the necrotic centre.
3. **Enlargement:** mural growth, fluid accumulation and retention, raised hydrostatic pressure, bone resorption."""),
            ("Aspirate, Histology, Treatment and Prognosis", """(`OMS Reference` [p668])

**Aspirate:** straw or brownish with cholesterol clefts and a few keratin flakes; dirty white caseous material or pus with long standing infection.

**Histology:** stratified squamous lining, thin or up to **5 mm**, with polymorphs; **Rushton's hyaline bodies**, mucous or ciliated cells; collagenous and loose connective tissue capsule with acute and chronic inflammation.

**Treatment:** extract the nonvital tooth, or retain by endodontics and apicoectomy; **always excise external sinus tracts** (prevent epithelial ingrowth). Usual surgery **enucleation with primary closure**; very small cysts through the socket; large cysts near antrum, inferior alveolar bundle or nose: **marsupialization.**

**Prognosis:** squamous cell carcinoma may arise from the lining; **Browne and others (1972):** dysplasia and keratin metaplasia may precede it."""),
            ("Residual Cyst", """(`OMS Reference` [p668-p669]; Figs 37.9)

> "A residual cyst is one that is overlooked after the causative root or tooth is extracted." (`OMS Reference` [p668])

**Causes:** incompletely removed periapical granuloma or cyst; unrecognized lateral dentigerous cyst left after removing an impacted tooth; cyst on a deciduous or retained tooth that exfoliates or is extracted unknowingly.

- Less common than radicular; middle aged and elderly; no sex predilection; **maxilla more**, typically edentulous sites.
- Mostly asymptomatic; large ones: pathologic fracture or encroachment.
- Histology as the original lesion.
- Treat as radicular cyst, **preserving edentulous ridge contour.**"""),
            ("Paradental Cyst and Multiple Cysts", """(`OMS Reference` [p669])

**Paradental cyst:** distal to a third molar, or **mandibular infected buccal cyst** on the buccal aspect of a first molar with enamel extension into the furcation (**buccal bifurcation** or inflammatory collateral cyst). Pericoronitis stimulates rests of Malassez or reduced enamel epithelium. 2nd or 3rd decade, equal sexes; well circumscribed sclerotic radiolucency; histology like radicular; extract molar and enucleate.

**Multiple cysts:** mostly dentigerous, keratocystic odontogenic tumor or radicular. Multiple radicular with several carious nonvital teeth (maxillary incisors, mandibular posteriors); multiple dentigerous symmetrically in both jaws or scattered (Figs 37.10)."""),
        ],
        [("Radicular versus Lateral Periodontal Cyst", ["Feature", "Radicular (lateral)", "Lateral periodontal"],
          [["Nature", "Inflammatory", "Developmental"], ["Tooth", "Nonvital", "Vital"], ["Source", "OMS Reference [p664]", "[p667]"]])],
        "a nonvital incisor with periapical granuloma progressing to a cyst with rests of Malassez, lining and capsule.",
        [
            ("Commonest jaw cyst?", "Radicular cyst, 75%. [p667]"),
            ("Peak age?", "3rd and 4th decades. [p667]"),
            ("Commonest site and why?", "Anterior maxilla; incisors prone to caries, trauma and restoration irritation. [p667]"),
            ("Vitality of the tooth?", "Nonvital. [p668]"),
            ("Source of lining?", "Cell rests of Malassez. [p668]"),
            ("Three phases?", "Initiation, cyst formation, enlargement. [p668]"),
            ("Radiographic margin?", "Narrow radiopaque line continuous with lamina dura. [p668]"),
            ("Hyaline bodies are called?", "Rushton's hyaline bodies. [p668]"),
            ("Why excise sinus tracts?", "To prevent epithelial ingrowth. [p668]"),
            ("When marsupialize?", "Large cysts near antrum, inferior alveolar bundle or nose. [p668]"),
            ("Define residual cyst.", "A cyst overlooked after the causative root or tooth is extracted. [p668]"),
            ("Jaw favoured by residual cyst?", "Maxilla. [p669]"),
            ("Other names of paradental cyst?", "Mandibular infected buccal, buccal bifurcation, inflammatory collateral cyst. [p669]"),
        ],
    ),
]
