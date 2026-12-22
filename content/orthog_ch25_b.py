# -*- coding: utf-8 -*-
"""Chapter 25, part B: diagnosis, cephalometrics, treatment planning (OMS Reference, PDF pages 425-438)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.orthog_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "orthog_ch25_planning",
        "Combined Surgical Orthodontics: Team, Timing and Treatment Planning",
        "11 min read",
        [
            "Orthodontist and oral and maxillofacial surgeon are equal partners (OMS Reference, p426).",
            "Best timing for surgery is after growth potential is over; severe psychosocial problems are the exception (p426).",
            "Goal of diagnosis: a concise problem list and a rational plan of maximum benefit (p426).",
            "Planning runs in four phases, ending with maintenance (p426).",
        ],
        "Interview the patient together: the chief complaint and expectations of the patient shape the plan.",
        (
            ["Discuss the diagnosis and treatment planning of a patient requiring orthognathic surgery."],
            ["Timing of orthognathic surgery.", "Phases of diagnosis and treatment planning."],
            ["Who are the team members?", "What is Phase IV?", "What data are collected?"],
        ),
        [
            ("Team Approach and Timing", """(`OMS Reference` [p425-p426])

- Orthodontist and oral and maxillofacial surgeon are **equal partners**.
- The treatment targets **adults**, so total treatment time matters and should be minimized.
- **Timing:** best after growth potential is over. Surgery can be undertaken in an actively growing patient only when there are **severe psychosocial problems**, with a warning that **resurgery** may be needed later.
- A team conference with proper communication avoids frustration and disappointing results."""),
            ("Diagnosis and Patient Conference", """(`OMS Reference` [p426])

- Both specialists take equal interest; ideally both **interview the patient together**.
- Consider the patient's **expectations and chief complaint**.
- After the plan is decided hold a patient conference with both members.
- Discuss all details of the plan and the **time and cost** of the whole treatment; settle questions and doubts of patient and relatives at the onset.

**Goals of the diagnostic process**

- Produce a concise list of the patient's problems.
- Synthesize the treatment possibilities into a rational plan that gives maximum benefit to the patient."""),
            ("Phases (Table 25.9)", """(`OMS Reference` [p426])

| Phase | Contents |
|---|---|
| I | Assemble the database; synthesize the problem list; diagnosis; team conference |
| II | Interdisciplinary problem list; dentofacial problems in order of priority; possible solutions; tentative treatment plan; patient and team conference; definitive plan |
| III | Preparatory therapy (endodontic, periodontics, prosthetics etc.); definitive orthodontic and surgical treatment; continuous team monitoring, re-evaluation, interaction, modifying the therapy |
| IV | Maintenance |"""),
            ("Collecting Patient Data", """(`OMS Reference` [p426])

- **Personal data:** name, age, sex, race, body type, occupation, hair, habits, physical fitness, allergies, systemic diseases, airway obstruction problems, previous surgeries.
- **Facial esthetic analysis:** frontal and profile.
- **Lateral cephalometric analysis:** soft tissue, dental, skeletal.
- **Occlusal and model analysis:** dental arch form and length, alignment and symmetry, occlusion, tooth mass relation.
- **Final treatment plan:** presurgical orthodontics, surgery plan, postsurgical orthodontics, maintenance."""),
            ("Traditional Planning (Table 25.16)", """(`OMS Reference` [p435])

1. Detailed preoperative quantitative clinical analysis.
2. Standard facial photography.
3. Radiographic and cephalometric tracing and analysis.
4. Dental cast preparation.
5. Articulator mounted models and face bow transfer.
6. Model or mock surgery (next chapter).
7. Construction of occlusal intermediate splint and final splint (next chapter).

