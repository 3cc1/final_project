# Programming Final Project

This project consists of a FastAPI backend and a Flask frontend. Follow the instructions below to set up your local development environment.

## 🚀 Getting Started

### 1. Clone the Project
First, download the project files by cloning the repository from GitHub.
```bash
git clone https://github.com
cd ProgrammingFinalProject
```

### 2. Environment Setup
Create and activate a virtual environment to manage your dependencies.

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
Once the virtual environment is active, install the required libraries.
```bash
pip install -r requirements.txt
```

---

## 🛠 Running the Project

To run the full application, you will need to start both the backend and frontend services in separate terminal windows.

### Backend (FastAPI)
Navigate to the backend directory and start the Uvicorn server with auto-reload enabled.
```bash
cd backend_fastapi
uvicorn app.main:app --reload
```

### Frontend (Flask)
In a new terminal window (ensure the `.venv` is active), navigate to the frontend directory and run the Flask application.
```bash
cd frontend_flask
python run.py
```

---

## 📂 Project Structure
- `backend_fastapi/`: Core API built with FastAPI.
- `frontend_flask/`: Web interface built with Flask.
- `requirements.txt`: List of all project dependencies.