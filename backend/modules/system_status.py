# backend/modules/system_status.py
import subprocess
import re

def get_status():
    try:
        # MAC
        result = subprocess.run(["ip", "link", "show"], capture_output=True, text=True)
        macs = re.findall(r"link/ether ([0-9a-f:]{17})", result.stdout)
        mac = macs[0] if macs else "unknown"
        # Hostname
        result = subprocess.run(["hostname"], capture_output=True, text=True)
        hostname = result.stdout.strip()
        return {
            "status": "ok",
            "hostname": hostname,
            "mac": mac,
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}
