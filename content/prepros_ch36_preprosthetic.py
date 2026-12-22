# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 8, Preprosthetic Surgery
Chapter 36: Preprosthetic Surgery (OMS Reference, PDF pages 621-654), all topics in textbook order.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prepros_ch36_a import CHAPTERS as _a
from content.prepros_ch36_b import CHAPTERS as _b

CHAPTERS = _a + _b
