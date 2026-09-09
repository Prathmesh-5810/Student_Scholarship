# 🚀 ScholarWise TN - Quick Start Guide

## 5-Minute Setup

### Prerequisites
```bash
# Check Node.js version
node --version  # Should be 18+

# Check npm
npm --version
```

### Step 1: Install Dependencies
```bash
cd frontend
npm install
```

### Step 2: Start Backend (in separate terminal)
```bash
cd ..  # Go to FRIYEN root
python main.py
# Backend runs on http://localhost:8000
```

### Step 3: Start Frontend (in your current terminal)
```bash
npm run dev
# Frontend runs on http://localhost:3000
```

### Step 4: Open Browser
```
http://localhost:3000
```

---

## 🎯 First Steps

### Option A: Try Demo Mode (Recommended)
1. Click any demo persona card on the landing page
2. Profile auto-fills
3. Navigate through Dashboard → Results → Best Benefit → Documents
4. Chat with FRIYEN in the right panel
5. Toggle "Demo Mode" off/on in sidebar

### Option B: Manual Entry
1. Click "Start Eligibility Check" button
2. Fill 4-step wizard
3. View results
4. Get optimal package
5. Check documents needed

---

## 📁 Key Files to Know

| File | Purpose |
|------|---------|
| `src/pages/Landing.tsx` | Entry point, demo persona loader |
| `src/pages/EligibilityWizard.tsx` | Form collection (4 steps) |
| `src/pages/Results.tsx` | Shows eligible vs ineligible |
| `src/pages/BestBenefit.tsx` | Optimal package calculation |
| `src/services/eligibilityEngine.ts` | Core eligibility logic |
| `src/services/demoData.ts` | 10 schemes + 3 personas |
| `src/store/appStore.ts` | Zustand state management |

---

## 🧪 Testing the Build

### Test 1: Backend Health
```bash
curl http://localhost:8000/api/health
# Should return: {"status": "ok", "datasets": {"schemes": 6}}
```

### Test 2: Create Session
```bash
curl -X POST http://localhost:8000/api/session/new
# Should return: {"session_id": "uuid"}
```

### Test 3: Chat with FRIYEN
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "uuid-from-step2",
    "message": "What scholarships am I eligible for?",
    "conversation_history": []
  }'
