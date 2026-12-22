# -*- coding: utf-8 -*-
"""
Chapter 49: Dental Implants, part B (OMS Reference, PDF pages 1030-1045)

7. Radiographic assessment and treatment sequence
8. Armamentarium, surgical principles and primary stability
9. Guides, preoperative care, incisions and flaps
10. Drilling, insertion, closure and second stage
11. Surgical complications
12. Peri-implantitis, prosthetic complications and maintenance
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.impl_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "impl_ch49_imaging",
        "Radiographic Assessment and Treatment Sequence in Implant Dentistry",
        "11 min read",
        [
            "Imaging complements clinical examination and locates the nerve canal, nasal cavity and sinus (OMS Reference, p1030).",
            "Periapical films have limited value for bone quantity and density (p1030).",
            "CT gives height, width, density, distance to vital structures and implant orientation (p1030).",
            "CBCT is taken seated, with less radiation, up to 600 images rebuilt into voxels (p1031).",
            "A radiopaque diagnostic template can later become the surgical template (p1030).",
        ],
        "Plan from the crown backwards, then look for the bone to hold it.",
        (
            ["Discuss imaging for implant planning."],
            ["CBCT in implant dentistry.", "Role of panoramic radiograph.", "Treatment sequence for implants."],
            ["What does a lateral cephalogram add?", "What makes a template radiopaque?", "What is virtual implant surgery?"],
        ),
        [
            ("Aims of Radiographic Assessment", """(`OMS Reference` [p1030])

- Complements clinical examination; analyses the space, dentition and supporting structures.
- Shows pathology of the dentoalveolar region, basal bone, maxillary sinus and TMJ.
- Assesses bone volume in three dimensions and, to some extent, quality.
- Locates the inferior alveolar nerve, incisive canal, nasal cavity and sinus.
- Measures limiting bone height and width.
- Selects site, angulation, system, length and width.
- Minimizes surgical risk."""),
            ("Conventional Radiographs", """(`OMS Reference` [p1030])

| Film | What it shows |
|---|---|
| Periapical | Inter-radicular space, infection in adjacent teeth or bone, critical structures; limited for quantity and density; used mainly for single tooth cases with abundant bone |
| Cephalometric | Anterior alveolar geometry and lingual plate relation to skeleton; vertical dimension loss, interarch relation, crown to implant ratio |
| Panoramic | Opposing landmarks, vertical bone height, gross anatomy and pathology, dental status, implant location, prosthetic outcome |"""),
            ("CT, CBCT and Software (Fig. 49.24)", """(`OMS Reference` [p1030-p1031])

**CT**

- Exact evaluation of height, width, density, distance from vital structures, position and orientation.
- Diagnostic template: acrylic copy of the diagnostic wax up with radiopaque teeth, or teeth coated with barium sulfate, or a hole drilled through the occlusal surface filled with gutta percha. It can later be changed into a surgical template.

**CBCT**

- Patient seated; sectional areas can be scanned, reducing radiation.
- Scanner rotates round the head, up to **600** images, rebuilt into three dimensional voxels.

**Interactive CT software**

- "Electronic surgery": cylinders simulating root form implants are placed.
- Shows bone quality and quantity, critical structures, prospective occlusion and aesthetics, position, number and size.
- A surgical template may be made from a stereolithographic model."""),
            ("Basic Treatment Order", """(`OMS Reference` [p1031])

