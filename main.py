import sqlite3
from contextlib import closing
from ipaddress import IPv4Address

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

DB_FILE = "inventory.db"
app = FastAPI(title="Device Inventory API")


class DeviceIn(BaseModel):
    name: str
    ip: IPv4Address
    type: str


def query(sql, params=()):
    with closing(sqlite3.connect(DB_FILE)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            rows = conn.execute(sql, params).fetchall()
    return [dict(row) for row in rows]


query("CREATE TABLE IF NOT EXISTS devices (id INTEGER PRIMARY KEY, name TEXT, ip TEXT, type TEXT)")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/devices")
def list_devices():
    return query("SELECT * FROM devices")


@app.get("/devices/{device_id}")
def get_device(device_id: int):
    rows = query("SELECT * FROM devices WHERE id = ?", (device_id,))
    if not rows:
        raise HTTPException(status_code=404, detail="Device not found")
    return rows[0]


@app.post("/devices", status_code=201)
def create_device(data: DeviceIn):
    sql = "INSERT INTO devices (name, ip, type) VALUES (?, ?, ?) RETURNING *"
    rows = query(sql, (data.name, str(data.ip), data.type))
    return rows[0]


@app.put("/devices/{device_id}")
def update_device(device_id: int, data: DeviceIn):
    sql = "UPDATE devices SET name = ?, ip = ?, type = ? WHERE id = ? RETURNING *"
    rows = query(sql, (data.name, str(data.ip), data.type, device_id))
    if not rows:
        raise HTTPException(status_code=404, detail="Device not found")
    return rows[0]


@app.delete("/devices/{device_id}")
def delete_device(device_id: int):
    rows = query("DELETE FROM devices WHERE id = ? RETURNING *", (device_id,))
    if not rows:
        raise HTTPException(status_code=404, detail="Device not found")
    return rows[0]
