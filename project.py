

books = []
members = []
borrows = []


def read_data():
    try:
        global books, members, borrows
        with open("books.txt", "r") as book_file:
            for line in book_file:
                books.append(line.strip().split(','))

        with open("members.txt", "r") as members_file:
            for line in members_file:
                members.append(line.strip().split(','))

        with open("borrows.txt", "r") as borrows_file:
            for line in borrows_file:
                borrows.append(line.strip().split(','))
    except IOError:
        print("Some files are missing. Starting with empty data.")

def display_members():  
    if not members:
        print("No members available in the database.")
        return

    print("\n" + "=" * 40)
    print(f"{'Member ID':<15} {'Name':<20}")
    print("=" * 40)

    for member in members:
        member_id, name = member[0], member[1]
        print(f"{member_id:<15} {name:<20}")

        print("=" * 40)



def write_data():
    try:
        # writing data to book file
        with open("books.txt", "w") as book_file:
            if len(books) != 0:
                for i in books:
                    book_id = i[0]
                    Title = i[1]
                    Author = i[2]
                    Year = i[3]
                    book_file.write(book_id + ',' + Title + ',' + Author + ',' + Year + '\n')
            else:
                print("book list is empty")
        # writing data to members file
        with open("members.txt", "w") as members_file:
            if len(members) != 0:
                for i in members:
                    member_id = i[0]
                    Name = i[1]
                    Phone = i[2]
                    members_file.write(member_id + ',' + Name + ',' + Phone + '\n')
            else:
                print("Members List is empty")
        # writing data to borrows_file
        with open("borrows.txt", "w") as borrows_file:
            if len(borrows) != 0:
                for i in borrows:
                    member_id = i[0]
                    book = i[1]
                    status = i[2]
                    borrows_file.write(member_id + ',' + book + ',' + status + '\n')
            else:
                print("borrows list is empty")
    except IOError as error:
        print("Error occurred during file handling operations", error)



def check_book_exists(book_id):
    for book in books:
        if book[0] == book_id: # when book is found in the list, we just return True
            return True
    return False # when the entire list is checked and no same book_id is found, False is returned


def check_member_exist(member_id):
    for member in members:
        if member[0] == member_id: # when member is found in the list, True is returned
            return True
    return False # when the entire list is checked and no same member_id is found, False is returned


def check_book_returned(book_id, member_id):
    for i in borrows:
        if i[0] == member_id and i[1] == book_id:
            if i[2] == "Returned":
                return True # book is already returned
            elif i[2] == "Not Returned":
                return False # book is not returned
    return True





def check_borrow_record_exist(member_id, book_id):
    for i in borrows:
        if i[0] == member_id and i[1] == book_id:
            return True # Means a record exists
    return False # means record doesn't exist



def main():

        read_data() # writing data from files to global lists

        while True:

            print("1. Add New Book")
            print("2. Add New Member")
            print("3. Borrow a Book")
            print("4. Return a Book")
            print("5. Display Borrowed Books by a Member")
            print("6. Display All Books")  
            print("7. Display All Members")  # New option to display members
            print("8. Exit")  # Adjusted exit option number
            
            try:
                choice = int(input("Enter your choice: "))
            
                if choice == 1:
                    add_book()
            
                elif choice == 2:
                    add_member()
            
                elif choice == 3:
                    borrow_book()
            
                elif choice == 4:
                    return_book()
            
                elif choice == 5:
                    display_borrowed_books()
            
                elif choice == 6:  
                    display_books()
                
                elif choice == 7:  # New case for displaying members
                    display_members()
            
                elif choice == 8:  # Adjusted exit option number
                    print("Saving data...")
                    write_data()
                    print("Thank you for using the Library Management System. Goodbye!")
                    break
            
                else:
                    print("Invalid choice, Write your choice again.")
            except ValueError as error:
                print("invalid data types", error)
    

def display_books():
    if not books:
        print("No books available in the library.")
        return

    print("\n" + "=" * 50)
    print(f"{'Book ID':<10} {'Title':<20} {'Author':<20}")
    print("=" * 50)

    for book in books:
        book_id, title, author = book[0], book[1], book[2]
        print(f"{book_id:<10} {title:<20} {author:<20}")

    print("=" * 50)


