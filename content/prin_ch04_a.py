# -*- coding: utf-8 -*-
"""
Chapter 4: Armamentarium Used in Oral and Maxillofacial Surgery
(OMS Reference, PDF pages 80-95), part A: handling, soft tissue and bone instruments.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_A = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "prin_ch04_handling_field",
        "Instrument Handling, Transfer Forceps, Field Preparation and Draping",
        "10 min read",
        [
            "Cheatle's (transfer) forceps has no lock and stands in antiseptic changed daily; its container is autoclaved weekly (OMS Reference, p80).",
            "Saline, betadine, peroxide, bleach, iodine and soaps are among solutions that damage instruments (p80).",
            "Rampley's sponge holder: fenestrated oblong tips; scrubs the field and prevents tongue fall (p81).",
            "Towel clips: pincher or forceps type (box joint) and Backhaus type (spring joint) (p81).",
            "Short instruments for superficial and long instruments for deep surgery (p80).",
        ],
        "Never leave an instrument soaking in saline: it damages the metal.",
        (
            ["Describe the handling of surgical instruments and the instruments used to prepare and drape the field."],
            ["Cheatle's forceps.", "Sponge holding forceps.", "Towel clips."],
            ["Which solutions damage instruments?", "Two types of towel clip."],
        ),
        [
            ("Introduction and Handling (Table 4.1)", """(`OMS Reference` [p80], table read from the page image)

A sound knowledge of instruments and their use is essential; quality, handling and storage are also important.

- Know the name and use
- Free hand technique
- Handle carefully
- Watch the sterile field for loose instruments
- Use for the intended purpose
- Wipe soiled instruments between steps with a moist sponge and demineralized sterile distilled water; rinse often
- Use hand signals
- Short instruments: superficial surgery; long instruments: deep surgery
- Pass instruments decisively and firmly"""),
            ("Box 4.1 Solutions that Damage Instruments", """(`OMS Reference` [p80])

- Saline, betadine, peroxide, dish soaps, bleach, iodine, hand soaps
- Laundry detergents, long term soaking in rust or stain remover
- Surgeon's hand scrub solution
- Household lubricants and powder cleaners
- Long soaking in water or saline"""),
            ("Cheatle's Forceps", """(`OMS Reference` [p80])

- Also called **transfer forceps**: angulated, long handle, angulated serrated beaks.
- Picks up and transfers sterile instruments from tray or linen and drapes from drum without direct touch.
- **No locking device**; kept in a container of antiseptic or bactericidal solution (Savlon or glutaraldehyde), changed **every day**.
- Container washed and autoclaved at least **once a week**."""),
            ("Swab Holder (Rampley's Sponge Holder)", """(`OMS Reference` [p81])

Long blades expanded into an oblong tip with a central fenestration and transverse serrations.

**Uses**

- Hold swab to scrub skin or mucosa of the field
- Swab the throat in unconscious or anesthetized patients with profuse secretions
- Press on the tonsillar bed to arrest hemorrhage
- Draw the tongue forward to prevent tongue fall
- Pick up gauze and cotton"""),
            ("Towel Clips", """(`OMS Reference` [p81])

| Type | Examples | Joint |
|---|---|---|
| Pincher (forceps) | Mayo's, Moynihan's tetra, Schaedel | Box joint |
| Backhaus | Backhaus, Doyen's cross section | Spring joint |

Pointed curved tips overlap, penetrate the drapes and lock. Do not pinch the skin.

