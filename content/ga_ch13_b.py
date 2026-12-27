# -*- coding: utf-8 -*-
"""Chapter 13: Anesthetic Equipment, part B (OMS Reference, PDF pages 242-249)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_common import _topic

CHAPTERS_B = [
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "ga_ch13_lma_accessories",
        "Laryngeal Mask Airway, Magill Forceps, Mouth Prop and Resuscitation Bag",
        "12 min read",
        [
            "LMA sits midway between mask and endotracheal tube, sealing around the laryngeal inlet (OMS Reference, p242).",
            "LMA needs no laryngoscopy but does not prevent aspiration (p243).",
            "Magill forceps guides a nasal tube, packs the throat and retrieves lost teeth (p243).",
            "A mouth prop between molars stops biting on the tube (p243).",
            "A resuscitation bag ventilates with room air if the machine fails (p244).",
        ],
        "Always keep a self inflating bag within reach: it needs no gas supply.",
        (
            ["Describe the laryngeal mask airway with its insertion, advantages and disadvantages."],
            ["Laryngeal mask airway.", "Magill forceps.", "Resuscitation bag."],
            ["Does LMA protect against aspiration?", "Uses of Magill forceps?", "Parts of a resuscitation bag?"],
        ),
        [
            ("Laryngeal Mask Airway", """(`OMS Reference` [p242-p243])

> **Laryngeal mask airway:** "Laryngeal mask airway (LMA) is a device which is midway between mask and ETT. Just as mask makes an airtight seal around the face, LMA makes an airtight low-pressure seal around laryngeal inlet after inflation of the cuff (Fig. 13.11)."

- **Parts:** mask, tube at 30 degrees, black line on the tube (to face the upper incisors), pilot balloon.
- **Versions:** plain, reinforced, intubating, ProSeal. **Sizes:** 1, 1.5, 2, 2.5, 3, 4, 5.
- Autoclaved before every use; needs **deeper anesthesia** for insertion to avoid laryngospasm; with or without muscle relaxants.

**Insertion:** position as for laryngoscopy, cuff deflated, held like a pen with aperture forward, pressed against the hard palate and advanced beyond the tongue base; inflate the cuff and connect."""),
            ("LMA: Merits and Demerits", """(`OMS Reference` [p243])

| Advantages | Disadvantages |
|---|---|
| No laryngoscopy needed | Does not prevent aspiration |
| Less postoperative sore throat | Can cause gastric distension |
| Ventilation after failed intubation | |
| Intubating LMA helps intubate a difficult airway | |"""),
            ("Magill Forceps", """(`OMS Reference` [p243])

- Guides a tube from pharynx to larynx during **nasal intubation**.
- Packs the throat with roller gauze in oral and pharyngeal surgery.
- Picks up a broken or dislodged tooth.
- Passes a Ryles (nasogastric) tube.
- **L shaped, no catch**; adult and pediatric sizes."""),
            ("Mouth Prop (Bite Block)", """(`OMS Reference` [p243])

- Small rounded or rectangular metal, plastic or rubber block between the upper and lower **molars** after intubation: stops biting of the tube and tongue and keeps the mouth open for suction.
- Does not reach the pharynx, so less irritating than an oral airway.
- Some have a tube channel or a retrieval string; a shortened oral airway, a syringe barrel around the tube or a gauze roll are makeshifts.
- Surgeons use it to hold or stretch open the relaxed jaw, to force open a clenched jaw (trismus), when blood or vomitus threatens the airway, to place an airway, or when the patient bites the tube."""),
            ("Resuscitation Bag", """(`OMS Reference` [p243-p244])

- **Self inflating bag, nonrebreathing valve and face mask**; oxygen nipple with reservoir bag or corrugated tubing.
- Reusable or disposable; sizes **infant, child, adult**.
- Always available in theatre: ventilates with room air (with or without oxygen) if the machine or circuit fails; for patient transport; for anesthesia in rural or field settings.

