
from datetime import date

from flask import Flask, render_template, request, redirect, url_for
from database import add_task, get_task_by_id, update_task, delete_task, get_task_statistics, search_tasks

app = Flask(__name__)



@app.route("/")
def home():

    search_term = request.args.get("search", "")
    priority = request.args.get("priority", "")
    status = request.args.get("status", "")

    tasks = search_tasks(search_term, priority, status)
    statistics = get_task_statistics()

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

        # Validate task title
        if not title:
            return "Task title cannot be empty.", 400

        if len(title) > 100:
            return "Task title cannot exceed 100 characters.", 400

        # Validate priority
        if priority not in ["Low", "Medium", "High"]:
            return "Invalid priority selected.", 400

        # Validate due date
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

        # Validate task title
        if not title:
            return "Task title cannot be empty.", 400

        if len(title) > 100:
            return "Task title cannot exceed 100 characters.", 400

        # Validate priority
        if priority not in ["Low", "Medium", "High"]:
            return "Invalid priority selected.", 400

        # Validate status
        if status not in ["Pending", "In Progress", "Completed"]:
            return "Invalid status selected.", 400

        # Validate due date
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
