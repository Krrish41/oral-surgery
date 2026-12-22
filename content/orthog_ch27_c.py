# -*- coding: utf-8 -*-
"""Chapter 27, part C: maxillary osteotomy procedures (OMS Reference, PDF pages 467-481)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.orthog_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "orthog_ch27_segmental",
        "Segmental Maxillary Surgery: Single Tooth, Interdental and Posterior Osteotomies",
        "13 min read",
        [
            "Single tooth osteotomy corrects malposition, ankylosis or closes a diastema (OMS Reference, p467).",
            "Sufficient space between roots is the basic criterion (p467).",
            "Posterior maxillary osteotomy: Schuchardt, originally two stage, now single stage (p472).",
            "Horizontal cut at least 5 mm above posterior apices; segment pedicled on palatal mucosa (p473-p474).",
        ],
        "Keep a finger on the palate whenever the bur or osteotome is working towards it.",
        (
            ["Describe the segmental maxillary osteotomy procedures."],
            ["Single tooth dento-osseous osteotomy.", "Posterior maxillary osteotomy."],
            ["Who advocated interdental osteotomy first?", "How are attached tissues handled in single tooth osteotomy?", "Uses of posterior maxillary osteotomy?"],
        ),
        [
            ("Concept", """(`OMS Reference` [p467])

Segmental surgery is used where only a **portion** of the maxillary arch needs repositioning for function and esthetics.

- Single tooth osteotomy: tooth malposition, dental ankylosis, closure of a diastema.
- Interdental osteotomy was first advocated by **Kole** to close diastema before surgical orthodontics; now diastemas are closed presurgically and residual space is left **behind the canines** for the segmental cut."""),
            ("Single Tooth Dento-osseous Osteotomy", """(`OMS Reference` [p467, p469])

**Criteria:** enough space between adjacent roots for a fine cut without injury; enough arch space to reposition the segment without interference.

**Incision:** (a) horizontal vestibular or (b) multiple vertical incisions.

1. Horizontal vestibular incision one tooth distal to those moved; reflect to expose the anterior nasal spine and piriform apertures.
2. Protect nasal mucosa with an elevator at the nasal floor and aperture.
3. Reflect oral mucoperiosteum only to attached gingiva (blood supply).
4. Vertical interdental cuts with a fine fissure bur through the labial cortex from the nasal floor to the level of attached gingiva (**4 mm above the alveolar crest**); finger on the palate, complete through the palatal cortex.
5. Remove interdental bone where a diastema is to be closed.
6. Section the alveolar crest with a fine osteotome. Cuts usually reach the nasal floor; with enough bone above the apex, make a separate horizontal cut and leave the floor intact.
7. Mobilize, seat the splint and suture.

With multiple large (**4 to 6 mm**) diastemas use multiple vertical soft tissue incisions: the labial pedicle moves freely and stays attached to each segment."""),
            ("Posterior Maxillary Osteotomy: Uses", """(`OMS Reference` [p472-p473])

Described by **Schuchardt (1959)** as a two stage operation; now single stage, unilateral or bilateral.

- Correct cross bite.
- Superiorly reposition a supraerupted posterior segment.
- Close posterior open bite by moving it inferiorly."""),
            ("Posterior Maxillary Osteotomy: Technique", """(`OMS Reference` [p473-p474])

