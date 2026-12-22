# -*- coding: utf-8 -*-
"""Chapter 26: Presurgical Orthodontic Phase (OMS Reference, PDF pages 439-448)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.orthog_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "orthog_ch26_principles",
        "Combined Surgical Orthodontics: Phases and the Logic of Decompensation",
        "11 min read",
        [
            "Three phases: presurgical orthodontics, surgery, postsurgical orthodontic detailing (OMS Reference, p440).",
            "Presurgical orthodontics removes nature's dental compensations and deliberately worsens the occlusion (p439).",
            "It is called reversed orthodontics: objectives, extraction patterns and mechanics are opposite to conventional treatment (p439).",
            "Presurgical orthodontics takes 3 to 12 months; postsurgical 3 to 6 months (p440).",
        ],
        "The bite is meant to look worse before surgery: decompensation unmasks the true skeletal deformity.",
        (
            ["Discuss the role of presurgical orthodontics in orthognathic surgery."],
            ["Reversed orthodontics.", "Dental decompensation.", "Time estimation in combined treatment."],
            ["Name the three phases of treatment.", "What happens with inadequate presurgical orthodontics?", "How long is presurgical orthodontics?"],
        ),
        [
            ("Definition and Rationale", """(`OMS Reference` [p439])

**Proffit and White**, word for word, describe severe dentofacial skeletal deformity as "severe problems of jaw function and facial esthetics that require combined orthodontics and surgical treatment."

- **Main objective of orthognathic surgery:** a harmonious occlusion and facial appearance by normalizing the position of the teeth and the jaw bones.
- **Camouflage** (nongrowing patient) places teeth correctly on their bases and coordinates the arches, hiding the skeletal discrepancy.
- **Surgical orthodontics** instead creates a **temporary or intermediate malocclusion** by removing nature's dental compensations: the dentition is moved back over its skeletal bases, the malocclusion worsens and the true skeletal deformity is highlighted.
- The surgeon can then achieve maximum set back or advancement; results are more stable and esthetic."""),
            ("Why Planning Matters", """(`OMS Reference` [p439])

Thirty years ago most orthodontists completed all tooth movement before surgery; this is now a waste of time and undesirable.

- Unplanned orthodontics for severe skeletal problems gives poor functional or esthetic results; referral for surgery afterwards ends in compromise.
- Only the **desired** presurgical preparation should be done; extensive conventional orthodontics is unnecessary and contraindicated.
- Orthodontics coordinated with the specific surgical procedure (a) **minimizes total treatment time** and (b) **prevents relapse**.
- Inadequate preparation jeopardizes the postsurgical result.

**Reversed orthodontics:** treatment objectives, extraction patterns and type of mechanics are the reverse of conventional orthodontics; the "old cook book" plan is inappropriate.

**Inappropriate presurgical orthodontics leads to:**

1. Skeletal segments cannot be placed satisfactorily because of gross occlusal interferences or malposed teeth.
2. Postsurgical mechanics may accentuate relapse.
3. Planned osteotomy cuts become impossible because of adjacent roots."""),
            ("Phases and Benefits", """(`OMS Reference` [p440])

**Three phases**

1. Presurgical orthodontics.
2. Surgery.
3. Postsurgical orthodontic detailing.

**Meticulous presurgical orthodontics**

- lessens total treatment time;
- controls relapse tendencies;
- removes gross occlusal interferences;
- positions teeth ideally on their dental bases;
- removes dental restrictions on surgical correction;
- allows maximum surgical correction;
- allows proper intraoperative interdigitation;
- significantly reduces operating time and morbidity;
- allows quick, efficient postsurgical detailing.

**Goal:** teeth in an optimal, decompensated position so that the dentoalveolar component does not hinder surgery."""),
            ("Time Estimation", """(`OMS Reference` [p440])

