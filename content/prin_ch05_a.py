# -*- coding: utf-8 -*-
"""Chapter 5 (OMS Reference, PDF pages 109-115), part A: suture materials."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_common import _topic

CHAPTERS_A = [
    # ------------------------------------------------------------------ TOPIC 1
    _topic(
        "prin_ch05_classification",
        "Sutures: Definition, History and Classification",
        "11 min read",
        [
            "A suture is a strand or thread of material used to approximate tissues and ligate blood vessels (OMS Reference, p109).",
            "Edwin Smith Papyrus, 16th century BC, first records sutures; Rhazes used kitgut in 900 AD (p109).",
            "Absorbable sutures are digested by enzymes or hydrolyzed; nonabsorbable are encapsulated or walled off (p109).",
            "Monofilament resists microorganisms; multifilament handles better but harbors bacteria (p109).",
            "Sizes run 1-0 to 10-0; more zeros means thinner (p111).",
        ],
        "Do not use a braided suture in a contaminated wound.",
        (
            ["Define suture. Classify suture materials and discuss the factors governing their selection."],
            ["Monofilament versus multifilament sutures.", "History of sutures.", "Suture size."],
            ["Define suturing.", "Which suture size is usual in dentistry?"],
        ),
        [
            ("Definitions", """(`OMS Reference` [p109])

Any surgical procedure creates a wound, closed by reapproximating and securing the flaps by suturing for optimum healing.

> **Suture:** "A suture is a strand or thread of material used to approximate tissues and also to ligate blood vessels."

> **To suture:** "To suture is the act of sewing or bringing tissues or flaps edges together and holding them in apposition until normal healing takes place."

Sutures also help the wound withstand functional stresses and resist reopening."""),
            ("Historical Background", """(`OMS Reference` [p109])

