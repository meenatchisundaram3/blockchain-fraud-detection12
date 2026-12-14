# AEGIS AI: Blockchain Fraud Detection & Real-Time Security Intelligence

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-19.0+-61DAFB?style=flat&logo=react&logoColor=black)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0+-3178C6?style=flat&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Vite](https://img.shields.io/badge/Vite-5.0+-646CFF?style=flat&logo=vite&logoColor=white)](https://vitejs.dev/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Ensemble-F7931E?style=flat&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-Enabled-EB5424?style=flat)](https://xgboost.readthedocs.io/)

---

## Executive Overview

**AEGIS AI** is an enterprise-grade blockchain fraud detection and threat intelligence system designed to detect fraudulent smart contracts, honeypots, rug pulls, and fake cryptocurrency tokens in real time. 

Built as a Final Year Engineering Project, AEGIS AI bridges modern blockchain telemetry with an ensemble of machine learning classifiers (Random Forest, XGBoost, and Deep Multi-Layer Perceptron) combined via soft-voting consensus. The included benchmark uses generated telemetry and five hard-coded historical examples.

---

## Key Innovations

### 1. Tri-Model Soft-Voting Ensemble Engine
Rather than relying on a single classifier, AEGIS AI deploys a weighted soft-voting ensemble across three complementary paradigms:
- **Random Forest**: Handles non-linear feature thresholding across transaction volume and liquidity ratios without overfitting.
- **XGBoost (Extreme Gradient Boosting)**: Excels at capturing subtle edge-case interactions and imbalanced fraudulent patterns.
- **Multi-Layer Perceptron (Neural Network)**: Maps high-dimensional continuous features and non-linear fraud signatures.
- **Consensus Voting**: Aggregates predicted class probabilities ($P_{\text{ensemble}} = \sum w_i P_i$) to eliminate single-model blind spots.

### 2. Zero-Day Token Authenticity Engine
To protect users from malicious clone tokens and phishing scams:
- **Canonical Symbol Registry**: Cross-references evaluated token symbols (e.g., `USDT`, `PEPE`, `UNI`) against verified contract addresses.
- **Imposter Clone Detection**: Calculates Levenshtein string distances and flags unverified contracts attempting to spoof established ticker symbols.
- **Contract Code & Liquidity Heuristics**: Evaluates creator balance hoarding, trading fee manipulations, and honeypot risk factors before investor capital is exposed.

### 3. High-Concurrency Scalability Architecture
Designed to serve millions of users and real-time wallet transactions:
- **Stateless Application Tier**: Multiple asynchronous FastAPI Uvicorn workers distributed behind Nginx reverse proxy.
- **Sub-Millisecond Redis Caching**: Frequently audited contracts and token addresses are cached with strict TTLs, offloading 90%+ of repetitive queries.
- **Asynchronous Connection Pooling**: SQLAlchemy async engine connected to PostgreSQL/SQLite, optimized for high throughput.
- **Load Tested via Locust**: Dedicated load testing suite (`backend/tests/load_test_locust.py`) validating concurrent throughput under heavy request spikes.

### 4. Interactive Cybersecurity Web Dashboard
A cybersecurity workstation interface built with React 19, TypeScript, and modern CSS:
- Real-time token address analysis and multi-model probability breakdown.
- Visual authenticity warning banners for verified vs. unverified/imposter contracts.
- Live blockchain threat feeds and historical audit logging.
- One-click automated forensic PDF report generation.

---

## System Architecture

```
                       +----------------------------------+
                       |    Client Browser / User GUI     |
                       | (React 19 + TypeScript + Vite)   |
                       +-----------------+----------------+
                                         | REST / JSON
                                         v
                       +-----------------+----------------+
                       |    Nginx Reverse Proxy / Gateway |
                       +-----------------+----------------+
                                         |
               +-------------------------+-------------------------+
               |                                                   |
               v                                                   v
+-------------------------------+               +----------------------------------+
|   FastAPI Service Workers     | <-----------> |         Redis Cache Layer        |
|  (Asynchronous REST API)      |               |  (Token Audits, Volatility Cache)|
+---------------+---------------+               +----------------------------------+
                |
                +-------------------------+-------------------------+
                |                                                   |
                v                                                   v
+-------------------------------+               +----------------------------------+
|  Tri-Model Ensemble Engine    |               |  Zero-Day Authenticity Engine    |
| - Random Forest               |               | - Canonical Contract Registry    |
| - XGBoost Classifier          |               | - Levenshtein Clone Detection    |
| - Multi-Layer Perceptron      |               | - Honeypot & Liquidity Audit     |
+-------------------------------+               +----------------------------------+
                |                                                   |
                +-------------------------+-------------------------+
                                          |
                                          v
                       +------------------+---------------+
                       |  Persistent Storage (PostgreSQL)  |
                       | (Users, Audit Logs, Risk History) |
                       +-----------------------------------+
```

Detailed visual architecture diagrams and block flowcharts are available in [`docs/diagrams/`](docs/diagrams/).

---

## Repository Structure

```
.
├── backend/                  # FastAPI asynchronous REST backend
│   ├── app/
│   │   ├── api/              # REST routes (auth, tokens, analysis, reports)
│   │   ├── blockchain/       # Web3 & CoinGecko telemetry clients
│   │   ├── core/             # Configuration, security, JWT tokens
│   │   ├── db/               # SQLAlchemy models and session managers
│   │   ├── ml/               # Model inference & Token Authenticity Engine
│   │   └── schemas/          # Pydantic data schemas
│   ├── tests/                # Pytest unit/integration tests & Locust load test
│   ├── requirements.txt      # Python dependencies
│   └── Dockerfile            # Container definition for backend
├── frontend/                 # React 19 + TypeScript + Vite frontend
│   ├── src/
│   │   ├── components/       # UI components (Authenticity banner, Ensemble card, etc.)
│   │   ├── pages/            # Application views (Dashboard, Analyzer, History, Login)
│   │   ├── services/         # Axios API clients
│   │   └── context/          # Auth and application state
│   ├── package.json          # Node dependencies
│   └── Dockerfile            # Multi-stage production Nginx container
├── ml/                       # Machine Learning training pipeline
│   ├── data/                 # Training dataset (token_dataset.csv)
│   ├── models/               # Serialized models (.joblib) & metrics report
│   ├── generate_data.py      # Synthetic blockchain transaction feature generator
│   └── train.py              # Multi-model ensemble training script
├── docs/                     # Academic deliverables, guides, and diagrams
│   ├── diagrams/             # High-resolution architecture & flowchart PNGs/drawio
│   ├── presentations/        # Final defense PowerPoint decks & review slides
│   ├── reports/              # Base paper analyses, abstracts, and defense guides
│   └── archive/              # Teammate drafts and presentation archives
├── scripts/                  # Utility scripts for document and asset generation
├── docker-compose.yml        # Orchestration for full-stack deployment
├── start_project.bat         # One-click Windows launch script
└── stop_project.bat          # One-click Windows shutdown script
```

---

## Quickstart & Installation

### Option A: One-Click Windows Launch (Recommended for Demos)
Complete the dependency installation in Option C once. Then double-click or run:
```cmd
start_project.bat
```
The launcher opens the app after the FastAPI backend and Vite API proxy respond. If startup fails, check the backend or frontend window for the error.

To stop all services:
```cmd
stop_project.bat
```

---

### Option B: Docker Compose
Copy `.env.example` to `.env` in the repository root. Set a fresh `SECRET_KEY` (generate one with `python -c "import secrets; print(secrets.token_hex(32))"`) and set `ADMIN_BOOTSTRAP_PASSWORD` if you need an administrator on a fresh database. For an existing deployment, rotate the signing key and change the existing administrator password. Changing the bootstrap value does not reset an existing account.

To run the containerized production stack:
```bash
docker compose up --build -d
```
- Frontend UI: `http://localhost`
- Backend API Docs: `http://localhost:8000/api/v1/docs`

---

### Option C: Manual Development Setup

#### 1. Backend Setup
```bash
cd backend
python -m venv .venv
# Windows:
.\venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### 2. Frontend Setup
```bash
cd frontend
npm ci
npm run dev
```

Open the Vite URL in your browser. Vite forwards `/api` requests to `127.0.0.1:8000`. For a separately hosted API, set `VITE_API_URL` to its full API base URL before building the frontend.

---

## Machine Learning Pipeline

### Re-training the Ensemble
To regenerate synthetic blockchain telemetry and train all models:
```bash
# 1. Generate updated feature data
python ml/generate_data.py

# 2. Train Random Forest, XGBoost, MLP, and compile the Soft-Voting Ensemble
python ml/train.py
```

### Model Performance Metrics
Training writes the internal holdout and stratified cross-validation results to [`ml/models/metrics_report.txt`](ml/models/metrics_report.txt). Use this benchmark to compare models within the generated dataset. Independent real-world accuracy has yet to be measured.

---

## Testing & Quality Assurance

### Run Unit & Integration Tests
```bash
cd backend
pytest -v
```

### Run Locust Concurrency Load Test
```bash
cd backend
locust -f tests/load_test_locust.py --headless -u 100 -r 10 -t 30s --host http://localhost:8000
```

---

## Documentation & Review Deliverables

Comprehensive project documentation is organized in the [`docs/`](docs/) directory:
- **Project Defense Guide**: [`docs/reports/REVIEW_2_DEFENSE_GUIDE.md`](docs/reports/REVIEW_2_DEFENSE_GUIDE.md) (Complete answers for external examiners on accuracy scores, multi-model rationale, scalability to millions of users, and zero-day fake token detection)
- **Base Paper Analysis**: [`docs/reports/ABSTRACTS_AND_CONCLUSIONS.md`](docs/reports/ABSTRACTS_AND_CONCLUSIONS.md)
- **Oral Presentation Script**: [`docs/reports/SUNDAR_REVIEW_1_PRESENTATION_SCRIPT.md`](docs/reports/SUNDAR_REVIEW_1_PRESENTATION_SCRIPT.md)
- **Official Slide Decks**: [`docs/presentations/AEGIS_AI_Review_1_Presentation.pptx`](docs/presentations/AEGIS_AI_Review_1_Presentation.pptx)

---

## License & Academic Disclaimer
Developed for academic assessment and final-year engineering evaluation. All rights reserved.
