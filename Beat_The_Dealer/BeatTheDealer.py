# BeatTheDealer.py

import random

random.seed(32)

def roll_dice():
   dice1 = random.randrange(1,7)
   dice2 = random.randrange(1,7)
   print(f" rolled: {dice1} and {dice2}")
   
   total = dice1 + dice2
   return total 

def player_turn():
    print("\nYour turn!")
    total = 0
    roll_again = "R"
    while roll_again != "s" :
      
        
        total += roll_dice()
        print(f"your total: {total}")
        
        
        if total > 21:
            print(f"\nBUST! you lose ${wager}") 
         
           
         
            print(f"your balance: ${balance - wager}")
            
           
            roll_again = "s"
        else:
            roll_again = input("Roll again or stay? (R/S)")
        
      
    return total 
       
           
      
def Dealer_turn():
    print("\nDealer's turn!")
    total = 0
    while total < 17 :
        
        total += roll_dice()
        print(f"Dealer total: {total}")
      
        if total > 21:
            print("BUST!")
            
    return total        

        
print("WELCOME TO BEAT THE DEALER!")      
balance = 100
print("Starting balnce: $100")
play_again = "Y"

while play_again != "N" and balance > 0:
    
    wager = int(input("Enter your wager:"))
    
    while wager > balance or wager < 1:
        print("error! not a valid wager!")
        wager = int(input("Enter your wager:"))
    
    player_total = 0
    
    Dealer_total = 0 
   
    player_total += player_turn()
    
    
    if player_total >= 22:
        balance -= wager 
        player_total = 0
        
    
    elif player_total != 0:
    
        Dealer_total += Dealer_turn() # change prolly
        
    if Dealer_total >= 22:
        Dealer_total = 0
        
    if player_total > Dealer_total:
        print(f"\nWIN! you gain ${wager}")
        balance += wager 
        print(f"your balance is ${balance}")
    elif Dealer_total > player_total and player_total != 0:
        print(f"\nLOSS! you lose ${wager}")
        balance -= wager
        print(f"your balance is ${balance}")
        
    elif player_total == Dealer_total and player_total != 0:
        print("\nits a tie!")
        print(f"your balance is ${balance}")
        
    if balance <= 0:
        print("\nyou lose to the dealer! try again next time!")
        play_again = "N"
    else:  
        play_again = input("\nPlay another round? (Y/N):")
        play_again = play_again.upper()
        
print("\nGAME OVER!")
print(f"final balance: ${balance}")      
print("Thanks for playing!")
        
        
