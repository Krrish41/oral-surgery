# -*- coding: utf-8 -*-
"""Chapter 13: Anesthetic Equipment, part A (OMS Reference, PDF pages 235-241)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS_A = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "ga_ch13_machine",
        "Anesthetic Equipment Groups and the Anesthesia Machine",
        "10 min read",
        [
            "Four groups: anesthetic and resuscitation, monitoring, oxygen delivery, IV infusion equipment (OMS Reference, p235).",
            "The machine delivers a set mixture of gases and vapours with oxygen or air (p235).",
            "Flow meters and vaporizers are gas or agent specific (p235).",
            "The most dangerous hazard is delivery of a hypoxic gas mixture (p235-p236).",
            "Anyone working under local anesthesia should know this equipment because it is also used for resuscitation (p235).",
        ],
        "An empty oxygen cylinder with the other gases still flowing is the classic route to hypoxic brain damage.",
        (
            ["Describe the anesthesia machine, its parts and hazards."],
            ["Anesthesia machine.", "Hypoxic gas mixture."],
            ["Four groups of anesthetic equipment?", "What is a vaporizer?", "What is the oxygen flush for?"],
        ),
        [
            ("Why the Equipment Matters", """(`OMS Reference` [p235])

- Patients have been lost through mechanical fault, unrecognized snags, improper handling, misuse or poor understanding of the physics.
- The anesthesiologist needs thorough knowledge of the equipment to continue safely when it fails.
- Most of it is also **resuscitation** equipment, so anyone treating patients under LA should know the basics."""),
            ("Four Groups", """(`OMS Reference` [p235])

1. Anesthetic and resuscitation
2. Monitoring
3. Oxygen delivery
4. Intravenous infusion equipment"""),
            ("Anesthesia Machine", """(`OMS Reference` [p235])

> **Anesthesia machine:** "Anesthesia machine is an equipment, by which the operator can deliver a desired concentration of a mixture of anesthetic agents (gases as well as liquids) in an inhalational (gaseous) form with oxygen and/or air, which serves as a vehicle to carry this mixture to its outlet (Figs 13.1A and B)."

**Simplest form:** a metal frame taking central pipelines and cylinders (oxygen, nitrous oxide, air), flow meters, vaporizers, an **oxygen flush** (emergency oxygen knob), a working platform and a top tray for monitors.

- Newer machines are **continuous flow** (for example the Boyle machine) with a flow meter for each gas.
- **Vaporizers** set the output concentration of liquid agents such as halothane and isoflurane (ether and Trilene in older models).
- Flow meters and vaporizers are **specific** to one gas or agent; they are the most precise and expensive parts."""),
            ("Hypoxic Mixture Hazard", """(`OMS Reference` [p235-p236])

- "Most dangerous hazard", fortunately rare: a gas mixture with **less oxygen than air**, for example when the oxygen cylinder is running out.
- Leads to hypoxic brain damage, coma, cardiac arrest and death.
- Newer machines give an auditory or visual **alarm**."""),
            ("Newer Machines", """(`OMS Reference` [p236])

Computer based integrated systems with controls, displays and alarms, incorporating ventilators and vigilance aids: airway pressure monitor, respirometer, respiratory gas monitor, pulse oximeter, ECG and automatic BP monitor."""),
        ],
        [("Flow meter versus vaporizer", ["Feature", "Flow meter", "Vaporizer"],
          [["Handles", "Gases", "Liquid anesthetics"], ["Sets", "Flow", "Output concentration"]])],
        "a block diagram: cylinders and pipeline, flow meters, vaporizer, breathing system, patient, with the oxygen flush bypass.",
        [
            ("Four equipment groups?", "Anesthetic and resuscitation, monitoring, oxygen delivery, IV infusion"),
            ("What carries the anesthetic mixture?", "Oxygen and or air"),
            ("Type of newer machines?", "Continuous flow"),
            ("Example of continuous flow machine?", "Boyle machine"),
            ("Function of vaporizer?", "Sets concentration of liquid agents"),
            ("Older agents in vaporizers?", "Ether and Trilene"),
            ("Can a vaporizer take another agent?", "No, it is agent specific"),
            ("Emergency knob?", "Oxygen flush"),
            ("Most dangerous hazard?", "Hypoxic gas mixture"),
            ("Define hypoxic mixture.", "Oxygen percentage less than that of air"),
            ("Safety device?", "Audible or visual alarm"),
            ("Outcome if missed?", "Hypoxic brain damage, arrest, death"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "ga_ch13_breathing_system",
        "Breathing Systems (Circuits) and Valves",
        "10 min read",
        [
            "A breathing system carries the mixture to the patient and allows breathing to be watched and controlled (OMS Reference, p236).",
            "Essentials: reservoir bag of 1.5 to 2 L, 1 m corrugated tube, expiratory valve (p236).",
            "Magill has single tubing, Bain is coaxial, the closed circuit has two tubes (p237).",
            "Closed systems are economical, conserve heat and moisture and cause almost no pollution (p237).",
            "A nonrebreathing valve allows long controlled breathing without carbon dioxide rise (p236).",
        ],
        "Watch the reservoir bag: its excursions are your visual monitor of breathing.",
        (
            ["Describe anesthetic breathing systems and their classification."],
            ["Components of a breathing system.", "Closed circuit.", "Nonrebreathing valve."],
            ["Capacity of the reservoir bag?", "Which system is coaxial?", "How is theatre pollution reduced?"],
        ),
        [
            ("Definition and Components", """(`OMS Reference` [p236])

