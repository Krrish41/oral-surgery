# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 9, Cysts and Tumors
Chapter 37: Cysts of the Jaws and Oral/Facial Soft Tissues (OMS Reference, PDF pages 682-690), part C

Essay topics in this file:
13. Diagnosis of jaw cysts: clinical features, vitality, imaging, aspiration and biopsy
14. Marsupialization and its modifications
15. Enucleation, complications and follow up
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cyst_ch37_a import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 13
    _topic(
        "cyst_ch37_diagnosis_aspiration_biopsy_assessment",
        "Diagnosis of Cysts of the Jaws: Clinical Features, Vitality Tests, Radiography, Aspiration, Biopsy and Assessment",
        "10 min read",
        [
            "A smooth rounded expansion of the jaw is a cyst until proved otherwise; expansion of both plates suggests a lesion other than a cyst (OMS Reference, p682).",
            "Vitality tests on all related teeth before and after treatment (p682).",
            "Periapical, occlusal, oblique lateral, OPG, PA mandible, Water's projection, CT and contrast (lipiodol, triosil) (p683).",
            "Aspirate with an 18 gauge needle and 5 or 10 mL syringe; failure to aspirate liquid usually means a solid tumor (p683-p684).",
            "Keratocyst protein under 5.0 g/100 mL with parakeratinized cells; dentigerous protein above 4.0 g/100 mL with cholesterol (p683).",
        ],
        "Place the biopsy incision so that it can be incorporated in the definitive flap and closed over sound bone.",
        (
            ["How will you diagnose a cyst of the jaw? Describe the clinical features and investigations."],
            ["Aspiration in the diagnosis of cysts.", "Radiography of jaw cysts.", "Egg shell crackling.", "Why should cysts be treated?"],
            ["Gauge of aspiration needle?", "Which view for anterior antral cysts?", "What does failure to aspirate mean?"],
        ),
        [
            ("Why Treat a Cyst", """(`OMS Reference` [p682])

Cysts tend to increase in size and disfigure; tend to get infected; weaken the jaw (pathological fracture); some undergo changes so histology is needed for certainty; can prevent eruption and disturb the dentition."""),
            ("Clinical Features in Diagnosis", """(`OMS Reference` [p682])

- Most are found on radiographs before expansion shows.
- **Smooth rounded expansion: a cyst until proved otherwise.**
- Change in denture fit with swelling: suspect cyst/tumor.
- Missing tooth, especially in the young: dentigerous cyst.
- Carious, discolored, fractured or heavily filled related tooth: apical periodontal cyst.
- Tilted crowns: roots displaced by cyst/tumor.
- Fluid escaping from a socket on extraction with a sizeable radicular cyst.
- Infected cysts: painful tender swelling, sinuses.
- Percussion over a solitary bone cyst: dull or hollow.
- Fissural cysts small; periodontal cysts anywhere in the arch; dentigerous mainly third molars, canines, premolars; solitary bone cyst virtually mandibular; static cavity beneath the dental canal.
- Large cysts deflect the neurovascular bundle; paresthesia and anesthesia rare; infection may cause neuropraxia.
- Smooth hard painless prominence, usually labial; lingual expansion alone possible with odontogenic cysts of ramus or third molar; **expansion of both plates generally indicates a lesion other than a cyst.**
- **Egg shell crackling:** thinned fragile outer shell; **fluctuation:** lining immediately beneath mucosa."""),
            ("Vitality Tests", """(`OMS Reference` [p682])

Essential **preoperatively and postoperatively** on all related teeth whatever the treatment. Vital beside primordial, fissural, solitary bone and other nonodontogenic cysts (unless coincidental disease); **nonvital** with apical periodontal cysts; **vital** with lateral periodontal cyst; infected cysts may give temporary absent response from pressure."""),
            ("Radiography and Contrast", """(`OMS Reference` [p683])

| View | Use |
|---|---|
| Periapical | Clear image of small lesions |
| Maxillary occlusal | Palatal bone destruction |
| Mandibular occlusal | Inner or outer plate expansion |
| Oblique lateral, OPG | Full extent and damage to neighbours |
| PA mandible | Lateral and medial ramus expansion; posterior antral cyst |
| **Water's** | Anterior antral cysts |
| CT | Large and multicystic lesions |

Multilocular lesions: differentiate giant cell lesions, myxoma, hemangioma, ameloblastoma.

**Radiopaque dyes** (lipiodol, triosil) injected after aspiration when size and relations are doubtful; not with force, avoid soft tissue overflow; aspirate the contrast afterwards. Also follows regression of a marsupialized lesion."""),
            ("Aspiration (Table 37.4)", """(`OMS Reference` [p683-p684])

Distinguishes maxillary cyst from sinus, cyst from solid tumor, ABC from central cavernous hemangioma, and cysts from one another. After topical or a little local anesthetic, use an **18 gauge** needle with a **5 or 10 mL** syringe. **Failure to aspirate liquid usually means a solid tumor.**

| Pathology | Aspirate | Other findings |
|---|---|---|
| Dentigerous cyst | Clear pale straw fluid | Cholesterol crystals; protein over 4.0 g/100 mL (like serum) |
| Keratocystic odontogenic tumor | Dirty creamy white viscoid suspension | Parakeratinized epithelium; protein under 5.0 g/100 mL, mostly albumin |
| Periodontal cysts | Clear pale yellow straw fluid | Cholesterol crystals; protein 5 to 11 g/100 mL |
| Infected cyst | Pus or brownish, seropurulent, pasty or caseous | Polymorphs, foam cells, cholesterol clefts |
| Mucocele, ranula | Mucus | |
| Gingival cyst | Clear fluid | |
| Solitary bone cyst | Serous or sanguineous fluid, blood or empty | Necrotic clot |
| Stafne's cavity | Empty, yields air | |
| Dermoid | Thick sebaceous material | |
| Fissural | Mucoid fluid | |
| Vascular cyst walls | Fresh blood | |
| Intramedullary cavernous hemangioma | Syringe full of venous blood | |
| Arterial or AV malformation | Bright red pulsatile blood that pushes the plunger | |"""),
            ("Biopsy", """(`OMS Reference` [p684])

Valuable for differential diagnosis and to separate cyst from tumor; under local anesthesia or conscious sedation. Place the incision with the future exposure in mind so closure is accurate and infection avoided. Send for histopathology. Generally advisable before surgery for **large lesions and when in doubt.**"""),
            ("Assessment", """(`OMS Reference` [p684])

- Size and extent of bone loss; if fracture risk, prepare splints or intermaxillary ligation or plan immediate grafting.
- Relation to nose, sinus, inferior dental and infraorbital nerves, orbital floor.
- Preserve vital, periodontally sound functional teeth.
- Nonvital teeth in sound bone: root filling and apicoectomy; nonfunctional mobile unrestorable: extract.
- Extensive loss: consent and planned rehabilitation (reconstruction plates, grafts, hydroxyapatite).
- Acutely infected: antibacterials or drainage before surgery.
- Multicystic: look for a syndrome.
- Vitality tests until bone formation is complete."""),
        ],
        [("Aspirates: Dentigerous, Keratocyst and Periodontal", ["Feature", "Dentigerous", "Keratocyst", "Periodontal"],
          [["Appearance", "Straw, clear", "Creamy white viscoid", "Straw, clear"], ["Protein per 100 mL", "Over 4.0 g", "Under 5.0 g", "5 to 11 g"],
           ["Cells or crystals", "Cholesterol", "Parakeratinized cells", "Cholesterol"], ["Source", "OMS Reference [p683]", "", ""]])],
        "a diagnostic flow chart: history and examination, vitality, radiographs, aspiration, biopsy, assessment.",
        [
            ("Smooth rounded jaw expansion means?", "A cyst until proved otherwise. [p682]"),
            ("Expansion of both cortices suggests?", "A lesion other than a cyst. [p682]"),
            ("When are vitality tests done?", "Before and after treatment on all related teeth. [p682]"),
            ("View for anterior antral cyst?", "Water's projection. [p683]"),
            ("View for palatal destruction?", "Maxillary occlusal. [p683]"),
            ("Contrast media named?", "Lipiodol and triosil. [p683]"),
            ("Needle for aspiration?", "18 gauge with 5 or 10 mL syringe. [p684]"),
            ("Failure to aspirate means?", "Usually a solid tumor. [p684]"),
            ("Aspirate of keratocyst?", "Creamy white suspension with parakeratinized cells, protein under 5 g/100 mL. [p683]"),
            ("Protein in dentigerous cyst?", "Over 4 g/100 mL. [p683]"),
            ("Sign of AV malformation on aspiration?", "Bright red pulsatile blood pushing the plunger. [p683]"),
            ("Aspirate of Stafne cavity?", "Air from an empty cavity. [p683]"),
            ("When is biopsy advised?", "Large lesions and doubtful cases. [p684]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 14
    _topic(
        "cyst_ch37_marsupialization_partsch_and_modifications",
        "Marsupialization (Decompression): Principle, Indications, Partsch I, Partsch II (Waldron) and Opening into Nose or Antrum",
        "11 min read",
        [
            "Marsupialization creates a surgical window in the cyst wall and evacuates contents, lowering pressure to promote shrinkage and bone fill (OMS Reference, p684).",
            "Indications: young child with tooth germs, debilitated elderly, proximity to vital structures, eruption of teeth, very large cyst, vitality of many teeth (p684).",
            "Partsch I: window 1 cm or larger, 0.5-1 cm from gingival margin or inverted U flap; suture lining to mucosa; pack 7-14 days (p685-p686).",
            "Waldron (1941) or Partsch II: marsupialization then later enucleation (p686).",
            "Disadvantages: pathologic tissue left behind, lining not fully examined, long healing and aftercare (p685).",
        ],
        "Marsupialization trades a small operation for long aftercare and unexamined tissue: choose it when enucleation would cost a tooth, a nerve or the mandible.",
        (
            ["Define marsupialization. Give its indications, advantages, disadvantages and technique."],
            ["Partsch II operation.", "Marsupialization into the antrum.", "Cyst plug.", "Whitehead's varnish."],
            ["Who described Partsch II?", "How long is the pack kept?", "Size of window?"],
        ),
        [
            ("Basic Methods of Treatment", """(`OMS Reference` [p684])

1. **Marsupialization (decompression):** Partsch I; Partsch II (marsupialization then enucleation); marsupialization by opening into nose or antrum.
2. **Enucleation:** with packing; with primary closure; with primary closure and reconstruction/bone grafting."""),
            ("Principle and Indications", """(`OMS Reference` [p684])

> **Marsupialization (Partsch) or decompression:** "Marsupialization (Partsch) or decompression refers to creating a surgical window in the wall of the cyst, and evacuation of the cystic contents." (`OMS Reference` [p684])

It lowers intracystic pressure and promotes shrinkage and bone fill; only the window piece is removed.

- **Age:** young child with developing germs (enucleation would damage buds); elderly debilitated patient (less stressful).
- **Vital structures:** risk of oronasal/oroantral fistula, neurovascular injury or damage to vital teeth.
- **Eruption:** dentigerous or pseudofollicular keratocyst in the young.
- **Size:** very large cysts where enucleation risks fracture.
- **Vitality:** many adjacent erupted apices involved."""),
            ("Advantages and Disadvantages", """(`OMS Reference` [p684-p685])

**Advantages:** simple; spares vital structures; allows eruption; prevents oronasal/oroantral fistula and pathological fracture; less operating time and blood loss; lining shrinks; endosteal bone forms; ridge preserved.

**Disadvantages:** pathologic tissue left in situ; entire lining not examined; slow healing; inconvenience; long follow up; irrigation; plug adjustments; pack changes; possible secondary surgery; slit-like food pockets; risk of invagination and new cyst."""),
            ("Partsch I Technique", """(`OMS Reference` [p685-p686]; Figs 37.19)

1. LA, or GA/conscious sedation. **Aspirate** the contents.
2. **Incision:** circular, oval or elliptic **1 cm or larger**, **0.5 to 1 cm** from gingival margins or crest; or **inverted U flap** based at the buccal sulcus.
3. **Thin bone:** incise through mucoperiosteum, bone and lining into the cavity. **Thick bone:** circle of bur holes joined and removed with rongeur or mosquito forceps.
4. Remove the lining window with a scalpel against the bone edge; **send for histology**; inspect the rest; irrigate.
5. Suture lining to oral mucosa (continuous or interrupted); or turn the U flap into the cavity and suture the rest (overlap does not matter).
6. **Pack** with half or one inch ribbon gauze with antibiotic ointment, Whitehead's varnish, tincture benzoin or **BIPP**; lay along the floor side to side; secure with sutures; keep **7 to 14 days**; by 2 weeks the junction has healed.
7. **Maintenance:** irrigate with antiseptic rinse from a disposable syringe.
8. **Plug:** keeps the orifice patent and clean; stable, retentive, cannot be swallowed or inhaled; resilient first, later acrylic from a wax or compound impression (may attach to a denture); vent to prevent pressure.
9. **Healing:** some permanent depression of the alveolus may remain.

**Whitehead's varnish:** benzoin 10 g, iodoform 10 g, storax 7.5 g, balsam of Tolu 5 g, solvent ether to 100 mL."""),
            ("Partsch II (Waldron 1941)", """(`OMS Reference` [p686])

Two stages: marsupialize, then **enucleate** when the cavity is smaller and examine all tissue.

**Indications:** bone has covered vital structures; bone fill has strengthened the jaw; patient cannot keep the cavity clean; to detect occult pathology.

**Advantages:** thickened lining eases enucleation; spares vital structures; less morbidity; faster healing; residual tissue examined. **Disadvantage:** second operation and its complications."""),
            ("Marsupialization by Opening into Nose or Antrum", """(`OMS Reference` [p686-p687]; Figs 37.20)

For large maxillary cysts encroaching on antrum or nose.

**Advantages:** primary oral closure; pressure relieved into sinus or nose; cavity becomes lined by respiratory epithelium; adjacent structures protected; normal antral and nasal anatomy restored. **Disadvantage:** oroantral or oronasal fistula if the wound breaks down.

**Technique:** buccal approach; gingival curvilinear incision with **45 degree** releasing incisions; extract or root treat involved teeth; raise flap with Howarth's elevator; enlarge the bony opening with rongeurs sparing infraorbital nerve and lining; make a window in the lining (Partsch I) or enucleate it whole; **second unroofing** of antral lining to join the cavities so ciliated mucus secreting epithelium lines it; intranasal antrostomy may be added; pack with benzoin or antibiotic ribbon gauze or antral balloon; watertight primary closure."""),
        ],
        [("Marsupialization versus Enucleation", ["Feature", "Marsupialization", "Enucleation"],
          [["Lining", "Left in situ", "Removed entirely"], ["Histology", "Window only", "Whole lining"], ["Healing", "Slow, open", "Rapid, primary"],
           ["Aftercare", "Packs, plug, irrigation", "Little"], ["Source", "OMS Reference [p684-p687]", ""]])],
        "cross-sections of Partsch I (window, sutured margin, pack), then shrinkage and enucleation of Partsch II.",
        [
            ("Define marsupialization.", "Creating a surgical window in the cyst wall and evacuating contents. [p684]"),
            ("Effect on pressure?", "Lowers intracystic pressure so the cyst shrinks and bone fills. [p684]"),
            ("Give four indications.", "Young child, debilitated elderly, near vital structures, eruption of teeth, very large cyst. [p684]"),
            ("Main disadvantage?", "Pathologic tissue left and not fully examined. [p685]"),
            ("Size of window?", "1 cm or larger. [p685]"),
            ("Distance from gingival margin?", "0.5 to 1 cm. [p685]"),
            ("Pack duration?", "7 to 14 days. [p686]"),
            ("What is BIPP?", "Bismuth iodoform paraffin paste. [p686]"),
            ("Whitehead varnish constituents?", "Benzoin, iodoform, storax, balsam of Tolu in ether. [p686]"),
            ("Why vent the plug?", "To prevent pressure build up. [p686]"),
            ("Partsch II is also called?", "Waldron's method, 1941. [p686]"),
            ("Releasing incision angle for antral method?", "45 degrees. [p686-p687]"),
            ("What lines the cavity after opening into antrum?", "Ciliated mucus secreting respiratory epithelium. [p687]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 15
    _topic(
        "cyst_ch37_enucleation_complications_follow_up",
        "Enucleation of Cysts: Packing, Primary Closure (Intraoral and Extraoral), Reconstruction, Complications and Follow Up",
        "11 min read",
        [
            "Enucleation lets a mucoperiosteal flap cover the cavity, which fills with clot that organizes into bone (OMS Reference, p687).",
            "Intraoral: flap on sound bone, lining eased with concave surface of instrument facing it; separate along nerves, never across (p688).",
            "Extraoral: incision 1.5-2 cm below the inferior border, adrenaline saline 1:300,000, protect marginal mandibular nerve (p688-p689).",
            "Remove 1-2 mm of peripheral bone; Stoelinga: Carnoy's solution to reduce recurrence; drain 48-72 hours if over 4-5 cm (p689-p690).",
            "Perforated destroyed mandible: reconstruction plate or graft with intermaxillary ligation 4-6 weeks; follow primordial cysts at least up to 8 years (p690).",
        ],
        "Dissect along the nerve, never across it, and keep the curette's concave face toward the lining so the sac comes out whole.",
        (
            ["Describe enucleation of jaw cysts by intraoral and extraoral approaches. Add a note on complications."],
            ["Enucleation with primary closure.", "Enucleation and packing.", "Complications of cyst surgery.", "Carnoy's solution in cyst surgery."],
            ["Indications of enucleation?", "Where is the submandibular incision placed?", "Duration of drain?"],
        ),
        [
            ("Principle, Indications, Advantages and Disadvantages", """(`OMS Reference` [p687])

The cavity is covered by a mucoperiosteal flap, fills with clot and organizes into normal bone.

**Indications:** odontogenic primordial cysts; recurrence of any cyst.

**Advantages:** primary closure; rapid healing; less postoperative care; whole lining examined.

**Disadvantages:** healing cannot be observed; unerupted teeth in a dentigerous cyst removed in the young; large cyst removal weakens the mandible (fracture); damage to vital structures; pulpal necrosis."""),
            ("Enucleation and Packing", """(`OMS Reference` [p687-p688])

When previous or present infection in a large cyst would make primary closure fail, or edges cannot be approximated: enucleate and pack as in marsupialization; heals by granulation until epithelialized. Also used secondarily for dehiscence after primary closure."""),
            ("Intraoral Enucleation with Primary Closure", """(`OMS Reference` [p688]; Figs 37.21)

1. LA, sedation or GA.
2. Incision round the necks of involved teeth and one on either side (flap on sound bone), crestal if edentulous; releasing incisions into the sulcus with a broader base; buccal or palatal; three sided (trapezoidal) flap, reflected from the anterior incision working parallel to the margin. Reflection is hard at sinus tracts or eroded cortex.
3. Remove bone (chisel and mallet or burs, rongeur to enlarge an existing window); peel thin fragments; separate lining with mosquito forceps and elevator.
4. Ease the lining with curved curettes, **Mitchell's trimmer** or elevator, **concave surface facing the lining**; avoid rupture; peanut gauze in a hemostat for adherent areas; aspirate to shrink the sac if needed.
5. Separate **along the nerve, never across it or from inside the cyst** (inferior alveolar, infraorbital). Remove in one piece.
6. Extract planned teeth; apicoectomy and seal of endodontically treated teeth; remove remnants; suture nasal or antral tears with 3-0 absorbable.
7. Haemostasis: pressure, bone wax, gelfoam, diathermy. Irrigate with saline and **povidone iodine 2%.**
8. Leave the cavity or fill (resorbable sponge, HA, autogenous or allogenous bone); replace flap with interdental sutures."""),
            ("Extraoral Enucleation", """(`OMS Reference` [p688-p690])

For large inaccessible mandibular lesions (pseudofollicular dentigerous cysts of ramus, body and angle).

1. GA; infiltrate saline with adrenaline **1:300,000.**
2. Submandibular incision (may extend behind the ramus) **1.5 to 2 cm below the inferior border** through skin and subcutaneous tissue.
3. Layered dissection: superficial cervical fascia, platysma, deep cervical fascia; protect the **marginal mandibular nerve**; clamp and ligate facial artery and vein; cauterize small bleeders.
4. Divide the pterygomasseteric sling, incise periosteum, raise superiorly; enlarge or create a window.
5. Enucleate or do **marginal excision (Bramley)**; histology.
6. Curette remnants; remove **1 to 2 mm** of peripheral bone (vulcanite round bur with irrigation).
7. **Stoelinga:** Carnoy's solution to reduce recurrence.
8. Layered closure; in cysts beyond **4 to 5 cm** a vacuum drain for **48 to 72 hours**; skin by interrupted, vertical mattress or subcuticular sutures; pressure dressing."""),
            ("Enucleation with Reconstruction", """(`OMS Reference` [p690])

When cortices and inferior border are destroyed: reconstruct primarily with a stainless steel or titanium reconstruction plate, or iliac crest or costochondral grafts; watertight intra and extraoral closure; **intermaxillary ligation 4 to 6 weeks.**"""),
            ("Complications and Follow Up", """(`OMS Reference` [p690])

**Complications:** injury to inferior alveolar nerve or adjacent teeth; oroantral communication; hematoma; pathological fracture; acute or chronic infection before surgery; wound dehiscence; loss of tooth vitality; neuropraxia in infected cysts; postoperative infection; recurrence in some cysts; dysplastic, neoplastic or malignant change.

**Follow up:** at least **up to 8 years** for primordial cysts; postoperative tooth vitality; orthodontic help for unerupted or displaced teeth; long term follow up in **Gorlin's syndrome.**"""),
        ],
        [("Intraoral versus Extraoral Approach", ["Feature", "Intraoral", "Extraoral"],
          [["Lesion", "Small or accessible", "Large ramus, angle, body"], ["Anesthesia", "LA, sedation or GA", "GA"],
           ["Special risk", "Nerve, teeth, antrum", "Marginal mandibular nerve, facial vessels"], ["Source", "OMS Reference [p688-p689]", ""]])],
        "the three sided mucoperiosteal flap, bony window, curette with concave face to the lining, and the submandibular incision 1.5 to 2 cm below the border.",
        [
            ("Principle of enucleation?", "Flap covers the cavity; clot organizes into bone. [p687]"),
            ("Indications?", "Primordial cysts and recurrent cysts. [p687]"),
            ("When enucleate and pack?", "Infected large cyst or edges not approximable; dehiscence. [p687-p688]"),
            ("Which surface of the curette faces the lining?", "The concave surface. [p688]"),
            ("Direction of dissection near a nerve?", "Along the nerve, never across. [p688]"),
            ("Irrigant strength?", "Povidone iodine 2%. [p688]"),
            ("Adrenaline concentration extraorally?", "1:300,000. [p688]"),
            ("Level of submandibular incision?", "1.5 to 2 cm below the inferior border. [p688]"),
            ("Nerve to protect?", "Marginal mandibular. [p689]"),
            ("Who advocated Carnoy's solution?", "Stoelinga. [p689]"),
            ("When drain?", "Cysts beyond 4 to 5 cm, for 48 to 72 hours. [p689-p690]"),
            ("IML after reconstruction?", "4 to 6 weeks. [p690]"),
            ("Follow up for primordial cysts?", "At least up to 8 years. [p690]"),
        ],
    ),
]
