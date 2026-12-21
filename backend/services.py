import requests
def get_random_joke():
    url = "https://v2.jokeapi.dev/joke/Any"

    response = requests.get(url,timeout=10)
    if response.status_code == 200:
        data = response.json()
        if data["type"] == "single":
            return data["joke"]
        else:
            return data["setup"] + " " + data["delivery"]
    else:
         return None
        