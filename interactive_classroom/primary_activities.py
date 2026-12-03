import json
from pathlib import Path

_contract = json.loads(Path(__file__).with_name("primary_curriculum.json").read_text(encoding="utf-8"))
PRIMARY_ACTIVITIES = _contract["activities"]
PRIMARY_RULES = _contract["rules"]
