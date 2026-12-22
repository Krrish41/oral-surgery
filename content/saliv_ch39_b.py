# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 10, Salivary Gland Disorders
Chapter 39: Diseases of the Salivary Glands (OMS Reference, PDF pages 755-796), part B

6. Management of sialolithiasis: conservative, transoral sialolithotomy, lithotripsy, sialoendoscopy
7. Sialadenitis: mumps, acute and chronic bacterial
8. Mucocele and ranula
9. Benign tumours: distribution, pleomorphic adenoma, Warthin's tumour
10. Malignant tumours and necrotizing sialometaplasia
11. Sialadenosis and Sjogren's syndrome
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.saliv_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "saliv_ch39_stone_management",
        "Management of Sialolithiasis: Transoral Sialolithotomy, Lithotripsy and Sialoendoscopy",
        "14 min read",
        [
            "Treatment depends on the number, size and location of the stone (OMS Reference, p766).",
            "A small peripheral stone no further than 2 cm from the opening can be milked out with lacrimal probes or dilators (p766).",
            "Larger anterior stones: sialolithectomy through an intraoral ductotomy under LA; posterior stones under GA (p767).",
            "Multiple, very posterior or failed transoral cases need gland removal by an extraoral approach under GA (p767).",
            "Endoscopic removal: intraoral technique up to 5 mm; larger stones need dissection plus a sialastic stent for 2-4 weeks (p789).",
        ],
        "Place a suture behind the stone before you cut, or you will chase it back into the gland.",
        (
            ["Describe the management of a calculus in the submandibular duct."],
            ["Transoral sialolithotomy.", "Sialoendoscopy.", "Lithotripsy."],
            ["When is the gland removed?", "Why is a suture passed behind the stone?", "Who first used shock waves for sialoliths?"],
        ),
        [
            ("Conservative Management", """(`OMS Reference` [p766])

- **Small single stone:** local heat, massage and sialogogues.
- **With infection:** first antibiotics and anti-inflammatory drugs, more sialogogues, sour food, gland massage and hyperhydration, hoping for spontaneous passage.
- The procedure for removal is chosen by the number, size and site of the stone and the age of the patient.
- **Milking the gland:** smaller stones lying peripherally, **no further than 2 cm** from the duct opening, removed by manipulation with lacrimal probes or dilators."""),
            ("Surgical Options", """(`OMS Reference` [p767])

| Situation | Procedure |
|---|---|
| Larger stone in the anterior duct | Sialolithectomy through an intraoral **ductotomy** under LA |
| Posterior stone | Removal under **GA** |
| Non-impacted stone | Intubate the duct with a fine soft plastic catheter and apply suction |
| Multiple stones, stones in the gland, very posterior stones, failed transoral route | **Removal of the gland**, extraoral approach under GA |

**Ductal cannulation**

1. After removing the stone, insert a paediatric cannula into the duct.
2. Suture in **two layers**: the duct over the cannula (keeps the duct intact and the orifice patent), then the superficial mucosa.
3. Secure the cannula to the adjoining mucosa with a suture and keep it for **2-4 weeks**.

This keeps the anatomical continuity, prevents stenosis and restores function of the whole gland."""),
            ("Transoral Sialolithotomy of the Submandibular Duct", """(`OMS Reference` [p767-p768])

The best procedure to remove submandibular duct stones surgically; it can be done under **local anaesthesia**.

1. Locate the exact site by X-rays and palpation.
2. Place a **suture behind the stone** to prevent backward movement.
3. Lift and hold the tongue with gauze.
4. Incise the mucosa **parallel to the duct**, sparing the lingual nerve and sublingual gland.
5. Dissect bluntly and displace tissues to find the duct.
6. Make a **longitudinal incision over the stone**.
7. Remove it with small forceps; crush a large stone with the forceps.
8. Pass a cannula to aspirate fragments and mucin.
9. Confirm patency of the duct anterior to the site with a probe.
10. Suture at the level of the **mucosa**."""),
            ("Approaches to Avoid Surgery", """(`OMS Reference` [p767])

**1. Extracorporeal piezoelectric shock wave lithotripsy (ESWL)**

- Non-invasive; shock waves from an external lithotripter fragment the stone.
- Fragments pass down the duct as flow is stimulated with sialogogues.
- First reported by **Marmary in 1986**. Average fragment size about **0.7 mm**.

**2. Intracorporeal (sialendoscopic) lithotripsy**

- Minimally invasive; shock waves delivered directly to the surface of the stone in the duct without damaging adjacent structures.
- Nahlieli sialendoscope (Karl Storz, Germany) with a **0.8 mm** lithotripter probe in the working channel.
- Retrieves stones; may also use laser to fragment them."""),
            ("Sialoendoscopy: Instrument and Indications", """(`OMS Reference` [p788])

- New minimally invasive technique for **diagnosis and treatment**, especially obstructive disease (stones, strictures, mucous plugs, adhesions). Strictures follow earlier gland infection, childhood infection such as mumps, or chronic recurrent sialadenitis.
- Superior diagnostic potential and less morbidity than traditional invasive techniques; safe and effective for sialadenitis and other conditions.
- A small video camera and light source at the end of a flexible cannula, introduced through the duct.
- Highly flexible **semirigid** cannula with a **nitinol** sheath; usually **80 mm long**, **1.1 mm** outer diameter. Semirigidity allows both visualisation and navigation.
- **Katz (1991)** introduced a **0.8 mm** flexible endoscope for salivary pathology.
- Under **LA** in the dental office or under **GA** in the operating room, depending on the obstruction."""),
            ("Sialoendoscopy: Procedure", """(`OMS Reference` [p788-p789])

1. Introduce the endoscope into the duct orifice after dilatation or through a small incision.
2. Dilate the duct and its branches with **saline**.
3. Keep up constant irrigation through a separate channel to overcome the sphincter-like contraction of the collapsed duct; it also removes debris and mucous plugs and improves vision.
4. Explore the internal anatomy for diagnosis or treatment.

| Problem | Technique |
|---|---|
| Stone **5 mm or less** | Intraoral technique: grasping or biopsy forceps; small wire Dormia basket; mechanical fragmentation (drills, needles); laser fibre fragmentation (carbon dioxide laser, with coagulative effect and protection of surrounding soft tissue) |
| Stone **over 5 mm** | Twofold: localise through the endoscope, dissect and remove; then insert a **sialastic stent** for **2-4 weeks** |
| Ductal stricture | Dilation balloon inflated up to **3 mm** (dilates most strictures), or expansion with grasping forceps used as a dilator |"""),
        ],
        [("Extracorporeal versus Intracorporeal Lithotripsy", ["Feature", "Extracorporeal", "Intracorporeal"],
          [["Invasiveness", "Non-invasive", "Minimally invasive"], ["Energy source", "External lithotripter", "Probe at the stone surface"], ["Fragment removal", "Pass with stimulated flow", "Retrieved through the scope"]])],
        "floor of mouth view of transoral sialolithotomy: retaining suture behind the stone, mucosal incision parallel to Wharton's duct, longitudinal duct incision over the stone.",
        [
            ("What decides treatment of a sialolith?", "Number, size and location (OMS Reference [p766])."),
            ("Treatment of a small single stone?", "Local heat, massage and sialogogues (p766)."),
            ("How far from the orifice can a stone be milked out?", "No further than 2 cm (p766)."),
            ("Best surgical procedure for submandibular duct stones?", "Transoral sialolithotomy (p767)."),
            ("Why the suture behind the stone?", "To prevent its backward movement (p768)."),
            ("Direction of the mucosal incision?", "Parallel to the duct (p768)."),
            ("Structures at risk?", "Lingual nerve and sublingual gland (p768)."),
            ("How long is the cannula kept?", "2 to 4 weeks (p767)."),
            ("Who first reported shock waves for sialoliths?", "Marmary, 1986 (p767)."),
            ("Fragment size after ESWL?", "About 0.7 mm (p767)."),
            ("Size of the usual sialoendoscope?", "80 mm long, 1.1 mm outer diameter (p788)."),
            ("Stone size for endoscopic intraoral retrieval?", "5 mm or less (p789)."),
            ("Balloon diameter for a stricture?", "Up to 3 mm (p789)."),
            ("When is the gland removed?", "Multiple, intraglandular or very posterior stones, or failed transoral route (p767)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "saliv_ch39_sialadenitis_mumps_bacterial",
        "Sialadenitis: Mumps, Acute Bacterial and Chronic Bacterial Infection",
        "14 min read",
        [
            "Sialadenitis is inflammation of the salivary glands, from retrograde contamination and stasis (OMS Reference, p768).",
            "Mumps: paramyxovirus, droplet spread, 75% bilateral parotid, incubation 2-3 weeks (p769).",
            "Mumps does not suppurate; serum amylase rises; complications include orchitis in 20% of young men (p769).",
            "Acute bacterial: Staphylococcus aureus and streptococci; unilateral tense tender gland with pus at Stensen's duct (p770).",
            "Sialography must not be done during suppuration (p770).",
        ],
        "Pus at the duct mouth separates bacterial parotitis from mumps.",
        (
            ["Classify sialadenitis. Describe the clinical features, complications and management of mumps and acute bacterial parotitis."],
            ["Mumps.", "Acute suppurative sialadenitis.", "Chronic recurrent sialadenitis."],
            ["Causative virus of mumps?", "Why is sialography avoided in acute infection?", "Age of mumps vaccination?"],
        ),
        [
            ("Definition and Pathogenesis", """(`OMS Reference` [p768-p769])

> **Sialadenitis:** "Inflammation of the salivary glands is known as sialadenitis."

**Pathogenesis:** (1) retrograde contamination of duct and parenchyma by oral bacteria; (2) stasis of salivary flow promotes acute suppurative infection. **Causes:** viral infections, bacterial infections, allergic reactions, systemic diseases. It may be acute or chronic."""),
            ("Mumps (Epidemic Parotitis): Etiology and Features", """(`OMS Reference` [p769])

- **Most common systemic viral infection** of the salivary glands; a **paramyxovirus**.
- Acute, contagious; airborne droplets through the upper respiratory tract; also urine or saliva. Usually the parotid; occasionally submandibular or sublingual.
- **75% bilateral** parotid, **25% unilateral**.
- Self-limiting, not dangerous; less common with vaccine. A childhood disease with greater complications in adults.
- History of local epidemic or contact. **Incubation 2-3 weeks.** Contagious up to **14 days after** symptoms resolve.

**Clinical features**

- Mild fever, headache, chills, vomiting, then pain below the ear and sudden firm rubbery or elastic swelling, often **raising the ear lobe**.
- Both sides, together or one following the other in **24-48 hours**.
- Excruciating ear pain on mastication; xerostomia, trismus, cervical lymphadenitis, tender glands, oedema of overlying skin.
- Symptoms last about a **week**.
- Reduced, viscous, turbid saliva increases the chance of ascending infection.
- Without secondary infection there is **no suppuration and no pus** from Stensen's duct; the papilla may be puffy and red."""),
            ("Mumps: Complications, Investigations and Management", """(`OMS Reference` [p769])

**Complications in adults** (gonads and central nervous system)

| Complication | Frequency as printed |
|---|---|
| Meningitis | 10% |
| Encephalitis | |
| Orchitis (testicular atrophy, sterility) | 20% of young men |
| Oophoritis | 5% of females |
| Epididymitis | |
| Deafness | Under 5%; permanent in 80% unilateral |
| Myocarditis, thyroiditis | |
| Pancreatitis | 5% |

Secondary infection leads to bacterial sialadenitis.

**Investigations:** raised **serum amylase** in the acute phase; antibodies confirm; culture of urine, saliva and CSF.

**Differential diagnosis:** swelling near the angle must not be mistaken for an infection from lower molars.

**Management:** self-limiting; antipyretics; antibiotics to prevent secondary infection.

**Prevention:** live attenuated vaccine (available **1967**), usually combined with measles and rubella, a single **subcutaneous** dose after **1 year** of age; booster at **4-6 years**."""),
            ("Acute Bacterial Sialadenitis", """(`OMS Reference` [p769-p770])

- Bacterial sialadenitis affects the **parotid** more commonly; the submandibular rarely.
- **Organisms:** Staphylococcus aureus, Streptococcus pyogenes, Streptococcus viridans, Pneumococcus, Actinomycetes.
- **Who:** neonates and children, or debilitated adults with poor oral hygiene.
- **Drugs reducing flow:** tranquillisers, anti-parkinson drugs, diuretics, antihistamines, tricyclic antidepressants.

**Clinical features:** sudden unilateral pain at the angle of the jaw; enlarged, tender, extremely painful gland; very tense swelling with little fluctuation; warm red skin; **pus from Stensen's duct** on pressing; fever and other signs of acute inflammation.

**Differential diagnosis:** from mumps by the pus at the ductal opening.

**Investigations:** leucocytosis; pus collected from Stensen's duct for culture and sensitivity without contamination by oral flora. **Sialography should not be performed during suppuration.**

**Management**

- Antibiotics.
- Palliative care; hydration.
- Sialogogues to stimulate flow.
- Oral hygiene by debridement and irrigation.
- If no improvement, drainage by **needle aspiration guided by CT or ultrasonography**."""),
            ("Chronic (Recurrent) Bacterial Sialadenitis", """(`OMS Reference` [p770])

- In children and adults. Idiopathic, or with duct obstruction, congenital stenosis, Sjogren's syndrome or viral infection; all except obstruction by stone are seen commonly in the parotid.
- **Organisms (low virulence, so changes are gradual):** S. viridans, Escherichia coli, Proteus, Pneumococci.
- **Features:** unilateral swelling at the angle of the jaw; recurrent disease has remissions; the gland may atrophy with reduced flow.

**Management**

- Antibiotics.
- Intraductal infusion of **erythromycin or tetracycline**.
- Occluding the ductal system with a protein solution.
- Excision of the gland in intractable cases."""),
            ("Specialty Considerations", """(`OMS Reference` [p758, p761, p783])

- Parotid swellings are very painful because of the tight fascia; drain with a vertical skin and horizontal deep incision `[p758]`.
- Sialography is contraindicated in acute infection: the contrast irritates, may rupture the duct and extravasate, and can push pyogenic organisms back through the gland `[p783]`."""),
        ],
        [("Mumps versus Acute Bacterial Parotitis", ["Feature", "Mumps", "Acute bacterial"],
          [["Cause", "Paramyxovirus", "Staphylococci, streptococci"], ["Side", "75% bilateral", "Unilateral"], ["Pus at duct", "Absent", "Present"], ["Lab", "Raised serum amylase, antibodies", "Leucocytosis, culture"], ["Treatment", "Symptomatic", "Antibiotics, hydration, drainage"]])],
        "comparison chart of mumps and acute bacterial parotitis with cause, side, pus at the duct and treatment.",
        [
            ("Define sialadenitis.", "Inflammation of the salivary glands (OMS Reference [p768])."),
            ("Virus of mumps?", "Paramyxovirus (p769)."),
            ("Incubation period?", "2 to 3 weeks (p769)."),
            ("Proportion bilateral?", "75% (p769)."),
            ("Contagious until when?", "14 days after symptoms resolve (p769)."),
            ("Serum marker in acute mumps?", "Raised amylase (p769)."),
            ("Orchitis risk in young men?", "20% (p769)."),
            ("Year the mumps vaccine became available?", "1967 (p769)."),
            ("Booster age?", "4 to 6 years (p769)."),
            ("Commonest gland in bacterial sialadenitis?", "Parotid (p770)."),
            ("Pathognomonic bedside sign of bacterial parotitis?", "Purulent discharge from Stensen's duct (p770)."),
            ("Intraductal antibiotics in chronic disease?", "Erythromycin or tetracycline (p770)."),
            ("Why no sialography during suppuration?", "Irritation, duct rupture and retrograde spread (p783)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "saliv_ch39_mucocele_ranula",
        "Mucocele and Ranula: Salivary Gland Cysts",
        "12 min read",
        [
            "Salivary gland cysts are called mucoceles (muco: mucous; coele: cavity) (OMS Reference, p771).",
            "Extravasation type (common): trauma lacerates a duct; wall of granulation tissue, no epithelial lining (p771).",
            "Retention type: duct obstruction dilates the duct; may show ductal epithelium (p771-p772).",
            "Ranula is a floor of mouth mucocele resembling the belly of a frog; plunging ranula herniates through mylohyoid (p774-p775).",
            "Remove the associated gland acini to reduce recurrence (p774).",
        ],
        "A firm well-demarcated lump of the upper lip is more likely a salivary neoplasm than a mucocele.",
        (
            ["Define mucocele. Describe its types, pathogenesis, clinical features and treatment. Add a note on ranula."],
            ["Ranula.", "Plunging ranula.", "Mucous extravasation versus retention cyst."],
            ["Which mucocele has no epithelial lining?", "Why is it called ranula?", "Treatment of simple ranula?"],
        ),
        [
            ("Definition and Types", """(`OMS Reference` [p771])

> **Mucocele:** "This is a swelling due to the accumulation of saliva, as a result of obstruction or trauma to the salivary gland ducts."

Two types, differing in pathogenesis: (1) **extravasation** type (the common one) and (2) **retention** type."""),
            ("Pathogenesis", """(`OMS Reference` [p771-p772])

**Mucous extravasation cyst**

1. Trauma (biting the lip or cheek, pinching the lip with extraction forceps) lacerates a duct, commonly of a minor gland.
2. Mucin extravasates into connective tissue.
3. Inflammation draws neutrophils and macrophages.
4. Granulation tissue forms the wall; **no epithelial lining** is seen.
5. Scarring follows in and around the gland.

**Mucous retention cyst**

1. Obstruction of the duct, commonly by a sialolith, periductal scar or impinging tumour.
2. Saliva accumulates and dilates the duct into a cyst-like lesion.
3. **Ductal epithelium** may be present histologically."""),
            ("Clinical Features", """(`OMS Reference` [p772-p773])

- Painless swelling, may be recurrent; some patients notice an increase at meal time.
- **Extravasation type:** lower lip and tongue (common sites of trauma); 2nd decade and children.
- **Retention type:** less common, rarely in the lower lip; palate, cheek, floor of mouth, maxillary sinus; middle aged.
- A **well-demarcated lesion of the upper lip** could be a salivary neoplasm rather than a mucocele.

| Superficial mucocele | Deep mucocele |
|---|---|
| Resembles a vesicle or bulla | Covered by normal-looking mucosa |
| Bluish translucency | Normal colour |
| Fluctuant | Firm, well circumscribed |
| Usually 4 mm to 1 cm; thin wall, ruptures easily | Present longer; some regress and enlarge periodically |"""),
            ("Differential Diagnosis and Treatment", """(`OMS Reference` [p774])

**Differential diagnosis:** salivary gland neoplasms, vascular malformation, neurofibroma, lipoma.

**Treatment:** surgical excision. Recurrence is common; it is minimised by removing the **associated salivary gland acini** as well."""),
            ("Ranula", """(`OMS Reference` [p774-p775])

- A special mucocele of the **floor of the mouth**; the translucent bluish dome looks like the underbelly of a frog (**rana**).
- Formed by **trauma to the submandibular or sublingual ducts**.
- Painless swelling on one side of the floor of the mouth; **fluctuant, non-pitting**.
- Superficial or deep to mylohyoid. **Superficial:** bluish translucency. **Deep:** mucosal colour, soft, freely movable.
- A very large one displaces the tongue **medially and upwards**.
- **Plunging ranula:** a rare variety that herniates through mylohyoid as a neck swelling; from mucous extravasation."""),
            ("Treatment of Ranula", """(`OMS Reference` [p775])

- Large ranulas may be **marsupialised**.
- The thinned mucosa ruptures when injured, mucoid fluid spills into the tissues and re-accumulates as the area heals, so ranulas show **remissions and reappearances**.
- **Simple ranula:** removal of the **sublingual gland** by an intraoral approach.
- **Long-standing plunging ranula:** excision of **both sublingual and submandibular glands** with the lesion to prevent recurrence, as printed."""),
            ("Differential Diagnosis of Ranula", """(`OMS Reference` [p775])

| Lesion | Distinguishing point |
|---|---|
| Angioma | Not as firm as ranula |
| Lipoma | Firmer than ranula |
| Dermoid cyst | In the midline; doughy on pressure |"""),
        ],
        [("Extravasation versus Retention Cyst", ["Feature", "Extravasation", "Retention"],
          [["Cause", "Trauma, duct laceration", "Duct obstruction"], ["Lining", "Granulation tissue, no epithelium", "Ductal epithelium may be present"], ["Age", "2nd decade, children", "Middle age"], ["Site", "Lower lip, tongue", "Palate, cheek, floor of mouth, sinus"]])],
        "side by side sketch of extravasation and retention mucocele, and a coronal floor of mouth sketch of simple and plunging ranula in relation to mylohyoid.",
        [
            ("Meaning of mucocele?", "Muco is mucous, coele is cavity (OMS Reference [p771])."),
            ("Commoner type?", "Extravasation (p771)."),
            ("Lining of an extravasation cyst?", "No epithelium; granulation tissue wall (p771)."),
            ("Causes of retention cyst?", "Sialolith, periductal scar, impinging tumour (p771)."),
            ("Usual size of a superficial mucocele?", "4 mm to 1 cm (p773)."),
            ("Commonest site of extravasation mucocele?", "Lower lip (p772)."),
            ("Why remove the acini?", "To reduce recurrence (p774)."),
            ("Why is it called ranula?", "Looks like the underbelly of a frog (rana) (p774)."),
            ("Pitting or non-pitting?", "Non-pitting and fluctuant (p774)."),
            ("Define plunging ranula.", "Ranula herniating through mylohyoid to present in the neck (p775)."),
            ("Treatment of simple ranula?", "Intraoral removal of the sublingual gland (p775)."),
            ("Midline doughy swelling is?", "Dermoid cyst (p775)."),
            ("Effect of a large ranula on the tongue?", "Medial deviation and elevation (p775)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "saliv_ch39_benign_tumors",
        "Salivary Gland Tumors: Distribution, Pleomorphic Adenoma and Warthin's Tumor",
        "14 min read",
        [
            "75% of salivary tumours are parotid and 80% of those are benign; 10% are sublingual or minor, of which 60-70% are malignant (OMS Reference, p775).",
            "Pleomorphic adenoma: over 50% of all salivary tumours and 90% of benign ones; 90% parotid (p775).",
            "4th to 6th decades, females; painless, firm, encapsulated, mobile, does not ulcerate or paralyse (p775-p776).",
            "Excise with adequate margins, spare the facial nerve, do not spill; radioresistant (p776).",
            "Warthin's tumour: parotid, males in the 5th decade, linked to smoking (p776).",
        ],
        "The smaller the gland, the more likely a salivary tumour is malignant.",
        (
            ["Classify salivary gland tumours. Describe the clinical features and management of pleomorphic adenoma of the parotid."],
            ["Pleomorphic adenoma.", "Warthin's tumour.", "Mixed tumour."],
            ["Why is it called mixed tumour?", "Is pleomorphic adenoma radiosensitive?", "Other name of Warthin's tumour?"],
        ),
        [
            ("Distribution of Salivary Tumours", """(`OMS Reference` [p775])

| Gland | Share of tumours | Behaviour |
|---|---|---|
| Parotid | About 75% | 80% benign |
| Submandibular | 15% | 50% benign, 50% malignant |
| Sublingual and minor | 10% | 60-70% malignant |

**Benign tumours:** pleomorphic adenoma, Warthin's tumour, basal cell adenoma, canalicular adenoma, oxyphilic adenoma, myoepithelioma, ductal papilloma."""),
            ("Pleomorphic Adenoma: Nature and Histogenesis", """(`OMS Reference` [p775])

- More than **50% of all** salivary tumours and **90% of benign** ones.
- Major and minor glands; **90% parotid, 7% submandibular, 3% others**.
- Histogenesis and management have been much debated. Most workers believe it arises from the **myoepithelial cell**.
- Both epithelial and connective tissue elements are seen, giving the name **mixed tumour**."""),
            ("Pleomorphic Adenoma: Clinical Features", """(`OMS Reference` [p775-p776])

- Parotid most commonly, then minor glands of palate and lip; less often submandibular.
- **4th to 6th decades**, commoner in **females**.
- Small painless nodule at the angle of the mandible or beneath the ear lobe; slow growth, characteristically **intermittent**.
- Well circumscribed, **encapsulated**, firm, may show cystic degeneration.
- Readily movable, not fixed to deeper tissues or skin.
- May grow very large but **does not ulcerate**; no tissue destruction, pain or facial paralysis.
- **Palatal** tumours are noticed early (difficulty in mastication and speech); they may be fixed to the underlying bone but do not invade it."""),
            ("Diagnosis and Differential Diagnosis", """(`OMS Reference` [p776])

- A painless, nodular, firm growth without ulceration suggests it; **biopsy** confirms.
- Minor gland lesions are usually not more than 2 cm: **excisional biopsy** is preferred.

**Differential diagnosis:** other adenomas such as Warthin's tumour; lipoma; hyperplastic lymph nodes; neurilemmoma of the facial nerve."""),
            ("Treatment and Complications", """(`OMS Reference` [p776])

- **Surgical excision.** Parotid: removal with adequate margins, careful dissection and **preservation of the facial nerve**.
- Intraoral lesions can be treated a little more conservatively.
- Submandibular: excision of the gland with the tumour.
- **Do not spill** tumour tissue, which is highly implantable.
- **Irradiation is contraindicated:** the tumour is radioresistant.

**Complications**

- Incomplete excision leads to **recurrence**.
- Long-standing untreated tumours may undergo **malignant transformation**: hardness, ulceration, facial paralysis or nodal involvement."""),
            ("Warthin's Tumour (Papillary Cystadenoma Lymphomatosum)", """(`OMS Reference` [p776])

- Benign tumour of the **parotid**; submandibular or minor involvement very rare.
- Usually **males**, **5th decade**; association with **smoking** highlighted.
- Firm, non-tender, circumscribed mass at the angle or ramus or beneath the ear lobe; may affect **both parotids**, one side after the other.
- **Sialography:** when large enough, a non-filling, space-occupying, tissue-displacing tumour.
- Confirm by biopsy; **treat by surgical excision**."""),
        ],
        [("Pleomorphic Adenoma versus Warthin's Tumour", ["Feature", "Pleomorphic adenoma", "Warthin's tumour"],
          [["Age and sex", "4th-6th decade, female", "5th decade, male"], ["Site", "Parotid, palate, submandibular", "Parotid"], ["Bilateral", "Not described", "May be"], ["Risk factor", "Not given", "Smoking"], ["Feel", "Firm, lobulated, mobile", "Softer, cystic"]])],
        "diagram of the share of tumours by gland with the benign to malignant ratio, and a lobulated encapsulated parotid mass raising the ear lobe.",
        [
            ("Share of salivary tumours in the parotid?", "About 75% (OMS Reference [p775])."),
            ("Share of parotid tumours that are benign?", "80% (p775)."),
            ("Submandibular benign to malignant ratio?", "50:50 (p775)."),
            ("Commonest salivary tumour?", "Pleomorphic adenoma (p775)."),
            ("Its share of benign tumours?", "90% (p775)."),
            ("Cell of origin favoured?", "Myoepithelial cell (p775)."),
            ("Peak decades?", "4th to 6th, females (p775)."),
            ("Does it ulcerate?", "No (p776)."),
            ("Radiosensitivity?", "Radioresistant; irradiation contraindicated (p776)."),
            ("Why avoid spillage?", "The tumour is highly implantable (p776)."),
            ("Other name of Warthin's tumour?", "Papillary cystadenoma lymphomatosum (p776)."),
            ("Habit linked with Warthin's tumour?", "Smoking (p776)."),
            ("Signs of malignant transformation?", "Hardness, ulceration, facial palsy, nodes (p776)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "saliv_ch39_malignant_sialometaplasia",
        "Malignant Salivary Tumors and Necrotizing Sialometaplasia",
        "13 min read",
        [
            "Malignant tumours occur at 50-60 years, 10 years later than benign ones (OMS Reference, p776).",
            "Mucoepidermoid carcinoma: low, intermediate and high grade; equal sex ratio; commonest in children (p776).",
            "Adenoid cystic carcinoma (cylindroma): perineural invasion; radical excision; radioresistant (p778).",
            "Necrotizing sialometaplasia: ischaemic inflammatory lesion of minor glands that mimics cancer (p778).",
            "Necrotizing sialometaplasia heals by itself in 6-8 weeks (p779).",
        ],
        "A palatal ulcer that looks like cancer in a man of 50 may heal by itself: biopsy deeply before cutting widely.",
        (
            ["Describe the malignant tumours of the salivary glands and their management."],
            ["Mucoepidermoid carcinoma.", "Adenoid cystic carcinoma.", "Necrotizing sialometaplasia."],
            ["Why is it called cylindroma?", "Which carcinoma shows perineural invasion?", "Healing time of necrotizing sialometaplasia?"],
        ),
        [
            ("Malignant Tumours: Overview", """(`OMS Reference` [p776])

- Common ones: **mucoepidermoid carcinoma, adenoid cystic carcinoma, malignant mixed tumour, acinic cell carcinoma**.
- Major and minor glands; usually **50-60 years**, about 10 years older than for benign tumours.
- Some occur younger, most often mucoepidermoid carcinoma, which can affect children."""),
            ("Mucoepidermoid Carcinoma", """(`OMS Reference` [p776-p778])

- Famous for **varied biological behaviour**. Graded **low, intermediate and high**.
- Low grade behaves almost like a benign tumour with very good prognosis; high grade is very aggressive.
- Equal in males and females.

**Clinical features (depend on grade)**

- Slow or rapid growth; usually painless swelling of parotid, other major or minor glands.
- Intraorally: palate, buccal mucosa, tongue, retromolar area.
- **High grade:** pain, ulceration, facial paralysis, local destruction, regional nodes, late metastasis to **lung, bone and brain**.
- Intraoral tumours often undergo **cystic degeneration** and mimic a mucocele: confirm by biopsy.

**Intraosseous mucoepidermoid carcinoma:** within the jaws, commonly the mandible, from entrapped mucous glands, epithelium of odontogenic cysts or aberrant salivary tissue; behaves like the extraosseous form.

**Treatment:** surgical excision, **more radical than for pleomorphic adenoma**."""),
            ("Adenoid Cystic Carcinoma (Cylindroma)", """(`OMS Reference` [p778])

- Called **cylindroma** from its histological appearance.
- Slow-growing swelling that may mimic a benign tumour clinically and histologically, but with greater local destruction and invasiveness, commonly **perineural invasion**.
- **Treatment:** radical excision. **Radioresistant**, so irradiation is not a primary treatment."""),
            ("Other Malignant Tumours", """(`OMS Reference` [p778])

Basal cell carcinoma, papillary cystadenocarcinoma, serous cell adenocarcinoma, malignant oncocytoma and others. Biologically aggressive: treat **radically, followed by irradiation**."""),
            ("Necrotizing Sialometaplasia: Nature and Features", """(`OMS Reference` [p778-p779])

- Inflammatory lesion of **unknown etiology** affecting **minor** salivary glands.
- **Pathogenesis:** trauma causing ischaemia, acinar necrosis and squamous metaplasia of ductal epithelium.
- Mimics malignancy clinically and histologically.
- Commonly **men in the 5th and 6th decades**; palate, lip or retromolar pad.
- A large ulcer or ulcerated nodule, well demarcated, with an inflamed edge."""),
            ("Necrotizing Sialometaplasia: Diagnosis and Management", """(`OMS Reference` [p779])

**Differential diagnosis:** mucoepidermoid carcinoma, adenoid cystic carcinoma, squamous cell carcinoma. Confirm by biopsy with **adequate tissue**, because of histological confusion with malignancy.

**Management**

- Debridement with hydrogen peroxide or saline.
- Gentian violet.
- Self-limiting; heals in **6-8 weeks**."""),
        ],
        [("Mucoepidermoid versus Adenoid Cystic Carcinoma", ["Feature", "Mucoepidermoid", "Adenoid cystic"],
          [["Special point", "Three grades; cystic change mimics mucocele", "Perineural invasion"], ["Age", "Can affect children", "Older adults"], ["Treatment", "Excision, more radical than for pleomorphic adenoma", "Radical excision; radioresistant"]])],
        "flowchart of mucoepidermoid carcinoma grades with behaviour, and of necrotizing sialometaplasia from ischaemia to ulcer to healing in 6 to 8 weeks.",
        [
            ("Usual age of salivary malignancy?", "50 to 60 years (OMS Reference [p776])."),
            ("Commonest malignancy in children?", "Mucoepidermoid carcinoma (p776)."),
            ("Grades of mucoepidermoid carcinoma?", "Low, intermediate and high (p776)."),
            ("Distant metastasis of high grade tumour?", "Lung, bone and brain (p778)."),
            ("What can intraoral mucoepidermoid carcinoma mimic?", "Mucocele (p778)."),
            ("Commonest jaw for intraosseous type?", "Mandible (p778)."),
            ("Cylindroma is?", "Adenoid cystic carcinoma (p778)."),
            ("Its typical spread?", "Perineural invasion (p778)."),
            ("Is it radiosensitive?", "No, radioresistant (p778)."),
            ("Pathogenesis of necrotizing sialometaplasia?", "Ischaemia, acinar necrosis, squamous metaplasia (p778)."),
            ("Commonest patients?", "Men in the 5th and 6th decades (p778)."),
            ("Local applications?", "Hydrogen peroxide or saline debridement, gentian violet (p779)."),
            ("Healing time?", "6 to 8 weeks (p779)."),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "saliv_ch39_sialadenosis_sjogren",
        "Sialadenosis and Sjogren's Syndrome",
        "12 min read",
        [
            "Sialadenosis: non-inflammatory, non-neoplastic, painless, usually bilateral parotid swelling, commoner in women (OMS Reference, p779).",
            "Sjogren's: primary is dry eyes and dry mouth; secondary adds rheumatoid arthritis, SLE or polyarteritis nodosa (p779).",
            "Women over 40; female to male 10:1 (p780).",
            "Schirmer test: normal wets 15 mm in 5 minutes; Sjogren's under 5 mm (p781).",
            "Sialogram: branchless fruit laden tree, snowstorm or cherry blossom (p779, p781).",
        ],
        "Two of three eye tests abnormal means dry eyes: Schirmer, Rose Bengal and tear break-up time.",
        (
            ["Describe the clinical features, investigations and diagnosis of Sjogren's syndrome."],
            ["Sjogren's syndrome.", "Sialadenosis.", "Schirmer test."],
            ["Triad originally described?", "Sex ratio in Sjogren's?", "Sialographic appearance?"],
        ),
        [
            ("Sialadenosis (Sialoses)", """(`OMS Reference` [p779])

> **Sialadenosis:** "There are several conditions which can produce noninflammatory, nonneoplastic swelling of the salivary gland, which are referred to as sialadenosis (sialoses)."

Painless, usually **bilateral**, commoner in **women**, commonly the **parotid**.

**Occurs in**

- Autoimmune disorders.
- Hormonal disorders: pregnancy, hypothyroidism.
- Diabetes mellitus.
- Alcoholic cirrhosis.
- Diseases of pancreas and kidney.
- Anorexia nervosa.
- Malnutrition.
- HIV-associated salivary gland disorders."""),
            ("Sjogren's Syndrome: Definition and Etiology", """(`OMS Reference` [p779-p780])

- Originally described as a **triad: dry eyes, xerostomia and rheumatoid arthritis**.
- **Primary:** dry eyes and xerostomia only.
- **Secondary:** the two symptoms with rheumatoid arthritis, systemic lupus erythematosus, polyarteritis nodosa and others.
- Etiology unknown; genetic, hormonal, infective and immunological factors suggested; most authorities hold an **immunological mechanism** to be the main intrinsic factor."""),
            ("Clinical Features", """(`OMS Reference` [p780])

- Mainly women **over 40**, though children and young adults can be affected; **female to male 10:1**.
- Dry eyes and dry mouth from lacrimal and salivary hypofunction, with pain, burning and ulceration of oral and conjunctival mucosa.
- Nasal, bronchial, vaginal and other glands may also be hyposecretory.
- **Rheumatoid arthritis** most often accompanies secondary disease.
- **Primary** disease shows parotid enlargement, purpura and lymphadenopathy."""),
            ("Laboratory Findings", """(`OMS Reference` [p780-p781])

- Over **75%** have polyclonal hyperglobulinaemia; many develop cryoglobulins.
- Organ and tissue specific antibodies: **antisalivary duct antibodies, rheumatoid factor, antinuclear antibodies**.
- Raised ESR in **80%**."""),
            ("Eye Tests", """(`OMS Reference` [p781])

| Test | Method and result |
|---|---|
| **Schirmer** | Strip of filter paper in the lower conjunctival sac: normal wets **15 mm in 5 minutes**; Sjogren's **under 5 mm** |
| **Rose Bengal dye** | Detects damaged and denuded areas of the cornea |
| **Tear break-up time (BUT)** | Slit lamp: interval between a complete blink and appearance of a dry spot on the cornea |

**If two of the three tests are abnormal, the patient has dry eyes.**"""),
            ("Salivary Tests and Sialography", """(`OMS Reference` [p781-p782])

- Parotid flow rate, biopsy and salivary scintigraphy measure gland function.
- **Sialochemistry:** raised IgA, K, Na.
- **Sialography:** cavitary defects filled with contrast, the "**branchless fruit laden tree**" or "**cherry blossom**" appearance (also called snowstorm `[p779]`).
- Widespread punctate sialectasis, considerable retention in the emptying phase, main duct usually normal.

**Management:** the chapter does not set out a specific treatment for Sjogren's syndrome; the xerostomia measures (topic on xerostomia, `[p765]`) apply to the dry mouth."""),
        ],
        [("Primary versus Secondary Sjogren's", ["Feature", "Primary", "Secondary"],
          [["Components", "Dry eyes, dry mouth", "Plus rheumatoid arthritis, SLE, polyarteritis nodosa"], ["Noted features", "Parotid enlargement, purpura, lymphadenopathy", "Most often rheumatoid arthritis"]]),
         ("Sialadenosis versus Sialadenitis", ["Feature", "Sialadenosis", "Sialadenitis"],
          [["Nature", "Non-inflammatory, non-neoplastic", "Inflammatory"], ["Pain", "Painless", "Painful in acute disease"], ["Sides", "Usually bilateral", "Bacterial usually unilateral"]])],
        "triad diagram of Sjogren's syndrome with primary and secondary forms and the three eye tests.",
        [
            ("Define sialadenosis.", "Non-inflammatory, non-neoplastic swelling of the salivary gland (OMS Reference [p779])."),
            ("Commonest gland in sialadenosis?", "Parotid, bilateral (p779)."),
            ("Original Sjogren triad?", "Dry eyes, xerostomia, rheumatoid arthritis (p779)."),
            ("Difference between primary and secondary?", "Secondary has an associated connective tissue disease (p779)."),
            ("Sex ratio?", "Female to male 10:1 (p780)."),
            ("Age?", "Women over 40 (p780)."),
            ("ESR raised in what share?", "80% (p781)."),
            ("Normal Schirmer value?", "15 mm in 5 minutes (p781)."),
            ("Schirmer value in Sjogren's?", "Under 5 mm (p781)."),
            ("Dye used for the cornea?", "Rose Bengal (p781)."),
            ("Antibodies found?", "Antisalivary duct, rheumatoid factor, antinuclear (p781)."),
            ("Sialographic appearance?", "Cherry blossom or branchless fruit laden tree (p781)."),
            ("Sialochemistry changes?", "Raised IgA, potassium, sodium (p781)."),
        ],
    ),
]
