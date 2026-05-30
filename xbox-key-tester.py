list of keys to test
keys = [
    "key1",
    "key2",
    "key3"
]

xbox server url
url = "https://xbox.com/api/authenticate"

for key in keys:
    # send request to xbox server with current key
    response = requests.post(url, data={"key": key})

    # check if authentication was successful
    if response.status_code == 200:
        print(f"Key {key} is valid!")
    else:
        print(f"Key {key} is invalid.")
