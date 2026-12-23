from flask import Flask, jsonify, render_template

app = Flask(__name__)

FACILITIES = [
    {
        "name": "Coimbatore Solar Park",
        "generation_kw": 480,
        "target_kw": 500,
        "status": "Operational"
    },
    {
        "name": "Madurai Solar Park",
        "generation_kw": 210,
        "target_kw": 350,
        "status": "Warning"
    },
    {
        "name": "Tirunelveli Solar Park",
        "generation_kw": 0,
        "target_kw": 400,
        "status": "Offline"
    }
]


@app.route("/")
def dashboard():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "GreenGrid Energy",
        "version": "1.0.0"
    }), 200


@app.route("/api/facilities")
def facilities():
    return jsonify({
        "facilities": FACILITIES,
        "total_facilities": len(FACILITIES),
        "total_generation_kw": sum(f["generation_kw"] for f in FACILITIES),
        "offline_facilities": sum(
            1 for f in FACILITIES if f["status"] == "Offline"
        )
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