| Stage | Time |
|---|---|
| Presurgical orthodontics | 3 to 12 months (varies with difficulty of alignment) |
| Surgery | 3 to 8 days hospitalization |
| Under surgeon's care | 3 to 8 weeks |
| Postsurgical orthodontics | 3 to 6 months (over 6 months means inadequate preparation) |"""),
        ],
        [("Camouflage versus surgical orthodontics", ["Feature", "Camouflage", "Presurgical orthodontics"],
          [["Compensations", "Built in or kept", "Removed"], ["Occlusion during treatment", "Improves", "Temporarily worsens"], ["Skeletal problem", "Masked", "Unmasked for surgery"]])],
        "a three box flow of presurgical orthodontics, surgery and postsurgical detailing with the time for each.",
        [
            ("Who described severe deformity as needing combined treatment?", "Proffit and White"),
            ("Aim of presurgical orthodontics?", "Remove dental compensations and place teeth on their bases"),
            ("Does the malocclusion improve before surgery?", "No, it is deliberately worsened"),
            ("Another name for presurgical orthodontics?", "Reversed orthodontics"),
            ("What three things are reversed?", "Objectives, extraction patterns and mechanics"),
            ("Name the three phases.", "Presurgical orthodontics, surgery, postsurgical detailing"),
            ("Duration of presurgical orthodontics?", "3 to 12 months"),
            ("Hospital stay for surgery?", "3 to 8 days"),
            ("Time under surgeon's care?", "3 to 8 weeks"),
            ("Duration of postsurgical orthodontics?", "3 to 6 months"),
            ("Meaning of postsurgical treatment over 6 months?", "Inadequate preparation"),
            ("Why can cuts become impossible?", "Proximity of adjacent roots"),
            ("Two benefits of coordinated orthodontics?", "Shorter treatment and less relapse"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "orthog_ch26_extractions",
        "Presurgical Objectives, Relief of Crowding and Extraction Patterns",
        "12 min read",
        [
            "Treat the upper and lower arches independently (OMS Reference, p440).",
            "Extract if arch length deficiency is greater than 6 mm; a first premolar gives 7 mm (p440).",
            "Class II: no upper extraction or upper second premolar, and lower first premolars (p440-p441).",
            "Class III: upper first and lower second premolars (p441).",
            "Stripping 0.25 mm mesially and distally on six anteriors gains 3 mm (p441).",
        ],
        "The surgical extraction pattern is the reverse of the camouflage one: decide the jaw movement first, then the tooth.",
        (
            ["Describe the objectives of presurgical orthodontics and the extraction pattern in class II and class III cases."],
            ["Extraction pattern for presurgical orthodontics.", "Arch wires used for presurgical alignment."],
            ["When are teeth extracted for crowding?", "Which appliance is unsuitable for stabilization?", "Space from a first premolar?"],
        ),
        [
            ("General and Intra-arch Objectives", """(`OMS Reference` [p440])

Treat upper and lower arches **separately**; align teeth with inclination and angulation correction:

- relieve arch crowding (correct arch length deficiency);
- close spaces (eliminate tooth size discrepancies);
- correct derotations;
- eliminate gross dental interferences.

**Presurgical intra-arch objectives**

1. Alignment of incisors in "ideal" position.
2. Establishment of correct torque.
3. Removal of dental compensations.
4. Increase the severity of vertical and/or horizontal malocclusion.
5. Desired anteroposterior and vertical position of the incisors.
6. Arch compatibility on models.
7. Class I canine and molar relationships on models.
8. Space for segmental osteotomy by root paralleling.

**Three planes** must all be planned:

| Plane | Objectives |
|---|---|
| Anteroposterior (sagittal) | Remove dental compensations (decompensation phase) |
| Transverse | Separate skeletal from dental problems; identify relative and absolute discrepancies; reasonable arch compatibility on models, if not plan segmental osteotomy |
| Vertical | Maximize presurgical orthodontics in open bite; minimize presurgical mechanics in deep bite |

This avoids adverse dental relapse and maximizes speed and efficiency."""),
            ("Relief of Crowding", """(`OMS Reference` [p440-p441])

- If arch length deficiency is **greater than 6 mm**, extract teeth. First premolar extraction gives **7 mm**.
- Where the basal bone limit permits, relieve crowding with multiloop wires, **014 or 016 Australian Wilcock premium plus** wire (**4 to 5 mm** space gain).
- A further **3 mm** by interproximal stripping of **0.25 mm** from the mesial and distal surfaces of the six anterior teeth."""),
            ("Extraction Patterns", """(`OMS Reference` [p440-p441])

