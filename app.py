"""GET /jobs?city=Pune&q=analyst  ->  JSON, newest first. Run: python app.py"""
import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

HERE = os.path.dirname(os.path.abspath(__file__))
JOBS = load(os.path.join(HERE, "data", "jobs.json"))
app = Flask(__name__)


@app.get("/jobs")
def jobs():
    fresher_only = request.args.get("fresher_only", "true").lower() not in ("false", "0", "no")
    results = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"),
                     fresher_only=fresher_only)
    return jsonify({"count": len(results), "jobs": results})


@app.get("/")
def health():
    return jsonify({"status": "ok", "try": "/jobs?city=Pune&q=analyst"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
