import random
import string

chars = string.digits + string.ascii_letters + string.punctuation + " "
chars = list(chars)
keys = chars.copy()

random.shuffle(keys)
running = True

while running:
    choice = input("\nDo you want to encrypt or decrypt (e/d)\nYOU CAN EXIT BY q : ").lower().strip()

    if choice == 'e' or choice == 'encrypt':
        plain_text = input("\nWrite the message to encrypt : ")
        cypher_text = ""

        for i in plain_text:
            idx = chars.index(i)
            cypher_text += keys[idx]

        print(f"\nYour cypher text is {cypher_text}")

    elif choice == 'd' or choice == 'decrypt':
        cypher_text = input("\nEnter the message you want to decipher : ")
        plain_text = ""

        for i in cypher_text:
            idx = keys.index(i)
            plain_text += chars[idx]

        print(f"\nYour dencrypted message is : {plain_text}")

    elif choice == 'q' or choice == 'quit':
        print("Current Encryption Data is lost")
        running = False

    else:
        print(f"{choice} is NOT A VALID CHOICE")


