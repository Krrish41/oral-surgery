# -*- coding: utf-8 -*-
"""Chapter 5 (OMS Reference, PDF pages 115-120), part B: needles, suturing and wound closure."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_B = [
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "prin_ch05_needles",
        "Suture Needles",
        "10 min read",
        [
            "Eyed needles drag a double strand (traumatic); swaged needles are atraumatic (OMS Reference, p115).",
            "Three parts: eye or swaged end, body, point (p115).",
            "Half circle needles are the commonest in oral surgery (p116).",
            "Cutting needles for keratinized tissue; round needles for soft nonkeratinized tissue (p116).",
            "Grasp at one third from the eye and two thirds from the point (p116).",
        ],
        "Cutting for tough keratinized tissue, round for muscle and fascia.",
        (
            ["Describe the suture needles."],
            ["Atraumatic needle.", "Cutting versus round needle."],
            ["Parts of a needle.", "Commonest curvature."],
        ),
        [
            ("Types and Parts", """(`OMS Reference` [p115])

- Two types: **eyed** and **eyeless**; also classified by curvature, radius and shape.
- Parts: needle eye or swaged end (press fit), body, point.
- Closed eye (round, oblong, square) like a household needle: threading pulls a **double strand**, so **traumatic**.
- Swaged: suture fixed into a hole drilled in the needle end: **atraumatic**."""),
            ("Advantages of Eyeless Needles", """(`OMS Reference` [p115])

- Less trauma, single strand, smaller hole
- New sharp sterile needle for each patient
- No accidental unthreading or loss
- Faster and more efficient
- High quality steel; Tru-tempering gives uniform strength
- A code number gives type, size, length and needle details
- Saves nursing time (no ordering, cleaning, sterilizing, threading)"""),
            ("Body", """(`OMS Reference` [p116])

- Body or shaft is the needle grasping area; cross section round, oval, side flattened, rectangular, triangular or trapezoidal.
- Shape: straight, half curved, curved (1/4, 1/2, 3/8, 5/8 circle), compound.
- **Half circle** is commonest in oral surgery."""),
            ("Point", """(`OMS Reference` [p116])

- Extreme tip to the maximum cross section: cutting, round or blunt.
- **Cutting:** at least two opposite cutting edges; conventional, reverse or side cutting; triangular section; keratinized tissue such as skin, palatal, buccal and alveolar mucosa.
- **Round (tapered):** soft nonkeratinized tissue: muscle, fascia, neural sheath."""),
        ],
        [("Cutting versus round needle", ["Feature", "Cutting", "Round"],
          [["Section", "Triangular", "Round"], ["Tissue", "Skin, keratinized mucosa", "Muscle, fascia"]])],
        "a half circle needle with its swaged end, body, point and grasping site.",
        [
            ("Name the two needle types.", "Eyed and eyeless"),
            ("Why is an eyed needle traumatic?", "Double strand makes a bigger hole"),
            ("What is a swaged needle?", "Suture attached into the end of the needle"),
            ("Three parts?", "Eye or swage, body, point"),
            ("Commonest curvature?", "Half circle"),
            ("Where is it grasped?", "One third from the eye"),
            ("Cutting needle cross section?", "Triangular"),
            ("Minimum cutting edges?", "Two"),
            ("Tissue for round needle?", "Muscle, fascia, neural sheath"),
            ("Tissue for cutting needle?", "Skin and keratinized mucosa"),
            ("Variants of cutting edge?", "Conventional, reverse, side cutting"),
            ("Advantage of code number?", "Identifies suture and needle"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "prin_ch05_principles_knots",
        "Principles of Suturing and Surgical Knots",
        "12 min read",
        [
            "Needle enters perpendicular and follows its curve; equal depth and distance on both sides (OMS Reference, p116).",
            "Pass movable to fixed, thinner to thicker, deeper to superficial (p116-p117).",
            "Never close under tension; knot never on the incision line (p117).",
            "Skin sutures out in 5 days, intraoral in 7, under tension 10 (p117).",
            "Square, surgeon's and granny (slip) knots (p117).",
        ],
        "Tie to approximate, not to blanch.",
        (
            ["State the principles of suturing. Describe the surgical knots."],
            ["Surgeon's knot.", "Granny's knot."],
            ["Why should sutures be deeper than their distance from the incision?", "Where must the knot not lie?"],
        ),
        [
            ("Principles", """(`OMS Reference` [p116-p117])

