"""Test helpers. Deliberately vulnerable for CodeCargo security-alert testing; do not deploy."""
import os
import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/ping")
def ping():
    host = request.args.get("host", "localhost")
    return subprocess.check_output("ping -c 1 " + host, shell=True)


@app.route("/user")
def user():
    name = request.args.get("name", "")
    conn = sqlite3.connect(":memory:")
    rows = conn.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall()
    return str(rows)


@app.route("/fixture")
def fixture():
    path = request.args.get("path", "")
    with open(os.path.join("/tmp/fixtures", path)) as handle:
        return handle.read()
