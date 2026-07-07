# Multi-Agent Simulation Lab

A foundation for XMPP-backed multi-agent simulations. This project provides a frontend visualization layer and a framework for agent communication.

## Quick Start
1.  Open `frontend/simulation.html` or `frontend/platformer-agents.html` in a modern web browser.
2.  Observe agents interacting in the sandbox.
3.  Use the "Send Mock Message" button on a selected agent to simulate XMPP communication.

## Project Structure
- `frontend/`: HTML and JS modules for the visual simulation.
- `agents/`: Backend agent logic (SPADE/Python placeholders).
- `xmpp/`: XMPP server configuration (ejabberd placeholders).
- `docs/`: Detailed architecture and design documentation.
- `scenarios/`: Configuration files for different simulation runs.

## Key Features
- **Dual Views**: Top-down sandbox and side-scrolling platformer.
- **XMPP Ready**: Frontend logic is structured to easily swap mock communication with real XMPP.
- **Agent Models**: Extensible agent classes with traits, moods, and relationship tracking.

## Architecture
See [docs/architecture.md](docs/architecture.md) for a detailed breakdown of how the frontend, XMPP server, and backend agents work together.
