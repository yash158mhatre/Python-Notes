# Example: Find the first number divisible by 5 in a list
n = [2, 7, 10 , 12, 15, 18]

for i in n:
    if i % 5 == 0:
        print(f"The first number divisible by {5} is  {i}")
        break  # stops the loop once the if condition is matched
