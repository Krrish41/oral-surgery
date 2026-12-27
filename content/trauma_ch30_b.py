# -*- coding: utf-8 -*-
"""
Chapter 30 (part B): Injuries of the Maxillofacial Skeleton (OMS Reference, PDF pages 521-541)
Topics 4-7: dental wiring and arch bars; splints; methods of fixation; bone plate osteosynthesis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_ch29_principles import _likely

TOPICS = [
    # ------------------------------------------------------------------ TOPIC 4
    {
        "id": "trauma_ch30_dental_wiring_arch_bars",
        "title": "Intermaxillary Fixation: Dental Wiring Techniques (Essig, Gilmer, Risdon, Ivy, Stout) and Erich Arch Bars",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "12 min read",
        "key_points": [
            "Wiring techniques: Essig's, Gilmer's, Risdon's, Ivy eyelet, Col. Stout's multiloop (OMS Reference, p521).",
            "Armamentarium: presterilized 26-G stainless steel wire, lengths of 20 cm; cut on a bevel; prestretched about 10%; two needle holders; wire cutters (p521).",
            "Essig: 40 cm 26-G prestretched wire, stabilization at least three teeth away from the fracture line, for dentoalveolar fractures and anchorage for IMF (p521).",
            "Gilmer: direct IMF wiring, 20 cm 26-G wire around the neck of the tooth; the most common, simple, practical method; disadvantage: complete removal of wires needed to open the mouth in an emergency (p521-p522).",
            "Risdon: horizontal wire fixation; second molars; 26-G 25 cm wire twisted into a base wire (p522).",
            "Ivy eyelet: loop around two adjacent teeth, twisted thrice; one or two eyelets per quadrant; elastics or wires can be removed and replaced without disturbing the main wiring (p522-p523).",
            "Erich arch bar: the most popular prefabricated bar; hooks up on the maxilla, down on the mandible; 26-G wire twisted clockwise (p524)."
        ],
        "clinical_pearl": "Arch bars give the most stable, least traumatic dental anchorage and bridge edentulous gaps; Ivy eyelets and elastics let you open the mouth quickly in vomiting or airway emergency, which Gilmer's direct wiring cannot do without cutting every wire.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the dental wiring techniques used for intermaxillary fixation, with steps, indications, advantages and disadvantages.",
                     "Describe Erich arch bars: application, advantages and how they are used in mandibular fractures."],
                    ["Gilmer's wiring.",
                     "Ivy eyelet wiring.",
                     "Essig's wiring.",
                     "Risdon's wiring.",
                     "Col. Stout's multiloop wiring.",
                     "Armamentarium for wiring."],
                    ["Name five wiring techniques.",
                     "Why is the wire cut on a bevel?",
                     "Why is the wire prestretched?",
                     "In which direction are arch bar ligatures twisted and why?",
                     "On which jaw are arch bar hooks directed upwards?"])
            },
            {
                "title": "2. Types and Armamentarium",
                "content": """**Different types of dental wiring techniques** `[p521]`: Essig's wiring; Gilmer's wiring; Risdon's wiring; Ivy eyelet wiring; Col. Stout's multiloop wiring (Figs 30.4 to 30.8).

**Armamentarium for wiring** `[p521]`:

- **Presterilized 26-G stainless steel wire** spool, or wires cut into **20 cm** lengths. Wires are always **cut on a bevel**, so the bevel acts as a needle point to pass through the interdental areas.
- Wires should be **prestretched about 10%** to prevent loosening after fixing to the teeth.
- **Two needle holders or wire holders**.
- **Wire cutters**."""
            },
            {
                "title": "3. Essig's Wiring",
                "content": """(`OMS Reference` [p521])

- Stabilises **dentoalveolar fractures** in individual dental arches; also an **anchoring device for IMF**; **luxated teeth** can also be stabilised (Fig. 30.4).
- **Requirement**: sufficient number of teeth on either side of the fracture line for anchorage.
- **Wire**: **40 cm long, 26-G, prestretched**.

**Steps:**

1. Push luxated teeth back into their sockets; choose the stabilization area **at least three teeth away from the fracture line**.
2. Pass the wire around the necks of the chosen teeth: one end goes buccal to lingual and the other lingual to buccal in each interdental space.
3. Stretch the buccal end to brace the buccal side of the necks of the teeth near the fracture line, and on the opposite side again leave **at least three teeth** from the fracture line.
4. Repeat on the lingual side; the ends are brought out on the buccal side of the last anchoring tooth after lacing the necks of three teeth on the opposite side.
5. Twist the buccal and lingual wires together, cut short, tuck into the interdental space: **two base wires** (buccal and lingual) result.
6. Pass **additional small wires interdentally around the base wires** to secure them tightly beyond the cingulum; twist, cut and tuck so sharp ends do not hurt."""
            },
            {
                "title": "4. Gilmer's Wiring",
                "content": """(`OMS Reference` [p521-p522])

- A **direct wiring method of IMF** between maxillary and mandibular teeth (Fig. 30.5); the **most common, simple and practical** method; secures the teeth and stabilises the jaw.
- Choose **a few firm teeth in each jaw**; **at least one tooth anterior and one posterior to the fracture** must be available; best to involve multiple teeth to lessen the strain on any individual tooth. **Do not apply wire to a tooth directly adjacent to the fracture.**
- **Wire**: **20 cm, 26-G stainless steel**.

**Steps:**

1. Pass the wire around the neck of the chosen tooth; bring **both ends out on the buccal surface** and twist manually, keeping the twists **close to the tooth**.
2. Complete the twisting by grasping both ends with a wire holder, **maintaining lateral traction while twisting** to avoid wire breakage.
3. Choose a couple of teeth in each arch and **leave the twisted wires long, clamped**.
4. After fracture reduction, **twist each mandibular wire tightly with its corresponding maxillary wire**.
5. Cut short and turn the sharp ends into the interdental space.

**Disadvantages** `[p522]`: **complete removal of the wires is needed to open the mouth in an emergency**; **extrusion of teeth** from excess load if very few teeth are chosen for anchorage."""
            },
            {
                "title": "5. Risdon's Wiring",
                "content": """(`OMS Reference` [p522])

- A commonly used method of **horizontal wire fixation**; certain fractures are treated adequately by this method alone; some need additional stabilization.
- **Second molars** on either side are usually chosen for anchorage; **26-G, 25 cm** wire.

**Steps:**

1. Pass the wire around the neck of the second molar on each side; bring both ends out buccally and **twist the ends together for their entire length** to form a strong **base wire** from each second molar towards the midline.
2. Grasp and **cross the two twisted base wires at the midline** with a wire holder; do the final twisting adapting the base wires to the necks of the teeth on the buccal side; cut excess and tuck the ends in the interdental space.
3. Secure the base wire to each tooth with **additional interdental wires**: a small wire passes from the distal surface of the tooth **below the base wire** to the lingual side and returns on the buccal surface from the mesial interdental space **above the base wire**; the two ends are twisted, cut and finished in the interdental space.
4. Engage each tooth in the same way so the base wire is fully secured to the arch.

This horizontal wiring offers **strong fixation** (Fig. 30.6)."""
            },
            {
                "title": "6. Ivy Eyelet Wiring",
                "content": """(`OMS Reference` [p522-p523])

- The Ivy loop **embraces two adjacent teeth**; **26-G stainless steel wire cut in 20 cm lengths**.
- A loop is formed in the centre of the wire around the **beak of a towel clip or the shank of a dental bur** and **twisted thrice** with the two tail ends. Loops can be **preformed and stored in cold sterilizing solution** for emergencies.

**Steps:**

1. Pass the two tail ends through the interdental space of the two selected teeth from buccal to lingual.
2. One end passes around the **distal tooth** lingually, comes out from the **distal interdental space** on the buccal side and is **threaded through the loop**.
3. The other tail end goes around the lingual surface of the **mesial tooth** and emerges buccally from the **mesial interdental space**, where it meets the first end.
4. Cross and twist the two wires together with the wire holder, cut short and finish; **adjust the loop and bend it towards the gingiva**.
5. Mandibular eyelets are secured to maxillary eyelets by **rubber bands or joining wires**.

**Points** `[p523]`: place **one or two eyelets in each quadrant**. Eyelet wiring is an asset: rubber bands or bridging wires can be **removed and replaced without disturbing the main wiring**; if a wire breaks, **only that eyelet** is removed and replaced (Figs 30.7A to C)."""
            },
            {
                "title": "7. Col. Stout's Multiloop Wiring",
                "content": """(`OMS Reference` [p523-p524])

- The **four posterior quadrants** are used (Figs 30.8A to C). **Four pieces of 26-G, 20 cm** wire, and a piece of **solder wire or any thick wire** to make the loops.

**Steps:**

