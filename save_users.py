import requests, json
clean_users=[]
total=0
try:
    response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10)
    response.raise_for_status()
    response_data = response.json()
    for user in response_data:
        try:
           clean_users.append({
               "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "city": user["address"]["city"]
           })
           total+=1
        except (ValueError, KeyError) as e:
            print("Invalid Value/Key:", e)
    with open("users.json","w") as out_file:
        out_file.write(json.dumps(clean_users, indent=2))
    print(f"Total Users: {total}")
except (requests.exceptions.RequestException) as e:
    print("An error occurred:", e)