#Our Library
import random
import sys

print("Welcome to the password generator!\n")
#Latin alphabet and special characters
Characters = ""

Upper="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
Lower="abcdefghijklmnopqrstuvwxyz"
Numbers = "0123456789"
SpecialCharacters = "!@#$%^&*()-_"

choiceUppercase=input("\nWould you like to use Upper case letters? (Y/N): ").lower()
if choiceUppercase == 'y':
        print("You will use Upper case letters!")
        Characters = Upper
else:
        print("You will not use Upper case letters!")

choiceLowercase=input("\nWould you like to use Lower case letters? (Y/N): ").lower()
if choiceLowercase == 'y':
        print("You will use Lower case letters!")
        Characters = Characters+Lower
else:
        print("You will not use Lower case letters!")
choiceNumbers=input("\nWould you like to use Numbers? (Y/N): ").lower()
if choiceNumbers == 'y':
    print("You will use Numbers!")
    Characters = Characters+Numbers
else:
        print("You will not use Numbers!")
choiceSpecialCharacters=input("\nWould you like to use Special Characters? (Y/N): ").lower()
if choiceSpecialCharacters == 'y':
    print("You will use Special Characters!")
    Characters = Characters+SpecialCharacters
else:
    print("You will not use Special Characters!")

if Characters == "":
    print("Error: You must select at least one character type!")
    input("Press Enter to exit...") #Wait for the user to read
    sys.exit()

#Loop
while True:
    try:
        lunghezza = int(input("\nHow many characters should your password have? "))

        password = ""
        for _ in range(lunghezza):
            password += random.choice(Characters)

        print(f"Your new password is: {password}")
    except ValueError:
        print("The program expects an integrer, please try again.")
        continue  # Torna all'inizio del ciclo

    #If you choose yes it generates a new one
    choiceTryAgain = input("\nYou don't like it? Do You want to generate a new one? (Y/N): ").lower()
    if choiceTryAgain != 'y':
        print("Thank you for using this program!")
        input("Press Enter to exit...")  # The windows remains open until you press Enter
        break