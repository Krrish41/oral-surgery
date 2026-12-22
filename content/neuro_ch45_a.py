# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 14, Facial Neuropathology
Chapter 45: Sensory Disturbances of Face and Jaws (OMS Reference, PDF pages 959-970), part A

1. Terminology, etiology and incidence
2. Seddon and Sunderland classification
3. Neuritis, neuropathic events and neuromas
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.neuro_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "neuro_ch45_terminology",
        "Sensory Disturbances: Terminology, Etiology and Incidence of Trigeminal Nerve Injury",
        "10 min read",
        [
            "Paresthesia is an altered, unpleasant sensation; dysesthesia is an unpleasant painful abnormal sensation, spontaneous or evoked (OMS Reference, p959).",
            "Allodynia is pain from a stimulus that does not normally provoke pain (p959).",
            "Third molar surgery: inferior alveolar nerve injury 1.0-7.1%, lingual nerve 0.02-0.06% (AAOMS 1993, p960).",
            "Inferior alveolar, lingual and infraorbital nerves are each at risk from specific procedures (p960).",
            "Most injuries recover spontaneously; some end in paresthesia or painful dysesthesia (p959).",
        ],
        "Name the nerve and the procedure before you start: that is what the consent discussion for a lower third molar is about.",
        (
            ["Classify nerve injuries of the trigeminal nerve and discuss their management."],
            ["Terminology of sensory disturbances.", "Causes of inferior alveolar nerve injury.", "Lingual nerve injury."],
            ["Define allodynia.", "Differentiate paresthesia from dysesthesia.", "What is ageusia?"],
        ),
        [
            ("Introduction", """(`OMS Reference` [p959])

- Injury to peripheral branches of the trigeminal nerve is an ever present risk in oral and maxillofacial surgery.
- Disturbances usually undergo spontaneous regeneration and sensory recovery, but some end in incomplete regeneration with **paresthesia**, or in a painful neuropathy, **dysesthesia**.
- Older belief: nerve injuries do not always heal spontaneously. Microsurgical techniques and better neuroanatomy now allow repair of selected injuries when done in time by a skilled surgeon.
- One, several or all forms of sensation may be impaired: sometimes only pain, sometimes also touch or temperature.

**Myelinated peripheral nerve, layers shown in Figs. 45.1 and 45.3:** axon, myelin, endoneurium, perineurium, epineurium."""),
            ("Terminology", """(`OMS Reference` [p959])

| Term | Meaning |
|---|---|
| **Allodynia** | Pain due to a stimulus that does not normally provoke pain |
| **Analgesia** | Absence of pain to stimulation that would normally be painful |
| **Anesthesia** | Total loss of all types of sensation to painful or non-painful stimulation (total numbness in the nerve distribution) |
| **Paresthesia** | Altered sensation that is not pleasant (tingling, crawling, burning, pricking, itching); the area is numb. Due to injury or severance; produced by irritation at the injury site or neuroma at the severed end |
| **Dysesthesia** | Unpleasant painful abnormal sensation, spontaneous or evoked; numbness with burning, stabbing or burrowing pain, or phantom pain |
| **Hyperesthesia** | Increased sensitivity to stimulus |
| **Hypoesthesia** | Decreased sensitivity to stimulation |
| **Hypoalgesia and hyperalgesia** | Decreased or increased response to a normally painful stimulus |
| **Ageusia** | Loss of taste |
| **Neuritis** | Inflammation of a nerve |
| **Neuralgia** | Transmission of a pain impulse along the course of the nerve |"""),
            ("Etiology: Procedures That Risk Each Nerve", """(`OMS Reference` [p960])

Injury can cause a **temporary** or a **permanent** deficit.

| Nerve | Procedures and conditions |
|---|---|
| **Inferior alveolar** | Removal of impacted mandibular third molars or any impacted mandibular tooth, mandibular molar endodontics, endosteal implant placement, visor osteotomies, alveolectomy, body, ramus and subapical osteotomies, cyst or tumour removal, mandibular resection, fractures of body and angle, preprosthetic surgery, genioplasty, gunshot wounds, osteomyelitis |
| **Lingual** | Mandibular third molar removal, excision of the sublingual or submandibular gland, iatrogenic instrumentation of the floor of mouth, lingual vestibule sulcoplasty, mandibular tumour removal, ramus osteotomies |
| **Infraorbital** | Le Fort II and III osteotomies, Caldwell-Luc, orbital osteotomies, midface and orbital fractures |"""),
            ("Incidence", """(`OMS Reference` [p960])

American Association of Oral and Maxillofacial Surgeons, **1993**, for impacted third molar removal:

- Inferior alveolar nerve injury: **1.0-7.1%**.
- Lingual nerve injury: **0.02-0.06%**."""),
        ],
        [("Paresthesia versus dysesthesia", ["Point", "Paresthesia", "Dysesthesia"], [["Quality", "Altered, not pleasant", "Unpleasant and painful"], ["Trigger", "Irritation at injury or neuroma", "Spontaneous or evoked"], ["Numbness", "Area supplied is numb", "Numbness with burning, stabbing or phantom pain"]])],
        "a cross section of a peripheral nerve showing axon, myelin, endoneurium, perineurium and epineurium.",
        [
            ("Define allodynia.", "Pain due to a stimulus that does not normally provoke pain"),
            ("Define analgesia.", "Absence of pain to a normally painful stimulus"),
            ("Define anesthesia.", "Total loss of all types of sensation"),
            ("What is paresthesia?", "Altered unpleasant sensation such as tingling or burning"),
            ("What is dysesthesia?", "Unpleasant painful abnormal sensation, spontaneous or evoked"),
            ("What is ageusia?", "Loss of taste"),
            ("Differentiate neuritis and neuralgia.", "Neuritis is inflammation; neuralgia is pain transmitted along the nerve"),
            ("IAN injury rate after impacted third molar removal?", "1.0-7.1%"),
            ("Lingual nerve injury rate?", "0.02-0.06%"),
            ("Which body reported these rates?", "AAOMS, 1993"),
            ("Which procedures risk the infraorbital nerve?", "Le Fort II and III, Caldwell-Luc, orbital osteotomy, midface fractures"),
            ("Which gland excision risks the lingual nerve?", "Sublingual or submandibular"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "neuro_ch45_classification",
        "Classification of Nerve Injuries: Seddon and Sunderland",
        "14 min read",
        [
            "Seddon (1943): neuropraxia, axonotmesis, neurotmesis; Sunderland (1978): five degrees (OMS Reference, p961).",
            "Neuropraxia: conduction block without axonal degeneration, recovery within 4 weeks, no surgery (p961).",
            "First degree has three types: anoxia (24 hours), intrafascicular oedema (about 1 week), segmental demyelination (1-2 months) (p961-p962).",
            "Second degree keeps endoneurium; third breaches endoneurium; fourth breaches perineurium; fifth divides everything (p962-p963).",
            "Microreconstructive surgery is most strongly indicated for fifth degree injury (p963).",
        ],
        "Read the layers from inside out: each higher Sunderland degree adds one more torn layer, axon, endoneurium, perineurium, epineurium.",
        (
            ["Discuss Seddon's and Sunderland's classification of nerve injuries with their prognosis."],
            ["Neuropraxia.", "Axonotmesis.", "Neurotmesis.", "Tinel's sign."],
            ["Which degree has no Wallerian degeneration?", "Which degree forms a neuroma in continuity?", "Is surgery needed for second degree injury?"],
        ),
        [
            ("Purpose of Classification", """(`OMS Reference` [p960-p961])

Classification helps the clinician to diagnose, plan management, decide the need and timing of surgery and estimate prognosis. Seddon (1943) and Sunderland (1978) proposed the most commonly used systems, applied to both motor and sensory nerves."""),
            ("Seddon's Classification (Table 45.1)", """(`OMS Reference` [p961])

- **Neuropraxia:** mild, temporary injury from compression or retraction. No axonal degeneration distal to the injury; temporary conduction block with sensory loss. Spontaneous recovery usually within 4 weeks or less; no surgery.
- **Axonotmesis:** more significant. Some axons are disrupted and undergo Wallerian degeneration distally; the general structure of the nerve stays intact. Prolonged conduction failure; first signs of recovery after 1-3 months; recovery often less than normal (paresis, hypoesthesia); sensory injuries may develop dysesthesia.
- **Neurotmesis:** complete severance or internal physiologic disruption of all layers. Wallerian degeneration of all axons; total permanent conduction block (paralysis, anesthesia). The gap fills with scar, preventing proximal sprouts from reaching distal endoneurial tubules. No recovery without surgery.

| Feature | Neuropraxia | Axonotmesis | Neurotmesis |
|---|---|---|---|
| Sunderland degree | 1st | 2nd, 3rd, 4th | 5th |
| Nerve sheath | Intact | Intact | Interrupted |
| Axons | Intact | Interrupted | Interrupted |
| Wallerian degeneration | None | Yes, partial | Yes, complete |
| Conduction failure | Transitory | Prolonged | Permanent |
| Spontaneous recovery | Complete | Partial | Poor to none |
| Time of recovery | Within 4 weeks | Months | Begins by 3 months, if any |"""),
            ("Tinel's Sign", """(`OMS Reference` [p961])

- Used earlier to indicate the start of nerve regeneration.
- Elicited by percussion over the divided nerve, giving a tingling sensation in the part supplied by the peripheral section.
- Now serial **electroneurography** diagnostic studies look for reinnervation."""),
            ("Sunderland First Degree (Neuropraxia)", """(`OMS Reference` [p961-p962])

Sunderland is based on pathophysiology and anatomy, incorporating Seddon's scheme with the amount of nerve tissue damaged and intact. First degree: conduction block, rapid and virtually complete return, no axonal degeneration.

| Type | Cause | Mechanism | Recovery |
|---|---|---|---|
| **I** | Manipulation, mild traction or compression (sagittal split ramus osteotomy, IAN repositioning, lingual nerve handling in gland excision) | Anoxia from interrupted segmental or epineurial vessels; no degeneration or demyelination | Within **24 hours** of restored circulation |
| **II** | Moderate manipulation, traction or compression | Endoneurial capillary injury causing **intrafascicular oedema** and conduction block | **1-2 days** after oedema resolves, generally **1 week** after injury |
| **III** | Severe manipulation, traction or compression | **Segmental demyelination** or mechanical disruption of the myelin sheath | Within **1-2 months**, earlier than axonal regeneration could explain |

The psychophysical response is paresthesia. **Surgery is not indicated** for first degree injuries."""),
            ("Sunderland Second Degree", """(`OMS Reference` [p962])

- Axonal injury with subsequent degeneration and regeneration; usually traction or compression with severe ischemia, intrafascicular oedema or demyelination.
- **Endoneurium, perineurium and epineurium are not disrupted.**
- Signs of sensation or function appear **2-4 months** after injury and improve over the next **8-10 months**.
- Response: initial anesthesia and Tinel's sign, then paresthesia as recovery begins.
- Complete recovery may take **12 months**.
- Microreconstructive surgery is not indicated unless an extraneurial irritant inhibits recovery."""),
            ("Sunderland Third and Fourth Degree", """(`OMS Reference` [p962-p963])

**Third degree**

- Typically traction or compression.
- Axon damaged and **endoneurium breached** (intrafascicular disorganization); perineurium and epineurium intact.
- First signs in **2-5 months**, and may take another **10 months**.
- Recovery is **never complete**: cross shunting of axons and inaccurate localization of stimuli; endoneurial fibrosis may cause intrafascicular neuroma.

**Fourth degree**

- Traction, compression, injection injury or chemical injury; injected chemicals may irreversibly damage axons and connective tissue.
- **Axon, endoneurium and perineurium disrupted, epineurium preserved**, with severe fascicular disorganization.
- Poor prognosis and high probability of a **central neuroma in continuity**."""),
            ("Sunderland Fifth Degree (Neurotmesis)", """(`OMS Reference` [p963])

- Severe disruption of the connective tissue components with considerable tissue loss.
- Mechanisms: laceration, avulsion, chemical injury.
- All components damaged: axon, endoneurium, perineurium, epineurium.
- Useful recovery unlikely; extensive fibrosis and amputation (stump) neuroma highly likely.
- Response: immediate anesthesia, then possibly Tinel's sign and paresthesia, or allodynia, hyperesthesia, hyperalgesia, sympathetically mediated pain that may become chronic.
- **Strongest indication for microreconstructive surgery.**"""),
            ("Fibre Susceptibility and Grades of Recovery", """(`OMS Reference` [p963])

- Fibres for mechanoreception (touch) are **more susceptible** to compression and ischemia than A delta and C fibres.
- After mild to moderate compression there may be loss of light and moving touch with intact pinprick and thermal discrimination.
- Recovery groups of peripheral nerves (Fig. 45.4): complete, satisfactory, incomplete, weak, no recovery."""),
        ],
        [("Sunderland degrees", ["Degree", "Layer damaged", "Prognosis"], [["1", "Conduction block only", "Complete"], ["2", "Axon", "Complete, up to 12 months"], ["3", "Axon and endoneurium", "Incomplete"], ["4", "Plus perineurium", "Poor, neuroma in continuity"], ["5", "Plus epineurium", "Unlikely without surgery"]])],
        "five nerve cross sections showing Sunderland first to fifth degree with the torn layers labelled.",
        [
            ("Who classified nerve injuries into three types?", "Seddon, 1943"),
            ("Who gave five degrees?", "Sunderland, 1978"),
            ("What is neuropraxia?", "Temporary conduction block without axonal degeneration"),
            ("Recovery time in neuropraxia?", "Within 4 weeks"),
            ("What is axonotmesis?", "Axon disruption with intact general nerve structure"),
            ("What is neurotmesis?", "Complete severance of all layers"),
            ("Which degree breaches the endoneurium first?", "Third"),
            ("Which degree preserves only the epineurium?", "Fourth"),
            ("Which degree forms a neuroma in continuity?", "Fourth (also fifth with continuity)"),
            ("How is Tinel's sign elicited?", "Percussion over the divided nerve causes tingling in its distribution"),
            ("What has replaced Tinel's sign?", "Serial electroneurography"),
            ("Which fibres are most susceptible to compression?", "Mechanoreceptive touch fibres"),
            ("First degree type II recovery?", "About 1 week"),
            ("Strongest indication for surgery?", "Fifth degree injury"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "neuro_ch45_neuroma",
        "Neuritis, Neuropathic Events and Traumatic Neuromas",
        "8 min read",
        [
            "Neuritis follows tearing, pinching or laceration with infection, osteomyelitis, herpes zoster, arsenic, lead, mercury, alcohol and vitamin deficiency (OMS Reference, p963).",
            "Four neuropathic events: collateral macrosprouting, peripheral neuroma, cervical sympathetic pathosis, central pathosis (p964).",
            "Neuromas: amputation or stump, central (in continuity) and eccentric (lateral exophytic, stellate) (p964).",
            "Stump neuroma follows fifth degree injury (p964).",
            "80% of painful neuromas are refractory to any treatment (p964).",
        ],
        "A tender nodule at an old injury site with shooting pain is a neuroma: resect it, but warn that most painful neuromas resist treatment.",
        (
            ["Describe traumatic neuromas of the trigeminal nerve."],
            ["Neuritis.", "Amputation neuroma.", "Neuroma in continuity.", "Neuropathic events after nerve injury."],
            ["Name the eccentric neuromas.", "Which vitamins are used in neuritis?", "What are the causes of toxic neuritis?"],
        ),
        [
            ("Neuritis", """(`OMS Reference` [p963])

Neuritis designates an inflammation or disease of a nerve from a variety of conditions:

- **Traumatic:** nerve torn, pinched or lacerated, especially with infection.
- **Infective:** for example osteomyelitis; also occurs in herpes zoster.
- **Toxic:** arsenic, lead, mercury and alcohol poisoning.
- Vitamin deficiencies."""),
            ("Clinical Features and Treatment of Neuritis", """(`OMS Reference` [p964])

- Deep seated, diffuse, relatively continuous pain of varying intensity; functional loss if a motor nerve is involved.
- Sensory area becomes **hyperesthetic**, unless the branch passes through a bony canal where oedema compresses it, giving hypoesthesia or anesthesia.
- May last several weeks.

**Symptomatic treatment:** analgesics, narcotics, physiotherapy, **vitamin B1, B6, B12**; hot moist towels, heated sand bags, electric pads, infrared lamp."""),
            ("Neuropathic Events After Nerve Injury", """(`OMS Reference` [p964])

Four basic events:

1. Collateral macrosprouting.
2. Peripheral neuroma.
3. Cervical sympathetic pathosis.
4. Central pathosis.

They may show as **anesthesia dolorosa, causalgia or sympathetically mediated pain, allodynia and hyperpathia**.

**Collateral macrosprouting** from the injured or, more often, adjacent uninjured nerves produces dysesthetic patterns through neuroma-like collaterals in the injured zone."""),
            ("Neuromas", """(`OMS Reference` [p964])

Disorganized microsprouting with a mass of collagen and randomly oriented small neural fascicles.

| Type | Features |
|---|---|
| **Amputation or stump** | Knobby disorganized mass of axons and collagen on the proximal stump, completely separated from the distal stump; result of fifth degree injury |
| **Central (neuroma in continuity)** | Fourth or fifth degree injury with continuity established between stumps and no breach of epineurium; fusiform expansion or fibrotic narrowing with fascicular disruption |
| **Eccentric: lateral exophytic** | Terminal knoblike outgrowth on an intact nerve; few superficial fascicles disrupted by incomplete transection or poor coaptation; recognizable breach of epineurium |
| **Eccentric: stellate** | Two or more branches at the injury site ending in adjacent soft tissue or mucosa; epineurium intact |

Two types of eccentric neuromas of the inferior alveolar nerve are seen. **80% of painful neuromas are refractory to any treatment.**"""),
        ],
        [("Types of neuroma", ["Type", "Continuity", "Epineurium"], [["Stump", "Lost", "Divided"], ["Central", "Maintained", "Not breached"], ["Lateral exophytic", "Partly", "Breached"], ["Stellate", "Branched", "Intact"]])],
        "the four neuroma types side by side: stump, central fusiform, lateral exophytic and stellate.",
        [
            ("What is neuritis?", "Inflammation or disease of a nerve"),
            ("Name causes of toxic neuritis.", "Arsenic, lead, mercury, alcohol"),
            ("Which vitamins are given?", "B1, B6, B12"),
            ("Name the four neuropathic events.", "Collateral macrosprouting, peripheral neuroma, cervical sympathetic pathosis, central pathosis"),
            ("What is a neuroma made of?", "Collagen and randomly oriented small neural fascicles"),
            ("What is a stump neuroma?", "Disorganized mass on the proximal stump after fifth degree injury"),
            ("What is a central neuroma?", "Neuroma in continuity"),
            ("Name the eccentric neuromas.", "Lateral exophytic and stellate"),
            ("Which eccentric neuroma breaches the epineurium?", "Lateral exophytic"),
            ("What proportion of painful neuromas are refractory?", "80%"),
            ("What happens to sensation when oedema compresses a nerve in a canal?", "Hypoesthesia or anesthesia"),
            ("Name clinical forms of neuropathic pain.", "Anesthesia dolorosa, causalgia, allodynia, hyperpathia"),
        ],
    ),
]
