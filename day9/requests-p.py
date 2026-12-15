
import requests

# Send a request to an API
response = requests.get(
    "https://jsonplaceholder.typicode.com/todos/1"
)

# Check request status
print("Status Code:", response.status_code)

# Convert JSON into Python data
data = response.json()

# Display information
print("Title:", data["title"])
print("Completed:", data["completed"])
