# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 10, Salivary Gland Disorders
Chapter 39: Diseases of the Salivary Glands (OMS Reference, PDF pages 755-796).
Merges the three part modules in textbook order.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.saliv_ch39_a import CHAPTERS as _A
from content.saliv_ch39_b import CHAPTERS as _B
from content.saliv_ch39_c import CHAPTERS as _C

CHAPTERS = _A + _B + _C
