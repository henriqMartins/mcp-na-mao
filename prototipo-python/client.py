from jsonrpcclient import request, parse
import requests

def make_request(method, params=None):
    response = requests.post(
        "http://localhost:5000",
        json=request(method, params),
        headers={"Content-Type": "application/json"},
    )
    return parse (response.json())

result = make_request("subtract", [42, 23])
print(f"subtract result: {result}")

result = make_request("add", [10, 20])
print(f"add result: {result}")

result = make_request("get_data")
print(f"get_data result: {result}")