1. Clinical and radiographic examination, medical history, tests.
2. Diagnostic set up, provisional restoration, specialised radiographs (CBCT) if needed.
3. Discussion of options and consent on the final restoration.
4. Adjunctive treatment: extraction of hopeless teeth, periodontal, restorative, endodontic.
5. Provisional or transitional prosthesis.
6. Surgical guide or stent.
7. Surgical placement.
8. Time for osseointegration by bone quality and loading protocol.
9. Prosthodontic phase.
10. Maintenance phase."""),
        ],
        [("CT versus CBCT", ["Point", "CT", "CBCT"], [["Position", "Lying (extra)", "Seated"], ["Radiation", "Higher", "Lower"]])],
        "the treatment order as a ten step flowchart.",
        [
            ("Is imaging a substitute for examination?", "No, complementary"),
            ("Which structures must be located?", "Nerve canal, incisive canal, nasal cavity, sinus"),
            ("Limit of periapical films?", "Bone quantity and density"),
            ("What shows crown to implant ratio and vertical loss?", "Cephalometric film"),
            ("What shows vertical bone height overall?", "Panoramic film"),
            ("Material coated on template teeth?", "Barium sulfate"),
            ("Filling used in template hole?", "Gutta percha"),
            ("CBCT patient position?", "Seated"),
            ("Images in a CBCT rotation?", "Up to 600"),
            ("Unit of CBCT data?", "Voxel"),
            ("First step of treatment?", "Examination and history"),
            ("Last step?", "Maintenance"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "impl_ch49_principles",
        "Armamentarium, Surgical Principles, Thermal Injury and Primary Stability",
        "14 min read",
        [
            "Bone above 47 degrees for more than 1 minute is irreversibly damaged (OMS Reference, p1033).",
            "Use copious sterile saline, sharp drills, controlled speed and increasing drill diameters (p1033).",
            "Primary stability: minimum insertion torque 45 Ncm, Periotest or resonance frequency analysis (p1033).",
            "Micromovement up to about 100 micrometres is tolerated; beyond it fibrous encapsulation (p1033).",
            "An implant loose in its site will never osseointegrate (p1033).",
        ],
        "47 degrees for one minute: memorise the pair.",
        (
            ["Discuss the surgical principles of implant placement."],
            ["Thermal injury to bone.", "Primary stability.", "Physiodispenser."],
            ["What is the critical temperature?", "Factors affecting primary stability?", "How is stability measured?"],
        ),
        [
            ("Armamentarium", """(`OMS Reference` [p1031-p1032])

- Gowns for operator and patient, caps, masks, sterile gloves.
- Suction; blood pressure apparatus and pulse oximeter.
- Disposable needles and syringes; autoclaved implant kit; local anesthetic cartridges and needles.
- Mouth retractors, mosquito forceps, periodontal probe, mirror and explorer.
- Periosteal elevator, scissors, tissue holding forceps, curettes, suction tips, needle holder.
- Bard-Parker handle with No. 11 and 15 blades.
- Bone gauge, osteotomes, sutures (vicryl or polypropylene).
- **Physiodispensor with reduction handpiece (20:1):** printed requirements are minimum torque 70 Ncm, up to 1,500 rpm, reduction gear 16:1, integrated pulsating pump for sterile solution and a saline bottle stand. The ratio is given as both 20:1 and 16:1."""),
            ("Basic Factors in Implant Surgery", """(`OMS Reference` [p1032-p1033])

- Sterile technique; no contamination of the implant surface.
- No thermal injury while drilling.
- Careful osteotomy so the implant is stable.
- Aesthetic, prosthetically driven position.
- No excessive loading during healing, according to implant type and loading protocol."""),
            ("Avoidance of Thermal Injury", """(`OMS Reference` [p1033])

Above **47 degrees for more than 1 minute** bone cells are irreversibly damaged: necrosis, resorption, failed osseointegration.

- Cool bone and drills with copious sterile saline, internal or external irrigation through a physiodispensor.
- Sharp drills.
- Controlled cutting speed, **1,500-2,000 rpm** (another passage advises less than 800 rpm [p1036]).
- Pilot drill first to mark position, then progressively larger diameters to the chosen length: less heat, and small corrections of position and angle remain possible."""),
            ("Primary Stability", """(`OMS Reference` [p1033])

**Judged by**

- Clinical examination.
- Minimum insertion torque of **45 Ncm**.
- Periotest (electronic mobility measurement).
- Resonance frequency analysis (vibration recording).

An implant loose in the prepared site never osseointegrates. During early healing, movement must be avoided: the source says micromovement of 100 micrometres may still lead to osseointegration, but beyond that there is fibrous encapsulation and failure.

**Depends on**

