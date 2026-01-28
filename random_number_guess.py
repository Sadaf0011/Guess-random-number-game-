import random

print("Computer is thinking about any number, you need to guess it!!")
print("Lets get started!!")

gen = random.randint(1, 100)

while True:
    try:
        num = int(input("\nguess the number between 1 to 100 :"))
        if num > gen:
            print("generated number is less then", num)

        elif num < gen:
            print("generated number is greater then", num)

        elif num == gen:
            print("this the Correct number, you won!!")
            break
    except ValueError:
        print("please enter a valid number")