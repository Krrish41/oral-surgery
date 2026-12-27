# -*- coding: utf-8 -*-
"""Chapter 27, part A: basis, protocol and mandibular body procedures (OMS Reference, PDF pages 449-459)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.orthog_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "orthog_ch27_history",
        "Orthognathic Surgery: Indications, History and Biological Basis",
        "12 min read",
        [
            "Simple splitting of bone is osteotomy; removal of part of the bone is ostectomy (OMS Reference, p449).",
            "Hullihen did the first anterior mandibular osteotomy in 1849; Blair the St Louis operation in 1897 (p449).",
            "Obwegeser published the intraoral sagittal split in 1955 (p449).",
            "Bell (1969-1975, rhesus monkeys): one intact soft tissue pedicle maintains the blood supply of the segment (p450).",
        ],
        "Keep at least one soft tissue pedicle on every segment: it is the whole biological licence for the operation.",
        (
            ["Discuss the historical development and biological basis of orthognathic surgery."],
            ["Biological basis of osteotomies (Bell's studies).", "History of orthognathic surgery."],
            ["Differentiate osteotomy and ostectomy.", "What is the St Louis operation?", "Who introduced miniplate fixation in orthognathic surgery?"],
        ),
        [
            ("Definition and Indications", """(`OMS Reference` [p449])

> **Orthognathic surgery:** "Orthognathic surgery is the surgical procedure carried out to to correct the dentofacial deformities, which are not amenable to orthodontic treatment." (the doubled "to" is in the source)

It is used to improve or correct:

1. Gross jaw bone discrepancies in the anteroposterior, vertical or transverse plane.
2. Facial skeletal discrepancies associated with documented sleep apnea, airway defects and soft tissue discrepancies.
3. Facial skeletal discrepancies associated with documented temporomandibular joint pathology."""),
            ("Osteotomy and Ostectomy", """(`OMS Reference` [p449-p450])

> **Osteotomy and ostectomy:** "Simple splitting of the bone is known as osteotomy and removal of part of the bone is known as ostectomy."

- In orthognathic surgery the jaw bones are intentionally sectioned at various sites and repositioned at the desired position."""),
            ("History", """(`OMS Reference` [p449], with Table 27.1)

- **1849, Hullihen** (USA): first anterior mandibular osteotomy, for facial distortion from severe burns.
- The early work was in **St. Louis**, by the orthodontist **Edward Angle** and the surgeon **Blair**.
- **1897, Blair:** osteotomy of the mandibular body, the "**St Louis operation**"; 1907, first to describe several operative techniques. He was the first surgeon to realize the value of orthodontist and surgeon cooperation: "Treating the skeletal deformities is really surgical work, but the earlier a competent, congenial orthodontist is associated with the case, the better it will be for both the surgeon and the patient."
- **1955, Trauner** (Vienna): inverted L osteotomy of the ramus for prognathism; he trained Kole and **Hugo Obwegeser**, who gave the decisive boost to orthognathic surgery.

| Year | Author | Contribution |
|---|---|---|
| 1921 | Cohn-Stock | Anterior maxillary osteotomies (two stage) |
| 1935 | Wassmund | One stage anterior maxillary osteotomy |
| 1952 | Converse | Step osteotomy of mandibular body for prognathism |
| 1954 | Caldwell-Letterman | Vertical subsigmoid osteotomy of ramus |
| 1955 | Schuchardt | Posterior maxillary osteotomy |
| 1955 | Obwegeser | Intraoral sagittal split of the mandible |
| 1958 | Dal Pont | Modified intraoral sagittal split |
| 1959 | Kole | First bimaxillary surgery for bimaxillary protrusion; open bite closure and genioplasty |
| 1968 | Hunsuck | Further modified sagittal split |
| 1969 | Obwegeser | Large series of Le Fort I osteotomies |
| 1970 | Obwegeser | Two-jaw surgery |
| 1974 | Spiessel | First rigid fixation in orthognathic surgery |
| 1979 | Luhr | Miniplate fixation |

**Source note (extra):** the text elsewhere gives 1959 for Schuchardt (p473), 1957 for Obwegeser and Trauner's sagittal split and 1961 for Dal Pont's change (p465)."""),
            ("Biological Basis", """(`OMS Reference` [p450])