def add_book():
    global books

    book_id = input("Enter Book ID: ")

    if not check_book_exists(book_id):
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        year = input("Enter Year: ")

        while not year.isnumeric(): 
            year = input("Invalid Data type of Year, please write with numeric numbers only: ")
        
        books.append([book_id,title,author,year])
        print("Book added successfully!")
    else:
        print("This book already exists!")


def add_member():
    global members
    member_id = input("Enter Member ID: ")
    
    if not check_member_exist(member_id) :
        name = input("Enter your name: ")
        phone_number = input("Enter Phone: ")

        while len(phone_number) < 8 or not(phone_number.isnumeric()): 
            phone_number = input("Invalid Phone Number, must be at least 8 digits: ")
        

        members.append([member_id,name,phone_number])
        print("Member added successfully!")
    else:
        print("This member already exists!")



def borrow_book():
    member_id = input("Enter Member ID: ")
    
    if check_member_exist(member_id) == False: # checking that member exists
        print("There is no member with this ID!")
    else: 
        book_id = input("Enter Book ID: ")
        if check_book_exists(book_id) == False: # checking that book exists
            print("There is no book with this ID!") 
        elif check_book_returned(book_id, member_id) == False:  # returns False, when the book is not returned
            print("This book is already borrowed and not yet returned!")
        else: # borrow book when its been returned or when it does not exist in the record.
            # Check if the index already exists or not in the borrow database.
            if check_borrow_record_exist(member_id, book_id) == True: # when record exists then we just need to update
                update_index = borrows.index([member_id,book_id,'Returned'])
                borrows[update_index][2] = 'Not Returned'
            else: # when record does not exists new record is added
                borrows.append([member_id,book_id,'Not Returned'])
            print("Book borrowed successfully!")





def return_book():
    global borrows
    member_id = input("Enter Member ID: ")
    book_id = input("Enter Book ID: ")
    
    book_not_returned = False
    book_returned = False
    book_index = 0

    for borrowed in borrows: # Iterate over borrow database
        if borrowed[0] == member_id and borrowed[1] == book_id and borrowed[2] == 'Returned':
            # Check if a record of that id exists which is returned
            book_returned = True
        elif borrowed[0] == member_id and borrowed[1] == book_id and borrowed[2] == 'Not Returned':
            # Check if a record of that id exists which is not returned
            book_index = borrows.index(borrowed)  # Gets index to update the record
            book_not_returned = True


    if book_not_returned == True:
        # If book isn't returned, we update the record and return the book
        borrows[book_index][2] = 'Returned'
        print("Book successfuly returned!")
    elif book_returned == True:
        # If book is returned, we inform the user and do nothing
        print("This book has already been returned!")
    else:
        # If neither variables are true, it means no record exists. We inform user
        print("No borrow record found.")



def display_borrowed_books():
    if len(borrows) != 0:
        member_id = input("Enter Member ID: ")
        book_count = 0
        if check_member_exist(member_id): # returns True when member exists
            for i in members: # loop to get the member name
                if member_id == i[0]:
                    member_name = i[1]
            # print(f'Borrowed Books for {member_name}: ')

            print("\n" + "=" * 70)
            print(f"  Borrowed Books for: {member_name} (ID: {member_id})")
            print("=" * 70)
            print(f"  {'#':<4} {'Title':<25} {'Author':<20} {'Status':<15}")
            print("-" * 70)
            book_count = 0
            for record in borrows: # iterating over each record in the borrow_book, so that all the books can be accessed
                if record[0] == member_id: # making sure that the member is the same 
                    book_id = record[1] # accessing the book_id of same same member
                    status = record[2] # getting the status of the book 
                    for i in books: # loop for getting the book_name
                        if book_id == i[0]: # makes sure book id is same
                            title = i[1]
                            book_count += 1
                            author = i[2]
                            print(f"  {book_count:<4} {title:<25} {author:<20} {status:<15}")
                            # print(f'{book_count}. Book_name: {book_name}, Author:  {author}, Status: {status}')
        else:
            print("There is no member with this ID!")        
    else:
        print("  This member has no borrow records.")
    
    print("=" * 70)
    print(f"  Total: {book_count} book(s)")
    print("=" * 70 + "\n")






main()