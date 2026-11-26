# ISPR - Daily News & Media Monitoring Platform

A real-time command & control media monitoring dashboard tracking **75 authentic Bangladesh, Regional, International, and Official channels** across customizable monitoring sectors.

## Repository Contents (12 Files)
1. `index.html` - Complete single-file web application & UI
2. `app.py` - Python FastAPI server & CORS-free RSS proxy (`/api/rss`)
3. `requirements.txt` - Python dependencies
4. `Dockerfile` - Container build configuration
5. `docker-compose.yml` - Local/server container orchestration
6. `render.yaml` - Render cloud deployment blueprint
7. `Procfile` - Railway / Heroku process runner
8. `.gitignore` - Git repository exclusions
9. `.env.example` - Environment configuration template
10. `sources.json` - Structured 75-channel RSS catalogue
11. `README.md` - Documentation & deployment guide
12. `.github/workflows/deploy.yml` - GitHub Pages & CI verification workflow

## Quick Start (Local Python)
```bash
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```
Open `http://localhost:8000` in your browser.