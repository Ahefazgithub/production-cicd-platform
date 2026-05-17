from flask import Blueprint, jsonify, request
from . import db
from .models import Task

main = Blueprint("main", __name__)

@main.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "production-cicd-platform"}), 200

@main.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = Task.query.all()
    return jsonify({"tasks": [t.to_dict() for t in tasks]}), 200

@main.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    if not data or not data.get("title"):
        return jsonify({"error": "title is required"}), 400
    task = Task(
        title=data["title"],
        description=data.get("description", "")
    )
    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()), 201

@main.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = Task.query.get_or_404(task_id)
    return jsonify(task.to_dict()), 200

@main.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json()
    task.title       = data.get("title", task.title)
    task.description = data.get("description", task.description)
    task.done        = data.get("done", task.done)
    db.session.commit()
    return jsonify(task.to_dict()), 200

@main.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": "task deleted"}), 200
