from datetime import datetime
class User:
    def __init__(self, username, email, password):
        self.username = username
        self.__email = email
        self.password = password

    @property
    def email(self):
        print("Email accessed")
        return self.__email

    @email.setter
    def email(self,new_email):
        if "@" in new_email:
            self.__email = new_email
            print("Email updated")
        else:
            print(f"{new_email} is not a vaild email")

user1 = User("Dantheman", "dan@gmail.com", "123")
user1.email="fegewfwagzw"
user1.email="Denny@gmail.com"
print(user1.email)

