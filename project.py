secret = 29
attempts = 5
while attempts > 0:
    guess = int(input("Guess the number! (1-50): "))
    if guess == secret:
        print("Yay! You have guessed the number!")
        break
    difference = abs(secret - guess)
    if difference > 20:
        print("Ice cold. Try again.")
    elif difference > 10:
        print("Cold. Try again.")
    elif difference > 5:
        print("Warm. Getting there...")
    else:
        print("Hot! Very close.")

    attempts -= 1

    print("Lives:", end=" ")
    for i in range(attempts):
        print("*", end=" ")
    print()

if attempts == 0:
    print("You lost!")
    print("The secret number was", secret)