**Its drawbacks:** time consuming and laborious, risk of error at every manual step, 2D data gives limited understanding of a 3D deformity, and large documentation space; yet it has stood the test of time."""),
        ],
        [("Traditional versus virtual planning", ["Feature", "Traditional", "Virtual"],
          [["Data", "2D radiographs and casts", "3D CBCT with software"], ["Work", "Manual, laborious, error at each step", "Simulated; CAD/CAM splint"],
           ["Storage", "Large space", "Online"]])],
        "a four step flow of Phase I to Phase IV with the main job of each phase.",
        [
            ("Who are the equal partners?", "Orthodontist and oral and maxillofacial surgeon"),
            ("Best timing for surgery?", "After growth is over"),
            ("When may surgery be done in a growing patient?", "Severe psychosocial problems"),
            ("What warning goes with early surgery?", "Resurgery may be needed"),
            ("First goal of diagnosis?", "A concise problem list"),
            ("What happens in Phase I?", "Database, problem list, diagnosis, team conference"),
            ("Where is the definitive plan made?", "Phase II"),
            ("What is Phase III?", "Preparatory therapy, orthodontic and surgical treatment, monitoring"),
            ("What is Phase IV?", "Maintenance"),
            ("Name a factor discussed with the patient.", "Time and cost of the whole treatment"),
            ("Which data is used for lateral analysis?", "Soft tissue, dental and skeletal cephalometrics"),
            ("Main limit of traditional planning?", "2D data and manual error"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "orthog_ch25_esthetics",
        "Facial Esthetic Analysis: Frontal, Profile, Oral and Model Evaluation",
        "15 min read",
        [
            "The face is divided into equal thirds: hairline to glabella, glabella to subnasale, subnasale to soft tissue menton (OMS Reference, p427).",
            "Intercanthal 32 +/- 3 mm; interpupillary 65 +/- 3 mm (p427).",
            "Upper lip length 22 +/- 2 mm (male), 20 +/- 2 mm (female); incisor show at rest 2.5 +/- 1.5 mm (p427).",
            "Nasolabial angle 100-110 degrees in males and 110-120 in females (p428).",
            "Lip incompetence 0-3 mm; smile shows no more than 1-2 mm of gingiva (p427).",
        ],
        "Measure with the head in natural position, teeth in centric and lips relaxed, or the numbers mean nothing.",
        (
            ["Describe the clinical facial esthetic analysis of a patient for orthognathic surgery."],
            ["Frontal view analysis.", "Profile analysis.", "Five major esthetic masses of the face."],
            ["Normal intercanthal distance?", "Normal nasolabial angle?", "Normal upper lip length?"],
        ),
        [
            ("Position of the Patient", """(`OMS Reference` [p426-p427])

The patient sits upright at the eye level of the clinician.

- Pupillary plane parallel to the floor.
- Plane of the ears parallel to the floor.
- **Clinical Frankfort Horizontal Plane** (tragus of the ear to the bony infraorbital rim) parallel to the floor; this is a natural head position and standardizes measurements throughout treatment.
- Teeth in **centric position** (tip of the tongue touched to the most posterior part of the palate and the teeth closed).
- **Lips relaxed**, to evaluate tooth to lip measurement, tooth and gum display, lip incompetence and chin position.
- Looking straight and steady; frontal and profile photographs can be taken in this position."""),
            ("Facial Thirds", """(`OMS Reference` [p427])

| Third | From | To |
|---|---|---|
| Upper | Hairline | Glabella |
| Middle | Glabella | Subnasale |
| Lower | Subnasale | Soft tissue menton |

- The lower third divides again: subnasale to upper lip stomion **one-third**; lower lip stomion to soft tissue menton **two-thirds**.
- Normal proportions are equal thirds, in frontal and profile views.
- Most orthognathic surgery changes the **lower third**, so preoperative measurements are taken in both views."""),
            ("Frontal View Analysis", """(`OMS Reference` [p427]; Larry Wolford and Fields recommend evaluating 14 anatomic relationships)

- Forehead, eyes, orbits and nose: symmetry, size, deformity.
- Intercanthal distance **32 +/- 3 mm**.
- Interpupillary distance **65 +/- 3 mm**.
- Intercanthal distance, alar base width and palpebral fissure width should all be equal.
- Nasal dorsum width = **one-half** the intercanthal distance; nasal lobule width = **two-thirds** of it.
- A vertical line through the medial canthus, perpendicular to the pupillary plane, should fall on the alar base **+/- 2 mm**.
- Upper lip length (subnasale to upper lip stomion) **22 +/- 2 mm** in males, **20 +/- 2 mm** in females.
- Upper tooth to lip: **2.5 +/- 1.5 mm** of incisal edge exposed with lips in repose.
- Facial, nasal, lip, dental and chin midlines congruent; face reasonably symmetric vertically and transversely.
- Lip incompetence measured from upper to lower lip stomion, lips in repose and teeth in centric (**0 to 3 mm**).
- Smile line: upper lip vermilion at the cervicogingival margin with no more than **1 to 2 mm** of gingiva; ask for a full smile to detect a "gummy smile".
- Glabella to subnasale : subnasale to menton = **1:1**, if upper lip length is normal.
- Upper lip length = one-third of the lower facial third.
- Lower eyelid level with or slightly above the lowest part of the iris."""),
            ("Profile Analysis", """(`OMS Reference` [p427-p428])

Helps to find vertical and anteroposterior problems. The profile is **straight, convex or concave**.

| Measurement | How formed | Norm | Meaning |
|---|---|---|---|
| Facial contour angle | Upper facial contour plane with the upward extension of the lower facial contour plane | 8 to 11 degrees | Concavity or convexity; negative if the angle is anterior to the upper plane |
| Nasolabial angle | At subnasale: tangent to the base of the nose and line from upper lip | 100 to 110 (male), 110 to 120 (female) | Large angle: convex face, usually recessive chin |
| Lip position | Ahead of the lower facial contour plane | Upper lip 3.5 mm, lower lip 2.2 mm | Lip protrusion |
| Lower lip, chin-throat angle | Lower lip to soft tissue pogonion with tangent below the mandibular body | 110 +/- 8 degrees | Large: recessive chin; low: excessive chin |
| Chin to throat length | Angle of throat to soft tissue menton | 51 +/- 6 mm | Increased: mandibular prognathism, concave face, acute chin-throat angle |

