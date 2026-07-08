import asyncio
import random
import time
from typing import List, Dict, Any
from .event_bus import event_bus

class Simulation:
    def __init__(self):
        self.agents = [
            {"id": 1, "name": "Alice", "x": 100, "y": 100, "health": 100, "energy": 100, "trait": "friendly", "mood": 80, "target_x": 100, "target_y": 100},
            {"id": 2, "name": "Bob", "x": 200, "y": 200, "health": 100, "energy": 100, "trait": "grumpy", "mood": 40, "target_x": 200, "target_y": 200},
            {"id": 3, "name": "Charlie", "x": 300, "y": 150, "health": 100, "energy": 100, "trait": "curious", "mood": 60, "target_x": 300, "target_y": 150},
        ]
        self.world = {"width": 800, "height": 600, "day_cycle": 0}
        self.running = False
        self.tick_rate = 0.1  # 10 Hz
        self.last_regen_time = time.time()

    async def start(self):
        self.running = True
        asyncio.create_task(self.run_loop())

    async def run_loop(self):
        frame = 0
        while self.running:
            frame += 1
            self.update_physics()
            self.world["day_cycle"] = (frame % 1000) / 1000.0

            # Health Regeneration every 5 seconds
            current_time = time.time()
            if current_time - self.last_regen_time > 5.0:
                for agent in self.agents:
                    agent["health"] = min(100, agent["health"] + 3)
                self.last_regen_time = current_time
            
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
        if not agent:
            return

        payload = {"action": action}
        
        # Parse action types
        if action.startswith("be friends"):
            if agent["energy"] >= 5:
                agent["energy"] -= 5
                agent["health"] = min(100, agent["health"] + 5)
                payload["result"] = "increased life"
        
        elif action.startswith("fight"):
            if agent["energy"] >= 5:
                agent["energy"] -= 5
                # Try to extract target ID from action string like "fight 2"
                parts = action.split()
                target_id = None
                if len(parts) > 1:
                    try:
                        target_id = int(parts[1])
                    except ValueError:
                        pass
                
                if target_id:
                    target = next((a for a in self.agents if a["id"] == target_id), None)
                    if target:
                        target["health"] = max(0, target["health"] - 5)
                        payload["target_id"] = target_id
                        payload["result"] = f"damaged agent {target_id}"
        
        elif action == "do not react":
            agent["energy"] = min(100, agent["energy"] + 5)
            payload["result"] = "regained energy"

        elif action.startswith("move"):
            # Handle move action
            pass

        await event_bus.broadcast("agent.action", str(agent_id), "world", payload)

simulation = Simulation()
