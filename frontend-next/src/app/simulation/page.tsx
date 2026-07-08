"use client";

import { useRef, useEffect } from 'react';
import { useSimulation } from '@/hooks/SimulationContext';

export default function SimulationPage() {
  const { agents, world, events } = useSimulation();
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas || !world) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Draw background
    ctx.fillStyle = '#1a331a';
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Draw Agents
    agents.forEach((agent) => {
      ctx.fillStyle = agent.trait === 'grumpy' ? '#e94560' : '#4ecca3';
      ctx.beginPath();
      ctx.arc(agent.x, agent.y, 10, 0, Math.PI * 2);
      ctx.fill();
      
      ctx.fillStyle = 'white';
      ctx.font = '12px Courier New';
      ctx.fillText(agent.name, agent.x - 20, agent.y - 15);
    });

    // Night overlay based on day_cycle
    const opacity = (Math.sin(world.day_cycle * Math.PI * 2) + 1) / 4;
    ctx.fillStyle = `rgba(0, 0, 50, ${opacity})`;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

  }, [agents, world]);

  return (
    <div className="flex gap-4 h-[calc(100vh-120px)]">
      <div className="flex-1 bg-black rounded-lg overflow-hidden border border-zinc-800 relative">
        <canvas
          ref={canvasRef}
          width={world?.width || 800}
          height={world?.height || 600}
          className="w-full h-full object-contain"
        />
        <div className="absolute top-4 left-4 bg-black/50 p-2 rounded text-xs font-mono">
          Day Cycle: {world?.day_cycle.toFixed(2)}
        </div>
      </div>
      
      <div className="w-80 flex flex-col gap-4">
        <div className="bg-zinc-900 border border-zinc-800 rounded-lg p-4 flex-1 overflow-hidden flex flex-col">
          <h2 className="text-amber-500 font-bold mb-2 uppercase text-sm border-b border-zinc-800 pb-1">Event Log</h2>
          <div className="flex-1 overflow-y-auto font-mono text-xs space-y-1">
            {events.filter(e => e.type !== 'world.tick').map((event, i) => (
              <div key={i} className="border-l-2 border-amber-500 pl-2 py-1">
                <span className="text-zinc-500">[{new Date(event.timestamp).toLocaleTimeString()}]</span>{' '}
                <span className="text-amber-200">{event.from}</span>: <span className="text-white">{JSON.stringify(event.payload)}</span>
              </div>
            ))}
          </div>
        </div>
        
        <div className="bg-zinc-900 border border-zinc-800 rounded-lg p-4 h-64 overflow-y-auto">
          <h2 className="text-amber-500 font-bold mb-2 uppercase text-sm border-b border-zinc-800 pb-1">Agents</h2>
          {agents.map(agent => (
            <div key={agent.id} className="text-xs mb-3 text-white border-b border-zinc-800/50 pb-2 last:border-0">
              <div className="flex justify-between mb-1">
                <span className="font-bold">{agent.name}</span>
                <span className="text-zinc-500">{Math.floor(agent.x)}, {Math.floor(agent.y)}</span>
              </div>
              <div className="grid grid-cols-2 gap-2 mt-1">
                <div className="flex flex-col">
                  <div className="flex justify-between text-[10px] mb-0.5">
                    <span>Life</span>
                    <span>{agent.health}%</span>
                  </div>
                  <div className="w-full bg-zinc-800 h-1 rounded-full overflow-hidden">
                    <div 
                      className="bg-emerald-500 h-full transition-all duration-300" 
                      style={{ width: `${agent.health}%` }}
                    />
                  </div>
                </div>
                <div className="flex flex-col">
                  <div className="flex justify-between text-[10px] mb-0.5">
                    <span>Energy</span>
                    <span>{agent.energy}%</span>
                  </div>
                  <div className="w-full bg-zinc-800 h-1 rounded-full overflow-hidden">
                    <div 
                      className="bg-blue-500 h-full transition-all duration-300" 
                      style={{ width: `${agent.energy}%` }}
                    />
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
