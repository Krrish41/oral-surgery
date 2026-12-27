# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery: Section 17, Management of Medical Emergencies
Chapter 50: Hemorrhage and Shock (OMS Reference, PDF pages 1049-1064), part B

7. Hemophilia A and B
8. Von Willebrand disease and acquired coagulation disorders
9. Oral anticoagulants, antiplatelet drugs and INR
10. Shock: definition, classification, hypovolemic shock and management
11. Cardiogenic, septic and neurogenic shock
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.emerg_common import _topic

CHAPTERS = [
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "emerg_ch50_hemophilia",
        "Hemophilia A and B: Severity, Factor Replacement and Dental Management",
        "13 min read",
        [
            "Hemophilia A is factor VIII deficiency (70-80% of hereditary coagulopathies); hemophilia B (Christmas disease) is factor IX deficiency (6%) (OMS Reference, p1057).",
            "Severity: under 1% severe, 1-5% moderate, above 5% mild (p1057-p1058).",
            "Factor VIII units = (desired % minus initial %) x weight in kg / 2; half-life 8-12 hours (p1058).",
            "For extensive surgery raise factor VIII to 50-75% (p1058).",
            "Aspirin and NSAIDs are contraindicated; inferior alveolar and posterior superior alveolar blocks only after replacement (p1058).",
        ],
        "Never give a block to a hemophiliac before factor replacement: a dissecting hematoma in the pterygomandibular space can close the airway.",
        (
            ["Describe the oral surgical management of a patient with hemophilia."],
            ["Hemophilia A.", "Christmas disease.", "Tranexamic acid.", "Factor VIII inhibitors."],
            ["What is the half-life of factor VIII?", "Which analgesics are contraindicated?", "Which nerve blocks need factor cover?"],
        ),
        [
            ("Definition and Types", """(`OMS Reference` [p1057])

> **Hemophilias:** "Hemophilias are inherited disorders caused by a decreased activity or absence of coagulation factor VIII or IX."

- **90%** of inherited hemostatic disorders are hemophilia A, hemophilia B and von Willebrand disease.
- **Hemophilia A:** factor VIII deficiency; most common; **70-80%** of persons with hereditary coagulopathies.
- **Hemophilia B (Christmas disease):** factor IX deficiency; **6%**."""),
            ("Severity of Hemophilia A", """(`OMS Reference` [p1057-p1058])

- Normal plasma has **1.0 unit** of a factor per mL, defined as 100%; a deficiency is expressed as a percentage (0.25 unit/mL = 25%).
- Severity correlates closely with the plasma factor VIII level.

| Factor VIII activity | Grade | Bleeding |
|---|---|---|
| Less than 1% | Severe | Frequent, into soft tissues, muscles and weight-bearing joints, even without discernible trauma |
| 1-5% | Moderate | Less severe episodes |
| Above 5% | Mild | Infrequent, usually after trauma or surgery |

Most patients with hemophilia A have factor VIII below 5%."""),
            ("Factor VIII Replacement", """(`OMS Reference` [p1058])

- Recommended replacement level **30-75%**; for extensive surgery **50-75%**.
- Half-life **8-12 hours**; an uncomplicated procedure may not need further therapy.
- Each unit per kilogram raises factor VIII by about **2%**.

**Dose of factor VIII in units = (desired % activity - initial % activity) x weight in kg / 2**

- Surgical extraction or major oral surgery may need further infusion at **12-24 hour** intervals, with levels maintained until healing is complete.

**Sources of factor VIII (Table 50.2)**

| Source | Factor VIII concentration |
|---|---|
| Fresh frozen plasma (blood bank) | 1 unit/mL |
| Cryoprecipitate (blood bank) | 5-10 units/mL, or 80-100 units per bag of 10-15 mL |
| Plasma derived lyophilized factor VIII concentrate (commercial) | 250-500 units/vial |
| Genetically engineered factor VIII (commercial) | 250-500 units/vial |"""),
            ("Local Measures and Dental Care", """(`OMS Reference` [p1058])

- Topical thrombin, Surgicel or Gelfoam.
- Clot stabilization with antifibrinolytics: **epsilon-aminocaproic acid (EACA)** and **tranexamic acid 5% mouthwash** four to six times daily.
- **Aspirin and NSAIDs are contraindicated**: they alter platelet function.
- Routine comprehensive dental care can be given as an outpatient if the dentist knows the type and severity of the deficiency and plans accordingly.
- **Surgical procedures: admit the patient** and maintain at least **50%** of normal levels with daily monitoring.
- **Supragingival scaling:** single infusion of cryoprecipitate or factor VIII concentrate, plus **4-6 g EACA four to six times daily for 72-96 hours** afterwards.
- **Inferior alveolar and posterior superior alveolar blocks only after factor VIII replacement**, because of the risk of a dissecting hematoma."""),
            ("Antifibrinolytics", """(`OMS Reference` [p1058])

**EACA:** potent antifibrinolytic that inhibits plasminogen activators in oral secretions and stabilizes the clot.

**Tranexamic acid**

- More potent and longer acting.
- Oral and parenteral forms.
- IV **10 mg/kg**, repeated **4-6 hourly**.
- **5% mouthwash** (500 mg tablet dissolved in 10 mL of water), and the solution can be swallowed."""),
            ("Inhibitors", """(`OMS Reference` [p1058])

- Antibodies to factor VIII develop in **5-20%** of deficient patients; usually **IgG**; they rapidly neutralize factor VIII.

**Options**

1. **Porcine factor VIII**, which may not cross-react.
2. **Prothrombin complex concentrates**, with traces of activated factors that bypass the inhibitor; given over **30-60 minutes**; short action.
3. Local hemostatic measures. **Systemic EACA or tranexamic acid is contraindicated** here.
4. **Plasmapheresis** to reduce antibody titre.
5. **Desmopressin**, a synthetic vasopressin analog that raises VWF and factor VIII activity: **0.3 microgram/kg** in 100 mL normal saline IV over 30 minutes."""),
            ("Hemophilia B", """(`OMS Reference` [p1058-p1059])

- Clinically indistinguishable from factor VIII deficiency, so accurate laboratory diagnosis is critical.
- Treated with **FFP or factor IX concentrates**.
- Factor IX passes into the extravascular space and is released slowly: biologic half-life **32 hours**.
- Raise factor IX to **30-50%** of normal with FFP or prothrombin complex concentrates.
- Plasma infusion can begin **24-36 hours before** the procedure, so several units can be given without circulatory overload.
- Cryoprecipitate has no advantage over plasma (factor IX is not concentrated in it).
- Lyophilized factor IX concentrates contain significant factors II and X and variable VII: risk of inappropriate thrombosis and of transmitting hepatitis.
- Local measures are indicated. Systemic EACA or tranexamic acid may be used with plasma replacement, but **not with prothrombin complex concentrates**."""),
        ],
        [("Hemophilia A versus B", ["Feature", "Hemophilia A", "Hemophilia B"],
          [["Factor", "VIII", "IX"], ["Share", "70-80%", "6%"], ["Half-life", "8-12 hours", "32 hours"], ["Replacement", "FVIII concentrate, cryoprecipitate", "FFP, factor IX concentrate"], ["Target", "30-75%", "30-50%"]])],
        "a management flowchart: diagnose type and level, replace factor, admit for surgery, local hemostasis, tranexamic acid, avoid NSAIDs.",
        [
            ("Deficient factor in hemophilia A?", "Factor VIII"),
            ("Other name for hemophilia B?", "Christmas disease"),
            ("Level in severe hemophilia?", "Less than 1%"),
            ("Level in moderate hemophilia?", "1 to 5%"),
            ("Half-life of factor VIII?", "8-12 hours"),
            ("Half-life of factor IX?", "32 hours"),
            ("Factor VIII dose formula?", "(desired minus initial %) x weight in kg / 2"),
            ("Level for extensive surgery?", "50-75%"),
            ("Tranexamic acid mouthwash strength?", "5%"),
            ("IV dose of tranexamic acid?", "10 mg/kg 4-6 hourly"),
            ("Drugs contraindicated?", "Aspirin and NSAIDs"),
            ("Blocks needing factor cover?", "Inferior alveolar and posterior superior alveolar"),
            ("How often do inhibitors develop?", "5-20%"),
            ("Desmopressin dose?", "0.3 microgram/kg in 100 mL saline over 30 minutes"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 8
    _topic(
        "emerg_ch50_vwd_acquired",
        "Von Willebrand Disease and Acquired Coagulation Disorders (Vitamin K, Liver)",
        "10 min read",
        [
            "VWD is an autosomal dominant disorder from a quantitative or qualitative abnormality of von Willebrand factor (OMS Reference, p1059).",
            "Type I about 70% (mild quantitative); type II qualitative (IIA, IIB, IIM, IIN); type III severe quantitative (p1059).",
            "Desmopressin 0.3 microgram/kg gives a mean 3-fold rise; types IIB and III do not respond (p1059).",
            "Vitamin K is needed to carboxylate factors II, VII, IX and X; give 10 mg for 1-3 days (p1059).",
            "In liver disease most patients do not respond to vitamin K; FFP is indicated (p1060).",
        ],
        "Gum bleeding, epistaxis and menorrhagia in one history point to von Willebrand disease; joint bleeds point to hemophilia, although severe VWD can mimic it.",
        (
            ["Classify von Willebrand disease and describe its management in an oral surgery patient."],
            ["Von Willebrand disease.", "Vitamin K deficiency.", "Coagulopathy of liver disease."],
            ["What are the three roles of VWF?", "Which types do not respond to desmopressin?", "How is vitamin K deficiency corrected?"],
        ),
        [
            ("Von Willebrand Disease: Definition and Factor", """(`OMS Reference` [p1059])

> **Von Willebrand disease:** "Von Willebrand disease is an autosomal dominant inherited disorder of coagulation, that results from a quantitative or qualitative abnormality of the plasma protein, i.e. VWF."

VWF is a glycosylated protein synthesized in **endothelial cells** and **megakaryocytes**.

**Three main roles of VWF**

1. Enables binding of platelets to subendothelial collagen at sites of vascular injury.
2. Mediates subsequent platelet aggregation to form the plug.
3. Carries factor VIII, protecting it from proteolytic degradation."""),
            ("Clinical Features, Diagnosis and Types", """(`OMS Reference` [p1059])

- Easy bruising, epistaxis, gingival bleeding, menorrhagia, excessive bleeding after surgery or extraction.
- Severe disease may bleed like hemophilia, spontaneously into joints and muscles.
- VWF activity is measured by a specific **ELISA**.

| Type | Defect |
|---|---|
| **I** | About 70% of VWD; typically mild decrease in quantity of VWF |
| **II** | Qualitative abnormality; four subtypes IIA, IIB, IIM, IIN |
| **III** | Severe quantitative deficiency |"""),
            ("Management of Von Willebrand Disease", """(`OMS Reference` [p1059])

**Desmopressin for mild disease**

- **0.3 microgram/kg** in 100 mL normal saline over 30 minutes.
- Rapid response; maximum within **one hour**.
- **2 to 10 fold** rise in VWF and factor VIII, mean **3 fold**.
- Baseline above **10 IU/dL** should respond.
- Levels usually return to baseline in **12-24 hours**; daily doses can be repeated.

**Cover for procedures**

- Minor surgery and extraction: a **single infusion** of desmopressin.
- Major soft and hard tissue surgery: check VWF and factor VIII after infusion, before surgery; then daily desmopressin for **at least 5 days** with daily monitoring.

**Non-responders (types IIB and III)**

- Blood product replacement: virally inactivated factor VIII concentrates (good VWF content).
- If not available: FFP and cryoprecipitate.

**Adjuncts**

- Local hemostatic measures and tranexamic acid.
- An appropriate antibiotic, to reduce infection that may cause secondary hemorrhage.
- **No aspirin or other NSAIDs**."""),
            ("Vitamin K Deficiency", """(`OMS Reference` [p1059-p1060])

- Vitamin K is a necessary cofactor for carboxylation of factors **II, VII, IX, X**.

**Causes:** biliary obstruction, malabsorption syndrome, prolonged antibiotic therapy, nutritional deficiency, warfarin ingestion. Hospitalized patients who cannot eat and receive antibiotics that suppress intestinal flora may become deficient in **1-2 weeks**.

- **PT is usually prolonged.**

**Treatment**

- Vitamin K injection **10 mg for 1-3 days**.
- IV vitamin K has rarely caused **anaphylaxis**: give under close monitoring.
- Severe hemorrhage: transfuse **FFP**."""),
            ("Coagulopathy of Liver Disease", """(`OMS Reference` [p1060])

- Severe liver disease reduces synthesis of **fibrinogen, prothrombin and factors V, VII, IX, X, XI**.
- Thrombocytopenia from hypersplenism may add to the defect.
- Empirical vitamin K may be tried, although most patients do not respond.
- Replace with **FFP**; consider platelet transfusion if thrombocytopenic."""),
        ],
        [("Von Willebrand disease versus hemophilia A", ["Feature", "VWD", "Hemophilia A"],
          [["Inheritance or defect", "Autosomal dominant; VWF", "Inherited; factor VIII"], ["Typical bleeds", "Bruising, epistaxis, gingival, menorrhagia", "Joints, muscles, soft tissue"], ["First drug", "Desmopressin", "Factor VIII replacement"]])],
        "the three types of VWD with their treatment: desmopressin for responders, concentrate or FFP for type IIB and III.",
        [
            ("Inheritance of VWD?", "Autosomal dominant"),
            ("Where is VWF made?", "Endothelial cells and megakaryocytes"),
            ("Carrier role of VWF?", "Carries and protects factor VIII"),
            ("Commonest type?", "Type I, about 70%"),
            ("Which type is qualitative?", "Type II"),
            ("Name the type II subtypes.", "IIA, IIB, IIM, IIN"),
            ("How is VWF activity measured?", "ELISA"),
            ("Peak of desmopressin response?", "Within one hour"),
            ("Types not responding to desmopressin?", "IIB and III"),
            ("Vitamin K dependent factors?", "II, VII, IX, X"),
            ("Dose of vitamin K?", "10 mg for 1-3 days"),
            ("Risk of IV vitamin K?", "Anaphylaxis"),
            ("Replacement in liver disease?", "Fresh frozen plasma"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 9
    _topic(
        "emerg_ch50_anticoagulants",
        "Management of the Patient on Oral Anticoagulants and Antiplatelet Drugs; INR",
        "11 min read",
        [
            "No need to stop aspirin or clopidogrel for single or multiple extractions (OMS Reference, p1060).",
            "For major surgery under general anesthesia antiplatelets may be stopped 5-7 days before, after consulting the physician (p1060).",
            "INR = (patient PT / control PT) to the power ISI; normal 1.0 (p1060).",
            "Therapeutic INR 2.0-3.0 for most indications; 3.0-4.5 for mechanical heart valves (p1060).",
            "With INR below 3.5 simple extractions can be done without altering anticoagulation, with local measures and 5% tranexamic acid mouthwash (p1061).",
        ],
        "A bleeding socket can be packed; a stroke cannot. Do not stop antiplatelets for an extraction.",
        (
            ["How will you manage a patient on oral anticoagulant therapy who needs extraction?"],
            ["International normalized ratio.", "Antiplatelet drugs and dental extraction.", "Prothrombin ratio."],
            ["What is the normal INR?", "Up to what INR can simple extraction be done?", "Name the newer oral anticoagulants."],
        ),
        [
            ("The Drugs and Their Indications", """(`OMS Reference` [p1060])

**Antiplatelets:** aspirin, clopidogrel, ticlopidine, dipyridamole; newer prasugrel and ticagrelor. Used for heart attack and stroke; some patients take two.

**Anticoagulants:** warfarin (coumarins) and derivatives are commonest. Newer oral anticoagulants **dabigatran, rivaroxaban, apixaban, edoxaban** do not need regular INR monitoring.

**Indications for anticoagulation:** thromboembolism prevention with prosthetic heart valves and arrhythmias, stroke prevention, deep venous thrombosis prevention."""),
            ("Antiplatelet Drugs and Surgery", """(`OMS Reference` [p1060])

- They may prolong bleeding time.
- Systematic reviews and meta-analyses (especially aspirin and clopidogrel) consistently show **no need to stop them for single or multiple dental extractions**.
- The risk of stopping far outweighs the bleeding risk: a thromboembolic event such as myocardial infarction or stroke is potentially life-threatening, while oral bleeding is easily controlled locally.
- **Major surgery under general anesthesia:** antiplatelets may need to stop **5-7 days** before.
- On dual therapy, one drug can be discontinued when bleeding risk is significant.
- **Consult the physician before altering or stopping** any antiplatelet or anticoagulant; restart as the wound starts to heal and bleeding risk falls."""),
            ("PT, Prothrombin Ratio and INR", """(`OMS Reference` [p1060])

- **Prothrombin ratio (PTR)** = patient's PT / control PT; therapeutic range **2 to 2.5**.
- PT is not precise and varies between laboratories, because thromboplastins come from different sources and instruments differ; the WHO therefore recommends **INR**.

> **INR:** "INR is the PTR that would have been obtained if a standard thromboplastin reagent had been used."

**INR = (patient's PT / control PT)^ISI**

- ISI (the source expands it as internal sensitivity index) relates each thromboplastin to the human brain standard, whose ISI is **1.0**.
- Normal adult INR **1.0**.

| Indication | Recommended INR |
|---|---|
| Deep vein thrombosis, valvular heart disease, pulmonary embolism, myocardial infarction | 2.0-3.0 |
| Artificial mechanical heart valve | 3.0-4.5 |

Overall intensity ranges from 2.0 to 4.5."""),
            ("Extraction in the Warfarinized Patient", """(`OMS Reference` [p1060-p1061])

- Extraction is a good test of hemostasis: hard and soft tissues are torn, usually without primary closure.
- Balance the thrombosis risk of reducing therapy against bleeding from the sockets.
- Bleeding into **sublingual or retropharyngeal** tissues can compromise the upper airway.
- There is **no consensus**: assess each patient individually with the cardiologist or physician.
- If stopping carries significant thromboembolic risk, **switch to heparin** after stopping the oral agent, then operate.
- **INR below 3.5:** simple extractions can be done safely without altering therapy.
- Achieve hemostasis with local measures and **5% tranexamic acid mouthwash**."""),
        ],
        [("Antiplatelets versus anticoagulants before extraction", ["Feature", "Antiplatelets", "Oral anticoagulants"],
          [["Examples", "Aspirin, clopidogrel", "Warfarin, dabigatran, rivaroxaban"], ["Simple extraction", "Do not stop", "Do not alter if INR below 3.5"], ["High bleeding risk", "Stop 5-7 days before, with physician", "Bridge with heparin, with physician"]])],
        "a decision flowchart for extraction on warfarin: check INR, below 3.5 proceed with local measures, otherwise consult and bridge.",
        [
            ("Name four antiplatelets.", "Aspirin, clopidogrel, ticlopidine, dipyridamole"),
            ("Newer antiplatelets?", "Prasugrel and ticagrelor"),
            ("Newer oral anticoagulants?", "Dabigatran, rivaroxaban, apixaban, edoxaban"),
            ("Stop aspirin for extraction?", "No"),
            ("Days to stop antiplatelets before major surgery?", "5-7"),
            ("Formula for INR?", "(patient PT / control PT) raised to ISI"),
            ("Normal INR?", "1.0"),
            ("INR for deep vein thrombosis?", "2.0-3.0"),
            ("INR for mechanical heart valve?", "3.0-4.5"),
            ("Safe INR for simple extraction?", "Below 3.5"),
            ("Therapeutic prothrombin ratio?", "2 to 2.5"),
            ("Why was INR introduced?", "PT varies with thromboplastin and instrument"),
            ("Topical agent used?", "5% tranexamic acid mouthwash"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 10
    _topic(
        "emerg_ch50_shock",
        "Shock: Definition, Classification, Hypovolemic Shock and Its Management",
        "14 min read",
        [
            "Shock is a pathophysiologic condition recognized clinically as inadequate perfusion (OMS Reference, p1061).",
            "Four types: hypovolemic, cardiogenic, septic, neurogenic (p1061).",
            "Hypovolemic shock is the commonest in maxillofacial trauma; rapid loss of 30-40% of blood volume causes shock (p1061).",
            "Keep urine output above 40 mL per hour (p1062).",
            "Treat with fluids, not vasopressors; crystalloids first, then colloids; legs raised, body supine, kept warm (p1062).",
        ],
        "Do not trust an early hemoglobin or hematocrit: after acute loss they can look normal while the patient is bleeding out. Watch pulse, pulse pressure and urine.",
        (
            ["Define shock. Classify it and describe the pathophysiology, clinical features and management of hypovolemic shock."],
            ["Hemorrhagic shock.", "Monitoring of a patient in shock.", "Fluid replacement in shock."],
            ["Name the four types of shock.", "What urine output is aimed for?", "Which position is preferred?"],
        ),
        [
            ("Definition", """(`OMS Reference` [p1061])

> **Shock:** "Shock is a pathophysiologic condition, clinically recognized as a state of inadequate perfusion."

- Inadequate blood flow means inadequate delivery of nutrients and inadequate removal of cellular waste, disrupting vital organ function.
- In late stages the cardiovascular system itself deteriorates and shock becomes progressively worse.
- Early identification and removal of the cause usually reverses the chain; delay causes permanent damage, **irreversible shock** and death."""),
            ("Classification", """(`OMS Reference` [p1061])

Based on pathophysiology and hemodynamic changes:

1. **Hypovolemic shock**
2. **Cardiogenic shock**
3. **Septic shock**
4. **Neurogenic shock**

> **Hypovolemic shock:** "Hypovolemic shock results from a decrease in the circulating or effective intravascular volume."

It is the **most common type in maxillofacial trauma** and is hemorrhagic or nonhemorrhagic.

| Type | Cause |
|---|---|
| **Hemorrhagic** | Blood lost from the body after injury |
| **Nonhemorrhagic** | Massive fluid shift from intravascular to extravascular compartment: burns, crush injuries, pancreatitis, peritonitis, pleural effusion, ascites. Also water loss from severe diarrhea, vomiting, diabetes insipidus, hyperglycemia, nephritis, excessive diuretic use |"""),
            ("Effect of Volume Lost", """(`OMS Reference` [p1061])

Hemorrhage lowers mean systemic filling pressure, venous return and therefore cardiac output.

| Blood volume lost | Effect |
|---|---|
| 10-15% | No significant effect on arterial pressure or cardiac output |
| 15-25% | May cause no hemodynamic change if not rapid, but metabolic changes of shock may start |
| 30-40% rapidly | Shock; if untreated it progresses and may cause death |"""),
            ("Pathophysiology", """(`OMS Reference` [p1061])

1. Fall in arterial pressure triggers powerful **sympathetic reflexes**: arterioles, veins and venous reservoirs constrict and heart activity increases.
2. **Angiotensin and vasopressin** constrict peripheral arteries and make the kidneys conserve water and salt.
3. If reflexes and fluid replacement fail, the **myocardium and vasomotor center are depressed**.
4. Flow becomes sluggish and acids accumulate from tissue metabolism.
5. Acids and breakdown products cause **blood agglutination in capillaries**.
6. Prolonged hypoxia increases capillary permeability; fluid transudes into tissues, lowering volume further.
7. Generalized cellular deterioration, acidosis and necrosis in vital organs: a **vicious cycle**.
8. Eventually **irreversible shock**: transfusion or any therapy cannot save life."""),
            ("Clinical Features", """(`OMS Reference` [p1062])

- The oral surgeon should be able to recognize early features.
- Response ranges from tachycardia, poor capillary perfusion and narrowed pulse pressure to hypotension, tachypnea and delirium.
- **Serum hematocrit and hemoglobin are not accurate indicators of acute blood loss.**
- The degree of hypotension on arrival correlates strongly with mortality.

**Table 50.3: Manifestations by blood loss**

| Blood loss | Manifestations |
|---|---|
| **Mild**, less than 20% | Postural hypotension; feeling cold; tachycardia; cool, pale, moist skin; collapsed neck veins; concentrated urine |
| **Moderate**, more than 20-40% | Thirst; supine hypotension and tachycardia; oliguria or anuria |
| **Severe**, more than 40% | Agitation, confusion; supine hypotension and tachycardia invariably present; rapid deep respiration |"""),
            ("Monitoring", """(`OMS Reference` [p1062])

- Intensive care whenever possible; periodic vital signs.
- Continuous **ECG** and **pulse oximetry**.
- Blood pressure and heart rate should stay stable; tachypnea, worsening hypotension and tachycardia mean inadequately treated shock.
- **Urine output above 40 mL/hour**.
- Arterial blood gases, pH and electrolytes.
- **Central venous pressure**.
- Moderate and severe shock: right heart catheterization with a balloon-tipped, flow-directed **Swan-Ganz catheter** (pulmonary capillary wedge pressure, cardiac output, response to therapy)."""),
            ("Treatment", """(`OMS Reference` [p1062])

**Mainstay:** fluid replacement and restoration of tissue perfusion, promptly.

- **Position:** legs raised, body supine (increases venous return and cardiac index).
- Keep the patient warm.

**Fluids**

1. Massive hemorrhage: type-specified matched blood is preferred.
2. Uncrossed **O-negative** blood only for life-threatening loss that other fluids cannot replace.
3. Initial resuscitation with **crystalloids** (normal saline, Ringer's lactate); several liters may be needed.
4. Then **colloids** (albumin, starch solution), which restore intravascular volume more effectively.
5. **Warm all fluids**: hypothermia worsens acid-base disorders and myocardial function.

- Titrate to blood pressure, pulse pressure and heart rate, with central venous pressure and urine output.
- **Treat hypotension with fluids, not vasopressors.** Exceptions: cardiogenic shock, severe hypotension unresponsive to fluids, and cardiac arrest."""),
        ],
        [("Grades of hemorrhagic shock", ["Feature", "Mild", "Moderate", "Severe"],
          [["Loss", "Under 20%", "20-40%", "Over 40%"], ["Blood pressure", "Postural hypotension", "Supine hypotension", "Supine hypotension, always"], ["Mind", "Feels cold", "Thirst", "Agitation, confusion"], ["Urine", "Concentrated", "Oliguria or anuria", "Not stated"]])],
        "the vicious cycle of hypovolemic shock and the three grades by percentage blood loss.",
        [
            ("Define shock.", "A pathophysiologic condition recognized as inadequate perfusion"),
            ("Four types?", "Hypovolemic, cardiogenic, septic, neurogenic"),
            ("Commonest type in maxillofacial trauma?", "Hypovolemic"),
            ("Loss causing no significant effect?", "10-15%"),
            ("Rapid loss causing shock?", "30-40%"),
            ("Are hemoglobin values reliable in acute loss?", "No"),
            ("Loss in mild shock?", "Less than 20%"),
            ("Loss in severe shock?", "More than 40%"),
            ("Target urine output?", "More than 40 mL per hour"),
            ("Catheter for wedge pressure?", "Swan-Ganz"),
            ("Preferred position?", "Supine with legs raised"),
            ("Initial fluids?", "Crystalloids: normal saline or Ringer's lactate"),
            ("Emergency uncrossed blood?", "Group O negative"),
            ("First treatment of hypovolemic hypotension?", "Fluids, not vasopressors"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 11
    _topic(
        "emerg_ch50_shock_other",
        "Cardiogenic, Septic and Neurogenic Shock (Vasovagal Syncope)",
        "12 min read",
        [
            "Cardiogenic shock: wedge pressure above 18 mm Hg, cardiac index below 2.0, mean arterial pressure below 60 mm Hg (OMS Reference, p1062).",
            "Dopamine 5-10 microgram/kg/min is the vasopressor of first choice in cardiogenic shock (p1062).",
            "Septic shock: systolic below 90 or mean below 60 mm Hg, altered mental status, organ failure, lactate above 2 mEq/L (p1063).",
            "Neurogenic shock is loss of vasomotor tone without blood loss; vasovagal syncope is the dental clinic example (p1063).",
            "In syncope, placing the patient supine is the first and most important step (p1063).",
        ],
        "In the dental chair, the fainting patient needs gravity before drugs: lay them flat first.",
        (
            ["Describe the features and management of septic shock."],
            ["Cardiogenic shock.", "Neurogenic shock.", "Vasovagal syncope."],
            ["Which vasopressor is first choice?", "What is the lactate cut-off in septic shock?", "What is the first step in syncope?"],
        ),
        [
            ("Cardiogenic Shock", """(`OMS Reference` [p1062])

> "Cardiogenic shock occurs as a result of inadequate cardiac output, impaired oxygen delivery, and reduced tissue perfusion, caused by loss of effective contractile function of myocardium (acute myocardial infarction, hemodynamically significant brady- or tachyarrhythmias, cardiomyopathy) or from mechanical processes, reducing adequate forward output (acute valvular regurgitation, acute ventricular septal defect, critical aortic stenosis)."

**Causes**

- Loss of effective myocardial contraction: acute myocardial infarction, significant brady or tachyarrhythmias, cardiomyopathy.
- Mechanical: acute valvular regurgitation, acute ventricular septal defect, critical aortic stenosis.

| Parameter | Value |
|---|---|
| Pulmonary artery wedge pressure | Raised, more than 18 mm Hg |
| Cardiac index | Less than 2.0 L/min/m2 |
| Peripheral vascular resistance | Increased |
| Mean arterial pressure | Less than 60 mm Hg |

**Treatment**

1. Identify the cause.
2. Maintain blood pressure, cardiac output and perfusion with **volume expansion and inotropes**.
3. **Dopamine** is the vasopressor of first choice: in normal saline or 5% dextrose at **5-10 microgram/kg/min**.
4. Norepinephrine and dobutamine can also be used."""),
            ("Septic Shock: Definition and Pathophysiology", """(`OMS Reference` [p1062-p1063])

> **Septic shock:** "Septic shock describes the clinical syndrome corresponding to acute circulatory failure resulting from serious infection."

- Mostly provoked by **Gram-negative bacteria**; also fungi, viruses, parasites.
- Arterial hypotension (**systolic below 90 mm Hg or mean below 60 mm Hg**) with altered mental status, changes in organ perfusion, signs of organ failure, reduced urine output and **raised blood lactate (above 2 mEq/L)**.
- Higher hospital mortality than other types.
- Complex interplay of endotoxins and pro and anti-inflammatory mediators (tumor necrosis factor alpha, interleukins, prostaglandins), tissue hypoxia and immune response.
- Commonest cause of death: **sepsis-induced multiorgan failure** (acute respiratory distress syndrome, renal failure, disseminated intravascular coagulopathy).
- Oxygen demand rises (cellular activation, hormonal stress, hyperthermia) while oxygen extraction and transport are altered."""),
            ("Septic Shock: Management", """(`OMS Reference` [p1063])

**Four principles**

1. Early and effective volume replacement.
2. Restoration of tissue perfusion.
3. Adequate oxygen supply to cells.
4. Control of infection with antibiotics and control of the source.

**Targets**

- Systolic **90-100 mm Hg** or mean **70-75 mm Hg**.
- Arterial oxygen saturation above **95%**, so PaO2 above **60 mm Hg**.
- Hematocrit above **30%**.

**Drugs**

- Minor cases: fluids alone may suffice; most need a vasopressor.
- **Dopamine** (usually first choice: preserves renal and mesenteric flow) or noradrenaline.
- If hypotension persists on dopamine **20-25 microgram/kg/min**, add noradrenaline.
- **Dobutamine** for myocardial depression: raises cardiac output without changing arterial pressure, so vascular resistance falls and oxygen delivery is restored.

**Extra (not from the source):** current Surviving Sepsis guidance recommends noradrenaline, not dopamine, as the first-line vasopressor in septic shock."""),
            ("Neurogenic Shock and Vasovagal Syncope", """(`OMS Reference` [p1063])

> **Neurogenic shock:** "Occasionally shock results without any loss of blood volume whatsoever. Instead, the vascular capacity increases so much that even the normal amount of blood becomes incapable of adequately filling the circulatory system."

- A major cause is loss of vasomotor tone with massive venous dilatation.

**Vasovagal syncope (emotional fainting)**

- Commonest in dental clinics.
- Parasympathetic excitation of nerves to the heart and vasodilator nerves to skeletal muscle: heart slows, arterial pressure falls.
- Cerebral blood flow falls below a critical level and the patient falls; consciousness returns almost immediately.

| Stage | Signs and symptoms |
|---|---|
| Early | Pale or ashen gray skin, heavy perspiration, nausea, tachycardia, warmth in neck or face |
| Late | Cold hands and feet, hypotension, bradycardia, dizziness, visual disturbance, pupillary dilation, hyperpnea, loss of consciousness |

**Management:** placing the patient **supine** is the first and most important step; it increases blood flow from the periphery to the brain. The episode is then very brief."""),
        ],
        [("Types of shock", ["Type", "Primary fault", "Key treatment"],
          [["Hypovolemic", "Low intravascular volume", "Fluids and blood"], ["Cardiogenic", "Pump failure", "Volume and inotropes, dopamine"], ["Septic", "Infection with vasodilatation and organ failure", "Fluids, vasopressor, antibiotics, source control"], ["Neurogenic", "Loss of vasomotor tone", "Supine position"]])],
        "a comparison chart of the four types of shock with the fault and first treatment of each.",
        [
            ("Wedge pressure in cardiogenic shock?", "More than 18 mm Hg"),
            ("Cardiac index in cardiogenic shock?", "Less than 2.0 L/min/m2"),
            ("Dose of dopamine in cardiogenic shock?", "5-10 microgram/kg/min"),
            ("Commonest organisms in septic shock?", "Gram-negative bacteria"),
            ("Blood pressure defining septic shock?", "Systolic below 90 or mean below 60 mm Hg"),
            ("Lactate cut-off?", "Above 2 mEq/L"),
            ("Commonest cause of death in septic shock?", "Multiorgan failure"),
            ("Target mean arterial pressure?", "70-75 mm Hg"),
            ("Target hematocrit?", "Above 30%"),
            ("When is noradrenaline added?", "Hypotension despite dopamine 20-25 microgram/kg/min"),
            ("What is neurogenic shock?", "Shock from increased vascular capacity without volume loss"),
            ("Nervous mechanism of fainting?", "Parasympathetic excitation and vasodilatation"),
            ("First step in syncope?", "Place the patient supine"),
        ],
    ),
]