```

---

## 🎓 What Each Page Does

### Landing Page
- Displays 3 demo personas
- Shows ScholarWise features
- Quick navigation buttons

### Dashboard
- Shows student profile summary
- Lists eligible schemes
- Displays total benefit amount
- Quick action buttons

### Eligibility Wizard
- Collects: Name, Age, Gender, District
- Collects: Community, First Gen, Disability, Govt School
- Collects: Income, Marks
- Collects: Course, Institution, Year of Study
- Progress bar + step navigation

### Results Page
- Tab 1: Eligible schemes (with benefits)
- Tab 2: Not eligible (with reasons)
- Filter & sort options
- Individual scheme detail cards

### Best Benefit Page
- Total benefit amount (large card)
- Selected schemes list (with why selected)
- Why not other schemes explanation
- Next steps sidebar
- FRIYEN tips

### Documents Page
- All required documents consolidated
- Scheme mapping (which doc for which scheme)
- Collection checklist
- Portal links for applications
- Preparation instructions

### Scheme Explorer
- Search across 10 schemes
- Filter by category
- Filter by benefit type
- Individual scheme cards
- "Check Eligibility" CTAs

---

## 🤖 FRIYEN Panel

Located on right side of every page:

### Features
- Chat history preserved
- Real-time responses
- Action buttons support
- Message timestamps
- Typing indicator
- Auto-scroll to latest

### How to Use
1. Type your question
2. Press Enter or click Send
3. FRIYEN responds from backend
4. Chat history saves in session

### Example Prompts
```
"What scholarships am I eligible for?"
"Explain the conflict between these schemes"
"What documents do I need?"
"How much can I get in total?"
"What should I apply for first?"
```

---

## 🎨 Customization

### Change Theme Colors
Edit `frontend/tailwind.config.js`:
```javascript
extend: {
  colors: {
    indigo: { ... }  // Change primary color
  }
}
```

### Add More Schemes
Edit `frontend/src/services/demoData.ts`:
```typescript
export const SCHEMES_DATABASE = [
  // Add new scheme object here
  {
    schemeId: 'new_scheme',
    name: '...',
    // ... other properties
  }
]
```

### Add Demo Personas
Edit `frontend/src/services/demoData.ts`:
```typescript
export const DEMO_PERSONAS = [
  // Add new persona here
]
```

### Change API Base URL
Edit `frontend/src/services/frivenAPI.ts`:
```typescript
const API_BASE_URL = 'http://your-backend-url/api'
```

---

## 🐛 Troubleshooting

### "Cannot GET /api/health"
- Backend not running
- Backend on wrong port
- Vite proxy misconfigured
- **Fix**: `python main.py` in root directory

### "Frontend not loading"
- npm install failed
- Port 3000 in use
- Vite crashed
- **Fix**: `npm install` then `npm run dev`

### "Chat not responding"
- Session creation failed
- Backend offline
- API proxy not working
- **Fix**: Check backend health first

### "Eligibility results empty"
- Profile not saved properly
- Student data missing
- Eligibility engine bug
- **Fix**: Try demo persona first

### TypeScript errors
- Missing types
- Version mismatch
- **Fix**: `npm install` then restart dev server

---

## 📊 Performance Tips

### For Development
```bash
npm run dev  # Hot reload, faster iteration
```

### For Production
```bash
npm run build     # Creates optimized dist/
npm run preview   # Test production build locally
```

### Browser DevTools
- React Developer Tools extension
- Network tab to see API calls
- Console for error messages
- Lighthouse for performance audit

---

## 🔐 Environment Setup

### No .env Needed
Frontend works with:
- Hardcoded backend URL (localhost:8000)
- No API keys required
- No secrets stored

### For Production Deployment
Add `.env.production`:
```
VITE_API_URL=https://your-backend-url/api
```

Then update `frivenAPI.ts`:
```typescript
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'
```

---

## 📱 Mobile Testing

### Test Responsive Design
```bash
# Chrome DevTools: Ctrl+Shift+M (or Cmd+Shift+M on Mac)
# Test breakpoints:
# - 320px (mobile)
# - 768px (tablet)
# - 1024px+ (desktop)
```

### Touch Testing
- All buttons 44px+ size
- Proper spacing for finger taps
- Mobile-friendly modals

---

## 🌐 Browser Support

### Tested & Working
- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+

### Not Supported
- ❌ IE 11 (use modern browsers)

---

## 📚 Learn More

### Frontend Architecture
Read: `frontend/BUILD_PLAN.md`

### Complete Build Details
Read: `FRONTEND_BUILD_COMPLETE.md`

### Backend Integration
Read: `backend/README.md` (if exists)

### Deployment Guide
Read: `DEPLOYMENT.md`

---

## 🆘 Need Help?

### Check These First
1. Backend running? → `curl http://localhost:8000/api/health`
2. Frontend running? → Check terminal for `Local: http://localhost:3000`
3. No console errors? → Open DevTools (F12)
4. Network calls working? → Check Network tab in DevTools

### Common Issues Checklist
- [ ] Node.js 18+ installed
- [ ] Dependencies installed (`npm install`)
- [ ] Backend running on port 8000
- [ ] Frontend running on port 3000
- [ ] No firewall blocking
- [ ] Browser cache cleared

---

## 🚀 Next: Run It!

```bash
# Terminal 1: Start Backend
cd /path/to/FRIYEN
python main.py

# Terminal 2: Start Frontend
cd frontend
npm install  # if first time
npm run dev

# Open browser: http://localhost:3000
```

---

**You're all set! 🎉**

The ScholarWise TN platform is ready to use. Try the demo mode first to see everything in action!
