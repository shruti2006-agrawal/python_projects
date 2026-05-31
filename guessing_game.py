import random
secret = random.randint(1,10)
attempt = 0
chances = 5
    
while True:
    #print(secret)
    guess = int(input("Enter your guess:"))
    attempt += 1
    if guess>secret:
        chances -= 1 
        print("Too High")
        print("Remaining Chances:", chances)
    elif guess<secret:
         chances -= 1
         print("Too Low")
         print("Remaining Chances:", chances)
    if guess==secret:
        print("Correct Guess!")
        print("You guessed in", attempt,"attempts")
        break
    if chances == 0:
        print("Game Over!")
        print("The correct answer was:", secret)
        break 