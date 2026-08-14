"""
Day 23: Python Virtual Environments & Project Environment Verification
30 Days of Python Course
"""

import os
import sys


def check_virtual_environment():
    """Checks whether the script is currently executing inside a virtual environment."""
    # sys.prefix != sys.base_prefix indicates an active virtualenv
    in_venv = sys.prefix != getattr(sys, 'base_prefix', sys.prefix)
    
    print("=== VIRTUAL ENVIRONMENT CHECK ===")
    print(f"Python Executable Path: {sys.executable}")
    print(f"Environment Prefix:    {sys.prefix}")
    print(f"Base Prefix:           {sys.base_prefix}")
    print(f"Is Virtual Environment Active? -> {in_venv}\n")
    return in_venv


def generate_git_ignore():
    """Generates a standard .gitignore file to ignore virtual environments and cache."""
    gitignore_content = (
        "# Virtual Environments\n"
        "venv/\n"
        "env/\n"
        "ENV/\n"
        ".venv/\n\n"
        "# Python Cache & Artifacts\n"
        "__pycache__/\n"
        "*.py[cod]\n"
        "*.sqlite3\n"
        ".env\n"
    )
    
    filename = ".gitignore"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(gitignore_content)
    
    print(f"Created/Updated '{filename}' to prevent committing 'venv/' to source control.")


def create_sample_flask_app():
    """Creates a minimal starter app.py file for Flask projects."""
    app_code = '''from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Welcome to 30 Days of Python - Day 23 Flask App!</h1>"

if __name__ == '__main__':
    app.run(debug=True)
'''
    with open("app.py", "w", encoding="utf-8") as f:
        f.write(app_code)
    
    print("Created 'app.py' entry point for Flask project.")

