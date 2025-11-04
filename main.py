# https://pynative.com/python-basic-exercise-for-beginners/
# Exercise: 19: Print Alternate Prime Numbers till 20
"""
A Prime Number is a number that can only be divided by itself and 1 without
remainders (e.g., 2, 3, 5, 7, 11).

For example:
All prime numbers from 1 to 20: 2, 3, 5, 7, 11, 13, 17, 19

Alternate prime numbers from 1 to 20:
2, 5, 11, 17
"""


def is_prime(num):
    """
    checks to see if num is prime. It starts at 2(cause nothing below is prime), 
    and goes to the sqrt of num.
    It divides num by the iteration to see if there is a remainder of 0. If there is a remainder,
    that means that num is divisible by something other then itself and 1 so not prime. 
    It only goes to the sqrt of num cause if there is a divisor greater than its sqrt, 
    there will also be a corresponding divisor smaller then the sqrt
    """
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


MAX_NUMBER = 20
PRIME_NUMBERS = []  # List to store all prime numbers
ALTERNATE_PRIME_NUMBERS = []

for num in range(2, MAX_NUMBER + 1):
    if is_prime(num):
        PRIME_NUMBERS.append(num)

# Printing all prime numbers
print(f'All prime numbers from 1 to {MAX_NUMBER}: {PRIME_NUMBERS}')

# Printing alternate prime numbers from the list
print(f'Alternate prime numbers from 1 to {MAX_NUMBER}:')

# Iterates through PRIME_NUMBERS list by a step of 2 and
# adds to ALTERNATE_PRIME_NUMBERS list then prints
for i in range(0, len(PRIME_NUMBERS), 2):
    ALTERNATE_PRIME_NUMBERS.append(PRIME_NUMBERS[i])
print(ALTERNATE_PRIME_NUMBERS)
