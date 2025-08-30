import requests
import uuid

ENDPOINT = "https://todo.pixegami.io"


def test_can_create_task():
    payload = new_task_payload()
    create_task_response = create_task(payload)
    assert create_task_response.status_code == 200

    data = create_task_response.json()
    task_id = data["task"]["task_id"]

    get_task_by_id_response = get_task(task_id)
    assert get_task_by_id_response.status_code == 200

    get_task_data = get_task_by_id_response.json()
    assert get_task_data["content"] == payload["content"]
    assert get_task_data["user_id"] == payload["user_id"]


def test_can_update_task():
    # create a task
    payload = new_task_payload()
    create_task_response = create_task(payload)
    assert create_task_response.status_code == 200
    task_id = create_task_response.json()["task"]["task_id"]

    # update the task
    new_payload = {
        "user_id": payload["user_id"],
        "task_id": task_id,
        "content": "test_content_updated",
        "is_done": True,
    }

    update_task_response = update_task(new_payload)
    assert update_task_response.status_code == 200

    # get and validate the chganges
    get_task_response = get_task(task_id)
    assert get_task_response.status_code == 200
    get_task_data = get_task_response.json()
    assert get_task_data["content"] == new_payload["content"]
    assert get_task_data["is_done"] == new_payload["is_done"]

def test_can_list_tasks():
    n = 3
    payload = new_task_payload()
    for _ in range(n):        
        create_task_response = create_task(payload)
        assert create_task_response.status_code == 200
    user_id = payload["user_id"]
    get_list_tasks_response = get_list_tasks(user_id)
    assert get_list_tasks_response.status_code == 200
    data = get_list_tasks_response.json()
    tasks = data["tasks"]
    assert len(tasks) == n

def test_can_delete_task():
     # create a task
     payload = new_task_payload()
     create_task_response = create_task(payload)
     assert create_task_response.status_code == 200
     task_id = create_task_response.json()["task"]["task_id"]

     # delete a task     
     delete_task_response = delete_task(task_id)
     assert delete_task_response.status_code == 200

     #verify task deleted
     get_task_response = get_task(task_id)
     get_task_response.status_code == 404
    

def create_task(payload):
    return requests.put(ENDPOINT + "/create-task", json=payload)

def update_task(payload):
    return requests.put(ENDPOINT + "/update-task", json=payload)

def get_task(task_id):
    return requests.get(ENDPOINT + f"/get-task/{task_id}")

def get_list_tasks(user_id):
     return requests.get(ENDPOINT + f"/list-tasks/{user_id}")

def delete_task(task_id):
     return requests.delete(ENDPOINT + f"/delete-task/{task_id}")
     

def new_task_payload():
        user_id = f"testuser_{uuid.uuid4().hex}"
        content = f"content_{uuid.uuid4().hex}"
        return {
        "content": content,
        "user_id": user_id,
        "is_done": False,
    }
    
