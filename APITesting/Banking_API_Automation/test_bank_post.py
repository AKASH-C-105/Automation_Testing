import requests

url = "http://127.0.0.1:5001/api/beneficiaries"

headers = {
    "Authorization": "Bearer demo-token-123"
}

data = {
    "name": "Akash",
    "account_number": "102xxx2341"
}
response = requests.post(url,headers=headers,json=data)

if response.status_code == 201:
    print(response.text)
    data = response.json()

    print("Beneficiary ID:", data["id"])
    print("Name:", data["name"])
    print("Account Number:", data["account_number"])
    print("API POST PASSED")
else:
    print("API POST FAILED")
