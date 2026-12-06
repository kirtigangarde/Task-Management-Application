import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():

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

        return cursor.lastrowid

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

        return cursor.fetchall()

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

        return cursor.fetchone()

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

                COALESCE(
                    SUM(status = 'Pending'), 0
                ) AS pending_tasks,

                COALESCE(
                    SUM(status = 'In Progress'), 0
                ) AS in_progress_tasks,

                COALESCE(
                    SUM(status = 'Completed'), 0
                ) AS completed_tasks,

                COALESCE(
                    SUM(
                        due_date < CURDATE()
                        AND status != 'Completed'
                    ), 0
                ) AS overdue_tasks

            FROM tasks
        """

        cursor.execute(query)

        return cursor.fetchone()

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

        return cursor.fetchall()

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()