There is a definite difference between patterns for camouflage and for presurgical orthodontics.

| Skeletal class | Upper arch | Lower arch | Reason |
|---|---|---|---|
| Class II | No extraction, or upper second premolar | First premolar | Upper second premolar prevents over retraction of upper anteriors, which would compromise mandibular advancement; lower extraction levels the arch and corrects proclination |
| Class III | First premolar | Second premolar (if space needed) | Upper first premolar corrects upper incisor proclination; lower second premolar prevents over retraction of lower anteriors |"""),
            ("Arch Wires (Table 26.1)", """(`OMS Reference` [p441])

| Wire | Sizes (inch) | Use |
|---|---|---|
| Australian Wilcock supreme grade | .008, .009, .010 | Excellent alignment without loops |
| Australian Wilcock premium plus grade | .012, .014, .016 | Rotations, alignment and levelling in loop form (traps food) |
| Coaxial | .016, .018, .0175, .0195 | Rotations and crowded anteriors at low cost |
| Nickel titanium | .014, .016, .018, .016 x .016, .017 x .025, .016 x .022 | Outstanding initial wire for gentle levelling and unravelling; costly |"""),
            ("Selection of Appliance", """(`OMS Reference` [p442])

- **Fixed appliance:** moves teeth and stabilizes them against the stresses of surgery and maxillomandibular fixation.
- **Preadjusted edgewise .022 inch slot**, round or rectangular wire tied into the slot; good for movement and stabilization.
- **Conventional Begg is not suitable** for stabilization.
- **Clear, tooth coloured plastic and ceramic brackets are not suitable**: they break and discolour.
- At a planned osteotomy site tip the brackets on the two adjacent teeth so a straight wire diverges the roots, or use wire bends; right and left canine and premolar brackets may be deliberately switched.
- **Band all molars.**
- Integral hooks on molar brackets (or crimpable hooks) help surgical stabilization, finishing and intra-arch elastics."""),
        ],
        [("Class II versus class III extraction", ["Feature", "Class II", "Class III"],
          [["Upper", "None or second premolar", "First premolar"], ["Lower", "First premolar", "Second premolar"], ["Aim", "Maximum mandibular advancement", "Maximum mandibular set back"]])],
        "two arch diagrams marking the premolars removed for surgical class II and class III preparation.",
        [
            ("Are arches treated together before surgery?", "No, separately"),
            ("Extraction threshold for crowding?", "Arch length deficiency over 6 mm"),
            ("Space from first premolar extraction?", "7 mm"),
            ("Space gained with multiloop wires?", "4 to 5 mm"),
            ("Space from stripping six anteriors?", "3 mm, taking 0.25 mm per surface"),
            ("Surgical class II lower extraction?", "First premolar"),
            ("Surgical class II upper choice?", "No extraction or second premolar"),
            ("Surgical class III extractions?", "Upper first and lower second premolars"),
            ("Why not the upper first premolar in class II?", "Over retraction would limit mandibular advancement"),
            ("Recommended slot size?", "0.022 inch preadjusted edgewise"),
            ("Is the Begg appliance suitable?", "No, not for stabilization"),
            ("Why avoid ceramic brackets?", "They break and are not suitable"),
            ("Which teeth are banded?", "All molars"),
            ("How are roots diverged at a cut?", "Tip adjacent brackets or switch canine and premolar brackets"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "orthog_ch26_ap_transverse",
        "Decompensation in the Anteroposterior and Transverse Planes",
        "11 min read",
        [
            "Class II: upright the proclined lower incisors and procline the upper to maximize overjet (OMS Reference, p442).",
            "Class III: upright both sets to maximize reverse overjet (p442).",
            "Orthodontic expansion limit: 2-3 mm per side, 4-6 mm total (p444).",
            "Isolated skeletal transverse discrepancy: surgically assisted rapid palatal expansion (p444).",
        ],
        "Hand-hold the casts in class I canine: if the arches fit, the transverse problem is relative.",
        (
            ["Describe presurgical orthodontic decompensation in the sagittal and transverse planes."],
            ["Nature's dental compensation.", "Relative and absolute transverse discrepancy."],
            ["Limit of orthodontic expansion?", "Elastics used in class II decompensation?", "Choice for isolated transverse deficiency?"],
        ),
        [
            ("Anteroposterior Objectives", """(`OMS Reference` [p442-p443])

