# -*- coding: utf-8 -*-
"""Chapter 25, part A: dentofacial deformities and their types (OMS Reference, PDF pages 417-425)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.orthog_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "orthog_ch25_deformity",
        "Dentofacial Deformity: Definition, Types and Treatment Options",
        "13 min read",
        [
            "Dentofacial deformity: deviation from normal facial proportions and dental relationships severe enough to bring about esthetic, functional and psychological problems (OMS Reference, p417).",
            "They affect 20% of the population; 5% have major severe skeletal deformities (p417).",
            "Study them in all three planes of space: anteroposterior, vertical and transverse (p417-p418).",
            "Three options: growth modification, orthodontic camouflage and orthognathic surgery (p425).",
            "Orthognathic surgery corrects a severe skeletal discrepancy after growth has ceased (p425).",
        ],
        "Mild deformities can be treated by orthodontic tooth movement alone; severe skeletal deformities need growth modification, camouflage or surgery according to growth and severity.",
        (
            ["Define dentofacial deformity. Classify skeletal dentofacial deformities and discuss the treatment options."],
            ["Treatment options for dentofacial deformity.", "Orthodontic camouflage."],
            ["Define dentofacial deformity.", "What proportion of the population is affected?", "Name the problems caused by severe deformities."],
        ),
        [
            ("Definition and Epidemiology", """(`OMS Reference` [p417])

**Dentofacial deformity**, word for word: "the deviation from normal facial proportions and dental relationships that are severe enough to bring about esthetic and functional as well as psychological problems".

- Variations in facial proportions within normal limits make a face interesting; the harmony and symmetry of each segment contribute to total beauty.
- Deviation from normal facial development brings an unpleasant appearance with disturbance of **esthetics and function**.
- They may be part of a **syndrome**, associated with **cleft lip and palate**, or an **isolated** problem.
- They can cause severe psychological problems.
- A study by the National Research Council of USA: dentofacial deformities affect **20%** of the population, of which **5%** have major severe skeletal deformities.
- Consider them in all **three planes of space**: anteroposterior, vertical and transverse."""),
            ("Classification of Skeletal Deformities", """(`OMS Reference` [p418, p421])

Severe skeletal dentofacial deformities are broadly grouped as follows (Tables 25.1 to 25.8):

| Jaw or group | Excess | Deficiency |
|---|---|---|
| Mandible | Mandibular prognathism | Mandibular retrognathism |
| Maxilla | Vertical maxillary excess (VME) | Vertical maxillary deficiency (VMD) |

**Combination deformities**

- Bimaxillary protrusion.
- Nasomaxillary hypoplasia associated with prognathic mandible.
- Nasomaxillary hypoplasia associated with cleft lip and palate.

**Facial asymmetry**

- Asymmetric prognathism of the mandible.
- Unilateral condylar hyperplasia.
- Hemifacial hypertrophy (rare)."""),
            ("Associated Problems", """(`OMS Reference` [p425])

Severe skeletal dentofacial deformities bring:

1. Esthetic problems.
2. Functional problems.
3. Psychological problems (tarnishing of self-image).
4. Impairment of mastication.
5. Impact on digestion and general health.
6. Associated speech problems.
7. Difficulty in maintaining oral hygiene.
8. Susceptibility to caries and periodontal problems.
9. Possible TM joint pain dysfunction."""),
            ("Growth Modification", """(`OMS Reference` [p425])

Mild dentofacial deformities can be treated with **orthodontic tooth movement alone**. For severe skeletal deformity there are three broad options: growth modification, orthodontic camouflage and orthognathic surgery.

**Growth modification (dentofacial orthopedics)** is useful in **children** who still have growth potential; modification of growth can be achieved in some of them.

- **High pull headgear** to a complete or partial maxillary fixed appliance.
- **Myofunctional appliances**, used for **14 to 16 hours a day**.

**Limitations:** only a few millimetres of change; myofunctional appliances must be worn for a long time and the result fails if the patient is not cooperative."""),
            ("Orthodontic Camouflage", """(`OMS Reference` [p425])

A biologically acceptable **dental compensation** built in to mask the skeletal malocclusion by orthodontic treatment, in **borderline** skeletal deformities.

**Carry it out if:**