1. Adapt the solder wire to the buccal surface of the teeth in the first quadrant.
2. Fold the 20 cm prestretched wire into equal parts: one part is the **stationary wire**, adapted on the buccal side from the midline back to the **second molar (or last existing tooth)**.
3. Take the **working end** distal to the second molar, around it on the lingual side, through the **mesial interdental space** to the buccal side, emerging **under the solder wire and the stationary wire**.
4. Loop it around both wires and return through the interdental space (buccal to lingual); from the lingual side go around the next tooth; repeat for each tooth to the midline.
5. Shift the solder wire ahead once a loop is formed and **twist the loop three times to form an eyelet**.
6. Finish by twisting the stationary and working ends together, cutting short and pressing into the interdental space; repeat in the other three quadrants.

**Elastics or wires** `[p524]`: for **elastic traction**, bend the eyelets **away from the occlusal plane** (hooks); for **wires**, bend the loops **towards the occlusal plane**. It is desirable to use **elastics in the initial recovery period** instead of wires: in **vomiting or an emergency airway problem** elastics are easily removed."""
            },
            {
                "title": "8. Arch Bars (Erich Arch Bar)",
                "content": """(`OMS Reference` [p524-p525])

- Many prefabricated arch bars exist; the **most popular and commonly used is the Erich arch bar**: prefabricated, **hooks incorporated on the outer surface**, flat **malleable stainless steel** strip; effective, quick and inexpensive; supplied in **spool form**.
- Cut the bar **accurately to the length of the dental arch** so protruding ends do not injure soft tissue. A bar is fixed to each of the upper and lower arches (Figs 30.9A and B).
- **Upper jaw: hooks directed upwards; lower jaw: hooks directed downwards.**

**Steps:**

1. Adapt the bar to the buccal surface of each arch by bending, starting at the **buccal side of the last tooth**, progressing past the midline and finishing at the other end.
2. Fix the bar to each tooth with **26-G stainless steel wire** passed from the **mesial surface** of a tooth to the lingual side and back to the buccal side from the **distal surface**; one end of the wire lies **above the bar and the other below**.
3. Twist the two ends together to attach the bar securely to the necks of the teeth. **Twisting is always clockwise**, so later removal is anticlockwise.

**Inadequate stability results from** improper adaptation of the bar, ligation of an insufficient number of teeth and inefficient tightening.

