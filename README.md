# LogPulse — API Rate Limiter & Traffic Analytics Engine

> **Built to answer a simple backend question:** *How do you protect an API from sudden bot spikes without slowing down legitimate users?*

LogPulse is a lightweight API gateway and traffic monitoring engine built with **Python (FastAPI)** and **SQLite**. It intercepts incoming requests, enforces a **Sliding Window Rate Limit**, logs traffic asynchronously in the background, and visualizes live metrics on an auto-refreshing dashboard.

---

## Live Dashboard Preview


![Uploading Screenshot 2026-12-14 at 9.08.05 PM.png…]()

---

## System Architecture

```text
  Client / Bot Traffic
           │
           ▼
 ┌───────────────────┐      Blocked (Limit Exceeded)
 │  FastAPI Gateway  │ ──────────────────────────────► 429 Too Many Requests
 │  (Sliding Window) │                                       │
 └─────────┬─────────┘                                       │ (Async Background Task)
           │ Allowed                                         ▼
           ▼                                        ┌─────────────────┐
    200 OK Response ──────────────────────────────► │ SQLite Database │
                     (Async Background Task)        │ (logpulse.db)   │
                                                    └────────┬────────┘
                                                             │
                                                             ▼
                                                    ┌─────────────────┐
                                                    │ Live Dashboard  │
                                                    │ (Polls every 2s)│
                                                    └─────────────────┘
