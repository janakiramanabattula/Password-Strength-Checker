 ## Password Strength Checker

# About the Project
Password Strength Checker is a beginner-friendly Python cybersecurity project that checks whether a password is Weak, Medium, or Strong.
It checks different password conditions and provides suggestions to help users create stronger passwords.
##  Features
- Checks password length (minimum 12 characters).
- Checks lowercase letters (a-z).
- Checks uppercase letters (A-Z).
- Checks numbers (0-9).
- Checks special characters.
- Identifies commonly used passwords.
- Detects three or more repeated characters.
- Calculates password strength score.
- Provides suggestions to improve password security.
- Uses the Python `getpass` module to hide password input.

##  Technologies Used
- Python 3
- Visual Studio Code
- getpass module
- string module

##  Scoring System
 Not a common password                 -1 
 At least 12 characters                -2 
 Lowercase letters                     -1 
 Uppercase letters                     -1 
 Numbers                               -1 
 Special characters                    -1 
 No 3 consecutive repeated characters  -1 
 Total  8 

### Password Strength
 0–3  Weak 
 4–6  Medium 
 7–8 Strong (minimum 12 characters required) 

Common passwords are always rated Weak.

##  How to Run the Project
Step 1: Install Python 3.
Step 2: Download or clone this repository.
Step 3: Open the project folder in VS Code.
Step 4: Open the terminal.
Step 5: Run the following command:

python password_checker.py

## Step 6: Enter your password when prompted.
The password will remain hidden while typing.

##  Test Cases
 1. password123      -Weak 
 2. 123456           -Weak 
 3. qwerty           -Weak 
 4. hello123         - Medium 
 5. Hello123456      - Medium 
 6. Abcdef123!xyz    - Strong 

##  Security and Privacy
- Password input is hidden using `getpass`.
- Passwords are never printed on the screen.
- Passwords are never saved in files.
- Only the password score, strength and suggestions are displayed.

##  Learning Outcomes
- Understanding password security.
- Learning Python functions.
- Practicing conditional statements.
- Understanding loops and lists.
- Learning password validation.
- Understanding basic cybersecurity concepts.

##  Conclusion
This project demonstrates how Python can be used to check password strength and encourage users to create stronger and safer passwords.

## Project Name: Password Strength Checker  
## Category: Python Cybersecurity Project  
## Language: Python 3