**Advantages** `[p524]`: less trauma because of the thin wire; **greater stability in an arch even if teeth are missing** (edentulous gaps are spanned by the rigid appliance); if a wire breaks the fixation generally does not suffer and it is easily replaced; **hooks are flat and do not irritate tissue**. In **displaced mandibular body fractures** the arch bar can be **divided and placed on either side of the fracture line**; elastic traction reduces the fracture into normal occlusion, then elastics are replaced by wiring `[p524-p525]`. Its use is **accepted universally** `[p525]`."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Wire gauge and length?** 26-G stainless steel, 20 cm (Essig 40 cm, Risdon 25 cm) `[p521-p522]`.
* **Why prestretch 10%?** To prevent loosening after fixing `[p521]`.
* **Why bevel-cut?** The bevel acts as a needle point through interdental areas `[p521]`.
* **Most common simple IMF wiring?** Gilmer's `[p521]`.
* **Disadvantage of Gilmer?** Cannot open the mouth in an emergency without removing all wires; tooth extrusion if few teeth used `[p522]`.
* **Horizontal wire fixation?** Risdon's, anchored on second molars `[p522]`.
* **Which eyelets can be replaced singly?** Ivy `[p523]`.
* **Hooks on the Erich bar?** Upward on the maxilla, downward on the mandible `[p524]`.
* **Twist direction?** Clockwise `[p524]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Essig stabilization distance?** *At least three teeth away from the fracture line* `[p521]`.
* **Essig base wires?** *One buccal and one lingual, secured by small interdental wires* `[p521]`.
* **Gilmer tooth selection?** *One anterior and one posterior to the fracture; never directly adjacent* `[p521]`.
* **Gilmer twisting?** *Close to the tooth, with lateral traction on the wire holder* `[p521]`.
* **Risdon anchorage?** *Second molars* `[p522]`.
* **Ivy loop made on?** *Towel clip beak or bur shank, twisted thrice* `[p522]`.
* **Ivy storage?** *Preformed loops in cold sterilizing solution* `[p522]`.
* **Ivy number?** *One or two per quadrant* `[p523]`.
* **Stout quadrants?** *Four posterior quadrants, four 20 cm wires, solder wire* `[p523]`.
* **Stout elastics versus wires?** *Eyelets bent away from the occlusal plane for elastics; loops bent toward it for wires* `[p524]`.
* **Erich arch bar form?** *Spool of flat malleable stainless steel with hooks* `[p524]`.
* **Arch bar in body fracture?** *Divided and placed either side of the fracture line, elastic traction* `[p524]`."""
            },
            {
                "title": "Must-Draw Diagram: Dental Wiring Techniques and the Erich Arch Bar",
                "content": "Draw in exam: five small arch sketches (Essig, Gilmer, Risdon, Ivy eyelet, Stout loops) with the wire path, and an Erich arch bar with hooks (up on the maxilla, down on the mandible) ligated by wire twisted clockwise. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Dental Wiring Techniques Compared",
                "headers": ["Technique", "Wire", "Teeth and use", "Key feature"],
                "rows": [
                    ["Essig", "40 cm, 26-G, prestretched", "At least three teeth from fracture; dentoalveolar fractures, luxated teeth, IMF anchor", "Two base wires (buccal, lingual) plus small interdental wires"],
                    ["Gilmer", "20 cm, 26-G", "One tooth anterior and one posterior to the fracture", "Direct IMF; simplest; all wires removed to open mouth"],
                    ["Risdon", "25 cm, 26-G", "Second molars both sides", "Horizontal base wire, strong fixation"],
                    ["Ivy eyelet", "20 cm, 26-G", "Two adjacent teeth; one or two per quadrant", "Elastics or wires replaced singly"],
                    ["Stout multiloop", "Four 20 cm, 26-G, solder wire", "Four posterior quadrants", "Eyelets away from (elastics) or towards (wires) the occlusal plane"],
                    ["Source", "OMS Reference [p521-p524]", "", ""]
                ]
            }
        ],
        "must_draw": "Draw the five wiring techniques as arch sketches with wire paths and an Erich arch bar with its hook direction on each jaw.",
        "viva_questions": [
            "Name the dental wiring techniques. (Answer: Essig's, Gilmer's, Risdon's, Ivy eyelet, Col. Stout's multiloop. [p521])",
            "Describe the wire used. (Answer: Presterilized 26-G stainless steel, 20 cm lengths, cut on a bevel to act as a needle, prestretched about 10%. [p521])",
            "What equipment is needed? (Answer: Two needle holders or wire holders and wire cutters, with the wire. [p521])",
            "Describe Essig's wiring. (Answer: 40 cm 26-G wire around the necks of teeth starting at least three teeth from the fracture line; buccal and lingual base wires twisted and secured by small interdental wires; for dentoalveolar fractures and IMF anchorage. [p521])",
            "Describe Gilmer's wiring and its disadvantages. (Answer: 20 cm 26-G wire around the neck of a tooth, ends twisted buccally; mandibular wires twisted with maxillary after reduction; needs complete wire removal to open the mouth in emergency, may extrude teeth. [p521-p522])",
            "How is Risdon's wiring done? (Answer: 26-G 25 cm wire around the second molars, twisted to a base wire, crossed at the midline, and secured to each tooth by interdental wires. [p522])",
            "How is an Ivy eyelet made and used? (Answer: Loop twisted thrice around a towel clip beak or bur shank; tails passed around two adjacent teeth and through the loop; one or two per quadrant; elastics or bridging wires attach upper to lower. [p522-p523])",
            "What is the advantage of Ivy eyelets? (Answer: Rubber bands or wires can be removed and replaced without disturbing the main wiring; a broken wire needs replacement of only that eyelet. [p523])",
            "Describe Col. Stout's multiloop wiring. (Answer: Four 20 cm wires with a solder wire; a stationary wire and a working end loop around both at each tooth, twisted into eyelets in the four posterior quadrants. [p523-p524])",
            "How do you choose elastics or wires in Stout's wiring? (Answer: Eyelets bent away from the occlusal plane for elastics; towards it for wires; elastics preferred early as they can be removed in vomiting or airway emergency. [p524])",
            "What is the Erich arch bar? (Answer: A prefabricated flat malleable stainless steel bar with hooks on the outer surface, supplied as a spool, cut to arch length. [p524])",
            "How is an arch bar applied? (Answer: Hooks up on the maxilla and down on the mandible; bent from the last tooth past the midline; ligated to each tooth with 26-G wire passed mesial to lingual and back distally, one end above and one below the bar, twisted clockwise. [p524])",
            "List the advantages of arch bars. (Answer: Thin wire so less trauma, stable even with missing teeth, a broken wire does not compromise fixation, flat hooks do not irritate, can be divided in displaced body fractures. [p524-p525])",
            "What causes inadequate arch bar stability? (Answer: Improper adaptation, insufficient teeth ligated, inefficient tightening. [p524])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 5
    {
        "id": "trauma_ch30_splints_peralveolar_circumferential_wiring",
        "title": "Splints for Jaw Fractures: Lateral Compression Splint, Gunning Splint, Peralveolar and Circumferential Wiring, Cast Metal Splint",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "10 min read",
        "key_points": [
            "Custom splints (acrylic or cast metal) are indicated when wiring will not give adequate fixation, when horizontal splinting is needed without closing the mouth, when both jaws are edentulous, in growing children with mixed dentition, and in pregnant or mentally challenged patients where IML is not desirable (OMS Reference, p525).",
            "Acrylic splints: lateral compression splint and gunning splint (p525).",
            "Lateral compression splint: mandibular arch, mainly children with mixed dentition; 19-G wire reinforcement; fixed by interdental or circummandibular wiring (p525-p526).",
            "Gunning splint: edentulous jaws; circumferential wiring to the mandible and peralveolar wiring to the maxilla (p526).",
            "Peralveolar wiring through Kelsey-Fry bone awl introducer with 26-G wire in the canine region (p527).",
            "Circummandibular wiring: Obwegeser's method, two wires in the canine region under GA, long no. 18 hypodermic needle, Kelsey-Fry awl or Reverdin needle, 26-G or 28-G wire (p527-p528).",
            "Cast metal splint: 28-G sheet wax wax-up, cemented; expensive and time consuming (p528)."
        ],
        "clinical_pearl": "When there are no teeth to wire (edentulous jaws) or the dentition is mixed, the denture or a gunning splint becomes the anchorage: circumferential wires hold the mandibular splint and peralveolar wires hold the maxillary one, with grooves in the canine region so the wires cannot slip.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the splints used in the management of jaw fractures with their indications, construction and fixation.",
                     "Describe the gunning splint and the wiring procedures used to fix it."],
                    ["Lateral compression splint.",
                     "Gunning splint: construction.",
                     "Peralveolar wiring.",
                     "Circumferential (circummandibular) wiring, Obwegeser's method.",
                     "Cast metal splint."],
                    ["List indications of custom made splints.",
                     "What is a gunning splint?",
                     "Which instrument passes the peralveolar wire?",
                     "What wire reinforces the lateral compression splint?",
                     "Why are grooves made in the canine region of a gunning splint?"])
            },
            {
                "title": "2. Custom Made Splints: Indications",
                "content": """Custom made appliances are fabricated for the individual patient, in **acrylic or cast metal** `[p525]`.

**Indications** `[p525]`:

1. When **wiring of the teeth will not provide adequate fixation**.
2. When **horizontal splinting across the fracture zone** is required **without closing the patient's mouth**.
3. When **both jaws are edentulous**.
4. In **growing children** with mixed dentition where the number of firm teeth for anchorage is not adequate.
5. In **pregnant women and mentally challenged patients**, where IML is not desirable.

**Acrylic splints**: **lateral compression splint** and **gunning splint** `[p525]`."""
            },
            {
                "title": "3. Lateral Compression Splint",
                "content": """(`OMS Reference` [p525-p526])

- Made for **stabilization of the mandibular arch** (Figs 30.10A to H). Mainly in **children with mixed dentition and developing tooth buds** (open reduction and direct fixation contraindicated). Also in **adult mandibular body fracture** when stability cannot be obtained by other horizontal wiring methods. Can be made of **self-curing acrylic** (quicker, easier).

**Construction:**

1. Obtain **upper and lower impressions** and prepare stone plaster models.
2. On the mandibular cast **mark the fracture line and cut the cast** at it.
3. **Assemble the cut cast** by checking occlusion with the maxillary cast and seal it in the desired position with **sticky wax**.
4. Adapt a **19-G wire** to the entire circumference of the mandibular arch at the **necks of the teeth**, buccal and lingual: start bending on the buccal surface in the midline, take it lingually from the distal aspect of the last molar (concave, adapting to each tooth), bring the end to the buccal surface around the last molar on the opposite side and to the midline to meet the first end. It **reinforces the splint** and acts as a **connector between the lingual and buccal flanges**.
5. Fabricate the acrylic splint on the cast incorporating the bent wire; leave the **occlusal surfaces open** while constructing buccal and lingual flanges; **hooks** can be added on the buccal surface if required.
6. Fit to the lower arch by **interdental wiring** or **circumferential (circummandibular) wiring**."""
            },
            {
                "title": "4. Gunning Splint and Its Construction",
                "content": """(`OMS Reference` [p526-p527])

- For **edentulous jaws**: the patient's **own dentures suitably modified**, or a specially constructed **gunning splint**. **Circumferential wiring** fixes the splint to the mandibular bone; the upper denture or splint is fixed to the maxilla by **peralveolar wiring** (Figs 30.11A to D).

**Construction of the gunning splint** `[p527]`:

1. Upper and lower impressions taken.
2. Plaster casts made.
3. Cast cut and assembled (if there is a lot of displacement).
4. Upper and lower **base plates** adapted.
5. **Bite blocks in the posterior region only**.
6. Upper and lower plates with bite blocks made in **heat cure acrylic leaving the anterior region open for feeding**.
7. **Hooks** incorporated on the buccal side of the bite blocks.
8. **Grooves in both splints in the canine region** to prevent the peralveolar and circumferential wires slipping along the splint surface."""
            },
            {
                "title": "5. Peralveolar Wiring Procedure",
                "content": """(`OMS Reference` [p527])

- The patient's own upper denture or upper gunning splint is fitted to the maxillary ridge by **two peralveolar wires in the canine region** on either side; under **local anesthesia or GA** if required (Fig. 30.12).

**Steps:**

1. Place the splint firmly; **prick the buccal sulcus mucous membrane opposite the canine groove with a straight needle dipped in marking ink**, corresponding to the entry of the introducer.
2. Make a similar mark on the **palatal aspect** at the correct point of emergence.
3. With a **boring action** push the **peralveolar introducer (Kelsey-Fry bone-awl introducer)** from buccal to palatal surface using the marks as guide.
4. When the tip appears on the palate, thread **26-G wire** through the eye and withdraw the introducer, carrying the wire to the buccal side; grasp both ends with the wire holder.
5. Repeat on the opposite side; replace the splint, adjust the wires over it, **twist over the grooves**, cut and **tuck the ends into the grooves**."""
            },
            {
                "title": "6. Circumferential (Circummandibular) Wiring: Obwegeser's Method",
                "content": """(`OMS Reference` [p527-p528])

- Used after reduction of the mandibular fracture to fix a lateral compression or gunning splint to the mandibular bone. **Two wires in the canine region on either side**, under **GA** after reduction (Figs 30.13 and 30.14).
- Instrument: a **long no. 18 hypodermic needle**, a **Kelsey-Fry curved bone awl** or a specially designed **Reverdin needle**.

**Steps:**

1. Palpate the lower border of the mandible in the canine region; **pierce the skin beneath the lower border** with the introducer point, keeping **close contact with the lingual surface of the bone**, emerging through the **floor of the mouth** close to the alveolar mucoperiosteum.
2. Insert a **26-G or 28-G wire** through the eye (or lumen of the needle) and bend it back upon itself.
3. Withdraw the introducer along the same pathway to the lower border; **do not withdraw the tip from the tissues**, but move it around the lower border and direct it upwards along the **buccal surface** to emerge through the sulcus.
4. Detach the wire and withdraw the introducer through the original entry.
5. Grasp both wire ends and use a **to and fro sawing motion** so the wire cuts through the intervening tissues and lies in contact with the lower border.
6. Adjust the splint; twist the lingual and buccal wire ends in the **canine grooves**, cut and finish inwards."""
            },
            {
                "title": "7. Cast Metal Splint",
                "content": """(`OMS Reference` [p528])

- Fabricated in various metals in the laboratory (Fig. 30.15). Needs **impressions of both arches**.
- The **lower cast is sawed through the line of fracture**, reassembled in proper occlusion and fixed by pouring a base.
- The splint is formed to the gingival margins in **28-G sheet wax**; occlusal relations are established in the wax-up by checking **centric relation** with the opposite cast while the wax is soft; the wax-up is cast.
- Used in **adult patients with few firm teeth**; **cemented** to the reduced fractured jaw.
- **More expensive than acrylic** and **time consuming**, so not used routinely."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **When is a custom splint indicated?** Inadequate wiring fixation, horizontal splinting without closing the mouth, edentulous jaws, mixed dentition, pregnant or mentally challenged patients `[p525]`.
* **Lateral compression splint is for?** Mandibular arch, mainly children with mixed dentition `[p525]`.
* **Reinforcing wire?** 19-G `[p526]`.
* **Gunning splint is for?** Edentulous jaws `[p526]`.
* **How is the gunning splint fixed?** Circumferential wiring (mandible), peralveolar wiring (maxilla) `[p526]`.
* **Bite blocks?** Posterior only; anterior region open for feeding `[p527]`.
* **Introducer for peralveolar wire?** Kelsey-Fry bone-awl `[p527]`.
* **Obwegeser's method?** Circummandibular wiring, two wires in the canine region under GA `[p527]`.
* **Why not cast metal splints routinely?** Expensive, time consuming `[p528]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Splint materials?** *Acrylic or cast metal* `[p525]`.
* **Lateral compression splint cast step?** *Cut at the fracture line, reassemble in occlusion with sticky wax* `[p526]`.
* **Occlusal surfaces of the lateral compression splint?** *Left open* `[p526]`.
* **Gunning splint acrylic?** *Heat cure* `[p527]`.
* **Hooks?** *Buccal side of the bite blocks* `[p527]`.
* **Grooves?** *Canine region, to stop wires slipping* `[p527]`.
* **Peralveolar wire gauge?** *26-G* `[p527]`.
* **Circumferential wire gauge?** *26-G or 28-G* `[p527-p528]`.
* **Needle options?** *Long no. 18 hypodermic needle, Kelsey-Fry awl, Reverdin needle* `[p528]`.
* **Wax for cast splint?** *28-G sheet wax* `[p528]`."""
            },
            {
                "title": "Must-Draw Diagram: Gunning Splint and Its Wiring",
                "content": "Draw in exam: upper and lower gunning splints with posterior bite blocks, anterior feeding gap, buccal hooks and canine grooves, with peralveolar wires (maxilla) and circumferential wires (mandible) over the grooves. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Lateral Compression Splint versus Gunning Splint",
                "headers": ["Feature", "Lateral compression splint", "Gunning splint"],
                "rows": [
                    ["Jaw and patient", "Mandibular arch; children with mixed dentition; adult body fracture", "Edentulous jaws (or modified own dentures)"],
                    ["Material", "Self-curing acrylic with 19-G wire reinforcement", "Heat cure acrylic with bite blocks"],
                    ["Features", "Buccal and lingual flanges, occlusal surface open, optional hooks", "Posterior bite blocks, anterior opening for feeding, buccal hooks, canine grooves"],
                    ["Fixation", "Interdental wiring or circummandibular wiring", "Circumferential wiring (mandible), peralveolar wiring (maxilla)"],
                    ["Source", "OMS Reference [p525-p526]", "OMS Reference [p526-p527]"]
                ]
            }
        ],
        "must_draw": "Draw the gunning splints (bite blocks, feeding gap, hooks, canine grooves) and the peralveolar and circumferential wires passing over the grooves.",
        "viva_questions": [
            "When are custom made splints indicated? (Answer: Wiring inadequate, horizontal splinting without closing the mouth, both jaws edentulous, growing children with too few firm teeth, pregnant or mentally challenged patients where IML is undesirable. [p525])",
            "Name the acrylic splints. (Answer: Lateral compression splint and gunning splint. [p525])",
            "Where is the lateral compression splint used? (Answer: Mandibular arch stabilization, mainly in mixed dentition children with developing tooth buds where open reduction is contraindicated, and adult body fractures lacking stability. [p525-p526])",
            "Describe its construction. (Answer: Impressions and casts, cast cut at the fracture line and reassembled in occlusion with sticky wax, 19-G wire adapted at the necks of the teeth buccally and lingually, acrylic flanges around it with occlusal surfaces open, optional hooks. [p526])",
            "How is it fixed? (Answer: By interdental wiring or circummandibular wiring. [p526])",
            "What is a gunning splint? (Answer: The patient's modified dentures or a specially constructed splint for edentulous jaws, fixed by circumferential wiring below and peralveolar wiring above. [p526])",
            "Give the steps of constructing a gunning splint. (Answer: Impressions, casts (cut and assembled if displaced), base plates, posterior bite blocks, heat cure acrylic leaving the anterior open for feeding, buccal hooks, canine grooves. [p527])",
            "Why are the grooves needed? (Answer: To prevent the peralveolar and circumferential wires slipping along the splint surface. [p527])",
            "Describe peralveolar wiring. (Answer: Two wires in the canine region; mark the sulcus and palate with ink, push a Kelsey-Fry introducer buccal to palatal, thread 26-G wire, withdraw, repeat, twist over the grooves. [p527])",
            "Describe Obwegeser's circumferential wiring. (Answer: Under GA after reduction, a no. 18 needle or Kelsey-Fry awl or Reverdin needle passed beneath the lower border close to the lingual cortex to the floor of the mouth, wire threaded, introducer rotated around the lower border to the sulcus, wire sawed down to the border, twisted in the canine grooves. [p527-p528])",
            "Which wires are used for circumferential wiring? (Answer: 26-G or 28-G. [p528])",
            "Describe the cast metal splint. (Answer: Cast sawed at the fracture line and reassembled in occlusion, 28-G sheet wax pattern with centric relation checked, cast in metal and cemented to the reduced jaw. [p528])",
            "Why is the cast metal splint not used routinely? (Answer: It is more expensive than acrylic and the construction is time consuming. [p528])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 6
    {
        "id": "trauma_ch30_methods_of_fixation_external_internal_suspension",
        "title": "Methods of Fixation: External Fixation (Head Cap, Halo), Internal Suspension, Transosseous Wiring, Antral Pack and Balloon",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "12 min read",
        "key_points": [
            "Treatment without fixation: minimal displacement and mobility, green stick fractures, elderly edentulous high-risk patients without gross displacement (OMS Reference, p528).",
            "Intraoral fixation alone: dentoalveolar fractures, unilateral maxillary fracture, dentulous mandibular body fracture with minimal displacement, edentulous mandibular body fractures (p528-p529).",
            "External fixation: plaster of Paris head cap or prefabricated head frames; Halo frame devised by Crewe in 1943 (p529).",
            "Craniomaxillary fixation: skull to maxillary arch; craniomandibular fixation: mandibular arch to skull (p529-p530).",
            "Internal (direct suspension): wires from stable skeletal points above the fracture (pyriform fossa, zygomatic buttress, zygomatic arch, infraorbital rim, zygomatic process of the frontal bone); first described by Adams in 1943 (p530, p532).",
            "Circumzygomatic wiring: Lesney, 1953 (p533-p535).",
            "Antral pack not retained for more than two weeks; Foley's catheter no. 16 or 18 balloon with 20 mL saline for 1-2 weeks (p535-p536)."
        ],
        "clinical_pearl": "Suspension wires are always passed from a stable point above the fracture line and on both sides to keep the balance; direct suspension of the upper jaw is permissible only when precise articulation is not required, and mandibulomaxillary fixation is contraindicated with severe nasal obstruction unless a tracheostomy is done.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the methods of fixation of facial fractures: intraoral, external skeletal fixation and internal (suspension) fixation.",
                     "Describe the external skeletal fixation of midface fractures, including the plaster head cap and halo frame."],
                    ["Craniomaxillary and craniomandibular fixation.",
                     "Circumzygomatic wiring.",
                     "Direct suspension wiring (Adams) and its advantages.",
                     "Transosseous (interosseous) wiring: sites and disadvantages.",
                     "Antral pack and balloon catheter for orbital floor and zygomatic fractures.",
                     "Construction of a plaster of Paris head cap."],
                    ["When is treatment without fixation reserved?",
                     "Who devised the Halo frame and when?",
                     "Name five areas for direct suspension of wires.",
                     "Name two transfixation wires or pins.",
                     "For how long is an antral pack retained?"])
            },
            {
                "title": "2. Treatment without Fixation and with Intraoral Fixation Alone",
                "content": """Fixation is required in the majority of facial fractures `[p528]`.

