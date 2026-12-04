from flask import Flask, render_template, jsonify
from datetime import datetime

app = Flask(__name__)

deployment_history = [
    {
        "version": "v1.0",
        "status": "Success",
        "environment": "Production",
        "time": "Initial Deployment"
    }
]



@app.route("/")
def home():
    return render_template(
        "index.html",
        deployments=deployment_history
    )


@app.route("/api/status")
def status():

    return jsonify({
        "application": "Automated Software Deployment System",
        "status": "Running",
        "pipeline": "Ready",
        "last_checked": datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        )
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    app.run(debug=True)
