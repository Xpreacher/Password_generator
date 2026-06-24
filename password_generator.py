#Password Generator Project
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters= int(input("How many letters would you like in your password?\n")) 
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

#Eazy Level - Order not randomised:
#e.g. 4 letter, 2 symbol, 2 number = JduE&!91
password = ""
for Pass in range(nr_letters):
    random_letters = random.choice(letters)
    password += random_letters

password_sy = password
for _ in range(nr_symbols):
    random_symbols = random.choice(symbols)
    password_sy += random_symbols

passworD = password_sy
for x in range(nr_numbers):
    random_numbers = random.choice(numbers)
    passworD += random_numbers
print(f"This is A weak password\n{passworD}")
print("AND")


#Hard Level - Order of characters randomised:
#e.g. 4 letter, 2 symbol, 2 number = g^2jk8&P

password_list = []
for x in range(nr_letters):
    password_list.append(random.choice(letters))

for x in range(nr_symbols):
    password_list.append(random.choice(symbols))

for x in range(nr_numbers):
    password_list.append(random.choice(numbers))

random.shuffle(password_list)
password = ''.join(password_list)
print(f"This is A Strong password\n{password}")
print("Your choice")