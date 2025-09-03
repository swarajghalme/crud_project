# Demo Project — Django + DRF + PostgreSQL

A minimal web app for the Full Stack Data Engineer task:

- ✅ CRUD via REST APIs (`Book` model)
- ✅ Third-party API integration (Open-Meteo, no API key) that logs temperature to DB
- ✅ Simple reporting endpoint generating a PNG chart (Books per Author)

---

## 1) Quick Start (Local with SQLite)
Good for a fast run if you don't want PostgreSQL right away.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
export USE_SQLITE=1  # Windows PowerShell: $env:USE_SQLITE=1
python manage.py migrate
python manage.py runserver
```

Open:
- http://localhost:8000/       (root)
- http://localhost:8000/api/books/   (CRUD)
- http://localhost:8000/api/weather/?lat=19.076&lon=72.8777&city=Mumbai
- http://localhost:8000/api/report/

---

## 2) Run with Docker (PostgreSQL)
Recommended for demo parity with submission requirements.

```bash
# Copy environment example
cp .env.example .env

docker compose up --build
```

Open:
- http://localhost:8000/

---

## 3) REST API Endpoints

### Books (CRUD)
- `POST /api/books/` — Create (title, author, published_date)
- `GET /api/books/` — List
- `GET /api/books/{id}/` — Retrieve
- `PUT /api/books/{id}/` — Update (full)
- `PATCH /api/books/{id}/` — Update (partial)
- `DELETE /api/books/{id}/` — Delete

Example:
```bash
curl -X POST http://localhost:8000/api/books/   -H "Content-Type: application/json"   -d '{ "title": "Clean Code", "author": "Robert C. Martin", "published_date": "2008-08-01" }'
```

### Weather Integration
- `GET /api/weather/?lat={lat}&lon={lon}&city={name}`
  - Calls Open-Meteo and **saves** the result into `WeatherLog`

### Report (Visualization)
- `GET /api/report/` — Returns a PNG chart of "Books per Author"

---

## 4) Testing
```bash
# Must be run with USE_SQLITE=1 (or configure a test DB)
export USE_SQLITE=1
python manage.py test
```

---

## 5) Deployment (Render with Docker)
1. Push this repo to GitHub (Public):
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<your-repo>.git
   git push -u origin main
   ```
2. On Render.com:
   - New > Web Service
   - Select your GitHub repo
   - Runtime: Docker
   - Add env vars (from `.env.example`, set `DEBUG=0`, set proper `ALLOWED_HOSTS`)
   - Add a managed PostgreSQL instance and map its credentials to env vars
3. Deploy and grab the live URL for submission.

---

## 6) Tech Choices
- **Django + DRF**: rapid, battle-tested REST APIs
- **PostgreSQL**: reliable relational DB
- **Open-Meteo**: free, no key required
- **matplotlib (Agg)**: server-side chart rendering

---

## 7) Notes
- For quick local dev on Windows without Docker, set `USE_SQLITE=1`. For submission, run with PostgreSQL (Docker or managed).
- Update `ALLOWED_HOSTS` for your deployment domain.
