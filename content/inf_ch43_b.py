# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 13, Orofacial Infections
Chapter 43: Osteomyelitis and Osteoradionecrosis of the Jaw Bones (OMS Reference, PDF pages 904-939), part B

Essay topics in this file:
7. Surgical Management of Osteomyelitis: Drainage, Decortication, Sequestrectomy, Saucerization, Resection and Reconstruction
8. Infantile Osteomyelitis, Garre's Sclerosing Osteomyelitis and Chronic Sclerosing Osteomyelitis
9. Actinomycotic Osteomyelitis of the Jaws
10. Tuberculous Osteomyelitis of the Jaw Bones
11. Osteoradionecrosis: Radiation Effects, Definition, Incidence, Etiopathology and Clinical Features
12. Osteoradionecrosis: Treatment, Staging Algorithm and Prevention
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_ch29_principles import _likely

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 7
    {
        "id": "inf_ch43_surgical_management_decortication_sequestrectomy_saucerization_resection",
        "title": "Surgical Management of Osteomyelitis: Drainage, Debridement, Decortication, Sequestrectomy, Saucerization, Resection and Reconstruction",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "13 min read",
        "key_points": [
            "Surgical modalities: incision and drainage, extraction of loose or offending teeth, debridement, decortication, continuous or intermittent closed catheter irrigation, sequestrectomy, saucerization, resection, trephination, immediate or delayed reconstruction (OMS Reference, p916).",
            "Surgery is done under antibiotic cover started at least 1-2 days earlier; hot moist compresses promote localization and cold is contraindicated (p916).",
            "Decortication (Obwegeser 1960): remove infected lateral and inferior cortical plates 1-2 cm beyond the involvement, in subacute or chronic stage after conservative failure (p918).",
            "Catheter irrigation: two 3-4 mm tubes, 6-10 inches long; one to low-pressure suction, the other for antibiotic instillation; daily saline then antibiotic until cultures are negative; systemic antibiotics 2-3 months after clinical disease ceases (p918).",
            "Sequestrectomy and saucerization after the acute phase has subsided; saucerization uses a large round bur and reduces the buccal cortex to the level of unattached mucosa (p919).",
            "Reconstruction: iliac crest (corticocancellous block or cancellous marrow) with vitallium or titanium mesh; a reconstruction plate as spacer when grafting is contraindicated (p919).",
            "Hudson 2000 (Table 43.6): acute healthy host antibiotics 3-4 weeks, compromised host 6-12 weeks, chronic 3-6 months, perioperative HBO 20-40 dives at 2.5 ATA (p924)."
        ],
        "clinical_pearl": "Sequestra are avascular and antibiotics do not penetrate them, so definitive therapy needs sequestrectomy after the acute phase has settled; use an intraoral approach for small accessible sequestra and a submandibular approach for large ones, and splint the mandible first to avoid a surgical fracture.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe the surgical management of chronic osteomyelitis of the mandible: sequestrectomy, saucerization, decortication and reconstruction.",
                     "Discuss the principles of treatment of chronic osteomyelitis according to Hudson, with the role of surgery."],
                    ["Decortication in osteomyelitis.",
                     "Sequestrectomy.",
                     "Saucerization.",
                     "Continuous closed catheter irrigation.",
                     "Reconstruction after resection for osteomyelitis.",
                     "Trephination in osteomyelitis."],
                    ["Define saucerization.",
                     "Who advocated decortication?",
                     "Why is cold application contraindicated?",
                     "What is trephination?",
                     "Which bone graft is desirable for reconstruction?"])
            },
            {
                "title": "2. Surgical Treatment Modalities and General Rules",
                "content": """(`OMS Reference` [p916])

**Surgical treatment modalities:** (1) incision and drainage, (2) extraction of loose or offending teeth, (3) debridement, (4) decortication, (5) continuous or intermittent indwelling closed catheter irrigation, (6) sequestrectomy, (7) saucerization, (8) resection of the jaw (Figs 43.13, 43.14), (9) trephination, (10) immediate or delayed reconstruction with bone graft.

**General rules:** surgery is done **under antibiotic cover started at least 1 to 2 days before.** **Immobilization** of the part is advocated; generally a bandage is sufficient. **Hot moist compresses** promote localization of infection; **application of cold is contraindicated.** Procedures are carried out **with minimal trauma.** In patients with compromised systemic conditions or toxemia, surgery may be **postponed for 2 to 3 days** `[p918]`."""
            },
            {
                "title": "3. Incision and Drainage, Extraction and Debridement",
                "content": """(`OMS Reference` [p916-p918])

**Incision and drainage:** **as soon as possible;** it relieves **pressure and pain** from pus; evacuation **lessens absorption of toxic products and prevents further spread in the bone,** helping localization. Abscesses are incised **intraorally or extraorally** depending on location; the **consistency, color and odor of the pus** may give clues to diagnosis and initial treatment `[p916]`.

**Methods of causing drainage from bone** `[p918]`: (i) **opening up the pulp chamber,** (ii) **fenestration through the cortical plate over the apical area with a drill,** (iii) in an **edentulous area, especially the posterior maxilla or tuberosity,** an incision over the alveolar crest and a window to evacuate pus, (iv) for OML at the **angle or ascending ramus,** a small incision over the **point of greatest tenderness or just below the mandible.**

**Extraction of loose or offending teeth:** sometimes drainage is achieved by extraction.

**Debridement:** after incision and drainage, **thorough debridement;** the area may be **irrigated with hydrogen peroxide and saline;** remove any **foreign body, necrotic tissue or small sequestrum.**"""
            },
            {
                "title": "4. Decortication and Closed Catheter Irrigation",
                "content": """(`OMS Reference` [p918])

**Decortication:** **removal of chronically infected lateral and inferior cortical plates of bone 1 to 2 cm beyond the area of involvement,** giving access to the medullary cavity. **Obwegeser (1960)** advocated it because it **shortens healing time.** Decortication with **mobilization of muscle flaps** brings the overlying vascular soft tissue envelope close to the infected spongiosa to improve regional and systemic vascular supply.

It should be done in the **subacute or chronic stage,** on the principle that **the involved cortical bone is avascular and harbors microorganisms while an abscess exists in the medullary cavity where antibiotics cannot penetrate;** it is performed where **initial conservative regimes have failed.**

**Steps of decortication**

1. **Buccal flap by a crestal incision extending along the necks of the teeth.**
2. **Reflect a mucoperiosteal flap to the inferior border.**
3. **Remove the teeth in the involved area.**
4. **Remove the cortical plates, lateral and inferior border, with a chisel in one piece;** cut back to uninvolved bone.
5. **Thoroughly debride the bony bed;** close the flap primarily; **eliminate dead space with a pressure bandage** keeping vascularized soft tissue in contact with the bony bed.
6. **Irrigation tubes through separate stab incisions; use closed suction.**

**Continuous or intermittent indwelling closed catheter irrigation:** after intraoral sequestrectomy and saucerization or decortication, **two small pediatric nasogastric feeding tubes, catheters or polyethylene drain tubes, 3 to 4 mm in diameter and 6 to 10 inches long,** are placed against the bony bed through separate skin incisions and sutured. **One tube is connected to low-pressure suction** (drains pus and serum); **the other is kept patent to instill antibiotics locally in very high concentrations.** **Daily, saline irrigation first, then antibiotic instillation, until cultures are negative.** **Systemic antibiotics continue for at least 2 to 3 months** after clinical evidence of disease ceases."""
            },
            {
                "title": "5. Sequestrectomy",
                "content": """(`OMS Reference` [p918-p919])

**Sequestrectomy** is **an integral part of definitive therapy;** it helps **establish local microvascular proliferation.** It is done through an **intraoral incision** or an **extraoral (submandibular) approach,** depending on the site.

- Sequestra are (i) **usually cortical,** or (ii) cancellous, or (iii) corticocancellous; **usually not seen until 2 weeks after onset;** they are **avascular and poorly penetrated by antibiotics** (Khosla 1970). Small ones may resorb (osteoclasts in granulation tissue) or be expelled spontaneously. **Pathological fractures** can occur at the sequestrum from bone loss or reduced strength.
- In the chronic form the involucrum is perforated by tracts (**cloacae**); **Brodie's abscesses rarely occur in jaws.** Once formed, the sequestrum should be removed **with minimum surgical trauma.**
- **Before sequestrectomy:** assess the need to **splint and immobilize the mandible** to avoid a surgical fracture, or to avoid displacement if a pathological fracture exists; the fixation depends on the dentition and fracture site; consider **nasogastric feeding** if jaw movements are restricted.
- The **preoperative radiograph** guides the incision: **(a) small and accessible: intraoral; (b) large and inaccessible: extraoral.** Remove involved teeth at the same time. **Pack intraoral wounds with iodoform gauze soaked in betadine** to permit observation as granulation fills the defect and allow removal of any re-forming small sequestrum.
- **Extraoral submandibular incision** exposes the inferior border and posterior ramus; the **condyle, if involved, is reached by a preauricular incision.** The sequestrum usually lies on the bone surface and comes out easily after the **periosteum is incised and retracted;** if encased by involucrum, a **window** is cut with a sharp curette, chisel or drill. The cavity contains granulation tissue; **curette until healthy bone is seen.** If suppuration is present, **partly close the wound with sutures and insert a rubber drain through the skin;** otherwise **close completely and continue antibiotics for at least 2 weeks.**"""
            },
            {
                "title": "6. Saucerization, Trephination, Resection and Reconstruction",
                "content": """(`OMS Reference` [p919])

**Saucerization:** **excision of margins of necrotic bone overlying a focus of OML.** Useful in the chronic form as it permits **removal of formed and forming sequestra with better visualization.** Performed when sequestrum removal leaves a **large cavity,** to eliminate dead space and avoid reinfection of extensive clot. It is done **with a large round bur** so that the soft tissues eliminate the dead space on closure: **the buccal cortex is reduced to the level of unattached mucosa, producing a saucer-like defect.** **Sequestrectomy and saucerization are carried out after the acute phase has subsided,** once host defenses and antimicrobials have overcome organism virulence.

**Trephination or fenestration:** **creation of bony holes or windows in the overlying cortex adjacent to the infection** for tissue **ammoniation (as printed) and decompression** of the medullary compartment; drilling into the cortex to reach the medulla provides **multiple surgical transcortical ports allowing vascular communication between periosteum and medullary cavity.**

**Resection:** when an extensive portion of bone is involved. Following resection, reconstruction is advocated: (a) **maintain continuity of fragments,** (b) **prevent pathological fracture,** (c) **prevent facial deformity,** (d) **provide attachment of soft tissues.**

**Immediate and/or delayed reconstruction:** **controversial;** used successfully in (i) **pathological fracture,** (ii) **persistence of infection after decortication,** (iii) **both cortical plates markedly diseased.** **Iliac crest** is the desirable graft: a **block of corticocancellous iliac crest** or **cancellous marrow;** stabilization with **vitallium or titanium mesh,** which also serves as a tray for the graft. **Immediate reconstruction** shortens illness and speeds recovery; where immediate grafting is contraindicated, a **reconstruction plate is fixed as a spacer.**

**Postoperative care:** continued **antibiotics, analgesics and hot saline mouth rinses;** adequate hydration, complete rest, removal of sequestra in the alveolar part; wound closed preferably primarily **with a drain.**

**Prognosis:** with timely aggressive and comprehensive therapy, recovery of acute and chronic OML is **always good.** In **chronic refractory or diffuse sclerosing OML** with regional or systemic disease (microvascular or immunosuppressive disorders), **treatment may be worse than the disease itself:** prefer **long-term conservative therapy to major surgical debridement;** long-term **salicylates, nonsteroidals or steroids with laboratory monitoring** are advised in some cases. The regimen is modified to the patient's general health (Figs 43.15 to 43.21, Table 43.6)."""
            },
            {
                "title": "7. Hudson (2000) Osteomyelitis Treatment Plan (Table 43.6)",
                "content": """(`OMS Reference` [p924]; read from the page image)

| Step | **Acute osteomyelitis, healthy host** | **Acute osteomyelitis, compromised host** |
|---|---|---|
| 1 | Conservative decompression and debridement of infection with extractions | Stabilize condition of host, especially nutrition status |
| 2 | Drainage and irrigation, if pus present | Aggressive debridement and decompression with disruption of the involved periosteal rind |
| 3 | Culture and sensitivity of infected foci | Culture and sensitivity of infected foci |
| 4 | **Antibiotic treatment for 3 to 4 weeks,** duration based on Gram's stain, culture and sensitivity, blood culture and ESR | **Sustained antibiotic treatment 6 to 12 weeks,** duration based on Gram's stain, culture and sensitivity, blood culture findings |
| 5 | Regional bony stabilization, if necessary | Regional bony stabilization, if necessary |

**Chronic osteomyelitis (infection present more than 1 month)**

1. **Host almost always compromised,** if only by the infectious process.
2. **CT, nuclear medicine scan, perfusion studies.**
3. **Stabilize the host,** especially nutrition status.
4. **Wide bony sequestrectomy and decortication to normal bleeding bone and disruption of the involved periosteal rind; core out sinus tracts** with extended culture and sensitivity of the sequestrum specimen.
5. If purulent, consider drainage and irrigation.
6. **Sustained antibiotic therapy 3 to 6 months, possibly longer, via central line as necessary;** duration based on Gram's stain, culture and sensitivity.
7. Consider **nonsteroidals versus steroids.**
8. Regional bony stabilization.
9. **Perioperative hyperbaric oxygen therapy 20 to 40 dives bid on 100% O2 for 90 minutes at 2.5 ATA.**
10. Reconstruction as necessary."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Hot or cold compresses?** Hot moist compresses; cold is contraindicated `[p916]`.
* **Antibiotic cover before surgery?** Started at least 1-2 days earlier `[p916]`.
* **Decortication extent?** 1-2 cm beyond the involvement; Obwegeser 1960 `[p918]`.
* **Catheters?** 3-4 mm, 6-10 inches; suction and antibiotic instillation `[p918]`.
* **Systemic antibiotics after irrigation?** At least 2-3 months `[p918]`.
* **Saucerization?** Excision of necrotic bone margins, buccal cortex reduced to unattached mucosa `[p919]`.
* **Graft of choice?** Iliac crest with vitallium or titanium mesh `[p919]`.
* **Hudson chronic antibiotic duration?** 3-6 months, possibly longer `[p924]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Drainage routes from bone?** *Open pulp chamber, cortical fenestration, crestal incision window, small incision at the angle* `[p918]`.
* **Debridement irrigant?** *Hydrogen peroxide and saline* `[p918]`.
* **Sequestra usually appear after?** *2 weeks* `[p918]`.
* **Sequestrum composition?** *Cortical, cancellous or corticocancellous* `[p918]`.
* **Before sequestrectomy?** *Plan splinting and immobilization* `[p919]`.
* **Intraoral wound pack?** *Iodoform gauze soaked in betadine* `[p919]`.
* **Condyle approach?** *Preauricular incision* `[p919]`.
* **If suppuration present?** *Partial closure and rubber drain* `[p919]`.
* **Trephination purpose?** *Transcortical ports for vascular communication and decompression* `[p919]`.
* **Resection followed by?** *Reconstruction to maintain continuity, prevent fracture and deformity, give soft tissue attachment* `[p919]`.
* **When surgery may wait 2-3 days?** *Compromised systemic condition or toxemia* `[p918]`.
* **Hudson acute healthy host antibiotics?** *3-4 weeks* `[p924]`.
* **Hudson acute compromised host?** *6-12 weeks* `[p924]`.
* **HBO in chronic OML?** *20-40 dives bid, 90 minutes at 2.5 ATA* `[p924]`."""
            },
            {
                "title": "Must-Draw Diagram: Surgical Ladder in Osteomyelitis",
                "content": "Draw in exam: a ladder from drainage and extraction, debridement, sequestrectomy, saucerization (cross-section with the buccal cortex reduced), decortication (cortical plates removed 1-2 cm beyond), to resection with graft or reconstruction plate, plus the two-catheter irrigation setup. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Sequestrectomy versus Saucerization versus Decortication",
                "headers": ["Procedure", "What is done", "Timing and notes"],
                "rows": [
                    ["Sequestrectomy", "Removal of the sequestrum (intraoral if small and accessible; extraoral if large) with curettage to healthy bone", "Integral part of definitive therapy; after the acute phase; splint first"],
                    ["Saucerization", "Excision of necrotic bone margins with a large round bur; buccal cortex reduced to unattached mucosa", "For chronic OML; removes formed and forming sequestra; eliminates dead space"],
                    ["Decortication", "Removal of infected lateral and inferior cortical plates 1-2 cm beyond involvement, in one piece", "Subacute or chronic stage after conservative failure; Obwegeser 1960"],
                    ["Source", "OMS Reference [p918-p919]", ""]
                ]
            },
            {
                "title": "Acute Healthy Host versus Acute Compromised Host (Hudson, Table 43.6)",
                "headers": ["Feature", "Healthy host", "Compromised host"],
                "rows": [
                    ["Initial step", "Conservative decompression and debridement with extractions", "Stabilize host and nutrition; aggressive debridement and decompression with periosteal rind disruption"],
                    ["Antibiotic duration", "3-4 weeks", "6-12 weeks"],
                    ["Source", "OMS Reference [p924]", ""]
                ]
            }
        ],
        "must_draw": "Draw the surgical ladder from drainage to resection and the two-catheter irrigation system.",
        "viva_questions": [
            "List the surgical modalities in osteomyelitis. (Answer: Incision and drainage, extraction, debridement, decortication, closed catheter irrigation, sequestrectomy, saucerization, resection, trephination, immediate or delayed reconstruction. [p916])",
            "State the general rules of surgery in osteomyelitis. (Answer: Antibiotic cover 1-2 days before, immobilization, hot moist compresses (no cold), minimal trauma, delay 2-3 days if toxemic. [p916, p918])",
            "How is drainage obtained from infected bone? (Answer: Opening the pulp chamber, cortical fenestration, a window through a crestal incision in edentulous areas, small incision at the angle or ramus. [p918])",
            "Define and describe decortication. (Answer: Removal of infected lateral and inferior cortical plates 1-2 cm beyond involvement (Obwegeser 1960), in the subacute or chronic stage after conservative failure; shortens healing. [p918])",
            "List the steps of decortication. (Answer: Buccal flap by crestal incision, mucoperiosteal reflection to the inferior border, tooth removal, one-piece removal of cortical plates with a chisel, debridement, primary closure with pressure bandage, irrigation tubes with closed suction. [p918])",
            "Describe closed catheter irrigation. (Answer: Two 3-4 mm tubes, 6-10 inches long, against the bone through separate skin incisions: one on low-pressure suction, one for antibiotic instillation; saline then antibiotic daily until negative culture; systemic antibiotics 2-3 months. [p918])",
            "Describe sequestrectomy. (Answer: Integral to definitive therapy; intraoral for small accessible sequestra, submandibular for large; splint first; remove teeth; window if enclosed by involucrum; curette to healthy bone; partial closure with drain if suppuration, otherwise complete closure and 2 weeks of antibiotics. [p918-p919])",
            "Describe saucerization. (Answer: Excision of necrotic bone margins with a large round bur so the buccal cortex is reduced to unattached mucosa and soft tissue eliminates dead space; done after the acute phase. [p919])",
            "What is trephination? (Answer: Bony holes or windows through the cortex next to the infection to decompress the medulla and allow vascular communication between periosteum and medulla. [p919])",
            "When is resection and reconstruction indicated? (Answer: When extensive bone is involved; reconstruction maintains continuity, prevents fracture and deformity and gives soft tissue attachment; iliac crest with vitallium or titanium mesh, or a reconstruction plate as spacer. [p919])",
            "State the prognosis. (Answer: Always good with timely aggressive therapy; in chronic refractory or diffuse sclerosing OML with systemic disease, treatment may be worse than the disease and long-term conservative therapy with salicylates, NSAIDs or steroids is preferred. [p919])",
            "Give Hudson's treatment plan for chronic osteomyelitis. (Answer: Host compromised; CT and nuclear scans; stabilize host; wide sequestrectomy and decortication to bleeding bone; drainage; antibiotics 3-6 months; consider NSAIDs or steroids; bony stabilization; HBO 20-40 dives bid at 2.5 ATA; reconstruction. [p924])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 8
    {
        "id": "inf_ch43_infantile_garres_and_chronic_sclerosing_osteomyelitis",
        "title": "Infantile Osteomyelitis, Garre's Sclerosing Osteomyelitis and Chronic Sclerosing Osteomyelitis",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "10 min read",
        "key_points": [
            "Infantile OML (osteomyelitis maxillaries neonatorum): rare, in infants, involving the maxilla; trauma, sinus infection, contaminated nipples, nasal infection or hematogenous invasion; facial cellulitis around the orbit, proptosis; risk of optic damage and cavernous sinus thrombophlebitis (OMS Reference, p921-p925).",
            "Infantile OML is treated promptly and aggressively with IV penicillins or flucloxacillin for 2-4 weeks, drainage of fluctuant areas and conservative sequestrectomy (p925).",
            "Garre's sclerosing OML (Carl Garre 1893): nonsuppurative, peripheral subperiosteal bone deposition from mild irritation, children and young adults, mandible; hard nontender swelling; onion skin appearance (p925-p926).",
            "Differential diagnosis of Garre's: infantile cortical hyperostosis (Caffey's disease), self-limiting, no bacteria, unaffected by antibiotics, mandible invariably involved (p926).",
            "Chronic sclerosing OML: focal (condensing osteitis, under 20, lower molars/premolars, pulp infection) and diffuse (multiple condensing osteitis, both jaws, pain, no suppuration) (p926)."
        ],
        "clinical_pearl": "A hard, nontender lateral or inferior mandibular swelling in a child with a carious tooth and onion-skin periosteal bone on the radiograph is Garre's osteomyelitis: remove the infected tooth and the bone usually remodels.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe infantile osteomyelitis of the maxilla: etiology, clinical features, differential diagnosis and treatment.",
                     "Discuss Garre's sclerosing osteomyelitis and chronic sclerosing osteomyelitis."],
                    ["Infantile osteomyelitis.",
                     "Garre's osteomyelitis (chronic nonsuppurative sclerosing osteomyelitis).",
                     "Focal sclerosing osteomyelitis (condensing osteitis).",
                     "Infantile cortical hyperostosis (Caffey's disease).",
                     "Diffuse sclerosing osteomyelitis."],
                    ["What are other names for Garre's osteomyelitis?",
                     "Which bone is affected in infantile osteomyelitis?",
                     "What is the radiographic appearance of Garre's osteomyelitis?",
                     "Name two differential diagnoses of infantile osteomyelitis.",
                     "What is the treatment of focal sclerosing osteomyelitis?"])
            },
            {
                "title": "2. Infantile Osteomyelitis: Etiology and Clinical Features",
                "content": """(`OMS Reference` [p921-p925])

**Infantile OML (OML maxillaries neonatorum, maxillitis of infancy):** a **rare type seen in infants involving the maxilla.** Described comprehensively by **Wilensky (1932);** later cases by Hitchin and Naylor (1957), Cavanagh (1960) and Norgaard and Pindborg (1959). It deserves mention for its **seriousness and potential for facial deformities** from delayed or inappropriate treatment `[p921]`.

**Etiology** `[p921-p922]`: (1) **trauma:** access through a break in the mucosa, **perinatal trauma to the oral mucosa during delivery** (obstetrician's finger in the child's mouth, or a **mucous suction bulb** used to clear the airway after birth); (2) **infection of the maxillary sinus;** (3) **contaminated human or artificial nipples;** (4) **infection from the nose** (Paunz 1926; Ramon 1977); (5) **hematogenous invasion by streptococci and pneumococci.**

**Clinical features** `[p922, p925]`: seen **a few weeks after birth;** variable severity; **sudden onset and acute course,** or slow onset and chronic course. **Acute stage:** severe pain and high fever; **chronic course:** moderate pain and slight fever. **Constitutional:** pyrexia, anorexia, dehydration, convulsions or vomiting. **Extraoral:** **facial cellulitis centered around the orbit;** inner canthal swelling, palpebral edema, closure of the eye, conjunctivitis, proptosis. **Intraoral:** **maxilla usually affected, especially the molar region;** **subperiosteal abscesses in the alveolar region** seen as buccal or palatal swellings; **fluctuation often present;** fistulae or draining tracts in the alveolar mucosa.

- **Laboratory:** leukocytosis generally present. **Microbiology:** S. aureus and streptococci.
- **Radiology:** early stage of little value (minimal bone involvement); in late stages intraoral films locate sequestra and necrotic tooth germs.
- **Risks:** high mortality and morbidity in the preantibiotic era; death usually from spread to the brain (**cavernous sinus thrombophlebitis**). Risks: **permanent optic damage, neurological complications, loss of tooth buds and bone;** extension into the dural sinuses has been reported.
- **Differential diagnosis:** (1) **dacryocystitis neonatorum,** (2) **orbital cellulitis,** (3) **ophthalmia neonatorum,** (4) **infantile cortical hyperostosis;** oral manifestations help distinguish the early condition."""
            },
            {
                "title": "3. Infantile Osteomyelitis: Treatment",
                "content": """(`OMS Reference` [p925])

Treatment should be **prompt and aggressive.**

- **Antibiotics,** preferably **IV:** penicillins or **penicillinase-resistant penicillins like flucloxacillin,** or broad spectrum antibiotics for **2 to 4 weeks.**
- **Culture and sensitivity** of sinus tract discharge; modify the regimen accordingly. Many acute cases are cured by antibiotics alone; **Schenk (1948)** first reported five cases cured with penicillin without loss of tooth germs.
- **Incision and drainage of fluctuant areas:** indicated for periosteal or palatal abscesses.
- **Irrigations:** frequent in sinus tracts.
- **Supportive therapy:** analgesics and antipyretics, fluids, proper diet with abundant protein and multivitamins.
- **Sequestrectomy or removal of necrotic tooth germs:** when sequestra are **completely separated,** on clinical and radiological findings; **surgery should be conservative** because loss of bone and teeth causes severe deformities later.
- Children who have undergone sequestrectomy should be **followed up by an orthodontist** for arch development and occlusion.
- **Sequelae:** the adult dentition is disturbed; teeth may show **hypoplasia, similar to those in Turner's syndrome;** some decreased development of the affected maxilla is expected."""
            },
            {
                "title": "4. Garre's Sclerosing Osteomyelitis",
                "content": """(`OMS Reference` [p925-p926])

**Other names:** **chronic nonsuppurative sclerosing OML, chronic OML with proliferative periostitis, periostitis ossificans.** First described by **Carl Garre (1893)** as irritation-induced focal thickening of the periosteum and cortical bone of the tibia. A **nonsuppurative inflammatory process with peripheral subperiosteal bone deposition caused by mild irritation and infection.**

**Pathogenesis:** the etiological agent can be a **carious tooth** or overlying soft tissue infection (Ellis 1977). The infection localizes **in or beneath the periosteum of the cortex** and spreads slightly into the bone. If the agent persists, **bony thickening** is visible on radiograph. **Pell et al. (1955)** reported the first jaw case; it **generally involves the mandible** (Lichty 1980) and occurs **primarily in children and young adults,** occasionally in older people.

**Clinical features:** (i) **localized hard, nontender bony swelling of the lateral and inferior aspects of the mandible;** (ii) lymphadenopathy, hyperpyrexia and leukocytosis usually **not** found.

**Radiography:** a focal area of well-calcified bone proliferation, smooth, often **laminated or "onion skin"** in appearance; condensation of cortical bone and overgrowth of bone beneath the periosteum. The bone increase is due to: (i) **mild toxic stimulation of fibroblasts by attenuated infection,** (ii) **compensatory thickening as a mechanical adaptation** to reinforce weakened bone, (iii) **an exuberant attempt at repair.** When no dental disease exists or the lesion persists after treatment of dental pathology, **biopsy** should be considered `[p925-p926]`.

**Differential diagnosis** `[p926]`: **infantile cortical hyperostosis (Caffey's disease):** young infants, several bones (**clavicles and ulnae usually, mandible invariably**); Caffey (1950) thought it infectious because of high fever and raised ESR, but **no bacteria can be cultured, it is uninfluenced by antibiotics, is usually self-limiting and regresses.**

**Treatment** `[p926]`: directed at removing sources of inflammation: (a) **removal of the infected tooth and curettage of the socket,** (b) **surgical recontouring** of the cortical expansion only if there is obvious expansion, (c) **endodontic therapy,** (d) **antibiotics** if signs of infection, (e) **follow-up.**"""
            },
            {
                "title": "5. Chronic Sclerosing Osteomyelitis (Focal and Diffuse)",
                "content": """(`OMS Reference` [p926])

**Other names:** sclerosing osteitis, ossifying OML, sclerosing cementoma, gigantiform cementoma, sclerotic cemental masses. **Radiographically two forms:** (1) **focal (condensing osteitis)** and (2) **diffuse (multiple condensing osteitis);** nonexpansile radiopaque lesions.

| | **1. Focal form** | **2. Multiple (diffuse) form** |
|---|---|---|
| Age and site | **Below age twenty; more common in the mandible** | Occurs in **both maxilla and mandible** (resembles chronic suppurative OML) |
| Cause | Associated with **infected pulp of lower molars or premolars** | |
| Features | **Circumscribed radiopaque mass of sclerotic bone** associated with tooth roots; margins distinct or blending into surrounding bone; sclerotic bone is the body's response to irritation | **Pain is a prominent feature; suppuration usually absent;** dense radiopaque masses |
| Histopathology | **Dense mass of bone trabeculae with little interstitial marrow and few lymphocytes** | |
| Treatment | **Endodontic therapy and/or extraction** | Depends on presentation: **debridement, antibiotic therapy, alveolectomy, HBO2** |"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Infantile OML site?** Maxilla, a few weeks after birth `[p921-p922]`.
* **Causes in infants?** Perinatal mucosal trauma, sinus or nasal infection, contaminated nipples, hematogenous spread `[p921-p922]`.
* **Eye signs?** Orbital cellulitis, canthal swelling, closed eye, proptosis `[p922]`.
* **Cause of death?** Spread to brain: cavernous sinus thrombophlebitis `[p925]`.
* **Antibiotic and duration?** IV penicillin or flucloxacillin for 2-4 weeks `[p925]`.
* **Garre's first described?** Carl Garre, 1893, in the tibia; first jaw case Pell 1955 `[p925]`.
* **Radiograph of Garre's?** Onion skin laminated bone `[p925]`.
* **Caffey's disease?** Infantile cortical hyperostosis; no bacteria; self-limiting `[p926]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Described infantile OML?** *Wilensky 1932* `[p921]`.
* **Acute versus chronic infantile symptoms?** *Severe pain and high fever versus moderate pain and slight fever* `[p922]`.
* **Lab and organism in infantile OML?** *Leukocytosis; S. aureus and streptococci* `[p925]`.
* **Differentials?** *Dacryocystitis neonatorum, orbital cellulitis, ophthalmia neonatorum, infantile cortical hyperostosis* `[p925]`.
* **Sequelae in adult dentition?** *Hypoplasia like Turner's syndrome; reduced maxillary development* `[p925]`.
* **Garre's synonyms?** *Chronic nonsuppurative sclerosing OML, proliferative periostitis, periostitis ossificans* `[p925]`.
* **Garre's swelling?** *Hard, nontender, lateral and inferior mandible* `[p925]`.
* **Garre's treatment?** *Remove infected tooth, recontour if expanded, endodontics, antibiotics if infected* `[p926]`.
* **Focal sclerosing histology?** *Dense trabeculae, little marrow, few lymphocytes* `[p926]`.
* **Diffuse form?** *Both jaws, painful, no suppuration* `[p926]`."""
            },
            {
                "title": "Must-Draw Diagram: Types of Nonsuppurative and Infantile Osteomyelitis",
                "content": "Draw in exam: an infant maxilla with orbital swelling and subperiosteal abscess, a mandible with onion-skin periosteal bone (Garre's), and focal radiopaque sclerotic mass at a lower molar root (condensing osteitis). View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Garre's Osteomyelitis versus Caffey's Disease (Infantile Cortical Hyperostosis)",
                "headers": ["Feature", "Garre's sclerosing OML", "Caffey's disease"],
                "rows": [
                    ["Age", "Children and young adults, occasionally older", "Young infants"],
                    ["Bones", "Usually mandible (jaw)", "Several bones: clavicles and ulnae, mandible invariably"],
                    ["Cause", "Mild infection or irritation, carious tooth", "Presumed infectious (high fever, raised ESR); no bacteria cultured"],
                    ["Course", "Persists until the source is removed", "Self-limiting; regresses; unaffected by antibiotics"],
                    ["Source", "OMS Reference [p925]", "OMS Reference [p926]"]
                ]
            },
            {
                "title": "Focal versus Diffuse Chronic Sclerosing Osteomyelitis",
                "headers": ["Feature", "Focal", "Diffuse (multiple)"],
                "rows": [
                    ["Age and jaw", "Under 20; mandible", "Maxilla and mandible"],
                    ["Features", "Circumscribed radiopaque mass at roots of infected lower molars or premolars", "Painful; dense radiopaque masses; no suppuration"],
                    ["Treatment", "Endodontic therapy and/or extraction", "Debridement, antibiotics, alveolectomy, HBO2"],
                    ["Source", "OMS Reference [p926]", ""]
                ]
            }
        ],
        "must_draw": "Draw infantile maxillary OML, onion-skin Garre's periostitis of the mandible and focal condensing osteitis.",
        "viva_questions": [
            "Describe infantile osteomyelitis. (Answer: Rare maxillary OML in infants, described by Wilensky 1932; serious with risk of facial deformity from delayed treatment. [p921])",
            "What is the etiology of infantile osteomyelitis? (Answer: Perinatal mucosal trauma (obstetrician's finger, suction bulb), maxillary sinus infection, contaminated nipples, nasal infection, hematogenous streptococcal and pneumococcal invasion. [p921-p922])",
            "Describe its clinical features. (Answer: A few weeks after birth; sudden acute or slow chronic course; pyrexia, anorexia, dehydration, convulsions; facial cellulitis around the orbit, proptosis; maxillary molar subperiosteal abscesses, fluctuation, fistulae. [p922, p925])",
            "What are the risks and the differential diagnosis? (Answer: Optic damage, neurological complications, loss of tooth buds and bone, cavernous sinus thrombophlebitis; differentials dacryocystitis neonatorum, orbital cellulitis, ophthalmia neonatorum, infantile cortical hyperostosis. [p925])",
            "Describe its treatment. (Answer: IV penicillin, flucloxacillin or broad spectrum for 2-4 weeks, culture, drainage of fluctuant areas, irrigation, supportive care, conservative sequestrectomy, orthodontic follow-up. [p925])",
            "Describe Garre's sclerosing osteomyelitis. (Answer: Nonsuppurative with peripheral subperiosteal bone deposition from mild irritation or infection; carious tooth source; mandible; children and young adults; hard nontender swelling; onion skin radiograph. [p925])",
            "Why does the bone thicken in Garre's osteomyelitis? (Answer: Mild toxic stimulation of fibroblasts, compensatory mechanical thickening, and exuberant repair. [p925])",
            "How is Garre's osteomyelitis treated? (Answer: Remove the infected tooth and curette the socket, recontour if obviously expanded, endodontic therapy, antibiotics if infected, follow-up; biopsy if no dental disease. [p926])",
            "Describe Caffey's disease. (Answer: Infantile cortical hyperostosis affecting clavicles, ulnae and invariably the mandible; no bacteria cultured, no antibiotic response, self-limiting. [p926])",
            "Describe chronic sclerosing osteomyelitis. (Answer: Focal (condensing osteitis, under 20, lower molars, pulp infection, endodontics or extraction) and diffuse (both jaws, painful, no suppuration, debridement, antibiotics, alveolectomy, HBO2). [p926])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 9
    {
        "id": "inf_ch43_actinomycotic_osteomyelitis_of_the_jaws",
        "title": "Actinomycotic Osteomyelitis of the Jaws: Definition, Types, Pathogenesis, Clinical Features, Diagnosis and Management",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "8 min read",
        "key_points": [
            "Actinomycosis: chronic infection with granulomatous and suppurative features, usually of soft tissues and occasionally bone; three types: cervicofacial (about two-thirds), thoracic, abdominal (OMS Reference, p926).",
            "Actinomyces are Gram-positive, microaerophilic, non-spore-forming, non-acid-fast bacteria, not fungi, sensitive to antibiotics and not antifungals; A. israelii causes human disease (p926).",
            "Spread without regard to fascial planes, appearing on cutaneous rather than mucosal surfaces; sulfur granules in serous drainage; patient usually afebrile (p926-p927).",
            "Diagnosis by culture (aerobic and anaerobic; direct fluorescent antibody specific for A. israelii) and biopsy (p927).",
            "Penicillin is the drug of choice: 10-20 million units daily for 3-4 months, or 3 million units IV 4-hourly for 2 weeks or longer, then probenecid 0.5 g four times daily (p927)."
        ],
        "clinical_pearl": "A firm indurated mass with purplish skin and sulfur granules that does not respond to routine antibiotics should raise actinomycosis; abscesses must all be broken down with a hemostat, and high-dose penicillin is needed for months because relapse follows short courses.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe cervicofacial actinomycosis: etiology, clinical features, diagnosis and treatment.",
                     "Discuss actinomycotic osteomyelitis of the jaws."],
                    ["Actinomycosis.",
                     "Sulfur granules.",
                     "Treatment of actinomycosis.",
                     "Actinomyces species in humans and animals.",
                     "Differential diagnosis of actinomycosis."],
                    ["Define actinomycosis.",
                     "Name the three clinical types.",
                     "Which species causes human disease?",
                     "What are sulfur granules?",
                     "Which antibiotic is the drug of choice?"])
            },
            {
                "title": "2. Definition, Types, Organism and Pathogenesis",
                "content": """(`OMS Reference` [p926])

> **Definition:** "It is a chronic infection manifesting both granulomatous and suppurative features; and usually involves soft tissues and occasionally bone." (`OMS Reference` [p926])

**Types:** (1) **cervicofacial** (about two-thirds of cases; involves the mandible, overlying soft tissues, parotid gland, tongue and maxillary sinuses; secondary spread to other head areas may occur), (2) **thoracic,** (3) **abdominal.**

**History:** **J. Israel (1877)** isolated an organism of genus Actinomyces; historically considered fungi, associated with a human disease analogous to **lumpy jaw disease of cattle.**

**Species:** (i) **A. israelii:** disease in humans; (ii) **A. bovis:** disease in cattle, rarely humans; (iii) **A. baudetti:** disease in cats and dogs. Several species are normal saprophytes of the human oral cavity: **A. israelii, A. naeslundii, A. propionicus and A. eriksonii;** except A. israelii their role is not established. They are **endogenous** in origin: **tonsillar crypts, salivary and dental calculus, mucosa of oropharyngeal and gastrointestinal regions;** pathogenicity depends on changes in the local or general environment.

**Characteristic features:** **Actinomyces are not fungi** but **Gram-positive, microaerophilic, non-spore-forming, non-acid-fast bacteria.** Like Nocardia and Mycobacteria they share bacterial and fungal characteristics, but **are not sensitive to antifungal drugs and, unlike fungi, are sensitive to antibiotics;** electron microscopy confirms their bacterial cell wall.

**Pathogenesis:** organisms enter soft tissues directly or by extension from bone through **(i) periapical or (ii) periodontal lesions, (iii) fractures, (iv) extraction sites.** Once established, infection **spreads without regard to fascial planes and typically appears on cutaneous rather than mucosal surfaces.**"""
            },
            {
                "title": "3. Clinical Features, Diagnosis and Management",
                "content": """(`OMS Reference` [p926-p927])

**Clinical features** `[p927]`

- **Soft or firm tissue masses on the skin with purplish, dark-red, oily areas** and occasional small zones of fluctuation.
- **Spontaneous drainage of serous fluid containing granular material:** yellowish **"sulfur granules," colonies of bacteria.**
- Regional lymph nodes occasionally enlarged; **trismus not common** unless secondary infection; **usually not febrile** and does not feel ill.
- **Microscopy:** closely packed **branching filaments 1 micron in diameter.**
- **Radiography:** radiolucent areas of varying size and **delay in healing of extraction sites;** periostitis with diffuse mandibular radiolucencies and marked bone sclerosis; **sequestra occasionally.**
- **Laboratory:** ESR and WBC slightly elevated.
- A firm mass or infection **unresponsive to conventional antibiotics** should raise consideration of **actinomycosis, mycosis, mycobacterial infection and neoplasms.**

**Differential diagnosis:** **parotitis, parotid tumors, cervical tuberculosis, pyogenic OML.**

**Diagnosis** (1) **culture and sensitivity** (aerobic and anaerobic organisms) and the **direct fluorescent antibody test,** shown to be **specific for A. israelii;** (2) **biopsy** of the wall of an abscess or fistula when material is unavailable for smear and culture.

**Management** `[p927]`: formerly iodides, radiation, incision and drainage and excision were used; **iodides and radiotherapy are now considered ineffective.**

- **Incision and drainage:** **all abscesses, however small, should be surgically disrupted with a hemostat and all loculations penetrated.**
- **Hospitalization** is required: antibiotics are given **parenterally, in high doses, for protracted periods;** there is temporary resolution and recurrence.
- **Penicillin is the antibiotic of choice:** **10 to 20 million units daily for 3 to 4 months;** or **3 million units IV 4-hourly for 2 weeks or longer;** subsequently **0.5 g probenecid orally four times daily** (2 g/day raises penicillin blood concentration 2 to 3 times by inhibiting renal excretion).
- **Penicillin allergy:** (a) **tetracycline, especially minocycline 250 mg four times daily for 8 to 16 weeks** (Martin 1985); (b) **erythromycin 500 mg four times daily for 6 months;** (c) **sequestrectomy and saucerization** may be necessary. High doses for extended periods are recommended because shorter courses give only temporary resolution.
- **Extra (not from the source):** the minocycline figure is as printed; the usual adult dose is 100 mg twice daily. Check a formulary before prescribing.
- **Follow-up:** radiographs periodically to monitor bone."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Define actinomycosis.** Chronic infection with granulomatous and suppurative features, usually of soft tissue, occasionally bone `[p926]`.
* **Types?** Cervicofacial (two-thirds), thoracic, abdominal `[p926]`.
* **Actinomyces: fungus or bacterium?** Bacterium: Gram-positive, microaerophilic, non-spore-forming, non-acid-fast `[p926]`.
* **Species in humans?** A. israelii `[p926]`.
* **Sulfur granules?** Yellowish colonies of bacteria in the drainage `[p927]`.
* **Drug of choice and dose?** Penicillin 10-20 million units daily for 3-4 months, or 3 million units IV 4-hourly for 2 weeks or more `[p927]`.
* **Role of probenecid?** Inhibits renal excretion, raising penicillin levels 2-3 times `[p927]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Who isolated it, and when?** *J. Israel, 1877* `[p926]`.
* **Cattle disease?** *Lumpy jaw; A. bovis* `[p926]`.
* **Cats and dogs?** *A. baudetti* `[p926]`.
* **Normal oral saprophytes?** *A. israelii, A. naeslundii, A. propionicus, A. eriksonii* `[p926]`.
* **Entry points?** *Periapical or periodontal lesions, fractures, extraction sites* `[p926]`.
* **Surface involved?** *Cutaneous rather than mucosal* `[p926]`.
* **Fever?** *Usually absent* `[p927]`.
* **Specific test?** *Direct fluorescent antibody for A. israelii* `[p927]`.
* **Ineffective therapies?** *Iodides and radiotherapy* `[p927]`.
* **Allergy options?** *Minocycline 250 mg qid 8-16 weeks; erythromycin 500 mg qid 6 months* `[p927]`."""
            },
            {
                "title": "Must-Draw Diagram: Cervicofacial Actinomycosis",
                "content": "Draw in exam: an entry-to-skin pathway (periapical lesion, extraction socket, fracture, to soft tissue masses and a draining sinus with sulfur granules) with a microscopic field of branching filaments about 1 micron wide. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Actinomyces Species and Disease",
                "headers": ["Species", "Host and role"],
                "rows": [
                    ["A. israelii", "Responsible for human disease; also oral saprophyte"],
                    ["A. bovis", "Disease in cattle, rarely in humans"],
                    ["A. baudetti", "Diseases in cats and dogs"],
                    ["A. naeslundii, A. propionicus, A. eriksonii", "Oral saprophytes; role in disease not established"],
                    ["Source", "OMS Reference [p926]"]
                ]
            }
        ],
        "must_draw": "Draw the pathway of cervicofacial actinomycosis from a dental source to a cutaneous sinus with sulfur granules.",
        "viva_questions": [
            "Define actinomycotic osteomyelitis. (Answer: A chronic infection manifesting both granulomatous and suppurative features, usually of soft tissues and occasionally bone. [p926])",
            "Name the types of actinomycosis. (Answer: Cervicofacial (about two-thirds), thoracic and abdominal. [p926])",
            "Describe the organism. (Answer: Gram-positive, microaerophilic, non-spore-forming, non-acid-fast bacteria, not fungi; A. israelii causes human disease; endogenous in tonsillar crypts, calculus and mucosa. [p926])",
            "How does the infection enter and spread? (Answer: Through periapical or periodontal lesions, fractures or extraction sites; spreads without regard to fascial planes and appears on the skin. [p926])",
            "Describe the clinical features. (Answer: Firm purplish oily skin masses, drainage with sulfur granules, occasional node enlargement, uncommon trismus, usually afebrile; branching filaments 1 micron wide. [p927])",
            "What are the radiographic findings? (Answer: Radiolucent areas, delayed extraction healing, periostitis with diffuse radiolucency and sclerosis, occasional sequestra. [p927])",
            "How is it diagnosed? (Answer: Culture (aerobic and anaerobic, direct fluorescent antibody for A. israelii) and biopsy of the abscess or fistula wall. [p927])",
            "What is the differential diagnosis? (Answer: Parotitis, parotid tumors, cervical tuberculosis, pyogenic osteomyelitis. [p927])",
            "How is actinomycosis managed? (Answer: Hemostat disruption of all abscess loculations; hospitalization; penicillin 10-20 million units daily for 3-4 months or 3 million units IV 4-hourly then probenecid 0.5 g qid; allergy: minocycline or erythromycin; sequestrectomy and saucerization if needed. [p927])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 10
    {
        "id": "inf_ch43_tuberculous_osteomyelitis_of_the_jaw_bones",
        "title": "Tuberculous Osteomyelitis of the Jaw Bones: Etiopathogenesis, Clinical Presentation and the Ten-Point Protocol",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "11 min read",
        "key_points": [
            "Tuberculous OML of the jaws: Mycobacterium tuberculosis, an acid-fast bacillus; inoculation by an ulcer of the mucosa, extraction socket or infected fracture, or hematogenous or lymphatic spread (OMS Reference, p928).",
            "Ramus and body of the mandible, ages about 15-40 years; closed lesions (lumpy jaw: central, swelling only, may mimic parotid swelling or submasseteric abscess) and open lesions (multiple draining sinuses) (p928).",
            "Ten-point protocol: aspiration (18-G needle, Lowenstein-Jensen medium, 48 hours to 8 weeks), radiographs, scintigraphy (89-100% sensitivity), CT, Mantoux (5 TU, 0.1 mL, 27-G), sputum AFB, biopsy, surgery, Antikoch's treatment, follow-up (p928-p931).",
            "Antikoch's: 6-month regimen with four drugs; first 4 months isoniazid, rifampicin, ethambutol and pyrazinamide, continuation isoniazid and rifampicin; ciprofloxacin may be added; liver function tests every 6 weeks (p931).",
            "Open lesions: biopsy, start Antikoch's, and no immediate surgery to prevent miliary spread; reassess after 6-8 weeks (p931)."
        ],
        "clinical_pearl": "In open tuberculous jaw lesions do not operate first: start antituberculous therapy and reassess at 6-8 weeks, because early surgery may disseminate the disease hematogenously.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Describe tuberculous osteomyelitis of the jaw bones: etiopathogenesis, clinical presentation, diagnosis and management.",
                     "Discuss the ten-point protocol for the management of tuberculous osteomyelitis of the jaws."],
                    ["Tuberculous osteomyelitis: closed and open lesions.",
                     "Cold abscess.",
                     "Antikoch's regimen.",
                     "Mantoux test.",
                     "Reasons for the resurgence of tuberculosis."],
                    ["How can tubercle bacilli reach the jaw bones?",
                     "What is lumpy jaw in tuberculosis?",
                     "Which medium is used for culture?",
                     "Name the four drugs of Antikoch's therapy.",
                     "Why is surgery delayed in open lesions?"])
            },
            {
                "title": "2. Background and Resurgence",
                "content": """(`OMS Reference` [p927-p928])

Tuberculosis, "the king of diseases," was rampant in the Third World in the early 1900s, the single most common cause of death. It fell in the **1980s** (chemotherapy, **BCG vaccination,** public health and nutrition) but **resurged in the 1990s.** According to the **WHO survey in 1998, one-third of the world's population has tuberculosis; 10 to 12 million new cases every year, about 2 to 2.5 million in India.** Now the **musculoskeletal system is more commonly affected than the respiratory system** (Lachenauer and Constentinos 1991).

**Causes of the resurgence:** (1) **population explosion** leading to poor sanitation and hygiene; (2) **failure of patients to complete the long Antikoch's therapy,** acting as carriers; (3) **complacency of pharmaceutical companies** developing no new drug for two decades, leading to **drug-resistant strains;** (4) **increase in AIDS patients.**

Tuberculous OML of the jaws, once considered rare, is **rising with isolated presentation in the jaws;** the rarity seldom arouses suspicion when there is no history of systemic infection. **Diagnosis is established only after a careful biopsy and microbiological study** `[p928]`."""
            },
            {
                "title": "3. Etiopathogenesis and Clinical Presentation",
                "content": """(`OMS Reference` [p928])

**Organism:** genus **Mycobacterium:** **aerobic, nonsporulating, nonmotile bacilli** with a **high cell wall lipid content** and **slow growth rate.** M. tuberculosis is an **acid-fast bacillus** (retains the carbol fuchsin red dye after washing with acid, alcohol or both); transmitted person to person by **inhalation of infective droplets.**

**Three methods of inoculation into the jaw bone:** (1) **direct inoculation of bacilli into the oral mucosa through an ulcer or break in mucosal continuity;** (2) **spread via an extraction socket or an infected fracture line;** (3) **hematogenous or lymphatic spread from a primary focus elsewhere.**

**Pathogenesis:** slow progression with **formation of a tubercle in the bone marrow;** increased periosteal vascularity with initial **subperiosteal resorption, then a new layer of reactive bone;** **caseation in the central portion;** pus extends peripherally forming a **subperiosteal abscess;** if the disease progresses the periosteum gives way and tuberculous debris is expelled into soft tissue, tracking along fascial planes to the skin. The abscess reddens but is **not warm: a "cold abscess."** The skin thins and yields to form a **tuberculous sinus.**

**Clinical presentation:** sites most common: **ramus and body of the mandible;** age group about **15 to 40 years;** it may resemble a **subperiosteal abscess** that, once drained, leaves a **nonhealing sinus tract.** Two presentations:

| | **Closed lesions (lumpy jaw, Fig. 43.22)** | **Open lesions (Fig. 43.23)** |
|---|---|---|
| Location | **Central in the bone;** usually the ramus of the mandible | |
| Features | **Swelling only, no draining sinuses;** usually **no oral septic focus;** in the ramus it may **mimic a parotid swelling or submasseteric abscess** | **Multiple extraoral and intraoral sinuses with mucopurulent discharge;** oral septic focus may or may not be present |"""
            },
            {
                "title": "4. Ten-Point Protocol: Investigations (Points 1 to 7)",
                "content": """(`OMS Reference` [p928-p931]; Figs 43.24 and 43.25)

1. **Aspiration for smear and culture:** in closed lesions without an oral septic focus aspiration is a must to differentiate a **cystic lesion, neoplasm, odontogenic infection and cold abscess.** Use a **5 cc syringe and a disposable 18-G needle** with aseptic precautions; the aspirate is sent in a sterile tube; **smear tested for acid-fast bacilli;** culture on **Lowenstein Jensen medium;** colonies take **48 hours to 8 weeks** `[p928]`.
2. **Radiographs** `[p928-p929]`: **orthopantomogram, posteroanterior view of the mandible, posteroanterior view (Water's position), lateral oblique view of the mandible.** Closed lesions: a **small well-defined radiolucency, usually in the ascending ramus with destruction of the buccal or medial cortical plate.** **Chest radiographs (PA and lateral) are a must** to rule out pulmonary involvement; full body radiographs only when a scintigram shows a "hotspot" elsewhere.
3. **Scintigraphy:** indicates **metabolic changes within bone that precede radiographic changes;** not specific but sensitive: **89 to 100% sensitivity;** **full body scan with technetium-99m diphosphonate;** increased activity appears as **"hot spots"** `[p929]`.
4. **Computed tomography:** accurate; shows bone and soft tissue. Advantages: **extent of disease can be accurately determined; medullary involvement identified; a medial rotation of the mandible can visualize the medial cortex** (often the site of closed lesions); **diagnosis of subperiosteal abscess, muscle and lymph node involvement** `[p929]`.
5. **Mantoux testing:** intradermal **5 tuberculin units (5 TU) in a 0.1 mL solution of purified protein derivative with a 27-G needle;** positive after **48 hours** as erythema and induration **greater than 5-10 mm.** A negative Mantoux does not exclude tuberculosis; a positive is not confirmatory `[p929]`.
6. **Sputum for acid-fast bacilli:** **early morning samples on three consecutive days** for smear and culture; positive suggests lung or nasopharynx involvement; a nasopharyngeal swab and scraping may be required; **fluorescent microscopy** is more sensitive `[p929]`.
7. **Biopsy:** **incisional biopsy only for open cases; aspiration for closed cases.** Tissue curetted from the sinus tract and deeper tissue goes **in normal saline for smear and culture** and **in 5% formalin for histopathology** to identify **tuberculoma, early caseation, Langhans giant cells and lymphoid activity,** which are **pathognomonic;** a positive biopsy is **confirmatory** `[p929]`."""
            },
            {
                "title": "5. Ten-Point Protocol: Treatment (Points 8 to 10)",
                "content": """(`OMS Reference` [p929-p932])

**8. Surgical treatment** `[p929-p931]`

- **a. Closed lesions** (usually no oral septic focus):
    - **i. Aspirate positive for AFB:** start a suitable Antikoch's regimen; **after 6 to 8 weeks review clinically and radiographically** for the need for surgical debridement.
    - **ii. Aspirate negative for AFB:** **no incisional biopsy;** a **complete excisional biopsy and debridement** is done and the tissue sent for histopathology; if positive, start Antikoch's therapy.
- **b. Open lesions:** **biopsy of the sinus tract and deeper tissue;** if positive start Antikoch's and **no surgery immediately, to prevent dissemination (miliary spread by the hematogenous route).** After **6 to 8 weeks** reassess clinically and radiographically for surgery.

**9. Antikoch's treatment** `[p931]`: depends on severity and body weight; usually a **6 month regimen with four drugs.** **Intensive phase: first 4 months, all four drugs: isoniazid, rifampicin, ethambutol and pyrazinamide** (note: the source calls this a 6 month regimen yet gives 4 months for each phase; recorded as unsure, not corrected). **Continuation phase: isoniazid and rifampicin for the next 4 months.** **Ciprofloxacin may be added** (extremely effective in bone tuberculosis). **High protein and carbohydrate diet;** drugs are **hepatotoxic:** monitor for hepatotoxicity with **liver function tests every 6 weeks.**

**10. Long-term follow-up** `[p931-p932]`: ensure **patient compliance;** periodic clinical and radiographic monitoring; **adjustments in the Antikoch's regimen** accordingly; follow for **recurrence.**"""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Cold abscess?** Reddened but not warm abscess of tuberculous bone `[p928]`.
* **Closed lesion name?** Lumpy jaw `[p928]`.
* **Closed lesion mimics?** Parotid swelling or submasseteric abscess `[p928]`.
* **Culture medium?** Lowenstein Jensen; 48 hours to 8 weeks `[p928]`.
* **Scintigraphy sensitivity?** 89-100% `[p929]`.
* **Mantoux?** 5 TU in 0.1 mL PPD, 27-G needle, positive over 5-10 mm at 48 hours `[p929]`.
* **Pathognomonic histology?** Tuberculoma, early caseation, Langhans giant cells `[p929]`.
* **Open lesion plan?** Antikoch's first, no immediate surgery `[p931]`.
* **Drugs?** Isoniazid, rifampicin, ethambutol, pyrazinamide; add ciprofloxacin `[p931]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **WHO 1998 estimate?** *One-third of the world; 10-12 million new cases yearly; 2-2.5 million in India* `[p927]`.
* **Resurgence causes?** *Population growth, incomplete therapy, no new drugs and resistance, AIDS* `[p927-p928]`.
* **Acid-fast stain?** *Carbol fuchsin retained after acid, alcohol or both* `[p928]`.
* **Age and site?** *15-40 years; ramus and body of the mandible* `[p928]`.
* **Aspiration needle?** *18-G with a 5 cc syringe* `[p928]`.
* **Views?** *OPG, PA mandible, Water's, lateral oblique* `[p928-p929]`.
* **Sputum?** *Early morning on three consecutive days* `[p929]`.
* **Biopsy types?** *Incisional for open cases; aspiration for closed* `[p929]`.
* **Aspirate negative?** *Excisional biopsy and debridement* `[p931]`.
* **Intensive phase?** *First 4 months, four drugs* `[p931]`.
* **LFT interval?** *Every 6 weeks* `[p931]`."""
            },
            {
                "title": "Must-Draw Diagram: Ten-Point Protocol for Tuberculous Osteomyelitis",
                "content": "Draw in exam: a flow chart of aspiration, radiographs, scintigraphy, CT, Mantoux, sputum, biopsy, then the closed lesion branch (AFB positive: Antikoch's, review 6-8 weeks; negative: excisional biopsy) and the open lesion branch (biopsy, Antikoch's, no immediate surgery), then follow-up. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Closed versus Open Tuberculous Lesions of the Jaw",
                "headers": ["Feature", "Closed lesion (lumpy jaw)", "Open lesion"],
                "rows": [
                    ["Location", "Central in the bone, usually the ramus", "Bone with soft tissue and skin involvement"],
                    ["Sinuses", "None; swelling only", "Multiple extraoral and intraoral sinuses with mucopurulent discharge"],
                    ["Oral septic focus", "Usually absent", "May or may not be present"],
                    ["Sampling", "Aspiration (18-G) for smear and culture", "Incisional biopsy of sinus tract and deeper tissue"],
                    ["Treatment", "AFB positive: Antikoch's then review at 6-8 weeks; negative: excisional biopsy and debridement", "Antikoch's if positive; no immediate surgery to avoid miliary spread; reassess at 6-8 weeks"],
                    ["Source", "OMS Reference [p928-p931]", ""]
                ]
            }
        ],
        "must_draw": "Draw the ten-point protocol with the closed and open lesion branches.",
        "viva_questions": [
            "What is the etiopathogenesis of tuberculous osteomyelitis of the jaws? (Answer: M. tuberculosis, an acid-fast bacillus spread by droplets; reaches bone by mucosal ulcer, extraction socket or fracture, or hematogenous or lymphatic spread; tubercle in the marrow, caseation, subperiosteal abscess, cold abscess and tuberculous sinus. [p928])",
            "Why has tuberculosis resurged? (Answer: Poor sanitation from population growth, incomplete Antikoch's therapy, no new drugs and resistant strains, and AIDS. [p927-p928])",
            "Describe the clinical presentation. (Answer: Ramus and body of the mandible, 15-40 years; closed lesions (lumpy jaw, central swelling, mimics parotid swelling or submasseteric abscess) and open lesions (multiple sinuses with mucopurulent discharge). [p928])",
            "How is aspiration done and cultured? (Answer: 5 cc syringe and 18-G needle; smear for acid-fast bacilli; Lowenstein Jensen culture taking 48 hours to 8 weeks. [p928])",
            "What radiographs are used? (Answer: OPG, PA and Water's views, lateral oblique, chest PA and lateral; closed lesions show a small well-defined ramus radiolucency with cortical destruction. [p928-p929])",
            "What are the roles of scintigraphy and CT? (Answer: Scintigraphy shows early metabolic change (89-100% sensitivity, whole body Tc-99m); CT gives extent, medullary and medial cortex involvement and muscle and node status. [p929])",
            "Describe the Mantoux test. (Answer: 5 TU of PPD in 0.1 mL by a 27-G needle intradermally; read at 48 hours as erythema and induration over 5-10 mm; neither a negative nor a positive result is decisive. [p929])",
            "How is sputum tested? (Answer: Early morning samples on three consecutive days for AFB smear and culture; fluorescent microscopy is more sensitive; nasopharyngeal swab if needed. [p929])",
            "What does biopsy show? (Answer: Tuberculoma, early caseation, Langhans giant cells and lymphoid activity, pathognomonic; sent in saline for culture and 5% formalin for histology. [p929])",
            "Describe the surgical plan for closed lesions. (Answer: AFB-positive aspirate: Antikoch's, review at 6-8 weeks for debridement; AFB-negative: complete excisional biopsy and debridement for histology. [p929-p931])",
            "Why are open lesions not operated immediately? (Answer: To prevent dissemination, that is miliary spread by the hematogenous route; start Antikoch's and reassess at 6-8 weeks. [p931])",
            "Describe Antikoch's therapy. (Answer: Six-month regimen: isoniazid, rifampicin, ethambutol and pyrazinamide first, then isoniazid and rifampicin; ciprofloxacin may be added; high protein diet; liver function tests every 6 weeks. [p931])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 11
    {
        "id": "inf_ch43_osteoradionecrosis_radiation_effects_definition_etiopathology_clinical_features",
        "title": "Osteoradionecrosis of the Facial Bones: Radiation Effects, Definition, Incidence, Etiopathology, Clinical and Radiological Features",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "12 min read",
        "key_points": [
            "ORN (radiation OML) is the most serious late complication of therapeutic radiotherapy for head and neck cancer; risk rises with total dose of about 6,500-7,000 (printed uGy) or greater to the floor of mouth and mandible, and dose rates above 0.55 (printed uGy/hour) (OMS Reference, p932).",
            "Definition: exposure of nonviable, nonhealing, nonseptic lesion in irradiated bone that fails to heal without intervention; hypocellularity, hypovascularity and hypoxia are the underlying causes (p932).",
            "Incidence in the mandible 2-3%; extraction is the trigger in 60-89%; maxilla extremely rare; temporal bone second; mean interval 7.5 years, up to 20 years (p932).",
            "Marx (1983) Three H principle: hypocellularity, hypovascularity, hypoxia; radiation causes progressive obliterative endarteritis and fibrosis (p933).",
            "Clinical: severe deep boring pain, swelling, draining sinuses, exposed bone, trismus, fetid odor, pyrexia, pathological fracture; sequestra and involucra occur late or not at all (p934-p936)."
        ],
        "clinical_pearl": "In ORN microorganisms are secondary invaders, not the cause: the lesion is a hypocellular, hypovascular, hypoxic wound, so the mandible (single inferior alveolar supply) is far more affected than the maxilla, and post-radiation extraction is the commonest trigger.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Define osteoradionecrosis. Discuss its etiopathogenesis, clinical and radiological features.",
                     "Describe the effects of radiation on the oral tissues and the factors involved in osteoradionecrosis."],
                    ["Osteoradionecrosis of the mandible.",
                     "Marx's Three H principle.",
                     "Radiation caries.",
                     "Effects of radiotherapy on the salivary glands.",
                     "Radiographic features of osteoradionecrosis."],
                    ["Define osteoradionecrosis.",
                     "What is the Three H principle?",
                     "What is the incidence of ORN of the mandible?",
                     "Which event triggers most ORN?",
                     "Which bone is the second most common site?"])
            },
            {
                "title": "2. Radiation Effects on the Tissues",
                "content": """(`OMS Reference` [p932])

**Osteoradionecrosis (ORN)** is also known as **radiation OML;** **the most serious late complication of therapeutic radiotherapy (RT) for head and neck cancer,** producing considerable morbidity. It depends on the **technique of RT, particularly the radiation dose to the bone:** a **total dosage of approximately 6,500-7,000 (printed uGy) or greater, particularly to the floor of the mouth and mandible,** significantly elevates the incidence of mandibular ORN; **dose rates in excess of 0.55 (printed uGy/hour)** also elevate risk. Higher doses and rates are used for **T2, T3 and T4** lesions; **radioactive implants within a tumor** also give a higher incidence. (The source prints the units as "uGy"; this is likely a printing error for cGy and is recorded here as unsure.)

**Ionizing radiation** destroys malignant neoplasms by **damaging the chromosomes** so that cell division is impaired; it induces **inflammatory soft tissue response with erythema, desquamation and pigmentation of the skin.** Radiation injuries affect hard and soft tissues through damage to tissue cells and the vascular system; these are **progressive** and may gradually devitalize bone, leading to **bone and/or soft tissue necrosis in a small percent of patients.**

- **Major salivary glands** within the field: fractionated irradiation **slowly destroys salivary gland tissue;** saliva is **scanty and sticky;** **xerostomia** is the principal long-term symptom; **decreases of 83% or more of mean whole salivary flow rate** have been recorded. Sequelae: altered chemical composition of saliva and increased potential for traumatic injury from dry mucosa.
- **Periodontal disease:** exacerbated; some **atrophy of the periodontal membrane, gingival recession without pocketing,** exposing tooth necks.
- **Widespread radiation caries** affecting **smooth surfaces of the crowns:** the most damaging effect of xerostomia is the **rapid shift of the oral microflora to highly cariogenic bacteria;** saliva recalcification of early (white spot) lesions cannot occur."""
            },
            {
                "title": "3. Definition and Incidence",
                "content": """(`OMS Reference` [p932])

> **Definition:** "Osteoradionecrosis is an exposure of nonviable, nonhealing, nonseptic lesion in the irradiated bone, which fails to heal without intervention. It is a sequelae of irradiation-induced tissue injury, in which hypocellularity, hypovascularity and hypoxia are the underlying causes." (`OMS Reference` [p932])

Clinically ORN may appear as a **sequestrum or dead bone, osteopenic and fibrotic.** Although lesions may be infected, this is a **secondary event** that gives the bacteria a host medium; **microorganisms are not the causative factor but complicate the process and the extent of treatment.** **Exposed bone is not necessarily radiation compromised or dead;** it may be due to soft tissue envelope insult and may heal conservatively, **generally when the total dose is below 500 (printed uGy).** **Glabrous skin is a reliable sign of at least radiation-induced soft tissue injury** and should raise suspicion of underlying bony sequestrum.

**Incidence:** varies widely; **mandible 2 to 3%.** A key factor, particularly in the mandible, is **trauma, especially tooth extraction, the trigger in 60 to 89% of cases.** **ORN of the maxilla is extremely rare.** The **second most common facial bone is the temporal bone,** usually developing spontaneously with a long latency. The **interval between RT and ORN is a mean of 7.5 years and up to 20 years.**"""
            },
            {
                "title": "4. Etiopathology and Mechanism",
                "content": """(`OMS Reference` [p933])

1. **Marx (1983): the "Three H" principle of irradiated tissue:** (i) **hypocellularity,** (ii) **hypovascularity,** (iii) **hypoxia,** involving all the elements of bone including marrow and periosteum and the investing soft tissues.
2. **Failure of osteoclastic activity:** hypoxic injured tissue cannot respond metabolically; **macrophages cannot phagocytose bacteria or dead tissue, fibroblasts fail to lay down collagen,** and a chronic nonhealing wound develops (a wound whose oxygen and metabolic requirements exceed the available supply).

**Mechanism:** therapeutic doses cause **endothelial death, thrombosis and hyalinization of blood vessels:** **progressive obliterative endarteritis, periarteritis, hyalinization, fibrosis and thrombosis,** decreasing microcirculation (**ischemia and fewer viable osteocytes**). **Periosteum becomes fibrotic; osteoblasts and osteocytes are destroyed; marrow spaces fill with fibrous tissue;** cellularity and vascularity fall markedly, leading to measurable hypoxia.

**Pathological changes:** effects on soft and hard tissue: **mucositis, atrophic mucosa, xerostomia, radiation caries.** **Bone absorbs more energy than soft tissue** because of its mineral composition and is more susceptible to secondary radiation. **Effects on bone depend on:** (i) **quality and quantity of radiation,** (ii) **size of portals,** (iii) **location and extent of the lesion,** (iv) **condition of teeth and periosteum.** Irradiated bone may become **necrotic (aseptic necrosis)** and its regenerative capacity is destroyed: (i) **direct effects on osteoblasts and osteoclasts,** (ii) **occlusion of vessels by thrombosis or fibrosis.** **The mandible is more commonly affected by thrombosis because the inferior alveolar artery is the main arterial supply;** the **maxilla has multiple blood supply** and develops aseptic necrosis less often. Aseptic necrosis predisposes to ORN, **initiated by trauma, infection or both;** trauma is usually **extraction after irradiation or denture ulceration.**

**Preradiation measures** `[p933]`: **preradiation extraction of teeth in a neglected mouth in the affected segment is strongly recommended;** **delay irradiation 7 to 10 days** for socket healing; if necessary hospitalize the patient and remove the teeth **in one session preferably under antibiotic cover;** **alveoloplasty** at this stage (grind off prominent interdental septa and sharp bony margins)."""
            },
            {
                "title": "5. Factors Involved in ORN and Clinical Features",
                "content": """(`OMS Reference` [p933-p934])

**Problems caused by irradiation of tumors** `[p933]`

- **In children:** interference with normal growth and development of the jaws; irregularities in formation and eruption of teeth (Pietrokovski and Menczel 1966).
- **In adults:** demineralization of teeth, **"irradiation caries,"** usually at the cervical margins; decreased salivary flow and reduced pH contribute.
- **Mucositis:** poor oral hygiene and periodontal infection; impaired integrity and resistance of the oral mucosa, especially gingivae; **loss of the bone-forming and protective function of periosteum** if destroyed; **denture pressure** may ulcerate and expose bone that is subject to infection and sequestration.
- **Secondary candidiasis.**
- **Skin:** dermatitis (extremely painful), destruction of hair follicles with partial baldness; subcutaneous tissue breakdown similar to mucosa.
- With modern RT, ORN is less frequent: (i) **megavoltage has replaced orthovoltage** (thought bone-sparing), (ii) **dose fractionation,** (iii) **meticulous collimation,** (iv) **shielding of normal tissues,** (v) **maintaining pre- and postirradiation dental health** `[p933-p934]`.

**Clinical features** `[p934]`: varied clinical and radiographic presentation; **no single diagnostic sign or test.** ORN is **painful, debilitating and frequently refractory:** (1) **severe, deep, boring pain for weeks or months,** (2) **swelling of the face when infection develops,** (3) **soft tissue abscesses and persistently draining sinuses,** (4) **exposed bone with intraoral or extraoral fistulae** (Figs 43.26 to 43.30), (5) **trismus,** (6) **fetid odor,** (7) **pyrexia,** (8) **pathological fracture.**

- **If extraction is the cause:** denuded bone on the alveolar process (may be viable), **mucosal sloughing, exposed bone tends to enlarge.** **Slow sequestration** because **both osteoblastic and osteoclastic activity are destroyed;** a **large piece of bone** separates from the vital mandible. Involvement of fascial spaces gives **deep cellulitis;** sloughing of adjoining skin and mucosa; pathological fracture.

**Radiological features** `[p934, p936]`: **early stage, little change;** it may appear **radiolucent, moth-eaten with indefinite nonsclerotic borders and occasional areas of radiopacity associated with bony sequestrum.** **Sequestra and involucra occur late or not at all because of severely compromised blood supply.** Technetium-99 methylene diphosphonate scanning can help assess regional perfusion (Figs 43.28: lateral oblique moth-eaten bone, OPG pathological fracture)."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **ORN is?** The most serious late complication of head and neck radiotherapy `[p932]`.
* **Marx's Three H?** Hypocellularity, hypovascularity, hypoxia `[p933]`.
* **Mandibular incidence?** 2-3% `[p932]`.
* **Commonest trigger?** Tooth extraction (60-89%) `[p932]`.
* **Maxilla?** Extremely rare (multiple blood supply) `[p932-p933]`.
* **Second bone?** Temporal bone, spontaneous, long latency `[p932]`.
* **Mean latency?** 7.5 years; up to 20 years `[p932]`.
* **Skin sign?** Glabrous skin suggests underlying sequestrum `[p932]`.
* **Role of bacteria?** Secondary, not causative `[p932]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Dose threshold in the source?** *About 6,500-7,000 (printed uGy) or more; dose rate over 0.55 (printed uGy/hour)* `[p932]`.
* **Tumor stages with higher doses?** *T2, T3, T4* `[p932]`.
* **Salivary flow fall?** *83% or more* `[p932]`.
* **Radiation caries site?** *Smooth surfaces; cervical margins* `[p932-p933]`.
* **Vessel change?** *Progressive obliterative endarteritis, hyalinization, fibrosis, thrombosis* `[p933]`.
* **Why the mandible?** *Main arterial supply is the inferior alveolar artery* `[p933]`.
* **Preradiation delay?** *7-10 days after extractions* `[p933]`.
* **Modern RT sparing factors?** *Megavoltage, fractionation, collimation, shielding, dental health* `[p933-p934]`.
* **Pain character?** *Severe, deep, boring, for weeks or months* `[p934]`.
* **Radiographic early picture?** *Little change; moth-eaten, nonsclerotic borders* `[p934]`.
* **Sequestra?** *Late or absent due to poor blood supply* `[p936]`."""
            },
            {
                "title": "Must-Draw Diagram: Pathogenesis of Osteoradionecrosis",
                "content": "Draw in exam: a flow chart from irradiation, endothelial death and obliterative endarteritis, fibrosis, hypocellularity, hypovascularity and hypoxia (Marx's Three H), to a nonhealing wound triggered by extraction or denture ulcer, with exposed bone, sequestrum and secondary infection. View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Osteoradionecrosis versus Suppurative Osteomyelitis",
                "headers": ["Feature", "ORN", "Suppurative osteomyelitis"],
                "rows": [
                    ["Cause", "Irradiation-induced hypocellularity, hypovascularity and hypoxia; infection is secondary", "Infection (odontogenic, trauma, hematogenous) with failure of microcirculation"],
                    ["Site", "Mainly mandible; maxilla extremely rare", "Mainly mandible; maxilla rare"],
                    ["Sequestra and involucrum", "Late or not at all; severely compromised blood supply", "Sequestrum and involucrum develop; involucrum marked in children"],
                    ["Trigger", "Extraction in 60-89%; denture ulcer", "Odontogenic focus, compound fracture"],
                    ["Source", "OMS Reference [p932-p936]", "OMS Reference [p905-p911]"]
                ]
            }
        ],
        "must_draw": "Draw the pathogenesis of ORN from radiation to Marx's Three H and the nonhealing wound.",
        "viva_questions": [
            "Define osteoradionecrosis. (Answer: An exposure of nonviable, nonhealing, nonseptic lesion in irradiated bone that fails to heal without intervention, from hypocellularity, hypovascularity and hypoxia. [p932])",
            "What increases the risk of ORN? (Answer: A total dose of about 6,500-7,000 (printed uGy) or more to the floor of mouth and mandible, dose rates above 0.55 (printed uGy/hour), T2-T4 treatment doses, and radioactive implants; the unit is recorded as unsure in the source. [p932])",
            "Describe the effects of radiation on salivary glands, periodontium and teeth. (Answer: Scanty sticky saliva with 83% or more reduction and xerostomia; periodontal atrophy and recession without pocketing; widespread smooth-surface radiation caries. [p932])",
            "State the incidence and the commonest trigger. (Answer: Mandible 2-3%; extraction triggers 60-89%; maxilla extremely rare; mean latency 7.5 years up to 20. [p932])",
            "What is Marx's Three H principle? (Answer: Hypocellularity, hypovascularity and hypoxia of all elements of irradiated bone, marrow, periosteum and soft tissue. [p933])",
            "Explain the mechanism of ORN. (Answer: Endothelial death, thrombosis, hyalinization, obliterative endarteritis and fibrosis reduce microcirculation; periosteal fibrosis, osteocyte and osteoblast destruction, fibrous marrow; hypoxic macrophages and fibroblasts fail so a chronic nonhealing wound forms. [p933])",
            "Why is the mandible affected more than the maxilla? (Answer: Single main arterial supply (inferior alveolar) prone to thrombosis; the maxilla has multiple blood supply. [p933])",
            "What do the effects of radiation on bone depend on? (Answer: Quality and quantity of radiation, portal size, location and extent of the lesion, and condition of teeth and periosteum. [p933])",
            "What preradiation measures are advised? (Answer: Extract neglected teeth in the field in one session under antibiotics, delay irradiation 7-10 days, alveoloplasty to remove sharp margins and septa. [p933])",
            "List the clinical features of ORN. (Answer: Severe deep boring pain, swelling, abscesses and draining sinuses, exposed bone with fistulae, trismus, fetid odor, pyrexia, pathological fracture; slow sequestration of a large piece. [p934])",
            "Describe the radiological features. (Answer: Little early change; radiolucent moth-eaten bone with indefinite nonsclerotic borders and occasional radiopacities; sequestra and involucra late or absent; Tc-99m scans assess perfusion. [p934, p936])",
            "Why has ORN become less frequent? (Answer: Megavoltage replaced orthovoltage, dose fractionation, meticulous collimation, shielding and maintaining pre- and postirradiation dental health. [p933-p934])"
        ]
    },
    # ------------------------------------------------------------------ TOPIC 12
    {
        "id": "inf_ch43_osteoradionecrosis_treatment_staging_algorithm_and_prevention",
        "title": "Osteoradionecrosis: Treatment, Marx Staging Protocol (Flowchart 43.1) and Prevention (Pre- and Postirradiation Dental Care)",
        "badge": "15-Mark Essay Model",
        "category": "Orofacial Infections",
        "reading_time": "11 min read",
        "key_points": [
            "No universally accepted treatment; conservative (antibiotics, rinses, small sequestra, curettage or burring to bleeding bone) versus radical for acute progressive ORN refractory to conservative treatment; recent aim is revascularization by HBO and microvascular free flaps (OMS Reference, p936).",
            "Antibiotics do not penetrate necrotic bone; sequestrectomy and bone resection preferably intraoral because of radiation-damaged skin; pathological fracture needs excision of necrotic ends with a large graft (p936).",
            "Modified Marx staging (Royal Adelaide Hospital): Stage I 30 HBO then 10 more; Stage II debridement then 10 HBO; Stage III 30 HBO then resection with stabilization; Stage III R 10 HBO, free bone graft, then 10 HBO (p937).",
            "Table 43.8 (Hudson 2000): rule out recurrence, stabilize metabolically, preoperative HBO, debride, postoperative HBO, soft tissue flap support, bony reconstruction (p936).",
            "Prevention: extract nonrestorable and periodontally diseased teeth in the beam 10-14 days before RT, trim sharp margins, restore remaining teeth with topical fluoride, avoid dentures for 1 year after RT, saliva substitutes, limit extractions (p938)."
        ],
        "clinical_pearl": "The risk of ORN is highest 4-12 months after RT but persists for life, so any post-radiation extraction must be atraumatic, limited to one or two teeth per visit and done under antibiotic prophylaxis, with HBO prophylaxis proposed by Marx but limited by cost and availability.",
        "sections": [
            {
                "title": "1. Likely Exam Questions (Predicted)",
                "content": _likely(
                    ["Discuss the management and prevention of osteoradionecrosis of the mandible.",
                     "Describe the staging and treatment algorithm of osteoradionecrosis with hyperbaric oxygen."],
                    ["Treatment of osteoradionecrosis.",
                     "Modified Marx protocol (Royal Adelaide) for ORN.",
                     "Prevention of osteoradionecrosis.",
                     "Preirradiation dental care.",
                     "Postirradiation dental care."],
                    ["Why do antibiotics fail in ORN?",
                     "When is radical treatment indicated?",
                     "How long should dentures be avoided after irradiation?",
                     "How long should irradiation be delayed after extractions?",
                     "What topical fluoride is used?"])
            },
            {
                "title": "2. Treatment of Osteoradionecrosis",
                "content": """(`OMS Reference` [p936])

**There is no universally accepted treatment** for ORN of the jaws; both **radical and conservative treatments** have been reported.

- **Conservative treatment:** **systemic antibiotics, selective rinsing with topical antiseptics, selective removal of small sequestra, curetting and local debridement and/or burring until normal bleeding bone appears.**
- **Radical treatment** is indicated where **acute and progressive ORN is refractory to conservative treatment.**
- **Recent treatment** is directed to **supporting and salvaging viable but compromised tissue, not attempting to resurrect dead tissue,** reversing hypoxia and increasing vascularity and cellularity: **revascularization of irradiated bone by HBO and microvascular free flaps;** the choice depends on the general condition of the host, severity and location of the disease and availability of techniques.

**In general, treatment comprises:**

- **Debridement.**
- **Control of infection:** antibiotics for acute infection; **since there is no circulation in necrotic bone, antibiotics do not penetrate it.**
- **Hospitalization.**
- **Supportive treatment:** hydration, high protein and vitamin diet.
- **Analgesics:** narcotic and nonnarcotic; **bupivacaine (Marcaine), alcohol nerve blocks, nerve avulsion, rhizotomy.**
- **Good oral hygiene:** oral rinses with **1% sodium fluoride gel, 1% chlorhexidine gluconate and plain water** to prevent radiation-induced caries from xerostomia and mucositis.
- **Frequent irrigation of wounds.**
- **Exposed dead bone:** small pieces loosen and can be removed easily; **drilling multiple holes into vital bone** (Hahn and Corgill 1967) encourages sequestration; **sequestrectomy preferably intraorally** because of skin and vascular damage from irradiation.
- **Pathological fractures:** not so common, may follow minor injuries and do not heal readily; **best treatment is excision of the necrotic ends of both fragments and replacement with a large graft;** reconstruction usually needs **major soft tissue flap revascularization support.**
- **Bone resection** if there is persistent pain, infection or pathological fracture; **preferably intraoral** to avoid an **orocutaneous fistula** in radiation-compromised skin.
- **HBO therapy** is a useful adjunct: may not suffice alone for neovascularization to sustain a bone graft, but useful in supporting soft tissue graft healing. **Rationale:** to **increase blood-to-tissue oxygen tension, enhancing oxygen diffusion into tissues;** this **revascularizes irradiated tissue and improves fibroblastic cellular density,** limiting the amount of nonviable tissue to be surgically removed.

**Table 43.7: recent developments in the treatment of ORN** `[p936]`: **1973** Greenwood and Gilchrist first reported the benefits of HBO in postirradiated patients; **1975** Mainous and Hart: 14 cases of refractory mandibular ORN treated with HBO and hemimandibulectomy; **1981** Mansfield: complete healing with HBO in 12 patients; **1993** McKenzie: resolution of ORN following HBO in 69% of patients.

**Table 43.8: Hudson 2000, treatment of radionecrotic wounds** `[p936]`: 1. **Rule out recurrence of neoplastic disease.** 2. **Stabilize patient condition metabolically, especially nutritional status.** 3. **Administer preoperative hyperbaric oxygen treatment.** 4. **Debride soft and bony radionecrotic tissues as necessary.** 5. **Provide postoperative hyperbaric oxygen treatment.** 6. **Consider soft tissue vascular flap support.** 7. **Perform bony reconstruction as warranted.**"""
            },
            {
                "title": "3. Staging and Treatment Algorithm (Flowchart 43.1)",
                "content": """(`OMS Reference` [p937-p938]; flowchart read from the page image)

A **dynamic process,** with staging and treatment decisions on **clinical response grounds;** the number of HBO treatments is a **recommended minimum** and more are given if the response is slow (**Royal Adelaide Hospital, Australia, modification of the Marx protocol**). Staging proposed by **Vudiniabola, Goss et al.** (as printed) on clinical presentation and progression, or on presentation plus response to HBO with or without surgery.

| Stage | Management |
|---|---|
| **Stage I** | **Exposed bone with nonhealing wound: 30 HBO treatments and review.** Responders (improvement or softening of exposed bone, resorption, spontaneous sequestration): **a further 10 HBO,** heals without complications. **Nonresponders** (continued or extended exposure, no mucosal proliferation, inflammation) are **Stage II** |
| **Stage II** | **Local debridement to induce fresh bleeding, followed by 10 HBO.** Wound dehiscence: nonresponder to stage II |
| **Stage III** | **Nonresponder stage II ORN, or ORN with cutaneous fistula, pathologic fracture or inferior border resorption.** **Total 30 HBO treatments, then surgical resection with stabilization of the remaining jaw by external fixation or IMF** |
| **Stage III R** | If reconstruction is required: **a further 10 HBO; reconstruction with a free bone graft, followed by 10 HBO** (patients pain free who decline reconstruction are managed after the 10 HBO) |

They recommend relying on **clinical observation** rather than a fixed number of treatments.

**Daland (1949)** advised: (i) **electrocoagulation of exposed bone** to expedite sequestration, (ii) **drainage of subcutaneous abscesses** to prevent skin sloughing, preferably intraorally, (iii) **control of pain** by judicious analgesics; **alcohol block of the nerve** in severe pain `[p937-p938]`.

**Further notes on osteomyelitis after radiotherapy** `[p938]`: (i) may follow **months or years after RT, but 30% of cases develop within 6 months;** (ii) heralded by **pain and swelling;** (iii) the bone area involved is often small (**less than 2 cm in diameter**); (iv) with antibiotics the inflammatory signs may subside within weeks; (v) **complete resolution takes 2 or more years** despite intensive antimicrobial treatment."""
            },
            {
                "title": "4. Prevention of ORN: Preirradiation and Postirradiation Dental Care",
                "content": """(`OMS Reference` [p938])

**Preirradiation dental care**

- **Extraction of teeth in the direct beam:** (i) **nonrestorable teeth,** (ii) **teeth with considerable periodontal disease,** (iii) **patients with poor oral health and motivation.** **RT is delayed by 10 to 14 days** for initial healing.
- **Trim prominent interdental septa and sharp socket margins,** as remodeling resorption of the alveolar process does not occur after irradiation. **Unerupted and deeply buried teeth are best left in situ.**
- **Restoration:** restore the remaining teeth and complete periodontal therapy in this **2-week** period; give oral hygiene instruction; **topical fluoride: 0.4% stannous fluoride gel, or 1% acidulated fluorophosphate gel for 15 minutes twice a day for 2 weeks, then once daily.**
- **During therapy:** (i) **mouthwash: 0.2% aqueous chlorhexidine** (reduces secondary infection of ulcerated mucosa, plaque and caries), (ii) **supervised cleaning by a hygienist regularly,** (iii) **oral hygiene instruction with fluoride toothpaste and daily fluoride mouthwash,** (iv) **dietary advice:** reduce the intake of cariogenic (printed "characteristic") food and drinks, (v) improve general health.

**Postirradiation dental care**

- **Avoid dentures in the irradiated jaw for 1 year after therapy.**
- Maintain oral hygiene; **topical fluoride** as before.
- **Saliva substitutes:** (i) **lubricate mucosa** to replace diminished flow, (ii) **facilitate rehardening of tooth surfaces,** (iii) **minimize xerostomia-induced soft tissue disorders** (Shannon 1977).
- **Postirradiation pulpitis:** do not introduce organisms beyond the apex during endodontic treatment; **antibiotic prophylaxis** is advisable.
- **Extraction as a last resort:** **one or two teeth per appointment, atraumatic,** trim sharp bony margins **without raising extensive flaps,** under **antibiotic prophylaxis.**

**Risk data:** **Beumer et al.:** the commonest factors with ORN were **postradiation extractions (26.5%)** and **spontaneous bone exposure associated with dental disease (22.8%).** **Marx et al. proposed prophylactic HBO before postradiation extractions,** but some clinicians believe the **high cost and limited availability of HBO** preclude universal recommendation. The risk is **highest during the first 4 to 12 months after RT but persists for the patient's lifetime;** therefore **atraumatic extractions** are advocated."""
            },
            {
                "title": "High-Yield Viva Pearls: Examiner Q&A",
                "content": """* **Why antibiotics alone fail?** No circulation in necrotic bone `[p936]`.
* **Modern aim of treatment?** Salvage viable tissue, reverse hypoxia, revascularize (HBO, free flaps) `[p936]`.
* **Preferred route for sequestrectomy and resection?** Intraoral, to avoid orocutaneous fistula `[p936]`.
* **Pathological fracture management?** Excise necrotic ends, large graft with flap support `[p936]`.
* **Stage I?** 30 HBO, then 10 more if responding `[p937]`.
* **Stage III?** 30 HBO then resection with external fixation or IMF `[p937]`.
* **Delay of RT after extractions?** 10-14 days `[p938]`.
* **Dentures after RT?** Avoid for 1 year `[p938]`.
* **When is the risk highest?** 4-12 months after RT; persists for life `[p938]`."""
            },
            {
                "title": "Rapid-Fire One-Liners (Viva Drill)",
                "content": """* **Conservative measures?** *Antibiotics, antiseptic rinses, small sequestra removal, curettage, burring to bleeding bone* `[p936]`.
* **Oral rinses?** *1% sodium fluoride gel, 1% chlorhexidine gluconate, water* `[p936]`.
* **Pain management?** *Analgesics, bupivacaine, alcohol nerve block, nerve avulsion, rhizotomy* `[p936]`.
* **Multiple drilling?** *Hahn and Corgill 1967, to encourage sequestration* `[p936]`.
* **1975?** *Mainous and Hart: HBO plus hemimandibulectomy in 14 cases* `[p936]`.
* **1993?** *McKenzie: resolution in 69% with HBO* `[p936]`.
* **Hudson step 1?** *Rule out recurrence of neoplastic disease* `[p936]`.
* **Stage II?** *Local debridement then 10 HBO* `[p937]`.
* **Stage III R?** *10 HBO, free bone graft, 10 HBO* `[p937]`.
* **Daland 1949?** *Electrocoagulation of bone, drain abscesses intraorally, analgesics, alcohol block* `[p937-p938]`.
* **Topical fluoride regimen?** *0.4% stannous fluoride gel or 1% acidulated fluorophosphate gel, 15 minutes twice daily for 2 weeks then daily* `[p938]`.
* **Chlorhexidine?** *0.2% aqueous mouthwash* `[p938]`.
* **Extractions after RT?** *One or two per visit, atraumatic, antibiotic prophylaxis* `[p938]`.
* **Beumer et al.?** *Postradiation extraction 26.5%; spontaneous exposure 22.8%* `[p938]`."""
            },
            {
                "title": "Must-Draw Diagram: Staging and Treatment Algorithm of ORN",
                "content": "Draw in exam: Flowchart 43.1: ORN, Stage I (exposed bone, 30 HBO, examine the wound, improvement then 10 HBO and heals; no response to Stage II), Stage II (local debridement then 10 HBO), Stage III (30 HBO, resection, then 10 HBO, Stage III R reconstruction followed by 10 HBO). View the interactive vector diagram in the **Diagrams & Spotters** tab."
            }
        ],
        "comparisons": [
            {
                "title": "Stages of ORN in the Modified Marx (Royal Adelaide) Protocol",
                "headers": ["Stage", "Definition", "Treatment"],
                "rows": [
                    ["I", "Exposed bone with nonhealing wound", "30 HBO and review; responders 10 more HBO; nonresponders become stage II"],
                    ["II", "Stage I nonresponders", "Local debridement to induce fresh bleeding, then 10 HBO"],
                    ["III", "Stage II nonresponders, or cutaneous fistula, pathological fracture, inferior border resorption", "30 HBO, resection, stabilization by external fixation or IMF"],
                    ["III R", "Reconstruction required", "10 HBO, free bone graft, then 10 HBO"],
                    ["Source", "OMS Reference [p937]", ""]
                ]
            }
        ],
        "must_draw": "Draw Flowchart 43.1: the staging and treatment algorithm of ORN with HBO counts.",
        "viva_questions": [
            "Why is there no universal treatment for ORN? (Answer: Management is controversial; radical and conservative methods are reported, and choice depends on host condition, severity, location and available techniques. [p936])",
            "Describe conservative and radical treatment. (Answer: Conservative: antibiotics, topical antiseptic rinses, removal of small sequestra, curettage or burring to bleeding bone; radical for acute progressive ORN refractory to conservative care. [p936])",
            "What is the modern approach to treatment? (Answer: Support and salvage compromised viable tissue, reverse hypoxia and increase vascularity by HBO and microvascular free flaps. [p936])",
            "List the general measures. (Answer: Debridement, antibiotics (limited by no circulation), hospitalization, hydration and diet, analgesia and nerve blocks, oral hygiene with fluoride and chlorhexidine rinses, wound irrigation, removal of loose bone, intraoral sequestrectomy, resection for pain, infection or fracture. [p936])",
            "How are pathological fractures managed? (Answer: Excision of the necrotic ends and a large graft with major soft tissue flap revascularization. [p936])",
            "State the rationale of HBO with surgery. (Answer: Raises tissue oxygen tension, revascularizes irradiated tissue and improves fibroblastic density, limiting nonviable tissue to be removed. [p936])",
            "State Hudson's treatment of radionecrotic wounds (Table 43.8). (Answer: Rule out recurrence, metabolic stabilization, preoperative HBO, debridement, postoperative HBO, soft tissue flap support, bony reconstruction. [p936])",
            "Describe the staging and algorithm of the modified Marx protocol. (Answer: Stage I 30 HBO then 10; Stage II debridement then 10 HBO; Stage III 30 HBO, resection, stabilization; Stage III R 10 HBO, free graft, 10 HBO; guided by clinical response. [p937])",
            "What did Daland advise? (Answer: Electrocoagulation of exposed bone, intraoral drainage of subcutaneous abscesses, judicious analgesics and alcohol nerve block. [p937-p938])",
            "Describe preirradiation dental care. (Answer: Extract nonrestorable and periodontally diseased teeth in the beam, delay RT 10-14 days, trim sharp margins, leave deeply buried teeth, restore the rest, topical fluoride gel 15 minutes twice daily for 2 weeks, 0.2% chlorhexidine, hygienist cleaning, diet advice. [p938])",
            "Describe postirradiation dental care. (Answer: No dentures for 1 year, oral hygiene, topical fluoride, saliva substitutes, antibiotic cover for endodontics, extraction only as a last resort, 1-2 teeth per visit atraumatically under antibiotic prophylaxis. [p938])",
            "What are the risk data on ORN? (Answer: Postradiation extractions 26.5% and spontaneous exposure from dental disease 22.8%; risk highest 4-12 months after RT but lifelong; HBO prophylaxis proposed by Marx but limited by cost. [p938])"
        ]
    }
]