Other vertical proportions are as in the frontal analysis."""),
            ("Five Esthetic Masses and Presurgical Data", """(`OMS Reference` [p428], Tables 25.10 and 25.11)

| Mass | What is evaluated (norm as printed) |
|---|---|
| Forehead | Nasofrontal angle |
| Eyes | Interpupillary 6.5 mm, intercanthal 3.5 mm, outercanthal 9.8 mm |
| Nose | Length, width, projection, nasolabial angle (90 to 120 degrees) |
| Lips | Length, width, procumbency, recumbency, interlabial gap (3 mm) |
| Chin | Mentolabial sulcus, lip-chin complex contour, prominence, deficiency |

**Source note (extra):** Table 25.10 prints the eye distances in mm; by the text on p427 (32 and 65 mm) these figures are evidently centimetres. Quote 32 +/- 3 mm and 65 +/- 3 mm.

**Presurgical data (Table 25.11)**

| Personal data | Frontal and profile view | Dental data |
|---|---|---|
| Name, age, sex, race, body type, hair, occupation, habits | Symmetry, proportion, five major esthetic masses (forehead, eyes, nose, lips, chin) | Arch form, alignment, symmetry, tooth mass relation, crowding, spacing, overjet, overbite, anterior and posterior cross bite, edge to edge bite, open bite |"""),
            ("Oral Examination and Model Analysis", """(`OMS Reference` [p428])

**Oral examination**

- Basic occlusal relationship (class I, II, III); anterior overbite or open bite; anterior overjet and cross bites.
- Health of the dentition; tooth size discrepancies; curve of Wilson; curve of Spee.
- Crowding or spacing; missing, carious, non-salvageable teeth; periodontal evaluation.
- Transverse, vertical or anteroposterior discrepancies; functional tongue abnormalities; attrition (loss of vertical dimension); TMJ function.

**Dental model analysis**, as in orthodontics: arch length, tooth size, tooth position, arch width, curve of occlusion, cuspid-molar relationship, tooth-arch symmetry.

Clinical assessment, model evaluation and cephalometric analysis together establish an accurate diagnosis."""),
        ],
        [("Frontal norms at a glance", ["Measure", "Norm"],
          [["Intercanthal distance", "32 +/- 3 mm"], ["Interpupillary distance", "65 +/- 3 mm"], ["Upper lip length", "22 (M), 20 (F) +/- 2 mm"],
           ["Incisor show at rest", "2.5 +/- 1.5 mm"], ["Lip incompetence", "0 to 3 mm"], ["Gingiva on smile", "1 to 2 mm"]])],
        "a front face divided into equal thirds with the lower third split one-third to two-thirds, and the intercanthal and interpupillary distances marked.",
        [
            ("Boundaries of the middle third?", "Glabella to subnasale"),
            ("How is the lower third subdivided?", "Upper lip one-third, lower lip to chin two-thirds"),
            ("Normal intercanthal distance?", "32 +/- 3 mm"),
            ("Normal interpupillary distance?", "65 +/- 3 mm"),
            ("Upper lip length in males?", "22 +/- 2 mm"),
            ("Upper lip length in females?", "20 +/- 2 mm"),
            ("Normal incisor exposure at rest?", "2.5 +/- 1.5 mm"),
            ("Acceptable gingival display on smile?", "Not more than 1 to 2 mm"),
            ("Normal facial contour angle?", "8 to 11 degrees"),
            ("Normal nasolabial angle in males?", "100 to 110 degrees"),
            ("Lower lip chin-throat angle?", "110 +/- 8 degrees"),
            ("Chin to throat length?", "51 +/- 6 mm"),
            ("How far should the upper lip protrude?", "3.5 mm ahead of the lower facial contour plane"),
            ("Which curves are examined?", "Curve of Wilson and curve of Spee"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "orthog_ch25_cephalometry",
        "Cephalometric Analysis: Landmarks, Prediction Tracing, PA View and NHP",
        "13 min read",
        [
            "Lateral cephalometry is a two-dimensional diagnostic aid (OMS Reference, p428).",
            "Film in natural head position, midsagittal plane parallel to the film, lips in repose, teeth in centric (p429).",
            "PA cephalogram mainly assesses facial asymmetry (p430).",
            "NHP cephalogram differs by at least one or two degrees from Frankfort positioning (p433).",
        ],
        "For asymmetry ask for a posteroanterior cephalogram; the lateral film cannot show it.",
        (
            ["Discuss the role of cephalometrics in the diagnosis and planning of orthognathic surgery."],
            ["Soft tissue cephalometric landmarks.", "Cephalometric prediction tracing.", "Natural head position."],
            ["Define soft tissue pogonion.", "Who proved the value of cephalometrics (1964)?", "Use of PA cephalogram?"],
        ),
        [
            ("Value of Cephalometrics", """(`OMS Reference` [p428-p429]; Salzman, 1964)

