
password = input("Enter a sample password (do not use a real password): ")

if not password:
    print("Please enter a password.")
    exit()

# Initialising variables
has_digit = False
has_upper = False
has_lower = False
has_special = False
has_space = False
score = 0

# Checking password length
if len(password) >= 8:
    print("Good length")
    score += 1
else:
    print("Password is too short")

# Checking password characters
for char in password:
    if char.isdigit():
        has_digit = True

    if char.isupper():
        has_upper = True

    if char.islower():
        has_lower = True

    if not char.isalnum() and not char.isspace():
        has_special = True

    if char.isspace():
        has_space = True

# Calculating score
if has_digit:
    score += 1

if has_upper:
    score += 1

if has_lower:
    score += 1

if has_special:
    score += 1

# Password strength
if score == 5:
    strength = "Very Strong"
elif score == 4:
    strength = "Strong"
elif score == 3:
    strength = "Moderate"
else:
    strength = "Weak"

# Displaying suggestions
print("\nSuggestions:")

if len(password) < 8:
    print("- Use at least 8 characters.")

if not has_upper:
    print("- Add an uppercase letter.")

if not has_lower:
    print("- Add a lowercase letter.")

if not has_digit:
    print("- Add a number.")

if not has_special:
    print("- Add a special character.")

if has_space:
    print("- This checker detected a space. Spaces aren't automatically unsafe.")

# Final report
print("\n========== PASSWORD REPORT ==========")
print("Password length:", len(password))
print("Score:", score, "/5")
print("Strength:", strength)
print("=====================================")


print("=====================================")