- Grasp needle about 1/3 from the eye, 2/3 from the point
- Enter perpendicular to the surface; follow the curve
- Equal depth and distance on both sides
- From **movable to fixed** tissue
- From **thinner to thicker** tissue
- From **deeper to superficial** tissue
- Never under tension; undermine first
- Tie to approximate, not to blanch
- Knot never on the incision line
- Depth greater than the distance from the incision, to **evert** the margins
- Skin out in 5 days, intraoral 7 days; with tension may stay 10 days"""),
            ("Knot Security", """(`OMS Reference` [p117])

Essential to prevent untying; assessed by the force needed to slip or break a knotted loop. Choice depends on how the thread is manufactured. Tied with needle holder or by hand."""),
            ("Square, Surgeon's and Granny Knots", """(`OMS Reference` [p117])

| Knot | How tied |
|---|---|
| Secure square (reef) | First throw precisely placed using a double loop (as printed), second with horizontal tension, two more desirable: **four throws**, ends cut long |
| Surgeon's | **Two** throws round the holder first, **one** throw in the opposite direction second; prevents untimely untying with synthetics |
| Granny (slip) | Silk, chromic or plain gut: one tie, a second in the **same** direction, a third opposite to square and hold |"""),
        ],
        [("Surgeon's versus granny knot", ["Feature", "Surgeon's", "Granny"],
          [["First throws", "Double", "Single, repeated same way"], ["Material", "Synthetics", "Silk, gut"]])],
        "the throws of a surgeon's knot and a granny knot shown in order.",
        [
            ("Angle of needle entry?", "Perpendicular"),
            ("Direction: movable or fixed first?", "Movable to fixed"),
            ("Thin or thick first?", "Thinner to thicker"),
            ("Deep or superficial first?", "Deeper to superficial"),
            ("How avoid tension?", "Undermine"),
            ("Why depth more than bite distance?", "To evert the margins"),
            ("Where must the knot not lie?", "On the incision line"),
            ("Skin suture removal per the principles?", "5 days"),
            ("Throws of square knot?", "Four"),
            ("Surgeon's first throw?", "Two loops"),
            ("Granny knot for?", "Silk and gut"),
            ("Ends of square knot?", "Cut long"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "prin_ch05_techniques",
        "Suturing Techniques",
        "14 min read",
        [
            "Interrupted suture: commonest; bites 3 mm from the edges; independent knots (OMS Reference, p118).",
            "Continuous over and over: rapid, even tension, more watertight (p118).",
            "Continuous locking prevents excessive tightening (p118).",
            "Mattress: resists muscle pull and everts margins; horizontal for extraction sockets, vertical for deep wounds (p118-p119).",
            "Figure of 8: sockets and papilla; subcuticular: cosmetic (p119).",
        ],
        "Interrupted sutures let you open just part of a wound.",
        (
            ["Describe the various suturing techniques with their indications."],
            ["Interrupted suture.", "Horizontal and vertical mattress sutures.", "Figure of 8 suture."],
            ["Advantages of interrupted suture.", "Use of subcuticular suture."],
        ),
        [
            ("Interrupted (Sling) Suture", """(`OMS Reference` [p118])

Passed through both edges at equal depth and distance, **3 mm** from the edges, then knotted. The commonest suture.

**Advantages**

- Strong, usable in stressed areas
- Placed as individually needed
- Independent: one loosening does not loosen others
- Controlled eversion
- With infection or hematoma, remove only a few"""),
            ("Continuous Sutures", """(`OMS Reference` [p118])

- **Over and over:** one interrupted stitch, then continuous bites, perpendicular below and oblique above; end tied over the loose end. Rapid, uniform tension, more watertight.
- **Locking:** the suture is withdrawn through its own loop, lying perpendicular to the incision; prevents excessive tightening."""),
            ("Mattress Sutures", """(`OMS Reference` [p118-p119])

Horizontal or vertical; where tension free closure is impossible; resist muscle pull, evert edges, adapt flaps to bone grafts, tissue grafts, implants, membranes.

- **Horizontal:** edge to edge and back horizontally; equal distance from the incision and equal depth, points on the same side separated; penetration at least **8 mm** from the flap edges (as printed); broad contact, as for extraction sockets.
- **Vertical:** same, but the return bite is **more superficial**; for deep wounds."""),
            ("Figure of 8 and Subcuticular", """(`OMS Reference` [p119])

