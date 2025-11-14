from datetime import datetime
class User:
    def __init__(self, username, email, password):
        self.username = username
        self.__email = email
        self.password = password

    def get_email(self):
        print(f"Email accessed at {datetime.now()}")
        return self.__email

    def set_email(self, new_email):
        if "@" in new_email:
            self.__email = new_email


user1 = User("dantheman", "dan@gmail", "123")
print(user1.get_email())

user1.set_email("Danny@gmail")
print(user1.get_email())