- Length, diameter, design and surface of implant.
- Cortex thickness and number of cortices engaged.
- Density of medullary trabeculae.
- Size of preparation compared with the implant."""),
        ],
        [("Stable versus mobile implant", ["Point", "Stable", "Mobile"], [["Torque", "45 Ncm or more", "Low"], ["Healing", "Osseointegration", "Fibrous encapsulation"]])],
        "the drill sequence from pilot drill to final diameter with saline irrigation.",
        [
            ("Critical bone temperature?", "47 degrees for over 1 minute"),
            ("Result of overheating?", "Necrosis and failed osseointegration"),
            ("Coolant?", "Sterile saline"),
            ("Which drill first for position?", "Pilot drill"),
            ("Why widen gradually?", "Less heat and allows angle correction"),
            ("Minimum insertion torque?", "45 Ncm"),
            ("Electronic mobility test?", "Periotest"),
            ("Vibration based test?", "Resonance frequency analysis"),
            ("Micromovement limit?", "About 100 micrometres"),
            ("Name factors for stability.", "Length, diameter, design, surface, cortex, trabecular density, site size"),
            ("Blades used?", "11 and 15"),
            ("Will a loose implant integrate?", "No"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "impl_ch49_flaps",
        "Surgical Guides, Preoperative Care, Anesthesia, Incisions and Flap Designs",
        "16 min read",
        [
            "Stents guide mesiodistal and buccolingual position and angulation; bone, tooth or tissue supported (OMS Reference, p1034).",
            "Preoperative: chlorhexidine rinse for 1 minute, 3 g amoxicillin then 5 day course, ibuprofen (p1034-p1035).",
            "Midcrestal incision is used in most cases (p1035).",
            "Papilla: reflect if the site is 7 mm or less; at 8 mm or more a 5-6 mm crestal incision spares it (p1035).",
            "Lingual perforation at lower premolars can injure a branch of the sublingual artery (p1036).",
        ],
        "Flapless looks easy and perforates easily: use it only with a proper guide or a fresh socket.",
        (
            ["Describe the surgical placement of an implant from planning to flap closure."],
            ["Surgical stents.", "Flap designs in implant surgery.", "Flapless implant placement."],
            ["Which incision is commonest?", "What is the punch option?", "Which artery is at risk lingually?"],
        ),
        [
            ("Position and Surgical Stents (Fig. 49.26)", """(`OMS Reference` [p1034])

- Careful planning and case selection, stents, and review of each preparation step.
- Stents are made from diagnostic set ups or provisional prostheses; rigid and stable; they guide mesiodistal and buccolingual position and angulation.
- Anterior: profile the buccal aspect for emergence profile.
- Bone, tooth or tissue supported.
- **Indicator posts** check osteotomy length; **paralleling pins** check parallelism before the final drill.
- With normal occlusion, maxillary indicators point to the buccal cusps of lower teeth and mandibular indicators to the palatal cusps of upper teeth, so the implant meets the opposing central fossa and load runs along its long axis."""),
            ("Preoperative Care and Anesthesia", """(`OMS Reference` [p1034-p1035])

- Oral prophylaxis; chlorhexidine gluconate rinse (printed "1.2/2%") for 1 minute; perioral povidone iodine scrub.
- **Amoxicillin 3 g** preoperatively, then a 5 day course.
- Oral analgesic: **ibuprofen 200-400 mg** or comparable.
- **Local anesthesia** is generally enough: the conscious patient can make centric and lateral movements to verify position; vasoconstrictor aids hemostasis. Sedation may be used.
- General anesthesia for full mouth rehabilitation or extensive grafting."""),
            ("Incision Principles", """(`OMS Reference` [p1035])

- **Midcrestal** in most cases; extended into adjacent crevices and reflected apically.
- Relieving incisions vertical and over sound bone to keep blood supply.
- Avoid oblique relieving incisions over prominent roots (dehiscence, recession).
- Care over vital structures (bleeding, paresthesia).
- In the maxilla the crestal incision may be placed palatally: more keratinized tissue, and useful with labial grafts or membranes.

| Single tooth site width | Papilla |
|---|---|
| 7 mm or less | Reflect |
| 8 mm or more | A 5-6 mm crestal incision leaves papillary tissue unreflected |
| Incisive nerve or augmentation | Wider flap including papilla |

Edentulous jaws: a midline labial relieving incision eases elevation on a knife edge ridge and reduces flap tension."""),
            ("Flap Designs", """(`OMS Reference` [p1035])

| Design | Description and use |
|---|---|
| Punch | Good tissue with 2-3 mm attached keratinized gingiva; blade or punch; accurate with guide and software |
| Half punch | Buccal tissue deficient: midcrestal full thickness flap, punch removes lingual or palatal tissue only; one stage with grafting |
| Midcrestal | With intrasulcular extension; buccal and lingual flaps; one or two stage with grafting |
| Palatal or lingual crestal | Buccal tissue deficient |
| Mesial papilla preservation | Vertical release plus crestal and distal tooth intrasulcular incision; two stage and uncovering |
| Distal papilla preservation | Vertical release plus crestal and mesial tooth intrasulcular incision; preparatory grafting |
| Double papilla preservation | Two vertical releases joined by palatal or lingual crestal incision; two stage or uncovering good buccal tissue |"""),
            ("Flap Handling and Closure (Fig. 49.27)", """(`OMS Reference` [p1036])

