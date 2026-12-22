# -*- coding: utf-8 -*-
"""Chapter 13: Anesthetic Equipment (OMS Reference, PDF pages 235-249)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_ch13_a import CHAPTERS_A
from content.ga_ch13_b import CHAPTERS_B

CHAPTERS = CHAPTERS_A + CHAPTERS_B