Remove nature's compensation by giving the incisors ideal axial inclination.

| | Class II | Class III |
|---|---|---|
| Nature's compensation | Upper teeth retroclined, lower incisors proclined (reduces overjet) | Upper incisors proclined, lower retroclined (reduces reverse overjet) |
| Decompensation | Upright lower incisors, procline upper | Upright both on their bases |
| Result | Maximum overjet | Maximum reverse overjet |
| Surgery allowed | Maximum mandibular advancement | Maximum mandibular set back |
| Elastics | Class III elastics | Class II elastics |

- **Ultimate goal:** enough overjet or reverse overjet to establish a class I canine relation on the model before surgery and in the patient at operation.
- An ideal incisor overjet and overbite produces better chin-lip balance.
- In class II, class III elastics upright or retract the lower incisors and help procline the upper incisors or hold them; the reverse in class III."""),
            ("Transverse Plane: Analysis", """(`OMS Reference` [p443-p444])

- Defects are usually of **arch width**, commonly maxillary: unilateral or bilateral posterior cross bites, often with AP and vertical problems, sometimes mandibular deviation in centric occlusion.
- Treated by **buccal tipping or bodily movement** of posterior teeth.
- Decide: (1) is it **skeletal or dental**, (2) is it **relative or absolute**.
- Hold the study casts by hand in class I canine occlusion: a **relative** problem is solved by presurgical orthodontics, an **absolute** skeletal problem needs segmental maxillary osteotomy."""),
            ("Transverse Plane: Treatment", """(`OMS Reference` [p444])

- Orthodontic expansion limit: **2 to 3 mm per side (4 to 6 mm total)**, not more than a half cusp cross bite.
- Excess buccal tipping elongates the lingual cusp, which interferes with the postoperative result, with great relapse tendency.
- Isolated skeletal transverse discrepancy with no other maxillary surgery: **surgically assisted rapid palatal expansion**.
- With other maxillary problems: **multiple segment maxillary osteotomies** (**5 to 8 mm** lateral movement possible).
- Minor dental discrepancies are handled routinely; minor expansion can often be done after surgery, with no occlusal interferences left."""),
        ],
        [("Relative versus absolute discrepancy", ["Feature", "Relative", "Absolute"],
          [["Casts in class I canine", "Arches fit", "Still do not fit"], ["Treatment", "Presurgical orthodontics", "Segmental osteotomy"]])],
        "incisor diagrams of class II and class III before and after decompensation showing the overjet increasing.",
        [
            ("Class II compensation?", "Retroclined upper, proclined lower incisors"),
            ("Class III compensation?", "Proclined upper, retroclined lower incisors"),
            ("Aim of class II decompensation?", "Maximize overjet"),
            ("Aim of class III decompensation?", "Maximize reverse overjet"),
            ("Elastics in class II decompensation?", "Class III elastics"),
            ("Elastics in class III decompensation?", "Class II elastics"),
            ("Which relation must be achievable on models?", "Class I canine"),
            ("Common transverse defect?", "Maxillary arch width: posterior cross bite"),
            ("Two questions in transverse analysis?", "Skeletal or dental; relative or absolute"),
            ("Orthodontic expansion limit per side?", "2 to 3 mm"),
            ("Why not tip more?", "Lingual cusp elongates and relapse follows"),
            ("Procedure for isolated transverse deficiency?", "Surgically assisted rapid palatal expansion"),
            ("Lateral movement by segmental osteotomy?", "5 to 8 mm"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "orthog_ch26_vertical",
        "Vertical Plane Preparation, Root Paralleling and Completing the Phase",
        "12 min read",
        [
            "Do not close an anterior open bite before surgery (OMS Reference, p444).",
            "Short face deep bite: do not level the lower curve of Spee presurgically (p445).",
            "Leave at least 3-4 mm of extraction space for segmental cuts (p445).",
            "Stabilizing passive rectangular wire with lugs at least 3 weeks before surgery (p447).",
            "Wafer splint not more than 2-3 mm thick (p445).",
        ],
        "In an open bite level each segment separately; surgery, not elastics, closes the bite.",
        (
            ["Discuss presurgical orthodontic management of vertical discrepancies."],
            ["Presurgical orthodontics in anterior open bite.", "Skeletal deep overbite patterns.", "Root paralleling."],
            ["When is the curve of Spee not levelled?", "Why leave extraction space?", "When is the stabilizing wire placed?"],
        ),
        [
            ("Open Bite and VME", """(`OMS Reference` [p444-p445])

