tor_status = "stopped"

def start_demo():
    global tor_status
    tor_status = "running"
    return {"success": True, "tor": tor_status, "message": "Tor started (demo)"}

def stop_demo():
    global tor_status
    tor_status = "stopped"
    return {"success": True, "tor": tor_status, "message": "Tor stopped (demo)"}

def get_fake_status():
    return tor_status

def start_tor():
    return {"success": False, "message": "Real Tor not supported on this platform"}

def stop_tor():
    return {"success": False, "message": "Real Tor not supported on this platform"}
