class AppLogic:
    @staticmethod
    def validate_login(username, password):
        if username == "admin" and password == "admin123":
            return True, None
        else:
            return False, "Invalid username or password"

    @staticmethod
    def format_task(task_text):
        if task_text.strip():
            return f"• {task_text.strip()}\n"
        return None