- Flapless placement risks lateral perforation in inexperienced hands; suited to single implants in extraction sockets or CAD/CAM tissue supported guides.
- Expose the whole edentulous ridge with concavities and anatomical structures; flat sharp periosteal elevator; release tethering fibres by sharp dissection.
- Reflect well lingual to the lower premolars: perforating the concavity can damage a branch of the **sublingual artery**.
- Follow drilling instructions and protect the flap.
- Irrigate out all bone debris before closure.
- Close with minimum tension: **4-0 vicryl**; vertical mattress over grafts; Gore-Tex or polypropylene 5-0, 6-0, 7-0 need microsurgical instruments and loupes."""),
        ],
        [("Flap versus flapless", ["Point", "Flap", "Flapless"], [["View of bone", "Complete", "None"], ["Risk", "More surgery", "Lateral perforation"]])],
        "the midcrestal, papilla preservation and punch incisions on an occlusal view of the ridge.",
        [
            ("Three types of stent support?", "Bone, tooth, tissue"),
            ("What checks parallelism?", "Paralleling pins"),
            ("Preoperative antibiotic dose?", "3 g amoxicillin"),
            ("Commonest incision?", "Midcrestal"),
            ("Narrow site of 7 mm or less?", "Reflect the papilla"),
            ("Site of 8 mm or more?", "5-6 mm crestal incision sparing papillae"),
            ("Keratinized tissue needed for punch?", "2-3 mm"),
            ("When is half punch used?", "Deficient buccal tissue"),
            ("Artery at risk at lower premolars?", "Branch of sublingual artery"),
            ("Suture commonly used for flap?", "4-0 vicryl"),
            ("Why is local anesthesia preferred?", "Patient can check jaw movements"),
            ("Flapless risk?", "Lateral perforation"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "impl_ch49_placement",
        "Drilling, Insertion, Postoperative Care, Second Stage and Impressions",
        "15 min read",
        [
            "Round drill perforates the crest, then drills of ascending diameter at low speed (OMS Reference, p1036).",
            "About 1 mm of over drilling is better than under drilling (p1037).",
            "Room temperature saline; very cold saline risks thermal shock (p1038).",
            "Sutures out in 5-7 days; chlorhexidine 0.2% mouthwash (p1038).",
            "Brånemark second stage: 3 months in mandible, 6 months in maxilla (p1038).",
        ],
        "Mandible 3, maxilla 6: the softer jaw waits twice as long.",
        (
            ["Describe the two stage implant procedure."],
            ["Second stage surgery.", "Postoperative instructions after implant placement.", "Implant impression."],
            ["Which drill is first?", "When is the second stage done?", "What is a gingival former?"],
        ),
        [
            ("Drilling Sequence (Fig. 49.28)", """(`OMS Reference` [p1036-p1038])

1. **Round drill** perforates the crestal cortex.
2. Drills in ascending diameter, at low speed, generally **below 800 rpm** (another passage gives 1,500-2,000 rpm [p1033]).
3. Depth marks on drills; confirm with the depth gauge. About **1 mm over drilling** is better than under, so bone beyond the apex is not crushed.
4. Bone tap if the implant is not self tapping.

**Irrigation:** one of the most important steps; keeps bone at body temperature and flushes debris. Normal saline at room temperature; avoid very cold saline (thermal shock)."""),
            ("Insertion and Closure", """(`OMS Reference` [p1038])

- Implant comes sterile with a carrier; hand twisted to engage a few threads, then ratcheted to depth.
- Remove carrier; place healing cap or cover screw.
- **3-0 black silk** on an atraumatic curved needle, interrupted; remove after **5-7 days**. (The flap handling passage recommends 4-0 vicryl [p1036].)
- Antibiotics and nonsteroidal analgesics for **3-7 days**.
- **Chlorhexidine 0.2% w/v** mouthwash 3-6 times daily for 7-20 days or longer, alternating with warm saline."""),
            ("Postoperative Instructions", """(`OMS Reference` [p1038])

