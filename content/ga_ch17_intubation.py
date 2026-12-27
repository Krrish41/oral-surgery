# -*- coding: utf-8 -*-
"""Chapter 17: Tracheal Intubation for Oral and Maxillofacial Surgery (OMS Reference, PDF pages 273-282)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "ga_ch17_overview",
        "Tracheal Intubation: Definition, Purpose and Indications",
        "10 min read",
        [
            "Tracheal intubation is placement of a specially fabricated tube into the trachea (OMS Reference, p273).",
            "It gives the most reliable oxygenation and ventilation and the greatest protection against regurgitation and aspiration (p273).",
            "Indications: multiple extractions or minor procedures, mentally challenged or very uncooperative, all extensive maxillofacial surgery, children (p273).",
            "Reasons it is mandatory: shared airway, blood and foreign bodies, gastric aspiration, long surgery (p273).",
            "Removal of the tube once ventilatory help is not needed is extubation (p273).",
        ],
        "In oral surgery the airway is shared, so the cuffed tube is the barrier against blood, teeth and fillings.",
        (
            ["Define tracheal intubation. Give its indications and reasons in oral and maxillofacial surgery."],
            ["Indications for tracheal intubation.", "Purpose of the endotracheal tube cuff."],
            ["Define extubation.", "Materials of endotracheal tubes?", "Three instruments used to see the cords?"],
        ),
        [
            ("Definition and Purpose", """(`OMS Reference` [p273])

> **Tracheal intubation:** "Tracheal intubation, usually referred as intubation, is the placement of a specially fabricated tube into the trachea."

- **Materials:** originally latex rubber; now **polyvinyl chloride** or **silicone rubber**, also **wire-reinforced silicone rubber** or **stainless steel**. These are **endotracheal tubes**.
- **Purpose:** a conduit through which a patent airway is maintained, anesthetic drugs, agents or gases are given and ventilation is facilitated; it also prevents asphyxiation or airway obstruction.
- **Best method** of airway management under a wide variety of circumstances: most reliable oxygenation and ventilation, greatest protection against regurgitation and pulmonary aspiration.
- But it needs a great deal of clinical experience, and serious complications may follow even when properly performed."""),
            ("Instruments, Cuff and Extubation", """(`OMS Reference` [p273])

- The vocal cords are identified with a **conventional laryngoscope**, **flexible fiberoptic bronchoscope** or **video laryngoscope** and the tube is passed between them into the trachea.
- A **balloon cuff** just above the far end is then inflated: it secures the tube, prevents leakage of respiratory gases and protects the tracheobronchial tree from stomach acid, blood, secretions and other fluids (**pulmonary aspiration**).
- "Once there is no longer a need for ventilator assistance, the tracheal tube is removed. This is referred as extubation." """),
            ("Indications and Reasons", """(`OMS Reference` [p273])

**Indications**

1. Multiple extractions in one sitting.
2. Multiple minor surgical procedures.
3. Mentally challenged and extremely uncooperative patients.
4. All extensive maxillofacial surgeries.
5. Pediatric age group patients.

**Why intubation is mandatory under GA for these** (airway management and giving gases):

1. The airway is **shared** by the anesthetist and the surgeon.
2. The airway must be protected from aspiration of blood from the operative area and of foreign bodies such as broken teeth and fillings.
3. Chance of regurgitation and aspiration of gastric contents.
4. Surgery lasting long hours."""),
        ],
        [("Intubation and extubation", ["Feature", "Intubation", "Extubation"],
          [["Action", "Tube placed into the trachea", "Tube removed"], ["When", "To secure the airway", "Ventilatory help no longer needed"]])],
        "a sagittal head and neck with a cuffed tube passing through the vocal cords, cuff inflated in the trachea.",
        [
            ("Define tracheal intubation.", "Placement of a specially fabricated tube into the trachea"),
            ("Original tube material?", "Latex rubber"),
            ("Present materials?", "PVC, silicone rubber, wire-reinforced silicone, stainless steel"),
            ("Name three instruments used to see the cords.", "Conventional laryngoscope, fiberoptic bronchoscope, video laryngoscope"),
            ("Where is the cuff?", "Just above the far end of the tube"),
            ("Three jobs of the cuff?", "Secures tube, prevents gas leak, prevents aspiration"),
            ("Define extubation.", "Removal of the tube once ventilator assistance is not needed"),
            ("Why is the airway shared?", "Anesthetist and surgeon work in the same space"),
            ("Foreign bodies that may be aspirated?", "Broken teeth and fillings"),
            ("Age group that is an indication?", "Pediatric"),
            ("Greatest protection given against?", "Regurgitation and pulmonary aspiration"),
            ("What does intubation demand of the operator?", "Great clinical experience"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "ga_ch17_armamentarium",
        "Airway Assessment and Armamentarium for Intubation",
        "10 min read",
        [
            "Assess cardiac and respiratory status, past difficult intubation and aspiration risk (OMS Reference, p273).",
            "Laryngoscope blades for a right-handed person are straight or curved, in four sizes (p273-p274).",
            "Endotracheal tubes are numbered 0 to 11, neonate to adult; plain or cuffed (p274).",
            "Working suction is a must before laryngoscopy (p274).",
            "Check machine and circuits for leaks; give 100% oxygen by tight mask and reservoir bag first (p274).",
        ],
        "Nothing is attempted until suction works, the circuit is leak free and the patient is preoxygenated.",
        (
            ["Describe the armamentarium required for intubation."],
            ["Types of endotracheal tubes.", "Preparation before laryngoscopy."],
            ["Size range of tubes?", "How many blade sizes?", "Oxygen concentration before laryngoscopy?"],
        ),
        [
            ("History and Airway Assessment", """(`OMS Reference` [p273])