**Use:** position the patient, apply the mask, compress and release the bag while watching the chest; the exhaled blast is heard or felt at the expiratory port."""),
        ],
        [("LMA versus endotracheal tube", ["Feature", "LMA", "Endotracheal tube"],
          [["Laryngoscopy", "Not needed", "Usually needed"], ["Seal", "Around laryngeal inlet", "In trachea"], ["Aspiration protection", "No", "Yes, when cuffed"]])],
        "an inflated laryngeal mask seated over the laryngeal inlet, and an L shaped Magill forceps.",
        [
            ("LMA lies between which two devices?", "Mask and endotracheal tube"),
            ("Seal type?", "Airtight low pressure around laryngeal inlet"),
            ("Black line faces?", "Upper incisors"),
            ("LMA sterilization?", "Autoclave before every use"),
            ("Anesthesia depth for insertion?", "Deeper"),
            ("Main disadvantage?", "No protection from aspiration"),
            ("Magill forceps shape?", "L shaped, no catch"),
            ("Intubation route it helps?", "Nasal"),
            ("Mouth prop position?", "Between molar occlusal surfaces"),
            ("Trismus instrument named here?", "Mouth prop"),
            ("Three parts of resuscitation bag?", "Self inflating bag, nonrebreathing valve, mask"),
            ("Bag sizes?", "Infant, child, adult"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "ga_ch13_monitoring",
        "Monitoring Equipment",
        "11 min read",
        [
            "Most anesthetics are vasodilators or myocardial depressants, so blood pressure is monitored (OMS Reference, p244).",
            "Cardioscope shows rate, rhythm, arrhythmias and ST changes; 3 to 12 leads (p244).",
            "Pulse oximeter: continuous saturation and heart rate from finger, toe or ear lobe (p245).",
            "Capnometer records expired carbon dioxide and detects esophageal intubation and disconnection (p245).",
            "A respiratory gas monitor measures inspired and expired gases and agents (p246).",
        ],
        "Capnography is how an oesophageal tube is recognized early.",
        (
            ["Describe the monitoring equipment used under general anesthesia."],
            ["Pulse oximeter.", "Capnography.", "ECG monitoring."],
            ["Where is the pulse oximeter probe placed?", "What does ETCO2 mean?", "Why monitor ST segment?"],
        ),
        [
            ("Duty to Monitor", """(`OMS Reference` [p244])

The anesthesiologist keeps vital parameters in the normal range, and diagnoses and treats deviations."""),
            ("Blood Pressure", """(`OMS Reference` [p244])

- Forms: simple sphygmomanometer or aneroid dial; noninvasive automatic (**NIBP**); invasive direct arterial (**IABP**).
- Usually on an upper arm; needed because most agents are vasodilators or myocardial depressants and cause hypotension."""),
            ("Cardioscope", """(`OMS Reference` [p244-p245])

- Monitors ECG, heart rate, rhythm, arrhythmias, **ST segment** changes (myocardial ischemia).
- Minimum 3 and maximum 12 leads; generally 3 leads on the front of the chest: near the **right shoulder**, near the **left shoulder** and near the **lower sternum on the right**.
- Warns of cardiac arrest, which is usually preceded by slowing or intractable arrhythmia.
- A cardioscope with defibrillator allows immediate defibrillation."""),
            ("Pulse Oximeter", """(`OMS Reference` [p245])

- Noninvasive continuous **oxygen saturation** and heart rate; probe on finger, toe or ear lobe.
- Catches hypoxia from a hypoxic mixture or an unnoticed circuit disconnection, which can lead to brain death, coma and arrest."""),
            ("Capnometer and Capnograph", """(`OMS Reference` [p245-p246])

- Records expired **CO2 tension** (mm Hg or %); capnometer gives numbers, capnograph adds a graph. Known as end tidal CO2 (**ETCO2**) monitor. Probe on tube, mask or nasal catheter.

**Shows:** adequacy of spontaneous or controlled breathing; a tube that has entered the **esophagus**; disconnection; circuit function and excess rebreathing."""),
            ("Respiratory Gas Monitor", """(`OMS Reference` [p246])

