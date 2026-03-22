# TaskPro - Professional Task Management

TaskPro is a modern, professional desktop application for task management, built with Python and `customtkinter`.

## Features
- Secure login (demo credentials: `admin` / `admin123`)
- Modern, dark-themed UI
- Task creation and listing
- Professional branding with logo

## How to Build the Windows Executable (.exe)

Since this project was developed in a Linux environment, you will need to build the `.exe` file on a Windows machine.

### Prerequisites
- Python 3.10+ installed on Windows.
- The project files (`main.py`, `logic.py`, `logo.png`, `logo.ico`, `main.spec`).

### Steps
1. Open a command prompt or terminal in the project directory.
2. Install the necessary dependencies:
   ```bash
   pip install customtkinter pillow pyinstaller
   ```
3. Build the application using the provided `.spec` file:
   ```bash
   pyinstaller main.spec
   ```
4. The executable will be created in the `dist/` folder as `TaskPro.exe`.

## Development & Testing
To run the application directly from source (requires GUI environment):
```bash
python main.py
```

To run unit tests:
```bash
python test_logic.py
```
