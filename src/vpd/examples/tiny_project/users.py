from db import call_db
def create_user(name: str) -> str:
    print("Creating User...")
    call = call_db(name)
    print(call)
    print("User Created.")
