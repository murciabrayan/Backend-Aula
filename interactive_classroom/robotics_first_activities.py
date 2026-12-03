"""Published activity definitions for first-grade Robotics."""

import json
from pathlib import Path


with Path(__file__).with_name('robotics_first_curriculum.json').open(encoding='utf-8') as manifest:
    curriculum = json.load(manifest)

ROBOTICS_FIRST_ACTIVITIES = curriculum['activities']
ROBOTICS_FIRST_RULES = curriculum['rules']
