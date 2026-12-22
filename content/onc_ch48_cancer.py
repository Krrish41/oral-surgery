# -*- coding: utf-8 -*-
"""Chapter 48: Oral Cancer (parts A and B merged)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.onc_ch48_a import CHAPTERS as _a
from content.onc_ch48_b import CHAPTERS as _b

CHAPTERS = _a + _b