**Treatment without any form of fixation** is reserved for `[p528]`:

1. Fractures with **minimal displacement and mobility**, without occlusal discrepancy or with very minimal discrepancy.
2. **Green stick fractures**.
3. **Elderly edentulous patients in the high or poor risk category** with no gross displacement.

**Intraoral fixation alone** can treat `[p528-p529]`: **dentoalveolar fractures**; **unilateral fracture of the maxilla**; **dentulous mandibular body fracture** with minimal or no displacement; **edentulous mandibular body fractures**. It is achieved by:

- an **arch bar** or suitable **wiring method**;
- **cap splints** with locking plates and a connecting bar;
- **acrylic splints** (lateral compression or gunning);
- **IML or IMF**: whenever required the jaws are rigidly fixed to each other in centric occlusion; both jaws are united as a block and, in **maxillary fractures, must be fixed to the skull**."""
            },
            {
                "title": "3. External Fixation: Head Cap, Head Frames, Halo Frame",
                "content": """(`OMS Reference` [p529])

- The **intact skull** is the fixation point. Usually a **plaster of Paris head cap** is used. **Rigid connection** follows by **connecting bars** attached on both sides to the intraoral arch bars and leading out of the mouth; **small cross struts on the side bars** are used for elastic traction (Fig. 30.16).
- Instead of plaster, **prefabricated head frames** (metal or leather straps, tiara-shaped) secured directly to the head. They give **absolute stability**, are **more easily applied to an unconscious patient**, and can be used with **frontal bone and cranial vault fractures**.
- The metallic **Halo frame, devised by Crewe in 1943**, is secured directly to the skull by **multiple screw pins inserted into the external cortex**. **Vertical rods, bilateral check wires and side bars** can be added; a versatile apparatus of great stability (Figs 30.17 to 30.19).

