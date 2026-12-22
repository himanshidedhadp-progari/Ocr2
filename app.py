from flask import Flask, request, jsonify
import requests
import urllib3
import os

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

RATION_API = "https://osint-api.froxtdevil.workers.dev/api/ration-full-info?key=FREE1MONTH&ration_num={}"

@app.after_request
def add_cors(resp):
    resp.headers["Access-Control-Allow-Origin"] = "*"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type"
    resp.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return resp

@app.route("/api/ration")
def api_ration():
    rc = request.args.get("rc", "").strip()
    if not rc:
        return jsonify({"error": "Missing rc parameter", "credit": "Mayank"}), 400

    try:
        r = requests.get(
            RATION_API.format(rc),
            headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"},
            timeout=30,
            verify=False
        )
        try:
            data = r.json()
        except Exception:
            data = {"raw": r.text}

        if isinstance(data, dict):
            data["credit"] = "Mayank"
        else:
            data = {"data": data, "credit": "Mayank"}

        return jsonify(data)

    except requests.exceptions.Timeout:
        return jsonify({"error": "API timeout", "credit": "Mayank"}), 504
    except Exception as e:
        return jsonify({"error": str(e), "credit": "Mayank"}), 500

@app.route("/")
def home():
    return jsonify({
        "status": "running",
        "credit": "Mayank",
        "usage": "GET /api/ration?rc=YOUR_RATION_NUMBER",
        "example": "/api/ration?rc=218740640864"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