> **Breathing system:** "Breathing system is an assembly of equipment that not only carries anesthetic mixture from the outlet of anesthesia machine to the patient, but also allows to monitor and control patient's breathing (Fig. 13.1A)."

1. Bag mount with a **reservoir bag** (1.5 to 2 L)
2. Long (**1 metre**) corrugated rubber or plastic breathing tube or tubes
3. **Expiratory valve** (spring loaded or nonrebreathing), joined to a mask or endotracheal tube"""),
            ("How It Works", """(`OMS Reference` [p236])

- Inflation and deflation of the bag shows whether breathing is adequate and lets the anesthetist **assist or control** it.
- Corrugated tubing is flexible and resists kinking; plastic is light and drags less.
- **Spring loaded valve** (for example Heidbrink) or **nonrebreathing valve** (on Ambu, Laerdal, Penlon resuscitation bags).
- The nonrebreathing valve allows control for longer without raising inspired or arterial CO2, with smooth change between spontaneous and controlled breathing."""),
            ("Classification", """(`OMS Reference` [p237])

| By build | Example |
|---|---|
| Single corrugated tube | Magill system |
| Coaxial, one tube within another | Bain system |
| Double, inspiratory and expiratory | Closed circuit |

| By handling of exhaled gas | Example |
|---|---|
| All vented to atmosphere | Magill with nonrebreathing valve |
| Minimal or partial rebreathing | Magill with Heidbrink valve, or Bain |
| Rebreathed after CO2 removal | Circle or CO2 absorber (closed system) |

Systems may also be reusable or disposable."""),
            ("Open versus Closed", """(`OMS Reference` [p237])

- **Open:** less economical, more heat and moisture loss, more theatre pollution (reduced by a **scavenging system**).
- **Closed:** economical (low flows), less heat and moisture loss, pollution almost nil."""),
        ],
        [("Open versus closed system", ["Feature", "Open", "Closed"],
          [["Gas use", "High", "Low flow"], ["Heat and moisture loss", "More", "Less"], ["Pollution", "More", "Almost nil"]])],
        "a circle system with reservoir bag, inspiratory and expiratory limbs, carbon dioxide absorber and patient.",
        [
            ("Reservoir bag capacity?", "1.5 to 2 litres"),
            ("Length of breathing tube?", "1 metre"),
            ("Why corrugated?", "Flexible and resists kinking"),
            ("Spring loaded valve example?", "Heidbrink"),
            ("Where is a nonrebreathing valve seen?", "Resuscitation bags"),
            ("Single tube system?", "Magill"),
            ("Coaxial system?", "Bain"),
            ("System that removes CO2?", "Closed or circle absorber"),
            ("Advantage of closed system on cost?", "Low flow of gases"),
            ("Disadvantage of open system on patient?", "Heat and moisture loss"),
            ("Theatre pollution control?", "Scavenging system"),
            ("Visual monitor of breathing?", "Reservoir bag excursions"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "ga_ch13_mask_laryngoscope",
        "Anesthetic Masks, Laryngoscope and Direct Laryngoscopy",
        "13 min read",
        [
            "Mask gives gases without any invasive apparatus; nasal masks are used for conservative dentistry in the dental chair (OMS Reference, p237).",
            "Mask parts: connector, body, edge or seal; sizes 1 to 5 (p237).",
            "Laryngoscope: handle with two 1.5 volt batteries and detachable blade (p237).",
            "Curved MacIntosh blade is most popular; straight Magill blade suits neonates and small children (p238).",
            "Position: flexion of lower cervical spine with atlanto-occipital extension, 'sniffing the morning air' (p238).",
        ],
        "The curved blade lifts the epiglottis indirectly from in front of it; the straight blade picks it up from behind.",
        (
            ["Describe the laryngoscope and the technique of direct laryngoscopy."],
            ["Laryngoscope.", "Anesthetic face mask.", "Sniffing position."],
            ["Parts of a laryngoscope blade?", "Which blade for a neonate?", "Why is a transparent mask useful?"],
        ),
        [
            ("Anesthetic Mask", """(`OMS Reference` [p237])

