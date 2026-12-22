# -*- coding: utf-8 -*-
"""Chapter 6: Asepsis and Sterilization (OMS Reference, PDF pages 121-141)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_ch06_a import CHAPTERS_A
from content.prin_ch06_b import CHAPTERS_B
from content.prin_ch06_c import CHAPTERS_C

CHAPTERS = CHAPTERS_A + CHAPTERS_B + CHAPTERS_C
