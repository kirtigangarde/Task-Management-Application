
from app import app
from unittest.mock import patch

app.config["TESTING"] = True


# Test 1: Homepage loads successfully
def test_homepage_loads():

    with patch("app.search_tasks", return_value=[]), \
         patch("app.get_task_statistics", return_value={
             "total_tasks": 0,
             "pending_tasks": 0,
             "in_progress_tasks": 0,
             "completed_tasks": 0,
             "overdue_tasks": 0
         }):

        client = app.test_client()
        response = client.get("/")

        assert response.status_code == 200


# Test 2: Empty task title is rejected
def test_add_task_rejects_empty_title():

    client = app.test_client()

    response = client.post("/add-task", data={
        "title": "",
        "description": "Testing empty title",
        "due_date": "2027-01-15",
        "priority": "High"
    })

    assert response.status_code == 400
    assert b"Task title cannot be empty." in response.data


# Test 3: Invalid priority is rejected
def test_add_task_rejects_invalid_priority():

    client = app.test_client()

    response = client.post("/add-task", data={
        "title": "Testing priority",
        "description": "Testing invalid priority",
        "due_date": "2027-01-15",
        "priority": "Urgent"
    })

    assert response.status_code == 400
    assert b"Invalid priority selected." in response.data


# Test 4: Past due date is rejected
def test_add_task_rejects_past_due_date():

    client = app.test_client()

    response = client.post("/add-task", data={
        "title": "Past Date Test",
        "description": "Testing past due date",
        "due_date": "2020-01-01",
        "priority": "High"
    })

    assert response.status_code == 400
    assert b"Due date cannot be in the past." in response.data


# Test 5: Missing task returns 404
def test_edit_task_returns_404_for_missing_task():

    with patch("app.get_task_by_id", return_value=None):

        client = app.test_client()
        response = client.get("/edit-task/999999")

        assert response.status_code == 404
        assert b"Task not found" in response.data


# Test 6: Invalid task status is rejected
def test_edit_task_rejects_invalid_status():

    with patch("app.get_task_by_id", return_value={"task_id": 1}):

        client = app.test_client()

        response = client.post("/edit-task/1", data={
            "title": "Status Test",
            "description": "Testing invalid status",
            "due_date": "2027-01-15",
            "priority": "High",
            "status": "Started"
        })

        assert response.status_code == 400
        assert b"Invalid status selected." in response.data
# Test 7: Successful task creation
def test_add_task_successfully():

    with patch("app.add_task", return_value=101) as mock_add_task:

        client = app.test_client()

        response = client.post("/add-task", data={
            "title": "Automated Test Task",
            "description": "Testing successful task creation",
            "due_date": "2027-01-15",
            "priority": "High"
        })

        assert response.status_code == 302
        assert response.location == "/"

        mock_add_task.assert_called_once_with(
            "Automated Test Task",
            "Testing successful task creation",
            "2027-01-15",
            "High"
        )
        # Test 8: Successful task editing
def test_edit_task_successfully():

    with patch("app.get_task_by_id", return_value={"task_id": 1}), \
         patch("app.update_task") as mock_update_task:

        client = app.test_client()

        response = client.post("/edit-task/1", data={
            "title": "Updated Task",
            "description": "Testing successful editing",
            "due_date": "2027-01-15",
            "priority": "Medium",
            "status": "Completed"
        })

        assert response.status_code == 302
        assert response.location == "/"

        mock_update_task.assert_called_once_with(
            1,
            "Updated Task",
            "Testing successful editing",
            "2027-01-15",
            "Medium",
            "Completed"
        )
    # Test 9: Search and filters work correctly
def test_search_and_filters():

    with patch("app.search_tasks", return_value=[]) as mock_search, \
         patch("app.get_task_statistics", return_value={
             "total_tasks": 0,
             "pending_tasks": 0,
             "in_progress_tasks": 0,
             "completed_tasks": 0,
             "overdue_tasks": 0
         }):

        client = app.test_client()

        response = client.get(
            "/?search=meeting&priority=High&status=Pending"
        )

        assert response.status_code == 200

        mock_search.assert_called_once_with(
            "meeting", "High", "Pending"
        )


# Test 10: Successful task deletion
def test_delete_task_successfully():

    with patch("app.delete_task") as mock_delete_task:

        client = app.test_client()

        response = client.post("/delete-task/1")

        assert response.status_code == 302
        assert response.location == "/"

        mock_delete_task.assert_called_once_with(1)


# Test 11: Task title exceeding 100 characters is rejected
def test_add_task_rejects_long_title():

    client = app.test_client()

    response = client.post("/add-task", data={
        "title": "A" * 101,
        "description": "Testing long title",
        "due_date": "2027-01-15",
        "priority": "High"
    })

    assert response.status_code == 400
    assert b"Task title cannot exceed 100 characters." in response.data