import random

current_mac = "02:AB:CD:12:34:56"

def randomize_demo():
    global current_mac
    letters = "0123456789ABCDEF"
    current_mac = "02:" + ":".join(
        "".join(random.choice(letters) for _ in range(2)) for _ in range(5)
    )
    return {"success": True, "mac": current_mac, "message": "MAC randomized (demo)"}

def get_fake_mac():
    return current_mac

def randomize():
    return {"success": False, "message": "Real MAC randomization not supported on this platform"}
