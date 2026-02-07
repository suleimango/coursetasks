#if ile rock paper scisors oyunu qur
import random

secimler = ["das", "kagiz" , "qayci"]

print("DAS-KAGIZ-QAYCI OYUNUNA XOS GELDINIZ")
user_choice = input("Secimini daxil et(das, kagiz, qayci):").lower()

if user_choice not in secimler:
    print("XETA Yalnis hereket daxil etdiniz")
else:
    computer_choice = random.choice(secimler)
    print(f"Sizin seciminiz: {user_choice}")
    print(f"Komputerin secimi: {computer_choice}")

    if user_choice == computer_choice:
        print("NETICE BERABERE")
    elif (user_choice == "das" and computer_choice == "qayci") or \
         (user_choice == "kagiz" and computer_choice == "das") or \
         (user_choice == "qayci" and computer_choice == "kagiz"):
        print("TEBRIKLER QALIB GELDINIZ")
    else:
        print("KOMPUTER QALIB GELDI")