1. Establishing two-dimensional relationships of craniofacial components.
2. Classifying skeletal and dental abnormalities with respect to cranial base, skeletal pattern, inter and intra-arch relationships and soft tissue profile.
3. Analyzing growth and development responsible for the dentofacial pattern (cranial base configuration, congenital abnormalities, pathology, facial asymmetry).
4. Planning orthodontic and surgical treatment.
5. Analyzing changes after treatment, effectiveness of treatment modalities and of retention.
6. Determining dentofacial growth changes after treatment.
7. Predicting hard and soft tissue contours before treatment."""),
            ("Taking the Film", """(`OMS Reference` [p429])

- Patient in the cephalometer with the head in **natural head position**.
- Sagittal plane of the head **parallel with the film**.
- **Lips in repose**, teeth in **centric occlusion**.
- Soft tissues must be reproduced without sacrificing osseous detail."""),
            ("Soft Tissue Landmarks", """(`OMS Reference` [p429])

| Landmark | Definition | Use |
|---|---|---|
| Glabella | The most prominent point of the forehead | Upper end of upper facial contour plane |
| Soft tissue nasion | The deepest point of the bridge of the nose | Upper profile reference |
| Subnasale | The point at which the base of the nose merges with the upper cutaneous lip | Nasolabial angle; splits middle and lower thirds |
| Labiale superius | The median point of the upper margin of the upper membranous lip | Upper lip position |
| Labiale inferius | The median point of the lower margin of the lower membranous lip | Lower lip position |
| Soft tissue pogonion | The foremost point on the soft tissue chin in the midsagittal plane | Lower facial contour plane |
| Soft tissue menton | The lowermost point on the soft tissue chin in the sagittal plane | Lower facial height; chin-throat length |
| Angle of throat | Intersection of the horizontal and vertical tangents to the profile of the soft tissue throat | Chin-throat length |

- **Upper facial contour plane:** between glabella and subnasale.
- **Lower facial contour plane:** between subnasale and soft tissue pogonion.

The "Use" column is a study aid drawn from the profile analysis."""),
            ("Prediction Tracing", """(`OMS Reference` [p429-p430])

- **Ricketts (1957)** stressed predicting the facial profile from facial growth and pattern.
- **Fish and Epker (1980)** predicted the profile after surgical orthodontic correction by moving the maxilla and/or mandible with a single acetate sheet over the original pretreatment tracing.
- **Bell, Profitt and White (1980)** used templates to double check model surgery, predict bony relations not seen on casts and predict soft tissue changes.

**Advantages**

- Simple and accurate prediction of the results.
- Quantifies the surgical movements needed.
- Accurately predicts the resultant facial profile.
- Visual aid with a single overlay.
- Can be compared with actual postsurgical tracings to re-evaluate results."""),
            ("Posteroanterior Cephalometric Analysis", """(`OMS Reference` [p430])

Used mainly to assess **asymmetry** of the facial skeleton.

1. A vertical line joining the midline of nose, chin and dental arch: the **midsagittal line**.
2. A second vertical line through the **zygomatic arch** on each side.
3. A third vertical line through the **angle of the mandible** on each side.

Horizontal lines along the zygomatic, occlusal, infraorbital and lower mandibular border planes show deviation from the horizontal; measurements are compared with the normal side."""),
            ("Natural Head Position", """(`OMS Reference` [p433])

- NHP is reliable in Caucasian and non-Caucasian races and has greater clinical application than Frankfort positioning.
- An NHP cephalogram of a patient with dentofacial deformity differs by at least **one or two degrees** from the traditional Frankfort method, which can be diagnostically significant.

**Technique**

