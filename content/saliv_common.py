# -*- coding: utf-8 -*-
"""Shared topic builder for Section 10 (Salivary Gland Disorders) modules."""
import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from content.trauma_ch29_principles import _likely

CATEGORY = "Salivary Gland Disorders"


def _topic(tid, title, reading, key_points, pearl, likely, sections, comparisons, must_draw, viva):
    """Build one chapter dict in the portal's module structure."""
    secs = [{"title": "1. Likely Exam Questions (Predicted)", "content": _likely(*likely)}]
    secs += [{"title": f"{i}. {h}", "content": c} for i, (h, c) in enumerate(sections, 2)]
    secs.append({
        "title": "Must-Draw Diagram",
        "content": "Draw in exam: " + must_draw + " View the interactive vector diagram in the **Diagrams & Spotters** tab.",
    })
    return {
        "id": tid,
        "title": title,
        "badge": "15-Mark Essay Model",
        "category": CATEGORY,
        "reading_time": reading,
        "key_points": key_points,
        "clinical_pearl": pearl,
        "sections": secs,
        "comparisons": [{"title": t, "headers": h, "rows": r} for t, h, r in comparisons],
        "must_draw": must_draw,
        "viva_questions": [f"{q} (Answer: {a})" for q, a in viva],
    }
