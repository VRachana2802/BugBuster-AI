<div align="center">

# 🐞 BugBuster AI

### 🚀 AI-Powered Intelligent Software Testing Platform

</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Why BugBuster AI?](#-why-bugbuster-ai)
- [Key Features](#-key-features)
- [Architecture](#-architecture)
- [System Workflow](#-system-workflow)
- [Tech Stack](#-tech-stack)
- [Folder Structure](#-folder-structure)
- [Screenshots](#-screenshots)
- [Installation](#-installation)
- [Environment Variables](#-environment-variables)
- [API Overview](#-api-overview)
- [CI/CD Pipeline](#-cicd-pipeline)
- [Future Enhancements](#-future-enhancements)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgements](#-acknowledgements)
- [Contact](#-contact)

---

## 🔍 Overview

**BugBuster AI** is a next-generation, AI-powered software testing platform designed to help QA engineers and development teams **ship high-quality software faster**. It combines **Large Language Models (LLMs)**, browser automation via **Selenium**, and modern DevOps tooling into a single, cohesive platform that automates the entire testing lifecycle — from **test case generation** to **execution**, **failure analysis**, **bug reporting**, and **CI/CD integration**.

Instead of manually writing hundreds of brittle test scripts, teams can describe application behavior in natural language, let BugBuster AI generate robust automated tests, execute them at scale, and receive intelligent, actionable insights when something breaks.

---

## 💡 Why BugBuster AI?

Modern software teams face a common set of testing challenges:

| Problem | Impact |
|---|---|
| ⏳ Writing test cases manually is slow and repetitive | Slower release cycles |
| 🧩 UI changes constantly break Selenium locators | High test maintenance cost |
| 🔍 Debugging failing tests takes hours | Wasted engineering time |
| 📉 Test coverage gaps go unnoticed | Bugs leak into production |
| 🧾 Bug reports lack context and reproducibility | Slower triage for developers |
| 🔗 CI/CD pipelines are testing-blind | Poor release confidence |

**BugBuster AI solves these problems by:**

- Using **LLMs to auto-generate test cases** from user stories, requirements, or existing UI flows.
- Applying **self-healing logic** to automatically repair broken locators instead of failing outright.
- Performing **AI-driven root cause analysis** on failures instead of raw stack traces.
- **Auto-generating detailed, reproducible bug reports** ready to paste into Jira or GitHub Issues.
- Providing **deep CI/CD integration** so quality gates run automatically on every commit.
- Giving teams a **single dashboard** to track execution history, flaky tests, and quality trends over time.

In short: BugBuster AI turns testing from a bottleneck into a competitive advantage.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🤖 **AI Test Case Generation** | Generate Selenium/Pytest test scripts automatically from plain-English requirements or user stories. |
| 🧪 **Selenium Automation** | Robust, scalable browser automation across Chrome, Firefox, and Edge. |
| 🩹 **Self-Healing Test Suggestions** | AI detects broken locators and suggests/applies fixes automatically. |
| 🧠 **AI Failure Analysis** | Root-cause analysis of test failures with human-readable explanations. |
| 📝 **Automated Bug Report Generation** | Converts failures into structured, reproducible bug reports. |
| 🖼️ **Visual Regression Testing** | Pixel-level UI comparison to catch unintended visual changes. |
| 🔌 **API Testing** | Automated REST API test generation and validation. |
| 🔄 **CI/CD Integration** | Native support for Jenkins and GitHub Actions pipelines. |
| 📊 **Interactive Dashboard** | Real-time visibility into test runs, pass/fail trends, and coverage. |
| 📈 **Analytics** | Historical insights into flaky tests, execution time, and stability. |
| 🗂️ **Execution History** | Full audit trail of every test run with logs and artifacts. |
| 🔔 **Notifications** | Slack/Email alerts on failures, flaky tests, and pipeline status. |
| 🐳 **Docker Support** | Fully containerized for consistent local and CI environments. |
| 🛠️ **Jenkins Integration** | Trigger, monitor, and report test runs directly from Jenkins. |
| ⚙️ **GitHub Actions** | Pre-built workflows for automated PR-based testing. |
| 📄 **PDF & Allure Reports** | Rich, shareable, stakeholder-friendly test reports. |

---

## 🏗️ Architecture

```mermaid
graph TB
    subgraph Client["🖥️ Client Layer"]
        UI["React.js + TypeScript UI"]
    end

    subgraph API["⚙️ Application Layer"]
        GW["FastAPI Gateway"]
        AUTH["JWT Auth Service"]
        AI["AI Engine (OpenAI API)"]
        EXEC["Test Execution Engine"]
    end

    subgraph Automation["🧪 Automation Layer"]
        SEL["Selenium Grid"]
        PYTEST["Pytest Runner"]
    end

    subgraph Data["🗄️ Data Layer"]
        DB[("PostgreSQL")]
        REPORTS["Allure / PDF Reports"]
    end

    subgraph DevOps["🔁 CI/CD Layer"]
        GHA["GitHub Actions"]
        JEN["Jenkins"]
        DOCKER["Docker Containers"]
    end

    UI -->|REST/JSON| GW
    GW --> AUTH
    GW --> AI
    GW --> EXEC
    AI --> EXEC
    EXEC --> SEL
    EXEC --> PYTEST
    SEL --> REPORTS
    PYTEST --> REPORTS
    EXEC --> DB
    REPORTS --> DB
    GHA --> EXEC
    JEN --> EXEC
    DOCKER -.->|hosts| API
    DOCKER -.->|hosts| Automation
```

---

## 🔄 System Workflow

```mermaid
flowchart LR
    A["👤 User"] --> B["🖥️ React UI"]
    B --> C["⚙️ FastAPI Backend"]
    C --> D["🧠 AI Engine"]
    D --> E["🧪 Selenium Execution"]
    E --> F["📄 Report Generation"]
    F --> G[("🗄️ PostgreSQL Database")]
    G --> H["📊 Interactive Dashboard"]
    H --> A
```

---

## 🧰 Tech Stack

| Layer | Technologies |
|---|---|
| **Frontend** | React.js, TypeScript, Tailwind CSS |
| **Backend** | Python, FastAPI, SQLAlchemy |
| **AI Engine** | OpenAI API (LLM-powered test generation & analysis) |
| **Automation** | Selenium, Pytest |
| **Database** | PostgreSQL |
| **Authentication** | JWT (JSON Web Tokens) |
| **Reporting** | Allure Reports, PDF Reports |
| **Containerization** | Docker |
| **CI/CD** | Jenkins, GitHub Actions |

---

## 📁 Folder Structure

```
bugbuster-ai/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── v1/
│   │   │   │   ├── endpoints/
│   │   │   │   │   ├── auth.py
│   │   │   │   │   ├── tests.py
│   │   │   │   │   ├── executions.py
│   │   │   │   │   ├── reports.py
│   │   │   │   │   └── analytics.py
│   │   │   │   └── router.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   └── logging.py
│   │   ├── ai_engine/
│   │   │   ├── test_generator.py
│   │   │   ├── failure_analyzer.py
│   │   │   └── self_healing.py
│   │   ├── automation/
│   │   │   ├── selenium_runner.py
│   │   │   ├── api_test_runner.py
│   │   │   └── visual_regression.py
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── test_case.py
│   │   │   └── execution.py
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── db/
│   │   │   ├── base.py
│   │   │   └── session.py
│   │   └── main.py
│   ├── tests/
│   ├── alembic/
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   │   ├── Dashboard/
│   │   │   ├── TestGenerator/
│   │   │   ├── Execution/
│   │   │   ├── Analytics/
│   │   │   └── Reports/
│   │   ├── hooks/
│   │   ├── services/
│   │   ├── context/
│   │   ├── types/
│   │   └── App.tsx
│   ├── public/
│   ├── package.json
│   └── Dockerfile
│
├── reports/
│   ├── allure-results/
│   └── pdf/
│
├── ci-cd/
│   ├── jenkins/
│   │   └── Jenkinsfile
│   └── github-actions/
│       └── ci.yml
│
├── docker-compose.yml
├── .env.example
├── LICENSE
└── README.md
```

---

## 🖼️ Screenshots

> Add screenshots to a `docs/screenshots/` folder and link them below once available.

| Screen | Description |
|---|---|
| **Landing Page** | Product landing page introducing BugBuster AI |
| **Dashboard** | Real-time overview of test runs, pass/fail trends, and coverage |
| **AI Test Generator** | Interface for generating test cases from natural language |
| **Test Execution** | Live view of Selenium test execution in progress |
| **Failure Analysis** | AI-generated root cause breakdown for failed tests |
| **Analytics** | Historical trends on flaky tests, stability, and execution time |
| **Reports** | Allure and PDF report viewer |

---

## ⚙️ Installation

### ✅ Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- Docker & Docker Compose
- Git

### 📥 Clone Repository

```bash
git clone https://github.com/yourusername/bugbuster-ai.git
cd bugbuster-ai
```

### 🐍 Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### ⚛️ Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

### 🗄️ Database Setup

```bash
# Create database
createdb bugbuster_ai

# Run migrations
cd backend
alembic upgrade head
```

### 🐳 Docker Setup

```bash
docker-compose up --build
```

### ▶️ Run Application

```bash
# Backend available at:
http://localhost:8000

# Frontend available at:
http://localhost:3000
```

---

## 🔐 Environment Variables

Create a `.env` file in the `backend/` directory using the template below:

```env
# ==== Application ====
APP_NAME=BugBuster AI
APP_ENV=development
DEBUG=True

# ==== Database ====
DATABASE_URL=postgresql://postgres:password@localhost:5432/bugbuster_ai

# ==== JWT Auth ====
JWT_SECRET_KEY=your_super_secret_key
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=60

# ==== OpenAI ====
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o

# ==== Selenium ====
SELENIUM_GRID_URL=http://localhost:4444/wd/hub

# ==== Notifications ====
SLACK_WEBHOOK_URL=your_slack_webhook_url
EMAIL_SMTP_HOST=smtp.example.com
EMAIL_SMTP_PORT=587
EMAIL_USERNAME=your_email
EMAIL_PASSWORD=your_password

# ==== Reports ====
ALLURE_RESULTS_DIR=./reports/allure-results
```

---

## 🔌 API Overview

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/v1/auth/register` | Register a new user |
| `POST` | `/api/v1/auth/login` | Authenticate and receive JWT token |
| `POST` | `/api/v1/tests/generate` | Generate AI-powered test cases |
| `GET` | `/api/v1/tests` | List all test cases |
| `POST` | `/api/v1/executions/run` | Trigger test execution |
| `GET` | `/api/v1/executions/{id}` | Get execution status & results |
| `GET` | `/api/v1/executions/{id}/analysis` | Get AI failure analysis for a run |
| `POST` | `/api/v1/reports/generate` | Generate PDF/Allure report |
| `GET` | `/api/v1/analytics/summary` | Get dashboard analytics summary |
| `GET` | `/api/v1/notifications` | Fetch recent notifications |

Full interactive API documentation is available via **Swagger UI** at `/docs` once the backend is running.

---

## 🔁 CI/CD Pipeline

BugBuster AI ships with pre-configured pipelines for both **Jenkins** and **GitHub Actions**, enabling fully automated testing and deployment.

**GitHub Actions** (`ci-cd/github-actions/ci.yml`):
- Runs on every push and pull request
- Installs dependencies and lints code
- Executes backend (Pytest) and frontend (Jest) test suites
- Runs Selenium-based end-to-end tests in headless mode
- Publishes Allure reports as build artifacts
- Builds and pushes Docker images on merge to `main`

**Jenkins** (`ci-cd/jenkins/Jenkinsfile`):
- Declarative pipeline with staged execution: `Build → Test → Analyze → Report → Deploy`
- Integrates with Selenium Grid for distributed test execution
- Publishes Allure and PDF reports to the Jenkins dashboard
- Sends Slack/Email notifications on pipeline failure
- Supports blue-green or rolling deployment strategies

```mermaid
flowchart LR
    A["Commit / PR"] --> B["Lint & Build"]
    B --> C["Unit + API Tests"]
    C --> D["AI-Generated E2E Tests"]
    D --> E["Selenium Execution"]
    E --> F["Allure / PDF Reports"]
    F --> G{"All Tests Pass?"}
    G -- Yes --> H["Deploy to Staging/Prod"]
    G -- No --> I["Notify Team (Slack/Email)"]
```

---

## 🚀 Future Enhancements

- 🎭 **Playwright Support** — Modern cross-browser automation alternative to Selenium
- 🌲 **Cypress Support** — Fast, developer-friendly component and E2E testing
- 🤖 **AI Agents** — Autonomous agents that explore apps and generate test coverage
- 🩹 **Self-Healing Automation** — Fully autonomous locator repair without human review
- ☁️ **Browser Cloud Testing** — Integration with BrowserStack/Sauce Labs for cross-browser coverage
- 📱 **Mobile Testing** — Appium-based automation for Android & iOS
- ☸️ **Kubernetes Deployment** — Production-grade orchestration and auto-scaling
- 🏢 **Multi-Tenant SaaS** — Organization-level isolation for enterprise customers
- 💬 **AI Chat Assistant** — Conversational interface for querying test results and generating tests

---

## 🗺️ Roadmap

- [x] Core AI test generation engine
- [x] Selenium execution engine
- [x] FastAPI backend with JWT auth
- [x] React dashboard (MVP)
- [x] Allure & PDF reporting
- [x] GitHub Actions & Jenkins integration
- [ ] Self-healing locator engine (v2)
- [ ] Visual regression testing module
- [ ] Playwright & Cypress adapters
- [ ] Mobile testing support (Appium)
- [ ] Kubernetes-native deployment
- [ ] Multi-tenant SaaS architecture
- [ ] AI chat assistant for QA teams

---

## 🤝 Contributing

Contributions are welcome and appreciated! To contribute:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m "Add amazing feature"`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

Please read `CONTRIBUTING.md` (coming soon) for coding standards, commit conventions, and the PR review process.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgements

- [OpenAI](https://openai.com/) for LLM capabilities powering the AI engine
- [Selenium](https://www.selenium.dev/) for browser automation
- [FastAPI](https://fastapi.tiangolo.com/) for the high-performance backend framework
- [Allure Framework](https://allurereport.org/) for rich test reporting
- The open-source community for continuous inspiration

---

## 📬 Contact

**Project Maintainer** — Your Name

- 💼 LinkedIn: [linkedin.com/in/yourprofile](https://linkedin.com/in/yourprofile)
- 🐙 GitHub: [github.com/yourusername](https://github.com/yourusername)
- 📧 Email: your.email@example.com

---

<div align="center">

⭐ **If you find BugBuster AI useful, consider giving it a star!** ⭐

</div>
