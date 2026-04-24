from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

from app.db import Base, engine
from app.websocket import connect_maid, maids_location
from app.booking import router as booking_router

app = FastAPI(title="QuickBai API")

# ✅ Enable CORS (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Create tables
Base.metadata.create_all(bind=engine)

# ✅ Include routes
app.include_router(booking_router)

# ✅ Root
@app.get("/")
def root():
    return {"message": "QuickBai running"}

# ✅ Get live maids
@app.get("/maids")
def get_maids():
    return maids_location

# ✅ WebSocket endpoint
@app.websocket("/ws/{maid_id}")
async def websocket_endpoint(websocket: WebSocket, maid_id: int):
    print(f"✅ Maid {maid_id} connected")
    await connect_maid(websocket, maid_id)
    print(f"❌ Maid {maid_id} disconnected")
