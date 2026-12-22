# -*- coding: utf-8 -*-
"""
Chapter 45: Sensory Disturbances, part B (OMS Reference, PDF pages 964-969)

4. Evaluation and neurosensory testing
5. Management, microneurosurgery and nerve regeneration
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.neuro_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "neuro_ch45_evaluation",
        "Evaluation of Trigeminal Nerve Injury and Clinical Neurosensory Testing",
        "11 min read",
        [
            "Recovery within 4 weeks suggests neuropraxia, 1-3 months axonotmesis, none by 12 weeks or longer neurotmesis (OMS Reference, p964).",
            "Four tests: static light touch, brush directional discrimination, two-point discrimination, pin pressure nociception (p964).",
            "Map the area first with a camel hair brush moving from normal skin towards the affected skin (p964).",
            "Semmes-Weinstein filaments test static light touch (p964-p965).",
            "Pin pressure with no response at 100 g means anesthesia (p966).",
        ],
        "If an effective nerve block fails to abolish the pain, the cause is central, sympathetic or psychological, and repairing the nerve will not help.",
        (
            ["How will you evaluate a patient with sensory disturbance following third molar surgery?"],
            ["Clinical neurosensory testing.", "Two-point discrimination.", "Mapping of the sensory deficit."],
            ["Which filaments are used for light touch?", "What force range does the pin algesimeter have?", "Which agent tests thermal sensation?"],
        ),
        [
            ("History", """(`OMS Reference` [p964])

First ascertain the main complaint: loss of sensation, pain, abnormal sensation or functional impairment. Record:

- The trauma or surgical procedure associated with the injury.
- The date of the incident.
- The progress of symptoms or functional complaints.
- Progress of recovery:

| Return of sensation | Meaning |
|---|---|
| Within the first 4 weeks | Excellent prognosis; neuropraxia |
| Later onset, 1-3 months | Usually axonotmesis |
| Total lack for 12 weeks or longer | Neurotmesis; poor prognosis for significant spontaneous recovery |"""),
            ("Mapping the Area", """(`OMS Reference` [p964])

1. Brush the skin with a camel hair brush from unaffected skin towards the affected area.
2. The patient raises a hand when the brush can no longer be felt or the sensation changes significantly.
3. Mark the transition on the skin with an eyebrow pencil and divide into grids for topographic recording.
4. Mark a dot in the centre of each grid to assess localization.

Repeat mapping shows recovery: after bilateral sagittal split ramus osteotomy, total anesthesia at one week was smaller in area at 8 weeks (Fig. 45.5)."""),
            ("Static Light Touch Detection", """(`OMS Reference` [p964-p966])

- **Semmes-Weinstein** filaments: nylon filaments of identical length but variable diameter in plastic handles, each calibrated so a known force is applied.
- Patient closes the eyes, says "touch" and points to the exact spot.
- Place the filament vertically, continue descent for 1-1.5 seconds until it bows without its side touching the skin, hold for 1 second, raise over 1-1.5 seconds.
- Compare with the unaffected side.
- The figure legend calls them Von Frey monofilaments, beginning with the **1.65** monofilament."""),
            ("Brush Direction, Two-Point, Pin and Thermal Tests", """(`OMS Reference` [p965-p966])

| Test | Instrument and method | Normal or cut off |
|---|---|---|
| **Brush directional discrimination** | (00) camel hair brush stroked gently over 1 cm of skin at constant rate; patient says whether felt and which direction | Record correct responses out of total trials |
| **Two-point discrimination** | Two-point anesthesiometer with adjustable distance; sharp and blunt points. Figure legend: about 3.6 g at bending, distances of 8, 10 and 12 mm, both filaments touching together | 2 of 3 correct responses of feeling two points |
| **Pin pressure nociception** | Pressure algesimeter made from a No. 4 tailor's needle and orthodontic strain gauge (**15-150 g**); force raised until sharpness equals the normal side | No response at **100 g** = anesthesia |
| **Thermal discrimination** | Cotton swab saturated with **ethyl chloride** spray applied immediately; repeated randomly 3 times against placebo | 2 of 3 correct (cool, normal or not cold) |

- Photographs or diagrams of the area help documentation and comparison."""),
            ("Diagnostic Nerve Blocks", """(`OMS Reference` [p966])