**Different possibilities for external skeletal fixation** `[p529]`: plaster of Paris head cap, intraoral arch bars, side bars fixed to the upper arch bar, connection between side bars and head cap by **bilateral elastic bands**, **bilateral rods and universal joints**, or **bilateral transbuccal cheek wires attached to the arch bars**; or a **Halo frame** (instead of the head cap) with traction and fixation elements and intraoral splints.

**Types of extraoral fixation** `[p529-p530]`:

| Type | Description |
|---|---|
| **Craniomaxillary** | Fixation between the skull and the maxillary arch: a **rigid direct suspension of the detached middle third** by connecting maxillary arch bars to an external head gear, via a **vertical rod fixed through universal joints to a projecting bar** screwed on the arch bars or splints |
| **Craniomandibular** | Fixation between the mandibular arch and the skull: the fractured middle third is **sandwiched between the intact skull and the rigid mandible**; by connecting a **mandibular splint to a plaster head cap via an anterior projecting bar and vertical rod**, or by **bilateral transbuccal wires from the head caps to a mandibular arch bar** |
| **Halo frame** | Can be the fixed anchorage point in both craniomaxillary and craniomandibular methods (Figs 30.19A and B) |"""
            },
            {
                "title": "4. Plaster of Paris Head Cap: Construction",
                "content": """(`OMS Reference` [p532])

- An accurately fitting, firm, comfortable cap is an art; an **ill fitting, loose head cap** is uncomfortable, offers no stability, and may cause **edema from friction and dull headache**.

**Armamentarium:** **12 inch long, 6 inch wide stockinette**; a pair of heavy scissors; **four to five 3 inch wide plaster of Paris orthopedic bandages**; vertical bars and attachments.

**Procedure:**

1. **Trim a male patient's hair**; a female's hair is tied up on top of the head with a ribbon.
2. Pass the **stockinette sleeve** over the head without disturbing the hair.
3. Immerse the plaster bandage in **cold water**; the first turn goes round the head **just above the supraorbital ridge**, tight and shaped.
4. The second bandage goes **higher up the forehead** and well down **below the occiput** posteriorly.
5. After the first two bandages, adjust the **retention ends of the head cap framework** against the cap surface; apply the **third bandage over the ends of the framework** to embed them.
6. Trim excess stockinette and **turn it over the wet plaster bandage**; once set, the cap is firmly secured to the cranium.
7. Incorporate additional attachments or wires and attach them indirectly to the maxillary or mandibular arch bars."""
            },
            {
                "title": "5. Internal Fixation: Direct Suspension (Adams) and Indirect Support",
                "content": """**Internal fixation** is achieved entirely or primarily by **passing wires within the tissues** `[p530]`.

**Direct suspension** `[p530]`: the same principle as extraoral fixation, except **wires are passed subcutaneously from stable skeletal points into the oral cavity** and fixed on both sides to the arch bars under traction (**craniofacial suspension**, Figs 30.20 and 30.21). Wires are **always passed from a stable point above the fracture line**. Areas: **a. pyriform fossa; b. zygomatic buttress; c. zygomatic arch; d. infraorbital rim; e. zygomatic process of the frontal bone**.

**Indirect support** `[p530]`: **craniomandibular suspension** sandwiches the fractured areas between the mandible and some part of the facial skeleton above the fracture, via suspensory wires connected to a mandibular arch bar, at the same sites.

