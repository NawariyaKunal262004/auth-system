from user import User

class AuthSystem:
    def __init__ (self):
        self.users ={}

    def register(self, username , email , password):
        if username in self.users:
            return "Username already exists"

        self.users[username] = User(username, email, password)
        return "User registered successfully" 
    

    def login(self, username, password):
        if username not in self.users:
            return "User ot found"
        
        return self.users[username].login(password)
    
    def logout(self, username):

        if username not in self.users:
            return "User not found"
        
        return self.users[username].logout()




