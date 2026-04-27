# CLI CRUD Starter

A scaffolded Python project for the Innovation Studio CRUD assignment. Clone or fork this repository and fill in the `TODO` markers to complete a working command-line CRUD application backed by SQLite.

This starter goes hand-in-hand with the assignment instructions in [`crud_project_instructions.md`](https://github.com/Cortado-Group/innovation_studio/blob/main/docs/assignments/crud_project_instructions.md). Read those first.

## What you get

```
innovation_studio_crud_starter/
├── .gitignore          # ignores *.db, *.log, __pycache__/, .venv/, etc.
├── README.md           # this file
├── requirements.txt    # add third-party deps here
├── main.py             # CLI entry point + menu loop (stubbed)
├── database.py         # SQLite helpers (stubbed)
└── tests/
    └── test_database.py
```

The structure, function signatures, docstrings, logging setup, and a sample test are all in place. The SQL bodies, menu actions, and additional tests are yours to write.

## Setup

1. **Install Python 3.10 or newer.** SQLite ships with the standard library, so no database install is required.
2. **Clone the repo and create a virtual environment:**
   ```bash
   git clone https://github.com/Cortado-Group/innovation_studio_crud_starter.git
   cd innovation_studio_crud_starter
   python -m venv .venv
   source .venv/bin/activate    # macOS / Linux
   .venv\Scripts\activate       # Windows
   ```
3. **Install dependencies (none yet):**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the app:**
   ```bash
   python main.py
   ```
   On first run, `records.db` is created in the project directory.

## Where to start

Work through the `TODO` comments in this order:

1. `database.py` — implement `add_record`, `get_all_records`, `get_record`, `update_record`, `delete_record`. Use parameterized queries (`?` placeholders), not string formatting.
2. `main.py` — wire each menu branch to the helpers you just wrote. Decide how the user enters data and how you display results.
3. `tests/test_database.py` — add a test for each helper you implement. Run them with `python -m unittest discover -s tests`.
4. Adapt the schema in `init_db()` to your chosen domain (task tracker, bird log, recipe book, etc.) and document your design decisions in this README.

## Workflow

Follow the branch workflow described in the assignment:

1. Create a feature branch for each logical change (`git checkout -b add-create-flow`).
2. Commit frequently with descriptive messages.
3. Open a pull request to merge each branch back into `main`.

## Style

Follow the [Code Style Guide](https://github.com/Cortado-Group/innovation_studio/blob/main/docs/assignments/code_style_guide.md):

- PEP 8 formatting, 4-space indentation, 79-character lines.
- Type hints on every function signature.
- Google-style docstrings (Args / Returns / Raises / Examples).
- Use `logger` for setup and lifecycle events; use `print()` for output the user is expected to read.

## Deliverables

When you submit your project, your repository should include:

1. A working CLI with all four CRUD operations.
2. A clean Git history with feature branches and merged pull requests.
3. Tests that cover the database helpers.
4. An updated README that documents your domain, schema, and any design decisions or tradeoffs you made.
