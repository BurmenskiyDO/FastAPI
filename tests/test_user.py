import httpx
from fastapi import status
from uuid import uuid4

ip_address = "127.0.0.1"
port = "8001"


def test_create_user():
    email = f"{uuid4().hex}@test.com"
    response = httpx.post(f"http://{ip_address}:{port}/users",json ={"username":"Oleg",
                                                                      "email":email,
                                                                      "password": "ababab"})
    assert response.status_code == status.HTTP_201_CREATED
    assert response.json()["username"] == "Oleg"
    assert response.json()["email"] == email

def test_create_user_used_email():
    email = f"{uuid4().hex}@test.com"
    response = httpx.post(f"http://{ip_address}:{port}/users",json ={"username":"Oleg",
                                                                          "email":email,
                                                                          "password": "ababab"})
    response = httpx.post(f"http://{ip_address}:{port}/users",json ={"username":"Oleg",
                                                                          "email":email,
                                                                          "password": "ababab"})
    assert response.status_code == status.HTTP_409_CONFLICT
    

def test_create_invalid_field():
    response = httpx.post(f"http://{ip_address}:{port}/users",json ={"username":"Oleg",
                                                                    "password": "ababab"})
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT

def test_get_user():
    email = f"{uuid4().hex}@test.com"
    response = httpx.post(f"http://{ip_address}:{port}/users",json ={"username":"Oleg",
                                                                        "email":email,
                                                                        "password": "ababab"})
    user_id = response.json()["id"]
    response = httpx.get(f"http://{ip_address}:{port}/users/{user_id}")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["username"] == "Oleg"
    assert response.json()["email"] == email

def test_get_non_existant_user():
    email = f"{uuid4().hex}@test.com"
    response = httpx.post(f"http://{ip_address}:{port}/users",json ={"username":"Oleg",
                                                                        "email":email,
                                                                        "password": "ababab"})
    user_id = response.json()["id"]
    response = httpx.delete(f"http://{ip_address}:{port}/users/{user_id}")
    response = httpx.get(f"http://{ip_address}:{port}/users/{user_id}")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    

def test_update_partial_user():
    email = f"{uuid4().hex}@test.com"
    new_email = f"{uuid4().hex}@testtest.com"
    response = httpx.post(f"http://{ip_address}:{port}/users",json ={"username":"Oleg",
                                                                        "email":email,
                                                                        "password": "ababab"})
    user_id = response.json()["id"]
    response = httpx.patch(f"http://{ip_address}:{port}/users/{user_id}",json ={"email":new_email})
    
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["email"] == new_email
    assert response.json()["username"] == "Oleg"


def test_update_partial_null_user():
    email = f"{uuid4().hex}@test.com"
    response = httpx.post(f"http://{ip_address}:{port}/users",json ={"username":"Oleg",
                                                                        "email":email,
                                                                        "password": "ababab"})
    user_id = response.json()["id"]
    response = httpx.patch(f"http://{ip_address}:{port}/users/{user_id}",json ={"username":None,
                                                                      "email":None})
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["username"] == "Oleg"
    assert response.json()["email"] == email

def test_update_user_used_email():
    first_user_email = f"{uuid4().hex}@test.com"
    second_user_email = f"{uuid4().hex}@testtest.com"
    response = httpx.post(f"http://{ip_address}:{port}/users",json ={"username":"Oleg",
                                                                    "email":first_user_email,
                                                                    "password": "ababab"})
    response = httpx.post(f"http://{ip_address}:{port}/users",json ={"username":"Oleg",
                                                                        "email":second_user_email,
                                                                        "password": "ababab"})
    user_id = response.json()["id"]
    response = httpx.patch(f"http://{ip_address}:{port}/users/{user_id}",json={"email":first_user_email})
    assert response.status_code == status.HTTP_409_CONFLICT
    
def test_delete_existing_user():
    email = f"{uuid4().hex}@test.com"
    response = httpx.post(f"http://{ip_address}:{port}/users",json ={"username":"Oleg",
                                                                        "email":email,
                                                                        "password": "ababab"})
    user_id = response.json()["id"]
    response = httpx.delete(f"http://{ip_address}:{port}/users/{user_id}")
    assert response.status_code == status.HTTP_204_NO_CONTENT

def test_delete_non_existant_user():
    email = f"{uuid4().hex}@test.com"
    response = httpx.post(f"http://{ip_address}:{port}/users",json ={"username":"Oleg",
                                                                        "email":email,
                                                                        "password": "ababab"})
    user_id = response.json()["id"]
    response = httpx.delete(f"http://{ip_address}:{port}/users/{user_id}")
    assert response.status_code == status.HTTP_204_NO_CONTENT
    response = httpx.delete(f"http://{ip_address}:{port}/users/{user_id}")
    assert response.status_code == status.HTTP_404_NOT_FOUND