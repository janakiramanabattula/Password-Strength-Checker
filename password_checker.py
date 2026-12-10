
import getpass
import string

# Common passwords
common = ["password", "123456", "qwerty", "admin", "password123"]

def check_password(p):
    score = 0

    # Check common password
    if p.lower() in common:
        print("Password is commonly used!")
        score = 0
    else:
        score += 1

    # Check length
    if len(p) >= 12:
        score += 2
    else:
        print("Advice: Use at least 12 characters.")

    # Check lowercase
    if any(c.islower() for c in p):
        score += 1
    else:
        print("Advice: Add lowercase letters.")

    # Check uppercase
    if any(c.isupper() for c in p):
        score += 1
    else:
        print("Advice: Add uppercase letters.")

    # Check numbers
    if any(c.isdigit() for c in p):
        score += 1
    else:
        print("Advice: Add numbers.")

    # Check special characters
    if any(c in string.punctuation for c in p):
        score += 1
    else:
        print("Advice: Add special characters.")

    # Check repeated characters
    repeat = False

    for i in range(len(p) - 2):
        if p[i] == p[i+1] == p[i+2]:
            repeat = True
            break

    if repeat:
        print("Advice: Avoid 3 same characters continuously.")
    else:
        score += 1

    # Display result
    print("\nPassword Score:", score, "/ 8")

    if p.lower() in common or score <= 3:
        print("Password Strength: Weak")
    elif len(p) >= 12 and score >= 7:
        print("Password Strength: Strong")
    else:
        print("Password Strength: Medium")


# Main program
print("PASSWORD STRENGTH CHECKER")
print("-------------------------")

password = getpass.getpass("Enter password: ")

check_password(password)

print("\nChecking completed.")
