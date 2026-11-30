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
    
    # US5: Load the signed-in user's saved tasks in Sprint 3.
    return render_template("tasks.html")

@tasks.post("/tasks/add")
@login_required
def add_task():
    title = request.form.get("title").strip()
    description = request.form.get("description", "").strip()

    if not title or len(title) > 120:
        flash("Please enter a title with less than 120 characters.", "error")
        return redirect(url_for("tasks.dashboard"))
    task = Task(title=title, description=description or None, user_id=current_user.id)
    db.session.add(task)
    db.session.commit()
    flash("Task added successfully!", "success")
    return redirect(url_for("tasks.dashboard"))