- Integral to breathing systems during **induction** and resuscitation; gives gases without any invasive apparatus in the airway.
- **Face mask** covers mouth and nose; **nasal mask** covers the nose only, is smaller, and is generally used only for conservative dentistry in dental chair anesthesia.

| Part | Description |
|---|---|
| Connector or mount | Hard rubber, plastic or metal; takes the breathing system |
| Body | Rubber, neoprene, plastic or silicone; a transparent body shows vomitus, secretions, blood, lip colour and condensation |
| Edge or seal | Anatomically shaped, air filled cuff or flap for a snug fit |

**Sizes:** 1, 2, 3, 4, 5; keep a variety ready."""),
            ("Laryngoscope", """(`OMS Reference` [p237-p238])

**Function:** direct laryngoscopy (viewing the vocal cords) and passing an endotracheal tube under vision.

- **Parts:** handle, blade with light bulb. Blade sizes: neonate, pediatric, adult, extra large.
- **Handle:** hollow cylinder with two **1.5 volt** batteries; usually at a right angle to the blade (some acute or obtuse).
- **Blades:** interchangeable, hooked or screwed; **curved** (MacIntosh, most popular) or **straight** (Magill, for neonates and small children)."""),
            ("Parts of the Blade", """(`OMS Reference` [p238])

| Part | Function |
|---|---|
| Base | Slotted to engage the hinge pin of the handle |
| Tongue plate or spatula | Manipulates tongue and soft tissue to show the larynx |
| Flange | Parallel to tongue plate; deflects soft tissue and guides the tube |
| Web | Connects flange and tongue plate |
| Tip | Blunt and thick to avoid trauma; lifts the epiglottis directly (straight) or indirectly (curved) |
| Bulb socket | Takes the bulb; connected to a hook on the base; circuit completes when locked at 90 degrees |"""),
            ("Method of Insertion", """(`OMS Reference` [p238-p239])

1. Patient **supine**, lower cervical spine **flexed**, head **extended** at the atlanto-occipital joint, on a small pillow or ring ("sniffing the morning air"). This makes the path from incisors to larynx straight.
2. Open the mouth with the right hand.
3. Introduce the locked blade between the teeth from the **right** side.
4. Advance towards the glossoepiglottic fold, pushing the tongue to the **left**, until the epiglottis is seen.
5. **Curved blade:** tip to the junction of tongue base and epiglottis; lift **upward and forward** along the handle axis, carrying tongue base and epiglottis forward to show the laryngeal inlet.
6. **Straight blade:** tip passes **posterior** to the epiglottis, picks it up and is lifted anteriorly."""),
        ],
        [("Curved versus straight blade", ["Feature", "Curved (MacIntosh)", "Straight (Magill)"],
          [["Epiglottis", "Elevated indirectly", "Picked up directly"], ["Tip position", "In front of epiglottis", "Behind epiglottis"], ["Use", "Most popular", "Neonates and small children"]])],
        "two sagittal sections comparing curved and straight blade tip positions relative to the epiglottis.",
        [
            ("Two kinds of mask?", "Face mask and nasal mask"),
            ("Use of nasal mask?", "Conservative dentistry in dental chair anesthesia"),
            ("Parts of a mask?", "Connector, body, edge or seal"),
            ("Mask sizes?", "1 to 5"),
            ("Batteries in the handle?", "Two of 1.5 volt"),
            ("Most popular blade?", "MacIntosh curved"),
            ("Straight blade name?", "Magill"),
            ("Which hand opens the mouth here?", "Right"),
            ("Side of blade entry?", "Right side"),
            ("Tongue pushed to which side?", "Left"),
            ("Intubating position?", "Sniffing the morning air"),
            ("Tip of curved blade goes where?", "Junction of tongue base and epiglottis"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "ga_ch13_endotracheal_tube",
        "Endotracheal Tubes",
        "11 min read",
        [
            "A tube with one straight end and a bevelled end that enters the trachea (OMS Reference, p239).",
            "Used when a mask is not feasible, for long procedures, blood or secretions in the mouth, or muscle relaxants (p239).",
            "Sizes 2 to 10.5 mm internal diameter (p239).",
            "Plain or cuffed; PVC, red rubber or latex; oral or nasal (p241).",
            "RAE, Oxford, Tehran, armoured and laser resistant tubes serve special needs (p241).",
        ],
        "Nasal tubes have a longer bevel, softer tip, streamlined cuff and no side port.",
        (
            ["Describe endotracheal tubes: indications, types and special varieties."],
            ["Endotracheal tube.", "RAE tube.", "Armoured tube."],
            ["How is tube size expressed?", "Which tube for cleft palate surgery?", "Which tube needs a stylet?"],
        ),
        [
            ("Description and Indications", """(`OMS Reference` [p239])

