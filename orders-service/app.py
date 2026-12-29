import os
import psycopg
from flask import Flask, jsonify, Response

app = Flask(__name__)
SERVICE = "Order Service"

def database_ready():
    try:
        with psycopg.connect(
            host=os.environ["DB_HOST"],
            dbname=os.environ["DB_NAME"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            connect_timeout=3
        ) as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                return cursor.fetchone()[0] == 1
    except psycopg.Error:
        return False

@app.get("/")
@app.get("/health")
def health():
    ready = database_ready()
    return jsonify(service=SERVICE, status="ok" if ready else "error",
                   database="connected" if ready else "unavailable"), 200 if ready else 503

@app.get("/metrics")
def metrics():
    value = int(database_ready())
    return Response(
        "# HELP food_database_up Database connection status\n"
        "# TYPE food_database_up gauge\n"
        f"food_database_up {value}\n",
        mimetype="text/plain"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