1. The patient looks straight ahead into a mirror, relaxed, head in its natural position.
2. Ear rods and orbital pointer are **lightly** contacted to the skin to secure the position.
3. Check the pupil is in the middle of the eye, teeth in occlusion, lips in repose.
4. Expose the film. The whole procedure takes not more than **5 minutes**."""),
        ],
        [("Lateral versus PA cephalogram", ["Feature", "Lateral", "Posteroanterior"],
          [["Main use", "Anteroposterior and vertical relations, profile", "Facial asymmetry"], ["Lines", "Contour and reference planes", "Midsagittal and side verticals, horizontals"]])],
        "a soft tissue profile with glabella, nasion, subnasale, labiale superius and inferius, pogonion, menton and the two facial contour planes.",
        [
            ("Is cephalometry 2D or 3D?", "Two-dimensional"),
            ("Who showed its clinical and research value in 1964?", "Salzman"),
            ("Head position for the film?", "Natural head position"),
            ("Relation of sagittal plane to film?", "Parallel"),
            ("Define glabella.", "The most prominent point of the forehead"),
            ("Define subnasale.", "Point where the base of the nose merges with the upper cutaneous lip"),
            ("Define soft tissue pogonion.", "Foremost point on the soft tissue chin in the midsagittal plane"),
            ("Upper facial contour plane?", "Glabella to subnasale"),
            ("Lower facial contour plane?", "Subnasale to soft tissue pogonion"),
            ("Who used a single acetate overlay?", "Fish and Epker, 1980"),
            ("Main use of PA cephalogram?", "Assessing asymmetry"),
            ("How long does the NHP procedure take?", "Not more than 5 minutes"),
            ("How much does NHP differ from Frankfort positioning?", "At least one or two degrees"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "orthog_ch25_quickceph",
        "The Quick Ceph 10 Measurement Analysis: Points, Norms and Meaning",
        "16 min read",
        [
            "Ten measurements: seven skeletal, one soft tissue, two dental (OMS Reference, p431-p432).",
            "Indian norms: SNA 81.5, SNB 79, ANB 2.5, SN/MP 31.3, nasolabial 103 degrees (p431).",
            "Jarabak ratio 65%: lower means clockwise, higher means anticlockwise rotation (p432).",
            "Wit's: 0 mm in females, -1 mm in males; more reliable than SNA and SNB (p432).",
        ],
        "Learn each measurement with what a high and a low value mean; examiners ask the interpretation, not only the norm.",
        (
            ["Describe the 10 measurement cephalometric analysis used in orthognathic surgery."],
            ["ANB angle and Wit's appraisal.", "Jarabak ratio.", "Cephalometric points and planes."],
            ["Define point A.", "Define gonion.", "Indian norm of SNA?"],
        ),
        [
            ("Background", """(`OMS Reference` [p431])

- Proper pretreatment assessment can make the difference between success and failure.
- Useful information is often hidden among many analyses: Down's, Steiner's, Tweed's, Jarabak's, Ricketts' and others; cephalometry was invented by Broadbent.
- The **Quick Ceph** "10" measurement analysis gives a fast diagnostic, treatment and follow up assessment with easily traced points; colour coded tracing helps patients understand.
- Norms are given for Caucasian and Indian races; Indian norms were published by the Indian Orthodontic Society in 1990."""),
            ("Points and Planes (Table 25.12)", """(`OMS Reference` [p431])

| Point or plane | Definition |
|---|---|
| Nasion (N) | The anterior most point on the nasofrontal suture |
| Anterior nasal spine (ANS) | The anterior tip of the sharp bony process of the maxilla near the nasal opening |
| Sella (S) | The center of the pituitary fossa |
| Gonion (Go) | A point on the curvature of the mandible derived by bisecting the angle formed by the lines joining tangents to the posterior border of the ramus and the lower border of the mandible |
| Menton (Me) | The lowest point on the mandibular symphysis |
| Pogonion (Pg) | The most anterior point on the mandibular protuberance or the symphysis |
| Posterior nasal spine (PNS) | The most posterior projection of the palatine bones |
| Point A | The deepest point in the concavity of the maxilla between the ANS and the maxillary alveolar process |
| Point B | The deepest point in the concavity of the mandible between the pogonion and the mandibular alveolar process |
| Subnasale (Sn) | The point at which the base of the nose (columella) meets the upper lip tangent |
| Mandibular plane (MP) | A line drawn tangent to the lower border of the mandible |
| SN plane | The plane formed by the line joining the center of the sella with the nasion |
| True vertical line (TV) | The line drawn and dropped vertically through the nasion |
| True horizontal line (TH) | The line drawn perpendicular to the true vertical line |
| Occlusal plane (OP) | A line through the region of the overlapping cusps of the premolars and molars |"""),
            ("Norms (Table 25.13)", """(`OMS Reference` [p431])

| No. | Measurement | Indian | Caucasian |
|---|---|---|---|
| 1 | SNA | 81.5 degrees | 82 degrees |
| 2 | SNB | 79 degrees | 80 degrees |
| 3 | ANB | 2.5 degrees | 2 degrees |
| 4 | Posterior / anterior face height (Jarabak ratio) | 65% | 65% |
| 5 | SN/MP | 31.3 degrees | 32 degrees |
| 6 | Wit's | 0 mm female, -1 mm male | 0 mm female, -1 mm male |
| 7 | Chin angle | 87.5 degrees | 87.5 degrees |
| 8 | Nasolabial angle | 103 degrees | 110 degrees |
| 9 | IMPA and upper incisor to SN | 100, 108 degrees | 95, 104 degrees |
| 10 | Upper to lower incisor (interincisal) | 122 degrees | 131 degrees |"""),
            ("Skeletal Interpretation", """(`OMS Reference` [p432], Table 25.14)