Local anesthetic blocks are indicated for painful nerve injuries. Failure to relieve pain despite an effective block suggests a **central, sympathetic or psychological** rather than a peripheral cause of dysesthesia."""),
        ],
        [("Recovery timing and grade", ["First return", "Injury"], [["Under 4 weeks", "Neuropraxia"], ["1-3 months", "Axonotmesis"], ["None at 12 weeks", "Neurotmesis"]])],
        "a face with the area of anesthesia mapped as a grid over the lower lip and chin.",
        [
            ("What is the first step in neurosensory testing?", "Map the area of disturbance"),
            ("Name the four tests.", "Static light touch, brush direction, two-point discrimination, pin pressure"),
            ("Which filaments test light touch?", "Semmes-Weinstein (Von Frey)"),
            ("Brush size for directional discrimination?", "(00) camel hair brush"),
            ("Which instrument measures two-point discrimination?", "Anesthesiometer"),
            ("Range of the pin algesimeter?", "15-150 g"),
            ("Pin pressure value that defines anesthesia?", "No response at 100 g"),
            ("Agent for thermal testing?", "Ethyl chloride spray"),
            ("Recovery within 4 weeks means?", "Neuropraxia with excellent prognosis"),
            ("No recovery for 12 weeks means?", "Neurotmesis"),
            ("Block fails to relieve pain: meaning?", "Central, sympathetic or psychological cause"),
            ("What is counted as normal in two-point testing?", "2 of 3 correct responses"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "neuro_ch45_management",
        "Management of Nerve Injuries: Microneurosurgery, Grafts and Nerve Guidance",
        "15 min read",
        [
            "Indications: observed severance, total anesthesia beyond 3 months, dysesthesia beyond 4 months, severe hypoesthesia without improvement beyond 4 months (OMS Reference, p966).",
            "Neurorrhaphy with 10-0 non-reactive epineurial sutures, without tension, after infection has subsided (p966-p967).",
            "Gaps of 1-1.5 cm can be closed by mobilization in the lingual nerve only (p967).",
            "Donor nerves: great auricular, sural, medial antebrachial cutaneous (p967).",
            "Best results when an anesthetic nerve is operated within 3 months: 75-80% significant return by 4 months (p968).",
        ],
        "Tension is the enemy of a nerve repair: if the ends will not meet easily, graft or use a conduit.",
        (
            ["Discuss the principles of microneurosurgical repair of trigeminal nerve injuries."],
            ["Indications and contraindications of microneurosurgery.", "Nerve grafting.", "Guided nerve regeneration.", "Bioabsorbable nerve conduits."],
            ["Which suture is used?", "Name the donor nerves.", "How is the mental nerve approached?"],
        ),
        [
            ("Basic Principles", """(`OMS Reference` [p966])

- Regeneration in bony canals often occurs without surgery because the canal guides growth and union.
- If the canal is obstructed by displaced bone, a tooth fragment or interposed soft tissue or muscle, regeneration is impossible without surgery.
- Do not perform neurorrhaphy until infection has subsided.
- Resect all pathologic nerve ends (neuromas).
- The nerve must be properly coapted."""),
            ("Indications and Contraindications", """(`OMS Reference` [p966])

| Indications for microneurosurgery | Contraindications |
|---|---|
| Observed nerve severance | Central neuropathic pain |
| Total anesthesia beyond **3 months** | Dysesthesia not abolished by LA nerve block |
| Dysesthesia beyond **4 months** | Improving sensation |
| Severe hypoesthesia without improvement beyond **4 months** | Sensory deficit acceptable to the patient |
| | Metabolic neuropathy |
| | Medically compromised patient |
| | Excessive delay after injury |"""),
            ("Principles of Repair", """(`OMS Reference` [p966])

1. Controlled general anesthesia.
2. Visualization.
3. Magnification of the field.
4. Good hemostasis.
5. Removal of pathologic tissue or foreign material.
6. Proper alignment.
7. Coaptation of proximal and distal stumps.
8. Suturing without tension."""),
            ("Surgical Approaches", """(`OMS Reference` [p966])

| Nerve | Approach |
|---|---|
| Inferior alveolar | Transoral or submandibular, by location, circumstances (intentional or unintentional injury) and surgeon preference; extraoral Risdon incision shown (Fig. 45.7) |
| Mental | Buccal sulcus incision |
| Lingual | Incision around the lingual aspects of premolars and molars, extending posteriorly along the superior border of the ascending ramus |
| Infraorbital | Intraoral maxillary labio-buccal vestibular approach, or extraoral subciliary or transconjunctival |

