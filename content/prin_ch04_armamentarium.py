# -*- coding: utf-8 -*-
"""Chapter 4: Armamentarium Used in Oral and Maxillofacial Surgery (OMS Reference, PDF pages 80-108)."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.prin_ch04_a import CHAPTERS_A
from content.prin_ch04_b import CHAPTERS_B

CHAPTERS = CHAPTERS_A + CHAPTERS_B
