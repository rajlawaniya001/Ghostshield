#!/bin/bash

sudo apt update
sudo apt install -y python3 python3-pip tor net-tools

pip3 install flask

echo "[+] Installation complete"
echo "Run with: python3 backend/app.py"