- Apart from the airway, assess the patient's **cardiac and respiratory status**.
- Ask about **prior difficulty in intubation**.
- Assess the **potential for aspiration** of gastric contents into the lung."""),
            ("Laryngoscope and Tubes", """(`OMS Reference` [p273-p274])

**Laryngoscope:** needed to visualise the vocal cords. Blades in common use for the right-handed person are **straight** or **curved**, in **four sizes**, chosen by size and age (Figs 13.3 and 13.4, Chapter 13).

**Endotracheal tubes:** different materials; size depends on age; **no. 0 to no. 11**, neonate to adult; **plain or cuffed**. Commonly used: rubber or **Portex** cuffed tubes. Special tubes exist for nasal intubation.

**Cuff:** inflated after insertion to protect against aspiration of gastric contents or blood from the operation site; also prevents air leak.

**Tubes shown (Figs 17.1A-F):** flexometallic (armored) tube; nasal cuffed **north pole** tube; oral plain **south pole** tube; cuffed oral red rubber tube; cuffed oral or nasal PVC disposable tube; Oxford red rubber cuffed tube."""),
            ("Suction and Oxygen", """(`OMS Reference` [p274])

- A **functioning suction** is a must before laryngoscopy; catheters of various diameters available.
- Check the **anesthesia machine and breathing circuits for leaks**.
- Confirm an adequate **oxygen source**.
- Give **100% oxygen** by a tight fitting mask and reservoir bag before any attempt at laryngoscopy or intubation."""),
        ],
        [("Laryngoscope blades and tubes", ["Item", "Types", "Sizes"],
          [["Blades", "Straight, curved", "Four"], ["Tubes", "Plain, cuffed; oral, nasal", "No. 0 to 11"]])],
        "the six tube types of Fig. 17.1 labelled, with a straight and a curved blade beside them.",
        [
            ("Two systems assessed besides airway?", "Cardiac and respiratory"),
            ("Key past history?", "Difficult intubation"),
            ("Laryngoscope is used to see?", "Vocal cords"),
            ("Two blade shapes?", "Straight and curved"),
            ("Number of blade sizes?", "Four"),
            ("Tube number range?", "0 to 11"),
            ("Named cuffed tube?", "Portex"),
            ("North pole tube is?", "Nasal cuffed tube"),
            ("South pole tube is?", "Oral plain tube"),
            ("Armored tube is also called?", "Flexo-metallic"),
            ("Equipment that must function before laryngoscopy?", "Suction"),
            ("Oxygen given before attempt?", "100% by tight mask and reservoir bag"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "ga_ch17_procedure",
        "Induction, Position and Orotracheal or Nasotracheal Intubation",
        "14 min read",
        [
            "Two routes of access: after induction of GA (oral or nasal) or awake (blind oral, blind nasal, retrograde, fiberoptic) (OMS Reference, p274).",
            "Preoxygenate about 3 minutes; sedative hypnotic, opioid, induction agent, then muscle relaxant (p274).",
            "Position: cervical spine flexion 35 degrees, atlanto-occipital extension 15 degrees (p274).",
            "Depth at incisors: about 23 cm in males, 21 cm in females, tip 4 cm above carina; whole attempt within 30 seconds (p275).",
            "Confirm by auscultating both sides of the chest, then tape the tube (p275).",
        ],
        "Too deep goes into a bronchus; too shallow slips out. Listen to both lungs every time.",
        (
            ["Describe the procedure of endotracheal intubation after induction of general anesthesia."],
            ["Position of the head for intubation.", "How is correct tube position confirmed?"],
            ["Tube size for adult men and women?", "Maximum time for an attempt?", "Where does the curved blade tip lie?"],
        ),
        [
            ("Ways of Intubating", """(`OMS Reference` [p274])

1. **After induction of GA** (intravenous or inhalation): (A) oral, orotracheal; (B) nasal, nasotracheal.
2. **Awake intubation:** (A) blind oral; (B) blind nasal; (C) retrograde, rail-road technique; (D) fiberoptic scope."""),
            ("Induction of General Anesthesia", """(`OMS Reference` [p274])

1. Fasted patient (per guidelines) on the table; check vital parameters; start an **IV line**.
2. **Preoxygenate about 3 minutes:** fills the alveoli with 100% oxygen and buys time while paralysed and apneic.
3. **Sedative hypnotic** plus **analgesic (mostly opioid)** to reduce the stress response to laryngoscopy and intubation.
4. **IV induction agent** until consciousness is lost.
5. **IV muscle relaxant** to facilitate laryngoscopy and intubation.
6. **Preoxygenate again** by face mask and bag before inserting the laryngoscope."""),
            ("Position", """(`OMS Reference` [p274])

