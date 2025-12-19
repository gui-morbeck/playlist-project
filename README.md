
# Playlist Project — Documentation

## Overview

This repository contains a pure-Python project created as an exercise in applying CLEAN CODE principles within a simple MVC (Model-View-Controller) architecture. The goal is to demonstrate clear separation of concerns, readable code, and separation between domain, presentation, and persistence layers.

The application's entry point is `run.py`, which starts a command-line interface (CLI) flow.

## Technical and Architectural Decisions

- Architecture: MVC (Model, View, Controller). This choice enforces a clear separation of responsibilities:
  - Models: domain entities and repositories (represent state and persistence rules).
  - Views: user interface (CLI), responsible only for input/output.
  - Controllers: application coordination, orchestrating Models and Views.

- Pure Python: no external frameworks are used intentionally to keep the focus on design and clean code practices.

- Dependency injection via constructors: components (e.g., controllers) receive dependencies through constructors or factory functions located in `src/main/constructor`. This improves testability and decoupling.

- Repositories: a repository layer abstracts the data source (currently in-memory or simple file-based). That makes it straightforward to replace persistence without touching controllers or views.

- Package organization: code is grouped into packages that reflect layers of the architecture, improving discoverability and maintainability.

## Project Structure

Summary of the file layout:

```
run.py
src/
  controllers/
  main/
    constructor/
  models/
    entities/
    repositories/
  view/
```

Key files:
- `run.py`: application entry point.
- `src/controllers`: application logic (e.g. `playlist_creator_controller.py`).
- `src/view`: CLI views (e.g. `cli_view.py`, `playlist_creator_view.py`).
- `src/models/entities`: domain entities (`Playlist`, `Song`).
- `src/models/repositories`: persistence abstractions.

## Rationale for Using (or Not Using) Frameworks / Libraries

- No third-party libraries are included intentionally: the objective is to practice clean architecture and MVC in plain Python, without framework abstractions. This highlights the design choices and code organization.

- Recommendations: for production or project growth, consider adding libraries such as `click` (richer CLI), `pytest` (testing), or `pydantic` (data validation). Each should be justified by concrete needs.

## Requirements

- Python 3.10+ recommended. The code uses idioms compatible with modern Python versions.
- (Optional) A virtual environment (`venv`) is recommended to isolate dependencies.

## Installation and Running

1. Clone the repository:

```bash
git clone <repo-url>
cd playlist_project
```

2. Create and activate a virtual environment (optional but recommended):

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies (none by default). If a `requirements.txt` is added later, run:

```bash
pip install -r requirements.txt
```

4. Start the application (CLI):

```bash
python run.py
```

This launches the CLI that interacts with the controllers and views under `src/`.

## Notes for Evaluation and Code Quality

- Clean Code practices applied:
  - Explicit and meaningful naming for modules, classes, and functions.
  - Small functions with a single responsibility.
  - Clear separation of concerns via MVC.
  - Dependency injection to ease testing and decoupling.

- The repository intentionally favors clarity over premature optimization; it is a didactic implementation.

- Points to consider during evaluation:
  - Controllers should contain orchestration logic, not UI code.
  - Easy-to-replace persistence layer via repositories.
  - Testability of controllers when views and repositories are mocked.