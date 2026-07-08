# Multi-Agent Simulation Lab (Hybrid)

A server-backed multi-agent simulation system with real-time synchronization across Browser and CLI views.

## Quick Start

### 1. Start the Backend Server
```bash
# Install dependencies
pip install fastapi uvicorn websockets requests

# Start the server
python -m server.app
```

### 2. Start the Frontend
```bash
cd frontend-next
npm install
npm run dev
```
Visit `http://localhost:3000` to switch between `/simulation` and `/platformer`.

### 3. Start the CLI REPL
```bash
python cli/repl.py
```
Use `/help` to see available commands for real-time control.

## Project Structure
- `server/`: Python FastAPI backend (Simulation Engine + WebSocket Hub).
- `frontend-next/`: Next.js web interface with shared WebSocket state.
- `cli/`: Python REPL for terminal-based operator control.
- `shared/`: Shared models and communication logic.
- `docs/`: Detailed [architecture](docs/architecture.md) documentation.

## Key Features
- **Dual Views**: Top-down sandbox and side-scrolling platformer, both synced to the same live world.
- **Real-time Sync**: WebSockets ensure that actions in the CLI reflect instantly in the browser views.
- **Shared Backend**: A single source of truth for agent positions, health, and events.
- **Operator Console**: A powerful CLI to inspect agents, watch events, and trigger manual actions.

## Documentation
- [Architecture Overview](docs/architecture.md)
- [Evolution Plan](PLAN.md)
