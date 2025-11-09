import random

# Initialize storage
random_numbers = []

# Generate 10 random numbers
print("Generating 10 random numbers...\n")
for i in range(1, 11):
    number = random.randint(1, 100)
    random_numbers.append(number)
    print(f"Random Number {i}: {number}")

# Find minimum number
min_num = min(random_numbers)
## minimum number = MIN()

# Display result
print(f"\nThe minimum number among 10 random numbers is: {min_num}")

"""
START	
IMPORT RANDOM 
store_numbers = []

// 10 random numbers	
FOR a IN RANGE 1 TO 11
    randomNum = RANDOM(1 – 100)
    READ randomNum
    Append randomNum to store_numbers
    DISPLAY ”Random Number :” + randomNum

// minimum number
minimum_number = min(randomNum)

DISPLAY “The minimum number among 10 random numbers is..” +  minimum_number

// display all the numbers
	



"""