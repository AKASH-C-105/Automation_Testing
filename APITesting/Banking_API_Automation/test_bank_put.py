import requests

url = "http://127.0.0.1:5001/api/beneficiaries/"

headers = {
    "Authorization": "Bearer demo-token-123"
}
up_id = 1
data = {
    "name": "Janu",
    "account_number": "102xxx2341"
}
response = requests.put(url+str(up_id),headers=headers,json=data)
print("Status Code : ", response.status_code)
print("Response : ",response.json())

if response.status_code == 200:
    print("PUT API TEST PASSED")
else:
    print("PUT API TEST FAILED")