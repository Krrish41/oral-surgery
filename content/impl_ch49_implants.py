# -*- coding: utf-8 -*-
"""Chapter 49: Dental Implants (parts A and B merged)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.impl_ch49_a import CHAPTERS as _a
from content.impl_ch49_b import CHAPTERS as _b

CHAPTERS = _a + _b
