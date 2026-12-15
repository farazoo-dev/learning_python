
import requests

print("===== COUNTRY INFORMATION FINDER =====")

country = input("Enter country name: ").strip()

url = f"https://countries.dev/name/{country}"

try:
    response = requests.get(url, timeout=15)

    print("Status Code:", response.status_code)

    response.raise_for_status()

    result = response.json()

    country_data = None

    for item in result:
        if item["name"].lower() == country.lower():
            country_data = item
            break

    if country_data:
        print("\n========== COUNTRY DETAILS ==========")
        print("Country:", country_data["name"])
        print("Capital:", country_data["capital"])
        print("Region:", country_data["region"])
        print("Population:", country_data["population"])

    else:
        print("Country not found!")

except requests.exceptions.RequestException:
    print("Unable to connect to the API.")

except ValueError:
    print("Unable to read the API response.")