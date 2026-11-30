# Overview

TaskTrack is a web-based task management application designed to help users stay organized and keep track of their daily responsibilities. The idea behind the application is to provide a simple way to manage tasks without all the extra features and complexity that come with larger project management tools. Users can easily add tasks, view what they need to get done, mark tasks as completed, and delete tasks they no longer need.

The application is intended for students, working professionals, or anyone who wants an easy way to manage their personal to-do lists. Users can create an account and log in to manage their own tasks, keeping their information separate from other users. Each task includes a title and an optional description, giving users the flexibility to add as much or as little detail as they need. As tasks are finished, users can mark them as completed to keep track of their progress.

# Design (Sprint 1)

The following use case diagram illustrates the main interactions between users and TaskTrack. Visitors can register and log in, while authenticated users can add, view, complete, and delete tasks, as well as log out.

<img width="389" height="367" alt="UseCaseDiagram" src="https://github.com/user-attachments/assets/44193f53-20fd-457e-bcb9-4708805c0836" />

## User Stories

## US1: Register Account - 3 Story Points (Sprint 2)

As a new user, I want to create an account so that I can securely manage my personal tasks.

Given that I am a new user, when I enter a valid username and password, then the application creates my account and allows me to log in.


## US2: Log In - 3 Story Points (Sprint 2)

As a registered user, I want to log in to my account so that I can access and manage my personal tasks.

Given that I have a registered account, when I enter my correct username and password, then the application logs me in and allows me to access my task list.


## US3: Log Out - 1 Story Points (Sprint 2)

As a logged-in user, I want to log out of my account so that my personal tasks remain secure when I am finished using the application.

Given that I am logged in, when I select the logout option, then the application ends my session and redirects me to the login page.


## US4: Add Task - 3 Story Points (Sprint 3)

As a registered user, I want to add new tasks so that I can keep track of the things I need to complete.

Given that I am logged in, when I enter a task title and optional description and submit the form, then the application saves the task and displays it in my task list.


## US5: View Tasks - 2 Story Points (Sprint 3)

As a registered user, I want to view my tasks so that I can see what I need to complete and what I have already finished.

Given that I am logged in, when I open the task management page, then the application displays my saved tasks along with their completion status.


## US6: Complete Task - 2 Story Points (Sprint 3)

As a registered user, I want to mark tasks as completed so that I can track my progress.

Given that I have an incomplete task, when I select the complete option, then the application updates the task's status and displays it as completed.


## US7: Delete Task - 2 Story Points (Sprint 3)

As a registered user, I want to delete tasks that I no longer need so that I can keep my task list organized.

Given that I have an existing task, when I select the delete option, then the application removes the task and updates my task list.


## Sequence Diagram (Sprint 1)

The following sequence diagram illustrates the process of adding a new task (US4). When a user submits a task, the application validates the title, creates a task associated with the current user, and saves it to the database. The user is then redirected to the task dashboard, where the newly created task is displayed. If the title is invalid, the application displays an error message without saving the task.

<img width="514" height="695" alt="SequenceDiagram" src="https://github.com/user-attachments/assets/525897bc-c3f8-42a9-8f9c-72604aa00c16" />

## Model (Sprint 1)

The TaskTrack application uses two model classes, User and Task, to manage application data. The User class stores account information, including a unique user ID, username, and hashed password. It also provides methods for hashing and verifying passwords. The Task class stores task information, including a unique task ID, title, optional description, completion status, and the ID of the user who owns the task. The User and Task classes have a one-to-many relationship. A user can have multiple tasks, but each task belongs to only one user.

<img width="287" height="346" alt="ClassDiagram" src="https://github.com/user-attachments/assets/f6ed2cb2-536e-4468-8a61-001f5f762897" />

# Development Process 

Scrum was used throughout the development of TaskTrack to organize project tasks, track progress, and support collaboration between team members. The project was divided into four sprints, each focusing on a specific stage of development.

Sprint 1 focused on project planning and design. Sprint 2 focused on user registration and authentication, while Sprint 3 focused on task management functionality. Sprint 4 focused on automated testing, code coverage, Docker deployment, and final project documentation.

User stories and technical tasks were assigned point estimates based on their expected complexity and effort. Sprint planning, weekly scrums, sprint reviews, and retrospectives were used to track progress and identify areas for improvement.

|Sprint#|Goals|Start|End|Done|Observations|
|---|---|---|---|---|---|
|1|Project planning, requirements, user stories, UML diagrams, and GitHub setup|11/16/26|11/17/26|Project planning, requirements, user stories, UML diagrams, and GitHub setup|Establish the project structure, define requirements, and create the use case, class, and sequence diagrams.|
|2|US1, US2, US3|11/18/26|11/23/26|US1, US2, US3|Implement user registration, login, and logout functionality, including database integration.|
|3|US4, US5, US6, US7|11/24/26|11/29/26|US4, US5, US6, US7|Implement task creation, task viewing, task completion, and task deletion.|
|4|White-box testing, black-box testing, coverage report, Docker deployment, and final documentation|11/30/26|12/1/26|White-box testing, black-box testing, coverage report, Docker deployment, and final documentation|Verify application functionality, generate the HTML coverage report, test Docker deployment, complete the burndown chart, and finalize the README.|

Burndown Chart:

<img width="810" height="255" alt="BurndownChart" src="https://github.com/user-attachments/assets/b69cc980-2e6c-4654-8632-28fcc3e488c1" />

# Testing (Sprint 4)

Automated white-box and black-box testing was used to evaluate the functionality and reliability of TaskTrack. The tests were developed using Python's pytest framework and focused on task management functionality rather than user creation or authentication.

An isolated in-memory SQLite database was used to prevent the tests from modifying existing application data.

## White-Box Testing

White-box testing focused on the internal logic and structure of the application, including task title validation, database operations, default task attributes, and task completion logic.

## Black-Box Testing

Black-box testing focused on the application's functionality from the user's perspective. Flask's test client was used to simulate user interactions and verify the expected results without examining internal database records.

## Black/White Box Test Results:

<img width="611" height="182" alt="BoxTests" src="https://github.com/user-attachments/assets/78eceb21-d6c2-4a93-8e58-da69e561e34b" />

## Coverage Test Results:

<img width="515" height="266" alt="CoverageTest" src="https://github.com/user-attachments/assets/b78cdf89-ad2a-45ed-8fb8-7b82dd876a29" />
