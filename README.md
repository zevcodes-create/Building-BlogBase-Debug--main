# 📝 BlogBase

A small blog application — built by our team, maintained by contributors like you.

**Level:** 🔴 Advanced
**Stack:** Python (Flask) + SQLite

## What is this?

BlogBase lets users read posts, search, comment, like, and log in. It works —
mostly. A few things are broken, slow, or unsafe. That's where you come in.

## Setup (2 commands)

```bash
pip install -r requirements.txt
python app.py
```

Then open **http://localhost:5000**

The database (`blog.db`) is created and seeded automatically on first run.

## Open Issues

See `ISSUES.md` for the full list (or the GitHub Issues tab if this repo
has been imported into an org). Look for the `good first issue` label if
this is your first contribution.

## How to Contribute

See `CONTRIBUTING.md` for the full workflow: fork → clone → branch → commit
→ push → Pull Request.

## Tech Notes

- `app.py` — all routes
- `seed.py` — creates and fills the SQLite database
- `templates/` — Jinja2 HTML templates
- `static/style.css` — styling

Good luck, contributor. Leave this app better than you found it.
