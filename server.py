# # server.py
# from fastapi import FastAPI, Header, HTTPException

# app = FastAPI()

# # قاعدة بيانات مؤقتة
# devices = {}
# commands = {}

# # تسجيل الجهاز
# @app.post("/register")
# def register_device(device_id: str):
#     devices[device_id] = "online"
#     commands[device_id] = None
#     return {"message": f"Device {device_id} registered"}

# # ارسال أمر من الموبايل
# @app.post("/command")
# def send_command(device_id: str, command: str, authorization: str = Header(None)):
#     if authorization != "Bearer USER123":
#         raise HTTPException(status_code=401, detail="Unauthorized")
#     if device_id not in devices:
#         raise HTTPException(status_code=404, detail="Device not found")
#     commands[device_id] = command
#     return {"message": f"Command {command} sent to {device_id}"}

# # ESP32 يسأل عن الأوامر
# @app.get("/command")
# def get_command(device_id: str):
#     cmd = commands.get(device_id)
#     commands[device_id] = None
#     return {"command": cmd}

from fastapi import FastAPI, HTTPException, Header

app = FastAPI()

# بيانات دخول (للتجربة)
USERNAME = "admin"
PASSWORD = "1234"
TOKEN = "MY_SECRET_TOKEN"

devices = {}
commands = {}

# ---------------- LOGIN ----------------
@app.post("/login")
def login(username: str, password: str):
    if username == USERNAME and password == PASSWORD:
        return {"token": TOKEN}
    raise HTTPException(status_code=401, detail="Invalid credentials")

# ---------------- REGISTER DEVICE ----------------
@app.post("/register")
def register(device_id: str, authorization: str = Header(None)):
    if authorization != f"Bearer {TOKEN}":
        raise HTTPException(status_code=401, detail="Unauthorized")

    devices[device_id] = True
    commands[device_id] = None
    return {"message": f"{device_id} registered"}

# ---------------- SEND COMMAND ----------------
@app.post("/command")
def send_command(device_id: str, command: str, authorization: str = Header(None)):
    if authorization != f"Bearer {TOKEN}":
        raise HTTPException(status_code=401, detail="Unauthorized")

    commands[device_id] = command
    return {"message": "Command sent"}

# ---------------- ESP32 READ COMMAND ----------------
@app.get("/command")
def get_command(device_id: str):
    cmd = commands.get(device_id)
    commands[device_id] = None
    return {"command": cmd}
