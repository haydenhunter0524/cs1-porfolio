#PlayPig.py



import random


random.seed(32)

def roll_dice():
   dice1 = random.randrange(1,7)
   dice2 = random.randrange(1,7)
   print(f" rolled: {dice1} and {dice2}")
   
   total = dice1 + dice2
   return total 

def PlayPig():
   
    total_rolls = [ ] #??
    total_score = 0
    total = 0
    while total_score < 100 and total_score >= 0: 
        print(f"Your total is {total_score}")
        choice = input("Press ENTER to roll or type STOP:")
        choice = choice.upper()
        
        if choice != "STOP": 
                
                total = roll_dice()
                if total == 12:
                    total = total * 2
                if total > 2:
                    print(f"points earned: {total}")
                    total_rolls += [total]
                    total_score += total
                   
                else:
                    print("You rolled a 1 and a 1. You lose!")
                    total_score = -1
                    total_rolls = []
                    
                
        elif choice == "STOP":
            total_score = -1
            total_rolls = []
    else:
        if total_score >= 100:
            print(f"Your total is {total_score}. You reached 100!")
        
    
    return total_rolls


print("Welcome to PlayPig!")

PlayersList = [ ]
x = 1
NumPlayers = int(input("How many players?"))

while x <= NumPlayers :
    player_name = input(f"Enter player {x} name:")
    PlayersList += [player_name]
    x += 1
    
    
wins = [] 
total = 0

for name in PlayersList:
    print(f"\n{name}, its your turn!" )
    wins += [PlayPig()]
   
print(wins)

print("\nResults:")
x = 0

for name in PlayersList:
    
    print(f"\n{name}: ")
    if wins[x] == []:
        print("Did not win")
        x += 1
    else:
        print(wins[x])
        x += 1
    
lengths = []
    
for i in range(len(wins)):
    if len(wins[i]) == 0:
        wins[i] = [1,1,11,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1111]
    lengths += [len(wins[i])]


winner = min(lengths)

x = lengths.index(winner)

y = lengths.count(winner)

if winner >= 40:
    print("no winners this round")

   

elif y >= 2:
    z = x
    for num in range(0,y):
        print(f"\nThe winners are {PlayersList[z]} in {winner} rolls!")
        z = lengths.index(winner,x + 1)
        
        x = lengths.index(winner, x )

else:
    print(f"\nThe winner {PlayersList[x]} is in {winner} rolls!")
            