# FRIYEN Backend - Setup & Launch Guide

## ⚡ 30-Second Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Key
```bash
# Edit .env file and add:
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

### 3. Start Backend
```bash
python main.py
```

Expected output:
```
🎓 FRIYEN Backend starting up...
✅ ANTHROPIC_API_KEY is configured
⚠️  CSV Dataset not active. Using hardcoded rules.
📚 Loaded 6 schemes
🚀 FRIYEN Backend is ready!
```

---

## 🔗 Frontend Connection

Tell your frontend developer to use:

**Base URL:** `http://[your-machine-ip]:8000`

**Example from another machine:**
```
http://192.168.1.100:8000/api/health
```

---

## ✅ Test the Backend Locally

### Health Check
```bash
curl http://localhost:8000/api/health
```

### Create Session
```bash
curl -X POST http://localhost:8000/api/session/new
```

### Start Chat
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hi I need scholarship help",
    "session_id": "YOUR-SESSION-ID-HERE",
    "conversation_history": []
  }'
```

---

## 📍 Architecture Overview

```
Frontend (Your Device)
    ↓ HTTP Request
    ↓ (CORS Enabled)
    ↓
FRIYEN Backend (This Machine)
    ├─ main.py (FastAPI)
    ├─ agent.py (Claude API)
    ├─ engine/ (Rules + Optimization)
    ├─ data/ (CSV Ready)
    └─ routers/ (REST Endpoints)
```

---

## 🚀 What Works Now

✅ POST /api/chat — Full FRIYEN conversations with Claude
✅ POST /api/session/new — Session creation
✅ GET /api/session/{id} — Session retrieval
✅ DELETE /api/session/{id} — Session cleanup
✅ GET /api/health — Backend status
✅ CORS — Cross-origin requests from any device
✅ Hardcoded Rules — 6 Tamil Nadu schemes loaded
✅ Conflict Resolution — Automatic bundle optimization
✅ Missing Evidence Detection — Opportunity ledger

---

## 📊 What's Ready for CSV Data

Just drop CSV files into `data/` folder:

**data/schemes.csv** (15 columns)
- scheme_id, name, benefit_type, benefit_value, max_income, allowed_communities, req_govt_school, req_female, req_first_graduate, req_disability, min_marks, conflict_with, official_go, source_url

**data/students.csv** (13 columns)
- student_id, community, annual_income, gender, studied_govt_school, is_first_graduate, has_disability, course_type, institution_type, marks_percentage, scheme_applied, scheme_approved, rejection_reason

Next `/api/health` call will show:
- `dataset_active: true`
- `dataset_source: csv_dataset`
- `schemes_loaded: N` (your actual count)

---

## 🧠 ML Layers (Dormant, Ready to Activate)

All three ML layers are wired and waiting:

1. **Supervised** (`ml/supervised.py`) — Activates at 100+ student records
2. **Unsupervised** (`ml/unsupervised.py`) — Activates at 100+ student records
3. **RL Agent** (`ml/rl_agent.py`) — Activates at 1000+ student records

---

## 🆘 Common Issues

| Issue | Solution |
|-------|----------|
| `ANTHROPIC_API_KEY not set` | Add key to `.env` |
| `CORS error from frontend` | Check `ALLOWED_ORIGINS=*` in `.env` |
| `Session not found` | Create new session: `POST /api/session/new` |
| `Port 8000 already in use` | Change `PORT=8001` in `.env` |
| `CSV not loading` | Check file names, headers, and that files are not empty |

---

## 📞 What to Tell Your Frontend Dev

> "The FRIYEN backend is running on `http://[ip]:8000`. 
>
> 1. Call `GET /api/health` on load to confirm I'm up.
> 2. Call `POST /api/session/new` to get a session_id.
> 3. For each message, call `POST /api/chat` with the session_id.
> 4. Read `reply` for chat text, `report` for structured data.
>
> That's it. I handle all the state, logic, and Claude integration."

---

## 🎯 Next Steps

1. ✅ **Backend is running** — You're done here!
2. 🔜 **Frontend connects** — Frontend dev builds the UI
3. 🔜 **CSV data arrives** — Drop it in `data/` folder and it activates
4. 🔜 **ML training** — When student data is sufficient
5. 🔜 **Production deployment** — Lock down CORS and API key

---

**FRIYEN Backend is 100% ready for frontend integration.**
