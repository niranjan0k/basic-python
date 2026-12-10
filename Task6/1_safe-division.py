# Safe Division Utility
def safe_division(num, denom):
    if not isinstance(num, (int, float)) or not isinstance(denom, (int, float)):
        raise ValueError("Invalid input, Numerator and Nenomerator must be a number.")
    
    try:
        result = round(num / denom, 2)
    except ZeroDivisionError as ex:
        print("Please enter denomerator is greater than 0 ", ex)
    except Exception as ex:
        print(ex)
    else:
        print("Division Result: ", result)
    finally:
        print("Operation Completed.")

# Taking user input
num = input("Please enter numerator value: ")
denom = input("Please enter denomerator value: ")
if not num.isdigit() or not denom.isdigit():
    raise ValueError("Invalid input, Numerator and Nenomerator must be a number.")

# calling the function
safe_division(int(num), int(denom))
