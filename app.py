import os
import yaml
from flask import Flask, jsonify
from pathlib import Path

app = Flask(__name__)

config_path = Path(__file__).with_name("config.yaml")

with config_path.open() as file:
    config = yaml.safe_load(file)

settings = config["application"]


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to DevOps!",
        "application": settings["name"]
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/info")
def info():
    return jsonify({
        "version": settings["version"],
        "environment": os.getenv(
            "APP_ENV", settings["environment"]
        )
    })


if __name__ == "__main__":
    port = int(os.getenv("APP_PORT", settings["port"]))

    app.run(host="127.0.0.1", port=port)
