# Simple Book Management System

books = []

while True:
    user_input = input("Enter command: ")

    # Check for empty input
    if user_input == "":
        continue

    # Exit program
    if user_input == "EXIT":
        break

    # Splitting into action and text
    parts = user_input.split(" ")

    # Checking if valid command format
    if len(parts) < 2:
        print(
            "Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author."
        )
        continue

    action = parts[0]

    # ADD command
    if action == "ADD":
        # Getting the rest of the text after 'ADD '
        text = user_input[4:]

        if "," not in text:
            print(
                "Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author."
            )
            continue

        book_info = text.split(",")
        title = book_info[0]
        author = book_info[1]

        # Check if book already exists
        exists = False
        for b in books:
            if b["title"] == title and b["author"] == author:
                exists = True

        if exists == True:
            print("Book already exists.")
        else:
            new_book = {"title": title, "author": author}
            books.append(new_book)
            print("Book added successfully.")

    # REMOVE command
    elif action == "REMOVE":
        title = user_input[7:]

        found = False
        for b in books:
            if b["title"] == title:
                books.remove(b)
                print("Book removed successfully.")
                found = True
                break

        if found == False:
            print("Book not found.")

    # SEARCH command
    elif action == "SEARCH":
        title = user_input[7:]

        found = False
        for b in books:
            if b["title"] == title:
                print("Book found: " + b["title"] + " by " + b["author"])
                found = True
                break

        if found == False:
            print("Book not found")

    # Wrong action word
    else:
        print(
            "Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author."
        )