from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from routes import user_routes
from core.auth import decode_token

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Frontend origin
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

# Include user routes
app.include_router(user_routes.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    token = websocket.query_params.get("token")
    if not token:
        await websocket.close(code=1008)  # Policy Violation
        return

    try:
        user_id = decode_token(token)
        print(f"User connected: {user_id}")
    except HTTPException:
        await websocket.close(code=1008)
        return

    try:
        while True:
            data = await websocket.receive_text()
            print(f"📩 Message from client {user_id}: {data}")  # ← Add this line
            await websocket.send_text(f"[{user_id}] Message received: {data}")
    except WebSocketDisconnect:
        print(f"User {user_id} disconnected")