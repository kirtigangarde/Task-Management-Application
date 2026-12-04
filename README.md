# Task Management Application

A web-based Task Management Application built using Python, Flask, and MySQL. It allows users to create, view, update, delete, search, and organize tasks through a simple web interface.

## Features

- Create new tasks with a title, description, due date, and priority.
- View all tasks in a centralized dashboard.
- Update task details and track task status.
- Delete tasks.
- Search tasks by title.
- Filter tasks by priority and status.
- View dashboard statistics, including total, pending, in-progress, completed, and overdue tasks.
- Validate user inputs, including task titles, priorities, statuses, and due dates.
- Store task information in a MySQL database.
- Automated route testing using pytest.

## Technology Stack

- **Programming Language:** Python
- **Backend Framework:** Flask
- **Database:** MySQL
- **Database Connector:** mysql-connector-python
- **Frontend:** HTML, CSS
- **Environment Configuration:** python-dotenv
- **Testing:** pytest

## Project Structure

```text
Task_Management_App/
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   ├── add_task.html
│   └── edit_task.html
│
├── app.py
├── database.py
├── test_app.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

## Database Design

Database name: `task_management_db`

Table name: `tasks`

| Column | Description |
|---|---|
| task_id | Primary key, auto-increment |
| title | Task title |
| description | Task description |
| due_date | Task deadline |
| priority | Low, Medium, or High |
| status | Pending, In Progress, or Completed |
| created_at | Task creation timestamp |

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Task_Management_App
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the MySQL database

Open MySQL Workbench and execute:

```sql
CREATE DATABASE task_management_db;
```

Create the `tasks` table using the schema documented above.

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=task_management_db
```

Replace the placeholder with your own MySQL password.

**Important:** Never upload your actual `.env` file or database password to GitHub.

### 6. Run the application

```bash
python app.py
```

Open the application in your browser at:

`http://127.0.0.1:5000/`

## Running Automated Tests

Run the test suite using:

```bash
python -m pytest -v
```

The current test suite contains 11 tests covering homepage loading, input validation, task creation, task editing, searching, filtering, and deletion.

## Future Enhancements

- User authentication and account management.
- Pagination for large task lists.
- Improved dashboard visualizations.
- REST API integration.
- Application deployment.

## Author

MSc Computer Science Graduate | Python and SQL Developer