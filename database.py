
import os
import mysql.connector
from dotenv import load_dotenv

# Load database settings from the .env file
load_dotenv()


def get_db_connection():
    """Create and return a connection to the MySQL database."""

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", 3306)),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection


def add_task(title, description, due_date, priority):

    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO tasks (title, description, due_date, priority)
            VALUES (%s, %s, %s, %s)
        """

        values = (title, description, due_date, priority)

        cursor.execute(query, values)
        connection.commit()

        task_id = cursor.lastrowid

        return task_id

    except mysql.connector.Error:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def get_all_tasks():

    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM tasks ORDER BY created_at DESC"

        cursor.execute(query)
        tasks = cursor.fetchall()

        return tasks

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def get_task_by_id(task_id):

    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM tasks WHERE task_id = %s"

        cursor.execute(query, (task_id,))

        task = cursor.fetchone()

        return task

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def update_task(task_id, title, description, due_date, priority, status):

    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            UPDATE tasks
            SET title = %s,
                description = %s,
                due_date = %s,
                priority = %s,
                status = %s
            WHERE task_id = %s
        """

        values = (title, description, due_date, priority, status, task_id)

        cursor.execute(query, values)
        connection.commit()

    except mysql.connector.Error:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def delete_task(task_id):

    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        query = "DELETE FROM tasks WHERE task_id = %s"

        cursor.execute(query, (task_id,))
        connection.commit()

    except mysql.connector.Error:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def get_task_statistics():

    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                COUNT(*) AS total_tasks,
                SUM(status = 'Pending') AS pending_tasks,
                SUM(status = 'In Progress') AS in_progress_tasks,
                SUM(status = 'Completed') AS completed_tasks,
                SUM(due_date < CURDATE() AND status != 'Completed') AS overdue_tasks
            FROM tasks
        """

        cursor.execute(query)
        statistics = cursor.fetchone()

        return statistics

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def search_tasks(search_term="", priority="", status=""):

    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM tasks WHERE 1=1"
        values = []

        if search_term:
            query += " AND title LIKE %s"
            values.append(f"%{search_term}%")

        if priority:
            query += " AND priority = %s"
            values.append(priority)

        if status:
            query += " AND status = %s"
            values.append(status)

        query += " ORDER BY created_at DESC"

        cursor.execute(query, tuple(values))
        tasks = cursor.fetchall()

        return tasks

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
