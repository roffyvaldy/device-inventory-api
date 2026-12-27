from fastapi import FastAPI, HTTPException

app = FastAPI(title="Device Inventory API")

devices = [
    {"id": 1, "name": "CCR-Core-01", "ip": "10.10.0.1", "type": "CCR"},
    {"id": 2, "name": "OLT-Lab-01", "ip": "10.10.0.2", "type": "OLT"},
    {"id": 3, "name": "CRS-Dist-01", "ip": "10.10.0.3", "type": "CRS"},
]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/devices")
def list_devices():
    return devices


@app.get("/devices/{device_id}")
def get_device(device_id: int):
    for device in devices:
        if device["id"] == device_id:
            return device
    raise HTTPException(status_code=404, detail="Device not found")
