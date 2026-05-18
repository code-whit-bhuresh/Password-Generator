import random
import string

def Password_Generator():
    print("\n---Welcome to Python Password Generator---\n")
    
    str1 = list(string.ascii_lowercase)
    str2 = list(string.ascii_uppercase)
    str3 = list(string.digits)
    str4 = list(string.punctuation)
    user_input = input("Enter The How Many Caracters in  your password : ")
    while True:
        try:

            characters_number = int(user_input)

            if characters_number < 8:

                print("Your number should be at least 8.")

                user_input = input("Please, Enter your number again: ")

            else:

                break

        except:

            print("Please, Enter numbers only.")

            user_input = input("How many characters do you want in your password? ")

    random.shuffle(str1)
    random.shuffle(str2)
    random.shuffle(str3)
    random.shuffle(str4)

    part1 = round(characters_number * 60/100)
    part2 = round(characters_number * 40/100)
    result = []
    for i in  range(part1):
        result.append(str1[i])
        result.append(str2[i])
    for i in range(part2):
        result.append(str3[i])
        result.append(str4[i])
    
    random.shuffle(result)
    print("".join(result))
Password_Generator()
