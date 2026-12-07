<div align="center">

# 🐞 BugBuster AI

### AI-powered test generation, execution and failure analysis

**FastAPI · React + TypeScript · Selenium · Pytest · OpenAI · Docker · GitHub Actions**

</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Screenshots](#-screenshots)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Tech Stack](#-tech-stack)
- [Getting Started](#-getting-started)
- [Environment Variables](#-environment-variables)
- [API Reference](#-api-reference)
- [Running Tests and CI/CD](#-running-tests-and-cicd)
- [Project Structure](#-project-structure)
- [Project Status and Roadmap](#-project-status-and-roadmap)
- [Troubleshooting](#-troubleshooting)
- [License](#-license)
- [Author](#-author)

---

## 🔍 Overview

**BugBuster AI** is a full-stack testing platform that uses a Large Language Model to turn plain-English requirements into runnable **Pytest + Selenium** test scripts, executes them, and explains failures in readable language instead of raw stack traces.

| Pain point | What BugBuster AI does |
|---|---|
| Writing test scripts by hand is slow | Generates a script from a one-line requirement |
| Failing tests take hours to debug | Produces a root-cause explanation and a ready-to-file bug report |
| Test results are scattered | One dashboard with execution history and pass rate |
| Reports are hard to share | One-click PDF and Allure result export |

> **No OpenAI key needed to try it.** Without a key, the AI engine falls back to template-based generation and rule-based failure analysis, so the whole workflow can be demoed offline.

---

## 🖼️ Screenshots

### Dashboard
Summary of test cases, executions, pass rate and average duration.

![Dashboard](docs/screenshots/dashboard.png)

### AI Test Generator
Describe the behaviour in plain English, choose UI (Selenium) or API, and generate a script.

![AI Test Generator](docs/screenshots/test-generator.png)

### Execution History
Every run with its test, browser, status and duration.

![Execution History](docs/screenshots/executions.png)

### Reports
Export a PDF or Allure result for any finished execution.

![Reports](docs/screenshots/reports.png)

### Generated PDF Report
Status, browser, duration, AI failure analysis and log for one execution.

![PDF Report](docs/screenshots/report-pdf.png)

---

## ✨ Features

**Implemented**

- 🤖 **AI test generation**: plain-English requirement → Pytest + Selenium (UI) or `requests` (API) script, via the OpenAI API with a template fallback
- 🧪 **Test execution**: runs generated scripts with Pytest against a Selenium Grid in the background; a `simulate` mode is included for demos and tests
- 🧠 **AI failure analysis**: root-cause explanation, with a rule-based fallback (detects `NoSuchElement`, `Timeout`, `StaleElement`, `AssertionError`, grid errors)
- 📝 **Bug report generation**: structured Markdown report stored with each failed run
- 🩹 **Locator-fix suggestions**: the analysis endpoint returns suggested sturdier locators (suggestions only, not applied automatically)
- 📊 **Dashboard and analytics**: pass rate, average duration, daily pass/fail data, flaky-test detection
- 📄 **Reports**: PDF export and Allure result files
- 🔐 **JWT authentication** with per-user data isolation
- 🔔 **Notifications**: in-app feed plus optional Slack webhook on failures
- 🐳 **Docker Compose** setup and ⚙️ **CI** with GitHub Actions and a Jenkinsfile

**Building blocks present but not yet wired in:** visual regression (pixel-diff helper), REST API-test helper.

---

## 🔄 How It Works

```mermaid
flowchart LR
    A["User"] --> B["React UI"]
    B --> C["FastAPI backend"]
    C --> D["AI engine<br/>(OpenAI or fallback)"]
    D --> E["Generated Pytest script"]
    E --> F["Execution engine<br/>(Selenium Grid / simulate)"]
    F --> G["Result + AI failure analysis"]
    G --> H[("Database")]
    H --> I["Dashboard · Analytics · Reports"]
```

1. **Generate**: the requirement and optional target URL go to `POST /tests/generate`; the AI engine returns a script stored as a test case.
2. **Run**: `POST /executions/run` queues a run; a background task writes the script to a temp file and runs Pytest.
3. **Analyze**: on failure the log goes to the failure analyzer, which stores an explanation and a bug report and raises a notification.
4. **Review**: the dashboard, analytics and reports pages read from the same database.

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React 18, TypeScript, Vite, Tailwind CSS |
| Backend | Python 3.11+, FastAPI, SQLAlchemy 2, Alembic |
| AI | OpenAI API (optional; offline fallback included) |
| Automation | Selenium, Pytest |
| Database | PostgreSQL (SQLite by default locally) |
| Auth | JWT with bcrypt password hashing |
| Reporting | ReportLab (PDF), Allure result files |
| DevOps | Docker, Docker Compose, GitHub Actions, Jenkins |

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.11 or 3.12** (3.13+ may lack prebuilt wheels for some dependencies)
- **Node.js 18+**
- Git
- Docker Desktop (optional)

### Option A: Run locally

**1. Clone**

```bash
git clone https://github.com/VRachana2802/BugBuster-AI.git
cd BugBuster-AI
```

**2. Backend** (terminal 1)

```bash
cd backend
python -m venv venv
```

```powershell
# Windows PowerShell
venv\Scripts\activate
```
```bash
# macOS / Linux
source venv/bin/activate
```

```bash
pip install -r requirements.txt
python -m uvicorn app.main:app --port 8000
```

Health check: http://127.0.0.1:8000/health · API docs: http://127.0.0.1:8000/docs

**3. Frontend** (terminal 2)

```bash
cd frontend
npm install
npm run dev
```

Open **http://localhost:3000**, click **Register**, and sign in.

**4. Demo mode (no Selenium Grid required)**

Create `backend/.env` containing:

```env
EXECUTION_BACKEND=simulate
```

Restart the backend. Runs complete instantly, and a script containing `assert False` is reported as failed, which is handy for demonstrating failure analysis.

### Option B: Docker Compose

```bash
docker-compose up --build
```

| Service | URL |
|---|---|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 (docs at `/docs`) |
| Selenium Grid | http://localhost:4444 |

### Try the workflow

1. **AI Test Generator** → enter `User can log in with valid credentials`, URL `https://example.com` → **Generate**
2. Click **Run now**
3. **Executions** → see the result of each run
4. **Dashboard** → see the numbers update
5. **Reports** → export a PDF or Allure result

---

## 🔐 Environment Variables

Copy `.env.example` to `backend/.env` and adjust. Every value has a working default for local development.

| Variable | Default | Purpose |
|---|---|---|
| `DATABASE_URL` | `sqlite:///./bugbuster.db` | Database connection |
| `JWT_SECRET_KEY` | `change-me` | **Change this** for anything beyond local use |
| `JWT_EXPIRE_MINUTES` | `60` | Token lifetime |
| `OPENAI_API_KEY` | *(empty)* | Enables LLM generation/analysis; empty = offline fallback |
| `OPENAI_MODEL` | `gpt-4o` | Model used when a key is set |
| `SELENIUM_GRID_URL` | `http://localhost:4444/wd/hub` | Where generated UI tests run |
| `EXECUTION_BACKEND` | `pytest` | `pytest` = real runs, `simulate` = demo mode |
| `SLACK_WEBHOOK_URL` | *(empty)* | Optional failure notifications |
| `ALLURE_RESULTS_DIR` | `./reports/allure-results` | Allure output directory |
| `PDF_REPORTS_DIR` | `./reports/pdf` | PDF output directory |

> Never commit your real `.env` file.

To run **real** UI tests, start a Selenium Grid and keep `EXECUTION_BACKEND=pytest`:

```bash
docker run -p 4444:4444 --shm-size=2g selenium/standalone-chrome
```

---

## 🔌 API Reference

All routes are under `/api/v1`. Everything except register/login requires `Authorization: Bearer <token>`.

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/auth/register` | Create an account |
| `POST` | `/auth/login` | Get a JWT access token |
| `POST` | `/tests/generate` | Generate a test script from a requirement |
| `GET` | `/tests` | List your test cases |
| `GET` | `/tests/{id}` | Get one test case |
| `POST` | `/executions/run` | Queue a test run |
| `GET` | `/executions` | List recent executions |
| `GET` | `/executions/{id}` | Status, log and duration of a run |
| `GET` | `/executions/{id}/analysis` | AI analysis, bug report and locator suggestions |
| `POST` | `/reports/generate` | Create a PDF or Allure result for a finished run |
| `GET` | `/reports/{id}/download` | Download the PDF report |
| `GET` | `/analytics/summary` | Dashboard metrics and daily trend |
| `GET` | `/notifications` | Recent notifications |
| `GET` | `/health` *(no prefix)* | Liveness check |

---

## 🧪 Running Tests and CI/CD

**Backend tests** (simulate mode, no external services needed):

```bash
cd backend
pytest -q
```

**GitHub Actions** (`.github/workflows/ci.yml`): lint, backend tests, frontend build, and Docker image publish on pushes to `main`.

**Jenkins** (`ci-cd/jenkins/Jenkinsfile`): `Build → Test → Analyze → Report → Deploy` pipeline.

---

## 📁 Project Structure

```
BugBuster-AI/
├── backend/
│   ├── app/
│   │   ├── api/v1/endpoints/   # auth, tests, executions, reports, analytics
│   │   ├── ai_engine/          # test_generator, failure_analyzer, self_healing, llm
│   │   ├── automation/         # selenium_runner, api_test_runner, visual_regression
│   │   ├── core/  models/  schemas/  services/  db/
│   │   └── main.py
│   ├── alembic/
│   ├── tests/
│   └── requirements.txt
├── frontend/src/               # pages, components, services, types
├── ci-cd/
├── .github/workflows/ci.yml
├── docs/screenshots/
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## 🗺️ Project Status and Roadmap

**Done**

- [x] AI test generation (OpenAI + offline fallback)
- [x] Test execution engine with background runs and simulate mode
- [x] AI failure analysis and bug-report generation
- [x] FastAPI backend with JWT auth and per-user data isolation
- [x] React dashboard, generator, executions, analytics and reports pages
- [x] PDF and Allure reporting
- [x] Docker Compose, GitHub Actions and Jenkins pipelines

**Planned**

- [ ] Self-healing: automatically apply and re-run with suggested locators
- [ ] DOM-aware generation using the real page HTML
- [ ] Visual regression wired into runs and the UI
- [ ] Email notifications
- [ ] Playwright and Cypress runners

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---|---|
| `pip install` fails building `pydantic-core` or `Pillow` | Use **Python 3.11 or 3.12** and recreate the virtual environment. |
| `uvicorn` is not recognized | Activate the venv first, or run `python -m uvicorn app.main:app --port 8000`. |
| PowerShell blocks `activate` | Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again. |
| Every run fails after ~18 seconds | No Selenium Grid is reachable. Start one, or set `EXECUTION_BACKEND=simulate`. |
| Register does nothing | Make sure the backend is running on port 8000. |

---

## 📄 License

Released under the **MIT License**.

---

## 👩‍💻 Author

**Rachana Valluri**

- 💼 LinkedIn: [linkedin.com/in/vallurirachana](https://www.linkedin.com/in/vallurirachana/)
- 🐙 GitHub: [github.com/VRachana2802](https://github.com/VRachana2802)
- 📧 Email: rachanavalluri6@gmail.com

<div align="center">

⭐ If you find this project useful, consider giving it a star!

</div>
