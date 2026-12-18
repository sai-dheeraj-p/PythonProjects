#CLOSURES
#A closure is a function having access to the scope of its parent
#function even after the parent function has returned.

a1=('-'*99)
print(a1)

def parent_function(person, coins):
    #coins = 3

    #nested function
    def play_game():
        #accessing and modifying the enclosing variable
        nonlocal coins
        coins -= 1

        if coins > 1:
            print("\n" + person + " has " + str(coins) + " coins left.")
        elif coins == 1:
            print("\n" + person + " has " + str(coins) + " coin left.")
        else:
            print("\n" + person + " is out of coins.")

    #returning the function itself, not calling it
    return play_game

a1=('-'*99)
print(a1)

#creating two separate closures
tommy = parent_function("Tommy", 3)
jenny = parent_function("Jenny", 5)

#calling Tommy's closure
tommy()
tommy()

#calling Jenny's closure
jenny()

#calling Tommy's closure again
tommy()

a1=('-'*99)
print(a1)

#calling Jenny's closure again
jenny()
jenny()