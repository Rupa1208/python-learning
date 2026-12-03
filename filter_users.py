import json
matched=0
try:
    with open("users.json") as file:
        users_data=json.load(file)
        for user in users_data:
            try:
               matched_email = user.get('email', "")
               if(matched_email.endswith(".biz")):
                   matched+=1
                   print(f"Name:{user.get('name', 'N/A')}, Email: {matched_email}")
            except (AttributeError) as e:
                print("Invalid Value/Key:", e)
        print(f"Total Users with .biz email: {matched}")
except (FileNotFoundError) as e:
    print("Given file is not found:", e)
except (json.JSONDecodeError) as e:
    print("Given file json format is improper:", e)
