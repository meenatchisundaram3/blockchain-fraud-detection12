# AEGIS AI — Complete Project Context & ChatGPT Handoff

Use this document as the **Project Instructions / Knowledge File** in ChatGPT (or paste it at the start of a new ChatGPT conversation) so ChatGPT has full context of the project, codebase, ML pipeline, and academic deliverables.

---

## 1. Project Identity
- **Project Name:** AEGIS AI — Real-Time Blockchain Fraud and Rug Pull Detection Using Multi-Chain Machine Learning Ensembles and Graph Forensics
- **Author:** S. Meenatchi Sundaram (Reg. No: `421123106029`), Dept. of Artificial Intelligence & Data Science, IFET College of Engineering (Autonomous), Villupuram, Tamil Nadu, India
- **Supervisor:** Mrs. R. Shalini (Assistant Professor, Dept. of AI & DS)
- **Workspace Root:** `d:\finalyear project`

---

## 2. System Architecture & Tech Stack
### Backend (`backend/`)
- **Framework:** FastAPI (`backend/app/main.py`) with `slowapi` rate limiting, CORS, security headers, and SQLAlchemy DB (`blockchain_fraud_detection.db`) with Alembic migrations (`backend/alembic/`).
- **API v1 Routers (`backend/app/api/v1/`):**
  - `auth.py` — Authentication & JWT
  - `tokens.py` — Smart contract / token risk analysis
  - `wallets.py` — EOA wallet behavioral & graph forensics
  - `dashboard.py` — Telemetry & summary metrics
  - `alerts.py` — Threat alerts
  - `reports.py` — PDF/CSV forensic report generation (`static/reports/`)
  - `search.py` — Search portal
  - `tasks.py` — Background worker tasks (`backend/app/core/worker.py`)
  - `admin.py` — Admin controls
- **Blockchain & ML Modules:**
  - `backend/app/blockchain/` — Multi-chain JSON-RPC telemetry clients (Ethereum, BNB Chain, Polygon, Arbitrum, Base)
  - `backend/app/ml/` — Model inference, SHAP explainability, and Token Authenticity Engine
- **Tests (`backend/tests/`):** Pytest suite (`test_admin.py`, `test_alerts.py`, `test_auth.py`, `test_dashboard.py`, `test_ml.py`, `test_reports.py`, `test_search.py`, `test_tasks.py`, `test_tokens.py`, `test_wallets.py`) + `load_test_locust.py`.

### Frontend (`frontend/`)
- **Stack:** React 19 (`^19.2.7`), TypeScript (`~6.0.2`), Vite (`^8.1.1`), Tailwind CSS v4 (`@tailwindcss/vite`), TanStack React Query, Axios, Recharts, Framer Motion, Lucide React, `react-hook-form` + `zod`, `jspdf` + `html2canvas`.
- **Pages (`frontend/src/pages/`):**
  - `Landing.tsx`, `About.tsx`, `Features.tsx`, `Pricing.tsx`
  - `Login.tsx`, `Register.tsx`, `Profile.tsx`, `Settings.tsx`
  - `Dashboard.tsx`, `TokenAnalyzer.tsx`, `WalletAnalyzer.tsx`, `SearchPortal.tsx`, `Reports.tsx`, `Admin.tsx`, `NotFound.tsx`

