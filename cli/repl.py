import os
import sys
import time
import json
import asyncio
import threading
import websockets
from websockets.protocol import State
import requests
import random

# Add parent directory to path to allow importing from shared
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class REPL:
    def __init__(self):
        self.selected_agent = None
        self.selected_agent_id = None
        self.running = True
        self.ws_url = "ws://localhost:8000/ws"
        self.api_url = "http://localhost:8000"
        self.agents_data = []
        self.event_queue = asyncio.Queue()
        self.loop = None
        self.ws = None
        self.auto_mode = False
        self.auto_task = None
        
        self.commands = {
            "/help": self.cmd_help,
            "/agents": self.cmd_agents,
            "/select": self.cmd_select,
            "/chat": self.cmd_chat,
            "/action": self.cmd_action,
            "/self-auto": self.cmd_self_auto,
            "/watch": self.cmd_watch,
            "/status": self.cmd_status,
            "/clear": self.cmd_clear,
            "/exit": self.cmd_exit,
            "/quit": self.cmd_exit
        }

    def print_banner(self):
        print("\033[93m" + "="*50)
        print("   AGENTLAB OPERATOR CONSOLE v2.0 (WebSocket)")
        print("   Type /help for available commands")
        print("="*50 + "\033[0m")

    def get_prompt(self):
        agent_part = f"[{self.selected_agent}]" if self.selected_agent else ""
        return f"\033[92magentlab{agent_part}>\033[0m "

    async def ws_listener(self):
        try:
            async with websockets.connect(self.ws_url) as websocket:
                self.ws = websocket
                while self.running:
                    message = await websocket.recv()
                    data = json.loads(message)
                    if data.get("type") == "world.tick":
                        self.agents_data = data["payload"]["agents"]
                    await self.event_queue.put(data)
        except Exception as e:
            print(f"\n\033[91mConnection error: {e}\033[0m")
            self.running = False

    def start_ws(self):
        self.loop = asyncio.new_event_loop()
        threading.Thread(target=self.loop.run_until_complete, args=(self.ws_listener(),), daemon=True).start()

    def run(self):
        self.print_banner()
        self.start_ws()
        
        # Give a moment to connect
        time.sleep(1)
        
        while self.running:
            try:
                user_input = input(self.get_prompt()).strip()
                if not user_input:
                    continue
                
                parts = user_input.split()
                cmd = parts[0].lower()
                args = parts[1:]

                if cmd in self.commands:
                    self.commands[cmd](args)
                elif cmd.startswith("/"):
                    print(f"\033[91mUnknown command: {cmd}\033[0m")
                else:
                    print(f"Type /help for commands.")

            except KeyboardInterrupt:
                print("\nUse /exit to quit.")
            except EOFError:
                break
            except Exception as e:
                print(f"\033[91mError: {e}\033[0m")

    def cmd_help(self, args):
        print("\nAvailable Commands:")
        print("  /agents                - List all agents and their status")
        print("  /select <agent_id/name> - Set the current active agent")
        print("  /chat <to> <message>   - Send a message from selected agent")
        print("  /action <act>          - Trigger an action for selected agent")
        print("  /self-auto             - Toggle autonomous mode for selected agent")
        print("  /watch                 - Stream live events from the server")
        print("  /status                - Check server connection status")
        print("  /clear                 - Clear the terminal screen")
        print("  /exit, /quit           - Exit the session\n")

    def cmd_agents(self, args):
        try:
            resp = requests.get(f"{self.api_url}/state")
            state = resp.json()
            agents = state.get("agents", [])
            self.agents_data = agents
        except:
            agents = self.agents_data

        if not agents:
            print("No agents found or server unreachable.")
            return
        
        print(f"\n{'ID':<5} {'Name':<12} {'Trait':<12} {'Mood':<8} {'Health':<8} {'Energy':<8}")
        print("-" * 65)
        for a in agents:
            health = f"{a.get('health', 0)}%"
            energy = f"{a.get('energy', 0)}%"
            row = f"{a.get('id'):<5} {a.get('name'):<12} {a.get('trait'):<12} {a.get('mood'):<8} {health:<8} {energy:<8}"
            if str(a.get('id')) == str(self.selected_agent_id):
                print("\033[92m" + row + " (selected)\033[0m")
            else:
                print(row)
        print()

    def cmd_select(self, args):
        if not args:
            self.selected_agent = None
            self.selected_agent_id = None
            print("Selection cleared.")
            return
        
        target = args[0]
        found = False
        for a in self.agents_data:
            if str(a.get("id")) == target or a.get("name").lower() == target.lower():
                self.selected_agent = a.get("name")
                self.selected_agent_id = a.get("id")
                print(f"Selected agent: \033[92m{self.selected_agent}\033[0m (ID: {self.selected_agent_id})")
                found = True
                break
        
        if not found:
            print(f"\033[91mAgent '{target}' not found. Try /agents to see list.\033[0m")

    def cmd_chat(self, args):
        if not self.selected_agent:
            print("\033[91mError: No agent selected. Use /select first.\033[0m")
            return
        if len(args) < 2:
            print("Usage: /chat <to> <message>")
            return

        to = args[0]
        message = " ".join(args[1:])
        
        payload = {
            "type": "chat",
            "from": self.selected_agent,
            "to": to,
            "payload": {"text": message}
        }
        asyncio.run_coroutine_threadsafe(self.ws.send(json.dumps(payload)), self.loop)
        print(f"\033[90m[Chat] {self.selected_agent} -> {to}: {message}\033[0m")

    def cmd_action(self, args):
        if not self.selected_agent_id:
            print("\033[91mError: No agent selected. Use /select first.\033[0m")
            return
        if len(args) < 1:
            print("Usage: /action <action> [target_id]")
            return

        action_type = args[0].lower()
        full_action = " ".join(args)
        
        payload = {
            "type": "agent.action",
            "payload": {
                "agent_id": self.selected_agent_id,
                "action": full_action
            }
        }
        
        asyncio.run_coroutine_threadsafe(self.ws.send(json.dumps(payload)), self.loop)
        print(f"\033[90m[Action] Agent {self.selected_agent_id} performs: {full_action}\033[0m")

    def cmd_self_auto(self, args):
        if not self.selected_agent_id:
            print("\033[91mError: No agent selected. Use /select first.\033[0m")
            return
        
        self.auto_mode = not self.auto_mode
        status = "\033[92mENABLED\033[0m" if self.auto_mode else "\033[91mDISABLED\033[0m"
        print(f"Autonomous mode for Agent {self.selected_agent_id} ({self.selected_agent}): {status}")
        
        if self.auto_mode:
            # Start the auto-loop in the background thread's loop
            self.auto_task = asyncio.run_coroutine_threadsafe(self.auto_logic_loop(), self.loop)
        else:
            if self.auto_task:
                self.auto_task.cancel()
                self.auto_task = None

    async def auto_logic_loop(self):
        actions = ["be friends", "fight", "do not react"]
        while self.auto_mode:
            try:
                await asyncio.sleep(3)
                if not self.auto_mode: break
                
                action = random.choice(actions)
                target_id = None
                
                if action == "fight":
                    # Pick a random other agent
                    other_agents = [a for a in self.agents_data if a.get("id") != self.selected_agent_id]
                    if other_agents:
                        target = random.choice(other_agents)
                        target_id = target.get("id")
                        action = f"fight {target_id}"
                    else:
                        action = "do not react"
                
                payload = {
                    "type": "agent.action",
                    "payload": {
                        "agent_id": self.selected_agent_id,
                        "action": action
                    }
                }
                
                if self.ws and self.ws.state == State.OPEN:
                    await self.ws.send(json.dumps(payload))
                    # We can't easily print to the main REPL prompt here without messing up formatting,
                    # but we can send it. The event log/watch will show it.
            except Exception as e:
                print(f"Auto-mode error: {e}")
                break

    def cmd_watch(self, args):
        print("\033[94mWatching events... (Press Ctrl+C to stop)\033[0m")
        try:
            while True:
                # This is a bit tricky with the queue and thread, but for a simple watch:
                if not self.event_queue.empty():
                    ev = self.event_queue.get_nowait()
                    if ev.get("type") == "world.tick":
                        continue # Skip ticks in watch mode usually
                    
                    ts = ev.get('timestamp', '').split('T')[-1][:8]
                    etype = ev.get('type')
                    sender = ev.get('from')
                    to = ev.get('to')
                    payload = ev.get('payload', {})
                    
                    if etype == "chat":
                        print(f"[{ts}] \033[96m{sender} -> {to}:\033[0m {payload.get('text')}")
                    elif etype == "agent.action":
                        print(f"[{ts}] \033[93mAgent {sender}\033[0m performs \033[95m{payload.get('action')}\033[0m")
                    else:
                        print(f"[{ts}] {etype}: {sender} {payload}")
                time.sleep(0.1)
        except KeyboardInterrupt:
            print("\n\033[94mStopped watching.\033[0m")

    def cmd_status(self, args):
        status = "CONNECTED" if self.ws and self.ws.state == State.OPEN else "DISCONNECTED"
        color = "\033[92m" if status == "CONNECTED" else "\033[91m"
        print(f"Server Status: {color}{status}\033[0m")
        print(f"Endpoint: {self.ws_url}")
        
        if self.selected_agent_id:
            # Find selected agent in data
            agent = next((a for a in self.agents_data if str(a.get('id')) == str(self.selected_agent_id)), None)
            if agent:
                print(f"\n--- Selected Agent: {agent.get('name')} (ID: {agent.get('id')}) ---")
                print(f"Health: {agent.get('health', 0)}%")
                print(f"Energy: {agent.get('energy', 0)}%")
                print(f"Trait:  {agent.get('trait')}")
                print(f"Mood:   {agent.get('mood')}")
                print(f"Pos:    ({agent.get('x'):.1f}, {agent.get('y'):.1f})")
                auto_status = "ENABLED" if self.auto_mode else "DISABLED"
                print(f"Auto:   {auto_status}")
        else:
            print("\nNo agent selected. Use /agents to see all agent stats.")

    def cmd_clear(self, args):
        os.system('cls' if os.name == 'nt' else 'clear')

    def cmd_exit(self, args):
        self.running = False
        print("Exiting...")
        sys.exit(0)

if __name__ == "__main__":
    repl = REPL()
    repl.run()
