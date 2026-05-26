import random
import string
def get_passwordlength():
    while True:
        try: # Ensure valid inputs from the user 
            password_length = int(input("Enter the length of the Password: "))
            if password_length<=0:
                print("Please enter a positive number")
                continue
            return password_length
        except ValueError:
            print("Please enter a valid number!")
            
def generate_smallpassword(password_length): # Generate random passwords shorter than 4 characters 
    special_characters = "!@#$%^&*"
    choice_pool = (
    string.digits +
    string.ascii_letters +
    special_characters
)
    password_list=random.choices(choice_pool,k=password_length)
    password = "".join(password_list)
    return password

def generate_passwords(password_length):# Generate passwords of length 4 or greater
    uppercase_letters = string.ascii_uppercase
    lowercase_letters = string.ascii_lowercase
    digits = string.digits
    special_characters = "!@#$%^&*"
    characters_list = [uppercase_letters,lowercase_letters,digits,special_characters]

    choice_pool = (
        string.digits +
        string.ascii_letters +
        special_characters
    )

    password = []
    for character_type in characters_list:
      password.append(random.choice(character_type))

    password.extend(random.choices(choice_pool, k=password_length - 4))
    random.shuffle(password)
    
    return "".join(password)

def main():     
    while True:
        password_length = get_passwordlength()
        if password_length < 4:                                  #choose the small passwords generator
            password = generate_smallpassword(password_length)
        else:                                                   #choose the long passwords generator 
            password = generate_passwords(password_length)
        print(f"Your new password is : {password}")
        choice = input("Do you want to continue: y/n: ").strip().lower()
        if choice == "n":
            print("Goodbye")
            break
if __name__ == "__main__":
    main()
