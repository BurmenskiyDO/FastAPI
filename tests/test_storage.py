
from urllib import response

import httpx
from fastapi import status

def test_create_storage():
    response = httpx.post("http://127.0.0.1:8001/storages", 
                          json ={ "size" : 100,
                                 "lease_date" : "2024-06-30T12:00:00Z",
                                 "expiration_date" : "2024-07-30T18:00:00Z",}
                            )
    assert response.status_code == status.HTTP_201_CREATED
    assert response.json()["size"] == 100


def test_get_storage():
    response = httpx.get("http://127.0.0.1:8001/storages/3")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["id"] == 3
    
def test_get_deleted_storage():
    response = httpx.post("http://127.0.0.1:8001/storages",json ={ "size" : 100,
                                                                "lease_date" : "2024-06-30T12:00:00Z",
                                                                "expiration_date" : "2024-07-30T18:00:00",})
    response = httpx.delete("http://127.0.0.1:8001/storages/1")
    assert response.status_code == status.HTTP_204_NO_CONTENT
    response = httpx.get("http://127.0.0.1:8001/storages/1")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    
