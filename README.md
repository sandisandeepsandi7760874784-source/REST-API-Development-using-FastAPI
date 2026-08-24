# Student Management REST API

A beginner-friendly REST API built with Python, FastAPI, and SQLAlchemy. It uses SQLite as the local database.

## Project Structure
- `main.py`: The entry point for the FastAPI application. It contains all the API routes/endpoints.
- `database.py`: Handles the database connection and setup using SQLAlchemy.
- `models.py`: Defines the SQLAlchemy database models (how data is stored in the tables).
- `schemas.py`: Defines Pydantic schemas for request data validation and response serialization.
- `crud.py`: Contains reusable functions for CRUD (Create, Read, Update, Delete) database operations.
- `requirements.txt`: Lists all the Python packages required to run this project.

## Setup Instructions

1. **Create a virtual environment (optional but highly recommended):**
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment:**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the API

1. **Start the FastAPI server:**
   Run the following command in your terminal:
   ```bash
   uvicorn main:app --reload
   ```

2. **Access the API:**
   - The API will be running locally at: `http://127.0.0.1:8000`
   - **Interactive API Documentation (Swagger UI):** `http://127.0.0.1:8000/docs`
   - Alternative Documentation (ReDoc): `http://127.0.0.1:8000/redoc`

*Note: The database file (`student_db.db`) will be automatically created in the project folder when you run the application for the first time.*
