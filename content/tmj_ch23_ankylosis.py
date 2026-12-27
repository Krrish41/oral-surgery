# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 5, Temporomandibular Joint
Chapter 23: Ankylosis of the TMJ and its Management (OMS Reference, PDF pages 376-393)

Essay topics in this file:
1. Ankylosis: definition, classification, etiopathology and pathogenesis
2. Clinical features, diagnosis, radiology, grading and sequelae
3. Surgery: condylectomy, gap and interpositional arthroplasty
4. Kaban protocol, temporalis flap and costochondral graft
5. Complications, Frey's syndrome and recurrence
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.tmj_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "tmj_ch23_definition_classification_etiology",
        "TMJ Ankylosis: Definition, Classification, Etiopathology and Pathogenesis",
        "11 min read",
        [
            "Ankylosis (Greek, stiff joint) is immobility or pathological intracapsular fibrous or bony union between condylar head and glenoid fossa (OMS Reference, p376).",
            "Classified as false or true, extra- or intra-articular, fibrous or bony, unilateral or bilateral, partial or complete (p376).",
            "Main factors are trauma (26 to 75%) and infection (44 to 68%) (Topazian 1968) (p376).",
            "Pathogenesis: hemarthrosis, calcification, obliteration of joint space during prolonged immobility; fibrous bands consolidate into bone (p378).",
            "Immobilise a reduced condylar fracture for at most 3 weeks in adults and 2 weeks in children (p378).",
        ],
        "Blood in the joint plus stillness makes bone: early movement after condylar trauma is the prevention of ankylosis.",
        (
            ["Define and classify temporomandibular joint ankylosis. Discuss its etiology and pathogenesis."],
            ["Etiopathology of TMJ ankylosis.", "Classification of ankylosis.", "Role of trauma in ankylosis."],
            ["Define ankylosis.", "Difference between true and false ankylosis?", "Maximum immobilisation of a condylar fracture in a child?"],
        ),
        [
            ("Definition and Incidence", """(`OMS Reference` [p376])

> **Ankylosis:** "Ankylosis is a Greek terminology meaning "stiff joint or the joint which cannot move". In temporomandibular joint (TMJ) ankylosis, it is basically stiffening (immobility) or pathological intracapsular fusion/union (either of fibrous tissue adhesion or bony deposition) between the head of the condyle and glenoid fossa articular area." (`OMS Reference` [p376])

- Immobility affects jaw function; hypomobility to immobility gives partial to complete inability to open the mouth.
- Incidence of intra-articular ankylosis is hard to assess; Western literature reports a decrease (better management of condylar fractures, fewer middle ear infections since antibiotics). **In India the incidence is still high.**
- Age ranges from **2 to 63 years**; onset is usually **before the age of 10**."""),
            ("Classification", """(`OMS Reference` [p376])

- False ankylosis or true ankylosis.
- Extra-articular or intra-articular.
- Fibrous or bony.
- Unilateral or bilateral.
- Partial or complete.

The extra- and intra-articular types depend mainly on the anatomical site of fusion. **Intra-articular** ankylosis is union between the articular surfaces of the TMJ; **extra-articular** ankylosis results from lesions of extra-articular structures. Union of condyle and fossa may be **fibrous or bony**, depending on the tissue."""),
            ("Etiopathology", """(`OMS Reference` [p376])

The definite cause is **unknown**. Two main predisposing factors are **trauma** and **infection** in or around the joint. Topazian (1968): **26 to 75%** follow trauma and **44 to 68%** infection.

**Table 23.1: Etiopathology of ankylosis of the TMJ** `[p377]`

| Group | Causes |
|---|---|
| **Trauma (including congenital)** | Forceps delivery at birth; hemarthrosis (direct or indirect trauma); condylar fractures, intracapsular and extracapsular; glenoid fossa fracture (rare) |
| **Infections** | Otitis media, parotitis, tonsillitis, furuncle, abscess around the joint, osteomyelitis of the jaw, actinomycosis |
| **Inflammation** | Rheumatoid arthritis, osteoarthritis, septic arthritis with hematogenous spread |
| **Rare causes** | Polyarthritis, measles |
| **Systemic diseases** | Smallpox, scarlet fever, typhoid, gonococcal arthritis, scleroderma, beriberi, Marie-Strumpell disease, ankylosing spondylitis |
| **Other causes** | Bifid condyle, prolonged trismus, prolonged immobilisation, unknown, burns |"""),
            ("Routes of Infection and Joint Disease", """(`OMS Reference` [p376, p378])

- **Joint infection secondary to septicemia:** osteomyelitis, septic sore throat, scarlet fever, tuberculosis, meningitis.
- **Direct spread** from adjacent areas: otitis media, mastoiditis, osteomyelitis of the temporal bone, parotid abscess, soft tissue abscess, skin infection, severe odontogenic submasseteric and infratemporal abscess.
- **Joint diseases** (rheumatoid arthritis, osteoarthritis, ankylosing spondylitis): degeneration, destruction of the disk and then repair, which can ankylose the joint.
- Any other degenerative disease also destroys the meniscus and narrows the joint space, bringing condyle and fossa roof into bony contact."""),
            ("Trauma as a Cause", """(`OMS Reference` [p378])

A high percentage follows trauma.

- At birth, forceps delivery; intrauterine trauma gives **congenital ankylosis**.
- Later facial injury with fracture of the condylar neck or head.
- A direct blow on the joint or chin may cause bleeding into the joint; hemorrhage starts clot organisation and bone deposition, and fusion follows if movement is not encouraged.
- **Comatose patients** with a condylar fracture are prone.
- Prolonged immobilisation of condylar fractures, especially in **children** with abundant blood supply and more hemarthrosis.
- **Recommended maximum immobilisation** after reduction of a condylar fracture: **3 weeks in adults, 2 weeks in children**."""),
            ("Pathogenesis", """(`OMS Reference` [p378])

1. Trauma causes extravasation of blood into the joint (**hemarthrosis**).
2. With prolonged immobility this predisposes to calcification and obliteration of the joint space.
3. Initial fibrous bands often progress to bony consolidation and ossification.

In intra-articular ankylosis the **meniscus is progressively destroyed**, the glenoid fossa flattens and the condylar head becomes deformed and thickened, narrowing or obliterating the joint space. Bony fusion may extend far beyond the joint to the **cranial base, sigmoid notch, zygomatic arch and coronoid process**; in the severest form to the **lateral pterygoid plate and spine of the sphenoid**."""),
        ],
        [("Fibrous versus Bony Ankylosis (tissue of union)", ["Feature", "Fibrous", "Bony"],
          [["Union", "Fibrous tissue adhesion", "Bone deposition"], ["Sequence", "Earlier stage", "Consolidation of fibrous bands"]])],
        "flowchart from trauma or infection through hemarthrosis, fibrous bands and ossification to bony ankylosis, with prevention noted as early mobilisation.",
        [
            ("Meaning of ankylosis?", "Greek for stiff joint, a joint which cannot move (OMS Reference [p376])."),
            ("Define TMJ ankylosis.", "Pathological intracapsular fibrous or bony union between condylar head and glenoid fossa (p376)."),
            ("Five ways of classifying it?", "False or true, extra or intra-articular, fibrous or bony, unilateral or bilateral, partial or complete (p376)."),
            ("Two main predisposing factors?", "Trauma and infection (p376)."),
            ("Topazian's figures?", "Trauma 26 to 75%, infection 44 to 68% (p376)."),
            ("Usual age of onset?", "Before 10 years (p376)."),
            ("Birth cause?", "Forceps delivery (p378)."),
            ("Ear causes?", "Otitis media and mastoiditis (p378)."),
            ("Immobilisation limit in adults?", "3 weeks (p378)."),
            ("Immobilisation limit in children?", "2 weeks (p378)."),
            ("First event in pathogenesis?", "Hemarthrosis (p378)."),
            ("Fate of the meniscus?", "Progressive destruction (p378)."),
            ("Severest extent of fusion?", "Lateral pterygoid plate and spine of sphenoid (p378)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "tmj_ch23_clinical_features_diagnosis_grading",
        "TMJ Ankylosis: Clinical Features, Radiology, Sawhney and CT Grading, and Sequelae",
        "13 min read",
        [
            "Diagnosis rests mainly on clinical examination: restricted or nil opening, absent protrusion on the involved side, immobile condyle and no pain (OMS Reference, p378).",
            "Unilateral childhood ankylosis: chin deviates to the affected side, which looks full and round; the unaffected side looks flat and elongated (p378).",
            "Bilateral: symmetrical micrognathia, bird face deformity, opening under 5 mm or nil (p379).",
            "Sawhney (1986) grades Type I to IV; Hakim and Metwalli (2002) give CT Classes 1 to 4 by relation to the maxillary artery and skull base (p382).",
            "Antegonial notch is seen on the orthopantomograph from depressor pull against the elevators (p379).",
        ],
        "In unilateral ankylosis the full, round side is the diseased one and the flat side is normal: examiners love this reversal.",
        (
            ["Describe the clinical features, investigations and differential features of unilateral and bilateral TMJ ankylosis."],
            ["Bird face deformity.", "Sawhney's classification.", "Radiographic features of ankylosis.", "Sequelae of untreated ankylosis."],
            ["Is ankylosis painful?", "What is the antegonial notch due to?", "Which CT class has the artery within the mass?"],
        ),
        [
            ("Basis of Diagnosis", """(`OMS Reference` [p378-p379])

Diagnosis is relatively easy and depends more on careful clinical examination than on tests.

- Restricted or nil oral opening with difficulty in mastication.
- Protrusive movement not possible on the involved side.
- Partial mobility or complete immobility of the condyle on palpation.
- **Pain is totally absent.**
- In a young patient the facial deformity helps separate unilateral from bilateral involvement.

**Diagnosis is based on** history (trauma, infection), clinical findings and radiographic findings."""),
            ("Effect of Age of Onset", """(`OMS Reference` [p378])

Manifestations vary with **severity, time of onset and duration**.

| Onset | Facial deformity | Function |
|---|---|---|
| Early joint involvement, under 15 years | Severe | Severe loss |
| Later involvement, after 15 years | Marginal or nil | Severe loss |
| After full growth is completed | None | Lost |"""),
            ("Unilateral Ankylosis", """(`OMS Reference` [p378-p379])

Seen in a child, or where onset was in childhood.

- Obvious facial asymmetry.
- **Deviation of mandible and chin to the affected side.**
- Receded chin with hypoplastic mandible on the affected side.
- **Roundness and fullness** of the face on the affected side.
- **Flatness and elongation** on the unaffected side.
- Concavity of the lower border on the affected side ending in a well-defined **antegonial notch**.
- Some oral opening may be possible; interincisal opening varies with fibrous or bony ankylosis.
- Crossbite may be seen.
- **Class II Angle malocclusion** on the affected side with unilateral posterior crossbite on the ipsilateral side.
- Condylar movements absent on the affected side."""),
            ("Bilateral Ankylosis", """(`OMS Reference` [p379])

- Interincisal opening decreases gradually.
- Mandible **symmetrical but micrognathic:** the typical **"bird face" deformity** with receding chin.
- Neck-chin angle reduced or almost absent.
- Antegonial notch accentuated **bilaterally**.
- Class II malocclusion.
- Upper incisors often protrusive with **anterior open bite**; maxilla may be narrow.
- Oral opening **less than 5 mm** or often nil.
- Multiple carious teeth and bad periodontal health.
- Severe malocclusion and crowding; many impacted teeth on radiographs."""),
            ("Radiographs and CT", """(`OMS Reference` [p379-p380])

| Investigation | What it shows |
|---|---|
| **Orthopantomograph** | Both joints for comparison; antegonial notch (from contraction of depressors acting against elevators), more pronounced in severe cases |
| **Lateral oblique view** | Anteroposterior dimension of the condylar mass; elongation of coronoid |
| **Cephalometric radiograph** | Associated skeletal deformities |
| **Posteroanterior radiograph** | Mediolateral extent of the bony mass; facial asymmetry in unilateral cases |
| **CT scan** | Surgical guide: relation to the middle cranial fossa, AP width, mediolateral depth, fractured condylar head medial to the ramus, bony fusion in reankylosis |
| **3D CT** | Life-size picture of all aspects of the deformity |"""),
            ("Radiographic Findings: Fibrous versus Bony", """(`OMS Reference` [p381])

| Feature | Fibrous ankylosis | Bony ankylosis |
|---|---|---|
| Joint space | Reduced, hazy | Completely obliterated |
| Anatomy | Head and fossa still recognisable | Distorted; deformed condylar head or complete bony consolidation replacing the space |
| Coronoid | | Elongated on the hypomobile side |"""),
            ("Grading: Sawhney (1986)", """(`OMS Reference` [p382])

**Table 23.2**

| Type | Description |
|---|---|
| **I** | Condylar head present without much distortion; fibrous adhesions make movement impossible |
| **II** | Bony fusion of the misshaped head and the articular surface; no involvement of sigmoid notch and coronoid process |
| **III** | Bony block bridging ramus and zygomatic arch; medially an atrophic dislocated fragment of the former condylar head is still found; coronoid elongated |
| **IV** | Normal anatomy of the TMJ totally destroyed by a complete bony block between ramus and skull base |"""),
            ("CT Classification: Hakim and Metwalli (2002)", """(`OMS Reference` [p382])

Groups ankylosed joints by the relation of the mass to vital structures, especially the skull base.

| Class | CT appearance |
|---|---|
| **1** | Unilateral or bilateral; condyle and glenoid fossa keep their original shape; maxillary artery in normal relation to the mass |
| **2** | Unilateral or bilateral, between condyle and fossa or temporal bone; maxillary artery in normal relation |
| **3** | Distance from maxillary artery to medial pole of condyle less than on the normal side, or artery runs within the mass; best seen on **coronal CT** |
| **4** | Mass fused to the skull base with extensive bone, especially from the medial condyle; close to pterygoid plates, carotid and jugular foramina and foramen spinosum; no normal anatomy; best on **axial CT** |"""),
            ("Sequelae of Untreated Ankylosis", """(`OMS Reference` [p382])

- Normal facial growth and development affected.
- Speech impairment.
- Nutritional impairment.
- Respiratory distress (tongue falls back in sleep), especially in bilateral cases with severe micrognathia (**obstructive sleep apnea syndrome**).
- Malocclusion.
- Poor oral hygiene.
- Multiple carious and impacted teeth."""),
        ],
        [("Unilateral versus Bilateral Ankylosis", ["Feature", "Unilateral", "Bilateral"],
          [["Chin", "Deviated to affected side", "Central, receded (bird face)"], ["Face", "Full on affected, flat on unaffected side", "Symmetrical micrognathia"],
           ["Opening", "Some may be possible", "Under 5 mm or nil"], ["Antegonial notch", "Affected side", "Both sides"], ["Sleep apnea", "Less likely", "Likely with severe micrognathia"]])],
        "frontal and profile sketches of unilateral and bilateral ankylosis, and Sawhney Types I to IV as four small joint diagrams.",
        [
            ("Is true ankylosis painful?", "No, pain is totally absent (OMS Reference [p378])."),
            ("Age limit for severe facial deformity?", "Onset under 15 years (p378)."),
            ("Chin deviation in unilateral ankylosis?", "Towards the affected side (p378)."),
            ("Which side looks flat?", "The unaffected side (p378)."),
            ("Malocclusion in unilateral cases?", "Class II on affected side with ipsilateral posterior crossbite (p379)."),
            ("Name of the bilateral deformity?", "Bird face deformity (p379)."),
            ("Oral opening in bilateral cases?", "Less than 5 mm or nil (p379)."),
            ("Antegonial notch is caused by?", "Depressor muscles acting against the elevators (p379)."),
            ("View for mediolateral extent?", "Posteroanterior radiograph (p380)."),
            ("Sawhney Type II?", "Bony fusion of misshaped head and articular surface, sigmoid notch and coronoid free (p382)."),
            ("Sawhney Type IV?", "Complete bony block between ramus and skull base (p382)."),
            ("Hakim and Metwalli Class 3?", "Artery closer to the medial pole or running within the mass (p382)."),
            ("Best view for Class 4?", "Axial CT (p382)."),
            ("Dangerous sleep sequel?", "Obstructive sleep apnea from tongue fall (p382)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "tmj_ch23_condylectomy_gap_interpositional_arthroplasty",
        "Management of TMJ Ankylosis: Condylectomy, Gap Arthroplasty and Interpositional Arthroplasty",
        "13 min read",
        [
            "Treatment is always surgical, and early correction is highly desirable (OMS Reference, p382).",
            "Three basic methods: condylectomy, gap arthroplasty, interpositional arthroplasty (p382).",
            "Condylectomy suits fibrous ankylosis with little deformity of the head (p383).",
            "Gap arthroplasty: two horizontal cuts below the old joint space, nothing interposed, gap at least 1 cm (p384).",
            "Topazian reported 53% recurrence with gap arthroplasty; a barrier lowers it (p384).",
        ],
        "A gap must be as wide medially as laterally: a medial bone bridge is the classic route to reankylosis.",
        (
            ["Discuss the aims of surgery and the surgical management of temporomandibular joint ankylosis."],
            ["Gap arthroplasty.", "Interpositional arthroplasty.", "Condylectomy.", "Interpositional materials.", "Aims of surgery in ankylosis."],
            ["Minimum gap?", "Indication for condylectomy?", "Effect of bilateral condylectomy?", "Name three autogenous interpositional materials."],
        ),
        [
            ("Principles, Strategy and Aims", """(`OMS Reference` [p382])

The treatment is **always surgical**; early correction is highly desirable for satisfactory function.

**Strategy depends on:** age of onset; extent of ankylosis; unilateral or bilateral involvement; associated facial deformity.

**Aims and objectives**

- Release the ankylosed mass and create a gap to mobilise the joint.
- Create a functional joint: improve nutrition, improve oral hygiene, allow necessary dental treatment.
- Reconstruct the joint and restore lost vertical height of the ramus.
- Prevent reankylosis.
- Restore the normal facial growth pattern (functional matrix theory, adaptive growth centre).
- Improve esthetics and rehabilitate (cosmetic surgery later, as a second phase).

**Basic methods:** condylectomy, gap arthroplasty, interpositional arthroplasty. Most can be done through a **preauricular incision** alone; **Popowich's incision** is chosen for its advantages, with an additional submandibular incision for graft fixation when needed."""),
            ("Condylectomy", """(`OMS Reference` [p383])

**Indication:** fibrous ankylosis with the joint space obliterated by fibrous bands but **little deformity of the condylar head**; after exposure, the fossa roof and condylar head are still distinguishable.

1. Preauricular incision and exposure.
2. Insert a special **condylar retractor** to protect the vital structures medial to the neck, before cutting.
3. **Horizontal osteotomy with a bur at the condylar neck.**
4. Carefully separate the sectioned head from the superior fibrous attachments and remove it.
5. Smoothen the ramal stump.
6. Close in layers.

**Effects:** unilateral condylectomy tends to deviate the mandible to the operated side on opening; bilateral causes **anterior open bite** from loss of ramal height. After mobilisation and arthroplasty, an alloplast can be used to maintain joint space, occlusion and movement."""),
            ("Gap Arthroplasty", """(`OMS Reference` [p383-p384])

**Why:** in extensive bony ankylosis a broad thick mass obliterates joint, sigmoid notch and coronoid; old structures cannot be identified (the fossa roof, which is the floor of the middle cranial fossa), so mobilisation at joint level is difficult or impossible.

> **Gap arthroplasty:** "The term gap arthroplasty is therefore used to describe the operation, in which the level of section is **below that of the previous joint space** and in which, **no substance is interposed** between the two cut bony surfaces." (`OMS Reference` [p384])

1. Two horizontal osteotomy cuts.
2. Remove the bony wedge between them, creating a gap between fossa roof and ramus.
3. **Minimum gap at least 1 cm** to prevent reankylosis; the width of bone removed is crucial.
4. The block usually cannot be removed in one piece, especially medially near the **internal maxillary artery**: thin the medial bone with a large round bur, then remove with hand chisel or osteotome.
5. Make the gap **equal laterally and medially** to avoid medial reankylosis by bone contact."""),
            ("Interpositional Arthroplasty", """(`OMS Reference` [p384])

Recurrence is less likely when something is interposed between the two raw bone surfaces. **Topazian** compared the two and reported **53% recurrence with gap arthroplasty**.

Interpositional arthroplasty creates a gap **and** inserts a barrier (autogenous or alloplastic) to reduce the risk of fusion and maintain the vertical height of the ramus.

**Table 23.3: Interpositional materials**

| Autogenous | Heterogeneous | Alloplasts |
|---|---|---|
| Cartilaginous grafts: costochondral, metatarsal, sternoclavicular, auricular cartilage | Chromatized submucosa of pig bladder | Metallic: tantalum foil or plate, 316L stainless steel, titanium, gold |
| Temporal muscle | Lyophilized bovine cartilage (still under research) | Nonmetallic: Silastic, Teflon, acrylic, nylon, Proplast, ceramic implants |
| Temporal fascia, fascia lata, dermis | | |"""),
            ("Artificial Replacement of the Joint", """(`OMS Reference` [p384])

- Prefabricated condylar prostheses of steel, vitallium or titanium, Proplast, Teflon and others have been used extensively.
- Fossa liners with specially constructed TMJ prostheses reconstruct the entire joint; commercially available or custom made."""),
        ],
        [("Three Operations Compared", ["Feature", "Condylectomy", "Gap arthroplasty", "Interpositional arthroplasty"],
          [["Indication", "Fibrous, little deformity", "Extensive bony mass", "Bony mass, to prevent recurrence"],
           ["Level of cut", "Condylar neck", "Below old joint space", "Gap plus barrier"],
           ["Interposed material", "Optional alloplast", "None", "Autogenous or alloplastic"],
           ["Main drawback", "Deviation or open bite", "Recurrence 53% (Topazian)", "Donor site or implant issues"]])],
        "bony ankylotic mass with two horizontal osteotomy cuts and a gap of at least 1 cm, beside the same gap filled with an interposed flap or graft.",
        [
            ("Is there a medical treatment?", "No, treatment is always surgical (OMS Reference [p382])."),
            ("Three basic operations?", "Condylectomy, gap arthroplasty, interpositional arthroplasty (p382)."),
            ("Usual incision?", "Preauricular, preferably Popowich's (p382)."),
            ("Indication for condylectomy?", "Fibrous ankylosis without much deformity of the head (p383)."),
            ("Level of the condylectomy cut?", "Condylar neck (p383)."),
            ("Effect of unilateral condylectomy?", "Deviation to the operated side on opening (p383)."),
            ("Effect of bilateral condylectomy?", "Anterior open bite (p383)."),
            ("Define gap arthroplasty.", "Section below the old joint space with nothing interposed (p384)."),
            ("Minimum gap?", "At least 1 cm (p384)."),
            ("Artery at risk medially?", "Internal maxillary artery (p384)."),
            ("Recurrence with gap arthroplasty?", "53% (Topazian) (p384)."),
            ("Two aims of interposition?", "Prevent fusion and maintain ramal height (p384)."),
            ("Autogenous cartilage sources?", "Costochondral, metatarsal, sternoclavicular, auricular (p384)."),
            ("Heterogeneous materials?", "Chromatized pig bladder submucosa, lyophilized bovine cartilage (p384)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "tmj_ch23_kaban_protocol_temporalis_costochondral",
        "Kaban's Protocol, Temporalis Myofascial Flap and Costochondral Graft Reconstruction",
        "10 min read",
        [
            "Kaban, Perrott and Fisher (1990): early surgery, aggressive resection of at least 1 to 1.5 cm, coronoidectomy, temporalis lining, costochondral graft, early physiotherapy, long follow-up (OMS Reference, p384-p387).",
            "Contralateral coronoidectomy is needed if maximum incisal opening stays under 35 mm after the ipsilateral side (p387).",
            "Temporalis flap is axial, based on the middle and deep temporal arteries and veins (p387).",
            "Costochondral graft: 5th, 6th or 7th rib through an inframammary incision with at least 1.5 cm of costochondral junction (p388).",
            "Keep 0.5 to 1 cm between graft and glenoid fossa; physiotherapy for at least 6 months (p387-p388).",
        ],
        "After the gap is made, measure the opening: 35 mm is the line that decides whether the other coronoid also has to go.",
        (
            ["Describe Kaban's protocol for the management of temporomandibular joint ankylosis."],
            ["Costochondral graft.", "Temporalis myofascial flap.", "Role of coronoidectomy in ankylosis."],
            ["Who proposed the protocol and when?", "Which ribs are harvested?", "Duration of physiotherapy?"],
        ),
        [
            ("Kaban, Perrott and Fisher Protocol (1990)", """(`OMS Reference` [p384, p387])

1. **Early surgical intervention.**
2. **Aggressive resection:** gap of at least **1 to 1.5 cm**; special attention to fusion on the medial ramus, where an old malunited condylar fragment may be attached.
3. **Ipsilateral coronoidectomy and temporalis myotomy:** the coronoid is usually elongated. After gap arthroplasty, remove it separately or in the same cut from the same extraoral incision, cutting from the sigmoid notch to the anterior border of the ramus and severing the temporalis attachment. The assistant checks opening; if **maximum interincisal opening exceeds 35 mm**, the other side is not needed.
4. **Contralateral coronoidectomy and temporalis myotomy** through an intraoral incision if maximum opening is **less than 35 mm**.
5. **Lining of the glenoid fossa with temporalis fascia.**
6. **Reconstruction of the ramus with a costochondral graft.**
7. **Early mobilisation and aggressive physiotherapy** for at least **6 months**.
8. **Regular long-term follow-up.**
9. **Cosmetic surgery later**, when growth is complete."""),
            ("Why the Coronoid is Excised", """(`OMS Reference` [p387])

- Release of jaw movement is quite dramatic on completing the coronoidectomy.
- Excise the coronoid rather than release it and let temporalis pull it up: unless removed, it can reattach and cause **reankylosis**."""),
            ("Temporalis Myofascial Flap", """(`OMS Reference` [p387])

- Temporalis fascia with a varying thickness of muscle, harvested as an **axial flap** based on the **middle and deep temporal arteries and veins**.
- Dependable blood supply, proximity to the TMJ and an arc of rotation that can be altered by basing it inferiorly or posteriorly make it versatile for lining the glenoid fossa.
- Used as interpositional material after release of ankylosis."""),
            ("Costochondral Graft: Goals and Technique", """(`OMS Reference` [p388])

**Three goals:** replicate structurally normal joint anatomy; provide functional articulation; establish an area where adaptive growth can occur (in children).

1. Harvest through an **inframammary incision**: **5th, 6th or 7th rib**. If two ribs are needed, some advocate leaving an intervening rib.
2. Take the **costochondral junction** with a length of rib; total length depends on the ramus height to be restored.
3. Include a **minimum of 1.5 cm** of costochondral junction.
4. Carve it to simulate the condylar head.
5. Fix on the **lateral aspect of the ramus** with screws or transosseous wires.
6. Keep a **gap of 0.5 to 1 cm** between graft and fossa for free movement without friction."""),
            ("Costochondral Graft: Disadvantages", """(`OMS Reference` [p388, p391])

- Increased operating time.
- Additional surgical site.
- Donor site morbidity: pneumothorax, pleural tear, pleuritic pain.
- Graft overgrowth.
- Possible reankylosis."""),
        ],
        [("Temporalis Flap versus Costochondral Graft", ["Feature", "Temporalis flap", "Costochondral graft"],
          [["Role", "Lines the glenoid fossa", "Rebuilds ramus and condyle"], ["Source", "Adjacent, same field", "5th to 7th rib"],
           ["Aim", "Interpositional material", "Adaptive growth in children"], ["Listed drawbacks", "None given", "Donor morbidity, overgrowth"]])],
        "ramus after resection and coronoidectomy with a costochondral graft screwed to its lateral surface, temporalis flap lining the fossa and a 0.5 to 1 cm gap.",
        [
            ("Who gave the protocol?", "Kaban, Perrott and Fisher, 1990 (OMS Reference [p384])."),
            ("Extent of resection?", "At least 1 to 1.5 cm (p387)."),
            ("Incisal opening threshold?", "35 mm (p387)."),
            ("Route for contralateral coronoidectomy?", "Intraoral incision (p387)."),
            ("Line of the coronoid cut?", "Sigmoid notch to anterior border of ramus (p387)."),
            ("Blood supply of temporalis flap?", "Middle and deep temporal vessels (p387)."),
            ("How long is physiotherapy?", "At least 6 months (p387)."),
            ("Three goals of costochondral grafting?", "Normal anatomy, functional articulation, adaptive growth (p388)."),
            ("Incision for rib harvest?", "Inframammary (p388)."),
            ("Ribs used?", "5th, 6th or 7th (p388)."),
            ("Minimum costochondral junction?", "1.5 cm (p388)."),
            ("Gap between graft and fossa?", "0.5 to 1 cm (p388)."),
            ("Chest complications?", "Pneumothorax, pleural tear, pleuritic pain (p388)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "tmj_ch23_complications_frey_syndrome_recurrence",
        "Complications of Ankylosis Surgery, Frey's Syndrome and Reankylosis",
        "10 min read",
        [
            "Anesthesia is difficult: awake blind intubation, small mandible, altered larynx position and risk of tongue fall after extubation (OMS Reference, p391).",
            "Operative risks: hemorrhage from temporal, transverse facial, inferior alveolar and maxillary vessels, ear canal and facial nerve damage, entry into the middle cranial fossa (p391).",
            "Frey's (auriculotemporal nerve) syndrome: gustatory sweating and flushing; Minor's starch iodine test is positive (p392-p393).",
            "Radiation for severe Frey's syndrome needs 50 Gy; tympanic neurectomy is a safe outpatient option (p393).",
            "Reankylosis: inadequate gap, missed medial stump, graft fracture or loosening, poor fossa lining, poor physiotherapy, child's osteogenic potential (p393).",
        ],
        "Most causes of reankylosis are under the surgeon's and physiotherapist's control: gap, medial stump, graft fixation, lining and exercises.",
        (
            ["Enumerate the complications of ankylosis surgery and discuss the causes of recurrence."],
            ["Frey's syndrome.", "Recurrence of TMJ ankylosis.", "Anesthetic problems in ankylosis.", "Starch iodine test."],
            ["Which nerve is involved in Frey's syndrome?", "Intubation of choice?", "Commonest reason for reankylosis in the text's list?"],
        ),
        [
            ("Complications During Anesthesia", """(`OMS Reference` [p391])

- The mouth cannot open, so **awake blind intubation** is needed, requiring cooperation that is hard to obtain from younger patients.
- Small mandible and altered position of the larynx make intubation a problem.
- **Aspiration** of blood clot, tooth or foreign body at extubation, as the throat cannot be packed before surgery.
- The tongue may fall back and obstruct the airway after extubation."""),
            ("Complications During Surgery", """(`OMS Reference` [p391-p392])

- **Hemorrhage:** superficial temporal vessels, transverse facial artery, inferior alveolar vessel, internal maxillary vessels, pterygoid venous plexus.
- Damage to the external auditory meatus.
- Damage to zygomatic and temporal branches of the facial nerve.
- Damage to the glenoid fossa with entry into the **middle cranial fossa**.
- Damage to the auriculotemporal nerve.
- Damage to the parotid gland.
- Damage to teeth while opening the jaws with a jaw stretcher."""),
            ("Postoperative Complications", """(`OMS Reference` [p392])

- Infection.
- Open bite.
- Recurrence of ankylosis."""),
            ("Frey's Syndrome (Auriculotemporal Nerve Syndrome)", """(`OMS Reference` [p392-p393])

Frey described localised **gustatory sweating and flushing** following a gunshot wound and suppurative parotitis. It may follow parotid or TMJ surgery, a facial wound or parotid abscess.

**Features**

- Pain in the auriculotemporal nerve distribution.
- Gustatory sweating, occasionally erythema.
- Flushing on the affected side with sweating within the hairline, the periauricular region and beneath the pinna.

**Minor's starch iodine test** (positive)

1. Paint the skin with iodine, castor oil and absolute alcohol.
2. Dust corn starch on the dried painted area.
3. A positive test is evoked after the patient chews a lemon wedge for **5 minutes**."""),
            ("Treatment of Frey's Syndrome", """(`OMS Reference` [p393])

| Group | Measure | Notes |
|---|---|---|
| Topical | Commercial antiperspirants | Only for milder symptoms |
| Topical | Anticholinergic (glycopyrrolate) | Use with caution; not on cut or infected skin; contraindicated in diabetic patient and in cardiovascular, CNS, renal or hepatic disease |
| Radiation | **50 Gy** | Only very symptomatic cases when others fail or are contraindicated |
| Surgical | Skin excision | Localised small areas |
| Surgical | Auriculotemporal nerve section | May not be permanent |
| Surgical | Tympanic neurectomy | Safe, outpatient |"""),
            ("Recurrence of TMJ Ankylosis", """(`OMS Reference` [p393])

Recurrence is distressing to patient and surgeon. Causes given:

- Inadequate gap between the fragments.
- Missing the medial condylar stump and leaving it behind.
- Fracture of the costochondral graft.
- Loosening of the graft from inadequate fixation to the ramus.
- Inadequate coverage of the glenoid fossa surface.
- Inadequate postoperative physiotherapy.
- Higher osteogenic potential and periosteal osteogenic power in **children**."""),
        ],
        [("Causes of Reankylosis by Origin", ["Origin", "Causes listed (p393)"],
          [["Surgery", "Inadequate gap; medial condylar stump left; inadequate fossa coverage"],
           ["Graft", "Fracture; loosening from poor fixation"],
           ["Aftercare", "Inadequate physiotherapy"],
           ["Patient", "Higher osteogenic potential in children"]])],
        "flowchart of causes of reankylosis, and a face outline showing the area of gustatory sweating in Frey's syndrome.",
        [
            ("Intubation in ankylosis?", "Awake blind intubation (OMS Reference [p391])."),
            ("Why is aspiration a risk?", "The throat cannot be packed before surgery (p391)."),
            ("Vessels that may bleed?", "Superficial temporal, transverse facial, inferior alveolar, internal maxillary, pterygoid plexus (p391)."),
            ("Facial nerve branches at risk?", "Temporal and zygomatic (p391)."),
            ("Three postoperative complications?", "Infection, open bite, recurrence (p392)."),
            ("Other name for Frey's syndrome?", "Auriculotemporal nerve syndrome (p392)."),
            ("Cardinal symptom?", "Gustatory sweating with flushing (p393)."),
            ("Test used?", "Minor's starch iodine test (p393)."),
            ("Stimulus in the test?", "Chewing a lemon wedge for 5 minutes (p393)."),
            ("Topical anticholinergic?", "Glycopyrrolate (p393)."),
            ("Radiation dose?", "50 Gy (p393)."),
            ("Safe outpatient operation?", "Tympanic neurectomy (p393)."),
            ("Why do children recur more?", "Higher osteogenic and periosteal potential (p393)."),
        ],
    ),
]
