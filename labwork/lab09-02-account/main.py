# Starting file for Exercise 10-1
#Jack Miller
#08/15/2026
#Dev 108

def main():
    print("Welcome to the Account Creator\n")
    full_name = get_full_name()
    print()
    
    password = get_password()
    print()

    email_address = get_email_address()
    print()
 
    phone_number = get_phone_number()
    print()


    first_name = get_first_name(full_name)   
    print(f"Hi {first_name}, thanks for creating an account.")      

    print(f"""
Account Creation Details:

Full Name:     {full_name}

Password:      {password}

Email:         {email_address}

Phone Number:  {phone_number}


Thanks for creating an account with us, {first_name}!
"""
)       
    print("\n Goodbye!")
    
def get_full_name():
    while True:
        name = input("Enter full name:       ").strip()
        if " " in name:
            return name
        else:
            print("You must enter your full name.")
    
def get_first_name(full_name):
    index1 = full_name.find(" ")
    first_name = full_name[:index1]
    return first_name
    
def get_password():
    while True:
        digit = False
        cap_letter = False
        password = input("Enter password:        ").strip()
        for char in password:
            if char.isdigit():
                digit = True
            elif char.isupper():
                cap_letter = True
        if digit == False or cap_letter == False or len(password) < 8:
            print(f"Password must be 8 characters or more \n"
                  f"with at least one digit and one uppercase letter.")
        else:
            return password
        
def get_email_address():
    while True:
        email = input("Enter email address:  ").strip()
#check for an @ somewhere and make sure it ends in .com
        if "@" in email and email.endswith(".com"):
            return email
#not
        else:
            print("Email address must contain an @ sign and end with \".com\".")

def get_phone_number():
    while True:
        phone = input("Enter phone number:    ").strip()
#get rid of all the formatting
        for character in [" ", "-", "(", ")", "."]:
            phone = phone.replace(character, "")
#make sure it is 10 digits
        if len(phone) == 10 and phone.isdigit():
            return phone
        else:
            print("Phone number must contain 10 digits.")

if __name__ == "__main__":
    main()


