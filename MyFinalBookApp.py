# Interaction Book Collection App
def display_menu():
    """Display The Main Menu Option """
    print("\n" + "="*45)
    print("MY BOOK COLLECTION APP")
    print("==="*45)
    print("1. View all book titles")
    print("2. View full details all books")
    print("3. Add a new book")
    print("4. Exit the program")
    print("="*45)

def show_titles(books):
    """Display only the titles of all books"""
    print("\n Book titles: ")
    for book in books:
        print(f"{book['title']}")

def show_full_details(books):
    """Diplay complete information of all books"""
    print("\n Full Books Details: ")
    for i, book in enumerate(books, 1):
        print(f"{1}.{book['genre']}")
        print(f"Genre : {book['genre']}")
        print(f"Year :{book['year']}")
        print(f"Rating: {book['rating']}/10")
        print("_"*40)

def add_new_book(books): 
    """Add a new book to the collection"""
    print("\n Add New Book")

    title = input("Enter book title: ").strip()
    genre = input("Enter genre: ").strip()
    # Get valid year
    while True:
        try:
            year = int(input("Enter publication year: "))
            break
        except ValueError:
            print("X Please a valid year (numbers only).")

    # Get valid rating
    while True:
        try:
            rating = float(input("Enter rating(0-10):"))
            if 0 <= 10: 
                break
            else:
                print("x Rating myst be between 0 and 10")

        except ValueError:
            print("x Please Enter a validnumber for rating")

        new_book ={
            "title": title,
            "genre": genre,
            "year": year,
            "rating": rating
        }

        books.append(new_book)
        print(f"\n Book'{title}'added successfully ! ")

        # ========== MAIN PROGRAM ==========

books = [
    {"title": "The Hobbit", "genre": "Fantasy", "year": 1937, "rating": 8.8},
    {"title": "Atomic Hobbit", "genre": "Self-Help", "year": 2018, "rating": 8.5},
    {"title": "Dune", "genre": "Sci-Fi", "year":1985, "rating":9.0}
]

print("===Welcome to My Book Collection App===\n")

while True: 
    display_menu()

    choice = input("\nEnter your choice (1-4): ").strip()

    if choice == "1":
        show_titles(books)
    elif choice == "2":
        show_full_details(books)
    elif choice == "3":
        add_new_book(books)
    elif choice == "4": 
        print("\n Thank you for using Collection App. Goodbye! ")
        break
    else:
        print("\n x Invalid choice ! Please Enter A number between 1 and 4. ")