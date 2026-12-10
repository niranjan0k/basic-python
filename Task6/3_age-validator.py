# Custom Exception : Age Validator 
def check_age(age):
    if 1 <= age <= 120:
        return True
    else:
        raise ValueError("Age must be between 1 and 120")

if __name__ == "__main__":
    try:
        user_input = input("Enter your age: ")
        if not user_input.isdigit(): 
            raise ValueError("Invalid input for Age, please try again.")
        else:
            check_age(int(user_input))
            print("You have entered a valid age. Thanks")
    except ValueError as e:
        print(e)
