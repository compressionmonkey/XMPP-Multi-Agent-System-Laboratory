# Architecture: Server-Backed Dual-View Simulation

This document describes the evolved architecture of the simulation system.

## Overview
The system has been transformed from a file-based simulation into a real-time, server-backed architecture. It features a centralized simulation engine and multiple views (two browser-based visualizations and one CLI operator console).

## Components

### 1. Backend Server (Python/FastAPI)
The server acts as the **Source of Truth**.
- **Location**: `/server`
- **Simulation Engine**: Runs the physics loop and agent logic at 10Hz.
- **WebSocket Hub**: Manages client connections and broadcasts real-time state updates and events.
- **State Store**: Maintains agent positions, health, traits, and world properties in memory.

### 2. Browser Frontend (Next.js)
The web interface provides two distinct visualizations of the same world.
- **Location**: `/frontend-next`
- **Routing**: Handles `/simulation` (Top-down) and `/platformer` (Side-scroller).
- **Shared State**: Uses a persistent WebSocket connection maintained via React Context at the root layout level. This ensures that switching views does not interrupt the simulation stream.
- **Rendering**: Uses HTML5 Canvas for high-performance pixel-art style rendering.

### 3. CLI Operator Console (Python)
An interactive REPL for monitoring and controlling the simulation.
- **Location**: `/cli`
- **Real-time Monitoring**: Connects to the server via WebSockets to stream events.
- **Remote Control**: Allows triggering agent actions and sending messages that instantly reflect in the browser views.

## Data Model

### Shared Events
The system uses a standardized event model for all communication:
- `world.tick`: Full state synchronization (agents + world properties).
- `chat`: Message exchange between agents.
- `agent.action`: Manual actions triggered by the operator or UI.

### Agent Structure
```json
{
  "id": 1,
  "name": "Alice",
  "x": 100,
  "y": 100,
  "health": 100,
  "trait": "friendly",
  "mood": 80
}
```

## Communication Flow
1. **Server** ticks the world -> Broadcasts `world.tick` to all WebSockets.
2. **CLI** sends `/action 1 dance` -> Server receives `agent.action` -> Server updates state -> Broadcasts `agent.action` event.
3. **Browser Views** receive event -> Update local visuals and logs.
4. **Browser Routing** -> User clicks "Platformer" -> Next.js changes route, but `SimulationContext` preserves the WebSocket connection.