**Uses:** hold and fix drapes; hold the tongue (anterior dorsum, pulled to the opposite side) for biopsy of the posterior tongue; fix suction tubes, motor, diathermy and fiber optic cables to the drapes."""),
        ],
        [("Forceps type versus Backhaus towel clip", ["Feature", "Forceps type", "Backhaus"],
          [["Joint", "Box", "Spring"], ["Tips", "Pointed, curved, overlapping", "Pointed, curved, overlapping"]])],
        "the instruments from transfer to draping, with the key feature of each.",
        [
            ("Other name of Cheatle's forceps?", "Transfer forceps"),
            ("Does it have a catch?", "No"),
            ("How often is the solution changed?", "Every day"),
            ("How often is the container autoclaved?", "At least weekly"),
            ("Name the sponge holder.", "Rampley's"),
            ("Shape of its tip?", "Oblong with a central fenestration"),
            ("Use in an unconscious patient?", "Swab the throat and hold the tongue forward"),
            ("Joint of Backhaus clip?", "Spring joint"),
            ("Joint of forceps type?", "Box joint"),
            ("Caution with towel clips?", "Do not pinch the skin"),
            ("Is saline safe for soaking?", "No, it damages instruments"),
            ("Which instruments for deep surgery?", "Long ones"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "prin_ch04_scalpel_scissors",
        "Scalpel, Surgical Blades and Dissecting Scissors",
        "9 min read",
        [
            "Bard-Parker handle no. 3 (12 cm) is commonest; no. 7 is 16 cm (OMS Reference, p82).",
            "Blade is loaded and removed with a straight hemostat; pen grip; single patient (p82).",
            "No. 10 large skin incisions; 11 stab; 12 mucogingival posterior; 15 intraoral mucoperiosteal (p82).",
            "Iris scissors 3-4 inches for fine work; Mayo for heavy tissue; Metzenbaum for delicate dissection (p82).",
        ],
        "No. 15 opens a mouth flap, No. 11 stabs an abscess.",
        (
            ["Describe the instruments used for incising and dissecting soft tissues."],
            ["Bard-Parker handle and blades.", "Dissecting scissors."],
            ["Which blade for an abscess?", "Length of No. 3 handle?"],
        ),
        [
            ("Scalpel and Handles", """(`OMS Reference` [p81-p82])

> "The instrument used for making an incision is called a scalpel."

Two parts: **blade** and **handle**.

- **No. 3** handle, 12 cm, the commonest in oral surgery. **No. 7** handle is longer, 16 cm.
- Load and remove the blade with a needle holder or hemostat (the text also says always a straight hemostat) to prevent injury; push into the slot till it clicks.
- **Pen grip.** Blade disposable, one patient; change if blunt during layered incisions."""),
            ("Surgical Blades", """(`OMS Reference` [p82])

| Blade | Use |
|---|---|
| No. 10 | Large skin incisions |
| No. 11 | Sharp pointed; stab incisions, such as abscess drainage |
| No. 12 | Hooked or curved; mucogingival procedures, especially posterior |
| No. 15 | Intraoral surgery; commonest for mucoperiosteal incisions |"""),
            ("Dissecting Scissors", """(`OMS Reference` [p82])

- For soft tissue dissection in deeper layers; straight, curved or angulated; tips sharp or blunt in combinations.
- Most used: **blunt nose** to undermine and side cutting edge to cut.

