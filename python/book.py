# Simple Program for Library Borrow Record Analysis

# Input number of books
n = int(input("Enter number of books: "))

# Input borrow count for each book
borrow = []
for i in range(n):
    b = int(input("Enter borrow count for Book " + str(i+1) + ": "))
    borrow.append(b)

# 1. Average borrow
average = sum(borrow) / n

# 2. Highest and lowest borrow
highest = max(borrow)
lowest = min(borrow)

# 3. Count how many have 0 borrow
zero_count = 0
for x in borrow:
    if x == 0:
        zero_count += 1

# 4. Find mode (most repeated number)
mode = borrow[0]
max_repeat = 0
for x in borrow:
    repeat = borrow.count(x)
    if repeat > max_repeat:
        max_repeat = repeat
        mode = x

# Display results
print("\nAverage books borrowed:", average)
print("Highest borrow count:", highest)
print("Lowest borrow count:", lowest)
print("Number of members who borrowed 0 books:", zero_count)
print("Most frequently borrowed count (Mode):", mode)
