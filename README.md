# 🌐 Sabro Networks &bull; FTTH Telecom & Operations Management System

<div align="center">

[![CI Pipeline](https://img.shields.io/badge/CI%20Pipeline-Passing-2ea44f?style=flat-square&logo=githubactions&logoColor=white)](https://github.com/sabroservices/Sabro-Networks/actions)
[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-3776ab?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Render Ready](https://img.shields.io/badge/Render-Blueprint%20Enabled-46e3b7?style=flat-square&logo=render&logoColor=white)](https://render.com/)
[![Vercel Ready](https://img.shields.io/badge/Vercel-Serverless%20WSGI-000000?style=flat-square&logo=vercel&logoColor=white)](https://vercel.com/)
[![Tests](https://img.shields.io/badge/Tests-71%2F71%20Passing%20(100%25)-brightgreen?style=flat-square)](#-automated-testing)

**A high-performance operations, ticketing, and billing recovery platform designed specifically for FTTH (Fiber-To-The-Home) Internet Service Providers.**

[Key Features](#-key-features) &bull; [Architecture](#-system-architecture) &bull; [Access Control](#-access-control) &bull; [Deployments](#-deployments) &bull; [Local Setup](#-local-development)

</div>

---

## 🏛️ System Architecture

```mermaid
flowchart TD
    subgraph SabroPortal["Sabro Networks Operations Portal"]
        Admin["Admin / NOC Supervisor\n• Active Outages Telemetry\n• 1-Click Tech Dispatch\n• Staff Duty Roster\n• Zero Billing Clutter"]
        Tech["Complaint Boy (Field Tech)\n• Assigned Fiber Faults\n• Drop Fiber Line Lookup\n• Gamified Tier 1-5 XP Leveling"]
        Recovery["Recovery Boy (Field Collector)\n• Unpaid Dues Queue\n• 1-Click Cash Receipts\n• Friendly Roman Urdu WhatsApp Alerts"]
    end

    Admin -->|"Assigns Ticket"| Tech
    Admin -->|"Reviews Dues"| Recovery
    Tech -->|"Resolves Splice"| DB[("Persistent Database\n(SQLite / Neon PostgreSQL / Turso)")]
    Recovery -->|"Collects Cash"| DB
```

---

## ✨ Key Features

### 1. Dedicated, Role-Segregated Desks
* **NOC Complaints Desk (Admin)**: Focused entirely on open subscriber tickets, optical telemetry indicators, technician dispatch, and engineering duty rosters. Non-operational dealer sync and financial tables are segregated to preserve focus.
* **Technician Desk (Complaint Boy)**: Shows only assigned work orders. Includes drop wire details (FDB box number, pole location, optical fiber core color: Blue, Orange, Green, Brown), resolution notes, and gamified XP progression across 5 technician tiers.
* **Recovery Desk (Recovery Boy)**: Streamlined field collection interface showing pending subscriber dues, one-tap cash collection with automatic 30-day validity extension, and single-click friendly WhatsApp reminders.

### 2. Electric Telecom Orange UI & Dark/White Mode
* **10/10 Signature Theme**: Professional Electric Telecom Orange accents (`#f97316` / `#ea580c`).
* **Instant Dual Theme**: Persistent Dark Mode (`#080c14`) and White/Light Mode (`#f8fafc`) with zero-flicker early bootstrap and keyboard shortcut (`Alt + T`).

### 3. Google Drive Synchronization & Automated Archival
* **Local Drive Mirroring**: Non-blocking SQLite online backup automatically snapshots the live database directly into your linked Windows Google Drive (`G:\My Drive\Sabro Networks` or custom path).
* **Automated Versioned Archives**: Point-in-time timestamped backups are automatically saved into `Backups/`.

### 4. Telecom WhatsApp Automations
* **Polite Bill Reminders**: Short, friendly Roman Urdu messages without technical or hardware jargon.
* **Field Tech Dispatch**: Automatically sends full subscriber location, optical box, and fiber color to field technicians.
* **Customer Restoration Alerts**: Instant resolution confirmations sent to customers upon ticket completion.
* **Defaulters Summary**: Rapid overview of overdue accounts with direct WhatsApp contact buttons.

### 5. Multi-Cloud Deployability (Render + Vercel + Local)
* **Local Execution**: Run locally on port 5000 using standard Python or `START_SABRO_PORTAL.bat`.
* **Render**: Full Blueprint support via `render.yaml`, `Procfile`, and `gunicorn.conf.py`.
* **Vercel**: Serverless execution via `vercel.json` and `api/index.py`.

---

## 🔐 Access Control

On clean initialization, the system provisions **zero dummy data** and **a single unrestricted Main Admin account** (`ahmedbaloch`). Additional role-isolated staff logins (Field Technicians and Recovery Staff) can be created anytime under **Staff & User Logins**.

---

## 🚀 Deployments

### Deploy to Render (Blueprint)
1. Push this repository to your GitHub account.
2. Go to **[render.com](https://render.com/)** and sign in with GitHub.
3. Click **"New +"** &rarr; Select **"Blueprint"**.
4. Choose your `Sabro-Networks` repository. Render automatically reads `render.yaml`.
5. Click **"Apply"** &mdash; your site will be live with SSL and automated CI/CD.

### Deploy to Vercel (Serverless)
1. Connect your repository on **[vercel.com](https://vercel.com/)**.
2. Vercel automatically detects `vercel.json` and routes requests through `api/index.py`.
3. Configure `DATABASE_URL` or `TURSO_DATABASE_URL` in environment variables.

---

## 💻 Local Development

### Prerequisites
* Python 3.10, 3.11, or 3.12
* Git

### Installation
```bash
# 1. Clone the repository
git clone https://github.com/sabroservices/Sabro-Networks.git
cd Sabro-Networks

# 2. Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\activate   # On Windows
source venv/bin/activate  # On Linux / macOS

# 3. Install dependencies
pip install -r requirements.txt

# 4. Initialize clean database schema & single Main Admin
python init_db.py

# 5. Launch the application (or run START_SABRO_PORTAL.bat on Windows)
python app.py
```

The portal will be running locally at **`http://127.0.0.1:5000`**.

---

## 🧪 Automated Testing

All 71 unit, security, and integration tests can be executed locally with:

```bash
python -m unittest discover -s . -p "test_*.py"
```

### Verified Test Criteria
* `[PASS]` Clean digital bill slip verification (zero PPPoE or hardware clutter).
* `[PASS]` Strict role boundary enforcement between Admin, Technician, and Recovery staff.
* `[PASS]` Complete FTTH subscriber lifecycle (Creation, hardware parameters, deposits, edits).
* `[PASS]` 6 Telecom WhatsApp automation endpoints.
* `[PASS]` Gamified technician progression levels (Tiers 1–5).
* `[PASS]` Atomic database backup creation and download integrity.
* `[PASS]` Dual-theme switcher and persistent storage adapters.

---

## 📁 Repository Structure

```text
├── .github/
│   ├── workflows/             # GitHub Actions CI and automated backup
│   └── ISSUE_TEMPLATE/        # Standardized issue and bug report forms
├── api/
│   └── index.py               # Vercel serverless WSGI entrypoint
├── migrations/
│   ├── 001_initial_schema.sql # Standard relational PostgreSQL/SQLite schema
│   └── 002_seed_packages.sql  # 7 FTTH standard packages
├── static/                    # Icons, SVG avatars, logos
├── storage/
│   ├── backup_cli.py          # Automated database dump & archival CLI
│   ├── gdrive_sync.py         # Google Drive live database synchronizer
│   └── r2_client.py           # Cloudflare R2 object storage client
├── templates/                 # Electric Orange HTML views (Dark/Light themes)
├── app.py                     # Main application logic and route handlers
├── db.py                      # Database schema, connection pool & multi-engine support
├── init_db.py                 # CLI database initializer and seeder
├── render.yaml                # Render Blueprint automated deployment config
├── requirements.txt           # Pinned Python package dependencies
├── START_SABRO_PORTAL.bat     # 1-click Windows local launcher
├── vercel.json                # Vercel deployment configuration
├── wsgi.py                    # Production WSGI application instance
└── test_*.py                  # 71-test automated verification suite
```

---

## 📄 License & Attribution

Developed for **Sabro Networks (FTTH)** in partnership with **Vshatkay Solutions Agency**.  
All rights reserved.
