import json
from pathlib import Path

_contract = json.loads(Path(__file__).with_name("annual_curriculum.json").read_text(encoding="utf-8"))
ANNUAL_ACTIVITIES = _contract["activities"]
ANNUAL_RULES = _contract["rules"]
