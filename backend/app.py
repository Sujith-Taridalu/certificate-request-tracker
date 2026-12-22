import os

import psycopg2
from flask import Flask, request
from flask_cors import CORS
from psycopg2.extras import RealDictCursor

DATABASE_URL = os.environ.get("DATABASE_URL", "dbname=certificate_tracker")

app = Flask(__name__)
CORS(app)


def run_query(sql, params=(), fetch="all"):
    conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)
    try:
        with conn, conn.cursor() as cur:
            cur.execute(sql, params)
            return cur.fetchall() if fetch == "all" else cur.fetchone()
    finally:
        conn.close()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/requests")
def list_requests():
    return run_query("SELECT * FROM certificate_requests ORDER BY id;")


@app.get("/requests/<int:request_id>")
def get_request(request_id):
    item = run_query(
        "SELECT * FROM certificate_requests WHERE id = %s;", (request_id,), fetch="one"
    )
    if item:
        return item
    return {"error": "Request not found"}, 404


@app.post("/requests")
def create_request():
    data = request.get_json(silent=True) or {}
    domain = data.get("domain")
    status = data.get("status")
    if not domain or not status:
        return {"error": "domain and status are required"}, 400

    item = run_query(
        "INSERT INTO certificate_requests (domain, status) VALUES (%s, %s) RETURNING *;",
        (domain, status),
        fetch="one",
    )
    return item, 201


@app.patch("/requests/<int:request_id>")
def update_request(request_id):
    data = request.get_json(silent=True) or {}
    status = data.get("status")
    if not status:
        return {"error": "status is required"}, 400

    item = run_query(
        "UPDATE certificate_requests SET status = %s WHERE id = %s RETURNING *;",
        (status, request_id),
        fetch="one",
    )
    if item:
        return item
    return {"error": "Request not found"}, 404


if __name__ == "__main__":
    app.run(
        port=int(os.environ.get("PORT", "5001")),
        debug=os.environ.get("FLASK_DEBUG") == "1",
    )