- Head on a pillow, then extended by gentle traction on the upper teeth.
- Gives **flexion at the cervical spine (35 degrees)** and **extension at the atlanto-occipital joint (15 degrees)**.
- Figs 17.2A-E: normal supine; head extended; head extended with neck flexion; axis of vision; laryngoscopic view. The figure caption words it as extension at the **atlantoaxial** level with flexion of the lower cervical spine."""),
            ("Laryngoscopy and Tube Placement", """(`OMS Reference` [p275])

1. Handle held in the **right hand** (as printed). *Extra, not from the source: the Macintosh laryngoscope is conventionally held in the left hand.*
2. Curved blade tip into the **right corner of the mouth**, along the side of the tongue toward the right tonsillar fossa, so the tongue lies in the recess on the left of the blade.
3. Blade behind the base of the tongue; with the tip in the **vallecula**, tongue and mandible are lifted.
4. Tube **7.0 mm ID** suits most women, **8.0 mm ID** most men.
5. Poor view of glottis: direct the tube anteriorly with a **malleable stylet**, its end at least **1 cm** proximal to the tube end to avoid airway injury.
6. Proximal end of the cuff **just below the vocal cords**; note markings at the incisors: about **23 cm** males, **21 cm** females, tip about **4 cm above the carina**.
7. Too far: **endobronchial intubation**. Not far enough: risk of **accidental extubation**.
8. Inflate the cuff until there is a seal with no audible or palpable leak.
9. The entire attempt should take **no longer than 30 seconds**."""),
            ("Confirmation and Fixation", """(`OMS Reference` [p275])

- Connect to the breathing circuit.
- Confirm tracheal position by **auscultating both lungs** while ventilating (equal air entry).
- Fix with adhesive tape: **oral** tube to the corner of the mouth; **nasal** tube round the nostril and over the bridge of the nose.
- Route depends on the site of surgery. The tip passes beyond the cords under direct vision until the cuff lies just beyond them (Figs 17.3 and 17.4A)."""),
        ],
        [("Orotracheal and nasotracheal intubation", ["Feature", "Orotracheal", "Nasotracheal"],
          [["Route", "Mouth", "Nose"], ["Fixation", "Corner of mouth", "Nostril and bridge of nose"], ["Choice", "By site of surgery", "Most oral surgery procedures"]])],
        "the laryngoscope with curved blade tip in the vallecula lifting tongue and mandible, cords in view.",
        [
            ("Preoxygenation time?", "About 3 minutes"),
            ("Why preoxygenate?", "Buys time during paralysis and apnea"),
            ("Why give an opioid?", "Reduces stress response to laryngoscopy"),
            ("Drug given after consciousness is lost?", "Muscle relaxant"),
            ("Cervical flexion angle?", "35 degrees"),
            ("Atlanto-occipital extension?", "15 degrees"),
            ("Curved blade tip lies in?", "Vallecula"),
            ("Usual tube ID, women and men?", "7.0 mm and 8.0 mm"),
            ("Depth at incisors, male and female?", "23 cm and 21 cm"),
            ("Tip distance from carina?", "4 cm"),
            ("Time limit for an attempt?", "30 seconds"),
            ("How is position confirmed?", "Auscultation of both lungs"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "ga_ch17_submental",
        "Submental Oroendotracheal Intubation",
        "12 min read",
        [
            "A tube is passed through a surgically created opening in the submental region (OMS Reference, p275).",
            "Used in craniomaxillofacial trauma: frees the occlusion and nasal pyramid for simultaneous fracture treatment (p275).",
            "1.5 to 2 cm incision parallel and medial to the inferior border, lateral to anterior digastric; right side preferred (p276).",
            "Pilot balloon is pulled through first, then the tube (p276).",
            "Takes 5 to 10 minutes with minimal blood loss (p276).",
        ],
        "It avoids switching the tube between nose and mouth when both must be accessible.",
        (
            ["Describe the technique of submental intubation."],
            ["Indications and advantages of submental intubation.", "Complications of submental intubation."],
            ["Incision length?", "Which side is preferred?", "Muscle pierced in the tunnel?"],
        ),
        [
            ("Why It Is Needed", """(`OMS Reference` [p275])

> **Submental intubation:** "Submental intubation is a procedure in which endotracheal tube is passed through a surgically created opening in submental region."
>
> **Submento-oroendotracheal intubation:** "Submento-oroendotracheal intubation is an alternate technique of airway management in patients with craniofacial maxillary trauma" (Fig. 17.4B).

- Surgeon and anesthesiologist share the same limited space.
- Intraoperative assessment of **occlusion** and **maxillomandibular fixation** is often needed for exact reduction of facial fractures; conventional oral intubation does not allow it.
- Most oral surgery is done with a nasotracheal tube; where both nose and mouth are needed, the tube would have to be shifted from nose to mouth or back during surgery.
- **Advantage:** free access to the dental occlusion and nasal pyramid, so all facial fractures are treated together without tube interference or switching."""),
            ("Technique", """(`OMS Reference` [p276])

