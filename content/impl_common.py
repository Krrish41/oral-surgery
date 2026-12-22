# -*- coding: utf-8 -*-
"""Shared builder for Section 16, Implantology topics."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.saliv_common import _topic as _base

CATEGORY = "Implants"


def _topic(*args, **kwargs):
    topic = _base(*args, **kwargs)
    topic["category"] = CATEGORY
    return topic
