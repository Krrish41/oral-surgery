# -*- coding: utf-8 -*-
"""Shared topic builder for Section 15 (Oral Malignancies) modules."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.saliv_common import _topic as _base

CATEGORY = "Premalignancy and Oral Cancer"


def _topic(*args):
    topic = _base(*args)
    topic["category"] = CATEGORY
    return topic
