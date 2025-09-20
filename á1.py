# Ask the user to enter a decimal number
decimal_num = int(input("Enter a decimal number: "))

# Initialize an empty string to store the binary digits
binary_string = ""
temp_num = decimal_num

# Handle the special case where the input is 0
if decimal_num == 0:
    binary_string = "0"
else:
    # Use a while loop to perform repeated division
    while temp_num > 0:
        remainder = temp_num % 2
        binary_string = str(remainder) + binary_string
        temp_num = temp_num // 2

print(f"The binary representation of {decimal_num} is {binary_string}")