- **SNA (norm 82):** maxilla protrusive or retrusive, and whether in good vertical position.
- **SNB (norm 80):** less than 80 retrusive mandible; more than 80 protrusive.
- **ANB (norm 2):** skeletal base discrepancy. Large value (8) = maxillary skeletal protrusion; small value (0) = mild mandibular prognathism; large negative value (-5) = true mandibular prognathism.
- **Jarabak ratio (norm 65%):** vertical norms N-ANS 40 mm, ANS-Me (printed as 2 mm), S-PNS 32 mm, PNS-MP 55 mm. N-ANS and ANS-Me show anterior upper and lower height; S-PNS and PNS-MP show posterior upper and lower height; deviations suggest VME or VMD. Ratio **55 to 65%**: backward (clockwise) rotation of the mandible, increased anterior height, skeletal open bite. Ratio **65 to 80%**: forward (anticlockwise) rotation, increased posterior height, skeletal deep bite.
- **SN/MP (norm 31.3):** more than 32 degrees confirms skeletal open bite, less than 32 skeletal deep bite; both warrant surgery.
- **Wit's appraisal:** perpendiculars from points A and B to the occlusal plane give AO and BO. In females AO and BO coincide (0 mm); in males BO is 1 mm ahead of AO (-1 mm). It measures the anteroposterior jaw discrepancy and is **more reliable than SNA and SNB**. Skeletal class II may read **+8 mm or more**, true class III **-12 mm or more**.
- **Chin angle (norm 87.5):** between the nasion-pogonion line (NPg) and the true horizontal; a very reliable measure of chin prominence or deficiency.

**Source note (extra):** ANS-Me is printed as "2 mm" in Table 25.14; the case evaluation on p434 gives 62 mm."""),
            ("Soft Tissue and Dental Interpretation", """(`OMS Reference` [p432])

- **Nasolabial angle (norm 103 +/- 5):** tangent to the columella and upper lip tangent; aids maxillary planning. Acute (96 or less, as in class II): reposition the maxilla **posteriorly**. Obtuse (114 or more, as in class III): reposition it **anteriorly**. A corrected angle of 90 to 110 degrees gives stable lip support.
- **IMPA (norm 90 +/- 5):** long axis of the lower incisor to the mandibular plane. The source states that values less than 90 indicate mandibular incisor protrusion.
- **Upper incisor to SN (norm 104 +/- 5):** 110 or more = upper incisor protrusion; less than 95 = retrusion.
- **Interincisal angle (norm 131):** less than 115 = upper and lower incisor protrusion; more than 150 = retrusion. A corrected angle locks the occlusion and adds stability.

Dental values are brought to normal by orthodontic finishing.

**Source note (extra):** conventionally a **low** IMPA means retroclined (not protrusive) lower incisors. Table 25.13 also prints different IMPA norms (100 Indian, 95 Caucasian) from the 90 +/- 5 used here."""),
        ],
        [("Jarabak ratio", ["Ratio", "Rotation", "Result"],
          [["55 to 65%", "Backward, clockwise", "Long anterior height, open bite"], ["65 to 80%", "Forward, anticlockwise", "Long posterior height, deep bite"]])],
        "a lateral tracing with sella, nasion, points A and B, pogonion, menton, gonion, the SN and mandibular planes and the angles SNA, SNB and ANB.",
        [
            ("Define sella.", "Center of the pituitary fossa"),
            ("Define nasion.", "Anterior most point on the nasofrontal suture"),
            ("Define point A.", "Deepest point in the maxillary concavity between ANS and alveolar process"),
            ("Define point B.", "Deepest point in the mandibular concavity between pogonion and alveolar process"),
            ("Define menton.", "Lowest point on the mandibular symphysis"),
            ("Indian norm for SNA and SNB?", "81.5 and 79 degrees"),
            ("What does ANB of -5 indicate?", "True mandibular prognathism"),
            ("Jarabak ratio norm?", "65%"),
            ("SN/MP above 32 degrees means?", "Skeletal open bite"),
            ("Wit's norm in males?", "-1 mm"),
            ("Which is more reliable, Wit's or SNA and SNB?", "Wit's appraisal"),
            ("Acute nasolabial angle: which maxillary move?", "Posterior repositioning"),
            ("Normal interincisal angle?", "131 degrees (Caucasian)"),
            ("Chin angle norm?", "87.5 degrees"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "orthog_ch25_case",
        "Case Evaluation and Final Treatment Plan with the 10 Measurements",
        "10 min read",
        [
            "Case: 30-year-old Indian man with a protrusive lower jaw and reverse bite (OMS Reference, p433).",
            "ANB -5 degrees and Wit's -10 mm confirm true mandibular prognathism (p433-p434).",
            "Plan: presurgical orthodontics, Le Fort I with sagittal split set-back, then postsurgical orthodontics and retention (p434-p435).",
            "Chin angle 88.5 degrees is normal, so no genioplasty (p434).",
        ],
        "Work down the ten measurements in order and end each with a surgical or orthodontic decision.",
        (
            ["Given cephalometric values of a patient with mandibular prognathism, discuss the interpretation and the treatment plan."],
            ["Phases of the final treatment plan."],
            ["Which finding rules out genioplasty?", "Why is maxillary advancement needed here?", "Why presurgical orthodontics?"],
        ),
        [
            ("Presentation", """(`OMS Reference` [p433])

