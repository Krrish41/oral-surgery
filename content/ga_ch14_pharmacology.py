# -*- coding: utf-8 -*-
"""Chapter 14: Pharmacology of Anesthetic Drugs (OMS Reference, PDF pages 250-260)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.ga_ch14_a import CHAPTERS_A
from content.ga_ch14_b import CHAPTERS_B
from content.ga_ch14_c import CHAPTERS_C

CHAPTERS = CHAPTERS_A + CHAPTERS_B + CHAPTERS_C