- the orthodontist can achieve biologically acceptable dental compensations with the desired soft tissue results;
- the patient is willing to cooperate with the modality and tolerate prolonged treatment;
- a growth potential study is done: poor quantity, direction or timing of orthodontic treatment can bring disastrous results.

Undertake it only after careful patient selection and examination for final facial esthetics and occlusal stability. A satisfactory occlusion bought at the expense of undesirable facial esthetics is of little value and **should not be attempted**."""),
            ("Orthognathic Surgery", """(`OMS Reference` [p425])

"Orthognathic surgery includes surgical repositioning of the jaw and/or dentoalveolar segments." It is used to correct a **severe skeletal discrepancy after growth has ceased**.

"Orthognathic surgery is the art and science of diagnosis, treatment planning and execution of treatment by combining orthodontics and oral and maxillofacial surgery to correct musculoskeletal, dento-osseous, and soft tissue deformities of the jaws and associated structures."

- In severe deformities **orthodontics alone** may compromise esthetics and stability.
- **Surgery alone** may compromise function and stability.
- **Objective:** best function, best esthetics and best stability, so enhancing personality, lifestyle and self-esteem."""),
        ],
        [("Three treatment options", ["Feature", "Growth modification", "Orthodontic camouflage", "Orthognathic surgery"],
          [["Patient", "Child with growth left", "Borderline skeletal deformity", "Severe discrepancy, growth ceased"],
           ["Means", "Headgear, myofunctional appliance", "Dental compensation", "Repositioning jaws or segments"],
           ["Limit", "Few millimetres, needs cooperation", "Must not cost facial esthetics", "Needs combined team"]])],
        "a three branch chart of severe skeletal deformity: growth modification, orthodontic camouflage and orthognathic surgery, with the patient suited to each.",
        [
            ("Define dentofacial deformity.", "Deviation from normal facial proportions and dental relationships severe enough to cause esthetic, functional and psychological problems"),
            ("How common are dentofacial deformities?", "20% of the population"),
            ("How many have major severe skeletal deformity?", "5%"),
            ("In how many planes are they studied?", "Three: anteroposterior, vertical and transverse"),
            ("What are the two mandibular deformities?", "Prognathism and retrognathism"),
            ("What does VME stand for?", "Vertical maxillary excess"),
            ("Name a combination deformity.", "Bimaxillary protrusion or nasomaxillary hypoplasia with prognathic mandible"),
            ("What are the three treatment options?", "Growth modification, orthodontic camouflage, orthognathic surgery"),
            ("How long are myofunctional appliances worn daily?", "14 to 16 hours"),
            ("Which headgear is used for growth modification?", "High pull headgear"),
            ("When is camouflage used?", "Borderline skeletal deformities"),
            ("When is orthognathic surgery done?", "After growth has ceased, for severe skeletal discrepancy"),
            ("What happens with surgery alone?", "Function and stability may be compromised"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "orthog_ch25_mandible_types",
        "Mandibular Prognathism and Retrognathism: Facial and Dental Features",
        "10 min read",
        [
            "Prognathism: prominent chin, concave profile, class III molars, reverse overjet (OMS Reference, p418).",
            "Retrognathism: convex profile, weak chin, class II molars, increased overjet (p418).",
            "Gonial angle is obtuse in excess and acute in deficiency (p418).",
            "Bird face deformity is the extreme form of mandibular deficiency (p418).",
            "Lingually inclined lower and protrusive upper incisors in prognathism are nature's dental compensation (p418).",
        ],
        "Read the profile first: concave points to mandibular excess (or maxillary deficiency), convex to mandibular deficiency.",
        (
            ["Describe the facial and dental features of mandibular excess and mandibular deficiency."],
            ["Mandibular prognathism.", "Mandibular retrognathism (micrognathism)."],
            ["What is bird face deformity?", "Gonial angle in prognathism?", "Dental compensation in class III?"],
        ),
        [
            ("Mandibular Excess (Prognathism)", """(`OMS Reference` [p418], Table 25.1)

**Facial features**

1. Prominent chin is the dominant feature (prominent lower third of the face).
2. A concave profile.
3. Severe cases show lip incompetence.
4. Steep mandibular plane which may be parallel to a high palatal plane (angle over 35 degrees; normal 25 degrees).
5. Obtuse gonial angle.
6. Middle third of the face appears relatively deficient.
7. Labiomental fold may be diminished or absent.
8. Nasolabial angle may be acute.
9. Anterior facial height may be increased.

