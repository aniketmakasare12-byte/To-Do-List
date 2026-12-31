from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary task storage (in-memory list of dictionaries)
tasks = []
next_id = 1


@app.route("/")
def index():
    total = len(tasks)
    completed = 0
    for task in tasks:
        if task["completed"]:
            completed += 1
    pending = total - completed
    return render_template(
        "index.html",
        tasks=tasks,
        total=total,
        completed=completed,
        pending=pending,
    )


@app.route("/add", methods=["POST"])
def add_task():
    global next_id
    title = request.form.get("task", "").strip()
    if title:
        tasks.append({"id": next_id, "title": title, "completed": False})
        next_id += 1
    return redirect(url_for("index"))


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            break
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            break
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
