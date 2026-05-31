# 🚀 FlowTask — Premium Django-React Task Workspace

[![React Version](https://img.shields.io/badge/react-v18.3-blue.svg?logo=react&logoColor=white)](https://react.dev/)
[![Django Version](https://img.shields.io/badge/django-v4.2-green.svg?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![DRF API](https://img.shields.io/badge/DRF-REST--API-red.svg?logo=django&logoColor=white)](https://www.django-rest-framework.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**FlowTask** is a state-of-the-art, premium workspace and task management dashboard. Combining a robust **Django REST Framework (DRF)** backend with an immersive, glassmorphic **React 18** frontend, FlowTask offers a highly interactive experience for individuals and sprint teams looking to organize, track, and analyze their productivity in style.

---

## ✨ Features & Visual Highlights

FlowTask is designed to look premium, response-driven, and extremely fluid:

*   🔒 **Secure Multi-User Workspace:** Full Token-Based Authentication. Establish your workspace (Sign Up) or Access your dashboard (Log In) with glassmorphic cards, loading transitions, and real-time Toast notifications.
*   📋 **Three Dynamic Layout Views:**
    1.  **List Workspace:** Interactive list/grid view filtering between All, Active, and Completed items. Displays priority indicators, category badges, and overdue alerts.
    2.  **Kanban Sprint Board:** Full-featured, responsive Kanban board supporting **HTML5 Drag & Drop** across columns (`To Do`, `In Progress`, `In Review`, `Completed`) with interactive progress indicators.
    3.  **Productivity Metrics Dashboard:** Stunning custom-built visual analytics leveraging mathematically-driven SVG elements:
        *   **Productivity Gauge:** An interactive circular radial progress tracker showing the ratio of finished tasks.
        *   **Category Load Distribution:** A pure SVG Pie Chart illustrating task volumes across Work, Personal, Shopping, and Custom categories.
        *   **Priority Allocations:** A native SVG Bar Chart illustrating task distribution by priority weight.
*   ✅ **Deep Nested Checklists:** Build nested checklists (subtasks) directly inside task cards. Mark subtasks complete or delete them with instant workspace database syncing.
*   🏷️ **Smart Categorization & Priority Weighting:** Categorize (`Work 💼`, `Personal 👤`, `Shopping 🛒`, `Other 🏷️`) and prioritize (`Low 🟢`, `Medium 🟡`, `High 🔴`) task blocks with tailored harmony-color coding.
*   ⏳ **Smart Due Dates & Overdue Detection:** Set optional deadlines. Tasks that cross their due dates automatically trigger warning banners and badge adjustments.
*   🔄 **Optimistic UI Updates:** State operations (toggling status, drag & drop, deleting elements) apply instantly to the screen before syncing with the backend, creating an ultra-fast, zero-lag user experience.

---

## 🛠️ Technology Stack

### Backend
*   **Django Web Framework** (v4.2)
*   **Django REST Framework (DRF)** for JSON endpoint distribution
*   **DRF TokenAuthentication** for state-safe RESTful API sessions
*   **CORS Headers** for protected cross-origin React communication
*   **SQLite** (Default local storage out-of-the-box)

### Frontend
*   **React 18** with Hooks (`useState`, `useEffect`, Custom Hooks)
*   **React Context API** (`AuthProvider`, `ToastProvider`) for centralized state management
*   **Axios** for backend HTTP integration
*   **Vanilla CSS** featuring custom HSL variables, fluid glassmorphic backdrops, smooth gradient curves, and interactive micro-animations.

---

## 📂 Directory Structure

```text
to-do/
│
├── backend/
│   └── to_do/
│       ├── core/               # Django application folder (models, views, serializers)
│       │   ├── models.py       # Task & Subtask schemas
│       │   ├── views.py        # REST APIs (Auth, Task, Subtask details)
│       │   └── serializers.py  # Django-JSON models converter
│       │
│       ├── to_do/              # Django core settings & routing urls
│       │   └── settings.py     # Database configs, CORS settings, REST framework setup
│       │
│       ├── manage.py           # Django command utility
│       └── db.sqlite3          # Pre-configured SQLite Database
│
├── frontend/
│   └── to_do/                  # Standard React Application folder
│       ├── public/             # Static public assets
│       └── src/
│           ├── components/     # FlowTask core components
│           │   ├── todoList.js # Main dashboard, views switcher, Kanban layout & SVG analytics
│           │   ├── api.js      # Axios API routes & header interceptors
│           │   └── popUp.js    # Interactive modal dialog confirmations
│           │
│           ├── context/        # Central State Providers
│           │   ├── AuthContext.js
│           │   └── ToastContext.js
│           │
│           ├── App.js          # Core component layout & Provider wrappers
│           ├── App.css         # Component-specific interface rules
│           └── index.css       # Core typography, dark themes, and HSL colors variables
│
└── README.md                   # Repository documentation
```

---

## 🚀 Setup & Installation

Follow these steps to deploy both the Django backend API and the React frontend workspace in your local environment.

### Prerequisites
*   **Python 3.10+** installed
*   **Node.js v18+** & **npm** installed

---

### Step 1: Clone the Repository
```bash
git clone https://github.com/mahabubsheikhriyad/Task-Flow-Website.git
```

---

### Step 2: Configure & Start Backend Server

1.  Navigate into the Django folder:
    ```bash
    cd backend/to_do
    ```

2.  Create and activate a Python virtual environment:
    *   **Windows (Command Prompt / PowerShell):**
        ```bash
        python -m venv .venv
        .venv\Scripts\activate
        ```
    *   **macOS / Linux:**
        ```bash
        python3 -m venv .venv
        source .venv/bin/activate
        ```

3.  Install Django, DRF, and necessary dependencies:
    ```bash
    pip install django djangorestframework django-cors-headers
    ```

4.  Apply database migrations to set up Task, Subtask, and User tables:
    ```bash
    python manage.py migrate
    ```

5.  Start the local Django REST API server:
    ```bash
    python manage.py runserver
    ```
    *   The API server will run at `http://127.0.0.1:8000/`.

---

### Step 3: Configure & Start Frontend Workspace

1.  Open a new terminal session, navigate back to the root `to-do` folder, and go to the React app directory:
    ```bash
    cd frontend/to_do
    ```

2.  Install React workspace packages:
    ```bash
    npm install
    ```

3.  Launch the React development workspace:
    ```bash
    npm start
    ```
    *   Your web browser should automatically open `http://localhost:3000` containing the FlowTask workspace login page.

---

## 🔒 API Endpoints Overview

The backend exposes the following clean DRF API endpoints (all endpoints except `/signup/` and `/login/` require the `Authorization: Token <your_token>` HTTP header):

| Action | HTTP Method | Endpoint | Description |
| :--- | :---: | :--- | :--- |
| **Sign Up** | `POST` | `/api/signup/` | Establish a new workspace account |
| **Log In** | `POST` | `/api/login/` | Request token to access workspace |
| **List Tasks** | `GET` | `/api/tasks/` | Fetch authenticated user's tasks |
| **Create Task** | `POST` | `/api/tasks/` | Deploy a new task to workspace |
| **Update Task** | `PUT` | `/api/tasks/<id>/` | Edit titles, priorities, descriptions, categories |
| **Delete Task** | `DELETE` | `/api/tasks/<id>/` | Remove task entirely |
| **List Subtasks** | `GET` | `/api/subtasks/` | Get user's checklist items |
| **Create Subtask**| `POST` | `/api/subtasks/` | Add nested subtask to a user's task |
| **Update Subtask**| `PUT` | `/api/subtasks/<id>/`| Toggle subtask completion status |
| **Delete Subtask**| `DELETE` | `/api/subtasks/<id>/`| Remove subtask from parent checklist |

---

## 🎨 UI Style Tokens & Aesthetics

FlowTask features a modern dark-mode aesthetic utilizing an **HSL-driven design system** customized via `index.css`:

*   **Glassmorphic Cards:** High-transparency overlay blocks using `backdrop-filter: blur(16px)` and subtle `rgba(255, 255, 255, 0.05)` borders.
*   **Harmonized Accents:** Indigo primary actions (`#6366f1`), combined with custom emerald greens (`#10b981`), amber golds (`#f59e0b`), and crimson reds (`#ef4444`).
*   **Vibrant Charts:** Visually crisp, animated SVGs that adapt automatically to your dashboard sizing.
*   **Typography:** Set using clean, premium Sans-Serif font-families for an polished workspace feel.

---

## 🤝 Contribution Guidelines

We love collaboration! If you'd like to improve FlowTask:
1.  **Fork** this repository.
2.  Create a feature branch (`git checkout -b feature/CoolNewLayout`).
3.  Commit your modifications (`git commit -m 'Add support for calendar-schedules view'`).
4.  Push your changes (`git push origin feature/CoolNewLayout`).
5.  Open a **Pull Request** detailing your upgrades.

---

## 📄 License

This workspace is open-sourced software licensed under the [MIT License](LICENSE).
