# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 7, Maxillofacial Trauma
Chapter 30: Injuries of the Maxillofacial Skeleton (OMS Reference, PDF pages 513-541; p541 holds Points to Remember and the bibliography)

Essay topics:
1. Etiology, Preliminary Examination and History Taking
2. Local Clinical Examination: Extraoral, Intraoral, CSF Leak and Radiology
3. Fractures of the Jaw Bones: Signs, Principles of Treatment, Closed and Open Reduction, Immobilization
4. Dental Wiring Techniques and Erich Arch Bars
5. Splints, Peralveolar and Circumferential Wiring
6. Methods of Fixation: External, Internal Suspension, Transosseous, Antral Pack and Balloon
7. Bone Plate Osteosynthesis: AO Plates, Champy Miniplates, Ideal Osteosynthesis Lines
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_ch30_a import TOPICS as _A
from content.trauma_ch30_b import TOPICS as _B

CHAPTERS = list(_A) + list(_B)
