import requests
i=1
while i<4:
    try:
     response = requests.get("https://jsonplaceholder.typicode.com/users/"+str(i))
     i+=1
     data = response.json()
     print(response.status_code)
     print(data["name"], "-", data["email"],"-", data["address"]["city"])
    except (requests.exceptions.RequestException,KeyError) as e:
        print("An error occurred:", e)
        break