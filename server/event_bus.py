import asyncio
import json
from datetime import datetime
from typing import List, Dict, Any

class EventBus:
    def __init__(self, history_file: str = "simulation_events.jsonl"):
        self.subscribers = set()
        self.history_file = history_file
        self.history = self._load_history()

    def _load_history(self) -> List[Dict[str, Any]]:
        history = []
        try:
            with open(self.history_file, 'r') as f:
                for line in f:
                    if line.strip():
                        history.append(json.loads(line))
        except FileNotFoundError:
            pass
        return history[-100:]  # Keep last 100 events

    def subscribe(self, websocket):
        self.subscribers.add(websocket)

    def unsubscribe(self, websocket):
        if websocket in self.subscribers:
            self.subscribers.remove(websocket)

    async def broadcast(self, event_type: str, sender: str, to: str, payload: Dict[str, Any], save: bool = True):
        message = {
            "timestamp": datetime.now().isoformat(),
            "type": event_type,
            "from": sender,
            "to": to,
            "payload": payload
        }
        
        if save and event_type != "world.tick":
            self.history.append(message)
            self.history = self.history[-100:]
            with open(self.history_file, 'a') as f:
                f.write(json.dumps(message) + "\n")

        if not self.subscribers:
            return
            
        disconnected = []
        for ws in list(self.subscribers):
            try:
                await ws.send_text(json.dumps(message))
            except Exception:
                disconnected.append(ws)
        
        for ws in disconnected:
            self.unsubscribe(ws)

event_bus = EventBus()
