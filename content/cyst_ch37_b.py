# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 9, Cysts and Tumors
Chapter 37: Cysts of the Jaws and Oral/Facial Soft Tissues (OMS Reference, PDF pages 669-682), part B

Essay topics in this file:
8. Developmental fissural, incisive canal, nasolabial and median lingual cysts
9. Solitary bone cyst and Stafne's bone cavity
10. Aneurysmal bone cyst
11. Cysts of the maxillary antrum, mucocele and ranula
12. Dermoid, epidermoid, branchial, thyroglossal, hygroma, parasitic and heterotopic cysts
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cyst_ch37_a import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "cyst_ch37_fissural_nasopalatine_nasolabial_cysts",
        "Nonodontogenic Developmental Cysts: Median Mandibular, Median Palatal, Globulomaxillary, Nasopalatine, Nasolabial and Median Lingual",
        "11 min read",
        [
            "Fissural cysts arise from epithelium entrapped in lines of closure of the facial processes (OMS Reference, p669).",
            "Globulomaxillary: pear-shaped radiolucency between maxillary lateral incisor and canine, apex to the crest, vital teeth, root divergence (p671).",
            "Nasopalatine duct cyst: commonest maxillary developmental nonodontogenic cyst, 1% of population, heart-shaped, vital central incisors (p671).",
            "A fossa shadow under 6 mm wide is a normal incisive fossa (Kay 1972) (p671).",
            "Nasolabial cyst: soft tissue, above the buccal sulcus under the ala, women, 3rd-5th decades, intraoral removal (p678).",
        ],
        "In every one of these the adjacent teeth are vital; a nonvital tooth moves the diagnosis to a radicular cyst.",
        (
            ["Classify fissural cysts and describe the nasopalatine duct cyst."],
            ["Globulomaxillary cyst.", "Median palatal cyst.", "Median mandibular cyst.", "Nasolabial cyst.", "Anterior median lingual cyst."],
            ["Radiographic shape of nasopalatine cyst?", "Normal width of incisive fossa?", "Why is nasoalveolar a misnomer?"],
        ),
        [
            ("Developmental Fissural Cysts", """(`OMS Reference` [p669]; Fig. 37.11)

Nonodontogenic cysts from **epithelial inclusions or entrapment in the lines of closure** of developing facial processes; each is correlated with its anatomic location."""),
            ("Median Mandibular Cyst", """(`OMS Reference` [p670])

The mandibular mesenchyme fuses beneath the epithelium, so these should not exist; probably from epithelial inclusions at the symphysis. Least common fissural cyst; no sex predilection; midline mandible; small (**1 to 3 cm**); teeth vital, may diverge; labial swelling; well defined round or ovoid with intact lamina dura; stratified squamous lining, wall may be inflamed. Differentiate from primordial or residual cyst; **enucleate without damaging incisor apices.**"""),
            ("Median Palatal Cyst", """(`OMS Reference` [p670-p671])

Controversial: true fissural cyst of the palatal processes, or posterior extension of an incisive canal cyst (median palatine) or anterior extension (median alveolar). Rare, adults. In the alveolus: **median alveolar cyst**; between incisive fossa and posterior hard palate: **median palatal cyst.** Silent unless large (ovoid mid-palatal or mid-alveolar swelling). **Maxillary occlusal view.** Lining stratified squamous, pseudostratified ciliated columnar or cuboidal with chronic inflammation. Differentiate from midline primordial cyst; enucleate with primary closure."""),
            ("Globulomaxillary (Lateral Fissural) Cyst", """(`OMS Reference` [p671])

Since **Thoma (1937)** thought to arise from inclusions at fusion of the globular (now premaxillary) process of the frontonasal process with the maxillary process; controversial: may be primordial from supernumeraries, developmental periodontal, residual or lateral periodontal cysts.

- Uncommon, adults, either sex; **between maxillary lateral incisor and canine.**
- Crowns tilted together, **roots diverge**, both teeth **vital.**
- Spherical when small; then **pear-shaped** radiolucency with apex toward the alveolar crest; lamina dura preserved.
- Pseudostratified ciliated columnar lining (often nasal mucosa); thick wall with plasma cells and lymphocytes.
- **Enucleation** sparing adjacent roots, primary closure."""),
            ("Nasopalatine Duct (Incisive Canal) Cyst", """(`OMS Reference` [p671-p672]; Figs 37.12, 37.13)

True nonodontogenic cyst from embryonic epithelial remnants in the nasopalatine canal. **Mayer (1914)** described it as a "supernumerary nasal sinus". **1% of population.**

- **Commonest maxillary developmental nonodontogenic cyst**; slight male; 4th to 6th decades.
- Anywhere along the canal, more in the lower part between central incisor apices; variant: **cyst of the palatine papilla** (soft tissue only).
- Mostly asymptomatic (rarely beyond **1.5 to 2 cm**): recurrent midline swelling palatally or labially, fluctuant; tooth displacement; pain; **salty discharge** from a sinus near the incisive papilla; burning or numbness from pressure on nasopalatine nerves. Central incisors vital.
- **Radiology:** well defined round, ovoid or **heart-shaped** (notched by nasal septum, superimposed nasal spine, or bilateral cysts in Stenson canals). **Kay (1972):** a fossa shadow **less than 6 mm** wide without symptoms is normal. Root divergence with intact lamina dura.
- **Histology:** stratified squamous low down, pseudostratified columnar, cuboidal or ciliated higher; mucous glands, goblet cells and cilia point to canal origin, as do nerves and vessels in the capsule; hyaline cartilage may be seen.
- **Aspiration** rules out a normal fossa; mucoid or pus.
- **Treatment:** enucleation via a **palatal flap** (gingival margin or crestal incision canine to canine), salvaging the neurovascular bundle; interdental sutures; acrylic stent prevents hematoma."""),
            ("Nasolabial Cyst", """(`OMS Reference` [p678])

A true soft tissue fissural cyst not in bone, so **"nasoalveolar" is a misnomer**; also nasoextra-alveolar, nasal vestibule, nasal wing, mucoid cyst of nose.

- Uncommon; 3rd to 5th decades; **females**; above the buccal sulcus **under the ala** at the junction of globular, lateral nasal and maxillary processes; usually unilateral.
- Swelling lifts the nasolabial fold and obliterates the labial sulcus; bulging into inferior meatus obstructs breathing; fluctuant, painless unless infected (discharge to nose or mouth).
- **Theories:** remnants entrapped along fusion of maxillary, median nasal and lateral nasal processes; misplaced or remnant nasolacrimal duct epithelium (lower anterior mature duct); mucous cysts of nasal floor lining or labial sulcus glands; sequestered epithelium from the groove between maxillary and lateral nasal processes.
- Lining pseudostratified columnar, cuboidal or ciliated, sometimes squamous, with goblet cells; straw or whitish mucinous fluid.
- **Intraoral surgical removal**, taking care at the nasal mucosa."""),
            ("Anterior Median Lingual Cyst", """(`OMS Reference` [p678])

Rare, almost always present since birth; anterior two thirds of the tongue; fluctuant dorsal swelling. From epithelium entrapped between the lateral lingual tubercles. Lining stratified squamous, pseudostratified ciliated columnar or cuboidal, may be parakeratinized. Incision and drainage recurs: **enucleate.**"""),
        ],
        [("Nasopalatine versus Globulomaxillary Cyst", ["Feature", "Nasopalatine", "Globulomaxillary"],
          [["Site", "Midline between central incisors", "Between lateral incisor and canine"], ["Shape", "Heart-shaped or ovoid", "Inverted pear"],
           ["Lining", "Varies with level", "Pseudostratified ciliated columnar"], ["Teeth", "Vital", "Vital"], ["Source", "OMS Reference [p671-p672]", ""]])],
        "a palate showing the sites: nasopalatine, median palatal, median alveolar, globulomaxillary and nasolabial.",
        [
            ("How do fissural cysts arise?", "From epithelium entrapped in lines of closure of facial processes. [p669]"),
            ("Size of median mandibular cyst?", "About 1 to 3 cm. [p670]"),
            ("Median alveolar versus median palatal?", "In the alveolus versus between incisive fossa and posterior hard palate. [p670]"),
            ("Who described the globulomaxillary cyst?", "Thoma, 1937. [p671]"),
            ("Shape of globulomaxillary cyst?", "Pear-shaped, apex toward the crest. [p671]"),
            ("Vitality of adjacent teeth?", "Normal. [p671]"),
            ("Commonest maxillary nonodontogenic cyst?", "Nasopalatine duct cyst. [p671]"),
            ("Who first described it?", "Mayer, 1914. [p671]"),
            ("Why heart-shaped?", "Notching by nasal septum or superimposed nasal spine. [p671]"),
            ("Upper limit of normal fossa width?", "Under 6 mm (Kay 1972). [p671]"),
            ("Flap for nasopalatine cyst?", "Palatal flap canine to canine, keeping the bundle. [p672]"),
            ("Site of nasolabial cyst?", "Soft tissue under the ala of the nose. [p678]"),
            ("Treatment of median lingual cyst?", "Enucleation. [p678]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "cyst_ch37_solitary_bone_cyst_and_stafne_cavity",
        "Pseudocysts: Solitary (Traumatic) Bone Cyst and Stafne's Idiopathic Bone Cavity",
        "8 min read",
        [
            "Solitary bone cyst (traumatic, hemorrhagic, unicameral): probably a misnomer; 10-20 years, males; mandibular canine and molar region above the canal (OMS Reference, p672-p673).",
            "Characteristic scalloped dome-shaped upper border between the roots; teeth vital, lamina dura intact (p673).",
            "Often an empty cavity; exploration with gentle curettage causes bleeding and healing (p673).",
            "Stafne cavity: not a cyst; below the inferior alveolar canal, near third molar, males over 40, 1-3 cm with dense radiopaque margin (p673-p674).",
            "Stafne cavity needs no surgery, only radiographic follow-up (p674).",
        ],
        "Above the canal and scalloping between roots: solitary bone cyst. Below the canal and well corticated near the angle: Stafne cavity.",
        (
            ["Describe the nonepithelial cysts of the jaws."],
            ["Solitary bone cyst.", "Stafne's bone cavity.", "Theories of etiology of the traumatic bone cyst."],
            ["Other names of solitary bone cyst?", "Where is Stafne's cavity?", "Contents on aspiration?"],
        ),
        [
            ("Solitary Bone Cyst: Names and Etiology", """(`OMS Reference` [p672-p673]; Fig. 37.14)

Also **traumatic** or **hemorrhagic extravasation bone cyst**; the term cyst is probably a misnomer. Similar lesions at proximal humerus and femoral and tibial shafts: **unicameral bone cyst.**

**Theories:** trauma and intramedullary hemorrhage with failure of organization, clot liquefies; spontaneous atrophy in a central benign giant cell lesion; abnormal calcium metabolism; chronic low grade infection; ischemic necrosis of fatty marrow; aberration of local bone development. **Recent theory:** osteogenic cells fail to differentiate and form synovial tissue instead of bone."""),
            ("Solitary Bone Cyst: Features", """(`OMS Reference` [p673])

- Uncommon; first two decades, **10 to 20 years**; **males** (more trauma); rarity in older suggests natural cure.
- Rare in maxilla; mostly **subapical above the inferior dental canal**, canine and molar region; sometimes incisors.
- 1 cm to massive; usually symptomless; cortex thinned; expansion late, may first be lingual below the mylohyoid ridge; teeth vital; molar eruption may be prevented.
- **Radiology:** unilocular; pushes up between roots giving a **scalloped dome-shaped** upper border; anterior lesions round or oval without indentation; roots may be displaced, lamina dura intact, no resorption; cortical distension uncommon.
- **Histology:** often empty, no lining; thin membrane, granulation or clot; loose vascular fibrous tissue with hemosiderin and small multinucleate cells; osteoclastic resorption of inner bone surface.
- **Aspirate:** deep yellow fluid with plasma proteins that clots on standing; small cysts: bloody fluid or blood; some empty or with nitrogen, oxygen and carbon dioxide.
- **Treatment:** surgical exploration (diagnostic and curative); gentle curettage causes hemorrhage and obliteration with new bone."""),
            ("Stafne's Idiopathic Bone Cavity", """(`OMS Reference` [p673-p674])

Mandibular salivary gland depression; **latent or static bone cavity**; not a cyst but mimics one.

**Theories:** failure of bone deposition where cartilage was, or of subperiosteal apposition at the lower border; developmental defect occupied by submandibular gland lobe; pressure atrophy of the lingual surface by the gland; constricted remains of a solitary bone cyst; localized necrosis from repeated minor pressure.

- Uncommon; largest series **Stafne (1942)**; mostly **males over 40**, few children.
- **Below the inferior alveolar canal**, in line with the third molar, toward the lower border; usually unilateral.
- Symptomless, nonprogressive, found on radiographs.
- Round or oval **1 to 3 cm**, below the canal, posterior to first molar, **dense radiopaque margin**; cortex may perforate at the border.
- Empty, or contains salivary, lymph node or abnormal glandular tissue.
- **No surgery**; regular radiographic follow up (area of weakness, possible pathologic fracture)."""),
        ],
        [("Solitary Bone Cyst versus Stafne's Cavity", ["Feature", "Solitary bone cyst", "Stafne's cavity"],
          [["Age", "10-20 years", "Over 40 years"], ["Relation to canal", "Above", "Below"], ["Margin", "Scalloped between roots", "Dense corticated oval"],
           ["Treatment", "Exploration and curettage", "Observation"], ["Source", "OMS Reference [p672-p674]", ""]])],
        "a mandible showing the scalloped cyst above the canal and the oval Stafne cavity below it near the angle.",
        [
            ("Other names of solitary bone cyst?", "Traumatic, hemorrhagic extravasation, unicameral bone cyst. [p672-p673]"),
            ("Age and sex?", "10 to 20 years, males. [p673]"),
            ("Relation to the mandibular canal?", "Above it. [p673]"),
            ("Characteristic outline?", "Scalloped dome between roots. [p673]"),
            ("Teeth vitality and lamina dura?", "Vital, intact. [p673]"),
            ("What is found at surgery?", "Often an empty cavity without lining. [p673]"),
            ("Aspirate?", "Deep yellow fluid that clots on standing, or blood, or empty. [p673]"),
            ("Treatment?", "Exploration with gentle curettage. [p673]"),
            ("Other names of Stafne cavity?", "Latent or static bone cavity, salivary gland depression. [p673]"),
            ("Position of Stafne cavity?", "Below the inferior alveolar canal in line with the third molar. [p674]"),
            ("Usual patient?", "Male over 40. [p674]"),
            ("Management?", "Follow up only. [p674]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "cyst_ch37_aneurysmal_bone_cyst",
        "Aneurysmal Bone Cyst: Features, Histology and Treatment Options Including Embolization",
        "8 min read",
        [
            "First described by Jaffe and Lichtenstein (1942); neither a vascular aneurysm nor a true cyst; blown out rapidly growing swelling (OMS Reference, p674).",
            "Long bones 50%, pelvis and vertebrae 20%; jaws about 1.9% of ABCs; mandible posterior; children and young adults (p675).",
            "Ballooned cortex, honeycomb or soap bubble; dark venous blood; no bruit or pulsation (p675).",
            "WHO: tumor-like expanding osteolytic lesion of blood filled spaces separated by septa with osteoid and osteoclast giant cells (p675-p676).",
            "Curettage is the choice (recurrence 26-53% if incomplete); radiotherapy contraindicated; embolization for large recurrent lesions (p676-p677).",
        ],
        "Radiotherapy is contraindicated because of postradiation sarcoma, and curettage may need external carotid ligation for hemorrhage.",
        (
            ["Describe the aneurysmal bone cyst of the jaws and its management."],
            ["Aneurysmal bone cyst.", "Embolization in vascular jaw lesions."],
            ["Why is the name misleading?", "Aspirate?", "Why is radiotherapy contraindicated?"],
        ),
        [
            ("Definition, Names and Etiology", """(`OMS Reference` [p674-p675]; Figs 37.15 to 37.17)

First described by **Jaffe and Lichtenstein (1942).** An uncommon hemorrhagic bone lesion with a misleading name: no vascular aneurysm and not a true bone cyst. "Aneurysmal" stresses the **blown out** contour; "bone cyst" that on entry it is largely a blood filled cavity. Earlier names: atypical giant cell tumor, hemorrhagic osteomyelitis, ossifying hematoma, benign bone cyst. Rapidly growing swelling ballooning out of the jaw.

**Theories:** history of trauma; possible relation with giant cell lesion; change in local haemodynamics; sudden venous occlusion."""),
            ("Incidence, Clinical and Radiological Features", """(`OMS Reference` [p675])

- Rare; long bones **50%**, pelvis and vertebrae **20%**; jaws about **1.9%** of all ABCs and about **1.5%** of nonodontogenic jaw cysts; no sex predilection; children, adolescents, young adults.
- Mandible more; posterior more than anterior.
- Firm swelling, **rapid enlargement**; teeth displaced but vital; egg shell crackling possible; **no bruit, not pulsatile.**
- Unilocular oval or spherical with marked cortical **ballooning** and subperiosteal new bone; septa may give **honeycomb or soap bubble**; displaced teeth, root resorption; outer cortex may be destroyed.
- **Aspirate:** dark venous blood."""),
            ("Histopathology", """(`OMS Reference` [p675-p676])

Benign, nonneoplastic, expansile, vascular, locally destructive. **WHO** classes it as a tumor-like lesion: "an expanding osteolytic lesion consisting of blood filled spaces of variable sizes separated by connective tissue septa containing trabeculae of osteoid tissue and osteoclast giant cells." Solid areas may resemble fibrous dysplasia or ossifying fibroma, or show many giant cells, fibroblasts, hemorrhage and hemosiderin."""),
            ("Treatment", """(`OMS Reference` [p676-p677])

- Observation with long follow up may allow spontaneous regression.
- Bleeding persists until all vascular tissue is removed. **Curettage** is the choice; incomplete removal of large lesions recurs in **26 to 53%.**
- Local excision with bone grafting for very large lesions.
- **Radiotherapy contraindicated** (postradiation sarcoma).

| Other method | Points |
|---|---|
| Curettage with cryotherapy | Massive hemorrhage may need external carotid ligation; cryosurgery reduces recurrence |
| Intralesional calcitonin with methylprednisolone | Long repeated injections, unpredictable; steroid antistatic and fibroblastic effect plus osteoclast inhibition and trabecular stimulation |
| Intralesional fibrosing agent (Ethibloc) | May involute completely, or adjunct to limit blood loss |
| Embolization then en bloc resection (**Malik and Vinay Kumar 2007**) | Transfemoral angiography for feeders; percutaneous n-butyl cyanoacrylate glue (20 cc) under fluoroscopy; resection and free fibula reconstruction; for large recurrent lesions |

Embolization occludes the lesion without disturbing surrounding supply, may involute the soft tissue part and causes sclerosis and ossification, apparent at **2 to 3 months.**"""),
        ],
        [("ABC versus Solitary Bone Cyst", ["Feature", "Aneurysmal", "Solitary"],
          [["Growth", "Rapid, ballooning", "Silent"], ["Aspirate", "Dark venous blood", "Yellow fluid or empty"], ["Treatment", "Curettage, embolization, resection", "Exploration and curettage"], ["Source", "OMS Reference [p672-p677]", ""]])],
        "a ballooned posterior mandible with blood filled spaces and septa (soap bubble).",
        [
            ("Who described ABC?", "Jaffe and Lichtenstein, 1942. [p674]"),
            ("Why is the name misleading?", "Neither an aneurysm nor a true cyst. [p674]"),
            ("Commonest skeletal site?", "Long bones, 50%. [p675]"),
            ("Jaw share of all ABCs?", "About 1.9%. [p675]"),
            ("Is it pulsatile?", "No, and no bruit. [p675]"),
            ("Radiographic description?", "Ballooned cortex, honeycomb or soap bubble. [p675]"),
            ("Aspirate?", "Dark venous blood. [p675]"),
            ("WHO definition?", "Expanding osteolytic lesion of blood filled spaces separated by septa with osteoid and giant cells. [p675-p676]"),
            ("Treatment of choice?", "Curettage. [p676]"),
            ("Recurrence if incomplete?", "26 to 53%. [p676]"),
            ("Why not radiotherapy?", "Risk of postradiation sarcoma. [p676]"),
            ("Embolic material used?", "n-butyl cyanoacrylate glue. [p677]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "cyst_ch37_antral_cysts_mucocele_and_ranula",
        "Cysts of the Maxillary Antrum, Mucocele and Ranula",
        "9 min read",
        [
            "Surgical ciliated cyst: iatrogenic, from sinus lining trapped at surgery; pseudostratified ciliated columnar; enucleate (OMS Reference, p676).",
            "Benign mucosal cyst of the antrum: dome radiopacity on the sinus floor; Caldwell-Luc only if symptomatic (p676-p677).",
            "Mucocele: extravasation (no lining) or retention (epithelium lined); lower lip commonest; excise with the minor gland (p678-p679).",
            "Ranula: mucocele of the floor of mouth, sublingual gland trauma; plunging type passes through mylohyoid (p679).",
            "Ranula: marsupialization recurs; remove the sublingual gland intraorally (p679).",
        ],
        "For both mucocele and ranula the cure is removing the source gland; unroofing or enucleating the sac alone invites recurrence.",
        (
            ["Describe mucocele and ranula with their etiology, clinical features and management."],
            ["Ranula.", "Mucocele.", "Surgical ciliated cyst of maxilla.", "Benign mucosal cyst of maxillary antrum."],
            ["Why is it called ranula?", "What is a plunging ranula?", "Treatment of ranula?"],
        ),
        [
            ("Surgical Ciliated Cyst of the Maxilla", """(`OMS Reference` [p676])

Highly uncommon **iatrogenic** cyst: there is always previous surgery opening the maxillary sinus. Sinus epithelium trapped in the incision during closure after maxillary osteotomy, Caldwell-Luc or fractures involving the antrum. Close to but not communicating with the sinus (proved with radiopaque dye). Dull localized pain; not tooth related. Well defined radiolucent expansion with radiopaque margin. **Pseudostratified ciliated columnar** lining. **Enucleation.**"""),
            ("Benign Mucosal Cyst (Pseudocyst) of the Antrum", """(`OMS Reference` [p676-p677])

Also mucocele or retention cyst of the antrum; mostly from infection and inflammation of mucous gland ducts. Common on routine films, 3rd decade; **floor of the sinus**, unilateral, sometimes bilateral or multiple. Mostly accidental finding; dull pain, fullness or numbness; large or lateral wall ones: nasal obstruction, yellowish discharge, postnasal drip, swelling; not tooth related. **Smooth spherical or ovoid radiopacity** in the antrum; confirm with OPG. May or may not be lined; secretory type pseudostratified ciliated columnar with mucin and chronic inflammatory cells.

**Treatment:** symptomatic: **Caldwell-Luc** removal and intranasal antrostomy drainage; asymptomatic: radiographic follow up (static or regress with antibiotics, decongestants and antral lavage)."""),
            ("Mucocele", """(`OMS Reference` [p678-p679])

Two entities: **retention cyst** (epithelium lined) and **mucus extravasation cyst** (pooled mucus, no lining, compressed connective tissue or granulation).

**Etiology:** salivary duct obstruction; duct pinched or severed by trauma; trauma to acini; congenital atresia of submandibular duct orifices; cystic papillary cystadenoma.

- Minor salivary glands; no age or sex predilection; retention more in older, extravasation in younger.
- **Lower lip** commonest; anywhere except anterior half of hard palate (no glands): cheeks, ventral tongue, floor of mouth, retromolar.
- Painless superficial well circumscribed swelling, often about 1 to 2 mm (as printed), fluctuant, translucent or bluish; cycle of **rupture, collapse and refilling** for months.
- Extravasation: pools of eosinophilic mucin with vacuolated macrophages, granulation, lymphocytes, polymorphs, eosinophils. Retention: partly or fully lined by squamous, cuboidal or pseudostratified columnar epithelium.
- **Treatment:** enucleation often recurs; **excise with the associated minor gland** and surrounding tissue, undermine and suture."""),
            ("Ranula", """(`OMS Reference` [p679])

A mucocele of the floor of the mouth beneath the tongue, named for resemblance to a **frog's belly.** Types: **superficial** and **plunging.**

**Etiology:** mostly extravasation after trauma to excretory ducts of the **sublingual gland**; plunging type passes through **mylohyoid** into the submandibular region; dilated submandibular ducts from orifice atresia is another theory.

**Clinical:** dome-shaped bluish lateral swelling of floor of mouth; tongue raised or displaced; may cross midline; mucus on puncture or trauma. Plunging: fluctuant extraoral submandibular swelling.

**Treatment:** **marsupialization recurs**; remove the **sublingual gland intraorally** for both types."""),
        ],
        [("Extravasation versus Retention Mucocele", ["Feature", "Extravasation", "Retention"],
          [["Lining", "None", "Epithelium"], ["Age", "Younger", "Older"], ["Source", "OMS Reference [p678-p679]", ""]])],
        "a coronal floor of mouth showing superficial ranula above mylohyoid and plunging ranula passing below it.",
        [
            ("Why is the surgical ciliated cyst iatrogenic?", "Sinus lining is trapped during closure after surgery. [p676]"),
            ("Its lining?", "Pseudostratified ciliated columnar. [p676]"),
            ("Radiograph of antral mucosal cyst?", "Smooth dome-shaped radiopacity, usually on the floor. [p677]"),
            ("Management if asymptomatic?", "Observation with periodic radiographs. [p677]"),
            ("Surgery if symptomatic?", "Caldwell-Luc with intranasal antrostomy. [p677]"),
            ("Two types of mucocele?", "Retention (lined) and extravasation (unlined). [p678]"),
            ("Commonest site?", "Lower lip. [p679]"),
            ("Which area lacks glands?", "Anterior half of hard palate. [p679]"),
            ("Treatment of mucocele?", "Excision with the associated gland. [p679]"),
            ("Why the name ranula?", "Resembles a frog's belly. [p679]"),
            ("What is plunging ranula?", "Mucus passing through mylohyoid into the submandibular region. [p679]"),
            ("Gland removed for ranula?", "Sublingual. [p679]"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 12
    _topic(
        "cyst_ch37_dermoid_branchial_thyroglossal_hygroma_parasitic",
        "Developmental Soft Tissue Cysts: Dermoid, Epidermoid, Branchial, Thyroglossal, Cystic Hygroma, Parasitic and Heterotopic",
        "11 min read",
        [
            "Dermoid contains skin appendages; epidermoid does not; median, above or below geniohyoid and mylohyoid; dough-like feel; 5% malignant change in an element (OMS Reference, p679-p680).",
            "Above geniohyoid: raised tongue; below: submental double chin (p679-p680).",
            "Branchial cleft cyst: at mandibular angle anterior to sternocleidomastoid, 20-40 years; lymphoid tissue in wall (p680).",
            "Thyroglossal duct cyst: midline, moves on swallowing and tongue protrusion; excise with tract and central 1-2 cm of hyoid (p681).",
            "Cystic hygroma: lymphangioma in infancy, compressible, transilluminant; early excision (p681).",
        ],
        "Movement on tongue protrusion is pathognomonic of a thyroglossal cyst; brilliant transillumination in an infant points to cystic hygroma.",
        (
            ["Describe the developmental cysts of the floor of the mouth and neck."],
            ["Dermoid and epidermoid cysts.", "Thyroglossal duct cyst.", "Cystic hygroma.", "Branchial cleft cyst.", "Parasitic cysts of orofacial tissues."],
            ["Difference between dermoid and epidermoid?", "Pathognomonic sign of thyroglossal cyst?", "Why remove part of the hyoid?"],
        ),
        [
            ("Dermoid and Epidermoid Cysts", """(`OMS Reference` [p679-p680]; Figs 37.18)

**Dermoid:** a form of cystic teratoma, epithelium lined with skin appendages (hair, sebaceous glands, teeth). **Epidermoid:** epithelium lined without appendages.

- Uncommon; young adolescents; no sex predilection.
- Nonodontogenic developmental, from midline epithelial rests after fusion of mandibular and hyoid arches; ectoderm, mesoderm and endoderm; **5%** have malignant change in one element.
- **Median** dermoids in floor of mouth above or below geniohyoid, superior or inferior to mylohyoid; lateral ones rare.
- **Above geniohyoid:** elevate tongue (mastication and speech difficulty). **Below:** submental swelling, "double chin". Small in infancy, enlarge to several cm; **dough-like** feel.
- Lined by keratinizing stratified squamous epithelium with keratin; dermoid has appendages in the wall.
- **Excision:** intraoral for floor of mouth; large ones below mylohyoid: horizontal midline submandibular incision."""),
            ("Branchial Cleft (Lymphoepithelial) Cyst", """(`OMS Reference` [p680])

Branchial arch remnants; cervical commoner than intraoral (**Bhaskar 1966**).

- All ages, mostly **20 to 40**; uncommon in children; no sex predilection.
- **Angle of mandible anterior to sternocleidomastoid** or parotid region; also floor of mouth, ventral tongue, soft palate, anterior pillar, buccal vestibule.
- Neck lesions up to 10 cm, soft fluctuant, may form fistula; intraoral **1 to 10 mm**, submucosal, mobile (confused with mucocele, lipoma, fibroma).
- **Theories:** remnants of branchial clefts and pouches; residual cervical sinus epithelium; salivary inclusions in parotid nodes; cystic change in cervical node epithelial inclusions (benign lymphoepithelial cyst).
- Cervical: ciliated or nonciliated pseudostratified columnar with goblet cells over lymphoid germinal centres; mucus and parakeratotic cells. Intraoral: stratified squamous, watery fluid, lymphoid envelope.
- Aspiration or drainage recurs: **complete excision.**"""),
            ("Thyroglossal Duct Cyst", """(`OMS Reference` [p680-p681])

- Rare; highest in infancy and 2nd decade.
- **Midline** anywhere from **foramen cecum** to thyroid isthmus: floor of mouth, around hyoid, thyroid cartilage.
- Thyroid rudiment forms about the 4th week between 1st and 2nd arch derivatives; the duct extends to the thyroid and disappears by about the 10th week; residues form cysts.
- Soft, tender, movable midline swelling; **pathognomonic movement on swallowing and tongue protrusion**; dysphagia, dysphonia (printed "dysphoria") or dyspnea; **1 to 5 cm**; **25%** develop a sinus from infection; disfigurement and recurrent infection.
- Above hyoid: stratified squamous; below: ciliated respiratory or columnar; may vary; lymphoid, thyroid or mucous tissue in wall.
- **Complete radical excision with tract**; the **central 1 to 2 cm of hyoid** may need removal."""),
            ("Cystic Hygroma", """(`OMS Reference` [p681])

A **lymphangioma**: communicating cavernous lymphatic spaces form large thin walled cysts.

- First months of life, at birth or before 2 years.
- Floor of mouth, under jaw, neck, axilla.
- Painless, **compressible**, may enlarge, stay or regress; bluish skin, **transillumination positive**; sudden enlargement with upper respiratory infection may obstruct airway (tracheostomy or surgery).
- Dilated spaces lined by **endothelium.**
- **Early excision** even in newborns (infiltrates muscle and nerves); no satisfactory nonsurgical treatment (sclerosants failed); remove the wall as completely as possible."""),
            ("Parasitic and Heterotopic Cysts", """(`OMS Reference` [p681-p682])

**Parasitic:** **hydatid** cyst of echinococcosis, larvae of *E. granulosus* (dog tapeworm); **cysticercosis** from *Taenia solium* (pork tapeworm). Larvae penetrate intestinal mucosa and spread by blood and lymph to orofacial tissues.

**Oral cysts with gastric or intestinal epithelium:** extremely rare; mostly infants and children; sublingual region, apex and dorsum of tongue. **Gorlin and Jirasek** hypothesis: in the 3 to 4 mm embryo the primitive stomach lies in the mid neck near the tongue anlage, so ectoderm and endoderm mix. Lined partly by stratified squamous and partly gastric mucosa, with glands, goblet cells, sometimes muscularis mucosa. **Surgical excision.**"""),
        ],
        [("Midline Neck and Floor Swellings", ["Feature", "Dermoid", "Thyroglossal", "Cystic hygroma"],
          [["Age", "Adolescent", "Infancy, 2nd decade", "Infancy"], ["Sign", "Dough-like", "Moves with tongue protrusion", "Transilluminant"],
           ["Treatment", "Excision", "Excision with tract and hyoid centre", "Early excision"], ["Source", "OMS Reference [p679-p681]", "", ""]])],
        "a sagittal section of floor of mouth and neck with dermoid above and below geniohyoid and the thyroglossal duct course from foramen cecum.",
        [
            ("Dermoid versus epidermoid?", "Dermoid has skin appendages. [p679]"),
            ("Muscle deciding presentation?", "Geniohyoid (and mylohyoid). [p679]"),
            ("Feel of dermoid?", "Dough-like. [p680]"),
            ("Malignant change risk?", "5% in one tissue element. [p679]"),
            ("Site of branchial cyst?", "Angle of mandible anterior to sternocleidomastoid. [p680]"),
            ("Wall of branchial cyst?", "Lymphoid tissue. [p680]"),
            ("Origin of thyroglossal duct?", "Foramen cecum. [p681]"),
            ("Pathognomonic sign?", "Movement on swallowing and tongue protrusion. [p681]"),
            ("Hyoid removal?", "Central 1 to 2 cm. [p681]"),
            ("What is cystic hygroma?", "A lymphangioma with large thin walled cystic spaces. [p681]"),
            ("Lining of hygroma?", "Endothelium. [p681]"),
            ("Parasite of hydatid cyst?", "Echinococcus granulosus. [p681]"),
            ("Parasite of cysticercosis?", "Taenia solium. [p681]"),
        ],
    ),
]
