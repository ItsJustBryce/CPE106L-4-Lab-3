class Task:
    """Class representing a single task in a project management system."""

    VALID_STATUSES = ["todo", "in_progress", "done"]

    def __init__(self, title: str, description: str = "", status: str = "todo"):
        self.title = title
        self.description = description
        self.status = status.lower()
        self.validate()

    def validate(self):
        """Validates instance attribute invariants."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty.")
        if self.status not in self.VALID_STATUSES:
            raise ValueError(
                f"Invalid status '{self.status}'. Must be one of {self.VALID_STATUSES}."
            )

    def mark_in_progress(self):
        """Updates task status to 'in_progress'."""
        self.status = "in_progress"

    def mark_done(self):
        """Updates task status to 'done'."""
        self.status = "done"

    def get_details(self) -> str:
        """Returns formatted string representation of the task."""
        return f"[{self.status.upper()}] {self.title} - {self.description}"


def main():
    print("--- Task Tracker System ---")
    try:
        title = input("Enter task title: ")
        description = input("Enter task description: ")
        
        task = Task(title, description)
        print("\n[Task Created Successfully]")
        print(task.get_details())

        # Update status
        print("\nUpdating status to 'in_progress'...")
        task.mark_in_progress()
        print(task.get_details())

        print("Updating status to 'done'...")
        task.mark_done()
        print(task.get_details())

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()