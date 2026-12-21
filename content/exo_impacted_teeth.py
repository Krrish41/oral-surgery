# -*- coding: utf-8 -*-
"""
Oral and Maxillofacial Surgery Pro: Section 4, Exodontia and Minor Oral Surgical Procedures
Chapter 20: Surgical Management of Impacted Teeth (OMS Reference, PDF pages 311-342)

Seven essay topics, written in two part files:
  exo_impacted_a.py : definitions and etiology; supernumerary teeth; indications and pericoronitis; classifications
  exo_impacted_b.py : radiology and difficulty indices; surgical removal technique; germectomy, coronectomy, complications
"""
import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))

from content.exo_impacted_a import TOPICS as _A
from content.exo_impacted_b import TOPICS as _B

CHAPTERS = list(_A) + list(_B)