Measures content and concentration of inspired and expired gases (anesthetics, oxygen, CO2); prevents hypoxic mixtures and excess agent; does more than a capnometer, which it replaces."""),
        ],
        [("Pulse oximeter versus capnometer", ["Feature", "Pulse oximeter", "Capnometer"],
          [["Measures", "Oxygen saturation", "Expired CO2"], ["Site", "Finger, toe, ear", "Tube, mask, nasal catheter"], ["Detects esophageal tube", "Late", "Yes"]])],
        "a chest with three ECG electrodes, a finger probe and a square capnogram waveform.",
        [
            ("Why monitor BP?", "Agents cause hypotension"),
            ("NIBP stands for?", "Noninvasive blood pressure monitor"),
            ("Invasive monitor?", "Direct arterial pressure"),
            ("Minimum ECG leads?", "Three"),
            ("Maximum leads?", "Twelve"),
            ("ST changes indicate?", "Myocardial ischemia"),
            ("Pulse oximeter sites?", "Finger, toe, ear lobe"),
            ("Two readings of pulse oximeter?", "Saturation and heart rate"),
            ("Capnograph differs how?", "Adds a graphical record"),
            ("Another name?", "End tidal CO2 monitor"),
            ("Detects which misplacement?", "Esophageal intubation"),
            ("Gas monitor replaces?", "Capnometer"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "ga_ch13_oxygen_delivery",
        "Oxygen Delivery Equipment",
        "11 min read",
        [
            "Anesthetic mixtures contain at least 30% oxygen (OMS Reference, p246).",
            "Oxygen cylinders are black with a white shoulder (p246).",
            "Usual flow 3 to 4 L per minute (p246).",
            "Poly mask at most 35%; reservoir bag up to 65%; with directional valves up to 90% (p247).",
            "Nasal prongs 1 to 3 L per minute, giving 24 to 28% at 1 to 2 L (p247).",
        ],
        "A poly mask run too slowly causes rebreathing; run too fast it obstructs exhalation.",
        (
            ["Describe the devices used for oxygen delivery."],
            ["Venturi mask.", "Nasal prongs.", "Oxygen cylinder."],
            ["Colour code of the oxygen cylinder?", "Maximum oxygen with a poly mask?", "Principle of venti mask?"],
        ),
        [
            ("Need", """(`OMS Reference` [p246])

- Patients under GA and after it are prone to hypoxia.
- Gas mixtures contain **at least 30% oxygen**.
- Postoperatively: T piece if intubated; otherwise a mask or catheter. All need a cylinder and flow meter."""),
            ("Cylinder and Flowmeter", """(`OMS Reference` [p246-p247])

- Various sizes; **black with shoulder painted white**.
- Anesthesia machine cylinders have a **flush valve** (printed "flushed valve"); ward cylinders a **bull nose** valve. A flush valve cylinder cannot be used in wards. Ward cylinders take a flowmeter and humidifier.
- Flow generally **3 to 4 L per minute**, varying with delivery system, surgery, age and condition."""),
            ("Oxygen Masks", """(`OMS Reference` [p247])

| Device | Flow | Oxygen delivered | Points |
|---|---|---|---|
| Poly mask (semioval; child and adult) | 3 to 6 L | Not more than 35% | Loose; too little flow causes rebreathing, too much obstructs exhalation |
| Venti mask | As marked on device | Desired concentration | Venturi principle: a jet of oxygen entrains room air |
| Mask with reservoir bag | 10 to 15 L per minute | Up to 65% | |
| Reservoir bag with directional valves | 10 to 15 L per minute | Up to 90% | |"""),
            ("Nasal Prongs and Catheter", """(`OMS Reference` [p247])

