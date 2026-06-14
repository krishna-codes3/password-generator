import random
import string

def generate_password(length=12):
    # All possible characters
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("=" * 40)
    print("   🔐 PASSWORD GENERATOR")
    print("=" * 40)
    
    # Ask user for length
    try:
        length = int(input("Enter password length (minimum 8): "))
        if length < 8:
            print("Minimum length is 8!")
            length = 8
    except ValueError:
        print("Invalid input! Using default length 12.")
        length = 12
    
    # Generate 5 passwords
    print("\n✅ Your Generated Passwords:\n")
    for i in range(5):
        print(f"{i+1}. {generate_password(length)}")
    
    print("\n" + "=" * 40)
    print("Stay Safe! 🛡️")

if __name__ == "__main__":
    main()