1. Horizontal buccal vestibular incision from canine to first molar; tunnel to expose the lateral wall and the region behind the pterygoid plates.
2. Mark the horizontal cut at least **5 mm above** the posterior apices.
3. Vertical cut interdentally or through the planned extraction site.
4. Beyond the second molar taper the horizontal cut down towards the pterygomaxillary fissure behind the tuberosity.
5. Complete cuts through the palatal cortex with a finger on the palate.
6. Separate the pterygomaxillary junction with a small curved osteotome; downfracture, pedicled on palatal mucosa.
7. Remove palatal bone under vision; fit and wire the splint; wires or plates."""),
        ],
        [("Single tooth versus posterior segment", ["Feature", "Single tooth", "Posterior maxillary"],
          [["Use", "Malposition, ankylosis, diastema", "Cross bite, supraeruption, open bite"], ["Horizontal cut", "Optional above apex", "At least 5 mm above apices"]])],
        "a maxillary side view with a posterior segment outlined: horizontal cut above the apices, vertical cut and pterygomaxillary separation.",
        [
            ("When is segmental surgery used?", "Only part of the arch needs moving"),
            ("Name three uses of single tooth osteotomy.", "Malposition, ankylosis, diastema closure"),
            ("Who first advocated interdental osteotomy?", "Kole"),
            ("Where is residual space now left?", "Behind the canines"),
            ("Basic criterion for single tooth cuts?", "Enough space between roots"),
            ("Lower limit of the labial cut?", "4 mm above the alveolar crest, at attached gingiva"),
            ("Who described posterior maxillary osteotomy?", "Schuchardt"),
            ("Was it one stage originally?", "No, two stage"),
            ("Horizontal cut level?", "At least 5 mm above posterior apices"),
            ("Behind which tooth is the cut tapered down?", "Second molar"),
            ("Pedicle of the downfractured segment?", "Palatal mucosa"),
            ("Instrument for pterygomaxillary junction?", "Small curved osteotome"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "orthog_ch27_anterior_maxillary",
        "Anterior Maxillary Osteotomy",
        "16 min read",
        [
            "Most popular technique for anterior maxillary dentoalveolar protrusion (OMS Reference, p469).",
            "Cohn Stock 1921; Wassmund 1935; Wunderer 1962 (p469).",
            "Upper first premolars are usually extracted (p470).",
            "Horizontal cut 5 mm above the canine apex (p471).",
            "Splint stays 3-4 weeks; the midline incision is sutured vertically to lengthen the lip (p472).",
        ],
        "Complete the midline split before the segment is finally mobilized.",
        (
            ["Describe the anterior maxillary osteotomy: indications, variants, technique and advantages."],
            ["Wassmund and Wunderer techniques.", "Anterior maxillary osteotomy for bimaxillary protrusion."],
            ["Who did the first anterior maxillary set back?", "Which teeth are usually removed?", "How long is the splint kept?"],
        ),
        [
            ("Indications and Variants", """(`OMS Reference` [p469-p470])

The most popular technique for **dentoalveolar protrusion** of the anterior maxilla, with or without a midline split. The segment can move superiorly, inferiorly and posteriorly; combined with mandibular subapical osteotomy for **bimaxillary protrusion**.

| Year | Author | Contribution |
|---|---|---|
| 1921 | Cohn Stock | First anterior maxillary set back |
| 1935 | Wassmund | Tunnelling of palatal mucosa; vertical incisions between canine and premolar to the nasal floor; midline incision for septum; small midpalatal incision if needed |
| 1962 | Wunderer | Transverse palatal incision anterior to the planned cut; segment pedicled on the **labial** mucosa |
| 1959, 1963, 1972 | Kole, Heiss, Steinhauser | Midline splitting of the maxilla |
| 1980 | Epker | Horizontal vestibular incision premolar to premolar |"""),
            ("Planning and Incisions", """(`OMS Reference` [p470-p471])

- Usually **upper first premolars** are extracted; in extreme bimaxillary protrusion first and second premolars.
- If diastemas were closed presurgically leaving space behind the canines, that space is used; carious, unsalvageable first molar space can take the vertical cuts.
- Two buccal vestibular incisions preserving maximum pedicle; **one small horizontal midline incision** over the anterior nasal spine (sutured vertically later to lengthen the upper lip); two horizontal vestibular incisions from **canine to first molar**."""),
            ("Technique", """(`OMS Reference` [p471])