| Scissors | Description and use |
|---|---|
| Iris | Small, delicate, 3-4 inches, sharp pointed, curved or straight; fine detail |
| Mayo curved heavy | Slightly curved blades, narrow blunt tips; heavy deep tough tissue, raising skin flaps by sharp dissection |
| Metzenbaum curved on flat | Plastic surgery; soft delicate tissue and planes |
| Microscissors | Delicate fine work |"""),
        ],
        [("No. 11 versus No. 15", ["Feature", "No. 11", "No. 15"],
          [["Shape", "Pointed", "Small curved belly"], ["Use", "Stab incision", "Mucoperiosteal incision"]])],
        "blades 10, 11, 12 and 15 side by side with their uses.",
        [
            ("Define scalpel.", "Instrument used for making an incision"),
            ("Commonest handle?", "Bard-Parker No. 3"),
            ("Length of No. 3?", "12 cm"),
            ("Length of No. 7?", "16 cm"),
            ("How is the blade held?", "With a hemostat or needle holder"),
            ("Scalpel grip?", "Pen grip"),
            ("Blade for skin?", "No. 10"),
            ("Blade for stab incision?", "No. 11"),
            ("Blade for mucogingival posterior work?", "No. 12"),
            ("Blade for intraoral flaps?", "No. 15"),
            ("Scissors for heavy tissue?", "Mayo curved"),
            ("Scissors for delicate planes?", "Metzenbaum"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "prin_ch04_retractors",
        "Soft Tissue Retractors",
        "13 min read",
        [
            "Langenbeck: long handle, L shaped blade; the commonest retractor in oral surgery (OMS Reference, p83).",
            "Obwegeser's ramus retractor has a forked V notch for the anterior border of the ramus (p83).",
            "Austin and Minnesota retract cheek and flap together in third molar surgery (p83-p84).",
            "Condyle retractor hooks under the ankylosed mass to protect medial tissues (p84).",
            "Seldin's has a dull edge: retraction only, never to raise the flap (p84).",
            "Malleable retractors are brass or copper strips (p84).",
        ],
        "Good retraction gives vision and access; too much force tears the flap.",
        (
            ["Describe the retractors used in oral and maxillofacial surgery."],
            ["Langenbeck's retractor.", "Weider's tongue retractor.", "Tongue depressor."],
            ["Which retractor for coronoidectomy?", "Material of malleable retractors."],
        ),
        [
            ("Purpose, Langenbeck, Obwegeser, C-shaped", """(`OMS Reference` [p83])

Retractors hold back tissue for atraumatic exposure, vision and access.

| Retractor | Features and uses |
|---|---|
| Langenbeck | Long handle, L blade, several sizes, single or double ended; incision edges, cheek, tongue, flap |
| Obwegeser ramus | Like Langenbeck with forked V notched edge; toe in and toe out types; anterior border of ramus in sagittal split or ramus osteotomy and coronoidectomy |
| C-shaped | Long handle, C blade; mostly abdominal surgery |"""),
            ("Austin, Minnesota, Condyle, Weider", """(`OMS Reference` [p83-p84])

