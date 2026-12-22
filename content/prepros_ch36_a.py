# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 8, Preprosthetic Surgery
Chapter 36: Preprosthetic Surgery (OMS Reference, PDF pages 621-654), part A

Essay topics in this file:
1. Preprosthetic surgery: definition, objectives, denture base, examination and treatment planning
2. Edentulous bone loss: causes, resorption rate and patterns
3. Alveolectomy and alveoloplasty
4. Genial tubercle, mylohyoid ridge and tori
5. Maxillary tuberosity reduction and soft tissue surgery of the ridge
6. Frenectomy: labial and lingual
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_ch29_principles import _likely

CATEGORY = "Preprosthetic Surgery"


def _topic(tid, title, reading, key_points, pearl, likely, sections, comparisons, must_draw, viva):
    """Build one chapter dict in the portal's module structure."""
    secs = [{"title": "1. Likely Exam Questions (Predicted)", "content": _likely(*likely)}]
    secs += [{"title": f"{i}. {h}", "content": c} for i, (h, c) in enumerate(sections, 2)]
    secs.append({
        "title": "Must-Draw Diagram",
        "content": "Draw in exam: " + must_draw + " View the interactive vector diagram in the **Diagrams & Spotters** tab.",
    })
    return {
        "id": tid,
        "title": title,
        "badge": "15-Mark Essay Model",
        "category": CATEGORY,
        "reading_time": reading,
        "key_points": key_points,
        "clinical_pearl": pearl,
        "sections": secs,
        "comparisons": [{"title": t, "headers": h, "rows": r} for t, h, r in comparisons],
        "must_draw": must_draw,
        "viva_questions": [f"{q} (Answer: {a})" for q, a in viva],
    }


CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "prepros_ch36_definition_objectives_denture_base_examination",
        "Preprosthetic Surgery: Definition, Objectives, Ideal Denture Base, Examination and Treatment Planning",
        "10 min read",
        [
            "Preprosthetic surgery is carried out to reform or redesign soft and hard tissues by eliminating biological hindrances so that a comfortable and stable prosthesis can be received (OMS Reference, p621).",
            "Objective: a better anatomic environment and proper supporting structures for denture construction, with maximum preservation of hard and soft tissue; planning should start before extraction whenever possible (p621).",
            "Ideal ridge: broad U-shaped bone with parallel cortices, firm keratinized mucosa, no undercuts, sharp ridges, scar bands, high attachments, redundancies or pathology, and correct jaw relation in all three planes (p623).",
            "Radiology: orthopantograph and lateral cephalogram; CT, dental CT or CBCT in difficult cases; diagnostic models mounted on an articulator at proper vertical dimension (p625).",
            "Procedures are basic (LA, day care) or advanced (hospitalization, GA), and aim at ridge correction, ridge extension or ridge augmentation (p625).",
        ],
        "Examine the ridge before you plan the knife: bone height and contour, quality of the covering mucosa, muscle and frenal attachments, pathology and the three-plane jaw relation decide whether the patient needs correction, extension or augmentation.",
        (
            ["Define preprosthetic surgery. Give its objectives and aims and describe the examination and treatment planning of a patient needing it.",
             "Classify preprosthetic surgical procedures. What are the characteristics of an ideal denture base area?"],
            ["Aims of preprosthetic surgery.", "Ideal denture base area.", "Denture base areas of concern.", "Facial esthetic examination before preprosthetic surgery."],
            ["Define oral prosthetics.", "Name the denture base areas of concern in the mandible.", "Which radiographs are needed?", "Basic versus advanced procedures?"],
        ),
        [
            ("Introduction and Definitions", """(`OMS Reference` [p621])

Since the end of World War II, better materials, more accurate processing and a better understanding of oral physiology have increased the successful use of prosthetic appliances in edentulous patients.

> **Oral and maxillofacial prosthetics:** "By definition oral "prosthetics" is the replacement of missing teeth (lost or congenitally absent) and contiguous oral and maxillofacial tissues, with artificial substitute." (`OMS Reference` [p621])

The principles of **form and function** guide prosthodontics towards the most natural cosmetic and functional result. A significant number of patients can never use dentures effectively because of **bone atrophy, soft tissue hypertrophy or localized soft and hard tissue problems** (or all of them) that have progressed beyond prosthetic accommodation. Frenal attachments, exostoses and tori cause no trouble while teeth are present, but after tooth loss they hinder denture stability and reduce masticatory function.

> **Preprosthetic surgery** "is carried out to reform/redesign soft/hard tissues, by eliminating biological hinderances to receive comfortable and stable prosthesis." (`OMS Reference` [p621])

It reforms the denture bearing area to create an oral environment that supports a functional and esthetically acceptable appliance, and modifies ridge anatomy to aid retention of conventional dentures. Since intraosseous implants became available, additional procedures are also done to receive implants."""),
            ("Objective and Aims", """(`OMS Reference` [p621])

**Objective:** "to provide a better anatomic environment and to create proper supporting structures for denture construction." The ultimate goal is **rehabilitation:** restoration of the best possible masticatory function with restoration or improvement of dental and facial esthetics. **Maximum preservation of hard and soft tissues of the denture base** is of utmost importance, and planning should start much before extraction whenever possible.

**Aims**

- Conserve oral structures to provide tissue to withstand masticatory forces and achieve functional esthetics.
- Provide an optimum ridge in height, width and contour (adequate bone support).
- Provide adequate soft tissue support: a correct/optimum vestibular depth.
- Eliminate pre-existing bony deformities: tori, prominent mylohyoid ridge, genial tubercle.
- Correct the maxillary and mandibular ridge relationship.
- Eliminate pre-existing soft tissue deformities: epulis, flabby ridges, hyperplastic tissues.
- Relocate frenal and muscle attachments.
- Relocate the mental nerve.
- Lateralize the inferior alveolar nerve."""),
            ("Denture Base Areas of Concern and the Ideal Ridge", """(`OMS Reference` [p622-p623])

| Jaw | Areas of concern |
|---|---|
| **Maxilla** | Alveolar ridge, labial and buccal vestibular area, palatal vault, frenal/muscle attachments, tuberosity area, level of the floor of the maxillary sinus and nasal floor |
| **Mandible** | Alveolar ridge, labial, buccal and lingual vestibules, retromolar area, mylohyoid ridge, frenal/muscle attachments, level of genial tubercles, level of mental/inferior alveolar nerve |

**Characteristics of an ideal denture base area** (both ridges) `[p623]`

- **Adequate bone support:** broad **U-shaped** alveolar ridge with buccal and lingual/palatal cortices as parallel as possible.
- **Adequate firm soft tissue coverage:** keratinized firm mucosa of uniform thickness; supple firm/compressible tissue without irregularities is necessary for maximum peripheral seal.
- No bony or soft tissue undercuts or protuberances.
- No sharp ridges.
- No peripheral fibrous bands (scars) preventing proper seating.
- No high muscle or frenal attachments at the crest to dislodge the denture.
- No soft tissue redundancies or hypertrophies on ridges or in sulci.
- No intraoral or extraoral pathology.
- Proper maxillary to mandibular ridge relationship in all three planes: **anteroposterior, vertical and transverse.**"""),
            ("Treatment Planning, History and Psychological Assessment", """(`OMS Reference` [p623-p624])

Planning needs coordination between the **prosthodontist and the oral and maxillofacial surgeon**, who discuss the requirements for function and esthetics. It includes a thorough **medical, surgical and dental history**, medical and dental clinical examination, radiographs and, where indicated, dental casts.

- Most patients are **elderly:** record a thorough medical history, earlier surgical, medical and hospitalization history, vital signs, general functional capacity and psychological status.
- **Long-term medications** may interfere with the surgical plan; temporary modification or withdrawal may be needed. Many drugs cause **xerostomia:** caries and periodontal problems in the partially edentulous, and burning sensation with full dentures from loss of salivary lubrication.
- **Psychological make up:** know the patient's expectations, willingness and acceptance of a full denture. An unwilling, uncooperative patient is problematic; **cooperation, will power and motivation are mandatory** for success.
- Assess attitude to **oral hygiene** (partial denture, crown and bridge, full denture or implant prosthesis); a patient willing to learn helps the choice of appliance. Know parafunctional and food/eating habits."""),
            ("Clinical and Radiological Examination", """(`OMS Reference` [p624-p625])

**Facial esthetic examination** (note the degree of each): unsupported upper lip; poor vermilion show; loss of or decreased nasolabial fold; poor/obtuse nasolabial angle with poor projection; excessive lower lip show.

**Intraoral examination** (inspection and palpation of both ridges and the whole oral cavity including the posterior pharynx):

- Ridge form: amount and contour of bone.
- Quality and quantity of soft tissue over denture bearing areas (vestibular depth and area).
- Frenal/muscle attachments in relation to the crest.
- Soft tissue and bony pathology.
- Maxillary to mandibular arch relationship in all three planes.

**Systematic evaluation of ridge and supporting tissue:** ridge form and contour; height and width; flabby or mobile tissue; gross irregularities; exostosis, undercuts, prominences, tori, sharp mylohyoid ridge with severe resorption of external oblique ridge; depth and soft tissue of buccal, labial and lingual vestibules; palatal vault; tuberosity (undercuts, hyperplastic or flabby tissue; excess height or width, fibrous or bony, can impair arch space); interarch relationship; adequate post-tuberosity notching.

**Supporting soft tissue** `[p624-p625]`: amount of keratinized tissue firmly attached to bone (versus tissue unsupported by bone, poorly keratinized or freely movable); inflammation, scars, ulcers, hyperplasia from ill-fitting dentures; frenal attachments (a high maxillary labial frenum needs excessive notching and can be unesthetic with a high smile line; high mandibular lingual frena may affect removable partial denture design); buccal and lingual vestibular depth; on the lingual side the **mylohyoid and genioglossus** attachments; **tongue size and movement** (denture stability).

**Radiological evaluation** `[p625]`: orthopantograph (panoramic) and lateral cephalogram; in difficult cases CT, dental CT or CBCT, and 3D CT if cost permits. Look for bony lesions, impacted teeth, cysts, tumors, root pieces; trabecular pattern; distance of neurovascular bundle from the crest; level of mental foramen; size and pneumatization of the maxillary sinus.

**Diagnostic models:** mounted on an articulator at the proper vertical dimension and studied."""),
            ("Classification of Preprosthetic Procedures", """(`OMS Reference` [p625])

Procedures are (1) **basic procedures**, done under LA as day care, and (2) **advanced surgery procedures**, needing hospitalization and general anesthesia. They are carried out for **alveolar ridge correction, ridge extension and ridge augmentation.**

**Table 36.3: Alveolar ridge correction** `[p625]`

| Bony surgeries | Soft tissue surgeries |
|---|---|
| Labial alveolectomy | Removal of redundant crestal flabby soft tissue |
| Primary alveoloplasty | Frenectomy: labial and lingual |
| Secondary alveoloplasty | Excision of epulis fissuratum and palatal papillary hyperplasia, denture hyperplasia |
| Excision of tori: mandibular, palatal | |
| Reduction of genial tubercle | |
| Reduction of mylohyoid ridge | |
| Maxillary tuberosity reduction and exostosis removal | |
| Removal of undercuts in maxilla/mandible | |"""),
            ("Points to Remember (textbook list)", """(`OMS Reference` [p654])

Objective of preprosthetic surgery; preprosthetic surgical procedures; alveolar ridge correction; ridge extension procedure; ridge augmentation procedures; soft tissue correction surgeries; sinus lift/grafting; distraction osteogenesis for preprosthetic purpose; ridge split before implant placement; mental/inferior alveolar nerve transposition."""),
        ],
        [("Basic versus Advanced Preprosthetic Procedures", ["Feature", "Basic", "Advanced"],
          [["Anesthesia", "Local anesthesia", "General anesthesia"], ["Setting", "Day care", "Hospitalization"], ["Source", "OMS Reference [p625]", ""]])],
        "a flow chart of preprosthetic surgery: ridge correction (bony and soft tissue), ridge extension (vestibuloplasty) and ridge augmentation, with the ideal U-shaped ridge in cross-section.",
        [
            ("Define preprosthetic surgery.", "Surgery to reform or redesign soft and hard tissues by eliminating biological hindrances, to receive a comfortable and stable prosthesis. [p621]"),
            ("Define oral prosthetics.", "Replacement of missing teeth and contiguous oral and maxillofacial tissues with artificial substitute. [p621]"),
            ("What is the objective of preprosthetic surgery?", "A better anatomic environment and proper supporting structures for denture construction. [p621]"),
            ("When should planning begin?", "Much before extraction of teeth, whenever possible. [p621]"),
            ("Name the maxillary denture base areas of concern.", "Ridge, labial and buccal vestibule, palatal vault, attachments, tuberosity, sinus and nasal floor levels. [p622]"),
            ("Which ridge shape is ideal?", "Broad U-shaped with parallel cortices. [p623]"),
            ("Why is compressible firm mucosa needed?", "For maximum peripheral seal. [p623]"),
            ("Name five facial esthetic findings.", "Unsupported upper lip, poor vermilion show, loss of nasolabial fold, obtuse nasolabial angle, excessive lower lip show. [p624]"),
            ("Why do drugs causing xerostomia matter?", "Caries and periodontal problems in partial dentition; burning sensation under full dentures. [p624]"),
            ("Which lingual attachments are checked?", "Mylohyoid and genioglossus. [p625]"),
            ("Which radiographs are routine?", "Orthopantograph and lateral cephalogram; CBCT or CT in difficult cases. [p625]"),
            ("How are diagnostic models studied?", "Mounted on an articulator at proper vertical dimension. [p625]"),
            ("Name the three purposes of procedures.", "Ridge correction, ridge extension, ridge augmentation. [p625]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "prepros_ch36_edentulous_bone_loss_resorption_patterns",
        "Pathophysiology of Edentulous Bone Loss: Causes, Rate and Patterns of Residual Ridge Resorption",
        "8 min read",
        [
            "Alveolar atrophy is the regression of the tooth-supporting crescent-shaped osseous part of the jaws after loss of teeth (OMS Reference, p622).",
            "Causes of bone loss: physiologic, environmental, pathologic or a combination; metabolic factors, ageing, trauma, periodontal disease, combination problems, disuse and long-term denture wear (p622).",
            "Tallgren (1972): most loss in the first year of denture wearing (10 times later years); EBL up to 1 mm per year, greatest in 12 to 18 months; mandible loses 4 times more than maxilla (p622).",
            "Maxilla resorbs upward and inward (width reduces); mandible resorbs downward and outward with rapid flattening of the ridge (p623).",
            "Mercier (1995): Type I minor remodelling; Type II knife-edged; Type III basal bone ridge; Type IV basal bone resorption with pencil-thin flat jaw (p623).",
        ],
        "Compressive denture forces resorb bone and tension forces deposit it; an ill-fitting denture therefore accelerates the very atrophy that made it ill-fitting.",
        (
            ["Describe the causes, rate and patterns of residual alveolar ridge resorption and their prosthetic significance."],
            ["Alveolar atrophy.", "Mercier's classification of ridge resorption.", "Osteoporosis versus osteomalacia in jaw bone loss.", "Patterns of resorption of maxilla and mandible."],
            ["What did Tallgren find?", "How much more does the mandible resorb?", "What does the rate of resorption depend on?"],
        ),
        [
            ("Definition and Causes of Bone Loss", """(`OMS Reference` [p622])

Complete denture retention and stability depend on well adapted fit, hydrostatic pressure/peripheral seal and the contour, height and width of the alveolar process. Progressive bone loss harms stability, retention and serviceability.

> **Alveolar atrophy:** "It is the regression of the teeth supporting crescent-shaped osseous part of the upper and lower jaw, after the loss of teeth." (`OMS Reference` [p622])

**Causes:** physiologic, environmental, pathologic, or a combination.

- **Metabolic factors:** Table 36.1 below.
- **Ageing:** continuous pneumatization of the maxillary sinus in the posterior maxilla; continuous resorption of the ridges after extractions.
- **Trauma:** during extraction or otherwise; affects the dentoalveolar process and overlying tissue.
- **Periodontal disease:** generalized, irregular bone loss; usually more vertical than horizontal (roots maintain width).
- **Combination problems:** upper full denture against natural lower dentition causes pressure resorption of the upper ridge, vertical and horizontal, especially anteriorly.
- **Disuse atrophy:** of less importance than loss in denture wearers.
- **Long-term denture usage:** **tension forces cause bone apposition** and **compressive forces cause resorption**; they act on the edentulous jaw until a balance is met.

**Table 36.1: Metabolic factors of bone loss** `[p622]`

| Osteoporosis | Osteomalacia (calcium/vitamin D deficiency) |
|---|---|
| Loss of bone mass, with thinning of cortex and volume loss of cancellous bone | Loss of bone volume |
| Ratio of organic to mineral matrix is normal | Increased ratio of unmineralized organic matrix (osteoid) to mineralized matrix |
| Senile and postmenopausal osteoporosis, hyperparathyroidism, Cushing's syndrome | Vitamin D deficiency, renal osteodystrophy, secondary hyperparathyroidism, malnutrition |"""),
            ("Rate of Resorption", """(`OMS Reference` [p622])

The rate of resorption of residual alveolar ridges depends on:

- size, shape and density of the ridge;
- cellular activity of osteoblasts and osteoclasts;
- duration, frequency and direction of previous occlusal forces;
- forces generated by the present prosthesis;
- the patient's resistance to these forces.

Denture forces on the bearing areas are **compressive**, resulting in resorption; **ill-fitting dentures give excessive compressive forces.**"""),
            ("Patterns of Bone Loss", """(`OMS Reference` [p622-p623]; Fig. 36.1)

**Tallgren (1972):** most bone loss occurs in the **first year of denture wearing**, **10 times** greater than in following years (probably a period of reaching equilibrium). Edentulous bone loss (EBL) is **up to 1 mm/year**, greatest within **12 to 18 months** after extraction, and **4 times more in the mandible than the maxilla** (the maxilla spreads compressive forces over a wider area). The direction of resorption differs between the jaws.

| Maxilla | Mandible |
|---|---|
| Resorbs on the **buccal and inferior** portion of the ridge; loss is **upward and inward** | Resorbs **downwards and outwards**, rapid flattening of the ridge |
| Anterior: less horizontal loss; posterior drift of the anterior crest is seen more than in the edentulous mandible (as printed) | Starts on the alveolar part; faster in labial and buccal parts |
| Posterior: inward drift of the posterior crest; width reduced | Rest of the basal bone remains unchanged |
| Palatal vault depth decreases; very thin bone may remain between sinus floor and nasal cavity | |

- Extractions done at different times with long gaps give an **irregular ridge.**
- **Skeletal morphology:** long faces have more alveolar height than short faces; **short face patients have greater biting force** and so more bone loss. Pre-existing skeletal deformity disturbs the ridge relationship."""),
            ("Mercier Classification (1995)", """(`OMS Reference` [p623])

**Table 36.2: Resorptive pattern of the edentulous ridge**

| Stage | Ridge change | Type |
|---|---|---|
| 1 | Ridge wide enough at its crest to accommodate the recently extracted teeth | **Type I:** minor ridge modelling; adequate height and width |
| 2 | Ridge becomes thin and pointed | **Type II:** sharp atrophic knife-edged residual ridge, deficient in height and width |
| 3 | Pointed ridge flattens to the level of the basal bone | **Type III:** basal bone ridge; concave form in posterior mandible, sharp bony ridge with flabby mobile soft tissue in maxilla |
| 4 | Flattened ridge becomes concave as basal bone resorbs | **Type IV:** basal bone resorption; pencil-thin flat mandible/maxilla |"""),
        ],
        [
            ("Maxillary versus Mandibular Resorption", ["Feature", "Maxilla", "Mandible"],
             [["Direction", "Upward and inward", "Downward and outward"], ["Relative amount (Tallgren)", "1", "4 times more"],
              ["Surface", "Buccal and inferior", "Labial and buccal of alveolar part"], ["Source", "OMS Reference [p622-p623]", ""]]),
            ("Osteoporosis versus Osteomalacia (Table 36.1)", ["Feature", "Osteoporosis", "Osteomalacia"],
             [["Matrix to mineral ratio", "Normal", "Increased osteoid"], ["Causes", "Senile, postmenopausal, hyperparathyroidism, Cushing's", "Vitamin D deficiency, renal osteodystrophy, secondary hyperparathyroidism, malnutrition"]]),
        ],
        "coronal or sagittal sections showing Mercier Types I to IV, with arrows for the upward-inward maxillary and downward-outward mandibular resorption.",
        [
            ("Define alveolar atrophy.", "Regression of the tooth-supporting crescent-shaped bone of the jaws after loss of teeth. [p622]"),
            ("Name the causes of bone loss.", "Physiologic, environmental, pathologic or a combination. [p622]"),
            ("Which forces deposit bone?", "Tension forces; compressive forces resorb it. [p622]"),
            ("Which pattern does periodontal bone loss show?", "Irregular, more vertical than horizontal. [p622]"),
            ("What is the combination problem?", "Upper full denture against natural lower teeth causing resorption of the upper ridge. [p622]"),
            ("Give Tallgren's first-year figure.", "Loss is 10 times that of following years. [p622]"),
            ("Yearly edentulous bone loss?", "Up to 1 mm, greatest within 12 to 18 months of extraction. [p622]"),
            ("Why does the maxilla resorb less?", "It distributes compressive forces over a wider area. [p622]"),
            ("Direction of maxillary resorption?", "Upward and inward; width reduces. [p623]"),
            ("Direction of mandibular resorption?", "Downward and outward. [p623]"),
            ("Which face type loses more bone?", "Short face, because of greater biting force. [p623]"),
            ("What is Mercier Type II?", "Sharp atrophic knife-edged ridge. [p623]"),
            ("What is Mercier Type IV?", "Basal bone resorption with pencil-thin flat jaw. [p623]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "prepros_ch36_alveolectomy_and_alveoloplasty",
        "Alveolectomy and Alveoloplasty: Simple, Intraseptal (Dean), Obwegeser Modification and Secondary",
        "9 min read",
        [
            "Alveolectomy is the surgical removal or trimming of the alveolar process; alveoloplasty is surgical recontouring of the alveolar process (OMS Reference, p625).",
            "Primary alveoloplasty is done at the time of single or multiple extractions; conservation is the key; digital compression after extraction is simple compression alveoloplasty (p626).",
            "Dean's intraseptal alveoloplasty: maxilla (anterior), reduces gross overjet, no flap, removes intraseptal bone and greensticks the labial cortex palatally with periosteum attached (p626-p628).",
            "Obwegeser's modification (1966) repositions both labial and palatal cortices for a gross overjet (p628).",
            "In severe periodontitis do alveoloplasty 4 to 6 weeks after multiple extractions (p626).",
        ],
        "Remember that cancellous bone resorbs faster than compact bone and that every millimetre trimmed is lost denture support: trim the minimum and keep the periosteum attached wherever the technique allows.",
        (
            ["Define alveoloplasty. Describe the various techniques of alveoloplasty.",
             "Describe Dean's intraseptal alveoloplasty with its indications, steps and advantages."],
            ["Alveolectomy.", "Simple compression alveoloplasty.", "Obwegeser's modification of intraseptal alveoloplasty.", "Alveoloplasty after postextraction healing."],
            ["Define alveolectomy.", "Which jaw is Dean's technique used in?", "When is alveoloplasty delayed?"],
        ),
        [
            ("Definitions", """(`OMS Reference` [p625-p626])

> **Alveolectomy:** "Surgical removal or trimming of the alveolar process is termed as alveolectomy." (`OMS Reference` [p625])

> **Alveoloplasty:** "Alveoloplasty refers to surgical recontouring of the alveolar process." (`OMS Reference` [p625])

**Alveolectomy (labial):** after extraction, sharp margins at the interdental, interseptal or labiobuccal crest are trimmed with a rongeur or round bur and smoothed with a bone file, judiciously and minimally; **too much bone loss gives a poor denture base** (Figs 36.2A to E).

**Aim of alveoloplasty:** take care of bony projections, sharp crestal bone or undercuts, and recontour the ridge for the best tissue contour for denture support while keeping as much bone and soft tissue as possible (broad ridges give maximum distribution of masticatory load). **Cancellous bone resorbs faster than compact bone.**"""),
            ("Primary (Simple) Alveoloplasty", """(`OMS Reference` [p626]; Figs 36.3A, B)

**Primary alveoloplasty is always done at the time of single or multiple extractions.** Conservation is the key. Minimum resorption occurs if, after simple extraction, **digital compression of the alveolar cortices** is done immediately: **simple compression alveoloplasty.**

**Multiple adjacent extractions** (no other bony irregularity):

1. Extract the teeth.
2. Compress buccal and lingual plates with firm digital pressure.
3. Reposition the gingiva and palpate the whole ridge for sharp spicules or undercuts.
4. Trim with rongeur and smooth edges with a bone file.
5. Trim excess redundant tissue with surgical scissors and place interrupted sutures.

- Undercuts can be removed by raising a **mucoperiosteal flap** and reducing the buccal cortex with rongeurs or a rotary bur.
- In **severe periodontitis**, alveoloplasty is done **4 to 6 weeks after** multiple extractions."""),
            ("Intraseptal (Dean's) Alveoloplasty", """(`OMS Reference` [p626-p628]; Figs 36.4A to G)

**Features and indications**

- Used in the **maxilla only** (mainly anterior); usually to reduce **gross maxillary overjet.**
- Reduces the volume of cancellous bone while keeping the stress bearing cortical bone intact.
- **No mucoperiosteal flap**; done immediately after extraction of anterior teeth (or early postextraction).
- Keeps periosteal attachment to the labial plate (less resorption, better remodelling).
- Reduces a buccal undercut or labial prominence without significantly reducing ridge height; **less resorption than buccal reduction; best long-term results.**
- Indicated when bone height is adequate but a buccal undercut is present on the maxillary ridge.
- Two steps: (1) removal of intraseptal bone, (2) repositioning of the labial cortex. An immediate denture can be planned.

**Procedure**

1. Atraumatic extraction, sparing the labial cortex.
2. Cut the interdental septal bone canine to canine with a straight fissure bur or rongeur.
3. With the same bur make **vertical cuts only in the labial cortex** at the distal end of both canine sockets, without perforating labial mucosa.
4. With periosteal elevator/osteotome at the base of the canine sockets, **fracture the labial cortex** (greenstick fracture, attached to labial mucosa).
5. Compress the fractured cortex palatally with digital pressure so labial and palatal plates approximate.
6. File sharp margins at the new crest.
7. Interrupted or continuous suturing; prefabricated splint may be placed (Fig. 36.4G)."""),
            ("Obwegeser's Modification (1966)", """(`OMS Reference` [p628]; Figs 36.5A to G)

**Repositioning of both labial and palatal cortices**, used when maxillary overjet is gross and compression of the labial cortex alone is not enough.

1. After cutting the intraseptal bone, widen the socket base with an **inverted cone vulcanite bur.**
2. With a small disk or bur make **horizontal cuts** at the base of the sockets in labial and palatal cortices.
3. With a straight fissure bur make **vertical cuts** bilaterally in both cortices distal to the canine sockets.
4. Compress both cortices together with digital pressure and suture.

**Immediate denture:** make it in **clear acrylic** as a template for pressure points; trim blanching areas before suturing and check that the denture does not rock."""),
            ("Alveoloplasty after Postextraction Healing (Secondary)", """(`OMS Reference` [p628])

Teeth extracted at different times leave an irregular ridge, knife-edged or with painful spicules.

1. Crestal incision; reflect the mucoperiosteal flap carefully (sharp points make separation difficult; sideways separation with a periosteal elevator helps); releasing incisions if needed.
2. Trim sharp areas or large undercuts with rongeur or round bur.
3. Suture."""),
        ],
        [("Dean's Technique versus Buccal Cortex Reduction", ["Feature", "Intraseptal (Dean)", "Buccal reduction"],
          [["Flap", "Not raised", "Mucoperiosteal flap raised"], ["Periosteum on labial plate", "Maintained", "Stripped"],
           ["Ridge height and resorption", "Height kept; less resorption", "More resorption"], ["Source", "OMS Reference [p626]", ""]])],
        "Dean's alveoloplasty in steps: extraction sockets, septal bone removal canine to canine, distal vertical labial cuts, greenstick fracture and compression, sutures.",
        [
            ("Define alveolectomy.", "Surgical removal or trimming of the alveolar process. [p625]"),
            ("Define alveoloplasty.", "Surgical recontouring of the alveolar process. [p625]"),
            ("What happens with over-trimming?", "A poor denture base results. [p625]"),
            ("What is simple compression alveoloplasty?", "Digital compression of alveolar cortices immediately after extraction. [p626]"),
            ("Which bone resorbs faster?", "Cancellous bone. [p626]"),
            ("When is primary alveoloplasty done?", "At the time of single or multiple extractions. [p626]"),
            ("When in severe periodontitis?", "4 to 6 weeks after multiple extractions. [p626]"),
            ("Main indication of Dean's technique?", "Reduction of gross maxillary overjet or labial undercut with adequate height. [p626]"),
            ("Is a flap raised in Dean's technique?", "No; periosteum stays on the labial plate. [p626]"),
            ("Where are the vertical cuts made?", "In the labial cortex only, distal to both canine sockets. [p626]"),
            ("What kind of fracture is produced?", "Greenstick fracture of labial cortex attached to mucosa. [p628]"),
            ("Obwegeser's modification of 1966?", "Both labial and palatal cortices are repositioned for gross overjet. [p628]"),
            ("Which bur widens the socket base?", "Inverted cone vulcanite bur. [p628]"),
            ("Why a clear acrylic immediate denture?", "To show pressure areas as blanching. [p628]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "prepros_ch36_genial_tubercle_mylohyoid_ridge_and_tori",
        "Unfavorable Undercuts and Exostoses: Genial Tubercle, Mylohyoid Ridge, Palatal and Mandibular Tori",
        "10 min read",
        [
            "Severe atrophy (Type 3 or 4) exposes lingual prominences: genial tubercle and sharp mylohyoid ridge, causing unstable painful dentures and ulceration (OMS Reference, p628).",
            "Torus: exostosis of cortical or cortico-cancellous bone, localized, usually benign, asymptomatic and slow growing; origin unknown (p630).",
            "Palatal torus: midline, 20% females and 10% males; mandibular torus: 8% of population, equal sexes, bilateral lingual premolar region in 80% (p630).",
            "Palatal torus is never excised en masse, because of the nasal floor: divide into segments with a bur and remove with chisel and mallet (p631-p632).",
            "Mandibular torus: lingual flap only, groove on the medial aspect, cleavage with osteotome; danger to the submandibular duct and floor of mouth (p632-p633).",
        ],
        "The two feared complications are oronasal perforation on the palate (hence sectioning the torus) and life-threatening floor of mouth hemorrhage or infection with airway obstruction after mandibular torus surgery.",
        (
            ["Define torus. Give the indications, technique and complications of removal of palatal and mandibular tori."],
            ["Reduction of genial tubercles.", "Mylohyoid ridge reduction.", "Indications for removal of tori.", "Palatal torus."],
            ["Incidence of mandibular tori?", "Which block for palatal torus removal?", "Why is a palatal torus not removed in one piece?"],
        ),
        [
            ("Elimination of Unfavorable Undercuts", """(`OMS Reference` [p628])

With severe mandibular atrophy (type 3 or 4), prominences hinder denture construction, usually on the **lingual aspect:** genial tubercle and sharp mylohyoid ridge. The patient wearing old dentures presents with instability, severe lingual pain at the mylohyoid ridge, sometimes ulceration or inflammation. **Ask the patient to stop using the dentures** and plan surgery."""),
            ("Reduction of the Genial Tubercles", """(`OMS Reference` [p628]; Fig. 36.6)

The genial tubercles (bony attachment of the **genioglossus**) come to lie almost at the crest; the shelf-like projection dislodges the lower denture with the slightest tongue movement (no lingual peripheral seal) and often ulcerates.

1. Local anesthetic infiltration; **crestal incision canine to canine.**
2. **No labial reflection.**
3. Full thickness mucoperiosteal flap to expose the tubercle.
4. Remove the muscle attachment by sharp dissection.
5. Excise the tubercle with rotary instruments or rongeurs; smooth with bone file.
6. Copious irrigation and suturing."""),
            ("Reduction of the Mylohyoid Ridge", """(`OMS Reference` [p628-p630]; Figs 36.7A to E)

Usually a concavity lies just below the crest with a prominent mylohyoid ridge below. Done under **pterygomandibular block.**

1. Crestal incision in the posterior ridge.
2. **Oblique releasing incision at the distal end toward the buccal cheek**, to avoid the **lingual nerve.**
3. Reflect the mucoperiosteal flap lingually to expose the medial surface at the ridge.
4. Protect floor of mouth tissue and lingual mucoperiosteum with the flat blade of a tongue depressor between flap and bone.
5. Dissect mylohyoid fibers away and reduce the ridge with osteotome or round bur; smooth with bone file.
6. Return the flap, check the whole lingual vestibule with digital pressure for sharp areas, suture."""),
            ("Tori: Definition, Sites, Incidence and Indications for Removal", """(`OMS Reference` [p630])

> **Torus** "is exostosis/overgrowth of cortical/cortico-cancellous bone, which is localized to particular area, usually benign and asymptomatic and slow growing. Origin is unknown." (`OMS Reference` [p630])

| Feature | Maxillary (palatal) torus | Mandibular torus |
|---|---|---|
| Site | Midline of palate | Lingual, premolar region |
| Incidence | **20% females, 10% males** | **8%** of population, equal in both sexes |
| Form | Single smooth elevation to multiloculated pedunculated masses (single-domed, spindle-shaped, nodular, lobular, multiple) | **Bilateral in 80%**; single, multiple or multilobulated |

With teeth present tori are of no consequence and usually cause no speech problem; after extraction an upper denture or lower partial/full denture cannot be made unless they are excised.

**Indications for reduction or excision:** extremely large torus filling the palatal vault; large torus extending beyond the postdam area; ulceration, trauma or hyperkeratinization of the mucosa; deep bony undercuts; interference with speech or deglutition; psychological reasons (cancer phobia); food lodgement under folds and projections."""),
            ("Excision of Palatal Torus", """(`OMS Reference` [p630-p632]; Figs 36.8, 36.9)

1. **Bilateral greater palatine and incisive nerve block.**
2. **Anteroposterior linear midline incision**, with **Y-shaped releasing incisions** at one or both ends.
3. Handle the thin lobulated mucosa carefully; raise two mucoperiosteal flaps from the midline sideways; retraction sutures on both.
4. **Never excise en masse** (proximity to nasal floor: oronasal communication).
5. Divide into segments with a bur (vertical and horizontal cuts) and remove pieces with chisel and mallet.
6. Finish with a large round bur used judiciously; trim excess soft tissue.
7. Continuous **over and under** suture with fine absorbable material on an atraumatic needle.
8. Prefabricated acrylic stent or iodoform tie-over pack to prevent hematoma.

**Complications** `[p632]`: intraoperative: bleeding from greater palatine vessels, fracture of the palatal shelf, oronasal or oroantral perforation. Postoperative: hematoma, sloughing/necrosis of palatal mucosa, gaping or nonhealing wound, oroantral/oronasal fistula."""),
            ("Excision of Mandibular Tori", """(`OMS Reference` [p632-p633]; Figs 36.10A, B)

1. **Pterygomandibular block with local infiltration.**
2. Edentulous: incision over the alveolar ridge in the lower premolar region. Dentulous: **lingual sulcus incision without releasing incision** (prevents lingual nerve damage).
3. Raise the flap **only on the lingual aspect**, without perforating over the torus.
4. With a bur make a **purchase groove** on the medial aspect of the torus, parallel to the medial surface of the mandible, base to superior margin.
5. Place an osteotome in the groove and tap gently to cleave off the whole torus.
6. Smooth with round bur/bone file; irrigate and suture.

**Complications:** intraoperative: injury to the **submandibular salivary duct**, excessive bleeding, laceration of the mylohyoid, tearing of the flap. Postoperative `[p633]`: **life-threatening hemorrhage in the floor of the mouth, infection, airway obstruction** (as printed)."""),
        ],
        [("Palatal versus Mandibular Torus Excision", ["Feature", "Palatal", "Mandibular"],
          [["Anesthesia", "Bilateral greater palatine and incisive blocks", "Pterygomandibular block and infiltration"],
           ["Incision", "Midline with Y releases", "Crestal (edentulous) or lingual sulcus without release"],
           ["Removal", "Sectioned into pieces", "Single piece cleaved with osteotome"],
           ["Main danger", "Oronasal perforation", "Submandibular duct, floor of mouth hemorrhage"],
           ["Source", "OMS Reference [p630-p633]", ""]])],
        "palatal torus incision (midline with Y releasing ends) and segmental sectioning, plus the lingual groove and osteotome for a mandibular torus.",
        [
            ("Define torus.", "Localized exostosis of cortical or cortico-cancellous bone, usually benign, asymptomatic, slow growing, of unknown origin. [p630]"),
            ("Incidence of palatal torus?", "20% in females, 10% in males. [p630]"),
            ("Incidence of mandibular tori?", "8% of the population, equal sex incidence, bilateral in 80%. [p630]"),
            ("Give four indications for torus removal.", "Large torus filling the vault or crossing the postdam, ulceration, deep undercuts, interference with speech or swallowing, cancer phobia, food lodgement. [p630]"),
            ("Which blocks for palatal torus?", "Bilateral greater palatine and incisive. [p630]"),
            ("Why section a palatal torus?", "To avoid oronasal communication through the nasal floor. [p631-p632]"),
            ("Which suture is used on the palate?", "Continuous over and under with fine absorbable material. [p632]"),
            ("Which duct is at risk in mandibular torus surgery?", "Submandibular salivary duct. [p632]"),
            ("Why no releasing incision in dentulous patients?", "To prevent lingual nerve damage. [p632]"),
            ("What attaches to the genial tubercle?", "Genioglossus muscle. [p628]"),
            ("Why does a prominent genial tubercle dislodge the denture?", "Tongue movement lifts it since there is no lingual seal. [p628]"),
            ("Releasing incision for mylohyoid ridge reduction?", "Distal, oblique, toward the buccal cheek, avoiding the lingual nerve. [p628]"),
            ("Anesthesia for mylohyoid ridge reduction?", "Pterygomandibular block. [p628]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "prepros_ch36_tuberosity_reduction_and_soft_tissue_surgery",
        "Maxillary Tuberosity Reduction and Soft Tissue Surgery: Flabby Ridge, Denture Hyperplasia, Epulis Fissurata, Papillary Hyperplasia",
        "8 min read",
        [
            "Excess tuberosity bone or soft tissue can leave insufficient interarch space for a lower denture; take OPG or periapical films for bone, soft tissue and sinus floor (OMS Reference, p633).",
            "Tuberosity reduction uses crestal elliptical incisions from tuberosity to premolar area with tangential submucosal wedge removal (p633).",
            "Flabby crestal tissue: maxilla at the enlarged tuberosity, mandible at the enlarged retromolar pad (p634-p635).",
            "Epulis fissurata is excess pedunculated vestibular tissue from an overextended or ill-fitting denture: sharp excision, electrocautery, cryosurgery or laser (p635).",
            "Palatal papillary hyperplasia: chronic denture irritation with possible Candida; relieve denture, give antifungal, then supraperiosteal excision with electrocautery (p635).",
        ],
        "For every denture-induced soft tissue lesion, stop or relieve the offending denture first; excision under a denture that still traumatizes will simply recur.",
        (
            ["Describe the soft tissue preprosthetic surgeries of the alveolar ridge and tuberosity."],
            ["Maxillary tuberosity reduction.", "Epulis fissurata.", "Palatal papillary hyperplasia.", "Flabby ridge."],
            ["Which nerve blocks for tuberosity reduction?", "What is done if the sinus is perforated?", "Common site of redundant tissue in the mandible?"],
        ),
        [
            ("Maxillary Tuberosity: Problem, Investigation and Aims", """(`OMS Reference` [p633]; Figs 36.11, 36.12)

Excess horizontal and vertical bony or soft tissue in the tuberosity may interfere with denture construction: bony undercut, mobile or redundant soft tissue or hyperplastic fibrous tissue (or both), protruding into the intermaxillary space so there is **insufficient space for the lower denture.**

**Radiographs** (OPG or intraoral periapical): extent of bone and soft tissue; level of the maxillary sinus floor.

**Aims:** remove bony/soft tissue irregularities; create adequate interarch space posteriorly."""),
            ("Tuberosity Reduction Technique", """(`OMS Reference` [p633-p634])

1. LA: infiltration, or **posterior superior alveolar and greater palatine blocks.**
2. **Crestal elliptical incisions** from the tuberosity to the premolar area.
3. Undermine the mucoperiosteum and remove the tissue between the incisions.
4. **Fibrous excess:** thin the medial margins of both incisions tangentially, removing a wedge of fibrous tissue down to the crest.
5. **Mainly bony excess:** reflect the rest of the mucoperiosteum to the vestibular depth.
6. Remove excess bone or buccal exostosis from the crest and buccal plate (if undercut) with chisel, mallet or burs.
7. Trim excess soft tissue along the incision edges.
8. Suture and place a stent.
9. **Sinus perforation:** place a **collagen matrix** before suturing."""),
            ("Removal of Redundant Crestal Soft Tissue (Flabby Ridge)", """(`OMS Reference` [p634-p635]; Figs 36.13)

Fibrous hyperplastic tissue gives a **flabby, wobbly ridge** and, whether dense fibromatous or soft redundant, an unstable denture base. Sites: **maxilla: enlarged tuberosity; mandible: enlarged retromolar pad.**"""),
            ("Denture Granuloma or Hyperplasia", """(`OMS Reference` [p635])

Seen on the palate, at the vestibular depth (obliterating the sulcus) or lingual to lower dentures; inflamed, fibrous and hyperplastic.

- **Elliptical incisions** on either side, then **submucosal resection** of excess tissue by tangential excision, or two parallel incisions on buccal and lingual aspects.
- The patient must **stop using the ill-fitting denture.**"""),
            ("Epulis Fissurata and Palatal Papillary Hyperplasia", """(`OMS Reference` [p635])

**Epulis fissurata:** benign, pedunculated excess or redundant tissue of the vestibule, frequently from an overextended denture border or ill-fitting denture. Treatment: **sharp excision, electrocauterization, cryosurgery or laser excision.**

**Palatal papillary hyperplasia:** chronic irritation under an ill-fitting denture, possibly with superimposed **Candida** infection. Relieve the denture in the area, prescribe **antifungals** before excision, then **supraperiosteal excision with electrocautery.**"""),
        ],
        [("Epulis Fissurata versus Palatal Papillary Hyperplasia", ["Feature", "Epulis fissurata", "Papillary hyperplasia"],
          [["Site", "Vestibule", "Palate"], ["Cause", "Overextended or ill-fitting denture", "Chronic irritation under denture, Candida"],
           ["Treatment", "Sharp, cautery, cryo or laser excision", "Relieve denture, antifungal, supraperiosteal electrocautery excision"], ["Source", "OMS Reference [p635]", ""]])],
        "the elliptical crestal incision over the tuberosity with tangential wedge removal and closure.",
        [
            ("Why reduce the maxillary tuberosity?", "Excess tissue leaves insufficient interarch space for the lower denture. [p633]"),
            ("What do radiographs show before surgery?", "Extent of bone and soft tissue and the sinus floor level. [p633]"),
            ("Which blocks are used?", "Posterior superior alveolar and greater palatine, or infiltration. [p633]"),
            ("Incision for tuberosity reduction?", "Crestal elliptical incision from tuberosity to premolar area. [p633]"),
            ("How is fibrous excess removed?", "Tangential thinning of medial margins to remove a wedge down to bone. [p633]"),
            ("Instruments for bony excess?", "Chisel, mallet or burs. [p633-p634]"),
            ("Management of sinus perforation?", "Collagen matrix before suturing. [p634]"),
            ("Mandibular site of redundant crestal tissue?", "Enlarged retromolar pad. [p635]"),
            ("Define epulis fissurata.", "Benign pedunculated redundant vestibular tissue related to an overextended or ill-fitting denture. [p635]"),
            ("Modes of excising epulis fissurata?", "Sharp excision, electrocautery, cryosurgery, laser. [p635]"),
            ("Organism in papillary hyperplasia?", "Superimposed Candida. [p635]"),
            ("First step in denture hyperplasia?", "Stop using the ill-fitting denture. [p635]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "prepros_ch36_frenectomy_labial_and_lingual",
        "Frenectomy: Maxillary Labial and Lingual Frenum (Ankyloglossia), Techniques and Complications",
        "7 min read",
        [
            "A frenal attachment is a thin band of fibrous tissue and a few muscle fibers covered by mucous membrane (OMS Reference, p635).",
            "Indication: high labial or buccal bands near the crest displace dentures or ulcerate; relieve the border or, if persistent, do frenectomy (p635).",
            "Labial frenum: cross-diamond excision when tissue is ample; Z-plasty for broad frenum with short vestibule; V-Y for localized lengthening; semilunar supraperiosteal for broad premolar-molar frena (p635-p636).",
            "Lingual frenum (tongue tie, ankyloglossia): aim is speech, denture construction and tongue mobility; bilateral lingual nerve block and infiltration (p636).",
            "Complications: superior lingual vessels, Wharton's duct or papilla, floor of mouth hematoma, pain, restricted tongue movement, partial dysphasia (p637).",
        ],
        "In lingual frenectomy the structure to protect is the submandibular duct orifice beside the frenum; the two hemostats mark the limits of the diamond and keep the incision away from it.",
        (
            ["Describe the indications and techniques of labial and lingual frenectomy with their complications."],
            ["Labial frenectomy.", "Z-plasty in frenectomy.", "Ankyloglossia.", "Complications of lingual frenectomy."],
            ["Define frenal attachment.", "Which incision suits a broad frenum with shallow vestibule?", "Which block is used for lingual frenectomy?"],
        ),
        [
            ("Definition and Indications", """(`OMS Reference` [p635])

> **Frenal attachment** "is a thin band of fibrous tissue and a few muscle fibers covered by mucous membrane." (`OMS Reference` [p635])

The **maxillary midline frenum** is most common; lingual frenum in some patients; maxillary and mandibular frena also in premolar-molar areas.

**Indications:** high labial frena or fibrous bands near the crest in buccal regions often displace dentures in function and may ulcerate from denture impingement. One option is to relieve the denture border; for persistent problems, **frenectomy.**"""),
            ("Maxillary Midline (Labial) Frenectomy", """(`OMS Reference` [p635-p636]; Figs 36.14A to C)

It usually extends from the upper lip to the crest and sometimes to the incisive papilla.

**Cross-diamond excision** (ample tissue): grasp the base of the frenum at the crest with a hemostat, incise below and above the hemostat, excise the fibrous band, close with interrupted sutures; the small defect at the crest may granulate.

**Z-plasty:** when the frenum is **broad and the vestibule short**; removes the frenum and deepens the vestibule (some vertical lengthening) and lessens tension of the scar band.

**V-Y incision:** for lengthening a localized area.

**Broad premolar-molar frena:** semilunar incision at the mucogingival junction with **supraperiosteal dissection**; suture the superior edge to periosteum at the depth of the vestibule; the raw area below heals by secondary epithelialization; a **prefabricated stent** is necessary."""),
            ("Lingual Frenectomy", """(`OMS Reference` [p636-p637]; Figs 36.15, 36.16)

The lingual frenum attaches to the alveolar crest and joins the tongue below its tip in edentulous patients; in dentulous patients it attaches to the lingual gingiva behind the mandibular incisors. Also called **tongue tie or ankyloglossia.**

**Aims:** correct speech; before denture construction; improve tongue mobility.

**Technique**

1. **Bilateral lingual nerve block** with local infiltration.
2. **Tongue traction suture** for visibility, control and stabilization.
3. One hemostat at the anterior attachment of the frenum to the tongue, another at the inferior attachment to the ridge.
4. **Cross-diamond incision** along the edges of both hemostats.
5. Submucosal dissection on both sides to undermine lingual and sublingual mucosa.
6. Dissect genioglossus fibers if necessary; **avoid the submandibular duct orifice.**
7. Suture in a vertical manner."""),
            ("Complications of Lingual Frenectomy", """(`OMS Reference` [p637])

- **Intraoperative:** injury to superior lingual vessels; injury to Wharton's duct or papilla.
- **Postoperative:** hematoma in the floor of the mouth; pain and restricted tongue movements; partial dysphasia."""),
        ],
        [("Frenectomy Incisions", ["Technique", "Use"],
          [["Cross-diamond", "Ample tissue; also lingual frenum"], ["Z-plasty", "Broad frenum with short vestibule"],
           ["V-Y", "Lengthening a localized area"], ["Semilunar supraperiosteal with stent", "Broad premolar-molar frena"], ["Source", "OMS Reference [p635-p637]"]])],
        "cross-diamond, Z-plasty and V-Y incisions with their closures.",
        [
            ("Define a frenal attachment.", "Thin band of fibrous tissue and a few muscle fibers covered by mucous membrane. [p635]"),
            ("Commonest frenum operated?", "Maxillary midline frenum. [p635]"),
            ("Indication for frenectomy?", "Persistent denture displacement or ulceration from a high attachment. [p635]"),
            ("Incision when tissue is plentiful?", "Cross-diamond excision. [p635]"),
            ("When is Z-plasty used?", "Broad frenum with short vestibule. [p636]"),
            ("What does V-Y achieve?", "Localized lengthening. [p636]"),
            ("Broad buccal frenum technique?", "Semilunar incision, supraperiosteal dissection, stent, secondary epithelialization. [p636]"),
            ("Other name of tongue tie?", "Ankyloglossia. [p636]"),
            ("Aims of lingual frenectomy?", "Correct speech, prepare for dentures, improve tongue mobility. [p636]"),
            ("Block for lingual frenectomy?", "Bilateral lingual nerve block with infiltration. [p636]"),
            ("Which orifice must be protected?", "Submandibular (Wharton's) duct. [p637]"),
            ("Direction of closure?", "Vertical. [p637]"),
        ],
    ),
]