1. Elevate mucoperiosteum to expose the anterior maxillary wall and piriform aperture; tunnel from side to side for mobility.
2. Separate nasal mucoperiosteum from the floor and rims without tearing it.
3. Tunnel at the extraction site to the crest for a small L retractor.
4. **Vertical cuts** through labial and palatal cortices at the extraction sites to the level of canine apices.
5. Elevator along the lateral nasal wall; **horizontal cut** from the deepest part of the piriform aperture, **5 mm above the canine apex**, to the top of the vertical cut. Finger on the palate to prevent laceration.
6. Do any **midline split** before final mobilization.
7. Trim a prominent anterior nasal spine with rongeurs.
8. **Nasal septal osteotome**, angled slightly down, separates the septum only as far as the transverse palatal cut.
9. Final mobilization with a **transpalatal** osteotome from the vertical cuts downward and forward; **downfracture** with finger pressure; if resistance, check the cuts."""),
            ("Repositioning and Fixation", """(`OMS Reference` [p471-p472])

1. Remove the nasal crest with a large round bur to prevent septal deviation; groove the nasal floor further for superior movement.
2. Seat the segment in the splint; remove interferences selectively under vision.
3. Fix the splint to the arch with interdental wiring; vertical stability by intraosseous wiring or plates.
4. Close side incisions horizontally with absorbable sutures, midline **vertically**.
5. Keep the splint **3 to 4 weeks**."""),
            ("Advantages", """(`OMS Reference` [p472])

- Simple and versatile.
- Direct access to nasal crest and septum; prevents septal buckling.
- Allows easy removal of midpalatal bone.
- Excellent vascular pedicle.
- Complete preservation of the palatal pedicle."""),
        ],
        [("Wassmund versus Wunderer", ["Feature", "Wassmund", "Wunderer"],
          [["Palatal access", "Tunnelling", "Transverse palatal incision"], ["Pedicle", "Palatal and labial", "Labial"]])],
        "an anterior maxilla with premolar extraction site, the vertical cuts, the horizontal cut 5 mm above the canine apex and the three incisions.",
        [
            ("Indication of anterior maxillary osteotomy?", "Dentoalveolar protrusion of anterior maxilla"),
            ("Who did the first set back?", "Cohn Stock, 1921"),
            ("Wassmund's palatal approach?", "Tunnelling"),
            ("Wunderer's palatal approach?", "Transverse incision, labial pedicle"),
            ("Teeth usually removed?", "Upper first premolars"),
            ("Height of horizontal cut above canine apex?", "5 mm"),
            ("Why keep a finger on the palate?", "To prevent palatal laceration"),
            ("What instrument frees the septum?", "Nasal septal osteotome"),
            ("How is the segment downfractured?", "Finger pressure"),
            ("Why remove the nasal crest?", "To prevent septal deviation"),
            ("Splint duration?", "3 to 4 weeks"),
            ("How does the midline suture lengthen the lip?", "Horizontal incision closed vertically"),
            ("Name an advantage.", "Excellent vascular pedicle with intact palate"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "orthog_ch27_lefort_indications",
        "Le Fort I Osteotomy: Principles, Indications and Movements",
        "13 min read",
        [
            "Versatile, dependable, predictable with low complication rate (OMS Reference, p474).",
            "Allows simultaneous correction of vertical, AP and transverse deformity (p476).",
            "Advancement: post-trauma, cleft, nasomaxillary hypoplasia, severe prognathism (p474).",
            "Inferior positioning (VMD, cleft palate) needs bone grafts (p474).",
            "In adults levelling the maxilla needs simultaneous mandibular repositioning (p475).",
        ],
        "A canted occlusal plane in an adult is a two jaw problem.",
        (
            ["Discuss the indications of Le Fort I osteotomy and the various maxillary movements."],
            ["Maxillary advancement.", "Levelling of the maxilla."],
            ["Which movement needs bone grafting?", "Causes of vertical maxillary asymmetry?", "Who provided the revascularization studies?"],
        ),
        [
            ("Principles", """(`OMS Reference` [p474])

- A versatile, dependable, predictable procedure with low complication rate.
- **Bell's** revascularization studies: the maxilla heals after mobilization as long as it is pedicled on a **broad soft tissue base**, even when segmented into multiple pieces.
- Vascular channels: soft tissues of the **palate, lateral pharyngeal walls and buccal mucosa**, with a rich anastomosing collateral circulation."""),
            ("Indications", """(`OMS Reference` [p474, p476])

