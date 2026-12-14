# LogPulse — Real-Time API Rate Limiter & Traffic Analytics Engine

A lightweight, high-performance API gateway and real-time traffic monitoring engine built with **Python (FastAPI)** and **SQLite**, implementing a **Sliding Window Rate Limiting** algorithm to protect backend endpoints from traffic spikes and automated bot attacks.

## Key Features
- **Sliding Window Rate Limiter:** Dynamically tracks request timestamps per client IP and enforces configurable rate limits (`429 Too Many Requests`).
- **Non-Blocking Asynchronous Logging:** Uses FastAPI `BackgroundTasks` to log traffic metrics without adding latency to API responses.
- **Real-Time Monitoring Dashboard:** Auto-refreshing web UI displaying total traffic, allowed vs. blocked requests, and recent request logs.
- **Automated Load Testing:** Includes a multi-request stress-testing script (`stress_test.py`) to simulate rapid API requests and verify throttling accuracy.

## Tech Stack
- **Backend:** Python 3, FastAPI, Uvicorn (ASGI)
- **Database:** SQLite (SQL)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (Fetch API)

## How to Run Locally
1. Clone the repository and navigate to the project folder:
   ```bash
   git clone [https://github.com/aymahajan2007-ui/logpulse-rate-limiter.git](https://github.com/aymahajan2007-ui/logpulse-rate-limiter.git)
   cd logpulse-rate-limiter
