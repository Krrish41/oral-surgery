# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 1, Principles of Oral and Maxillofacial Surgery
Chapter 1: Introduction to Oral and Maxillofacial Surgery (OMS Reference, PDF pages 21-24)

1. Definition, history and scope
2. Undergraduate training, team approach and newer advances
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "prin_ch01_definition_scope",
        "Oral and Maxillofacial Surgery: Definition, History and Scope",
        "8 min read",
        [
            "A surgical branch correcting diseases, injuries and defects of the head, neck, face and jaws, hard and soft tissues (AOMSI) (OMS Reference, p21).",
            "In India it is one of the nine specialties of dentistry, recognized by the Dental Council of India for postgraduate study (p21).",
            "Often seen as the bridge between medicine and dentistry (p21).",
            "Undergraduates handle simple exodontia, extraction complications, office emergencies, apicoectomy and alveoloplasty (p21).",
            "MDS takes three further years after BDS; fellowships include oncology, cleft, cosmetic, craniofacial and trauma (p22).",
        ],
        "Scope is set by training: know which case is yours and which one to refer.",
        (
            ["Define oral and maxillofacial surgery. Describe the scope of the specialty."],
            ["Scope of oral surgery for an undergraduate.", "Pioneers of oral and maxillofacial surgery.", "Treatments performed by an oral and maxillofacial surgeon."],
            ["Who is the Father of Dental Surgery?", "What does AOMSI stand for?", "Name two postgraduate fellowships."],
        ),
        [
            ("Definitions", """(`OMS Reference` [p21])

**Oral and maxillofacial surgery (Association of Oral and Maxillofacial Surgeons of India, AOMSI)**

> "Oral and maxillofacial surgery is a surgical branch, to correct wide spectrum of diseases,injuries and defects in the head, neck, face, jaws region and the hard and soft tissues of the oral and maxillofacial region"

> "It deals with the art of diagnosis and treatment of various diseases, injuries and defects involving the orofacial region."

**Oral and maxillofacial surgery (international definition)**

> "Oral and maxillofacial surgery is a surgical specialty, which involves the diagnosis, surgery and an adjunctive treatment of diseases, injuries and deformities/defects (congenital/acquired), involving both the functional and esthetic aspects of the hard and soft tissues of the oral (mouth) and maxillofacial (jaws, face and associated structures) region. This specialty is often seen as the bridge between medicine and dentistry."
"""),
            ("History and Pioneers", """(`OMS Reference` [p21])

- The field evolved from extracting teeth by tying a thread around the tooth to the refined techniques of today.

| Pioneer (as printed) | Field |
|---|---|
| Andre Fouchard | Father of Dental Surgery |
| Lister | Practice of asepsis |
| Wells | Introduction of anesthetic techniques |
| Bell | Orthognathic surgery |
| Gillie and Champy | Treatment of fractures |

**Extra (not from the source):** the Father of Dentistry is usually spelled Pierre Fauchard; the book prints "Andre Fouchard". Write the examiner's textbook name and know both."""),
            ("Recognition of the Specialty", """(`OMS Reference` [p21])

- **India:** one of the nine specialties of dentistry; recognized branch for postgraduate study by the Dental Council of India.
- **USA, Canada, Australia:** recognized specialty of dentistry.
- **UK and most of Europe:** specialty of both medicine and dentistry; a **dual degree** is compulsory for conditions needing both backgrounds: head and neck cancers, salivary gland diseases, facial disproportions, facial pain, TMJ disorders.
- Other specialties of the cranio-oro-maxillofacial region: plastic surgery, neurosurgery, ENT surgery, ophthalmology. Overlap exists, but delineation has become definite; the surgeon has a special niche in the multidisciplinary approach."""),
            ("Undergraduate and Postgraduate Scope", """(`OMS Reference` [p21-p22])

Scope depends on the qualifications and capabilities of the dentist, with a definite distinction in case selection.

| Level | Expected work |
|---|---|
| Undergraduate trained in oral surgery | Simple exodontia; complications of routine extractions (tooth or root fractures, tissue laceration, postextraction bleeding, minor postextraction infections); immediate management of medical emergencies in the dental office; minor procedures like apicoectomy and alveoloplasty |
| Postgraduate (three years more after BDS) | Outpatient and indoor ward cases; from complicated exodontia upwards until capable of handling problems and pathologies of the face and jaw bones |

**Further fellowships after MDS**

- Head and neck oncology
- Cleft lip and palate
- Cosmetic facial surgery
- Craniofacial surgery and pediatric maxillofacial surgery
- Cranio-maxillo-facial trauma"""),
            ("Treatments Performed", """(`OMS Reference` [p22])

| Area | What is done |
|---|---|
| Dentoalveolar surgery | Difficult and impacted tooth removal; extractions and minor or major procedures in medically compromised patients; bone grafting or preprosthetic surgery for implant and denture foundations |
| Preprosthetic and implants | Preprosthetic procedures including implantology; osseointegrated dental and maxillofacial implants for craniofacial prostheses and bone anchored hearing aids |
| Benign pathology | Cysts and tumors of odontogenic and nonodontogenic origin in the jaws |
| Premalignant | Early detection and treatment, such as oral submucous fibrosis and leukoplakia |
| Malignant pathology | Cancer of oral cavity, head, face, neck: ablative then reconstructive surgery, microvascular reconstruction; skin cancers of the face, lip reconstruction |
| Maxillary sinus | Management of disorders |
| Congenital craniofacial | Cleft lip and palate; cranial vault malformations such as craniosynostosis |
| Trauma | Initial and definitive care of soft and hard tissue injuries (jaw, cheek bone, nasal, Le Fort, skull and eye socket fractures); post-traumatic reconstruction |
| Pain and joint | Chronic orofacial pain; TMJ disorders including internal derangement and ankylosis |
| Salivary glands | Diseases and their management |
| Orthognathic surgery | Corrective jaw surgery for developmental, acquired or congenital deformities (including clefts): advancement, setback, genioplasty, facial asymmetry, sleep apnea |
| Infections | Soft and hard tissue orofacial infections and life threatening emergencies from acute infection |
| Facial neurology | Trigeminal neuralgia, Bell's palsy, Frey's syndrome |
| Reconstruction | Missing jaw segments by bone graft or distraction osteogenesis |
| Airway | Complex airway, snoring and sleep apnea |
| Cosmetic (head and neck only) | Rhytidectomy (facelift), browlift or blepharoplasty, otoplasty, rhinoplasty, septoplasty, cheek and chin augmentation, genioplasty, neck liposuction, lip enhancement, injectables, botox, chemical peel, hair transplant |

- Term as printed: **dysgnathia** is an incorrect bite; **orthognathic** means a straight bite."""),
        ],
        [("Undergraduate versus postgraduate oral surgery", ["Feature", "Undergraduate", "Postgraduate"],
          [["Training", "BDS", "Three further university years"], ["Setting", "Dental chair", "Outpatient and indoor ward"], ["Cases", "Simple exodontia, minor surgery", "Complicated exodontia to face and jaw pathology"]])],
        "a hub and spoke chart: oral and maxillofacial surgery in the centre with dentoalveolar, implants, pathology, trauma, orthognathic, cleft, TMJ, salivary, sinus, infection, neurology and cosmetic around it.",
        [
            ("Define oral and maxillofacial surgery.", "Surgical branch correcting diseases, injuries and defects of head, neck, face and jaws, hard and soft tissues"),
            ("Which body's definition is quoted?", "Association of Oral and Maxillofacial Surgeons of India (AOMSI)"),
            ("What bridge is the specialty seen as?", "Between medicine and dentistry"),
            ("Father of Dental Surgery as printed?", "Andre Fouchard"),
            ("Pioneer of asepsis?", "Lister"),
            ("Pioneer of anesthetic techniques?", "Wells"),
            ("Pioneer of orthognathic surgery?", "Bell"),
            ("Pioneers in fracture treatment?", "Gillie and Champy"),
            ("Which council recognizes it in India?", "Dental Council of India"),
            ("Where is a dual degree compulsory?", "The UK and most of Europe, for conditions needing both backgrounds"),
            ("Duration of postgraduate training after BDS?", "Three years"),
            ("Name two undergraduate minor procedures.", "Apicoectomy and alveoloplasty"),
            ("What is dysgnathia?", "Incorrect bite"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "prin_ch01_training_team",
        "Goals of Undergraduate Training, Team Approach and Newer Advances",
        "7 min read",
        [
            "The undergraduate program trains competence in exodontia and minor oral surgery under local anesthesia (OMS Reference, p23).",
            "Objectives are grouped as knowledge, skills, attitude, communication and research (p23).",
            "A dentist who accepts a patient for oral surgery assumes ethical and legal responsibility and must refer what is beyond ability (p23).",
            "The surgeon is a member of the cleft, craniofacial and polytrauma teams (p24).",
            "Distraction osteogenesis, elongation of bone by gradual callus distraction, has revolutionized facial deformity treatment (p24).",
        ],
        "Referring wisely is itself a learning objective, not an admission of failure.",
        (
            ["Describe the objectives of undergraduate training in oral and maxillofacial surgery."],
            ["Role of the oral surgeon in a multidisciplinary team.", "Clinical procedures a BDS graduate should perform."],
            ["Who forms the cleft team?", "Define distraction osteogenesis as described here."],
        ),
        [
            ("Goal of the Program", """(`OMS Reference` [p23])

> "The training program is designed to train undergraduate students to competence in handling exodontias and minor oral surgical procedures under local anesthesia."

- It is a **vertical integration** linking theoretical ideas with clinical practice.
- It gives a broad background in biomedical sciences and surgical principles for diagnosis and management of basic oral and maxillofacial surgery, **including management of medically compromised patients**, and the knowledge, principles and skills for minor surgical problems."""),
            ("Knowledge, Skills, Attitude", """(`OMS Reference` [p23])

| Domain | Objective |
|---|---|
| Knowledge | Etiology, pathophysiology and treatment planning of common minor surgical problems; general minor surgical principles with pre- and postsurgical pain management; relevant basic sciences; personal hygiene and infection control, cross infection prevention and safe waste disposal (high prevalence of hepatitis and HIV) |
| Skills | Simple extractions and minor dentoalveolar surgery under local anesthesia |
| Attitude | Ethical attitude; compassion, empathy, warmth and honesty for patient welfare |
| Communication | With patients and colleagues; seek opinion from allied medical or dental specialists when required |
| Research | Updated brief knowledge of recent advances |"""),
            ("Objectives and Professional Responsibility", """(`OMS Reference` [p23])

- Build professional knowledge and surgical skills to **recognize and select cases within the limit of ability**, and **refer other surgical problems wisely**.
- Develop confidence in surgical skill and clinical judgment; encourage continued professional development (continuing education, postgraduate or graduate training for teaching or specialty practice).
- Teach a standard pattern of intelligent **history taking, examination, critical analysis of findings and full use of diagnostic aids** toward a sound diagnosis.
- The dentist assumes an **ethical and legal responsibility** on accepting a patient for oral surgery; when not qualified to treat, it is a professional responsibility to **refer appropriately**."""),
            ("Clinical Procedures to be Trained", """(`OMS Reference` [p23-p24])

1. Use basic surgical instruments.
2. Extract normally erupted teeth.
3. Remove fractured roots from extraction of normally erupted teeth.
4. Prepare the mouth for prostheses: surgical management of alveolar bone and soft tissue without mutilation.
5. Remove surgically uncomplicated periapical granulomas and cysts of dental origin.
6. Incise and drain intraoral subperiosteal abscesses and other localized infections of dental origin.
7. Control hemorrhage from bone and soft tissues.
8. Detect prodromal signs; prevent and treat syncope, shock or other reactions to anesthesia or surgery, which may need resuscitation.
9. Give general and specific postoperative care for all extraction problems.
10. Biopsy, or refer for biopsy, lesions of the mouth and jaws.
11. Reduce and immobilize simple alveolar fractures.
12. Understand operating room technique, hospital procedure and patient care through hospital experience.
13. Have brief knowledge of the broad spectrum: complicated facial fractures, orthognathic surgery, vestibuloplasty, bone and soft tissue grafting, implant surgery, tumor surgery."""),
            ("Multidisciplinary Team Approach", """(`OMS Reference` [p24])

| Team | Members with the oral surgeon | Surgeon's part |
|---|---|---|
| Cleft lip and palate | Plastic surgeon, pediatric surgeon, orthodontist, pedodontist, speech therapist | Primary and secondary closure of lip and palate; later correction of residual maxillary and mandibular deformity |
| Craniofacial syndromes (Crouzon's, Goldenhar) | Neurosurgeon, plastic surgeon, ENT surgeon | Core group member |
| Polytrauma unit | Orthopedic, general and plastic surgeons | Maxillofacial injuries |

The surgeon thus forms an important link between specialties in treating craniofacial pathology."""),
            ("Newer Advances and Conclusion", """(`OMS Reference` [p24])

- The field keeps adopting techniques to gain precision with minimally invasive surgery.
- **Distraction osteogenesis** has revolutionized treatment of facial deformities: elongation of bone by gradual callus distraction.
- The scope is difficult to outline because it adapts constantly with research based technology; students should keep up with new literature."""),
        ],
        [("Three teams the oral surgeon joins", ["Feature", "Cleft team", "Craniofacial core group", "Polytrauma unit"],
          [["Partners", "Plastic, pediatric surgeon, orthodontist, pedodontist, speech therapist", "Neurosurgeon, plastic, ENT", "Orthopedic, general, plastic"]])],
        "a flowchart from history and examination to diagnosis, then a decision: within ability (treat under local anesthesia) or beyond it (refer).",
        [
            ("Goal of undergraduate training?", "Competence in exodontia and minor oral surgery under local anesthesia"),
            ("Which integration links theory to practice?", "Vertical integration"),
            ("Name the objective domains.", "Knowledge, skills, attitude, communication, research"),
            ("Why stress infection control?", "High prevalence of hepatitis and HIV"),
            ("Skills objective?", "Simple extraction and minor dentoalveolar surgery under local anesthesia"),
            ("Attitudes expected?", "Ethics, compassion, empathy, warmth, honesty"),
            ("What responsibility comes with accepting a patient?", "Ethical and legal"),
            ("Case beyond your ability?", "Refer appropriately"),
            ("Which abscess should a graduate drain?", "Intraoral subperiosteal and other localized dental abscesses"),
            ("Which fractures should a graduate manage?", "Simple alveolar fractures"),
            ("Name the cleft team.", "Oral, plastic and pediatric surgeons, orthodontist, pedodontist, speech therapist"),
            ("Two syndromes treated by the craniofacial group?", "Crouzon's and Goldenhar"),
            ("What is distraction osteogenesis?", "Elongation of bone by gradual callus distraction"),
        ],
    ),
]
