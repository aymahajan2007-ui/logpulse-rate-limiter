import sqlite3
from datetime import datetime

DB_NAME = "logpulse.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS request_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_ip TEXT,
            endpoint TEXT,
            status_code INTEGER,
            timestamp TEXT
        )
    """)
    conn.commit()
    conn.close()

def log_request(client_ip: str, endpoint: str, status_code: int):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO request_logs (client_ip, endpoint, status_code, timestamp) VALUES (?, ?, ?, ?)",
        (client_ip, endpoint, status_code, current_time)
    )
    conn.commit()
    conn.close()

def get_analytics():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM request_logs")
    total_requests = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM request_logs WHERE status_code = 429")
    blocked_requests = cursor.fetchone()[0]
    
    cursor.execute("SELECT id, client_ip, endpoint, status_code, timestamp FROM request_logs ORDER BY id DESC LIMIT 10")
    rows = cursor.fetchall()
    
    conn.close()
    
    recent_logs = []
    for row in rows:
        recent_logs.append({
            "id": row[0],
            "ip": row[1],
            "endpoint": row[2],
            "status": row[3],
            "time": row[4]
        })
        
    return {
        "total_requests": total_requests,
        "allowed_requests": total_requests - blocked_requests,
        "blocked_requests": blocked_requests,
        "recent_logs": recent_logs
    }