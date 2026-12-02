from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route("/")
def login_page():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    if username == "admin" and password == "admin123":
        return render_template(
            "dashboard.html",
            tasks=tasks
        )

    return "Invalid Login"

@app.route("/add", methods=["POST"])
def add_task():

    task = request.form["task"]

    if task:
        tasks.append(task)

    return render_template(
        "dashboard.html",
        tasks=tasks
    )

@app.route("/delete/<int:index>")
def delete_task(index):

    if index < len(tasks):
        tasks.pop(index)

    return render_template(
        "dashboard.html",
        tasks=tasks
    )

if __name__ == "__main__":
    app.run(debug=True)