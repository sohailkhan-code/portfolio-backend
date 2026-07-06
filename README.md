# Sohail Khan Portfolio — Backend (Phase 2)

FastAPI + PostgreSQL backend. Right now it powers one thing: the contact form
(`POST /api/contact`), saving submissions to PostgreSQL. Built with a modular
structure so JWT admin (Phase 3) and the RAG chatbot (Phase 4) can be added
without restructuring anything.

## Folder structure
```
backend/
  app/
    main.py           # FastAPI app, CORS, router registration
    config.py          # Settings loaded from .env (pydantic-settings)
    database.py        # SQLAlchemy engine/session
    models/
      message.py        # ContactMessage table
    schemas/
      contact.py         # Request/response validation (Pydantic)
    routers/
      contact.py          # POST /api/contact endpoint
    services/
      contact_service.py   # DB logic, kept separate from the route
  alembic/               # Migrations
  requirements.txt
  .env.example
```

---

## Setup in VS Code — step by step

### 1. Open the folder
- Extract this zip, open the `backend` folder in VS Code (`File → Open Folder`)
- Install the **Python extension** (Microsoft) if you don't have it — VS Code will prompt you

### 2. Create a virtual environment
Open VS Code's terminal (`` Ctrl+` ``) and run:
```bash
python3 -m venv venv
```
Activate it:
- **Windows (PowerShell):** `venv\Scripts\Activate.ps1`
- **Mac/Linux:** `source venv/bin/activate`

VS Code will usually pop up "Select a Python interpreter" — pick the one inside `venv`
(bottom-right corner of VS Code also shows/lets you change this).

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Get a PostgreSQL database
You don't need to install Postgres locally — easiest path is a free cloud database:
- **Neon** (https://neon.tech) or **Supabase** (https://supabase.com) — both have a free tier
- Sign up → create a project → copy the connection string they give you
  (it looks like `postgresql://user:password@host/dbname`)

### 5. Configure environment variables
```bash
cp .env.example .env
```
Open `.env` and paste your database URL. Important: change the prefix from
`postgresql://` to `postgresql+psycopg2://` (SQLAlchemy needs the driver name):
```
DATABASE_URL=postgresql+psycopg2://user:password@host/dbname
CORS_ORIGINS=http://localhost:5173,https://portfolio-buildwithsohail.vercel.app
ENVIRONMENT=development
```
`CORS_ORIGINS` must include your live Vercel URL, or the deployed frontend's
requests will be blocked by the browser.

### 6. Run the migration (creates the `contact_messages` table)
```bash
alembic upgrade head
```

### 7. Run the server
```bash
uvicorn app.main:app --reload
```
- API runs at `http://localhost:8000`
- Interactive docs (auto-generated, try requests right in the browser): `http://localhost:8000/docs`

### 8. Test it
Open `http://localhost:8000/docs`, expand `POST /api/contact`, click "Try it out",
fill in name/email/message, hit Execute — you should get a `201` response.

### 9. Connect the frontend
In the **frontend** project's `.env`, set:
```
VITE_API_URL=http://localhost:8000
```
Restart `npm run dev` in the frontend, submit the contact form — it should now say
"Message sent" instead of "Backend not connected yet".

---

## Deploying the backend (so the live Vercel site can use it)

### Option: Render (free tier, simplest)
1. Push this `backend/` folder to a GitHub repo (separate repo or a subfolder of your monorepo)
2. Go to https://render.com → sign up with GitHub
3. **New → Web Service** → connect your repo
4. Settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables (same as your `.env`): `DATABASE_URL`, `CORS_ORIGINS`, `ENVIRONMENT=production`
   - Use your Neon/Supabase `DATABASE_URL` here (production database)
6. Deploy — Render gives you a URL like `https://sohail-portfolio-api.onrender.com`

### Option: Railway
Same idea — `railway.app` → New Project → Deploy from GitHub repo → add the same
environment variables → Railway auto-detects the start command or you set it manually
in Settings.

### Final step — connect production frontend to production backend
In **Vercel** (frontend project) → Settings → Environment Variables → add:
```
VITE_API_URL=https://sohail-portfolio-api.onrender.com
```
Redeploy the frontend. Now the live contact form on
`https://portfolio-buildwithsohail.vercel.app` saves real messages to Postgres.

---

## Notes
- `is_read` column already exists on the table — it's there for Phase 3 (admin
  dashboard), unused for now.
- CORS is locked to the origins you list in `CORS_ORIGINS` — add any new frontend
  domain there or requests will be silently blocked by the browser.
- Never commit `.env` — it's already in `.gitignore`.
