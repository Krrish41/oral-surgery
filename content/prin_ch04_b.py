# -*- coding: utf-8 -*-
"""
Chapter 4 (OMS Reference, PDF pages 95-108), part B: suturing and miscellaneous
instruments, tracheostomy, trauma and orthognathic instruments, drains, diathermy, cryosurgery.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_B = [
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "prin_ch04_suture_suction",
        "Suturing Instruments, Tissue Forceps, Bandage Scissors and Suction",
        "12 min read",
        [
            "Mayo-Hegar needle holder: cross hatched beaks with one vertical serration; usual length 6 inch or 15 cm (OMS Reference, p95).",
            "Held by ring finger and thumb, index and middle fingers support (p95).",
            "Adson toothed forceps hold tough tissue and are never used on skin (p96).",
            "Frazier suction tip has a hole to control suction; No. 4 or 5 commonly used (p97).",
            "Silicone suction tubing is better than India rubber: transparent and autoclavable (p97).",
        ],
        "The needle holder's short strong beak with cross hatching keeps the needle from turning.",
        (
            ["Describe the instruments used to suture soft tissue and to keep a clean surgical field."],
            ["Needle holder.", "Tissue holding forceps.", "Frazier suction."],
            ["Difference between needle holder and hemostat.", "Which suction tip sizes are used?"],
        ),
        [
            ("Needle Holder", """(`OMS Reference` [p95])

- Straight, short stout tip; **blade shorter and stronger than a hemostat**; cross hatched serrations with a single vertical serration; hatching stops the needle twisting.
- Beak length equals box joint length; handle with catch; **6 inch (15 cm)** usual.
- Held between ring finger and thumb; index and middle support it."""),
            ("Suture Cutting and Tissue Forceps", """(`OMS Reference` [p95-p96])

- **Dean's scissors:** straight or curved, angled or not; long delicate handles, short cutting edge; some have a hook on one blade to engage the suture.
- **Tissue forceps** (Micro Adson, Gillie's, Adson's), plain or toothed; hold tissue in dissection or suturing.

| Type | Use |
|---|---|
| Plain (serrated) | Delicate: peritoneum, fascia, delicate muscle, facial skin; also vessels and nerves |
| Toothed | Tough: aponeurosis, coarse muscle, keratinized tissue; **never to hold the skin** |

The book lists facial skin under the plain forceps and says toothed forceps are never used for skin."""),
            ("Lister Bandage Scissors", """(`OMS Reference` [p96])

One blade shorter, the long one blunt tipped so it slides under a bandage without hurting; cuts gauze, bandages and tape."""),
            ("Suction Apparatus, Tips and Tubing", """(`OMS Reference` [p96-p97])

- **Apparatus:** vacuum pump, electric motor, trolley mounted, one or two bottles.
- **Tips** (Frazier, printed "Nuober"): remove blood, irrigant, debris, cyst fluid, pus, secretions. Frazier has a flange in the handle and a hole to control suction speed; stilette clears clogging; straight or angled; **No. 4 or 5**.
- **Tubing:** India rubber or silicone; silicone is better (transparent, autoclavable)."""),
        ],
        [("Needle holder versus hemostat", ["Feature", "Needle holder", "Hemostat"],
          [["Beak", "Short, stout", "Longer"], ["Serrations", "Cross hatched", "Transverse"], ["Use", "Grip needle", "Grip vessels"]])],
        "a chart of suturing and suction instruments with the key feature of each.",
        [
            ("Name the needle holder.", "Mayo-Hegar"),
            ("Usual length?", "6 inch or 15 cm"),
            ("Serration pattern?", "Cross hatched with one vertical"),
            ("Fingers that grip?", "Thumb and ring finger"),
            ("Suture scissors name?", "Dean's"),
            ("Use of the hook on some blades?", "Engage the suture"),
            ("Toothed forceps never on?", "Skin"),
            ("Plain forceps also hold?", "Vessels and nerves"),
            ("Why is Lister scissors blunt tipped?", "To slide under bandage safely"),
            ("Common suction tip sizes?", "No. 4 or 5"),
            ("Control on Frazier tip?", "A hole regulates suction"),
            ("Better tubing material?", "Silicone"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "prin_ch04_tracheostomy",
        "Tracheostomy Armamentarium",
        "10 min read",
        [
            "Set: tracheostomy tube, sharp hook, blunt hook, tracheal dilator (OMS Reference, p97).",
            "Jackson's tube: outer cannula with flange, inner cannula, obturator (p98).",
            "Metal tube not left more than 48 hours, as printed; Portex disposable tubes can stay indefinitely (p98).",
            "Prolonged cuff inflation causes pressure necrosis of the trachea (p98).",
            "Sharp hook below the cricoid steadies the trachea; blunt hook lifts the thyroid isthmus (p99).",
        ],
        "A blocked inner cannula is removed and cleaned while the outer stays in place.",
        (
            ["Describe the tracheostomy set and its instruments."],
            ["Tracheostomy tube.", "Tracheal dilator."],
            ["Parts of a tracheostomy tube.", "Use of blunt hook."],
        ),
        [
            ("The Set", """(`OMS Reference` [p97])

