# Multi-Agent Simulation Lab: Architecture

## Overview
This project is a foundation for a multi-agent simulation system where each visible entity in the frontend corresponds to a networked agent identity. Communication between agents is mediated by the XMPP protocol.

## System Architecture

```ascii
+-------------------------------------------------+
|                  Web Browser                    |
|  +-------------------------------------------+  |
|  |             Frontend Layer                |  |
|  |  (simulation.html / platformer.html)      |  |
|  +---------------------+---------------------+  |
|                        ^                        |
|                        | (WebSockets / BOSH)    |
|                        v                        |
|  +---------------------+---------------------+  |
|  |              XMPP Server                  |  |
|  |              (ejabberd)                   |  |
|  +---------------------+---------------------+  |
|                        ^                        |
|                        | (XMPP Protocol)        |
|                        v                        |
|  +---------------------+---------------------+  |
|  |           Backend Agent Runtime           |  |
|  |           (SPADE / Python)                |  |
|  +-------------------------------------------+  |
+-------------------------------------------------+
```

### Components

1.  **Frontend Layer**:
    *   Visualizes agent movement and interactions.
    *   Displays real-time communication logs and agent states.
    *   Uses `xmpp-client.js` to connect to the XMPP server.

2.  **XMPP Server (ejabberd)**:
    *   Handles message routing, presence updates, and agent discovery.
    *   Provides a standard interface for both frontend and backend agents.

3.  **Backend Agent Runtime (SPADE)**:
    *   Hosts "brain" agents that perform complex reasoning.
    *   Coordinates simulation scenarios.
    *   Observes world state and interacts via XMPP.

## Visible Agents vs. Real Identities
In this simulation, every agent on screen has a unique **JID (Jabber ID)**. 
- Example: `agent_001@localhost`
- When an agent "talks" in the simulation, it sends an XMPP message.
- Other agents (both in browser and backend) can subscribe to its presence to know if it's "online".

## Current Status: Mock Mode
Currently, the system uses a **Mock XMPP Client**. This allows for frontend development and demonstration without requiring a running ejabberd server. The mock client simulates message passing using browser events.
