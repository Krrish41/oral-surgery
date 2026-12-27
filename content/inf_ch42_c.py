# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 13, Orofacial Infections
Chapter 42: Orofacial and Neck Infections and their Management (OMS Reference, PDF pages 851-903), part C

Essay topics in this file:
9. Secondary Fascial Spaces: Temporal, Parotid, Masticatory and Submasseteric Space Infections
10. Pterygomandibular, Lateral Pharyngeal, Retropharyngeal and Peritonsillar Spaces
11. Pericoronitis and Pericoronal Abscess
12. Ludwig's Angina: Definition, Etiology, Microbiology, Clinical Features and Spread
13. Ludwig's Angina: Principles of Treatment, Airway, Drainage, Antibiotics and Protocol
14. Life-Threatening Complications: Carotid Sheath, Brain Abscess, Meningitis, Mediastinitis and Cavernous Sinus Thrombophlebitis
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_ch29_principles import _likely

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 9
    {
        "id": "inf_ch42_secondary_spaces_temporal_parotid_masticatory_submasseteric",
        "title": "Secondary Fascial Spaces: Temporal, Parotid, Masticatory and Submasseteric Space Infections",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "10 min read",
        "key_points": [
            "Temporal space involvement is secondary to the pterygopalatine and infratemporal spaces; two pouches: superficial (between temporal fascia and temporalis) and deep (deep to temporalis and skull); incision well above the hairline at 45 degrees to the zygomatic arch (OMS Reference, p882).",
            "Parotid space infection is blood-borne or retrograde through Stenson's duct; extension from odontogenic infection is difficult because the gland is strongly attached to the parotid fascia; drain by a retromandibular external incision (p882-p884).",
            "Masticatory spaces: pterygomandibular, submasseteric, superficial temporal and deep temporal, divided by the ramus into lateral and medial compartments (p884).",
            "Submasseteric abscess: from lower third molars (pericoronitis of vertical and distoangular teeth or distal subperiosteal spread), moderate masseteric swelling, almost complete trismus, fluctuation cannot be elicited; low-grade osteomyelitis of the lateral cortical plate with sequestrum may follow (p885-p886).",
            "Drainage: intraoral vertical incision over the lower anterior ramus (may be inefficient) or extraoral incision behind the angle by Hilton's method when the mouth cannot be opened (p886)."
        ],
        "clinical_pearl": "A submasseteric abscess is not fluctuant because the muscle lies between the pus and the surface; look for angle tenderness, near-total trismus and fever, and drain extraorally behind the angle if the mouth will not open.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the surgical anatomy, clinical features and drainage of the submasseteric space abscess.",
                     "Discuss the masticatory spaces and the secondary fascial spaces involved in odontogenic infection."],
                    ["Submasseteric space abscess.",
                     "Parotid space infection.",
                     "Temporal space abscess.",
                     "Masticatory spaces.",
                     "Drainage of the parotid abscess."],
                    ["Name the two temporal pouches.",
                     "Why is odontogenic infection of the parotid space rare?",
                     "What divides the masticatory space into compartments?",
                     "What complication follows a submasseteric abscess in the ramus?",
                     "Which incision drains a parotid abscess?"])
            },
            {
                "title": "2. Temporal Space",
                "content": """(`OMS Reference` [p882]; Figs 42.31, 42.32)

**Involvement:** secondary to the initial involvement of the **pterygopalatine and infratemporal spaces.**

**Surgical anatomy:** temporal pouches are the fascial spaces related to the **temporalis muscle;** two in number: (1) **superficial temporal space,** between the **temporal fascia and the temporalis muscle;** (2) **deep temporal space,** **deep to the temporalis and the skull.** Below the level of the zygomatic arch the superficial and deep pouches **communicate directly with the infratemporal and pterygopalatine fossae.**

**Clinical features:** **pain and trismus** are usually present; swelling over the temporal region may or may not be present. (Fig. 42.31: MRI of a 6-year-old child with a left temporal abscess from periapical pathology of the lower left second deciduous molar, ascending infection after involving the masticatory space.)

**Incision and drainage** (Fig. 42.32): an **extraoral incision in the temporal region, well above the hairline, at 45 degrees to the zygomatic arch;** the **hemostat is inserted above and below the temporalis muscle.**"""
            },
            {
                "title": "3. Parotid Space",
                "content": """(`OMS Reference` [p882-p884]; Figs 42.33, 42.34)

**Involvement:** the infections are either **blood-borne** or **retrograde through Stenson's duct.** The gland is **strongly attached to its fascial covering (parotid fascia) with very little intervening loose connective tissue,** so extension of odontogenic infection into the parotid space is usually very difficult. **Contiguity:** the gland is contiguous to the **submasseteric, pterygomandibular and lateral pharyngeal spaces;** rarely an odontogenic infection reaches it from one of these.

**Boundaries:** formed by **splitting of the superficial layer of deep cervical fascia** around the gland; lies **posterior to the masticatory space;** inferiorly the **stylomandibular ligament** separates it from the mandibular space. **Contents:** **parotid gland and parotid lymph nodes, facial nerve, retromandibular vein, external carotid artery.**

**Clinical features** `[p884]`: **severe pain, referred to the ear, accentuated by eating;** because of this, patients take inadequate fluids and may be **severely dehydrated.** **Swelling over the masseter** from the zygomatic arch to the lower border of the mandible, anteriorly to the anterior ramus border, posteriorly into the retromandibular region. The **ear lobe appears everted or lifted up.** **Pus escapes from Stenson's duct when the gland is milked.**

**Incision and drainage:** an **external approach, a retromandibular incision,** because pus is usually in **numerous loculations within the glandular parenchyma** and a wider exploration is needed. The skin incision lies **behind the posterior border of the mandible from the inferior aspect of the ear lobule to just above the mandible;** sinus forceps with **blunt dissection** reach the parotid fascia; the parts of the gland are explored with the forceps; a rubber drain is secured to the skin.

**Spread:** communications between the parotid and submandibular spaces exist via **anterior branches of the posterior facial vein;** infection can spread to the **submasseteric, pterygomandibular and lateral pharyngeal spaces.**"""
            },
            {
                "title": "4. Masticatory Spaces",
                "content": """(`OMS Reference` [p884-p885]; Figs 42.35, 42.36)

The masticatory spaces comprise: (i) **pterygomandibular,** (ii) **submasseteric,** (iii) **temporal (superficial temporal),** (iv) **deep temporal or subtemporal** spaces. All are well differentiated and communicate with other fascial spaces such as the **buccal, submandibular and parapharyngeal** spaces; infection from one compartment may spread to any other. **Of the muscles of mastication, only the outer surface of the masseter and the inner surface of the medial pterygoid are covered by true fascia.**

The masticatory spaces are **divided by the ramus of the mandible into a lateral compartment and a medial compartment.**

The masticatory space is formed by **splitting of the investing fascia into superficial and deep layers,** defining its lateral and medial extent. The **superficial layer** lies along the lateral surface of the masseter and lower half of temporalis and, superiorly, **fuses with the periosteum of the zygoma and the temporalis fascia.** The **deep layer** passes along the **medial surface of the pterygoid muscles** before attaching to the **base of the skull.** It borders the **parotid space posteriorly, the parapharyngeal space medially, and the submandibular and sublingual spaces inferiorly.**"""
            },
            {
                "title": "5. Submasseteric Space",
                "content": """(`OMS Reference` [p885-p886])

The masseter has **three layers, fused anteriorly but easily separated posteriorly.** There is a potential space in the substance of the muscle **between the middle and deep heads;** the bony insertion is firm above and below, but the intermediate fibers have only a loose attachment, so **pus can separate them from bone easily.** Pus **between the ramus of the mandible and the masseter** produces a submasseteric space abscess.

**Involvement:** usually from the **lower third molars:** (i) **pericoronitis related to vertical and distoangular third molars,** or (ii) a **periapical abscess spreading subperiosteally in a distal direction.** The **buccinator attachment probably discourages backward extension of pericoronal infection** when the crown lies anterior to this muscle barrier. **Inferior extension** is limited by the firm attachment of the masseter to the lower border of the ramus; **forward spread beyond the anterior border of the ramus** is restricted by the **anterior tail of the temporalis tendon.**

**Boundaries:** **anterior:** anterior border of masseter and buccinator; **posterior:** parotid gland and posterior part of masseter; **inferior:** attachment of masseter to the lower border of the mandible; **medial:** lateral surface of the ramus; **lateral:** medial surface of the masseter.

**Contents:** masseteric nerve, superficial temporal artery, transverse facial artery; the muscles of mastication (masseter, lateral and medial pterygoids, insertion of temporalis), the ramus and posterior mandible, and branches of the mandibular division (buccal, lingual, inferior alveolar nerves).

**Clinical features** `[p885-p886]`: **moderate external facial swelling confined to the outline of the masseter** (lower border of the mandible to the zygomatic arch; anterior border of masseter to the posterior mandibular border); **tenderness over the angle of the mandible;** **almost complete limitation of mouth opening;** **fluctuation may be absent, and if present cannot be elicited because the muscle lies between pus and surface;** **pyrexia and malaise.** The **ramus depends more on overlying muscle blood supply than the body** (inferior alveolar artery), so bone denuded of periosteum may become ischemic: **low-grade osteomyelitis of the lateral cortical plate with sequestrum formation;** subperiosteal new bone deposition is common; **necrosis of the muscle** can also occur.

**Incision and drainage** `[p886]`

1. **Intraoral approach:** a **vertical incision over the lower part of the anterior border of the ramus,** deep to bone; sinus forceps passed along the **lateral surface of the ramus downwards and backwards;** drain secured by a suture. The abscess is usually below the level of the incision, not dependent, so **drainage may be inefficient.**
2. **Extraoral approach:** when the mouth cannot be opened, an incision in the skin **behind the angle of the mandible** opens the abscess by **Hilton's method;** rubber drain, suture, dressing."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Temporal pouches?** Superficial (between temporal fascia and temporalis) and deep (deep to temporalis and skull) `[p882]`.
* **Temporal incision?** Above the hairline, 45 degrees to the zygomatic arch `[p882]`.
* **Why is parotid involvement rare?** Gland tightly bound to parotid fascia with little loose connective tissue `[p882]`.
* **Parotid drainage incision?** Retromandibular, behind the posterior mandibular border `[p884]`.
* **Ear lobe in parotid abscess?** Everted or lifted `[p884]`.
* **Masticatory space divided by?** Ramus into lateral and medial compartments `[p884]`.
* **Submasseteric source?** Lower third molar pericoronitis or distal subperiosteal spread `[p885]`.
* **Late bone change?** Low-grade osteomyelitis of the lateral cortical plate with sequestrum `[p886]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Temporal space secondary to?** *Pterygopalatine and infratemporal spaces* `[p882]`.
* **Temporal symptoms?** *Pain and trismus* `[p882]`.
* **Parotid infection routes?** *Blood-borne or retrograde through Stenson's duct* `[p882]`.
* **Parotid contents?** *Gland, nodes, facial nerve, retromandibular vein, external carotid artery* `[p883]`.
* **Stylomandibular ligament separates?** *Parotid space from the mandibular space* `[p883]`.
* **Parotid pain?** *Referred to the ear, worse on eating* `[p884]`.
* **Parotid-submandibular link?** *Anterior branches of the posterior facial vein* `[p884]`.
* **Masseter heads where pus gathers?** *Between the middle and deep heads* `[p885]`.
* **Forward limit of a submasseteric abscess?** *Anterior tail of the temporalis tendon* `[p885]`.
* **Contents of the submasseteric space?** *Masseteric nerve, superficial temporal artery, transverse facial artery* `[p885]`.
* **Fluctuation?** *Cannot be elicited; muscle lies over pus* `[p885]`.
* **Intraoral incision flaw?** *Below the level of the pus; not dependent* `[p886]`."""
            },
            {
                "title": "Must-Draw Diagram: Masticatory Spaces",
                "content": "Draw in exam: a coronal section of the face at the ramus with the masseter lateral to the ramus (submasseteric space), the medial pterygoid medially (pterygomandibular space), the temporalis above with the superficial and deep temporal pouches, and the parotid behind. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Temporal, Parotid and Submasseteric Space Infections",
                "headers": ["Feature", "Temporal", "Parotid", "Submasseteric"],
                "rows": [
                    ["Source", "Secondary to infratemporal and pterygopalatine spaces", "Blood-borne or retrograde via Stenson's duct; rarely from adjacent spaces", "Lower third molar pericoronitis or distal subperiosteal periapical spread"],
                    ["Features", "Pain and trismus; swelling may be absent", "Severe pain referred to ear, everted ear lobe, pus from Stenson's duct", "Moderate masseteric swelling, angle tenderness, almost complete trismus, no fluctuation"],
                    ["Drainage", "Extraoral above hairline, 45 degrees to the arch", "Retromandibular external incision with exploration of loculations", "Intraoral vertical incision on lower anterior ramus, or extraoral behind the angle (Hilton's)"],
                    ["Source", "OMS Reference [p882]", "OMS Reference [p882-p884]", "OMS Reference [p885-p886]"]
                ]
            }
        ],
        "must_draw": "Draw a coronal section of the face at the ramus showing the submasseteric, pterygomandibular and temporal pouches and the parotid space.",
        "viva_questions": [
            "Describe the temporal spaces and their drainage. (Answer: Superficial and deep temporal pouches around temporalis, communicating below the arch with the infratemporal and pterygopalatine fossae; extraoral incision above the hairline at 45 degrees to the arch with a hemostat above and below temporalis. [p882])",
            "How does the parotid space become infected? (Answer: Blood-borne or retrograde through Stenson's duct; odontogenic spread is rare because of the tight parotid fascia, but possible from the submasseteric, pterygomandibular or lateral pharyngeal spaces. [p882-p883])",
            "Give the boundaries and contents of the parotid space. (Answer: Splitting of the superficial layer of deep cervical fascia, behind the masticatory space, stylomandibular ligament inferiorly; contains the gland, parotid nodes, facial nerve, retromandibular vein, external carotid artery. [p883])",
            "List the clinical features of parotid abscess. (Answer: Severe pain referred to the ear and worse on eating, dehydration, swelling over masseter extending retromandibularly, lifted ear lobe, pus from Stenson's duct on milking. [p884])",
            "How is a parotid abscess drained? (Answer: Retromandibular skin incision from below the ear lobule to above the mandible, blunt dissection with sinus forceps to the parotid fascia and exploration of the gland, rubber drain. [p884])",
            "How may parotid infection spread? (Answer: To the submandibular space via anterior branches of the posterior facial vein, and to the submasseteric, pterygomandibular and lateral pharyngeal spaces. [p884])",
            "What are the masticatory spaces? (Answer: Pterygomandibular, submasseteric, superficial temporal and deep temporal spaces, divided by the ramus into lateral and medial compartments. [p884])",
            "How is the masticatory space formed? (Answer: By splitting of the investing fascia into a superficial layer on the masseter and temporalis and a deep layer on the medial pterygoid muscles attached to the skull base. [p885])",
            "Which spaces border the masticatory space? (Answer: Parotid posteriorly, parapharyngeal medially, submandibular and sublingual inferiorly. [p885])",
            "What causes a submasseteric abscess? (Answer: Lower third molar pericoronitis (vertical, distoangular) or a periapical abscess spreading distally under the periosteum. [p885])",
            "What limits extension of a submasseteric abscess? (Answer: Masseter attachment inferiorly and the anterior tail of the temporalis tendon anteriorly; buccinator discourages backward extension of pericoronal infection. [p885])",
            "Describe the clinical features of a submasseteric abscess. (Answer: Moderate swelling confined to the masseter outline, angle tenderness, almost complete trismus, no elicitable fluctuation, pyrexia and malaise. [p885])",
            "What bone complications can follow? (Answer: Low-grade osteomyelitis of the lateral cortical plate with sequestrum, subperiosteal new bone, muscle necrosis. [p886])",
            "Describe the intraoral and extraoral drainage of the submasseteric space. (Answer: Vertical incision over the lower anterior ramus with forceps down the lateral ramus (may drain inefficiently); or a skin incision behind the angle by Hilton's method when the mouth cannot open. [p886])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 10
    {
        "id": "inf_ch42_pterygomandibular_lateral_pharyngeal_retropharyngeal_peritonsillar",
        "title": "Pterygomandibular, Lateral Pharyngeal, Retropharyngeal and Peritonsillar Spaces: Anatomy, Features and Drainage",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "13 min read",
        "key_points": [
            "Pterygomandibular space: most often from pericoronitis of the mandibular third molar, contaminated IANB needle or PSA block; severe trismus, little external swelling, dysphagia, palate midline displaced to the unaffected side; drained intraorally by a 1.5 cm vertical incision at the anterior-medial ramus (OMS Reference, p886-p887).",
            "Parapharyngeal spaces (lateral pharyngeal and retropharyngeal) form a ring around the pharynx and are the major pathway for neck and mediastinal spread (p887).",
            "Lateral pharyngeal space is a cone with its base at the skull base and apex at the greater horn of the hyoid, divided by the styloid process into anterior and posterior compartments; infection is extremely serious because of the carotid sheath (p887).",
            "Retropharyngeal space continues into the retroesophageal space to T6 with no midline attachments (p889-p890); peritonsillar abscess (quinsy) gives a muffled hot potato voice (p890).",
            "Table 42.4: trismus is extreme in pterygomandibular, moderate in lateral pharyngeal and some in peritonsillar space infection (p886)."
        ],
        "clinical_pearl": "Posterior compartment lateral pharyngeal infection shows little trismus and dominant septicemia, while the anterior compartment gives marked trismus; any persistent swelling after drainage of a peritonsillar abscess should alert you to carotid sheath involvement.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the surgical anatomy, clinical features and surgical drainage of the lateral pharyngeal space infection.",
                     "Discuss the pterygomandibular, retropharyngeal and peritonsillar space infections of odontogenic origin."],
                    ["Pterygomandibular space abscess.",
                     "Lateral pharyngeal space abscess.",
                     "Retropharyngeal abscess.",
                     "Peritonsillar abscess (quinsy).",
                     "Differences between pterygomandibular, lateral pharyngeal and peritonsillar space infections (Table 42.4)."],
                    ["Name the boundaries of the pterygomandibular space.",
                     "Name the compartments of the lateral pharyngeal space.",
                     "What is quinsy?",
                     "Which voice is characteristic of peritonsillar abscess?",
                     "What is Lincoln's highway of the neck?"])
            },
            {
                "title": "2. Pterygomandibular Space",
                "content": """(`OMS Reference` [p886-p888]; Table 42.4, Figs 42.37, 42.38)

**Involvement:** most frequently **pericoronitis related to the mandibular third molar;** a **contaminated needle used for an inferior alveolar nerve block;** at times a maxillary third molar after a **posterior superior alveolar nerve block.**

**Boundaries:** **lateral:** medial surface of the ramus; **medial:** lateral surface of the medial pterygoid; **posterior:** parotid gland (deep portion); **anterior:** pterygomandibular raphe; **superior:** lateral pterygoid forms the roof; the space just below it communicates with the pharyngeal spaces.

**Contents:** lingual nerve, mandibular nerve, inferior alveolar (mandibular) artery, mylohyoid nerve and vessels, loose areolar connective tissue.

**Clinical features** `[p887]`: established cases **do not cause much swelling of the face over the submandibular region,** but there is **severe limitation of mouth opening;** tenderness over swollen soft tissue **medial to the anterior border of the ramus;** **dysphagia;** **medial displacement of the lateral wall of the pharynx;** redness and edema around the third molar; **midline of the palate displaced to the unaffected side and the uvula swollen;** difficulty in breathing.

**Incision and drainage** (Fig. 42.38): the abscess tends to point at the anterior border of the ramus and is easily drained **intraorally** `[p887]`:

- **Intraoral:** a **vertical incision about 1.5 cm long on the anterior and medial aspect of the ramus;** sinus forceps inserted into the cavity, opened, closed and withdrawn; rubber drain sutured.
- **Extraoral:** a skin incision **below the angle of the mandible;** sinus forceps inserted towards the **medial side of the ramus, upward and backward;** the drain is inserted from an intraoral approach and sutured.

**Spread** `[p887]`: superiorly along the medial ramus to the **infratemporal fossa and beneath the temporal fascia;** posteriorly to the **lateral pharyngeal space** and then the **retropharyngeal space;** around the front of the ramus to the **buccal space;** around the front of the ramus extending **anteroinferiorly below the lower border and under the superior constrictor to the submandibular space.**

**Table 42.4: main features of pterygomandibular, lateral pharyngeal and peritonsillar space** `[p886]`

| Feature | Pterygomandibular space | Lateral pharyngeal space | Peritonsillar space |
|---|---|---|---|
| Anatomy | Between mandible and medial pterygoid | Between medial pterygoid and superior constrictor | Between superior constrictor and mucous membrane |
| Limitation of opening | Extreme | Moderate | Some |
| External swelling | Little | None | None |
| Swelling in mouth and throat | Swelling over the medial aspect of the anterior border of the ramus | Swelling over the pillars of fauces, little swelling on the superior constrictor | Swelling over the pillars of fauces and most of the superior constrictor |"""
            },
            {
                "title": "3. Lateral Pharyngeal Space: Anatomy and Involvement",
                "content": """(`OMS Reference` [p887-p889]; Figs 42.39, 42.40)

**Parapharyngeal spaces** include the lateral pharyngeal and retropharyngeal spaces. They are the **major pathways for spread of head and neck infections,** form a **"ring" around the pharynx,** and together form a pathway for spread of orofacial infection into the **neck and mediastinum.** They communicate directly with the **submandibular space anteroinferiorly** and the **retromandibular space posteriorly** `[p887]`.

**Lateral pharyngeal space:** a potential **cone-shaped space or cleft, base uppermost at the base of the skull, apex at the greater horn of the hyoid bone.** The **styloid process** divides it into **anterior and posterior compartments.** Infection is **extremely serious** owing to its intimate relationship with the **carotid sheath.**

**Involvement** `[p887-p888]`: from an **abscess extending backwards from the mandibular third molar area;** by **backward spread from sublingual, submandibular and pterygomandibular space infections;** **lateral spread from a tonsillar abscess;** **surgical displacement of a mandibular third molar distally under the lingual flap and backwards into the space,** or a third molar root dislodged through a hole in the lingual plate. The boundary walls do not permit easy communication with adjacent spaces; infection passes most easily between the lateral pharyngeal and submandibular spaces **by tracking along the styloglossus muscle.** A **weak zone in the posterior part of the fascia around the submandibular salivary gland, medial to the stylomandibular ligament,** exists: **rupture of a submandibular abscess into the parapharyngeal space at this point may result in rapid onset of respiratory embarrassment.**

**Boundaries** `[p888]`

- **Superiorly:** base of the skull; petrous portion of the temporal bone with foramen lacerum and jugular foramen.
- **Inferiorly:** hyoid bone (submandibular gland and posterior belly of digastric).
- **Anteriorly:** pterygomandibular raphe.
- **Laterally:** ascending ramus of the mandible, insertion of medial pterygoid, medial surface of the deep lobe of the parotid with their fascia.
- **Medially:** pharyngeal wall (palatal muscles at nasopharynx level; superior and middle constrictors and stylopharyngeus, covered by buccopharyngeal fascia, at oropharynx level).
- **Posteriorly:** styloid muscles, upper part of the carotid sheath, prevertebral fascia, foramen lacerum and jugular foramen.
- The spaces **separate the muscles of mastication from the muscles of deglutition.** Some surgeons include a downward continuation around the carotid sheath as far as the **thoracic inlet** (inferior constrictor and esophagus medially, lateral lobe of thyroid anteriorly, sternocleidomastoid and superior belly of omohyoid laterally).

**Contents** `[p888-p889]`: **anterior compartment:** lymph nodes, ascending pharyngeal artery, facial artery, loose areolar connective tissue. **Posterior compartment:** **carotid sheath (internal jugular vein, internal carotid artery, vagus nerve), glossopharyngeal nerve, spinal accessory nerve, hypoglossal nerve, cervical sympathetic trunk.**"""
            },
            {
                "title": "4. Lateral Pharyngeal Space: Clinical Features, Drainage and Spread",
                "content": """(`OMS Reference` [p889])

**Clinical features:** a **grave picture** because of **generalized septicemia and respiratory embarrassment due to edema of the larynx;** malaise and pyrexia.

- **Anterior compartment, extraoral:** **brawny induration of the face above the angle of the mandible,** extending down to the submandibular region and up to the parotid region; external swelling less extensive; **subtle swelling in the lateral neck just above the hyoid between the posterior belly of digastric and sternocleidomastoid,** where the space is closest to the skin. **Intraoral:** swollen anterior lateral pharyngeal wall **pushing the soft palate and palatine tonsil towards the midline;** **marked trismus;** severe pain from pus between the medial pterygoid and superior constrictor; **dysphagia.**
- **Posterior compartment:** the picture is dominated by **septicemia;** **usually little or no trismus;** slight pain; internal swelling of the lateral pharyngeal wall **behind the palatopharyngeal arch.**

**Incision and drainage**

- **Extraoral approach (1):** an incision **along the anterior border of sternocleidomastoid from below the angle of the mandible to the middle third of the submandibular gland;** the fascia behind the gland is incised and a **curved hemostat** is directed **medially behind the mandible, superiorly and slightly posteriorly** until the abscess is reached; rubber drain sutured to the skin.
- **Extraoral approach (2):** a **3 to 5 cm incision low over the submandibular space, just superior and parallel to the hyoid bone,** posterior end over the anterior border of sternocleidomastoid. Dissect through skin, subcutaneous tissue, superficial fascia and platysma to expose the **superficial (anterior) layer of deep cervical fascia;** identify the submandibular gland and posterior belly of digastric; by finger dissection identify the angle of the mandible, hyoid bone and sternocleidomastoid; carry the dissection **just posterior to the posterior belly of digastric in a superior, medial and posterior direction.** The dissection is complete when the surgeon **palpates the endotracheal tube medially, the ipsilateral transverse processes of the vertebrae posteromedially and the carotid sheath posterolaterally.** Use **only gentle force** to avoid rupturing the pharyngeal mucosa, as infected tissues are friable.
- **Intraoral approach:** a **vertical incision over the pterygomandibular raphe;** sinus forceps or curved hemostat passed through the raphe **along the medial surface of the mandible, medial to the medial pterygoid and just lateral to the superior constrictor,** then divided posteriorly to the pus pocket.

**Spread:** (i) **upwards** through the **foramen ovale, foramen lacerum and jugular foramen** at the skull base, producing **brain abscess, meningitis or sinus thrombosis;** (ii) **downwards into the carotid sheath towards the mediastinum,** the pathway Mosher called the **"Lincoln's highway" of the neck.**"""
            },
            {
                "title": "5. Retropharyngeal Space (Prevertebral Space)",
                "content": """(`OMS Reference` [p889-p890])

> **Retropharyngeal space:** "It is a **potential midline space between the pharyngobasilar fascia,** which attaches the pharyngeal constrictors to the base of skull, **and prevertebral fascia.**" (`OMS Reference` [p889])

**Involvement:** extension of infection **from the lateral pharyngeal space.**

**Boundaries:** laterally, the **carotid sheath.** It is continuous with the **retroesophageal space into the posterior mediastinum to the level of the 6th thoracic vertebra.** There are **no midline attachments,** permitting **unimpeded inferior extension of inflammatory and neoplastic processes into the mediastinum.**

**Clinical features:** usually a **preceding or concurrent acute throat infection;** **painful deglutition;** if the swelling is marked or low in the pharynx, **obstructive symptoms (snoring, choking, dyspnea, stertorous breathing);** **unilateral cervical adenitis** on the affected side is always seen; **the voice is the same as in quinsy.**

**Incision and drainage:** divided for convenience into (a) **suprahyoid** and (b) **infrahyoid** portions.

- **(a) Suprahyoid:** the same incision as for the lateral pharyngeal space; approached through the lateral pharyngeal space by blunt finger dissection until the surgeon palpates the **contralateral transverse processes of the vertebrae, the endotracheal tube from its posterior aspect, and if necessary the opposite carotid artery.**
- **(b) Infrahyoid:** if the space is involved below the hyoid, the **posterior end of the low submandibular incision is extended inferiorly along the anterior border of sternocleidomastoid.** After passing deep to the anterior layer of deep cervical fascia, **retract the sternocleidomastoid posterolaterally to expose the carotid sheath;** bluntly dissect the loose tissue between the carotid sheath and esophagus **medially and posteriorly to expose the visceral fascia** (surrounding trachea, esophagus and thyroid); follow it with the finger into the retropharyngeal space. **Multiple soft drains** are placed in the superior and inferior portions of the retropharyngeal space and in the lateral pharyngeal space."""
            },
            {
                "title": "6. Peritonsillar Abscess (Quinsy)",
                "content": """(`OMS Reference` [p890]; see Fig. 42.39)

> **Peritonsillar abscess (quinsy):** "It is a **localized infection in the connective tissue bed between the tonsil and the superior constrictor muscle,** between the anterior and posterior pillars of fauces." (`OMS Reference` [p890])

**Involvement:** infection from the **depth of the tonsillar crypt or supratonsillar fossa;** as a **complication of acute pericoronal abscess,** in which case the abscess points **near the lower pole of the tonsil.**

**Clinical features:** the patient **looks ill, anoxic and dehydrated;** **pain on one side of the throat radiating to the ear;** **dysphagia;** limitation of mouth opening may not be pronounced; **speech is difficult, especially in bilateral cases, with a peculiar muffled "hot potato in mouth" voice;** **drooling of saliva;** a fully developed abscess gives a **large tense swelling of the anterior pillar of the fauces and a bulge in the soft palate** on the affected side, which in extreme cases reaches the midline and **pushes the uvula downwards and forwards until it impinges against the opposite tonsil;** **coated tongue with marked fetor oris.**

**Incision and drainage:** with a **guarded knife and sinus forceps** inserted into the **most prominent part of the soft palate, where fluctuation is maximal.**

**Spread:** edema may affect the **base of the tongue, epiglottis and aryepiglottic fold.** In **3 to 5 days** the mass becomes fluctuant and ruptures, usually **through the anterior tonsillar pillar.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Commonest cause of pterygomandibular infection?** Pericoronitis of the mandibular third molar; also contaminated IANB needle `[p886]`.
* **Hallmark of pterygomandibular infection?** Extreme trismus with little external swelling `[p886-p887]`.
* **Parapharyngeal spaces form?** A ring around the pharynx, route to neck and mediastinum `[p887]`.
* **Lateral pharyngeal shape?** Cone: base at skull base, apex at greater horn of hyoid, split by the styloid process `[p887]`.
* **Danger in the lateral pharyngeal space?** Carotid sheath proximity `[p887]`.
* **Posterior compartment picture?** Septicemia, little trismus `[p889]`.
* **Mosher's Lincoln's highway?** Carotid sheath route to the mediastinum `[p889]`.
* **Quinsy voice?** Muffled hot potato in mouth voice `[p890]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Pterygomandibular roof?** *Lateral pterygoid* `[p886]`.
* **Pterygomandibular anterior boundary?** *Pterygomandibular raphe* `[p886]`.
* **Palate and uvula in pterygomandibular infection?** *Midline displaced to the unaffected side; uvula swollen* `[p887]`.
* **Intraoral incision length?** *About 1.5 cm vertical, anterior and medial ramus* `[p887]`.
* **Tracking route between lateral pharyngeal and submandibular spaces?** *Along the styloglossus* `[p888]`.
* **Weak zone?** *Posterior fascia around the submandibular gland, medial to the stylomandibular ligament* `[p888]`.
* **Anterior compartment contents?** *Nodes, ascending pharyngeal artery, facial artery, areolar tissue* `[p888]`.
* **Posterior compartment contents?** *Carotid sheath, IX, XI, XII and cervical sympathetic trunk* `[p888-p889]`.
* **Surface landmark for external swelling?** *Between posterior belly of digastric and sternocleidomastoid above the hyoid* `[p889]`.
* **Dissection end-points?** *Endotracheal tube, transverse processes, carotid sheath* `[p889]`.
* **Retropharyngeal limit?** *Continuous with retroesophageal space to T6* `[p889]`.
* **Quinsy drainage?** *Guarded knife at the most fluctuant soft palate point* `[p890]`.
* **Quinsy ruptures in?** *3 to 5 days, through the anterior tonsillar pillar* `[p890]`."""
            },
            {
                "title": "Must-Draw Diagram: Parapharyngeal Spaces",
                "content": "Draw in exam: an axial section at the oropharynx with the pterygomandibular space (ramus to medial pterygoid), the lateral pharyngeal space (medial pterygoid to superior constrictor) split by the styloid, the peritonsillar space, and the retropharyngeal space behind the pharynx; mark the carotid sheath. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Pterygomandibular versus Lateral Pharyngeal versus Peritonsillar Space (Table 42.4)",
                "headers": ["Feature", "Pterygomandibular", "Lateral pharyngeal", "Peritonsillar"],
                "rows": [
                    ["Anatomy", "Between mandible and medial pterygoid", "Between medial pterygoid and superior constrictor", "Between superior constrictor and mucous membrane"],
                    ["Limitation of opening", "Extreme", "Moderate", "Some"],
                    ["External swelling", "Little", "None", "None"],
                    ["Swelling in mouth and throat", "Medial aspect of the anterior border of the ramus", "Pillars of fauces, little on the superior constrictor", "Pillars of fauces and most of the superior constrictor"],
                    ["Source", "OMS Reference [p886]", "OMS Reference [p886]", "OMS Reference [p886]"]
                ]
            },
            {
                "title": "Anterior versus Posterior Compartment of the Lateral Pharyngeal Space",
                "headers": ["Feature", "Anterior compartment", "Posterior compartment"],
                "rows": [
                    ["Contents", "Lymph nodes, ascending pharyngeal and facial arteries, areolar tissue", "Carotid sheath, glossopharyngeal, spinal accessory, hypoglossal nerves, cervical sympathetic trunk"],
                    ["Trismus", "Marked", "Little or none"],
                    ["Picture", "Brawny induration above the angle, tonsil pushed to the midline, dysphagia", "Dominated by septicemia, slight pain, swelling behind the palatopharyngeal arch"],
                    ["Source", "OMS Reference [p888-p889]", ""]
                ]
            }
        ],
        "must_draw": "Draw an axial oropharyngeal section with the pterygomandibular, lateral pharyngeal, peritonsillar and retropharyngeal spaces and the carotid sheath.",
        "viva_questions": [
            "What are the causes of pterygomandibular space infection? (Answer: Pericoronitis of the mandibular third molar, contaminated needle of an inferior alveolar nerve block, maxillary third molar after a posterior superior alveolar nerve block. [p886])",
            "Give the boundaries and contents of the pterygomandibular space. (Answer: Lateral ramus, medial medial pterygoid, posterior deep parotid, anterior pterygomandibular raphe, roof lateral pterygoid; lingual nerve, mandibular nerve, inferior alveolar artery, mylohyoid nerve and vessels. [p886])",
            "Describe the clinical features of pterygomandibular space infection. (Answer: Severe trismus with little external swelling, tenderness medial to the anterior ramus, dysphagia, medial pharyngeal wall displacement, palate midline displaced and uvula swollen, difficulty breathing. [p887])",
            "How is the pterygomandibular space drained? (Answer: Intraorally by a 1.5 cm vertical incision at the anterior and medial ramus with sinus forceps; or extraorally below the angle with forceps up and back medial to the ramus. [p887])",
            "How does pterygomandibular infection spread? (Answer: To the infratemporal fossa and beneath the temporal fascia, to the lateral and retropharyngeal spaces, to the buccal space, and to the submandibular space. [p887])",
            "Compare the pterygomandibular, lateral pharyngeal and peritonsillar spaces. (Answer: Trismus extreme, moderate, some; external swelling little, none, none; anatomy between mandible and medial pterygoid, medial pterygoid and superior constrictor, superior constrictor and mucosa. [p886])",
            "Describe the lateral pharyngeal space. (Answer: Cone with base at the skull base and apex at the greater horn of the hyoid, divided by the styloid process into two compartments; separates masticatory from deglutition muscles; very serious because of the carotid sheath. [p887-p888])",
            "How does the lateral pharyngeal space become infected? (Answer: Backward extension from the mandibular third molar, spread from sublingual, submandibular or pterygomandibular spaces, tonsillar abscess, displacement of a third molar or its root; weak zone behind the submandibular gland fascia. [p887-p888])",
            "List the boundaries of the lateral pharyngeal space. (Answer: Skull base above, hyoid below, pterygomandibular raphe in front, ramus, medial pterygoid and deep parotid lateral, pharyngeal wall medial, styloid muscles, carotid sheath and prevertebral fascia behind. [p888])",
            "Describe the clinical features of lateral pharyngeal space infection. (Answer: Septicemia and laryngeal edema; anterior compartment: brawny induration above the angle, tonsil pushed to the midline, marked trismus, dysphagia; posterior compartment: septicemia, little trismus. [p889])",
            "Describe the extraoral drainage of the lateral pharyngeal space. (Answer: Incision 3-5 cm parallel and above the hyoid or along sternocleidomastoid, through platysma to the deep fascia, dissection behind the posterior belly of digastric superiorly, medially and posteriorly to palpate the tube, transverse processes and carotid sheath, gently. [p889])",
            "How may lateral pharyngeal infection spread? (Answer: Upward through the foramen ovale, lacerum and jugular foramen to brain abscess, meningitis or sinus thrombosis; downward in the carotid sheath to the mediastinum (Lincoln's highway). [p889])",
            "Describe the retropharyngeal space and its drainage. (Answer: Midline space between pharyngobasilar and prevertebral fascia continuous to T6; suprahyoid drained through the lateral pharyngeal route; infrahyoid by extending the incision along sternocleidomastoid to the visceral fascia; multiple soft drains. [p889-p890])",
            "What is a peritonsillar abscess and how is it drained? (Answer: Infection of the bed between the tonsil and superior constrictor, between the pillars; drained with a guarded knife and sinus forceps at the most fluctuant part of the soft palate. [p890])",
            "Describe the clinical features of quinsy. (Answer: Ill, anoxic, dehydrated patient, one-sided throat pain to the ear, dysphagia, hot potato voice, drooling, tense anterior pillar swelling pushing the uvula, fetor oris. [p890])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 11
    {
        "id": "inf_ch42_pericoronitis_pericoronal_abscess",
        "title": "Pericoronitis and Pericoronal Abscess: Definition, Etiology, Clinical Features and Spread",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "5 min read",
        "key_points": [
            "Definition: an inflammatory process involving the soft tissue covering of the crown of partially erupted or unerupted teeth (OMS Reference, p890).",
            "Etiology: teeth prevented from eruption for a prolonged time, such as malpositioned or impacted teeth, mostly mandibular third molars; trauma to the overlying gingiva from opposing cusps is the commonest etiology (p890-p891).",
            "Stages: acute, subacute and chronic; many pericoronal infections are suppurative and some ulcerative (classical ulcerative pericoronitis is due to Vincent's infection) (p891).",
            "Bilateral concurrent pericoronitis predisposes to infectious mononucleosis or Vincent's infection (p891).",
            "Spread: vestibular abscess against the second or third molar, buccal space, submandibular, pterygomandibular and submasseteric spaces (p891)."
        ],
        "clinical_pearl": "Cusp indentations on the swollen gingival pad, fetor oris, trismus and tender submandibular nodes mark acute pericoronitis; bilateral cases should prompt thinking of infectious mononucleosis or Vincent's infection.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Define pericoronitis. Discuss its etiology, clinical features, spread and management.",
                     "Describe the spread of pericoronal infection."],
                    ["Pericoronitis.",
                     "Acute pericoronal abscess.",
                     "Spread of pericoronal infection.",
                     "Classification of pericoronitis."],
                    ["Define pericoronitis.",
                     "Which tooth is most often involved?",
                     "Name the stages of pericoronitis.",
                     "Which infection causes classical ulcerative pericoronitis?",
                     "Name two spaces involved by pericoronal spread."])
            },
            {
                "title": "2. Definition, Etiology and Stages",
                "content": """(`OMS Reference` [p890-p891])

**Word meaning:** "peri" means surrounding, "coronos" pertaining to the crown, "itis" inflammation: **inflammation of the surrounding tissues of the tooth.**

> **Pericoronitis:** "an inflammatory process involving the soft tissue covering of the crown of partially erupted or unerupted teeth." (`OMS Reference` [p890])

**Etiology:** usually in teeth **prevented from eruption for a prolonged time,** such as **malpositioned or impacted teeth, mostly mandibular third molars** `[p890]`. **Bilateral concurrent pericoronitis predisposes infectious mononucleosis or Vincent's infection.** **Trauma to the overlying gingiva from the cusps of an opposing tooth is the most common etiology** associated with inflammation due to bacterial invasion `[p891]`.

**Stages:** (a) **acute,** (b) **subacute,** (c) **chronic.** Many pericoronal infections are **suppurative and some are ulcerative:** **classical ulcerative pericoronitis is due to Vincent's infection;** acute herpetic gingivostomatitis may start around the lower third molar and spread forward and backward onto the fauces and soft palate `[p891]`."""
            },
            {
                "title": "3. Clinical Features and Spread",
                "content": """(`OMS Reference` [p891])

**Acute:** **well localized dull pain;** **swollen, red, tender gingival pad;** **pus discharge from underneath the gingival pad;** **fetor oris;** **indentations of the cusps of the upper teeth;** slight discomfort on swallowing; **restriction of oral opening;** **enlarged tender submandibular lymph glands on the affected side.** Also **facial swelling, limitation of oral opening, severe throbbing pain interfering with sleep, discomfort on swallowing;** **constitutional symptoms: pyrexia, malaise, anorexia;** regional lymph nodes palpable, enlarged and tender. If untreated it is most likely to **spread to adjacent tissue spaces.**

**Subacute:** well localized dull pain, swollen red tender gum pad, pus discharge, fetor oris, cusp indentations, slight discomfort on swallowing, difficulty in oral opening, enlarged tender submandibular nodes.

**Chronic:** **recurrent episodes of infection:** (i) **asymptomatic,** (ii) **occasional mild discomfort or bad taste due to pus discharge,** (iii) **subacute or acute exacerbations.**

**Spread of untreated pericoronal infection**

- Submucosally to form a **vestibular abscess against the mandibular second or third molar;** may discharge as an **intraoral sinus.**
- On the outer surface of the buccinator, causing a **buccal space abscess.**
- Into the **submandibular, pterygomandibular and submasseteric spaces.**
- Rarely down to the lower border of the mandible **behind the depressor anguli oris** and bursting through the skin (if not incised)."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Define pericoronitis.** Inflammation of the soft tissue covering the crown of partially erupted or unerupted teeth `[p890]`.
* **Commonest tooth?** Mandibular third molar `[p890]`.
* **Commonest etiology?** Trauma to the gingiva by opposing cusps with bacterial invasion `[p891]`.
* **Classical ulcerative pericoronitis?** Vincent's infection `[p891]`.
* **Bilateral pericoronitis suggests?** Infectious mononucleosis or Vincent's infection `[p891]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Peri, coronos, itis?** *Around, crown, inflammation* `[p890]`.
* **Stages?** *Acute, subacute, chronic* `[p891]`.
* **Acute signs?** *Dull pain, red tender gingival pad, pus, fetor oris, cusp indentations, trismus, tender nodes* `[p891]`.
* **Constitutional features?** *Pyrexia, malaise, anorexia* `[p891]`.
* **Chronic form?** *Asymptomatic or bad taste, with exacerbations* `[p891]`.
* **Spread to cheek?** *Outer surface of buccinator, buccal space abscess* `[p891]`.
* **Rare skin burst site?** *Lower border behind depressor anguli oris* `[p891]`."""
            },
            {
                "title": "Must-Draw Diagram: Spread of Pericoronal Infection",
                "content": "Draw in exam: a lower third molar with its operculum, and arrows to the vestibular abscess, buccal space, submandibular, pterygomandibular and submasseteric spaces. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Acute versus Subacute versus Chronic Pericoronitis",
                "headers": ["Stage", "Features"],
                "rows": [
                    ["Acute", "Localized dull pain, swollen red tender pad, pus, fetor oris, cusp indentations, trismus, tender submandibular nodes, fever, malaise, anorexia; spreads to spaces if untreated"],
                    ["Subacute", "Localized dull pain, tender gum pad, pus, fetor oris, difficulty in opening, tender nodes"],
                    ["Chronic", "Recurrent episodes: asymptomatic, occasional discomfort or bad taste, acute exacerbations"],
                    ["Source", "OMS Reference [p891]"]
                ]
            }
        ],
        "must_draw": "Draw a lower third molar with its soft tissue cover and the routes of pericoronal spread.",
        "viva_questions": [
            "Define pericoronitis. (Answer: An inflammatory process involving the soft tissue covering of the crown of partially erupted or unerupted teeth. [p890])",
            "What is the etiology of pericoronitis? (Answer: Teeth prevented from eruption, malpositioned or impacted, mostly mandibular third molars; trauma to the gingiva by opposing cusps with bacterial invasion. [p890-p891])",
            "What does bilateral concurrent pericoronitis predispose to? (Answer: Infectious mononucleosis or Vincent's infection. [p891])",
            "Classify pericoronitis. (Answer: Acute, subacute and chronic; suppurative or ulcerative. [p891])",
            "What causes classical ulcerative pericoronitis? (Answer: Vincent's infection; acute herpetic gingivostomatitis may also start around the lower third molar. [p891])",
            "Describe the acute clinical features. (Answer: Localized dull pain, swollen red tender gingival pad with pus, fetor oris, cusp indentations, swallowing discomfort, restricted opening, tender submandibular nodes, plus pyrexia, malaise and anorexia. [p891])",
            "Describe the chronic form. (Answer: Recurrent episodes, asymptomatic or with mild discomfort or bad taste, with subacute or acute exacerbations. [p891])",
            "Describe the spread of pericoronal infection. (Answer: Vestibular abscess and intraoral sinus, buccal space abscess, submandibular, pterygomandibular and submasseteric spaces, rarely through the skin behind depressor anguli oris. [p891])",
            "Which space complicates pericoronal abscess near the tonsil? (Answer: Peritonsillar abscess, pointing near the lower pole of the tonsil. [p890])",
            "Which spaces are involved when a pericoronal infection extends from erupting mandibular third molars (Ludwig's angina etiology)? (Answer: Submandibular, buccal, sublingual and pterygomandibular spaces. [p892])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 12
    {
        "id": "inf_ch42_ludwigs_angina_definition_etiology_microbiology_clinical_features",
        "title": "Ludwig's Angina: Definition, Etiology, Pathology, Microbiology, Clinical Features, Spread and Fate",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "12 min read",
        "key_points": [
            "Ludwig's angina: massive, firm, brawny cellulitis or induration with an acute toxic stage, involving simultaneously the submandibular, sublingual and submental spaces bilaterally; only bilateral involvement is the classical entity (OMS Reference, p891).",
            "Described by Wilhelm Friedreich von Ludwig (1836); the term was coined by Camerer in 1837; angina from the Latin angere, to choke; three Fs: feared, rarely fluctuant, often fatal (p891).",
            "Odontogenic cause in the majority (90% in some studies), most commonly mandibular second and third molars; streptococci, potent hyaluronidase producers, are associated with classical Ludwig's angina (p892).",
            "Clinical: toxic dehydrated patient, board-like nonpitting bilateral submandibular and submental swelling extending to the clavicles, raised tongue, trismus, drooling, stridor as an alarming sign; death by asphyxia within 10-24 hours if untreated (p893).",
            "Mortality dropped from almost 75% to 4% with newer antibiotics (p895)."
        ],
        "clinical_pearl": "Stridor in Ludwig's angina signals glottic edema from backward spread and needs emergency airway intervention; the classical disease is bilateral and involves all three spaces, so a unilateral massive cellulitis is not Ludwig's angina.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Define Ludwig's angina. Discuss its etiology, clinical features, spread and management.",
                     "Describe the spaces involved, microbiology and complications of Ludwig's angina."],
                    ["Ludwig's angina: etiology and clinical features.",
                     "Spread of Ludwig's angina.",
                     "Why does Ludwig's angina commonly arise from the mandibular second and third molars?",
                     "Microbiology of Ludwig's angina.",
                     "Fate of Ludwig's angina."],
                    ["Define Ludwig's angina.",
                     "Who coined the term Ludwig's angina?",
                     "Name the spaces involved.",
                     "What are the three Fs of Ludwig's angina?",
                     "What is the alarming sign of glottic edema?"])
            },
            {
                "title": "2. Possible Untoward Complications and Definition of Ludwig's Angina",
                "content": """(`OMS Reference` [p891-p892])

**Possible untoward or life-threatening complications of orofacial infection** `[p891]`:

- **Related to the lower jaw:** **Ludwig's angina; descending deep cellulitis of the neck resulting in mediastinitis; carotid sheath invasion.**
- **Related to the upper jaw:** **intracranial complications** (cavernous sinus thrombosis, brain abscess, dural meningitis, osteomyelitis of the skull); **retrobulbar cellulitis with the possibility of blindness.**

> **Ludwig's angina:** "the name given to a massive, firm, brawny cellulitis/induration, and acute, toxic stage, involving simultaneously, the submandibular, sublingual and submental spaces bilaterally." (`OMS Reference` [p891])

Only **bilateral involvement of these spaces** is the classical entity; all other presentations, however massive, are not Ludwig's angina. First described by **Wilhelm Friedreich von Ludwig (1836).** The term was **coined by Camerer in 1837,** who presented cases including the classical description. **Angina** comes from the Latin **angere,** meaning suffocation or choking sensation; Ludwig died of throat inflammation in 1865. Von Ludwig presented a case of Franklin NN, treated successfully. General medical personnel knew it by **three "F"s: it was to be feared, it rarely becomes fluctuant, and it was often fatal** `[p891]`.

**Other terminologies** `[p892]`: **Morbus strangulatorius** (printed as "Marbus strangulatorius"; the choking effect); **angina maligna;** **garrotillo** (Spanish for hangman's noose)."""
            },
            {
                "title": "3. Etiology",
                "content": """(`OMS Reference` [p892])

- **Odontogenic:** the cause in the majority (**90% in some studies**): **acute dentoalveolar abscess** (commonest teeth: **mandibular second and third molars**), **acute periodontal abscess** (deep abscess may involve the sublingual spaces), **acute pericoronal abscess** (erupting mandibular third molars; extends to the **submandibular, buccal, sublingual and pterygomandibular spaces**). An **infected mandibular cyst** can also spread to form Ludwig's angina.
- **Iatrogenic:** **contaminated needle** for local anesthesia.
- **Traumatic injuries** of the orofacial region: (a) **mandibular fractures,** chances being greater if **compound and comminuted;** (b) deep lacerations or penetrating injuries such as punctured wounds.
- **Osteomyelitis** secondary to compound mandibular fractures, or **acute exacerbation of chronic osteomyelitis** of the mandible.
- **Submandibular and sublingual sialadenitis,** acute or chronic.
- **Secondary infections of oral malignancies.**
- **Miscellaneous:** infection of the tonsils or pharynx such as purulent tonsillitis; foreign bodies such as fish bone; oral soft tissue lacerations; cervical lymphoid tissues."""
            },
            {
                "title": "4. Pathology, Microbiology and Involvement",
                "content": """(`OMS Reference` [p892-p893])

**Pathology:** the condition is a **cellulitis, a diffuse inflammation of soft tissues** not circumscribed or confined to one area but, in contrast to an abscess, **spreading through tissue spaces and along fascial planes.** Such spread occurs with organisms producing significant amounts of **hyaluronidase and fibrinolysins,** which break down or dissolve **hyaluronic acid and fibrin** respectively. **Streptococci, potent producers of hyaluronidase, are always associated with classical or true Ludwig's angina.**

**Microbiology:** earlier streptococci and mixed oral flora were thought commonest; contemporary reports show **staphylococci, streptococci, gram-negative enteric organisms such as E. coli and Pseudomonas, and anaerobes including Bacteroides (B. melaninogenicus, B. oralis, B. corrodens), anaerobic streptococci, Peptostreptococcus and fusospirochetes.** The isolation of these does not indicate changing oral flora but reflects **sophisticated modern culture techniques.** **Early stages (almost no putrefaction): mixed aerobic and anaerobic infection.** **Later stages (frank putrefaction, infection localized): more anaerobic, the bacteria found being almost anaerobic.**

**Involvement:** most cases originate with **mandibular second and third molars.** The **bone around these teeth is usually thicker on the buccal than the lingual side;** their **apices are below the mylohyoid line,** so infection spreads primarily to the **submandibular space,** which plays a vital role in development; further spread is determined by the muscles in the area `[p892]`. It usually follows a **submandibular space infection** from a periapical infection or pericoronitis of the mandibular third molar; the infection then spreads to the **sublingual space on the same side around the deep part of the submandibular gland;** the **submental space is involved by lymphatic spread.** The converse sequence (sublingual to submandibular spaces) also occurs (Fig. 42.41) `[p893]`."""
            },
            {
                "title": "5. Clinical Features",
                "content": """(`OMS Reference` [p893-p894]; Figs 42.42 to 42.44)

**General:** patient looks **toxic, very ill and dehydrated;** pyrexia, anorexia, chills, malaise; marked pyrexia; **dysphagia;** impaired speech and **hoarseness of voice.**

**Regional, extraoral**

- **Firm or hard brawny (board-like, woody hard) swelling in the bilateral submandibular and submental regions, soon extending down the anterior neck to the clavicles.** The swelling is **nonpitting, minimally or nonfluctuant, severely tender,** classically with **ill-defined borders and induration.**
- **Severe muscle spasm leads to trismus;** typically the **mouth remains open** because of edema of the sublingual tissues, with the **tongue raised almost touching the palatal vault;** in extreme cases the tongue may protrude; tongue movements are reduced.
- **Airway obstruction;** raised respiratory rate, shallow breathing with use of accessory muscles; **dilation of alae nasi, raising of the thoracic inlet by the scalenes and sternocleidomastoid, in-drawing of tissues above the clavicle;** **cyanosis** from progressive hypoxia.
- **Death may occur in an untreated case within 10 to 24 hours due to asphyxia.**

**Intraoral:** rapid swelling of the **sublingual tissues** distending or raising the floor of the mouth; **woody edema of the floor of the mouth and tongue;** tongue raised against the palate; **increased salivation,** stiffness of tongue movements, difficulty swallowing; **backward spread causes edema of the glottis with respiratory obstruction. Stridor is the alarming sign** of this fatal extension needing emergency intervention to keep the airway patent. **Reduced control of muscles and jaw posture,** excessive salivation and drooling; part of the tongue pushed backward making even liquids hard or impossible to swallow; oral opening and jaw movements reduced; **progressive dyspnea until edema of the glottis causes complete respiratory obstruction** `[p893-p894]`."""
            },
            {
                "title": "6. Spread and Fate",
                "content": """(`OMS Reference` [p894-p895]; Figs 42.45)

**Spread**

- From the **sublingual spaces backwards in the substance of the tongue, in the cleft between the hyoglossus and genioglossus along the sublingual artery,** reaching the **epiglottis** and giving swelling around the **laryngeal inlet.**
- Through anatomical continuity with the submandibular space: to the **submasseteric and pterygomandibular spaces,** and more posteriorly the **parapharyngeal and paratonsillar spaces,** worsening airway compromise.
- From the submandibular region **downwards along and beneath the investing layer of deep cervical fascia towards the clavicle and then the mediastinum.**
- Uncommonly, below and close to the **carotid sheath and pterygopalatine fossa,** leading to **cavernous sinus thrombosis with subsequent meningitis.**

**Fate:** untreated, Ludwig's angina can be **fatal within 12 to 24 hours** from **asphyxia.** Other causes of death: **septicemia or septic shock, mediastinitis and aspiration pneumonia.** With newer antibiotics the **mortality fell from almost 75% to 4%,** but a fatal outcome cannot be ignored `[p894-p895]`."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Define Ludwig's angina.** Massive brawny bilateral cellulitis of the submandibular, sublingual and submental spaces `[p891]`.
* **Who described it, and who coined the name?** Wilhelm Friedreich von Ludwig (1836); Camerer (1837) `[p891]`.
* **Three Fs?** To be feared, rarely fluctuant, often fatal `[p891]`.
* **Most frequent source?** Odontogenic (90% in some studies); mandibular second and third molars `[p892]`.
* **Organism associated with true Ludwig's angina?** Streptococci (hyaluronidase) `[p892]`.
* **Sequence of space involvement?** Submandibular, then sublingual on the same side, then submental by lymphatics `[p893]`.
* **Alarming sign?** Stridor `[p893]`.
* **Time to death untreated?** 10-24 hours (12-24 hours elsewhere in the chapter) `[p893-p894]`.
* **Mortality now?** About 4%, from almost 75% `[p895]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Garrotillo means?** *Spanish for hangman's noose* `[p892]`.
* **Angere means?** *To choke* `[p891]`.
* **Swelling quality?** *Board-like, nonpitting, minimally fluctuant, ill-defined* `[p893]`.
* **Mouth and tongue position?** *Open mouth, tongue raised to the palatal vault* `[p893]`.
* **Hypoxia signs?** *Alae nasi dilation, cyanosis, supraclavicular in-drawing* `[p893]`.
* **Mandibular fracture risk?** *Greater if compound and comminuted* `[p892]`.
* **Late stage bacteria?** *Almost all anaerobic* `[p892]`.
* **Backward lingual path?** *Cleft between hyoglossus and genioglossus along the sublingual artery* `[p894]`.
* **Descending path?** *Beneath the investing layer to clavicle and mediastinum* `[p894]`.
* **Causes of death other than asphyxia?** *Septic shock, mediastinitis, aspiration pneumonia* `[p894]`."""
            },
            {
                "title": "Must-Draw Diagram: Spaces and Spread in Ludwig's Angina",
                "content": "Draw in exam: a coronal section of the floor of the mouth with the bilateral submandibular, sublingual and submental spaces shaded, the mylohyoid and the root apices of the mandibular molars below it, and arrows for spread to the pharynx, mediastinum and skull base. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Classical Ludwig's Angina versus Other Massive Cellulitis",
                "headers": ["Feature", "Ludwig's angina", "Other presentations"],
                "rows": [
                    ["Spaces", "Bilateral submandibular, sublingual and submental simultaneously", "Any other pattern, however massive"],
                    ["Nature", "Brawny, firm cellulitis or induration, rarely fluctuant", "Not considered Ludwig's angina"],
                    ["Organism", "Streptococci (hyaluronidase) for the true form", "Mixed"],
                    ["Source", "OMS Reference [p891-p892]", ""]
                ]
            }
        ],
        "must_draw": "Draw the three bilateral spaces involved in Ludwig's angina with the mylohyoid and the root apices of the mandibular molars, and the routes of spread.",
        "viva_questions": [
            "Define Ludwig's angina. (Answer: A massive, firm, brawny cellulitis or induration with an acute toxic stage involving simultaneously the submandibular, sublingual and submental spaces bilaterally. [p891])",
            "Give the historical background and meaning of the name. (Answer: Described by Wilhelm Friedreich von Ludwig in 1836; the term coined by Camerer in 1837; angina from the Latin angere, to choke. [p891])",
            "What are the three Fs and other names? (Answer: Feared, rarely fluctuant, often fatal; morbus strangulatorius, angina maligna, garrotillo. [p891-p892])",
            "List the causes of Ludwig's angina. (Answer: Odontogenic (90% in some studies), iatrogenic contaminated needle, trauma (compound comminuted mandibular fracture, deep lacerations), osteomyelitis, sialadenitis, infected oral malignancy, tonsil or pharyngeal infection, foreign bodies, cervical lymphoid tissue. [p892])",
            "Why do the mandibular second and third molars commonly cause Ludwig's angina? (Answer: Thicker buccal bone, apices below the mylohyoid line so spread goes first to the submandibular space. [p892])",
            "Describe the pathology and microbiology. (Answer: Diffuse cellulitis spreading along fascial planes through hyaluronidase and fibrinolysin; streptococci always associated; mixed aerobic and anaerobic early, mostly anaerobic when putrefaction and localization occur; staphylococci, E. coli, Pseudomonas, Bacteroides, Peptostreptococcus, fusospirochetes. [p892])",
            "Describe the typical sequence of space involvement. (Answer: Submandibular space first, then sublingual on the same side around the deep submandibular gland, then submental by lymphatics; or the converse. [p893])",
            "Describe the extraoral features. (Answer: Board-like nonpitting bilateral submandibular and submental swelling down to the clavicles, trismus, severe tenderness, open mouth with raised tongue, airway obstruction and cyanosis. [p893])",
            "Describe the intraoral features. (Answer: Raised floor of mouth with woody edema, tongue against the palate, increased salivation, drooling, difficulty swallowing, glottic edema with stridor. [p893-p894])",
            "How does Ludwig's angina spread? (Answer: Along the sublingual artery to the epiglottis, to submasseteric, pterygomandibular, parapharyngeal and paratonsillar spaces, down to the mediastinum, and to the cavernous sinus and meninges. [p894])",
            "What is the fate of untreated Ludwig's angina? (Answer: Fatal in 12-24 hours from asphyxia; also septic shock, mediastinitis, aspiration pneumonia; mortality has fallen from 75% to 4% with antibiotics. [p894-p895])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 13
    {
        "id": "inf_ch42_ludwigs_angina_principles_of_treatment_airway_drainage_antibiotics",
        "title": "Ludwig's Angina: Principles of Treatment, Airway Maintenance, Surgical Decompression, Antibiotics and Protocol",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "12 min read",
        "key_points": [
            "Treatment is a life-threatening emergency: early diagnosis, patent airway, intense prolonged antibiotics, extraction of offending teeth, surgical drainage or decompression (OMS Reference, p895).",
            "Endotracheal intubation under a skilled anesthesiologist with a fiberoptic laryngoscope while the patient is conscious and wide awake; blind intubation avoided; nasoendotracheal preferred; cricothyroidotomy preferred to emergency tracheostomy (p895-p896).",
            "Tracheal stenosis is observed in 25-50% of cases following tracheostomy (p896).",
            "Local anesthesia: infiltration with 2% lidocaine with adrenaline into the skin and superficial tissues of the neck is enough for surgery (p896).",
            "Incisions: bilateral submandibular and, if required, a midline submental incision 1 cm below the inferior border of the mandible, dividing deep fascia and mylohyoid; a through-and-through drain (p897).",
            "Antibiotics: aqueous penicillin G 2-4 million units IV 4-6 hourly; metronidazole 400 mg 8 hourly; clindamycin 300-600 mg IV 8 hourly; gentamicin 80 mg IM BD; change if no result by 48-72 hours (p897)."
        ],
        "clinical_pearl": "Intravenous induction removes the voluntary muscle control that holds the airway open, and edema then increases massively, so secure the airway awake with a fiberoptic laryngoscope and keep a nasopharyngeal airway and tracheostomy set at the bedside.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Discuss the management of a patient with Ludwig's angina, with special reference to the airway.",
                     "Describe the surgical decompression and antibiotic therapy in Ludwig's angina."],
                    ["Airway maintenance in Ludwig's angina.",
                     "Surgical decompression in Ludwig's angina.",
                     "Antibiotic therapy of Ludwig's angina.",
                     "Protocol of management of Ludwig's angina.",
                     "Complications of Ludwig's angina."],
                    ["Why should blind intubation be avoided?",
                     "Why is cricothyroidotomy preferred over emergency tracheostomy?",
                     "Which structures must be protected during drainage?",
                     "Which antibiotic is first line?",
                     "What is the irrigation solution recommended?"])
            },
            {
                "title": "2. Principles of Treatment and General Anesthesia Hazards",
                "content": """(`OMS Reference` [p895-p896])

Ludwig's angina is a **life-threatening emergency,** best treated by **aggressive intervention.** Treatment combines: (1) **early diagnosis,** (2) **maintenance of a patent airway,** (3) **intense and prolonged antibiotic therapy,** (4) **extraction of the offending teeth,** (5) **surgical drainage or decompression of fascial spaces.**

General anesthesia must be given by a **skilled and experienced anesthesiologist;** the **endotracheal tube should be passed with a fiberoptic laryngoscope while the patient is conscious and wide awake.** With IV induction agents the patient who has been keeping the airway by **vigorous voluntary and accessory muscle use** loses this control; once unconscious there is a **massive increase in edema,** the airway becomes occluded and an endotracheal tube is difficult to pass as the **pharynx billows inwards.** A **nasopharyngeal airway and a tracheostomy set** should be kept ready beside the bed. **Evaluation of blood gases** indicates the degree of respiratory obstruction and may indicate tracheostomy even if the patient is not in distress."""
            },
            {
                "title": "3. Airway Maintenance",
                "content": """(`OMS Reference` [p896])

Death can occur from **asphyxia rather than the infection itself;** observe for **respiratory obstruction and restlessness.** In respiratory embarrassment, points on using an **artificial airway:** it can cause trauma and inflammation that **worsen edema and obstruction;** chances of **inadvertently rupturing a pointing or superficial abscess in the pharyngeal wall are high** because it is a blind procedure, and may lead to **aspiration of pus and instant death.**

- **Intubation:** **blind intubation should be avoided;** **nasoendotracheal intubation is far more reliable and almost predictable** and should be preferred. Use of a cuffed endotracheal tube.
- **Surgical airway** for severe upper respiratory obstruction: **laryngotomy and cricothyroidotomy are always preferred over (emergency) tracheostomy,** because (i) landmarks are difficult to identify with massive edema and tissue distortion, (ii) the additional incision may spread infection to deeper tissues, (iii) high chances of **pneumonia** as a sequel of tracheostomy (Aird 1957), (iv) **tracheal stenosis is observed in 25-50% of cases following tracheostomy.**
- **Avoid sedatives and narcotic agents** that may deteriorate respiration.
- Judge respiratory obstruction with a **pulse oximeter and blood gases,** because the clinical picture varies and may mask extreme obstruction.
- **Anesthesia for surgery:** as a general rule **local anesthesia;** **local infiltration with 2% lidocaine with adrenaline into the skin and superficial tissues of the neck** is sufficient. In already intubated patients general anesthesia can be considered. **Intravenous analgesics** can be supplemented for pain `[p896-p897]`."""
            },
            {
                "title": "4. Surgical Intervention: Removal of Cause and Decompression",
                "content": """(`OMS Reference` [p897])

**Two aims:** (i) **remove the cause,** (ii) **surgical decompression** of the involved spaces.

- **Removal of the cause:** removing the offending tooth may facilitate evacuation of pus close to the tooth. In most cases a small amount of pus is associated with the offending tooth **close to its lingual cortex.** The initial stage, or cases progressing to Ludwig's angina, may be managed by **simple extraction coupled with antibiotics.**
- **Surgical decompression:** since Ludwig's angina is a cellulitis, aggressive surgery is debatable. **Advantages of early decompression:** (i) **reduces pressure of edematous tissue on the airway,** (ii) **allows prompt drainage should suppuration develop,** (iii) **allows specimens for Gram stain and culture and sensitivity** with later antibiotic adjustment, (iv) **allows placement of drains** and regular irrigation.

**Technique:** **bilateral submandibular incisions and, if required, a midline submental incision 1 cm below the inferior border of the mandible.** Following asepsis and adequate local anesthesia, the incision divides **skin, superficial fascia, platysma, investing layer of deep fascia, geniohyoid and finally mylohyoid.** **To be effective it is essential to divide the deep fascia and the mylohyoid muscle;** only then will the **sublingual space** drain. A **through-and-through drain** relieves the pressure of the edematous tissues on the airway. The sublingual space can be drained separately **intraorally** if the oral opening permits. The drain is sutured to the incision margins. Little or no pus may drain (cellulitis), but profuse pus may appear later; **bilateral and complete drainage or decompression is the key to success.**

**Care to preserve or avoid trauma to:** (i) **facial vessels near the angle,** (ii) **lingual nerve,** (iii) **jugular vein** laterally below the angle region."""
            },
            {
                "title": "5. Antibiotic Therapy, Hydration and Hydrotherapy",
                "content": """(`OMS Reference` [p897-p898])

**Antibiotics play a vital role; usually IV, with proper dosage and frequency.**

| Drug | Dose and notes |
|---|---|
| **Penicillin** (first line; covers most aerobic gram-positive flora) | **Aqueous penicillin G 2 to 4 million units IV 4 to 6 hourly,** or **500 mg 6 hourly orally** |
| **Ampicillin/amoxycillin** | **500 mg 6 hourly IV and 8 hourly orally** respectively |
| **Cloxacillin** | **500 mg orally 8 hourly** |
| **Penicillin allergy** | **Erythromycin 600 mg 6 to 8 hourly** |
| **Gentamicin** | Active against some resistant staphylococci and pseudomonas; **80 mg IM BD** |
| **Clindamycin** | **300 to 600 mg IV 8 hourly,** orally or intravenously; covers gram-positive cocci including penicillinase-resistant staphylococci, and Bacteroides |
| **Metronidazole** | Anaerobic flora; **400 mg 8 hourly orally or intravenously** |
| **Cephalosporins** | Closely related to penicillin; reserved for resistant infections |

A **combination** is indicated for aggressive management: **penicillin or a derivative along with metronidazole or gentamicin.** Change antibiotics after **culture and sensitivity** results and if no favorable result after **48 to 72 hours.**

**Hydration:** most cases are dehydrated from (1) diminished liquid intake because of pain and dysphagia and (2) the toxic state with excessive urination and perspiration; encourage frequent liquids and, if required, IV fluids to maintain hydration and calories.

**Hydrotherapy** `[p898]`: debatable; defined by **Steward Mead (1939)** and practiced as an adjunct. **Cold application** decreases inflammation, exudate, edema and swelling; intermittent cold application in postsurgical cases reduces edema and tissue tension and aids recovery; gauze pieces over the most indurated area wetted intermittently with cold water; significant relief expected in the **first 48 hours.**"""
            },
            {
                "title": "6. Simple Prototype Protocol, Irrigation and Complications",
                "content": """(`OMS Reference` [p898])

**Preoperative**

- **Airway assessment:** signs and symptoms of obstruction; mouth opening, tongue mobility or protrusion, uvula and faucial region; need for endotracheal intubation or surgical airway, preferably with **pulse oximeter monitoring;** **lateral neck radiographs, CT scan, MRI** for extensions beyond the maxillofacial region.
- **Etiological findings:** OPG and other radiographs.
- **Risk factors:** diabetes, immunodeficiency.
- **Hydration:** check blood pressure, pulse and urine output.
- **Temperature:** blood and urine cultures for septicemia; cold packs; antipyretics.
- **Chest radiographs** to rule out pneumonia; laboratory data: blood counts and proteins; consider **emergency airway preparations.**

**Perioperative:** (a) intubation with due care for a surgical airway in emergency; (b) removal of cause and surgical drainage; (c) antibiotics.

**Postoperative:** extubate after confirming adequate airway; **periodic irrigation of drains;** adjust antibiotics by culture reports; re-evaluate blood counts; monitor the course and re-explore or re-drain if necessary; regular follow-up.

**Irrigation:** copious irrigation of the drains with an **antibacterial solution, typically bacitracin in a mixture of H2O2 and normal saline.** The antibiotic regimen should be targeted at the organism most likely to cause the infection yet broad enough to cover infrequent pathogens.

**Complications of Ludwig's angina** `[p898]`: (1) osteomyelitis, (2) maxillary sinusitis, (3) localized respiratory tract disturbances, (4) digestive tract disturbances. **More serious:** (1) **life-threatening airway obstruction,** (2) **septicemia,** (3) **distant metastatic foci,** (4) **mediastinitis,** (5) **pericarditis,** (6) **internal jugular vein thrombosis,** (7) **neurological complications** (meningitis, epidural or brain abscess, cavernous sinus thrombosis), (8) **carotid sheath involvement with carotid artery erosion,** (9) **death.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Five components of treatment?** Early diagnosis, airway, intense prolonged antibiotics, extraction of offending teeth, drainage or decompression `[p895]`.
* **How is the tube passed?** Fiberoptic laryngoscope, awake, by a skilled anesthesiologist `[p895]`.
* **Why avoid induction by IV agents?** Loss of voluntary muscle control, massive edema `[p895]`.
* **Surgical airway of choice?** Laryngotomy or cricothyroidotomy over tracheostomy `[p896]`.
* **Anesthesia for drainage?** 2% lidocaine with adrenaline infiltration `[p896]`.
* **Key to successful surgery?** Bilateral and complete drainage or decompression `[p897]`.
* **First line antibiotic?** Penicillin, aqueous penicillin G 2-4 million units IV 4-6 hourly `[p897]`.
* **Irrigation solution?** Bacitracin in hydrogen peroxide and normal saline `[p898]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Ready at the bedside?** *Nasopharyngeal airway and tracheostomy set* `[p896]`.
* **Tracheostomy problems?** *Landmarks lost in edema, spread of infection, pneumonia, tracheal stenosis in 25-50%* `[p896]`.
* **Avoid?** *Sedatives and narcotics* `[p896]`.
* **Monitoring?** *Pulse oximeter and blood gases* `[p896]`.
* **Submental incision?** *1 cm below the inferior mandibular border, midline* `[p897]`.
* **Layers divided?** *Skin, superficial fascia, platysma, investing fascia, geniohyoid, mylohyoid* `[p897]`.
* **Protect?** *Facial vessels near the angle, lingual nerve, jugular vein* `[p897]`.
* **Penicillin allergy?** *Erythromycin 600 mg 6-8 hourly* `[p897]`.
* **Gentamicin?** *80 mg IM BD* `[p897]`.
* **Clindamycin?** *300-600 mg IV 8 hourly* `[p897]`.
* **Metronidazole?** *400 mg 8 hourly* `[p897]`.
* **Change antibiotic if?** *No benefit after 48-72 hours or culture suggests* `[p897]`.
* **Hydrotherapy by?** *Steward Mead, 1939; cold gauze* `[p898]`."""
            },
            {
                "title": "Must-Draw Diagram: Management Pathway of Ludwig's Angina",
                "content": "Draw in exam: a flow chart of early diagnosis, airway assessment (awake fiberoptic nasoendotracheal intubation, cricothyroidotomy), extraction of the cause, bilateral submandibular and submental incisions with a through-and-through drain, IV antibiotics and hydration, and postoperative irrigation. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Antibiotics Used in Ludwig's Angina",
                "headers": ["Drug", "Dose", "Role"],
                "rows": [
                    ["Aqueous penicillin G", "2-4 million units IV 4-6 hourly (or 500 mg orally 6 hourly)", "First line, aerobic gram-positive flora"],
                    ["Ampicillin or amoxycillin", "500 mg 6 hourly IV, 8 hourly orally", "Semisynthetic penicillin"],
                    ["Cloxacillin", "500 mg orally 8 hourly", "Penicillin derivative"],
                    ["Erythromycin", "600 mg 6-8 hourly", "Penicillin allergy"],
                    ["Gentamicin", "80 mg IM BD", "Some resistant staphylococci and pseudomonas"],
                    ["Clindamycin", "300-600 mg IV 8 hourly", "Penicillinase-resistant staphylococci, Bacteroides"],
                    ["Metronidazole", "400 mg 8 hourly orally or IV", "Anaerobes"],
                    ["Source", "OMS Reference [p897]", ""]
                ]
            }
        ],
        "must_draw": "Draw the management flow chart of Ludwig's angina from airway assessment to postoperative irrigation.",
        "viva_questions": [
            "State the principles of treatment of Ludwig's angina. (Answer: Early diagnosis, patent airway, intense prolonged antibiotics, extraction of offending teeth, surgical drainage or decompression of fascial spaces. [p895])",
            "Why is general anesthesia hazardous? (Answer: IV induction removes voluntary and accessory muscle control, edema increases massively, the pharynx billows inwards and the airway occludes; intubation must be awake with a fiberoptic laryngoscope. [p895])",
            "What should be ready at the bedside? (Answer: A nasopharyngeal airway and a tracheostomy set; blood gases guide the need for tracheostomy. [p896])",
            "Discuss artificial airway in Ludwig's angina. (Answer: Avoid blind intubation (trauma, rupture of a pharyngeal abscess and aspiration); prefer nasoendotracheal intubation; cricothyroidotomy or laryngotomy over emergency tracheostomy. [p896])",
            "Why avoid tracheostomy? (Answer: Landmarks hard to find, spread of infection, pneumonia, tracheal stenosis in 25-50%. [p896])",
            "Which anesthesia is used for surgery? (Answer: Local infiltration of 2% lidocaine with adrenaline in the skin and superficial neck tissues; general anesthesia only if already intubated. [p896])",
            "What are the aims of surgical intervention? (Answer: Remove the cause and decompress the involved spaces. [p897])",
            "What are the advantages of early decompression? (Answer: Reduces edematous pressure on the airway, allows drainage if suppuration develops, gives specimens for Gram stain and culture, allows drains and irrigation. [p897])",
            "Describe the surgical technique of decompression. (Answer: Bilateral submandibular incisions with a submental midline incision 1 cm below the mandibular border, dividing skin, superficial fascia, platysma, investing fascia, geniohyoid and mylohyoid; through-and-through drain; intraoral sublingual drainage if possible. [p897])",
            "Which structures are protected? (Answer: Facial vessels near the angle, lingual nerve and jugular vein. [p897])",
            "List the antibiotics with doses. (Answer: Penicillin G 2-4 million units IV 4-6 hourly, ampicillin or amoxycillin 500 mg, cloxacillin 500 mg 8 hourly, erythromycin 600 mg for allergy, gentamicin 80 mg IM BD, clindamycin 300-600 mg IV 8 hourly, metronidazole 400 mg 8 hourly. [p897])",
            "Why are patients dehydrated and how is it managed? (Answer: Diminished intake because of pain and dysphagia, and toxic excessive urination and perspiration; frequent liquids and IV fluids. [p897-p898])",
            "Describe the prototype protocol. (Answer: Preoperative airway, etiology, risk, hydration, temperature, chest film, labs; perioperative intubation, cause removal and drainage, antibiotics; postoperative extubation, drain irrigation, culture review, follow-up. [p898])",
            "List the complications of Ludwig's angina. (Answer: Osteomyelitis, maxillary sinusitis, respiratory and digestive disturbances; airway obstruction, septicemia, metastatic foci, mediastinitis, pericarditis, internal jugular thrombosis, meningitis, brain abscess, cavernous sinus thrombosis, carotid erosion, death. [p898])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 14
    {
        "id": "inf_ch42_complications_carotid_sheath_brain_abscess_meningitis_mediastinitis_cavernous_sinus",
        "title": "Life-Threatening Complications: Carotid Sheath, Brain Abscess, Meningitis, Mediastinitis and Cavernous Sinus Thrombophlebitis",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "11 min read",
        "key_points": [
            "Carotid sheath involvement: herald bleeds are the most ominous sign; cranial nerves IX, X, XII palsies, Horner's syndrome, enlarging neck hematoma; establish vascular control of the carotid artery before dissecting the lateral pharyngeal space (OMS Reference, p898-p899).",
            "Brain abscess: headache is the most consistent symptom; IV chloramphenicol is the initial antibiotic of choice, with steroids and mannitol for edema, and surgical drainage (p899).",
            "Meningitis is the most common neurological complication; Kernig's and Brudzinski's signs; chloramphenicol plus penicillin G until culture; antibiotics for at least a week after fever subsides and CSF returns to normal (p899).",
            "Mediastinitis: 40% mortality persists in the antibiotic era; descending necrotizing mediastinitis; male to female ratio 5:1; third to fifth decade (p899-p901).",
            "Cavernous sinus thrombophlebitis: external (facial) route is rapid; internal (pterygoid plexus) route is slower; IV chloramphenicol 1 g 6 hourly, heparinization, mannitol, neurosurgical consultation (p901-p903)."
        ],
        "clinical_pearl": "Persistent swelling after drainage of a peritonsillar abscess, unequal pupils or intermittent bleeding from the nose or pharynx mean carotid sheath involvement: obtain vascular control of the carotid before dissecting the lateral pharyngeal space.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Discuss the life-threatening complications of orofacial infection, with special reference to the mediastinum and the cavernous sinus.",
                     "Describe the pathways, clinical features and treatment of cavernous sinus thrombophlebitis of odontogenic origin."],
                    ["Cavernous sinus thrombophlebitis.",
                     "Descending necrotizing mediastinitis.",
                     "Carotid sheath involvement in deep neck infection.",
                     "Brain abscess of odontogenic origin.",
                     "Meningitis as a complication of orofacial infection."],
                    ["What are herald bleeds?",
                     "What is the commonest neurological complication of orofacial infection?",
                     "What mortality persists in mediastinitis?",
                     "Name two routes to the cavernous sinus.",
                     "Why does infection reach the cavernous sinus so easily from the face?"])
            },
            {
                "title": "2. Involvement of the Carotid Sheath",
                "content": """(`OMS Reference` [p898-p899])

The **carotid sheath** is a fascial condensation surrounding the **internal jugular vein, the vagus nerve, and the common and internal carotid arteries.** It lies below the sternocleidomastoid; the part most commonly affected lies **above the posterior belly of the omohyoid.**

**Involvement:** infection may be derived from the **submaxillary/submandibular space, the infratemporal space and the parapharyngeal space.**

**Clinical features:** when the lateral pharyngeal space is infected, look for carotid sheath signs. Involvement is frequently associated with **thrombosis of the internal jugular vein** (the vessel may be adherent to the sheath); the patient takes a turn for the worse. **Chills, septicemia, fever;** swelling extends down the neck with **localized pain along the vessels.**

- **"Herald bleeds"** are the **most ominous sign:** intermittent bleeding episodes from the nose or pharynx caused by **incipient erosion of the carotid artery or internal jugular vein.**
- Others: **palsies of cranial nerves IX, X and XII, Horner's syndrome, an enlarging hematoma in the neck;** manifestations of septic shock; a history of **persistent swelling after drainage of a peritonsillar abscess** and a protracted course.
- **Thrombophlebitis of the internal jugular vein;** if pus in the lateral pharyngeal space is undrained for a time, the **common carotid artery may erode with fatal consequence.** **Inequality of pupils due to involvement of the cervical sympathetic** is a warning signal.

**Management:** if involvement is suspected, **vascular control of the carotid artery should be established before the rest of the lateral pharyngeal space is dissected.** Abscess of the carotid sheath is serious and early intervention is a must: incision **along the anterior border of the sternocleidomastoid;** the region **above the omohyoid** generally gives satisfactory exposure where the **external jugular vein** can be explored; if thrombosed, it is **ligated below the lowest level of its involvement** to prevent further spread."""
            },
            {
                "title": "3. Brain Abscess and Meningitis",
                "content": """(`OMS Reference` [p899])

**Brain abscess**

- **Etiology:** **bacteremia accompanying an odontogenic infection;** microorganisms reaching the brain produce **inflammation, localized edema and septic thrombosis;** the abscess may be single or multiple.
- **Clinical features:** vary with the site; **headache is the most consistent symptom;** nausea and vomiting common; hemiplegia (printed "hemiplagia"), papilledema, aphasia, convulsions, hemisensory deficit, hemianopia and abducent nerve palsy; **frontal lobe abscess may cause stupor, confusion and subtle changes in personality.**
- **Treatment:** (1) drug therapy: **antibiotics, steroids and mannitol to reduce edema; IV chloramphenicol is an initial antibiotic of choice;** identify the organism and its sensitivity; early diagnosis and treatment are important for a favorable prognosis; (2) **surgery to provide drainage.**

**Meningitis:** **the most common neurological complication** resulting from infection in the orofacial region.

- **Clinical features:** **headache, fever, stiffness of the neck, vomiting;** patient often confused and may become comatose; convulsions. **Kernig's sign:** strong passive resistance when an attempt is made to extend the knee from the flexed thigh position. **Brudzinski's sign:** abrupt neck flexion in the supine position resulting in involuntary flexion of the knees.
- **Diagnosis:** **lumbar puncture:** increased pressure; CSF **opalescent or cloudy, numerous polymorphonuclear cells, protein generally high, glucose almost always reduced.**
- **Treatment:** **medical rather than surgical.** **Chloramphenicol plus penicillin G** until the organism is identified by culture and sensitivity; antibiotics **at least a week after the fever subsides and CSF returns to normal;** also maintain hydration and electrolyte balance, control cerebral edema, and avoid vascular collapse and shock."""
            },
            {
                "title": "4. Mediastinitis and Descending Necrotizing Mediastinitis",
                "content": """(`OMS Reference` [p899-p901]; Figs 42.46 to 42.50)

**Mediastinitis:** odontogenic spread to the mediastinum is **rare and an ominous, life-threatening late complication;** suspect it in a patient with **exacerbation of fever associated with substernal pain.** Progressive septicemia, mediastinal abscesses, pleural effusion, empyema, compression of mediastinal veins with decreased venous return, and pericarditis may occur, with death the final step. **A 40% mortality rate persists in the antibiotic era,** often due to **delayed diagnosis and inadequate surgical drainage.**

The **mediastinum** is the central portion of the thorax, bounded **bilaterally by the pleura, ventrally by the sternum, dorsally by the vertebrae and inferiorly by the diaphragm;** structures within or crossing it: heart, aortic arch, carotid and subclavian arteries, thoracic duct, vagus, phrenic and splanchnic nerves, superior and inferior vena cavae, trachea and esophagus `[p900]`.

**Pathway:** this **descending cervical cellulitis** arises from **submandibular space infection and parapharyngeal space infection** (involved from the pterygomandibular, zygomaticotemporal or buccal space). **Respiratory dynamics:** fluctuations in **negative intrathoracic pressure** draw the contents of fascial spaces into the mediastinum; oral contents (**air, saliva, anaerobic oral organisms**) are forced in, contributing to **virulent necrotizing mediastinitis.** The fulminating infection infiltrates across tissue barriers as **descending necrotizing mediastinitis (DNM):** the most lethal form, spreading along fascial planes from an oropharyngeal source through the neck; necrosis occurs because the infection is **polymicrobial and gas-producing.**

**Clinical presentation (Fig. 42.48)** `[p900]`

- **Age:** most patients in the **third to fifth decade.** **Sex:** male to female **5:1.**
- **Predisposing conditions:** **diabetes, alcoholism, obesity, malnutrition, immunosuppression.**
- **Signs and symptoms:** **unremitting high fever, tachycardia, tachypnea and hypotension;** pleuritic chest pain, dyspnea, retrosternal discomfort; **brawny edema and induration of the neck and chest, crepitus;** an odontogenic, peritonsillar or retropharyngeal abscess may be visible depending on trismus; **profound leukocytosis with a left shift.**
- **Chest radiograph:** **widening of the mediastinum, pneumomediastinum, pleural effusion, obliteration of retrosternal or retrocardiac clarity.** **Lateral cervical film:** **widening of the retropharyngeal space, loss of normal cervical lordosis, gas along the soft tissue planes** (Fig. 42.49). **CT of neck and chest:** size and location of the mediastinal fluid collection with or without gas bubbles, pericardial effusion, empyema and airway patency (Figs 42.50A and B).

**Microbiology** `[p901]`: a **mixed aerobic (alpha- and beta-hemolytic Streptococcus, Staphylococcus, gram-negative bacilli) and anaerobic (Bacteroides, Peptostreptococcus, Fusobacterium) polymicrobial infection** in the majority.

**Treatment:** **early recognition, airway control, aggressive surgical intervention, appropriate antibiotic therapy, supportive systemic care and hyperbaric oxygen therapy, whenever indicated.**"""
            },
            {
                "title": "5. Cavernous Sinus Thrombophlebitis",
                "content": """(`OMS Reference` [p901-p903]; Figs 42.51, 42.52)

**Involvement:** a serious condition of **thrombus formation in the cavernous sinus or its communicating branches;** infection of the head, face and intraoral structures **above the maxilla** particularly leads to it. Two routes:

| Route | Pathway | Course |
|---|---|---|
| **External route** | Infection of the face and lip carried by the **facial and angular veins and nasofrontal veins (danger area of the face)** to the **superior ophthalmic vein,** entering the cavernous sinus through the **superior orbital fissure** | **Very rapid, short fulminating course:** large, open system of veins leading directly to the sinus |
| **Internal route** | Dental infection carried by the **pterygoid plexus** from the posterior maxillary region, through the **inferior orbital fissure** into the terminal part of the **inferior ophthalmic vein,** then through the **superior orbital fissure** into the sinus | **Much slower:** many small, twisting passages |

**Other pathway:** an **emissary vein connecting the cavernous sinus with the pterygoid plexus,** passing through an opening in the greater wing of the sphenoid, the **foramen of Vesalius,** or the fibrocartilage filling the **foramen lacerum or foramen ovale** `[p901-p902]`. Infection usually involves one side first but spreads to the opposite side through the **circular veins.**

**Why rapid complications from the upper face:** (i) the **short distance from the facial regions to the brain sinuses** through the superiorly draining venous system; (ii) **frequent, complicated anastomoses** leading to direct communication with the sinuses; (iii) **absence of the protective valves** present in other venous systems, significantly absent in the facial vessels. **Microbiology:** streptococci, staphylococci and some gram-negative bacteria.

**Clinical features** (Fig. 42.52) `[p902]`: constitutional symptoms; **high fluctuating fever, chills, rapid pulse, sweating.** **Initial:** facial swelling with edematous eyelids, eye pain and tenderness; **venous obstruction with marked edema and congestion of the eyelids;** **edema of the conjunctiva;** **pulsating exophthalmos** (carotid pulse transmitted through retrobulbar edema); **cranial nerve involvement** (oculomotor, trochlear, abducens, ophthalmic division of the trigeminal, carotid sympathetic plexus) giving **ophthalmoplegia** (abducens paralysis: lateral rectus weakness), diminished or absent **corneal reflex, ptosis, dilated pupil, exophthalmos, photophobia with profuse lacrimation and pain in the ophthalmic division distribution;** **papilledema with multiple retinal hemorrhages, chemosis, epistaxis.** **Late:** thrombophlebitis spreads to the other side with **bilateral signs.** `[p903]` **Advanced stage:** advanced toxemia and meningitis, **stiff neck, positive Kernig's and Brudzinski's signs, Biot's respiration;** the prognosis is poor unless treated early; septicemia with leukocytosis, severe acidosis and a positive blood culture.

**Treatment** `[p903]`: **IV chloramphenicol 1 g 6 hourly;** **heparinization** to prevent extension of thrombosis (**heparin 20,000 units in 1,500 mL of 5% dextrose,** or **dicumarol 200 mg orally on the first day and 100 mg daily thereafter**); **neurosurgical consultation;** **mannitol** to reduce edema; **anticoagulants** to prevent venous thrombosis; **surgical drainage.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Most ominous carotid sheath sign?** Herald bleeds from the nose or pharynx `[p899]`.
* **Control before lateral pharyngeal dissection?** Vascular control of the carotid artery `[p899]`.
* **Most consistent symptom of brain abscess?** Headache `[p899]`.
* **Most common neurological complication?** Meningitis `[p899]`.
* **Signs of meningitis?** Kernig's and Brudzinski's signs `[p899]`.
* **Mortality in mediastinitis?** About 40% `[p899]`.
* **DNM predilection?** Third to fifth decade, male to female 5:1 `[p900]`.
* **Fast versus slow route to the cavernous sinus?** External (facial) fast; internal (pterygoid) slow `[p901]`.
* **Why does facial infection reach the brain?** Short distance, anastomoses, no venous valves `[p902]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Carotid sheath contents?** *Internal jugular vein, vagus, common and internal carotid arteries* `[p898]`.
* **Pupil inequality means?** *Cervical sympathetic involvement; carotid erosion warning* `[p899]`.
* **External jugular vein if thrombosed?** *Ligated below the lowest level of involvement* `[p899]`.
* **Brain abscess antibiotic?** *IV chloramphenicol* `[p899]`.
* **Meningitis CSF?** *Cloudy, polymorphs, high protein, low glucose* `[p899]`.
* **Meningitis treatment duration?** *At least a week after fever settles and CSF is normal* `[p899]`.
* **DNM X-ray signs?** *Widened mediastinum, pneumomediastinum, pleural effusion* `[p900]`.
* **Cervical film signs?** *Widened retropharyngeal space, lost lordosis, gas in planes* `[p900]`.
* **DNM treatment?** *Airway, surgery, antibiotics, supportive care, hyperbaric oxygen* `[p901]`.
* **Danger area of the face veins?** *Facial, angular, nasofrontal to superior ophthalmic vein* `[p901]`.
* **Emissary path?** *Foramen of Vesalius, lacerum or ovale* `[p901-p902]`.
* **Cavernous sinus eye sign?** *Pulsating exophthalmos, chemosis, abducens palsy* `[p902]`.
* **Heparin dose?** *20,000 units in 1,500 mL of 5% dextrose* `[p903]`.
* **Dicumarol?** *200 mg day one then 100 mg daily* `[p903]`.
* **Chloramphenicol in the cavernous sinus?** *1 g 6 hourly IV* `[p903]`."""
            },
            {
                "title": "Must-Draw Diagram: Intracranial and Mediastinal Pathways",
                "content": "Draw in exam: the facial venous route (facial, angular, superior ophthalmic veins to the cavernous sinus) and the pterygoid plexus route (inferior ophthalmic vein, emissary veins through the foramina of Vesalius, ovale and lacerum), beside the descending route along the lateral pharyngeal, retropharyngeal and danger spaces to the mediastinum. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "External versus Internal Route to the Cavernous Sinus",
                "headers": ["Feature", "External (facial) route", "Internal (pterygoid) route"],
                "rows": [
                    ["Veins", "Facial, angular and nasofrontal veins to the superior ophthalmic vein", "Pterygoid plexus, inferior orbital fissure, inferior ophthalmic vein"],
                    ["Entry", "Superior orbital fissure", "Superior orbital fissure; also emissary veins through the foramen of Vesalius, lacerum, ovale"],
                    ["Course", "Very rapid, fulminating", "Slower, many small twisting passages"],
                    ["Source", "OMS Reference [p901-p902]", ""]
                ]
            }
        ],
        "must_draw": "Draw the two venous routes to the cavernous sinus and the descending route to the mediastinum.",
        "viva_questions": [
            "What are the signs of carotid sheath involvement? (Answer: Internal jugular thrombosis, chills, fever, neck swelling with pain along the vessels, herald bleeds, IX, X and XII palsies, Horner's syndrome, enlarging hematoma, unequal pupils. [p898-p899])",
            "How is carotid sheath involvement managed? (Answer: Establish vascular control of the carotid artery before dissecting the lateral pharyngeal space; incision along the anterior border of sternocleidomastoid above the omohyoid; ligate a thrombosed external jugular vein below its involvement. [p899])",
            "Describe brain abscess of odontogenic origin. (Answer: Bacteremia causing inflammation, edema and septic thrombosis; headache, vomiting, hemiplegia, papilledema, aphasia, convulsions; antibiotics (IV chloramphenicol), steroids, mannitol and surgical drainage. [p899])",
            "Describe meningitis as a complication. (Answer: Commonest neurological complication; headache, fever, neck stiffness, vomiting, Kernig's and Brudzinski's signs; cloudy CSF with polymorphs, high protein, low glucose; chloramphenicol plus penicillin G medically. [p899])",
            "Define Kernig's and Brudzinski's signs. (Answer: Kernig's: strong passive resistance on extending the knee from the flexed thigh; Brudzinski's: abrupt neck flexion in the supine position causing involuntary knee flexion. [p899])",
            "Describe odontogenic mediastinitis. (Answer: Rare, ominous late complication with fever and substernal pain; septicemia, abscesses, effusion, empyema, pericarditis; 40% mortality from delayed diagnosis and inadequate drainage. [p899])",
            "How does infection reach the mediastinum? (Answer: Descending cervical cellulitis from the submandibular and parapharyngeal spaces; negative intrathoracic pressure draws fascial contents down; polymicrobial gas-producing necrosis (DNM). [p900])",
            "Describe the clinical presentation and investigations of DNM. (Answer: Third to fifth decade, male to female 5:1, predisposing diabetes or alcoholism; high fever, tachycardia, hypotension, chest pain, neck and chest induration with crepitus; widened mediastinum, pneumomediastinum on chest film; widened retropharyngeal space and gas on the neck film; CT shows collections. [p900])",
            "State the treatment of descending necrotizing mediastinitis. (Answer: Early recognition, airway control, aggressive surgical drainage, appropriate antibiotics, supportive care and hyperbaric oxygen when indicated. [p901])",
            "Describe the routes of infection to the cavernous sinus. (Answer: External: facial, angular and nasofrontal veins to the superior ophthalmic vein, rapid; internal: pterygoid plexus to the inferior ophthalmic vein, slow; also emissary veins through the foramen of Vesalius, lacerum and ovale. [p901-p902])",
            "Why is the face a dangerous area for venous spread? (Answer: Short distance to brain sinuses, complicated anastomoses, no protective valves in the facial veins. [p902])",
            "List the clinical features of cavernous sinus thrombophlebitis. (Answer: High fluctuating fever, chills, eyelid edema and congestion, conjunctival edema, pulsating exophthalmos, ophthalmoplegia with abducens palsy, ptosis, dilated pupil, absent corneal reflex, papilledema, chemosis, epistaxis, bilateral signs, then meningitis. [p902-p903])",
            "State the treatment of cavernous sinus thrombophlebitis. (Answer: IV chloramphenicol 1 g 6 hourly, heparinization (20,000 units in 1,500 mL 5% dextrose) or dicumarol 200 mg then 100 mg daily, neurosurgical consultation, mannitol, anticoagulants and surgical drainage. [p903])"
        ]
    }
]
