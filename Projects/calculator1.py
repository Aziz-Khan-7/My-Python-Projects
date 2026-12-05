# A simple python calculator

print('~' * 100)

op = input("What operation do you want to use? (+ - * /) ")

num_1 = int(input("First Number: "))
num_2 = int(input("Second Number: "))

print('~' * 100)

if op == '+':
    print(f'The answer is {num_1 + num_2}')
elif op == '-':
    print(f'The answer is {num_1 - num_2}')
elif op == '/':
    print(f'The answer is {num_1 / num_2}')
elif op == '*':
    print(f'The answer is {num_1 * num_2}')
else:
    print(f'Invalid Operation: "{op}" please try again')

print('~' * 100)

