class User: 
    def __init__(self , username , email , password):
        self.username = username
        self.email = email
        self.password = password
        self.is_logged_in = False

    def login(self,enterd_password):
        if self.password == enterd_password:
            self.is_logged_in = True
            print("Login Succcesful")

        else:
           print("wrong password")
    

    def logout(self):
        self.is_logged_in = False
        print("Logged out")