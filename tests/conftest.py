'''
CSC3020 - Software Engineering Fundamentals
Instructor: Thyago Mota
Student(s): Juvia Archuleta, Leigha Lennon
Description: Project 3 - TaskTrack
'''

import pytest
from flask import Flask
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

from src.app.auth import auth
from src.app.models import db, User
from src.app.tasks import tasks


@pytest.fixture
def app():
    """Create an isolated application for testing."""

    app = Flask("src.app")

    app.config.update(
        TESTING=True,
        SECRET_KEY="test-secret-key",
        SQLALCHEMY_DATABASE_URI="sqlite:///:memory:",
        WTF_CSRF_ENABLED=False,
        SESSION_PROTECTION=None,
    )

    # Initialize application extensions.
    db.init_app(app)
    CSRFProtect(app)

    login_manager = LoginManager(app)
    login_manager.login_view = "auth.login"

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # Register application blueprints.
    app.register_blueprint(auth)
    app.register_blueprint(tasks)

    # Provide the home endpoint required by base.html.
    @app.get("/")
    def index():
        return "TaskTrack"

    with app.app_context():
        # Create the temporary database tables.
        db.create_all()

        # Create a test user as a test precondition.
        user = User(
            username="testuser",
            password_hash="unused-test-password"
        )

        db.session.add(user)
        db.session.commit()

        app.config["TEST_USER_ID"] = user.id

        yield app

        # Clean up after each test.
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Create a test client with an established user session."""

    with app.test_client() as client:
        with client.session_transaction() as session:
            session["_user_id"] = str(app.config["TEST_USER_ID"])
            session["_fresh"] = True

        yield client