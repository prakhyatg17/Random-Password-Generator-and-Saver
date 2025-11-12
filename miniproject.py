import random
import string

def generate_password(length=12):
    """Generate a random password of given length"""
    characters = string.ascii_letters + string.digits + string.punctuation
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]
    password += random.choices(characters, k=length - 4)
    random.shuffle(password)
    return ''.join(password)

def save_password(account, username, password):
    """Save account, username, and password to a file"""
    with open("passwords.txt", "a") as file:
        file.write(f"Account: {account}\n")
        file.write(f"Username: {username}\n")
        file.write(f"Password: {password}\n")
        file.write("-" * 40 + "\n")
    print("\n✅ Password saved successfully in 'passwords.txt'!")

def main():
    print("=== Random Password Generator & Saver ===\n")
    account = input("Enter the account name (e.g. Gmail, Instagram): ")
    username = input("Enter your username or email: ")
    length = int(input("Enter desired password length (min 8 recommended): "))

    password = generate_password(length)
    print(f"\nGenerated Password: {password}")

    save = input("\nDo you want to save this password? (y/n): ").lower()
    if save == 'y':
        save_password(account, username, password)
    else:
        print("Password not saved.")

if __name__ == "__main__":
    main()