- Maxillary osteotomies became popular after **Bell's** studies on **rhesus monkeys, 1969 to 1975**, on revascularization and bone healing.
- The blood supply of the osteotomized segment is maintained adequately if **at least one soft tissue pedicle** is preserved intact.
- As long as the maxilla is pedicled to the **palatal mucosa and the labial gingiva and mucosa**, downfracture with complete mobilization keeps an adequate blood supply.
- Vessels of the anterior maxilla shown (Fig. 27.1): labial artery, apical vessels, intra-alveolar vessels, palatal plexus, periodontal plexus, gingival plexus, pulp vessels, with anastomoses."""),
        ],
        [("Osteotomy versus ostectomy", ["Feature", "Osteotomy", "Ostectomy"],
          [["Meaning", "Splitting bone", "Removing part of bone"]])],
        "a maxilla and mandible with their soft tissue pedicles and the anastomosing labial, palatal, periodontal and gingival plexuses.",
        [
            ("Define osteotomy.", "Simple splitting of the bone"),
            ("Define ostectomy.", "Removal of part of the bone"),
            ("Who did the first anterior mandibular osteotomy?", "Hullihen, 1849"),
            ("What is the St Louis operation?", "Blair's osteotomy of the mandibular body, 1897"),
            ("Who described inverted L osteotomy in 1955?", "Trauner"),
            ("Who published the intraoral sagittal split?", "Obwegeser, 1955"),
            ("Who first did bimaxillary surgery for protrusion?", "Kole, 1959"),
            ("Who introduced two-jaw surgery?", "Obwegeser, 1970"),
            ("Who first applied rigid fixation?", "Spiessel, 1974"),
            ("Who introduced miniplates?", "Luhr, 1979"),
            ("Whose animal studies gave the biological basis?", "Bell, on rhesus monkeys"),
            ("Minimum needed to keep a segment alive?", "At least one intact soft tissue pedicle"),
            ("Which pedicles keep a downfractured maxilla alive?", "Palatal mucosa and labial gingiva and mucosa"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "orthog_ch27_protocol",
        "Protocol, Classification of Procedures and Soft Tissue Incisions",
        "13 min read",
        [
            "Subapical cuts stay at least 4-5 mm away from tooth apices (OMS Reference, p450).",
            "Cut under constant normal saline irrigation and aim for class I canine and molar occlusion (p450).",
            "Body osteotomies and genioplasty use an intraoral degloving incision (p450).",
            "Extraoral ramus approaches: submandibular Risdon's or postramal Hind's incision (p451).",
        ],
        "Plan the incision for the blood supply first and the access second.",
        (
            ["Classify orthognathic osteotomy procedures and describe the protocol and incisions."],
            ["Principles of osteotomy.", "Soft tissue incisions for orthognathic surgery."],
            ["Safe distance from apices?", "Incision for an intraoral ramus osteotomy?", "Which extraoral incision is more cosmetic?"],
        ),
        [
            ("Protocol for Osteotomies", """(`OMS Reference` [p450])

1. Design the soft tissue incision to keep adequate collateral blood supply to the segment and avoid vital structures.
2. Provide optimum exposure.
3. Minimum or judicious periosteal stripping.
4. Gentle soft tissue handling.
5. Cut without damaging the neurovascular bundle; determine the exact bone cutting by **mock surgery** and prepare an **occlusal guide splint**.
6. Cut under **constant irrigation with normal saline**.
7. Plan interdental cuts without damaging the periodontium of adjoining teeth.
8. Keep subapical cuts at least **4 to 5 mm** from the apices.
9. Remove all bony interferences while approximating.
10. Approximate with broad bony contact and **stable fixation**.
11. Approximate ideally in **class I canine and molar** occlusion.
12. Adequate soft tissue cover to prevent dehiscence.
13. Proper follow up."""),
            ("Classification (Table 27.2)", """(`OMS Reference` [p451])

**1. Mandibular body osteotomies**

- I. Intraoral body osteotomies: anterior body, posterior body, midsymphysis.
- II. Segmental subapical: anterior, posterior, total.
- III. Genioplasties (horizontal osteotomy of chin): augmentation, reduction, straightening, lengthening.

**2. Mandibular ramus osteotomies**

- I. Subcondylar ramus osteotomy: extraoral subsigmoid, intraoral subsigmoid, arching ramus osteotomy (extraoral).
- II. Intraoral modified sagittal split osteotomy.

**3. Maxillary osteotomies (intraoral)**

- I. Segmental: single tooth dento-osseous, interdental, anterior maxillary, posterior maxillary.
- II. Total (Le Fort I): superior repositioning; superior repositioning leaving nasal floor intact (horseshoe); advancement (with expansion or narrowing); inferior repositioning; levelling."""),
            ("Soft Tissue Incisions", """(`OMS Reference` [p450-p452])

