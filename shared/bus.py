import json
import os
from datetime import datetime

class EventBus:
    def __init__(self, filename="simulation_events.jsonl"):
        self.filename = filename

    def emit(self, event_type, sender, to, payload):
        event = {
            "timestamp": datetime.now().isoformat(),
            "type": event_type,
            "from": sender,
            "to": to,
            "payload": payload
        }
        with open(self.filename, "a") as f:
            f.write(json.dumps(event) + "\n")

    def get_events(self):
        if not os.path.exists(self.filename):
            return []
        events = []
        with open(self.filename, "r") as f:
            for line in f:
                if line.strip():
                    events.append(json.loads(line))
        return events

class StateStore:
    def __init__(self, filename="simulation_state.json"):
        self.filename = filename

    def save_state(self, agents, world_info=None):
        state = {
            "agents": agents,
            "world": world_info or {},
            "last_updated": datetime.now().isoformat()
        }
        with open(self.filename, "w") as f:
            json.dump(state, f, indent=2)

    def load_state(self):
        if not os.path.exists(self.filename):
            return {"agents": [], "world": {}}
        with open(self.filename, "r") as f:
            return json.load(f)