### Machine Learning Pipeline (`ml/`)
- **Data & Training:** `ml/generate_data.py`, `ml/train.py`, `ml/data/token_dataset.csv`
- **Saved Artifacts (`ml/models/`):** `active_model.joblib`, `ensemble_models.joblib`, `metrics_report.txt`, `confusion_matrix.png`, `model_comparison_chart.png`
- **Dataset:** 2,400 labeled contracts (1,200 legitimate + 1,200 confirmed scams), evaluated with Stratified 10-Fold Cross-Validation.
- **13-Dimensional Feature Set:**
  1. Liquidity & Market: `x1` Liquidity Locked %, `x2` 24h Trading Volume (log10), `x3` Buy-to-Sell Ratio
  2. Ownership & Distribution: `x4` Developer Wallet Balance %, `x5` Top-10 Holders Share %, `x6` Token Distribution Entropy (Shannon), `x7` Renounced Ownership
  3. Bytecode Security & Simulation: `x8` Source Code Verification, `x9` Proxy Contract (`DELEGATECALL`), `x10` Honeypot Simulation Flag, `x11` Dynamic Transfer Tax %
  4. Temporal: `x12` Token Age in Days, `x13` 24h Transaction Count (log10)
- **Models Evaluated (IEEE Paper Benchmarks):**
  - Random Forest (Champion): **96.45% F1**, **96.12% Precision**, **96.79% Recall**, **96.39% ROC-AUC**, 12.4 ms inference
  - XGBoost: 96.40% F1
  - Gradient Boosting (GBDT): 96.30% F1
  - MLP Neural Network: 96.45% F1
- **Explainability & Forensics:** TreeSHAP feature attribution + DFS cyclic wash-trading & OFAC mixer detection for EOA wallets. End-to-end audit latency < 150 ms (~135.7 ms).

### Deployment & Scripts
- `docker-compose.yml`, `backend/Dockerfile`, `frontend/Dockerfile`, `.github/workflows/docker-publish.yml`
- `start_project.bat`, `stop_project.bat`, `push_docker.bat`

---

## 3. Academic Paper, Diagrams & Reports (`docs/`)
- **IEEE Conference Paper Generator:** `docs/reports/generate_final_human_paper.py`
  - Generates:
    - `docs/reports/AEGIS_AI_IEEE_Research_Paper.md` (6,655 words)
    - `docs/reports/AEGIS_AI_IEEE_A4_Conference_Paper.docx` (10 pages, IEEE A4 2-column with 1-col continuous section breaks for full-width tables/figures, 3 embedded figures, 35 IEEE references, formatted equations)
    - `docs/reports/AEGIS_AI_IEEE_A4_Conference_Paper.pdf` (exported via Word COM)
- **Project Handbook & Guides (`docs/reports/`):**
  - `IFET_Project_Hand_Book_Filled_Report.docx` / `.pdf` (9-week filled handbook)
  - `AEGIS_AI_Project_and_Base_Papers_Abstract&Conclusion.docx` / `.pdf`
  - `REVIEW_2_DEFENSE_GUIDE.md`, `SUNDAR_REVIEW_1_PRESENTATION_SCRIPT.md`, `USER_POINT_OF_VIEW_ARCHITECTURE_GUIDE.md`, `MULTI_MODEL_TRAINING_AND_BENCHMARK_GUIDE.md`
- **Diagrams (`docs/diagrams/`):**
  - `AEGIS_AI_Academic_Block_Diagram.png` / `.pdf` / `_Editable.docx`
  - `Multi_Model_Comparison_Chart.png`, `Multi_Model_Confusion_Matrix.png`
  - `Architecture_Diagram.png`, `Architecture_Diagram_User_POV.png`
- **Presentations (`docs/presentations/`):**
  - `AEGIS_AI_Review_1_Presentation.pptx`, `AEGIS_AI_Review_2_Latest.pptx`, etc.

---

## 4. Instructions for ChatGPT When Continuing
1. Always preserve existing code comments, docstrings, and database schemas unless explicitly asked to modify them.
2. When editing the IEEE paper, edit `docs/reports/generate_final_human_paper.py` and re-run it rather than manually patching the generated `.docx`/`.pdf`.
3. When working on backend/frontend code, follow the existing FastAPI (`backend/app/`) and React 19 + TypeScript (`frontend/src/`) conventions.
4. Keep explanations concise; if asked for viva/guide explanations, simple Tanglish with real-world analogies is preferred.
