# Python Basics

This repository contains introductory Python notebooks and exercises organized by topic and task.

## Project structure

```text
Basics/
├── python_basics/       # Introductory Jupyter notebooks
├── Task1/               # Lists, tuples, sets, and dictionaries
├── Task2/               # Conditions, loops, and control statements
├── Task3/               # Functions, map(), and filter()
├── Task4/               # File handling and basic data processing
├── app.py               # Streamlit application entry point
├── requirements.txt     # Root Python dependencies
└── README.md
```

Each task folder has its own README with exercise details and run commands. Run a task script from that task's folder so files it reads or writes resolve in the expected location.

## Requirements

- Python 3.13 or later
- Root dependencies listed in `requirements.txt`: `ipykernel`, `pandas`, and `numpy`

## Setup

From the repository root, create and activate a virtual environment, then install the root dependencies:

```bash
python -m venv .venv
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run an exercise

Change into the task folder and run one of its Python files. For example:

```bash
cd Task4
python 1_write-file.py
```

See the task's README for its complete list of exercises. The notebooks in `python_basics/` can be opened with Jupyter or another compatible notebook editor.
