import random
import string

current_hostname = "host-demo"

def randomize_demo():
    global current_hostname
    letters = string.ascii_lowercase + string.digits
    current_hostname = "ghost-" + "".join(random.choice(letters) for _ in range(6))
    return {"success": True, "hostname": current_hostname, "message": "Hostname randomized (demo)"}

def get_hostname():
    return current_hostname
