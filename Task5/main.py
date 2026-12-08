# Uses of custom function
import math_utils
from math_utils import square

# calling Add funtion
print("Add function call: ", math_utils.add(10, 23))

# calling substract 
print("Subtraction function call: ", math_utils.substract(17, 12))

# calling square 
print("Subtraction function call: ", square(8))


# Testing String Util function here 
from string_utils import * # it include all functions and attributes

# capitalize function call
print("Capitialize String: ", capitalize_words("niranjan"))

# Reverse string function call
print("Reverse String: ", reverse_string("niranjan"))

# word count function call
print("Word count: ", word_count("I am a Gen AI enthusiastic., count the word"))


# Peforming Test of Task 4
import shop_package.discount as disc
from shop_package.billing import calculate_total, apply_tax

# Calling every function in of the package
print("Flat Discounted Amount: ", disc.flat_discount(2000))
print("Discounted Amount: ", disc.apply_discount(1000, 10))
print("Calculate Total Price: ", calculate_total([100, 200, 300]))
print("Calculate Final Price: ", apply_tax(disc.apply_discount(1000, 10)))