- Deformities of the maxilla coexist in several planes, so Le Fort I is used alone or with mandibular osteotomy, with multiple segments if required.
- Repositions the whole dentoalveolar segment **superiorly, inferiorly, anteriorly, posteriorly**, while segmenting to widen, narrow, level or improve symmetry.
- Its unique feature: **simultaneous correction of vertical, AP and transverse** deformities."""),
            ("Advancement", """(`OMS Reference` [p474])

**Indications:** post-trauma patients, cleft lip and palate, nasomaxillary hypoplasia, severe mandibular prognathism (to reduce the amount of mandibular set back).

May be combined with expansion or narrowing by an additional **midpalatal split**."""),
            ("Inferior Positioning", """(`OMS Reference` [p474])

**Indications:** vertically deficient maxilla (VMD), cleft palate. **Bone grafting is necessary** after downfracture; grafts are secured with circumferential wiring or plates."""),
            ("Levelling", """(`OMS Reference` [p474-p475])

Vertical maxillary asymmetry may be idiopathic or associated with **hemifacial microsomia, Romberg's disease, unilateral condylar hyperplasia, TMJ ankylosis**. The occlusal plane is canted from lack of growth on one side or excess on the other.

**Ways to level**

1. Raise one side.
2. Lower one side.
3. Lower one side and raise the other together.

The amount is decided by clinical evaluation and posterior, anterior and lateral cephalometric analysis. In **adults** the mandible must always be repositioned at the same time."""),
        ],
        [("Movements of the maxilla", ["Movement", "Indication", "Special need"],
          [["Advancement", "Cleft, hypoplasia, trauma, severe prognathism", "Midpalatal split if width changes"], ["Inferior", "VMD, cleft palate", "Bone graft"],
           ["Superior", "VME", "Bone removal"], ["Levelling", "Canted plane", "Mandible too in adults"]])],
        "a maxilla on the Le Fort I line with arrows for superior, inferior, anterior, posterior movement and a midpalatal split.",
        [
            ("Unique feature of Le Fort I?", "Corrects vertical, AP and transverse deformity together"),
            ("Complication rate?", "Low"),
            ("What keeps the maxilla alive?", "A broad soft tissue pedicle"),
            ("Name the vascular soft tissues.", "Palate, lateral pharyngeal walls, buccal mucosa"),
            ("Name two indications for advancement.", "Cleft lip and palate, nasomaxillary hypoplasia"),
            ("Why advance in severe prognathism?", "To reduce the mandibular set back"),
            ("How is width changed?", "Additional midpalatal split"),
            ("Which movement needs grafts?", "Inferior positioning"),
            ("How are grafts secured?", "Circumferential wiring or bone plates"),
            ("Name two causes of canted plane.", "Hemifacial microsomia, Romberg's disease"),
            ("Three ways to level?", "Raise one side, lower one side, or both"),
            ("Extra step in adults?", "Reposition the mandible"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "orthog_ch27_lefort_technique",
        "Superior Repositioning by Le Fort I Osteotomy: Operative Technique",
        "17 min read",
        [
            "For VME with gummy smile and overexposed anterior teeth (OMS Reference, p475).",
            "Entire maxilla Le Fort I for superior movement under 5 mm (p476).",
            "External reference: Kirschner wire in the nasal bridge (p477).",
            "Pterygomaxillary dysjunction with a curved osteotome behind the tuberosity (p479).",
            "Fixation at piriform aperture and zygomaticomaxillary buttress (p481).",
        ],
        "Guide the mandible passively into the splint, condyles seated in the fossa, before the maxilla is fixed.",
        (
            ["Describe the surgical technique of Le Fort I osteotomy for superior repositioning of the maxilla."],
            ["Pterygomaxillary dysjunction.", "Le Fort I incision and reference points."],
            ["Where is the external reference pin?", "Where is the final fixation?", "How is septal deviation prevented?"],
        ),
        [
            ("Indications", """(`OMS Reference` [p475-p476])

**Vertical maxillary excess** with typical "gummy smile" and overexposure of anterior teeth needs superior repositioning; VME often coexists with AP (class II), transverse (posterior cross bite) and vertical (open bite) faults.

