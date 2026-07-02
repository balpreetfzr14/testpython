attempt = 0
guess = 0
secret = 24
heart = 5
while attempt < 5:
    attempt = attempt+1
    guess = int(input("enter a guess between 1 and 50"))
    if guess == secret:
        print("you win")
    elif abs(guess - secret) <= 5:
        print("your guess is 🔥 hot")
    elif abs(guess - secret) <= 10:
        print("your guess is 🌡️ warm")
    elif abs(guess - secret) <= 20:
        print("your guess is 🥶 cold")
    elif abs(guess - secret) > 20:
        print("your guess is 🧊 ice cold")
    if guess != secret:
        heart = heart - 1
        print("you have",heart,"hearts left")
    if heart == 0:
        print("you lose")
