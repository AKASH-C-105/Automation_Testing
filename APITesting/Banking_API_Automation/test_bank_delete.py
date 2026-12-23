import requests

url = "http://127.0.0.1:5001/api/beneficiaries/"

headers = {
    "Authorization": "Bearer demo-token-123"
}
del_id = 1
response = requests.delete(url+str(del_id),headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.json())

if response.status_code == 200:
    print("DELETE API TEST PASSED")
else:
    print("DELETE API TEST FAILED")