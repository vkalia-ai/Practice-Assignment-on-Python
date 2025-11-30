import string

def check_password_strength(pwd):
    if len(pwd) < 8:
        return False

    has_upper = any(ch.isupper() for ch in pwd)
    has_lower = any(ch.islower() for ch in pwd)
    has_digit = any(ch.isdigit() for ch in pwd)
    has_special = any(ch in string.punctuation for ch in pwd)

    return all([has_upper, has_lower, has_digit, has_special])


if __name__ == "__main__":
    pwd = input('Enter a password to validate: ')

    if check_password_strength(pwd):
        print("✔ Strong password!")
    else:
        print('Weak password. Password must contain:')
        print('At least 8 characters')
        print('Uppercase and lowercase letters')
        print('At least one digit')
        print('At least one special character (!,@,#,$, etc.)')