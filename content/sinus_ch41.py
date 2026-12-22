# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 12, Maxillary Sinus
Chapter 41: Management of Maxillary Sinus Afflictions (OMS Reference, PDF pages 825-847).
Merges the three part modules in textbook order.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.sinus_ch41_a import CHAPTERS as _A
from content.sinus_ch41_b import CHAPTERS as _B
from content.sinus_ch41_c import CHAPTERS as _C

CHAPTERS = _A + _B + _C
