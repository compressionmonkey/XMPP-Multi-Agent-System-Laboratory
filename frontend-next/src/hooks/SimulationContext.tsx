"use client";

import React, { createContext, useContext, ReactNode } from 'react';
import { useWebSocket, Agent, WorldState, Message } from '@/hooks/useWebSocket';

interface SimulationContextType {
  agents: Agent[];
  world: WorldState | null;
  events: Message[];
  sendAction: (agentId: number, action: string) => void;
  sendChat: (from: string, to: string, text: string) => void;
}

const SimulationContext = createContext<SimulationContextType | undefined>(undefined);

export function SimulationProvider({ children }: { children: ReactNode }) {
  // Use a constant URL or environment variable
  const sim = useWebSocket('ws://localhost:8000/ws');

  return (
    <SimulationContext.Provider value={sim}>
      {children}
    </SimulationContext.Provider>
  );
}

export function useSimulation() {
  const context = useContext(SimulationContext);
  if (context === undefined) {
    throw new Error('useSimulation must be used within a SimulationProvider');
  }
  return context;
}
