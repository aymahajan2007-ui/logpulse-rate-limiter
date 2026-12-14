from fastapi import FastAPI, Request, HTTPException, BackgroundTasks
from fastapi.responses import HTMLResponse
import time
from database import init_db, log_request, get_analytics

app = FastAPI(title="LogPulse Rate Limiter")

init_db()

request_history = {}
RATE_LIMIT = 5
TIME_WINDOW = 10

def is_rate_limited(client_ip: str) -> bool:
    current_time = time.time()
    if client_ip not in request_history:
        request_history[client_ip] = []
        
    valid_timestamps = [t for t in request_history[client_ip] if current_time - t < TIME_WINDOW]
    request_history[client_ip] = valid_timestamps
    
    if len(request_history[client_ip]) >= RATE_LIMIT:
        return True
        
    request_history[client_ip].append(current_time)
    return False

@app.get("/", response_class=HTMLResponse)
def dashboard():
    with open("dashboard.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/api/data")
def get_sensitive_data(request: Request, background_tasks: BackgroundTasks):
    client_ip = request.client.host
    
    if is_rate_limited(client_ip):
        background_tasks.add_task(log_request, client_ip, "/api/data", 429)
        raise HTTPException(
            status_code=429, 
            detail="Too Many Requests! Kripya 10 second ruk kar try karein."
        )
        
    background_tasks.add_task(log_request, client_ip, "/api/data", 200)
    return {
        "status": "success",
        "data": "Yeh bahut important server data hai.",
        "remaining_requests": RATE_LIMIT - len(request_history[client_ip])
    }

@app.get("/api/logs")
def view_logs():
    return get_analytics()