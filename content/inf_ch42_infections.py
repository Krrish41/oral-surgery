# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 13, Orofacial Infections
Chapter 42: Orofacial and Neck Infections and their Management (OMS Reference, PDF pages 851-903; p903 holds Points to Remember and the bibliography)

Essay topics (merged from inf_ch42_a.py, inf_ch42_b.py and inf_ch42_c.py):
1. Etiology, Classification and Pathways of Odontogenic Infection
2. Microbiology and Antibiotic Therapy
3. Spread of Orofacial Infection
4. Evaluation of the Patient and Imaging
5. Principles of Management, Incision and Drainage
6. Fascial Spaces and Their Classification
7. Primary Maxillary Spaces
8. Primary Mandibular Spaces
9. Secondary Spaces: Temporal, Parotid, Masticatory, Submasseteric
10. Pterygomandibular, Lateral Pharyngeal, Retropharyngeal, Peritonsillar
11. Pericoronitis
12. Ludwig's Angina: Definition to Fate
13. Ludwig's Angina: Treatment
14. Life-Threatening Complications
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.inf_ch42_a import CHAPTERS as _A
from content.inf_ch42_b import CHAPTERS as _B
from content.inf_ch42_c import CHAPTERS as _C

CHAPTERS = list(_A) + list(_B) + list(_C)