1. Orotracheal intubation with a **reinforced (flexometallic)** tube under standard GA.
2. Give **100% oxygen** to buy time for submental tunnelling.
3. Extraoral incision of **1.5 to 2 cm**, submental, parallel and medial to the inferior border of the mandible, **lateral to the anterior belly of digastric** (Fig. 17.4B-I). **Right side** preferred: better view of the tube by direct laryngoscopy.
4. Blunt dissection with artery forceps through subcutaneous layers, **mylohyoid**, submucosa and mucosa. The intraoral opening is **lateral to the submandibular and sublingual ducts**: the **submental tunnel**.
5. Briefly disconnect the circuit and remove the tube connector.
6. Gently pull the **pilot balloon, then the tube**, out through the tunnel, stabilising the tube intraorally by hand or **Magill forceps**.
7. Reattach connector and circuit; check **bilateral air entry**.
8. Note the tube marking at the **submental skin exit** (to check position during surgery) and fix with a suture.
9. Intraorally the tube lies in the **sublingual sulcus**, between tongue and mandible, away from the field; allows intraoperative maxillomandibular fixation.

Usually takes **5 to 10 minutes** with minimal blood loss. No additional problems are usual in passing the tube through the floor of the mouth."""),
            ("Closure and Complications", """(`OMS Reference` [p276-p277])

**At the end:** convert back to orotracheal intubation, or pull the reinforced tube out through the tunnel. Close the submental skin not too tightly with interrupted sutures. The intraoral wound heals secondarily, but closing it with **3-0 or 4-0 interrupted coated vicryl** is advisable.

**Complications** (relatively rare, avoidable with meticulous technique): damage to the cuff or balloon; submental wound infection; abscess of the floor of the mouth; salivary fistula; mucocele; hypertrophic scarring."""),
        ],
        [("Nasotracheal and submental intubation", ["Feature", "Nasotracheal", "Submental"],
          [["Exit", "Nose", "Submental opening"], ["Occlusion", "Free", "Free"], ["Nasal pyramid", "Occupied by tube", "Free"]])],
        "a submental view showing the incision, the tunnel through mylohyoid and the tube in the sublingual sulcus.",
        [
            ("Define submental intubation.", "Tube passed through a surgically created submental opening"),
            ("Main indication?", "Craniomaxillofacial trauma"),
            ("Tube type used?", "Reinforced flexometallic"),
            ("Incision length?", "1.5 to 2 cm"),
            ("Relation to digastric?", "Lateral to the anterior belly"),
            ("Preferred side?", "Right"),
            ("Muscle traversed?", "Mylohyoid"),
            ("What is pulled out first?", "Pilot balloon"),
            ("Where does the tube lie intraorally?", "Sublingual sulcus"),
            ("Time taken?", "5 to 10 minutes"),
            ("Suture for intraoral wound?", "3-0 or 4-0 coated vicryl"),
            ("Two complications involving salivary tissue?", "Salivary fistula and mucocele"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "ga_ch17_retromolar",
        "Retromolar Intubation",
        "6 min read",
        [
            "Avoids the invasiveness and complications of submental intubation in selected cases (OMS Reference, p277).",
            "For when nasotracheal intubation is contraindicated and teeth must be occluded for temporary intermaxillary fixation (p277).",
            "Flexometallic tube lies behind the last erupted teeth (p277).",
            "Fixed to first or second molar in figure of eight fashion (p277).",
            "Space can be created in some adults by removing nonfunctional third molars (p277).",
        ],
        "A non-surgical way to keep an oral tube and still close the teeth together.",
        (
            ["Write a note on retromolar intubation."],
            ["Retromolar space and its use in airway management."],
            ["Define retromolar space.", "How is the tube stabilised?", "Which procedures can it replace?"],
        ),
        [
            ("Indication and Space", """(`OMS Reference` [p277])

> **Retromolar space:** "The retromolar space is the space behind the last erupted upper and lower molar teeth" (source wording in parentheses).

- Used in selected cases to avoid the invasive nature and complications of submental intubation.
- A modified way of stabilising the **orotracheal** tube when **nasoendotracheal intubation is contraindicated** and the teeth must be brought into occlusion for **temporary intermaxillary fixation with wires** perioperatively.
- It was first demonstrated that there is sufficient space in the retromolar region for the tube in **children and certain adults**."""),
            ("Technique and Value", """(`OMS Reference` [p277])

