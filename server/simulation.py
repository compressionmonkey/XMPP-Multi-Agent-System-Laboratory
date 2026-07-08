import asyncio
import random
import time
from typing import List, Dict, Any
from .event_bus import event_bus

class Simulation:
    def __init__(self):
        self.agents = [
            {"id": 1, "name": "Alice", "x": 100, "y": 100, "health": 100, "trait": "friendly", "mood": 80, "target_x": 100, "target_y": 100},
            {"id": 2, "name": "Bob", "x": 200, "y": 200, "health": 100, "trait": "grumpy", "mood": 40, "target_x": 200, "target_y": 200},
            {"id": 3, "name": "Charlie", "x": 300, "y": 150, "health": 100, "trait": "curious", "mood": 60, "target_x": 300, "target_y": 150},
        ]
        self.world = {"width": 800, "height": 600, "day_cycle": 0}
        self.running = False
        self.tick_rate = 0.1  # 10 Hz

    async def start(self):
        self.running = True
        asyncio.create_task(self.run_loop())

    async def run_loop(self):
        frame = 0
        while self.running:
            frame += 1
            self.update_physics()
            self.world["day_cycle"] = (frame % 1000) / 1000.0
            
            # Broadcast state
            await event_bus.broadcast("world.tick", "server", "all", {
                "agents": self.agents,
                "world": self.world
            })
            
            await asyncio.sleep(self.tick_rate)

    def update_physics(self):
        for agent in self.agents:
            # Simple wandering logic
            if abs(agent["x"] - agent["target_x"]) < 5 and abs(agent["y"] - agent["target_y"]) < 5:
                agent["target_x"] = random.randint(50, self.world["width"] - 50)
                agent["target_y"] = random.randint(50, self.world["height"] - 50)
            
            # Move towards target
            dx = agent["target_x"] - agent["x"]
            dy = agent["target_y"] - agent["y"]
            dist = (dx**2 + dy**2)**0.5
            if dist > 0:
                agent["x"] += (dx/dist) * 2
                agent["y"] += (dy/dist) * 2

    def get_state(self):
        return {"agents": self.agents, "world": self.world}

    async def handle_action(self, agent_id: int, action: str):
        agent = next((a for a in self.agents if a["id"] == agent_id), None)
        if agent:
            if action.startswith("move"):
                # Handle move action
                pass
            await event_bus.broadcast("agent.action", str(agent_id), "world", {"action": action})

simulation = Simulation()
