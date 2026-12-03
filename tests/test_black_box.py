'''
CSC3020 - Software Engineering Fundamentals
Instructor: Thyago Mota
Student(s): Juvia Archuleta, Leigha Lennon
Description: Project 3 - TaskTrack
'''

import re


def test_add_task(client):
    """Verify a user can add and view a new task."""

    response = client.post(
        "/tasks/add",
        data={
            "title": "Finish homework",
            "description": "Complete software engineering assignment"
        },
        follow_redirects=True
    )

    page = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "Task added successfully!" in page
    assert "Finish homework" in page
    assert "Complete software engineering assignment" in page
    assert "To do" in page


def test_view_empty_tasks(client):
    """Verify an empty task list displays correctly."""

    response = client.get("/tasks")
    page = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "My tasks" in page
    assert "Your task list is empty." in page


def test_complete_task(client):
    """Verify a user can mark a task as complete."""

    # Add a task through the application interface.
    response = client.post(
        "/tasks/add",
        data={
            "title": "Complete project",
            "description": ""
        },
        follow_redirects=True
    )

    page = response.get_data(as_text=True)

    # Retrieve the completion action from the rendered page.
    match = re.search(
        r'formaction="(/tasks/\d+/complete)"',
        page
    )

    assert match is not None

    # Submit the completion action.
    response = client.post(
        match.group(1),
        follow_redirects=True
    )

    page = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "Task marked as complete!" in page
    assert "Complete project" in page
    assert ">Complete</span>" in page
    assert "Mark complete" not in page


def test_delete_task(client):
    """Verify a user can delete an existing task."""

    # Add a task through the application interface.
    response = client.post(
        "/tasks/add",
        data={
            "title": "Temporary task",
            "description": ""
        },
        follow_redirects=True
    )

    page = response.get_data(as_text=True)

    # Retrieve the deletion action from the rendered page.
    match = re.search(
        r'formaction="(/tasks/\d+/delete)"',
        page
    )

    assert match is not None

    # Submit the deletion action.
    response = client.post(
        match.group(1),
        follow_redirects=True
    )

    page = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "Task deleted successfully!" in page
    assert "Temporary task" not in page
    assert "Your task list is empty." in page