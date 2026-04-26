DAYS_IN_MONTH = (0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
FINE_PER_DAY  = 10

students = {
    "701" : "Rahul Sharma",
    "702" : "Priya Patil",
    "703" : "Amit Tiwari",
    "704" : "Shatakshi Joshi",
    "705" : "Rohan Nerlekar",
    "706" : "Anjali Singh",
    "707" : "Karan Desai",
    "708" : "Aryan Nair",
    "709" : "Vikas Raut",
    "710" : "Smita Shah",
}

library = {
    "Frankeinstein":             ["B01C1", "B01C2", "B01C3"],
    "Brave New World":           ["B02C1", "B02C2", "B02C3"],
    "The Time Machine":          ["B03C1", "B03C2", "B03C3"],
    "Wings Of Fire":             ["B04C1", "B04C2", "B04C3"],
    "The Diary of a Young Girl": ["B05C1", "B05C2", "B05C3"],
    "Gernimo Stilton":           ["B06C1", "B06C2", "B06C3"],
    "Pride and Prejudice":       ["B07C1", "B07C2", "B07C3"],
    "Great Expectations":        ["B08C1", "B08C2", "B08C3"],
    "The Great Gatsby":          ["B09C1", "B09C2", "B09C3"],
    "Web Development":           ["B10C1", "B10C2", "B10C3"],
    "Python Programming":        ["B11C1", "B11C2", "B11C3"],
    "Computer Networks":         ["B12C1", "B12C2", "B12C3"]
}

issued_books = []

print("=========================================")
print("   WELCOME TO CLASS LIBRARY SYSTEM")
print("=========================================")

while True:
    print("\n--- MAIN MENU ---")
    print("1. Issue Book")
    print("2. Return Book")
    print("3. View Available Books")
    print("4. View Student Database")
    print("5. View All Issued Books")
    print("6. Exit")

    choice = input("\nEnter choice: ")    
    if choice == "1":
        print("\n--- ISSUE BOOK ---")
        print("\nRegistered Students:")
        print("-" * 35)
        for roll in students:
            print("Roll No:", roll, "| Name:", students[roll])
        print("-" * 35)

        roll = input("\nEnter your Roll No: ")

        if roll in students:
            student_name = students[roll]

            book_count = 0
            for r in issued_books:
                if r[1] == roll:
                    book_count = book_count + 1

            if book_count == 2:
                print("\nSorry", student_name + "! You already have 2 books issued.")
                print("Please return one before issuing another.")

            else:
                print("\nAvailable Books:")
                print("-" * 40)
                for book in library:
                    print(book, "-", len(library[book]), "copies left")
                print("-" * 40)

                book = input("\nEnter book name: ")

                if book in library:
                    if len(library[book]) > 0:

                        issue_day = int(input("Issue Day (DD): "))
                        issue_mon = int(input("Issue Month (MM): "))
                        issue_yr  = int(input("Issue Year (YYYY): "))

                        valid_date = True

                        if issue_mon < 1 or issue_mon > 12:
                            print("\nInvalid month! Enter between 1 and 12.")
                            valid_date = False

                        if valid_date == True:
                            if issue_day < 1 or issue_day > DAYS_IN_MONTH[issue_mon]:
                                print("\nInvalid day! Month", issue_mon, "only has", DAYS_IN_MONTH[issue_mon], "days.")
                                valid_date = False

                        if valid_date == True:
                            due_day = issue_day + 30
                            due_mon = issue_mon
                            due_yr  = issue_yr

                            while due_day > DAYS_IN_MONTH[due_mon]:
                                due_day = due_day - DAYS_IN_MONTH[due_mon]
                                due_mon = due_mon + 1
                                if due_mon > 12:
                                    due_mon = 1
                                    due_yr  = due_yr + 1

                            copy = library[book][0]
                            library[book].remove(copy)
                            issued_books.append((student_name, roll, book, copy, issue_day, issue_mon, issue_yr, due_day, due_mon, due_yr))

                            print("\n--- ISSUED SUCCESSFULLY ---")
                            print("Student  :", student_name)
                            print("Roll No  :", roll)
                            print("Book     :", book)
                            print("Copy No  :", copy)
                            print("Issued On:", str(issue_day) + "/" + str(issue_mon) + "/" + str(issue_yr))
                            print("Return By:", str(due_day) + "/" + str(due_mon) + "/" + str(due_yr))
                            print("Note     : Rs." + str(FINE_PER_DAY) + "/day fine after due date!")

                    else:
                        print("\nNo copies available for this book right now!")
                else:
                    print("\nBook not found in library!")
        else:
            print("\nRoll No not found! You are not a registered student.")
    if choice == "2":
        print("\n--- RETURN BOOK ---")

        roll = input("Enter your Roll No: ")

        if roll in students:
            record = None

            print("\nYour issued books:")
            for r in issued_books:
                if r[1] == roll:
                    print("  Book:", r[2], "| Copy:", r[3], "| Due:", str(r[7]) + "/" + str(r[8]) + "/" + str(r[9]))

            book = input("\nEnter book name to return: ")

            for r in issued_books:
                if r[1] == roll and r[2] == book:
                    record = r

            if record != None:
                print("\nStudent  :", record[0])
                print("Book     :", record[2])
                print("Copy No  :", record[3])
                print("Issued On:", str(record[4]) + "/" + str(record[5]) + "/" + str(record[6]))
                print("Due Date :", str(record[7]) + "/" + str(record[8]) + "/" + str(record[9]))

                ret_day = int(input("\nReturn Day (DD): "))
                ret_mon = int(input("Return Month (MM): "))
                ret_yr  = int(input("Return Year (YYYY): "))

                due_total = record[9] * 365 + record[7]
                for i in range(1, record[8]):
                    due_total = due_total + DAYS_IN_MONTH[i]

                return_total = ret_yr * 365 + ret_day
                for i in range(1, ret_mon):
                    return_total = return_total + DAYS_IN_MONTH[i]

                library[record[2]].append(record[3])
                issued_books.remove(record)

                print("\n--- RETURN SUMMARY ---")
                print("Student :", record[0])
                print("Book    :", record[2])
                print("Copy No :", record[3], "returned to library")

                if return_total > due_total:
                    late = return_total - due_total - 1
                    fine = late * FINE_PER_DAY
                    print("Status  : LATE by", late, "days!")
                    print("Fine    : Rs." + str(fine) + " (please pay at counter)")

                else:
                    days_early = due_total - return_total
                    print("Status  : Returned", days_early, "days early!")
                    print("Thank you", record[0])
                    print("Copy", record[3], "added back to library.")

            else:
                print("\nNo record found for this book and roll number!")
        else:
            print("\nRoll No not found! Not a registered student.")

    if choice == "3":
        print("\n--- AVAILABLE BOOKS ---")
        print("-" * 40)
        for book in library:
            print(book, ":", len(library[book]), "copies available")
            for copy in library[book]:
                print("   - Copy No:", copy)
        print("-" * 40)
    if choice == "4":
        print("\n--- STUDENT DATABASE ---")
        print("-" * 55)
        for roll in students:
            books_held = []
            for r in issued_books:
                if r[1] == roll:
                    books_held.append(r[2] + " (Copy: " + r[3] + " Due: " + str(r[7]) + "/" + str(r[8]) + "/" + str(r[9]) + ")")
            if len(books_held) == 0:
                status = "No book issued"
            if len(books_held) == 1:
                status = books_held[0]
            if len(books_held) == 2:
                status = books_held[0] + " | " + books_held[1]
            print("Roll:", roll, "| Name:", students[roll])
            print("Status:", status)
            print("-" * 55)
    if choice == "5":
        print("\n--- ALL ISSUED BOOKS ---")
        print("-" * 50)
        if len(issued_books) == 0:
            print("No books currently issued.")
        else:
            for r in issued_books:
                print("Student :", r[0], "| Roll:", r[1])
                print("Book    :", r[2], "| Copy No:", r[3])
                print("Due on  :", str(r[7]) + "/" + str(r[8]) + "/" + str(r[9]))
                print("-" * 50)
    if choice == "6":
        print("\nThank you! Goodbye :)")
        break

    if choice != "1" and choice != "2" and choice != "3" and choice != "4" and choice != "5" and choice != "6":
        print("\nInvalid choice! Enter 1 to 6 only.")
