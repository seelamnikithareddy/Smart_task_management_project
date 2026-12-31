
from flask import Flask, render_template, request, redirect, url_for
import json
import os

from dsa import search_task, sort_tasks

app = Flask(__name__)

FILE = "tasks.json"


def load_tasks():

    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):

    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


@app.route("/")
def home():

    all_tasks = load_tasks()

    keyword = request.args.get("search", "")

    tasks = all_tasks

    if keyword:
        tasks = search_task(tasks, keyword)

    tasks = sort_tasks(tasks)

    pending = sum(1 for t in all_tasks if not t["completed"])
    completed = sum(1 for t in all_tasks if t["completed"])

    return render_template(
        "index.html",
        tasks=tasks,
        total=len(all_tasks),
        pending=pending,
        completed=completed,
        keyword=keyword
    )


@app.route("/add", methods=["POST"])
def add():

    tasks = load_tasks()

    title = request.form["title"].strip()
    priority = int(request.form["priority"])

    if title:

        new_task = {
            "id": max([t["id"] for t in tasks], default=0) + 1,
            "title": title,
            "priority": priority,
            "completed": False
        }

        tasks.append(new_task)

        save_tasks(tasks)

    return redirect(url_for("home"))


@app.route("/complete/<int:task_id>")
def complete(task_id):

    tasks = load_tasks()

    for task in tasks:

        if task["id"] == task_id:
            task["completed"] = not task["completed"]

    save_tasks(tasks)

    return redirect(url_for("home"))


@app.route("/delete/<int:task_id>")
def delete(task_id):

    tasks = load_tasks()

    tasks = [t for t in tasks if t["id"] != task_id]

    save_tasks(tasks)

    return redirect(url_for("home"))


@app.route("/edit/<int:task_id>")
def edit(task_id):

    tasks = load_tasks()

    for task in tasks:

        if task["id"] == task_id:
            return render_template("edit.html", task=task)

    return redirect(url_for("home"))


@app.route("/update/<int:task_id>", methods=["POST"])
def update(task_id):

    tasks = load_tasks()

    for task in tasks:

        if task["id"] == task_id:

            title = request.form["title"].strip()

            if title:
                task["title"] = title

            task["priority"] = int(request.form["priority"])

    save_tasks(tasks)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