Tracheostomy tube, sharp hook, blunt hook, tracheal dilator."""),
            ("Tube Types", """(`OMS Reference` [p98])

A curved tube (Jackson's) placed in the tracheostomy stoma to let air or oxygen in.

- Metallic or nonmetallic (Portex, silicone, PVC)
- Reusable or disposable
- Cuffed or uncuffed

- As printed: "A metal tracheostomy tube cannot be left in position for more than 48 hours."
- Portex tubes are disposable and can be kept indefinitely; the cuff stabilizes the tube, especially under GA; long inflation causes **pressure necrosis**.
- Withdraw when there is no further airway obstruction."""),
            ("Parts", """(`OMS Reference` [p98-p99])

| Part | Function |
|---|---|
| Outer cannula with flange (neck plate) | Holds the stoma open; holes for ties or velcro |
| Inner cannula | Fits inside; locks against coughing out; removed for cleaning |
| Obturator | Smooth guide inside the tube for insertion |

The curve avoids damage to the trachea; rings at the base of the inner tube pull it out or steady it."""),
            ("Hooks and Dilator", """(`OMS Reference` [p99])

- **Sharp hook:** inserted just below the cricoid to steady the trachea (which moves up and down in obstruction) during the stab.
- **Blunt hook:** retracts the thyroid isthmus upwards.
- **Tracheal dilator:** dilates the stab incision; blades **open when the handles are brought together**."""),
        ],
        [("Metal versus Portex tube", ["Feature", "Metal", "Portex"],
          [["Use", "Up to 48 h as printed", "Indefinite"], ["Cuff", "None", "Cuffed"], ["Reuse", "Reusable", "Disposable"]])],
        "the tracheostomy set: the two hooks, dilator and three tube parts with their jobs.",
        [
            ("Name the four items of the set.", "Tube, sharp hook, blunt hook, dilator"),
            ("Name of the classic tube?", "Jackson's"),
            ("Three parts?", "Outer cannula, inner cannula, obturator"),
            ("Function of the flange?", "Neck plate for ties"),
            ("Use of obturator?", "Guides insertion"),
            ("Time limit printed for metal tube?", "48 hours"),
            ("Complication of long cuff inflation?", "Pressure necrosis"),
            ("Where is the sharp hook placed?", "Just below the cricoid"),
            ("What does the blunt hook retract?", "Thyroid isthmus"),
            ("How does the dilator open?", "By squeezing the handles together"),
            ("When is the tube removed?", "When obstruction has resolved"),
            ("Benefit of inner cannula?", "Cleaned without removing outer tube"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "prin_ch04_trauma_instruments",
        "Instruments for Maxillofacial Trauma",
        "14 min read",
        [
            "Rowe's forceps: straight blade in nostril, curved blade on palate; disimpacts Le Fort fractures (OMS Reference, p100).",
            "Hayton-William's engages behind the tuberosity and is used with Rowe's (p100).",
            "Walsham's manipulates nasal fragments; Asche's aligns the septum (p100).",
            "26 G wire is usual (p100).",
            "Plates of 2.5 mm for mandible; 1.5 and 2 mm for maxilla (p101).",
        ],
        "Rowe lifts the maxilla, Walsham the nose, Asche the septum.",
        (
            ["Describe the instruments used in the treatment of jaw and nasal fractures."],
            ["Rowe's disimpaction forceps.", "Erich's arch bar.", "Bone awl."],
            ["Which forceps reduces the septum?", "Plate thickness for mandible."],
        ),
        [
            ("Maxillary Disimpaction Forceps", """(`OMS Reference` [p100])

- **Rowe's:** a pair with one straight and one curved padded blade; straight into the nostril, curved into the mouth gripping the palate (V curve accommodates anteriors); operator stands behind and manipulates.
- Uses: disimpact fresh or malunited Le Fort fractures; check mobility after Le Fort osteotomy.
- **Hayton-William's:** two widely divergent curved beaks behind the tuberosity; used with Rowe's."""),
            ("Nasal Forceps", """(`OMS Reference` [p100])

- **Walsham's:** padded and unpadded curved blades; unpadded up the nostril, nasal bone and frontal process of maxilla held between it and padded blade outside.
- **Asche's septal forceps:** long narrow blades on either side of septum; irons out vomer and perpendicular plate of ethmoid; repositions septal cartilage into vomer groove; for nasal bone, one blade inside and one outside."""),
            ("Wire Instruments and Plates", """(`OMS Reference` [p100-p101])

- **Wire holder:** like a needle holder with heavy tip, may lack vertical serrations.
- **Wire cutter** and **26 G** wire: stabilize dentoalveolar fractures; intermaxillary ligation; splint arch bar; transosseous and suspension wiring.
- **Bone plates:** stainless steel or titanium, 2 to 6 or more holes, orbital, L, T shapes; thickness 1.5 to 2.5 mm: **2.5 mm mandible**, 1.5 and 2 mm maxilla."""),
            ("Erich's Arch Bar", """(`OMS Reference` [p101])

Thin malleable stainless steel strip with hooks, adapted to the arch and wired to teeth: stabilizes dentoalveolar fractures and jaw fractures for closed reduction; provides intermaxillary ligation."""),
            ("Nerve Hook, Aneurysm Needle, Bone Awl", """(`OMS Reference` [p101-p102])

| Instrument | Tip | Use |
|---|---|---|
| Nerve hook | Blunt broad curve with eye | Tie the nerve for identification in neurectomy |
| Aneurysmal needle | Blunt with eye | Pass a suture around a large vessel and ligate |
| Bone awl | Sharp triangular with eye; straight or curved | Carry wire for circumferential, peralveolar, circumzygomatic wiring |"""),
        ],
        [("Walsham versus Asche", ["Feature", "Walsham", "Asche"],
          [["Target", "Nasal bone fragments", "Septum"], ["Blades", "Padded and unpadded", "Long, narrow"]])],
        "a chart of trauma instruments by bone and task.",
        [
            ("Forceps to disimpact maxilla?", "Rowe's"),
            ("Where does the straight blade go?", "Into the nostril"),
            ("Forceps behind the tuberosity?", "Hayton-William's"),
            ("Nasal bone forceps?", "Walsham's"),
            ("Septal forceps?", "Asche's"),
            ("Wire gauge?", "26 G"),
            ("Plate thickness for mandible?", "2.5 mm"),
            ("Plate metals?", "Stainless steel or titanium"),
            ("Use of Erich's arch bar?", "Stabilize fractures and allow intermaxillary ligation"),
            ("Instrument in neurectomy?", "Nerve hook"),
            ("Instrument for circumzygomatic wiring?", "Bone awl"),
            ("Use of aneurysm needle?", "Ligate a large vessel"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "prin_ch04_orthognathic_instruments",
        "Instruments for Orthognathic Surgery",
        "7 min read",
        [
            "Trauma instruments also serve orthognathic surgery, since osteotomies are fixed like fractures (OMS Reference, p102).",
            "Sigmoid retractor sits in the sigmoid notch to depress the ramus in extraoral subsigmoid osteotomy (p102).",
            "Channel retractor: sagittal split; nasal septum separator: Le Fort osteotomy (p103).",
            "Smith's bone spreader has three blades (p103).",
        ],
        "Name the instrument by the osteotomy.",
        (
            ["Name the special instruments used in orthognathic surgery and their uses."],
            ["Ramus stripper.", "Smith's bone spreader."],
            ["Retractor for genioplasty.", "Instrument for Le Fort I down fracture."],
        ),
        [
            ("Retractors", """(`OMS Reference` [p102-p103])

| Instrument | Use |
|---|---|
| Sigmoid or J-hook retractor | In the sigmoid notch to depress and steady the ramus in extraoral subsigmoid osteotomy |
| Ramus stripper or retractor | Strips temporalis from the anterior border in intraoral ramus osteotomy and coronoidectomy |
| Chin retractor | C blade engages lower border of symphysis in genioplasty |
| Mandibular channel retractors | Double ended; sagittal split |
| Nasal septum separator or spine retractor | Separates septum, spine and lateral nasal wall base in Le Fort osteotomy |"""),
            ("Bone Spreader", """(`OMS Reference` [p103])

**Smith's bone spreader:** three blades separated by spring action when handles are compressed; separates fragments after osteotomy, as in down fracture of maxilla after Le Fort I or sagittal split."""),
            ("Why Trauma Instruments Apply", """(`OMS Reference` [p102])

Osteotomies are intentional sectioning of jaw bones and are fixed like fractures, so trauma care instruments are also useful."""),
        ],
        [("Retractor by operation", ["Operation", "Instrument"],
          [["Sagittal split", "Channel retractor"], ["Genioplasty", "Chin retractor"], ["Le Fort I", "Nasal septum separator, bone spreader"]])],
        "a chart matching each osteotomy to its instrument.",
        [
            ("Retractor in sigmoid notch?", "Sigmoid or J hook"),
            ("For which approach?", "Extraoral subsigmoid osteotomy"),
            ("Instrument that strips temporalis?", "Ramus stripper"),
            ("Retractor in genioplasty?", "Chin retractor"),
            ("Shape of its blade?", "C"),
            ("Retractor in sagittal split?", "Mandibular channel retractor"),
            ("Instrument for septum in Le Fort?", "Nasal septum separator"),
            ("Name the bone spreader.", "Smith's"),
            ("How many blades?", "Three"),
            ("Use of spreader?", "Separate fragments after osteotomy"),
            ("Why are trauma instruments used?", "Osteotomies are fixed like fractures"),
            ("Ramus stripper also used in?", "Coronoidectomy"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 13
    _topic(
        "prin_ch04_drains",
        "Surgical Drains, Nasogastric Tube and Catheters",
        "14 min read",
        [
            "Drainage: removal of unwanted harmful contents such as pus or blood by mechanical means (OMS Reference, p103).",
            "Penrose drain cannot drain against gravity and output cannot be measured (p104).",
            "Corrugated and infant feeding tube drains stay 3-5 days (p104).",
            "Foley catheter balloon takes 5 mL distilled water; size 16 male, 14 female (p104-p105).",
            "Ryle's tube 105-110 cm with marks at 40, 50, 60, 70 cm (p105).",
            "Hemovac is a closed negative pressure drain, bag 800 mL (p105).",
        ],
        "Confirm a Ryle's tube by air and stethoscope before any feed.",
        (
            ["What is surgical drainage? Describe the indications and types of drains used in oral and maxillofacial surgery."],
            ["Corrugated rubber drain.", "Ryle's tube.", "Foley's catheter.", "Hemovac drain."],
            ["Define drainage.", "Markings of Ryle's tube."],
        ),
        [
            ("Definition, Need, Indications", """(`OMS Reference` [p103-p104])

> **Surgical drainage:** "Surgical drainage is the provision of removal of unwanted harmful contents—pus, blood or other fluids of body organs, cavities or tissues by mechanical means."

**Need:** obliterate dead space; remove foreign or harmful material; evacuate fluid, blood or urine.

**Indications**

- Abscess cavities with thick shaggy walls that must collapse and heal from the depth
- Defects where blood or inflammatory fluid will collect
- Urinary retention
- Gastric lavage in poisoning or swallowed blood under GA
- Osteomyelitic lesions

**Functions:** let pus, fluid and blood escape; allow local antibiotics or antimicrobials.

**Types:** Penrose (simple rubber catheter), corrugated rubber drain, infant feeding tube, Foley's catheter, Ryle's tube."""),
            ("Penrose, Feeding Tube, Corrugated", """(`OMS Reference` [p104])

- **Penrose:** simple rubber tube open both ends; abscess, hematoma; sutured; no drainage against gravity, output not measurable.
- **Infant feeding tube:** nontoxic radiopaque PVC, blunt tip with multiple openings, stopper at the other end; brought out through the incision or preferably a separate one; negative pressure with a 20 cc syringe, emptied regularly; sutured; removed in 3-5 days; can instil antibiotics.
- **Corrugated:** rubber sheet with corrugations and holes to prevent blockage; after abscess drainage; sutured, 3-5 days."""),
            ("Foley's Catheter", """(`OMS Reference` [p104-p105])

- Self retaining by a balloon; wide tube drains urine, narrow one inflates with **5 mL distilled water**; aspirate before removal; position confirmed by urine flow. Male **16**, female **14**.

**Oral and maxillofacial indications**

- Long cases under GA; unconscious patient; postoperative retention
- Nonambulatory patient with multiple fractures
- Retention stent in comminuted zygomatic complex fracture: balloon in maxillary sinus, **5-7 days**"""),
            ("Nasogastric (Ryle's) Tube", """(`OMS Reference` [p105])

- Long PVC tube, blunt end with side holes; **105-110 cm**; sizes 10, 12, 14, 16.

| Mark | Position |
|---|---|
| 40 cm | Gastroesophageal junction |
| 50 cm | Body of stomach |
| 60 cm | Pyloric region |
| 70 cm | First part of duodenum |

Passed through the nostril; confirm by pushing air and listening with a stethoscope before feeding; fixed to nose with plaster.

**Uses:** feeding; postoperative lavage of swallowed blood and fluid; aspiration and lavage in poisoning."""),
            ("Closed Wound Suction (Hemovac, Romovac, Readyvac)", """(`OMS Reference` [p105-p106])

- Negative pressure self suction: **800 mL** bag, tubing, clamp, perforated catheter.
- Placed where postoperative blood or inflammatory fluid is expected; patient may go home with it.
- Empty: remove stopper, container expands, pour into measuring cup, turn 2-3 times, compress flat, replace stopper.
- Newer device; faster granulation; large surgical, trauma and nonhealing wounds."""),
        ],
        [("Open versus closed drain", ["Feature", "Penrose or corrugated", "Hemovac"],
          [["Suction", "None", "Negative pressure"], ["Output measured", "No", "Yes"], ["Gravity", "Dependent", "Independent"]])],
        "a chart of drain types, including the Ryle's tube marks.",
        [
            ("Define surgical drainage.", "Removal of unwanted harmful contents by mechanical means"),
            ("Drain that cannot work against gravity?", "Penrose"),
            ("Material of infant feeding tube?", "Radiopaque PVC"),
            ("Days a corrugated drain stays?", "3-5"),
            ("Why holes in corrugated drain?", "Prevent blockage"),
            ("Foley balloon volume?", "5 mL distilled water"),
            ("Common male size?", "16"),
            ("Foley in zygoma fracture?", "Balloon support in maxillary sinus for 5-7 days"),
            ("Ryle's tube length?", "105-110 cm"),
            ("Mark at the stomach body?", "50 cm"),
            ("How is its position confirmed?", "Air push with stethoscope"),
            ("Hemovac bag capacity?", "800 mL"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 14
    _topic(
        "prin_ch04_diathermy_cryo",
        "Surgical Diathermy and Cryosurgery",
        "14 min read",
        [
            "Monopolar: generator above 20,000 Hz, regulator, foot control, indifferent and active electrodes (OMS Reference, p106).",
            "Small active tip gives high current density and heat (p107).",
            "Coagulation for capillaries and arterioles; large arteries and thin veins must be ligated (p107).",
            "Bipolar: forceps tips are the electrodes; coagulation only; less risk to pacemakers (p107).",
            "Cryosurgery: liquid nitrogen -196 degrees C; CO2 or nitrous oxide -20 to -90 degrees C (p108).",
        ],
        "Cautery is never used to make a skin incision.",
        (
            ["Describe the principles, types and precautions of surgical diathermy."],
            ["Monopolar versus bipolar diathermy.", "Cryosurgery."],
            ["What is fulguration?", "Temperature of liquid nitrogen."],
        ),
        [
            ("Monopolar Diathermy", """(`OMS Reference` [p106])

Two types of cautery: monopolar and bipolar. Monopolar consists of a high frequency AC generator (**over 20,000 Hz**), regulator, foot control, indifferent electrode, active electrode.

- **Indifferent electrode:** flat steel plate against back, thigh or buttock; shave or use conductive jelly; wrap in wet cloth.
- **Active electrode:** touches the hemostat holding the bleeder; current flows on pressing the foot control."""),
            ("Principles and Functions", """(`OMS Reference` [p107])

The large plate acts as earth; the fine active tip concentrates current and heats.

| Function | Use |
|---|---|
| Coagulation | Capillaries, arterioles, incision oozing: clamp with hemostat then cauterize. Thin walled veins and large arteries must be ligated and divided |
| Cutting | Higher current and cutting tip; diffusely capillary tissue; **never for skin incisions** |
| Fulguration | Burns margins; small growths such as papilloma, leukoplakia, to prevent recurrence |"""),
            ("Precautions", """(`OMS Reference` [p107])

- Intimate contact with indifferent electrode, no point contact
- Not near a bony ridge
- High sparking risk with ether or cyclopropane
- Operator wears rubber footwear
- Tip not to touch retractors or metal instruments
- Not near isolated vascular pedicles or nerves"""),
            ("Bipolar Diathermy", """(`OMS Reference` [p107])

AC generator with foot switch; **no indifferent electrode**; low power; forceps tips are both electrodes, giving a localized current. **Coagulation only.** Less risk of burns, less interference with ECG and pacemakers, less spark ignition of gases."""),
            ("Cryosurgery", """(`OMS Reference` [p107-p108])

> "It is the technique of using extreme rapid cooling to freeze and thereby destroy tissues."

As printed: rapid cooling "produces less localized destructive effect than slow freezing which causes generalized tissue necrosis" (the comparison is muddled; learn the effects below).

**Effects of rapid freezing:** less intracellular water, cell shrinkage, higher solute concentration, membrane damage, intracellular and extracellular ice crystals.

**Apparatus:** pressurized gas bottles (liquid nitrogen **-196 degrees C**; liquid CO2 or nitrous oxide **-20 to -90 degrees C**), pressure and temperature gauge, probe.

- Freeze, thaw, refreeze; alternation destroys tissue; time and temperature by tumor depth and extent.
- Applied to malignancies, vascular tumors and aggressive tumors such as ameloblastoma."""),
        ],
        [("Monopolar versus bipolar", ["Feature", "Monopolar", "Bipolar"],
          [["Indifferent electrode", "Yes", "No"], ["Cuts", "Yes", "No"], ["Pacemaker interference", "More", "Less"]])],
        "the monopolar circuit through the patient and the bipolar current between forceps tips.",
        [
            ("Frequency of the generator?", "Over 20,000 Hz"),
            ("Role of indifferent electrode?", "Acts as earth"),
            ("Why heating at the tip?", "High current density"),
            ("Three functions?", "Coagulation, cutting, fulguration"),
            ("Vessels that must be ligated?", "Large arteries and thin walled veins"),
            ("Is cautery used on skin incisions?", "No"),
            ("Gas risk?", "Sparking with ether or cyclopropane"),
            ("Bipolar can cut?", "No"),
            ("Safer with pacemaker?", "Bipolar"),
            ("Temperature of liquid nitrogen?", "-196 degrees C"),
            ("Temperature with CO2 or N2O?", "-20 to -90 degrees C"),
            ("Why thaw and refreeze?", "Alternate cycles destroy tissue"),
            ("Tumor treated with cryotherapy here?", "Ameloblastoma, vascular tumors, malignancy"),
        ],
    ),
]
