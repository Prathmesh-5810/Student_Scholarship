# Student_Scholarship
Backend
## Financial Rights Intelligence for Youth Empowerment Navigator

A Tamil Nadu scholarship decision engine powered by Claude API.

This backend exposes clean REST API endpoints that any frontend application can call from any device on any network.

---

## 📋 What Is Student_Scholarship?

FRIYEN is not a simple scholarship search engine. It is a **deterministic decision engine with a conversational interface** that:

1. **Understands Tamil Nadu Government Orders** (G.O.s) as strict boolean logic
2. **Finds the highest-value legal combination** of scholarships you're entitled to
3. **Explains every decision** with source citations
4. **Detects missing documents** and shows exactly how to unlock more funding
5. **Never recommends conflicting schemes** that would get you rejected

### The Math Behind It

- **Unsupervised Learning**: Discovers hidden rejection patterns in historical data
- **Supervised Learning**: Predicts real-world disbursal probability (not just nominal eligibility)
- **Reinforcement Learning**: Optimizes the intake interview (which questions to ask, when to stop)
- **Integer Linear Programming**: Solves the scholarship bundle optimization problem mathematically
- **Conflict Graph Engine**: Resolves scheme incompatibilities without arbitrariness

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- pip
- An Anthropic API key (from https://console.anthropic.com)

### 1. Clone / Setup
```bash
cd C:\Users\prath\OneDrive\Documents\FRIYEN
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
```bash
# Copy the template
copy .env.example .env

# Edit .env and add your Anthropic API key
# ANTHROPIC_API_KEY=sk-ant-...
```

### 4. Start the Backend
```bash
python main.py
```

You should see:
```
🎓 FRIYEN Backend starting up...
✅ ANTHROPIC_API_KEY is configured
⚠️  CSV Dataset not active. Using hardcoded rules.
📚 Loaded 6 schemes: pudhumai_penn, post_matric_sc_st, bc_mbc_free_edu, first_gen_tuition, aicte_pragati, tamil_pudhalvan
🚀 FRIYEN Backend is ready!
```

The backend is now running on `http://localhost:8000` (or `http://[your-machine-ip]:8000` from other devices).

---

## 🔌 API Endpoints

### Health Check
```
GET /api/health
```
Response:
```json
{
  "status": "ok",
  "friyen": "online",
  "dataset_active": false,
  "schemes_loaded": 6,
  "dataset_source": "hardcoded_rules",
  "ml_layers_active": false,
  "version": "1.0.0"
}
```

### Create New Session
```
POST /api/session/new
```
Response:
```json
{
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "created_at": "2026-09-09T06:01:40.341Z",
  "dataset_active": false
}
```

### Get Session State
```
GET /api/session/{session_id}
```
Response:
```json
{
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "created_at": "2026-09-09T06:01:40.341Z",
  "phase": "INTAKE",
  "student_profile": {},
  "conversation_history": [],
  "dataset_active": false
}
```

### Chat with FRIYEN
```
POST /api/chat
```
Request:
```json
{
  "message": "Hi, I need help with scholarships",
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "conversation_history": []
}
```
Response:
```json
{
  "reply": "Hey! I'm FRIYEN 👋 — I'm going to find every rupee of scholarship funding you're legally entitled to and build you the highest-value legal combination. Takes about 2 minutes, I'll ask you things one at a time. Let's start: What course are you studying right now, and is your college government, private, or aided?",
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "phase": "INTAKE",
  "report": null,
  "dataset_active": false,
  "conversation_history": [
    {"role": "user", "content": "Hi, I need help with scholarships"},
    {"role": "assistant", "content": "Hey! I'm FRIYEN..."}
  ]
}
```

### Delete Session
```
DELETE /api/session/{session_id}
```

---

## 🎯 Frontend Integration

Your frontend (on a different device) should:

1. **On App Load:**
   - Call `GET /api/health` to confirm backend is reachable
   - Call `POST /api/session/new` to get a `session_id`, store it locally

2. **Per User Message:**
   - Call `POST /api/chat` with:
     - `message`: what the user typed
     - `session_id`: from step 1
     - `conversation_history`: previous messages (or let backend manage it)
   - Read `reply` for the chat bubble text
   - Read `report` (if not null) to show the structured decision card
   - Read `dataset_active` to show a status pill (green/red indicator)

3. **When User Wants New Conversation:**
   - Call `DELETE /api/session/{session_id}`
   - Call `POST /api/session/new` again

---

## 📊 Hardcoded Schemes

Until you upload CSV datasets, FRIYEN uses these 6 hardcoded Tamil Nadu schemes:

| Scheme | Benefit | Type | Community | Income Limit |
|--------|---------|------|-----------|--------------|
| Pudhumai Penn | ₹12,000/year | Stipend | Female, TN Govt School | Unlimited |
| Post-Matric SC/ST | ₹60,000/year | Tuition Waiver | SC/ST/SCC | ₹2.5L |
| BC/MBC Free Edu | ₹20,000/year | Tuition Waiver | BC/MBC/DNC | ₹2L |
| First Gen Tuition | ₹25,000/year | Tuition Waiver | Any (First Grad) | Unlimited |
| AICTE Pragati | ₹50,000/year | Stipend | Female, Tech Institute | ₹8L |
| Tamil Pudhalvan | ₹12,000/year | Stipend | Male, TN Govt School | Unlimited |

---

## 📁 Project Structure

```
FRIYEN/
├── main.py                 # FastAPI app entry point
├── agent.py                # Claude API integration + FRIYEN system prompt
├── requirements.txt        # Dependencies
├── .env                    # Environment variables (add your API key here)
├── .env.example            # Template
│
├── engine/
│   ├── rules.py           # Hardcoded G.O. eligibility rules
│   ├── conflict.py        # Conflict graph + resolution logic
│   ├── optimizer.py       # MILP knapsack solver
│   └── missing_evidence.py # Missing document detector
│
├── data/
│   ├── loader.py          # CSV loader (built now, data comes later)
│   ├── schemes.csv        # PLACEHOLDER (zero rows, headers only)
│   └── students.csv       # PLACEHOLDER (zero rows, headers only)
│
├── models/
│   ├── profile.py         # StudentProfile dataclass
│   ├── scheme.py          # Scheme dataclass
│   └── request.py         # Pydantic API models
│
├── routers/
│   ├── chat.py            # /api/chat endpoint
│   ├── session.py         # /api/session/* endpoints
│   └── health.py          # /api/health endpoint
│
├── session/
│   └── store.py           # In-memory session storage
│
└── ml/
    ├── supervised.py      # ML HOOK: Supervised layer
    ├── unsupervised.py    # ML HOOK: Unsupervised layer
    └── rl_agent.py        # ML HOOK: RL intake policy
```

---

## 🔄 CSV Dataset Integration

The system is ready to accept CSV datasets. To activate them:

### Step 1: Prepare CSV Files

Place two CSV files in the `data/` folder:

**data/schemes.csv** — One row per scheme
```
scheme_id,name,benefit_type,benefit_value,max_income,allowed_communities,req_govt_school,req_female,req_first_graduate,req_disability,min_marks,conflict_with,official_go,source_url
pudhumai_penn,Pudhumai Penn,STIPEND,12000,999999999,"",true,true,false,false,0,"",G.O. (Ms) No. 64,https://www.tnscholarships.gov.in
```

**data/students.csv** — Historical student records (for ML training)
```
student_id,community,annual_income,gender,studied_govt_school,is_first_graduate,has_disability,course_type,institution_type,marks_percentage,scheme_applied,scheme_approved,rejection_reason
S001,SC,150000,female,true,false,false,engineering,government,85.5,post_matric_sc_st,true,
S002,BC,300000,male,false,false,false,arts_science,private,72.0,bc_mbc_free_edu,false,Income exceeds limit
```

### Step 2: Automatic Activation

The backend automatically detects valid CSV files on the next request.

Confirm with:
```
GET /api/health
```

Look for:
- `"dataset_active": true`
- `"dataset_source": "csv_dataset"`
- `"schemes_loaded": N` (N > 6)

---

## 🧠 ML Hooks

All three ML layers are wired but dormant. They activate automatically when sufficient data is available:

### Supervised Learning (Disbursal Prediction)
- **Activates when:** `students.csv` has 100+ rows
- **Location:** `ml/supervised.py`
- **Function:** `predict_disbursal_probability()`
- **Output:** P(Disbursed | student_features, scheme)

### Unsupervised Learning (Clustering)
- **Activates when:** `students.csv` has 100+ rows
- **Location:** `ml/unsupervised.py`
- **Function:** `get_student_cluster()`
- **Output:** Cluster ID (0, 1, 2, etc.)

### Reinforcement Learning (Intake Policy)
- **Activates when:** `students.csv` has 1000+ rows
- **Location:** `ml/rl_agent.py`
- **Function:** `get_next_action()`
- **Output:** Next question to ask or TERMINATE

---

## 🔒 CORS Configuration

By default, CORS allows all origins (`*`). To lock it down for production:

Edit `.env`:
```
ALLOWED_ORIGINS=https://your-frontend.com,https://another-domain.com
```

Then restart the backend.

---

## 📝 Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `ANTHROPIC_API_KEY` | (none) | Your Claude API key (required) |
| `ALLOWED_ORIGINS` | `*` | CORS origins (comma-separated) |
| `FRIYEN_ENV` | `development` | Environment mode |
| `CSV_AUTO_RELOAD` | `true` | Auto-reload CSV on file change |
| `PORT` | `8000` | Server port |

---

## 🛠 Troubleshooting

### "ANTHROPIC_API_KEY not set"
Add your API key to `.env`:
```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxx
```

### "CORS errors from frontend"
Check `.env`:
```
ALLOWED_ORIGINS=*
```

Or add your frontend domain:
```
ALLOWED_ORIGINS=http://localhost:3000,http://192.168.1.x:3000
```

### "Session not found"
Create a new session:
```
POST /api/session/new
```

### "CSV Dataset not loading"
1. Check file path: `data/schemes.csv`, `data/students.csv`
2. Verify headers match required columns
3. Check backend logs for validation errors
4. Ensure CSV files are not empty (except headers)

---

## 📞 What the Frontend Needs to Know

1. **Base URL:** `http://[your-machine-ip]:8000`
2. **First Call:** `GET /api/health` → confirms backend is up
3. **Second Call:** `POST /api/session/new` → get `session_id`
4. **Every Message:** `POST /api/chat` with `session_id`

That's it. The frontend is 100% stateless. The backend manages all state.

---

## 🎓 Example: Full Conversation Flow

1. Frontend loads, calls `GET /api/health` ✅
2. Frontend calls `POST /api/session/new`, gets `session_id` = "ABC123"
3. User types: "Hello"
4. Frontend calls `POST /api/chat`:
   ```json
   {
     "message": "Hello",
     "session_id": "ABC123",
     "conversation_history": []
   }
   ```
5. Backend returns:
   ```json
   {
     "reply": "Hey! I'm FRIYEN 👋 — I'm going to find every rupee of scholarship funding...",
     "phase": "INTAKE",
     "report": null,
     ...
   }
   ```
6. User types: "B.Tech Engineering, SC, Female, Govt school, 85% marks, ₹1.8L income"
7. Frontend calls `POST /api/chat` again
8. FRIYEN evaluates and returns a structured `report` with:
   - `guaranteed_bundle`: [Post-Matric SC/ST ₹60k, AICTE Pragati ₹50k]
   - `total_guaranteed`: ₹110,000
   - `opportunity_ledger`: [First-Gen Tuition ₹25k (needs affidavit)]
   - `conflicts_resolved`: [Pudhumai Penn dropped (conflicts with Pragati)]

---

## ✅ First Run Checklist

- [ ] Python 3.9+ installed
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] `.env` file created with `ANTHROPIC_API_KEY`
- [ ] Backend starts: `python main.py`
- [ ] Health check passes: `curl http://localhost:8000/api/health`
- [ ] New session created: `curl -X POST http://localhost:8000/api/session/new`
- [ ] Chat works: `curl -X POST http://localhost:8000/api/chat -d '{"message":"Hi","session_id":"...","conversation_history":[]}'`
- [ ] Frontend can reach backend from its device

---

## 📜 License

FRIYEN is built for Tamil Nadu scholarship accessibility. Use freely for educational and welfare purposes.

---

**Built with ❤️ for Tamil Nadu students.**
