# Simulation Evolution Plan (Hybrid Architecture)

## 1. Analysis of Current Setup
The current setup uses static HTML files and a Python CLI that communicate via shared JSON/JSONL files (`simulation_state.json` and `simulation_events.jsonl`). 

- **Pros**: Simple, zero-dependency for files.
- **Cons**: No real-time synchronization between browser tabs, file locking issues, and fragmented simulation logic.

### The Decision: Hybrid Python + Next.js
To support a "live" shared world with dual-view routing and real-time synchronization, we will use:
- **Python (FastAPI)**: For the backend simulation engine and state management. Python is ideal for AI-driven agent logic and matches the existing CLI ecosystem.
- **Next.js**: For the Browser UI. It handles routing (`/simulation`, `/platformer-agents`) and persistent state across views much better than static HTML.

## 2. Proposed Architecture

### Directory Structure
```text
project-root/
├── PLAN.md
├── server/
│   ├── app.py          # FastAPI application, WebSocket handling
│   ├── simulation.py   # Core simulation loop and state management
│   └── event_bus.py    # Event distribution
├── frontend-next/      # Next.js Application
│   ├── app/
│   │   ├── simulation/    # Top-down view route
│   │   ├── platformer/    # Platformer view route
│   │   └── layout.tsx     # Shared nav and WS connection logic
│   └── hooks/             # useWebSocket hook for state sync
├── cli/
│   └── repl.py         # Updated to connect to server via WebSocket
└── shared/
    └── event_types.py  # Shared event constants
```

## 3. Implementation Strategy

### Phase 1: The Python Server (Source of Truth)
- Implement a FastAPI server.
- The server will maintain the `agents` list and `world` state in memory.
- A background task will "tick" the simulation (updating positions, health, etc.).
- Broadcast `world.tick` and agent events to all connected clients (Browser & CLI).

### Phase 2: Next.js Frontend
- Initialize Next.js in `frontend-next/`.
- Port the Canvas rendering logic from `simulation.html` and `platformer-agents.html` into React components.
- Implement a central WebSocket provider in the Root Layout to ensure the connection stays alive while switching routes.

### Phase 3: Enhanced CLI
- Modify `cli/repl.py` to use `websockets` or `httpx` for real-time communication.
- Implement `/connect`, `/watch`, `/agents`, and `/action` by communicating with the FastAPI server.

### Phase 4: Shared Event Model
Define structured events:
- `agent.moved`: `{id, x, y}`
- `agent.spoke`: `{id, text, to}`
- `agent.attacked`: `{id, target_id, damage}`
- `world.tick`: Full state update.

## 4. Verification Plan
- Start server.
- Open `/simulation` and `/platformer` in two browser tabs.
- Open CLI and run `/watch`.
- Move an agent via CLI action and verify it reflects in BOTH browser views and CLI log instantly.
