the_simcard_pin = "9157"
the_guess = ""
guess_limit = 3
guess_count = 0
out_of_guesses = False

print("You only 3 attempts")
while the_guess != the_simcard_pin and not out_of_guesses:
    if guess_count < guess_limit:
        the_guess = input("Please, enter pin to unlock device: ")
        guess_count += 1

        if the_guess != the_simcard_pin and guess_count != 3:
            attempts_remaining = guess_limit - guess_count
            print ("⚠️",attempts_remaining,"remaining attempts")

    else:
        out_of_guesses = True
if out_of_guesses:
    print ("You're out of attempts. Simcard is blocked!")
else:
    print ("Hooray! Simcard unlocked.")
