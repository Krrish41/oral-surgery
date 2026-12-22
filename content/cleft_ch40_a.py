# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 11, Orofacial Clefts
Chapter 40: Cleft Lip and Cleft Palate Management (OMS Reference, PDF pages 799-821), part A

1. Introduction, incidence, risk and etiology
2. Embryology and formation of clefts
3. Classification and syndromes
4. Associated deformities: feeding, hearing, dental and speech problems
5. Aims, team and management protocol
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cleft_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "cleft_ch40_incidence_etiology",
        "Orofacial Clefts: Definition, Incidence, Risk of Recurrence and Etiology",
        "12 min read",
        [
            "Orofacial clefts are the most frequent craniofacial birth defects and the second commonest birth anomaly after clubfoot (OMS Reference, p799).",
            "Overall incidence about 1:700 live births in non-syndromic cases; Vellore survey 1:639 (p800).",
            "Left : right : bilateral = 6 : 3 : 1; males to females 3 : 2 (p800).",
            "Risk: one affected child 4%, one affected parent 2-4%, two affected children 9%, one child and one parent 14-17% (p800).",
            "Cause is multifactorial: genetic and environmental factors in the first trimester (p800-p801).",
        ],
        "Cleft lip is commoner in boys, cleft palate in girls, and the left side wins.",
        (
            ["Define cleft lip and palate. Discuss its incidence and etiology."],
            ["Etiology of cleft lip and palate.", "Incidence of orofacial clefts.", "Risk of recurrence in a family."],
            ["Which side is commoner?", "Who is credited with the term harelip?", "Which vitamin excess causes clefts?"],
        ),
        [
            ("Definition and Terminology", """(`OMS Reference` [p799])

> **Cleft:** "The dictionary meaning of cleft is a crack, fissure, split or a gap."

> **Orofacial clefts:** "The orofacial clefts are congenital deformities, which manifest at birth. Any disturbance during the embryological formation and development and growth of orofacial region will result in the formation of orofacial clefts."

- **Zones affected:** (1) upper lip, (2) alveolar ridge, (3) hard palate, (4) soft palate, (5) nose (not so common), (6) eyes (not so common).
- Old term **lagocheilos (harelip)**, credited to **Galen** (around AD 120-200).
- Accepted terms: cleft lip, cleft palate, or cleft lip and palate (CLP).
- Facial aesthetics, speech, mastication, deglutition and dental occlusion can be impaired; psychological and socioeconomic effects can be severe."""),
            ("Goals of Treatment", """(`OMS Reference` [p799-p800])

Management needs a multidisciplinary approach, a complex long-term plan and an individual rehabilitation programme, aimed at:

1. Increased survival rate.
2. Better mastication and associated functions.
3. Improved or normalised facial aesthetics.
4. Better social acceptance and integration; normal psychosocial development.
5. Better airway patency and integrity of the primary and secondary palate.
6. Better speech and hearing."""),
            ("Incidence", """(`OMS Reference` [p800])

No all-India figures exist; incidence is thought to be increasing. Highest in Native North Americans, then Asians, Caucasians, Africans.

| Source or group | Incidence |
|---|---|
| White | 1:800 live births |
| Black | 1:2,000 |
| Japanese and Indians | 1:700 |
| Fogh-Andersen 1942, Denmark | 1:665 |
| RH Ivy 1963, Pennsylvania | 1:760 |
| M Oldfield 1959, UK | 1:600 |
| Christian Medical College, Vellore | 1:639 |
| **Overall, non-syndromic** | **1:700** |

| Type | Prevalence per 1,000 live births |
|---|---|
| Cleft lip with or without palate | 0.77 (commonest facial cleft) |
| Cleft lip alone | 0.29 |
| Cleft lip with palate | 0.48 |
| Isolated cleft palate | 0.31 |
| Submucous cleft | Rare: 1:1,200 live births |"""),
            ("Sex, Side and Type", """(`OMS Reference` [p800])

- Males more than females, **3:2**. Cleft lip commoner in males, cleft palate in females.
- Fogh-Andersen (1956): prealveolar clefts 65% male, 35% female; postalveolar clefts "66% in females than males 35%" (the two figures are printed as they stand and do not total 100).
- Prealveolar clefts: **unilateral 75%**, bilateral 25% (some say 9 times; unilateral to bilateral CLP reported as 4:1).
- **Left : right : bilateral = 6 : 3 : 1.**
- **3-5%** of CLP are syndromic, with deformities elsewhere. **50%** of deformities are combined lip and palate, about 25% of these bilateral.
- Associated anomalies in **21-37%**: congenital heart defects (24-25%), mental retardation, musculoskeletal and facial dysmorphia, genitourinary disturbances. 400 syndromes include CLP.
- In Denmark cleft palate alone was 25% of all cleft lip and palate.
- Prevalence varies with parental race, geography, infant sex and socioeconomic status."""),
            ("Risk of Having a Child with CLP", """(`OMS Reference` [p800])

| Family history | Risk |
|---|---|
| Parents with one affected child | 4% |
| One parent affected | 2-4% |
| Parents with two affected children | 9% |
| One child and one parent affected | 14-17% |

Most cases are sporadic and multifactorial; some are X-linked, familial or autosomal dominant."""),
            ("Etiology: Table 40.1", """(`OMS Reference` [p800-p801])

The exact cause is unknown; genetic and environmental factors interact to disturb morphogenesis of the primary and secondary palates.

1. **Genetic disorders:** over 400 syndromes.
2. **Chromosomal aberration.**
3. **Teratogen-induced disorders:** environmental agents interrupt normal fetal development.
4. **Mechanically induced abnormalities:** amniotic rupture, intrauterine crowding, uterine tumours, irregularly shaped uterus.

**Heredity** `[p801]`: transmission said to be through a male, sex-linked recessive gene. With a family history, preponderance of occurrence is about **40%**, but only 18-20% with cleft palate alone (Fogh-Andersen 1942). The genetic basis is significant but not predictable."""),
            ("Environmental Factors in the First Trimester", """(`OMS Reference` [p801])

| Group | Factors |
|---|---|
| Infection and radiation | Rubella; radiation exposure |
| Drugs | Excess antibiotics, steroids, insulin (potent teratogen), antiepileptics. Avoid hormonal pills, anti-inflammatories, tetracyclines, metronidazole, trimethoprim, sulphonamides, quinine |
| Nutrition | Deficiency of vitamins A and B (folic acid); excess vitamin A or retinoids; anaemia; anorexia |
| Habits and stress | Stress; excess alcohol; excess tobacco chewing and smoking |
| Other exposure | Insecticides and pesticides; maternal hypoxia |
| Family and age | Consanguineous marriage (26%); maternal age over 30 (greater chance of a defective zygote) |"""),
        ],
        [("Cleft Lip versus Cleft Palate", ["Feature", "Cleft lip", "Cleft palate"],
          [["Commoner sex", "Male", "Female"], ["Isolated prevalence per 1,000", "0.29", "0.31"], ["Family preponderance", "About 40% (CLP history)", "18-20%"]])],
        "chart of the recurrence risk in four family situations, with the 6:3:1 left, right and bilateral ratio.",
        [
            ("Meaning of cleft?", "A crack, fissure, split or gap (OMS Reference [p799])."),
            ("Rank among birth anomalies?", "Second, after clubfoot (p799)."),
            ("Who coined harelip terminology?", "Lagocheilos is credited to Galen (p799)."),
            ("Overall incidence?", "1:700 live births (p800)."),
            ("Vellore figure?", "1:639 (p800)."),
            ("Sex ratio?", "Male to female 3:2 (p800)."),
            ("Side ratio?", "Left 6, right 3, bilateral 1 (p800)."),
            ("Incidence of submucous cleft?", "1:1,200 (p800)."),
            ("Share that are syndromic?", "3 to 5% (p800)."),
            ("Risk with one affected child?", "4% (p800)."),
            ("Risk with affected child and parent?", "14 to 17% (p800)."),
            ("Viral cause?", "Rubella (p801)."),
            ("Maternal age risk?", "Over 30 years (p801)."),
            ("Influence of consanguinity?", "26% (p801)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "cleft_ch40_embryology",
        "Embryology of the Face and Palate and the Theories of Cleft Formation",
        "13 min read",
        [
            "The face develops between the 4th and 8th weeks of gestation (OMS Reference, p801).",
            "Median nasal processes coalesce in the 6th week and form premaxilla, philtrum, columella and primary palate (p801).",
            "Palatine shelves appear in the 6th week and become horizontal and fuse in the 7th (p802).",
            "Primary and secondary palate meet at the incisive foramen between the 7th and 10th weeks (p802).",
            "No single theory of cleft formation is universally accepted (p803).",
        ],
        "The incisive foramen is the border post: everything in front is primary palate, everything behind is secondary.",
        (
            ["Describe the development of the face and palate and explain how clefts are formed."],
            ["Development of the palate.", "Mesodermal migration theory.", "Fusion theory."],
            ["When do the palatine shelves appear?", "What forms the philtrum?", "Who proposed the fusion theory?"],
        ),
        [
            ("Frontonasal Prominence and Nasal Placodes", """(`OMS Reference` [p801])

- The face develops between the **4th and 8th weeks**; the midportion lies just in front of the forebrain, from the broad midline **frontonasal prominence**.
- Thickened ectodermal **nasal placodes** arise on either side just above the stomodeum.
- Mesoderm heaps up at their margins to form a horseshoe-shaped ridge open below, whose limbs become the **median (MNP) and lateral (LNP) nasal processes**.
- The paired MNP merge with the frontonasal prominence to form most of the frontal process, and coalesce in the **6th week**. Their caudal prolongation forms the premaxilla, philtrum, columella, nares, lip, cartilaginous nasal septum and **primary palate**.
- The LNP form the alar region of the nose."""),
            ("Mandibular Arch and Maxillary Processes", """(`OMS Reference` [p801-p802])

- The mandibular arch lies between the stomodeum and the first branchial groove; its free ends converge ventrally to complete the arch in the **6th week**. It gives the lower lip, mandible and (by paired lateral elevations) the anterior tongue.
- **Maxillary processes (MXP):** paired masses of paraxial mesoderm budding off the mandibular arches; they enlarge ventrally, coalesce with the mesoderm of the globular process to form the upper lip, and give the cheek, maxilla, zygoma and secondary palate."""),
            ("Development of the Secondary Palate", """(`OMS Reference` [p802])

| Time | Event |
|---|---|
| 6th week | Two palatine shelves from the MXP appear, directed downward and obliquely beside the tongue |
| 7th week | Shelves rise to a horizontal position above the tongue and fuse to form the secondary palate |
| 7th to 10th week | Secondary palate fuses with the triangular primary palate, forming the **incisive foramen**; the nasal septum grows down to join the new palate |

The secondary palate, from the maxillary process, makes up **90%** of the hard and soft palate."""),
            ("What the Processes Form", """(`OMS Reference` [p802-p803])

| Process | Derivatives |
|---|---|
| Medial nasal processes | Middle of the nose; philtrum; middle of premaxilla carrying four incisors; entire primary palate |
| Lateral nasal processes | Alae of the nose |
| 2 MXP + 2 MNP | Upper lip; cheek, maxilla, zygoma and secondary palate |

The premaxillary segment is continuous with the nasal septum from the frontal prominence."""),
            ("How the Cleft Forms", """(`OMS Reference` [p802])

- In cleft lip and palate, contact and fusion between the MXP and MNP is **normal**.
- The critical problem is **failure of the LNP to make contact with the MNP**.
- The early MXP-MNP fusion stays intact at first but **ruptures later in 90%** of cases.
- Clefts of the **secondary palate** are due to failure of the palatine shelves to fuse."""),
            ("Theory 1: Fusion (Dursy-His)", """(`OMS Reference` [p803])

- Failure of fusion of the facial processes (source date "1931, San Francisco", quoted as printed).
- Explained the degrees of unilateral and bilateral clefts, rare midline clefts and **Simonart's band** in incomplete cleft lip.
- **No longer in vogue:** "process" implies finger-like projections whose epithelial walls vanish on meeting; it has been shown that these are localised prominences, not processes."""),
            ("Theory 2: Failure of Mesodermal Migration", """(`OMS Reference` [p803])

- **Fleischmann** (Germany, 1910): "cleft palate is the arrest of the disappearance of the epithelial membrane, which remains intact, not penetrated by the adjacent mesoderm."
- Endorsed by **Victor Veau (1935)** and supported by **Stark (1954)**.
- As the cavities deepen, mesoderm penetrates and enlarges the prominences, turning a two-layered epithelial wall into prominences and grooves.
- Where not enough mesoderm arrives, the groove persists; epithelial breakdown then turns it into a **cleft**.
- No theory is universally accepted."""),
        ],
        [("Fusion versus Mesodermal Migration Theory", ["Feature", "Fusion theory", "Mesodermal migration"],
          [["Authors", "Dursy-His", "Fleischmann, Veau, Stark"], ["Mechanism", "Processes fail to fuse", "Mesoderm fails to penetrate, epithelium breaks down"], ["Status", "No longer in vogue", "Not universally accepted"]])],
        "frontal view of the embryonic face showing frontonasal prominence, median and lateral nasal processes, maxillary processes and mandibular arch, plus the Y-shaped junction of primary and secondary palate at the incisive foramen.",
        [
            ("Weeks of facial development?", "4th to 8th (OMS Reference [p801])."),
            ("What forms the philtrum?", "Median nasal processes (p801)."),
            ("What forms the ala?", "Lateral nasal processes (p801)."),
            ("Origin of the maxillary process?", "Paraxial mesoderm budding from the mandibular arch (p802)."),
            ("When do palatine shelves appear?", "6th week (p802)."),
            ("When do they become horizontal?", "7th week (p802)."),
            ("Junction of primary and secondary palate?", "Incisive foramen (p802)."),
            ("Share of palate from the secondary palate?", "90% (p802)."),
            ("Critical defect in cleft lip?", "LNP fails to contact MNP (p802)."),
            ("Cause of secondary palate cleft?", "Palatine shelves fail to fuse (p802)."),
            ("How many incisors does the premaxilla carry?", "Four (p803)."),
            ("Proponent of mesodermal migration in 1910?", "Fleischmann (p803)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "cleft_ch40_classification_syndromes",
        "Classification of Cleft Lip and Palate, and Associated Syndromes",
        "15 min read",
        [
            "Basic description: location (lip, alveolus, palate), completeness, and unilateral or bilateral (OMS Reference, p803).",
            "Primary palate ends at the incisive foramen; secondary palate runs from it to the uvula (p804).",
            "Davis and Ritchie (1922), Veau (1931), Rome 1967, Kernahan's striped Y and Elsahy's modification (p804-p806).",
            "Submucous triad: bifid uvula, notched posterior hard palate, muscular diastasis of the velum (p804).",
            "Van der Woude's syndrome is the commonest syndrome with CLP (p806).",
        ],
        "A bifid uvula is a warning flag: feel for the posterior nasal spine before anyone removes the adenoids.",
        (
            ["Classify cleft lip and palate."],
            ["Kernahan's striped Y classification.", "Veau's classification.", "Submucous cleft palate.", "Simonart's band."],
            ["Name the syndrome with lip pits.", "What is the landmark of the Rome classification?", "Veau group III?"],
        ),
        [
            ("Basic Description", """(`OMS Reference` [p803])

- **Location:** lip, alveolus, palate.
- **Completeness:** complete, incomplete or microform.
- **Extent:** unilateral or bilateral."""),
            ("Spectrum of Cleft Lip", """(`OMS Reference` [p803-p804])

| Type | Features |
|---|---|
| Microform | Groove or furrow along the lip, vermilion notch, imperfect white roll, variable vertical shortening; nasal deformity may be seen |
| Unilateral incomplete | Vertical cleft with intact nasal seal or **Simonart band** |
| Unilateral complete | Disruption of lip, nostril sill and alveolus (complete primary palate) |
| Complete bilateral | Protruding premaxilla on a vomerine stem, with or without rotation and angulation; lateral palatal shelves collapse to the midline |
| Incomplete bilateral | Near normal nose, normal premaxilla, Simonart bands across the nasal floors; only the lip is cleft |

**Simonart band** connects the alar base to the footplates of the lower lateral cartilages of the nose."""),
            ("Spectrum of Cleft Palate and Submucous Cleft", """(`OMS Reference` [p804])

- **Primary palate:** lip, alveolus and anterior palate up to the incisive foramen.
- **Secondary palate:** hard and soft palate from the incisive foramen to the uvula.
- **Isolated cleft palate** may be part of **Pierre Robin syndrome** (wide horseshoe cleft).
- **Submucous cleft:** midline deficiency or lack of muscle; the posterior nasal spine is almost always missing. **Triad** in some: bifid uvula, notched posterior hard palate, muscular diastasis of the velum.
- Speech problems are common, otherwise it may be asymptomatic; **15%** may develop velopharyngeal insufficiency.
- Bifid uvula can occur without a submucous cleft."""),
            ("Davis and Ritchie, and Veau", """(`OMS Reference` [p804-p805])

**Davis and Ritchie (1922), anatomical**

- Group I: prealveolar clefts (unilateral, bilateral, median).
- Group II: postalveolar clefts.
- Group III: complete alveolar clefts (unilateral, bilateral, median).

**Veau (1931)**

- Group I: cleft of the soft palate only.
- Group II: cleft of hard and soft palate.
- Group III: complete unilateral cleft, from uvula to incisive foramen, then deviating to one side through the alveolus.
- Group IV: complete bilateral alveolar cleft."""),
            ("Internationally Approved Classification (Rome 1967), Table 40.2", """(`OMS Reference` [p805-p806])

Based on embryology, landmark the **incisive foramen**. First advocated by Fogh-Andersen (1942), confirmed by Kernahan and Stark (1958), later put forward by V Spina (1972) and others.

| Group | Parts | Description |
|---|---|---|
| I: anterior (primary) palate | Lip, alveolus | Unilateral or bilateral; right or left, total or partial |
| II: anterior and posterior (primary and secondary) palate | Lip, alveolus, hard palate | Lip and alveolus unilateral or bilateral; right or left, total or partial |
| III: posterior (secondary) palate | Hard palate (right or left), soft palate | |
| IV: rare facial clefts | | |

**Rare facial clefts illustrated (Fig. 40.8A legend):** median mandibular cleft; proboscis (double) nose with unilateral cleft lip; coloboma of the eye with lateral facial cleft; oro-ocular cleft; oronaso-ocular cleft; lip pits."""),
            ("Kernahan's Striped Y", """(`OMS Reference` [p805])

Clefts are charted on a Y, which makes recording easy in a cleft clinic.

| Block | Structure |
|---|---|
| 1 and 4 | Lip (right, left) |
| 2 and 5 | Alveolus |
| 3 and 6 | Hard palate from alveolus back to the incisive foramen |
| 7 and 8 | Hard palate behind the incisive foramen |
| 9 | Soft palate |"""),
            ("Millard's and Elsahy's Modifications", """(`OMS Reference` [p805])

- **Millard** added two triangles to the Y, numbered **1 and 5**, for the nasal floor and renumbered the rest.
- **Elsahy** further double-lined blocks **9 and 10** (hard palate), used **arrows** for the direction of deflection in complete clefts, added circle **12** under the stem for the **pharynx** with a dotted line for **velopharyngeal competence**, and circle **13** for the **premaxilla**, with a dotted arrowed line for its protrusion."""),
            ("Syndromes with Cleft Lip and Palate", """(`OMS Reference` [p806])

- Down's syndrome.
- Waardenburg's syndrome.
- **Van der Woude's syndrome:** the most common syndrome associated with CLP, with or without lower lip pits or blind sinuses.
- Marfan's syndrome (printed "Marphan's").
- Edward's syndrome.
- Stickler's syndrome.
- Craniofacial digital syndrome.
- Treacher Collins syndrome.
- Pierre Robin syndrome.
- Klippel-Feil syndrome.
- Crouzon's craniofacial dysostosis.
- Apert's syndrome, Gorlin's syndrome and many more."""),
        ],
        [("Veau versus Davis and Ritchie", ["Feature", "Davis and Ritchie 1922", "Veau 1931"],
          [["Basis", "Alveolus as landmark", "Extent of palatal cleft"], ["Groups", "3", "4"], ["Soft palate only", "Within postalveolar group II", "Group I"]])],
        "Kernahan's striped Y with blocks 1 to 9 and the incisive foramen, labelled for lip, alveolus, hard palate and soft palate.",
        [
            ("Define microform cleft lip.", "A furrow along the lip with vermilion notch and imperfect white roll (OMS Reference [p803])."),
            ("What is Simonart band?", "A soft tissue bridge from alar base to the footplates of the lower lateral cartilages (p804)."),
            ("Posterior limit of the primary palate?", "Incisive foramen (p804)."),
            ("Submucous triad?", "Bifid uvula, notched hard palate, muscular diastasis of the velum (p804)."),
            ("Share with submucous cleft developing VPI?", "15% (p804)."),
            ("Veau group I?", "Cleft of the soft palate only (p804)."),
            ("Veau group IV?", "Complete bilateral alveolar cleft (p805)."),
            ("Landmark of the Rome classification?", "Incisive foramen (p805)."),
            ("Blocks 1 and 4 of the striped Y?", "Lip (p805)."),
            ("Block 9?", "Soft palate (p805)."),
            ("Who added nasal floor triangles?", "Millard (p805)."),
            ("What does Elsahy's circle 13 show?", "Premaxilla and its protrusion (p805)."),
            ("Commonest syndrome with CLP?", "Van der Woude's (p806)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "cleft_ch40_problems_feeding_speech",
        "Problems of the Cleft Child: Deformity, Hearing, Teeth, Feeding and Speech",
        "13 min read",
        [
            "Loss of the orbicularis oris sphincter makes the cleft segments deviate (OMS Reference, p806-p807).",
            "Recurrent otitis media and hearing loss in 22-88% of patients (p807).",
            "The cleft usually runs between the lateral incisor and canine (p807).",
            "Sucking fails for want of negative pressure; spoon feeding upright is preferred (p807).",
            "Hypernasality is from velopharyngeal incompetence; consonants p, b, t, d, k and g suffer most (p807-p808).",
        ],
        "The baby can swallow perfectly well; it is sucking that fails.",
        (
            ["Discuss the problems faced by a child with cleft lip and palate and their management."],
            ["Feeding a cleft child.", "Speech problems in cleft palate.", "Dental problems in cleft patients."],
            ["Why do cleft children get ear infections?", "Which teeth border the cleft?", "What is VPI?"],
        ),
        [
            ("Associated Deformities of Lip and Nose", """(`OMS Reference` [p806-p807])

- Loss of the **orbicularis oris** complex: the developing parts of the maxilla deviate and accentuate the alveolar cleft.
- All significant cleft lips have a **nostril defect**, from mild asymmetry to absent nasal floor with gross deformity of cartilage and septum.

| Unilateral | Bilateral |
|---|---|
| Ala on the cleft side hypoplastic, flared and lower | Premaxilla and prolabium project forwards |
| Columella pulled to the non-cleft side | Columella extremely short |
| Vertical and horizontal maxillary hypoplasia on the cleft side | Lack of bony support to the nasal base |
| Premaxilla and prolabium deviated away from the cleft | |

- Midline and lateral structures grow with different dynamics.
- Cleft palate may be associated with marked mandibular underdevelopment. **Pierre Robin:** cleft palate with **micrognathia and glossoptosis**; the tongue falls into the oropharynx and obstructs the newborn's airway."""),
            ("Velopharyngeal Mechanism and Hearing", """(`OMS Reference` [p807])

- The hard palate partitions mouth and nose; the soft palate works with the pharynx as a valve, the **velopharyngeal mechanism**, which in speech directs the air stream out through the mouth.
- Without it speech is **hypernasal** and swallowing impaired.
- **Levator and tensor** muscles also open the auditory tube; when this fails, middle ear infections follow. Lymphoid hyperplasia over the tubal opening adds to the hazard.
- **Recurrent otitis media and hearing loss: 22-88%.**
- Maxillary growth is affected, giving functional and aesthetic impairment and malocclusion."""),
            ("Dental Problems", """(`OMS Reference` [p807])

- Alveolar cleft disturbs primary and permanent teeth and the jaw: missing or supernumerary teeth, crowding, displacement.
- The cleft usually extends between the **lateral incisor and canine**.
- Teeth may be malformed or hypomineralised and can erupt at the cleft margin.
- Hypoplastic maxilla gives **pseudoprognathism** (relative prognathism of the mandible).
- **Early palatal closure** causes scar contraction and may severely restrict maxillary growth in all three planes, with a constricted arch and narrow vault."""),
            ("Feeding", """(`OMS Reference` [p807])

- Parents often blame poor nutrition on the cleft; this is a fallacy, since the child can be fed with training of the mother.
- Babies **swallow normally** if fed towards the hypopharynx while upright.
- Breast or bottle sucking is difficult (no negative pressure); **special nipples** with elongated, larger openings reach the hypopharynx. Avoid aspiration and regurgitation.
- **Spoon feeding is preferred** and more hygienic; expressed breast milk can be spoon fed.
- **Burp frequently:** air swallowed through the large velopharyngeal port makes the child feel full early.
- Wean to spoon feeds **at least a week before** surgery."""),
            ("Speech Problems", """(`OMS Reference` [p807-p808])

- **80%** of CLP children are non-syndromic; if the palate is repaired by **18 months**, reasonably good speech can be expected without intervention.
- **Hypernasality** is due to **velopharyngeal incompetence (VPI)**.
- Most common problem: retardation of consonant sounds (**p, b, t, d, k, g**).
- Hypernasality may persist after correction; dental malformation and abnormal tongue position add articulation errors; hearing loss aggravates them.
- Treat early; several years of speech therapy may be needed."""),
        ],
        [("Unilateral versus Bilateral Deformity", ["Feature", "Unilateral", "Bilateral"],
          [["Columella", "Pulled to non-cleft side", "Extremely short"], ["Premaxilla", "Deviated from the cleft", "Projects forwards"], ["Nose", "Flared low ala on cleft side", "No bony support at the base"]])],
        "chain from cleft palate to failed velopharyngeal closure and failed tube opening, leading to nasal speech, poor sucking and otitis media.",
        [
            ("Muscle complex lost in cleft lip?", "Orbicularis oris (OMS Reference [p806])."),
            ("Columella in unilateral cleft?", "Pulled towards the non-cleft side (p807)."),
            ("Features of Pierre Robin?", "Cleft palate, micrognathia, glossoptosis (p807)."),
            ("Frequency of otitis media and hearing loss?", "22 to 88% (p807)."),
            ("Muscles that open the auditory tube?", "Levator and tensor palatini (p807)."),
            ("Teeth bordering the cleft?", "Lateral incisor and canine (p807)."),
            ("Why pseudoprognathism?", "Hypoplastic maxilla (p807)."),
            ("Why can the child not suck?", "No negative intraoral pressure (p807)."),
            ("Preferred feeding method?", "Spoon feeding, upright (p807)."),
            ("Why burp often?", "Swallowed air fills the stomach early (p807)."),
            ("When to wean before surgery?", "At least one week before (p807)."),
            ("Cause of hypernasality?", "Velopharyngeal incompetence (p808)."),
            ("Consonants affected?", "p, b, t, d, k, g (p808)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "cleft_ch40_management_protocol",
        "Management Protocol of the Cleft Patient: Team, Timing by Age and by Dentition",
        "13 min read",
        [
            "Aims: acceptable facial aesthetics, intelligible speech and a functional, aesthetic dentition (OMS Reference, p808).",
            "Cleft lip can be diagnosed by ultrasound after 16 weeks of pregnancy (p808).",
            "Lip repair 10-12 weeks (3-6 months in India); palate repair before 6-12 months (p808).",
            "Alveolar bone graft before eruption of the permanent dentition; orthognathic surgery after growth ends (p809).",
            "Final nose and lip revision after 21 years (p809).",
        ],
        "One surgeon cannot do it: the cleft team runs from before birth to after twenty-one.",
        (
            ["Outline the protocol for management of a child born with cleft lip and palate from birth to adulthood."],
            ["Cleft team.", "Timing of cleft surgeries.", "Aims of cleft management."],
            ["When is the palate repaired?", "When is rhinoplasty finalised?", "What are pressure equalisation tubes for?"],
        ),
        [
            ("Aims and Objectives", """(`OMS Reference` [p808])

- Correct the birth defect surgically for acceptable facial aesthetics.
- Permit intelligible speech.
- Correct the dentition for normal function and aesthetics."""),
            ("The Multidisciplinary Team", """(`OMS Reference` [p808])

Geneticists; craniofacial, plastic, and oral and maxillofacial surgeons; ENT surgeons; anaesthesiologist; neurosurgeons; ophthalmologists; paediatrician; speech therapist and speech-language pathologist; child psychiatrist or psychologist; orthodontist; prosthodontist; paediatric dentist; periodontist.

Allied workers: trained nurses, audiologist, prosthetic laboratory technician, social workers, NGO workers."""),
            ("Protocol by Chronological Age (Table 40.3)", """(`OMS Reference` [p808])

| Timing | Procedure |
|---|---|
| After 16 weeks of pregnancy | Ultrasound diagnosis of cleft lip |
| Prenatal | Discussion with craniofacial surgeon, geneticist, dysmorphologist |
| Neonatal, immediately after birth | Paediatric consultation, counselling, feeding instructions; geneticist decides isolated or syndromic; life expectancy and diagnostic tests |
| First few weeks | Team evaluation including hearing testing |
| 0-3 months | Presurgical orthopaedics with nasoalveolar moulding (NAM); primary lip repair at 10-12 weeks (3-6 months in India) and tip rhinoplasty |
| Before 6-12 months | Team evaluation; primary cleft palate repair with intravelar veloplasty; pressure equalisation tubes (bilateral myringotomy and tubes) for hearing impairment |
| 3 months after palate repair | Speech and language assessment |
| 3-6 years | Medical and behavioural review; speech therapy; middle ear treatment; fistula repair; soft palate lengthening; psychological evaluation |
| 5-7 years | Lip and nose revision if needed; secondary rhinoplasty; pharyngeal surgery |"""),
            ("Protocol by Dentofacial Development (Table 40.4)", """(`OMS Reference` [p809])

| Timing | Procedure |
|---|---|
| Before lip repair | Presurgical infant dentofacial orthopaedics: strapping or NAM appliance |
| Primary dentition | Orthodontic maxillary expansion |
| Mixed dentition | Orthodontic maxillary expansion and protraction |
| Before eruption of permanent dentition | Prealveolar bone grafting |
| Permanent dentition | Orthodontic alignment of the arches |
| Complete eruption | Full orthodontic phase II alignment |
| End of dentofacial growth | Orthognathic surgery or distraction osteogenesis for maxillary advancement if required |
| After orthognathic surgery or distraction | Postsurgical detailing of occlusion |
| After orthodontics | Implants, fixed bridge and other replacement of missing teeth |
| After complete dental rehabilitation | Final nose and lip revision (rhinoplasty), after **21 years** |"""),
        ],
        [("Lip Repair versus Palate Repair Timing", ["Feature", "Lip", "Palate"],
          [["Age", "10-12 weeks (3-6 months in India)", "Before 6-12 months"], ["Added procedure", "Tip rhinoplasty", "Intravelar veloplasty, ear tubes"], ["Follow up", "Revision at 5-7 years", "Speech review 3 months later"]])],
        "timeline from prenatal ultrasound through NAM, lip repair, palate repair, speech therapy, bone graft, orthodontics, orthognathic surgery and final rhinoplasty.",
        [
            ("Three aims of cleft care?", "Aesthetics, intelligible speech, functional dentition (OMS Reference [p808])."),
            ("Earliest diagnosis?", "Ultrasound after 16 weeks of pregnancy (p808)."),
            ("When is NAM done?", "0 to 3 months, before lip repair (p808)."),
            ("Lip repair age?", "10 to 12 weeks; 3 to 6 months in India (p808)."),
            ("Palate repair age?", "Before 6 to 12 months (p808)."),
            ("Why ear tubes?", "Hearing impairment; bilateral myringotomy and tubes (p808)."),
            ("Speech review after palate repair?", "At 3 months (p808)."),
            ("Fistula repair and speech therapy age?", "3 to 6 years (p808)."),
            ("Secondary rhinoplasty age?", "5 to 7 years (p808)."),
            ("Primary dentition treatment?", "Orthodontic maxillary expansion (p809)."),
            ("When orthognathic surgery?", "At the end of dentofacial growth (p809)."),
            ("Final rhinoplasty?", "After 21 years (p809)."),
        ],
    ),
]
