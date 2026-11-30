# Student Notes - Cloud Deployment (ALA)

Flask web app deployed on Render (compute), with Supabase Postgres (storage).

## Setup
1. Run `schema.sql` in the Supabase SQL Editor.
2. Set environment variables `SUPABASE_URL` and `SUPABASE_KEY`.
3. Local run: `pip install -r requirements.txt` then `python app.py`

## Render settings
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Instance Type: Free
