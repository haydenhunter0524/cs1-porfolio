#UserInformation.py

class UserInformation:
    
    def __init__(self, firstname, lastname, streetaddress, town, state, Email):
        
        self.firstname = firstname
        self.lastname = lastname 
        self.streetaddress = streetaddress
        self.town = town
        self.state = state
        self.Email = Email
        
    def DisplayName(self):
        self.firstname = self.firstname.upper()
        self.lastname = self.lastname.upper()
        print(f"{self.lastname}, {self.firstname}")
        
        
    def DisplayAddres(self):
        self.streetaddress = self.streetaddress.upper()
        self.state = self.state.upper()
        self.town = self.town.upper()
        print(f"{self.streetaddress}")
        print(f"{self.town}, {self.state}")
        
        
go = input("Enter STOP to end. Pres any key + ENTER to continue.")
go = go.upper()
count = 1
while go != "STOP":
    
    user = UserInformation(input("Enter your first name:"), input("Enter your last name:"), input("Enter your street address:"), input("Enter your town:"), input("Enter your state:"), input("Enter your Email:"))

    print(f"user{count}")
    user.DisplayName()
    user.DisplayAddres()
    print(user.Email)

    go = input("Enter STOP to end. Pres any key + ENTER to continue.")
    go = go.upper()
    count += 1
  
