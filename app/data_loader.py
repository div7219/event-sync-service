import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def load_data(filename):
    with open(BASE_DIR / "data" / filename, "r") as f:
        return json.load(f)

# TODO: handle file not found properly later
crm_events = load_data("crm_events.json")
calendar_events = load_data("calendar_events.json")
