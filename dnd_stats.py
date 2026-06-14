import random
import time

#We have to roll 24 dices/d6 and
#keep the highest 18, throw away the lower 6
#line up the 18 numbers into 3 rows
#add the columns to equal a stat
#choice to reroll

def roll_stats():

    rolls = []
    
    for i in range(24):
        roll = random.randint(1, 6)
        rolls.append(roll)
    
    rolls.sort(reverse=True)
    
    rolled = rolls[0:18]
    
    row1 = rolled[0:6]
    row2 = rolled[6:12]
    row3 = rolled[12:18]
    
    print(row1)
    print(row2)
    print(row3)
    
    stats = []
    
    for i in range(6):
        x = (row1[i] + row2[i] + row3[i])
        stats.append(x)
    
    print(stats)
    print("your total number of stats are = " + (str(sum(stats))))


while True:
    roll_stats()

    again = input("\nRoll again? (y/n): ").strip().lower()
    
    if again != "y":
        print("Exiting stat roller. Goodbye!")
        time.sleep(1.5)
        break





