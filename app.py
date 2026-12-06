from datetime import date
from pathlib import Path

from flask import Flask, render_template, request, redirect, url_for

from database import (
    add_task,
    get_task_by_id,
    update_task,
    delete_task,
    get_task_statistics,
    search_tasks
)

# Use the folders located beside this app.py file
BASE_DIR = Path(__file__).resolve().parent

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static")
)

app.config["TEMPLATES_AUTO_RELOAD"] = True


@app.route("/")
def home():
    print("ACTUAL TEMPLATE:", app.jinja_env.get_template("index.html").filename, flush=True)

    search_term = request.args.get("search", "")
    priority = request.args.get("priority", "")
    status = request.args.get("status", "")

    tasks = search_tasks(search_term, priority, status)
    statistics = get_task_statistics()

    print("APP FILE:", __file__, flush=True)
    print("TEMPLATE FOLDER:", app.template_folder, flush=True)
    print("DASHBOARD STATISTICS:", statistics, flush=True)

    return render_template(
        "index.html",
        tasks=tasks,
        statistics=statistics,
        search_term=search_term,
        selected_priority=priority,
        selected_status=status
    )


@app.route("/add-task", methods=["GET", "POST"])
def add_new_task():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        due_date = request.form.get("due_date", "")
        priority = request.form.get("priority", "")

        if not title:
            return "Task title cannot be empty.", 400

        if len(title) > 100:
            return "Task title cannot exceed 100 characters.", 400

        if priority not in ["Low", "Medium", "High"]:
            return "Invalid priority selected.", 400

        if not due_date:
            return "Due date is required.", 400

        try:
            selected_date = date.fromisoformat(due_date)

            if selected_date < date.today():
                return "Due date cannot be in the past.", 400

        except ValueError:
            return "Invalid due date.", 400

        add_task(title, description, due_date, priority)

        return redirect(url_for("home"))

    return render_template("add_task.html")


@app.route("/edit-task/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):

    task = get_task_by_id(task_id)

    if task is None:
        return "Task not found", 404

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        due_date = request.form.get("due_date", "")
        priority = request.form.get("priority", "")
        status = request.form.get("status", "")

        if not title:
            return "Task title cannot be empty.", 400

        if len(title) > 100:
            return "Task title cannot exceed 100 characters.", 400

        if priority not in ["Low", "Medium", "High"]:
            return "Invalid priority selected.", 400

        if status not in ["Pending", "In Progress", "Completed"]:
            return "Invalid status selected.", 400

        if not due_date:
            return "Due date is required.", 400

        try:
            selected_date = date.fromisoformat(due_date)

            if selected_date < date.today():
                return "Due date cannot be in the past.", 400

        except ValueError:
            return "Invalid due date.", 400

        update_task(
            task_id,
            title,
            description,
            due_date,
            priority,
            status
        )

        return redirect(url_for("home"))

    return render_template("edit_task.html", task=task)


@app.route("/delete-task/<int:task_id>", methods=["POST"])
def remove_task(task_id):

    delete_task(task_id)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)