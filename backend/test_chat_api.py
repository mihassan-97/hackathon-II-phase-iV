import requests
import json

response = requests.post(
    "http://127.0.0.1:8000/chat",
    json={"message": "Summarize my todos"}
)

print("Status Code:", response.status_code)
print("Response:")
print(json.dumps(response.json(), indent=2))