**Superior positioning of the entire maxilla (Le Fort I)** when:

- superior movement is **less than 5 mm**;
- there is an existing functional septal deviation or excessively large inferior turbinates;
- the maxilla moves as a single unit, or multiple segments move only slightly."""),
            ("Incision and Exposure", """(`OMS Reference` [p477])

1. Place an **external reference pin** (Kirschner wire through skin into the nasal bridge bone) and measure to a reproducible point on the maxillary incisors whenever vertical change is planned.
2. **Circumvestibular incision** high in the buccal vestibule from one zygomaticomaxillary buttress across the midline to the other, lower at the midline than posteriorly, through mucosa to periosteum.
3. Elevate from the anterior nasal floor and reflect the septum from the vomerine groove.
4. Expose lateral walls superiorly and posteriorly and tunnel to the tuberosity; **nothing is elevated below** the incision.
5. Elevate nasal mucoperiosteum from the lateral nasal wall from the aperture **10 to 15 mm** posteriorly.
6. Score **vertical reference points** at the piriform, canine and buttress regions; with calipers mark a point about **4 mm above the canine and first molar apices** to set the first osteotomy line. For superior movement draw a second line above it by the planned distance."""),
            ("Osteotomy and Dysjunction", """(`OMS Reference` [p478-p479])

1. Elevator submucosally at the piriform aperture; start the cut at the lateral nasal wall, across the lateral maxilla to the buttress, descending posteriorly to the pterygomaxillary fissure; cut buccal to palatal.
2. After the lower cut make an identical upper cut at the planned level and remove the intervening bone.
3. Repeat on the other side.
4. **Pterygomaxillary dysjunction:** curved osteotome behind the tuberosity, directed downward, light tapping, palpating finger guiding to avoid palatal laceration.
5. **Nasal septum osteotome** separates the septum; straight osteotome cuts the lateral nasal wall posteriorly.
6. **Downfracture** manually or with mobilization forceps."""),
            ("Repositioning and Fixation", """(`OMS Reference` [p479-p481])

1. Groove the midline with a round bur to take the septum, or resect its lower part, to avoid deviation.
2. Trim interferences at the lateral nasal wall and tuberosity with rongeurs; check the superior position.
3. If segmenting, do the vertical interdental or extraction site cuts first; the transverse palatal cut is easy under vision after downfracture.
4. Wire the splint to the segments and guide the mandible passively into it with **condyles seated in the fossa**; temporary IMF.
5. Check vertical correction with calipers; remove more bone if needed.
6. Fix with intraosseous wiring or small plates at the **piriform aperture and zygomaticomaxillary buttress**."""),
        ],
        [("Total versus horseshoe", ["Feature", "Le Fort I (entire)", "Horseshoe"],
          [["Superior movement", "Under 5 mm", "5 to 15 mm"], ["Nasal floor", "Moves with maxilla", "Left intact"]])],
        "a frontal maxilla with the two parallel horizontal cuts, the removed strip of bone and plates at piriform rim and zygomatic buttress.",
        [
            ("Sign calling for superior repositioning?", "Gummy smile with excess tooth display"),
            ("Movement limit for conventional Le Fort I?", "Less than 5 mm"),
            ("External reference used?", "Kirschner wire in the nasal bridge"),
            ("Incision?", "High circumvestibular"),
            ("Nasal mucosa elevated how far back?", "10 to 15 mm"),
            ("Lower line above the apices?", "About 4 mm"),
            ("Direction of cut posteriorly?", "Descends to the pterygomaxillary fissure"),
            ("Osteotome for dysjunction?", "Curved, behind the tuberosity"),
            ("How is the maxilla downfractured?", "Manually or with mobilization forceps"),
            ("Prevent septal deviation how?", "Midline groove or trim the septum"),
            ("Condyle position before fixation?", "Seated in the fossa"),
            ("Sites of fixation?", "Piriform aperture and zygomaticomaxillary buttress"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 13
    _topic(
        "orthog_ch27_horseshoe",
        "Horseshoe Osteotomy and Surgical Planning for Vertical Maxillary Excess",
        "11 min read",
        [
            "Horseshoe-shaped osteotomy spares the nasal floor (OMS Reference, p477, p481).",
            "For superior movement of 5-15 mm, reduced airway or 3-4 segments (p477).",
            "More than 5-6 mm superior movement would shrink the nose and flare the alar bases (p481).",
            "Transantral cut stops at the first molar to protect the greater palatine bundle (p481).",
            "Superior maxillary movement autorotates the mandible forwards and upwards (p481).",
        ],
        "Large impaction needs the horseshoe; small impaction needs only a Le Fort I.",
        (
            ["Discuss the surgical management of vertical maxillary excess."],
            ["Horseshoe-shaped osteotomy.", "Autorotation of the mandible."],
            ["Indications of horseshoe osteotomy?", "Which vessel bundle is protected?", "Effect on alar bases of large impaction?"],
        ),
        [
            ("Indications and Rationale", """(`OMS Reference` [p477, p481])

