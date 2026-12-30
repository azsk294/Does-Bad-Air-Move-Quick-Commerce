import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("AQI_API_KEY")

url = "https://airquality.xkdr.org/v1/meta"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

response = requests.get(url, headers=headers)

print("Status:", response.status_code)

if response.status_code == 200:
    print("Successfully connected to XKDR!")
    print(response.json())
else:
    print(response.text)