Magnification is by surgical loupes and the operating microscope."""),
            ("Operative Steps", """(`OMS Reference` [p966-p967])

1. Expose the nerve; remove impinging scar, bone or foreign material (**external decompression**).
2. Open the epineurium if needed to relieve interfascicular scarring (**internal neurolysis**).
3. Inspect internally for neuromas or discontinuity of fascicles.
4. Excise neuromas; a discontinuity defect may result.
5. Remove serial **1 mm** sections from both ends until viable fascicles are seen or identified on frozen section.
6. Mobilize and advance the stumps to close the gap: gaps of **1-1.5 cm** can be closed in the lingual nerve, not in the infraorbital, mental or inferior alveolar nerves.
7. **Neurorrhaphy:** tension free with fine **10-0** non-reactive suture, generally through the epineurium only. In pure sensory polyfascicular nerves, perineural suturing gives no special advantage."""),
            ("Nerve Grafts and Guided Regeneration", """(`OMS Reference` [p967])

- For a wider gap, interpose an **autogenous nerve graft** to remove tension; healing potential equals tension free neurorrhaphy.
- Donors: **great auricular** (neck) and **sural** (lower extremity); **medial antebrachial cutaneous** (forearm) also advocated.
- Planned repositioning of the inferior alveolar or mental nerve prevents injury during implant placement, screw fixation and alloplastic augmentation.
- **Guided nerve regeneration:** short gaps of **1-3 cm** can be repaired without graft; axonal growth is directed through a tube of alloplastic material (polytetrafluoroethylene, polyglycolic acid, collagen with laminin gel) or autogenous tissue such as vein graft, which prevents ingrowth of scar."""),
            ("Bioabsorbable Nerve Conduits", """(`OMS Reference` [p967-p968])

- Autologous grafts are up to **80%** successful but add trauma to the patient.
- A bioabsorbable nerve guidance conduit is implanted and both stumps are sutured into it.
- It gives a physical pathway and a reservoir that holds growth factors guiding the sprouting axons of the proximal stump.
- Development involves synthesis of new biodegradable polymers, controlled release of drugs from them, and micropatterning polymer surfaces with extracellular matrix proteins or peptides to define cell adhesion, spreading and axonal outgrowth."""),
            ("Postoperative Care and Prognosis", """(`OMS Reference` [p968-p969])

- Prepare the patient mentally for anesthesia in the operated nerve distribution.
- Standard antibiotic, analgesic, fluid and discharge protocols.
- Neck sutures removed at **5-7 days**; leg sutures at **10 days**.
- Best prognosis for an anesthetic nerve operated within **3 months**.
- About **75-80%** show significant subjective and objective return by **4 months**, and about **10%** more by 6 months.
- Usual waiting period **6 months**; return of sensation in large defects may take **1 year**."""),
        ],
        [("Repair options", ["Option", "When", "Note"], [["Neurorrhaphy", "Ends meet without tension", "10-0 epineurial"], ["Nerve graft", "Wider gap", "Great auricular, sural"], ["Guided regeneration", "1-3 cm gap", "Tube or vein graft"]])],
        "the steps of nerve repair: neuroma excision, mobilization, epineurial neurorrhaphy and interposition graft.",
        [
            ("Name the indications for microneurosurgery.", "Severance, anesthesia beyond 3 months, dysesthesia or severe hypoesthesia beyond 4 months"),
            ("Name two contraindications.", "Central neuropathic pain; improving sensation"),
            ("Which suture is used?", "10-0 non-reactive"),
            ("Through which layer is it placed?", "Epineurium"),
            ("What is external decompression?", "Removing scar, bone or foreign material impinging on the nerve"),
            ("What is internal neurolysis?", "Opening the epineurium to relieve interfascicular scarring"),
            ("Which nerve allows 1-1.5 cm gap closure by mobilization?", "Lingual"),
            ("Name donor nerves.", "Great auricular, sural, medial antebrachial cutaneous"),
            ("Gap length for guided nerve regeneration?", "1-3 cm"),
            ("How is the mental nerve approached?", "Buccal sulcus incision"),
            ("Best time to operate on an anesthetic nerve?", "Within 3 months"),
            ("Proportion with significant return by 4 months?", "75-80%"),
        ],
    ),
]
