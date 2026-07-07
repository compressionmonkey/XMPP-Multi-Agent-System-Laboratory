# Implementation Plan - XMPP-Backed Multi-Agent Simulation Lab

This document outlines the steps to refactor the standalone HTML demos into a structured multi-agent simulation framework.

## Phase 1: Project Structure & Scaffolding
- [x] Create directory hierarchy:
  - `frontend/js/`, `frontend/assets/`
  - `agents/common/`
  - `xmpp/`
  - `docs/`
  - `scenarios/`
- [x] Create backend placeholder files (`run_agents.py`, `ejabberd.yml`, etc.)
- [x] Initialize `PLAN.md` (this file) and `README.md`.

## Phase 2: Shared Frontend Logic Extraction
- [x] Extract `Agent` base logic into `frontend/js/agent-model.js`.
- [x] Create `frontend/js/event-log.js` for consistent UI messaging.
- [x] Implement `frontend/js/xmpp-client.js` as a mock/placeholder for future XMPP integration.
- [x] Define shared message structures in `frontend/js/message-types.js`.

## Phase 3: Refactoring Demos
- [x] Move and refactor `simulation.html` -> `frontend/simulation.html`.
- [x] Move and refactor `platformer-agents.html` -> `frontend/platformer-agents.html`.
- [x] Ensure both demos are functional and use the shared modules.

## Phase 4: Mock Communication Layer
- [x] Implement a simple "Mock Server" in `xmpp-client.js` that allows agents in the browser to "send" and "receive" messages.
- [x] Add a UI element to trigger mock messages (e.g., a "Ping" button for selected agents).

## Phase 5: Documentation & Final Polish
- [x] Complete `docs/architecture.md` with ASCII diagrams.
- [x] Final verification of all project requirements.
