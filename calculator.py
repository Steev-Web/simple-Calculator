# Simple Calculator
# This program performs addition, subtraction, multiplication, and division on two numbers.

# Prompt the user to enter the first number (supports decimals)
num1 = float(input("Enter the first number: "))

# Prompt the user to enter the second number (supports decimals)
num2 = float(input("Enter the second number: "))

# Calculate the sum of the two numbers
sum_result = num1 + num2

# Calculate the difference (first minus second)
difference_result = num1 - num2

# Calculate the product of the two numbers
product_result = num1 * num2

# Calculate the quotient (first divided by second)
# Assumes the second number is not zero
quotient_result = num1 / num2

# Display the results
# Using f-strings for formatted output
print(f"Results of your two numbers:")
print(f"Sum: {sum_result}")
print(f"Difference: {difference_result}")
print(f"Product: {product_result}")
print(f"Quotient: {quotient_result}")
