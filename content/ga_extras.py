# -*- coding: utf-8 -*-
"""
Support data for Section 3 (General Anesthesia and Sedation): original inline
SVG schematics, flashcards, classification presets, comparison pairs and
cheat-sheet rows. Imported by diagrams_data.py, interactive_data.py and
cheat_sheet.py. No textbook images, no Unicode emojis.
"""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_extras import _svg, _fc, _flow, _t, _b, _line, _GRN, _BLU, _AMB, _RED, _SLT

GA_SCHEMATICS = {}
GA_FLASHCARDS = {}
GA_PRESETS = {}
GA_COMPARISONS = []
GA_CHEAT_KEY_POINTS = []
GA_CHEAT_SECTIONS = {}


def _add(tid, svg, cards, preset_title, types):
    GA_SCHEMATICS[tid] = svg
    GA_FLASHCARDS[tid] = _fc(cards)
    GA_PRESETS[tid] = {
        "title": preset_title,
        "types": [{"name": n, "badge": b, "hemodynamics": h, "summary": s} for n, b, h, s in types],
    }


def _title(s):
    return _t(14, 18, s, 11, "#0f172a", weight="bold")


# Chapter files are loaded below, in textbook order.
import content.ga_ch10_extras  # noqa: E402,F401
import content.ga_ch11_extras  # noqa: E402,F401
import content.ga_ch12_extras  # noqa: E402,F401
import content.ga_ch13_extras  # noqa: E402,F401
import content.ga_ch14_extras  # noqa: E402,F401
import content.ga_ch15_extras  # noqa: E402,F401
import content.ga_ch16_extras  # noqa: E402,F401
import content.ga_ch17_extras  # noqa: E402,F401