**Dental features**

1. Angle's class III molar malocclusion.
2. Reverse horizontal overjet in the incisor area.
3. Posterior cross bite.
4. Mandibular anterior teeth may be inclined lingually (nature's dental compensation) or upright.
5. Maxillary teeth may be protrusive (nature's dental compensation).
6. An anterior open bite may be seen."""),
            ("Mandibular Deficiency (Retrognathism, Micrognathism)", """(`OMS Reference` [p418], Table 25.2)

**Facial features**

1. A convex profile.
2. Retruded "weak" chin; "bird face deformity" in extreme severe cases.
3. Short upper lip, curled and protrusive at rest.
4. An everted lower lip, curled under the protrusive upper incisors, with a deep mentolabial fold.
5. Acute gonial angle.
6. Lip strain evident if closure of the mouth is attempted.

**Dental features**

1. Angle's class II molar malocclusion.
2. Increased overjet.
3. Accentuated curve of Spee of the lower anteriors.
4. Lower anterior teeth may be tipped forwards (fanning) or crowded.
5. Skeletal deep bite may be present."""),
        ],
        [("Mandibular excess versus deficiency", ["Feature", "Excess", "Deficiency"],
          [["Profile", "Concave", "Convex"], ["Chin", "Prominent", "Retruded, weak"], ["Gonial angle", "Obtuse", "Acute"],
           ["Molars", "Class III", "Class II"], ["Overjet", "Reverse", "Increased"], ["Labiomental fold", "Diminished or absent", "Deep"]])],
        "two facial profiles side by side, concave with a prominent chin and convex with a retruded chin, each labelled with profile, chin, gonial angle and molar class.",
        [
            ("Dominant facial feature of prognathism?", "Prominent chin"),
            ("Profile in mandibular excess?", "Concave"),
            ("Profile in mandibular deficiency?", "Convex"),
            ("Molar class in prognathism?", "Angle's class III"),
            ("Molar class in retrognathism?", "Angle's class II"),
            ("Gonial angle in excess?", "Obtuse"),
            ("Gonial angle in deficiency?", "Acute"),
            ("What is bird face deformity?", "Extreme retruded weak chin in severe mandibular deficiency"),
            ("Overjet in prognathism?", "Reverse horizontal overjet"),
            ("How are lower incisors compensated in class III?", "Inclined lingually or upright"),
            ("Upper lip in mandibular deficiency?", "Short, curled and protrusive at rest"),
            ("Curve of Spee in deficiency?", "Accentuated in the lower anteriors"),
            ("Which face third looks deficient in prognathism?", "Middle third"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "orthog_ch25_maxilla_types",
        "Maxillary Excess and Deficiency: Vertical Maxillary Excess and VMD",
        "10 min read",
        [
            "VME is the long face syndrome: tall lower third, gummy smile, narrow alar base, incompetent lips (OMS Reference, p418).",
            "Interlabial gap more than 4 mm at repose in VME (p418).",
            "VME has two variants: with anterior open bite (two-thirds of patients) and without (p418).",
            "VMD: short square face, edentulous appearance, deep overbite, overclosure of lips (p420).",
        ],
        "A gummy smile with a large interlabial gap means vertical maxillary excess; a square overclosed face with no tooth show means vertical maxillary deficiency.",
        (
            ["Describe the clinical features of vertical maxillary excess and vertical maxillary deficiency."],
            ["Long face syndrome.", "Vertical maxillary deficiency."],
            ["Interlabial gap in VME?", "Two variants of VME?", "Chin appearance in VMD?"],
        ),
        [
            ("Vertical Maxillary Excess (Long Face Syndrome)", """(`OMS Reference` [p418], Table 25.3)

**Facial features**

1. Increased height of the lower third of the face.
2. Recessive paranasal areas.
3. Narrow alar base.
4. Prominence of infraorbital rims and cheek bones; prominent nose.
5. Large interlabial gap (more than 4 mm) with the lips in repose (incompetent lips).
6. Excessive incisor display: typical **gummy smile**.
7. Retropositioned or recessive chin.
8. Steep mandibular plane.

**Dental features**

1. An Angle's class II molar occlusion.
2. A high arched palate.
3. V-shaped maxillary dental arch.
4. Accentuated curve of Spee.

**Two variants**

| Variant | Mechanism | Ramus |
|---|---|---|
| With anterior open bite | Excessive posterior maxillary vertical growth; two-thirds of patients have an anterior open bite | Short or normal |
| Without anterior open bite | Dental compensation with over eruption of incisors | Increased ramus height |"""),
            ("Vertical Maxillary Deficiency (VMD)", """(`OMS Reference` [p420], Table 25.4)

**Facial features**

1. A short, square shaped face with edentulous appearance.
2. Decreased lower facial height.
3. The mandible appears square and prominent due to overclosure.
4. Deep mentolabial fold; "knobby" appearance of the chin (prominent chin button).
5. Overclosure of the lips.

**Dental features**

1. Angle's class I or class II molar occlusion.
2. Deep overbite.
3. Mandibular incisors frequently occlude with the palatal gingiva.
4. Severe attrition of the teeth may be seen."""),
        ],
        [("VME versus VMD", ["Feature", "VME", "VMD"],
          [["Face", "Long lower third", "Short, square"], ["Lips", "Incompetent, gap over 4 mm", "Overclosed"],
           ["Incisor display", "Excessive, gummy smile", "Edentulous appearance"], ["Bite", "Open bite in two-thirds", "Deep overbite"]])],
        "two front faces, a long face with gummy smile and interlabial gap and a short square face with overclosed lips, labelled with their key features.",
        [
            ("Another name for VME?", "Long face syndrome"),
            ("Interlabial gap in VME?", "More than 4 mm"),
            ("Smile in VME?", "Gummy smile"),
            ("Alar base in VME?", "Narrow"),
            ("Palate in VME?", "High arched"),
            ("Arch shape in VME?", "V-shaped maxillary arch"),
            ("Molar relation in VME?", "Angle's class II"),
            ("What fraction of VME has anterior open bite?", "Two-thirds"),
            ("Ramus in VME without open bite?", "Increased ramus height"),
            ("Face shape in VMD?", "Short square face with edentulous appearance"),
            ("Chin in VMD?", "Knobby, prominent chin button with deep mentolabial fold"),
            ("Bite in VMD?", "Deep overbite"),
            ("Dental wear in VMD?", "Severe attrition may be seen"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "orthog_ch25_combination",
        "Bimaxillary Protrusion and Nasomaxillary Hypoplasia",
        "10 min read",
        [
            "Bimaxillary protrusion: convex profile, extreme protrusion of upper and lower incisors, lip incompetence (OMS Reference, p420).",
            "It may occur with or without anterior open bite and with a severe tongue thrusting habit (p420).",
            "Nasomaxillary hypoplasia with prognathic mandible: flat sunken midface, anterior and posterior cross bites (p421).",
            "In cleft cases the mandible only appears prognathic: pseudoprognathism (p421).",
        ],
        "In a cleft lip and palate face the prominent mandible is usually relative: call it pseudoprognathism.",
        (
            ["Describe the features of combination skeletal dentofacial deformities."],
            ["Bimaxillary protrusion.", "Nasomaxillary hypoplasia associated with cleft lip and palate."],
            ["What is pseudoprognathism?", "Which habit goes with bimaxillary protrusion?", "Lip in nasomaxillary hypoplasia with prognathism?"],
        ),
        [
            ("Skeletal Bimaxillary Protrusion", """(`OMS Reference` [p420], Table 25.5; with or without anterior open bite)

**Facial features**

1. Convex profile.
2. Extreme protrusion of maxillary and mandibular incisors.
3. Anterior teeth prominent and visible in frontal and profile views.
4. Lip strain evident if the mouth is closed.
5. Lip incompetence.
6. Thick looking lips with an everted vermilion border and a rolled appearance.
7. Apparent chin deficiency.

**Dental features**

1. Anterior open bite or edge to edge bite may be present.
2. Mild to severe crowding or spaces.
3. May be associated with a severe tongue thrusting habit.
4. With severe protrusion of maxillary incisors, an accentuated curve of Spee with mandibular incisor crowding and deep bite may be seen."""),
            ("Nasomaxillary Hypoplasia with Prognathic Mandible", """(`OMS Reference` [p421], Table 25.6)

**Facial features**

1. Flattening.
2. Sunken appearance.
3. Prognathic mandible.
4. Relatively flat and short upper lip.
5. No display of upper incisors.
6. Deepened nasolabial fold.

**Dental features**

1. Anterior and posterior cross bites.
2. Maxillary incisors tend to be protrusive in relation to the hypoplastic maxilla.
3. Mandibular incisors upright to the mandibular basal bone.
4. Mandibular posterior teeth have an exaggerated lingual inclination.
5. Maxillary posterior teeth tend to lean outwards."""),
            ("Nasomaxillary Hypoplasia with Cleft Lip and Palate", """(`OMS Reference` [p421], Table 25.7)

**Facial features**

- Severe midface hypoplasia.
- Short, distorted upper lip.
- Asymmetry of the nose (typical speech: "nasal twang").
- Mandible appears relatively prognathic (**pseudoprognathism**).

**Dental features**

- Angle's class III molar malocclusion.
- Constricted maxillary arch.
- Anterior cross bite.
- Crowding of maxillary teeth."""),
        ],
        [("The two forms of nasomaxillary hypoplasia", ["Feature", "With prognathic mandible", "With cleft lip and palate"],
          [["Mandible", "Truly prognathic", "Appears prognathic (pseudoprognathism)"], ["Upper lip", "Flat and short", "Short and distorted"],
           ["Nose and speech", "Not described", "Nasal asymmetry, nasal twang"], ["Maxillary arch", "Posterior teeth lean outwards", "Constricted and crowded"]])],
        "a chart of combination deformities: bimaxillary protrusion, hypoplasia with prognathic mandible and hypoplasia with cleft, with two signs under each.",
        [
            ("Profile in bimaxillary protrusion?", "Convex"),
            ("Lips in bimaxillary protrusion?", "Thick, everted vermilion, rolled, incompetent"),
            ("Chin in bimaxillary protrusion?", "Apparent deficiency"),
            ("Habit linked with bimaxillary protrusion?", "Severe tongue thrusting"),
            ("Bite in bimaxillary protrusion?", "Anterior open bite or edge to edge"),
            ("Midface in nasomaxillary hypoplasia?", "Flat and sunken"),
            ("Upper incisor display in hypoplasia with prognathism?", "None"),
            ("Nasolabial fold there?", "Deepened"),
            ("Cross bites there?", "Anterior and posterior"),
            ("What is pseudoprognathism?", "Mandible only appears prognathic relative to a hypoplastic maxilla"),
            ("Speech in cleft cases?", "Nasal twang"),
            ("Molar class in cleft hypoplasia?", "Angle's class III"),
            ("Maxillary arch in cleft cases?", "Constricted with crowding"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "orthog_ch25_asymmetry",
        "Facial Asymmetry: Mandibular Asymmetry and Condylar Hyperplasia",
        "11 min read",
        [
            "Causes: asymmetric mandibular prognathism, unilateral condylar hyperplasia and hemifacial hypertrophy (rare) (OMS Reference, p421-p423).",
            "Hemimandibular elongation shifts the chin to the unaffected side (p423).",
            "Hemimandibular hyperplasia enlarges condyle, neck, ramus and body, ending sharply at the symphysis (p423).",
            "Active growth shows increased scintigraphic uptake in the affected condyle (p425).",
        ],
        "Elongation pushes the chin away; hyperplasia bows the lower border downwards on the affected side.",
        (
            ["Classify facial asymmetry and describe unilateral condylar hyperplasia with its clinical and radiographic features."],
            ["Hemimandibular elongation.", "Hemimandibular hyperplasia."],
            ["Which investigation shows active condylar growth?", "Where does hemimandibular hyperplasia stop?", "Open bite in asymmetric prognathism?"],
        ),
        [
            ("Classification of Facial Asymmetry", """(`OMS Reference` [p423], Table 25.8)

1. Asymmetrical mandibular prognathism: (a) with anterior open bite, (b) without anterior open bite.
2. Unilateral condylar hyperplasia: (a) hemimandibular elongation, (b) hemimandibular hyperplasia.
3. Hemifacial hypertrophy (rare)."""),
            ("Asymmetrical Mandibular Prognathism", """(`OMS Reference` [p421-p423])

**With anterior open bite**

- Severe facial asymmetry.
- Eccentric bilateral mandibular protrusion.
- Deviation of the chin.
- High gonial angle.
- Anterior open bite (anterior and posterior cross bite seen unilaterally).
- Midline of the mandibular arch is shifted.

**Without anterior open bite**

- Eccentric bilateral mandibular protrusion.
- Deviation of the chin.
- Class III dental malocclusion.
- Associated maxillary hypoplasia.
- No anterior open bite."""),
            ("Hemimandibular Elongation", """(`OMS Reference` [p423])

- Horizontal displacement of the mandible and chin **towards the unaffected side**.
- Usually mild protrusion; the lip line slopes down towards the affected side.
- A lateral cross bite may be present on the unaffected side.
- The occlusal plane sometimes slopes upwards to the unaffected side.
- Secondary over eruption of maxillary teeth on the affected side to maintain functional occlusion.
- In severe cases a lateral open bite may be present on the affected side.
- **Radiographs:** OPG and posteroanterior view show elongation of the condylar neck with increased ramal height on the affected side; the condylar head may be enlarged."""),
            ("Hemimandibular Hyperplasia", """(`OMS Reference` [p423, p425])

A **three-dimensional enlargement of one side of the mandible**: condyle, condylar neck, ascending ramus and body. The abnormal growth terminates precisely at the **symphysis**, giving a sharp "step" in the mandible.

- One side of the face appears enlarged.
- Unilateral "bowing" of the inferior border on the affected side.
- The lip line slopes downwards on the affected side.
- Gross occlusal discrepancies: lateral open bite on the affected side, over eruption of maxillary posterior teeth with occlusal cant, increased vertical maxillary height on the affected side.
- Associated TMJ pain symptoms may be present.

**Radiographically** the whole hemimandible on the affected side is enlarged and the inferior dental canal is displaced towards the lower border.

**Pathognomonic OPG appearance (all unilateral)**

1. Elongation of the ascending ramus.
2. Elongation and thickening of the condylar neck.
3. Irregular and deforming enlargement of the condyle.
4. Characteristically rounded off angle.
5. Typical "bowing" of the inferior border of the body.
6. Increased height of the body of the mandible."""),
            ("Investigation of Active Growth", """(`OMS Reference` [p425])

During the active growth phase of hemimandibular elongation and hemimandibular hyperplasia, **scintigraphy** shows increased uptake in the condyle of the affected side."""),
        ],
        [("Elongation versus hyperplasia", ["Feature", "Hemimandibular elongation", "Hemimandibular hyperplasia"],
          [["Growth", "Elongated neck and ramus", "Three-dimensional enlargement to the symphysis"], ["Chin", "Displaced to unaffected side", "Face enlarged on affected side"],
           ["Lower border", "Not described as bowed", "Bowed on affected side"], ["Cross or open bite", "Cross bite opposite; open bite if severe", "Lateral open bite on affected side"]])],
        "two front view mandibles: one elongated with the chin pushed to the opposite side, one enlarged and bowed to the symphysis with a canted occlusal plane.",
        [
            ("Name the causes of facial asymmetry.", "Asymmetric mandibular prognathism, unilateral condylar hyperplasia, hemifacial hypertrophy"),
            ("Two types of unilateral condylar hyperplasia?", "Hemimandibular elongation and hemimandibular hyperplasia"),
            ("Chin direction in elongation?", "Towards the unaffected side"),
            ("Cross bite side in elongation?", "Unaffected side"),
            ("Where does hyperplastic growth stop?", "Precisely at the symphysis with a step"),
            ("Lower border in hyperplasia?", "Unilateral bowing"),
            ("Inferior dental canal in hyperplasia?", "Displaced towards the lower border"),
            ("Angle of mandible in hyperplasia?", "Rounded off"),
            ("Lip line in hyperplasia?", "Slopes down on the affected side"),
            ("Test for active condylar growth?", "Scintigraphy"),
            ("Radiographs for elongation?", "OPG and posteroanterior view"),
            ("Open bite in asymmetric prognathism without open bite type?", "Absent; maxillary hypoplasia is associated"),
        ],
    ),
]
