"use client";

import { useRef, useEffect } from 'react';
import { useSimulation } from '@/hooks/SimulationContext';

export default function PlatformerPage() {
  const { agents, world, events } = useSimulation();
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas || !world) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Draw background (Sky)
    ctx.fillStyle = '#1a1a2e';
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Draw Ground
    ctx.fillStyle = '#0f3460';
    ctx.fillRect(0, 500, 800, 100);

    // Draw Agents as platformer characters
    agents.forEach((agent) => {
      // Map world coordinates to platformer view (x is horizontal, y is vertical offset)
      // Since it's a side-scroller, we'll just use their world X and a fixed Y based on their ID for depth
      const drawX = agent.x;
      const drawY = 480 - (agent.id * 10); 

      ctx.fillStyle = agent.trait === 'grumpy' ? '#e94560' : '#4ecca3';
      ctx.fillRect(drawX - 10, drawY - 20, 20, 40);
      
      ctx.fillStyle = 'white';
      ctx.font = '10px Courier New';
      ctx.fillText(agent.name, drawX - 20, drawY - 25);

      // Health bar
      ctx.fillStyle = '#333';
      ctx.fillRect(drawX - 15, drawY + 25, 30, 4);
      ctx.fillStyle = '#4ecca3';
      ctx.fillRect(drawX - 15, drawY + 25, (agent.health / 100) * 30, 2);
      // Energy bar
      ctx.fillStyle = '#44f';
      ctx.fillRect(drawX - 15, drawY + 27, (agent.energy / 100) * 30, 2);
    });

    // Atmospheric effects
    const opacity = (Math.sin(world.day_cycle * Math.PI * 2) + 1) / 5;
    ctx.fillStyle = `rgba(0, 0, 100, ${opacity})`;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

  }, [agents, world]);

  return (
    <div className="flex flex-col gap-4 h-[calc(100vh-120px)]">
      <div className="flex-1 bg-black rounded-lg overflow-hidden border border-zinc-800 relative">
        <canvas
          ref={canvasRef}
          width={800}
          height={600}
          className="w-full h-full object-contain"
        />
        <div className="absolute top-4 right-4 bg-black/50 p-2 rounded text-xs font-mono">
          PLATFORMER VIEW
        </div>
      </div>
      
      <div className="h-48 bg-zinc-900 border border-zinc-800 rounded-lg p-4 overflow-hidden flex flex-col">
        <h2 className="text-amber-500 font-bold mb-2 uppercase text-sm border-b border-zinc-800 pb-1">Activity Stream</h2>
        <div className="flex-1 overflow-y-auto font-mono text-xs flex gap-4">
          <div className="flex-1">
            {events.filter(e => e.type !== 'world.tick').slice(0, 10).map((event, i) => (
              <div key={i} className="mb-1">
                <span className="text-zinc-500">[{event.type}]</span> <span className="text-amber-200">{event.from}</span>: <span className="text-white">{JSON.stringify(event.payload)}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
