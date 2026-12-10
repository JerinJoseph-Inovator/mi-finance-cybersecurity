import requests
import re

URL = "http://127.0.0.1:8000/accounts/login/"

passwords = [
    f"password{i}" for i in range(1, 100)
]

# Insert Alice's correct password at attempt 73
passwords.insert(72, "redqueen")

session = requests.Session()

# Get the login page and CSRF token
response = session.get(URL)

csrf_token = re.search(
    r'name="csrfmiddlewaretoken" value="([^"]+)"',
    response.text
).group(1)

print("Starting login attempts...\n")

for attempt, password in enumerate(passwords, start=1):

    data = {
        "username": "alice",
        "password": password,
        "csrfmiddlewaretoken": csrf_token,
    }

    response = session.post(URL, data=data)

    print(f"Attempt {attempt}: {password}")

    if response.url.endswith("/expenses/list/"):
        print("\nSUCCESS! Correct password found.")
        print(f"Total attempts: {attempt}")
        break

    print("Login failed.\n")

else:
    print("Password not found.")
