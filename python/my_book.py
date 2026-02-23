
#lybrary management borrowing records 

# total no of books 

n = int(input("Enter totatl number of books :"))

# get borrow count for each book 

borrow = []

for i in range (n):
 count = int(input("Enter borrow count for book "+ str(i+1) + ":"))
 borrow.append(count)

# compute the average 

average = sum(borrow) / n

print("averege book borrowed : ",average)

# highest abd lowest borrowed book 

highest = max(borrow)
lowest = min(borrow)

print("highest borrowed books :")
for i in range (n):
 if borrow[i]==highest:
  print("book",i+1, "with",highest,"borrows")

print("lowest borrowed books :")
for i in range (n):
 if borrow[i]==lowest:
  print("book",i+1,"with",lowest,"borrows")

# Count how many have 0 borrow
zero_count = 0
for x in borrow:
    if x == 0:
        zero_count += 1
print("books with zero borrow :",zero_count)

# Find mode (most repeated number)
mode = borrow[0]
max_repeat = 0
for x in borrow:
    repeat = borrow.count(x)
    if repeat > max_repeat:
        max_repeat = repeat
        mode = x
print("Most frequently borrowed book :",mode)