- The **flexometallic** tube is placed in the retromolar space behind the last erupted teeth (Fig. 17.4C).
- Stabilised by fixation to the **first or second molar** in **figure of eight** fashion.
- In some adults the space can be created by extracting **nonfunctional third molars**.
- Intermaxillary fixation is possible with the tube exiting through the retromolar space; occlusion is achieved without hindrance.
- May replace more invasive techniques such as **tracheostomy** and **submental intubation** in some cases."""),
        ],
        [("Submental and retromolar intubation", ["Feature", "Submental", "Retromolar"],
          [["Invasive", "Yes, incision and tunnel", "No incision"], ["Tube", "Flexometallic", "Flexometallic"], ["Fixation", "Skin suture", "First or second molar"]])],
        "an occlusal view with the tube curving behind the last molar and a figure of eight tie to the molar.",
        [
            ("Define retromolar space.", "Space behind the last erupted upper and lower molars"),
            ("Why choose retromolar over submental?", "Less invasive"),
            ("Tube route replaced when contraindicated?", "Nasal"),
            ("Purpose of occlusion?", "Temporary intermaxillary fixation"),
            ("Tube type?", "Flexometallic"),
            ("Teeth used for fixation?", "First or second molar"),
            ("Pattern of fixation?", "Figure of eight"),
            ("Who has sufficient space?", "Children and certain adults"),
            ("How to create space?", "Extract nonfunctional third molars"),
            ("Two invasive procedures it may replace?", "Tracheostomy and submental intubation"),
            ("Is intermaxillary fixation possible?", "Yes"),
            ("Parent technique it modifies?", "Orotracheal intubation"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "ga_ch17_awake",
        "Awake Intubation, Sedation and Airway Preparation",
        "10 min read",
        [
            "Indicated when mouth opening is restricted or the larynx cannot be visualised (OMS Reference, p277).",
            "Examples: TMJ ankylosis, large oral cysts or tumors, marked mandibular hypoplasia, post burn or trauma deformity (p277).",
            "Sedation: benzodiazepines, fentanyl or propofol infusion, never deep; keep spontaneous breathing (p277).",
            "Antisialagogue: atropine or glycopyrrolate (p277).",
            "Topical lignocaine 4 to 10%, cricothyroid puncture and nerve blocks (p277).",
        ],
        "If a difficult airway is expected, the patient must keep breathing until the tube is confirmed.",
        (
            ["Describe awake intubation: indications, sedation and airway preparation."],
            ["Airway anesthesia for awake intubation.", "Indications of awake intubation."],
            ["Antisialagogues used?", "Three nerve blocks?", "Why avoid deep sedation?"],
        ),
        [
            ("Indications and Explanation", """(`OMS Reference` [p277])

Indicated where mouth opening is restricted or anatomical deformity prevents seeing the larynx:

- Temporomandibular joint (**TMJ**) **ankylosis**.
- Large **oral cysts or tumors**.
- Marked **hypoplasia of the mandible**.
- **Facial deformity** after burns or trauma.

Explain the process and its necessity beforehand to gain maximum cooperation."""),
            ("Sedation", """(`OMS Reference` [p277])

- **Benzodiazepines** (diazepam, midazolam), short acting narcotic **fentanyl**, or **propofol infusion**.
- **Avoid deep sedation:** cooperation is mandatory.
- With anticipated airway difficulty, keep **spontaneous breathing** until the airway is secured and the tube position confirmed."""),
            ("Airway Preparation", """(`OMS Reference` [p277-p278])

Optimum preparation is the key to success; control of secretions is of utmost importance (clear field and patient cooperation). The same preparation applies to **all** types of awake intubation.

**Antisialagogue:** **atropine** or **glycopyrrolate**; less secretion makes the topical anesthetic more effective.

**Topical anesthesia (necessary):**

- **Lignocaine 4 to 10%**, spray or viscous gel.
- **Nasal mucosa:** ribbon gauze soaked in LA solution, or lignocaine lubricant jelly, packed in.
- **Oropharynx and larynx:** gargles, spray, lozenges, ultrasonic nebulizer.
- **Tracheal mucosa:** cricothyroid puncture.

**Regional nerve blocks:** **maxillary**, **glossopharyngeal** and **superior laryngeal**."""),
        ],
        [("Intubation asleep and awake", ["Feature", "After induction", "Awake"],
          [["Consciousness", "Lost", "Kept, light sedation"], ["Breathing", "Apneic with relaxant", "Spontaneous"], ["Chosen for", "Routine airway", "Difficult airway"]])],
        "the airway with each anesthetised zone labelled: nose, pharynx and larynx, trachea by cricothyroid puncture.",
        [
            ("Indication of awake intubation?", "Restricted mouth opening or unviewable larynx"),
            ("Joint disorder that indicates it?", "TMJ ankylosis"),
            ("Jaw anomaly that indicates it?", "Mandibular hypoplasia"),
            ("Two benzodiazepines used?", "Diazepam and midazolam"),
            ("Narcotic used?", "Fentanyl"),
            ("Infusion used?", "Propofol"),
            ("Why avoid deep sedation?", "Cooperation and spontaneous breathing needed"),
            ("Two antisialagogues?", "Atropine and glycopyrrolate"),
            ("Lignocaine strength for airway?", "4 to 10%"),
            ("How is tracheal mucosa anesthetised?", "Cricothyroid puncture"),
            ("Three nerve blocks?", "Maxillary, glossopharyngeal, superior laryngeal"),
            ("Key to successful awake intubation?", "Optimum airway preparation"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "ga_ch17_blind_fiberoptic",
        "Blind Nasal, Retrograde and Fiberoptic Intubation",
        "14 min read",
        [
            "Blind nasal intubation is guided by breath sounds, ideally with spontaneous breathing (OMS Reference, p278).",
            "Its problems: nasal bleeding and a false passage in the posterior pharyngeal wall (p278).",
            "Retrograde (rail-road) intubation needs access to the cricothyroid membrane (p278).",
            "Fiberoptic intubation is the new gold standard awake technique; only one with the tube inserted under vision (p278).",
            "Fiberoptic landmarks: epiglottis, tracheal rings, carina (p278).",
        ],
        "Blind intubation is easier to describe than to perform.",
        (
            ["Describe the techniques of awake intubation."],
            ["Blind nasotracheal intubation.", "Retrograde intubation.", "Fiberoptic intubation."],
            ["Gold standard for awake intubation?", "Third landmark in fiberoptic intubation?", "Key guide in blind intubation?"],
        ),
        [
            ("Blind Nasotracheal Intubation", """(`OMS Reference` [p278])

