# 📚 Library Management System

A simple command-line based Library Management System written in Python. It allows librarians to manage books, members, and borrowing records using plain text files as persistent storage.

---

## 🚀 Features

- **Add Books** – Register new books with ID, title, author, and publication year
- **Add Members** – Register new library members with ID, name, and phone number
- **Borrow a Book** – Record a book loan for a member
- **Return a Book** – Mark a borrowed book as returned
- **Display Borrowed Books** – View all books borrowed by a specific member with their status
- **Display All Books** – List all books in the library
- **Display All Members** – List all registered members

---

## 🗂️ Project Structure
```
├── main.py          # Main application file
├── books.txt        # Persistent storage for book records
├── members.txt      # Persistent storage for member records
├── borrows.txt      # Persistent storage for borrow records
└── README.md
```

---

## 📄 File Formats

Data is stored in plain text files using comma-separated values:

| File | Format |
|------|--------|
| `books.txt` | `book_id,title,author,year` |
| `members.txt` | `member_id,name,phone` |
| `borrows.txt` | `member_id,book_id,status` |

> `status` is either `Not Returned` or `Returned`

---

## 🖥️ Usage

When you run the program, you'll see a menu:
```
1. Add New Book
2. Add New Member
3. Borrow a Book
4. Return a Book
5. Display Borrowed Books by a Member
6. Display All Books
7. Display All Members
8. Exit
```

Enter the number for the action you want. All data is **saved automatically** when you choose **Exit (8)**.

---

## ✅ Input Validation

- **Duplicate IDs** – Prevents adding books or members with an existing ID
- **Year format** – Publication year must be numeric
- **Phone number** – Must be at least 8 digits and numeric only
- **Borrow logic** – A member cannot borrow a book they haven't returned yet
- **Menu input** – Non-integer inputs are handled gracefully with an error message

---

## ⚠️ Known Limitations

- No multi-copy support — each book ID represents one physical copy
- Data is stored in plain text files, not a database
- No user authentication or roles
- Borrow records have no timestamps or due dates

## 👥 Contributors

- **Anas Ali Khan**
- **Ahmed**
- **Ammar**