VME with anterior open bite shows a typical **step behind the maxillary canine (a rainbow curve)**: the anterior occlusal plane is higher than the posterior in the maxilla.

- **Do not** attempt to close the open bite presurgically.
- Avoid intrusive mechanics posteriorly and extrusive mechanics anteriorly (adverse relapse).
- A severe accentuated or reversed curve of Spee is treated by **segmental orthodontics**: align the anterior and two posterior segments separately, levelling each.
- Skeletal open bites are best treated by **segmental maxillary osteotomies** (differential vertical movement).
- **VME without open bite** shows compensation by over erupted anterior teeth: presurgical alignment and orthodontic **intrusion of anteriors**."""),
            ("Skeletal Deep Anterior Overbite", """(`OMS Reference` [p445])

Three types: short face, average face, long face.

| Face type | Aim | Presurgical levelling | After surgery |
|---|---|---|---|
| Short face (VMD) | Increase lower facial height | Level the maxillary arch only; do not level the lower curve of Spee | Mandibular advancement leaves lateral open bites; close by tripoding and extrusion of posterior teeth |
| Average and long face | Do not increase lower facial height | Level the curve of Spee by intruding anterior teeth | Routine detailing |"""),
            ("Root Positioning and Extraction Spaces", """(`OMS Reference` [p445])

- With premolar extraction for crowding do not use the whole space: leave **at least 3 to 4 mm** for segmental cuts without harming the periodontium.
- Judicious interproximal stripping lets the whole premolar space be used for anterior segment set back.
- Take **periapical radiographs** of the planned osteotomy site; diverge convergent roots.
- Create equal space between crowns and between roots next to the cut."""),
            ("Completing the Phase", """(`OMS Reference` [p445, p447])

- Take fresh records; duplicate the models, one for record and one for the surgeon (model surgery and occlusal wafer splint).
- Take impressions **before** fixing the stabilizing wire.
- Interocclusal wafer splints not more than **2 to 3 mm** thick; first check that class I canine and molar relation is achievable.
- Place a **stabilizing passive rectangular wire** with multiple lugs (a lug between every two teeth) **at least 3 weeks** before surgery, so that no more tooth movement occurs and the splint still fits."""),
        ],
        [("Deep bite by face type", ["Feature", "Short face", "Average or long face"],
          [["Lower curve of Spee", "Not levelled", "Levelled by intrusion"], ["Lower face height", "Increased", "Not increased"]])],
        "a maxillary arch with a step behind the canine and each segment levelled separately.",
        [
            ("Should an open bite be closed before surgery?", "No"),
            ("What is the rainbow curve?", "Step behind the maxillary canine in VME with open bite"),
            ("Which mechanics are avoided in open bite?", "Posterior intrusion and anterior extrusion"),
            ("Treatment of skeletal open bite?", "Segmental maxillary osteotomy"),
            ("Presurgical work in VME without open bite?", "Alignment and anterior intrusion"),
            ("Types of skeletal deep overbite?", "Short, average and long face"),
            ("Short face: which arch is levelled?", "Maxillary only"),
            ("What appears after advancement in short face?", "Lateral open bites"),
            ("How are they closed?", "Tripoding and posterior extrusion"),
            ("Minimum space left for segmental cuts?", "3 to 4 mm"),
            ("Radiograph used to check roots?", "Periapical"),
            ("Wafer splint thickness?", "Not more than 2 to 3 mm"),
            ("When is the stabilizing wire placed?", "At least 3 weeks before surgery"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "orthog_ch26_postsurgical",
        "Postsurgical Orthodontic Phase",
        "6 min read",
        [
            "Rest 4 to 6 weeks after surgery (OMS Reference, p447).",
            "Splint and stabilizing wires are replaced by light wires after healing is confirmed (p447).",
            "Box or rectangular light interdental elastics including canines and premolars (p447).",
            "The retention phase reorients oral musculature to prevent relapse (p447).",
        ],
        "Elastics settle the occlusion only after the surgeon has confirmed healing.",
        (
            ["Describe the objectives of postsurgical orthodontics."],
            ["Postsurgical orthodontics."],
            ["When do postsurgical orthodontics begin?", "Which elastics are used?", "Elastics for lateral open bite?"],
        ),
        [
            ("Sequence", """(`OMS Reference` [p447])

