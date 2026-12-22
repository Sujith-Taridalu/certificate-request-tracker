# Certificate Request Tracker

A small full-stack app for tracking TLS certificate requests. Users can list requests, submit a new request for a domain, and approve pending requests.

- **Backend:** Python, Flask, PostgreSQL (psycopg2)
- **Frontend:** plain HTML, CSS and JavaScript (no build step)

## Project layout

```
backend/
  app.py            Flask REST API
  requirements.txt
db/
  schema.sql        Table definition
  seed.sql          Optional sample rows
frontend/
  index.html
  main.js
  style.css
```

## Setup

Requires Python 3.10+ and PostgreSQL.

1. Create the database and table:

   ```bash
   createdb certificate_tracker
   psql certificate_tracker -f db/schema.sql
   psql certificate_tracker -f db/seed.sql   # optional sample data
   ```

2. Install and start the API:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r backend/requirements.txt
   python backend/app.py
   ```

   The API listens on `http://127.0.0.1:5001`.

3. Open `frontend/index.html` in a browser.

## Configuration

| Variable | Default | Purpose |
| --- | --- | --- |
| `DATABASE_URL` | `dbname=certificate_tracker` | libpq connection string or `postgresql://` URL |
| `PORT` | `5001` | API port |
| `FLASK_DEBUG` | unset | Set to `1` to enable Flask debug mode locally. Never enable it in production. |

## API

| Method | Path | Body | Result |
| --- | --- | --- | --- |
| GET | `/health` | | `{"status": "ok"}` |
| GET | `/requests` | | All requests, ordered by id |
| GET | `/requests/<id>` | | One request, or 404 |
| POST | `/requests` | `{"domain": "...", "status": "..."}` | Created request (201); 400 if a field is missing |
| PATCH | `/requests/<id>` | `{"status": "..."}` | Updated request; 400 if status is missing, 404 if not found |

## Possible next steps

- Restrict `status` to a fixed set of values (for example PENDING, APPROVED, REJECTED)
- Add automated tests with a disposable test database
- Make the frontend's API base URL configurable

## License

[MIT](LICENSE)
