# MoneyMate - Gen Z Financial Assistant

A microservices-based financial assistant built with FastAPI backend and Streamlit frontend, featuring the premium GigShield aesthetic.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Application

**Option 1: Using Batch Scripts (Windows)**
1. Start Backend: Double-click `start_backend.bat` or run:
   ```bash
   start_backend.bat
   ```
2. Start Frontend: Double-click `start_frontend.bat` or run:
   ```bash
   start_frontend.bat
   ```

**Option 2: Manual Start**
1. Start Backend (Terminal 1):
   ```bash
   python -m uvicorn backend.main:app --host 0.0.0.0 --port 8001 --reload
   ```
2. Start Frontend (Terminal 2):
   ```bash
   streamlit run frontend/Home.py --server.port 8501
   ```

### Access the Application
- **Frontend**: http://localhost:8501
- **Backend API**: http://localhost:8001
- **API Documentation**: http://localhost:8001/docs

## 📁 Project Structure

```
moneymate2.0/
├── backend/
│   ├── main.py              # FastAPI app initialization
│   ├── api.py               # API endpoints
│   ├── ai_service.py        # Vertex AI integration
│   └── data_generator.py    # Transaction data generator
├── frontend/
│   ├── Home.py              # Landing page
│   ├── utils.py             # CSS theme & API client
│   └── pages/
│       ├── 1_Dashboard.py           # Main dashboard with voice input
│       ├── 2_Debt_Strategy.py       # Debt optimizer
│       ├── 3_Forex_Saver.py         # Cross-border payment calculator
│       ├── 4_Subscription_Hacker.py # Subscription negotiation bot
│       ├── 5_Future_Sight.py        # Cash flow prediction
│       └── 6_Autonomous_Agent.py    # Agent launchpad
├── data/
│   └── transactions.csv     # Auto-generated transaction data
├── assets/
│   └── service_account.json # Vertex AI credentials (placeholder)
└── requirements.txt         # Python dependencies
```

## 🎨 Features

### Backend (FastAPI - Port 8001)
- **GET /api/dashboard-stats**: Income, expenses, savings, financial weather
- **POST /api/analyze-voice**: Voice transcription + AI financial advice
- **POST /api/innovations/debt-optimize**: Debt avalanche vs SIP allocation
- **POST /api/innovations/cross-border**: Forex markup comparison
- **POST /api/innovations/predict-cashflow**: 30-day balance projection

### Frontend (Streamlit - Port 8501)
1. **Dashboard**: Stats grid, voice input, AI chat bubble
2. **Debt Strategy**: Debt vs investment optimizer with pie chart
3. **Forex Saver**: Cross-border payment savings calculator
4. **Subscription Hacker**: AI negotiation bot simulation
5. **Future Sight**: 30-day cash flow prediction with line chart
6. **Agent Launchpad**: Autonomous agent sandbox (placeholder)

## 🎨 GigShield Aesthetic
- **Colors**: Deep Purple (#6200EA), Pastel cards (Blue/Yellow/Green)
- **Style**: Glassmorphism, rounded corners, Inter typography
- **Background**: Light Gray (#F3F4F6)

## 🔧 Configuration

### Vertex AI Setup (Optional)
To enable real AI responses instead of mock responses:
1. Get a Google Cloud service account JSON
2. Replace `assets/service_account.json` with your actual credentials
3. Restart the backend

### Port Configuration
- Backend: Port 8001 (configurable in `backend/main.py`)
- Frontend: Port 8501 (configurable in startup scripts)

## 📊 Sample Data
The backend automatically generates 20 realistic transactions for a Gen Z student on startup, including:
- Income: Stipends, freelance payments
- Expenses: Netflix, Spotify, Starbucks, hostel rent, etc.

## 🛠️ Tech Stack
- **Backend**: FastAPI, Uvicorn, Pandas, Google Cloud AI Platform
- **Frontend**: Streamlit, Plotly, Requests
- **AI**: Vertex AI Gemini 1.5 Pro (with mock fallback)

## 📝 Notes
- Voice transcription currently uses mock data. Integrate Google Speech-to-Text for production.
- Agent Launchpad references port 3000 (external React agent - not included).
- Service account JSON is a placeholder - replace with actual credentials.

## 🎯 Future Enhancements
- Real voice transcription integration
- Multiple bank account support
- Investment portfolio tracking
- Bill payment automation
- Mobile app version

---

Built with ❤️ for Indian Gen Z students
