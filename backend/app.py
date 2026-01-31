from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
import platform

# Import modules
import modules.mac_changer as mac_changer
import modules.dns_protector as dns_protector
import modules.log_eraser as log_eraser
import modules.identity_mask as identity_mask
import modules.tor_manager as tor_manager
import modules.system_status as system_status

# Detect platform
IS_WINDOWS = platform.system() == "Windows"
IS_WSL = "microsoft" in platform.release().lower()
IS_LINUX = platform.system() == "Linux" and not IS_WSL
IS_DEMO = IS_WINDOWS or IS_WSL  # demo-safe mode

# Create Flask app and enable CORS
app = Flask(__name__, static_folder="../frontend")
CORS(app)

# Serve frontend
@app.route("/")
def index():
    return send_from_directory("../frontend", "index.html")

@app.route("/<path:path>")
def static_proxy(path):
    return send_from_directory("../frontend", path)

# API routes
@app.route("/api/status", methods=["GET"])
def status():
    return jsonify({
        "mac": mac_changer.get_mac() if IS_LINUX else mac_changer.get_fake_mac(),
        "hostname": identity_mask.get_hostname(),
        "dns": dns_protector.get_dns() if IS_LINUX else dns_protector.get_fake_dns(),
        "tor": tor_manager.get_status() if IS_LINUX else tor_manager.get_fake_status()
    })

@app.route("/api/mac", methods=["POST"])
def mac():
    if IS_LINUX:
        return jsonify(mac_changer.randomize())
    return jsonify(mac_changer.randomize_demo())

@app.route("/api/dns", methods=["POST"])
def dns():
    if IS_LINUX:
        return jsonify(dns_protector.secure_dns())
    return jsonify(dns_protector.secure_demo())

@app.route("/api/logs", methods=["POST"])
def logs():
    if IS_LINUX:
        return jsonify(log_eraser.clean_logs())
    return jsonify(log_eraser.clean_demo())

@app.route("/api/identity", methods=["POST"])
def identity():
    return jsonify(identity_mask.randomize_demo())

@app.route("/api/tor/start", methods=["POST"])
def tor_start():
    if IS_LINUX:
        return jsonify(tor_manager.start_tor())
    return jsonify(tor_manager.start_demo())

@app.route("/api/tor/stop", methods=["POST"])
def tor_stop():
    if IS_LINUX:
        return jsonify(tor_manager.stop_tor())
    return jsonify(tor_manager.stop_demo())

# Run server
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
