import subprocess
import os

def run_cli_command(command):
    """Helper to run CLI command and capture output"""
    return subprocess.run(command, capture_output=True, text=True, encoding="utf-8")

def test_add_task():
    """Test adding a task via CLI"""
    result = run_cli_command([
        "python", "-m", "lib.cli_tool", 
        "add-task", "Alice", "Submit report"
    ])
    # Emoji and exact formatting must match CLI output
    assert "📌 Task 'Submit report' added to Alice." in result.stdout

def test_complete_task_with_script(tmp_path):
    """Test completing a task within a script (shared state)"""
    script_path = tmp_path / "script.py"
    # Use raw string for Windows path to avoid \U escape errors
    script_content = f"""
import sys
sys.path.insert(0, r'{os.getcwd()}')

from lib.models import Task, User

users = {{}}
user = User("Bob")
users["Bob"] = user
task = Task("Finish lab")
user.add_task(task)
task.complete()
"""
    # Write the temporary script
    script_path.write_text(script_content, encoding="utf-8")

    # Run the script and capture output
    result = subprocess.run(["python", str(script_path)], capture_output=True, text=True, encoding="utf-8")
    assert "✅ Task 'Finish lab' completed." in result.stdout