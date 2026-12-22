# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 7, Maxillofacial Trauma
Chapter 34 (part B): Management of Mandibular Fractures (OMS Reference, PDF pages 595-605)

Topics in this part:

6. Bone Plating in Mandibular Fractures: Champy Noncompression Miniplate Osteosynthesis, Specifications, Technique and Complications
7. Compression Plates (DCP and EDCP) and Reconstruction Plates
8. Mandibular Fractures with Multiple Facial Fractures and Fractures of the Edentulous Mandible
9. Complications of Mandibular Fracture Management
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_ch29_principles import _likely

TOPICS = [
    # ------------------------------------------------------------------ TOPIC 6
    {
        "id": "trauma_ch34_bone_plating_miniplate_osteosynthesis",
        "title": "Bone Plating in Mandibular Fractures: Noncompression Miniplate Osteosynthesis, Specifications, Technique and Complications",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "10 min read",
        "key_points": [
            "Advantages of bone plating: rigid or stable fixation, no need for immobilization of the mandible, early return to home and work, soft diet and oral hygiene possible, useful in mentally challenged and physically handicapped patients, airway maintained in multiple fractures (OMS Reference, p595-p596).",
            "Champy's simple noncompression plates of stainless steel or titanium with self-tapping monocortical screws; preferably 2 mm diameter, 10 mm long screws with titanium plates (p596).",
            "Miniplate specifications: 4, 6, 8-16 hole plates and 4-6 hole plates with an intermediate bar; thickness 0.9 mm; minimum hole diameter 2.1 mm with a 30 degree bevel; self-tapping conical screws 5-15 mm; thread 2 mm; one turn equals 1 mm penetration; head 2.8 mm; drill 1.6 mm, 0.4 mm smaller than the screw (p597).",
            "Approach is always intraoral, even in externally compounded injuries; secure occlusion by interdental wiring first in multiple fractures; manual reduction suffices in edentulous jaws (p597).",
            "The plate must lie passively on the external cortex with no gap and at least two screws on each side of the fracture; drill perpendicular to the bone (p597).",
            "Angle fractures: plate on the posterior fragment medial to the external oblique line; posterior screws near sagittal (p597). Canine to premolar fractures: place the plate concavity over the mental nerve exit (p598).",
            "Symphysis between the mental foramina: two parallel plates 4-5 mm apart, lower plate first; comminuted fractures need longer plates with six or more screws; in multiple fractures fix the tooth-bearing section first, midline first (p598)."
        ],
        "clinical_pearl": "The plate must lie passively on the cortex with no gap and be fixed with at least two screws on each side of the fracture: a plate bent to fit the bone only by screw tightening will pull the fragments out of reduction and give malocclusion, so secure the occlusion with interdental wiring before plating and fix the midline fracture first.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe miniplate osteosynthesis of mandibular fractures: advantages, specifications, technique and complications.",
                     "Discuss bone plating in mandibular fractures with reference to Champy's system."],
                    ["Advantages of bone plating in mandibular fractures.",
                     "Specifications of the miniplate and screws.",
                     "Instrumentation for miniplate osteosynthesis.",
                     "Miniplate fixation of an angle fracture.",
                     "Fixation of a symphysis fracture with two plates.",
                     "Complications of miniplate osteosynthesis: suture dehiscence and infection."],
                    ["What is the thickness of the miniplate?",
                     "Why is the drill 0.4 mm smaller than the screw?",
                     "How many screws are placed on each side of the fracture?",
                     "What is the gap between two parallel symphysis plates?",
                     "Why should the concave segment of the plate be placed over the mental nerve exit?"])
            },
            {
                "title": "2. Advantages of Bone Plating and Champy's System",
                "content": """(`OMS Reference` [p595-p596])

**Advantages of bone plating** `[p595-p596]`

- **Rigid or stable fixation**
- **Obviates the need for immobilization of the mandible**
- **Early return to home and work**
- **Soft diet** can be taken
- **Maintenance of oral hygiene**
- **Useful in mentally challenged, physically handicapped patients**
- **Maintenance of airway in multiple fractures.**

**Simple noncompression bone plates** `[p596]`

- **Champy's system**, made up of **stainless steel or titanium**, can be used with **monocortical screws which are self-tapping**.
- It is preferable to use **screws 2 mm in diameter and 10 mm in length with titanium plates** in order to **improve the rigidity of the fixation**.
- The plates are available in **various sizes and shapes**; the **plate is selected depending on the site and type of fracture** (Figs 34.18A and B)."""
            },
            {
                "title": "3. Miniplate Osteosynthesis: Instruments and Specifications",
                "content": """(`OMS Reference` [p597])

**Instruments** (Figs 34.19A and B; Fig. 34.20)

- **Plate bending pliers and plate bending lever** to adapt the plate to the external cortex. The bending pliers allow the plate to be adapted over margins and surfaces by virtue of **special indentations in the plate**.
- **Side cutting shears** to cut plates to the desired length.
- **Screwdriver with a spring lock device** so that screws can be easily picked up from the screw rack and screwed into the mandible; tightening is finished with **another small screwdriver**.
- **Screws and plates are made of the same metal.** The mechanical properties of the material ensure that induced **tension and torsion forces are neutralized**; in general, **physiologic forces acting directly on the bone can be tolerated**.

| Specification | Value (`OMS Reference` [p597]) |
|---|---|
| Plates available | 4 hole, 6 hole, 8-16 hole; and 4-6 hole plates with an intermediate bar segment |
| Plate thickness | 0.9 mm |
| Minimum hole diameter | 2.1 mm, with a 30 degree bevel |
| Screws | Self-tapping conical, lengths 5-15 mm |
| Screw thread diameter | 2 mm |
| Pitch | One turn of the screw corresponds to 1 mm penetration into the bone |
| Screw head diameter | 2.8 mm; countersinking of the head matches the 30 degree beveled hole |
| Drill diameter | 1.6 mm, which is 0.4 mm smaller than the screws; the 0.4 mm difference ensures firm anchorage of the self-tapping screws (Fig. 34.21) |"""
            },
            {
                "title": "4. Application of Miniplate Osteosynthesis (Fig. 34.22)",
                "content": """(`OMS Reference` [p597-p598])

- **Correct fracture fixation with miniplates** is ensured in **completely dentulous jaws as well as in edentulous jaws**.
- **As a rule the approach is always intraoral, even in cases in which jaw injuries are compounded externally.**
- In **multiple mandibular fractures**, precise reduction and establishing occlusion is more difficult, so it is advisable to **secure the occlusion by interdental wiring before the osteosynthesis**. In the **edentulous jaw, manual reduction is generally sufficient**.
- After reduction, the **osteosynthesis lines** should be considered. Adapt the plate with **bending pliers**. The **adapted plate should lie passively on the contour of the external cortex, without any gap between the plate and the bone**.
- The plate is adjusted so that a **minimum of two screws can be fixed on either side of the fracture line**. **Drilling is performed through the holes in the plate perpendicular to the bone surface**; the miniplate is then fixed with the screws.
- **Angle fractures:** the plate should be located **on the posterior fragment, medial to the external oblique line**, so that it is bent over the surface and the **posterior screws are placed in a nearly sagittal direction**. With **simultaneous alveolar process fractures or impacted wisdom teeth**, the plate may be fixed to the outer surface of the mandible corresponding in position to the **course of the line of tension** `[p597-p598]`.
- **Fractures between canine and premolars:** the **mental nerve may be damaged** by the plate; place the **concave section of the plate between the screw holes precisely over the exit point of the nerve**. In exceptional cases **transposition of the nerve to a lower level** may be indicated `[p598]`.
- **Symphysis between the mental foramina:** to neutralize **torsional forces**, use **two parallel plates** with a **gap of 4-5 mm**. **The lower plate is fixed first and the subapical plate later** `[p598]`.
- **Comminuted fractures or detached triangular pieces of bone:** use **longer plates with six or more screws** `[p598]`.
- **Multiple fractures of the body:** after reduction the fragments are held firmly by **temporary IMF**; the osteosynthesis is performed **first in the tooth-bearing section**, e.g. in **midline and angle fracture, the midline fracture is fixed first**, which makes it easier to avoid malocclusion `[p598]`."""
            },
            {
                "title": "5. Complications of Miniplate Osteosynthesis and Their Management",
                "content": """(`OMS Reference` [p598-p600])

**Suture dehiscence** `[p598, p600]`

- Found if the surgery for osteosynthesis is **delayed** for some reasons (**timing of surgery**), and with **inappropriate incision in the region of the attached gingiva**; the **gap is noticed on the 4th or 8th postoperative day**.
- Management: **sutures are removed**, the wound is cleaned with **15% hydrogen peroxide**, **frequent mouthwashes** are encouraged, and the wound is **allowed to heal by secondary intention**.

**Postoperative infection** may be due to `[p600]`:

- **Inadequate number of screws applied**
- **Incorrect placement of the bone plates, outside the osteosynthesis lines**
- **Proximity of the plates to the apical region**
- **Inadvertent placement of screws in the tooth-bearing area**
- **Lack of maintenance of oral hygiene postoperatively.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Champy's screws?** Self-tapping monocortical, preferably 2 mm by 10 mm with titanium plates `[p596]`.
* **Plate thickness?** 0.9 mm `[p597]`.
* **Hole size and bevel?** 2.1 mm minimum, 30 degrees `[p597]`.
* **Screw lengths?** 5-15 mm; thread 2 mm; head 2.8 mm `[p597]`.
* **One screw turn?** 1 mm penetration `[p597]`.
* **Drill?** 1.6 mm, 0.4 mm smaller than the screw `[p597]`.
* **Plate approach?** Always intraoral `[p597]`.
* **Plate position?** Passive on the cortex, no gap `[p597]`.
* **Screws per side?** At least two `[p597]`.
* **Angle fracture plate?** On the posterior fragment, medial to the external oblique line `[p597]`.
* **Canine-premolar fracture?** Concave section over the mental nerve exit `[p598]`.
* **Symphysis plates?** Two parallel, 4-5 mm apart, lower first `[p598]`.
* **Multiple fractures order?** Temporary IMF, tooth-bearing section first, midline first `[p598]`.
* **Suture dehiscence?** Day 4 or 8; remove sutures, 15% hydrogen peroxide, mouthwashes `[p600]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Bone plating avoids?** *Immobilization of the mandible* `[p595]`.
* **Benefits in special patients?** *Mentally challenged and physically handicapped* `[p596]`.
* **Airway?** *Better maintained in multiple fractures* `[p596]`.
* **Bending instruments?** *Plate bending pliers and lever* `[p597]`.
* **Cutting plates?** *Side cutting shears* `[p597]`.
* **Screwdriver feature?** *Spring lock device* `[p597]`.
* **Plate and screw metal?** *Same metal* `[p597]`.
* **Drilling direction?** *Perpendicular to the bone surface* `[p597]`.
* **Edentulous reduction?** *Manual* `[p597]`.
* **Occlusion in multiple fractures?** *Secure by interdental wiring first* `[p597]`.
* **Comminuted fractures?** *Longer plates, six or more screws* `[p598]`.
* **Infection causes?** *Too few screws, plates outside osteosynthesis lines, plate near apices, screws in tooth area, poor hygiene* `[p600]`."""
            },
            {
                "title": "Must-Draw Diagram: Miniplate Fixation of the Mandible",
                "content": "Draw in exam: a lateral mandible with a miniplate across an angle fracture (posterior fragment, medial to the external oblique line), a canine-premolar plate with its concavity over the mental foramen, and two parallel symphysis plates 4-5 mm apart; add the screw and drill dimensions (2 mm thread, 1.6 mm drill, 0.9 mm plate). View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Miniplate Specifications",
                "headers": ["Part", "Value", "Note"],
                "rows": [
                    ["Plate", "0.9 mm thick; 4, 6, 8-16 hole; 4-6 hole with intermediate bar", "Hole minimum 2.1 mm, bevel 30 degrees"],
                    ["Screw", "5-15 mm long; thread 2 mm; head 2.8 mm", "Self-tapping, conical; one turn equals 1 mm"],
                    ["Drill", "1.6 mm", "0.4 mm smaller than the screw: firm anchorage"],
                    ["Preferred (Champy)", "2 mm by 10 mm screws with titanium plates", "Monocortical, self-tapping"],
                    ["Source", "OMS Reference [p596-p597]", ""]
                ]
            },
            {
                "title": "Miniplate Placement by Site",
                "headers": ["Site", "Placement", "Reason"],
                "rows": [
                    ["Angle", "On the posterior fragment, medial to the external oblique line; posterior screws near sagittal", "Along the line of tension"],
                    ["Canine to premolar", "Concave plate section over the mental nerve exit; nerve transposition in exceptional cases", "Avoid mental nerve damage"],
                    ["Symphysis between mental foramina", "Two parallel plates 4-5 mm apart, lower first", "Neutralize torsional forces"],
                    ["Comminution or detached triangular bone", "Longer plates, six or more screws", "Bridge the comminuted area"],
                    ["Multiple body fractures", "Temporary IMF; tooth-bearing section first; midline first", "Avoid malocclusion"],
                    ["Source", "OMS Reference [p597-p598]", ""]
                ]
            }
        ],
        "must_draw": "Draw plate positions for angle, canine-premolar and symphysis fractures with screw dimensions and the mental nerve exit.",
        "viva_questions": [
            "List the advantages of bone plating. (Answer: Rigid fixation, no need for mandibular immobilization, early return to home and work, soft diet, oral hygiene, useful in mentally challenged and handicapped patients, and airway maintenance in multiple fractures. [p595-p596])",
            "Describe Champy's simple noncompression plates. (Answer: Stainless steel or titanium plates with self-tapping monocortical screws, preferably 2 mm diameter and 10 mm length with titanium plates for rigidity. [p596])",
            "Give the specifications of the miniplate and screws. (Answer: Plates 4, 6, 8-16 hole and bar plates, 0.9 mm thick, minimum hole 2.1 mm with 30 degree bevel; self-tapping conical screws 5-15 mm, thread 2 mm, head 2.8 mm, one turn 1 mm; drill 1.6 mm. [p597])",
            "Why is the drill 0.4 mm smaller than the screw? (Answer: To ensure firm anchorage of the self-tapping screws. [p597])",
            "List the instruments for miniplate osteosynthesis. (Answer: Plate bending pliers and lever, side cutting shears, spring lock screwdriver with screw rack, a second small screwdriver for final tightening. [p597])",
            "Describe the technique of miniplate application. (Answer: Intraoral approach; secure occlusion with interdental wiring in multiple fractures; reduce; adapt the plate passively on the external cortex with no gap; at least two screws each side; drill perpendicular to the bone. [p597])",
            "Where is the plate placed in an angle fracture? (Answer: On the posterior fragment medial to the external oblique line, with posterior screws near sagittal, or on the outer surface along the line of tension when the alveolar process is also fractured or a wisdom tooth is impacted. [p597-p598])",
            "How is the mental nerve protected in canine-premolar fractures? (Answer: Place the concave section between the screw holes over the nerve exit; in exceptional cases transpose the nerve lower. [p598])",
            "How are symphysis fractures between the mental foramina fixed? (Answer: Two parallel plates 4-5 mm apart to neutralize torsional forces, lower plate first and then the subapical plate. [p598])",
            "How are comminuted fractures plated? (Answer: Longer plates with six or more screws. [p598])",
            "What sequence is followed in multiple body fractures? (Answer: Temporary IMF after reduction, osteosynthesis first in the tooth-bearing section, midline before angle. [p598])",
            "Discuss suture dehiscence and postoperative infection. (Answer: Dehiscence from delayed surgery or incision on attached gingiva, seen on day 4 or 8: remove sutures, clean with 15% hydrogen peroxide, mouthwashes, secondary healing. Infection: too few screws, plates outside osteosynthesis lines, plates near apices, screws in the tooth-bearing area, poor oral hygiene. [p598, p600])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 7
    {
        "id": "trauma_ch34_compression_and_reconstruction_plates",
        "title": "Compression Plates (DCP and Eccentric DCP) and Reconstruction Plates in Mandibular Fractures",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "7 min read",
        "key_points": [
            "A plate on the convex lower border tends to open the upper border and lingual plate on final tightening, distorting the occlusion and opening the fracture line on the other side in bilateral fractures (OMS Reference, p600-p601).",
            "Spiessel 1972 and Schilli 1977 devised compression plates with at least two pear-shaped holes, the widest part near the fracture line; the screw head comes to rest in the widest, countersunk part on final tightening; compression holes one on each side of the fracture line (Spiessel, DCP) (p601).",
            "Eccentric dynamic compression plate (EDCP, Schilli): oblique lateral holes direct compression toward the upper border so the fracture line does not gape (p601).",
            "Compression osteosynthesis is precise and lengthy, needs an extraoral route, and bulky plates bring metal fatigue, plate fracture, bone-end necrosis and osteoporotic changes; with miniplates it is not used frequently, though theoretically most rigid (p601).",
            "Reconstruction plates are capable of temporary load bearing: comminuted, defect and infected fractures and severely displaced angle fractures; they absorb functional loads, restore continuity, permit early mobilization and preserve shape, length and strength (p604).",
            "Reconstruction plates must be accurately contoured (templates help); the most posterior screw holes at least 1 cm from the fragment end; four screws in each segment give maximum resistance to deformation (p604)."
        ],
        "clinical_pearl": "Compression plates are rigid but demanding: they need an extraoral route and exact application, and an inadequately contoured plate on the convex lower border opens the upper border; reserve reconstruction plates for comminuted, defect, infected or atrophic fractures and contour them accurately with four screws in each segment.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Discuss compression plates and reconstruction plates in the management of mandibular fractures.",
                     "Describe the principle, designs and complications of compression osteosynthesis of the mandible."],
                    ["Dynamic compression plate (DCP).",
                     "Eccentric dynamic compression plate (Schilli).",
                     "Reconstruction plates: indications and principles of application.",
                     "Why does a plate at the lower border open the upper border of the fracture?",
                     "Complications of bulky compression plates."],
                    ["Who devised compression plates and when?",
                     "What is the shape of the holes in a compression plate?",
                     "Indications of a reconstruction plate.",
                     "How many screws are used in each segment with a reconstruction plate?",
                     "How far from the fragment end is the most posterior screw hole placed?"])
            },
            {
                "title": "2. Compression Plates",
                "content": """(`OMS Reference` [p600-p601])

**Problem addressed** `[p600-p601]`

- Whenever a plate is applied to the **convex surface of the mandible at its lower border**, there is a tendency for the **upper border and lingual plate to open up** with final tightening of the screws. This **distorts occlusion** and, in **bilateral fractures, opens the fracture line on the other side**.
- To overcome this and produce **more rigid fixation**, **Spiessel in 1972 and Schilli in 1977** devised various designs of **compression plates**.

**Dynamic compression plate (DCP)**

- Compression plates include **at least two pear-shaped holes**. The **widest diameter of the hole lies near the fracture line**.
- The **screw is inserted in the narrow part of the hole**; at the **final movement of tightening its head comes to rest in the widest diameter**, which is **countersunk** to receive it.
- The compression holes may be positioned **one on each side of the fracture line (Spiessel, DCP: dynamic compression plate)**.

**Eccentric dynamic compression plate (EDCP)**

- **Schilli** designed a plate with **oblique lateral holes** which **direct the compressing force towards the upper border**, so that when the plate is screwed firmly in place there is **no tendency for the fracture line to gape** (Figs 34.23A to D).

**Limitations** `[p601]`

- The entire procedure is **too precise and lengthy**; an **extraoral route is needed**.
- Complications of bulky plates: **metal fatigue, fracture of the plate, necrosis of the bone ends, osteoporotic changes**, etc.
- With the advent of miniplates, **original compression osteosynthesis is not done frequently**, though **theoretically it offers the most rigid fixation**."""
            },
            {
                "title": "3. Reconstruction Plates",
                "content": """(`OMS Reference` [p604])

- Reconstruction plates are **capable of temporary load bearing** and are useful in **comminuted fractures, defect fractures and infected fractures**, and in **severely displaced angle fractures**.
- A reconstruction plate **absorbs all functional loads to restore continuity** and **permits early mobilization despite extensive fragmentation of the bone**. It also **spans the comminuted area to preserve the original shape, length and strength of the mandibular arch**.
- Reconstruction plates **must be accurately contoured** to avoid fracture displacement and subsequent malocclusion during tightening of the screws. A **template simplifies bending** of the large plates.
- The **most posterior screw holes to the fracture site should be placed at least 1 cm away from the fragment end**, and **four screws in each segment** provide the **maximum resistance to deformation** (Figs 34.28 to 34.30; Figs 34.28A and B: angled reconstruction plates for the mandible)."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Lower border plate problem?** Upper border and lingual plate open on tightening; occlusion distorted `[p600-p601]`.
* **Who devised compression plates?** Spiessel 1972, Schilli 1977 `[p601]`.
* **Hole shape?** Pear-shaped, widest part near the fracture line `[p601]`.
* **Screw action in the hole?** Inserted in the narrow part; the head ends in the widest countersunk part `[p601]`.
* **DCP holes?** One on each side of the fracture line (Spiessel) `[p601]`.
* **EDCP purpose?** Oblique lateral holes direct compression to the upper border `[p601]`.
* **Compression plate drawbacks?** Precise, lengthy, extraoral, metal fatigue, plate fracture, bone-end necrosis, osteoporosis `[p601]`.
* **Reconstruction plate indications?** Comminuted, defect, infected fractures, severely displaced angle `[p604]`.
* **Reconstruction plate rules?** Accurate contouring, template, posterior screw 1 cm from fragment end, four screws per segment `[p604]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Plate site causing the tendency to open?** *Convex lower border* `[p600-p601]`.
* **Minimum pear-shaped holes?** *Two* `[p601]`.
* **DCP author?** *Spiessel* `[p601]`.
* **EDCP author?** *Schilli* `[p601]`.
* **Compression route?** *Extraoral* `[p601]`.
* **Theoretically?** *Most rigid fixation* `[p601]`.
* **Reconstruction plate function?** *Temporary load bearing; absorbs functional loads* `[p604]`.
* **Purpose of the template?** *Simplifies bending of large plates* `[p604]`.
* **Screws per segment?** *Four* `[p604]`."""
            },
            {
                "title": "Must-Draw Diagram: Compression Plate Principle",
                "content": "Draw in exam: a side view of a plate with two pear-shaped holes either side of the fracture, the screw moving from the narrow to the widest countersunk part and compressing the fragments; add the EDCP oblique holes directing force to the upper border, and a reconstruction plate with four screws per segment. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Miniplate versus Compression Plate versus Reconstruction Plate",
                "headers": ["Feature", "Champy miniplate", "Compression plate (DCP, EDCP)", "Reconstruction plate"],
                "rows": [
                    ["Approach", "Intraoral", "Extraoral", "Not stated; accurately contoured, large plate"],
                    ["Principle", "Noncompression, monocortical screws", "Pear-shaped holes compress the fracture; EDCP directs compression to the upper border", "Temporary load bearing; absorbs functional loads"],
                    ["Use", "Most fractures including edentulous jaws", "Rarely now; theoretically most rigid", "Comminuted, defect, infected, severely displaced angle fractures"],
                    ["Drawbacks", "Dehiscence, infection if misplaced", "Lengthy, precise, metal fatigue, plate fracture, bone-end necrosis, osteoporosis", "Needs accurate contouring; 1 cm margin; four screws per segment"],
                    ["Source", "OMS Reference [p596-p600]", "OMS Reference [p600-p601]", "OMS Reference [p604]"]
                ]
            }
        ],
        "must_draw": "Draw the compression plate principle with a pear-shaped hole and an EDCP, and a reconstruction plate spanning a comminuted segment with four screws on each side.",
        "viva_questions": [
            "Why does a plate on the convex lower border cause a problem? (Answer: The upper border and lingual plate open up on final tightening of the screws, distorting the occlusion and opening the fracture line on the other side in bilateral fractures. [p600-p601])",
            "Who devised compression plates? (Answer: Spiessel in 1972 and Schilli in 1977. [p601])",
            "Describe the principle of the dynamic compression plate. (Answer: At least two pear-shaped holes, the widest near the fracture line; the screw is inserted in the narrow part and its head comes to rest in the widest countersunk part on final tightening, compressing the fragments; holes one on each side of the fracture (Spiessel DCP). [p601])",
            "What is the eccentric dynamic compression plate? (Answer: Schilli's plate with oblique lateral holes that direct compression toward the upper border so the fracture line does not gape. [p601])",
            "What are the drawbacks of compression plates? (Answer: Precise and lengthy procedure, extraoral route, and metal fatigue, plate fracture, bone-end necrosis and osteoporotic changes with bulky plates. [p601])",
            "Why are compression plates seldom used now? (Answer: With miniplates the original compression osteosynthesis is not done frequently, though it theoretically offers the most rigid fixation. [p601])",
            "What are reconstruction plates and when are they used? (Answer: Plates capable of temporary load bearing for comminuted, defect and infected fractures and severely displaced angle fractures. [p604])",
            "What do reconstruction plates achieve? (Answer: They absorb all functional loads, restore continuity, allow early mobilization despite fragmentation and span the comminuted area to preserve the arch's shape, length and strength. [p604])",
            "How must a reconstruction plate be applied? (Answer: Accurately contoured, with a template to simplify bending; the most posterior screw holes at least 1 cm from the fragment end; four screws in each segment for maximum resistance to deformation. [p604])",
            "Why must reconstruction plates be accurately contoured? (Answer: To avoid fracture displacement and malocclusion during tightening of the screws. [p604])",
            "What are the pear-shaped holes of a compression plate for? (Answer: The widest diameter lies near the fracture line, and as the screw is tightened its head slides from the narrow part into the countersunk widest part, producing compression. [p601])",
            "What advantage does a reconstruction plate give in comminuted fractures? (Answer: It spans the comminuted area, preserving the original shape, length and strength of the mandibular arch, and permits early mobilization. [p604])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 8
    {
        "id": "trauma_ch34_multiple_facial_fractures_and_edentulous_mandible",
        "title": "Mandibular Fractures with Multiple Facial Fractures and Fractures of the Edentulous Mandible",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "8 min read",
        "key_points": [
            "With multiple facial fractures follow the old adage 'inside out and from bottom to top'; treat the mandible first to restore lower facial height and lower arch continuity, which guides reduction of the other fractures (OMS Reference, p602).",
            "Edentulous mandible: alveolar resorption four times greater than the maxilla, compromised inferior alveolar vascular supply, too little cancellous bone for repair, retarded healing, and open reduction strips the periosteum which impairs osteogenesis (p602-p603).",
            "Small bone discrepancies after closed reduction are usually of no consequence by maturation of the bone (p603).",
            "Bilateral body fractures near the posterior mylohyoid attachment give 'bucket handle' displacement under the digastric and mylohyoid; highly unstable; respiratory distress; early stabilization mandatory (p603).",
            "Treatment plan: closed reduction with a mandibular prosthesis held by circummandibular wiring; in nonunion or delayed healing open reduction with titanium mesh; severely atrophic ridge fracture: open reduction with primary bone grafting (p603).",
            "Nonunion shows eburnation of the fragment ends, seen on radiograph as 'elephant foot deformity'; freshen the ends, clear entrapped soft tissue, then fix (p603-p604)."
        ],
        "clinical_pearl": "In the edentulous mandible avoid stripping the periosteum because the atrophic bone depends on it; use closed reduction with the patient's mandibular prosthesis wired on where possible, and treat a nonunion by freshening the eburnated ends and clearing entrapped soft tissue before fixation or grafting.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Discuss the problems and management of fractures of the edentulous mandible.",
                     "Describe the sequence of treatment of a patient with a mandibular fracture associated with multiple facial fractures."],
                    ["Bucket handle displacement in the edentulous mandible.",
                     "Elephant foot deformity and eburnation.",
                     "Challenges of treating edentulous mandibular fractures.",
                     "Treatment plan for edentulous mandibular fractures.",
                     "Sequence of treatment of multiple facial fractures."],
                    ["What is the adage for treating multiple facial fractures?",
                     "Why is alveolar resorption a problem in the edentulous mandible?",
                     "What is eburnation?",
                     "What is the elephant foot deformity?",
                     "Why is the mandible treated first in multiple facial fractures?"])
            },
            {
                "title": "2. Mandibular Fractures Associated with Multiple Facial Fractures (Fig. 34.24)",
                "content": """(`OMS Reference` [p602])

> The old adage "inside out and from bottom to top" sequence to be followed, when treating multiple facial fractures. (`OMS Reference` [p602])

- **Mandibular fractures should be treated first** to **restore the lower facial height** as well as to **achieve the continuity of the lower arch (for guiding the reduction of other fractures)**."""
            },
            {
                "title": "3. Edentulous Mandibular Fractures: Special Challenges",
                "content": """(`OMS Reference` [p602-p603])

With **associated medical problems in these patients** there is a special challenge:

- **Alveolar resorption is four times greater in the mandible than in the maxilla.**
- **Inferior alveolar vascular supply to the bone is greatly compromised.**
- **Too little cancellous bone for repair** (osteoblastic endosteum).
- **Normal healing potential is retarded.**
- **Open reduction amounts to stripping of periosteum, which impairs osteogenesis**, as there is **greater dependence on periosteal supply in the atrophic mandible.**
- However, **small bone discrepancies (nonanatomic alignment by closed reduction) are usually of no consequence** by maturation of the bone `[p603]`.

**Bucket handle displacement** `[p603]`

- Because of **extreme alveolar resorption, the molar areas may be more prone to fracture**. **Bilateral fracture of the body** of the edentulous mandible can occur, **each near the posterior attachment of the mylohyoid muscle**. In the edentulous mandible the **mylohyoid attachment is relatively higher up on the lingual side**.
- Under the pull of the **digastric and mylohyoid muscles** there is **extreme downward and backward angulation of the anterior fractured fragment**, a typical **"bucket handle" type of displacement, which is highly unstable**. It may at times cause **respiratory distress in an elderly patient**. **Early stabilization of the fracture is mandatory** (Figs 34.25 and 34.26)."""
            },
            {
                "title": "4. Treatment Plan, Nonunion and Elephant Foot Deformity",
                "content": """(`OMS Reference` [p603-p604])

**Treatment plan for edentulous mandible fractures** `[p603]`

- **Closed reduction with a mandibular prosthesis held in place by circummandibular wiring.**
- **In nonunion or delayed healing, open reduction with titanium mesh.**
- **Severely atrophic edentulous ridge fracture: open reduction with primary bone grafting.**

**Nonunion** `[p603-p604]`

- In edentulous mandibular fractures, **nonunion is often seen** after conservative treatment because of **impaired blood supply or presence of infection**.
- During open reduction there is typical **"eburnation" of the ends of the fractured fragments**: the process where the **outer and inner cortex heals at both fractured ends**. Many times **soft tissue entrapment** is also found between the fracture ends, leading to nonunion.
- On the radiograph, this eburnation is seen as **"elephant foot deformity"** in the edentulous mandible fracture (nonunion) (Fig. 34.27).
- In such a situation **both fractured ends should be freshened up, soft tissue entrapment cleared off, and then fixation carried out.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Multiple facial fractures sequence?** Inside out and from bottom to top; mandible first `[p602]`.
* **Why mandible first?** Restores lower facial height and arch continuity to guide other reductions `[p602]`.
* **Alveolar resorption mandible versus maxilla?** Four times greater `[p602]`.
* **Edentulous problems?** Compromised IAN vascular supply, little cancellous bone, retarded healing, periosteal stripping impairs osteogenesis `[p602-p603]`.
* **Small discrepancies after closed reduction?** Usually of no consequence `[p603]`.
* **Bucket handle fracture?** Bilateral edentulous body fractures near the posterior mylohyoid attachment; digastric and mylohyoid pull; unstable; respiratory distress `[p603]`.
* **Treatment options?** Closed reduction with prosthesis and circummandibular wiring; titanium mesh for nonunion; primary bone grafting for severe atrophy `[p603]`.
* **Eburnation?** Outer and inner cortex healing over at the fracture ends; nonunion `[p603-p604]`.
* **Elephant foot deformity?** Radiographic eburnation in edentulous nonunion `[p604]`.
* **Nonunion treatment?** Freshen ends, clear entrapped soft tissue, then fix `[p604]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **First fracture treated in multiple facial fractures?** *Mandible* `[p602]`.
* **Edentulous mylohyoid attachment?** *Relatively higher on the lingual side* `[p603]`.
* **Direction of angulation of the anterior fragment?** *Downward and backward* `[p603]`.
* **Edentulous fracture priority?** *Early stabilization* `[p603]`.
* **Prosthesis use?** *Held in place by circummandibular wiring* `[p603]`.
* **Delayed healing?** *Open reduction with titanium mesh* `[p603]`.
* **Cause of nonunion in edentulous fractures?** *Impaired blood supply, infection, entrapped soft tissue* `[p603-p604]`."""
            },
            {
                "title": "Must-Draw Diagram: Edentulous Mandibular Fracture and Bucket Handle Displacement",
                "content": "Draw in exam: an atrophic edentulous mandible with bilateral body fractures near the posterior mylohyoid attachment, the anterior segment angled downward and backward by digastric and mylohyoid, and a flowchart of the three treatment options (prosthesis with circummandibular wiring, titanium mesh, primary bone graft). View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Problems of the Edentulous Mandible and Their Surgical Implication",
                "headers": ["Problem", "Detail", "Implication"],
                "rows": [
                    ["Resorption", "Four times greater than the maxilla", "Molar areas more prone to fracture"],
                    ["Blood supply", "Inferior alveolar supply greatly compromised", "Greater dependence on periosteum"],
                    ["Bone", "Too little cancellous bone; healing retarded", "Nonunion likely after conservative treatment"],
                    ["Open reduction", "Strips periosteum, impairs osteogenesis", "Keep stripping minimal"],
                    ["Displacement", "Bucket handle by digastric and mylohyoid", "Early stabilization; respiratory risk"],
                    ["Source", "OMS Reference [p602-p603]", ""]
                ]
            }
        ],
        "must_draw": "Draw the bucket handle displacement of an edentulous mandible with the three treatment options and the elephant foot deformity of nonunion.",
        "viva_questions": [
            "What is the sequence of treatment in multiple facial fractures? (Answer: 'Inside out and from bottom to top': the mandible first, to restore lower facial height and lower arch continuity that guide reduction of the other fractures. [p602])",
            "List the challenges in treating edentulous mandibular fractures. (Answer: Alveolar resorption four times greater than in the maxilla, compromised inferior alveolar supply, too little cancellous bone, retarded healing, and periosteal stripping at open reduction impairing osteogenesis. [p602-p603])",
            "Why do small bone discrepancies matter little in the edentulous mandible? (Answer: Nonanatomic alignment by closed reduction is usually of no consequence by maturation of the bone. [p603])",
            "Describe bucket handle displacement. (Answer: Bilateral body fractures near the posterior mylohyoid attachment with the anterior fragment angled extremely downward and backward by the digastric and mylohyoid; highly unstable and may cause respiratory distress; early stabilization is mandatory. [p603])",
            "Give the treatment plan for edentulous mandibular fractures. (Answer: Closed reduction with a mandibular prosthesis held by circummandibular wiring; open reduction with titanium mesh in nonunion or delayed healing; open reduction with primary bone grafting for severely atrophic ridge fractures. [p603])",
            "Why does nonunion occur in edentulous fractures? (Answer: Impaired blood supply or infection after conservative treatment, and soft tissue entrapment between the ends. [p603-p604])",
            "What is eburnation? (Answer: The process where the outer and inner cortex heal over at both fractured ends. [p604])",
            "What is the elephant foot deformity? (Answer: The radiographic appearance of eburnation in nonunion of an edentulous mandibular fracture. [p604])",
            "How is a nonunion of the edentulous mandible treated? (Answer: Both ends freshened, soft tissue entrapment cleared, then fixation. [p604])",
            "Why is the mandible treated first when other facial fractures coexist? (Answer: It restores the lower facial height and arch continuity that guide reduction of the other fractures. [p602])",
            "Why does open reduction harm an atrophic edentulous mandible? (Answer: It strips the periosteum, which impairs osteogenesis because the atrophic mandible depends greatly on its periosteal supply. [p603])",
            "Why do edentulous fractures often go on to nonunion after conservative treatment? (Answer: Because of impaired blood supply or infection, with soft tissue entrapment between the ends. [p603-p604])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 9
    {
        "id": "trauma_ch34_complications_of_mandibular_fracture_management",
        "title": "Complications of Mandibular Fracture Management: Early Complications, Malunion, Delayed Union and Nonunion",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "7 min read",
        "key_points": [
            "Infection, bleeding, lip numbness, malocclusion, nonunion, malunion, trismus, tooth loss, paresis and cosmetic compromise are reported to range as high as 40% or more; proper surgical protocols reduce them (OMS Reference, p604-p605).",
            "Early (primary treatment): infection (pathological fracture, debilitated, diabetic and steroid patients prone), nerve damage (lower lip anesthesia by neuropraxia or neurotmesis of the IAN is commonest; facial nerve with penetrating injuries), displaced teeth and foreign bodies, pulpitis, gingival and periodontal complications (p605).",
            "Swallowed teeth: chest radiograph and, if needed, bronchoscopy; foreign bodies in the lip soft tissue are explored and removed (p605).",
            "Later: malunion, delayed union, nonunion (eburnation), sequestration of bone, traumatic myositis ossificans (rare), scars (p605).",
            "Nonunion causes: infection, inadequate immobilization, unsatisfactory approximation with tissue entrapment, ultrathin edentulous mandible in an elderly debilitated patient, considerable bone and soft tissue loss, inadequate blood supply after radiotherapy, bone pathology, general diseases (p605).",
            "Malunion causes: improper fixation, early removal of the immobilization device, tissue entrapment; delayed union: local factors such as infection or general factors such as osteoporosis or nutritional deficiency (p605)."
        ],
        "clinical_pearl": "Infection is the central threat: assess every fracture for host risk (pathological fracture, debility, diabetes, steroids), keep fixation rigid and the tooth-line infection controlled, and remember that a nonunion with eburnation needs its ends freshened and the entrapped tissue cleared rather than more immobilization.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the complications of mandibular fractures and their management: early complications, malunion, delayed union and nonunion.",
                     "Discuss the causes and management of nonunion of mandibular fractures."],
                    ["Complications during primary treatment of mandibular fractures.",
                     "Malunion of the mandible: causes.",
                     "Delayed union and nonunion of the mandible: causes.",
                     "Nerve damage in mandibular fractures.",
                     "Management of displaced teeth and foreign bodies in facial trauma."],
                    ["What is the reported complication rate after mandibular fracture treatment?",
                     "What is the commonest nerve complication?",
                     "What does eburnation mean?",
                     "Name two causes of malunion.",
                     "Name four causes of nonunion."])
            },
            {
                "title": "2. Overview and Complications during Primary Treatment",
                "content": """(`OMS Reference` [p604-p605])

- **Untoward sequelae**, such as **infection, bleeding, lip numbness, malocclusion, nonunion, malunion, trismus, tooth loss, paresis and cosmetic compromise**, are reported to **range as high as 40% or more**. **Employment of proper surgical protocols will reduce postoperative complications.**

**Complications during primary treatment** `[p605]`

- **Infection:** lowering the patient's **local or general resistance** predisposes to infection. **Pathological fracture, debilitated patients, diabetics and patients on steroid therapy** are more prone.
- **Nerve damage:** **anesthesia of the lower lip due to neuropraxia or neurotmesis of the inferior alveolar nerve** is the **most common complication**. **Facial nerve damage** may be seen due to **penetrating injuries**.
- **Displaced teeth and foreign bodies:** may be **swallowed**; a **chest radiograph** should be done and, if needed, **bronchoscopy**. Foreign bodies such as **glass pieces and fragments of teeth** can get buried in the soft tissues of the lip; they should be **explored and removed**.
- **Pulpitis.**
- **Gingival and periodontal complications.**"""
            },
            {
                "title": "3. Later Complications: Malunion, Delayed Union, Nonunion and Others",
                "content": """(`OMS Reference` [p605])

- **Malunion:** results from **improper fixation method, early removal of the immobilization device, tissue entrapment in the fragments**, etc.
- **Delayed union:** due to **local factors such as infection** or **general factors such as osteoporosis or nutritional deficiency**.
- **Nonunion:** radiologically **rounding off and sclerosis of the bone ends is seen; this condition is called "eburnation".** It is caused by:

    - **Infection at the fracture site**
    - **Inadequate immobilization**
    - **Unsatisfactory approximation with tissue entrapment**
    - **The ultrathin edentulous mandible in an elderly debilitated patient**
    - **Considerable loss of bone and soft tissue**
    - **Inadequate blood supply after radiotherapy**
    - **The presence of bone pathology like tumors**, etc.
    - **General diseases**, e.g. osteoporosis, nutritional deficiency, disorders of calcium metabolism.

- **Sequestration of bone.**
- **Traumatic myositis ossificans (rare).**
- **Scars.**

**Points to Remember (chapter end):** mandibular fractures in children and their management; management of mandibular fractures in adults; surgical approaches to the mandible; bone plating in mandibular fractures; complications of mandibular fracture management `[p605]`."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Complication rate?** As high as 40% or more `[p604-p605]`.
* **Infection prone?** Pathological fracture, debilitated, diabetic, steroid patients `[p605]`.
* **Commonest complication?** Lower lip anesthesia from IAN neuropraxia or neurotmesis `[p605]`.
* **Facial nerve damage when?** Penetrating injuries `[p605]`.
* **Swallowed teeth?** Chest radiograph; bronchoscopy if needed `[p605]`.
* **Lip foreign bodies?** Explore and remove `[p605]`.
* **Malunion causes?** Improper fixation, early removal of the device, tissue entrapment `[p605]`.
* **Delayed union causes?** Infection; osteoporosis or nutritional deficiency `[p605]`.
* **Eburnation?** Rounding off and sclerosis of the bone ends in nonunion `[p605]`.
* **Rare late complication?** Traumatic myositis ossificans `[p605]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Early complications list?** *Infection, nerve damage, displaced teeth and foreign bodies, pulpitis, gingival and periodontal complications* `[p605]`.
* **Later complications list?** *Malunion, delayed union, nonunion, sequestration, myositis ossificans, scars* `[p605]`.
* **Radiotherapy effect?** *Inadequate blood supply, a cause of nonunion* `[p605]`.
* **Systemic causes of nonunion?** *Osteoporosis, nutritional deficiency, calcium metabolism disorders* `[p605]`.
* **Bone pathology causing nonunion?** *Tumors* `[p605]`."""
            },
            {
                "title": "Must-Draw Diagram: Complications of Mandibular Fracture Management",
                "content": "Draw in exam: a two-column chart of early complications (infection, nerve damage, displaced teeth and foreign bodies, pulpitis, periodontal) and later complications (malunion, delayed union, nonunion with eburnation, sequestration, myositis ossificans, scars) with the causes of each. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Malunion versus Delayed Union versus Nonunion",
                "headers": ["Complication", "Causes", "Sign"],
                "rows": [
                    ["Malunion", "Improper fixation, early removal of the immobilization device, tissue entrapment", "Union in a wrong position"],
                    ["Delayed union", "Local: infection; general: osteoporosis, nutritional deficiency", "Slow healing"],
                    ["Nonunion", "Infection, inadequate immobilization, tissue entrapment, thin edentulous mandible in elderly, bone and soft tissue loss, post-radiotherapy, bone pathology, general disease", "Rounding off and sclerosis of the ends: eburnation"],
                    ["Source", "OMS Reference [p605]", ""]
                ]
            }
        ],
        "must_draw": "Draw a chart of early and later complications of mandibular fracture treatment with their causes.",
        "viva_questions": [
            "What range of complications is reported after mandibular fracture treatment? (Answer: Infection, bleeding, lip numbness, malocclusion, nonunion, malunion, trismus, tooth loss, paresis and cosmetic compromise, as high as 40% or more; proper surgical protocols reduce them. [p604-p605])",
            "Which patients are prone to infection? (Answer: Those with lowered local or general resistance: pathological fracture, debilitated patients, diabetics and patients on steroid therapy. [p605])",
            "What is the commonest nerve complication? (Answer: Lower lip anesthesia from neuropraxia or neurotmesis of the inferior alveolar nerve; facial nerve damage may occur with penetrating injuries. [p605])",
            "How are swallowed teeth and foreign bodies handled? (Answer: Chest radiograph and bronchoscopy if needed; glass or tooth fragments buried in the lip are explored and removed. [p605])",
            "List the later complications. (Answer: Malunion, delayed union, nonunion, sequestration of bone, rare traumatic myositis ossificans and scars. [p605])",
            "What causes malunion? (Answer: Improper fixation, early removal of the immobilization device, tissue entrapment in the fragments. [p605])",
            "What causes delayed union? (Answer: Local factors such as infection or general factors such as osteoporosis or nutritional deficiency. [p605])",
            "Define nonunion and its radiographic sign. (Answer: Failure of union shown radiologically by rounding off and sclerosis of the bone ends, called eburnation. [p605])",
            "List the causes of nonunion. (Answer: Infection, inadequate immobilization, unsatisfactory approximation with tissue entrapment, ultrathin edentulous mandible in an elderly debilitated patient, considerable bone and soft tissue loss, inadequate blood supply after radiotherapy, bone pathology such as tumors, general diseases such as osteoporosis, nutritional deficiency and disorders of calcium metabolism. [p605])",
            "Name other complications of mandibular fracture treatment. (Answer: Pulpitis, gingival and periodontal complications, sequestration of bone, traumatic myositis ossificans and scars. [p605])",
            "Why does radiotherapy predispose to nonunion? (Answer: It leaves an inadequate blood supply to the fracture site. [p605])",
            "What are the points to remember at the end of the chapter? (Answer: Mandibular fractures in children and their management, management in adults, surgical approaches to the mandible, bone plating, and complications of management. [p605])"
        ]
    }
]
