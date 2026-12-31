<p align="center"><img src="favicon.svg" width="88" alt="Oral and Maxillofacial Surgery icon"></p>

# Oral and Maxillofacial Surgery

**Year IV** in the [BDS Clinical Vault](https://krrish41.github.io/bds-vault/): Local and general anaesthesia, exodontia and impactions, space infections, jaw fractures, TMJ ankylosis, orthognathic surgery, and medical emergencies.

**[Open the website](https://krrish41.github.io/oral-surgery/)**, **[download the notes as a PDF](https://krrish41.github.io/oral-surgery/Oral_Surgery_Master_Notes.pdf)** or [read them as Markdown](Oral_Surgery_Master_Notes.md).

If these notes help you, please [star the BDS Clinical Vault repository](https://github.com/Krrish41/bds-vault). It helps students find it.

## What is inside

- **480 topics**: 479 written as 15-mark university answers, and a cheat sheet with the definitions, classifications and numbers that examiners ask for.
- Simple words, types, labelled diagrams, viva questions and flashcards, wherever the topic has them.
- **Voice Walk** reads the notes aloud. **Exam** gives you 25 minutes, then you mark your answer part by part. **Spotters** hides the labels of a drawing.
- **Search** in the topics, exam questions, spotters, flashcards, drawings and the cheat sheet, with filters such as new or missed where they fit. British and American spelling both work.
- Your progress and your own notes are saved in your browser only. There is no account.
- Works on a phone, tablet or laptop, in dark or light mode. Every drawing has a version for both.

## Topics by section

| Section | Topics |
| :--- | ---: |
| Principles of Oral Surgery | 90 |
| Local Anesthesia | 6 |
| General Anesthesia and Sedation | 64 |
| Exodontia and Minor Oral Surgery | 17 |
| Temporomandibular Joint | 18 |
| Orthognathic Surgery | 38 |
| Maxillofacial Trauma | 41 |
| Preprosthetic Surgery | 12 |
| Cysts and Tumors | 38 |
| Salivary Gland Disorders | 16 |
| Orofacial Clefts | 10 |
| Maxillary Sinus | 13 |
| Orofacial Infections | 26 |
| Facial Neuropathology | 18 |
| Premalignancy and Oral Cancer | 17 |
| Implants | 12 |
| Medical Emergencies | 31 |
| Recent Advances | 12 |
| Cheat sheet | 1 |

## How a 15-mark answer is marked here

| Part | Marks | What to write |
| :--- | ---: | :--- |
| Definition & Classification | 3 | The textbook definition, then every class or type with its author. |
| Cause, Anatomy & Mechanism | 3 | Aetiology, the surgical anatomy that matters, and how the condition or drug acts. |
| Clinical Features & Investigations | 3 | Signs and symptoms, the imaging or tests to ask for, and what each one shows. |
| Management or Technique | 3 | Steps in order with instruments, landmarks and exact drug doses. |
| Complications & Prevention | 2 | Each complication with its cause, prevention and management. |
| Labelled Diagram | 1 | One neat, labelled drawing that supports the answer. |

## Books behind the notes

The short name after a fact stands for the book, and the number is its page, so you can open it and check. Where two books differ, the notes give the answer to write first and still cite both.

| Book | Short name | Authors | Page numbers |
| :--- | :--- | :--- | :--- |
| Textbook of Oral and Maxillofacial Surgery, 4th edition (2016) | OMS | Neelima Anil Malik | Printed page = page shown minus 18. |

These are study notes, not clinical guidance. Check every drug dose in a current formulary before using it on a patient.

## The whole vault

| Year | Subject | Topics | Website | Notes (PDF) | Repository |
| :--- | :--- | ---: | :--- | :--- | :--- |
| III | **General Surgery** | 24 | [Open](https://krrish41.github.io/general-surgery/) | [Download](https://krrish41.github.io/general-surgery/General_Surgery_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/general-surgery) |
| III | **General Medicine** | 21 | [Open](https://krrish41.github.io/General-Medicine/) | [Download](https://krrish41.github.io/General-Medicine/General_Medicine_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/General-Medicine) |
| III | **Oral Pathology** | 21 | [Open](https://krrish41.github.io/Oral-Pathology/) | [Download](https://krrish41.github.io/Oral-Pathology/Oral_Pathology_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/Oral-Pathology) |
| IV | **Prosthodontics** | 266 | [Open](https://krrish41.github.io/prosthodontics/) | [Download](https://krrish41.github.io/prosthodontics/Prosthodontics_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/prosthodontics) |
| IV | **Oral and Maxillofacial Surgery (this one)** | 480 | [Open](https://krrish41.github.io/oral-surgery/) | [Download](https://krrish41.github.io/oral-surgery/Oral_Surgery_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/oral-surgery) |
| IV | **Periodontology** | 308 | [Open](https://krrish41.github.io/periodontology/) | [Download](https://krrish41.github.io/periodontology/Periodontology_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/periodontology) |
| IV | **Orthodontics** | 115 | [Open](https://krrish41.github.io/orthodontics/) | [Download](https://krrish41.github.io/orthodontics/Orthodontics_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/orthodontics) |
| IV | **Oral Medicine and Radiology** | 971 | [Open](https://krrish41.github.io/oral-medicine-radiology/) | [Download](https://krrish41.github.io/oral-medicine-radiology/Oral_Medicine_and_Radiology_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/oral-medicine-radiology) |
| IV | **Pedodontics** | 450 | [Open](https://krrish41.github.io/pedodontics/) | [Download](https://krrish41.github.io/pedodontics/Pedodontics_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/pedodontics) |

## For developers

The site is one static page built by a Python script. Nothing in `index.html` is edited by hand.

```text
content/                 the notes, as Python modules (edit these)
build_master_suite.py    builds the website, the Markdown and the PDF
portal-core/             shared design and engine, copied from the bds-vault repository
index.html, data/        the website; each topic loads when it is opened
topics.json              the topic list, also used by the hub
```

```bash
python build_master_suite.py                     # website, Markdown and PDF (needs Chrome or Edge, and pymupdf)
VAULT_SKIP_PDF=1 python build_master_suite.py    # quick build without the PDF
python -m http.server                            # then open http://localhost:8000
```

Every push to `main` publishes the site through GitHub Pages.
