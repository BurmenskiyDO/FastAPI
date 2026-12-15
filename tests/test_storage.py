import httpx
from fastapi import status

ip_address = "127.0.0.1"
port = "8001"

def test_create_storage():
    response = httpx.post(f"http://{ip_address}:{port}/storages", 
                          json ={ "size" : 100,
                                 "lease_date" : "2024-06-30T12:00:00Z",
                                 "expiration_date" : "2024-07-30T18:00:00Z",}
                            )
    assert response.status_code == status.HTTP_201_CREATED
    assert response.json()["size"] == 100
    
    
def test_create_storage_invalid_size():
    response = httpx.post(f"http://{ip_address}:{port}/storages", 
                          json ={ "size" : -100,
                                 "lease_date" : "2024-06-30T12:00:00Z",
                                 "expiration_date" : "2024-07-30T18:00:00Z",}
                          )
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT
    
    
def test_create_storage_invalid_dates():
    response = httpx.post(f"http://{ip_address}:{port}/storages", 
                          json ={ "size" : 100,
                                 "lease_date" : "not a date",
                                 "expiration_date" : "not a date",}
                          )
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT


def test_get_existing_storage():
    response = httpx.post(f"http://{ip_address}:{port}/storages", json={"size" : 250,
                                                                        "lease_date": "2022-06-30T12:00:00Z",
                                                                        "expiration_date": "2023-06-30T16:00:00Z"})
    storage_id = response.json()["id"]
    response = httpx.get(f"http://{ip_address}:{port}/storages/{storage_id}")
    assert response.status_code == status.HTTP_200_OK


def test_get_non_existant_storage():
    response = httpx.get(f"http://{ip_address}:{port}/storages/9999999")
    assert response.status_code == status.HTTP_404_NOT_FOUND

def test_delete_existing_storage():
    response = httpx.post(f"http://{ip_address}:{port}/storages",json={"size" : 150,
                                                                            "lease_date": "2025-06-30T12:00:00Z",
                                                                            "expiration_date": "2025-06-30T16:00:00Z"})
    storage_id = response.json()["id"]
    response = httpx.delete(f"http://{ip_address}:{port}/storages/{storage_id}")
    assert response.status_code == status.HTTP_204_NO_CONTENT

def test_delete_non_existant_storage():
    response = httpx.delete(f"http://{ip_address}:{port}/storages/1000")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    
def test_update_partial_storage():
    response = httpx.post(f"http://{ip_address}:{port}/storages",json={"size" : 2000,
                                                                       "lease_date": "2024-06-30T12:00:00Z",
                                                                       "expiration_date": "2024-06-30T16:00:00Z"})
    storage_id = response.json()["id"]
    response = httpx.patch(f"http://{ip_address}:{port}/storages/{storage_id}",json={"size":1000,
                                                                                    "expiration_date": "2026-10-30T16:00:00Z"})
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["size"] == 1000
    assert response.json()["lease_date"] == "2024-06-30T12:00:00Z"
    assert response.json()["expiration_date"] == "2026-10-30T16:00:00Z"
    
def test_update_partial_none_storage():
    response = httpx.post(f"http://{ip_address}:{port}/storages",json={"size" : 10000,
                                                                        "lease_date": "2024-06-30T12:00:00Z",
                                                                        "expiration_date": "2024-06-30T16:00:00Z"})
    storage_id = response.json()["id"]
    response = httpx.patch(f"http://{ip_address}:{port}/storages/{storage_id}",json={"size":None,
                                                                                     "lease_date":None,
                                                                                     "expiration_date":None})
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["size"] == 10000
    assert response.json()["lease_date"] == "2024-06-30T12:00:00Z"
    assert response.json()["expiration_date"] == "2024-06-30T16:00:00Z"
    