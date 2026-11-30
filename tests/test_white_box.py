'''
CSC3020 - Software Engineering Fundamentals
Instructor: Thyago Mota
Student(s): Juvia Archuleta, Leigha Lennon
Description: Project 3 - TaskTrack
'''

import pytest

from src.app.models import db, Task


@pytest.mark.parametrize("title", ["", "   ", "A" * 121])
def test_invalid_task_title(app, client, title):
    """Verify invalid titles do not create database records."""

    # Execute the invalid title validation branch.
    response = client.post(
        "/tasks/add",
        data={
            "title": title,
            "description": "Invalid task"
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    # Verify that no task was inserted into the database.
    with app.app_context():
        tasks = db.session.scalars(db.select(Task)).all()
        assert len(tasks) == 0


def test_valid_task_title(app, client):
    """Verify the valid title branch creates a task."""

    response = client.post(
        "/tasks/add",
        data={
            "title": "A" * 120,
            "description": ""
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    # Verify the internal database values.
    with app.app_context():
        task = db.session.scalars(db.select(Task)).one()

        assert len(task.title) == 120
        assert task.description is None
        assert task.completed is False
        assert task.user_id == app.config["TEST_USER_ID"]


def test_complete_task_internal(app, client):
    """Verify task completion updates the database."""

    with app.app_context():
        # Create an incomplete task.
        task = Task(
            title="Complete assignment",
            completed=False,
            user_id=app.config["TEST_USER_ID"]
        )

        db.session.add(task)
        db.session.commit()

        task_id = task.id

        assert task.completed is False

    # Execute the task completion route.
    response = client.post(
        f"/tasks/{task_id}/complete",
        follow_redirects=True
    )

    assert response.status_code == 200

    # Verify the updated internal completion flag.
    with app.app_context():
        task = db.session.get(Task, task_id)
        db.session.refresh(task)

        assert task.completed is True