import customtkinter as ctk
import os
import sys
from PIL import Image
from logic import AppLogic

def get_asset_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

class LoginFrame(ctk.CTkFrame):
    def __init__(self, master, logo_image, login_callback):
        super().__init__(master)
        self.login_callback = login_callback

        # Center everything in the frame
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(6, weight=1)

        # Logo
        self.logo_label = ctk.CTkLabel(self, image=logo_image, text="")
        self.logo_label.grid(row=1, column=0, pady=(0, 20))

        # Title
        self.title_label = ctk.CTkLabel(self, text="Professional Login", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.grid(row=2, column=0, pady=(0, 30))

        # Username entry
        self.username_entry = ctk.CTkEntry(self, width=250, placeholder_text="Username")
        self.username_entry.grid(row=3, column=0, pady=10)

        # Password entry
        self.password_entry = ctk.CTkEntry(self, width=250, placeholder_text="Password", show="*")
        self.password_entry.grid(row=4, column=0, pady=10)

        # Login button
        self.login_button = ctk.CTkButton(self, text="Login", width=250, command=self.login_event)
        self.login_button.grid(row=5, column=0, pady=(20, 0))

        # Error label
        self.error_label = ctk.CTkLabel(self, text="", text_color="red")
        self.error_label.grid(row=7, column=0, pady=10)

    def login_event(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        success, error = AppLogic.validate_login(username, password)
        if success:
            self.login_callback(username)
        else:
            self.error_label.configure(text=error)

class DashboardFrame(ctk.CTkFrame):
    def __init__(self, master, username, logout_callback):
        super().__init__(master)
        self.username = username
        self.logout_callback = logout_callback

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Header
        self.header_frame = ctk.CTkFrame(self, height=80, corner_radius=0)
        self.header_frame.grid(row=0, column=0, sticky="ew")
        self.header_frame.grid_columnconfigure(0, weight=1)

        self.welcome_label = ctk.CTkLabel(self.header_frame, text=f"Welcome, {username}", font=ctk.CTkFont(size=20, weight="bold"))
        self.welcome_label.grid(row=0, column=0, padx=20, pady=20, sticky="w")

        self.logout_button = ctk.CTkButton(self.header_frame, text="Logout", width=100, command=self.logout_callback)
        self.logout_button.grid(row=0, column=1, padx=20, pady=20, sticky="e")

        # Task Management Area
        self.task_area = ctk.CTkFrame(self)
        self.task_area.grid(row=1, column=0, padx=20, pady=20, sticky="nsew")
        self.task_area.grid_columnconfigure(0, weight=1)

        self.task_entry = ctk.CTkEntry(self.task_area, placeholder_text="Enter new task...")
        self.task_entry.grid(row=0, column=0, padx=(20, 10), pady=20, sticky="ew")

        self.add_button = ctk.CTkButton(self.task_area, text="Add Task", width=100, command=self.add_task)
        self.add_button.grid(row=0, column=1, padx=(10, 20), pady=20)

        # Task list
        self.task_list = ctk.CTkTextbox(self.task_area, height=300)
        self.task_list.grid(row=1, column=0, columnspan=2, padx=20, pady=(0, 20), sticky="nsew")
        self.task_list.insert("0.0", "--- Your Daily Tasks ---\n\n")
        self.task_list.configure(state="disabled")

    def add_task(self):
        task = self.task_entry.get()
        formatted_task = AppLogic.format_task(task)
        if formatted_task:
            self.task_list.configure(state="normal")
            self.task_list.insert("end", formatted_task)
            self.task_list.configure(state="disabled")
            self.task_entry.delete(0, "end")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("TaskPro - Professional Task Management")
        self.geometry("800x600")

        # Set appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Load logo
        logo_path = get_asset_path("logo.png")
        self.logo_image = ctk.CTkImage(light_image=Image.open(logo_path),
                                      dark_image=Image.open(logo_path),
                                      size=(100, 100))

        # Configure grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.current_frame = None
        self.show_login()

    def show_login(self):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = LoginFrame(self, self.logo_image, self.show_dashboard)
        self.current_frame.grid(row=0, column=0, sticky="nsew", padx=100, pady=100)

    def show_dashboard(self, username):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = DashboardFrame(self, username, self.show_login)
        self.current_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

if __name__ == "__main__":
    app = App()
    app.mainloop()