- **Edwin Smith Papyrus**, 16th century BC: first description of sutures in operations.
- **Rhazes** (900 AD): first employed "kitgut" for abdominal wounds (kit, the Arabic word for a dancing master's fiddle, strung with sheep intestine); it became "catgut" or "surgical gut".
- Materials used: horse hair, pig's bristles, gold or silver wires, silk, silkworm gut, linen, cotton, tendons, intestine.
- By 1900 the catgut industry was established in Germany; **1902 Claudius**: iodine sterilization; **1931**: synthetic absorbable fiber of polyvinyl alcohol."""),
            ("Classification", """(`OMS Reference` [p109-p110])

Based on size, thickness, resorbability, number of filaments, making process.

| Basis | Types |
|---|---|
| Resorbability | **Absorbable**: digested by body enzymes or hydrolyzed by tissue fluids (natural, synthetic). **Nonabsorbable**: cannot be digested, encapsulated or walled off (natural, metallic, synthetic) |
| Filaments | **Monofilament**: single strand, resists harboring organisms, ties smoothly, handle delicately. **Multifilament**: twisted or braided, good handling and tying, harbors bacteria, not for contaminated wounds |
| Coating | Coated (polyester with inert nonresorbable lubricant; less friction, but knots untie unless a surgeon's knot is used) or noncoated |"""),
            ("Thread Diameter", """(`OMS Reference` [p111])

- Range **1-0 to 10-0**; the higher number of zeros is thinner and more delicate.
- Dentistry: usually **3-0** to secure flaps with mattress technique, then **4-0** near the flap edges to coapt tension free edges.
- Thicker sutures: deeper layers, tension prone areas, ligating vessels."""),
        ],
        [("Monofilament versus multifilament", ["Feature", "Monofilament", "Multifilament"],
          [["Structure", "Single strand", "Twisted or braided"], ["Bacteria", "Resists", "Harbors"], ["Handling", "Delicate", "Good"]])],
        "a chart of suture classes by resorbability, filaments, coating and size.",
        [
            ("Define suture.", "A strand or thread of material used to approximate tissues and also to ligate blood vessels"),
            ("Oldest record of sutures?", "Edwin Smith Papyrus, 16th century BC"),
            ("Who used kitgut first?", "Rhazes"),
            ("Iodine sterilization of sutures?", "Claudius, 1902"),
            ("First synthetic absorbable fiber?", "Polyvinyl alcohol, 1931"),
            ("How are absorbable sutures removed by the body?", "Enzymes or hydrolysis"),
            ("Fate of nonabsorbable sutures?", "Encapsulated or walled off"),
            ("Which type harbors bacteria?", "Multifilament"),
            ("Problem with coating?", "Knots untie easily"),
            ("Range of sizes?", "1-0 to 10-0"),
            ("Thinner: 3-0 or 4-0?", "4-0"),
            ("Usual dental flap suture?", "3-0"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 2
    _topic(
        "prin_ch05_table",
        "Table 5.1: Properties and Uses of the Suture Materials",
        "13 min read",
        [
            "Plain gut 70 days, chromic gut 90 days (Table 5.1, OMS Reference, p110).",
            "Coated Vicryl 60-90 days; polydioxanone 210 days (p110).",
            "Nylon degrades 15-20% per year in the table (p111).",
            "Silk: contraindicated in cardiovascular surgery, moderate reaction (p110).",
            "Steel should not be used with a prosthesis of another alloy (p110).",
        ],
        "Match the suture's strength loss to the speed of the tissue's healing.",
        (
            ["Tabulate the common suture materials with their source, absorption and uses."],
            ["Surgical gut.", "Surgical steel.", "Collagen suture."],
            ["Absorption time of chromic gut.", "Source of linen."],
        ),
        [
            ("Natural Materials", """(`OMS Reference` [p110-p111], Table 5.1)

| Suture | Class and raw material | Absorption, reaction | Contraindication, warning | Uses |
|---|---|---|---|---|
| Surgical gut | Natural monofilament absorbable; sheep or bovine intestinal collagen | Plain 70 days, moderate; chromic 90 days, less than plain | Not where prolonged approximation under stress is needed; plain absorbs quickly, chromic tends to fray | Subcutaneous, ophthalmic, oral surgery, even with infection |
| Linen | Natural multifilament nonabsorbable; staple flax | Not applicable; minimal | Poor tensile strength, not under tension; none | Ligation of superficial vessels, mucosa without stress |
| Surgical silk | Natural multifilament nonabsorbable; silkworm cocoon filament | Not applicable; moderate | Cardiovascular surgery; none | General, plastic, ophthalmic, ligatures |
| Surgical cotton | Natural multifilament nonabsorbable; Egyptian cotton | Not applicable; minimal | None; none | Ligating and suturing most tissues |
| Surgical steel | Natural nonabsorbable; iron, nickel, chromium alloy | Not applicable; low | Not with a prosthesis of another alloy; may corrode and break at bends and knots | Abdominal wall and skin, sternum, retention, tendon, orthopedic, neurosurgery |
| Collagen | Natural monofilament absorbable; beef flexor tendon collagen | 56 days; minimal | Only 10% strength after 10 days, so not for slow healing; none | Ophthalmic surgery |"""),
            ("Synthetic Materials", """(`OMS Reference` [p110-p111], Table 5.1)

| Suture | Class and raw material | Absorption, reaction | Contraindication, warning | Uses |
|---|---|---|---|---|
| Coated Vicryl (polyglactin 910) | Synthetic mono or multifilament absorbable; lactide glycolide copolymer, coated with polyglactin 370 and calcium stearate | 60-90 days; mild | Not where prolonged approximation under stress is needed; safety not proved in neural and cardiovascular tissue | Ligating or suturing where absorbable is wanted |
| Polydioxanone | Synthetic monofilament absorbable; polyester polymer | 210 days; slight | Same stress caution; absorbs slowly | Abdomen, thorax, subcutaneous, rectum, colon, orthopedic, plastic; with infection |
| Nylon | Synthetic mono or multifilament nonabsorbable; polyamide | Degrades 15-20% per year; extremely low | None; none | Skin, retention, plastic, ophthalmic, microsurgery |
| Polypropylene | Synthetic monofilament nonabsorbable; propylene polymer | Not applicable; minimal transient acute inflammation | None; none | General, plastic, cardiovascular, skin, ophthalmology |"""),
        ],
        [("Plain versus chromic gut (Table 5.1)", ["Feature", "Plain", "Chromic"],
          [["Absorption", "70 days", "90 days"], ["Reaction", "Moderate", "Moderate but less"], ["Warning", "Absorbs quickly", "Tends to fray"]])],
        "a chart of the materials sorted by absorbable or not and natural or synthetic.",
        [
            ("Source of surgical gut?", "Collagen of sheep or bovine intestine"),
            ("Absorption of plain gut?", "70 days"),
            ("Absorption of chromic gut?", "90 days"),
            ("Source of linen?", "Staple flax fibers"),
            ("Where is silk contraindicated?", "Cardiovascular surgery"),
            ("Alloy of surgical steel?", "Iron, nickel and chromium"),
            ("Caution with steel and prostheses?", "Not with another alloy"),
            ("Vicryl absorption?", "60-90 days"),
            ("Coating of Vicryl?", "Polyglactin 370 and calcium stearate"),
            ("Absorption of polydioxanone?", "210 days"),
            ("Nylon yearly degradation in the table?", "15-20%"),
            ("Collagen suture strength after 10 days?", "Only 10%"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 3
    _topic(
        "prin_ch05_selection",
        "Requisites, Selection of Suture Material and Tissue Response",
        "14 min read",
        [
            "Requisites: tensile strength, biocompatibility, low capillarity, good knotting, sterilizable (OMS Reference, p111).",
            "Choose a suture that loses strength as fast as the tissue gains it (p111).",
            "Contaminated wounds: monofilament; cosmetic: smallest inert monofilament (p112).",
            "Microsurgery: 10-0 polyamide monofilament (p112).",
            "Tissue response is much the same for the first 5-7 days (p112).",
        ],
        "In an irradiated patient, avoid tension and mattress sutures.",
        (
            ["What are the requisites of an ideal suture material? Discuss the principles of its selection."],
            ["Biological response to sutures.", "Suturing in irradiated patients."],
            ["What is capillarity?", "What is a railroad scar due to?"],
        ),
        [
            ("Requisites", """(`OMS Reference` [p111])

- **Tensile strength:** varies with elasticity; adequate strength prevents breakdown; proper knots prevent slippage.
- **Biocompatibility, low irritation and reaction:** organic material reacts more than synthetic; reaction is proportional to the amount and size of material.
- **Low capillarity:** multifilament wicks tissue fluid, feeding microbes.
- **Good handling and knotting:** easy tying, minimal slippage.
- **Sterilization without deterioration:** most packaged sutures by dry heat and ethylene oxide."""),
            ("Principles of Selection", """(`OMS Reference` [p111-p112])

Consider healing of the tissues, thickness, properties of the suture, wound condition, forces (muscle pull, swelling), postoperative course and tissue interaction.

| Factor | Guidance |
|---|---|
| Rate of healing | Suture loses strength as tissue gains it; slow healing skin, fascia, tendon: nonabsorbable; fast healing muscle, periosteum: absorbable |
| Contamination | Monofilament, absorbable or nonabsorbable |
| Cosmetic result | Smallest inert monofilament (polyamide, polypropylene); avoid skin sutures, close subcuticularly (Monocryl, Vicryl, Prolene); skin tape; Dermabond |
| Microsurgery (arteries, veins, nerves, tendons) | 10-0 polyamide monofilament |
| Cancer patient | Hypoproteinemia and chemotherapy break wounds: synthetic nonabsorbable; if irradiation follows, polyester, not polypropylene |
| Nutrition | Undernourished, hypoproteinemic: nonabsorbable, else dehiscence |
| Size | By tensile strength of tissue and flap tension or mobility |"""),
            ("Irradiated Patients", """(`OMS Reference` [p112])

Healing is delayed and tolerance to trauma reduced.

- Extremely gentle technique
- Avoid tension and mattress sutures (more ischemia)
- Close in layers
- Avoid continuous constant pressure
- Fascial layer: nonabsorbable, **polypropylene** ideal"""),
            ("Biological Response", """(`OMS Reference` [p112])

- First response: neutrophil invasion.
- About **3 days** after implantation: neutrophils replaced by monocytes, plasma cells, lymphocytes; fragile vessel sprouts; then fibroblasts and connective tissue.
- Enzyme patterns accompany the changes; macrophage lysosomal enzymes relate to phagocytosis.
- For the first **5-7 days** all sutures respond much the same; later it depends on material. Plain catgut: intense (macrophages, neutrophils); nonresorbable: relatively acellular.
- Sutures act as a **wick** for bacteria; longer stay means deeper epithelial invasion; the tract persists, may form keratin and epithelial inclusion cysts or a **railroad scar**."""),
        ],
        [("Absorbable versus nonabsorbable choice", ["Situation", "Choose"],
          [["Muscle, periosteum", "Absorbable"], ["Skin, fascia, tendon", "Nonabsorbable"], ["Undernourished", "Nonabsorbable"]])],
        "a chart matching each clinical situation to the suture chosen.",
        [
            ("Name the requisites.", "Strength, biocompatibility, low capillarity, handling, sterilizability"),
            ("Which reacts more, organic or synthetic?", "Organic"),
            ("What is capillarity?", "Soaking up of tissue fluid by a braided suture"),
            ("Slow healing tissues need?", "Nonabsorbable sutures"),
            ("Contaminated wound suture?", "Monofilament"),
            ("Microsurgery suture?", "10-0 polyamide monofilament"),
            ("Suture if postoperative radiation planned?", "Polyester"),
            ("Ideal fascial suture after irradiation?", "Polypropylene"),
            ("Risk of absorbable suture in hypoproteinemia?", "Wound dehiscence"),
            ("First cells at the suture site?", "Neutrophils"),
            ("When does the response change?", "About 3 days"),
            ("Cause of railroad scar?", "Epithelial tracts along sutures"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 4
    _topic(
        "prin_ch05_nonabsorbable",
        "Nonabsorbable Sutures",
        "13 min read",
        [
            "Silk: braided, waxed, best handling, commonest in dentistry; strength gone after 2 years (OMS Reference, p113).",
            "Linen gains 10% tensile strength when wet (p113).",
            "Nylon loses about 25% strength in 1 year and has memory (p113).",
            "Polyesters keep strength indefinitely: choice in cardiovascular surgery (p113).",
            "Prolene stretches up to 30% before breaking (p113).",
        ],
        "Silk is cheap and handles best, but it is a foreign protein that reacts.",
        (
            ["Describe the nonabsorbable suture materials."],
            ["Silk suture.", "Polypropylene.", "Stainless steel suture."],
            ["Sizes of silk.", "Why is nylon knot security low?"],
        ),
        [
            ("Silk (Perma-Hand)", """(`OMS Reference` [p113])

- From silkworm cocoon; protein like keratin, with albuminous layer removed by **degumming**.
- Braided round a core, waxed to reduce capillarity.
- High tensile strength, totally lost after **2 years**.
- Foreign protein: more reaction than synthetic nonabsorbable, less than gut; encapsulated in **14-21 days**.
- Best handling, knots easily; **gamma irradiation**; most used in dentistry, inexpensive.
- Eyeless needled: **7-0 to 1-0**; nonsterile reels **5-0 to 3-0**."""),
            ("Linen and Cotton", """(`OMS Reference` [p113])

- **Linen:** flax, natural cellulose, twisted; reaction like silk; knots well; **gains 10% strength when wet**; tying pedicles, ligatures.
- **Cotton:** seed hair, twisted; reaction like silk and linen, polymorphonuclear; weaker than linen; handling poorer than silk."""),
            ("Polyamides, Polyesters, Polypropylene", """(`OMS Reference` [p113])

| Suture | Features |
|---|---|
| Nylon | Monofilament mostly (braided also); low friction, minimal reaction; about 25% strength lost after 1 year; stiff (fluid in packet helps); memory so lower knot security than Terylene; monofilament 10-0 to 2-0 |
| Terylene, Dacron | Braided; very high strength retained indefinitely; suture of choice in cardiovascular surgery. Teflon or e-PTFE coating reduces cutting through but flakes; Ethibond (polybutylate coated) does not flake or add diameter |
| Prolene | Monofilament, very strong indefinitely, very low reaction, extends up to 30% (allows swelling, prevents strangulation), slides easily, ethylene oxide, nonbiodegradable, 8-0 to 1-0; implant and bone graft surgery |"""),
            ("Stainless Steel", """(`OMS Reference` [p113])

Strong with low reaction, but needs exacting technique: can tear tissue, too tight causes necrosis, barbs tear gloves, kinks make it useless."""),
        ],
        [("Silk versus Prolene", ["Feature", "Silk", "Prolene"],
          [["Filament", "Braided", "Monofilament"], ["Source", "Natural", "Synthetic"], ["Strength", "Lost by 2 years", "Retained"]])],
        "a chart of the nonabsorbable sutures with one key property each.",
        [
            ("Process to remove silk's coat?", "Degumming"),
            ("Why is silk waxed?", "To reduce capillary action"),
            ("Silk encapsulation time?", "14-21 days"),
            ("Sterilization of silk?", "Gamma irradiation"),
            ("Which suture is stronger when wet?", "Linen, by 10%"),
            ("Cell type with cotton reaction?", "Polymorphonuclear"),
            ("Nylon strength loss at 1 year?", "About 25%"),
            ("Problem with nylon knots?", "Memory"),
            ("Other names of polyesters?", "Terylene and Dacron"),
            ("Ethibond coating?", "Polybutylate"),
            ("Elongation of Prolene?", "Up to 30%"),
            ("Prolene sterilization?", "Ethylene oxide"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 5
    _topic(
        "prin_ch05_gut",
        "Natural Absorbable Sutures: Surgical Gut",
        "9 min read",
        [
            "Submucosa of sheep or serosa of beef intestine; over 99% collagen (OMS Reference, p113).",
            "Absorbed by enzymes from polymorphs and macrophages, usually in 60-120 days (p113-p114).",
            "Plain loses strength in 15 days, chromic within 30 days (p114).",
            "Intraorally most strength is lost in 24-48 hours unless chromicized (p114).",
            "Contraindicated where intraoral pH is very low (p114).",
        ],
        "Ask about dry mouth and reflux of acid before choosing gut in the mouth.",
        (
            ["Describe surgical catgut."],
            ["Chromic catgut.", "Contraindications of surgical gut."],
            ["How is gut absorbed?", "Sizes of gut sutures."],
        ),
        [
            ("Source and Absorption", """(`OMS Reference` [p113-p114])

- Natural polymer of amino acids from sheep submucosa or beef serosa; over **99% collagen**.
- **Enzymatic digestion** by proteolytic enzymes from lysozymes in polymorphs and macrophages.
- Rate depends on size and plain or chromic; usually complete within **60-120 days**; strength is lost faster than the material.
- Plain loses tensile strength in **15 days**, chromic within **30 days**.
- Supplied in sterile fluid to stay supple; **gamma irradiation**.
- Allergy rare now; formerly from iodine sterilization or impurities such as mucopolysaccharides."""),
            ("Intraoral Behaviour", """(`OMS Reference` [p114])

- Loses most strength in **24-48 hours**; chromic coating extends absorption to **7-10 days** and strength loss to up to **5 days**.
- Breaks faster at very low intraoral pH: metabolic disorders, Sjogren's syndrome, chemotherapy, radiotherapy, antipsychotics, diuretics, antihypertensives, antipsoriasis drugs, steroid inhalers. **Contraindicated** in these.
- Sizes **5-0 to 2-0**, eyeless or standard.

Table 5.1 [p110] quotes 70 days (plain) and 90 days (chromic) for absorption."""),
        ],
        [("Plain versus chromic strength", ["Feature", "Plain", "Chromic"],
          [["Strength lost", "15 days", "30 days"]])],
        "a chart of strength loss times for plain and chromic gut.",
        [
            ("Source of gut?", "Sheep submucosa or beef serosa"),
            ("Collagen content?", "Over 99%"),
            ("Mode of absorption?", "Enzymatic digestion"),
            ("Cells supplying enzymes?", "Polymorphs and macrophages"),
            ("Plain gut strength lost in?", "15 days"),
            ("Chromic?", "30 days"),
            ("Sterilization?", "Gamma irradiation"),
            ("Why packed in fluid?", "To keep it hydrated and supple"),
            ("Old cause of allergy?", "Iodine sterilization and impurities"),
            ("Intraoral strength loss?", "24-48 hours"),
            ("A condition causing low pH?", "Sjogren's syndrome"),
            ("Sizes?", "5-0 to 2-0"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 6
    _topic(
        "prin_ch05_vicryl",
        "Synthetic Absorbable Sutures and Coated Vicryl",
        "12 min read",
        [
            "Absorbed by hydrolysis: no allergy and early absorption even in hypoproteinemia (OMS Reference, p114).",
            "Twice as strong as natural absorbables; need a special square knot; shelf life 5 years (p114).",
            "Polyglactin 910 is 90% glycolide and 10% lactide; coating 35% and 65% (p114).",
            "Coated Vicryl keeps strength up to 28 days (p114).",
            "Vicryl Plus carries triclosan; not for eye, heart or nerve tissue (p114).",
            "Vicryl Rapide: gamma irradiated; gone by 42 days (p115).",
        ],
        "Vicryl Rapide is for mucosa needing under 10 days of support.",
        (
            ["Describe synthetic absorbable sutures with special reference to polyglactin 910."],
            ["Vicryl Rapide.", "Vicryl Plus."],
            ["Composition of polyglactin 910.", "Coating of Vicryl."],
        ),
        [
            ("General Features", """(`OMS Reference` [p114])

- Laboratory polymers from carbohydrates; a polymer is many monomers in a chain.
- Broken down by **hydrolysis**: no allergy; early absorption in hypoproteinemia.
- Monofilament or braided, coated or not; natural, violet or green.
- **Twice as strong** as natural absorbables, lose strength slowly; no foreign body left; minimal reaction; excellent handling; need special **square knot**.
- **Ethylene oxide**; shelf life **5 years**, away from heat; sizes **10-0 to 1-0**, swaged needles."""),
            ("Coated Vicryl (Polyglactin 910)", """(`OMS Reference` [p114])

- **Polyglycolic acid:** polymer of glycolic acid (sugar family). **Polyglactin:** copolymer of lactide and glycolide.
- One part lactic acid to nine parts glycolic acid: **90% glycolide, 10% lactide**.
- Coating: 50% polyglactin (**35% glycolide, 65% lactide**) and 50% calcium stearate, an absorbable lubricant; bonds permanently.
- Twice as strong as chromic gut; holds strength to **28 days**; knots do not lock prematurely.
- Dyed violet or undyed beige; **10-0 to 2-0**; keep from moisture and heat."""),
            ("Vicryl Plus", """(`OMS Reference` [p114])

Polyglactin 910 coated braided suture with **triclosan**, described as the only antibacterial suture, giving a zone of inhibition against surgical site pathogens. Not for ophthalmic, cardiovascular or neural tissue."""),
            ("Vicryl Rapide", """(`OMS Reference` [p115])

- Coated Vicryl exposed to **gamma irradiation**: lower molecular weight, rapid absorption; undyed only.
- All strength lost between days **10 and 12**; absorbed within **42 days**.
- Mucosa and skin needing support under 10 days; shelf life 5 years; **3-0 to 1-0**."""),
        ],
        [("Vicryl versus Vicryl Rapide", ["Feature", "Vicryl", "Rapide"],
          [["Strength", "Up to 28 days", "Lost by 10-12 days"], ["Color", "Violet or beige", "Beige only"]])],
        "the Vicryl family with the ratio of its monomers and strength times.",
        [
            ("How are synthetic absorbables broken down?", "Hydrolysis"),
            ("Why no allergy?", "No enzymatic digestion of foreign protein"),
            ("Shelf life?", "5 years"),
            ("Sterilization?", "Ethylene oxide"),
            ("Glycolide to lactide in polyglactin 910?", "90 to 10"),
            ("In its coating?", "35 to 65"),
            ("Lubricant in coating?", "Calcium stearate"),
            ("Vicryl strength retention?", "Up to 28 days"),
            ("Antibacterial agent?", "Triclosan"),
            ("Vicryl Rapide absorbed within?", "42 days"),
            ("How is Rapide made?", "Gamma irradiation"),
            ("Knot needed?", "Square knot"),
        ],
    ),
    # ------------------------------------------------------------------ TOPIC 7
    _topic(
        "prin_ch05_monocryl_pds",
        "Monocryl and Polydioxanone (PDS) Sutures",
        "8 min read",
        [
            "Monocryl is polyglecaprone 25: 75% glycolide, 25% caprolactone, monofilament (OMS Reference, p115).",
            "Most pliable monofilament; predictable strength loss over 3 weeks (p115).",
            "PDS is polymerized para-dioxanone, broken down by hydrolysis (p115).",
            "PDS II supports beyond 4 weeks; absorbed in 180-210 days (p115).",
        ],
        "Monocryl suits subcutaneous closure; PDS suits wounds needing long support.",
        (
            ["Write a note on monofilament synthetic absorbable sutures."],
            ["Monocryl.", "PDS."],
            ["Composition of Monocryl.", "Absorption time of PDS II."],
        ),
        [
            ("Monocryl (Polyglecaprone 25)", """(`OMS Reference` [p115])

- Copolymer of **75% glycolide and 25% caprolactone**; dyed violet or undyed golden.
- Most pliable, flexible monofilament with excellent handling.
- Predictable strength loss over **3 weeks** by hydrolysis; absorbed in **9-120 days** as printed (probably 90-120; check).
- Ethylene oxide; ideal for subcutaneous closure; **5-0 to 1-0**."""),
            ("Polydioxanone (PDS, PDS II)", """(`OMS Reference` [p115])

- Monomer para-dioxanone polymerized with a catalyst to a strong soft pliable filament; broken down by hydrolysis.
- PDS II gives wound support beyond **4 weeks**; total mass absorbed in **180-210 days**; sizes **1-0 to 6-0**.
- Precaution printed here: adhesive should not enter the wound or a foreign body reaction delays healing."""),
        ],
        [("Monocryl versus PDS", ["Feature", "Monocryl", "PDS II"],
          [["Support", "About 3 weeks", "Beyond 4 weeks"], ["Sizes", "5-0 to 1-0", "1-0 to 6-0"]])],
        "a strength support comparison of Vicryl Rapide, Monocryl, Vicryl and PDS II.",
        [
            ("Generic name of Monocryl?", "Polyglecaprone 25"),
            ("Composition?", "75% glycolide, 25% caprolactone"),
            ("Filament?", "Monofilament"),
            ("Special property?", "Most pliable monofilament"),
            ("Strength loss period?", "3 weeks"),
            ("Ideal use?", "Subcutaneous closure"),
            ("Monomer of PDS?", "Para-dioxanone"),
            ("PDS breakdown?", "Hydrolysis"),
            ("PDS II support?", "Beyond 4 weeks"),
            ("PDS II absorption?", "180-210 days"),
            ("Sizes of PDS II?", "1-0 to 6-0"),
            ("Color of undyed Monocryl?", "Golden"),
        ],
    ),
]
