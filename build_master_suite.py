# -*- coding: utf-8 -*-
"""Builds the Oral Surgery portal: python build_master_suite.py

This file holds only what is particular to the subject. Everything else is made by portal-core,
which is edited in the bds-vault repository.
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [BASE, os.path.join(BASE, "portal-core")]

from content.diagrams_data import FLASHCARDS, generate_svg_schematic
from content.interactive_data import CLASSIFICATION_PRESETS, EXAM_RUBRIC_CRITERIA, SPOTTER_HOTSPOTS
from content.simple_words import ANALOGIES
from portal_build import Portal, load_topics

# The content files, in the order the topics appear
TOPIC_FILES = """
    prin_ch01_introduction prin_ch02_diagnosis prin_ch03_compromised prin_ch04_armamentarium prin_ch05_suturing prin_ch06_asepsis prin_ch07_infection
    prin_ch08_antimicrobials la_local_anesthesia ga_ch10_introduction ga_ch11_evaluation ga_ch12_premedication ga_ch13_equipment ga_ch14_pharmacology
    ga_ch15_sedation ga_ch16_dental_chair ga_ch17_intubation exo_exodontia exo_minor_surgery exo_impacted_teeth exo_surgical_endodontics
    tmj_ch22_afflictions tmj_ch23_ankylosis tmj_ch24_mpds orthog_ch25_planning orthog_ch26_orthodontics orthog_ch27_osteotomies
    orthog_ch28_distraction trauma_ch29_principles trauma_ch30_skeleton trauma_ch31_midface trauma_ch32_treatment trauma_ch33_mandible_classification
    trauma_ch34_management trauma_ch35_condyle prepros_ch36_preprosthetic cyst_ch37_cysts cyst_ch38_tumors saliv_ch39_diseases cleft_ch40_management
    sinus_ch41 inf_ch42_infections inf_ch43_osteomyelitis neuro_ch44_trigeminal neuro_ch45_sensory neuro_ch46_facial onc_ch47_premalignant
    onc_ch48_cancer impl_ch49_implants emerg_ch50_hemorrhage emerg_ch51_emergencies emerg_ch52_cpr adv_ch53_advances cheat_sheet
""".split()

# Read aloud in full by the Voice Walk
SPEECH = {
   
}

if __name__ == "__main__":
    Portal("omfs", BASE).build(
        load_topics(TOPIC_FILES), "Oral Surgery", EXAM_RUBRIC_CRITERIA,
        analogies={key: {"analogy": words} for key, words in ANALOGIES.items()}, flashcards=FLASHCARDS, presets=CLASSIFICATION_PRESETS, diagram=generate_svg_schematic,
        spotters=SPOTTER_HOTSPOTS, speech=SPEECH.items(),
    )
