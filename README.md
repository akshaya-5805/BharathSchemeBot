# BharathSchemeBot V6

A dashboard-style scheme discovery and application-preparation project. V6 is a full UI and API rebuild based on the V5 project files.

## Included features

- Dashboard layout with responsive sidebar navigation.
- Scheme directory loaded from one `schemes.json` source of truth.
- Search by name, category, summary, or indicative documents.
- Category and Central / Tamil Nadu filters.
- Scheme detail modal with the existing source link.
- Compare up to three scheme records.
- Preliminary profile information review.
- Gemini-powered assistant through the FastAPI backend.
- Backend URL setting stored in the current browser.
- Privacy and data-quality notices.

## Important limitations

The 24 scheme records were carried forward from V5. They are **not independently verified** in this V6 build. The document list and summary are indicative only. The profile screen checks information completeness and does not calculate actual scheme eligibility. AI responses may be incorrect or incomplete and must be checked against official government sources.

Language selection controls the requested response language for the assistant. It does not mean the entire interface or scheme dataset is fully translated or validated.

No authentication, admin portal, persistent user profiles, or production-grade abuse protection is included. The in-memory demo rate limit is not a security boundary.

## Project files

- `index.html` — dashboard frontend (HTML, CSS, JavaScript).
- `main.py` — FastAPI backend.
- `schemes.json` — single source of truth for the current scheme directory.
- `requirements.txt` — Python dependencies.
- `.gitignore` — local environment exclusions.

## Run locally

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Start the backend

```powershell
uvicorn main:app --reload
```

Backend health: `http://127.0.0.1:8000/`

Interactive API docs: `http://127.0.0.1:8000/docs`

### 4. Serve the frontend

In a second terminal, from the project folder:

```powershell
py -m http.server 5500
```

Open `http://127.0.0.1:5500/`.

The directory loads directly from `schemes.json`. To use the assistant locally, configure the backend URL as `http://127.0.0.1:8000` in the dashboard Settings. For local development, add `http://localhost:5500` and `http://127.0.0.1:5500` to `CORS_ORIGINS` if needed.

## Configure Gemini securely

Set `GEMINI_API_KEY` only in the backend environment. Never put it in `index.html`, `schemes.json`, or GitHub.

PowerShell for a temporary local session:

```powershell
$env:GEMINI_API_KEY="YOUR_KEY"
uvicorn main:app --reload
```

Optional model override:

```powershell
$env:GEMINI_MODEL="gemini-2.5-flash"
```

Do not send your key in chat or commit it to GitHub.

## Existing deployment

The V5 handover identifies the existing GitHub repository and Render service. V6 keeps the same deployment pattern:

- GitHub Pages serves `index.html` and `schemes.json`.
- Render runs the FastAPI service.
- Render build command: `pip install -r requirements.txt`
- Render start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Render environment variables: `GEMINI_API_KEY` and optionally `GEMINI_MODEL`.
- If deploying from GitHub Pages, the default CORS origin in `main.py` includes `https://akshaya-5805.github.io`.

For a different frontend origin, set `CORS_ORIGINS` on Render to a comma-separated list of exact allowed origins.

## API endpoints

- `GET /` — health and configuration presence (does not validate the key).
- `GET /api/schemes` — list/search/filter scheme records.
- `POST /api/eligibility` — profile completeness review only.
- `POST /chat` — Gemini assistant.

## Smoke tests

After starting the backend:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/
Invoke-RestMethod "http://127.0.0.1:8000/api/schemes?scope=Tamil%20Nadu"
```

Eligibility endpoint example:

```powershell
$body = @{
  age_range = "18to25"
  state = "Tamil Nadu"
  occupation = "Student"
  residence = "Rural"
} | ConvertTo-Json

Invoke-RestMethod -Uri http://127.0.0.1:8000/api/eligibility -Method Post -ContentType "application/json" -Body $body
```

Gemini live response testing requires a valid server-side API key, an available model, and remaining API quota. It has not been tested as part of generating this package.