A specially designed tube with one end straight and the other obliquely cut (**beveled**); the beveled end passes through the laryngeal inlet.

**Used when:**

- gases cannot be given by mask
- the procedure is long
- blood, secretions, pus or vomitus may be in the mouth
- muscle relaxants and controlled breathing are needed

It is passed under vision by direct laryngoscopy after anesthetizing the patient, **except** when the mouth cannot be opened (TMJ ankylosis) or a difficult intubation is expected.

**Sizes:** 2, 2.5, 3, 3.5, 4 and upwards to 10, 10.5 (internal diameter, mm)."""),
            ("Types", """(`OMS Reference` [p241])

- **Plain or cuffed**
- Plastic (generally PVC), red rubber or latex; disposable or reusable
- Cuffs: **low volume high pressure** or **high volume low pressure**
- Oral or nasal; a purpose made nasal tube has a longer bevel, softer tip, streamlined cuff and no side port"""),
            ("Special Tubes", """(`OMS Reference` [p241])

| Tube | Feature and use |
|---|---|
| RAE (Ring, Adair, Elwyn): oral "south pole", nasal "north pole" | Precurved; leads circuit away from the head, less kinking under drapes, low profile |
| Oxford (L shaped) | Cleft palate surgery |
| Tehran (S shaped) | Nasal, difficult intubation: TMJ ankylosis, retrognathic or micrognathic jaw surgery |
| Armoured (flexometallic) | Latex with nylon or metal spiral; nonkinkable; oral or nasal; stylet needed for oral route, not nasal |
| Laser resistant | For laser surgery |"""),
        ],
        [("Plain versus cuffed and pressure types", ["Cuff type", "Volume", "Pressure"],
          [["Low volume", "Low", "High"], ["High volume", "High", "Low"]])],
        "a cuffed tube labelled with bevel, cuff, inflating line, pilot balloon and connector.",
        [
            ("Which end enters the trachea?", "Beveled end"),
            ("Size unit?", "Internal diameter in mm"),
            ("Size range?", "2 to 10.5"),
            ("When is it not passed by direct laryngoscopy?", "Mouth cannot open or difficult intubation"),
            ("Commonest plastic?", "PVC"),
            ("Two cuff types?", "Low volume high pressure, high volume low pressure"),
            ("Full form of RAE?", "Ring, Adair, Elwyn"),
            ("South pole tube?", "Oral RAE"),
            ("North pole tube?", "Nasal RAE"),
            ("Tube for cleft palate surgery?", "Oxford"),
            ("S shaped tube?", "Tehran"),
            ("Nonkinkable tube?", "Armoured or flexometallic"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "ga_ch13_airways",
        "Oropharyngeal and Nasopharyngeal Airways",
        "12 min read",
        [
            "An airway lifts tongue and epiglottis off the posterior pharyngeal wall (OMS Reference, p241).",
            "Oral airway parts: flange, bite portion, air or suction channel; sizes 1 to 4 (p241).",
            "Depress reflexes before an oral airway, to avoid coughing or laryngospasm (p241).",
            "Nasal airway: 7.0/7.5 adult male, 6.5/7.0 adult female (p241).",
            "Nasal airway contraindications include coagulopathy and skull base fracture (p242).",
        ],
        "A nasal airway is better tolerated than an oral one when airway reflexes are intact.",
        (
            ["Describe the oral and nasal airways, their insertion and contraindications."],
            ["Oropharyngeal airway.", "Nasopharyngeal airway."],
            ["How is oral airway size estimated?", "Effect of a too large oral airway?", "Contraindications of a nasal airway?"],
        ),
        [
            ("Purpose", """(`OMS Reference` [p241])

