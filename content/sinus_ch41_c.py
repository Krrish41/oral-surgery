# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 12, Maxillary Sinus
Chapter 41: Management of Maxillary Sinus Afflictions (OMS Reference, PDF pages 825-847), part C

10. Buccal advancement flap and intranasal antrostomy
11. Palatal rotation flap and combined flaps
12. Caldwell-Luc operation
13. Functional endoscopic sinus surgery
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.sinus_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "sinus_ch41_buccal_flap",
        "Buccal Advancement Flap (Rehrmann) and Intranasal Antrostomy",
        "15 min read",
        [
            "Closure uses buccal, palatal or combined flaps (OMS Reference, p840).",
            "Buccal advancement flap: Von Rehrmann 1936, using Berger's periosteal release (1939); the most satisfactory method (p840).",
            "Excise the tract 3-4 mm from the orifice; two divergent incisions of 2.5 cm into the buccal sulcus (p840).",
            "Modified Rehrmann: de-epithelialize 1-2 mm of the flap margin and tuck it under the palatal mucosa for a double layer (p841).",
            "Intranasal antrostomy is controversial: not at dependent drainage and it disturbs ciliary pathways (p842).",
        ],
        "A flap that reaches only under tension will fail: score the periosteum until it lies passive.",
        (
            ["Describe the buccal advancement flap for closure of an oroantral fistula."],
            ["Rehrmann's flap.", "Modified Rehrmann's flap.", "Intranasal antrostomy.", "Essential features of flap closure of oroantral fistula."],
            ["Who described the buccal flap?", "Why is the base of the flap broad?"],
        ),
        [
            ("Types of Closure and Essential Features", """(`OMS Reference` [p840])

Three groups by flap used: (1) **buccal**, (2) **palatal**, (3) **combination**.

**Essential features**

- The free end of the flap needs an adequate blood supply. The buccal flap has a **base wider than the apex**; the palatal flap must include the **greater palatine vessels** and be long enough to swing across without tension or twisting at the base.
- The suture line is **supported by sound bone**.
- Mobilize so that there is **no tension** on the suture line.
- Theoretical objection to the buccal flap: it obliterates the buccal sulcus and hampers later prostheses; in reality this does not occur, because of undermining with releasing incisions.
- Palatal mucosa leaves some ridging that regresses. The denuded area of anterior palate is covered temporarily by gauze soaked in **Whitehead's varnish**, sutured across, and granulates."""),
            ("Buccal Flap: Injection, Excision and Incisions", """(`OMS Reference` [p840])

Originally described by **Von Rehrmann in 1936**; the most satisfactory method, based on the **periosteal release** principle of **Berger (1939)**.

1. **LA in the mucobuccal fold:** vasoconstriction reduces bleeding and the risk of haematoma.
2. **Excision of the tract:** incision **3-4 mm** outside the orifice (the soft tissue opening is almost always smaller than the bony defect). Dissect out the whole epithelialized tract with antral polyps; freshen gum margins with a **No. 11** blade.
3. **Two divergent incisions** with a **No. 15** blade from each side of the orifice into the buccal sulcus for **2.5 cm**, down to bone.
4. Towards the cheek avoid the **papillae and duct of the parotid gland**.
5. Reflect the mucoperiosteal flap; inspect, reduce and smooth the alveolar bony margins."""),
            ("Advancement, Sinus Inspection, Closure and Aftercare", """(`OMS Reference` [p841])

1. **Advancement:** if the flap falls short, make a horizontal incision in the **periosteum** as high as possible; cut only where it restricts, not along the whole base.
2. **Inspect the sinus** through the fistula, by illumination or fiberoptic light; remove polyps and diseased tissue; irrigate with warm saline.
3. If antral disease is present, do a **Caldwell-Luc** before final closure.
4. **Complete haemostasis** to avoid haematoma.
5. **Close** with interrupted sutures across the fistula.

**Postoperative**

- Antibiotics, analgesics, nasal decongestants and inhalations; soft diet.
- Avoid sneezing; do not explore the wound with the tongue or suck air or fluid through it.
- No nose blowing early: back pressure strains the sutures and causes **surgical emphysema** into the cheek.
- Remove sutures at **7-10 days**; review clinically and radiologically."""),
            ("Modified Rehrmann's Flap (Figs 41.14 and 41.15)", """(`OMS Reference` [p841-p842])

- After mobilizing the flap and making the periosteal releasing incision, remove **1-2 mm** of mucosa along the free end, keeping the submucosa (**de-epithelialization**).
- Pull the denuded margin **under the palatal mucosal edge** with a few **vertical mattress** sutures.
- Close the step against the palatal edge with interrupted sutures: **double layer closure**.
- Fig. 41.14: sagittal views compare the plain Rehrmann flap with the modified flap tucked under the palatal flap over the periosteum; buccal and some palatal alveolar bone is reduced with rongeurs.

**Clinical sequence (Figs 41.15A to L):** probe in the fistula; circular excision of margins; outline of buccal flap; reflection and exposure of the anterolateral antral wall; bony defect from traumatic extraction; window into the sinus; periosteal cut to mobilize the flap; nasal antrostomy; mattress sutures pulling the de-epithelialized margin under the palatal mucosa; complete suturing; satisfactory healing."""),
            ("Intranasal Antrostomy", """(`OMS Reference` [p842])

**Purpose:** drainage at the end of an operation (1) to close an oroantral fistula or (2) to remove a tooth or root from the sinus.

**Drawbacks (controversial):**

1. It does not drain satisfactorily: the opening is not at the point of dependent drainage, the antral floor being about **1.5 cm below the nasal floor**.
2. It interferes with ciliary pathways and impedes physiological drainage.

**Procedure**

- A small osteotome or gouge is pushed through the **inferior meatus** into the sinus.
- A large curved artery forceps passed through grasps the end of **iodoform ribbon gauze** and draws it into the nostril; a single knot keeps it secure.
- The other end packs the sinus in folds after haemostasis (after Caldwell-Luc).
- Alternatively remove about **1 cm** of medial wall bulging below the inferior turbinate, extending to the level of the nasal floor; incise the nasal mucosa from the antral side on three sides and turn this flap into the antrum."""),
        ],
        [("Buccal versus palatal flap", ["Point", "Buccal advancement", "Palatal rotation"], [["Described by", "Von Rehrmann 1936", "Ashley 1939"], ["Blood supply", "Broad base", "Greater palatine artery"], ["Sulcus", "May be obliterated (theoretically)", "Vestibule unaffected"], ["Drawback", "Needs periosteal release", "Less elastic, kinks"]])],
        "a buccal flap with two divergent incisions, excised tract, periosteal release line and sutured flap.",
        [
            ("Who described the buccal advancement flap?", "Von Rehrmann, 1936"),
            ("Whose periosteal release principle does it use?", "Berger, 1939"),
            ("How far from the orifice is the tract excised?", "3-4 mm"),
            ("How long are the divergent incisions?", "2.5 cm"),
            ("Which structure is protected in the cheek?", "Parotid duct and papilla"),
            ("How is extra length obtained?", "Horizontal periosteal incision high up"),
            ("What is changed in the modified Rehrmann?", "1-2 mm de-epithelialized margin tucked under palatal mucosa"),
            ("Which suture pulls it under?", "Vertical mattress"),
            ("When are sutures removed?", "7-10 days"),
            ("Why no nose blowing?", "Strains sutures and causes surgical emphysema"),
            ("Why must the buccal flap base be wider?", "To vascularize the apex"),
            ("Why is intranasal antrostomy controversial?", "Not dependent drainage and interferes with cilia"),
            ("Through which meatus is antrostomy made?", "Inferior"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "sinus_ch41_palatal_flap",
        "Palatal Rotation Advancement Flap (Ashley) and Combined Flaps",
        "15 min read",
        [
            "Ashley (1939) devised the palatal flap rotated across the fistula so the suture line rests on buccal bone (OMS Reference, p843).",
            "The flap is pedicled on the greater palatine artery (p842-p843).",
            "Palatal tissue is thicker, very vascular and spares the vestibule, but is less elastic and may kink (p843).",
            "Kruger: V-shaped excision at the lesser curvature reduces folding (p843).",
            "Combined buccal and palatal flaps give two layer closure for large or previously failed defects (p843).",
        ],
        "Mark the artery before you design the flap; losing the pedicle loses the flap.",
        (
            ["Describe the palatal rotation flap for closure of an oroantral fistula."],
            ["Ashley's operation.", "Combined flaps for large oroantral fistula."],
            ["Which artery supplies the palatal flap?", "What is Kruger's modification?"],
        ),
        [
            ("Basis, Advantages and Disadvantages", """(`OMS Reference` [p842-p843])

- Technically slightly more difficult than the buccal flap.
- **Greater palatine arteries** emerge from the greater palatine foramen and run forwards about midway between gingival margin and midline.
- **Ashley (1939):** flap rotated across the fistula so that the suture line rests on **sound bone on the buccal side**.

| Advantages | Disadvantages |
|---|---|
| Thicker than buccal tissue | Less elastic |
| Abundant blood supply, good healing | Large amount of palatal tissue must be mobilized |
| Buccal vestibular height unaffected | Often kinks on rotation, predisposing to venous congestion |
| Adequate mobility and bulk | |

- **Kruger:** V-shaped excision of the lesser curvature of the flap to minimize folding."""),
            ("Ashley's Operation", """(`OMS Reference` [p843])

1. **Local anaesthesia**, also to reduce bleeding.
2. **Excise the fistulous tract:** incision about **2 mm** from the epithelialized edge.
3. **Mark the proposed flap** with **Bonney's blue** ink.
4. **Raise a palatal mucoperiosteal flap**, taking care not to damage the greater palatine artery.
5. **Inspect the sinus**, clear polyps, irrigate with saline or betadine.
6. **Trim the buccal mucoperiosteum** to give bony support to the suture line.
7. **Rotate and advance** the palatal flap to the buccal margin; interrupted sutures.

**Fig. 41.17:** (A) circular excision around the fistula; (B) rotation flap on the greater palatine vessels, dark area showing Kruger's excision; (C) final closure, raw palatal area protected with an **iodoform gauze pack**."""),
            ("Combination of Buccal and Palatal Flaps", """(`OMS Reference` [p843-p844])

- Closing larger defects with a single local flap often fails.
- Mobilizing both flaps gives a **two layered closure**.
- Used only in selected cases or after an earlier failed repair.
- Options: **inversion plus rotational advancement**, or **hinged plus palatal rotational advancement** flaps.
- Double layer closure improves strength and minimizes contraction and infection.

**Fig. 41.18:** (A) hinged buccal flap (a) with palatal rotational advancement flap (b); (B) inversion flap (a) with palatal rotational advancement flap (b); the hatched area is excised to ease rotation."""),
        ],
        [("Which flap when", ["Situation", "Choice"], [["Most fistulae", "Buccal advancement"], ["Preserve vestibule", "Palatal rotation"], ["Large or failed repair", "Combined two layer flaps"]])],
        "an arch with the fistula, the palatal flap outline with greater palatine artery, rotation arrow and raw area.",
        [
            ("Who devised the palatal flap operation?", "Ashley, 1939"),
            ("What is its blood supply?", "Greater palatine artery"),
            ("Where does the artery run?", "Midway between gingival margin and midline of the palate"),
            ("Where should the suture line rest?", "On sound bone on the buccal side"),
            ("Name two advantages over the buccal flap.", "Thicker, more vascular tissue; vestibule height preserved"),
            ("Name two disadvantages.", "Less elastic; kinks with venous congestion"),
            ("What is Kruger's modification?", "V-shaped excision of the lesser curvature"),
            ("How far from the edge is the tract excised?", "About 2 mm"),
            ("What marks the flap?", "Bonney's blue ink"),
            ("How is the raw palate protected?", "Iodoform gauze pack"),
            ("When are combined flaps used?", "Large defects or failed earlier repair"),
            ("Why two layers?", "More strength, less contraction and infection"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "sinus_ch41_caldwell_luc",
        "Caldwell-Luc Operation: Indications, Technique and Aftercare",
        "15 min read",
        [
            "George Caldwell (New York, 1893) and Henri Luc (Paris, 1897): entry through the canine fossa (OMS Reference, p843-p844).",
            "Semilunar buccal vestibular incision from canine to second molar, just above the gingival attachment (p844).",
            "Bony window about the size of the index finger, well away from the root apices (p844).",
            "Protect the infraorbital nerve while raising the flap to the infraorbital ridge (p844).",
            "Pack removed on the 5th day; no nose blowing (p844).",
        ],
        "The window must admit a finger, and must stay clear of the root tips.",
        (
            ["Describe the indications and surgical technique of the Caldwell-Luc operation."],
            ["Caldwell-Luc operation.", "Indications for Caldwell-Luc."],
            ["Which nerve is at risk?", "When is the pack removed?"],
        ),
        [
            ("History", """(`OMS Reference` [p843-p844])

- **George Caldwell in 1893**, from New York, described entry into the maxillary sinus **via the canine fossa with nasal antrostomy**.
- **Henri Luc in 1897**, from Paris, reported the same procedure as his own.
- It was later accepted worldwide as the Caldwell-Luc operation."""),
            ("Indications", """(`OMS Reference` [p844])

1. Removal of root fragments, teeth, foreign body or **antrolith** (stone) from the sinus.
2. Chronic maxillary sinusitis with hyperplastic lining and polypoid degeneration.
3. Removal of cysts or benign growths.
4. Haematoma in the sinus and control of post-traumatic haemorrhage.
5. Zygomaticomaxillary complex fractures involving the orbital floor and anterior wall of the sinus.
6. Removal of impacted canine or impacted third molar.
7. With closure of a chronic oroantral fistula associated with chronic sinusitis."""),
            ("Incision, Flap and Bony Window", """(`OMS Reference` [p844])

- Under **LA with sedation** or under **GA** (preferred).
- **Semilunar incision** in the buccal vestibule from **canine to second molar**, just above the gingival attachment.
- Raise a mucoperiosteal flap with a periosteal elevator up to the **infraorbital ridge**, protecting the **infraorbital nerve**.
- Make a window in the **anterior wall** with chisels, gouges or drills; enlarge in all directions with **rongeurs** to about the size of the **index finger**, so the lining can be palpated.
- Keep the window well away from the apices of the maxillary teeth.

**Fig. 41.19:** (A) intraoral incision; (B) creating the window with a drill; (C) area of perforation for the window; (D) enlarging with rongeur or bur."""),
            ("Inside the Sinus and Closure", """(`OMS Reference` [p844])

- Suck out pus and irrigate with copious saline.
- Inspect and remove root, tooth, gauze, cotton, stone, bone wax and so on.
- Elevate thickened infected lining with **Howarth's** elevator, remove it and send for **histopathology**.
- Profuse bleeding: pack with ribbon gauze soaked in **adrenaline 1:1000** for 1-2 minutes.
- Irrigate again; may pack with **iodoform ribbon gauze**, its end brought out through the nasal antrostomy or a small buccal incision.
- Close with **3-0 silk**."""),
            ("Postoperative Management", """(`OMS Reference` [p844])

- Antibiotics, analgesics and anti-inflammatory drugs for **5 days**.
- Remove the pack on the **5th day**.
- Benzoin tincture inhalation three times a day, followed by nasal drops.
- Do not blow the nose; soft diet; no vigorous gargling."""),
        ],
        [("Drainage routes", ["Route", "Site"], [["Caldwell-Luc", "Canine fossa, intraoral"], ["Intranasal antrostomy", "Inferior meatus"], ["Endoscopic", "Natural ostium or canine fossa"]])],
        "the semilunar vestibular incision from canine to second molar and the bony window above the root apices with the infraorbital foramen.",
        [
            ("Who were Caldwell and Luc?", "Caldwell of New York (1893) and Luc of Paris (1897)"),
            ("Through which area is entry made?", "Canine fossa"),
            ("Describe the incision.", "Semilunar, buccal vestibule, canine to second molar, above the attached gingiva"),
            ("How far up is the flap raised?", "To the infraorbital ridge"),
            ("Which nerve is protected?", "Infraorbital"),
            ("How large is the window?", "About the size of the index finger"),
            ("Name three indications.", "Removal of root or antrolith, chronic polypoid sinusitis, cyst or benign growth"),
            ("Which elevator removes lining?", "Howarth's periosteal elevator"),
            ("What controls profuse bleeding?", "Ribbon gauze with adrenaline 1:1000 for 1-2 minutes"),
            ("What suture closes the wound?", "3-0 silk"),
            ("When is the pack removed?", "5th day"),
            ("Which anaesthesia is preferred?", "General"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 13
    _topic(
        "sinus_ch41_fess",
        "Functional Endoscopic Sinus Surgery: History, Indications, Anand and Panje Types and Technique",
        "15 min read",
        [
            "Purpose of FESS: restore normal mucociliary function of the paranasal sinuses (OMS Reference, p844).",
            "Messerklinger and Wigand described functional endoscopic dissection in English literature in 1978 (p845).",
            "The anterior ethmoid is the key anatomical cause of frequent sinusitis (p845).",
            "Anand and Panje classify FESS into Types I to V (p846).",
            "First step is medial reflection of the middle turbinate, then infundibulectomy and uncinectomy (p846-p847).",
        ],
        "FESS clears the drainage pathway and leaves the lining to recover; Caldwell-Luc removes it.",
        (
            ["Describe functional endoscopic sinus surgery: indications, types and technique."],
            ["FESS.", "Anand and Panje classification.", "Endoscopy of the maxillary sinus."],
            ["What is the aim of FESS?", "What is Type III FESS?"],
        ),
        [
            ("Purpose and Historical Background", """(`OMS Reference` [p844-p845])

> **Functional endoscopic sinus surgery (FESS):** "The purpose of functional endoscopic sinus surgery (FESS) is to restore normal paranasal air sinuses mucociliary function."

| Person | Year | Contribution |
|---|---|---|
| Hirschmann | 1901 | First attempted nasal and sinus endoscopy with a modified cystoscope |
| Mosher | 1912, 1929 | Surgical landmarks for ethmoidal and frontal sinus surgery |
| Van Alyea | 1939 | Detailed anatomy of the ethmoidal sinus |
| Maxwell and Maltz | 1925 | First described endoscopic examination of nasal cavity and antrum; inferior meatal and canine fossa routes |
| Messerklinger and Wigand | 1978 | Independent English descriptions of functional endoscopic dissection of the osteomeatal unit |
| Stamberger and Kennedy | later | Improved the technique using CT and pluridirectional tomograms |"""),
            ("Developments, Indications and Diagnosis", """(`OMS Reference` [p845])

**Four complementary developments**

1. Antibiotics, which opened the way for limited sinus surgery.
2. Proof that the **anterior ethmoid sinus** is the key anatomical cause; infection there spreads to the maxillary and frontal sinuses, and ventilation and drainage restore function.
3. High resolution **CT** for precise localization.
4. Advanced endoscopic instruments.

**Indications**

1. Recurrent sinusitis with osteomeatal stenosis refractory to medical treatment.
2. Chronic hyperplastic sinusitis with obstructive nasal polyps.
3. Chronic sinusitis with mucocele (laterally placed frontal mucoceles are not good candidates).
4. Fungal sinusitis in diabetic or immunocompromised patients.
5. Neoplasms.
6. Orbital cellulitis or abscess unresponsive to medical treatment.

**Relative indications:** (1) CSF leak repair; (2) selected nasofrontal recess or frontal mucoceles; (3) orbital decompression in bilateral exophthalmos; (4) sinus mediated cephalalgia.

**Diagnosis of osteomeatal complex disease** (mucus or polypoid change at the hiatus semilunaris or infundibulum)

| Method | Value |
|---|---|
| Routine sinus radiographs | Little value in early sinusitis |
| Anterior rhinoscopy | Partial examination only |
| Nasal endoscopy | Complete examination of nasal cavity and osteomeatal complex |
| CT | Confirms disease; relatively expensive, needs radiation |"""),
            ("Endoscopy of the Maxillary Sinus", """(`OMS Reference` [p846])

1. **4% cocaine** soaked cotton to the sublabial area over the canine fossa.
2. Inject **1% lignocaine with adrenaline** (printed as "100,000 adrenaline", that is 1:100,000).
3. Small stab incision with a No. 11 or 15 blade; a **5 mm** trocar enters the upper lateral canine fossa.
4. Palpate the orbital rim and keep a finger on it to protect the eye.
5. Rotate trocar and cannula slowly, entering **posteriorly**; examine with a telescope; biopsy through the cannula.
6. No nose blowing for at least a week, to avoid subcutaneous emphysema."""),
            ("Types of FESS: Anand and Panje", """(`OMS Reference` [p846])

Based on extent of sinus disease before surgery and the underlying medical condition.

| Type | Operation | Indications |
|---|---|---|
| I | Nasal endoscopy and uncinectomy, with or without agger nasi cell exenteration | Isolated osteomeatal mucosal thickening; infundibular disease; patent maxillary ostia without membrane thickening or cysts; failed inferior antrostomy with or without irrigation; symptoms after septoplasty or adenoidectomy; anterior agger nasi infection presenting as dacryocystitis or medial fornix erythema |
| II | Endoscopy, uncinectomy, bulla ethmoidectomy, removal of sinus lateralis mucosa, exposure of frontal recess and sinus | Osteomeatal thickening; anterior ethmoid opacification including infundibular obstruction; limited frontal recess disease; failed inferior antrostomy; symptoms after septoplasty or adenoidectomy |
| III | Type II plus maxillary antrostomy through the **natural ostium** | Type II with maxillary sinusitis (thickening or opacification) or stenotic or oedematous ostium |
| IV | Type III plus complete **posterior ethmoidectomy** | Type III with total ethmoid involvement; nasal polyposis with extensive ethmoidal and maxillary disease; failure of medical therapy (e.g. polyps despite steroids and antibiotics); failed type I or II FESS |
| V | Type IV plus **sphenoidectomy** and stripping of mucosa | Type IV with sphenoid sinusitis, pansinusitis and rhinitis |"""),
            ("Surgical Technique", """(`OMS Reference` [p846-p847])

- LA or GA (general endotracheal preferred by some otorhinolaryngologists).
- Supine, **15 degree reverse Trendelenburg**.
- **4% cocaine** pledgets in the middle meatus and along the middle turbinate.
- **1% lignocaine with 1:1000 epinephrine** (as printed) to the greater palatine foramen, and further injection around the middle meatus (uncinate, middle turbinate).

**Extra, not from the source:** 1:1000 is a hundred times stronger than the usual 1:100,000 in local anaesthetic; treat the printed figure with caution.

1. Maxillary endoscopy via canine fossa or maxillary antrostomy; biopsy or remove polyps and cysts.
2. **Reflect the middle turbinate medially** as the initial step.
3. If the septum blocks the view, do a septoplasty or submucous resection first.
4. **Infundibulectomy** with a Freer elevator or sickle knife; feel the uncinate (soft) before the denser pyriform process (hard). Insert just anterior and inferior to the middle turbinate attachment and carry the cut down towards the natural ostium (Kennedy, 1985).
5. This exposes the base of the infundibulum and anterior wall of the bulla ethmoidalis; remove the uncinate with **Blakesley-Wilde** forward biting forceps."""),
        ],
        [("FESS versus Caldwell-Luc", ["Point", "FESS", "Caldwell-Luc"], [["Route", "Nasal endoscope", "Canine fossa"], ["Aim", "Restore mucociliary drainage", "Open inspection and removal"]])],
        "a ladder of Anand and Panje types I to V, each adding one step.",
        [
            ("What is the purpose of FESS?", "Restore normal mucociliary function"),
            ("Who first attempted sinus endoscopy?", "Hirschmann, 1901"),
            ("Who described functional endoscopic dissection in 1978?", "Messerklinger and Wigand"),
            ("Which sinus is the key to recurrent sinusitis?", "Anterior ethmoid"),
            ("Name three indications.", "Refractory recurrent sinusitis, obstructive polyps, mucocele"),
            ("Which investigation shows the osteomeatal complex fully on examination?", "Nasal endoscopy"),
            ("What is Type I?", "Endoscopy and uncinectomy"),
            ("What does Type III add?", "Maxillary antrostomy through the natural ostium"),
            ("What do Types IV and V add?", "Posterior ethmoidectomy; then sphenoidectomy with mucosal stripping"),
            ("What is the patient position?", "Supine, 15 degrees reverse Trendelenburg"),
            ("What is the first surgical step?", "Medial reflection of the middle turbinate"),
            ("Which forceps removes the uncinate?", "Blakesley-Wilde forward biting"),
            ("Why is a finger kept on the orbital rim during puncture?", "To protect the eye"),
        ],
    ),
]
