# Smart Task Manager — Development Plan

## Project Overview

Build a full-stack Task Management application using FastAPI, SQLite and a basic frontend (HTML, CSS and JavaScript).

The objective is to practise the complete software development workflow, from creating a Git branch to Docker containerization, Pull Requests, fresh cloning and GitHub Actions.

**Technology Stack**
- Backend: Python + FastAPI
- Frontend: HTML + CSS + JavaScript
- Database: SQLite
- Testing: pytest + FastAPI TestClient
- Containerization: Docker + Docker Compose
- Version Control: Git + GitHub
- CI/CD: GitHub Actions

---

## Phase 1: GitHub Repository Setup

- [ ] Create a GitHub repository.
- [ ] Clone the repository locally.
- [ ] Create a development branch from main.
- [ ] Create the initial project structure.
- [ ] Add PLAN.md and README.md.
- [ ] Commit and push the initial structure.

## Phase 2: Backend Development

- [ ] Create a Python virtual environment.
- [ ] Install FastAPI, Uvicorn and required dependencies.
- [ ] Create the FastAPI application.
- [ ] Implement CRUD API endpoints:
  - Create a task.
  - Get all tasks.
  - Get a task by ID.
  - Update a task.
  - Delete a task.
- [ ] Implement request validation using Pydantic.
- [ ] Run and verify APIs using Swagger UI.

## Phase 3: Database Integration

- [ ] Create the SQLite database.
- [ ] Design the tasks table.
- [ ] Connect FastAPI with SQLite.
- [ ] Implement database operations.
- [ ] Verify that tasks persist after application restarts.

## Phase 4: Frontend Development

- [ ] Create HTML pages.
- [ ] Design the interface using CSS.
- [ ] Implement JavaScript functionality.
- [ ] Connect the frontend with FastAPI using Fetch API.
- [ ] Implement task creation, viewing, updating and deletion.
- [ ] Verify complete frontend-backend integration.

## Phase 5: Application Verification

- [ ] Run the complete application locally.
- [ ] Verify all CRUD operations.
- [ ] Check error handling and input validation.
- [ ] Verify database persistence.
- [ ] Fix identified issues.

## Phase 6: Automated Testing

- [ ] Install pytest.
- [ ] Write tests for API endpoints.
- [ ] Test successful requests.
- [ ] Test invalid inputs and missing records.
- [ ] Use a separate test database.
- [ ] Ensure tests work without internet access.
- [ ] Run the complete test suite.

## Phase 7: Dockerization

- [ ] Create a Dockerfile.
- [ ] Configure the Python environment inside Docker.
- [ ] Install application dependencies.
- [ ] Configure the application to listen on 0.0.0.0.
- [ ] Configure persistent storage for SQLite.
- [ ] Build the Docker image.
- [ ] Run the application using Docker.
- [ ] Create docker-compose.yml.
- [ ] Start the application using docker compose up --build.
- [ ] Verify application access and database persistence.
- [ ] Test docker compose down and restart behaviour