- Simplest and commonest; **1 to 3 L per minute** at most, more causes wheezing sound and dry mouth.
- 1 to 2 L per minute gives **24 to 28%**.
- Catheter tip up to the fold of the soft palate; too far causes gastric distension.
- Prongs sit in the nares and are comfortable."""),
        ],
        [("Oxygen concentration by device", ["Device", "Oxygen"],
          [["Nasal prongs", "24 to 28%"], ["Poly mask", "Up to 35%"], ["Reservoir bag", "Up to 65%"], ["Bag with valves", "Up to 90%"]])],
        "a ladder of devices from nasal prongs to reservoir mask with valves, each with its oxygen percentage.",
        [
            ("Minimum oxygen in anesthetic mixture?", "30%"),
            ("Cylinder colour?", "Black with white shoulder"),
            ("Ward cylinder valve?", "Bull nose"),
            ("Usual flow?", "3 to 4 L per minute"),
            ("Poly mask flow?", "3 to 6 L"),
            ("Poly mask maximum?", "35%"),
            ("Venti mask principle?", "Venturi"),
            ("Flow with reservoir bag?", "10 to 15 L per minute"),
            ("Maximum with directional valves?", "90%"),
            ("Nasal prong flow limit?", "3 L per minute"),
            ("Concentration at 1 to 2 L?", "24 to 28%"),
            ("Risk of deep nasal catheter?", "Gastric distension"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "ga_ch13_iv_equipment",
        "Intravenous Infusion Equipment and Fluids",
        "10 min read",
        [
            "Cannulas and scalp needles run from 25 G (small) to 16 G (large) (OMS Reference, p247).",
            "A cannula prevents counter puncture better than a needle (p247).",
            "A three way tap allows drugs with or instead of the infusion (p247-p248).",
            "Ordinary dropper 15 drops per mL; microdrip 50 as printed (p248).",
            "Crystalloids: 5% dextrose, normal saline, Ringer lactate; colloids for blood loss (p248).",
        ],
        "Fill the set and half of Murphy's chamber before connecting, so no air enters the vein.",
        (
            ["Describe the intravenous infusion equipment and fluids used during anesthesia."],
            ["Intravenous cannula.", "Infusion set.", "Crystalloids and colloids."],
            ["Smallest gauge listed?", "Strength of normal saline?", "Name two colloids."],
        ),
        [
            ("Range", """(`OMS Reference` [p247])

Cannulation devices (scalp needles and cannulae, **25 G small to 16 G big**), three ways, infusion sets and fluids."""),
            ("Scalp Needle and Cannula", """(`OMS Reference` [p247])

**Scalp needle:** a modified hypodermic needle with a plastic flange and thin tube ending in a hub (closed by a blocker). The flange fixes it; the tubing makes injection comfortable.

**IV cannula:** plastic cannula over a beveled metal stylet.

1. Enter the vein with the whole set; blood appears in the stylet hub.
2. Advance 1 to 2 mm so the cannula enters.
3. Hold the stylet steady and advance only the cannula.
4. Remove the stylet.

It prevents counter puncture of the vein at insertion and when the patient moves."""),
            ("Three Way and Infusion Set", """(`OMS Reference` [p247-p248])

- **Three way:** ports for the needle, the infusion set and a free third port for drugs or fluid, together or alone by turning the shaft.
- **Infusion set:** tubing with a spike for the bottle and a hub end; **Murphy chamber** with dropper, kept half air and half fluid to show the rate.
- **Ordinary dropper:** 15 drops = 1 mL. **Microdropper:** printed "50 drops" = 1 mL; useful in children and continuous drug infusion.
- A drip controller turns it on and off and sets the rate. Run fluid through before connecting.

**Extra (not from the source):** microdrip sets are usually 60 drops per mL."""),
            ("Intravenous Fluids", """(`OMS Reference` [p248])

