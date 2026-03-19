from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite'
db = SQLAlchemy(app)

# =====================
# MODELS
# =====================
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    status = db.Column(db.String(50))
    date = db.Column(db.String(50))  # for calendar

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user = db.Column(db.String(100))
    content = db.Column(db.String(500))

# =====================
# ROUTES
# =====================

# 🔹 Tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = Task.query.all()
    return jsonify([{
        "id": t.id,
        "title": t.title,
        "status": t.status,
        "date": t.date
    } for t in tasks])

@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.json
    task = Task(
        title=data["title"],
        status=data["status"],
        date=data.get("date")
    )
    db.session.add(task)
    db.session.commit()
    return jsonify({"message": "Task added"})

@app.route("/tasks/<int:id>", methods=["PUT"])
def update_task(id):
    task = Task.query.get(id)
    task.status = request.json["status"]
    db.session.commit()
    return jsonify({"message": "Updated"})

# 🔹 Chat
@app.route("/messages", methods=["GET"])
def get_messages():
    msgs = Message.query.all()
    return jsonify([{
        "user": m.user,
        "content": m.content
    } for m in msgs])

@app.route("/messages", methods=["POST"])
def send_message():
    data = request.json
    msg = Message(user=data["user"], content=data["content"])
    db.session.add(msg)
    db.session.commit()
    return jsonify({"message": "Sent"})

# =====================
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)