from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

# Each task is now a dictionary
tasks = []  # {"text": "...", "done": False}

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>To-Do App</title>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">
    <style>
        * {
            box-sizing: border-box;
            font-family: 'Poppins', sans-serif;
        }

        body {
            margin: 0;
            background: linear-gradient(135deg, #667eea, #764ba2);
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .container {
            background: white;
            padding: 30px;
            width: 400px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }

        h1 {
            text-align: center;
            margin-bottom: 20px;
        }

        form {
            display: flex;
            gap: 10px;
        }

        input {
            flex: 1;
            padding: 10px;
            border-radius: 8px;
            border: 1px solid #ddd;
            outline: none;
        }

        button {
            padding: 10px 15px;
            border: none;
            background: #667eea;
            color: white;
            border-radius: 8px;
            cursor: pointer;
            transition: 0.3s;
        }

        button:hover {
            background: #5a67d8;
        }

        ul {
            list-style: none;
            padding: 0;
            margin-top: 20px;
        }

        li {
            background: #f7f7f7;
            padding: 10px;
            border-radius: 8px;
            margin-bottom: 10px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .completed {
            background: #e0e0e0;
            text-decoration: line-through;
            color: #777;
        }

        .task-text {
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .tag {
            background: #4caf50;
            color: white;
            font-size: 10px;
            padding: 3px 6px;
            border-radius: 5px;
        }

        .actions {
            display: flex;
            gap: 10px;
        }

        .complete {
            text-decoration: none;
            color: green;
            font-weight: bold;
        }

        .complete:hover {
            color: darkgreen;
        }

        .delete {
            text-decoration: none;
            color: red;
            font-weight: bold;
        }

        .delete:hover {
            color: darkred;
        }

        .empty {
            text-align: center;
            color: #888;
            margin-top: 20px;
        }
    </style>
</head>

<body>
    <div class="container">
        <h1>📝 My Tasks</h1>

        <form method="POST" action="/add">
            <input name="task" placeholder="What needs to be done?" required>
            <button type="submit">Add</button>
        </form>

        {% if tasks %}
        <ul>
            {% for task in tasks %}
            <li class="{% if task.done %}completed{% endif %}">
                
                <div class="task-text">
                    {{task.text}}
                    {% if task.done %}
                        <span class="tag">Completed</span>
                    {% endif %}
                </div>

                <div class="actions">
                    <a class="complete" href="/complete/{{loop.index0}}">✔</a>
                    <a class="delete" href="/delete/{{loop.index0}}">✖</a>
                </div>

            </li>
            {% endfor %}
        </ul>
        {% else %}
        <div class="empty">No tasks yet 🚀</div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML, tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("task")
    if task:
        tasks.append({"text": task, "done": False})
    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):
    if 0 <= id < len(tasks):
        tasks.pop(id)
    return redirect("/")

@app.route("/complete/<int:id>")
def complete(id):
    if 0 <= id < len(tasks):
        tasks[id]["done"] = not tasks[id]["done"]
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)