| Procedure | Incision |
|---|---|
| All body osteotomies including genioplasty | Intraoral "degloving" vestibular incision, extent by site |
| Intraoral ramus osteotomy | Like that for an impacted lower third molar |
| Extraoral ramus osteotomy | Submandibular **Risdon's** or postramal **Hind's** (Irby's), the latter more cosmetic |
| Anterior maxillary | Three small horizontal vestibular incisions: canine to second premolar each side and one midline over the anterior nasal spine; tunnel to pyriform aperture and premolar sites; palatal pedicle intact |
| Interdental | The same type |
| Posterior maxillary | Buccal vestibular incision from first molar to tuberosity |
| Total maxillary | Complete vestibular incision from first molar to first molar, or three small ones (midline, and second premolar towards third molar each side) with tunnelling; palatal pedicle intact |

In the three incision anterior maxillary approach the horizontal central incision is sutured vertically to lengthen the lip and prevent scar contraction."""),
        ],
        [("Intraoral versus extraoral ramus access", ["Feature", "Intraoral", "Extraoral"],
          [["Incision", "Third molar type", "Risdon's or Hind's"], ["Scar", "None", "External"]])],
        "a chart of the three groups of osteotomy (mandibular body, ramus, maxilla) with their procedures.",
        [
            ("Irrigant during cuts?", "Normal saline"),
            ("Safe distance of subapical cuts from apices?", "At least 4 to 5 mm"),
            ("Ideal occlusion at approximation?", "Class I canine and molar"),
            ("How much periosteal stripping?", "Minimum or judicious"),
            ("What prevents wound dehiscence?", "Adequate soft tissue coverage"),
            ("Incision for genioplasty?", "Degloving vestibular incision"),
            ("Incision for intraoral ramus osteotomy?", "Like impacted lower third molar incision"),
            ("Submandibular ramus incision is named?", "Risdon's"),
            ("Postramal incision is named?", "Hind's (Irby's)"),
            ("Posterior maxillary access?", "Buccal vestibule, first molar to tuberosity"),
            ("Which pedicle stays intact in total maxillary surgery?", "Palatal"),
            ("Why suture the midline vertically?", "Lip lengthening and less scar contraction"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "orthog_ch27_body",
        "Mandibular Body Osteotomies: Anterior, Posterior and Midsymphysis",
        "12 min read",
        [
            "Anterior to the mental foramen is an anterior body osteotomy; posterior to it is a posterior body osteotomy (OMS Reference, p452).",
            "Anterior body osteotomy uses a first or second premolar extraction site (p453).",
            "Posterior body osteotomy: preserving the neurovascular bundle is of utmost importance (p453).",
            "Midsymphysis osteotomy widens or narrows the anterior arch (p452, p454).",
        ],
        "A step cut instead of a straight vertical one spares the mental nerve and gives better bone contact.",
        (
            ["Describe the mandibular body osteotomies with indications and technique."],
            ["Anterior body osteotomy.", "Posterior body osteotomy.", "Midsymphysis osteotomy."],
            ["Where may body osteotomies be placed?", "Which teeth are removed in anterior body osteotomy?", "How is the superior margin fixed?"],
        ),
        [
            ("Sites and Definitions", """(`OMS Reference` [p452])

Body osteotomies can be done between adjacent teeth, through a pre-existing edentulous space or through extraction sites.

- Anterior to the mental foramen: **anterior body osteotomy**.
- Posterior to the mental foramen: **posterior body osteotomy**.
- **Midsymphysis osteotomy** widens or narrows the anterior arch width.
- Posterior body osteotomy corrects the level of the posterior segment, posterior cross bite or lingual inclination."""),
            ("Anterior Body Osteotomy: Indications", """(`OMS Reference` [p452-p453])

- Mandibular prognathism with functional posterior occlusion.
- Class III malocclusion with or without anterior open bite where the posterior cross bite is dental (correctable by orthodontics).
- Removal of **first or second premolars** is needed to correct the anterior cross bite."""),
            ("Anterior Body Osteotomy: Technique", """(`OMS Reference` [p453])

1. Two small vestibular incisions bilaterally in the first and second premolar region, leaving attached gingiva intact.
2. Mucoperiosteal tunnelling up to the alveolar crest and down to the inferior border at the extraction area; protect the **mental nerve**.
3. Periosteal elevator lingually through the socket to protect lingual tissue.
4. Modified retractor at the inferior border at the proposed cut.
5. Start the vertical cut in the socket at the alveolar margin through both cortices towards the inferior border. Use the whole socket; make cuts **parallel or slightly convergent buccal to lingual**.
6. Do not remove excess crestal bone (periodontal defects). Repeat on the other side.
7. Try the occlusal splint and modify cuts if there are interferences.
8. Fix: **figure of eight wires** around the necks of canine and premolar above, **miniplate or intraosseous wiring** below.
9. Close in a single layer.

The straight cut can be changed to a **step osteotomy** to avoid the mental nerve and improve bony contact."""),
            ("Posterior Body Osteotomy", """(`OMS Reference` [p453-p454])

Not commonly used. Uses: (1) missing posterior teeth, (2) selected class III cases, (3) correction of cross bite.

1. Vestibular incision from one tooth anterior to one tooth distal to the site; may extend up the external oblique ridge for relaxation.
2. Channel retractor at the inferior border.
3. Start the cut **above** the neurovascular bundle through both cortices.
4. At the level of the bundle make a window in the **external cortex only** to expose it.
5. Pull the bundle buccally with a nerve hook and complete the lingual cut.
6. Retract the bundle gently upwards and complete the inferior border cut through and through.
7. Repeat on the other side; approximate without damaging the bundle; fit the splint; fix with intraosseous wiring or plate at the inferior border."""),
            ("Midsymphysis Osteotomy", """(`OMS Reference` [p454])

- If combined with anterior or posterior body osteotomy, plan a complete vestibular incision.
- Cut between the two lower central incisors from alveolar crest to inferior border with a thin tapering bur or saw.
- Do not damage the roots."""),
        ],
        [("Anterior versus posterior body osteotomy", ["Feature", "Anterior", "Posterior"],
          [["Relation to mental foramen", "Anterior", "Posterior"], ["Main risk", "Mental nerve", "Inferior alveolar bundle"], ["Use", "Common in prognathism", "Uncommon"]])],
        "a mandible with the mental foramen and the cut lines of anterior, posterior and midsymphysis osteotomy.",
        [
            ("Dividing landmark for body osteotomies?", "Mental foramen"),
            ("Use of midsymphysis osteotomy?", "Widen or narrow the anterior arch"),
            ("Teeth removed in anterior body osteotomy?", "First or second premolars"),
            ("Nerve at risk in anterior body osteotomy?", "Mental nerve"),
            ("Direction of the paired cuts?", "Parallel or slightly convergent buccal to lingual"),
            ("Superior fixation?", "Figure of eight wires around canine and premolar"),
            ("Inferior fixation?", "Miniplate or intraosseous wiring"),
            ("Advantage of step cut?", "Spares mental nerve and improves bone contact"),
            ("Is posterior body osteotomy common?", "No"),
            ("How is the bundle exposed?", "Window in the external cortex"),
            ("Instrument used to pull the bundle?", "Nerve hook"),
            ("Midsymphysis cut passes between?", "The two mandibular incisors"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "orthog_ch27_subapical",
        "Segmental Subapical Mandibular Osteotomies",
        "13 min read",
        [
            "Anterior subapical: corrects dentoalveolar proclination and closes mild open bite (OMS Reference, p454).",
            "Horizontal subapical cut about 5 mm below the anterior apices (p455).",
            "Posterior subapical is rare: technically difficult with high risk to the inferior alveolar bundle (p455).",
            "Total subapical cut lies below the neurovascular bundle; the nerve tolerates 3-6 mm stretch (p456).",
        ],
        "To level only the curve of Spee no tooth needs to be extracted: remove a horizontal wedge and depress the segment.",
        (
            ["Describe the segmental subapical mandibular osteotomies."],
            ["Anterior subapical mandibular osteotomy.", "Total subapical mandibular osteotomy.", "Posterior subapical osteotomy."],
            ["How far below the apices is the cut?", "Stretch tolerated by the nerve?", "Name two uses of anterior subapical osteotomy."],
        ),
        [
            ("Anterior Subapical Osteotomy: Uses", """(`OMS Reference` [p454-p455])

Segmental subapical surgery repositions the anterior, posterior or entire mandibular dentoalveolar segment. The anterior one is very popular.

**Alone:** correct dentoalveolar proclination; close mild anterior open bite; level an accentuated curve of Spee; correct dental arch asymmetry.

**Adjunct:** with anterior maxillary osteotomy (bimaxillary protrusion); with mandibular advancement (level curve of Spee); with genioplasty."""),
            ("Anterior Subapical Osteotomy: Technique", """(`OMS Reference` [p455])

1. After premolar extraction, circumvestibular incision canine to canine, into the lip and tangentially down to bone, a finger on the skin side to judge depth so the lip is not cut through.
2. Find and protect the **mental nerve**; subperiosteal degloving of the symphysis to the inferior border.
3. Elevator lingual to the socket; **vertical cut** from alveolar crest to the premolar apex level through both cortices; repeat on the other side.
4. Join with a **horizontal subapical cut about 5 mm below the anterior apices**.
5. Mobilize with an osteotome, seat teeth in the prefabricated splint, remove interferences.
6. **Miniplate** fixation; close in **two layers** (muscle and mucosa); external pressure dressing.

**Levelling the curve of Spee only:** no extraction; vertical interdental cuts between canine and first premolar on each side with a fine bur and osteotome or saw; remove a horizontal wedge to depress the fragment."""),
            ("Posterior Subapical Osteotomy", """(`OMS Reference` [p455-p456])

Used rarely: technically difficult, high risk to the inferior alveolar neurovascular bundle.

**Uses:** upright a posterior segment in extreme lingual or buccal version; close a premolar or molar space; level over erupted posterior teeth.

1. Horizontal vestibular incision; reflect to the inferior border.
2. Anterior vertical cut at the missing first premolar or first molar; posterior one behind the last molar; horizontal cut below the apices protecting the bundle.
3. Vertical cuts from crest to the level of the bundle.
4. Remove the **buccal cortex window** over the bundle, extending several millimetres behind the distal cut; save the plate.
5. Identify and protect the nerve, then cut the lingual cortex and complete the cuts; mobilize.
6. Stabilize with the splint and a **circummandibular wire** over it; replace the saved cortical plate before suturing."""),
            ("Total Subapical Osteotomy", """(`OMS Reference` [p456])

Not routine: difficult, high risk to the bundle. Repositions the whole dentoalveolar segment anteriorly, posteriorly or superiorly; lengthens the lower third or advances the segment.

1. Horizontal cut **below the inferior alveolar bundle**, level fixed from radiographs and marked by measurement from the occlusal plane.
2. Begin at the symphysis and go back; guide finger lingually, bur at **45 degrees** buccal to lingual.
3. Carry the cut just behind the last molar; vertical cut about **5 mm posterior** to the last tooth, through and through to just above the bundle.
4. Buccal cut through outer cortex only; fracture the remaining lingual cortex with an osteotome.
5. In advancement do not overstretch the nerve: it tolerates **3 to 6 mm**."""),
        ],
        [("Three subapical procedures", ["Feature", "Anterior", "Posterior", "Total"],
          [["Frequency", "Very popular", "Rare", "Not routine"], ["Risk", "Mental nerve", "Inferior alveolar bundle", "Inferior alveolar bundle"], ["Fixation", "Miniplate", "Splint and circummandibular wire", "Not stated"]])],
        "a front mandible with two vertical cuts at the premolar sites joined by a horizontal cut 5 mm below the apices.",
        [
            ("Most popular subapical osteotomy?", "Anterior"),
            ("Which teeth are usually removed?", "Premolars"),
            ("Distance of horizontal cut below apices?", "About 5 mm"),
            ("Layers of closure?", "Two: muscular and mucosal"),
            ("Dressing after anterior subapical?", "External pressure dressing"),
            ("Is extraction needed only to level the curve of Spee?", "No"),
            ("How is the anterior segment depressed?", "By removing a horizontal bone wedge"),
            ("Why is posterior subapical rare?", "Difficult, high risk to the nerve bundle"),
            ("How is its segment stabilized?", "Occlusal splint with circummandibular wire"),
            ("Where is the total subapical cut?", "Below the inferior alveolar bundle"),
            ("Bur angle from buccal to lingual?", "45 degrees"),
            ("Stretch tolerated by the nerve?", "3 to 6 mm"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "orthog_ch27_genioplasty",
        "Genioplasty: Augmentation, Reduction, Straightening and Lengthening",
        "13 min read",
        [
            "Genioplasty is done alone or with other osteotomies, in all three planes (OMS Reference, p456).",
            "Augmentation: sliding osteotomy, autogenous graft or alloplast (p457).",
            "Cut at least 4-5 mm below the canine apices; advancement 8-12 mm is possible (p457-p458).",
            "Lengthening: push the segment down and sandwich a bone graft (p461).",
        ],
        "Keep the advanced chin pedicled on geniohyoid and the lingual periosteum.",
        (
            ["Classify genioplasty and describe augmentation and reduction genioplasty."],
            ["Augmentation genioplasty.", "Reduction genioplasty.", "Straightening and lengthening genioplasty."],
            ["Materials for augmentation?", "Muscle pedicle of the mobilized chin?", "Indication for lengthening genioplasty?"],
        ),
        [
            ("General Principles", """(`OMS Reference` [p456])

- Used alone or as an adjunct to major osteotomies.
- Consider chin deformity in **anteroposterior, vertical and transverse** planes: symphysis shape varies greatly even with the same basic deformity.
- Can **augment, reduce, straighten or lengthen** the chin."""),
            ("Augmentation Genioplasty", """(`OMS Reference` [p457-p458])

Increases chin projection by (a) sliding horizontal osteotomy, (b) autogenous bone graft, (c) alloplast such as silastic or hydroxyapatite.

1. Deglove the whole inferior border of the symphysis through a vestibular incision.
2. Separate the **digastric muscles** from the mandible to reduce tension after advancement.
3. Make a periosteal releasing incision for cover.
4. The AP width of the symphysis is about **8 to 12 mm**, so that much advancement is possible.
5. Horizontal cut at least **4 to 5 mm below the canine apices**, through both cortices.
6. Mobilize downwards and forwards with an osteotome; the segment stays pedicled on **geniohyoid** and some lingual periosteum.
7. Remove interferences, advance with **towel clips**, check the external contour and set the final position.
8. Fix to the upper body with **two intraosseous wires at the canine region or two mini plates**.
9. With major advancement add a periosteal relaxing incision; suture in two or three layers.

**Alloplastic augmentation:** a shorter incision of the same type; tunnel a pocket on both sides and slide in the onlay (silastic or hydroxyapatite blocks)."""),
            ("Reduction Genioplasty", """(`OMS Reference` [p458])

Reduces the symphysis in the AP plane, vertical plane or both; also an adjunct.

1. **Horizontal osteotomy and set back**; the excess bony wedge left behind is excised and the segment fixed.
2. **Vertical reduction:** determine the movement; two horizontal cuts, **lower one first**, then the upper; remove the wedge; push the lower segment up and stabilize.
3. **Vertical reduction with posterior push back** in some cases."""),
            ("Straightening Genioplasty", """(`OMS Reference` [p458, p461])

- For facial asymmetry where jaw osteotomies cannot fully correct it, for example condylar hyperplasia or TMJ ankylosis.
- May be combined with AP, vertical or transverse augmentation or reduction.
- After the horizontal osteotomy the segment is **shifted laterally** and contoured."""),
            ("Lengthening Genioplasty", """(`OMS Reference` [p461])

- For short vertical facial height with **class I and class II deep bites**.
- After horizontal osteotomy the segment is pushed **inferiorly** and a **bone graft is sandwiched** to add height."""),
        ],
        [("Four genioplasties", ["Type", "Indication", "Key step"],
          [["Augmentation", "Deficient projection", "Advance or graft"], ["Reduction", "Excess AP or height", "Excise wedge"],
           ["Straightening", "Asymmetry", "Shift laterally"], ["Lengthening", "Short face, deep bite", "Sandwich graft"]])],
        "a chin with a horizontal cut below the canine apices and the segment advanced, with geniohyoid pedicle labelled.",
        [
            ("Three planes considered for the chin?", "Anteroposterior, vertical, transverse"),
            ("Three ways to augment the chin?", "Sliding osteotomy, autogenous graft, alloplast"),
            ("Name two alloplasts.", "Silastic and hydroxyapatite"),
            ("Which muscle is separated to reduce tension?", "Digastric"),
            ("AP width of the symphysis?", "About 8 to 12 mm"),
            ("Cut below canine apices?", "At least 4 to 5 mm"),
            ("Pedicle of the mobile segment?", "Geniohyoid and lingual periosteum"),
            ("Instrument to advance the segment?", "Towel clips"),
            ("Fixation?", "Two wires at canine region or two mini plates"),
            ("Which cut first in vertical reduction?", "The lower cut"),
            ("Straightening genioplasty is for?", "Facial asymmetry"),
            ("How is the chin lengthened?", "Push segment down and sandwich bone graft"),
        ],
    ),
]