- No spitting or gargling or drinking with a straw (sinus lift).
- No smoking or alcohol.
- Keep fingers and tongue away.
- Follow drug regimen; extraoral ice; sleep with head slightly raised.
- Do not brush the surgical area.
- Fairly soft diet; no hard or crusty food.
- Multivitamins and vitamin C 500 mg.
- Rinse with chlorhexidine or saline after meals from the second day.
- Maxillary posterior implants: no swimming or nose blowing.
- Temporary prosthesis may need adjustment; old dentures after adequate soft lining."""),
            ("Abutment Connection (Second Stage)", """(`OMS Reference` [p1038])

- Two stage protocol, after **3 months in the mandible and 6 months in the maxilla** (Brånemark).
- Exposure by **scalpel, tissue punch or laser**: one long crestal incision for several fixtures, or small individual incisions where keratinized tissue is ample.
- Remove cover screw, place healing cap for **1 week** or until a good gingival cuff forms.
- Then remove the cap and place the impression post (open or closed tray)."""),
            ("Impressions for Loading", """(`OMS Reference` [p1038])

1. Single stage: healing cap removed, **gingival former** screwed in for **7-17 days**. Two stage: second surgery removes the cover screw and places the former.
2. Impression post (coping) on the implant; take the impression.
3. Fix the implant analog to the post and pour in die stone.
4. Remove the post and place abutments; send the cast to the laboratory for the crown.
5. Transfer the abutment to the implant; cement or screw the prosthesis.
6. Adjust occlusion (Fig. 49.29). Clinical cases: Figs 49.30 to 49.34."""),
        ],
        [("One stage versus two stage", ["Point", "One stage", "Two stage"], [["Second surgery", "None", "Yes"], ["Top during healing", "Healing cap through gum", "Cover screw buried"]])],
        "the sequence: drill, insert, cover screw, suture, uncover, healing abutment, impression post, crown.",
        [
            ("First drill?", "Round drill"),
            ("Over drilling allowed?", "About 1 mm"),
            ("Why not very cold saline?", "Thermal shock"),
            ("Suture for closure after insertion?", "3-0 black silk"),
            ("Suture removal?", "5-7 days"),
            ("Mouthwash strength?", "Chlorhexidine 0.2%"),
            ("Vitamin advised?", "Vitamin C 500 mg"),
            ("Second stage in mandible?", "3 months"),
            ("Second stage in maxilla?", "6 months"),
            ("Ways to uncover implants?", "Scalpel, punch, laser"),
            ("Gingival former duration?", "7-17 days"),
            ("Cast material?", "Die stone"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "impl_ch49_complications",
        "Surgical Complications of Implant Therapy",
        "14 min read",
        [
            "Complications are preoperative conditions, intraoperative, flapless and postoperative (OMS Reference, p1042).",
            "Exposed cover screw: chlorhexidine 0.12-0.2% and change to a healing abutment (p1042).",
            "Early failure: poor technique, poor bone, heat from blunt drills, especially beyond 13 mm (p1043).",
            "Lip numbness: inferior alveolar or mental nerve; prefer infiltration and plan with CT (p1043).",
            "Resorbed mandible can fracture; premolar region is a low volume zone (p1043).",
        ],
        "Use infiltration near the canal: a patient who still feels the nerve will warn you.",
        (
            ["Discuss the complications of implant surgery and their management."],
            ["Nerve injury during implant placement.", "Early implant failure.", "Wound dehiscence over implants."],
            ["Which nerve numbs the lip?", "How is dehiscence managed?", "How to treat soft tissue deficiency?"],
        ),
        [
            ("Classification of Complications", """(`OMS Reference` [p1042])

**Preoperative conditions:** inadequate vertical or horizontal restorative space; limited opening and interarch distance; inadequate alveolar width.

**Intraoperative**

- Wrong angulation; malalignment.
- Nerve injury.
- Sharp or narrow crest; severe resorption; curved extraction socket.
- Infection at the site.
- Overheating bone.
- Perforation of sinus or nasal floor.
- Displacement into maxillary sinus or incisive canal.
- Implant too deep or too shallow.

**Flapless:** implant fracture; excessive torque or compression leading to necrosis; poor primary stability.

**Postoperative**

- Pain.
- Incision line opening.
- Cover screw exposure.
- Bone loss or thread exposure during healing.
- Mobility at second stage.
- Implant periapical lesion and retrograde peri-implantitis; osteoradionecrosis where radiotherapy and implants combine.
- Shallow vestibule after ridge augmentation."""),
            ("Wound Dehiscence", """(`OMS Reference` [p1042])

