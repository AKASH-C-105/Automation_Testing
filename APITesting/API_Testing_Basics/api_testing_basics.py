
import requests
import pytest

urls = [
    "https://jsonplaceholder.typicode.com/posts/",
    "https://jsonplaceholder.typicode.com/users/",
    "https://jsonplaceholder.typicode.com/posts/2"
]

data = [
    {
        "user_id": 99,
        "id": 66,
        "title": "Sha aka",
        "body": "pytest1"
    },
    {
        "id": 60,
        "title": "12345",
        "body": "pytest2"
    },
    {
        "user_id": 90,
        "id": 66,
        "title": "Sha aka",
        "body": "pytest3"
    }
]

del_id =[1 , 2 ,3]

class Api:

    def __init__(self, url):
        self.url = url

    # GET
    def get(self):
        print("GET")
        response = requests.get(self.url)
        print(response.status_code)
        # print(response.json())

        return response

    # POST
    def post(self, data):
        print("POST")
        response = requests.post(self.url, json=data)
        print(response.status_code)
        print(response.json())

        return response

    # PUT
    def put(self, data):
        print("PUT")
        response = requests.put(
            self.url + str(data["id"] ),
            json=data
        )
        print(response.status_code)
        print(response.json())

        return response

    # DELETE
    def delete(self, user_id):
        print("DELETE")
        response = requests.delete(
            self.url + str(user_id)
        )
        print(response.status_code)

        return response


@pytest.mark.parametrize("url", urls)
def test_get(url):
    api = Api(url)
    response = api.get()

    assert response.status_code == 200


@pytest.mark.parametrize("payload", data)
def test_post(payload):
    url = "https://jsonplaceholder.typicode.com/posts/"
    api = Api(url)

    response = api.post(payload)

    assert response.status_code == 201

@pytest.mark.parametrize("payload",data)
def test_put(payload):
    url = "https://jsonplaceholder.typicode.com/posts/"
    api = Api(url)
    
    response = api.put(payload)
    
    assert response.status_code == 200

@pytest.mark.parametrize("user_id",del_id)
def test_delete(user_id):
    url = "https://jsonplaceholder.typicode.com/posts/"
    api = Api(url)
    
    response = api.delete(user_id)
    
    assert response.status_code == 200
