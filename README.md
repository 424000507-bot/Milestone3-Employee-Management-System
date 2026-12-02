# Integrated Employee Management System (Django + Tkinter)

A full-stack Employee Management System built for **Python 2 – Week 18 Terminal Assessment (Milestone 3)**. It integrates a **Django Web Application** (with MVT architecture, authentication, and REST API endpoints) and a **Tkinter Administrative Desktop Dashboard** connected to a shared **SQLite** database.

---

# Integrated Employee Management System (Django + Tkinter)

A full-stack Employee Management System built for **Python 2 – Week 18 Terminal Assessment (Milestone 3)**. It integrates a **Django Web Application** (with MVT architecture, authentication, and REST API endpoints) and a **Tkinter Administrative Desktop Dashboard** connected to a shared **SQLite** database.

---

## Group Members & Task Distribution

| Member Name | Role | Assigned Components & Code Responsibilities |
| :--- | :--- | :--- |
| **Nabayat, Charisse B.** | Group Leader / Lead Full-Stack & API Integrator | Project architecture (`myproject/settings.py`), REST API endpoints (`myapp/views.py`, `myapp/urls.py`), Django-Tkinter real-time sync testing, and system integration. |
| **Atibagos, Angela G.** | Backend & Database Developer | Database schema and models (`myapp/models.py`), Django admin registration (`myapp/admin.py`), database migrations, and superuser authentication setup. |
| **Gabriel, Sam Jared G.** | Desktop GUI & API Client Developer | Tkinter Admin Dashboard (`admin_dashboard.py`), Treeview data table, form inputs, and `requests` HTTP integration (`GET`, `POST`, `PUT`, `DELETE`). |
| **Ardales, Ma. Jaslene O.** | Web Frontend & Documentation Lead | Web Portal UI templates (`login.html`, `index.html`), user authentication views, system testing, `README.md`, and final project documentation. |
| **Climacosa, Ayron** | QA, Testing & Deployment Lead | End-to-end CRUD and API validation across Web and Tkinter modules, `requirements.txt` dependency verification, GitHub repository setup, and presentation readiness. |

---

## System Architecture & Features
- **Django Web Portal (`http://127.0.0.1:8000/`):**
  - Staff/Admin Authentication (`@login_required` protection).
  - Web-based employee registration and live directory table.
- **Django Admin Panel (`http://127.0.0.1:8000/admin/`):**
  - Superuser backend for managing user accounts, permissions, and employee database records.
- **REST API Endpoints (`/api/employees/`):**
  - Supports full CRUD operations (`GET`, `POST`, `PUT`, `DELETE`) in JSON format.
- **Tkinter Desktop Admin Dashboard (`admin_dashboard.py`):**
  - Connects to the Django backend using Python's `requests` library.
  - Supports adding, updating, deleting, and refreshing employee records in real time.

---

## Fresh Start Setup & Installation Guide

### 1. Create and Activate Virtual Environment
Open a terminal inside the project root directory and run:
```powershell
python -m venv venv
venv\Scripts\activate

## Value Integration (TANGLAW Values)
- **Transparency & Accountability:** Every employee record update or deletion via the Tkinter Admin Dashboard or Web Portal is immediately synchronized and logged in the shared database, while role-based authentication (`@login_required` and Django Admin staff permissions) ensures only authorized personnel can modify sensitive records.
- **Service & Efficiency (Malasakit sa Trabaho):** By unifying desktop administration and a self-service web directory into one real-time system, HR personnel and staff save time, eliminate redundant manual encoding, and reduce data discrepancies.
- **Innovation & Adaptability:** Combining a lightweight Tkinter desktop client with a modern Django RESTful backend demonstrates practical full-stack architecture tailored for local organizations transitioning from legacy desktop tools to web-enabled systems.

---

## System Architecture & Features
- **Django Web Portal (`http://127.0.0.1:8000/`):**
  - Staff/Admin Authentication (`@login_required` protection).
  - Web-based employee registration and live directory table.
- **Django Admin Panel (`http://127.0.0.1:8000/admin/`):**
  - Superuser backend for managing user accounts, permissions, and employee database records.
- **REST API Endpoints (`/api/employees/`):**
  - Supports full CRUD operations (`GET`, `POST`, `PUT`, `DELETE`) in JSON format.
- **Tkinter Desktop Admin Dashboard (`admin_dashboard.py`):**
  - Connects to the Django backend using Python's `requests` library.
  - Supports adding, updating, deleting, and refreshing employee records in real time.

---

## Fresh Start Setup & Installation Guide

### 1. Create and Activate Virtual Environment
Open a terminal inside the project root directory and run:
```powershell
python -m venv venv
venv\Scripts\activate

## Value Integration (TANGLAW Values)
- **Transparency & Accountability:** Every employee record update or deletion via the Tkinter Admin Dashboard or Web Portal is immediately synchronized and logged in the shared database, while role-based authentication (`@login_required` and Django Admin staff permissions) ensures only authorized personnel can modify sensitive records.
- **Service & Efficiency (Malasakit sa Trabaho):** By unifying desktop administration and a self-service web directory into one real-time system, HR personnel and staff save time, eliminate redundant manual encoding, and reduce data discrepancies.
- **Innovation & Adaptability:** Combining a lightweight Tkinter desktop client with a modern Django RESTful backend demonstrates practical full-stack architecture tailored for local organizations transitioning from legacy desktop tools to web-enabled systems.