A 30-year-old Indian male complains of a "protrusive lower jaw" and that his teeth and jaws bite in the "reverse way" compared with his family. A lateral cephalogram is taken in natural head position and analysed with Indian norms."""),
            ("Measurements (Table 25.15)", """(`OMS Reference` [p433-p434])

| Measurement | Norm | Patient | Interpretation |
|---|---|---|---|
| SNA | 81.5 | 88 | Read with SNB |
| SNB | 79 | 93 | Mandible forward |
| ANB | 2.5 | -5 | True mandibular prognathism |
| N-ANS | 40 mm | 55 mm | Excess anterior upper facial height |
| ANS-Me | 62 mm | 68 mm | Excess anterior lower facial height |
| Total anterior height | 102 +/- 5 mm | 123 mm | Excessive |
| S-PNS | 32 +/- 5 mm | 55 mm | Excess posterior upper height |
| PNS-MP | 55 mm | 33 mm | Reduced posterior lower height |
| Total posterior height | 87 +/- 5 mm | 88 mm | Normal |
| Jarabak ratio | 65% | 71.5% | Anticlockwise rotation with deep bite |
| SN/MP | 31.3 | 28 | Skeletal deep bite |
| Wit's (male) | -1 mm | -10 mm | Surgical correction of 9 mm |
| Chin angle | 87.5 | 88.5 | Normal: no genioplasty |
| Nasolabial angle | 110 +/- 5 | 135 | Move maxilla superiorly and anteriorly for lip support |
| IMPA | 90 | 87 | Lower incisors retrusive |
| Upper incisor to SN | 104 | 124 | Upper incisors protrusive |
| Interincisal | 131 | 123 | Incisor procumbency; correct to avoid relapse |

Posterior lower facial height could be increased and posterior upper height decreased in balance by Le Fort I osteotomy with mandibular push-back and clockwise rotation."""),
            ("Final Treatment Plan", """(`OMS Reference` [p434-p435])

1. **Phase I:** presurgical orthodontic correction of upper and lower incisor inclinations to their skeletal bases.
2. **Phase II:** superior and forward repositioning of the maxilla by **Le Fort I osteotomy** with simultaneous mandibular push-back by **sagittal split osteotomy** and clockwise rotation of the mandible. Maxillary superior repositioning **8 to 10 mm**, anterior **4 mm**; mandibular push-back about **5 mm**.
3. **Phase III:** postsurgical orthodontic detailing of the occlusion followed by retention.

**Conclusion of the chapter:** the analysis can assess and diagnose orthognathic problems when combined with good clinical judgment."""),
        ],
        [("Three phases of the plan", ["Phase", "Work"],
          [["I", "Presurgical orthodontics"], ["II", "Le Fort I up and forward; sagittal split set-back"], ["III", "Postsurgical detailing and retention"]])],
        "a profile with arrows showing the maxilla moved up and forward and the mandible set back and rotated clockwise, with the millimetres.",
        [
            ("Chief complaint in the case?", "Protrusive lower jaw with reverse bite"),
            ("Patient's ANB?", "-5 degrees"),
            ("Patient's Wit's reading?", "-10 mm"),
            ("Jarabak ratio of the patient?", "71.5%"),
            ("What does SN/MP of 28 mean?", "Skeletal deep bite"),
            ("Why no genioplasty?", "Chin angle 88.5 is near the norm of 87.5"),
            ("Which maxillary operation is planned?", "Le Fort I osteotomy"),
            ("Which mandibular operation?", "Sagittal split osteotomy"),
            ("Maxillary movements planned?", "8 to 10 mm superior and 4 mm anterior"),
            ("Mandibular push-back?", "About 5 mm"),
            ("What is done first?", "Presurgical orthodontics"),
            ("What follows surgery?", "Orthodontic detailing and retention"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "orthog_ch25_vsp",
        "Virtual Surgical Planning and CAD/CAM Splints",
        "9 min read",
        [
            "VSP is three-dimensional planning using CBCT and computer software (OMS Reference, p435).",
            "Needs a 3D DICOM dataset, virtual models and optional facial photographs, with intraoral scan or electronic models (p435).",
            "Software shows bony interferences in millimetres and condylar rotation (p436).",
            "Stereolithographic splints replace mock surgery and laboratory splint making (p436).",
        ],
        "The planning model is only as good as the condyle-fossa relationship recorded in centric.",
        (
            ["Discuss the recent advances in treatment planning of orthognathic surgery."],
            ["Virtual surgical planning.", "Advantages of VSP.", "CAD/CAM occlusal splint."],
            ["What does DICOM stand for?", "Name a planning software.", "What camera captures 3D facial photographs?"],
        ),
        [
            ("Concept and Requirements", """(`OMS Reference` [p435])

