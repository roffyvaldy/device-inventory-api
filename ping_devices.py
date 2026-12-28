import json
import subprocess
from urllib.request import urlopen

with urlopen("http://127.0.0.1:8000/devices") as response:
    devices = json.load(response)

for device in devices:
    result = subprocess.run(["ping", "-c", "1", "-W", "1", device["ip"]], capture_output=True)
    status = "UP" if result.returncode == 0 else "DOWN"
    print(f"{device['name']} {device['ip']} {status}")
