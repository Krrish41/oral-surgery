# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 8, Preprosthetic Surgery
Chapter 36: Preprosthetic Surgery (OMS Reference, PDF pages 637-654), part B

Essay topics in this file:
7. Ridge extension: labial and buccal vestibuloplasty
8. Lingual vestibuloplasty (floor of mouth lowering)
9. Ridge augmentation: aims, materials and mandibular procedures
10. Sinus lift, augmentation with orthognathic surgery and posterior segmental osteotomy
11. Distraction osteogenesis and ridge splitting
12. Mental nerve transposition and inferior alveolar nerve repositioning
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prepros_ch36_a import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "prepros_ch36_vestibuloplasty_labial_buccal_techniques",
        "Ridge Extension: Vestibuloplasty of the Labial and Buccal Vestibule (Submucosal, Pocket Inlay, Kazanjian, Godwin, Clark, Obwegeser)",
        "11 min read",
        [
            "Vestibuloplasty deepens the vestibule without adding bone; it needs adequate alveolar bone height and is out of consideration when basal bone has resorbed (OMS Reference, p637).",
            "Secondary epithelization vestibuloplasty: supraperiosteal dissection, flap sutured to periosteum, exposed periosteum heals secondarily, about 50% relapse; graft vestibuloplasty is better (p637).",
            "Submucosal vestibuloplasty (MacIntosh and Obwegeser 1967): vertical midline incision, supraperiosteal tunnel, stent; checked with the mouth mirror test (p637-p638).",
            "Lip switch needs 15 mm or more anterior mandibular bone height and healthy unscarred mucosa; Kazanjian (1924) is the oldest (p639).",
            "Clark's flap is based on the lip and leaves the raw surface on periosteum, not on the lip; success is better than Kazanjian; Obwegeser (1959) adds a skin graft (p640).",
        ],
        "Know where the raw surface is left: Kazanjian leaves it on the lip (scarring), Clark leaves it on the periosteum-covered bone (less pain and scarring), Obwegeser covers that with split skin.",
        (
            ["Define vestibuloplasty. Classify it and describe the labial vestibuloplasty procedures."],
            ["Submucosal vestibuloplasty.", "Kazanjian's technique.", "Clark's technique.", "Maxillary pocket inlay vestibuloplasty.", "Mouth mirror test."],
            ["Define vestibuloplasty.", "How much relapse follows secondary epithelization?", "Bone height needed for lip switch?"],
        ),
        [
            ("Definition and Principles", """(`OMS Reference` [p637])

Deepening of the vestibule is considered when vestibular depth is inadequate (mandibular atrophy, high muscle and soft tissue attachments), to increase retention and stability. **Sufficient alveolar bone height must exist**; in extreme atrophy with basal bone resorption it is out of consideration.

> **Vestibuloplasty:** "Deepening of the vestibule without any addition of the bone is termed as "vestibuloplasty" or "sulcoplasty" or "sulcus deepening procedure". Vestibuloplasty is a procedure to increase the depth by uncovering the existing basal bone of the jaws surgically and by repositioning the overlying mucosa, muscle attachments to a lower position in the mandible/superior position in the maxilla." (`OMS Reference` [p637])

- It can be done in maxilla, mandible or both.
- **Secondary epithelization vestibuloplasty** is the procedure of choice for extensive scarring, epulis etc.: supraperiosteal dissection raises a flap, which is repositioned superiorly (maxilla) or inferiorly (mandible) and sutured to periosteum; the exposed periosteum heals secondarily. About **50% relapse** of depth follows.
- **Tissue/alloplastic graft vestibuloplasty is better:** graft covers the exposed periosteum and holds the repositioned muscles.
- Mandibular techniques are (1) labial side and (2) lingual side."""),
            ("Classification (Table 36.4)", """(`OMS Reference` [p637])

| Maxilla | Mandible |
|---|---|
| Submucosal vestibuloplasty | Submucosal vestibuloplasty |
| Maxillary "pocket inlay" vestibuloplasty (Obwegeser) | |
| Secondary epithelization procedure | Secondary epithelization procedure: lip switch, Kazanjian, Godwin's modification, Clark, Obwegeser's modification, lingual vestibuloplasty |
| | Lingual: A. Trauner; B. Caldwell; C. Obwegeser (combined buccal and lingual) |
| Tissue/alloplastic graft vestibuloplasty | Tissue/alloplastic graft vestibuloplasty |
| Grafts: palatal/buccal mucosa, skin, alloplastic materials (collagen sheet, burn mesh etc.) | |"""),
            ("Submucosal Vestibuloplasty", """(`OMS Reference` [p637-p638]; Figs 36.17A, B)

- For maxillary and mandibular labial and buccal vestibules.
- First described by **MacIntosh and Obwegeser (1967).**
- **Indication:** unstable dentures from shallow vestibule and/or high muscle attachments with **good underlying bone height and contour.**
- **Mouth mirror test:** place a mouth mirror in the vestibule and elevate it against bone to the desired depth; if mobile tissue is present without abnormal shortening of the lip, mucosa is adequate.

**Steps**

1. Vertical midline incision in the labial vestibule.
2. Supraperiosteal tunnel from right premolar to left premolar area (maxilla: separate incisions in the first molar region for further advancement).
3. Excise or reposition the intervening submucosal tissue superiorly.
4. Maintain the depth with preformed dentures or stents: fixed to mandible by **circummandibular** wiring and to maxilla by **peralveolar** wiring.

(Fig. 36.17B shows hydroxyapatite granules inserted into the mandibular pocket to increase alveolar width.)"""),
            ("Maxillary Pocket Inlay Vestibuloplasty (Obwegeser)", """(`OMS Reference` [p638])

Pockets are created surgically in the **maxillary buttress and piriform aperture** region and denture flange extensions into them improve total retention.

1. Preoperatively modify the upper denture with extended labial flanges.
2. Incision just above attached gingiva from one buttress to the other.
3. Supraperiosteal dissection creating two pockets beside the piriform aperture, superiorly to the attachment of **levator anguli oris** (printed as "levator angularis"), and in the midline to the base of the aperture; avoid perforating the nasal cavity.
4. Impression of the pouches with impression compound.
5. Cover denture labial flanges with **split thickness skin graft**; insert.
6. Stabilize with bilateral **circumzygomatic** and **piriform margin wires** for **one week.**

**Advantages:** useful where only mandibular anteriors remain with marked loss of anterior maxillary alveolus from occlusal trauma; larger vestibular area and pocket sphincters grip undercut flanges; in severe atrophy tuberoplasty can be combined; improves deficient nasolabial fold."""),
            ("Lip Switch: Kazanjian and Godwin", """(`OMS Reference` [p638-p639]; Figs 36.18 to 36.20)

**Transpositional flap (lip switch) vestibuloplasty:** soft tissue from the inner lip is shifted to a favorable zone on alveolar bone to increase denture bearing area. Effective in the mandible with **anterior bone height 15 mm or more** (below 15 mm consider implants or grafts). Mucosa must be healthy, without fibrosis, scarring or hyperplasia.

**Kazanjian technique (1924), the oldest**

- Mucosal flap from the inner lower lip deepens the anterior mandibular labial vestibule; **premolar to premolar only.**
- Raw area on the lip heals by secondary intention; **periosteum on bone left intact.**
- Submucosal dissection from inner lip to mucogingival junction near the crest; supraperiosteal dissection inferiorly to remove muscle and connective tissue attachments to the desired depth; flap adapted to the new depth and fixed with sutures or stent.
- **Drawback:** severe lip mucosal scarring may reduce lower lip flexibility (**poor long-term results**).

**Godwin's modification (1947):** mucosal incision on inner lip made **longer than the proposed depth**; flap elevated and pedicled near the crest; periosteum incised near its superior portion and dissected inferiorly to the desired depth; periosteum incised again at that depth; labial periosteal margin sutured to the incised lip mucosa, then the pedicled flap sutured to periosteum at the vestibular depth. Stent may be used; extraoral dressing helps adaptation."""),
            ("Clark's Technique and Obwegeser's Modification (1959)", """(`OMS Reference` [p640]; Figs 36.21A to D)

**Clark's technique**

- Supraperiosteal flap **based on the inner aspect of the lip.**
- Leaves the raw surface **on the bone**, covering the lip surface: less bleeding, pain and scarring.
- Incision slightly labial to the crest; mucosal flap undermined to the **vermilion border** for mobility and overcorrection.
- Supraperiosteal dissection along labial bone to the desired depth.
- Flap edge pushed into the new depth and held by sutures passed through the chin extraorally, tied over a cotton roll or rubber catheter.
- Bone stays covered by periosteum and heals quickly by granulation.
- **Success better than Kazanjian.**

**Obwegeser's modification (1959):** as Clark, but bone with its periosteum is covered with a **split thickness skin graft** (mucosal graft also tried), held by sutures or a preoperatively made stent. Faster healing, less infection, less bone loss and scarring."""),
        ],
        [("Kazanjian versus Clark", ["Feature", "Kazanjian (1924)", "Clark"],
          [["Raw surface left", "Inner aspect of lip", "Periosteum over bone"], ["Flap", "Mucosal flap from lip adapted to new depth", "Flap based on the lip, pushed into new depth"],
           ["Scarring", "Severe lip scarring possible", "Less"], ["Result", "Poor long term", "Better success"], ["Source", "OMS Reference [p639-p640]", ""]])],
        "sagittal sections of Kazanjian and Clark flaps showing incision, flap base, raw surface and retaining suture.",
        [
            ("Define vestibuloplasty.", "Deepening of the vestibule without adding bone, by uncovering basal bone and repositioning mucosa and muscle attachments. [p637]"),
            ("Prerequisite for vestibuloplasty?", "Sufficient alveolar bone height. [p637]"),
            ("Relapse after secondary epithelization?", "About 50%. [p637]"),
            ("Why is graft vestibuloplasty better?", "Grafts cover exposed periosteum and hold the muscles. [p637]"),
            ("Who first described submucosal vestibuloplasty?", "MacIntosh and Obwegeser, 1967. [p637]"),
            ("What is the mouth mirror test?", "Elevating a mirror in the vestibule to the desired depth to check that mucosa is adequate without shortening the lip. [p637]"),
            ("How are stents fixed?", "Circummandibular wiring below, peralveolar wiring above. [p638]"),
            ("Pocket inlay pockets are made where?", "Maxillary buttress and piriform aperture. [p638]"),
            ("How long does the pocket inlay denture stay wired?", "One week. [p638]"),
            ("Bone height for lip switch?", "15 mm or more anteriorly. [p639]"),
            ("Oldest lip switch technique?", "Kazanjian, 1924. [p639]"),
            ("Main drawback of Kazanjian?", "Lip scarring with poor long-term results. [p639]"),
            ("Where is Clark's raw area?", "On the bone covered by periosteum. [p640]"),
            ("Obwegeser's addition to Clark?", "Split thickness skin graft over periosteum (1959). [p640]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "prepros_ch36_lingual_vestibuloplasty_floor_of_mouth_lowering",
        "Lingual Vestibuloplasty (Floor of Mouth Lowering): Trauner, Caldwell and Obwegeser Techniques",
        "6 min read",
        [
            "Problem areas on the lingual mandible: mylohyoid posteriorly and genioglossus anteriorly (OMS Reference, p640).",
            "Used when mylohyoid and genioglossus attachments are close to the ridge; provides denture bearing area and removes dislodging muscles (p640).",
            "Trauner: supraperiosteal dissection, mylohyoid detached and fixed deeper; guard the lingual nerve (p640).",
            "Caldwell: whole lingual mucoperiosteal flap, mylohyoid ridge and genial tubercle reduced, muscles pushed down, held with rubber tubing (p640-p641).",
            "Obwegeser: combined buccal and lingual vestibuloplasty with flaps sutured below the mandible, skin graft and stent with circummandibular wiring (p641).",
        ],
        "The one-line distinction: Trauner is supraperiosteal, Caldwell is subperiosteal with bone reduction, Obwegeser does both buccal and lingual sides with a skin graft.",
        (
            ["Describe the procedures for deepening the lingual sulcus of the mandible."],
            ["Trauner's technique.", "Caldwell's technique.", "Obwegeser's buccal and lingual vestibuloplasty."],
            ["Which muscles are detached?", "Which nerve is at risk?", "How is the flap held down?"],
        ),
        [
            ("Indications and Principle", """(`OMS Reference` [p640])

**Floor of mouth extension or lowering:** lingual soft tissue attachments can interfere with rehabilitation: **mylohyoid** posteriorly and **genioglossus** anteriorly. The technique provides adequate denture bearing area and eliminates muscle attachments that dislodge the prosthesis. Used in the mandible when these attachments are close to the ridge."""),
            ("A. Trauner's Technique", """(`OMS Reference` [p640])

- For deepening the floor of the mouth in the **mylohyoid region.**
- Incision on the lingual side of the ridge bilaterally in the posterior region, or from second molar to second molar.
- **Supraperiosteal** dissection to identify mylohyoid.
- Pass an instrument below the muscle and separate it from bone; **avoid the lingual nerve.**
- Fix the cut edge of mylohyoid at the new lingual depth by sutures passed extraorally over the skin at the inferior border, with placement of a skin graft and preformed denture/stent."""),
            ("B. Caldwell's Technique", """(`OMS Reference` [p640-p641])

- Reflect the **entire lingual mucoperiosteal flap** molar to molar.
- Reduce or remove the **mylohyoid ridge** and reduce the **genial tubercle.**
- Push mylohyoid and superficial genioglossus fibers inferiorly.
- Rubber tubing in the lingual vestibule; flap held at depth by sutures passed through skin at the inferior border of the mandible."""),
            ("C. Obwegeser's Technique (Combined Buccal and Lingual)", """(`OMS Reference` [p641]; Figs 36.22A to E)

- Incision on the alveolar ridge; mucosal flaps raised buccally and lingually.
- Separate mylohyoid attachment and **only superficial fibers of genioglossus** lingually.
- Suture the buccal and lingual flap edges to each other **below the inferior border** of the mandible.
- **Skin graft** over the whole ridge.
- Preformed acrylic stent/denture fixed with **circummandibular wiring.**"""),
        ],
        [("Trauner, Caldwell and Obwegeser", ["Feature", "Trauner", "Caldwell", "Obwegeser"],
          [["Plane", "Supraperiosteal", "Mucoperiosteal (subperiosteal)", "Buccal and lingual mucosal flaps"],
           ["Bone reduction", "None described", "Mylohyoid ridge and genial tubercle", "None described"],
           ["Retention", "Extraoral sutures, skin graft, stent", "Rubber tubing, transcutaneous sutures", "Flaps tied under mandible, skin graft, wired stent"],
           ["Source", "OMS Reference [p640]", "[p640-p641]", "[p641]"]])],
        "a coronal section of the mandible with mylohyoid detached and lowered, sutures passing under the inferior border and tubing in the lingual sulcus.",
        [
            ("Which muscles hinder the lingual flange?", "Mylohyoid posteriorly and genioglossus anteriorly. [p640]"),
            ("When is lingual vestibuloplasty indicated?", "When these attachments are close to the ridge. [p640]"),
            ("Trauner's technique deepens which region?", "Mylohyoid region. [p640]"),
            ("Plane of Trauner's dissection?", "Supraperiosteal. [p640]"),
            ("Extent of Trauner's incision?", "Posterior lingual ridge, or second molar to second molar. [p640]"),
            ("Nerve at risk?", "Lingual nerve. [p640]"),
            ("Flap in Caldwell's technique?", "Entire lingual mucoperiosteal flap molar to molar. [p640]"),
            ("Bone removed in Caldwell?", "Mylohyoid ridge and genial tubercle. [p640]"),
            ("What holds the Caldwell flap?", "Rubber tubing and sutures through skin at the lower border. [p641]"),
            ("What is Obwegeser's technique?", "Combined buccal and lingual vestibuloplasty. [p641]"),
            ("Which genioglossus fibers are cut?", "Only the superficial fibers. [p641]"),
            ("How is the Obwegeser stent fixed?", "Circummandibular wiring. [p641]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "prepros_ch36_ridge_augmentation_mandibular_and_maxillary",
        "Ridge Augmentation: Aims, Materials, Superior and Inferior Border, Interpositional, Onlay, Visor and Pedicled Osteotomy",
        "12 min read",
        [
            "Augmentation is needed when the alveolar bone has disappeared; vestibuloplasty is not possible until supportive bone is replaced (OMS Reference, p641).",
            "Superior border grafting (Davis 1970): ridge height under 10 mm; two 15-16 cm ribs from 5th to 9th rib, one kerfed (p641-p642).",
            "Inferior border grafting: ridge under 5-8 mm with risk of fracture; Marx and Saunders 1986, Quinn 1991; 11-17 mm gain with 5% resorption (p642-p643).",
            "Visor osteotomy (Harle 1975) splits the mandible buccolingually and raises the lingual segment; modified visor (Peterson and Slade 1977) adds an anterior horizontal osteotomy (p644).",
            "Autogenous iliac or rib grafts resorb 28% at 6 months, 45% at 1 year, 78% at 2 years, 89% at 3-5 years, keeping width (p648).",
        ],
        "Height less than 10 mm points to superior border grafting; less than 5-8 mm with fracture risk points to inferior border grafting; adequate height but thin ridge points to onlay grafting.",
        (
            ["Classify ridge augmentation procedures. Describe the methods of mandibular ridge augmentation."],
            ["Visor osteotomy.", "Inferior border grafting.", "Sandwich (interpositional) grafting.", "Onlay grafting with hydroxyapatite.", "Materials used for ridge augmentation."],
            ["Who described superior border rib grafting?", "What is kerfing?", "Resorption of autografts at 1 year?"],
        ),
        [
            ("Indications, Aims, Limitations and Materials", """(`OMS Reference` [p641])

Indicated when resorption is so extreme that alveolar bone has disappeared: maxilla nearly flat with the piriform aperture just beneath the gingiva; mandible with resorbed basal bone, mental nerve almost at the crest and a very thin ridge liable to fracture. Two options: (1) augment the alveolar bone; (2) place implants.

**Aims:** restore near optimum ridge height, width, form, vestibular depth and denture bearing area; protect the neurovascular bundle; establish proper interarch relationship; improve retention, stability and comfort.

**Limitations:** physical condition; metabolism (healing capacity); nutritional deficiencies; availability of soft tissue cover; compliance for major surgery.

**Materials:** autogenous bone (iliac crest, rib); allogenic bone (freeze dried cadaver bone); alloplastic (hydroxyapatite); metal mesh with autogenous corticocancellous bone; metal mesh with hydroxyapatite."""),
            ("Classification (Table 36.5)", """(`OMS Reference` [p642])

**A. Mandibular ridge augmentation**

1. Superior border augmentation: bone grafts (iliac crest); cartilage grafts (rib); alloplastic grafts (hydroxyapatite).
2. Inferior border augmentation: bone grafts (autogenous or allogenic freeze dried cadaveric mandible); cartilage grafts.
3. Interpositional or sandwich grafts: bone, cartilage, hydroxyapatite blocks.
4. Visor osteotomy (vertical osteotomy).
5. Onlay grafting: autogenous, alloplastic, allogenic.
6. Pedicled augmentation, horizontal osteotomy (recent).
7. Ridge split for implant placement (recent).

**B. Maxillary augmentation:** onlay bone grafting (autogenous/allogenic); onlay grafting of alloplast; interpositional or sandwich grafts (sinus lift; ridge split).

**C. With orthognathic surgery:** mandibular osteotomy; maxillary osteotomy (Le Fort I and posterior segmental); combination.

**D. Distraction osteogenesis:** vertical or anteroposterior vector (recent)."""),
            ("Superior Border Grafting (Davis 1970)", """(`OMS Reference` [p641-p642]; Figs 36.23A, B)

- For ridge height **less than 10 mm.**
- Two **15 to 16 cm autogenous rib grafts from the 5th to 9th rib.**
- One rib is scored vertically on the inner cortex (**kerfing**), contoured to the mandibular ridge and fixed to the superior border by **transosseous or circummandibular wiring.**
- The other rib is made into corticocancellous particles and moulded around it; flap closed. Iliac crest may also be used.

**Disadvantages:** donor site morbidity; second surgical site; continued resorption of the graft; soft tissue dehiscence or limitation. Precarved horseshoe hydroxyapatite blocks can be used."""),
            ("Inferior Border Grafting", """(`OMS Reference` [p642-p643]; Fig. 36.24)

- Indicated when the ridge is **less than 5 to 8 mm** high with risk of pathological fracture.
- First described by **Marx and Saunders (1986)** for reconstruction after resection; modified by **Quinn (1991)** for augmenting atrophic ridges before implants.

**Technique:** supraclavicular incision as in bilateral neck dissection, mastoid to mastoid; subplatysmal dissection to the inferior border; periosteum incised angle to angle. A **freeze dried allogenic cadaver mandible** is hollowed and multiply perforated (for revascularization), used as a tray, filled with **autogenous iliac cancellous graft** and fixed to the inferior border with 2-0 vicryl and circummandibular fixation; tension free closure. Implants after about **4 to 6 months.**

**Advantages:** no intraoral surgery so old dentures serve as transitional dentures; **11 to 17 mm** augmentation with only **5%** resorption over several years; height for implants; adequate tissue cover by the extraoral flap; lower third facial height increases with better esthetics."""),
            ("Interpositional (Sandwich) Grafting", """(`OMS Reference` [p643]; Fig. 36.25)

Advocated by **Danielson and Nemarich:** a horizontal osteotomy splits the residual maxilla or mandible and graft is placed in the gap. In the mandible mainly for the **anterior region between the mental foramina**; autogenous, allogenic or hydroxyapatite grafts. Prosthesis delayed **3 to 5 months**; secondary vestibuloplasty may be needed; posteriorly there must be reasonable bone above the canal.

**Advantages:** less resorption than onlay; more predictable long term; less paresthesia than visor osteotomy; combines with osseointegrated implants (through the superior segment and graft into the remaining inferior segment; success up to **98%** with low resorption)."""),
            ("Onlay Grafting", """(`OMS Reference` [p643-p644]; Figs 36.26, 36.27)

For **adequate height but inadequate width** (autogenous, allograft or alloplast).

- Oldest synthetic technique: **hydroxyapatite by Obwegeser via submucosal vestibuloplasty:** through a midline tunnel, a putty of HA crystals with saline/blood is syringed in. **HA** is the prototype nonresorbable ceramic bone substitute, a calcium phosphate nearly identical to enamel and cortical bone; simple office procedure, no donor morbidity, biocompatible. Solid or porous blocks serve as onlay or interpositional grafts; HA powder with autogenous particles and **titanium mesh** for bigger defects.
- Implants can be combined. **Symphysis block:** 6 mm horizontal and vertical without harming anterior roots; **ramus buccal shelf:** 2 to 4.5 mm cortical bone.
- **Split thickness rib or iliac crest:** rib is uniform and placed in one piece; iliac crest in blocks or pieces.
- **Advantages:** improves maxillary height and width; anterior and posterior use.
- **Technique:** high vestibular incision for watertight closure and undermining; reflect the flap; **small round bur perforations** in the external cortex for bleeding, clot and neovascularization; mould graft; **barrier membrane**; score the periosteum for mobilization."""),
            ("Visor, Modified Visor and Horizontal Pedicled Osteotomy", """(`OMS Reference` [p644-p646]; Figs 36.28, 36.29)

**Visor (vertical) osteotomy (Harle 1975):** to raise mandibular ridge height. The mandible is split buccolingually, the **lingual section moved superiorly** and wired; cancellous graft on the outer cortex over the superior labial junction improves contour.

**Modified visor (Peterson and Slade 1977):** vertical buccolingual osteotomy in the **posterior** regions and horizontal osteotomy **anteriorly.** Posterior lingual segments and the anterior fragment are pushed up and wired together; corticocancellous chips with HA granules fill the anterior gap and are moulded buccally behind.

- **Advantages:** less fracture risk; better repositioning; correction of mild to moderate A-P discrepancy; more augmentation, more stably; **80% of height maintained at 3 to 5 years.**
- **Disadvantages:** paresthesia and dysesthesia; hospitalization; donor morbidity; no dentures for 3 to 5 months.

**Pedicled augmentation, horizontal pedicled osteotomy:** recent; Schettler and Holtermann (1977, printed "Holteman") reported resorption of 0 to 2 mm. After 6 to 18 months (as printed) a horizontal osteotomy pedicled on lingual tissues/muscles keeps blood supply, with sandwich grafting between segments. Healing is primary and does not depend on replacement of nonvital bone; genioglossus and suprahyoid attachments help."""),
            ("Problems with Augmentation", """(`OMS Reference` [p648])

Inadequate soft tissue cover; rejection of autografts (failure of union); mucosal dehiscence; graft migration; graft resorption. No material is ideal. Autogenous iliac or rib grafts: **28% resorption at 6 months, 45% at 1 year, 78% at 2 years, 89% at 3 to 5 years**; width is maintained although height is lost."""),
        ],
        [("Mandibular Augmentation Choices", ["Procedure", "Indication or feature", "Key number"],
          [["Superior border (Davis)", "Height under 10 mm", "Ribs 5th-9th, 15-16 cm"], ["Inferior border", "Height under 5-8 mm, fracture risk", "11-17 mm gain, 5% resorption"],
           ["Sandwich", "Anterior mandible", "Prosthesis after 3-5 months"], ["Onlay", "Good height, poor width", "Symphysis block 6 mm"],
           ["Modified visor", "Combined vertical and horizontal cuts", "80% height at 3-5 years"], ["Source", "OMS Reference [p641-p646]", ""]])],
        "cross-sections of superior border, inferior border, sandwich, onlay and visor augmentation side by side.",
        [
            ("When is augmentation needed instead of vestibuloplasty?", "When alveolar bone has disappeared and support must be replaced first. [p641]"),
            ("Name augmentation materials.", "Autogenous iliac and rib, freeze dried allograft, hydroxyapatite, metal mesh with bone or HA. [p641]"),
            ("Ridge height for superior border grafting?", "Less than 10 mm (Davis 1970). [p641]"),
            ("Which ribs are used?", "5th to 9th, two pieces of 15 to 16 cm. [p641]"),
            ("What is kerfing?", "Vertical scoring of the inner rib cortex so it can be bent to the arch. [p641]"),
            ("Indication for inferior border grafting?", "Ridge less than 5 to 8 mm at risk of pathological fracture. [p642]"),
            ("Who first described inferior border grafting?", "Marx and Saunders, 1986; modified by Quinn 1991. [p642]"),
            ("Resorption with inferior border grafting?", "About 5% with 11 to 17 mm gain. [p643]"),
            ("Who advocated sandwich grafting?", "Danielson and Nemarich. [p643]"),
            ("What is hydroxyapatite?", "A nonresorbable ceramic calcium phosphate like enamel and cortical bone. [p643]"),
            ("Who described the visor osteotomy?", "Harle, 1975. [p644]"),
            ("What is the modified visor osteotomy?", "Posterior vertical and anterior horizontal osteotomy (Peterson and Slade 1977). [p644]"),
            ("Autograft resorption at 3 to 5 years?", "89%. [p648]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "prepros_ch36_sinus_lift_orthognathic_augmentation_pmso",
        "Sinus Lift, Augmentation with Orthognathic Surgery and Posterior Maxillary Segmental Osteotomy",
        "7 min read",
        [
            "Sinus lift raises the sinus lining and places bone graft between lining and floor to support implants in the pneumatized atrophic posterior maxilla (OMS Reference, p646).",
            "Trap door window lateral and posterior to the canine fossa; inferior cut 15-20 mm long, 3 mm above the sinus floor; anterior cut parallel to lateral nasal wall; posterior cut at the buttress (p646-p647).",
            "For two-stage implant placement wait 6-9 months (p647).",
            "Total Le Fort I osteotomy with interpositional grafts augments the atrophic maxilla (p648).",
            "Posterior maxillary segmental osteotomy regains interocclusal clearance; cuts 5 mm above root apices (Bell and Levy) (p648-p649).",
        ],
        "The membrane that is lifted is the schneiderian membrane; the superior cut of the trap door is deliberately left incomplete (bur holes) so that the window can hinge upward.",
        (
            ["Describe the sinus lift procedure."],
            ["Sinus grafting.", "Posterior maxillary segmental osteotomy.", "Problems with augmentation procedures."],
            ["Who first did sinus grafts?", "What is the schneiderian membrane?", "How far above apices is the PMSO cut?"],
        ),
        [
            ("Sinus Lift: Indication and Materials", """(`OMS Reference` [p646]; Figs 36.30)

Mainly to assist placement of osseointegrated implants in the posterior maxilla, where sinus pneumatization and ridge atrophy bring the sinus floor almost to the crest. The lining at the floor is lifted and graft placed between the lining and the alveolar crest/sinus floor.

- **First performed by** Tatum (1986; printed as "Totum").
- **Materials:** autogenous and allogenic bone, tricalcium phosphate, hydroxyapatite, calcium phosphate, ceramics, calcium deficient carbonate apatites from bovine bone."""),
            ("Sinus Lift: Technique", """(`OMS Reference` [p646-p647])

1. Incision on the maxillary crest or slightly palatal with vertical releases from canine to tuberosity.
2. Reflect the mucoperiosteal flap to expose the anterolateral wall.
3. **Trap door** bony window just lateral and posterior to the **canine fossa:** inferior horizontal cut **15 to 20 mm** long, **3 mm above the sinus floor**; anterior vertical cut perpendicular to it and parallel to the lateral nasal wall; posterior vertical cut at the **maxillary buttress**; vertical cuts joined superiorly by small bur holes **without completing** the superior cut.
4. Lift the window superiorly to expose the **schneiderian membrane** and gently raise it from floor and walls.
5. Fill the space with graft.
6. One stage: corticocancellous iliac crest block with the implant. Otherwise wait **6 to 9 months** before implant placement."""),
            ("Augmentation in Combination with Orthognathic Surgery", """(`OMS Reference` [p648]; Figs 36.31A to C)

Many osteotomies reconstruct the edentulous atrophied jaws: **anterior maxillary osteotomy**; **total Le Fort I** with interpositional grafts (implants may be fixed immediately); total maxillary osteotomy with palatal vault osteotomy to deepen the vault."""),
            ("Posterior Maxillary Segmental Osteotomy (PMSO)", """(`OMS Reference` [p648-p649]; Figs 36.32A to D)

An unreplaced lost tooth allows **supraeruption** of the opposing tooth and loss of interocclusal clearance. Options: extraction (conventional); intentional root canal treatment and crown shortening; orthodontic intrusion with implants; **PMSO.** PMSO is versatile, especially for bilateral distal extension RPD construction.

**Bell and Levy:** the vertical osteotomy cut should be **5 mm above the apices** of the posterior teeth, safe for neurovascular regeneration of the pulps.

**Procedure**

1. Vestibular incision first premolar to second molar; full thickness flap.
2. Cuts 5 mm above apices and interdentally with fine burs, sparing roots.
3. Palatal cuts completed transantrally with osteotomes (printed "osteotomies").
4. Anterior cut interdental; posterior cut limited to the third molar socket.
5. Downfracture, remove bone superiorly and reposition as planned.
6. Fix with **miniplates and screws**; evaluate clinically and radiographically at **6 months.**"""),
        ],
        [("Ways to Regain Interocclusal Clearance", ["Option", "Comment"],
          [["Extraction of supraerupted teeth", "Commonest conventional method"], ["Intentional RCT and crown reduction", "Keeps tooth"],
           ["Orthodontic intrusion with implants", "Slower, nonsurgical"], ["PMSO", "Repositions the dentoalveolar segment"], ["Source", "OMS Reference [p648]"]])],
        "the lateral sinus wall with the trap door window, raised membrane and graft, showing the 3 mm inferior margin.",
        [
            ("Purpose of sinus lift?", "To gain bone for implants in the atrophic pneumatized posterior maxilla. [p646]"),
            ("Who performed the first sinus graft?", "Tatum in 1986 (printed Totum). [p646]"),
            ("Name sinus graft materials.", "Autogenous, allogenic, tricalcium phosphate, hydroxyapatite, ceramics, bovine apatite. [p646]"),
            ("Where is the window?", "Lateral and posterior to the canine fossa. [p646]"),
            ("Length and level of the inferior cut?", "15 to 20 mm, 3 mm above the sinus floor. [p646]"),
            ("Which membrane is elevated?", "Schneiderian membrane. [p647]"),
            ("Wait before implants in two stage lift?", "6 to 9 months. [p647]"),
            ("Which osteotomy augments the maxilla with grafts?", "Total Le Fort I. [p648]"),
            ("What causes loss of interocclusal clearance?", "Supraeruption of the unopposed tooth. [p648]"),
            ("Bell and Levy's rule?", "Cut 5 mm above the apices. [p648]"),
            ("Extent of PMSO incision?", "First premolar to second molar. [p648]"),
            ("Fixation of the segment?", "Miniplates and screws. [p649]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "prepros_ch36_distraction_osteogenesis_and_ridge_split",
        "Distraction Osteogenesis for Preprosthetic Purpose and Piezosurgical Ridge Splitting",
        "8 min read",
        [
            "Distraction osteogenesis forms new bone and soft tissue by slow controlled distraction of segments with preserved periosteal and medullary blood supply (OMS Reference, p649).",
            "Block et al. and Chin and Toth (1996) first used it for ridge augmentation before implants; success 90.4% (p649).",
            "Vertical DO: latency 5-7 days, rate 1 mm/day, consolidation 3-4 months (p650).",
            "Contraindications: severe osteoporosis, no space for the device, extreme age (p649).",
            "Ridge split: piezoelectric sagittal osteotomy at the crest, gradual expansion using bone elasticity, implant in the same stage with bovine hydroxyapatite in the gap (p651-p652).",
        ],
        "In vertical distraction keep the crestal and lingual soft tissue attached to the transport segment: that pedicle is its only blood supply.",
        (
            ["Define distraction osteogenesis. Describe its use in ridge augmentation."],
            ["Vertical distraction of the alveolar ridge.", "Ridge split technique."],
            ["Latency, rate and consolidation of DO?", "Contraindications of DO?", "Advantages of piezosurgical ridge expansion?"],
        ),
        [
            ("Definition, History, Types, Indications and Contraindications", """(`OMS Reference` [p649])

Distraction osteogenesis uses the body's own reparative mechanisms for hard and soft tissue reconstruction; an alternative to bone grafting in selected patients, planned accurately on 3D models.

> **Distraction osteogenesis:** "Distraction osteogenesis is a biological process of new bone formation along with its soft tissue, in which slow and controlled distraction of bony segments with preservation of periosteal and medullary blood supply, results in elongation of bone." (`OMS Reference` [p649])

Tension stimulates new bone (with simultaneous soft tissue expansion) **parallel to the vector of distraction**; miniaturized devices allow small segment DO. **Block et al. and Chin and Toth (1996)** first used it for ridge augmentation before implants; **success 90.4%.**

**Types:** (1) **vertical:** vertical alveolar dimension before prosthetics; (2) **horizontal:** correct interarch relationship of atrophic ridges.

**Indications:** atrophic alveolus from periodontal disease, trauma, congenital deformity, marginal resection of a jaw tumor, extraction and traumatic avulsion.

**Contraindications:** severe osteoporosis; insufficient space for the device; extremely advanced age."""),
            ("Vertical Alveolar Distraction: Procedure", """(`OMS Reference` [p649-p650]; Figs 36.33 to 36.36)

1. LA or GA; horizontal vestibular incision at the level of the planned osteotomy.
2. Keep **crestal and lingual soft tissue intact** for viability of the segment.
3. Microsagittal saw: two vertical cuts parallel to adjacent roots, joined by a horizontal cut; transport segment as large as possible without compromising remaining bone.
4. Mobilize with an osteotome and place the distractor.
5. Activate daily to the planned height.

| Phase | Value |
|---|---|
| Latency | **5 to 7 days** |
| Rate | **1 mm/day** |
| Consolidation | **3 to 4 months** |"""),
            ("Horizontal Distraction", """(`OMS Reference` [p650-p651]; Figs 36.37)

With a **Class III** residual ridge relationship, horizontal distraction after Le Fort I osteotomy of the edentulous maxilla can be used. The book reports the first such case in the world in 2006: a 45-year-old woman with a Class III arch relationship, Le Fort I osteotomy and intraoral distractors on both sides, dentures fixed with peralveolar and circummandibular wiring, distraction after a **latency period of 5 days**, **10 mm** of horizontal advancement, and a stable result after 3 years `[p651]`."""),
            ("Piezosurgical Ridge Expansion (Ridge Split) with Immediate Implant", """(`OMS Reference` [p651-p652]; Figs 36.38)

Long-standing edentulism leaves a thin ridge. Alternatives: guided bone regeneration with or without particulate bone and barriers, symphysis/ramus onlay grafts, interpositional osteoplasty. Ridge expansion increases available bone volume and leaves an ideal regenerative space.

**Advantages of piezoelectric expansion:** precise, tactile controlled osteotomy; single stage implants where previously impossible; valid vascular supply and rich osteoinductive cellularity from diversion of the medulla; no second donor site and no micromovement of implants in particulate graft.

**Procedure**

1. Raise a mucoperiosteal flap.
2. Sagittal osteotomy at the ridge centre with a piezoelectric saw tip.
3. Sequential expansion with thicker and longer piezo scalpels until a mobile vestibular flap is obtained, using elasticity of the plates without fracture.
4. Implant drilling as usual; primary stability from residual host bone and intact expanded cortices.
5. Pack the space between plates and implants with **bovine hydroxyapatite** graft.
6. Tension free closure."""),
        ],
        [("Distraction Osteogenesis versus Ridge Split", ["Feature", "Distraction", "Ridge split"],
          [["Gain", "Height or interarch correction", "Width"], ["Timing of implant", "After consolidation", "Same stage"],
           ["Principle", "Tension on a transport segment", "Elastic expansion of cortices"], ["Source", "OMS Reference [p649-p650]", "[p651-p652]"]])],
        "the transport segment with two vertical and one horizontal cut and distractor, with a timeline of latency, distraction and consolidation.",
        [
            ("Define distraction osteogenesis.", "New bone and soft tissue formation by slow controlled distraction of segments preserving periosteal and medullary blood supply. [p649]"),
            ("Who first used DO for ridge augmentation?", "Block et al. and Chin and Toth, 1996. [p649]"),
            ("Success rate quoted?", "90.4%. [p649]"),
            ("Types of alveolar DO?", "Vertical and horizontal. [p649]"),
            ("Contraindications?", "Severe osteoporosis, lack of space for the device, extreme age. [p649]"),
            ("Latency period?", "5 to 7 days. [p650]"),
            ("Distraction rate?", "1 mm per day. [p650]"),
            ("Consolidation period?", "3 to 4 months. [p650]"),
            ("Which soft tissue must stay attached?", "Crestal and lingual. [p649]"),
            ("Orientation of vertical cuts?", "Parallel to roots of adjacent teeth. [p649]"),
            ("Instrument for ridge split?", "Piezoelectric saw and scalpels. [p652]"),
            ("Gap filler in ridge split?", "Bovine hydroxyapatite synthetic graft. [p652]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "prepros_ch36_mental_nerve_and_inferior_alveolar_nerve_repositioning",
        "Mental Nerve Transposition and Repositioning of the Inferior Alveolar Nerve",
        "6 min read",
        [
            "Mental foramen normally lies 1.5 cm below the alveolar crest and 3 cm from the midline; in atrophy it reaches the crest and denture loading causes shooting pain (OMS Reference, p652).",
            "Mental nerve transposition repositions the nerve 8-10 mm inferiorly and distally, secured with gelfoam (p652-p653).",
            "IAN repositioning by lateralization or fenestration allows longer implants with bicortical fixation; first case Jensen and Nock 1987 (p653).",
            "Lateralization sections the incisive branch about 5 mm from the mental foramen (p653).",
            "Rosenquist, 114 patients: 95% osseointegration at 6 months, 80% neurosensory change, 84% normal at 18 months (p654).",
        ],
        "Counsel every patient on neurosensory change before moving the nerve: most recover, but it is common (80%) and can rarely be permanent.",
        (
            ["Describe the nerve repositioning procedures used in preprosthetic surgery."],
            ["Mental nerve transposition.", "Lateralization of the inferior alveolar nerve."],
            ["Normal position of the mental foramen?", "Two methods of IAN repositioning?"],
        ),
        [
            ("Mental Nerve Transposition", """(`OMS Reference` [p652-p653])

Useful for **hyperesthesia from denture pressure** on a resorbed ridge. Normally the mental foramen is **1.5 cm from the alveolar crest and 3 cm from the midline** of the mandibular body; with extreme atrophy it lies at or near the crest and masticatory loading causes sharp shooting pain.

1. Ascertain the foramen level on radiographs.
2. Crestal incision with buccal releasing incisions in the premolar region; reflect inferiorly to find the nerve.
3. Dissect below the foramen to the inferior border; free the nerve gently and hold it up with a hook; mobilize terminal branches upward for access.
4. Cut a groove/window in the **buccal cortex only**, below the foramen.
5. Reposition the nerve **8 to 10 mm inferiorly and 8 to 10 mm distally**; secure with **gelfoam** and suture."""),
            ("Repositioning of the Inferior Alveolar Nerve", """(`OMS Reference` [p653]; Figs 36.39A, B)

With severe posterior mandibular atrophy, only a few millimetres may lie between crest and canal; simultaneous nerve lateralization with implants is the optimum treatment. **First case: Jensen and Nock, 1987**, sensory function normal at **5 weeks.**

**Advantages:** longer implants in the same sitting; better primary stability by bicortical fixation; only a simple OPG needed; neurovascular bundle better protected during placement; no bone graft.

Incision in the vestibule below the crest with a releasing incision anterior to the mental foramen; mucoperiosteal flap.

- **Lateralization:** osteotomy around the nerve continued as a posterior window until the nerve is freed from its bony course; **incisive branch sectioned about 5 mm from the mental foramen**; nerve lateralized and protected with a periosteal elevator; implants placed under direct vision into basal bone; cortical window replaced; closure.
- **Fenestration:** cortical window **posterior to the mental foramen**; nerve drawn outwards gently with a **vessel loop** while implants are placed; **resorbable membrane** between implants and nerve."""),
            ("Results", """(`OMS Reference` [p654])

Rosenquist et al., 114 lateralization patients: **95%** osseointegration within 6 months; **80%** had neurosensory changes; after 18 months **84%** normalized, **4%** had well tolerated hypoesthesia, **one** patient had permanent anesthesia."""),
        ],
        [("Lateralization versus Fenestration", ["Feature", "Lateralization", "Fenestration"],
          [["Window", "Around nerve, includes mental foramen region, continued posteriorly", "Posterior to mental foramen"],
           ["Incisive branch", "Sectioned", "Left in place"], ["Nerve protection", "Periosteal elevator", "Vessel loop and resorbable membrane"], ["Source", "OMS Reference [p653]", ""]])],
        "the buccal cortex with mental foramen, the window below it and the nerve repositioned inferiorly and distally.",
        [
            ("Normal distance of mental foramen from crest and midline?", "1.5 cm and 3 cm. [p652]"),
            ("Indication for mental nerve transposition?", "Pain or hyperesthesia from denture pressure on a resorbed ridge. [p652]"),
            ("How far is the nerve repositioned?", "8 to 10 mm inferiorly and 8 to 10 mm distally. [p653]"),
            ("What secures the nerve?", "Gelfoam. [p653]"),
            ("Which cortex is windowed?", "Buccal only. [p652-p653]"),
            ("Two methods of IAN repositioning?", "Lateralization and fenestration. [p653]"),
            ("Who reported the first case?", "Jensen and Nock, 1987. [p653]"),
            ("Advantages of lateralization?", "Longer implants, bicortical stability, no bone graft, protection of nerve. [p653]"),
            ("Which branch is sectioned?", "Incisive branch about 5 mm from the mental foramen. [p653]"),
            ("Membrane in fenestration?", "Resorbable membrane between implants and nerve. [p653]"),
            ("Neurosensory change in Rosenquist's series?", "80%, with 84% normal at 18 months. [p654]"),
            ("Osseointegration in that series?", "95% within 6 months. [p654]"),
        ],
    ),
]
