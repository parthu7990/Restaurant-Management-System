# 🚀 Production Deployment to Vercel — Task Plan

## Steps

- [x] 1. Inspect & clean stray brace directories (`{gwalia_sweets,templates/`, `templates/{home,...}/`)
- [x] 2. Rewrite `requirements.txt` (fix UTF-16 encoding, add `dj-database-url`, `whitenoise`, `psycopg`)
- [x] 3. Update `gwalia_sweets/settings.py` for production (env vars, PostgreSQL, WhiteNoise, security)
- [x] 4. Update `gwalia_sweets/urls.py` (guard media serving to DEBUG only)
- [x] 5. Create `vercel.json`
- [x] 6. Create `build_files.sh`
- [x] 7. Create `.gitignore` and untrack `db.sqlite3` / `__pycache__`
- [x] 8. Create `.env.example` (sanitized placeholders)
- [x] 9. Add `.gitkeep` files for empty dirs (`static/css`, `static/js`)
- [x] 10. Update `README.md` with Vercel deployment guide
- [x] 11. Add serverless cold-start migration hook to `wsgi.py`
- [x] 12. Run Django checks (`python manage.py check`) — PASSED
- [x] 13. Commit & push to GitHub (`parthu7990/Restaurant-Management-System`) — DONE