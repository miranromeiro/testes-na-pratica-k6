# 🧪 API Load Test Demo

This project simulates a **realistic checkout API** (like Ticketmaster or e-commerce)  
and demonstrates how to **measure its performance under high load** using **k6**.

---

## ⚙️ Tech Stack
- **FastAPI** — lightweight Python API framework  
- **k6** — load testing tool  
- **PowerShell** — automation script for local runs  

---

## 🚀 Running locally

```bash
pip install -r requirements.txt
python -m uvicorn src.main:app --reload