Keep the exposed cover screw or implant head clean with **0.12-0.2% chlorhexidine** to prevent inflammation and marginal bone loss. Changing the cover screw to a healing abutment may help."""),
            ("Early Implant Failure", """(`OMS Reference` [p1043])

- Mostly poor technique, or poor density or volume.
- Bone necrosis, pain and infection are likelier when dense bone is prepared with poor cooling and blunt drills, especially deeper than **13 mm**.
- Pain can be severe, with a deep track through soft tissue."""),
            ("Neurovascular Damage and Fracture", """(`OMS Reference` [p1043])

Lower lip numbness follows injury of the **inferior alveolar or mental nerve** (Fig. 49.35). To avoid it:

- Infiltration rather than block anesthesia.
- No relieving incisions near the mental nerve.
- No crestal incision over a superficial mental foramen in a resorbed mandible.
- Expose, identify and protect the nerve.
- Look for anterior loops radiographically.
- Plan with CT; measure bone above the canal.
- Avoid heating the bone left between implant tip and canal.

**Fracture:** a severely resorbed mandible may break at or soon after surgery; use CT and avoid too many implants in low volume zones such as the mandibular first premolar region."""),
            ("Soft Tissue Complications (Figs 49.36, 49.37)", """(`OMS Reference` [p1043-p1044])

Mucosa round abutments should be free of inflammation, bleeding and exudate; check probing depth and radiographs regularly. Surgical correction is for overgrowth, deficiency, persistent inflammation or infection, and continuing bone loss.

| Problem | Features and management |
|---|---|
| Hyperplasia | Excise to thin, preserving keratinized tissue; often from badly designed embrasures or overdenture bars |
| Deficiency | Red, delicate, non-keratinized mucosa lacking attachment; soreness; free gingival graft from the palate |
| Persistent inflammation | Often from poor implant position; soft tissue recontouring to allow hygiene and aesthetics |"""),
        ],
        [("Hyperplasia versus deficiency", ["Point", "Hyperplasia", "Deficiency"], [["Cause", "Poor embrasure or bar", "Severe bone loss"], ["Treatment", "Excision", "Palatal free gingival graft"]])],
        "an implant tip near the inferior alveolar canal with the mental nerve loop.",
        [
            ("Name two intraoperative complications.", "Nerve injury and sinus perforation"),
            ("Treatment of exposed cover screw?", "Chlorhexidine and healing abutment"),
            ("Depth with higher heat risk?", "Over 13 mm"),
            ("Nerves causing lip numbness?", "Inferior alveolar and mental"),
            ("Preferred anesthesia near the canal?", "Infiltration"),
            ("What is the anterior loop?", "Forward loop of the mental nerve before its exit (extra explanation)"),
            ("Risk in resorbed mandible?", "Fracture"),
            ("Low volume zone named?", "Mandibular first premolar"),
            ("Treatment of hyperplasia?", "Excision"),
            ("Graft for keratinized deficiency?", "Free gingival graft from palate"),
            ("Flapless complication?", "Excess torque necrosis or instability"),
            ("Displacement can occur into?", "Maxillary sinus or incisive canal"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "impl_ch49_periimplantitis",
        "Peri-implantitis, Explantation, Prosthetic Complications and Maintenance",
        "15 min read",
        [
            "Peri-implantitis is an inflammatory lesion with obvious bone loss (OMS Reference, p1044).",
            "Spiekermann defects: class I horizontal, II bowl shaped, III funnel shaped (p1044).",
            "Explant for mobility with advanced bone loss or therapy resistant peri-implantitis (p1044).",
            "Peri-implantitis is 75% in the failure cause review (p1045).",
            "Recall every 4 months; 85% plaque control; radiographs every 12-18 months (p1045).",
        ],
        "A loose screw is a message about overload: find the cause before retightening.",
        (
            ["Define peri-implantitis and discuss its management and maintenance of implants."],
            ["Peri-implantitis.", "Implant maintenance protocol.", "Causes of implant failure."],
            ["Name Spiekermann classes.", "When is explantation indicated?", "Which probe is used?"],
        ),
        [
            ("Peri-implantitis (Figs 49.38, 49.39)", """(`OMS Reference` [p1044])