A **modification of Le Fort I**.

**Indications**

- Superior repositioning of **5 to 15 mm** (major movement).
- Pre-existing reduced nasal airway not due to septal deviation.
- Segmentation into **3 to 4 pieces** with considerable individual movement.

Above **5 to 6 mm** of superior movement the nasal cavity is reduced and the alar bases flare, a very unesthetic result. The horseshoe includes the dentoalveolar segment and **spares the central palatal vault**, so the posterior segments can telescope into the maxillary sinus and the nasal floor stays intact."""),
            ("Technique", """(`OMS Reference` [p481])

1. Soft tissue incision and lateral wall cuts as for Le Fort I.
2. After the buccal horizontal cut, complete the vertical interdental or extraction site cuts.
3. Start the **transnasal** palatal osteotomy with a fissure bur, finger on the palate to feel perforation.
4. Run it from in front of the nasal floor laterally and backwards into the medial antral floor.
5. Carry the **transantral cut only to the first molar** to spare the **greater palatine neurovascular bundle**.
6. Behind the first molar the thin palatal bone is fractured along the palatomaxillary and pterygomaxillary sutures with a curved osteotome.
7. Downfracture excluding the nasal floor using one or two osteotomes in the transnasal cut.
8. For large anterior impaction remove a horizontal wedge **5 mm above the canine roots**.
9. The rest is as for Le Fort I."""),
            ("Planning for VME", """(`OMS Reference` [p481])

According to severity:

1. Superior positioning by **total** maxillary osteotomy.
2. Superior positioning by **segmental** maxillary osteotomy; **autorotation** of the mandible brings the chin forward and upward, so no mandibular surgery.
3. Superior positioning with **mandibular advancement** by ramus osteotomy.
4. The same plus **anterior mandibular subapical** osteotomy and maxillary segmentation.
5. Additional **genioplasty**."""),
        ],
        [("Planning ladder for VME", ["Option", "Mandibular surgery"],
          [["Total or segmental impaction", "None; autorotation"], ["Impaction with advancement", "Ramus osteotomy"], ["With subapical", "Ramus and subapical"], ["Adjunct", "Genioplasty"]])],
        "a coronal and palatal view showing the horseshoe cut sparing the central vault and intact nasal floor with segments telescoping into the sinus.",
        [
            ("Another name for nasal floor sparing Le Fort I?", "Horseshoe-shaped osteotomy"),
            ("Range of superior movement?", "5 to 15 mm"),
            ("Segments possible?", "3 to 4"),
            ("Problem with large total impaction?", "Smaller nasal cavity and alar flaring"),
            ("What is spared?", "Central palatal vault and nasal floor"),
            ("Where do posterior segments telescope?", "Into the maxillary sinus"),
            ("Bur for transnasal cut?", "Fissure bur"),
            ("How far back is the transantral cut?", "To the first molar"),
            ("Bundle protected?", "Greater palatine"),
            ("Wedge level above canine roots?", "5 mm"),
            ("What is autorotation?", "Mandible rotates so the chin moves forward and upward"),
            ("Adjunct for the chin?", "Genioplasty"),
        ],
    ),
]
