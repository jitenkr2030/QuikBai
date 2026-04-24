from fastapi import WebSocket

maids_location = {}

async def connect_maid(websocket: WebSocket, maid_id: int):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_json()
            maids_location[maid_id] = {
                "id": maid_id,
                "lat": data["lat"],
                "lng": data["lng"]
            }
    except:
        maids_location.pop(maid_id, None)