**History and advantages** `[p532]`: the principle of internal wire suspension was first described by **Adams in 1943** (**Adams' suspensory wires**). Advantages over external skeletal fixation:

- No cumbersome apparatus.
- Can be used in **scalp injuries**.
- Patients **cannot interfere** (mental derangement, cerebral irritation).
- Simple, **minimum armamentarium**.
- **No elaborate laboratory facilities**.

**Limits** `[p532-p533]`: direct suspension of the upper jaw is permissible when **precise articulation is not required**, e.g. **one or both jaws edentulous** and when **immobilization of the mandible is not needed**. **Fixation of the mandible with the maxilla is contraindicated with severe associated nasal obstruction unless a tracheostomy is performed.**

**Technique** `[p533]`: suspensory wires are secured to the arch bars through **holes drilled in the bone by small incisions** at: **margins of the pyriform fossa; zygomatic buttress; infraorbital margin** (intraoral incision for these three); **zygomatic process of the frontal bone** (extraoral incision). After reduction, one end of the wire passes through the drilled hole and returns to its point of origin on the splint or arch bar, and the free ends are twisted together. **All suspensory wires are passed bilaterally to maintain balance**; the fractured facial skeleton is suspended from the intact skeleton (Figs 30.26A to C).

**Wiring at the zygomatic process of the frontal bone** `[p533]`: incision along an upper **Crow's foot wrinkle** overlying the zygomaticofrontal suture, or an incision parallel to and within the hair of the outer third of the eyebrow. **Direct transosseous wiring** between the zygomatic process of the frontal bone and the frontal process of the zygomatic bone is carried out first in **LeFort III type** fractures. A **6 inch 26-G stainless steel wire** is threaded through the upper drill hole; the two ends are passed down the **temporoposterior surface of the zygomatic bone** to emerge in the buccal vestibule in the **maxillary second molar region** (bone awl or long curved **18-G** hypodermic needle) and secured in the usual manner; take care **neither wire is twisted or kinked** so removal is easy."""
            },
            {
                "title": "6. Circumzygomatic Wiring (Lesney, 1953)",
                "content": """(`OMS Reference` [p533-p535])

- Wires pass through the tissues over the **zygomatic arches**, both ends secured to the splint or arch bar. Technique **described by Lesney in 1953** (Figs 30.28A and B).

**Steps:**

1. Palpate the entire zygomatic arch; turn the head sideways so the arch is prominent.
2. Enter a **small skin stab incision at the upper border of the anterior aspect of the zygomatic arch**, staying on the **medial aspect**, and pass the introducer within the tissues to emerge in the **buccal vestibule in the maxillary second molar region**.
3. Thread a **26-G, 10 inch** wire in the eye of the introducer and pull the introducer back at the upper border of the arch; the tip is **not taken out over the skin** but manipulated back over the **lateral surface** of the arch and again passed towards the buccal vestibule, so the wire **encircles the zygomatic arch**.
4. Pull the two loose ends in the vestibule **to and fro** so the wire cuts through the tissues and lies on the arch.
5. Ligate both ends to the dental arch bars as desired."""
            },
            {
                "title": "7. Transosseous Wiring and Transfixation",
                "content": """**Transosseous or intraosseous wiring** `[p531]`:

- Used at various sites (Fig. 30.22); **open reduction is needed**. After reduction, **holes are drilled on either side of the fracture line** and **26-G or 28-G stainless steel wire** interconnects them; both ends are grasped on the outer cortex, twisted, cut and finished.
- **Direct internal fixation offering semirigid stability**; if occlusal discrepancy exists, **additional IMF** is usually required during immobilization.
- **Sites**: zygomaticofrontal; zygomaticomaxillary; zygomatic bone (comminuted); palatal processes; frontonasal; mandibular angle at superior or inferior border; edentulous mandible at the site of fracture; condylar fractures (subcondylar or high condylar).
- **Wire osteosynthesis is the oldest, simplest and most popular method of internal fixation.**

**Disadvantages** `[p531]`: **IMF is always needed**; **no three-dimensional stability**; **interfragmentary pressure cannot be controlled**; under functional stress the wire lacks adequate **rigidity, direction control and surface contact**; **delayed healing** compared with bone plates because of **micromovement** at the fracture site.

**Transfixation** `[p531]`: **Kirschner wires or Steinmann pins** may be inserted **zygoma to zygoma; zygoma to maxilla; in mandibular edentulous fractures; in mandibular fractures with extensive loss of bone**."""
            },
            {
                "title": "8. Direct Support: Antral Approach, Antral Pack and Balloon Catheter",
                "content": """**Direct support** is mainly used in **orbital floor fracture or zygomatic complex fracture displacement** `[p531, p535]`.

- **Intraorally**, via the maxillary sinus, to reposition the fragments and support them until union.
- **Extraorally**, the orbital floor is exposed and supported with **bone graft, cartilage graft or an alloplastic material such as silastic sheet**.

**Antral approach** `[p535]`: reflect the mucoperiosteum from the anterolateral wall of the antrum after a **Caldwell-Luc type incision**; make an opening **just above the canine roots** big enough for the **index finger**; irrigate the sinus thoroughly, remove loose fragments, inspect under direct vision, and **reduce fragments digitally**.

**Antral pack** `[p535]`: a long strip of **half inch ribbon gauze soaked in betadine or iodoform and lubricated with Vaseline**. Packing starts **at the back of the floor**, laid in layers **anteroposteriorly**; do **not force the pack tightly at the floor of the orbit**: adjust so the **ocular level is brought to normal**. The last end comes out through the corner of the intraoral incision or through the nose via a **nasal antrostomy**. **The pack is not retained for more than two weeks.** In a zygomatic complex fracture it is **reduced first**, then the pack is inserted.

**Balloon catheter** `[p535-p536]`: devised by **Shea and Anthony in 1952** to support a comminuted orbital floor (Figs 30.24A and B). Now **Foley's catheter no. 16 or 18** is recommended. Preliminary steps as for the antral pack; a **nasal antrostomy** is made and a curved hemostat is passed from the antrum into it to grasp the tip of the Foley catheter and pull it into the antrum; position it, then inject **20 mL of sterile saline** through the rubber stopper and **inflate slowly under direct vision** until satisfactory reduction. Keep the balloon **1 to 2 weeks**, then remove it after deflating through the nose."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **When is no fixation used?** Minimal displacement, green stick fractures, elderly edentulous high-risk patients `[p528]`.
* **Halo frame?** Crewe, 1943; screw pins in the skull cortex `[p529]`.
* **Craniomaxillary versus craniomandibular?** Skull to maxillary arch versus mandibular arch to skull `[p529-p530]`.
* **Adams' suspensory wires?** Internal wire suspension, 1943 `[p532]`.
* **Sites for direct suspension?** Pyriform fossa, zygomatic buttress, zygomatic arch, infraorbital rim, zygomatic process of the frontal bone `[p530]`.
* **Lesney?** Circumzygomatic wiring, 1953 `[p533-p535]`.
* **Oldest simplest internal fixation?** Wire osteosynthesis `[p531]`.
* **Antral pack limit?** Not more than two weeks `[p535]`.
* **Balloon?** Foley no. 16 or 18, 20 mL saline, 1-2 weeks `[p535-p536]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **IMF in maxillary fractures?** *Block must be fixed to the skull* `[p529]`.
* **Head frame benefit?** *Absolute stability; easier in unconscious patients; frontal bone and vault fractures* `[p529]`.
* **Head cap bandage?** *Four to five 3 inch plaster bandages; stockinette 12 x 6 inch* `[p532]`.
* **First bandage position?** *Just above the supraorbital ridge* `[p532]`.
* **Suspension wire passes from?** *Stable point above the fracture, bilaterally* `[p530, p533]`.
* **Crow's foot incision?** *Over the zygomaticofrontal suture* `[p533]`.
* **LeFort III preliminary step?** *Transosseous wiring at the zygomaticofrontal junction* `[p533]`.
* **Zygomatic arch wire length?** *26-G, 10 inch* `[p535]`.
* **Transfixation devices?** *Kirschner wires, Steinmann pins* `[p531]`.
* **Antral pack gauze?** *Half inch ribbon gauze with betadine or iodoform and Vaseline* `[p535]`.
* **Balloon inflation?** *20 mL sterile saline under direct vision* `[p536]`.
* **Antral approach incision?** *Caldwell-Luc type* `[p535]`."""
            },
            {
                "title": "Must-Draw Diagram: External Fixation and Internal Suspension Sites",
                "content": "Draw in exam: a lateral head view with the head cap, side bars and rods to the arch bar (external fixation), and a second view of the skeletal suspension sites (zygomatic process of the frontal bone, infraorbital rim, zygomatic arch, zygomatic buttress, pyriform fossa) with wires to the arch bar. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "External Skeletal Fixation versus Internal (Adams) Suspension",
                "headers": ["Feature", "External fixation (head cap, halo)", "Internal suspension (Adams)"],
                "rows": [
                    ["Anchorage", "Intact skull via plaster head cap, head frame or Halo frame", "Stable skeletal points above the fracture, wires passed subcutaneously"],
                    ["Apparatus", "Cumbersome head cap, bars, rods", "No cumbersome apparatus, minimum armamentarium"],
                    ["Scalp injury", "Problematic", "Can be used in scalp injuries"],
                    ["Interference", "Patient can interfere", "Cannot interfere (mental derangement, cerebral irritation)"],
                    ["Laboratory", "Needs fabrication", "No elaborate laboratory facilities"],
                    ["Source", "OMS Reference [p529-p530]", "OMS Reference [p530, p532]"]
                ]
            },
            {
                "title": "Antral Pack versus Balloon Catheter",
                "headers": ["Feature", "Antral pack", "Balloon catheter"],
                "rows": [
                    ["Material", "Half inch ribbon gauze (betadine or iodoform, Vaseline)", "Foley's catheter no. 16 or 18 (Shea and Anthony balloon, 1952)"],
                    ["Route", "Caldwell-Luc type antral approach; end out via incision or nasal antrostomy", "Antral approach with nasal antrostomy; catheter drawn into the antrum with a hemostat"],
                    ["Application", "Laid in layers from the back of the floor, anteroposteriorly, not tight", "Inflated slowly with 20 mL saline under direct vision"],
                    ["Duration", "Not more than 2 weeks", "1 to 2 weeks, removed after deflation through the nose"],
                    ["Source", "OMS Reference [p535]", "OMS Reference [p535-p536]"]
                ]
            }
        ],
        "must_draw": "Draw the head cap with side bars and rods connected to the arch bar, and the five suspension sites with wires from the skeleton above the fracture to the arch bar.",
        "viva_questions": [
            "When is treatment without fixation reserved? (Answer: Minimal displacement and mobility without occlusal discrepancy, green stick fractures, elderly edentulous high-risk patients with no gross displacement. [p528])",
            "When is intraoral fixation alone adequate? (Answer: Dentoalveolar fractures, unilateral maxillary fracture, dentulous mandibular body fracture with minimal displacement, edentulous mandibular body fractures. [p528-p529])",
            "Describe external skeletal fixation. (Answer: The intact skull anchors a plaster head cap or head frame; connecting bars attached to intraoral arch bars carry elastic traction through cross struts. [p529])",
            "What is the Halo frame? (Answer: A metallic frame devised by Crewe in 1943, secured by multiple screw pins into the external cortex of the skull, with vertical rods, check wires and side bars. [p529])",
            "Define craniomaxillary and craniomandibular fixation. (Answer: Craniomaxillary: rigid suspension of the detached middle third from the skull to the maxillary arch bars; craniomandibular: middle third sandwiched between the intact skull and the rigid mandible via a mandibular splint or transbuccal wires. [p529-p530])",
            "Describe construction of a plaster of Paris head cap. (Answer: Hair trimmed or tied, stockinette over the head, first bandage above the supraorbital ridge, second higher on the forehead and below the occiput, framework ends adjusted and embedded under the third bandage, stockinette turned over, cap sets. [p532])",
            "What is internal (direct) suspension and its sites? (Answer: Wires passed subcutaneously from stable skeletal points above the fracture to arch bars: pyriform fossa, zygomatic buttress, zygomatic arch, infraorbital rim, zygomatic process of the frontal bone. [p530])",
            "List advantages of Adams' suspension. (Answer: No cumbersome apparatus, usable in scalp injuries, patient cannot interfere, simple with minimum armamentarium, no elaborate laboratory. [p532])",
            "What are the limits of direct suspension? (Answer: Permissible when precise articulation is not required (edentulous jaws, mandible not immobilized); mandibulomaxillary fixation is contraindicated with severe nasal obstruction unless a tracheostomy is done. [p532-p533])",
            "Describe wiring at the zygomatic process of the frontal bone. (Answer: Incision along a Crow's foot wrinkle or in the outer third of the eyebrow, drill hole, 6 inch 26-G wire passed down the temporoposterior surface of the zygoma to the second molar vestibule with a bone awl or 18-G needle, tied to the arch bar. [p533])",
            "Describe Lesney's circumzygomatic wiring. (Answer: Introducer through a stab incision at the upper border of the anterior arch, medial side, to the second molar vestibule; 26-G 10 inch wire; tip turned back over the lateral surface to encircle the arch; ends sawed down and ligated to the arch bars. [p533-p535])",
            "What are the sites, merits and demerits of transosseous wiring? (Answer: Zygomaticofrontal, zygomaticomaxillary, comminuted zygoma, palatal processes, frontonasal, mandibular angle, edentulous mandible, condyle; oldest and simplest; but IMF needed, no 3-D stability, pressure not controlled, delayed healing. [p531])",
            "What is transfixation? (Answer: Kirschner wires or Steinmann pins from zygoma to zygoma or maxilla, or in edentulous or bone-loss mandibular fractures. [p531])",
            "Describe the antral pack. (Answer: Caldwell-Luc approach, half inch ribbon gauze with betadine or iodoform and Vaseline, laid from the back of the floor anteroposteriorly without forcing at the orbital floor, end out via incision or nasal antrostomy, kept at most two weeks. [p535])",
            "Describe the balloon catheter technique. (Answer: Shea and Anthony 1952; Foley no. 16 or 18 drawn through a nasal antrostomy with a hemostat, inflated slowly with 20 mL saline under direct vision, kept 1-2 weeks and deflated through the nose. [p535-p536])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 7
    {
        "id": "trauma_ch30_bone_plate_osteosynthesis_miniplates",
        "title": "Bone Plate Osteosynthesis: Compression (AO) Plates, Champy Miniplates, Ideal Osteosynthesis Lines and Complications",
        "badge": "15-Mark Essay Model",
        "category": "Maxillofacial Trauma",
        "reading_time": "12 min read",
        "key_points": [
            "Rigid internal fixation gives three-dimensional stability, removes or shortens IMF and reduces relapse (OMS Reference, p536).",
            "Indications: absolute contraindication to IMF (epileptics, mentally retarded, asthmatics, alcoholics, drug abusers, pregnant women), early return to work, edentulous patients with bone loss, subcondylar and angle fractures needing early mobilization, atrophic mandible (p536).",
            "Contraindications: heavily contaminated fractures with active infection, badly comminuted fractures, mixed dentition children, gross bone pathology (p536).",
            "At least two screws on each side of the fracture; plates and screws of the same metal; titanium handled with titanium tipped instruments (p536).",
            "AO compression plate (DCP and EDCP): interfragmentary gap less than 0.8 mm, primary bone healing, 2.7 mm screw, stainless steel, bulky, needs removal (p537).",
            "Champy miniplate: Michelet 1973, Champy 1975; monocortical self-tapping screws; stability by anatomic reduction without compression; fixed along ideal osteosynthesis lines (p537-p539).",
            "Miniplate 2 cm long, 0.9 mm thick, 6 mm wide; second plate 4.5 mm below the first anteriorly; complication rate 5% to 15% (p539-p540)."
        ],
        "clinical_pearl": "Champy's rule: place the miniplate on the tension side, along the line of tension at the base of the alveolar process, above the inferior alveolar nerve and below the apices behind the mental foramen; add a second parallel plate near the lower border between the mental foramina to neutralise torsion.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Discuss internal fixation of jaw fractures by bone plate osteosynthesis: indications, contraindications, advantages, precautions and the types of plates.",
                     "Describe Champy's miniplate osteosynthesis, ideal osteosynthesis lines and its complications."],
                    ["AO compression plate system (DCP and EDCP).",
                     "Champy's ideal lines of osteosynthesis.",
                     "Miniplate osteosynthesis: principle and technique.",
                     "Advantages of bone plate osteosynthesis.",
                     "Complications of miniplate osteosynthesis."],
                    ["List indications of rigid internal fixation.",
                     "What is the size of a miniplate?",
                     "What is the minimum number of screws on each side of the fracture?",
                     "Who introduced miniplate osteosynthesis?",
                     "What is the complication rate of miniplates?"])
            },
            {
                "title": "2. Bone Plate Osteosynthesis: Rationale, Indications, Contraindications, Advantages",
                "content": """> "Rigid internal fixation of these fragments provides three-dimensional stability and eliminates the risk of relapse and promotes better osteosynthesis." (`OMS Reference` [p536])

Bone plate osteosynthesis **totally eliminates the need for IMF or minimizes its period**; firm fixation is an ideal requirement for uneventful healing `[p536]`.

**Indications** `[p536]`:

1. **Absolute contraindications to IMF**: epileptics, mentally retarded uncooperative patients, asthmatics, alcoholics, drug abusers, pregnant women, etc.
2. Patient wants to **return to work early**.
3. **Edentulous patients with loss of bone segments** needing maintenance of the gap or grafting.
4. **Subcondylar and angle fractures** of the mandible, where early mobilization of the joint is required.
5. **Atrophic mandible** needing additional reinforcement.

**Contraindications** `[p536]`:

1. **Heavily contaminated fractures** with active infection and discharge (some surgeons advocate compression osteosynthesis even then).
2. **Badly comminuted fractures**, where open reduction may compromise vascularity.
3. **Children with mixed dentition**, danger of injuring developing tooth buds.
4. **Gross pathological abnormalities** in the bone.

**Advantages** `[p536]`: simple technique; decreased intraoperative time; intraoral approach usually sufficient (extraoral in some); **direct control of occlusion** in the intraoral technique; **no postoperative IMF or reduced IMF period**; early return of function; reduced hospital stay; better esthetics, function and three-dimensional stability; fewer immediate postoperative complications as the mouth is not locked; better oral hygiene; nutrition does not suffer; psychological advantage; **no weight loss**; **no speech problem**."""
            },
            {
                "title": "3. Precautions",
                "content": """Most complications are linked to **infection because of inadequate fixation** `[p536]`. Neglecting the following compromises results:

1. **Strict aseptic procedure** and precision in technique.
2. **Preoperative antibiotics** and operation at the earliest.
3. **Proper armamentarium**; **titanium plates handled with titanium tipped instruments** (oxidation); **plates and screws of the same metal**.
4. Plates fixed along **ideal osteosynthesis lines** with **a minimum of two screws on each side of the fracture line**.
5. **Drill bit perpendicular to the outer cortex**.
6. Good oral hygiene by the patient.
7. **Tension on the flap or infection can lead to wound dehiscence**: careful soft tissue closure, with mobilization of tissue if required."""
            },
            {
                "title": "4. Types: Compression Plate (AO System) and Noncompression Miniplate",
                "content": """Bone plate osteosynthesis can use (Figs 30.29A to C) `[p536]`: **compression plate with bicortical screw system**, and **noncompression plate with monocortical screw system**.

**Compression plate (AO system)** `[p537]`:

- Susceptibility to infection depends on **mobility of fragments**; bony union is promoted when fragments are **approximated firmly under pressure**; this principle led to the **compression bone plate system (AO system) by European surgeons**.
- **Rigid fixation with intrafragmentary compression; no postoperative IMF needed.** **No intrafragmentary gap or less than 0.8 mm.** **No callus formation**: **primary bone healing** with direct restoration of lamellar bone; osteogenic elements and capillaries traverse the fracture site, giving direct longitudinal healing with less remodeling in **3-4 weeks**.
- **Precision is needed**; check the **occlusal relationship before screw fixation** because a highly precise technique does not allow later correction of occlusal discrepancy, unlike wire or monocortical plate osteosynthesis.
- **AO system** (Figs 30.30 to 30.33): **dynamic compression plate (DCP)** and **eccentric dynamic compression plate (EDCP)**. Plates and screws are **stainless steel**, need later **removal**, and are **very bulky**.
- DCP: screw holes designed on the **spherical gliding principle for a 2.7 mm screw**. EDCP: the **eccentric gliding hole principle**, with **two lateral oblique holes** in addition to the conventional spherical gliding holes. A spherical-head screw in the **two inner holes** gives interfragmentary compression; the **two outer holes** give additional compression at the **alveolar margin**, the two lateral oblique holes taking over the function of the **tension band** in the alveolar margin.

**Miniplate osteosynthesis (noncompression monocortical screw system)** `[p537-p538]`:

- A completely different concept; developed in France by **Michelet in 1973** and made clinically popular by **Champy in 1975 (Strasbourg miniplate osteosynthesis)**. (Champy and Michelet introduced it for facial fracture fixation, `[p531]`.)
- **Aim**: a **functionally oriented fracture adaptation**; fixation with a miniplate system as small as possible; **plate applied at the region of the traction (tension) side of the bone**.
- **Therapeutic principle: fixation by stability**: stability by **perfect anatomic reduction and intrafragmentary approximation without compression**. Champy identified **lines of tension** which, when controlled, stabilise the fracture, with reciprocal compression at the lower border controlled by bone-to-bone contact. Because the forces are tensile, **equivalent to a suspension bridge, small plates can take these loads**; so miniplates give **immediate jaw function**."""
            },
            {
                "title": "5. Mandibular Anatomy and Champy's Ideal Osteosynthesis Lines",
                "content": """**Important anatomical issues for monocortical miniplates** `[p538]`: location of the **dense cortical bone**; location and course of the **mandibular canal**; **displacing forces** acting on the mandible.

**Anatomy and biomechanics** `[p538-p539]`:

- The mandible has a **parabola-shaped body** with outer and inner cortical plates and central spongiosa. The external cortex is strong and thicker in the chin, reinforced laterally by the **external oblique line**; the chin has a stronger cortex inferiorly at the lower border, giving good anchorage for screws.
- In tooth-bearing areas the alveolar process is of variable thickness: **screw fixation is not possible** because of root anatomy and bone structure.
- **Mandibular canal**: from the lingula to the mental foramen on a concave course upwards and forwards. The inferior alveolar nerve runs closer to the outer cortex and lower border (**8-10 mm from the lower border**); distance from nerve to outer cortex **4-6 mm**. The **mental foramen lies higher than the canine apices** (no osteosynthesis there).
- In every mandibular fracture, mastication produces **tension at the upper border and compression at the lower border**, so distraction occurs at the alveolar crest. In the **canine region** there are overlapping tensile and compressive loads and significant **torsional forces**.
- Values: **60 DaN maximum in the molar region and 100 DaN in the incisor region**, allowing for torsional forces `[p539]`.

**Ideal osteosynthesis lines** `[p539]`: correspond to the course of a **line of tension at the base of the alveolar process**; a plate can be fixed here with **monocortical self-tapping screws**.

- **Behind the mental foramen**: plate **immediately below the root apices and above the inferior alveolar nerve**.
- **At the angle**: plate most favorably on the broad surface of the **external oblique line, as high as possible**.
- **Anterior region between the mental foramina**: in addition to the subapical plate, **another plate near the lower border** to neutralise torsional forces; the second plate is **parallel to the first with a 4.5 mm gap**."""
            },
            {
                "title": "6. Material, Miniplate Specifications and Technique Points",
                "content": """**Biophysical properties** `[p539]`: **bio-inert, well tolerated, can be miniaturised, strong enough to withstand bending and tension forces up to 60-100 DaN**. An **alloy of chrome, nickel and molybdenum with a trace of 0.03% carbon** ensures good malleability; screws and plates can also be **stainless steel, titanium**, etc.

**Miniplates** `[p539-p540]`: **2 cm long, 0.9 mm thick, 6 mm wide**. **Screws, plates and instruments should be of the same material**: variation leads to **oxidation-reduction phenomena** with detrimental tissue effects. The screws have a **thread of 10/10**; in cortical bone of average thickness **3.3 mm** the screws are secured with **three turns**, sufficient for monocortical anchorage.

**Points to be observed** `[p540]`:

1. Drilling **precise and monoaxial**, otherwise an unfavorable conical bur hole results.
2. Screws **self-tapping**.
3. Drill of the **same width as the screw core**.
4. Screw thread relatively narrow so there is considerable contact between the turns, which is **1 mm**.
5. Plates fixed **along the ideal osteosynthesis lines**.

**Complications** `[p540]`: few directly related to miniplates; rates of **infection, delayed union, malunion and malocclusion vary from 5% to 15%**. Causes: **incorrect diagnosis, incorrect occlusion, incorrect osteosynthesis**. They include: **infection; dehiscence of wound with exposure of plate; malocclusion; fracture mobility; pain at the site of the plate; metallic feeling for a male patient during shaving**."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Benefit of rigid fixation?** Three-dimensional stability, no relapse, no or short IMF `[p536]`.
* **Screws per fragment?** At least two on each side of the fracture `[p536]`.
* **Titanium handling?** Titanium tipped instruments; same metal for plates and screws `[p536]`.
* **AO gap?** None or less than 0.8 mm; primary healing; no callus `[p537]`.
* **DCP and EDCP screw?** 2.7 mm spherical gliding principle `[p537]`.
* **Strasbourg miniplates?** Michelet 1973, Champy 1975 `[p537]`.
* **Champy's principle?** Fixation by stability without compression, on the tension side `[p537]`.
* **Nerve distance?** 8-10 mm from the lower border; 4-6 mm from the outer cortex `[p538]`.
* **Second plate gap?** 4.5 mm `[p539]`.
* **Forces?** 60 DaN molar, 100 DaN incisor `[p539]`.
* **Miniplate size?** 2 cm x 0.9 mm x 6 mm `[p539]`.
* **Complication rate?** 5% to 15% `[p540]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Two systems?** *Compression plate with bicortical screws; noncompression plate with monocortical screws* `[p536]`.
* **Compression plate disadvantages?** *Stainless steel, bulky, removal needed, occlusion cannot be corrected later* `[p537]`.
* **Healing time with AO?** *Direct longitudinal healing in 3-4 weeks* `[p537]`.
* **EDCP outer holes?** *Additional compression at the alveolar margin (tension band)* `[p537]`.
* **Miniplate aim?** *Functionally oriented fracture adaptation* `[p537]`.
* **Mental foramen?** *Higher than canine apices: no osteosynthesis* `[p538]`.
* **Behind the mental foramen?** *Plate below the apices, above the inferior alveolar nerve* `[p539]`.
* **At the angle?** *On the external oblique line as high as possible* `[p539]`.
* **Alloy?** *Chrome, nickel, molybdenum with 0.03% carbon* `[p539]`.
* **Screw thread?** *10/10, three turns in 3.3 mm cortex* `[p540]`.
* **Drill?** *Same width as the screw core, precise, monoaxial* `[p540]`.
* **Patient complaint?** *Metallic feeling when shaving* `[p540]`."""
            },
            {
                "title": "Must-Draw Diagram: Champy's Ideal Osteosynthesis Lines",
                "content": "Draw in exam: a lateral mandible showing the inferior alveolar canal, mental foramen and tooth roots, the tension line at the base of the alveolar process with the subapical miniplate behind the mental foramen, the plate on the external oblique line at the angle, and the second plate 4.5 mm below in the anterior region. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Compression (AO) Plate versus Champy Miniplate",
                "headers": ["Feature", "Compression plate (AO)", "Miniplate (Champy)"],
                "rows": [
                    ["Concept", "Rigid fixation with intrafragmentary compression", "Fixation by stability without compression; functionally oriented adaptation"],
                    ["Screws", "Bicortical, 2.7 mm", "Monocortical, self-tapping, thread 10/10"],
                    ["Plate", "DCP, EDCP; stainless steel, bulky, removal later", "2 cm x 0.9 mm x 6 mm; small; stainless steel or titanium"],
                    ["Healing", "Primary, no callus, gap less than 0.8 mm", "Immediate jaw function; plate on the tension side"],
                    ["Occlusion", "Must be exact before fixation; no later correction", "Can be adjusted (as with wires)"],
                    ["Origin", "European surgeons (AO)", "Michelet 1973; Champy 1975 (Strasbourg)"],
                    ["Source", "OMS Reference [p537]", "OMS Reference [p537-p540]"]
                ]
            }
        ],
        "must_draw": "Draw the mandible with the mandibular canal, mental foramen, ideal osteosynthesis line and the miniplates (subapical, angle on the oblique line, second plate 4.5 mm below).",
        "viva_questions": [
            "What does rigid internal fixation provide? (Answer: Three-dimensional stability, elimination of relapse risk and better osteosynthesis; it eliminates or minimizes IMF. [p536])",
            "List the indications of bone plate osteosynthesis. (Answer: Absolute contraindications to IMF (epileptics, mentally retarded, asthmatics, alcoholics, drug abusers, pregnant women), early return to work, edentulous bone loss, subcondylar and angle fractures, atrophic mandible. [p536])",
            "List the contraindications. (Answer: Heavily contaminated fractures with infection, badly comminuted fractures, mixed dentition children, gross bone pathology. [p536])",
            "List the advantages. (Answer: Simple, shorter operating time, direct control of occlusion, no or reduced IMF, early function, reduced hospital stay, better esthetics and stability, better hygiene and nutrition, no weight loss or speech problem. [p536])",
            "State the precautions. (Answer: Strict asepsis, preoperative antibiotics, same metal and titanium tipped instruments, ideal osteosynthesis lines with at least two screws per side, perpendicular drill, oral hygiene, careful closure without tension. [p536])",
            "Describe the AO compression system. (Answer: Rigid fixation with interfragmentary compression, gap under 0.8 mm, primary healing without callus in 3-4 weeks, DCP and EDCP of stainless steel with 2.7 mm screws, bulky, removal later. [p537])",
            "Explain the EDCP. (Answer: Eccentric gliding holes plus two lateral oblique holes: inner holes give interfragmentary compression, outer holes give extra compression at the alveolar margin acting as a tension band. [p537])",
            "Who introduced miniplate osteosynthesis and what is its principle? (Answer: Michelet 1973, popularised by Champy 1975; fixation by stability: anatomical reduction and approximation without compression, plate on the tension side. [p537])",
            "What anatomical points matter for miniplates? (Answer: Dense cortical bone, the mandibular canal course, displacing forces. [p538])",
            "What is known about the inferior alveolar nerve and mental foramen? (Answer: Nerve 8-10 mm from the lower border and 4-6 mm from the outer cortex; the mental foramen lies higher than the canine apices, so no osteosynthesis there. [p538])",
            "What are Champy's ideal osteosynthesis lines? (Answer: The line of tension at the base of the alveolar process: below the root apices and above the nerve behind the mental foramen; high on the external oblique line at the angle; two parallel plates 4.5 mm apart between the mental foramina. [p539])",
            "What are the forces on the mandible? (Answer: Tension at the upper border, compression at the lower, torsion in the canine region; 60 DaN maximum in the molar region and 100 DaN in the incisor region. [p538-p539])",
            "Specify the miniplate and screw. (Answer: Plate 2 cm long, 0.9 mm thick, 6 mm wide; thread 10/10 with three turns in 3.3 mm cortex; self-tapping, drill same width as core, same material throughout. [p539-p540])",
            "List the complications of miniplates. (Answer: Rate 5%-15% of infection, delayed union, malunion, malocclusion; wound dehiscence with plate exposure, fracture mobility, pain at the plate, metallic feeling when shaving; causes incorrect diagnosis, occlusion or osteosynthesis. [p540])"
        ]
    }
]
