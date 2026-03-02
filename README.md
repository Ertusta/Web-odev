# Flask Notes Application

A simple, secure, and user-friendly web application for managing personal notes. Built with Flask, SQLAlchemy, and Flask-Login.

## Features

- **User Authentication**: Secure register, login, and logout functionality.
- **Personal Dashboard**: View all your notes in one place.
- **CRUD Operations**: Create, Read, Update, and Delete your personal notes.
- **Secure Persistence**: Notes are stored in a local SQLite database.
- **Modern UI**: Clean design using Flask templates.

## How to Run from Scratch

Follow these steps to get the project running on your local machine:

### 1. Prerequisites
Ensure you have Python 3.x installed:
```bash
python3 --version
```

### 2. Create a Virtual Environment (Recommended)
It is best practice to use a virtual environment to manage dependencies:
```bash
python3 -m venv venv
```

### 3. Activate the Virtual Environment
- **On Linux/macOS:**
  ```bash
  source venv/bin/activate
  ```
- **On Windows:**
  ```bash
  venv\Scripts\activate
  ```

### 4. Install Dependencies
Install the required Python packages using pip:
```bash
pip install -r requirements.txt
```

### 5. Run the Application
Start the Flask development server:
```bash
python app.py
```

### 6. Access the App
Open your web browser and navigate to:
[http://127.0.0.1:5000](http://127.0.0.1:5000)

## Project Structure

- `app.py`: Main application logic, database models, and routes.
- `requirements.txt`: List of Python dependencies.
- `templates/`: Folder containing HTML templates.
- `instance/`: Created automatically; contains the SQLite database (`notes.db`).