- Gently, preferably with the patient **breathing spontaneously**; explain the whole procedure. May be done awake or asleep, without seeing the larynx.
- "Blind intubation is easier to describe than to perform."
- Once the tube is in the nasopharynx, **monitoring breath sounds** is the key.
- Advance at **each inspiratory effort** while listening.
- If sounds are lost or reduced, **withdraw** to the point of maximum sound, **turn slightly** and readvance with inspiration.
- **Success:** continuous distant breath sounds, some resistance through the vocal cords, patient coughing.
- **Problems:** nasal bleeding; false route in the posterior pharyngeal wall."""),
            ("Retrograde Method (Rail-road)", """(`OMS Reference` [p278])

Where the **cricothyroid membrane** is accessible, the retrograde method in the conscious or sedated patient, using **catheters or wires**, may give a simple solution whenever intubation is difficult (Figs 17.5, 17.6)."""),
            ("Retrograde Nasal Intubation: Steps in Figures", """(`OMS Reference` [p279-p280], Figs 17.6A-R)

1. Inspect patency of the nostril (A).
2. Pack the nostril with roller gauze soaked in **LA with adrenaline** (B).
3. LA viscous solution to the pharynx (C).
4. **Transtracheal LA** through cricothyroid puncture (D).
5. Infant feeding tube through the nostril (E); brought out of the mouth by the patient pushing it with the tongue (F).
6. Small incision over the cricothyroid membrane (G).
7. **16 gauge Tuohy needle** with stylet into the trachea (H, I; printed "Touchy's").
8. **Epidural catheter** through the needle, securing the needle at entry (J).
9. Catheter emerges from the mouth through the membrane, trachea and laryngeal aperture (K; caption says cricoid membrane).
10. Thread it through the eye into the lumen of the infant tube (L) and bring it out through the nostril (M).
11. **Rail-road** the endotracheal tube over the catheter (N, O): hold the catheter **taut** until the tube reaches the cricothyroid membrane level, then **loosely**.
12. Confirm tube placement and monitor (P); recovery room (Q).
13. Extubate but **keep the epidural catheter in situ** for any emergency in immediate recovery (R)."""),
            ("Fiberoptic Intubation", """(`OMS Reference` [p278])

"This is the new gold standard technique of awake intubation." Either conventional rail-roading over the fiberoptic scope, or a guidewire through the suction channel to rail-road the tube. **Greatest advantage:** the only awake method in which the tube is inserted **directly under vision** (Fig. 17.7A, B).

**Basic steps**

1. Keep the insertion cord straight and taut; no loop.
2. Oxygenate by any possible route.
3. Push the scope very slowly and gently into the oropharynx, oral or nasal.
4. First landmark: **epiglottis**.
5. Advance to the laryngeal opening.
6. Second landmark: **trachea**, by its cartilage rings.
7. Advance to the third landmark: **tracheal bifurcation (carina)**.
8. Advance the endotracheal tube with a **gentle rotation**.
9. Remove the scope; verify position, fix the tube, connect the circuit."""),
        ],
        [("Three awake techniques", ["Feature", "Blind nasal", "Retrograde", "Fiberoptic"],
          [["Guide", "Breath sounds", "Catheter or wire from below", "Direct vision"],
           ["Needs", "Spontaneous breathing preferred", "Cricothyroid access", "Fiberoptic scope"],
           ["Risk or merit", "Bleeding, false passage", "Invasive puncture", "Gold standard"]])],
        "a retrograde sketch: needle in cricothyroid membrane, catheter upward out of the mouth, tube railroaded over it.",
        [
            ("Key monitor in blind nasal intubation?", "Breath sounds"),
            ("When is the tube advanced?", "At each inspiratory effort"),
            ("Sounds lost: what next?", "Withdraw to maximum sound, rotate, readvance"),
            ("Sign of passing the cords?", "Resistance and coughing"),
            ("Two problems of blind nasal?", "Nasal bleeding and false passage"),
            ("Retrograde needs access to?", "Cricothyroid membrane"),
            ("Needle used in the figures?", "16 gauge Tuohy"),
            ("Catheter used to rail-road?", "Epidural catheter"),
            ("Gold standard of awake intubation?", "Fiberoptic intubation"),
            ("Its greatest advantage?", "Tube passed under direct vision"),
            ("Three landmarks?", "Epiglottis, tracheal rings, carina"),
            ("How is the tube advanced over the scope?", "With gentle rotation"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "ga_ch17_injuries",
        "Trauma and Graded Complications of Laryngoscopy and Intubation",
        "12 min read",
        [
            "Direct trauma: lips, tongue, teeth, pharynx, submucosal bleeding and vocal cords; turbinates and epistaxis with nasal tubes (OMS Reference, p280).",
            "Dental complications are quoted as 1 in 1000 (p281).",
            "Unrecognised esophageal intubation causes death from cerebral and cardiac anoxia (p281).",
            "Table 17.1 grades complications from minor to life threatening and permanent (p281).",
            "Pyriform fossa tear can give surgical emphysema and tension pneumothorax on mask ventilation (p281).",
        ],
        "Most injuries are minor, but an unseen tube in the esophagus kills.",
        (
            ["Enumerate the complications of laryngoscopy and tracheal intubation."],
            ["Dental and soft tissue injuries during intubation.", "Esophageal intubation."],
            ["Incidence of dental complications?", "Cause of death in esophageal intubation?", "Source of severe nasal bleeding?"],
        ),
        [
            ("Direct Trauma", """(`OMS Reference` [p280-p281])

