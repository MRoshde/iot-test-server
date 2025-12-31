# server.py
from fastapi import FastAPI, Header, HTTPException

app = FastAPI()

# قاعدة بيانات مؤقتة
devices = {}
commands = {}

# تسجيل الجهاز
@app.post("/register")
def register_device(device_id: str):
    devices[device_id] = "online"
    commands[device_id] = None
    return {"message": f"Device {device_id} registered"}

# ارسال أمر من الموبايل
@app.post("/command")
def send_command(device_id: str, command: str, authorization: str = Header(None)):
    if authorization != "Bearer USER123":
        raise HTTPException(status_code=401, detail="Unauthorized")
    if device_id not in devices:
        raise HTTPException(status_code=404, detail="Device not found")
    commands[device_id] = command
    return {"message": f"Command {command} sent to {device_id}"}

# ESP32 يسأل عن الأوامر
@app.get("/command")
def get_command(device_id: str):
    cmd = commands.get(device_id)
    commands[device_id] = None
    return {"command": cmd}