- **Figure of 8:** extraction socket closure and adaptation of gingival papilla.
- **Subcuticular:** continuous short lateral stitches beneath the epithelium through the tough connective tissue layer; ends exit at each end of the incision and are knotted; cosmetic scar."""),
        ],
        [("Horizontal versus vertical mattress", ["Feature", "Horizontal", "Vertical"],
          [["Return bite", "Same depth, moved along", "More superficial"], ["Use", "Sockets", "Deep wounds"]])],
        "surface views of interrupted, continuous, mattress and figure of 8 sutures.",
        [
            ("Commonest suture?", "Interrupted"),
            ("Distance from wound edge?", "3 mm"),
            ("Why is interrupted safer?", "Each is independent"),
            ("Fastest closure?", "Continuous"),
            ("More watertight?", "Continuous over and over"),
            ("What does locking prevent?", "Excessive tightening"),
            ("Suture for muscle pull?", "Mattress"),
            ("Mattress for sockets?", "Horizontal"),
            ("Mattress for deep wounds?", "Vertical"),
            ("Figure of 8 uses?", "Socket and papilla"),
            ("Cosmetic suture?", "Subcuticular"),
            ("Effect of mattress on margins?", "Eversion"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "prin_ch05_removal_closure",
        "Suture Removal and Mechanical Wound Closure",
        "11 min read",
        [
            "Lift the suture, cut one loop close to the surface, pull out (OMS Reference, p119).",
            "Skin sutures 7-10 days; mucosal 5-7 days (p119).",
            "Staples are contraindicated unless 5 mm from bone and vessels (p120).",
            "Dermabond is 2-octyl cyanoacrylate, 3-4 times stronger than N-butyl (p120).",
        ],
        "Cut close to the surface so contaminated thread is not dragged through the wound.",
        (
            ["Describe suture removal and alternatives to suturing."],
            ["Tissue adhesives.", "Surgical staples.", "Ligating clips."],
            ["When are intraoral sutures removed?", "Materials of ligating clips."],
        ),
        [
            ("Suture Removal", """(`OMS Reference` [p119])

1. Grasp the suture and lift above the epithelium
2. Pass scissors through one loop and cut close to the surface
3. Pull the suture out

Skin: **7-10 days** by area; mucosa: **5-7 days**. The principles list [p117] says skin 5 days, intraoral 7, tension 10; both are quoted."""),
            ("Ligating Clips and Staples", """(`OMS Reference` [p119-p120])

- **Clips:** resorbable or not; stainless steel, tantalum, titanium or polydioxanone; ligate tubular structures.
- **Staples:** skin and abdominal layers; stainless steel; spaced evenly; minimal reaction; not where 5 mm from bone and vessels cannot be kept."""),
            ("Tissue Adhesives and Dermabond", """(`OMS Reference` [p120])

- After subcutaneous closure the skin can be closed with **N-butyl cyanoacrylate**, which polymerizes on contact.
- **Dermabond:** 2-octyl cyanoacrylate with plasticizer; nontoxic, flexible, transparent; **3-4 times stronger** than N-butyl.
- Apply on dry skin in at least **three** thin layers; sets within **3 minutes**; no length limit, wounds need not be linear; waterproof clear dressing; excellent cosmetics."""),
        ],
        [("N-butyl versus 2-octyl cyanoacrylate", ["Feature", "N-butyl", "Dermabond"],
          [["Set", "Hard", "Flexible"], ["Strength", "Less", "3-4 times more"]])],
        "the three steps of suture removal and the closure alternatives.",
        [
            ("Where is the suture cut?", "Close to the surface"),
            ("Mucosal removal time?", "5-7 days"),
            ("Skin removal time on p119?", "7-10 days"),
            ("Materials of clips?", "Steel, tantalum, titanium, polydioxanone"),
            ("Use of clips?", "Ligate tubular structures"),
            ("Staple material?", "Stainless steel"),
            ("Clearance needed for staples?", "5 mm"),
            ("Adhesive chemical?", "Cyanoacrylate"),
            ("Dermabond type?", "2-octyl cyanoacrylate"),
            ("Layers applied?", "At least three"),
            ("Setting time?", "Within 3 minutes"),
            ("Strength versus N-butyl?", "3-4 times"),
        ],
    ),
]
