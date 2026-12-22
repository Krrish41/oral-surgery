# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 13, Orofacial Infections
Chapter 43: Osteomyelitis and Osteoradionecrosis of the Jaw Bones (OMS Reference, PDF pages 904-939; p939 holds the bibliography, p940 is blank and p941 is the Section 14 divider)

Essay topics (merged from inf_ch43_a.py and inf_ch43_b.py):
1. Osteomyelitis: Definition, Predisposing Factors, Pathogenesis, Microbiology
2. Classification and Staging
3. Acute Pyogenic Osteomyelitis
4. Chronic Osteomyelitis, Radiographic Findings and Imaging
5. Conservative Management, Antibiotics and Complications
6. Hyperbaric Oxygen Therapy
7. Surgical Management
8. Infantile, Garre's and Chronic Sclerosing Osteomyelitis
9. Actinomycotic Osteomyelitis
10. Tuberculous Osteomyelitis
11. Osteoradionecrosis: Etiopathology and Clinical Features
12. Osteoradionecrosis: Treatment, Staging and Prevention
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.inf_ch43_a import CHAPTERS as _A
from content.inf_ch43_b import CHAPTERS as _B

CHAPTERS = list(_A) + list(_B)
