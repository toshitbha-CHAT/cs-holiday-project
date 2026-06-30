# Data storage
books = []
students = []
issued_books = []

# Stack for undo actions
action_stack = []

# Helper functions
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author: ")
    book_id = len(books) + 1
    books.append({'id': book_id, 'title': title, 'author': author, 'available': True})
    print(f"Book '{title}' added with ID {book_id}")
    action_stack.append(('add_book', book_id))

def add_student():
    name = input("Enter student name: ")
    contact = input("Enter contact info: ")
    student_id = len(students) + 1
    students.append({'id': student_id, 'name': name, 'contact': contact})
    print(f"Student '{name}' added with ID {student_id}")
    action_stack.append(('add_student', student_id))

def view_books():
    print("\n--- Books ---")
    for book in books:
        status = 'Available' if book['available'] else 'Issued'
        print(f"ID: {book['id']}, Title: {book['title']}, Author: {book['author']}, Status: {status}")
    print()

def view_students():
    print("\n--- Students ---")
    for student in students:
        print(f"ID: {student['id']}, Name: {student['name']}, Contact: {student['contact']}")
    print()

def issue_book():
    book_id = int(input("Enter Book ID to issue: "))
    student_id = int(input("Enter Student ID: "))
    # Find book
    book = next((b for b in books if b['id'] == book_id), None)
    if book and book['available']:
        book['available'] = False
        issued_books.append({'book_id': book_id, 'student_id': student_id})
        print("Book issued.")
        action_stack.append(('issue_book', book_id))
    else:
        print("Book not available.")

def return_book():
    book_id = int(input("Enter Book ID to return: "))
    # Find book
    book = next((b for b in books if b['id'] == book_id), None)
    if book and not book['available']:
        book['available'] = True
        # Remove from issued_books
        issued_books[:] = [ib for ib in issued_books if ib['book_id'] != book_id]
        print("Book returned.")
        action_stack.append(('return_book', book_id))
    else:
        print("Book is not issued.")

def undo_last_action():
    if not action_stack:
        print("No actions to undo.")
        return
    action = action_stack.pop()
    action_type = action[0]

    if action_type == 'add_book':
        book_id = action[1]
        # Remove the book
        global books
        books = [b for b in books if b['id'] != book_id]
        print("Undo: Added book removed.")
    elif action_type == 'add_student':
        student_id = action[1]
        global students
        students = [s for s in students if s['id'] != student_id]
        print("Undo: Added student removed.")
    elif action_type == 'issue_book':
        book_id = action[1]
        book = next((b for b in books if b['id'] == book_id), None)
        if book:
            book['available'] = True
        # Remove from issued_books
        issued_books[:] = [ib for ib in issued_books if ib['book_id'] != book_id]
        print("Undo: Book issuance reverted.")
    elif action_type == 'return_book':
        book_id = action[1]
        book = next((b for b in books if b['id'] == book_id), None)
        if book:
            book['available'] = False
        # Re-add to issued_books if needed
        # For simplicity, ignoring student info here
        print("Undo: Book return reverted.")

# Main menu
def main():
    while True:
        print("\n--- Library Management ---")
        print("1. Add Book")
        print("2. Add Student")
        print("3. View Books")
        print("4. View Students")
        print("5. Issue Book")
        print("6. Return Book")
        print("7. Undo Last Action")
        print("8. Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            add_book()
        elif choice == '2':
            add_student()
        elif choice == '3':
            view_books()
        elif choice == '4':
            view_students()
        elif choice == '5':
            issue_book()
        elif choice == '6':
            return_book()
        elif choice == '7':
            undo_last_action()
        elif choice == '8':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
