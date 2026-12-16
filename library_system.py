# Question 1: Managing a list of book titles
books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]
print("Original list:", books)

# a/b. Add two new books with append()
books.append("To Kill a Mockingbird")
books.append("The Great Gatsby")
print("After adding two books:", books)

# c. Remove one damaged book with remove()
books.remove("Moby Dick")
print("After removing the damaged book:", books)

# d. Sort the list alphabetically with sort() and display it
books.sort()
print("Final sorted list:")
for number, title in enumerate(books, start=1):
    print(number, "-", title)


# Question 2: A borrower's immutable personal details
borrower = ("John Doe", "B1023", "2025-10-15")  # name, library ID, membership date
print("Borrower details:", borrower)

# Try to modify one element
try:
    borrower[0] = "Jane Doe"
except TypeError as error:
    print("Error:", error)
print("Tuple after the attempt:", borrower)

# Correct way: build a new tuple
updated = ("Jane Doe",) + borrower[1:]
print("New tuple:", updated)

# Length and loop
print("Number of elements:", len(borrower))
for position, item in enumerate(borrower, start=1):
    print("Element", position, ":", item)


# Question 3: Tuple packing and unpacking
book_info = ("The Alchemist", "Paulo Coelho", 1988)  # packing

title, author, year = book_info  # unpacking

print("Title:", title)
print("Author:", author)
print("Publication year:", year)


# Question 4: Indexing and slicing borrowing statistics
borrowed_books = [23, 19, 31, 27, 30, 25]  # books borrowed each week

# a. Extract weeks 2 to 5 with slicing (index 1 up to, not including, 5)
weeks_2_to_5 = borrowed_books[1:5]

# b. Replace week 1 (index 0) with 20
borrowed_books[0] = 20

# c. Display the updated list and the sliced portion
print("Updated list:", borrowed_books)
print("Sliced portion (weeks 2 to 5):", weeks_2_to_5)