1. **4 to 6 weeks** rest to allow healing and consolidation of the osteotomy sites.
2. After the surgeon confirms healing, remove the interocclusal splint and stabilizing wires and put in **light arch wires** to let the occlusion settle.
3. Use **box or rectangular patterns of light interdental elastics**, including canines and premolars, for interdigitation.
4. In deep bite cases with lateral open bites give **vertical elastic traction** in the posterior molar region."""),
            ("Objectives", """(`OMS Reference` [p447])

- Closure of all residual spaces.
- Root paralleling at extraction sites.
- Correcting incisor torque.
- Correction of residual deep or open bite (extrusion for levelling and settling).
- Finer tooth alignment.
- Maximum interdigitation (detailing of occlusion).
- Retention phase to readapt and reorient the oral musculature and prevent relapse."""),
        ],
        [("Presurgical versus postsurgical orthodontics", ["Feature", "Presurgical", "Postsurgical"],
          [["Aim", "Decompensate, unmask", "Detail and settle occlusion"], ["Wire", "Stabilizing passive rectangular at the end", "Light arch wires"], ["Duration", "3 to 12 months", "3 to 6 months"]])],
        "a time line: surgery, 4 to 6 weeks of healing, light wires with box elastics, retention.",
        [
            ("Healing period before orthodontics resumes?", "4 to 6 weeks"),
            ("Who confirms healing?", "The surgeon"),
            ("What is removed first?", "Interocclusal splint and stabilizing wires"),
            ("What replaces them?", "Light arch wires"),
            ("Elastic pattern?", "Box or rectangular light interdental elastics"),
            ("Which teeth are included?", "Canines and premolars"),
            ("Lateral open bite in deep bite cases?", "Vertical elastics in the molar region"),
            ("Aim at extraction sites?", "Root paralleling"),
            ("Name a torque objective.", "Correct incisor torque"),
            ("Purpose of retention?", "Reorient musculature and prevent relapse"),
            ("Final occlusal aim?", "Maximum interdigitation"),
            ("Residual spaces are?", "Closed"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "orthog_ch26_model_surgery",
        "Model (Mock) Surgery, Marking the Casts and the Wafer Splint",
        "13 min read",
        [
            "Model surgery remains key: cephalometric tracings cannot give a 3D view of the dental arches (OMS Reference, p447).",
            "Reposition the anterior maxillary segment first and keep the mandibular model fixed in two-jaw surgery (p448).",
            "Base line 35 mm above the maxillary canine tips and 25 mm above the first molar cusp tips (p448).",
            "Models are mounted in class I and an acrylic wafer splint 2-3 mm is made (p448).",
        ],
        "Cut the model exactly as you will cut the patient, and never through apices or roots.",
        (
            ["Describe model surgery in orthognathic surgery: aims, protocol, marking and splint."],
            ["Model (mock) surgery.", "Hand articulation.", "Marking of casts for mock surgery."],
            ["Name the aims of model surgery.", "Where is the base line drawn?", "What is the wafer splint for?"],
        ),
        [
            ("Place and Aims", """(`OMS Reference` [p447])

Surgeons used to "eyeball" the deformity. Planning now uses cephalometrics, photo analysis, prediction tracing and computer analysis, but model surgery still holds a key place: tracings cannot reproduce a three-dimensional view of the arches, and the wafer splint made after final mock-up is the intraoperative guide.

**Aims**

