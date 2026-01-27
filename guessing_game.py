secret_word = "gigi"
guess = "" #user's guess
guess_count = 0
guess_limit = 3
out_of_guess = False #out of guesses is true, the user loos, they're out of the game
               #they have guesses left

while guess != secret_word and not (out_of_guess):
    if guess_count < guess_limit: #user havent guess the total number of guesses
        guess = input("Enter the word: ") #USER INPUT
        guess_count += 1 #incrementing the guess count if the user guess wrong
    else:
        out_of_guess = True

if out_of_guess:
    print("you loss")
else:
    print("you win!")
