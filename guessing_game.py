#var, if, while
secret_word = "gigi"
guess = "" #store user input
guess_count = 0 #count karega ki user ne kitne guess abhi tak bana chuka h
guess_limit = 3 #no. of guesses 3 h
out_of_guess = False #boolen

while guess != secret_word and not (out_of_guess):
    if guess_count < guess_limit:
     guess = input("Guess the word: ") #user se input le rhe
     guess_count += 1
    else:
        out_of_guess = True

if out_of_guess:
    print("You Loss")
else:
    print("You Win!")
