import sys
import os

# Adds the root workspace directory to Python's module search path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.main import Task


def run_tests():
    print("=== Running Lab 3 OOP Test Cases ===")

    # Test Case 1: Standard Object Instantiation & Validation
    t1 = Task("Set up workspace", "Configure WSL and virtual env")
    assert t1.status == "todo"
    print(f"[INPUT] Title='Set up workspace' -> [OUTPUT]: Status={t1.status} | Expected: todo")

    # Test Case 2: State Transitions (mark_in_progress & mark_done)
    t1.mark_in_progress()
    assert t1.status == "in_progress"
    print(f"[ACTION] mark_in_progress() -> [OUTPUT]: Status={t1.status} | Expected: in_progress")

    t1.mark_done()
    assert t1.status == "done"
    print(f"[ACTION] mark_done() -> [OUTPUT]: Status={t1.status} | Expected: done")

    # Test Case 3: Error Handling - Empty Title
    try:
        Task("", "Invalid task title")
        print("[ERROR] Failed to raise error for empty title")
    except ValueError as e:
        print(f"[INPUT] Title='' -> [OUTPUT]: Error Caught ('{e}') | Expected: Error Caught")

    # Test Case 4: Error Handling - Invalid Status
    try:
        Task("Test Task", "Desc", status="invalid_status")
        print("[ERROR] Failed to raise error for invalid status")
    except ValueError as e:
        print(f"[INPUT] Status='invalid_status' -> [OUTPUT]: Error Caught ('{e}') | Expected: Error Caught")


if __name__ == "__main__":
    run_tests()