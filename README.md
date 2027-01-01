# device-inventory-api

A small REST API for a network device inventory, built with FastAPI and SQLite as a learning project. It uses dummy data and has no authentication, so it listens on localhost only.

## Install
```bash
git clone https://github.com/roffyvaldy/device-inventory-api.git
cd device-inventory-api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
fastapi run main.py --host 127.0.0.1 --port 8000
```

## Endpoints
| Method | Path | Purpose |
|---|---|---|
| GET | /health | Health check |
| GET | /devices | List devices |
| GET | /devices/{id} | Device detail |
| POST | /devices | Add a device |
| PUT | /devices/{id} | Update a device |
| DELETE | /devices/{id} | Delete a device |

## Examples
```bash
curl -X POST http://127.0.0.1:8000/devices -H "Content-Type: application/json" -d '{"name":"OLT-Lab-01","ip":"10.10.0.2","type":"OLT"}'
curl http://127.0.0.1:8000/devices
curl -X DELETE http://127.0.0.1:8000/devices/1
```

## Run as a service
The service file assumes user `roffy` and the repo in `/home/roffy`.
```bash
sudo cp device-inventory-api.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now device-inventory-api
```

## Ping check
With the API running: `python3 ping_devices.py`

## API docs
![API docs](docs.png)
