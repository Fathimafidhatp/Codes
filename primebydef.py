# Function to check if a number is prime
def is_prime(number):
    if number <= 1:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True

a = input("Enter a number: ")
# Reverse the number
b = a[::-1]

if is_prime(int(a)) and is_prime(int(b)):
    print(f"{a} is a twisted prime number!")
else:
    print(f"{a} is NOT a twisted prime number.")
