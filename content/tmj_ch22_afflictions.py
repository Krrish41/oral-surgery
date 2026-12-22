# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 5, Temporomandibular Joint
Chapter 22: Afflictions and Management (OMS Reference, PDF pages 351-375), all topics in textbook order.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.tmj_ch22_a import CHAPTERS as _a
from content.tmj_ch22_b import CHAPTERS as _b

CHAPTERS = _a + _b
