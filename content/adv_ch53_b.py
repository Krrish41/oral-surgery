# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 18, Recent Advances
Chapter 53: Recent Advances in Oral and Maxillofacial Surgery
(OMS Reference, PDF pages 1089-1109), part B

7. TMJ: arthroscopy, one point arthroscopy and buccal pad of fat
8. Trauma: IMF screws, rapid IMF, resorbable plates, SonicWeld
9. Trauma: self-drilling screws, locking, 3D, condylar plates, porous polyethylene
10. Topical hemostatic agents
11. Atraumatic extraction
12. Tissue dissection devices and plasma sterilization
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.adv_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "adv_ch53_tmj",
        "Advances in TMJ Surgery: Arthroscopy, One Point Arthroscopy and Buccal Pad of Fat",
        "8 min read",
        [
            "TMJ arthroscopy and arthrocentesis are minimally invasive with low complication rates (OMS Reference, p1097).",
            "Standard arthroscopy uses two portals: arthroscope and blunt probe for lysis and lavage (p1097).",
            "One point system: disposable 1.2 mm fiberoptic scope, no larger than an 18 gauge needle (p1097).",
            "Buccal pad of fat fills the dead space after gap arthroplasty, through the same preauricular approach (p1097).",
            "Reported follow up of 60 cases for 1 to 7 years showed no reankylosis (p1097).",
        ],
        "Clot in the gap turns to bone: fill the gap with fat and there is no clot to ossify.",
        (
            ["Describe the recent advances in the management of temporomandibular joint disorders."],
            ["One point arthroscopy.", "Buccal pad of fat in TMJ ankylosis."],
            ["Diameter of the one point scope?", "Why does fat prevent reankylosis?", "What are the two portals for?"],
        ),
        [
            ("Arthroscopy", """(`OMS Reference` [p1097])

- Better optics improved diagnosis and treatment of TMJ disease.
- A small tube-like camera projects the joint onto a monitor without large incisions.
- Arthroscopy and arthrocentesis are popular because minimally invasive with few complications.
- **Lasers** through the arthroscope cut and ablate without iatrogenic tissue damage.
- **Standard technique:** two portal punctures, one for the arthroscope and one for the blunt probe for **lysis and lavage**."""),
            ("One Point Arthroscopy", """(`OMS Reference` [p1097])

- **OnPoint 1.2 mm Scope System:** disposable **1.2 mm** fiberoptic scope, no wider than an **18 gauge** needle.
- Minimally invasive visualization in an office setting."""),
            ("Buccal Pad of Fat in TMJ Reconstruction", """(`OMS Reference` [p1097])

- Technique introduced in **2004**, used after **gap arthroplasty**.
- Fat harvested through the **same preauricular approach**.
- Blunt dissection **anteromedial to the coronoid process**, then transposition to the joint.
- Because of its fluidity it blocks the dead space completely, preventing clot, the main factor in **heterotopic bone and reankylosis**.
- Long term viability shown by MRI study.
- **60 cases, 1 to 7 years: no reankylosis**; the source states it has totally eliminated the chance of reankylosis.

**Extra (not from the source):** a single series cannot show that reankylosis never occurs; say "markedly reduces" in an answer."""),
        ],
        [("Standard versus one point arthroscopy", ["Feature", "Standard", "One point"],
          [["Punctures", "Two", "One"], ["Scope", "Arthroscope and probe", "Disposable 1.2 mm fiberoptic"], ["Setting", "Operating set-up", "Office"]])],
        "the preauricular route with the buccal fat pad moved into the arthroplasty gap.",
        [
            ("Why is arthroscopy popular?", "Minimal invasion and few complications"),
            ("Number of portals in standard arthroscopy?", "Two"),
            ("Use of the second portal?", "Blunt probe for lysis and lavage"),
            ("Energy tool through the scope?", "Laser"),
            ("Diameter of one point scope?", "1.2 mm"),
            ("Equivalent needle?", "18 gauge"),
            ("Operation filled with buccal fat?", "Gap arthroplasty"),
            ("Approach for harvest?", "Same preauricular approach"),
            ("Where is the fat found?", "Anteromedial to the coronoid process"),
            ("Why is fat ideal?", "Its fluidity fills the whole dead space"),
            ("Factor driving reankylosis?", "Blood clot leading to heterotopic bone"),
            ("Reported series size?", "60 cases"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "adv_ch53_fixation_resorbable",
        "Trauma Advances I: IMF Screws, Rapid IMF, Resorbable Plates and SonicWeld",
        "13 min read",
        [
            "IMF screws have a hole below the head for wire; risk is root injury (OMS Reference, p1098).",
            "Rapid IMF is a flexible plastic band around the tooth with elastic chain; holds up to 3 weeks (p1098).",
            "Resorbable plates are polylactic and polyglycolic acid; PLLA strongest, PLDA weaker and rapidly degrading (p1098).",
            "Complete resorption may take 12-24 months (p1098).",
            "SonicWeld drives a resorbable pin with ultrasound; strength lasts about 10 weeks (p1099-p1100).",
        ],
        "Resorbable fixation saves a second operation but is bulkier and weaker: not for heavily loaded sites.",
        (
            ["Discuss the recent advances in fixation of maxillofacial fractures, with emphasis on resorbable implants."],
            ["Intermaxillary fixation screws.", "Resorbable plates and screws.", "SonicWeld system."],
            ["Drawbacks of titanium plates?", "Which polymer is strongest?", "How long do plates take to resorb?"],
        ),
        [
            ("Background", """(`OMS Reference` [p1097])

- High velocity trauma gives comminuted, displaced fractures.
- Advances: diagnostic and intraoperative imaging, minimal access and endoscopic surgery, biomaterials, rapid prototyping, computer assisted surgery, custom implants."""),
            ("IMF Screws and Rapid IMF", """(`OMS Reference` [p1098])

**IMF screws**

- A hole below the screw head passes the wire.
- Placed **above the root apices** in maxilla and mandible.
- Temporary; removed intraoperatively or later under local anesthesia.
- Quick, better oral hygiene, no prick injury compared with arch bars and wires.
- **Risk: tooth root injury**; keep away from roots.

**Rapid IMF (Synthes)**

- Adjustable flexible plastic band around the tooth as anchorage.
- Designed to reduce needle stick injury; IMF with **elastic chain**.
- Retains IMF up to **3 weeks**."""),
            ("Why Resorbable", """(`OMS Reference` [p1098])

**Drawbacks of titanium**

- Soft tissue irritation and cold intolerance.
- CT and MRI distortion artifact.
- Bone weakening from over-rigid fixation: **stress shielding**.
- Possible interference with facial growth.
- Migration with time.
- Possible need for removal.

Resorbable plates give initial strength for direct bone healing and then disappear."""),
            ("Polymers, Degradation and Problems", """(`OMS Reference` [p1098-p1099])

| Polymer | Property |
|---|---|
| **PLLA** (poly-L-lactic acid) | Strongest, least tissue reaction and bulk, not as resorbable; 50% of the yield strength needed to break a Champy titanium miniplate |
| **PLDA** (poly-DL-lactic stereocopolymer) | Weaker, degrades rapidly |
| PLLA with PLDA | Balance of strength, bulk, crystallinity and resorption rate |
| **PGA** | Used alone or combined with PLA |

- Manufacturing process also affects biomechanics.
- Degraded by hydrolysis; citric acid cycle in the liver; lactic and glycolic acid metabolized and eliminated mainly by **respiration**.
- Complete resorption **12-24 months**, by composition.
- **Problems:** less strength, screws need tapping, water bath heating to adapt, bulkier, costlier than titanium.
- **Self-reinforced** plates (BioSorb FXs): fibres of the same material in the matrix; bend at room temperature."""),
            ("SonicWeld Rx", """(`OMS Reference` [p1099-p1100])

1. A resorbable **SonicPin** is put into a predrilled hole.
2. The SonicWelder vibrates ultrasonically while driving the pin.
3. The pin penetrates bone cavities and **welds to the plate**.
4. It resolidifies, giving a three dimensionally stable construct.

- Takes seconds; minimal stripping or shearing.
- Pin is **PDLLA** (Resorb-X): homogeneous D and L isomer blend, amorphous.
- Strength about **10 weeks**; degrades by hydrolysis and metabolism.
- **Not indicated:** full load bearing, limited blood supply, poor quantity or quality of bone, latent infection."""),
        ],
        [("Titanium versus resorbable plates", ["Feature", "Titanium", "Resorbable"],
          [["Strength", "High", "Lower"], ["Bulk", "Less", "More"], ["Removal", "May be needed", "Not needed"], ["Imaging", "Artifact", "No metal artifact"], ["Cost", "Lower", "Higher"]])],
        "the SonicWeld sequence: drill, pin, ultrasonic vibration, weld to plate.",
        [
            ("Where is the wire hole on an IMF screw?", "Below the head"),
            ("Main risk of IMF screws?", "Tooth root injury"),
            ("How long does Rapid IMF hold?", "Up to 3 weeks"),
            ("Term for bone weakening by rigid plates?", "Stress shielding"),
            ("Polymers in resorbable plates?", "PLA and PGA"),
            ("Strongest polymer?", "PLLA"),
            ("Rapidly degrading polymer?", "PLDA"),
            ("Route of elimination?", "Mainly respiration"),
            ("Time to complete resorption?", "12-24 months"),
            ("Why self-reinforced plates are handy?", "Bend at room temperature"),
            ("Energy used by SonicWeld?", "Ultrasound"),
            ("SonicPin material?", "PDLLA"),
            ("SonicWeld strength duration?", "About 10 weeks"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "adv_ch53_fixation_plates",
        "Trauma Advances II: Self-drilling Screws, Locking, 3D and Condylar Plates, Porous Polyethylene",
        "14 min read",
        [
            "Self-drilling screws match self-tapping screws in thin bone and give threefold retention in cancellous bone (OMS Reference, p1100).",
            "Locking plates: a double threaded screw locks to bone and plate, a mini internal fixator (p1100).",
            "TriLock allows locking within plus or minus 15 degrees, adjustable three times (p1100).",
            "Farmand developed the 3D plate in 1992: two miniplates joined by crossbars (p1101).",
            "Delta condylar plate: 1 mm thick, 20 mm long, 5 mm top and 12 mm base (p1101).",
        ],
        "A locking plate does not need to hug the bone, so tightening cannot drag the fragments out of occlusion.",
        (
            ["Describe the newer plating systems used in maxillofacial trauma."],
            ["Locking plate and screw system.", "3D plates.", "Condylar fracture plates.", "Porous polyethylene implants."],
            ["Why do locking plates avoid cortical necrosis?", "Where are the tensile strain lines in the condyle?", "Pore size of porous polyethylene?"],
        ),
        [
            ("Self-drilling, Self-tapping Screws", """(`OMS Reference` [p1100])

- No pilot hole: shorter osteosynthesis, fewer instruments.
- AO center tests (1-3 mm cortical bone and cancellous block): pull out strength equal to self-tapping screws in thin bone; **three times** the retention in cancellous bone (compresses rather than cuts).
- Much superior for fixing into cancellous grafts.
- May be hard to apply in dense bone such as the mandible."""),
            ("Locking Plate and Screw System", """(`OMS Reference` [p1100-p1101])

- **Double threaded** screw: one thread engages bone, the other the threaded plate hole: a **mini internal fixator**.

**Advantages**

1. No screw loosening during healing.
2. Stability from locking, not compression, so no cortical necrosis under the plate.
3. Intimate plate to bone contact is unnecessary.
4. Screw tightening cannot alter the reduction or occlusion.
5. Fewer inflammatory complications from loose hardware.
6. More stable than nonlocking systems.

- Screws must align with the plate threads: use a **guiding sleeve**.
- **TriLock** (multidirectional): spherical three point wedge locking, angle stable; adjustable up to **three times within plus or minus 15 degrees**.

**Failure:** fatigue in long unsupported spans or concentrated stress: mechanical (bending, screw to plate junction) or biological (screw to bone interface, bone quality)."""),
            ("3D Plates", """(`OMS Reference` [p1101])

- **Farmand, 1992:** quadrangular design of two miniplates with interconnecting crossbars.
- Stability depends on the **shape**, not the thickness; monocortical screws form a cuboid giving three dimensional stability.
- Intraoral insertion, low complication rates, small and easy to adjust.
- A mini locking 3D system was developed with the AO/ASIF Institute to overcome loosening and exact adaptation."""),
            ("Condylar Plates: Trapezoidal and Delta", """(`OMS Reference` [p1101-p1102])

**Trapezoidal condylar plate (TCP)**

- Based on Meyer's photoelastic studies: compressive stress along the **posterior** ramus border; tensile stress along the **anterior** border and below the sigmoid notch.
- Plates should follow the tensile lines.
- Primary stability superior to a single plate, axial lag screw and rectangular plates in the sagittal plane (3D concept and shape).

**Delta plate** (Modus Trauma 2.0 Condylus Fragment Plate)

- Tensile strain mainly anterior and lateral condyle; compressive posterior and medial.
- **1 mm** thick, **20 mm** long, **5 mm** wide at top, **12 mm** at base; each side **1 x 2.5 mm** cross section.
- Base towards the mandibular angle so stress lines run parallel to both sides.
- Top arm with two holes (lower one gliding) and two gliding holes at the base corners.
- Suits even high condylar neck fractures; can be placed endoscopically through the mouth.
- **TriLock delta condyle trauma plate:** pure titanium **1.3 mm**, **2.0 mm** monocortical locking screws."""),
            ("Porous Polyethylene Implants", """(`OMS Reference` [p1102-p1103])

- Linear high density polyethylene, sintered; inert, nonabsorbable (MEDPOR, Porex, Biopore, SynPOR).
- Uses: facial augmentation, contour deformities, **orbital floor repair and enophthalmos**.
- Interconnecting pores about **100-250 micrometres** allow fibrovascular ingrowth, reducing extrusion and rejection.
- Preformed shapes; orbital floor versions with channels for miniplate or titanium mesh; one smooth side reduces soft tissue adhesion; custom versions by rapid prototyping."""),
        ],
        [("Locking versus conventional plates", ["Feature", "Conventional", "Locking"],
          [["Stability from", "Plate compressed on bone", "Screw locked to plate"], ["Adaptation", "Must be precise", "Not essential"], ["Cortical necrosis", "Possible", "Avoided"], ["Occlusion change on tightening", "Possible", "Not possible"]]),
         ("Trapezoidal versus delta plate", ["Feature", "Trapezoidal", "Delta"],
          [["Shape", "Trapezoid", "Triangle"], ["Site", "Condyle", "Condylar neck and subcondyle"]])],
        "a condyle with tensile and compressive lines and the delta plate in place, plus a locking screw beside a conventional one.",
        [
            ("Retention of self-drilling screws in cancellous bone?", "Three times that of self-tapping"),
            ("Where may they be difficult?", "Dense bone such as mandible"),
            ("What makes a screw lock?", "A second thread engaging the plate"),
            ("Why is cortical necrosis avoided?", "The plate is not compressed on bone"),
            ("Angle range of TriLock?", "Plus or minus 15 degrees"),
            ("Who developed the 3D plate?", "Farmand in 1992"),
            ("What gives 3D plate stability?", "Its configuration, not thickness"),
            ("Tensile stress border of ramus?", "Anterior"),
            ("Compressive stress border?", "Posterior"),
            ("Delta plate base width?", "12 mm"),
            ("Screw size for TriLock delta plate?", "2.0 mm monocortical"),
            ("Pore size of porous polyethylene?", "100-250 micrometres"),
            ("Ophthalmic use?", "Orbital floor and enophthalmos"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "adv_ch53_hemostats",
        "Advances in Topical Hemostatic Agents and Tissue Sealants",
        "13 min read",
        [
            "Ostene is a water soluble alkylene oxide copolymer replacing bone wax; dissolves within 48 hours (OMS Reference, p1104).",
            "Gelitacel oxidized cellulose is absorbed in 96 hours (p1104).",
            "Chitosan is a positively charged deacetylated chitin that works independently of clotting factors (p1104).",
            "Floseal is bovine thrombin with cross linked gelatin granules; needs only functional fibrinogen (p1105).",
            "Feracrylum activates thrombin and is antimicrobial (p1105).",
        ],
        "Match the agent to the fault: chitosan when the factors are missing, Floseal when fibrinogen is present, Ostene when the bleeding is from bone.",
        (
            ["Describe the newer topical hemostatic agents used in oral and maxillofacial surgery."],
            ["Ostene.", "Chitosan.", "Floseal.", "Fibrin sealants.", "Feracrylum."],
            ["How does QuikClot act?", "What does Floseal need to work?", "Why is Ostene preferred to bone wax?"],
        ),
        [
            ("Principle", """(`OMS Reference` [p1103-p1104])

> **Hemostatic agents:** "Hemostatic agents provide control of bleeding by enhancing or accelerating the natural clotting process."

- Pressure, ligation and electrocautery remain the main techniques; agents are secondary but important in some cases.
- Act by enzymatic reactions with host factors, mechanical compression or both; sealants and bioadhesives polymerize with each other and tissue."""),
            ("Ostene, ActCel, Gelitacel", """(`OMS Reference` [p1104])

| Agent | Nature | Key points |
|---|---|---|
| **Ostene** | Wax-like, water soluble alkylene oxide copolymers | Replaces bone wax (which persists, inhibits healing, raises inflammation and infection); dissolves within **48 hours**; lowers bacterial adhesion; possible drug carrier |
| **ActCel** | Chemically treated cellulose gauze | Hypoallergenic; no additives, thrombin or collagen; expands **3-4 times**; gel dissolves into glucose and saline over **1-2 weeks**; speeds fibrin cross linking, raises viscosity; removed with water |
| **Gelitacel** | Oxidized resorbable cellulose from cotton | Absorbed in **96 hours**; approved for dental use in Europe; can be cut and sutured; does not stick to gloves or instruments; keeps gauze form |"""),
            ("Chitosan, HemoStase, QuikClot", """(`OMS Reference` [p1104-p1105])

**Chitosan**

- Positively charged polysaccharide from deacetylated chitin (crustacean shells), prepared by sodium hydroxide washing.
- Positive charge attracts red cells into a sealing coagulum, **independent of clotting factors**.
- No toxicity apart from very low allergy risk; antibacterial, bacteriostatic, hemostatic, promotes healing.
- Sponge, bandage (HemCon), granules; wounds, nasal packing, dental use.

**HemoStase**

- Plant based powder that dehydrates blood and promotes clotting; FDA premarket approval **2006**.
- Diffuse and profuse bleeding, even with anticoagulants; ready applicator, no special storage.
- Absorbed in **24-48 hours** (others may take 3-8 weeks or more).

**QuikClot**

- Granules of an inert volcanic mineral with active substance printed as "Koline"; prehospital use; nonallergenic.
- Apply and add a pressure dressing.
- Activates the **intrinsic pathway** through **factors XI and XII**.

**Extra (not from the source):** the active mineral is **kaolin**."""),
            ("Floseal and Fibrin Sealants", """(`OMS Reference` [p1105])

| Feature | Floseal | Fibrin sealant |
|---|---|---|
| Content | Bovine thrombin and cross linked gelatin granules | Human fibrinogen, bovine thrombin, aprotinin (Tisseal and others) |
| Action | Thrombin converts fibrinogen to fibrin monomer; common pathway, bypasses other factors | Thrombin makes fibrin monomer; patient's factor XIII and calcium polymerize it |
| Requirement | Functional fibrinogen | Relatively dry field |
| Absorption | About **6-8 weeks** | **10-14 days** |
| Risks | Arterial embolization near large vessels; bovine antigens and antibodies | Infection from pooled human fibrinogen; embolization and antibodies near large torn vessels; expensive |

- Floseal differs from thrombin with Gelfoam because the cross linked granules swell much less.
- The source calls fibrin sealants the most efficacious topical hemostatics."""),
            ("Artiss and Feracrylum", """(`OMS Reference` [p1105])

**Artiss**

- Premixed ready to use human fibrin sealant for tissue adherence in face lift and burns.
- FDA **2008** for adhering autologous skin grafts to burn beds in adults and children from 1 year.

**Feracrylum (Sepagard)**

- Biocompatible, biodegradable, water soluble polyacrylic acid polymer; hygroscopic; not absorbed.
- **Activates thrombin**, so fibrinogen becomes fibrin.
- Molecular weight **500,000-800,000 daltons**: no systemic effects.
- Forms a thin film barrier with serum proteins; antimicrobial.
- Gel and **1% solution**: irrigate, spray or apply on gauze."""),
        ],
        [("Old versus new bone hemostat", ["Feature", "Bone wax", "Ostene"],
          [["Fate", "Stays indefinitely", "Dissolves within 48 hours"], ["Healing", "Inhibited", "Not reported to inhibit"], ["Infection", "Increased", "Reduced risk"]])],
        "a chart of agents by action: barrier, charge, thrombin, intrinsic pathway, sealant.",
        [
            ("What is Ostene?", "Water soluble synthetic bone hemostat"),
            ("Time for Ostene to dissolve?", "Within 48 hours"),
            ("Expansion of ActCel?", "Three to four times"),
            ("Absorption of Gelitacel?", "96 hours"),
            ("Source of chitosan?", "Chitin of crustacean shells"),
            ("Charge of chitosan?", "Positive"),
            ("Absorption of HemoStase?", "24-48 hours"),
            ("Factors activated by QuikClot?", "XI and XII"),
            ("Contents of Floseal?", "Bovine thrombin and gelatin granules"),
            ("Floseal requirement?", "Functional fibrinogen"),
            ("Absorption of fibrin sealant?", "10-14 days"),
            ("Premixed fibrin sealant?", "Artiss"),
            ("Action of feracrylum?", "Activates thrombin"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "adv_ch53_atraumatic",
        "Atraumatic Extraction: Luxators, Periotomes, Piezotome, Easy X-TRAC and Physics Forceps",
        "13 min read",
        [
            "Aim: extract with minimal trauma and maximum preservation of bone for immediate implants (OMS Reference, p1105).",
            "Manual periotome: advance 2-3 mm at a time, proximally, never buccally (p1106).",
            "Powered periotome: solenoid driven blade, 10 power settings, 2-4 mm increments (p1106).",
            "Easy X-TRAC: corkscrew style screw and lever; each screw used at most three times (p1107).",
            "Physics forceps: class I lever with a bumper as fulcrum over the mucogingival junction (p1107).",
        ],
        "The buccal plate is the thinnest and the most valuable: keep instruments and force off it.",
        (
            ["What is atraumatic extraction? Describe the instruments and techniques used."],
            ["Periotome.", "Physics forceps.", "Luxators.", "Piezotome."],
            ["Why is the periotome kept off the buccal side?", "What is the fulcrum of physics forceps?", "Limitations of Easy X-TRAC."],
        ),
        [
            ("Aim and Principle", """(`OMS Reference` [p1105])

- To place implants in immediate sockets, exodontia must be fast, predictable and atraumatic.
- Remove the tooth with minimal alveolar trauma and maximum bone and soft tissue preservation.
- All techniques use efficient **class I lever** principles and the biomechanics of releasing the tooth."""),
            ("Luxators and Manual Periotome", """(`OMS Reference` [p1105-p1106])

**Luxators**

- Special elevators with a thin tapering blade and varied angles that compress bone and cut periodontal ligament.
- Apical hand force **parallel to the long axis** eases the tooth out; less damage, quicker healing.

**Manual periotome**

- Thin tipped steel or titanium blade used as a ligament knife; works on the **wedge** principle.
- Handle tapped with a mallet along the root axis, **2-3 mm** each time.
- Placed **proximally, not buccally** (buccal bone is thinnest and weakest).
- Best for single rooted teeth; multirooted teeth are sectioned and roots removed separately.
- Forceps then lift the luxated tooth gently."""),
            ("Powered Periotome and Piezotome", """(`OMS Reference` [p1106-p1107])

**Powered periotome (Powertome 100S)**

- Electric handpiece, foot switch, blade driven by a **solenoid**; controller with **10 power settings**.
- Begin interproximally; insert in the ligament space and activate.
- Keep parallel to the long axis, sweep around the contour, advance **2-4 mm** at a time.
- Faster and less tiring with minimal hand pressure; then rotate out with forceps.
- Multirooted teeth may need sectioning; fused or convergent roots may not; flared roots are sectioned to protect bone.

**Piezotome:** thin ligament cutting tip on a piezosurgery handpiece, same principle."""),
            ("Easy X-TRAC", """(`OMS Reference` [p1107])

- Claimed by the manufacturer: no rotary movement, zero bone loss, no swelling.
- An endodontic post-like screw is driven into a single rooted tooth; a special lever pulls it out (corkscrew mechanism).

**Limitations:** not for badly mutilated teeth or teeth with posts; expensive; each screw at most **three times**."""),
            ("Physics Forceps", """(`OMS Reference` [p1107-p1108])

- Golden-Misch design on a **first class lever**.
- One handle carries a **bumper** (fulcrum) on the facial side over the mucogingival junction; the beak goes lingually or palatally.
- Traditional forceps are like pliers pulling a nail (force and fulcrum at the same place); an elevator is a somewhat better lever; a claw hammer (this design) is better still.
- **Instruments:** four standard (upper anterior, upper right, upper left, lower universal) and four for second and third molars (upper right and left, lower right and left).
- Light constant **rotational pressure** around the tooth axis until lateral or occlusal movement.
- It does not remove the tooth: it severs the attachment, then a rongeur or forceps lifts it; the **buccal plate** is protected."""),
        ],
        [("Forceps versus physics forceps", ["Feature", "Traditional forceps", "Physics forceps"],
          [["Fulcrum", "Same place as force", "Bumper on facial mucosa"], ["Force", "High", "Light, constant"], ["Buccal plate", "At risk", "Preserved"]])],
        "the physics forceps as a class I lever with bumper, beak and tooth marked.",
        [
            ("Purpose of atraumatic extraction?", "Preserve bone, especially for immediate implants"),
            ("Lever class used?", "Class I"),
            ("Direction of luxator force?", "Apical, parallel to the long axis"),
            ("Principle of periotome?", "Wedge"),
            ("Increment of manual periotome?", "2-3 mm"),
            ("Side to avoid?", "Buccal"),
            ("Drive of powered periotome?", "Solenoid"),
            ("Power settings?", "Ten"),
            ("Increment of powered periotome?", "2-4 mm"),
            ("Piezotome handpiece belongs to?", "Piezosurgery unit"),
            ("Screw reuse limit in Easy X-TRAC?", "Three times"),
            ("Fulcrum of physics forceps?", "Bumper over the mucogingival junction"),
            ("Does physics forceps deliver the tooth?", "No, it loosens it"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "adv_ch53_dissection_sterilization",
        "Ultrasonic and Plasma Tissue Dissection; Hydrogen Peroxide Gas Plasma Sterilization",
        "10 min read",
        [
            "Harmonic scalpel blade vibrates at 25-55 kHz over 100 micrometres (OMS Reference, p1108).",
            "Plasma dissection works in bipolar mode at 40-70 degrees C (p1108).",
            "Plasma sterilizer: hydrogen peroxide radicals at 37-44 degrees C, cycle 55-75 minutes (p1108-p1109).",
            "By-products are oxygen and water vapour; no aeration is needed, unlike ethylene oxide (p1109).",
            "Not suitable for cotton, linen or paper (p1109).",
        ],
        "Low temperature sterilization is for what heat destroys; paper and cloth still go to the autoclave.",
        (
            ["Write about the advances in tissue dissection and sterilization techniques."],
            ["Harmonic scalpel.", "Plasma sterilizer."],
            ["Frequency of the ultrasonic blade?", "By-products of plasma sterilization?", "What cannot be plasma sterilized?"],
        ),
        [
            ("Ultrasonic Cutting and Coagulating Devices", """(`OMS Reference` [p1108])

- **Harmonic Scalpel:** blade vibrating at **25-55 kHz** over **100 micrometres**.
- Vibration breaks hydrogen bonds and produces frictional heat.
- Cuts and coagulates together; much less heat than electrocautery and lasers, so less thermal injury and better visibility."""),
            ("Plasma Tissue Management System", """(`OMS Reference` [p1108])

- Radiofrequency energy makes a plasma field of ionized particles of normal saline that disrupt molecular bonds.
- Field between the two beaks; **bipolar**, so no current through the body.
- No return current: no burns or pacemaker problems.
- **40-70 degrees C**: cuts and coagulates without collateral damage; bloodless field."""),
            ("Hydrogen Peroxide Gas Plasma Sterilizer", """(`OMS Reference` [p1108-p1109])

- **Sterrad:** gas plasma in a closed chamber under deep vacuum.
- High radiofrequency energy excites gas molecules into charged particles, many **free radicals** (atoms with unpaired electrons).
- From hydrogen peroxide: **hydroxyl and hydroperoxyl** radicals, which destroy cell metabolism of microorganisms **including spores**.
- Temperature **37-44 degrees C**: for heat and moisture sensitive plastics and electrical devices.
- Cycle **55-75 minutes**; by-products **oxygen and water vapour**; immediately usable, no aeration.
- About **95%** of medical items: narrow lumen endoscopes, fiberoptics, micromotors with cables, dental handpieces, polymers.
- **Not for cotton, linen, paper.**"""),
        ],
        [("Plasma sterilization versus ethylene oxide", ["Feature", "Plasma", "Ethylene oxide"],
          [["Aeration", "Not needed", "Needed"], ["By-products", "Oxygen and water", "Residual gas"], ["Temperature", "37-44 degrees C", "Low temperature"]])],
        "the plasma sterilizer cycle and a comparison of ultrasonic and plasma dissection.",
        [
            ("Frequency of harmonic scalpel?", "25-55 kHz"),
            ("Blade excursion?", "100 micrometres"),
            ("Bond broken by vibration?", "Hydrogen bond"),
            ("Mode of plasma dissector?", "Bipolar"),
            ("Tissue temperature?", "40-70 degrees C"),
            ("Agent in the plasma sterilizer?", "Hydrogen peroxide"),
            ("Radicals formed?", "Hydroxyl and hydroperoxyl"),
            ("Temperature of sterilization?", "37-44 degrees C"),
            ("Cycle time?", "55-75 minutes"),
            ("By-products?", "Oxygen and water vapour"),
            ("Share of items suitable?", "About 95%"),
            ("Unsuitable items?", "Cotton, linen, paper"),
        ],
    ),
]
