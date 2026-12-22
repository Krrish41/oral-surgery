# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 9, Cysts and Tumors
Chapter 37: Cysts of the Jaws and Oral/Facial Soft Tissues (OMS Reference, PDF pages 657-690), all topics in textbook order.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.cyst_ch37_a import CHAPTERS as _a
from content.cyst_ch37_b import CHAPTERS as _b
from content.cyst_ch37_c import CHAPTERS as _c

CHAPTERS = _a + _b + _c
