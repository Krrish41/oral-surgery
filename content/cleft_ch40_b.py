# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 11, Orofacial Clefts
Chapter 40: Cleft Lip and Cleft Palate Management (OMS Reference, PDF pages 799-821), part B

6. Presurgical nasoalveolar moulding
7. Alveolar bone grafting and orthodontics
8. Unilateral cleft lip repair (Millard)
9. Bilateral cleft lip repair and columellar lengthening
10. Cleft palate repair
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cleft_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "cleft_ch40_nam",
        "Presurgical Nasoalveolar Moulding (NAM)",
        "11 min read",
        [
            "NAM protocol introduced by Grayson et al. in 1993 (OMS Reference, p809).",
            "It moulds nasal cartilages and alveolar segments and lengthens the columella (p809).",
            "First 2-3 months are ideal: maternal oestrogen keeps hyaluronic acid high and cartilage plastic (p809).",
            "Bilateral CLP: columella 0-2 mm at birth becomes 4-7 mm (normal 3.2 mm) (p809).",
            "The appliance is modified every week; bilateral cases are done in two stages (p810).",
        ],
        "Mould while the cartilage is still soft: the window closes after about three months.",
        (
            ["Describe presurgical nasoalveolar moulding: principle, aims, technique and advantages."],
            ["NAM appliance.", "Presurgical infant orthopaedics."],
            ["Who introduced NAM?", "Why is the neonatal cartilage mouldable?", "What do nasal stents do?"],
        ),
        [
            ("Definition and Principle", """(`OMS Reference` [p809])

> **Nasoalveolar molding (NAM):** "Presurgical nasoalveolar molding protocol (NAM) was introduced by Grayson et al. in 1993. NAM is basically used to carry out active molding and repositioning of the nasal cartilages and alveolar processes and also lengthening of the deficient columella."

- Nasal changes come from **nasal stents** rising from the labial vestibular flange of the intraoral plate.
- Neonatal cartilage is very plastic and little elastic because of high **hyaluronic acid**, a component of the proteoglycan matrix.
- Hyaluronic acid rises with oestrogen; maternal oestrogen is highest just after birth, so the **first 2-3 months** are ideal for moulding."""),
            ("Aims and Advantages: Unilateral CLP", """(`OMS Reference` [p809])

**Aims:** align and approximate the alveolar segments; correct the malpositioned nasal cartilages and alar base on the affected side; normalise the philtrum and columella in a controlled way.

**Advantages**

- Less tension on the incision line and less scar.
- Control of alveolar contact.
- Natural curvature of the alar rim.
- Most important, **less surgical dissection**."""),
            ("Aims and Advantages: Bilateral CLP", """(`OMS Reference` [p809])

**Aims:** lengthen the columella, elongate the prolabium, move the nasal cartilages towards the tip and align the alveolar segments including the premaxilla.

**Advantages and mechanics**

- Stents advance the lateral alar cartilages into the tip and stretch the columellar skin.
- Columella **0-2 mm** at birth increases to **4-7 mm** (normal at this age **3.2 mm**). **Overcorrection** offsets postsurgical relapse.
- A **horizontal prolabial band** joining the two stents stabilises the columellar base and is the fulcrum: stents push the columella envelope up while labial tapes pull the prolabium down.
- The elongated tissue allows the surgeon to create nasal projection and central lip length."""),
            ("Technique", """(`OMS Reference` [p809-p810])

1. Immediately after birth take an impression of the defect in a custom acrylic tray with an **elastomeric** material.
2. Make a conventional moulding plate in **clear resin**.
3. Seat it in the defect so that it compresses lips and alveolus; secure with **adhesive tapes** to the cheeks, and tape or band the right and left lip segments together.
4. Modify **every week** as the alveolar segments mould and approximate.
5. Add **soft denture liner** where alveolar moulding is wanted, after selective grinding.
6. Adjust the mesiolateral position of the nasal stents as they lift the nasal tip.

**Bilateral cases, staged**

- Stage 1: reposition the everted premaxilla between the lateral segments with sequential plate modifications and elastic bands to the cheeks.
- Stage 2: once the segments are approximated, build nasal stents from the anterior rim of the plate into the nostrils to support the dome and shape the alar cartilages."""),
        ],
        [("NAM in Unilateral versus Bilateral CLP", ["Feature", "Unilateral", "Bilateral"],
          [["Main aim", "Align segments, correct alar base", "Lengthen columella, place premaxilla"], ["Stents", "Affected side", "Two, joined by a prolabial band"], ["Stages", "Single", "Premaxilla first, then nasal stents"]])],
        "intraoral moulding plate with nasal stent rising from the labial flange and retention tapes to the cheeks.",
        [
            ("Full form of NAM?", "Presurgical nasoalveolar moulding (OMS Reference [p809])."),
            ("Who and when?", "Grayson et al., 1993 (p809)."),
            ("Where do the nasal stents arise?", "Labial vestibular flange of the intraoral plate (p809)."),
            ("Molecule that makes neonatal cartilage plastic?", "Hyaluronic acid (p809)."),
            ("Hormone responsible?", "Maternal oestrogen (p809)."),
            ("Ideal period?", "First 2 to 3 months (p809)."),
            ("Columella length at birth in bilateral CLP?", "0 to 2 mm (p809)."),
            ("After NAM?", "4 to 7 mm; normal 3.2 mm (p809)."),
            ("Why overcorrect?", "To compensate relapse (p809)."),
            ("Impression material?", "Elastomeric, in a custom acrylic tray (p809)."),
            ("Review interval?", "Weekly (p810)."),
            ("Material added for alveolar moulding?", "Soft denture liner (p810)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "cleft_ch40_alveolar_graft_orthodontics",
        "Alveolar Bone Grafting and Orthodontics in Cleft Lip and Palate",
        "13 min read",
        [
            "75% of CLP patients have an anterior alveolar bone defect (OMS Reference, p810).",
            "Primary grafting before 3 years restricts maxillary growth (p810).",
            "Secondary graft at 9-12 years, canine root one third to half formed (p810).",
            "Source: iliac crest corticocancellous or cancellous graft (p812, p821).",
            "Expansion finished 6 months before grafting; orthodontics resumes 6 weeks after (p810, p812).",
        ],
        "Graft just before the canine erupts so the tooth walks through new bone and keeps it alive.",
        (
            ["Discuss alveolar bone grafting in cleft lip and palate: aims, timing and surgical protocol."],
            ["Secondary alveolar bone graft.", "Orthodontics in cleft patients."],
            ["Ideal age for grafting?", "Which tooth decides timing?", "Donor site?"],
        ),
        [
            ("Why Graft", """(`OMS Reference` [p810])

- **75%** of CLP patients have an anterior alveolar bone defect, which affects tooth development and lets the alveolar segments collapse.
- Reconstruction is needed for eruption of adjacent teeth, orthodontic and prosthodontic rehabilitation, and closure of symptomatic **oronasal fistulae**.
- Earlier **primary grafting before 3 years** restricted maxillary growth and left deficient alveolar form with unerupted or unsupported teeth."""),
            ("Advantages", """(`OMS Reference` [p810])

- Bony support for teeth near the cleft; helps eruption and later orthodontics.
- Uniform dental arch and ridge with good lip support.
- Closes the oronasal fistula: less regurgitation and infection, better speech.
- Better facial aesthetics: supports the nose and lifts the nostril on the cleft side for nasal and labial symmetry.
- Stabilises and partly repositions the premaxilla in bilateral clefts; less maxillary collapse; less need for orthognathic surgery.
- Bone volume for the **canine** to erupt through and for **implants**; preserves the lateral incisor."""),
            ("Timing", """(`OMS Reference` [p810, p821])

- Highly variable; currently **9 to 12 years**, when the permanent canine is at the height of eruption, high in the alveolus, with **one third to half** of its root formed `[p810]`.
- Most centres favour grafting in the mixed dentition, **9 to 11 years** `[p821]`: sagittal and transverse growth of the anterior maxilla is complete by 8 years, the lateral incisor erupts at 7-8 years and the canine by 11-12 years."""),
            ("Surgical Protocol", """(`OMS Reference` [p810-p812, p821])

**Before surgery**

1. Complete maxillary expansion, if needed, **6 months** before grafting.
2. Adjust the roots of teeth next to the cleft away from it, keeping some bone round them.
3. Do **not** correct large rotations of anterior teeth first (fenestration and dehiscence).
4. Extract primary and supernumerary teeth beside the cleft at least **6 weeks** before.
5. **Chlorhexidine gel** at the cleft site 3-4 times a day for **2 days** before.

**Surgery:** corticocancellous graft from the **iliac crest**; attached gingiva is used as flaps over the gap filled with cancellous bone `[p821]`.

**After surgery:** radiographic review at **15 days, 1 month and 3 months**; orthodontics resumes **6 weeks** later; alignment is started and expansion retained for **6-12 months**."""),
            ("Closure of the Alveolar Gap in Infancy", """(`OMS Reference` [p819-p821])

- The alveolar gap is usually closed by a single **nasal layer**; the buccal side is left raw to granulate.
- **Skoog** used a mucoperiosteal flap over the raw surface and showed radiologically bony fusion and growth of the tooth in the segment.
- Anterior palate is usually repaired with the lip. Closing the alveolar cleft stabilises the arch and closes the oronasal fistula.
- In infancy a mucosal or Skoog flap works; later a **bone graft** is required, giving better periodontal support."""),
            ("Orthodontics in Cleft Lip and Palate", """(`OMS Reference` [p821])

- The common feature is a **constricted, distorted maxillary arch**, worse with more severe clefts.
- After lip surgery the cleft segment moves medially by moulding and the arch collapses further; maxillary underdevelopment on the affected side adds to the malocclusion.
- Start orthodontics in the **mixed dentition** and continue through the permanent dentition.
- Teeth next to the cleft are malposed, often severely rotated and poorly calcified; extract unwanted or supernumerary teeth.
- Remaining maxillomandibular discrepancy may need **maxillary advancement**, with or without mandibular pushback and genioplasty."""),
        ],
        [("Primary versus Secondary Alveolar Grafting", ["Feature", "Primary", "Secondary"],
          [["Age", "Before 3 years", "9-12 years"], ["Effect on growth", "Restricts maxilla", "Growth largely complete"], ["Status", "Abandoned for adverse effects", "Current protocol"]])],
        "occlusal view of a unilateral alveolar cleft with the graft between lateral incisor and canine, the unerupted canine above it.",
        [
            ("Share with an alveolar defect?", "75% (OMS Reference [p810])."),
            ("Problem of primary grafting?", "Restricts maxillary growth (p810)."),
            ("Ideal age?", "9 to 12 years (p810)."),
            ("Canine root development at grafting?", "One third to one half (p810)."),
            ("Donor site?", "Iliac crest (p812)."),
            ("When is expansion completed?", "6 months before grafting (p810)."),
            ("When are teeth near the cleft extracted?", "At least 6 weeks before (p811)."),
            ("Why not derotate anterior teeth first?", "Fenestration and dehiscence (p811)."),
            ("Antiseptic before surgery?", "Chlorhexidine gel 3 to 4 times a day for 2 days (p811-p812)."),
            ("Radiographic review?", "15 days, 1 month, 3 months (p812)."),
            ("Orthodontics resumes after?", "6 weeks (p812)."),
            ("Retention of expansion?", "6 to 12 months (p812)."),
            ("Who used a mucoperiosteal flap on the alveolus?", "Skoog (p820)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "cleft_ch40_unilateral_lip_repair",
        "Unilateral Cleft Lip Repair: Millard's Rotation Advancement",
        "16 min read",
        [
            "Millard's rule of 10: 10 weeks of age, 10 g of haemoglobin, 10 pounds of weight (OMS Reference, p812).",
            "Millard (1955): downward rotation of the medial segment and advancement of a lateral flap, preserving Cupid's bow and philtral dimple (p813).",
            "Flap C lengthens the columella on the cleft side (p814).",
            "Three-layer closure of skin, muscle and mucosa; rebuilding orbicularis oris is the critical step (p813).",
            "Arm restraints for 2 weeks; sutures out at 5-7 days (p815).",
        ],
        "Rotate the medial side down until the two Cupid's bow peaks are level, then advance the lateral flap into the gap.",
        (
            ["Describe the repair of a unilateral cleft lip by Millard's rotation advancement technique."],
            ["Millard's rule of 10.", "Rotation advancement flap.", "Primary nasal correction."],
            ["What does flap C do?", "What is a backcut?", "Suture used on the skin?"],
        ),
        [
            ("Timing", """(`OMS Reference` [p812])

- From the first **48 hours** to **6 months**, by the surgeon's judgment.
- Most follow **Millard's rule of 10:** 10 weeks, haemoglobin 10 g, weight 10 pounds.
- Trend towards earlier repair; a few centres repair at **5-7 days**. Where neonatal postoperative care is less than ideal, as in India, apply the rule of safety."""),
            ("Preoperative Evaluation", """(`OMS Reference` [p812])

Paediatric and ENT check, looking for:

- Upper respiratory tract infection.
- Ear infection.
- Malnutrition.
- Anaemia.
- Other congenital anomalies, especially cardiac.
- Milestones.
- Mental status.

Parental counselling is very important."""),
            ("Anaesthesia, Position, Marking and Infiltration", """(`OMS Reference` [p813])

1. General anaesthesia; **Oxford tube** preferred, stitched to the middle of the lower lip to prevent distortion.
2. Head on a rubber ring; drape.
3. Mark with surgical ink on a sterile toothpick; **tattoo** the landmarks with a **26 gauge** needle.
4. Infiltrate lip, ala and cheek with **1:100,000 saline-adrenaline** (printed "1 cc or 5-10 mg per kg body weight can safely be injected"; the dose sentence is unclear in the source, so confirm before quoting). Wait **5 minutes**.
5. Magnifying loupes **1.5-2.5 times**.
6. Skin incision with a **no. 15 blade**, completed through muscle and mucosa."""),
            ("Principle and Markings", """(`OMS Reference` [p812-p814])

- Millard (1955): **advance a lateral flap** into the upper part of the lip with **downward rotation of the medial segment**; preserves **Cupid's bow and philtral dimple**, places the tension of closure under the alar base, reduces nasal flare and moulds the alveolus.
- Points **2, 1, 3** mark Cupid's bow. Incision **3 to 4** allows downward rotation. The distance 3-4 should equal **3'-4'**. Incision **3'-4'** creates the advancement flap; **4'-5'** mobilises it into the rotation gap.
- The difference in height of the two Cupid's bow peaks on the medial element is exactly the distance the higher peak must be lowered, and the width the interdigitating flap must measure.
- As printed: "The difference in the vertical height of 2 and 3 = amount of release necessary from incision 3-5 + x = width of the point of flap 8-9 = 10, necessary to fill the rotation gap."
- The incision may pass well beyond the midbase of the columella, and further to the normal side if needed."""),
            ("Flap C, Backcut and Muscle", """(`OMS Reference` [p813-p814])

- Rotation incision gives **flap C**, cut free from the lip base on the columella and freed from the membranous septum, to advance the columella, lengthen it and reduce the backcut defect.
- A **backcut** gives adequate closure without an oblique scar or abnormal lengthening; a standard feature of all cleft lip repairs.
- **Realign the vertically attached muscle fibres** from oblique to horizontal so their ends meet the lateral muscle.
- Do not widely undermine muscle on the non-cleft side (destroys philtral dimple and column). Free muscle from skin and mucosa along the edge for three-layer suturing.
- The most critical step is **reconstructing orbicularis oris** as a continuous sphincter. Three layers: skin, muscle, mucosa, after excising hypoplastic margin tissue."""),
            ("Primary Nasal Correction", """(`OMS Reference` [p814])

- Controversial for fear of disturbing growth, but releasing the underdeveloped alar cartilage and rotating the ala medially, upward and inward restores anatomy and allows more normal growth.
- Flap C into the short side of the columella adds length and contour; its lateral side still forms part of the nostril sill.
- Free the nasal and lip attachments from the maxilla on the cleft side, radically in wide complete clefts.
- Upper labial sulcus incision each side with wide undermining and medial mucosal advancement lets the elements meet without tension with a good sulcus."""),
            ("Suturing Sequence", """(`OMS Reference` [p814-p815])

1. Advance flap C into the columella and fix with **6/0 ethilon** skin sutures.
2. Suture vermilion parings with **4/0 catgut or vicryl** to line the sulcus over the raw alveolus.
3. Advance both lip elements by suturing their upper lining edges to the maxillary mucosa.
4. **Key stitch:** advancement flap into the depth of the rotation backcut.
5. Suture muscles across the cleft without tension so that skin edges come together on their own.
6. Trim and close skin with **6/0 ethilon**; a small **Z** at the mucocutaneous junction prevents peaking."""),
            ("Aftercare", """(`OMS Reference` [p815])

- Clean the suture line with dilute hydrogen peroxide; antibiotic ointment.
- Sutures out at **5-7 days**; then taping and silicone scar gel.
- **Logan's bow** may protect the lip (the author has never used it).
- **Arm restraints or elbow splints for 2 weeks.**
- Spoon feeds of formula or breast milk for **5-7 days**, then a wati or glass."""),
        ],
        [("Rotation Segment versus Advancement Flap", ["Feature", "Medial (rotation)", "Lateral (advancement)"],
          [["Movement", "Downwards", "Medially into the gap"], ["Incision", "3 to 4 with backcut, giving flap C", "3' to 4', mobilised to 5'"], ["Preserves or corrects", "Cupid's bow and philtral dimple", "Alar base position, nasal flare"]])],
        "Millard markings on a unilateral cleft lip: points 1, 2, 3 of Cupid's bow, rotation incision 3 to 4 with flap C, lateral flap 3' to 4', and the closed scar.",
        [
            ("State Millard's rule of 10.", "10 weeks, 10 g haemoglobin, 10 pounds (OMS Reference [p812])."),
            ("Year of Millard's technique?", "1955 (p813)."),
            ("Preferred tube?", "Oxford tube (p813)."),
            ("Needle for tattooing?", "26 gauge (p813)."),
            ("Adrenaline strength?", "1:100,000 (p813)."),
            ("Blade?", "No. 15 (p813)."),
            ("Points marking Cupid's bow?", "2, 1, 3 (p812)."),
            ("Use of flap C?", "Lengthens the cleft side columella (p814)."),
            ("Purpose of the backcut?", "Adequate closure without oblique scar or lengthening (p814)."),
            ("Most critical step?", "Reconstructing orbicularis oris (p813)."),
            ("Layers of closure?", "Skin, muscle, mucosa (p813)."),
            ("Skin suture?", "6/0 ethilon (p814)."),
            ("Duration of arm restraints?", "2 weeks (p815)."),
            ("Suture removal?", "5 to 7 days (p815)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "cleft_ch40_bilateral_lip_repair",
        "Bilateral Cleft Lip Repair and Columellar Lengthening",
        "14 min read",
        [
            "Assess completeness, size and position of prolabium and premaxilla, and other anomalies (OMS Reference, p815).",
            "Prolabium forms the whole vertical length of the middle of the lip; vermilion ridge comes from the lateral segments (p815).",
            "Repair both sides simultaneously; stage only for health or anaesthetic risk (p815).",
            "In Millard's bilateral repair flap C never crosses the columellar midline, to keep its blood supply (p816-p817).",
            "Banked forked flaps lengthen the columella at 2-3 years (p817).",
        ],
        "However small the prolabium, keep its vermilion and put it in the centre of the lip.",
        (
            ["Describe the principles and technique of repair of a bilateral cleft lip."],
            ["Principles of bilateral lip repair.", "Columellar lengthening.", "Forked flap."],
            ["What forms the middle of the lip?", "Why not cross the midline with flap C?", "When is a second side repaired?"],
        ),
        [
            ("Assessment", """(`OMS Reference` [p815])

- Complete or incomplete.
- Size and position of the prolabium and premaxilla.
- Anomalies: lower lip pits, associated bifid nose and others.

There is a lack of good tissue and the segments are widely displaced, so adequate mobilisation and good technique are essential."""),
            ("Principles and Objectives", """(`OMS Reference` [p815])

1. Prolabium forms the full vertical length of the middle of the lip.
2. Preserve the vermilion ridge (white line) of the lower border of the prolabium.
3. Turn down the thin prolabial vermilion for lining.
4. Build up the thin central vermilion at once with vermilion muscle flaps from the lateral segments.
5. The vermilion ridge should come from the lateral segments.
6. Adequate upper buccal sulcus; the central lip must never look tethered to the alveolus.
7. No lateral lip skin below the prolabium.
8. Lengthen the short columella.
9. Plan the columella so that no later lip re-entry is needed.
10. Continuity of prolabium with lateral elements, joining mucosa for sulcus extension and muscle function; scar hidden in the philtral column.
11. Early permanent alar base positioning.
12. Correct the disparity between premaxillary and maxillary segments.
13. Reposition a severely protruding premaxilla so it does not push the lip.
14. Prevent collapse of the maxillary processes behind the premaxilla.
15. Orthodontia.
16. Bone grafting to stabilise the premaxilla."""),
            ("One Stage Repair: Steps", """(`OMS Reference` [p815-p816])

Simultaneous lip and nose correction avoids a second anaesthetic and speeds rehabilitation; one side at a time to convert into a unilateral cleft is almost outdated.

1. Free the prolabium from the premaxilla.
2. Free the lateral lip elements from the maxilla.
3. Raise **forked flaps** from the prolabium.
4. Join mucosa and muscle to each other behind the prolabium.
5. Overlap the prolabial vermilion with lateral vermilion flaps.
6. **Bank** the forked flaps in a subalar incision.

Join the alar bases tip to tip; muscle to muscle union in the midline corrects a large defect."""),
            ("Technique and Markings", """(`OMS Reference` [p816-p817])

- Almost all unilateral methods can be used. A **straight line closure** is simplest and can be satisfactory. **Veau's** technique was popular with older surgeons; **Millard's** results are more pleasing.
- In Millard's bilateral repair, **flap C never crosses the midline of the columella**, to preserve its blood supply.
- **Point A:** medial to the lip of the alar base. **Point C:** midline of the valley of Cupid's bow on the vermilion ridge. **Point B:** 3 mm lateral to C on the vermilion ridge. A and B are marked on the lateral segments.
- A wide prolabium allows forked flaps banked in the nasal floor for later columellar lengthening.
- Infiltrate saline-adrenaline and proceed as for a unilateral lip."""),
            ("Complete Bilateral Cleft: Basic Rules", """(`OMS Reference` [p817])

The premaxilla is unattached to either maxilla: three components, two equal maxillae and a protruding central premaxilla. Its separation affects nose, philtrum, muscles, blood and nerve supply, growth and development.

- Keep the lip symmetrical.
- Retain the prolabial vermilion, however small, for the central lip.
- Bring muscle into the prolabium and suture in the midline if possible, so the child can smile normally.
- Have an adequate buccal sulcus. The source next prints "Prolabial lip or the central portion of the lip **must be adherent** to the alveolus", which contradicts principle 6; read it with principle 6 (the central lip must not be tethered).
- If only one side is repaired, repair the second **3-4 months later**, matching the first."""),
            ("Columellar Lengthening", """(`OMS Reference` [p817])

- **Unilateral:** the cleft side is lengthened with flap C.
- **Bilateral:** height is a problem unless the prolabium is ample. With Millard's method the **banked flaps** in the nostril floors are used in a second stage at **2-3 years**.
- Without banked flaps, **bilateral forked flaps (Millard)** are used; this also improves the earlier scars."""),
        ],
        [("Unilateral versus Bilateral Millard Repair", ["Feature", "Unilateral", "Bilateral"],
          [["Flap C", "May pass beyond midbase of columella", "Never crosses the midline"], ["Columella", "Lengthened by flap C", "Banked forked flaps at 2-3 years"], ["Central lip", "Philtrum preserved", "Built from the prolabium"]])],
        "bilateral cleft lip with prolabium on the premaxilla, markings A, B and C, forked flaps and final closure.",
        [
            ("What forms the central lip height?", "Prolabium (OMS Reference [p815])."),
            ("Source of the new vermilion ridge?", "Lateral lip segments (p815)."),
            ("Skin allowed below the prolabium?", "No lateral lip skin (p815)."),
            ("Preferred staging?", "Both sides simultaneously (p815)."),
            ("When to stage?", "Poor general health or anaesthetic risk (p815)."),
            ("Simplest technique?", "Straight line closure (p816)."),
            ("Position of point B?", "3 mm lateral to point C on the vermilion ridge (p817)."),
            ("Why flap C stays on its side?", "To preserve columellar blood supply (p816-p817)."),
            ("Components in a complete bilateral cleft?", "Two maxillae and the premaxilla (p817)."),
            ("Interval if staged?", "3 to 4 months (p817)."),
            ("When are banked flaps used?", "At 2 to 3 years (p817)."),
            ("Who described forked flaps here?", "Millard (p817)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "cleft_ch40_palate_repair",
        "Cleft Palate Repair: Functions of the Palate, Techniques and Postoperative Care",
        "17 min read",
        [
            "Palate serves sucking, swallowing and speech; the object of surgery is a long, mobile palate (OMS Reference, p817-p819).",
            "Swedish school: soft palate at 6-12 months, hard palate at 6-8 years; repair at 9-18 months gives hypoplastic maxilla in 25% (p819).",
            "Langenbeck's pushback was modified by Veau (1931); Wardill (1933-37) devised the four flap repair (p819).",
            "Mucoperiosteal flaps based on the greater palatine vessels; 1-2 cm pushback; three-layer closure (p820).",
            "Never sacrifice pushback for complete closure; an anterior fistula can take an obturator (p820).",
        ],
        "A short closed palate still speaks through the nose: length and mobility matter more than a sealed gap.",
        (
            ["Discuss the timing, principles and technique of cleft palate repair with its postoperative care."],
            ["Von Langenbeck palatoplasty.", "Wardill's repair.", "Velopharyngeal mechanism."],
            ["Blood supply of the palatal flaps?", "Mouth gags used?", "Why fracture the hamulus?"],
        ),
        [
            ("Basic Functions of the Palate", """(`OMS Reference` [p817-p818])

**Sucking:** intraoral negative pressure; lips grasp, soft palate rises, buccinators contract and the oral cavity is closed off from the nasopharynx.

**Swallowing:** starts voluntarily with the bolus carried back on the tongue, then becomes involuntary. **Palatopharyngeus** narrows the nasopharyngeal isthmus, **levator palatini** draws the soft palate up and back against the posterior pharyngeal wall, and **tensor palatini** opens the eustachian tubes.

**Speech:** expired air vibrates the vocal cords; oral and nasal passages act as a resonating chamber; air is stopped in the mouth for plosives or allowed into the nose for nasal sounds.

In cleft palate the two cavities are not separated, so repair aims to improve sucking, swallowing and speech."""),
            ("Timing and History", """(`OMS Reference` [p819])

- From stitching raw edges to today's lengthening of the palate and repositioning of palatine muscles.
- **Swedish school:** soft palate first at **6-12 months**; hard palate not until **6-8 years**, to protect growth.
- Early repair between **9 and 18 months** results in hypoplastic maxilla in **25%**.
- **Veau (1931)** modified **Langenbeck's** pushback (printed "Langenback"); **Wardill (1933-37)** evolved the **four flap** method."""),
            ("Treatment Guidelines and Objective", """(`OMS Reference` [p819])

1. Proper preoperative evaluation.
2. Time surgery to the assets and deficits of the individual case.
3. The same procedure can give different results.
4. The surgeon does not always control the rehabilitative outcome.
5. Velopharyngeal capability depends on pharyngeal architecture and the size and activity of the velum, not the cleft type.

**Object:** a mechanism to close the pharyngeal isthmus in speech and swallowing, so the aim is a **long and mobile palate**."""),
            ("Anterior Palate and Alveolus", """(`OMS Reference` [p819-p820])

- Anterior palate is usually closed with the lip in the first stage; a single layer is well accepted. A mucosal flap from the cleft side buccal mucosa (**Muir 1966**) can add a buccal layer.
- The alveolar gap is closed by a single nasal layer, leaving the buccal side raw (**Skoog** covered it with a mucoperiosteal flap)."""),
            ("Operative Procedure", """(`OMS Reference` [p820])

1. Anaesthesia; neck extension with sandbags under the shoulders.
2. Mouth gag (**Dott-Kilner** or **East Grinstead** with cheek blades).
3. Infiltrate saline-adrenaline **1:1 lakh** (1:100,000) along incisions and cleft margins.
4. Raise a mucoperiosteal flap from each side: **island flaps on the greater palatine vessels**, elevated to the posterior bony margin; tease the vessels from the foramen and off the flaps for length.
5. Pass the elevator laterally and posteriorly to separate tissues from the **medial pterygoid plate**.
6. Dissect the palatal muscles from the posterior edge of the hard palate; slit the free edge of the soft palate.
7. Push back the soft palate **1-2 cm**.
8. Separate the nasal mucosa and levator aponeurosis from the bony margin and **lengthen the nasal layer too**."""),
            ("Closure", """(`OMS Reference` [p820])

- Soft palate with **vertical mattress** sutures; nasal knots on the nasal side, oral knots on the oral side.
- Absorbable **chromic catgut or vicryl 4/0** on a Denis Browne needle (the source prints 4/0 for both small children and older patients).
- Many still close two layers (nasal, oral); **three layers** (nasal mucosa, muscle, oral mucosa) under magnification is increasingly preferred.
- **Fracture of the hamulus** to release tensor palatini is debatable; in older children when muscle will not meet without tension, fracture it and suture the muscles across.
- Dissect a cleft uvula and suture the **musculus uvulae**.
- Lateral donor areas are left to granulate.
- In very wide clefts, **never sacrifice pushback** for complete closure; an anterior fistula is acceptable and can take an **obturator**."""),
            ("Langenbeck Palatoplasty (Figure Legends)", """(`OMS Reference` [p819-p820])

1. Bilateral unipedicled mucoperiosteal flaps on the greater palatine arteries are elevated (legend wording; extra: classical Langenbeck flaps are usually described as bipedicled).
2. The nasal mucosa is detached from the nasal side of the shelves; the nasal floor is repaired anteriorly by suturing **vomerine mucosa** to the nasal mucosa of the cleft side.
3. The soft palate is closed in three layers (nasal, muscular, oral); levators are freed from both mucosae and the hard palate edge and joined in the midline.
4. Oral mucosa is closed in the midline with interrupted **horizontal mattress** sutures."""),
            ("Postoperative Management", """(`OMS Reference` [p820])

- Elbows splinted in extension.
- Spoon feeding with only **strained liquids** for **10 days** (particles lodge and grow bacteria).
- Suction with sterile catheters at the bedside for at least **24 hours**.
- Nurse on the **side** so the tongue does not fall back.
- Keep in hospital **10 days**, or at least under observation."""),
        ],
        [("Primary Lip versus Palate Aftercare", ["Feature", "Lip repair", "Palate repair"],
          [["Arm restraint", "2 weeks", "Elbows splinted in extension"], ["Diet", "Spoon feeds 5-7 days", "Strained liquids 10 days"], ["Special care", "Suture line cleaning", "Suction 24 hours, side nursing"]])],
        "palate with a unilateral cleft, lateral releasing incisions, mucoperiosteal flaps on the greater palatine vessels and three-layer midline closure.",
        [
            ("Three functions of the palate?", "Sucking, swallowing, speech (OMS Reference [p817-p818])."),
            ("Muscle that opens the eustachian tube?", "Tensor palatini (p818)."),
            ("Swedish school timing?", "Soft palate 6 to 12 months, hard palate 6 to 8 years (p819)."),
            ("Risk of early repair?", "Hypoplastic maxilla in 25% (p819)."),
            ("Who devised the four flap repair?", "Wardill (p819)."),
            ("Objective of surgery?", "A long and mobile palate (p819)."),
            ("Vessels supplying the flaps?", "Greater palatine (p820)."),
            ("Mouth gags?", "Dott-Kilner or East Grinstead (p820)."),
            ("Extent of pushback?", "1 to 2 cm (p820)."),
            ("Three layers?", "Nasal mucosa, muscle, oral mucosa (p820)."),
            ("Suture for the soft palate?", "Vertical mattress, 4/0 chromic catgut or vicryl (p820)."),
            ("Why fracture the hamulus?", "To release tensor palatini tension (p820)."),
            ("Diet after repair?", "Strained liquids by spoon for 10 days (p820)."),
            ("Management of an anterior fistula?", "Obturator (p820)."),
        ],
    ),
]
