from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import json
from .simulation import simulation
from .event_bus import event_bus

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    await simulation.start()

@app.get("/state")
async def get_state():
    return simulation.get_state()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    event_bus.subscribe(websocket)
    try:
        # Send event history
        for event in event_bus.history:
            await websocket.send_text(json.dumps(event))

        # Send initial state
        await websocket.send_text(json.dumps({
            "type": "world.tick",
            "from": "server",
            "to": "client",
            "payload": simulation.get_state()
        }))
        
        while True:
            data = await websocket.receive_text()
            message = json.loads(data)
            
            if message.get("type") == "agent.action":
                payload = message.get("payload", {})
                agent_id = payload.get("agent_id")
                action = payload.get("action")
                await simulation.handle_action(agent_id, action)
            
            elif message.get("type") == "chat":
                payload = message.get("payload", {})
                await event_bus.broadcast(
                    "chat", 
                    message.get("from"), 
                    message.get("to"), 
                    payload
                )

    except WebSocketDisconnect:
        event_bus.unsubscribe(websocket)
    except Exception as e:
        print(f"WebSocket error: {e}")
        event_bus.unsubscribe(websocket)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
