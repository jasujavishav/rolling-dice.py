import random

while True:
    ini= input('Do you want to roll the dice? (y/n): ').lower()
    if ini == "y":
        num1 = random.randint (1,6)
        num2 = random.randint (1,6)

        print(f"{num1}, {num2}")
    elif ini =="n":
        print('Thanks for playing')
        break
    else:
        print('Input invalid, type again')