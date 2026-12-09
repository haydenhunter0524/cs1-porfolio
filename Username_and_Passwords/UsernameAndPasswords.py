#UsernameAndPassword.py

userlists = []
passlists = []


with open ("usernamesAndPasswords-2.text", mode = "r") as UserAndPass:
    for record in UserAndPass:
        
        userlist, passlist = record.split()
        
        userlists += [userlist]
        passlists += [passlist]
        

user = input("Username:")

if user not in userlists:
    print(f"{user} is not found.")
    
else:
    
    password = input("Password:")
   
    
    if password not in passlists:
        print("Invalid password.")
        
    elif passlists.index(password) == userlists.index(user):
        print("Login successful.")
        
    else:
        print("Invalid password.")
