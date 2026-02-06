# Quiz4 Project (Django + React)

A simple full‑stack project with a Django REST backend and a React frontend. The backend exposes project/task APIs secured with JWT, and the frontend is a Create React App client.

# FRONTEND REPO LINK #

https://github.com/Yversonnn/Quiz4.git

## Tech Stack

- **Backend:** Django 6, Django REST Framework, SimpleJWT, SQLite
- **Frontend:** React (Create React App)

## Project Structure

```
backend/         Django project (API)
frontend/        React app (UI)
```

## Prerequisites

- **Python** 3.10+ (recommended)
- **Node.js** 18+ and npm

## Backend Setup (Django)

From the repo root:

1. Create and activate a virtual environment:
   - Windows (PowerShell):
     - `python -m venv venv`
     - `./venv/Scripts/Activate.ps1`
2. Install backend dependencies:
   - `pip install django djangorestframework djangorestframework-simplejwt django-cors-headers`
3. Apply migrations:
   - `python backend/manage.py migrate`
4. (Optional) Create an admin user:
   - `python backend/manage.py createsuperuser`
5. Start the backend server:
   - `python backend/manage.py runserver`

The API will be available at:

- http://127.0.0.1:8000/

## Frontend Setup (React)

From the repo root:

1. Install dependencies:
   - `cd frontend`
   - `npm install`
2. Start the frontend dev server:
   - `npm start`

The app will be available at:

- http://localhost:3000/

## API Endpoints

Base URL: `http://127.0.0.1:8000/`

- `GET /` → API routes list
- `GET /api/v1/projects/` → list projects
- `GET /api/v1/projects/<id>` → project details
- `GET /api/v1/projects/create/` → list project creations
- `GET /api/v1/projects/<id>/task/create/` → list task creations
- `POST /users/login/` → obtain JWT tokens (SimpleJWT)

> **Auth:** All API routes require authentication by default. Use `/users/login/` to obtain an access token and send it as `Authorization: Bearer <token>`.

## Notes

- The backend uses SQLite at [backend/db.sqlite3](backend/db.sqlite3).
- CORS is enabled for all origins in development.

## Common Commands

### Backend

- Run server: `python backend/manage.py runserver`
- Migrate DB: `python backend/manage.py migrate`
- Create admin: `python backend/manage.py createsuperuser`

### Frontend

- Start dev server: `npm start`
- Build: `npm run build`
- Test: `npm test`
