# A level 2 calculator (compared to my first one!)

print('~' * 100)

name = print("WWelcome to the 'Calculator' ")

print('~' * 100)

# a while loop so the program runs infinitly unless they press 'q'

while True:
    op = input("Enter a operator (+,-,/,*) or 'q' to quit ")

    print('~' * 100)

    if op == 'q':
        print("Goodbye!")
        print('~' * 100)
        break

# Asks user for numbers and bases on operator, does the calculation

    num_1 = float(input("Enter first number "))
    num_2 = float(input("Enter second number "))

    print('~' * 100)

    if op == '+':
        print("Result is: ", num_1 + num_2)
    elif op == '-':
        print("Result is: ", num_1 - num_2)
    elif op == '/':
        print("Result is: ", num_1 / num_2 if num_2 != 0 else "Cannot divide by 0")
    elif op == '*':
        print(num_1 * num_2)
    else:
        print("Enter a valid operation")
        
# End of Calculator (^_^)

