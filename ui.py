from flask import Flask, request, render_template, redirect
import requests

API_BASE = "http://127.0.0.1:5000"

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("dashboard.html")


@app.route("/create_user", methods=["POST"])
def create_user():
    r = requests.post(f"{API_BASE}/user", json={
        "name": request.form["name"],
        "age": request.form["age"]
    })
    return render_template("result.html", title="User Created", data=r.text)


@app.route("/get_user", methods=["POST"])
def get_user():
    uid = request.form["user_id"]
    r = requests.get(f"{API_BASE}/user/{uid}")
    return render_template("result.html", title="User Info", data=r.text)


@app.route("/delete_user", methods=["POST"])
def delete_user():
    uid = request.form["user_id"]
    r = requests.delete(f"{API_BASE}/user/{uid}")
    msg = "User deleted" if r.status_code == 200 else r.text
    return render_template("result.html", title="Delete User", data=msg)


@app.route("/add_run", methods=["POST"])
def add_run():
    uid = request.form["user_id"]
    r = requests.put(f"{API_BASE}/runs/{uid}", json={
        "date": request.form["date"],
        "time": request.form["time"],
        "distance": request.form["distance"]
    })
    return render_template("result.html", title="Run Added", data=r.text)


@app.route("/list_runs", methods=["POST"])
def list_runs():
    uid = request.form["user_id"]
    r = requests.get(f"{API_BASE}/runs/{uid}")
    return render_template("result.html", title="Run History", data=r.text)


@app.route("/users")
def users():
    r = requests.get(f"{API_BASE}/users")
    return render_template("result.html", title="All Users", data=r.text)


if __name__ == "__main__":
    app.run(port=8000, debug=True)
