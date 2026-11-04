# pin_tries.py
#the program requests the pin and allows a maximum of 3 attempts before blocking the card 

MAX_TRIES = 3
CORRECT_PIN = "2580"
tries = 0

while tries < MAX_TRIES:
    pin = input("PIN: ")
    tries += 1
    
    if pin == CORRECT_PIN:
        print("Access granted.")
        break
    else:
        print(f"Wrong PIN. Tries left: {MAX_TRIES - tries}")
else:
    print("Card blocked.")
