# Program to find the largest and smallest numbers in a list

# Input: Number of elements
n = int(input("Enter the number of elements: "))

# Check for empty list case
if n <= 0:
    print("List cannot be empty. Please enter a valid number of elements.")
else:
    numbers = []  # Initialize an empty list

    # Taking input for the list
    print("Enter the numbers:")
    for i in range(n):
        num = int(input(f"Number {i+1}: "))  # Taking each number as integer input
        numbers.append(num)  # Adding it to the list

    # Initialize largest and smallest with the first element
    largest = numbers[0]
    smallest = numbers[0]

    # Iterate through the list to find largest and smallest
    for num in numbers:
        if num > largest:
            largest = num
        if num < smallest:
            smallest = num

    # Output results
    print("Largest number:", largest)
    print("Smallest number:", smallest)