- Bruised or lacerated **lips and tongue**; **chipped teeth**, inadvertent **extraction** or **luxation**; lacerations of the pharynx; submucosal hemorrhage; tears of the **vocal cords**.
- **Nasal intubation:** trauma to the turbinates then **epistaxis**; careful suction and packing of the nostrils if needed.
- Dental complications of tracheal intubation: quoted as **1 in 1000**.
- **Careless head movement:** cervical spine fracture or luxation with cord compression or section.
- Nasal route hemorrhage: extensive bleeding **needing transfusion** may follow damage to the **middle turbinate**; gentle, patient manipulation prevents it.
- **Eye:** cornea rubbed by the operator's hand or laryngoscope handle (ointment and cover with tape).
- **Pyriform fossa** mucosal tear: surgical emphysema of neck and mediastinum, and **tension pneumothorax** when ventilated by mask."""),
            ("Table 17.1: Laryngoscopy and Intubation", """(`OMS Reference` [p281], Table 17.1)

| Grade as headed in the table | Complications |
|---|---|
| Minor, short duration | Sore throat; lacerations of lips, gums, tongue, oral mucosa; laceration of other upper airway structures; chipped, fractured or dislodged teeth; eye trauma from laryngoscope; nasal injury |
| Other potentially more serious | Accelerated or irregular heartbeat; high blood pressure, tachycardia; hypoxia, hypercarbia; raised intracranial and intraocular pressure; bronchospasm |
| More serious | Laryngospasm; perforation of trachea or esophagus; pharyngeal damage |
| More serious (second block) | Retropharyngeal dissection; pulmonary aspiration of gastric contents or foreign bodies; fracture or dislocation of cervical spine, TMJ or arytenoid cartilages; decreased oxygen, raised arterial carbon dioxide; vocal cord weakness; surgical emphysema of neck and mediastinum |
| Nasotracheal | Dislodgement of adenoids; potentially severe nasal bleeding |"""),
            ("Table 17.1 Continued: Life Threatening and Permanent", """(`OMS Reference` [p281])

**Unintentional, unrecognised esophageal intubation:** "Death will ensue from cerebral and cardiac anoxia".

**Immediately life threatening:**

- Laryngospasm and negative pressure pulmonary edema (fluid in the lungs).
- Aspiration; unrecognised esophageal intubation.
- Accidental disconnection or dislodgement of the tracheal tube.

**Severe, long lasting or permanent:** vocal cord damage; nerve injury; esophageal perforation; retropharyngeal abscess."""),
        ],
        [("Oral and nasal intubation injuries", ["Feature", "Oral route", "Nasal route"],
          [["Typical injury", "Lips, tongue, teeth", "Turbinates, adenoids"], ["Bleeding", "Submucosal", "Epistaxis, may need transfusion"],
           ["Late infection", "Along tube route", "Sinusitis, retropharyngeal abscess"]])],
        "a severity ladder: minor, potentially serious, more serious, life threatening, permanent.",
        [
            ("Incidence of dental complications?", "1 in 1000"),
            ("Injury to teeth?", "Chipping, luxation, inadvertent extraction"),
            ("Turbinate at risk of severe bleeding?", "Middle turbinate"),
            ("Management of epistaxis?", "Suction and nasal packing"),
            ("Eye protection?", "Ointment and tape"),
            ("Tear causing surgical emphysema?", "Pyriform fossa mucosa"),
            ("Spine injury from careless movement?", "Cervical spine fracture or luxation"),
            ("Esophageal intubation unrecognised leads to?", "Death from cerebral and cardiac anoxia"),
            ("Pressures raised by laryngoscopy?", "Intracranial, intraocular, blood pressure"),
            ("Lymphoid tissue dislodged by nasal tube?", "Adenoids"),
            ("Cartilage that may be dislocated?", "Arytenoid"),
            ("A permanent complication of the throat space?", "Retropharyngeal abscess"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "ga_ch17_timing",
        "Complications by Phase: Tube Position, Extubation and Recovery",
        "12 min read",
        [
            "Malposition: esophageal, endobronchial, cuff displaced or in larynx, unintended extubation (OMS Reference, p278).",
            "During intubation: obstruction by biting, kinking or blockage; tracheal or bronchial rupture; tube fire in laser surgery (p282).",
            "Early recovery (0 to 24 hours): laryngospasm, negative pressure edema, sore throat, edema, hoarseness, cord paralysis (p279).",
            "Intermediate (24 to 72 hours): infection (p279).",
            "Late (beyond 72 hours): ulcer, granuloma, polyp, synechia, webs, fibrosis, tracheal stenosis (p280).",
        ],
        "Order the answer by time: at intubation, at extubation, early, intermediate, late.",
        (
            ["Classify the complications of endotracheal intubation and describe them."],
            ["Complications following extubation.", "Causes of obstruction of an endotracheal tube."],
            ["Late complications of intubation?", "Commonest benign sequel?", "In whom is glottic edema commoner?"],
        ),
        [
            ("Malposition and Malfunction", """(`OMS Reference` [p278, p282])

