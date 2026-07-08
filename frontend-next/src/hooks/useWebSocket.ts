"use client";

import { useEffect, useRef, useState, useCallback } from 'react';

export interface Agent {
  id: number;
  name: string;
  x: number;
  y: number;
  health: number;
  energy: number;
  trait: string;
  mood: number;
}

export interface WorldState {
  width: number;
  height: number;
  day_cycle: number;
}

export interface Message {
  timestamp: string;
  type: string;
  from: string;
  to: string;
  payload: any;
}

export function useWebSocket(url: string) {
  const [agents, setAgents] = useState<Agent[]>([]);
  const [world, setWorld] = useState<WorldState | null>(null);
  const [events, setEvents] = useState<Message[]>([]);
  const ws = useRef<WebSocket | null>(null);

  useEffect(() => {
    ws.current = new WebSocket(url);

    ws.current.onmessage = (event) => {
      const data: Message = JSON.parse(event.data);
      if (data.type === 'world.tick') {
        setAgents(data.payload.agents);
        setWorld(data.payload.world);
      } else {
        setEvents((prev) => {
          // Check if event already exists (to prevent duplicates during initial load)
          if (prev.some(e => e.timestamp === data.timestamp && e.from === data.from && JSON.stringify(e.payload) === JSON.stringify(data.payload))) {
            return prev;
          }
          return [data, ...prev].slice(0, 50);
        });
      }
    };

    return () => {
      ws.current?.close();
    };
  }, [url]);

  const sendAction = useCallback((agentId: number, action: string) => {
    ws.current?.send(JSON.stringify({
      type: 'agent.action',
      payload: { agent_id: agentId, action }
    }));
  }, []);

  const sendChat = useCallback((from: string, to: string, text: string) => {
    ws.current?.send(JSON.stringify({
      type: 'chat',
      from,
      to,
      payload: { text }
    }));
  }, []);

  return { agents, world, events, sendAction, sendChat };
}