- **Austin:** short right angled L, no handle, narrow end with atraumatic teeth; cheek, tongue, flap; impacted third molar, cheek and flap together.
- **Minnesota:** S shaped, wide, slightly bent tips engaging the flap; third molar surgery; cheek or lip plus flap.
- **Condyle retractor:** narrow, like a tongue depressor, C hook at tip slipped under the ankylosed mass to retract and protect medial soft tissue.
- **Weider's tongue retractor:** broad, heart shaped, serrated on one side; retracts tongue medially and forward; not too posterior (gagging)."""),
            ("Volkmann, Seldin and Others", """(`OMS Reference` [p84])

- **Volkmann's cat paw:** curved prongs; small amounts of soft tissue, skin, tough fascia; excessive force tears the flap.
- **Seldin:** like a periosteal elevator with a dull edge; retracts only, does not raise flaps.
- Others: army and navy, Senn (printed Zen/Senn), Zerny, Shuman."""),
            ("Tongue Depressor", """(`OMS Reference` [p84])

L shaped with a broad flat rounded smooth blade.

**Uses**

- Depress tongue to inspect lingual mandible, tonsils, pharynx
- During intubation and extubation
- Move tongue forward to check obstruction and prevent tongue fall; remove throat pack after GA
- Retract tongue in surgery; retract cheek"""),
            ("Malleable Retractor and Skin Hook", """(`OMS Reference` [p84-p85])

- **Malleable:** brass or copper strips of various sizes, bent to protect soft tissue, nerves, vessels.
- **Skin hook:** thin long with delicate curved point; stretches incision edges during suturing to prevent **dog ear**; retracts small edges."""),
        ],
        [("Austin versus Minnesota", ["Feature", "Austin", "Minnesota"],
          [["Shape", "Short right angled L", "Wide S"], ["Handle", "No separate handle", "Bent tips engage flap"], ["Use", "Third molar", "Third molar"]])],
        "a chart of retractors grouped by the job each one does.",
        [
            ("Commonest retractor in oral surgery?", "Langenbeck"),
            ("Special feature of Obwegeser?", "Forked V shaped notch"),
            ("Procedures for Obwegeser?", "Sagittal split, ramus osteotomy, coronoidectomy"),
            ("C-shaped retractor is used mostly in?", "Abdominal surgery"),
            ("Retractor for third molar with no handle?", "Austin"),
            ("Shape of Minnesota?", "S"),
            ("Retractor used in ankylosis release?", "Condyle retractor"),
            ("Shape of Weider?", "Heart shaped, serrated one side"),
            ("Risk if placed too far back?", "Gagging"),
            ("Retractor like a cat's paw?", "Volkmann"),
            ("Can Seldin raise a flap?", "No, retraction only"),
            ("Use of skin hook?", "Prevent dog ear"),
            ("Metal of malleable retractor?", "Brass or copper"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "prin_ch04_elevators",
        "Instruments for Reflecting the Mucoperiosteum",
        "8 min read",
        [
            "Moon's probe raises attached gingiva before extraction (OMS Reference, p85).",
            "Periosteal elevators: Molt's No. 9, Howarth's, Dial's (p85).",
            "Pointed end releases papillae; broad end raises the flap (p85).",
            "Push stroke is the most efficient; pull (scrape) stroke tends to tear periosteum (p86).",
            "Cleft palate raspatory raises palatal mucoperiosteum (p86).",
        ],
        "Push, do not pull, on periosteum.",
        (
            ["Describe the periosteal elevators and the methods of reflecting a mucoperiosteal flap."],
            ["Moon's probe.", "Molt's No. 9 elevator.", "Cleft palate raspatory."],
            ["Name three strokes.", "Meaning of raspatory."],
        ),
        [
            ("Moon's Probe", """(`OMS Reference` [p85])

Thin flat instrument with a small narrow sharp tip at right angles to the handle. **Use:** elevate attached gingiva around the tooth before extraction."""),
            ("Periosteal Elevators", """(`OMS Reference` [p85])

- Molt's No. 9, Howarth's, Dial's: for reflecting or retracting mucoperiosteum.
- Broad spatulate end with a sharp edge, and a pointed, triangular or rugine end; single or double ended.
- **Pointed end:** release interdental papillae, cleanly separate periosteum.
- **Broad end:** raise the flap from bone, loosen tissue through the sulcus; also a retractor."""),
            ("Methods of Reflection", """(`OMS Reference` [p86])

| Stroke | How |
|---|---|
| Prying | Pointed end pries soft tissue, such as papillae |
| Push | Broad end; the most efficient way to reflect periosteum |
| Pull (scrape) | Tends to tear the periosteum |"""),
            ("Cleft Palate Raspatory", """(`OMS Reference` [p86])

- Raspatory (Latin raspatorium): instrument to smooth edges of divided bone.
- Broad flat handled curved tip elevator for palatal mucoperiosteum in cleft palate repair; also trims palatal bone to avoid lacerating nasal or palatal flap."""),
        ],
        [("Push versus pull stroke", ["Feature", "Push", "Pull"],
          [["Efficiency", "Most efficient", "Less"], ["Tear risk", "Low", "Likely"]])],
        "the steps of raising a flap: probe, pointed end, then broad end with a push stroke.",
        [
            ("Use of Moon's probe?", "Elevate attached gingiva before extraction"),
            ("Name three periosteal elevators.", "Molt's No. 9, Howarth's, Dial's"),
            ("Use of the pointed end?", "Release interdental papillae"),
            ("Use of the broad end?", "Raise and retract the flap"),
            ("Most efficient stroke?", "Push stroke"),
            ("Stroke that tears?", "Pull or scrape stroke"),
            ("Prying motion used for?", "Papillae"),
            ("Raspatory means?", "Instrument to smooth divided bone edges"),
            ("Where is the cleft raspatory used?", "Palatal mucoperiosteum in cleft palate repair"),
            ("Tip of Moon's probe?", "Narrow sharp, at right angles"),
            ("Ends of a periosteal elevator?", "Broad spatulate and pointed"),
            ("Extra use of raspatory?", "Trim palatal bone"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "prin_ch04_hemostats_holding",
        "Hemostatic and Tissue Holding Forceps",
        "13 min read",
        [
            "'Artery forceps' is a misnomer: hemostats catch arteries and veins (OMS Reference, p86).",
            "Small: Halstead mosquito; medium: Spencer Wells; long: Bailey (p86).",
            "Allis has delicate teeth; Babcock is fenestrated and atraumatic; Lane is stout with sharp teeth (p87).",
            "Towel clip type tongue forceps traumatizes at only one point (p87).",
            "Pulling the tongue forward compresses the lingual artery against the lower incisors (p88).",
        ],
        "Choose the forceps by how much trauma the tissue can take.",
        (
            ["Describe the instruments used for achieving hemostasis and for holding soft tissue."],
            ["Hemostatic forceps.", "Allis and Babcock forceps.", "Tongue and gland holding forceps."],
            ["Why is artery forceps a misnomer?", "Which forceps holds a cyst lining?"],
        ),
        [
            ("Hemostatic Forceps", """(`OMS Reference` [p86])

- Spencer Wells, Kelly's, Halstead's. Catch both arteries and veins, so "artery forceps" is a misnomer.
- Long beak, locking handle, **unidirectional transverse serrations** stop slipping; crushes the vessel.
- Small bleeders by crushing; larger cauterized or ligated; catch holds for temporary occlusion; eases ligatures.
- Right angled hemostat isolates and ligates vessels or ducts in depth.
- Sizes: small (mosquito or Halstead), medium (Spencer Wells), long (Bailey); straight or curved."""),
            ("Other Uses of Hemostats", """(`OMS Reference` [p86-p87])

- Hemostasis by catching or temporary occlusion; hold ligature ends
- Tissue forceps for subcutaneous tissue and aponeurosis (not skin or nerves)
- Drain abscess by Hilton's method
- Pick up necrotic or granulation tissue, foreign bodies, tooth, root, bone fragments
- Blunt dissection"""),
            ("Allis, Babcock, Lane", """(`OMS Reference` [p87])

| Forceps | Design | Uses |
|---|---|---|
| Allis | Short, catch, delicate teeth | Peritoneum, aponeurosis, soft muscle, epulis fissuratum; hold margins while raising a flap; traction |
| Babcock | Fenestrated, smooth, no teeth, less traumatic | Peritoneum, fascia, cyst lining, cut skin margins, lymph nodes, glands |
| Lane | Long, stout, sharp teeth | Skin, coarse muscle, bulky tissue |"""),
            ("Tongue Forceps", """(`OMS Reference` [p87-p88])

- **Swab holder type:** triangular fenestration, coarse serrations; may damage the tongue.
- **Towel clip type:** one tip expanded to receive the other; traumatizes one point only, so better.
- **Uses:** tongue surgery; arrest tongue hemorrhage (pull forward to compress lingual artery against lower anteriors); prevent tongue fall."""),
            ("Gland Holding and Alligator Forceps", """(`OMS Reference` [p88])

- **Kocher's variety:** like swab holder with two turned spikes per blade; submandibular and sublingual glands, enlarged nodes, tumors during excision.
- **Swab holder variety:** no serrations on blade.
- **Alligator or crocodile:** angulated, serrated jaws; grasps tissue or foreign bodies at depth."""),
        ],
        [("Allis versus Babcock", ["Feature", "Allis", "Babcock"],
          [["Teeth", "Delicate teeth", "None, fenestrated"], ["Trauma", "Some", "Less"], ["Use", "Margins, aponeurosis", "Cyst lining, nodes"]])],
        "a chart of holding forceps by the tissue each one grips.",
        [
            ("Why is artery forceps wrong?", "It catches veins too"),
            ("Direction of serrations on hemostat?", "Transverse"),
            ("Small hemostat?", "Halstead mosquito"),
            ("Long hemostat?", "Bailey"),
            ("Use of right angled hemostat?", "Isolate and ligate in depth"),
            ("Which tissues must a hemostat not hold?", "Skin and nerves"),
            ("Forceps without teeth and fenestrated?", "Babcock"),
            ("Forceps with sharp teeth for skin?", "Lane"),
            ("Forceps for epulis fissuratum?", "Allis"),
            ("Better tongue forceps?", "Towel clip type"),
            ("Gland holding forceps variety with spikes?", "Kocher's"),
            ("Forceps for deep foreign bodies?", "Alligator forceps"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "prin_ch04_mouth_abscess_curettes",
        "Mouth Openers, Abscess Drainage and Curettes",
        "13 min read",
        [
            "Heister's jaw stretcher: slow gradual force, hold at least 5 minutes to break spasm (OMS Reference, p88).",
            "Mouth gags (Doyen, Fergusson, Ackland) keep the mouth open under GA (p90).",
            "Lister's sinus forceps: serrated only for half an inch at the tip, no lock (p90).",
            "Hilton's method: incise skin and subcutaneous tissue, pierce deep fascia bluntly, open beaks (p90).",
            "Curette comes from French curer, to cleanse; primarily exploratory (p90).",
        ],
        "In Hilton's method the blade never goes through the deep fascia.",
        (
            ["Describe Hilton's method of drainage of an abscess and the instruments used."],
            ["Mouth props and gags.", "Lister's sinus forceps.", "Surgical curettes."],
            ["Uses of Heister's jaw stretcher.", "Origin of the word curette."],
        ),
        [
            ("Mouth Props (Bite Blocks)", """(`OMS Reference` [p88])

- Rubber or metal. A vertical block with concave ends on the occlusal surfaces.
- Three or four blocks of ascending height joined by a chain; choose for the opening needed."""),
            ("Heister's Jaw Stretcher", """(`OMS Reference` [p88, p90])

- Two flat blades between posterior teeth, separated by a key; slow gradual force, maintain **at least 5 minutes** to break spasm.
- **Uses:** force opening in trismus (infection, spasm, hemarthrosis after trauma); active postoperative physiotherapy after TMJ ankylosis or submucous fibrosis surgery.
- Care with these two instruments: avoid tooth luxation (anteriors) and TMJ dislocation."""),
            ("Mouth Gags", """(`OMS Reference` [p90])

Doyen's, Fergusson's, Ackland's: keep mouth open under GA in oral, tonsil and pharyngeal surgery; serrated flat blades rest on occlusal surfaces; catch on handle fixes opening."""),
            ("Lister's Sinus Forceps and Hilton's Method", """(`OMS Reference` [p90])

- Long slender beaks, transversely serrated for half an inch at the tip; **no catch**; tip rounded and bulbous; shank and tip almost equal in length.

**Hilton's method**

1. On the most dependent part, incise skin and subcutaneous tissue
2. Do not cut the deep fascia with the blade; thrust sinus forceps through it
3. Open the beaks to enlarge the opening for drainage and to break pus loculi

**Other uses:** hold gauze to clean a cavity; dissect sinus and fistula tracts. A hemostat serves if Lister's is not available."""),
            ("Surgical Curettes and Scoops", """(`OMS Reference` [p90-p91])

- Lucas curette; single or double ended, straight or angled end.
- **Uses:** remove tooth particles and debris from socket; enucleate cysts, periapical granulomas, intraosseous tumors; small sequestra; infected clot.
- **Volkmann's scoop or Molt's curette:** deeper concavity, may be used as a spoon: collect contents of sinus, chronic abscess or fistula; curette cystic, tumor or osteomyelitic cavities; scoop cancellous bone for graft; introduce graft material or antiseptic powder."""),
        ],
        [("Mouth prop versus gag versus jaw stretcher", ["Instrument", "When"],
          [["Mouth prop", "Any oral procedure"], ["Mouth gag", "Under general anesthesia"], ["Heister's stretcher", "To force open in trismus"]])],
        "the Hilton method step by step.",
        [
            ("How many prop sizes?", "Three or four"),
            ("Time Heister's is held open?", "At least 5 minutes"),
            ("Two uses of Heister's?", "Trismus and jaw physiotherapy"),
            ("Complications of forced opening?", "Tooth luxation, TMJ dislocation"),
            ("Name three mouth gags.", "Doyen, Fergusson, Ackland"),
            ("Does sinus forceps lock?", "No"),
            ("Length of serrations?", "Half an inch at the tip"),
            ("What is not cut by blade in Hilton's method?", "Deep fascia"),
            ("Meaning of curer?", "To cleanse"),
            ("Primary nature of a curette?", "Exploratory"),
            ("Other name of Volkmann's scoop group?", "Molt's curette"),
            ("Graft use of the scoop?", "Scoop cancellous bone"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "prin_ch04_bone_instruments",
        "Bone Holding and Bone Cutting Instruments",
        "14 min read",
        [
            "Rongeur: leaf spring action; side cutting (Blumenthal), end cutting; double spring Jensen Middleton (OMS Reference, p92).",
            "Miller and Colburn bone file is used with a pull stroke only (p93).",
            "Chisel is unibevelled: bevel to bone planes, bevel away cuts (p93).",
            "Osteotome is bibevelled and splits bone (p93).",
            "Mallet: loose wrist swing; KE = 1/2 MV squared; 6 inch for minor oral surgery (p94).",
            "Sequestrum holding forceps has no catch, to avoid crushing (p91).",
        ],
        "Chisel chips, osteotome splits, file pulls.",
        (
            ["Describe the instruments used to hold, cut and remove bone."],
            ["Rongeur forceps.", "Bone file.", "Chisel versus osteotome.", "Surgical mallet."],
            ["Which bone forceps lacks a catch?", "Use of bone gouge in Caldwell Luc."],
        ),
        [
            ("Bone Holding Forceps", """(`OMS Reference` [p91])

| Forceps | Features and uses |
|---|---|
| Crocodile (Fergusson's lion jaw) | Toothed beaks, catch; hold mandibular fragments in reduction, resection, osteotomy, fixation. A forceps type towel clip may substitute |
| Kocher's toothed heavy hemostat | Holds coronoid process in coronoidectomy; stabilizes fragments |
| Sequestrum holding | Like crocodile but **no catch** to avoid crushing; removes sequestrum |"""),
            ("Rongeur Forceps", """(`OMS Reference` [p92-p93])

- Blumenthal, Jensen Middleton. Curved handles with leaf spring (single or double) open automatically for repeated cuts; angled tip, concave sharp beaks; side cutting, both side cutting (large amounts) or end cutting (small amounts).
- Removes large amounts in multiple small bites.
- **Uses:** nibble sharp margins after extraction; peel thinned bone over cysts or tumors; trim ridges in alveoloplasty; remove interradicular septum with beaks in sockets."""),
            ("Bone File and Bone Cutter", """(`OMS Reference` [p93])

- **Miller and Colburn bone file** (printed "Calburn"): long curved and short oval ends, horizontal serrations; used **unidirectionally with a pull stroke**; a push stroke burnishes and crushes; clean to prevent clogging.
- **Bone cutter:** spring action like rongeur, sharp side cutting; trim sharp margins and ridge projections."""),
            ("Chisel and Osteotome", """(`OMS Reference` [p93-p94])

- **Chisel:** unibevelled, heavy round handle, flat tip. Plane bone with bevel facing bone; cut bone with bevel facing away. Removes chips in transalveolar extraction; splits teeth.
- **Ochsenbein chisel:** small delicate; interproximal bone, fractured root tip.
- **Osteotome:** **bibevelled**; splits rather than chips bone. For osteotomies, bony biopsy, removal or recontouring."""),
            ("Gouge, Nasal Rasp, Mallet", """(`OMS Reference` [p94])

- **Bone gouge:** round handle, concave half round tip, long working area: cancellous graft, window in anterior wall of maxillary sinus (**Caldwell Luc**), irregular bone.
- **Nasal rasp:** flat thin blade with a slit engaging the anterior nasal spine; fractures the spine and separates septum in Le Fort I or premaxillary osteotomy.
- **Mallet:** steel, lead or wood; loose free wrist swing for maximum head speed without weight of arm; KE = 1/2 MV squared; spring back from chisel; **6 inch** for minor surgery."""),
        ],
        [("Chisel versus osteotome", ["Feature", "Chisel", "Osteotome"],
          [["Bevel", "One", "Two"], ["Action", "Cuts or chips", "Splits"]])],
        "the working edges of a unibevel chisel and a bibevel osteotome.",
        [
            ("Other name of crocodile forceps?", "Fergusson's lion jaw"),
            ("Forceps for coronoid?", "Kocher's toothed heavy hemostat"),
            ("Why no catch on sequestrum forceps?", "To avoid crushing"),
            ("Spring type of rongeur?", "Leaf spring"),
            ("Side cutting rongeur?", "Blumenthal"),
            ("Bone file stroke?", "Pull"),
            ("Effect of push stroke?", "Burnishes and crushes"),
            ("Bevel of chisel to plane?", "Facing the bone"),
            ("Bevels of an osteotome?", "Two"),
            ("Gouge in Caldwell Luc?", "Makes a window in the anterior sinus wall"),
            ("Instrument for anterior nasal spine?", "Nasal rasp"),
            ("Mallet size for minor surgery?", "6 inch"),
            ("Chisel for interproximal bone?", "Ochsenbein"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "prin_ch04_rotary_saws",
        "Rotary Instruments, Burs and Saws",
        "7 min read",
        [
            "Rotary instruments remove bone faster and section teeth (OMS Reference, p94).",
            "Burs are stainless steel or carbide; fissure No. 557 and 703, round No. 8 usual, with high speed handpiece (p94).",
            "Gigli's saw: twisted wires, two handles, introducer and guide (p94).",
            "Used mainly to cut the mandible in hemimandibulectomy; protect soft tissue (p94-p95).",
        ],
        "A rotary instrument is quick: guard the soft tissue.",
        (
            ["Describe the rotary instruments and saws used in oral surgery."],
            ["Burs used in oral surgery.", "Gigli's saw."],
            ["Name the common burs.", "Components of Gigli saw set."],
        ),
        [
            ("Burs", """(`OMS Reference` [p94])

- Quicker bone removal by drilling at high speed; sectioning of teeth.
- Stainless steel or carbide; shapes fissure, round, tapering fissure; usual **No. 557 and 703 fissure, No. 8 round**, in a high speed handpiece.

**Uses**

- Round sharp margins after extraction or minor surgery
- Bone removal and tooth splitting in disimpaction
- Round ridges in alveoloplasty
- Osteotomy cuts
- Release bony ankylosis
- Bony window to cysts and tumors
- Resection of maxilla or mandible"""),
            ("Gigli's Saw", """(`OMS Reference` [p94-p95])

- Set: saw, two handles, introducer, guide.
- Few wires twisted to a sharp barbed edge, moved to and fro along its long axis; rings at ends take the handle hooks.
- Usually used to cut the mandible (hemimandibulectomy). Protect soft tissues."""),
        ],
        [("Bur versus Gigli saw", ["Feature", "Bur", "Gigli saw"],
          [["Motion", "Rotary", "Reciprocating by hand"], ["Use", "Removal and sectioning", "Cutting mandible"]])],
        "a chart of the common burs, their uses and the Gigli saw set.",
        [
            ("Materials of burs?", "Stainless steel or carbide"),
            ("Common fissure burs?", "No. 557 and 703"),
            ("Common round bur?", "No. 8"),
            ("Handpiece speed?", "High speed"),
            ("Name two uses in impaction.", "Bone removal and tooth splitting"),
            ("Use in ankylosis?", "Release of bony ankylosis"),
            ("Parts of Gigli set?", "Saw, two handles, introducer, guide"),
            ("How is the saw made?", "Twisted wires"),
            ("Motion of Gigli saw?", "To and fro"),
            ("Classical operation?", "Hemimandibulectomy"),
            ("Precaution?", "Protect soft tissue"),
            ("Advantage of rotary instruments?", "Speed"),
        ],
    ),
]
