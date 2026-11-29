# Student Admission CRM — Python Full Stack

End-to-end CRM for student admission management, based on the supplied project synopsis, workflow, ER/database design, activity/use-case diagrams and Lead Management & Follow-up requirements.

## Scope implemented
- JWT login + Admin/Manager/Counsellor-ready role model
- Enquiry/lead management and duplicate mobile validation
- Lead statuses: New, Contacted, Interested, Demo Scheduled, Follow-up, Converted, Not Interested, Lost
- Calling records
- Follow-up queue with Pending/Completed/Rescheduled/Cancelled and modes
- Admission conversion and automatic lead conversion
- Payments
- Courses
- Activity timeline/audit log
- Dashboard KPIs and source/status/course analytics
- REST APIs
- React/Vite responsive dashboard
- MySQL database
- Docker Compose + Nginx production-style deployment

## Run with Docker
1. Copy `.env.example` to `.env` and change secrets/passwords.
2. Run: `docker compose up --build`
3. Open `http://localhost`
4. Login: `admin` / `Admin@123` (change this immediately for real deployment).

## API
`POST /api/token/` login
`GET /api/dashboard/`
`GET/POST /api/enquiries/`
`GET/POST /api/calls/`
`GET/POST /api/followups/`
`GET/POST /api/admissions/`
`GET/POST /api/payments/`
`GET/POST /api/courses/`
`GET /api/activities/`

## Local backend
Create a virtual environment, install `backend/requirements.txt`, configure MySQL, then:
`python manage.py migrate`
`python manage.py seed`
`python manage.py runserver`

For local development without MySQL, set `USE_SQLITE=1` before running these commands. In PowerShell, from the `backend` directory, run `$env:USE_SQLITE="1"` first. Start the frontend separately with `npm run dev` from `frontend`; its Vite server proxies `/api` requests to `http://127.0.0.1:8000` by default. Override this with `VITE_BACKEND_URL` if Django runs elsewhere.

## Production notes
Use HTTPS, a strong secret, rotated database credentials, restricted CORS/ALLOWED_HOSTS, backups, and a managed MySQL instance. The included compose stack is deployment-oriented but still needs environment-specific hardening before internet exposure.

## Architecture
React UI → Nginx → Django REST Framework → MySQL.
