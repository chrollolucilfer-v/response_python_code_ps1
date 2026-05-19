import validators

email = input("what's your email address?")

if validators.email(email):
    print("Valid")
else:
    print("Invalid")