An inflammatory lesion causing obvious bone loss, with inflamed marginal tissue. Bacterial colonization is a prime factor, due to:

- Poor oral hygiene.
- Cement retained subgingivally.
- Microscopic gaps between components.

Signs: inflammation, exudation, soft tissue proliferation, wide saucerization on radiographs.

**Spiekermann's classification of defects:** Class I horizontal; Class II bowl shaped; Class III funnel shaped."""),
            ("Nonsurgical Management", """(`OMS Reference` [p1044])

- Mechanical cleaning with titanium or steel curettes or prophy jets.
- Local: chlorhexidine chips (PerioChips); chlorhexidine lavage, citric acid or powder jet; doxycycline or metronidazole gel; Ligosan (printed "260 mg slow release ligosan or 12 days direct delivery", garbled).
- Laser decontamination: CO2 or Er:YAG at 1.5 W.
- Photodynamic therapy: photosensitizer dye with laser light.
- Ozone therapy.
- Systemic, 7 days: **metronidazole 400 mg TDS plus amoxicillin 500 mg TDS**, or **clindamycin 300 or 600 mg four times a day**."""),
            ("Surgical Management and Explantation", """(`OMS Reference` [p1044])

- **Resective:** clean the exposed surface with the agents above, polish with an Arkansas stone, resect soft tissue and readapt the flap with connective tissue attachment.
- **Regenerative (still experimental):** guided bone regeneration with autologous bone, substitute and membrane.

**Absolute indications for explantation**

- Mobility with advanced bone loss.
- Therapy resistant peri-implantitis."""),
            ("Prosthetic Complications", """(`OMS Reference` [p1044-p1045])

Screw loosening, abutment loosening and fixture fracture may signal overload from:

- Poorly fitting prosthesis.
- Poorly designed cantilevers.
- Poor implant to crown ratio.
- Inadequate occlusal adjustment.
- Too few implants for the occlusal table.
- Uncontrolled parafunction."""),
            ("Causes of Failure (Table 49.2)", """(`OMS Reference` [p1045])

| Reason | Share |
|---|---|
| Peri-implantitis | 75% |
| Poor maintenance by patient | 58% |
| Insufficient maxillary bone | 44% |
| Prosthetic difficulties other than early loading | 33% |
| Premature loading | 29% |
| Illness or systemic disease | 29% |
| Poor maintenance by doctor | 28% |
| Insufficient mandibular bone | 19% |
| Increased periodontal involvement | 16% |
| Augmentation needed but not provided | 15% |

The figures add to more than 100%, so causes overlap."""),
            ("Long Term Maintenance", """(`OMS Reference` [p1045])

**Patient:** plaque control; interdental brush, water jet; brush dipped in 0.12% chlorhexidine; floss or tape dipped in chlorhexidine at night; cotton swab with chlorhexidine for implants with tooth coloured or composite restorations.

**Hygienist:** check plaque control and inflammation; probe gently with a plastic probe if pathology; scale supragingivally or slightly subgingivally with implant instruments; check for loose superstructure, broken screws, sore spots.

**Dentist:** review every **4 months**; check for **85%** plaque control effectiveness; radiographs every **12-18 months** or as needed; if repair is needed, degranulate, detoxify and graft with guided bone regeneration, then wait **10-12 weeks** before loading; document everything."""),
        ],
        [("Surgical options", ["Point", "Resective", "Regenerative"], [["Aim", "Clean and reposition", "Rebuild bone"], ["Status", "Established", "Experimental"]])],
        "the three Spiekermann bone defects around an implant.",
        [
            ("Define peri-implantitis.", "Inflammatory lesion with obvious bone loss"),
            ("Radiographic appearance?", "Saucerization"),
            ("Spiekermann class II?", "Bowl shaped"),
            ("Spiekermann class III?", "Funnel shaped"),
            ("Local antimicrobials?", "Chlorhexidine, doxycycline, metronidazole"),
            ("Systemic regimen?", "Metronidazole 400 and amoxicillin 500 TDS for 7 days"),
            ("Lasers used?", "CO2 or Er:YAG"),
            ("Indications for explantation?", "Mobility with bone loss, resistant peri-implantitis"),
            ("What does screw loosening suggest?", "Overload"),
            ("Commonest failure cause listed?", "Peri-implantitis, 75%"),
            ("Recall interval?", "4 months"),
            ("Radiograph interval?", "12-18 months"),
        ],
    ),
]