- Three-dimensional planning using **cone beam computed tomography (CBCT)** and computer software, known as **virtual surgical planning (VSP)**.
- A virtual environment visualizes craniofacial anatomy in 3D; simplified VSP is rapidly replacing traditional planning and model surgery.
- Software provides **3D DICOM** (Digital Imaging and Communication in Medicine) data of the whole craniofacial complex, animates skeletal and facial changes in real time and outputs a precise surgical guide.
- **Requirements:** 3D DICOM dataset, virtual models, optional facial photographs, combined with intraoral scan or electronic models for accurate virtual model surgery."""),
            ("Steps", """(`OMS Reference` [p435-p437])

1. **Acquiring a 3D digital copy of the patient:** a 3D stereophotogrammetric camera photographs the face; image fusion registers it on the CBCT to give a photorealistic 3D dataset at relatively low radiation dose. CBCT data are exported as DICOM of skeletal and dental structures with textured skin, in natural head position.
2. **Computer aided 3D planning software:** several are available; **Dolphin Imaging (USA)** is one of the most used. Images are enhanced and segmented, landmarks plotted on 3D skull models, 3D cephalometric analysis done, teeth and vital structures measured; the diagnosis is shared with patient, team and residents.
3. **Virtual surgery:** on 3D virtual models following the segmentation wizard; shows movements of segments, bony obstructions and overlaps and vital structures; different plans are compared, the best chosen, simulations discussed and animations stored.
4. **Interference and condyle check:** overlaps are shown with values in millimetres to guide bone removal; preoperative assessment of rotation and translation in 3D reduces risks, surprises and operating time; shows how the condyle rotates when the segment is mobilized. The **condyle-fossa relationship in centric** is very important.
5. **Soft tissue simulation:** soft tissue changes follow hard tissue changes, so both are predicted; useful for communication and for comparing with the actual result.
6. **3D splint fabrication (CAD/CAM, 3D printer):** customized stereolithographic occlusal splint for intraoperative positioning of the jaws; replaces time consuming mock surgery and laboratory splint making and gives accurate splints in a fraction of the time."""),
            ("Advantages of VSP", """(`OMS Reference` [p437])

1. High precision 3D surface models and dynamic cephalometry for diagnosing skeletal discrepancy and evaluating growth and long term stability.
2. Greater predictability and precision, especially in complex deformity.
3. Simplifies choice of the optimum plan.
4. Semiautomatic mirroring in facial asymmetry.
5. Presurgical prediction of jaw movements with interactive bone cutting and segment repositioning.
6. Visualizes and predicts soft and hard tissue change; a motivational tool.
7. Predicts achievable balance of function and esthetics.
8. Training module for residents.
9. Stored online, saving space.
10. Viewed in different locations.
11. Assesses intraoperative difficulties.
12. Accurate CAD/CAM splints obtained easily."""),
        ],
        [("Model surgery versus virtual surgery", ["Feature", "Model surgery", "Virtual surgery"],
          [["Splint", "Made in the laboratory", "3D printed (CAD/CAM)"], ["Interferences", "Hard to see", "Shown in millimetres"]])],
        "a flow from CBCT and 3D photograph to image fusion, virtual osteotomy, soft tissue simulation and printed splint.",
        [
            ("What imaging is VSP built on?", "CBCT"),
            ("Full form of DICOM?", "Digital Imaging and Communication in Medicine"),
            ("Name a planning software.", "Dolphin Imaging"),
            ("Which camera takes the 3D face photograph?", "3D stereophotogrammetric camera"),
            ("What is image fusion?", "Registration of 3D photographs on CBCT"),
            ("How are interferences shown?", "As values in millimetres"),
            ("Which relationship matters throughout planning?", "Condyle-fossa relationship in centric"),
            ("How is the splint made?", "CAD/CAM stereolithographic 3D printing"),
            ("What does it replace?", "Mock surgery and laboratory splint making"),
            ("Advantage in asymmetry?", "Semiautomatic mirroring"),
            ("Is soft tissue change predictable?", "Yes, by soft tissue simulation"),
            ("Effect on operating time?", "Reduces it"),
        ],
    ),
]
