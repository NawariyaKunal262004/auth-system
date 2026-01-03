from auth_system import AuthSystem

auth = AuthSystem()

print(auth.register("kunal", "kunal@gmail.com","1234"))
print(auth.register("kunal", "test@gmail.com", "00000"))

print(auth.login("kunal", "1234"))
print(auth.logout("kunal"))

print(auth.login("rahul", "11111")) 