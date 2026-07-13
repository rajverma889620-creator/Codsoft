import random
import string

def generate_password(length):

    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("=== PASSWORD GENERATOR ===")
   
    while True:
        try:
            length = int(input("Enter the desired password length: "))
            if length < 4:
                print("Please choose a length of at least 4 for a secure password.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number.")

    password = generate_password(length)

    print("\nYour generated password is:")
    print(password)

if __name__ == "__main__":
    main()