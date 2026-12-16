import requests

try:
    response = requests.get("https://api.github.com/users/farazoo-dev", timeout=5)
    print("Status:", response.status_code)     # 200 = success

    data = response.json()
    print("Username:", data["login"])
    print("Repos:", data["public_repos"])
    print("Country:", data.get("location", "unknown"))

except requests.exceptions.RequestException:
    print("Could not reach the internet")