'''
CSC3020 - Software Engineering Fundamentals
Instructor: Thyago Mota
Student(s): Juvia Archuleta, Leigha Lennon
Description: Project 3 - TaskTrack
'''

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from .models import Task, db


tasks = Blueprint("tasks", __name__)


@tasks.get("/tasks")
@login_required
def dashboard():
    # US5: View tasks
    statement = db.select(Task).filter_by(user_id=current_user.id)
    saved_tasks = db.session.scalars(statement).all()
    return render_template("tasks.html", saved_tasks=saved_tasks)


@tasks.post("/tasks/add")
@login_required
def add_task():
    # US4: Add task
    title = request.form.get("title").strip()
    description = request.form.get("description", "").strip()

    if not title or len(title) > 120:
        flash("Please enter a title with less than 120 characters.", "error")
        return redirect(url_for("tasks.dashboard"))
    task = Task(
        title=title,
        description=description or None,
        user_id=current_user.id,
    )
    db.session.add(task)
    db.session.commit()
    flash("Task added successfully!", "success")
    return redirect(url_for("tasks.dashboard"))


@tasks.post("/tasks/<int:task_id>/complete")
@login_required
def complete_task(task_id):
    # US6: Mark task as completed
    task = db.first_or_404(
        db.select(Task).filter_by(id=task_id, user_id=current_user.id)
    )
    task.completed = True
    db.session.commit()
    flash("Task marked as complete!", "success")
    return redirect(url_for("tasks.dashboard"))


@tasks.post("/tasks/<int:task_id>/delete")
@login_required
def delete_task(task_id):
    # US7: Delete task
    task = db.first_or_404(
        db.select(Task).filter_by(id=task_id, user_id=current_user.id)
    )
    db.session.delete(task)
    db.session.commit()
    flash("Task deleted successfully!", "success")
    return redirect(url_for("tasks.dashboard"))