**Malposition:** accidental esophageal intubation; endobronchial intubation; displacement of the tracheal cuff; misplacement of the tube; bronchial intubation; laryngeal cuff position; unintentional extubation or displacement.

**Malfunction:** cuff perforation while in situ; obstruction of the tube (outside the tube by the tube itself, or within the tube); fire or explosion; aspiration of stomach contents.

- Esophageal intubation is potentially hazardous if **undetected**; a tube in one main bronchus prevents air exchange on the other side.
- Aspiration risk is particularly high with a **full stomach**, poorly functioning **cardiac sphincter** or **loss of protective reflexes**."""),
            ("During Intubation", """(`OMS Reference` [p282])

- **Obstruction of the tube:** biting in light planes or just before extubation; **kinking** (very common with recycled tubes); lumen blocked by blood clot, tissue, dried secretions, dried lubricant, foreign bodies.
- **Rupture of trachea or bronchus:** sharply bevelled tubes or sharp stylets, cuff overinflation, excessive force, repeated attempts.
- **Ignition of the tube** in laser surgery."""),
            ("At Extubation and During Recovery", """(`OMS Reference` [p279-p280])

| Phase | Complications |
|---|---|
| At extubation | Difficult or impossible extubation; tracheal collapse; airway obstruction; aspiration of stomach contents |
| Early, 0 to 24 h | Laryngospasm; negative pressure pulmonary edema; sore throat; nerve damage; glottic, supraglottic, subglottic or tracheal edema or stenosis; retroarytenoid edema; hoarseness and voice change (cord granuloma or paralysis); vocal cord paralysis |
| Intermediate, 24 to 72 h | Infection |
| Late, 72 h and beyond | Laryngeal ulcer, granuloma, polyp; synechia of vocal cords, laryngotracheal membranes and webs; laryngeal fibrosis; tracheal stenosis; stricture of nostrils; mouth and pharyngeal damage; associated non-airway damage |"""),
            ("Following Intubation", """(`OMS Reference` [p281-p282])

- **Nasal intubation** trauma to the nasopharynx may lead to **retropharyngeal abscess** or **mediastinitis**.

1. **Sore throat:** common and benign. **Hypoglossal nerve** may be damaged by laryngoscope blade pressure.
2. **Glottic edema:** supraglottic, retroarytenoid and subglottic; commoner in **children**.
3. **Hoarseness:** quite common; vocal cord paralysis is not.
4. **Infection:** anywhere along the tube route; nasotracheal intubation can be followed by **sinusitis**; treat from local mouthwashes to parenteral antibiotics by severity.
5. **Laryngeal polyp:** from granulation tissue; low incidence; **not** related to tube type, route or duration.
6. Synechia of cords, laryngotracheal membranes and webs, laryngeal fibrosis, tracheal stenosis, stricture of nostril."""),
        ],
        [("Recovery phases", ["Phase", "Time", "Typical problem"],
          [["Early", "0 to 24 h", "Laryngospasm, sore throat, edema"], ["Intermediate", "24 to 72 h", "Infection"], ["Late", "Beyond 72 h", "Granuloma, webs, stenosis"]])],
        "a timeline with four bands: extubation, 0 to 24 h, 24 to 72 h, beyond 72 h.",
        [
            ("Early recovery window?", "0 to 24 hours"),
            ("Intermediate phase complication?", "Infection"),
            ("Late phase begins after?", "72 hours"),
            ("Name a late tracheal complication.", "Tracheal stenosis"),
            ("Commonest benign sequel?", "Sore throat"),
            ("Nerve damaged by blade pressure?", "Hypoglossal"),
            ("Glottic edema is commoner in?", "Children"),
            ("Sinus infection follows which route?", "Nasotracheal"),
            ("Does polyp depend on duration?", "No"),
            ("Why does the tube block in light planes?", "Patient bites it"),
            ("Fire hazard occurs in?", "Laser surgery"),
            ("Cause of tracheal rupture?", "Sharp tube or stylet, overinflated cuff, force"),
        ],
    ),
]