| Group | Examples | Use |
|---|---|---|
| Crystalloids | 5% dextrose, normal saline (0.9% sodium chloride), Ringer lactate | Generally used under anesthesia |
| Colloids | Haemaccel, hetastarch | Replace blood loss when blood is not immediately available |"""),
        ],
        [("Crystalloid versus colloid", ["Feature", "Crystalloid", "Colloid"],
          [["Examples", "Dextrose, saline, Ringer lactate", "Haemaccel, hetastarch"], ["Role", "Routine", "Blood loss when blood unavailable"]])],
        "an infusion bottle, Murphy chamber, drip controller, three way tap and cannula in a vein.",
        [
            ("Gauge range?", "25 G to 16 G"),
            ("What holds a scalp needle on the hand?", "Flange"),
            ("Parts of a cannula?", "Plastic cannula and metal stylet"),
            ("Sign of venous entry?", "Blood in the stylet hub"),
            ("Ports of a three way?", "Three"),
            ("Chamber in the set?", "Murphy chamber"),
            ("How full should it be?", "Half"),
            ("Drops per mL, ordinary?", "15"),
            ("Drops per mL, micro, as printed?", "50"),
            ("Strength of normal saline?", "0.9%"),
            ("Name a colloid.", "Hetastarch"),
            ("When are colloids used?", "Blood loss with no blood available"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "ga_ch13_video_laryngoscopes",
        "Fiberoptic and Video Laryngoscopes",
        "9 min read",
        [
            "Fiberoptic bronchoscope or rhinoscope allows intubation with the patient conscious (OMS Reference, p249).",
            "Video laryngoscopes use digital sensors (CMOS APS) to show the glottis (p249).",
            "Glide Scope was the first commercial video laryngoscope (p249).",
            "C-Mac carries a camera in a reusable MacIntosh blade (p249).",
            "Airtraq is disposable with optical and tube guiding channels (p249).",
        ],
        "In a predicted difficult airway the flexible scope lets intubation be done while the patient is still awake.",
        (
            ["Describe the newer devices used for difficult intubation."],
            ["Video laryngoscopes.", "Fiberoptic intubation."],
            ["First commercial video laryngoscope?", "Which scope is S shaped?", "Which is disposable optical?"],
        ),
        [
            ("Fiberoptic Laryngoscopy", """(`OMS Reference` [p249])

- Flexible fiberoptic bronchoscope or rhinoscope for tracheal intubation.
- The patient can stay conscious, so vocal folds are seen during phonation; instruments can pass for biopsy.
- Others: Bullard, Upsher and WuScope, widely used in difficult intubation."""),
            ("Video Laryngoscopes", """(`OMS Reference` [p249])

Digital technology such as the Complementary Metal-oxide Semiconductor Active Pixel Sensor (**CMOS APS**) gives a view of the glottis.

| Device | Features |
|---|---|
| Glide Scope | First commercial; high resolution camera and LCD monitor; intubation, controlled ventilation, foreign body removal; difficult airway |
| McGrath | Anatomically shaped; camera in a camera stick with single use blade; light and portable |
| Bullard rigid fiberoptic | S shaped rigid scope with curved blade; fiberoptic sheath; channel for suction and oxygen |
| C-Mac | Reusable MacIntosh blade with integrated camera; magnified screen image |
| Airtraq optical | Disposable; optical and tube guiding conduits; tube preloaded; inserted in the midline |
| Pentax Airway Scope (AWS) | Tube on the blade, tip seen on screen before insertion; portable, water resistant |
| Truview | Reusable video and optical; straight blade; preshaped stylet; oxygen port; magnetic camera converts to video |"""),
        ],
        [("Three devices", ["Device", "Key point"],
          [["Glide Scope", "First commercial video"], ["Airtraq", "Disposable optical"], ["Truview", "Straight blade with oxygen port"]])],
        "a video laryngoscope with camera at the blade tip, cable and screen showing the glottis.",
        [
            ("Scope allowing awake intubation?", "Flexible fiberoptic"),
            ("Other use of the fiberoptic scope?", "Biopsy"),
            ("Sensor named?", "CMOS active pixel sensor"),
            ("First commercial video laryngoscope?", "Glide Scope"),
            ("Camera stick device?", "McGrath"),
            ("S shaped rigid scope?", "Bullard"),
            ("Camera in MacIntosh blade?", "C-Mac"),
            ("Disposable optical device?", "Airtraq"),
            ("AWS maker?", "Pentax"),
            ("Truview blade shape?", "Straight"),
            ("Truview special port?", "Oxygen insufflation"),
            ("How is Truview converted to video?", "Magnetic camera"),
        ],
    ),
]
