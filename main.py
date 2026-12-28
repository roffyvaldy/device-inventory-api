from ipaddress import IPv4Address

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Device Inventory API")

devices = [
    {"id": 1, "name": "CCR-Core-01", "ip": "10.10.0.1", "type": "CCR"},
    {"id": 2, "name": "OLT-Lab-01", "ip": "10.10.0.2", "type": "OLT"},
    {"id": 3, "name": "CRS-Dist-01", "ip": "10.10.0.3", "type": "CRS"},
]


class DeviceIn(BaseModel):
    name: str
    ip: IPv4Address
    type: str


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


@app.post("/devices", status_code=201)
def create_device(data: DeviceIn):
    device = {"id": len(devices) + 1, **data.model_dump(mode="json")}
    devices.append(device)
    return device
