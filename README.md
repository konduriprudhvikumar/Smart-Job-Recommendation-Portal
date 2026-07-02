# AI Expense Tracker with Receipt Scanner

A complete production-ready, AI-powered expense management system featuring an Android/iOS mobile application, companion web admin portal, and robust machine learning processing from

---

## 🚀 Key Features

- **AI Receipt OCR Scanner**: Capture receipt photos; automatically pre-processes images via OpenCV, runs character recognition using EasyOCR, extracts merchant, date, time, total price, tax, GST, and individual itemized lines.
- **Auto-Categorization**: An ML classifier categorizes transactions (Food, Shopping, Bills, etc.) based on merchant keywords and receipt text.
- **ML Forecasting**: Custom algorithms predict future spending profiles (30 days daily forecast) and savings rates.
- **Fraud & Duplicate Check**: Detects identical receipt uploads and abnormal expenditures compared to average user histories.
- **NLP Chat Assistant**: Interact with your database using natural speech queries (e.g., _"How much did I spend on Food this month?"_).
- **Voice Expense Input**: Pre-fill manual expense entries by speaking or writing natural strings.
- **Web Admin Panel**: Manage users, audit audit logs, clear fraud alerts, and track system KPIs.
- **Offline Caching**: Built with Hive local storage to provide 100% offline support.

---

## 🛠️ Technology Stack

- **Mobile App (Frontend)**: Flutter, Dart, Material 3, Riverpod State Management, Go Router, FL Chart.
- **Backend Web API**: Python FastAPI, SQLAlchemy ORM, JWT, Uvicorn, Python-Multipart.
- **Database**: PostgreSQL.
- **Admin Panel**: React.js, Vite, Tailwind CSS, Recharts, Lucide Icons.
- **Containerization & Hosting**: Docker, Docker Compose, Nginx Reverse Proxy.

---

## 📁 Project Structure

```
├── backend/                   # Python FastAPI Backend
│   ├── auth/                  # Hashing & JWT Security middlewares
│   ├── database/              # PostgreSQL connections and models
│   ├── ml/                    # Classifier training scripts & dataset
│   ├── routers/               # API route endpoints
│   ├── services/              # OpenCV OCR, ML forecasting, AI Chat
│   ├── tests/                 # Backend pytest modules
│   ├── main.py                # FastAPI main app entry
│   └── requirements.txt       # Backend dependencies list
├── frontend/                  # Flutter Mobile Client
│   ├── lib/
│   │   ├── core/              # Network layer, theme configs, router, Hive
│   │   └── features/          # Auth, dashboard, receipts OCR, expenses, AI chat
│   └── pubspec.yaml           # Flutter packages list
├── admin/                     # React Admin Panel
│   ├── src/
│   │   ├── pages/             # Dashboard, Users, Fraud, Receipts metadatas
│   │   └── App.jsx            # React layouts & router shell
│   ├── index.html
│   └── package.json           # React dependencies list
├── docs/                      # Architectural & design documentation
│   └── architecture.md        # Mermaid diagrams (System, ERD, Sequence, Use Case)
├── docker-compose.yml         # Container orchestrations config
├── Dockerfile.backend         # Docker instructions for FastAPI
├── Dockerfile.admin           # Stage-build Nginx instructions for React
└── nginx.conf                 # Nginx proxy mapping client endpoints
```

---

## ⚙️ Local Setup Guide

### Prerequisites

- [Flutter SDK](https://docs.flutter.dev/get-started/install)
- [Node.js v18+](https://nodejs.org/en/download)
- [Python 3.10+](https://www.python.org/downloads/)
- [Docker & Docker Compose](https://docs.docker.com/get-docker/)

### Option A: Run everything with Docker Compose (Recommended)

This runs the PostgreSQL database, FastAPI backend server, and React Admin panel together automatically. Nginx proxies requests on port 80.

1. Spin up the containers:
   ```bash
   docker-compose up --build
   ```
2. Access points:
   - **React Web Admin Dashboard**: `http://localhost/`
   - **FastAPI Swagger Docs**: `http://localhost:8000/docs`
   - **PostgreSQL DB**: `localhost:5432`

---

### Option B: Run Services Manually (Local Development)

#### 1. Setup Backend

1. Go to backend directory and install dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
2. Train the categorization ML models:
   ```bash
   python -m ml.train_models
   ```
3. Start the Uvicorn server:
   ```bash
   uvicorn frommain:app --reload --port 8000
   ```

#### 2. Setup React Admin Panel

1. Navigate to the admin folder:
   ```bash
   cd admin
   npm install
   ```
2. Start the development server (configured to proxy requests to port 8000):
   ```bash
   npm run dev
   ```
3. Open `http://localhost:3000` in your browser. (Login email must contain `admin` and password >= 6 characters).

#### 3. Setup Flutter Mobile App

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   flutter pub get
   ```
2. Launch your Android emulator or plug in your testing device.
3. Start the application:
   ```bash
   flutter run
   ```

---

## 🧪 Testing

### Backend Unit Tests

Execute the pytest suite to check authentication, JWT helpers, and ML lookup behaviors:

```bash
pytest backend/tests/
```

### Flutter App Analyzer & Tests

Run static code analysis and Flutter test runners:

```bash
cd frontend
flutter analyze
flutter test
```