To lift the tongue and epiglottis from the posterior pharyngeal wall and keep the space above the larynx open, in any unconscious or heavily sedated patient with tongue fall. Metal, rubber or plastic; oral or nasal."""),
            ("Oropharyngeal Airway", """(`OMS Reference` [p241])

- **Parts:** flange, bite portion, air or suction channel (curved portion). **Sizes:** 1 to 4.
- Flange lies outside the lips (prevents slipping in, allows fixation); pharyngeal end between posterior oropharyngeal wall and tongue base, pulling the epiglottis forward.
- **Other uses:** better mask fit, stops biting on the tube, protects the tongue, route for suction or oxygen.

**Insertion (lubricated with jelly):**

1. Concave side to the upper lip; advance until the junction of bite portion and curve is near the incisors; rotate **180 degrees** and slip behind the tongue.
2. Concave side to the tongue, depressing the tongue forward with a tongue blade, and slide behind it.

- Depress pharyngeal and laryngeal reflexes first.
- Unlike chin lift, jaw thrust and intubation, it does **not move the cervical spine**.
- **Too small:** tongue kinks against the palate and obstructs. **Too large:** displaces the epiglottis back and may traumatize the larynx.
- **Size estimate:** beside the mouth, tip cephalad to the angle of the mandible; a correct size lets you feel the expiratory blast."""),
            ("Nasopharyngeal Airway", """(`OMS Reference` [p241-p242])

- **Parts:** flange or movable disc on a tube (like a shortened endotracheal tube).

| Patient | Size (diameter) |
|---|---|
| Adult male | 7.0 or 7.5 |
| Adult female | 6.5 or 7.0 |
| Child | Same as or one size smaller than the appropriate tube |

- A cut ordinary tube with a safety pin as flange can serve.
- Pharyngeal end below the tongue base and above the epiglottis.
- **Uses:** after oral, pharyngeal or maxillofacial surgery; conservative dentistry anesthesia; preferred with loose teeth, oral trauma or pathology, or inability to open the mouth."""),
            ("Nasal Insertion and Contraindications", """(`OMS Reference` [p242])

1. Lubricate along its whole length; inspect each nostril for size and patency; a vasoconstrictor reduces bleeding.
2. Hold it in the hand of the same side, **bevel against the septum**, insert perpendicular in line with the nasal passage, advance gently.
3. If resisted, use the other nostril or a smaller size.

Too deep: laryngeal reflexes stimulated. Too shallow: obstruction not relieved.

**Contraindications:** hemorrhagic disorders, coagulopathy, epistaxis needing treatment, anticoagulants, skull base fracture, sepsis, pathology or deformity of nose or nasopharynx."""),
        ],
        [("Oral versus nasal airway", ["Feature", "Oral", "Nasal"],
          [["Tolerance with intact reflexes", "Poor", "Better"], ["Loose teeth or trismus", "Unsuitable", "Preferred"], ["Bleeding disorder", "Allowed", "Contraindicated"]])],
        "a sagittal head showing an oral airway behind the tongue and a nasal airway ending above the epiglottis.",
        [
            ("What does an airway lift?", "Tongue and epiglottis"),
            ("Parts of oral airway?", "Flange, bite portion, air channel"),
            ("Oral airway sizes?", "1 to 4"),
            ("Rotation during insertion?", "180 degrees"),
            ("Why depress reflexes first?", "Coughing and laryngospasm"),
            ("Does it move the cervical spine?", "No"),
            ("Size guide landmark?", "Angle of the mandible"),
            ("Male nasal airway size?", "7.0 or 7.5"),
            ("Female nasal airway size?", "6.5 or 7.0"),
            ("Bevel faces where?", "Septum"),
            ("Where should the tip lie?", "Below tongue base, above epiglottis"),
            ("One contraindication?", "Skull base fracture"),
        ],
    ),
]
