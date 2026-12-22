# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 11, Orofacial Clefts
Chapter 40: Cleft Lip and Cleft Palate Management (OMS Reference, PDF pages 799-821).
Merges the two part modules in textbook order.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cleft_ch40_a import CHAPTERS as _A
from content.cleft_ch40_b import CHAPTERS as _B

CHAPTERS = _A + _B