1. Locate problem areas before operation.
2. Determine a feasible surgical plan.
3. Determine the direction of movement of the segments.
4. View the osteotomy sites directly.
5. Obtain measurements of the osteotomies.
6. Reduce operating time.
7. Improve accuracy of the results."""),
            ("Hand Articulation", """(`OMS Reference` [p447])

Casts are held by hand in various occlusal positions:

- to plan the presurgical orthodontics;
- to find a possible tooth mass problem;
- to ascertain transverse discrepancies;
- to find the ideal site for interdental osteotomy;
- to determine the number of segments needed for the desired occlusion."""),
            ("Preparation and Simulation", """(`OMS Reference` [p447-p448])

1. First do clinical examination, cephalometric analysis and model evaluation, make the diagnosis and a tentative plan.
2. After presurgical orthodontics, before the stabilizing wire, take fresh impressions and cast; check by hand articulation.
3. Simulate the movements; prediction tracing and model measurements should **coincide**.
4. Hand articulate the models in the new position to: (1) align the dental midline, (2) achieve maximum anterior interdigitation, (3) bring canines into Angle's class I, (4) achieve class I molar relation."""),
            ("Protocol for Mock Surgery", """(`OMS Reference` [p448])

1. Cut the model exactly as in surgery.
2. Avoid apices and root surfaces.
3. Detect problem areas: root proximity, bony interferences.
4. Note segment movements (rotation, expansion).
5. Reposition the **anterior maxillary segment first**.
6. Consider best esthetics and function, axial inclination, lip coverage and vertical relation.
7. Achieve maximum interdigitation.
8. Keep the **mandibular model fixed** in two-jaw surgery.
9. Measure and record AP, transverse and interdental changes.
10. Re-evaluate against prediction tracing measurements.
11. In facial asymmetry note the difference in intrusion between the two sides when the maxilla is moved superiorly."""),
            ("Marking Procedure", """(`OMS Reference` [p448])

| Mark | How drawn |
|---|---|
| Base line | 35 mm above the maxillary canine tips and 25 mm above the maxillary first molar cusp tips |
| Vertical reference lines (maxillary) | Parallel to the long axis at first molar, canine and between central incisors, perpendicular to the base line; extra lines for segmental surgery |
| Transverse marks | Cusp tips of both canines and central fossae of the first molars; measure intercanine and intermolar distance |
| AP marks | Hold in centric relation; extend maxillary vertical marks at first molar and canine to the mandibular teeth |
| Interdental osteotomy | Horizontal lines at root apices and alveolar crest, crossing the vertical lines on both sides of the cut |"""),
            ("Wafer Splint", """(`OMS Reference` [p448])

After the mock surgery and measurements, mount the models on a mechanical or hinge articulator in **class I canine and molar** occlusion and make an **acrylic wafer splint (2 to 3 mm)**. It guides the operation; the osteotomy cuts are modified after checking its fit."""),
        ],
        [("Prediction tracing versus model surgery", ["Feature", "Tracing", "Model surgery"],
          [["Dimension", "Two-dimensional", "Three-dimensional arches"], ["Product", "Predicted profile", "Wafer splint"]])],
        "a maxillary cast with base line, vertical reference lines at molar, canine and midline and the 35 mm and 25 mm heights.",
        [
            ("Another name for model surgery?", "Mock surgery"),
            ("What can tracings not show?", "A three-dimensional view of the arches"),
            ("Name two aims of model surgery.", "Locate problem areas and measure the osteotomies"),
            ("What is hand articulation?", "Holding casts by hand to study occlusal positions"),
            ("Which segment is moved first?", "Anterior maxillary segment"),
            ("Which model stays fixed in two-jaw surgery?", "Mandibular"),
            ("Base line height at canine?", "35 mm above the canine tip"),
            ("Base line height at first molar?", "25 mm above the cusp tips"),
            ("Transverse measurements taken?", "Intercanine and intermolar distance"),
            ("Jaw relation for AP marking?", "Centric relation"),
            ("Material and thickness of splint?", "Acrylic, 2 to 3 mm"),
            ("Occlusion used for mounting?", "Class I canine and molar"),
            ("What must tracing and model measurements do?", "Coincide"),
        ],
    ),
]
