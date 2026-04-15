# Create one book using a dictionarary 1.Title 2.Genre 3.Year 4.Rating
# Then create list with 3 books

# one book store as dictionary

book1 = {
    "title" : "The Hobbit", 
    "Genre" : "Fantasy",
    "Year" : 1937,
    "Rating" : 8.8
}

# A list of dictionaries to store multiple books
books = [
    {"title" :"The Hobbits", "Genre" : "Fantasy", "Year" : "1937", "Rating" : 8.8},
    {"title" :"Atomic Hobbits", "Genre" : "Self-Help", "year" : 2018, "Rating": 8.5},
    {"title" :"Done", "Genre": "Sci-Fi", "Year": 1965, "Rating": 9.8}
]

# Loop through the list and print each title
for book in books:
    print(book["title"])


# Thsi function add one new book into the book list
def add_book(books):
    title = input("Enter book title: ")
    genre = input("Enter genre: ")
    year = input("Enter year: ")
    rating = float(input("Enter rating: "))

    # Create a dictionary for new book
    book = {
        "title": title,
        "genre": genre,
        "year": year,
        "rating": rating
    }

    # Add a dictionary into the list
    books.append(book)
    print("Book added successfully")

 # Example
books = []
add_book(books)
print(books)